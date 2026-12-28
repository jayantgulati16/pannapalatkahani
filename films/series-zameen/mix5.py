"""Ep 28 score + foley + voices -> out/mix5.wav. Original lullaby in A minor (music box) that keeps coming back wrong."""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/b3d')
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise as _nz,thump,whoosh,heartbeat
from edit5 import AT,FILM,END,LN
S.seed(28); N=int((END+1)*SR); rng=np.random.default_rng(28); Z=lambda:np.zeros((N,2),np.float32); mus,fol,amb,vo=Z(),Z(),Z(),Z()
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
def chase(a,b,v=.20):
    t=a; k=0
    while t<b-.1: sm('cellos',t,('A2','A2','C3','A2','A2','Eb3','D3','A2')[k%8],.17,v,(-.2,.2)[k%2],.005,.08); sm('contrabass',t,('A1','A1','A1','Bb1')[k//2%4],.17,v*.9,0,.005,.08); (k%4==0) and ht('gran_cassa',None,t,v*1.5); t+=.19; k+=1
MAJ=[('A4',1),('C#5',.5),('B4',.5),('A4',1),('E4',1),('F#4',1),('A4',.5),('G#4',.5),('E4',2),('A4',1),('C#5',.5),('D5',.5),('E5',1),('C#5',1),('B4',1),('G#4',1),('A4',2)]
def warm(a,b,v=.12,ch=(('A2','E3','C#4','A4'),('D3','F#3','A3','D4'),('E3','G#3','B3','E4'),('A2','E3','C#4','A4'))):
    t=a; k=0
    while t<b-.3: d=min(2.4,b-t+.4); [sm(('cellos','cellos','violins','violins')[q],t+q*.03,p,d,v*(1,.8,.7,.6)[q],(-.2,.2,-.3,.3)[q],.5,1.0) for q,p in enumerate(ch[k%4])]; t+=2.05; k+=1
sting(.02,.4); dread(0,A['01'],.16,'A1','Bb1'); clus(.3,3.2,.06)
chase(A['01'],A['01']+1.9); sting(A['01']+1.95,.8); clus(A['01']+2.0,2.8,.09); sm('cellos',A['01']+2.0,'A2',3.0,.18,0,.05,.6)
sting(A['02']+.42,.9); [sm(m,A['02']+2.0,p,3.4,v,0,.9,1.0) for m,p,v in(('cellos','A2',.12),('cellos','E3',.10),('violins','B4',.05))]; box(A['02']+2.4,LUL[:6],.08,.5,.1,A['03'])
warm(A['03'],A['03']+5.4,.13); box(A['03']+1.0,MAJ[:12],.10,.46,0,A['03']+5.3); clus(A['03']+5.5,1.8,.06,('E5','F5')); sm('contrabass',A['03']+5.5,'A1',2.0,.16,0,.3,.5)
dread(A['04'],A['04']+4.7,.18,'A1','Bb1'); clus(A['04']+1.2,3.4,.08); chase(A['04']+3.0,A['04']+4.55,.13); sting(A['04']+4.75,1.1); clus(A['04']+4.8,2.6,.13,('A5','Bb5','F6','F#6','B6')); sting(A['04']+5.5,.6)
dread(A['05'],A['06'],.16,'A1','Eb2'); clus(A['05']+.2,2.2,.07); [ht('gran_cassa',None,A['05']+x,.5) for x in(.6,1.9,2.9)]; sting(A['05']+2.75,.5)
warm(A['06'],A['07']-.1,.16); box(A['06']+.6,MAJ,.12,.44,0,A['07']-.3); warm(A['07'],A['07']+3.0,.10); clus(A['07']+3.3,2.6,.08,('E5','F5','B5')); sm('contrabass',A['07']+3.3,'A1',2.8,.18,0,.4,.6); box(A['07']+3.5,LUL[:6],.09,.42,.45,A['08']-.1)
warm(A['08'],A['08']+4.9,.13); box(A['08']+.2,MAJ,.12,.40,0,A['08']+4.9); sm('contrabass',A['08']+5.0,'A1',2.0,.18,0,.1,.8); clus(A['08']+5.0,1.5,.05)
dread(A['09'],A['10'],.12,'A1','Bb1'); clus(A['09']+2.9,2.2,.09); sting(A['09']+3.5,.35)
dread(A['10'],A['11'],.19,'A1','Bb1'); sting(A['10']+.95,1.1); clus(A['10']+1.0,2.4,.09); box(A['10']+1.6,LUL[:6],.10,.5,.35,A['10']+3.4); clus(A['10']+3.4,1.4,.12,('F5','B5','E6','Bb6')); sting(A['10']+4.75,1.05); clus(A['10']+4.8,1.8,.12)
dread(A['11'],A['12'],.16,'A1','Eb2'); box(A['11']+2.6,LUL,.10,.5,-.1,A['12']-.2); sm('cellos',A['11']+2.8,'A3',3.8,.14,.1,.8,.8)
dread(A['12'],FILM,.18,'A1','Bb1'); [sting(A['12']+x,v) for x,v in((1.2,.7),(1.5,.4),(1.8,.8))]; clus(A['12']+1.9,FILM-A['12']-2.0,.08); box(A['12']+3.0,LUL[:8],.09,.42,.45,FILM-.3); sting(FILM-.12,1.1); box(FILM+.3,LUL,.10,.5,-.15,END-.6); dread(FILM+.2,END,.07)
# ambience: night jungle (not in the morning scene)
def cric(d,v,f=4300,r=31,g=2.1): t=tt(d); return nz(lp(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*r*t)>0)*(np.sin(2*np.pi*g*t+rng.uniform(0,6))>.15),8500),v)
def wind(d,v): t=tt(d); return nz(bp(noise(d),130,700)*(.6+.4*np.sin(t*.9)),v)
ad(amb,wind(A['08'],.07),0,1,-.2); ad(amb,wind(FILM-A['11'],.05),A['11'],1,.2)
for a_,b_ in((A['02']+1.6,A['04']+1.0),(A['06']+1,A['08']-1.6)): ad(amb,cric(b_-a_,.026),a_,1,.4)
def city(d,v): t=tt(d); return nz(lp(noise(d),260)*(.7+.3*np.sin(t*.7))+.10*bp(noise(d),500,900),v)
ad(amb,city(A['11']-A['08'],.05),A['08'],1,0)
for t_,f_ in((A['08']+1.3,430),(A['09']+1.0,392)): q=tt(.9); ad(amb,nz(lp((np.sin(2*np.pi*f_*q)+np.sin(2*np.pi*f_*1.26*q))*np.sin(np.pi*q/.9)**.5,1400),.016),t_,1,.6)
def owl(v):
    y=np.zeros(int(1.5*SR))
    for t0,d,f in ((0,.22,410),(.38,.7,385)): t=tt(d); x=np.sin(2*np.pi*(f*t-14*t*t))*np.sin(np.pi*t/d)**.7; i=int(t0*SR); y[i:i+len(x)]+=x
    return nz(S.room(y.astype(np.float32),.9,.6).mean(1),v)
