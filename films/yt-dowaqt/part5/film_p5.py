"""DO WAQT, EK RAAT — PART 5 (≈99 s): the sacrifice + the blue shockwave. Jayant 9 Dec: "han bana do" (Parts 5–6 without approval).
A cracks 0–3 · B Raghav realises 3–16 · C Tara: we'll be erased (2035/2045 dissolve) 16–30 · D hands 30–44 · E Raghav 44–56 · F/G goodbyes 56–63.6
H climax 63.6–80 (wide, hands on the core, blue+gold streams, silent blue shockwave) · I aftermath 80–95.5 (green, 12% SAFE, 2035/2045 turn to dust) · title
"""
import sys, math, json, random, pathlib
HERE = pathlib.Path(__file__).parent
Y = HERE.parent
for p in (Y, Y / "part1", Y / "part2", Y / "part3", Y / "part4", HERE):
    sys.path.insert(0, str(p))
import real as R
import board as B
import film as F
import rig_real as G
import film_p3 as P3
import film_p4 as P4

FPS = 24
END = 99.0
V = {"r1": 3.4, "t1": 16.4, "t2": 30.3, "r2": 44.3, "t3": 56.3, "r3": 60.4, "n1": 64.5, "n2": 80.4}
DUR = json.load(open(HERE / "voice/durations.json"))
LV = {k: F.levels(HERE / f"voice/p_{k}.wav") for k in V}
PL = Y / "set3d" / "plates"
ANC = {k: json.load(open(PL / f"{k}.json")) for k in ("LZ", "LG", "D1")}
ease, lerp, cam, flash, black, glowe = F.ease, F.lerp, F.cam, F.flash, F.black, B.glowe
plate, put, tint, holo_wrap = P3.plate, P3.put, P3.tint, P3.holo_wrap
RED, LAB = P4.RED, P3.LABTINT
COOL = "0.9 0 0 0 0.02  0 0.95 0 0 0.03  0 0 1.05 0 0.05  0 0 0 1 0"


def lip(key, t, rest):
    k = int(round((t - V[key]) * FPS)); lv = LV[key]
    if k < 0 or k >= len(lv):
        return rest
    k -= k % 2
    v = lv[k]
    return rest if v < 0.18 else f"o:{0.25 if v < 0.55 else 0.55 if v < 0.95 else 0.8}"


SUBS = [("r1", "\"एक मिनट, तारा…|अगर हमने बारह मिनट पूरे होने से पहले ही अपना पुल रिएक्टर में तोड़ दिया…|तो 2035 का मैं… और 2045 की तुम… हमारा क्या होगा?\""),
        ("t1", "\"हम दोनों मिट जाएँगे, राघव।|न कभी वो 2035 आएगा, जिसमें तुमने मेरे बिना दस साल गुज़ारे…|न वो 2045, जिसमें मैंने तुम्हारे बिना बीस साल काटे।\""),
        ("t2", "\"हमारी सारी यादें, हमारा इंतज़ार… आज रात की ये मुलाक़ात…|सब हमेशा के लिए मिट जाएगा।|और 2025 के हम दोनों को… कभी पता भी नहीं चलेगा।\""),
        ("r2", "\"चलो अच्छा है… कम से कम 2025 वाले हम दोनों को वो दर्द तो नहीं झेलना पड़ेगा।|उन्हें हमारी यादों की ज़रूरत नहीं… उन्हें बस एक-दूसरे की ज़रूरत है।\""),
        ("t3", "\"अलविदा… 2035 वाले राघव।\""), ("r3", "\"अलविदा… 2045 वाली तारा।\""),
        ("n1", "दो अलग भविष्य, दो अलग दर्द…|आज एक ही रात में मिलकर एक-दूसरे को ख़त्म कर रहे थे।|एक शांत, गहरा नीला धमाका हुआ… बिना किसी आग के, बिना किसी शोर के।"),
        ("n2", "सायरन बंद हो गए। लाल बत्ती बुझकर हरी हो गई।|और दस बजकर चौदह मिनट पर…|2035 और 2045… दोनों हमेशा के लिए ग़ायब हो गए।")]


