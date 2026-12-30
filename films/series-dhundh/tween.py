"""24 fps from 12: the picture between two drawn frames is the first one seen from the camera half way (depth + camera known), with a touch of shutter blur. tween.py <shot> -> t2f/<shot>/%05d.jpg-quality png"""
import sys,os,numpy as np,cv2
from edit30 import E
F2='/home/claude/h3d/f2'; HUDS=('06a','06b','16')
def load(n,i): z=np.load(f'{F2}/{n}/c{i:04d}.npz'); return z['d'].astype(np.float32),z['M'].astype(np.float64),float(z['l']),(z['s'] if 's' in z else np.array([0,0,0,-1.]))
def q_(R):
    w=np.sqrt(max(0,1+R[0,0]+R[1,1]+R[2,2]))/2
    if w>1e-4: return np.array([w,(R[2,1]-R[1,2])/(4*w),(R[0,2]-R[2,0])/(4*w),(R[1,0]-R[0,1])/(4*w)])
    return None
def mid(A,B,t):
    a,b=q_(A[:3,:3]),q_(B[:3,:3]); M=np.eye(4); M[:3,3]=A[:3,3]*(1-t)+B[:3,3]*t
    if a is None or b is None: M[:3,:3]=A[:3,:3]; return M
    if a@b<0: b=-b
    q=a*(1-t)+b*t; q/=np.linalg.norm(q); w,x,y,z=q; M[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; return M
def rays(h,w,H,W,M,l):
    f=l/36*H; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=(xx+.5)*W/w-W/2; Y=-((yy+.5)*H/h-H/2); r=np.stack([X/f,Y/f,-np.ones_like(X)],-1); r/=np.linalg.norm(r,axis=-1,keepdims=True); return r@M[:3,:3].T.astype(np.float32)
def proj(P,M,l,H,W): q=(P-M[:3,3])@M[:3,:3]; z=np.minimum(q[...,2],-.05); f=l/36*H; return q[...,0]/-z*f+W/2, -(q[...,1]/-z*f)+H/2, np.linalg.norm(q,axis=-1)
def rides(P,d,S):   # the part of the picture that travels with the camera: the car around us, or the man we follow
    if S[3]<0: return np.zeros(d.shape,bool)
    return d<2.75 if S[3]==0 else (np.hypot(P[...,0]-S[0],P[...,1]-S[1])<.75)&(P[...,2]>S[2]+.05)
def splat(d,M,l,Mt,lt,H,W,S,St):   # distances of view M thrown into view t, nearest wins
    h,w=d.shape; P=M[:3,3]+rays(h,w,H,W,M,l)*np.clip(d,.2,200)[...,None]; ri=rides(P,d,S); P=P+ri[...,None]*(St-S[:3]); x,y,r=proj(P,Mt,lt,H,W); x=np.round(x*w/W-.5).astype(int).ravel(); y=np.round(y*h/H-.5).astype(int).ravel(); r=r.ravel(); k=(x>=0)&(x<w)&(y>=0)&(y<h); O_=[]
    for m in(k&~ri.ravel(),k&ri.ravel()): o=np.full(h*w,1e9,np.float32); np.minimum.at(o,y[m]*w+x[m],r[m]); O_.append(o.reshape(h,w))
    return O_
def between(A,B,da,db,Ma,la,Mb,lb,Sa,Sb):   # the picture half way: near edges carry a thin rim along, what one frame hides the other one shows
    H,W=A.shape[:2]; h,w=da.shape; Mt,lt=mid(Ma,Mb,.5),(la+lb)/2; St=(Sa[:3]+Sb[:3])/2; X_,Y_=splat(da,Ma,la,Mt,lt,H,W,Sa,St),splat(db,Mb,lb,Mt,lt,H,W,Sb,St); e3=np.ones((3,3),np.uint8); ho=cv2.erode(np.minimum(*X_),e3)>1e8; D0,D1=[cv2.erode(np.where(ho,q,p),e3) for p,q in zip(X_,Y_)]; ri=(D1<D0).astype(np.float32); D=np.minimum(D0,D1)
    if (D>1e8).any(): D=np.where(D>1e8,cv2.erode(D,np.ones((9,9),np.uint8)),D); D=np.where(D>1e8,200,D).astype(np.float32)
    D=np.exp(cv2.resize(np.log(D),(W,H),interpolation=cv2.INTER_LINEAR)); P=Mt[:3,3].astype(np.float32)+rays(H,W,H,W,Mt,lt)*D[...,None]; ri=(cv2.resize(ri,(W,H),interpolation=cv2.INTER_LINEAR)>.5)[...,None]; R=[]
    for I,d,M,l,S in((A,da,Ma,la,Sa),(B,db,Mb,lb,Sb)):
        x,y,r=proj((P-ri*(St-S[:3])).astype(np.float32),M,l,H,W); x=x.astype(np.float32); y=y.astype(np.float32); dl=cv2.erode(d,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); s_=cv2.remap(dl,x*w/W-.5,y*h/H-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); ins=(x>0)&(x<W-1)&(y>0)&(y<H-1); ok=np.where(ins,np.clip(s_/r,0,1),0).astype(np.float32); R.append((cv2.remap(I,x-.5,y-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),ok))
    (a,oa),(b,ob)=R; m=((oa<.93)&(ob>oa+.03)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.3)[...,None]; return np.clip(a*(1-m)+b*m,0,255).astype(np.uint8)
def shot(n):
    N=round(dict(E)[n]*12); O=f'/home/claude/h3d/f24/{n}'; os.makedirs(O,exist_ok=True); k=0
    for i in range(N):
        A=cv2.imread(f'{F2}/{n}/{i:04d}.png'); cv2.imwrite(f'{O}/{k:05d}.png',A,[16,1]); k+=1
        d,Ma,la,Sa=load(n,i); db,Mb,lb,Sb=load(n,i+1); jump=np.linalg.norm(Ma[:3,3]-Mb[:3,3])>1.2 or abs(la-lb)>9
        if n in HUDS or jump: B=A
        else: B=between(A,cv2.imread(f'{F2}/{n}/{i+1:04d}.png'),d,db,Ma,la,Mb,lb,Sa,Sb)
        cv2.imwrite(f'{O}/{k:05d}.png',B,[16,1]); k+=1
    print(n,k)
if __name__=='__main__': [shot(n) for n in sys.argv[1:]]
