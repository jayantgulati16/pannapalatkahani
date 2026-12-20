"""Score + foley + Gemini voice for "ठंडा बुर्ज" (Ep 22, Chaar Sahibzade) → out/mix.wav
D minor lament: a tanpura-like drone; proud horns + timpani at Chamkaur; a lonely bansuri in the freezing tower; a tender warm pad for
Moti Ram Mehra's milk; dark low strings + gold sparkle in the court; a rising violin of pride at the low door; tremolo strings climbing
with every brick, a gong on the last brick and then TOTAL SILENCE; a solo-violin lament under "9 और 6 साल"; reverent harmonium + bells
for Todar Mal's coins; a solo cello on Ansh's little juttis; hope in the harp when he gets up; full warm D major at the gurdwara.
Original melodies. Voices: voice/<id>.wav (Gemini TTS: Ansh Leda, Dadaji Charon, narrator Sulafat).
"""
import sys, os, json
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.environ.get('LIB') or os.path.abspath(os.path.join(HERE, '../..'))
sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, lp, hp, noise, click, thump, whoosh, ding, crash, heartbeat

S.seed(8)
EVJ = json.load(open(os.path.join(HERE, 'events.json')))
DUR = EVJ['dur'] if isinstance(EVJ, dict) and 'dur' in EVJ else 85.0
EV = EVJ['ev'] if isinstance(EVJ, dict) and 'ev' in EVJ else EVJ
N = int((DUR + 1.0) * SR)
rng = np.random.default_rng(8)
st = {k: np.zeros((N, 2), np.float32) for k in ['bass', 'str', 'mel', 'keys', 'perc', 'foley', 'amb', 'voice']}
CU = {e['id']: e['t'] for e in EV if e['type'] == 'cue'}
VO = {e['id']: e['t'] for e in EV if e['type'] == 'voice'}

def samp(k, inst, t, p, d, v=.6, pan=0., g=1., attack=0., release=None):
    if t >= DUR: return
    add(st[k], S.note(inst, p, d, v, release=release, attack=attack), t, g, pan)
def hit(k, inst, var, t, v=.6, pan=0.): add(st[k], S.hit(inst, var, v), t, 1.0, pan)
def drone(t0, t1, v=.13, lo='D2', hi='A2'):   # tanpura-like Sa–Pa, re-struck every 4 s
    t = t0
    while t < t1 - .5:
        d = min(4.4, t1 - t + .6)
        samp('str', 'cellos', t, lo, d, v, -.2, attack=.6, release=1.0); samp('str', 'violas', t + .05, hi, d, v * .8, .2, attack=.6, release=1.0)
        samp('bass', 'contrabass', t, 'D1', d, v * .9, 0, attack=.5, release=1.0); t += 4.0
def flute(t, notes, v=.32, pan=.15):   # notes: [(pitch, beats)], beat = .5 s
    for p, b in notes:
        if p: samp('mel', 'flute', t, p, b * .5 + .15, v, pan, attack=.06)
        t += b * .5
    return t
def violin(t, notes, v=.34, pan=-.1):
    for p, b in notes:
        if p: samp('mel', 'violin', t, p, b * .5 + .2, v, pan, attack=.12)
        t += b * .5
def harp(t, ps, step=.16, v=.3, pan=.1): [samp('keys', 'harp', t + i * step, p, 2.0, v, pan) for i, p in enumerate(ps)]
def harmonium(t, d, ch, v=.13): [samp('keys', 'organ_soft', t + i * .02, p, d, v, (-.2, .2)[i % 2], attack=.25, release=.6) for i, p in enumerate(ch)]
def pad(t, d, ch, v=.13): [samp('str', 'violins' if S.midi(p) > 60 else 'violas', t + i * .05, p, d, v, (-.25, .25)[i % 2], attack=1.0, release=1.2) for i, p in enumerate(ch)]
def shimmer(t, d, ch=('D5', 'F#5', 'A5', 'C#6'), v=.12): [samp('keys', 'vibraphone_bowed', t + i * .12, p, d, v, (-.3, .3)[i % 2], attack=.5, release=1.2) for i, p in enumerate(ch)]
def bell(t, p='D4', v=.3, pan=.2): samp('perc', 'tubular_bells', t, p, 3.0, v, pan)
def chimes(t, ps, v=.22, step=.09): [samp('perc', 'hand_chimes', t + i * step, p, 2.0, v, .25) for i, p in enumerate(ps)]
def tabla(t0, t1, bpm=72, v=.16):
    b = 60 / bpm; i = 0
    while t0 + i * b < t1: hit('perc', 'world_perc', 'darbuka_doom' if i % 4 == 0 else 'darbuka_tak', t0 + i * b, v * (1 if i % 4 == 0 else .6), -.15); i += 1


