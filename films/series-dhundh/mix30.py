"""Milestone 44 Part 2: score + real recordings (films/sounds) + voices -> out30/mix.wav"""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/h3d')
import numpy as np, soundfile as sf, subprocess
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
from edit30 import AT as A,FILM,END,LN
S.seed(30); rng=np.random.default_rng(30); N=int((END+1)*SR); Z=lambda:np.zeros((N,2),np.float32); mus,fol,amb,vo=Z(),Z(),Z(),Z(); SD='/home/claude/studio/films/sounds/'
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
PR=rec('pouring-water-in-glass__tanweraman__pixabay-318474.mp3',1.15,2.1); FR=rec('fire-crackling__soundreality__pixabay-499636.mp3',2,40); FR=(np.tanh(FR/(rms(FR)*5))*5*rms(FR)).astype(np.float32); CR=rec('car-crash-swerving__rsf-studios__pixabay-592672.mp3',.40,2.8); DC=rec('door-creaking__dragon-studio__pixabay-335491.mp3',.6,6.4); CK=rec('clock-ticking-slow__dragon-studio__pixabay-357979.mp3',0,8.0)
def crunch(d,v): t=tt(d); return nz(bp(noise(d),200,2600)*np.exp(-t*5)*(1+.6*np.sin(2*np.pi*23*t)),v)
def squeak(d,v,f0=1500): t=tt(d); f=f0*(1+.35*t/d)+40*np.sin(2*np.pi*31*t); return nz((np.sin(2*np.pi*np.cumsum(f)/SR)+.4*bp(noise(d),1500,5000))*np.sin(np.pi*t/d)**.6*(np.sin(2*np.pi*43*t)>-.3),v)
def breath(d,v,f=(500,2600)): t=tt(d); return nz(bp(noise(d),*f)*np.sin(np.pi*t/d)**1.6,v)
def gasp(v): d=.40; t=tt(d); return nz(bp(noise(d),900,5200)*np.sin(np.pi*t/d)**1.5*(.5+t/d),v)
def fogclose(d,v): t=tt(d); return nz(lp(noise(d),300)*np.sin(np.pi*t/d)**2,v)
def palm(v): return nz(lp(noise(.25),900)*np.exp(-tt(.25)*22)+.4*np.sin(2*np.pi*95*tt(.25))*np.exp(-tt(.25)*18),v)
def bell(v,f=2350): t=tt(1.6); return nz(sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(3+h))/h for h in(1,1.51,2.43,3.2)),v)
def boom(v): d=2.6; t=tt(d); x=np.sin(2*np.pi*np.cumsum(34+90*np.exp(-t*12))/SR)*np.exp(-t*2.0)+.35*lp(noise(d),500)*np.exp(-t*7); return nz(S.room(x.astype(np.float32),.9,.5).mean(1),v)
def hb(a,b,v,sp=1.0):   # real heart, faster and faster
    t=a; x0=HB[:int(.62*SR)]
    while t<b: q=(t-a)/(b-a); ad(fol,nz(lp(x0,700).astype(np.float32),v*(.6+.4*q)),t); t+=.95/sp*(1-.35*q)
# score
def sm(i,t,p,d,v=.5,pan=0,a=0,r=None):
    if t<END: add(mus,S.note(i,p,d,v,attack=a,release=r),t,1,pan)
def ht(i,k_,t,v):
    if t<END: add(mus,S.hit(i,k_,v),t,1,0)
def dread(a,b,v=.12,lo='A1',hi='E2'):
    t=a
    while t<b-.3: d=min(4.6,b-t+.6); sm('contrabass',t,lo,d,v,-.15,.8,1.0); sm('cellos',t+.1,hi,d,v*.8,.15,.9,1.0); t+=4.2
