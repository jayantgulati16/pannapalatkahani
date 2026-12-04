"""sound for the 31.5 s train test"""
import numpy as np, soundfile as sf, pathlib
from scipy.signal import fftconvolve, butter, sosfilt, resample
HERE = pathlib.Path(__file__).parent; SR = 48000; DUR = 31.5; N = int(DUR*SR)
mix = np.zeros((N, 2)); rng = np.random.default_rng(5)
def add(x, t, g=1.0, pan=0.0):
    if x.ndim == 1: x = np.stack([x*(1-max(pan, 0)), x*(1+min(pan, 0))], 1)
    i = int(t*SR); n = min(len(x), N-i); mix[i:i+n] += x[:n]*g
def lp(x, f): return sosfilt(butter(4, f, "low", fs=SR, output="sos"), x, axis=0)
def hp(x, f): return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x, axis=0)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x, axis=0)
def nz(d): return rng.standard_normal(int(d*SR))
def env(n, a, r):
    e = np.ones(n); A, R = int(a*SR), int(r*SR); e[:A] = np.linspace(0, 1, A); e[-R:] *= np.linspace(1, 0, R); return e
def tone(f, d, saw=False):
    t = np.arange(int(d*SR))/SR; return 2*((f*t) % 1)-1 if saw else np.sin(2*np.pi*f*t)
rain, _ = sf.read(HERE/"out/rain-and-thunders__humanoide9000__324588.wav")
add(rain[int(40*SR):int(40*SR)+int(17.5*SR)]*env(int(17.5*SR), 0.5, 0.3)[:, None], 0, 0.16)   # muffled through the coach
add(rain[int(10*SR):int(10*SR)+int(14*SR)]*env(int(14*SR), 0.3, 0.5)[:, None], 17.5, 0.45)
# REAL running-train recording (Jayant, 4 Dec), looped, slowing down (resampled lower) to the stop at 5.2
run, _ = sf.read(HERE/"out/train-running__jayant.wav")
loop = np.concatenate([run]*3)
n_ = int(6.0*SR); tt_ = np.arange(n_)/SR
k = np.where(tt_ < 3.0, 1.0, np.maximum(0.45, 1.0 - (tt_-3.0)/2.2*0.55))   # full speed till 3.0 s, then braking
idx = np.cumsum(k).astype(int) % len(loop)
slow = loop[idx]; g = np.where(tt_ < 3.6, 1.0, np.clip(1 - (tt_-3.6)/1.8, 0, 1))
add(slow*g[:, None], 0, 1.25)
# (synth rumble + clickety-clack removed: Jayant heard two train sounds — only the real recording now)
br = bp(nz(2.2), 2500, 6500)*env(int(2.2*SR), 0.2, 0.6)*(1+0.6*np.sin(np.arange(int(2.2*SR))/SR*2*np.pi*9)); add(br*0.10, 3.4)
add(lp(nz(0.5), 300)*np.exp(-np.linspace(0, 6, int(0.5*SR)))*0.9, 4.95)     # jolt thump
# idle coach: fan hum, a snore
add(np.stack([lp(nz(17.5), 200)*0.05]*2, 1), 0)
for k in (7.0, 10.5, 13.8):
    add(lp(nz(0.9), 250)*env(int(0.9*SR), 0.3, 0.4)*0.12*(1+np.sin(np.arange(int(0.9*SR))/SR*2*np.pi*30)), k, 1.0, 0.4)
# exterior: tube buzz, steps down, doors slam in a row, departure without a horn
tt = np.arange(int(14*SR))/SR; add(sum(np.sin(2*np.pi*100*k*tt)/k for k in (1, 2, 3, 5))*0.03, 17.5)
for k in (18.2, 18.6, 19.3, 19.7, 20.3, 20.8, 21.4, 21.9):
    add(lp(nz(0.1), 900)*np.exp(-np.linspace(0, 10, int(0.1*SR)))*0.35, k)
for k in range(6):
    add(lp(nz(0.3), 500)*np.exp(-np.linspace(0, 8, int(0.3*SR)))*0.85, 24.6+k*0.05+k*0.04, 1.0, -0.5+k*0.2)
dep = loop[:int(6*SR)]; k = np.linspace(0.45, 1.15, len(dep)); idx = np.cumsum(k).astype(int); idx = idx[idx < len(loop)]
dep = loop[idx]; add(dep*env(len(dep), 0.8, 2.2)[:, None]*np.linspace(1, 0.35, len(dep))[:, None], 25.6, 0.8, -0.4)
# drone + a stinger at the slam
dr = lp(tone(55, DUR, True)*0.5+tone(55.4, DUR, True)*0.5, 240)*np.linspace(0.04, 0.11, N); add(np.stack([dr, np.roll(dr, 300)], 1), 0)
cl = sum(tone(f, 2.6, True) for f in (233.1, 246.9, 261.6, 277.2)); add(lp(cl, 2400)*env(len(cl), 0.03, 1.8)*0.03, 24.6)
# voices on their own bus; everything else ducks ~11 dB under speech (Jayant: narration was buried under the train)
vox = np.zeros_like(mix); venv = np.zeros(N)
for v, t0 in (("n3a", 0.5), ("v1", 14.8), ("n3b", 18.6)):
    x, _ = sf.read(HERE/f"voice/proc/{v}.wav"); i = int(t0*SR); n = min(len(x), N-i)
    pan = 0.25 if v == "v1" else 0
    vox[i:i+n] += np.stack([x[:n]*(1-max(pan, 0)), x[:n]*(1+min(pan, 0))], 1)*1.15
    e = np.abs(x[:n]); e = np.convolve(e, np.ones(4800)/4800, "same"); venv[i:i+n] = np.maximum(venv[i:i+n], (e > 0.01).astype(float))
venv = np.convolve(venv, np.ones(int(0.3*SR))/int(0.3*SR), "same")
mix = mix*(1 - 0.72*np.clip(venv, 0, 1))[:, None] + vox
mix[:int(0.4*SR)] *= np.linspace(0, 1, int(0.4*SR))[:, None]; mix[-int(1.0*SR):] *= np.linspace(1, 0, int(1.0*SR))[:, None]
sf.write(HERE/"out/train_mix.wav", np.tanh(mix*1.1)/1.1, SR); print("ok")
