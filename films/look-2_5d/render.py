"""2.5D look test: Gemini-painted room + painted Pinky cut-out, depth-parallax camera.
Shot A (wide, 0-3.2 s): room with depth parallax push-in, Pinky standing, phone buzz + notification.
Shot B (close-up, 3.2-6.6 s): painted bust over blurred room, blink, gasp, scared face, shake.
"""
import cv2, numpy as np, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = '/home/claude/look25/'
OUT = W + 'frames/'
os.makedirs(OUT, exist_ok=True)
FW, FH, FPS = 1080, 1920, 24
T_A, T_END = 3.2, 6.6
NF = int(T_END * FPS)

def ease(t):
    t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def easeout(t):
    t = min(max(t, 0), 1); return 1 - (1 - t) ** 3

def fill_holes(m):
    """alpha matte with eye/mouth holes filled (flood-fill the outside)."""
    b = (m > 0.5).astype(np.uint8) * 255
    h, w = b.shape
    ff = b.copy(); mask = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(ff, mask, (0, 0), 128)
    inside = (ff != 128).astype(np.float32)
    inside = cv2.erode(inside, np.ones((5, 5), np.uint8))
    return np.maximum(m, inside)

# ---------- room + depth
room = cv2.imread(W + 'room.png').astype(np.float32) / 255
disp = np.load(W + 'work/disp.npy')
disp = cv2.bilateralFilter(disp, 9, 0.08, 9)
RH, RW = room.shape[:2]
Z0 = FW / RW
uu, vv = np.meshgrid(np.arange(FW, dtype=np.float32), np.arange(FH, dtype=np.float32))

