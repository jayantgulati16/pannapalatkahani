"""PLATFORM 0 — Jayant 5 Dec: (1) the mirror at night shows the DEMON face (the reveal), Mummy comes in -> normal face,
"रोहन…? सब ठीक है ना, बेटा?" / "हाँ, मम्मी।"; (2) the morning train is full of people (+ chaiwala).
python3 film5.py -> shots2/N1.html, S10a.html, S10b.html + timelineF3.json"""
import json, pathlib
import film4
from film4 import film, film2, film3, rig, rig2, darkness, glow, ROHAN_COLD
from cast import EXPR, rohan as crohan, line, MUMMY

HERE = pathlib.Path(__file__).parent; OUT = HERE / "shots2"
DROP = {"mh1", "rh1", "nh2"}
VO = [(v, t) for v, t in film4.VO if v not in DROP] + [("mh2", 1312.2), ("rh2", 1315.6), ("cw1", 265.6)]
film.VO = VO
film.TEXT.update({"mh2": "मम्मी: रोहन…? <y>सब ठीक है ना</y>, बेटा?", "rh2": "रोहन: हाँ, मम्मी।", "cw1": "<y>चाय… चाय… गरम चाय!</y>"})
LIP = {v: [t, 24, rig.lip_levels(HERE / f"voice/proc/{v}.wav")] for v, t in VO}
PRE = lambda: rig.rig_js() + "const LIP=" + json.dumps(LIP) + ";"

# ======================================================================================= (1) N1: the mirror reveal
EXPR["demon"] = (dict(sc=1.28, blank=True), (-22, -46), "widegrin", ())
DEMON = dict(ROHAN_COLD, skin="#4a4e66", skinS="#33364a", hair="#0b0a10", hairS="#22263a", brow="#0b0a10", stubble=False)
veins = "".join(line(d, 3, "#15121c", 0.8) for d in ("M-60,20 L-44,40 L-50,62", "M58,18 L46,36 L54,60", "M-20,-60 L-8,-40 L-16,-22", "M30,-64 L20,-44 L28,-30"))
demon_head = (f'<g>{crohan("demon", DEMON)}'
              f'<g transform="translate(0,-668)">{veins}'
              + "".join(f'<ellipse cx="{34*s}" cy="-2" rx="40" ry="30" fill="#dfe8ff" opacity="0.35"/>' for s in (-1, 1)) + "</g></g>")
mirror = ('<g transform="translate(980,250)"><rect x="-150" y="0" width="300" height="420" rx="140" fill="#5a3a22" stroke="#15121c" stroke-width="8"/>'
          '<clipPath id="mcl5"><rect x="-130" y="20" width="260" height="380" rx="124"/></clipPath><rect x="-130" y="20" width="260" height="380" rx="124" fill="#1a2238"/>'
          f'<g clip-path="url(#mcl5)"><g id="mnorm" transform="translate(0,781) scale(0.9)">{crohan("cold", ROHAN_COLD)}</g>'
          f'<g id="mdemon" style="display:none" transform="translate(0,781) scale(0.9)">{demon_head}</g>'
          f'<g id="mback" style="display:none" transform="translate(0,781) scale(0.9)" filter="url(#silh)">{crohan("neutral")}</g>'
          '<rect x="-130" y="20" width="260" height="380" fill="#9fb6e0" opacity="0.10"/></g></g>')
rope = '<path d="M150,840 Q230,900 300,880" fill="none" stroke="#8a6a3a" stroke-width="6"/>'
night_cast = (rope + rig2.rig_dog("brn")
              + f'<g id="rsil" filter="url(#silh)"><g transform="translate(980,1040) scale(0.62)">{crohan("neutral")}</g></g>'
              + f'<g id="rturn" style="display:none"><g transform="translate(980,1040) scale(0.62)">{crohan("cold", ROHAN_COLD)}</g></g>'
              + rig2.rig_mummy("mun"))
N1_SVG = (f'<g filter="url(#grade)">{film.home_n}{mirror}{night_cast}</g>'
          + '<g id="ndark">' + darkness([(980, 460, 260, 320), (1500, 650, 300, 380), (1690, 380, 220, 220), (300, 900, 200, 160)], op=0.9) + '</g>'
          + '<g id="mlight"></g><rect id="mredglow" x="830" y="250" width="300" height="420" rx="140" fill="#ff2a3a" opacity="0"/>' + glow(1690, 380, 260, "#7f95c0", 0.25))
