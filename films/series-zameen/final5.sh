#!/bin/sh
# f5/<shot>/*.png + out/mix5.wav + ov5/ -> out/zameen-p5.mp4 (1080x1920, 24 fps, -14 LUFS)
cd /home/claude/b3d; python3 - <<'P' > out/cmd5.sh
import json,os
from edit5 import E,END,FILM
os.makedirs('seq5',exist_ok=True); [os.remove('seq5/'+f) for f in os.listdir('seq5')]
k=0
for n,d in E:
    for i in range(round(d*12)): os.symlink((f'/home/claude/b3d/f4/12/{i+37:04d}.png' if n=='r0' else f'/home/claude/b3d/f5/{n}/{i:04d}.png'),f'seq5/{k:05d}.png'); last=(f'/home/claude/b3d/f4/12/{i+37:04d}.png' if n=='r0' else f'/home/claude/b3d/f5/{n}/{i:04d}.png'); k+=1
L=json.load(open('ov5/list.json')); inp=''.join(f' -loop 1 -framerate 24 -t {END} -i ov5/{n}.png' for n,_,_ in L)
f=f'[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,fps=24,format=yuv420p[a];[1:v]scale=1080:1920,gblur=sigma=14,eq=brightness=-0.10:saturation=0.8,fps=24,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.35[b];[a]setsar=1[a1];[a1][b]concat=n=2:v=1:a=0[v0];'
for q,(n,a,b) in enumerate(L): f+=f"[v{q}][{q+3}:v]overlay=0:0:enable='between(t,{a},{b})':eof_action=pass[v{q+1}];"
print(f'ffmpeg -y -loglevel error -framerate 12 -i seq5/%05d.png -loop 1 -framerate 24 -t {END-FILM:.3f} -i {last} -i out/mixn5.wav{inp} -filter_complex "{f[:-1]}" -map "[v{len(L)}]" -map 2:a -c:v libx264 -preset veryfast -crf 20 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -t {END} -movflags +faststart -use_editlist 0 out/zameen-p5.mp4')
P
J=$(ffmpeg -hide_banner -i out/mix5.wav -af loudnorm=I=-14:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'); g(){ echo "$J" | sed -n "s/.*\"$1\" : \"\(.*\)\".*/\1/p"; }
ffmpeg -y -loglevel error -i out/mix5.wav -af "loudnorm=I=-14:TP=-2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 out/mixn5.wav
sh out/cmd5.sh && ls -la out/zameen-p5.mp4
