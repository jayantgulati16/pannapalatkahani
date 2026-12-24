# subtitle + end-card overlays (transparent PNG 1080x1920) -> ov/*.png, ov/list.json
import wave,json,os
from playwright.sync_api import sync_playwright
from lines import T as LINES,END
E=os.path.dirname(os.path.abspath(__file__)); FD=os.path.realpath(E)+'/../baarish-wali-chitthi/fonts'; os.makedirs(E+'/ov',exist_ok=True)
FF=f"""@font-face{{font-family:K;font-weight:700;src:url(file://{FD}/kalam-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+200C-200D}}@font-face{{font-family:K;font-weight:700;src:url(file://{FD}/kalam-latin-700-normal.woff2)}}*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1920px;background:transparent;font-family:K;font-weight:700;position:relative;overflow:hidden}}
.fade{{position:absolute;left:0;right:0;top:1330px;height:470px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.50) 45%,rgba(0,0,0,0))}}
.s{{position:absolute;left:60px;right:60px;top:1560px;transform:translateY(-50%);text-align:center;font-size:62px;line-height:84px;color:#fff;-webkit-text-stroke:10px #0a0c10;paint-order:stroke fill}} .t{{color:#ffcf5a;font-size:44px;line-height:60px}}
.h{{position:absolute;left:0;right:0;text-align:center;-webkit-text-stroke:14px #14060a;paint-order:stroke fill}}"""
L=[]
def dur(i,c):
    w=wave.open(f'{E}/voice/{i}.wav'); return c or w.getnframes()/w.getframerate()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    def shot(n,html): open(f'/tmp/_{n}.html','w').write(f'<meta charset=utf-8><style>{FF}</style>{html}'); g.goto(f'file:///tmp/_{n}.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=f'{E}/ov/{n}.png',omit_background=True)
    for i,t0,c,sp,tx in LINES:
        x=tx.replace('|','<br>'); t1=t0+dur(i,c)+.15
        if i in('n10','cta'): x=x
        shot(i,f"<div class=fade></div><div class=s>{f'<div class=t>{sp}</div>' if sp else ''}{x}</div>"); L.append((i,round(t0,2),round(min(t1,END),2)))
    shot('title',"<div class=h style='top:330px;font-size:120px;line-height:150px;color:#ffcf5a'>खरमास की बारात</div>"); L.append(('title',6.5,8.8))
    shot('end',"<div class=h style='top:210px;font-size:104px;line-height:130px;color:#ffcf5a'>अगला पन्ना जल्द</div><div class=h style='top:350px;font-size:58px;line-height:80px;color:#fff'>Subscribe &amp; Follow करो<br>@pannapalatkahani</div>"); L.append(('end',84.4,END))
    b.close()
json.dump(L,open(E+'/ov/list.json','w'))
