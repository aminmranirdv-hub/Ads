"""Render a QWIZLORA picture post: 2 slides (question, answer) at 1080x1350 JPEG.

Usage: python3 render_card.py CARD_JSON OUT_PREFIX
CARD_JSON: {"id":"C001","kind":"QUIZ|TRUE OR FALSE|WHO KNOWS?","category":"Geography",
            "q":"...","options":["..","..",".."],"answer":1,"explain":"..."}
Writes OUT_PREFIX_q.jpg and OUT_PREFIX_a.jpg
"""
import json, math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

C = json.load(open(sys.argv[1])); PRE = sys.argv[2]
W, H = 1080, 1350
NAVY, DEEP, GOLD, CHAMP = (10, 18, 48), (5, 10, 28), (212, 166, 58), (243, 213, 138)
BLUE, WHITE, RED = (30, 155, 255), (245, 247, 255), (255, 77, 94)
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", int(s))

def bg():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    t = np.clip(np.sqrt((x - .5) ** 2 + (y - .4) ** 2) * 1.6, 0, 1)[..., None]
    img = Image.fromarray((np.array(NAVY) * (1 - t) + np.array(DEEP) * t).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA"); rnd = random.Random(C["id"])
    for _ in range(70):
        px, py, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 3.5)
        d.ellipse([px - r, py - r, px + r, py + r], fill=GOLD + (rnd.randint(50, 150),))
    return img

def wrap(d, text, f, mw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= mw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

def ctext(d, y, text, f, fill, mw=900, gap=12):
    for ln in wrap(d, text, f, mw):
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=fill); y += f.size + gap
    return y

def wordmark(img, cx, y, size):
    d = ImageDraw.Draw(img, "RGBA"); f = F("Black", size)
    w1, w2, rr = d.textlength("QWIZL", font=f), d.textlength("RA", font=f), size * .40
    x = cx - (w1 + 2 * rr + 8 + w2) / 2; d.text((x, y), "QWIZL", font=f, fill=GOLD)
    ox, oy = x + w1 + rr + 4, y + size * .60
    d.arc([ox - rr, oy - rr, ox + rr, oy + rr], -90, 216, fill=GOLD, width=max(3, int(size * .15)))
    a = math.radians(216); e = size * .09; sx, sy = ox + rr * math.cos(a), oy + rr * math.sin(a)
    d.ellipse([sx - e, sy - e, sx + e, sy + e], fill=BLUE); d.text((ox + rr + 4, y), "RA", font=f, fill=GOLD)

def header(img, d):
    wordmark(img, W / 2, 60, 64)
    tag = f"{C['kind']} · {C['category'].upper()}"; f = F("ExtraBold", 34); tw = d.textlength(tag, font=f)
    d.rounded_rectangle([(W - tw) / 2 - 30, 160, (W + tw) / 2 + 30, 222], 31, fill=GOLD); d.text(((W - tw) / 2, 171), tag, font=f, fill=DEEP)

def card(img, top, bottom):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle([60, top, W - 60, bottom], 36, fill=(255, 255, 255, 20), outline=GOLD + (230,), width=3)
    img.alpha_composite(lay)

def options(img, y0, state):
    letters = "ABC" if len(C["options"]) == 3 else "TF"
    for j, o in enumerate(C["options"]):
        y = y0 + j * 140; lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        right = state and j == C["answer"]; dim = state and not right; a = 80 if dim else 255
        if right:
            img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 0)))
            d.rounded_rectangle([110, y, W - 110, y + 116], 58, fill=GOLD); tc, lc, lf = DEEP, WHITE, DEEP
        else:
            d.rounded_rectangle([110, y, W - 110, y + 116], 58, fill=(10, 18, 48, 220), outline=(30, 155, 255, a), width=3)
            tc, lc, lf = WHITE + (a,), GOLD + (a,), DEEP + (a,)
        d.ellipse([126, y + 16, 210, y + 100], fill=lc)
        fl = F("Black", 46); d.text((168 - d.textlength(letters[j], font=fl) / 2, y + 30), letters[j], font=fl, fill=lf)
        d.text((240, y + 30), o, font=F("Bold", 50), fill=tc)
        if right: d.line([(W - 200, y + 60), (W - 180, y + 80), (W - 145, y + 38)], fill=DEEP, width=10)
        img.alpha_composite(lay)

def slide(answer):
    img = bg(); d = ImageDraw.Draw(img, "RGBA"); header(img, d)
    card(img, 270, 560); qf = F("ExtraBold", 60); n = len(wrap(d, C["q"], qf, 880))
    ctext(d, 415 - n * 36, C["q"], qf, WHITE, 880)
    options(img, 610, answer); d = ImageDraw.Draw(img, "RGBA")
    yb = 610 + len(C["options"]) * 140 + 30
    if answer:
        ctext(d, yb, C["explain"], F("SemiBold", 44), CHAMP, 900)
        ctext(d, H - 130, "Did you get it right? Tell us in the comments!", F("Bold", 36), WHITE)
    else:
        ctext(d, yb + 10, "Comment your answer · Swipe for it →", F("Bold", 40), CHAMP)
        ctext(d, H - 130, "THINK. PLAY. PROVE IT.", F("ExtraBold", 40), WHITE)
    return img.convert("RGB")

slide(False).save(PRE + "_q.jpg", quality=88)
slide(True).save(PRE + "_a.jpg", quality=88)
print(PRE + "_q.jpg", PRE + "_a.jpg")
