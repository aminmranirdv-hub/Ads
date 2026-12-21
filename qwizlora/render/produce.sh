#!/usr/bin/env bash
# Usage: qwizlora/render/produce.sh qwizlora/episodes/epNNN.json
set -euo pipefail
EP="$1"; ID=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['id'])" "$EP")
DIR=$(cd "$(dirname "$0")/.." && pwd); TMP=$(mktemp -d)
python3 "$DIR/render/render_episode.py" "$TMP" "$EP"
ffmpeg -y -loglevel error -i "$TMP/video_silent.mp4" -i "$TMP/sfx.wav" -c:v copy -c:a aac -b:a 256k -shortest "$DIR/out/QWIZLORA_EP${ID}.mp4"
rm -rf "$TMP"; echo "$DIR/out/QWIZLORA_EP${ID}.mp4"
