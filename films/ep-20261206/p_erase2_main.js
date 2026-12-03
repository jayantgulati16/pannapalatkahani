function poseRig(Rg, mode, t) {
  const walk = mode === 'walk', run = mode === 'run', sit = mode === 'sit';
  const f = run ? 2.3 : 1.5, ph = t * Math.PI * 2 * f;
  Rg.hips.position.y = sit ? 0.47 : 0.92 + (run ? 0.045 * Math.abs(Math.sin(ph)) : walk ? 0.02 * Math.abs(Math.sin(ph)) : 0);
  Rg.tor.rotation.x = run ? 0.3 : sit ? 0.12 : mode === 'tear' ? -0.06 : mode === 'cry' ? 0.18 : 0.04;
  for (const s of [-1, 1]) {
    const a = Math.sin(ph + (s > 0 ? 0 : Math.PI)), L = Rg.legs[s], A = Rg.arms[s];
    if (sit) { L.hj.rotation.x = -1.5; L.kj.rotation.x = 1.45; }
    else if (run || walk) { L.hj.rotation.x = -(run ? 0.8 : 0.42) * a; L.kj.rotation.x = run ? 0.25 + 1.05 * Math.max(0, -a) : 0.08 + 0.5 * Math.max(0, -a); }
    else if (mode === 'tear') { L.hj.rotation.set(s > 0 ? -0.15 : 0.12, 0, s * 0.12); L.kj.rotation.x = 0.1; }
    else { L.hj.rotation.x = s > 0 ? -0.05 : 0.04; L.kj.rotation.x = 0.04; }
    if (run) { A.sj.rotation.set(0.85 * a, 0, s * 0.12); A.ej.rotation.set(-1.35, 0, 0); }
    else if (mode === 'tear') { A.sj.rotation.set(-1.0, 0, s * 0.55); A.ej.rotation.set(-0.9, 0, -s * 0.5); }
    else if (mode === 'phone') { if (s > 0) { A.sj.rotation.set(-0.75, 0, 0.1); A.ej.rotation.set(-1.35, 0.3, 0); } else { A.sj.rotation.set(-0.5, 0, -0.1); A.ej.rotation.set(-1.4, -0.3, 0); } }
    else if (mode === 'cry') { A.sj.rotation.set(-0.9, 0, s * 0.15); A.ej.rotation.set(-2.1, 0, 0); }
    else if (mode === 'wave' && s > 0) { A.sj.rotation.set(-0.2, 0, 1.9); A.ej.rotation.set(-0.3, 0, 0.6 + 0.3 * Math.sin(t * 9)); }
    else if (sit) { A.sj.rotation.set(-0.35, 0, s * 0.1); A.ej.rotation.set(-1.0, 0, 0); }
    else { A.sj.rotation.set(walk ? 0.3 * a : 0.04, 0, s * 0.12); A.ej.rotation.set(-0.2, 0, 0); }
  }
  if (mode === 'floor') {
    Rg.hips.position.y = 0.17; Rg.tor.rotation.x = 0.22;
    for (const s of [-1, 1]) { const L = Rg.legs[s], A = Rg.arms[s]; L.hj.rotation.set(-1.45, 0, s * 0.75); L.kj.rotation.set(2.35, 0, 0); A.sj.rotation.set(-0.7, 0, s * 0.2); A.ej.rotation.set(-0.9, -s * 0.35, 0); }
  }
  Rg.head.rotation.x = run ? -0.22 : sit ? 0.12 : mode === 'cry' ? 0.3 : mode === 'phone' ? 0.3 : -0.04;
}

