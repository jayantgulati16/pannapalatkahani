"""DO WAQT, EK RAAT — PART 2 (≈77 s). Storyboard approved by Jayant 8 Dec.
A newspaper 0–12.5 · B tunnel 12.5–19.5 · C 2025 corridor 19.5–34 · D 2035 basement 34–56 · E porthole 56–73 · title 73–77
python3 film.py [k ...] -> frames/*.html ; node ../part1/render.cjs-style (render.cjs) ; python3 mix.py ; encode
"""
import sys, math, json, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "part1")); sys.path.insert(0, str(HERE))
import real as R
import board as B
import film as F
import board2 as P2

FPS = 24
END = 77.0
V = {"n1": 1.0, "n2": 25.3, "n3": 34.5, "y1": 45.6, "y2": 53.2, "r1": 61.9, "n4": 66.6}
DUR = json.load(open(HERE / "voice/durations.json"))
LV = {k: F.levels(HERE / f"voice/p_{k}.wav") for k in ("y1", "y2", "r1")}
ease, lerp, cam, flash, black, glowe = F.ease, F.lerp, F.cam, F.flash, F.black, B.glowe


def lip(key, t, rest):
    k = int(round((t - V[key]) * FPS)); lv = LV[key]
    if k < 0 or k >= len(lv):
        return rest
    k -= k % 2
    v = lv[k]
    return rest if v < 0.18 else f"o:{0.3 if v < 0.55 else 0.7 if v < 0.95 else 0.95}"


SUBS = [("n1", "पुलिस ने कहा, दरवाज़ा जाम हो गया था।|पर दस साल से एक सवाल मुझे सोने नहीं देता…|वो दरवाज़ा… अंदर से बंद क्यों था?"),
        ("n2", "कलाई पर कोई निशान नहीं था…|मैं सच में वापस आ गया था।"),
        ("n3", "और उधर, दस साल आगे…|एक चौबीस साल का लड़का, एक अजनबी शरीर में जाग रहा था।"),
        ("y1", "\"ये… ये मैं हूँ?\""), ("y2", "\"तारा को क्या हुआ?!\""), ("r1", "\"तारा…\""),
        ("n4", "दस बजकर छह मिनट।|दरवाज़ा… खुला था।")]


def subtitle(t):
    for key, txt in SUBS:
        a, d = V[key], DUR[key]
        if a - 0.1 <= t < a + d + 0.3:
            parts = txt.split("|")
            return F.subt(parts[min(len(parts) - 1, int((t - a) / (d / len(parts))))])
    return ""


# ------------------------------------------------------------------ A: newspaper (push-in, red pen writes)
def shotA(t):
    s = P2.newspaper(t)
    # hide the static red marks and draw them on over time
    s = s.replace('<text x="200" y="300" font-family="Kalam" font-weight="700" font-size="60" fill="#d01a2a" transform="rotate(-6 200 300)">अंदर से?</text>', "")
    u = ease((t - 6.0) / 0.9)
    circ = "M300,-10 C320,-50 420,-50 440,-10 C450,30 300,40 300,-10 Z"
    s = s.replace(R.L_(circ, "#d01a2a", 6, 0.9), f'<path d="{circ}" fill="none" stroke="#d01a2a" stroke-width="6" stroke-dasharray="420" stroke-dashoffset="{420*(1-u):.0f}" opacity="0.9"/>')
    if t > 8.4:
        w = 60 + 300 * ease((t - 8.4) / 1.0)
        R.DEFS.append(f'<clipPath id="ans"><rect x="1130" y="680" width="{w:.0f}" height="140"/></clipPath>')
        s += f'<g clip-path="url(#ans)"><text x="1180" y="800" font-family="Kalam" font-weight="700" font-size="60" fill="#d01a2a" transform="rotate(-9 1180 800)">अंदर से?</text></g>'
    z = 1.0 + 0.14 * ease(t / 12)
    out = cam(s, 980 + 120 * ease((t - 7) / 5), 500 + 60 * ease((t - 7) / 5), z)
    out += B.vignette(0.6)
    out += black(1 - t / 0.8) if t < 0.8 else ""
    out += flash("#bff9ff", (t - 12.1) / 0.4) if t > 12.1 else ""
    return out


