cd /home/claude/ext/lemo-opuscar
for i in $@; do
  a=$(python3 -c "print(round(6.25*$i,4))"); b=$(python3 -c "print(round(min(6.25*$i+6.25-0.0417, 66.45),4))")
  timeout 1500 node core/render/still.mjs films/ep-20261206 --range $a:$b:0.0416667 --size 1080x1920 --prefix f_ --out /home/claude/ep19/f > /home/claude/ep19/f_$i.log 2>&1
done
