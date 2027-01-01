import json,os
E=[('01a',3.9),('01b',3.6),('02a',3.8),('02b',5.4),('03a',4.6),('03b',4.6),('04a',4.4),('04b',5.0),('05a',4.6),('05b',8.6),('06a',6.6),('06b',4.8),('07a',4.8),('07b',4.0),('08a',2.8),('08b',2.2),('09a',5.2),('09b',5.6),('09c',4.6),('10',2.2)]
FPS=24; E=[(n,round(d*FPS)/FPS) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=5.25; END=round(FILM+ENDC,3); _p='/home/claude/h3d/vo3/dur.json'; DUR=json.load(open(_p)) if os.path.exists(_p) else {}
V=[('n1','01a',.35),('n1b','01b',.35),('n2','02b',.8),('n3','03a',.5),('s1','05a',.5),('s2','05b',.4),('s3','05b',4.6),('s4','06a',3.4),('n4','09b',3.0)]
LN=[dict(id=i,shot=s,t=t_,at=round(AT[s]+t_,3),d=DUR.get(i,0)) for i,s,t_ in V]+[dict(id='cta',at=FILM+.45,d=DUR.get('cta',0))]
HUDS=()
if __name__=='__main__':
    print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END,'frames',round(FILM*FPS)); p=0
    for l in sorted(LN,key=lambda l:l['at']): print(l['id'],l['at'],round(l['at']+l['d'],2),'OVERLAP' if l['at']<p else ''); p=l['at']+l['d']
