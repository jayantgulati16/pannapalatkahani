"""Ep 18 · Erase-X (भाग 1) — 2.5D painted look. Usage:
   python3 ep18.py stills <t> [<t> ...] [--nosubs] [--prefix c_]   -> work/stills/<prefix><t>.jpg
   python3 ep18.py video [t0 t1]                                    -> work/frames/%05d.jpg (+ timeline.json)"""
import sys, os, json, math, cv2, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib25 import *
from PIL import Image, ImageDraw, ImageFont

E = '/home/claude/ep18/'; A = E + 'art/'; W = E + 'work/'
VO = json.load(open(W + 'voice.json'))
def D(v): return VO[v]['dur']

# ---------------- timeline (film seconds) ----------------
T = {}
T['p1'] = 0.20
T['s1_end'] = T['p1'] + D('p1') + 0.15
T['rip'] = T['s1_end'] + 0.08                 # rip insert starts
T['rip_end'] = T['s1_end'] + 1.05
T['slam'] = T['rip_end'] + 0.02
T['n1'] = T['rip_end'] + 0.30
T['s2_cu'] = T['n1'] + 0.30 * D('n1')
T['s3'] = T['n1'] + D('n1') + 0.95            # phone buzz (hold the crying a beat)
T['n2'] = T['s3'] + 0.40
T['app'] = T['s3'] + 2.70                     # cut to the app screen
T['s4'] = T['n2'] + D('n2') + 0.25            # CU Aarav typing
T['a1'] = T['s4'] + 0.30
T['s4_scr'] = T['a1'] + 0.55 * D('a1')        # back to the screen, typing finishes
T['x1'] = T['a1'] + D('a1') + 0.35
T['tap'] = T['x1'] + D('x1') + 0.30
T['s5'] = T['tap'] + 0.45                     # blue light
T['n3'] = T['s5'] + 0.35
T['s6'] = T['n3'] + D('n3') + 0.65            # morning
T['n4'] = T['s6'] + 0.30
T['s6_cu'] = T['n4'] + D('n4') + 0.35         # CU Aarav "good morning"
T['a2'] = T['s6_cu'] + 0.30
T['s7'] = T['a2'] + D('a2') + 0.40            # CU Papa
T['p2'] = T['s7'] + 0.30
T['shock'] = T['p2'] + D('p2') + 0.25         # CU Aarav smile freezes
T['shock_hit'] = T['shock'] + 0.45
T['s8'] = T['shock'] + 1.70
T['n5'] = T['s8'] + 0.30
T['end'] = T['n5'] + D('n5') + 0.45           # end card
T['n6'] = T['end'] + 0.40
T['fin'] = T['n6'] + D('n6') + 1.0
DUR = T['fin']

SUBS = [  # (voice id, speaker or None, [lines split evenly over the take])
    ('p1', 'पापा', ['इससे घर नहीं चलता! पढ़ाई पर ध्यान दो!']),
    ('n1', None, ['आरव 17 साल का था…', 'और पापा को उसकी हर पेंटिंग बेकार लगती थी']),
    ('n2', None, ['साल 2035… उसी रात एक ऐप आया — Erase-X', 'किसी के भी दिमाग़ से, कोई भी याद…', 'एक क्लिक में मिटा दो']),
    ('a1', 'आरव', ['पापा के दिमाग़ से… उनका सारा गुस्सा मिटा दो']),
    ('x1', 'Erase-X', ['पुष्टि करें?']),
    ('n3', None, ['नीली रोशनी पूरे घर में फैल गई…']),
    ('n4', None, ['अगली सुबह पापा बिल्कुल शांत थे', 'ना डाँट… ना गुस्सा']),
    ('a2', 'आरव', ['गुड मॉर्निंग पापा!']),
    ('p2', 'पापा', ['माफ़ कीजिएगा बेटा… आप कौन हैं?', 'और हमारे घर में क्या कर रहे हैं?']),
    ('n5', None, ['आरव ने पापा का गुस्सा मिटाया था…', 'या ख़ुद को?']),
    ('n6', None, ['भाग 2 देखने के लिए… फ़ॉलो और सब्सक्राइब करो!']),
]
SPK_COL = {'पापा': (255, 150, 120), 'आरव': (255, 214, 90), 'Erase-X': (90, 235, 255)}

def env(vid, t):
    """voice loudness at film time t (0 if silent)"""
    k = int(round((t - T[vid]) * FPS))
    e = VO[vid]['env']
    return e[k] if 0 <= k < len(e) else 0.0

