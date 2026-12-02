"""Score + foley + Gemini voice for "दादाजी typing…" (Ep 17) → out/mix.wav
The DADAJI theme: a slow lullaby (G minor at night, G major when love wins) on music box + celesta-like glockenspiel, then
strings and a solo cello for Dadi. The hook and twist 2 are eerie (high glass, tremolo clusters, a low drone); the breakfast
is a comedy beat (pizzicato + bassoon). Foley: phone typing taps, message ping, vibration, wind, the terrace door's creak and
slam, table bang, rattling cup, rolling pin, wall clock, soft steps, night crickets. Real CC0 heartbeat (films/sounds).
Original melodies. Voices: voice/<id>.wav (Gemini TTS), each levelled to the same speech RMS."""
import sys, os, json
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.environ.get('LIB') or os.path.abspath(os.path.join(HERE, '../..'))
sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, lp, hp, noise, thump, whoosh, brown

S.seed(17)
EVJ = json.load(open(os.path.join(HERE, 'events.json')))
DUR, EV = EVJ['dur'], EVJ['ev']
N = int((DUR + 1.0) * SR)
rng = np.random.default_rng(17)
st = {k: np.zeros((N, 2), np.float32) for k in ['bass', 'str', 'mel', 'keys', 'perc', 'foley', 'amb', 'voice']}
c = {e['id']: e['t'] for e in EV if e['type'] == 'cue'}

def samp(k, inst, t, p, d, v=.6, pan=0., attack=0., release=None):
    if 0 <= t < DUR: add(st[k], S.note(inst, p, d, v, release=release, attack=attack), t, 1.0, pan)
def hit(k, inst, t, v=.6, pan=0.):
    if 0 <= t < DUR: add(st[k], S.hit(inst, None, v), t, 1.0, pan)
def drone(t0, t1, v=.09, lo='G1', hi='Ab2'):
    t = t0
    while t < t1 - .3:
        d = min(4.6, t1 - t + .6); samp('bass', 'contrabass', t, lo, d, v, -.15, attack=.7, release=1.0); samp('str', 'cellos', t + .1, hi, d, v * .7, .15, attack=.8, release=1.0); t += 4.2
def cluster(t, d, v=.06, notes=('D6', 'Eb6', 'G6')): [samp('str', 'violins_trem', t + i * .05, p, d, v, (-.3, .3)[i % 2], attack=min(1.2, d * .5), release=.5) for i, p in enumerate(notes)]
def box(t, notes, v=.12, beat=.45):
    for p, b in notes:
        if p: samp('keys', 'glockenspiel', t, p, 1.5, v, .2); samp('keys', 'kalimba', t + .012, p, 1.1, v * .55, -.2)
        t += b * beat
    return t
def cello(t, notes, v=.24, beat=.5):
    for p, b in notes:
        if p: samp('mel', 'cellos', t, p, b * beat + .3, v, -.1, attack=.2)
        t += b * beat
def violin(t, notes, v=.24, beat=.5):
    for p, b in notes:
        if p: samp('mel', 'violin', t, p, b * beat + .25, v, .1, attack=.12)
        t += b * beat
def pad(t, d, ch, v=.08): [samp('str', 'violins' if S.midi(p) > 60 else 'violas', t + i * .05, p, d, v, (-.25, .25)[i % 2], attack=1.0, release=1.2) for i, p in enumerate(ch)]
def harp(t, ps, step=.16, v=.22): [samp('keys', 'harp', t + i * step, p, 2.0, v, .1) for i, p in enumerate(ps)]
TH_MIN = [('D5', 1), ('Bb4', 1), ('G4', 2), ('A4', 1), ('Bb4', 1), ('C5', 1), ('A4', 1), ('G4', 3)]
TH_MAJ = [('D5', 1), ('B4', 1), ('G4', 2), ('A4', 1), ('B4', 1), ('C5', 1), ('A4', 1), ('G4', 3)]

