"""PLATFORM 0 workprint — full sound mix in OUTPUT time (segments from timeline.json).
Real CC0 rain/thunder + heartbeat (films/sounds), Gemini voices (voice/proc), everything else synthesised.
python3 film_mix.py -> out/film_mix.wav"""
import json, numpy as np, soundfile as sf, subprocess, pathlib
from scipy.signal import fftconvolve, butter, sosfilt, resample, resample_poly

HERE = pathlib.Path(__file__).parent
import os
TL = json.load(open(HERE / os.environ.get("TL", "timeline.json")))
OUTNAME = os.environ.get("OUTWAV", "film_mix.wav")
SEG = TL["segments"]
SR = 48000
DUR = TL["out_total"]
N = int(SR * DUR) + SR
rng = np.random.default_rng(11)
bus = {k: np.zeros((N, 2), np.float32) for k in ("vo", "amb", "mus", "sfx")}

def O(td):
    acc = 0.0
    for a, b in SEG:
        if a <= td <= b: return acc + td - a
        acc += b - a
    return None

def load(path):
    path = pathlib.Path(path)
    if path.suffix != ".wav":
        wav = HERE / "out" / (path.stem + ".wav")
        if not wav.exists():
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(path), "-ar", str(SR), "-ac", "2", str(wav)], check=True)
        path = wav
    x, sr = sf.read(path)
    if sr != SR: x = resample_poly(x, SR, sr, axis=0)
    return x

def add(b, x, t, gain=1.0, pan=0.0):
    if t is None: return
    if x.ndim == 1:
        x = np.stack([x * (1 - max(pan, 0)), x * (1 + min(pan, 0))], 1)
    i = int(t * SR)
    if i >= N or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    bus[b][i:i + n] += (x[:n] * gain).astype(np.float32)

def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x, axis=0)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x, axis=0)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x, axis=0)
def env(n, a=0.01, r=0.2):
    e = np.ones(n); A, R = int(a * SR), int(r * SR)
    if A: e[:A] = np.linspace(0, 1, A)
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e
_IR = {}
def reverb(x, sec=2.5, wet=0.35):
    if sec not in _IR:
        ir = rng.standard_normal(int(sec * SR)) * np.exp(-np.linspace(0, 7, int(sec * SR))); _IR[sec] = lp(ir, 5000)
    ir = _IR[sec]
    y = fftconvolve(x, ir)[: len(x) + len(ir)]
    y = y / (np.max(np.abs(y)) + 1e-9) * np.max(np.abs(x))
    out = np.zeros(len(y)); out[: len(x)] += x * (1 - wet)
    return out + y * wet
def tone(f, dur, kind="sin", vib=0.0, vibf=5.0):
    t = np.arange(int(dur * SR)) / SR
    ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * vibf * t))) / SR
    return 2 * ((ph / (2 * np.pi)) % 1) - 1 if kind == "saw" else np.sin(ph)
def pitch(x, semis):
    r = 2 ** (semis / 12)
    return resample(x, int(len(x) / r))
def noise(d): return rng.standard_normal(int(d * SR))

DOG = load(HERE / "../sounds/dog-bark__dragon-studio__pixabay-450454.mp3")   # REAL barks (Pixabay, Jayant)
DOG_ON = [0.02, 0.3, 0.54, 1.1, 2.2, 2.44, 2.74, 3.38, 3.68, 4.38, 4.76, 5.40]
_bk = [0]
def bark(t, g=0.55, pitch=1.0):
    if t is None: return
    k = _bk[0] % (len(DOG_ON) - 1); _bk[0] += 1
    seg = DOG[int(DOG_ON[k] * SR): int(min(DOG_ON[k + 1], DOG_ON[k] + 0.45) * SR)]
    seg = seg * env(len(seg), 0.003, 0.05)[:, None]
    if abs(pitch - 1) > 0.01: seg = resample(seg, int(len(seg) / pitch))
    add("sfx", seg * g * 1.6, t, 1.0, 0.3)

