"""f/<shot>/*.png (24 fps, or f24/ after tween.py) + out/mix.wav + titles -> out/film.mp4 (1080x1920, 24 fps, -14 LUFS). python3 assemble.py"""
import os,json,re,subprocess as S
from edit import E,END,FILM,FPS
pic=(lambda n,i:f'f/{n}/{i:04d}.png') if FPS==24 else (lambda n,i:f'f24/{n}/{i:05d}.png')
os.chdir(os.path.dirname(os.path.abspath(__file__))); TITLE=(.8,3.2); BADGE=(3.4,FILM)      # seconds on screen
os.makedirs('seq',exist_ok=True); [os.remove('seq/'+f) for f in os.listdir('seq')]; k=0
for n,d in E:
    for i in range(round(d*24)): os.symlink(os.path.abspath(pic(n,i)),f'seq/{k:05d}.png'); k+=1
last=os.path.abspath(pic(E[-1][0],round(E[-1][1]*24)-1))
r=S.run(['ffmpeg','-hide_banner','-i','out/mix.wav','-af','loudnorm=I=-14:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
S.run(['ffmpeg','-y','-v','error','-i','out/mix.wav','-af',f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.82:level=false",'-ar','48000','out/mixn.wav'],check=True)
f=f"[0:v]format=yuv420p,setsar=1[a];[1:v]scale=1080:1920,gblur=sigma=12,eq=brightness=-0.10:saturation=0.85,fps=24,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.5[b];[a][b]concat=n=2:v=1:a=0[v0];[3:v]format=rgba,fade=t=in:st={TITLE[0]}:d=0.2:alpha=1,fade=t=out:st={TITLE[1]-.5}:d=0.45:alpha=1[ti];[v0][ti]overlay=0:0:enable='between(t,{TITLE[0]},{TITLE[1]})':eof_action=pass[v1];[v1][4:v]overlay=0:0:enable='between(t,{BADGE[0]},{BADGE[1]:.2f})':eof_action=pass[v2];[v2][5:v]overlay=0:0:enable='between(t,{FILM+.35:.2f},{END})':eof_action=pass[v]"
img=lambda p,d:['-loop','1','-framerate','24','-t',f'{d}','-i',p]
S.run(['ffmpeg','-y','-v','error','-framerate','24','-i','seq/%05d.png',*img(last,round(END-FILM,3)),'-i','out/mixn.wav',*img('out/title.png',TITLE[1]+.5),*img('out/badge.png',END),*img('out/end.png',END),'-filter_complex',f,'-map','[v]','-map','2:a','-c:v','libx264','-preset','slow','-crf','18','-maxrate','5200k','-bufsize','10400k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-t',str(END),'-movflags','+faststart','out/film.mp4'],check=True)
print('out/film.mp4',os.path.getsize('out/film.mp4')//1000,'kB')
