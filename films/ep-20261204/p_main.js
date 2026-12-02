
// ═══════════════════════ शादी का अनजान मेहमान (Ep 16, 3 Dec) — set, timeline, shots ═══════════════════════
// One video, ~55 s. Creepy hook → horror chase → comedy payoff → last twist + loop.

// ——— extra regions ———
reg('floorB', '#d8c7a3', { ow: 0, shade: 0 }); reg('ceilF', '#5e1a28', { ow: 0, shade: 0 }); reg('fwall', '#f6e3c6', { ow: 3 });
reg('chairW', '#f4f2ec', { ow: 3 }); reg('bow', '#c8233a', { ow: 2.5 }); reg('cloth', '#f7f5ef', { ow: 3 }); reg('skirt', '#c8233a', { ow: 3 });
reg('gift1', '#2f8a7a', { ow: 3 }); reg('gift2', '#e2a23a', { ow: 3 }); reg('gift3', '#7a3e9a', { ow: 3 }); reg('album', '#6d1f2c', { ow: 3.5 }); reg('albumP', '#f3ead2', { ow: 2.5, shade: 0 });
reg('gSher', '#f1d9a0', { ow: 4 }); reg('gSafa', '#e85a8c', { ow: 4 }); reg('gSafa2', '#f2b632', { ow: 3.5 }); reg('gSkin', '#d6a07c', { ow: 4 }); reg('gHead', '#d6a07c', { ow: 4.5, head: 'groom', shade: 0 }); reg('gHair', '#1a1210', { ow: 4 });
reg('fKurta', '#3f8a5a', { ow: 4 }); reg('fSkin', '#c48a66', { ow: 4 }); reg('fHead', '#c48a66', { ow: 4.5, head: 'fufa', shade: 0 });
reg('mLehenga', '#b02a52', { ow: 4 }); reg('mDup', '#e07a5a', { ow: 4 });
reg('stage', '#f3e2b8', { ow: 3 });

// ——— the pandal hall: x −6..6, z −3..7 ———
const HX0 = -6, HX1 = 6, HZ0 = -3, HZ1 = 7;
function wallStrip(p, len, ox, oz, yaw) {   // drapes + marigold swags + fairy lights; local +x along the wall, +z into the hall
  const g = G(p, ox, 0, oz); g.rotation.y = yaw;
  for (let x = 0, i = 0; x < len - 0.01; x += 0.5, i++) boxm(g, i % 2 ? 'drapeA' : 'drapeB', x, 0, -(i % 2 ? 0 : 0.06), x + 0.5, 4.2, 0.02 - (i % 2 ? 0 : 0.06));
  for (let x = 0; x < len - 0.5; x += 1.6) {
    for (let k = 0; k <= 12; k++) { const u = k / 12, y = 2.5 - 0.32 * Math.sin(u * Math.PI); ball(g, k % 3 === 1 ? 'genda2' : 'genda', x + u * 1.6, y, 0.12, 0.05); }
    for (let k = 0; k < 6; k++) ball(g, k % 2 ? 'genda2' : 'genda', x, 2.45 - k * 0.11, 0.12, 0.045);
  }
  for (let x = 0; x < len; x += 0.25) ball(g, 'fairy', x, 2.75 - 0.08 * Math.sin(x * 2.3), 0.1, 0.018);
  return g;
}
function chair(p, x, z, yaw = 0) {
  const g = G(p, x, 0, z); g.rotation.y = yaw;
  boxm(g, 'chairW', -0.22, 0.44, -0.22, 0.22, 0.5, 0.22); boxm(g, 'chairW', -0.22, 0.5, -0.24, 0.22, 1.0, -0.2);
  for (const [a, b] of [[-0.19, -0.19], [0.19, -0.19], [-0.19, 0.19], [0.19, 0.19]]) boxm(g, 'chairW', a - 0.02, 0, b - 0.02, a + 0.02, 0.44, b + 0.02);
  boxm(g, 'bow', -0.23, 0.72, -0.25, 0.23, 0.8, -0.19); ball(g, 'bow', 0, 0.76, -0.27, 0.06, 1.4, 0.8, 0.5);
  return g;
}
function chafer(p, x, z) { const g = G(p, x, 0.8, z); cylm(g, 'steel', 0, 0.06, 0, 0.17, 0.15, 0.12, 22); const d = add(M(new THREE.SphereGeometry(0.16, 22, 12, 0, Math.PI * 2, 0, Math.PI / 2), 'steel'), 0, 0.12, 0, g); ball(g, 'steel', 0, 0.29, 0, 0.025); return g; }
function hall(p) {
  const g = G(p);
  boxm(g, 'floorB', HX0, -0.06, HZ0, HX1, -0.01, HZ1); boxm(g, 'carpet', -0.8, -0.01, -1.0, 0.8, 0, HZ1);
  boxm(g, 'ceilF', HX0, 4.2, HZ0, HX1, 4.3, HZ1);
  wallStrip(g, HX1 - HX0, HX0, HZ0, 0); wallStrip(g, HX1 - HX0, HX1, HZ1, Math.PI);
  wallStrip(g, HZ1 - HZ0, HX0, HZ1, Math.PI / 2); wallStrip(g, HZ1 - HZ0, HX1, HZ0, -Math.PI / 2);
  // the photo spot: a flower wall (cream panel + hanging marigold strings) on a low stage
  boxm(g, 'stage', -2.2, -0.01, -2.95, 2.2, 0.06, -1.1);
  boxm(g, 'fwall', -1.9, 0.06, -2.94, 1.9, 2.9, -2.86);
  for (let i = 0; i < 15; i++) { const x = -1.75 + i * 0.25; for (let k = 0; k < 15; k++) ball(g, (i + k) % 3 ? 'genda' : 'genda2', x, 2.8 - k * 0.15, -2.82, 0.055); }
  for (let i = 0; i < 26; i++) { const a = Math.PI * i / 25; ball(g, i % 2 ? 'genda2' : 'genda', 1.95 * Math.cos(a), 2.9 + 0.5 * Math.sin(a), -2.84, 0.07); }
  // chairs (rows on the left, a few scattered), the chair by the buffet where the shawl is found
  for (const [x, z] of [[-4.6, 1.6], [-4.0, 1.6], [-3.4, 1.6], [-4.6, 2.5], [-4.0, 2.5], [-3.4, 2.5], [-2.2, 3.4], [3.6, 2.2], [4.2, 2.4], [0.9, 5.3], [3.1, 4.7]]) chair(g, x, z, 0);
  chair(g, 2.4, 5.0, Math.PI);
  // the buffet along the front wall
  boxm(g, 'skirt', 1.4, 0, 6.0, 4.8, 0.74, 6.62); boxm(g, 'cloth', 1.35, 0.74, 5.95, 4.85, 0.8, 6.67);
  for (const x of [1.8, 2.5, 3.2, 3.9, 4.5]) chafer(g, x, 6.3);
  // the gift table (left), the old family album lies on it
  boxm(g, 'skirt', -5.2, 0, -0.75, -3.8, 0.74, -0.15); boxm(g, 'cloth', -5.25, 0.74, -0.8, -3.75, 0.8, -0.1);
  boxm(g, 'gift1', -5.1, 0.8, -0.65, -4.8, 1.05, -0.35); boxm(g, 'gift2', -4.75, 0.8, -0.7, -4.5, 1.15, -0.45); boxm(g, 'gift3', -4.95, 1.05, -0.6, -4.85, 1.2, -0.4);
  return g;
}
const shawlOnChair = p => { const g = G(p, 2.4, 0, 5.0); g.rotation.y = Math.PI; boxm(g, 'uShawl', -0.24, 0.5, -0.24, 0.24, 0.56, 0.12); const b = boxm(g, 'uShawl', -0.25, 0.56, -0.26, 0.25, 1.02, -0.18); boxm(g, 'uShawlB', -0.25, 0.44, 0.08, 0.25, 0.56, 0.13); boxm(g, 'uShawlB', -0.26, 0.98, -0.27, 0.26, 1.03, -0.17); return g; };
function albumProp(p) {   // an open album: two thick maroon covers, cream pages
  const g = G(p); const L = G(g); L.rotation.z = 0.12; boxm(L, 'album', -0.32, 0, -0.12, 0, 0.025, 0.12); boxm(L, 'albumP', -0.3, 0.025, -0.11, -0.01, 0.035, 0.11);
  const Rt = G(g); Rt.rotation.z = -0.12; boxm(Rt, 'album', 0, 0, -0.12, 0.32, 0.025, 0.12); boxm(Rt, 'albumP', 0.01, 0.025, -0.11, 0.3, 0.035, 0.11);
  return g;
}

