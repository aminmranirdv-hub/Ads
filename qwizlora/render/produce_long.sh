#!/usr/bin/env bash
# Usage: qwizlora/render/produce_long.sh qwizlora/episodes/long_LNNN.json   (~30-40 min)
set -euo pipefail
EP="$1"; ID=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['id'])" "$EP")
DIR=$(cd "$(dirname "$0")/.." && pwd); TMP=$(mktemp -d)
python3 "$DIR/render/render_long.py" "$TMP" "$EP"
ffmpeg -y -loglevel error -i "$TMP/video_silent.mp4" -i "$TMP/sfx.wav" -c:v copy -c:a aac -b:a 192k -shortest "$DIR/out/QWIZLORA_${ID}.mp4"
cp "$TMP/thumbnail.jpg" "$DIR/out/QWIZLORA_${ID}_thumb.jpg"; rm -rf "$TMP"; echo "$DIR/out/QWIZLORA_${ID}.mp4"
