"""PLATFORM 0 — sets (1920x1080, same flat cel look as cast.py). python3 sets.py -> set_*.html ; node shot.cjs set_*.html"""
import random, pathlib
from cast import (shaded, flat, line, glow, OL, DEFS, FONT, rohan, vicky, mummy, bruno, nakalchi, tt, uid, ROHAN_COLD)

W, H = 1920, 1080
HERE = pathlib.Path(__file__).parent

def page(svg, html_over=""):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}'
            f'.ov{{position:absolute;font-family:KalamL,Kalam;}}</style></head><body style="position:relative;width:{W}px;height:{H}px;overflow:hidden">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">{DEFS}{svg}</svg>'
            f'{html_over}</body></html>')

def rain(n=260, seed=1, col="#9fc4ff", op=0.35, x0=0, x1=W, y0=0, y1=H):
    r = random.Random(seed)
    s = ""
    for _ in range(n):
        x, y, l = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(26, 60)
        s += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x-l*0.25:.0f}" y2="{y+l:.0f}" stroke="{col}" stroke-width="2" opacity="{op*r.uniform(0.5,1):.2f}" stroke-linecap="round"/>'
    return s

def fog(y, h, op=0.18, col="#aac0e6"):
    i = uid()
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>'
            f'<rect x="0" y="{y}" width="{W}" height="{h}" fill="url(#{i})"/>')

def vgrad(c0, c1, y0=0, y1=H, x=0, w=W):
    i = uid()
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>'
            f'<rect x="{x}" y="{y0}" width="{w}" height="{y1-y0}" fill="url(#{i})"/>')

def clock(x, y, r=54, hh=1, mm=17, face="#f4efe3"):
    import math
    s = f'<circle cx="{x}" cy="{y}" r="{r+8}" fill="#2b2f3a" stroke="{OL}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="{r}" fill="{face}" stroke="{OL}" stroke-width="3"/>'
    for k in range(12):
        a = math.radians(k * 30)
        s += line(f"M{x+math.sin(a)*(r-10):.1f},{y-math.cos(a)*(r-10):.1f} L{x+math.sin(a)*(r-3):.1f},{y-math.cos(a)*(r-3):.1f}", 3 if k % 3 else 5)
    am = math.radians(mm * 6); ah = math.radians((hh % 12) * 30 + mm * 0.5)
    s += line(f"M{x},{y} L{x+math.sin(ah)*r*0.5:.1f},{y-math.cos(ah)*r*0.5:.1f}", 6)
    s += line(f"M{x},{y} L{x+math.sin(am)*r*0.8:.1f},{y-math.cos(am)*r*0.8:.1f}", 4)
    s += f'<circle cx="{x}" cy="{y}" r="5" fill="#d61f3c"/>'
    return s

def char(g, x, y, sc):
    return f'<g transform="translate({x},{y}) scale({sc})">{g}</g>'

