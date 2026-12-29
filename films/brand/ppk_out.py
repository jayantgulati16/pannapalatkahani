src=open('build.py').read(); i=src.index("# drawn letters"); j=src.index("J={"); import cv2,numpy as np
from playwright.sync_api import sync_playwright
exec(src[i:j]); BG='background:radial-gradient(circle at 50% 46%,#241410 0,#0E0908 52%,#060404 100%)'
im=lambda m:f'<img src="mark_ppk.png" style="width:{m}px;flex:none;transform:translateX({m*.0095}px)">'
st=lambda m,wm,k,ls:f'<div style="text-align:center"><div style="display:flex;justify-content:center;margin:-{m*.21}px 0 -{m*.17}px">{im(m)}</div><div style="width:{wm}px;margin:0 auto">{WM}</div><div class="k" style="font-size:{k}px;letter-spacing:{ls}px;padding-left:{ls}px;margin-top:{k*.85}px;line-height:1">KAHANI</div></div>'
J={'PPK_DP':(1080,1080,im(970),1),'PPK_Logo':(1920,1080,st(900,640,38,26),1),'PPK_Logo_Vertical':(1080,1920,st(1080,760,46,30),1),'PPK_Transparent':(1600,1100,im(1600),0)}
H='/home/claude/logo/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(w,h_,body,bg) in J.items():
        open(H+'_p.html','w').write('<!doctype html><meta charset=utf-8>'+page(w,h_,body,BG if bg else 'background:transparent')); g=b.new_page(viewport=dict(width=w,height=h_),device_scale_factor=2 if bg else 1.5); g.goto('file://'+H+'_p.html'); g.wait_for_timeout(300); g.screenshot(path=H+n+'.png',omit_background=not bg); g.close()
    b.close()
r=lambda n,s:cv2.resize(cv2.imread(H+n+'.png'),s,interpolation=cv2.INTER_AREA); d=r('PPK_DP',(700,700)); m=np.zeros((700,700),np.uint8); cv2.circle(m,(350,350),350,255,-1); d[m==0]=245; c=np.full((700,120,3),245,np.uint8)
for i,q in enumerate((100,56,36)): z=cv2.resize(d,(q,q),interpolation=cv2.INTER_AREA); c[40+i*140:40+i*140+q,10:10+q]=z
cv2.imwrite(H+'a.png',np.hstack([d,c,r('PPK_Logo',(1244,700)),r('PPK_Logo_Vertical',(394,700))]))
