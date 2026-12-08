"""DO WAQT, EK RAAT — PART 3 (≈76 s): Lab-4. Tara is alive, but she is the Tara of 2045 (first twist) and she locked the door herself.
Jayant 8 Dec: "next video ready kro no need my approval". 3D plates: set3d LA (wide), LT (close-up bg), LH (alarm, memory).
A wide 0–5.6 · B Tara CU 5.6–15.4 · C wide 15.4–20 · D Raghav CU 20–24 · E monitor + Tara 24–35 · F Raghav 35–43 · G Tara 43–48.6
H memory (hologram) 48.6–59.5 · I Tara 59.5–66.5 · J "अंदर से?" + Raghav 66.5–72.8 · title 72.8–76.5
"""
import sys, math, json, pathlib
HERE = pathlib.Path(__file__).parent
Y = HERE.parent
for p in (Y, Y / "part1", Y / "part2", HERE):
    sys.path.insert(0, str(p))
import real as R
import board as B
import film as F
import board2 as P2
import rig_real as G

FPS = 24
END = 76.5
V = {"r1": 3.4, "t1": 10.9, "n1": 15.8, "r1b": 20.3, "t2": 25.0, "r2": 35.3, "t3": 43.4, "t4": 49.0, "t5": 59.8}
DUR = json.load(open(HERE / "voice/durations.json"))
LV = {k: F.levels(HERE / f"voice/p_{k}.wav") for k in V if k != "n1"}
PL = Y / "set3d" / "plates"
ANC = json.load(open(PL / "LA.json"))
ease, lerp, cam, flash, black, glowe = F.ease, F.lerp, F.cam, F.flash, F.black, B.glowe


def lip(key, t, rest):
    k = int(round((t - V[key]) * FPS)); lv = LV[key]
    if k < 0 or k >= len(lv):
        return rest
    k -= k % 2
    v = lv[k]
    return rest if v < 0.18 else f"o:{0.3 if v < 0.55 else 0.65 if v < 0.95 else 0.9}"


SUBS = [("r1", "\"तारा! अभी सब छोड़ दो, मेरे साथ बाहर चलो!|दस बजकर पंद्रह मिनट पर इस रिएक्टर की मेन पाइप फटने वाली है!\""),
        ("t1", "\"तुम्हें दस साल लग गए… मशीन बनाने में, राघव?\""),
        ("n1", "लैब में… एक अजीब सा सन्नाटा छा गया।"),
        ("r1b", "\"तुम्हें… तुम्हें क्षण-सेतु के बारे में कैसे पता?\""),
        ("t2", "\"क्योंकि मैं 2025 की तारा नहीं हूँ, राघव।|मैं 2045 से आई हूँ… तुमसे भी दस साल आगे से।\""),
        ("r2", "\"ये कैसे हो सकता है? तुम आज रात मर गई थीं!|मैंने… मैंने तुम्हारी चिता को आग दी थी, तारा!\""),
        ("t3", "\"हाँ… पहली बार मैं मरी थी।\""),
        ("t4", "\"दस बजकर तेरह मिनट पर प्रेशर ओवरलोड हुआ।|अगर कोई साठ सेकंड तक अंदर से वाल्व पकड़कर न रखता…|तो पूरा शिमला राख हो जाता।\""),
        ("t5", "\"कोई हादसा नहीं था, राघव…|मैंने खुद… दरवाज़ा अंदर से लॉक किया था।\"")]


def subtitle(t):
    for key, txt in SUBS:
        a, d = V[key], DUR[key]
        if a - 0.1 <= t < a + d + 0.3:
            parts = txt.split("|")
            return F.subt(parts[min(len(parts) - 1, int((t - a) / (d / len(parts))))])
    return ""


def plate(pid, t, blur=0, dx=0, zoom=1.0):
    files = sorted(f.name for f in (PL / pid).glob("f*.jpg"))
    k = round(t * FPS)
    want = f"f{k:04d}.jpg"
    name = want if want in files else min(files, key=lambda n: abs(int(n[1:5]) - k))
    f = f' {B.blurf(blur)}' if blur else ""
    w, h = 1920 * zoom, 1080 * zoom
    return f'<image href="../../set3d/plates/{pid}/{name}" x="{dx - (w-1920)/2:.0f}" y="{-(h-1080)/2:.0f}" width="{w:.0f}" height="{h:.0f}" preserveAspectRatio="none"{f}/>'


