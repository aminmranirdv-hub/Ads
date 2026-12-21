"""Render QWIZLORA Episode 001 (LEVEL UP #1) as a 1080x1920 MP4.

Usage: python3 render_ep001.py OUT_DIR
Produces OUT_DIR/video_silent.mp4 and OUT_DIR/sfx.wav; mux with ffmpeg.
"""
import math, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
W, H, FPS = 1080, 1920, 30
NAVY, DEEP = (10, 18, 48), (5, 10, 28)
GOLD, CHAMP = (212, 166, 58), (243, 213, 138)
BLUE, WHITE, RED = (30, 155, 255), (245, 247, 255), (255, 77, 94)
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", max(8, int(s)))

# ---------------- episode data ----------------
LEVELS = [
    # (question, options, correct index, explanation, countdown s, start)
    ("What's the largest planet in our solar system?", ["Mars", "Jupiter", "Saturn"], 1,
     "More than 1,300 Earths could fit inside it.", 4, 8),
    ("Which is the largest ocean on Earth?", ["Atlantic", "Indian", "Pacific"], 2,
     "It covers about a third of Earth's surface.", 4, 16),
    ("Plants absorb which gas to make their food?", ["Oxygen", "Carbon dioxide", "Nitrogen"], 1,
     "And they give us oxygen in return.", 4, 24),
    ("How many bones are in the adult human body?", ["186", "206", "226"], 1,
     "Babies start with about 300. Many fuse as we grow.", 5, 32),
    ("What is the only mammal that can truly fly?", ["Flying squirrel", "Bat", "Sugar glider"], 1,
     "Flying squirrels and sugar gliders only glide.", 5, 41),
    ("TRUE or FALSE: Botanically, a banana is a berry.", ["TRUE", "FALSE"], 0,
     "And a strawberry? Technically not a berry!", 5, 50),
    ("Which letter appears in NO U.S. state name?", ["J", "Q", "Z"], 1,
     "Not one of the 50 states uses the letter Q.", 6, 59),
    ("What is the national animal of Scotland?", ["Red deer", "Golden eagle", "Unicorn"], 2,
     "A Scottish symbol for centuries, still on the Royal Coat of Arms.", 6, 69),
]
READ = 2.0
END = 84.0
CTA = 79.0

# ---------------- helpers ----------------
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def overshoot(t):
    t = max(0, min(1, t)); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=font) <= maxw: cur = test
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def ctext(d, y, text, font, fill, maxw=920, gap=12):
    for ln in wrap(d, text, font, maxw):
        tw = d.textlength(ln, font=font)
        d.text(((W - tw) / 2, y), ln, font=font, fill=fill)
        y += font.size + gap
    return y

# ---------------- static background ----------------
def make_bg():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    r = np.sqrt((x - .5) ** 2 + (y - .38) ** 2)
    t = np.clip(r * 1.6, 0, 1)[..., None]
    arr = np.array(NAVY) * (1 - t) + np.array(DEEP) * t
    img = Image.fromarray(arr.astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img, "RGBA")
    s = 70  # faint hex grid
    for row in range(-1, H // s + 2):
        for col in range(-1, W // s + 2):
            cx = col * s * 1.5; cy = row * s * math.sqrt(3) + (col % 2) * s * math.sqrt(3) / 2
            pts = [(cx + s * .55 * math.cos(math.pi / 3 * k), cy + s * .55 * math.sin(math.pi / 3 * k)) for k in range(6)]
            d.polygon(pts, outline=(255, 255, 255, 9))
    return img
BG = make_bg()
random.seed(7)
PARTS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(1.5, 4), random.uniform(8, 30)) for _ in range(70)]

def glow_layer(size, draw_fn, blur):
    lay = Image.new("RGBA", size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(lay)); return lay.filter(ImageFilter.GaussianBlur(blur))

# ---------------- drawing pieces ----------------
def ring(img, cx, cy, rad, frac, color, width=18, label=None, lfont=None):
    d = ImageDraw.Draw(img, "RGBA")
    box = [cx - rad, cy - rad, cx + rad, cy + rad]
    d.arc(box, 0, 360, fill=(255, 255, 255, 30), width=width)
    if frac > 0:
        g = glow_layer(img.size, lambda gd: gd.arc(box, -90, -90 + 360 * frac, fill=color + (200,), width=width + 10), 14)
        img.alpha_composite(g)
        d.arc(box, -90, -90 + 360 * frac, fill=color + (255,), width=width)
        a = math.radians(-90 + 360 * frac)
        sx, sy = cx + rad * math.cos(a), cy + rad * math.sin(a)
        d.ellipse([sx - 12, sy - 12, sx + 12, sy + 12], fill=BLUE + (255,))
    if label is not None:
        tw = d.textlength(label, font=lfont)
        d.text((cx - tw / 2, cy - lfont.size * .62), label, font=lfont, fill=WHITE)

