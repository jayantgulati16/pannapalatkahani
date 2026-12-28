#!/bin/sh
# Ep 27, resumable: start again after a restart, finished frames are skipped. Shots with lip-sync wait for vo4.json
pgrep -f "film4.py .* 720" >/dev/null && exit 0
cd /home/claude/b3d; rm -f f4/*/_t.png
for n in 05 07 04 12 03 01 02 06 08 09 10 11; do case $n in 01|02|06|08|09|10|11) until [ -f vo4.json ]; do sleep 5; done;; esac; i=0; while [ $i -lt 5 ]; do v/bin/python film4.py $n 720 10 >> render4.log 2>&1 && break; i=$((i+1)); sleep 2; done; done
echo ALLDONE >> render4.log
