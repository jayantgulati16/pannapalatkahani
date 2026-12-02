"""Score + foley + Gemini voice for "शादी का अनजान मेहमान" (Ep 16) → out/mix.wav
Two worlds: the WEDDING (D major-ish Khamaj feel: oboe as a shehnai with ornaments, a dhol groove on bass drum + frame drum + tambourine,
accordion as harmonium, a babbling crowd) and the CREEPY (D minor: contrabass/cello minor-second drone, violin tremolo clusters,
stingers, a broken music box). The hook flips wedding → creepy at the red circle; the payoff flips creepy → wedding (lights back,
shehnai) and the comedy lands on bassoon/pizzicato. Original melodies. Voices: voice/<id>.wav (Gemini TTS)."""
import sys, os, json
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.environ.get('LIB') or os.path.abspath(os.path.join(HERE, '../..'))
sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, lp, hp, noise, click, thump, whoosh, ding, heartbeat, brown, pop

S.seed(16)
EVJ = json.load(open(os.path.join(HERE, 'events.json')))
DUR, EV = EVJ['dur'], EVJ['ev']
N = int((DUR + 1.0) * SR)
rng = np.random.default_rng(16)
st = {k: np.zeros((N, 2), np.float32) for k in ['bass', 'str', 'mel', 'keys', 'perc', 'foley', 'amb', 'voice']}
c = {e['id']: e['t'] for e in EV if e['type'] == 'cue'}

def samp(k, inst, t, p, d, v=.6, pan=0., g=1., attack=0., release=None):
    if t >= DUR or t < 0: return
    add(st[k], S.note(inst, p, d, v, release=release, attack=attack), t, g, pan)
def hit(k, inst, var, t, v=.6, pan=0.):
    if 0 <= t < DUR: add(st[k], S.hit(inst, var, v), t, 1.0, pan)
# ——— creepy kit ———
def dread(t0, t1, v=.12, lo='D1', hi='Eb2'):
    t = t0
    while t < t1 - .3:
        d = min(4.6, t1 - t + .6)
        samp('bass', 'contrabass', t, lo, d, v, -.15, attack=.6, release=1.0); samp('str', 'cellos', t + .1, hi, d, v * .8, .15, attack=.7, release=1.0); t += 4.2
def cluster(t, d, v=.08, notes=('A5', 'Bb5', 'D6', 'Eb6')): [samp('str', 'violins_trem', t + i * .05, p, d, v, (-.35, .35)[i % 2], attack=min(1.2, d * .5), release=.5) for i, p in enumerate(notes)]
def stinger(t, v=1.0):
    hit('perc', 'gran_cassa', None, t, .9 * v, 0); hit('perc', 'gong', None, t, .45 * v, 0)
    [samp('str', 'violins', t + i * .01, p, 1.5, .3 * v, (-.3, .3)[i % 2], attack=.01) for i, p in enumerate(['D5', 'Eb5', 'A5', 'Bb5'])]
    [samp('mel', m, t, p, 1.7, .42 * v, 0, attack=.02) for m, p in [('trombone', 'D2'), ('tuba', 'Eb1'), ('horn', 'A2')]]
def musicbox(t, notes, v=.12, beat=.4):
    for p, b in notes:
        if p: samp('keys', 'glockenspiel', t, p, 1.5, v, .25); samp('keys', 'kalimba', t + .012, p, 1.1, v * .6, -.25)
        t += b * beat
    return t
# ——— wedding kit ———
def shehnai(t, notes, v=.34, beat=.3, pan=.1):   # oboe with a grace-note slide into each long note
    for p, b in notes:
        if p:
            m = S.midi(p)
            if b >= 2: samp('mel', 'oboe', t, m + 2, .09, v * .7, pan, attack=.01)
            samp('mel', 'oboe', t + (.07 if b >= 2 else 0), p, b * beat + .1, v, pan, attack=.03)
        t += b * beat
    return t