reg('arTee', '#e3a737', { ow: 4 }); reg('arTrack', '#8d9099', { ow: 4 }); reg('arStripe', '#d9dbe0', { ow: 2 }); reg('arSkin', '#b07a55', { ow: 4 }); reg('arHead', '#b07a55', { ow: 4.5, head: 'aarav', shade: 0 });
reg('arHair', '#16110f', { ow: 4 }); reg('sneak', '#f2f0ea', { ow: 3.5 }); reg('pencil', '#f2b632', { ow: 2.5 }); reg('eraser', '#f29ab8', { ow: 2 }); reg('band', '#1d1c22', { ow: 2.5 });
reg('st1', '#3f7fd0', { ow: 0, shade: 0 }); reg('st2', '#d94a4a', { ow: 0, shade: 0 }); reg('st3', '#4caf6a', { ow: 0, shade: 0 }); reg('st4', '#7a5ad0', { ow: 0, shade: 0 });
reg('peShirt', '#c9dced', { ow: 4 }); reg('peCuff', '#e4eef6', { ow: 3 }); reg('peTrou', '#4a4d57', { ow: 4 }); reg('peSkin', '#b47f5a', { ow: 4 }); reg('peHead', '#b47f5a', { ow: 4.5, head: 'papaE', shade: 0 });
reg('peHair', '#1c1816', { ow: 4 }); reg('peGrey', '#8d8b8f', { ow: 3 }); reg('belt', '#6b4226', { ow: 3 }); reg('buckle', '#c9ccd2', { ow: 2.5 }); reg('steel', '#c3c7cf', { ow: 2.5 }); reg('btn', '#7f97ad', { ow: 0, shade: 0 }); reg('oxford', '#1f1d22', { ow: 3.5 });
reg('paperP', '#f0a35a', { ow: 3 }); reg('paperS', '#9a6fbf', { ow: 0, shade: 0 }); reg('paperB', '#4f86a8', { ow: 0, shade: 0 });
function aaravRig(p) {
  const c = person(p, { shirt: 'arTee', trou: 'arTrack', skin: 'arSkin', head: 'arHead', hair: 'arHair', shoe: 'sneak' }, { thin: 1, short: 1, hair: 'messy', hs: [0.98, 1.02, 0.98] });
  const hd = c.head;   // pencil tucked behind the right ear
  const pc = limb(hd, 'pencil', V(0.118, 0.1, 0.02), V(0.15, -0.0, -0.075), 0.011); ball(hd, 'eraser', 0.151, -0.004, -0.078, 0.013);
  for (const [nm, x, y] of [['st1', -0.06, 0.25], ['st2', 0.05, 0.16], ['st3', 0.08, 0.33], ['st4', -0.03, 0.08], ['st1', 0.0, 0.38]]) ball(c.tor, nm, x, y, 0.118, 0.014, 1, 1, 0.3);
  for (const s of [-1, 1]) { const hj = c.legs[s].hj; limb(hj, 'arStripe', V(s * 0.068, 0, 0), V(s * 0.062, -0.43, 0), 0.006); limb(c.legs[s].kj, 'arStripe', V(s * 0.058, 0, 0), V(s * 0.05, -0.38, 0), 0.006); }
  const ej = c.arms[1].ej; const b = cylm(ej, 'band', 0, -0.2, 0, 0.046, 0.046, 0.045, 16);
  return c;
}
function papaRig(p) {
  const c = person(p, { shirt: 'peShirt', cuff: 'peCuff', trou: 'peTrou', skin: 'peSkin', head: 'peHead', hair: 'peHair', grey: 'peGrey', shoe: 'oxford' }, { wide: 1, belly: 1, rolled: 1, jaw: 1, hair: 'side', hs: [1.04, 1.0, 1.0] });
  open3(c.hips, 'belt', 0, 0.06, 0, 0.192, 0.192, 0.05, 28).scale.set(1.12, 1, 0.9); boxm(c.hips, 'buckle', -0.025, 0.04, 0.165, 0.025, 0.08, 0.175);
  for (let i = 0; i < 4; i++) ball(c.tor, 'btn', 0, 0.42 - i * 0.1, i < 2 ? 0.14 : 0.2, 0.009);
  for (const s of [-1, 1]) { const col = boxm(c.tor, 'peShirt', -0.045, 0.5, 0.07, 0.045, 0.56, 0.08); col.position.x = s * 0.04; col.rotation.z = s * 0.55; }
  cylm(c.arms[-1].ej, 'steel', 0, -0.2, 0, 0.047, 0.047, 0.04, 16);
  return c;
}
function paintingHalf(p, side) {   // a torn half of the scooter painting, held in a hand
  const g = G(p, 0, -0.06, 0.06); g.rotation.set(-1.25, 0, side * 0.15);
  boxm(g, 'paperP', side > 0 ? 0 : -0.2, -0.15, 0, side > 0 ? 0.2 : 0, 0.15, 0.004);
  boxm(g, 'paperS', side > 0 ? 0.01 : -0.19, 0.05, 0.004, side > 0 ? 0.19 : -0.01, 0.14, 0.006);
  ball(g, 'paperB', side * 0.1, -0.06, 0.006, 0.05, 1, 0.7, 0.2);
  return g;
}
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
const placeAt = (p, x, z, yaw) => { const g = G(p, x, 0, z); g.rotation.y = yaw; return g; };
function put(c, x, z, yaw, vis = true, y = 0) { const g = c.root || c.g.parent; g.position.set(x, y, z); g.rotation.y = yaw; c.g.visible = vis; }
const headW = c => { c.head.updateWorldMatrix(true, false); return V(0, 0, 0).applyMatrix4(c.head.matrixWorld); };
// ——— LOOK 2 (2 Dec look test, ideas from the claude-animated-shorts study notes): background lens blur on character
// shots, blinks every 0.5–2.3 s, a dutch roll on scary beats, impact shakes that flip sign every frame and decay over 7 f ———
const LOOK3 = true, LOOK2 = true;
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
const T = {"p0": 0.15, "r1": 1.35, "n1": 1.5, "app": 2.45, "x1": 6.9, "cu_panic": 11.6, "app_b": 14.6, "s1b": 16.884, "a1": 17.084, "s2": 18.724, "p1": 19.024, "leave": 24.547, "doorclose": 25.297, "s3": 25.397, "n2": 25.597, "s4": 27.813, "n3": 28.213, "alm": 28.313, "lid": 29.813, "paint": 33.19, "diary": 37.612, "p2": 38.112, "cry": 42.988, "s6": 45.583, "x2": 45.883, "s6c": 51.318, "a2": 51.518, "flash": 53.555, "s7": 53.805, "p3": 54.305, "s8": 57.291, "n4": 58.691, "end": 61.497, "n5": 61.897, "fin": 66.434};
export const SUBS = [
  { vo: 'p0', who: 'P', vt: 0.15, d: 1.036 },
  { vo: 'n1', who: 'N', vt: 1.5, d: 5.15 },
  { vo: 'x1', who: 'X', vt: 6.9, d: 9.834 },
  { vo: 'a1', who: 'A', vt: 17.084, d: 1.29 },
  { vo: 'p1', who: 'P', vt: 19.024, d: 5.423 },
  { vo: 'n2', who: 'N', vt: 25.597, d: 1.616 },
  { vo: 'n3', who: 'N', vt: 28.213, d: 9.049 },
  { vo: 'p2', who: 'P', vt: 38.112, d: 7.171 },
  { vo: 'x2', who: 'X', vt: 45.883, d: 5.185 },
  { vo: 'a2', who: 'A', vt: 51.518, d: 1.837 },
  { vo: 'p3', who: 'P', vt: 54.305, d: 2.786 },
  { vo: 'n4', who: 'N', vt: 58.691, d: 2.406 },
  { vo: 'n5', who: 'N', vt: 61.897, d: 3.537 }
];
export const DUR = 66.434;
// ═══════════════════════ Erase-X (भाग 2) — Ep 19, 6 Dec · 3D cartoon + HyperFrames editing layer ═══════════════════════
// The page renders ONLY the 3D world + faces; subtitles, the Erase-X phone UI, the rip insert, the notification and the end card
// are composited afterwards in Python (/home/claude/ep18/post3d.py) on the same timeline as the voices (T).
reg('awWall', '#4a4f78', { ow: 0, shade: 0 }); reg('awFloor', '#3a3550', { ow: 0, shade: 0 }); reg('pwWall', '#3e4a6e', { ow: 0, shade: 0 }); reg('pwFloor', '#2c3248', { ow: 0, shade: 0 });
reg('dWall', '#efe0c4', { ow: 0, shade: 0 }); reg('dFloor', '#d6c8ae', { ow: 0, shade: 0 }); reg('rug', '#9c4a3c', { ow: 2.5 }); reg('rug2', '#d9a54a', { ow: 0, shade: 0 });
reg('wood', '#9b6a42', { ow: 3 }); reg('woodD', '#6b4428', { ow: 3 }); reg('canvasW', '#f7f3ea', { ow: 3 }); reg('quilt', '#c2456a', { ow: 3.5 }); reg('quiltB', '#5b6fb0', { ow: 3.5 }); reg('pillow', '#f4efe4', { ow: 3 });
reg('night', '#162244', { ow: 3, shade: 0 }); reg('moon', '#fff4c8', { ow: 0, shade: 0, glow: 1 }); reg('cityL', '#ff7ad9', { ow: 0, shade: 0, glow: 1 }); reg('cityL2', '#5ef0ff', { ow: 0, shade: 0, glow: 1 });
reg('lampOn', '#ffe1a0', { ow: 0, shade: 0, glow: 1 }); reg('holo', '#5ef0ff', { ow: 0, shade: 0, glow: 1 }); reg('lampB', '#d8d4c8', { ow: 3 });
reg('pt1', '#e2793a', { ow: 0, shade: 0 }); reg('pt2', '#6a8fd6', { ow: 0, shade: 0 }); reg('pt3', '#5aa86a', { ow: 0, shade: 0 }); reg('pt4', '#c95a8a', { ow: 0, shade: 0 }); reg('frameW', '#6b3f22', { ow: 3 });
reg('almirah', '#8a5a34', { ow: 3.5 }); reg('almD', '#6b4428', { ow: 2.5 }); reg('steelB', '#c3c7cf', { ow: 2.5 }); reg('glass', '#dfeef6', { ow: 2.5 }); reg('clockF', '#f6f1e4', { ow: 3 });
reg('chair', '#a87447', { ow: 3 }); reg('kettle', '#c9ced6', { ow: 3 }); reg('cupW', '#f4f1e8', { ow: 2.5 }); reg('newsP', '#efece4', { ow: 2.5 }); reg('newsL', '#9a98a3', { ow: 0, shade: 0 });
reg('doorW', '#8a5a34', { ow: 3.5 }); reg('rack', '#7d7f86', { ow: 2.5 }); reg('shoeR', '#c0573c', { ow: 2 }); reg('shoeB', '#2f3a5a', { ow: 2 }); reg('winDay', '#fff2c2', { ow: 3, shade: 0, glow: 1 }); reg('curtain', '#efe6cf', { ow: 2.5 });
reg('pdWall', '#f1dfb8', { ow: 0, shade: 0 }); reg('pdFloor', '#cdbb98', { ow: 0, shade: 0 }); reg('trunk', '#5f7f8f', { ow: 3 }); reg('trunkD', '#3f5866', { ow: 2.5 }); reg('rust', '#a8693a', { ow: 0, shade: 0 });
reg('paperW', '#f7f3ea', { ow: 2 }); reg('tape', '#e9f4f7', { ow: 1.5 }); reg('sunsetP', '#f0a35a', { ow: 2 }); reg('scooterP', '#4f86a8', { ow: 0, shade: 0 }); reg('shelf', '#7d5434', { ow: 2.5 });
reg('calendar', '#fbf8ee', { ow: 2.5 }); reg('calRed', '#d8432f', { ow: 0, shade: 0 }); reg('photoBg', '#e8dcc0', { ow: 0, shade: 0 }); reg('book1', '#3f6fb0', { ow: 2 }); reg('book2', '#c9483a', { ow: 2 }); reg('book3', '#e2b64a', { ow: 2 });
Object.assign(TEXN, { pdWall: 'plaster', pdFloor: 'tile', trunk: 'speckle', awWall: 'plaster', pwWall: 'plaster', dWall: 'plaster', awFloor: 'tile', pwFloor: 'tile', dFloor: 'tile', wood: 'wood', woodD: 'wood', chair: 'wood', almirah: 'wood', doorW: 'wood',
  quilt: 'print', quiltB: 'print', pillow: 'weave', rug: 'print', arTee: 'weave', peShirt: 'weave', canvasW: 'paper', calendar: 'paper', newsP: 'paper' });

