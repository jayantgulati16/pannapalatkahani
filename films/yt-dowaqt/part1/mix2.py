"""Part 1 v2 sound (Jayant: background was too loud/harsh, words unclear). Voice first: bed ducked under every line,
no hiss (all noise low-passed), soft piano + warm strings for the emotion. -> mix2.wav"""
import numpy as np, wave, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; END = 95.0; N = int(SR * END)
t = np.arange(N) / SR
rng = np.random.default_rng(11)
VOX = np.zeros(N); MUS = np.zeros(N); SFX = np.zeros(N)
VN = {"tj": 8.4, "v1": 12.0, "v2": 17.5, "v3": 30.5, "v4": 43.8, "v5": 50.5, "v6": 68.8, "v7": 73.0, "v8": 87.5}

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

# ---------------- voices
for k, at in VN.items():
    x = load(os.path.join(HERE, f"voice/p_{k}.wav"))
    if k == "tj":
        x = verb(lp(x, 18), 0.03, 0.35, 4) * 0.85          # through the glass: muffled
    elif k == "v1":
        x = verb(x, 0.06, 0.35, 6) * 0.9
    else:
        x = verb(x, 0.03, 0.18, 3)
    put(VOX, x, at)

# ---------------- music
chords([AM, FM, CM, GM, AM], 4.4, 2.6, 0.032)                 # porthole → scream
melody(["E5", None, "D5", "C5", None, "B4", "A4", None, "C5", "B4", None, "A4"], 5.0, 0.9, 0.07)
chords([FM, CM, AM, GM], 21.4, 2.2, 0.03)                     # photo
melody(["A4", "C5", "E5", None, "D5", "C5", None, "B4", "A4"], 22.0, 0.85, 0.07)
chords([AM, FM], 17.0, 2.2, 0.018)                            # basement intro (soft)
for at, n in ((31, "A3"), (33, "E4"), (35, "C4"), (37, "A3"), (39, "E4"), (41, "B3")): put(MUS, pnote(NT[n], 3, 0.05), at)
chords([AM, FM, CM, GM, AM, FM], 44.0, 4.0, 0.018)            # kshan-setu
chords([AM, FM, CM, GM, AM], 68.6, 2.8, 0.026)                # note
melody(["E4", "A4", "C5", None, "B4", "A4", None, "G4", "A4"], 73.0, 1.0, 0.06)
pad([NT["A2"], NT["E3"]], 82.5, 8.5, 0.02)                    # button tension
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"]], 92.3, 3.0, 0.035, 0.3, 2.0)   # title

# ---------------- sfx (all soft, low-passed)
put(SFX, 0.01 * np.sin(2*np.pi*100*t[:int(2*SR)]) * env(int(2*SR), 0.3, 0.1), 0.0)
bl = lp2(noise(2.5), 120) * 3.5 * np.exp(-np.arange(int(2.5*SR)) / SR * 2.2)
bl += 0.6 * np.sin(2*np.pi*(50 - 18*np.arange(len(bl))/SR) * np.arange(len(bl))/SR) * np.exp(-np.arange(len(bl))/SR * 1.6)
put(SFX, bl, 2.0, 0.55)
for at in (2.58, 2.63):
    put(SFX, lp(noise(0.15), 30) * np.exp(-np.arange(int(0.15*SR))/SR * 35) * 0.5, at)
