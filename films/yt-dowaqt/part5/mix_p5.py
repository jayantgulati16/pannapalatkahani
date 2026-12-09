"""Part 1 v2 sound (Jayant: background was too loud/harsh, words unclear). Voice first: bed ducked under every line,
no hiss (all noise low-passed), soft piano + warm strings for the emotion. -> mix.wav (Part 5)"""
import numpy as np, wave, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; END = 99.0; N = int(SR * END)
t = np.arange(N) / SR
rng = np.random.default_rng(11)
VOX = np.zeros(N); MUS = np.zeros(N); SFX = np.zeros(N)
VN = {"r1": 3.4, "t1": 16.4, "t2": 30.3, "r2": 44.3, "t3": 56.3, "r3": 60.4, "n1": 64.5, "n2": 80.4}

def load(f):
    w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    r = w.getframerate(); tt = np.arange(int(len(x) * SR / r)) / SR
    return np.interp(tt, np.arange(len(x)) / r, x)
def put(buf, x, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(x))
    if j > i: buf[i:j] += g * x[:j - i]
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
def lp2(x, k): return lp(lp(x, k), k)
def env(n, a, r):
    e = np.ones(n); ka, kr = int(a * SR), int(r * SR)
    if ka: e[:ka] = np.linspace(0, 1, ka)
    if kr: e[-kr:] *= np.linspace(1, 0, kr)
    return e
def noise(d): return rng.standard_normal(int(d * SR))
def verb(x, d=0.04, fb=0.3, n=5):
    y = x.copy()
    for k in range(1, n + 1):
        s = int(SR * d * k * (1 + 0.12 * k)); y[s:] += lp(x[:-s], 6) * fb ** k
    return y
def pnote(f, d=3.5, g=0.1):
    tt = np.arange(int(d * SR)) / SR
    x = (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*2) + 0.1*np.sin(2*np.pi*3*f*tt)*np.exp(-tt*3))
    return g * x * np.exp(-tt * 1.1) * env(len(tt), 0.005, 0.3)
def pad(freqs, at, d, g=0.03, a=1.8, r=2.0):
    tt = np.arange(int(d * SR)) / SR
    x = np.zeros(len(tt))
    for f in freqs:
        for det in (-0.6, 0, 0.7):
            vib = 1 + 0.002 * np.sin(2*np.pi*5.1*tt + f)
            x += np.sin(2*np.pi*(f + det)*tt*vib) + 0.25*np.sin(2*np.pi*2*(f+det)*tt)
    put(MUS, x / (len(freqs) * 3) * env(len(tt), a, r), at, g * 3)
NT = {"A2":110,"C3":130.8,"E3":164.8,"F2":87.3,"G2":98,"A3":220,"B3":246.9,"C4":261.6,"D4":293.7,"E4":329.6,"F4":349.2,"G4":392,"A4":440,"B4":493.9,"C5":523.3,"D5":587.3,"E5":659.3,"G3":196,"D3":146.8,"F3":174.6}
AM, FM, CM, GM = ["A2","E3","A3","C4","E4"], ["F2","C3","A3","C4","F4"], ["C3","G3","C4","E4","G4"], ["G2","D3","G3","B3","D4"]
def chords(seq, at, each, g=0.03):
    for k, c in enumerate(seq):
        pad([NT[n] for n in c], at + k * each, each + 1.6, g)
def melody(notes, at, step, g=0.09):
    for k, n in enumerate(notes):
        if n: put(MUS, pnote(NT[n], 3.2, g), at + k * step)

tmp = "/tmp/claude-0/-home-claude-pannapalatkahani/ca13795f-54aa-5679-b878-c41786436453/scratchpad/hb.wav"
if not os.path.exists(tmp):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(HERE, "../../sounds/heartbeat-80bpm__loudernoises__332819.flac"), "-ac", "1", tmp], check=True)
hb = load(tmp)



NT.update({"D2": 73.4, "Bb2": 116.5, "G5": 784.0, "C6": 1046.5})
for k, at in VN.items():
    x = load(os.path.join(HERE, f"voice/p_{k}.wav"))
    x = verb(x, 0.04 if k.startswith("n") else 0.035, 0.24, 4)
    put(VOX, x, at)