def anc(t, who):
    k = round(t * FPS)
    ks = sorted(map(int, ANC))
    k = min(ks, key=lambda x: abs(x - k))
    return ANC[str(k)][who]


def tint(m):
    i = R.uid("tn")
    R.DEFS.append(f'<filter id="{i}"><feColorMatrix type="matrix" values="{m}"/></filter>')
    return f'filter="url(#{i})"'


LABTINT = "0.86 0 0 0 0  0 0.95 0 0 0.01  0 0 1.04 0 0.03  0 0 0 1 0"
HOLO = "0.1 0.2 0.1 0 0.02  0.25 0.55 0.2 0 0.08  0.3 0.6 0.3 0 0.16  0 0 0 1 0"


def put(svg, a, extra=1.0, m=LABTINT):
    sc = a["h"] / 1700 * extra
    return f'<g {tint(m)}><g transform="translate({a["x"]:.1f},{a["y"]:.1f}) scale({sc:.4f})" filter="url(#paint)">{svg}</g></g>'


def tara_cu(t, ex, zoom=2.1, x=1150, top=-1650, tilt=0.0, hands=0.0, m=LABTINT, bg="LT"):
    R.EX["_t"] = ex
    R.HEAD_TF = f"rotate({tilt:.2f},0,140)"
    breath = 1 + 0.006 * math.sin(t * 2 * math.pi / 3.4)
    s = plate(bg, 0, 4) if bg else ""
    s += f'<g {tint(m)}><g transform="translate({x},{40 - top*zoom:.1f}) scale({zoom:.4f},{zoom*breath:.4f})" filter="url(#paint)">{R.tara("_t")}</g></g>'
    if hands > 0:   # Raghav's hands on her shoulders from behind (shaking)
        S = R.R25
        sh = 10 * math.sin(t * 22) * (t < V["r1"] + DUR["r1"])
        for sd, hx in ((-1, x - 300), (1, x + 300)):
            y = lerp(-500, 300, hands)
            s += f'<g transform="translate({hx + sh:.0f},{y:.0f}) rotate({-14*sd}) scale(2.4)" filter="url(#paint)">'
            s += R.P_(R.limb((0, -10), (4, -120), (8, -260), 70, 80), R.lg(S["jacket"]), R.OLC, 2.4)
            s += R.hand(0, 0, S, sd, sc=1.25) + "</g>"
    return s


def raghav_cu(t, ex, zoom=2.45, x=780, tilt=0.0, m=LABTINT, push=0.0):
    R.EX["_r"] = ex
    R.HEAD_TF = f"rotate({tilt:.2f},0,140)"
    z = zoom + push
    s = plate("LT", 0, 4, dx=-120, zoom=1.15)
    s += f'<g {tint(m)}><g transform="translate({x},{30 + 1735*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25("_r", cups=False)}</g></g>'
    return s


# ------------------------------------------------------------------ shots
def shotA(t):
    a_t, a_r = anc(t, "ta"), anc(t, "ra")
    run = ease((t - 1.2) / 2.4)
    ex = dict(R.EX["calm"]); b = F.blink(t, (2.2, 4.8))
    if b:
        ex["lid"] = b
    R.EX["_t"] = ex
    s = plate("LA", t)
    if t > 1.0:
        exr = dict(R.EX["panic"]); exr.pop("sweat", None); exr.update(mouth=lip("r1", t, "o:0.35"))
        R.EX["_r"] = exr
        R.HEAD_TF = ""
        pose = G.run_pose((t - 1.2) * 1.75, 1 - ease((t - 3.2) / 0.5)) if t < 3.7 else dict(wl=(150, -1050), wr=(-150, -1050), bob=6 * math.sin(t * 9))
        s += put(G.raghav("25", "_r", pose), a_r)
    R.HEAD_TF = ""
    s += put(R.tara("_t"), a_t)
    s += B.vignette(0.55)
    s += B.hud("LAB-4 • 10:07 PM", col="#7ff6ff")
    s += black(1 - t / 0.8) if t < 0.8 else ""
    return s


