"""Part 1 v2 sound (Jayant: background was too loud/harsh, words unclear). Voice first: bed ducked under every line,
no hiss (all noise low-passed), soft piano + warm strings for the emotion. -> mix.wav (Part 2)"""
import numpy as np, wave, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; END = 77.0; N = int(SR * END)
t = np.arange(N) / SR
rng = np.random.default_rng(11)
VOX = np.zeros(N); MUS = np.zeros(N); SFX = np.zeros(N)
VN = {"n1": 1.0, "n2": 25.3, "n3": 34.5, "y1": 45.6, "y2": 53.2, "r1": 61.9, "n4": 66.6}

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

DM, BB = ["D3", "F3", "A3", "D4"], ["F2", "C3", "F3", "A3"]
NT.update({"D2": 73.4, "Bb2": 116.5})
# ---------------- voices
for k, at in VN.items():
    x = load(os.path.join(HERE, f"voice/p_{k}.wav"))
    if k in ("y1", "y2"): x = verb(x, 0.03, 0.25, 4)
    elif k == "r1": x = verb(x, 0.04, 0.3, 4) * 1.1
    else: x = verb(x, 0.03, 0.18, 3)
    put(VOX, x, at)
# ---------------- music
pad([NT["A2"], NT["E3"], NT["A3"]], 0.0, 12.8, 0.022, 2.5, 1.2)
for at, n in ((1.5, "A3"), (4.5, "E4"), (7.5, "C4"), (9.6, "B3")): put(MUS, pnote(NT[n], 3.0, 0.05), at)
sw = lp2(noise(6.5), 30) * np.linspace(0, 1, int(6.5*SR)) ** 2 * 1.2; put(SFX, sw, 12.5, 0.5)       # tunnel swell
pad([NT["E4"], NT["A4"], NT["B4"]], 12.6, 6.6, 0.02, 2.0, 1.0)
put(SFX, 0.5*np.sin(2*np.pi*42*np.arange(int(2*SR))/SR)*np.exp(-np.arange(int(2*SR))/SR*2), 12.5)
chords([CM, AM, FM, CM, GM], 19.4, 2.9, 0.03)                                                   # joy-tears
melody(["G4", None, "C5", "E5", None, "D5", "C5", None, "A4", "C5", None, "G4", "E4"], 20.2, 0.95, 0.075)
for at in (31.55, 31.6): put(SFX, lp(noise(0.15), 30) * np.exp(-np.arange(int(0.15*SR))/SR*35) * 0.5, at)
for k in range(5): put(SFX, lp(noise(0.08), 60) * np.exp(-np.arange(int(0.08*SR))/SR*40) * 0.7, 32.0 + k*0.28)
put(SFX, lp(noise(0.8), 30) * np.linspace(0, 1, int(0.8*SR))**2 * 0.4, 32.9)
pad([NT["D2"], NT["A2"], NT["D3"], NT["F3"]], 34.0, 22.3, 0.024, 2.0, 1.0)                      # tension
for k in range(40): put(SFX, np.sin(2*np.pi*1000*np.arange(int(0.02*SR))/SR) * 0.025, 34.3 + k*0.5)
put(SFX, 0.5*np.sin(2*np.pi*55*np.arange(int(1*SR))/SR)*np.exp(-np.arange(int(1*SR))/SR*4), 39.6)   # jolt
pad([NT["Bb2"], NT["E3"], NT["A3"]], 39.6, 3.0, 0.03, 0.05, 2.0)
put(SFX, hb[: int(8*SR)] * env(int(8*SR), 0.3, 1.0), 41.0, 0.45)
put(SFX, hb[: int(6*SR)] * env(int(6*SR), 0.5, 0.8), 56.0, 0.4)
for at, n in ((49.6, "D4"), (50.6, "F4"), (51.4, "A4")): put(MUS, pnote(NT[n], 2.5, 0.05), at)
for k in range(4): put(SFX, np.sin(2*np.pi*1500*np.arange(int(0.06*SR))/SR)*env(int(0.06*SR), 0.002, 0.02)*0.06, 52.05 + k)
put(SFX, 0.35*np.sin(2*np.pi*60*np.arange(int(0.8*SR))/SR)*np.exp(-np.arange(int(0.8*SR))/SR*5), 53.2)
for k in range(10): put(SFX, lp(noise(0.08), 60) * np.exp(-np.arange(int(0.08*SR))/SR*40) * 0.6, 56.2 + k*0.3)  # running
chords([AM, FM, CM, GM, AM], 59.9, 2.6, 0.032)                                                  # she is alive
melody(["E5", "D5", "C5", None, "A4", "C5", "B4", None, "A4"], 60.3, 0.9, 0.07)
cr = np.sin(2*np.pi*np.cumsum(np.linspace(180, 120, int(1.8*SR)))/SR) * lp(np.abs(noise(1.8)), 200) * 0.25
put(SFX, cr * env(len(cr), 0.2, 0.4), 68.4)                                                     # door creak
rs = sum(np.sin(2*np.pi*f*np.arange(int(4*SR))/SR) for f in (220, 233, 247)) * np.linspace(0, 1, int(4*SR))**2 * 0.02
put(MUS, rs, 68.6)
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"]], 73.4, 3.6, 0.03, 0.3, 1.6)


# v2 extras: helmet lifted off (glass + cables), set down; panting after the run
put(SFX, lp(noise(0.5), 40) * np.linspace(0, 1, int(0.5*SR)) * 0.25, 40.6)
put(SFX, pnote(1318, 1.2, 0.03), 40.7); put(SFX, pnote(1760, 1.0, 0.02), 40.72)
put(SFX, lp(noise(0.2), 30) * np.exp(-np.arange(int(0.2*SR))/SR*20) * 0.6 + 0.3*np.sin(2*np.pi*110*np.arange(int(0.2*SR))/SR)*np.exp(-np.arange(int(0.2*SR))/SR*18), 42.1)
for k in range(4):
    br = lp(noise(0.35), 25) * env(int(0.35*SR), 0.08, 0.2) * 0.22
    put(SFX, br, 58.9 + k * 0.55)
for k in range(3):
    br = lp(noise(0.3), 25) * env(int(0.3*SR), 0.06, 0.18) * 0.18
    put(SFX, br, 33.0 + k * 0.4)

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
m = (t > 1.0) & (t < 10.0)
print("voice vs bed during v2 (dB):", round(rms(VOX[m]) - rms(BED[m]), 1), "| during v5:", round(rms(VOX[(t>34.5)&(t<41)]) - rms(BED[(t>34.5)&(t<41)]), 1))
