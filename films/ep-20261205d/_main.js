// ═══════════════════════ Erase-X (भाग 1) — Ep 18, 5 Dec · 3D-cartoon rebuild (Jayant 3 Dec: "Banao") ═══════════════════════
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
reg('calendar', '#fbf8ee', { ow: 2.5 }); reg('calRed', '#d8432f', { ow: 0, shade: 0 }); reg('photoBg', '#e8dcc0', { ow: 0, shade: 0 }); reg('book1', '#3f6fb0', { ow: 2 }); reg('book2', '#c9483a', { ow: 2 }); reg('book3', '#e2b64a', { ow: 2 });
Object.assign(TEXN, { awWall: 'plaster', pwWall: 'plaster', dWall: 'plaster', awFloor: 'tile', pwFloor: 'tile', dFloor: 'tile', wood: 'wood', woodD: 'wood', chair: 'wood', almirah: 'wood', doorW: 'wood',
  quilt: 'print', quiltB: 'print', pillow: 'weave', rug: 'print', arTee: 'weave', peShirt: 'weave', canvasW: 'paper', calendar: 'paper', newsP: 'paper' });

let N, scene, cam, SEPIA = 0, C = {}, PH, HALVES = [], HALVES2 = [], NEWS, BEDQ;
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
  boxm(scene, 'doorW', 42.6, 0, -2.29, 43.6, 2.15, -2.24); ball(scene, 'steelB', 43.5, 1.05, -2.22, 0.03);
  boxm(scene, 'rack', 43.9, 0, -2.25, 44.5, 0.8, -1.9); for (let i = 0; i < 4; i++) boxm(scene, i % 2 ? 'shoeR' : 'shoeB', 43.95 + (i % 2) * 0.28, 0.05 + Math.floor(i / 2) * 0.38, -2.2, 44.2 + (i % 2) * 0.28, 0.15 + Math.floor(i / 2) * 0.38, -1.95);
  boxm(scene, 'frameW', 37.4, 1.0, -1.4, 37.44, 2.2, -0.2); boxm(scene, 'winDay', 37.44, 1.06, -1.34, 37.45, 2.14, -0.26);
  for (const s of [-1, 1]) boxm(scene, 'curtain', 37.45, 0.9, s > 0 ? -0.25 : -1.55, 37.5, 2.3, s > 0 ? -0.05 : -1.35);
  cylm(scene, 'clockF', 41.3, 2.25, -2.28, 0.17, 0.17, 0.03, 24).rotation.x = Math.PI / 2;
  boxm(scene, 'calendar', 38.3, 1.3, -2.28, 38.8, 2.0, -2.26); boxm(scene, 'calRed', 38.32, 1.85, -2.26, 38.78, 1.97, -2.255);
  painting(scene, 39.8, 1.8, -2.27, 0.42, 0.34, ['photoBg', 'pt3', 'pt4']); painting(scene, 40.5, 1.75, -2.27, 0.3, 0.38, ['photoBg', 'pt1', 'pt2']);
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
  { t: [0, T.rip], set: 'A' }, { t: [T.rip, T.rip_end], set: 'RIP' }, { t: [T.rip_end, T.s2_cu], set: 'B' }, { t: [T.s2_cu, T.s3], set: 'C' },
  { t: [T.s3, T.app], set: 'D' }, { t: [T.app, T.s4], set: 'APP' }, { t: [T.s4, T.s4_scr], set: 'E' }, { t: [T.s4_scr, T.s5], set: 'APP' },
  { t: [T.s5, T.s6], set: 'F' }, { t: [T.s6, T.s6_cu], set: 'G' }, { t: [T.s6_cu, T.s7], set: 'H' }, { t: [T.s7, T.shock], set: 'I' },
  { t: [T.shock, T.s8], set: 'J' }, { t: [T.s8, 99], set: 'K' },
];
const shotAt = t => SH.find(s => t >= s.t[0] && t < s.t[1]) || SH[SH.length - 1];
const talk = (t, ids) => SUBS.some(S => ids.includes(S.vo) && t > S.vt && t < S.vt + S.d - 0.08) && Math.floor(t * 12) % 3 !== 0;
`DRAW`
const FT = group();
function phoneGlow(ph, k = 1) {
  if (!shown(ph) || !ph.userData.screen.visible) return;
  ph.updateWorldMatrix(true, false); const a = proj(V(0, 0, 0.02).applyMatrix4(ph.matrixWorld)), b = proj(V(0.3, 0, 0.02).applyMatrix4(ph.matrixWorld)), r = Math.hypot(b[0] - a[0], b[1] - a[1]) * 1.2;
  if (!(r > 1)) return;
  const g = GLOW.g; g.save(); const gr = g.createRadialGradient(a[0], a[1], 0, a[0], a[1], r); gr.addColorStop(0, `rgba(90,230,255,${0.55 * k})`); gr.addColorStop(1, 'rgba(90,230,255,0)'); g.fillStyle = gr; g.fillRect(a[0] - r, a[1] - r, 2 * r, 2 * r); g.restore();
}
function poseWorld(t, S) {
  const A = C.aarav, P = C.papa, set = S.set;
  A.g.visible = false; P.g.visible = false; PH.visible = false; for (const h of [...HALVES, ...HALVES2]) h.visible = false; NEWS.visible = false;
  A.g.rotation.set(0, 0, 0); P.g.rotation.set(0, 0, 0); for (const s of [-1, 1]) P.legs[s].hj.visible = true; A.head.rotation.set(0, 0, 0); P.head.rotation.set(0, 0, 0);
  if (set === 'A' || set === 'RIP') { put(P, 0.35, 0.1, -0.35); poseRig(P, 'tear', t); HALVES.forEach(h => h.visible = t > 0.35); put(A, -1.0, 0.7, 0.9); poseRig(A, 'stand', t); A.head.rotation.set(0.0, -0.2, 0, 'YXZ'); }
  if (set === 'B') { put(A, -0.15, 0.55, 0.15); poseRig(A, 'floor', t); HALVES2.forEach(h => h.visible = true); A.head.rotation.set(0.45, 0, 0, 'YXZ'); }
  if (set === 'C' || set === 'E') { put(A, -0.15, 0.55, 0.1); poseRig(A, set === 'E' ? 'phone' : 'cry', t); if (set === 'E') { PH.visible = true; PH.userData.screen.visible = true; } A.head.rotation.set(set === 'E' ? 0.25 : 0.15, 0, 0, 'YXZ'); }
  if (set === 'D' || set === 'APP') { put(A, 0.25, 0.4, -0.2); poseRig(A, 'phone', t); PH.visible = true; PH.userData.screen.visible = true; }
  if (set === 'F') { put(P, 19.6, -1.65, 0, true, 0.6); P.g.parent ? 0 : 0; P.root.rotation.set(-Math.PI / 2, 0, 0); P.root.position.set(19.6, 0.52, -0.4); for (const s of [-1, 1]) { P.legs[s].hj.visible = false; P.arms[s].sj.rotation.set(0, 0, s * 0.05); } poseRig(P, 'stand', 0); }
  if (set === 'G' || set === 'I') { put(P, 39.6, -0.85, 0); poseRig(P, 'sit', t); NEWS.visible = set === 'G'; if (set === 'G') { const Ar = P.arms; for (const s of [-1, 1]) { Ar[s].sj.rotation.set(-0.85, 0, s * 0.25); Ar[s].ej.rotation.set(-1.0, -s * 0.5, 0); } } P.head.rotation.set(set === 'G' ? 0.12 : 0, set === 'I' ? 0.25 : 0, set === 'G' ? 0.05 * Math.sin(t * 2) : 0, 'YXZ'); }
  if (set === 'H' || set === 'J' || set === 'K') { put(A, 40.9, 1.05, Math.PI + 0.45); poseRig(A, set === 'K' ? 'phone' : 'stand', t); if (set === 'K') { PH.visible = true; PH.userData.screen.visible = true; } put(P, 39.6, -0.85, 0); poseRig(P, 'sit', t); }
}
const LOOKS = { aarav: { skin: '#b07a55', iris: '#2a1c14', brow: '#16110f' }, papa: { skin: '#b47f5a', iris: '#2a1c14', brow: '#1c1816', mooch: '#1c1816', rect: 1 } };
const HEADN = { aarav: 'aarav', papa: 'papaE' };
function faces(t, S) {
  const set = S.set, F = {};
  F.papa = { exp: { eyes: 'open', brows: 'angry', mouth: talk(t, ['p1']) ? 'yell' : 'flat' } };
  F.aarav = { exp: { eyes: 'pop', brows: 'up', mouth: 'o' } };
  if (set === 'B') F.aarav = { exp: { eyes: 'teary', brows: 'sad', mouth: 'sad' }, look: [0, 0.8], tears: 1 };
  if (set === 'C') F.aarav = { exp: { eyes: 'squeeze', brows: 'sad', mouth: 'cry' }, tears: 1 };
  if (set === 'D') F.aarav = { exp: { eyes: 'teary', brows: 'worried', mouth: 'small' }, look: [0, 0.7], tears: 1 };
  if (set === 'E') F.aarav = { exp: { eyes: 'teary', brows: 'sad', mouth: talk(t, ['a1']) ? 'open' : 'sad' }, look: [0, 0.6], tears: 1 };
  if (set === 'F') F.papa = { exp: { eyes: 'closed', brows: 'calm', mouth: 'small' } };
  if (set === 'G') F.papa = { exp: { eyes: 'calm', brows: 'calm', mouth: 'smile' }, look: [0, 0.6] };
  if (set === 'H') F.aarav = { exp: { eyes: 'happy', brows: 'up', mouth: talk(t, ['a2']) ? 'grin' : 'smile' } };
  if (set === 'I') F.papa = { exp: { eyes: 'open', brows: 'worried', mouth: talk(t, ['p2']) ? 'open' : 'knowing' }, look: [0.3, 0] };
  if (set === 'J') F.aarav = t < T.shock_hit ? { exp: { eyes: 'happy', brows: 'up', mouth: 'smile' } } : { exp: { eyes: 'pop', brows: 'up', mouth: 'o' } };
  if (set === 'K') F.aarav = { exp: { eyes: 'pop', brows: 'worried', mouth: 'wavy' }, look: [0, 0.7], sweat: 1 };
  if (set === 'G' || set === 'I' || set === 'H' || set === 'J' || set === 'K') F.papa = F.papa.exp.brows === 'angry' ? { exp: { eyes: 'calm', brows: 'calm', mouth: 'smile' } } : F.papa;
  return F;
}
function headCam(c, dist, yaw, dy = 0.02, fov = 30, ly = -0.05) { const h = headW(c); return { pos: [h.x + Math.sin(yaw) * dist, h.y + dy, h.z + Math.cos(yaw) * dist], look: [h.x, h.y + ly, h.z], fov }; }
function camFor(t, S, e) {
  const set = S.set, A = C.aarav, P = C.papa;
  if (set === 'A') { const h = headW(P); return { pos: [lerp(0.15, 0.25, e), lerp(0.95, 1.0, e), lerp(2.0, 1.65, e)], look: [h.x - 0.15, h.y - 0.35, h.z], fov: 46 }; }
  if (set === 'RIP') return { pos: [0, 1.4, 1.2], look: [-0.5, 1.4, -2.0], fov: 50 };
  if (set === 'B') { const h = headW(A); return { pos: [lerp(0.9, 0.75, e), lerp(1.25, 1.15, e), lerp(2.3, 1.95, e)], look: [h.x, h.y - 0.22, h.z], fov: 44 }; }
  if (set === 'C') return headCam(A, lerp(1.25, 1.05, e), 0.1, 0.03, 30, -0.03);
  if (set === 'D') { const h = headW(A); return { pos: [lerp(1.0, 0.85, e), lerp(1.5, 1.45, e), lerp(2.3, 1.95, e)], look: [h.x, h.y - 0.22, h.z], fov: 42 }; }
  if (set === 'APP') return { pos: [0.5, 1.4, 1.6], look: [-0.6, 1.3, -2.0], fov: 50 };
  if (set === 'E') return headCam(A, lerp(1.2, 1.05, e), -0.15, 0.0, 30, -0.04);
  if (set === 'F') { const h = headW(P); return { pos: [lerp(20.5, 20.25, e), lerp(2.2, 1.95, e), lerp(-0.6, -1.0, e)], look: [h.x + 0.1, h.y, h.z + 0.35], fov: 46, up: [0, 0, -1] }; }
  if (set === 'G') { const h = headW(P); return { pos: [lerp(40.9, 40.6, e), lerp(1.4, 1.35, e), lerp(1.75, 1.35, e)], look: [h.x + 0.15, h.y - 0.25, h.z], fov: 42 }; }
  if (set === 'H') return headCam(A, lerp(1.2, 1.08, e), Math.PI + 0.45 + 0.15, 0.03, 30, -0.03);
  if (set === 'I') return headCam(P, lerp(0.95, 0.72, e), 0.55, 0.0, 30);
  if (set === 'J') { const k = t > T.shock_hit ? easeO(clamp((t - T.shock_hit) / 0.25)) : 0; return headCam(A, 1.1 - 0.2 * k, Math.PI + 0.6, 0.03, 30, -0.03); }
  if (set === 'K') { const h = headW(A), fx = Math.sin(Math.PI + 0.45), fz = Math.cos(Math.PI + 0.45), dd = lerp(1.55, 1.3, e); return { pos: [h.x + fx * dd + 0.12, 1.42, h.z + fz * dd], look: [h.x, h.y - 0.22, h.z], fov: 44 }; }
}
const easeO = u => 1 - (1 - u) ** 3;
let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const S = shotAt(t);
  poseWorld(t, S); scene.updateMatrixWorld(true);
  const e = eio(clamp((t - S.t[0]) / Math.min(8, S.t[1] - S.t[0])));
  let { pos, look, fov, up } = camFor(t, S, e);
  const shk = (t0, d, a) => t > t0 && t < t0 + d ? a * (1 - (t - t0) / d) : 0, sa = shk(0.25, 0.5, 0.025) + shk(T.slam, 0.3, 0.015) + shk(T.shock_hit, 0.45, 0.02) + shk(T.tap, 0.3, 0.01);
  const fr = Math.round(t * 24), flip = fr % 2 ? 1 : -1; pos = [pos[0] + sa * 0.9 * flip, pos[1] + sa * 0.6 * flip, pos[2]];
  cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(...pos); cam.up.set(...(up || [0, 1, 0])); cam.lookAt(V(...look));
  if (S.set === 'K') cam.rotateZ(-4.5 * Math.PI / 180); if (S.set === 'J' && t > T.shock_hit) cam.rotateZ(3.5 * Math.PI / 180);
  scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  const cu = ['C', 'E', 'H', 'I', 'J'].includes(S.set), blurAll = ['RIP', 'APP'].includes(S.set);
  if (cu || blurAll) {
    const fd = blurAll ? 0 : cam.position.distanceTo(V(...look)) + 0.35, far = {}, farSh = {}, nearSh = {};
    for (const id in Sh) (regionDist(+id) > fd ? farSh : nearSh)[id] = Sh[id];
    drawRegions(farSh); paintTextures(farSh); blurLayer(SC.f, blurAll ? 14 : 8); blurLayer(SC.l, blurAll ? 14 : 8);
    drawRegions(nearSh); paintTextures(nearSh);
  } else { drawRegions(Sh); paintTextures(Sh); }
  glows(Sh, 1);
  phoneGlow(PH, 0.8);
  if (!blurAll) { const Fc = faces(t, S);
    for (const k of ['aarav', 'papa']) {
      if (!shown(C[k].head)) continue;
      let ex = Fc[k].exp; if (['open', 'pop', 'half', 'sad', 'teary', 'happy'].includes(ex.eyes) && blinkAt(t, k === 'aarav' ? 1 : 2)) ex = { ...ex, eyes: 'closed' };
      clearGroup(FT); faceOn(FT, C[k], { ...LOOKS[k], ...Fc[k], ...(S.set === 'F' ? { rect: 0 } : {}), exp: ex, t }, k === 'aarav' ? 300 : 340); maskTo(FT, Sh, [HEADN[k]]);
      for (const L of ['k', 'f', 'l']) { const g = FACE[L].g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(FT[L].c, 0, 0); g.restore(); }
    } }
  { const g = FX.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    const day = ['G', 'H', 'I', 'J', 'K'].includes(S.set);
    if (!day) { g.fillStyle = 'rgba(8,12,40,0.22)'; g.fillRect(0, 0, W, H); } else { g.fillStyle = 'rgba(255,230,170,0.10)'; g.fillRect(0, 0, W, H); }
    if (S.set === 'K') { g.fillStyle = 'rgba(10,14,40,0.25)'; g.fillRect(0, 0, W, H); }
    if (S.set === 'F') {   // the blue light sweeps in from the wall and settles on Papa's forehead
      const q = (t - T.s5) / (T.s6 - T.s5), front = -300 + 1700 * easeO(clamp(q / 0.7));
      const gr = g.createLinearGradient(front - 500, 0, front, 0); gr.addColorStop(0, `rgba(60,200,255,${0.32 * (1 - 0.5 * clamp((q - 0.7) / 0.3))})`); gr.addColorStop(1, 'rgba(60,200,255,0)');
      g.fillStyle = gr; g.fillRect(0, 0, Math.max(0, front), H);
      for (let i = 0; i < 70; i++) { const x = hash(i * 3.1) * Math.max(1, front), y = 300 + hash(i * 7.7) * 1500, r = 2 + 3 * hash(i); g.fillStyle = `rgba(200,250,255,${0.5 + 0.5 * Math.sin(t * 6 + i)})`; g.beginPath(); g.arc(x, y + 30 * Math.sin(t + i), r, 0, Math.PI * 2); g.fill(); }
      const h = headW(C.papa), hp = proj(V(h.x, h.y + 0.08, h.z)), on = clamp((front - hp[0]) / 200);
      if (on > 0) { const rr = 230, g2 = g.createRadialGradient(hp[0], hp[1], 0, hp[0], hp[1], rr); g2.addColorStop(0, `rgba(120,230,255,${0.75 * on * (0.7 + 0.3 * Math.sin(t * 12))})`); g2.addColorStop(1, 'rgba(120,230,255,0)'); g.fillStyle = g2; g.fillRect(hp[0] - rr, hp[1] - rr, 2 * rr, 2 * rr); }
    }
    g.restore(); }
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: ['G', 'H', 'I'].includes(S.set) ? 0.3 : 0.5, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }
export const EV = [];
