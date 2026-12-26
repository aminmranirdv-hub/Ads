#!/bin/bash
# prep.sh <drive link | file> <workdir>
set -e
D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$2"/{img,br}; W="$(cd "$2" && pwd)"
if [ -f "$1" ]; then ln -sf "$(realpath "$1")" "$W/src.mp4"
else
  U="$1"; ID=$(echo "$1" | grep -oE '(/d/|id=)[A-Za-z0-9_-]{20,}' | head -1 | sed -E 's#(/d/|id=)##' || true)
  [ -n "$ID" ] && U="https://drive.usercontent.google.com/download?id=$ID&export=download&confirm=t"
  curl -fsSL -o "$W/src.mp4" "$U"
fi
ffprobe -v error -show_entries format=duration -of csv=p=0 "$W/src.mp4" >/dev/null 2>&1 || { echo "Not a video: the Drive file is probably not public."; exit 1; }
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration -of csv=p=0 "$W/src.mp4"
ffmpeg -v error -y -i "$W/src.mp4" -vn -ac 1 -ar 16000 "$W/a.wav"
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$W/src.mp4")
for i in 0 1 2 3 4; do ffmpeg -v error -y -ss $(python3 -c "print($L*(.05+.2*$i))") -i "$W/src.mp4" -frames:v 1 -vf scale=270:-2 "$W/s$i.jpg" & done; wait
ffmpeg -v error -y -i "$W/s%d.jpg" -vf tile=5x1 "$W/sheet.jpg"; rm "$W"/s?.jpg
"$D/py" -c 1
"$D/py" "$D/transcribe.py" "$W" --part 0 & "$D/py" "$D/transcribe.py" "$W" --part 1 & wait
sort -n "$W"/t0.txt "$W"/t1.txt | tee "$W/transcript.txt"