def shotB(t):
    d = t - 5.6
    ex = dict(R.EX["calm"])
    ex["mouth"] = lip("t1", t, "tight")
    ex["look"] = (1.5 * math.sin(t * 0.5), 1.0)
    if t > 8.2:
        ex["tears"] = True; ex["brow"] = (-9, 4)
    b = F.blink(t, (7.0, 9.6, 13.2))
    if b:
        ex["lid"] = b
    hands = ease((d - 0.3) / 0.5) * (1 - ease((t - 10.6) / 0.5))
    s = tara_cu(t, ex, 2.1 + 0.15 * ease(d / 9.8), tilt=-2 + 2 * math.sin(d * 0.4), hands=hands)
    s += B.vignette(0.6)
    return s


def shotC(t):
    a_t, a_r = anc(t, "ta"), anc(t, "ra")
    exr = dict(R.EX["panic"]); exr.pop("sweat", None); exr.update(mouth="o:0.25", wide=1.15, brow=(-18, -10))
    R.EX["_r"] = exr; R.HEAD_TF = ""
    s = plate("LA", t)
    s += put(G.raghav("25", "_r", dict(wl=(lerp(150, 232, ease((t - 17) / 1)), lerp(-1050, -830, ease((t - 17) / 1))),
                                      wr=(lerp(-150, -232, ease((t - 17) / 1)), lerp(-1050, -830, ease((t - 17) / 1))))), a_r)
    ex = dict(R.EX["calm"]); ex["tears"] = True
    R.EX["_t"] = ex
    s += put(R.tara("_t"), a_t)
    s = cam(s, 960, 540, 1.0 + 0.06 * ease((t - 15.4) / 4.6))
    s += B.vignette(0.6)
    return s


def shotD(t):
    ex = dict(R.EX["panic"]); ex.pop("sweat", None)
    ex.update(mouth=lip("r1b", t, "o:0.2"), look=(-4, 0), wide=1.2, brow=(-20, -12))
    rec = ease((t - 20.0) / 0.4)
    s = raghav_cu(t, ex, tilt=-3 * rec, push=-0.12 * rec + 0.1 * ease((t - 21) / 3))
    s += B.vignette(0.6)
    return s


def monitor(t):
    d = t - 24.0
    s = '<rect width="1920" height="1080" fill="#05080c"/>'
    s += f'<rect x="160" y="100" width="1600" height="880" rx="20" fill="#0b1420" stroke="#2a3a4a" stroke-width="14"/>'
    for k in range(14):
        s += f'<line x1="200" y1="{150 + k*60}" x2="1720" y2="{150 + k*60}" stroke="#123040" stroke-width="2"/>'
    s += '<text x="960" y="230" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="60" fill="#7ff6ff">KSHAN-SETU · ACTIVE BRIDGES</text>'
    rows = [("BRIDGE 2035  →  2025", f"10:{58 - int(d):02d}", "#7ff6ff", 0.0),
            ("BRIDGE 2045  →  2025", f"09:{42 - int(d):02d}", "#ffb02e", 1.0)]
    for i, (lab, tm, col, delay) in enumerate(rows):
        o = min(1, max(0, (d - delay) / 0.5))
        y = 430 + i * 220
        s += f'<g opacity="{o:.2f}"><rect x="260" y="{y-110}" width="1400" height="170" rx="14" fill="#0e1c28" stroke="{col}" stroke-width="5"/>'
        s += f'<text x="320" y="{y}" font-family="KalamL" font-weight="700" font-size="70" fill="{col}">{lab}</text>'
        s += f'<text x="1600" y="{y}" text-anchor="end" font-family="KalamL" font-weight="700" font-size="90" fill="{col}">{tm}</text></g>'
    if d > 1.4:
        s += glowe(960, 650, 760, 140, "#ffb02e", 0.25 * (0.6 + 0.4 * math.sin(t * 8)))
    s = cam(s, 960, lerp(540, 650, ease((d - 1.2) / 1.5)), 1.0 + 0.25 * ease((d - 1.2) / 1.5))
    s += B.vignette(0.6)
    return s


def shotE(t):
    if t < 26.8:
        return monitor(t)
    ex = dict(R.EX["calm"]); ex.update(mouth=lip("t2", t, "sadsmile"), tears=True, brow=(-8, 2), look=(0.5, 0.5))
    b = F.blink(t, (28.3, 31.9))
    if b:
        ex["lid"] = b
    s = tara_cu(t, ex, 2.2 + 0.15 * ease((t - 26.8) / 8), tilt=-3 + 1.5 * math.sin(t * 0.6))
    s += B.vignette(0.6)
    return s


