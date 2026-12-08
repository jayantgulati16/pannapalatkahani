"""DO WAQT, EK RAAT — semi-realistic painted cast (Jayant 8 Dec: "or realistic … taki or better dekhe").
Real proportions (~7 heads), small realistic eyes/nose/lips, gradient light (warm key left, cool rim right),
painted grain filter, fabric folds. python3 real.py -> real1.html + real2.html ; node ../yt-platform0/shot.cjs real*.html
"""
import math, random, pathlib, itertools

HERE = pathlib.Path(__file__).parent
_ids = itertools.count(1)
DEFS = []
HEAD_TF = ""  # extra transform for the head group (animation: tilt/nod)


def uid(p="r"):
    return f"{p}{next(_ids)}"


def mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def lg(base, light=None, shade=None, horiz=True, rim=None):
    """horizontal gradient: warm light on the left, shade on the right, optional cool rim at the very right."""
    i = uid("g")
    light = light or mix(base, "#fff4e0", 0.28)
    shade = shade or mix(base, "#0a0a18", 0.38)
    x2, y2 = ("1", "0.25") if horiz else ("0.2", "1")
    st = f'<stop offset="0" stop-color="{light}"/><stop offset="0.42" stop-color="{base}"/><stop offset="0.86" stop-color="{shade}"/>'
    st += f'<stop offset="1" stop-color="{rim or shade}"/>'
    DEFS.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>')
    return f"url(#{i})"


def rg(stops, cx=0.4, cy=0.38, r=0.75):
    i = uid("g")
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    DEFS.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>')
    return f"url(#{i})"


def P_(d, fill, ol=None, sw=3, op=1, extra=""):
    s = f' stroke="{ol}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if ol else ""
    return f'<path d="{d}" fill="{fill}"{s} opacity="{op}" {extra}/>'


def L_(d, col, w=3, op=1):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'


def clip(d):
    i = uid("c")
    DEFS.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    return f'clip-path="url(#{i})"'


def qpts(p0, p1, p2, n=14):
    out = []
    for k in range(n + 1):
        t = k / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        out.append((x, y))
    return out


