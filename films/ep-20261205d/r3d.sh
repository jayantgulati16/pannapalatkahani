cd /home/claude/ext/lemo-opuscar
for i in $@; do
  a=$(python3 -c "print(round(6.25*$i,4))"); b=$(python3 -c "print(round(6.25*$i+6.25-0.0417,4))")
  timeout 1500 node core/render/still.mjs films/ep-20261205d --range $a:$b:0.0416667 --size 1080x1920 --prefix f_ --out /home/claude/ep18/d3f > /home/claude/ep18/d3f_$i.log 2>&1
done
