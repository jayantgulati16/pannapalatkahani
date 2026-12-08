"""DO WAQT, EK RAAT — PART 1 storyboard (6 key frames, semi-real look). Script approved by Jayant 8 Dec ("han").
python3 board.py -> p1..p6.html + board.html ; node ../../yt-platform0/shot.cjs *.html
"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import real as R

FONTFIX = ("../yt-platform0/fonts/", "../../yt-platform0/fonts/")


def blurf(sd):
    i = R.uid("b")
    R.DEFS.append(f'<filter id="{i}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{sd}"/></filter>')
    return f'filter="url(#{i})"'


def glowe(x, y, rx, ry, col, op):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{R.rg([(0, col, op), (1, col, 0)], 0.5, 0.5, 0.5)}"/>'


def hud(text, x=60, y=90, col="#7ff6ff", size=40):
    return (f'<text x="{x}" y="{y}" font-family="KalamL" font-weight="700" font-size="{size}" fill="{col}" '
            f'stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="2">{text}</text>')


def sub(text):
    return (f'<text x="960" y="1020" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="46" fill="#fff" '
            f'stroke="#000" stroke-width="8" paint-order="stroke">{text}</text>')


def place(ch, x, top, zoom, y0=40):
    return f'<g transform="translate({x},{y0 - top*zoom}) scale({zoom})" filter="url(#paint)">{ch}</g>'


def vignette(op=0.6):
    return f'<rect width="1920" height="1080" fill="{R.rg([(0, "#000000", 0), (0.65, "#000000", 0.05), (1, "#000000", op)], 0.5, 0.5, 0.75)}"/>'


# ------------------------------------------------------------------ sets
def corridor():
    s = f'<rect width="1920" height="1080" fill="{R.lg("#2a3a48", "#3e5262", "#141c24", horiz=False)}"/>'
    s += '<rect x="0" y="760" width="1920" height="320" fill="#1c252e"/>'
    for x in range(-200, 2100, 260):
        s += f'<line x1="{x}" y1="1080" x2="{960 + (x-960)*0.25}" y2="760" stroke="#2a3540" stroke-width="4"/>'
    for x in (180, 1740):
        s += f'<rect x="{x-60}" y="40" width="120" height="16" rx="8" fill="#fff6dc"/>' + glowe(x, 60, 260, 120, "#fff1c4", 0.35)
    # Lab-4 door behind (centre-right), blast light through porthole + gaps
    s += f'<rect x="1060" y="150" width="520" height="640" rx="12" fill="{R.lg("#5a6672", "#8a96a2", "#2a323a")}" stroke="#141a20" stroke-width="10"/>'
    s += '<circle cx="1320" cy="330" r="80" fill="#0b1420" stroke="#2a323a" stroke-width="20"/>'
    s += glowe(1320, 330, 260, 260, "#ff3a3a", 0.75) + glowe(1320, 330, 140, 140, "#7ff6ff", 0.8)
    s += f'<rect x="1060" y="780" width="520" height="14" fill="#ff5a3a" opacity="0.9"/>' + glowe(1320, 800, 420, 60, "#ff5a3a", 0.6)
    s += '<text x="1320" y="560" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="60" fill="#ffb02e">LAB-4</text>'
    return f'<g {blurf(4)}>{s}</g>'


def basement(snow_t=0.0, bulb=True):
    s = f'<rect width="1920" height="1080" fill="{R.lg("#3a2a22", "#5a4232", "#1a120e", horiz=False)}"/>'
    for y in range(0, 1080, 54):  # old stone/brick wall
        off = 60 if (y // 54) % 2 else 0
        for x in range(-off, 1920, 120):
            s += f'<rect x="{x+3}" y="{y+3}" width="114" height="48" rx="6" fill="#4a3628" opacity="0.55"/>'
    # window with snow (left)
    s += '<rect x="160" y="150" width="520" height="380" rx="8" fill="#0e1a2e" stroke="#2a1c14" stroke-width="22"/>'
    s += '<line x1="420" y1="150" x2="420" y2="530" stroke="#2a1c14" stroke-width="14"/><line x1="160" y1="340" x2="680" y2="340" stroke="#2a1c14" stroke-width="14"/>'
    s += '<path d="M170,470 C260,430 340,460 420,420 C500,400 600,440 670,410 L670,520 L170,520 Z" fill="#dfe8f4" opacity="0.85"/>'
    for k in range(60):
        x = 170 + (k * 97) % 500
        y = 160 + (k * 53 + snow_t * 40) % 360
        s += f'<circle cx="{x}" cy="{y:.0f}" r="{2 + k % 3}" fill="#ffffff" opacity="0.85"/>'
    s += '<rect x="150" y="520" width="540" height="30" fill="#3a2a1e"/>'
    # server rack (right)
    s += '<rect x="1500" y="180" width="300" height="720" rx="10" fill="#14161c" stroke="#05060a" stroke-width="8"/>'
    for y in range(210, 880, 44):
        s += f'<rect x="1520" y="{y}" width="260" height="34" rx="4" fill="#1e2128"/>'
        for k in range(5):
            c = ("#5ff3ff", "#7ed957", "#ffb02e")[(y // 44 + k) % 3]
            s += f'<circle cx="{1540 + k*22}" cy="{y+17}" r="4" fill="{c}"/>'
    s += '<rect x="0" y="880" width="1920" height="200" fill="#20160f"/>'
    if bulb:
        s += '<line x1="960" y1="0" x2="960" y2="120" stroke="#111" stroke-width="4"/><circle cx="960" cy="140" r="26" fill="#ffe7a8"/>'
        s += glowe(960, 140, 700, 520, "#ffb860", 0.42)
    s += glowe(450, 340, 360, 260, "#9ec8ff", 0.18)
    return f'<g {blurf(4)}>{s}</g>'


def helmet_rig(x, y, sc=1.0):
    g = f'<g transform="translate({x},{y}) scale({sc})">'
    g += R.helmet()
    return g + "</g>"


def helmet_on(head_y, sc):
    """glass helmet worn on the head (in character-local coords)"""
    g = R.P_(f"M-150,{head_y+120} C-180,{head_y-260} 180,{head_y-260} 150,{head_y+120} Z",
             R.rg([(0, "#ffffff", 0.35), (0.6, "#bff6ff", 0.15), (1, "#5ff3ff", 0.35)], 0.35, 0.3, 0.8), "#7ff6ff", 4)
    g += R.L_(f"M-100,{head_y-150} C-60,{head_y-190} 0,{head_y-200} 50,{head_y-186}", "#ffffff", 9, 0.5)
    g += R.P_(f"M-160,{head_y+110} L160,{head_y+110} L150,{head_y+150} L-150,{head_y+150} Z", R.lg("#b8743a", "#e0a060", "#7a4a22"), R.OLC, 3)
    for k, xx in enumerate((-120, -60, 60, 120)):
        g += R.L_(f"M{xx},{head_y+150} C{xx*1.6},{head_y+260} {xx*2.6},{head_y+300} {xx*3.4},{head_y+520}", "#7a4220", 10)
        g += R.L_(f"M{xx},{head_y+150} C{xx*1.6},{head_y+260} {xx*2.6},{head_y+300} {xx*3.4},{head_y+520}", "#d98a4a", 6)
    return g


# ------------------------------------------------------------------ panels
def p1():
    R.EX["_p"] = dict(R.EX["panic"]); R.EX["_p"].update(look=(4, 0))
    s = corridor()
    s += place(R.raghav25("_p", cups=False), 760, -1735, 0.95, 60)
    # cups falling, coffee splash
    for cx, cy, rot in ((520, 760, -35), (1000, 820, 50)):
        s += f'<g transform="translate({cx},{cy}) rotate({rot}) scale(0.95)">{R.cup(0, 0)}</g>'
    s += R.P_("M430,860 C470,830 520,850 560,880 C540,900 470,905 430,860 Z", "#6a3a1e", None, 0, 0.85)
    for k in range(7):
        s += f'<circle cx="{560 + k*35}" cy="{840 - (k%3)*30}" r="{6 + k%3*3}" fill="#7a4424" opacity="0.85"/>'
    s += glowe(1320, 330, 900, 700, "#ff3a3a", 0.22)
    s += vignette()
    s += hud("19 DEC 2025 • 10:15 PM") + sub("\"तारा!!\"")
    return s


def p2():
    s = basement(0.3)
    s += place(R.raghav35("tired"), 1060, -1720, 1.55, 40)
    # wrist insert
    ins = f'<svg x="120" y="560" width="340" height="340" viewBox="{206-120} {-930-120} 240 240" overflow="hidden"><g filter="url(#paint)">{R.raghav35("tired")}</g></svg>'
    s += f'<circle cx="290" cy="730" r="176" fill="#1a1210" stroke="#ffb02e" stroke-width="6"/>'
    s += f'<g clip-path="url(#wclip)">{ins}</g>'
    R.DEFS.append('<clipPath id="wclip"><circle cx="290" cy="730" r="170"/></clipPath>')
    s += vignette(0.5)
    s += hud("SHIMLA • DECEMBER 2035", col="#ffd24a") + sub("\"दस साल पहले, इसी रात… मैंने अपनी बीवी को खोया था।\"")
    return s


def p3():
    s = basement(1.2)
    s += '<rect width="1920" height="1080" fill="#050a14" opacity="0.72"/>'
    # orbit HUD
    s += glowe(1180, 560, 520, 520, "#2a6aff", 0.25)
    s += '<circle cx="1180" cy="560" r="330" fill="none" stroke="#5ff3ff" stroke-width="3" stroke-dasharray="14 12" opacity="0.8"/>'
    earth = R.rg([(0, "#6ac8ff", 1), (0.55, "#1e6ab8", 1), (1, "#0a2a5a", 1)], 0.38, 0.35, 0.7)
    s += f'<circle cx="1440" cy="350" r="110" fill="{earth}"/>'
    s += '<path d="M1380,300 C1410,280 1450,300 1440,330 C1420,350 1390,340 1380,300 Z M1460,380 C1490,370 1520,390 1500,420 C1480,430 1460,410 1460,380 Z" fill="#4aa84a" opacity="0.9"/>'
    s += '<circle cx="1180" cy="560" r="60" fill="#ffd24a"/>' + glowe(1180, 560, 160, 160, "#ffd24a", 0.6)
    s += '<path d="M1500,230 C1560,280 1590,340 1590,400" fill="none" stroke="#ffb02e" stroke-width="6" marker-end="url(#arr)"/>'
    R.DEFS.append('<marker id="arr" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#ffb02e"/></marker>')
    s += hud("30 km/sec →", 1610, 300, "#ffb02e", 44)
    # tiny falling human left behind
    s += f'<g transform="translate(1300,190) rotate(-30) scale(0.09)">{R.raghav35("panic")}</g>'
    s += hud("1 सेकंड पीछे = 30 km पीछे", 1240, 160, "#ff6a6a", 36)
    s += vignette(0.5)
    s += sub("\"…और तुम स्पेस में गिर के मर जाओगे।\"")
    return s


def p4():
    s = basement(2.0)
    s += helmet_rig(1420, 900, 1.05)
    s += place(R.raghav35("calm"), 600, -1720, 1.2, 60)
    s += vignette(0.5)
    s += hud("KSHAN-SETU • 12:00", 1180, 90, "#7ff6ff") + sub("\"क्षण-सेतु। सिर्फ़ 12 मिनट।\"")
    return s


def p5():
    s = basement(2.6)
    s += '<rect width="1920" height="1080" fill="#000" opacity="0.35"/>'
    # glass screen + sticky note close-up
    s += f'<rect x="260" y="80" width="1400" height="900" rx="20" fill="{R.lg("#0d2030", "#163448", "#08131c")}" stroke="#30404e" stroke-width="16"/>'
    for k in range(8):
        s += f'<line x1="300" y1="{140 + k*100}" x2="1620" y2="{140 + k*100}" stroke="#1e4a62" stroke-width="2" opacity="0.6"/>'
    s += R.L_("M320,160 L1600,940", "#ffffff", 3, 0.08) + R.L_("M420,140 L1640,860", "#ffffff", 2, 0.06)
    s += '<g transform="translate(960,520) rotate(-2.5)">'
    s += '<rect x="-430" y="-330" width="860" height="660" fill="#ffe36a" stroke="#c9a21a" stroke-width="3"/>'
    s += '<rect x="-430" y="-330" width="860" height="70" fill="#f5d24a"/>'
    s += '<path d="M330,330 L430,330 L430,230 Z" fill="#e8c340"/>'
    lines = ["मैं 2035 का तुम हूँ।", "घबराना मत।", "सिर्फ़ 12 मिनट के लिए", "हमारी यादें स्वैप हुई हैं।",
             "दरवाज़ा मत खोलना,", "किसी फ़ाइल को हाथ मत लगाना।", "मैं तारा को बचाकर लौट रहा हूँ।"]
    for k, t in enumerate(lines):
        s += f'<text x="-380" y="{-220 + k*78}" font-family="Kalam" font-weight="700" font-size="56" fill="#1a1a3a">{t}</text>'
    s += '<text x="380" y="300" text-anchor="end" font-family="Kalam" font-weight="400" font-size="40" fill="#1a1a3a">— राघव</text>'
    s += '</g>'
    # marker
    s += '<g transform="translate(1500,900) rotate(-30)"><rect x="-20" y="-160" width="40" height="230" rx="10" fill="#1a1a1a"/><rect x="-20" y="-160" width="40" height="60" rx="10" fill="#2a5fd0"/></g>'
    s += vignette(0.55)
    return s


def p6():
    s = basement(3.0, bulb=False)
    s += '<rect width="1920" height="1080" fill="#050508" opacity="0.4"/>'
    R.EX["_q"] = dict(R.EX["hopecry"]); R.EX["_q"].update(tears=False, lid=0.22, mouth="tight", brow=(-6, 2))
    ch = R.raghav35("_q") + helmet_on(-1556, 1)
    s += place(ch, 760, -1760, 1.45, 30)
    s += glowe(1450, 900, 520, 260, "#ff2a3a", 0.55)
    # timer + red button
    s += '<rect x="1180" y="140" width="640" height="220" rx="16" fill="#0b0e14" stroke="#2a3a4a" stroke-width="8"/>'
    s += '<text x="1500" y="230" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="56" fill="#ff4a5c">19 DEC 2025</text>'
    s += '<text x="1500" y="320" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="76" fill="#ff4a5c">10:05 PM</text>'
    s += f'<ellipse cx="1460" cy="900" rx="230" ry="70" fill="#2a2a30" stroke="#111" stroke-width="6"/>'
    s += f'<path d="M1300,890 C1300,760 1620,760 1620,890 Z" fill="{R.rg([(0, "#ff8a8a", 1), (0.5, "#e01a2a", 1), (1, "#7a0a14", 1)], 0.4, 0.3, 0.8)}" stroke="#3a0408" stroke-width="5"/>'
    s += R.L_("M1360,820 C1400,790 1450,780 1500,786", "#ffffff", 8, 0.5)
    s += vignette(0.55)
    s += sub("\"रुको, तारा… मैं आ रहा हूँ।\"")
    return s


PANELS = [
    (p1, "1 · 0:00–0:08", "हुक: लैब-4 में धमाका, कप गिरे, \"तारा!!\" (कलाई जलती है)"),
    (p2, "2 · 0:08–0:20", "2035 बेसमेंट, बर्फ़ · जली कलाई → थका चेहरा"),
    (p3, "3 · 0:20–0:40", "साइंस 15 सेकंड में: धरती 30 km/sec आगे"),
    (p4, "4 · 0:40–1:00", "क्षण-सेतु रिवील: हेलमेट + ताँबे के तार"),
    (p5, "5 · 1:00–1:20", "स्टिकी नोट: \"मैं 2035 का तुम हूँ…\""),
    (p6, "6 · 1:20–1:30", "10:05 PM सेट · हेलमेट · लाल बटन → CLICK"),
]


def page(svg):
    return R.page(svg).replace(*FONTFIX)


if __name__ == "__main__":
    for k, (fn, _, _) in enumerate(PANELS, 1):
        R.DEFS.clear()
        (HERE / f"p{k}.html").write_text(page(fn()))
    print("ok")
