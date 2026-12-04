"""PLATFORM 0 — workprint v2, FIRST HALF (design 0 → 171 + extras 1000–1044, 1100–1122): rigged acting + 2D/3D train scenes.
Reuses film.py (sets, lighting, subtitles, page template) and replaces the "sticker" shots with rig shots.
python3 film2.py -> shots2/*.html + timeline2.json ; render with render4.cjs (http :8123)"""
import json, re, pathlib
import film, rig
ORIG_VO, ORIG_CARDS = list(film.VO), list(film.CARDS)
import trainshots
from film import plat_bg, cu_bg, darkness, eyes, glow, sets, horror, nakalchi, SHOTS as OLD
from cast import VICKY_FAKE, cap_tt, line

HERE = pathlib.Path(__file__).parent
OUT = HERE / "shots2"; OUT.mkdir(exist_ok=True)

# ---- timeline changes: the train scene now follows the 3D test timing
VO = [(v, {"n3a": 38.5, "v1": 52.8, "n3b": 56.6}.get(v, t)) for v, t in ORIG_VO]
film.VO = VO
film.CARDS = [c for c in ORIG_CARDS if not (38 < c[0] < 45)] + [(38.6, 42.6, "01:12 AM · दिल्ली → देहरादून", "#7ed957")]
film.LIGHTNING = [22.0, 92.0, 143.0, 213.0, 1009.0, 1022.5]
film.TOTAL = 369.0
LIP = {v: [t, 24, rig.lip_levels(HERE / f"voice/proc/{v}.wav")] for v, t in VO}

KEEP = {"B", "D", "S4a", "S4b", "S4c", "F1", "F3", "S5a"}
SHOTS = [s for s in OLD if s["id"] in KEEP]
def shot(sid, t0, t1, svg, js, html="", rain=True, vig=0.92, flashmul=1.0, flick=False, kind="2d", build=None, off=0.0, lip=None):
    SHOTS.append(dict(id=sid, t0=t0, t1=t1, svg=svg, js=js, html=html, rain=rain, vig=vig, flashmul=flashmul, flick=flick,
                      kind=kind, build=build, off=off, lip=lip))

def R(n, kind="rohan", **k): return rig.rig_person(n, kind, **k)
NAK_SWAY = "if($('nk')) $('nk').setAttribute('transform',`translate(1500,792) rotate(${Math.sin(t*0.7)*1.5} 0 -400) scale(0.52)`);"
def nak_g(): return f'<g id="nk" transform="translate(1500,792) scale(0.52)">{nakalchi()}</g>'

# ================================================================ A: hook wide — Rohan alone, staring at the notice; glances back
shot("A", 0.0, 9.2, plat_bg(extra=horror.cast_shadow(820, 800, 280, 120, -260, 0.6) + R("ro") + nak_g(),
                            holes=[(1060, 260, 560, 520), (836, 560, 220, 300), (1845, 340, 90, 90), (560, 300, 110, 110)],
                            after=glow(836, 520, 170, "#a8d4ff", 0.30) + eyes(1500, 445, 0.7)),
     """const u=ease(clamp(lt/9.2)); camera(lerp(1,1.75,u), lerp(960,1060,u), lerp(540,500,u));
 const back = t>4.0 && t<5.6;
 rig('ro',{t, x:820, y:800, s:0.62, face: back?-1:1, pose:blendPose([[0,'worried'],[4.0,'recoil'],[5.6,'worried']],t),
   expr:{brow:'worried', eyes: back?'wide':'open', mouth: back?'O':'frown', sweat:true}, look:[5,-2], blink:autoBlink(t,0.3), nod: Math.sin(t*1.1)*1.5});
 """ + NAK_SWAY, flick=True)

# ================================================================ C: CU, heartbeat, lightning shows the Nakalchi right behind him
def cu(n="ro", kind="rohan", x=780, y=1880, s=2.1, nak=False, extra_after="", **k):
    g = cu_bg() + '<rect id="flashC" width="1920" height="1080" fill="#eef4ff" opacity="0"/>'
    if nak: g += f'<g id="nak" opacity="0"><g transform="translate(1380,1180) scale(1.05)">{nakalchi()}</g></g>'
    g += f'<g id="cuwrap">{R(n, kind, **k)}</g>' + f'<ellipse cx="{x}" cy="1080" rx="520" ry="320" fill="url(#under)"/>' + extra_after
    g += f'<g id="darkC">{darkness([(x, 520, 560, 620)], op=0.80)}</g>'
    return g
