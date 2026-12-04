"""PLATFORM 0 — HORROR grade for the night sets (Jayant 4 Dec: "visual ese ho logo ko dar bhi lage").
Same flat cartoon, but: darkness overlay with only real light sources cut out, desaturated cold grade, sick-green/yellow
practicals, red accents, vignette, film grain, long cast shadows, glowing eyes in the dark, rot details (damp, peeling paint,
missing-person posters, handprints, dangling wire). python3 horror.py -> h*.html ; node shot.cjs h*.html
"""
import random, pathlib
import sets
from cast import (shaded, flat, line, glow, OL, DEFS, FONT, uid, rohan, nakalchi, tt, hand, ROHAN, EXPR)

W, H = 1920, 1080
HERE = pathlib.Path(__file__).parent
sets.page = lambda svg, html_over="": (svg, html_over)  # get raw svg from the base sets

HDEFS = """
<defs>
 <filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" result="n"/>
  <feColorMatrix type="saturate" values="0"/>
  <feComponentTransfer><feFuncA type="table" tableValues="0 0.16"/></feComponentTransfer>
 </filter>
 <filter id="grade"><feColorMatrix type="matrix" values="
   0.62 0.25 0.05 0 -0.02
   0.18 0.66 0.10 0 0.00
   0.16 0.22 0.82 0 0.03
   0 0 0 1 0"/></filter>
 <radialGradient id="hole"><stop offset="0" stop-color="#000"/><stop offset="0.55" stop-color="#000" stop-opacity="0.75"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
 <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75"><stop offset="0.45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.92"/></radialGradient>
 <radialGradient id="eyeg"><stop offset="0" stop-color="#e8f0ff" stop-opacity="0.9"/><stop offset="1" stop-color="#9fb8ff" stop-opacity="0"/></radialGradient>
 <radialGradient id="redg"><stop offset="0" stop-color="#ff2a3a" stop-opacity="0.55"/><stop offset="1" stop-color="#ff2a3a" stop-opacity="0"/></radialGradient>
</defs>"""

def page(svg, html_over="", dark_html=False):
    over = html_over
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}.ov{{position:absolute;font-family:KalamL,Kalam;}}</style></head>'
            f'<body style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#000">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">{DEFS}{HDEFS}{svg}</svg>'
            f'{over}</body></html>')

def darkness(holes, op=0.82, col="#02040b"):
    """holes: list of (x, y, rx, ry) light pools cut out of the dark layer"""
    i = uid()
    m = f'<mask id="{i}"><rect width="{W}" height="{H}" fill="#fff"/>'
    for x, y, rx, ry in holes:
        m += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#hole)"/>'
    m += "</mask>"
    return m + f'<rect width="{W}" height="{H}" fill="{col}" opacity="{op}" mask="url(#{i})"/>'

def finish(seed=1):
    return (f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
            f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="1"/>')

def eyes(x, y, sc=1.0, col="#f4f6ff", tilt=0):
    return (f'<g transform="translate({x},{y}) scale({sc}) rotate({tilt})"><ellipse cx="0" cy="0" rx="46" ry="30" fill="url(#eyeg)" opacity="0.6"/>'
            f'<ellipse cx="-14" cy="0" rx="6" ry="3.6" fill="{col}"/><ellipse cx="14" cy="0" rx="6" ry="3.6" fill="{col}"/></g>')

def cast_shadow(x, y, length, width, angle_dx, op=0.55):
    """long shadow on the floor from a figure standing at (x,y), thrown towards camera/side"""
    return (f'<path d="M{x-width/2},{y} L{x+width/2},{y} L{x+width/2+angle_dx},{y+length} L{x-width/2+angle_dx*0.7},{y+length} Z" '
            f'fill="#000" opacity="{op}"/>')

def poster(x, y, name, date, rot=0, blank=False, seed=0):
    r = random.Random(seed)
    s = f'<g transform="translate({x},{y}) rotate({rot})">'
    s += f'<path d="M0,0 L96,2 L94,128 L2,126 Z" fill="#e9e2c8" stroke="{OL}" stroke-width="3"/>'
    s += '<text x="48" y="22" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="19" fill="#a1253d">लापता</text>'
    s += f'<rect x="22" y="30" width="52" height="56" fill="#b8b2a0" stroke="{OL}" stroke-width="2"/>'
    if blank:
        s += '<rect x="22" y="30" width="52" height="56" fill="#15121c"/><ellipse cx="40" cy="56" rx="3" ry="2" fill="#fff"/><ellipse cx="56" cy="56" rx="3" ry="2" fill="#fff"/>'
    else:
        s += '<circle cx="48" cy="52" r="13" fill="#5a524a"/><path d="M28,86 C30,70 66,70 68,86Z" fill="#5a524a"/>'
    s += f'<text x="48" y="104" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="13" fill="#15121c">{name}</text>'
    s += f'<text x="48" y="119" text-anchor="middle" font-family="KalamL,Kalam" font-size="11" fill="#5a4a3a">{date}</text>'
    s += f'<path d="M70,0 L96,2 L94,30 Z" fill="#c9c0a0" stroke="{OL}" stroke-width="2"/>'  # peeling corner
    s += f'<path d="M30,126 C36,110 44,118 50,126" fill="#7a6a4a" opacity="0.5"/>'
    return s + "</g>"

def damp(x, y, w, h, seed):
    r = random.Random(seed)
    s = ""
    for _ in range(6):
        cx, cy = x + r.uniform(0, w), y + r.uniform(0, h)
        s += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r.uniform(20,60):.0f}" ry="{r.uniform(14,40):.0f}" fill="#0d1510" opacity="0.35"/>'
        s += line(f"M{cx:.0f},{cy:.0f} L{cx+r.uniform(-4,4):.0f},{cy+r.uniform(40,110):.0f}", 4, "#0d1510", 0.35)
    return s