hm = int(END*SR); th = np.arange(hm)/SR
bed = (0.010*np.sin(2*np.pi*55*th) + 0.006*np.sin(2*np.pi*110*th+1)) * (0.85 + 0.15*np.sin(2*np.pi*0.4*th))
mask = ((th < 74.0)).astype(float); mask = lp(mask, int(0.5*SR))
SFX += bed * mask
for k in range(20): put(SFX, lp(np.sin(2*np.pi*880*np.arange(int(0.22*SR))/SR) * env(int(0.22*SR), 0.02, 0.08), 15) * 0.035, 0.2 + k*0.5)
put(SFX, lp(noise(0.6), 6) * env(int(0.6*SR), 0.01, 0.4) * 0.15, 0.6)            # glass cracks
for k in range(5): put(SFX, lp(noise(0.05), 3) * 0.25, 0.7 + k*0.23)
hiss = lp(noise(63.0), 8) * 0.035; put(SFX, hiss * env(len(hiss), 0.5, 2.0), 0.0)
# the goodbye: piano + warm strings
chords([AM, FM, CM, GM], 3.0, 3.2, 0.022)
chords([FM, CM, AM, GM, FM], 16.0, 2.8, 0.026)
melody(["E5", None, "D5", "C5", None, "A4", None, "C5", "B4", None, "A4"], 16.8, 1.1, 0.055)
for at in (21.2, 25.2): put(SFX, lp(noise(3.0), 30) * env(int(3*SR), 0.5, 1.5) * 0.15, at); put(SFX, pnote(1318.5, 3, 0.03), at + 0.3)
chords([AM, FM, CM, GM, AM], 30.0, 2.8, 0.028)
melody(["A4", "C5", "E5", None, "D5", "C5", None, "B4", "A4", None, "G4", "A4"], 35.0, 0.9, 0.06)
chords([CM, GM, AM, FM], 44.0, 3.0, 0.028)
melody(["G4", "A4", "C5", None, "E5", "D5", None, "C5", None, "A4"], 45.0, 1.0, 0.05)
chords([FM, CM], 56.0, 3.8, 0.03)
put(MUS, pnote(NT["E5"], 4, 0.06), 59.6); put(MUS, pnote(NT["A4"], 4, 0.06), 63.4)
# climax: rising harmonic swell -> 1 s of silence -> deep bass wave -> peace
sw = sum(np.sin(2*np.pi*f*np.arange(int(10*SR))/SR) for f in (220, 330, 440, 554.4, 659.3)) * np.linspace(0, 1, int(10*SR))**3 * 0.011
put(MUS, sw, 63.8)
for k in range(30): put(SFX, pnote(880 * (1 + (k % 5) * 0.25), 0.8, 0.007), 66.8 + k * 0.23)
put(SFX, 0.4*np.sin(2*np.pi*36*np.arange(int(4*SR))/SR)*np.exp(-np.arange(int(4*SR))/SR*0.9), 74.9)
put(SFX, lp2(noise(3), 300) * 4 * np.exp(-np.arange(int(3*SR))/SR*1.2), 74.9, 0.15)
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"], NT["E4"]], 76.2, 19.5, 0.03, 3.0, 3.0)
melody(["E4", None, "A4", None, "C5", None, "B4", None, "A4", None, None, "E5", None, "C6"], 80.0, 1.05, 0.045)
for at in (84.3, 88.4): put(SFX, lp(noise(3.6), 30) * env(int(3.6*SR), 0.6, 1.5) * 0.12, at)
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"]], 95.6, 3.4, 0.035, 0.3, 1.6)

# ---------------- ducking: bed −11 dB under the voice
ve = lp(np.abs(VOX), int(0.05*SR)); ve = np.maximum.accumulate(ve[::-1])[::-1] * 0 + ve
sm = lp(ve, int(0.4*SR))
duck = 1 - 0.72 * np.clip(sm / 0.02, 0, 1)
BED = (MUS + SFX) * duck
mix = VOX * 1.0 + BED
fade = np.clip(t / 0.2, 0, 1) * np.clip((END - t) / 0.6, 0, 1)
mix *= fade
mix /= max(1e-9, np.abs(mix).max() / 0.95)
st = np.stack([mix, mix], 1)
# a little width for music: offset copy
st[:, 1] = mix + 0.0
w = wave.open(os.path.join(HERE, "mix.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
def rms(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
m = (t > 16.4) & (t < 29.4)
print("voice vs bed during v2 (dB):", round(rms(VOX[m]) - rms(BED[m]), 1), "| during v5:", round(rms(VOX[(t>64.5)&(t<79.0)]) - rms(BED[(t>64.5)&(t<79.0)]), 1))
