"""PLATFORM 0 — Jayant's last changes (4 Dec): Bruno barks and tries to bite Rohan, Mummy scolds him and ties him up
("पता नहीं आज ब्रूनो को तुझे देखकर क्या हो गया है…"); Nisha gets off a train, the doors shut, the train leaves (3D), then the bench loop.
python3 film4.py -> shots2/H.html, shots2/S13a.html + timelineF2.json"""
import json, pathlib
import film3
from film3 import film, film2, rig, rig2, sets, plat_bg, darkness, glow, LIP as _LIP, ROHAN_COLD
from film3 import RT

HERE = pathlib.Path(__file__).parent; OUT = HERE / "shots2"
# ---- voices: the home scene moves to design 1400–1425
MOVE = {"m2": 1401.6, "m3": 1418.0, "r2": 1421.0}
VO = [(v, MOVE.get(v, t)) for v, t in film2.VO] + [("m4", 1407.6), ("m5", 1412.0)]
film.VO = VO
film.TEXT.update({"m4": "मम्मी: <r>ब्रूनो! चुप! बस कर!</r>", "m5": "मम्मी: पता नहीं आज <y>ब्रूनो</y> को तुझे देखकर क्या हो गया है…"})
film.CARDS = [c for c in film.CARDS] + [(1500.3, 1504.0, "अगली रात · 1:17 AM · प्लेटफ़ॉर्म 0", "#ff4a5a")]
LIP = {v: [t, 24, rig.lip_levels(HERE / f"voice/proc/{v}.wav")] for v, t in VO}
SHOTS = []

# ================================================================================ H: home — hug, Bruno barks and lunges, Mummy ties him
home, _ = sets.home()
rope = '<path id="rope" d="M0,0" fill="none" stroke="#8a6a3a" stroke-width="7" stroke-linecap="round"/><circle cx="1400" cy="800" r="9" fill="#5a5a66" stroke="#15121c" stroke-width="3"/>'
H_SVG = home + rope + rig2.rig_mummy("mu") + RT("ro", ROHAN_COLD) + rig2.rig_dog("br")
H_JS = """
 // Rohan comes in, Mummy hugs him; Bruno growls, barks, lunges and snaps; Mummy grabs the collar, drags him to the counter, ties him
 const inn = clamp((t-1400.2)/2.6);
 const rx = t<1413.2 ? lerp(260,640,inn) : lerp(640,900,clamp((t-1413.2)/2.2));
 rig('ro',{t, x:rx, y:1030, s:0.6, face:1, pose:blendPose([[0,'idle'],[1401.0,'hug'],[1403.6,'idle']],t),
   walk:(inn>0&&inn<1)||(t>1413.2&&t<1415.4)?(t-1400)*1.5:0, seed:2, lip:lipAt(LIP.r2,t),
   expr:{brow:'neutral', eyes:'half', mouth:'smile', dead:true}, look: (t>1404&&t<1411)? [3,5] : [4,0], blink:autoBlink(t,0.4)});
 // Bruno
 let bx = 1700, mood = 'growl', lunge = 0, trot = 0, face = 1;
 if (t>1402.0) mood = 'bark';
 if (t>1404.2 && t<1408.4) { const a = clamp((t-1404.2)/1.0); bx = lerp(1700, 790, ease(a)); trot = a<1 ? (t-1404.2)*3 : 0;
    lunge = a>=1 ? Math.max(0, Math.sin((t-1405.2)*9)) : 0; }
 if (t>=1408.4) { const d = clamp((t-1408.8)/2.0); bx = lerp(790, 1520, ease(d)); trot = (d>0&&d<1) ? (t-1408.8)*2.2 : 0; face = 1;
    mood = t<1411.2 ? 'bark' : 'whimper'; }
 dog('br',{t, x:bx, y:1040, s:0.72, face, mood, lunge, trot});
 // Mummy
 const hug = clamp((t-1400.6)/1.6);
 let mx = lerp(1250, 840, hug), mpose = [[0,'idle'],[1400.6,'hug'],[1403.6,'idle'],[1407.4,'take'],[1411.4,'take'],[1412.2,'hips']];
 mx = mx + lerp(0, 180, clamp((t-1403.6)/0.8)); if (t>1407.4) mx = lerp(1020, 900, clamp((t-1407.4)/0.8)) + lerp(0, 480, ease(clamp((t-1408.8)/2.0)));
 rig('mu',{t, x:mx, y:1030, s:0.6, face: t>1407.4 && t<1412 ? 1 : -1, pose:blendPose(mpose,t),
   walk:(hug>0&&hug<1)||(t>1408.8&&t<1410.8)? (t-1400)*1.4:0, seed:3, lip: lipAt(LIP.m2,t)||lipAt(LIP.m4,t)||lipAt(LIP.m5,t)||lipAt(LIP.m3,t),
   expr: t<1404 ? {brow:'raised', mouth:'smile'} : (t<1412 ? {brow:'angry', mouth:'frown', eyes:'wide'} : {brow:'worried', mouth:'frown'}),
   look: t>1407.4 && t<1412 ? [4,5] : [-4,0], blink:autoBlink(t,0.9)});
 // the rope: from the counter hook to the collar once tied
 if (t>1410.4) { const cx = bx - 0.72*78*face, cy = 1040 - 0.72*184 + (mood==='whimper'?10:0);
    $('rope').setAttribute('d', `M1400,800 Q${(1400+cx)/2},${Math.max(800,cy)+40} ${cx},${cy}`); } else $('rope').setAttribute('d','M0,0');
 const z = t<1404 ? 1.0 : (t<1412 ? lerp(1.0,1.15,clamp((t-1404)/1.5)) : lerp(1.15,1.35,ease(clamp((t-1415)/3))));
 const cx = t<1404 ? 960 : (t<1409 ? lerp(960,820,clamp((t-1404)/1.5)) : (t<1412 ? lerp(820,1150,clamp((t-1409)/2)) : lerp(1150,960,clamp((t-1412)/3))));
 camera(z, cx, t<1415 ? 560 : lerp(560,600,clamp((t-1415)/3)));"""
