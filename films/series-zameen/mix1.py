"""Ep 24 score + foley + voices -> out/mix1.wav. Original lullaby in A minor (music box) that keeps coming back wrong."""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/b3d')
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
from edit1 import AT,FILM,END,LN
S.seed(24); N=int((END+1)*SR); rng=np.random.default_rng(24); Z=lambda:np.zeros((N,2),np.float32); mus,fol,amb,vo=Z(),Z(),Z(),Z()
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
# hook: tension from frame 1
dread(0,A['02'],.15); clus(1.0,4.0,.05); sting(A['01']+3.75,.45)
box(A['02']+.1,LUL,.12,.46); dread(A['02'],A['04'],.08); sm('violas' if hasattr(S,'_x') else 'cellos',A['03'],'A3',2.9,.12,0,.6,.8); sm('cellos',A['03b'],'F3',2.6,.13,0,.4,1.0); sm('cellos',A['03b'],'C3',2.6,.10,.1,.4,1.0)
dread(A['04'],A['05'],.11,'A1','Bb1'); clus(A['04']+3.2,3.0,.045,('E5','F5','A5'))
box(A['05'],LUL[:7],.08,.36,end=A['05']+2); clus(A['05']+2.05,1.6,.06); dread(A['05']+2.2,A['06'],.07)
box(A['06'],[('A4',.5),('C5',.5),('E5',.5),('A5',.5),('E5',.5),('C5',.5),('A4',1)],.10,.32); 
dread(A['07'],A['08'],.17,'A1','Bb1'); clus(A['07']+.4,6.4,.055,('E5','F5')); clus(A['07']+3.4,3.4,.08); box(A['07']+3.2,LUL[:9],.07,.52,.35); sting(A['07']+6.0,.85)
box(A['08']+.2,LUL[:9],.09,.50,-.2); sm('contrabass',A['08']+3.4,'A1',3.3,.16,0,.3,.6); sm('contrabass',A['08']+3.4,'Bb1',3.3,.12,0,.3,.6); clus(A['08']+3.5,3.0,.05,('E5','F5','B5'))
dread(A['09'],A['10'],.12); sting(A['09']+4.4,.28); clus(A['09']+4.4,1.4,.06)
dread(A['10'],A['11'],.15,'A1','Eb2'); clus(A['10']+.6,2.2,.07,('E5','F5','A5','Bb5')); sting(A['10']+2.72,.9)
sm('cellos',A['11']+.1,'A3',2.4,.15,0,.3,1.0); sm('cellos',A['11']+.1,'E3',2.4,.12,.1,.3,1.0); box(A['11']+2.6,LUL[:5],.06,.55); dread(A['11'],A['12'],.09)
sting(A['12']+1.33,1.05); clus(A['12']+1.4,4.3,.085); dread(A['12']+1.4,FILM,.18,'A1','Bb1'); box(A['12']+3.6,LUL[:6],.10,.42,.4,FILM-.3)
sting(FILM-.12,1.0); box(FILM+.3,LUL[:9],.10,.5,-.15); dread(FILM+.2,END,.07)
# ambience: night jungle (not in the morning scene)
def cric(d,v,f=4300,r=31,g=2.1): t=tt(d); return nz(lp(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*r*t)>0)*(np.sin(2*np.pi*g*t+rng.uniform(0,6))>.15),8500),v)
def wind(d,v): t=tt(d); return nz(bp(noise(d),130,700)*(.6+.4*np.sin(t*.9)),v)
for a,b in ((0,A['07']),(A['09'],A['12']+1.2)): ad(amb,cric(b-a,.020),a,1,.45); ad(amb,cric(b-a,.012,3650,24,1.4),a,1,-.5)
ad(amb,wind(A['08'],.05),0,1,-.2); ad(amb,wind(END-A['09'],.05),A['09'],1,.2)
def owl(v):
    y=np.zeros(int(1.5*SR))
    for t0,d,f in ((0,.22,410),(.38,.7,385)): t=tt(d); x=np.sin(2*np.pi*(f*t-14*t*t))*np.sin(np.pi*t/d)**.7; i=int(t0*SR); y[i:i+len(x)]+=x
    return nz(S.room(y.astype(np.float32),.9,.6).mean(1),v)
ad(fol,owl(.09),A['02']+.7,1,.5); ad(fol,owl(.06),A['09']+1.2,1,-.5)
def creak(d,v,f0=190):   # rope and bamboo
    t=tt(d); f=f0+f0*.35*np.sin(2*np.pi*.8*t)+25*np.sin(2*np.pi*6*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**.9 for h in(1,2.3,3.7,5.9))*(.25+.75*(np.sin(2*np.pi*11*t+4*np.sin(t*3))>.2)); return nz(lp(x*np.sin(np.pi*t/d)**.7,3200),v)