# ------------------------------------------------------------------ 1 PLATFORM 0
def platform(with_cast=True):
    s = vgrad("#070b1a", "#182244", 0, 640)
    # distant trees + signal
    tr = "M0,520 " + " ".join(f"L{x},{500 - (37 * x) % 60 - (x % 3) * 12}" for x in range(0, W + 40, 40)) + f" L{W},640 L0,640 Z"
    s += f'<path d="{tr}" fill="#0d1428"/>'
    s += '<rect x="1840" y="330" width="10" height="200" fill="#20283c"/><circle cx="1845" cy="340" r="16" fill="#ff3b3b"/>' + glow(1845, 340, 70, "#ff3b3b", 0.5)
    s += fog(430, 220, 0.22)
    # back wall
    s += shaded("M0,560 L1920,560 L1920,700 L0,700 Z", "#2a3350", "#222a44", dx=0, dy=-20, sw=5)
    for x in range(0, W, 120):
        s += line(f"M{x},560 L{x},700", 2, "#1d243b")
    # platform floor
    s += shaded("M0,700 L1920,700 L1920,860 L0,860 Z", "#3b4260", "#2f354f", dx=0, dy=-30, sw=5)
    for x in range(-200, W + 200, 140):
        s += line(f"M{x},700 L{x-120},860", 2, "#2c3149")
    s += flat("M0,848 L1920,848 L1920,866 L0,866 Z", "#e8c04a", 4)
    s += flat("M0,866 L1920,866 L1920,900 L0,900 Z", "#2a2f45", 4)
    # tracks
    s += '<rect x="0" y="900" width="1920" height="180" fill="#151a2a"/>'
    for x in range(-40, W + 40, 70):
        s += f'<rect x="{x}" y="955" width="44" height="90" rx="4" fill="#3a2a22" stroke="{OL}" stroke-width="3" transform="skewX(-20)"/>'
    for y in (970, 1030):
        s += f'<rect x="0" y="{y}" width="1920" height="12" fill="#8a93a8" stroke="{OL}" stroke-width="3"/>'
    # station-master cabin
    s += shaded("M60,330 L430,330 L430,700 L60,700 Z", "#3f5f8a", "#30496b", sw=5)
    s += flat("M40,300 L450,300 L430,340 L60,340 Z", "#5a2e2a", 5)
    s += '<text x="245" y="385" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="30" fill="#f4efe3">स्टेशन मास्टर</text>'
    s += shaded("M100,430 L220,430 L220,700 L100,700 Z", "#6b3d2a", "#52301f", sw=5)
    s += f'<rect x="196" y="560" width="22" height="30" rx="4" fill="#8a6a2a" stroke="{OL}" stroke-width="3"/><path d="M200,560 C200,540 214,540 214,560" fill="none" stroke="#8a6a2a" stroke-width="5"/>'
    s += f'<rect x="260" y="440" width="140" height="120" fill="#0c101e" stroke="{OL}" stroke-width="5"/>'
    s += line("M260,440 L300,500 L330,470 L360,530 L400,500", 3, "#9fb6e0")  # cracked glass
    s += line("M330,440 L330,560 M260,500 L400,500", 4, "#30496b")
    # pillars + roof
    s += shaded("M0,0 L1920,0 L1920,150 L0,150 Z", "#3a4257", "#2b3145", dx=0, dy=-20, sw=5)
    for x in range(0, W, 36):
        s += line(f"M{x},0 L{x},140", 3, "#2b3145")
    s += flat("M0,150 L1920,150 L1920,176 L0,176 Z", "#20263a", 5)
    for px in (560, 1060, 1640):
        s += shaded(f"M{px-24},176 L{px+24},176 L{px+24},780 L{px-24},780 Z", "#6a7388", "#525a6e", dx=-10, dy=0, sw=5)
        s += flat(f"M{px-40},772 L{px+40},772 L{px+40},790 L{px-40},790 Z", "#525a6e", 4)
    # tube light + glow
    s += glow(1060, 230, 520, "#ffe27a", 0.30)
    s += f'<line x1="1000" y1="176" x2="1000" y2="214" stroke="{OL}" stroke-width="3"/><line x1="1120" y1="176" x2="1120" y2="214" stroke="{OL}" stroke-width="3"/>'
    s += flat("M970,210 L1150,210 L1150,232 L970,232 Z", "#fff6c4", 4)
    # PLATFORM NO. 0 board hanging, rusty, tilted
    s += f'<g transform="translate(1340,190) rotate(-4)"><line x1="20" y1="-14" x2="20" y2="10" stroke="{OL}" stroke-width="3"/><line x1="250" y1="-14" x2="250" y2="14" stroke="{OL}" stroke-width="3"/>'
    s += shaded("M0,10 L270,10 L270,120 L0,120 Z", "#f2d24a", "#c9a52a", dx=-8, dy=-6, sw=5)
    s += '<circle cx="40" cy="104" r="14" fill="#8a4a1e" opacity="0.7"/><circle cx="240" cy="30" r="10" fill="#8a4a1e" opacity="0.6"/>'
    s += '<text x="135" y="56" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="34" fill="#15121c">प्लेटफ़ॉर्म नं. 0</text>'
    s += '<text x="135" y="98" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="30" fill="#15121c">PLATFORM NO. 0</text></g>'
    # clock on the left pillar: 1:17
    s += clock(560, 300, 50)
    # notice on the middle pillar + red scratches
    s += f'<g transform="translate(1060,500) rotate(2)">' + shaded("M-50,-60 L50,-60 L50,60 L-50,60 Z", "#f4e08a", "#d6c06a", dx=-6, dy=-4, sw=4)
    for y in (-36, -20, -4, 12, 28):
        s += line(f"M-36,{y} L36,{y}", 3, "#8a7a3a")
    s += '<path d="M-40,40 C-20,30 10,52 40,36 L40,60 L-40,60 Z" fill="#cfd6df" opacity="0.85" stroke="#15121c" stroke-width="2"/></g>'
    for k in range(4):
        s += line(f"M{1034+k*14},580 L{1028+k*14},650", 4, "#d61f3c")
    # bench
    s += shaded("M1380,690 L1610,690 L1610,712 L1380,712 Z", "#8a5a32", "#6c4424", sw=4.5)
    s += shaded("M1380,640 L1610,640 L1610,660 L1380,660 Z", "#8a5a32", "#6c4424", sw=4.5)
    s += shaded("M1380,612 L1610,612 L1610,632 L1380,632 Z", "#8a5a32", "#6c4424", sw=4.5)
    for x in (1400, 1590):
        s += line(f"M{x},612 L{x},780", 8, "#2b2f3a")
    # puddles with reflections
    for x, w in ((760, 140), (1240, 110), (300, 90)):
        s += f'<ellipse cx="{x}" cy="800" rx="{w}" ry="18" fill="#5b6a94" opacity="0.65" stroke="#8fa3d0" stroke-width="2.5"/>'
        s += f'<ellipse cx="{x+10}" cy="798" rx="{w*0.4}" ry="5" fill="#ffe27a" opacity="0.4"/>'
    if with_cast:
        s += char(rohan("scared"), 820, 800, 0.62)
        s += char(nakalchi(), 1500, 790, 0.5)
    s += fog(640, 260, 0.20)
    s += rain(320, 3)
    return page(s)

