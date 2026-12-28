import json
E=[('r0',4.0),('01',5.1),('02',5.2),('03',7.2),('04',7.3),('05',4.8),('06',5.4),('07',5.8),('08',6.6),('09',5.0),('10',6.6),('11',7.0),('12',6.3)]
E=[(n,round(d*12)/12) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=5.9; END=round(FILM+ENDC,3)
LN=[dict(l,at=AT[l['shot']]+l['t']) for l in json.load(open('/home/claude/b3d/lines5.json'))]+[dict(id='cta',at=FILM+.4,d=5.1,lab='',tx='')]
if __name__=='__main__': print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END)