def phone_light_rohan(x, y, sc, expr="scared"):
    """Rohan holding a phone at chest height, face lit from below (horror under-light)"""
    g = rohan(expr)
    # phone in right hand raised to chest + cold glow on the face from below
    g += f'<g><rect x="40" y="-470" width="44" height="76" rx="8" fill="#1a1d26" stroke="{OL}" stroke-width="4" transform="rotate(-12 62 -432)"/>'
    g += f'<rect x="46" y="-464" width="32" height="62" rx="5" fill="#d8ecff" transform="rotate(-12 62 -432)"/></g>'
    g += hand(70, -400, ROHAN["skin"], ROHAN["skinS"], 1, rot=160)
    return f'<g transform="translate({x},{y}) scale({sc})">{g}</g>'

# ------------------------------------------------------------------------------------ H1 PLATFORM
def h_platform():
    base, _ = sets.platform(with_cast=False)
    s = f'<g filter="url(#grade)">{base}'
    # rot on the back wall + missing posters
    s += damp(450, 570, 1400, 110, 4)
    for x, nm, dt, rot, bl in ((660, "सुरेश यादव", "1:17 AM · 2011", -4, False), (780, "मीना", "1:17 AM · 2016", 3, False),
                               (1180, "प्रकाश", "1:17 AM · 2019", -2, False), (1290, "???", "1:17 AM · कल", 5, True)):
        s += poster(x, 568, nm, dt, rot, bl, seed=x)
    # handprints on the cabin window from inside
    for hx, hy in ((290, 470), (350, 500)):
        s += f'<g transform="translate({hx},{hy}) scale(0.5)" opacity="0.8"><path d="M0,40 C-10,10 0,-20 10,-30 L12,10 L20,-40 L24,8 L32,-38 L34,10 L44,-30 L42,20 C46,40 30,60 10,60 C0,60 0,50 0,40Z" fill="#cfe0ff" opacity="0.45"/></g>'
    # dangling broken wire near the tube light
    s += line("M1160,176 C1180,230 1170,270 1190,300", 4, "#15121c")
    s += '<circle cx="1190" cy="302" r="5" fill="#fff6c4"/>' + glow(1190, 302, 30, "#bfe0ff", 0.8)
    # Rohan (phone under-light) + long shadow; Nakalchi on the bench with too-long fingers
    s += cast_shadow(820, 800, 280, 120, -260, 0.6)
    s += phone_light_rohan(820, 800, 0.62)
    s += f'<g transform="translate(1500,792) scale(0.52)">{nakalchi()}</g>'
    s += "</g>"
    # darkness: only the tube light, the phone glow, the red signal survive
    s += darkness([(1060, 260, 560, 520), (836, 540, 170, 200), (1845, 340, 90, 90), (560, 300, 110, 110)], op=0.84)
    s += glow(1060, 222, 380, "#d8f07a", 0.28)  # sick green-yellow tube
    s += '<rect x="970" y="210" width="180" height="22" fill="#f6ffd0"/>'
    s += glow(836, 560, 150, "#a8d4ff", 0.35)  # phone light on Rohan's face
    s += '<circle cx="1845" cy="340" r="16" fill="#ff2a3a"/>' + f'<ellipse cx="1845" cy="340" rx="120" ry="120" fill="url(#redg)"/>'
    # eyes in the dark: bench figure + fog
    s += eyes(1500, 445, 0.7)
    for x, y, sc in ((380, 640, 0.45), (1300, 660, 0.4), (1720, 600, 0.5), (90, 760, 0.55), (1880, 740, 0.45)):
        s += eyes(x, y, sc)
    s += sets.fog(600, 320, 0.10, "#7f95c0")
    s += sets.rain(380, 5, "#8fb0e0", 0.30)
    s += finish()
    return page(s)