def harmonium(t, d, ch, v=.07): [samp('keys', 'accordion', t + i * .02, p, d, v, (-.2, .2)[i % 2], attack=.15, release=.4) for i, p in enumerate(ch)]
def dhol(t0, t1, bpm=104, v=.5, k='perc'):
    b = 60 / bpm / 2; i = 0; t = t0   # 8ths: DHA . dhin DHA | dhin . dha dhin
    pat = [('B', 1.0), (None, 0), ('F', .6), ('B', .8), ('F', .7), (None, 0), ('F', .55), ('T', .5)]
    while t < t1:
        s, a = pat[i % 8]
        if s == 'B': hit(k, 'bass_drum', None, t, v * a, -.05); hit(k, 'frame_drum', None, t + .005, v * .4 * a, .1)
        elif s == 'F': hit(k, 'frame_drum', None, t, v * a, .15)
        elif s == 'T': hit(k, 'conga', None, t, v * a, .2)
        if i % 2 == 0: hit(k, 'tambourine', None, t, v * .22, .35)
        t += b; i += 1
WED = [('A4', 1), ('B4', 1), ('D5', 2), ('E5', 1), ('F#5', 1), ('E5', 2), ('D5', 1), ('B4', 1), ('A4', 2), ('B4', 1), ('D5', 1), ('E5', 4)]
WED2 = [('F#5', 1), ('A5', 1), ('G5', 2), ('F#5', 1), ('E5', 1), ('D5', 2), ('E5', 1), ('F#5', 1), ('E5', 1), ('D5', 1), ('D5', 4)]
CREEP = [('D5', 1), ('F5', 1), ('A5', 2), ('Ab5', 1), ('F5', 1), ('D5', 3)]
def pizz(t, notes, v=.3, beat=.3):
    for p, b in notes:
        if p: samp('str', 'violins_pizz', t, p, .4, v, (-.2, .2)[int(t * 7) % 2])
        t += b * beat
    return t

