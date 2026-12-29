import re
src=open('/home/claude/h3d/brand/card.py').read(); exec(src[:src.index("pages={")])
G="<div style='position:absolute;left:-150px;right:-150px;top:{t}px;height:{h}px;background:radial-gradient(closest-side,rgba(4,7,14,.80),rgba(4,7,14,0))'></div>"
P={'t1':G.format(t=560,h=700)+"<div class=o style='top:800px;font-size:190px;line-height:1;letter-spacing:4px;white-space:nowrap;color:#fff3e2;text-shadow:0 0 40px rgba(255,90,20,.95),0 6px 0 #2a0f06,0 10px 24px #000'>BE READY</div>",
't2':"<div style='position:absolute;inset:0;background:rgba(3,6,12,.35)'></div>"+G.format(t=240,h=1400)+"<div class=o style='top:352px'><span style='font-size:58px;letter-spacing:14px;color:#ffb066;text-shadow:0 3px 10px #000'>NEW SERIES</span></div>"+ML(452,104,26)+f"<img src='{u(B+'44.png')}' style='position:absolute;left:90px;top:472px;width:900px'><div class=o style='top:1130px;font-size:220px;line-height:1;letter-spacing:-2px;color:#ffd21f;-webkit-text-stroke:24px #0a0608;paint-order:stroke fill'>31 DEC</div>"}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for n,h in P.items(): open(B+n+'.html','w').write(f'<meta charset=utf-8><style>{FF}</style>{h}'); g.goto(f'file://{B}{n}.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(400); g.screenshot(path=B+n+'.png',omit_background=True)
    b.close()
