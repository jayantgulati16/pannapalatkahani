"""A wet hand pressed on cold glass: finger pads, creases, patchy contact, drips. mask(progress of thumb+4 fingers, palm, drip) -> alpha 0..1; lay(frame, quad, alpha)"""
import numpy as np,cv2
W,H=900,1080
def _n(sc,s): q=np.random.default_rng(s); return cv2.resize(q.random((max(2,int(H/sc)),max(2,int(W/sc)))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
def _blob(P): m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.array(P,np.int32)],1); return m
def _seg(a,b,ra,rb): m=np.zeros((H,W),np.float32); a,b=np.array(a,float),np.array(b,float); [cv2.circle(m,tuple(int(v) for v in a+(b-a)*t),int(ra+(rb-ra)*t),1,-1) for t in np.linspace(0,1,40)]; return m
def _soft(m,s=7): e=cv2.GaussianBlur(m,(0,0),s)+.34*(_n(16,1)-.5)+.20*(_n(6,2)-.5); return np.clip((e-.44)/.16,0,1)
FN=[[((268,492),(262,434),46,42),((262,376),(258,324),43,40),((254,262),(250,196),43,38)],[((412,452),(414,378),47,44),((416,314),(418,250),45,42),((420,186),(422,108),44,38)],[((552,462),(562,392),45,42),((570,330),(578,270),43,40),((586,208),(594,140),42,36)],[((680,520),(700,466),39,36),((712,414),(724,368),36,33),((734,318),(746,262),35,30)]]
TH=[((176,742),(136,676),52,46),((112,622),(84,556),47,39)]
_c=None
def parts():
    global _c
    if _c is None:
        fs=[_soft(np.max([_seg(*p) for p in q],0)) for q in [TH]+FN]; pal=_blob([(228,560),(330,520),(470,512),(610,522),(724,574),(752,690),(738,830),(684,950),(560,1000),(430,996),(320,950),(236,850),(196,730)]); hol=_blob([(400,690),(520,664),(590,730),(560,840),(470,872),(396,800)]); pal=np.clip(cv2.GaussianBlur(pal,(0,0),9)-.80*cv2.GaussianBlur(hol,(0,0),32),0,1); cr=np.zeros((H,W),np.float32)
        for q in ([(240,640),(380,690),(480,800),(500,940)],[(260,600),(430,640),(600,650),(740,610)],[(300,560),(470,585),(640,575)]): t=np.linspace(0,1,60)[:,None]; q=np.array(q,float); pts=q[0]*(1-t)**3+q[1]*3*t*(1-t)**2+q[2]*3*t*t*(1-t)+(q[3] if len(q)>3 else q[2])*t**3; cv2.polylines(cr,[pts.astype(np.int32)],False,1,9)
        pal=_soft(pal*(1-.75*cv2.GaussianBlur(cr,(0,0),3.5)),6); rid=.5+.5*np.sin((np.mgrid[0:H,0:W][0]+38*_n(120,5)*4)*.62+_n(60,6)*7); tex=np.clip(.34+1.0*_n(60,3)*_n(14,4)*1.7+.09*(rid-.5),.18,1.1); _c=(fs,pal,tex)
    return _c
def mask(fp,pp,drip):
    fs,pal,tex=parts(); m=np.zeros((H,W),np.float32)
    for q,p in zip(fs,fp):
        if p>0: m=np.maximum(m,q*min(1,p))
    m=np.maximum(m,pal*pp)*tex
    if drip>0:
        r=np.random.default_rng(8); d=np.zeros((H,W),np.float32)
        for x,y,l in((418,470,170),(300,960,120),(585,1000,80),(262,505,90),(700,560,110),(480,1000,95)): L=int(l*drip); p=[(int(x+7*np.sin(j*.05+x)),y+j) for j in range(0,L+1,3)]; [cv2.circle(d,c,4,1,-1) for c in p]; L>8 and cv2.circle(d,p[-1],7,1,-1)
        m=np.maximum(m,cv2.GaussianBlur(d,(0,0),1.4)*.85)
    return m
def lay(I,quad,m,k=.62,col=(214,226,236)):   # I uint8 RGB; quad = screen points of the texture corners: tl,tr,br,bl
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(W,0),(W,H),(0,H)]),np.float32(quad)); a=cv2.warpPerspective(m,M,(I.shape[1],I.shape[0]),flags=cv2.INTER_AREA)[...,None]; sh=cv2.warpPerspective(m,M@np.array([[1,0,5],[0,1,7],[0,0,1.]]),(I.shape[1],I.shape[0]))[...,None]
    F=I.astype(np.float32); L=.45+.55*np.clip(cv2.GaussianBlur(F,(0,0),40).max(2,keepdims=True)/90,0,1.2); F=F*(1-.22*sh*k); return np.clip(F*(1-a*k)+np.array(col,np.float32)*a*k*L,0,255).astype(np.uint8)
