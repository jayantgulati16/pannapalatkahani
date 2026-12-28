"""Ep 24 score + foley + voices -> out/mix4.wav. Original lullaby in A minor (music box) that keeps coming back wrong."""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/b3d')
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
from edit4 import AT,FILM,END,LN
S.seed(27); N=int((END+1)*SR); rng=np.random.default_rng(27); Z=lambda:np.zeros((N,2),np.float32); mus,fol,amb,vo=Z(),Z(),Z(),Z()
tt=lambda d:np.arange(int(d*SR))/SR
def noise(d): return np.concatenate([_nz(d),np.zeros(8)])[:int(d*SR)]
def nz(x,v): return (x/(np.abs(x).max()+1e-9)*v).astype(np.float32)
def ad(b,x,t,g=1,pan=0):
    if 0<=t<END: add(b,x,t,g,pan)
def sm(i,t,p,d,v=.5,pan=0,a=0,r=None):
    if t<END: add(mus,S.note(i,p,d,v,attack=a,release=r),t,1,pan)
def ht(i,k,t,v): 
    if t<END: add(mus,S.hit(i,k,v),t,1,0)
def dread(a,b,v=.12,lo='A1',hi='E2'):
    t=a
    while t<b-.3: d=min(4.6,b-t+.6); sm('contrabass',t,lo,d,v,-.15,.8,1.2); sm('cellos',t+.1,hi,d,v*.8,.15,.9,1.2); t+=4.2
def clus(t,d,v=.07,n=('A5','Bb5','E6','F6')): [sm('violins_trem',t+i*.05,p,d,v,(-.35,.35)[i%2],min(1.5,d*.5),.5) for i,p in enumerate(n)]
def sting(t,v=1):
    ht('gran_cassa',None,t,.9*v); ht('gong',None,t,.40*v); [sm('violins',t+i*.01,p,1.7,.34*v,(-.3,.3)[i%2],.01) for i,p in enumerate(('A5','Bb5','E6','F6','G#6'))]; [sm(m,t,p,1.9,.46*v,0,.02) for m,p in (('trombone','A1'),('tuba','Bb1'),('horn','E2'))]
LUL=[('A4',1),('C5',.5),('B4',.5),('A4',1),('E4',1),('F4',1),('A4',.5),('G4',.5),('E4',2),('A4',1),('C5',.5),('D5',.5),('E5',1),('C5',1),('B4',1),('G#4',1),('A4',2)]
def box(t,notes,v=.13,beat=.45,det=0,end=1e9):
    for p,l in notes:
        if t>end: break
        m=S.midi(p)+12; sm('glockenspiel',t,m+det,1.6,v,.25); sm('kalimba',t+.012,m-12+det*2,1.2,v*.6,-.25); t+=l*beat
A=AT
# recap + hook
sting(.02,.5); dread(0,A['01'],.14); clus(.3,2.4,.06)
dread(A['01'],A['02'],.19,'A1','Bb1'); clus(A['01']+.3,4.5,.05,('A5','Bb5')); box(A['01']+.6,LUL[:9],.08,.5,.4,A['02']); sting(A['02']-.35,.5)
sting(A['02']+.42,1.05); clus(A['02']+.5,3.6,.09); dread(A['02']+.4,A['03'],.16,'A1','Eb2')
def chase(a,b,v=.20):   # running pulse: low strings and frame drum
    t=a; k=0
    while t<b-.1: sm('cellos',t,('A2','A2','C3','A2','A2','Eb3','D3','A2')[k%8],.17,v,(-.2,.2)[k%2],.005,.08); sm('contrabass',t,('A1','A1','A1','Bb1')[k//2%4],.17,v*.9,0,.005,.08); (k%4==0) and ht('gran_cassa',None,t,v*1.5); t+=.19; k+=1
chase(A['03'],A['04']+1.1); clus(A['03']+1.2,2.6,.06,('E6','F6'))
sting(A['04']+1.5,1.0); clus(A['04']+1.6,2.4,.06); sm('contrabass',A['04']+1.6,'A1',3.4,.2,0,.05,1.2)
dread(A['05'],A['06'],.17,'A1','Bb1'); sting(A['05']+1.40,.95); clus(A['05']+1.6,4.0,.10); box(A['05']+3.0,LUL[:7],.07,.48,.45,A['06'])
dread(A['06'],A['07'],.17,'A1','Eb2'); box(A['06']+.3,LUL,.10,.46,-.2,A['06']+4.8); clus(A['06']+3.6,2.0,.07,('E5','F5','B5'))
chase(A['07'],A['07']+1.2); sting(A['07']+1.45,1.05); clus(A['07']+1.5,3.0,.10); chase(A['07']+2.1,A['08'],.16)
sm('contrabass',A['08'],'A1',2.4,.16,0,.5,1.0); box(A['08']+2.2,LUL[:8],.12,.36,.3); dread(A['08']+2.4,A['09'],.15,'A1','Bb1'); sting(A['08']+2.0,.4); clus(A['08']+3.6,2.2,.08)
clus(A['09']+.2,1.6,.05,('E5','F5')); sting(A['09']+1.5,.35); [sm(m,A['09']+1.9,p,4.6,v,0,.7,1.2) for m,p,v in(('cellos','A3',.16),('cellos','E3',.12),('violins','C5',.10),('violins','E5',.07))]
box(A['10']+.1,LUL,.11,.48,-.1,A['11']); dread(A['10'],A['11'],.14); clus(A['10']+3.4,1.8,.09)
dread(A['11'],A['12'],.13); box(A['11']+.3,LUL[:9],.08,.55,.25,A['12']-.4); clus(A['11']+4.2,2.6,.08); sting(A['11']+min(5.2,A['12']-A['11']-1.2),.45)
dread(A['12'],FILM,.18,'A1','Bb1'); clus(A['12']+1.0,FILM-A['12']-1.2,.06); box(A['12']+3.6,LUL[:7],.09,.42,.45,FILM-.3); sting(FILM-.12,1.05); box(FILM+.3,LUL[:9],.10,.5,-.15); dread(FILM+.2,END,.07)
# ambience: night jungle (not in the morning scene)
def cric(d,v,f=4300,r=31,g=2.1): t=tt(d); return nz(lp(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*r*t)>0)*(np.sin(2*np.pi*g*t+rng.uniform(0,6))>.15),8500),v)
def wind(d,v): t=tt(d); return nz(bp(noise(d),130,700)*(.6+.4*np.sin(t*.9)),v)
ad(amb,wind(A['03'],.04),0,1,-.2); ad(amb,wind(FILM-A['03'],.08),A['03'],1,.2)
for a_,b_ in((A['03'],A['05']+1.3),(A['09']+1.6,A['10'])): ad(amb,cric(b_-a_,.028),a_,1,.4)   # the crickets stop when the village looks
def owl(v):
    y=np.zeros(int(1.5*SR))
    for t0,d,f in ((0,.22,410),(.38,.7,385)): t=tt(d); x=np.sin(2*np.pi*(f*t-14*t*t))*np.sin(np.pi*t/d)**.7; i=int(t0*SR); y[i:i+len(x)]+=x
    return nz(S.room(y.astype(np.float32),.9,.6).mean(1),v)
