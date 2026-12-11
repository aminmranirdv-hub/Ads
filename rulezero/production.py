"""Production module: visual prompts, subtitles, edit decision list, publishing metadata."""
from __future__ import annotations

import json
from pathlib import Path

from . import config

STYLE_PREFIX = ("RULE ZERO cinematic still, vertical 9:16, 35mm anamorphic film look, single motivated light source, "
                "deep void-black shadows, strong silhouettes, restrained palette of void black #0B0B10, bone #EDE6D6 "
                "with one accent colour, subtle film grain, shallow depth of field, surreal but grounded")
NEGATIVE = ("no text, no logos, no watermarks, no extra fingers, no distorted faces, no stock-photo look, "
            "no oversaturated colours, no recognisable real people, no existing franchise characters")
MOOD_ACCENT = {"mystery": "cold teal #3FA7A3", "dread": "signal red #E5242B", "warm": "amber #F2A93B",
               "surreal": "muted violet #5C46A0", "urgent": "signal red #E5242B", "melancholy": "cold teal #3FA7A3"}
CATEGORY_HASHTAGS = {"A": ["#whatif", "#scifi"], "B": ["#shortstory", "#emotional"],
                     "C": ["#wouldyourather", "#survival"], "D": ["#youdecide", "#interactivestory"]}


def load_characters() -> dict:
    return {c["id"]: c for c in json.loads((config.DATA_DIR / "characters.json").read_text())}


def character_lock(cid: str, chars: dict) -> str:
    c = chars.get(cid)
    if not c:
        return ""
    return f"{c['name']}: {c['appearance']}; wearing {c['wardrobe']}; {c['signature']}" if c.get("wardrobe") \
        else f"{c['name']}: {c['appearance']}; {c['signature']}"


def visual_prompt(scene: dict, chars: dict | None = None) -> dict:
    chars = chars if chars is not None else load_characters()
    v = scene["visual"]
    locks = [character_lock(c, chars) for c in v.get("characters", [])]
    body = f"{v['shot']} of {v['action']}, setting: {v['setting']}. Camera: {v['camera']}."
    if locks:
        body += " Characters (keep identical across scenes): " + " | ".join(filter(None, locks)) + "."
    accent = MOOD_ACCENT.get(v.get("mood", "mystery"))
    image = f"{STYLE_PREFIX}, accent colour {accent}. {body}"
    video = (f"{image} Motion: {v['camera']}, slow controlled movement, {scene['end'] - scene['start']:.1f} seconds, "
             f"no cuts within the shot.")
    return {"scene": scene["n"], "image_prompt": image, "video_prompt": video, "negative_prompt": NEGATIVE}


def all_visual_prompts(script: dict) -> list[dict]:
    chars = load_characters()
    return [visual_prompt(s, chars) for s in script["scenes"]]


def _ts(t: float, sep=",") -> str:
    h, m = int(t // 3600), int(t % 3600 // 60)
    s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)):03d}"


def chunk_caption(text: str, start: float, end: float, max_words: int = 4) -> list[tuple[float, float, str]]:
    """Split narration into short, readable caption chunks timed by word count."""
    words = text.split()
    if not words:
        return []
    chunks = [words[i:i + max_words] for i in range(0, len(words), max_words)]
    per = (end - start) / len(words)
    out, t = [], start
    for ch in chunks:
        d = per * len(ch)
        out.append((t, t + d, " ".join(ch)))
        t += d
    return out


def subtitles_srt(script: dict) -> str:
    lines, i = [], 1
    for sc in script["scenes"]:
        for a, b, txt in chunk_caption(sc["narration"], sc["start"], sc["end"]):
            lines.append(f"{i}\n{_ts(a)} --> {_ts(b)}\n{txt}\n")
            i += 1
    return "\n".join(lines)