def logo(img, x, y, scale=1.0, alpha=255):
    d = ImageDraw.Draw(img, "RGBA")
    f = F("Black", int(54 * scale))
    parts = ["QWIZL", "RA"]
    w1 = d.textlength(parts[0], font=f); rr = f.size * .40
    d.text((x, y), parts[0], font=f, fill=GOLD + (alpha,))
    ox = x + w1 + rr + 4 * scale; oy = y + f.size * .60
    d.arc([ox - rr, oy - rr, ox + rr, oy + rr], -60, 250, fill=GOLD + (alpha,), width=max(3, int(9 * scale)))
    d.ellipse([ox + rr * .45 - 6 * scale, oy - rr * .95 - 6 * scale, ox + rr * .45 + 6 * scale, oy - rr * .95 + 6 * scale], fill=BLUE + (alpha,))
    d.text((ox + rr + 4 * scale, y), parts[1], font=f, fill=GOLD + (alpha,))
    return ox + rr + 4 * scale + d.textlength(parts[1], font=f) - x

def logo_center(img, y, scale, alpha=255):
    tmp = Image.new("RGBA", (10, 10)); w = logo(tmp, 0, 0, scale, 0)
    logo(img, (W - w) / 2, y, scale, alpha)

def card(img, top, bottom, alpha=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([60, top, W - 60, bottom], 36, fill=(255, 255, 255, int(20 * alpha)), outline=GOLD + (int(230 * alpha),), width=3)
    img.alpha_composite(lay)

def badge(img, text, color=GOLD):
    d = ImageDraw.Draw(img, "RGBA"); f = F("ExtraBold", 38)
    tw = d.textlength(text, font=f); x1 = W - 70; x0 = x1 - tw - 60; y0, y1 = 200, 262
    d.polygon([(x0, (y0 + y1) / 2), (x0 + 22, y0), (x1 - 22, y0), (x1, (y0 + y1) / 2), (x1 - 22, y1), (x0 + 22, y1)], fill=color + (255,))
    d.text((x0 + 30, y0 + 9), text, font=f, fill=DEEP)

def score(img, n):
    d = ImageDraw.Draw(img, "RGBA"); f = F("Bold", 36)
    d.rounded_rectangle([70, 1520, 360, 1590], 35, fill=(5, 10, 28, 200), outline=GOLD + (180,), width=2)
    d.text((100, 1535), f"LEVEL {n}/8", font=f, fill=CHAMP)

def option(img, y, letter, text, state, appear):
    # state: idle, wrong, right
    if appear <= 0: return
    off = int((1 - ease(appear)) * 400)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = 255 if state != "wrong" else 80
    x0, x1, h = 110 + off, W - 110 + off, 118
    if state == "right":
        g = glow_layer(img.size, lambda gd: gd.rounded_rectangle([x0, y, x1, y + h], 59, fill=GOLD + (160,)), 22)
        img.alpha_composite(g)
        d.rounded_rectangle([x0, y, x1, y + h], 59, fill=GOLD + (255,))
        tc, lc, lf = DEEP, WHITE, DEEP
    else:
        d.rounded_rectangle([x0, y, x1, y + h], 59, fill=(10, 18, 48, int(a * .85)), outline=(30, 155, 255, a), width=3)
        tc, lc, lf = WHITE + (a,), GOLD + (a,), DEEP + (a,)
    d.ellipse([x0 + 16, y + 16, x0 + 102, y + 102], fill=lc)
    fl = F("Black", 48); tw = d.textlength(letter, font=fl)
    d.text((x0 + 59 - tw / 2, y + 30), letter, font=fl, fill=lf)
    ft = F("Bold", 52); d.text((x0 + 130, y + 30), text, font=ft, fill=tc)
    if state == "right":
        d.line([(x1 - 95, y + 62), (x1 - 75, y + 82), (x1 - 40, y + 40)], fill=DEEP, width=10)
    img.alpha_composite(lay)

# ---------------- frame composer ----------------
def frame(t):
    img = BG.copy().convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    for (px, py, pr, sp) in PARTS:  # drifting gold dust
        yy = (py - t * sp) % H
        al = int(70 + 60 * math.sin(t * 1.3 + px))
        d.ellipse([px - pr, yy - pr, px + pr, yy + pr], fill=GOLD + (max(0, al),))

    if t < 3.0:  # HOOK
        k = t
        ring(img, W / 2, 760, 330, ease(min(1, k / 0.6)) * (1 - max(0, k - 2.4) / 0.6 * 0), GOLD, 22)
        f1, f2 = F("Black", 150), F("Black", 76)
        if k > 0.15:
            s = overshoot((k - .15) / .35)
            ff = F("Black", max(10, int(128 * s)))
            tw = d.textlength("8 LEVELS.", font=ff); d.text(((W - tw) / 2, 760 - ff.size * .6), "8 LEVELS.", font=ff, fill=WHITE)
        if k > 0.9:
            ctext(d, 1180, "Most people crash", f2, WHITE)
        if k > 1.3:
            ff = F("Black", 92); tw = d.textlength("at LEVEL 5.", font=ff)
            d.text(((W - tw) / 2, 1280), "at LEVEL 5.", font=ff, fill=RED if int(k * 6) % 2 == 0 else CHAMP)
        if k > 2.0:
            ctext(d, 1430, "Where will YOU stop?", F("Bold", 64), CHAMP)
        return img

    if t < 8.0:  # INTRO
        k = t - 3
        logo_center(img, 620, 2.0 * overshoot(min(1, k / .5)) if k < .5 else 2.0)
        ctext(d, 820, "THINK. PLAY. PROVE IT.", F("ExtraBold", 54), WHITE)
        if k > 1.2:
            ctext(d, 1000, "1 point per level.", F("Bold", 64), CHAMP)
        if k > 2.0:
            ctext(d, 1090, "Keep score. Think fast.", F("Bold", 64), CHAMP)
        if k > 3.0:
            ctext(d, 1250, "LET'S GO!", F("Black", 120), GOLD)
        score(img, 0)
        return img

    if t < CTA:  # LEVELS
        i = max(j for j, L in enumerate(LEVELS) if L[5] <= t)
        q, opts, ci, expl, cd, st = LEVELS[i]
        nxt = LEVELS[i + 1][5] if i + 1 < len(LEVELS) else CTA
        k = t - st; reveal = READ + cd
        logo(img, 70, 205, 0.8, 200)
        final = i == 7
        badge(img, "FINAL LEVEL" if final else f"LEVEL {i+1:02d}", RED if i == 4 else GOLD)
        if i == 4 and k < 1.5:
            ctext(d, 290, "⚠ CRASH ZONE" if False else "CRASH ZONE", F("Black", 46), RED)
        if final and k < READ:
            ctext(d, 290, "This one surprises everyone.", F("Bold", 44), CHAMP)
        # question card
        ca = ease(k / .3)
        card(img, 360, 700, ca)
        qf = F("ExtraBold", 62)
        lines = wrap(d, q, qf, 860)
        yq = 530 - (len(lines) * 74) / 2
        if k > .1:
            ctext(d, yq, q, qf, WHITE, 860)
        # options
        oy0 = 760
        for j, o in enumerate(opts):
            st8 = "idle"
            if k >= reveal: st8 = "right" if j == ci else "wrong"
            option(img, oy0 + j * 140, "ABC"[j] if len(opts) == 3 else ["T", "F"][j], o, st8, (k - .35 - j * .12) / .3)
        # countdown ring
        ry = 1260 if len(opts) == 3 else 1140
        if READ <= k < reveal:
            rem = reveal - k; frac = rem / cd
            col = BLUE if rem <= 3 else GOLD
            pulse = 1 + .03 * (1 - (rem % 1)) if rem <= 3 else 1
            ring(img, W / 2, ry + 90, int(110 * pulse), frac, col, 16, str(math.ceil(rem)), F("Black", 96))
        elif k < READ:
            ring(img, W / 2, ry + 90, 110, ease(k / READ), GOLD, 16, "?", F("Black", 96))
        else:
            ctext(d, ry + 10, expl, F("SemiBold", 48), CHAMP, 900)
        # punch flash on reveal
        if reveal <= k < reveal + .15:
            img.alpha_composite(Image.new("RGBA", img.size, (243, 213, 138, int(90 * (1 - (k - reveal) / .15)))))
        score(img, i + (1 if k >= reveal else 0))
        if final and k >= reveal:  # confetti
            rnd = random.Random(3)
            for _ in range(90):
                cx = rnd.uniform(0, W); sp = rnd.uniform(300, 700); ph = rnd.uniform(0, 6)
                cy = -50 + (k - reveal) * sp + rnd.uniform(-300, 0)
                cx += 30 * math.sin((k - reveal) * 4 + ph)
                d.rectangle([cx, cy, cx + 14, cy + 24], fill=rnd.choice([GOLD, CHAMP, BLUE, WHITE]))
        return img

    # CTA
    k = t - CTA
    ctext(d, 520, "WHAT LEVEL", F("Black", 110), WHITE)
    ctext(d, 650, "DID YOU REACH?", F("Black", 96), WHITE)
    n = min(8, int(k / .25))
    ring(img, W / 2, 1000, 150, n / 8, GOLD, 20, f"{n}/8", F("Black", 90))
    if k > 1.2:
        ctext(d, 1220, "Comment your score 👇".replace(" 👇", " below"), F("Bold", 60), CHAMP)
    if k > 2.0:
        logo_center(img, 1390, 1.3)
        ctext(d, 1500, "THINK. PLAY. PROVE IT.", F("ExtraBold", 50), WHITE)
    return img

# ---------------- render video ----------------
N = int(END * FPS)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", f"{OUT}/video_silent.mp4"],
                      stdin=subprocess.PIPE)
