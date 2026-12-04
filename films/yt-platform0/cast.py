"""PLATFORM 0 — flat 2D cel cartoon cast (Battery-1% look: thick dark outline, cel shade, big eyes, glows).
Every character is an SVG <g> built from named layers so it can be posed/animated later (HyperFrames + GSAP).
python3 cast.py  -> sheet1.html (full bodies) + sheet2.html (expressions); shot.mjs renders them to PNG.
"""
import itertools, math

_ids = itertools.count(1)
def uid(): return f"u{next(_ids)}"

OL = "#15121c"

def shaded(d, base, shade, dx=-14, dy=-10, sw=5, ol=None, extra="", tf=""):
    """fill with shade, overlay base shifted up-left, clipped -> cel shadow on the lower-right edge; outline on top."""
    ol = ol or OL
    i = uid()
    t = f' transform="{tf}"' if tf else ""
    return (f'<g{t}><clipPath id="{i}"><path d="{d}"/></clipPath>'
            f'<path d="{d}" fill="{shade}"/>'
            f'<g clip-path="url(#{i})"><path d="{d}" fill="{base}" transform="translate({dx},{dy})"/>{extra}</g>'
            f'<path d="{d}" fill="none" stroke="{ol}" stroke-width="{sw}" stroke-linejoin="round"/></g>')

def flat(d, fill, sw=4, ol=None, extra_attr=""):
    ol = ol or OL
    s = f' stroke="{ol}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if sw else ""
    return f'<path d="{d}" fill="{fill}"{s} {extra_attr}/>'

def line(d, w=4, col=None, op=1):
    return f'<path d="{d}" fill="none" stroke="{col or OL}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def tube(pts, w, col, shade=None, ol=None, smooth=True):
    ol = ol or OL
    if smooth and len(pts) == 3:
        (x0, y0), (x1, y1), (x2, y2) = pts
        d = f"M{x0},{y0} Q{x1},{y1} {x2},{y2}"
    else:
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    s = f'<path d="{d}" fill="none" stroke="{ol}" stroke-width="{w+10}" stroke-linecap="round" stroke-linejoin="round"/>'
    if shade:
        s += f'<path d="{d}" fill="none" stroke="{shade}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
        s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w*0.62}" stroke-linecap="round" stroke-linejoin="round" transform="translate({-w*0.17},0)"/>'
    else:
        s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return s

def hand(x, y, skin, shade, s=1, long=False, ol=None, rot=0):
    """hanging hand, fingers down. s = side (+1 right of screen)."""
    L = 40 if long else 27
    w = 9 if long else 10
    g = f'<g transform="translate({x},{y}) rotate({rot})">'
    for k, fx in enumerate((-13, -4.5, 4.5, 13)):
        ll = L - (4 if k in (0, 3) else 0)
        g += tube([(fx * 0.9, 8), (fx * 1.05, 8 + ll * 0.6), (fx * 1.1, 8 + ll)], w, skin, ol=ol, smooth=True)
    # thumb on the inner side
    g += tube([(-14 * s, -4), (-22 * s, 8), (-20 * s, 20)], 11, skin, ol=ol)
    g += shaded("M-18,-14 C-20,6 -14,16 0,16 C14,16 20,6 18,-14 Z", skin, shade, dx=-5, dy=-4, sw=4, ol=ol)
    return g + "</g>"

# ---------------------------------------------------------------- faces
def eye(s, skin, sc=1.0, iris=10, irisc="#4a2e1f", hl=True, lid=0.0, look=(0, 0), wet=False, blank=False, ol=None):
    ol = ol or OL
    i = uid()
    al = f"M{54*s},0 C{48*s},-21 {22*s},-23 {14*s},-3 C{22*s},12 {46*s},11 {54*s},0Z"
    sc *= 1.14
    g = f'<g transform="translate({34*s},-2) scale({sc}) translate({-34*s},2)">'
    g += f'<clipPath id="{i}"><path d="{al}"/></clipPath><path d="{al}" fill="#fbfbf7"/>'
    g += f'<g clip-path="url(#{i})">'
    if not blank:
        cx, cy = 34 * s + look[0], -2 + look[1]
        g += f'<circle cx="{cx}" cy="{cy}" r="{iris}" fill="{irisc}"/>'
        g += f'<circle cx="{cx}" cy="{cy}" r="{iris*0.5}" fill="#0d0b10"/>'
        if hl:
            g += f'<circle cx="{cx+3}" cy="{cy-4}" r="{max(2.4, iris*0.33)}" fill="#fff"/>'
    if lid > 0:
        g += f'<rect x="{min(10*s,58*s)}" y="-22" width="48" height="{24*lid}" fill="{skin}"/>'
        g += line(f"M{10*s},{-22+24*lid} L{58*s},{-22+24*lid}", 4.5, ol)
    g += "</g>"
    g += line(f"M{58*s},1 C{49*s},-23 {22*s},-26 {10*s},-4", 6, ol)
    g += line(f"M{57*s},-1 L{64*s},-7", 4, ol)
    if wet:
        g += line(f"M{50*s},6 C{38*s},12 {22*s},10 {14*s},3", 3.5, "#6ec6ff")
    else:
        g += line(f"M{44*s},9 C{36*s},11 {26*s},10 {22*s},7", 2, ol, 0.4)
    return g + "</g>"

def brow(s, inner, outer, col, w=9):
    return line(f"M{14*s},{inner} C{28*s},{inner-6} {46*s},{outer-6} {62*s},{outer}", w, col)