// ——— poses (person rig) ———
function poseP(c, mode, t) {
  const walk = mode === 'walk', ph = t * Math.PI * 2 * 1.5;
  c.hips.position.y = 0.92 + (walk ? 0.02 * Math.abs(Math.sin(ph)) : mode === 'scared' ? -0.02 + 0.008 * Math.sin(t * 10) : 0);
  c.tor.rotation.x = (c.baseLean || 0) + (mode === 'scared' ? 0.06 + 0.025 * Math.sin(t * 10) : mode === 'laugh' ? -0.12 + 0.04 * Math.sin(t * 14) : 0.04);
  for (const s of [-1, 1]) {
    const a = Math.sin(ph + (s > 0 ? 0 : Math.PI)), L = c.legs[s], A = c.arms[s];
    if (walk) { L.hj.rotation.x = -0.42 * a; L.kj.rotation.x = 0.08 + 0.5 * Math.max(0, -a); } else { L.hj.rotation.x = s > 0 ? -0.05 : 0.04; L.kj.rotation.x = 0.04; }
    if (mode === 'scared') { A.sj.rotation.set(-0.35, 0, s * 0.3); A.ej.rotation.set(-1.75, 0, 0); }
    else if (mode === 'hold') { A.sj.rotation.set(-0.75, 0, s * 0.05); A.ej.rotation.set(-0.75, 0, 0); }
    else if (mode === 'thali') { A.sj.rotation.set(-0.55, 0, s * 0.05); A.ej.rotation.set(-0.95, 0, 0); }
    else if (mode === 'point' && s > 0) { A.sj.rotation.set(-1.35, 0, 0.2); A.ej.rotation.set(-0.15, 0, 0); }
    else if (mode === 'point' && s < 0) { A.sj.rotation.set(0.1, 0, -0.55); A.ej.rotation.set(-0.3, 0, 1.7); }
    else if (mode === 'hips') { A.sj.rotation.set(0.1, 0, s * 0.55); A.ej.rotation.set(-0.3, 0, -s * 1.7); }
    else if (mode === 'shrug') { A.sj.rotation.set(-0.2, 0, s * 0.7); A.ej.rotation.set(-1.2, s * 0.6, 0); }
    else if (mode === 'camera') { A.sj.rotation.set(-0.9, 0, s * 0.45); A.ej.rotation.set(-1.6, s * 0.5, 0); }
    else if (mode === 'laugh') { A.sj.rotation.set(s > 0 ? -1.1 : 0.1, 0, s > 0 ? 0.25 : -0.4); A.ej.rotation.set(s > 0 ? -0.3 : -1.6, 0, 0); }
    else if (mode === 'give' && s > 0) { A.sj.rotation.set(-1.05, 0, 0.05); A.ej.rotation.set(-0.35, 0, 0); }
    else if (mode === 'give' && s < 0) { A.sj.rotation.set(-0.55, 0, -0.05); A.ej.rotation.set(-0.95, 0, 0); }
    else { A.sj.rotation.set(walk ? 0.3 * a : 0.04, 0, s * 0.12); A.ej.rotation.set(-0.2, 0, 0); }
  }
}