# ---------------- assets ----------------
BG_ROOM = BG(A + 'aarav_room.png', W + 'aarav_room_disp.npy')
BG_PNIGHT = BG(A + 'papa_room_night.png', W + 'papa_room_night_disp.npy')
BG_DIN = BG(A + 'dining.png', W + 'dining_disp.npy')
SP = {k: Sprite(W + k + '.png', W + k + '_m.png', l) for k, l in
      [('papa_tear', 'night'), ('aarav_sit', 'night'), ('aarav_phone', 'night'), ('papa_sit', 'morning')]}
FA = Faces(A + 'aarav_faces.png', W + 'aarav_faces_m.png', 2, 4, 0, (330, 350, 128, 44), (322, 474, 62, 42))
FP = Faces(A + 'papa_faces.png', W + 'papa_faces_m.png', 2, 4, 1, (480, 345, 178, 46), (482, 505, 78, 52))
def rgba_png(p):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255; return np.dstack([a[..., :3], a[..., 3:4]])
P_WHOLE, P_LEFT, P_RIGHT = rgba_png(W + 'p_whole.png'), rgba_png(W + 'p_left.png'), rgba_png(W + 'p_right.png')

# ---------- crying: dry sad face + crying brows/eyes/mouth patches, real animated tears ----------
def _ell_mask(cx, cy, rx, ry, fe):
    m = np.zeros((FA.ch, FA.cw), np.float32); cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1, -1)
    return cv2.GaussianBlur(m, (0, 0), fe)[..., None]
_BROW = _ell_mask(330, 300, 150, 34, 10); _EYE6 = _ell_mask(330, 350, 128, 24, 6); _MOUTH6 = _ell_mask(322, 476, 64, 40, 9)
def cry_face(mouth=None):
    img = FA.cells[0][0].copy(); c6 = FA.cells[6][0]
    for m in (_BROW, _EYE6): img = img * (1 - m) + c6 * m
    src = c6 if mouth is None else FA.cells[mouth][0]
    img = img * (1 - _MOUTH6) + src * _MOUTH6
    return img, FA.cells[0][1]
TEAR_L = np.float32([(262, 371), (259, 398), (258, 428), (262, 460), (271, 492), (284, 522), (298, 546)])
TEAR_R = np.float32([(408, 371), (412, 398), (416, 430), (418, 462), (416, 492), (412, 514)])
def _along(P, u):
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = seg[-1] * min(max(u, 0), 1)
    i = min(np.searchsorted(seg, L, side='right') - 1, len(P) - 2); f = (L - seg[i]) / max(seg[i + 1] - seg[i], 1e-6)
    return P[i] + (P[i + 1] - P[i]) * f, seg, L
# (path, start, roll seconds) relative to the start of the crying close-up
TEARS = [(TEAR_L, 0.15, 1.5), (TEAR_R, 0.75, 1.3), (TEAR_L, 1.9, 1.2), (TEAR_R, 2.5, 1.1), (TEAR_L, 3.4, 1.1), (TEAR_R, 4.0, 1.0), (TEAR_L, 4.8, 1.0)]
def draw_tears(img, tl, pre=0.0):
    """animated tears in face-cell coords. tl = seconds since the crying started (pre = seconds already cried before)"""
    tl = tl + pre
    H, Wc = img.shape[:2]; trail = np.zeros((H, Wc), np.float32); drops = []
    for P, t0, roll in TEARS:
        q = tl - t0
        if q < 0: continue
        well = 0.45
        if q < well:                                    # tear wells up on the lid
            drops.append((P[0], 3 + 6.5 * (q / well), 1.0)); continue
        u = min(1.0, ((q - well) / roll) ** 1.5)         # accelerates down the cheek
        pos, seg, L = _along(P, u)
        n = max(2, int(np.searchsorted(seg, L)) + 1)
        pts = np.vstack([P[:n - 1], pos]).astype(np.int32)
        cv2.polylines(trail, [pts], False, 1.0, 5, cv2.LINE_AA)
        if u < 1: drops.append((pos, 9.5, 1.0))
        else:                                           # drips off the jaw and falls
            fq = q - well - roll
            if fq < 0.5: drops.append((P[-1] + np.float32([0, 400 * fq * fq + 30 * fq]), 8.5, 1 - fq / 0.5))
    tr = cv2.GaussianBlur(trail, (0, 0), 1.2)[..., None] * 0.55
    img = img * (1 - tr) + np.clip(img * 1.35 + 0.10, 0, 1) * tr               # wet glistening streak
    hl = np.zeros((H, Wc), np.float32); cv2.polylines(hl, [p.astype(np.int32) - [2, 0] for p in [TEAR_L, TEAR_R]], False, 1.0, 1, cv2.LINE_AA)
    img = np.clip(img + (hl * (trail > 0.3))[..., None] * 0.35, 0, 1)            # thin specular line on the streak
    for (x, y), r, a in drops:
        m = np.zeros((H, Wc), np.float32); cv2.ellipse(m, (int(x), int(y)), (int(r * 0.8), int(r)), 0, 0, 360, 1, -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 0.8)[..., None] * a
        rim = np.zeros((H, Wc), np.float32); cv2.ellipse(rim, (int(x), int(y)), (int(r * 0.8), int(r)), 0, 0, 360, 1, 2, cv2.LINE_AA)
        img = img * (1 - m) + np.clip(img * 1.3 + 0.18, 0, 1) * m
        img = img * (1 - rim[..., None] * 0.35 * a)
        cv2.circle(img, (int(x - r * 0.25), int(y - r * 0.35)), max(1, int(r * 0.28)), (1, 1, 1), -1, cv2.LINE_AA)
    return img