def limb(p0, p1, p2, w0, w2, bulge=0.0):
    """tapered limb outline through shoulder/elbow/wrist (quadratic), widths w0 -> w2, rounded ends."""
    c = (2 * p1[0] - (p0[0] + p2[0]) / 2, 2 * p1[1] - (p0[1] + p2[1]) / 2)
    pts = qpts(p0, c, p2, 18)
    L, R = [], []
    for k, (x, y) in enumerate(pts):
        t = k / (len(pts) - 1)
        a = pts[min(k + 1, len(pts) - 1)]
        b = pts[max(k - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        w = (w0 + (w2 - w0) * t) / 2 * (1 + bulge * math.sin(math.pi * t))
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    # rounded caps
    def cap(ctr, frm, to, steps=6):
        a0 = math.atan2(frm[1] - ctr[1], frm[0] - ctr[0])
        a1 = math.atan2(to[1] - ctr[1], to[0] - ctr[0])
        r = math.hypot(frm[0] - ctr[0], frm[1] - ctr[1])
        if a1 > a0:
            a1 -= 2 * math.pi
        return [(ctr[0] + r * math.cos(a0 + (a1 - a0) * s / steps), ctr[1] + r * math.sin(a0 + (a1 - a0) * s / steps)) for s in range(1, steps)]
    seq = L + cap(pts[-1], L[-1], R[-1]) + R[::-1] + cap(pts[0], R[0], L[0])
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in seq) + " Z"


# ------------------------------------------------------------------ palettes
SKIN_M = dict(skin="#c48c62", skinL="#ddab80", skinS="#93603d", lip="#9a5a4c", lipL="#b8766a", iris="#3b2416")
SKIN_F = dict(skin="#cf9a70", skinL="#e7b98e", skinS="#a06c48", lip="#a8505a", lipL="#c86e76", iris="#3a2214")
OLC = "#2a1a16"

# expressions: lid (upper lid droop 0..1), look, wide, brow (inner dy, outer dy), mouth, flags
EX = {
    "neutral": dict(lid=0.15, brow=(0, 0), mouth="neutral"),
    "tired": dict(lid=0.42, brow=(-3, 4), mouth="tight", look=(0, 1.5)),
    "hopecry": dict(lid=0.3, brow=(-8, 4), mouth="soft", tears=True, wet=True),
    "panic": dict(lid=0.0, wide=1.18, brow=(-12, -6), mouth="open", sweat=True),
    "confused": dict(lid=0.18, brow=(-9, 0), mouth="neutral", tears=True, wet=True, look=(2, 0)),
    "bright": dict(lid=0.12, brow=(-3, -4), mouth="smile"),
    "calm": dict(lid=0.32, brow=(-5, 2), mouth="tight", wet=True),
    "broken": dict(lid=0.36, brow=(-10, 5), mouth="sadsmile", tears=True, wet=True, look=(0, 1.5)),
    "teary": dict(lid=0.22, brow=(-7, 0), mouth="soft", tears=True, wet=True, blush=True),
    "warm": dict(lid=0.2, brow=(-2, -2), mouth="soft"),
}


# ------------------------------------------------------------------ head (local: eye line y=0, skull top -132, chin +126)
def head(S, ex="neutral", hair_back="", hair_front="", female=False, age=0, stubble=False, glasses=None,
         bindi=False, eyebags=False, earrings=False):
    E = EX[ex]
    sk, skL, skS = S["skin"], S["skinL"], S["skinS"]
    if female:
        HD = ("M0,-128 C50,-128 86,-98 88,-42 C90,0 86,36 78,60 C66,92 40,116 0,120 C-40,116 -66,92 -78,60 "
              "C-86,36 -90,0 -88,-42 C-86,-98 -50,-128 0,-128 Z")
    else:
        HD = ("M0,-132 C52,-132 92,-100 94,-40 C96,0 93,40 86,66 C76,98 46,122 0,127 C-46,122 -76,98 -86,66 "
              "C-93,40 -96,0 -94,-40 C-92,-100 -52,-132 0,-132 Z")
    g = hair_back
    # neck
    g += P_("M-40,80 L-44,190 C-20,204 20,204 44,190 L40,80 Z", lg(sk, skL, skS), OLC, 2.5)
    g += P_("M-40,96 C-16,128 16,128 40,96 L40,80 L-40,80 Z", skS, None, 0, 0.55)
    # ears
    for s in (-1, 1):
        e = f"M{88*s},-14 C{106*s},-24 {112*s},6 {104*s},30 C{100*s},46 {92*s},52 {84*s},48 Z"
        g += P_(e, sk if s < 0 else mix(sk, skS, 0.4), OLC, 2.5)
        g += L_(f"M{92*s},-4 C{102*s},-6 {104*s},14 {96*s},34", skS, 2.5, 0.8)
        if earrings:
            g += f'<circle cx="{94*s}" cy="58" r="5" fill="#e8c04a" stroke="{OLC}" stroke-width="1.5"/>'
    # face
    g += P_(HD, rg([(0, skL, 1), (0.55, sk, 1), (1, skS, 1)], cx=0.38, cy=0.4, r=0.72), OLC, 3)
    cl = clip(HD)
    g += f'<g {cl}>'
    # form shading: shadow side (right), under-brow, cheek, jaw
    g += P_("M40,-140 C90,-120 110,-40 104,40 C98,100 50,140 10,140 C60,100 70,40 66,-10 C62,-60 52,-110 40,-140 Z", skS, None, 0, 0.32)
    g += P_("M-70,30 C-60,60 -40,80 -20,88 C-46,74 -62,54 -70,30 Z", skS, None, 0, 0.25)
    g += f'<ellipse cx="-44" cy="36" rx="26" ry="16" fill="{skL}" opacity="0.35"/>'
    g += f'<ellipse cx="0" cy="-70" rx="46" ry="26" fill="{skL}" opacity="0.28"/>'
    if E.get("blush") or female:
        a = 0.28 if E.get("blush") else 0.14
        for s in (-1, 1):
            g += f'<ellipse cx="{48*s}" cy="40" rx="22" ry="12" fill="#e06a6a" opacity="{a}"/>'
    if stubble:
        pid = uid("p")
        rnd = random.Random(7)
        dots = "".join(f'<circle cx="{rnd.uniform(0,14):.1f}" cy="{rnd.uniform(0,14):.1f}" r="0.9" fill="#2a2020"/>' for _ in range(9))
        DEFS.append(f'<pattern id="{pid}" width="14" height="14" patternUnits="userSpaceOnUse">{dots}</pattern>')
        st = ("M-84,40 C-80,92 -44,126 0,128 C44,126 80,92 84,40 C70,62 52,74 34,70 C26,62 12,64 0,66 C-12,64 -26,62 -34,70 "
              "C-52,74 -70,62 -84,40 Z")
        g += P_(st, "#3a2c28", None, 0, 0.16) + P_(st, f"url(#{pid})", None, 0, 0.7)
    if age:
        g += L_("M-40,-88 C-14,-94 14,-94 40,-88", skS, 2, 0.45 * age) + L_("M-32,-76 C-10,-80 10,-80 32,-76", skS, 2, 0.35 * age)
        for s in (-1, 1):
            g += L_(f"M{30*s},52 C{40*s},66 {42*s},78 {38*s},92", skS, 2.5, 0.5 * age)
    g += "</g>"
    # eyes
    look = E.get("look", (0, 0))
    wide = E.get("wide", 1.0)
    for s in (-1, 1):
        cx = 38 * s
        al = (f"M{cx-19*s},1 C{cx-9*s},-10 {cx+9*s},-12 {cx+19*s},-2 C{cx+10*s},7 {cx-9*s},8 {cx-19*s},1 Z")
        g += f'<g transform="translate({cx},0) scale({wide}) translate({-cx},0)">'
        if eyebags or age:
            g += L_(f"M{cx-14*s},12 C{cx-4*s},19 {cx+8*s},19 {cx+16*s},11", skS, 2.4, 0.6)
            g += L_(f"M{cx-10*s},18 C{cx-2*s},23 {cx+8*s},22 {cx+13*s},18", skS, 1.6, 0.35)
        # socket shadow + crease
        g += P_(f"M{cx-22*s},-2 C{cx-10*s},-20 {cx+12*s},-22 {cx+24*s},-6 C{cx+12*s},-14 {cx-10*s},-12 {cx-22*s},-2 Z", skS, None, 0, 0.45)
        g += f'<path d="{al}" fill="#efe9e2"/>'
        ec = clip(al)
        g += f'<g {ec}>'
        ix, iy = cx + look[0], -1 + look[1]
        g += f'<circle cx="{ix}" cy="{iy}" r="8.2" fill="{rg([(0, mix(S["iris"], "#c08040", 0.45), 1), (0.7, S["iris"], 1), (1, "#120a06", 1)], 0.5, 0.5, 0.5)}"/>'
        g += f'<circle cx="{ix}" cy="{iy}" r="3.6" fill="#0a0605"/>'
        g += f'<circle cx="{ix-2.6}" cy="{iy-3}" r="{2.6 if E.get("wet") else 1.9}" fill="#fff" opacity="0.95"/>'
        if E.get("wet"):
            g += f'<circle cx="{ix+3}" cy="{iy+3}" r="1.2" fill="#fff" opacity="0.8"/>'
        g += P_(f"M{cx-24},-14 L{cx+24},-14 L{cx+24},-6 L{cx-24},-6 Z", "#000", None, 0, 0.18)  # lid shadow on the ball
        lid = E.get("lid", 0)
        if lid:
            ly = -12 + 20 * lid
            g += P_(f"M{cx-26},-16 L{cx+26},-16 L{cx+26},{ly} C{cx+8},{ly+2} {cx-8},{ly+2} {cx-26},{ly} Z", sk)
            g += L_(f"M{cx-24},{ly} C{cx-8},{ly+2} {cx+8},{ly+2} {cx+24},{ly}", OLC, 2.6)
        g += "</g>"
        # lids
        g += L_(f"M{cx-19*s},1 C{cx-9*s},-10 {cx+9*s},-12 {cx+20*s},-2", OLC, 3.4 if female else 2.8)
        g += L_(f"M{cx+19*s},-2 C{cx+10*s},7 {cx-9*s},8 {cx-18*s},2", skS if not E.get("wet") else "#9fd8f0", 1.8, 0.9)
        g += L_(f"M{cx-16*s},-12 C{cx-4*s},-20 {cx+12*s},-20 {cx+22*s},-10", skS, 1.8, 0.8)  # crease
        if female:
            for k in range(4):
                bx = cx + (4 + k * 5) * s
                by = -10 + k * 1.6
                g += L_(f"M{bx},{by} L{bx+3*s},{by-5}", OLC, 1.6)
            g += L_(f"M{cx+19*s},-2 L{cx+25*s},-6", OLC, 2.6)
        g += "</g>"
    # brows
    bi, bo = E.get("brow", (0, 0))
    hc = S.get("browc", "#1e1612")
    for s in (-1, 1):
        y0, y1 = -26 + bi, -25 + bo
        th = 5.5 if female else 8
        d = (f"M{14*s},{y0} C{30*s},{y0-8-th*0.2} {48*s},{y1-7} {62*s},{y1} "
             f"C{48*s},{y1-3} {30*s},{y0-3+th*0.3} {14*s},{y0+th*0.9} Z")
        g += P_(d, hc, hc, 1.2)
    # nose
    g += L_("M8,-8 C10,14 14,32 20,48", skS, 3, 0.55)
    g += P_("M6,10 C12,28 18,40 18,52 C12,54 6,52 4,50 Z", skS, None, 0, 0.35)
    g += f'<ellipse cx="-2" cy="44" rx="10" ry="8" fill="{skL}" opacity="0.55"/>'
    for s in (-1, 1):
        g += L_(f"M{16*s},48 C{22*s},56 {16*s},62 {8*s},60", OLC if s > 0 else skS, 2.2, 0.8)
        g += f'<ellipse cx="{7*s}" cy="59" rx="4.2" ry="2.4" fill="#3a221a" opacity="0.85"/>'
    g += f'<ellipse cx="0" cy="66" rx="16" ry="4" fill="{skS}" opacity="0.45"/>'
    g += L_("M-6,68 C-4,74 4,74 6,68", skS, 1.6, 0.5)  # philtrum
    g += mouth(E.get("mouth", "neutral"), S, female)
    g += f'<ellipse cx="0" cy="106" rx="16" ry="6" fill="{skS}" opacity="0.3"/>'
    if E.get("tears"):
        for s in (-1, 1):
            tx = 38 * s + 8 * s
            d = f"M{tx},8 C{tx+3*s},30 {tx-2*s},52 {tx+6*s},78 C{tx+7*s},84 {tx+3*s},88 {tx+1*s},84"
            g += L_(d, "#bfe9ff", 4, 0.6) + L_(d, "#ffffff", 1.4, 0.9)
            g += f'<ellipse cx="{tx+2*s}" cy="86" rx="3.5" ry="4.5" fill="#d8f3ff" stroke="#8cc8e0" stroke-width="1" opacity="0.9"/>'
    if E.get("sweat"):
        g += P_("M78,-60 C70,-44 72,-32 79,-32 C86,-32 88,-44 78,-60 Z", "#cfeeff", "#7ab8d8", 1.5, 0.9)
    if bindi:
        g += f'<circle cx="0" cy="-36" r="4.5" fill="#c8102e" stroke="#7a0a1c" stroke-width="1"/>'
    if glasses:
        for s in (-1, 1):
            g += f'<rect x="{38*s-25}" y="-18" width="50" height="34" rx="14" fill="#cfe8ff" fill-opacity="0.12" stroke="{glasses}" stroke-width="2.6"/>'
            g += L_(f"M{63*s},-8 L{90*s},-12", glasses, 2.4)
        g += L_("M-13,-6 C-6,-10 6,-10 13,-6", glasses, 2.4)
        g += L_("M-50,-14 L-34,-14", "#ffffff", 2, 0.5) + L_("M26,-14 L40,-14", "#ffffff", 2, 0.4)
    g += hair_front
    return g


def mouth(kind, S, female):
    lp, lpL = S["lip"], S["lipL"]
    if not female:
        lp, lpL = mix(lp, S["skin"], 0.35), mix(lpL, S["skin"], 0.35)
    if kind in ("neutral", "tight"):
        w = 26 if kind == "neutral" else 22
        up = f"M{-w},84 C{-w*0.6},79 -6,76 0,79 C6,76 {w*0.6},79 {w},84 C{w*0.5},86 {-w*0.5},86 {-w},84 Z"
        lo = f"M{-w+3},85 C{-w*0.5},{96 if kind=='neutral' else 92} {w*0.5},{96 if kind=='neutral' else 92} {w-3},85 C{w*0.5},87 {-w*0.5},87 {-w+3},85 Z"
        g = P_(up, lp) + P_(lo, lpL) + L_(f"M{-w},84 C{-w*0.4},87 {w*0.4},87 {w},84", "#4a2620", 2.2)
        g += f'<ellipse cx="-4" cy="90" rx="8" ry="2.2" fill="#fff" opacity="0.25"/>'
        return g
    if kind in ("soft", "sadsmile"):
        tilt = 3 if kind == "sadsmile" else 0
        up = f"M-29,{80+tilt} C-16,80 -6,79 0,81 C6,79 16,80 29,80 C16,87 -16,87 -29,{80+tilt} Z"
        lo = f"M-26,{82+tilt} C-12,96 12,96 26,82 C12,89 -12,89 -26,{82+tilt} Z"
        g = P_(up, lp) + P_(lo, lpL) + L_(f"M-30,{79+tilt} C-14,89 14,89 30,79", "#4a2620", 2.2)
        for s in (-1, 1):
            g += L_(f"M{34*s},56 C{40*s},66 {40*s},74 {34*s},{80 if s>0 else 80+tilt}", S["skinS"], 2, 0.45)
        return g
    if kind == "smile":
        o = "M-32,78 C-16,82 16,82 32,78 C24,100 -24,100 -32,78 Z"
        g = P_(o, "#5a2228", "#4a2620", 2)
        g += f'<g {clip(o)}><rect x="-32" y="76" width="64" height="10" fill="#f4efe6"/>' + L_("M-12,78 L-12,86 M0,78 L0,87 M12,78 L12,86", "#d8cfc4", 1) + \
             f'<ellipse cx="0" cy="98" rx="16" ry="6" fill="#c0606a"/></g>'
        g += P_("M-32,78 C-16,72 -6,72 0,74 C6,72 16,72 32,78 C16,78 -16,78 -32,78 Z", lp)
        g += P_("M-26,94 C-12,104 12,104 26,94 C14,98 -14,98 -26,94 Z", lpL)
        for s in (-1, 1):
            g += L_(f"M{36*s},52 C{44*s},64 {44*s},74 {36*s},82", S["skinS"], 2.2, 0.55)
        return g
    if kind.startswith("o:"):  # lip-sync: open mouth, amount 0..1
        a = float(kind[2:])
        hh, ww = 4 + 18 * a, 20 + 5 * a
        o = f"M{-ww},82 C{-ww*0.6},{82-hh*0.35} {ww*0.6},{82-hh*0.35} {ww},82 C{ww*0.6},{82+hh} {-ww*0.6},{82+hh} {-ww},82 Z"
        g = P_(o, "#3e1418", "#4a2620", 2)
        g += f'<g {clip(o)}><rect x="-30" y="{82-hh*0.4}" width="60" height="{3+3*a}" fill="#f2ece2"/><ellipse cx="0" cy="{82+hh}" rx="{ww*0.6}" ry="{3+3*a}" fill="#b0505a"/></g>'
        g += P_(f"M{-ww-2},81 C{-ww*0.5},{78-hh*0.4} -4,{76-hh*0.4} 0,{78-hh*0.35} C4,{76-hh*0.4} {ww*0.5},{78-hh*0.4} {ww+2},81 C{ww*0.5},{80-hh*0.2} {-ww*0.5},{80-hh*0.2} {-ww-2},81 Z", lp)
        g += P_(f"M{-ww+2},{83+hh*0.7} C{-ww*0.4},{92+hh} {ww*0.4},{92+hh} {ww-2},{83+hh*0.7} C{ww*0.4},{86+hh} {-ww*0.4},{86+hh} {-ww+2},{83+hh*0.7} Z", lpL)
        return g
    if kind == "open":
        o = "M-16,80 C-16,68 16,68 16,80 C16,106 -16,106 -16,80 Z"
        g = P_(o, "#3e1418", "#4a2620", 2)
        g += f'<g {clip(o)}><rect x="-16" y="68" width="32" height="7" fill="#f2ece2"/><ellipse cx="0" cy="102" rx="11" ry="6" fill="#b0505a"/></g>'
        g += P_("M-18,78 C-10,68 10,68 18,78 C10,72 -10,72 -18,78 Z", lp) + P_("M-16,98 C-8,110 8,110 16,98 C8,104 -8,104 -16,98 Z", lpL)
        return g
    return ""


# ------------------------------------------------------------------ hair
def hair_raghav(H, grey=False, messy=False):
    h, hL = H["hair"], H["hairL"]
    fill = lg(h, hL, "#08070a", horiz=False)
    back = P_("M-98,-20 C-110,-110 -60,-160 0,-158 C64,-160 112,-112 98,-20 C96,-60 90,-80 84,-92 L-84,-92 C-90,-80 -96,-60 -98,-20 Z", fill, OLC, 2.5)
    top = ("M-96,-34 C-104,-118 -52,-168 10,-164 C76,-160 112,-112 96,-30 C94,-62 86,-86 70,-100 "
           "C40,-90 8,-92 -20,-100 C-40,-106 -58,-104 -70,-92 C-82,-80 -90,-60 -96,-34 Z")
    g = P_(top, fill, OLC, 2.5)
    fr = "M-72,-90 C-56,-140 20,-150 70,-108 C44,-118 10,-114 -16,-98 C-36,-86 -58,-80 -72,-90 Z"
    g += P_(fr, fill, OLC, 2)
    g += f'<g {clip(top)}>'
    rnd = random.Random(3)
    for k in range(18):
        x = rnd.uniform(-70, 60)
        g += L_(f"M{x:.0f},{-150+abs(x)*0.25:.0f} C{x+18:.0f},{-136+abs(x)*0.2:.0f} {x+34:.0f},{-120:.0f} {x+44:.0f},{-104+rnd.uniform(-6,6):.0f}",
                hL, 1.6, 0.28)
    g += L_("M-40,-146 C-10,-158 30,-154 58,-136", "#ffffff", 3, 0.18)
    if grey:
        for sx in (-1, 1):
            g += f'<ellipse cx="{90*sx}" cy="-62" rx="20" ry="38" fill="{H["grey"]}" opacity="0.5"/>'
        for x in (-30, -4, 22, 44):
            g += L_(f"M{x},-150 C{x+14},-140 {x+26},-126 {x+34},-112", H["grey"], 1.4, 0.5)
        for sx in (-1, 1):
            for k in range(5):
                g += L_(f"M{(84-k*6)*sx},{-96+k*5} C{(90-k*6)*sx},{-74+k*5} {(92-k*5)*sx},{-52+k*4} {(92-k*4)*sx},{-30+k*3}", H["grey"], 1.6, 0.7)
    g += "</g>"
    for s in (-1, 1):  # sideburns
        g += P_(f"M{88*s},-40 L{96*s},-38 L{94*s},2 L{88*s},-4 Z", h, OLC, 1.5)
    if messy:
        for x, y in ((-56, -96), (-30, -100), (20, -104), (50, -100)):
            g += L_(f"M{x},{y} C{x+4},{y+10} {x+2},{y+16} {x+8},{y+22}", h, 3.5)
    if grey:
        for sx in (-1, 1):
            g += P_(f"M{88*sx},-40 L{96*sx},-38 L{94*sx},2 L{88*sx},-4 Z", H["grey"], None, 0, 0.45)
    return back, g


def hair_tara(H, old=False):
    h, hL = H["hair"], H["hairL"]
    fill = lg(h, hL, "#07060a", horiz=False)
    back = P_("M-92,-30 C-104,-100 -70,-150 0,-150 C70,-150 104,-100 92,-30 C96,20 92,60 80,90 L-80,90 C-92,60 -96,20 -92,-30 Z", fill, OLC, 2.5)
    back += P_("M-40,96 C-50,140 -10,168 30,160 C70,150 76,110 50,92 Z", fill, OLC, 2.5)  # low bun at the nape
    back += L_("M-30,110 C-10,128 20,130 40,116", hL, 2, 0.5)
    g = P_("M-90,-16 C-102,-110 -46,-150 0,-142 C46,-150 102,-110 90,-16 C84,-62 66,-96 36,-108 "
           "C20,-112 6,-112 1,-106 C-4,-112 -20,-112 -36,-108 C-66,-96 -84,-62 -90,-16 Z", fill, OLC, 2.5)
    front = ("M-90,-16 C-102,-110 -46,-150 0,-142 C46,-150 102,-110 90,-16 C84,-62 66,-96 36,-108 "
             "C20,-112 6,-112 1,-106 C-4,-112 -20,-112 -36,-108 C-66,-96 -84,-62 -90,-16 Z")
    g += f'<g {clip(front)}>'
    for k in range(9):
        x = -80 + k * 9
        g += L_(f"M-2,-140 C{x*0.6:.0f},-130 {x:.0f},-104 {x-4:.0f},-60", hL, 1.3, 0.2)
        g += L_(f"M2,-140 C{-x*0.6:.0f},-130 {-x:.0f},-104 {-x+4:.0f},-60", hL, 1.3, 0.18)
    g += "</g>"
    g += L_("M0,-142 L0,-104", "#c8102e", 3.2)  # sindoor
    g += L_("M-70,-80 C-82,-40 -70,0 -80,40", h, 2.6)  # loose strand
    g += L_("M-40,-132 C-60,-122 -74,-104 -80,-80", "#ffffff", 2.5, 0.15)
    if old:
        g += P_("M-8,-140 C-30,-136 -56,-118 -72,-88 C-74,-70 -78,-50 -84,-30 C-82,-60 -76,-96 -56,-118 C-40,-130 -24,-138 -8,-140 Z", "#d8d5de", None, 0, 0.9)
        for k in range(4):
            g += L_(f"M{-12-k*6},-138 C{-40-k*6},-128 {-62-k*4},-108 {-74-k*2},-70", "#ececf2", 1.4, 0.7)
    return back, g


# ------------------------------------------------------------------ hands / shoes
def hand(x, y, S, s=1, rot=0, sc=1.0):
    """relaxed hanging hand, wrist at (x,y), fingers down; s=+1 means screen-right hand (thumb faces the body)."""
    sk, skL, skS = S["skin"], S["skinL"], S["skinS"]
    d = (f"M-20,-4 C-24,14 -24,34 -22,52 C-20,66 -16,82 -10,90 C-6,94 -2,92 -2,86 L0,70 C2,84 6,94 12,92 "
         f"C16,90 16,80 14,70 C18,80 24,84 26,78 C28,70 24,48 22,30 C22,14 20,4 18,-4 Z")
    th = "M-18,6 C-30,18 -34,36 -28,50 C-24,56 -18,52 -18,44 C-18,32 -14,22 -10,16 Z"
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({-s*sc},{sc})">'
    g += P_(d, lg(sk, skL, skS), OLC, 2.4)
    g += L_("M-6,62 L-4,84 M6,62 L8,86 M16,58 L20,76", skS, 1.6, 0.7)
    g += P_(th, lg(sk, skL, skS), OLC, 2.2)
    g += L_("M-10,4 C-4,8 6,8 14,4", skS, 1.6, 0.5)
    return g + "</g>"


def shoe(x, s, col, sole="#f2efe8", stripe=None, boot=False):
    g = f'<g transform="translate({x},0) scale({s},1)">'
    if boot:
        d = "M-36,-96 L26,-96 L28,-40 C56,-34 76,-20 76,-6 L76,0 L-40,0 C-44,-30 -40,-64 -36,-96 Z"
        g += P_(d, lg(col), OLC, 2.5)
        g += P_("M-42,-12 L78,-12 L78,0 L-42,0 Z", mix(col, "#000000", 0.45), OLC, 2)
        for k in range(4):
            g += L_(f"M-6,{-86+k*14} L20,{-80+k*14}", "#d9c8a8", 2.2, 0.8)
    else:
        d = "M-36,-54 L20,-56 C48,-44 74,-24 74,-6 L74,0 L-40,0 C-46,-18 -44,-40 -36,-54 Z"
        g += P_(d, lg(col, "#ffffff", "#c9c4ba"), OLC, 2.5)
        if stripe:
            g += L_("M-10,-40 C10,-36 34,-22 46,-8", stripe, 6)
        g += P_("M-42,-14 L74,-14 L74,0 L-40,0 Z", sole, OLC, 2)
        g += L_("M0,-50 L14,-40 M6,-54 L20,-44", "#b9b2a6", 2)
    return g + "</g>"


def shadow(w=170):
    i = uid("b")
    DEFS.append(f'<filter id="{i}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="10"/></filter>')
    return f'<ellipse cx="0" cy="4" rx="{w}" ry="22" fill="#000" opacity="0.5" filter="url(#{i})"/>'


def folds(lines, col, w=3, op=0.5):
    return "".join(L_(d, col, w, op) for d in lines)


# ------------------------------------------------------------------ characters (feet at 0,0; man ~1700 tall)
R35 = dict(SKIN_M, hair="#1c1a20", hairL="#4a4652", grey="#c9c6d2", browc="#24201f",
           sweater="#2f5a46", knit="#3f7059", muffler="#d9a23a", pants="#55505e", boot="#6a3f24")
R25 = dict(SKIN_M, skin="#c99066", skinL="#e2b088", hair="#17151d", hairL="#3e3b50", browc="#1a1514",
           jacket="#263a6b", hoodie="#e0a63c", tee="#f1eee6", jeans="#3b3e4c", shoe="#f1eee6", stripe="#d9433a")
TARA = dict(SKIN_F, hair="#18121a", hairL="#4a3a52", browc="#1c1416", coat="#f3f5f8", kurta="#c2306b",
            gold="#e8c04a", pal="#263a6b", badge="#2fd0e0", sandal="#7a3a1c")
TARA45 = dict(TARA, kurta="#5b4a8a", coat="#e4e6ea", skin="#c8946a", skinS="#97633f")


def raghav35(ex="tired"):
    S = R35
    g = shadow()
    # legs
    for s in (-1, 1):
        g += P_(limb((62 * s, -900), (70 * s, -470), (66 * s, -90), 128, 84), lg(S["pants"]), OLC, 2.5)
        g += L_(f"M{70*s},-560 C{60*s},-500 {80*s},-470 {66*s},-420", mix(S["pants"], "#000000", 0.4), 2.4, 0.5)
        g += shoe(66 * s, s, S["boot"], boot=True)
    g += P_("M-128,-930 L128,-930 L122,-860 C60,-840 -60,-840 -122,-860 Z", lg(S["pants"]), OLC, 2.5)
    # torso (sweater)
    tor = ("M-74,-1390 C-140,-1384 -200,-1366 -212,-1320 L-200,-1100 C-196,-1000 -186,-920 -176,-860 "
           "C-60,-836 60,-836 176,-860 C186,-920 196,-1000 200,-1100 L212,-1320 C200,-1366 140,-1384 74,-1390 Z")
    g += P_(tor, lg(S["sweater"]), OLC, 3)
    tc = clip(tor)
    g += f'<g {tc}>'
    for x in (-120, -50, 50, 120):
        for y in range(-1320, -900, 34):
            g += L_(f"M{x-12},{y} C{x},{y+14} {x},{y+14} {x+12},{y+28}", S["knit"], 4, 0.55)
            g += L_(f"M{x+12},{y} C{x},{y+14} {x},{y+14} {x-12},{y+28}", mix(S["sweater"], "#000000", 0.35), 4, 0.55)
    for x in range(-180, 190, 16):
        g += L_(f"M{x},-912 L{x},-850", mix(S["sweater"], "#000000", 0.3), 3, 0.6)
    g += P_("M120,-1400 C200,-1300 220,-1000 190,-840 L240,-840 L240,-1400 Z", "#0a1a2a", None, 0, 0.35)
    g += "</g>"
    # muffler
    g += P_("M-96,-1400 C-80,-1460 80,-1460 96,-1400 C60,-1360 -60,-1360 -96,-1400 Z", lg(S["muffler"]), OLC, 2.5)
    g += P_("M20,-1390 L82,-1384 L74,-1120 L28,-1126 Z", lg(S["muffler"]), OLC, 2.5)
    g += folds(["M36,-1360 L34,-1140", "M58,-1360 L56,-1136"], mix(S["muffler"], "#000000", 0.3), 2.5, 0.6)
    for x in (34, 46, 58, 70):
        g += L_(f"M{x},-1124 L{x-1},-1098", S["muffler"], 3)
    # right arm (screen left): hand in trouser pocket
    g += P_(limb((-170, -1340), (-226, -1090), (-150, -900), 96, 74), lg(S["sweater"]), OLC, 2.5)
    g += L_("M-214,-1100 C-200,-1080 -190,-1070 -176,-1066", mix(S["sweater"], "#000000", 0.4), 2.5, 0.6)
    g += P_("M-176,-926 C-160,-940 -130,-944 -118,-930 L-128,-880 L-170,-884 Z", lg(S["sweater"]), OLC, 2.5)
    # left arm (screen right): sleeve pushed up, burn scar
    g += P_(limb((170, -1340), (224, -1170), (232, -1040), 88, 88), lg(S["sweater"]), OLC, 2.5)
    g += P_("M184,-1064 C200,-1076 262,-1074 278,-1060 L276,-1020 C256,-1008 204,-1008 188,-1022 Z", lg(S["knit"]), OLC, 2.5)
    g += P_(limb((232, -1030), (236, -930), (236, -820), 62, 50), lg(S["skin"], S["skinL"], S["skinS"]), OLC, 2.4)
    g += scar(234, -930)
    g += hand(236, -826, S, 1)
    # head
    g = '<g transform="scale(0.88,1)">' + g + '</g>'
    hb, hf = hair_raghav(S, grey=True, messy=True)
    g += f'<g transform="translate(0,-1556) {HEAD_TF}">' + head(S, ex, hb, hf, stubble=True, eyebags=True, age=0.8) + "</g>"
    return g


def scar(x, y, sc=1.0):
    g = f'<g transform="translate({x},{y}) scale({sc}) rotate(-10)">'
    g += P_("M-20,-40 C-6,-52 14,-36 18,-18 C24,2 6,14 14,36 C0,46 -14,30 -16,14 C-22,-4 -30,-22 -20,-40 Z", "#7e2f2a", None, 0, 0.85)
    g += P_("M-12,-30 C-2,-36 8,-24 10,-12 C12,2 4,10 8,24 C-2,28 -8,16 -8,6 C-10,-6 -18,-18 -12,-30 Z", "#b0564a", None, 0, 0.8)
    g += L_("M-10,-26 C0,-30 6,-20 6,-8 C8,4 2,10 4,20", "#e8a090", 2.2, 0.9)
    g += L_("M-16,-4 C-8,-2 0,-6 6,-2", "#e8a090", 1.6, 0.7)
    return g + "</g>"


def cup(x, y):
    g = f'<g transform="translate({x},{y})">'
    g += P_("M-26,-60 L26,-60 L20,40 L-20,40 Z", lg("#f2ece2", "#ffffff", "#c9bfb0"), OLC, 2.4)
    g += P_("M-25,-24 L25,-24 L23,8 L-23,8 Z", lg("#8a5a3a"), OLC, 2)
    g += P_("M-30,-72 L30,-72 L28,-58 L-28,-58 Z", lg("#3a3a44"), OLC, 2.2)
    g += L_("M-6,-80 C-14,-96 2,-108 -6,-126", "#ffffff", 3, 0.5) + L_("M10,-80 C2,-96 18,-108 10,-122", "#ffffff", 3, 0.4)
    return g + "</g>"


def raghav25(ex="bright", cups=True):
    S = R25
    g = shadow()
    for s in (-1, 1):
        g += P_(limb((62 * s, -900), (68 * s, -470), (64 * s, -60), 126, 82), lg(S["jeans"]), OLC, 2.5)
        g += L_(f"M{66*s},-560 C{58*s},-500 {76*s},-470 {64*s},-420", mix(S["jeans"], "#000000", 0.4), 2.4, 0.5)
        g += L_(f"M{(64-40)*s},-110 C{64*s},-100 {(64+30)*s},-106 {(64+40)*s},-112", mix(S["jeans"], "#000000", 0.4), 2.4, 0.6)
        g += shoe(64 * s, s, S["shoe"], stripe=S["stripe"])
    g += P_("M-126,-930 L126,-930 L120,-860 C60,-840 -60,-840 -120,-860 Z", lg(S["jeans"]), OLC, 2.5)
    # hoodie (front) + jacket
    g += P_("M-70,-1390 L70,-1390 L64,-900 L-64,-900 Z", lg(S["hoodie"]), OLC, 2.5)
    g += P_("M-60,-1010 L60,-1010 L66,-930 L-66,-930 Z", mix(S["hoodie"], "#000000", 0.18), OLC, 2)  # pouch
    for s in (-1, 1):
        g += L_(f"M{18*s},-1380 L{22*s},-1240", "#f6f2e8", 3)
        g += f'<rect x="{22*s-4}" y="-1242" width="8" height="12" rx="3" fill="#cfc9bd" stroke="{OLC}" stroke-width="1.4"/>'
    for s in (-1, 1):
        d = (f"M{70*s},-1392 C{140*s},-1386 {196*s},-1368 {210*s},-1320 L{204*s},-1100 C{200*s},-1000 {192*s},-930 {186*s},-880 "
             f"L{62*s},-874 L{58*s},-1380 Z")
        g += P_(d, lg(S["jacket"]), OLC, 3)
        g += P_(f"M{186*s},-900 L{62*s},-896 L{62*s},-858 L{188*s},-862 Z", mix(S["jacket"], "#000000", 0.3), OLC, 2)  # rib hem
        g += L_(f"M{64*s},-1380 L{62*s},-880", "#9aa6c4", 2, 0.6)
        g += L_(f"M{100*s},-1100 L{150*s},-1060", mix(S["jacket"], "#000000", 0.45), 3, 0.7)  # pocket
    g += P_("M-110,-1400 C-96,-1470 96,-1470 110,-1400 C70,-1380 -70,-1380 -110,-1400 Z", lg(S["hoodie"]), OLC, 2.5)  # hood
    for s in (-1, 1):
        if cups:
            g += P_(limb((170 * s, -1340), (222 * s, -1110), (150 * s, -980), 86, 74), lg(S["jacket"]), OLC, 2.5)
            g += P_(f"M{(150-34)*s},-1006 L{(150+34)*s},-1000 L{(150+30)*s},-966 L{(150-30)*s},-970 Z", mix(S["jacket"], "#000000", 0.3), OLC, 2)
            g += hand(150 * s, -976, S, s, rot=-12 * s, sc=0.95)
            g += cup(146 * s, -930)
        else:
            g += P_(limb((170 * s, -1340), (222 * s, -1100), (232 * s, -870), 86, 74), lg(S["jacket"]), OLC, 2.5)
            g += P_(f"M{(232-36)*s},-890 L{(232+36)*s},-886 L{(232+34)*s},-856 L{(232-34)*s},-858 Z", mix(S["jacket"], "#000000", 0.3), OLC, 2)
            g += hand(232 * s, -862, S, s)
    g = '<g transform="scale(0.88,1)">' + g + '</g>'
    hb, hf = hair_raghav(S)
    g += f'<g transform="translate(0,-1556) {HEAD_TF}">' + head(S, ex, hb, hf) + "</g>"
    return g


def raghav25_wrist():
    """left forearm with the sleeve pushed up (clean), for the wrist card"""
    S = R25
    g = P_(limb((170, -1340), (224, -1170), (232, -1040), 86, 86), lg(S["jacket"]), OLC, 2.5)
    g += P_("M184,-1064 C200,-1076 262,-1074 278,-1060 L276,-1020 C256,-1008 204,-1008 188,-1022 Z", mix(S["jacket"], "#000000", 0.25), OLC, 2.5)
    g += P_(limb((232, -1030), (236, -930), (236, -820), 62, 50), lg(S["skin"], S["skinL"], S["skinS"]), OLC, 2.4)
    g += hand(236, -826, S, 1)
    return '<g transform="scale(0.88,1)">' + g + '</g>'


def tablet(x, y):
    g = f'<g transform="translate({x},{y}) rotate(-8)">'
    g += P_("M-56,-80 L56,-80 L56,80 L-56,80 Z", "#20232c", OLC, 2.5)
    g += P_("M-48,-70 L48,-70 L48,70 L-48,70 Z", lg("#103848", "#1a6a80", "#0a2430"))
    for k in range(5):
        g += L_(f"M-38,{-52+k*18} L{20 - k*6},{-52+k*18}", "#5ff3ff", 3, 0.7)
    g += L_("M-38,40 C-20,10 0,50 20,20 C30,6 40,30 40,30", "#ffb02e", 2.5, 0.9)
    return g + "</g>"


def tara(ex="warm", old=False, with_tablet=True):
    S = TARA45 if old else TARA
    g = shadow(150)
    # palazzo
    for s in (-1, 1):
        g += P_(f"M{8*s},-860 L{110*s},-860 C{128*s},-560 {140*s},-260 {150*s},-20 L{20*s},-20 C{20*s},-300 {16*s},-600 {8*s},-860 Z",
                lg(S["pal"]), OLC, 2.5)
        g += folds([f"M{70*s},-500 C{80*s},-340 {84*s},-180 {96*s},-30", f"M{40*s},-400 C{44*s},-260 {44*s},-140 {50*s},-30"],
                   mix(S["pal"], "#000000", 0.4), 2.4, 0.5)
        g += P_(f"M{(84-44)*s},-14 L{(84+44)*s},-14 C{(84+56)*s},-8 {(84+56)*s},0 {(84+44)*s},2 L{(84-46)*s},2 Z", S["sandal"], OLC, 2)
    # kurta
    kur = ("M-62,-1318 C-120,-1310 -150,-1290 -156,-1250 L-166,-1000 C-176,-860 -196,-700 -206,-560 "
           "C-80,-540 80,-540 206,-560 C196,-700 176,-860 166,-1000 L156,-1250 C150,-1290 120,-1310 62,-1318 Z")
    g += P_(kur, lg(S["kurta"]), OLC, 2.5)
    kc = clip(kur)
    g += f'<g {kc}>'
    g += P_("M-220,-610 L220,-610 L220,-540 L-220,-540 Z", mix(S["kurta"], "#000000", 0.25))
    for x in range(-200, 210, 30):
        g += f'<circle cx="{x}" cy="-576" r="6" fill="{S["gold"]}" opacity="0.9"/>'
        g += f'<path d="M{x+15},-600 L{x+21},-590 L{x+15},-580 L{x+9},-590 Z" fill="{S["gold"]}" opacity="0.7"/>'
    for x, y in ((-100, -1150), (-40, -1080), (40, -1160), (100, -1060), (-80, -900), (20, -960), (110, -860), (-120, -720), (60, -760)):
        g += f'<circle cx="{x}" cy="{y}" r="4" fill="{S["gold"]}" opacity="0.65"/>'
    g += "</g>"
    # V neck + mangalsutra
    g += P_("M-34,-1318 L0,-1250 L34,-1318 Z", lg(S["skin"], S["skinL"], S["skinS"]), OLC, 2)
    g += L_("M-34,-1314 C-24,-1276 24,-1276 34,-1314", "#1a1a1a", 2.2)
    for k in range(-3, 4):
        g += f'<circle cx="{k*8}" cy="{-1282 + abs(k)*-3 + 9}" r="2.2" fill="#e8c04a"/>'
    g += P_("M0,-1276 L-7,-1262 L0,-1248 L7,-1262 Z", "#e8c04a", OLC, 1.5)
    # lab coat (open)
    for s in (-1, 1):
        d = (f"M{66*s},-1322 C{130*s},-1316 {170*s},-1298 {178*s},-1254 L{192*s},-1000 C{204*s},-800 {214*s},-640 {222*s},-500 "
             f"L{86*s},-490 C{76*s},-700 {64*s},-1000 {52*s},-1220 L{40*s},-1310 Z")
        g += P_(d, lg(S["coat"], "#ffffff", "#b9c1cf", rim="#a8e8f0" if s > 0 else None), OLC, 2.6)
        g += P_(f"M{40*s},-1310 L{70*s},-1324 L{90*s},-1180 L{60*s},-1150 Z", "#d5dbe5", OLC, 2)  # lapel
        g += P_(f"M{110*s},-760 L{184*s},-764 L{190*s},-690 L{114*s},-686 Z", "none", "#aab3c2", 2.2)  # pocket
        g += folds([f"M{150*s},-1100 C{156*s},-900 {170*s},-720 {176*s},-560", f"M{100*s},-980 C{104*s},-820 {112*s},-680 {116*s},-520"],
                   "#b4bdcc", 2.2, 0.6)
    g += P_("M-56,-1210 L-50,-1190 L-48,-1140", "none", "#8a8f9a", 2)  # pen
    g += P_("M-60,-1214 L-52,-1214 L-50,-1160 L-58,-1160 Z", "#2a5fd0", OLC, 1.5)
    # ID badge on lanyard
    g += L_("M-40,-1312 L-104,-1020", S["badge"], 3.5)
    g += P_("M-132,-1024 L-80,-1024 L-80,-950 L-132,-950 Z", "#ffffff", OLC, 2)
    g += P_("M-124,-1014 L-88,-1014 L-88,-988 L-124,-988 Z", S["badge"])
    g += '<text x="-106" y="-962" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="15" fill="#15121c">HCRI</text>'
    # arms
    if old or not with_tablet:
        for s in (-1, 1):
            g += P_(limb((146 * s, -1274), (190 * s, -1030), (198 * s, -800), 80, 64), lg(S["coat"], "#ffffff", "#b9c1cf"), OLC, 2.5)
            g += P_(f"M{(198-34)*s},-820 L{(198+34)*s},-816 L{(198+32)*s},-790 L{(198-32)*s},-794 Z", "#d5dbe5", OLC, 2)
            g += hand(198 * s, -792, S, s, sc=0.92)
        if old:
            g += watch(200, -776)
    else:
        g += P_(limb((-146, -1274), (-194, -1040), (-120, -930), 80, 64), lg(S["coat"], "#ffffff", "#b9c1cf"), OLC, 2.5)
        g += tablet(-130, -960)
        g += hand(-120, -940, S, -1, rot=20, sc=0.92)
        g += P_(limb((146, -1274), (190, -1030), (198, -800), 80, 64), lg(S["coat"], "#ffffff", "#b9c1cf"), OLC, 2.5)
        g += P_("M164,-820 L232,-816 L230,-790 L166,-794 Z", "#d5dbe5", OLC, 2)
        g += hand(198, -792, S, 1, sc=0.92)
    g = '<g transform="scale(0.88,1)">' + g + '</g>'
    hb, hf = hair_tara(S, old)
    g += f'<g transform="translate(0,-1478) scale(0.94) {HEAD_TF}">' + head(S, ex, hb, hf, female=True, bindi=True, earrings=True,
                                                                     glasses="#7a7f90" if old else None, age=0.5 if old else 0) + "</g>"
    return g


def watch(x, y):
    i = uid("b")
    DEFS.append(f'<filter id="{i}" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="8"/></filter>')
    g = f'<ellipse cx="{x}" cy="{y}" rx="40" ry="30" fill="#5ff3ff" opacity="0.5" filter="url(#{i})"/>'
    g += P_(f"M{x-30},{y-14} L{x+30},{y-14} L{x+30},{y+14} L{x-30},{y+14} Z", "#9aa3b2", OLC, 2)
    g += P_(f"M{x-24},{y-20} L{x+24},{y-20} L{x+24},{y+20} L{x-24},{y+20} Z", "#0b1420", "#5ff3ff", 2)
    g += f'<text x="{x}" y="{y+7}" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="18" fill="#7ff6ff">09:42</text>'
    return g


def helmet():
    g = shadow(150)
    g += P_("M-110,0 L110,0 L84,-200 L-84,-200 Z", lg("#3a3f52", "#6a7088", "#1e2230"), OLC, 2.5)
    g += P_("M-150,-200 L150,-200 L136,-250 L-136,-250 Z", lg("#b8743a", "#e0a060", "#7a4a22"), OLC, 2.5)
    i = uid("b")
    DEFS.append(f'<filter id="{i}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>')
    g += f'<ellipse cx="0" cy="-400" rx="230" ry="220" fill="#5ff3ff" opacity="0.35" filter="url(#{i})"/>'
    dome = "M-160,-250 C-180,-560 180,-560 160,-250 Z"
    g += P_(dome, rg([(0, "#ffffff", 0.55), (0.5, "#bff6ff", 0.22), (1, "#5ff3ff", 0.35)], 0.35, 0.3, 0.8), "#7ff6ff", 3)
    g += L_("M-110,-440 C-70,-480 -10,-490 40,-474", "#ffffff", 8, 0.55)
    for k, x in enumerate((-130, -66, 0, 66, 130)):
        d = f"M{x},-270 C{x*1.6},-330 {x*2.6},-200 {x*3.1},{-40+k*10}"
        g += L_(d, "#7a4220", 9) + L_(d, "#d98a4a", 6) + L_(d, "#ffd0a0", 1.8, 0.7)
    for x in (-80, 0, 80):
        g += f'<circle cx="{x}" cy="-290" r="11" fill="#5ff3ff" stroke="{OLC}" stroke-width="2"/>'
    g += P_("M-56,-160 L56,-160 L56,-90 L-56,-90 Z", "#0b1420", OLC, 2)
    g += '<text x="0" y="-112" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="34" fill="#ff4a5c">12:00</text>'
    return g


# ------------------------------------------------------------------ sheets
FONT = """
@font-face{font-family:Kalam;font-weight:700;src:url(../yt-platform0/fonts/kalam-devanagari-700-normal.woff2)}
@font-face{font-family:KalamL;font-weight:700;src:url(../yt-platform0/fonts/kalam-latin-700-normal.woff2)}
@font-face{font-family:Kalam;font-weight:400;src:url(../yt-platform0/fonts/kalam-devanagari-400-normal.woff2)}
@font-face{font-family:KalamL;font-weight:400;src:url(../yt-platform0/fonts/kalam-latin-400-normal.woff2)}
html,body{margin:0;background:#0e1222}
"""

PAINT = """<filter id="paint" x="-5%" y="-5%" width="110%" height="110%">
<feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="3" seed="4" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.9 0" result="g"/>
<feComposite in="g" in2="SourceGraphic" operator="in" result="gm"/>
<feBlend in="gm" in2="SourceGraphic" mode="overlay"/></filter>"""


def page(body, w=1920, h=1080):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}</style></head><body>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{PAINT}{"".join(DEFS)}</defs>{body}</svg></body></html>')


