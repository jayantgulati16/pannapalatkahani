"""DO WAQT, EK RAAT — PART 6 (≈74 s): 2025 epilogue — tears without a reason; walk into the snow; the terminal line; end card.
A wake 0–6 · B Raghav 6–12.5 · C Tara + monitor 12.5–21 · D narration 21–35 · E Raghav 35–42 · F Tara 42–49 · G snow 49–58 · H terminal 58–66 · end 66–74
"""
import sys, math, json, random, pathlib
HERE = pathlib.Path(__file__).parent
Y = HERE.parent
for p in (Y, Y / "part1", Y / "part2", Y / "part3", Y / "part4", Y / "part5", HERE):
    sys.path.insert(0, str(p))
import real as R
import board as B
import board2 as P2
import film as F
import rig_real as G
import film_p3 as P3

FPS = 24
END = 81.0
V = {"d1": 6.4, "d2": 12.9, "n1": 21.5, "d3": 35.4, "d4": 42.4, "o1": 68.8}
DUR = json.load(open(HERE / "voice/durations.json"))
LV = {k: F.levels(HERE / f"voice/p_{k}.wav") for k in V}
PL = Y / "set3d" / "plates"
ANC = json.load(open(PL / "LG.json"))
ease, lerp, cam, flash, black, glowe = F.ease, F.lerp, F.cam, F.flash, F.black, B.glowe
plate, put, tint = P3.plate, P3.put, P3.tint
CALM = "0.95 0 0 0 0.02  0 0.98 0 0 0.02  0 0 1.0 0 0.03  0 0 0 1 0"


def lip(key, t, rest):
    k = int(round((t - V[key]) * FPS)); lv = LV[key]
    if k < 0 or k >= len(lv):
        return rest
    k -= k % 2
    v = lv[k]
    return rest if v < 0.18 else f"o:{0.25 if v < 0.55 else 0.55 if v < 0.95 else 0.8}"


SUBS = [("d1", "\"अरे… मैं तो कॉफ़ी लेने गया था ना? मैं अंदर कब आया?\""),
        ("d2", "\"पता नहीं… शायद एक माइनर सर्ज आया था,|और ऑटो-स्टेबलाइज़र ने खुद ही संभाल लिया। हम दोनों ठीक हैं।\""),
        ("n1", "दोनों के चेहरे आँसुओं से भीगे थे। कोई हादसा नहीं हुआ था…|फिर भी सीने में एक अजीब सा बोझ हल्का होने का एहसास था…|जैसे सदियों बाद कोई अपना मिल गया हो।"),
        ("d3", "\"पता नहीं क्यों, तारा…|पर आज तुम्हें देखकर ऐसा लग रहा है, जैसे मैंने तुम्हें बहुत सालों बाद देखा है।\""),
        ("d4", "\"अजीब बात है… मुझे भी बिल्कुल ऐसा ही लग रहा है।\""),
        ("o1", "कहानी अच्छी लगी हो, तो चैनल को सब्सक्राइब और फ़ॉलो करना मत भूलना…|ऐसी ही और बहुत सारी कहानियाँ आपका इंतज़ार कर रही हैं।|मिलते हैं… अगले पन्ने पर।")]


def subtitle(t):
    for key, txt in SUBS:
        a, d = V[key], DUR[key]
        if a - 0.1 <= t < a + d + 0.3:
            parts = txt.split("|")
            return F.subt(parts[min(len(parts) - 1, int((t - a) / (d / len(parts))))])
    return ""


def anc(t, who):
    k = round(t * FPS)
    ks = [x for x in map(int, ANC) if x < 1700]
    k = min(ks, key=lambda x: abs(x - k))
    return ANC[str(k)][who]


def wide(t, rex, tex, rpose=None, show=True):
    s = plate("LG", t)
    if show:
        a_t, a_r = anc(t, "tz"), anc(t, "rz")
        R.EX["_r"] = rex; R.EX["_t"] = tex; R.HEAD_TF = ""
        s += put(R.tara("_t", with_tablet=False), a_t, m=CALM)
        s += put(G.raghav("25", "_r", rpose or {}), a_r, m=CALM)
    return s


