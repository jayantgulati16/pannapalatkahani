"""Ep 18 (3D-cartoon rebuild): overlays on the rendered 3D frames — rip insert, Erase-X app screens, title, badge, subtitles,
notification, end card, grain. Same timeline + voices as the 2.5D build (work/timeline.json). -> work/o3d/%05d.jpg"""
import sys, os, glob, math, cv2, numpy as np
sys.path.insert(0, '/home/claude/ep18'); sys.argv = ['x', 'none']; __file__ = '/home/claude/ep18/ep18.py'
exec(open('/home/claude/ep18/ep18.py').read().split("if __name__")[0])   # app_screen, phone_frame, notif_card, particles, P_*, SUBS, T, D …
SRC = '/home/claude/ep18/d3f/'; OUT = '/home/claude/ep18/work/o3d/'; os.makedirs(OUT, exist_ok=True)
files = {}
for f in glob.glob(SRC + 'f_*.jpg'):
    files[int(round(float(os.path.basename(f)[2:-4]) * FPS))] = f
NF = int(T['fin'] * FPS) + 1
RNG2 = np.random.default_rng(5)

def base(i):
    k = i
    while k not in files and k > 0: k -= 1
    return cv2.imread(files[k]).astype(np.float32) / 255

def over(f, t):
    if T['rip'] <= t < T['rip_end']:                       # slow-mo rip of the scooter painting (Aarav's painting, painted art)
        q = (t - T['rip']) / (T['rip_end'] - T['rip']); f = f * 0.55; sc = 1.12 + 0.08 * q
        if q < 0.22: f = place(f, P_WHOLE, FW / 2, FH / 2 - 80, sc, 0)
        else:
            s = easeout((q - 0.22) / 0.78); gap = 430 * sc / 2 + 4
            f = place(f, P_LEFT, FW / 2 - gap + 2 - 170 * s, FH / 2 - 80 + 120 * s, sc, 9 * s)
            f = place(f, P_RIGHT, FW / 2 + gap - 2 + 170 * s, FH / 2 - 80 + 150 * s, sc, -11 * s)
            f = particles(f, t, T['rip'] + 0.25, FW / 2, FH / 2 - 200, n=14, seed=9, cols=[(0.95, 0.95, 0.92)])
        f = vignette(f, 0.6)
    if T['app'] <= t < T['s4']:                            # app intro on the phone
        q = t - T['app']; f = f * 0.9
        tg = 0 if t < T['n2'] + 0.55 * D('n2') else (1 if t < T['n2'] + 0.8 * D('n2') else 2)
        f = phone_frame(f, app_screen('intro', tagline=tg), t, sc=0.98 + 0.03 * ease(q / 4), rot=-2 + 1.5 * ease(q / 4))
    if T['s4_scr'] <= t < T['s5']:                         # typing -> confirm -> tap
        nw = len(TYPED.split(' '))
        kw = int(min(nw, 3 + (nw - 3) * (t - T['s4_scr']) / max(0.2, T['a1'] + D('a1') - T['s4_scr'])))
        dlg = ease((t - T['x1'] + 0.15) / 0.3); tap = min(1, max(0, (t - T['tap']) / 0.35)) if t >= T['tap'] else 0.0
        f = phone_frame(f * 0.9, app_screen('type', k_words=kw, dialog=dlg, tap=tap, caret=(int(t * 3) % 2 == 0)), t, sc=1.0)
        if t >= T['tap']: f = np.clip(f + max(0, 1 - (t - T['tap']) / 0.45) * 0.6 * np.array([1.0, 0.9, 0.5]), 0, 1)
    if T['rip_end'] <= t < T['rip_end'] + 2.6:              # title
        a = min(1, (t - T['rip_end']) / 0.3) * min(1, (T['rip_end'] + 2.6 - t) / 0.3)
        ti = text_rgba(['Erase-X'], 84, fill=(235, 252, 255), stroke=7); ti2 = text_rgba(['भाग 1'], 54, fill=(90, 235, 255), stroke=6)
        ti[..., 3] *= a; ti2[..., 3] *= a; f = place(f, ti, FW / 2, 300, 1.0); f = place(f, ti2, FW / 2, 390, 1.0)
    if t >= T['s8']:                                       # "kaam poora hua ✓"
        te = min(t, T['end']); pop = easeout((te - T['s8'] - 0.25) / 0.35)
        if pop > 0: c = notif_card().copy(); c[..., 3] *= pop; f = place(f, c, FW / 2, 420 - 40 * pop, 0.8 + 0.2 * pop)
    if t >= T['end']:                                      # end card
        a = ease((t - T['end']) / 0.4); f = f * (1 - 0.6 * a)
        for txt, y, sz, col in [('भाग 2 · कल शाम 7:30', 760, 86, (90, 235, 255)), ('Follow करो · @pannapalatkahani', 900, 54, (255, 255, 255)), ('आप कौन-सी याद मिटाते? ↓', 1180, 60, (255, 214, 90))]:
            im = text_rgba([txt], sz, fill=col, stroke=7); im[..., 3] *= a; f = place(f, im, FW / 2, y, 1.0)
    if t > 0.4: f = place(f, text_rgba(['भाग 1'], 40, fill=(255, 255, 255), stroke=5), 120, 110, 1.0)
    for vid, spk, lines in SUBS:
        t0, d = T[vid], D(vid)
        if t0 - 0.05 <= t <= t0 + d + 0.2:
            i = min(len(lines) - 1, int((t - t0) / (d / len(lines)))) if t >= t0 else 0
            f = subtitle(f, lines[i], spk if spk else None, SPK_COL.get(spk, (255, 214, 90)))
    return np.clip(f + RNG2.normal(0, 0.006, (FH, FW, 1)), 0, 1)

if __name__ == '__main__' or True:
    a0 = int(sys.argv_post[0]) if 'argv_post' in dir(sys) else 0
ONLY = [int(x) for x in os.environ.get("ONLY", "").split(",") if x]
for i in (ONLY or range(NF)):
    t = i / FPS
    cv2.imwrite(OUT + '%05d.jpg' % i, (over(base(i), t) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
    if i % 200 == 0: print('post', i, flush=True)
print('done', NF, 'missing', [k for k in range(NF) if k not in files][:20])
