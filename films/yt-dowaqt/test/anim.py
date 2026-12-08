"""10-second ACTING TEST in the semi-real look (Jayant 8 Dec). Scene 5: Tara: "तुम्हें दस साल लग गए… मशीन बनाने में, राघव?"
→ cut → Raghav (2035 mind in the 2025 body) recoils: "तुम्हें… तुम्हें क्षण… सेतु के बारे में कैसे पता?"
python3 anim.py  -> frames/*.html ; node render.cjs ; python3 mix.py
"""
import sys, math, wave, pathlib, json
import numpy as np
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import real as R

FPS = 24
T_TARA, T_RAGHAV = 0.8, 6.5       # voice start times
CUT, END = 6.0, 11.4


def levels(path):
    w = wave.open(str(path))
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    hop = w.getframerate() // FPS
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x), hop)])
    e = e / (np.percentile(e, 95) + 1e-9)
    return np.clip(e, 0, 1.2)


LT = levels(HERE / "voice/t1.wav")
LR = levels(HERE / "voice/r1b.wav")


def lip(lv, t, start, rest):
    k = int(round((t - start) * FPS))
    if k < 0 or k >= len(lv):
        return rest
    # on twos (12 fps feel), 3 levels
    k -= k % 2
    v = lv[k]
    if v < 0.18:
        return rest
    return f"o:{0.35 if v < 0.55 else 0.8 if v < 0.95 else 1.0}"


def blink(t, times):
    for b in times:
        if b <= t < b + 0.16:
            return 1.0
        if b + 0.16 <= t < b + 0.24:
            return 0.55
    return None


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ sets
def blurf(sd):
    i = R.uid("b")
    R.DEFS.append(f'<filter id="{i}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{sd}"/></filter>')
    return f'filter="url(#{i})"'


def lab_a(t):
    """Lab-4, Tara side: reactor core (right), monitor with clock (left), pipes"""
    s = f'<rect width="1920" height="1080" fill="{R.lg("#16283a", "#1f3a50", "#0a1420", horiz=False)}"/>'
    for x in range(0, 1920, 240):
        s += f'<rect x="{x+6}" y="0" width="228" height="1080" fill="#1a3044" stroke="#0c1824" stroke-width="6"/>'
        s += f'<rect x="{x+20}" y="120" width="200" height="300" fill="none" stroke="#24405a" stroke-width="3"/>'
    for y, w in ((180, 30), (230, 18), (820, 40)):
        s += f'<rect x="0" y="{y}" width="1920" height="{w}" fill="{R.lg("#4a5a6a", "#7a8a9a", "#2a3440", horiz=False)}"/>'
    # reactor core
    flick = 0.8 + 0.2 * math.sin(t * 7.3) * math.sin(t * 2.1)
    s += f'<ellipse cx="1600" cy="520" rx="360" ry="520" fill="{R.rg([(0, "#5ff3ff", 0.55*flick), (1, "#5ff3ff", 0)], 0.5, 0.5, 0.5)}"/>'
    s += f'<rect x="1470" y="80" width="260" height="900" rx="40" fill="{R.lg("#7ff6ff", "#e6ffff", "#2a9ab0")}" opacity="0.85"/>'
    for y in range(140, 960, 110):
        s += f'<rect x="1450" y="{y}" width="300" height="26" rx="8" fill="{R.lg("#9a6a3a", "#e0a060", "#5a3a1a", horiz=False)}"/>'
    # monitor with clock
    s += '<rect x="140" y="300" width="420" height="260" rx="14" fill="#0b1018" stroke="#2a3a4a" stroke-width="8"/>'
    s += '<text x="350" y="420" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="84" fill="#ff4a5c">10:07 PM</text>'
    s += '<text x="350" y="500" text-anchor="middle" font-family="KalamL" font-size="34" fill="#ffb02e">PRESSURE 62%</text>'
    s += '<rect x="620" y="330" width="40" height="40" rx="20" fill="#ffb02e" opacity="0.9"/>'
    s += '<rect x="0" y="900" width="1920" height="180" fill="#0c141c"/>'
    return f'<g {blurf(5)}>{s}</g>'