def rcu(t, ex, push=0.0, tilt=0.0):
    R.EX["_r"] = ex; R.HEAD_TF = f"rotate({tilt:.2f},0,140)"
    z = 2.45 + push
    s = plate("LTG", 0, 4, dx=-120, zoom=1.15)
    s += f'<g {tint(CALM)}><g transform="translate(780,{30 + 1735*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25("_r", cups=False)}</g></g>'
    return s


def tcu(t, ex, zoom=2.3, tilt=-2.0):
    return P3.tara_cu(t, ex, zoom, tilt=tilt, m=CALM, bg="LTG")


def clasp(t):
    e = t - 3.4
    s = plate("LTG", 0, 7) + '<rect width="1920" height="1080" fill="#000" opacity="0.25"/>'
    s += glowe(960, 560, 700, 450, "#ffe7b0", 0.35)
    S, ST = R.R25, R.TARA
    tr = 6 * math.sin(e * 3)
    s += f'<g transform="translate(1010,{560 + tr:.0f}) rotate(90) scale(3.3)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (2, -120), (4, -280), 56, 66), R.lg(ST["skin"], ST["skinL"], ST["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((4, -230), (6, -300), (8, -420), 84, 90), R.lg(ST["coat"], "#ffffff", "#b9c1cf"), R.OLC, 2.4)
    s += R.hand(0, 0, ST, -1, sc=1.15) + "</g>"
    s += f'<g transform="translate(900,{590 + tr:.0f}) rotate(-90) scale(3.4)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (4, -120), (8, -280), 62, 72), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((8, -230), (10, -300), (12, -420), 90, 96), R.lg(S["jacket"]), R.OLC, 2.4)
    s += R.hand(0, 0, S, 1, sc=1.25) + "</g>"
    return cam(s, 960, 560, 1.05 + 0.08 * ease(e / 2.6)) + B.vignette(0.55)


def shotA(t):
    if 3.4 <= t < 6.0:
        return clasp(t)
    lid = 1.0 - ease((t - 1.0) / 0.5)
    rex = dict(R.EX["confused"]); rex.update(lid=max(lid, 0.12), look=(-2 if t > 2.2 else 0, 0))
    tex = dict(R.EX["teary"]); tex.update(lid=max(1.0 - ease((t - 1.4) / 0.5), 0.15), look=(4 if t > 2.4 else 0, -1), mouth="tight")
    s = wide(t, rex, tex, dict(wl=(lerp(330, 232, ease(t / 1.5)), lerp(-1160, -830, ease(t / 1.5))), wr=(-232, -830)))
    s = cam(s, 1150, 600, 1.35 + 0.08 * ease(t / 3.4))
    s += B.hud("19 DEC 2025 • 10:14 PM", col="#8affc1")
    s += flash("#e8f8ff", 1 - t / 1.0) if t < 1.0 else ""
    return s + B.vignette(0.55)


def shotB(t):
    ex = dict(R.EX["confused"]); ex.update(mouth=lip("d1", t, "neutral"), look=(2 * math.sin(t * 0.8), 0))
    b = F.blink(t, (8.2, 11.4))
    if b:
        ex["lid"] = b
    return rcu(t, ex, push=0.12 * ease((t - 6) / 6.5), tilt=1.5 * math.sin(t * 0.5)) + B.vignette(0.6)


def monitor_safe(t):
    s = '<rect width="1920" height="1080" fill="#05080c"/>'
    s += '<rect x="260" y="160" width="1400" height="760" rx="20" fill="#0b1420" stroke="#2a3a4a" stroke-width="14"/>'
    s += '<text x="960" y="420" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="90" fill="#8affc1">PRESSURE: 12%</text>'
    s += '<text x="960" y="560" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="120" fill="#3aff6a">SAFE</text>'
    s += '<text x="960" y="700" text-anchor="middle" font-family="KalamL" font-size="44" fill="#7ff6ff">AUTO-STABILIZER • OK</text>'
    s += glowe(960, 520, 700, 300, "#3aff6a", 0.15)
    return cam(s, 960, 540, 1.0 + 0.05 * ease((t - 16) / 2)) + B.vignette(0.6)