N1_JS = """
 dog('brn',{t, x:300, y:1030, s:0.55, face:-1, mood: t<1305.5 ? 'bark' : (t<1311 ? 'growl' : 'whimper')});
 // the mirror: normal -> DEMON (flicker 1306.5-1307.2, holds) -> Mummy's light -> normal ; after she leaves, one grin
 const flick = t>1306.5 && t<1307.2 && (Math.floor(t*14)%2===0);
 let m = 'norm';
 if (t>1306.5 && t<1311.6) m = flick ? 'norm' : 'demon';
 if (t>1315.3) m = 'back';
 if (t>1320.4 && t<1321.4) m = 'demon';
 $('mnorm').style.display = m==='norm'?'':'none'; $('mdemon').style.display = m==='demon'?'':'none'; $('mback').style.display = m==='back'?'':'none';
 $('mredglow').setAttribute('opacity', m==='demon' ? 0.12 + 0.06*Math.sin(t*20) : 0);
 const turned = t>1315.3; $('rsil').style.display = turned?'none':''; $('rturn').style.display = turned?'':'none';
 // Mummy: comes with her phone light, asks, is relieved, leaves
 const inn = clamp((t-1310.8)/1.6), out = clamp((t-1317.2)/2.2);
 const mx = lerp(2100,1500,ease(inn)) + lerp(0,700,ease(out));
 rig('mun',{t, x:mx, y:1020, s:0.6, face: out>0? 1 : -1, pose:blendPose([[0,'idle'],[1311.2,'phone'],[1316.2,'idle']],t),
   walk:(inn>0&&inn<1)||(out>0&&out<1)?(t-1310)*1.3:0, seed:3, lip: lipAt(LIP.mh2,t),
   expr: t<1315.8 ? {brow:'worried', mouth:'frown'} : {brow:'raised', mouth:'smile'}, look:[-5,0], blink:autoBlink(t,0.6)});
 $('mlight').innerHTML = (t>1310.8 && out<1) ? `<ellipse cx="${mx-40}" cy="660" rx="260" ry="320" fill="url(#under)" opacity="${1-out}"/>` : '';
 // camera: wide with Bruno -> slow push into the mirror -> pull back for Mummy -> push in again for the last grin
 let z=1.0, cx=960, cy=560;
 if (t>1305) { const u=ease(clamp((t-1305)/5.5)); z=lerp(1.0,2.1,u); cx=lerp(960,980,u); cy=lerp(560,450,u); }
 if (t>1311.2) { const u=ease(clamp((t-1311.2)/0.8)); z=lerp(2.1,1.15,u); cx=lerp(980,1180,u); cy=lerp(450,560,u); }
 if (t>1319.4) { const u=ease(clamp((t-1319.4)/1.0)); z=lerp(1.15,2.3,u); cx=lerp(1180,980,u); cy=lerp(560,440,u); }
 const sh = (t>1306.5&&t<1307.4)||(t>1320.4&&t<1321.0) ? (noise(t,9)-0.5)*16 : 0;
 camera(z, cx, cy, sh, sh*0.5);"""
N1 = dict(id="N1", t0=1300.0, t1=1324.0, svg=N1_SVG, js=N1_JS, html="", rain=False, vig=0.95, flashmul=0, flick=False, kind="2d")

# ======================================================================================= (2) the morning train, full of people
UNCLE = dict(film.TIWARI, jacket="#e8e2cf", jacketS="#c9c2ad", jacketL="#f4f0e4", tee="#e8e2cf", bag="#e8e2cf", bagS="#c9c2ad",
             jeans="#efece2", jeansS="#cfcabc", shoe="#6b3d2a", shoeStripe="#6b3d2a", hair="#d9d9e0", hairS="#f4f4f8", brow="#c9c9d2")