CU_FLASH = "$('flashC').setAttribute('opacity', fl>0?0.95:0); $('darkC').setAttribute('opacity', fl>0?0.15:1); if($('nak')) $('nak').setAttribute('opacity', fl>0?1:0);"
shot("C", 14.8, 30.6, cu(nak=True), """const u=clamp(lt/15.8); const beat=1+0.006*Math.max(0,Math.sin(t*Math.PI*2*1.6));
 const sh = t>22.0&&t<23.0 ? (noise(t,1)-0.5)*24 : (noise(t,2)-0.5)*2;
 camera(lerp(1.0,1.22,ease(u))*beat, lerp(960,820,u), lerp(540,500,u), sh, sh*0.6);
 const after = t>22.0;
 rig('ro',{t, x:780, y:1880, s:2.1, face:1, pose:blendPose([[0,'worried'],[22.0,'recoil'],[24.0,'worried']],t),
   expr:{brow:'worried', eyes: after?'wide':'open', mouth: after?'O':'frown', sweat:true},
   look: t<21.6? [3+Math.sin(t*0.8)*2,0] : (t<23? [9,0] : [-6,1]), blink: !after && (blinkAt(t,[17.2,19.6]) || autoBlink(t,0.9)),
   nod: (noise(t,7)-0.5)*1.2});
 """ + CU_FLASH, flashmul=0.25)

# ================================================================ TI / TE: the 3D sleeper coach + stepping down onto Platform 0
LIPL = {v: [t, 24, rig.lip_levels(HERE / f"voice/proc/{v}.wav")] for v, t in trainshots.CUES}
shot("TI", 38.0, 55.5, trainshots.cast if hasattr(trainshots, "cast") else "", trainshots.JS_TI, kind="3d", build=trainshots.BUILD_TI, off=38.0, lip=LIPL, rain=True, vig=0.85, flashmul=0)
shot("TE", 55.5, 70.0, trainshots.cast if hasattr(trainshots, "cast") else "", trainshots.JS_TE, kind="3d", build=trainshots.BUILD_TE, off=38.0, lip=LIPL, rain=True, vig=0.85, flashmul=0)

# ================================================================ F2: 1987, Tiwari writes the rules by lantern light
TW_HEAD = ('<g transform="translate(0,4)">' + cap_tt() + '</g>'
           + '<path d="M2,46 C16,36 40,36 52,46 C40,54 28,52 26,46 C22,52 12,54 2,46Z" fill="#c9c9d2" stroke="#15121c" stroke-width="3"/>'
           + '<circle cx="-12" cy="-2" r="20" fill="none" stroke="#3a2a1a" stroke-width="4"/><circle cx="44" cy="-2" r="24" fill="none" stroke="#3a2a1a" stroke-width="4"/>'
           + line("M8,-4 C14,-8 18,-8 20,-4", 4, "#3a2a1a"))
f2 = film.SHOTS[[s["id"] for s in film.SHOTS].index("F2")]["svg"]
f2 = f2.replace('<g filter="url(#sepia)">', '<g filter="url(#sepia)">', 1)
tw_rig = R("tw", "tiwari", pal=film.TIWARI, head_extra=TW_HEAD)
f2 = f2.replace('<g id="tw"', '<g id="tw_old" style="display:none"', 1)
f2 = f2.replace('<g transform="translate(980,700) rotate(-4)">', tw_rig + '<g transform="translate(980,700) rotate(-4)">', 1) if '<g transform="translate(980,700) rotate(-4)">' in f2 else f2 + tw_rig
shot("F2", 1016.0, 1034.0, f2, """const w=clamp((t-1017.0)/14); $('wrect').setAttribute('width', w*500);
 const px = 1010-240 + (w*4%1)*480, py = 590-50 + Math.floor(w*4)*42; $('pen').setAttribute('transform',`translate(${px+Math.sin(t*20)*4},${py})`);
 $('lan').setAttribute('transform',`translate(1380,640) rotate(${Math.sin(t*1.3)*2})`);
 const P = blendPose([[0,'sit']],t); P.armN = -62 + Math.sin(t*6)*6; P.foreN = -64 + Math.sin(t*9)*8; P.neck = 14; P.lean = 8;
 rig('tw',{t, x:520, y:1180, s:1.0, face:1, pose:P, lip: lipAt(LIP.tw1,t), expr:{brow:'worried', mouth:'frown'}, look:[6,4], blink:autoBlink(t,0.8)});
 camera(lerp(1.0,1.18,clamp(lt/18)), lerp(960,900,clamp(lt/18)), 560);""", rain=True)

# ================================================================ S5b: Vicky vlogs (v2) — rig acting
def plat_two(vx=1000, rx=640, ring=True, fake=False, extra=""):
    cast = R("ro") + (R("vf", "vicky", pal=VICKY_FAKE, light=False) if fake else R("vi", "vicky")) + nak_g() + extra
    return plat_bg(extra=cast, holes=[(1060, 260, 560, 520), (820, 560, 520, 420), (1400, 600, 380, 380), (1845, 340, 90, 90)],
                   after=eyes(1500, 445, 0.7))