def mouth(kind):
    if kind == "neutral":
        return line("M-15,63 C-5,67 6,67 16,62", 4.5)
    if kind == "soft":
        return line("M-18,59 C-7,70 7,70 18,59", 4.5)
    if kind == "flat":
        return line("M-14,65 L14,65", 4.5)
    if kind == "open":
        i = uid()
        d = "M-15,56 C-15,44 15,44 15,56 C15,80 -15,80 -15,56Z"
        return (f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="#5c1d26"/>'
                f'<g clip-path="url(#{i})"><rect x="-16" y="43" width="32" height="7" fill="#fff"/>'
                f'<ellipse cx="0" cy="78" rx="12" ry="9" fill="#e07a8a"/></g>' + line(d, 4.5))
    if kind == "tremble":
        return line("M-20,68 L-12,62 L-5,67 L2,61 L9,67 L16,62 L21,67", 4.2)
    if kind == "relief":
        i = uid()
        d = "M-24,56 C-10,76 10,76 24,56 C10,62 -10,62 -24,56Z"
        return (f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="#fff"/>'
                f'<g clip-path="url(#{i})"><ellipse cx="0" cy="76" rx="12" ry="6" fill="#e07a8a"/></g>' + line(d, 4.5))
    if kind == "cold":
        return line("M-24,63 C-8,67 12,64 30,51", 4.5) + line("M29,51 L33,56", 3.5)
    if kind == "grin":
        i = uid()
        d = "M-30,54 C-14,86 14,86 30,54 Z"
        return (f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="#5c1d26"/>'
                f'<g clip-path="url(#{i})"><rect x="-32" y="52" width="64" height="9" fill="#fff"/>'
                f'<ellipse cx="2" cy="84" rx="15" ry="10" fill="#e07a8a"/></g>' + line(d, 4.5))
    if kind == "widegrin":
        i = uid()
        d = "M-52,48 C-26,90 26,90 52,48 C26,58 -26,58 -52,48Z"
        teeth = "".join(line(f"M{x},50 L{x},{80 - abs(x)*0.45}", 2.2) for x in range(-40, 44, 10))
        return (f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="#f4f1e6"/>'
                f'<g clip-path="url(#{i})">{teeth}</g>' + line(d, 4.5))
    return ""

EXPR = {
    # eye kw, brow (inner, outer), mouth, extras
    "neutral": (dict(), (-34, -36), "neutral", ()),
    "scared":  (dict(sc=1.22, iris=7), (-48, -36), "open", ("sweat",)),
    "cry":     (dict(sc=0.92, iris=9, lid=0.35, look=(0, 2), wet=True), (-46, -30), "tremble", ("tears",)),
    "relief":  (dict(sc=0.95, iris=10, lid=0.25), (-38, -38), "relief", ("blush",)),
    "cold":    (dict(sc=1.0, iris=11, irisc="#2a0c12", hl=False, lid=0.42), (-32, -38), "cold", ()),
    "grin":    (dict(sc=1.05, iris=10), (-40, -40), "grin", ("blush",)),
    "fakegrin": (dict(sc=1.15, iris=5, irisc="#111", hl=False), (-40, -40), "widegrin", ()),
    "warm":    (dict(sc=0.95, iris=10, lid=0.3), (-36, -36), "soft", ("blush",)),
    "blank":   (dict(sc=1.05, blank=True), (-34, -34), "flat", ()),
    "worried": (dict(sc=1.08, iris=9), (-44, -34), "neutral", ()),
}

def face(expr, skin, shade, browc, irisc="#4a2e1f", stubble=False, ol=None, glasses=None, bindi=False):
    ek, (bi, bo), mk, ex = EXPR[expr]
    ek = dict(ek)
    ek.setdefault("irisc", irisc)
    g = ""
    for s in (-1, 1):
        g += eye(s, skin, ol=ol, **ek)
        g += brow(s, bi, bo, browc)
    # nose
    g += f'<path d="M6,10 C12,24 14,32 4,36 C0,37 -4,35 -6,33" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>'
    g += f'<path d="M7,14 C12,24 13,30 6,34 Z" fill="{shade}" opacity="0.8"/>'
    g += mouth(mk)
    if stubble:
        for (x, y) in [(-48, 58), (-42, 70), (-34, 80), (-24, 88), (-12, 92), (2, 94), (16, 90), (28, 84), (38, 76), (46, 64), (-30, 66), (36, 62)]:
            g += f'<circle cx="{x}" cy="{y}" r="1.8" fill="{shade}" opacity="0.9"/>'
    if "blush" in ex:
        g += '<ellipse cx="-50" cy="30" rx="14" ry="7" fill="#ff7a8a" opacity="0.35"/><ellipse cx="50" cy="30" rx="14" ry="7" fill="#ff7a8a" opacity="0.35"/>'
    if "sweat" in ex:
        g += flat("M66,-46 C58,-30 60,-18 68,-18 C76,-18 78,-30 66,-46Z", "#6ec6ff", 3.5)
        g += '<ellipse cx="66" cy="-25" rx="2.5" ry="4" fill="#fff"/>'
    if "tears" in ex:
        for s in (-1, 1):
            g += f'<path d="M{30*s},8 C{34*s},30 {30*s},50 {36*s},70" fill="none" stroke="#6ec6ff" stroke-width="7" stroke-linecap="round" opacity="0.85"/>'
            g += f'<path d="M{31*s},12 C{34*s},28 {31*s},42 {34*s},54" fill="none" stroke="#e8f8ff" stroke-width="2" stroke-linecap="round"/>'
    if glasses:
        for s in (-1, 1):
            g += f'<circle cx="{34*s}" cy="-2" r="25" fill="#bfe3ff" fill-opacity="0.12" stroke="{glasses}" stroke-width="4"/>'
        g += line("M-9,-4 C-4,-8 4,-8 9,-4", 4, glasses)
    if bindi:
        g += '<circle cx="0" cy="-40" r="5" fill="#d61f3c" stroke="#7a0f1f" stroke-width="1.5"/>'
    return g

HEAD = "M-78,-40 C-82,-122 82,-122 78,-40 L76,20 C72,70 34,102 0,106 C-34,102 -72,70 -76,20 Z"

def head(cx, cy, P, expr, hair_back="", hair_front="", sc=1.0, void=False):
    ol = P.get("ol", OL)
    g = f'<g class="head" transform="translate({cx},{cy}) scale({sc})">'
    g += hair_back
    # neck
    nk, nkS = ("#0c0c12", "#06060a") if void else (P["skin"], P["skinS"])
    g += shaded("M-26,60 L-26,138 L26,138 L26,60 Z", nk, nkS, dx=-10, dy=0, sw=4.5, ol=ol)
    g += f'<path d="M-26,92 C-10,112 10,112 26,92 L26,70 L-26,70Z" fill="{nkS}"/>'
    # ears
    for s in (() if void else (-1, 1)):
        g += shaded(f"M{76*s},-12 C{96*s},-20 {100*s},20 {78*s},34 Z", P["skin"], P["skinS"], dx=-4 * s, dy=-3, sw=4.5, ol=ol)
    if void:
        g += shaded(HEAD, "#0c0c12", "#06060a", sw=5, ol=ol)
    else:
        g += shaded(HEAD, P["skin"], P["skinS"], dx=-16, dy=-10, sw=5, ol=ol)
        g += face(expr, P["skin"], P["skinS"], P.get("brow", P.get("hair", OL)), P.get("iris", "#4a2e1f"),
                  P.get("stubble", False), ol, P.get("glasses"), P.get("bindi", False))
    g += hair_front
    return g + "</g>"

