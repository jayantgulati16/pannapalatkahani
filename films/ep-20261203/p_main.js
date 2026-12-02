
// poses for the person() rig (same as Ep 15's poseRig)
function poseRig(Rg, mode, t) {
  const walk = mode === 'walk' || mode === 'walkhold', run = mode === 'run', sit = mode === 'sit' || mode === 'sithold';
  const f = run ? 2.3 : 1.5, ph = t * Math.PI * 2 * f;
  Rg.hips.position.y = sit ? 0.47 : 0.92 + (run ? 0.045 * Math.abs(Math.sin(ph)) : walk ? 0.02 * Math.abs(Math.sin(ph)) : mode === 'scared' ? -0.02 + 0.008 * Math.sin(t * 10) : 0);
  Rg.tor.rotation.x = run ? 0.3 : sit ? 0.12 : mode === 'scared' ? 0.06 + 0.025 * Math.sin(t * 10) : 0.04;
  for (const s of [-1, 1]) {
    const a = Math.sin(ph + (s > 0 ? 0 : Math.PI)), L = Rg.legs[s], A = Rg.arms[s];
    if (sit) { L.hj.rotation.x = -1.5; L.kj.rotation.x = 1.45; }
    else if (run || walk) { L.hj.rotation.x = -(run ? 0.8 : 0.42) * a; L.kj.rotation.x = run ? 0.25 + 1.05 * Math.max(0, -a) : 0.08 + 0.5 * Math.max(0, -a); }
    else { L.hj.rotation.x = s > 0 ? -0.05 : 0.04; L.kj.rotation.x = 0.04; }
    const hold = mode === 'hold' || mode === 'walkhold' || mode === 'sithold';
    if (run) { A.sj.rotation.set(0.85 * a, 0, s * 0.12); A.ej.rotation.set(-1.35, 0, 0); }
    else if (mode === 'scared') { A.sj.rotation.set(-0.35, 0, s * 0.3); A.ej.rotation.set(-1.75, 0, 0); }
    else if (hold) { A.sj.rotation.set(-0.75, 0, s * 0.05); A.ej.rotation.set(-0.75, 0, 0); }
    else if (mode === 'shoot') { A.sj.rotation.set(-0.95, 0, s * 0.35); A.ej.rotation.set(-1.15, 0, -s * 0.5); }
    else if (mode === 'point' && s > 0) { A.sj.rotation.set(-1.35, 0, 0.15); A.ej.rotation.set(-0.1, 0, 0); }
    else if (mode === 'hips') { A.sj.rotation.set(0.1, 0, s * 0.55); A.ej.rotation.set(-0.3, 0, -s * 1.7); }
    else if (sit) { A.sj.rotation.set(-0.35, 0, s * 0.1); A.ej.rotation.set(-1.0, 0, 0); }
    else { A.sj.rotation.set(walk ? 0.3 * a : 0.04, 0, s * 0.12); A.ej.rotation.set(-0.2, 0, 0); }
  }
  Rg.head.rotation.x = run ? -0.22 : sit ? 0.12 : -0.04;
}