// ——— build the world ———
let N, scene, cam, HALL, SHAWL, ALBUM, THALI, SEPIA = 0, C = {};
const COLF = c => { if (!SEPIA) return c; const [r, g, b] = hex(c); const s = [0.393 * r + 0.769 * g + 0.189 * b, 0.349 * r + 0.686 * g + 0.168 * b, 0.272 * r + 0.534 * g + 0.131 * b].map(v => Math.min(255, v)); const k = SEPIA > 1 ? 0.1 : 0.25; return '#' + [r, g, b].map((v, i) => Math.round(v * k + s[i] * (1 - k) * (SEPIA > 1 ? 0.85 : 0.92)).toString(16).padStart(2, '0')).join(''); };
const placeAt = (p, x, z, yaw) => { const g = G(p, x, 0, z); g.rotation.y = yaw; return g; };
function build() {
  scene = new THREE.Scene(); MAP = R;
  HALL = hall(scene); SHAWL = shawlOnChair(scene);
  const P_RK = { shirt: 'rkKurta', trou: 'rkPaj', skin: 'rkSkin', head: 'rkHead', hair: 'rkHair', trim: 'rkTrim', shoe: 'jutti' };
  const P_U = { shirt: 'uKurta', trou: 'uKurta', skin: 'uSkin', head: 'uHead', hair: 'uHair', shawl: 'uShawl', shawlB: 'uShawlB', shoe: 'chappal' };
  const P_P = { shirt: 'pKurta', trou: 'pKurta', skin: 'pSkin', head: 'pHead', hair: 'pHair', grey: 'pGrey', jacket: 'pJacket', shoe: 'jutti' };
  const P_PY = { ...P_P, grey: 0 };
  const P_BT = { shirt: 'btShirt', trou: 'btTrou', skin: 'btSkin', head: 'btHead', hair: 'btHair', vest: 'btVest', shoe: 'shoe' };
  const P_G = { shirt: 'gSher', trou: 'gSher', skin: 'gSkin', head: 'gHead', hair: 'gHair', trim: 'gold', shoe: 'jutti', safa: 'gSafa', safa2: 'gSafa2' };
  const P_F = { shirt: 'fKurta', trou: 'rkPaj', skin: 'fSkin', head: 'fHead', hair: 'gHair', shoe: 'jutti', safa: 'gSafa', safa2: 'gSafa2' };
  const P_D = { shirt: 'uKurta', trou: 'uKurta', skin: 'gSkin', head: 'gHead', hair: 'gHair', jacket: 'pJacket', shoe: 'jutti' };
  C.rinku = person(scene, P_RK, { kurta: 1, hair: 'quiff', stole: 'rkTrim', thin: 1, hs: [0.95, 1.05, 0.95] });
  C.uncle = person(scene, P_U, { kurta: 1, shawl: 1, hair: 'old', thin: 1, hs: [0.92, 1.1, 0.95] }); C.uncle.baseLean = 0.12;
  C.papa = person(scene, P_P, { kurta: 1, jacket: 1, belly: 1, wide: 1, safa: 1, hair: 'side', hs: [1.08, 0.97, 1.0], jaw: 1 });
  C.bunty = person(scene, P_BT, { hair: 'cap', vest: 1, cam: 1 });
  C.groom = person(scene, P_G, { kurta: 1, safa: 1, hair: 'side' });
  C.fufa = person(scene, P_F, { kurta: 1, safa: 1, belly: 1, hair: 'side', jaw: 1 });
  C.ypapa = person(scene, P_PY, { kurta: 1, jacket: 1, safa: 1, hair: 'side', jaw: 1 });
  C.dada = person(scene, P_D, { kurta: 1, jacket: 1, hair: 'side', thin: 1 });
  C.bua = woman(placeAt(scene, 0, 0, 0), { saree: 'bSaree', pallu: 'bPallu', skin: 'bwSkin', head: 'bwHead', hair: 'bwHair' }, { bun: 1, necklace: 1, bangles: 1, jhumka: 1, purse: 1, wide: 1, hs: [1.08, 1.0, 1.0] });
  C.pooja = woman(placeAt(scene, 0, 0, 0), { saree: 'pjLehenga', pallu: 'pjDupatta', skin: 'pjSkin', head: 'pjHead', hair: 'pjHair' }, { hood: 1, flare: 1, necklace: 1, bangles: 1, jhumka: 1 });
  C.ymummy = woman(placeAt(scene, 0, 0, 0), { saree: 'mLehenga', pallu: 'mDup', skin: 'pjSkin', head: 'pjHead', hair: 'pjHair' }, { hood: 1, flare: 1, necklace: 1, bangles: 1 });
  C.dadi = woman(placeAt(scene, 0, 0, 0), { saree: 'bSaree', pallu: 'bPallu', skin: 'pjSkin', head: 'pjHead', hair: 'pjHair' }, { hood: 1, necklace: 1, bangles: 1 });
  THALI = thali(G(C.uncle.root, 0, 1.0, 0.36));
  ALBUM = albumProp(G(C.rinku.root, 0, 1.02, 0.42)); ALBUM.parent.rotation.x = -0.5;
  cam = new THREE.PerspectiveCamera(46, RW / RH, 0.03, 200);
  N = makeNPR();
}
// put a character: rigs (person) move their root, women move their placing group
function put(c, x, z, yaw, vis = true) { const g = c.root || c.g.parent; g.position.set(x, 0, z); g.rotation.y = yaw; c.g.visible = vis; }
const headW = c => { c.head.updateWorldMatrix(true, false); return V(0, 0, 0).applyMatrix4(c.head.matrixWorld); };

// ═══════════════════════ timeline (film time) ═══════════════════════
// N narrator (Sulafat) · R Rinku · B Bua · F Fufa ji (groom's side) · U Uncle · P Papa
export const SUBS = [
  { t0: 0.15, t1: 2.3, text: 'हर फ़ोटो में ये आदमी है…', who: 'N', vo: 'n1', vt: 0.15, d: 2.15 },
  { t0: 2.35, t1: 3.4, text: '…पर ये है कौन?', who: 'R', vo: 'r1', vt: 2.35, d: 0.95 },
  { t0: 5.0, t1: 10.7, text: 'हल्दी में, मेहंदी में, जयमाला में… और नाम किसी को नहीं पता।', scr: 'हल्दी में, मेहंदी में, जयमाला में…|नाम किसी को नहीं पता।', who: 'N', vo: 'n2', vt: 5.0, d: 5.67 },
  { t0: 10.9, t1: 13.1, text: 'बुआ, वो शॉल वाले अंकल कौन हैं?', who: 'R', vo: 'r2', vt: 10.9, d: 2.16 },
  { t0: 13.15, t1: 14.75, text: 'लड़के वालों का होगा।', who: 'B', vo: 'b1', vt: 13.15, d: 1.55 },
  { t0: 14.9, t1: 16.5, text: 'लड़की वालों का होगा!', who: 'F', vo: 'f1', vt: 14.9, d: 1.54 },
  { t0: 22.3, t1: 24.85, text: 'ये… तीस साल पहले भी यहीं था?!', who: 'R', vo: 'r3', vt: 22.3, d: 2.48 },
  { t0: 35.7, t1: 39.5, text: 'बेटा… पनीर बहुत अच्छा बना है।', who: 'U', vo: 'u1', vt: 35.7, d: 3.74 },
  { t0: 39.8, t1: 43.7, text: 'अरे! ये तो मेरी शादी में भी खाना खा के गए थे!', scr: 'अरे! ये तो मेरी शादी में भी|खाना खा के गए थे!', who: 'P', vo: 'p1', vt: 39.8, d: 3.87 },
  { t0: 43.9, t1: 46.0, text: 'पर आप तीस साल में बदले क्यों नहीं?', who: 'R', vo: 'r4', vt: 43.9, d: 2.06 },
  { t0: 46.3, t1: 50.9, text: 'शादी का खाना, बेटा… जवान रखता है।', who: 'U', vo: 'u2', vt: 46.3, d: 4.51 },
  { t0: 51.4, t1: 56.3, text: 'कुछ मेहमान बुलाए नहीं जाते… बस आ जाते हैं।', scr: 'कुछ मेहमान बुलाए नहीं जाते…|बस आ जाते हैं।', who: 'N', vo: 'n3', vt: 51.4, d: 4.81 },
  { t0: 56.5, t1: 60.5, text: 'अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!', scr: '', who: 'N', vo: 'n4', vt: 56.5, d: 3.71 },
];
export const DUR = 60.5;
const PHD = 2.0, T_TITLE = 3.4, T_PH = 4.9, T_D = 10.8, T_E = 14.8, T_F = 16.6, T_96 = 18.2, T_Z96 = 19.2, T_STING1 = 19.8, T_C96 = 20.4, T_F3 = 22.2, T_G = 25.0, T_VANISH = 27.2, T_G2 = 27.6, T_DARK = 29.0, T_G3 = 30.0, T_G4 = 32.2, T_BEHIND = 33.8, T_STING2 = 34.4,
  T_H = 35.4, T_H2 = 39.6, T_H3 = 43.8, T_H4 = 46.1, T_WINK1 = 50.3, T_71 = 51.2, T_Z71 = 52.6, T_C71 = 53.6, T_LOOP = 54.6, END = 56.4;