# ---------------------------------------------------------------- hair styles (head-local)
def hair_rohan(P, wet=True):
    h, hs = P["hair"], P["hairS"]
    d = ("M-90,-26 C-104,-112 -44,-156 8,-146 C72,-140 106,-96 90,-18 L82,-52 L70,-78 L58,-50 L42,-82 L26,-54 L8,-86 "
         "L-10,-56 L-28,-84 L-44,-52 L-60,-76 L-74,-26 L-80,-54 Z")
    g = shaded(d, h, "#0b0a10", dx=-6, dy=-10, sw=5)
    g += line("M-40,-118 C-14,-134 24,-134 52,-116", 5, hs)
    g += line("M-62,-92 C-50,-104 -36,-110 -24,-112", 4, hs)
    # sideburns
    for s in (-1, 1):
        g += flat(f"M{76*s},-40 L{86*s},-36 L{82*s},4 L{76*s},-4 Z", h, 3.5)
    if wet:
        for x, l in ((-26, 14), (40, 16)):
            g += line(f"M{x},-56 C{x+3},{-56+l*0.5} {x-2},{-56+l*0.8} {x+1},{-56+l}", 3.2, h)
        g += '<ellipse cx="58" cy="-24" rx="3" ry="5" fill="#9fdcff" stroke="#15121c" stroke-width="2"/>'
    return "", g

def hair_vicky(P):
    cap, capS = P["cap"], P["capS"]
    back = ""
    g = ""
    # side tufts
    for s in (-1, 1):
        g += flat(f"M{70*s},-70 L{92*s},-48 L{80*s},-46 L{90*s},-24 L{76*s},-30 L{78*s},-6 L{70*s},-20 Z", P["hair"], 4)
    # backwards cap: dome + brim sticking back (seen as band behind) + snapback gap
    g += shaded("M-84,-56 C-92,-136 92,-136 84,-56 C40,-70 -40,-70 -84,-56 Z", cap, capS, dx=-8, dy=-10, sw=5)
    g += line("M0,-128 L0,-66", 3, capS)
    g += flat("M-30,-64 C-10,-58 10,-58 30,-64 L28,-54 C10,-48 -10,-48 -28,-54 Z", "#2a2140", 3.5)  # snap opening band
    g += flat("M84,-60 C108,-64 124,-56 122,-44 C104,-48 90,-46 82,-44 Z", capS, 4)  # brim peeking out sideways-back
    g += f'<circle cx="-40" cy="-100" r="11" fill="{P["accent"]}" stroke="{OL}" stroke-width="3"/>'
    g += line("M-40,-106 L-40,-94 M-46,-100 L-34,-100", 2.5, "#fff")
    return back, g

def hair_mummy(P):
    h = P["hair"]
    back = shaded("M28,-120 C70,-150 118,-120 108,-80 C100,-48 62,-50 48,-70 Z", h, "#0b0a10", dx=-6, dy=-6, sw=5)  # bun behind
    g = shaded("M-86,-20 C-98,-110 -40,-148 0,-140 C40,-148 98,-110 86,-20 C80,-56 64,-84 40,-96 C24,-100 8,-100 2,-96 "
               "C-4,-100 -24,-100 -40,-96 C-64,-84 -80,-56 -86,-20 Z", h, "#0b0a10", dx=-5, dy=-8, sw=5)
    g += line("M0,-140 L1,-98", 3.5, "#3a3550")  # centre parting
    g += line("M-24,-134 C-48,-122 -66,-100 -76,-66", 4.5, P["hairS"])  # grey streak
    g += line("M22,-132 C44,-124 60,-108 70,-84", 3.5, "#3a3550")
    return back, g

def hair_nisha(P):
    h = P["hair"]
    back = shaded("M60,-80 C130,-70 132,20 104,96 C96,40 86,0 62,-30 Z", h, "#0b0a10", dx=-6, dy=-6, sw=5)  # ponytail
    back += f'<circle cx="66" cy="-62" r="10" fill="{P["accent"]}" stroke="{OL}" stroke-width="3"/>'
    g = shaded("M-88,-10 C-104,-110 -30,-156 20,-140 C76,-132 100,-92 88,-30 C76,-70 40,-90 10,-86 "
               "C-10,-60 -40,-44 -70,-40 C-76,-30 -82,-18 -88,-10 Z", h, "#0b0a10", dx=-5, dy=-8, sw=5)
    g += line("M-30,-122 C0,-136 34,-132 56,-114", 4.5, P["hairS"])
    return back, g

def cap_tt():
    g = shaded("M-92,-70 C-90,-150 90,-150 92,-70 Z", "#191b24", "#0d0e14", dx=-6, dy=-8, sw=5)
    g += flat("M-104,-66 C-60,-50 60,-50 104,-66 C110,-56 104,-44 96,-42 C40,-28 -40,-28 -96,-42 C-104,-44 -110,-56 -104,-66 Z", "#0a0b10", 5)
    g += f'<rect x="-92" y="-82" width="184" height="12" fill="#b8892e" stroke="{OL}" stroke-width="3"/>'
    g += '<circle cx="0" cy="-104" r="13" fill="#d4a542" stroke="#15121c" stroke-width="3"/><path d="M-6,-104 L6,-104 M0,-110 L0,-98" stroke="#7a5512" stroke-width="3"/>'
    return g

# ---------------------------------------------------------------- full characters (feet at 0,0)
def ground_shadow(w=150):
    return f'<ellipse cx="0" cy="4" rx="{w}" ry="16" fill="#000" opacity="0.35"/>'

