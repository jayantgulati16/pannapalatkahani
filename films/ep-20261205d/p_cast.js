
// ═══════════════════════ शादी का अनजान मेहमान (Ep 16) — the cast, v2 (Jayant 2 Dec: "character aur achhe banao") ═══════════════════════
// palette
reg('rkKurta', '#f0b93a', { ow: 4 }); reg('rkTrim', '#8e2238', { ow: 3 }); reg('rkPaj', '#f6f1e4', { ow: 4 }); reg('rkSkin', '#d9a27f', { ow: 4 }); reg('rkHead', '#d9a27f', { ow: 4.5, head: 'rinku', shade: 0 }); reg('rkHair', '#1b1412', { ow: 4 });
reg('uKurta', '#efe6cf', { ow: 4 }); reg('uShawl', '#34313b', { ow: 4 }); reg('uShawlB', '#a3342c', { ow: 3 }); reg('uSkin', '#c48a66', { ow: 4 }); reg('uHead', '#c48a66', { ow: 4.5, head: 'uncle', shade: 0 }); reg('uHair', '#f2efe8', { ow: 3.5 });
reg('pKurta', '#f1e6c8', { ow: 4 }); reg('pJacket', '#7b2433', { ow: 4 }); reg('pSkin', '#cf9a76', { ow: 4 }); reg('pHead', '#cf9a76', { ow: 4.5, head: 'papa', shade: 0 }); reg('pHair', '#2a2320', { ow: 4 }); reg('pGrey', '#b9b4ad', { ow: 3 });
reg('safa', '#ee7d1e', { ow: 4 }); reg('safa2', '#d8342c', { ow: 3.5 }); reg('pocket', '#f2c94c', { ow: 2.5 });
reg('bSaree', '#c2307a', { ow: 4 }); reg('bPallu', '#e2a23a', { ow: 4 }); reg('bwSkin', '#d39c78', { ow: 4 }); reg('bwHead', '#d39c78', { ow: 4.5, head: 'bua', shade: 0 }); reg('bwHair', '#211816', { ow: 4 }); reg('gajra', '#fbf8ee', { ow: 2.5 }); reg('purse', '#2f8a7a', { ow: 3.5 });
reg('btShirt', '#2c3140', { ow: 4 }); reg('btVest', '#9a8a5c', { ow: 4 }); reg('btTrou', '#3f4656', { ow: 4 }); reg('btSkin', '#c98d68', { ow: 4 }); reg('btHead', '#c98d68', { ow: 4.5, head: 'bunty', shade: 0 }); reg('btHair', '#17110f', { ow: 4 }); reg('btCap', '#d8432f', { ow: 4 });
reg('pjLehenga', '#c8233a', { ow: 4 }); reg('pjDupatta', '#e8505a', { ow: 4 }); reg('pjSkin', '#dcaa86', { ow: 4 }); reg('pjHead', '#dcaa86', { ow: 4.5, head: 'pooja', shade: 0 }); reg('pjHair', '#1a1210', { ow: 4 }); reg('gold', '#e8b93a', { ow: 2.5 });
reg('jutti', '#b5822f', { ow: 3 }); reg('cam', '#24262d', { ow: 3.5 }); reg('lens', '#4b5160', { ow: 3 }); reg('lensG', '#7fb0d8', { ow: 2, shade: 0 }); reg('thali', '#cdd3db', { ow: 3 });
reg('rice', '#fbf5df', { ow: 2.5 }); reg('paneer', '#e7873b', { ow: 2.5 }); reg('dal', '#f0c541', { ow: 2.5 }); reg('puri', '#c98a3e', { ow: 2.5 }); reg('jamun', '#6b2a1c', { ow: 2.5 }); reg('sabzi', '#6f9a3a', { ow: 2.5 });
// pandal (the wedding tent)
reg('carpet', '#a8283a', { ow: 0, shade: 0 }); reg('drapeA', '#f7ecd2', { ow: 2.5 }); reg('drapeB', '#eebc9c', { ow: 2.5 }); reg('genda', '#f29a1f', { ow: 2 }); reg('genda2', '#f7d23c', { ow: 2 });
reg('fairy', '#fff4c2', { ow: 0, shade: 0, glow: 1 }); reg('leaf', '#4f8a3a', { ow: 2 });