// ═══════════════════════ CHARACTER SHEET (Ep 16, before the story is built) ═══════════════════════
// t = 0..5 → full body of cast member t · t = 10..15 → face close-up of cast member t-10
export const SUBS = [];
export const DUR = 6;
const CAST = [
  { id: 'rinku', name: 'रिंकू', role: 'दुल्हन का छोटा भाई · जासूस', line: 'पीला कुर्ता · हर बात की तह तक', head: 'rinku' },
  { id: 'uncle', name: 'मेहमान अंकल', role: 'नाम? किसी को नहीं पता', line: 'काली शॉल · सफ़ेद मूँछ · गोल चश्मा · थाली', head: 'uncle' },
  { id: 'papa', name: 'पापा', role: 'दुल्हन के पिताजी', line: 'मैरून जैकेट · शादी का सारा टेंशन', head: 'papa' },
  { id: 'bua', name: 'बुआ', role: 'हर बात पर राय', line: 'रानी साड़ी · जूड़ा · बिंदी', head: 'bua' },
  { id: 'bunty', name: 'बंटी', role: 'फ़ोटोग्राफ़र', line: 'उल्टी टोपी · कैमरा · "ज़ूम करो!"', head: 'bunty' },
  { id: 'pooja', name: 'पूजा', role: 'दुल्हन', line: 'लाल लहँगा · मांग टीका', head: 'pooja' },
];
let N, scene, cam, CH = {}, SEPIA = 0;
const COLF = c => c;
const XS = i => i * 4;
function build() {
  scene = new THREE.Scene(); MAP = R;
  boxm(scene, 'bdFloor', -3, -0.05, -3, 30, 0, 6); boxm(scene, 'bdWall', -3, 0, -1.4, 30, 5, -1.3);
  const P_RK = { shirt: 'rkKurta', trou: 'rkPaj', skin: 'rkSkin', head: 'rkHead', hair: 'rkHair', shoe: 'shoe' };
  const P_U = { shirt: 'uKurta', trou: 'uKurta', skin: 'uSkin', head: 'uHead', hair: 'uHair', shawl: 'uShawl', shawlB: 'uShawlB', shoe: 'chappal' };
  const P_P = { shirt: 'pKurta', trou: 'pKurta', skin: 'pSkin', head: 'pHead', hair: 'pHair', jacket: 'pJacket', shoe: 'shoe' };
  const P_BT = { shirt: 'btShirt', trou: 'btTrou', skin: 'btSkin', head: 'btHead', hair: 'btHair', shoe: 'shoe' };
  CH.rinku = person(G(scene, XS(0), 0, 0), P_RK, { kurta: 1, hair: 'side' });
  CH.uncle = person(G(scene, XS(1), 0, 0), P_U, { kurta: 1, shawl: 1, hair: 'old' });
  CH.papa = person(G(scene, XS(2), 0, 0), P_P, { kurta: 1, jacket: 1, belly: 1, hair: 'side' });
  CH.bua = woman(G(scene, XS(3), 0, 0), { saree: 'bSaree', pallu: 'bPallu', skin: 'bwSkin', head: 'bwHead', hair: 'bwHair' }, { bun: 1, necklace: 1, bangles: 1 });
  CH.bunty = person(G(scene, XS(4), 0, 0), P_BT, { hair: 'cap', cam: 1 });
  CH.pooja = woman(G(scene, XS(5), 0, 0), { saree: 'pjLehenga', pallu: 'pjDupatta', skin: 'pjSkin', head: 'pjHead', hair: 'pjHair' }, { hood: 1, flare: 1, necklace: 1, bangles: 1 });
  poseRig(CH.rinku, 'hips', 0); poseRig(CH.uncle, 'hold', 0); poseRig(CH.papa, 'stand', 0); poseRig(CH.bunty, 'hold', 0);
  CH.uncle.root.updateMatrixWorld(true);
  const th = thali(G(CH.uncle.root, 0, 1.03, 0.42)); CH.uncle.thali = th;
  for (const [k, y] of [['rinku', 0.3], ['uncle', -0.25], ['papa', 0.25], ['bua', -0.3], ['bunty', 0.3], ['pooja', -0.2]]) CH[k].g.parent.rotation.y = y;
  cam = new THREE.PerspectiveCamera(40, RW / RH, 0.03, 200);
  N = makeNPR();
}
const FACES = {
  rinku: { exp: { eyes: 'open', brows: 'angry', mouth: 'knowing' }, look: [0.4, 0], skin: '#d9a27f', iris: '#3a2414', brow: '#1b1412' },
  uncle: { exp: { eyes: 'half', brows: 'calm', mouth: 'smile' }, look: [0, 0], skin: '#c98d68', iris: '#2a1c14', brow: '#e2ded6', old: 1, glasses: 1, mooch: '#f4f1ea' },
  papa: { exp: { eyes: 'open', brows: 'worried', mouth: 'flat' }, look: [-0.3, 0], skin: '#cf9a76', iris: '#2a1c14', brow: '#4a4540', mooch: '#4a4540' },
  bua: { exp: { eyes: 'half', brows: 'up', mouth: 'knowing' }, look: [0.5, 0], skin: '#d39c78', fem: 1, iris: '#2a1c14', brow: '#211816', bindi: 1 },
  bunty: { exp: { eyes: 'happy', brows: 'up', mouth: 'grin' }, look: [0, 0], skin: '#c98d68', iris: '#2a1c14', brow: '#17110f' },
  pooja: { exp: { eyes: 'calm', brows: 'calm', mouth: 'smile' }, look: [0, 0], skin: '#dcaa86', fem: 1, iris: '#2a1c14', brow: '#1a1210', bindi: 1, tikka: 1, blush: 1 },
};

let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const close = t >= 9.5, i = Math.round(close ? t - 10 : t), C0 = CAST[clamp(i, 0, 5)], x = XS(clamp(i, 0, 5));
  const c = CH[C0.id]; c.head.updateWorldMatrix(true, false); const hp = V(0, 0, 0).applyMatrix4(c.head.matrixWorld);
  if (close) { cam.fov = 30; cam.position.set(x + 0.05, hp.y + 0.02, 1.25); cam.lookAt(V(x, hp.y - 0.06, 0)); }
  else { cam.fov = 40; cam.position.set(x, 1.05, 3.35); cam.lookAt(V(x, 0.92, 0)); }
  cam.updateProjectionMatrix(); scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  drawRegions(Sh);
  for (const k in CH) faceOn(FACE, CH[k], { ...FACES[k], t: 0 }, 300 + 40 * CAST.findIndex(q => q.id === k));
  maskTo(FACE, Sh, CAST.map(q => q.head));
  // name card
  const g = SUBT.g; g.save(); g.fillStyle = 'rgba(20,19,26,0.9)'; g.fillRect(0, 0, W, close ? 230 : 250); g.fillRect(0, H - (close ? 0 : 300), W, close ? 0 : 300); g.restore();
  wtext(SUBT, C0.name, 540, 130, { size: 110, col: '#ffd36a' });
  wtext(SUBT, C0.role, 540, 210, { size: 52, col: K.white });
  if (!close) wtext(SUBT, C0.line, 540, H - 130, { size: 50, col: '#f6e7c9' });
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: 0.3, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }
export const EV = [];
`DRAW`
