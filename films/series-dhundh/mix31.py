"""Milestone 44 Part 3: score + real recordings + voices -> out31/mix.wav. Helpers come from mix30.py."""
src=open('/home/claude/h3d/mix30.py').read().replace('from edit30 import','from edit31 import').replace('h3d/vo2/','h3d/vo3/').replace('h3d/out30','h3d/out31').replace('S.seed(30)','S.seed(31)')
exec(src[:src.index('T=A; X=lambda')]); T=A; ks=list(A); Z_=lambda n:A[ks[ks.index(n)+1]] if n!=ks[-1] else FILM
lpf=lambda x,f:lp(x,f).astype(np.float32)
L_=src[src.index('def step('):]; exec(L_[:L_.index('\n')])
VB=rec('phone-vibrating-2x__freesound-community__pixabay-102877.mp3',.10,2.0); PG=rec('book-page-turning__freesound-community__pixabay-95959.mp3',2.50,1.2); PG2=rec('book-page-turning__freesound-community__pixabay-95959.mp3',4.90,1.2); PG3=rec('book-page-turning__freesound-community__pixabay-95959.mp3',6.75,1.2)
ST=lambda a,d=.62:rec('wood-stairs-creaking-steps__freesound-community__pixabay-25941.mp3',a,d); SL=rec('door-slam-angrily__freesound-community__pixabay-86963.mp3',1.27,.88); LK=rec('double-door-lock__freesound-community__pixabay-101210.mp3',.20,1.3); FW=lambda a,d=.6:rec('footsteps-wood-floor__freesound-community__pixabay-14735.mp3',a,d); PN=rec('pen-writing-on-paper__freesound-community__pixabay-71212.mp3',17.0,6.0); HV=rec('heavy-breathing__ribhavagrawal__pixabay-294201.mp3',0,8.1)
STA=(.45,1.02,1.75,2.42,3.08,3.68,5.62,6.34,7.08,7.56,8.20,8.75)
# places: rain far away behind walls, wide open in the yard
lo=lpf(OUT,600)
for a,b,x,v in((0,T['02a'],lo,.010),(T['02a'],T['02b'],lpf(OUT,1200),.034),(T['02b'],T['03a'],OUT,.066),(T['03a'],T['04a'],lpf(OUT,800),.018),(T['04a'],T['05b'],lo,.012),(T['05b']+5.0,T['06a'],OUT,.050),(T['06a'],T['08b']+.8,lo,.012),(T['09a'],T['09c']+3.35,lo,.009)): bed(x,a,b,v,2.0 if a>T['05b'] and b==T['06a'] else .12,.08)
bed(FR,T['03a'],T['04a'],.020,.2,.3); bed(FR,T['07a'],T['07b'],.022,.05,.1); cr=bp(noise(5.2),3600,5200)*(.5+.5*np.sign(np.sin(2*np.pi*15*tt(5.2)))); ad(amb,fade(nz(cr,.012),.5,.8),T['05b']+.1)
# hook: the buzz on the boards
for t_ in(T['01a']+.30,T['01a']+2.50): ad(fol,nz(VB[:int(1.6*SR)]+.5*lpf(VB[:int(1.6*SR)],260),.42),t_)
ad(fol,fade(nz(HV[int(.8*SR):int(3.4*SR)],.15),.3,.3),T['01b']+.9)
# window
[ad(fol,step(.22,.8),T['02a']+t_) for t_ in(.25,.88,1.5)]; t_=T['02a']+.05
while t_<T['02b']-.2: ad(fol,nz(CK[:int(.9*SR)],.26),t_); t_+=1.0
ad(fol,nz(TH(48.6,5.0),.40),T['02a']+2.5); ad(fol,nz(TH(10.6,3.4),.50),T['02b']+3.55)
pt=bp(noise(5.2),1200,6500)*(rng.random(int(5.2*SR))>.990); ad(fol,fade(nz(np.convolve(pt,np.exp(-tt(.004)*1200),'same'),.13),.2,.4),T['02b']+.3,1,.15)   # rain on bare wood
# stairs: one real creak a step (1.55 steps a second)
for i in range(7): ad(fol,nz(ST(STA[i]),.34),T['03a']+.35+i/1.55,1,.12)
[ad(fol,step(.20,.85),T['03b']+t_) for t_ in(.2,.95,1.7,2.4)]; ad(fol,fade(nz(DC[int(4.4*SR):],.34),.1,.3),T['03b']+3.1)
ad(fol,fade(nz(DC[:int(2.7*SR)],.55),.05,.4),T['04a']+.25); [ad(fol,step(.24,.8),T['04a']+t_) for t_ in(1.7,2.5,3.3)]
[ad(fol,step(.13,.9),T['04b']+t_) for t_ in(.6,1.7,2.8,3.9)]; ad(fol,breath(1.0,.06),T['04b']+1.2); ad(fol,breath(1.1,.06),T['04b']+3.4)
ad(fol,nz(PG,.40),T['05a']+.02); ad(fol,nz(PG2,.30),T['06a']+.05); ad(fol,gasp(.16),T['06a']+4.6)
# above him, in his own room
for i,t_ in enumerate((1.0,1.75,2.5,3.25)): x=lpf(FW((.05,.88,1.70,2.50)[i]),520); ad(fol,nz(x,.62),T['06b']+t_,1,.1); ad(fol,nz(lpf(noise(.3),160)*np.exp(-tt(.3)*14),.40),T['06b']+t_); ad(fol,fade(nz(bp(noise(.7),2500,8000)*np.exp(-tt(.7)*4),.030),.01,.1),T['06b']+t_+.12)
# coming down: a creak for every print
for i in range(10): ad(fol,nz(ST(STA[i],.60),.50+.03*i),T['07a']+.20+.42*i,1,.35-.05*i); ad(fol,palm(.20+.02*i),T['07a']+.25+.42*i,1,.35-.05*i)
for t_ in(4.45,4.75): ad(fol,step(.40,.62),T['07a']+t_)
[ad(fol,step(.40,.60),T['07b']+t_,1,-.15) for t_ in(.35,1.05,1.75)]; ad(fol,breath(1.2,.10,(300,1600)),T['07b']+2.5,1,-.2)
ad(fol,nz(PG3,.42),T['08a']+.10); ad(fol,fade(nz(HV[int(3.6*SR):int(6.4*SR)],.16),.2,.3),T['08a']+.2)
ad(fol,nz(np.tanh(SL*1.2),.95),T['08b']+.73); ad(fol,nz(LK,.55),T['08b']+1.05); ad(fol,gasp(.30),T['08b']+.82)
ad(fol,nz(VB[:int(.75*SR)],.34),T['09a']+.30); ad(fol,nz(VB[:int(.6*SR)],.36),T['09a']+2.9); ad(fol,breath(.9,.10),T['09a']+1.4); ad(fol,breath(1.0,.10),T['09a']+3.8)
ad(fol,nz(PG2,.42),T['09b']+.20); ad(fol,nz(np.sin(2*np.pi*(900-300*tt(.09)/.09)*tt(.09))*np.exp(-tt(.09)*40),.10),T['09b']+3.0)
for t_ in(1.2,2.1,2.62,3.35): ad(fol,nz(bp(noise(.05),1500,6000)*np.exp(-tt(.05)*110),.16),T['09c']+t_)
ad(fol,fade(nz(PN[:int(1.15*SR)],.20),.05,.05),T['09c']+2.2,1,.45); ad(fol,fade(nz(PN[int(.6*SR):int(5.4*SR)],.62),.1,.5),T['09c']+3.30,1,.5)     # the pen, right beside him
ad(fol,breath(.9,.15),T['09c']+.2); ad(fol,breath(.8,.17),T['09c']+1.4)
hb(T['01b']+.2,T['02a'],.26); hb(T['05a'],T['05b'],.16); hb(T['06b']+1.0,T['07a'],.34); hb(T['07b'],T['08b']+.6,.46,1.2); hb(T['09a']+1.0,T['09b'],.26); hb(T['09c'],T['09c']+3.2,.44,1.2)
for t_,v in((T['01a']+.32,.40),(T['02b']+3.95,.45),(T['06a']+5.0,.70),(T['06b']+1.0,.35),(T['08a']+.95,.55),(T['08b']+.74,.95),(T['09b']+1.5,.45),(T['09c']+2.46,1.0)): ad(fol,boom(v),t_)
# music
dread(.1,T['02a']-.2,.12,'A1','Bb1'); clus(T['01a']+2.4,2.0,.045); sting(T['01b']+.45,.30); tune(T['01b']+1.9,.07,.62,T['02a']+1.0)
dread(T['02a'],T['02b'],.10,'A1','E2'); dread(T['02b'],T['03a'],.13,'A1','Bb1'); clus(T['02b']+2.4,2.9,.08); sting(T['02b']+3.95,.35)
dread(T['03a'],T['04a'],.10,'A1','Eb2'); clus(T['03b']+2.4,2.1,.045,('E5','F5')); dread(T['04a'],T['05a'],.11,'A1','E2'); clus(T['04a']+.4,2.0,.045)
tune(T['04b']+.4,.055,.70,T['05b']-.2); sm('cellos',T['05b']+.1,'A2',5.0,.11,-.1,.8,1.4); sm('cellos',T['05b']+.1,'C3',5.0,.09,.1,.8,1.4); sm('violins',T['05b']+.3,'E4',4.8,.07,.2,1.2,1.5); tune(T['05b']+.3,.10,.58,T['05b']+5.0)
dread(T['05b']+5.0,T['06a'],.15,'A1','Bb1'); clus(T['05b']+5.4,3.0,.06,('E5','F5')); dread(T['06a'],T['06b'],.11,'A1','Eb2'); clus(T['06a']+3.0,2.0,.07); sting(T['06a']+5.0,.75); clus(T['06a']+5.0,1.5,.10,('A5','Bb5','F6','B6'))
dread(T['06b']+.9,T['07a'],.10,'A1','Bb1'); dread(T['07a'],T['07b'],.13,'A1','Eb2'); clus(T['07a']+1.8,3.0,.10); dread(T['07b'],T['08b'],.13,'A1','Bb1'); clus(T['07b']+1.4,2.4,.07); sting(T['08a']+.95,.40); sting(T['08b']+.74,1.0)
dread(T['09a']+.4,T['09c'],.09,'A1','Eb2'); clus(T['09a']+2.9,1.6,.05); clus(T['09b']+1.4,3.8,.07); sting(T['09b']+1.5,.35); clus(T['09c']+.3,1.8,.08); sting(T['09c']+2.46,1.25); clus(T['09c']+2.5,.85,.14,('A5','Bb5','F6','B6'))
tune(FILM+.35,.10,.52,END-.5); dread(FILM+.2,END,.08)
i0=src.index('import trk'); i1=src.index('lay(16.1'); exec(src[i0:i1]); j0=src.index('def lay2('); j1=src.index('lay2(150.5'); exec(src[j0:j1])
lay(16.1,T['01b']+.45,T['01a']+.2,T['02a']+.4,.40,.9,1.2); lay(30.9,T['06a']+5.0,T['06a']+2.6,T['06b']+.7,.50,1.0,.8); lay(24.5,T['08b']+.74,T['08a']+.8,T['09a']+.2,.50,.8,.8); lay(90.0,T['09c']+2.46,T['09b']+3.6,T['09c']+3.34,.62,1.2,.02)
lay2(150.5,T['03b']+.2,T['04a']+.3,.040); lay2(20.0,T['07a']+.2,T['07b']+1.4,.050)
# voices + mix
t_=src[src.index('# voices'):]; k0=t_.index('mus=gate(mus,HIT'); k1=t_.index('kk=int(.15*SR)'); a_=t_[:k0].replace("WET={","WET={'s1':.12,'s2':.14,'s3':.18,'s4':.14,").replace("g={","g={'s4':1.1,'n1b':1.15,'n4':1.15,"); exec(a_)
g_=lambda b,a,c,f=.03:gate(b,a,c,f)
mus=g_(mus,T['08b']+.30,T['08b']+.735,.02); fol=fol; amb=g_(amb,T['08b']+.45,T['08b']+.735,.02)          # a hole before the slam
mus=g_(mus,T['09c']+2.02,T['09c']+2.455,.03); amb=g_(amb,T['09c']+2.02,T['09c']+2.455,.03)               # and before he is there
mus=g_(mus,T['09c']+3.36,FILM+.15,.01)                                                                     # black: only the pen
exec(t_[k1:])