def creak(d,v,f0=190):   # rope and bamboo
    t=tt(d); f=f0+f0*.35*np.sin(2*np.pi*.8*t)+25*np.sin(2*np.pi*6*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**.9 for h in(1,2.3,3.7,5.9))*(.25+.75*(np.sin(2*np.pi*11*t+4*np.sin(t*3))>.2)); return nz(lp(x*np.sin(np.pi*t/d)**.7,3200),v)
for t,d,v,f in ((A['01']+.1,1.0,.10,130),(A['01']+1.4,.6,.13,115),(A['04']+.2,1.4,.12,110),(A['04']+2.0,1.2,.10,120),(A['05']+.4,1.1,.12,140),(A['05']+2.5,.9,.10,125),(A['06']+.1,1.1,.10,150),(A['10']+3.5,1.2,.18,95),(A['11']+.3,1.2,.13,110),(A['11']+1.4,1.0,.11,120),(A['11']+4.6,1.1,.09,115)): ad(fol,creak(d,v,f),t,1,rng.uniform(-.4,.4))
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
steps(A['01'],A['01']+.95); steps(A['06']+1.35,A['06']+2.3,.10); steps(A['07'],A['08']-.1,.06,.60); steps(A['03']+.05,A['03']+1.0,.08,.4)
ad(fol,nz(whoosh(1.4)[:,0] if whoosh(1.4).ndim>1 else whoosh(1.4),.30),A['01']+1.95); ad(fol,nz(bp(noise(2.9),300,2200)*(tt(2.9)/2.9)**1.5,.13),A['01']+2.2)
ad(fol,thud(.75),A['02']+.40); ad(fol,nz(bp(noise(.9),700,5200)*np.exp(-tt(.9)*5),.16),A['02']+.42)
for k in range(7): ad(fol,nz(bp(noise(.22),1200,5600)*np.exp(-tt(.22)*22),rng.uniform(.03,.06)),A['02']+1.6+k*.27,1,rng.uniform(-.4,.4))   # leaves under his hands
def fire(d,v): 
    t=tt(d); x=bp(noise(d),900,6000)*(.4+.6*np.abs(lp(noise(d),30))*8); c=(rng.random(len(t))>.9994).astype(float)*rng.uniform(.5,1,len(t)); return nz((x*.25+bp(np.convolve(c,np.exp(-np.arange(400)/70),'same'),800,7000)*4)*np.exp(-t*.6),v)
