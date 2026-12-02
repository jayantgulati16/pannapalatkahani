"""Score + foley + Gemini voice for "आख़िरी मेट्रो (भाग 2)" (Ep 15) — HORROR with a mother's heart → out/mix.wav
D minor. Under everything the last metro: a low rumble and the wheel joints (clack-clack). The MAA theme (D–F–A–G–F–E–D, a simple
lullaby) is planted on a music box under the old woman and returns, broken and slow, when she says "बेटा…" — it pays off in भाग 2.
Dread = a contrabass/cello minor-second drone; scares = stinger (gran cassa + gong + violin cluster + low brass) + light flicker buzz;
the run = spiccato cellos + footsteps. Original melodies. Voices: voice/<id>.wav (Gemini TTS)."""
import sys, os, json
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.environ.get('LIB') or os.path.abspath(os.path.join(HERE, '../..'))
sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, lp, hp, noise, click, thump, whoosh, ding, heartbeat, clack, step, rumble, brown

S.seed(15)
EVJ = json.load(open(os.path.join(HERE, 'events.json')))
DUR, EV = EVJ['dur'], EVJ['ev']
N = int((DUR + 1.0) * SR)
rng = np.random.default_rng(15)
st = {k: np.zeros((N, 2), np.float32) for k in ['bass', 'str', 'mel', 'keys', 'perc', 'foley', 'amb', 'voice']}
CU = {e['id']: e['t'] for e in EV if e['type'] == 'cue'}

def samp(k, inst, t, p, d, v=.6, pan=0., g=1., attack=0., release=None):
    if t >= DUR: return
    add(st[k], S.note(inst, p, d, v, release=release, attack=attack), t, g, pan)
def hit(k, inst, var, t, v=.6, pan=0.): add(st[k], S.hit(inst, var, v), t, 1.0, pan)
def dread(t0, t1, v=.12, lo='D1', hi='Eb2'):
    t = t0
    while t < t1 - .3:
        d = min(4.6, t1 - t + .6)
        samp('bass', 'contrabass', t, lo, d, v, -.15, attack=.8, release=1.2); samp('str', 'cellos', t + .1, hi, d, v * .8, .15, attack=.9, release=1.2); t += 4.2
def cluster(t, d, v=.08, notes=('A5', 'Bb5', 'D6', 'Eb6')): [samp('str', 'violins_trem', t + i * .05, p, d, v, (-.35, .35)[i % 2], attack=min(1.5, d * .5), release=.6) for i, p in enumerate(notes)]
def stinger(t, v=1.0):
    hit('perc', 'gran_cassa', None, t, .9 * v, 0); hit('perc', 'gong', None, t, .5 * v, 0)
    [samp('str', 'violins', t + i * .01, p, 1.6, .32 * v, (-.3, .3)[i % 2], attack=.01) for i, p in enumerate(['D5', 'Eb5', 'A5', 'Bb5'])]
    [samp('mel', m, t, p, 1.8, .45 * v, 0, attack=.02) for m, p in [('trombone', 'D2'), ('tuba', 'Eb1'), ('horn', 'A2')]]
def musicbox(t, notes, v=.13, beat=.42):
    for p, b in notes:
        if p: samp('keys', 'glockenspiel', t, p, 1.6, v, .25); samp('keys', 'kalimba', t + .012, p, 1.2, v * .6, -.25)
        t += b * beat
    return t
def pad(t, d, ch, v=.1): [samp('str', 'violins' if S.midi(p) > 60 else 'violas', t + i * .05, p, d, v, (-.25, .25)[i % 2], attack=1.0, release=1.2) for i, p in enumerate(ch)]
def vib(t, d, ch, v=.08): [samp('keys', 'vibraphone_bowed', t + i * .12, p, d, v, (-.3, .3)[i % 2], attack=.5, release=1.2) for i, p in enumerate(ch)]
def cello(t, notes, v=.26, pan=-.15, beat=.5):
    for p, b in notes:
        if p: samp('mel', 'cellos', t, p, b * beat + .3, v, pan, attack=.2)
        t += b * beat
