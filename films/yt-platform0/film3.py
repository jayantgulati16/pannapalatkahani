"""PLATFORM 0 — workprint v2, SECOND HALF (design 171–369 + 1200–1220 + 1300–1328): rig acting + 3D trains.
python3 film3.py -> shots2/*.html (second-half pages) + timelineF.json (whole film, both halves) ; render with render4.cjs"""
import json, re, pathlib
import film2                      # first half pages + VO/LIP setup (also sets film globals)
import rig, rig2
from film2 import film, plat_bg, cu_bg, darkness, eyes, glow, sets, horror, nakalchi, R, nak_g, NAK_SWAY, CU_FLASH, LIP
from cast import ROHAN_COLD, MUMMY_BENCH, mummy, bruno, hand, ROHAN

HERE = pathlib.Path(__file__).parent; OUT = HERE / "shots2"
OLD = {s["id"]: s for s in film.SHOTS}
SHOTS = []
def shot(sid, t0, t1, svg, js, html="", rain=True, vig=0.92, flashmul=1.0, flick=False, kind="2d", build=None, off=0.0):
    SHOTS.append(dict(id=sid, t0=t0, t1=t1, svg=svg, js=js, html=html, rain=rain, vig=vig, flashmul=flashmul, flick=flick, kind=kind, build=build, off=off))
def keep(sid): SHOTS.append(dict(OLD[sid], kind="2d"))
TEARS = rig2.tears("ro")
def RT(n="ro", pal=None): return rig.rig_person(n, "rohan", pal=pal, head_extra=rig2.tears(n))

def cu(extra_after="", nak=False, pal=None):
    g = cu_bg() + '<rect id="flashC" width="1920" height="1080" fill="#eef4ff" opacity="0"/>'
    if nak: g += f'<g id="nak" opacity="0"><g transform="translate(1380,1180) scale(1.05)">{nakalchi()}</g></g>'
    g += RT("ro", pal) + '<ellipse cx="780" cy="1080" rx="520" ry="320" fill="url(#under)"/>' + extra_after
    return g + f'<g id="darkC">{darkness([(780, 520, 560, 620)], op=0.80)}</g>'

TT_GLIDE = """function ttAt(x, s, face){ rig('tt',{t, x, y: 800 - 34*s/0.6 - Math.sin(t*1.3)*6, s, face, pose:blendPose([[0,'float']],t), expr:{}, nod: Math.sin(t*0.9)*2});
   $('lg').setAttribute('cx', x + 100*s*face); $('lg').setAttribute('cy', 800 - 34*s/0.6 - 170*s); $('lg').setAttribute('rx', 230*s/0.6); $('lg').setAttribute('ry', 230*s/0.6); }"""
LG = '<ellipse id="lg" cx="0" cy="0" rx="200" ry="200" fill="url(#lantern)"/>'

# ---------------------------------------------------------------------------------------------- S7a: the TT glides out of the fog
shot("S7a", 171.0, 178.0, plat_bg(extra=rig2.rig_tt("tt") + R("ro"), holes=[(1060, 260, 560, 520), (560, 560, 260, 360)], after=LG),
     TT_GLIDE + """ const u=clamp(lt/7); ttAt(lerp(1780,1000,ease(u)), lerp(0.3,0.6,u), -1);
 const down = t>175.2; rig('ro',{t, x:560, y:800, s:0.62, face:1, pose:blendPose([[0,'worried'],[175.2,'mouth']],t),
   expr:{brow:'worried', eyes: down?'half':'wide', mouth:'frown', sweat:true}, look: down?[1,7]:[6,0], nod: down? 22 : 0, blink:false});
 camera(lerp(1.0,1.15,u), lerp(960,860,u), 540);""", flick=True)
keep("S7b")
keep("T1a")
shot("T1b", 1206.0, 1220.0, cu(), """camera(lerp(1.05,1.3,ease(clamp(lt/14))), 800, lerp(520,560,clamp(lt/14)), (noise(t,15)-0.5)*3, 0);
 const open = t>1206.6 && t<1208.4, hand = t>1212.6;
 rig('ro',{t, x:780, y:1880, s:2.1, face:1, pose:blendPose([[0,'worried'],[1212.4,'mouth']],t),
   lip: open ? ((Math.floor(t*6)%2)?'O':'M') : null, expr:{brow:'worried', eyes: open||hand? 'wide':'open', mouth:'frown', sweat:true},
   look:[2,6], nod: 16 + (noise(t,6)-0.5)*2, blink:false});""" + CU_FLASH, flashmul=0.25)
