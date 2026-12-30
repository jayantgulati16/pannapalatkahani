"""book logo -> finished layouts"""
import base64,math,random
from playwright.sync_api import sync_playwright
H='/home/claude/logo/'; src=open(H+'build.py').read(); i=src.index("# drawn letters"); j=src.index("a_,x1=word("); exec(src[i:j])
import sys; ART=sys.argv[1] if len(sys.argv)>1 else 'b/book.png'
def letters(w,x=0): return word(w,x)
p1,x1=letters('PANNA'); p2,x2=letters('PALAT',x1+36); P1,X1=letters('PANNA'); P2,X2=letters('PALAT')
DEF='''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6CF"/><stop offset=".30" stop-color="#FFD257"/><stop offset=".50" stop-color="#FFA51E"/><stop offset=".53" stop-color="#E8720C"/><stop offset=".80" stop-color="#FFB52E"/><stop offset="1" stop-color="#FFE79A"/></linearGradient>
<linearGradient id="e" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8E2208"/><stop offset="1" stop-color="#3C0A03"/></linearGradient></defs>'''
def title(paths,W,arc=0,id=''):   # gold face, thick dark-red body, black rim
    G=lambda dy,extra:f'<g transform="translate(0,{dy})" {extra}>{paths}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-14 -14 {W+28:.0f} 142" style="display:block;width:100%;overflow:visible">{DEF}<g style="filter:drop-shadow(0 6px 10px rgba(0,0,0,.85))">{G(13,"fill=#0a0304 stroke=#0a0304 stroke-width=17 stroke-linejoin=round".replace("=","=\"",1).replace(" stroke=","\" stroke=\"",1).replace(" stroke-width=","\" stroke-width=\"",1).replace(" stroke-linejoin=","\" stroke-linejoin=\"",1)+"\"")}{G(0,"fill=\"#0a0304\" stroke=\"#0a0304\" stroke-width=\"17\" stroke-linejoin=\"round\"")}</g>'+''.join(G(k,'fill="url(#e)" stroke="url(#e)" stroke-width="4" stroke-linejoin="round"') for k in range(12,0,-1))+G(0,'fill="url(#g)" stroke="#FFF3C4" stroke-width="1.6" stroke-linejoin="round"')+'</svg>'
u=lambda p:'data:image/png;base64,'+base64.b64encode(open(H+p,'rb').read()).decode(); A=u(ART)
random.seed(5)
def sparks(w,h,n,cx,cy,sp): 
    o=''
    for _ in range(n):
        a=random.gauss(-math.pi/2,.9); d=random.random()**.6*sp; x=cx+math.cos(a)*d*.95; y=cy+math.sin(a)*d; r=random.choice([1.2,1.6,2.2,3.2,4.6])*w/1080; o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#FFC24A" opacity="{random.uniform(.35,1):.2f}"/>'
    return f'<svg width="{w}" height="{h}" style="position:absolute;inset:0;filter:drop-shadow(0 0 {6*w/1080}px #FF8A1C) drop-shadow(0 0 {14*w/1080}px #FF6A00)">{o}</svg>'
