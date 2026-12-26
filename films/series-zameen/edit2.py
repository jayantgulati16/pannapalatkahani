import json
E=[('r0',3.1),('01',3.8),('02',7.4),('03',6.8),('04',6.5),('05',4.2),('06',3.6),('07',4.1),('08',3.2),('09',5.85),('10',3.2),('11',4.2),('12',8.6)]
E=[(n,round(d*12)/12) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=5.3; END=round(FILM+ENDC,3)
LN=[dict(l,at=AT[l['shot']]+l['t']) for l in json.load(open('/home/claude/b3d/lines2.json'))]+[dict(id='cta',at=FILM+.5,d=4.48,lab='',tx='भाग 3 देखने के लिए…|फ़ॉलो और सब्सक्राइब करो!')]
if __name__=='__main__': print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END)
