"""Part 1 v2 sound (Jayant: background was too loud/harsh, words unclear). Voice first: bed ducked under every line,
no hiss (all noise low-passed), soft piano + warm strings for the emotion. -> mix.wav (Part 6)"""
import numpy as np, wave, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; END = 81.0; N = int(SR * END)
t = np.arange(N) / SR
rng = np.random.default_rng(11)
VOX = np.zeros(N); MUS = np.zeros(N); SFX = np.zeros(N)
VN = {"d1": 6.4, "d2": 12.9, "n1": 21.5, "d3": 35.4, "d4": 42.4, "o1": 68.8}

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
    put(VOX, verb(x, 0.035, 0.2, 4), at)
hm = int(58*SR); th = np.arange(hm)/SR
put(SFX, (0.006*np.sin(2*np.pi*55*th) + 0.004*np.sin(2*np.pi*110*th)) * env(hm, 1.0, 1.0), 0.0)    # calm lab hum
# soft piano + warm strings: peace, then the walk in the snow
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"]], 0.0, 6.5, 0.022, 1.5, 1.5)
chords([CM, GM, AM, FM], 6.0, 3.6, 0.02)
melody(["E4", None, "G4", None, "C5", None, "B4"], 6.5, 1.2, 0.045)
chords([FM, CM, GM, AM], 21.0, 3.5, 0.024)
melody(["C5", None, "E5", "D5", None, "C5", None, "A4", "G4", None, "A4"], 21.6, 1.15, 0.05)
chords([AM, FM, CM, GM, CM], 35.0, 2.9, 0.026)
melody(["E5", None, "D5", None, "C5", "D5", None, "E5", None, "G5"], 35.5, 1.15, 0.05)
# snow walk: full theme
chords([CM, GM, AM, FM, CM], 48.8, 1.9, 0.034)
melody(["C5", "E5", "G5", None, "E5", "D5", "C5", None, "D5", "E5", "C5"], 49.2, 0.8, 0.07)
wind = lp2(noise(9.5), 400) * 6; put(SFX, wind * env(len(wind), 1.0, 1.0), 49.0, 0.1)
for k in range(14): put(SFX, lp(noise(0.12), 80) * env(int(0.12*SR), 0.02, 0.08) * 0.12, 49.6 + k*0.62)   # footsteps in snow
# terminal: keys, the final beep, then silence + end card chord
for k in range(60): put(SFX, lp(noise(0.02), 4) * 0.08, 60.0 + k * 0.045 + (1.6 if k > 47 else 0))
put(SFX, np.sin(2*np.pi*1200*np.arange(int(0.18*SR))/SR) * env(int(0.18*SR), 0.005, 0.08) * 0.08, 65.3)
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"], NT["E4"]], 66.4, 14.6, 0.022, 1.2, 2.5)
melody(["E5", None, "C5", None, "A4"], 67.0, 1.3, 0.04)
put(SFX, lp(noise(0.05), 4) * 0.3, 71.2)
for k in range(6): put(SFX, pnote(1760 + 220*(k%2), 0.4, 0.02), 71.6 + k*0.12)
melody(["C5", "E5", "G5", None, "E5", None, "C5"], 74.0, 0.7, 0.035)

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
m = (t > 21.5) & (t < 34.0)
print("voice vs bed during v2 (dB):", round(rms(VOX[m]) - rms(BED[m]), 1), "| during v5:", round(rms(VOX[(t>35.4)&(t<41.8)]) - rms(BED[(t>35.4)&(t<41.8)]), 1))
