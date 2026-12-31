cd "$(dirname "$0")"; ./v/bin/python "$@" 2>&1 | grep -vE "Saved|^$|Fra:|render  |cycles  " | tail -40
