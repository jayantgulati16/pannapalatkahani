"""PART 2 v2 (Jayant 8 Dec: "thoda realistic lage, apne hatho seh helmet utarna, puri body dekhna, background 3d 2d mix,
jab bhaage toh legs bhagte hue dekhe, thoda feel dalo"). Same voices/timeline as film_p2.py; new full-body rig shots on
3D plates (set3d/sets.js rendered by set3d/render3d.cjs): C1 wake with cups · CR cups fall + run toward camera ·
D1 helmet wide · DH hands lift the helmet off · DD at the locked door · E1 run to Lab-4 and stop. Other shots get 3D plates as backgrounds.
"""
import sys, math, json, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "part1")); sys.path.insert(0, str(HERE))
import real as R
import board as B
import film as F
import board2 as P2
import film_p2 as P
import rig_real as G

FPS = 24
PL = HERE.parent / "set3d" / "plates"
ANC = {k: json.load(open(PL / f"{k}.json")) for k in ("C1", "CR", "D1", "DH", "DD", "E1")}
ease, lerp, cam, flash, black, glowe = F.ease, F.lerp, F.cam, F.flash, F.black, B.glowe
CUR = {"bg": "CBG"}


def plate(pid, t, blur=0):
    files = sorted((PL / pid).glob("f*.jpg"))
    k = round(t * FPS)
    names = [f.name for f in files]
    want = f"f{k:04d}.jpg"
    name = want if want in names else (names[0] if k * 1 < int(names[0][1:5]) else names[-1])
    f = f' {B.blurf(blur)}' if blur else ""
    return f'<image href="../../set3d/plates/{pid}/{name}" x="0" y="0" width="1920" height="1080" preserveAspectRatio="none"{f}/>'


def anchor(pid, t):
    d = ANC[pid]
    k = round(t * FPS)
    ks = sorted(map(int, d))
    k = min(max(k, ks[0]), ks[-1])
    return d[str(k)]["ch"]


def tint(kind):
    i = R.uid("tn")
    if kind == "bas":   # warm, a little darker in the basement
        m = "0.82 0 0 0 0.02  0 0.74 0 0 0.01  0 0 0.66 0 0  0 0 0 1 0"
    else:               # cool fluorescent corridor
        m = "0.96 0 0 0 0  0 0.98 0 0 0  0 0 1.02 0 0.01  0 0 0 1 0"
    R.DEFS.append(f'<filter id="{i}"><feColorMatrix type="matrix" values="{m}"/></filter>')
    return f'filter="url(#{i})"'


def put_rig(svg, a, kind="cor", extra=1.0):
    sc = a["h"] / 1700 * extra
    return f'<g {tint(kind)}><g transform="translate({a["x"]:.1f},{a["y"]:.1f}) scale({sc:.4f})" filter="url(#paint)">{svg}</g></g>'


# backgrounds of the old close-ups -> blurred 3D plates
P2.corridor_warm = lambda: plate(CUR["bg"], 0, 3) + glowe(960, 300, 900, 500, "#ffcf8a", 0.12)
B.basement = lambda snow_t=0.0, bulb=True: plate("DBG", 0, 3)