# ------------------------------------------------------------------ B: tunnel
def shotB(t):
    d = t - 12.5
    s = P2.tunnel(d * 1.8)
    sx, sy = F.shake(t, 12.5, 16, 1.2)
    s = cam(s, 960, 540, 1.0 + 0.25 * ease(d / 7), sx, sy)
    # flying clocks counting backwards
    yr = int(lerp(2035, 2025, ease((d - 0.5) / 5.5)))
    s += f'<text x="960" y="600" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="{150 + 40*math.sin(d*6):.0f}" fill="#ffffff" opacity="0.85" stroke="#5ff3ff" stroke-width="4">{yr}</text>'
    s += flash("#ffffff", 1 - d / 0.4) if d < 0.4 else ""
    s += flash("#fff6e0", (t - 18.9) / 0.6) if t > 18.9 else ""
    return s


# ------------------------------------------------------------------ C: 2025 corridor — awake, clean wrist, joy-tears, runs
def shotC(t):
    d = t - 19.5
    if 22.4 <= t < 25.2:  # clean wrist insert, trembling, a tear drops on it
        e = t - 22.4
        S = R.R25
        s = P2.corridor_warm()
        s += '<rect width="1920" height="1080" fill="#000" opacity="0.25"/>'
        tr = 2 * math.sin(t * 23)
        z = 4.2 + 0.4 * ease(e / 2.8)
        s += f'<g transform="translate({960 - 206*z + tr:.0f},{560 + 930*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25_wrist()}</g>'
        if e > 1.5:
            f = e - 1.5
            y = lerp(-20, 600, min(1, f / 0.45) ** 2)
            if f < 0.45:
                s += f'<ellipse cx="930" cy="{y:.0f}" rx="12" ry="18" fill="#d8f3ff" stroke="#8cc8e0" stroke-width="2"/>'
            else:
                r = min(1, (f - 0.45) / 0.3)
                s += f'<ellipse cx="930" cy="610" rx="{16+14*r:.0f}" ry="{8+4*r:.0f}" fill="#e8f8ff" opacity="0.6"/>'
        s += B.vignette(0.55)
        return s
    blink_open = 1 - ease((d - 0.4) / 0.8)
    if t < 31.0:
        ex = dict(R.EX["teary"] if t > 25.0 else R.EX["neutral"])
        ex["lid"] = max(0.12, blink_open) if t < 22.4 else ex.get("lid", 0.2)
        ex["look"] = (3, 6) if 21.3 < t < 22.4 else (0, 0)
        if t > 25.0:
            ex.update(mouth="soft", tears=True, wet=True)
        b = F.blink(t, (27.4, 29.9))
        if b and t > 25:
            ex["lid"] = b
        R.EX["_c"] = ex
        R.HEAD_TF = f"rotate({1.5*math.sin(d*0.7):.2f},0,140) translate(0,{2*math.sin(t*9)*(t>25):.1f})"
        z = 2.2 if t < 22.4 else 1.7 + 0.2 * ease((t - 25.2) / 5.5)
        x = 1000
        s = P2.corridor_warm()
        s += f'<g transform="translate({x},{40 + 1735*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25("_c", cups=True)}</g>'
        s += B.hud("19 DEC 2025 • 10:05 PM"[: int(max(0, d - 0.3) * 30)], col="#ffd24a")
        s += B.vignette(0.5)
        s += flash("#fff6e0", 1 - d / 0.7) if d < 0.7 else ""
        return s
    # 31–34: cups fall, he bolts out of frame right, whip blur
    e = t - 31.0
    R.EX["_c"] = dict(R.EX["panic"]); R.EX["_c"].pop("sweat", None); R.EX["_c"]["look"] = (6, 0)
    z = 1.05
    run = ease((e - 0.9) / 0.9)
    x = 820 + 1400 * run
    s = P2.corridor_warm()
    ch = R.raghav25("_c", cups=False)
    s += f'<g transform="translate({x:.0f},{60 + 1735*z:.0f}) scale({z:.3f}) skewX({-12*run:.1f})" filter="url(#paint)">{ch}</g>'
    if e < 0.7:
        for s_ in (-1, 1):
            hx = 820 + s_ * 146 * 0.88 * z
            cy = 60 + 1735 * z - 930 * z + 0.5 * 2600 * e ** 2
            s += f'<g transform="translate({hx:.0f},{cy:.0f}) rotate({s_*(35+150*min(1,e/0.6)):.0f}) scale({z:.2f})">{R.cup(0, 0)}</g>'
    else:
        for cxp in (820 - 140 * z, 820 + 140 * z):
            s += f'<ellipse cx="{cxp:.0f}" cy="{60 + 1735*z - 10:.0f}" rx="70" ry="14" fill="#6a3a1e" opacity="0.85"/>'
    if run > 0.2:
        s = f'<g {B.blurf(14*run)}>{s}</g>'
    s += B.vignette(0.5)
    s += black((t - 33.5) / 0.5) if t > 33.5 else ""
    return s


