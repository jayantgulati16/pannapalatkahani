"""DO WAQT, EK RAAT — PART 4 (≈85 s): the loop (timeline B: he died, she lived 20 years alone) + the third way (two bridges).
Made without approval per Jayant 8 Dec ("next video ready kro no need my approval"). Plates: LT, LT2 (alarm+mist CU bg), LW (alarm wide),
LX (pipe burst + mist wide), D1 frame 840 (basement for Tara-2045 alone).
"""
import sys, math, json, pathlib
HERE = pathlib.Path(__file__).parent
Y = HERE.parent
for p in (Y, Y / "part1", Y / "part2", Y / "part3", HERE):
    sys.path.insert(0, str(p))
import real as R
import board as B
import film as F
import rig_real as G
import film_p3 as P3

FPS = 24
END = 85.5
V = {"t1": 1.2, "t2": 10.8, "r1": 25.3, "t3": 30.8, "r2": 44.8, "t4": 51.3, "t5": 60.3, "n1": 74.4}
DUR = json.load(open(HERE / "voice/durations.json"))
LV = {k: F.levels(HERE / f"voice/p_{k}.wav") for k in V}
PL = Y / "set3d" / "plates"
ANC = {k: json.load(open(PL / f"{k}.json")) for k in ("LW", "LX", "D1")}
ease, lerp, cam, flash, black, glowe = F.ease, F.lerp, F.cam, F.flash, F.black, B.glowe
plate, put, tint, holo_wrap = P3.plate, P3.put, P3.tint, P3.holo_wrap
RED = "0.95 0 0 0 0.04  0 0.8 0 0 0  0 0 0.8 0 0.01  0 0 0 1 0"


def lip(key, t, rest):
    k = int(round((t - V[key]) * FPS)); lv = LV[key]
    if k < 0 or k >= len(lv):
        return rest
    k -= k % 2
    v = lv[k]
    return rest if v < 0.18 else f"o:{0.3 if v < 0.55 else 0.65 if v < 0.95 else 0.9}"


SUBS = [("t1", "\"पर फिर तुम 2035 से वापस आए… बिल्कुल आज की तरह।|तुमने मुझे ज़बरदस्ती बाहर धकेला… और खुद अंदर जल गए।\""),
        ("t2", "\"उस टाइमलाइन में मैं बीस साल तक तुम्हारे बिना… ज़िंदा लाश बनकर जीती रही।|और फिर मैंने वही क्षण-सेतु बनाया… ताकि तुम्हें बाहर निकाल सकूँ।\""),
        ("r1", "\"अगर मैं पहले तुम्हें बचा चुका हूँ, तो आज फिर वही करूँगा!|तुम बाहर जाओ, तारा!\""),
        ("t3", "\"पागल हो गए हो?! तुम मुझे बचाओगे तो मैं बीस साल अकेली रहूँगी…|मैं तुम्हें बचाऊँगी तो तुम दस साल अकेले रहोगे!|हम दोनों हमेशा इसी रात में क़ैद रहेंगे!\""),
        ("r2", "\"तो रास्ता क्या है, तारा?!|किसी एक को तो वाल्व पकड़ना पड़ेगा, वरना पूरा शहर मर जाएगा!\""),
        ("t4", "\"इसीलिए मैं 2045 से आई हूँ, राघव।|इस रिएक्टर को रोकने के लिए एक उल्टा क्वांटम पल्स चाहिए… और वो एनर्जी हमारे अंदर है।\""),
        ("t5", "\"मैं अकेली आती तो एनर्जी आधी पड़ जाती।|इसलिए मैंने ठीक उसी सेकंड छलांग लगाई… जब तुम लगाने वाले थे।|ताकि हम दोनों के पुल… इस कमरे में मिल सकें।\""),
        ("n1", "उस पल मुझे उम्मीद दिखी…|पर मुझे नहीं पता था, उस उम्मीद की क़ीमत क्या थी।")]


def subtitle(t):
    for key, txt in SUBS:
        a, d = V[key], DUR[key]
        if a - 0.1 <= t < a + d + 0.3:
            parts = txt.split("|")
            return F.subt(parts[min(len(parts) - 1, int((t - a) / (d / len(parts))))])
    return ""


def anc(pid, t, who, frame=None):
    d = ANC[pid]
    k = frame if frame is not None else round(t * FPS)
    ks = sorted(map(int, d))
    k = min(ks, key=lambda x: abs(x - k))
    return d[str(k)][who]


