"""Smooth motion: any frame between two drawn ones. Camera move from depth (tween.py), then what still moves (people, cloth, doors) by optical flow both ways.
tween2.py <shot> ... -> $OUT/<shot>/%05d.png at $FPSO (default 30). FILM=30|31 picks the edit and frame folder."""
import sys,os,numpy as np,cv2
import tween as T
FN=os.environ.get('FILM','30'); ED=__import__('edit'+FN); T.E=ED.E; T.F2='/home/claude/h3d/f'+('2' if FN=='30' else '3'); FO=int(os.environ.get('FPSO','30')); OUT=os.environ.get('OUT','/home/claude/h3d/fs'+FN); HUDS=('06a','06b','16') if FN=='30' else ED.HUDS
cv2.setNumThreads(1)
def warped(I,d,M,l,S,Mt,lt,St,D,ri):
    H,W=I.shape[:2]; h,w=d.shape; P=Mt[:3,3].astype(np.float32)+T.rays(H,W,H,W,Mt,lt)*D[...,None]; x,y,r=T.proj((P-ri*(St-S[:3])).astype(np.float32),M,l,H,W); x=x.astype(np.float32); y=y.astype(np.float32); dl=cv2.erode(d,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); s_=cv2.remap(dl,x*w/W-.5,y*h/H-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); ins=(x>0)&(x<W-1)&(y>0)&(y<H-1); return cv2.remap(I,x-.5,y-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),np.where(ins,np.clip(s_/r,0,1),0).astype(np.float32)
def cammid(A,B,da,db,Ma,la,Mb,lb,Sa,Sb,t):   # both pictures seen from the camera at t
    H,W=A.shape[:2]; h,w=da.shape; Mt,lt=T.mid(Ma,Mb,t),la*(1-t)+lb*t; St=Sa[:3]*(1-t)+Sb[:3]*t; X_,Y_=T.splat(da,Ma,la,Mt,lt,H,W,Sa,St),T.splat(db,Mb,lb,Mt,lt,H,W,Sb,St); e3=np.ones((3,3),np.uint8); ho=cv2.erode(np.minimum(*X_),e3)>1e8; D0,D1=[cv2.erode(np.where(ho,q,p),e3) for p,q in zip(X_,Y_)]; ri=(D1<D0).astype(np.float32); D=np.minimum(D0,D1)
    if (D>1e8).any(): D=np.where(D>1e8,cv2.erode(D,np.ones((9,9),np.uint8)),D); D=np.where(D>1e8,200,D).astype(np.float32)
    D=np.exp(cv2.resize(np.log(D),(W,H),interpolation=cv2.INTER_LINEAR)); ri=(cv2.resize(ri,(W,H),interpolation=cv2.INTER_LINEAR)>.5)[...,None]; return warped(A,da,Ma,la,Sa,Mt,lt,St,D,ri)+warped(B,db,Mb,lb,Sb,Mt,lt,St,D,ri)
_dis=None
def flow(a,b):
    global _dis
    if _dis is None: _dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _dis.setFinestScale(1); _dis.setPatchSize(8); _dis.setPatchStride(3); _dis.setVariationalRefinementIterations(5)
    return _dis.calc(a,b,None)
def smooth(a,b,oa,ob,t):   # a at time 0, b at time 1, both already in the camera of time t
    H,W=a.shape[:2]; k=2; g=lambda I:cv2.GaussianBlur(cv2.resize(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),(W//k,H//k),interpolation=cv2.INTER_AREA),(0,0),1.0)
    ga,gb=g(a),g(b); f=flow(ga,gb); r=flow(gb,ga); h,w=ga.shape; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); at=lambda F,x,y:cv2.remap(F,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    ftm=-t*f; 
    for _ in range(2): fa=at(f,X-t*(fa if _ else f)[...,0],Y-t*(fa if _ else f)[...,1]); rb=at(r,X-(1-t)*(rb if _ else r)[...,0],Y-(1-t)*(rb if _ else r)[...,1])
    ea=np.linalg.norm(fa+at(r,X+(1-t)*fa[...,0],Y+(1-t)*fa[...,1]),axis=-1); eb=np.linalg.norm(rb+at(f,X+t*rb[...,0],Y+t*rb[...,1]),axis=-1); mag=np.maximum(np.linalg.norm(fa,axis=-1),np.linalg.norm(rb,axis=-1))
    up=lambda q:cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR); XX,YY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); fa,rb,ea,eb,mag=up(fa)*k,up(rb)*k,up(ea.astype(np.float32)),up(eb.astype(np.float32)),up(mag.astype(np.float32))*k
    wa=lambda I,F,s,m=cv2.INTER_CUBIC:cv2.remap(I,XX-s*F[...,0],YY-s*F[...,1],m,borderMode=cv2.BORDER_REPLICATE)
    A=wa(a,fa,t).astype(np.float32); B=wa(b,rb,1-t).astype(np.float32); qa=wa(oa,fa,t,cv2.INTER_LINEAR)*np.exp(-(ea/1.5)**2)+.02; qb=wa(ob,rb,1-t,cv2.INTER_LINEAR)*np.exp(-(eb/1.5)**2)+.02
    near=t<=.5; base,oth,q0,q1=(A,B,qa,qb) if near else (B,A,qb,qa); m=np.clip((q1-q0)*3,0,1); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]; mv=base*(1-m)+oth*m   # the nearer drawing leads (keeps lines crisp), the other fills what it cannot know
    still=(a if near else b).astype(np.float32); o0,o1=(oa,ob) if near else (ob,oa); ms=((o0<.93)&(o1>o0+.03)).astype(np.float32); ms=cv2.GaussianBlur(ms,(0,0),1.3)[...,None]; still=still*(1-ms)+(b if near else a)*ms
    u=cv2.GaussianBlur(np.clip((mag-.35)/.5,0,1),(0,0),2.0)[...,None]; return np.clip(still*(1-u)+mv*u,0,255).astype(np.uint8)
def frame(n,i,t,c={}):
    A=c.get((n,i)); 
    if A is None: c.clear() if len(c)>4 else None; A=c[(n,i)]=(cv2.imread(f'{T.F2}/{n}/{i:04d}.png'),*T.load(n,i))
    if t<1e-3: return A[0]
    B=c.get((n,i+1))
    if B is None: B=c[(n,i+1)]=(cv2.imread(f'{T.F2}/{n}/{i+1:04d}.png'),*T.load(n,i+1))
    I,d,Ma,la,Sa=A; J,db,Mb,lb,Sb=B
    if n in HUDS or np.linalg.norm(Ma[:3,3]-Mb[:3,3])>1.2 or abs(la-lb)>9 or abs(I.mean()-J.mean())>14: return I if t<.5 else J
    a,oa,b,ob=cammid(I,J,d,db,Ma,la,Mb,lb,Sa,Sb,t); return smooth(a,b,oa,ob,t)
def shot(n):
    d=dict(T.E)[n]; O=f'{OUT}/{n}'; os.makedirs(O,exist_ok=True); N=round(d*FO)
    for k in range(N):
        p=f'{O}/{k:05d}.png'
        if os.path.exists(p): continue
        x=k*12/FO; i=int(x+1e-6); cv2.imwrite(p[:-4]+'_.png',frame(n,i,x-i),[16,1]); os.replace(p[:-4]+'_.png',p)
    print(n,N,flush=True)
if __name__=='__main__': [shot(n) for n in sys.argv[1:]]