MAA = [('D5', 1), ('F5', 1), ('A5', 2), ('G5', 1), ('F5', 1), ('E5', 2), ('D5', 3)]
MAA2 = [('A4', 1), ('C5', 1), ('D5', 2), ('F5', 1), ('E5', 1), ('D5', 4)]
MAJ = [('D5', 1), ('F#5', 1), ('A5', 2), ('G5', 1), ('F#5', 1), ('E5', 2), ('D5', 3)]
MAJ2 = [('A4', 1), ('B4', 1), ('D5', 2), ('F#5', 1), ('E5', 1), ('D5', 4)]
def flute(t, notes, v=.3, pan=.15, beat=.5):
    for p, b in notes:
        if p: samp('mel', 'flute', t, p, b * beat + .15, v, pan, attack=.06)
        t += b * beat
    return t
def violin(t, notes, v=.32, pan=-.1, beat=.5):
    for p, b in notes:
        if p: samp('mel', 'violin', t, p, b * beat + .25, v, pan, attack=.12)
        t += b * beat
    return t
def harp(t, ps, step=.16, v=.26, pan=.1): [samp('keys', 'harp', t + i * step, p, 2.0, v, pan) for i, p in enumerate(ps)]
c = CU
# A: recap — where भाग 1 ended: dread + the Maa theme (minor) on the music box
dread(c['A'], c['C'], .1); musicbox(c['A'] + .6, MAA, .08, .6)
# B: his fear — heartbeat (foley), a thin cluster
cluster(c['B'], 2.0, .05, ('A5', 'Bb5'))
# C: "डरो मत बेटा…" — the dread melts into a warm pad, the theme softly
pad(c['C'] + .3, 8.0, ['D3', 'A3', 'F4'], .08); musicbox(c['C'] + 1.0, MAA, .08, .7)
# D: the tiffin, the name — glass shimmer; midnight bell (foley bell + tubular bell)
vib(c['D'] + .2, 4.0, ('D5', 'F5', 'A5'), .06); samp('perc', 'tubular_bells', 18.5, 'D3', 4.0, .32, 0)
# E: flashback (sepia) — warm and nostalgic: harp + flute play the theme in MAJOR
harp(c['E'] + .3, ['D3', 'A3', 'D4', 'F#4', 'A4', 'D5'], .2, .22); flute(c['E'] + 1.4, MAJ, .26, .15, .6); pad(c['E'] + .3, 7.5, ['D3', 'F#3', 'A3'], .06)
# F: the accident — everything cuts; then one low cello and sad strings
samp('mel', 'cellos', c['F'] + 1.2, 'D2', 5.0, .2, -.1, attack=1.0); pad(c['F'] + 1.6, 4.4, ['D3', 'F3', 'Bb3'], .06)
# G: "हर साल वो मेरा इंतज़ार करता है…" — the theme on solo violin, minor, over strings
pad(c['G'] + .2, 8.0, ['D3', 'A3', 'F4'], .08); violin(c['G'] + 1.0, MAA, .22, -.1, .75)
# H: the station — almost nothing; I: Bittu alone — music box, slow, lonely
vib(c['H'] + 1.0, 3.6, ('A4', 'D5'), .05); musicbox(c['I'] + .3, MAA2, .09, .6)
# J: she is gone — glass, a held high note (wonder, not fear)
vib(c['J'] + .8, 6.0, ('D5', 'A5', 'E6'), .06); samp('keys', 'glass', c['J'] + 1.0, 'A6', 3.0, .12, .2)
# K: he carries the tiffin to Bittu — harp arpeggios
for i in range(3): harp(c['K'] + i * 1.2, ['D4', 'F#4', 'A4', 'D5'], .14, .18)
# L: Bittu recognises it — strings swell
pad(c['L'] + .2, 6.0, ['D3', 'A3', 'F4', 'A4'], .09); cello(c['L'] + 1.0, [('D3', 2), ('F3', 2), ('A3', 4)], .2, -.15, .7)
# M: the chit + his tears — the full theme in MAJOR (strings + music box), D major bloom on "बिल्कुल माँ के हाथ जैसी…"
pad(c['M'], 8.0, ['D3', 'F#3', 'A3', 'D4', 'F#4'], .11); musicbox(c['M'] + .4, MAJ, .1, .62); violin(c['M'] + 2.6, MAJ, .24, -.1, .62); samp('mel', 'horn', 70.6, 'D3', 4.0, .16, 0, attack=.6)
# N: Rohan calls his Maa — warm, flute theme
pad(c['N'], 6.6, ['G2', 'D3', 'B3', 'D4'], .08); flute(c['N'] + .8, MAJ2, .24, .15, .62)
# O: the train leaves with Amma in the window — the theme once more, resolving on D major
pad(c['O'], 7.0, ['D3', 'A3', 'D4', 'F#4'], .1); violin(c['O'] + .4, MAJ, .26, -.1, .7); musicbox(c['O'] + .4, MAJ, .07, .7); harp(c['O'] + 5.4, ['D3', 'A3', 'D4', 'F#4', 'A4', 'D5'], .18, .2)
# Z: end card — the theme's first notes, major, gentle
musicbox(c['Z'] + .4, MAJ[:4], .08, .6)

