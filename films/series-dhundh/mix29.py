"""धुंध का घर Part 1: score + real recordings (films/sounds) + voices -> out29/mix.wav"""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/h3d')
import numpy as np, soundfile as sf, subprocess
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
from edit1 import AT as A,FILM,END,LN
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
# rain: inside / outside
R0=A['06e']+5.10; R1=A['06e']+6.05
for a,b,x,v in ((0,A['02a']-.35,IN,.050),(A['02a'],A['03a'],OUT,.075),(A['03a'],A['05'],IN,.060),(A['05'],A['06a'],IN,.052),(A['06a'],R0,OUT,.046),(A['06a'],R0,IN,.03),(R1,A['07'],OUT,.046),(A['07'],A['08'],OUT,.066),(A['08'],A['08']+4.8,OUT,.066),(A['08']+4.8,A['09a'],OUT,.030),(A['09a'],A['10']+3.6,IN,.036),(A['10']+3.6,A['13'],IN,.020),(A['13'],A['13']+8.45,IN,.022)): bed(x,a,b,v,.04 if a else .3,.04)
# engine
for a,b,v in ((A['02b'],A['03a'],.05),(A['03a'],A['04']+2.7,.055),(A['04']+2.7,A['07'],.014),(A['07'],A['07']+3.5,.05),(A['08'],A['08']+5.4,.045),(A['09a'],A['10']+3.6,.040),(A['10']+3.6,A['10']+4.2,.02)): bed(lp(ENG,900 if a in(A['07'],A['08']) else 4000).astype(np.float32),a,b,v,.10,.35)
bed(lp(ENG,220).astype(np.float32),A['07']+2.0,A['07']+6.4,.03,.6,1.6)
# wiper strokes: real blade, one per half cycle
STR=[2.28,3.62,4.52,5.42,6.27,7.07]; k=0
def stroke(t,v): 
    global k; x=WIP[int(STR[k%6]*SR):int((STR[k%6]+.80)*SR)]; k+=1; ad(fol,fade(lev(x,.06*v),.02,.10),t,1,-.1 if k%2 else .1)
for a,b,p,v in ((A['01']+.2,A['01']+5.6,.90,.6),(A['03a'],A['03b'],.90,1.0),(A['03b'],A['04'],.90,.45),(A['04'],A['05'],.85,1.0),(A['09a'],A['10'],.90,.45),(A['10'],A['11a'],.90,1.25)):
    t=a
    while t<b-.3: stroke(t,v); t+=p