# ------------------------------------------------------------------ voices (+ character effects)
FX = {
    "k1": lambda x: reverb(lp(x, 3500), 3.0, 0.55) * 0.9,
    "v5": lambda x: reverb(bp(x, 400, 2600), 2.5, 0.6) * 0.55,
    "m1": lambda x: reverb(pitch(x, -0.6), 3.0, 0.5),
    "w1": lambda x: reverb(pitch(x, -0.8), 3.0, 0.55),
    "v4": lambda x: pitch(x, -1.2) * 0.95,
    "t1": lambda x: reverb(lp(pitch(x, -2.5), 4000), 2.5, 0.45) * 1.15,
    "t2": lambda x: reverb(lp(pitch(x, -2.5), 4000), 2.5, 0.45) * 1.15,
    "g1": lambda x: reverb(lp(x, 1800), 1.5, 0.35) * 0.8,
    "tw1": lambda x: reverb(bp(x, 220, 5000), 1.2, 0.25),
    "n12a": lambda x: pitch(x, -0.5) * (1 - 0.15 + 0.15 * np.sin(2 * np.pi * 30 * np.arange(len(pitch(x, -0.5))) / SR)),
    "n12b": lambda x: pitch(x, -1.0) * (1 - 0.25 + 0.25 * np.sin(2 * np.pi * 30 * np.arange(len(pitch(x, -1.0))) / SR)),
    "n12c": lambda x: reverb(pitch(x, -1.5) * (1 - 0.3 + 0.3 * np.sin(2 * np.pi * 30 * np.arange(len(pitch(x, -1.5))) / SR)), 2.0, 0.2),
    "n14": lambda x: pitch(x, -1.5),
    "r2": lambda x: pitch(x, -0.6),
    "r3": lambda x: pitch(x, -0.6),
    "rh1": lambda x: pitch(x, -0.8),
}
PAN = {"v1": 0.25, "v2": 0.25, "v3": 0.35, "v4": -0.2, "k1": 0.55, "m1": 0.5, "w1": 0.45, "m2": 0.25, "m3": 0.25, "mh1": 0.35, "g1": -0.3, "m6": 0.35, "cw1": -0.45}
vo_env = np.zeros(N, np.float32)
for vid, td, to in TL["vo"]:
    x = load(HERE / "voice/proc" / f"{vid}.wav")
    if x.ndim > 1: x = x.mean(1)
    if vid in FX: x = FX[vid](x)
    add("vo", x, to, 1.0, PAN.get(vid, 0.0))
    i = int(to * SR); vo_env[i: i + len(x)] = 1.0

# ------------------------------------------------------------------ ambience per shot
rain = load(HERE / "../sounds/rain-and-thunders__humanoide9000__324588.mp3")
hb = load(HERE / "../sounds/heartbeat-80bpm__loudernoises__332819.flac")
def rain_bed(a, d, g=0.5, off=0.0):
    if a is None: return
    k = int((a * 1.37 + off) * SR) % (len(rain) - int(d * SR) - SR) if len(rain) > d * SR + SR else 0
    seg = rain[k:k + int(d * SR)]
    while len(seg) < int(d * SR): seg = np.concatenate([seg, rain[: int(d * SR) - len(seg)]])
    add("amb", seg * env(len(seg), 0.3, 0.3)[:, None], a, g)
def rumble(a, d, g=0.35, clack=True, bright=False):
    if a is None: return
    n = int(d * SR); x = lp(np.cumsum(rng.standard_normal(n)) * 0.002, 400 if not bright else 900)
    x = x / (np.max(np.abs(x)) + 1e-9)
    if clack:
        for k in np.arange(0.2, d, 0.9):
            c = hp(noise(0.06), 800) * np.exp(-np.linspace(0, 8, int(0.06 * SR))) * 0.6
            i = int(k * SR); x[i:i + len(c)] += c[: len(x) - i]
    add("amb", x * env(n, 0.4, 0.4), a, g)
def room(a, d, g=0.05):
    if a is None: return
    add("amb", lp(noise(d), 300) * env(int(d * SR), 0.3, 0.3), a, g)
