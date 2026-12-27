"""Ep 24 score + foley + voices -> out/mix3.wav. Original lullaby in A minor (music box) that keeps coming back wrong."""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/b3d')
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
from edit3 import AT,FILM,END,LN
S.seed(26); N=int((END+1)*SR); rng=np.random.default_rng(26); Z=lambda:np.zeros((N,2),np.float32); mus,fol,amb,vo=Z(),Z(),Z(),Z()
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
sting(.02,.5); dread(0,A['02'],.14); clus(.4,2.2,.06); clus(A['01']+3.9,1.9,.08); sting(A['01']+3.95,.35)
box(A['02']+.2,LUL,.09,.50,-.2,A['03']); dread(A['02'],A['03'],.11); clus(A['02']+2.6,2.5,.04,('E5','F5'))
dread(A['03'],A['04'],.13,'A1','Bb1'); clus(A['03']+.6,1.8,.05); sting(A['03']+2.45,.95); clus(A['03']+2.5,2.4,.10)
dread(A['04'],A['05'],.13); box(A['04']+.4,LUL[:6],.06,.55,.3); sting(A['04']+4.0,.35); clus(A['04']+4.0,1.8,.05,('E5','F5','B5'))
dread(A['05'],A['06'],.14,'A1','Eb2'); sting(A['05']+1.05,.85); clus(A['05']+1.1,1.9,.09)
sm('cellos',A['06']+1.2,'A3',4.2,.16,0,.6,1.2); sm('cellos',A['06']+1.2,'E3',4.2,.12,.1,.6,1.2); sm('violins',A['06']+1.8,'C5',3.6,.09,-.2,1.0,1.2); box(A['06']+2.0,LUL[:9],.10,.46)
dread(A['07'],A['08'],.12); sting(A['07']+2.9,.6); clus(A['07']+2.6,1.6,.07)
dread(A['08'],A['09'],.16,'A1','Bb1'); clus(A['08']+.3,5.0,.06,('A5','Bb5','E6')); box(A['08']+1.8,LUL[:8],.08,.44,.45); sting(A['08']+4.4,.5)
dread(A['09'],A['10'],.13); clus(A['09']+1.2,3.4,.06,('E5','F5')); sting(A['09']+4.7,1.0)
dread(A['10'],A['11'],.12); clus(A['10']+.9,2.2,.07); sting(A['10']+3.75,.55)
box(A['11']+.2,LUL[:9],.10,.44,.2,A['11']+4.0); dread(A['11'],A['12'],.10); sting(A['11']+4.0,.6)
dread(A['12'],FILM,.19,'A1','Bb1'); clus(A['12']+.2,1.2,.05); sting(A['12']+1.15,1.05); clus(A['12']+1.3,4.6,.09); box(A['12']+3.7,LUL[:7],.10,.40,.45,FILM-.3); sting(FILM-.12,1.0); box(FILM+.3,LUL[:9],.10,.5,-.15); dread(FILM+.2,END,.07)
# ambience: night jungle (not in the morning scene)
def cric(d,v,f=4300,r=31,g=2.1): t=tt(d); return nz(lp(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*r*t)>0)*(np.sin(2*np.pi*g*t+rng.uniform(0,6))>.15),8500),v)
def wind(d,v): t=tt(d); return nz(bp(noise(d),130,700)*(.6+.4*np.sin(t*.9)),v)
ad(amb,wind(A['09'],.05),0,1,-.2); ad(amb,wind(A['10']-A['09'],.09),A['09'],1,.2); ad(amb,wind(FILM-A['10'],.05),A['10'],1,-.1); ad(amb,cric(A['01'],.02),0,1,.4)
def owl(v):
    y=np.zeros(int(1.5*SR))
    for t0,d,f in ((0,.22,410),(.38,.7,385)): t=tt(d); x=np.sin(2*np.pi*(f*t-14*t*t))*np.sin(np.pi*t/d)**.7; i=int(t0*SR); y[i:i+len(x)]+=x
    return nz(S.room(y.astype(np.float32),.9,.6).mean(1),v)
def creak(d,v,f0=190):   # rope and bamboo
    t=tt(d); f=f0+f0*.35*np.sin(2*np.pi*.8*t)+25*np.sin(2*np.pi*6*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**.9 for h in(1,2.3,3.7,5.9))*(.25+.75*(np.sin(2*np.pi*11*t+4*np.sin(t*3))>.2)); return nz(lp(x*np.sin(np.pi*t/d)**.7,3200),v)
for t,d,v,f in ((A['01']+1.0,.8,.05,190),(A['02']+1.0,.7,.05,180),(A['02']+2.2,.7,.05,175),(A['04']+.0,1.3,.16,95),(A['04']+1.8,1.3,.08,150),(A['04']+3.6,1.2,.07,160),(A['05']+1.05,.7,.14,140),(A['05']+1.75,.7,.12,150),(A['06']+.2,1.0,.06,150),(A['08']+.2,1.4,.14,120),(A['09']+1.0,1.5,.09,170),(A['09']+2.9,1.4,.08,165),(A['10']+3.75,.7,.12,175),(A['12']+.1,1.0,.13,105)): ad(fol,creak(d,v,f),t,1,rng.uniform(-.4,.4))
def bang(v=.55): 
    d=.5; t=tt(d); return nz(np.sin(2*np.pi*np.cumsum(60+90*np.exp(-t*30))/SR)*np.exp(-t*9),v)
def bangle(t0,v=.05,n=4):
    for j in range(n): d=.4; ad(fol,nz(np.sin(2*np.pi*rng.uniform(3800,6900)*tt(d))*np.exp(-tt(d)*18),v*rng.uniform(.5,1)),t0+j*.035,1,rng.uniform(-.3,.4))
