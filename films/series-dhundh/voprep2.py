"""voices of Part 2 -> vo2/*.wav (trimmed), durations"""
src=open('/home/claude/h3d/voprep1.py').read(); i=src.index("C=dict("); exec(src[:i].replace("voice1/","voice2/").replace("/vo/","/vo2/"))
C=dict(n1=('n1',0,None,.75),s2=('s2',0,None,.7),n4=('n4',0,None,.7),n7=('n7',0,None,.5),r9=('r9',0,None,.35),r9b=('r9b',0,None,.6),n14=('n14',0,None,.5),c14=('c14',0,None,.3),n16=('n16',0,None,.7),k8=('k8',13.9,None,.6),k9=('k9',0,None,.5),k9b=('k9b',0,None,.5),k11=('k11',0,None,.8),k12=('k12',0,None,.7),k13=('k13',4.0,10.6,.5),k14=('k14',0,None,.6),cta=('cta',0,None,.4)); R={}
for k,(s,a,b,mx) in C.items(): x=tight(rd(D+s+'.wav')[int(a*SR):None if b is None else int(b*SR)],mx); x=x/(np.abs(x).max()+1e-9)*.85; wr(O+k+'.wav',x); R[k]=round(len(x)/SR,2)
json.dump(R,open(O+'dur.json','w')); print(R)
a=rd(O+'k11.wav'); k=SR//10; e=[np.sqrt((a[i:i+k]**2).mean()) for i in range(0,len(a),k)]; print('k11 pauses',[round(i/10,1) for i,x in enumerate(e) if x<.02])
