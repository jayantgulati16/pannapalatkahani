
// ═══════════════════════ 3D world → our flat drawing ═══════════════════════
const C3 = { wall: '#c9cdca', ceil: '#d8d9d3', floor: '#484c57', seat: '#97a3b1', seatB: '#6a7483', steel: '#c4cad2', door: '#b8bec6',
  seam: '#e8a92a', dwin: '#151b2d', glass: '#a7c0ca', tunnel: '#0d1222', tlight: '#ffd98a', lamp: '#fffdf0', rubber: '#2c2e35',
  ad1: '#d9c7a0', ad2: '#9cc2b3', map: '#2d4f86',
  shirt: '#a7c7e8', trou: '#383d4c', shoe: '#2a2522', bag: '#2f323d', rHair: '#1f1714', rSkin: '#d9a27f', phone: '#22242c',
  saree: '#f2efe7', pallu: '#ebe7dd', mSkin: '#cf9a76', mHair: '#c4c0ba', chappal: '#6b4a32',
  pfloor: '#8a877f', pwall: '#cbbfa8', pceil: '#5d616b', pillar: '#9aa0a8', sign: '#1d3c78' };
const hex = h => { const n = parseInt(h.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255]; };
const rgb = ([r, g, b]) => `rgb(${r | 0},${g | 0},${b | 0})`;
const shade = (h, k) => rgb(hex(h).map(v => v * k));
const mixC = (a, b, u) => { const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * u).toString(16).padStart(2, '0')).join(''); };
const pr = (t, a, b) => clamp((t - a) / (b - a));
const back1 = u => { u = clamp(u) - 1; return 1 + u * u * (2.8 * u + 1.8); };

// one region = one drawing recipe: col fill, ow outline width (px, 0 = none), lc line colour, shade (darker fill on the shadow side)
const R = {}, RR = {}, WANT_RR = false;   // RR (night-glass reflections, Ep 14) doubles the region count; ids are 8-bit (max 255), so it is off unless needed   // RR = the same parts seen as a faint reflection in the night glass
function reg(name, col, o = {}) {
  R[name] = region({ col, ow: o.ow ?? 3, lc: o.lc, shade: o.shade ?? 1, glow: o.glow, head: o.head });
  if (WANT_RR) RR[name] = region({ col: mixC(col, C3.tunnel, 0.62), ow: o.ow ? 2 : 0, lc: '#2a3350', shade: 0, refl: 1, head: o.head ? o.head + 'R' : 0 });
}
reg('tunnel', C3.tunnel, { ow: 0, shade: 0 }); reg('tlight', C3.tlight, { ow: 0, shade: 0, glow: 1 });
reg('wall', C3.wall, { ow: 3 }); reg('ceil', C3.ceil, { ow: 3, shade: 0 }); reg('floor', C3.floor, { ow: 3, shade: 0 });
reg('lamp', C3.lamp, { ow: 0, shade: 0, glow: 1 }); reg('seat', C3.seat); reg('seatB', C3.seatB); reg('steel', C3.steel, { ow: 2.5 });
reg('door', C3.door); reg('seam', C3.seam, { ow: 2 }); reg('dwin', C3.dwin, { ow: 3, shade: 0 }); reg('glass', C3.glass, { ow: 3, shade: 0 });
reg('rubber', C3.rubber); reg('ad1', C3.ad1); reg('ad2', C3.ad2); reg('map', C3.map);
reg('shirt', C3.shirt, { ow: 4 }); reg('trou', C3.trou, { ow: 4 }); reg('shoe', C3.shoe, { ow: 4 }); reg('bag', C3.bag, { ow: 4 });
reg('rSkin', C3.rSkin, { ow: 4 }); reg('rHead', C3.rSkin, { ow: 4.5, head: 'rohan', shade: 0 }); reg('rHair', C3.rHair, { ow: 4 }); reg('phone', C3.phone, { ow: 3, shade: 0 });
reg('saree', C3.saree, { ow: 4 }); reg('pallu', C3.pallu, { ow: 4 });
reg('mSkin', C3.mSkin, { ow: 4 }); reg('mHead', C3.mSkin, { ow: 4.5, head: 'maa', shade: 0 }); reg('mHair', C3.mHair, { ow: 3.5 });
reg('chappal', C3.chappal, { ow: 3 }); reg('tiffin', '#c9ced6', { ow: 3.5 });
reg('pfloor', C3.pfloor, { shade: 0 }); reg('pwall', C3.pwall); reg('pceil', C3.pceil, { shade: 0 }); reg('pillar', C3.pillar); reg('sign', C3.sign, { ow: 4, shade: 0 });