const talk = (t, ids) => SUBS.some(S => ids.includes(S.vo) && t > S.vt && t < S.vt + S.d - 0.1) && BOIL.step % 3 !== 0;
const PHC = [0.05, 1.32, 1.7];   // the photographer's camera position for the stage photos
// shots: set name, camera p0→p1, look l0→l1 (or lkC: look at a character's head), fov0→fov1, flags
const SH = [
  { t: [0, T_TITLE], set: 'A', p: [PHC, PHC], lk: [[0.05, 1.3, -1.6], [0.05, 1.3, -1.6]], zoomU: [1.0, 2.8], fov: [44, 13], screen: 1 },
  { t: [T_TITLE, T_PH], set: 'B', p: [[-0.05, 1.5, 0.15], [-0.05, 1.5, 0.3]], lk: [[0.05, 1.45, 1.75], [0.05, 1.45, 1.75]], fov: [46, 44] },
  { t: [T_PH, T_PH + PHD], set: 'C1', tint: 'haldi', p: [PHC, PHC], lk: [[0.0, 1.25, -1.6], [0.0, 1.25, -1.6]], fov: [42, 38], screen: 1, circ: 1 },
  { t: [T_PH + PHD, T_PH + 2 * PHD], set: 'C2', tint: 'mehndi', p: [PHC, PHC], lk: [[0.0, 1.25, -1.6], [0.0, 1.25, -1.6]], fov: [42, 38], screen: 1, circ: 1 },
  { t: [T_PH + 2 * PHD, T_D], set: 'C3', p: [PHC, PHC], lk: [[0.0, 1.35, -1.6], [0.0, 1.35, -1.6]], fov: [42, 38], screen: 1, circ: 1 },
  { t: [T_D, T_E], set: 'D', p: [[-2.85, 1.45, 4.4], [-2.85, 1.42, 4.15]], lk: [[-2.85, 1.35, 2.0], [-2.85, 1.35, 2.0]], fov: [44, 42] },
  { t: [T_E, T_F], set: 'E', p: [[2.25, 1.55, 2.35], [2.25, 1.55, 2.2]], lk: [[2.2, 1.45, 1.0], [2.2, 1.48, 1.0]], fov: [42, 40] },
  { t: [T_F, T_96], set: 'F1', p: [[-4.3, 1.65, 2.1], [-4.32, 1.6, 1.85]], lk: [[-4.4, 1.3, 0.3], [-4.4, 1.25, 0.3]], fov: [44, 42] },
  { t: [T_96, T_F3], set: 'F2', sepia: 1, photo: '96', p: [PHC, PHC], lk: [[0.2, 1.35, -1.7], [0.2, 1.35, -1.7]], zoomU: [0.0, 1.0, T_Z96, T_Z96 + 1.4], fov: [40, 18], circ: 1 },
  { t: [T_F3, T_G], set: 'F3', p: [[-4.38, 1.64, 1.25], [-4.38, 1.64, 1.1]], lkC: 'rinku', fov: [42, 36] },
  { t: [T_G, T_G2], set: 'G1', p: [[1.9, 1.75, 0.0], [1.95, 1.75, 2.2]], lk: [[2.2, 1.3, 4.6], [2.8, 1.3, 5.8]], fov: [48, 48] },
  { t: [T_G2, T_G3], set: 'G2', track: 1, fov: [44, 42] },
  { t: [T_G3, T_G4], set: 'G3', p: [[1.75, 1.05, 3.2], [1.85, 1.0, 3.5]], lk: [[2.4, 0.7, 5.0], [2.4, 0.7, 5.0]], fov: [42, 38], dark: 1 },
  { t: [T_G4, T_H], set: 'G4', p: [[1.6, 1.64, 5.05], [1.62, 1.64, 4.85]], lk: [[1.64, 1.52, 3.75], [1.64, 1.52, 3.75]], fov: [46, 42], dark: 1 },
  { t: [T_H, T_H2], set: 'H1', p: [[2.05, 1.62, 4.7], [2.0, 1.62, 4.6]], lkC: 'uncle', fov: [38, 34] },
  { t: [T_H2, T_H3], set: 'H2', p: [[3.1, 1.55, 5.5], [3.0, 1.55, 5.35]], lk: [[1.15, 1.35, 3.65], [1.15, 1.35, 3.65]], fov: [44, 42] },
  { t: [T_H3, T_H4], set: 'H3', hideU: 1, p: [[1.42, 1.6, 3.15], [1.44, 1.6, 3.25]], lkC: 'rinku', fov: [42, 38] },
  { t: [T_H4, T_71], set: 'H4', hideR: 1, p: [[1.5, 1.62, 4.25], [1.5, 1.62, 4.12]], lkC: 'uncle', fov: [38, 34] },
  { t: [T_71, T_LOOP], set: 'I1', sepia: 2, photo: '71', p: [PHC, PHC], lk: [[0.2, 1.35, -1.7], [0.2, 1.35, -1.7]], zoomU: [0.0, 1.0, T_Z71, T_Z71 + 1.2], fov: [40, 20], circ: 1 },
  { t: [T_LOOP, 99], set: 'A', p: [PHC, PHC], lk: [[0.05, 1.3, -1.6], [0.05, 1.3, -1.6]], zoomU: [2.8, 2.8], fov: [13, 13], screen: 1, loop: 1 },
];
const shotAt = t => SH.find(s => t >= s.t[0] && t < s.t[1]) || SH[SH.length - 1];