def sneaker(x, s, base, stripe, sole="#f4f1ea"):
    d = "M-26,-40 L20,-42 C40,-32 58,-16 56,0 L-30,0 C-38,-14 -36,-30 -26,-40 Z"
    g = f'<g transform="translate({x},0) scale({s},1)">'
    g += shaded(d, base, "#b9b4aa", dx=-6, dy=-4, sw=4.5)
    g += line("M-6,-30 C10,-28 26,-18 36,-6", 6, stripe)
    g += flat("M-32,-10 L56,-10 L56,0 L-30,0 Z", sole, 4)
    return g + "</g>"

def rohan(expr="neutral", P=None):
    P = P or ROHAN
    g = ground_shadow()
    # backpack peeking behind shoulders
    g += shaded("M-132,-540 C-140,-500 -140,-420 -128,-380 L128,-380 C140,-420 140,-500 132,-540 C80,-560 -80,-560 -132,-540 Z", P["bag"], P["bagS"])
    # legs
    for s in (-1, 1):
        g += tube([(44 * s, -320), (48 * s, -175), (46 * s, -40)], 64, P["jeans"], P["jeansS"])
    g += shaded("M-92,-345 L92,-345 L86,-262 C40,-250 -40,-250 -86,-262 Z", P["jeans"], P["jeansS"])
    g += line("M0,-300 L0,-262", 3, "#1c2440")
    for s in (-1, 1):
        g += sneaker(46 * s, s, P["shoe"], P["shoeStripe"])
    # torso: jacket
    jacket = ("M-46,-562 C-82,-558 -112,-546 -120,-514 L-124,-330 C-80,-316 80,-316 124,-330 L120,-514 "
              "C112,-546 82,-558 46,-562 Z")
    g += shaded(jacket, P["jacket"], P["jacketS"], dx=-20, dy=-6, sw=5.5)
    g += flat("M-42,-562 L0,-498 L42,-562 Z", P["tee"], 4)
    g += line("M-2,-500 L-2,-322", 4, P["jacketL"])
    g += line("M-2,-500 L-2,-322", 1.6, OL, 0.6)
    g += flat("M-62,-562 C-52,-594 52,-594 62,-562 C40,-548 -40,-548 -62,-562 Z", P["jacketS"], 4.5)  # hood roll
    # straps
    for s in (-1, 1):
        g += flat(f"M{62*s},-560 L{86*s},-556 L{78*s},-410 L{58*s},-410 Z", P["bag"], 4)
        g += f'<rect x="{min(56*s, 82*s)}" y="-470" width="26" height="12" rx="3" fill="#2b2b33" stroke="{OL}" stroke-width="3"/>'
    # pockets + water drops
    for s in (-1, 1):
        g += line(f"M{40*s},-400 L{78*s},-372", 4, P["jacketS"])
    for x, y in ((-90, -480), (100, -430), (-60, -360), (30, -520)):
        g += f'<path d="M{x},{y-8} C{x-5},{y} {x-4},{y+6} {x},{y+6} C{x+4},{y+6} {x+5},{y} {x},{y-8}Z" fill="#a8dcff" stroke="{OL}" stroke-width="2"/>'
    # arms
    for s in (-1, 1):
        g += tube([(104 * s, -522), (132 * s, -410), (124 * s, -300)], 50, P["jacket"], P["jacketS"])
        g += flat(f"M{(124-28)*s},-312 L{(124+28)*s},-312 L{(124+27)*s},-292 L{(124-27)*s},-292 Z", P["jacketS"], 4)
        g += hand(124 * s, -278, P["skin"], P["skinS"], s)
    hb, hf = hair_rohan(P)
    g += head(0, -668, P, expr, hb, hf)
    return g

def vicky(expr="grin", P=None, light=True):
    P = P or VICKY
    g = ground_shadow(140)
    for s in (-1, 1):
        g += tube([(40 * s, -315), (46 * s, -175), (44 * s, -46)], 68, P["pants"], P["pantsS"])
        g += flat(f"M{50*s},-230 L{82*s},-232 L{82*s},-180 L{50*s},-178 Z", P["pantsS"], 3.5)  # cargo pocket
    g += shaded("M-90,-340 L90,-340 L86,-262 C40,-250 -40,-250 -86,-262 Z", P["pants"], P["pantsS"])
    for s in (-1, 1):
        g += sneaker(44 * s, s * 1.08, "#f2f2ee", P["accent"], sole=P["accent"])
    hood = ("M-48,-560 C-86,-556 -116,-544 -122,-510 L-128,-318 C-80,-300 80,-300 128,-318 L122,-510 "
            "C116,-544 86,-556 48,-560 Z")
    g += shaded(hood, P["hoodie"], P["hoodieS"], dx=-20, dy=-6, sw=5.5)
    g += flat("M-70,-566 C-60,-604 60,-604 70,-566 C44,-546 -44,-546 -70,-566 Z", P["hoodieS"], 4.5)  # hood behind neck
    g += flat("M-70,-420 L70,-420 L80,-340 L-80,-340 Z", P["hoodieS"], 4)  # kangaroo pocket
    g += flat("M-128,-330 C-80,-312 80,-312 128,-330 L128,-312 C80,-296 -80,-296 -128,-312 Z", P["hoodieS"], 4)  # rib hem
    for s in (-1, 1):
        g += line(f"M{18*s},-552 L{22*s},-470", 4, "#f2f2ee")
        g += f'<rect x="{22*s-4}" y="-472" width="8" height="12" fill="{P["accent"]}" stroke="{OL}" stroke-width="2.5"/>'
    g += line("M-30,-548 C-10,-520 10,-520 30,-548", 3.5, "#e8c04a")  # chain
    # left arm down, right arm up holding a selfie stick
    g += tube([(-104, -520), (-132, -410), (-124, -300)], 52, P["hoodie"], P["hoodieS"])
    g += hand(-124, -278, P["skin"], P["skinS"], -1)
    g += tube([(106, -520), (176, -470), (196, -560)], 52, P["hoodie"], P["hoodieS"], smooth=False)
    stick_top = (238, -900)
    g += line(f"M196,-580 L{stick_top[0]},{stick_top[1]}", 9, "#2b2b33")
    g += line(f"M196,-580 L{stick_top[0]},{stick_top[1]}", 3, "#5a5a66")
    cx, cy = stick_top[0], stick_top[1] - 40
    if light:
        g += f'<circle cx="{cx}" cy="{cy}" r="78" fill="url(#ringglow)"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{OL}" stroke-width="22"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{"#fffbe6" if light else "#4a4a55"}" stroke-width="13"/>'
    g += f'<rect x="{cx-17}" y="{cy-30}" width="34" height="60" rx="7" fill="#20202a" stroke="{OL}" stroke-width="4"/>'
    g += f'<rect x="{cx-12}" y="{cy-24}" width="24" height="46" rx="4" fill="{"#7ed957" if light else "#1a1a22"}"/>'
    g += f'<circle cx="{cx+6}" cy="{cy-18}" r="3" fill="#ff3b3b"/>'
    g += hand(194, -588, P["skin"], P["skinS"], 1, rot=180)
    hb, hf = hair_vicky(P)
    g += head(0, -668, P, expr, hb, hf, sc=0.97)
    g += f'<circle cx="-82" cy="-642" r="5" fill="#e8c04a" stroke="{OL}" stroke-width="2"/>'  # stud
    return g

