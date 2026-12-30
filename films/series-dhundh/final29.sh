#!/bin/sh
# f1/<shot>/*.png + out29/mix.wav + ov29/ -> out29/dhundh-1.mp4 (1080x1920, 24 fps, -14 LUFS). No subtitles; badge + end card only.
cd /home/claude/h3d; python3 - <<'P' > out29/cmd.sh
import os
from edit1 import E,END,FILM
os.makedirs('seq29',exist_ok=True); [os.remove('seq29/'+f) for f in os.listdir('seq29')]; k=0
for n,d in E:
    for i in range(round(d*12)): os.symlink(f'/home/claude/h3d/f1/{n}/{i:04d}.png',f'seq29/{k:05d}.png'); k+=1
last='/home/claude/h3d/f1/13/0146.png'
f=f"[0:v]fps=24,format=yuv420p,setsar=1[a];[1:v]scale=1080:1920,gblur=sigma=12,eq=brightness=-0.06:saturation=0.9,fps=24,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.5[b];[a][b]concat=n=2:v=1:a=0[v0];[5:v]format=rgba,fade=t=in:st=6.55:d=0.18:alpha=1,fade=t=out:st=9.25:d=0.55:alpha=1[ti];[v0][ti]overlay=0:0:enable='between(t,6.5,9.85)':eof_action=pass[vt];[vt][3:v]overlay=0:0:enable='between(t,10.05,{FILM-13.3:.2f})':eof_action=pass[v1];[v1][4:v]overlay=0:0:enable='between(t,{FILM+.35:.2f},{END})':eof_action=pass[v2]"
print(f'ffmpeg -y -loglevel error -framerate 12 -i seq29/%05d.png -loop 1 -framerate 24 -t {END-FILM:.3f} -i {last} -i out29/mixn.wav -loop 1 -framerate 24 -t {END} -i ov29/badge.png -loop 1 -framerate 24 -t {END} -i ov29/end.png -loop 1 -framerate 24 -t 11 -i brand/title.png -filter_complex "{f}" -map "[v2]" -map 2:a -c:v libx264 -preset slow -crf 18 -maxrate 5200k -bufsize 10400k -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -t {END} -movflags +faststart -use_editlist 0 out29/dhundh-1.mp4')
P
J=$(ffmpeg -hide_banner -i out29/mix.wav -af loudnorm=I=-14:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'); g(){ echo "$J" | sed -n "s/.*\"$1\" : \"\(.*\)\".*/\1/p"; }
ffmpeg -y -loglevel error -i out29/mix.wav -af "loudnorm=I=-14:TP=-2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 out29/mixn.wav
[ "$1" = audio ] || sh out29/cmd.sh && ls -la out29/
