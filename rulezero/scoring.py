"""Viral content analysis engine: a creative PRIORITISATION framework, not a prediction of virality.

Each concept is scored 0-100 across eight weighted criteria. Editorial scores (assigned by a
human or an LLM reviewer) are used when present; otherwise a transparent heuristic is applied
so every number can be explained.
"""
from __future__ import annotations

import re

CRITERIA = {  # name: max points
    "hook": 20, "curiosity": 15, "emotion": 15, "originality": 15,
    "visual": 10, "shareability": 10, "clarity": 10, "follow": 5,
}
THRESHOLD = 70

EMOTION_WORDS = {"love", "forget", "mother", "father", "child", "daughter", "son", "lose", "die", "death",
                 "regret", "betray", "sacrifice", "memory", "memories", "alone", "grief", "wife", "husband",
                 "friend", "goodbye", "last", "future self", "lie", "truth", "save"}
VISUAL_WORDS = {"door", "light", "glow", "shadow", "sky", "mirror", "clock", "counter", "number", "invisible",
                "colour", "color", "rain", "city", "fade", "float", "glass", "thread", "mark", "eyes", "sun"}
CURIOSITY_MARKERS = ("but", "except", "only", "every", "until", "unless", "someone else", "stranger", "nobody")


def _heuristic(c: dict) -> dict:
    rule = (c.get("rule") or "").lower()
    text = " ".join(str(c.get(k, "")) for k in ("rule", "logline", "twist", "question")).lower()
    words = len(rule.split())
    s = {}
    # Hook: a rule that is short and concrete reads in under 2 seconds.
    s["hook"] = 20 if words <= 12 else 16 if words <= 18 else 11
    if re.search(r"\d", rule):
        s["hook"] = min(20, s["hook"] + 1)
    s["curiosity"] = min(15, 8 + 2 * sum(m in rule for m in CURIOSITY_MARKERS))
    s["emotion"] = min(15, 6 + 2 * sum(w in text for w in EMOTION_WORDS))
    s["originality"] = 10  # cannot be judged by keywords; reviewer should override
    s["visual"] = min(10, 5 + sum(w in text for w in VISUAL_WORDS))
    s["shareability"] = 9 if c.get("question") else 6
    s["clarity"] = 10 if words <= 14 else 7
    s["follow"] = 5 if c.get("category") in ("D",) or "series" in c.get("tags", []) else 3
    return s


def score_concept(c: dict) -> dict:
    editorial = c.get("scores") or {}
    raw = editorial if all(k in editorial for k in CRITERIA) else _heuristic(c)
    method = "editorial" if raw is editorial else "heuristic"
    parts = {k: max(0, min(int(raw[k]), mx)) for k, mx in CRITERIA.items()}
    total = sum(parts.values())
    experimental = bool(c.get("experimental"))
    return {**parts, "total": total, "method": method,
            "passes": total >= THRESHOLD or experimental,
            "experimental": experimental,
            "rationale": c.get("score_rationale") or explain(parts)}


def explain(parts: dict) -> str:
    strong = [k for k, mx in CRITERIA.items() if parts[k] >= 0.85 * mx]
    weak = [k for k, mx in CRITERIA.items() if parts[k] < 0.6 * mx]
    msg = []
    if strong:
        msg.append("Strong: " + ", ".join(strong) + ".")
    if weak:
        msg.append("Needs work: " + ", ".join(weak) + ".")
    return " ".join(msg) or "Balanced profile."


def rank(concepts: list[dict]) -> list[dict]:
    scored = [{**c, "score": score_concept(c)} for c in concepts]
    return sorted(scored, key=lambda x: x["score"]["total"], reverse=True)