const open3 = (p, name, x, y, z, r0, r1, h, n = 26) => add(M(new THREE.CylinderGeometry(r0, r1, h, n, 1, true), name), x, y, z, p);   // a band (front faces only: no lid)
function jutti(p, name, z = 0.05) { const g = G(p, 0, -0.44, z); ball(g, name, 0, 0, 0, 0.062, 0.85, 0.55, 1.6); const tip = add(M(new THREE.ConeGeometry(0.03, 0.07, 12), name), 0, 0.012, 0.11, g); tip.rotation.x = Math.PI / 2 + 0.5; return g; }

// a jointed person: hips → legs/knees, torso → arms/elbows, head. o = costume + build:
//  build: o.wide, o.belly, o.thin, o.hunch, head shape o.hs = [sx, sy, sz], o.jaw
//  costume: o.kurta (+P.trim colour band, placket, collar), o.jacket, o.shawl, o.vest, o.stole, o.safa, o.hair: quiff|side|old|cap
function person(p, P, o = {}) {
  const root = G(p), hips = G(root, 0, 0.92, 0), legs = {}, arms = {};
  const wd = o.wide ? 1.12 : o.thin ? 0.9 : 1;
  ball(hips, P.trou, 0, 0, 0, 0.165, 1.05 * wd, 0.6, 0.85);
  for (const s of [-1, 1]) {
    const hj = G(hips, s * 0.09, 0, 0); limb(hj, P.trou, V(0, 0, 0), V(0, -0.44, 0), o.thin ? 0.062 : 0.072);
    const kj = G(hj, 0, -0.44, 0); limb(kj, P.trou, V(0, 0, 0), V(0, -0.4, 0), o.thin ? 0.052 : 0.06);
    if (P.shoe === 'jutti') jutti(kj, 'jutti'); else ball(kj, P.shoe || 'shoe', 0, -0.44, 0.05, 0.066, 0.9, 0.6, 1.6);
    legs[s] = { hj, kj };
  }
  const tor = G(hips, 0, 0.04, 0);
  const t1 = limb(tor, P.shirt, V(0, 0.08, -0.01), V(0, 0.42, 0), 0.15); t1.scale.set(1.2 * wd, 1, o.belly ? 1.0 : 0.82);
  if (o.belly) ball(tor, o.jacket ? P.jacket : o.vest ? P.vest : P.shirt, 0, 0.13, 0.045, 0.172, 1.14, 1, 1.05);
  if (o.kurta) {
    const k = cylm(tor, P.shirt, 0, -0.21, 0, 0.19 * wd, 0.24 * wd, 0.48, 28); k.scale.set(1.05, 1, o.belly ? 0.95 : 0.82);
    if (P.trim) open3(tor, P.trim, 0, -0.43, 0, 0.243 * wd, 0.244 * wd, 0.05, 28).scale.set(1.05, 1, o.belly ? 0.95 : 0.82);
  }
  if (o.kurta && P.trim && !o.jacket && !o.shawl) {   // placket + buttons
    boxm(tor, P.trim, -0.018, 0.2, 0.118, 0.018, 0.46, 0.13);
    for (let i = 0; i < 3; i++) ball(tor, 'gold', 0, 0.42 - i * 0.07, 0.132, 0.011);
  }
  if (o.jacket) { const j = limb(tor, P.jacket, V(0, 0.02, -0.01), V(0, 0.42, 0), 0.158); j.scale.set(1.22 * wd, 1, o.belly ? 1.04 : 0.86);
    for (let i = 0; i < 4; i++) ball(tor, 'gold', 0, 0.38 - i * 0.085, o.belly ? 0.2 : 0.142, 0.012);
    boxm(tor, 'pocket', -0.16, 0.36, o.belly ? 0.115 : 0.112, -0.1, 0.4, o.belly ? 0.15 : 0.13); }
  if (o.vest) { const v = limb(tor, P.vest, V(0, 0.04, -0.01), V(0, 0.4, 0), 0.158); v.scale.set(1.22 * wd, 1, 0.88);
    if (o.pockets !== false) for (const s of [-1, 1]) for (const y of [0.12, 0.28]) boxm(tor, P.vest, s * 0.1 - 0.04, y - 0.04, 0.12, s * 0.1 + 0.04, y + 0.04, 0.145); }
  limb(tor, P.skin, V(0, 0.46, 0), V(0, 0.58, 0.01), 0.045);
  ball(tor, o.shawl ? P.shawl : o.jacket ? P.jacket : o.vest ? P.vest : P.shirt, 0, 0.505, 0, 0.1, 1.5 * wd, 0.45, 1.15);
  if (o.kurta && P.trim && !o.jacket && !o.shawl) open3(tor, P.trim, 0, 0.56, 0.005, 0.052, 0.058, 0.04, 18);
  if (o.shawl) {   // wrapped over both shoulders, falling to the hips; a red border band at the hem and round the neck
    const sw = limb(tor, P.shawl, V(0, 0.02, -0.01), V(0, 0.44, 0), 0.172); sw.scale.set(1.25, 1, 0.92);
    ball(tor, P.shawl, 0, 0.47, 0, 0.13, 1.85, 0.62, 1.2);
    open3(tor, P.shawlB, 0, -0.03, 0, 0.214, 0.214, 0.04).scale.set(1.25, 1, 0.92);
    const ring = add(M(new THREE.TorusGeometry(0.075, 0.018, 8, 22), P.shawlB), 0, 0.56, 0.0, tor); ring.rotation.x = Math.PI / 2 - 0.2;
  }
  if (o.stole) for (const s of [-1, 1]) {   // a stole round the neck, both ends hanging in front
    const st = boxm(tor, o.stole, s * 0.075 - 0.035, 0.08, 0.135, s * 0.075 + 0.035, 0.52, 0.15); st.rotation.z = s * 0.06;
    boxm(tor, 'gold', s * 0.075 - 0.037, 0.08, 0.137, s * 0.075 + 0.037, 0.11, 0.152);
  }
  if (o.hood) { const h = ball(tor, P.shirt, 0, 0.53, -0.1, 0.12, 1.4, 0.7, 0.8); for (const sg of [-1, 1]) limb(tor, P.cord || 'gold', V(sg * 0.04, 0.5, 0.14), V(sg * 0.05, 0.33, 0.15), 0.008); boxm(tor, P.pocket || P.shirt, -0.11, 0.1, 0.125, 0.11, 0.2, 0.15); }
  if (o.hunch) tor.rotation.x = 0.16;
  const hd = G(tor, 0, 0.71, 0.02); if (o.hs) hd.scale.set(...o.hs);
  ball(hd, P.head, 0, 0, 0, 0.13); for (const s of [-1, 1]) ball(hd, P.head, s * 0.127, -0.005, -0.005, 0.03, 0.55, 1, 1);
  if (o.jaw) ball(hd, P.head, 0, -0.06, 0.01, 0.1, 1.15, 0.7, 1.0);
  const hs = o.hair || 'side';
  if (hs === 'old') {   // bald dome, fluffy white tufts over the ears and round the back
    for (const [x, y, z, r] of [[-0.12, 0.0, -0.03, 0.05], [0.12, 0.0, -0.03, 0.05], [-0.1, 0.04, -0.08, 0.05], [0.1, 0.04, -0.08, 0.05], [-0.05, 0.02, -0.12, 0.05], [0.05, 0.02, -0.12, 0.05], [-0.13, 0.05, 0.0, 0.035], [0.13, 0.05, 0.0, 0.035]]) ball(hd, P.hair, x, y, z, r);
  } else {
    const hair = add(M(new THREE.SphereGeometry(0.139, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.5), P.hair), 0, 0.01, -0.012, hd); hair.rotation.x = -0.55;
    if (hs === 'quiff') {
      for (const [x, y, z, r, sx, sy, sz] of [[0.0, 0.1, 0.075, 0.07, 1.6, 0.55, 1.0], [0.05, 0.12, 0.05, 0.055, 1.2, 0.55, 1], [-0.06, 0.095, 0.08, 0.045, 1.1, 0.55, 1]]) ball(hd, P.hair, x, y, z, r, sx, sy, sz);
    }
    if (hs === 'messy') {   // a messy wavy mop: tufts on top, locks falling over the forehead and the ears
      for (const [x, y, z, r, sx, sy, sz] of [[0, 0.12, 0.02, 0.07, 1.6, 0.6, 1.3], [-0.07, 0.115, 0.05, 0.05, 1, 0.7, 1], [0.07, 0.12, 0.04, 0.05, 1, 0.7, 1], [0.0, 0.135, -0.05, 0.06, 1.4, 0.6, 1.2],
        [-0.05, 0.085, 0.105, 0.04, 1, 1.3, 0.6], [0.0, 0.08, 0.115, 0.042, 1, 1.4, 0.6], [0.055, 0.085, 0.105, 0.038, 1, 1.25, 0.6], [-0.1, 0.07, 0.07, 0.04, 0.8, 1.2, 0.9], [0.1, 0.07, 0.07, 0.04, 0.8, 1.2, 0.9],
        [-0.125, 0.02, 0.0, 0.04, 0.55, 1.4, 1.1], [0.125, 0.02, 0.0, 0.04, 0.55, 1.4, 1.1], [0.0, 0.05, -0.12, 0.07, 1.5, 1.1, 0.7], [-0.04, 0.155, 0.0, 0.03, 1, 1.4, 1], [0.05, 0.16, -0.02, 0.028, 1, 1.5, 1]]) ball(hd, P.hair, x, y, z, r, sx, sy, sz);
    }
    if (hs === 'side') { if (!o.safa) ball(hd, P.hair, 0.025, 0.095, 0.06, 0.075, 1.45, 0.5, 0.95); if (P.grey) for (const s of [-1, 1]) ball(hd, P.grey, s * 0.124, 0.02, -0.01, 0.04, 0.45, 1.1, 1.2); }
    if (hs === 'pony') {   // a teen girl: centre parting fringe + a high ponytail with a scrunchie
      for (const sg of [-1, 1]) ball(hd, P.hair, sg * 0.06, 0.1, 0.085, 0.06, 1.3, 0.45, 0.8);
      for (const sg of [-1, 1]) { ball(hd, P.hair, sg * 0.115, 0.0, 0.02, 0.045, 0.55, 1.4, 1.0); limb(hd, P.hair, V(sg * 0.112, -0.02, 0.05), V(sg * 0.12, -0.13, 0.06), 0.018); }
      ball(hd, P.scrunch || 'gold', 0, 0.09, -0.13, 0.03, 1.3, 1.3, 0.8);
      const pt = limb(hd, P.hair, V(0, 0.08, -0.15), V(0, -0.16, -0.21), 0.045); ball(hd, P.hair, 0, -0.17, -0.21, 0.04, 1, 1.3, 1);
    }
    if (hs === 'cap') { const c = add(M(new THREE.SphereGeometry(0.145, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.45), 'btCap'), 0, 0.025, 0, hd); c.rotation.x = -0.2;
      const br = boxm(hd, 'btCap', -0.07, 0.09, -0.25, 0.07, 0.105, -0.12); br.rotation.x = -0.2;
      for (const s of [-1, 1]) ball(hd, P.hair, s * 0.13, 0.02, 0.01, 0.035, 0.6, 1, 1); }
  }
  if (o.safa) {   // a safa: wrapped bands (saffron/red), a fan crest at the side, a tail down the back
    for (let i = 0; i < 4; i++) { const b = add(M(new THREE.TorusGeometry(0.128 - i * 0.012, 0.03, 10, 26), i % 2 ? (P.safa2 || 'safa2') : (P.safa || 'safa')), 0, 0.06 + i * 0.035, -0.01, hd); b.rotation.x = Math.PI / 2 + 0.12; }
    ball(hd, P.safa || 'safa', 0, 0.1, -0.01, 0.12, 1, 0.55, 1);
    const tail = boxm(hd, P.safa || 'safa', -0.035, -0.36, -0.175, 0.035, 0.0, -0.158); tail.rotation.x = 0.1;
  }
  for (const s of [-1, 1]) {
    const sj = G(tor, s * 0.21 * wd, 0.4, 0), sleeve = o.shawl ? P.shawl : P.shirt;
    let ej;
    if (o.short) {   // t-shirt: short sleeve, bare upper arm
      limb(sj, P.skin, V(0, 0, 0), V(0, -0.27, 0), 0.043); const sl = limb(sj, sleeve, V(0, 0.02, 0), V(0, -0.1, 0), 0.066);
      ej = G(sj, 0, -0.27, 0); limb(ej, P.skin, V(0, 0, 0), V(0, -0.24, 0), 0.04);
    } else if (o.rolled) {   // shirt sleeves folded to the elbow (a lighter cuff band), bare forearm
      limb(sj, sleeve, V(0, 0, 0), V(0, -0.25, 0), 0.058);
      ej = G(sj, 0, -0.27, 0); open3(ej, P.cuff || sleeve, 0, 0.02, 0, 0.062, 0.062, 0.06, 18); limb(ej, P.skin, V(0, 0, 0), V(0, -0.24, 0), 0.041);
    } else {
      limb(sj, sleeve, V(0, 0, 0), V(0, -0.27, 0), o.shawl ? 0.066 : 0.056);
      ej = G(sj, 0, -0.27, 0); limb(ej, sleeve, V(0, 0, 0), V(0, -0.08, 0), 0.05); limb(ej, P.skin, V(0, -0.08, 0), V(0, -0.24, 0), 0.04);
    }
    if (P.trim && o.kurta && !o.shawl) open3(ej, P.trim, 0, -0.08, 0, 0.051, 0.051, 0.025, 16);
    const hg = G(ej, 0, -0.24, 0); hand3(hg, P.skin, V(0, 0, 0), V(0, -1, 0), V(0, 0, 1), -s, o.handPose?.[s] || 'grip');
    arms[s] = { sj, ej, hg };
  }
  let cam3 = null;
  if (o.cam) { cam3 = G(root); boxm(cam3, 'cam', -0.08, -0.05, -0.03, 0.08, 0.05, 0.05); const l = cylm(cam3, 'lens', 0, 0, 0.1, 0.042, 0.047, 0.11, 22); l.rotation.x = Math.PI / 2;
    const gl = cylm(cam3, 'lensG', 0, 0, 0.157, 0.032, 0.032, 0.004, 20); gl.rotation.x = Math.PI / 2; boxm(cam3, 'cam', -0.075, 0.05, -0.02, -0.03, 0.08, 0.03); }
  return { g: root, root, hips, tor, head: hd, r: 0.13, legs, arms, cam3 };
}
// a woman in a saree / lehenga: o.hood, o.bun (+gajra), o.flare (lehenga), o.necklace, o.bangles, o.jhumka, o.purse, o.wide
function woman(p, P, o = {}) {
  const g = G(p), dy = 0.3, wd = o.wide ? 1.14 : 1;
  const sk = cylm(g, P.saree, 0, 0.47, 0, 0.17 * wd, (o.flare ? 0.34 : 0.25) * wd, 0.94, 28); sk.scale.set(1, 1, 0.85);
  open3(g, 'gold', 0, 0.045, 0, (o.flare ? 0.335 : 0.248) * wd, (o.flare ? 0.34 : 0.25) * wd + 0.002, 0.06, 28).scale.set(1, 1, 0.85);
  if (o.flare) open3(g, 'gold', 0, 0.3, 0, 0.27 * wd, 0.275 * wd, 0.025, 28).scale.set(1, 1, 0.85);
  for (const s of [-1, 1]) ball(g, 'chappal', s * 0.08, 0.025, 0.12, 0.05, 0.9, 0.45, 1.6);
  const tor = limb(g, P.saree, V(0, 0.6 + dy, -0.02), V(0, 0.88 + dy, 0), 0.14); tor.scale.set(1.15 * wd, 1, o.wide ? 0.98 : 0.85);
  limb(g, P.skin, V(0, 0.93 + dy, 0), V(0, 1.04 + dy, 0.01), 0.04);
  if (o.cardigan) { const cd = limb(g, P.cardi, V(0, 0.56 + dy, -0.02), V(0, 0.86 + dy, 0), 0.148); cd.scale.set(1.2 * wd, 1, o.wide ? 1.0 : 0.9);
    for (let i = 0; i < 4; i++) ball(g, P.button || 'gold', 0, 0.86 + dy - i * 0.08, (o.wide ? 0.16 : 0.135), 0.011);
    for (const sg of [-1, 1]) boxm(g, P.cardiB || P.cardi, sg * 0.05 - 0.012, 0.56 + dy, (o.wide ? 0.15 : 0.125), sg * 0.05 + 0.012, 0.9 + dy, (o.wide ? 0.165 : 0.14)); }
  if (o.necklace) { const n = add(M(new THREE.TorusGeometry(0.07, 0.016, 8, 26), 'gold'), 0, 0.985 + dy, 0.03, g); n.rotation.x = Math.PI / 2 + 0.45; ball(g, 'gold', 0, 0.93 + dy, 0.1, 0.022, 1, 1.3, 0.6); }
  const hd = G(g, 0, 1.15 + dy, 0.03); if (o.hs) hd.scale.set(...o.hs);
  ball(hd, P.head, 0, 0, 0, 0.12); for (const s of [-1, 1]) ball(hd, P.head, s * 0.118, -0.005, -0.005, 0.026, 0.55, 1, 1);
  add(M(new THREE.SphereGeometry(0.126, 26, 18, 0, Math.PI * 2, 0, Math.PI * 0.5), P.hair), 0, 0.008, -0.012, hd).rotation.x = -0.55;
  for (const s of [-1, 1]) ball(hd, P.hair, s * 0.105, 0.02, -0.03, 0.05, 0.6, 1.2, 1.1);   // hair over the ears
  if (o.bun) { ball(hd, P.hair, 0, 0.03, -0.14, 0.068, 1.15, 1, 0.9); add(M(new THREE.TorusGeometry(0.07, 0.013, 8, 24), 'gajra'), 0, 0.03, -0.12, hd); }
  if (o.jhumka) for (const s of [-1, 1]) { ball(hd, 'gold', s * 0.12, -0.05, 0.0, 0.016); const c = add(M(new THREE.ConeGeometry(0.022, 0.035, 12), 'gold'), s * 0.12, -0.08, 0.0, hd); c.rotation.x = Math.PI; }
  if (o.hood) add(M(new THREE.SphereGeometry(0.146, 30, 20, Math.PI * 0.78, Math.PI * 1.44, 0, Math.PI * 0.74), P.pallu, 1), 0, 0.004, -0.02, hd);
  for (const s of [-1, 1]) if (o.hood || s < 0) limb(g, P.pallu, V(s * 0.115, (o.hood ? 1.12 : 0.9) + dy, 0.0), V(s * 0.17, 0.62 + dy, -0.01), 0.05);
  add(M(new THREE.CylinderGeometry(0.13, 0.22, 0.32, 28, 1, true, Math.PI * 0.36, Math.PI * 1.28), P.pallu, 1), 0, 0.9 + dy, -0.03, g);
  const tz = 0.2, ty = 0.78;
  for (const s of [-1, 1]) {
    const sh = V(s * 0.17 * wd, 0.88 + dy, 0), el = V(s * 0.2 * wd, 0.74, 0.1), hn = V(s * 0.06, ty + 0.05, tz);
    limb(g, o.cardigan ? P.cardi : P.saree, sh, el, o.cardigan ? 0.055 : 0.048); limb(g, P.skin, el, hn, 0.034);
    if (o.bangles) for (let i = 0; i < 3; i++) { const b = add(M(new THREE.TorusGeometry(0.04, 0.008, 6, 16), 'gold'), 0, 0, 0, g); b.position.copy(el.clone().lerp(hn, 0.55 + i * 0.12)); b.lookAt(hn); }
    hand3(g, P.skin, hn, hn.clone().sub(el), V(0, 1, 0), s, 'grip', 0.9);
  }
  if (o.purse) {   // Bua's big purse hanging from her forearm
    const pu = G(g, -0.2 * wd, 0.6, 0.2); boxm(pu, 'purse', -0.08, -0.07, -0.035, 0.08, 0.07, 0.035); boxm(pu, 'gold', -0.08, 0.035, 0.036, 0.08, 0.045, 0.04);
    add(M(new THREE.TorusGeometry(0.05, 0.008, 6, 16, Math.PI), 'purse'), 0, 0.07, 0, pu);
  }
  return { g, head: hd, r: 0.12 };
}
// the steel thali piled high: rice, paneer, dal, puri, gulab jamun, sabzi
function thali(p) {
  const g = G(p); cylm(g, 'thali', 0, 0, 0, 0.15, 0.14, 0.016, 30);
  ball(g, 'rice', -0.04, 0.035, -0.03, 0.065, 1.2, 0.75, 1);
  for (const [x, z, y] of [[0.05, -0.05, 0], [0.09, -0.01, 0], [0.04, 0.0, 0], [0.07, -0.03, 0.03]]) boxm(g, 'paneer', x - 0.016, 0.01 + y, z - 0.016, x + 0.016, 0.042 + y, z + 0.016);
  cylm(g, 'dal', 0.07, 0.025, 0.07, 0.04, 0.035, 0.03, 18); for (let i = 0; i < 3; i++) ball(g, 'puri', -0.06, 0.02 + i * 0.018, 0.07, 0.05, 1.2, 0.22, 1);
  ball(g, 'jamun', 0.0, 0.03, 0.08, 0.022); ball(g, 'jamun', 0.028, 0.03, 0.1, 0.022); ball(g, 'sabzi', -0.09, 0.025, -0.0, 0.03, 1.3, 0.6, 1);
  return g;
}
// the pandal behind them: striped drapes, marigold garlands in swags, strings of fairy lights, a red carpet
function pandal(p, x0 = -3, x1 = 30, zb = -1.4) {
  const g = G(p);
  boxm(g, 'carpet', x0, -0.05, zb, x1, 0, 6);
  for (let x = x0, i = 0; x < x1; x += 0.5, i++) boxm(g, i % 2 ? 'drapeA' : 'drapeB', x, 0, zb - (i % 2 ? 0.0 : 0.06), x + 0.5, 4.2, zb + 0.02 - (i % 2 ? 0.0 : 0.06));
  for (let x = x0; x < x1; x += 1.6) {
    for (let k = 0; k <= 16; k++) { const u = k / 16, y = 2.5 - 0.32 * Math.sin(u * Math.PI); ball(g, k % 3 === 1 ? 'genda2' : 'genda', x + u * 1.6, y, zb + 0.12, 0.05); }
    for (let k = 0; k < 7; k++) ball(g, k % 2 ? 'genda2' : 'genda', x, 2.45 - k * 0.11, zb + 0.12, 0.045);
    ball(g, 'leaf', x, 1.68, zb + 0.12, 0.04, 1, 1.6, 0.4);
  }
  for (let x = x0; x < x1; x += 0.22) ball(g, 'fairy', x, 2.72 - 0.08 * Math.sin(x * 2.3), zb + 0.1, 0.018);
  return g;
}

