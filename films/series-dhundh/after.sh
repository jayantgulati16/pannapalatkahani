cd /home/claude/h3d; until grep -q ALL all.log; do sleep 5; done; sh run.sh cards.py meera 1 40 >> all.log; echo DONE2 >> all.log
