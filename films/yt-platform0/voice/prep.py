"""trim leading/trailing silence, resample 48 kHz mono, level every take to the same speech RMS -> proc/<id>.wav ; prints durations json"""
import numpy as np, soundfile as sf, pathlib, json, subprocess
from scipy.signal import resample_poly
HERE = pathlib.Path(__file__).parent; (HERE / "proc").mkdir(exist_ok=True)
D = {}
for f in sorted(HERE.glob("*.wav")):
    x, sr = sf.read(f)
    if x.ndim > 1: x = x.mean(1)
    x = resample_poly(x, 48000, sr)
    e = np.convolve(np.abs(x), np.ones(480) / 480, "same")
    idx = np.where(e > 0.01 * e.max())[0]
    a, b = max(idx[0] - 1200, 0), min(idx[-1] + 4800, len(x))
    x = x[a:b]
    loud = e[a:b] > 0.1 * e.max()
    rms = np.sqrt(np.mean(x[loud] ** 2)) if loud.any() else 0.1
    x = x * (0.08 / rms)
    x = np.clip(x, -0.99, 0.99)
    sf.write(HERE / "proc" / f.name, x, 48000)
    D[f.stem] = round(len(x) / 48000, 2)
json.dump(D, open(HERE / "proc" / "durations.json", "w"), indent=0)
print(D)