def lab_b(t):
    """Raghav side: heavy steel door with porthole, warning lamp, cyan spill from the reactor (left)"""
    s = f'<rect width="1920" height="1080" fill="{R.lg("#1a2430", "#24323e", "#0c1218", horiz=False)}"/>'
    s += f'<rect x="1080" y="120" width="560" height="900" rx="18" fill="{R.lg("#5a6672", "#8a96a2", "#2a323a")}" stroke="#141a20" stroke-width="10"/>'
    for y in (220, 520, 820):
        s += f'<rect x="1100" y="{y}" width="520" height="22" fill="#3a444e"/>'
    s += '<circle cx="1360" cy="380" r="90" fill="#0b1420" stroke="#2a323a" stroke-width="22"/>'
    s += '<circle cx="1360" cy="380" r="70" fill="#5ff3ff" opacity="0.25"/>'
    for a in range(0, 360, 45):
        x, y = 1360 + 100 * math.cos(math.radians(a)), 380 + 100 * math.sin(math.radians(a))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="#9aa6b2"/>'
    s += '<rect x="1560" y="560" width="40" height="160" rx="12" fill="#3a444e"/>'
    s += '<text x="1360" y="660" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="64" fill="#ffb02e">LAB-4</text>'
    lamp = 0.6 + 0.4 * (math.sin(t * 6) > 0)
    s += f'<ellipse cx="1760" cy="160" rx="160" ry="160" fill="{R.rg([(0, "#ffb02e", 0.6*lamp), (1, "#ffb02e", 0)], 0.5, 0.5, 0.5)}"/>'
    s += '<rect x="1730" y="130" width="60" height="60" rx="30" fill="#ffcf5a"/>'
    s += f'<rect x="0" y="0" width="900" height="1080" fill="{R.rg([(0, "#5ff3ff", 0.35), (1, "#5ff3ff", 0)], 0.0, 0.5, 0.9)}"/>'
    s += '<rect x="0" y="900" width="1920" height="180" fill="#0c1218"/>'
    return f'<g {blurf(5)}>{s}</g>'


def steam(t, seed):
    rnd = np.random.default_rng(seed)
    s = ""
    for k in range(10):
        x0, y0, sp = rnd.uniform(0, 1920), rnd.uniform(200, 1100), rnd.uniform(30, 70)
        y = (y0 - sp * t) % 1200 - 100
        x = x0 + 40 * math.sin(t * 0.6 + k)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(60,140):.0f}" ry="{rnd.uniform(30,60):.0f}" fill="#d8f6ff" opacity="0.07"/>'
    return f'<g {blurf(18)}>{s}</g>'


def vignette():
    return f'<rect width="1920" height="1080" fill="{R.rg([(0, "#000000", 0), (0.65, "#000000", 0.05), (1, "#000000", 0.6)], 0.5, 0.5, 0.75)}"/>'


