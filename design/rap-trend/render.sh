#!/bin/bash
# bash render.sh [g|k|l|kl] <out.mp4>  ← إطارات بأربعة عمّال ثم ترميز
cd "$(dirname "$0")"; X=; case "$1" in g|k|l|kl|l2|kl2|t|kt|en) export G=$1; X=-$1; shift;; esac
d=$(mktemp -d); for w in 0 1 2 3; do node shoot.js range $w 4 $d & done; wait
ffmpeg -v error -y -framerate 30 -i $d/%05d.jpg -i rap-mix$X.wav -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -color_range tv -vf scale=out_range=tv:out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$1"; rm -rf $d
