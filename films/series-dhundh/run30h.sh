#!/bin/sh
# the missing half of the drawings of Part 2: true 24 fps. Resumable.
cd /home/claude/h3d; rm -f f2h/*/_*; for n in 07 05a 08 04 03 02a 09b 09d 11b 16 14b 01a 01b 12a 13 14a 15 05b 05c 09c 11a 09a 12b 10 01c 06a 06b; do i=0; while [ $i -lt 5 ]; do sh run.sh film30h.py $n 864 4 > last30h.out 2>&1; python3 - $n <<'P' && break
import sys,os; from edit30 import E
n=sys.argv[1]; N=round(dict(E)[n]*24)+1; w=len(range(1,N-1,2)); k=len([x for x in os.listdir(f'f2h/{n}') if x[0]!='_' and x.endswith('.png')]); sys.exit(0 if k>=w else 1)
P
i=$((i+1)); sleep 2; done; echo "SHOT $n $(date +%H:%M)" >> r30h.log; done; echo ALLDONE >> r30h.log
