#!/bin/sh
# Merges the five rendered layers (back to front: bg, ali, zai, fx, ui) into one vertical MP4, silent.
cd "$(dirname "$0")"
OUT=${1:-film.mp4}
ffmpeg -v error -y -framerate 30 -i frames/bg/%05d.jpg -framerate 30 -i frames/ali/%05d.png \
  -framerate 30 -i frames/zai/%05d.png -framerate 30 -i frames/fx/%05d.png -framerate 30 -i frames/ui/%05d.png \
  -filter_complex "[0][1]overlay[a];[a][2]overlay[b];[b][3]overlay[c];[c][4]overlay,format=yuv420p" \
  -c:v libx264 -preset slow -crf 18 -movflags +faststart "$OUT"