def subtitle(t):
    for key, txt in SUBS:
        a, d = V[key], DUR[key]
        if a - 0.1 <= t < a + d + 0.3:
            parts = txt.split("|")
            return F.subt(parts[min(len(parts) - 1, int((t - a) / (d / len(parts))))])
    return ""


def anc(pid, t, who):
    d = ANC[pid]; k = round(t * FPS)
    ks = sorted(map(int, d)); k = min(ks, key=lambda x: abs(x - k))
    return d[str(k)][who]


def tcu(t, ex, zoom=2.3, tilt=-2.0, bg="LT2", m=RED):
    return P3.tara_cu(t, ex, zoom, tilt=tilt, m=m, bg=bg)


def rcu(t, ex, push=0.0, tilt=0.0, bg="LT2", m=RED):
    return P4.raghav_cu(t, ex, bg=bg, push=push, tilt=tilt, m=m)


def dissolve(svg, u, seed, cols=("#5fb8ff", "#ffc84a"), label=""):
    """the picture turns into blue-gold dust (u 0..1)"""
    rnd = random.Random(seed)
    mid = R.uid("ds")
    holes, dust = "", ""
    for k in range(90):
        x, y, st = rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(0, 0.7)
        r = max(0.0, (u - st) / 0.3) * rnd.uniform(160, 300)
        if r > 0:
            holes += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#000"/>'
            for j in range(5):
                dy = (u - st) * rnd.uniform(200, 500)
                dust += f'<circle cx="{x + rnd.uniform(-r, r):.0f}" cy="{y - dy + rnd.uniform(-r, r)*0.5:.0f}" r="{rnd.uniform(2, 6):.1f}" fill="{cols[(k+j) % 2]}" opacity="{max(0, 0.9 - (u - st)):.2f}"/>'
    bf = R.uid("bf")
    R.DEFS.append(f'<filter id="{bf}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="40"/></filter>')
    R.DEFS.append(f'<mask id="{mid}"><rect width="1920" height="1080" fill="#fff"/><g filter="url(#{bf})">{holes}</g></mask>')
    s = f'<rect width="1920" height="1080" fill="{R.rg([(0, "#1a3a5a", 1), (1, "#03050a", 1)], 0.5, 0.5, 0.8)}"/>'
    s += f'<g mask="url(#{mid})">{svg}</g>' + dust
    if label:
        s += f'<text x="960" y="560" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="200" fill="#ffffff" opacity="{0.55*(1-u):.2f}" stroke="#5fb8ff" stroke-width="3">{label}</text>'
    return s


def basement2035(t):
    a = anc("D1", 0, "ch")
    s = plate("D1", 35.0)
    R.EX["_b"] = dict(R.EX["calm"], lid=1.0); R.HEAD_TF = ""
    s += put(G.raghav("35", "_b", {}, helmet={"y": 0}), a, m="0.82 0 0 0 0.02  0 0.74 0 0 0.01  0 0 0.66 0 0  0 0 0 1 0")
    return s


def basement2045(t):
    a = anc("D1", 0, "ch")
    s = plate("D1", 35.0)
    R.EX["_o"] = dict(R.EX["calm"], lid=0.4, look=(0, 2)); R.HEAD_TF = "rotate(-3,0,140)"
    s += put(R.tara("_o", old=True), {"x": a["x"] - 60, "y": a["y"], "h": a["h"] * 0.97}, m="0.82 0 0 0 0.02  0 0.74 0 0 0.01  0 0 0.7 0 0.02  0 0 0 1 0")
    return s


def wideZ(pid, t, near=False, rex=None, tex=None, rpose=None):
    s = plate(pid, t)
    if near:
        a_t, a_r = anc(pid, t, "tz"), anc(pid, t, "rz")
    else:
        a_t, a_r = anc(pid, t, "ta"), anc(pid, t, "ra")
    R.EX["_r"] = rex or dict(R.EX["calm"]); R.EX["_t"] = tex or dict(R.EX["calm"]); R.HEAD_TF = ""
    rg = put(G.raghav("25", "_r", rpose or {}), a_r, m=RED if pid == "LZ" else COOL)
    tr = put(R.tara("_t", with_tablet=False), a_t, m=RED if pid == "LZ" else COOL)
    s += (tr + rg) if near else (rg + tr)
    return s


