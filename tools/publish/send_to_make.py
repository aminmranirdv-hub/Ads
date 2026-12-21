#!/usr/bin/env python3
"""Send a rendered video + per-platform metadata to the ZOOM OUT Make webhook.
The webhook URL is read from env ZOOMOUT_MAKE_WEBHOOK (never committed).
Usage: send_to_make.py script.json video.mp4"""
import json, os, sys, subprocess
LONG = os.environ.get("LONG") == "1"
RAW = "https://raw.githubusercontent.com/aminmranirdv-hub/Ads/claude/media-monetization-30day-bxrm4w/media/"
def chapters(sc):
    # YouTube chapters from 'Chapter N' scenes, using durations in <video>.chapters.json written by the long runner
    import json as j
    try: return "\n".join(j.load(open(os.environ["CHAPTERS_FILE"])))
    except Exception: return ""
def main(script, video):
    url = os.environ["ZOOMOUT_MAKE_WEBHOOK"]; sc = json.load(open(script))
    title = sc["title"][:95]
    tags = {"space":"#space #universe #science #toscale #zoomout","ocean":"#ocean #deepsea #science #toscale #zoomout","time":"#time #history #mindblown #facts #zoomout","money":"#money #wealth #facts #toscale #zoomout"}[sc.get("theme","space")]
    meta = {
        "yt_title": title if LONG else f"{title} #shorts",
        "yt_description": (f"{sc.get('cover', title)}\n\nChapters:\n{chapters(sc)}\n\nThe world, to scale. A new long video every Saturday, Shorts every day.\n{tags}" if LONG else f"{sc.get('cover', title)}\n\nThe world, to scale. New perspective-shifting Shorts every day.\n{tags}") + "\n\nVisuals, narration and music generated with ZOOM OUT's own software.",
        "fb_description": f"{title} 🤯 Did you know this? Tag someone who needs to zoom out.\n{tags}",
        "ig_caption": f"{title} 🤯\nFollow for daily perspective shifts.\n{tags} #sciencefacts",
        "file_name": os.path.basename(video),
        "yt_privacy": os.environ.get("YT_PRIVACY", "public"),
        "platforms": os.environ.get("PLATFORMS", "fb,ig,yt"),
        "video_url": os.environ.get("VIDEO_URL") or RAW + os.path.basename(script).replace(".json", ".mp4"),
    }
    args = ["curl", "-sS", "--max-time", "600", "-F", f"file=@{video};type=video/mp4"]
    for k, v in meta.items(): args += ["--form-string", f"{k}={v}"]
    r = subprocess.run(args + [url], capture_output=True, text=True); print(r.stdout or r.stderr)
if __name__ == "__main__": main(*sys.argv[1:3])