let N, scene, cam, SEPIA = 0, C = {}, PH, HALVES = [], HALVES2 = [], NEWS, BEDQ, DOOR, ALM = [], LID;
const COLF = c => c;
function painting(p, x, y, z, w, h, cols, yaw = 0) { const g = G(p, x, y, z); g.rotation.y = yaw; boxm(g, 'frameW', -w / 2 - 0.03, -h / 2 - 0.03, -0.02, w / 2 + 0.03, h / 2 + 0.03, 0.0);
  boxm(g, cols[0], -w / 2, -h / 2, 0.0, w / 2, h / 2, 0.01); boxm(g, cols[1], -w / 2, -h / 2, 0.01, w / 2, -h / 6, 0.012); ball(g, cols[2], w * 0.2, h * 0.12, 0.012, Math.min(w, h) * 0.18, 1, 1, 0.2); return g; }
function chairAt(p, x, z, yaw) { const g = G(p, x, 0, z); g.rotation.y = yaw; boxm(g, 'chair', -0.22, 0.44, -0.22, 0.22, 0.48, 0.22);
  for (const [a, b] of [[-0.19, -0.19], [0.19, -0.19], [-0.19, 0.19], [0.19, 0.19]]) boxm(g, 'chair', a - 0.02, 0, b - 0.02, a + 0.02, 0.44, b + 0.02);
  boxm(g, 'chair', -0.22, 0.48, -0.22, 0.22, 0.95, -0.18); return g; }
