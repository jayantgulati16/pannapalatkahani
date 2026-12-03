
// poses for the person() rig (same as Ep 15's poseRig) + 'tear' (both hands at the chest, pulling apart) + 'phone'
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
  Rg.head.rotation.x = run ? -0.22 : sit ? 0.12 : mode === 'cry' ? 0.3 : mode === 'phone' ? 0.3 : -0.04;
}

// ═══════════════════════ Erase-X (Ep 18–19) CHARACTER SHEET — Aarav + Papa in the 3D-cartoon look ═══════════════════════
// t = 0 Aarav full · 1 Papa full · 2 Papa tearing + Aarav · 3 Aarav walk · 10..13 close-ups
export const SUBS = [];
export const DUR = 14;
reg('arTee', '#e3a737', { ow: 4 }); reg('arTrack', '#8d9099', { ow: 4 }); reg('arStripe', '#d9dbe0', { ow: 2 }); reg('arSkin', '#b07a55', { ow: 4 }); reg('arHead', '#b07a55', { ow: 4.5, head: 'aarav', shade: 0 });
reg('arHair', '#16110f', { ow: 4 }); reg('sneak', '#f2f0ea', { ow: 3.5 }); reg('pencil', '#f2b632', { ow: 2.5 }); reg('eraser', '#f29ab8', { ow: 2 }); reg('band', '#1d1c22', { ow: 2.5 });
reg('st1', '#3f7fd0', { ow: 0, shade: 0 }); reg('st2', '#d94a4a', { ow: 0, shade: 0 }); reg('st3', '#4caf6a', { ow: 0, shade: 0 }); reg('st4', '#7a5ad0', { ow: 0, shade: 0 });
reg('peShirt', '#c9dced', { ow: 4 }); reg('peCuff', '#e4eef6', { ow: 3 }); reg('peTrou', '#4a4d57', { ow: 4 }); reg('peSkin', '#b47f5a', { ow: 4 }); reg('peHead', '#b47f5a', { ow: 4.5, head: 'papaE', shade: 0 });
reg('peHair', '#1c1816', { ow: 4 }); reg('peGrey', '#8d8b8f', { ow: 3 }); reg('belt', '#6b4226', { ow: 3 }); reg('buckle', '#c9ccd2', { ow: 2.5 }); reg('steel', '#c3c7cf', { ow: 2.5 }); reg('btn', '#7f97ad', { ow: 0, shade: 0 }); reg('oxford', '#1f1d22', { ow: 3.5 });
reg('paperP', '#f0a35a', { ow: 3 }); reg('paperS', '#9a6fbf', { ow: 0, shade: 0 }); reg('paperB', '#4f86a8', { ow: 0, shade: 0 });
reg('hWall', '#f1e3c8', { ow: 0, shade: 0 }); reg('hDado', '#c96f4a', { ow: 0, shade: 0 }); reg('hFloor', '#d9cfc0', { ow: 0, shade: 0 }); reg('hWin', '#24345e', { ow: 3, shade: 0 }); reg('hFrame', '#8a5a34', { ow: 3 });
const CAST = [
  { id: 'aarav', name: 'आरव', role: '17 साल · पेंटर · कान पर पेंसिल', line: '"पापा के दिमाग़ से… उनका गुस्सा मिटा दो"' },
  { id: 'papa', name: 'पापा', role: 'सख़्त · पर दिल में सिर्फ़ फ़िक्र', line: '"इससे घर नहीं चलता!"' },
];
let N, scene, cam, CH = {}, SEPIA = 0, PAPA2, AAR2, AAR3, PAINT = [];
const COLF = c => c;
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
function build() {
  scene = new THREE.Scene(); MAP = R;
  boxm(scene, 'hFloor', -3, -0.05, -3, 30, 0, 6); boxm(scene, 'hWall', -3, 0, -1.4, 30, 4, -1.3); boxm(scene, 'hDado', -3, 0, -1.3, 30, 0.9, -1.28);
  for (let x = -1; x < 28; x += 4) { boxm(scene, 'hFrame', x + 0.9, 1.6, -1.29, x + 1.7, 2.5, -1.26); boxm(scene, 'hWin', x + 0.97, 1.67, -1.26, x + 1.63, 2.43, -1.25); }
  CH.aarav = aaravRig(G(scene, 0, 0, 0)); CH.papa = papaRig(G(scene, 4, 0, 0));
  PAPA2 = papaRig(G(scene, 8.35, 0, 0)); AAR2 = aaravRig(G(scene, 7.6, 0, 0.3));
  AAR3 = aaravRig(G(scene, 12, 0, 0));
  poseRig(CH.aarav, 'phone', 0); poseRig(CH.papa, 'stand', 0); poseRig(PAPA2, 'tear', 0); poseRig(AAR2, 'cry', 0);
  const ph = phoneProp(CH.aarav.arms[1].hg); ph.position.set(0, -0.06, 0.03); ph.rotation.set(-1.3, 0, 0);
  PAINT = [paintingHalf(PAPA2.arms[-1].hg, -1), paintingHalf(PAPA2.arms[1].hg, 1)];
  CH.aarav.g.parent.rotation.y = 0.25; CH.papa.g.parent.rotation.y = -0.2; PAPA2.g.parent.rotation.y = -0.35; AAR2.g.parent.rotation.y = 0.5;
  cam = new THREE.PerspectiveCamera(40, RW / RH, 0.03, 200);
  N = makeNPR();
}
const LK = { aarav: { skin: '#b07a55', iris: '#2a1c14', brow: '#16110f' }, papa: { skin: '#b47f5a', iris: '#2a1c14', brow: '#1c1816', mooch: '#1c1816', rect: 1 } };
const CU = [
  ['aarav', { eyes: 'squeeze', brows: 'sad', mouth: 'cry' }, 'रोना', 1], ['papa', { eyes: 'open', brows: 'angry', mouth: 'yell' }, 'गुस्सा'],
  ['papa', { eyes: 'open', brows: 'worried', mouth: 'knowing' }, '"आप कौन हैं?"'], ['aarav', { eyes: 'pop', brows: 'up', mouth: 'o' }, 'झटका'],
];