def backdrop(title):
    s = f'<rect width="1920" height="1080" fill="{rg([(0, "#26305a", 1), (0.6, "#141a33", 1), (1, "#0a0d1a", 1)], 0.5, 0.45, 0.8)}"/>'
    s += f'<rect y="880" width="1920" height="200" fill="#0b0e1c" opacity="0.65"/>'
    s += f'<text x="48" y="74" font-family="KalamL,Kalam" font-weight="700" font-size="46" fill="#ffd24a">{title}</text>'
    s += '<text x="1872" y="72" text-anchor="end" font-family="KalamL,Kalam" font-weight="400" font-size="24" fill="#8a94bd">Panna Palat · YouTube Long #2</text>'
    return s


def glow(x, y, r, col, op):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.3}" fill="{rg([(0, col, op), (1, col, 0)], 0.5, 0.5, 0.5)}"/>'


def label(x, y, hi, en, sub=None, size=34):
    s = f'<text x="{x}" y="{y}" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="{size}" fill="#f4efe3">{hi}</text>'
    s += f'<text x="{x}" y="{y+30}" text-anchor="middle" font-family="KalamL,Kalam" font-size="21" fill="#aab3d6">{en}</text>'
    if sub:
        s += f'<text x="{x}" y="{y+55}" text-anchor="middle" font-family="KalamL,Kalam" font-size="18" fill="#7f89b3">{sub}</text>'
    return s