shot("S7c", 198.0, 203.0, plat_bg(extra=rig2.rig_tt("tt") + R("ro"), holes=[(1060, 260, 560, 520), (560, 560, 260, 360)], after=LG),
     TT_GLIDE + """ const u=clamp(lt/5); ttAt(lerp(1000,1780,ease(u)), lerp(0.6,0.3,u), 1); $('tt').setAttribute('opacity', 1-u*0.6);
 const up = t>201.0; rig('ro',{t, x:560, y:800, s:0.62, face:1, pose:blendPose([[0,'mouth'],[201.2,'worried']],t),
   expr:{brow:'worried', eyes: up?'wide':'half', mouth:'frown', sweat:true}, look: up?[6,0]:[1,7], nod: up? 0 : 22, blink:false});
 camera(1.1, 900, 540);""", flick=True)

# ---------------------------------------------------------------------------------------------- S8a/S8c: Mummy's voice from the bench
bm = f'<g id="bm" opacity="0"><g transform="translate(1495,760) scale(0.5)">{mummy("blank", MUMMY_BENCH)}</g></g>'
shot("S8a", 203.0, 216.0, plat_bg(extra=bm + RT("ro"), holes=[(1060, 260, 560, 520), (700, 560, 300, 360)]),
     """const wk=clamp((t-203)/13); const stop = t>207.5 && t<209.5;
 rig('ro',{t, x:lerp(380,980,wk), y:800, s:0.62, face:1, pose:blendPose([[0,'mouth']],t), walk: stop? 0 : (t-203)*1.2, seed:2,
   expr:{brow:'worried', eyes: stop?'closed':'half', mouth:'frown', tears: t>208, sweat:true}, look:[ -2, 3], nod: stop? 10 : 6, blink:false});
 $('bm').setAttribute('opacity', (fl>0 || (t>213.0&&t<213.8))?1:0); $('dark').setAttribute('opacity', fl>0?0.25:1);
 camera(1.2, lerp(560,1200,clamp((t-210)/3.0)), 520, 0,0);""", flick=True)
shot("S8c", 216.0, 226.0, cu(), """camera(lerp(1.0,1.15,clamp(lt/10)), 820, 520, (noise(t,4)-0.5)*4, 0);
 rig('ro',{t, x:780, y:1880, s:2.1, face:1, pose:blendPose([[0,'mouth']],t),
   expr:{brow:'worried', eyes:'half', mouth:'frown', tears:true, sweat:true}, look:[-2,3], nod: 10 + Math.max(0,Math.sin(t*5))*3, blink:blinkAt(t,[219.0,223.2])});""" + CU_FLASH, flashmul=0.25)

