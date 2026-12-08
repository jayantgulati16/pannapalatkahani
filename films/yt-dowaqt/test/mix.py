"""audio for the acting test: voices + reactor hum + cut boom + soft heartbeat (all synthesized here)"""
import numpy as np, wave
SR = 48000; END = 11.4
N = int(SR * END)
out = np.zeros(N)
def load(f):
    w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    r = w.getframerate(); t = np.arange(int(len(x) * SR / r)) / SR
    return np.interp(t, np.arange(len(x)) / r, x)
def put(x, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(x)); out[i:j] += g * x[:j - i]
def verb(x, d=0.045, fb=0.32, n=5):
    y = x.copy()
    for k in range(1, n + 1):
        s = int(SR * d * k * (1 + 0.13 * k)); y[s:] += x[:-s] * fb ** k
    return y
put(verb(load("voice/t1.wav")), 0.8, 0.95)
put(verb(load("voice/r1b.wav")), 6.5, 0.95)
t = np.arange(N) / SR
rng = np.random.default_rng(1)
hum = 0.05 * np.sin(2 * np.pi * 55 * t) + 0.03 * np.sin(2 * np.pi * 110 * t + 1) + 0.012 * np.sin(2 * np.pi * 165 * t)
hum *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.3 * t)
noise = rng.standard_normal(N); 
k = np.ones(400) / 400; air = np.convolve(noise, k, "same") * 0.25
out += hum + air * 0.4
# soft pad (sad chord) under Tara
for f in (220, 261.6, 329.6):
    out += 0.012 * np.sin(2 * np.pi * f * t) * np.clip(t / 1.5, 0, 1) * np.clip((6.0 - t) / 0.4, 0, 1)
# boom at the cut
tb = t - 6.0; m = tb >= 0
out[m] += 0.35 * np.sin(2 * np.pi * (60 - 25 * np.clip(tb[m], 0, 1)) * tb[m]) * np.exp(-tb[m] * 3)
# heartbeat in shot B
for b in np.arange(6.4, 11.0, 0.75):
    for off, g in ((0, 1), (0.16, 0.7)):
        tt = t - b - off; mm = (tt >= 0) & (tt < 0.25)
        out[mm] += 0.22 * g * np.sin(2 * np.pi * 50 * tt[mm]) * np.exp(-tt[mm] * 22)
fade = np.clip(t / 0.4, 0, 1) * np.clip((END - t) / 0.5, 0, 1)
out *= fade
out /= max(1e-9, np.abs(out).max() / 0.9)
st = np.stack([out, out], 1)
w = wave.open("mix.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close(); print("mix.wav", END)