def shriek(d,v):   # not human
    t=tt(d); f=620+900*np.exp(-t*1.2)+120*np.sin(2*np.pi*9*t)+60*np.sin(2*np.pi*23*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph+.6*np.sin(ph*.5))/h**.7 for h in(1,1.5,2.02,3.1))*np.minimum(1,t*30)*np.exp(-t*1.3); x=x*(1+.5*np.sin(2*np.pi*41*t))+.6*bp(noise(d),1500,6000)*np.exp(-t*2)*np.abs(x).max(); return nz(S.room(x.astype(np.float32),.9,.5).mean(1),v)
ad(fol,fire(2.6,.30),A['04']+4.75,1,.3); ad(fol,shriek(2.3,.42),A['04']+4.78); ad(fol,bang(.7),A['04']+4.72); ad(fol,nz(bp(noise(1.6),2500,9000)*np.exp(-tt(1.6)*2.2),.16),A['04']+4.75,1,.3)
for k in range(5): ad(fol,shriek(.7,.06),A['05']+2.4+k*.15,1,-.6+.3*k)
bangle(A['01']+1.9,.06); bangle(A['04']+1.0,.06); bangle(A['04']+2.6,.06); bangle(A['04']+4.75,.09,7); bangle(A['06']+.2,.06); bangle(A['06']+2.1,.05); bangle(A['08']+.8,.04)
skit(14,.10,A['01']+.2); skit(16,.12,A['04']+.1); skit(18,.13,A['05']+.2); skit(14,.13,A['05']+2.6); skit(22,.16,A['09']+3.6); skit(16,.15,A['10']+.2)
def drip(v): d=.35; t=tt(d); f=900+1500*t/d; return nz(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*22),v)
ad(fol,drip(.32),A['09']+2.62,1,.3); ad(fol,nz(bp(noise(.3),300,1500)*np.exp(-tt(.3)*20),.16),A['09']+2.64)
for x in(5.02,5.18,5.33,5.62): ad(fol,nz(bp(noise(.12),1800,8000)*np.exp(-tt(.12)*40)+.4*np.sin(2*np.pi*100*tt(.12)),.09),A['08']+x,1,.4)   # the bulb
ad(fol,nz(np.sin(2*np.pi*50*tt(1.1))+.5*np.sin(2*np.pi*100*tt(1.1)),.03),A['08']+4.95)
def crack(v): d=.10; t=tt(d); return nz(bp(noise(d),700,4200)*np.exp(-t*70)+.8*np.sin(2*np.pi*240*t)*np.exp(-t*60),v)
for k in range(9): ad(fol,crack(.18+.03*k),A['10']+3.5+k*.135+rng.uniform(-.02,.02),1,rng.uniform(-.15,.15))   # her neck
def giggle(v):
    y=np.zeros(int(1.2*SR))
    for k in range(5): d=.13; t=tt(d); f=560-26*k+90*np.sin(np.pi*t/d); x=sum(np.sin(2*np.pi*h*np.cumsum(f)/SR)/h for h in(1,2,3))*np.sin(np.pi*t/d); i=int(k*.17*SR); y[i:i+len(x)]+=x*(1-.12*k)
    return nz(S.room(y.astype(np.float32),.9,.6).mean(1),v)