# ---------------------------------------------------------------------------------------------- S9a/S9b: the 1:17 train (3D)
TRAIN_SET = r"""
scene.background = new THREE.Color(0x05070f); scene.fog = new THREE.FogExp2(0x0b1226, 0.05);
scene.add(new THREE.AmbientLight(0x5a6aa0, 0.75));
const moon = new THREE.DirectionalLight(0x8aa0e0, 0.5); moon.position.set(3, 8, 6); scene.add(moon);
const tube = new THREE.PointLight(0xe0f07a, 26, 16, 1.3); tube.position.set(0, 3.4, 2.5); scene.add(tube);
const sick = new THREE.PointLight(0xb8e04a, 14, 10, 1.5); sick.position.set(0, 2.2, 0.5); scene.add(sick);
for (const lx of [28, 44]) { const L = new THREE.PointLight(0xe0f07a, 30, 18, 1.2); L.position.set(lx, 3.4, 1.6); scene.add(L); }
const jl = new THREE.PointLight(0x9fb6ff, 10, 14, 1.3); jl.position.set(34, 2.2, 3.0); scene.add(jl);
T.platform(scene, {}); const rails = T.rails(scene); rails.position.z = -1.8;
const train = T.grp(scene, 0, 0, -1.8);
const C = [T.coachExterior(train, -45.2, {lit:'sick'}), T.coachExterior(train, -22.6, {lit:'sick'}), T.coachExterior(train, 0, {lit:'sick'}),
           T.coachExterior(train, 22.6, {lit:'dark', body:0x23262f, stripe:0x4a505e, num:'00', numX:7.0, eyes:true}),
           T.coachExterior(train, 45.2, {lit:'dark', body:0x23262f, stripe:0x4a505e, num:'01', numX:-7.0, eyes:true})];
const head = T.glowSprite(train, 'rgba(255,250,220,1)', -56.4, 2.6, 1.7, 9, 0.95);
const hand = T.bloodHand(train, 8.0, 2.05, 1.66);
"""
BUILD_ARR = TRAIN_SET + r"""
window.set3D = function(t){
  const u = Math.min(1, t/6.2); train.position.x = 120*(1-u)*(1-u);
  const sh = (t<6.4) ? (Math.random()-0.5)*0.04*(1-u) : 0;
  T.setCam([2+sh, 1.6, 7.2], [-2, 1.6, -1.5], 55); T.render(); return {};
};"""
BUILD_STOP = TRAIN_SET + r"""
window.set3D = function(t){
  train.position.x = 0;
  const slap = (t>0.6 && t<2.8) ? 1 + 0.18*Math.abs(Math.sin(t*9)) : 1; hand.scale.set(slap, slap, 1); hand.visible = t>0.6;
  const E = u => u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2, cl = u => Math.min(1, Math.max(0, u));
  // lit coaches (0-6) -> truck + pull back to the junction where BOTH dark coaches 00 and 01 stand side by side (7-16)
  // -> push in on the two doors, 00 on the left, 01 on the right (16-23)
  const a = E(cl((t-6.5)/5.5)), b = E(cl((t-16.0)/3.5));
  scene.fog.density = 0.05 - a*0.025;
  let cx = 4 + a*(33.9-4), cz = 7.2 + a*2.0 - b*1.8, fov = 52 + a*6 - b*12, lx = cx - 1.0 + a*0.9, ly = 1.6 + a*0.6 + b*0.4;
  cx += b*(-0.0); T.setCam([cx, 1.6 + a*0.5 - b*0.3, cz], [lx, ly, -1.5], fov); T.render();
  return { P: T.project };
};"""
shot("S9a", 226.0, 233.0, "", "window.shotJS = function(t){ window.set3D(t); };", kind="3d", build=BUILD_ARR, off=226.0, rain=True, vig=0.9, flashmul=0)
shot("S9b", 233.0, 256.0, R("ro"), """window.shotJS = function(t){ const A = window.set3D(t);
  // Rohan waits at the junction looking from 00 to 01, then walks to 00's door (32.6) and climbs in; 01's door is 2.6 m further
  const arrive = clamp((t-8.0)/3.0), go = clamp((t-17.4)/1.6), climb = clamp((t-19.4)/1.0);
  const x = lerp(26.0, 30.6, arrive) + lerp(0, 2.0, go), z = lerp(1.6, 1.2, arrive) + lerp(0, -0.25, go) + lerp(0, -1.15, climb), y = lerp(0, 0.45, climb);
  const p = A.P([x, y, z]); const s = p.h/830*1.02;
  const look01 = (t>12.2 && t<13.6) || (t>15.0 && t<15.8);
  rig('ro',{t, x:p.x, y:p.y, s, face: look01 ? 1 : (t>11 && t<17.4 ? -1 : 1), pose:blendPose([[0,'worried'],[11.0,'idle'],[14.2,'worried'],[17.4,'idle']],t),
    walk:(arrive>0&&arrive<1)?(t-8)*2.2:((go>0&&go<1)?(t-17.4)*1.8:0), seed:2,
    expr:{brow:'worried', eyes:'wide', mouth:'frown', sweat:true}, look:[5,-3], nod:-8, blink:false});
  $('ro').setAttribute('opacity', t<8.0 ? 0 : (t<20.6 ? 1 : 1-clamp((t-20.6)/0.8)));
};""", kind="3d", build=BUILD_STOP, off=233.0, rain=True, vig=0.9, flashmul=0)

