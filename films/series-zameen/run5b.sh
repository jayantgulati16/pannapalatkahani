#!/bin/sh
# after run5: shot 04 again with shorter hair, so that her hand is the first thing to touch the ground
cd /home/claude/b3d; until grep -q ALLDONE render5.log; do sleep 10; done
for i in 1 2 3; do v/bin/python film5.py 01,04 720 10 >> render5.log 2>&1 && break; done; echo B04DONE >> render5.log
