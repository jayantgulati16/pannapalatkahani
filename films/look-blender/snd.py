import numpy as np, wave
sr=48000; D=6.5; n=int(sr*D); t=np.arange(n)/sr; r=np.random.default_rng(4)
def filt(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); return np.fft.irfft(X*np.exp(-(lo/np.maximum(f,1))**4)*np.exp(-(f/hi)**4),len(x))
def nz(a): return a/np.abs(a).max()
out=np.zeros((n,2))
def add(x,at,g,pan=0):
    i=int(at*sr); m=min(len(x),n-i); 
    if m>0: out[i:i+m,0]+=x[:m]*g*(1-max(0,pan)); out[i:i+m,1]+=x[:m]*g*(1+min(0,pan))
w=nz(filt(r.normal(size=n),180,700))*(.6+.4*np.sin(t*1.3)); add(w,0,.16,-.2); add(nz(filt(r.normal(size=n),90,350)),0,.12,.2)
# crickets, stop when he stops
c=np.sin(2*pi*4300*t)*(np.sin(2*pi*31*t)>0)*(np.sin(2*pi*2.1*t)>.2) if (pi:=np.pi) else 0
c=c*np.clip((2.0-t)/.15,0,1); add(filt(c,2500,9000),0,.035,.3)
def step():
    k=int(.16*sr); e=np.exp(-np.arange(k)/sr*32); return nz(filt(r.normal(size=k)*e,60,420))+.35*nz(filt(r.normal(size=k)*np.exp(-np.arange(k)/sr*45),1200,5200))
per=1/.95
for k in range(8):
    a=(k*.5)*per
    if a<1.95: add(step(),a+.02,.42,(-1)**k*.15)
# lantern creak
for a in (.35,1.4,2.05):
    k=int(.22*sr); q=np.arange(k)/sr; add(np.sin(2*np.pi*(900+260*np.sin(q*22))*q)*np.sin(np.pi*q/.22)**2,a,.035,-.4)
# payal behind him
def payal(at,g):
    for j in range(7):
        k=int(.35*sr); q=np.arange(k)/sr; f=r.uniform(5200,8200); add(np.sin(2*np.pi*f*q)*np.exp(-q*22),at+j*.022+r.uniform(0,.01),g*r.uniform(.4,1),.35)
payal(2.02,.05); payal(2.95,.06); payal(5.6,.06)
# drone + heartbeat
dr=(np.sin(2*np.pi*46*t)+.6*np.sin(2*np.pi*48.7*t)+.3*np.sin(2*np.pi*69*t))*np.clip((t-2.1)/2,0,1); add(dr,0,.13)
for a in (2.45,2.62,3.05,3.22,3.68,3.8,4.15,4.27):
    k=int(.2*sr); q=np.arange(k)/sr; add(np.sin(2*np.pi*(62-90*q)*q)*np.exp(-q*20),a,.5)
# hand thud
k=int(.3*sr); q=np.arange(k)/sr; add(np.sin(2*np.pi*75*q)*np.exp(-q*16)+.4*nz(filt(r.normal(size=k),200,1500))*np.exp(-q*40),3.17,.55,.3)
def cluster(at,L,g,base,at_=.01):
    k=int(L*sr); q=np.arange(k)/sr; x=0
    for s in (0,1,2,5.5,6.5,11): 
        f=base*2**(s/12); ph=2*np.pi*f*q+3*np.sin(2*np.pi*6.1*q+s); x=x+sum(np.sin(h*ph)/h for h in range(1,7))
    add(nz(x)*np.minimum(q/at_,1)*np.exp(-q*2.0/L),at,g)
cluster(3.45,1.2,.26,392); cluster(4.86,1.64,.24,196,.05); cluster(4.86,1.64,.10,784,.3)
k=int(1.4*sr); q=np.arange(k)/sr; add(np.sin(2*np.pi*(55-14*q)*q)*np.exp(-q*2.6),4.88,.6)
out*=np.minimum(1,(D-t)/.12)[:,None]; out=np.tanh(out*1.15); out*=.89/np.abs(out).max()
with wave.open('snd.wav','wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr); f.writeframes((out*32767).astype('<i2').tobytes())
