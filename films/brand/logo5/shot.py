import json
from playwright.sync_api import sync_playwright
DEFS,items=json.load(open('/home/claude/logo5/_i.json'))
with sync_playwright() as p:
    b=p.chromium.launch()
    for path,w,h,bg,svg in items:
        g=b.new_page(viewport={'width':w,'height':h}); open('/home/claude/logo5/_.html','w').write(f"<meta charset=utf-8><style>@font-face{{font-family:MT;src:url(file:///home/claude/logo5/fonts/montserrat-latin-800-normal.woff2)}}body{{margin:0;background:{bg or 'transparent'}}}</style><svg xmlns='http://www.w3.org/2000/svg' width={w} height={h} viewBox='0 0 {w} {h}' style='display:block'>{DEFS}{svg}</svg>"); g.goto('file:///home/claude/logo5/_.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=path,omit_background=not bg); g.close()
    b.close()