# ------------------------------------------------------------------ frame
def frame(t):
    R.DEFS.clear()
    if t < CUT:
        # Tara MCU, slow push-in, head tilt, breathing, tear from 3.6 s
        u = t / CUT
        zoom = 2.05 + 0.14 * ease(u)
        tilt = -2.5 + 4 * ease((t - 1.0) / 3.5)
        nod = 3 * math.sin(max(0, t - T_TARA) * 2.2) * (T_TARA < t < 5.2)
        R.HEAD_TF = f"rotate({tilt:.2f},0,140) translate(0,{nod:.1f})"
        mouth_rest = "tight" if t < 5.2 else "sadsmile"
        ex = dict(R.EX["calm"])
        ex.update(mouth=lip(LT, t, T_TARA, mouth_rest), look=(1.5 * math.sin(t * 0.7), 0.5))
        if t > 3.6:
            ex["tears"] = True
            ex["brow"] = (-9, 4)
        b = blink(t, (0.5, 2.9, 5.5))
        if b:
            ex["lid"] = b
        R.EX["_f"] = ex
        breath = 1 + 0.006 * math.sin(t * 2 * math.pi / 3.2)
        ch = R.tara("_f")
        top = -1650
        tx, ty = 1150 - 40 * ease(u), 40 - top * zoom
        body = f'<g transform="translate({tx:.1f},{ty:.1f}) scale({zoom:.4f},{zoom*breath:.4f})" filter="url(#paint)">{ch}</g>'
        rim = f'<rect x="1100" y="0" width="820" height="1080" fill="{R.rg([(0, "#5ff3ff", 0.16), (1, "#5ff3ff", 0)], 1.0, 0.45, 0.8)}"/>'
        svg = lab_a(t) + f'<ellipse cx="{tx}" cy="560" rx="420" ry="560" fill="{R.rg([(0, "#000000", 0.35), (1, "#000000", 0)], 0.5, 0.5, 0.5)}"/>' + body + rim + steam(t, 1)
    else:
        tt = t - CUT
        # Raghav CU: recoil at 0.2 s (head back + small step back), then speaks
        rec = ease(tt / 0.35)
        zoom = 2.45 - 0.16 * rec + 0.08 * ease((tt - 1.0) / 4)
        shake = 6 * math.exp(-tt * 6) * math.sin(tt * 70)
        tilt = -4 * rec + 2 * math.sin(tt * 1.3) * rec
        nod = 2.5 * math.sin(max(0, t - T_RAGHAV) * 2.6) * (T_RAGHAV < t < 10.4)
        R.HEAD_TF = f"rotate({tilt:.2f},0,140) translate({-6*rec:.1f},{nod - 8*rec:.1f})"
        ex = dict(R.EX["panic"] if tt > 0.15 else R.EX["neutral"])
        ex.pop("sweat", None)
        ex.update(mouth=lip(LR, t, T_RAGHAV, "neutral" if tt < 0.15 else "o:0.25"), look=(-3 + 1.2 * math.sin(tt * 1.7), 0))
        if tt > 0.15:
            ex["wide"] = 1.0 + 0.26 * rec
            ex["brow"] = (-20 * rec, -14 * rec)
        if tt > 3.2:
            ex["sweat"] = True
        b = blink(t, (6.3, 8.9))
        if b and tt > 0.5:
            ex["lid"] = b
        R.EX["_f"] = ex
        breath = 1 + 0.01 * math.sin(tt * 2 * math.pi / 1.6)
        ch = R.raghav25("_f", cups=False)
        top = -1735
        tx, ty = 780 + shake, 30 - top * zoom + 40 * rec
        body = f'<g transform="translate({tx:.1f},{ty:.1f}) scale({zoom:.4f},{zoom*breath:.4f})" filter="url(#paint)">{ch}</g>'
        rim = f'<rect x="0" y="0" width="900" height="1080" fill="{R.rg([(0, "#5ff3ff", 0.14), (1, "#5ff3ff", 0)], 0.0, 0.45, 0.8)}"/>'
        svg = lab_b(t) + body + rim + steam(t, 2)
    svg += vignette()
    # letterbox fade in/out
    a = 0
    if t < 0.4:
        a = 1 - t / 0.4
    if t > END - 0.5:
        a = (t - (END - 0.5)) / 0.5
    if a:
        svg += f'<rect width="1920" height="1080" fill="#000" opacity="{min(1,a):.3f}"/>'
    # subtitles
    sub = ""
    if T_TARA - 0.1 < t < T_TARA + 4.8:
        sub = "तुम्हें दस साल लग गए… मशीन बनाने में, राघव?"
    elif T_RAGHAV - 0.1 < t < T_RAGHAV + 4.2:
        sub = "तुम्हें… तुम्हें क्षण-सेतु के बारे में कैसे पता?"
    if sub:
        svg += f'<text x="960" y="1010" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="50" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">{sub}</text>'
    return R.page(svg).replace("../yt-platform0/fonts/", "../../../yt-platform0/fonts/")


if __name__ == "__main__":
    out = HERE / "frames"
    out.mkdir(exist_ok=True)
    n = int(END * FPS)
    only = [int(a) for a in sys.argv[1:]]
    for k in (only or range(n)):
        (out / f"f{k:04d}.html").write_text(frame(k / FPS))
    print("frames", n)
