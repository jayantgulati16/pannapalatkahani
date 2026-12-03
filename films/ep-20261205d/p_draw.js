// ——— layers ———
const SC = group(), FACE = group(), FACER = group(), GLOW = layer(), FX = layer(), SUBK = layer(), SUBT = layer();
function ringPath(g, rings) { g.beginPath(); for (const r of rings) { r.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); } }
function drawRegions(Sh) {
  const g = SC.f.g, gl = SC.l.g;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); gl.save(); gl.setTransform(1, 0, 0, 1, 0, 0);
  for (const id in Sh) { const R0 = REG[id], s = Sh[id]; if (!R0) continue;
    ringPath(g, s.rings); g.fillStyle = COLF(R0.col); g.fill('evenodd');
    if (s.dark.length) { ringPath(g, s.dark); g.fillStyle = shade(COLF(R0.col), 0.86); g.fill('evenodd'); } }
  gl.lineJoin = 'round'; gl.lineCap = 'round';
  for (const id in Sh) { const R0 = REG[id], s = Sh[id]; if (!R0 || !R0.ow) continue;
    ringPath(gl, s.rings); gl.strokeStyle = R0.lc || K.ink; gl.lineWidth = R0.ow; gl.stroke(); }
  g.restore(); gl.restore();
}
// keep only what lies inside the given head regions (so a pole or a hand in front of a face hides it, like in 3D)
function maskTo(C, Sh, heads) {
  const rings = []; for (const id in Sh) { const R0 = REG[id]; if (R0 && heads.includes(R0.head)) rings.push(...Sh[id].rings); }
  if (!rings.length) { [C.k, C.f, C.l].forEach(clear); return; }
  for (const L of [C.k, C.f, C.l]) { const g = L.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'destination-in'; ringPath(g, rings); g.fillStyle = '#000'; g.fill('evenodd'); g.restore(); }
}
const proj = v => { const q = v.clone().project(cam); return [(q.x * 0.5 + 0.5) * W, (-q.y * 0.5 + 0.5) * H]; };
const shown = o => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
// our 2D face on a 3D head: face coords (u right, v down, head radius 50) → a point on the head sphere → screen
function faceOn(C, c, o, sd) {
  if (!shown(c.head)) return;
  const hd = c.head; hd.updateWorldMatrix(true, false); const mw = hd.matrixWorld, r = c.r;
  const ctr = V(0, 0, 0).applyMatrix4(mw), fwd = V(0, 0, 1).transformDirection(mw);
  if (fwd.dot(cam.position.clone().sub(ctr).normalize()) < 0.08) return;
  const tp = pts => pts.map(([u, v]) => { const x = u / 50 * r * 0.95, y = -v / 50 * r * 0.95, z = Math.sqrt(Math.max(0, r * r - x * x - y * y)); return proj(V(x, y, z).applyMatrix4(mw)); });
  const a = tp([[0, 0]])[0], b = tp([[0, 40]])[0], px = Math.hypot(b[0] - a[0], b[1] - a[1]) / 40;
  if (px < 0.12) return;
  WMUL.k = clamp(px, 0.25, 3);
  face(C, tp, { exp: o.exp, look: o.look || [0, 0], skinC: o.skin, fem: o.fem, iris: o.iris, t: o.t, tears: o.tears, blush: o.blush, browCol: o.brow, wink: o.wink }, sd);
  if (o.old) for (const sg of [-1, 1]) { line(C.l, tp([[sg * 33, -6], [sg * 39, -9]]), { w: 2.5, col: '#9a6a52', seed: sd + 90 + sg }); line(C.l, tp([[sg * 33, 2], [sg * 39, 4]]), { w: 2.5, col: '#9a6a52', seed: sd + 92 + sg }); line(C.l, tp(smooth([[sg * 10, 18], [sg * 15, 26], [sg * 14, 33]], 4, false)), { w: 2.5, col: '#9a6a52', seed: sd + 94 + sg }); }
  if (o.glasses) { for (const sg of [-1, 1]) line(C.l, tp(handCircle(sg * 20, -2, 16, sd + 70 + sg, 0.06, 26)), { w: 3.5, col: '#6b5a4a', seed: sd + 72 + sg }); line(C.l, tp([[-4, -4], [4, -4]]), { w: 3, col: '#6b5a4a', seed: sd + 74 }); }
  if (o.rect) { for (const sg of [-1, 1]) line(C.l, tp([[sg * 21 - 17, -13], [sg * 21 + 17, -13], [sg * 21 + 17, 8], [sg * 21 - 17, 8], [sg * 21 - 17, -13], [sg * 21 - 10, -13]]), { w: 5, col: '#211d1c', seed: sd + 75 + sg }); line(C.l, tp([[-4, -6], [4, -6]]), { w: 4.5, col: '#211d1c', seed: sd + 77 }); for (const sg of [-1, 1]) line(C.l, tp([[sg * 38, -8], [sg * 48, -6]]), { w: 4, col: '#211d1c', seed: sd + 78 + sg }); }
  if (o.mooch) part(C, tp(smooth([[-2, 17], [-12, 16], [-24, 22], [-30, 30], [-22, 27], [-12, 23], [0, 22], [12, 23], [22, 27], [30, 30], [24, 22], [12, 16], [2, 17]], 3)), { col: o.mooch, p: 1, gap: 3, w: 4, seed: sd + 80 }, { w: 3, col: K.ink, seed: sd + 81 });
  if (o.bindi) dab(C.l, ...tp([[0, -22]])[0], 5 * px, { col: '#d0182a', p: 1, seed: sd + 82 });
  if (o.tikka) { line(C.l, tp([[0, -50], [0, -40]]), { w: 3, col: '#e8b93a', seed: sd + 83 }); dab(C.l, ...tp([[0, -38]])[0], 7 * px, { col: '#e8b93a', p: 1, seed: sd + 84 }); }
  if (o.sweat) { const q = tp([[62, -44 + 18 * ((o.t * 1.3) % 1)]])[0]; dab(C.l, q[0], q[1], 7 * px, { col: K.water, p: 1, seed: sd + 96 }); }
  WMUL.k = 1;
}
function glows(Sh, k = 1) {
  const g = GLOW.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  for (const id in Sh) { const R0 = REG[id]; if (!R0 || !R0.glow) continue; const s = Sh[id];
    for (const ring of s.rings) { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const [x, y] of ring) { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); }
      const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, rr = Math.max(30, Math.hypot(x1 - x0, y1 - y0) * 0.6);
      const gr = g.createRadialGradient(cx, cy, 0, cx, cy, rr); gr.addColorStop(0, R0.col === C3.tlight ? `rgba(255,214,130,${0.38 * k})` : `rgba(255,253,235,${0.22 * k})`); gr.addColorStop(1, 'rgba(255,253,235,0)');
      g.fillStyle = gr; g.fillRect(cx - rr, cy - rr, 2 * rr, 2 * rr); } }
  g.restore();
}