# ------------------------------------------------------------------ D: 2035 basement — young mind wakes in the old body
def shotD(t):
    d = t - 34.0
    if t < 41.5:
        ex = dict(R.EX["neutral"])
        woke = t > 39.6
        ex["lid"] = 1.0 if not woke else max(0.0, 1 - (t - 39.6) / 0.25)
        if woke:
            ex.update(R.EX["panic"]); ex.pop("sweat", None); ex["lid"] = max(0.0, 1 - (t - 39.6) / 0.2); ex["look"] = (-5 + 10 * math.sin(t * 3), 0)
        R.EX["_d"] = ex
        R.HEAD_TF = "" if not woke else f"rotate({4*math.sin(t*5):.1f},0,140)"
        lift = ease((t - 40.4) / 0.9)
        ch = R.raghav35("_d") + f'<g transform="translate(0,{-1400*lift:.0f})"><g transform="translate(0,-1556) {R.HEAD_TF} translate(0,1556)">' + B.helmet_on(-1556, 1) + "</g></g>"
        glow = 1 - ease((t - 36.0) / 3.0)
        s = B.basement(d, bulb=False) + '<rect width="1920" height="1080" fill="#050508" opacity="0.45"/>'
        z = 1.9 + 0.15 * ease(d / 6)
        s += f'<g transform="translate(960,{60 + 1760*z:.0f}) scale({z:.3f})" filter="url(#paint)">{ch}</g>'
        s += glowe(960, 330, 420, 420, "#5ff3ff", 0.35 * glow + 0.05)
        sx, sy = F.shake(t, 39.6, 12, 3)
        s = cam(s, 960, 540, 1.0, sx, sy)
        s += B.hud("SHIMLA • 2035", col="#ffd24a")
        s += B.vignette(0.6)
        s += black(1 - d / 0.6) if d < 0.6 else ""
        return s
    if t < 44.5:  # his own scarred wrist, trembling
        e = t - 41.5
        z = 3.6 + 0.3 * ease(e / 3)
        tr = 4 * math.sin(t * 27)
        s = B.basement(d, bulb=False) + '<rect width="1920" height="1080" fill="#050508" opacity="0.45"/>'
        R.EX["_d"] = dict(R.EX["panic"])
        s += f'<g transform="translate({960 - 206*z + tr:.0f},{560 + 930*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav35("_d")}</g>'
        s += B.vignette(0.6)
        return s
    if t < 49.5:  # reflection in the dark monitor
        e = t - 44.5
        ex = dict(R.EX["panic"]); ex.pop("sweat", None)
        ex.update(mouth=lip("y1", t, "o:0.2"), look=(5, 0), wide=1.2, brow=(-20, -12))
        R.EX["_y"] = ex
        R.HEAD_TF = f"rotate({-2*ease(e/2):.1f},0,140)"
        s = B.basement(d, bulb=False) + '<rect width="1920" height="1080" fill="#050508" opacity="0.35"/>'
        s += glowe(1300, 420, 500, 400, "#5ff3ff", 0.18)
        s += P2.monitor_reflection(1180, 220, 600, 440, R.raghav35("_y"), 1.25, -1720)
        s += B.place(R.raghav35("_y"), 620, -1720, 1.45, 40)
        s = cam(s, 1100, 520, 1.0 + 0.12 * ease(e / 5))
        s += B.vignette(0.55)
        return s
    if t < 52.0:  # the sticky note
        e = t - 49.5
        s = F.shot5(58.0 + 12.0)  # note fully written (old part1 shot5 at t=70)
        s = s.replace(F.black(0), "")
        return cam(f'<g>{s}</g>', 960 + 60 * e, 540, 1.15)
    # the locked door: countdown + "तारा को क्या हुआ?!"
    e = t - 52.0
    ex = dict(R.EX["panic"]); ex.update(mouth=lip("y2", t, "o:0.2"), look=(-4, 0), wide=1.15)
    R.EX["_z"] = ex
    R.HEAD_TF = f"rotate({3*math.sin(t*7)*(t>53.2):.1f},0,140)"
    sec = 18 - int(e)
    s = B.basement(d, bulb=False) + '<rect width="1920" height="1080" fill="#050508" opacity="0.35"/>'
    s += f'<rect x="1150" y="140" width="560" height="860" rx="10" fill="{R.lg("#4a3a2e", "#6a5442", "#2a1e16")}" stroke="#140c08" stroke-width="10"/>'
    s += '<rect x="1300" y="420" width="260" height="170" rx="12" fill="#0b0e14" stroke="#2a3a4a" stroke-width="6"/>'
    s += f'<text x="1430" y="530" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="84" fill="#ff3a4a">11:{sec:02d}</text>'
    s += glowe(1430, 505, 260, 160, "#ff2a3a", 0.35 + 0.15 * (e % 1 < 0.5))
    s += '<text x="1430" y="400" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="30" fill="#ff8a8a">LOCKED</text>'
    s += B.place(R.raghav35("_z"), 640, -1720, 1.45, 40)
    sx, sy = F.shake(t, 53.2, 10, 3)
    s = cam(s, 960, 540, 1.0 + 0.05 * ease(e / 4), sx, sy)
    s += B.vignette(0.6)
    s += black((t - 55.5) / 0.5) if t > 55.5 else ""
    return s