def creak(d,v,f0=190):   # rope and bamboo
    t=tt(d); f=f0+f0*.35*np.sin(2*np.pi*.8*t)+25*np.sin(2*np.pi*6*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**.9 for h in(1,2.3,3.7,5.9))*(.25+.75*(np.sin(2*np.pi*11*t+4*np.sin(t*3))>.2)); return nz(lp(x*np.sin(np.pi*t/d)**.7,3200),v)
for t,d,v,f in ((A['01']+.4,1.2,.08,110),(A['01']+2.8,1.0,.06,130),(A['02']+.0,.6,.16,95),(A['02']+.9,1.1,.13,105),(A['02']+2.4,1.1,.10,110),(A['04']+1.3,.7,.15,140),(A['04']+2.6,1.0,.08,170),(A['05']+.2,1.2,.12,150),(A['05']+2.4,1.2,.06,160),(A['06']+.1,1.2,.12,140),(A['06']+4.4,.7,.13,125),(A['07']+1.6,1.0,.10,120),(A['08']+.5,1.0,.06,170),(A['09']+.3,.9,.08,150),(A['10']+.5,.5,.10,130),(A['10']+1.6,.5,.10,135),(A['10']+2.7,.5,.10,128),(A['12']+.6,1.1,.08,150),(A['12']+4.8,.9,.12,120)): ad(fol,creak(d,v,f),t,1,rng.uniform(-.4,.4))
def bang(v=.55): 
    d=.5; t=tt(d); return nz(np.sin(2*np.pi*np.cumsum(60+90*np.exp(-t*30))/SR)*np.exp(-t*9),v)
def bangle(t0,v=.05,n=4):
    for j in range(n): d=.4; ad(fol,nz(np.sin(2*np.pi*rng.uniform(3800,6900)*tt(d))*np.exp(-tt(d)*18),v*rng.uniform(.5,1)),t0+j*.035,1,rng.uniform(-.3,.4))
def knock(v): d=.22; t=tt(d); return nz(np.sin(2*np.pi*(150*t+60*np.exp(-t*60)/60))*np.exp(-t*34)+.5*bp(noise(d),500,1800)*np.exp(-t*70),v)
def skit(n,v,t0):   # many quick light legs on bamboo
    for k in range(n): d=.05; ad(fol,nz(bp(noise(d),1200,5200)*np.exp(-tt(d)*95),v*rng.uniform(.5,1)),t0+k*.055+rng.uniform(0,.02),1,-.6+1.2*k/n)