ad(fol,giggle(.13),A['10']+5.0,1,.1); ad(fol,giggle(.08),FILM-1.2,1,-.2)
for a,b,p,v in ((.2,A['01']-.2,.56,.36),(A['01']+.2,A['01']+1.9,.44,.36),(A['02']+.9,A['02']+3.2,.70,.32),(A['04']+1.0,A['04']+4.6,.50,.34),(A['09']+2.9,A['10']+.8,.52,.36),(A['10']+1.4,A['11']-.2,.48,.32),(A['12']+1.4,FILM-.2,.56,.36)):
    t=a
    while t<b: ad(fol,nz(heartbeat(1),v),t); t+=p
ad(amb,owl(.05),A['07']+.6,1,.5); ad(fol,gasp(.16),A['01']+1.6); ad(fol,gasp(.18),A['02']+1.3); ad(fol,gasp(.17),A['09']+2.85); ad(fol,gasp(.10),A['11']+2.5)
for t_,v in((A['02']+.42,.4),(A['10']+.95,.6),(A['10']+4.75,.5),(A['12']+1.2,.4),(A['12']+1.8,.5),(FILM-.1,.6)): ad(fol,bang(v),t_)
# voices
mask=np.zeros(N,np.float32); WET={'m1':.30,'p3':.06,'u7':.08,'u10':.22,'u11':.30,'n0':.05,'n12':.14,'cta':.10}
for l in LN:
    i=l['id']; x,sr=sf.read(f'/home/claude/b3d/v5/{i}.wav',dtype='float32'); x=hp(resample_poly(x,SR,sr),90).astype(np.float32); act=np.abs(x)>.02; x=x/(np.sqrt((x[act]**2).mean())+1e-9)*.16; x=np.tanh(x*1.25)/1.25
    g={'p3':1.1,'u7':1.1,'u10':1.1,'u11':1.05,'n12':1.12,'n0':1.1,'m1':.95}.get(i,1); w=WET.get(i,.05); y=np.concatenate([x,np.zeros(int(1.3*SR),np.float32)]); r=S.room(y,.85 if w>.2 else .35,1.0)[:len(y)]; 
    if i in('m1','u10'): y=(y+.45*np.concatenate([np.zeros(int(.018*SR)),lp(y,1100)])[:len(y)]).astype(np.float32)
    o=((np.stack([y,y],1)*(1-w*.4)+r*w*1.6)*g).astype(np.float32); a=int(l['at']*SR); o=o[:N-a]; vo[a:a+len(o)]+=o; mask[a:a+len(x)]=1
k=int(.15*SR); q=np.convolve(mask,np.ones(k)/k,'same')[:,None]; mix=mus*.95*(1-.42*q)+amb*(1-.3*q)+fol*.95*(1-.25*q)+vo*1.55
c=int((FILM-.02)*SR); mix=mix[:int(END*SR)]; mix=np.tanh(mix*1.1)/1.1
for n_,b in(('mus',mus),('fol',fol),('amb',amb),('vo',vo*1.55)): print(n_,round(20*np.log10(np.sqrt((b**2).mean())+1e-9),1),'pk',round(float(np.abs(b).max()),2))
sf.write('/home/claude/b3d/out/mix5.wav',mix/np.abs(mix).max()*.9,SR); print('ok',len(mix)/SR)
