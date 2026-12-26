#!/bin/sh
# Ep 25, resumable: start again after a restart, finished frames are skipped
pgrep -f "film2.py .* 720" >/dev/null && exit 0
cd /home/claude/b3d; rm -f f2/*/_t.png
for n in 01 10 11 12 09 08 05 02 04 07 06 03; do i=0; while [ $i -lt 5 ]; do v/bin/python film2.py $n 720 10 >> render2.log 2>&1 && break; i=$((i+1)); sleep 2; done; done
echo ALLDONE >> render2.log
