#!/usr/bin/env python3
"""Turn a ZOOM OUT script JSON into a 4:5 Instagram/Facebook carousel (one JPG per scene + cover).
Usage: render_carousel.py script.json outdir"""
import os, sys, json
os.environ["ORIENT"] = "post"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_short as R
from PIL import ImageDraw

def main(src, outdir):
    os.makedirs(outdir, exist_ok=True)
    sc = json.load(open(src)); th = dict(R.THEMES[sc.get("theme", "space")], name=sc.get("theme", "space"))
    brand = sc.get("brand", "ZOOM OUT"); bg = R.gradient(th["top"], th["bot"]); n = len(sc["scenes"])
    # cover slide: first scene visual + hook text
    c = R.frame(bg, {k: v for k, v in sc["scenes"][0].items() if k != "sub"}, 2.0, 2, None, th, brand, 0.01, 1, False); d = ImageDraw.Draw(c)
    for i, ln in enumerate(R.wrap(d, sc.get("cover", sc["title"]).upper(), R.F(84), R.W - 120)):
        d.text((R.W/2, R.L["cov"] + i * 96), ln, font=R.F(84), fill=R.YEL, anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
    d.text((R.W - 40, R.H - 40), "SWIPE >", font=R.F(40), fill=R.WHITE, anchor="rb", stroke_width=4, stroke_fill=(0, 0, 0))
    files = [os.path.join(outdir, "00-cover.jpg")]; c.convert("RGB").save(files[0], quality=88)
    for i, s in enumerate(sc["scenes"][1:], 1):
        im = R.frame(bg, s, 3.0, 3, None, th, brand, i + 1, n, False); d = ImageDraw.Draw(im)
        if not s.get("visual"):  # explain in a sentence on text slides
            for j, ln in enumerate(R.wrap(d, s["say"], R.F(44), R.W - 160)[:5]):
                d.text((R.W/2, 880 + j * 60), ln, font=R.F(44), fill=R.WHITE, anchor="mm")
        d.text((R.W/2, R.H - 60), f"{i + 1}/{n}", font=R.F(36), fill=th["sub"], anchor="mm")
        f = os.path.join(outdir, f"{i:02d}.jpg"); im.convert("RGB").save(f, quality=88); files.append(f)
    print("\n".join(files))

if __name__ == "__main__": main(*sys.argv[1:3])
