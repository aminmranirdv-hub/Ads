"""Concept + script generation.

With an LLM configured, concepts and scripts are written by the model under the brand brief.
Without one, an offline combinatorial engine produces *draft* concepts from original rule
mechanics (flagged source='offline-draft' so a human reviews them before production)."""
from __future__ import annotations

import json
import random

from .providers import get_llm
from .providers.http_providers import parse_json
from .scoring import CRITERIA, score_concept

BRIEF = """You are the head writer of RULE ZERO, an original English-language TikTok fiction universe.
Every episode introduces ONE impossible rule that changes human life. Stories must be original:
no existing films, shows, creators' scripts, franchises or real events. Fiction must never be
presented as real. Structure: Hook (0-2s, state the rule) → Conflict (2-8s) → Escalation (8-20s)
→ Twist/payoff (20-35s) → one short question. Total 20-40 seconds, ~2.5 spoken words per second."""

CATEGORY_NAMES = {"A": "Impossible World Experiment", "B": "Psychological Micro-Story",
                  "C": "Survival Experiment", "D": "Audience-Controlled Story"}

# Offline engine building blocks — original mechanics, combined then reviewed by a human.
CURRENCIES = ["one year of your life", "one memory", "one word you can never say again", "your shadow",
              "one sunrise", "the colour of your eyes", "one stranger's name", "a single heartbeat",
              "the last song you loved", "one of your dreams"]
TRIGGERS = ["every time you lie", "every time you say goodbye", "whenever you break a promise",
            "every time you look in a mirror", "whenever someone forgets your birthday",
            "every time you apologise", "every time you cry in public", "whenever you skip a meal with family",
            "every time you lose an argument", "whenever you hang up first"]
REWARDS = ["you can rewind ten seconds", "you can read one stranger's thoughts", "you can hear the dead for a minute",
           "you can borrow someone's luck", "you can see one day into the future", "you can become invisible for an hour",
           "you can swap places with your reflection", "you can stop one clock"]
PROTAGONISTS = ["a night-shift nurse", "a retired lighthouse keeper", "a twelve-year-old chess champion",
                "a wedding photographer", "a bus driver on his last shift", "a woman who has never been late",
                "twin sisters who haven't spoken in years", "a widower and his dog", "a hotel receptionist"]
QUESTIONS = ["Would you survive?", "Would you do it?", "What would you trade?", "Who would you choose?",
             "Would you tell anyone?"]


def offline_concepts(n: int = 5, seed: int | None = None, start_id: int = 900) -> list[dict]:
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        if rnd.random() < 0.5:
            rule = f"{rnd.choice(TRIGGERS).capitalize()}, you lose {rnd.choice(CURRENCIES)}."
        else:
            rule = f"Once a day, {rnd.choice(REWARDS)} — but it costs {rnd.choice(CURRENCIES)}."
        who = rnd.choice(PROTAGONISTS)
        out.append({"id": f"RZ{start_id + i:03d}", "category": rnd.choice("AABBCD"), "hook_type": rnd.choice(
            ["curiosity", "emotional", "moral", "fear", "comedy"]), "title": "DRAFT — " + rule.split(",")[0][:40],
            "rule": rule, "logline": f"{who.capitalize()} discovers what the rule really costs.",
            "twist": "TO WRITE: a reveal that reframes who has been paying the price.",
            "question": rnd.choice(QUESTIONS), "tags": ["offline-draft"], "experimental": True})
    return out


def llm_concepts(n: int, avoid_titles: list[str], steer: str = "") -> list[dict]:
    llm = get_llm()
    if not llm:
        raise RuntimeError("No LLM configured")
    keys = ", ".join(CRITERIA)
    prompt = f"""Invent {n} NEW, distinct RULE ZERO concepts. Do not reuse or lightly reskin these: {avoid_titles}.
{steer}
Return a JSON array; each item: id (leave ""), category (A/B/C/D), hook_type, title, rule (<=16 words),
logline, twist, question, tags (list), scores (object with integer keys {keys}; max points
hook 20, curiosity 15, emotion 15, originality 15, visual 10, shareability 10, clarity 10, follow 5),
score_rationale (one sentence). Be a harsh, honest critic when scoring."""
    return parse_json(llm.complete(BRIEF, prompt, 4000))


def generate_concepts(n: int, existing: list[dict], steer: str = "", seed=None) -> tuple[list[dict], str]:
    nums = [int(c["id"][2:]) for c in existing if c["id"][2:].isdigit()]
    next_id = max(nums + [0]) + 1
    try:
        items, source = llm_concepts(n, [c["title"] for c in existing], steer), "llm"
    except Exception:
        items, source = offline_concepts(n, seed, start_id=max(next_id, 900)), "offline-draft"
    for i, c in enumerate(items):
        c["id"] = c.get("id") or f"RZ{next_id + i:03d}"
        c["score"] = score_concept(c)
    return items, source


def generate_script(concept: dict) -> tuple[dict, str]:
    """LLM-written script, or an offline skeleton built from the concept beats (for human polishing)."""
    llm = get_llm()
    if llm:
        prompt = f"""Write the full script for this concept as JSON:
{json.dumps({k: concept[k] for k in ('title', 'rule', 'logline', 'twist', 'question', 'category')})}
Schema: {{"voice_style": "calm|urgent|emotional|playful", "characters": [], "scenes": [{{"phase": "hook|conflict|escalation|twist|question",
"start": sec, "end": sec, "narration": str, "on_screen_text": str, "visual": {{"shot": str, "setting": str, "action": str,
"camera": str, "mood": "mystery|dread|warm|surreal|urgent|melancholy", "motif": str, "figures": int, "characters": []}}, "sfx": str}}]}}
5-7 scenes, 25-38 seconds total."""
        s = parse_json(llm.complete(BRIEF, prompt, 4000))
        source = "llm"
    else:
        c = concept
        mood = {"comedy": "surreal", "fear": "dread", "emotional": "warm"}.get(c.get("hook_type"), "mystery")
        beats = [("hook", 0, 2.5, c["rule"], c["rule"].upper()),
                 ("conflict", 2.5, 9, c["logline"], ""),
                 ("escalation", 9, 21, "[WRITER: escalate — raise the cost of the rule]", ""),
                 ("twist", 21, 30, c["twist"], ""),
                 ("question", 30, 33, c["question"], c["question"].upper())]
        s = {"voice_style": "calm", "characters": [], "scenes": [
            {"phase": p, "start": a, "end": b, "narration": n, "on_screen_text": t, "sfx": "",
             "visual": {"shot": "medium shot", "setting": "[WRITER]", "action": n[:80], "camera": "slow push-in",
                        "mood": mood, "motif": "", "figures": 1, "characters": []}} for p, a, b, n, t in beats]}
        source = "offline-skeleton"
    for i, sc in enumerate(s["scenes"], 1):
        sc["n"] = i
    s.update(concept_id=concept["id"], title=concept["title"], rule=concept["rule"], category=concept["category"],
             hook_type=concept.get("hook_type", ""), duration=s["scenes"][-1]["end"],
             status="draft" if source != "llm" else "scripted")
    return s, source
