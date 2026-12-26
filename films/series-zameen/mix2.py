"""Ep 24 score + foley + voices -> out/mix2.wav. Original lullaby in A minor (music box) that keeps coming back wrong."""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/b3d')
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
from edit2 import AT,FILM,END,LN
S.seed(25); N=int((END+1)*SR); rng=np.random.default_rng(25); Z=lambda:np.zeros((N,2),np.float32); mus,fol,amb,vo=Z(),Z(),Z(),Z()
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
sting(.02,.55); dread(0,A['02'],.15); clus(.6,5.6,.05); sting(A['01']+.02,.26); box(A['01']+2.6,LUL[:4],.07,.5,.3)
dread(A['02'],A['03'],.12); box(A['02']+2.8,LUL[:6],.08,.50,-.25); clus(A['02']+4.2,2.8,.06,('E5','F5','B5'))
dread(A['03'],A['04'],.09); box(A['03']+.3,LUL[:7],.08,.48); sting(A['03']+4.0,.55); clus(A['03']+4.1,2.4,.05)
box(A['04']+.1,LUL,.09,.44,0,A['04']+2.8); dread(A['04']+2.9,A['05'],.13,'A1','Bb1'); clus(A['04']+3.0,3.2,.04,('E5','F5'))
dread(A['05'],A['06'],.10); sting(A['05']+3.7,.45)
dread(A['06'],A['08'],.10); clus(A['06']+1.6,2.0,.04); clus(A['07']+.2,3.6,.05,('A5','Bb5','E6')); sm('contrabass',A['07']+.2,'Bb1',3.6,.12,0,.6,.8)
dread(A['08'],A['10'],.14,'A1','Bb1'); clus(A['08']+1.45,1.5,.09); clus(A['09']+.9,4.6,.07,('E5','F5','A5','Bb5'))
sting(A['10'],1.15); clus(A['10'],3.1,.13,('A5','Bb5','E6','F6','B6')); dread(A['10'],A['12'],.19,'A1','Bb1'); clus(A['11']+.2,3.8,.08); box(A['11']+1.0,LUL[:7],.10,.42,.45,A['12']-.2)
box(A['12']+.1,LUL,.11,.46,0,A['12']+5.0); sting(A['12']+5.3,.85); dread(A['12']+5.2,FILM,.18,'A1','Bb1'); clus(A['12']+5.5,3.0,.10); sting(FILM-.12,1.0); box(FILM+.3,LUL[:9],.10,.5,-.15); dread(FILM+.2,END,.07)
# ambience: night jungle (not in the morning scene)
def cric(d,v,f=4300,r=31,g=2.1): t=tt(d); return nz(lp(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*r*t)>0)*(np.sin(2*np.pi*g*t+rng.uniform(0,6))>.15),8500),v)
def wind(d,v): t=tt(d); return nz(bp(noise(d),130,700)*(.6+.4*np.sin(t*.9)),v)
for a,b in ((0,A['04']),(A['06'],A['10'])): ad(amb,cric(b-a,.020),a,1,.45); ad(amb,cric(b-a,.012,3650,24,1.4),a,1,-.5)
ad(amb,cric(A['06']-A['04'],.012),A['04'],1,.3); ad(amb,wind(A['12'],.05),0,1,-.2)
def owl(v):
    y=np.zeros(int(1.5*SR))
    for t0,d,f in ((0,.22,410),(.38,.7,385)): t=tt(d); x=np.sin(2*np.pi*(f*t-14*t*t))*np.sin(np.pi*t/d)**.7; i=int(t0*SR); y[i:i+len(x)]+=x
    return nz(S.room(y.astype(np.float32),.9,.6).mean(1),v)
ad(fol,owl(.08),A['06']+.4,1,.5)
def creak(d,v,f0=190):   # rope and bamboo
    t=tt(d); f=f0+f0*.35*np.sin(2*np.pi*.8*t)+25*np.sin(2*np.pi*6*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**.9 for h in(1,2.3,3.7,5.9))*(.25+.75*(np.sin(2*np.pi*11*t+4*np.sin(t*3))>.2)); return nz(lp(x*np.sin(np.pi*t/d)**.7,3200),v)
for t,d,v,f in ((A['01']+.2,1.0,.08,150),(A['02']+2.2,.9,.05,180),(A['06']+1.5,1.0,.11,140),(A['07']+.0,1.1,.12,170),(A['07']+1.2,1.1,.10,165),(A['07']+2.4,1.1,.08,160),(A['07']+3.4,.8,.06,155),(A['09']+4.2,1.3,.14,110),(A['10']+1.2,1.2,.12,120),(A['11']+.1,1.0,.10,130)): ad(fol,creak(d,v,f),t,1,rng.uniform(-.4,.4))
def bang(v=.55): 
    d=.5; t=tt(d); return nz(np.sin(2*np.pi*np.cumsum(60+90*np.exp(-t*30))/SR)*np.exp(-t*9),v)
def bangle(t0,v=.05,n=4):
    for j in range(n): d=.4; ad(fol,nz(np.sin(2*np.pi*rng.uniform(3800,6900)*tt(d))*np.exp(-tt(d)*18),v*rng.uniform(.5,1)),t0+j*.035,1,rng.uniform(-.3,.4))