def clus(t,d,v=.07,n=('A5','Bb5','E6','F6')): [sm('violins_trem',t+i*.05,p,d,v,(-.35,.35)[i%2],min(1.5,d*.5),.5) for i,p in enumerate(n)]
def sting(t,v=1): ht('gran_cassa',None,t,.9*v); ht('gong',None,t,.35*v); [sm('violins',t+i*.01,p,1.6,.32*v,(-.3,.3)[i%2],.01) for i,p in enumerate(('A5','Bb5','E6','F6','G#6'))]; [sm(m,t,p,1.8,.44*v,0,.02) for m,p in(('trombone','A1'),('tuba','Bb1'),('horn','E2'))]
TH_=[('E4',1.5),('F4',.5),('E4',1),('C4',1),('B3',2),('A3',1),('C4',.5),('B3',.5),('G#3',1),('A3',3)]   # Suraj's tune: slow, on a music box and kalimba
def tune(t,v=.10,beat=.62,end=1e9,up=12):
    for p,l in TH_:
        if t>end: break
        m=S.midi(p)+up; sm('glockenspiel',t,m,1.8,v,.25); sm('kalimba',t+.015,m-12,1.5,v*.7,-.25); t+=l*beat
T=A; X=lambda k:[k_ for k_ in A][[k_ for k_ in A].index(k)+1]; Z_=lambda n:A[X(n)] if n!='16' else FILM   # start of the next shot
HIT=T['03']+(16.5-.62-2.62)/8.6; RT=HIT+.0
# rain, outside / inside / on the roof
for a,b,x,v in ((0,T['02a'],OUT,.070),(T['02a'],T['03'],IN,.046),(T['03'],HIT,IN,.062),(T['04'],T['06a'],OUT,.060),(T['06a'],T['05c'],OUT,.018),(T['05c'],T['06b'],OUT,.050),(T['06b'],T['07'],OUT,.016),(T['07'],T['08'],OUT,.070),(T['08'],T['09a'],OUT,.052),(T['09a'],T['11a'],lp(OUT,700).astype(np.float32),.020),(T['11a'],T['12a'],lp(OUT,600).astype(np.float32),.014),(T['12a'],T['14a'],lp(OUT,800).astype(np.float32),.018),(T['14a'],T['14b'],OUT,.050),(T['14b'],T['15'],OUT,.062),(T['15'],T['16'],OUT,.034),(T['16'],FILM-.3,OUT,.040)): bed(x,a,b,v,.06 if a else .3,.05)
# engine: three tries, then he floors it
def crank(t,d,v): e=lp(ENG[:int(d*SR)],700).astype(np.float32); q=tt(d)[:len(e)]; ad(fol,fade(nz(e*(.35+.65*(np.sin(2*np.pi*7.5*q)>0)),v),.02,.05),t)
crank(T['02a']+.55,.55,.30); crank(T['02a']+4.95,.60,.34); crank(T['02a']+5.75,.42,.40)
q=ENG[:int((HIT-T['02a']-5.95)*SR)]; n=len(q); r_=resample_poly(np.tile(ENG[:SR*4],2),100,135).astype(np.float32)[:n]; ad(fol,fade(nz(r_*np.linspace(.4,1.25,len(r_)),.42),.10,.01),T['02a']+5.95)
for t_ in (T['03']+.10,T['03']+.90): ad(fol,fade(lev(WIP[int(2.28*SR):int(3.08*SR)],.05),.02,.1),t_)
ad(fol,fade(nz(TY,.62),.01,.05),T['03']+.62); ad(fol,nz(CR,.85),HIT); ad(fol,nz(TH(48.6,5.0),.30),HIT+.5)
hs=noise(6.4); ad(amb,fade(nz(bp(hs,2500,9000),.085),.4,2.0),T['04']); ad(fol,squeak(.9,.05,700),T['04']+.9); ad(fol,squeak(1.1,.045,620),T['04']+3.0)
# chai, chair, thunder
ad(fol,fade(nz(PR,.60),.15,.2),.10); ad(fol,fade(nz(PR,.48),.10,.3),1.95); ad(fol,squeak(.42,.30,420),T['01b']+3.95); ad(fol,crunch(.35,.18),T['01b']+3.95)
ad(fol,nz(TH(48.6,6.0),.60),T['01b']+4.0); ad(fol,nz(TH(10.6,3.4),.55),T['01c']+.95); ad(fol,nz(TH(58.2,3.6),.45),T['07']+2.7); ad(fol,nz(TH(10.6,3.4),.50),T['14a']+2.8); ad(fol,nz(lp(TH(38.0,4),500),.30),T['14b']+3.1)
# forest: his steps, and one pair too many
def step(v,f=1.0): t=tt(.24); return nz(lp(bp(noise(.24),160*f,1500*f)*np.exp(-t*20)+.8*np.sin(2*np.pi*70*f*t)*np.exp(-t*26),1800),v)
for i in range(6): ad(fol,step(.30),T['05a']+.15+i*.588,1,.05)
for i in range(6): ad(fol,step(.17,.72),T['05a']+.40+i*.588,1,-.55)
ad(fol,step(.40,.70),T['05a']+3.62,1,-.5); ad(fol,gasp(.16),T['05a']+3.95)
for i in range(19): ad(fol,step(.34),T['07']+i/2.9,1,.06*(-1)**i)
for i in range(6): ad(fol,breath(.42,.16),T['07']+.1+i*.78)
def click(v): return np.concatenate([nz(bp(noise(.03),1200,7000)*np.exp(-tt(.03)*160),v),np.zeros(int(.05*SR),np.float32),nz(bp(noise(.03),900,5000)*np.exp(-tt(.03)*160),v*.8)]).astype(np.float32)
def whine(v): t=tt(1.1); return nz(np.sin(2*np.pi*np.cumsum(1800+5200*(t/1.1)**1.6)/SR)*(t/1.1),v)
ad(fol,click(.55),T['05b']+2.15); ad(fol,whine(.030),T['05b']+.95); ad(fol,click(.60),T['05c']+1.0); ad(fol,whine(.028),T['05c']+.05); [ad(fol,nz(np.sin(2*np.pi*f*tt(.07))*np.exp(-tt(.07)*20),.10),t_) for t_,f in((T['06a'],2100),(T['06b'],2100),(T['16'],2100),(T['16']+.95,1700),(T['16']+1.75,1700))]
def zoom(v,d=.35): t=tt(d); return nz(np.sin(2*np.pi*np.cumsum(420+260*t/d)/SR)*np.sin(np.pi*t/d)**.5+.25*bp(noise(d),1500,4000),v)
ad(fol,zoom(.07),T['16']+.95); ad(fol,zoom(.07),T['16']+1.75); ad(fol,zoom(.05,.22),T['06a']+.75)
# bungalow
ad(fol,fade(nz(DC,.62),.05,.3),T['08']+1.35); ad(fol,crunch(.25,.12),T['08']+1.45); [ad(fol,step(.26,.9),T['08']+t_) for t_ in(.2,.85,1.45)]
FV={'09a':.030,'09b':.024,'09c':.018,'09d':.026,'10':.040,'11a':.012,'11b':.010}
for k_,v in FV.items(): bed(FR,T[k_],Z_(k_),v,.05,.05)
bed(FR,T['08']+2.4,T['09a'],.010,.8,.05)
for t_ in (2.55,3.15,3.75): ad(fol,step(.42,.62),T['10']+t_,1,.15); ad(fol,palm(.16),T['10']+t_+.03)
[ad(fol,squeak(.5,.05,480),t_) for t_ in(T['11a']+.3,T['11b']+3.2,T['11b']+6.2)]
# the room: one tick a second, knocks on wood, the latch
def tick(a,b,v):
    t=a
    while t<b-.1: ad(fol,nz(CK[:int(.9*SR)],v),t); t+=1.0
