"""10-day sprint calendar: 4 videos/day = 40 slots following the sprint phases."""
from __future__ import annotations

import datetime as dt
import json

from . import config

SLOT_TIMES = ["07:30", "12:30", "18:00", "21:30"]  # local time; adjust once TikTok analytics show audience hours
PHASES = {1: "Creative testing", 2: "Creative testing", 3: "Identify winners", 4: "Identify winners",
          5: "Replicate winning structures", 6: "Replicate winning structures", 7: "Connected mini-series",
          8: "Connected mini-series", 9: "High-performance content", 10: "Finale"}

# Editorial plan. Days 1-2 test 8 different hook types; 3-6 are swappable by the recommender;
# 7-8 is the Mara / Clerk arc; day 10 closes it. Mix: 20 A / 10 B / 6 C / 4 D.
PLAN = {
    1: ["RZ001", "RZ006", "RZ021", "RZ031"],
    2: ["RZ005", "RZ013", "RZ003", "RZ014"],
    3: ["RZ012", "RZ018", "RZ036", "RZ010"],
    4: ["RZ009", "RZ024", "RZ016", "RZ033"],
    5: ["RZ015", "RZ027", "RZ011", "RZ034"],
    6: ["RZ019", "RZ004", "RZ028", "RZ007"],
    7: ["RZ037", "RZ008", "RZ002", "RZ022"],
    8: ["RZ038", "RZ039", "RZ017", "RZ025"],
    9: ["RZ026", "RZ032", "RZ023", "RZ035"],
    10: ["RZ020", "RZ029", "RZ030", "RZ040"],
}


def build(start: dt.date | None = None) -> list[dict]:
    start = start or dt.date.today() + dt.timedelta(days=1)
    concepts = {c["id"]: c for c in json.loads((config.DATA_DIR / "concepts.json").read_text())}
    scripted = {p.stem for p in (config.DATA_DIR / "scripts").glob("*.json")}
    out = []
    for day, ids in PLAN.items():
        for slot, cid in enumerate(ids):
            c = concepts[cid]
            out.append({"episode_id": f"D{day:02d}S{slot + 1}", "day": day, "slot": slot + 1,
                        "date": str(start + dt.timedelta(days=day - 1)), "time": SLOT_TIMES[slot],
                        "phase": PHASES[day], "concept_id": cid, "title": c["title"], "category": c["category"],
                        "hook_type": c["hook_type"], "scripted": cid in scripted,
                        "flexible": day in (3, 4, 5, 6, 9)})
    return out


def to_markdown(cal: list[dict]) -> str:
    lines = ["# RULE ZERO — 10-Day Sprint Calendar", "",
             "Target: 4 videos/day, 40 total. Slots marked *flex* may be replaced by the recommender (`rz recommend`).", ""]
    for day in range(1, 11):
        rows = [c for c in cal if c["day"] == day]
        lines += [f"## Day {day} — {rows[0]['date']} — {PHASES[day]}", "", "| Time | Ep | Concept | Cat | Hook | Script |",
                  "|---|---|---|---|---|---|"]
        for c in rows:
            lines.append(f"| {c['time']} | {c['episode_id']} | {c['concept_id']} {c['title']}{' *flex*' if c['flexible'] else ''} "
                         f"| {c['category']} | {c['hook_type']} | {'✅' if c['scripted'] else '—'} |")
        lines.append("")
    return "\n".join(lines)
