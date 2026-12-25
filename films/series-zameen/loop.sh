#!/bin/sh
cd /home/claude/e23; n=0
while [ ! -f frames/1074.png ] && [ $n -lt 40 ]; do /home/claude/b3d/v/bin/python film.py 540 12 frames all >> render.log 2>&1; n=$((n+1)); sleep 2; done
echo DONE >> render.log