def birds(a, d):
    if a is None: return
    for k in np.arange(0.5, d, 1.7):
        f = rng.uniform(2800, 4200); c = tone(f, 0.18, vib=0.08, vibf=28) * env(int(0.18 * SR), 0.01, 0.1) * 0.05
        add("amb", c, a + k + rng.uniform(0, 0.6), 1.0, rng.uniform(-0.6, 0.6))
def crackle(a, d):
    if a is None: return
    x = np.zeros(int(d * SR))
    idx = rng.integers(0, len(x), int(d * 40)); x[idx] = rng.uniform(-0.5, 0.5, len(idx))
    add("amb", hp(x, 1500) * 0.4, a)

EXT_NIGHT = {"A", "C", "S3b", "S4a", "S4b", "S5b", "S6a", "S6c", "S6d", "S6e", "S7a", "S7b", "S7c", "S8a", "S8c", "S9a", "S9b",
             "S9c", "S12a", "S12c", "S13", "B", "T1a", "T1b", "V1", "S5a", "S12b"}
for s in TL["shots"]:
    a, d, sid = s["out0"], s["t1"] - s["t0"], s["id"]
    if sid in EXT_NIGHT: rain_bed(a, d, 0.42 if sid not in ("V1", "S5a", "S12b") else 0.25)
    if sid == "TI": rain_bed(a, d, 0.12)
    if sid == "TE": rain_bed(a, d, 0.42)
    if sid in ("S10a", "S10b"): rumble(a, d, 0.22, bright=True); birds(a, d)
    if sid == "S11a": room(a, d, 0.04); birds(a, d)
    if sid == "N1": room(a, d, 0.03)
    if sid in ("F1", "F2", "F3"): rain_bed(a, d, 0.3, off=7); crackle(a, d)
    if sid == "S4c": room(a, d, 0.04)

# ------------------------------------------------------------------ music bed: drone with an intensity curve (night parts)
def drone(a, d, lvl=0.10, base=55.0):
    if a is None: return
    x = (tone(base, d, "saw") * 0.5 + tone(base * 1.007, d, "saw") * 0.5 + tone(base * 1.5, d) * 0.25)
    x = lp(x, 240) * env(int(d * SR), 1.5, 1.5) * lvl
    add("mus", np.stack([x, np.roll(x, 300)], 1), a)
for s in TL["shots"]:
    a, d, sid = s["out0"], s["t1"] - s["t0"], s["id"]
    if sid in EXT_NIGHT or sid in ("S4c", "TI", "TE", "N1", "F1", "F2", "F3"):
        lvl = {"C": 0.12, "S7b": 0.14, "S9b": 0.15, "S9c": 0.16, "T1b": 0.14, "S12c": 0.13, "S13": 0.13, "N1": 0.10}.get(sid, 0.08)
        drone(a, d + 0.4, lvl, 49.0 if sid in ("S12a", "S12b", "S12c", "S13", "N1") else 55.0)

def heartbeat(a, d, s0=1.0, s1=1.6, g0=0.3, g1=0.8):
    if a is None: return
    t0, pos, seg = a, 0.0, 0.75
    while t0 < a + d:
        u = (t0 - a) / d; sp = s0 + (s1 - s0) * u
        piece = hb[int(pos * SR): int((pos + seg) * SR)]
        if len(piece) < 10: pos = 0.0; continue
        add("sfx", resample(piece, int(len(piece) / sp)), t0, g0 + (g1 - g0) * u)
        t0 += seg / sp; pos = (pos + seg) % 29.0
heartbeat(O(14.8), 15.5); heartbeat(O(181.0), 15.0, 1.1, 1.7); heartbeat(O(240.0), 15.0, 1.2, 1.9, 0.35, 0.9)
heartbeat(O(1206.0), 13.0, 1.1, 1.6); heartbeat(O(98.5), 8.0, 1.0, 1.3, 0.2, 0.5)

def stinger(t, g=0.04, root=233.1):
    if t is None: return
    cl = sum(tone(root * r, 2.6, "saw", vib=0.003, vibf=6) for r in (1, 1.06, 1.122, 1.189, 2.0))
    add("mus", reverb(lp(cl, 2400) * env(len(cl), 0.04, 1.6) * g, 2.5, 0.4), t)
