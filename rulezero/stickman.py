"""RULE ZERO original stick-figure art style, drawn entirely in code (no third-party assets).

Look: hand-drawn chalk-white line figures on a midnight-blue night, one crimson accent per
frame (the "impossible rule"), soft glow, film grain and vignette. Every frame is a
composition of simple elements described in a scene spec, so each episode gets its own
original pictures.

Spec format (list of dicts), e.g.
  [{"el": "ground"}, {"el": "figure", "x": 540, "y": 1350, "pose": "stand", "scale": 1.0},
   {"el": "shadow", "x": 700, "y": 1350, "pose": "point", "red": True}, {"el": "lamp", "x": 300}]
"""
from __future__ import annotations

import math
import random
import zlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from . import config

W, H = 1080, 1920
INK = (236, 236, 228)
RED = (214, 38, 52)
BG_TOP, BG_BOT = (8, 12, 26), (18, 26, 48)

# Joint angles in degrees (0 = straight down). (upperArmL, foreArmL, upperArmR, foreArmR, thighL, shinL, thighR, shinR, lean)
POSES = {
    "stand":   (20, 10, -20, -10, 8, 0, -8, 0, 0),
    "walk":    (35, 20, -30, -45, 25, -10, -20, 25, 4),
    "run":     (70, 100, -60, -90, 50, -40, -45, 70, 14),
    "point":   (20, 10, -95, -95, 8, 0, -8, 0, 0),
    "reach":   (20, 10, -70, -60, 8, 0, -8, 0, 6),
    "fear":    (140, 170, -140, -170, 15, 0, -15, 0, -6),
    "sit":     (25, 60, -25, -60, 90, 0, 90, 0, 0),
    "frozen":  (5, 0, -5, 0, 4, 0, -4, 0, 0),
    "lie":     None,
    "kneel":   (30, 40, -30, -40, 80, -80, 10, 0, 8),
    "look_back": (15, 5, -15, -5, 8, 0, -8, 0, -10),
    "wave":    (20, 10, -150, -120, 8, 0, -8, 0, 0),
}


def _bg(seed: int) -> Image.Image:
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3)))
    rnd = random.Random(seed)
    for _ in range(140):  # stars / dust
        x, y = rnd.randrange(W), rnd.randrange(int(H * 0.6))
        v = rnd.randrange(40, 110)
        d.point((x, y), fill=(v, v, v + 10))
    return img


def _wobble(rnd, pts, amt=2.5):
    return [(x + rnd.uniform(-amt, amt), y + rnd.uniform(-amt, amt)) for x, y in pts]


def _stroke(d, rnd, a, b, color, width):
    """Chalky line: a few slightly offset passes."""
    for k in range(3):
        pa, pb = _wobble(rnd, [a, b], 1.6 + k)
        d.line([pa, pb], fill=color, width=max(2, width - k * 2))


def _pt(origin, length, angle_deg):
    a = math.radians(angle_deg)
    return (origin[0] + length * math.sin(a), origin[1] + length * math.cos(a))


def figure(d, rnd, x, y, pose="stand", scale=1.0, color=INK, flip=False, width=15):
    """x,y = feet position on the ground."""
    s = 3.0 * scale
    if POSES.get(pose) is None:  # lying down
        hx, hy = x - 120 * s, y - 18 * s
        d.ellipse([hx - 26 * s, hy - 26 * s, hx + 26 * s, hy + 26 * s], outline=color, width=width)
        _stroke(d, rnd, (hx + 26 * s, hy + 4), (x + 30 * s, y - 14 * s), color, width)
        _stroke(d, rnd, (x + 30 * s, y - 14 * s), (x + 120 * s, y - 6 * s), color, width)
        _stroke(d, rnd, (x + 30 * s, y - 14 * s), (x + 115 * s, y - 30 * s), color, width)
        _stroke(d, rnd, (hx + 60 * s, y - 14 * s), (hx + 90 * s, y + 2), color, width)
        return
    ual, fal, uar, far, tl, sl, tr, sr, lean = POSES[pose]
    if flip:
        ual, fal, uar, far, tl, sl, tr, sr, lean = -uar, -far, -ual, -fal, -tr, -sr, -tl, -sl, -lean
    thigh, shin, torso, upper, fore, head = 50 * s, 48 * s, 95 * s, 42 * s, 40 * s, 26 * s
    hip = (x, y - thigh - shin)
    if pose in ("sit", "kneel"):
        hip = (x, y - shin * (0.9 if pose == "sit" else 0.6))
    neck = _pt(hip, -torso, lean)
    neck = (hip[0] - torso * math.sin(math.radians(lean)), hip[1] - torso * math.cos(math.radians(lean)))
    hc = (neck[0] - head * 1.1 * math.sin(math.radians(lean)), neck[1] - head * 1.15)
    d.ellipse([hc[0] - head, hc[1] - head, hc[0] + head, hc[1] + head], outline=color, width=width)
    _stroke(d, rnd, neck, hip, color, width)
    sh = (neck[0], neck[1] + 10 * s)
    for ua, fa in ((ual, fal), (uar, far)):
        e = _pt(sh, upper, ua)
        _stroke(d, rnd, sh, e, color, width)
        _stroke(d, rnd, e, _pt(e, fore, fa), color, width)
    for th, sn in ((tl, sl), (tr, sr)):
        k = _pt(hip, thigh, th)
        _stroke(d, rnd, hip, k, color, width)
        _stroke(d, rnd, k, _pt(k, shin, sn), color, width)


