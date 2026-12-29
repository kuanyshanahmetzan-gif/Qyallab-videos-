#!/bin/bash
# Бәрін рендерлеп, дыбысты қосады: ./all.sh iq300 ekpe dop
cd "$(dirname "$0")"; O=../../out/shorts3d
for n in "$@"; do pids=(); for i in 0 1 2; do node render.cjs $n --part $i/3 & pids+=($!); done; for p in "${pids[@]}"; do wait $p || exit 1; done
  printf "file '%s'\n" $n.part{0,1,2}.mp4 > $O/$n.txt; ffmpeg -v error -y -f concat -safe 0 -i $O/$n.txt -i $O/$n.m4a -c copy -movflags +faststart -shortest $O/$n.mp4 && rm $O/$n.part?.mp4 $O/$n.txt; echo "OK $n"; done
