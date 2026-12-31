"""thumbnail Part 2: his grin over the yard, the chair that is not empty"""
import cv2,numpy as np,base64
from playwright.sync_api import sync_playwright
B='/home/claude/h3d/brand/'; a=cv2.imread('/home/claude/h3d/f2/14b/0088.png').astype(np.float32); k=cv2.imread('/home/claude/h3d/f2/08/0082.png').astype(np.float32); W,H=1080,1920
s=1.15; a=cv2.warpAffine(a,np.float32([[s,0,0],[0,s,55]]),(W,H),borderMode=cv2.BORDER_REPLICATE); a=np.clip(a*np.array([1.15,1.18,1.25]),0,255)
z=1.30; cx,cy=560,1000; k=cv2.warpAffine(k,np.float32([[z,0,560-z*cx],[0,z,560-z*cy]]),(W,H),borderMode=cv2.BORDER_REPLICATE); k=np.clip((k-14)*1.18,0,255)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip(1.25-np.hypot((X-560)/430,(Y-560)/420),0,1); m=np.clip(m*2.2,0,1)*np.clip((860-Y)/110,0,1); m=cv2.GaussianBlur(m,(0,0),22)[...,None]; I=a*(1-m)+k*m; cv2.imwrite(B+'_t2.png',np.clip(I,0,255).astype(np.uint8))
u=lambda p:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
src=open(B+'card.py').read(); FF=src[src.index('FF="')+4:]; FF=FF[:FF.index('"\n')]
ML=lambda top,sz,ls:f"<div class=o style='top:{top}px;font-size:{sz}px;line-height:1;letter-spacing:{ls}px;padding-left:{ls}px;color:#fff3e2;text-shadow:0 0 26px rgba(255,110,30,.75),0 5px 0 #2a0f06,0 8px 18px #000'>MILESTONE</div>"
h=f"<img src='{u(B+'_t2.png')}' style='position:absolute;inset:0;width:1080px;filter:contrast(1.07) saturate(1.08)'><div style='position:absolute;inset:0;background:linear-gradient(rgba(3,6,12,.70),rgba(3,6,12,0) 24%,rgba(3,6,12,0) 70%,rgba(3,6,12,.92) 84%)'></div>{ML(66,64,15)}<img src='{u(B+'44.png')}' style='position:absolute;left:375px;top:98px;width:330px'><div class=o style='top:1535px;font-size:150px;line-height:1;letter-spacing:-4px;color:#ffd21f;-webkit-text-stroke:26px #0a0608;paint-order:stroke fill;white-space:nowrap'>KHAALI <span style='color:#ff3b28'>KURSI</span></div><div class=o style='top:1705px'><span style='background:#e3231b;color:#fff;font-size:70px;border-radius:18px;padding:8px 40px'>PART 2</span></div>"
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920}); open(B+'t2.html','w').write(f'<meta charset=utf-8><style>{FF}</style>{h}'); g.goto(f'file://{B}t2.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(400); g.screenshot(path='/home/claude/outputs/Milestone44_Thumbnail_Part_2.jpg',type='jpeg',quality=92); b.close()