# ------------------------------------------------------------------ shots
def shotA(t):
    s = wideZ("LZ", t, False, dict(R.EX["bright"], look=(4, -2)), dict(R.EX["calm"], look=(5, -2)))
    c = (1470, 470)
    rnd = random.Random(5)
    u = ease((t - 0.6) / 1.6)
    for k in range(9):
        ang = rnd.uniform(0, 6.283); L = rnd.uniform(120, 300) * u
        x2, y2 = c[0] + L * math.cos(ang), c[1] + L * math.sin(ang)
        mx, my = c[0] + L * 0.5 * math.cos(ang + 0.2), c[1] + L * 0.5 * math.sin(ang + 0.2)
        s += f'<path d="M{c[0]},{c[1]} L{mx:.0f},{my:.0f} L{x2:.0f},{y2:.0f}" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.85"/>'
    s += B.hud("10:13:30 • P 96%", col="#ff6a6a")
    s = cam(s, 960, 540, 1.0, *F.shake(t, 0.6, 8, 3))
    s += black(1 - t / 0.5) if t < 0.5 else ""
    return s + B.vignette(0.6)


def shotB(t):
    e = t - 3.0
    ex = dict(R.EX["bright"] if e < 3.5 else R.EX["calm"]); ex.update(mouth=lip("r1", t, "tight"), look=(2, 0))
    if e > 3.5:
        ex.update(brow=(-14, 4), lid=0.15, wet=True)
    if e > 8.0:
        ex.update(tears=True, brow=(-16, 6), lid=0.25)
    return rcu(t, ex, push=0.25 * ease(e / 13), tilt=1.5 * math.sin(e * 0.6)) + B.vignette(0.65)


def shotC(t):
    if 21.0 <= t < 24.2:
        u = ease((t - 21.2) / 2.8)
        return dissolve(holo_wrap(basement2035(t), t), u, 11, label="2035") + B.vignette(0.55)
    if 25.0 <= t < 28.6:
        u = ease((t - 25.2) / 3.2)
        return dissolve(holo_wrap(basement2045(t), t), u, 23, label="2045") + B.vignette(0.55)
    ex = dict(R.EX["calm"]); ex.update(mouth=lip("t1", t, "soft"), lid=0.85, tears=t > 24, brow=(-6, 2))
    return tcu(t, ex, 2.35 + 0.15 * ease((t - 16) / 14), tilt=-4) + B.vignette(0.65)


def hands_clasp(t):
    e = t - 35.0
    s = plate("LT2", 0, 7) + '<rect width="1920" height="1080" fill="#000" opacity="0.35"/>'
    s += glowe(960, 560, 600, 400, "#ffcf8a", 0.3)
    S, ST = R.R25, R.TARA
    u = ease(e / 1.2)
    s += f'<g transform="translate({lerp(1500, 1010, u):.0f},560) rotate(90) scale(3.3)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (2, -120), (4, -280), 56, 66), R.lg(ST["skin"], ST["skinL"], ST["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((4, -230), (6, -300), (8, -420), 84, 90), R.lg(ST["coat"], "#ffffff", "#b9c1cf"), R.OLC, 2.4)
    s += R.hand(0, 0, ST, -1, sc=1.15) + "</g>"
    s += f'<g transform="translate({lerp(420, 900, u):.0f},590) rotate(-90) scale(3.4)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (4, -120), (8, -280), 62, 72), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((8, -230), (10, -300), (12, -420), 90, 96), R.lg(S["jacket"]), R.OLC, 2.4)
    s += R.hand(0, 0, S, 1, sc=1.25) + "</g>"
    s = cam(s, 960, 560, 1.0 + 0.1 * ease(e / 4.5))
    return s + B.vignette(0.6)


def shotD(t):
    if 35.0 <= t < 39.5:
        return hands_clasp(t)
    ex = dict(R.EX["broken"]); ex.update(mouth=lip("t2", t, "sadsmile"), lid=0.3)
    b = F.blink(t, (32.6, 41.8))
    if b:
        ex["lid"] = b
    return tcu(t, ex, 2.3 + 0.2 * ease((t - 30) / 14), tilt=-3) + B.vignette(0.65)