STUDENT = dict(film.VICKY, hoodie="#c0392b", hoodieS="#962d22", cap="#2f6fb0", capS="#245890", pants="#34466e", pantsS="#263561", accent="#ffd24a", skin="#c68655", skinS="#a2683f")
AUNTY = dict(MUMMY, saree="#7b3fa0", sareeS="#5e2f7c", border="#e2a63a", borderS="#b98022", shawl="#e86a9a", shawlS="#c04a78", skin="#d39a6c", skinS="#ae7b52")
CHAI = dict(film.ROHAN if hasattr(film, "ROHAN") else film3.ROHAN, jacket="#8a5a32", jacketS="#6c4424", jacketL="#a87a52", tee="#efece2", bag="#8a5a32", bagS="#6c4424",
            jeans="#5a5a66", jeansS="#44444e", hair="#1d1b27", stubble=True)
from cast import ROHAN as _R
CHAI = dict(_R, **{k: v for k, v in CHAI.items() if k in ("jacket", "jacketS", "jacketL", "tee", "bag", "bagS", "jeans", "jeansS", "stubble")})
UNCLE_HEAD = ('<path d="M2,46 C16,36 40,36 52,46 C40,54 28,52 26,46 C22,52 12,54 2,46Z" fill="#e6e6ec" stroke="#15121c" stroke-width="3"/>'
              '<circle cx="-12" cy="-2" r="20" fill="none" stroke="#3a2a1a" stroke-width="4"/><circle cx="44" cy="-2" r="24" fill="none" stroke="#3a2a1a" stroke-width="4"/>')
kettle = ('<g id="ket"><rect x="-26" y="-60" width="52" height="66" rx="10" fill="#c0c4cc" stroke="#15121c" stroke-width="5"/>'
          '<path d="M26,-44 C52,-44 52,-10 26,-10" fill="none" stroke="#15121c" stroke-width="7"/><path d="M-26,-40 L-56,-62" stroke="#15121c" stroke-width="8"/>'
          + "".join(f'<path d="M{-10+k*12},-70 C{-16+k*12},-90 {-4+k*12},-104 {-10+k*12},-124" stroke="#fff" stroke-width="4" fill="none" opacity="0.6"/>' for k in range(3)) + '</g>')
PASSENGERS = (rig.rig_person("p_unc", "tiwari", pal=UNCLE, head_extra=UNCLE_HEAD) + rig2.rig_mummy("p_aun", AUNTY, glasses=False)
              + rig.rig_person("p_stu", "vicky", pal=STUDENT) + rig.rig_person("p_kid", "rohan", pal=dict(_R, jacket="#e2a63a", jacketS="#b98022", jacketL="#f2c25a", bag="#e2a63a", bagS="#b98022", stubble=False)))
CREW = rig.rig_person("p_chai", "rohan", pal=CHAI) + kettle
DAY_SVG = PASSENGERS + film3.RT("ro", ROHAN_COLD) + film3.REFL + CREW
DAYJS = film3.DAYJS.replace("window.shotJS = function(t){ const A = window.set3D(t);", """window.shotJS = function(t){ const A = window.set3D(t);
  // passengers (sitting, idle life): far ones first
  function sitAt(n, p3, face, opt){ const p = A.P(p3); const s = p.h/830*1.02*(opt.k||1);
    rig(n, Object.assign({t, x:p.x, y:p.y + 330*s, s, face, pose:blendPose([[0,'sit']],t), seed:opt.seed||1, look:opt.look||[0,0],
      expr:opt.expr||{mouth:'rest'}, blink:autoBlink(t,opt.seed||1), nod:Math.sin(t*0.8+(opt.seed||1))*2}, opt.o||{}));
    document.getElementById(n).setAttribute('opacity', A.tun ? 0 : 1); }
  sitAt('p_unc', [-1.2, 0.45, -0.80], -1, {seed:2.3, expr:{brow:'neutral', eyes:'half', mouth:'rest'}, look:[-3,2], o:{pose: Object.assign(blendPose([[0,'sit']],t), {armN:-70, foreN:-80})}});
  sitAt('p_stu', [-1.25, 0.45, 0.80], 1, {seed:3.1, k:0.95, expr:{mouth: (Math.floor(t*2)%5===0)?'smile':'rest'}, look:[2,3]});
  sitAt('p_aun', [-0.55, 0.45, -0.80], -1, {seed:1.7, expr:{brow:'raised', mouth: (t%4<1.6 && Math.floor(t*6)%2)? 'E':'smile'}, look:[-4,0]});
  sitAt('p_kid', [-0.85, 0.45, -0.55], -1, {seed:4.2, k:0.62, expr:{brow:'raised', eyes:'wide', mouth:'O'}, look:[-6,0]});
  // chaiwala walks along the aisle (foreground), right -> left, calling
  const cw = clamp((t-0.8)/9.0); const pc = A.P([0.75, 0, lerp(-2.6, 2.8, cw)]); const sc = pc.h/830*1.02;
  rig('p_chai',{t, x:pc.x, y:pc.y, s:sc, face:-1, pose:Object.assign(blendPose([[0,'idle']],t), {armN:-40, foreN:-40}), walk:(cw>0&&cw<1)?(t)*1.4:0, seed:5,
    lip: lipAt(LIP.cw1, t + %OFF%), expr:{brow:'raised', mouth:'smile'}, look:[-3,0], blink:autoBlink(t,0.2)});
  document.getElementById('p_chai').setAttribute('opacity', (cw>0&&cw<1&&!A.tun)?1:0);
  document.getElementById('ket').setAttribute('transform', `translate(${pc.x - 150*sc},${pc.y - 300*sc}) scale(${sc*1.6})`);
  document.getElementById('ket').setAttribute('opacity', (cw>0&&cw<1&&!A.tun)?1:0);""")