# A (hook): the wedding plays… the red circle (1.4) — music drops dead → drone + broken music box
dhol(0.0, 1.4, 104, .5); shehnai(0.05, WED[:5], .32, .27); harmonium(0.0, 1.5, ['D4', 'F#4', 'A4'], .06)
dread(1.45, c['C'], .11); musicbox(1.6, CREEP, .1, .32); samp('keys', 'glass', 1.42, 'Eb6', 1.6, .1, .2)
# B: title — gong + low hit
hit('perc', 'gong', None, c['B'], .35, 0); samp('bass', 'contrabass', c['B'], 'D1', 1.6, .2, 0, attack=.02)
# C: photo flips — creepy-playful pizzicato in D minor, music box ticks with each photo
pizz(c['C'] + .1, [('D4', 1), ('A4', 1), ('F4', 1), ('A4', 1)] * 4 + [('D4', 1), ('Bb4', 1), ('G4', 1), ('Bb4', 1)], .22, .3)
samp('bass', 'contrabass_pizz', c['C'], 'D2', .5, .3); samp('bass', 'contrabass_pizz', c['C'] + 1.8, 'C2', .5, .3); samp('bass', 'contrabass_pizz', c['C'] + 3.6, 'Bb1', .5, .3)
cluster(c['C'] + 3.6, 2.0, .04, ('A5', 'Bb5'))
# D/E: the shrug gag — bouncy bassoon, then the "wah-wah" when nobody knows him
for i, p in enumerate(['D3', 'A2', 'D3', 'F3', 'E3', 'A2', 'C#3', 'E3']): samp('mel', 'bassoon_stac', c['D'] + i * .42, p, .3, .32, -.1)
for i, p in enumerate(['A3', 'Ab3', 'G3', 'F#3']): samp('mel', 'trombone', c['E'] + .3 + i * .35, p, .42 if i < 3 else 1.0, .3, 0, attack=.03)
dhol(c['D'], c['F'], 104, .22)
# F: the album — quiet tremolo, rising; F2: the 1996 photo — an old harmonium tune, then STING
cluster(c['F'], 1.8, .035, ('D5', 'Eb5'))
harmonium(c['F2'], 1.6, ['D4', 'F#4', 'A4'], .06); shehnai(c['F2'] + .05, WED[:4], .16, .3)
stinger(c['S1']); cluster(c['S1'] + .1, 4.6, .07); dread(c['S1'], c['G'] + .5, .12)
# F3: his shock — low brass hold
samp('mel', 'horn', c['F3'] + .2, 'D3', 2.2, .14, 0, attack=.3)
# G: the chase — dread, spiccato cellos, heartbeat (foley); power dies at 27.6 → only the drone
dread(c['G'], c['H'], .13)
t = c['G']
while t < c['DK'] - .1: samp('str', 'cellos_spic', t, ['D2', 'D2', 'Eb2', 'D2'][int((t - c['G']) / .25) % 4], .2, .26, -.1); t += .25
cluster(c['G3'], 2.4, .06, ('A5', 'Bb5', 'Eb6')); musicbox(c['G3'] + .4, CREEP[:4], .07, .5)
cluster(c['G4'], 2.2, .07); stinger(c['S2'], 1.1)
# H: lights back → shehnai + dhol, the comedy; Papa's laugh rides the groove
dhol(c['H'] + 2.4, c['I'], 108, .42); harmonium(c['H'] + 2.4, 9.0, ['D4', 'F#4', 'A4', 'D5'], .05)
shehnai(c['H'] + 2.5, WED, .3, .28); shehnai(c['H2'] + 2.0, WED2, .26, .28)
for i, p in enumerate(['D3', 'F#3', 'A3', 'D4']): samp('str', 'violins_pizz', c['H4'] + i * .12, p, .4, .3, .1)
samp('keys', 'glockenspiel', c['W'], 'A6', 1.2, .2, .3)
# I: the 1971 photo — creepy again for a beat: music box + drone + soft sting
dread(c['I'], c['L'] + .5, .09); musicbox(c['I'] + .2, CREEP, .1, .4); hit('perc', 'gong', None, c['C71'], .25, 0)
# L: back to the camera — the wink ("ting"), shehnai tag; Z: end card over the groove
samp('keys', 'glockenspiel', c['L'] + .6, 'D7', 1.2, .22, .3)
dhol(c['L'] + .6, DUR, 108, .32); shehnai(c['L'] + .7, WED[:8], .24, .28); harmonium(c['Z'], 4.0, ['D4', 'F#4', 'A4'], .05)