const V = (x, y, z) => new THREE.Vector3(x, y, z);
let MAP = R, SIDE = THREE.FrontSide;
const M = (geo, name, ds) => mesh(geo, MAP[name], ds || MAP === RR ? THREE.DoubleSide : SIDE);
const add = (m, x, y, z, p) => { m.position.set(x, y, z); p.add(m); return m; };
const G = (p, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); p.add(g); return g; };
const boxm = (p, name, x0, y0, z0, x1, y1, z1) => add(M(new THREE.BoxGeometry(Math.abs(x1 - x0), Math.abs(y1 - y0), Math.abs(z1 - z0)), name), (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, p);
function limb(p, name, a, b, r) { const d = b.clone().sub(a), L = d.length(); const m = M(new THREE.CapsuleGeometry(r, L, 4, 14), name); m.position.copy(a).add(b).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); p.add(m); return m; }
function ball(p, name, x, y, z, r, sx = 1, sy = 1, sz = 1) { const m = add(M(new THREE.SphereGeometry(r, 26, 18), name), x, y, z, p); m.scale.set(sx, sy, sz); return m; }
function cylm(p, name, x, y, z, r0, r1, h, n = 24) { return add(M(new THREE.CylinderGeometry(r0, r1, h, n), name), x, y, z, p); }

// a hand with real fingers: wrist point, pointing direction, palm-up vector, sg = which side the thumb is on
function hand3(p, name, wrist, dir, up, sg, pose = 'open', s = 1) {
  const f = dir.clone().normalize(), side = new THREE.Vector3().crossVectors(f, up).normalize(), u = new THREE.Vector3().crossVectors(side, f).normalize();
  const pc = wrist.clone().addScaledVector(f, 0.04 * s);
  const palm = ball(p, name, pc.x, pc.y, pc.z, 0.04 * s, 1.05, 0.5, 1); palm.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(side, u, f));
  const curl = pose === 'grip' ? 1.0 : pose === 'fist' ? 1.5 : 0.2;
  for (let i = 0; i < 4; i++) {
    const b = pc.clone().addScaledVector(f, 0.034 * s).addScaledVector(side, (i - 1.5) * 0.018 * s), L = (i === 1 || i === 2 ? 0.048 : 0.04) * s;
    limb(p, name, b, b.clone().addScaledVector(f, L * Math.cos(curl)).addScaledVector(u, -L * Math.sin(curl)), 0.0088 * s);
  }
  const tb = pc.clone().addScaledVector(side, sg * 0.03 * s).addScaledVector(f, -0.01 * s);
  limb(p, name, tb, tb.clone().addScaledVector(f, 0.03 * s).addScaledVector(side, sg * 0.018 * s).addScaledVector(u, -0.01 * s), 0.01 * s);
}

