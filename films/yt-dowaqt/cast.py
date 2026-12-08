"""DO WAQT, EK RAAT — cast in the PLATFORM 0 flat 2D cel look (approved long-video look).
Reuses helpers from films/yt-platform0/cast.py.  python3 cast.py -> sheet1.html + sheet2.html; node ../yt-platform0/shot.cjs sheet*.html
"""
import sys, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "yt-platform0"))
import cast as C
from cast import OL, shaded, flat, line, tube, hand, head, ground_shadow, sneaker, glow, label, EXPR

# extra expressions
EXPR.update({
    "tired":    (dict(sc=0.95, iris=10, lid=0.38), (-40, -32), "flat", ()),
    "hopecry":  (dict(sc=0.95, iris=10, lid=0.22, wet=True), (-44, -32), "soft", ("tears",)),
    "panic":    (dict(sc=1.22, iris=7), (-50, -34), "open", ("sweat",)),
    "confused": (dict(sc=1.0, iris=9, lid=0.12, look=(5, -2), wet=True), (-36, -46), "neutral", ("tears",)),
    "calm":     (dict(sc=0.95, iris=10, lid=0.3, wet=True), (-40, -36), "flat", ()),
    "broken":   (dict(sc=0.92, iris=9, lid=0.35, look=(0, 2), wet=True), (-48, -30), "soft", ("tears",)),
    "teary":    (dict(sc=0.98, iris=10, lid=0.2, wet=True), (-40, -38), "soft", ("tears", "blush")),
    "bright":   (dict(sc=1.02, iris=10, lid=0.1), (-38, -40), "relief", ("blush",)),
})

# ------------------------------------------------------------------ palettes
RAGHAV35 = dict(skin="#c48a60", skinS="#9f6a45", hair="#1f1d26", hairS="#3c3a48", grey="#b9b6c4", brow="#2a2830",
                stubble=True, iris="#4a2e1f",
                sweater="#2f5a46", sweaterS="#21443a", knit="#3f7059", muffler="#d9a23a", mufflerS="#b07e22",
                pants="#4a4652", pantsS="#36333d", boot="#6a3f24", bootS="#4a2a16", scar="#8e3b34", scarL="#d98a7a")
RAGHAV25 = dict(skin="#cc9166", skinS="#a6704a", hair="#1d1b27", hairS="#3d4262", brow="#1d1b27", stubble=False,
                iris="#4a2e1f", jacket="#263a6b", jacketS="#1a2a52", jacketL="#3a5596", hoodie="#e0a63c", hoodieS="#b98426",
                tee="#f1eee6", jeans="#3b3b46", jeansS="#2a2a33", shoe="#f1eee6", shoeStripe="#e0473c")
TARA = dict(skin="#d29a6e", skinS="#ad784f", hair="#1b1520", hairS="#3e3046", brow="#1b1520", iris="#3a2518",
            coat="#f3f5f8", coatS="#c8d0dc", kurta="#c2306b", kurtaS="#962350", pal="#263a6b", palS="#1a2a52",
            badge="#2fd0e0", bindi=True, sandal="#7a3a1c")
TARA45 = dict(TARA, hairS="#a9a6b6", coat="#e6e8ec", coatS="#b8bfcb", kurta="#5b4a8a", kurtaS="#43366a",
              glasses="#6a6f80", skinS="#a8744c")


def lashes(P):
    g = ""
    for s in (-1, 1):
        g += line(f"M{54*s},-8 L{64*s},-15", 3.5) + line(f"M{48*s},-16 L{55*s},-25", 3.2)
    return g


def eyebags(P):
    g = ""
    for s in (-1, 1):
        g += line(f"M{18*s},20 C{28*s},27 {42*s},27 {52*s},19", 3, P["skinS"])
        g += line(f"M{22*s},26 C{32*s},31 {42*s},30 {48*s},26", 2, P["skinS"], 0.7)
    return g


