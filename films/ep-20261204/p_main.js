
// ═══════════════════════ दादाजी typing… (Ep 17, 4 Dec) — sets, timeline, shots ═══════════════════════
// One video, ~58 s. Hook (a dead grandfather typing in the family group) → the terrace door → breakfast gag →
// twist 1: it is Dadi on his old phone → why → twist 2: Dadi asleep, hands under the quilt, the phone types again → loop.

// ——— poses (person rig) ———
function poseP(c, mode, t) {
  const walk = mode === 'walk' || mode === 'tiptoe', sit = mode.startsWith('sit'), ph = t * Math.PI * 2 * (mode === 'tiptoe' ? 1.0 : 1.5);
  c.hips.position.y = sit ? 0.47 : 0.92 + (walk ? 0.02 * Math.abs(Math.sin(ph)) : mode === 'scared' ? -0.02 + 0.008 * Math.sin(t * 10) : 0);
  c.tor.rotation.x = (c.baseLean || 0) + (sit ? 0.1 : mode === 'tiptoe' ? 0.18 : mode === 'scared' ? 0.06 + 0.025 * Math.sin(t * 10) : 0.04);
  for (const s of [-1, 1]) {
    const a = Math.sin(ph + (s > 0 ? 0 : Math.PI)), L = c.legs[s], A = c.arms[s];
    if (sit) { L.hj.rotation.x = -1.5; L.kj.rotation.x = 1.45; }
    else if (walk) { L.hj.rotation.x = -(mode === 'tiptoe' ? 0.28 : 0.42) * a; L.kj.rotation.x = 0.08 + 0.5 * Math.max(0, -a); }
    else { L.hj.rotation.x = s > 0 ? -0.05 : 0.04; L.kj.rotation.x = 0.04; }
    if (mode === 'scared') { A.sj.rotation.set(-0.35, 0, s * 0.3); A.ej.rotation.set(-1.75, 0, 0); }
    else if (mode.endsWith('phone') && s > 0) { A.sj.rotation.set(-0.75, 0, 0.1); A.ej.rotation.set(-1.35, 0.3, 0); }
    else if (mode === 'push') { A.sj.rotation.set(-1.45, 0, s * 0.12); A.ej.rotation.set(-0.15, 0, 0); }
    else if (mode === 'tiptoe') { A.sj.rotation.set(-0.5, 0, s * 0.2); A.ej.rotation.set(-1.2, 0, 0); }
    else if (mode === 'sithug') { A.sj.rotation.set(-1.2, s * 0.3, s * -0.15); A.ej.rotation.set(-0.9, s * 0.6, 0); }
    else if (mode === 'sitbang' && s > 0) { const u = clamp((t - (c.bangT || 0)) / 0.25); A.sj.rotation.set(-1.1 + 0.6 * (u < 1 ? Math.sin(u * Math.PI) : 0), 0, 0.2); A.ej.rotation.set(-0.6, 0, 0); }
    else if (mode === 'place' && s > 0) { A.sj.rotation.set(-0.85, 0, 0.25); A.ej.rotation.set(-0.5, 0, 0); }
    else if (sit) { A.sj.rotation.set(-0.35, 0, s * 0.1); A.ej.rotation.set(-1.0, 0, 0); }
    else { A.sj.rotation.set(walk ? 0.3 * a : 0.04, 0, s * 0.12); A.ej.rotation.set(-0.2, 0, 0); }
  }
  c.head.rotation.x = sit ? 0.18 : mode === 'tiptoe' ? 0.05 : -0.04;
}

// ——— extra regions ———
reg('rWall', '#3e4a6e', { ow: 0, shade: 0 }); reg('rWallD', '#efe0c4', { ow: 0, shade: 0 }); reg('rFloor', '#2c3248', { ow: 0, shade: 0 }); reg('rFloorD', '#d6c8ae', { ow: 0, shade: 0 });
reg('bedW', '#7a5236', { ow: 3 }); reg('quilt', '#c2456a', { ow: 3.5 }); reg('quiltD', '#e0a33e', { ow: 3.5 }); reg('pillow', '#f4efe4', { ow: 3 }); reg('night', '#162244', { ow: 3, shade: 0 }); reg('moon', '#fff4c8', { ow: 0, shade: 0, glow: 1 });
reg('concrete', '#8d8c88', { ow: 0, shade: 0 }); reg('parapet', '#b9b3a6', { ow: 3 }); reg('mumty', '#c9c0ad', { ow: 3 }); reg('doorG', '#3f6b8f', { ow: 3.5 }); reg('tankB', '#23252b', { ow: 3 }); reg('sky', '#0c1430', { ow: 0, shade: 0 });
reg('bldg', '#1b2440', { ow: 0, shade: 0 }); reg('winL', '#ffd88a', { ow: 0, shade: 0, glow: 1 }); reg('rope', '#d8d4c8', { ow: 1.5 }); reg('cloth1', '#e25a5a', { ow: 2.5 }); reg('cloth2', '#5ab0e2', { ow: 2.5 }); reg('pole2', '#55585f', { ow: 3 });
reg('table', '#9b6a42', { ow: 3 }); reg('plate', '#f4f1e8', { ow: 2.5 }); reg('paratha', '#e2b064', { ow: 2.5 }); reg('counter', '#c9bfae', { ow: 3 }); reg('chakla', '#d9b98a', { ow: 2.5 }); reg('belan', '#b5864e', { ow: 2.5 });
reg('frameW', '#6b3f22', { ow: 3 }); reg('photoBg', '#e8dcc0', { ow: 0, shade: 0 }); reg('lampOn', '#ffe1a0', { ow: 0, shade: 0, glow: 1 }); reg('doorW', '#8a5a34', { ow: 3.5 });

// ——— sets: Pinky's room (x≈0), terrace (x≈20), dining room (x≈40), corridor + Dadi's room (x≈60) ———
function room(p, x0, x1, z0, z1, wall, floor, h = 3.0) {
  const g = G(p); boxm(g, floor, x0, -0.05, z0, x1, 0, z1);
  boxm(g, wall, x0, 0, z0 - 0.05, x1, h, z0); boxm(g, wall, x0 - 0.05, 0, z0, x0, h, z1); boxm(g, wall, x1, 0, z0, x1 + 0.05, h, z1); boxm(g, wall, x0, 0, z1, x1, h, z1 + 0.05);
  return g;
}
function bed(p, x, z, len = 1.9, w = 1.1, q = 'quilt') {
  const g = G(p, x, 0, z); boxm(g, 'bedW', -w / 2, 0, -len / 2, w / 2, 0.42, len / 2); boxm(g, 'bedW', -w / 2, 0, -len / 2 - 0.06, w / 2, 0.95, -len / 2);
  boxm(g, q, -w / 2 - 0.03, 0.42, -len / 2 + 0.35, w / 2 + 0.03, 0.58, len / 2 + 0.03); ball(g, 'pillow', 0, 0.5, -len / 2 + 0.2, 0.2, 2.0, 0.45, 0.9);
  return g;
}
let N, scene, cam, SEPIA = 0, C = {}, TERR_DOOR, DADI_PHONE, TABLE_PHONE, PK_PHONE, PHOTO;
const COLF = c => c;
const placeAt = (p, x, z, yaw) => { const g = G(p, x, 0, z); g.rotation.y = yaw; return g; };
function put(c, x, z, yaw, vis = true, y = 0) { const g = c.root || c.g.parent; g.position.set(x, y, z); g.rotation.y = yaw; c.g.visible = vis; }
const headW = c => { c.head.updateWorldMatrix(true, false); return V(0, 0, 0).applyMatrix4(c.head.matrixWorld); };
// ——— LOOK 2 (2 Dec look test, ideas from the claude-animated-shorts study notes): background lens blur on character
// shots, blinks every 0.5–2.3 s, a dutch roll on scary beats, impact shakes that flip sign every frame and decay over 7 f ———
const LOOK3 = Q.get('look') === '3', LOOK2 = Q.get('look') === '2' || LOOK3;
// ——— LOOK 3: painted textures inside every flat region (plaster walls, wood grain, floor tiles, block-print quilts, knit,
// speckled concrete), anchored to the region's 3D position so they move with the world, plus a soft warm/cool light pool ———
const TEXN = { rWall: 'plaster', rWallD: 'plaster', mumty: 'plaster', parapet: 'plaster', counter: 'plaster', rFloor: 'tile', rFloorD: 'tile', concrete: 'speckle',
  bedW: 'wood', frameW: 'wood', table: 'wood', doorW: 'wood', doorG: 'wood', quilt: 'print', quiltD: 'print', pillow: 'weave', dCardi: 'knit', dSaree: 'weave', pkHood: 'weave', photoBg: 'paper' };