S10A = dict(id="S10a", t0=264.0, t1=275.0, svg=DAY_SVG, js=DAYJS.replace("%OFF%", "264.0"), kind="3d", build=film3.BUILD_DAY, off=264.0, rain=False, vig=0.5, flashmul=0, flick=False, html="")
S10B = dict(id="S10b", t0=275.0, t1=287.0, svg=DAY_SVG, js=DAYJS.replace("%OFF%", "264.0"), kind="3d", build=film3.BUILD_DAY, off=264.0, rain=False, vig=0.55, flashmul=0, flick=False, html="")

for sh in (N1, S10A, S10B):
    if sh["kind"] == "3d":
        pg = film.page(dict(sh, js="window.shotJS(t);")).replace("url(fonts/", "url(../fonts/")
        pg = pg.replace('<div id="cam">', '<canvas id="gl" style="position:absolute;left:0;top:0"></canvas><div id="cam">', 1)
        dfn = sh["js"].replace("window.shotJS = function(t){", "window.shotJS = function(t){ t = t - %s;" % sh["off"], 1)
        pg = pg.replace("<script>", film2.MODULE.replace("%BUILD%", sh["build"]) + "<script>" + PRE() + dfn, 1)
    else:
        pg = film.page(sh).replace("url(fonts/", "url(../fonts/").replace("<script>", "<script>" + PRE(), 1)
    (OUT / f'{sh["id"]}.html').write_text(pg)

# other pages that show subtitles of moved/dropped lines don't need rebuilding (their own time ranges are unaffected)
SEG = [(0, 107), (1000, 1044), (107, 128), (1100, 1125), (128, 198), (1200, 1220), (198, 287), (1400, 1425), (1300, 1324),
       (305, 341), (1500, 1514), (341, 369)]
def O(td):
    acc = 0.0
    for a, b in SEG:
        if a <= td < b or (td == b and (a, b) == SEG[-1]): return acc + td - a
        acc += b - a
    return None
old = json.load(open(HERE / "timelineF2.json"))["shots"]
shots = []
for s in old:
    s = dict(s, t1=(1324.0 if s["id"] == "N1" else s["t1"])); s["out0"] = O(s["t0"]); shots.append(s)
tot = sum(b - a for a, b in SEG)
tl = dict(segments=SEG, out_total=tot, total=tot, shots=shots, vo=[(v, t, O(t)) for v, t in VO if O(t) is not None],
          lightning=[(l, O(l)) for l in film.LIGHTNING if O(l) is not None])
json.dump(tl, open(HERE / "timelineF3.json", "w"), ensure_ascii=False, indent=1)
print("film", tot, "s ; N1 out0", O(1300.0))
