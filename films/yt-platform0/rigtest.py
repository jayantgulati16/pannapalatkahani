"""15 s ACTING TEST with the new rig: Vicky vlogs + laughs (v2), the fog calls (k1), Rohan shouts (r1), Vicky answers (v3) and walks to the bench.
python3 rigtest.py -> shots/RT.html + out/rt_mix.wav ; node render.cjs shots/RT.html out/rt 17 24"""
import json, pathlib, numpy as np, soundfile as sf
import film
from film import plat_bg, nakalchi, eyes, glow
import rig

HERE = pathlib.Path(__file__).parent
DUR = 17.0
CUES = [("v2", 0.5), ("k1", 6.0), ("r1", 11.4), ("v3", 13.6)]
LIP = {v: [t, 24, rig.lip_levels(HERE / f"voice/proc/{v}.wav")] for v, t in CUES}

cast = (f'<g transform="translate(1500,792) scale(0.52)">{nakalchi()}</g>'
        + rig.rig_person("vi", "vicky") + rig.rig_person("ro", "rohan"))
svg = plat_bg(extra=cast, holes=[(1060, 260, 560, 520), (820, 560, 520, 420), (1400, 600, 380, 380), (1845, 340, 90, 90)],
              after=eyes(1500, 445, 0.7) + '<g id="ringg"></g>')

JS = rig.rig_js() + r"""
const LIP=%LIP%;
const camera_=(z,cx,cy)=>camera(z,cx,cy);
window.shotJS=function(t){
  // ---------------- Vicky
  const vPose = [[0,'vlog'],[2.1,'laugh'],[3.7,'gesture'],[5.3,'vlog'],[6.5,'listen'],[13.5,'gesture'],[14.4,'vlog']];
  const vFace = t<6.6 ? -1 : 1;
  const walkV = t>14.4 ? (t-14.4)*1.7 : 0;
  const vx = t>14.4 ? lerp(1000,1460,clamp((t-14.4)/3.0)) : 1000;
  const vlip = lipAt(LIP.v2,t) || lipAt(LIP.v3,t);
  let vExpr = t<6.0 ? {mouth:'grin',brow:'raised'} : (t<6.6 ? {mouth:'rest',brow:'raised',eyes:'wide'} : {mouth:'frown',brow:'worried',eyes:'open',sweat:t>9});
  if(t>2.1&&t<3.7 && !vlip) vExpr.mouth='grin';
  rig('vi',{t, x:vx, y:800, s:lerp(0.62,0.5,clamp((t-14.4)/3)), face:vFace, pose:blendPose(vPose,t), walk:walkV, seed:1,
      hop: (t>2.1&&t<3.7)? -Math.abs(Math.sin(t*9))*8 : 0, nod: t<6? Math.sin(t*6)*3 : 0,
      lip: vlip, expr:vExpr, look: t<6.6? [-3,0] : [4,0], blink: autoBlink(t,0.4)});
  $('vi').setAttribute('opacity', t<15.6 ? 1 : 1-clamp((t-15.6)/1.2)*0.75);
  // ---------------- Rohan
  const rPose = [[0,'worried'],[6.1,'recoil'],[8.4,'worried'],[11.2,'reach'],[13.2,'worried'],[15.0,'mouth']];
  const rx = t<11.2 ? 600 : lerp(600,690,ease(clamp((t-11.2)/0.6)));
  const rlip = lipAt(LIP.r1,t);
  const rExpr = t<6.0 ? {brow:'worried',mouth:'frown'} : (t<11.2 ? {brow:'worried',eyes:'wide',mouth:'O',sweat:true} : {brow:'worried',eyes:'wide',mouth:'scream',sweat:true});
  rig('ro',{t, x:rx, y:800, s:0.62, face:1, pose:blendPose(rPose,t), walk: (t>11.2&&t<11.8)?(t-11.2)*1.6:0, seed:2.2,
      nod: (t>3.2&&t<4.4)? Math.sin((t-3.2)*16)*5 : 0, lip: rlip, expr:rExpr,
      look: t<6.1? [5,-1] : [6,0], blink: t<6? autoBlink(t,1.7):false});
  // camera
  const cz = t<11 ? lerp(1.42,1.5,clamp(t/11)) : lerp(1.5,1.35,clamp((t-11)/6));
  const ccx = t<6 ? 820 : t<11 ? lerp(820,900,clamp((t-6)/5)) : lerp(900,1120,ease(clamp((t-12.5)/4.5)));
  const sh = (t>6.0&&t<6.5)? (noise(t,3)-0.5)*10 : 0;
  camera_(cz, ccx, 520);
};
""".replace("%LIP%", json.dumps(LIP))