const TEXC = {};
function texCanvas(kind) {
  if (TEXC[kind]) return TEXC[kind];
  const S0 = 512, c = document.createElement('canvas'); c.width = c.height = S0; const g = c.getContext('2d');
  const R = (i) => hash(i * 12.9898 + kind.length * 78.233);
  g.clearRect(0, 0, S0, S0);
  if (kind === 'plaster' || kind === 'paper' || kind === 'speckle') {
    for (let i = 0; i < 70; i++) { const x = R(i) * S0, y = R(i + 99) * S0, r = 30 + R(i + 7) * 90, d = R(i + 3) > .5; const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, d ? 'rgba(0,0,0,0.16)' : 'rgba(255,255,255,0.16)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; for (const ox of [-S0, 0, S0]) for (const oy of [-S0, 0, S0]) { g.save(); g.translate(ox, oy); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); } }
    const n = kind === 'speckle' ? 2600 : 900; for (let i = 0; i < n; i++) { g.fillStyle = R(i + 5000) > .5 ? 'rgba(0,0,0,0.22)' : 'rgba(255,255,255,0.18)'; g.fillRect(R(i + 3000) * S0, R(i + 4000) * S0, 1.5 + R(i) * 2, 1.5 + R(i + 1) * 2); }
    if (kind === 'plaster') for (let i = 0; i < 40; i++) { g.strokeStyle = 'rgba(0,0,0,0.08)'; g.lineWidth = 6 + R(i) * 10; g.beginPath(); const x = R(i + 600) * S0; g.moveTo(x, 0); g.bezierCurveTo(x + 20, S0 * .3, x - 20, S0 * .7, x + 10, S0); g.stroke(); }
  }
  if (kind === 'wood') for (let i = 0; i < 60; i++) { const y = (i / 60) * S0 + R(i) * 6; g.strokeStyle = R(i + 9) > .5 ? 'rgba(0,0,0,0.18)' : 'rgba(255,255,255,0.10)'; g.lineWidth = 1.5 + R(i + 2) * 3; g.beginPath(); for (let x = 0; x <= S0; x += 16) g.lineTo(x, y + 4 * Math.sin(x / 60 + i) + 3 * Math.sin(x / 23 + i * 2)); g.stroke(); }
  if (kind === 'tile') { g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 4; for (let k = 0; k <= 4; k++) { g.beginPath(); g.moveTo(k * 128, 0); g.lineTo(k * 128, S0); g.moveTo(0, k * 128); g.lineTo(S0, k * 128); g.stroke(); }
    for (let i = 0; i < 16; i++) { g.fillStyle = `rgba(${R(i) > .5 ? '255,255,255' : '0,0,0'},${0.05 + R(i + 1) * 0.07})`; g.fillRect((i % 4) * 128 + 2, Math.floor(i / 4) * 128 + 2, 124, 124); } }
  if (kind === 'print') { for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { const cx = x * 128 + 64 + (y % 2) * 32, cy = y * 128 + 64; g.fillStyle = 'rgba(255,255,255,0.30)'; for (let p = 0; p < 6; p++) { const a = p / 6 * Math.PI * 2; g.beginPath(); g.ellipse(cx + 18 * Math.cos(a), cy + 18 * Math.sin(a), 12, 7, a, 0, Math.PI * 2); g.fill(); } g.fillStyle = 'rgba(0,0,0,0.25)'; g.beginPath(); g.arc(cx, cy, 7, 0, Math.PI * 2); g.fill(); }
    g.strokeStyle = 'rgba(255,255,255,0.22)'; g.lineWidth = 5; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(0, k * 128 + 2); g.lineTo(S0, k * 128 + 2); g.stroke(); } }
  if (kind === 'weave' || kind === 'knit') { for (let y = 0; y < S0; y += kind === 'knit' ? 14 : 6) for (let x = 0; x < S0; x += kind === 'knit' ? 12 : 6) { g.fillStyle = (x + y) % (kind === 'knit' ? 24 : 12) ? 'rgba(0,0,0,0.10)' : 'rgba(255,255,255,0.10)'; if (kind === 'knit') { g.beginPath(); g.ellipse(x + 6, y + 7, 4, 6, 0.5 * ((y / 14) % 2 ? 1 : -1), 0, Math.PI * 2); g.fill(); } else g.fillRect(x, y, 3, 6); } }
  return (TEXC[kind] = c);
}
const TEXID = {};
function texMap() { if (TEXID.ready) return; for (const n in TEXN) if (R[n]) TEXID[R[n]] = TEXN[n]; TEXID.ready = 1; }
function paintTextures(Sh) {   // after the flat fills: each textured region gets its pattern clipped to its rings
  texMap(); const g = SC.f.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  for (const id in Sh) { const kind = TEXID[id]; if (!kind) continue; const ms = REGM[id]; if (!ms) continue;
    let m0 = null, dmin = 1e9; for (const m of ms) { if (!shown(m)) continue; m.getWorldPosition(_v); const d = _v.distanceTo(cam.position); if (d < dmin) { dmin = d; m0 = m; } }
    if (!m0) continue; m0.getWorldPosition(_v); const a = proj(_v.clone()), sc = clamp(1.6 / Math.max(0.3, dmin), 0.25, 3.5);
    const pat = g.createPattern(texCanvas(kind), 'repeat'); pat.setTransform(new DOMMatrix([sc, 0, 0, sc, a[0], a[1]]));
    g.save(); ringPath(g, Sh[id].rings); g.clip('evenodd'); g.globalCompositeOperation = 'soft-light'; g.globalAlpha = kind === 'print' ? 0.9 : 0.75; g.fillStyle = pat; g.fillRect(0, 0, W, H); g.restore(); }
  g.restore();
}
const _v = new THREE.Vector3();
function regionDist(id) { const ms = REGM[id]; if (!ms) return 1e9; let d = 1e9; for (const m of ms) { if (!shown(m)) continue; m.getWorldPosition(_v); d = Math.min(d, _v.distanceTo(cam.position)); } return d; }
function blinkAt(t, seed) { let t0 = hash(seed * 3.1) * 1.2, n = 0; while (t0 <= t) { if (t < t0 + 4 / 24) return true; t0 += 0.5 + 1.8 * hash(seed * 7.7 + n++); } return false; }
let _tmpC = null;
function blurLayer(L, px) { if (!_tmpC) { _tmpC = document.createElement('canvas'); _tmpC.width = W; _tmpC.height = H; } const tg = _tmpC.getContext('2d'); tg.setTransform(1, 0, 0, 1, 0, 0); tg.clearRect(0, 0, W, H); tg.filter = `blur(${px}px)`; tg.drawImage(L.c, 0, 0); tg.filter = 'none'; const g = L.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H); g.drawImage(_tmpC, 0, 0); g.restore(); }
function drawSplit(Sh, keep) { const sub = {}; for (const id in Sh) if (keep(+id)) sub[id] = Sh[id]; drawRegions(sub); }
function build() {
  scene = new THREE.Scene(); MAP = R;
  // Pinky's room at night
  room(scene, -2.2, 2.2, -2.2, 2.6, 'rWall', 'rFloor');
  bed(scene, -1.1, -1.0, 1.9, 1.1); boxm(scene, 'bedW', 0.2, 0, -2.0, 0.65, 0.55, -1.55); ball(scene, 'lampOn', 0.42, 0.75, -1.78, 0.09, 1, 1.2, 1);
  boxm(scene, 'frameW', -2.2, 1.2, -0.6, -2.15, 2.3, 0.6); boxm(scene, 'night', -2.15, 1.27, -0.53, -2.14, 2.23, 0.53); ball(scene, 'moon', -2.13, 2.0, 0.25, 0.09);
  // the terrace (open sky, parapet, the stair-room door, a black water tank, a clothesline)
  const T = G(scene, 20, 0, 0);
  add(M(new THREE.BoxGeometry(60, 30, 60), 'sky', 0), 0, 8, 0, T).material.side = THREE.BackSide;
  boxm(T, 'concrete', -4, -0.05, -3.5, 4, 0, 4);
  for (const [a, b, c2, d] of [[-4, -3.5, 4, -3.35], [-4, 3.85, 4, 4], [-4, -3.5, -3.85, 4], [3.85, -3.5, 4, 4]]) boxm(T, 'parapet', a, 0, b, c2, 1.0, d);
  boxm(T, 'mumty', -1.6, 0, -3.35, 1.6, 2.6, -2.0);
  TERR_DOOR = G(T, -0.45, 0, -1.98); boxm(TERR_DOOR, 'doorG', 0, 0, -0.03, 0.9, 2.05, 0.03); ball(TERR_DOOR, 'gold', 0.8, 1.0, 0.05, 0.025);
  boxm(T, 'night', -0.45, 0, -2.0, 0.45, 2.05, -1.99);
  cylm(T, 'tankB', 2.7, 2.0, -2.6, 0.55, 0.55, 1.1, 24); boxm(T, 'parapet', 2.1, 0, -3.2, 3.3, 1.45, -2.0);
  for (const x of [-3.2, 3.2]) cylm(T, 'pole2', x, 1.0, 1.4, 0.025, 0.025, 2.0, 8);
  cylm(T, 'rope', 0, 1.95, 1.4, 0.006, 0.006, 6.4, 6).rotation.z = Math.PI / 2;
  boxm(T, 'cloth1', -1.6, 1.4, 1.38, -1.0, 1.95, 1.42); boxm(T, 'cloth2', 0.4, 1.5, 1.38, 1.0, 1.95, 1.42);
  for (let i = 0; i < 12; i++) { const x = -18 + i * 3.2, h = 3 + hash(i * 7) * 7, z = -16 - hash(i) * 6; boxm(T, 'bldg', x, -6, z, x + 2.6, h, z + 2);
    for (let k = 0; k < 4; k++) if (hash(i * 13 + k) > 0.45) boxm(T, 'winL', x + 0.4 + (k % 2) * 1.2, h - 1.5 - Math.floor(k / 2) * 1.6, z + 2.0, x + 0.9 + (k % 2) * 1.2, h - 0.9 - Math.floor(k / 2) * 1.6, z + 2.05); }
  ball(T, 'moon', 6, 9, -20, 0.9);
  // dining room (morning)
  room(scene, 37.5, 44.5, -2.2, 3.0, 'rWallD', 'rFloorD');
  boxm(scene, 'table', 39.0, 0.7, -0.5, 41.0, 0.76, 0.5); for (const [x, z] of [[39.1, -0.4], [40.9, -0.4], [39.1, 0.4], [40.9, 0.4]]) boxm(scene, 'table', x - 0.04, 0, z - 0.04, x + 0.04, 0.7, z + 0.04);
  for (const [x, z] of [[39.5, 0], [40.5, -0.15], [40.2, 0.25]]) { cylm(scene, 'plate', x, 0.775, z, 0.12, 0.11, 0.015, 20); cylm(scene, 'paratha', x, 0.79, z, 0.09, 0.09, 0.01, 18); }
  boxm(scene, 'counter', 42.3, 0, -2.15, 44.4, 0.85, -1.4); cylm(scene, 'chakla', 43.3, 0.87, -1.75, 0.15, 0.14, 0.03, 22); const bl = cylm(scene, 'belan', 43.3, 0.92, -1.72, 0.018, 0.018, 0.32, 10); bl.rotation.z = Math.PI / 2;
  boxm(scene, 'frameW', 38.8, 1.5, -2.15, 39.8, 2.4, -2.1); boxm(scene, 'night', 38.9, 1.6, -2.1, 39.7, 2.3, -2.09);
  // corridor + Dadi's room (night); Dadaji's garlanded photo above her bed
  room(scene, 57.0, 63.0, -2.2, 2.6, 'rWall', 'rFloor');
  boxm(scene, 'rWall', 57.0, 0, 0.6, 59.5, 3.0, 0.65); boxm(scene, 'rWall', 60.5, 0, 0.6, 63.0, 3.0, 0.65); boxm(scene, 'doorW', 59.5, 2.1, 0.6, 60.5, 3.0, 0.65);
  bed(scene, 60.0, -1.1, 1.9, 1.3, 'quiltD'); boxm(scene, 'bedW', 61.0, 0, -2.0, 61.5, 0.55, -1.5);
  PHOTO = G(scene, 60.0, 1.55, -2.17);
  boxm(PHOTO, 'frameW', -0.34, 0, 0, 0.34, 0.06, 0.06); boxm(PHOTO, 'frameW', -0.34, 0.8, 0, 0.34, 0.86, 0.06); boxm(PHOTO, 'frameW', -0.34, 0, 0, -0.28, 0.86, 0.06); boxm(PHOTO, 'frameW', 0.28, 0, 0, 0.34, 0.86, 0.06);
  boxm(PHOTO, 'photoBg', -0.28, 0.06, -0.03, 0.28, 0.8, -0.02); boxm(PHOTO, 'rWall', -0.4, -0.9, 0.0, 0.4, 0.0, 0.12);
  for (let i = 0; i <= 24; i++) { const a = Math.PI * i / 24; ball(PHOTO, i % 2 ? 'genda2' : 'genda', 0.36 * Math.cos(a), 0.86 - 0.71 * Math.sin(a), 0.1, 0.032); }
  // the cast
  const P_PK = { shirt: 'pkHood', trou: 'pkPaj', skin: 'pkSkin', head: 'pkHead', hair: 'pkHair', scrunch: 'pkScr', pocket: 'pkPocket', cord: 'pkScr', shoe: 'chappal' };
  const P_PP = { shirt: 'ppShirt', trou: 'ppTrou', skin: 'ppSkin', head: 'ppHead', hair: 'ppHair', vest: 'ppVest', shoe: 'shoe' };
  const P_DD = { shirt: 'ddKurta', trou: 'ddKurta', skin: 'ddSkin', head: 'ddHead', hair: 'ddHair', shoe: 'chappal' };
  C.pinky = person(scene, P_PK, { hair: 'pony', hood: 1, thin: 1, hs: [0.95, 1.03, 0.95] });
  C.papa = person(scene, P_PP, { vest: 1, pockets: false, belly: 1, wide: 1, hair: 'old', jaw: 1, hs: [1.05, 1.0, 1.0] });
  C.dadaji = person(PHOTO, P_DD, { kurta: 1, stole: 'ddMuff', hair: 'side', wide: 1, jaw: 1, hs: [1.05, 1.02, 1.0] });
  C.dadaji.root.scale.setScalar(0.42); C.dadaji.root.position.set(0, -0.15, 0.0); poseP(C.dadaji, 'stand', 0);
  C.dadi = woman(placeAt(scene, 0, 0, 0), { saree: 'dSaree', pallu: 'dSaree', skin: 'dSkin', head: 'dHead', hair: 'dHair', cardi: 'dCardi', cardiB: 'dCardiB' }, { bun: 1, cardigan: 1, bangles: 1, hs: [1.02, 0.98, 1.0] });
  C.mummy = woman(placeAt(scene, 0, 0, 0), { saree: 'mmSuit', pallu: 'mmDup', skin: 'mmSkin', head: 'mmHead', hair: 'mmHair' }, { bun: 1, necklace: 1, bangles: 1, jhumka: 1 });
  C.bua = woman(placeAt(scene, 0, 0, 0), { saree: 'buSaree', pallu: 'buPallu', skin: 'buSkin', head: 'buHead', hair: 'buHair' }, { bun: 1, necklace: 1, bangles: 1, jhumka: 1, wide: 1, hs: [1.1, 0.98, 1.0] });
  C.cup = G(C.mummy.g, 0, 1.13, 0.27); cylm(C.cup, 'cup', 0, 0, 0, 0.035, 0.03, 0.07, 16);
  C.buaPhone = phoneProp(G(C.bua.head, 0.13, -0.02, 0.02)); C.buaPhone.rotation.set(0, 1.2, 0.3);
  DADI_PHONE = phoneProp(G(C.dadi.g, 0, 1.13, 0.27)); DADI_PHONE.rotation.set(-0.9, 0, 0);
  PK_PHONE = phoneProp(C.pinky.arms[1].hg); PK_PHONE.position.set(0, -0.06, 0.03); PK_PHONE.rotation.set(-1.3, 0, 0);
  TABLE_PHONE = phoneProp(G(scene, 61.25, 0.56, -1.75)); TABLE_PHONE.rotation.set(-Math.PI / 2, 0, 0.3);
  cam = new THREE.PerspectiveCamera(46, RW / RH, 0.03, 200);
  N = makeNPR();
}