def shotC(t):
    if 16.0 <= t < 18.2:
        return monitor_safe(t)
    ex = dict(R.EX["teary"]); ex.update(mouth=lip("d2", t, "soft"), look=(6 if t < 16 else 2, 0), lid=0.2)
    b = F.blink(t, (14.3, 19.6))
    if b:
        ex["lid"] = b
    return tcu(t, ex, 2.3, tilt=-2 + math.sin(t * 0.5)) + B.vignette(0.6)


def shotD(t):
    if t < 25.0:   # Raghav touches his own wet cheek, puzzled
        u = ease((t - 21.6) / 0.9)
        ex = dict(R.EX["confused"]); ex.update(look=(0, 2), lid=0.25)
        R.EX["_r"] = ex; R.HEAD_TF = "rotate(-3,0,140)"
        pose = dict(wr=(lerp(-232, -95, u), lerp(-830, -1525, u)), hand_rot_r=lerp(0, 160, u), wl=(232, -830))
        a = anc(t, "rz")
        s = plate("LG", t) + put(G.raghav("25", "_r", pose), a, m=CALM)
        s = cam(s, a["x"], a["y"] - a["h"] * 0.78, 2.6)
        return s + B.vignette(0.6)
    if t < 29.0:
        ex = dict(R.EX["teary"]); ex.update(look=(0, 2), lid=0.3, mouth="soft")
        return tcu(t, ex, 2.45, tilt=-4) + B.vignette(0.6)
    rex = dict(R.EX["teary"]); rex.update(look=(5, -1), mouth="soft", lid=0.25)
    tex = dict(R.EX["teary"]); tex.update(look=(-5, -1), mouth="soft", lid=0.25)
    s = wide(t, rex, tex)
    s = cam(s, 1180, 560, 1.3 + 0.35 * ease((t - 29) / 6))
    return s + B.vignette(0.55)


def shotE(t):
    ex = dict(R.EX["teary"]); ex.update(mouth=lip("d3", t, "soft"), look=(3, 0), lid=0.28)
    b = F.blink(t, (37.4, 40.6))
    if b:
        ex["lid"] = b
    return rcu(t, ex, push=0.25 * ease((t - 35) / 7), tilt=1.5) + B.vignette(0.65)


def shotF(t):
    ex = dict(R.EX["teary"]); ex.update(mouth=lip("d4", t, "smile" if t > 47.8 else "soft"), look=(-3, 0), lid=0.25)
    return tcu(t, ex, 2.4 + 0.2 * ease((t - 42) / 7), tilt=-3 + 2 * ease((t - 45) / 2)) + B.vignette(0.65)