# ---------------------------------------------------------------------------------------------- S9c: cold hands, black
hands_svg = re.search(r'(<g id="hands">.*</g>)$', OLD["S9c"]["svg"], re.S).group(1)
shot("S9c", 256.0, 264.0, cu(extra_after=hands_svg), """const d = clamp((t-257.6)/1.4); $('hands').setAttribute('transform',`translate(0,${lerp(-520,200,ease(d))})`);
 camera(lerp(1.05,1.2,clamp(lt/4)), 820, 520, t>259&&t<260.5?(noise(t,12)-0.5)*18:0, 0);
 $('blk').setAttribute('opacity', t>260.5 && t<262.2 ? 1 : (t>=262.2? 1-clamp((t-262.2)/0.6)*0.4 : 0));
 rig('ro',{t, x:780, y:1880, s:2.1, face:1, pose:blendPose([[0,'worried'],[258.8,'recoil']],t),
   expr:{brow:'worried', eyes:'wide', mouth: t>258.8? 'scream':'O', sweat:true}, look: t<258.8? [4,-2] : [-6,-3], blink:false, nod:(noise(t,3)-0.5)*2});""" + CU_FLASH,
     html=OLD["S9c"]["html"], flashmul=0.25)

# ---------------------------------------------------------------------------------------------- S10a/S10b: morning coach (3D), the tunnel
BUILD_DAY = r"""
scene.background = new THREE.Color(0x9ad8ff);
const amb = new THREE.AmbientLight(0xfff4e0, 1.1); scene.add(amb);
const sun = new THREE.DirectionalLight(0xfff0c0, 1.2); sun.position.set(-6, 8, 3); scene.add(sun);
T.coachInterior(scene, {L: 9, night: false});
const F = T.fields(scene);
window.set3D = function(t){
  const tun = t>13.5 && t<20.5;
  F.position.z = -((t*12) % 126); F.visible = !tun; scene.background.set(tun ? 0x020203 : 0x9ad8ff); amb.intensity = tun ? 0.35 : 1.1; sun.intensity = tun ? 0.0 : 1.2;
  T.W3.fans.forEach(f=>f.rotation.y = t*9);
  const push = tun ? Math.min(1, (t-13.5)/2.0) : 0; const e = push<.5?2*push*push:1-Math.pow(-2*push+2,2)/2;
  const shake = (Math.random()-0.5)*0.006;
  T.setCam([1.55 - e*1.35, 1.3 + shake, e*0.0], [-1.6, 1.12 + e*0.18, 0], 70 - e*24); T.render();
  const P = T.project;
  return { P, seat: P([-0.55, 0.45, 0.80]), win: [P([-1.65, 1.75, 0.55]), P([-1.65, 0.85, -0.55])], tun };
};"""
DAYJS = """window.shotJS = function(t){ const A = window.set3D(t); const s = A.seat.h/830*1.02;
  rig('ro',{t, x:A.seat.x, y:A.seat.y + 330*s, s, face:1, pose:blendPose([[0,'sit']],t), seed:2,
    expr:{brow:'neutral', eyes:'half', mouth:'smile', dead:true}, look: (t>21 ? [-3,0] : [5,-1]), blink: t<10 && autoBlink(t,0.7)});
  $('ro').setAttribute('opacity', A.tun ? 0 : 1);
  const [a,b] = A.win; const w = Math.abs(b.x-a.x), h = Math.abs(b.y-a.y), x0 = Math.min(a.x,b.x), y0 = Math.min(a.y,b.y);
  const r = $('wcr'); r.setAttribute('x', x0); r.setAttribute('y', y0); r.setAttribute('width', w); r.setAttribute('height', h);
  $('refl').style.display = A.tun ? '' : 'none';
  if (A.tun) { const sc = h/520; const bang = Math.abs(Math.sin(t*7))*14*sc;
    rig('rr',{t, x:x0+w/2, y:y0+h + 380*sc - bang, s:sc*0.9, face:-1, pose:blendPose([[0,'bang']],t), seed:5,
      lip: (Math.floor(t*5)%2)?'scream':'O', expr:{brow:'worried', eyes:'wide', sweat:true, tears:true}, look:[0,0], blink:false}); }
};"""
REFL = ('<defs><clipPath id="wcl2"><rect id="wcr" x="0" y="0" width="10" height="10"/></clipPath></defs>'
        '<g id="refl" style="display:none" clip-path="url(#wcl2)" opacity="0.8">' + RT("rr") + '</g>')