# events
ad(fol,nz(TH(48.6,6.0),.62),A['02a']+2.25); ad(fol,nz(TH(10.6,3.4),.50),A['02b']+3.35); ad(fol,nz(lp(TH(31.0,6),400),.30),A['01']+.2); ad(fol,nz(TH(58.2,3.6),.34),A['07']+.2); ad(fol,nz(lp(TH(38.0,4),500),.22),A['06c']+1.0)
ad(fol,fade(nz(TY,.55),.01,.2),A['04']+1.88); ad(fol,fade(nz(TY[:int(1.1*SR)],.62),.01,.25),A['10']+3.52); ad(fol,fade(nz(KN,.75),.005,.1),A['05']+1.40)
def crunch(d,v): t=tt(d); return nz(bp(noise(d),200,2600)*np.exp(-t*5)*(1+.6*np.sin(2*np.pi*23*t)),v)
ad(fol,crunch(.8,.25),A['04']+2.75); ad(fol,crunch(.8,.25),A['10']+4.0); ad(fol,nz(thump() if callable(thump) and False else np.sin(2*np.pi*np.cumsum(50+90*np.exp(-tt(.6)*20))/SR)*np.exp(-tt(.6)*7),.5),A['04']+2.80)
def radio(d,v,tune=0): t=tt(d); f=900+700*np.sin(2*np.pi*.7*t)+500*np.sin(2*np.pi*1.9*t+1); w_=np.sin(2*np.pi*np.cumsum(f)/SR)*tune; return nz(bp(noise(d),500,4200)*(.7+.5*np.abs(lp(noise(d),9))*20)+w_*.5*np.abs(noise(d)).max(),v)
ad(fol,fade(radio(3.9,.045),.05,.05),A['03a']+.25); ad(fol,fade(radio(1.25,.20,1),.02,.03),A['09a']+.32); ad(fol,fade(radio(A['09b']+1.45-A['09a']-1.55,.055,.25),.05,.01),A['09a']+1.55)
clk=lambda v:nz(bp(noise(.05),900,5000)*np.exp(-tt(.05)*130),v); ad(fol,clk(.30),A['09b']+1.46); ad(fol,clk(.18),A['09a']+1.50); ad(fol,clk(.20),A['07']+2.62)
def bell(v,f=2350): t=tt(1.6); return nz(sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(3+h))/h for h in(1,1.51,2.43,3.2)),v)
for t_,v in((1.0,.05),(2.6,.04),(4.9,.06)): ad(fol,bell(v),A['01']+t_)
for i in range(7): ad(fol,bell(.05+.012*i,2350+rng.uniform(-30,30)),A['12b']+3.5+i*.48+rng.uniform(-.04,.04),1,.1)
ad(fol,bell(.07),A['13']+.3); ad(fol,bell(.12),A['13']+9.0)
def squeak(d,v,f0=1500): t=tt(d); f=f0*(1+.35*t/d)+40*np.sin(2*np.pi*31*t); return nz((np.sin(2*np.pi*np.cumsum(f)/SR)+.4*bp(noise(d),1500,5000))*np.sin(np.pi*t/d)**.6*(np.sin(2*np.pi*43*t)>-.3),v)
def palm(v): return nz(lp(noise(.25),900)*np.exp(-tt(.25)*22)+.4*np.sin(2*np.pi*95*tt(.25))*np.exp(-tt(.25)*18),v)
ad(fol,palm(.40),A['06e']+.10); ad(fol,palm(.45),A['11a']+.95); ad(fol,squeak(.9,.07),A['11a']+3.4); ad(fol,squeak(.8,.08),A['11c']+1.75); ad(fol,squeak(.7,.07),A['12b']+3.1)
for i in range(5): ad(fol,squeak(.24,.12,1300+120*i),A['13']+5.42+.26*i,1,.25)
ad(fol,squeak(.5,.12,900),A['13']+6.9,1,.25)
def breath(d,v,f=(500,2600)): t=tt(d); return nz(bp(noise(d),*f)*np.sin(np.pi*t/d)**1.6,v)
def gasp(v): d=.40; t=tt(d); return nz(bp(noise(d),900,5200)*np.sin(np.pi*t/d)**1.5*(.5+t/d),v)
ad(fol,gasp(.22),A['05']+1.50); ad(fol,gasp(.24),A['10']+3.62); ad(fol,gasp(.16),A['11a']+1.0); ad(fol,breath(1.1,.10),A['13']+.2); ad(fol,breath(1.3,.09),A['13']+1.0)
t=A['10']+4.6
while t<A['10']+5.8: ad(fol,breath(.5,.09),t); ad(fol,breath(.6,.06),t+.55); t+=1.2
def fogclose(d,v): t=tt(d); return nz(lp(noise(d),300)*np.sin(np.pi*t/d)**2,v)
ad(fol,fogclose(1.8,.35),A['08']+4.6); ad(fol,nz(np.sin(2*np.pi*np.cumsum(46+60*np.exp(-tt(1.2)*9))/SR)*np.exp(-tt(1.2)*4),.55),A['08']+5.9)
def boom(v): d=2.6; t=tt(d); x=np.sin(2*np.pi*np.cumsum(34+90*np.exp(-t*12))/SR)*np.exp(-t*2.0)+.35*lp(noise(d),500)*np.exp(-t*7); return nz(S.room(x.astype(np.float32),.9,.5).mean(1),v)
for t_,v in((A['02a']+.13,.70),(A['05']+1.40,.55),(A['10']+3.60,.75),(A['11c']+.9,.40),(A['13']+8.45,.45),(A['13']+12.82,.95)): ad(fol,boom(v),t_)
def hb(a,b,v,sp=1.0):   # real heart, faster and faster
    t=a; x0=HB[:int(.62*SR)]
    while t<b: q=(t-a)/(b-a); ad(fol,nz(lp(x0,700).astype(np.float32),v*(.6+.4*q)),t); t+=.95/sp*(1-.35*q)
