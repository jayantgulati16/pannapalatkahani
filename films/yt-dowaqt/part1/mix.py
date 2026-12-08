"""Part 1 sound: voices + synthesized SFX/music (+ CC0 heartbeat from films/sounds). -> mix.wav (48 kHz stereo)"""
import numpy as np, wave, json, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; END = 84.5; N = int(SR * END)
L = np.zeros(N); Rr = np.zeros(N)
rng = np.random.default_rng(7)
t = np.arange(N) / SR
V = {"v1": 5.8, "v2": 10.0, "v3": 20.0, "v4": 33.3, "v5": 40.0, "v6": 58.3, "v7": 62.5, "v8": 77.0}

def load(f):
    w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    r = w.getframerate(); tt = np.arange(int(len(x) * SR / r)) / SR
    return np.interp(tt, np.arange(len(x)) / r, x)
def put(x, at, g=1.0, pan=0.0):
    i = int(at * SR); j = min(N, i + len(x))
    if j <= i: return
    L[i:j] += g * (1 - max(0, pan)) * x[:j - i]; Rr[i:j] += g * (1 + min(0, pan)) * x[:j - i]
def env(n, a, r):
    e = np.ones(n); ka = int(a * SR); kr = int(r * SR)
    if ka: e[:ka] = np.linspace(0, 1, ka)
    if kr: e[-kr:] *= np.linspace(1, 0, kr)
    return e
def lp(x, k):  # crude low-pass
    return np.convolve(x, np.ones(k) / k, "same")
def noise(d): return rng.standard_normal(int(d * SR))
def tone(f, d, decay=3.0, harm=(1, 0.5, 0.25)):
    tt = np.arange(int(d * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * (k + 1) * tt) for k, a in enumerate(harm)) * np.exp(-tt * decay)
def verb(x, d=0.05, fb=0.35, n=6):
    y = x.copy()
    for k in range(1, n + 1):
        s = int(SR * d * k * (1 + 0.11 * k)); y[s:] += x[:-s] * fb ** k
    return y

# ---------------- voices
for k, at in V.items():
    x = load(os.path.join(HERE, f"voice/p_{k}.wav"))
    if k == "v1": x = verb(x, 0.07, 0.45, 7)
    elif k == "v7": x = verb(x, 0.03, 0.2, 3) * 0.95
    else: x = verb(x, 0.035, 0.22, 4)
    put(x, at, 1.0)

# ---------------- shot 1 (0–9)
for k in range(6): put(tone(2200, 0.05, 60, (1,)) * 0.15, 0.05 + k * 0.1)          # HUD typing ticks
hum = (0.02 * np.sin(2 * np.pi * 100 * t[:int(2.0*SR)]) + 0.006 * lp(noise(2.0), 20)) ; put(hum * env(len(hum), 0.3, 0.05), 0.0)
b = lp(noise(3.0), 60) * np.exp(-np.arange(int(3.0*SR)) / SR * 1.6) * 3.0
b += 0.9 * np.sin(2 * np.pi * (55 - 20 * np.arange(len(b)) / SR) * np.arange(len(b)) / SR) * np.exp(-np.arange(len(b)) / SR * 1.2)
put(b, 2.0, 0.9)                                                                     # BLAST
put(lp(noise(0.4), 3) * np.exp(-np.arange(int(0.4*SR)) / SR * 9) * 0.6, 2.02, 1.0, 0.3)  # metal crash
ring = 0.05 * np.sin(2 * np.pi * 3300 * np.arange(int(3.5*SR)) / SR) * np.exp(-np.arange(int(3.5*SR)) / SR * 0.9)
put(ring, 2.1)                                                                       # ear ringing
for at, p in ((2.58, -0.4), (2.62, 0.4)):
    put(lp(noise(0.12), 8) * np.exp(-np.arange(int(0.12*SR)) / SR * 40) * 0.7, at, 1, p)   # cups hit floor
    put(lp(noise(0.5), 30) * np.exp(-np.arange(int(0.5*SR)) / SR * 8) * 0.5, at + 0.02, 1, p)  # splash
for k in range(8):                                                                   # muffled alarm
    a = tone(740, 0.35, 2, (1, 0.3)) * 0.12; put(lp(a, 12), 3.0 + k * 0.75, 1, 0.5)
put(lp(noise(0.3), 4) * np.exp(-np.arange(int(0.3*SR)) / SR * 14) * 1.2 + 0.6 * tone(90, 0.3, 12, (1,)), 3.5)  # palm slam on metal
siz = noise(1.6) * env(int(1.6*SR), 0.02, 0.4) * 0.25; siz -= lp(siz, 6); put(siz, 3.52)   # sizzle (high-passed)
sw = noise(0.7) * np.linspace(0, 1, int(0.7*SR)) ** 2 * 0.5; put(lp(sw, 4), 8.35)        # whoosh to white
# ---------------- basement bed (9–72): wind + server fans + piano
bed_n = int((72.0 - 9.0) * SR); tb = np.arange(bed_n) / SR
wind = lp(noise(63.0), 160) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * tb) * np.sin(2 * np.pi * 0.047 * tb + 1)) * 2.2
fans = 0.012 * np.sin(2 * np.pi * 120 * tb) + 0.01 * lp(noise(63.0), 4)
put((wind + fans) * env(bed_n, 0.6, 0.6), 9.0, 0.8)
def piano(f, at, g=0.12, d=3.5): put(tone(f, d, 1.3, (1, 0.35, 0.12, 0.05)) * g, at)
A = {"A3": 220, "C4": 261.6, "E4": 329.6, "G4": 392, "A4": 440, "B3": 246.9, "D4": 293.7, "F4": 349.2, "E3": 164.8}
for at, nt in ((9.6, "A3"), (10.4, "E4"), (11.2, "C4"), (13.0, "A3"), (13.8, "E4"), (14.6, "D4"), (16.4, "F4"), (17.2, "E4"), (18.4, "A3")):
    piano(A[nt], at)
