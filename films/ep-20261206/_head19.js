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
