"""Recommendation engine: picks the next videos from the concept bank using analytics + diversity."""
from __future__ import annotations

from collections import Counter

from . import analytics, db
from .scoring import score_concept


def recommend(con, n: int = 4, include_mock=False) -> list[dict]:
    concepts = db.concepts(con)
    produced = {r["concept_id"] for r in con.execute("SELECT concept_id FROM episodes WHERE status IN ('rendered','published')")}
    published = {r["concept_id"] for r in analytics.rows(con, include_mock)}
    pool = [c for c in concepts if c["id"] not in produced | published and c["status"] != "rejected"]
    rep = analytics.daily_report(con, include_mock)
    best_cat, best_hook = rep.get("best_category"), rep.get("best_hook_type")
    outlier = analytics.outliers(con, include_mock)
    win_tags = Counter(t for o in outlier for c in concepts if c["id"] == o["concept_id"] for t in c["tags"])

    picks, used_cats = [], Counter()
    for _ in range(min(n, len(pool))):
        best, best_val, why = None, -1e9, []
        for c in pool:
            if c in picks:
                continue
            s = score_concept(c)
            val, reasons = s["total"], [f"concept score {s['total']}"]
            if best_cat and c["category"] == best_cat:
                val += 8; reasons.append(f"proven category {best_cat}")
            if best_hook and c["hook_type"] == best_hook:
                val += 6; reasons.append(f"proven hook type '{best_hook}'")
            overlap = sum(win_tags[t] for t in c["tags"])
            if overlap:
                val += 4 * overlap; reasons.append("shares elements with an over-performing video")
            if "vote" in c["tags"]:
                val += 2; reasons.append("audience-controlled")
            val -= 10 * used_cats[c["category"]]  # diversity: avoid four of the same kind
            if used_cats[c["category"]]:
                reasons.append("diversity penalty applied")
            if val > best_val:
                best, best_val, why = c, val, reasons
        picks.append(best)
        used_cats[best["category"]] += 1
        best["_why"] = why
    return [{"id": c["id"], "title": c["title"], "category": c["category"], "hook_type": c["hook_type"],
             "why": c.pop("_why")} for c in picks]


def winner_variations(con, video_concept_id: str) -> list[dict]:
    """For an over-performing video, propose 3 original concepts reusing its structure (LLM if configured)."""
    from .generator import generate_concepts
    src = next(c for c in db.concepts(con) if c["id"] == video_concept_id)
    steer = (f"Reuse the STRUCTURE of '{src['title']}' (hook type {src['hook_type']}, category {src['category']}, "
             f"twist mechanic: {src['twist']}) with entirely new rules, characters and consequences.")
    items, source = generate_concepts(3, db.concepts(con), steer)
    return [{**i, "source": source} for i in items]