def snow_scene(t):
    e = t - 49.0
    s = f'<rect width="1920" height="1080" fill="{R.lg("#0a1430", "#1a2a50", "#050a18", horiz=False)}"/>'
    s += glowe(1500, 180, 260, 260, "#f4f0e0", 0.35) + '<circle cx="1500" cy="180" r="60" fill="#f4f0e0"/>'
    s += '<path d="M0,620 L260,420 L480,560 L760,360 L1040,580 L1300,400 L1560,560 L1920,380 L1920,1080 L0,1080 Z" fill="#1a2440"/>'
    s += '<path d="M260,420 L330,470 L230,460 Z M760,360 L840,430 L700,420 Z M1300,400 L1380,460 L1250,450 Z" fill="#dfe8f4"/>'
    s += '<path d="M0,760 L320,640 L620,720 L980,620 L1320,740 L1640,650 L1920,720 L1920,1080 L0,1080 Z" fill="#26324e"/>'
    # institute behind, windows lit
    s += '<rect x="80" y="520" width="560" height="300" fill="#2a3450"/>'
    for i in range(6):
        for j in range(3):
            s += f'<rect x="{110 + i*85}" y="{550 + j*80}" width="50" height="45" fill="#ffd98a" opacity="{0.9 if (i+j) % 3 else 0.3}"/>'
    s += '<path d="M0,840 C500,800 1400,820 1920,800 L1920,1080 L0,1080 Z" fill="#e8eef6"/>'
    s += '<path d="M860,1080 C900,960 940,880 960,840 C980,880 1020,960 1060,1080 Z" fill="#cfd8e6"/>'
    for x in (520, 1400):
        s += f'<rect x="{x-6}" y="600" width="12" height="260" fill="#1a1a22"/><circle cx="{x}" cy="600" r="16" fill="#ffe7a8"/>' + glowe(x, 620, 220, 260, "#ffcf8a", 0.4)
    # two silhouettes walking away, holding hands
    k = ease(e / 8.5)
    sc = lerp(0.42, 0.14, k)
    y = lerp(1060, 860, k)
    ph = e * 0.9
    sil = '0 0 0 0 0.03  0 0 0 0 0.04  0 0 0 0 0.07  0 0 0 1 0'
    R.EX["_w"] = dict(R.EX["calm"]); R.HEAD_TF = ""
    pose = G.run_pose(ph, 0.35); pose["fist"] = False; pose["wl"] = (200, -930)
    s += f'<g {tint(sil)}><g transform="translate({960 - 120*sc*2:.0f},{y:.0f}) scale({sc:.3f})">{G.raghav("25", "_w", pose)}</g></g>'
    tb = P2.tara_back()
    s += f'<g {tint(sil)}><g transform="translate({960 + 120*sc*2:.0f},{y + 8*math.sin(ph*6.28):.0f}) scale({sc*0.96:.3f})">{tb}</g></g>'
    rnd = random.Random(4)
    for i in range(140):
        x0, y0, sp = rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(40, 110)
        yy = (y0 + sp * e) % 1100 - 10
        xx = x0 + 30 * math.sin(e * 0.8 + i)
        s += f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{rnd.uniform(1.5, 4.5):.1f}" fill="#ffffff" opacity="{rnd.uniform(0.5, 0.95):.2f}"/>'
    s = cam(s, 960, 600, 1.0 + 0.06 * ease(e / 9))
    s += black(1 - e / 0.8) if e < 0.8 else ""
    s += black((t - 57.4) / 0.6) if t > 57.4 else ""
    return s + B.vignette(0.5)


def terminal(t):
    if t < 60.0:   # the empty lab, camera drifts back
        s = plate("LG", t) + B.vignette(0.55)
        return s + (black(1 - (t - 58.0) / 0.6) if t < 58.6 else "")
    e = t - 60.0
    s = '<rect width="1920" height="1080" fill="#020406"/>'
    s += '<rect x="160" y="200" width="1600" height="680" rx="16" fill="#03100c" stroke="#123a2a" stroke-width="10"/>'
    lines = ["[2 QUANTUM TETHERS MERGED: 2035 & 2045 — ERASED.]", "[PRESENT TIMELINE: SAVED.]"]
    for i, ln in enumerate(lines):
        n = int(max(0, (e - i * 1.6) * 28))
        txt = ln[:n]
        cur = "█" if (n < len(ln) or (i == 1 and (e * 2) % 1 < 0.5)) and n > 0 else ""
        s += f'<text x="230" y="{460 + i*110}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="46" fill="#5fff9a">{txt}{cur}</text>'
    s += glowe(960, 540, 900, 400, "#3aff6a", 0.08)
    for y in range(200, 880, 6):
        s += f'<rect x="160" y="{y}" width="1600" height="2" fill="#000" opacity="0.25"/>'
    off = ease((t - 65.2) / 0.3)
    if off > 0:
        s += f'<rect x="160" y="{540 - 340*(1-off):.0f}" width="1600" height="{680*(1-off):.0f}" fill="#000"/>' if off < 1 else '<rect width="1920" height="1080" fill="#000"/>'
    return cam(s, 960, 540, 1.0 + 0.05 * ease(e / 5))