def shotF(t):
    d = t - 35.0
    ex = dict(R.EX["panic"]); ex.pop("sweat", None)
    ex.update(mouth=lip("r2", t, "tight"), look=(-3, 0), wide=1.1, brow=(-18, -6))
    if t > 39.0:
        ex.update(tears=True, wet=True, brow=(-16, 6), wide=1.0, lid=0.2)
    s = raghav_cu(t, ex, tilt=-2 + 2 * math.sin(d * 3) * (t > 39.5), push=0.25 * ease(d / 8))
    sx, sy = F.shake(t, 40.6, 6, 3)
    s = cam(s, 960, 540, 1.0, sx, sy)
    s += B.vignette(0.65)
    return s


def shotG(t):
    ex = dict(R.EX["broken"]); ex.update(mouth=lip("t3", t, "sadsmile"))
    b = F.blink(t, (46.6,))
    if b:
        ex["lid"] = b
    s = tara_cu(t, ex, 2.45 + 0.2 * ease((t - 43) / 5.6), tilt=-4)
    s += B.vignette(0.65)
    return s


def holo_wrap(s, t):
    R.DEFS.append('<pattern id="scan" width="8" height="6" patternUnits="userSpaceOnUse"><rect width="8" height="2" fill="#bff9ff" opacity="0.18"/></pattern>')
    g = (t * 7) % 1
    jit = 14 if g < 0.08 else 0
    out = f'<g transform="translate({jit},0)">{s}</g>'
    out += '<rect width="1920" height="1080" fill="url(#scan)"/>'
    out += '<rect width="1920" height="1080" fill="#5ff3ff" opacity="0.06"/>'
    return out


def wheel(t, kind):
    """CU insert: her hand(s) on the door lock wheel (kind 'lock') or on the red valve (kind 'valve')"""
    S = R.TARA
    if kind == "lock":
        s = f'<rect width="1920" height="1080" fill="{R.lg("#6a747e", "#9aa6b2", "#3a424a")}"/>'
        rot = -140 * ease((t - 52.3) / 1.6)
        s += glowe(960, 540, 700, 500, "#ff6a2a", 0.3)
        g = f'<g transform="translate(960,560) rotate({rot:.1f})">'
        g += '<circle r="300" fill="none" stroke="#2a323a" stroke-width="60"/><circle r="300" fill="none" stroke="#8a96a2" stroke-width="36"/>'
        for a in range(0, 360, 60):
            g += f'<line x1="0" y1="0" x2="{300*math.cos(math.radians(a)):.0f}" y2="{300*math.sin(math.radians(a)):.0f}" stroke="#4a545e" stroke-width="34"/>'
        g += '<circle r="70" fill="#3a424a" stroke="#1a2026" stroke-width="8"/>'
        g += f'<g transform="translate(250,-170) rotate(120) scale(2.6)">' + R.hand(0, 0, S, 1, sc=1.2) + "</g>"
        g += "</g>"
        s += g
        s += '<text x="960" y="150" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="56" fill="#ff8a6a">LOCKED · INSIDE</text>' if t > 53.6 else ""
        return s
    s = '<rect width="1920" height="1080" fill="#1a0a08"/>' + glowe(960, 560, 1000, 700, "#ff4a1a", 0.55 + 0.1 * math.sin(t * 14))
    sh = 6 * math.sin(t * 37)
    s += f'<g transform="translate({960+sh:.0f},560)"><circle r="330" fill="none" stroke="#5a0a10" stroke-width="80"/><circle r="330" fill="none" stroke="#c8202a" stroke-width="50"/>'
    for a in range(0, 360, 45):
        s += f'<line x1="0" y1="0" x2="{330*math.cos(math.radians(a)):.0f}" y2="{330*math.sin(math.radians(a)):.0f}" stroke="#9a1a20" stroke-width="30"/>'
    s += '<circle r="80" fill="#6a1a1a"/>'
    for sd in (-1, 1):
        s += f'<g transform="translate({330*sd},{-40}) rotate({-90*sd}) scale(2.7)">' + R.hand(0, 0, S, sd, sc=1.2) + "</g>"
    s += "</g>"
    for k in range(6):
        ph = (t * 0.8 + k * 0.17) % 1
        s += f'<ellipse cx="{700 + k*100:.0f}" cy="{900 - ph*700:.0f}" rx="{90+90*ph:.0f}" ry="{50+40*ph:.0f}" fill="#e8e0d8" opacity="{0.25*(1-ph):.2f}"/>'
    sec = max(0, 60 - int((t - 54.5) * 12))
    s += f'<text x="1780" y="140" text-anchor="end" font-family="KalamL" font-weight="700" font-size="80" fill="#ff3a4a">00:{sec:02d}</text>'
    return s