// ═══════════════════════ timeline (film time) ═══════════════════════
// N narrator (Sulafat) · K Pinky (Leda) · A Papa (Orus) · M Mummy (Despina) · B Bua (Aoede) · D Dadi (Vindemiatrix)
export const SUBS = [
  { t0: 0.15, t1: 5.4, text: 'दादाजी को गए 2 साल हो गए… तो फ़ैमिली ग्रुप पर वो ‘typing…’ क्यों दिख रहे हैं?', scr: 'दादाजी को गए 2 साल हो गए…|तो ग्रुप पर वो ‘typing…’ क्यों?', who: 'N', vo: 'n1', vt: 0.15, d: 5.16 },
  { t0: 6.2, t1: 8.9, text: 'छत का दरवाज़ा… खुला है?', who: 'K', vo: 'k1', vt: 6.2, d: 2.55 },
  { t0: 15.6, t1: 18.3, text: 'जिसने भी ये मज़ाक किया है… सच बता दो!', who: 'A', vo: 'a1', vt: 15.6, d: 2.56 },
  { t0: 18.7, t1: 19.7, text: 'हे भगवान…', who: 'M', vo: 'm1', vt: 18.7, d: 0.76 },
  { t0: 20.0, t1: 21.9, text: 'पंडित जी! भूत ग्रुप में आ गया!', who: 'B', vo: 'b1', vt: 20.0, d: 1.79 },
  { t0: 29.2, t1: 34.0, text: 'इनकी आवाज़ तो नहीं है… पर इनका नंबर तो है।', who: 'D', vo: 'd1', vt: 29.2, d: 4.69 },
  { t0: 34.3, t1: 40.5, text: 'वो रोज़ रात छत का दरवाज़ा देखते थे… अब मैं देख लेती हूँ।', scr: 'वो रोज़ रात छत का दरवाज़ा देखते थे…|अब मैं देख लेती हूँ।', who: 'D', vo: 'd2', vt: 34.3, d: 6.04 },
  { t0: 51.4, t1: 54.0, text: 'कुछ लोग ग्रुप से ‘left’ नहीं होते…', who: 'N', vo: 'n2', vt: 51.4, d: 2.36 },
  { t0: 54.2, t1: 58.0, text: 'अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!', scr: '', who: 'N', vo: 'n3', vt: 54.2, d: 3.55 },
];
export const DUR = 58.0;
const T_B = 5.4, T_MSG1 = 5.5, T_C = 9.0, T_SHUT = 11.8, T_D = 13.0, T_MSG2 = 13.4, T_E = 15.4, T_BANG = 15.5, T_E2 = 18.4, T_E3 = 19.8, T_E4 = 22.0, T_F = 24.0, T_F2 = 26.4, T_F3 = 29.0, T_G = 34.0, T_HUG = 39.8,
  T_H = 41.0, T_H2 = 44.0, T_LIT = 44.3, T_MSG3 = 45.8, T_H3 = 47.5, T_H4 = 49.3, T_SLAM = 49.6, T_PH = 50.2, T_LOOP = 51.2, END = 54.0;
