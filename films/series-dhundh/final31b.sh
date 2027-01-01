#!/bin/sh
# f1/<shot>/*.png + out31/mix.wav + ov29/ -> out31/m44-3.mp4 (1080x1920, 24 fps, -14 LUFS). No subtitles; badge + end card only.
cd /home/claude/h3d; python3 - <<'P' > out31/cmd.sh
import os
from edit31 import E,END,FILM,AT
os.makedirs('seq31',exist_ok=True); [os.remove('seq31/'+f) for f in os.listdir('seq31')]; k=0
for n,d in E:
    for i in range(round(d*24)): os.symlink(f'/home/claude/h3d/f3'+('o' if n=='01a' else '')+f'/{n}/{i:04d}.png',f'seq31/{k:05d}.png'); k+=1
last='/home/claude/h3d/f3/09c/0072.png'; T0=4.10
f=f"[0:v]fps=24,format=yuv420p,setsar=1[a];[1:v]scale=1080:1920,gblur=sigma=12,eq=brightness=-0.10:saturation=0.85,fps=24,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.5[b];[a][b]concat=n=2:v=1:a=0[v0];[5:v]format=rgba,fade=t=in:st=4.45:d=0.18:alpha=1,fade=t=out:st=6.95:d=0.45:alpha=1[ti];[v0][ti]overlay=0:0:enable='between(t,4.4,7.43)':eof_action=pass[vt];[vt][3:v]overlay=0:0:enable='between(t,7.55,{AT['09c']+3.34:.2f})*not(between(t,{AT['08b']+1.4:.2f},{AT['09a']+.3:.2f}))':eof_action=pass[v1];[v1][4:v]overlay=0:0:enable='between(t,{FILM+.35:.2f},{END})':eof_action=pass[v2]"
print(f'ffmpeg -y -loglevel error -framerate 24 -i seq31/%05d.png -loop 1 -framerate 24 -t {END-FILM:.3f} -i {last} -i out31/mixn.wav -loop 1 -framerate 24 -t {END} -i ov31/badge.png -loop 1 -framerate 24 -t {END} -i ov31/end.png -loop 1 -framerate 24 -t 9 -i brand/title.png -filter_complex "{f}" -map "[v2]" -map 2:a -c:v libx264 -preset slow -crf 18 -maxrate 5200k -bufsize 10400k -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -t {END} -movflags +faststart -use_editlist 0 out31/m44-3.mp4')
P
J=$(ffmpeg -hide_banner -i out31/mix.wav -af loudnorm=I=-14:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'); g(){ echo "$J" | sed -n "s/.*\"$1\" : \"\(.*\)\".*/\1/p"; }
ffmpeg -y -loglevel error -i out31/mix.wav -af "loudnorm=I=-14:TP=-2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.82:level=false" -ar 48000 out31/mixn.wav
[ "$1" = audio ] || sh out31/cmd.sh && ls -la out31/
