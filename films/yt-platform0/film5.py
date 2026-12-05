"""PLATFORM 0 — Jayant 5 Dec: (1) at night the mirror shows the DEMON face (the reveal); Mummy comes, the mirror is normal again,
"रोहन…? इतनी रात को अंधेरे में… सब ठीक है न, बेटा?" — "हाँ, मम्मी।"; (2) the morning train is full of passengers (+ chaiwala voice).
python3 film5.py -> shots2/N1.html, S10a.html, S10b.html + timelineF3.json   (film5_old_attempt.py = an earlier, unrun draft)"""
import json, pathlib
import film4
from film4 import film, film2, film3, rig, rig2, darkness, glow, RT
from cast import ROHAN, ROHAN_COLD, NISHA, line, rohan as rohan_static

HERE = pathlib.Path(__file__).parent; OUT = HERE / "shots2"
VO = [(v, t) for v, t in film4.VO if v not in ("mh1", "rh1")]
VO = [(v, 1322.6 if v == "nh2" else t) for v, t in VO] + [("m6", 1313.8), ("r3", 1321.0), ("cw1", 271.0)]
film.VO = VO
film.TEXT.update({"m6": "मम्मी: रोहन…? इतनी रात को अंधेरे में… <y>सब ठीक है न, बेटा?</y>", "r3": "रोहन: हाँ, मम्मी।",
                  "cw1": "<y>चाय… चाय… गरम चाय!</y>"})
LIP = {v: [t, 24, rig.lip_levels(HERE / f"voice/proc/{v}.wav")] for v, t in VO}
SHOTS = []

# ===================================================================================== N1: the mirror shows what he really is
DEMON = dict(ROHAN, skin="#7d8f7a", skinS="#5a6a58", iris="#050505", hair="#0b0a10", hairS="#22242e", brow="#0b0a10", stubble=False)
DEMON_EXTRA = ("".join(f'<circle cx="{x}" cy="-2" r="{r}" fill="#ff2a2a"/><circle cx="{x}" cy="-2" r="{r*3}" fill="#ff2a2a" opacity="0.25"/>' for x, r in ((-12, 4), (44, 5)))
               + line("M-60,10 L-48,30 L-56,46", 2.5, "#2a3a2a") + line("M70,6 L60,24 L68,40", 2.5, "#2a3a2a")
               + line("M-40,-60 L-30,-40 L-38,-24", 2.5, "#2a3a2a") + line("M0,-70 L6,-52", 2.5, "#2a3a2a"))
mirror = ('<g transform="translate(980,250)"><rect x="-150" y="0" width="300" height="420" rx="140" fill="#5a3a22" stroke="#15121c" stroke-width="8"/>'
          '<clipPath id="mcl3"><rect x="-130" y="20" width="260" height="380" rx="124"/></clipPath><rect x="-130" y="20" width="260" height="380" rx="124" fill="#1a2238"/>'
          '<g clip-path="url(#mcl3)">'
          + rig.rig_person("rmN", "rohan", pal=ROHAN_COLD)
          + '<g id="rmDw" style="display:none">' + rig.rig_person("rmD", "rohan", pal=DEMON, head_extra=DEMON_EXTRA) + '<rect x="-130" y="20" width="260" height="380" fill="#ff2a2a" opacity="0.10"/></g>'
          + f'<g id="mback" style="display:none" transform="translate(0,781) scale(0.9)" filter="url(#silh)">{rohan_static("neutral")}</g>'
          + '<rect x="-130" y="20" width="260" height="380" fill="#9fb6e0" opacity="0.10"/></g></g>')
night = (f'<g filter="url(#grade)">{film.home_n}{mirror}'
         + rig2.rig_dog("brn")
         + f'<g id="rsil" filter="url(#silh)"><g transform="translate(980,1040) scale(0.62)">{rohan_static("neutral")}</g></g>'
         + '<g id="rturn" style="display:none">' + RT("ro", ROHAN_COLD) + '</g>'
         + rig2.rig_mummy("mun") + '</g>'
         + '<g id="ndark">' + darkness([(980, 460, 300, 360), (1500, 650, 280, 360), (1690, 380, 220, 220), (330, 900, 220, 180)], op=0.9) + '</g>'
         + '<g id="mlight"></g>' + glow(1690, 380, 260, "#7f95c0", 0.25) + '<ellipse id="mred" cx="980" cy="440" rx="260" ry="300" fill="#ff2a2a" opacity="0"/>')