const talk = (t, ids) => SUBS.some(S => ids.includes(S.vo) && t > S.vt && t < S.vt + S.d - 0.1) && BOIL.step % 3 !== 0;
const SH = [
  { t: [0, T_B], set: 'A', p: [[-0.62, 1.32, 0.95], [-0.68, 1.3, 0.85]], lkC: 'pinky', fov: [40, 36], ui: 'full', dark: .45 },
  { t: [T_B, T_C], set: 'B', p: [[-0.7, 1.1, 0.98], [-0.72, 1.1, 0.88]], lkC: 'pinky', lkOff: [0.12, -0.02, 0], fov: [44, 41], ui: 'side' },
  { t: [T_C, T_D], set: 'C', p: [[22.1, 1.75, -0.2], [21.9, 1.7, -0.45]], lk: [[19.5, 1.15, -1.75], [19.5, 1.15, -1.75]], fov: [50, 46] },
  { t: [T_D, T_E], set: 'D', p: [[19.9, 1.55, -0.55], [19.9, 1.55, -0.45]], lkC: 'pinky', fov: [42, 38], ui: 'full', dark: .35 },
  { t: [T_E, T_E2], set: 'E1', p: [[40.0, 1.35, 1.6], [40.0, 1.33, 1.45]], lkC: 'papa', fov: [42, 38] },
  { t: [T_E2, T_E3], set: 'E2', p: [[41.25, 1.45, 0.55], [41.25, 1.45, 0.5]], lkC: 'mummy', fov: [34, 32] },
  { t: [T_E3, T_E4], set: 'E3', p: [[38.6, 1.5, 1.4], [38.6, 1.5, 1.3]], lkC: 'bua', fov: [40, 36] },
  { t: [T_E4, T_F], set: 'E4', p: [[42.6, 1.45, -0.3], [42.7, 1.45, -0.35]], lk: [[43.3, 1.1, -1.75], [43.3, 1.12, -1.75]], fov: [44, 40] },
  { t: [T_F, T_F2], set: 'F1', track: 1, fov: [46, 44], chip: 'अगली रात · 2:14 AM' },
  { t: [T_F2, T_F3], set: 'F2', p: [[60.7, 1.65, 0.55], [60.6, 1.6, 0.25]], lk: [[60.0, 0.95, -1.2], [60.0, 0.95, -1.2]], fov: [44, 40], ui: 'mini' },
  { t: [T_F3, T_G], set: 'F3', p: [[60.25, 1.25, -0.25], [60.22, 1.25, -0.35]], lkC: 'dadi', fov: [36, 32] },
  { t: [T_G, T_H], set: 'G', p: [[61.6, 1.45, 0.6], [61.5, 1.45, 0.45]], lk: [[60.3, 1.05, -1.1], [60.3, 1.05, -1.1]], fov: [42, 40] },
  { t: [T_H, T_H2], set: 'H1', p: [[59.0, 1.9, 0.35], [59.1, 1.85, 0.25]], lk: [[60.5, 0.8, -1.35], [60.6, 0.75, -1.4]], fov: [52, 50] },
  { t: [T_H2, T_H3], set: 'H2', p: [[61.35, 1.05, -1.2], [61.33, 1.0, -1.35]], lk: [[61.25, 0.56, -1.75], [61.25, 0.56, -1.75]], fov: [40, 34], ui: 'table' },
  { t: [T_H3, T_H4], set: 'H3', p: [[61.0, 1.55, 0.3], [61.0, 1.5, 0.2]], lk: [[60.4, 1.0, -1.2], [60.4, 0.95, -1.2]], fov: [44, 42] },
  { t: [T_H4, T_PH], set: 'H4', p: [[22.1, 1.75, -0.2], [22.0, 1.72, -0.35]], lk: [[19.6, 1.15, -1.8], [19.6, 1.15, -1.8]], fov: [48, 46], dim: 1 },
  { t: [T_PH, T_LOOP], set: 'H5', p: [[60.0, 1.95, -0.3], [60.0, 1.96, -0.55]], lk: [[60.0, 1.98, -2.15], [60.0, 1.98, -2.15]], fov: [36, 30] },
  { t: [T_LOOP, 99], set: 'A', p: [[-0.62, 1.32, 0.95], [-0.68, 1.3, 0.85]], lkC: 'pinky', fov: [40, 36], ui: 'full', dark: .45, loop: 1 },
];
const shotAt = t => SH.find(s => t >= s.t[0] && t < s.t[1]) || SH[SH.length - 1];