// ——— layers + drawing helpers ———
`DRAW`

// ——— pose the world for each shot ———
const ALL = ['rinku', 'uncle', 'papa', 'bunty', 'groom', 'fufa', 'ypapa', 'dada', 'bua', 'pooja', 'ymummy', 'dadi'];
const UNCLE_A = [0.62, -2.25];   // Uncle's place behind the group in the main photo
function poseWorld(t, S) {
  for (const k of ALL) C[k].g.visible = false;
  SHAWL.visible = false; ALBUM.visible = false; THALI.visible = true;
  const set = S.set, R0 = C.rinku, U = C.uncle;
  const stand = (k, x, z, yaw, mode = 'stand') => { put(C[k], x, z, yaw); if (C[k].legs) poseP(C[k], mode, t); };
  if (set === 'A') {   // the group photo on the stage; Uncle half hidden behind, thali in hand
    stand('pooja', -0.22, -1.6, 0); stand('groom', 0.25, -1.6, 0); stand('bua', -0.78, -1.5, 0.15); stand('papa', 0.85, -1.5, -0.12, 'stand');
    stand('rinku', -1.3, -1.35, 0.2, 'hips'); stand('uncle', ...UNCLE_A, -0.05, 'thali');
  }
  if (set === 'B') { stand('bunty', 0.3, 1.65, Math.PI, 'camera'); stand('rinku', -0.15, 1.8, Math.PI - 0.15); C.bunty.cam3.position.set(0.06, 1.6, 0.21); R0.head.rotation.set(0.25, 0.3, 0, 'YXZ'); }
  else R0.head.rotation.set(0, 0, 0);
  if (set === 'C1') { stand('pooja', -0.1, -1.6, 0); stand('bua', -0.7, -1.45, 0.2); stand('rinku', 0.55, -1.4, -0.2, 'hips'); stand('uncle', -0.42, -2.3, 0.05, 'thali'); }
  if (set === 'C2') { stand('pooja', 0.1, -1.6, 0); stand('bua', 0.7, -1.5, -0.2); stand('papa', -0.65, -1.5, 0.2); stand('uncle', 0.42, -2.3, -0.05, 'thali'); }
  if (set === 'C3') { stand('pooja', -0.3, -1.6, 0.5); stand('groom', 0.3, -1.6, -0.5); stand('uncle', 0.02, -2.35, 0, 'thali'); }
  if (set === 'D') { stand('bua', -3.15, 2.0, Math.PI / 2 - 0.45); stand('rinku', -2.55, 2.0, -Math.PI / 2 + 0.35, 'point'); }
  if (set === 'E') { stand('fufa', 2.2, 1.0, 0.15, 'shrug'); stand('groom', 2.95, 0.6, -0.4); }
  if (set === 'F1' || set === 'F3') { stand('rinku', -4.4, 0.3, 0, set === 'F1' ? 'hold' : 'hold'); ALBUM.visible = true; }
  if (set === 'F2') { stand('ymummy', -0.22, -1.6, 0); stand('ypapa', 0.25, -1.6, 0); stand('uncle', 0.78, -2.2, -0.1, 'thali'); }
  if (set === 'I1') { stand('dadi', -0.22, -1.6, 0); stand('dada', 0.25, -1.6, 0); stand('uncle', 0.75, -2.2, -0.1, 'thali'); }
  if (set === 'G1' || set === 'G2') {   // Rinku follows him: x 1.5, z 0.8 → 4.0; Uncle walks away to the buffet and vanishes in a flicker
    const u = pr(t, T_G, T_G3), z = lerp(0.8, 4.0, u); stand('rinku', 1.5, z, 0, 'walk');
    if (t < T_VANISH) { const v = pr(t, T_G - 0.4, T_VANISH); stand('uncle', lerp(2.0, 3.3, v), lerp(4.5, 5.55, v), 0.9, 'walk'); }
  }
  if (set === 'G3') SHAWL.visible = true;
  if (set === 'G4') { stand('rinku', 1.5, 4.0, 0, 'scared'); SHAWL.visible = true; if (t > T_BEHIND) { stand('uncle', 1.84, 3.4, -0.15, 'thali'); } R0.head.rotation.set(0, t > T_STING2 ? 0.55 * eio(pr(t, T_STING2, T_STING2 + 0.4)) : 0, 0, 'YXZ'); }
  if (set === 'H1' || set === 'H2' || set === 'H3' || set === 'H4') {
    stand('rinku', 1.5, 4.0, Math.PI, set === 'H3' ? 'stand' : 'stand'); stand('uncle', 1.42, 3.32, 0.05, set === 'H4' && t > T_H4 + 0.3 ? 'give' : 'thali');
    if (set === 'H2') stand('papa', lerp(0.2, 0.62, eio(pr(t, T_H2, T_H2 + 0.8))), 3.7, Math.PI / 2, t < T_H2 + 0.8 ? 'walk' : 'laugh');
    if (S.hideU) U.g.visible = false; if (S.hideR) R0.g.visible = false;
    THALI.visible = !(set === 'H4' && t > T_H4 + 0.3);
  }
  if (set === 'B') { /* nothing else */ }
}
// faces per character and moment
function faces(t, S) {
  const set = S.set, F = {};
  F.rinku = { exp: { eyes: 'open', brows: 'angry', mouth: talk(t, ['r1', 'r2', 'r3', 'r4']) ? 'open' : 'knowing' }, look: [0, 0] };
  if (set === 'B') F.rinku = { exp: { eyes: 'pop', brows: 'up', mouth: talk(t, ['r1']) ? 'open' : 'o' }, look: [0, 0.5] };
  if (set === 'F1') F.rinku = { exp: { eyes: 'open', brows: 'flat', mouth: 'small' }, look: [0, 0.8] };
  if (set === 'F3') F.rinku = { exp: { eyes: 'pop', brows: 'up', mouth: talk(t, ['r3']) ? 'yell' : 'o' }, look: [0, 0], sweat: 1 };
  if (set === 'G1' || set === 'G2') F.rinku = { exp: { eyes: 'open', brows: 'angry', mouth: 'flat' }, look: [0.3, 0] };
  if (set === 'G4') F.rinku = t < T_STING2 ? { exp: { eyes: 'open', brows: 'worried', mouth: 'wavy' }, look: [0, 0.3], sweat: 1 } : { exp: { eyes: 'pop', brows: 'up', mouth: 'yell' }, look: [0.6, 0], sweat: 1 };
  if (set === 'H1' || set === 'H2') F.rinku = { exp: { eyes: 'pop', brows: 'up', mouth: 'o' }, look: [0, 0] };
  if (set === 'H3') F.rinku = { exp: { eyes: 'open', brows: 'worried', mouth: talk(t, ['r4']) ? 'open' : 'small' }, look: [0, 0] };
  F.uncle = { exp: { eyes: 'half', brows: 'calm', mouth: talk(t, ['u1', 'u2']) ? 'open' : 'knowing' }, look: [0, 0] };
  if (S.screen || S.photo || set.startsWith('C')) F.uncle = { exp: { eyes: 'open', brows: 'flat', mouth: 'flat' }, look: [0, 0] };
  if (set === 'G4') F.uncle = { exp: { eyes: 'half', brows: 'flat', mouth: 'flat' }, look: [0, 0] };
  if (set === 'H1') F.uncle.exp.eyes = t > T_H + 2.6 ? 'happy' : 'half';
  if (set === 'H4' && t > T_WINK1) F.uncle = { exp: { eyes: 'half', brows: 'up', mouth: 'grin' }, wink: 1 };
  if (S.loop && t > T_LOOP + 0.6) F.uncle = { exp: { eyes: 'half', brows: 'up', mouth: 'grin' }, wink: 1 };
  F.papa = { exp: { eyes: 'happy', brows: 'flat', mouth: 'smile' } };
  if (set === 'H2') F.papa = { exp: { eyes: talk(t, ['p1']) ? 'open' : 'happy', brows: 'up', mouth: talk(t, ['p1']) ? 'yell' : 'grin' } };
  F.bua = { exp: { eyes: 'half', brows: 'up', mouth: talk(t, ['b1']) ? 'open' : 'knowing' }, look: [0.5, 0] };
  if (S.screen || set.startsWith('C')) F.bua = { exp: { eyes: 'happy', brows: 'flat', mouth: 'smile' } };
  F.bunty = { exp: { eyes: 'happy', brows: 'up', mouth: 'grin' } };
  F.pooja = { exp: { eyes: 'calm', brows: 'calm', mouth: 'smile' }, blush: 1 };
  F.groom = { exp: { eyes: 'happy', brows: 'flat', mouth: 'grin' } };
  F.fufa = { exp: { eyes: 'open', brows: 'up', mouth: talk(t, ['f1']) ? 'yell' : 'o' } };
  F.ypapa = { exp: { eyes: 'happy', brows: 'flat', mouth: 'grin' } }; F.ymummy = { exp: { eyes: 'calm', brows: 'calm', mouth: 'smile' }, blush: 1 };
  F.dada = { exp: { eyes: 'open', brows: 'flat', mouth: 'smile' } }; F.dadi = { exp: { eyes: 'calm', brows: 'calm', mouth: 'smile' } };
  return F;
}
const LOOKS = {
  rinku: { skin: '#d9a27f', iris: '#3a2414', brow: '#1b1412' },
  uncle: { skin: '#c48a66', iris: '#2a1c14', brow: '#e2ded6', old: 1, glasses: 1, mooch: '#f4f1ea' },
  papa: { skin: '#cf9a76', iris: '#2a1c14', brow: '#4a4540', mooch: '#3a3430' },
  ypapa: { skin: '#cf9a76', iris: '#2a1c14', brow: '#2a2320', mooch: '#2a2320' },
  bua: { skin: '#d39c78', fem: 1, iris: '#2a1c14', brow: '#211816', bindi: 1 },
  bunty: { skin: '#c98d68', iris: '#2a1c14', brow: '#17110f' },
  pooja: { skin: '#dcaa86', fem: 1, iris: '#2a1c14', brow: '#1a1210', bindi: 1, tikka: 1 },
  ymummy: { skin: '#dcaa86', fem: 1, iris: '#2a1c14', brow: '#1a1210', bindi: 1, tikka: 1 },
  dadi: { skin: '#dcaa86', fem: 1, iris: '#2a1c14', brow: '#1a1210', bindi: 1 },
  groom: { skin: '#d6a07c', iris: '#2a1c14', brow: '#1a1210' },
  dada: { skin: '#d6a07c', iris: '#2a1c14', brow: '#1a1210', mooch: '#1a1210' },
  fufa: { skin: '#c48a66', iris: '#2a1c14', brow: '#1a1210', mooch: '#1a1210' },
};
const HEADN = { rinku: 'rinku', uncle: 'uncle', papa: 'papa', ypapa: 'papa', bua: 'bua', bunty: 'bunty', pooja: 'pooja', ymummy: 'pooja', dadi: 'pooja', groom: 'groom', dada: 'groom', fufa: 'fufa' };
const FT = group();

