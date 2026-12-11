"""Renders original RULE ZERO brand assets with Pillow: logo, profile picture, pinned-video cover."""
from __future__ import annotations

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import config

VOID, SIGNAL, BONE = (11, 11, 16), (229, 36, 43), (237, 230, 214)


def _f(kind, size):
    p = config.font(kind)
    return ImageFont.truetype(p, size) if p else ImageFont.load_default()


def mark(d: ImageDraw.ImageDraw, cx, cy, r, width):
    """The broken ring: a zero with a gap at the top-right — a rule that can be broken once."""
    d.arc([cx - r, cy - r, cx + r, cy + r], start=-30, end=290, fill=SIGNAL, width=width)
    d.ellipse([cx - width * 0.7, cy - width * 0.7, cx + width * 0.7, cy + width * 0.7], fill=BONE)



def logo(path):
    W, H = 1600, 600
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    mark(d, 300, 300, 190, 46)
    d.text((560, 170), "RULE", font=_f("display", 170), fill=BONE)
    d.text((560, 330), "ZERO", font=_f("display", 170), fill=SIGNAL)
    img.save(path)


def profile(path):
    S = 1080
    img = Image.new("RGB", (S, S), VOID)
    d = ImageDraw.Draw(img)
    for r in range(520, 0, -6):  # single light source behind the mark
        t = 1 - r / 520
        d.ellipse([S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r], fill=tuple(int(VOID[i] + (90 - VOID[i] if i == 0 else 0) * t ** 3) for i in range(3)))
    mark(d, S / 2, S / 2 - 40, 300, 70)
    t = "RULE ZERO"
    f = _f("display", 92)
    w = d.textlength(t, font=f)
    d.text(((S - w) / 2, S - 230), t, font=f, fill=BONE)
    img.save(path)


def cover(path, line1="EVERY WORLD HAS", line2="ONE IMPOSSIBLE RULE."):
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), VOID)
    d = ImageDraw.Draw(img)
    mark(d, W / 2, 700, 260, 60)
    for i, (txt, col) in enumerate(((line1, BONE), (line2, SIGNAL))):
        f = _f("display", 78)
        d.text(((W - d.textlength(txt, font=f)) / 2, 1120 + i * 100), txt, font=f, fill=col)
    f = _f("bold", 44)
    t = "Would you survive?"
    d.text(((W - d.textlength(t, font=f)) / 2, 1360), t, font=f, fill=BONE)
    img.save(path)


def build_all():
    config.BRAND_DIR.mkdir(exist_ok=True)
    logo(config.BRAND_DIR / "logo.png")
    profile(config.BRAND_DIR / "profile.png")
    cover(config.BRAND_DIR / "pinned_cover.png")
    return [str(config.BRAND_DIR / n) for n in ("logo.png", "profile.png", "pinned_cover.png")]