# ------------------------------------------------------------------ 2 NOTICE close-up (HTML for exact text placement)
def notice():
    s = vgrad("#1a1f2e", "#10131f")
    s += shaded("M560,0 L1360,0 L1360,1080 L560,1080 Z", "#6a7388", "#525a6e", dx=-20, dy=0, sw=6)
    for y in range(40, H, 90):
        s += line(f"M560,{y} L1360,{y+10}", 2, "#5a6276")
    s += shaded("M650,90 L1270,90 L1270,930 L650,930 Z", "#f4e08a", "#dcc66a", dx=-10, dy=-8, sw=6)
    for k in range(5):
        s += line(f"M{700+k*30},960 L{690+k*30},1060", 7, "#d61f3c")
    s += glow(960, 520, 520, "#ffffff", 0.16)
    ov = """
<div class="ov" style="left:650px;top:100px;width:620px;text-align:center;color:#15121c">
 <div style="font-weight:700;font-size:46px;letter-spacing:2px">भारतीय रेल · सूचना</div>
 <div style="font-size:22px;color:#6a5a1a;margin-top:-4px">केवल प्लेटफ़ॉर्म नं. 0 के यात्रियों के लिए</div>
</div>
<div class="ov" style="left:690px;top:230px;width:550px;color:#15121c;font-size:29px;line-height:1.35">
 <p style="margin:0 0 16px"><b style="color:#a1253d">नियम 1:</b> अगर कोई TT टिकट माँगे — उसका चेहरा मत देखना। नीचे देखकर टिकट देना।</p>
 <p style="margin:0 0 16px"><b style="color:#a1253d">नियम 2:</b> बेंच पर बैठे किसी से बात मत करना — चाहे वो तुम्हारा नाम लेकर बुलाए।</p>
 <p style="margin:0 0 16px"><b style="color:#a1253d">नियम 3:</b> 1:17 पर जब हॉर्न बजे — सिर्फ़ उस डिब्बे में चढ़ना जिसकी लाइट बंद हो।</p>
</div>
<div class="ov" style="left:690px;top:640px;width:560px;color:#15121c;font-size:36px;line-height:1.5">
 <div><b style="color:#a1253d">नोट:</b> सिर्फ़ कोच नंबर 0<span style="position:relative;display:inline-block">1<svg width="30" height="40" viewBox="0 0 34 44" style="position:absolute;left:1px;top:6px">
   <path d="M17,2 C30,8 34,26 22,40 C14,44 4,38 3,26 C2,14 8,4 17,2Z" fill="#7a5a2a" stroke="#15121c" stroke-width="2.5"/>
   <path d="M17,4 L18,40 M18,16 L28,12 M18,26 L8,20" stroke="#4a3416" stroke-width="2" fill="none"/></svg></span> में चढ़ना</div>
 <div style="position:relative;display:inline-block">— 00 में कभी नहीं।
   <svg width="420" height="130" viewBox="0 0 330 110" style="position:absolute;left:-50px;top:-12px">
    <path d="M10,40 C40,6 120,0 180,14 C240,4 300,10 322,40 C328,70 300,96 250,100 C200,108 150,96 110,104 C60,108 18,90 8,66 Z" fill="#dfe6ee" fill-opacity="1" stroke="#15121c" stroke-width="3"/>
    <path d="M40,40 C80,30 120,60 170,44 M190,70 C230,60 270,78 300,60 M60,80 C100,70 130,86 160,80" stroke="#aeb9c6" stroke-width="3" fill="none"/>
    <path d="M250,98 L270,108 L262,92 Z" fill="#dfe6ee" stroke="#15121c" stroke-width="2.5"/>
   </svg></div>
 <div style="text-align:right;margin-top:70px;font-size:24px">— स्टेशन मास्टर आर. के. तिवारी, 1987</div>
</div>"""
    return page(s, ov)

