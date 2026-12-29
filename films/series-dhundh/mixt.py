"""धुंध का घर teaser: score + real recordings (films/sounds) + voices -> out29/mix.wav"""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/h3d')
import numpy as np, soundfile as sf, subprocess
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
END=8.0
S.seed(29); rng=np.random.default_rng(29); N=int((END+1)*SR); Z=lambda:np.zeros((N,2),np.float32); mus,fol,amb,vo=Z(),Z(),Z(),Z(); SD='/home/claude/studio/films/sounds/'
tt=lambda d:np.arange(int(d*SR))/SR
def nz(x,v): return (x/(np.abs(x).max()+1e-9)*v).astype(np.float32)
def noise(d): return np.concatenate([_nz(d),np.zeros(8)])[:int(d*SR)]
def ad(b,x,t,g=1,pan=0):
    if 0<=t<END: add(b,x.astype(np.float32),t,g,pan)
def rec(f,a=0,d=None):   # a piece of a real recording, mono
    p='/tmp/_rec.wav'; subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',SD+f,'-ac','1','-ar',str(SR),p],check=True); return sf.read(p,dtype='float32')[0]
def fade(x,i=.05,o=.05): x=x.copy(); n,m=int(i*SR),int(o*SR); n and x.__setitem__(slice(0,n),x[:n]*np.linspace(0,1,n)); m and x.__setitem__(slice(-m,None),x[-m:]*np.linspace(1,0,m)); return x
rms=lambda x:np.sqrt((x**2).mean()); lev=lambda x,v:x/(rms(x)+1e-9)*v
def bed(x,t0,t1,v,i=.08,o=.08,pan=0): n=int((t1-t0)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; ad(amb,fade(lev(y,v),i,o),t0,1,pan)
IN=rec('rain-inside-car__donrain__pixabay-113602.mp3',5,120); OUT=rec('rain-and-thunders__humanoide9000__324588.mp3',18.2,4.4); OUT=np.concatenate([OUT[:-SR//2],OUT[-SR//2:]*np.linspace(1,0,SR//2)+OUT[:SR//2]*np.linspace(0,1,SR//2)])
ENG=rec('car-interior-engine__jadeallencook__pixabay-339218.mp3',8,34); WIP=rec('car-wipers__freesound-community__pixabay-55162.mp3',0,16); KN=rec('knock-on-glass__freesound-community__pixabay-32771.mp3',5.70,1.0); KN1=rec('knock-on-glass__freesound-community__pixabay-32771.mp3',9.28,.30); TY=rec('tire-screech__floraphonic__pixabay-202584.mp3'); TH=lambda a,d:rec('rain-and-thunders__humanoide9000__324588.mp3',a,d); HB=rec('heartbeat-80bpm__loudernoises__332819.flac',0,20)
def boom(v): d=2.6; t=tt(d); x=np.sin(2*np.pi*np.cumsum(34+90*np.exp(-t*12))/SR)*np.exp(-t*2.0)+.35*lp(noise(d),500)*np.exp(-t*7); return nz(S.room(x.astype(np.float32),.9,.5).mean(1),v)
def sm(i,t,p,d,v=.5,pan=0,a=0,r=None):
    if t<END: add(mus,S.note(i,p,d,v,attack=a,release=r),t,1,pan)
def ht(i,k_,t,v):
    if t<END: add(mus,S.hit(i,k_,v),t,1,0)
def dread(a,b,v=.12,lo='A1',hi='E2'):
    t=a
    while t<b-.3: d=min(4.6,b-t+.6); sm('contrabass',t,lo,d,v,-.15,.8,1.0); sm('cellos',t+.1,hi,d,v*.8,.15,.9,1.0); t+=4.2
def clus(t,d,v=.07,n=('A5','Bb5','E6','F6')): [sm('violins_trem',t+i*.05,p,d,v,(-.35,.35)[i%2],min(1.5,d*.5),.5) for i,p in enumerate(n)]
def sting(t,v=1): ht('gran_cassa',None,t,.9*v); ht('gong',None,t,.35*v); [sm('violins',t+i*.01,p,1.6,.32*v,(-.3,.3)[i%2],.01) for i,p in enumerate(('A5','Bb5','E6','F6','G#6'))]; [sm(m,t,p,1.8,.44*v,0,.02) for m,p in(('trombone','A1'),('tuba','Bb1'),('horn','E2'))]

bed(OUT,0,8.0,.075,.02,.02); bed(lp(ENG,1500).astype(np.float32),0,8.0,.055,.02,.02)
ad(fol,nz(TH(48.6,5),.62),1.88); ad(fol,nz(TH(10.6,2.7),.75),5.26); ad(fol,boom(.55),.60); ad(fol,boom(1.0),5.26)
import trk; H=trk.hit(90.0); x=trk.piece(H-5.27,8.0,SR); x=x/(np.abs(x).max())*.62; g_=np.ones(len(x)); a_=int(.05*SR); g_[:a_]=np.linspace(0,1,a_); mus[:len(x)]+=(x*g_[:,None])[:N].astype(np.float32); [sm(m,5.29+i*.01,p,1.2,.10,0,.01) for i,(m,p) in enumerate((('violins','A5'),('violins','Bb5')))]
mask=np.zeros(N,np.float32)
for f_,t0,g in(('te1',.70,1.25),('te2',2.45,1.15)):
    x,sr=sf.read(f'/home/claude/h3d/vo/{f_}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),70).astype(np.float32); act=np.abs(x)>.02; x=np.tanh(x/(rms(x[act])+1e-9)*.16*1.4)/1.4; y=np.concatenate([x,np.zeros(int(1.2*SR),np.float32)]); r=S.room(y,.8,1.0)[:len(y)]; o=(np.stack([y+.25*lp(y,200)]*2,1)*.92+r*.22)*g; i0=int(t0*SR); o=o[:N-i0].astype(np.float32); vo[i0:i0+len(o)]+=o; mask[i0:i0+len(x)]=1
k_=int(.12*SR); q=np.convolve(mask,np.ones(k_)/k_,'same')[:,None]; mix=mus*(1-.4*q)+amb*(1-.4*q)+fol*(1-.3*q)+vo*1.6; mix=np.tanh(mix[:int(8*SR)]*1.1)/1.1; e=int(.06*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]; sf.write('/home/claude/h3d/out29/teaser.wav',mix/np.abs(mix).max()*.9,SR); print('ok')