def shotE(t):
    ex = dict(R.EX["teary"]); ex.update(mouth=lip("r2", t, "soft"), lid=0.3, look=(-1, 0.5))
    b = F.blink(t, (47.2, 51.5))
    if b:
        ex["lid"] = b
    return rcu(t, ex, push=0.25 * ease((t - 44) / 12), tilt=1.5) + B.vignette(0.65)


def shotF(t):
    ex = dict(R.EX["teary"]); ex.update(mouth=lip("t3", t, "soft"), lid=0.3)
    return tcu(t, ex, 2.6, tilt=-4 + 2 * ease((t - 56) / 4)) + B.vignette(0.65)


def shotG(t):
    ex = dict(R.EX["teary"]); ex.update(mouth=lip("r3", t, "soft"), lid=0.3)
    return rcu(t, ex, push=0.3, tilt=2) + B.vignette(0.65)


def core_hands(t):
    e = t - 66.5
    s = f'<rect width="1920" height="1080" fill="{R.lg("#2a8aa0", "#bff9ff", "#1a5a70")}"/>'
    for y in range(0, 1080, 120):
        s += f'<rect x="0" y="{y}" width="1920" height="10" fill="#e8ffff" opacity="0.25"/>'
    s += glowe(960, 540, 900, 600, "#ffffff", 0.35 + 0.25 * ease(e / 4))
    S, ST = R.R25, R.TARA
    u = ease(e / 0.9)
    for sd, P_, sleeve in ((-1, S, R.lg(S["jacket"])), (1, ST, R.lg(ST["coat"], "#ffffff", "#b9c1cf"))):
        hx = 960 + sd * 260
        s += f'<g transform="translate({hx:.0f},{lerp(1500, 560, u):.0f}) rotate(180) scale(3.2)" filter="url(#paint)">'
        s += R.P_(R.limb((0, -10), (4, -120), (8, -280), 62, 72), R.lg(P_["skin"], P_["skinL"], P_["skinS"]), R.OLC, 2.4)
        s += R.P_(R.limb((8, -230), (10, -300), (12, -420), 90, 96), sleeve, R.OLC, 2.4)
        s += R.hand(0, 0, P_, sd, sc=1.25) + "</g>"
    rnd = random.Random(3)
    if e > 0.9:
        for k in range(60):
            sd = -1 if k % 2 == 0 else 1
            ph = (e * rnd.uniform(0.4, 0.9) + rnd.uniform(0, 1)) % 1
            x = lerp(960 + sd * 260, 960, ph) + rnd.uniform(-60, 60) * (1 - ph)
            y = lerp(380, 120, ph) + rnd.uniform(-40, 40)
            col = "#5fb8ff" if sd < 0 else "#ffc84a"
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(4, 10):.1f}" fill="{col}" opacity="{0.9*(1-ph):.2f}"/>'
        s += glowe(960, 160, 300, 200, "#ffffff", 0.5 * ease((e - 1) / 2))
    s += B.hud("10:13:50 • P 99%", col="#ff4a5a")
    return cam(s, 960, 520, 1.0 + 0.08 * ease(e / 4)) + B.vignette(0.5)