S.seed(22)
DM = ['D', 'E', 'F', 'G', 'A', 'Bb', 'C']
# A: the room at dawn — clock ticks, a soft harp, the drone waits
A0 = CU['A']; harp(A0 + .3, ['D4', 'F4', 'A4', 'D5'], .22, .16)
B0 = CU['B']; drone(B0, CU['C'] + .2, .09)
samp('str', 'cellos', B0 + 2.0, 'A2', 4.5, .16, -.1, attack=.8, release=1.0)
# C: Chamkaur — proud horns in D minor, timpani rolls, slow war drum
C0 = CU['C']; drone(C0, CU['D'] + .2, .12)
for i, (p, d) in enumerate([('D3', 1.5), ('F3', 1.0), ('A3', 2.0), ('G3', 1.0), ('F3', 1.0), ('E3', 1.0), ('D3', 2.0)]):
    samp('mel', 'horn', C0 + 1.0 + sum([1.5, 1.0, 2.0, 1.0, 1.0, 1.0, 2.0][:i]) * .75, p, d * .75 + .3, .34, 0, attack=.15)
tabla(C0 + .5, CU['D'] - .3, 60, .2)
for tt in (C0 + .2, C0 + 4.0): samp('perc', 'timpani', tt, 'D2', 2.4, .35)
samp('str', 'violins_trem', C0 + 4.0, 'A4', 3.6, .08, .2, attack=1.0)
# D: the Thanda Burj — wind, a lonely bansuri, the drone thins
D0 = CU['D']; drone(D0, CU['E'] + .2, .08, 'D2', 'A2')
flute(D0 + 1.2, [('A4', 2), ('Bb4', 1), ('A4', 1), ('G4', 1.5), ('F4', .5), ('E4', 1), ('D4', 3)], .26)
flute(D0 + 6.4, [('F4', 1), ('G4', 1), ('A4', 2), ('C5', 1), ('Bb4', 1), ('A4', 3)], .22)
# E: Moti Ram Mehra's milk — warmth: a soft F-major pad, harp
E0 = CU['E']; pad(E0, CU['E2'] - E0 + .4, ['F3', 'C4', 'A4'], .11); harp(E0 + .3, ['F4', 'A4', 'C5', 'F5'], .2, .2)
# E2: Ansh listening — one sustained cello
samp('str', 'cellos', CU['E2'], 'D3', 1.6, .18, 0, attack=.3)
# F: the court — dark low strings, a slow pulse, gold sparkle
F0 = CU['F']; samp('bass', 'contrabass', F0, 'D1', 6.4, .4, attack=.4)
for i in range(6): samp('str', 'cellos_pizz', F0 + .4 + i, 'D2' if i % 2 == 0 else 'C#2', .5, .35)
pad(F0 + 2, 4.4, ['Bb2', 'F3', 'D4'], .09)
# G: the low door — a firm violin rising in pride; timpani on "सिर नहीं झुका"
G0 = CU['G']; drone(G0, CU['H'] + .2, .1)
violin(G0 + 1.4, [('D4', 1), ('F4', 1), ('A4', 2), ('C5', 1), ('D5', 3), ('E5', 1), ('F5', 3)], .3)
samp('perc', 'timpani', G0 + 4.2, 'D2', 2.0, .4); samp('mel', 'horn', G0 + 4.2, 'D3', 2.0, .3)
# H: the wall — tremolo strings climb with the bricks, heartbeat pulse
H0 = CU['H']; T_LAST = CU['I']
for i, (a, b) in enumerate([('D4', 'F4'), ('E4', 'G4'), ('F4', 'A4'), ('G4', 'Bb4')]): [samp('str', 'violins_trem', H0 + .3 + i * 1.15 + j * .03, p, 1.4, .1 + .02 * i, (-.3, .3)[j], attack=.4) for j, p in enumerate((a, b))]
samp('bass', 'contrabass', H0, 'D1', T_LAST - H0, .35, attack=.5)
# I: the last brick — gong, then SILENCE (see the music mask)
hit('foley', 'gong', None, T_LAST, .5); samp('perc', 'timpani', T_LAST, 'D2', 1.0, .5)
# I2: "वो सिर्फ़ 9 और 6 साल के थे" — a solo violin lament, very soft, over a whisper of drone
I2 = CU['I2']; drone(I2, CU['J'] + .2, .06)
violin(I2 + .4, [('A5', 2), ('Bb5', 1), ('A5', 1), ('G5', 2), ('F5', 1), ('E5', 1), ('D5', 3)], .26)
# J: Todar Mal's coins — reverent harmonium, bells, a hint of D major
J0 = CU['J']; harmonium(J0, CU['K'] - J0 + .3, ['D3', 'A3', 'D4', 'F#4'], .1); bell(J0 + .2, 'D4', .25); bell(J0 + 3.4, 'A4', .2)
flute(J0 + 1.6, [('F#5', 2), ('E5', 1), ('D5', 1), ('E5', 2), ('A4', 2), ('D5', 3)], .2)
# K: Ansh's little juttis — a solo cello, then a violin answers
K0 = CU['K']; drone(K0, CU['K3'] + .2, .07)
for i, (p, d) in enumerate([('A3', 1.4), ('G3', .8), ('F3', 1.0), ('E3', 1.2), ('D3', 2.0)]): samp('str', 'cellos', K0 + .3 + sum([1.4, .8, 1.0, 1.2, 2.0][:i]), p, d + .3, .26, -.1, attack=.2)
violin(K0 + 3.0, [('F5', 1), ('E5', 1), ('D5', 3)], .2)
# K3: he gets up — harp rising, the strings open to D major
K3 = CU['K3']; harp(K3 + .2, ['D4', 'F#4', 'A4', 'D5', 'F#5', 'A5'], .16, .24); pad(K3 + .4, CU['L'] - K3, ['D3', 'A3', 'F#4'], .12)
# L: the gurdwara — warm D major: harmonium, flute, strings, bells
L0 = CU['L']; harmonium(L0, CU['Z'] - L0 + .3, ['D3', 'F#3', 'A3', 'D4'], .12); pad(L0, CU['Z'] - L0 + .3, ['D3', 'A3', 'D4', 'F#4', 'A4'], .13)
flute(L0 + .6, [('F#5', 1), ('A5', 1), ('B5', 2), ('A5', 1), ('F#5', 1), ('E5', 2), ('D5', 3)], .26); bell(L0 + .2, 'D5', .2); tabla(L0 + .5, CU['Z'] - .2, 66, .1)
# Z: end card — a last gentle flute phrase over the drone
Z0 = CU['Z']; drone(Z0, DUR, .08); flute(Z0 + .6, [('A4', 1), ('D5', 1), ('E5', 1), ('F#5', 2), ('E5', 1), ('D5', 3)], .2)

