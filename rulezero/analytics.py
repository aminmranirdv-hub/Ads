"""Analytics: store real performance numbers, compute rates, compare like with like, explain cautiously."""
from __future__ import annotations

import csv
import statistics
from pathlib import Path

FIELDS = ["video_id", "concept_id", "platform", "episode_title", "category", "hook_type", "duration", "published_at",
          "views", "likes", "comments", "shares", "avg_watch_time", "completion_rate", "profile_visits", "new_followers"]
MIN_VIEWS = 300  # below this, rates are too noisy to judge


def metrics(r: dict) -> dict:
    v = r.get("views") or 0
    if v <= 0:
        return {"follower_conversion_pct": None, "followers_per_1k": None, "share_rate_pct": None,
                "engagement_rate_pct": None, "watch_ratio": None}
    dur = r.get("duration") or 0
    return {
        "follower_conversion_pct": round(r["new_followers"] / v * 100, 3),
        "followers_per_1k": round(r["new_followers"] / v * 1000, 2),
        "share_rate_pct": round(r["shares"] / v * 100, 3),
        "engagement_rate_pct": round((r["likes"] + r["comments"] + r["shares"]) / v * 100, 2),
        "watch_ratio": round(r["avg_watch_time"] / dur, 3) if dur and r.get("avg_watch_time") is not None else None,
    }


def record(con, row: dict, is_mock: bool = False):
    vals = [row.get(f) for f in FIELDS]
    con.execute(f"INSERT INTO performance ({','.join(FIELDS)},is_mock) VALUES ({','.join('?' * len(FIELDS))},?)",
                vals + [int(is_mock)])


def import_csv(con, path: Path, is_mock=False) -> int:
    n = 0
    with open(path) as f:
        for row in csv.DictReader(f):
            for k in ("views", "likes", "comments", "shares", "profile_visits", "new_followers"):
                row[k] = int(float(row.get(k) or 0))
            for k in ("duration", "avg_watch_time", "completion_rate"):
                row[k] = float(row[k]) if row.get(k) not in (None, "") else None
            record(con, row, is_mock)
            n += 1
    return n


def rows(con, include_mock=False) -> list[dict]:
    q = "SELECT * FROM performance" + ("" if include_mock else " WHERE is_mock=0")
    # latest snapshot per video
    latest = {}
    for r in con.execute(q + " ORDER BY recorded_at, id"):
        latest[r["video_id"]] = dict(r)
    return [{**r, **metrics(r)} for r in latest.values()]


def duration_bucket(d):
    if d is None:
        return "unknown"
    return "<20s" if d < 20 else "20-30s" if d < 30 else "30-40s" if d <= 40 else ">40s"


def diagnose(r: dict, peers: list[dict]) -> list[str]:
    """Possible causes for under-performance, phrased as hypotheses relative to comparable videos."""
    if (r.get("views") or 0) < MIN_VIEWS:
        return [f"Only {r.get('views', 0)} views — too little data to diagnose; distribution may not have started."]
    comp = [p for p in peers if p["video_id"] != r["video_id"] and (p.get("views") or 0) >= MIN_VIEWS]
    if len(comp) < 2:
        return ["Not enough comparable videos yet (same duration bucket) to diagnose."]
    med = lambda k: statistics.median([p[k] for p in comp if p.get(k) is not None] or [0])
    out = []
    if r.get("watch_ratio") is not None and r["watch_ratio"] < 0.7 * med("watch_ratio"):
        out.append("Possible weak hook or slow pacing: average watch ratio is well below comparable videos.")
    if r.get("completion_rate") is not None and r["completion_rate"] < 0.7 * med("completion_rate"):
        out.append("Possible weak middle/ending or confusing premise: completion rate below comparable videos.")
    if r.get("share_rate_pct") is not None and r["share_rate_pct"] < 0.6 * med("share_rate_pct"):
        out.append("Possible low emotional engagement: share rate below comparable videos.")
    if r.get("followers_per_1k") is not None and r["followers_per_1k"] < 0.6 * med("followers_per_1k"):
        out.append("Low follow conversion: the story may not signal that more episodes are coming.")
    return out or ["No metric stands out as weak versus comparable videos; differences may be distribution noise."]


def daily_report(con, include_mock=False) -> dict:
    data = [r for r in rows(con, include_mock) if (r.get("views") or 0) > 0]
    if not data:
        return {"note": "No performance data recorded yet. Import real numbers with `rz analytics import`."}
    judged = [r for r in data if r["views"] >= MIN_VIEWS] or data
    by = lambda key: max(judged, key=lambda r: r.get(key) or 0)

    def group(field):
        g = {}
        for r in judged:
            k = r.get(field) if field != "bucket" else duration_bucket(r.get("duration"))
            g.setdefault(k or "unknown", []).append(r)
        return {k: {"videos": len(v), "median_views": statistics.median([x["views"] for x in v]),
                    "median_followers_per_1k": statistics.median([x["followers_per_1k"] or 0 for x in v])}
                for k, v in g.items()}

    cats, hooks, buckets = group("category"), group("hook_type"), group("bucket")
    best = lambda g: max(g, key=lambda k: (g[k]["median_followers_per_1k"], g[k]["median_views"])) if g else None
    weakest = min(judged, key=lambda r: r["views"])
    peers = [r for r in judged if duration_bucket(r.get("duration")) == duration_bucket(weakest.get("duration"))]
    return {
        "videos_analyzed": len(data), "includes_mock_data": include_mock and any(r["is_mock"] for r in data),
        "total_views": sum(r["views"] for r in data), "total_new_followers": sum(r["new_followers"] for r in data),
        "best_video": _brief(by("views")), "weakest_video": {**_brief(weakest), "possible_causes": diagnose(weakest, peers)},
        "best_follower_conversion": _brief(by("followers_per_1k")),
        "best_hook_type": best(hooks), "best_category": best(cats), "best_duration_range": best(buckets),
        "by_category": cats, "by_hook": hooks, "by_duration": buckets,
        "caveat": "Correlational only. Posting time, audience overlap and algorithm testing differ between videos.",
    }


def _brief(r):
    return {k: r.get(k) for k in ("video_id", "concept_id", "episode_title", "views", "followers_per_1k",
                                  "share_rate_pct", "watch_ratio", "completion_rate")}


def outliers(con, include_mock=False, factor=2.0) -> list[dict]:
    data = [r for r in rows(con, include_mock) if (r.get("views") or 0) >= MIN_VIEWS]
    if len(data) < 3:
        return []
    med = statistics.median(r["views"] for r in data)
    return [r for r in data if r["views"] >= factor * med]
