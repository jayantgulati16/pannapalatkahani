"""voice/*.wav (raw takes, 24 kHz mono) -> vo/*.wav trimmed, long pauses shortened, plus vo/dur.json (edit.py reads it). CUT = {id: (from, to)} for takes with extra words."""
import wave,json,os,glob,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('vo',exist_ok=True); CUT={}; PAUSE={}; R={}
for p in sorted(glob.glob('voice/*.wav')):
    i=os.path.basename(p)[:-4]; w=wave.open(p); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768; c0,c1=CUT.get(i,(0,None)); a=a[int(c0*sr):None if c1 is None else int(c1*sr)]
    k=sr//50; e=np.array([np.sqrt((a[j*k:j*k+k]**2).mean()) for j in range(len(a)//k)]); q=e<max(.004,.05*np.percentile(e,95)); keep=[]; run=0; lead=True; mx=int(PAUSE.get(i,.6)*50)
    for j,x in enumerate(q):
        run=run+1 if x else 0; lead=lead and x
        if not lead and run<=mx: keep.append(a[j*k:j*k+k])
    b=np.concatenate(keep); f=int(.015*sr); b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); b=b/np.abs(b).max()*.85; o=wave.open(f'vo/{i}.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((b*32767).astype('<i2').tobytes()); o.close(); R[i]=round(len(b)/sr,2)
json.dump(R,open('vo/dur.json','w')); print(R)
