"""DO WAQT, EK RAAT — PART 1 (≈1:25). Storyboard approved by Jayant 8 Dec ("Approve").
python3 film.py [frame ...]  -> frames/fNNNN.html ; node ../test/render.cjs-like renderer (render.cjs here) ; python3 mix.py ; encode
Timeline (s): 1 HOOK 0–9 · 2 BASEMENT 9–19.5 · 3 SCIENCE 19.5–33 · 4 KSHAN-SETU 33–58 (split 45.5–57.5) · 5 NOTE 58–72 · 6 BUTTON 72–84.5
"""
import sys, math, wave, json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import real as R
import board as B

FPS = 24
END = 84.5
V = {"v1": 5.8, "v2": 10.0, "v3": 20.0, "v4": 33.3, "v5": 40.0, "v6": 58.3, "v7": 62.5, "v8": 77.0}
DUR = json.load(open(HERE / "voice/durations.json"))


def levels(path):
    w = wave.open(str(path))
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    hop = w.getframerate() // FPS
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x), hop)])
    return np.clip(e / (np.percentile(e, 95) + 1e-9), 0, 1.2)


LV = {k: levels(HERE / f"voice/p_{k}.wav") for k in ("v1", "v8")}


def lip(key, t, rest):
    k = int(round((t - V[key]) * FPS))
    lv = LV[key]
    if k < 0 or k >= len(lv):
        return rest
    k -= k % 2
    v = lv[k]
    if v < 0.18:
        return rest
    return f"o:{0.35 if v < 0.55 else 0.8 if v < 0.95 else 1.0}"


def blink(t, times):
    for b in times:
        if b <= t < b + 0.15:
            return 1.0
        if b + 0.15 <= t < b + 0.23:
            return 0.55
    return None


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def shake(t, t0, amp=14, decay=5):
    if t < t0:
        return 0, 0
    d = t - t0
    a = amp * math.exp(-d * decay)
    return a * math.sin(d * 63), a * math.cos(d * 51)


def cam(inner, cx, cy, z, sx=0, sy=0):
    return f'<g transform="translate({960+sx:.1f},{540+sy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})">{inner}</g>'


def flash(col, op):
    return f'<rect width="1920" height="1080" fill="{col}" opacity="{max(0,min(1,op)):.3f}"/>' if op > 0.001 else ""


def black(op):
    return flash("#000000", op)


def subt(text):
    return B.sub(text)


SUBS = [
    ("v1", "\"तारा!!\""),
    ("v2", "दस साल पहले, इसी रात… मैंने अपनी बीवी को खोया था।|आज रात… मैं उसे वापस लाने जा रहा हूँ।"),
    ("v3", "लोग सोचते हैं, टाइम मशीन में शरीर पीछे जाता है। झूठ।|एक सेकंड भी पीछे गए, तो धरती 30 किलोमीटर आगे निकल जाएगी…|और तुम स्पेस में गिर के मर जाओगे।"),
    ("v4", "इसलिए मैंने शरीर नहीं… सिर्फ़ यादें भेजने वाली मशीन बनाई।"),
    ("v5", "क्षण-सेतु। सिर्फ़ 12 मिनट।|2035 का मैं… अपने 24 साल के शरीर में।|और 2025 का मैं… यहाँ, इस ठंडे बेसमेंट में।"),
    ("v6", "जाने से पहले… मैंने अपने ही लिए एक नोट लिखा।"),
    ("v8", "\"रुको, तारा… मैं आ रहा हूँ।\""),
]


def subtitle(t):
    for key, txt in SUBS:
        a, d = V[key], DUR[key]
        if a - 0.1 <= t < a + d + 0.3:
            parts = txt.split("|")
            k = min(len(parts) - 1, int((t - a) / (d / len(parts))))
            return subt(parts[k])
    return ""