def raghav_cu(t, ex, bg="LT2", push=0.0, tilt=0.0, m=RED):
    R.EX["_r"] = ex
    R.HEAD_TF = f"rotate({tilt:.2f},0,140)"
    z = 2.45 + push
    s = plate(bg, 0, 4, dx=-120, zoom=1.15)
    s += f'<g {tint(m)}><g transform="translate(780,{30 + 1735*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25("_r", cups=False)}</g></g>'
    return s


# ------------------------------------------------------------------ A: timeline B — she outside, he burning inside (mirror of Part 1)
def mirror_porthole(t):
    PC, PR = (960, 520), 380
    S = R.TARA
    s = f'<rect width="1920" height="1080" fill="{R.lg("#5a6672", "#8a96a2", "#30383f")}"/>'
    s += glowe(PC[0], PC[1], 900, 700, "#ff5a1a", 0.35 + 0.1 * math.sin(t * 13))
    R.DEFS.append(f'<clipPath id="mp"><circle cx="{PC[0]}" cy="{PC[1]}" r="{PR}"/></clipPath>')
    inner = f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="{R.rg([(0, "#ffb050", 1), (0.5, "#c8401a", 1), (1, "#3a0a08", 1)], 0.5, 0.75, 0.9)}"/>'
    ex = dict(R.EX["broken"]); ex.update(tears=True, mouth="o:0.3" if (t * 2) % 1 < 0.5 else "tight", look=(1, 0))
    R.EX["_m"] = ex
    R.HEAD_TF = f"rotate({-3 + 2*math.sin(t*3):.1f},0,140)"
    z = 2.3
    inner += f'<g transform="translate({PC[0]-40},{PC[1] + 1556*z - 60:.0f}) scale({z})" filter="url(#paint)">{R.raghav25("_m", cups=False)}</g>'
    inner += f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="#ff6a1a" opacity="{0.18 + 0.08*math.sin(t*11):.2f}"/>'
    for k in range(8):
        ph = (t * 0.15 + k * 0.12) % 1
        inner += f'<ellipse cx="{PC[0]-PR + (k*97) % (2*PR):.0f}" cy="{PC[1] + PR - ph*2*PR:.0f}" rx="{120+80*ph:.0f}" ry="{70+50*ph:.0f}" fill="#4a3a38" opacity="{0.3*(1-ph):.2f}"/>'
    s += f'<g clip-path="url(#mp)">{inner}</g>'
    s += f'<circle cx="{PC[0]}" cy="{PC[1]}" r="{PR+34}" fill="none" stroke="{R.lg("#3a424a", "#a8b2bc", "#1a2026")}" stroke-width="70"/>'
    for a in range(0, 360, 30):
        x, y = PC[0] + (PR + 34) * math.cos(math.radians(a)), PC[1] + (PR + 34) * math.sin(math.radians(a))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#c8d0d8" stroke="#2a323a" stroke-width="3"/>'
    u = ease((t - 5.0) / 0.9)
    s += f'<g transform="translate({PC[0]+200:.0f},{lerp(PC[1]+900, PC[1]+170, u):.0f}) rotate(180) scale(2.4)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (4, -110), (8, -230), 56, 66), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((8, -170), (10, -240), (12, -330), 86, 92), R.lg(S["coat"], "#ffffff", "#b9c1cf"), R.OLC, 2.4)
    s += R.hand(0, 0, S, 1, sc=1.2) + "</g>"
    s = holo_wrap(cam(s, PC[0], PC[1], 1.0 + 0.08 * ease((t - 3.5) / 7)), t)
    s += B.hud("TIMELINE B · 19 DEC 2025", col="#ffb02e")
    return s


def tara45_alone(t):
    d = t - 14.0
    a = anc("D1", t, "ch", frame=840)
    s = plate("D1", 35.0)
    R.EX["_o"] = dict(R.EX["calm"]); R.EX["_o"].update(lid=0.4, look=(0, 2))
    R.HEAD_TF = "rotate(-3,0,140)"
    s += put(R.tara("_o", old=True), {"x": a["x"] - 60, "y": a["y"], "h": a["h"] * 0.97}, m="0.82 0 0 0 0.02  0 0.74 0 0 0.01  0 0 0.7 0 0.02  0 0 0 1 0")
    yr = int(lerp(2026, 2045, ease((d - 0.5) / 7.5)))
    s = holo_wrap(cam(s, 960, 560, 1.0 + 0.12 * ease(d / 8.8)), t)
    s += B.hud(f"SHIMLA • {yr}", col="#ffd24a", size=56)
    s += '<rect width="1920" height="1080" fill="#000" opacity="0.15"/>'
    return s


