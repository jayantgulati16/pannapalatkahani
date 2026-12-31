"""Part 3 papers and screens -> signs/*.png: phone (a: first message, b: both), diary pages, cover, name tags."""
import random,glob
from playwright.sync_api import sync_playwright
F='/home/claude/h3d/fonts3/'; O='/home/claude/h3d/signs/'
ff=lambda fam,f,w:''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(file://{F}{f}-{s}-{w}-normal.woff2);unicode-range:{u}}}" for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+25CC'),('latin','U+0000-00FF,U+2013-2026')))
CSS=ff('KA','kalam',300)+ff('KA','kalam',400)+ff('KA','kalam',700)+ff('DK','dekko',400)+"*{box-sizing:border-box;margin:0}body{margin:0}"
def hand(lines,font,size,lh,col,seed,skew=0,jit=1.0,w=400):
    r=random.Random(seed); o=''
    for L in lines:
        o+=f"<div style='height:{lh}px;white-space:nowrap'>"+' '.join(f"<span style='display:inline-block;margin-right:.30em;transform:translateY({r.uniform(-4,4)*jit:.1f}px) rotate({r.uniform(-1.6,1.6)*jit:.2f}deg) skewX({skew}deg) scale({r.uniform(.96,1.05):.2f});opacity:{r.uniform(.82,1):.2f};font-size:{size}px'>{q}</span>" for q in L.split())+"</div>"
    return f"<div style='font-family:{font};font-weight:{w};color:{col};line-height:{lh}px'>{o}</div>"
def page(inner,seed,lines=True):   # old ruled paper, 1000x1400
    rule='repeating-linear-gradient(180deg,rgba(60,80,120,0) 0 78px,rgba(60,80,120,.30) 78px 80px)' if lines else 'none'
    return f"<div style='position:relative;width:1000px;height:1400px;background:#d9c79c;overflow:hidden'><svg width=1000 height=1400 style='position:absolute'><filter id=n><feTurbulence baseFrequency='.006 .009' numOctaves=5 seed={seed} /><feColorMatrix values='0 0 0 0 .34 0 0 0 0 .20 0 0 0 0 .07 0 0 0 1.7 -.78'/></filter><filter id=g><feTurbulence baseFrequency='.8' numOctaves=2 seed={seed+3} /><feColorMatrix values='0 0 0 0 .3 0 0 0 0 .2 0 0 0 0 .1 0 0 0 .35 -.08'/></filter><rect width=1000 height=1400 filter='url(#n)'/><rect width=1000 height=1400 filter='url(#g)'/></svg><div style='position:absolute;inset:0;background:{rule};background-position:0 40px'></div><div style='position:absolute;inset:0;box-shadow:inset 0 0 160px rgba(70,38,10,.55)'></div><div style='position:absolute;left:95px;top:118px;right:40px'>{inner}</div></div>"
INK='#1c2340'
P={
 'dia1':(1000,1400,page(hand(['14 अक्टूबर 1998','','हम पाँच दोस्त थे।','सूरज, मीरा, कबीर, नेहा, अमन।','रास्ते में गाड़ी बंद हो गई।','बारिश में यहीं फँस गए।','','काका कहते हैं, सुबह','मैकेनिक आएगा।','','पर यहाँ सुबह…','आती ही नहीं।'],'KA',62,80,INK,4,-4),11)),
 'dia2':(1000,1400,page(hand(['काका रात को किसी से','बात करते हैं।','मैंने खिड़की से देखा।','कुर्सी ख़ाली थी।','','आज फ़ोटो धुली।','उसमें हम छह हैं।','','मीरा रो रही है।','मैंने गिना। फिर गिना।'],'KA',62,80,INK,9,-5,1.4),12)),
 'dia3':(1000,1400,page("<div style='height:230px'></div>"+hand(['दो बजे'],'KA',250,330,'#2a0d0a',2,-8,2.6,700)+hand(['भाग','जाना'],'KA',270,330,'#2a0d0a',7,-10,3,700),13,False)),
 'dia4':(1000,1400,page("<div style='height:180px'></div>"+hand(['14 अक्टूबर 1998'],'DK',104,190,'#07080c',3,-6,1.2)+hand(['मेरा नाम','रोहन है।'],'DK',196,250,'#07080c',5,-6,1.6),14)),
 'blank':(1000,1400,page('',15)),
 'cover':(1000,1400,"<div style='position:relative;width:1000px;height:1400px;background:#3a1c10'><svg width=1000 height=1400 style='position:absolute'><filter id=n><feTurbulence baseFrequency='.03' numOctaves=5 seed=4 /><feColorMatrix values='0 0 0 0 .03 0 0 0 0 .015 0 0 0 0 .01 0 0 0 2 -.75'/></filter><rect width=1000 height=1400 filter='url(#n)'/></svg><div style='position:absolute;inset:70px;border:6px solid #a77a36;opacity:.75'></div><div style='position:absolute;top:430px;width:1000px;text-align:center;font-family:KA;font-weight:700;color:#c79a4e;font-size:230px;line-height:280px'>1998</div><div style='position:absolute;top:760px;width:1000px;text-align:center;font-family:KA;font-weight:400;color:#c79a4e;font-size:120px'>सूरज</div></div>"),
}
for i,n in enumerate(['सूरज','मीरा','कबीर','नेहा','अमन']): P[f'tag{i}']=(420,240,f"<div style='width:420px;height:240px;background:#d8c496;border-radius:18px;position:relative'><div style='position:absolute;left:24px;top:98px;width:40px;height:40px;border-radius:50%;background:#17100a;border:6px solid #8a6a35'></div><div style='position:absolute;left:80px;right:10px;top:34px;text-align:center;font-family:KA;font-weight:700;font-size:118px;line-height:170px;color:#2b1a10'>{n}</div></div>")
def phone(msgs,clock='1:56'):
    m=''.join(f"<div style='margin:0 34px 26px;border-radius:46px;background:rgba(235,240,248,.93);color:#11151c;padding:34px 40px;display:flex;gap:30px;align-items:center'><div style='width:118px;height:118px;border-radius:50%;background:#27415e;color:#fff;font:700 66px DejaVu Sans;line-height:118px;text-align:center'>R</div><div><div style='font:700 50px DejaVu Sans;color:#5a6675'>Rohan</div><div style='font:700 70px DejaVu Sans;line-height:88px;margin-top:8px'>{x}</div></div></div>" for x in msgs)
    return f"<div style='width:1000px;height:2100px;background:radial-gradient(circle at 50% 30%,#31577c,#0c1a2b 70%);color:#fff;overflow:hidden;position:relative'><div style='position:absolute;left:60px;right:60px;top:56px;font:700 50px DejaVu Sans;display:flex;justify-content:space-between'><span>✕ No Service</span><span style='color:#ff7a5a'>3%</span></div><div style='position:absolute;top:240px;width:1000px;text-align:center;font:200 270px DejaVu Sans'>{clock}</div><div style='position:absolute;top:760px;width:1000px'>{m}</div></div>"
P['scr0']=(1000,2100,phone([])); P['scra']=(1000,2100,phone(['Tumne diary<br>padh li na?'])); P['scrb']=(1000,2100,phone(['Tumne diary<br>padh li na?','Aakhiri panna<br>reh gaya.']))
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page()
    for n,(w,h,html) in P.items(): g.set_viewport_size({'width':w,'height':h}); open('/home/claude/h3d/_s.html','w').write(f'<meta charset=utf-8><style>{CSS}</style>{html}'); g.goto('file:///home/claude/h3d/_s.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=O+n+'.png',omit_background=True)
    b.close()
from PIL import Image
L=['dia1','dia2','dia3','dia4','cover','scra','scrb','tag1']; W=Image.new('RGB',(2000,560),(40,40,40))
for i,n in enumerate(L): im=Image.open(O+n+'.png').convert('RGB'); im.thumbnail((245,540)); W.paste(im,(i*250,5))
W.save('/tmp/s3.png')