tick(T['12a']+.05,T['12b']-.05,.34); tick(T['12b']+.65,T['13'],.24); tick(T['13']+.25,T['14a'],.30)
def knock(v): t=tt(.35); return nz(S.room((np.sin(2*np.pi*(150+60*np.exp(-t*60))*t)*np.exp(-t*30)+.5*lp(noise(.35),900)*np.exp(-t*55)).astype(np.float32),.35,.5).mean(1),v)
for t_ in (3.0,3.28,7.5,7.78): ad(fol,knock(.72 if t_<5 else .62),T['12a']+t_)
for t_ in (.25,.53): ad(fol,knock(.66),T['12b']+t_)
[ad(fol,step(.16,.8),T['12a']+t_) for t_ in(5.1,5.8,6.5)]
ad(fol,gasp(.22),T['13']+1.0); ad(fol,breath(.8,.10),T['13']+2.2); ad(fol,breath(.9,.09),T['13']+3.3)
ad(fol,squeak(.30,.05,900),T['14a']+.45); ad(fol,breath(1.0,.09),T['15']+.7); ad(fol,breath(1.2,.08),T['15']+1.9); ad(fol,zoom(.04,.3),T['15']+1.5)
# rain on somebody's shoulders
pt=bp(noise(6.8),900,5200)*(rng.random(int(6.8*SR))>.992); ad(fol,fade(nz(np.convolve(pt,np.exp(-tt(.006)*900),'same'),.14),.6,.3),T['14b']+.3,1,-.35)
ad(fol,breath(2.2,.13,(300,1700)),T['02a']+1.7,1,-.6); ad(fol,breath(1.0,.10,(300,1500)),T['02a']+5.0,1,-.6); ad(fol,breath(.9,.13),T['02a']+.9)
hb(T['02a']+1.4,T['02a']+5.9,.34); hb(T['05b']+.2,T['05b']+2.1,.34); hb(T['05c'],T['06b'],.42,1.2); hb(T['09c']+2.8,T['09d'],.30); hb(T['12b']+.8,T['13']+.4,.34); hb(T['15']+.2,T['16'],.40,1.05); hb(T['16']+3.2,T['16']+6.0,.36)
for t_,v in((HIT,.70),(T['06a']+.02,.35),(T['06b'],1.0),(T['10']+2.55,.30),(T['13']+.50,.55),(T['16']+5.9,.55),(FILM-.38,.9)): ad(fol,boom(v),t_)
# music
dread(.1,T['02a']-.2,.13,'A1','Bb1'); clus(T['01b']+2.6,2.4,.06); sting(T['01b']+3.98,.35); tune(T['01c']+.3,.09,.66,T['02a'])
dread(T['02a'],T['02a']+5.8,.13,'A1','Bb1'); clus(T['02a']+2.6,3.2,.06); clus(T['03']+.4,1.1,.10); sting(HIT,1.0)
dread(T['04'],T['05a'],.10,'A1','E2'); clus(T['04']+3.4,2.4,.05,('E5','F5')); dread(T['05a'],T['05b'],.13,'A1','Eb2'); clus(T['05a']+3.0,1.4,.06); dread(T['05b'],T['06a'],.12,'A1','Bb1'); clus(T['05b']+1.0,1.15,.07)
sting(T['06a']+.02,.30); clus(T['06a']+.8,2.2,.09,('E5','F5','B5')); sting(T['06b'],1.25); clus(T['06b']+.1,1.7,.13,('A5','Bb5','F6','B6'))
dread(T['07'],T['08'],.16,'A1','E2'); tune(T['07']+3.2,.07,.60,T['08']-.2); dread(T['08'],T['09a'],.10,'A1','E2'); clus(T['08']+5.0,1.7,.045,('E5','F5'))
sm('cellos',T['09a']+.2,'A2',4.4,.09,-.1,1.0,1.2); sm('cellos',T['09a']+.2,'C3',4.4,.08,.1,1.0,1.2); dread(T['09b']+1.4,T['09c'],.13,'A1','Bb1'); clus(T['09b']+2.6,2.0,.06); dread(T['09c'],T['09d'],.12,'A1','Eb2'); clus(T['09c']+3.0,2.0,.07); sting(T['09d']+3.0,.18)
dread(T['10'],T['11a'],.14,'A1','Bb1'); [ht('gran_cassa',None,T['10']+t_,.35) for t_ in(2.55,3.15,3.75)]; clus(T['10']+3.2,1.4,.08)
dread(T['11a']+.8,T['12a'],.12,'A1','Eb2'); clus(T['11b']+1.2,3.0,.05,('E5','F5')); clus(T['11b']+5.4,3.3,.09)
dread(T['12a']+3.0,T['12b'],.09,'A1','Bb1'); clus(T['12b']+.3,2.0,.06); sting(T['13']+.50,.45); clus(T['13']+.6,3.8,.10,('A5','Bb5','E6','F6')); dread(T['13']+.6,T['14a'],.14,'A1','Eb2')
dread(T['14a'],T['14b'],.12,'A1','E2'); dread(T['14b'],T['15'],.12,'A1','Bb1'); clus(T['14b']+4.6,2.6,.07); dread(T['15'],T['16'],.11,'A1','Eb2')
dread(T['16'],T['16']+4.3,.10,'A1','Bb1'); clus(T['16']+4.4,3.9,.11,('A5','Bb5','F6','B6')); sting(T['16']+5.95,.9); tune(FILM+.35,.10,.52,END-.5); dread(FILM+.2,END,.08)
import trk
def lay(near,at,t0,t1,v,fi=.4,fo=.8):   # the hit near `near` falls on `at`; plays from t0 to t1
    global mus
    h=trk.hit(near); a=h-(at-t0); d=t1-t0; assert a>=0,(near,a); x=trk.piece(a,d,SR); x=x/(np.abs(x).max()+1e-9)*v; n=len(x); g=np.ones(n); q=int(fi*SR); g[:q]=np.linspace(0,1,q); q=int(fo*SR); g[-q:]=np.linspace(1,0,q); i0=int(t0*SR); f=int(.25*SR); e=np.ones(N,np.float32); e[i0:i0+n]=.12; e=np.convolve(e,np.ones(f)/f,'same'); mus=mus*e[:,None]; m=min(n,N-i0); mus[i0:i0+m]+=(x*g[:,None])[:m].astype(np.float32)
