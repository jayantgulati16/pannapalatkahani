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