# ------------------------------------------------------------------ C
def shotC(t):
    CUR["bg"] = "CBG"
    if t < 21.3:   # C1: wide, full body, cups in hand, eyes open
        d = t - 19.5
        ex = dict(R.EX["neutral"])
        ex["lid"] = max(0.12, 1 - ease((d - 0.3) / 0.7))
        ex["look"] = (2 * math.sin(d * 2), 0)
        R.EX["_c"] = ex
        R.HEAD_TF = f"rotate({2*math.sin(d*1.1):.2f},0,140)"
        a = anchor("C1", t)
        pose = dict(wl=(150, -976), wr=(-150, -976), cups=True, sway=4 * math.sin(d * 1.3), bob=3 * math.sin(d * 2.2))
        s = plate("C1", t) + put_rig(G.raghav("25", "_c", pose), a)
        s += B.hud("19 DEC 2025 • 10:05 PM"[: int(max(0, d - 0.3) * 30)], col="#ffd24a")
        s += B.vignette(0.45)
        s += flash("#fff6e0", 1 - d / 0.7) if d < 0.7 else ""
        return s
    if t < 31.0:
        return P.shotC(t)
    # CR: cups fall, he runs toward the camera
    e = t - 31.0
    a = anchor("CR", t)
    sc = a["h"] / 1700
    if e < 0.8:
        R.EX["_c"] = dict(R.EX["panic"]); R.EX["_c"].pop("sweat", None); R.EX["_c"]["look"] = (0, -1)
        pose = dict(wl=(lerp(150, 200, ease(e / 0.3)), lerp(-976, -900, ease(e / 0.3))), wr=(lerp(-150, -200, ease(e / 0.3)), lerp(-976, -900, ease(e / 0.3))))
    else:
        R.EX["_c"] = dict(R.EX["panic"]); R.EX["_c"].pop("sweat", None); R.EX["_c"].update(look=(0, 0), mouth="o:0.4")
        ph = (t - 31.8) * 1.75
        pose = G.run_pose(ph, min(1, (t - 31.8) / 0.25))
    R.HEAD_TF = f"rotate({3*math.sin((t-31)*11)*(e>0.8):.1f},0,140)"
    s = plate("CR", t) + put_rig(G.raghav("25", "_c", pose), a)
    if e < 0.75:   # the two cups fall from his hands
        for sd in (-1, 1):
            wx, wy = 150 * sd, -976
            hx = a["x"] + 0.88 * wx * sc
            hy = a["y"] + (wy + 40) * sc + 0.5 * 2600 * (sc / 0.2) * 0.2 * e ** 2
            s += f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({sd*(20+160*min(1,e/0.6)):.0f}) scale({sc:.3f})">{R.cup(0, 0)}</g>'
    else:
        for cxp in (a["x"] - 140 * sc, a["x"] + 140 * sc):
            pass
    if t > 32.9:
        s = f'<g {B.blurf(16*ease((t-32.9)/0.6))}>{s}</g>'
    s += B.vignette(0.45)
    s += black((t - 33.5) / 0.5) if t > 33.5 else ""
    return s


# ------------------------------------------------------------------ D
def shotD(t):
    if t < 37.0:   # D1: wide, standing at the console in the helmet, eyes closed, cyan light
        d = t - 34.0
        ex = dict(R.EX["neutral"]); ex["lid"] = 1.0
        R.EX["_d"] = ex
        R.HEAD_TF = f"rotate({1.5*math.sin(d*0.8):.2f},0,140)"
        a = anchor("D1", t)
        s = plate("D1", t) + put_rig(G.raghav("35", "_d", dict(bob=2 * math.sin(d * 1.8)), helmet={"y": 0}), a, "bas")
        s += glowe(a["x"], a["y"] - a["h"] * 0.92, 260, 260, "#5ff3ff", 0.25)
        s += B.hud("SHIMLA • 2035", col="#ffd24a")
        s += B.vignette(0.55)
        s += black(1 - d / 0.6) if d < 0.6 else ""
        return s
    if t < 40.2:
        return P.shotD(t)
    if t < 42.6:   # DH: his own hands lift the helmet off and put it down
        e = t - 40.2
        u1 = ease(e / 0.45); u2 = ease((e - 0.45) / 0.8); u3 = ease((e - 1.25) / 0.65); u4 = ease((e - 1.9) / 0.45)
        hy = 430 * u2 - 300 * u3
        hx = 760 * u3
        grip = lambda sd: ((188 * sd + hx / 0.88), -1600 - hy)
        hang = lambda sd: (232 * sd, -830)
        def wrist(sd):
            g0 = hang(sd)
            if e < 0.45:
                g1 = grip(sd); return (lerp(g0[0], g1[0], u1), lerp(g0[1], g1[1], u1))
            if e < 1.9:
                return grip(sd)
            g1 = grip(sd); return (lerp(g1[0], g0[0], u4), lerp(g1[1], g0[1], u4))
        ex = dict(R.EX["panic"]); ex.pop("sweat", None); ex.update(look=(-4 + 8 * math.sin(t * 2.5), -1 if e < 1.2 else 1))
        R.EX["_d"] = ex
        R.HEAD_TF = f"rotate({-2 + 3*math.sin(t*4):.1f},0,140)"
        pose = dict(wl=wrist(1), wr=wrist(-1), bob=-6 * u2 + 10 * math.sin(t * 8) * u4, lean=0)
        hel = {"y": hy, "x": hx} if e < 2.05 else None
        a = anchor("DH", t)
        s = plate("DH", t) + put_rig(G.raghav("35", "_d", pose, helmet=hel), a, "bas")
        sx, sy = F.shake(t, 40.2, 6, 3)
        s = cam(s, 960, 540, 1.0, sx, sy)
        s += B.vignette(0.55)
        return s
    if t < 52.0:
        return P.shotD(t)
    # DD: at the locked door, countdown on the keypad, "तारा को क्या हुआ?!"
    e = t - 52.0
    ex = dict(R.EX["panic"]); ex.update(mouth=P.lip("y2", t, "o:0.2"), look=(-3, 0), wide=1.15)
    R.EX["_z"] = ex
    R.HEAD_TF = f"rotate({3*math.sin(t*7)*(t>53.2):.1f},0,140)"
    sh = 6 * math.sin(t * 30) * (t > 53.2)
    pose = dict(wl=(205, -905 + sh), wr=(-205, -905 - sh), fist=True, edown=True, bob=4 * math.sin(t * 9))
    a = anchor("DD", t)
    s = plate("DD", t) + put_rig(G.raghav("35", "_z", pose), a, "bas")
    z = 1.0 + 1.1 * ease((t - 52.6) / 1.2)
    hx, hy = a["x"], a["y"] - a["h"] * 0.83
    sx, sy = F.shake(t, 53.2, 10, 3)
    s = cam(s, lerp(960, hx, ease((t - 52.6) / 1.2)), lerp(540, hy, ease((t - 52.6) / 1.2)), z, sx, sy)
    s += B.vignette(0.6)
    s += black((t - 55.5) / 0.5) if t > 55.5 else ""
    return s


