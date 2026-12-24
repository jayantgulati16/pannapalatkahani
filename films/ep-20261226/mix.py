"""Ep 23 खरमास की बारात: original wedding-band tune (D phrygian dominant) that is far away, comes closer, stops dead for the groom, returns at the end; horror score, foley, voices -> out/mixn.wav"""
import sys,os; sys.path.insert(0,'/home/claude/ext/lemo-opuscar'); sys.path.insert(0,'/home/claude/e23')
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from core.audio import sampler as S
from core.audio.sfx import SR,add,bp,lp,hp,noise,thump,whoosh,heartbeat,creak,step
from lines import T as LINES,END,CUTS
S.seed(23); N=int((END+1)*SR); rng=np.random.default_rng(23); Z=lambda:np.zeros((N,2),np.float32)
band,mus,fol,amb,vo=Z(),Z(),Z(),Z(),Z()
_nz=noise
tt=lambda d:np.arange(int(d*SR))/SR
def noise(d): return np.concatenate([_nz(d),np.zeros(4)])[:int(d*SR)]
def nz(x,v): return (x/(np.abs(x).max()+1e-9)*v).astype(np.float32)
def sm(b,i,t,p,d,v=.5,pan=0,a=0,r=None): 
    if t<END: add(b,S.note(i,p,d,v,attack=a,release=r),t,1,pan)
def ht(b,i,k,t,v=.6,pan=0): 
    if t<END: add(b,S.hit(i,k,v),t,1,pan)
# ---- the band: 8-bar loop, 118 bpm
Q=60/118; BAR=4*Q
MEL=[[('D5',1),('D5',.5),('Eb5',.5),('F#5',1),('G5',1)],[('A5',1.5),('G5',.5),('F#5',1),('Eb5',1)],[('F#5',.5),('G5',.5),('F#5',.5),('Eb5',.5),('D5',1),('Eb5',1)],[('D5',3),(None,1)],
     [('A5',1),('Bb5',.5),('A5',.5),('G5',1),('F#5',1)],[('G5',1),('A5',.5),('G5',.5),('F#5',1),('Eb5',1)],[('D5',.5),('Eb5',.5),('F#5',.5),('G5',.5),('F#5',.5),('Eb5',.5),('C5',1)],[('D5',3),(None,1)]]
BASS=['D2','D2','C2','D2','G2','Eb2','C2','D2']; CH=[('D4','F#4'),('D4','F#4'),('C4','Eb4'),('D4','F#4'),('G4','Bb3'),('Eb4','G4'),('C4','Eb4'),('D4','F#4')]
def drum(t,v,lo): # dhol: synthesised skin
    d=.32 if lo else .10; x=np.sin(2*np.pi*np.cumsum((78 if lo else 330)*(1+.5*np.exp(-tt(d)*38)))/SR)*np.exp(-tt(d)*(13 if lo else 38))+.25*hp(noise(d),1500)[:int(d*SR)]*np.exp(-tt(d)*70); add(band,nz(x,v),t,1,-.1 if lo else .15)
def bars(t0,t1,det=0):
    t=t0;b=0
    while t<t1-.05:
        k=b%8; u=t
        for p,l in MEL[k]:
            if p and u<t1: m=S.midi(p); sm(band,'trumpet',u,m+.12+det,l*Q*.92,.46,.2,a=.01); sm(band,'clarinet',u+.012,m-.10+det,l*Q*.95,.30,-.25,a=.01); sm(band,'trombone',u,m-12-.07+det,l*Q*.9,.26,-.1,a=.02)
            u+=l*Q
        for i in range(4):
            q=t+i*Q
            if q<t1:
                sm(band,'tuba',q,S.midi(BASS[k])+det+(7 if i==2 else 0),Q*.55,.45 if i%2==0 else .2,0,a=.01)
                if i%2: [sm(band,'horn',q,S.midi(c)+det,Q*.35,.22,(-.3,.3)[j],a=.01) for j,c in enumerate(CH[k])]
                drum(q,.34 if i in(0,2) else .2,True)
            for j,(o,v) in enumerate(((.5,.13),(.75,.09),(1.0,.0))): 
                if v and q+o*Q<t1: drum(q+o*Q,v,False)
        t+=BAR; b+=1
