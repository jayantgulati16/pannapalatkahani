#!/bin/sh
while ! grep -q "^ALLDONE" /home/claude/b3d/render.log; do sleep 10; done
sh /home/claude/b3d/loop1.sh "11"; echo ALLDONE2 >> /home/claude/b3d/render.log
