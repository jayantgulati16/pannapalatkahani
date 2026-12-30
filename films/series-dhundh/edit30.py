import json,os
E=[('01a',3.4),('01b',5.4),('01c',3.4),('02a',6.2),('03',2.25),('04',6.0),('05a',4.4),('05b',3.4),('06a',1.5),('05c',1.6),('06b',1.9),('07',6.4),('08',6.8),('09a',4.6),('09b',4.6),('09c',5.0),('09d',3.6),('10',4.6),('11a',5.0),('11b',8.8),('12a',8.4),('12b',2.4),('13',4.6),('14a',3.8),('14b',7.4),('15',3.2),('16',8.6)]
FPS=12; E=[(n,round(d*FPS)/FPS) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=5.25; END=round(FILM+ENDC,3); DUR=json.load(open('/home/claude/h3d/vo2/dur.json'))
V=[('n1','01a',.35),('s2','02a',3.1),('n4','04',1.5),('n7','07',.7),('k8','08',3.6),('r9','09a',2.4),('k9','09b',1.5),('r9b','09c',1.1),('k9b','09d',.25),('k11','11a',.9),('k12','12a',4.3),('k13','12b',1.0),('n14','14a',.9),('k14','14b',1.3),('c14','14b',4.9),('n16','16',6.2)]
LN=[dict(id=i,shot=s,t=t_,at=round(AT[s]+t_,3),d=DUR[i]) for i,s,t_ in V]+[dict(id='cta',at=FILM+.45,d=DUR['cta'])]
if __name__=='__main__':
    print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END,'frames',round(FILM*12)); p=0
    for l in sorted(LN,key=lambda l:l['at']): print(l['id'],l['at'],round(l['at']+l['d'],2),'OVERLAP' if l['at']<p else ''); p=l['at']+l['d']
