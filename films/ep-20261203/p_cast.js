
// ═══════════════════════ शादी का अनजान मेहमान (Ep 16) — the cast ═══════════════════════
reg('rkKurta', '#e9b437', { ow: 4 }); reg('rkPaj', '#f3efe2', { ow: 4 }); reg('rkSkin', '#d9a27f', { ow: 4 }); reg('rkHead', '#d9a27f', { ow: 4.5, head: 'rinku', shade: 0 }); reg('rkHair', '#1b1412', { ow: 4 });
reg('uKurta', '#efe6cf', { ow: 4 }); reg('uShawl', '#3b3742', { ow: 4 }); reg('uShawlB', '#8b6a3a', { ow: 3 }); reg('uSkin', '#c98d68', { ow: 4 }); reg('uHead', '#c98d68', { ow: 4.5, head: 'uncle', shade: 0 }); reg('uHair', '#eeeae2', { ow: 3.5 });
reg('pKurta', '#efe3c4', { ow: 4 }); reg('pJacket', '#7b2433', { ow: 4 }); reg('pSkin', '#cf9a76', { ow: 4 }); reg('pHead', '#cf9a76', { ow: 4.5, head: 'papa', shade: 0 }); reg('pHair', '#77726c', { ow: 4 });
reg('bSaree', '#c2307a', { ow: 4 }); reg('bPallu', '#e2a23a', { ow: 4 }); reg('bwSkin', '#d39c78', { ow: 4 }); reg('bwHead', '#d39c78', { ow: 4.5, head: 'bua', shade: 0 }); reg('bwHair', '#211816', { ow: 4 });
reg('btShirt', '#2c3140', { ow: 4 }); reg('btTrou', '#7d7357', { ow: 4 }); reg('btSkin', '#c98d68', { ow: 4 }); reg('btHead', '#c98d68', { ow: 4.5, head: 'bunty', shade: 0 }); reg('btHair', '#17110f', { ow: 4 }); reg('btCap', '#d8432f', { ow: 4 });
reg('pjLehenga', '#c8233a', { ow: 4 }); reg('pjDupatta', '#e8505a', { ow: 4 }); reg('pjSkin', '#dcaa86', { ow: 4 }); reg('pjHead', '#dcaa86', { ow: 4.5, head: 'pooja', shade: 0 }); reg('pjHair', '#1a1210', { ow: 4 }); reg('gold', '#e8b93a', { ow: 2.5 });
reg('cam', '#24262d', { ow: 3.5 }); reg('lens', '#4b5160', { ow: 3 }); reg('thali', '#cdd3db', { ow: 3 });
reg('rice', '#fbf5df', { ow: 2.5 }); reg('paneer', '#e7873b', { ow: 2.5 }); reg('dal', '#f0c541', { ow: 2.5 }); reg('puri', '#c98a3e', { ow: 2.5 }); reg('jamun', '#6b2a1c', { ow: 2.5 }); reg('sabzi', '#6f9a3a', { ow: 2.5 });
reg('bdFloor', '#d9c9a6', { ow: 0, shade: 0 }); reg('bdWall', '#f3d58a', { ow: 0, shade: 0 });