// ——— 2D helpers (screen pixels) ———
const rrect = (x0, y0, x1, y1, r) => { const p = []; for (const [cx, cy, a0] of [[x1 - r, y0 + r, -Math.PI / 2], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, Math.PI / 2], [x0 + r, y0 + r, Math.PI]]) for (let i = 0; i <= 6; i++) { const a = a0 + i / 6 * Math.PI / 2; p.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } return p; };
function wtext(L, str, x, y, o = {}) {
  const g = L.g, size = o.size || 40;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.font = `${o.weight || 700} ${size}px Kalam`; g.textBaseline = 'alphabetic';
  const tw = g.measureText(str).width; let cx = o.align === 'left' ? 0 : -tw / 2;
  g.translate(x, y); if (o.rot) g.rotate(o.rot);
  const rv = o.reveal ?? 1; if (rv <= 0) { g.restore(); return tw; }
  if (rv < 1) { g.beginPath(); g.rect(cx - 12, -size * 1.6, (tw + 24) * rv, size * 2.6); g.clip(); }
  g.globalAlpha = o.p ?? 1;
  if (o.outline) { g.lineWidth = o.outline; g.strokeStyle = K.ink; g.lineJoin = 'round'; g.strokeText(str, cx, 0); }
  g.fillStyle = o.col || K.white; g.fillText(str, cx, 0);
  g.restore(); return tw;
}
function box(cx, cy, hw, hh, col = 'rgba(20,19,26,0.93)', L = SUBT) {
  const g = L.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = col; g.beginPath();
  for (let i = 0; i <= 60; i++) { const a = i / 60 * Math.PI * 2, px = Math.cos(a), py = Math.sin(a), sq = Math.pow(Math.abs(px), 0.3) * Math.sign(px), sqy = Math.pow(Math.abs(py), 0.5) * Math.sign(py), nn = 1 + 0.03 * Math.sin(a * 7 + 1.3) + 0.02 * Math.sin(a * 17); g.lineTo(cx + sq * hw * nn, cy + sqy * hh * nn); }
  g.closePath(); g.fill(); g.restore();
}
function tag(x, y, txt, col = '#ffd76a', size = 40, bg) { const g = SUBT.g; g.save(); g.font = `700 ${size}px Kalam`; const w = g.measureText(txt).width; g.restore(); box(x, y, w / 2 + 22, size * 0.62, bg); wtext(SUBT, txt, x, y + size * 0.36, { size, col }); }
function digits(L, str, x, y, size, col) { const g = L.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.font = `700 ${size}px 'DejaVu Sans Mono', monospace`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = col; g.shadowBlur = size * 0.35; g.fillStyle = col; g.fillText(str, x, y); g.restore(); }

