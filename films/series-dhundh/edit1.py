import json
E=[('01',6.4),('02a',3.6),('02b',5.4),('03a',2.6),('03b',3.6),('04',5.2),('05',3.4),('06a',5.2),('06b',1.9),('06c',6.8),('06d',1.7),('06e',8.6),('06f',2.8),('07',6.6),('08',6.2),('09a',6.8),('09b',2.2),('10',9.6),('11a',5.8),('11b',3.8),('11c',3.2),('12a',3.0),('12b',6.8),('13',13.2)]
FPS=12; E=[(n,round(d*FPS)/FPS) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=5.0; END=round(FILM+ENDC,3); DUR=json.load(open('/home/claude/h3d/vo/dur.json'))
V=[('n1','01',.5),('n2','02a',.7),('d3','03a',.4),('r4','04',3.7),('g1','06a',.5),('r6b','06b',.35),('g2','06c',.45),('r6d','06d',.35),('g3','06e',.4),('r6f','06f',.4),('n8','08',.6),('d9','09a',.5),('r9','09b',.4),('n10','10',5.9),('m11','11a',1.7),('r11','11b',.25),('n12','12a',1.0),('r13','13',1.5),('s14','13',10.0)]
LN=[dict(id=i,shot=s,t=t_,at=round(AT[s]+t_,3),d=DUR[i]) for i,s,t_ in V]+[dict(id='cta',at=FILM+.45,d=DUR['cta'])]
if __name__=='__main__':
    print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END,'frames',round(FILM*12)); p=0
    for l in sorted(LN,key=lambda l:l['at']): print(l['id'],l['at'],round(l['at']+l['d'],2),'OVERLAP' if l['at']<p else ''); p=l['at']+l['d']
