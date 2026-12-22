"""Offline fallbacks. They never pretend to be AI output:
- ProceduralStoryboard renders branded *storyboard frames* (labelled as such) from the scene spec.
- SilentTTS produces no voice; the video still works with burned-in subtitles.
- SynthAmbience generates original ambience/impacts with FFmpeg signal generators (no samples)."""
from __future__ import annotations

import hashlib
import math
import random
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .. import config
from .base import ImageProvider, SFXProvider, TTSProvider, VideoProvider

PALETTE = {
    "void": (11, 11, 16), "signal": (229, 36, 43), "bone": (237, 230, 214),
    "teal": (63, 167, 163), "amber": (242, 169, 59), "violet": (92, 70, 160),
}
MOOD_COLORS = {
    "mystery": ("void", "teal"), "dread": ("void", "signal"), "warm": ("void", "amber"),
    "surreal": ("void", "violet"), "urgent": ("void", "signal"), "melancholy": ("void", "teal"),
}


class SilentTTS(TTSProvider):
    name = "none (silent)"
    offline = True

    def synthesize(self, text, out, style="calm"):
        return None


class ProceduralStoryboard(ImageProvider):
    name = "procedural-storyboard"
    offline = True

    def generate(self, prompt, out, scene=None):
        scene = scene or {}
        W, H = config.settings.width, config.settings.height
        seed = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16)
        rnd = random.Random(seed)
        bg, accent = MOOD_COLORS.get(scene.get("mood", "mystery"), MOOD_COLORS["mystery"])
        bg, accent = PALETTE[bg], PALETTE[accent]
        img = Image.new("RGB", (W, H), bg)
        d = ImageDraw.Draw(img)
        # vertical light gradient: a single motivated light source (brand rule: one light, hard shadows)
        cy = int(H * rnd.uniform(0.25, 0.45))
        for r in range(int(H * 0.75), 0, -8):
            t = 1 - r / (H * 0.75)
            col = tuple(int(bg[i] + (accent[i] - bg[i]) * (t ** 2.2) * 0.85) for i in range(3))
            d.ellipse([W / 2 - r * 0.8, cy - r, W / 2 + r * 0.8, cy + r], fill=col)
        # horizon / floor plane
        hy = int(H * 0.68)
        d.rectangle([0, hy, W, H], fill=tuple(int(c * 0.6) for c in bg))
        d.line([0, hy, W, hy], fill=accent, width=2)
        # strong silhouette figures (subject count from scene)
        n = max(1, min(4, int(scene.get("figures", 1))))
        for i in range(n):
            x = W / 2 + (i - (n - 1) / 2) * 230 + rnd.randint(-20, 20)
            s = 1.0 if i == 0 else 0.85
            self._figure(d, x, hy, s)
        # motif glyph (the "rule" object), e.g. a counter, door, clock
        motif = scene.get("motif", "")
        if motif:
            self._motif(d, motif, W, H, accent)
        img = img.filter(ImageFilter.GaussianBlur(1.2))
        # vignette + film grain
        vig = Image.new("L", (W, H), 0)
        vd = ImageDraw.Draw(vig)
        for i in range(60):
            a = int(255 * (i / 60) ** 2)
            vd.rectangle([i * 9, i * 16, W - i * 9, H - i * 16], outline=255 - a, width=16)
        img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, vig.filter(ImageFilter.GaussianBlur(40)))
        noise = Image.effect_noise((W // 2, H // 2), 22).resize((W, H)).convert("RGB")
        img = Image.blend(img, noise, 0.05)
        d = ImageDraw.Draw(img)
        f = ImageFont.truetype(config.font("bold"), 26) if config.font("bold") else ImageFont.load_default()
        d.text((140, 180), "STORYBOARD FRAME — replace with generated art", font=f, fill=(140, 140, 140))
        out = Path(out).with_suffix(".png")
        img.save(out)
        return out

    @staticmethod
    def _figure(d, x, base, s):
        h = 520 * s
        head = 46 * s
        d.ellipse([x - head, base - h - head * 2, x + head, base - h], fill=(4, 4, 6))
        d.polygon([(x - 95 * s, base), (x - 70 * s, base - h + 40 * s), (x, base - h - 5),
                   (x + 70 * s, base - h + 40 * s), (x + 95 * s, base)], fill=(4, 4, 6))

    @staticmethod
    def _motif(d, motif, W, H, accent):
        m = motif.lower()
        if "door" in m:
            for i, x in enumerate((W * 0.2, W * 0.5, W * 0.8)):
                d.rectangle([x - 90, H * 0.36, x + 90, H * 0.68], outline=accent, width=6)
        elif "clock" in m or "timer" in m or "counter" in m or "number" in m:
            d.ellipse([W / 2 - 150, H * 0.12, W / 2 + 150, H * 0.12 + 300], outline=accent, width=8)
            d.line([W / 2, H * 0.12 + 150, W / 2, H * 0.12 + 50], fill=accent, width=8)
            d.line([W / 2, H * 0.12 + 150, W / 2 + 80, H * 0.12 + 170], fill=accent, width=8)
        elif "thread" in m or "string" in m:
            for i in range(6):
                d.line([0, H * 0.2 + i * 60, W, H * 0.45 - i * 30], fill=accent, width=3)
        elif "mirror" in m or "glass" in m:
            d.rounded_rectangle([W * 0.3, H * 0.2, W * 0.7, H * 0.62], 40, outline=accent, width=6)
        else:  # the RULE ZERO mark: a broken ring
            d.arc([W / 2 - 160, H * 0.14, W / 2 + 160, H * 0.14 + 320], 300, 240, fill=accent, width=14)


class LocalClips(VideoProvider):
    """Uses clips you generated elsewhere (any AI video tool) dropped into assets/clips/<concept>/<scene_no>.mp4"""
    name = "local-clips"
    offline = True

    def clip_for_scene(self, concept_id, scene, out):
        p = config.ROOT / "assets" / "clips" / concept_id / f"{scene['n']:02d}.mp4"
        return p if p.exists() else None


class SynthAmbience(SFXProvider):
    name = "ffmpeg-synth"

    def ambience(self, out, duration, mood="mystery"):
        base = {"urgent": 55, "dread": 41, "warm": 65, "playful": 98}.get(mood, 49)
        out = Path(out).with_suffix(".wav")
        expr = (f"anoisesrc=c=brown:a=0.08:d={duration},lowpass=f=400[n];"
                f"sine=f={base}:d={duration},volume=0.12[s1];"
                f"sine=f={base * 1.5:.1f}:d={duration},volume=0.05,tremolo=f=0.2:d=0.7[s2];"
                f"[n][s1][s2]amix=inputs=3:normalize=0,afade=t=in:d=1,afade=t=out:st={max(0, duration - 1.5)}:d=1.5")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", expr.split(";")[0].split("[")[0],
                        "-f", "lavfi", "-i", f"sine=f={base}:d={duration}", "-f", "lavfi",
                        "-i", f"sine=f={base * 1.5:.1f}:d={duration}",
                        "-filter_complex",
                        f"[0]lowpass=f=400,volume=1[n];[1]volume=0.12[s1];[2]volume=0.05,tremolo=f=0.2:d=0.7[s2];"
                        f"[n][s1][s2]amix=inputs=3:normalize=0,afade=t=in:d=1,afade=t=out:st={max(0, duration - 1.5):.2f}:d=1.5",
                        "-ar", "44100", str(out)], check=True)
        return out

    def impact(self, out):
        out = Path(out).with_suffix(".wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=f=48:d=1.2",
                        "-f", "lavfi", "-i", "anoisesrc=c=pink:a=0.5:d=0.25",
                        "-filter_complex", "[0]afade=t=out:st=0.05:d=1.1,volume=0.9[a];[1]lowpass=f=900,afade=t=out:d=0.25[b];"
                        "[a][b]amix=inputs=2:normalize=0", "-ar", "44100", str(out)], check=True)
        return out
