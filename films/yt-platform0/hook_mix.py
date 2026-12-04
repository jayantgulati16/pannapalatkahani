"""PLATFORM 0 hook — sound design (no voice yet). Real CC0 rain/thunder + heartbeat, the rest synthesised in numpy.
python3 hook_mix.py -> out/hook_mix.wav (then ffmpeg loudnorm -14 LUFS in the mux step)"""
import numpy as np, soundfile as sf, subprocess, pathlib
from scipy.signal import fftconvolve, butter, sosfilt, resample

HERE = pathlib.Path(__file__).parent
SR, DUR = 48000, 38.0
N = int(SR * DUR)
mix = np.zeros((N, 2))
rng = np.random.default_rng(7)

def load(name):
    wav = HERE / "out" / (name + ".wav")
    if not wav.exists():
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(HERE / "../sounds" / name), "-ar", str(SR), "-ac", "2", str(wav)], check=True)
    x, _ = sf.read(wav)
    return x

def add(x, t, gain=1.0, pan=0.0):
    if x.ndim == 1:
        x = np.stack([x * (1 - max(pan, 0)), x * (1 + min(pan, 0))], 1)
    i = int(t * SR)
    if i >= N: return
    n = min(len(x), N - i)
    mix[i:i + n] += x[:n] * gain

def env(n, a=0.01, r=0.2):
    e = np.ones(n); A, R = int(a * SR), int(r * SR)
    if A: e[:A] = np.linspace(0, 1, A)
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e

def lp(x, f, order=4):
    return sosfilt(butter(order, f, "low", fs=SR, output="sos"), x, axis=0)

def hp(x, f, order=2):
    return sosfilt(butter(order, f, "high", fs=SR, output="sos"), x, axis=0)

def reverb(x, sec=2.5, wet=0.35):
    ir = rng.standard_normal(int(sec * SR)) * np.exp(-np.linspace(0, 7, int(sec * SR)))
    ir = lp(ir, 5000)
    y = fftconvolve(x, ir)[: len(x) + int(sec * SR)]
    y /= np.max(np.abs(y)) + 1e-9
    out = np.zeros(len(y)); out[: len(x)] += x * (1 - wet)
    return out + y * wet * np.max(np.abs(x))

def tone(f, dur, kind="sin", vib=0.0, vibf=5.0):
    t = np.arange(int(dur * SR)) / SR
    ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * vibf * t))) / SR
    if kind == "saw":
        return 2 * ((ph / (2 * np.pi)) % 1) - 1
    return np.sin(ph)

t_all = np.arange(N) / SR

# 1 rain + thunder (file offset 1.0 s -> its thunder at 23.0 lands on the lightning at 22.0)
rain = load("rain-and-thunders__humanoide9000__324588.mp3")[int(1.0 * SR):]
rain = rain[: int(31.6 * SR)]
g = np.ones(len(rain)); g[-int(1.2 * SR):] = np.linspace(1, 0.05, int(1.2 * SR))
add(rain * g[:, None], 0.0, 0.55)

# 2 tube-light buzz (shot A + quieter behind C), cut during the flickers
buzz = sum(np.sin(2 * np.pi * 100 * k * t_all) / k for k in (1, 2, 3, 5)) * 0.05
gate = np.zeros(N)
gate[: int(9.2 * SR)] = 1.0
gate[int(14.8 * SR): int(30.6 * SR)] = 0.35
for a, b in ((2.10, 2.18), (2.26, 2.30), (6.80, 6.95), (7.02, 7.06), (19.9, 20.0)):
    gate[int(a * SR): int(b * SR)] = 0
    add(hp(rng.standard_normal(int(0.02 * SR)), 2000) * 0.25, b)  # relay tick when it comes back
add(np.stack([buzz * gate] * 2, 1), 0.0, 1.0)

# 3 distant whistle at 3.4 s (two detuned tones, far away)
wh = (tone(587, 2.2, vib=0.004) + tone(698, 2.2, vib=0.004) * 0.8) * env(int(2.2 * SR), 0.25, 1.0)
add(reverb(lp(wh, 1800), 3.0, 0.7) * 0.05, 3.4, pan=-0.6)

