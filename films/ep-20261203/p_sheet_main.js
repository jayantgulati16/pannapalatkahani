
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
  { id: 'rinku', name: 'रिंकू', role: 'दुल्हन का छोटा भाई · जासूस', line: '"इस आदमी को कोई नहीं जानता… मैं पता करूँगा!"', head: 'rinku' },
  { id: 'uncle', name: 'मेहमान अंकल', role: 'नाम? किसी को नहीं पता', line: '"बेटा… पनीर बहुत अच्छा बना है।"', head: 'uncle' },
  { id: 'papa', name: 'पापा', role: 'दुल्हन के पिताजी', line: 'साफ़ा · नेहरू जैकेट · हर मेहमान को नमस्ते', head: 'papa' },
  { id: 'bua', name: 'बुआ', role: 'हर बात पर राय', line: '"लड़के वालों का होगा!"', head: 'bua' },
  { id: 'bunty', name: 'बंटी', role: 'फ़ोटोग्राफ़र', line: '"हर फ़ोटो में… ये कौन है?"', head: 'bunty' },
  { id: 'pooja', name: 'पूजा', role: 'दुल्हन', line: 'आज इसकी शादी है 💍', head: 'pooja' },
];
let N, scene, cam, CH = {}, SEPIA = 0;
const COLF = c => c;
const XS = i => i * 4;
function build() {
  scene = new THREE.Scene(); MAP = R;
  pandal(scene, -3, 30, -1.4);
  const P_RK = { shirt: 'rkKurta', trou: 'rkPaj', skin: 'rkSkin', head: 'rkHead', hair: 'rkHair', trim: 'rkTrim', shoe: 'jutti' };
  const P_U = { shirt: 'uKurta', trou: 'uKurta', skin: 'uSkin', head: 'uHead', hair: 'uHair', shawl: 'uShawl', shawlB: 'uShawlB', shoe: 'chappal' };
  const P_P = { shirt: 'pKurta', trou: 'pKurta', skin: 'pSkin', head: 'pHead', hair: 'pHair', grey: 'pGrey', jacket: 'pJacket', shoe: 'jutti' };
  const P_BT = { shirt: 'btShirt', trou: 'btTrou', skin: 'btSkin', head: 'btHead', hair: 'btHair', vest: 'btVest', shoe: 'shoe' };
  CH.rinku = person(G(scene, XS(0), 0, 0), P_RK, { kurta: 1, hair: 'quiff', stole: 'rkTrim', thin: 1, hs: [0.95, 1.05, 0.95], handPose: { 1: 'open' } });
  CH.uncle = person(G(scene, XS(1), 0, 0), P_U, { kurta: 1, shawl: 1, hair: 'old', hunch: 1, thin: 1, hs: [0.92, 1.1, 0.95] });
  CH.papa = person(G(scene, XS(2), 0, 0), P_P, { kurta: 1, jacket: 1, belly: 1, wide: 1, safa: 1, hair: 'side', hs: [1.08, 0.97, 1.0], jaw: 1, handPose: { 1: 'open', '-1': 'open' } });
  CH.bua = woman(G(scene, XS(3), 0, 0), { saree: 'bSaree', pallu: 'bPallu', skin: 'bwSkin', head: 'bwHead', hair: 'bwHair' }, { bun: 1, necklace: 1, bangles: 1, jhumka: 1, purse: 1, wide: 1, hs: [1.08, 1.0, 1.0] });
  CH.bunty = person(G(scene, XS(4), 0, 0), P_BT, { hair: 'cap', vest: 1, cam: 1 });
  CH.pooja = woman(G(scene, XS(5), 0, 0), { saree: 'pjLehenga', pallu: 'pjDupatta', skin: 'pjSkin', head: 'pjHead', hair: 'pjHair' }, { hood: 1, flare: 1, necklace: 1, bangles: 1, jhumka: 1 });
  for (const k of ['rinku', 'uncle', 'papa', 'bunty']) poseRig(CH[k], 'stand', 0);
  CH.uncle.tor.rotation.x = 0.16;
  // Rinku: left hand on the hip, right arm pointing ("pakad liya!")
  { const A = CH.rinku.arms; A[-1].sj.rotation.set(0.1, 0, -0.55); A[-1].ej.rotation.set(-0.3, 0, 1.7); A[1].sj.rotation.set(-1.35, 0.0, 0.2); A[1].ej.rotation.set(-0.15, 0, 0); }
  // Uncle: both hands under the thali
  { const A = CH.uncle.arms; for (const s of [-1, 1]) { A[s].sj.rotation.set(-0.55, 0, s * 0.05); A[s].ej.rotation.set(-0.95, 0, 0); } }
  // Papa: namaste
  { const A = CH.papa.arms; for (const s of [-1, 1]) { A[s].sj.rotation.set(-0.3, -s * 0.2, -s * 0.5); A[s].ej.rotation.set(-1.6, -s * 1.1, 0); } }
  // Bunty: camera up at his eye
  { const A = CH.bunty.arms; for (const s of [-1, 1]) { A[s].sj.rotation.set(-0.9, 0, s * 0.45); A[s].ej.rotation.set(-1.6, s * 0.5, 0); } }
  CH.bunty.cam3.position.set(0.06, 1.6, 0.21);
  const th = thali(G(CH.uncle.root, 0, 1.0, 0.36)); CH.uncle.thali = th;
  for (const [k, y] of [['rinku', 0.3], ['uncle', -0.25], ['papa', 0.15], ['bua', -0.3], ['bunty', 0.35], ['pooja', -0.2]]) CH[k].g.parent.rotation.y = y;
  cam = new THREE.PerspectiveCamera(40, RW / RH, 0.03, 200);
  N = makeNPR();
}
const FACES = {
  rinku: { exp: { eyes: 'open', brows: 'angry', mouth: 'knowing' }, look: [0.4, 0], skin: '#d9a27f', iris: '#3a2414', brow: '#1b1412' },
  uncle: { exp: { eyes: 'half', brows: 'calm', mouth: 'knowing' }, look: [0, 0], skin: '#c98d68', iris: '#2a1c14', brow: '#e2ded6', old: 1, glasses: 1, mooch: '#f4f1ea' },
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
  drawRegions(Sh); glows(Sh, 1);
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
