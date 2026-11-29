
// ——— भाग 2 extra regions ———
reg('bShirt', '#7a3646', { ow: 4 }); reg('bTrou', '#3b3f4d', { ow: 4 }); reg('bSkin', '#c98d68', { ow: 4 }); reg('bHead', '#c98d68', { ow: 4.5, head: 'bittu', shade: 0 }); reg('bHair', '#17110f', { ow: 4 });
reg('cake', '#f4e3c3', { ow: 3.5 }); reg('icing', '#f29ab8', { ow: 3 }); reg('candle', '#9fd0f0', { ow: 2 }); reg('flame', '#ffd24a', { ow: 0, shade: 0, glow: 1 });
reg('road', '#2b2d34', { ow: 0, shade: 0 }); reg('roadline', '#d8d6cf', { ow: 0, shade: 0 }); reg('curb', '#8d8b85', { ow: 3 }); reg('pole', '#55585f', { ow: 3 }); reg('slamp', '#ffe7a8', { ow: 0, shade: 0, glow: 1 });
reg('chit', '#fff8e6', { ow: 2.5, shade: 0 });

// the cast (seated) — Rohan's two seated versions are not needed in भाग 2; he is on his feet (rig) throughout
function rohan(p, o = {}) { return { g: G(p), head: G(p), r: 0.13 }; }
// a jointed person rig: hips → legs/knees, torso → arms/elbows, head. pal = the region names for this person.
const PAL_R = { shirt: 'shirt', trou: 'trou', skin: 'rSkin', head: 'rHead', hair: 'rHair', shoe: 'shoe' };
const PAL_B = { shirt: 'bShirt', trou: 'bTrou', skin: 'bSkin', head: 'bHead', hair: 'bHair', shoe: 'shoe' };
function personRig(p, P = PAL_R, curly = 0) {
  const root = G(p), hips = G(root, 0, 0.92, 0), legs = {}, arms = {};
  ball(hips, P.trou, 0, 0, 0, 0.165, 1.05, 0.6, 0.85);
  for (const s of [-1, 1]) {
    const hj = G(hips, s * 0.09, 0, 0); limb(hj, P.trou, V(0, 0, 0), V(0, -0.44, 0), 0.072);
    const kj = G(hj, 0, -0.44, 0); limb(kj, P.trou, V(0, 0, 0), V(0, -0.4, 0), 0.06); ball(kj, P.shoe, 0, -0.44, 0.05, 0.066, 0.9, 0.6, 1.6);
    legs[s] = { hj, kj };
  }
  const tor = G(hips, 0, 0.04, 0);
  const t1 = limb(tor, P.shirt, V(0, 0.08, -0.01), V(0, 0.42, 0), 0.15); t1.scale.set(1.2, 1, 0.82);
  limb(tor, P.skin, V(0, 0.46, 0), V(0, 0.58, 0.01), 0.045); ball(tor, P.shirt, 0, 0.505, 0, 0.1, 1.5, 0.45, 1.15);
  const hd = G(tor, 0, 0.71, 0.02);
  ball(hd, P.head, 0, 0, 0, 0.13); for (const s of [-1, 1]) ball(hd, P.head, s * 0.127, -0.005, -0.005, 0.028, 0.55, 1, 1);
  const hair = add(M(new THREE.SphereGeometry(0.139, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.5), P.hair), 0, 0.01, -0.012, hd); hair.rotation.x = -0.55;
  if (curly) for (const [x, y, z] of [[-0.07, 0.11, 0.06], [0.0, 0.13, 0.07], [0.07, 0.11, 0.06], [-0.1, 0.06, 0.07], [0.1, 0.06, 0.07]]) ball(hd, P.hair, x, y, z, 0.04);
  else ball(hd, P.hair, 0.025, 0.095, 0.06, 0.075, 1.45, 0.5, 0.95);
  for (const s of [-1, 1]) {
    const sj = G(tor, s * 0.21, 0.4, 0); limb(sj, P.shirt, V(0, 0, 0), V(0, -0.27, 0), 0.056);
    const ej = G(sj, 0, -0.27, 0); limb(ej, P.shirt, V(0, 0, 0), V(0, -0.08, 0), 0.05); limb(ej, P.skin, V(0, -0.08, 0), V(0, -0.24, 0), 0.04);
    hand3(ej, P.skin, V(0, -0.24, 0), V(0, -1, 0), V(0, 0, 1), -s, 'grip');
    arms[s] = { sj, ej };
  }
  let phone = null;
  { phone = G(arms[1].ej, 0, -0.27, 0.02); boxm(phone, 'phone', -0.036, -0.075, -0.005, 0.036, 0.075, 0.005); phone.visible = false; }
  return { g: root, root, hips, tor, head: hd, r: 0.13, legs, arms, phone };
}
// modes: run | scared | stand | walk | hold (arms out, holding the tiffin) | walkhold | phone (right hand at his ear) | sit | sithold
function poseRig(Rg, mode, t) {
  const walk = mode === 'walk' || mode === 'walkhold', run = mode === 'run', sit = mode === 'sit' || mode === 'sithold';
  const f = run ? 2.3 : 1.5, ph = t * Math.PI * 2 * f;
  Rg.hips.position.y = sit ? 0.47 : 0.92 + (run ? 0.045 * Math.abs(Math.sin(ph)) : walk ? 0.02 * Math.abs(Math.sin(ph)) : mode === 'scared' ? -0.02 + 0.008 * Math.sin(t * 10) : 0);
  Rg.tor.rotation.x = run ? 0.3 : sit ? 0.12 : mode === 'scared' ? 0.06 + 0.025 * Math.sin(t * 10) : 0.04;
  for (const s of [-1, 1]) {
    const a = Math.sin(ph + (s > 0 ? 0 : Math.PI)), L = Rg.legs[s], A = Rg.arms[s];
    if (sit) { L.hj.rotation.x = -1.5; L.kj.rotation.x = 1.45; }
    else if (run || walk) { L.hj.rotation.x = -(run ? 0.8 : 0.42) * a; L.kj.rotation.x = run ? 0.25 + 1.05 * Math.max(0, -a) : 0.08 + 0.5 * Math.max(0, -a); }
    else { L.hj.rotation.x = s > 0 ? -0.05 : 0.04; L.kj.rotation.x = 0.04; }
    const hold = mode === 'hold' || mode === 'walkhold' || mode === 'sithold';
    if (run) { A.sj.rotation.set(0.85 * a, 0, s * 0.12); A.ej.rotation.set(-1.35, 0, 0); }
    else if (mode === 'scared') { A.sj.rotation.set(-0.35, 0, s * 0.3); A.ej.rotation.set(-1.75, 0, 0); }
    else if (hold) { A.sj.rotation.set(-0.75, 0, s * 0.05); A.ej.rotation.set(-0.75, 0, 0); }
    else if (mode === 'phone' && s > 0) { A.sj.rotation.set(-0.25, 0, 2.4); A.ej.rotation.set(0, 0, 1.75); }
    else if (sit) { A.sj.rotation.set(-0.35, 0, s * 0.1); A.ej.rotation.set(-1.0, 0, 0); }
    else { A.sj.rotation.set(walk ? 0.3 * a : 0.04, 0, s * 0.12); A.ej.rotation.set(-0.2, 0, 0); }
  }
  if (Rg.phone) Rg.phone.visible = mode === 'phone';
  Rg.head.rotation.x = run ? -0.22 : sit ? 0.12 : -0.04;
}
// Maa (the old woman): white saree, the pallu over her head, grey hair, round glasses, the steel tiffin on her lap / at her chest
function maa(p, o = {}) {
  const g = G(p), st = !!o.stand, dy = st ? 0.3 : 0;
  if (st) { const sk = cylm(g, 'saree', 0, 0.47, 0, 0.17, 0.25, 0.94, 26); sk.scale.set(1, 1, 0.85); for (const s of [-1, 1]) ball(g, 'chappal', s * 0.08, 0.025, 0.12, 0.05, 0.9, 0.45, 1.6); }
  else {
    ball(g, 'saree', 0, 0.52, 0.12, 0.2, 1, 0.48, 1.45);
    const sk = cylm(g, 'saree', 0, 0.25, 0.33, 0.16, 0.2, 0.46, 22); sk.scale.set(1.15, 1, 0.55);
    for (const s of [-1, 1]) ball(g, 'chappal', s * 0.08, 0.025, 0.42, 0.05, 0.9, 0.45, 1.6);
  }
  const tor = limb(g, 'saree', V(0, 0.6 + dy, -0.02), V(0, 0.88 + dy, 0), 0.14); tor.scale.set(1.15, 1, 0.85);
  limb(g, 'mSkin', V(0, 0.93 + dy, 0), V(0, 1.04 + dy, 0.01), 0.04);
  const hd = G(g, 0, 1.15 + dy, 0.03);
  ball(hd, 'mHead', 0, 0, 0, 0.12);
  add(M(new THREE.SphereGeometry(0.124, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.42), 'mHair'), 0, 0.006, -0.004, hd).rotation.x = -0.12;
  add(M(new THREE.SphereGeometry(0.146, 30, 20, Math.PI * 0.78, Math.PI * 1.44, 0, Math.PI * 0.74), 'pallu', 1), 0, 0.004, -0.02, hd);
  for (const s of [-1, 1]) limb(g, 'pallu', V(s * 0.115, 1.12 + dy, 0.0), V(s * 0.17, 0.84 + dy, -0.01), 0.05);
  add(M(new THREE.CylinderGeometry(0.13, 0.26, 0.36, 28, 1, true, Math.PI * 0.36, Math.PI * 1.28), 'pallu', 1), 0, 0.9 + dy, -0.03, g);
  const tz = st ? 0.2 : 0.25, ty = st ? 0.78 : 0.62;
  for (const s of [-1, 1]) {
    const sh = V(s * 0.17, 0.88 + dy, 0), el = V(s * 0.2, (st ? 0.74 : 0.67), 0.1), hn = V(s * 0.085, ty + 0.05, tz);
    limb(g, 'saree', sh, el, 0.05); limb(g, 'mSkin', el, hn, 0.036);
    hand3(g, 'mSkin', hn, hn.clone().sub(el), V(0, 1, 0), s, 'grip', 0.9);
  }
  const tf = G(g, 0, ty, tz);   // the 3-tier steel tiffin
  for (let i = 0; i < 3; i++) cylm(tf, 'tiffin', 0, 0.05 + i * 0.066, 0, 0.068, 0.068, 0.06, 28);
  cylm(tf, 'tiffin', 0, 0.25, 0, 0.03, 0.06, 0.03, 20);
  add(M(new THREE.TorusGeometry(0.06, 0.007, 8, 22, Math.PI), 'tiffin'), 0, 0.27, 0, tf);
  return { g, head: hd, r: 0.12, tiffin: tf };
}

