"""Render a QWIZLORA long-form (16:9) quiz episode + thumbnail.

Usage: python3 render_long.py OUT_DIR EPISODE_JSON
EPISODE_JSON: {"id": "L001", "title": "...", "thumb_text": "40 QUESTIONS", "thumb_sub": "General Knowledge",
               "rounds": [{"name": "Round 1 · Warm-Up", "questions": [{"q","options","answer","explain"}, ...]}, ...]}
Writes OUT_DIR/video_silent.mp4, OUT_DIR/sfx.wav, OUT_DIR/thumbnail.jpg
"""
import json, math, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT, EP = sys.argv[1], json.load(open(sys.argv[2]))
W, H, FPS = 1920, 1080, 30
NAVY, DEEP = (10, 18, 48), (5, 10, 28)
GOLD, CHAMP = (212, 166, 58), (243, 213, 138)
BLUE, WHITE, RED = (30, 155, 255), (245, 247, 255), (255, 77, 94)
FD = "/usr/share/fonts/opentype/inter/"
_fc = {}
def F(w, s):
    k = (w, max(8, int(s)))
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + f"Inter-{w}.otf", k[1])
    return _fc[k]
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

# ---------- timeline ----------
INTRO, ROUND_CARD, READ, CD, REV, OUTRO = 10.0, 4.0, 3.0, 7.0, 4.5, 15.0
QLEN = READ + CD + REV
segs = []  # (start, end, kind, data)
t = 0.0
segs.append((t, t + INTRO, "intro", None)); t += INTRO
qn = 0; total_q = sum(len(r["questions"]) for r in EP["rounds"])
for ri, r in enumerate(EP["rounds"]):
    segs.append((t, t + ROUND_CARD, "round", (ri, r["name"]))); t += ROUND_CARD
    for q in r["questions"]:
        qn += 1; segs.append((t, t + QLEN, "q", (qn, ri, q))); t += QLEN
segs.append((t, t + OUTRO, "outro", None)); t += OUTRO
END = t

# ---------- background ----------
def make_bg():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    r = np.sqrt((x - .5) ** 2 + ((y - .45) * .6) ** 2)
    tt = np.clip(r * 1.7, 0, 1)[..., None]
    img = Image.fromarray((np.array(NAVY) * (1 - tt) + np.array(DEEP) * tt).astype(np.uint8), "RGB").convert("RGBA")
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); s = 70
    for row in range(-1, H // s + 2):
        for col in range(-1, int(W / (s * 1.5)) + 2):
            cx = col * s * 1.5; cy = row * s * math.sqrt(3) + (col % 2) * s * math.sqrt(3) / 2
            d.polygon([(cx + s * .55 * math.cos(math.pi / 3 * k), cy + s * .55 * math.sin(math.pi / 3 * k)) for k in range(6)], outline=(255, 255, 255, 9))
    img.alpha_composite(lay); return img
BG = make_bg()
random.seed(9)
PARTS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(1.5, 3.5), random.uniform(8, 25)) for _ in range(80)]

def glow(size, fn, blur):
    lay = Image.new("RGBA", size, (0, 0, 0, 0)); fn(ImageDraw.Draw(lay)); return lay.filter(ImageFilter.GaussianBlur(blur))

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        tst = (cur + " " + w).strip()
        if d.textlength(tst, font=font) <= maxw: cur = tst
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def ctext(d, cx, y, text, font, fill, maxw=1500, gap=10):
    for ln in wrap(d, text, font, maxw):
        tw = d.textlength(ln, font=font); d.text((cx - tw / 2, y), ln, font=font, fill=fill); y += font.size + gap
    return y

def ring(img, cx, cy, rad, frac, color, width=16, label=None, lf=None):
    d = ImageDraw.Draw(img, "RGBA"); box = [cx - rad, cy - rad, cx + rad, cy + rad]
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).arc(box, 0, 360, fill=(255, 255, 255, 28), width=width); img.alpha_composite(lay)
    if frac > 0:
        img.alpha_composite(glow(img.size, lambda g: g.arc(box, -90, -90 + 360 * frac, fill=color + (190,), width=width + 10), 12))
        d.arc(box, -90, -90 + 360 * frac, fill=color, width=width)
        a = math.radians(-90 + 360 * frac); sx, sy = cx + rad * math.cos(a), cy + rad * math.sin(a)
        d.ellipse([sx - 10, sy - 10, sx + 10, sy + 10], fill=BLUE)
    if label is not None:
        tw = d.textlength(label, font=lf); d.text((cx - tw / 2, cy - lf.size * .62), label, font=lf, fill=WHITE)