# ------------------------------------------------------------------ shot 1: HOOK
def shot1(t):
    s = ""
    if t < 3.0:
        sx, sy = shake(t, 2.0, 22, 3.5)
        R.HEAD_TF = ""
        blast = t >= 2.0
        ex = dict(R.EX["bright" if not blast else "panic"])
        ex.pop("sweat", None)
        if blast:
            ex["look"] = (6, -1)
        b = blink(t, (1.1,))
        if b and not blast:
            ex["lid"] = b
        R.EX["_f"] = ex
        z = 0.95 + 0.03 * t
        x, top, y0 = 760, -1735, 60
        bg = B.corridor() if blast else corridor_calm()
        ch = R.raghav25("_f", cups=not blast)
        scene = bg + B.place(ch, x, top, z, y0)
        if blast:
            d = t - 2.0
            for k, s_ in enumerate((-1, 1)):
                hx = x + s_ * 146 * 0.88 * z
                hy = y0 - top * z + (-930) * z
                fall = min(1, d / 0.55)
                cy = hy + 0.5 * 2600 * min(d, 0.55) ** 2
                rot = s_ * (35 + 120 * fall)
                if d < 0.62:
                    scene += f'<g transform="translate({hx:.0f},{cy:.0f}) rotate({rot:.0f}) scale({z:.2f})">{R.cup(0, 0)}</g>'
            if d >= 0.55:
                sp = min(1, (d - 0.55) / 0.25)
                for cxp in (x - 140 * z, x + 140 * z):
                    scene += f'<ellipse cx="{cxp:.0f}" cy="{y0 - top*z - 10:.0f}" rx="{70*sp:.0f}" ry="{14*sp:.0f}" fill="#6a3a1e" opacity="0.85"/>'
            scene += B.glowe(1320, 330, 900, 700, "#ff3a3a", 0.25 + 0.15 * math.sin(t * 20))
        s += cam(scene, 960, 540, 1.0 + 0.02 * t, sx, sy)
        s += B.vignette()
        s += flash("#ffd8c8", 1 - (t - 2.0) / 0.35) if 2.0 <= t < 2.35 else ""
        typed = "19 DEC 2025 • 10:15 PM"[: int(max(0, t - 0.1) * 30)]
        s += B.hud(typed)
    elif t < 5.5:
        # insert: palm slams the hot door, metal glows, steam
        d = t - 3.0
        s += door_cu(d)
    else:
        d = t - 5.5
        sx, sy = shake(t, 5.8, 10, 2.5)
        ex = dict(R.EX["panic"]); ex.pop("sweat", None)
        ex.update(mouth=lip("v1", t, "o:0.3"), wide=1.25, brow=(-22, -14), look=(-2, 0))
        R.EX["_f"] = ex
        R.HEAD_TF = f"rotate({-3 + 2*math.sin(d*9):.1f},0,140)"
        scene = B.corridor() + B.glowe(1320, 330, 900, 700, "#ff3a3a", 0.3 + 0.2 * math.sin(t * 17))
        z = 2.3 + 0.25 * ease(d / 3)
        scene += f'<g transform="translate(860,{40 + 1735*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25("_f", cups=False)}</g>'
        s += cam(scene, 960, 540, 1.0, sx, sy)
        s += f'<rect width="1920" height="1080" fill="#ff2a2a" opacity="{0.12 + 0.08*math.sin(t*17):.2f}"/>'
        s += B.vignette(0.7)
        s += flash("#ffffff", (t - 8.4) / 0.6) if t > 8.4 else ""
    return s


def corridor_calm():
    s = f'<rect width="1920" height="1080" fill="{R.lg("#2a3a48", "#3e5262", "#141c24", horiz=False)}"/>'
    s += '<rect x="0" y="760" width="1920" height="320" fill="#1c252e"/>'
    for x in range(-200, 2100, 260):
        s += f'<line x1="{x}" y1="1080" x2="{960 + (x-960)*0.25}" y2="760" stroke="#2a3540" stroke-width="4"/>'
    for x in (180, 1740):
        s += f'<rect x="{x-60}" y="40" width="120" height="16" rx="8" fill="#fff6dc"/>' + B.glowe(x, 60, 260, 120, "#fff1c4", 0.35)
    s += f'<rect x="1060" y="150" width="520" height="640" rx="12" fill="{R.lg("#5a6672", "#8a96a2", "#2a323a")}" stroke="#141a20" stroke-width="10"/>'
    s += '<circle cx="1320" cy="330" r="80" fill="#0b1420" stroke="#2a323a" stroke-width="20"/>'
    s += B.glowe(1320, 330, 120, 120, "#7ff6ff", 0.35)
    s += '<text x="1320" y="560" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="60" fill="#ffb02e">LAB-4</text>'
    return f'<g {B.blurf(4)}>{s}</g>'


