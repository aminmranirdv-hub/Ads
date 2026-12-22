"""RULE ZERO command line.  Usage: python -m rulezero <command> [...]"""
from __future__ import annotations

import argparse
import json
import os
import random
from pathlib import Path

from . import analytics, assembly, calendar, config, db, generator, production, recommend
from .providers import status


def load_seed(con):
    for c in json.loads((config.DATA_DIR / "concepts.json").read_text()):
        db.upsert_concept(con, c)
    for p in sorted((config.DATA_DIR / "scripts").glob("*.json")):
        db.save_script(con, json.loads(p.read_text()))
    for ch in json.loads((config.DATA_DIR / "characters.json").read_text()):
        con.execute("INSERT OR REPLACE INTO characters (id,name,data) VALUES (?,?,?)", (ch["id"], ch["name"], json.dumps(ch)))
    for e in calendar.build():
        con.execute("INSERT OR IGNORE INTO episodes (id,concept_id,day,slot,publish_at) VALUES (?,?,?,?,?)",
                    (e["episode_id"], e["concept_id"], e["day"], e["slot"], f"{e['date']} {e['time']}"))
    con.commit()


def episode_no(con, cid):
    r = con.execute("SELECT day, slot FROM episodes WHERE concept_id=?", (cid,)).fetchone()
    return (r["day"] - 1) * 4 + r["slot"] if r else None