sh = dict(id="RT", t0=0.0, t1=DUR, svg=svg, js="window.shotJS(t);", html="", rain=True, vig=0.92, flashmul=1.0, flick=True)
film.VO = [(v, t) for v, t in CUES]
film.TEXT.update({})
film.CARDS = []
film.LIGHTNING = []
film.TOTAL = 999
page = film.page(sh).replace("url(fonts/", "url(../fonts/")
page = page.replace("<script>", "<script>" + JS, 1)
(HERE / "shots" / "RT.html").write_text(page)

# ---------------- quick mix
SR = 48000; N = int(DUR * SR)
mix = np.zeros((N, 2))
def add(x, t, g=1.0, pan=0.0):
    if x.ndim == 1: x = np.stack([x * (1 - max(pan, 0)), x * (1 + min(pan, 0))], 1)
    i = int(t * SR); n = min(len(x), N - i); mix[i:i + n] += x[:n] * g
from scipy.signal import fftconvolve, butter, sosfilt, resample, resample_poly
rng = np.random.default_rng(3)
def lp(x, f): return sosfilt(butter(4, f, "low", fs=SR, output="sos"), x, axis=0)
def hp(x, f): return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x, axis=0)
def rev(x, sec=2.5, wet=0.4):
    ir = rng.standard_normal(int(sec*SR)) * np.exp(-np.linspace(0, 7, int(sec*SR))); ir = lp(ir, 5000)
    y = fftconvolve(x, ir)[:len(x)+len(ir)]; y = y/(np.max(np.abs(y))+1e-9)*np.max(np.abs(x))
    o = np.zeros(len(y)); o[:len(x)] += x*(1-wet); return o + y*wet
def tone(f, d, saw=False):
    t = np.arange(int(d*SR))/SR; ph = 2*np.pi*f*t
    return 2*((f*t) % 1)-1 if saw else np.sin(ph)
import subprocess
rw = HERE/"out"/"rain-and-thunders__humanoide9000__324588.wav"
rain, _ = sf.read(rw)
add(rain[int(5*SR):int(5*SR)+N], 0, 0.42)
t_ = np.arange(N)/SR
add(sum(np.sin(2*np.pi*100*k*t_)/k for k in (1, 2, 3, 5))*0.03, 0)
dr = lp(tone(55, DUR, True)*0.5 + tone(55.4, DUR, True)*0.5, 240) * np.linspace(0.05, 0.13, N)
add(np.stack([dr, np.roll(dr, 300)], 1), 0)
duck = np.ones(N)
for v, t0 in CUES:
    x, _ = sf.read(HERE/f"voice/proc/{v}.wav")
    if v == "k1": x = rev(lp(x, 3500), 3.0, 0.55)*0.9
    add(x, t0, 1.0, {"v2": 0.25, "v3": 0.35, "k1": 0.55, "r1": -0.25}.get(v, 0))
    duck[int(t0*SR):int(t0*SR)+len(x)] = 0.5
cl = sum(tone(f, 2.6, True) for f in (233.1, 246.9, 261.6, 277.2, 466.2))
add(rev(lp(cl, 2400)*np.minimum(1, np.linspace(0, 30, len(cl)))*np.linspace(1, 0, len(cl))*0.035, 2.5, 0.4), 6.0)
hb, _ = sf.read(HERE/"out"/"heartbeat-80bpm__loudernoises__332819.wav")
t0 = 11.0; pos = 0
while t0 < DUR:
    pc = hb[int(pos*SR):int((pos+0.75)*SR)]; pc = resample(pc, int(len(pc)/1.5)); add(pc, t0, 0.6); t0 += 0.5; pos = (pos+0.75) % 29
for k in np.arange(14.5, DUR, 0.55):
    add(lp(rng.standard_normal(int(0.1*SR)), 700)*np.exp(-np.linspace(0, 10, int(0.1*SR)))*0.3, k)
mix *= 1.0
mix[:int(0.4*SR)] *= np.linspace(0, 1, int(0.4*SR))[:, None]
mix[-int(0.8*SR):] *= np.linspace(1, 0, int(0.8*SR))[:, None]
sf.write(HERE/"out"/"rt_mix.wav", np.tanh(mix*1.1)/1.1, SR)
print("ok")
