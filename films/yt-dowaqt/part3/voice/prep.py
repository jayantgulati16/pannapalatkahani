"""trim lead/tail silence, shorten pauses > 0.8 s to 0.6 s, level to rms 0.09 (v1 left loud) -> p_<id>.wav; prints durations"""
import wave, numpy as np, json
out = {}
for f in ["r1","t1","n1","r1b","t2","r2","t3","t4","t5"]:
    w = wave.open(f + ".wav"); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    hop = sr // 100
    e = np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0, len(x), hop)])
    on = e > (0.006 if f in ("t3","t5") else 0.012)
    idx = np.where(on)[0]
    a, b = max(0, idx[0] - 5), min(len(e), idx[-1] + 12)
    keep = []; run = 0
    for k in range(a, b):
        if not on[k]:
            run += 1
            if run > 60: continue  # >0.6 s of silence dropped
        else:
            run = 0
        keep.append(k)
    y = np.concatenate([x[k*hop:(k+1)*hop] for k in keep])
    if True:
        y *= 0.09 / (np.sqrt(np.mean(y**2)) + 1e-9)
    y = np.clip(y, -0.98, 0.98)
    o = wave.open(f"p_{f}.wav", "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes((y * 32767).astype(np.int16).tobytes()); o.close()
    out[f] = round(len(y) / sr, 2)
print(json.dumps(out)); json.dump(out, open("durations.json", "w"))
