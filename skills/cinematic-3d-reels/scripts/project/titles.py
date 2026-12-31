"""title, badge and end card as transparent PNGs (Hindi shaped by the browser). python3 titles.py"""
import os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); O=H+'/out'; os.makedirs(O,exist_ok=True)
TITLE='पहली कहानी'; BADGE='Part 1'; END=['आगे क्या हुआ?','Part 2','देखने के लिए Follow करो']
FF=''.join(f"@font-face{{font-family:K;font-weight:700;src:url(file://{H}/fonts/kalam-{s}-700-normal.woff2);unicode-range:{u}}}" for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+25CC'),('latin','U+0000-00FF,U+2013-2026')))
CSS=FF+"*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;background:transparent;font-family:K;font-weight:700;position:relative;overflow:hidden}.b{position:absolute;left:44px;top:232px;font-size:42px;line-height:58px;padding:4px 26px;color:#ffd9a0;background:rgba(6,14,24,.62);border:3px solid rgba(255,217,160,.75);border-radius:14px}.h{position:absolute;left:0;right:0;text-align:center;color:#fff;-webkit-text-stroke:16px #060b14;paint-order:stroke fill}"
P={'title':f"<div class=h style='top:520px;font-size:150px;line-height:190px;color:#ffd9a0'>{TITLE}</div>",'badge':f'<div class=b>{BADGE}</div>','end':f"<div style='position:absolute;inset:0;background:rgba(3,7,14,.5)'></div><div class=h style='top:430px;font-size:84px;line-height:120px'>{END[0]}</div><div class=h style='top:700px;font-size:190px;line-height:240px;color:#ffd9a0'>{END[1]}</div><div class=h style='top:985px;font-size:70px;line-height:104px'>{END[2]}</div>"}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for n,h in P.items(): open(O+'/_.html','w').write(f'<meta charset=utf-8><style>{CSS}</style>{h}'); g.goto(f'file://{O}/_.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=f'{O}/{n}.png',omit_background=True)
    b.close()