def sob(tl):
    """small shoulder/head jerks of a sob: (dy px, rot deg, scale)"""
    k = max(0.0, math.sin(2 * math.pi * 0.75 * tl)) ** 6
    return -9 * k, 0.6 * k, 1 + 0.008 * k

def blink_at(t, seed=0.0):
    """natural blink: closed ~0.13 s every ~2.3 s"""
    ph = (t + seed) % 2.3
    return 1.0 if ph < 0.13 else 0.0

def card(bg, cam, dst, sp, sx, sy, height, light=None, extra=None, sway=0.0, t=0.0):
    rgba = sp.get(light) if extra is None else relight(sp.img, sp.m, light or sp.light, extra)
    k = height / sp.bottom * (1 + 0.006 * math.sin(2 * math.pi * t / 2.6))  # breathing
    M = bg.card_M(cam, bg.dsp(sx, min(sy, bg.H - 1) - 8), sx, sy, k, sp.w / 2, sp.bottom)
    if sway:
        R = cv2.getRotationMatrix2D((M[0, 2] + sp.w / 2 * M[0, 0], M[1, 2] + sp.bottom * M[1, 1]), sway, 1.0)
        M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
    # contact shadow
    fx, fy = M[0, 0] * sp.w / 2 + M[0, 2], M[1, 1] * sp.bottom + M[1, 2]
    sh = np.zeros((FH, FW), np.float32)
    cv2.ellipse(sh, (int(fx), int(fy)), (max(int(sp.w * M[0, 0] * 0.42), 4), max(int(28 * M[0, 0]), 2)), 0, 0, 360, 0.5, -1)
    dst = dst * (1 - cv2.GaussianBlur(sh, (0, 0), 12))[..., None]
    return comp(dst, rgba, M), M

def bust(dst, faces, img, alpha, light, cx, cy, fx, fy, sc, extra=None, rot=0.0):
    rgba = relight(img, alpha, light, extra)
    return place(dst, rgba, fx, fy, sc, rot, ax=cx, ay=cy)

def low_fade(dst, a=0.9):
    g = np.clip((vv[:, :1] - 1240) / 560, 0, 1)[..., None] ** 1.1 * a
    return dst * (1 - g)

def glow_dot(dst, x, y, r, col, amt):
    g = np.zeros((FH, FW), np.float32); cv2.circle(g, (int(x), int(y)), int(r), 1, -1)
    g = cv2.GaussianBlur(g, (0, 0), r * 0.9 + 1)[..., None]
    return np.clip(dst + g * amt * np.array(col), 0, 1)

