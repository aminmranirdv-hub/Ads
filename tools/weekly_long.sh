#!/usr/bin/env bash
# ZOOM OUT weekly long video: render next content/long/*.json (16:9) and publish to YouTube via Make.
# Needs env ZOOMOUT_MAKE_WEBHOOK. Facebook's Make step only takes Reels, so long videos go to YouTube only.
set -euo pipefail
cd "$(dirname "$0")/.."
js=$(ls content/long/*.json 2>/dev/null | sort | head -1); [ -n "$js" ] || { echo "no long script queued"; exit 1; }
name=long-$(basename "$js" .json)
ORIENT=landscape CRF=25 VOICE_SCALE=1.0 python3 tools/render_short.py "$js" "out/$name.mp4" 2>&1 | grep -v -i "warn\|hf_token\|hf hub" || true
ffmpeg -loglevel error -y -i "out/$name.mp4" -c copy -movflags +faststart "media/$name.mp4"
git add "media/$name.mp4" && git commit -qm "media: $name" && git push -q origin HEAD
for i in 1 2 3 4 5 6; do curl -sf -o /dev/null -I "https://raw.githubusercontent.com/aminmranirdv-hub/Ads/claude/media-monetization-30day-bxrm4w/media/$name.mp4" && break; sleep 10; done
res=$(LONG=1 PLATFORMS=yt CHAPTERS_FILE="out/$name.chapters.json" VIDEO_URL="https://raw.githubusercontent.com/aminmranirdv-hub/Ads/claude/media-monetization-30day-bxrm4w/media/$name.mp4" python3 tools/publish/send_to_make.py "$js" "media/$name.mp4")
echo "$(date -u +%F),$name,$res" >> reports/publish-runs.log
mkdir -p content/long/published && git mv "$js" "content/long/published/"
git add -A && git commit -qm "Weekly long video: $name" && git push -q origin HEAD
echo "published $name"