# ------------------------------------------------------------------ 3 SLEEPER COACH (night)
def coach_night():
    s = vgrad("#0e1630", "#0a0f20")
    s += shaded("M0,0 L1920,0 L1920,120 L0,120 Z", "#2a3a66", "#1f2c50", dx=0, dy=-10, sw=5)
    s += '<circle cx="960" cy="90" r="16" fill="#5aa0ff"/>' + glow(960, 160, 420, "#4a7cff", 0.35)
    # big window with rain + foggy station outside
    s += f'<rect x="560" y="260" width="800" height="420" rx="30" fill="#151d36" stroke="{OL}" stroke-width="8"/>'
    s += f'<clipPath id="win"><rect x="560" y="260" width="800" height="420" rx="30"/></clipPath><g clip-path="url(#win)">'
    s += vgrad("#20294a", "#2c3556", 260, 680, 560, 800)
    s += '<rect x="560" y="560" width="800" height="120" fill="#3b4260"/>'
    s += '<rect x="900" y="300" width="14" height="260" fill="#525a6e"/>' + glow(960, 380, 260, "#ffe27a", 0.5)
    s += '<rect x="900" y="330" width="120" height="12" fill="#fff6c4"/>'
    s += fog(320, 300, 0.35)
    s += rain(120, 9, "#cfe0ff", 0.5, 560, 1360, 260, 680)
    for x in range(600, 1360, 90):
        s += f'<path d="M{x},270 C{x+6},320 {x-4},380 {x+4},440" stroke="#bcd4ff" stroke-width="3" fill="none" opacity="0.5"/>'
    s += "</g>"
    s += line("M960,260 L960,680", 8, "#2a3a66")
    # berths left/right
    for x0, s_ in ((0, 1), (1920, -1)):
        for y in (330, 620):
            s += shaded(f"M{x0},{y} L{x0+460*s_},{y} L{x0+460*s_},{y+70} L{x0},{y+70} Z" if s_ > 0 else f"M{x0-460},{y} L{x0},{y} L{x0},{y+70} L{x0-460},{y+70} Z",
                        "#2f5a9a", "#24467a", sw=5)
        # sleeping lumps
        bx = 230 if s_ > 0 else 1690
        s += shaded(f"M{bx-180},{330} C{bx-160},250 {bx+60},230 {bx+180},{330} Z", "#7a3a52", "#5c2a3e", sw=5)
        s += shaded(f"M{bx-180},{620} C{bx-150},540 {bx+80},520 {bx+180},{620} Z", "#3a7a5a", "#2a5c44", sw=5)
    # curtains
    for x in (480, 1380):
        s += shaded(f"M{x},140 L{x+60},140 C{x+70},400 {x+40},700 {x+60},900 L{x},900 C{x+20},600 {x-10},400 {x},140 Z", "#3a5a8a", "#2a4470", sw=5)
    s += shaded("M0,900 L1920,900 L1920,1080 L0,1080 Z", "#1c2440", "#151b33", dx=0, dy=-14, sw=5)
    s += f'<rect x="590" y="300" width="240" height="44" rx="8" fill="#0a0f1e" stroke="{OL}" stroke-width="3" opacity="0.9"/>'
    s += '<text x="710" y="331" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="26" fill="#9fd0ff">01:12 AM</text>'
    s += char(rohan("worried"), 760, 1060, 0.62)
    s += char(vicky("grin"), 1180, 1060, 0.6)
    return page(s)