# ———————————————————— foley ————————————————————
def env(n, a=.004, r=.05):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e
def nz(x, v): return (x / (np.abs(x).max() + 1e-9) * v).astype(np.float32)
def tt_(d): return np.arange(int(round(d * SR))) / SR
def tone(d, f0, f1, v, shape=lambda tt, d: np.exp(-tt / (d / 3))):
    tt = tt_(d); f = f0 + (f1 - f0) * tt / d
    return nz(np.sin(2 * np.pi * np.cumsum(f) / SR) * shape(tt, d), v)
def crickets(d):
    out = np.zeros(int(d * SR) + SR)
    for k in range(int(d * 2.2)):
        i = int(rng.uniform(0, d) * SR); f = rng.uniform(4200, 5200)
        for j in range(3):
            c = tone(.035, f, f, .02, lambda tt, d: np.sin(np.pi * tt / d)); a = i + int(j * .055 * SR); out[a:a + len(c)] += c
    return out.astype(np.float32)
def birds(d):
    out = np.zeros(int(d * SR) + SR)
    for k in range(int(d * 2)):
        i = int(rng.uniform(0, d) * SR); c = tone(.09, rng.uniform(3000, 4200), rng.uniform(2400, 5000), .045, lambda tt, d: np.sin(np.pi * tt / d)); out[i:i + len(c)] += c
    return out.astype(np.float32)
def cough():
    out = np.zeros(int(.7 * SR))
    for a in (0, .22):
        x = bp(noise(.16), 300, 2200) * np.exp(-tt_(.16) / .05); i = int(a * SR); out[i:i + len(x)] += x
    return nz(out, .12)
def clink(f): tt = tt_(.25); return (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 2.7 * tt)) * np.exp(-tt / .05)
def coins(n, gold):
    out = np.zeros(int((n * .25 + .6) * SR))
    for k in range(n):
        x = clink(rng.uniform(2600, 3400) if gold else rng.uniform(1700, 2300)); i = int(k * (.09 if gold else .25) * SR); out[i:i + len(x)] += x
    return nz(out, .1 if gold else .09)
def hooves(d):
    out = np.zeros(int(d * SR) + SR)
    for k in range(int(d / .22)):
        x = nz(thump(.6, 140 + 40 * (k % 2)), .12); i = int(k * .22 * SR); out[i:i + len(x)] += x[:len(out) - i]
    return (out * np.linspace(.3, 1, len(out))).astype(np.float32)