shot("S5b", 120.0, 128.0, plat_two(), """rig('vi',{t, x:1000, y:800, s:0.62, face:-1, pose:blendPose([[0,'vlog'],[121.6,'laugh'],[123.2,'gesture'],[124.8,'vlog']],t), seed:1,
   hop:(t>121.6&&t<123.2)? -Math.abs(Math.sin(t*9))*8 : 0, nod:Math.sin(t*6)*3, lip:lipAt(LIP.v2,t), expr:{mouth:'grin', brow:'raised'}, look:[-3,0], blink:autoBlink(t,0.4)});
 rig('ro',{t, x:600, y:800, s:0.62, face:1, pose:blendPose([[0,'worried']],t), nod:(t>123&&t<124.2)? Math.sin((t-123)*16)*5:0,
   expr:{brow:'worried', mouth:'frown'}, look:[5,-1], blink:autoBlink(t,1.7)});
 camera(lerp(1.42,1.5,clamp(lt/8)), 820, 520);""" + NAK_SWAY, flick=True)

# ================================================================ S6a: the fog calls, Rohan shouts, Vicky walks into the fog (lightning)
shot("S6a", 128.0, 146.0, plat_two(), """const back = t>129.6;
 const wk = clamp((t-138.0)/5.0);
 rig('vi',{t, x: t>138? lerp(1000,1460,wk):1000, y:800, s:lerp(0.62,0.5,wk), face: back?1:-1,
   pose:blendPose([[0,'vlog'],[129.6,'listen'],[136.8,'gesture'],[137.8,'vlog']],t), walk: (t>138&&t<143)? (t-138)*1.7:0, seed:1,
   lip:lipAt(LIP.v3,t), expr: t<129.3? {mouth:'grin',brow:'raised'} : {mouth:'frown',brow:'worried',sweat:t>131}, look: back?[5,0]:[-3,0], blink:autoBlink(t,0.4)});
 $('vi').setAttribute('opacity', t<143.0 ? 1 - clamp((t-141.5)/1.5)*0.7 : 0);
 const rx = t<134.4 ? 600 : lerp(600,690,ease(clamp((t-134.4)/0.6)));
 rig('ro',{t, x:rx, y:800, s:0.62, face:1, pose:blendPose([[0,'worried'],[129.1,'recoil'],[131.6,'worried'],[134.4,'reach'],[137.0,'worried'],[143.2,'recoil']],t),
   walk:(t>134.4&&t<135)?(t-134.4)*1.6:0, seed:2.2, lip:lipAt(LIP.r1,t),
   expr: t<129? {brow:'worried',mouth:'frown'} : {brow:'worried',eyes:'wide',mouth: t>134.4&&t<137? 'scream':'O',sweat:true}, look:[6,0], blink:false});
 camera(t<137? lerp(1.42,1.5,clamp(lt/9)) : lerp(1.5,1.3,clamp((t-137)/6)), t<137? 860 : lerp(860,1150,ease(clamp((t-137)/5))), 520);""" + NAK_SWAY, flick=True)

# ================================================================ S6c: "Vicky" comes back — ring light off, too-wide grin that never moves
shot("S6c", 146.0, 152.0, plat_two(fake=True), """const wk=clamp((t-146.0)/5.6);
 rig('vf',{t, x:lerp(1500,820,wk), y:800, s:0.62, face:-1, pose:blendPose([[0,'idle']],t), walk:(t-146)*1.5, seed:3,
   expr:{mouth:'wide', brow:'neutral', eyes:'wide', dead:true}, look:[-1,0], blink:false});
 rig('ro',{t, x: t<148.6? 600 : lerp(600,520,clamp((t-148.6)/0.8)), y:800, s:0.62, face:1, pose:blendPose([[0,'recoil'],[149.5,'mouth']],t),
   walk:(t>148.6&&t<149.4)?(t-148.6)*1.5:0, expr:{brow:'worried',eyes:'wide',mouth:'O',sweat:true}, look:[6,0], blink:false});
 camera(1.3, lerp(1250,860,wk), 520);""" + NAK_SWAY, flick=True)