def hair_raghav(P, grey=False):
    h = P["hair"]
    d = ("M-88,-20 C-104,-108 -50,-152 6,-148 C70,-146 108,-100 90,-22 C84,-60 70,-86 44,-92 "
         "C10,-78 -30,-70 -64,-80 C-78,-60 -84,-40 -88,-20 Z")
    g = shaded(d, h, "#0b0a10", dx=-6, dy=-10, sw=5)
    # side-swept fringe
    g += shaded("M-70,-84 C-40,-128 30,-132 70,-96 C40,-108 0,-104 -30,-82 C-44,-74 -60,-74 -70,-84 Z", h, "#0b0a10", dx=-3, dy=-5, sw=4.5)
    g += line("M-30,-126 C0,-138 34,-132 58,-116", 4.5, P["hairS"])
    for s in (-1, 1):
        g += flat(f"M{80*s},-40 L{88*s},-36 L{84*s},0 L{78*s},-6 Z", h, 3.5)
    if grey:
        for sx in (-1, 1):
            g += flat(f"M{80*sx},-60 C{90*sx},-44 {90*sx},-20 {86*sx},0 L{78*sx},-6 L{78*sx},-40 Z", P["grey"], 3.5)
            for k in range(3):
                g += line(f"M{(70-k*9)*sx},{-78-k*8} C{(78-k*9)*sx},{-62-k*8} {(82-k*9)*sx},{-50-k*8} {(82-k*8)*sx},{-36-k*6}", 3, P["grey"])
        g += line("M-6,-132 C4,-126 14,-124 26,-126", 3, P["grey"], 0.9)
    return "", g


def hair_tara(P, old=False):
    h = P["hair"]
    back = shaded("M30,-118 C76,-140 120,-106 104,-66 C92,-40 60,-46 50,-66 Z", h, "#0b0a10", dx=-6, dy=-6, sw=5)  # low bun
    back += line("M64,-118 C80,-104 86,-86 80,-70", 3, P["hairS"])
    g = shaded("M-88,-12 C-100,-110 -40,-150 0,-142 C40,-150 100,-110 88,-12 C82,-54 64,-86 38,-98 "
               "C22,-102 8,-102 2,-98 C-4,-102 -24,-102 -40,-98 C-66,-86 -82,-54 -88,-12 Z", h, "#0b0a10", dx=-5, dy=-8, sw=5)
    g += line("M0,-142 L1,-100", 3.5, "#d61f3c")  # sindoor in the parting
    g += line("M-26,-134 C-50,-122 -68,-100 -78,-66", 3.5, P["hairS"])
    g += line("M24,-134 C46,-124 62,-108 72,-84", 3.5, P["hairS"])
    # loose strand
    g += line("M-62,-84 C-72,-50 -60,-20 -70,10", 3.5, h)
    if old:
        g += line("M-14,-138 C-40,-130 -62,-110 -74,-80", 6, "#c9c6d4")
    return back, g + lashes(P)


def cup(x, y, s=1):
    g = f'<g transform="translate({x},{y})">'
    g += flat("M-20,-34 L20,-34 L15,22 L-15,22 Z", "#f4efe6", 4)
    g += flat("M-21,-10 L21,-10 L19,6 L-19,6 Z", "#8a5a3a", 3)
    g += flat("M-24,-42 L24,-42 L22,-32 L-22,-32 Z", "#3a3a44", 3.5)
    g += line("M-6,-52 C-12,-62 0,-70 -6,-82", 3, "#ffffff", 0.7) + line("M8,-52 C2,-62 14,-70 8,-80", 3, "#ffffff", 0.6)
    return g + "</g>"