# ———————————————————— foley ————————————————————
def nz(x, v): return (x / (np.abs(x).max() + 1e-9) * v).astype(np.float32)
def tt_(d): return np.arange(int(round(d * SR))) / SR
def tone(d, f0, f1, v, shape=lambda tt, d: np.exp(-tt / (d / 3))):
    tt = tt_(d); f = f0 + (f1 - f0) * tt / d
    return nz(np.sin(2 * np.pi * np.cumsum(f) / SR) * shape(tt, d), v)
def train(d):   # the running train: low rumble + the wheel joints, slightly irregular
    n = int(d * SR); x = lp(brown(d)[:n], 160) * 1.0 + bp(noise(d)[:n], 200, 900) * .08
    x = nz(x, .07)
    t = .3
    while t < d - .3:
        for k in (0, .11):
            c_ = nz(clack(.5, .7), .045); i = int((t + k) * SR); x[i:i + len(c_)] += c_[:len(x) - i]
        t += .92 + .05 * rng.standard_normal()
    return x
def brake(d): tt = tt_(d); return nz(np.sin(2 * np.pi * np.cumsum(2400 + 300 * np.sin(2 * np.pi * 3 * tt)) / SR) * np.sin(np.pi * tt / d) ** 2 * .3 + lp(noise(d)[:len(tt)], 400) * .7, .07)
def chime():   # station announcement ding-dong (original two-tone)
    out = np.zeros(int(1.6 * SR))
    for k, f in enumerate([880, 698.5]): x = tone(.9, f, f, .1); i = int(k * .45 * SR); out[i:i + len(x)] += x
    return nz(out, .1)
def doors(): x = bp(noise(.9), 300, 2500)[:int(.9 * SR)] * np.sin(np.pi * tt_(.9) / .9) ** 1.5; return nz(x, .07)
def beep(d):
    out = np.zeros(int(d * SR) + SR)
    for k in range(int(d / .15)): x = tone(.08, 2000, 2000, .05, lambda tt, d: np.ones_like(tt)); i = int(k * .15 * SR); out[i:i + len(x)] += x
    return out.astype(np.float32)
def foot(): x = thump(.8, 85).astype(np.float64); n = bp(noise(.08), 300, 3000)[:int(.08 * SR)] * np.exp(-tt_(.08) / .015); x[:len(n)] += n * .6; return nz(x, .1)
def hum(d): x = lp(noise(d), 300)[:int(d * SR)] + .3 * np.sin(2 * np.pi * 100 * tt_(d))[:int(d * SR)]; return nz(x, .02)
def buzz(d): tt = tt_(d); x = np.sign(np.sin(2 * np.pi * 120 * tt)) * (np.sin(2 * np.pi * 9 * tt) > -.2); return nz(lp(x, 1200) * .5, .07)
def vibrate(d):
    out = np.zeros(int(d * SR) + SR)
    for k in range(int(d / 1.0)): L = .5; x = lp(np.sign(np.sin(2 * np.pi * 180 * tt_(L))), 600) * np.sin(np.pi * tt_(L) / L); i = int(k * SR); out[i:i + len(x)] += x[:len(out) - i]
    return nz(out, .05)