def wordmark(img, cx, y, size, alpha=255):
    d = ImageDraw.Draw(img, "RGBA"); f = F("Black", size)
    w1 = d.textlength("QWIZL", font=f); w2 = d.textlength("RA", font=f); rr = f.size * .40
    x = cx - (w1 + 2 * rr + 8 + w2) / 2
    d.text((x, y), "QWIZL", font=f, fill=GOLD + (alpha,)); ox = x + w1 + rr + 4; oy = y + f.size * .60
    d.arc([ox - rr, oy - rr, ox + rr, oy + rr], -90, 216, fill=GOLD + (alpha,), width=max(3, int(size * .15)))
    a = math.radians(216); sx, sy = ox + rr * math.cos(a), oy + rr * math.sin(a); e = size * .09
    d.ellipse([sx - e, sy - e, sx + e, sy + e], fill=BLUE + (alpha,))
    d.text((ox + rr + 4, y), "RA", font=f, fill=GOLD + (alpha,))

def option(img, x, y, w, letter, text, state, appear):
    if appear <= 0: return
    off = int((1 - ease(appear)) * 300)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = 255 if state != "wrong" else 80; h = 100; x0, x1 = x + off, x + w + off
    if state == "right":
        img.alpha_composite(glow(img.size, lambda g: g.rounded_rectangle([x0, y, x1, y + h], 50, fill=GOLD + (150,)), 20))
        d.rounded_rectangle([x0, y, x1, y + h], 50, fill=GOLD); tc, lc, lf = DEEP, WHITE, DEEP
    else:
        d.rounded_rectangle([x0, y, x1, y + h], 50, fill=(10, 18, 48, int(a * .85)), outline=(30, 155, 255, a), width=3)
        tc, lc, lf = WHITE + (a,), GOLD + (a,), DEEP + (a,)
    d.ellipse([x0 + 14, y + 14, x0 + 86, y + 86], fill=lc)
    fl = F("Black", 40); tw = d.textlength(letter, font=fl); d.text((x0 + 50 - tw / 2, y + 26), letter, font=fl, fill=lf)
    d.text((x0 + 112, y + 24), text, font=F("Bold", 46), fill=tc)
    if state == "right": d.line([(x1 - 85, y + 52), (x1 - 65, y + 72), (x1 - 32, y + 32)], fill=DEEP, width=9)
    img.alpha_composite(lay)

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img, "RGBA")
    for (px, py, pr, sp) in PARTS:
        yy = (py - t * sp) % H; al = int(70 + 60 * math.sin(t * 1.3 + px))
        d.ellipse([px - pr, yy - pr, px + pr, yy + pr], fill=GOLD + (max(0, al),))
    seg = next(s for s in segs if s[0] <= t < s[1]) if t < END else segs[-1]
    st, en, kind, data = seg; k = t - st
    if kind == "intro":
        ring(img, W / 2, 430, 380, ease(k / 1.2), GOLD, 20)
        wordmark(img, W / 2, 330, 100)
        ctext(d, W / 2, 480, "THINK. PLAY. PROVE IT.", F("ExtraBold", 48), WHITE)
        if k > 1.5: ctext(d, W / 2, 830, EP.get("intro_line", f"{total_q} questions · {len(EP['rounds'])} rounds · keep your score!"), F("Bold", 54), CHAMP)
        if k > 3.0: ctext(d, W / 2, 920, "1 point per correct answer. Pause anytime. Comment your final score.", F("SemiBold", 38), WHITE)
    elif kind == "round":
        ri, name = data
        ctext(d, W / 2, 380, f"ROUND {ri + 1}", F("Black", 150 * (0.8 + 0.2 * ease(k / .4))), GOLD)
        ctext(d, W / 2, 580, name.split("·")[-1].strip(), F("ExtraBold", 70), WHITE)
    elif kind == "q":
        n, ri, q = data; rev = READ + CD
        d.text((70, 50), f"QUESTION {n}/{total_q}", font=F("ExtraBold", 40), fill=CHAMP)
        rn = f"ROUND {ri + 1}"; d.text((W - 70 - d.textlength(rn, font=F("ExtraBold", 40)), 50), rn, font=F("ExtraBold", 40), fill=GOLD)
        wordmark(img, W / 2, 40, 46, 200)
        # card
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle([120, 150, W - 120, 400], 36, fill=(255, 255, 255, 20), outline=GOLD + (230,), width=3)
        img.alpha_composite(lay)
        qf = F("ExtraBold", 60); lines = wrap(d, q["q"], qf, 1560)
        ctext(d, W / 2, 275 - len(lines) * 36, q["q"], qf, WHITE, 1560)
        opts = q["options"]; letters = "ABC" if len(opts) == 3 else "TF"
        for j, o in enumerate(opts):
            stt = ("right" if j == q["answer"] else "wrong") if k >= rev else "idle"
            option(img, 160, 460 + j * 125, 1180, letters[j], o, stt, (k - .3 - j * .12) / .3)
        if READ <= k < rev:
            rem = rev - k; col = BLUE if rem <= 3 else GOLD
            ring(img, 1600, 600, 125, rem / CD, col, 16, str(math.ceil(rem)), F("Black", 100))
        elif k < READ:
            ring(img, 1600, 600, 125, ease(k / READ), GOLD, 16, "?", F("Black", 100))
        else:
            ctext(d, W / 2, 880, q["explain"], F("SemiBold", 46), CHAMP, 1600)
        if rev <= k < rev + .15:
            img.alpha_composite(Image.new("RGBA", img.size, (243, 213, 138, int(80 * (1 - (k - rev) / .15)))))
    else:  # outro
        ctext(d, W / 2, 250, "WHAT'S YOUR FINAL SCORE?", F("Black", 96), WHITE)
        bands = [(0.9, "GENIUS 🧠".replace(" 🧠", "")), (0.7, "QUIZ MASTER"), (0.5, "SHARP MIND"), (0, "KEEP PLAYING")]
        y = 420
        for frac, lab in bands:
            lo = math.ceil(frac * total_q); txt = f"{lo}+  ·  {lab}" if frac else f"0–{math.ceil(.5 * total_q) - 1}  ·  {lab}"
            ctext(d, W / 2, y, txt, F("ExtraBold", 52), CHAMP if frac else WHITE); y += 80
        if k > 2: ctext(d, W / 2, 780, "Comment your score · Subscribe for new quizzes every week", F("Bold", 44), WHITE)
        if k > 3: wordmark(img, W / 2, 880, 80)
    return img

