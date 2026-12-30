"""premium layouts of the heart-book mark. python3 lux.py <mark.png> <orb x> <orb y> <orb r/width>"""
import base64,sys
from playwright.sync_api import sync_playwright
H='/home/claude/logo/'; src=open(H+'build.py').read(); i=src.index("# drawn letters"); j=src.index("a_,x1=word("); exec(src[i:j])
ART,OX,OY,OR=sys.argv[1],*map(float,sys.argv[2:5]); A='data:image/png;base64,'+base64.b64encode(open(H+ART,'rb').read()).decode(); ASP=.7333
p1,x1=word('PANNA'); p2,x2=word('PALAT',x1+42); P1,X1=word('PANNA'); P2,X2=word('PALAT'); K0=dict(K); G_=(X1-X2)/4; [K.__setitem__(a,K0.get(a,14)+G_) for a in('PA','AL','LA','AT')]; P2,X2=word('PALAT'); K.clear(); K.update(K0)
DEF='''<defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".47" stop-color="#F3E7D6"/><stop offset=".50" stop-color="#C9AE8C"/><stop offset=".78" stop-color="#EBD8BD"/><stop offset="1" stop-color="#FFF6E8"/></linearGradient>
<linearGradient id="h" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF1F3A" stop-opacity=".62"/><stop offset=".30" stop-color="#FF3D6E" stop-opacity="0"/><stop offset=".70" stop-color="#5A7CFF" stop-opacity="0"/><stop offset="1" stop-color="#1F8BFF" stop-opacity=".62"/></linearGradient>
<linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'''
NID=[0]
def nm(paths,W): NID[0]+=1; k=NID[0]; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 {W+4:.1f} 106" style="display:block;width:100%;overflow:visible">{DEF}<g transform="translate(0,2.6)" fill="#3a2a1e">{paths}</g><g transform="translate(0,1.3)" fill="#7d6247">{paths}</g><svg x="0" y="0" width="{W}" height="100" viewBox="0 0 {W} 100" overflow="visible"><mask id="m{k}"><g fill="#fff">{paths}</g></mask><rect width="{W}" height="100" fill="url(#v)" mask="url(#m{k})"/><rect width="{W}" height="100" fill="url(#h)" mask="url(#m{k})" style="mix-blend-mode:multiply"/></svg><g fill="none" stroke="#fff" stroke-opacity=".75" stroke-width=".7">{paths}</g></svg>'
def kah(fs,line=1): l=f'<span style="flex:1;height:{max(1,fs*.045):.1f}px;background:linear-gradient(90deg,transparent,#E2B878)"></span>'; r=l.replace('90deg','270deg'); return f'<div style="display:flex;align-items:center;gap:{fs*.9}px;font:600 {fs}px Montserrat;line-height:1;letter-spacing:{fs*.62}px;color:#E9C48C">{l if line else ""}<span style="padding-left:{fs*.62}px;background:linear-gradient(#FFF0D2,#D9A55C 60%,#F6D9A4);-webkit-background-clip:text;color:transparent">KAHANI</span>{r if line else ""}</div>'
def tag(fs): return f'<div style="font:500 {fs}px Montserrat;letter-spacing:{fs*.34}px;color:#b9b2ad;text-align:center;padding-left:{fs*.34}px;white-space:nowrap"><span style="color:#ff5468">HORROR</span> &nbsp;·&nbsp; <span style="color:#5fb0ff">SCI-FI</span> &nbsp;·&nbsp; <span style="color:#ff86b4">LOVE</span></div>'
def mark(x,y,w,refl=0):
    cx,cy,r=x+OX*w,y+OY*w*ASP,OR*w; g=lambda k,c,o:f'<div style="position:absolute;left:{cx-r*k}px;top:{cy-r*k}px;width:{2*r*k}px;height:{2*r*k}px;border-radius:50%;background:radial-gradient(closest-side,{c});opacity:{o}"></div>'
    o=g(3.6,'rgba(255,70,60,.55) 0,rgba(255,40,70,.20) 45%,transparent',1)+g(1.75,'#FFE9C8 57%,rgba(255,170,80,.95) 61%,rgba(255,110,50,.45) 74%,transparent',1)
    o+=f'<img src="{A}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;filter:contrast(1.05) saturate(1.12) brightness(1.08)">'
    if refl: yb=y+w*ASP*refl; o+=f'<div style="position:absolute;left:{x}px;top:{yb}px;width:{w}px;height:{w*.16}px;overflow:hidden;opacity:.28;-webkit-mask:linear-gradient(#000,transparent)"><img src="{A}" style="position:absolute;left:0;bottom:auto;top:{-w*ASP*(1-refl)}px;width:{w}px;transform:scaleY(-1);filter:blur({w*.003}px)"></div>'
    return o
def bg(cx,cy,r): return f'<div style="position:absolute;inset:0;background:radial-gradient(circle {r*.9}px at {cx-r*.42}px {cy}px,rgba(120,8,26,.42),transparent 70%),radial-gradient(circle {r*.9}px at {cx+r*.42}px {cy}px,rgba(10,50,140,.42),transparent 70%),#050507"></div><div style="position:absolute;inset:0;background:radial-gradient(circle {r*1.5}px at {cx}px {cy}px,transparent 40%,rgba(0,0,0,.65))"></div>'
box=lambda x,y,w,h:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px">{h}</div>'
J={'Panna_Palat_Premium_Logo':(1080,1080,mark(130,70,820)+box(110,730,860,nm(p1+p2,x2))+box(200,884,680,kah(46)),bg(540,430,620)),
'Panna_Palat_Premium_DP':(1080,1080,mark(20,125,1040),bg(540,520,700)),
'Panna_Palat_Premium_Banner':(1920,1080,mark(90,210,860)+box(1040,300,760,nm(P1,X1))+box(1040,495,760,nm(P2,X2))+box(1040,722,760,kah(54))+box(1040,836,760,tag(26)),bg(560,520,900)),
'Panna_Palat_Premium_Vertical':(1080,1920,mark(60,360,960)+box(170,1130,740,nm(P1,X1))+box(170,1325,740,nm(P2,X2))+box(170,1548,740,kah(54))+box(170,1662,740,tag(26)),bg(540,740,900)),
'Panna_Palat_Premium_Transparent':(1080,1080,mark(130,70,820)+box(110,730,860,nm(p1+p2,x2))+box(200,884,680,kah(46)),'')}
if __name__=='__main__':
    import cv2,numpy as np
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n,(w,h,inn,back) in J.items(): open(H+'_l.html','w').write(f'<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:transparent}}</style>{back}{inn}'); g=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=2); g.goto('file://'+H+'_l.html'); g.wait_for_timeout(500); g.screenshot(path=H+n+'.png',omit_background=True); g.close()
        b.close()
    r=lambda n,s:cv2.resize(cv2.imread(H+n+'.png'),s,interpolation=cv2.INTER_AREA); d=r('Panna_Palat_Premium_DP',(800,800)); m=np.zeros((800,800),np.uint8); cv2.circle(m,(400,400),400,255,-1); d[m==0]=245; c=np.full((800,150,3),245,np.uint8)
    for k,q in enumerate((130,64,40)): c[60+k*180:60+k*180+q,8:8+q]=cv2.resize(d,(q,q),interpolation=cv2.INTER_AREA)
    cv2.imwrite(H+'a.png',np.hstack([r('Panna_Palat_Premium_Logo',(800,800)),d,c])); cv2.imwrite(H+'a2.png',np.hstack([r('Panna_Palat_Premium_Banner',(1422,800)),r('Panna_Palat_Premium_Vertical',(450,800))]))