def sparkle(d):
    out = np.zeros(int(d * SR) + 8000)
    for k in range(10):
        f = rng.uniform(2500, 5500); tt = tt_(.12); s = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .04)
        i = int(rng.uniform(0, d) * SR); out[i:i + len(s)] += s
    return nz(out, .05)
def scribble(d):
    tt = tt_(d); x = bp(noise(d), 1400, 4200)[:len(tt)] * (.35 + .65 * np.abs(np.sin(np.pi * 7 * tt)) ** 2)
    return nz(x * env(len(x), .02, .1), .04)

def wind(d):
    x = bp(noise(d + .5), 250, 1600)[:int(d * SR)]; tt = tt_(len(x) / SR)
    x = x * (.55 + .45 * np.sin(2 * np.pi * .23 * tt + 1.0) * np.sin(2 * np.pi * .07 * tt)) * env(len(x), 1.0, 1.0)
    return nz(x, .07)
def roomtone(d):
    out = np.zeros(int(d * SR) + SR)
    for k in range(int(d)):
        c = nz(click(2.2, .4), .035); i = int(k * SR); out[i:i + len(c)] += c[:len(out) - i]   # the wall clock
    return out.astype(np.float32)
def slide(): x = bp(noise(1.2), 300, 2500); return nz(x * env(len(x), .2, .4), .06)
def brick():
    x = nz(thump(.5, 90), .2); y = bp(noise(.25), 800, 3000) * np.exp(-tt_(.25) / .06); z = np.zeros(len(x)); z[:len(y)] += nz(y, .05)[:len(z)]
    return (x + z).astype(np.float32)
def rustle(d): x = bp(noise(d), 600, 5000); return nz(x * env(len(x), .1, .3) * (.5 + .5 * np.abs(np.sin(np.pi * 3 * tt_(len(x) / SR)))), .08)
def step(): return nz(thump(.4, 120), .14)

F = st['foley']; SIL = np.ones(N, np.float32)
for e in EV:
    t, ty = e['t'], e['type']
    if ty == 'room': add(st['amb'], roomtone(e['dur']), t, 1.0, .2)
    elif ty == 'wind': add(st['amb'], wind(e['dur']), t, 1.0, -.2)
    elif ty == 'birds': add(st['amb'], birds(e['dur']), t, 1.0, -.3)
    elif ty == 'whoosh': add(F, whoosh(.25, .25), t - .1, .4, 0)
    elif ty == 'step': add(F, step(), t, 1.0, .1)
    elif ty == 'slide': add(F, slide(), t, 1.0, 0)
    elif ty == 'clink': add(F, coins(6, True), t, 1.0, .1)
    elif ty == 'brick': add(F, brick(), t, 1.0, (-.2, .2)[int(t * 10) % 2])
    elif ty == 'coin': add(F, nz(clink(3000), .12), t, 1.0, .1)
    elif ty == 'razai': add(F, rustle(1.2), t, 1.0, -.1)
    elif ty == 'write': add(F, scribble(e['dur']), t, 1.0, .2)
    elif ty == 'silence':   # music and ambience drop out completely (the gong rings out alone at the wall)
        a, b = int((t + .35) * SR), int((t + e['dur']) * SR); r = int(.12 * SR)
        SIL[a:b] = 0; SIL[a - r:a] = np.minimum(SIL[a - r:a], np.linspace(1, 0, r)); SIL[b:b + r] = np.linspace(0, 1, r)
A = st['amb']; tone_ = lp(noise(DUR + 1.0), 400)[:N] * .003
A[:len(tone_), 0] += tone_; A[:len(tone_), 1] += tone_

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
    if False:
        y = np.concatenate([x, np.zeros(int(1.4 * SR), np.float32)])
        for dl, g in [(.09, .35), (.19, .25), (.33, .18), (.52, .12), (.8, .07)]: d = int(dl * SR); y[d:d + len(x)] += g * lp(x, 3500)[:len(x)]
        x = (y / (np.abs(y).max() + 1e-9) * .8).astype(np.float32)
    add(V, x, e['t'], 1.0, 0)
    a = int(e['t'] * SR); vmask[a:a + len(x)] = 1
k = int(.15 * SR); sm = np.convolve(vmask, np.ones(k) / k, mode='same'); duck = 1 - .55 * sm

gains = {'bass': 1.0, 'str': .95, 'mel': .9, 'keys': .85, 'perc': .8}
mus = sum(st[k] * g for k, g in gains.items())
out = mus * (duck * SIL)[:, None] + st['foley'] * 1.1 * (1 - .3 * sm)[:, None] + st['amb'] * ((1 - .3 * sm) * SIL)[:, None] + st['voice'] * 1.35
out = out[:int(DUR * SR)]
fade = int(.5 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
pk = np.abs(out).max(); out = out / pk * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), out, SR)
print('mix ok', out.shape, 'peak', pk)