def streams(t):
    e = t - 70.5
    s = wideZ("LZ", t, True, dict(R.EX["calm"], lid=0.7, look=(4, -2)), dict(R.EX["calm"], lid=0.7, look=(5, -2)),
              dict(wl=(330, -1160), wr=(-150, -1050)))
    core = (1470, 470)
    for who, col, sd in (("rz", "#5fb8ff", -1), ("tz", "#ffc84a", 1)):
        a = anc("LZ", t, who)
        hx, hy = a["x"], a["y"] - a["h"] * 0.62
        rnd = random.Random(7 if sd < 0 else 9)
        for k in range(46):
            ph = (e * rnd.uniform(0.5, 1.0) + rnd.uniform(0, 1)) % 1
            x, y = lerp(hx, core[0], ph) + rnd.uniform(-30, 30) * math.sin(ph * 3.14), lerp(hy, core[1], ph) + rnd.uniform(-30, 30) * math.sin(ph * 3.14)
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(3, 9):.1f}" fill="{col}" opacity="{0.85*min(1, e*1.5):.2f}"/>'
        s += glowe(hx, hy, 160, 200, col, 0.45)
    s += glowe(core[0], core[1], 300 + 200 * ease(e / 3.3), 300 + 200 * ease(e / 3.3), "#ffffff", 0.4 + 0.4 * ease(e / 3.3))
    # the silent blue shockwave
    if t > 73.8:
        w = (t - 73.8) / 1.6
        r = 40 + 2400 * ease(w)
        s += f'<circle cx="{core[0]}" cy="{core[1]}" r="{r:.0f}" fill="none" stroke="#bff0ff" stroke-width="{120*(1-min(1,w))+10:.0f}" opacity="{max(0, 0.9 - w*0.5):.2f}"/>'
        s += f'<circle cx="{core[0]}" cy="{core[1]}" r="{r*0.92:.0f}" fill="#5fb8ff" opacity="{0.35*min(1, w*2):.2f}"/>'
    sh = F.shake(t, 73.8, 12, 2)
    s = cam(s, lerp(960, 1150, ease(e / 3.3)), 520, 1.0 + 0.08 * ease(e / 3.3), *sh)
    s += flash("#e8f8ff", (t - 74.6) / 0.9) if t > 74.6 else ""
    return s + B.vignette(0.5)


def shotH(t):
    if t < 66.5:
        s = wideZ("LZ", t, True, dict(R.EX["calm"], look=(4, -2)), dict(R.EX["calm"], look=(5, -2)),
                  dict(wl=(lerp(232, 330, ease((t - 64.5) / 1.2)), lerp(-830, -1160, ease((t - 64.5) / 1.2))), wr=(-232, -830)))
        s += B.hud("10:13:50 • P 99%", col="#ff4a5a")
        s += flash("#000000", 1 - (t - 63.6) / 0.3) if t < 63.9 else ""
        return s + B.vignette(0.6)
    if t < 70.5:
        return core_hands(t)
    if t < 76.0:
        return streams(t)
    o = 1 - ease((t - 76.0) / 4.0)       # white slowly gives way to the calm lab
    s = wideZ("LG", 76.0 + 0.0 * t, True, dict(R.EX["calm"], lid=1.0), dict(R.EX["calm"], lid=1.0))
    return s + flash("#e8f8ff", o) + B.vignette(0.5)


def shotI(t):
    if t < 84.0:
        s = wideZ("LG", t, True, dict(R.EX["calm"], lid=1.0), dict(R.EX["calm"], lid=1.0))
        return s + B.vignette(0.5)
    if t < 88.2:
        u = ease((t - 84.3) / 3.6)
        return dissolve(basement2035(t), u, 31, label="2035") + B.vignette(0.55)
    if t < 92.5:
        u = ease((t - 88.4) / 3.8)
        return dissolve(basement2045(t), u, 41, label="2045") + B.vignette(0.55)
    return flash("#e8f8ff", 1.0) if t > 93.0 else (dissolve(basement2045(t), 1.0, 41) + flash("#e8f8ff", (t - 92.5) / 0.5))


def title(t):
    o = min(1, (t - 95.8) / 0.8) * (1 - max(0, (t - 98.2) / 0.6))
    s = '<rect width="1920" height="1080" fill="#000"/>'
    s += f'<g opacity="{o:.2f}"><text x="960" y="560" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="120" fill="#f4efe3">दो वक़्त, एक रात</text>'
    s += '<text x="960" y="640" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="40" fill="#9ad8ff" letter-spacing="4">PART 5 · अलविदा</text></g>'
    return s + (flash("#e8f8ff", 1 - (t - 95.5) / 0.4) if t < 95.9 else "")


SHOTS = [(3.0, shotA), (16.0, shotB), (30.0, shotC), (44.0, shotD), (56.0, shotE), (60.2, shotF), (63.6, shotG),
         (80.0, shotH), (95.5, shotI), (99, title)]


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