def tara_cu(t, ex, zoom=2.2, tilt=-2.0, bg="LT", m=P3.LABTINT):
    return P3.tara_cu(t, ex, zoom, tilt=tilt, m=m, bg=bg)


def shotA(t):
    if t < 3.5:
        ex = dict(R.EX["broken"]); ex.update(mouth=lip("t1", t, "tight"), lid=0.3)
        s = tara_cu(t, ex, 2.4, tilt=-4)
        s += flash("#000000", 1 - t / 0.5) if t < 0.5 else ""
        return s + B.vignette(0.65)
    if t < 10.4:
        s = mirror_porthole(t)
        s += flash("#bff9ff", 1 - (t - 3.5) / 0.3) if t < 3.8 else ""
        return s + B.vignette(0.6)
    if t < 14.0:
        ex = dict(R.EX["broken"]); ex.update(mouth=lip("t2", t, "tight"), lid=0.35)
        return tara_cu(t, ex, 2.4, tilt=-4) + B.vignette(0.65)
    s = tara45_alone(t)
    s += flash("#bff9ff", 1 - (t - 14.0) / 0.3) if t < 14.3 else ""
    s += flash("#bff9ff", (t - 22.5) / 0.3) if t > 22.5 else ""
    return s + B.vignette(0.6)


def wide(pid, t, order="rt", tara_who="tc", rag_pose=None, rag_ex=None, tara_ex=None):
    s = plate(pid, t)
    a_t, a_r = anc(pid, t, tara_who), anc(pid, t, "ra")
    R.EX["_r"] = rag_ex or dict(R.EX["panic"]); R.EX["_r"].pop("sweat", None)
    R.EX["_t"] = tara_ex or dict(R.EX["calm"])
    R.HEAD_TF = ""
    rg = put(G.raghav("25", "_r", rag_pose or {}), a_r, m=RED)
    tr = put(R.tara("_t", with_tablet=False), a_t, m=RED)
    s += (rg + tr) if order == "rt" else (tr + rg)
    return s


def shotC(t):   # 22.8–25.0 the alarm starts
    ex = dict(R.EX["panic"]); ex.pop("sweat", None); ex["look"] = (-5, -2)
    s = wide("LW", t, "rt", "tc", dict(bob=4 * math.sin(t * 9)), ex, dict(R.EX["calm"], look=(-3, 0)))
    s = cam(s, 960, 540, 1.0 + 0.05 * ease((t - 22.8) / 2.2), *F.shake(t, 22.8, 6, 3))
    s += B.vignette(0.6)
    s += flash("#bff9ff", 1 - (t - 22.8) / 0.3) if t < 23.1 else ""
    return s


def grab(t):    # his hand grabs her wrist and pulls
    e = t - 27.4
    s = plate("LT2", 0, 5)
    S, ST = R.R25, R.TARA
    pull = ease((e - 0.6) / 1.4) * 160
    s += f'<g transform="translate({900 + pull:.0f},560) rotate(-90) scale(3.2)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (2, -120), (4, -260), 56, 66), R.lg(ST["skin"], ST["skinL"], ST["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((4, -200), (6, -280), (8, -380), 84, 90), R.lg(ST["coat"], "#ffffff", "#b9c1cf"), R.OLC, 2.4)
    s += R.hand(0, 0, ST, 1, sc=1.15) + "</g>"
    u = ease(e / 0.5)
    s += f'<g transform="translate({lerp(1900, 1080 + pull, u):.0f},{lerp(300, 470, u):.0f}) rotate(120) scale(3.3)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (4, -120), (8, -280), 64, 74), R.lg(S["jacket"]), R.OLC, 2.4)
    s += R.hand(0, 0, S, 1, sc=1.3) + "</g>"
    s += f'<rect width="1920" height="1080" fill="#ff2a2a" opacity="{0.08 + 0.05*math.sin(t*12):.2f}"/>'
    return s + B.vignette(0.6)


