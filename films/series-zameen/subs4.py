import json,os
from playwright.sync_api import sync_playwright
from edit4 import *
FD='/home/claude/studio/films/ep-20261203/fonts'; O='/home/claude/b3d/ov4'; os.makedirs(O,exist_ok=True)
FF=''.join(f"@font-face{{font-family:K;font-weight:700;src:url(file://{FD}/kalam-{s}-700-normal.woff2);unicode-range:{u}}}" for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+25CC'),('latin','U+0000-00FF,U+2013-2026')))+"""*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;background:transparent;font-family:K;font-weight:700;position:relative;overflow:hidden}
.fade{position:absolute;left:0;right:0;top:1290px;height:500px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.52) 48%,rgba(0,0,0,0))}
.s{position:absolute;left:60px;right:60px;top:1540px;transform:translateY(-50%);text-align:center;font-size:64px;line-height:86px;color:#fff;-webkit-text-stroke:10px #0a0c10;paint-order:stroke fill}.t{color:#ffcf5a;font-size:44px;line-height:60px}
.h{position:absolute;left:0;right:0;text-align:center;-webkit-text-stroke:16px #06141b;paint-order:stroke fill}
.b{position:absolute;left:44px;top:232px;font-size:40px;line-height:58px;padding:4px 24px;color:#ffd9a0;background:rgba(6,20,27,.62);border:3px solid rgba(255,217,160,.75);border-radius:14px}"""
L=[]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    def shot(n,html,a,z): open(f'{O}/_.html','w').write(f'<meta charset=utf-8><style>{FF}</style>{html}'); g.goto(f'file://{O}/_.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(150); g.screenshot(path=f'{O}/{n}.png',omit_background=True); L.append((n,round(a,2),round(z,2)))
    shot('badge',"<div class=b>भाग 4/5</div>",0,FILM)
    X=sorted(LN,key=lambda l:l['at'])
    for i,l in enumerate(X):
        z=min(l['at']+l['d']+.25, X[i+1]['at']-.02 if i+1<len(X) else END)
        if l['id']=='cta': continue
        shot(l['id'],f"<div class=fade></div><div class=s>{'<div class=t>'+l['lab']+'</div>' if l['lab'] else ''}{l['tx'].replace('|','<br>')}</div>",l['at'],z)
    shot('end',"<div style='position:absolute;inset:0;background:rgba(3,12,17,.45)'></div><div class=h style='top:420px;font-size:76px;line-height:110px;color:#fff'>पापा या माँ?<br>किस पर भरोसा करें?</div><div class=h style='top:760px;font-size:128px;line-height:190px;color:#ffd9a0'>आख़िरी भाग</div><div class=h style='top:985px;font-size:70px;line-height:104px;color:#fff'>देखने के लिए Follow करो<br>@pannapalatkahani</div>",FILM+.12,END)
    b.close()
json.dump(L,open(O+'/list.json','w'))