N1_JS = """
 // Bruno barks at the mirror; the reflection becomes the demon; Mummy's light makes it normal again
 dog('brn',{t, x:330, y:1040, s:0.62, face:-1, mood: t<1305 ? 'bark' : (t<1313 ? 'growl' : 'whimper'), lunge: t<1305 ? Math.max(0,Math.sin(t*6))*0.5 : 0});
 const flick = t>1306.6 && t<1307.6 && (Math.floor(t*14)%2===0);
 const demon = (t>=1307.6 && t<1313.4) || flick;
 $('rmDw').style.display = demon ? '' : 'none';
 const turned = t>1320.4, late = t>1321.8;
 $('rsil').style.display = turned ? 'none' : ''; $('rturn').style.display = turned ? '' : 'none';
 document.getElementById('rmN').style.display = (late || demon) ? 'none' : ''; $('mback').style.display = late ? '' : 'none';
 const grin = clamp((t-1307.6)/3.0);
 rig('rmN',{t, x:0, y:781, s:0.9, face:-1, pose:blendPose([[0,'idle']],t), seed:7, expr:{brow:'neutral', eyes:'open', mouth:'rest'}, look:[0,0], blink:autoBlink(t,0.4)});
 rig('rmD',{t, x:0, y:781 - grin*30, s:0.9 + grin*0.12, face:-1, pose:blendPose([[0,'idle']],t), seed:8, nod: Math.sin(t*2)*3 - grin*6,
   expr:{brow:'angry', eyes:'wide', mouth: grin>0.3 ? 'wide' : 'smile', dead:true}, look:[0,0], blink:false});
 $('mred').setAttribute('opacity', demon ? 0.18 + 0.06*Math.sin(t*9) : 0);
 rig('ro',{t, x:980, y:1040, s:0.62, face:1, pose:blendPose([[0,'idle']],t), seed:2, lip:lipAt(LIP.r3,t),
   expr:{brow:'neutral', eyes:'half', mouth:'smile', dead:true}, look:[5,0], blink:autoBlink(t,0.6)});
 const mi = clamp((t-1312.6)/2.4); const mx = lerp(2100,1500,ease(mi));
 rig('mun',{t, x:mx, y:1020, s:0.6, face:-1, pose:blendPose([[0,'idle'],[1313.0,'phone']],t), walk:(mi>0&&mi<1)?(t-1312.6)*1.3:0, seed:3,
   lip: lipAt(LIP.m6,t), expr:{brow:'worried', mouth:'frown', eyes: t>1321.8 && t<1324 ? 'wide':'open'}, look:[-5,0], blink:autoBlink(t,0.6)});
 $('mlight').innerHTML = t>1312.8? `<ellipse cx="${mx-40}" cy="660" rx="${lerp(120,240,clamp((t-1312.8)/0.8))}" ry="300" fill="url(#under)"/>` : '';
 // camera: wide -> slow push into the mirror (the reveal) -> pull back when the light comes -> medium -> punch into the late reflection
 let z, cx, cy;
 if (t<1305.5) { z = lerp(1.0,1.1,clamp(lt/5)); cx = 1050; cy = 560; }
 else if (t<1313.2) { const u = ease(clamp((t-1305.5)/2.6)); z = lerp(1.1,2.5,u); cx = lerp(1050,980,u); cy = lerp(560,430,u); }
 else if (t<1321.4) { const u = ease(clamp((t-1313.2)/1.6)); z = lerp(2.5,1.15,u); cx = lerp(980,1180,u); cy = lerp(430,560,u); }
 else { const u = ease(clamp((t-1321.4)/0.9)); z = lerp(1.15,1.9,u); cx = lerp(1180,980,u); cy = lerp(560,460,u); }
 const sh = (t>1307.6 && t<1308.3) ? (noise(t,5)-0.5)*16 : 0;
 camera(z, cx, cy, sh, sh*0.5);"""
SHOTS.append(dict(id="N1", t0=1300.0, t1=1328.0, svg=night, js=N1_JS, html="", rain=False, vig=0.95, flashmul=0, flick=False, kind="2d"))

# ===================================================================================== S10a/S10b: a full morning train
UNCLE = dict(ROHAN, skin="#b07a50", skinS="#8a5a36", hair="#2a2a30", jacket="#c8642a", jacketS="#9a4a1e", jacketL="#e08a4a", tee="#f2e6c0",
             bag="#c8642a", bagS="#9a4a1e", jeans="#4a4036", jeansS="#342c24", shoe="#5a3a22", shoeStripe="#5a3a22", stubble=True)
TEEN = dict(ROHAN, skin="#d9a074", skinS="#b47e55", hair="#1d1b27", jacket="#3a9a6a", jacketS="#2a7a52", jacketL="#5aba8a", tee="#ffd24a",
            bag="#3a9a6a", bagS="#2a7a52", jeans="#5a5a66", jeansS="#44444e", stubble=False)
OLDMAN = dict(ROHAN, skin="#a87048", skinS="#845232", hair="#b9b9c4", hairS="#e0e0e8", brow="#d0d0d8", jacket="#efece2", jacketS="#cfcabd", jacketL="#ffffff",
              tee="#efece2", bag="#efece2", bagS="#cfcabd", jeans="#efece2", jeansS="#cfcabd", shoe="#6b4a2e", shoeStripe="#6b4a2e", stubble=True)