# ------------------------------------------------------------------ 4 THE 1:17 TRAIN
def train117():
    s = vgrad("#050812", "#121a34", 0, 700)
    s += fog(360, 300, 0.25)
    s += shaded("M0,820 L1920,820 L1920,1080 L0,1080 Z", "#2e3450", "#252a42", dx=0, dy=-20, sw=5)
    s += flat("M0,812 L1920,812 L1920,830 L0,830 Z", "#e8c04a", 4)
    coaches = [(-260, "lit"), (250, "lit"), (760, "lit"), (1270, "dark00"), (1600, "dark01")]
    for x, kind in coaches:
        w = 490 if kind == "lit" else 310
        body = "#5a2f2a" if kind == "lit" else "#22252f"
        s += shaded(f"M{x},300 L{x+w},300 L{x+w},790 L{x},790 Z", body, "#3e1f1c" if kind == "lit" else "#16181f", dx=-14, dy=-8, sw=6)
        s += f'<rect x="{x}" y="280" width="{w}" height="30" rx="10" fill="#3a3d48" stroke="{OL}" stroke-width="5"/>'
        for wx in range(x + 30, x + w - 60, 110 if kind == "lit" else 140):
            if kind == "lit":
                s += f'<rect x="{wx}" y="380" width="80" height="120" rx="10" fill="#e9f28a" stroke="{OL}" stroke-width="5"/>'
                s += glow(wx + 40, 440, 90, "#e9f28a", 0.25)
                for k, hx in enumerate((wx + 22, wx + 56)):  # silhouettes
                    s += f'<circle cx="{hx}" cy="{440}" r="15" fill="#0b0b12"/><path d="M{hx-22},500 C{hx-20},466 {hx+20},466 {hx+22},500Z" fill="#0b0b12"/>'
                    s += f'<circle cx="{hx-5}" cy="438" r="2.2" fill="#fff"/><circle cx="{hx+5}" cy="438" r="2.2" fill="#fff"/>'
            else:
                s += f'<rect x="{wx}" y="380" width="90" height="120" rx="10" fill="#07080d" stroke="{OL}" stroke-width="5"/>'
        if kind != "lit":
            num = "00" if kind == "dark00" else "01"
            s += f'<text x="{x+w/2}" y="640" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="110" fill="#e9ece6" opacity="0.92">{num}</text>'
            s += f'<rect x="{x+w/2-50}" y="660" width="100" height="130" fill="#0b0c12" stroke="{OL}" stroke-width="5"/>'
        for whx in (x + 70, x + w - 70):
            s += f'<circle cx="{whx}" cy="800" r="34" fill="#2b2f3a" stroke="{OL}" stroke-width="5"/><circle cx="{whx}" cy="800" r="10" fill="#8a93a8"/>'
    # bloody hand on the coach next to 00
    s += '<path d="M1110,420 C1100,440 1104,470 1120,480 C1140,486 1158,470 1156,440 L1152,404 L1146,440 L1144,398 L1138,440 L1132,400 L1128,440 L1124,410 Z" fill="#b3162c" opacity="0.85"/>'
    s += '<path d="M1120,480 L1116,520 M1140,482 L1142,530" stroke="#b3162c" stroke-width="5" opacity="0.8"/>'
    s += glow(60, 520, 280, "#fff4c0", 0.25)
    s += char(rohan("scared"), 1180, 1050, 0.6)
    s += fog(700, 200, 0.18)
    return page(s)