def raghav35(expr="tired", P=None):
    P = P or RAGHAV35
    g = ground_shadow()
    for s in (-1, 1):
        g += tube([(44 * s, -320), (48 * s, -175), (46 * s, -50)], 64, P["pants"], P["pantsS"])
        g += shaded(f"M{(46-30)*s},-70 L{(46+30)*s},-70 L{(46+34)*s},-30 C{(46+56)*s},-24 {(46+58)*s},-4 {(46+54)*s},0 L{(46-32)*s},0 Z",
                    P["boot"], P["bootS"], sw=4.5)
        g += line(f"M{(46-30)*s},-12 L{(46+56)*s},-12", 3, P["bootS"])
    sweater = ("M-46,-562 C-84,-558 -114,-546 -122,-512 L-126,-318 C-80,-302 80,-302 126,-318 L122,-512 "
               "C114,-546 84,-558 46,-562 Z")
    g += shaded(sweater, P["sweater"], P["sweaterS"], dx=-20, dy=-6, sw=5.5)
    # cable knit
    for x in (-70, -26, 26, 70):
        for y in range(-520, -330, 26):
            g += line(f"M{x-8},{y} C{x},{y+10} {x},{y+10} {x+8},{y+20}", 3, P["knit"])
            g += line(f"M{x+8},{y} C{x},{y+10} {x},{y+10} {x-8},{y+20}", 3, P["sweaterS"])
    g += flat("M-122,-334 C-80,-318 80,-318 122,-334 L126,-306 C80,-292 -80,-292 -126,-306 Z", P["sweaterS"], 4)  # rib hem
    for x in range(-110, 120, 14):
        g += line(f"M{x},-326 L{x},-302", 2, "#18352c")
    # muffler
    g += shaded("M-70,-566 C-60,-600 60,-600 70,-566 C50,-540 -50,-540 -70,-566 Z", P["muffler"], P["mufflerS"], sw=4.5)
    g += shaded("M18,-560 L56,-556 L50,-420 L20,-424 Z", P["muffler"], P["mufflerS"], dx=-6, dy=0, sw=4)
    for x in (24, 34, 44):
        g += line(f"M{x},-424 L{x-1},-408", 3, P["mufflerS"])
    # arms: right (screen left) full sleeve, LEFT (screen right) sleeve pushed up -> scar
    g += tube([(-106, -522), (-134, -410), (-126, -300)], 50, P["sweater"], P["sweaterS"])
    g += flat("M-154,-316 L-98,-316 L-99,-294 L-153,-294 Z", P["sweaterS"], 4)
    g += hand(-126, -278, P["skin"], P["skinS"], -1)
    g += tube([(106, -522), (132, -420), (130, -380)], 50, P["sweater"], P["sweaterS"])
    g += flat("M102,-396 L160,-396 L158,-370 L104,-370 Z", P["sweaterS"], 4)  # bunched cuff
    g += tube([(130, -372), (128, -330), (126, -296)], 34, P["skin"], P["skinS"])  # bare forearm
    g += scar(127, -336, P)
    g += hand(126, -278, P["skin"], P["skinS"], 1)
    hb, hf = hair_raghav(P, grey=True)
    g += head(0, -668, P, expr, hb, hf + eyebags(P))
    return g


def scar(x, y, P, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s}) rotate(-8)">'
    g += f'<path d="M-14,-22 C-4,-30 10,-20 14,-10 C18,4 6,10 12,22 C2,28 -10,18 -12,8 C-16,-4 -22,-12 -14,-22 Z" fill="{P["scar"]}" opacity="0.92"/>'
    g += f'<path d="M-8,-16 C0,-20 6,-12 8,-4 C10,6 4,10 6,16" fill="none" stroke="{P["scarL"]}" stroke-width="3" stroke-linecap="round"/>'
    g += f'<path d="M-12,-2 C-6,0 0,-2 4,2" fill="none" stroke="{P["scarL"]}" stroke-width="2" stroke-linecap="round" opacity="0.8"/>'
    return g + "</g>"