WOMAN = dict(NISHA, coat="#d9578a", coatS="#a83a66", jeans="#3a3a6a", jeansS="#2a2a50", boots="#3a2a2a", bootsS="#2a1e1e", bag="#d9578a", accent="#ffd24a")
MOUSTACHE = '<path d="M2,46 C16,36 40,36 52,46 C40,54 28,52 26,46 C22,52 12,54 2,46Z" fill="#2a2a30" stroke="#15121c" stroke-width="3"/>'
WHITE_MOU = MOUSTACHE.replace("#2a2a30", "#e8e8ee")
pax = (rig2.rig_nisha("pa2", WOMAN) + rig.rig_person("pa1", "rohan", pal=UNCLE, head_extra=MOUSTACHE)
       + rig.rig_person("pa3", "rohan", pal=TEEN) + rig.rig_person("pa4", "rohan", pal=OLDMAN, head_extra=WHITE_MOU))
PAXJS = """
  // passengers: deeper ones first (pa2 woman, pa1 uncle), then pa3 teen, pa4 old man; Rohan on the aisle end of the left berth
  const put = (n, x, z, face, pose, expr, seed, look) => { const q = A.P([x, 0.45, z]); const s = q.h/830*1.02;
     rig(n,{t, x:q.x, y:q.y + 330*s, s, face, pose, seed, expr, look, blink:autoBlink(t, seed), nod: Math.sin(t*0.8+seed)*2});
     $(n).setAttribute('opacity', A.tun ? 0 : 1); };
  const sit = blendPose([[0,'sit']],t);
  const phone = Object.assign({}, sit, {armN:-36, foreN:-104, handN:-20, neck:14});
  const paper = Object.assign({}, sit, {armN:-60, foreN:-70, armF:-50, foreF:-80, neck:10});
  const doze  = blendPose([[0,'doze']],t);
  put('pa2', -1.35, -0.80, -1, sit, {brow:'neutral', mouth:'smile'}, 1.1, [-4,0]);
  put('pa1', -1.35,  0.80,  1, phone, {brow:'neutral', mouth:'rest'}, 2.3, [3,6]);
  put('pa3', -0.85, -0.80, -1, doze, {eyes:'closed', mouth:'rest'}, 3.7, [0,0]);
  put('pa4', -0.55, -0.80, -1, paper, {brow:'raised', mouth:'rest'}, 0.9, [-2,4]);
"""
DAYJS2 = film3.DAYJS.replace("window.shotJS = function(t){ const A = window.set3D(t); const s = A.seat.h/830*1.02;",
                             "window.shotJS = function(t){ const A = window.set3D(t);" + PAXJS + " const s = A.seat.h/830*1.02;")
assert DAYJS2 != film3.DAYJS
for sid, t0, t1, vig in (("S10a", 264.0, 275.0, 0.5), ("S10b", 275.0, 287.0, 0.55)):
    SHOTS.append(dict(id=sid, t0=t0, t1=t1, svg=pax + RT("ro", ROHAN_COLD) + film3.REFL, js=DAYJS2, html="", rain=False, vig=vig, flashmul=0, flick=False,
                      kind="3d", build=film3.BUILD_DAY, off=264.0))

for sh in SHOTS:
    pre = rig.rig_js() + "const LIP=" + json.dumps(LIP) + ";"
    if sh["kind"] == "3d":
        pg = film.page(dict(sh, js="window.shotJS(t);")).replace("url(fonts/", "url(../fonts/")
        pg = pg.replace('<div id="cam">', '<canvas id="gl" style="position:absolute;left:0;top:0"></canvas><div id="cam">', 1)
        dfn = sh["js"].replace("window.shotJS = function(t){", "window.shotJS = function(t){ t = t - %s;" % sh["off"])
        pg = pg.replace("<script>", film2.MODULE.replace("%BUILD%", sh["build"]) + "<script>" + pre + dfn, 1)
    else:
        pg = film.page(sh).replace("url(fonts/", "url(../fonts/").replace("<script>", "<script>" + pre, 1)
    (OUT / f'{sh["id"]}.html').write_text(pg)

tl = json.load(open(HERE / "timelineF2.json"))
SEG = tl["segments"]
def O(td):
    acc = 0.0
    for a, b in SEG:
        if a <= td < b or (td == b and [a, b] == SEG[-1]): return acc + td - a
        acc += b - a
    return None
tl["vo"] = [(v, t, O(t)) for v, t in VO if O(t) is not None]
json.dump(tl, open(HERE / "timelineF3.json", "w"), ensure_ascii=False, indent=1)
print("ok", [(s["id"], O(s["t0"])) for s in SHOTS])