def sheet1():
    s = backdrop("दो वक़्त, एक रात · किरदार")
    floor = 890
    items = [
        (230, 0.41, raghav35("tired"), "#2fb3c4", "राघव · 2035", "34 साल · थका चेहरा, सफ़ेद होते बाल", "बाईं कलाई पर जलने का निशान"),
        (600, 0.41, raghav25("bright"), "#ffb02e", "राघव · 2025", "24 साल · फ़्रेश, जैकेट + हुडी", "कलाई साफ़ · दो कॉफ़ी कप"),
        (965, 0.43, tara("warm"), "#ff5d8f", "तारा · 2025", "राघव की बीवी · लैब कोट", "सिंदूर, मंगलसूत्र, HCRI बैज"),
        (1330, 0.43, tara("calm", old=True), "#b07cff", "तारा · 2045", "44 साल · सफ़ेद लट, चश्मा", "फ़्लैशबैक/होलोग्राम · क्वांटम घड़ी"),
        (1710, 0.5, helmet(), "#5ff3ff", "क्षण-सेतु", "Kshan-Setu (prop)", "काँच का हेलमेट + ताँबे के तार"),
    ]
    for x, sc, g, col, hi, en, sub in items:
        s += glow(x, floor - 330, 250, col, 0.28)
        s += f'<g transform="translate({x},{floor}) scale({sc})" filter="url(#paint)">{g}</g>'
        s += label(x, floor + 58, hi, en, sub)
    return page(s)