hb(A['01']+.3,A['01']+6.0,.30); hb(A['06e']+1.0,A['06f'],.22); hb(A['11a']+1.0,A['11c']+3.0,.34); hb(A['12a'],A['12b']+4.9,.48,1.05); hb(A['13']+7.6,A['13']+8.4,.4)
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
dread(0,A['02a']-.3,.15,'A1','Bb1'); clus(1.2,4.6,.05)
sting(A['02a']+.13,.55); dread(A['02a'],A['04'],.11,'A1','E2'); tune(A['02a']+1.0,.075,.70,A['03a']); sm('cellos',A['03b'],'C3',3.6,.10,.1,.9,.9)
clus(A['04']+.8,1.2,.05); sting(A['04']+1.95,.55); dread(A['04']+2.9,A['05']+1.3,.09)
sting(A['05']+1.42,1.0); clus(A['05']+1.5,1.8,.08); dread(A['06a'],A['06e'],.10,'A1','E2'); clus(A['06c']+1.1,2.2,.05,('E5','F5')); dread(A['06e'],A['06e']+5.0,.14,'A1','Bb1'); clus(A['06e']+2.4,2.5,.07); sm('contrabass',A['06e']+6.05,'A1',4.6,.18,0,.6,1.0)
dread(A['07'],A['08'],.15,'A1','Eb2'); clus(A['07']+2.7,3.6,.08,('E5','F5','B5')); tune(A['07']+3.4,.06,.62,A['08']-.2)
dread(A['08'],A['09a'],.13,'A1','E2'); dread(A['09a']+1.5,A['10'],.12,'A1','Bb1'); clus(A['09a']+4.4,2.4,.07); sting(A['09a']+5.4,.25)
dread(A['10'],A['10']+3.4,.12); clus(A['10']+2.7,.9,.10); sting(A['10']+3.60,1.15); clus(A['10']+3.7,.8,.12); sm('contrabass',A['10']+5.0,'A1',4.4,.12,0,1.2,1.0)
dread(A['11a'],A['11c'],.13,'A1','Bb1'); clus(A['11a']+.8,4.8,.06); tune(A['11a']+1.2,.05,.70,A['11b']); sting(A['11c']+.95,.5); clus(A['11c']+1.0,2.0,.10,('A5','Bb5','F6','B6'))
dread(A['12a'],A['12b']+4.4,.15,'A1','Eb2'); clus(A['12a']+1.5,7.6,.07); 
sm('cellos',A['13']+.6,'A2',4.0,.10,-.1,1.0,1.2); sm('cellos',A['13']+.6,'C#3',4.0,.08,.1,1.0,1.2); clus(A['13']+5.3,3.0,.08,('E5','F5')); sm('contrabass',A['13']+5.2,'A1',3.2,.18,0,1.0,.15)
# from the dark on: no music, only the voice at his ear
sting(A['13']+12.82,1.25); tune(FILM+.35,.10,.52,END-.5); dread(FILM+.2,END,.08)
# Jayant's track: a hit of the record lands exactly on each scare; the synthesised score steps aside there
import trk
def lay(near,at,t0,t1,v,fi=.4,fo=.8):   # the hit near `near` falls on `at`; plays from t0 to t1
    global mus
    h=trk.hit(near); a=h-(at-t0); d=t1-t0; assert a>=0,(near,a); x=trk.piece(a,d,SR); x=x/(np.abs(x).max()+1e-9)*v; n=len(x); g=np.ones(n); q=int(fi*SR); g[:q]=np.linspace(0,1,q); q=int(fo*SR); g[-q:]=np.linspace(1,0,q); i0=int(t0*SR); f=int(.25*SR); e=np.ones(N,np.float32); e[i0:i0+n]=.12; e=np.convolve(e,np.ones(f)/f,'same'); mus=mus*e[:,None]; m=min(n,N-i0); mus[i0:i0+m]+=(x*g[:,None])[:m].astype(np.float32)
