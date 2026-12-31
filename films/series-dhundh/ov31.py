import os
from playwright.sync_api import sync_playwright
FD='/home/claude/studio/films/ep-20261203/fonts'; O='/home/claude/h3d/ov31'; os.makedirs(O,exist_ok=True)
FF=''.join(f"@font-face{{font-family:K;font-weight:700;src:url(file://{FD}/kalam-{s}-700-normal.woff2);unicode-range:{u}}}" for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+25CC'),('latin','U+0000-00FF,U+2013-2026')))+"""*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;background:transparent;font-family:K;font-weight:700;position:relative;overflow:hidden}
.b{position:absolute;left:44px;top:232px;font-size:42px;line-height:58px;padding:4px 26px;color:#ffd9a0;background:rgba(6,14,24,.62);border:3px solid rgba(255,217,160,.75);border-radius:14px}.h{position:absolute;left:0;right:0;text-align:center;-webkit-text-stroke:16px #060b14;paint-order:stroke fill}"""
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for n,h in(('badge',"<div class=b>Part 3</div>"),('end',"<div style='position:absolute;inset:0;background:rgba(3,7,14,.50)'></div><div class=h style='top:430px;font-size:84px;line-height:120px;color:#fff'>अंदर कौन लिख रहा है?</div><div class=h style='top:700px;font-size:190px;line-height:240px;color:#ffd9a0'>Part 4</div><div class=h style='top:985px;font-size:70px;line-height:104px;color:#fff'>देखने के लिए Follow करो<br>@pannapalatkahani</div>")):
        open(f'{O}/_.html','w').write(f'<meta charset=utf-8><style>{FF}</style>{h}'); g.goto(f'file://{O}/_.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=f'{O}/{n}.png',omit_background=True)
    b.close()