for t,d,v,f in ((.5,.9,.05,210),(2.4,.8,.04,180),(A['01']+3.7,.5,.09,260),(A['02']+2.6,1.4,.05,150),(A['04']+.3,1.0,.07,170),(A['04']+1.9,1.0,.06,185),(A['04']+3.6,1.0,.06,165),(A['04']+5.2,.9,.08,150),(A['07']+6.0,.7,.13,120),(A['08']+.3,1.3,.08,200),(A['08']+2.0,1.2,.06,190),(A['09']+.5,1.2,.05,175),(A['12']+.5,1.1,.12,140)): ad(fol,creak(d,v,f),t,1,rng.uniform(-.4,.4))
ad(fol,nz(whoosh(.7,1),.13),A['05']+2.1); ad(fol,nz(lp(noise(.3),500)*np.exp(-tt(.3)*22),.30),A['05']+3.75)   # doll lands
def leaf(v): d=.18; return nz(bp(noise(d),1500,6500)*np.exp(-tt(d)*22)*(rng.random(int(d*SR))>.35),v)
for k in range(6): ad(fol,leaf(.10),A['06']+.35+k*.42,1,(-.2,.2)[k%2])
for k in range(5): ad(fol,leaf(.07),A['10']+.5+k*.40,1,-.4+.15*k)
for a,b,p,v in ((A['07']+1,A['07']+6,.85,.28),(A['09']+4.4,A['10']+2.6,.62,.32),(A['11']+4.4,A['12']+1.2,.55,.30),(A['12']+1.5,FILM-.2,.48,.42)):
    t=a
    while t<b: ad(fol,nz(heartbeat(1),v),t); t+=p
def birds(d,v):
    x=np.zeros(int(d*SR))
    for a in np.arange(.2,d-.5,.7):
        for j in range(rng.integers(2,5)): L=.07; f=rng.uniform(3000,4500); i=int((a+j*.1)*SR); y=np.sin(2*np.pi*(f*tt(L)+3500*tt(L)**2))*np.sin(np.pi*tt(L)/L); x[i:i+len(y)]+=y
    return nz(x,v)
ad(amb,birds(3.3,.035),A['08'],1,-.3)   # the birds stop when his mother turns round
def gasp(v): d=.38; t=tt(d); return nz(bp(noise(d),900,5200)*np.sin(np.pi*t/d)**1.5*(.5+t/d),v)
ad(fol,gasp(.13),A['09']+4.55); ad(fol,gasp(.16),A['12']+1.5)
def bang(): 
    d=.5; t=tt(d); return nz(np.sin(2*np.pi*np.cumsum(60+90*np.exp(-t*30))/SR)*np.exp(-t*9),.55)
ad(fol,bang(),A['07']+6.0); ad(fol,bang(),A['10']+2.72); ad(fol,bang(),FILM-.1)
# bangles: Maa is behind him before she speaks
for t in (A['12']+.75,A['12']+.98): 
    for j in range(4): d=.4; ad(fol,nz(np.sin(2*np.pi*rng.uniform(3800,6900)*tt(d))*np.exp(-tt(d)*18),.05),t+j*.03,1,.35)
# voices
mask=np.zeros(N,np.float32); WET={'p9a':.55,'p9b':.5,'g6':.30,'p11a':.12,'p11b':.12,'u5':.15,'m12':.18,'gm8':.12,'cta':.10}
for l in LN:
    i=l['id']; x,sr=sf.read(f'/home/claude/b3d/v1/{i}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),90).astype(np.float32); act=np.abs(x)>.02; x=x/(np.sqrt((x[act]**2).mean())+1e-9)*.16; x=np.tanh(x*1.25)/1.25
    g={'p9a':.62,'p9b':.62,'n7':1.12,'n10':1.1,'p11a':.8,'b11':.9,'cta':1.1}.get(i,1); w=WET.get(i,.05); y=np.concatenate([x,np.zeros(int(1.3*SR),np.float32)]); r=S.room(y,.85 if w>.2 else .35,1.0)[:len(y)]; 
    if i.startswith('p9'): y=lp(y,3200).astype(np.float32)
    o=((np.stack([y,y],1)*(1-w*.4)+r*w*1.6)*g).astype(np.float32); a=int(l['at']*SR); o=o[:N-a]; vo[a:a+len(o)]+=o; mask[a:a+len(x)]=1
k=int(.15*SR); q=np.convolve(mask,np.ones(k)/k,'same')[:,None]; mix=mus*.95*(1-.42*q)+amb*(1-.3*q)+fol*.95*(1-.25*q)+vo*1.55
c=int((FILM-.02)*SR); mix=mix[:int(END*SR)]; mix=np.tanh(mix*1.1)/1.1
for n_,b in(('mus',mus),('fol',fol),('amb',amb),('vo',vo*1.55)): print(n_,round(20*np.log10(np.sqrt((b**2).mean())+1e-9),1),'pk',round(float(np.abs(b).max()),2))
sf.write('/home/claude/b3d/out/mix1.wav',mix/np.abs(mix).max()*.9,SR); print('ok',len(mix)/SR)