shot("S10a", 264.0, 275.0, RT("ro", ROHAN_COLD) + REFL, DAYJS, kind="3d", build=BUILD_DAY, off=264.0, rain=False, vig=0.5, flashmul=0)
shot("S10b", 275.0, 287.0, RT("ro", ROHAN_COLD) + REFL, DAYJS, kind="3d", build=BUILD_DAY, off=264.0, rain=False, vig=0.55, flashmul=0)

# ---------------------------------------------------------------------------------------------- S11a: home — the hug, the dog, the sugar
home, _ = sets.home()
shot("S11a", 287.0, 305.0, home + rig2.rig_mummy("mu") + RT("ro", ROHAN_COLD) + f'<g id="br" transform="translate(1700,1030) scale(0.55)">{bruno("growl")}</g>',
     """const inn = clamp((t-287.5)/3);
 rig('ro',{t, x:lerp(260,640,inn), y:1030, s:0.6, face:1, pose:blendPose([[0,'idle'],[289.0,'hug'],[292.2,'idle']],t), walk:(inn>0&&inn<1)?(t-287.5)*1.5:0, seed:2,
   lip: lipAt(LIP.r2,t), expr:{brow:'neutral', eyes:'half', mouth:'smile', dead:true}, look:[4,0], blink:autoBlink(t,0.4)});
 const hug = clamp((t-288.4)/1.6), away = clamp((t-292)/2);
 rig('mu',{t, x:lerp(1250,840,hug)+lerp(0,420,away), y:1030, s:0.6, face: away>0.5? -1 : -1, pose:blendPose([[0,'idle'],[288.4,'hug'],[292,'idle'],[294.8,'hips']],t),
   walk:(hug>0&&hug<1)||(away>0&&away<1)? (t-288)*1.4:0, seed:3, lip: lipAt(LIP.m2,t)||lipAt(LIP.m3,t),
   expr: t<295? {brow:'raised', mouth:'smile'} : {brow:'worried', mouth:'frown'}, look:[-4,0], blink:autoBlink(t,0.9)});
 $('br').setAttribute('transform',`translate(${1700 + (t>288.5? Math.sin(t*22)*3 : 0)},1030) scale(0.55)`);
 camera(t<293? 1.0 : lerp(1.0,1.35,ease(clamp((t-293)/3))), t<293? 960 : lerp(960,900,clamp((t-293)/3)), t<293? 540 : 600);""",
     rain=False, vig=0.5, flashmul=0)

# ---------------------------------------------------------------------------------------------- N1: night at home, the mirror turns late (Mummy rigged)
night_cast = (f'<g id="brn" transform="translate(300,1030) scale(0.55)">{bruno("growl")}</g>'
              + f'<g id="rsil" filter="url(#silh)"><g transform="translate(980,1040) scale(0.62)">{__import__("cast").rohan("neutral")}</g></g>'
              + f'<g id="rturn" style="display:none"><g transform="translate(980,1040) scale(0.62)">{__import__("cast").rohan("cold", ROHAN_COLD)}</g></g>'
              + rig2.rig_mummy("mun"))
n1 = (f'<g filter="url(#grade)">{film.home_n}{film.mirror}{night_cast}</g>'
      + '<g id="ndark">' + darkness([(980, 460, 260, 320), (1500, 650, 260, 340), (1690, 380, 220, 220)], op=0.9) + '</g>'
      + '<g id="mlight"></g>' + glow(1690, 380, 260, "#7f95c0", 0.25))