def tt(P=None):
    P = P or TT
    lift = -46
    g = '<ellipse cx="0" cy="6" rx="120" ry="18" fill="#6a8fb8" opacity="0.45" stroke="#9cc4ec" stroke-width="3"/>'  # puddle
    g += '<path d="M-60,6 C-30,0 30,0 60,6" fill="none" stroke="#cfe6ff" stroke-width="2" opacity="0.7"/>'
    g += f'<g transform="translate(0,{lift})">'
    for s in (-1, 1):
        g += tube([(34 * s, -200), (36 * s, -110), (34 * s, -40)], 44, "#1b1d26", "#101118")
        g += shaded(f"M{(34-22)*s},-44 L{(34+30)*s},-44 C{(34+46)*s},-34 {(34+48)*s},-10 {(34+44)*s},0 L{(34-24)*s},0 Z",
                    "#0f1016", "#08080c", sw=4.5)
    coat = ("M-60,-760 C-110,-756 -140,-736 -146,-700 L-160,-170 C-90,-150 90,-150 160,-170 L146,-700 "
            "C140,-736 110,-756 60,-760 Z")
    g += shaded(coat, P["coat"], P["coatS"], dx=-24, dy=-6, sw=6)
    g += line("M0,-700 L0,-160", 4, "#0b0c10")
    for y in (-660, -590, -520, -450, -380):
        g += f'<circle cx="-22" cy="{y}" r="8" fill="#d4a542" stroke="{OL}" stroke-width="3"/>'
    g += flat("M-60,-760 L-6,-660 L-40,-640 L-86,-740 Z", P["coatS"], 4.5)  # lapels
    g += flat("M60,-760 L6,-660 L40,-640 L86,-740 Z", P["coatS"], 4.5)
    g += f'<rect x="-150" y="-430" width="300" height="20" fill="#0b0c10" stroke="{OL}" stroke-width="3"/>'  # belt
    g += f'<rect x="-14" y="-434" width="28" height="28" fill="none" stroke="#d4a542" stroke-width="4"/>'
    # arms: long
    g += tube([(-128, -720), (-168, -560), (-160, -400)], 54, P["coat"], P["coatS"])
    g += hand(-160, -376, P["skin"], P["skinS"], -1, long=True)
    g += tube([(128, -720), (176, -580), (196, -470)], 54, P["coat"], P["coatS"])
    g += hand(198, -446, P["skin"], P["skinS"], 1, long=True, rot=-10)
    # lantern hanging from the right hand
    lx, ly = 206, -330
    g += line(f"M200,-410 L{lx},{ly-56}", 3, "#2b2b33")
    g += f'<circle cx="{lx}" cy="{ly}" r="120" fill="url(#lantern)"/>'
    g += f'<path d="M{lx-24},{ly-56} L{lx+24},{ly-56} L{lx+30},{ly-44} L{lx-30},{ly-44}Z" fill="#2b2b33" stroke="{OL}" stroke-width="3.5"/>'
    g += f'<rect x="{lx-26}" y="{ly-44}" width="52" height="76" rx="8" fill="#ffd24a" stroke="{OL}" stroke-width="4"/>'
    g += f'<path d="M{lx},{ly-28} C{lx-10},{ly-8} {lx-6},{ly+10} {lx},{ly+12} C{lx+6},{ly+10} {lx+10},{ly-8} {lx},{ly-28}Z" fill="#ff7a1a"/>'
    for x in (-10, 10):
        g += line(f"M{lx+x},{ly-44} L{lx+x},{ly+32}", 3, "#8a6a1a")
    g += f'<rect x="{lx-30}" y="{ly+30}" width="60" height="10" rx="3" fill="#2b2b33" stroke="{OL}" stroke-width="3"/>'
    # head: small, void face, cap
    g += head(0, -870, P, "neutral", "", cap_tt(), sc=0.86, void=True)
    g += "</g>"
    return g

