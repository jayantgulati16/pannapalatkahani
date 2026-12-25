import json
E=[('01',5.35),('02',5.6),('03',3.1),('03b',2.7),('04',6.3),('05',7.9),('06',3.5),('07',6.9),('08',6.7),('09',5.6),('10',4.9),('11',5.3),('12',5.85)]
E=[(n,round(d*12)/12) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=4.75; END=round(FILM+ENDC,3)
LN=[dict(l,at=AT[l['shot']]+l['t']) for l in json.load(open('/home/claude/b3d/lines1.json'))]+[dict(id='cta',at=FILM+.55,d=3.56,lab='',tx='भाग 2 देखने के लिए…|फ़ॉलो और सब्सक्राइब करो!')]
if __name__=='__main__': print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END)
