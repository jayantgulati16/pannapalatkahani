"""Posable full-body Raghav (semi-real look) for Part 2 v2 (Jayant: "apne hatho seh helmet utarna, puri body dekhna,
legs bhagte hue dekhe"). Front view; arms/legs by 2-bone IK; body-local coords like real.py (feet at 0, up = negative),
drawn inside scale(0.88,1) like the sheet characters; head via real.head().
pose = dict(wl=(x,y), wr=(x,y)   wrist targets (None = hanging),  al=(x,y), ar=(x,y) ankle targets (None = standing),
            lift_l / lift_r = 0..1 running knee lift toward camera, bob = y offset, sway = x offset, lean = deg, cups=bool,
            fist=bool, hand_rot_l/r = override deg)"""
import math
import real as R

SH = {"l": (170, -1340), "r": (-170, -1340)}     # "l" = his left = screen right
HIP = {"l": (62, -900), "r": (-62, -900)}
UA, FA = 270, 255
TH, SHN = 440, 420


def ik(p, t, a, b, bend):
    dx, dy = t[0] - p[0], t[1] - p[1]
    d = max(1e-3, min(a + b - 1, math.hypot(dx, dy)))
    base = math.atan2(dy, dx)
    c = max(-1.0, min(1.0, (a * a + d * d - b * b) / (2 * a * d)))
    ang = base + bend * math.acos(c)
    return (p[0] + a * math.cos(ang), p[1] + a * math.sin(ang))


def seg(p, q, w0, w1, fill, sw=2.4):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return R.P_(R.limb(p, m, q, w0, w1), fill, R.OLC, sw)