def door_cu(d):
    heat = min(1, max(0, (d - 0.55) / 0.8))
    s = f'<rect width="1920" height="1080" fill="{R.lg("#6a7682", "#9aa6b2", "#3a424a")}"/>'
    for y in (180, 900):
        s += f'<rect x="0" y="{y}" width="1920" height="40" fill="#4a545e"/>'
    for x in range(120, 1920, 300):
        for y in (200, 920):
            s += f'<circle cx="{x}" cy="{y}" r="14" fill="#b8c2cc" stroke="#2a323a" stroke-width="3"/>'
    s += B.glowe(960, 560, 700 * (0.4 + heat), 420 * (0.4 + heat), "#ff6a1a", 0.75 * heat)
    s += f'<rect x="0" y="1040" width="1920" height="40" fill="#ff5a1a" opacity="{0.4 + 0.5*heat:.2f}"/>'
    # hand: slams at 0.5 s, holds, jerks back at 1.7 s
    if d < 0.5:
        hy, hs = lerp(1500, 620, ease(d / 0.5)), lerp(4.2, 4.6, ease(d / 0.5))
    elif d < 1.7:
        hy, hs = 620 + 4 * math.sin(d * 40) * (d < 0.7), 4.6
    else:
        u = ease((d - 1.7) / 0.35)
        hy, hs = lerp(620, 1600, u), lerp(4.6, 4.0, u)
    sx, sy = shake(d, 0.5, 26, 6)
    S = R.R25
    s += f'<g transform="translate({900+sx:.0f},{hy+sy:.0f}) rotate(180) scale({hs:.2f})" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (4, -110), (8, -210), 60, 70), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
    s += R.P_(R.limb((8, -150), (10, -220), (12, -300), 92, 96), R.lg(S["jacket"]), R.OLC, 2.4)
    s += R.hand(0, 0, S, 1, sc=1.3)
    s += "</g>"
    if 0.5 <= d < 2.2:
        for k in range(7):
            ph = (d * 0.9 + k * 0.17) % 1
            s += f'<ellipse cx="{820 + k*30 + 40*math.sin(k+d*3):.0f}" cy="{560 - ph*500:.0f}" rx="{40+ph*80:.0f}" ry="{20+ph*40:.0f}" fill="#f0f0f0" opacity="{0.35*(1-ph)*min(1,(d-0.5)*3):.2f}"/>'
    if d >= 1.7:  # red burn mark left on screen-memory
        s += B.glowe(900, 560, 120, 140, "#ff3a1a", 0.5 * (1 - min(1, (d - 1.7) / 0.8)))
    return f'<g>{s}</g>' + B.vignette(0.6)


# ------------------------------------------------------------------ shot 2: BASEMENT (tilt from scarred wrist to face)
def shot2(t):
    d = t - 9.0
    u = ease((d - 0.6) / 3.8)
    px, py = lerp(206, 0, u), lerp(-930, -1500, u)
    z = lerp(2.6, 1.6, u)
    ex = dict(R.EX["tired"])
    ex["look"] = (0, 3) if d < 5.5 else (1.5 * math.sin(d * 0.8), 0.5)
    b = blink(t, (12.2, 15.1, 18.0))
    if b:
        ex["lid"] = b
    R.EX["_f"] = ex
    R.HEAD_TF = f"rotate({-1.5 + 1.5*math.sin(d*0.5):.2f},0,140)"
    breath = 1 + 0.005 * math.sin(d * 2 * math.pi / 3.6)
    ch = R.raghav35("_f")
    tx, ty = 1060 - px * z, 540 - py * z
    bg = f'<g transform="translate(0,{(1-u)*60:.0f})">{B.basement(d)}</g>'
    s = bg + f'<g transform="translate({tx:.1f},{ty:.1f}) scale({z:.4f},{z*breath:.4f})" filter="url(#paint)">{ch}</g>'
    s += B.vignette(0.55)
    s += B.hud("SHIMLA • DECEMBER 2035"[: int(max(0, d - 0.3) * 28)], col="#ffd24a")
    s += flash("#ffffff", 1 - d / 0.5) if d < 0.5 else ""
    s += black(1 - (19.5 - t) / 0.4) if t > 19.1 else ""
    return s


