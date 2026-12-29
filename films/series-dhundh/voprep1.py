"""voices -> vo/*.wav (trimmed), durations"""
import wave,subprocess,json,os,numpy as np
D='/home/claude/h3d/voice1/'; O='/home/claude/h3d/vo/'; os.makedirs(O,exist_ok=True); SR=24000
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
def wr(p,a): w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes()); w.close()
def tight(a,mx):
    k=SR//50; e=np.array([np.sqrt((a[i*k:i*k+k]**2).mean()) for i in range(len(a)//k)]); q=e<max(.004,.05*np.percentile(e,95)); keep=[]; run=0; n=int(mx*50); lead=True
    for i,x in enumerate(q):
        run=run+1 if x else 0; lead=lead and x
        if lead: continue
        if run<=n: keep.append(a[i*k:i*k+k])
    b=np.concatenate(keep); f=int(.015*SR); b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); return b
C=dict(n1=('n1',0,None,.75),n2=('n2',0,None,.5),n8=('n8',0,None,.65),n10=('n10',0,None,.6),n12=('n12',0,None,.65),r4=('r4',0,None,.4),r6b=('r6',.32,1.62,.3),r6d=('r6',2.65,3.9,.3),r6f=('r6',4.55,None,.5),r9=('r9',0,None,.3),r11=('r11',0,None,.5),r13=('old/r11',8.35,13.15,.6),g1=('g1',0,None,.5),g2=('g2',0,None,.7),g3=('g3',0,None,.8),m11=('m11',0,None,.9),d3=('d3',0,None,.5),d9=('d9',0,None,.45),s14=('s14',0,None,.6),cta=('cta',0,None,.4))
R={}
for k,(s,a,b,mx) in C.items():
    if k=='r13' and os.path.exists(D+'r13.wav'): s,a,b='r13',0,None
    x=tight(rd(D+s+'.wav')[int(a*SR):None if b is None else int(b*SR)],mx); x=x/(np.abs(x).max()+1e-9)*.85; wr(O+k+'.wav',x); R[k]=round(len(x)/SR,2)
json.dump(R,open(O+'dur.json','w')); print(R)
