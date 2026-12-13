"""Video assembly with FFmpeg: per-scene clips (generated video if available, else animated stills
with slow push-in), concatenation, narration + synthesized ambience mix, burned-in brand subtitles,
end card. Output: 1080x1920 H.264/AAC MP4."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

from . import config, production
from .providers.registry import get_image, get_sfx, get_tts, get_video


def _run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def _dur(path: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def still_to_clip(img: Path, out: Path, duration: float, idx: int):
    W, H, fps = config.settings.width, config.settings.height, config.settings.fps
    frames = int(duration * fps)
    zoom = "min(zoom+0.0009,1.12)" if idx % 2 == 0 else "if(eq(on,0),1.12,max(zoom-0.0009,1.0))"
    _run(["ffmpeg", "-y", "-loop", "1", "-i", str(img), "-vf",
          f"scale={W * 2}:{H * 2},zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={fps},format=yuv420p",
          "-t", f"{duration:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-r", str(fps), str(out)])


def normalize_clip(src: Path, out: Path, duration: float):
    W, H, fps = config.settings.width, config.settings.height, config.settings.fps
    _run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src), "-t", f"{duration:.3f}", "-an", "-vf",
          f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},format=yuv420p",
          "-c:v", "libx264", "-preset", "veryfast", str(out)])


def end_card(out: Path, seconds: float = 1.5):
    W, H = config.settings.width, config.settings.height
    still = config.BRAND_DIR / "end_card.png"
    logo = config.BRAND_DIR / "logo.png"
    if still.exists():
        _run(["ffmpeg", "-y", "-loop", "1", "-i", str(still), "-vf", f"scale={W*2}:{H*2},zoompan=z='min(1+0.0025*on,1.12)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={config.settings.fps},fade=t=in:d=0.2,format=yuv420p",
              "-t", str(seconds), "-c:v", "libx264", "-preset", "veryfast", "-r", str(config.settings.fps), str(out)])
    elif logo.exists():
        _run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=0x0B0B10:s={W}x{H}:d={seconds}", "-i", str(logo),
              "-filter_complex", f"[1]scale=760:-1[l];[0][l]overlay=(W-w)/2:(H-h)/2,format=yuv420p",
              "-t", str(seconds), "-c:v", "libx264", "-preset", "veryfast", "-r", str(config.settings.fps), str(out)])
    else:
        _run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=0x0B0B10:s={W}x{H}:d={seconds}", "-vf", "format=yuv420p",
              "-c:v", "libx264", str(out)])


def voice_file(concept_id: str) -> Path | None:
    """Pre-recorded / externally generated narration: assets/voice/<concept_id>.mp3|wav"""
    for ext in (".mp3", ".wav", ".m4a"):
        p = config.ROOT / "assets" / "voice" / f"{concept_id}{ext}"
        if p.exists():
            return p
    return None


def pauses(audio: Path, min_gap: float = 0.3) -> list[float]:
    r = subprocess.run(["ffmpeg", "-i", str(audio), "-af", f"silencedetect=n=-35dB:d={min_gap}", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts, out = None, []
    for line in r.stderr.splitlines():
        if "silence_start" in line:
            starts = float(line.split("silence_start:")[1].split()[0])
        elif "silence_end" in line and starts is not None:
            end = float(line.split("silence_end:")[1].split()[0])
            out.append(((starts + end) / 2, end - starts))
            starts = None
    return out


def retime_to_voice(script: dict, audio: Path, lead: float = 0.15, tail: float = 0.9) -> dict:
    """Move scene boundaries onto the narrator's real pauses so picture, captions and voice stay in sync."""
    s = json.loads(json.dumps(script))
    total = _dur(audio)
    found = [(g, d) for g, d in pauses(audio, 0.2) if d >= 0.35 and g < total - 0.5]
    chars = [max(1, len(sc["narration"])) for sc in s["scenes"]]
    sents = [max(1, len(re.findall(r"[.?!]['\u2019\"]?(?=\s|$)", sc["narration"]))) for sc in s["scenes"]]
    P = 0.7  # typical pause after a sentence
    rate = max(0.02, (total - P * sum(sents)) / sum(chars))
    bounds, c, n = [], 0, 0
    for i in range(len(chars) - 1):
        c += chars[i]; n += sents[i]
        target = rate * c + P * n
        cands = [g for g, _ in found if not bounds or g > bounds[-1] + 0.8]
        g = min(cands, key=lambda x: abs(x - target)) if cands else target
        bounds.append(round((g if abs(g - target) < 2.0 else target) + lead, 2))
    manual = audio.with_suffix(".bounds.json")  # optional exact cut points (e.g. from TTS word timestamps)
    if manual.exists():
        bounds = [round(b + lead, 2) for b in json.loads(manual.read_text())]
    edges = [0.0] + bounds + [round(total + lead + tail, 2)]
    for sc, a, b in zip(s["scenes"], edges, edges[1:]):
        sc["start"], sc["end"] = a, b
    s["duration"] = edges[-1]
    s["retimed_to_voice"] = str(audio.name)
    return s


