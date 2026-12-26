#!/bin/sh
# resumable: finished frames are skipped. Safe to start again after a restart.
pgrep -f "film1.py .* 720" >/dev/null && exit 0
sh /home/claude/b3d/loop1.sh "10 01 07 12 09 11 05 08 03 03b 02 04 06"
echo ALLDONE >> /home/claude/b3d/render.log
