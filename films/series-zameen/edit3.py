import json
E=[('r0',2.75),('01',5.9),('02',5.2),('03',5.0),('04',5.9),('05',3.1),('06',5.75),('07',4.2),('08',5.6),('09',5.6),('10',4.35),('11',4.75),('12',6.1)]
E=[(n,round(d*12)/12) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=5.3; END=round(FILM+ENDC,3)
LN=[dict(l,at=AT[l['shot']]+l['t']) for l in json.load(open('/home/claude/b3d/lines3.json'))]+[dict(id='cta',at=FILM+.45,d=4.58,lab='',tx='भाग 4 देखने के लिए…|फ़ॉलो और सब्सक्राइब करो!')]
if __name__=='__main__': print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END)
