"""PPK in one mark: three turning pages, each lying over the next -> mark_ppk.png"""
import re; src=open('build.py').read(); exec(src[:src.index("CX,CY=566")].replace("S=4; W=1000*S","S=3; W=1160*S"))
G=[ [(0,'#F08A1A'),(60,'#FFC04D'),(160,'#FFE8AE'),(260,'#FFC04A'),(420,'#FB9320'),(560,'#DE6410'),(660,'#F58A1C'),(790,'#FFC552'),(900,'#FFF1CC')],
    [(0,'#C8420A'),(60,'#F0700F'),(160,'#FF9E3A'),(260,'#F5780F'),(420,'#DE500B'),(560,'#A82A06'),(660,'#D04A0C'),(790,'#F47A18'),(900,'#FFA040')]]
ST=[[('#8A1C07'),('#C8380B'),('#F0660F')],[('#6E0F06'),('#A51E08'),('#D63C0D')],[('#7E1009'),('#A3160C'),('#C4231A')]]
H0,HH=270,620; w=104; RO=196; RI=RO-w; h=np.pi/2; D=246; OX=96
img=np.zeros((W,W,3),np.float32); al=np.zeros((W,W),np.float32)
def put(m,c,shadow=.0,dx=8,dy=10,s=16):
    global img,al
    if shadow: q=np.clip(bl(cv2.warpAffine(m,np.float32([[1,0,dx*S],[0,1,dy*S]]),(W,W)),s)*shadow,0,1); img=img*(1-q)[...,None]
    img=img*(1-m[...,None])+np.clip(c,0,255)*m[...,None]; al=np.maximum(al,m)
def edge(m,c,k=46): e=np.clip(m-cv2.warpAffine(m,np.float32([[1,0,0],[0,1,2.2*S]]),(W,W)),0,1); return c+e[...,None]*k
def stem(x,i,cut=62): m=poly([(x,H0),(x+w,H0),(x+w,H0+HH-cut),(x,H0+HH)]); put(m,ramp(yy,[(H0,ST[i][0]),(H0+240,ST[i][1]),(H0+HH,ST[i][2])]))
def bowl(x,i,tail):
    CX=x+176; CY=H0+RO; Y1,Y2,Y3=CY-RI,CY+RI,CY+RO; arc=lambda r,a,b:[(CX+r*np.cos(q),CY+r*np.sin(q)) for q in np.linspace(a,b,160)]
    end=[(x+48,Y3)]+bez((x+48,Y3),(x+4,Y3),(x-32,Y3-38),(x-52,Y3-98))+bez((x-52,Y3-98),(x-26,Y2-0+0),(x+6,Y2),(x+48,Y2)) if tail else [(x,Y3),(x,Y2)]
    m=poly([(x,H0),(CX,H0)]+arc(RO,-h,h)+end+[(CX,Y2)]+arc(RI,h,-h)+[(x+62,Y1)]+bez((x+62,Y1),(x+26,Y1),(x,Y1-26),(x,Y1-62)))
    L=CX-x; ar=np.pi*144; t=np.where(xx>CX,L+(np.arctan2(yy-CY,xx-CX)+h)/np.pi*ar,np.where(yy<CY,xx-x,L+ar+(CX-xx))); put(m,edge(m,ramp(t,G[i])),.85)
xs=[OX+52+i*D for i in range(3)]
# K: a sheet folded once at the waist
k=xs[2]; R_=k+w; wy=H0+300; sl=.62   # sl = run over rise of the arm
ax=lambda y:k+262-(y-H0)*sl; th=140
leg=poly([(R_+40,wy-10),(R_+150,wy-150),(k+400,H0+HH-62*1.0),(k+400-0,H0+HH-62),(k+288,H0+HH)]); put(leg,ramp(yy,[(wy-60,'#5E0C05'),(wy+80,'#B5260C'),(H0+HH,'#F0560F')]))
yb=H0+490; arm=poly([(ax(H0),H0),(ax(H0)+th,H0),(ax(yb)+th,yb),(ax(yb),yb)])*(xx>k+30); q=(xx-k)*.6-(yy-H0)*.8; put(arm,edge(arm,ramp(q,[(-260,'#8E1C08'),(-120,'#D8400C'),(40,'#FF8A2A'),(150,'#FFB65A'),(240,'#FF9A34')])),.85,4,12,14)
stem(k,2)
stem(xs[1],1); bowl(xs[1],1,False); stem(xs[0],0); bowl(xs[0],0,True)
out=np.dstack([img[...,::-1],al*255]); out[...,:3]*=al[...,None]; sm=cv2.resize(out,(2400,2400),interpolation=cv2.INTER_AREA); q=np.maximum(sm[...,3:]/255,1e-4); sm[...,:3]/=q; cv2.imwrite('mark_ppk.png',np.clip(sm,0,255).astype(np.uint8))
Y,X=np.where(al>.5); print('bbox',X.min()/S,X.max()/S,Y.min()/S,Y.max()/S)
bg=np.full((1000,1000,3),(8,9,12),np.float32); z=cv2.resize(out,(1000,1000),interpolation=cv2.INTER_AREA); v=bg*(1-z[...,3:]/255)+z[...,:3]; c=np.full((1000,160,3),245,np.float32)
for i,q in enumerate((150,80,40)): c[60+i*200:60+i*200+q,5:5+q]=cv2.resize(v,(q,q),interpolation=cv2.INTER_AREA)
cv2.imwrite('a.png',np.hstack([v,c]))