let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const i = Math.round(t);
  let title = '', sub = '', line2 = '', heads = ['aarav', 'papaE'];
  const fc = []; // [rig, look, exp, tears]
  if (t >= 9.5) {
    const [who, exp, lab, tears] = CU[clamp(i - 10, 0, 3)], c = who === 'aarav' ? CH.aarav : CH.papa;
    if (who === 'aarav') poseRig(CH.aarav, 'stand', 0);
    c.head.updateWorldMatrix(true, false); const hp = V(0, 0, 0).applyMatrix4(c.head.matrixWorld), x = c.g.parent.position.x;
    cam.fov = 30; const yaw = c.g.parent.rotation.y; cam.position.set(hp.x + Math.sin(yaw) * 1.15, hp.y + 0.02, Math.cos(yaw) * 1.15); cam.lookAt(V(hp.x, hp.y - 0.08, 0));
    title = who === 'aarav' ? 'आरव' : 'पापा'; sub = lab;
    fc.push([c, LK[who], exp, tears]);
  } else if (i <= 1) {
    const C0 = CAST[i], c = CH[C0.id], x = c.g.parent.position.x;
    if (i === 0) poseRig(CH.aarav, 'phone', 0);
    cam.fov = 40; cam.position.set(x, 1.05, 3.35); cam.lookAt(V(x, 0.92, 0));
    title = C0.name; sub = C0.role; line2 = C0.line;
    fc.push([c, LK[C0.id], i === 0 ? { eyes: 'sad', brows: 'sad', mouth: 'sad' } : { eyes: 'open', brows: 'flat', mouth: 'flat' }, 0]);
  } else if (i === 2) {
    cam.fov = 42; cam.position.set(8.0, 1.2, 3.4); cam.lookAt(V(8.0, 0.95, 0));
    title = 'पापा · आरव'; sub = 'पेंटिंग फट गई'; line2 = 'हाथ · कोहनी · घुटने — सब जोड़ हिलते हैं';
    fc.push([PAPA2, LK.papa, { eyes: 'open', brows: 'angry', mouth: 'yell' }, 0], [AAR2, LK.aarav, { eyes: 'squeeze', brows: 'sad', mouth: 'cry' }, 1]);
  } else {
    poseRig(AAR3, 'walk', t); AAR3.g.parent.rotation.y = 0.6;
    cam.fov = 40; cam.position.set(12, 1.05, 3.35); cam.lookAt(V(12, 0.92, 0));
    title = 'आरव — चलते हुए'; sub = 'चलना · दौड़ना · बैठना · फ़ोन'; line2 = '';
    fc.push([AAR3, LK.aarav, { eyes: 'open', brows: 'flat', mouth: 'small' }, 0]);
  }
  cam.updateProjectionMatrix(); scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  drawRegions(Sh); glows(Sh, 1);
  fc.forEach(([c, lk, exp, tears], k) => faceOn(FACE, c, { ...lk, exp, look: [0, 0], tears, t }, 300 + 40 * k));
  maskTo(FACE, Sh, heads);
  const g = SUBT.g, close = t >= 9.5; g.save(); g.fillStyle = 'rgba(20,19,26,0.9)'; g.fillRect(0, 0, W, close ? 230 : 250); if (!close && line2) g.fillRect(0, H - 300, W, 300); g.restore();
  wtext(SUBT, title, 540, 130, { size: 110, col: '#ffd36a' });
  wtext(SUBT, sub, 540, 210, { size: 52, col: K.white });
  if (!close && line2) wtext(SUBT, line2, 540, H - 130, { size: 46, col: '#f6e7c9' });
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: 0.3, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }
export const EV = [];
`DRAW`