// ——— layers + drawing helpers ———
`DRAW`

// ——— pose the world for each shot ———
const ALL = ['pinky', 'papa', 'dadaji', 'dadi', 'mummy', 'bua'];
function poseWorld(t, S) {
  for (const k of ALL) if (k !== 'dadaji') C[k].g.visible = false;
  const set = S.set, P = C.pinky, D = C.dadi;
  PK_PHONE.visible = false; DADI_PHONE.visible = false; TABLE_PHONE.visible = false;
  const lit = (ph, on) => { ph.userData.screen.visible = on; };
  P.head.rotation.set(0, 0, 0); D.head.rotation.set(0, 0, 0);
  if (set === 'A' || set === 'B') { put(P, -1.0, 0.0, 0.1); poseP(P, 'sitphone', t); PK_PHONE.visible = true; lit(PK_PHONE, true); P.head.rotation.set(0.35, 0.05, 0, 'YXZ'); }
  if (set === 'C') { const u = pr(t, T_C, T_SHUT - 0.5); put(P, lerp(19.3, 19.2, u), lerp(-1.4, -1.2, u), Math.PI - 0.7); poseP(P, t > T_SHUT - 0.7 ? 'push' : 'walk', t); }
  { let y = 0;
    if (set === 'C') y = t < T_SHUT - 0.3 ? 1.35 + 0.25 * Math.sin(t * 3.1) : lerp(1.2, 0, eio(pr(t, T_SHUT - 0.3, T_SHUT)));
    if (set === 'H4') y = t < T_SLAM - 0.25 ? 1.3 + 0.2 * Math.sin(t * 4) : 1.3 * (1 - eio(pr(t, T_SLAM - 0.25, T_SLAM)));
    TERR_DOOR.rotation.y = y; }
  if (set === 'D') { put(P, 19.9, -1.4, 0); poseP(P, 'phone', t); PK_PHONE.visible = true; lit(PK_PHONE, true); P.head.rotation.set(0.3, 0, 0, 'YXZ'); }
  if (set.startsWith('E')) {
    put(C.papa, 40.0, -0.85, 0); C.papa.bangT = T_BANG; poseP(C.papa, set === 'E1' ? 'sitbang' : 'sit', t);
    put(C.mummy, 41.35, -0.4, -0.6); put(C.bua, 38.55, -0.3, 0.5); put(D, 43.3, -2.25, 0);
    put(P, 40.6, 0.85, Math.PI); poseP(P, 'sit', t);
    C.cup.position.x = set === 'E2' ? 0.006 * Math.sin(t * 70) : 0; C.cup.rotation.z = set === 'E2' ? 0.08 * Math.sin(t * 55) : 0;
  }
  if (set === 'F1') { const u = pr(t, T_F, T_F2); put(P, 60.0, lerp(2.2, 1.2, u), Math.PI); poseP(P, 'tiptoe', t); }
  if (set === 'F2' || set === 'F3' || set === 'G') { put(D, 60.0, -1.45, 0, true, -0.42); DADI_PHONE.visible = true; lit(DADI_PHONE, true); D.head.rotation.set(0.25, 0, 0, 'YXZ'); }
  if (set === 'F2') { put(P, 60.0, 0.95, Math.PI); poseP(P, 'scared', t); }
  if (set === 'F3') D.head.rotation.set(0.15, 0.2, 0, 'YXZ');
  if (set === 'G') { put(P, 60.75, -0.95, -Math.PI / 2 + 0.2, true, -0.02); poseP(P, t > T_HUG ? 'sithug' : 'sit', t); D.head.rotation.set(0.1, 0.45, 0, 'YXZ'); DADI_PHONE.visible = t < T_HUG; }
  if (set === 'H1' || set === 'H2' || set === 'H3') {   // Dadi asleep, slid down, hands under the quilt; Pinky puts the phone on the side table
    put(D, 60.0, -1.5, 0, true, -0.66); D.head.rotation.set(-0.35, 0.35, 0.25, 'YXZ');
    put(P, 60.95, -0.7, Math.PI * 0.85); poseP(P, set === 'H1' ? 'place' : 'scared', t);
    TABLE_PHONE.visible = true; lit(TABLE_PHONE, set === 'H2' ? t > T_LIT : set === 'H3');
    if (set === 'H1' && t < T_H + 1.6) { TABLE_PHONE.visible = false; PK_PHONE.visible = true; lit(PK_PHONE, false); }
  }
  if (set === 'H5') { put(D, 60.0, -1.5, 0, true, -0.66); D.head.rotation.set(-0.35, 0.35, 0.25, 'YXZ'); }
}
function faces(t, S) {
  const set = S.set, F = {};
  F.pinky = { exp: { eyes: 'open', brows: 'worried', mouth: talk(t, ['k1']) ? 'open' : 'small' }, look: [0, 0.7] };
  if (set === 'B') F.pinky = { exp: { eyes: t < T_MSG1 + 0.3 ? 'open' : 'pop', brows: 'up', mouth: talk(t, ['k1']) ? 'open' : 'o' }, look: [0.5, 0.4] };
  if (set === 'A') F.pinky = { exp: { eyes: 'pop', brows: 'up', mouth: 'o' }, look: [0, 0.7] };
  if (set === 'C') F.pinky = { exp: { eyes: 'open', brows: 'worried', mouth: 'flat' }, look: [0, 0] };
  if (set === 'D') F.pinky = { exp: { eyes: 'pop', brows: 'up', mouth: 'wavy' }, look: [0, 0.7], sweat: 1 };
  if (set.startsWith('E')) F.pinky = { exp: { eyes: 'open', brows: 'worried', mouth: 'flat' }, look: [-0.4, 0] };
  if (set === 'F1') F.pinky = { exp: { eyes: 'open', brows: 'worried', mouth: 'small' }, look: [0, 0] };
  if (set === 'F2') F.pinky = { exp: { eyes: 'pop', brows: 'up', mouth: 'o' }, look: [0, 0] };
  if (set === 'G') F.pinky = t > T_HUG ? { exp: { eyes: 'happy', brows: 'sad', mouth: 'smile' }, tears: 1 } : { exp: { eyes: 'teary', brows: 'sad', mouth: 'small' }, look: [0, 0] };
  if (set === 'H1') F.pinky = { exp: { eyes: 'calm', brows: 'sad', mouth: 'smile' } };
  if (set === 'H3') F.pinky = { exp: { eyes: 'pop', brows: 'up', mouth: 'o' }, look: [-0.6, 0.3], sweat: 1 };
  F.papa = { exp: { eyes: 'open', brows: 'angry', mouth: talk(t, ['a1']) ? 'yell' : 'flat' } };
  F.mummy = { exp: { eyes: 'pop', brows: 'worried', mouth: talk(t, ['m1']) ? 'o' : 'wavy' }, look: [-0.3, 0] };
  F.bua = { exp: { eyes: 'pop', brows: 'up', mouth: talk(t, ['b1']) ? 'yell' : 'o' }, look: [0.3, 0] };
  F.dadi = { exp: { eyes: 'calm', brows: 'calm', mouth: talk(t, ['d1', 'd2']) ? 'open' : 'smile' }, look: [0, 0.6] };
  if (set === 'E4') F.dadi = { exp: { eyes: 'calm', brows: 'calm', mouth: 'knowing' } };
  if (set === 'F2') F.dadi = { exp: { eyes: 'open', brows: 'calm', mouth: 'smile' }, look: [0, 0.8] };
  if (set === 'G' || set === 'F3') F.dadi = { exp: { eyes: talk(t, ['d1', 'd2']) ? 'teary' : 'calm', brows: 'sad', mouth: talk(t, ['d1', 'd2']) ? 'open' : 'smile' }, look: [0.4, 0] };
  if (set.startsWith('H')) F.dadi = { exp: { eyes: 'closed', brows: 'calm', mouth: 'smile' } };
  F.dadaji = { exp: { eyes: 'happy', brows: 'calm', mouth: set === 'H5' && t > T_PH + 0.4 ? 'grin' : 'smile' } };
  return F;
}
const LOOKS = {
  pinky: { skin: '#dcaa86', fem: 1, iris: '#2a1c14', brow: '#1a1210' },
  dadi: { skin: '#c98d68', fem: 1, iris: '#2a1c14', brow: '#cfcac2', old: 1, glasses: 1, bindi: 1 },
  papa: { skin: '#c98d68', iris: '#2a1c14', brow: '#2b2421', mooch: '#2b2421' },
  mummy: { skin: '#d39c78', fem: 1, iris: '#2a1c14', brow: '#211816', bindi: 1 },
  bua: { skin: '#cf9a76', fem: 1, iris: '#2a1c14', brow: '#2a1d18', bindi: 1 },
  dadaji: { skin: '#c48a66', iris: '#2a1c14', brow: '#e2ded6', old: 1, mooch: '#f4f1ea' },
};
const HEADN = { pinky: 'pinky', dadi: 'dadi', papa: 'papa17', mummy: 'mummy', bua: 'bua17', dadaji: 'dadaji' };
const FT = group();