def mummy(expr="warm", P=None, bench=False):
    P = P or MUMMY
    g = ground_shadow(130)
    for s in (-1, 1):
        g += f'<path d="M{30*s-22},-6 L{30*s+28},-6 L{30*s+30},2 L{30*s-24},2Z" fill="#7a3a1c" stroke="{OL}" stroke-width="3"/>'
    saree = ("M-44,-556 C-88,-548 -108,-528 -110,-498 L-114,-330 C-120,-200 -126,-80 -122,-8 L122,-8 C126,-80 "
             "120,-200 112,-330 L108,-498 C106,-528 88,-548 44,-556 Z")
    g += shaded(saree, P["saree"], P["sareeS"], dx=-20, dy=-6, sw=5.5)
    g += flat("M-122,-8 L122,-8 L124,-48 C40,-40 -40,-40 -124,-48 Z", P["border"], 4)
    g += line("M-124,-50 C-40,-42 40,-42 124,-50", 4, "#e8c04a")
    for x in range(-100, 110, 28):  # little motifs
        g += f'<circle cx="{x}" cy="-150" r="4" fill="#e8c04a" opacity="0.8"/><circle cx="{x+14}" cy="-240" r="4" fill="#e8c04a" opacity="0.8"/>'
    g += line("M-30,-300 C-20,-200 -24,-120 -18,-50", 4, P["sareeS"])  # pleats
    g += line("M0,-300 C6,-200 4,-120 8,-50", 4, P["sareeS"])
    # pallu across the chest
    g += shaded("M-96,-540 C-40,-540 60,-470 112,-330 L80,-320 C30,-430 -40,-500 -100,-500 Z", P["border"], P["borderS"], sw=4.5)
    g += line("M-96,-532 C-40,-532 58,-462 104,-334", 3, "#e8c04a")
    # shawl over both shoulders
    shawl = "M-50,-566 C-100,-560 -128,-536 -134,-500 L-140,-420 L-96,-430 L-80,-500 C-40,-520 40,-520 80,-500 L96,-430 L140,-420 L134,-500 C128,-536 100,-560 50,-566 Z"
    g += shaded(shawl, P["shawl"], P["shawlS"], dx=-12, dy=-6, sw=5)
    for x in range(-130, 140, 14):
        if abs(x) > 90:
            g += line(f"M{x},-424 L{x+2},-408", 3, P["shawlS"])
    for s in (-1, 1):
        g += tube([(100 * s, -520), (122 * s, -420), (112 * s, -320)], 46, P["shawl"], P["shawlS"])
        g += f'<rect x="{112*s-20}" y="-318" width="40" height="8" rx="3" fill="#e8c04a" stroke="{OL}" stroke-width="2.5"/>'
        g += f'<rect x="{112*s-20}" y="-308" width="40" height="8" rx="3" fill="#d61f3c" stroke="{OL}" stroke-width="2.5"/>'
        g += hand(112 * s, -290, P["skin"], P["skinS"], s)
    hb, hf = hair_mummy(P)
    g += head(0, -664, P, expr, hb, hf, sc=0.95)
    return g

def nisha(expr="worried", P=None):
    P = P or NISHA
    g = ground_shadow(130)
    for s in (-1, 1):
        g += tube([(36 * s, -300), (40 * s, -170), (38 * s, -70)], 56, P["jeans"], P["jeansS"])
        g += shaded(f"M{(38-30)*s},-120 L{(38+30)*s},-120 L{(38+32)*s},-40 C{(38+52)*s},-30 {(38+54)*s},-6 {(38+50)*s},0 L{(38-32)*s},0 Z",
                    P["boots"], P["bootsS"], sw=4.5)
    coat = ("M-44,-556 C-82,-552 -108,-540 -114,-508 L-130,-250 C-80,-236 80,-236 130,-250 L114,-508 "
            "C108,-540 82,-552 44,-556 Z")
    g += shaded(coat, P["coat"], P["coatS"], dx=-20, dy=-6, sw=5.5)
    g += flat("M-66,-560 C-56,-600 56,-600 66,-560 C42,-544 -42,-544 -66,-560 Z", P["coatS"], 4.5)
    g += line("M0,-548 L0,-246", 4, P["coatS"])
    for y in (-500, -430, -360, -290):
        g += f'<rect x="-10" y="{y}" width="20" height="8" rx="4" fill="#5a3a1a" stroke="{OL}" stroke-width="2.5"/>'
    for s in (-1, 1):
        g += line(f"M{56*s},-340 L{92*s},-330", 4, P["coatS"])
    # backpack straps (pink)
    for s in (-1, 1):
        g += flat(f"M{52*s},-556 L{74*s},-552 L{68*s},-420 L{50*s},-420 Z", P["bag"], 4)
    # earphone wires
    g += line("M-74,-640 C-70,-580 -40,-540 -20,-460 C-10,-420 0,-400 6,-380", 2.5, "#f4f4f4")
    g += line("M74,-640 C70,-590 40,-540 -14,-470", 2.5, "#f4f4f4")
    for s in (-1, 1):
        g += tube([(98 * s, -520), (122 * s, -410), (114 * s, -300)], 46, P["coat"], P["coatS"])
        g += hand(114 * s, -280, P["skin"], P["skinS"], s)
    hb, hf = hair_nisha(P)
    g += head(0, -664, P, expr, hb, hf, sc=0.93)
    for s in (-1, 1):
        g += f'<circle cx="{74*s*0.93}" cy="{-664+4}" r="7" fill="#f4f4f4" stroke="{OL}" stroke-width="2.5"/>'
    return g

def nakalchi():
    S = dict(skin="#171c2e", skinS="#10131f", hair="#0c0e18", hairS="#202842", brow="#0c0e18", ol="#2e3a60")
    g = '<ellipse cx="0" cy="4" rx="120" ry="14" fill="#000" opacity="0.5"/>'
    body = ("M-40,-560 C-90,-556 -118,-536 -122,-500 L-134,-40 C-136,-20 -120,0 -100,0 L100,0 C120,0 136,-20 134,-40 "
            "L122,-500 C118,-536 90,-556 40,-560 Z")
    g += shaded(body, "#161a2b", "#0f1220", dx=-16, dy=-6, sw=4, ol="#2e3a60")
    for s in (-1, 1):  # too-long arms
        g += tube([(104 * s, -520), (150 * s, -330), (140 * s, -130)], 40, "#161a2b", "#0f1220", ol="#2e3a60")
        g += hand(140 * s, -110, "#161a2b", "#0f1220", s, long=True, ol="#2e3a60")
    g += f'<g transform="translate(0,-664) rotate(-8)">'
    g += shaded(HEAD, "#161a2b", "#0f1220", sw=4, ol="#2e3a60")
    g += shaded("M-86,-20 C-98,-110 -40,-148 0,-142 C40,-148 98,-110 86,-20 C70,-70 40,-90 0,-90 C-40,-90 -70,-70 -86,-20Z",
                "#0c0e18", "#07080e", sw=4, ol="#2e3a60")
    for s in (-1, 1):
        g += f'<ellipse cx="{30*s}" cy="0" rx="9" ry="6" fill="#f4f6ff"/><ellipse cx="{30*s}" cy="0" rx="18" ry="12" fill="#cfd8ff" opacity="0.18"/>'
    g += "</g>"
    return g

