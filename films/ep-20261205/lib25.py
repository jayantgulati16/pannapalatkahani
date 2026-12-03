"""2.5D painted-look helpers (Panna Palat): depth-parallax backgrounds, relit cut-out cards, face-sheet rigs, text."""
import cv2, numpy as np, math
from PIL import Image, ImageDraw, ImageFont

FW, FH, FPS = 1080, 1920, 24
uu, vv = np.meshgrid(np.arange(FW, dtype=np.float32), np.arange(FH, dtype=np.float32))
FONT_B = '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'
FONT_R = '/usr/share/fonts/truetype/freefont/FreeSans.ttf'

def ease(t):
    t = min(max(t, 0.0), 1.0); return t * t * (3 - 2 * t)
def easeout(t):
    t = min(max(t, 0.0), 1.0); return 1 - (1 - t) ** 3
def lerp(a, b, t): return a + (b - a) * t

def fill_holes(m, max_frac=0.004):
    """fill only SMALL enclosed holes (eye whites, mouths); big gaps (e.g. between a newspaper and a leg) stay open"""
    b = (m > 0.5).astype(np.uint8)
    holes = 1 - b
    n, lab, st, _ = cv2.connectedComponentsWithStats(holes, connectivity=4)
    tot = m.shape[0] * m.shape[1]; inside = np.zeros_like(m)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        touches = x == 0 or y == 0 or x + w >= m.shape[1] or y + h >= m.shape[0]
        if not touches and a < max_frac * tot: inside[lab == i] = 1
    inside = cv2.erode(inside, np.ones((3, 3), np.uint8))
    return np.maximum(m, inside)

def largest_parts(m, keep_frac=0.002):
    """drop tiny specks (e.g. watermark residue) from a matte"""
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.4).astype(np.uint8))
    tot = m.shape[0] * m.shape[1]; keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > keep_frac * tot * 0.05: keep[lab == i] = 1
    keep = cv2.dilate(keep, np.ones((7, 7), np.uint8))
    return m * keep