def shotH(t):
    d = t - 48.6
    if t < 52.0:   # the first night: she stands at the door, alarms, P 98%
        s = plate("LH", 0)
        ex = dict(R.EX["calm"]); ex.update(look=(-5, 0), wet=True)
        R.EX["_h"] = ex; R.HEAD_TF = ""
        s += f'<g {tint("0.9 0 0 0 0.05  0 0.6 0 0 0  0 0 0.55 0 0  0 0 0 1 0")}><g transform="translate(700,{60 + 1650*0.72:.0f}) scale(0.72)" filter="url(#paint)">{R.tara("_h")}</g></g>'
        s += f'<rect width="1920" height="1080" fill="#ff2a2a" opacity="{0.10 + 0.08*math.sin(t*10):.2f}"/>'
        s += B.hud("10:13 PM • P 98%", col="#ff6a6a")
        s = cam(s, 960, 540, 1.0 + 0.08 * ease(d / 3.4))
    elif t < 54.5:
        s = wheel(t, "lock")
    elif t < 57.0:
        s = wheel(t, "valve")
    else:   # her face, straining, tears, red light
        ex = dict(R.EX["broken"]); ex.update(mouth="tight", lid=0.45, brow=(-14, 4))
        s = tara_cu(t, ex, 2.5, tilt=-5 + 1.5 * math.sin(t * 9), m="0.95 0 0 0 0.05  0 0.6 0 0 0  0 0 0.55 0 0  0 0 0 1 0", bg="LH")
        s += f'<rect width="1920" height="1080" fill="#ff3a1a" opacity="{0.14 + 0.06*math.sin(t*12):.2f}"/>'
    s = holo_wrap(s, t)
    s += B.vignette(0.6)
    s += flash("#bff9ff", 1 - d / 0.35) if d < 0.35 else ""
    s += flash("#bff9ff", (t - 59.2) / 0.3) if t > 59.2 else ""
    return s


def shotI(t):
    ex = dict(R.EX["broken"]); ex.update(mouth=lip("t5", t, "sadsmile"), lid=0.32)
    b = F.blink(t, (61.0, 63.9))
    if b:
        ex["lid"] = b
    s = tara_cu(t, ex, 2.35 + 0.25 * ease((t - 59.5) / 7), tilt=-3)
    s += B.vignette(0.65)
    s += flash("#bff9ff", 1 - (t - 59.5) / 0.4) if t < 59.9 else ""
    return s


def shotJ(t):
    if t < 67.3:   # flash: the newspaper "अंदर से?"
        import film_p2 as P
        s = P.shotA(11.4)
        s += flash("#ffffff", 0.35 * (1 - (t - 66.5) / 0.8))
        return s
    ex = dict(R.EX["broken"]); ex.update(mouth="tight", look=(0, 1.5), lid=0.35)
    s = raghav_cu(t, ex, tilt=2 * math.sin(t * 0.7), push=0.35 * ease((t - 67.3) / 5.5))
    s += B.vignette(0.7)
    s += black((t - 72.2) / 0.6) if t > 72.2 else ""
    return s


def title(t):
    o = min(1, (t - 73.0) / 0.8) * (1 - max(0, (t - 75.8) / 0.6))
    s = '<rect width="1920" height="1080" fill="#000"/>'
    s += f'<g opacity="{o:.2f}"><text x="960" y="560" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="120" fill="#f4efe3">दो वक़्त, एक रात</text>'
    s += '<text x="960" y="640" text-anchor="middle" font-family="KalamL" font-size="34" fill="#ffb02e" letter-spacing="6">PART 3 · 2045</text></g>'
    return s


SHOTS = [(5.6, shotA), (15.4, shotB), (20.0, shotC), (24.0, shotD), (35.0, shotE), (43.0, shotF), (48.6, shotG),
         (59.5, shotH), (66.5, shotI), (72.8, shotJ), (99, title)]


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
