"""voices of Part 3 -> vo3/*.wav (trimmed), durations"""
src=open('/home/claude/h3d/voprep1.py').read(); i=src.index("C=dict("); exec(src[:i].replace("voice1/","voice3/").replace("/vo/","/vo3/"))
gap=lambda s:np.zeros(int(s*SR)); R={}
def fo(x,n=240): x=x.copy(); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
for k,mx in dict(n1=.6,n1b=.6,n2=.8,n3=.5,n4=.9,s1=.6,s2=.5,s3=.7,s4=.9,cta=.4).items():
    x=rd(D+k+'.wav')
    if k=='n3': x=np.concatenate([fo(x[:int(1.62*SR)]),gap(.30),fo(x[int(2.40*SR):])])
    if k=='n4': c=int(.73*SR); x=np.concatenate([fo(x[:c]),gap(.75),fo(x[c:])])
    x=tight(x,mx); x=x/(np.abs(x).max()+1e-9)*.85; wr(O+k+'.wav',x); R[k]=round(len(x)/SR,2)
json.dump(R,open(O+'dur.json','w')); print(R)
