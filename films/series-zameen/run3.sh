#!/bin/sh
# Ep 26, resumable: start again after a restart, finished frames are skipped
pgrep -f "film3.py .* 720" >/dev/null && exit 0
cd /home/claude/b3d; rm -f f3/*/_t.png
for n in 12 01 06 11 03 08 09 04 10 07 05 02; do i=0; while [ $i -lt 5 ]; do v/bin/python film3.py $n 720 10 >> render3.log 2>&1 && break; i=$((i+1)); sleep 2; done; done
echo ALLDONE >> render3.log