def raghav25(expr="bright", P=None, cups=True):
    P = P or RAGHAV25
    g = ground_shadow()
    for s in (-1, 1):
        g += tube([(44 * s, -320), (48 * s, -175), (46 * s, -40)], 64, P["jeans"], P["jeansS"])
    g += shaded("M-92,-345 L92,-345 L86,-262 C40,-250 -40,-250 -86,-262 Z", P["jeans"], P["jeansS"])
    for s in (-1, 1):
        g += sneaker(46 * s, s, P["shoe"], P["shoeStripe"])
    jacket = ("M-46,-562 C-82,-558 -112,-546 -120,-514 L-124,-330 C-80,-316 80,-316 124,-330 L120,-514 "
              "C112,-546 82,-558 46,-562 Z")
    g += shaded(jacket, P["jacket"], P["jacketS"], dx=-20, dy=-6, sw=5.5)
    # hoodie under the jacket
    g += shaded("M-40,-560 L40,-560 L34,-330 L-34,-330 Z", P["hoodie"], P["hoodieS"], dx=-6, dy=0, sw=4)
    for s in (-1, 1):
        g += line(f"M{12*s},-540 L{14*s},-470", 3.5, P["tee"])
        g += f'<circle cx="{14*s}" cy="-466" r="4" fill="{P["tee"]}" stroke="{OL}" stroke-width="2"/>'
    g += flat("M-74,-560 C-62,-604 62,-604 74,-560 C48,-546 -48,-546 -74,-560 Z", P["hoodieS"], 4.5)  # hood
    g += line("M-40,-560 L-40,-330 M40,-560 L40,-330", 4, P["jacketL"])
    for s in (-1, 1):
        g += line(f"M{60*s},-420 L{96*s},-400", 4, P["jacketS"])
        g += f'<rect x="{min(70*s, 100*s)}" y="-520" width="30" height="8" rx="3" fill="{P["jacketL"]}" stroke="{OL}" stroke-width="2.5"/>'
    # arms bent, holding cups
    for s in (-1, 1):
        if cups:
            g += tube([(104 * s, -522), (128 * s, -420), (96 * s, -360)], 50, P["jacket"], P["jacketS"])
            g += flat(f"M{(96-26)*s},-372 L{(96+26)*s},-372 L{(96+24)*s},-350 L{(96-24)*s},-350 Z", P["jacketS"], 4)
            g += hand(96 * s, -344, P["skin"], P["skinS"], s)
            g += cup(96 * s, -304)
        elif s == 1:  # left sleeve pushed up: clean wrist
            g += tube([(106, -522), (132, -420), (130, -380)], 50, P["jacket"], P["jacketS"])
            g += flat("M102,-396 L160,-396 L158,-370 L104,-370 Z", P["jacketS"], 4)
            g += tube([(130, -372), (128, -330), (126, -296)], 34, P["skin"], P["skinS"])
            g += hand(126, -278, P["skin"], P["skinS"], 1)
        else:
            g += tube([(104 * s, -522), (132 * s, -410), (124 * s, -300)], 50, P["jacket"], P["jacketS"])
            g += hand(124 * s, -278, P["skin"], P["skinS"], s)
    # clean left wrist tag
    hb, hf = hair_raghav(P, grey=False)
    g += head(0, -668, P, expr, hb, hf)
    return g