lay(16.1,T['01b']+4.0,T['01a']+.3,T['02a']+.6,.42,1.0,1.4)        # the chair moves -> title
lay(24.5,HIT,T['02a']+4.6,T['04']+1.6,.55,.8,1.6)                 # the tree
lay(53.0,T['06b'],T['05c']+.2,T['07']+1.0,.66,.4,1.2)             # photo 2
lay(83.0,T['11b']+6.0,T['11b']+1.0,T['12a']+.3,.40,1.4,.8)        # the shadow's grin
lay(90.0,T['16']+5.95,T['16']+2.0,FILM-.40,.62,1.2,.02)           # he looks up, smiling
# his second track (tribal, whispery): under the guard and under the forest, quiet, the score steps half aside
def lay2(a,t0,t1,v,fi=.8,fo=1.0):
    global mus
    d=t1-t0; x=trk.piece(a,d,SR,trk.P2); x=np.tanh(x/(rms(x)+1e-9)*v/.35)*.35; n=len(x); g=np.ones(n); q=int(fi*SR); g[:q]=np.linspace(0,1,q); q=int(fo*SR); g[-q:]=np.linspace(1,0,q); i0=int(t0*SR); f=int(.4*SR); e=np.ones(N,np.float32); e[i0:i0+n]=.45; e=np.convolve(e,np.ones(f)/f,'same'); mus=mus*e[:,None]; m=min(n,N-i0); mus[i0:i0+m]+=(x*g[:,None])[:m].astype(np.float32)
