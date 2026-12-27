#!/bin/sh
cd /home/claude/b3d; until grep -q ALLDONE render3.log; do sleep 10; done
for i in 1 2 3; do v/bin/python film3.py 09 720 10 all /home/claude/b3d/f3b >> render3.log 2>&1 && break; done; echo B09DONE >> render3.log
