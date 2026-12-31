#!/bin/sh
# Part 3, 24 real drawings a second. Resumable. sh run31.sh ["shots"]
cd /home/claude/h3d; rm -f f3/*/_*; for n in ${1:-01a 01b 02a 02b 03a 03b 04a 04b 05a 05b 06a 06b 07a 07b 08a 08b 09a 09b 09c 10}; do i=0; while [ $i -lt 6 ]; do sh run.sh film31.py $n 864 4 > last31.out 2>&1; python3 - $n <<'P' && break
import sys,os; from edit31 import E,FPS
n=sys.argv[1]; N=round(dict(E)[n]*FPS)+1; k=len([x for x in os.listdir(f'f3/{n}') if x[0]!='_' and x.endswith('.png')]); sys.exit(0 if k>=N else 1)
P
i=$((i+1)); sleep 2; done; echo "SHOT $n $(date +%H:%M)" >> r31.log; done; echo ALLDONE >> r31.log