def gasp(v): d=.38; t=tt(d); return nz(bp(noise(d),900,5200)*np.sin(np.pi*t/d)**1.5*(.5+t/d),v)
def step(v): d=.16; t=tt(d); return nz(np.sin(2*np.pi*(120*t+30*np.exp(-t*50)/50))*np.exp(-t*30)+.55*bp(noise(d),500,2600)*np.exp(-t*60),v)
def thud(v): d=.6; t=tt(d); return nz(np.sin(2*np.pi*np.cumsum(55+110*np.exp(-t*22))/SR)*np.exp(-t*7)+.35*bp(noise(d),200,1400)*np.exp(-t*24),v)
def twang(d,v,f=78): t=tt(d); return nz(sum(np.sin(2*np.pi*f*h*t*(1+.002*np.sin(9*t)))/h for h in range(1,7))*np.exp(-t*1.4)*(1+.4*np.sin(2*np.pi*10*t)),v)
def steps(a,b,v=.12,p=.299):
    t=a
    while t<b: ad(fol,step(v*rng.uniform(.7,1)),t,1,-.15); ad(fol,step(v*.6),t+.13,1,.2); t+=p
steps(A['03'],A['04']+1.05); steps(A['07'],A['08']-.1,.08)
bangle(A['01']+2.8,.05); bangle(A['01']+4.2,.05); bangle(A['10']+.4,.06); bangle(A['10']+1.7,.05); bangle(A['12']+3.8,.05)
ad(fol,thud(.6),A['02']+.42); bangle(A['02']+.45,.09,7)
ad(fol,twang(3.0,.34),A['04']+1.5,1,-.3); ad(fol,twang(3.4,.26,66),A['05']+.15); ad(fol,twang(2.6,.24,58),A['06']+.05); ad(fol,twang(1.0,.14,92),A['06']+4.6)
skit(16,.10,A['03']+.6); skit(16,.12,A['03']+2.2); skit(18,.16,A['07']+1.3); skit(18,.13,A['07']+2.6); skit(12,.10,A['10']+3.6); skit(10,.09,A['12']+2.4)
for t0,v in ((A['05']+4.4,.35),(A['10']+.5,.22),(A['10']+1.6,.24),(A['10']+2.7,.26),(A['10']+3.8,.28)): ad(fol,nz(lp(noise(.35),420)*np.exp(-tt(.35)*16),v),t0)
for a,b,p,v in ((A['01']+.5,A['01']+4.8,.72,.24),(A['04']+1.7,A['05']+1.2,.46,.38),(A['05']+1.6,A['06']-.2,.62,.36),(A['08']+.3,A['08']+2.3,.60,.28),(A['11']+3.0,A['12'],.62,.26),(A['12']+.2,FILM-.2,.52,.38)):
    t=a
    while t<b: ad(fol,nz(heartbeat(1),v),t); t+=p
ad(amb,owl(.05),A['09']+2.2,1,.5)
ad(fol,gasp(.16),A['04']+1.2); ad(fol,gasp(.18),A['05']+1.55); ad(fol,gasp(.15),A['08']+1.1); ad(fol,gasp(.16),A['11']+3.05); ad(fol,gasp(.13),A['12']+4.7)
ad(fol,bang(.6),A['02']+.42); ad(fol,bang(.5),A['04']+1.5); ad(fol,bang(.65),A['05']+1.40); ad(fol,bang(.6),A['07']+1.45); ad(fol,bang(.6),FILM-.1)
# voices
mask=np.zeros(N,np.float32); WET={'m1':.18,'a2':.12,'k6':.16,'g8':.16,'p9':.24,'m10':.16,'u11':.08,'n5':.08,'cta':.10}
for l in LN:
    i=l['id']; x,sr=sf.read(f'/home/claude/b3d/v4/{i}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),90).astype(np.float32); act=np.abs(x)>.02; x=x/(np.sqrt((x[act]**2).mean())+1e-9)*.16; x=np.tanh(x*1.25)/1.25
    g={'p9':1.1,'k6':1.1,'u11':1.1,'n12':1.12,'m1':1.1,'n0':1.1}.get(i,1); w=WET.get(i,.05); y=np.concatenate([x,np.zeros(int(1.3*SR),np.float32)]); r=S.room(y,.85 if w>.2 else .35,1.0)[:len(y)]; 
    if i in('m1','m10'): y=(y+.45*np.concatenate([np.zeros(int(.018*SR)),lp(y,1100)])[:len(y)]).astype(np.float32)
    o=((np.stack([y,y],1)*(1-w*.4)+r*w*1.6)*g).astype(np.float32); a=int(l['at']*SR); o=o[:N-a]; vo[a:a+len(o)]+=o; mask[a:a+len(x)]=1
k=int(.15*SR); q=np.convolve(mask,np.ones(k)/k,'same')[:,None]; mix=mus*.95*(1-.42*q)+amb*(1-.3*q)+fol*.95*(1-.25*q)+vo*1.55
c=int((FILM-.02)*SR); mix=mix[:int(END*SR)]; mix=np.tanh(mix*1.1)/1.1
for n_,b in(('mus',mus),('fol',fol),('amb',amb),('vo',vo*1.55)): print(n_,round(20*np.log10(np.sqrt((b**2).mean())+1e-9),1),'pk',round(float(np.abs(b).max()),2))
sf.write('/home/claude/b3d/out/mix4.wav',mix/np.abs(mix).max()*.9,SR); print('ok',len(mix)/SR)
