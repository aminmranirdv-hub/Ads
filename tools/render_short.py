#!/usr/bin/env python3
"""ZOOM OUT renderer v2. JSON script -> 1080x1920 MP4 + cover.jpg
Themes, procedural illustrations, camera moves, count-up numbers, progress bar,
twist flash, synthesized SFX and per-theme music. Fully offline (Piper, PIL, numpy, ffmpeg).
Usage: render_short.py script.json out.mp4
"""
import json, math, re, subprocess, sys, wave, os, tempfile, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
# layout: portrait (Shorts) or landscape (long-form, ORIENT=landscape)
L = dict(vy=1000, vr=290, bigv=430, big=820, subv=1470, sub=1080, cap=1660, surf=560, floor=1450, cov=1600, bigsz=150, subsz=46, capsz=78)
if os.environ.get('ORIENT') == 'post':  # 4:5 feed image / carousel slide
    W, H = 1080, 1350
    L = dict(vy=700, vr=220, bigv=250, big=520, subv=1100, sub=720, cap=1240, surf=400, floor=1100, cov=1130, bigsz=130, subsz=46, capsz=60)
if os.environ.get('ORIENT') == 'landscape':
    W, H = 1920, 1080
    L = dict(vy=540, vr=220, bigv=160, big=430, subv=860, sub=620, cap=950, surf=300, floor=860, cov=880, bigsz=130, subsz=44, capsz=64)
HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.join(HERE, "voices", "en_US-ryan-high.onnx")
VOICES = {"space":"en_US-ryan-high","ocean":"en_GB-alan-medium","time":"en_US-ryan-high","money":"en_US-amy-medium"}
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_fc = {}
def F(s):
    s = int(s)
    if s not in _fc: _fc[s] = ImageFont.truetype(FB, s)
    return _fc[s]

THEMES = {
 "space": dict(top=(2, 2, 12), bot=(25, 8, 40), acc=(255, 150, 40), sub=(170, 150, 200), stars=True, chord=(98, 147, 196)),
 "ocean": dict(top=(0, 60, 110), bot=(0, 5, 20), acc=(0, 230, 210), sub=(140, 200, 220), stars=False, bubbles=True, chord=(87, 130, 174)),
 "time":  dict(top=(40, 25, 10), bot=(10, 6, 3), acc=(255, 200, 90), sub=(210, 180, 140), stars=False, dust=True, chord=(110, 139, 165)),
 "money": dict(top=(4, 30, 18), bot=(0, 8, 5), acc=(120, 255, 140), sub=(170, 210, 170), stars=False, dust=True, chord=(130, 164, 196)),
}
WHITE, YEL = (245, 245, 245), (255, 214, 0)

_wm = []
def WM():
    if not _wm: _wm.append(Image.open(os.path.join(HERE, "..", "brand", "watermark-110.png")).resize((70, 70)))
    return _wm[0]

def ease(t): t = max(0., min(1., t)); return 1 - (1 - t) ** 3
def back(t):  # overshoot pop
    t = max(0., min(1., t)); c = 1.7; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

def gradient(top, bot):
    a = np.linspace(0, 1, H)[:, None, None]
    g = (np.array(top) * (1 - a) + np.array(bot) * a).astype(np.uint8)
    return np.repeat(g, W, axis=1)

def tts(text, path):
    subprocess.run([sys.executable, "-m", "piper", "-m", VOICE, "-f", path, "--length-scale", os.environ.get("VOICE_SCALE", "0.92"),
                    "--sentence-silence", "0.12"], input=text.encode(), check=True, capture_output=True)
    with wave.open(path) as w: return w.getnframes() / w.getframerate()

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    return lines + [cur] if cur else lines

def countup(text, p):
    m = re.search(r"[\d,]*\.?\d+", text)
    if not m or p >= 1: return text
    raw = m.group(); val = float(raw.replace(",", "")); dec = len(raw.split(".")[1]) if "." in raw else 0
    v = val * p; s = f"{v:,.{dec}f}" if "," in raw else f"{v:.{dec}f}"
    return text[:m.start()] + s + text[m.end():]

# ---------- procedural illustrations ----------
def glow_layer(size, xy, r, col, strength=2.2):
    g = Image.new("RGB", size, (0, 0, 0)); d = ImageDraw.Draw(g)
    R = r * strength; d.ellipse((xy[0]-R, xy[1]-R, xy[0]+R, xy[1]+R), fill=col)
    return g.filter(ImageFilter.GaussianBlur(R / 2.5))