# ------------------------------------------------------------------ shot 3: SCIENCE HUD
def bez(p0, p1, p2, p3, u):
    a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c = 3 * (1 - u) * u * u; e = u ** 3
    return (a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1])


def shot3(t):
    d = t - 19.5
    s = B.basement(d) + '<rect width="1920" height="1080" fill="#050a14" opacity="0.78"/>'
    rev = ease(d / 1.2)
    cx, cy, r = 1060, 560, 330
    s += B.glowe(cx, cy, 540, 540, "#2a6aff", 0.25 * rev)
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#5ff3ff" stroke-width="3" stroke-dasharray="14 12" opacity="{0.8*rev:.2f}" transform="rotate({d*4:.1f},{cx},{cy})"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="60" fill="#ffd24a" opacity="{rev:.2f}"/>' + B.glowe(cx, cy, 170, 170, "#ffd24a", 0.6 * rev)
    # earth angle: slow, then jumps ahead after 4.8 s ("ek second bhi peeche gaye")
    a0 = -150 + 6 * d
    jump = ease((d - 5.0) / 2.2)
    ang = math.radians(a0 + 55 * jump)
    ex_, ey_ = cx + r * math.cos(ang), cy + r * math.sin(ang)
    earth = R.rg([(0, "#6ac8ff", 1), (0.55, "#1e6ab8", 1), (1, "#0a2a5a", 1)], 0.38, 0.35, 0.7)
    s += f'<g opacity="{rev:.2f}"><circle cx="{ex_:.0f}" cy="{ey_:.0f}" r="78" fill="{earth}"/>'
    s += f'<path d="M{ex_-40:.0f},{ey_-30:.0f} c20,-14 46,-2 40,18 c-14,14 -34,8 -40,-18 Z M{ex_+14:.0f},{ey_+18:.0f} c20,-6 38,8 26,28 c-14,6 -26,-6 -26,-28 Z" fill="#4aa84a"/></g>'
    # the man left behind where the earth was
    if d > 5.0:
        a_left = math.radians(a0)
        hx, hy = cx + r * math.cos(a_left), cy + r * math.sin(a_left)
        fall = ease((d - 8.6) / 3.5)
        hx += -260 * fall; hy += 240 * fall
        sc = 0.16 * (1 - 0.7 * fall)
        R.EX["_s"] = dict(R.EX["panic"]); R.EX["_s"].pop("sweat", None)
        R.HEAD_TF = ""
        op = min(1, (d - 5.0) / 0.4) * (1 - max(0, (d - 11.8) / 0.8))
        s += f'<g opacity="{op:.2f}" transform="translate({hx:.0f},{hy:.0f}) rotate({-20 - 260*fall:.0f}) scale({sc:.3f}) translate(0,850)">{R.raghav35("_s")}</g>'
        s += f'<line x1="{hx:.0f}" y1="{hy:.0f}" x2="{ex_:.0f}" y2="{ey_:.0f}" stroke="#ff6a6a" stroke-width="3" stroke-dasharray="8 8" opacity="{0.8*min(1,(d-5.6)/0.5)*(1-fall):.2f}"/>'
        if d > 5.6:
            o = min(1, (d - 5.6) / 0.5)
            s += f'<g opacity="{o:.2f}">' + B.hud("1 सेकंड पीछे = 30 km पीछे", 1250, 150, "#ff6a6a", 38) + "</g>"
            s += f'<g opacity="{o:.2f}">' + B.hud("30 km/sec →", ex_ + 100, ey_ - 40, "#ffb02e", 38) + "</g>"
    s += B.vignette(0.5)
    s += black(1 - d / 0.4) if d < 0.4 else ""
    s += black((t - 32.6) / 0.4) if t > 32.6 else ""
    return s