# ---------------- science (19.5–33): drone + ticks + whoosh + fall
dn = int(13.5 * SR); td = np.arange(dn) / SR
drone = sum(0.03 * np.sin(2 * np.pi * f * td + ph) for f, ph in ((55, 0), (55.4, 1), (82.4, 2), (110.3, 0.5)))
put(drone * env(dn, 1.0, 0.6), 19.5)
for k in range(26): put(tone(1800, 0.03, 80, (1,)) * 0.08, 19.8 + k * 0.5)
put(lp(noise(1.2), 10) * env(int(1.2*SR), 0.6, 0.5) * 0.35, 24.6)                   # earth jumps ahead
fall = np.sin(2 * np.pi * np.cumsum(np.linspace(900, 120, int(3.2*SR))) / SR) * env(int(3.2*SR), 0.1, 0.8) * 0.08
put(fall, 28.2)
# ---------------- kshan-setu (33–58)
pw = int(4.0 * SR); tp = np.arange(pw) / SR
power = np.sin(2 * np.pi * np.cumsum(np.linspace(60, 220, pw)) / SR) * 0.07 * env(pw, 1.5, 1.0)
put(power, 35.4)
for k in range(10): put(lp(noise(0.04), 2) * 0.25, 35.6 + rng.uniform(0, 1.6))      # crackles
hm = int(22.0 * SR); th = np.arange(hm) / SR
hhum = (0.02 * np.sin(2 * np.pi * 220 * th) + 0.012 * np.sin(2 * np.pi * 330 * th)) * (0.8 + 0.2 * np.sin(2 * np.pi * 1.4 * th))
put(hhum * env(hm, 1.0, 1.0), 36.0)
for f, at in ((880, 45.5), (1318, 45.6), (1760, 45.7)): put(tone(f, 2.5, 1.5, (1, 0.2)) * 0.06, at)   # split shimmer
for at, nt in ((41.0, "A3"), (43.5, "C4"), (46.0, "E4"), (49.0, "A4"), (52.0, "G4"), (55.0, "E4")): piano(A[nt], at, 0.09)
# ---------------- note (58–72): marker squeaks
for k in range(7):
    for j in range(5):
        sq = noise(0.12) * env(int(0.12*SR), 0.02, 0.05) * 0.12; sq -= lp(sq, 3)
        put(sq, 59.0 + k * 1.05 + j * 0.18)
for at, nt in ((62.5, "A3"), (64.5, "E4"), (66.5, "C4"), (68.5, "B3"), (70.2, "A3")): piano(A[nt], at, 0.1)
# ---------------- button (72–84.5)
for k in range(24): put(tone(1500 + (k % 3) * 200, 0.04, 70, (1,)) * 0.1, 72.4 + k * 0.1)   # timer roll
put(tone(2000, 0.25, 8, (1,)) * 0.15, 74.9)
hb, hsr = None, None
tmp = "/tmp/claude-0/-home-claude-pannapalatkahani/ca13795f-54aa-5679-b878-c41786436453/scratchpad/hb.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(HERE, "../../sounds/heartbeat-80bpm__loudernoises__332819.flac"), "-ac", "1", tmp], check=True)
w_ = wave.open(tmp); hsr = w_.getframerate(); hb = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(float) / 32768
if hb is not None:
    if hb.ndim > 1: hb = hb.mean(1)
    seg = hb[: int(6.0 * hsr)]
    sp = 1.25; tt = np.arange(int(len(seg) / sp * SR / hsr)) / SR
    x = np.interp(tt * sp, np.arange(len(seg)) / hsr, seg)
    put(x * env(len(x), 0.5, 0.5) * 0.7, 74.6)
put(lp(noise(0.08), 2) * 0.9 + tone(1200, 0.08, 60, (1,)) * 0.5, 80.6)              # CLICK
rise = np.sin(2 * np.pi * np.cumsum(np.linspace(200, 2400, int(0.9*SR))) / SR) * np.linspace(0, 1, int(0.9*SR)) * 0.12
put(rise + lp(noise(0.9), 5) * np.linspace(0, 1, int(0.9*SR)) ** 2 * 0.4, 80.62)
put(0.7 * np.sin(2 * np.pi * 40 * np.arange(int(2.5*SR)) / SR) * np.exp(-np.arange(int(2.5*SR)) / SR * 1.5), 81.5)  # sub boom
put(tone(110, 3.0, 0.8, (1, 0.4, 0.2)) * 0.18, 81.9); put(tone(164.8, 3.0, 0.8, (1, 0.4)) * 0.12, 82.0)   # title chord
# ---------------- out
st = np.stack([L, Rr], 1)
fade = np.clip(t / 0.2, 0, 1) * np.clip((END - t) / 0.6, 0, 1)
st *= fade[:, None]
st /= max(1e-9, np.abs(st).max() / 0.95)
w = wave.open(os.path.join(HERE, "mix.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close(); print("mix.wav", END)
