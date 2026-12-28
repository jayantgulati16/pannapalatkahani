import json
E=[('r0',4.0),('01',7.0),('02',4.6),('03',3.3),('04',4.7),('05',6.2),('06',6.35),('07',4.75),('08',5.6),('09',6.3),('10',4.6),('11',6.5),('12',7.1)]
E=[(n,round(d*12)/12) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=5.3; END=round(FILM+ENDC,3)
LN=[dict(l,at=AT[l['shot']]+l['t']) for l in json.load(open('/home/claude/b3d/lines4.json'))]+[dict(id='cta',at=FILM+.45,d=3.8,lab='',tx='आख़िरी भाग देखने के लिए…|फ़ॉलो और सब्सक्राइब करो!')]
if __name__=='__main__': print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END)
