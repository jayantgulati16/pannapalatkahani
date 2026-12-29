#!/bin/sh
# धुंध का घर Part 1, resumable: start again after a restart, finished frames are skipped
pgrep -f "python film29.py" >/dev/null && exit 0
cd /home/claude/h3d; rm -f f1/*/_*
for n in 13 05 10 11a 01 02a 02b 04 06a 06b 06c 06d 06e 06f 07 08 09a 09b 11b 11c 12a 12b 03a 03b; do i=0; while [ $i -lt 5 ]; do sh run.sh film29.py $n 864 4 > /tmp/f29.out 2>&1; /home/claude/b3d/v/bin/python - $n <<P && break
import sys,os; from edit1 import E
n=sys.argv[1]; N=round(dict(E)[n]*12)+1; k=len([x for x in os.listdir(f'f1/{n}') if x[0]!='_']) if os.path.isdir(f'f1/{n}') else 0; sys.exit(0 if k>=N else 1)
P
tail -3 /tmp/f29.out >> run1.err; i=$((i+1)); sleep 2; done; echo "SHOT $n $(TZ=Asia/Kolkata date +%H:%M)" >> run1.log; done; echo ALLDONE >> run1.log