def shotD(t):   # 25.0–30.5
    if t < 27.4:
        ex = dict(R.EX["panic"]); ex.pop("sweat", None); ex.update(mouth=lip("r1", t, "tight"), brow=(-16, -10), look=(-3, 0))
        return raghav_cu(t, ex, push=0.1 * ease((t - 25) / 2.4), tilt=2 * math.sin(t * 5)) + B.vignette(0.65)
    return grab(t)


def shotE(t):   # 30.5–43.0 she blocks the door
    if t < 33.5:
        exr = dict(R.EX["panic"]); exr.pop("sweat", None); exr["look"] = (-3, -2)
        ext = dict(R.EX["broken"]); ext.update(mouth=lip("t3", t, "tight"), tears=True)
        s = wide("LW", t, "tr", "ta", dict(wl=(lerp(232, 120, ease((t - 30.5) / 0.6)), lerp(-830, -1150, ease((t - 30.5) / 0.6))), wr=(-232, -830)), exr, ext)
        s = cam(s, 960, 520, 1.0 + 0.08 * ease((t - 30.5) / 3))
        return s + B.vignette(0.6)
    ex = dict(R.EX["broken"]); ex.update(mouth=lip("t3", t, "tight"), tears=True, brow=(-16, 2), lid=0.15, wide=1.05)
    s = tara_cu(t, ex, 2.25 + 0.2 * ease((t - 33.5) / 9), tilt=-3 + 3 * math.sin(t * 2.5), bg="LT2", m=RED)
    sx, sy = F.shake(t, 40.0, 5, 3)
    return cam(s, 960, 540, 1.0, sx, sy) + B.vignette(0.65)


def shotF(t):   # 43.0–44.6 pipe burst
    s = wide("LX", t, "rt", "ta", dict(wl=(120, -1250), wr=(-120, -1250), fist=True), dict(R.EX["panic"]), dict(R.EX["broken"], wide=1.15, mouth="o:0.4"))
    s = cam(s, 960, 540, 1.0, *F.shake(t, 43.0, 26, 3))
    s += flash("#ffffff", 0.7 * (1 - (t - 43.0) / 0.4)) if t < 43.4 else ""
    s += B.hud("10:12 PM • P 85% CRITICAL", col="#ff4a5a")
    return s + B.vignette(0.6)


def shotG(t):   # 44.6–51.0
    ex = dict(R.EX["panic"]); ex.pop("sweat", None); ex.update(mouth=lip("r2", t, "o:0.3"), brow=(-20, -12), wide=1.15, sweat=True)
    s = raghav_cu(t, ex, push=0.12 * ease((t - 44.6) / 6), tilt=3 * math.sin(t * 4))
    for k in range(5):
        ph = (t * 0.2 + k * 0.2) % 1
        s += f'<ellipse cx="{300 + k*320:.0f}" cy="{1100 - ph*1300:.0f}" rx="{260+120*ph:.0f}" ry="{120+60*ph:.0f}" fill="#e8f2f8" opacity="{0.12*(1-ph):.2f}"/>'
    return cam(s, 960, 540, 1.0, *F.shake(t, 44.6, 6, 2)) + B.vignette(0.65)


def shotH(t):   # 51.0–66.0 she becomes calm
    ex = dict(R.EX["calm"]); ex.update(mouth=lip("t4" if t < 60 else "t5", t, "tight" if t < 60 else "sadsmile"), lid=0.2, wet=True, tears=t > 62)
    if t > 63:
        ex["mouth"] = lip("t5", t, "soft"); ex["brow"] = (-6, -2)
    b = F.blink(t, (53.5, 57.9, 62.4))
    if b:
        ex["lid"] = b
    s = tara_cu(t, ex, 2.2 + 0.2 * ease((t - 51) / 15), tilt=-2 + math.sin(t * 0.5), bg="LT2", m="0.9 0 0 0 0.02  0 0.92 0 0 0.02  0 0 1.02 0 0.04  0 0 0 1 0")
    s += glowe(1700, 400, 600, 700, "#5ff3ff", 0.18)
    return s + B.vignette(0.6)