def subtitles_ass(script: dict) -> str:
    """Brand subtitle style: Inter Black, bone white, thick black outline, lower-middle safe zone,
    current chunk only (no scrolling walls of text). Title cards use the red 'Rule' style."""
    W, H = config.settings.width, config.settings.height
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Caption,Inter Black,76,&H00D6E6ED,&H00FFFFFF,&H00100B0B,&H96000000,-1,0,0,0,100,100,0,0,1,6,0,2,90,90,620,1
Style: Rule,Inter Black,64,&H00FFFFFF,&H00FFFFFF,&H002B24E5,&H002B24E5,-1,0,0,0,100,100,2,0,3,18,0,8,80,80,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for sc in script["scenes"]:
        for a, b, txt in chunk_caption(sc["narration"], sc["start"], sc["end"]):
            ev.append(f"Dialogue: 0,{_ts(a, '.')[1:-1]},{_ts(b, '.')[1:-1]},Caption,,0,0,0,,{txt.upper()}")
        if sc.get("on_screen_text"):
            ev.append(f"Dialogue: 1,{_ts(sc['start'], '.')[1:-1]},{_ts(sc['end'], '.')[1:-1]},Rule,,0,0,0,,"
                      f"{{\\fad(150,150)}}{sc['on_screen_text']}")
    return head + "\n".join(ev) + "\n"


def edit_decision_list(script: dict) -> list[dict]:
    return [{"scene": s["n"], "in": s["start"], "out": s["end"], "duration": round(s["end"] - s["start"], 2),
             "phase": s["phase"], "camera": s["visual"]["camera"], "transition_in": "hard cut" if s["n"] > 1 else "none",
             "sfx": s.get("sfx", ""), "on_screen_text": s.get("on_screen_text", "")} for s in script["scenes"]]


def publishing_metadata(script: dict, concept: dict | None = None, episode_no: int | None = None) -> dict:
    concept = concept or {}
    q = script["scenes"][-1]["narration"] if script["scenes"][-1]["phase"] == "question" else concept.get("question", "")
    tags = ["#rulezero", "#fiction"] + CATEGORY_HASHTAGS.get(script["category"], []) + ["#storytime", "#aiart"]
    title = f"RULE ZERO #{episode_no:02d} — {script['title']}" if episode_no else f"RULE ZERO — {script['title']}"
    caption = script.get("caption_override") or f"{script['rule']} {q} 🔴 Fictional story."
    return {
        "episode_title": title, "caption": caption, "hashtags": tags,
        "tiktok": {"caption": f"{caption} {' '.join(tags)}"[:2200], "ai_generated_content_label": True,
                   "notes": "Toggle 'AI-generated content' in TikTok's post settings. Story is fiction."},
        "youtube_shorts": {"title": f"{script['rule']} #shorts"[:100],
                           "description": f"{caption}\n\nRULE ZERO is an original fictional series. Visuals made with AI tools.",
                           "altered_or_synthetic_content": True},
        "instagram_reels": {"caption": f"{caption}\n.\n{' '.join(tags)}", "ai_label": True},
        "facebook_reels": {"caption": caption, "ai_label": True},
        "pinned_comment": f"Rule #{episode_no or '?'}: {script['rule']} — {q}",
        "end_screen": {"text": "EVERY WORLD HAS ONE RULE.", "subtext": "Follow for the next one.", "duration": 1.2},
    }


def write_production_pack(script: dict, out_dir: Path, concept=None, episode_no=None) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    files = {
        "visual_prompts.json": json.dumps(all_visual_prompts(script), indent=2),
        "subtitles.srt": subtitles_srt(script),
        "subtitles.ass": subtitles_ass(script),
        "edl.json": json.dumps(edit_decision_list(script), indent=2),
        "metadata.json": json.dumps(publishing_metadata(script, concept, episode_no), indent=2),
        "narration.txt": "\n".join(s["narration"] for s in script["scenes"]),
        "script.json": json.dumps(script, indent=2),
    }
    for name, body in files.items():
        (out_dir / name).write_text(body)
    return {k: str(out_dir / k) for k in files}