def knock(v): d=.22; t=tt(d); return nz(np.sin(2*np.pi*(150*t+60*np.exp(-t*60)/60))*np.exp(-t*34)+.5*bp(noise(d),500,1800)*np.exp(-t*70),v)
for k,v in ((.02,.5),(.24,.4),(3.95,.62),(4.2,.55),(4.45,.6),(5.45,.45),(5.65,.40)): ad(fol,S.room(knock(v),.5,.35).mean(1)*1.3,A['01']+k,1,.05)
bangle(A['03']+2.5,.04); bangle(A['10']+3.02,.06); bangle(A['10']+3.3,.05); bangle(A['12']+.35,.06); bangle(A['12']+.8,.05)
def latch(v): d=.3; t=tt(d); return nz(bp(noise(d),1800,6500)*(np.exp(-t*60)+.7*np.exp(-np.maximum(0,t-.12)*80)*(t>.12)),v)
ad(fol,latch(.22),A['04']-.25)
def rip(v): d=.7; t=tt(d); return nz(bp(noise(d),900,6500)*(rng.random(int(d*SR))>.5)*np.sin(np.pi*t/d)**.6,v)
ad(fol,rip(.20),A['06']-.55)
for k,v in ((1.05,.34),(1.75,.28),(2.5,.22)): ad(fol,nz(lp(noise(.3),380)*np.exp(-tt(.3)*20),v),A['05']+k)
def paper(v): d=.7; t=tt(d); return nz(bp(noise(d),1800,7000)*(rng.random(int(d*SR))>.6)*np.sin(np.pi*t/d),v)
def skit(n,v,t0):   # many quick light legs on bamboo
    for k in range(n): d=.05; ad(fol,nz(bp(noise(d),1200,5200)*np.exp(-tt(d)*95),v*rng.uniform(.5,1)),t0+k*.055+rng.uniform(0,.02),1,-.6+1.2*k/n)
skit(16,.14,A['08']+.1); skit(14,.12,A['09']+4.75); skit(12,.10,A['11']+4.0); skit(14,.10,A['12']+4.2)
for a,b,p,v in ((A['03']+.2,A['03']+2.3,.72,.26),(A['03']+2.5,A['04']-.2,.50,.38),(A['04']+.8,A['05']+1.0,.80,.24),(A['05']+1.1,A['06']+.6,.52,.32),(A['10']+3.0,A['11']+.2,.50,.34),(A['12']+1.2,FILM-.2,.48,.40)):
    t=a
    while t<b: ad(fol,nz(heartbeat(1),v),t); t+=p
def birds(d,v):
    x=np.zeros(int(d*SR))
    for a in np.arange(.2,d-.5,.7):
        for j in range(rng.integers(2,5)): L=.07; f=rng.uniform(3000,4500); i=int((a+j*.1)*SR); y=np.sin(2*np.pi*(f*tt(L)+3500*tt(L)**2))*np.sin(np.pi*tt(L)/L); x[i:i+len(y)]+=y
    return nz(x,v)
ad(amb,birds(3.0,.03),A['02'],1,-.3)   # the birds stop when his mother turns round
def gasp(v): d=.38; t=tt(d); return nz(bp(noise(d),900,5200)*np.sin(np.pi*t/d)**1.5*(.5+t/d),v)
ad(fol,gasp(.15),A['01']+4.05); ad(fol,gasp(.18),A['03']+2.6); ad(fol,gasp(.16),A['05']+1.15)
ad(fol,bang(.3),A['01']); ad(fol,bang(),A['03']+2.45); ad(fol,bang(.45),A['05']+1.05); ad(fol,bang(.6),A['09']+4.7); ad(fol,bang(.65),A['12']+1.15); ad(fol,bang(),FILM-.1)
# voices
mask=np.zeros(N,np.float32); WET={'a8':.16,'a9':.16,'a6':.08,'a7':.08,'a10':.08,'m12':.20,'u11':.10,'n4':.10,'cta':.10}
for l in LN:
    i=l['id']; x,sr=sf.read(f'/home/claude/b3d/v3/{i}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),90).astype(np.float32); act=np.abs(x)>.02; x=x/(np.sqrt((x[act]**2).mean())+1e-9)*.16; x=np.tanh(x*1.25)/1.25
    g={'n4':1.1,'n5b':1.1,'n2':1.1,'a9':1.15,'a8':1.1,'m12':1.15,'n0':1.1}.get(i,1); w=WET.get(i,.05); y=np.concatenate([x,np.zeros(int(1.3*SR),np.float32)]); r=S.room(y,.85 if w>.2 else .35,1.0)[:len(y)]; 
    if i=='m12': y=(y+.45*np.concatenate([np.zeros(int(.018*SR)),lp(y,1100)])[:len(y)]).astype(np.float32)
    o=((np.stack([y,y],1)*(1-w*.4)+r*w*1.6)*g).astype(np.float32); a=int(l['at']*SR); o=o[:N-a]; vo[a:a+len(o)]+=o; mask[a:a+len(x)]=1
k=int(.15*SR); q=np.convolve(mask,np.ones(k)/k,'same')[:,None]; mix=mus*.95*(1-.42*q)+amb*(1-.3*q)+fol*.95*(1-.25*q)+vo*1.55
c=int((FILM-.02)*SR); mix=mix[:int(END*SR)]; mix=np.tanh(mix*1.1)/1.1
for n_,b in(('mus',mus),('fol',fol),('amb',amb),('vo',vo*1.55)): print(n_,round(20*np.log10(np.sqrt((b**2).mean())+1e-9),1),'pk',round(float(np.abs(b).max()),2))
sf.write('/home/claude/b3d/out/mix3.wav',mix/np.abs(mix).max()*.9,SR); print('ok',len(mix)/SR)