// a jointed person (same joints as personRig from Ep 15, so poseRig works) + costume options:
// o.kurta = long kurta to the knees · o.jacket = Nehru jacket · o.shawl = wrapped shawl · o.belly
// o.hair: 'side' (puff) | 'old' (white sides, thin top) | 'cap' (backwards cap) · o.cam = DSLR at the chest
function person(p, P, o = {}) {
  const root = G(p), hips = G(root, 0, 0.92, 0), legs = {}, arms = {};
  ball(hips, P.trou, 0, 0, 0, 0.165, 1.05, 0.6, 0.85);
  for (const s of [-1, 1]) {
    const hj = G(hips, s * 0.09, 0, 0); limb(hj, P.trou, V(0, 0, 0), V(0, -0.44, 0), 0.072);
    const kj = G(hj, 0, -0.44, 0); limb(kj, P.trou, V(0, 0, 0), V(0, -0.4, 0), 0.06); ball(kj, P.shoe || 'shoe', 0, -0.44, 0.05, 0.066, 0.9, 0.6, 1.6);
    legs[s] = { hj, kj };
  }
  const tor = G(hips, 0, 0.04, 0);
  const t1 = limb(tor, P.shirt, V(0, 0.08, -0.01), V(0, 0.42, 0), 0.15); t1.scale.set(1.2, 1, o.belly ? 1.0 : 0.82);
  if (o.belly) ball(tor, o.jacket ? P.jacket : P.shirt, 0, 0.14, 0.04, 0.17, 1.12, 1, 1.02);
  if (o.kurta) { const k = cylm(tor, P.shirt, 0, -0.2, 0, 0.19, 0.235, 0.46, 26); k.scale.set(1.05, 1, 0.82); }
  if (o.jacket) { const j = limb(tor, P.jacket, V(0, 0.02, -0.01), V(0, 0.42, 0), 0.158); j.scale.set(1.22, 1, o.belly ? 1.04 : 0.86);
    for (let i = 0; i < 4; i++) ball(tor, 'gold', 0, 0.38 - i * 0.085, o.belly ? 0.205 : 0.142, 0.012); }
  limb(tor, P.skin, V(0, 0.46, 0), V(0, 0.58, 0.01), 0.045); ball(tor, o.shawl ? P.shawl : o.jacket ? P.jacket : P.shirt, 0, 0.505, 0, 0.1, 1.5, 0.45, 1.15);
  if (o.shawl) {
    const sw = limb(tor, P.shawl, V(0, 0.02, -0.01), V(0, 0.44, 0), 0.172); sw.scale.set(1.25, 1, 0.92);
    ball(tor, P.shawl, 0, 0.47, 0, 0.13, 1.85, 0.62, 1.2);
  }
  const hd = G(tor, 0, 0.71, 0.02);
  ball(hd, P.head, 0, 0, 0, 0.13); for (const s of [-1, 1]) ball(hd, P.head, s * 0.127, -0.005, -0.005, 0.028, 0.55, 1, 1);
  const hs = o.hair || 'side';
  if (hs === 'old') {
    add(M(new THREE.SphereGeometry(0.139, 26, 18, Math.PI * 0.9, Math.PI * 1.2, Math.PI * 0.3, Math.PI * 0.36), P.hair, 1), 0, 0.0, -0.01, hd);
    ball(hd, P.hair, 0, 0.112, -0.07, 0.05, 1.5, 0.3, 1.0);
  } else {
    const hair = add(M(new THREE.SphereGeometry(0.139, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.5), P.hair), 0, 0.01, -0.012, hd); hair.rotation.x = -0.55;
    if (hs === 'side') ball(hd, P.hair, 0.025, 0.095, 0.06, 0.075, 1.45, 0.5, 0.95);
    if (hs === 'cap') { const c = add(M(new THREE.SphereGeometry(0.145, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.45), 'btCap'), 0, 0.025, 0, hd); c.rotation.x = -0.2;
      const br = boxm(hd, 'btCap', -0.07, 0.09, -0.25, 0.07, 0.105, -0.12); br.rotation.x = -0.2; }
  }
  for (const s of [-1, 1]) {
    const sj = G(tor, s * 0.21, 0.4, 0); limb(sj, o.shawl ? P.shawl : o.jacket ? P.shirt : P.shirt, V(0, 0, 0), V(0, -0.27, 0), o.shawl ? 0.066 : 0.056);
    const ej = G(sj, 0, -0.27, 0); limb(ej, o.shawl ? P.shawl : P.shirt, V(0, 0, 0), V(0, -0.08, 0), 0.05); limb(ej, P.skin, V(0, -0.08, 0), V(0, -0.24, 0), 0.04);
    hand3(ej, P.skin, V(0, -0.24, 0), V(0, -1, 0), V(0, 0, 1), -s, 'grip');
    arms[s] = { sj, ej };
  }
  let cam3 = null;
  if (o.cam) { cam3 = G(tor, 0, 0.2, 0.38); boxm(cam3, 'cam', -0.08, -0.05, -0.03, 0.08, 0.05, 0.05); const l = cylm(cam3, 'lens', 0, 0, 0.1, 0.04, 0.045, 0.1, 20); l.rotation.x = Math.PI / 2;
    boxm(cam3, 'cam', -0.075, 0.05, -0.02, -0.03, 0.075, 0.03); }
  return { g: root, root, hips, tor, head: hd, r: 0.13, legs, arms, cam3 };
}
// a woman in a saree / lehenga (from maa() in Ep 15): o.hood = dupatta over the head, o.bun, o.flare (lehenga), o.necklace, o.bangles
function woman(p, P, o = {}) {
  const g = G(p), dy = 0.3;
  const sk = cylm(g, P.saree, 0, 0.47, 0, 0.17, o.flare ? 0.34 : 0.25, 0.94, 26); sk.scale.set(1, 1, 0.85);
  if (o.flare) cylm(g, 'gold', 0, 0.035, 0, 0.345, 0.345, 0.05, 28).scale.set(1, 1, 0.85);
  for (const s of [-1, 1]) ball(g, 'chappal', s * 0.08, 0.025, 0.12, 0.05, 0.9, 0.45, 1.6);
  const tor = limb(g, P.saree, V(0, 0.6 + dy, -0.02), V(0, 0.88 + dy, 0), 0.14); tor.scale.set(1.15, 1, 0.85);
  limb(g, P.skin, V(0, 0.93 + dy, 0), V(0, 1.04 + dy, 0.01), 0.04);
  if (o.necklace) { const n = add(M(new THREE.TorusGeometry(0.07, 0.014, 8, 26), 'gold'), 0, 0.985 + dy, 0.03, g); n.rotation.x = Math.PI / 2 + 0.45; }
  const hd = G(g, 0, 1.15 + dy, 0.03);
  ball(hd, P.head, 0, 0, 0, 0.12);
  add(M(new THREE.SphereGeometry(0.126, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.46), P.hair), 0, 0.008, -0.01, hd).rotation.x = -0.5;
  if (o.bun) ball(hd, P.hair, 0, 0.02, -0.13, 0.062, 1.1, 1, 0.9);
  if (o.hood) add(M(new THREE.SphereGeometry(0.146, 30, 20, Math.PI * 0.78, Math.PI * 1.44, 0, Math.PI * 0.74), P.pallu, 1), 0, 0.004, -0.02, hd);
  for (const s of [-1, 1]) if (o.hood || s < 0) limb(g, P.pallu, V(s * 0.115, (o.hood ? 1.12 : 0.9) + dy, 0.0), V(s * 0.17, 0.62 + dy, -0.01), 0.05);
  add(M(new THREE.CylinderGeometry(0.13, 0.22, 0.32, 28, 1, true, Math.PI * 0.36, Math.PI * 1.28), P.pallu, 1), 0, 0.9 + dy, -0.03, g);
  const tz = 0.2, ty = 0.78;
  for (const s of [-1, 1]) {
    const sh = V(s * 0.17, 0.88 + dy, 0), el = V(s * 0.2, 0.74, 0.1), hn = V(s * 0.06, ty + 0.05, tz);
    limb(g, P.saree, sh, el, 0.048); limb(g, P.skin, el, hn, 0.034);
    if (o.bangles) for (let i = 0; i < 3; i++) { const b = add(M(new THREE.TorusGeometry(0.04, 0.008, 6, 16), 'gold'), 0, 0, 0, g); b.position.copy(el.clone().lerp(hn, 0.55 + i * 0.12)); b.lookAt(hn); }
    hand3(g, P.skin, hn, hn.clone().sub(el), V(0, 1, 0), s, 'grip', 0.9);
  }
  return { g, head: hd, r: 0.12 };
}
// the steel thali piled high: rice, paneer, dal, puri, gulab jamun, sabzi
function thali(p) {
  const g = G(p); cylm(g, 'thali', 0, 0, 0, 0.15, 0.14, 0.016, 30);
  ball(g, 'rice', -0.04, 0.03, -0.03, 0.06, 1.2, 0.6, 1);
  for (const [x, z] of [[0.05, -0.05], [0.09, -0.01], [0.04, 0.0]]) boxm(g, 'paneer', x - 0.016, 0.01, z - 0.016, x + 0.016, 0.042, z + 0.016);
  cylm(g, 'dal', 0.07, 0.025, 0.07, 0.04, 0.035, 0.03, 18); ball(g, 'puri', -0.06, 0.02, 0.07, 0.05, 1.2, 0.25, 1);
  ball(g, 'jamun', 0.0, 0.03, 0.08, 0.02); ball(g, 'jamun', 0.028, 0.03, 0.1, 0.02); ball(g, 'sabzi', -0.09, 0.025, -0.0, 0.03, 1.3, 0.6, 1);
  return g;
}
