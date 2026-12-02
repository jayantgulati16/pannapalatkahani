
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
  { id: 'pinky', name: 'पिंकी', role: '17 साल · रात 2 बजे भी फ़ोन पर', line: '"दादाजी… typing?!"', head: 'pinky' },
  { id: 'dadi', name: 'दादी', role: 'सबसे शांत… सबसे गहरी', line: 'कार्डिगन · मोटा चश्मा · दादाजी का पुराना फ़ोन', head: 'dadi' },
  { id: 'papa', name: 'पापा', role: 'घर के मुखिया · हर बात पर ग़ुस्सा', line: '"जिसने भी ये मज़ाक किया है… सच बता दो!"', head: 'papa17' },
  { id: 'mummy', name: 'मम्मी', role: 'डर के मारे चाय काँपती है', line: 'सूट · दुपट्टा · हाथ में चाय', head: 'mummy' },
  { id: 'bua', name: 'बुआ', role: 'सीधा पंडित जी को फ़ोन', line: '"पंडित जी! भूत ग्रुप में आ गया!"', head: 'bua17' },
  { id: 'dadaji', name: 'दादाजी', role: '2 साल पहले गुज़र गए… ग्रुप में अब भी हैं', line: 'सफ़ेद कुर्ता · मफ़लर · फ़ोटो पर माला', head: 'dadaji' },
];
let N, scene, cam, CH = {}, SEPIA = 0;
const COLF = c => c;
const XS = i => i * 4;
reg('hWall', '#f1e3c8', { ow: 0, shade: 0 }); reg('hDado', '#c96f4a', { ow: 0, shade: 0 }); reg('hFloor', '#d9cfc0', { ow: 0, shade: 0 }); reg('hWin', '#24345e', { ow: 3, shade: 0 }); reg('hFrame', '#8a5a34', { ow: 3 });
function build() {
  scene = new THREE.Scene(); MAP = R;
  boxm(scene, 'hFloor', -3, -0.05, -3, 30, 0, 6); boxm(scene, 'hWall', -3, 0, -1.4, 30, 4, -1.3); boxm(scene, 'hDado', -3, 0, -1.3, 30, 0.9, -1.28);
  for (let x = -1; x < 28; x += 4) { boxm(scene, 'hFrame', x + 0.9, 1.6, -1.29, x + 1.7, 2.5, -1.26); boxm(scene, 'hWin', x + 0.97, 1.67, -1.26, x + 1.63, 2.43, -1.25); }
  const P_PK = { shirt: 'pkHood', trou: 'pkPaj', skin: 'pkSkin', head: 'pkHead', hair: 'pkHair', scrunch: 'pkScr', pocket: 'pkPocket', cord: 'pkScr', shoe: 'chappal' };
  const P_PP = { shirt: 'ppShirt', trou: 'ppTrou', skin: 'ppSkin', head: 'ppHead', hair: 'ppHair', vest: 'ppVest', shoe: 'shoe' };
  const P_DD = { shirt: 'ddKurta', trou: 'ddKurta', skin: 'ddSkin', head: 'ddHead', hair: 'ddHair', stole: 'ddMuff', shoe: 'chappal' };
  CH.pinky = person(G(scene, XS(0), 0, 0), P_PK, { hair: 'pony', hood: 1, thin: 1, hs: [0.95, 1.03, 0.95] });
  CH.dadi = woman(G(scene, XS(1), 0, 0), { saree: 'dSaree', pallu: 'dSaree', skin: 'dSkin', head: 'dHead', hair: 'dHair', cardi: 'dCardi', cardiB: 'dCardiB' }, { bun: 1, cardigan: 1, bangles: 1, hs: [1.02, 0.98, 1.0] });
  CH.papa = person(G(scene, XS(2), 0, 0), P_PP, { vest: 1, pockets: false, belly: 1, wide: 1, hair: 'old', jaw: 1, hs: [1.05, 1.0, 1.0] });
  CH.mummy = woman(G(scene, XS(3), 0, 0), { saree: 'mmSuit', pallu: 'mmDup', skin: 'mmSkin', head: 'mmHead', hair: 'mmHair' }, { bun: 1, necklace: 1, bangles: 1, jhumka: 1 });
  CH.bua = woman(G(scene, XS(4), 0, 0), { saree: 'buSaree', pallu: 'buPallu', skin: 'buSkin', head: 'buHead', hair: 'buHair' }, { bun: 1, necklace: 1, bangles: 1, jhumka: 1, purse: 1, wide: 1, hs: [1.1, 0.98, 1.0] });
  CH.dadaji = person(G(scene, XS(5), 0, 0), P_DD, { kurta: 1, stole: 'ddMuff', hair: 'side', wide: 1, jaw: 1, hs: [1.05, 1.02, 1.0] });
  for (const k of ['pinky', 'papa', 'dadaji']) poseRig(CH[k], 'stand', 0);
  // Pinky: phone up in her right hand, looking at it
  { const A = CH.pinky.arms; A[1].sj.rotation.set(-0.75, 0, 0.1); A[1].ej.rotation.set(-1.35, 0.3, 0); A[-1].sj.rotation.set(0.05, 0, -0.15); }
  const ph = phoneProp(CH.pinky.arms[1].hg); ph.position.set(0, -0.06, 0.03); ph.rotation.set(-1.3, 0, 0);
  // Papa: one finger up, scolding
  { const A = CH.papa.arms; A[1].sj.rotation.set(-1.0, 0, 0.35); A[1].ej.rotation.set(-1.4, 0, 0); }
  // Mummy's chai cup (in front of her hands) · Dadi: the old phone in her hands
  cylm(G(CH.mummy.g, 0, 1.13, 0.27), 'cup', 0, 0, 0, 0.035, 0.03, 0.07, 16);
  const dp = phoneProp(G(CH.dadi.g, 0, 1.13, 0.27)); dp.rotation.set(-0.9, 0, 0);
  for (const [k, y] of [['pinky', 0.25], ['dadi', -0.2], ['papa', 0.15], ['mummy', -0.25], ['bua', 0.2], ['dadaji', -0.1]]) CH[k].g.parent.rotation.y = y;
  cam = new THREE.PerspectiveCamera(40, RW / RH, 0.03, 200);
  N = makeNPR();
}
const FACES = {
  pinky: { exp: { eyes: 'pop', brows: 'up', mouth: 'o' }, look: [0.3, 0.6], skin: '#dcaa86', fem: 1, iris: '#2a1c14', brow: '#1a1210' },
  dadi: { exp: { eyes: 'calm', brows: 'calm', mouth: 'smile' }, look: [0, 0], skin: '#c98d68', fem: 1, iris: '#2a1c14', brow: '#cfcac2', old: 1, glasses: 1, bindi: 1 },
  papa: { exp: { eyes: 'open', brows: 'angry', mouth: 'yell' }, look: [0, 0], skin: '#c98d68', iris: '#2a1c14', brow: '#2b2421', mooch: '#2b2421' },
  mummy: { exp: { eyes: 'pop', brows: 'worried', mouth: 'wavy' }, look: [-0.3, 0], skin: '#d39c78', fem: 1, iris: '#2a1c14', brow: '#211816', bindi: 1 },
  bua: { exp: { eyes: 'open', brows: 'up', mouth: 'yell' }, look: [0.4, 0], skin: '#cf9a76', fem: 1, iris: '#2a1c14', brow: '#2a1d18', bindi: 1 },
  dadaji: { exp: { eyes: 'happy', brows: 'calm', mouth: 'grin' }, look: [0, 0], skin: '#c48a66', iris: '#2a1c14', brow: '#e2ded6', old: 1, mooch: '#f4f1ea' },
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