def crop(g, cx, cy, w, h, sc):
    return f'<svg width="{w}" height="{h}" viewBox="{cx - w/2/sc} {cy - h/2/sc} {w/sc} {h/sc}" overflow="hidden"><g filter="url(#paint)">{g}</g></svg>'


def sheet2():
    s = backdrop("दो वक़्त, एक रात · चेहरे")
    hy_m, hy_f = -1556, -1478
    rows = [
        [(raghav35("tired"), hy_m, "2035 राघव", "थका · 10 साल का दर्द", "#2fb3c4"),
         (raghav35("hopecry"), hy_m, "2035 राघव", "आँसुओं में मुस्कान · अलविदा", "#2fb3c4"),
         (raghav25("panic", cups=False), hy_m, "2025 राघव (2035 में)", "\"तारा को क्या हुआ?!\"", "#ffb02e"),
         (raghav25("confused", cups=False), hy_m, "2025 राघव · अंत", "बिना वजह के आँसू", "#ffb02e")],
        [(tara("calm"), hy_f, "तारा (2045 की यादें)", "शांत, दर्द भरी आँखें", "#ff5d8f"),
         (tara("broken"), hy_f, "तारा", "टूटी मुस्कान · \"मैंने खुद दरवाज़ा लॉक किया\"", "#ff5d8f"),
         (tara("teary"), hy_f, "2025 तारा · अंत", "\"मुझे भी ऐसा ही लग रहा है\"", "#ff5d8f"),
         (None, 0, "कलाई = पहचान", "2035: निशान · 2025: साफ़", "#ff4a5c")],
    ]
    cols = [140, 590, 1040, 1490]
    for r, row in enumerate(rows):
        y0 = 120 + r * 470
        for c, (g, cy, hi, sub, accent) in enumerate(row):
            x0 = cols[c]
            s += f'<rect x="{x0}" y="{y0}" width="380" height="360" rx="22" fill="#1a2140" stroke="{accent}" stroke-width="4"/>'
            if g is None:
                s += f'<g transform="translate({x0+10},{y0+10})">{crop(raghav35("tired"), 206, -930, 175, 330, 0.95)}</g>'
                s += f'<g transform="translate({x0+195},{y0+10})">{crop(raghav25_wrist(), 206, -930, 175, 330, 0.95)}</g>'
                s += f'<line x1="{x0+190}" y1="{y0+20}" x2="{x0+190}" y2="{y0+310}" stroke="#3a4570" stroke-width="3"/>'
                s += f'<text x="{x0+97}" y="{y0+340}" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="22" fill="#ff8a8a">2035</text>'
                s += f'<text x="{x0+282}" y="{y0+340}" text-anchor="middle" font-family="KalamL" font-weight="700" font-size="22" fill="#8affc1">2025</text>'
            else:
                s += f'<g transform="translate({x0+10},{y0+10})"><svg width="360" height="340" overflow="hidden">' \
                     f'<rect width="360" height="340" fill="{rg([(0, accent, 0.25), (1, "#1a2140", 0)], 0.5, 0.4, 0.6)}"/></svg></g>'
                s += f'<g transform="translate({x0+10},{y0+10})">{crop(g, 0, cy + 18, 360, 340, 0.98)}</g>'
            s += label(x0 + 190, y0 + 400, hi, sub, size=30)
    return page(s)


if __name__ == "__main__":
    (HERE / "real1.html").write_text(sheet1())
    DEFS.clear()
    (HERE / "real2.html").write_text(sheet2())
    print("ok")