# ------------------------------------------------------------------ shot 4: KSHAN-SETU
CABLES = [(-130, 0), (-66, 1), (0, 2), (66, 3), (130, 4)]


def helmet_live(t, power):
    g = B.helmet_rig(1420, 900, 1.05)
    if power > 0:
        g += B.glowe(1420, 900 - 420 * 1.05, 300, 280, "#5ff3ff", 0.45 * power * (0.85 + 0.15 * math.sin(t * 9)))
        for x, k in CABLES:
            p0, p3 = (x, -270), (x * 3.1, -40 + k * 10)
            p1, p2 = (x * 1.6, -330), (x * 2.6, -200)
            for j in range(3):
                u = ((t * 0.7 + j / 3 + k * 0.13) % 1)
                px, py = bez(p0, p1, p2, p3, 1 - u)
                g += f'<circle cx="{1420 + px*1.05:.0f}" cy="{900 + py*1.05:.0f}" r="9" fill="#bff9ff" opacity="{0.9*power:.2f}"/>'
    return g


def shot4(t):
    d = t - 33.0
    if t < 45.5:
        power = ease((t - 35.6) / 1.4)
        ex = dict(R.EX["calm"])
        ex["look"] = (4, 0) if d > 1.5 else (0, 1)
        b = blink(t, (34.2, 37.6, 41.9))
        if b:
            ex["lid"] = b
        R.EX["_f"] = ex
        R.HEAD_TF = f"rotate({2*ease((d-1.2)/1.0):.2f},0,140)"
        scene = B.basement(d) + helmet_live(t, power) + B.place(R.raghav35("_f"), 600, -1720, 1.2, 60)
        if power > 0:
            scene += f'<rect width="1920" height="1080" fill="#5ff3ff" opacity="{0.06*power:.3f}"/>'
        u = ease((d - 1.8) / 4.5)
        cx = lerp(760, 1170, u)
        cz = lerp(1.3, 1.32, u) + 0.05 * ease((d - 7) / 5)
        s = cam(scene, cx, 560, cz)
        s += B.vignette(0.5)
        if t > 40.0:
            s += f'<g opacity="{min(1,(t-40.3)/0.5):.2f}">' + B.hud("KSHAN-SETU • 12:00", 1180, 90, "#7ff6ff") + "</g>"
        s += black(1 - d / 0.4) if d < 0.4 else ""
        s += flash("#bff9ff", 0.6 * (1 - abs(t - 45.5) / 0.3)) if t > 45.2 else ""
        return s
    # split: 2035 (basement) | 2025 (corridor), cyan swap arrows
    e = t - 45.5
    w = ease(e / 0.6)
    R.EX["_a"] = dict(R.EX["calm"]); R.EX["_b"] = dict(R.EX["bright"])
    for k, bl in (("_a", (47.3, 51.0, 55.2)), ("_b", (48.4, 53.3))):
        b = blink(t, bl)
        if b:
            R.EX[k]["lid"] = b
    R.HEAD_TF = ""
    left = B.basement(d) + f'<g transform="translate(980,{40 + 1720*1.7:.0f}) scale(1.7)" filter="url(#paint)">{R.raghav35("_a")}</g>'
    right = corridor_calm() + f'<g transform="translate(960,{40 + 1735*1.7:.0f}) scale(1.7)" filter="url(#paint)">{R.raghav25("_b", cups=False)}</g>'
    R.DEFS.append(f'<clipPath id="lc"><rect x="0" y="0" width="{960*w:.0f}" height="1080"/></clipPath>')
    R.DEFS.append(f'<clipPath id="rc"><rect x="{1920 - 960*w:.0f}" y="0" width="{960*w:.0f}" height="1080"/></clipPath>')
    s = '<rect width="1920" height="1080" fill="#05080f"/>'
    s += f'<g clip-path="url(#lc)"><g transform="translate({-480 + 0*w},0)">{left}</g></g>'
    s += f'<g clip-path="url(#rc)"><g transform="translate({480},0)">{right}</g></g>'
    s += f'<rect x="954" y="0" width="12" height="1080" fill="#7ff6ff" opacity="{w:.2f}"/>' + B.glowe(960, 540, 60, 600, "#5ff3ff", 0.6 * w)
    if e > 1.4:
        o = min(1, (e - 1.4) / 0.5)
        ph = (t * 0.6) % 1
        s += f'<g opacity="{o:.2f}">'
        s += f'<path d="M760,640 C880,540 1040,540 1160,640" fill="none" stroke="#7ff6ff" stroke-width="10" marker-end="url(#ar2)"/>'
        s += f'<path d="M1160,800 C1040,900 880,900 760,800" fill="none" stroke="#ffb02e" stroke-width="10" marker-end="url(#ar3)"/>'
        s += f'<circle cx="{lerp(760,1160,ph):.0f}" cy="{640 - 75*math.sin(math.pi*ph):.0f}" r="14" fill="#ffffff"/>'
        s += f'<circle cx="{lerp(1160,760,ph):.0f}" cy="{800 + 75*math.sin(math.pi*ph):.0f}" r="14" fill="#ffffff"/>'
        s += f'<text x="960" y="530" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="32" fill="#7ff6ff" stroke="#000" stroke-width="6" paint-order="stroke">2035 की यादें → 24 साल का शरीर</text>'
        s += f'<text x="960" y="945" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="30" fill="#ffb02e" stroke="#000" stroke-width="6" paint-order="stroke">2025 की यादें → 2035 का बेसमेंट</text>'
        s += "</g>"
        R.DEFS.append('<marker id="ar2" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#7ff6ff"/></marker>')
        R.DEFS.append('<marker id="ar3" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#ffb02e"/></marker>')
    s += B.hud("2035", 60, 90, "#7ff6ff", 48) + f'<text x="1860" y="90" text-anchor="end" font-family="KalamL" font-weight="700" font-size="48" fill="#ffb02e" stroke="#000" stroke-width="6" paint-order="stroke">2025</text>'
    s += B.vignette(0.45)
    s += black((t - 57.6) / 0.4) if t > 57.6 else ""
    return s


