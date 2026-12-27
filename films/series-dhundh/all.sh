cd /home/claude/h3d; rm -f all.log
for n in hari meera suraj rohan dev guard saaya; do sh run.sh cards.py $n 1 40 >> all.log; done
for n in car truck bus; do sh run.sh c7.py $n 1 40 >> all.log; done; sh run.sh c8.py 1 40 >> all.log; echo ALL >> all.log