// ——— the family chat screen (our own design: indigo header, cream bubbles) ———
const CHAT0 = [{ who: 'बुआ', txt: '🌹 सुप्रभात सबको 🙏', tm: '7:02 AM' }, { who: 'पापा', txt: 'आज रात खाना बाहर।', tm: '6:40 PM' }, { who: 'मम्मी', txt: 'ठीक है 👍', tm: '6:41 PM' }];
function rrect2(g, x, y, ww, hh, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + ww, y, x + ww, y + hh, r); g.arcTo(x + ww, y + hh, x, y + hh, r); g.arcTo(x, y + hh, x, y, r); g.arcTo(x, y, x + ww, y, r); g.closePath(); }
function chatScreen(L, x0, y0, w, h, t, S) {
  const g = L.g, sc = w / 800; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  g.fillStyle = '#111217'; rrect2(g, x0 - 22 * sc, y0 - 22 * sc, w + 44 * sc, h + 44 * sc, 60 * sc); g.fill();
  g.fillStyle = '#efe7d8'; rrect2(g, x0, y0, w, h, 42 * sc); g.fill();
  g.save(); rrect2(g, x0, y0, w, h, 42 * sc); g.clip(); g.fillStyle = '#3b3f8f'; g.fillRect(x0, y0, w, 170 * sc); g.restore();
  g.fillStyle = '#e2a23a'; g.beginPath(); g.arc(x0 + 80 * sc, y0 + 90 * sc, 42 * sc, 0, Math.PI * 2); g.fill();
  g.restore();
  wtext(L, '🏠', x0 + 80 * sc, y0 + 106 * sc, { size: 44 * sc });
  wtext(L, 'शर्मा परिवार', x0 + 150 * sc, y0 + 82 * sc, { size: 52 * sc, col: K.white, align: 'left' });
  const typing = S.typing, dots = '.'.repeat(1 + Math.floor(t * 3) % 3);
  wtext(L, typing ? `दादाजी typing${dots}` : 'दादी, पापा, मम्मी, बुआ, पिंकी…', x0 + 150 * sc, y0 + 138 * sc, { size: 36 * sc, col: typing ? '#9ff0b0' : '#d0d2f0', align: 'left' });
  const msgs = [...CHAT0, ...(S.msgs || [])];
  let y = y0 + h - 40 * sc;
  if (typing) {
    const gg = L.g; gg.save(); gg.setTransform(1, 0, 0, 1, 0, 0); gg.fillStyle = '#ffffff'; rrect2(gg, x0 + 40 * sc, y - 80 * sc, 170 * sc, 74 * sc, 30 * sc); gg.fill();
    for (let i = 0; i < 3; i++) { gg.fillStyle = Math.floor(t * 6) % 3 === i ? '#3b3f8f' : '#a8acb8'; gg.beginPath(); gg.arc(x0 + (85 + i * 40) * sc, y - 43 * sc, 10 * sc, 0, Math.PI * 2); gg.fill(); }
    gg.restore(); y -= 110 * sc;
  }
  for (let i = msgs.length - 1; i >= 0; i--) {
    const m = msgs[i], dad = m.who === 'दादाजी', bh = 118 * sc, by = y - bh, bx = x0 + 40 * sc;
    if (by < y0 + 190 * sc) break;
    const gg = L.g; gg.save(); gg.setTransform(1, 0, 0, 1, 0, 0); gg.font = `700 ${42 * sc}px Kalam`; const bw = Math.min(w - 80 * sc, gg.measureText(m.txt).width + 60 * sc);
    gg.fillStyle = dad ? '#fff3c4' : '#ffffff'; rrect2(gg, bx, by, bw, bh, 24 * sc); gg.fill(); if (dad) { gg.strokeStyle = '#e2a23a'; gg.lineWidth = 4 * sc; gg.stroke(); } gg.restore();
    wtext(L, m.who, bx + 24 * sc, by + 38 * sc, { size: 30 * sc, col: dad ? '#c0571c' : '#3b3f8f', align: 'left' });
    wtext(L, m.txt, bx + 24 * sc, by + 88 * sc, { size: 42 * sc, col: '#1d1b22', align: 'left', reveal: m.rv ?? 1 });
    wtext(L, m.tm, bx + bw - 110 * sc, by + 36 * sc, { size: 24 * sc, col: '#8a8f99', align: 'left' });
    y = by - 22 * sc;
  }
}
function uiState(t, S) {
  const st = { typing: false, msgs: [] };
  const M1 = { who: 'दादाजी', txt: 'छत का दरवाज़ा खुला है। बंद कर दो।', tm: '2:14 AM' }, M2 = { who: 'दादाजी', txt: 'शाबाश बेटा। 👍', tm: '2:16 AM' }, M3 = { who: 'दादाजी', txt: 'इसका ध्यान रखना, पिंकी। ❤️', tm: '2:21 AM' };
  if (S.set === 'A') st.typing = true;
  if (S.set === 'B') { st.typing = t < T_MSG1; if (t >= T_MSG1) st.msgs = [{ ...M1, rv: pr(t, T_MSG1, T_MSG1 + 0.5) }]; }
  if (S.set === 'D') { st.msgs = [M1]; st.typing = t < T_MSG2; if (t >= T_MSG2) st.msgs.push({ ...M2, rv: pr(t, T_MSG2, T_MSG2 + 0.4) }); }
  if (S.set === 'F2') { st.msgs = [M1, M2]; st.typing = true; }
  if (S.set === 'H2') { st.msgs = [M1, M2]; st.typing = t > T_LIT + 0.2 && t < T_MSG3; if (t >= T_MSG3) st.msgs.push({ ...M3, rv: pr(t, T_MSG3, T_MSG3 + 0.6) }); }
  if (S.loop) { st.msgs = [M1, M2, M3]; st.typing = true; }
  return st;
}
function drawUI(t, S) {
  if (!S.ui) return;
  const SS = { ...S, ...uiState(t, S) };
  if (S.ui === 'full') { const g = SUBT.g; g.save(); g.fillStyle = `rgba(4,6,16,${S.dark})`; g.fillRect(0, 0, W, H); g.restore(); chatScreen(SUBT, 150, 300, 780, 1140, t, SS); }
  if (S.ui === 'side') chatScreen(SUBT, 600, 300, 440, 650, t, SS);
  if (S.ui === 'mini') chatScreen(SUBT, 620, 330, 400, 590, t, SS);
  if (S.ui === 'table' && t > T_LIT) { const u = back1(pr(t, T_LIT, T_LIT + 0.35)); chatScreen(SUBT, 540 - 390 * u, 330, 780 * u + 1, 1100 * u + 1, t, SS); }
}
function phoneGlow(ph, k = 1) {
  if (!shown(ph) || !ph.userData.screen.visible) return;
  ph.updateWorldMatrix(true, false); const a = proj(V(0, 0, 0.02).applyMatrix4(ph.matrixWorld)), b = proj(V(0.3, 0, 0.02).applyMatrix4(ph.matrixWorld)), r = Math.hypot(b[0] - a[0], b[1] - a[1]) * 2.2;
  if (!(r > 1)) return;
  const g = GLOW.g; g.save(); const gr = g.createRadialGradient(a[0], a[1], 0, a[0], a[1], r); gr.addColorStop(0, `rgba(170,215,255,${0.5 * k})`); gr.addColorStop(1, 'rgba(170,215,255,0)'); g.fillStyle = gr; g.fillRect(a[0] - r, a[1] - r, 2 * r, 2 * r); g.restore();
}
function chip(t, S) {
  if (S.chip && t < S.t[0] + 2.0) tag(540, 410, S.chip, '#ffd36a', 58, 'rgba(20,19,26,0.9)');
  if (S.set === 'E1' && t < T_E + 1.6) tag(540, 410, 'अगली सुबह', '#ffd36a', 58, 'rgba(20,19,26,0.9)');
  if (S.set === 'H3') tag(540, 410, 'दादी के दोनों हाथ… रजाई के अंदर', '#ff8a7a', 46, 'rgba(20,19,26,0.92)');
}
function title(t) {
  if (t < 2.2 || t > T_B - 0.05) return;
  const u = back1(pr(t, 2.2, 2.5)); box(540, 190, 330 * u + 1, 70 * u + 1, 'rgba(59,63,143,0.95)');
  wtext(SUBT, 'दादाजी typing…', 540, 222, { size: 84 * u + 1, col: K.white });
}
function endCard(t) {
  if (t < END) return;
  const g = SUBT.g; g.save(); g.fillStyle = 'rgba(10,10,20,0.93)'; g.fillRect(0, 1180, W, 740); g.restore();
  wtext(SUBT, 'अपने फ़ैमिली ग्रुप में भेजो 🥹', 540, 1290, { size: 62, col: '#f6e7c9', reveal: pr(t, END + 0.05, END + 0.45) });
  wtext(SUBT, 'और दादा-दादी को एक बार फ़ोन कर लो ❤️', 540, 1385, { size: 48, col: '#ffd36a', reveal: pr(t, END + 0.45, END + 0.85) });
  const u = back1(pr(t, END + 0.9, END + 1.2)); box(540, 1520, 340 * u + 1, 56 * u + 1, 'rgba(59,63,143,0.97)');
  wtext(SUBT, 'अगला पन्ना कल', 540, 1544, { size: 64 * u + 1, col: K.white });
  wtext(SUBT, 'Subscribe & Follow करो · @pannapalatkahani', 540, 1650, { size: 44, col: '#ffd36a', reveal: pr(t, END + 1.3, END + 1.8) });
}

