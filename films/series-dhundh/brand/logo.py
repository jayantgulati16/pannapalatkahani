"""MILESTONE 44: "44" carved in cracked stone, embers alive in the cracks -> brand/44.png, brand/logo.png (transparent)"""
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
from scipy.spatial import cKDTree
W,H=1400,1000; r=np.random.default_rng(44)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def n2(sc,s): q=np.random.default_rng(s); return cv2.resize(q.random((max(2,int(H/sc)),max(2,int(W/sc)))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); f=ImageFont.truetype(F,860); b=d.textbbox((0,0),'44',font=f); d.text(((W-b[2]-b[0])/2,(H-b[3]-b[1])/2),'44',font=f,fill=255)
M=np.asarray(m).astype(np.float32)/255; jag=cv2.GaussianBlur(M,(0,0),7)+.22*(n2(22,1)-.5)+.12*(n2(9,2)-.5); M=(jag>.5).astype(np.uint8)
dist=cv2.distanceTransform(M,cv2.DIST_L2,5); hg=np.minimum(dist,26)/26; hg=hg**.6; tex=.5*n2(60,3)+.3*n2(18,4)+.2*n2(5,5); h=hg*46+tex*26+n2(3,6)*4
P=np.stack([r.uniform(0,W,95),r.uniform(0,H,95)],1); Y,X=np.mgrid[0:H,0:W].astype(np.float32); wx=X+(n2(40,7)-.5)*70+(n2(12,8)-.5)*22; wy=Y+(n2(40,9)-.5)*70+(n2(12,10)-.5)*22; q,_=cKDTree(P).query(np.stack([wx.ravel(),wy.ravel()],1),k=2); cr=(q[:,1]-q[:,0]).reshape(H,W).astype(np.float32); live=np.clip((n2(260,11)-.30)*3.2,0,1); cw=2+6*n2(120,12); crack=np.clip(1-cr/cw,0,1); h-=crack*30
gx=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,0,1,ksize=3)/8; nz=1/np.sqrt(gx**2+gy**2+1.6); lam=np.clip((-gx*.45*-1*-1-gy*-.0+0)*0+(gx*.55+gy*.80)*nz*.9+nz*.62,0,1.6)
base=np.array([.62,.58,.52],np.float32)*(.55+.75*tex)[...,None]; col=base*(lam*.95+.10)[...,None]; heat=np.clip(1-cr/(cw*4.2),0,1)**2*live; gl=np.array([1,.30,.05],np.float32); core=np.array([1,.86,.45],np.float32)
up=np.clip((Y-H*.25)/(H*.6),0,1); col=col*(1-crack[...,None]*.8)+heat[...,None]*gl*1.0+(crack**2*live)[...,None]*core*1.5; col+=np.array([.55,.16,.03])*(up*np.clip(gy,0,None)*nz*.0)[...,None]
A=cv2.GaussianBlur(M.astype(np.float32),(0,0),.9); hot=(heat*M)[...,None]*gl; halo=cv2.GaussianBlur((hot*1.0).astype(np.float32),(0,0),26)*2.0+cv2.GaussianBlur((M.astype(np.float32)[...,None]*gl*.30).astype(np.float32),(0,0),46)*1.1
col=np.clip(col+halo*.35,0,1.3); rgb=np.where(A[...,None]>.02,col,0); out=np.zeros((H,W,4),np.float32); ha=np.clip(halo.max(2)*1.15,0,.95)*(1-A); a=A+ha; out[...,:3]=(rgb*A[...,None]+gl*.9*ha[...,None])/np.maximum(a[...,None],1e-4); out[...,3]=a
Image.fromarray((np.clip(out,0,1)**np.array([.80,.80,.80,1])*255).astype('uint8')).save('/home/claude/h3d/brand/44.png')