def bruno(mood="happy"):
    C, CS, W = "#c98a4b", "#9c6532", "#f3e6d2"
    g = '<ellipse cx="0" cy="4" rx="130" ry="14" fill="#000" opacity="0.35"/>'
    tail = "M110,-150 C170,-200 170,-270 130,-280 C120,-250 130,-210 100,-180 Z" if mood == "happy" else "M110,-140 C150,-120 170,-90 176,-60 C160,-80 130,-100 104,-120 Z"
    g += shaded(tail, C, CS, sw=4.5)
    for x in (-70, 80):
        g += tube([(x, -120), (x + 4, -60), (x + 2, -16)], 30, C, CS)
        g += flat(f"M{x-18},-18 L{x+22},-18 L{x+24},0 L{x-20},0 Z", W, 4)
    g += shaded("M-120,-190 C-120,-250 120,-250 130,-180 C136,-120 100,-100 0,-100 C-100,-100 -126,-130 -120,-190 Z", C, CS, sw=5)
    if mood == "growl":
        for x in range(-60, 100, 16):
            g += line(f"M{x},-238 L{x+6},-262", 4, CS)
    for x in (-50, 50):
        g += tube([(x, -120), (x + 2, -60), (x, -16)], 30, C, CS)
        g += flat(f"M{x-18},-18 L{x+22},-18 L{x+24},0 L{x-20},0 Z", W, 4)
    g += flat("M-130,-200 C-120,-150 -100,-130 -80,-124 C-90,-170 -100,-200 -130,-200Z", W, 4)  # chest
    g += '<g transform="translate(-150,-250)">'
    for s in (-1, 1):  # ears
        ear = f"M{30*s},-40 L{50*s},-104 L{66*s},-34 Z" if mood == "happy" else f"M{30*s},-40 L{70*s},-80 L{66*s},-30 Z"
        g += shaded(ear, C, CS, sw=4.5)
        g += flat(f"M{36*s},-44 L{50*s},-88 L{60*s},-40 Z", "#e7a890", 0)
    g += shaded("M-64,-10 C-70,-70 70,-70 64,-10 C60,30 30,50 0,50 C-30,50 -60,30 -64,-10 Z", C, CS, sw=5)
    g += shaded("M-74,10 C-90,10 -96,40 -80,56 C-60,66 -30,60 -20,40 C-30,20 -50,10 -74,10 Z", W, "#d8c8b0", sw=4.5)  # snout
    g += '<ellipse cx="-88" cy="22" rx="11" ry="8" fill="#1b1416"/>'
    for x in (-24, 24):
        if mood == "happy":
            g += f'<circle cx="{x}" cy="-10" r="8" fill="#1b1416"/><circle cx="{x+2}" cy="-13" r="2.6" fill="#fff"/>'
        else:
            g += f'<circle cx="{x}" cy="-8" r="7" fill="#1b1416"/>' + line(f"M{x-12},{-22 + (6 if x < 0 else -6)} L{x+12},{-22 - (6 if x < 0 else -6)}", 4)
    if mood == "happy":
        g += flat("M-66,52 C-62,80 -44,84 -40,56 Z", "#ff7a8a", 3.5)
    else:
        g += flat("M-84,50 L-40,50 L-44,62 L-80,62 Z", "#fff", 3)
        for x in (-78, -66, -54):
            g += line(f"M{x},50 L{x+3},58", 2)
    g += "</g>"
    g += flat("M-104,-190 C-80,-170 -60,-180 -50,-200 L-58,-212 C-70,-196 -86,-190 -100,-204 Z", "#d61f3c", 3.5)  # collar
    g += '<circle cx="-78" cy="-184" r="7" fill="#e8c04a" stroke="#15121c" stroke-width="2.5"/>'
    return g

# ---------------------------------------------------------------- palettes
ROHAN = dict(skin="#c98a5e", skinS="#a46a43", hair="#1d1b27", hairS="#3d4262", brow="#1d1b27", stubble=True,
             jacket="#1f6f7d", jacketS="#155260", jacketL="#2f93a3", tee="#9b2f3e", bag="#e2a63a", bagS="#b98022",
             jeans="#35487a", jeansS="#263561", shoe="#f1eee6", shoeStripe="#e0473c", iris="#4a2e1f")
VICKY = dict(skin="#d9a074", skinS="#b47e55", hair="#2a1d14", hairS="#4a3426", brow="#2a1d14", cap="#7ed957", capS="#55b03a",
             accent="#c33cf0", hoodie="#7b4bd1", hoodieS="#5c34a9", pants="#a8966a", pantsS="#857551", iris="#3a2518")
TT = dict(skin="#8d8f99", skinS="#6c6e78", coat="#22252f", coatS="#15171f", hair="#111")
MUMMY = dict(skin="#c68655", skinS="#a2683f", hair="#1c1a24", hairS="#9a98a8", brow="#2b2530", saree="#2f9a72", sareeS="#21775a",
             border="#a1253d", borderS="#7c1a2e", shawl="#e0a63c", shawlS="#b98426", glasses="#5a3a24", bindi=True, iris="#3a2518")
MUMMY_BENCH = dict(MUMMY, skin="#8b8fa6", skinS="#6d7088", saree="#3e5a66", sareeS="#2c434e", border="#4a3a4e", borderS="#382c3c",
                   shawl="#8c8466", shawlS="#6c6650", hair="#14141c", hairS="#56566a", bindi=False)
VICKY_FAKE = dict(VICKY, skin="#b9a08c", skinS="#98806c")
ROHAN_COLD = dict(ROHAN)
NISHA = dict(skin="#d39a6c", skinS="#ae7b52", hair="#24180f", hairS="#4b3424", brow="#24180f", accent="#ff5d8f",
             coat="#f2c230", coatS="#c99a1a", jeans="#3a4f86", jeansS="#2a3b68", boots="#d93a3a", bootsS="#a82a2a",
             bag="#ff7fae", iris="#3a2518")