def draw_spec(spec: list[dict], seed: int = 0, zoom: float = 1.0) -> Image.Image:
    rnd = random.Random(seed)
    img = _bg(seed)
    glow = Image.new("RGB", (W, H))
    gd = ImageDraw.Draw(glow)
    d = ImageDraw.Draw(img)
    gy = 1560
    for e in spec:
        el = e["el"]
        col = RED if e.get("red") else INK
        if el == "ground":
            gy = e.get("y", 1560)
            _stroke(d, rnd, (0, gy), (W, gy), (120, 130, 150), 4)
        elif el == "moon":
            x, y, r = e.get("x", 820), e.get("y", 330), e.get("r", 90)
            gd.ellipse([x - r * 2, y - r * 2, x + r * 2, y + r * 2], fill=(40, 10, 14) if e.get("red") else (30, 34, 50))
            d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=6)
        elif el == "lamp":
            x = e.get("x", 250)
            _stroke(d, rnd, (x, gy), (x, gy - 620), INK, 7)
            _stroke(d, rnd, (x, gy - 620), (x + 90, gy - 620), INK, 7)
            gd.polygon([(x + 90, gy - 610), (x - 60, gy), (x + 260, gy)], fill=(70, 66, 50))
        elif el in ("figure", "shadow"):
            x, y = e.get("x", 540), e.get("y", gy)
            if el == "shadow":  # dark doubled figure with red rim
                figure(gd, rnd, x, y, e.get("pose", "stand"), e.get("scale", 1.0), (90, 10, 18), e.get("flip", False), 34)
                figure(d, rnd, x, y, e.get("pose", "stand"), e.get("scale", 1.0), RED if e.get("red", True) else (60, 66, 90), e.get("flip", False), 15)
            else:
                figure(d, rnd, x, y, e.get("pose", "stand"), e.get("scale", 1.0), col, e.get("flip", False))
        elif el == "word":  # big hand-drawn word on a wall
            from PIL import ImageFont
            f = ImageFont.truetype(config.font("display") or config.font("bold"), e.get("size", 220))
            x, y = e.get("x", 540), e.get("y", 700)
            gd.text((x, y), e["text"], font=f, fill=(110, 14, 22) if e.get("red", True) else (60, 60, 60), anchor="mm")
            d.text((x, y), e["text"], font=f, fill=col if e.get("red") else INK, anchor="mm")
        elif el == "rect":  # doors, buses, walls, phones, mirrors
            x0, y0, x1, y1 = e["box"]
            pts = _wobble(rnd, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], 3)
            d.line(pts, fill=col, width=e.get("w", 7))
            if e.get("glow"):
                gd.rectangle([x0, y0, x1, y1], fill=(60, 12, 18) if e.get("red") else (40, 46, 70))
        elif el == "circle":
            x, y, r = e["x"], e["y"], e["r"]
            d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=e.get("w", 7))
        elif el == "line":
            _stroke(d, rnd, tuple(e["a"]), tuple(e["b"]), col, e.get("w", 7))
        elif el == "rays":  # danger lines
            x, y = e["x"], e["y"]
            for k in range(e.get("n", 8)):
                a = 2 * math.pi * k / e.get("n", 8)
                _stroke(d, rnd, (x + 60 * math.cos(a), y + 60 * math.sin(a)), (x + 120 * math.cos(a), y + 120 * math.sin(a)), col, 6)
        elif el == "dark":  # dim the scene
            img = Image.blend(img, Image.new("RGB", (W, H)), e.get("amt", 0.5))
            d = ImageDraw.Draw(img)
    g = glow.filter(ImageFilter.GaussianBlur(40))
    if _has_numpy():
        import numpy as np
        img = Image.fromarray(np.clip(np.asarray(img, dtype="int16") + np.asarray(g, dtype="int16"), 0, 255).astype("uint8"))
    else:
        img = Image.blend(img, g, 0.35)
    if zoom > 1:  # frame the action: crop around the ground line, scale back up (thicker, chalkier lines)
        cw, ch = W / zoom, H / zoom
        cx, cy = W / 2, min(H - ch / 2, gy - ch * 0.12)
        img = img.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.LANCZOS)
    # grain + vignette
    noise = Image.effect_noise((W, H), 18).convert("RGB")
    img = Image.blend(img, noise, 0.04)
    vig = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vig).ellipse([-W * 0.35, -H * 0.2, W * 1.35, H * 1.2], fill=255)
    img = Image.composite(img, Image.new("RGB", (W, H)), vig.filter(ImageFilter.GaussianBlur(220)))
    return img


def _has_numpy() -> bool:
    try:
        import numpy  # noqa: F401
        return True
    except ImportError:
        return False


def render_episode(concept_id: str, specs: list[list[dict]]) -> list[Path]:
    out = config.ROOT / "assets" / "images" / concept_id
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, spec in enumerate(specs, 1):
        p = out / f"{i:02d}.png"
        draw_spec(spec, seed=zlib.crc32(f"{concept_id}-{i}".encode())).save(p)
        paths.append(p)
    return paths
