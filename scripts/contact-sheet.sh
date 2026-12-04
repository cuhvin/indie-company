#!/usr/bin/env bash
# One PNG grid of frames from a video, so a reviewer can "watch" it as an image.
# Usage: bash scripts/contact-sheet.sh <video.mp4> <out.png> [frames-per-second-sampled]
set -euo pipefail
vid=${1:?video}; out=${2:?out.png}; rate=${3:-0.5}
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$vid")
vfps=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$vid")
step=$(python3 -c "from fractions import Fraction as F;print(max(1,round(F('$vfps')/F('$rate'))))")
n=$(python3 -c "import math;print(max(1,math.ceil($dur*$rate)))")
cols=4; rows=$(( (n + cols - 1) / cols ))
mkdir -p "$(dirname "$out")"
ffmpeg -v error -y -i "$vid" -vf "select='not(mod(n\\,$step))',scale=480:-1:flags=neighbor,drawtext=text='%{pts\:hms}':x=w-tw-6:y=h-th-6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,tile=${cols}x${rows}:padding=6:margin=6" -fps_mode passthrough -frames:v 1 "$out"
echo "contact sheet: $out ($n frames, every $(python3 -c "print(round(1/$rate,2))")s, duration ${dur}s)"