# ---------------- app UI (PIL) ----------------
CYAN = (62, 240, 255); NAVY = (7, 11, 26)
def font(sz, bold=True): return ImageFont.truetype(FONT_B if bold else FONT_R, sz, layout_engine=ImageFont.Layout.RAQM)
TYPED = 'पापा के दिमाग़ से उनका सारा गुस्सा मिटा दो'
UI_CACHE = {}
def app_screen(phase, k_words=0, tagline=0, dialog=0.0, tap=0.0, caret=True):
    """phase 'intro' | 'type' | 'dialog' ; returns BGRA 900x1640 phone screen"""
    key = (phase, k_words, tagline, round(dialog, 2), round(tap, 2), caret)
    if key in UI_CACHE: return UI_CACHE[key]
    Wp, Hp = 900, 1640
    im = Image.new('RGBA', (Wp, Hp), NAVY + (255,)); d = ImageDraw.Draw(im)
    for i in range(0, Hp, 4): d.line([(0, i), (Wp, i)], fill=(10, 18, 40, 255) if (i // 4) % 2 else NAVY + (255,))
    d.text((40, 28), '23:47', font=font(34), fill=(200, 220, 255))
    d.text((Wp - 170, 28), '5G  ▮▮▮', font=font(30), fill=(200, 220, 255))
    # logo ring + X
    cx, cy = Wp // 2, 330 if phase == 'intro' else 200
    rr = 130 if phase == 'intro' else 70
    for w_, a_ in [(18, 60), (8, 140), (3, 255)]:
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=CYAN + (a_,), width=w_)
    d.line((cx - rr * .45, cy - rr * .45, cx + rr * .45, cy + rr * .45), fill=CYAN + (255,), width=max(6, rr // 9))
    d.line((cx - rr * .45, cy + rr * .45, cx + rr * .45, cy - rr * .45), fill=CYAN + (255,), width=max(6, rr // 9))
    fT = font(120 if phase == 'intro' else 70)
    tw = d.textlength('Erase-X', font=fT); ty = cy + rr + 40
    d.text(((Wp - tw) / 2, ty), 'Erase-X', font=fT, fill=(235, 252, 255))
    if phase == 'intro':
        lines = ['किसी की भी, कोई भी याद…', 'एक क्लिक में मिटाओ।']
        for i, l in enumerate(lines[:tagline]):
            f = font(58); lw = d.textlength(l, font=f)
            d.text(((Wp - lw) / 2, 800 + i * 90), l, font=f, fill=CYAN + (255,))
        if tagline >= 2:
            d.rounded_rectangle((180, 1120, Wp - 180, 1250), 60, fill=CYAN + (255,))
            f = font(56); l = 'शुरू करें'; lw = d.textlength(l, font=f)
            d.text(((Wp - lw) / 2, 1150), l, font=f, fill=NAVY + (255,))
        d.text((Wp / 2 - 150, Hp - 90), 'v 3.5 · 2035', font=font(34, False), fill=(120, 140, 180))
    else:
        f = font(46); d.text((70, 470), 'क्या मिटाना है?', font=f, fill=(170, 190, 230))
        d.rounded_rectangle((60, 550, Wp - 60, 880), 30, outline=CYAN + (255,), width=4, fill=(14, 24, 52, 255))
        words = TYPED.split(' ')[:k_words]
        txt = ' '.join(words); f2 = font(56)
        # wrap
        lines, cur = [], ''
        for w_ in words:
            t_ = (cur + ' ' + w_).strip()
            if d.textlength(t_, font=f2) > Wp - 200 and cur: lines.append(cur); cur = w_
            else: cur = t_
        lines.append(cur)
        for i, l in enumerate(lines): d.text((95, 590 + i * 84), l, font=f2, fill=(255, 255, 255))
        if caret:
            lx = 95 + d.textlength(lines[-1], font=f2) + 8; ly = 590 + (len(lines) - 1) * 84
            d.rectangle((lx, ly + 8, lx + 6, ly + 70), fill=CYAN + (255,))
        d.rounded_rectangle((180, 1000, Wp - 180, 1140), 70, fill=(255, 70, 110, 255) if k_words >= len(TYPED.split(' ')) else (90, 40, 60, 255))
        f = font(64); l = 'मिटाओ'; lw = d.textlength(l, font=f)
        d.text(((Wp - lw) / 2, 1030), l, font=f, fill=(255, 255, 255))
        if dialog > 0:
            ov = Image.new('RGBA', (Wp, Hp), (0, 0, 0, int(150 * dialog))); im = Image.alpha_composite(im, ov); d = ImageDraw.Draw(im)
            s = 0.85 + 0.15 * dialog; bw, bh = 700 * s, 520 * s; x0, y0 = (Wp - bw) / 2, 560
            d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 40, fill=(16, 28, 60, int(255 * dialog)), outline=CYAN + (int(255 * dialog),), width=4)
            f = font(70); l = 'पुष्टि करें?'; lw = d.textlength(l, font=f)
            d.text(((Wp - lw) / 2, y0 + 70 * s), l, font=f, fill=(255, 255, 255, int(255 * dialog)))
            f = font(40, False); l = 'यह याद हमेशा के लिए मिट जाएगी'; lw = d.textlength(l, font=f)
            d.text(((Wp - lw) / 2, y0 + 180 * s), l, font=f, fill=(170, 190, 230, int(255 * dialog)))
            by = y0 + bh - 150 * s
            d.rounded_rectangle((x0 + 50, by, x0 + bw / 2 - 20, by + 100 * s), 50, fill=(40, 50, 80, int(255 * dialog)))
            d.rounded_rectangle((x0 + bw / 2 + 20, by, x0 + bw - 50, by + 100 * s), 50, fill=CYAN + (int(255 * dialog),))
            f = font(52)
            for lab, xc, col in [('नहीं', x0 + bw / 4 + 15, (220, 230, 255)), ('हाँ', x0 + 3 * bw / 4 - 15, NAVY)]:
                lw = d.textlength(lab, font=f); d.text((xc - lw / 2, by + 18 * s), lab, font=f, fill=col + (int(255 * dialog),))
            if tap > 0:
                xc, yc = x0 + 3 * bw / 4 - 15, by + 50 * s; r = 40 + 260 * tap
                d.ellipse((xc - r, yc - r, xc + r, yc + r), outline=(255, 255, 255, int(255 * (1 - tap))), width=8)
    a = np.asarray(im).astype(np.float32) / 255
    out = np.dstack([a[..., 2::-1][..., :3], np.ones((Hp, Wp, 1), np.float32)])
    # rounded corners mask
    m = np.zeros((Hp, Wp), np.uint8); cv2.rectangle(m, (60, 0), (Wp - 60, Hp), 255, -1); cv2.rectangle(m, (0, 60), (Wp, Hp - 60), 255, -1)
    for c in [(60, 60), (Wp - 60, 60), (60, Hp - 60), (Wp - 60, Hp - 60)]: cv2.circle(m, c, 60, 255, -1)
    out[..., 3] = m / 255.0
    UI_CACHE[key] = out
    return out

def phone_frame(dst, scr, t, glow=1.0, sc=1.0, rot=0.0):
    # neon glow behind + the screen
    g = np.zeros((FH, FW), np.float32); cv2.rectangle(g, (120, 160), (960, 1760), 1, -1)
    g = cv2.GaussianBlur(g, (0, 0), 60)[..., None]
    dst = np.clip(dst * 0.55 + g * 0.35 * glow * np.array([1.0, 0.9, 0.25]), 0, 1)
    return place(dst, scr, FW / 2, FH / 2 - 20, sc, rot)

NOTIF = None
def notif_card():
    global NOTIF
    if NOTIF is None:
        im = Image.new('RGBA', (760, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((4, 4, 756, 186), 36, fill=(10, 18, 44, 240), outline=CYAN + (255,), width=4)
        d.ellipse((30, 45, 130, 145), outline=CYAN + (255,), width=6)
        d.line((58, 73, 102, 117), fill=CYAN + (255,), width=8); d.line((58, 117, 102, 73), fill=CYAN + (255,), width=8)
        d.text((160, 32), 'Erase-X', font=font(44), fill=CYAN + (255,))
        d.text((160, 96), 'काम पूरा हुआ', font=font(52), fill=(255, 255, 255, 255))
        x0 = 160 + d.textlength('काम पूरा हुआ', font=font(52)) + 24
        d.line((x0, 128, x0 + 18, 148, x0 + 52, 104), fill=(80, 255, 140, 255), width=9)
        a = np.asarray(im).astype(np.float32) / 255
        NOTIF = np.dstack([a[..., 2::-1][..., :3], a[..., 3:4]])
    return NOTIF

def particles(dst, t, t0, ox, oy, n=26, seed=3, cols=None):
    if t < t0: return dst
    rng = np.random.default_rng(seed); dt = t - t0
    for i in range(n):
        ang = rng.uniform(-math.pi, 0.1); sp = rng.uniform(300, 900)
        x = ox + math.cos(ang) * sp * dt; y = oy + math.sin(ang) * sp * dt + 900 * dt * dt
        if y > FH + 40 or dt > 2.2: continue
        s = rng.uniform(10, 26); r = (rng.uniform(0, 360) + 400 * dt * rng.uniform(-1, 1))
        cl = cols or [(0.95, 0.95, 0.97), (0.3, 0.6, 0.95), (0.35, 0.75, 0.35), (0.85, 0.55, 0.2)]; col = cl[i % len(cl)]
        pts = cv2.boxPoints(((x, y), (s, s * 0.7), r)).astype(np.int32)
        cv2.fillConvexPoly(dst, pts, col)
    return dst

# ---------------- frame ----------------
RNG = np.random.default_rng(7)
def frame(t, subs=True):
    shot = None
    if t < T['rip']:                                     # S1 Papa tears the painting
        p = ease(t / T['rip'])
        cam = dict(x=820, y=1520 - 40 * p, z=1.55 + 0.12 * p, tx=-20 + 30 * p, push=0.05)
        dx, dy = shake_off(t, 0.25, 14, 0.5)
        cam['x'] += dx * 2; cam['y'] += dy * 2
        f = BG_ROOM.render(cam, blur=2.5)
        f, M = card(BG_ROOM, cam, f, SP['papa_tear'], 840, 2560, 1750, t=t)
        hx, hy = M[0, 0] * SP['papa_tear'].w * 0.42 + M[0, 2], M[1, 1] * SP['papa_tear'].h * 0.36 + M[1, 2]
        f = particles(f, t, 0.35, hx, hy)
        f = vignette(f, 0.45)
    elif t < T['rip_end']:                               # S1b rip insert (slow-mo)
        q = (t - T['rip']) / (T['rip_end'] - T['rip'])
        cam = dict(x=700, y=1300, z=1.6)
        f = BG_ROOM.render(cam, blur=18) * 0.45
        sc = 1.12 + 0.08 * q
        if q < 0.22:
            f = place(f, P_WHOLE, FW / 2, FH / 2 - 80, sc, 0)
        else:
            s = easeout((q - 0.22) / 0.78)
            gap = 430 * sc / 2 + 4
            f = place(f, P_LEFT, FW / 2 - gap + 2 - 170 * s, FH / 2 - 80 + 120 * s, sc, 9 * s)
            f = place(f, P_RIGHT, FW / 2 + gap - 2 + 170 * s, FH / 2 - 80 + 150 * s, sc, -11 * s)
            f = particles(f, t, T['rip'] + 0.25, FW / 2, FH / 2 - 200, n=14, seed=9, cols=[(0.95, 0.95, 0.92)])
        f = vignette(f, 0.6)
    elif t < T['s2_cu']:                                 # S2 wide: Aarav alone on the floor
        p = ease((t - T['rip_end']) / (T['s2_cu'] - T['rip_end']))
        cam = dict(x=800, y=1370 + 50 * p, z=1.15 + 0.12 * p, tx=30 - 60 * p, push=0.06 * p)
        f = BG_ROOM.render(cam)
        f, _ = card(BG_ROOM, cam, f, SP['aarav_sit'], 820, 2330, 930, t=t)
        if t < T['rip_end'] + 2.6:
            a = min(1, (t - T['rip_end']) / 0.3) * min(1, (T['rip_end'] + 2.6 - t) / 0.3)
            ti = text_rgba(['Erase-X'], 84, fill=(235, 252, 255), stroke=7)
            ti2 = text_rgba(['भाग 1'], 54, fill=(90, 235, 255), stroke=6)
            ti[..., 3] *= a; ti2[..., 3] *= a
            f = place(f, ti, FW / 2, 300, 1.0); f = place(f, ti2, FW / 2, 390, 1.0)
        f = vignette(f, 0.35)
    elif t < T['s3']:                                    # S2 CU crying
        p = ease((t - T['s2_cu']) / (T['s3'] - T['s2_cu']))
        f = BG_ROOM.render(dict(x=620 - 30 * p, y=1150, z=2.0), blur=14) * 0.8
        tl = t - T['s2_cu']
        img, al = cry_face(); img = draw_tears(img, tl)
        dy, rot, ss = sob(tl)
        f = bust(f, FA, img, al, 'night', 330, 400, FW / 2, 880 + dy, (2.35 + 0.22 * p) * ss, rot=rot)
        f = low_fade(vignette(f, 0.4))
    elif t < T['app']:                                   # S3 phone buzz, Aarav standing
        p = ease((t - T['s3']) / (T['app'] - T['s3']))
        cam = dict(x=760, y=1440 - 40 * p, z=1.22 + 0.16 * p, tx=-25 + 50 * p, push=0.05)
        f = BG_ROOM.render(cam)
        hl = np.zeros((SP['aarav_phone'].h, SP['aarav_phone'].w, 1), np.float32)
        yy_ = np.linspace(0, 1, SP['aarav_phone'].h)[:, None, None]
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 6 * (t - T['s3'])) if t - T['s3'] < 0.8 else 1.0
        extra = SP['aarav_phone'].img * np.clip(1 - abs(yy_ - 0.3) * 3, 0, 1) * 0.55 * pulse * np.array([1.0, 0.85, 0.2])
        f, M = card(BG_ROOM, cam, f, SP['aarav_phone'], 760, 2380, 1450, light='night', extra=extra, t=t)
        px, py = M[0, 0] * SP['aarav_phone'].w * 0.55 + M[0, 2], M[1, 1] * SP['aarav_phone'].h * 0.28 + M[1, 2]
        f = glow_dot(f, px, py, 40, (1.0, 0.85, 0.2), 0.8 * pulse)
        f = vignette(f, 0.4)
    elif t < T['s4']:                                    # app intro screen
        q = t - T['app']
        f = BG_ROOM.render(dict(x=700, y=1200, z=1.8), blur=20) * 0.5
        tg = 0 if t < T['n2'] + 0.55 * D('n2') else (1 if t < T['n2'] + 0.8 * D('n2') else 2)
        scr = app_screen('intro', tagline=tg)
        f = phone_frame(f, scr, t, sc=0.98 + 0.03 * ease(q / 4), rot=-2 + 1.5 * ease(q / 4))
    elif t < T['s4_scr']:                                # CU Aarav typing, says the line
        p = ease((t - T['s4']) / (T['s4_scr'] - T['s4']))
        f = BG_ROOM.render(dict(x=650, y=1150, z=2.0), blur=14) * 0.6
        lv = env('a1', t); mouth = 2 if lv > 0.45 else (3 if lv > 0.22 else None)
        tl = t - T['s4']
        img, al = cry_face(mouth); img = draw_tears(img, tl, pre=3.0)
        dy, rot, ss = sob(tl + 0.5)
        extra = img * np.clip(np.linspace(0.6, -0.2, img.shape[0])[:, None, None], 0, 1) * 0.5 * np.array([1.0, 0.85, 0.2])
        f = bust(f, FA, img, al, 'night', 330, 400, FW / 2, 880 + dy, (2.4 + 0.1 * p) * ss, extra=extra, rot=rot)
        f = low_fade(vignette(f, 0.4))
    elif t < T['s5']:                                    # screen: typing -> confirm -> tap
        f = BG_ROOM.render(dict(x=700, y=1200, z=1.8), blur=20) * 0.5
        nw = len(TYPED.split(' '))
        kw = int(min(nw, 3 + (nw - 3) * (t - T['s4_scr']) / max(0.2, T['a1'] + D('a1') - T['s4_scr'])))
        dlg = ease((t - T['x1'] + 0.15) / 0.3)
        tap = min(1, max(0, (t - T['tap']) / 0.35)) if t >= T['tap'] else 0.0
        scr = app_screen('type', k_words=kw, dialog=dlg, tap=tap, caret=(int(t * 3) % 2 == 0))
        f = phone_frame(f, scr, t, sc=1.0)
        if t >= T['tap']:
            fl = max(0, 1 - (t - T['tap']) / 0.45)
            f = np.clip(f + fl * 0.6 * np.array([1.0, 0.9, 0.5]), 0, 1)
    elif t < T['s6']:                                    # S5 blue light crawls to Papa
        q = (t - T['s5']) / (T['s6'] - T['s5']); p = ease(q)
        cam = dict(x=760, y=1500, z=1.12 + 0.14 * p, tx=20 - 40 * p, push=0.06 * p)
        f = BG_PNIGHT.render(cam)
        front = -200 + 1500 * easeout(q / 0.7)
        m = np.clip((front - uu) / 260, 0, 1)[..., None] * (0.55 - 0.25 * ease((q - 0.7) / 0.3))
        f = np.clip(f + m * np.array([1.0, 0.75, 0.25]) * f.mean(axis=2, keepdims=True) * 2.2 + m * 0.06, 0, 1)
        rng = np.random.default_rng(int(t * FPS))
        for _ in range(60 if front > 5 else 0):
            x = rng.uniform(0, min(FW, front)); y = rng.uniform(300, 1800)
            f = cv2.circle(f, (int(x), int(y)), int(rng.uniform(1, 4)), (1.0, 0.95, 0.6), -1)
        z = BG_PNIGHT.z0 * cam['z']
        hx = FW / 2 + z * (420 - cam['x']); hy = FH / 2 + z * (1450 - cam['y'])
        if front > hx:
            f = glow_dot(f, hx, hy, 70, (1.0, 0.85, 0.3), 1.2 * (0.6 + 0.4 * math.sin(2 * math.pi * 3 * t)))
        f = vignette(f, 0.45)
    elif t < T['s6_cu']:                                 # S6 morning: Papa calm, newspaper
        p = ease((t - T['s6']) / (T['s6_cu'] - T['s6']))
        cam = dict(x=820, y=1380 + 30 * p, z=1.15 + 0.12 * p, tx=-30 + 60 * p, push=0.05 * p)
        f = BG_DIN.render(cam)
        f, _ = card(BG_DIN, cam, f, SP['papa_sit'], 600, 2400, 1520, t=t)
        f = vignette(f, 0.3)
    elif t < T['s7']:                                    # CU Aarav "good morning"
        p = ease((t - T['s6_cu']) / (T['s7'] - T['s6_cu']))
        f = BG_DIN.render(dict(x=1080, y=1150, z=1.9), blur=14) * 0.9
        lv = env('a2', t); mouth = None if lv > 0.3 else 7
        img, al = FA.state(4, mouth=mouth, blink=blink_at(t, 0.9))
        f = bust(f, FA, img, al, 'morning', 330, 400, FW / 2, 880, 2.35 + 0.1 * p)
        f = low_fade(vignette(f, 0.3))
    elif t < T['shock']:                                 # CU Papa: "aap kaun hain?"
        p = ease((t - T['s7']) / (T['shock'] - T['s7']))
        f = BG_DIN.render(dict(x=520, y=1250, z=1.9), blur=14) * 0.9
        lv = env('p2', t); mouth = 3 if lv > 0.4 else None
        img, al = FP.state(5, mouth=mouth, blink=blink_at(t, 0.4), closed_idx=2)
        f = bust(f, FP, img, al, 'morning', 470, 420, FW / 2, 860, 2.25 + 0.18 * p)
        f = low_fade(vignette(f, 0.35 + 0.2 * p))
    elif t < T['s8']:                                    # CU Aarav: smile freezes -> shock
        q = t - T['shock']
        f = BG_DIN.render(dict(x=1080, y=1150, z=1.9), blur=14) * (0.9 - 0.35 * ease((q - 0.45) / 0.3))
        a = ease((q - 0.45) / 0.12)
        img, al = FA.state(4, mouth=7 if a < 0.5 else None, xfade=(5, a))
        dx, dy = shake_off(t, T['shock_hit'], 22, 0.4)
        sc = 2.35 + 0.25 * easeout((q - 0.45) / 0.3)
        f = bust(f, FA, img, al, 'morning', 330, 400, FW / 2 + dx, 880 + dy, sc)
        f = low_fade(vignette(f, 0.45 + 0.3 * a))
    else:                                                # S8 phone glows: "kaam poora hua" (+ end card)
        te = min(t, T['end'])
        p = ease((te - T['s8']) / (T['end'] - T['s8']))
        cam = dict(x=960, y=1420, z=1.3 + 0.18 * p, roll=math.radians(-4.5) * ease((te - T['s8']) / 0.6), push=0.05)
        f = BG_DIN.render(cam) * 0.75
        sp = SP['aarav_phone']; yy_ = np.linspace(0, 1, sp.h)[:, None, None]
        extra = sp.img * np.clip(1 - abs(yy_ - 0.3) * 3, 0, 1) * 0.6 * np.array([1.0, 0.85, 0.2])
        f, M = card(BG_DIN, cam, f, sp, 1000, 2380, 1500, light='night', extra=extra, t=te)
        px, py = M[0, 0] * sp.w * 0.55 + M[0, 1] * sp.h * 0.28 + M[0, 2], M[1, 0] * sp.w * 0.55 + M[1, 1] * sp.h * 0.28 + M[1, 2]
        f = glow_dot(f, px, py, 50, (1.0, 0.85, 0.2), 1.0)
        pop = easeout((te - T['s8'] - 0.25) / 0.35)
        if pop > 0:
            c = notif_card().copy(); c[..., 3] *= pop
            f = place(f, c, FW / 2, 420 - 40 * pop, 0.8 + 0.2 * pop)
        f = vignette(f, 0.55)
        if t >= T['end']:                                # end card over the frozen frame
            a = ease((t - T['end']) / 0.4)
            f = f * (1 - 0.6 * a)
            for txt, y, sz, col in [('भाग 2 · कल शाम 7:30', 760, 86, (90, 235, 255)), ('Follow करो · @pannapalatkahani', 900, 54, (255, 255, 255)),
                                    ('आप कौन-सी याद मिटाते? ↓', 1180, 60, (255, 214, 90))]:
                im = text_rgba([txt], sz, fill=col, stroke=7); im[..., 3] *= a
                f = place(f, im, FW / 2, y, 1.0)
    # persistent part badge
    if t > 0.4:
        b = text_rgba(['भाग 1'], 40, fill=(255, 255, 255), stroke=5)
        f = place(f, b, 120, 110, 1.0)
    if subs:
        for vid, spk, lines in SUBS:
            t0, d = T[vid], D(vid)
            if t0 - 0.05 <= t <= t0 + d + 0.2:
                i = min(len(lines) - 1, int((t - t0) / (d / len(lines)))) if t >= t0 else 0
                f = subtitle(f, lines[i], spk if spk else None, SPK_COL.get(spk, (255, 214, 90)))
    return grain(f, RNG, 0.007)

if __name__ == '__main__':
    mode = sys.argv[1]
    json.dump({k: round(v, 3) for k, v in T.items()}, open(W + 'timeline.json', 'w'), indent=1)
    if mode == 'stills':
        subs = '--nosubs' not in sys.argv
        pre = sys.argv[sys.argv.index('--prefix') + 1] if '--prefix' in sys.argv else 's_'
        ts = [a for a in sys.argv[2:] if a not in ('--nosubs', '--prefix', pre)]
        os.makedirs(W + 'stills', exist_ok=True)
        for a in ts:
            t = T[a] if a in T else float(a)
            cv2.imwrite(W + 'stills/%s%s.jpg' % (pre, a), (frame(t, subs) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
        print('ok', DUR)
    else:
        t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
        t1 = float(sys.argv[3]) if len(sys.argv) > 3 else DUR
        os.makedirs(W + 'frames', exist_ok=True)
        for i in range(int(t0 * FPS), int(t1 * FPS)):
            cv2.imwrite(W + 'frames/%05d.jpg' % i, (frame(i / FPS) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
            if i % 120 == 0: print('frame', i, flush=True)
        print('done', DUR)
