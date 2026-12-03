"""Ep 18 Erase-X (भाग 1): score + foley synthesised in numpy (no third-party samples except the CC0 heartbeat), voices on top,
music ducked under speech. -> work/mix.wav (48 kHz stereo)"""
import numpy as np, wave, json, subprocess, math
from scipy.signal import butter, sosfilt
SR = 48000
W = '/home/claude/ep18/work/'
T = json.load(open(W + 'timeline.json')); VO = json.load(open(W + 'voice.json'))
N = int((T['fin'] + 0.3) * SR)
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); vox = np.zeros(N)
rng = np.random.default_rng(11)

def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(buf, t, x, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    x = x[:N - i]
    if x.ndim == 1: x = np.stack([x * (1 - max(pan, 0)), x * (1 + min(pan, 0))], 1)
    buf[i:i + len(x)] += x * g
def hz(n): return 440 * 2 ** ((n - 69) / 12)
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def m(s):  # 'D4', 'Bb3', 'F#4'
    b = NOTE[s[0]]; k = 1
    if s[1] in 'b#': b += -1 if s[1] == 'b' else 1; k = 2
    return 12 * (int(s[k:]) + 1) + b
def tt(d): return np.arange(int(d * SR)) / SR

# ---------- instruments ----------
def piano(n, d=2.5, v=0.5):
    f = hz(m(n) if isinstance(n, str) else n); t = tt(d); x = np.zeros_like(t)
    for k in range(1, 9):
        fk = f * k * (1 + 0.0004 * k * k)
        x += np.sin(2 * np.pi * fk * t + rng.uniform(0, 6)) / k ** 1.15 * np.exp(-t * (0.9 + 0.55 * k) * (f / 260) ** 0.3)
    x *= np.minimum(1, t / 0.004) * np.minimum(1, (d - t) / 0.25)
    return lp(x, 2600 + 3000 * v) * v
def pad(notes, d, v=0.25, bright=1400, att=0.8):
    t = tt(d); x = np.zeros_like(t)
    for n in notes:
        f = hz(m(n))
        for det in (-0.12, 0.0, 0.13):
            ph = 2 * np.pi * f * (1 + det / 100) * t
            x += (2 * ((ph / (2 * np.pi)) % 1) - 1) * 0.33
    x = lp(x / len(notes), bright, 2)
    x *= np.minimum(1, t / att) * np.minimum(1, (d - t) / 0.9)
    l, r = x * (1 + 0.1 * np.sin(2 * np.pi * 0.3 * t)), x * (1 - 0.1 * np.sin(2 * np.pi * 0.3 * t))
    return np.stack([l, r], 1) * v
def pluck(n, d=0.35, v=0.3, cut=3000):
    f = hz(m(n)); t = tt(d); x = np.sign(np.sin(2 * np.pi * f * t)) * 0.6 + np.sin(4 * np.pi * f * t) * 0.3
    return lp(x * np.exp(-t * 9), cut) * v
def drone(n, d, v=0.3):
    f = hz(m(n)); t = tt(d)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t + 1) + 0.25 * np.sin(2 * np.pi * f * 2.01 * t)
    x *= (0.8 + 0.2 * np.sin(2 * np.pi * 0.2 * t)) * np.minimum(1, t / 1.5) * np.minimum(1, (d - t) / 1.0)
    return x * v
def strings_cluster(notes, d, v=0.2, trem=0.0):
    p = pad(notes, d, v, bright=2200, att=d * 0.6)
    if trem: p *= (1 + 0.35 * np.sin(2 * np.pi * trem * tt(d)))[:, None]
    return p

# ---------- foley ----------
def boom(d=1.6, v=0.9):
    t = tt(d); f = 35 + 60 * np.exp(-t * 6)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6) + lp(rng.normal(0, 1, len(t)), 300) * np.exp(-t * 20) * 0.4) * v
def rip(d=0.75, v=0.6):
    t = tt(d); x = rng.normal(0, 1, len(t))
    crack = (rng.random(len(t)) < 0.004).astype(float); crack = np.convolve(crack, np.hanning(200), 'same')
    am = np.clip(lp(np.abs(rng.normal(0, 1, len(t))), 40) * 4, 0, 1) + crack
    x = bp(x, 900, 6500) * am * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.15)
    return x * v