def subdrop(t, g=0.6):
    if t is None: return
    x = np.sin(2 * np.pi * np.cumsum(np.linspace(70, 28, int(2.5 * SR))) / SR) * np.exp(-np.linspace(0, 3, int(2.5 * SR)))
    add("sfx", x * g, t)
def musicbox(t, notes=(1046.5, 1244.5, 932.3, 830.6), gap=0.55, g=0.05):
    if t is None: return
    for k, f in enumerate(notes):
        add("mus", reverb(tone(f, 1.6) * np.exp(-np.linspace(0, 6, int(1.6 * SR))) * g, 1.5, 0.5), t + k * gap, 1.0, 0.3)
HORN = load(HERE / "../sounds/train-horn__jayant.mp3")[int(0.9 * SR):]   # real horn (Jayant)
RUN = load(HERE / "../sounds/train-running__jayant.mp3")                    # real running train (Jayant)
def horn(t, g=0.08):
    if t is None: return
    add("sfx", HORN * (g / 0.08) * 0.55, t, 1.0, 0.2)
def run_train(t, d, k0=1.0, k1=1.0, g=0.8, fade_in=0.3, fade_out=0.5):
    """real running-train loop, playback rate ramps k0->k1 (braking <1, departing >1)"""
    if t is None: return
    n = int(d * SR); loop = np.concatenate([RUN] * (int(d / 5.5) + 3))
    idx = (np.cumsum(np.linspace(k0, k1, n))).astype(int) % len(loop)
    x = loop[idx] * env(n, fade_in, fade_out)[:, None]
    add("amb", x, t, g)

# ------------------------------------------------------------------ SFX in design time (mapped)
for td, to in TL["lightning"]:
    cr = hp(noise(0.35), 1500) * np.exp(-np.linspace(0, 10, int(0.35 * SR)))
    add("sfx", cr * 0.5, to)
    th = rain[int(23.0 * SR): int(29.0 * SR)] * env(int(6 * SR), 0.02, 2.0)[:, None]
    add("sfx", th, to + 0.15, 0.6)
    stinger(to, 0.035)
# hook specifics
add("sfx", reverb(lp(tone(587, 2.2, vib=0.004) + tone(698, 2.2, vib=0.004) * 0.8, 1800) * env(int(2.2 * SR), 0.25, 1.0), 3.0, 0.7) * 0.05, O(3.4), 1.0, -0.6)
for k in range(3):
    add("sfx", lp(tone(150, 0.32, "saw") * env(int(0.32 * SR), 0.01, 0.05), 600) * 0.12, O(10.6 + k * 0.5))
for k, td in enumerate((9.6, 10.3, 11.1, 12.0, 12.7, 13.6, 14.3)):
    add("sfx", reverb(tone(1800 - k * 90, 0.12) * np.exp(-np.linspace(0, 9, int(0.12 * SR))), 0.8, 0.4) * 0.12, O(td))
subdrop(O(31.2)); horn(O(31.2)); musicbox(O(33.4))
# tube buzz on platform wides
for s in TL["shots"]:
    if s["id"] in ("A", "S3b", "S5b", "S6a", "S6c", "S7a", "S7c", "S8a", "S12a", "S12c", "S13", "S4b"):
        d = s["t1"] - s["t0"]; tt = np.arange(int(d * SR)) / SR
        bz = sum(np.sin(2 * np.pi * 100 * k * tt) / k for k in (1, 2, 3, 5)) * 0.035 * env(len(tt), 0.2, 0.2)
        add("amb", bz, s["out0"])
