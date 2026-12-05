#!/usr/bin/env python3
"""ZOOM OUT brand kit: icon (profile pic), wordmark, YouTube banner, video watermark. Original, procedural."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math, random
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CY, OR, NAVY = (0, 225, 255), (255, 150, 40), (6, 8, 24)
def F(s): return ImageFont.truetype(FB, s)

def icon(S=2048):
    im = Image.new("RGB", (S, S), NAVY); d = ImageDraw.Draw(im)
    a = np.linspace(0, 1, S)[:, None]; r = np.sqrt((a - .5) ** 2 + (a.T - .5) ** 2)
    g = (np.clip(1 - r * 1.6, 0, 1)[..., None] * np.array([20, 30, 90])).astype(np.uint8)
    im = Image.fromarray(np.clip(np.asarray(im).astype(int) + g, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    rnd = random.Random(7)
    for _ in range(220):
        x, y = rnd.randrange(S), rnd.randrange(S); b = rnd.randint(90, 230); s = rnd.choice([2, 3, 4])
        d.ellipse((x - s, y - s, x + s, y + s), fill=(b, b, b))
    c = S / 2  # concentric "zoom" rings, getting thinner and fainter outward
    for i, rr in enumerate([.12, .19, .26, .33]):
        w = int(S * (.03 - i * .006)); col = tuple(int(v * (1 - i * .2)) for v in CY)
        R = S * rr; d.ellipse((c - R, c - R, c + R, c + R), outline=col, width=max(6, w))
    # tiny planet at the center (the "you are here" dot) with glow
    gl = Image.new("RGB", (S, S)); ImageDraw.Draw(gl).ellipse((c - S*.09, c - S*.09, c + S*.09, c + S*.09), fill=OR)
    im = Image.fromarray(np.clip(np.asarray(im).astype(int) + np.asarray(gl.filter(ImageFilter.GaussianBlur(S*.04))).astype(int)//2, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im); R = S * .055; d.ellipse((c - R, c - R, c + R, c + R), fill=OR)
    # outward arrows on the diagonals (zoom-out gesture)
    for ang in (45, 135, 225, 315):
        t = math.radians(ang); r0, r1 = S * .37, S * .43
        x0, y0, x1, y1 = c + math.cos(t) * r0, c + math.sin(t) * r0, c + math.cos(t) * r1, c + math.sin(t) * r1
        d.line((x0, y0, x1, y1), fill=(255, 255, 255), width=int(S * .018))
        for da in (-.5, .5):
            hx, hy = x1 - math.cos(t + da) * S * .04, y1 - math.sin(t + da) * S * .04
            d.line((x1, y1, hx, hy), fill=(255, 255, 255), width=int(S * .018))
    return im

def wordmark(h=400):
    w = int(h * 4.2); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ic = icon(1024).resize((h, h), Image.LANCZOS); m = Image.new("L", (h, h), 0); ImageDraw.Draw(m).ellipse((0, 0, h, h), fill=255)
    im.paste(ic, (0, 0), m)
    d.text((h * 1.15, h * .42), "ZOOM", font=F(int(h * .42)), fill=(255, 255, 255), anchor="lm")
    zw = d.textlength("ZOOM ", font=F(int(h * .42)))
    d.text((h * 1.15 + zw, h * .42), "OUT", font=F(int(h * .42)), fill=CY, anchor="lm")
    d.text((h * 1.17, h * .80), "THE WORLD, TO SCALE", font=F(int(h * .13)), fill=(170, 180, 210), anchor="lm")
    return im

def banner():
    W, H = 2560, 1440; im = icon(W).crop((0, (W - H) // 2, W, (W + H) // 2)).filter(ImageFilter.GaussianBlur(3))
    im = Image.blend(im, Image.new("RGB", (W, H), NAVY), .55)
    wm = wordmark(300); im.paste(wm, ((W - wm.width) // 2, (H - wm.height) // 2), wm)
    d = ImageDraw.Draw(im)
    d.text((W / 2, H / 2 + 230), "New perspective-shifting Shorts every day", font=F(46), fill=(220, 225, 240), anchor="mm")
    return im

if __name__ == "__main__":
    ic = icon(); ic.resize((800, 800), Image.LANCZOS).save("brand/profile-800.png")
    m = Image.new("L", (800, 800), 0); ImageDraw.Draw(m).ellipse((0, 0, 800, 800), fill=255)
    prev = Image.new("RGB", (800, 800), (255, 255, 255)); prev.paste(ic.resize((800, 800)), (0, 0), m); prev.save("brand/profile-circle-preview.png")
    wordmark().save("brand/wordmark.png"); banner().save("brand/youtube-banner-2560x1440.png")
    wm = ic.resize((110, 110), Image.LANCZOS).convert("RGBA"); a = Image.new("L", (110, 110), 0)
    ImageDraw.Draw(a).ellipse((0, 0, 110, 110), fill=200); wm.putalpha(a); wm.save("brand/watermark-110.png")
    print("ok")