for n in range(N):
    ff.stdin.write(frame(n / FPS).convert("RGB").tobytes())
    if n % 300 == 0: print("frame", n, "/", N, flush=True)
ff.stdin.close(); ff.wait()

# ---------------- sound design (synthesised, royalty-free) ----------------
SR = 48000
mix = np.zeros(int(END * SR) + SR)
def add(sig, at, gain=1.0):
    s = int(at * SR); mix[s:s + len(sig)] += sig[:len(mix) - s] * gain
def tone(f, dur, decay=6, kind="sine"):
    tt = np.arange(int(dur * SR)) / SR
    w = np.sin(2 * np.pi * f * tt) if kind == "sine" else np.sign(np.sin(2 * np.pi * f * tt)) * .4
    return w * np.exp(-decay * tt)
def tick(hi=False): return tone(2400 if hi else 1800, .05, 60) * .5
def chime(): return sum(tone(f, 1.2, 3) for f in (1046.5, 1318.5, 1568, 2093)) * .25
def whoosh(dur=1.0):
    n = np.random.default_rng(1).standard_normal(int(dur * SR)); env = np.linspace(0, 1, len(n)) ** 2
    return np.convolve(n, np.ones(40) / 40, "same") * env * .5
def boom(): return tone(55, 1.0, 4) * 1.2
def sonic_logo():
    s = np.zeros(int(1.4 * SR))
    for j, f in enumerate((523.25, 659.25, 783.99)):
        p = tone(f, .4, 10, "square"); st = int(j * .18 * SR); s[st:st + len(p)] += p
    c = chime(); st = int(.6 * SR); s[st:st + len(c)] += c[:len(s) - st]
    return s

