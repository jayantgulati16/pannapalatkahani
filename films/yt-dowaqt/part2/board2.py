"""DO WAQT, EK RAAT — PART 2 storyboard (script approved by Jayant 8 Dec: "approve").
1 newspaper "andar se band kyun?" · 2 blue memory tunnel · 3 2025 corridor, clean wrist, 10:05 · 4 young mind in the old body sees
his face in the dark monitor · 5 countdown 11:18 + "Tara ko kya hua?!" · 6 10:06 porthole: Tara alive, back turned, door opens.
python3 board.py -> p1..p6.html ; node ../../yt-platform0/shot.cjs p*.html
"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "part1"))
import real as R
import board as B
import film2 as F2

glowe, hud, sub, place, vignette = B.glowe, B.hud, B.sub, B.place, B.vignette


def tara_back(old=False):
    """Tara seen from behind: coat back, palazzo, hair + low bun (feet at 0,0)."""
    S = R.TARA45 if old else R.TARA
    g = R.shadow(150)
    for s in (-1, 1):
        g += R.P_(f"M{8*s},-860 L{110*s},-860 C{128*s},-560 {140*s},-260 {150*s},-20 L{20*s},-20 C{20*s},-300 {16*s},-600 {8*s},-860 Z", R.lg(S["pal"]), R.OLC, 2.5)
    coat = ("M-66,-1322 C-130,-1316 -170,-1298 -178,-1254 L-192,-1000 C-204,-800 -214,-640 -222,-500 "
            "L222,-500 C214,-640 204,-800 192,-1000 L178,-1254 C170,-1298 130,-1316 66,-1322 Z")
    g += R.P_(coat, R.lg(S["coat"], "#ffffff", "#b9c1cf", rim="#a8e8f0"), R.OLC, 2.6)
    g += R.L_("M0,-1300 L0,-760", "#b4bdcc", 2.4, 0.7)                      # back seam
    g += R.L_("M0,-760 L0,-500", "#9aa3b2", 3, 0.9)                          # vent
    g += R.L_("M-120,-900 C-40,-880 40,-880 120,-900", "#b4bdcc", 3, 0.6)    # belt
    for s in (-1, 1):
        g += R.P_(R.limb((146 * s, -1274), (190 * s, -1030), (198 * s, -800), 80, 64), R.lg(S["coat"], "#ffffff", "#b9c1cf"), R.OLC, 2.5)
        g += R.hand(198 * s, -792, S, s, sc=0.92)
    # neck + head from behind
    hd = '<g transform="translate(0,-1478) scale(0.94)">'
    hd += R.P_("M-40,80 L-44,190 C-20,204 20,204 44,190 L40,80 Z", R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.5)
    for s in (-1, 1):
        hd += R.P_(f"M{88*s},-14 C{106*s},-24 {112*s},6 {104*s},30 C{100*s},46 {92*s},52 {84*s},48 Z", S["skin"], R.OLC, 2.5)
        hd += f'<circle cx="{94*s}" cy="58" r="5" fill="#e8c04a"/>'
    hair = R.lg(S["hair"], S["hairL"], "#07060a", horiz=False)
    hd += R.P_("M0,-150 C70,-150 104,-100 96,-20 C94,40 80,80 40,96 L-40,96 C-80,80 -94,40 -96,-20 C-104,-100 -70,-150 0,-150 Z", hair, R.OLC, 2.5)
    for k in range(10):
        x = -70 + k * 15
        hd += R.L_(f"M{x*0.3:.0f},-146 C{x*0.8:.0f},-90 {x:.0f},-20 {x*0.6:.0f},70", S["hairL"], 1.4, 0.25)
    hd += R.P_("M-46,60 C-60,120 -20,150 20,146 C62,140 64,96 44,66 Z", hair, R.OLC, 2.5)   # bun
    hd += R.L_("M-36,90 C-14,112 16,114 38,98", S["hairL"], 2, 0.5)
    hd += "</g>"
    return g + hd


def newspaper(t=0.0):
    s = B.basement(t, bulb=True) + '<rect width="1920" height="1080" fill="#000" opacity="0.25"/>'
    s += '<g transform="translate(980,500) rotate(-3)">'
    s += f'<rect x="-520" y="-380" width="1040" height="760" fill="{R.lg("#e8dcc0", "#f4ecd8", "#c8b890")}" stroke="#8a7a5a" stroke-width="3"/>'
    s += '<text x="-480" y="-310" font-family="Kalam" font-weight="700" font-size="34" fill="#3a3020">हिम समाचार · शिमला · 20 दिसंबर 2025</text>'
    s += '<line x1="-490" y1="-290" x2="490" y2="-290" stroke="#3a3020" stroke-width="3"/>'
    s += '<text x="-480" y="-215" font-family="Kalam" font-weight="700" font-size="64" fill="#1a1410">क्रायो-लैब में धमाका,</text>'
    s += '<text x="-480" y="-140" font-family="Kalam" font-weight="700" font-size="64" fill="#1a1410">वैज्ञानिक तारा की मौत</text>'
    s += '<rect x="-480" y="-100" width="380" height="300" fill="#2a2a2a"/>'
    s += glowe(-290, 50, 200, 150, "#ff8a3a", 0.6)
    s += '<text x="-290" y="225" text-anchor="middle" font-family="Kalam" font-size="24" fill="#3a3020">लैब-4 का जला हुआ दरवाज़ा</text>'
    lines = ["पुलिस के अनुसार लैब-4 का", "स्टील दरवाज़ा धमाके से जाम", "हो गया था। पति राघव बाहर", "बच गए, पर दरवाज़ा नहीं खुला।"]
    for k, ln in enumerate(lines):
        s += f'<text x="-70" y="{-60 + k*52}" font-family="Kalam" font-size="36" fill="#2a2418">{ln}</text>'
    s += '<rect x="-80" y="-102" width="560" height="0" />'
    # red marker circle around "जाम"
    s += R.L_("M300,-10 C320,-50 420,-50 440,-10 C450,30 300,40 300,-10 Z", "#d01a2a", 6, 0.9)
    s += '<text x="200" y="300" font-family="Kalam" font-weight="700" font-size="60" fill="#d01a2a" transform="rotate(-6 200 300)">अंदर से?</text>'
    s += '</g>'
    for x, y in ((470, 130), (1480, 140)):
        s += f'<circle cx="{x}" cy="{y}" r="12" fill="#c8102e" stroke="#5a0410" stroke-width="3"/>'
    return s


def tunnel(t=0.0):
    s = '<rect width="1920" height="1080" fill="#02060e"/>'
    for k in range(14):
        r = ((k * 90 + t * 260) % 1300)
        s += f'<circle cx="960" cy="540" r="{r:.0f}" fill="none" stroke="#5ff3ff" stroke-width="{2 + r/160:.1f}" opacity="{max(0, 0.7 - r/1500):.2f}"/>'
    s += glowe(960, 540, 420, 420, "#bff9ff", 0.6)
    # memory shards
    shards = [("photo", -520, -260, -14), ("port", 520, -220, 10), ("snow", -560, 250, 8), ("clock", 560, 260, -8)]
    for kind, dx, dy, rot in shards:
        g = f'<g transform="translate({960+dx},{540+dy}) rotate({rot}) scale(0.9)" opacity="0.9">'
        g += '<rect x="-170" y="-120" width="340" height="240" rx="10" fill="#0b1824" stroke="#7ff6ff" stroke-width="4"/>'
        if kind == "photo":
            g += f'<rect x="-150" y="-100" width="300" height="200" fill="{R.rg([(0, "#ffe2b0", 1), (1, "#c88a5a", 1)], 0.5, 0.3, 0.9)}"/>'
            g += '<text x="0" y="10" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="32" fill="#5a3a1a">राघव ❤ तारा</text>'
        elif kind == "port":
            g += '<circle cx="0" cy="0" r="90" fill="#c8401a" stroke="#8a96a2" stroke-width="18"/>' + glowe(0, 0, 90, 90, "#ffb050", 0.8)
        elif kind == "snow":
            g += '<rect x="-150" y="-100" width="300" height="200" fill="#0e1a2e"/>'
            for k in range(30):
                g += f'<circle cx="{-140 + (k*53)%280}" cy="{-90 + (k*37)%180}" r="3" fill="#fff"/>'
        else:
            g += '<circle cx="0" cy="0" r="90" fill="#f4efe3" stroke="#2a2a2a" stroke-width="8"/>'
            g += R.L_("M0,0 L0,-60", "#1a1a1a", 8) + R.L_("M0,0 L-45,10", "#1a1a1a", 6)
            g += '<path d="M60,-100 C120,-60 120,40 70,90" fill="none" stroke="#ffb02e" stroke-width="6"/><path d="M58,82 L70,90 L76,76" fill="none" stroke="#ffb02e" stroke-width="6"/>'
        s += g + "</g>"
    s += hud("2035 → 2025", 780, 110, "#bff9ff", 56)
    return s


def corridor_warm():
    s = F2.F.corridor_calm()
    s += '<circle cx="380" cy="220" r="90" fill="#f4efe3" stroke="#2a2a2a" stroke-width="10"/>'
    s += R.L_("M380,220 L380,160", "#1a1a1a", 8) + R.L_("M380,220 L330,236", "#1a1a1a", 6)   # 10:05
    s += '<text x="380" y="345" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="40" fill="#ffd24a" stroke="#000" stroke-width="5" paint-order="stroke">10:05 PM</text>'
    s += glowe(960, 300, 900, 500, "#ffcf8a", 0.18)
    return s


def p1():
    s = newspaper()
    s += vignette(0.55)
    s += sub("…वो दरवाज़ा अंदर से बंद क्यों था?")
    return s


def p2():
    return tunnel(0.3) + vignette(0.5)


def p3():
    R.EX["_c"] = dict(R.EX["teary"]); R.EX["_c"].update(look=(3, 4), mouth="soft")
    s = corridor_warm()
    s += place(R.raghav25("_c", cups=True), 1100, -1735, 1.25, 40)
    # clean-wrist insert
    R.DEFS.append('<clipPath id="wc2"><circle cx="300" cy="760" r="170"/></clipPath>')
    ins = f'<svg x="130" y="590" width="340" height="340" viewBox="{206-120} {-930-120} 240 240" overflow="hidden"><g filter="url(#paint)">{R.raghav25_wrist()}</g></svg>'
    s += '<circle cx="300" cy="760" r="176" fill="#1a1210" stroke="#7ed957" stroke-width="6"/>' + f'<g clip-path="url(#wc2)">{ins}</g>'
    s += hud("19 DEC 2025 • 10:05 PM", col="#ffd24a")
    s += vignette(0.5)
    s += sub("कलाई पर कोई निशान नहीं था… मैं सच में वापस आ गया था।")
    return s


def monitor_reflection(x, y, w, h, ch, zoom, top):
    R.DEFS.append(f'<clipPath id="mr"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath>')
    s = f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" rx="18" fill="#14161c" stroke="#05060a" stroke-width="8"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#05070b"/>'
    s += f'<g clip-path="url(#mr)" opacity="0.55"><g transform="translate({x + w/2},{y + 30 - top*zoom}) scale({-zoom},{zoom})">{ch}</g></g>'
    s += f'<g clip-path="url(#mr)"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2a4a6a" opacity="0.25"/></g>'
    s += R.L_(f"M{x+30},{y+40} L{x+w*0.45},{y+10}", "#ffffff", 10, 0.12)
    return s


def p4():
    R.EX["_y"] = dict(R.EX["panic"]); R.EX["_y"].pop("sweat", None); R.EX["_y"].update(look=(5, 0), wide=1.2, brow=(-20, -12))
    s = B.basement(1.0, bulb=False) + '<rect width="1920" height="1080" fill="#050508" opacity="0.35"/>'
    s += glowe(1300, 420, 500, 400, "#5ff3ff", 0.18)
    s += monitor_reflection(1180, 220, 600, 440, R.raghav35("_y"), 1.25, -1720)
    s += place(R.raghav35("_y"), 620, -1720, 1.45, 40)
    s += hud("SHIMLA • 2035", col="#ffd24a")
    s += vignette(0.55)
    s += sub("\"ये… ये मैं हूँ?\"")
    return s


def p5():
    R.EX["_z"] = dict(R.EX["panic"]); R.EX["_z"].update(look=(-4, 0), wide=1.15)
    s = B.basement(1.5, bulb=False) + '<rect width="1920" height="1080" fill="#050508" opacity="0.35"/>'
    # basement door with electronic lock + countdown
    s += f'<rect x="1150" y="140" width="560" height="860" rx="10" fill="{R.lg("#4a3a2e", "#6a5442", "#2a1e16")}" stroke="#140c08" stroke-width="10"/>'
    s += '<rect x="1300" y="420" width="260" height="170" rx="12" fill="#0b0e14" stroke="#2a3a4a" stroke-width="6"/>'
    s += '<text x="1430" y="530" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="84" fill="#ff3a4a">11:18</text>'
    s += glowe(1430, 505, 260, 160, "#ff2a3a", 0.45)
    s += '<text x="1430" y="400" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="30" fill="#ff8a8a">LOCKED</text>'
    s += place(R.raghav35("_z"), 640, -1720, 1.45, 40)
    s += vignette(0.6)
    s += sub("\"तारा को क्या हुआ?!\"")
    return s


def p6():
    PC, PR = (960, 520), 380
    s = f'<rect width="1920" height="1080" fill="{R.lg("#5a6672", "#8a96a2", "#30383f")}"/>'
    for y in (60, 1000):
        s += f'<rect x="0" y="{y}" width="1920" height="30" fill="#48525c"/>'
    R.DEFS.append(f'<clipPath id="ph2"><circle cx="{PC[0]}" cy="{PC[1]}" r="{PR}"/></clipPath>')
    inner = f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="{R.lg("#16283a", "#1f3a50", "#0a1420", horiz=False)}"/>'
    inner += '<rect x="1060" y="320" width="240" height="160" rx="10" fill="#0b1018" stroke="#2a3a4a" stroke-width="6"/>'
    inner += '<text x="1180" y="410" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="40" fill="#5ff3ff">62%</text>'
    inner += glowe(1180, 400, 260, 200, "#5ff3ff", 0.35)
    inner += f'<g transform="translate(1000,{250 + 1650*0.5:.0f}) scale(0.5)" filter="url(#paint)">{tara_back()}</g>'
    s += f'<g clip-path="url(#ph2)">{inner}</g>'
    s += f'<circle cx="{PC[0]}" cy="{PC[1]}" r="{PR}" fill="#ffffff" opacity="0.06"/>'
    s += f'<circle cx="{PC[0]}" cy="{PC[1]}" r="{PR+34}" fill="none" stroke="{R.lg("#3a424a", "#a8b2bc", "#1a2026")}" stroke-width="70"/>'
    for a in range(0, 360, 30):
        x, y = PC[0] + (PR + 34) * math.cos(math.radians(a)), PC[1] + (PR + 34) * math.sin(math.radians(a))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#c8d0d8" stroke="#2a323a" stroke-width="3"/>'
    S = R.R25
    s += f'<g transform="translate(1500,1000) rotate(200) scale(2.3)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (4, -110), (8, -230), 60, 72), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((8, -170), (10, -240), (12, -330), 92, 98), R.lg(S["jacket"]), R.OLC, 2.4)
    s += R.hand(0, 0, S, 1, sc=1.25) + "</g>"
    s += hud("10:06 PM", col="#ffd24a")
    s += vignette(0.6)
    return s


PANELS = [p1, p2, p3, p4, p5, p6]

if __name__ == "__main__":
    for k, fn in enumerate(PANELS, 1):
        R.DEFS.clear(); R.HEAD_TF = ""
        (HERE / f"p{k}.html").write_text(B.page(fn()))
    print("ok")
