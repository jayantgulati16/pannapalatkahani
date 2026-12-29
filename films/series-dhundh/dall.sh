cd /home/claude/h3d; for n in $1; do sh run.sh dcomic.py $n $2 $3 2>&1 | grep -E "^P |Error|error" | tail -2; done >> $4; echo ALL >> $4