def door(v=0.8):
    t = tt(0.9)
    thud = np.sin(2 * np.pi * np.cumsum(70 + 80 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)
    knock = lp(rng.normal(0, 1, len(t)), 1200) * np.exp(-t * 25)
    rattle = bp(rng.normal(0, 1, len(t)), 2000, 5000) * np.exp(-t * 6) * (np.sin(2 * np.pi * 23 * t) > 0) * 0.15
    return (thud + knock * 0.8 + rattle) * v
def buzz(d=0.5, v=0.35):
    t = tt(d); env = (np.sin(2 * np.pi * 9 * t) > 0) * np.minimum(1, (d - t) / 0.03)
    return lp(np.sign(np.sin(2 * np.pi * 150 * t)) * 0.5 + rng.normal(0, 0.3, len(t)), 900) * env * v
def ping(v=0.25):
    t = tt(0.7); return (np.sin(2 * np.pi * 1318 * t) * np.exp(-t * 8) + 0.7 * np.sin(2 * np.pi * 1976 * t) * np.exp(-t * 6)) * v
def click(v=0.18):
    t = tt(0.02); return hp(rng.normal(0, 1, len(t)), 2500) * np.exp(-t * 300) * v
def blip(f0=900, f1=1800, d=0.12, v=0.2):
    t = tt(d); f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * v
def whoosh(d=1.6, v=0.4, up=True):
    t = tt(d); x = rng.normal(0, 1, len(t)); out = np.zeros_like(x)
    seg = int(SR * 0.05)
    for i in range(0, len(x), seg):
        u = i / len(x); fc = 300 + 5000 * (u if up else 1 - u)
        out[i:i + seg] = bp(x[i:i + seg + 0], max(100, fc * 0.6), min(15000, fc * 1.4), 1)[:len(out[i:i + seg])]
    env = np.sin(np.pi * t / d) ** 2
    return lp(out, 9000) * env * v
def shimmer(d=3.0, v=0.12):
    t = tt(d); x = np.zeros_like(t)
    for f in [1760, 2217, 2637, 3322, 3520, 4435]:
        x += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(3, 7) * t))
    return x / 6 * np.sin(np.pi * t / d) * v
def clink(v=0.5):
    t = tt(1.2); x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * dcy) for f, dcy in [(2130, 7), (3420, 9), (5180, 12), (6890, 15)])
    crash = bp(rng.normal(0, 1, len(t)), 1500, 9000) * np.exp(-np.maximum(t - 0.18, 0) * 14) * (t > 0.18)
    return (x * 0.25 + crash * 0.6) * v
def sniff(v=0.5):
    t = tt(0.4); return bp(rng.normal(0, 1, len(t)), 700, 4000) * np.sin(np.pi * t / 0.4) ** 2 * v
def bird(v=0.06):
    t = tt(0.18); f = 3500 + 1600 * np.sin(np.pi * t / 0.18)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.18) * v