lay2(150.5,T['05a']+.2,T['05b']+1.9,.050)       # steps behind him
lay2(18.0,T['09b']+.3,T['09d']+.1,.040)         # who came with him
lay2(44.0,T['12b']+.2,T['13']+.35,.042)
lay2(20.0,T['14b']+.4,T['15'],.045)
# voices
mask=np.zeros(N,np.float32); WET={'k11':.10,'k9':.08,'k9b':.08,'k8':.08,'r9':.08,'r9b':.08,'s2':.02,'cta':.10,'c14':.22,'k14':.18,'k13':.30}
for l in LN:
    i=l['id']; x,sr=sf.read(f'/home/claude/h3d/vo2/{i}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),85).astype(np.float32); act=np.abs(x)>.02; x=x/(rms(x[act])+1e-9)*.16; x=np.tanh(x*1.25)/1.25; pan=0
    if i=='k12': x=(lp(x,1500)*1.1+.18*x).astype(np.float32)          # through the door
    if i=='k13': n1=int(3.4*SR); x=(lp(x,2100)+.25*x).astype(np.float32); pan=-.35     # below, outside
    if i=='k14': x=(lp(x,4200)).astype(np.float32); pan=.15
    if i=='c14': x=(x+.35*lp(x,300)).astype(np.float32); pan=-.25
    g={'s2':1.2,'k12':1.05,'k13':.95,'k14':1.05,'c14':1.25,'n1':1.1,'n16':1.15}.get(i,1); w=WET.get(i,.04); y=np.concatenate([x,np.zeros(int(1.3*SR),np.float32)]); r=S.room(y,.9 if w>.15 else .35,1.0)[:len(y)]
    if i=='s2': y=(y+.55*lp(y,260)).astype(np.float32); o=np.stack([y*1.12,y*.66],1)
    else: o=np.stack([y*(1-pan),y*(1+pan)],1)*(1-w*.4)+r*w*1.6
    o=(o*g).astype(np.float32); a=int(l['at']*SR); o=o[:N-a]; vo[a:a+len(o)]+=o; mask[a:a+len(x)]=1
def gate(b,a,c,f=.02): i,j,n=int(a*SR),int(c*SR),int(f*SR); e=np.ones(N,np.float32); e[i:j]=0; e[i-n:i]=np.linspace(1,0,n); e[j:j+n]=np.linspace(0,1,n); return b*e[:,None]
mus=gate(mus,HIT-.10,HIT-.005,.01); amb=gate(amb,HIT-.10,HIT-.005,.01)            # a hole before the crash
mus=gate(mus,T['05c']+1.2,T['06b']-.005,.05)                                       # and before photo 2
mus=gate(mus,T['14b']+4.3,T['14b']+5.75,.25); amb=gate(amb,T['14b']+4.5,T['14b']+5.7,.25) if False else amb   # the chair answers in near silence
vo=gate(vo,T['14a']+.55,T['14a']+.60,.02) if False else vo
kk=int(.15*SR); q=np.convolve(mask,np.ones(kk)/kk,'same')[:,None]; mix=mus*.95*(1-.45*q)+amb*.82*(1-.45*q)+fol*.95*(1-.30*q)+vo*1.55; mix=mix[:int(END*SR)]; mix=np.tanh(mix*1.1)/1.1
for n_,b in(('mus',mus),('fol',fol),('amb',amb),('vo',vo*1.55)): print(n_,round(20*np.log10(rms(b)+1e-9),1),'pk',round(float(np.abs(b).max()),2))
import os; os.makedirs('/home/claude/h3d/out30',exist_ok=True); sf.write('/home/claude/h3d/out30/mix.wav',mix/np.abs(mix).max()*.9,SR); print('ok',len(mix)/SR)