# ------------------------------------------------------------------ E
def shotE(t):
    if t >= 60.0:
        CUR["bg"] = "EBG"
        return P.shotE(t)
    e = t - 56.0
    a = anchor("E1", t)
    stop = ease((t - 58.6) / 0.6)
    ex = dict(R.EX["panic"]); ex.pop("sweat", None)
    ex.update(look=(0, -1), mouth="o:0.5" if stop > 0.5 else "o:0.4", wide=1.05)
    if stop > 0.5:
        ex["sweat"] = True
    R.EX["_e"] = ex
    R.HEAD_TF = f"rotate({2*math.sin(t*10)*(1-stop):.1f},0,140)"
    ph = e * 1.75
    pose = G.run_pose(ph, 1 - stop)
    if stop > 0:
        pant = 10 * math.sin(t * 9) * stop
        for k in ("wl", "wr"):
            hx, hy = pose[k]
            sd = 1 if k == "wl" else -1
            pose[k] = (lerp(hx, 232 * sd, stop), lerp(hy, -830, stop))
        pose["bob"] = pose.get("bob", 0) * (1 - stop) + pant
        pose["fist"] = stop < 0.5
    s = plate("E1", t) + put_rig(G.raghav("25", "_e", pose), a)
    s += B.hud("10:06 PM", col="#ffd24a")
    s += B.vignette(0.5)
    s += black(1 - e / 0.4) if e < 0.4 else ""
    s += black((t - 59.75) / 0.25) if t > 59.75 else ""
    return s


def frame(t):
    R.DEFS.clear(); R.HEAD_TF = ""
    if t < 12.5:
        s = P.shotA(t)
    elif t < 19.5:
        s = P.shotB(t)
    elif t < 34.0:
        s = shotC(t)
    elif t < 56.0:
        s = shotD(t)
    elif t < 73.0:
        s = shotE(t)
    else:
        s = P.title(t)
    s += P.subtitle(t)
    return B.page(s)


if __name__ == "__main__":
    out = HERE / "frames"
    out.mkdir(exist_ok=True)
    n = int(P.END * FPS)
    only = [int(a) for a in sys.argv[1:]]
    for k in (only or range(n)):
        (out / f"f{k:04d}.html").write_text(frame(k / FPS).replace("../../yt-platform0/fonts/", "../../../yt-platform0/fonts/"))
    print("frames", n)