const SUBY = 1560;
const SUBCOL = { N: K.white, K: '#bfe0ff', A: '#ffc9a8', M: '#b8f0e0', B: '#ffd36a', D: '#e6d4ff' };
const WHO = { K: 'पिंकी', A: 'पापा', M: 'मम्मी', B: 'बुआ', D: 'दादी' };
function subTo(t) {
  const S = SUBS.find(s => t >= s.t0 && t < s.t1); if (!S) return;
  const txt = S.scr ?? S.text; if (!txt) return;
  const lines = txt.split('|'), size0 = 66, lh = size0 * 1.28;
  const g = SUBK.g; g.save(); g.font = `700 ${size0}px Kalam`; const tw = Math.max(...lines.map(l => g.measureText(l).width)); g.restore();
  const sc = tw > 980 ? 980 / tw : 1, size = size0 * sc;
  const g2 = SUBT.g, top = SUBY - 60, bot = SUBY + (lines.length - 1) * lh * sc + 40;
  const grd = g2.createLinearGradient(0, top - 60, 0, bot + 60); grd.addColorStop(0, 'rgba(0,0,0,0)'); grd.addColorStop(0.3, 'rgba(0,0,0,0.45)'); grd.addColorStop(0.7, 'rgba(0,0,0,0.45)'); grd.addColorStop(1, 'rgba(0,0,0,0)');
  g2.save(); g2.fillStyle = grd; g2.fillRect(0, top - 60, W, bot - top + 120); g2.restore();
  if (WHO[S.who]) { const nw = 26 + 19 * WHO[S.who].length; box(540, top - 18, nw / 2 + 12, 28, SUBCOL[S.who]); wtext(SUBT, WHO[S.who], 540, top - 6, { size: 36, col: K.ink }); }
  lines.forEach((ln, i) => wtext(SUBT, ln, 540, SUBY + 24 + i * lh * sc, { size, col: SUBCOL[S.who], outline: 9, reveal: pr(t, S.t0 + i * 0.3, S.t0 + i * 0.3 + 0.4) }));
}
export const TEXTS = t => { const S = SUBS.find(s => t >= s.t0 && t < s.t1); const tx = S && (S.scr ?? S.text); if (!tx) return []; const n = tx.split('|').length; return [{ id: 's' + S.t0, text: tx.replace(/\|/g, ' '), x0: 20, y0: SUBY - 110, x1: 1060, y1: SUBY + 60 + (n - 1) * 85 }]; };
function badge(t) { if (t > END) return; box(905, 560, 118, 40, 'rgba(160,30,40,0.92)'); wtext(SUBT, 'भाग 2/2', 905, 576, { size: 46, col: K.white }); }
