#!/bin/sh
# final render of every shot, resumable: start again after a restart, finished frames are skipped. sh render_all.sh ["shot shot"]
# start it with:  setsid nohup sh render_all.sh >/dev/null 2>&1 &     progress: sh progress.sh
cd "$(dirname "$0")"; pgrep -f "python film.py" >/dev/null && { echo "already running"; exit 0; }
rm -f f/*/_*; : > render.log
for n in ${1:-$(./v/bin/python -c "from edit import E; print(*[n for n,_ in E])")}; do i=0; while [ $i -lt 5 ]; do sh run.sh film.py $n 864 4 > last.out 2>&1; ./v/bin/python - $n <<'P' && break
import sys,os; from edit import E,FPS
n=sys.argv[1]; N=round(dict(E)[n]*FPS)+1; k=len([x for x in os.listdir(f'f/{n}') if x[0]!='_' and x.endswith('.png')]) if os.path.isdir(f'f/{n}') else 0; sys.exit(0 if k>=N else 1)
P
tail -3 last.out >> render.log; i=$((i+1)); sleep 2; done; echo "SHOT $n $(date +%H:%M)" >> render.log; done; echo ALLDONE >> render.log