function build() {
  scene = new THREE.Scene(); MAP = R;
  // ——— Aarav's room (x≈0), night, 2035: easel, paintings everywhere, desk + lamp + a holographic clock, a window on a neon city ———
  room(scene, -2.4, 2.4, -2.4, 2.8, 'awWall', 'awFloor');
  boxm(scene, 'rug', -1.2, 0.0, -0.6, 1.0, 0.012, 1.4); boxm(scene, 'rug2', -0.9, 0.012, -0.3, 0.7, 0.014, 1.1);
  boxm(scene, 'wood', -2.3, 0.72, -2.3, -0.9, 0.77, -1.6); for (const [x, z] of [[-2.25, -2.25], [-0.95, -2.25], [-2.25, -1.65], [-0.95, -1.65]]) boxm(scene, 'wood', x - 0.03, 0, z - 0.03, x + 0.03, 0.72, z + 0.03);
  cylm(scene, 'lampB', -1.2, 0.95, -2.05, 0.015, 0.015, 0.36, 8); ball(scene, 'lampOn', -1.2, 1.15, -2.0, 0.08, 1.3, 0.7, 1);
  for (let i = 0; i < 5; i++) boxm(scene, ['book1', 'book2', 'book3'][i % 3], -2.2 + i * 0.07, 0.77, -2.25, -2.15 + i * 0.07, 1.0 - (i % 2) * 0.05, -2.05);
  add(M(new THREE.TorusGeometry(0.16, 0.012, 8, 40), 'holo'), -1.6, 1.42, -2.1, scene); ball(scene, 'holo', -1.6, 1.42, -2.1, 0.02);
  // easel + blank canvas
  const ez = G(scene, -0.6, 0, -1.0); ez.rotation.y = 0.5;
  for (const [a, b] of [[-0.3, 0.12], [0.3, 0.12], [0, -0.35]]) { const l = limb(ez, 'wood', V(a * 0.4, 1.7, 0), V(a, 0, b), 0.02); }
  boxm(ez, 'wood', -0.4, 0.75, 0.0, 0.4, 0.8, 0.12); boxm(ez, 'canvasW', -0.38, 0.8, 0.06, 0.38, 1.55, 0.09);
  // paintings on the walls
  const PC = [['pt1', 'pt2', 'moon'], ['pt3', 'pt1', 'pt4'], ['pt2', 'pt4', 'pt1'], ['pt4', 'pt3', 'moon'], ['pt1', 'pt3', 'pt2']];
  [[-2.38, 1.7, -0.9, 0.5, 0.6], [-2.38, 1.55, 0.0, 0.42, 0.55], [-2.38, 2.15, -0.3, 0.38, 0.3], [-2.38, 1.6, 0.9, 0.45, 0.4]].forEach(([x, y, z, w, h], i) => painting(scene, x + 0.02, y, z, w, h, PC[i], Math.PI / 2));
  [[-0.2, 2.0, -2.38, 0.5, 0.4], [0.5, 1.75, -2.38, 0.35, 0.5], [-0.7, 1.95, -2.38, 0.3, 0.3]].forEach(([x, y, z, w, h], i) => painting(scene, x, y, z + 0.02, w, h, PC[(i + 2) % 5]));
  // window with a neon city
  boxm(scene, 'frameW', 1.1, 1.0, -2.39, 2.1, 2.2, -2.36); boxm(scene, 'night', 1.16, 1.06, -2.36, 2.04, 2.14, -2.35);
  for (let i = 0; i < 9; i++) boxm(scene, i % 2 ? 'cityL' : 'cityL2', 1.22 + (i % 3) * 0.28, 1.15 + Math.floor(i / 3) * 0.28, -2.35, 1.3 + (i % 3) * 0.28, 1.22 + Math.floor(i / 3) * 0.28, -2.345);
  // bed on the right
  { const b = G(scene, 1.7, 0, 0.4); boxm(b, 'woodD', -0.5, 0, -1.0, 0.5, 0.4, 1.0); boxm(b, 'quiltB', -0.52, 0.4, -0.6, 0.52, 0.52, 1.02); ball(b, 'pillow', 0, 0.48, -0.8, 0.18, 2.2, 0.45, 0.9); }
  // ——— Papa's bedroom (x≈20), night ———
  room(scene, 17.6, 22.4, -2.4, 2.6, 'pwWall', 'pwFloor');
  { const b = G(scene, 19.6, 0, -1.2); boxm(b, 'woodD', -0.8, 0, -1.0, 0.8, 0.45, 1.0); boxm(b, 'woodD', -0.8, 0, -1.08, 0.8, 1.05, -1.0);
    BEDQ = boxm(b, 'quilt', -0.82, 0.45, -0.5, 0.82, 0.78, 1.02); for (const s of [-1, 1]) ball(b, 'pillow', s * 0.38, 0.52, -0.82, 0.17, 1.7, 0.45, 0.9); }
  boxm(scene, 'wood', 18.4, 0, -2.3, 18.85, 0.55, -1.85); cylm(scene, 'glass', 18.55, 0.62, -2.05, 0.035, 0.03, 0.12, 12); boxm(scene, 'steelB', 18.65, 0.555, -2.15, 18.78, 0.565, -2.05);
  { const a = G(scene, 21.5, 0, -2.0); boxm(a, 'almirah', -0.55, 0, -0.3, 0.55, 2.1, 0.3); boxm(a, 'almD', -0.01, 0.1, 0.3, 0.01, 2.0, 0.31); for (const s of [-1, 1]) boxm(a, 'steelB', s * 0.06 - 0.01, 1.0, 0.3, s * 0.06 + 0.01, 1.2, 0.33); }
  boxm(scene, 'frameW', 22.37, 1.0, -0.6, 22.4, 2.1, 0.6); boxm(scene, 'night', 22.35, 1.06, -0.54, 22.37, 2.04, 0.54); ball(scene, 'moon', 22.34, 1.8, 0.25, 0.1);
  cylm(scene, 'clockF', 20.6, 2.2, -2.38, 0.18, 0.18, 0.03, 24).rotation.x = Math.PI / 2;
  painting(scene, 18.2, 1.8, -2.37, 0.5, 0.42, ['photoBg', 'pt2', 'pt1']);
  // ——— dining room (x≈40), morning ———
  room(scene, 37.4, 44.6, -2.3, 3.0, 'dWall', 'dFloor');
  boxm(scene, 'rug', 38.4, 0, -1.0, 41.8, 0.01, 1.2);
  boxm(scene, 'wood', 39.0, 0.72, -0.55, 41.2, 0.78, 0.55); for (const [x, z] of [[39.1, -0.45], [41.1, -0.45], [39.1, 0.45], [41.1, 0.45]]) boxm(scene, 'wood', x - 0.04, 0, z - 0.04, x + 0.04, 0.72, z + 0.04);
  chairAt(scene, 39.6, -0.85, 0); chairAt(scene, 40.6, -0.85, 0); chairAt(scene, 41.55, 0.0, -Math.PI / 2);
  cylm(scene, 'kettle', 40.85, 0.87, -0.3, 0.09, 0.11, 0.18, 20); ball(scene, 'kettle', 40.85, 0.97, -0.3, 0.06, 1, 0.5, 1);
  for (const [x, z] of [[39.5, 0.2], [40.6, 0.25], [40.9, -0.2]]) cylm(scene, 'cupW', x, 0.82, z, 0.04, 0.035, 0.08, 14);
  boxm(scene, 'newsP', 40.3, 0.78, 0.05, 40.6, 0.79, 0.4);
  boxm(scene, 'winDay', 42.55, 0, -2.6, 43.65, 2.2, -2.55); boxm(scene, 'dWall', 42.55, 0, -2.55, 42.6, 2.2, -2.28); boxm(scene, 'dWall', 43.6, 0, -2.55, 43.65, 2.2, -2.28);
  DOOR = G(scene, 42.6, 0, -2.27); boxm(DOOR, 'doorW', 0, 0, -0.025, 1.0, 2.15, 0.025); ball(DOOR, 'steelB', 0.9, 1.05, 0.04, 0.03);
  boxm(scene, 'rack', 43.9, 0, -2.25, 44.5, 0.8, -1.9); for (let i = 0; i < 4; i++) boxm(scene, i % 2 ? 'shoeR' : 'shoeB', 43.95 + (i % 2) * 0.28, 0.05 + Math.floor(i / 2) * 0.38, -2.2, 44.2 + (i % 2) * 0.28, 0.15 + Math.floor(i / 2) * 0.38, -1.95);
  boxm(scene, 'frameW', 37.4, 1.0, -1.4, 37.44, 2.2, -0.2); boxm(scene, 'winDay', 37.44, 1.06, -1.34, 37.45, 2.14, -0.26);
  for (const s of [-1, 1]) boxm(scene, 'curtain', 37.45, 0.9, s > 0 ? -0.25 : -1.55, 37.5, 2.3, s > 0 ? -0.05 : -1.35);
  cylm(scene, 'clockF', 41.3, 2.25, -2.28, 0.17, 0.17, 0.03, 24).rotation.x = Math.PI / 2;
  boxm(scene, 'calendar', 38.3, 1.3, -2.28, 38.8, 2.0, -2.26); boxm(scene, 'calRed', 38.32, 1.85, -2.26, 38.78, 1.97, -2.255);
  painting(scene, 39.8, 1.8, -2.27, 0.42, 0.34, ['photoBg', 'pt3', 'pt4']); painting(scene, 40.5, 1.75, -2.27, 0.3, 0.38, ['photoBg', 'pt1', 'pt2']);
  // ——— Papa's bedroom by day (x≈60): the almirah opens, a tin trunk inside ———
  room(scene, 57.6, 62.4, -2.4, 2.6, 'pdWall', 'pdFloor');
  { const b = G(scene, 59.4, 0, -1.2); boxm(b, 'woodD', -0.8, 0, -1.0, 0.8, 0.45, 1.0); boxm(b, 'woodD', -0.8, 0, -1.08, 0.8, 1.05, -1.0);
    boxm(b, 'quilt', -0.82, 0.45, -0.5, 0.82, 0.62, 1.02); for (const s of [-1, 1]) ball(b, 'pillow', s * 0.38, 0.52, -0.82, 0.17, 1.7, 0.45, 0.9); }
  boxm(scene, 'frameW', 62.37, 1.0, -0.6, 62.4, 2.1, 0.6); boxm(scene, 'winDay', 62.35, 1.06, -0.54, 62.37, 2.04, 0.54);
  cylm(scene, 'clockF', 60.4, 2.2, -2.38, 0.18, 0.18, 0.03, 24).rotation.x = Math.PI / 2; painting(scene, 58.2, 1.8, -2.37, 0.5, 0.42, ['photoBg', 'pt2', 'pt1']);
  { const a = G(scene, 61.3, 0, -1.95);
    boxm(a, 'almirah', -0.6, 0, -0.35, 0.6, 2.1, -0.3); boxm(a, 'almirah', -0.6, 0, -0.35, -0.56, 2.1, 0.3); boxm(a, 'almirah', 0.56, 0, -0.35, 0.6, 2.1, 0.3); boxm(a, 'almirah', -0.6, 2.06, -0.35, 0.6, 2.1, 0.3); boxm(a, 'almirah', -0.6, 0, -0.35, 0.6, 0.06, 0.3);
    boxm(a, 'almD', -0.56, 0.06, -0.3, 0.56, 2.06, -0.29);
    for (const y of [0.9, 1.4]) boxm(a, 'shelf', -0.56, y, -0.3, 0.56, y + 0.03, 0.28);
    for (let i = 0; i < 5; i++) boxm(a, ['pt1', 'pt2', 'pt3', 'pt4', 'calendar'][i], -0.5 + i * 0.2, 1.43, -0.25, -0.33 + i * 0.2, 1.43 + 0.08 + 0.03 * (i % 2), 0.2);
    for (const s of [-1, 1]) { const dg = G(a, s * 0.6, 0, 0.3); const pan = boxm(dg, 'almirah', s > 0 ? -0.6 : 0, 0.06, 0, s > 0 ? 0 : 0.6, 2.06, 0.04); boxm(dg, 'steelB', s > 0 ? -0.1 : 0.06, 1.0, 0.04, s > 0 ? -0.06 : 0.1, 1.2, 0.07); ALM.push(dg); }
    const tr = G(a, 0, 0.06, -0.02); boxm(tr, 'trunk', -0.42, 0, -0.2, 0.42, 0.34, 0.22); boxm(tr, 'rust', -0.42, 0.0, 0.22, 0.42, 0.05, 0.225); boxm(tr, 'trunkD', -0.42, 0.3, 0.22, 0.42, 0.34, 0.226);
    for (let i = 0; i < 6; i++) boxm(tr, ['paperW', 'pt1', 'paperW', 'pt3', 'paperW', 'pt4'][i], -0.36 + (i % 3) * 0.02, 0.2 + i * 0.022, -0.16, 0.34 - (i % 2) * 0.03, 0.218 + i * 0.022, 0.18);
    { const tp = G(tr, 0, 0.345, 0.0); boxm(tp, 'sunsetP', -0.3, 0, -0.14, 0.3, 0.008, 0.16); ball(tp, 'scooterP', 0.05, 0.01, 0.03, 0.07, 1.2, 0.15, 0.8); boxm(tp, 'tape', -0.02, 0.009, -0.14, 0.02, 0.012, 0.16); for (const z of [-0.08, 0.02, 0.12]) boxm(tp, 'tape', -0.09, 0.012, z - 0.015, 0.09, 0.014, z + 0.015); }
    LID = G(tr, 0, 0.34, -0.2); boxm(LID, 'trunk', -0.43, 0, 0, 0.43, 0.04, 0.43); boxm(LID, 'trunkD', -0.43, -0.01, 0.4, 0.43, 0.05, 0.43); }
  // ——— cast ———
  C.aarav = aaravRig(scene); C.papa = papaRig(scene);
  PH = phoneProp(C.aarav.arms[1].hg); PH.position.set(0, -0.06, 0.03); PH.rotation.set(-1.3, 0, 0);
  HALVES = [paintingHalf(C.papa.arms[-1].hg, -1), paintingHalf(C.papa.arms[1].hg, 1)];
  HALVES2 = [paintingHalf(C.aarav.arms[-1].hg, -1), paintingHalf(C.aarav.arms[1].hg, 1)];
  NEWS = G(C.papa.tor, 0, 0.18, 0.32); boxm(NEWS, 'newsP', -0.26, -0.18, 0, 0.26, 0.2, 0.01); for (let i = 0; i < 6; i++) boxm(NEWS, 'newsL', -0.22, 0.12 - i * 0.05, 0.011, i % 2 ? 0.0 : 0.2, 0.135 - i * 0.05, 0.013);
  cam = new THREE.PerspectiveCamera(42, RW / RH, 0.03, 200);
  N = makeNPR();
}
const SH = [
  { t: [0, T.r1], set: 'R0' }, { t: [T.r1, T.app], set: 'R1' }, { t: [T.app, T.cu_panic], set: 'APP' }, { t: [T.cu_panic, T.app_b], set: 'PANIC' },
  { t: [T.app_b, T.s1b], set: 'APP' }, { t: [T.s1b, T.s2], set: 'S1B' }, { t: [T.s2, T.s3], set: 'S2' }, { t: [T.s3, T.s4], set: 'S3' },
  { t: [T.s4, T.lid + 0.35], set: 'S4' }, { t: [T.lid + 0.35, T.paint], set: 'S4B' }, { t: [T.paint, T.diary], set: 'PAINT' }, { t: [T.diary, T.cry], set: 'DIARY' }, { t: [T.cry, T.s6], set: 'CRY' },
  { t: [T.s6, T.s6c], set: 'APPG' }, { t: [T.s6c, T.s7], set: 'S6C' }, { t: [T.s7, T.s8], set: 'S7' }, { t: [T.s8, 99], set: 'S8' },
];
const shotAt = t => SH.find(s => t >= s.t[0] && t < s.t[1]) || SH[SH.length - 1];
const talk = (t, ids) => SUBS.some(S => ids.includes(S.vo) && t > S.vt && t < S.vt + S.d - 0.08) && Math.floor(t * 12) % 3 !== 0;
`DRAW`
const FT = group();
function phoneGlow(ph, k = 1) {
  if (!shown(ph) || !ph.userData.screen.visible) return;
  ph.updateWorldMatrix(true, false); const a = proj(V(0, 0, 0.02).applyMatrix4(ph.matrixWorld)), b = proj(V(0.3, 0, 0.02).applyMatrix4(ph.matrixWorld)), r = Math.hypot(b[0] - a[0], b[1] - a[1]) * 1.2;
  if (!(r > 1)) return;
  const g = GLOW.g; g.save(); const gr = g.createRadialGradient(a[0], a[1], 0, a[0], a[1], r); gr.addColorStop(0, `rgba(255,80,90,${0.5 * k})`); gr.addColorStop(1, 'rgba(255,80,90,0)'); g.fillStyle = gr; g.fillRect(a[0] - r, a[1] - r, 2 * r, 2 * r); g.restore();
}
function poseHug(A, P, t) {   // Aarav hugs Papa; Papa pats his head (after the surprise)
  for (const s of [-1, 1]) { A.arms[s].sj.rotation.set(-1.3, s * 0.2, -s * 0.15); A.arms[s].ej.rotation.set(-0.8, s * 0.75, 0); }
  A.head.rotation.set(0.15, 0.35, 0.1, 'YXZ');
  const pat = t > T.s8 + 1.3, w = pat ? 0.12 * Math.sin(t * 9) : 0;
  P.arms[1].sj.rotation.set(pat ? -2.25 + w : -0.4, 0, pat ? 0.35 : 0.5); P.arms[1].ej.rotation.set(pat ? -1.0 : -0.6, 0, 0);
  P.arms[-1].sj.rotation.set(pat ? -0.95 : -0.35, 0, pat ? -0.3 : -0.5); P.arms[-1].ej.rotation.set(pat ? -1.4 : -0.6, 0, pat ? 0.5 : 0);
}
function poseWorld(t, S) {
  const A = C.aarav, P = C.papa, set = S.set;
  A.g.visible = false; P.g.visible = false; PH.visible = false; for (const h of [...HALVES, ...HALVES2]) h.visible = false; NEWS.visible = false;
  A.g.rotation.set(0, 0, 0); P.g.rotation.set(0, 0, 0); A.head.rotation.set(0, 0, 0); P.head.rotation.set(0, 0, 0); A.root.scale.setScalar(1);
  for (const s of [-1, 1]) P.legs[s].hj.visible = true;
  DOOR.rotation.y = 0; ALM.forEach(d => { d.rotation.y = 0; d.visible = !['CRY', 'S6C', 'S4B'].includes(set); }); LID.rotation.x = 0;
  if (set === 'R0') { put(P, 39.6, -0.85, 0); poseRig(P, 'sit', t); P.head.rotation.set(0, 0.25, 0, 'YXZ'); }
  if (['R1', 'APP', 'PANIC', 'S1B'].includes(set)) { put(A, 40.9, 1.05, Math.PI + 0.45); poseRig(A, set === 'PANIC' || set === 'APP' ? 'phone' : 'stand', t); if (set !== 'R1' && set !== 'S1B') { PH.visible = true; PH.userData.screen.visible = true; }
    if (set === 'S1B') { for (const s of [-1, 1]) { A.arms[s].sj.rotation.set(-0.9, 0, s * 0.35); A.arms[s].ej.rotation.set(-2.0, 0, 0); } } put(P, 39.6, -0.85, 0); poseRig(P, 'sit', t); }
  if (set === 'S2') {
    put(A, 41.75, 0.95, Math.PI - 0.12); poseRig(A, 'stand', t);
    if (t < T.leave) { put(P, 43.1, -1.7, 0); poseRig(P, 'wave', t); }
    else if (t < T.doorclose) { const u = clamp((t - T.leave) / (T.doorclose - T.leave)); put(P, 43.1, lerp(-1.7, -2.45, u), Math.PI); poseRig(P, 'walk', t); }
    const op = t < T.leave - 0.2 ? 0 : t < T.doorclose - 0.25 ? eio(clamp((t - T.leave + 0.2) / 0.35)) : 1 - eio(clamp((t - T.doorclose + 0.25) / 0.25));
    DOOR.rotation.y = 1.25 * op;
  }
  if (set === 'S3') { const u = clamp((t - T.s3) / (T.s4 - T.s3)); put(A, lerp(41.6, 38.6, u), lerp(0.9, 0.2, u), -Math.PI / 2 - 0.15); poseRig(A, 'run', t); }
  if (['S4', 'S4B', 'PAINT', 'DIARY', 'CRY'].includes(set)) {
    const ua = eio(clamp((t - T.alm) / 1.1)), ul = eio(clamp((t - T.lid) / 0.9));
    ALM.forEach((d, i) => d.rotation.y = (i === 0 ? -1 : 1) * 1.75 * ua); LID.rotation.x = -1.75 * ul;
    const kneel = t > T.lid + 0.4;
    { const uw = clamp((t - T.s4 - 0.2) / 1.6); put(A, lerp(59.85, 60.5, uw), lerp(-0.9, -1.25, uw), 2.2); } poseRig(A, set === 'CRY' ? 'cry' : 'stand', t);
    if (kneel && set !== 'CRY') { A.hips.position.y = 0.55; for (const s of [-1, 1]) { A.legs[s].hj.rotation.x = -1.2; A.legs[s].kj.rotation.x = 1.9; A.arms[s].sj.rotation.set(-0.9, 0, s * 0.15); A.arms[s].ej.rotation.set(-0.6, 0, 0); } A.tor.rotation.x = 0.35; A.head.rotation.set(0.35, 0, 0, 'YXZ'); }
  }
  if (set === 'APPG' || set === 'S6C') { ALM.forEach((d, i) => d.rotation.y = (i === 0 ? -1 : 1) * 1.75); LID.rotation.x = -1.75; put(A, 60.5, -1.25, 2.2); poseRig(A, 'phone', t); PH.visible = true; PH.userData.screen.visible = true; }
  if (set === 'S7') { const op = eio(clamp((t - T.s7) / 0.45)); DOOR.rotation.y = 1.25 * op; put(P, 43.1, lerp(-2.45, -1.9, eio(clamp((t - T.s7) / 0.8))), 0); poseRig(P, t < T.s7 + 0.8 ? 'walk' : 'stand', t);
    if (t > T.p3) { P.arms[1].sj.rotation.set(-1.0, 0, 0.35); P.arms[1].ej.rotation.set(-1.4, 0, 0); } }
  if (set === 'S8') {
    DOOR.rotation.y = 1.25; put(P, 43.1, -1.9, 0); poseRig(P, 'stand', t);
    const u = clamp((t - T.s8) / 0.8); A.root.scale.setScalar(0.94);
    if (u < 1) { put(A, lerp(41.7, 42.97, u), lerp(0.8, -1.62, u), Math.PI - 0.5 * (1 - u)); poseRig(A, 'run', t); }
    else { put(A, 42.97, -1.62, Math.PI + 0.12); poseRig(A, 'stand', t); poseHug(A, P, t); }
  }
}
const LOOKS = { aarav: { skin: '#b07a55', iris: '#2a1c14', brow: '#16110f' }, papa: { skin: '#b47f5a', iris: '#2a1c14', brow: '#1c1816', mooch: '#1c1816', rect: 1 } };
const HEADN = { aarav: 'aarav', papa: 'papaE' };
function faces(t, S) {
  const set = S.set, F = {};
  F.papa = { exp: { eyes: 'open', brows: 'worried', mouth: talk(t, ['p0']) ? 'open' : 'knowing' }, look: [0.3, 0] };
  F.aarav = { exp: { eyes: 'pop', brows: 'up', mouth: 'o' } };
  if (set === 'PANIC') F.aarav = { exp: { eyes: 'pop', brows: 'worried', mouth: 'wavy' }, look: [0, 0.6], sweat: 1 };
  if (set === 'S1B') F.aarav = { exp: { eyes: 'teary', brows: 'worried', mouth: talk(t, ['a1']) ? 'yell' : 'cry' }, sweat: 1, tears: 1 };
  if (set === 'S2') { F.papa = { exp: { eyes: 'open', brows: 'calm', mouth: talk(t, ['p1']) ? 'open' : 'smile' } }; F.aarav = { exp: { eyes: 'teary', brows: 'sad', mouth: 'sad' } }; }
  if (set === 'S3') F.aarav = { exp: { eyes: 'open', brows: 'worried', mouth: 'flat' }, look: [-0.5, 0] };
  if (set === 'S4' || set === 'S4B') F.aarav = { exp: { eyes: t > T.lid + 0.6 ? 'teary' : 'open', brows: t > T.lid + 0.6 ? 'sad' : 'worried', mouth: t > T.lid + 0.6 ? 'o' : 'small' }, look: [0, 0.6] };
  if (set === 'CRY') F.aarav = { exp: { eyes: 'squeeze', brows: 'sad', mouth: 'cry' }, tears: 1 };
  if (set === 'S6C') F.aarav = { exp: { eyes: 'teary', brows: 'flat', mouth: talk(t, ['a2']) ? 'open' : 'flat' }, tears: 1, look: [0, 0.3] };
  if (set === 'S7') F.papa = { exp: { eyes: 'open', brows: 'angry', mouth: talk(t, ['p3']) ? 'yell' : 'flat' } };
  if (set === 'S8') { const hugged = t > T.s8 + 0.8; F.aarav = { exp: { eyes: 'squeeze', brows: 'sad', mouth: 'smile' }, tears: 1 };
    F.papa = !hugged ? { exp: { eyes: 'pop', brows: 'up', mouth: 'o' } } : t < T.s8 + 1.4 ? { exp: { eyes: 'open', brows: 'up', mouth: 'o' } } : { exp: { eyes: 'happy', brows: 'calm', mouth: 'smile' } }; }
  return F;
}
function headCam(c, dist, yaw, dy = 0.02, fov = 30, ly = -0.05) { const h = headW(c); return { pos: [h.x + Math.sin(yaw) * dist, h.y + dy, h.z + Math.cos(yaw) * dist], look: [h.x, h.y + ly, h.z], fov }; }
const easeO = u => 1 - (1 - u) ** 3;
function camFor(t, S, e) {
  const set = S.set, A = C.aarav, P = C.papa;
  if (set === 'R0') return headCam(P, lerp(0.95, 0.8, e), 0.55, 0.0, 30);
  if (set === 'R1') { const k = easeO(clamp((t - T.r1) / 0.25)); return headCam(A, 1.15 - 0.2 * k, Math.PI + 0.6, 0.03, 30, -0.03); }
  if (set === 'APP') return { pos: [41.5, 1.5, 0.2], look: [40.0, 1.3, -2.0], fov: 50 };
  if (set === 'PANIC') return headCam(A, lerp(1.15, 0.98, e), Math.PI + 0.6, 0.03, 30, -0.03);
  if (set === 'S1B') return headCam(A, lerp(1.05, 0.95, e), Math.PI + 0.45, 0.03, 30, -0.03);
  if (set === 'S2') { const h = headW(P); return { pos: [lerp(41.45, 41.6, e), 1.58, lerp(2.15, 1.85, e)], look: [43.1, 1.35, -1.9], fov: 40 }; }
  if (set === 'S3') return { pos: [lerp(40.4, 39.9, e), 1.4, 2.6], look: [lerp(40.6, 39.6, e), 0.95, 0.3], fov: 50 };
  if (set === 'S4') { return { pos: [lerp(59.3, 59.45, e), lerp(1.55, 1.5, e), lerp(0.7, 0.4, e)], look: [61.1, 1.0, -1.85], fov: 46 }; }
  if (set === 'S4B') { const h = headW(A); return { pos: [lerp(61.3, 61.2, e), 0.95, lerp(-1.1, -1.2, e)], look: [h.x, h.y - 0.08, h.z], fov: 42 }; }
  if (set === 'PAINT' || set === 'DIARY' || set === 'APPG') return { pos: [59.95, 1.15, -0.85], look: [61.3, 0.4, -1.95], fov: 46 };
  if (set === 'CRY') return headCam(A, lerp(1.2, 1.02, e), 2.2 - 0.25, 0.03, 30, -0.05);
  if (set === 'S6C') return headCam(A, lerp(1.15, 1.0, e), 2.2, 0.03, 30, -0.05);
  if (set === 'S7') { const h = headW(P); return { pos: [lerp(42.75, 42.85, e), 1.62, lerp(-0.6, -0.85, e)], look: [h.x, h.y - 0.08, h.z], fov: 36 }; }
  if (set === 'S8') { const h = headW(P); return { pos: [lerp(44.5, 44.4, e), 1.6, lerp(-0.9, -1.1, e)], look: [h.x - 0.15, h.y - 0.22, h.z], fov: 40 }; }
}
let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const S = shotAt(t);
  poseWorld(t, S); scene.updateMatrixWorld(true);
  const e = eio(clamp((t - S.t[0]) / Math.min(8, S.t[1] - S.t[0])));
  let { pos, look, fov, up } = camFor(t, S, e);
  const shk = (t0, d, a) => t > t0 && t < t0 + d ? a * (1 - (t - t0) / d) : 0, sa = shk(T.r1, 0.4, 0.02) + shk(T.a1, 0.5, 0.018) + shk(T.doorclose, 0.3, 0.012) + shk(T.flash, 0.4, 0.015) + shk(T.p3, 0.3, 0.01);
  const fr = Math.round(t * 24), flip = fr % 2 ? 1 : -1; pos = [pos[0] + sa * 0.9 * flip, pos[1] + sa * 0.6 * flip, pos[2]];
  cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(...pos); cam.up.set(0, 1, 0); cam.lookAt(V(...look));
  if (S.set === 'PANIC') cam.rotateZ(-4.5 * Math.PI / 180); if (S.set === 'S1B') cam.rotateZ(4 * Math.PI / 180);
  scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  const cu = ['R0', 'R1', 'PANIC', 'S1B', 'CRY', 'S6C', 'S7'].includes(S.set), blurAll = ['APP', 'PAINT', 'DIARY', 'APPG'].includes(S.set);
  if (cu || blurAll) {
    const fd = blurAll ? 0 : cam.position.distanceTo(V(...look)) + 0.35, farSh = {}, nearSh = {};
    for (const id in Sh) (regionDist(+id) > fd ? farSh : nearSh)[id] = Sh[id];
    drawRegions(farSh); paintTextures(farSh); blurLayer(SC.f, blurAll ? 14 : 8); blurLayer(SC.l, blurAll ? 14 : 8);
    drawRegions(nearSh); paintTextures(nearSh);
  } else { drawRegions(Sh); paintTextures(Sh); }
  glows(Sh, 1); phoneGlow(PH, 0.8);
  if (!blurAll) { const Fc = faces(t, S);
    for (const k of ['aarav', 'papa']) {
      if (!shown(C[k].head)) continue;
      let ex = Fc[k].exp; if (['open', 'pop', 'half', 'sad', 'teary'].includes(ex.eyes) && blinkAt(t, k === 'aarav' ? 1 : 2)) ex = { ...ex, eyes: 'closed' };
      clearGroup(FT); faceOn(FT, C[k], { ...LOOKS[k], ...Fc[k], exp: ex, t }, k === 'aarav' ? 300 : 340); maskTo(FT, Sh, [HEADN[k]]);
      for (const L of ['k', 'f', 'l']) { const g = FACE[L].g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(FT[L].c, 0, 0); g.restore(); }
    } }
  { const g = FX.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    const red = ['APP', 'PANIC', 'S1B'].includes(S.set), room = ['S4', 'S4B', 'PAINT', 'DIARY', 'CRY', 'APPG', 'S6C'].includes(S.set);
    if (red) { g.fillStyle = `rgba(120,10,30,${0.16 + 0.06 * Math.sin(t * 7)})`; g.fillRect(0, 0, W, H); }
    else if (room) { g.fillStyle = 'rgba(255,200,120,0.12)'; g.fillRect(0, 0, W, H); }
    else { g.fillStyle = 'rgba(255,230,170,0.08)'; g.fillRect(0, 0, W, H); }
    g.restore(); }
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: 0.4, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }
export const EV = [];