// a standalone tiffin (the 3-tier steel dabba); lying = on its side (the accident)
function tiffin(p) {
  const tf = G(p);
  for (let i = 0; i < 3; i++) cylm(tf, 'tiffin', 0, 0.05 + i * 0.066, 0, 0.068, 0.068, 0.06, 28);
  cylm(tf, 'tiffin', 0, 0.25, 0, 0.03, 0.06, 0.03, 20);
  add(M(new THREE.TorusGeometry(0.06, 0.007, 8, 22, Math.PI), 'tiffin'), 0, 0.27, 0, tf);
  return tf;
}
function cake(p) {   // a small cake with ONE candle
  const g = G(p); cylm(g, 'cake', 0, 0.035, 0, 0.085, 0.085, 0.07, 28); cylm(g, 'icing', 0, 0.072, 0, 0.087, 0.087, 0.012, 28);
  cylm(g, 'candle', 0, 0.11, 0, 0.006, 0.006, 0.065, 8); const fl = ball(g, 'flame', 0, 0.155, 0, 0.012, 0.8, 1.6, 0.8); g.userData.flame = fl;
  return g;
}
function road(p) {   // the flashback: a dark road outside the station at night, one streetlight
  const g = G(p);
  boxm(g, 'road', -6, -0.05, -20, 6, 0, 20);
  for (let z = -18; z < 18; z += 2.4) boxm(g, 'roadline', -0.07, 0, z, 0.07, 0.006, z + 1.2);
  boxm(g, 'curb', 3, 0, -20, 3.3, 0.15, 20);
  cylm(g, 'pole', 3.5, 2.5, -1.5, 0.06, 0.08, 5, 12); boxm(g, 'pole', 2.4, 4.9, -1.6, 3.5, 5.0, -1.4); boxm(g, 'slamp', 2.3, 4.82, -1.7, 2.8, 4.9, -1.3);
  return g;
}
