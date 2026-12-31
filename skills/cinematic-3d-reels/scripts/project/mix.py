"""Sound: beds, hits and voices on the edit's clock -> out/mix.wav (48 kHz stereo). Put recordings in sounds/. Works without any file (it skips what is missing)."""
import os,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,resample_poly
from edit import AT as A,E,END,FILM,LN
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('out',exist_ok=True); SR=48000; N=int((END+1)*SR); mus,fol,amb,vo=[np.zeros((N,2),np.float32) for _ in range(4)]; rng=np.random.default_rng(1)
NEXT=lambda n:([a for a in A.values() if a>A[n]]+[FILM])[0]; tt=lambda d:np.arange(int(d*SR))/SR; rms=lambda x:np.sqrt((x**2).mean())+1e-9
filt=lambda x,f,t:sosfilt(butter(2,f,t,fs=SR,output='sos'),x).astype(np.float32); lp=lambda x,f:filt(x,f,'low'); hp=lambda x,f:filt(x,f,'high'); bp=lambda x,a,b:filt(x,(a,b),'band'); noise=lambda d:rng.normal(0,.3,int(d*SR)).astype(np.float32); nz=lambda x,v:(x/(np.abs(x).max()+1e-9)*v).astype(np.float32)
def rec(f,a=0,d=None):     # a piece of a real recording, mono
    p='sounds/'+f
    if not os.path.exists(p): return None
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',p,'-ac','1','-ar',str(SR),'-f','f32le','/tmp/_r.raw'],check=True); return np.fromfile('/tmp/_r.raw','f4')
def fade(x,i=.03,o=.05): x=x.copy(); n,m=int(i*SR),int(o*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def put(b,x,t,g=1,pan=0):
    if x is None: return
    a=int(t*SR); x=x[:max(0,N-a)]*g; b[a:a+len(x),0]+=x*(1-max(0,pan)); b[a:a+len(x),1]+=x*(1+min(0,pan))
def bed(x,t0,t1,v,i=.1,o=.1,pan=0):   # loop a recording under a scene at level v (rms)
    if x is None: return
    n=int((t1-t0)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; put(amb,fade(y/rms(y)*v,i,o),t0,1,pan)
def room(x,d=.8,w=.3): n=int(d*SR); ir=rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*7/d); L=len(x)+n; F=1<<int(np.ceil(np.log2(L))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:L]; return np.concatenate([x,np.zeros(n)])*(1-w)+nz(y,np.abs(x).max())*w
def boom(v): t=tt(2.6); return nz(np.sin(2*np.pi*np.cumsum(34+90*np.exp(-t*12))/SR)*np.exp(-t*2)+.35*lp(noise(2.6),500)*np.exp(-t*7),v)
def drone(t0,t1,v,f=55): t=tt(t1-t0); x=sum(np.sin(2*np.pi*f*k*t+np.sin(t*.7*k))/k for k in(1,1.5,2,2.99)); put(mus,fade(nz(lp(x.astype(np.float32),700),v),.8,.8),t0)
def scream(t0,d,v): t=tt(d); put(mus,nz(sum(np.sin(2*np.pi*f*(1+.004*np.sin(2*np.pi*6*t+i))*t) for i,f in enumerate((880,932,1318,1397,1661)))*(t/d)**2,v),t0)   # high cluster that rises into a cut
def step(v): t=tt(.24); return nz(lp(noise(.24),1500)*np.exp(-t*20)+.8*np.sin(2*np.pi*70*t)*np.exp(-t*26),v)
# --- the film ---------------------------------------------------------------
rain=rec('rain.mp3',5,60) ; rain=rain if rain is not None else hp(lp(noise(6),6000),400); fire=rec('fire.mp3',2,30); tick=rec('clock.mp3',0,.9)
bed(rain,A['chase'],NEXT('chase'),.06,.3); bed(lp(rain,700),A['behind'],FILM,.02); bed(fire,A['behind'],NEXT('behind'),.02); drone(0,END,.13)
for i in range(int((NEXT('chase')-A['chase'])*2.9)): put(fol,step(.32),A['chase']+i/2.9,1,.08*(-1)**i)
for i in range(4): put(fol,nz(tick,.3) if tick is not None else nz(bp(noise(.04),1500,6000)*np.exp(-tt(.04)*150),.2),A['zoom']+.1+i)
scream(A['behind']+2,2.0,.10); put(fol,boom(.8),A['zoom']+.5); scream(A['zoom']+.6,3.2,.12)
# --- voices: duck everything under them; f= colours a voice (phone, door), pan places it ----------------
mask=np.zeros(N,np.float32); WET={}; PAN={}
for l in LN:
    p=f"vo/{l['id']}.wav"
    if not os.path.exists(p): continue
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768; x=hp(resample_poly(x,SR,w.getframerate()).astype(np.float32),85); x=x/rms(x[np.abs(x)>.02])*.16; x=np.tanh(x*1.25)/1.25; a=int(l['at']*SR); mask[a:a+len(x)]=1; put(vo,room(x,.9,WET.get(l['id'],.05)).astype(np.float32),l['at'],1,PAN.get(l['id'],0))
k=int(.15*SR); q=np.convolve(mask,np.ones(k)/k,'same')[:,None]; m=mus*(1-.45*q)+amb*.85*(1-.45*q)+fol*(1-.3*q)+vo*1.55; m=np.tanh(m[:int(END*SR)]*1.1)/1.1; m=m/np.abs(m).max()*.9
o=wave.open('out/mix.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((m*32767).astype('<i2').tobytes()); o.close(); print('out/mix.wav',round(len(m)/SR,2),'s')