# ------------------------------------------------------------------ 5 MORNING COACH
def morning():
    s = vgrad("#f6d8a0", "#f2c27a")
    s += shaded("M0,0 L1920,0 L1920,110 L0,110 Z", "#e7e2d6", "#cfc8b8", dx=0, dy=-10, sw=5)
    for wx in (160, 760, 1360):
        s += f'<rect x="{wx}" y="230" width="420" height="330" rx="26" fill="#9ad8ff" stroke="{OL}" stroke-width="7"/>'
        s += f'<path d="M{wx},470 C{wx+120},420 {wx+260},460 {wx+420},430 L{wx+420},560 L{wx},560 Z" fill="#6cc46a" stroke="{OL}" stroke-width="3"/>'
        s += f'<path d="M{wx},510 C{wx+140},480 {wx+280},520 {wx+420},490 L{wx+420},560 L{wx},560 Z" fill="#4ea84c"/>'
        s += f'<circle cx="{wx+330}" cy="300" r="34" fill="#ffe27a" stroke="{OL}" stroke-width="3"/>'
        for bx in range(wx + 20, wx + 420, 60):
            s += line(f"M{bx},230 L{bx},560", 3, "#5a6a7a", 0.5)
    s += glow(960, 400, 700, "#fff1c4", 0.35)
    for x in (0, 640, 1280):
        s += shaded(f"M{x+20},620 L{x+600},620 L{x+600},900 L{x+20},900 Z", "#2f6fb0", "#245890", sw=5)
    s += shaded("M0,900 L1920,900 L1920,1080 L0,1080 Z", "#8a8478", "#6c675c", dx=0, dy=-14, sw=5)
    # passengers (simple colourful backs of heads)
    for x, c in ((260, "#d94a4a"), (520, "#3a9a6a"), (1500, "#7b4bd1"), (1700, "#e2a63a")):
        s += f'<circle cx="{x}" cy="600" r="46" fill="#1d1b27" stroke="{OL}" stroke-width="5"/><path d="M{x-80},760 C{x-70},650 {x+70},650 {x+80},760 Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'
    s += f'<rect x="1220" y="680" width="60" height="80" rx="10" fill="#c0c4cc" stroke="{OL}" stroke-width="5"/><path d="M1280,700 C1310,700 1310,740 1280,740" fill="none" stroke="{OL}" stroke-width="6"/>'
    s += '<text x="1250" y="660" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="34" fill="#a1253d">चाय-चाय!</text>'
    s += f'<rect x="760" y="140" width="400" height="56" rx="12" fill="#15121c"/><text x="960" y="180" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="32" fill="#7ed957">6:45 AM · देहरादून</text>'
    s += char(rohan("cold", ROHAN_COLD), 960, 1060, 0.6)
    return page(s)