# ------------------------------------------------------------------ E: the porthole at 10:06 — she is alive
PC, PR = (960, 520), 380


def porthole_alive(t, open_u=0.0, turn=0.0):
    s = f'<rect width="1920" height="1080" fill="{R.lg("#5a6672", "#8a96a2", "#30383f")}"/>'
    for y in (60, 1000):
        s += f'<rect x="0" y="{y}" width="1920" height="30" fill="#48525c"/>'
    R.DEFS.append(f'<clipPath id="ph3"><circle cx="{PC[0]}" cy="{PC[1]}" r="{PR}"/></clipPath>')
    inner = f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="{R.lg("#16283a", "#1f3a50", "#0a1420", horiz=False)}"/>'
    inner += '<rect x="1060" y="320" width="240" height="160" rx="10" fill="#0b1018" stroke="#2a3a4a" stroke-width="6"/>'
    inner += '<text x="1180" y="410" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="40" fill="#5ff3ff">62%</text>'
    inner += glowe(1180, 400, 260, 200, "#5ff3ff", 0.35 + 0.05 * math.sin(t * 3))
    breath = 1 + 0.006 * math.sin(t * 2.0)
    tb = P2.tara_back()
    if turn > 0:  # head starts to turn: shift the bun sideways a little and show an ear more
        tb = tb.replace('<g transform="translate(0,-1478) scale(0.94)">', f'<g transform="translate({-18*turn:.1f},-1478) scale(0.94) rotate({-6*turn:.1f},0,140)">')
    inner += f'<g transform="translate(1000,{250 + 1650*0.5:.0f}) scale(0.5,{0.5*breath:.4f})" filter="url(#paint)">{tb}</g>'
    if open_u > 0:
        inner += f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="#bff9ff" opacity="{0.15*open_u:.2f}"/>'
    s += f'<g clip-path="url(#ph3)">{inner}</g>'
    s += f'<circle cx="{PC[0]}" cy="{PC[1]}" r="{PR}" fill="#ffffff" opacity="0.06"/>'
    s += R.L_(f"M{PC[0]-260},{PC[1]-200} C{PC[0]-200},{PC[1]-300} {PC[0]-80},{PC[1]-350} {PC[0]+20},{PC[1]-360}", "#ffffff", 16, 0.18)
    s += f'<circle cx="{PC[0]}" cy="{PC[1]}" r="{PR+34}" fill="none" stroke="{R.lg("#3a424a", "#a8b2bc", "#1a2026")}" stroke-width="70"/>'
    for a in range(0, 360, 30):
        x, y = PC[0] + (PR + 34) * math.cos(math.radians(a)), PC[1] + (PR + 34) * math.sin(math.radians(a))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#c8d0d8" stroke="#2a323a" stroke-width="3"/>'
    return s