lay(30.9,A['02a']+.13,.02,A['02b']+1.2,.50,.6,2.2)            # hook -> title card
lay(53.0,A['05']+1.40,A['04']+3.2,A['06a']+1.0,.55,.8,1.2)    # torch at the window
lay(90.0,A['10']+3.60,A['10']+.1,A['10']+7.4,.62,.8,2.6)      # she stands before the car
lay(83.0,A['12b']+4.45,A['12a']+.2,A['12b']+6.3,.42,1.5,1.6)  # the mirror turns
lay(53.0,A['13']+12.82,A['13']+12.80,END-.05,.80,.005,1.6)    # after the voice at his ear
# his second track (tribal, whispery): under the guard and under the forest, quiet, the score steps half aside
def lay2(a,t0,t1,v,fi=.8,fo=1.0):
    global mus
    d=t1-t0; x=trk.piece(a,d,SR,trk.P2); x=np.tanh(x/(rms(x)+1e-9)*v/.35)*.35; n=len(x); g=np.ones(n); q=int(fi*SR); g[:q]=np.linspace(0,1,q); q=int(fo*SR); g[-q:]=np.linspace(1,0,q); i0=int(t0*SR); f=int(.4*SR); e=np.ones(N,np.float32); e[i0:i0+n]=.45; e=np.convolve(e,np.ones(f)/f,'same'); mus=mus*e[:,None]; m=min(n,N-i0); mus[i0:i0+m]+=(x*g[:,None])[:m].astype(np.float32)
lay2(18.0,A['06b'],A['06e']+.6,.045)          # guard: the warning
lay2(150.5,A['08'],A['09a']+.2,.050)          # the car on the forest road, fog closing
lay2(44.0,A['11a']+.3,A['11c']+.7,.040)       # the hand print, up to the sting
# voices
mask=np.zeros(N,np.float32); WET={'n1':.05,'g1':.10,'g2':.10,'g3':.10,'m11':.32,'s14':.02,'cta':.10}
for l in LN:
    i=l['id']; x,sr=sf.read(f'/home/claude/h3d/vo/{i}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),85).astype(np.float32); act=np.abs(x)>.02; x=x/(rms(x[act])+1e-9)*.16; x=np.tanh(x*1.25)/1.25
    if i in('d3','d9'): x=nz(bp(x,420,3000)+.012*noise(len(x)/SR+.01)[:len(x)],.62 if i=='d3' else .80); x=np.tanh(x*2.2)*.34
    g={'s14':1.25,'m11':1.05,'n1':1.1,'d3':.55,'d9':.95,'g3':1.1,'r13':.9}.get(i,1); w=WET.get(i,.04); y=np.concatenate([x,np.zeros(int(1.3*SR),np.float32)]); r=S.room(y,.9 if w>.2 else .35,1.0)[:len(y)]
    if i=='s14': y=(y+.55*lp(y,260)).astype(np.float32); o=np.stack([y*.70,y*1.12],1)   # one ear closer than the other
    else: o=np.stack([y,y],1)*(1-w*.4)+r*w*1.6
    o=(o*g).astype(np.float32); a=int(l['at']*SR); o=o[:N-a]; vo[a:a+len(o)]+=o; mask[a:a+len(x)]=1
def gate(b,a,c,f=.02): i,j,n=int(a*SR),int(c*SR),int(f*SR); e=np.ones(N,np.float32); e[i:j]=0; e[i-n:i]=np.linspace(1,0,n); e[j:j+n]=np.linspace(0,1,n); return b*e[:,None]
S0=A['13']+9.35; S1=A['13']+12.80; mus=gate(mus,S0,A['13']+12.79,.01 if False else .02); amb=gate(amb,A['13']+8.45,FILM); fol=gate(fol,S0+.9,S1,.1); mus=gate(mus,R0,R1-.05,.05); fol=gate(fol,R0,R1-.05,.05)
kk=int(.15*SR); q=np.convolve(mask,np.ones(kk)/kk,'same')[:,None]; mix=mus*.95*(1-.45*q)+amb*.82*(1-.45*q)+fol*.95*(1-.30*q)+vo*1.55; mix=mix[:int(END*SR)]; mix=np.tanh(mix*1.1)/1.1
for n_,b in(('mus',mus),('fol',fol),('amb',amb),('vo',vo*1.55)): print(n_,round(20*np.log10(rms(b)+1e-9),1),'pk',round(float(np.abs(b).max()),2))
sf.write('/home/claude/h3d/out29/mix.wav',mix/np.abs(mix).max()*.9,SR); print('ok',len(mix)/SR)