shot("N1", 1300.0, 1328.0, n1, """$('brn').setAttribute('transform',`translate(${300 + (t<1306? Math.sin(t*22)*3 : 0)},1030) scale(0.55)`);
 const mi = clamp((t-1305.5)/2.5); const mx = lerp(2100,1500,ease(mi));
 rig('mun',{t, x:mx, y:1020, s:0.6, face:-1, pose:blendPose([[0,'idle'],[1306,'phone']],t), walk:(mi>0&&mi<1)?(t-1305.5)*1.3:0, seed:3,
   lip: lipAt(LIP.mh1,t), expr:{brow:'worried', mouth:'frown', eyes: t>1318.4? 'wide':'open'}, look:[-5,0], blink:autoBlink(t,0.6)});
 $('mlight').innerHTML = t>1305.5? `<ellipse cx="${mx-40}" cy="660" rx="230" ry="300" fill="url(#under)"/>` : '';
 const turned = t>1317.6; $('rsil').style.display = turned?'none':''; $('rturn').style.display = turned?'':'none';
 const late = t>1318.4; $('mface').style.display = late?'none':''; $('mback').style.display = late?'':'none';
 camera(t<1317? lerp(1.0,1.15,clamp(lt/17)) : lerp(1.15,1.6,ease(clamp((t-1317)/3))), t<1317? 1100 : lerp(1100,980,clamp((t-1317)/3)), t<1317? 560 : lerp(560,480,clamp((t-1317)/3)));""",
     rain=False, vig=0.95, flashmul=0)

keep("S12a"); keep("S12b")

# ---------------------------------------------------------------------------------------------- S12c: the real Rohan left behind (3D, the 00 coach leaves)
BUILD_LEAVE = r"""
scene.background = new THREE.Color(0x05070f); scene.fog = new THREE.FogExp2(0x0b1226, 0.05);
scene.add(new THREE.AmbientLight(0x5a6aa0, 0.75));
const moon = new THREE.DirectionalLight(0x8aa0e0, 0.5); moon.position.set(3, 8, 6); scene.add(moon);
const tube = new THREE.PointLight(0xe0f07a, 26, 16, 1.3); tube.position.set(0, 3.4, 2.5); scene.add(tube);
T.platform(scene, {}); const rails = T.rails(scene); rails.position.z = -1.8;
const train = T.grp(scene, 0, 0, -1.8);
T.coachExterior(train, -22.6, {lit:'dark', body:0x22252f, stripe:0x3a3f4a, num:'01', numX:-7.5});
T.coachExterior(train, 0, {lit:'dark', body:0x22252f, stripe:0x3a3f4a, num:'00', numX:-7.5, eyes:true});
const tail = T.glowSprite(train, 'rgba(255,40,50,0.95)', 11.2, 1.2, 1.7, 1.2, 0.9);
window.set3D = function(t){
  const tt = Math.max(0, t-1.0); train.position.x = -0.5*1.1*tt*tt;
  scene.fog.density = 0.05 + Math.max(0, t-8)*0.01;
  T.setCam([1.0, 1.6, 6.6], [-0.5, 1.45, -1.5], 50); T.render(); return { P: T.project };
};"""
shot("S12c", 328.0, 341.0, RT("ro"), """window.shotJS = function(t){ const A = window.set3D(t);
  const run = clamp((t-1.2)/6.0); const x = lerp(1.5, -5.5, run*0.85), z = 0.9;
  const p = A.P([x, 0, z]); const s = p.h/830*1.02; const stopped = t>7.4;
  rig('ro',{t, x:p.x, y:p.y, s, face:-1, pose:blendPose([[0,'bang'],[1.2,'reach'],[7.4,'cry']],t), walk:(run>0&&run<1)?(t-1.2)*2.2:0, seed:2,
    lip: t<7.4 ? ((Math.floor(t*5)%2)?'scream':'O') : null, expr:{brow:'worried', eyes: stopped?'half':'wide', mouth: stopped?'frown':'scream', tears:true, sweat:true},
    look:[-6,0], blink:false, nod: stopped? 14 : 0});
};""", kind="3d", build=BUILD_LEAVE, off=328.0, rain=True, vig=0.9, flashmul=0)

