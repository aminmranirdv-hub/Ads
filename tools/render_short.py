#!/usr/bin/env python3
"""Zoom Out: own short-video renderer. JSON script -> 1080x1920 MP4.
Offline only: Piper TTS for narration, PIL for original procedural visuals, ffmpeg for encoding.
Usage: render_short.py script.json out.mp4
"""
import json, math, subprocess, sys, wave, os, tempfile, random
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.join(HERE, "voices", "en_US-ryan-high.onnx")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = lambda s: ImageFont.truetype(FB, s)
BG, ACC, WHITE, DIM = (8, 10, 24), (0, 220, 255), (245, 245, 245), (120, 130, 160)

def tts(text, path):
    subprocess.run([sys.executable, "-m", "piper", "-m", VOICE, "-f", path, "--length-scale", "0.92",
                    "--sentence-silence", "0.15"], input=text.encode(), check=True, capture_output=True)
    with wave.open(path) as w: return w.getnframes() / w.getframerate()

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    return lines + [cur] if cur else lines

def stars(seed):
    r = random.Random(seed); return [(r.randrange(W), r.randrange(H), r.random()) for _ in range(160)]

def frame(scene, t, dur, words, starfield, brand):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x, y, b in starfield:  # slow parallax drift
        yy = (y + t * 20 * (0.3 + b)) % H; c = int(60 + 120 * b); d.point((x, yy), fill=(c, c, c + 20))
    p = ease(t / 0.6)
    # circles (scale comparison), largest drawn first
    circ = scene.get("circles", [])
    if circ:
        mx = max(c[1] for c in circ); base = 300
        zoom = 1 + scene.get("zoom", 0) * ease(t / max(dur, 0.1))
        xs = [W * (i + 1) / (len(circ) + 1) for i in range(len(circ))]
        for (label, size, col), x in sorted(zip(circ, xs), key=lambda z: -z[0][1]):
            r = max(3, base * (size / mx) * p / zoom ** (0 if size == mx else 0.5))
            cy = 1000; col = tuple(col)
            d.ellipse((x - r, cy - r, x + r, cy + r), fill=col)
            d.text((x, cy + max(r, 20) + 40), label, font=F(40), fill=WHITE, anchor="mt")
    # vertical bar scene (depth / height)
    bars = scene.get("bars", [])
    if bars:
        mx = max(b[1] for b in bars); top, bot = 560, 1320
        n = len(bars)
        for i, (label, val, col) in enumerate(bars):
            x0 = 140 + i * (800 / n); x1 = x0 + 800 / n - 40
            h = (bot - top) * (val / mx) * ease((t - i * 0.25) / 0.8)
            d.rectangle((x0, top, x1, top + h), fill=tuple(col))
            d.text(((x0 + x1) / 2, top - 20), label, font=F(34), fill=WHITE, anchor="mb")
    # big headline
    if scene.get("big"):
        s = 150 if len(scene["big"]) < 9 else 105
        y = 480 if (circ or bars) else 760
        if bars: y = 330
        f = F(int(s * (0.7 + 0.3 * p)))
        for i, ln in enumerate(wrap(d, scene["big"], f, W - 120)):
            d.text((W / 2, y + i * s * 1.05), ln, font=f, fill=ACC, anchor="mm")
    if scene.get("sub"):
        f = F(48); y = (1420 if (circ or bars) else 1020)
        for i, ln in enumerate(wrap(d, scene["sub"], f, W - 160)):
            d.text((W / 2, y + i * 62), ln, font=f, fill=DIM, anchor="mm")
    # karaoke captions: 3-word chunks, active word highlighted
    if words:
        idx = min(len(words) - 1, int(len(words) * t / dur)); c0 = idx - idx % 3
        chunk = words[c0:c0 + 3]; f = F(76)
        tot = sum(d.textlength(w_ + " ", font=f) for w_ in chunk); x = (W - tot) / 2
        for j, w_ in enumerate(chunk):
            col = (255, 214, 0) if c0 + j == idx else WHITE
            d.text((x, 1640), w_, font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0)); x += d.textlength(w_ + " ", font=f)
    d.text((W / 2, 90), brand, font=F(38), fill=DIM, anchor="mm")
    return im

def music(path, dur):  # original ambient pad synthesized from sine tones (no licensing issues)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
        f"sine=f=110:d={dur}", "-f", "lavfi", "-i", f"sine=f=164.8:d={dur}", "-f", "lavfi", "-i", f"sine=f=220:d={dur}",
        "-filter_complex", "[0][1][2]amix=3,volume=0.10,tremolo=f=0.2:d=0.5,afade=in:d=1.5,afade=out:st=%f:d=1.5" % max(0, dur - 1.5),
        path], check=True)

def main(src, out):
    sc = json.load(open(src)); brand = sc.get("brand", "ZOOM OUT")
    tmp = tempfile.mkdtemp(); auds, durs = [], []
    for i, s in enumerate(sc["scenes"]):
        p = f"{tmp}/s{i}.wav"; durs.append(tts(s["say"], p) + 0.25); auds.append(p)
    total = sum(durs)
    with open(f"{tmp}/list.txt", "w") as fh:
        for i, a in enumerate(auds):
            fh.write(f"file '{a}'\n"); pad = f"{tmp}/pad{i}.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", "0.25", pad], check=True)
            fh.write(f"file '{pad}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", f"{tmp}/voice.wav"], check=True)
    music(f"{tmp}/music.wav", total)
    sf = stars(src)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-i", f"{tmp}/voice.wav", "-i", f"{tmp}/music.wav",
        "-filter_complex", "[1]volume=1.6[v];[v][2]amix=2:duration=first[a]", "-map", "0", "-map", "[a]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", out],
        stdin=subprocess.PIPE)
    for s, dur in zip(sc["scenes"], durs):
        words = s["say"].split()
        for k in range(int(dur * FPS)):
            enc.stdin.write(frame(s, k / FPS, dur - 0.25, words, sf, brand).tobytes())
    enc.stdin.close(); enc.wait()
    print(f"{out}: {total:.1f}s")

if __name__ == "__main__": main(*sys.argv[1:3])
