"""2D/3D MIX train test (Jayant 4 Dec: "train ko bhi badiya dekhao… lage ki train hai… bahar nekal rahe hai… 2d 3d k mixture").
3D (three.js toon + ink edges) sets from train3d.js, 2D rig characters on top, anchored by projecting 3D points.
TI = inside the sleeper coach (0–17.5), TE = outside, stepping down, doors slam, train leaves (17.5–31.5).
python3 trainshots.py -> shots/TI.html, shots/TE.html (serve /home/claude/ext/lemo-opuscar over http, render with render3.cjs)"""
import json, pathlib
import film, rig

HERE = pathlib.Path(__file__).parent
CUES = [("n3a", 0.5), ("v1", 14.8), ("n3b", 18.6)]
LIP = {v: [t, 24, rig.lip_levels(HERE / f"voice/proc/{v}.wav")] for v, t in CUES}
film.VO = CUES
film.CARDS = [(0.6, 4.6, "01:12 AM · दिल्ली → देहरादून", "#7ed957")]
film.LIGHTNING = []
film.TOTAL = 999

MODULE = r"""
<script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/"}}</script>
<script type="module">
import * as T from '../train3d.js';
const SCALE = +(new URLSearchParams(location.search).get('s') || 0.5);
const {scene, camera} = T.init(document.getElementById('gl'), SCALE);
const THREE = T.THREE;
%BUILD%
window.READY3D = true;
</script>"""

BUILD_TI = r"""
scene.background = new THREE.Color(0x070b18); scene.fog = new THREE.FogExp2(0x0b1226, 0.035);
scene.add(new THREE.AmbientLight(0x6a7ab0, 0.75));
const moon = new THREE.DirectionalLight(0x8aa0e0, 0.5); moon.position.set(-5, 6, 2); scene.add(moon);
const lampL = new THREE.PointLight(0x5a8cff, 6, 6, 1.6); lampL.position.set(-0.3, 2.6, 0); scene.add(lampL);
T.coachInterior(scene, {L: 9, night: true});
// the station outside the window: runs along z, at x < -1.7, lower than the coach floor; only ONE yellow light
const plat = T.platform(scene, {}); plat.g.rotation.y = -Math.PI/2; plat.g.position.set(-2.3, -0.55, 0);
plat.lights.forEach((l,i)=>{ l.visible = (i===4); });
const yl = new THREE.PointLight(0xe8f07a, 25, 14, 1.4); yl.position.set(-4.5, 2.6, 0); scene.add(yl);
window.set3D = function(t){
  // the train brakes: the platform slides past the window and stops at 5.2 s
  const u = Math.min(1, t/5.2), D = 70; plat.g.position.z = -D*(1-(1-u)*(1-u)) + D;
  yl.position.z = plat.g.position.z - 0 ;
  T.W3.fans.forEach(f=>f.rotation.y = t*9);
  const jolt = (t>4.9&&t<5.8) ? Math.sin((t-4.9)*28)*0.04*(5.8-t) : 0;
  const push = t<8.5 ? 0 : Math.min(1,(t-8.5)/4.5);
  T.setCam([1.55, 1.3 + jolt, jolt*0.5], [-1.6, 1.12, 0], 70 - push*16, jolt*0.3);
  T.render();
  const P = s => T.project(s);
  return { ro: P([-0.55, 0.45, 0.80]), vi: P([-0.55, 0.45, -0.80]), roF: P([-0.25, 0.0, 0.85]), viF: P([-0.25, 0.0, -0.85]) };
};
"""

BUILD_TE = r"""
scene.background = new THREE.Color(0x060914); scene.fog = new THREE.FogExp2(0x0b1226, 0.045);
scene.add(new THREE.AmbientLight(0x5a6aa0, 0.8));
const moon = new THREE.DirectionalLight(0x8aa0e0, 0.55); moon.position.set(3, 8, 6); scene.add(moon);
const tube = new THREE.PointLight(0xe0f07a, 30, 16, 1.3); tube.position.set(0, 3.4, 2.5); scene.add(tube);
const plat = T.platform(scene, {});
const rails = T.rails(scene); rails.position.z = -1.8;
const train = T.grp(scene, -10, 0, -1.8);
const coaches = [T.coachExterior(train, -22.6, {lit:'blue', num:'S3'}), T.coachExterior(train, 0, {lit:'blue', num:'S4', doorsOpen:true}), T.coachExterior(train, 22.6, {lit:'blue', num:'S5'})];
coaches[1].userData.doors[1].rotation.y = -1.9;
const tail = T.glowSprite(train, 'rgba(255,40,50,0.95)', 33.8, 1.2, 1.7, 1.2, 0.9);
window.set3D = function(t){
  // all doors slam together at 24.6, the train pulls out at 25.6 without a horn
  const slam = Math.min(1, Math.max(0, (t-24.6)/0.25));
  coaches.forEach((c,ci)=>c.userData.doors.forEach((d,di)=>{ const k = Math.min(1, Math.max(0, (t-24.6-(ci*2+di)*0.05)/0.22)); d.rotation.y = -1.9*(1-k); }));
  const tt = Math.max(0, t-25.6); train.position.x = -10 - 0.5*3.4*tt*tt;
  coaches.forEach(c=>c.userData.wheels.forEach(w=>w.rotation.y = 0));
  scene.fog.density = 0.045 + Math.max(0, t-26.5)*0.012;
  const push = Math.min(1, Math.max(0,(t-17.5)/14));
  const sh = (t>24.6&&t<25.2) ? (Math.random()-0.5)*0.03 : 0;
  T.setCam([0.6 - push*0.3 + sh, 1.6, 6.4 - push*1.0], [-0.2, 1.45, -1.5], 50);
  T.render();
  const P = s => T.project(s);
  return { door: P([-0.15, 0.45, -0.2]), plat: P([0, 0, 0.9]), P };
};
"""

