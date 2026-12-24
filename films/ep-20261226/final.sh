#!/bin/sh
# frames/ + out/mix.wav + ov/ -> out/kharmaas-ki-baraat.mp4 (1080x1920, 24 fps, -14 LUFS)
cd /home/claude/e23; FR=${1:-frames}
J=$(ffmpeg -hide_banner -i out/mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'); g(){ echo "$J" | sed -n "s/.*\"$1\" : \"\(.*\)\".*/\1/p"; }
ffmpeg -y -loglevel error -i out/mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 out/mixn.wav
python3 - "$FR" <<'P' > out/cmd.sh
import json,sys
L=json.load(open('ov/list.json')); inp=''.join(f' -loop 1 -framerate 24 -t 89.6 -i ov/{n}.png' for n,_,_ in L); f='[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,fps=24[v0];'
for k,(n,a,b) in enumerate(L): f+=f'[v{k}][{k+2}:v]overlay=0:0:enable=\'between(t,{a},{b})\':eof_action=pass[v{k+1}];'
print(f'ffmpeg -y -loglevel error -framerate 12 -i {sys.argv[1]}/%04d.png -i out/mixn.wav{inp} -filter_complex "{f[:-1]}" -map "[v{len(L)}]" -map 1:a -c:v libx264 -preset veryfast -crf 21.5 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -t 89.6 -movflags +faststart -use_editlist 0 out/kharmaas-ki-baraat.mp4')
P
sh out/cmd.sh && ls -la out
