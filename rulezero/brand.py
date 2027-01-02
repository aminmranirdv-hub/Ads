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
    if OFFICIAL_LOGO.exists():
        b = _circle(OFFICIAL_LOGO, 640); img.paste(b, ((W - 640) // 2, 380), b)
    else:
        mark(d, W / 2, 700, 260, 60)
    for i, (txt, col) in enumerate(((line1, BONE), (line2, SIGNAL))):
        f = _f("display", 78)
        d.text(((W - d.textlength(txt, font=f)) / 2, 1120 + i * 100), txt, font=f, fill=col)
    f = _f("bold", 44)
    t = "Would you survive?"
    d.text(((W - d.textlength(t, font=f)) / 2, 1360), t, font=f, fill=BONE)
    img.save(path)


OFFICIAL_LOGO = config.BRAND_DIR / "official_logo.png"      # owner-supplied master logo
OFFICIAL_BANNER = config.BRAND_DIR / "official_banner.png"  # owner-supplied banner


def _circle(src, size):
    im = Image.open(src).convert("RGBA").resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255)
    im.putalpha(m)
    return im


def end_card_still(path):
    """9:16 end card built from the official logo: circular badge + tagline on void."""
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), VOID)
    d = ImageDraw.Draw(img)
    for r in range(620, 0, -8):  # red glow behind the badge
        t = 1 - r / 620
        d.ellipse([W / 2 - r, 820 - r, W / 2 + r, 820 + r], fill=(int(11 + 110 * t ** 3), 11, 16))
    badge = _circle(OFFICIAL_LOGO, 820)
    img.paste(badge, ((W - 820) // 2, 820 - 410), badge)
    for i, (txt, col, size) in enumerate((("EVERY WORLD HAS ONE IMPOSSIBLE RULE.", BONE, 44), ("Follow for the next one.", SIGNAL, 54))):
        f = _f("display" if i else "bold", size)
        d.text(((W - d.textlength(txt, font=f)) / 2, 1330 + i * 90), txt, font=f, fill=col)
    img.save(path)


def build_all():
    config.BRAND_DIR.mkdir(exist_ok=True)
    out = []
    if OFFICIAL_LOGO.exists():
        Image.open(OFFICIAL_LOGO).convert("RGB").resize((1080, 1080), Image.LANCZOS).save(config.BRAND_DIR / "profile.png")
        _circle(OFFICIAL_LOGO, 1080).save(config.BRAND_DIR / "logo_badge.png")
        end_card_still(config.BRAND_DIR / "end_card.png")
        out += ["profile.png", "logo_badge.png", "end_card.png"]
    else:  # fallback: generated broken-ring mark
        logo(config.BRAND_DIR / "logo.png"); profile(config.BRAND_DIR / "profile.png")
        out += ["logo.png", "profile.png"]
    cover(config.BRAND_DIR / "pinned_cover.png")
    out.append("pinned_cover.png")
    return [str(config.BRAND_DIR / n) for n in out]