# music bed: 124 BPM bass + hat pattern
beat = 60 / 124
bass_notes = [55, 55, 65.41, 49]
for b in range(int(END / beat)):
    tb = b * beat; bar = (b // 4) % 4
    add(tone(bass_notes[bar], beat * .9, 5, "square") * .25, tb)
    add(tone(bass_notes[bar] * 4, beat * .5, 9) * .08, tb + beat / 2)
    add(np.random.default_rng(b).standard_normal(int(.03 * SR)) * np.exp(-np.arange(int(.03 * SR)) / 200) * .08, tb + beat / 2)
music_mask = np.ones_like(mix)
for (_, _, _, _, cd, st) in LEVELS:  # duck music in countdowns
    a, b = int((st + READ) * SR), int((st + READ + cd) * SR); music_mask[a:b] = .4
music = mix * music_mask; mix[:] = music

add(boom(), 0.15); add(whoosh(.6), 0.0, .7)
add(sonic_logo(), 3.0)
for i, (_, _, _, _, cd, st) in enumerate(LEVELS):
    add(whoosh(.4), st - .3, .5)
    if i == 4: add(tone(880, .25, 2, "square") * .3, st); add(tone(880, .25, 2, "square") * .3, st + .35)
    for s in range(cd):
        add(tick(cd - s <= 3), st + READ + s)
    rv = st + READ + cd
    add(whoosh(.5), rv - .5, .5)
    add(chime(), rv, 1.6 if i == 7 else 1.0)
    if i == 7: add(boom(), rv)
add(sonic_logo(), CTA + 2.0)

mix = mix[:int(END * SR)]
mix = mix / (np.max(np.abs(mix)) + 1e-9) * .85
pcm = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
with wave.open(f"{OUT}/sfx.wav", "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm.tobytes())
print("done")
