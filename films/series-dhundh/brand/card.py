import base64
from playwright.sync_api import sync_playwright
B='/home/claude/h3d/brand/'; u=lambda p:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
FF="@font-face{font-family:R;src:url('file:///usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf');font-weight:100 900;font-stretch:75% 100%}*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:transparent;font-family:R;font-weight:900;overflow:hidden;position:relative}.o{position:absolute;left:0;right:0;text-align:center}"
ML=lambda top,sz,ls:f"<div class=o style='top:{top}px;font-size:{sz}px;line-height:1;letter-spacing:{ls}px;padding-left:{ls}px;color:#fff3e2;text-shadow:0 0 26px rgba(255,110,30,.75),0 5px 0 #2a0f06,0 8px 18px #000'>MILESTONE</div>"
pages={'title':(f"<div style='position:absolute;left:-100px;right:-100px;top:250px;height:1000px;background:radial-gradient(closest-side,rgba(4,7,14,.72),rgba(4,7,14,0))'></div>{ML(470,104,26)}<img src='{u(B+'44.png')}' style='position:absolute;left:90px;top:490px;width:900px'>",True),
'thumb':(f"<img src='{u('/home/claude/h3d/th/13/0099.png')}' style='position:absolute;width:1190px;left:-30px;top:-190px;filter:contrast(1.10) saturate(1.18) brightness(1.30)'><div style='position:absolute;inset:0;background:linear-gradient(rgba(3,6,12,.60),rgba(3,6,12,0) 26%,rgba(3,6,12,0) 56%,rgba(3,6,12,.90) 80%)'></div>{ML(150,92,22)}<img src='{u(B+'44.png')}' style='position:absolute;left:225px;top:150px;width:630px'><div class=o style='top:1330px;font-size:200px;line-height:1;white-space:nowrap;letter-spacing:-4px;color:#ffd21f;-webkit-text-stroke:26px #0a0608;paint-order:stroke fill'>ANDAR <span style='color:#ff3b28'>SE?</span></div><div class=o style='top:1555px'><span style='background:#e3231b;color:#fff;font-size:76px;border-radius:18px;padding:8px 40px'>PART 1</span></div>",False)}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for n,(h,t) in pages.items():
        open(B+n+'.html','w').write(f'<meta charset=utf-8><style>{FF}</style>{h}'); g.goto(f'file://{B}{n}.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(400)
        g.screenshot(path=B+n+'.png',omit_background=True) if t else g.screenshot(path='/home/claude/outputs/Milestone44_Thumbnail_Part_1.jpg',type='jpeg',quality=92)
    b.close()
