#!/bin/sh
# Ep 28, resumable: start again after a restart, finished frames are skipped. Waits for Part 4 (B04DONE).
pgrep -f "film5.py .* 720" >/dev/null && exit 0
cd /home/claude/b3d; until grep -q B04DONE render4.log; do sleep 10; done; rm -f f5/*/_t.png
for n in 10 04 01 12 11 02 03 05 06 07 08 09; do i=0; while [ $i -lt 5 ]; do v/bin/python film5.py $n 720 10 >> render5.log 2>&1 && break; i=$((i+1)); sleep 2; done; done
echo ALLDONE >> render5.log
