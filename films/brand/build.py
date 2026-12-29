"""Panna Palat logo: one page turns over and becomes a P. mark.png (transparent, 2400 px), then the layouts."""
import numpy as np, cv2
from playwright.sync_api import sync_playwright
S=4; W=1000*S; yy,xx=np.mgrid[0:W,0:W].astype(np.float32)/S
def ramp(t,stops):
    p=[a for a,_ in stops]; c=np.array([[int(h[i:i+2],16) for i in(1,3,5)] for _,h in stops],np.float32); return np.stack([np.interp(t,p,c[:,i]) for i in range(3)],-1).astype(np.float32)
def poly(pts):
    m=np.zeros((W,W),np.uint8); cv2.fillPoly(m,[np.round(np.array(pts)*S*16).astype(np.int32)],255,cv2.LINE_AA,4); return m.astype(np.float32)/255
def bez(p0,p1,p2,p3,n=60): t=np.linspace(0,1,n)[:,None]; p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3)); return ((1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3).tolist()
bl=lambda m,s:cv2.GaussianBlur(m,(0,0),s*S)
CX,CY=566,389; RI,RO=68,213; Y0,Y1,Y2,Y3=CY-RO,CY-RI,CY+RI,CY+RO; X0,X1=300,446
arc=lambda r,a,b,n=160:[(CX+r*np.cos(q),CY+r*np.sin(q)) for q in np.linspace(a,b,n)]; h=np.pi/2
band=[(X0,Y0),(CX,Y0)]+arc(RO,-h,h)+[(352,Y3)]+bez((352,Y3),(300,Y3),(256,560),(232,492))+bez((232,492),(262,468),(300,Y2),(350,Y2))+[(CX,Y2)]+arc(RI,h,-h)+[(372,Y1)]+bez((372,Y1),(330,Y1),(X0,Y1-32),(X0,Y1-76))
band=poly(band); stem=poly([(X0,Y0+4),(X1,Y0+4),(X1,748),(X0,828)])
# length along the sheet: top arm, the turn, lower arm
L=CX-X0; ar=np.pi*141; ang=np.arctan2(yy-CY,xx-CX)
t=np.where(xx>CX,L+(ang+h)/np.pi*ar,np.where(yy<CY,xx-X0,L+ar+(CX-xx)))
col=ramp(t,[(0,'#F08A1A'),(70,'#FFC04D'),(190,'#FFE39A'),(300,'#FFB63A'),(430,'#F07A14'),(545,'#B8300A'),(640,'#DE560C'),(760,'#FF9E26'),(900,'#FFCB5E'),(1010,'#FFE9B4'),(1060,'#FFF6DC')])
r=np.where(xx>CX,np.hypot(xx-CX,yy-CY),np.abs(yy-CY)); v=(r-RI)/(RO-RI); col=col*(1+.10*(v-.5))[...,None]   # outer edge a touch lighter
sc=ramp(yy,[(Y0,'#5E0B06'),(Y1,'#7E1207'),(Y1+70,'#B9260A'),(Y2,'#8E1507'),(Y3+20,'#A81D08'),(700,'#D53A0C'),(828,'#EE5A12')])*(1+.10*(xx-X0)/(X1-X0)-.05)[...,None]
M=np.float32([[1,0,6*S],[0,1,26*S]]); sh=np.clip(bl(cv2.warpAffine(band,M,(W,W)),20)*.95,0,1); sc=sc*(1-.80*sh)[...,None]
# the turning arm throws a soft shadow on nothing else; thin light on the paper edge
ed=np.clip(band-cv2.warpAffine(band,np.float32([[1,0,0],[0,1,2.2*S]]),(W,W)),0,1); col=col+ed[...,None]*46
rgb=sc*(1-band[...,None])+np.clip(col,0,255)*band[...,None]; a=np.maximum(band,stem)
out=np.dstack([np.clip(rgb,0,255)[...,::-1],a*255]).astype(np.uint8); pre=out.astype(np.float32); pre[...,:3]*=a[...,None]; sm=cv2.resize(pre,(2400,2400),interpolation=cv2.INTER_AREA); al=np.maximum(sm[...,3:]/255,1e-4); sm[...,:3]/=al; cv2.imwrite('mark.png',np.clip(sm,0,255).astype(np.uint8))
# drawn letters: cap height 100, stroke 21, every foot cut on the slant of the page
s=21
def P_(x): return f'<path fill-rule="evenodd" d="M{x} 0H{x+42}A31.500 31.500 0 0 1 {x+42} 63H{x+s}V89L{x} 100ZM{x+s} {s-1}V{63-s+1}H{x+41}A10.500 10.500 0 0 0 {x+41} {s-1}Z"/>',73.5
def A_(x): return f'<path d="M{x} 100L{x+35} 0H{x+57}L{x+92} 100H{x+69.5}L{x+46} 27L{x+22.5} 100Z"/>',92
def N_(x): return f'<path d="M{x} 0H{x+22}L{x+59} 62V0H{x+80}V100H{x+59}L{x+s} 37V100H{x}Z"/>',80
def L_(x): return f'<path d="M{x} 0H{x+s}V80H{x+62}L{x+56} 100H{x}Z"/>',60
def T_(x): return f'<path d="M{x} 0H{x+76}V20H{x+48.5}V100H{x+27.5}V20H{x}Z"/>',76
F=dict(P=P_,A=A_,N=N_,L=L_,T=T_); K={'PA':-4,'AL':8,'LA':8,'AT':-4,'AN':11,'NA':11,'NN':16}
def word(w,x=0):
    o=''
    for i,c in enumerate(w): d,ad=F[c](x); o+=d; x+=ad+K.get(w[i:i+2],14)*(i<len(w)-1)
    return o,x
a_,x1=word('PANNA'); b_,x2=word('PALAT',x1+40); WM=f'<svg class="wm" xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 {x2+2:.1f} 102">{a_+b_}</svg>'
BG='background:radial-gradient(circle at 50% 44%,#241410 0,#0E0908 52%,#060404 100%)'
def page(w,h,body,bg=BG): return f'<style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;{bg};display:flex;align-items:center;justify-content:center;font-family:Montserrat}}.wm{{display:block;fill:#FFF6E6}}.k{{color:#FFB13A;font-weight:700}}</style>{body}'
def lock(m,wm,k,ls): return f'<div style="display:flex;align-items:center;gap:{m*.02}px"><img src="mark.png" style="width:{m}px;margin:-{m*.12}px -{m*.10}px -{m*.12}px -{m*.20}px"><div><div style="width:{wm}px">{WM}</div><div class="k" style="font-size:{k}px;letter-spacing:{ls}px;margin-top:{k*.75}px;line-height:1">KAHANI</div></div></div>'
def stack(m,wm,k,ls): return f'<div style="text-align:center"><img src="mark.png" style="width:{m}px;margin:-{m*.14}px 0 -{m*.10}px {m*.0}px"><div style="width:{wm}px;margin:0 auto">{WM}</div><div class="k" style="font-size:{k}px;letter-spacing:{ls}px;padding-left:{ls}px;margin-top:{k*.85}px;line-height:1">KAHANI</div></div>'
J={'Panna_Palat_DP':(1080,1080,'<img src="mark.png" style="width:1130px;flex:none">',1),
'Panna_Palat_Logo':(1920,1080,lock(620,1060,58,34),1),
'Panna_Palat_Logo_Vertical':(1080,1920,stack(760,820,50,30),1),
'Panna_Palat_Logo_Transparent':(1920,620,lock(620,1060,58,34),0)}
if __name__=='__main__':
    import os; H='/home/claude/logo/'
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n,(w,h_,body,bg) in J.items():
            open(H+'_p.html','w').write('<!doctype html><meta charset=utf-8>'+page(w,h_,body,BG if bg else 'background:transparent')); g=b.new_page(viewport=dict(width=w,height=h_),device_scale_factor=2); g.goto('file://'+H+'_p.html'); g.wait_for_timeout(300); g.screenshot(path=H+n+'.png',omit_background=not bg); g.close()
        b.close()
    r=lambda n,s:cv2.resize(cv2.imread(H+n+'.png'),s,interpolation=cv2.INTER_AREA); d=r('Panna_Palat_DP',(700,700)); c=np.full((700,120,3),245,np.uint8)
    for i,q in enumerate((100,56,36)):
        z=r('Panna_Palat_DP',(q,q)); m=np.zeros((q,q),np.uint8); cv2.circle(m,(q//2,q//2),q//2,255,-1); y=40+i*140; c[y:y+q,10:10+q][m>0]=z[m>0]
    cv2.imwrite(H+'a.png',np.hstack([d,c,r('Panna_Palat_Logo',(1244,700)),r('Panna_Palat_Logo_Vertical',(394,700))]))
