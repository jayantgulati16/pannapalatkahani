# t3.sh "<shots>" "<secs>" [W]
cd /home/claude/h3d; for n in $1; do sh run.sh film31.py $n ${3:-432} 4 $2 /home/claude/h3d/p3t | grep -vE "^FR|^BUILT" ; done