// ——— 2D overlays ———
function circleAt(c, t0, t) {   // the red marker circle drawn round a head
  if (!shown(c.head) || t < t0) return;
  const a = proj(headW(c)), b = proj(headW(c).add(V(0.24, 0, 0))), r = clamp(Math.hypot(b[0] - a[0], b[1] - a[1]), 40, 330);
  const u = clamp((t - t0) / 0.4), pts = [];
  for (let i = 0; i <= 40 * u; i++) { const q = -1.9 + i / 40 * Math.PI * 2.15; pts.push([a[0] + Math.cos(q) * r * (1 + 0.04 * Math.sin(i)), a[1] + Math.sin(q) * r * 1.12]); }
  if (pts.length > 1) line(SUBT, pts, { w: 11, col: '#e8231f' });
}
function cameraScreen(t, S) {   // the photographer's DSLR screen around the picture
  const g = SUBT.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  g.fillStyle = '#121216'; g.beginPath(); g.rect(0, 0, W, H); g.rect(70, 300, W - 140, H - 640); g.fill('evenodd');
  g.strokeStyle = '#f2f2f2'; g.lineWidth = 6;
  for (const [x, y, sx, sy] of [[110, 340, 1, 1], [W - 110, 340, -1, 1], [110, H - 380, 1, -1], [W - 110, H - 380, -1, -1]]) { g.beginPath(); g.moveTo(x, y + sy * 60); g.lineTo(x, y); g.lineTo(x + sx * 60, y); g.stroke(); }
  g.restore();
  digits(SUBT, 'ISO 800   1/60   F2.8', 540, 260, 40, '#e9e9e9');
  if (t < END) digits(SUBT, `IMG_${2187 + ['A', 'C1', 'C2', 'C3'].indexOf(S.set)}`, 540, H - 290, 40, '#ffd36a');
  box(W - 150, 255, 46, 22, '#e9e9e9'); box(W - 150, 255, 38, 15, '#3fbf5a');
}
function photoFrame(t, S) {   // an old album page round the sepia photo
  const g = SUBT.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  g.fillStyle = '#e9dcc0'; g.beginPath(); g.rect(0, 0, W, H); g.rect(90, 360, W - 180, 1080); g.fill('evenodd');
  g.fillStyle = '#2b2018';
  for (const [x, y, sx, sy] of [[90, 360, 1, 1], [W - 90, 360, -1, 1], [90, 1440, 1, -1], [W - 90, 1440, -1, -1]]) { g.beginPath(); g.moveTo(x - sx * 14, y - sy * 14); g.lineTo(x + sx * 110, y - sy * 14); g.lineTo(x - sx * 14, y + sy * 110); g.fill(); }
  g.globalAlpha = 0.22; for (let i = 0; i < 260; i++) { g.fillStyle = i % 2 ? '#fff' : '#3a2a1a'; g.fillRect(90 + hash(i * 7 + 1) * (W - 180), 360 + hash(i * 13 + 2) * 1080, 2 + hash(i) * 3, 2 + hash(i + 9) * 3); }
  g.restore();
  const cap = S.photo === '96' ? 'पापा की शादी · 1996' : 'दादी की शादी · 1971';
  wtext(SUBT, cap, 540, 300, { size: 70, col: '#23356e', rot: -0.03, reveal: pr(t, S.t[0] + 0.2, S.t[0] + 0.9) });
}
function nameBoard() {   // "पूजा ❤ करण" in gold on the flower wall
  const a = proj(V(0, 2.42, -2.8)), b = proj(V(0, 2.62, -2.8)); const h = Math.abs(b[1] - a[1]);
  if (h < 10) return;
  box(a[0], a[1] - h * 0.1, h * 2.6, h * 0.62, 'rgba(110,22,40,0.92)', FACE.l);
  wtext(FACE.l, 'पूजा ❤ करण', a[0], a[1] + h * 0.22, { size: h * 0.9, col: '#ffd36a' });
}
function title(t) {
  if (t < T_TITLE || t > T_PH - 0.05) return;
  const u = back1(pr(t, T_TITLE, T_TITLE + 0.3)); box(540, 820, 470 * u + 1, 150 * u + 1, 'rgba(110,22,40,0.95)');
  wtext(SUBT, 'शादी का', 540, 790, { size: 80 * u + 1, col: '#ffd36a' });
  wtext(SUBT, 'अनजान मेहमान', 540, 905, { size: 110 * u + 1, col: K.white });
}
function chips(t, S) {
  const L = { C1: 'हल्दी', C2: 'मेहंदी', C3: 'जयमाला', F2: '30 साल पहले…', I1: '55 साल पहले…' }[S.set];
  if (L) tag(540, 410, L, '#ffd36a', 62, 'rgba(20,19,26,0.9)');
  if (S.set === 'A' && !S.loop && t > 2.0) tag(540, 410, 'कौन है ये?', '#ff6a5a', 62, 'rgba(20,19,26,0.9)');
}
function envelope(t) {   // ₹101 shagun lifafa
  if (t < T_H4 + 0.4 || t > T_71) return;
  const u = back1(pr(t, T_H4 + 0.4, T_H4 + 0.75)) * 0.8, g = SUBT.g; g.save(); g.translate(540, 1330); g.rotate(-0.08); g.scale(u, u);
  g.fillStyle = '#d8232f'; g.strokeStyle = K.ink; g.lineWidth = 6; g.beginPath(); g.rect(-230, -130, 460, 260); g.fill(); g.stroke();
  g.fillStyle = '#b81c27'; g.beginPath(); g.moveTo(-230, -130); g.lineTo(0, 10); g.lineTo(230, -130); g.closePath(); g.fill(); g.stroke();
  g.restore();
  wtext(SUBT, 'शगुन ₹101', 540, 1395, { size: 72 * u + 1, col: '#ffd36a', rot: -0.08, outline: 8 });
}
function endCard(t) {
  if (t < END) return;
  const g = SUBT.g; g.save(); g.fillStyle = 'rgba(14,8,12,0.93)'; g.fillRect(0, 1180, W, 740); g.restore();
  wtext(SUBT, 'तुम्हारी शादी में भी आया था? 👀', 540, 1290, { size: 62, col: '#f6e7c9', reveal: pr(t, END + 0.05, END + 0.45) });
  wtext(SUBT, 'उस दोस्त को भेजो जो हर शादी में पहुँच जाता है 😂', 540, 1385, { size: 46, col: '#ffd36a', reveal: pr(t, END + 0.45, END + 0.85) });
  const u = back1(pr(t, END + 0.9, END + 1.2)); box(540, 1520, 340 * u + 1, 56 * u + 1, 'rgba(160,30,40,0.97)');
  wtext(SUBT, 'अगला पन्ना कल', 540, 1544, { size: 64 * u + 1, col: K.white });
  wtext(SUBT, 'Subscribe & Follow करो · @pannapalatkahani', 540, 1650, { size: 44, col: '#ffd36a', reveal: pr(t, END + 1.3, END + 1.8) });
}

