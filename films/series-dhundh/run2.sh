#!/bin/sh
# Milestone 44 Part 2, resumable: start again after a restart, finished frames are skipped
pgrep -f "python film30.py" >/dev/null && exit 0
cd /home/claude/h3d; rm -f f2/*/_*
for n in ${1:-01a 01b 01c 02a 03 09c 16 13 04 05a 05b 06a 05c 06b 07 08 09a 09b 09d 10 11a 11b 12a 12b 14a 14b 15}; do i=0; while [ $i -lt 5 ]; do sh run.sh film30.py $n 864 4 > /tmp/f30.out 2>&1; /home/claude/b3d/v/bin/python - $n <<P && break
import sys,os; from edit30 import E
n=sys.argv[1]; N=round(dict(E)[n]*12)+1; k=len([x for x in os.listdir(f'f2/{n}') if x[0]!='_' and x.endswith('.png')]) if os.path.isdir(f'f2/{n}') else 0; sys.exit(0 if k>=N else 1)
P
tail -3 /tmp/f30.out >> run2.err; i=$((i+1)); sleep 2; done; echo "SHOT $n $(TZ=Asia/Kolkata date +%H:%M)" >> run2.log; done; echo ALLDONE >> run2.log