def rd(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x.reshape(-1, w.getnchannels()).mean(1) if w.getnchannels() > 1 else x

# ---------- score ----------
q = 60 / 72  # beat at 72 bpm
# A: tension under the shout and the rip
add(mus, 0.0, drone('D2', T['rip_end'] + 0.6, 0.35))
add(mus, 0.0, strings_cluster(['D4', 'Eb4', 'A4'], T['rip_end'] + 0.4, 0.10, trem=7))
add(sfx, 0.18, boom(1.5, 0.7))
add(sfx, T['rip'] + 0.2, rip(0.8, 0.7))
add(sfx, T['slam'], door(0.75))
# B: sad piano, D minor (Dm - Bb - F - C)
t0 = T['rip_end'] + 0.1
prog = [('D3', ['D4', 'F4', 'A4']), ('Bb2', ['D4', 'F4', 'Bb4']), ('F2', ['C4', 'F4', 'A4']), ('C3', ['C4', 'E4', 'G4'])]
mel = ['A4', 'F4', 'D5', 'C5', 'Bb4', 'A4', 'G4', 'E4']
tb = t0; k = 0
while tb < T['s3'] - 0.2:
    b, ch = prog[(k // 4) % 4]
    if k % 4 == 0: add(mus, tb, piano(b, 3.3, 0.45)); add(mus, tb, pad(ch, 3.3, 0.06, 900))
    add(mus, tb, piano(ch[k % 3], 1.6, 0.22), pan=0.2 * ((k % 3) - 1))
    if k % 2 == 0: add(mus, tb + q * 0.5, piano(mel[(k // 2) % len(mel)], 2.0, 0.30))
    tb += q; k += 1
add(sfx, T['s2_cu'] + 1.15, sniff(0.45)); add(sfx, T['n1'] + VO['n1']['dur'] + 0.2, sniff(0.5))
# C: neon app theme (110 bpm arps) from the buzz to the tap
add(sfx, T['s3'], buzz(0.45, 0.4)); add(sfx, T['s3'] + 0.6, buzz(0.45, 0.4))
add(sfx, T['app'] - 0.05, whoosh(0.7, 0.25)); add(sfx, T['app'] + 0.1, ping(0.22))
s16 = 60 / 110 / 4; arp = ['D4', 'A4', 'E5', 'F5', 'A5', 'E5', 'F5', 'A4']
ta = T['s3'] + 0.5; k = 0
while ta < T['tap']:
    cut = 1500 + 4000 * min(1, (ta - T['s3']) / (T['tap'] - T['s3']))
    add(mus, ta, pluck(arp[k % 8], 0.3, 0.13, cut), pan=0.3 * math.sin(k) if False else 0.25 * ((k % 2) * 2 - 1))
    ta += s16; k += 1
add(mus, T['s3'] + 0.5, pad(['D3', 'A3', 'E4', 'F4'], T['tap'] - T['s3'] - 0.2, 0.08, 1800, 2.0))
add(mus, T['s3'] + 0.5, drone('D2', T['tap'] - T['s3'], 0.18))
# typing clicks while the words appear, UI blips
tc = T['s4_scr']
while tc < T['a1'] + VO['a1']['dur']:
    add(sfx, tc, click(0.16)); tc += rng.uniform(0.07, 0.16)
add(sfx, T['x1'] - 0.12, blip(600, 1200, 0.15, 0.18))
add(sfx, T['tap'], blip(1200, 2400, 0.12, 0.25)); add(sfx, T['tap'], boom(1.2, 0.35))
# D: the blue light spreads
add(sfx, T['tap'] + 0.05, whoosh(1.8, 0.45)); add(mus, T['s5'], shimmer(T['s6'] - T['s5'] + 0.4, 0.13))
add(mus, T['s5'], strings_cluster(['A3', 'E4', 'B4'], T['s6'] - T['s5'] + 0.5, 0.09))
# E: calm morning (F major), birds; thins out under Papa's question
tm = T['s6'] + 0.1; k = 0; prog2 = [('F2', ['F4', 'A4', 'C5']), ('C3', ['E4', 'G4', 'C5']), ('D3', ['D4', 'F4', 'A4']), ('Bb2', ['D4', 'F4', 'Bb4'])]
while tm < T['s7'] - 0.3:
    b, ch = prog2[(k // 4) % 4]
    if k % 4 == 0: add(mus, tm, piano(b, 3.0, 0.32))
    add(mus, tm, piano(ch[[0, 1, 2, 1][k % 4]], 1.4, 0.18), pan=0.15)
    tm += q * 0.75; k += 1
for tbd in [T['s6'] + 0.4, T['s6'] + 1.3, T['s6'] + 1.45, T['s6'] + 3.1, T['s6'] + 4.4]:
    add(sfx, tbd, bird(0.05), pan=0.4)
add(mus, T['s7'] - 0.2, pad(['F3', 'C4'], T['shock_hit'] - T['s7'] + 0.2, 0.07, 900, 1.0))
add(mus, T['p2'] + 2.0, strings_cluster(['E4', 'F4'], T['shock_hit'] - T['p2'] - 2.0, 0.05))
# F: the twist — clink/crash + stinger, then dread + heartbeat
add(sfx, T['shock_hit'] - 0.06, clink(0.45), pan=0.3)
add(sfx, T['shock_hit'], boom(2.2, 0.9))
add(mus, T['shock_hit'], strings_cluster(['C#4', 'D4', 'G#4', 'A4'], 2.6, 0.12, trem=11))
add(mus, T['shock_hit'] + 0.3, drone('D2', T['end'] - T['shock_hit'] + 0.6, 0.30))
add(sfx, T['s8'] + 0.25, ping(0.2))
hb = rd('/home/claude/studio/films/sounds/heartbeat-80bpm__loudernoises__332819.flac.wav') if False else None
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', '/home/claude/studio/films/sounds/heartbeat-80bpm__loudernoises__332819.flac', '-ac', '1', '-ar', str(SR), W + 'hb.wav'], check=True)
hb = rd(W + 'hb.wav'); L = int((T['end'] - T['shock_hit'] + 0.2) * SR); hb = hb[:L] * np.minimum(1, np.arange(min(L, len(hb))) / (0.6 * SR))
add(sfx, T['shock_hit'] + 0.5, hb, 0.8)
# G: end card — soft D minor motif
te = T['end'] + 0.2
for i, n in enumerate(['A4', 'F4', 'D4', 'E4', 'F4']): add(mus, te + i * q * 0.75, piano(n, 2.4, 0.26))
add(mus, te, piano('D3', 4.0, 0.3)); add(mus, te, pad(['D4', 'F4', 'A4'], T['fin'] - te, 0.06, 900))

# ---------- voices + ducking ----------
for vid in VO:
    x = rd(W + 'vo/%s.wav' % vid); i = int(T[vid] * SR); vox[i:i + len(x)] += x[:N - i] * 0.95
venv = np.convolve(np.abs(vox), np.ones(int(0.12 * SR)) / int(0.12 * SR), 'same')
duck = 1 - 0.6 * np.clip(venv / 0.05, 0, 1)
duck = np.convolve(duck, np.ones(int(0.08 * SR)) / int(0.08 * SR), 'same')
mix = mus * duck[:, None] * 0.9 + sfx * 0.85 + np.stack([vox, vox], 1)
fade = int(0.4 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
mix /= max(1e-6, np.abs(mix).max()) / 0.9
w = wave.open(W + 'mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print('mix ok', round(N / SR, 2), 's')
