"""Part 1 v2 sound (Jayant: background was too loud/harsh, words unclear). Voice first: bed ducked under every line,
no hiss (all noise low-passed), soft piano + warm strings for the emotion. -> mix.wav (Part 3)"""
import numpy as np, wave, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; END = 76.5; N = int(SR * END)
t = np.arange(N) / SR
rng = np.random.default_rng(11)
VOX = np.zeros(N); MUS = np.zeros(N); SFX = np.zeros(N)
VN = {"r1": 3.4, "t1": 10.9, "n1": 15.8, "r1b": 20.3, "t2": 25.0, "r2": 35.3, "t3": 43.4, "t4": 49.0, "t5": 59.8}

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

NT.update({"D2": 73.4, "Bb2": 116.5})
for k, at in VN.items():
    x = load(os.path.join(HERE, f"voice/p_{k}.wav"))
    x = verb(x, 0.035, 0.22, 4)
    if k == "t4": x = verb(x, 0.06, 0.3, 5) * 0.95
    put(VOX, x, at)
# reactor hum bed (calm cyan), stops during the memory, returns
hm = int(END*SR); th = np.arange(hm)/SR
bed = (0.010*np.sin(2*np.pi*55*th) + 0.006*np.sin(2*np.pi*110*th+1)) * (0.85 + 0.15*np.sin(2*np.pi*0.4*th))
mask = (((th > 0.5) & (th < 48.6)) | ((th > 59.5) & (th < 72.4))).astype(float); mask = lp(mask, int(0.6*SR))
SFX += bed * mask
# door opens + running steps + hands grab
cr = np.sin(2*np.pi*np.cumsum(np.linspace(160, 110, int(0.9*SR)))/SR) * lp(np.abs(noise(0.9)), 200) * 0.2
put(SFX, cr * env(len(cr), 0.1, 0.3), 0.8)
for k in range(8): put(SFX, lp(noise(0.08), 60) * np.exp(-np.arange(int(0.08*SR))/SR*40) * 0.5, 1.3 + k*0.29)
put(SFX, lp(noise(0.15), 30) * np.exp(-np.arange(int(0.15*SR))/SR*25) * 0.35, 6.0)
# music: heartbreak strings under Tara, tension under Raghav
chords([AM, FM, CM, GM], 5.8, 2.5, 0.026)
melody(["E5", None, "D5", "C5", None, "B4", "A4"], 10.6, 0.9, 0.06)
pad([NT["D2"], NT["A2"], NT["D3"]], 15.4, 8.8, 0.02, 1.0, 1.0)              # silence / disbelief
for k in range(4): put(SFX, np.sin(2*np.pi*1500*np.arange(int(0.05*SR))/SR)*env(int(0.05*SR), 0.002, 0.02)*0.05, 24.2 + k*0.5)   # monitor blips
put(SFX, pnote(880, 2.0, 0.04), 25.0); put(SFX, pnote(1318.5, 2.0, 0.03), 25.05)
chords([FM, CM, AM, GM, FM], 25.2, 2.2, 0.028)
melody(["A4", "C5", "E5", None, "D5", "C5", "B4", None, "A4"], 26.0, 0.95, 0.06)
pad([NT["Bb2"], NT["F3"], NT["A3"]], 35.0, 8.2, 0.022, 0.8, 1.2)
put(SFX, hb[: int(8*SR)] * env(int(8*SR), 0.5, 1.0), 35.2, 0.35)
chords([AM, FM], 43.0, 2.8, 0.03)
# memory: alarm, steam, strain, tense strings rising, glitch
for k in range(14): put(SFX, lp(np.sin(2*np.pi*780*np.arange(int(0.35*SR))/SR) * env(int(0.35*SR), 0.02, 0.1), 15) * 0.07, 48.8 + k*0.75)
stm = lp2(noise(11.0), 40) * 0.9 * env(int(11*SR), 1.0, 1.0); put(SFX, stm, 48.6, 0.3)
rs = sum(np.sin(2*np.pi*f*np.arange(int(10.8*SR))/SR) for f in (220, 233.1, 246.9, 261.6)) * np.linspace(0, 1, int(10.8*SR))**2 * 0.015
put(MUS, rs, 48.7)
put(SFX, lp(noise(0.5), 30) * env(int(0.5*SR), 0.02, 0.3) * 0.5 + 0.3*np.sin(2*np.pi*70*np.arange(int(0.5*SR))/SR)*np.exp(-np.arange(int(0.5*SR))/SR*6), 52.0)   # lock clunk
put(SFX, 0.4*np.sin(2*np.pi*48*np.arange(int(1.5*SR))/SR)*np.exp(-np.arange(int(1.5*SR))/SR*2), 59.5)
# the confession: piano alone, then the newspaper hit and the swell
melody(["A4", None, "G4", "E4", None, "D4", "E4"], 60.0, 0.95, 0.07)
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"]], 60.0, 6.4, 0.02, 1.5, 1.0)
put(SFX, 0.5*np.sin(2*np.pi*42*np.arange(int(2*SR))/SR)*np.exp(-np.arange(int(2*SR))/SR*2.5), 66.5)
put(SFX, pnote(1760, 1.5, 0.05), 66.5)
chords([FM, AM], 67.3, 2.7, 0.04)
pad([NT["A2"], NT["E3"], NT["A3"], NT["C4"]], 73.0, 3.5, 0.035, 0.3, 1.6)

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
m = (t > 25.0) & (t < 34.5)
print("voice vs bed during v2 (dB):", round(rms(VOX[m]) - rms(BED[m]), 1), "| during v5:", round(rms(VOX[(t>35.3)&(t<42.5)]) - rms(BED[(t>35.3)&(t<42.5)]), 1))