// ═══════════════════════ Ep 17 दादाजी typing… — palette ═══════════════════════
reg('pkHood', '#6c8fd6', { ow: 4 }); reg('pkPaj', '#f2b8c6', { ow: 4 }); reg('pkSkin', '#dcaa86', { ow: 4 }); reg('pkHead', '#dcaa86', { ow: 4.5, head: 'pinky', shade: 0 }); reg('pkHair', '#1a1210', { ow: 4 }); reg('pkScr', '#f2c94c', { ow: 2.5 }); reg('pkPocket', '#5b7cc4', { ow: 3 });
reg('dSaree', '#b9a7d8', { ow: 4 }); reg('dCardi', '#d9a43a', { ow: 4 }); reg('dCardiB', '#b8862a', { ow: 3 }); reg('dSkin', '#c98d68', { ow: 4 }); reg('dHead', '#c98d68', { ow: 4.5, head: 'dadi', shade: 0 }); reg('dHair', '#d8d4cc', { ow: 3.5 });
reg('ppShirt', '#a9c6e6', { ow: 4 }); reg('ppVest', '#8b3a3a', { ow: 4 }); reg('ppTrou', '#4a4f5c', { ow: 4 }); reg('ppSkin', '#c98d68', { ow: 4 }); reg('ppHead', '#c98d68', { ow: 4.5, head: 'papa17', shade: 0 }); reg('ppHair', '#2b2421', { ow: 4 });
reg('mmSuit', '#2f9a8a', { ow: 4 }); reg('mmDup', '#f29a6a', { ow: 4 }); reg('mmSkin', '#d39c78', { ow: 4 }); reg('mmHead', '#d39c78', { ow: 4.5, head: 'mummy', shade: 0 }); reg('mmHair', '#211816', { ow: 4 });
reg('buSaree', '#e05a3a', { ow: 4 }); reg('buPallu', '#ffd36a', { ow: 4 }); reg('buSkin', '#cf9a76', { ow: 4 }); reg('buHead', '#cf9a76', { ow: 4.5, head: 'bua17', shade: 0 }); reg('buHair', '#2a1d18', { ow: 4 });
reg('ddKurta', '#f4f1e8', { ow: 4 }); reg('ddMuff', '#8e2238', { ow: 3.5 }); reg('ddSkin', '#c48a66', { ow: 4 }); reg('ddHead', '#c48a66', { ow: 4.5, head: 'dadaji', shade: 0 }); reg('ddHair', '#f2efe8', { ow: 3.5 });
reg('phoneB', '#1d1f26', { ow: 3 }); reg('screen', '#bfe3ff', { ow: 2, shade: 0, glow: 1 }); reg('cup', '#f4f1e8', { ow: 3 });
function phoneProp(p, on = true) { const g = G(p); boxm(g, 'phoneB', -0.038, -0.078, -0.006, 0.038, 0.078, 0.006); const sc = boxm(g, 'screen', -0.032, -0.07, 0.006, 0.032, 0.07, 0.008); sc.visible = on; g.userData.screen = sc; return g; }