class BG:
    def __init__(self, img_path, disp_path, blur=0):
        self.src = cv2.imread(img_path).astype(np.float32) / 255
        d = np.load(disp_path); self.disp = cv2.bilateralFilter(d, 9, 0.08, 9)
        self.H, self.W = self.src.shape[:2]; self.z0 = FW / self.W
        self.blurred = {}
    def get(self, blur):
        if not blur: return self.src
        if blur not in self.blurred: self.blurred[blur] = cv2.GaussianBlur(self.src, (0, 0), blur)
        return self.blurred[blur]
    def render(self, cam, blur=0):
        camx, camy, zf, tx, ty, push = cam['x'], cam['y'], cam['z'], cam.get('tx', 0), cam.get('ty', 0), cam.get('push', 0)
        roll = cam.get('roll', 0.0)
        z = self.z0 * zf
        du, dv = uu - FW / 2, vv - FH / 2
        if roll:
            c, s = math.cos(roll), math.sin(roll); du, dv = c * du + s * dv, -s * du + c * dv
        x0 = camx + du / z; y0 = camy + dv / z
        x, y = x0, y0
        for _ in range(2):
            dd = cv2.remap(self.disp, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            sc = 1 + push * dd
            x = camx + (x0 - camx) / sc - tx * dd
            y = camy + (y0 - camy) / sc - ty * dd
        return cv2.remap(self.get(blur), x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    def card_M(self, cam, dc, sx, sy, k, ax, ay):
        """affine sprite->frame for a flat card standing at disparity dc, sprite anchor (ax,ay) at room point (sx,sy)."""
        camx, camy, zf, tx, ty, push = cam['x'], cam['y'], cam['z'], cam.get('tx', 0), cam.get('ty', 0), cam.get('push', 0)
        z = self.z0 * zf; s = 1 + push * dc; a = z * s * k
        bx = FW / 2 + z * s * (sx - k * ax + tx * dc - camx)
        by = FH / 2 + z * s * (sy - k * ay + ty * dc - camy)
        M = np.float32([[a, 0, bx], [0, a, by]])
        roll = cam.get('roll', 0.0)
        if roll:
            R = cv2.getRotationMatrix2D((FW / 2, FH / 2), math.degrees(roll), 1.0)
            M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
        return M
    def dsp(self, x, y): return float(self.disp[int(y), int(x)])

def comp(dst, rgba, M):
    w = cv2.warpAffine(rgba, M, (FW, FH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = np.clip(w[..., 3:4], 0, 1)
    return dst * (1 - a) + w[..., :3] * a

def place(dst, rgba, x, y, sc, rot=0.0, ax=None, ay=None):
    """put sprite with its anchor (default centre) at frame (x,y), scale sc, rotation rot (deg)"""
    h, w = rgba.shape[:2]
    ax = w / 2 if ax is None else ax; ay = h / 2 if ay is None else ay
    M = cv2.getRotationMatrix2D((ax, ay), rot, sc)
    M[0, 2] += x - ax; M[1, 2] += y - ay
    return comp(dst, rgba, M.astype(np.float32))

LIGHTS = {  # base multiplier (BGR), key colour (BGR), key side (-1 left / +1 right), rim colour
    'night':   dict(base=(0.62, 0.55, 0.52), key=(0.25, 0.55, 0.95), side=-1, keyamt=0.32, rim=(0.70, 0.45, 0.20)),
    'morning': dict(base=(0.88, 0.92, 0.98), key=(0.35, 0.65, 1.00), side=-1, keyamt=0.22, rim=(0.55, 0.80, 1.00)),
    'blue':    dict(base=(0.75, 0.55, 0.45), key=(1.00, 0.80, 0.40), side=1, keyamt=0.35, rim=(1.00, 0.85, 0.40)),
}

def relight(img, alpha, light, extra=None):
    L = LIGHTS[light]; h, w = alpha.shape
    xx = np.linspace(0, 1, w)[None, :, None]
    side = (1 - xx) if L['side'] < 0 else xx
    out = img * np.array(L['base']) + img * np.clip(L['keyamt'] * side, 0, 1) * np.array(L['key'])
    sh = 9 if L['side'] < 0 else -9
    edge = np.clip(alpha - np.roll(alpha, sh, axis=1), 0, 1)
    out += cv2.GaussianBlur(edge, (0, 0), 3)[..., None] * np.array(L['rim']) * 0.8
    if extra is not None: out += extra
    return np.dstack([np.clip(out, 0, 1), alpha]).astype(np.float32)

class Sprite:
    def __init__(self, img_path, matte_path, light, clean=True):
        img = cv2.imread(img_path).astype(np.float32) / 255
        m = cv2.imread(matte_path, 0).astype(np.float32) / 255
        m = fill_holes(m)
        if clean: m = largest_parts(m)
        ys, xs = np.where(m > 0.5); pad = 16
        y0, y1, x0, x1 = max(ys.min() - pad, 0), ys.max() + pad, max(xs.min() - pad, 0), xs.max() + pad
        img, m = img[y0:y1, x0:x1], m[y0:y1, x0:x1]
        self.h, self.w = m.shape; self.bottom = ys.max() - y0
        self.rgba = {}
        self.img, self.m = img, cv2.GaussianBlur(m, (0, 0), 0.7)
        for L in LIGHTS: self.rgba[L] = relight(img, self.m, L)
        self.light = light
    def get(self, light=None): return self.rgba[light or self.light]

class Faces:
    """face sheet in a rows x cols grid, all cells aligned to cell `ref` (ECC init from the matte)."""
    def __init__(self, img_path, matte_path, rows, cols, ref, eyes, mouth):
        F = cv2.imread(img_path).astype(np.float32) / 255
        Mt = cv2.imread(matte_path, 0).astype(np.float32) / 255
        H, W = F.shape[:2]; self.ch, self.cw = H // rows, W // cols
        cells = [(F[r*self.ch:(r+1)*self.ch, c*self.cw:(c+1)*self.cw], Mt[r*self.ch:(r+1)*self.ch, c*self.cw:(c+1)*self.cw])
                 for r in range(rows) for c in range(cols)]
        def hc(m):
            ys, xs = np.where(m[:int(self.ch * 0.7)] > 0.5); return xs.mean(), ys.min()
        refg = cv2.GaussianBlur(cv2.cvtColor(cells[ref][0], cv2.COLOR_BGR2GRAY), (0, 0), 3)
        c0 = hc(cells[ref][1]); self.cells = []
        for img, m in cells:
            g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (0, 0), 3)
            ci = hc(m); Mw = np.float32([[1, 0, ci[0] - c0[0]], [0, 1, ci[1] - c0[1]]])
            try:
                _, Mw = cv2.findTransformECC(refg, g, Mw, cv2.MOTION_AFFINE, (3, 200, 1e-6), None, 5)
            except cv2.error:
                pass
            ai = cv2.warpAffine(img, Mw, (self.cw, self.ch), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
            am = cv2.warpAffine(fill_holes(m), Mw, (self.cw, self.ch), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
            self.cells.append((ai, am))
        self.EYES = self._ell(*eyes); self.MOUTH = self._ell(*mouth, feather=9)
    def _ell(self, cx, cy, rx, ry, feather=13):
        m = np.zeros((self.ch, self.cw), np.float32)
        cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1, -1)
        return cv2.GaussianBlur(m, (0, 0), feather)[..., None]
    def state(self, base, mouth=None, blink=0.0, closed_idx=1, xfade=None):
        img, alpha = self.cells[base][0].copy(), self.cells[base][1]
        if xfade is not None:
            idx, a = xfade
            img = img * (1 - a) + self.cells[idx][0] * a; alpha = alpha * (1 - a) + self.cells[idx][1] * a
        if mouth is not None: img = img * (1 - self.MOUTH) + self.cells[mouth][0] * self.MOUTH
        if blink > 0: e = self.EYES * blink; img = img * (1 - e) + self.cells[closed_idx][0] * e
        return img, alpha

# ---------- text
def text_rgba(lines, size=56, bold=True, fill=(255, 255, 255), stroke=6, stroke_fill=(0, 0, 0), align='center', spacing=14, width=None):
    f = ImageFont.truetype(FONT_B if bold else FONT_R, size, layout_engine=ImageFont.Layout.RAQM)
    if isinstance(lines, str): lines = [lines]
    tmp = Image.new('RGBA', (10, 10)); d = ImageDraw.Draw(tmp)
    boxes = [d.textbbox((0, 0), l, font=f, stroke_width=stroke) for l in lines]
    wmax = max(b[2] - b[0] for b in boxes) + 20; lh = [b[3] - b[1] for b in boxes]
    H = sum(lh) + spacing * (len(lines) - 1) + 30
    im = Image.new('RGBA', (width or wmax, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 10
    for l, b, h in zip(lines, boxes, lh):
        if isinstance(fill, list): col = fill[lines.index(l)]
        else: col = fill
        wl = b[2] - b[0]; x = ((width or wmax) - wl) / 2 if align == 'center' else 10
        d.text((x - b[0], y - b[1]), l, font=f, fill=col, stroke_width=stroke, stroke_fill=stroke_fill)
        y += h + spacing
    a = np.asarray(im).astype(np.float32) / 255
    return np.dstack([a[..., 2::-1][..., :3], a[..., 3:4]])

SUB_CACHE = {}
def subtitle(dst, text, speaker=None, spk_col=(255, 214, 90), y=1560, alpha=1.0):
    key = (text, speaker)
    if key not in SUB_CACHE:
        f = ImageFont.truetype(FONT_B, 54, layout_engine=ImageFont.Layout.RAQM)
        # wrap to <= 900 px
        words = text.split(' '); lines = []; cur = ''
        tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
        pre = (speaker + ': ') if speaker else ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if tmp.textlength((pre if not lines else '') + t, font=f) > 940 and cur: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        im = Image.new('RGBA', (FW, 80 * len(lines) + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i, l in enumerate(lines):
            segs = [(speaker + ': ', spk_col), (l, (255, 255, 255))] if (speaker and i == 0) else [(l, (255, 255, 255))]
            tw = sum(d.textlength(s, font=f) for s, _ in segs); x = (FW - tw) / 2; yy = 12 + i * 78
            for s, col in segs:
                d.text((x, yy), s, font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0)); x += d.textlength(s, font=f)
        a = np.asarray(im).astype(np.float32) / 255
        SUB_CACHE[key] = np.dstack([a[..., 2::-1][..., :3], a[..., 3:4]])
    s = SUB_CACHE[key].copy(); s[..., 3] *= alpha
    # soft dark fade behind the subtitle
    h = s.shape[0]; y0 = int(y - 40); y1 = min(FH, int(y + h + 30))
    g = np.linspace(0, 1, y1 - y0)[:, None, None]; g = np.minimum(g * 3, 1) * np.minimum((1 - g) * 3, 1) * 0.45 * alpha
    dst[y0:y1] *= (1 - g)
    M = np.float32([[1, 0, 0], [0, 1, y]])
    return comp(dst, s, M)

def vignette(dst, amt=0.5):
    v = 1 - amt * (((uu - FW / 2) / FW) ** 2 + ((vv - FH / 2) / FH) ** 2) * 2
    return dst * np.clip(v, 0, 1)[..., None]

def grain(dst, rng, amt=0.008):
    return np.clip(dst + rng.normal(0, amt, (FH, FW, 1)), 0, 1)

def shake_off(t, t0, amp, dur=0.35):
    if t < t0 or t > t0 + dur: return 0.0, 0.0
    k = int((t - t0) * FPS); d = amp * (1 - (t - t0) / dur) ** 2
    sg = 1 if k % 2 == 0 else -1
    return sg * d, -sg * d * 0.6