# ------------------------------------------------------------------ shot 5: NOTE (write-on)
NOTE = ["मैं 2035 का तुम हूँ।", "घबराना मत।", "सिर्फ़ 12 मिनट के लिए", "हमारी यादें स्वैप हुई हैं।",
        "दरवाज़ा मत खोलना,", "किसी फ़ाइल को हाथ मत लगाना।", "मैं तारा को बचाकर लौट रहा हूँ।"]
NOTE_T0, NOTE_DT = 59.0, 1.05


def shot5(t):
    d = t - 58.0
    s = B.basement(d) + '<rect width="1920" height="1080" fill="#000" opacity="0.35"/>'
    s += f'<rect x="260" y="80" width="1400" height="900" rx="20" fill="{R.lg("#0d2030", "#163448", "#08131c")}" stroke="#30404e" stroke-width="16"/>'
    for k in range(8):
        s += f'<line x1="300" y1="{140 + k*100}" x2="1620" y2="{140 + k*100}" stroke="#1e4a62" stroke-width="2" opacity="0.6"/>'
    s += '<g transform="translate(960,520) rotate(-2.5)">'
    s += '<rect x="-430" y="-330" width="860" height="660" fill="#ffe36a" stroke="#c9a21a" stroke-width="3"/>'
    s += '<rect x="-430" y="-330" width="860" height="70" fill="#f5d24a"/><path d="M330,330 L430,330 L430,230 Z" fill="#e8c340"/>'
    pen = None
    for k, line in enumerate(NOTE):
        u = (t - (NOTE_T0 + k * NOTE_DT)) / (NOTE_DT * 0.9)
        if u <= 0:
            continue
        u = min(1, u)
        cid = f"nl{k}"
        wpx = 60 + 760 * u
        R.DEFS.append(f'<clipPath id="{cid}"><rect x="-400" y="{-290 + k*78}" width="{wpx:.0f}" height="90"/></clipPath>')
        s += f'<text clip-path="url(#{cid})" x="-380" y="{-220 + k*78}" font-family="Kalam" font-weight="700" font-size="56" fill="#1a1a3a">{line}</text>'
        if u < 1:
            pen = (-400 + wpx, -240 + k * 78)
    if t > NOTE_T0 + len(NOTE) * NOTE_DT:
        s += f'<text x="380" y="300" text-anchor="end" font-family="Kalam" font-size="40" fill="#1a1a3a" opacity="{min(1,(t-(NOTE_T0+len(NOTE)*NOTE_DT))/0.4):.2f}">— राघव</text>'
    if pen:
        s += f'<g transform="translate({pen[0]:.0f},{pen[1]:.0f}) rotate(35)"><rect x="-14" y="-200" width="28" height="200" rx="8" fill="#1a1a1a"/><rect x="-14" y="-200" width="28" height="50" rx="8" fill="#2a5fd0"/><path d="M-10,0 L10,0 L0,18 Z" fill="#111"/></g>'
    s += '</g>'
    if not pen:
        s += '<g transform="translate(1500,900) rotate(-30)"><rect x="-20" y="-160" width="40" height="230" rx="10" fill="#1a1a1a"/><rect x="-20" y="-160" width="40" height="60" rx="10" fill="#2a5fd0"/></g>'
    z = 1.0 + 0.06 * ease(d / 14)
    s = cam(s, 960, 520, z)
    s += B.vignette(0.55)
    s += black(1 - d / 0.4) if d < 0.4 else ""
    s += black((t - 71.6) / 0.4) if t > 71.6 else ""
    return s