def shotE(t):
    d = t - 56.0
    if t < 60.0:  # he arrives: running push-in on the door, 10:06
        e = t - 56.0
        s = P2.corridor_warm().replace("10:05 PM", "10:06 PM").replace(R.L_("M380,220 L380,160", "#1a1a1a", 8) + R.L_("M380,220 L330,236", "#1a1a1a", 6),
                                                                      R.L_("M380,220 L388,160", "#1a1a1a", 8) + R.L_("M380,220 L330,236", "#1a1a1a", 6))
        bob = 14 * math.sin(e * 15) * (1 - ease((e - 2.6) / 0.6))
        s = cam(s, 1320, 470 + bob, 1.0 + 1.1 * ease(e / 3.6))
        s += B.vignette(0.6)
        s += black(1 - e / 0.4) if e < 0.4 else ""
        return s
    if 61.5 <= t < 64.2:  # Raghav's face: relief, tears, "तारा…"
        e = t - 61.5
        ex = dict(R.EX["teary"]); ex.update(mouth=lip("r1", t, "soft"), look=(4, -1), brow=(-12, 4), lid=0.25)
        R.EX["_r"] = ex
        R.HEAD_TF = f"rotate({2*ease(e/2):.1f},0,140)"
        s = P2.corridor_warm().replace("10:05 PM", "10:06 PM") + glowe(1500, 480, 600, 600, "#5ff3ff", 0.22)
        z = 2.5 + 0.2 * ease(e / 2.7)
        s += f'<g transform="translate(860,{40 + 1735*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25("_r", cups=False)}</g>'
        s += B.vignette(0.6)
        return s
    open_u = ease((t - 68.4) / 2.2)
    turn = ease((t - 71.0) / 1.8)
    s = porthole_alive(t, open_u, turn)
    if t > 67.6:  # his hand pushes the door
        u = ease((t - 67.6) / 0.8)
        S = R.R25
        s += f'<g transform="translate({lerp(1900, 1420, u):.0f},{lerp(1300, 860, u):.0f}) rotate(200) scale(2.3)" filter="url(#paint)">'
        s += R.P_(R.limb((0, -10), (4, -110), (8, -230), 60, 72), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
        s += R.P_(R.limb((8, -170), (10, -240), (12, -330), 92, 98), R.lg(S["jacket"]), R.OLC, 2.4)
        s += R.hand(0, 0, S, 1, sc=1.25) + "</g>"
    # door swings: shrink + slide left, light spills from the gap
    if open_u > 0:
        s = f'<g transform="translate({-520*open_u:.0f},0) scale({1-0.35*open_u:.3f},1)">{s}</g>'
        s += f'<rect x="{1920 - 700*open_u:.0f}" y="0" width="{700*open_u + 10:.0f}" height="1080" fill="{R.lg("#16283a", "#1f3a50", "#0a1420", horiz=False)}"/>'
        s += glowe(1920 - 350 * open_u, 540, 420 * open_u + 10, 600, "#bff9ff", 0.35 * open_u)
        s += f'<g transform="translate({1920 - 380*open_u:.0f},{250 + 1650*0.62:.0f}) scale(0.62)" filter="url(#paint)" opacity="{open_u:.2f}">'
        tb = P2.tara_back().replace('<g transform="translate(0,-1478) scale(0.94)">', f'<g transform="translate({-18*turn:.1f},-1478) scale(0.94) rotate({-6*turn:.1f},0,140)">')
        s += tb + "</g>"
    zc = 1.0 + 0.1 * ease(d / 14)
    s = cam(s, 960, 520, zc)
    s += B.hud("10:06 PM", col="#ffd24a")
    s += B.vignette(0.6)
    s += black(1 - (t - 60.0) / 0.3) if 60.0 <= t < 60.3 else ""
    s += black((t - 72.6) / 0.25) if t > 72.6 else ""
    return s


def title(t):
    o = min(1, (t - 73.4) / 0.8) * (1 - max(0, (t - 76.2) / 0.6))
    s = '<rect width="1920" height="1080" fill="#000"/>'
    s += f'<g opacity="{o:.2f}"><text x="960" y="560" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="120" fill="#f4efe3">दो वक़्त, एक रात</text>'
    s += '<text x="960" y="640" text-anchor="middle" font-family="KalamL" font-size="34" fill="#7ff6ff" letter-spacing="6">PART 2 · 10:06 PM</text></g>'
    return s


def frame(t):
    R.DEFS.clear(); R.HEAD_TF = ""
    if t < 12.5:
        s = shotA(t)
    elif t < 19.5:
        s = shotB(t)
    elif t < 34.0:
        s = shotC(t)
    elif t < 56.0:
        s = shotD(t)
    elif t < 73.0:
        s = shotE(t)
    else:
        s = title(t)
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