# ------------------------------------------------------------------------------------ H2 NOTICE (flashlight)
def h_notice():
    base, ov = sets.notice()
    s = f'<g filter="url(#grade)">{base}'
    # dried bloody handprint on the pillar + extra scratches
    s += '<g transform="translate(1290,820) rotate(14) scale(1.2)" opacity="0.75"><path d="M0,40 C-10,10 0,-20 10,-30 L12,10 L20,-40 L24,8 L32,-38 L34,10 L44,-30 L42,20 C46,40 30,60 10,60 C0,60 0,50 0,40Z" fill="#7a0f1f"/><path d="M10,60 L8,120 M30,56 L34,100" stroke="#7a0f1f" stroke-width="5"/></g>'
    s += "</g>"
    hole = (900, 520, 560, 520)
    s2 = darkness([hole], op=0.88)
    s2 += glow(900, 520, 420, "#fff6d8", 0.12)
    s2 += finish()
    # html text is above the svg -> put the darkness in a second svg layer on top of the html
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="position:absolute;left:0;top:0">{HDEFS}{s2}</svg>')
    return page(s, ov + top)

# ------------------------------------------------------------------------------------ H3 THE 1:17 TRAIN
def h_train():
    base, _ = sets.train117()
    s = f'<g filter="url(#grade)">{base}'
    r = random.Random(3)
    for x0 in (-260, 250, 760):
        for wx in range(x0 + 30, x0 + 490 - 60, 110):
            s += f'<rect x="{wx}" y="380" width="80" height="120" rx="10" fill="#a9c447" stroke="{OL}" stroke-width="5"/>'
            n = r.choice((1, 2, 2, 3))
            for k in range(n):
                hx = wx + 14 + (k + 0.5) * (52 / n) + r.uniform(-4, 4)
                hy = 418 + r.uniform(-8, 10)
                tilt = r.choice((0, 0, -14, 12))
                s += (f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({tilt})">'
                      f'<ellipse cx="0" cy="0" rx="12" ry="16" fill="#07080c"/><rect x="-5" y="12" width="10" height="14" fill="#07080c"/>'
                      f'<path d="M-26,82 C-26,40 -18,26 0,24 C18,26 26,40 26,82 Z" fill="#07080c"/>'
                      f'<rect x="-7" y="-2" width="4" height="2" fill="#e8f0ff"/><rect x="3" y="-2" width="4" height="2" fill="#e8f0ff"/></g>')
            if r.random() < 0.35:
                hx, hy = wx + r.uniform(16, 54), 440 + r.uniform(0, 40)
                s += f'<g transform="translate({hx:.0f},{hy:.0f}) scale(0.3)"><path d="M0,40 C-10,10 0,-20 10,-30 L12,10 L20,-40 L24,8 L32,-38 L34,10 L44,-30 L42,20 C46,40 30,60 10,60 C0,60 0,50 0,40Z" fill="#d9dccf" opacity="0.8" stroke="#07080c" stroke-width="5"/></g>'
    # blood hand again on top
    s += '<path d="M1110,420 C1100,440 1104,470 1120,480 C1140,486 1158,470 1156,440 L1152,404 L1146,440 L1144,398 L1138,440 L1132,400 L1128,440 L1124,410 Z" fill="#b3162c" opacity="0.9"/>'
    # mist out of the 00 door + long pale fingers curling around the door frame from inside
    s += f'<ellipse cx="1425" cy="790" rx="170" ry="40" fill="#c8d6f0" opacity="0.22"/>'
    s += '<rect x="1378" y="662" width="94" height="126" fill="#030308"/>'
    s += "</g>"
    s += darkness([(560, 440, 700, 150), (60, 520, 260, 220), (1180, 600, 220, 320), (1440, 740, 90, 70)], op=0.86)
    s += eyes(1418, 752, 0.55, tilt=-20)
    for wx0 in (-230, 280, 790):  # sick fluorescent windows
        s += glow(wx0 + 220, 440, 300, "#b8e04a", 0.16)
    s += glow(60, 520, 320, "#fff4c0", 0.45)  # headlight from the left
    for x, y in ((1330, 440), (1420, 440), (1655, 440), (1790, 440)):
        s += eyes(x + 30, y, 0.5)  # eyes inside the dark coaches
    s += f'<text x="1425" y="640" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="110" fill="#e9ece6" opacity="0.55">00</text>'
    s += f'<text x="1755" y="640" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="110" fill="#e9ece6" opacity="0.55">01</text>'
    s += sets.rain(320, 11, "#8fb0e0", 0.28)
    s += finish()
    return page(s)