if __name__ == "__main__":
    N = int(END * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"{OUT}/video_silent.mp4"], stdin=subprocess.PIPE)
    for n in range(N):
        ff.stdin.write(frame(n / FPS).convert("RGB").tobytes())
        if n % 1800 == 0: print("frame", n, "/", N, flush=True)
    ff.stdin.close(); ff.wait()

    # ---------- sound ----------
    SR = 44100; mix = np.zeros(int(END * SR) + SR)
    def add(sig, at, g=1.0):
        s = int(at * SR); mix[s:s + len(sig)] += sig[:max(0, len(mix) - s)] * g
    def tone(f, dur, decay=6, sq=False):
        tt = np.arange(int(dur * SR)) / SR; w = np.sin(2 * np.pi * f * tt)
        return (np.sign(w) * .4 if sq else w) * np.exp(-decay * tt)
    chime = sum(tone(f, 1.2, 3) for f in (1046.5, 1318.5, 1568, 2093)) * .25
    rng = np.random.default_rng(1); wh = np.convolve(rng.standard_normal(int(.5 * SR)), np.ones(40) / 40, "same") * np.linspace(0, 1, int(.5 * SR)) ** 2 * .5
    beat = 60 / 118; notes = [55, 55, 65.41, 49]; bed = np.zeros_like(mix)
    for b in range(int(END / beat)):
        s = int(b * beat * SR); sig = tone(notes[(b // 4) % 4], beat * .9, 5, True) * .18; bed[s:s + len(sig)] += sig[:len(bed) - s]
    for (st, en, kind, data) in segs:
        if kind == "q": bed[int((st + READ) * SR):int((st + READ + CD) * SR)] *= .35
    mix += bed
    for (st, en, kind, data) in segs:
        if kind in ("round", "intro"): add(tone(55, 1.0, 4) * 1.1, st + .1); add(wh, st)
        if kind == "q":
            add(wh, st - .3, .4)
            for s in range(int(CD)): add(tone(2400 if CD - s <= 3 else 1800, .05, 60) * .5, st + READ + s)
            add(chime, st + READ + CD)
    mix = mix[:int(END * SR)]; mix = mix / (np.max(np.abs(mix)) + 1e-9) * .85
    with wave.open(f"{OUT}/sfx.wav", "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

    # ---------- thumbnail 1280x720 ----------
    th = BG.copy(); d = ImageDraw.Draw(th, "RGBA")
    ring(th, 1560, 560, 300, .78, GOLD, 34, "?", F("Black", 300))
    d.text((90, 140), EP.get("thumb_text", f"{total_q} QUESTIONS"), font=F("Black", 150), fill=WHITE)
    d.text((90, 330), EP.get("thumb_sub", "Can you get them all?"), font=F("Black", 110), fill=GOLD)
    bt = EP.get("thumb_badge", "HOW FAR CAN YOU GET?"); bf = F("Black", 58); bw = d.textlength(bt, font=bf)
    d.rounded_rectangle([90, 520, 90 + bw + 80, 640], 60, fill=RED); d.text((130, 540), bt, font=bf, fill=WHITE)
    wordmark(th, 420, 820, 110)
    th.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{OUT}/thumbnail.jpg", quality=90)
    print("done", round(END, 1), "s")