bars(0.,35.18); bars(77.9,END+.5)
def far(x,f,g,wet):
    y=np.stack([lp(x[:,0],f),lp(x[:,1],f)],1).astype(np.float32)*g; return y*(1-wet*.5)+S.room(y.mean(1),.8,1.0)[:len(y)]*wet
A,B_,C_=far(band,650,.30,.7),far(band,1700,.50,.45),far(band,9000,.85,.2)
T=np.arange(N)/SR
def ramp(pts): return np.interp(T,[p[0] for p in pts],[p[1] for p in pts]).astype(np.float32)[:,None]
g1=ramp([(0,.8),(5.5,.8),(6.4,0),(13.5,0),(14.6,.55),(18,.9),(22,.6),(24,0),(77.8,0)]); g2=ramp([(17.6,0),(20,.4),(22.5,1),(24,.4),(25.5,0),(77.8,0),(78,.8),(82.5,.7),(84.2,.55),(END,.6)]); g3=ramp([(22.6,0),(24.2,.8),(28,.95),(35.15,.9),(35.2,0),(77.8,0),(77.9,.25),(82.8,.25),(84,.1),(END,.1)])
BND=A*g1+B_*g2+C_*g3
i0=int(35.2*SR); tail=S.room(C_[i0-SR//2:i0].mean(1)*np.linspace(0,1,SR//2),.9,1.0); 
x=np.zeros((int(2.5*SR),2),np.float32); src=np.concatenate([C_[i0-SR//3:i0].mean(1),np.zeros(int(2.5*SR))]); rv=S.room(src.astype(np.float32),.9,1.0)[SR//3:SR//3+int(2.0*SR)]; BND[i0:i0+len(rv)]+=rv*.6
# ---- horror score
def dread(a,b,v=.12,lo='F#1',hi='G2'):
    t=a
    while t<b-.3: d=min(4.6,b-t+.6); sm(mus,'contrabass',t,lo,d,v,-.15,a=.8,r=1.2); sm(mus,'cellos',t+.1,hi,d,v*.8,.15,a=.9,r=1.2); t+=4.2
def clus(t,d,v=.07,n=('A5','Bb5','D6','Eb6')): [sm(mus,'violins_trem',t+i*.05,p,d,v,(-.35,.35)[i%2],a=min(1.5,d*.5),r=.5) for i,p in enumerate(n)]
def sting(t,v=1):
    ht(mus,'gran_cassa',None,t,.9*v); ht(mus,'gong',None,t,.45*v); [sm(mus,'violins',t+i*.01,p,1.7,.34*v,(-.3,.3)[i%2],a=.01) for i,p in enumerate(('D5','Eb5','A5','Bb5','C#6'))]; [sm(mus,m,t,p,1.9,.46*v,0,a=.02) for m,p in (('trombone','D2'),('tuba','Eb2'),('horn','A2'))]
def box(t,notes,v=.13,beat=.45):
    for p,l in notes:
        if p: sm(mus,'glockenspiel',t,p,1.6,v,.25); sm(mus,'kalimba',t+.012,p,1.2,v*.6,-.25)
        t+=l*beat
SLOW=[(p,l) for p,l in MEL[0]+MEL[1]]
dread(0,6.3,.10); clus(3.6,2.8,.05); dread(6.4,17.4,.07); dread(17.6,23,.10); clus(18,5,.05,('D5','Eb5','A5')); sting(29.25,.55); clus(27.5,1.8,.06)
sting(32.35,.6); dread(35.3,43.8,.13,'F#1','G2'); clus(37.2,6.2,.04,('Bb5','B5')); box(43.9,SLOW,.13,.55); dread(43.9,47.4,.10); sting(47.62,1.15); clus(47.8,2.2,.10); dread(47.7,50.1,.15,'F#1','C2')
sm(mus,'contrabass',51,'F#1',3.4,.09,0,a=1.2); box(58.0,MEL[0],.05,.42); sting(60.33,.75); clus(62,7.6,.045,('D5','Eb5')); box(64.6,MEL[2],.10,.6); sm(mus,'cellos',66.4,'D3',3.4,.12,-.1,a=1)
sting(71.12,.8); dread(71.2,76,.15); clus(72.5,3.6,.09); sting(76.15,1.25); clus(76.15,1.5,.16,('A5','Bb5','D6','Eb6','E6')); sting(82.95,.7); dread(78,84,.07)
# ---- ambience + foley
def wind(d,v): x=bp(noise(d),150,750)*(.6+.4*np.sin(tt(d)*1.1)); return nz(x,v)
for a,b,v in ((0,54.6,.045),(70.4,END,.04)): add(amb,wind(b-a,v),a,1,-.2)
def cric(d,v): x=np.sin(2*np.pi*4300*tt(d))*(np.sin(2*np.pi*31*tt(d))>0)*(np.sin(2*np.pi*2.1*tt(d))>.2); return nz(lp(x,8000),v)
add(amb,cric(8.0,.016),6.4,1,.4); add(amb,cric(3.0,.010),50.9,1,.4)
def foot(v=.09): x=lp(noise(.16),420)[:int(.16*SR)]*np.exp(-tt(.16)*30); y=bp(noise(.16),1200,5000)[:int(.16*SR)]*np.exp(-tt(.16)*48); return nz(nz(x,1)+.35*nz(y,1),v)
for k in range(6): add(fol,foot(),6.5+k*.526,1,(-.15,.15)[k%2])
def zap(d=.12,v=.06): return nz(lp(np.sign(np.sin(2*np.pi*120*tt(d)))*(rng.random(int(d*SR))>.3),2600),v)
for t in (.92,2.42,3.33): add(fol,zap(),t,1,.3)
for k in range(11): add(fol,nz(bp(noise(.05),1800,7000)[:int(.05*SR)]*np.exp(-tt(.05)*90),.07),18.1+k*.23,1,(-.4,.4)[k%2]); 
def gate(d,v):
    t=tt(d); f=240+90*np.sin(2*np.pi*.9*t)+40*np.sin(2*np.pi*5*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**.8 for h in (1,2.7,4.1,6.3))*(.4+.6*np.abs(np.sin(2*np.pi*7.3*t+3*np.sin(t*2))))*np.sin(np.pi*t/d)**.6; return nz(x,v)
add(fol,gate(1.9,.10),20.5,1,0); add(fol,nz(lp(noise(.5),300)[:int(.5*SR)]*np.exp(-tt(.5)*9),.3),22.3)
def gh(t,v=.05):
    for j in range(8): d=.35; add(fol,nz(np.sin(2*np.pi*rng.uniform(5200,8400)*tt(d))*np.exp(-tt(d)*22),v*rng.uniform(.4,1)),t+j*.021+rng.uniform(0,.01),1,rng.uniform(-.5,.5))
for t in (35.6,36.0,72.6,73.6,75.4,79.4,81.2): gh(t,.05)
add(fol,nz(whoosh(.9,1),.10),35.25)
def beat(a,b,per,v):
    t=a
    while t<b: add(fol,nz(heartbeat(1),v),t); t+=per
beat(30.7,32.3,.8,.35); beat(37,43.6,.95,.30); beat(44,47.4,.62,.36); beat(66.5,70,.75,.32); beat(72,76,.5,.40)
add(fol,nz(whoosh(.7,1),.16),46.6); add(fol,nz(lp(noise(1.6),160)[:int(1.6*SR)]*np.exp(-tt(1.6)*2.4),.5),49.75)
def laugh(v): # low breathy chuckle for the dead groom
    d=1.7; t=tt(d); g=np.maximum(0,np.sin(2*np.pi*4.3*t))**2*np.exp(-t*.9); ph=2*np.pi*np.cumsum(88-10*t)/SR; x=sum(np.sin(h*ph)/h for h in range(1,14)); x=bp(x,250,1400)+.4*bp(noise(d)[:len(t)],500,2200); return nz(x*g,v)
add(fol,S.room(laugh(.22),.7,.35).mean(1),48.35)
def hum(d,v): return nz(np.sign(np.sin(2*np.pi*100*tt(d)))*.2+lp(noise(d),2500)[:int(d*SR)]*.6,v)
add(amb,hum(7.0,.022),54.6); add(fol,zap(.25,.16),54.6); add(fol,zap(.5,.22),60.33); add(fol,zap(.12,.14),60.85)
C1=band[int(24*SR):int(24.55*SR)].mean(1); add(fol,nz(bp(C1,700,3200),.30),60.33)
def birds(d,v):
    x=np.zeros(int(d*SR))
    for a in np.arange(.3,d-.4,.75): 
        for j in range(rng.integers(2,5)): L=.07; f=rng.uniform(3200,4600); i=int((a+j*.1)*SR); y=np.sin(2*np.pi*(f*tt(L)+3500*tt(L)**2))*np.sin(np.pi*tt(L)/L); x[i:i+len(y)]+=y
    return nz(x,v)
add(amb,birds(8.3,.03),61.6,1,-.3); add(fol,nz(bp(noise(.5),1500,6000)[:int(.5*SR)]*np.sin(np.pi*tt(.5)/.5),.07),64.4)
for t in (70.0,70.25,70.5,70.8): add(fol,zap(.10,.12),t)
add(fol,thump(.8,70),71.12); add(fol,nz(lp(noise(1.2),140)[:int(1.2*SR)]*np.exp(-tt(1.2)*3),.45),70.85)
def scream(d,v):
    t=tt(d); f=(720+520*np.minimum(1,t/.25)-160*t/d)*(1+.035*np.sin(2*np.pi*27*t)+.02*np.sin(2*np.pi*71*t)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph+.3*h)*w for h,w in ((1,1),(2,.8),(3,.7),(4,.35),(5,.25))); x=np.tanh(1.8*x)+.9*bp(noise(d)[:len(t)],1800,6500)/1.0; return nz(x*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.12),v)
add(fol,S.room(scream(1.6,.42),.6,.3).mean(1)*1.0,76.15)
# ---- voices
mask=np.zeros(N,np.float32)
for i,t0,cut,sp,_ in LINES:
    x,sr=sf.read(f'voice/{i}.wav',dtype='float32'); x=x if x.ndim==1 else x.mean(1)
    if cut: x=x[:int(cut*sr)]
    if i=='d1': x=resample_poly(x,1060,1000).astype(np.float32)
    x=hp(resample_poly(x,SR,sr),85).astype(np.float32); act=np.abs(x)>.02; x=x/(np.sqrt((x[act]**2).mean())+1e-9)*.16; x=np.tanh(x*1.25)/1.25; f=int(.02*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    wet={'d1':.45,'b1':.40,'r1':.08,'r2':.08}.get(i,.05); y=np.concatenate([x,np.zeros(int(1.2*SR),np.float32)]); r=S.room(y,.75 if wet>.2 else .35,1.0)[:len(y)]; 
    if i=='d1': y=y+.5*np.concatenate([np.zeros(int(.021*SR)),lp(y,900)])[:len(y)]
    if i=='b1': y=y*1.15
    if i=='m1': y=bp(y,180,5200)
    out=(np.stack([y,y],1)*(1-wet*.4)+r*wet*1.6).astype(np.float32); a=int(t0*SR); out=out[:N-a]; vo[a:a+len(out)]+=out; mask[a:a+len(x)]=1
k=int(.15*SR); sm_=np.convolve(mask,np.ones(k)/k,'same'); D=(1-.60*sm_)[:,None]
def lvl(x): return x
mixx=BND*1.15*D+mus*.95*(1-.45*sm_)[:,None]+amb*(1-.3*sm_)[:,None]+fol*.95*(1-.25*sm_)[:,None]+vo*1.55
mixx=mixx[:int(END*SR)]; mixx=np.tanh(mixx*1.1)/1.1
for nme,b in (('band',BND*1.15),('mus',mus*.95),('fol',fol),('amb',amb),('vo',vo*1.55)): print(nme,round(20*np.log10(np.sqrt((b**2).mean())+1e-9),1),'pk',round(float(np.abs(b).max()),2))
os.makedirs('out',exist_ok=True); sf.write('out/mix.wav',mixx/np.abs(mixx).max()*.9,SR)