# ------------------------------------------------------------------------------------ H4 TT SHOT (low angle: floating shoes, headless shadow)
def h_tt():
    """floor-level shot from Rohan's lowered eyes: TT's shoes float above a dead-still puddle; long grey fingers take the
    ticket; the lantern throws his shadow across the wet floor -- the shadow has NO head."""
    TT_COAT, TT_S, GREY, GREYS = "#22252f", "#15171f", "#9a9ca6", "#74768a"
    s = '<g filter="url(#grade)">'
    s += sets.vgrad("#0b1020", "#1a2240", 0, 380)
    s += shaded("M0,300 L1920,300 L1920,400 L0,400 Z", "#2a3350", "#222a44", dx=0, dy=-14, sw=5)
    s += damp(0, 300, 1920, 100, 21)
    s += shaded("M0,400 L1920,400 L1920,1080 L0,1080 Z", "#3b4260", "#2f354f", dx=0, dy=-40, sw=5)
    for x in range(-600, 2600, 200):
        s += line(f"M{960 + (x-960)*0.35},400 L{x},1080", 3, "#2c3149")
    # headless shadow thrown to the lower-left by the lantern, laid flat on the wet floor
    sil = ("M-50,0 L-20,0 L-20,-180 L20,-180 L20,0 L50,0 L60,-200 L150,-200 L130,-700 C125,-740 90,-760 40,-770 L30,-790 "
           "L-30,-790 L-40,-770 C-90,-760 -125,-740 -130,-700 L-150,-200 L-60,-200 Z "
           "M130,-700 L205,-380 L222,-250 L200,-250 L182,-380 L118,-640 Z M-130,-700 L-205,-380 L-222,-250 L-200,-250 L-182,-380 L-118,-640 Z")
    s += f'<path d="{sil}" fill="#000" opacity="0.62" transform="translate(985,690) matrix(1,0,0.95,-0.33,0,0)"/>'
    # puddle: perfectly still, reflects only the lantern
    s += '<ellipse cx="1000" cy="830" rx="400" ry="74" fill="#4e5c86" opacity="0.85" stroke="#8fa3d0" stroke-width="3"/>'
    s += '<ellipse cx="1300" cy="845" rx="46" ry="10" fill="#ffd24a" opacity="0.55"/>'
    # coat hem + trousers + shoes floating 120 px above the puddle
    s += shaded("M700,-20 L1260,-20 L1300,330 C1100,360 860,360 660,330 Z", TT_COAT, TT_S, dx=-26, dy=-8, sw=6)
    s += line("M980,-20 L980,340", 5, "#0b0c10")
    for lx in (900, 1060):
        s += shaded(f"M{lx-46},330 L{lx+46},330 L{lx+42},600 L{lx-42},600 Z", "#1b1d26", "#101118", dx=-10, dy=0, sw=5)
        s += shaded(f"M{lx-50},596 L{lx+60},596 C{lx+96},610 {lx+104},650 {lx+96},676 L{lx-54},676 C{lx-62},650 {lx-60},612 {lx-50},596 Z",
                    "#0f1016", "#08080c", dx=-6, dy=-6, sw=5)
        s += f'<path d="M{lx-40},612 C{lx},604 {lx+50},606 {lx+80},620" stroke="#3a3f55" stroke-width="4" fill="none"/>'
    s += '<path d="M840,690 L1150,690" stroke="#9cc4ec" stroke-width="2" stroke-dasharray="6 10" opacity="0.5"/>'
    # TT's left arm reaching down: very long grey fingers taking the ticket
    s += f'<path d="M760,140 C700,260 690,380 700,470" stroke="{OL}" stroke-width="74" stroke-linecap="round" fill="none"/>'
    s += f'<path d="M760,140 C700,260 690,380 700,470" stroke="{TT_COAT}" stroke-width="64" stroke-linecap="round" fill="none"/>'
    for k, (dx, ln) in enumerate(((-26, 120), (-9, 150), (9, 146), (26, 118))):
        d = f"M{700+dx*0.6},500 C{700+dx},{540} {700+dx*1.3},{540+ln*0.6} {690+dx*1.1},{500+ln}"
        s += f'<path d="{d}" stroke="{OL}" stroke-width="17" stroke-linecap="round" fill="none"/><path d="{d}" stroke="{GREY}" stroke-width="10" stroke-linecap="round" fill="none"/>'
        s += f'<circle cx="{690+dx*1.1}" cy="{500+ln}" r="4" fill="#3a3a44"/>'
    s += shaded("M672,470 C668,500 690,520 704,520 C724,520 734,500 730,470 Z", GREY, GREYS, sw=5)
    # Rohan's hand + ticket from the bottom-left, trembling
    s += f'<path d="M180,1120 C300,960 440,820 560,710" stroke="{OL}" stroke-width="96" stroke-linecap="round" fill="none"/>'
    s += f'<path d="M180,1120 C300,960 440,820 560,710" stroke="{ROHAN["jacket"]}" stroke-width="84" stroke-linecap="round" fill="none"/>'
    s += f'<path d="M520,756 L600,676" stroke="{ROHAN["jacketS"]}" stroke-width="84" fill="none"/>'
    s += f'<g transform="translate(640,640) rotate(-38)"><rect x="-10" y="-36" width="150" height="72" rx="5" fill="#f2e6c0" stroke="{OL}" stroke-width="4"/>'
    s += '<text x="65" y="-4" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="24" fill="#a1253d">टिकट · ₹ 185</text>'
    s += '<text x="65" y="22" text-anchor="middle" font-family="KalamL,Kalam" font-size="18" fill="#15121c">दिल्ली → देहरादून</text></g>'
    s += hand(612, 668, ROHAN["skin"], ROHAN["skinS"], -1, rot=-128)
    for k in range(3):
        s += line(f"M{560+k*14},{600-k*10} L{575+k*14},{588-k*10}", 3, "#cfe0ff", 0.7)  # tremble marks
    # lantern from the right, held by long grey fingers coming from above
    s += f'<path d="M1300,-20 C1310,120 1320,220 1316,300" stroke="{OL}" stroke-width="74" stroke-linecap="round" fill="none"/>'
    s += f'<path d="M1300,-20 C1310,120 1320,220 1316,300" stroke="{TT_COAT}" stroke-width="64" stroke-linecap="round" fill="none"/>'
    for dx in (-22, -7, 8, 22):
        d = f"M{1316+dx*0.6},320 C{1316+dx},350 {1320+dx*0.8},380 {1314+dx*0.4},400"
        s += f'<path d="{d}" stroke="{OL}" stroke-width="15" stroke-linecap="round" fill="none"/><path d="{d}" stroke="{GREY}" stroke-width="9" stroke-linecap="round" fill="none"/>'
    s += shaded("M1290,296 C1286,330 1302,340 1316,340 C1334,340 1344,330 1340,296 Z", GREY, GREYS, sw=5)
    lx, ly = 1316, 500
    s += line(f"M{lx},380 L{lx},{ly-60}", 4, "#2b2b33")
    s += f'<path d="M{lx-34},{ly-60} L{lx+34},{ly-60} L{lx+42},{ly-44} L{lx-42},{ly-44}Z" fill="#2b2b33" stroke="{OL}" stroke-width="4"/>'
    s += f'<rect x="{lx-36}" y="{ly-44}" width="72" height="104" rx="10" fill="#ffd24a" stroke="{OL}" stroke-width="5"/>'
    s += f'<path d="M{lx},{ly-22} C{lx-14},{ly+6} {lx-8},{ly+30} {lx},{ly+34} C{lx+8},{ly+30} {lx+14},{ly+6} {lx},{ly-22}Z" fill="#ff7a1a"/>'
    s += f'<rect x="{lx-40}" y="{ly+58}" width="80" height="14" rx="4" fill="#2b2b33" stroke="{OL}" stroke-width="4"/>'
    s += "</g>"
    s += darkness([(1180, 600, 760, 560), (640, 650, 300, 240), (720, 400, 220, 260)], op=0.80)
    s += glow(1316, 500, 340, "#ffb02e", 0.42)
    s += f'<rect x="{lx-36}" y="{ly-44}" width="72" height="104" rx="10" fill="#ffe08a" opacity="0.5"/>'
    s += sets.rain(220, 13, "#8fb0e0", 0.22)
    s += finish()
    return page(s)

HSETS = dict(h1_platform=h_platform, h2_notice=h_notice, h3_train=h_train, h4_tt=h_tt)

if __name__ == "__main__":
    for k, f in HSETS.items():
        (HERE / f"{k}.html").write_text(f())
    print("ok")
