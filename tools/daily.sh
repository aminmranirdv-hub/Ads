#!/usr/bin/env bash
# ZOOM OUT daily runner: setup -> render queue -> host -> publish (fb,ig,yt) -> log.
# Needs env ZOOMOUT_MAKE_WEBHOOK. Usage: tools/daily.sh [max_videos]
set -euo pipefail
cd "$(dirname "$0")/.."
MAX=${1:-3}
python3 -c "import piper, faster_whisper" 2>/dev/null || pip install -q -r tools/requirements.txt
for v in en_US-ryan-high en_GB-alan-medium en_US-lessac-high en_US-amy-medium; do
  [ -f tools/voices/$v.onnx ] || (cd tools/voices && python3 -m piper.download_voices $v >/dev/null 2>&1)
done
[ -f brand/watermark-110.png ] || python3 tools/make_logo.py
mkdir -p out media content/published
n=0
for js in $(ls content/queue/*.json 2>/dev/null | sort); do
  [ $n -ge $MAX ] && break
  name=$(basename "$js" .json)
  python3 tools/render_short.py "$js" "out/$name.mp4" 2>&1 | grep -v -i "warn\|hf_token\|hf hub" || true
  ffmpeg -loglevel error -y -i "out/$name.mp4" -c copy -movflags +faststart "media/$name.mp4"
  git add "media/$name.mp4" && git commit -qm "media: $name" && git push -q origin HEAD
  for i in 1 2 3 4 5 6; do curl -sf -o /dev/null -I "https://raw.githubusercontent.com/aminmranirdv-hub/Ads/claude/media-monetization-30day-bxrm4w/media/$name.mp4" && break; sleep 10; done
  res=$(python3 tools/publish/send_to_make.py "$js" "media/$name.mp4")
  echo "$(date -u +%F),$name,$res" >> reports/publish-runs.log
  git add "$js" && git mv "$js" "content/published/$name.json"
  n=$((n+1))
done
git add -A && git commit -qm "Daily run $(date -u +%F): $n videos" && git push -q origin HEAD || true
echo "published $n"