# train (3D TI/TE): real running sound, braking 41.0-43.2, jolt 43.0, doors slam 62.6, departure 63.6 (no horn)
run_train(O(38.0), 3.0, 1.0, 1.0, 1.0, 0.2, 0.05); run_train(O(41.0), 2.6, 1.0, 0.45, 1.0, 0.05, 1.6)
br = bp(noise(2.2), 2500, 6500) * env(int(2.2 * SR), 0.2, 0.6) * (1 + 0.6 * np.sin(np.arange(int(2.2 * SR)) / SR * 2 * np.pi * 9))
add("sfx", br * 0.10, O(41.4))
add("sfx", lp(noise(0.5), 300) * np.exp(-np.linspace(0, 6, int(0.5 * SR))) * 0.9, O(42.95))
for k in range(6):
    add("sfx", lp(noise(0.3), 500) * np.exp(-np.linspace(0, 8, int(0.3 * SR))) * 0.85, O(62.6 + k * 0.09), 1.0, -0.5 + k * 0.2)
run_train(O(63.6), 6.4, 0.45, 1.2, 0.8, 0.8, 2.2)
# clock that never advances: tick... tick (same tick)
for k in np.arange(70.2, 84.0, 1.0):
    add("sfx", hp(noise(0.03), 2500) * np.exp(-np.linspace(0, 10, int(0.03 * SR))) * 0.35, O(k))
# register: ink drip
for k in (101.4, 102.9, 104.2):
    add("sfx", reverb(tone(900, 0.1) * np.exp(-np.linspace(0, 12, int(0.1 * SR))), 0.6, 0.3) * 0.15, O(k))
# rule cards: metallic bell
for td in (109.5, 112.2, 114.9):
    b = sum(tone(f, 2.0) * np.exp(-np.linspace(0, 5, int(2.0 * SR))) for f in (523, 1307, 2093)) * 0.04
    add("sfx", reverb(b, 2.0, 0.4), O(td))
musicbox(O(117.6), (880, 1046.5, 830.6), 0.5, 0.04)
# Vicky: whiteout silence handled by ducking; phone REC beeps
for k in (152.3, 153.3):
    add("sfx", tone(1400, 0.08) * 0.05, O(k))
# TT: footsteps + lantern creak + drip + ticket rustle
for k in np.arange(171.2, 178.0, 0.62):
    st = lp(noise(0.12), 700) * np.exp(-np.linspace(0, 10, int(0.12 * SR))) * 0.5
    add("sfx", reverb(st, 1.2, 0.3), O(k))
for k in np.arange(198.2, 203.0, 0.62):
    add("sfx", reverb(lp(noise(0.12), 700) * np.exp(-np.linspace(0, 10, int(0.12 * SR))) * 0.4, 1.2, 0.3), O(k))
for k in (180.0, 186.0, 192.0):
    add("sfx", bp(noise(0.5), 600, 1400) * env(int(0.5 * SR), 0.1, 0.3) * 0.06 * (1 + np.sin(np.arange(int(0.5 * SR)) / SR * 2 * np.pi * 30)), O(k))
add("sfx", reverb(tone(1500, 0.12) * np.exp(-np.linspace(0, 9, int(0.12 * SR))), 0.8, 0.4) * 0.2, O(193.6))
add("sfx", bp(noise(0.4), 2000, 7000) * env(int(0.4 * SR), 0.02, 0.2) * 0.12, O(196.0))
stinger(O(195.6), 0.03, 207.7)
# Mummy bench: music-box lullaby under m1
musicbox(O(204.5), (659.3, 784, 880, 784, 659.3, 587.3), 0.9, 0.03)
# the 1:17 train: horn, arrival rumble, scream glass slaps, door slam, hands stinger, total silence
horn(O(226.6), 0.1); horn(O(230.4), 0.12)
run_train(O(227.0), 8.0, 1.3, 0.35, 1.0, 1.5, 1.2)
for k in (234.2, 234.6, 235.1, 235.4):
    add("sfx", lp(noise(0.08), 1200) * np.exp(-np.linspace(0, 10, int(0.08 * SR))) * 0.6, O(k), 1.0, -0.4)
add("sfx", lp(noise(0.4), 400) * np.exp(-np.linspace(0, 7, int(0.4 * SR))) * 0.9, O(255.2))
stinger(O(258.4), 0.05, 220.0); subdrop(O(258.6), 0.5)
# morning: chaiwala bell + warm-but-wrong piano
for k, ch in enumerate(((261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7))):
    c = sum(tone(f * 1.004, 2.4) * np.exp(-np.linspace(0, 3, int(2.4 * SR))) for f in ch) * 0.03
    add("mus", reverb(c, 1.5, 0.3), O(265.0 + k * 2.4))