# A: the hook — the theme on the music box, broken and slow, over a drone; a glass note when "typing…" appears
drone(0.0, c['E'], .08); box(0.3, TH_MIN, .1, .5); samp('keys', 'glass', 0.2, 'D6', 2.0, .08, .2)
# B: the message — tremolo cluster; C: the terrace — wind (foley) + cluster rising; D: "शाबाश बेटा" — a cold high note
cluster(c['B'] + .1, 3.4, .05); cluster(c['C'], 3.8, .06, ('G5', 'Ab5', 'D6')); samp('keys', 'glass', c['D'] + .4, 'G6', 2.0, .1, -.2)
# E: breakfast — comedy: pizzicato + bassoon, Papa's bang lands on a timpani hit, Bua's panic = quick xylophone run
for i, p in enumerate(['G3', 'D3', 'G3', 'Bb3', 'A3', 'D3', 'F#3', 'A3', 'G3', 'D3', 'G3', 'Bb3']): samp('str', 'violins_pizz', c['E'] + .3 + i * .36, p, .3, .26, (-.2, .2)[i % 2])
for i, p in enumerate(['G2', 'D2', 'G2', 'Bb2']): samp('mel', 'bassoon_stac', c['E2'] + i * .35, p, .3, .3, -.1)
hit('perc', 'timpani', c['E'] + .1, .5); [samp('keys', 'xylophone', c['E3'] + .1 + i * .06, p, .3, .22, .2) for i, p in enumerate(['G5', 'A5', 'Bb5', 'C6', 'D6', 'Eb6', 'F#6', 'G6'])]
box(c['E4'] + .2, TH_MIN[:4], .1, .4)   # Dadi rolling parathas: the theme, a hint (she knows)
# F: the next night — clock (foley), drone, the theme slower; twist 1 (Dadi typing) — the theme turns to MAJOR on the harp
drone(c['F'], c['G'] + 1.0, .07); box(c['F'] + .4, TH_MIN[:4], .08, .6)
harp(c['F2'] + .2, ['G3', 'D4', 'G4', 'B4', 'D5'], .18, .2)
# F3/G: Dadi speaks — warm strings, solo cello plays the theme in major, the hug blooms
pad(c['F3'], 5.0, ['G2', 'D3', 'B3'], .07); cello(c['F3'] + .6, TH_MAJ, .2, .6)
pad(c['G'], 7.0, ['G2', 'D3', 'G3', 'B3'], .08); violin(c['G'] + .8, TH_MAJ, .2, .62); samp('mel', 'horn', c['HUG'], 'G3', 3.0, .14, 0, attack=.5)
# H: she sleeps — music box lullaby, major, quiet; H2: the phone lights — everything stops; M3: the message — cluster + low hit
box(c['H'] + .2, TH_MAJ[:5], .09, .55)
samp('keys', 'glass', c['M3'], 'D7', 2.5, .12, .2); cluster(c['M3'] + .05, 3.2, .07, ('D6', 'Eb6', 'A6')); hit('perc', 'gran_cassa', c['M3'], .5); drone(c['M3'], c['L'], .1)
# H4: the door slams by itself (foley); PH: Dadaji's photo — the theme in major, music box + strings, warm
pad(c['PH'], 4.0, ['G3', 'B3', 'D4', 'G4'], .08); box(c['PH'] + .1, TH_MAJ, .11, .45)
# L: loop — "typing…" again, the theme returns, half minor half major; Z: end card on the theme
samp('keys', 'glass', c['L'] + .2, 'D6', 2.0, .07, .2); harp(c['Z'] + .2, ['G3', 'D4', 'G4', 'B4', 'D5', 'G5'], .2, .18)

# ———————————————————— foley ————————————————————
def nz(x, v): return (x / (np.abs(x).max() + 1e-9) * v).astype(np.float32)
def tt_(d): return np.arange(int(round(d * SR))) / SR
def tap(): x = bp(noise(.03), 2000, 7000)[:int(.03 * SR)] * np.exp(-tt_(.03) / .006); return nz(x, .05)
def typing(d):
    out = np.zeros(int((d + .2) * SR)); t = 0.0
    while t < d: a = int(t * SR); x = tap() * (.6 + .4 * rng.random()); out[a:a + len(x)] += x[:len(out) - a]; t += .09 + .18 * rng.random() + (.4 if rng.random() < .12 else 0)
    return out.astype(np.float32)
def ping():
    out = np.zeros(int(.7 * SR))
    for k, f in enumerate([1318.5, 1760.0]): tt = tt_(.35); x = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .09); a = int(k * .09 * SR); out[a:a + len(x)] += x
    return nz(out, .11)
def buzz(): tt = tt_(.5); x = lp(np.sign(np.sin(2 * np.pi * 170 * tt)), 500) * (np.sin(np.pi * tt / .5) > .1); return nz(x, .06)
def wind(d): n = int(d * SR); x = bp(noise(d)[:n], 250, 1400) * (0.6 + 0.4 * np.sin(2 * np.pi * .35 * tt_(d)[:n] + 1.0)); return nz(x, .07)
def creak(): tt = tt_(.9); f = 180 + 60 * np.sin(2 * np.pi * 1.3 * tt); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * tt / .9) * (1 + .5 * np.sin(2 * np.pi * 23 * tt)); return nz(lp(x, 1800), .05)
def slam(): x = thump(.7, 70).astype(np.float64); n = bp(noise(.15), 200, 2000)[:int(.15 * SR)] * np.exp(-tt_(.15) / .04); x[:len(n)] += n * .8; return nz(x, .3)
def bang(): x = thump(.5, 110).astype(np.float64); n = bp(noise(.1), 500, 3000)[:int(.1 * SR)] * np.exp(-tt_(.1) / .02); x[:len(n)] += n; return nz(x, .22)
def rattle(d):
    out = np.zeros(int((d + .3) * SR)); t = 0
    while t < d: tt = tt_(.12); x = (np.sin(2 * np.pi * 3100 * tt) + .6 * np.sin(2 * np.pi * 4700 * tt)) * np.exp(-tt / .03); a = int(t * SR); out[a:a + len(x)] += x; t += .07 + .05 * rng.random()
    return nz(out, .05)