def arm(side, wrist, S, sleeve, sleeve_dark, bare_forearm=False, scar=False, hand_rot=None, fist=False, cuff=True, edown=False):
    s = 1 if side == "l" else -1
    sh = SH[side]
    if wrist is None:
        wrist = (232 * s, -830)
    c1, c2 = ik(sh, wrist, UA, FA, 1), ik(sh, wrist, UA, FA, -1)
    sc_ = lambda e: s * e[0] * 1.0 + e[1] * (0.4 if (wrist[1] > sh[1] + 250 and not edown) else 1.6)
    el = c1 if sc_(c1) >= sc_(c2) else c2                              # elbows outward, and down when the hands are up
    if edown:   # running: elbow swings front/back -> in front view it sits between shoulder and wrist (foreshortened)
        el = (sh[0] + (wrist[0] - sh[0]) * 0.45 + 28 * s, sh[1] + (wrist[1] - sh[1]) * 0.62)
    g = seg(sh, el, 92, 84, R.lg(sleeve))
    if bare_forearm:
        g += R.P_(R.limb(el, ((el[0] + wrist[0]) / 2, (el[1] + wrist[1]) / 2), wrist, 64, 52), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
        cx, cy = el
        g += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="50" ry="30" fill="{sleeve_dark}" stroke="{R.OLC}" stroke-width="2.4"/>'
        if scar:
            mx, my = el[0] + (wrist[0] - el[0]) * 0.45, el[1] + (wrist[1] - el[1]) * 0.45
            g += R.scar(mx, my, 0.85)
    else:
        g += seg(el, wrist, 84, 74, R.lg(sleeve))
        if cuff:
            ux, uy = wrist[0] - el[0], wrist[1] - el[1]
            n = math.hypot(ux, uy) or 1
            cx, cy = wrist[0] - ux / n * 14, wrist[1] - uy / n * 14
            g += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="38" ry="16" fill="{sleeve_dark}" stroke="{R.OLC}" stroke-width="2" transform="rotate({math.degrees(math.atan2(uy, ux)) - 90:.0f},{cx:.0f},{cy:.0f})"/>'
    rot = hand_rot if hand_rot is not None else math.degrees(math.atan2(wrist[1] - el[1], wrist[0] - el[0])) - 90
    if fist:
        g += f'<g transform="translate({wrist[0]:.0f},{wrist[1]:.0f}) rotate({rot:.0f})"><ellipse cx="0" cy="34" rx="30" ry="36" fill="{R.lg(S["skin"], S["skinL"], S["skinS"])}" stroke="{R.OLC}" stroke-width="2.4"/>' \
             + R.L_("M-18,46 C-6,52 8,52 20,44", S["skinS"], 2, 0.8) + "</g>"
    else:
        g += R.hand(wrist[0], wrist[1], S, s, rot=rot)
    return g, el


def leg(side, ankle, lift, pants, shoe_col, boot, stripe=None):
    s = 1 if side == "l" else -1
    hip = HIP[side]
    if lift > 0.02:          # running toward camera: knee up (thigh foreshortened), shin hangs, foot off the ground
        k = (hip[0] * 1.06, hip[1] + TH * (1 - 0.32 * lift))
        a = (k[0] * 1.0, k[1] + SHN * (1 - 0.12 * lift))
        w = 1 + 0.12 * lift
    else:
        a = ankle if ankle else (64 * s, -60)
        if math.hypot(a[0] - hip[0], a[1] - hip[1]) > 0.965 * (TH + SHN):
            k = (hip[0] + (a[0] - hip[0]) * TH / (TH + SHN) + 4 * s, hip[1] + (a[1] - hip[1]) * TH / (TH + SHN))   # straight leg
        else:
            c1, c2 = ik(hip, a, TH, SHN, 1), ik(hip, a, TH, SHN, -1)
            k = c1 if s * c1[0] >= s * c2[0] else c2                     # knees outward
        w = 1.0
    g = seg(hip, k, 128 * w, 104 * w, R.lg(pants))
    g += seg(k, a, 104 * w, 84 * w, R.lg(pants))
    sc = 1.0 + 0.18 * lift
    g += f'<g transform="translate({a[0]:.0f},{a[1] + 60*sc:.0f}) scale({sc:.3f})">' + R.shoe(0, s, shoe_col, stripe=stripe, boot=boot) + "</g>"
    return g


def raghav(kind, ex, pose=None, helmet=None):
    """kind '35' (2035 sweater, scar) or '25' (2025 jacket). helmet: None or dict(y=lift, x=dx) to draw the Kshan-Setu helmet."""
    p = dict(pose or {})
    S = R.R35 if kind == "35" else R.R25
    bob, sway, lean = p.get("bob", 0), p.get("sway", 0), p.get("lean", 0)
    g = R.shadow()
    # legs
    if kind == "35":
        pants, shoe_col, boot, stripe = S["pants"], S["boot"], True, None
    else:
        pants, shoe_col, boot, stripe = S["jeans"], S["shoe"], False, S["stripe"]
    legs = ""
    for side in ("r", "l"):
        legs += leg(side, p.get("a" + side), p.get("lift_" + side, 0), pants, shoe_col, boot, stripe)
    body = f'<g transform="translate({sway:.1f},{bob:.1f}) rotate({lean:.2f},0,-900)">'
    body += R.P_("M-128,-930 L128,-930 L122,-860 C60,-840 -60,-840 -122,-860 Z", R.lg(pants), R.OLC, 2.5)
    # torso
    if kind == "35":
        tor = ("M-74,-1390 C-140,-1384 -200,-1366 -212,-1320 L-200,-1100 C-196,-1000 -186,-920 -176,-860 "
               "C-60,-836 60,-836 176,-860 C186,-920 196,-1000 200,-1100 L212,-1320 C200,-1366 140,-1384 74,-1390 Z")
        body += R.P_(tor, R.lg(S["sweater"]), R.OLC, 3)
        tc = R.clip(tor)
        body += f'<g {tc}>'
        for x in (-120, -50, 50, 120):
            for y in range(-1320, -900, 34):
                body += R.L_(f"M{x-12},{y} C{x},{y+14} {x},{y+14} {x+12},{y+28}", S["knit"], 4, 0.55)
                body += R.L_(f"M{x+12},{y} C{x},{y+14} {x},{y+14} {x-12},{y+28}", R.mix(S["sweater"], "#000000", 0.35), 4, 0.55)
        for x in range(-180, 190, 16):
            body += R.L_(f"M{x},-912 L{x},-850", R.mix(S["sweater"], "#000000", 0.3), 3, 0.6)
        body += "</g>"
        body += R.P_("M-96,-1400 C-80,-1460 80,-1460 96,-1400 C60,-1360 -60,-1360 -96,-1400 Z", R.lg(S["muffler"]), R.OLC, 2.5)
        body += R.P_("M20,-1390 L82,-1384 L74,-1120 L28,-1126 Z", R.lg(S["muffler"]), R.OLC, 2.5)
        sleeve, sdark = S["sweater"], S["knit"]
    else:
        body += R.P_("M-70,-1390 L70,-1390 L64,-900 L-64,-900 Z", R.lg(S["hoodie"]), R.OLC, 2.5)
        body += R.P_("M-60,-1010 L60,-1010 L66,-930 L-66,-930 Z", R.mix(S["hoodie"], "#000000", 0.18), R.OLC, 2)
        for s in (-1, 1):
            body += R.L_(f"M{18*s},-1380 L{22*s},-1240", "#f6f2e8", 3)
            d = (f"M{70*s},-1392 C{140*s},-1386 {196*s},-1368 {210*s},-1320 L{204*s},-1100 C{200*s},-1000 {192*s},-930 {186*s},-880 "
                 f"L{62*s},-874 L{58*s},-1380 Z")
            body += R.P_(d, R.lg(S["jacket"]), R.OLC, 3)
            body += R.P_(f"M{186*s},-900 L{62*s},-896 L{62*s},-858 L{188*s},-862 Z", R.mix(S["jacket"], "#000000", 0.3), R.OLC, 2)
        body += R.P_("M-110,-1400 C-96,-1470 96,-1470 110,-1400 C70,-1380 -70,-1380 -110,-1400 Z", R.lg(S["hoodie"]), R.OLC, 2.5)
        sleeve, sdark = S["jacket"], R.mix(S["jacket"], "#000000", 0.3)
    body += "</g>"
    arms = ""
    for side in ("r", "l"):
        bare = kind == "35" and side == "l"
        a, el = arm(side, p.get("w" + side), S, sleeve, sdark, bare_forearm=bare, scar=bare, hand_rot=p.get("hand_rot_" + side), fist=p.get("fist", False), edown=p.get("edown", False))
        arms += a
        if p.get("cups") and kind == "25":
            w = p.get("w" + side) or (232 * (1 if side == "l" else -1), -830)
            arms += R.cup(w[0] - 4 * (1 if side == "l" else -1), w[1] + 46)
    head = f'<g transform="translate(0,-1556) {R.HEAD_TF}">'
    if kind == "35":
        hb, hf = R.hair_raghav(S, grey=True, messy=True)
        head += R.head(S, ex, hb, hf, stubble=True, eyebags=True, age=0.8)
    else:
        hb, hf = R.hair_raghav(S)
        head += R.head(S, ex, hb, hf)
    head += "</g>"
    hel = ""
    if helmet is not None:
        import board as B
        hel = f'<g transform="translate({helmet.get("x", 0):.0f},{-helmet.get("y", 0):.0f})"><g transform="translate(0,-1556) {R.HEAD_TF} translate(0,1556)">' + B.helmet_on(-1556, 1) + "</g></g>"
    # helmet first-person order: torso, head, helmet, arms (hands grip the helmet)
    out = g + '<g transform="scale(0.88,1)">' + legs + body + "</g>"
    out += f'<g transform="translate({sway*0.88:.1f},{bob:.1f})">' + head + "</g>"
    out += f'<g transform="translate({sway*0.88:.1f},{bob:.1f})">' + hel + "</g>"
    out += f'<g transform="scale(0.88,1)"><g transform="translate({sway:.1f},{bob:.1f}) rotate({lean:.2f},0,-900)">' + arms + "</g></g>"
    return out


def run_pose(ph, amp=1.0):
    """front-view run toward camera; ph in cycles."""
    a = math.sin(2 * math.pi * ph)
    lift_l, lift_r = max(0, a) * amp, max(0, -a) * amp
    bob = -26 * abs(math.cos(2 * math.pi * ph)) * amp
    # arms pump opposite to legs: hand comes forward/up when the other knee lifts
    def wrist(side, fwd):
        s = 1 if side == "l" else -1
        return (s * lerp(200, 105, fwd), lerp(-900, -1180, fwd))
    fl, fr = max(0, -a), max(0, a)
    return dict(lift_l=lift_l, lift_r=lift_r, bob=bob, wl=wrist("l", fl), wr=wrist("r", fr), sway=10 * a * amp, fist=True, edown=True)


def lerp(a, b, u):
    return a + (b - a) * u