# ------------------------------------------------------------------ shot 6: TIMER + HELMET + BUTTON
def timer_text(t):
    d = t - 72.4
    if d < 0:
        return "19 DEC 2035", "11:58 PM"
    if d < 2.4:
        yrs = int(lerp(2035, 2025, ease(d / 2.0)))
        hh = int(lerp(23, 22, ease(d / 2.2))); mm = int(lerp(58, 5, ease(d / 2.4)))
        h12 = hh - 12
        return f"19 DEC {yrs}", f"{h12:02d}:{mm:02d} PM"
    return "19 DEC 2025", "10:05 PM"


def shot6(t):
    d = t - 72.0
    if t < 79.6:
        ex = dict(R.EX["hopecry"]); ex.update(tears=False, lid=0.22, mouth=lip("v8", t, "tight"), brow=(-6, 2), look=(3, 0) if t < 75.5 else (0, 0))
        b = blink(t, (73.6, 76.2, 79.0))
        if b:
            ex["lid"] = b
        R.EX["_f"] = ex
        R.HEAD_TF = f"rotate({-1 + math.sin(d*0.6):.2f},0,140)"
        on = t > 74.6
        ch = R.raghav35("_f")
        if on:
            ch += f'<g transform="translate(0,-1556) {R.HEAD_TF} translate(0,1556)">' + B.helmet_on(-1556, 1) + "</g>"
        scene = B.basement(d, bulb=False) + '<rect width="1920" height="1080" fill="#050508" opacity="0.4"/>'
        hz = 1.45 + 0.25 * ease((t - 75.5) / 4)
        scene += B.place(ch, 760, -1760, hz, 30)
        scene += B.glowe(1450, 900, 520, 260, "#ff2a3a", 0.55)
        if on:
            scene += B.glowe(760, 380, 380, 380, "#5ff3ff", 0.25 + 0.1 * math.sin(t * 8))
        y1, y2 = timer_text(t)
        scene += '<rect x="1180" y="140" width="640" height="220" rx="16" fill="#0b0e14" stroke="#2a3a4a" stroke-width="8"/>'
        scene += f'<text x="1500" y="230" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="56" fill="#ff4a5c">{y1}</text>'
        scene += f'<text x="1500" y="320" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="76" fill="#ff4a5c">{y2}</text>'
        scene += f'<ellipse cx="1460" cy="900" rx="230" ry="70" fill="#2a2a30" stroke="#111" stroke-width="6"/>'
        scene += f'<path d="M1300,890 C1300,760 1620,760 1620,890 Z" fill="{R.rg([(0, "#ff8a8a", 1), (0.5, "#e01a2a", 1), (1, "#7a0a14", 1)], 0.4, 0.3, 0.8)}" stroke="#3a0408" stroke-width="5"/>'
        s = cam(scene, 960, 540, 1.0 + 0.04 * ease(d / 7))
        s += B.vignette(0.55)
        s += flash("#bff9ff", 0.7 * (1 - abs(t - 74.6) / 0.25)) if 74.35 < t < 74.85 else ""
        s += black(1 - d / 0.4) if d < 0.4 else ""
        return s
    # button insert: finger comes down at 80.2, presses 80.6, white-cyan flash -> black -> title
    e = t - 79.6
    s = '<rect width="1920" height="1080" fill="#0a0608"/>' + B.glowe(960, 700, 900, 500, "#ff2a3a", 0.5)
    press = ease((t - 80.45) / 0.15)
    s += f'<ellipse cx="960" cy="860" rx="640" ry="190" fill="#2a2a30" stroke="#111" stroke-width="10"/>'
    top = lerp(420, 520, press)
    s += f'<path d="M520,840 C520,{top:.0f} 1400,{top:.0f} 1400,840 Z" fill="{R.rg([(0, "#ff9a9a", 1), (0.5, "#e01a2a", 1), (1, "#7a0a14", 1)], 0.4, 0.3, 0.8)}" stroke="#3a0408" stroke-width="10"/>'
    s += R.L_(f"M640,{lerp(560,620,press):.0f} C760,{lerp(500,580,press):.0f} 880,{lerp(480,560,press):.0f} 1000,{lerp(490,570,press):.0f}", "#ffffff", 18, 0.45)
    fy = lerp(-700, top - 380, ease((t - 79.9) / 0.55)) + 40 * ease((t - 80.3) / 0.2)
    S = R.R35
    s += f'<g transform="translate(980,{fy:.0f}) scale(3.2)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (2, -120), (4, -260), 60, 70), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
    s += R.scar(2, -110, 0.9)
    s += R.hand(0, 0, S, 1, sc=1.3) + "</g>"
    s += B.vignette(0.55)
    if t > 80.6:
        f = t - 80.6
        s += flash("#bff9ff", min(1, f / 0.35)) if f < 0.9 else ""
        s += black((f - 0.9) / 0.25) if f >= 0.9 else ""
    if t > 81.9:
        o = min(1, (t - 81.9) / 0.8) * (1 - max(0, (t - 84.0) / 0.5))
        s += f'<g opacity="{o:.2f}"><text x="960" y="560" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="120" fill="#f4efe3">दो वक़्त, एक रात</text>'
        s += '<text x="960" y="640" text-anchor="middle" font-family="KalamL" font-size="34" fill="#7ff6ff" letter-spacing="6">PART 1 · KSHAN-SETU</text></g>'
    return s


def frame(t):
    R.DEFS.clear()
    R.HEAD_TF = ""
    if t < 9.0:
        s = shot1(t)
    elif t < 19.5:
        s = shot2(t)
    elif t < 33.0:
        s = shot3(t)
    elif t < 58.0:
        s = shot4(t)
    elif t < 72.0:
        s = shot5(t)
    else:
        s = shot6(t)
    if t < 81.0:
        s += subtitle(t)
    if t < 0.3:
        s += black(1 - t / 0.3)
    return B.page(s)


if __name__ == "__main__":
    out = HERE / "frames"
    out.mkdir(exist_ok=True)
    n = int(END * FPS)
    only = [int(a) for a in sys.argv[1:]]
    for k in (only or range(n)):
        (out / f"f{k:04d}.html").write_text(frame(k / FPS).replace("../../yt-platform0/fonts/", "../../../yt-platform0/fonts/"))
    print("frames", n)