bangle(A['02']+2.3); bangle(A['02']+3.0,.03); bangle(A['04']+5.0,.03)
for q in range(9): bangle(A['07']+.05+.19*q*(1-.03*q),.05*(1-q/11),2)     # one bangle still spinning
def paper(v): d=.7; t=tt(d); return nz(bp(noise(d),1800,7000)*(rng.random(int(d*SR))>.6)*np.sin(np.pi*t/d),v)
ad(fol,nz(lp(noise(.25),700)*np.exp(-tt(.25)*26),.30),A['03']+.02); ad(fol,paper(.09),A['03']+2.35)
def plip(v): d=.16; t=tt(d); return nz(np.sin(2*np.pi*(700*t+2600*t*t))*np.exp(-t*30),v)
ad(fol,plip(.30),A['08']+1.45); ad(fol,plip(.12),A['08']+1.62)
def sticky(v): d=.8; t=tt(d); return nz(bp(noise(d),500,2600)*(np.sin(2*np.pi*23*t+5*np.sin(7*t))>.55)*np.sin(np.pi*t/d),v)
ad(fol,sticky(.14),A['09']+1.0); ad(fol,sticky(.10),A['09']+1.9)
def skit(n,v,t0):   # many quick light legs on bamboo
    for k in range(n): d=.05; ad(fol,nz(bp(noise(d),1200,5200)*np.exp(-tt(d)*95),v*rng.uniform(.5,1)),t0+k*.055+rng.uniform(0,.02),1,-.6+1.2*k/n)
skit(12,.12,A['06']+2.6); skit(16,.13,A['09']+3.4); skit(14,.16,A['10']+1.3); skit(20,.12,A['12']+5.4)
for a,b,p,v in ((A['06']+1.5,A['08']+1.3,.85,.26),(A['08']+1.6,A['09']+5.7,.60,.34),(A['10']+.2,A['12']-.2,.46,.42),(A['12']+5.5,FILM-.2,.55,.36)):
    t=a
    while t<b: ad(fol,nz(heartbeat(1),v),t); t+=p
def birds(d,v):
    x=np.zeros(int(d*SR))
    for a in np.arange(.2,d-.5,.7):
        for j in range(rng.integers(2,5)): L=.07; f=rng.uniform(3000,4500); i=int((a+j*.1)*SR); y=np.sin(2*np.pi*(f*tt(L)+3500*tt(L)**2))*np.sin(np.pi*tt(L)/L); x[i:i+len(y)]+=y
    return nz(x,v)
ad(amb,birds(5.2,.035),A['12'],1,-.3)   # the birds stop when his mother turns round
def gasp(v): d=.38; t=tt(d); return nz(bp(noise(d),900,5200)*np.sin(np.pi*t/d)**1.5*(.5+t/d),v)
ad(fol,gasp(.15),A['08']+1.55); ad(fol,gasp(.20),A['10']+.15)
def hiss(d,v): t=tt(d); return nz(bp(noise(d),2500,9000)*np.sin(np.pi*t/d)**.8*(.6+.4*np.sin(2*np.pi*14*t)),v)
ad(fol,hiss(1.3,.12),A['11']+3.0); ad(fol,bang(.28),A['01']); ad(fol,bang(.75),A['10']); ad(fol,bang(),A['12']+5.3); ad(fol,bang(),FILM-.1)
# voices
mask=np.zeros(N,np.float32); WET={'m11':.40,'m1':.06,'u5':.06,'n3b':.14,'cta':.10,'n10a':.10}
for l in LN:
    i=l['id']; x,sr=sf.read(f'/home/claude/b3d/v2/{i}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),90).astype(np.float32); act=np.abs(x)>.02; x=x/(np.sqrt((x[act]**2).mean())+1e-9)*.16; x=np.tanh(x*1.25)/1.25
    g={'m1':1.2,'n10a':1.1,'n10b':1.15,'n8b':1.1,'n2':1.1,'m11':1.25,'cta':1.05,'u5':1.05}.get(i,1); w=WET.get(i,.05); y=np.concatenate([x,np.zeros(int(1.3*SR),np.float32)]); r=S.room(y,.85 if w>.2 else .35,1.0)[:len(y)]; 
    if i=='m11': y=(y+.45*np.concatenate([np.zeros(int(.018*SR)),lp(y,1100)])[:len(y)]).astype(np.float32)
    o=((np.stack([y,y],1)*(1-w*.4)+r*w*1.6)*g).astype(np.float32); a=int(l['at']*SR); o=o[:N-a]; vo[a:a+len(o)]+=o; mask[a:a+len(x)]=1
k=int(.15*SR); q=np.convolve(mask,np.ones(k)/k,'same')[:,None]; mix=mus*.95*(1-.42*q)+amb*(1-.3*q)+fol*.95*(1-.25*q)+vo*1.55
c=int((FILM-.02)*SR); mix=mix[:int(END*SR)]; mix=np.tanh(mix*1.1)/1.1
for n_,b in(('mus',mus),('fol',fol),('amb',amb),('vo',vo*1.55)): print(n_,round(20*np.log10(np.sqrt((b**2).mean())+1e-9),1),'pk',round(float(np.abs(b).max()),2))
sf.write('/home/claude/b3d/out/mix2.wav',mix/np.abs(mix).max()*.9,SR); print('ok',len(mix)/SR)