def tara(expr="calm", P=None, old=False):
    P = P or TARA
    g = ground_shadow(130)
    for s in (-1, 1):
        g += tube([(34 * s, -300), (38 * s, -170), (36 * s, -40)], 54, P["pal"], P["palS"])
        g += f'<path d="M{36*s-24},-12 L{36*s+30},-12 C{36*s+40},-6 {36*s+40},0 {36*s+30},2 L{36*s-26},2Z" fill="{P["sandal"]}" stroke="{OL}" stroke-width="3"/>'
    # kurta
    g += shaded("M-40,-556 C-80,-548 -100,-530 -104,-500 L-112,-250 C-60,-236 60,-236 112,-250 L104,-500 C100,-530 80,-548 40,-556 Z",
                P["kurta"], P["kurtaS"], dx=-14, dy=-6, sw=5)
    for x in range(-90, 100, 30):
        g += f'<circle cx="{x}" cy="-270" r="4" fill="#ffd24a" opacity="0.9"/>'
    # lab coat (open)
    for s in (-1, 1):
        d = (f"M{44*s},-558 C{86*s},-552 {112*s},-540 {118*s},-508 L{132*s},-220 L{40*s},-212 L{30*s},-420 L{22*s},-540 Z")
        g += shaded(d, P["coat"], P["coatS"], dx=-10 * s, dy=-6, sw=5)
        g += line(f"M{64*s},-330 L{108*s},-330 L{110*s},-280 L{66*s},-280 Z", 3.5, P["coatS"])  # pocket
        g += flat(f"M{22*s},-546 L{48*s},-556 L{56*s},-480 L{34*s},-470 Z", P["coatS"], 4)  # lapel
    # mangalsutra + V neck
    g += flat("M-22,-556 L0,-512 L22,-556 Z", P["skin"], 3.5)
    g += line("M-22,-552 C-14,-528 14,-528 22,-552", 2.5, "#1a1a1a")
    g += '<path d="M0,-528 L-5,-518 L0,-508 L5,-518 Z" fill="#e8c04a" stroke="#15121c" stroke-width="2"/>'
    # ID badge
    g += line("M-30,-550 L-62,-430", 3, P["badge"])
    g += f'<rect x="-82" y="-432" width="40" height="52" rx="5" fill="#fff" stroke="{OL}" stroke-width="3"/>'
    g += f'<rect x="-76" y="-424" width="28" height="18" rx="2" fill="{P["badge"]}"/>'
    g += '<text x="-62" y="-390" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="11" fill="#15121c">HCRI</text>'
    for s in (-1, 1):
        g += tube([(98 * s, -520), (122 * s, -410), (114 * s, -300)], 46, P["coat"], P["coatS"])
        g += flat(f"M{(114-26)*s},-312 L{(114+26)*s},-312 L{(114+25)*s},-294 L{(114-25)*s},-294 Z", P["coatS"], 4)
        g += hand(114 * s, -278, P["skin"], P["skinS"], s)
    if old:  # 2045: quantum watch on the left wrist
        g += f'<rect x="96" y="-300" width="36" height="26" rx="6" fill="#0b1420" stroke="{OL}" stroke-width="3"/>'
        g += '<text x="114" y="-281" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="13" fill="#5ff3ff">09:42</text>'
        g += glow(114, -287, 40, "#5ff3ff", 0.45)
    hb, hf = hair_tara(P, old)
    g += head(0, -664, P, expr, hb, hf, sc=0.93)
    return g


def helmet():
    g = ground_shadow(110)
    g += shaded("M-70,0 L70,0 L52,-120 L-52,-120 Z", "#3a3f52", "#272b3a", sw=4.5)  # stand
    g += flat("M-90,-120 L90,-120 L80,-150 L-80,-150 Z", "#b8743a", 4)
    g += glow(0, -250, 150, "#5ff3ff", 0.35)
    g += f'<path d="M-96,-150 C-110,-330 110,-330 96,-150 Z" fill="#bff6ff" fill-opacity="0.25" stroke="#5ff3ff" stroke-width="5"/>'
    g += line("M-60,-280 C-30,-300 10,-304 40,-292", 6, "#ffffff", 0.6)
    for k, x in enumerate((-80, -40, 0, 40, 80)):
        g += line(f"M{x},-160 C{x*1.6},-200 {x*2.4},-120 {x*2.8},{-40+k*6}", 6, "#c9773a")
        g += line(f"M{x},-160 C{x*1.6},-200 {x*2.4},-120 {x*2.8},{-40+k*6}", 2, "#ffcf9a", 0.7)
    for x in (-50, 0, 50):
        g += f'<circle cx="{x}" cy="-170" r="7" fill="#5ff3ff" stroke="{OL}" stroke-width="2.5"/>'
    g += f'<rect x="-34" y="-96" width="68" height="40" rx="5" fill="#0b1420" stroke="{OL}" stroke-width="3"/>'
    g += '<text x="0" y="-70" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="18" fill="#ff4a5c">12:00</text>'
    return g


def page(svg):
    return C.page(svg).replace("url(fonts/", "url(../yt-platform0/fonts/")


def bg(title):
    s = C.bg(title=title)
    return s.replace("Panna Palat · YouTube Long #1", "Panna Palat · YouTube Long #2")