def endcard(t):
    o = min(1, (t - 66.4) / 1.0)
    s = '<rect width="1920" height="1080" fill="#000"/>'
    rnd = random.Random(8)
    for i in range(80):
        s += f'<circle cx="{rnd.uniform(0,1920):.0f}" cy="{(rnd.uniform(0,1080) + (t-66)*rnd.uniform(20,60)) % 1080:.0f}" r="{rnd.uniform(1,3):.1f}" fill="#ffffff" opacity="{0.4*o:.2f}"/>'
    up = ease((t - 68.4) / 0.8)
    ty = lerp(470, 300, up)
    s += f'<g opacity="{o:.2f}"><text x="960" y="{ty:.0f}" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="{lerp(130, 100, up):.0f}" fill="#f4efe3">दो वक़्त, एक रात</text>'
    s += f'<text x="960" y="{ty + lerp(90, 70, up):.0f}" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="{lerp(54, 44, up):.0f}" fill="#ffd24a">समाप्त</text></g>'
    if t > 68.6:
        a = ease((t - 68.6) / 0.6)
        clicked = t > 71.2
        pop = 1 + 0.08 * math.sin(min(1, max(0, (t - 71.2) / 0.3)) * 3.14)
        col, lab = ("#3a3a44", "SUBSCRIBED ✓") if clicked else ("#e01a2a", "SUBSCRIBE")
        s += f'<g opacity="{a:.2f}" transform="translate(760,{560 + 30*(1-a):.0f}) scale({pop:.3f})">'
        s += f'<rect x="-230" y="-60" width="460" height="120" rx="60" fill="{col}"/>'
        s += f'<text x="0" y="16" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="50" fill="#ffffff">{lab}</text></g>'
        ring = math.sin((t - 71.6) * 18) * 18 * max(0, 1 - (t - 71.6) / 1.2) if t > 71.6 else 0
        s += f'<g opacity="{a:.2f}" transform="translate(1080,{560 + 30*(1-a):.0f}) rotate({ring:.1f},0,-30)">'
        s += '<path d="M-38,30 C-38,-10 -30,-48 0,-52 C30,-48 38,-10 38,30 L50,42 L-50,42 Z" fill="#f4efe3"/><circle cx="0" cy="52" r="12" fill="#f4efe3"/><circle cx="0" cy="-58" r="7" fill="#f4efe3"/></g>'
        if t > 70.6 and t < 71.6:   # cursor clicks subscribe
            u = ease((t - 70.6) / 0.6)
            cx, cy = lerp(1400, 790, u), lerp(900, 590, u)
            s += f'<path d="M{cx:.0f},{cy:.0f} l0,44 l12,-12 l10,22 l8,-4 l-10,-22 l18,0 Z" fill="#ffffff" stroke="#000" stroke-width="3"/>'
        b = ease((t - 73.6) / 0.6)
        s += f'<g opacity="{b:.2f}"><rect x="1170" y="510" width="620" height="100" rx="50" fill="none" stroke="#ff5d8f" stroke-width="5"/>'
        s += '<text x="1480" y="574" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="36" fill="#ff8fb0">FOLLOW @pannapalatkahani</text></g>'
        c = ease((t - 75.2) / 0.8)
        s += f'<g opacity="{c:.2f}"><text x="960" y="770" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="46" fill="#bff9ff">ऐसी और बहुत सारी कहानियाँ… हर दिन एक नया पन्ना 📖</text>'
        s += '<text x="960" y="850" text-anchor="middle" font-family="Kalam" font-size="38" fill="#9aa6c4">क्या तुम अपने भविष्य को मिटा पाते? कमेंट में बताओ ❤️</text></g>'
    s += black((t - 80.3) / 0.7) if t > 80.3 else ""
    return s


SHOTS = [(6.0, shotA), (12.5, shotB), (21.0, shotC), (35.0, shotD), (42.0, shotE), (49.0, shotF), (58.0, snow_scene),
         (66.0, terminal), (99, endcard)]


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
