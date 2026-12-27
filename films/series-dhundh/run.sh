cd /home/claude/h3d; /home/claude/b3d/v/bin/python "$@" 2>&1 | grep -vE "Saved|^$|Fra:|render  |cycles  " | tail -40