# ================================================================ S6d: his phone, still recording: the real Vicky screams on the bench
phone = film.SHOTS[[s["id"] for s in film.SHOTS].index("S6d")]["svg"]
phone = re.sub(r'<g id="vrec" transform="translate\(40,360\) scale\(0.6\)">.*?</g>(?=<rect x="-276" y="200")', '<g id="vrwrap">' + R("vr", "vicky", light=False) + '</g>', phone, count=1, flags=re.S)
shot("S6d", 152.0, 158.0, phone, """camera(lerp(1.0,1.35,ease(clamp(lt/6))), 990, lerp(560,600,clamp(lt/6)));
 const sh=(noise(t,8)-0.5)*6; const sc = Math.floor(t*6)%2;
 rig('vr',{t, x:40+sh, y:360+sh, s:0.6, face:1, pose:blendPose([[0,'reach']],t), seed:4,
   lip: lipAt(LIP.v5,t) ? (sc?'scream':'O') : 'scream', expr:{brow:'worried', eyes:'wide', sweat:true}, look:[4,2], blink:false});""")

# ================================================================ S6e: CU Rohan — "वो विकी नहीं था"
shot("S6e", 158.0, 171.0, cu(), """camera(lerp(1.0,1.18,ease(clamp(lt/13))), 820, 520);
 rig('ro',{t, x:780, y:1880, s:2.1, face:1, pose:blendPose([[0,'mouth'],[161,'worried']],t),
   expr:{brow:'worried', eyes: t<163?'wide':'open', mouth:'frown', sweat:true}, look:[ -4+Math.sin(t*0.6)*3, 1], blink:blinkAt(t,[161.3,166.8])||autoBlink(t,2.1),
   nod:(noise(t,4)-0.5)*1.5});""" + CU_FLASH, flashmul=0.25)

# ================================================================ V1: LIVE — Vicky in his own selfie stream, something closes in behind
live = film.SHOTS[[s["id"] for s in film.SHOTS].index("V1")]
lsvg = re.sub(r'\+?<g transform="translate\(-20,980\) scale\(1.5\)">.*?</g>(?=<rect x="-280" y="-500")', '', live["svg"], count=1, flags=re.S)
lsvg = lsvg.replace('<rect x="-280" y="-500" width="560" height="1000" fill="#fffbe0" opacity="0.06"/>', R("vl", "vicky") + '<rect x="-280" y="-500" width="560" height="1000" fill="#fffbe0" opacity="0.06"/>', 1)
shot("V1", 1100.0, 1125.0, lsvg, live["js"].replace("camera(", """rig('vl',{t, x:-20, y:980, s:1.5, face:-1, pose:blendPose([[0,'gesture'],[1107,'laugh'],[1109,'gesture'],[1112.4,'vlog'],[1118.2,'listen']],t), seed:1,
   hop:(t>1107&&t<1109)? -Math.abs(Math.sin(t*9))*10:0, nod:Math.sin(t*5)*3, lip: lipAt(LIP.v6,t)||lipAt(LIP.v7,t),
   expr: t<1112.4? {mouth:'grin',brow:'raised'} : {mouth:'frown',brow:'worried',eyes: t>1118.2?'wide':'open',sweat:true}, look: (t>1114.2&&t<1115.4)||(t>1120.8)? [8,0] : [-2,0], blink:autoBlink(t,0.5)});
 camera(""", 1), html=live["html"], rain=False)

# ------------------------------------------------------------------------------------------------ build pages
SEG1 = [(0, 107), (1000, 1044), (107, 128), (1100, 1125), (128, 171)]
def out_time(td):
    acc = 0.0
    for a, b in SEG1:
        if a <= td < b or td == b == SEG1[-1][1]: return acc + td - a
        acc += b - a
    return None

MODULE = trainshots.MODULE
for sh in SHOTS:
    lip = sh.get("lip") or LIP
    pre = rig.rig_js() + "const LIP=" + json.dumps(lip) + ";"
    if sh.get("kind") == "3d":
        pg = film.page(dict(sh, js="window.shotJS(t);")).replace("url(fonts/", "url(../fonts/")
        pg = pg.replace('<div id="cam">', '<canvas id="gl" style="position:absolute;left:0;top:0"></canvas><div id="cam">', 1)
        d = sh["js"].replace("window.shotJS = function(t){", "window.shotJS = function(t){ t = t - %s;" % sh["off"])
        pg = pg.replace("<script>", MODULE.replace("%BUILD%", sh["build"].replace("window.set3D = function(t){", "window.set3D = function(t){")) + "<script>" + pre + d, 1)
    else:
        pg = film.page(sh).replace("url(fonts/", "url(../fonts/")
        pg = pg.replace("<script>", "<script>" + pre, 1)
    (OUT / f'{sh["id"]}.html').write_text(pg)
tl = dict(segments=SEG1, out_total=sum(b - a for a, b in SEG1),
          shots=[dict(id=s["id"], t0=s["t0"], t1=s["t1"], out0=out_time(s["t0"]), kind=s.get("kind", "2d")) for s in SHOTS])
json.dump(tl, open(HERE / "timeline2.json", "w"), indent=1)
print(len(SHOTS), "shots", tl["out_total"], "s")