# 4 low drone, slowly opening up (0 - 30.6)
dr = (tone(55, 30.6, "saw") * 0.5 + tone(55.4, 30.6, "saw") * 0.5 + tone(82.6, 30.6) * 0.3)
dr = lp(dr, 260) * np.linspace(0.04, 0.14, len(dr)) * env(len(dr), 2.0, 0.4)
add(np.stack([dr, np.roll(dr, 400)], 1), 0.0)

# 5 phone shot: drips + missed-call buzz
for k, tt_ in enumerate((9.6, 10.3, 11.1, 12.0, 12.7, 13.6, 14.3)):
    d = tone(1800 - k * 90, 0.12) * np.exp(-np.linspace(0, 9, int(0.12 * SR)))
    add(reverb(d, 0.8, 0.4) * 0.12, tt_, pan=(k % 3 - 1) * 0.4)
for k in range(3):
    bz = tone(150, 0.32, "saw") * env(int(0.32 * SR), 0.01, 0.05)
    add(lp(bz, 600) * 0.12, 10.6 + k * 0.5)

# 6 heartbeat (real CC0), from 14.8, speeding up 1.0 -> 1.6x, louder
hb = load("heartbeat-80bpm__loudernoises__332819.flac")
t0, pos = 14.8, 0.0
seg = 0.75
while t0 < 30.3:
    u = (t0 - 14.8) / 15.5
    sp = 1.0 + 0.6 * u
    piece = hb[int(pos * SR): int((pos + seg) * SR)]
    if len(piece) < 10: pos = 0.0; continue
    piece = resample(piece, int(len(piece) / sp))
    add(piece, t0, 0.35 + 0.55 * u)
    t0 += seg / sp; pos = (pos + seg) % 29.0

# 7 lightning crack at 22.0 + string-cluster stinger
cr = hp(rng.standard_normal(int(0.35 * SR)), 1500) * np.exp(-np.linspace(0, 10, int(0.35 * SR)))
add(cr * 0.5, 22.0)
cl = sum(tone(f, 2.6, "saw", vib=0.003, vibf=6) for f in (233.1, 246.9, 261.6, 277.2, 466.2))
cl = lp(cl, 2400) * env(len(cl), 0.04, 1.6) * 0.035
add(reverb(cl, 2.5, 0.4), 22.0)

# 8 silence beat, then title: sub drop + train horn + bass hit
sub = np.sin(2 * np.pi * np.cumsum(np.linspace(70, 28, int(2.5 * SR))) / SR) * np.exp(-np.linspace(0, 3, int(2.5 * SR)))
add(sub * 0.6, 31.2)
horn = (tone(311.1, 2.4, "saw") + tone(370.0, 2.4, "saw") + tone(466.2, 2.4, "saw") * 0.6)
horn = lp(horn, 1400) * env(len(horn), 0.08, 0.9) * 0.08
add(reverb(horn, 3.5, 0.5), 31.2, pan=0.2)
hit = lp(rng.standard_normal(int(0.6 * SR)), 300) * np.exp(-np.linspace(0, 8, int(0.6 * SR)))
add(hit * 0.6, 31.2)
mb = sum(tone(f, 3.0) * np.exp(-np.linspace(0, 5, int(3.0 * SR))) for f in (1046.5,))
for k, f in enumerate((1046.5, 1244.5, 932.3, 830.6)):  # music box, minor, after the title lands
    n_ = tone(f, 1.6) * np.exp(-np.linspace(0, 6, int(1.6 * SR))) * 0.05
    add(reverb(n_, 1.5, 0.5), 33.4 + k * 0.55, pan=0.3)

# fades + soft clip
mix[: int(0.5 * SR)] *= np.linspace(0, 1, int(0.5 * SR))[:, None]
mix[-int(1.0 * SR):] *= np.linspace(1, 0, int(1.0 * SR))[:, None]
mix = np.tanh(mix * 1.2) / 1.2
sf.write(HERE / "out" / "hook_mix.wav", mix, SR)
print("mix ok", np.max(np.abs(mix)))