let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const S = shotAt(t); SEPIA = S.sepia || 0;
  poseWorld(t, S);
  scene.updateMatrixWorld(true);
  const e = eio(clamp((t - S.t[0]) / (S.t[1] - S.t[0])));
  let pos, look, fov = lerp(S.fov[0], S.fov[1], e);
  if (S.track) { const h = headW(C.rinku); pos = [h.x + 0.05, 1.68, h.z + 1.25]; look = [h.x, h.y - 0.05, h.z]; }
  else { pos = S.p[0].map((v, i) => lerp(v, S.p[1][i], e)); look = S.lkC ? headW(C[S.lkC]).toArray().map((v, i) => v + (i === 1 ? -0.04 : 0)) : S.lk[0].map((v, i) => lerp(v, S.lk[1][i], e)); }
  if (S.zoomU) {   // zoom from the group to Uncle's face
    const z = S.zoomU.length > 2 ? eio(pr(t, S.zoomU[2], S.zoomU[3])) : S.loop ? 1 : eio(pr(t, 0.6, 2.2));
    const hu = headW(C.uncle).toArray(); look = look.map((v, i) => lerp(v, hu[i], z)); fov = lerp(S.fov[0], S.fov[1], z);
  }
  const shk = (t0, d, a) => t > t0 && t < t0 + d ? a * (1 - pr(t, t0, t0 + d)) : 0, sa = shk(T_STING1, 0.5, 0.02) + shk(T_STING2, 0.6, 0.03);
  pos = [pos[0] + sa * Math.sin(t * 61), pos[1] + sa * Math.cos(t * 53), pos[2]];
  cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(...pos); cam.lookAt(V(...look));
  scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  // darkness: the generator dies (G2 from T_DARK, G3, G4), flickering back; lights fully back at T_H
  const dark = (S.dark || (S.set === 'G2' && t > T_DARK)) ? (hash(Math.floor(t * 9)) > 0.82 ? 0.22 : S.set === 'G3' ? 0.55 : 0.66) : 0;
  const blink = t > T_VANISH - 0.1 && t < T_VANISH + 0.15;
  drawRegions(Sh); if (!dark) glows(Sh, 1);
  const Fc = faces(t, S);
  for (const k of ALL) {   // each face masked to its OWN head (so a face behind another head never shows through it)
    if (!shown(C[k].head)) continue;
    clearGroup(FT); faceOn(FT, C[k], { ...LOOKS[k], ...Fc[k], exp: Fc[k].exp, t }, 300 + 40 * ALL.indexOf(k)); maskTo(FT, Sh, [HEADN[k]]);
    for (const L of ['k', 'f', 'l']) { const g = FACE[L].g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(FT[L].c, 0, 0); g.restore(); }
  }
  if (S.sepia) for (const L of [FACE.f, FACE.l]) { const g = L.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(150,100,50,0.4)'; g.fillRect(0, 0, W, H); g.restore(); }
  if (['A', 'C1', 'C2', 'C3', 'F2', 'I1'].includes(S.set) && !S.sepia) nameBoard();
  { const g = FX.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    if (S.tint === 'haldi') { g.fillStyle = 'rgba(255,205,40,0.2)'; g.fillRect(0, 0, W, H); }
    if (S.tint === 'mehndi') { g.fillStyle = 'rgba(60,150,70,0.16)'; g.fillRect(0, 0, W, H); }
    if (S.sepia) { g.fillStyle = S.sepia > 1 ? 'rgba(70,45,20,0.28)' : 'rgba(70,40,10,0.18)'; g.fillRect(0, 0, W, H); }
    if (dark) { g.fillStyle = `rgba(4,6,18,${dark})`; g.fillRect(0, 0, W, H); }
    if (blink) { g.fillStyle = 'rgba(4,6,18,0.85)'; g.fillRect(0, 0, W, H); }
    if (S.set === 'G3') { const h = proj(V(2.4, 0.75, 5.0)); const gr = g.createRadialGradient(h[0], h[1], 0, h[0], h[1], 420); gr.addColorStop(0, 'rgba(200,215,255,0.32)'); gr.addColorStop(1, 'rgba(200,215,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H); }
    if (S.set === 'G4' && t > T_BEHIND) {   // a cold light on Uncle's face behind him
      const h = proj(headW(C.uncle)); const gr = g.createRadialGradient(h[0], h[1], 0, h[0], h[1], 260); gr.addColorStop(0, 'rgba(190,210,255,0.28)'); gr.addColorStop(1, 'rgba(190,210,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H); }
    const fl = (t0, d, a0, col = '255,255,255') => { if (t > t0 && t < t0 + d) { g.fillStyle = `rgba(${col},${a0 * (1 - pr(t, t0, t0 + d))})`; g.fillRect(0, 0, W, H); } };
    fl(T_STING1, 0.3, 0.5); fl(T_STING2, 0.35, 0.6); fl(T_H, 0.4, 0.5, '255,240,200'); fl(T_96, 0.3, 0.6, '255,235,200'); fl(T_71, 0.3, 0.6, '255,235,200');
    for (const s of SH) if (s.screen && Math.abs(t - s.t[0]) < 0.12 && s.t[0] > 0) fl(s.t[0], 0.12, 0.9);   // shutter flash between photos
    if (t >= END) { g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(0, 0, W, H); }
    g.restore(); }
  if (S.circ) circleAt(C.uncle, S.set === 'F2' ? T_C96 : S.set === 'I1' ? T_C71 : S.t[0] + 0.5, t);
  if (S.set === 'A' && !S.loop) circleAt(C.uncle, 1.4, t);
  if (S.screen) cameraScreen(t, S);
  if (S.photo) photoFrame(t, S);
  if (!NOSUBS) { subTo(t); title(t); chips(t, S); }
  envelope(t);
  endCard(t);
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: S.sepia ? 0.6 : dark ? 0.7 : 0.38, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }

// ——— events (for the mix) ———
export const EV = [];
const ev = (t, type, o = {}) => EV.push({ t: +t.toFixed(3), type, ...o });
SUBS.forEach(S => { if (S.vo) ev(S.vt, 'voice', { id: S.vo, who: S.who }); });
ev(0, 'crowd', { dur: T_DARK }); ev(0, 'dhol', { dur: T_DARK }); ev(1.4, 'marker'); ev(T_TITLE, 'whoosh');
for (const t of [T_PH, T_PH + PHD, T_PH + 2 * PHD]) ev(t, 'shutter');
ev(T_F + 0.3, 'paper'); ev(T_96, 'whoosh'); ev(T_STING1, 'stinger'); ev(T_C96, 'marker'); ev(T_G, 'heartbeat', { dur: T_H - T_G }); ev(T_VANISH, 'flicker');
ev(T_DARK, 'powerdown'); ev(T_G3, 'flicker'); ev(T_G4 + 0.6, 'flicker'); ev(T_BEHIND, 'breath'); ev(T_STING2, 'stinger');
ev(T_H, 'powerup'); ev(T_H, 'crowd', { dur: DUR - T_H }); ev(T_H + 2.4, 'shehnai'); ev(T_H4 + 0.4, 'pop'); ev(T_WINK1, 'ting'); ev(T_71, 'whoosh'); ev(T_C71, 'marker'); ev(T_LOOP + 0.6, 'ting'); ev(END, 'write', { dur: 1.6 });
[['A', 0], ['B', T_TITLE], ['C', T_PH], ['D', T_D], ['E', T_E], ['F', T_F], ['F2', T_96], ['F3', T_F3], ['G', T_G], ['G3', T_G3], ['G4', T_G4], ['H', T_H], ['H2', T_H2], ['H4', T_H4], ['I', T_71], ['L', T_LOOP], ['Z', END], ['S1', T_STING1], ['S2', T_STING2], ['DK', T_DARK], ['W', T_WINK1], ['C71', T_C71]].forEach(([id, t]) => ev(t, 'cue', { id }));