// ——— the coach: walls with windows, longitudinal steel benches, glass partitions, poles, rails, handles, sliding doors, lamps ———
const CW = 1.42, CL = 13, DOORS = [-6.5, 0, 6.5], SEGS = [[-12.3, -7.4], [-5.6, -0.9], [0.9, 5.6], [7.4, 12.3]];
function bay(g, s, a, b) {   // one wall stretch between doors: below/above the windows, pillars, ad panels
  const xi = s * CW, xo = s * (CW + 0.06);
  boxm(g, 'wall', xi, 0, a, xo, 0.95, b); boxm(g, 'wall', xi, 1.75, a, xo, 2.3, b);
  const n = Math.max(1, Math.round((b - a) / 1.4)), wwid = (b - a) / n;
  for (let i = 0; i <= n; i++) { const zc = a + i * wwid; boxm(g, 'wall', xi, 0.95, Math.max(a, zc - 0.13), xo, 1.75, Math.min(b, zc + 0.13)); }
  for (let i = 0; i < n; i++) boxm(g, i % 2 ? 'ad1' : 'ad2', xi - s * 0.01, 1.84, a + i * wwid + 0.25, xi, 2.14, a + (i + 1) * wwid - 0.25);
}
function coach(p, z0 = 0) {
  const g = G(p, 0, 0, z0); g.userData.doors = [];
  boxm(g, 'floor', -CW, -0.05, -CL, CW, 0, CL); boxm(g, 'ceil', -CW, 2.3, -CL, CW, 2.36, CL);
  for (const x of [-0.7, 0.7]) for (const [a, b] of SEGS) boxm(g, 'lamp', x - 0.08, 2.27, a, x + 0.08, 2.3, b);
  for (const s of [-1, 1]) {
    const xi = s * CW, xo = s * (CW + 0.06);
    let zs = -CL;
    for (const dz of DOORS) {
      bay(g, s, zs, dz - 0.65);
      // the door: two sliding leaves, each with a dark window and half of the yellow seam
      const leaves = [];
      for (const h of [-1, 1]) {
        const L = G(g, 0, 0, 0); L.userData.s = s;
        boxm(L, 'door', xi, 0, dz + (h < 0 ? -0.65 : 0), xo, 2.02, dz + (h < 0 ? 0 : 0.65));
        boxm(L, 'dwin', xi - s * 0.012, 1.0, dz + h * 0.1, xi, 1.72, dz + h * 0.5);
        boxm(L, 'seam', xi - s * 0.014, 0, dz + (h < 0 ? -0.025 : 0), xi, 2.02, dz + (h < 0 ? 0 : 0.025));
        L.userData.h = h; leaves.push(L);
      }
      g.userData.doors.push({ s, dz, leaves });
      boxm(g, 'wall', xi, 2.02, dz - 0.65, xo, 2.3, dz + 0.65);
      boxm(g, 'map', xi - s * 0.012, 2.06, dz - 0.6, xi, 2.24, dz + 0.6);
      zs = dz + 0.65;
    }
    bay(g, s, zs, CL);
    for (const [a, b] of SEGS) {
      boxm(g, 'seatB', xi - s * 0.46, 0, a, xi, 0.4, b); boxm(g, 'seat', xi - s * 0.48, 0.4, a, xi, 0.46, b);
      const bk = boxm(g, 'seat', xi - s * 0.08, 0.46, a, xi, 0.9, b); bk.rotation.z = s * 0.08;
      for (const ze of [a, b]) { boxm(g, 'glass', xi - s * 0.56, 0.12, ze - 0.015, xi, 1.55, ze + 0.015); cylm(g, 'steel', xi - s * 0.56, 1.15, ze, 0.022, 0.022, 2.3, 12); }
      for (let z = a + 0.3; z < b - 0.2; z += 0.55) { const hd = add(M(new THREE.TorusGeometry(0.045, 0.009, 8, 18), 'steel'), s * 0.62, 1.8, z, g); hd.rotation.y = Math.PI / 2; boxm(g, 'steel', s * 0.62 - 0.008, 1.84, z - 0.008, s * 0.62 + 0.008, 1.98, z + 0.008); }
    }
    cylm(g, 'steel', s * 0.62, 1.98, 0, 0.016, 0.016, 2 * CL - 0.2, 10).rotation.x = Math.PI / 2;
  }
  for (const e of [-1, 1]) {   // end walls with the open gangway to the next coach
    const z = e * CL;
    boxm(g, 'wall', -CW, 0, z, -0.5, 2.3, z + e * 0.06); boxm(g, 'wall', 0.5, 0, z, CW, 2.3, z + e * 0.06); boxm(g, 'wall', -0.5, 1.95, z, 0.5, 2.3, z + e * 0.06);
    boxm(g, 'rubber', -0.62, 0, z + e * 0.06, -0.5, 2.0, z + e * 0.5); boxm(g, 'rubber', 0.5, 0, z + e * 0.06, 0.62, 2.0, z + e * 0.5); boxm(g, 'rubber', -0.62, 1.95, z + e * 0.06, 0.62, 2.05, z + e * 0.5);
    boxm(g, 'floor', -0.5, -0.05, z, 0.5, 0, z + e * 0.5);
  }
  return g;
}
// the empty platform outside the right-hand doors (only while the train stands at the station)
function platform(p, sz = 0) {
  const g = G(p), x0 = CW + 0.06, x1 = CW + 5.5;
  boxm(g, 'pfloor', x0, -0.05, -30, x1, 0, 30); boxm(g, 'seam', x0 + 0.35, 0, -30, x0 + 0.5, 0.006, 30);
  boxm(g, 'pwall', x1, 0, -30, x1 + 0.1, 4, 30); boxm(g, 'pceil', x0, 3.5, -30, x1, 3.6, 30);
  for (let z = -27; z <= 27; z += 4.5) boxm(g, 'lamp', x0 + 2.2, 3.44, z - 1, x0 + 2.4, 3.5, z + 1);
  for (let z = -24; z <= 24; z += 6) cylm(g, 'pillar', x0 + 3.2, 1.75, z + 3, 0.28, 0.28, 3.5, 20);
  boxm(g, 'sign', x1 - 0.04, 2.0, sz - 2.2, x1, 2.75, sz + 2.2);
  for (const z of [-9, 8]) { boxm(g, 'seatB', x1 - 0.5, 0, z - 1, x1, 0.42, z + 1); boxm(g, 'seat', x1 - 0.52, 0.42, z - 1, x1, 0.47, z + 1); }
  g.userData.sign = [V(x1 - 0.05, 2.375, sz), V(x1 - 0.05, 2.75, sz)];
  // Bittu's bench, right by the track, facing the train
  boxm(g, 'seatB', x0 + 2.29, 0, -21.3, x0 + 2.79, 0.4, -19.7); boxm(g, 'seat', x0 + 2.27, 0.4, -21.3, x0 + 2.81, 0.45, -19.7); boxm(g, 'seat', x0 + 2.79, 0.45, -21.3, x0 + 2.85, 0.95, -19.7);
  return g;
}