JS_TI = r"""
window.shotJS = function(t){
  const A = window.set3D(t); const s = A.ro.h/830*1.02;
  const awake = t>5.2;
  const rPose = t<5.2 ? [[0,'doze']] : t<14.6 ? [[0,'sit']] : [[0,'sit'],[14.6,'worried']];
  const vPose = t<5.0 ? [[0,'sitvlog']] : t<14.6 ? [[0,'sitvlog'],[5.2,'sit']] : [[0,'sit'],[14.6,'idle'],[15.2,'gesture']];
  const jolt = (t>4.9&&t<5.8) ? Math.sin((t-4.9)*20)*8*(5.8-t) : 0;
  const stand = clamp((t-14.6)/0.6);
  const ry = lerp(A.ro.y + 330*s, A.roF.y, ease(stand)), vy = lerp(A.vi.y + 330*s, A.viF.y, ease(stand));
  const rx = lerp(A.ro.x, A.roF.x, ease(stand)), vx = lerp(A.vi.x, A.viF.x, ease(stand));
  const sR = lerp(s, A.roF.h/830*1.02, stand), sV = lerp(s, A.viF.h/830*1.02, stand);
  rig('ro',{t, x:rx+jolt, y:ry, s:sR, face:1, pose:blendPose(rPose,t), seed:2,
     expr: awake? {brow:'worried', eyes: t<9? 'wide':'open', mouth:'frown', sweat:t>9} : {eyes:'closed', mouth:'rest'},
     look: awake? (t<8.5? [-4,0] : [6,-1]) : [0,0], blink: awake && autoBlink(t,1.3), nod: !awake? Math.sin(t*1.4)*4 : 0});
  rig('vi',{t, x:vx-jolt, y:vy, s:sV, face:-1, pose:blendPose(vPose,t), seed:1, lip: lipAt(LIP.v1,t),
     expr: t<5.0? {mouth:'grin', brow:'raised'} : t<14.6? {mouth:'O', brow:'raised', eyes:'wide'} : {mouth:'smile', brow:'raised'},
     look: t<5? [-2,0] : [-6,-1], blink: autoBlink(t,0.4)});
};
"""

JS_TE = r"""
window.shotJS = function(t){
  const A = window.set3D(t);
  // Rohan steps down 18.0-19.0, walks to x=-1.4 ; Vicky follows 19.0-20.0 to x=+1.3
  function place(n, t0, xEnd, zEnd, face, extra){
    const d = clamp((t-t0)/1.0), w = clamp((t-t0-1.0)/1.6);
    const x = lerp(-0.15, 0.1, d) + (xEnd-0.1)*ease(w), y = lerp(0.45, 0, ease(d)), z = lerp(-0.2, 0.9, ease(d)) + (zEnd-0.9)*ease(w);
    const p = A.P([x, y, z]); const s = p.h/830*1.02;
    return {x:p.x, y:p.y, s, walk: (w>0&&w<1)? (t-t0-1.0)*1.7 : 0, vis: t>t0-0.2};
  }
  const R = place('ro', 18.0, -1.5, 1.4, -1), V = place('vi', 19.1, 1.3, 1.2, -1);
  const lookTrain = t>24.6;
  rig('ro',{t, x:R.x, y:R.y, s:R.s, face: t<20.5? 1 : -1, pose:blendPose([[0,'worried'],[24.6,'recoil'],[25.6,'worried']],t), walk:R.walk, seed:2,
     expr:{brow:'worried', eyes: lookTrain? 'wide':'open', mouth: lookTrain? 'O':'frown', sweat:true}, look: lookTrain? [-5,0]:[-3,0], blink: autoBlink(t,1.1)});
  rig('vi',{t, x:V.x, y:V.y, s:V.s, face:-1, pose:blendPose([[0,'idle'],[24.6,'recoil'],[25.8,'listen']],t), walk:V.walk, seed:1,
     expr: lookTrain? {brow:'raised', eyes:'wide', mouth:'O'} : {brow:'raised', mouth:'smile'}, look:[-5,0], blink: autoBlink(t,0.6)});
  $('ro').setAttribute('opacity', R.vis?1:0); $('vi').setAttribute('opacity', V.vis?1:0);
};
"""

def page(sid, t0, t1, build, js, svg):
    sh = dict(id=sid, t0=t0, t1=t1, svg=svg, js="window.shotJS(t);", html="", rain=True, vig=0.85, flashmul=0, flick=False)
    pg = film.page(sh).replace("url(fonts/", "url(../fonts/")
    pg = pg.replace('<div id="cam">', '<canvas id="gl" style="position:absolute;left:0;top:0"></canvas><div id="cam">', 1)
    pg = pg.replace("<script>", MODULE.replace("%BUILD%", build) + "<script>" + rig.rig_js() + "const LIP=" + json.dumps(LIP) + ";" + js, 1)
    (HERE / "shots" / f"{sid}.html").write_text(pg)

cast = rig.rig_person("vi", "vicky") + rig.rig_person("ro", "rohan")
page("TI", 0.0, 17.5, BUILD_TI, JS_TI, cast)
page("TE", 17.5, 31.5, BUILD_TE, JS_TE, cast)
print("ok")