DEFS = """
<defs>
 <radialGradient id="ringglow"><stop offset="0" stop-color="#fffbe0" stop-opacity="0.95"/><stop offset="0.6" stop-color="#fff2a8" stop-opacity="0.35"/><stop offset="1" stop-color="#fff2a8" stop-opacity="0"/></radialGradient>
 <radialGradient id="lantern"><stop offset="0" stop-color="#ffd24a" stop-opacity="0.75"/><stop offset="0.5" stop-color="#ff9a1a" stop-opacity="0.22"/><stop offset="1" stop-color="#ff9a1a" stop-opacity="0"/></radialGradient>
 <radialGradient id="spot"><stop offset="0" stop-color="#fff" stop-opacity="0.16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
</defs>"""

FONT = """
@font-face{font-family:Kalam;font-weight:700;src:url(fonts/kalam-devanagari-700-normal.woff2)}
@font-face{font-family:KalamL;font-weight:700;src:url(fonts/kalam-latin-700-normal.woff2)}
@font-face{font-family:Kalam;font-weight:400;src:url(fonts/kalam-devanagari-400-normal.woff2)}
@font-face{font-family:KalamL;font-weight:400;src:url(fonts/kalam-latin-400-normal.woff2)}
html,body{margin:0;background:#11152a}
"""

def glow(x, y, r, col, op=0.35):
    i = uid()
    return (f'<radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.25}" fill="url(#{i})"/>')

def label(x, y, hi, en, col="#f4efe3", sub=None, size=38):
    s = f'<text x="{x}" y="{y}" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="{size}" fill="{col}">{hi}</text>'
    s += f'<text x="{x}" y="{y+30}" text-anchor="middle" font-family="KalamL,Kalam" font-weight="400" font-size="22" fill="#aab3d6">{en}</text>'
    if sub:
        s += f'<text x="{x}" y="{y+56}" text-anchor="middle" font-family="KalamL,Kalam" font-weight="400" font-size="19" fill="#7f89b3">{sub}</text>'
    return s

def page(svg, w=1920, h=1080):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}</style></head><body>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{svg}</svg></body></html>')

def bg(w=1920, h=1080, title=""):
    s = f'<rect width="{w}" height="{h}" fill="#141a30"/>'
    for x in range(0, w, 60):
        s += f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="#1b2240" stroke-width="1"/>'
    for y in range(0, h, 60):
        s += f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="#1b2240" stroke-width="1"/>'
    if title:
        s += f'<text x="48" y="70" font-family="KalamL,Kalam" font-weight="700" font-size="44" fill="#ffd24a">{title}</text>'
        s += '<text x="1872" y="70" text-anchor="end" font-family="KalamL,Kalam" font-weight="400" font-size="24" fill="#7f89b3">Panna Palat · YouTube Long #1</text>'
    return s

def sheet1():
    s = bg(title="PLATFORM 0 · किरदार")
    floor = 900
    items = [
        (170, 0.7, rohan("neutral"), "#2fb3c4", "रोहन", "Rohan, 25", "हीरो · भीगी जैकेट, बैग"),
        (430, 0.7, vicky("grin"), "#b07cff", "विकी", "Vicky, 22", "व्लॉगर · रिंग-लाइट"),
        (745, 0.6, tt(), "#ffb02e", "TT", "चेहरा कभी नहीं दिखेगा", "पैर ज़मीन से 2 इंच ऊपर"),
        (1040, 0.7, mummy("warm"), "#ff9a5a", "मम्मी", "Mummy", "शॉल, चश्मा, बिंदी"),
        (1290, 0.7, nisha("worried"), "#ffd24a", "निशा", "Nisha (end loop)", "पीला रेनकोट, ईयरफ़ोन"),
        (1530, 0.7, nakalchi(), "#7c8cff", "नकलची", "The Mimics", "बेंच वाली परछाइयाँ"),
        (1790, 0.62, bruno("happy"), "#ffb27a", "ब्रूनो", "Bruno (dog)", "रोहन को पहचानता है"),
    ]
    for x, sc, g, col, hi, en, sub in items:
        s += glow(x, floor - 280, 230, col, 0.22)
        s += f'<g transform="translate({x},{floor}) scale({sc})">{g}</g>'
        s += label(x, floor + 60, hi, en, sub=sub, size=34)
    return page(s)

def bust(g, sc=1.0, cy=-668, w=300, h=320):
    # crop a character around the head
    return f'<svg x="0" y="0" width="{w}" height="{h}" viewBox="{-w/2/sc} {cy-h*0.52/sc} {w/sc} {h/sc}" overflow="hidden">{g}</svg>'

def sheet2():
    s = bg(title="PLATFORM 0 · चेहरे और दो रूप")
    rows = [
        [(rohan("scared"), "डरा हुआ", "TT / ट्रेन"), (rohan("cry"), "आँसू रोकता", "मम्मी की आवाज़"),
         (rohan("relief"), "राहत", "सुबह, देहरादून"), (rohan("cold", ROHAN_COLD), "नकलची रोहन", "ठंडी मुस्कान · आँख में चमक नहीं")],
        [(vicky("grin"), "विकी", "कंटेंट मिल गया!"), (vicky("fakegrin", VICKY_FAKE, light=False), "नकली विकी", "लाइट बंद · बहुत चौड़ी मुस्कान"),
         (mummy("warm"), "मम्मी (घर)", "गर्म, असली"), (mummy("blank", MUMMY_BENCH), "बेंच वाली मम्मी", "होंठ नहीं हिलते")],
    ]
    cols = [140, 590, 1040, 1490]
    for r, row in enumerate(rows):
        y0 = 120 + r * 470
        for c, (g, hi, sub) in enumerate(row):
            x0 = cols[c]
            accent = ["#2fb3c4", "#2fb3c4", "#2fb3c4", "#ff3b5c", "#b07cff", "#ff3b5c", "#ff9a5a", "#ff3b5c"][r * 4 + c]
            s += f'<rect x="{x0}" y="{y0}" width="380" height="360" rx="22" fill="#1b2340" stroke="{accent}" stroke-width="4"/>'
            s += f'<g transform="translate({x0+10},{y0+10})">{bust(g, sc=0.92 if r == 0 else 0.86, w=360, h=340)}</g>'
            s += label(x0 + 190, y0 + 400, hi, sub, size=32)
    return page(s)

if __name__ == "__main__":
    import pathlib
    here = pathlib.Path(__file__).parent
    (here / "sheet1.html").write_text(sheet1())
    (here / "sheet2.html").write_text(sheet2())
    print("ok")
