"""PART 1 v2 (Jayant 8 Dec: background too loud; add Tara crying behind the round glass of the door, Raghav looking at her
and screaming "Tara" — "emotion itna bhar do ki rona a jaye"). Re-uses film.py shots; new hook + photo beat; total 95 s.
NEW timeline: 1 HOOK 0–16.5 (blast 2.0, palm on door 3.0, PORTHOLE 4.6–11.6 with Tara's whisper, Raghav CU + scream 11.6–16.5)
2 basement 16.5–21.7 + PHOTO 21.7–30.0 · 3 science 30–43.5 · 4 Kshan-Setu 43.5–68.5 · 5 note 68.5–82.5 · 6 button 82.5–95
"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import real as R
import board as B
import film as F

FPS = 24
END = 95.0
SHIFT = 10.5   # shots 3–6 = old film.py times + 10.5
VN = {"v1": 12.0, "tj": 8.4, "v2": 17.5, "v3": 30.5, "v4": 43.8, "v5": 50.5, "v6": 68.8, "v7": 73.0, "v8": 87.5}
LVN = {k: F.levels(HERE / f"voice/p_{k}.wav") for k in ("v1", "tj")}
ease, lerp, cam, flash, black, glowe = F.ease, F.lerp, F.cam, F.flash, F.black, B.glowe


def lipn(key, t, rest):
    k = int(round((t - VN[key]) * FPS))
    lv = LVN[key]
    if k < 0 or k >= len(lv):
        return rest
    k -= k % 2
    v = lv[k]
    if v < 0.18:
        return rest
    return f"o:{0.3 if v < 0.55 else 0.65 if v < 0.95 else 0.9}"


# ------------------------------------------------------------------ PORTHOLE: Tara crying behind the round glass
PC, PR = (960, 520), 380


def porthole(t):
    d = t - 4.6
    S = R.R25
    s = f'<rect width="1920" height="1080" fill="{R.lg("#5a6672", "#8a96a2", "#30383f")}"/>'
    for y in (60, 1000):
        s += f'<rect x="0" y="{y}" width="1920" height="30" fill="#48525c"/>'
    s += glowe(PC[0], PC[1], 900, 700, "#ff5a1a", 0.35 + 0.1 * math.sin(t * 13))
    # inside the glass
    R.DEFS.append(f'<clipPath id="ph"><circle cx="{PC[0]}" cy="{PC[1]}" r="{PR}"/></clipPath>')
    inner = f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="{R.rg([(0, "#ffb050", 1), (0.5, "#c8401a", 1), (1, "#3a0a08", 1)], 0.5, 0.75, 0.9)}"/>'
    # smoke rising, thickening at the end
    thick = ease((t - 10.4) / 1.2)
    for k in range(9):
        ph = (t * 0.12 + k * 0.11) % 1
        x = PC[0] - PR + (k * 97) % (2 * PR)
        inner += f'<ellipse cx="{x + 40*math.sin(t+k):.0f}" cy="{PC[1] + PR - ph*2*PR:.0f}" rx="{120+80*ph:.0f}" ry="{70+50*ph:.0f}" fill="#6a5a58" opacity="{(0.25 + 0.4*thick)*(1-ph):.2f}"/>'
    # Tara: big close-up, crying, slow head shake, whisper "जाओ… राघव" (muffled)
    ex = dict(R.EX["broken"])
    ex.update(mouth=lipn("tj", t, "sadsmile" if t > 10.2 else "tight" if d < 1.2 else "sadsmile"), look=(-1.5, 0.5))
    b = F.blink(t, (6.3, 9.6))
    if b:
        ex["lid"] = b
    R.EX["_t"] = ex
    shakeh = 3.2 * math.sin(max(0, t - 6.6) * 2.4) * (6.6 < t < 8.3)
    R.HEAD_TF = f"rotate({shakeh - 4:.2f},0,140)"
    z = 2.2 + 0.2 * ease(d / 7)
    inner += f'<g transform="translate({PC[0]-70},{PC[1] + 1478*z - 10}) scale({z:.3f})" filter="url(#paint)">{R.tara("_t")}</g>'
    inner += f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="#ff6a1a" opacity="{0.16 + 0.08*math.sin(t*11):.2f}"/>'
    inner += f'<rect x="{PC[0]-PR}" y="{PC[1]-PR}" width="{2*PR}" height="{2*PR}" fill="#5a4a48" opacity="{0.55*thick:.2f}"/>'
    # her palm on the glass from inside (fingers up), from 5.6 s
    if t > 5.4:
        u = ease((t - 5.4) / 0.6)
        inner += f'<g transform="translate({PC[0]+190},{lerp(PC[1]+700, PC[1]+150, u):.0f}) rotate(180) scale(2.3)" opacity="0.95">' + R.hand(0, 0, R.TARA, -1, sc=1.2) + '</g>'
    s += f'<g clip-path="url(#ph)">{inner}</g>'
    # glass: reflections, steam
    s += f'<circle cx="{PC[0]}" cy="{PC[1]}" r="{PR}" fill="#ffffff" opacity="0.06"/>'
    s += R.L_(f"M{PC[0]-260},{PC[1]-200} C{PC[0]-200},{PC[1]-300} {PC[0]-80},{PC[1]-350} {PC[0]+20},{PC[1]-360}", "#ffffff", 16, 0.22)
    s += R.L_(f"M{PC[0]+220},{PC[1]+200} C{PC[0]+260},{PC[1]+120} {PC[0]+290},{PC[1]+40} {PC[0]+300},{PC[1]-40}", "#ffffff", 8, 0.15)
    # ring + bolts
    s += f'<circle cx="{PC[0]}" cy="{PC[1]}" r="{PR+34}" fill="none" stroke="{R.lg("#3a424a", "#a8b2bc", "#1a2026")}" stroke-width="70"/>'
    for a in range(0, 360, 30):
        x, y = PC[0] + (PR + 34) * math.cos(math.radians(a)), PC[1] + (PR + 34) * math.sin(math.radians(a))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#c8d0d8" stroke="#2a323a" stroke-width="3"/>'
    # Raghav's palm from outside meets hers (from 7.4 s), burnt red edges, trembling
    if t > 7.2:
        u = ease((t - 7.2) / 0.9)
        tr = 3 * math.sin(t * 31)
        hx, hy = PC[0] + 205 + tr, lerp(PC[1] + 900, PC[1] + 170, u)
        s += f'<g transform="translate({hx:.0f},{hy:.0f}) rotate(180) scale(2.45)" filter="url(#paint)">'
        s += R.P_(R.limb((0, -10), (4, -110), (8, -230), 60, 72), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
        s += R.P_(R.limb((8, -170), (10, -240), (12, -330), 92, 98), R.lg(S["jacket"]), R.OLC, 2.4)
        s += R.hand(0, 0, S, 1, sc=1.25)
        s += glowe(0, 50, 60, 70, "#ff3a1a", 0.35)
        s += '</g>'
    zc = 1.0 + 0.08 * ease(d / 7)
    out = cam(s, PC[0], PC[1], zc, *F.shake(t, 4.6, 8, 4))
    out += B.vignette(0.7)
    out += black(1 - d / 0.25) if d < 0.25 else ""
    return out


# ------------------------------------------------------------------ Raghav CU: tears, red light, "TARA!!"
def raghav_cu(t):
    d = t - 11.6
    sx, sy = F.shake(t, VN["v1"], 10, 2.5)
    ex = dict(R.EX["panic"]); ex.pop("sweat", None)
    after = t > VN["v1"] + 2.0
    ex.update(mouth=lipn("v1", t, "tight" if after else "o:0.2"), wide=1.15 if not after else 1.0,
              brow=(-22, -12) if not after else (-14, 6), look=(1, -1), tears=True, wet=True)
    if after:
        ex["lid"] = 0.3
    R.EX["_f"] = ex
    R.HEAD_TF = f"rotate({-2 + 2*math.sin(d*6) * (t < VN['v1'] + 2):.1f},0,140)"
    scene = B.corridor() + glowe(1320, 330, 900, 700, "#ff5a1a", 0.32 + 0.18 * math.sin(t * 13))
    z = 2.35 + 0.35 * ease(d / 4.5)
    scene += f'<g transform="translate(900,{40 + 1735*z:.0f}) scale({z:.3f})" filter="url(#paint)">{R.raghav25("_f", cups=False)}</g>'
    s = cam(scene, 960, 540, 1.0, sx, sy)
    s += f'<rect width="1920" height="1080" fill="#ff4a1a" opacity="{0.12 + 0.07*math.sin(t*13):.2f}"/>'
    s += glowe(1500, 500, 600, 600, "#ff7a2a", 0.25)          # light from the porthole on his face
    s += B.vignette(0.7)
    s += flash("#ffffff", (t - 15.7) / 0.6) if t > 15.7 else ""
    return s


# ------------------------------------------------------------------ PHOTO: wedding photo, scarred finger, a tear on the glass
def photo(t):
    d = t - 21.7
    s = f'<rect width="1920" height="1080" fill="{R.lg("#5a3a22", "#7a5232", "#2a180c")}"/>'
    for y in range(0, 1080, 90):
        s += R.L_(f"M0,{y+30} C600,{y+10} 1300,{y+50} 1920,{y+20}", "#3a2414", 3, 0.5)
    s += glowe(700, 200, 900, 600, "#ffb860", 0.45)
    # frame
    fx, fy, fw, fh = 560, 150, 800, 620
    s += f'<rect x="{fx-40}" y="{fy-40}" width="{fw+80}" height="{fh+80}" rx="10" fill="{R.lg("#8a5a2a", "#c08a4a", "#4a2a10")}" stroke="#2a1608" stroke-width="6"/>'
    R.DEFS.append(f'<clipPath id="pf"><rect x="{fx}" y="{fy}" width="{fw}" height="{fh}"/></clipPath>')
    ph = f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="{R.rg([(0, "#ffe2b0", 1), (1, "#c88a5a", 1)], 0.5, 0.3, 0.9)}"/>'
    ph += glowe(fx + fw * 0.5, fy + 120, 500, 300, "#ffffff", 0.35)
    R.HEAD_TF = "rotate(6,0,140)"
    R.EX["_pr"] = dict(R.EX["bright"])
    ph += f'<g transform="translate({fx+250},{fy + 40 + 1735*1.25:.0f}) scale(1.25)">{R.raghav25("_pr", cups=False)}</g>'
    R.HEAD_TF = "rotate(-9,0,140)"
    R.EX["_ps"] = dict(R.EX["warm"]); R.EX["_ps"]["mouth"] = "smile"
    ph += f'<g transform="translate({fx+560},{fy + 90 + 1478*1.25:.0f}) scale(1.25)">{R.tara("_ps")}</g>'
    ph += f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#ffcf8a" opacity="0.18"/>'
    ph += f'<text x="{fx+fw-30}" y="{fy+fh-30}" text-anchor="end" font-family="Kalam" font-weight="700" font-size="40" fill="#fff6e0" stroke="#5a3a1a" stroke-width="4" paint-order="stroke">राघव ❤ तारा · 2024</text>'
    s += f'<g clip-path="url(#pf)" filter="url(#paint)">{ph}</g>'
    s += R.L_(f"M{fx+40},{fy+60} L{fx+300},{fy+20}", "#ffffff", 20, 0.12)
    # scarred finger touches Tara's cheek on the glass (1.2 s → hold)
    S = R.R35
    u = ease((d - 1.0) / 1.4)
    hx, hy = lerp(1900, fx + 730, u), lerp(1300, fy + 330, u)
    s += f'<g transform="translate({hx:.0f},{hy:.0f}) rotate(135) scale(2.2)" filter="url(#paint)">'
    s += R.P_(R.limb((0, -10), (4, -120), (8, -260), 60, 70), R.lg(S["skin"], S["skinL"], S["skinS"]), R.OLC, 2.4)
    s += R.scar(4, -120, 0.9)
    s += R.P_(R.limb((8, -230), (10, -300), (12, -400), 96, 100), R.lg(S["sweater"]), R.OLC, 2.4)
    s += R.hand(0, 0, S, 1, sc=1.25) + '</g>'
    # a tear falls on the glass at 4.2 s
    if d > 3.6:
        e = d - 3.6
        if e < 0.6:
            y = lerp(-40, fy + 330, (e / 0.6) ** 2)
            s += f'<ellipse cx="{fx+470}" cy="{y:.0f}" rx="9" ry="14" fill="#d8f3ff" stroke="#8cc8e0" stroke-width="2"/>'
        else:
            r = min(1, (e - 0.6) / 0.4)
            s += f'<ellipse cx="{fx+470}" cy="{fy+335 + 30*r:.0f}" rx="{14+10*r:.0f}" ry="{10+14*r:.0f}" fill="#e8f8ff" opacity="0.55" stroke="#9fd8f0" stroke-width="2"/>'
            s += R.L_(f"M{fx+470},{fy+345} L{fx+472},{fy+345 + 140*r:.0f}", "#e8f8ff", 6, 0.5)
    z = 1.0 + 0.1 * ease(d / 8)
    out = cam(s, fx + fw / 2 + 60, fy + fh / 2, z)
    out += B.vignette(0.6)
    out += black(1 - d / 0.3) if d < 0.3 else ""
    out += black((t - 29.6) / 0.4) if t > 29.6 else ""
    return out


SUBS = [
    ("tj", "(तारा)  \"जाओ… राघव।\""),
    ("v1", "\"तारा!!\""),
    ("v2", "दस साल पहले, इसी रात… मैंने अपनी बीवी को खोया था।|आज रात… मैं उसे वापस लाने जा रहा हूँ।"),
] + [s for s in F.SUBS if s[0] not in ("v1", "v2")]


def subtitle(t):
    for key, txt in SUBS:
        a, d = VN[key], F.DUR[key]
        if key == "v2":
            if a - 0.1 <= t < a + d + 0.3:
                return F.subt(txt.split("|")[0 if t < a + 4.5 else 1])
            continue
        if a - 0.1 <= t < a + d + 0.3:
            parts = txt.split("|")
            k = min(len(parts) - 1, int((t - a) / (d / len(parts))))
            return F.subt(parts[k])
    return ""


def frame(t):
    R.DEFS.clear()
    R.HEAD_TF = ""
    if t < 3.0:
        s = F.shot1(t)
    elif t < 4.6:
        s = F.door_cu(t - 3.0) + (flash("#ffffff", 0) )
    elif t < 11.6:
        s = porthole(t)
    elif t < 16.5:
        s = raghav_cu(t)
    elif t < 21.7:
        s = F.shot2(t - 7.5)
    elif t < 30.0:
        s = photo(t)
    elif t < 43.5:
        s = F.shot3(t - SHIFT)
    elif t < 68.5:
        s = F.shot4(t - SHIFT)
    elif t < 82.5:
        s = F.shot5(t - SHIFT)
    else:
        s = F.shot6(t - SHIFT)
    if t < 91.5:
        s += subtitle(t)
    if t < 0.3:
        s += black(1 - t / 0.3)
    return B.page(s)


if __name__ == "__main__":
    out = HERE / "frames"
    out.mkdir(exist_ok=True)
    n = int(END * FPS)
    only = [int(a) for a in sys.argv[1:]]
    for k in (only or range(n)):
        (out / f"f{k:04d}.html").write_text(frame(k / FPS).replace("../../yt-platform0/fonts/", "../../../yt-platform0/fonts/"))
    print("frames", n)