def main(argv=None):
    ap = argparse.ArgumentParser(prog="rz", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="create database and load concepts, scripts, characters, calendar")
    sub.add_parser("status", help="show configured providers")
    p = sub.add_parser("concepts", help="list ranked concepts"); p.add_argument("--min", type=int, default=0)
    p = sub.add_parser("generate", help="generate new concepts"); p.add_argument("-n", type=int, default=5); p.add_argument("--steer", default="")
    p = sub.add_parser("script", help="generate (or show) a script"); p.add_argument("concept_id"); p.add_argument("--force", action="store_true")
    p = sub.add_parser("prompts", help="print visual prompts for a script"); p.add_argument("concept_id")
    p = sub.add_parser("produce", help="write production pack + render video"); p.add_argument("concept_ids", nargs="+"); p.add_argument("--pack-only", action="store_true")
    p = sub.add_parser("calendar", help="print / export 10-day calendar"); p.add_argument("--md", action="store_true")
    a = sub.add_parser("analytics", help="performance data")
    asub = a.add_subparsers(dest="acmd", required=True)
    x = asub.add_parser("import"); x.add_argument("csv"); x.add_argument("--mock", action="store_true")
    x = asub.add_parser("add")
    for f in analytics.FIELDS:
        x.add_argument(f"--{f}", required=f in ("video_id", "views"))
    x = asub.add_parser("report"); x.add_argument("--include-mock", action="store_true")
    x = asub.add_parser("mock", help="insert CLEARLY LABELLED fake data for development"); x.add_argument("-n", type=int, default=12)
    p = sub.add_parser("recommend", help="recommend next videos"); p.add_argument("-n", type=int, default=4); p.add_argument("--include-mock", action="store_true")
    p = sub.add_parser("variations", help="3 new concepts from a winning video's structure"); p.add_argument("concept_id")
    p = sub.add_parser("dashboard", help="run the web dashboard"); p.add_argument("--port", type=int, default=8787)
    sub.add_parser("brand", help="render brand assets")
    p = sub.add_parser("publish", help="publish a rendered episode to your accounts (dry run unless --yes)")
    p.add_argument("concept_id"); p.add_argument("--to", default="all", help="comma list of platforms or account names, or 'all'")
    p.add_argument("--at", help="post time, e.g. '2026-12-22 22:00' (Paris time unless an offset is given)")
    p.add_argument("--video", help="video file (default: output/episodes/<id>/<id>_final.mp4)")
    p.add_argument("--yes", action="store_true", help="actually publish (without it: dry run)")
    sub.add_parser("accounts", help="list publishing accounts from data/accounts.json")
    args = ap.parse_args(argv)
    con = db.connect()

    if args.cmd == "init":
        load_seed(con); print(f"Database ready at {config.DB_PATH}"); return
    if args.cmd == "status":
        print(json.dumps(status(), indent=2)); return
    if args.cmd == "concepts":
        for c in sorted(db.concepts(con), key=lambda c: -c["score_total"]):
            if c["score_total"] >= args.min:
                print(f"{c['id']}  {c['score_total']:>3}  {c['category']}  {c['hook_type']:<11} {c['title']}{'  [experimental]' if c['experimental'] else ''}")
        return
    if args.cmd == "generate":
        items, source = generator.generate_concepts(args.n, db.concepts(con), args.steer)
        for c in items:
            db.upsert_concept(con, c, source)
            print(f"{c['id']} [{source}] {c['score']['total']} {c['rule']}  — {c['score']['rationale']}")
        con.commit(); return
    if args.cmd == "script":
        s = db.get_script(con, args.concept_id)
        if not s or args.force:
            c = next(c for c in db.concepts(con) if c["id"] == args.concept_id)
            s, source = generator.generate_script(c)
            db.save_script(con, s); con.commit()
            print(f"# generated via {source}")
        print(json.dumps(s, indent=2)); return
    if args.cmd == "prompts":
        print(json.dumps(production.all_visual_prompts(db.get_script(con, args.concept_id)), indent=2)); return
    if args.cmd == "produce":
        for cid in args.concept_ids:
            s = db.get_script(con, cid)
            if not s:
                print(f"{cid}: no script — run `rz script {cid}` first"); continue
            c = next((x for x in db.concepts(con) if x["id"] == cid), None)
            out = config.OUTPUT_DIR / "episodes" / cid
            if args.pack_only:
                print(json.dumps(production.write_production_pack(s, out, c, episode_no(con, cid)), indent=2)); continue
            log = assembly.assemble(s, out, c, episode_no(con, cid))
            con.execute("UPDATE episodes SET status='rendered', video_path=? WHERE concept_id=?", (log["video"], cid))
            db.add_asset(con, cid, "video", log["video"], json.dumps(log["providers"]))
            con.commit()
            print(f"{cid}: rendered {log['video']} ({log['duration']}s) providers={log['providers']}")
            if not log["narration"]:
                print("   note: no narration — configure a TTS provider (CONFIGURATION.md). Subtitles carry the story.")
        return
    if args.cmd == "calendar":
        cal = calendar.build()
        print(calendar.to_markdown(cal) if args.md else json.dumps(cal, indent=2)); return
    if args.cmd == "analytics":
        if args.acmd == "import":
            print(f"imported {analytics.import_csv(con, Path(args.csv), args.mock)} rows"); con.commit()
        elif args.acmd == "add":
            row = {f: getattr(args, f) for f in analytics.FIELDS}
            for k in ("views", "likes", "comments", "shares", "profile_visits", "new_followers"):
                row[k] = int(row[k] or 0)
            for k in ("duration", "avg_watch_time", "completion_rate"):
                row[k] = float(row[k]) if row[k] else None
            analytics.record(con, row); con.commit(); print("recorded", json.dumps(analytics.metrics(row)))
        elif args.acmd == "mock":
            mock_data(con, args.n); con.commit(); print(f"inserted {args.n} MOCK rows (is_mock=1; excluded from reports unless --include-mock)")
        else:
            rep = analytics.daily_report(con, args.include_mock)
            rep["recommended_next_4"] = recommend.recommend(con, 4, args.include_mock)
            print(json.dumps(rep, indent=2, default=str))
        return
    if args.cmd == "recommend":
        print(json.dumps(recommend.recommend(con, args.n, args.include_mock), indent=2)); return
    if args.cmd == "variations":
        print(json.dumps(recommend.winner_variations(con, args.concept_id), indent=2, default=str)); return
    if args.cmd == "brand":
        from . import brand
        print("\n".join(brand.build_all())); return
    if args.cmd == "accounts":
        from . import publish
        for a in publish.load_accounts():
            ok = "token set" if os.environ.get(a.get("token_env", "")) else "NO TOKEN"
            if a.get("enabled", True) and ok == "token set":
                try:
                    ok = publish.check(a)
                except Exception as e:  # noqa: BLE001
                    ok = f"FAIL {e}"
            print(f"{a['name']:<16} {a['platform']:<10} {'enabled' if a.get('enabled', True) else 'disabled':<9} {ok}")
        return
    if args.cmd == "publish":
        from . import publish
        s = db.get_script(con, args.concept_id)
        if not s:
            print(f"{args.concept_id}: no script — run `python -m rulezero init`"); return
        c = next((x for x in db.concepts(con) if x["id"] == args.concept_id), None)
        meta = production.publishing_metadata(s, c, episode_no(con, args.concept_id))
        video = Path(args.video) if args.video else config.OUTPUT_DIR / "episodes" / args.concept_id / f"{args.concept_id}_final.mp4"
        try:
            res = publish.publish(args.concept_id, video, meta, args.to.split(","), args.at, args.yes)
        except publish.PublishError as e:
            print(f"error: {e}"); raise SystemExit(1)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        if not args.yes:
            print("\nDRY RUN — nothing was posted. Re-run with --yes to publish.")
        return
    if args.cmd == "dashboard":
        from . import dashboard
        dashboard.serve(args.port)


def mock_data(con, n):
    rnd = random.Random(7)
    for e in list(con.execute("SELECT * FROM episodes ORDER BY day, slot"))[:n]:
        c = con.execute("SELECT * FROM concepts WHERE id=?", (e["concept_id"],)).fetchone()
        views = int(rnd.lognormvariate(8.5, 1.1))
        dur = rnd.choice([30, 33, 35])
        analytics.record(con, {"video_id": f"MOCK-{e['id']}", "concept_id": c["id"], "platform": "tiktok",
                               "episode_title": f"[MOCK] {c['title']}", "category": c["category"], "hook_type": c["hook_type"],
                               "duration": dur, "published_at": e["publish_at"], "views": views,
                               "likes": int(views * rnd.uniform(0.03, 0.12)), "comments": int(views * rnd.uniform(0.002, 0.02)),
                               "shares": int(views * rnd.uniform(0.002, 0.03)), "avg_watch_time": round(dur * rnd.uniform(0.35, 0.9), 1),
                               "completion_rate": round(rnd.uniform(0.15, 0.6), 3), "profile_visits": int(views * rnd.uniform(0.005, 0.03)),
                               "new_followers": int(views * rnd.uniform(0.001, 0.012))}, is_mock=True)


if __name__ == "__main__":
    main()