def warp_room(camx, camy, z, tx, ty, push, src=room, d=disp):
    """backward depth-parallax map: near pixels (high disparity) move/scale more."""
    x0 = camx + (uu - FW / 2) / z
    y0 = camy + (vv - FH / 2) / z
    x, y = x0, y0
    for _ in range(2):  # fixed-point: disparity looked up at the source point
        dd = cv2.remap(d, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        s = 1 + push * dd
        x = camx + (x0 - camx) / s - tx * dd
        y = camy + (y0 - camy) / s - ty * dd
    return cv2.remap(src, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def card_affine(camx, camy, z, tx, ty, push, dc, sx, sy, k, ax, ay):
    """affine for a flat card (sprite pixel -> frame) standing at disparity dc.
    sprite anchor (ax, ay) sits at room point (sx, sy), sprite scale k."""
    s = 1 + push * dc
    # room point -> frame: u = FW/2 + z*((x + tx*dc - camx)*s)
    a = z * s * k
    bx = FW / 2 + z * s * (sx - k * ax + tx * dc - camx)
    by = FH / 2 + z * s * (sy - k * ay + ty * dc - camy)
    return np.float32([[a, 0, bx], [0, a, by]])

def comp(dst, rgba, M, size=(FW, FH)):
    w = cv2.warpAffine(rgba, M, size, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = np.clip(w[..., 3:4], 0, 1)
    return dst * (1 - a) + w[..., :3] * a

# ---------- Pinky full body (front view, left half of the sheet)
body = cv2.imread(W + 'body.png')[:, :1376].astype(np.float32) / 255
bm = fill_holes(cv2.imread(W + 'work/body_m.png', 0).astype(np.float32) / 255)
ys, xs = np.where(bm > 0.5)
by0, by1, bx0, bx1 = ys.min(), ys.max(), xs.min(), xs.max()
pad = 20
body = body[by0 - pad:by1 + pad, bx0 - pad:bx1 + pad]; bm = bm[by0 - pad:by1 + pad, bx0 - pad:bx1 + pad]
BH, BW = bm.shape
# relight for the night room: dim + cool, warm lamp from the left, blue window rim on the right
xx = np.linspace(0, 1, BW)[None, :, None]
yy = np.linspace(0, 1, BH)[:, None, None]
lit = body * (0.50 + 0.10 * (1 - xx)) * np.array([1.08, 0.92, 0.82])  # BGR: cool base
lit += body * np.clip(0.30 * (1 - xx) * (1 - 0.6 * yy), 0, 1) * np.array([0.25, 0.55, 0.95])  # warm lamp (left)
edge = np.clip(bm - np.roll(bm, 9, axis=1), 0, 1)[..., None]  # right-side rim
edge = cv2.GaussianBlur(edge, (0, 0), 3)[..., None] if edge.ndim == 2 else cv2.GaussianBlur(edge[..., 0], (0, 0), 3)[..., None]
lit += edge * np.array([0.55, 0.38, 0.18]) * 0.9
lit = np.clip(lit, 0, 1)
body_rgba = np.dstack([lit, cv2.GaussianBlur(bm, (0, 0), 0.8)]).astype(np.float32)
# phone position inside the sprite (from the sheet: phone at ~ (565, 420) in the 1376-wide half)
PHX, PHY = 565 - (bx0 - pad), 420 - (by0 - pad)
FEET = (BW / 2, BH - pad)  # sprite anchor = between the feet

# where she stands in the room (room px): in front of the bed, right of the chair
SX, SY = 1060, 2440
K_BODY = 1080 / BH  # ~1080 room px tall
DC = float(disp[SY - 10, SX])

# ---------- notification card (PIL, raqm shaping)
def make_card():
    f1 = ImageFont.truetype('/usr/share/fonts/truetype/freefont/FreeSansBold.ttf', 34, layout_engine=ImageFont.Layout.RAQM)
    f2 = ImageFont.truetype('/usr/share/fonts/truetype/freefont/FreeSans.ttf', 40, layout_engine=ImageFont.Layout.RAQM)
    im = Image.new('RGBA', (560, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, 556, 146), 28, fill=(28, 30, 48, 235), outline=(120, 140, 255, 255), width=3)
    d.ellipse((24, 36, 100, 112), fill=(90, 90, 160, 255))
    d.text((44, 52), 'श', font=f1, fill=(255, 255, 255, 255))
    d.text((120, 26), 'शर्मा परिवार', font=f1, fill=(170, 185, 255, 255))
    d.text((120, 74), 'दादाजी typing…', font=f2, fill=(255, 255, 255, 255))
    a = np.asarray(im).astype(np.float32) / 255
    return np.dstack([a[..., 2::-1][..., :3], a[..., 3:4]])  # RGBA->BGRA
CARD = make_card()

# ---------- face sheet: 6 cells, aligned to the neutral face with ECC
faces = cv2.imread(W + 'faces.png').astype(np.float32) / 255
fm = cv2.imread(W + 'work/faces_m.png', 0).astype(np.float32) / 255
CH, CW = faces.shape[0] // 2, faces.shape[1] // 3
cells = [(faces[r*CH:(r+1)*CH, c*CW:(c+1)*CW], fm[r*CH:(r+1)*CH, c*CW:(c+1)*CW]) for r in range(2) for c in range(3)]
ref = cv2.GaussianBlur(cv2.cvtColor(cells[0][0], cv2.COLOR_BGR2GRAY), (0, 0), 3)
def head_centre(m):
    ys, xs = np.where(m[:560] > 0.5)
    return xs.mean(), ys.min()
c0 = head_centre(cells[0][1])
aligned = []
for img, m in cells:
    g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (0, 0), 3)
    ci = head_centre(m)
    Mw = np.float32([[1, 0, ci[0] - c0[0]], [0, 1, ci[1] - c0[1]]])   # init from the matte, then refine
    try:
        _, Mw = cv2.findTransformECC(ref, g, Mw, cv2.MOTION_AFFINE,
                                     (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error:
        print('ECC failed, using matte init')
    print('align', np.round(Mw, 3).tolist())
    ai = cv2.warpAffine(img, Mw, (CW, CH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    am = cv2.warpAffine(fill_holes(m), Mw, (CW, CH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    aligned.append((ai, am))
NEU, CLOSED, AA, OO, EE, SCARED = range(6)

def soft_ellipse(cx, cy, rx, ry, feather=14):
    m = np.zeros((CH, CW), np.float32)
    cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1, -1)
    return cv2.GaussianBlur(m, (0, 0), feather)[..., None]
EYES = soft_ellipse(655, 395, 175, 62)
MOUTH = soft_ellipse(655, 525, 85, 58, 10)

def face_state(eyes_closed, mouth, scared_amt):
    base, alpha = aligned[NEU]
    img = base.copy()
    if mouth is not None:
        img = img * (1 - MOUTH) + aligned[mouth][0] * MOUTH
    if eyes_closed > 0:
        e = EYES * eyes_closed
        img = img * (1 - e) + aligned[CLOSED][0] * e
    if scared_amt > 0:
        s, sa = aligned[SCARED]
        img = img * (1 - scared_amt) + s * scared_amt
        alpha = alpha * (1 - scared_amt) + sa * scared_amt
    return img, alpha

def relight_bust(img, alpha, glow):
    h, w = alpha.shape
    yy = np.linspace(0, 1, h)[:, None, None]; xx = np.linspace(0, 1, w)[None, :, None]
    out = img * (0.62 + 0.08 * (1 - xx)) * np.array([1.10, 0.95, 0.85])
    out += img * np.clip(0.22 * (1 - xx), 0, 1) * np.array([0.25, 0.55, 0.95])         # lamp, left
    out += img * glow * np.clip((yy - 0.35) / 0.65, 0, 1) ** 1.5 * np.array([0.95, 0.80, 0.55])  # phone glow from below
    edge = np.clip(alpha - np.roll(alpha, 10, axis=1), 0, 1)
    out += cv2.GaussianBlur(edge, (0, 0), 3)[..., None] * np.array([0.60, 0.40, 0.20])
    return np.dstack([np.clip(out, 0, 1), alpha]).astype(np.float32)

# close-up background: wall + lamp area, heavily blurred (lens blur)
BG_B = cv2.GaussianBlur(room, (0, 0), 16) * 0.80

def shake(t, t0, amp, dur=0.35):
    if t < t0 or t > t0 + dur: return 0.0, 0.0
    k = int((t - t0) * FPS); d = amp * (1 - (t - t0) / dur) ** 2
    sgn = 1 if k % 2 == 0 else -1
    return sgn * d, -sgn * d * 0.6

# ---------- render
for i in range(NF):
    t = i / FPS
    if t < T_A:
        p = ease(t / T_A)
        z = Z0 * (1.18 + 0.12 * p)
        camx, camy = 820 + 120 * p, 1380 + 110 * p
        tx, ty, push = 38 - 76 * p, -10 + 20 * p, 0.06 * p
        frame = warp_room(camx, camy, z, tx, ty, push)
        # contact shadow under her feet
        M = card_affine(camx, camy, z, tx, ty, push, DC, SX, SY, 1.0, 0, 0)
        fx, fy = M[0, 2], M[1, 2]
        sh = np.zeros((FH, FW), np.float32)
        cv2.ellipse(sh, (int(fx), int(fy)), (int(150 * M[0, 0]), int(26 * M[0, 0])), 0, 0, 360, 0.55, -1)
        frame *= (1 - cv2.GaussianBlur(sh, (0, 0), 14))[..., None]
        breath = 1 + 0.006 * math.sin(2 * math.pi * t / 2.4)
        M = card_affine(camx, camy, z, tx, ty, push, DC, SX, SY, K_BODY * breath, FEET[0], FEET[1])
        frame = comp(frame, body_rgba, M)
        # phone buzz at 1.5 s: screen glow pulses + notification card pops above the phone
        px = M[0, 0] * PHX + M[0, 2]; py = M[1, 1] * PHY + M[1, 2]
        if t > 1.5:
            g = 0.55 + 0.25 * math.sin(2 * math.pi * 9 * t) * (1 if t < 2.1 else 0.3)
            glow = np.zeros((FH, FW), np.float32)
            cv2.circle(glow, (int(px), int(py)), 34, 1, -1)
            glow = cv2.GaussianBlur(glow, (0, 0), 30)[..., None]
            frame = np.clip(frame + glow * g * np.array([1.0, 0.85, 0.6]), 0, 1)
            pop = easeout((t - 1.55) / 0.3)
            if pop > 0:
                sc = 0.6 + 0.4 * pop
                ch_, cw_ = CARD.shape[:2]
                Mc = np.float32([[sc, 0, px - cw_ * sc / 2], [0, sc, py - 230 - 60 * pop]])
                c = CARD.copy(); c[..., 3] *= pop
                frame = comp(frame, c, Mc)
    else:
        tb = t - T_A
        p = ease(tb / (T_END - T_A))
        # background: blurred room around the desk lamp, slight drift (parallax)
        frame = warp_room(560 - 40 * p, 1500, Z0 * 1.9, 0, 0, 0, src=BG_B)
        blink = 0.0
        for b0 in (0.45, 1.25):
            if b0 <= tb < b0 + 0.17: blink = 1.0
        mouth = None
        if 1.05 <= tb < 1.55: mouth = OO          # gasp at the 2nd buzz
        scared = ease((tb - 1.55) / 0.12)
        glow = 0.25 + 0.35 * ease((tb - 0.9) / 0.4)
        img, alpha = face_state(blink if scared < 0.5 else 0.0, mouth if scared < 1 else None, scared)
        bust = relight_bust(img, alpha, glow)
        sc = 2.75 + 0.18 * p + 0.10 * easeout((tb - 1.55) / 0.25)   # push-in, small punch on the scare
        dx, dy = shake(tb, 1.55, 18)
        cx, cy = 655, 420   # face centre in the cell
        M = np.float32([[sc, 0, FW / 2 - sc * cx + dx], [0, sc, 1110 - sc * cy + dy]])
        frame = comp(frame, bust, M)
        # vignette, darker on the scare
        v = 1 - 0.55 * (((uu - FW / 2) / FW) ** 2 + ((vv - FH / 2) / FH) ** 2) * (1 + 0.6 * scared)
        frame *= np.clip(v, 0, 1)[..., None]
    # slight film grain
    frame = np.clip(frame + np.random.normal(0, 0.008, (FH, FW, 1)), 0, 1)
    cv2.imwrite(OUT + '%04d.jpg' % i, (frame * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 94])
    if i % 24 == 0: print('frame', i, flush=True)
print('done', NF)