def roll(d): n = int(d * SR); x = lp(noise(d)[:n], 500) * (.5 + .5 * np.abs(np.sin(2 * np.pi * .9 * tt_(d)[:n]))); return nz(x, .04)
def clock(d):
    out = np.zeros(int((d + .2) * SR))
    for k in range(int(d)): tt = tt_(.05); x = bp(noise(.05), 1500, 5000)[:len(tt)] * np.exp(-tt / .008); a = int(k * SR); out[a:a + len(x)] += x
    return nz(out, .05)
def steps(d):
    out = np.zeros(int((d + .4) * SR)); k = 0
    while k * .55 < d: x = thump(.4, 90) * .5; a = int(k * .55 * SR); out[a:a + len(x)] += x[:len(out) - a]; k += 1
    return nz(out, .05)
def crickets(d):
    n = int(d * SR); tt = tt_(d)[:n]; x = np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 28 * tt) > .3) * (np.sin(2 * np.pi * .7 * tt) > 0)
    return nz(x + .3 * lp(noise(d)[:n], 200), .012)
HB = os.path.join(HERE, '..', 'sounds', 'heartbeat-80bpm__loudernoises__332819.flac')
def heart(d, speed=1.0):   # the real CC0 heartbeat, sped up for panic
    x, sr = sf.read(HB, dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = resample_poly(x, SR, sr).astype(np.float32)
    if speed != 1.0: x = resample_poly(x, 100, int(100 * speed)).astype(np.float32)
    x = x[:int(d * SR)]; f = int(.3 * SR); x[-f:] *= np.linspace(1, 0, f); return nz(x, .3)
F = st['foley']
for e in EV:
    t, ty = e['t'], e['type']
    if ty == 'night': add(st['amb'], crickets(e['dur']), t, 1.0, 0)
    elif ty == 'morning': add(st['amb'], nz(lp(noise(e['dur']), 400)[:int(e['dur'] * SR)], .012), t, 1.0, 0)
    elif ty == 'typing': add(F, typing(e['dur']), t, 1.0, .1)
    elif ty == 'ping': add(F, ping(), t, 1.0, .1)
    elif ty == 'buzz': add(F, buzz(), t, 1.0, .1)
    elif ty == 'wind': add(st['amb'], wind(e['dur']), t, 1.0, 0)
    elif ty == 'creak': add(F, creak(), t, 1.0, -.2)
    elif ty == 'slam': add(F, slam(), t, 1.0, -.1)
    elif ty == 'bang': add(F, bang(), t, 1.0, 0)
    elif ty == 'rattle': add(F, rattle(e['dur']), t, 1.0, .25)
    elif ty == 'roll': add(F, roll(e['dur']), t, 1.0, .2)
    elif ty == 'clock': add(F, clock(e['dur']), t, 1.0, -.3)
    elif ty == 'steps': add(F, steps(e['dur']), t, 1.0, 0)
add(F, heart(c['E'] - c['D'] + .4, 1.35), c['D'], .9, 0)        # her heart after "शाबाश बेटा"
add(F, heart(c['H4'] - c['M3'] + .3, 1.6), c['M3'] + .3, 1.0, 0)  # and after the last message

# ———————————————————— voice ————————————————————
V = st['voice']; vmask = np.zeros(N, np.float32)
for e in EV:
    if e['type'] != 'voice': continue
    f = os.path.join(HERE, 'voice', e['id'] + '.wav')
    if not os.path.exists(f): print('no voice', e['id']); continue
    x, sr = sf.read(f, dtype='float32')
    if x.ndim > 1: x = x.mean(1)
    if sr != SR: x = resample_poly(x, SR, sr).astype(np.float32)
    x = hp(x, 90).astype(np.float32)
    r = np.sqrt((x[np.abs(x) > .02] ** 2).mean() + 1e-12); x = x * (.17 / r)
    if np.abs(x).max() > .9: x = np.tanh(x / .9) * .9
    add(V, x.astype(np.float32), e['t'], 1.0, 0)
    a = int(e['t'] * SR); vmask[a:a + len(x)] = 1
k = int(.15 * SR); sm = np.convolve(vmask, np.ones(k) / k, mode='same')
gains = {'bass': 1.1, 'str': 1.0, 'mel': .9, 'keys': .85, 'perc': .9}
mus = sum(st[k] * g for k, g in gains.items())
out = mus * (1 - .5 * sm)[:, None] + st['foley'] * 1.15 + st['amb'] * (1 - .4 * sm)[:, None] + st['voice'] * 1.4
out = out[:int(DUR * SR)]
fade = int(.6 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
pk = np.abs(out).max(); out = out / pk * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), out, SR)
print('mix ok', out.shape, 'peak', pk)