# ------------------------------------------------------------------ 6 HOME KITCHEN
def home():
    s = vgrad("#f4b96a", "#e89a4e", 0, 820)
    s += shaded("M0,820 L1920,820 L1920,1080 L0,1080 Z", "#a8643a", "#8a4e2c", dx=0, dy=-14, sw=5)
    for x in range(0, W, 120):
        s += line(f"M{x},820 L{x-60},1080", 3, "#8a4e2c")
    # door
    s += shaded("M120,260 L460,260 L460,820 L120,820 Z", "#7a3a24", "#5c2a1a", sw=6)
    s += f'<circle cx="420" cy="560" r="12" fill="#e8c04a" stroke="{OL}" stroke-width="3"/>'
    s += '<rect x="170" y="300" width="240" height="120" rx="8" fill="#5c2a1a" stroke="#15121c" stroke-width="4"/>'
    s += f'<path d="M110,250 L470,250 L470,270 L110,270Z" fill="#2f9a72" stroke="{OL}" stroke-width="4"/>'
    for k in range(9):  # toran
        s += f'<path d="M{130+k*40},270 L{150+k*40},300 L{170+k*40},270" fill="#e2a63a" stroke="{OL}" stroke-width="3"/>'
    # shelf + utensils
    s += flat("M640,300 L1400,300 L1400,322 L640,322 Z", "#8a4e2c", 4)
    for x, c in ((680, "#c0c4cc"), (760, "#d94a4a"), (840, "#e2a63a"), (920, "#c0c4cc"), (1000, "#3a9a6a")):
        s += f'<rect x="{x}" y="240" width="60" height="60" rx="10" fill="{c}" stroke="{OL}" stroke-width="4"/>'
    # counter + stove + chai pan
    s += shaded("M620,560 L1420,560 L1420,820 L620,820 Z", "#2f9a72", "#21775a", sw=6)
    s += flat("M600,540 L1440,540 L1440,566 L600,566 Z", "#e7e2d6", 4)
    s += f'<rect x="900" y="500" width="240" height="40" rx="8" fill="#2b2f3a" stroke="{OL}" stroke-width="4"/>'
    s += f'<path d="M940,500 L1100,500 L1090,440 L950,440 Z" fill="#c0c4cc" stroke="{OL}" stroke-width="5"/><path d="M1100,460 L1170,450" stroke="{OL}" stroke-width="8"/>'
    for k in range(3):
        s += f'<path d="M{980+k*30},430 C{970+k*30},400 {995+k*30},380 {985+k*30},350" stroke="#fff" stroke-width="5" fill="none" opacity="0.7"/>'
    # window
    s += f'<rect x="1560" y="240" width="260" height="260" rx="10" fill="#bfe8ff" stroke="{OL}" stroke-width="6"/>' + line("M1690,240 L1690,500 M1560,370 L1820,370", 6)
    s += glow(1690, 380, 300, "#fff6c4", 0.4)
    s += char(mummy("warm"), 1250, 1020, 0.6)
    s += char(rohan("cold", ROHAN_COLD), 640, 1030, 0.6)
    s += char(bruno("growl"), 1700, 1030, 0.55)
    return page(s)

SETS = dict(set1_platform=platform, set2_notice=notice, set3_coach=coach_night, set4_train=train117, set5_morning=morning, set6_home=home)

if __name__ == "__main__":
    for k, f in SETS.items():
        (HERE / f"{k}.html").write_text(f())
    print("ok")