# ---------------------------------------------------------------------------------------------- S13: the loop — Nisha, and Rohan on the bench with a woman's voice
loop = plat_bg(extra=rig2.rig_nisha("ni") + f'<g transform="translate(1440,792) scale(0.5)">{nakalchi()}</g><g transform="translate(1600,792) scale(0.5)">{nakalchi()}</g>'
               + RT("rt", film.ROHAN_TRAP), holes=[(1060, 260, 560, 520), (380, 560, 300, 380), (1520, 560, 240, 320)], after='<g id="hl2"></g>')
shot("S13", 341.0, 356.0, loop, """const u=clamp(lt/15);
 $('hl2').innerHTML = t<344.5 ? `<ellipse cx="${lerp(-300,200,clamp((t-341)/3))}" cy="560" rx="700" ry="500" fill="url(#hlg)" opacity="${1-clamp((t-343.5)/1)}"/>` : '';
 const step = clamp((t-343.6)/1.0);
 rig('ni',{t, x: lerp(260,380,step) + (t>353.2? lerp(0,90,clamp((t-353.2)/2)):0), y:800, s:0.62, face:1, pose:blendPose([[0,'idle'],[349.2,'worried']],t),
   walk:(step>0&&step<1)||(t>353.2&&t<355.2)?(t-343)*1.3:0, seed:4, expr:{brow:'worried', mouth: t>349.2?'O':'rest', eyes: t>349.2?'wide':'open'}, look:[6,0], blink:autoBlink(t,0.3)});
 rig('rt',{t, x:1520, y:855, s:0.5, face:-1, pose:blendPose([[0,'sit'],[349.0,'beckon']],t), seed:6,
   lip: lipAt(LIP.w1,t), expr:{brow:'neutral', eyes:'open', mouth:'rest', dead:true}, look:[-6,0], blink:false});
 camera(t<347? 1.1 : lerp(1.1,2.0,ease(clamp((t-347)/3))), t<347? lerp(500,700,u) : lerp(700,1520,ease(clamp((t-347)/3))), t<347? 540 : lerp(540,470,clamp((t-347)/3)));""", flick=True)
keep("S14")

# ------------------------------------------------------------------------------------------------ build pages + full timeline
MODULE = film2.MODULE
EXTRA_SET_DEFS = ""
for sh in SHOTS:
    pre = rig.rig_js() + "const LIP=" + json.dumps(LIP) + ";"
    if sh["kind"] == "3d":
        pg = film.page(dict(sh, js="window.shotJS(t);")).replace("url(fonts/", "url(../fonts/")
        pg = pg.replace('<div id="cam">', '<canvas id="gl" style="position:absolute;left:0;top:0"></canvas><div id="cam">', 1)
        d = sh["js"].replace("window.shotJS = function(t){", "window.shotJS = function(t){ t = t - %s;" % sh["off"])
        pg = pg.replace("<script>", MODULE.replace("%BUILD%", sh["build"]) + "<script>" + pre + d, 1)
    else:
        pg = film.page(sh).replace("url(fonts/", "url(../fonts/")
        pg = pg.replace("<script>", "<script>" + pre, 1)
    (OUT / f'{sh["id"]}.html').write_text(pg)

SEGF = [(0, 107), (1000, 1044), (107, 128), (1100, 1125), (128, 198), (1200, 1220), (198, 305), (1300, 1328), (305, 369)]
def O(td):
    acc = 0.0
    for a, b in SEGF:
        if a <= td < b or (td == b and (a, b) == SEGF[-1]): return acc + td - a
        acc += b - a
    return None
first = json.load(open(HERE / "timeline2.json"))["shots"]
allshots = [dict(s, out0=O(s["t0"])) for s in first] + [dict(id=s["id"], t0=s["t0"], t1=s["t1"], out0=O(s["t0"]), kind=s["kind"]) for s in SHOTS]
tl = dict(segments=SEGF, out_total=sum(b - a for a, b in SEGF), total=sum(b - a for a, b in SEGF), shots=allshots,
          vo=[(v, t, O(t)) for v, t in film2.VO if O(t) is not None], lightning=[(l, O(l)) for l in film.LIGHTNING if O(l) is not None])
json.dump(tl, open(HERE / "timelineF.json", "w"), ensure_ascii=False, indent=1)
print(len(SHOTS), "second-half shots; film", tl["out_total"], "s")
