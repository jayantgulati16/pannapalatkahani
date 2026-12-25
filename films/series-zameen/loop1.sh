#!/bin/sh
cd /home/claude/b3d
for n in $1; do i=0; while [ $i -lt 5 ]; do v/bin/python film1.py $n 720 10 >> render.log 2>&1 && break; i=$((i+1)); sleep 2; done; done
echo "DONE $1" >> render.log