def rays(w,h,cx,cy,L,op=.5): return f'<div style="position:absolute;left:{cx-L}px;top:{cy-L}px;width:{2*L}px;height:{2*L}px;opacity:{op};background:repeating-conic-gradient(from 3deg,rgba(255,170,60,.30) 0 3deg,rgba(255,150,40,0) 6deg 11deg,rgba(255,190,90,.20) 14deg 15deg,rgba(255,150,40,0) 19deg 24deg);-webkit-mask:radial-gradient(closest-side,#000 10%,rgba(0,0,0,.45) 45%,transparent 100%);mix-blend-mode:screen"></div>'
def rib(w,fs): return f'<div style="position:relative;width:{w}px;margin:0 auto;height:{fs*1.62}px"><div style="position:absolute;inset:0;background:linear-gradient(#E8381B,#B31608 55%,#8A0F06);clip-path:polygon(0 0,100% 0,{100-fs*.62/w*100}% 50%,100% 100%,0 100%,{fs*.62/w*100}% 50%)"></div><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 {fs}px Montserrat;letter-spacing:{fs*.44}px;padding-left:{fs*.44}px;color:#FFF4DA;text-shadow:0 {fs*.05}px 0 #5c0a04">KAHANI</div></div>'
def art(x,y,w): return f'<img src="{A}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;filter:contrast(1.06) saturate(1.22) drop-shadow(0 {w*.018}px {w*.03}px rgba(0,0,0,.8))">'
def bg(cx,cy,r): return f'<div style="position:absolute;inset:0;background:radial-gradient(circle {r}px at {cx}px {cy}px,#7A2A08 0,#3D1208 26%,#170A14 58%,#07060F 100%)"></div>'
def body(w,h,inner,back=''): return f'<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:transparent}}</style>{back}{inner}'
T1=lambda x,y,w:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px">{title(p1+p2,x2)}</div>'
T2=lambda x,y,w:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px">{title(P1,X1)}<div style="margin-top:{w*.02}px">{title(P2,X2)}</div></div>'
R_=lambda x,y,w,fs:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;filter:drop-shadow(0 {fs*.14}px {fs*.2}px rgba(0,0,0,.75))">{rib(w,fs)}</div>'
J={'Panna_Palat_Kitaab_Logo':(1080,1080,rays(1080,1080,540,470,760)+art(60,-46,960)+T1(38,800,1004)+R_(330,946,420,52)+sparks(1080,1080,70,540,640,640),bg(540,430,860)),
'Panna_Palat_Kitaab_DP':(1080,1080,rays(1080,1080,540,480,760)+art(92,-22,896)+T1(134,782,812)+R_(362,908,356,44)+sparks(1080,1080,55,540,620,560),bg(540,450,800)),
'Panna_Palat_Kitaab_Banner':(1920,1080,rays(1920,1080,560,560,1000)+art(40,40,1010)+T2(1060,240,740)+R_(1190,700,480,60)+sparks(1920,1080,90,560,700,760),bg(560,520,1300)),
'Panna_Palat_Kitaab_Vertical':(1080,1920,rays(1080,1920,540,820,1100)+art(20,260,1040)+T2(180,1180,720)+R_(310,1640,460,58)+sparks(1080,1920,90,540,1000,860),bg(540,760,1250)),
'Panna_Palat_Kitaab_Transparent':(1080,1080,art(60,-46,960)+T1(38,800,1004)+R_(330,946,420,52),'')}
if __name__=='__main__':
    import cv2,numpy as np
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n,(w,h,inn,back) in J.items(): open(H+'_b.html','w').write(body(w,h,inn,back)); g=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=2); g.goto('file://'+H+'_b.html'); g.wait_for_timeout(500); g.screenshot(path=H+n+'.png',omit_background=True); g.close()
        b.close()
    r=lambda n,s:cv2.resize(cv2.imread(H+n+'.png'),s,interpolation=cv2.INTER_AREA); d=r('Panna_Palat_Kitaab_DP',(800,800)); m=np.zeros((800,800),np.uint8); cv2.circle(m,(400,400),400,255,-1); d[m==0]=245; c=np.full((800,150,3),245,np.uint8)
    for k,q in enumerate((130,64,40)): c[60+k*180:60+k*180+q,8:8+q]=cv2.resize(d,(q,q),interpolation=cv2.INTER_AREA)
    cv2.imwrite(H+'a.png',np.hstack([r('Panna_Palat_Kitaab_Logo',(800,800)),d,c])); cv2.imwrite(H+'a2.png',np.hstack([r('Panna_Palat_Kitaab_Banner',(1422,800)),r('Panna_Palat_Kitaab_Vertical',(450,800))]))