let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const S = shotAt(t);
  poseWorld(t, S); scene.updateMatrixWorld(true);
  const e = eio(clamp((t - S.t[0]) / (S.t[1] - S.t[0])));
  let pos, look, fov = lerp(S.fov[0], S.fov[1], e);
  if (S.track) { const h = headW(C.pinky); pos = [h.x + 0.15, 1.62, h.z - 1.3]; look = [h.x, h.y - 0.08, h.z]; }
  else { pos = S.p[0].map((v, i) => lerp(v, S.p[1][i], e)); look = S.lkC ? headW(C[S.lkC]).toArray().map((v, i) => v + (S.lkOff ? S.lkOff[i] : i === 1 ? -0.05 : 0)) : S.lk[0].map((v, i) => lerp(v, S.lk[1][i], e)); }
  const shk = (t0, d, a) => t > t0 && t < t0 + d ? a * (1 - pr(t, t0, t0 + d)) : 0, sa = shk(T_BANG, 0.4, 0.02) + shk(T_SLAM, 0.5, 0.03) + shk(T_MSG3, 0.4, 0.012);
  if (LOOK2) { const fr = Math.round(t * 24), flip = fr % 2 ? 1 : -1; pos = [pos[0] + sa * 0.9 * flip, pos[1] + sa * 0.6 * flip, pos[2]]; }
  else pos = [pos[0] + sa * Math.sin(t * 61), pos[1] + sa * Math.cos(t * 53), pos[2]];
  cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(...pos); cam.lookAt(V(...look));
  if (LOOK2 && ['D', 'F2', 'H3', 'H4'].includes(S.set)) cam.rotateZ((S.set === 'H3' ? -4.5 : 4) * Math.PI / 180);
  scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  const dof = LOOK2 && (S.lkC || ['E4', 'H2', 'H5'].includes(S.set));
  if (dof) {   // far regions first, blurred; then everything within ~1 m of the focus, sharp
    const fd = cam.position.distanceTo(V(...look)) + 0.35, px = fov < 38 ? 9 : 7, far = {};
    for (const id in Sh) far[id] = regionDist(+id) > fd;
    const farSh = {}, nearSh = {}; for (const id in Sh) (far[id] ? farSh : nearSh)[id] = Sh[id];
    drawRegions(farSh); if (LOOK3) paintTextures(farSh); blurLayer(SC.f, px); blurLayer(SC.l, px);
    if (LOOK3) { const t2 = SC.f.g; } drawRegions(nearSh); if (LOOK3) paintTextures(nearSh);
  } else { drawRegions(Sh); if (LOOK3) paintTextures(Sh); }
  glows(Sh, 1);
  for (const ph of [PK_PHONE, DADI_PHONE, TABLE_PHONE]) phoneGlow(ph, 1);
  const Fc = faces(t, S);
  for (const k of ALL) {
    if (!shown(C[k].head)) continue;
    let ex = Fc[k].exp; if (LOOK2 && ['open', 'pop', 'half', 'sad', 'teary'].includes(ex.eyes) && blinkAt(t, ALL.indexOf(k) + 1)) ex = { ...ex, eyes: 'closed' };
    clearGroup(FT); faceOn(FT, C[k], { ...LOOKS[k], ...Fc[k], exp: ex, t }, 300 + 40 * ALL.indexOf(k)); maskTo(FT, Sh, [HEADN[k]]);
    for (const L of ['k', 'f', 'l']) { const g = FACE[L].g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(FT[L].c, 0, 0); g.restore(); }
  }
  { const g = FX.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    if (!S.set.startsWith('E')) { g.fillStyle = S.dim ? 'rgba(8,12,40,0.5)' : 'rgba(8,12,40,0.28)'; g.fillRect(0, 0, W, H); } else { g.fillStyle = 'rgba(255,230,170,0.08)'; g.fillRect(0, 0, W, H); }
    if (S.set === 'H5') { const h = proj(V(60.0, 1.95, -2.1)); const gr = g.createRadialGradient(h[0], h[1], 0, h[0], h[1], 520); gr.addColorStop(0, `rgba(255,230,170,${0.3 * pr(t, T_PH, T_PH + 0.6)})`); gr.addColorStop(1, 'rgba(255,230,170,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H); }
    const fl = (t0, d, a0, col = '255,255,255') => { if (t > t0 && t < t0 + d) { g.fillStyle = `rgba(${col},${a0 * (1 - pr(t, t0, t0 + d))})`; g.fillRect(0, 0, W, H); } };
    fl(T_MSG3, 0.25, 0.35, '180,220,255'); fl(T_SLAM, 0.2, 0.4);
    if (t >= END) { g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(0, 0, W, H); }
    g.restore(); }
  drawUI(t, S);
  if (!NOSUBS) { subTo(t); title(t); chip(t, S); }
  endCard(t);
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: S.set.startsWith('E') ? 0.3 : 0.5, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }

// ——— events (for the mix) ———
export const EV = [];
const ev = (t, type, o = {}) => EV.push({ t: +t.toFixed(3), type, ...o });
SUBS.forEach(S => { if (S.vo) ev(S.vt, 'voice', { id: S.vo, who: S.who }); });
ev(0, 'night', { dur: T_E }); ev(0.4, 'typing', { dur: 4.8 }); ev(T_MSG1, 'ping'); ev(T_C, 'wind', { dur: T_D + 2 - T_C }); ev(T_C, 'creak'); ev(T_C + 1.6, 'creak'); ev(T_SHUT, 'slam'); ev(T_MSG2 - 0.2, 'buzz'); ev(T_MSG2, 'ping');
ev(T_E, 'morning', { dur: T_F - T_E }); ev(T_BANG, 'bang'); ev(T_E2, 'rattle', { dur: 1.3 }); ev(T_E4, 'roll', { dur: 2.0 });
ev(T_F, 'night', { dur: DUR - T_F }); ev(T_F, 'clock', { dur: 4.0 }); ev(T_F, 'steps', { dur: 2.3 }); ev(T_F2, 'typing', { dur: 2.5 }); ev(T_LIT, 'buzz'); ev(T_LIT + 0.2, 'typing', { dur: 1.4 }); ev(T_MSG3, 'ping');
ev(T_H4, 'wind', { dur: 1.8 }); ev(T_SLAM, 'slam'); ev(T_LOOP + 0.2, 'typing', { dur: 2.5 }); ev(END, 'write', { dur: 1.6 });
[['A', 0], ['B', T_B], ['C', T_C], ['D', T_D], ['E', T_E], ['E2', T_E2], ['E3', T_E3], ['E4', T_E4], ['F', T_F], ['F2', T_F2], ['F3', T_F3], ['G', T_G], ['HUG', T_HUG], ['H', T_H], ['H2', T_H2], ['M3', T_MSG3], ['H3', T_H3], ['H4', T_H4], ['SL', T_SLAM], ['PH', T_PH], ['L', T_LOOP], ['Z', END]].forEach(([id, t]) => ev(t, 'cue', { id }));