def shotI(t):   # 66.0–74.0 the two bridges
    e = t - 66.0
    s = wide("LX", t, "rt", "ta", dict(), dict(R.EX["bright"], look=(4, -2)), dict(R.EX["calm"], look=(5, -2)))
    s += '<rect width="1920" height="1080" fill="#03060c" opacity="0.45"/>'
    core = (1470, 470)
    a_t, a_r = anc("LX", t, "ta"), anc("LX", t, "ra")
    for (a, col, lab, delay) in ((a_r, "#5fb8ff", "2035 TETHER", 0.3), (a_t, "#ffc84a", "2045 TETHER", 1.1)):
        hx, hy = a["x"], a["y"] - a["h"] * 0.6
        u = ease((e - delay) / 1.6)
        ex_, ey_ = lerp(hx, core[0], u), lerp(hy, core[1], u)
        s += f'<line x1="{hx:.0f}" y1="{hy:.0f}" x2="{ex_:.0f}" y2="{ey_:.0f}" stroke="{col}" stroke-width="{18 + 4*math.sin(t*9):.0f}" opacity="0.55" stroke-linecap="round"/>'
        s += f'<line x1="{hx:.0f}" y1="{hy:.0f}" x2="{ex_:.0f}" y2="{ey_:.0f}" stroke="#ffffff" stroke-width="5" opacity="0.9" stroke-linecap="round"/>'
        s += glowe(hx, hy, 120, 120, col, 0.5 * u)
        if u > 0.2:
            s += f'<text x="{(hx+core[0])/2:.0f}" y="{(hy+core[1])/2 - 30:.0f}" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="40" fill="{col}" stroke="#000" stroke-width="6" paint-order="stroke" opacity="{min(1,u):.2f}">{lab}</text>'
    m = ease((e - 3.0) / 1.5)
    s += glowe(core[0], core[1], 260 * m + 1, 260 * m + 1, "#ffffff", 0.6 * m)
    s += glowe(core[0], core[1], 420 * m + 1, 420 * m + 1, "#9ad8ff", 0.35 * m)
    if e > 4.5:
        s += B.hud("REVERSE QUANTUM PULSE • 2 BRIDGES", 520, 1000 - 60, "#bff9ff", 38) if False else ""
    s = cam(s, lerp(960, 1200, ease(e / 8)), 520, 1.0 + 0.1 * ease(e / 8))
    s += B.hud("2 BRIDGES • REVERSE QUANTUM PULSE", col="#bff9ff")
    return s + B.vignette(0.55)


def shotJ(t):   # 74.0–81.5 hope, then doubt
    e = t - 74.0
    ex = dict(R.EX["bright"] if e < 3.6 else R.EX["calm"]); ex.update(look=(3, -1), wet=True)
    if e > 3.6:
        ex.update(brow=(-10, 4), mouth="tight", lid=0.25)
    s = raghav_cu(t, ex, bg="LT2", push=0.3 * ease(e / 7), tilt=1.5 * math.sin(t * 0.6), m="0.9 0 0 0 0.02  0 0.92 0 0 0.02  0 0 1.04 0 0.04  0 0 0 1 0")
    s += glowe(200, 500, 500, 600, "#5fb8ff", 0.22) + glowe(1720, 500, 500, 600, "#ffc84a", 0.22 * (1 - ease((e - 3.6) / 2)))
    s += B.vignette(0.65)
    s += black((t - 81.0) / 0.5) if t > 81.0 else ""
    return s


def title(t):
    o = min(1, (t - 82.0) / 0.8) * (1 - max(0, (t - 84.8) / 0.6))
    s = '<rect width="1920" height="1080" fill="#000"/>'
    s += f'<g opacity="{o:.2f}"><text x="960" y="560" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="120" fill="#f4efe3">दो वक़्त, एक रात</text>'
    s += '<text x="960" y="640" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="40" fill="#9ad8ff" letter-spacing="4">PART 4 · तीसरी राह</text></g>'
    return s


SHOTS = [(22.8, shotA), (25.0, shotC), (30.5, shotD), (43.0, shotE), (44.6, shotF), (51.0, shotG), (66.0, shotH),
         (74.0, shotI), (81.6, shotJ), (99, title)]


def frame(t):
    R.DEFS.clear(); R.HEAD_TF = ""
    for end, fn in SHOTS:
        if t < end:
            s = fn(t)
            break
    s += subtitle(t)
    return B.page(s)


if __name__ == "__main__":
    out = HERE / "frames"
    out.mkdir(exist_ok=True)
    n = int(END * FPS)
    only = [int(a) for a in sys.argv[1:]]
    for k in (only or range(n)):
        (out / f"f{k:04d}.html").write_text(frame(k / FPS).replace("../../yt-platform0/fonts/", "../../../yt-platform0/fonts/"))
    print("frames", n)