SHOTS.append(dict(id="H", t0=1400.0, t1=1425.0, svg=H_SVG, js=H_JS, html="", rain=False, vig=0.5, flashmul=0, flick=False, kind="2d"))

# ================================================================================ S13a: the next night — Nisha gets off, doors shut, the train leaves (3D)
BUILD_NISHA = r"""
scene.background = new THREE.Color(0x060914); scene.fog = new THREE.FogExp2(0x0b1226, 0.045);
scene.add(new THREE.AmbientLight(0x5a6aa0, 0.8));
const moon = new THREE.DirectionalLight(0x8aa0e0, 0.55); moon.position.set(3, 8, 6); scene.add(moon);
const tube = new THREE.PointLight(0xe0f07a, 30, 16, 1.3); tube.position.set(0, 3.4, 2.5); scene.add(tube);
T.platform(scene, {}); const rails = T.rails(scene); rails.position.z = -1.8;
const train = T.grp(scene, -10, 0, -1.8);
const coaches = [T.coachExterior(train, -22.6, {lit:'blue', num:'B2'}), T.coachExterior(train, 0, {lit:'blue', num:'B3', doorsOpen:true}), T.coachExterior(train, 22.6, {lit:'blue', num:'B4'})];
coaches[1].userData.doors[1].rotation.y = -1.9;
window.set3D = function(t){
  coaches.forEach((c,ci)=>c.userData.doors.forEach((d,di)=>{ const k = Math.min(1, Math.max(0, (t-6.0-(ci*2+di)*0.05)/0.22)); d.rotation.y = (ci===1&&di===1 ? -1.9 : (c.userData.doors[di].rotation.y)) * (1-k); }));
  const tt = Math.max(0, t-7.0); train.position.x = -10 - 0.5*2.6*tt*tt;
  scene.fog.density = 0.045 + Math.max(0, t-9)*0.01;
  const push = Math.min(1, t/14);
  T.setCam([0.6 - push*0.3, 1.6, 6.4 - push*1.0], [-0.2, 1.45, -1.5], 50); T.render();
  return { P: T.project };
};"""
NISHA_JS = """window.shotJS = function(t){ const A = window.set3D(t);
  const d = clamp((t-1.0)/1.0), w = clamp((t-2.0)/1.8);
  const x = lerp(-0.15, 0.1, d) + (-1.6-0.1)*ease(w), y = lerp(0.45, 0, ease(d)), z = lerp(-0.2, 0.9, ease(d)) + (1.3-0.9)*ease(w);
  const p = A.P([x, y, z]); const s = p.h/830*1.02;
  const shut = t>6.0;
  rig('ni',{t, x:p.x, y:p.y, s, face: t<3.8 ? -1 : (t<6.2 ? 1 : -1), pose:blendPose([[0,'idle'],[6.0,'recoil'],[7.0,'worried']],t), walk:(w>0&&w<1)?(t-2)*1.7:0, seed:4,
    expr:{brow: shut?'worried':'neutral', eyes: shut?'wide':'open', mouth: shut?'O':'rest'}, look: t<6 ? [-3,0] : [-6,0], blink: autoBlink(t,0.3)});
  $('ni').setAttribute('opacity', t>0.8 ? 1 : 0);
};"""
SHOTS.append(dict(id="S13a", t0=1500.0, t1=1514.0, svg=rig2.rig_nisha("ni"), js=NISHA_JS, html="", rain=True, vig=0.85, flashmul=0, flick=False,
                  kind="3d", build=BUILD_NISHA, off=1500.0))

# ---- S13 (bench loop) now starts with Nisha already on the platform: no headlight sweep, no step
s13 = film3.SHOTS[[s["id"] for s in film3.SHOTS].index("S13")]
S13 = dict(s13, js=s13["js"].replace("$('hl2').innerHTML = t<344.5 ?", "$('hl2').innerHTML = false ?").replace("const step = clamp((t-343.6)/1.0);", "const step = 1;"))
SHOTS.append(S13)

# ---- pages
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

# ---- timeline
SEG = [(0, 107), (1000, 1044), (107, 128), (1100, 1125), (128, 198), (1200, 1220), (198, 287), (1400, 1425), (1300, 1328),
       (305, 341), (1500, 1514), (341, 369)]
def O(td):
    acc = 0.0
    for a, b in SEG:
        if a <= td < b or (td == b and (a, b) == SEG[-1]): return acc + td - a
        acc += b - a
    return None
old = json.load(open(HERE / "timelineF.json"))["shots"]
keep = [s for s in old if s["id"] not in ("S11a", "S13")]
allshots = [dict(s, out0=O(s["t0"])) for s in keep] + [dict(id=s["id"], t0=s["t0"], t1=s["t1"], out0=O(s["t0"]), kind=s["kind"]) for s in SHOTS]
allshots = [s for s in allshots if s["out0"] is not None]
allshots.sort(key=lambda s: s["out0"])
tot = sum(b - a for a, b in SEG)
tl = dict(segments=SEG, out_total=tot, total=tot, shots=allshots,
          vo=[(v, t, O(t)) for v, t in VO if O(t) is not None], lightning=[(l, O(l)) for l in film.LIGHTNING if O(l) is not None])
json.dump(tl, open(HERE / "timelineF2.json", "w"), ensure_ascii=False, indent=1)
print("film", tot, "s ; insert at out", O(1400.0))