put(SFX, lp(noise(0.25), 25) * np.exp(-np.arange(int(0.25*SR))/SR * 16) + 0.4 * np.sin(2*np.pi*80*np.arange(int(0.25*SR))/SR) * np.exp(-np.arange(int(0.25*SR))/SR*14), 3.5, 0.5)
siz = lp(noise(1.1), 14) * env(int(1.1*SR), 0.05, 0.5); put(SFX, siz, 3.52, 0.06)
fire = lp2(noise(12.0), 60) * 1.6 * (0.7 + 0.3 * np.sin(2*np.pi*0.7*np.arange(int(12*SR))/SR))
put(SFX, fire * env(len(fire), 0.5, 1.0), 4.6, 0.35)
for k in range(22): put(SFX, lp(noise(0.03), 10) * 0.35, 4.8 + rng.uniform(0, 10.5))
tmp = "/tmp/claude-0/-home-claude-pannapalatkahani/ca13795f-54aa-5679-b878-c41786436453/scratchpad/hb.wav"
if not os.path.exists(tmp):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(HERE, "../../sounds/heartbeat-80bpm__loudernoises__332819.flac"), "-ac", "1", tmp], check=True)
hb = load(tmp)
put(SFX, hb[: int(7.0*SR)] * env(int(7.0*SR), 0.8, 1.0), 4.8, 0.45)            # slow heartbeat at the glass
for k in range(6): put(SFX, lp(np.sin(2*np.pi*620*np.arange(int(0.3*SR))/SR) * env(int(0.3*SR), 0.02, 0.1), 20) * 0.06, 11.8 + k * 0.7)
put(SFX, lp(noise(0.8), 30) * np.linspace(0, 1, int(0.8*SR)) ** 2 * 0.5, 15.6)    # soft whoosh to white
wind = lp2(noise(END), 400) * 6 * (0.6 + 0.4 * np.sin(2*np.pi*0.09*t))
wmask = ((t > 16.5) & (t < 68.5)).astype(float); wmask = lp(wmask, int(0.8*SR))
SFX += wind * wmask * 0.12
put(SFX, 0.008 * np.sin(2*np.pi*120*np.arange(int(52*SR))/SR) * env(int(52*SR), 1, 1), 16.5)
# science
dn = int(13.5*SR); td = np.arange(dn)/SR
put(SFX, sum(0.012*np.sin(2*np.pi*f*td+ph) for f, ph in ((55,0),(55.4,1),(82.4,2))) * env(dn, 1, 0.6), 30.0)
for k in range(26): put(SFX, np.sin(2*np.pi*1000*np.arange(int(0.02*SR))/SR) * 0.03, 30.3 + k*0.5)
put(SFX, lp(noise(1.2), 40) * env(int(1.2*SR), 0.6, 0.5) * 0.25, 35.1)
fall = np.sin(2*np.pi*np.cumsum(np.linspace(700, 120, int(3.2*SR)))/SR) * env(int(3.2*SR), 0.1, 0.8) * 0.04
put(SFX, fall, 38.7)
# kshan-setu
pw = int(4*SR); put(SFX, np.sin(2*np.pi*np.cumsum(np.linspace(60, 200, pw))/SR) * 0.035 * env(pw, 1.5, 1.0), 45.9)
hm = int(22*SR); th = np.arange(hm)/SR
put(SFX, 0.006*np.sin(2*np.pi*220*th) * (0.8+0.2*np.sin(2*np.pi*1.4*th)) * env(hm, 1, 1), 46.5)
for f, at in ((880, 56.0), (1318, 56.1), (1760, 56.2)): put(SFX, pnote(f, 2.2, 0.025), at)
# note: soft pen strokes
for k in range(7):
    for j in range(4): put(SFX, lp(noise(0.1), 25) * env(int(0.1*SR), 0.02, 0.04) * 0.12, 69.5 + k*1.05 + j*0.22)
# button
for k in range(24): put(SFX, np.sin(2*np.pi*1200*np.arange(int(0.03*SR))/SR) * env(int(0.03*SR), 0.002, 0.01) * 0.04, 82.9 + k*0.1)
put(SFX, hb[: int(6.0*SR)] * env(int(6.0*SR), 0.5, 0.6), 85.1, 0.5)
put(SFX, lp(noise(0.06), 6) * 0.5 + np.sin(2*np.pi*900*np.arange(int(0.06*SR))/SR) * np.exp(-np.arange(int(0.06*SR))/SR*60) * 0.3, 91.1)
rise = np.sin(2*np.pi*np.cumsum(np.linspace(200, 1600, int(0.9*SR)))/SR) * np.linspace(0, 1, int(0.9*SR)) * 0.05
put(SFX, rise + lp(noise(0.9), 30) * np.linspace(0, 1, int(0.9*SR))**2 * 0.25, 91.12)
put(SFX, 0.45*np.sin(2*np.pi*40*np.arange(int(2.5*SR))/SR) * np.exp(-np.arange(int(2.5*SR))/SR*1.5), 92.0)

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
w = wave.open(os.path.join(HERE, "mix2.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
def rms(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
m = (t > 17.5) & (t < 24.5)
print("voice vs bed during v2 (dB):", round(rms(VOX[m]) - rms(BED[m]), 1), "| during v5:", round(rms(VOX[(t>50.5)&(t<67)]) - rms(BED[(t>50.5)&(t<67)]), 1))
