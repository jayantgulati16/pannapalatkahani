"""24 fps from 12: the picture between two drawn frames is the first one seen from the camera half way (depth + camera known), with a touch of shutter blur. tween.py <shot> -> t2f/<shot>/%05d.jpg-quality png"""
import sys,os,numpy as np,cv2
from edit30 import E
F2='/home/claude/h3d/f2'; HUDS=('06a','06b','16')
def load(n,i): z=np.load(f'{F2}/{n}/c{i:04d}.npz'); return z['d'].astype(np.float32),z['M'].astype(np.float64),float(z['l'])
def q_(R):
    w=np.sqrt(max(0,1+R[0,0]+R[1,1]+R[2,2]))/2
    if w>1e-4: return np.array([w,(R[2,1]-R[1,2])/(4*w),(R[0,2]-R[2,0])/(4*w),(R[1,0]-R[0,1])/(4*w)])
    return None
def mid(A,B,t):
    a,b=q_(A[:3,:3]),q_(B[:3,:3]); M=np.eye(4); M[:3,3]=A[:3,3]*(1-t)+B[:3,3]*t
    if a is None or b is None: M[:3,:3]=A[:3,:3]; return M
    if a@b<0: b=-b
    q=a*(1-t)+b*t; q/=np.linalg.norm(q); w,x,y,z=q; M[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; return M
def warp(I,d,Ma,la,Mb,lb):   # image I with distances d from camera A, seen from B
    H,W=I.shape[:2]; h,w=d.shape; fa,fb=la/36*H,lb/36*H; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=(xx+.5)*W/w-W/2; Y=-((yy+.5)*H/h-H/2); ray=np.stack([X/fb,Y/fb,-np.ones_like(X)],-1); ray/=np.linalg.norm(ray,axis=-1,keepdims=True); Rw=ray@Mb[:3,:3].T; Ra=Ma[:3,:3]; dd=np.clip(d,.2,200); mx,my=xx.copy(),yy.copy()
    for _ in range(4):
        D=cv2.remap(dd,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); P=(Mb[:3,3]+Rw*D[...,None]-Ma[:3,3])@Ra; zc=np.minimum(P[...,2],-.05); u=(-P[...,0]/zc*fa+W/2)*w/W-.5; v=(P[...,1]/zc*fa+H/2)*h/H-.5; mx=.5*mx+.5*u.astype(np.float32) if _<3 else u.astype(np.float32); my=.5*my+.5*v.astype(np.float32) if _<3 else v.astype(np.float32)
    mx=cv2.resize((mx+.5)*W/w-.5,(W,H),interpolation=cv2.INTER_LINEAR); my=cv2.resize((my+.5)*H/h-.5,(W,H),interpolation=cv2.INTER_LINEAR); return cv2.remap(I,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),mx,my
def shot(n):
    N=round(dict(E)[n]*12); O=f'/home/claude/h3d/f24/{n}'; os.makedirs(O,exist_ok=True); k=0
    for i in range(N):
        A=cv2.imread(f'{F2}/{n}/{i:04d}.png'); cv2.imwrite(f'{O}/{k:05d}.png',A,[1,1]); k+=1
        d,Ma,la=load(n,i); _,Mb,lb=load(n,i+1); jump=np.linalg.norm(Ma[:3,3]-Mb[:3,3])>.8 or abs(la-lb)>9
        if n in HUDS or jump: B=A
        else: B,_,_=warp(A,d,Ma,la,mid(Ma,Mb,.5),(la+lb)/2)
        cv2.imwrite(f'{O}/{k:05d}.png',B,[1,1]); k+=1
    print(n,k)
if __name__=='__main__': [shot(n) for n in sys.argv[1:]]