def assemble(script: dict, out_dir: Path, concept: dict | None = None, episode_no: int | None = None) -> dict:
    out_dir = Path(out_dir)
    work = out_dir / "work"
    work.mkdir(parents=True, exist_ok=True)
    recorded = voice_file(script["concept_id"])
    if recorded:
        script = retime_to_voice(script, recorded)
    pack = production.write_production_pack(script, out_dir, concept, episode_no)
    prompts = {p["scene"]: p for p in production.all_visual_prompts(script)}
    img_p, vid_p, tts, sfx = get_image(), get_video(), get_tts(), get_sfx()
    log = {"providers": {"image": img_p.name, "video": vid_p.name, "tts": tts.name, "sfx": sfx.name}, "scenes": []}

    clips = []
    for sc in script["scenes"]:
        dur = sc["end"] - sc["start"]
        clip = work / f"scene_{sc['n']:02d}.mp4"
        src = vid_p.clip_for_scene(script["concept_id"], sc, clip)
        if src:
            normalize_clip(src, clip, dur)
            kind = "video"
        else:
            existing = config.ROOT / "assets" / "images" / script["concept_id"] / f"{sc['n']:02d}.png"
            img = existing if existing.exists() else img_p.generate(prompts[sc["n"]]["image_prompt"], work / f"scene_{sc['n']:02d}", sc["visual"])
            still_to_clip(img, clip, dur, sc["n"])
            kind = "still:" + ("imported" if existing.exists() else img_p.name)
        log["scenes"].append({"scene": sc["n"], "source": kind})
        clips.append(clip)
    card = work / "end_card.mp4"
    end_card(card, 1.5)
    clips.append(card)

    lst = work / "concat.txt"
    lst.write_text("".join(f"file '{c.resolve()}'\n" for c in clips))
    silent = work / "picture.mp4"
    _run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(silent)])
    total = _dur(silent)

    # Audio: narration (if a TTS provider is configured) over original synthesized ambience.
    mood = {"urgent": "urgent", "playful": "playful", "emotional": "warm"}.get(script.get("voice_style"), "mystery")
    amb = sfx.ambience(work / "ambience", total, mood)
    narration = recorded
    if recorded:
        log["providers"]["tts"] = f"voice file ({recorded.name})"
    try:
        narration = narration or tts.synthesize(" ".join(s["narration"] for s in script["scenes"]), work / "narration", script.get("voice_style", "calm"))
    except Exception as e:  # provider configured but failed: report, don't hide
        log["tts_error"] = str(e)
    log["narration"] = str(narration) if narration else None
    if narration and _dur(narration) > total - 1.5:
        log["warning"] = f"narration ({_dur(narration):.1f}s) is longer than picture ({total:.1f}s): retime scenes"

    ass = Path(pack["subtitles.ass"]).resolve()
    final = out_dir / f"{script['concept_id']}_final.mp4"
    inputs = ["-i", str(silent), "-i", str(amb)]
    if narration:
        inputs += ["-i", str(narration)]
        amix = "[1]volume=0.22[a];[2]volume=1.0,adelay=150|150,acompressor=threshold=-18dB:ratio=3[n];[a][n]amix=inputs=2:normalize=0:duration=first[aout]"
    else:
        amix = "[1]volume=0.6[aout]"
    fontsdir = str(Path(config.font("display") or "/usr/share/fonts").parent)
    vf = f"[0]subtitles='{ass}':fontsdir='{fontsdir}'[vout]"
    _run(["ffmpeg", "-y", *inputs, "-filter_complex", f"{vf};{amix}", "-map", "[vout]", "-map", "[aout]",
          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
          "-movflags", "+faststart", "-shortest", str(final)])
    log.update(video=str(final), duration=round(_dur(final), 2))
    (out_dir / "render_log.json").write_text(json.dumps(log, indent=2))
    return log
