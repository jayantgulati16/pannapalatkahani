#!/bin/sh
while ! grep -q "^DONE 10 01" /home/claude/b3d/render.log; do sleep 10; done
sh /home/claude/b3d/loop1.sh "12 11 05 08 04 06"