def planet(im, x, y, r, col, kind="planet"):
    if r < 2:
        ImageDraw.Draw(im).ellipse((x-3, y-3, x+3, y+3), fill=col); return
    if kind == "sun":
        im.paste(Image.blend(im, Image.eval(glow_layer(im.size, (x, y), r, col), lambda v: v), 0.0), (0, 0))
        im_np = np.minimum(255, np.asarray(im).astype(int) + np.asarray(glow_layer(im.size, (x, y), r, col)).astype(int) // 2)
        im.paste(Image.fromarray(im_np.astype(np.uint8)))
    d = ImageDraw.Draw(im)
    steps = 14  # radial shading, light from upper-left
    for i in range(steps):
        k = i / steps; rr = r * (1 - k * 0.85)
        c = tuple(int(min(255, ch * (0.55 + 0.6 * k))) for ch in col)
        ox, oy = -r * 0.3 * k, -r * 0.3 * k
        d.ellipse((x+ox-rr, y+oy-rr, x+ox+rr, y+oy+rr), fill=c)
    if kind == "earth" and r > 20:
        rnd = random.Random(1)
        for _ in range(7):
            a, b = rnd.uniform(-.6, .6) * r, rnd.uniform(-.6, .6) * r; s = rnd.uniform(.12, .28) * r
            d.ellipse((x+a-s, y+b-s*.7, x+a+s, y+b+s*.7), fill=(60, 170, 90))

def mountain(d, x, base, h, w, col=(150, 150, 165)):
    d.polygon([(x - w/2, base), (x - w*.1, base - h*.75), (x, base - h), (x + w*.18, base - h*.8), (x + w/2, base)], fill=col)
    d.polygon([(x - w*.1, base - h*.75), (x, base - h), (x + w*.18, base - h*.8), (x + w*.05, base - h*.82)], fill=(240, 240, 250))

def ship(d, x, y, s, col=(140, 100, 70)):
    d.polygon([(x - s, y), (x + s, y), (x + s*.8, y + s*.35), (x - s*.8, y + s*.35)], fill=col)
    for i in range(4): d.rectangle((x - s*.5 + i*s*.3, y - s*.35, x - s*.4 + i*s*.3, y), fill=(200, 160, 60))

def clock(d, x, y, r, t, col):
    d.ellipse((x-r, y-r, x+r, y+r), outline=col, width=12)
    for i in range(12):
        a = i * math.pi / 6; d.line((x + math.sin(a)*r*.82, y - math.cos(a)*r*.82, x + math.sin(a)*r*.92, y - math.cos(a)*r*.92), fill=col, width=8)
    a1, a2 = t * 6, t * 0.5
    d.line((x, y, x + math.sin(a1)*r*.75, y - math.cos(a1)*r*.75), fill=WHITE, width=10)
    d.line((x, y, x + math.sin(a2)*r*.5, y - math.cos(a2)*r*.5), fill=WHITE, width=16)

def draw_visual(im, s, t, dur, th):
    d = ImageDraw.Draw(im); v = s.get("visual"); p = ease(t / 0.7)
    if v == "planets":  # [[label,size,rgb,kind],...]
        objs = s["objs"]; mx = max(o[1] for o in objs); base = L['vr']
        xs = [W * (i + 1) / (len(objs) + 1) for i in range(len(objs))]
        if len(objs) == 2 and objs[0][1] / objs[1][1] > 20: xs = [W * .38, W * .86]
        for (lab, size, col, kind), x in zip(objs, xs):
            r = base * (size / mx) * back(t / 0.6)
            planet(im, x, L['vy'], r, tuple(col), kind)
            ImageDraw.Draw(im).text((x, L['vy'] + max(r, 14) + 36), lab, font=F(42), fill=WHITE, anchor="mt")
    elif v == "distance":  # two dots with an expanding ruler line
        x0, x1 = 120, 120 + (W - 240) * p
        planet(im, x0, L['vy'], 8, (60, 140, 255)); d.line((x0, L['vy'], x1, L['vy']), fill=th["acc"], width=6)
        for k in range(1, 11):
            if x0 + (W-240)*k/10 <= x1: d.line((x0 + (W-240)*k/10, L['vy']-15, x0 + (W-240)*k/10, L['vy']+15), fill=th["sub"], width=4)
        planet(im, x1, L['vy'], 40, (255, 190, 40), "sun")
    elif v == "depth":  # sea surface, mountain sinking into trench
        surf = L['surf']; floor = L['floor']; depth_px = floor - surf
        d.rectangle((0, 0, W, surf), fill=(90, 150, 210))
        d.line((0, surf, W, surf), fill=WHITE, width=4)
        sink = s.get("sink", 0) * ease(t / max(dur, .1)); eh = depth_px * 8849 / 10935
        mountain(d, W * .4, floor, eh * p, 520)
        if s.get("ship"): ship(d, W * .75, surf + depth_px * 3800 / 10935, 70)
        d.rectangle((0, floor, W, floor + 20), fill=(40, 30, 25))
        for k, lab in [(0, "0 m"), (.5, "5,467 m"), (1, "10,935 m")]:
            d.text((W - 30, surf + depth_px * k), lab, font=F(30), fill=th["sub"], anchor="rm")
    elif v == "clock":
        clock(d, W / 2, L['vy'], int(L['vr'] * .97), t * s.get("speed", 1), th["acc"])
    elif v == "fakeout":
        q = F(400); d.text((W/2 + random.uniform(-6, 6), L['vy']), "?", font=q, fill=th["acc"], anchor="mm")

def particles(d, th, t, seed=3):
    r = random.Random(seed)
    for _ in range(140):
        x, y, b = r.randrange(W), r.randrange(H), r.random()
        if th.get("stars"):
            yy = (y + t * 15 * (.3 + b)) % H; c = int(70 + 150 * b * (0.7 + 0.3 * math.sin(t * 3 + x))); d.point((x, yy), fill=(c, c, c))
            if b > .97: d.ellipse((x-2, yy-2, x+2, yy+2), fill=(c, c, c))
        elif th.get("bubbles"):
            yy = (y - t * 60 * (.3 + b)) % H; rr = 2 + 5 * b; d.ellipse((x-rr, yy-rr, x+rr, yy+rr), outline=(120, 200, 230))
        elif th.get("dust"):
            yy = (y + math.sin(t + x) * 20) % H; c = int(60 + 90 * b); d.point((x, yy), fill=(c, int(c * .85), int(c * .5)))

def frame(bg, s, t, dur, words, th, brand, gt, gdur, twist):
    im = Image.fromarray(bg.copy()); d = ImageDraw.Draw(im)
    particles(d, th, gt)
    draw_visual(im, s, t, dur, th); d = ImageDraw.Draw(im)
    p = ease(t / 0.7)
    if s.get("big"):
        txt = countup(s["big"], ease(t / 0.9)) if s.get("count") else s["big"]
        sz = L['bigsz'] if len(s["big"]) < 9 else int(L['bigsz'] * .73); y = L['bigv'] if s.get("visual") else L['big']
        f = F(sz * (0.6 + 0.4 * back(t / 0.5)))
        for i, ln in enumerate(wrap(d, txt, f, W - 100)):
            d.text((W/2, y + i * sz * 1.05), ln, font=f, fill=th["acc"], anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    if s.get("sub") and t > 0.3:
        f = F(L['subsz']); y = L['subv'] if s.get("visual") else L['sub']
        for i, ln in enumerate(wrap(d, s["sub"], f, W - 160)):
            d.text((W/2, y + i * 60), ln, font=f, fill=th["sub"], anchor="mm")
    if words and words[0]:  # karaoke captions timed by Whisper
        WT, now = words
        idx = max([k for k, w_ in enumerate(WT) if w_[0] <= now + 0.05] or [0])
        if now <= WT[idx][1] + 0.6:
            c0 = idx - idx % 3; chunk = WT[c0:c0 + 3]; f = F(L['capsz'])
            tot = sum(d.textlength(w_[2] + " ", font=f) for w_ in chunk); x = (W - tot) / 2
            for j, w_ in enumerate(chunk):
                on = c0 + j == idx
                d.text((x, L['cap'] - (8 if on else 0)), w_[2], font=f, fill=YEL if on else WHITE, stroke_width=7, stroke_fill=(0, 0, 0))
                x += d.textlength(w_[2] + " ", font=f)
    d.rectangle((0, 0, W * gt / gdur, 12), fill=th["acc"])  # progress bar
    d.text((W/2 + 40, 80), brand, font=F(38), fill=th["sub"], anchor="mm")
    wm = WM(); im.paste(wm, (int(W/2 - d.textlength(brand, font=F(38))/2 - 50), 45), wm)
    if twist and t < 0.25:  # flash on the twist
        a = 1 - t / 0.25; im = Image.blend(im, Image.new("RGB", (W, H), WHITE), 0.6 * a)
    # camera: slow push-in + shake on twist
    z = 1 + 0.06 * (t / max(dur, .1))
    if twist and t < 0.5: z += 0.03 * math.sin(t * 60) * (1 - t / 0.5)
    cw, ch = W / z, H / z; ox, oy = (W - cw) / 2, (H - ch) / 2
    return im.crop((int(ox), int(oy), int(ox + cw), int(oy + ch))).resize((W, H), Image.BILINEAR)

def ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)

def make_audio(tmp, durs, th):
    total = sum(durs); c = th["chord"]
    subprocess.run([sys.executable, os.path.join(HERE, "music_gen.py"), th["name"], str(total + 1), f"{tmp}/music.wav"], check=True)
    ff("-f", "lavfi", "-i", "anoisesrc=d=0.45:c=white", "-af", "highpass=f=400,lowpass=f=3500,afade=in:d=0.3,afade=out:st=0.3:d=0.15,volume=0.35", "-ar", "22050", "-ac", "1", f"{tmp}/whoosh.wav")
    ff("-f", "lavfi", "-i", "sine=f=55:d=0.9", "-af", "afade=out:st=0.05:d=0.85,volume=2.5", "-ar", "22050", "-ac", "1", f"{tmp}/boom.wav")
    inputs, filt, t0 = [], [], 0.0
    for i, dur in enumerate(durs):
        sfx = "boom" if i == len(durs) - 1 else "whoosh"
        inputs += ["-i", f"{tmp}/{sfx}.wav"]; ms = int(max(0, t0 - (0.2 if sfx == "whoosh" else 0)) * 1000)
        filt.append(f"[{i+2}]adelay={ms}[s{i}]"); t0 += dur
    mix = "".join(f"[s{i}]" for i in range(len(durs)))
    ff("-i", f"{tmp}/voice.wav", "-i", f"{tmp}/music.wav", *inputs, "-filter_complex",
       ";".join(filt) + f";[0]volume=1.7[v];[1]volume=0.35[m];[v][m]{mix}amix={len(durs)+2}:duration=first:normalize=0,alimiter=limit=0.89[a]", "-map", "[a]", f"{tmp}/mix.wav")

def load16k(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def main(src, out):
    global VOICE
    sc = json.load(open(src)); th = dict(THEMES[sc.get("theme", "space")], name=sc.get("theme", "space"))
    VOICE = os.path.join(HERE, "voices", sc.get("voice", VOICES[th["name"]]) + ".onnx"); brand = sc.get("brand", "ZOOM OUT")
    tmp = tempfile.mkdtemp(); durs = []
    with open(f"{tmp}/list.txt", "w") as fh:
        ff("-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", "0.25", f"{tmp}/pad.wav")
        for i, s in enumerate(sc["scenes"]):
            p = f"{tmp}/s{i}.wav"; durs.append(tts(s["say"], p) + 0.25)
            fh.write(f"file '{p}'\nfile '{tmp}/pad.wav'\n")
    ff("-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-ar", "22050", "-ac", "1", f"{tmp}/voice.wav")
    make_audio(tmp, durs, th)
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(load16k(f"{tmp}/voice.wav"), word_timestamps=True)
    WT = [(w.start, w.end, w.word.strip()) for sg in segs for w in sg.words]
    bg = gradient(th["top"], th["bot"]); gdur = sum(durs); gt = 0.0
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-i", f"{tmp}/mix.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", os.environ.get("CRF", "20"), "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-shortest", out], stdin=subprocess.PIPE)
    n = len(sc["scenes"])
    for i, (s, dur) in enumerate(zip(sc["scenes"], durs)):
        words = s["say"].split()
        for k in range(int(dur * FPS)):
            t = k / FPS
            enc.stdin.write(frame(bg, s, t, dur - 0.25, (WT, gt + t), th, brand, gt + t, gdur, i == n - 1).tobytes())
        gt += dur
    enc.stdin.close(); enc.wait()
    # cover: hook frame + big hook text
    c = frame(bg, sc["scenes"][0], 1.0, 2, None, th, brand, 0.1, 1, False); d = ImageDraw.Draw(c)
    for i, ln in enumerate(wrap(d, sc.get("cover", sc["title"]).upper(), F(96), W - 120)):
        d.text((W/2, L['cov'] + i * 110), ln, font=F(96), fill=YEL, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    c.convert("RGB").save(out.replace(".mp4", "-cover.jpg"), quality=90)
    chap, t0 = ["0:00 Intro"], 0.0
    for s_, d_ in zip(sc["scenes"], durs):
        if str(s_.get("big", "")).startswith("Chapter"): chap.append(f"{int(t0//60)}:{int(t0%60):02d} {s_.get('sub', s_['big'])}")
        t0 += d_
    if len(chap) > 2: json.dump(chap, open(out.replace(".mp4", ".chapters.json"), "w"))
    print(f"{out}: {gdur:.1f}s")

if __name__ == "__main__": main(*sys.argv[1:3])