def sheet1():
    s = bg("दो वक़्त, एक रात · किरदार")
    floor = 900
    items = [
        (220, 0.7, raghav35("tired"), "#2fb3c4", "राघव · 2035", "34 साल · थका चेहरा, सफ़ेद होते बाल", "बाईं कलाई पर जलने का निशान"),
        (590, 0.7, raghav25("bright"), "#ffb02e", "राघव · 2025", "24 साल · फ़्रेश, जैकेट + हुडी", "कलाई साफ़ · दो कॉफ़ी कप"),
        (960, 0.72, tara("bright"), "#ff5d8f", "तारा · 2025", "राघव की बीवी · लैब कोट", "सिंदूर, मंगलसूत्र, HCRI बैज"),
        (1330, 0.72, tara("calm", TARA45, old=True), "#b07cff", "तारा · 2045", "44 साल · सफ़ेद लट, चश्मा", "फ़्लैशबैक/होलोग्राम · क्वांटम घड़ी"),
        (1700, 0.82, helmet(), "#5ff3ff", "क्षण-सेतु", "Kshan-Setu (prop)", "काँच का हेलमेट + ताँबे के तार"),
    ]
    for x, sc, g, col, hi, en, sub in items:
        s += glow(x, floor - 280, 230, col, 0.22)
        s += f'<g transform="translate({x},{floor}) scale({sc})">{g}</g>'
        s += label(x, floor + 60, hi, en, sub=sub, size=34)
    return page(s)


def crop(g, cx, cy, w, h, sc):
    return f'<svg width="{w}" height="{h}" viewBox="{cx - w/2/sc} {cy - h/2/sc} {w/sc} {h/sc}" overflow="hidden">{g}</svg>'


def sheet2():
    s = bg("दो वक़्त, एक रात · चेहरे")
    rows = [
        [(raghav35("tired"), -668, "2035 राघव", "थका · 10 साल का दर्द", "#2fb3c4"),
         (raghav35("hopecry"), -668, "2035 राघव", "आँसुओं में मुस्कान · अलविदा", "#2fb3c4"),
         (raghav25("panic", cups=False), -668, "2025 राघव (2035 में)", "\"तारा को क्या हुआ?!\"", "#ffb02e"),
         (raghav25("confused", cups=False), -668, "2025 राघव · अंत", "बिना वजह के आँसू", "#ffb02e")],
        [(tara("calm"), -664, "तारा (2045 की यादें)", "शांत, दर्द भरी आँखें", "#ff5d8f"),
         (tara("broken"), -664, "तारा", "टूटी मुस्कान · \"मैंने खुद दरवाज़ा लॉक किया\"", "#ff5d8f"),
         (tara("teary"), -664, "2025 तारा · अंत", "\"मुझे भी ऐसा ही लग रहा है\"", "#ff5d8f"),
         (None, 0, "कलाई = पहचान", "2035: निशान · 2025: साफ़", "#ff4a5c")],
    ]
    cols = [140, 590, 1040, 1490]
    for r, row in enumerate(rows):
        y0 = 120 + r * 470
        for c, (g, cy, hi, sub, accent) in enumerate(row):
            x0 = cols[c]
            s += f'<rect x="{x0}" y="{y0}" width="380" height="360" rx="22" fill="#1b2340" stroke="{accent}" stroke-width="4"/>'
            if g is None:  # wrist comparison
                a = crop(raghav35("tired"), 128, -320, 175, 330, 1.25)
                b = crop(raghav25("bright", cups=False), 124, -320, 175, 330, 1.25)
                s += f'<g transform="translate({x0+10},{y0+10})">{a}</g><g transform="translate({x0+195},{y0+10})">{b}</g>'
                s += f'<text x="{x0+97}" y="{y0+334}" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="22" fill="#ff8a8a">2035</text>'
                s += f'<text x="{x0+282}" y="{y0+334}" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="22" fill="#8affc1">2025</text>'
                s += f'<line x1="{x0+190}" y1="{y0+20}" x2="{x0+190}" y2="{y0+310}" stroke="#3a4570" stroke-width="3"/>'
            else:
                s += f'<g transform="translate({x0+10},{y0+10})">{crop(g, 0, cy + 10, 360, 340, 0.92)}</g>'
            s += label(x0 + 190, y0 + 400, hi, sub, size=30)
    return page(s)


if __name__ == "__main__":
    (HERE / "sheet1.html").write_text(sheet1())
    (HERE / "sheet2.html").write_text(sheet2())
    print("ok")