# ———————————————————— foley ————————————————————
def nz(x, v): return (x / (np.abs(x).max() + 1e-9) * v).astype(np.float32)
def tt_(d): return np.arange(int(round(d * SR))) / SR
def crowd(d, v=.05):   # wedding babble: several band-passed voices-like noises with a talky envelope
    n = int(d * SR); x = np.zeros(n)
    for k in range(6):
        f0 = 250 + 140 * k; y = bp(noise(d)[:n], f0, f0 * 2.2)
        env = np.repeat(np.clip(rng.standard_normal(int(d * 6) + 2) * .6 + .5, 0, 1), SR // 6)[:n]
        env = np.convolve(env, np.ones(2000) / 2000, mode='same'); x += y * env
    return nz(x, v)
def shutter(): x = np.zeros(int(.25 * SR)); a = nz(bp(noise(.03), 1500, 7000)[:int(.03 * SR)], .25); x[:len(a)] += a; b = nz(bp(noise(.04), 1200, 6000)[:int(.04 * SR)], .18); i = int(.09 * SR); x[i:i + len(b)] += b; return x.astype(np.float32)
def marker(): tt = tt_(.45); x = bp(noise(.45), 2500, 6500)[:len(tt)] * (.6 + .4 * np.sin(2 * np.pi * 22 * tt)) * np.sin(np.pi * tt / .45); return nz(x, .05)
def paper(): x = bp(noise(.5), 900, 5000)[:int(.5 * SR)] * np.exp(-tt_(.5) / .14); return nz(x, .06)
def flick(): x = np.zeros(int(.35 * SR)); [x.__setitem__(slice(int(a * SR), int(a * SR) + 400), np.sign(np.sin(np.arange(400) * .9)) * .5) for a in (.0, .08, .2)]; return nz(lp(x, 2500), .07)
def powerdown(): tt = tt_(1.6); f = 120 * np.exp(-tt * 1.5); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-tt / .7); return nz(lp(x, 900), .1)
def powerup(): tt = tt_(.8); f = 40 + 100 * (tt / .8); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (tt / .8); return nz(lp(x, 900), .06)
def breath(): tt = tt_(1.2); x = bp(noise(1.2), 400, 2200)[:len(tt)] * np.sin(np.pi * tt / 1.2) ** 2; return nz(x, .06)
def ting(): tt = tt_(.9); x = (np.sin(2 * np.pi * 2640 * tt) + .4 * np.sin(2 * np.pi * 5280 * tt)) * np.exp(-tt / .25); return nz(x, .08)
F = st['foley']
for e in EV:
    t, ty = e['t'], e['type']
    if ty == 'crowd': add(st['amb'], crowd(e['dur']), t, 1.0, 0)
    elif ty == 'heartbeat':
        n = max(1, int(e['dur'] / .75))
        for k in range(n): add(F, nz(heartbeat(.9), .22 + .08 * k / n), t + k * .75, 1.0, 0)
    elif ty == 'whoosh': add(F, whoosh(.35, .25), t - .1, .45, 0)
    elif ty == 'shutter': add(F, shutter(), t, 1.0, .2)
    elif ty == 'marker': add(F, marker(), t, 1.0, .1)
    elif ty == 'paper': add(F, paper(), t, 1.0, 0)
    elif ty == 'flicker': add(F, flick(), t, 1.0, .2)
    elif ty == 'powerdown': add(F, powerdown(), t, 1.0, 0)
    elif ty == 'powerup': add(F, powerup(), t, 1.0, 0)
    elif ty == 'breath': add(F, breath(), t, 1.0, .3)
    elif ty == 'ting': add(F, ting(), t, 1.0, .3)
    elif ty == 'pop': add(F, nz(pop(.2) if callable(pop) else thump(.3, 300), .1), t, 1.0, 0)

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
    r = np.sqrt((x[np.abs(x) > .02] ** 2).mean() + 1e-12); x = x * (.17 / r)   # every line at the same speech level (whispers too)
    pkv = np.abs(x).max(); x = np.tanh(x / .9) * .9 if pkv > .9 else x
    add(V, x.astype(np.float32), e['t'], 1.0, 0)
    a = int(e['t'] * SR); vmask[a:a + len(x)] = 1
k = int(.15 * SR); sm = np.convolve(vmask, np.ones(k) / k, mode='same')
# the generator dies (27.6) → crowd + wedding gone until the lights come back (34.0)
gate = np.ones(N, np.float32); a, b = int(c['DK'] * SR), int(c['H'] * SR); gate[a:b] = 0
r = int(.3 * SR); gate[a - r:a] = np.linspace(1, 0, r); gate[b:b + r] = np.linspace(0, 1, r)

gains = {'bass': 1.1, 'str': 1.0, 'mel': .9, 'keys': .85, 'perc': .9}
mus = sum(st[k] * g for k, g in gains.items())
duck = 1 - .5 * sm
out = mus * duck[:, None] + st['foley'] * 1.15 + st['amb'] * (gate * (1 - .45 * sm))[:, None] + st['voice'] * 1.4
out = out[:int(DUR * SR)]
fade = int(.6 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
pk = np.abs(out).max(); out = out / pk * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), out, SR)
print('mix ok', out.shape, 'peak', pk)
