"""trim silences, resample to 48k, per-frame loudness envelope (for lip-sync) -> work/voice.json + work/vo/<id>.wav"""
import numpy as np, wave, json, os, subprocess
V='/home/claude/ep19/voice/'; O='/home/claude/ep19/work/vo/'; os.makedirs(O, exist_ok=True)
out={}
for vid in ['p0','n1','x1','a1','p1','n2','n3','p2','x2','a2','p3','n4','n5']:
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',V+vid+'.wav','-ac','1','-ar','48000',O+vid+'_r.wav'],check=True)
    w=wave.open(O+vid+'_r.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    win=480; e=np.sqrt(np.convolve(x**2,np.ones(win)/win,'same')); thr=max(0.01,e.max()*0.06)
    idx=np.where(e>thr)[0]; a=max(0,idx[0]-int(0.06*48000)); b=min(len(x),idx[-1]+int(0.12*48000))
    y=x[a:b]
    if vid in ('x1','x2'):  # robotic: light ring-mod + short slap echo
        t=np.arange(len(y))/48000; y=0.75*y+0.25*y*np.sin(2*np.pi*55*t)
        d=int(0.045*48000); y=np.concatenate([y,np.zeros(d)]); y[d:]+=0.35*y[:-d]
    y=y/np.abs(y).max()*0.89
    ww=wave.open(O+vid+'.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(48000); ww.writeframes((y*32767).astype(np.int16).tobytes()); ww.close()
    hop=2000  # 24 fps
    env=[float(np.sqrt(np.mean(y[i:i+hop]**2))) for i in range(0,len(y),hop)]
    m=max(env); env=[round(v/m,3) for v in env]
    out[vid]={'dur':round(len(y)/48000,3),'env':env}
    print(vid,out[vid]['dur'])
json.dump(out,open('/home/claude/ep19/work/voice.json','w'))