# tunnel roar + window bangs
tr = lp(noise(7.0), 300) * env(int(7.0 * SR), 0.4, 0.6) * 0.5
add("sfx", tr, O(277.5))
for k in np.arange(278.6, 284.0, 0.9):
    add("sfx", lp(noise(0.08), 900) * np.exp(-np.linspace(0, 10, int(0.08 * SR))) * 0.25, O(k))
stinger(O(278.0), 0.035, 246.9)
# home: doorbell, dog growl, spoon, tick
for k, f in enumerate((880, 698.5)):
    add("sfx", reverb(tone(f, 0.6) * np.exp(-np.linspace(0, 5, int(0.6 * SR))) * 0.08, 1.0, 0.3), O(287.3 + k * 0.45))
def growl(t, d, g=0.25):
    if t is None: return
    n_ = int(d * SR); am = 0.6 + 0.4 * np.sin(np.arange(n_) / SR * 2 * np.pi * 28)
    add("sfx", lp(noise(d), 350) * am * env(n_, 0.2, 0.4) * g, t, 1.0, 0.5)
growl(O(288.6), 4.0)
add("sfx", (tone(2600, 0.06) + tone(3900, 0.06)) * np.exp(-np.linspace(0, 10, int(0.06 * SR))) * 0.08, O(296.2))
add("sfx", (tone(2600, 0.06) + tone(3900, 0.06)) * np.exp(-np.linspace(0, 10, int(0.06 * SR))) * 0.08, O(296.5))
# night at home: barks, clock, mirror sting
for k in (1300.8, 1301.5, 1302.1, 1303.4, 1304.0):
    bark(O(k), 0.45, 1.0)
for k in np.arange(1300.2, 1328.0, 1.0):
    add("sfx", hp(noise(0.02), 3000) * np.exp(-np.linspace(0, 10, int(0.02 * SR))) * 0.12, O(k), 1.0, 0.4)
stinger(O(1307.6), 0.06, 207.7); subdrop(O(1307.6), 0.6)   # the demon in the mirror
for k in np.arange(1307.7, 1313.3, 0.9):
    add("sfx", lp(noise(0.5), 160) * env(int(0.5 * SR), 0.1, 0.3) * 0.35, O(k))   # low breathing growl
stinger(O(1321.8), 0.035, 233.1)   # the late reflection
# flashback: storm, pen scratching, lantern creak
for k in np.arange(1017.0, 1031.0, 0.35):
    add("sfx", bp(noise(0.12), 2500, 7000) * env(int(0.12 * SR), 0.02, 0.05) * 0.05, O(k + rng.uniform(0, 0.1)))
for k in (1035.0, 1036.6, 1038.4, 1040.0):
    add("sfx", bp(noise(0.45), 500, 1300) * env(int(0.45 * SR), 0.1, 0.3) * 0.08 * (1 + np.sin(np.arange(int(0.45 * SR)) / SR * 2 * np.pi * 25)), O(k))
musicbox(O(1036.0), (587.3, 523.3, 466.2, 440.0), 0.8, 0.035)
# live stream: comment pops, glitch at the end
for td in (1102.0, 1103.5, 1105.0, 1106.2, 1107.6, 1109.0, 1110.4, 1111.6, 1113.4, 1114.6, 1115.8, 1118.4, 1119.4, 1120.2, 1120.9):
    add("sfx", tone(1700, 0.05) * np.exp(-np.linspace(0, 10, int(0.05 * SR))) * 0.06, O(td), 1.0, 0.5)