def screech(): tt = tt_(1.4); x = bp(noise(1.4), 1800, 4200)[:len(tt)] * (1 + .5 * np.sin(2 * np.pi * 9 * tt)) * np.sin(np.pi * tt / 1.4) ** .5; return nz(x, .16)
def paper(): x = bp(noise(.5), 900, 5000)[:int(.5 * SR)] * np.exp(-tt_(.5) / .14); return nz(x, .06)
def clinkS(): tt = tt_(.4); x = (np.sin(2 * np.pi * 2300 * tt) + .5 * np.sin(2 * np.pi * 3900 * tt)) * np.exp(-tt / .08); return nz(x, .06)
def bell(): tt = tt_(4.0); x = sum(np.sin(2 * np.pi * f * tt) * a for f, a in [(146.8, 1), (293.7, .5), (440.0, .3), (587.3, .2)]) * np.exp(-tt / 1.4); return nz(x, .12)
F = st['foley']
for e in EV:
    t, ty = e['t'], e['type']
    if ty == 'train': add(st['amb'], train(e['dur']), t, 1.0, 0)
    elif ty == 'heartbeat':
        n = max(1, int(e['dur'] / .8))
        for k in range(n): add(F, nz(heartbeat(.9), .26), t + k * .8, 1.0, 0)
    elif ty == 'bell': add(F, bell(), t, 1.0, 0)
    elif ty == 'whoosh': add(F, whoosh(.35, .25), t - .1, .4, 0)
    elif ty == 'screech': add(F, screech(), t - .9, 1.0, .1); add(F, nz(thump(1.0, 60), .5), t + .35, 1.0, 0)
    elif ty == 'brake': add(F, brake(e['dur']), t, 1.0, 0)
    elif ty == 'chime': add(F, chime(), t, 1.0, 0)
    elif ty == 'doors': add(F, doors(), t, 1.0, .4)
    elif ty == 'platform': add(st['amb'], hum(e['dur']), t, 1.0, .3)
    elif ty == 'clink': add(F, clinkS(), t, 1.0, -.2)
    elif ty == 'walk':
        k = 0
        while k * .5 < e['dur']: add(F, foot(), t + k * .5, .7, (-.1, .1)[k % 2]); k += 1
    elif ty == 'paper': add(F, paper(), t, 1.0, 0)
    elif ty == 'beep': add(F, beep(e['dur']), t, 1.0, .3)
    elif ty == 'depart': x = train(e['dur']); x = x * np.linspace(.4, 1.3, len(x)) * np.concatenate([np.ones(len(x) - int(1.5 * SR)), np.linspace(1, 0, int(1.5 * SR))])[:len(x)]; add(st['amb'], x.astype(np.float32), t, 1.0, -.3)

# ———————————————————— voice ————————————————————
V = st['voice']; vmask = np.zeros(N, np.float32)
for e in EV:
    if e['type'] != 'voice': continue
    f = os.path.join(HERE, 'voice', e['id'] + '.wav')
    if not os.path.exists(f): print('no voice', e['id']); continue
    x, sr = sf.read(f, dtype='float32')
    if x.ndim > 1: x = x.mean(1)
    if sr != SR: x = resample_poly(x, SR, sr).astype(np.float32)
    x = hp(x, 90).astype(np.float32); x = x / (np.abs(x).max() + 1e-9) * .8
    if e.get('who') == 'M':   # Amma: soft, a faint cold echo (she isn't quite here)
        z = np.concatenate([x, np.zeros(int(1.4 * SR), np.float32)])
        for dl, g in [(.08, .3), (.18, .2), (.33, .13), (.55, .08)]: d = int(dl * SR); z[d:d + len(x)] += g * lp(x, 3000)[:len(x)]
        x = (z / (np.abs(z).max() + 1e-9) * .8).astype(np.float32)
    add(V, x, e['t'], 1.0, 0)
    a = int(e['t'] * SR); vmask[a:a + len(x)] = 1
k = int(.15 * SR); sm = np.convolve(vmask, np.ones(k) / k, mode='same')

gains = {'bass': 1.1, 'str': 1.0, 'mel': .9, 'keys': .85, 'perc': .9}
mus = sum(st[k] * g for k, g in gains.items())
duck = 1 - .45 * sm
out = mus * duck[:, None] + st['foley'] * 1.15 + st['amb'] * (1 - .35 * sm)[:, None] + st['voice'] * 1.4
out = out[:int(DUR * SR)]
fade = int(.6 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
pk = np.abs(out).max(); out = out / pk * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), out, SR)
print('mix ok', out.shape, 'peak', pk)
