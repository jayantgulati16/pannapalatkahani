"""approval comic: python3 comic.py comic.json out/comic -> out/comic_p1.jpg ... (4 frames a page). comic.json: {"title":"..","sub":"..","panels":[{"img":"t/chase/0006.png","text":"what is heard","note":"hook"}]}"""
import sys,json,os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); J=json.load(open(sys.argv[1])); P=J['panels']; pages=[P[i:i+4] for i in range(0,len(P),4)]
FF=''.join(f"@font-face{{font-family:K;src:url(file:///home/claude/h3d/fonts3/kalam-{s}-700-normal.woff2);unicode-range:{u}}}" for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+25CC'),('latin','U+0000-00FF,U+2013-2026')))
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1240,'height':900})
    for k,pg in enumerate(pages):
        c=''.join(f"<div><div style='position:relative'><img src='file://{os.path.abspath(x['img'])}' style='width:100%;display:block;border-radius:14px'><b style='position:absolute;left:12px;top:10px;background:#ffd23f;border-radius:50%;width:52px;height:52px;text-align:center;font-size:32px;line-height:52px'>{k*4+i+1}</b></div><p style='font-size:27px;line-height:36px;margin:10px 4px 2px'>{x['text']}</p><p style='font-size:21px;margin:0 4px;color:#b3541e'>{x.get('note','')}</p></div>" for i,x in enumerate(pg))
        open('/home/claude/h3d/_c.html','w').write(f"<meta charset=utf-8><style>{FF}body{{margin:0;padding:34px;width:1172px;background:#fdf6e6;font-family:K}}h1{{margin:0 0 4px}}</style><h1>{J['title']}</h1><div style='font-size:24px;margin-bottom:18px'>{J.get('sub','')} · {k+1}/{len(pages)}</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:26px'>{c}</div>"); g.goto(f'file:///home/claude/h3d/_c.html'); g.wait_for_timeout(400); g.screenshot(path=f'{sys.argv[2]}_p{k+1}.jpg',type='jpeg',quality=88,full_page=True); print(f'{sys.argv[2]}_p{k+1}.jpg')
    b.close()