add("sfx", hp(noise(1.2), 800) * env(int(1.2 * SR), 0.01, 0.1) * 0.12, O(1123.6))
heartbeat(O(1112.6), 12.0, 1.2, 1.9, 0.25, 0.8)
# reveal: wind gust + bag rip + sub drops
add("sfx", bp(noise(3.0), 200, 1200) * env(int(3 * SR), 1.0, 1.2) * 0.35, O(316.8))
add("sfx", bp(noise(0.5), 1500, 6000) * env(int(0.5 * SR), 0.01, 0.3) * 0.4, O(318.0))
subdrop(O(305.6), 0.45); subdrop(O(318.2), 0.55); stinger(O(318.2), 0.05, 207.7)
stinger(O(336.0), 0.05, 196.0); musicbox(O(339.0), (1046.5, 1244.5, 932.3, 830.6), 0.55, 0.05)
# loop: new train stops, then the bench voice; end card music box
horn(O(341.2), 0.07); run_train(O(341.0), 5.0, 0.8, 0.3, 0.6, 0.5, 1.0)
stinger(O(349.0), 0.04, 233.1)
musicbox(O(357.0), (1046.5, 1244.5, 932.3, 830.6, 1046.5), 0.7, 0.05)

# Bruno scene (design 1400-1425): doorbell, growl, barks, snaps, yelp, whimpers, spoon; S13a (1500-1514): doors, horn, departure
for k, f in enumerate((880, 698.5)):
    add("sfx", reverb(tone(f, 0.6) * np.exp(-np.linspace(0, 5, int(0.6 * SR))) * 0.08, 1.0, 0.3), O(1399.9 + k * 0.45) if O(1399.9) else O(1400.0 + k * 0.45))
growl(O(1400.4), 1.8, 0.3)
for k in np.arange(1402.0, 1411.2, 0.42):
    bark(O(k + rng.uniform(-0.05, 0.05)), 0.5, rng.uniform(0.9, 1.15))
for k in (1405.3, 1405.9, 1406.6, 1407.2):
    add("sfx", lp(noise(0.06), 2500) * np.exp(-np.linspace(0, 12, int(0.06 * SR))) * 0.5, O(k), 1.0, 0.2)   # teeth snapping
for k in np.arange(1411.4, 1425.0, 1.6):
    wh = tone(900, 0.5, vib=0.06, vibf=7) * env(int(0.5 * SR), 0.05, 0.3) * 0.05
    add("sfx", wh, O(k), 1.0, 0.5)
room(O(1400.0), 25.0, 0.04); birds(O(1400.0), 25.0)
add("sfx", (tone(2600, 0.06) + tone(3900, 0.06)) * np.exp(-np.linspace(0, 10, int(0.06 * SR))) * 0.08, O(1418.4))
add("sfx", (tone(2600, 0.06) + tone(3900, 0.06)) * np.exp(-np.linspace(0, 10, int(0.06 * SR))) * 0.08, O(1418.7))
rain_bed(O(1500.0), 14.0, 0.42); drone(O(1500.0), 14.4, 0.09, 49.0)
for k in range(6):
    add("sfx", lp(noise(0.3), 500) * np.exp(-np.linspace(0, 8, int(0.3 * SR))) * 0.85, O(1506.0 + k * 0.09), 1.0, -0.5 + k * 0.2)
horn(O(1506.6), 0.07); run_train(O(1507.0), 7.0, 0.45, 1.2, 0.8, 0.8, 2.2)
# ------------------------------------------------------------------ duck + sum
duck = np.convolve(vo_env, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
duck = (1 - 0.72 * np.clip(duck, 0, 1)).astype(np.float32)[:, None]
mix = bus["vo"] * 1.15 + (bus["amb"] * 0.9 + bus["mus"] * 1.0) * duck + bus["sfx"] * (0.4 + 0.6 * duck)
# hard silence moments (whiteout after Vicky, black after the hands)
for a, b in ((143.25, 145.6), (260.6, 262.1)):
    if O(a) is None or O(b) is None: continue
    i, j = int(O(a) * SR), int(O(b) * SR)
    mix[i:j] *= 0.08
mix = mix[: int(DUR * SR)]
mix[: int(0.5 * SR)] *= np.linspace(0, 1, int(0.5 * SR))[:, None]
mix[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None]
mix = np.tanh(mix * 1.1) / 1.1
sf.write(HERE / "out" / OUTNAME, mix, SR)
print("mix ok", DUR, float(np.max(np.abs(mix))))
