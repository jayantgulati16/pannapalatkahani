
// ——— build the world ———
let N, scene, cam, MIR, PLAT, COACH1, COACH2, ROAD, TL = [];
let MAAS, MAAF, MAAW, RIG, BIT, TIF, TIF2, CAKE;
const MAA_Z = 1.25, SEAT_X = -CW + 0.27, Z2 = -2 * CL - 1, MAAS_Z = -13.72, RZ = -14.42, DZ = -20.5, RX = 60;
let SEPIA = 0;
const COLF = c => { if (!SEPIA) return c; const [r, g, b] = hex(c); const s = [0.393 * r + 0.769 * g + 0.189 * b, 0.349 * r + 0.686 * g + 0.168 * b, 0.272 * r + 0.534 * g + 0.131 * b].map(v => Math.min(255, v)); return '#' + [r, g, b].map((v, i) => Math.round(v * 0.25 + s[i] * 0.75 * 0.92).toString(16).padStart(2, '0')).join(''); };
const placed = (p, x, z, yaw) => { const g = G(p, x, 0, z); g.rotation.y = yaw; return g; };
function build() {
  scene = new THREE.Scene();
  MAP = R;
  add(M(new THREE.BoxGeometry(16, 7, 160), 'tunnel', 0), 0, 1.2, -20, scene).material.side = THREE.BackSide;
  for (let i = 0; i < 26; i++) for (const s of [-1, 1]) { const m = boxm(scene, 'tlight', 0, 0, 0, 0.12, 0.08, 0.6); m.userData.s = s; m.userData.i = i; TL.push(m); }
  COACH1 = coach(scene, 0); COACH2 = coach(scene, Z2);
  PLAT = platform(scene, -24.5);
  ROAD = road(G(scene, RX, 0, 0));
  MAAS = maa(placed(scene, -0.04, MAAS_Z, Math.PI), { stand: 1 });              // right in front of him (where भाग 1 ended)
  MAAF = maa(placed(scene, SEAT_X, MAA_Z, Math.PI / 2));                         // flashback: on the last metro, 5 years ago
  MAAW = maa(placed(COACH2, CW - 0.38, 1.6, Math.PI / 2), { stand: 1 });         // the end: in the window of the departing train
  RIG = personRig(scene, PAL_R); BIT = personRig(scene, PAL_B, 1);
  TIF = tiffin(scene); TIF2 = tiffin(G(scene, RX + 0.7, 0.07, -0.6)); TIF2.rotation.set(0.3, 0.6, Math.PI / 2);
  CAKE = cake(G(scene, CW + 2.62, 0.45, -20.0));
  MAP = RR; MIR = G(scene, 2 * CW + 0.08, 0, 0); MIR.scale.x = -1; coach(MIR, 0); MAP = R;
  cam = new THREE.PerspectiveCamera(52, RW / RH, 0.03, 200);
  N = makeNPR();
}

// ═══════════════════════ आख़िरी मेट्रो — भाग 2 (Ep 15): timeline (film time) ═══════════════════════
// N narrator (Sulafat) · M Amma (Gacrux) · B Bittu (Achird) · R Rohan (Enceladus)
export const SUBS = [
  { t0: 0.3, t1: 6.7, text: 'पिछले भाग में… आख़िरी मेट्रो में एक अम्मा… जो उतर नहीं सकती थीं।', scr: 'पिछले भाग में…|एक अम्मा, जो उतर नहीं सकती थीं।', who: 'N', vo: 'n1', vt: 0.3, d: 6.22 },
  { t0: 9.0, t1: 13.0, text: 'डरो मत बेटा… आज मेरे बेटे का जन्मदिन है।', scr: 'डरो मत बेटा…|आज मेरे बेटे का जन्मदिन है।', who: 'M', vo: 'm1', vt: 9.0, d: 3.83 },
  { t0: 13.3, t1: 16.8, text: 'मैं उसके लिए उसकी पसंद की खीर लाई थी।', who: 'M', vo: 'm2', vt: 13.3, d: 3.15 },
  { t0: 21.5, t1: 28.8, text: 'पाँच साल पहले… बिट्टू के जन्मदिन की रात… अम्मा इसी मेट्रो से खीर लेकर आ रही थीं।', scr: 'पाँच साल पहले… बिट्टू के जन्मदिन की रात…|अम्मा इसी मेट्रो से खीर ला रही थीं।', who: 'N', vo: 'n2', vt: 21.5, d: 7.17 },
  { t0: 29.4, t1: 35.0, text: 'स्टेशन के बाहर एक हादसा हुआ… और वो कभी बिट्टू तक पहुँच नहीं पाईं।', scr: 'स्टेशन के बाहर एक हादसा…|वो कभी बिट्टू तक पहुँच नहीं पाईं।', who: 'N', vo: 'n3', vt: 29.4, d: 5.51 },
  { t0: 35.4, t1: 42.8, text: 'हर साल वो उसी प्लेटफ़ॉर्म पर मेरा इंतज़ार करता है… ये टिफ़िन उसे दे देना बेटा।', scr: 'हर साल वो उसी प्लेटफ़ॉर्म पर मेरा इंतज़ार करता है…|ये टिफ़िन उसे दे देना बेटा।', who: 'M', vo: 'm3', vt: 35.4, d: 7.09 },
  { t0: 43.4, t1: 50.0, text: 'अगले स्टेशन पर… एक लड़का अकेला बैठा था… हाथ में एक छोटा सा केक।', scr: 'अगले स्टेशन पर… एक लड़का अकेला…|हाथ में एक छोटा सा केक।', who: 'N', vo: 'n4', vt: 43.4, d: 6.52 },
  { t0: 50.3, t1: 58.3, text: 'रोहन मुड़ा… अम्मा जा चुकी थीं। सीट पर बस वो टिफ़िन रखा था… अभी भी गरम।', scr: 'रोहन मुड़ा… अम्मा जा चुकी थीं।|सीट पर बस वो टिफ़िन… अभी भी गरम।', who: 'N', vo: 'n5', vt: 50.3, d: 7.92 },
  { t0: 62.6, t1: 68.1, text: 'ये… ये तो माँ का टिफ़िन है… इस पर मेरा नाम…', who: 'B', vo: 'b1', vt: 62.6, d: 5.39 },
  { t0: 70.6, t1: 75.6, text: 'बिल्कुल माँ के हाथ जैसी ख़ुशबू है।', who: 'B', vo: 'b2', vt: 70.6, d: 4.81 },
  { t0: 76.5, t1: 81.6, text: 'माँ… खाना खाया? कल घर आ रहा हूँ।', who: 'R', vo: 'r1', vt: 76.5, d: 4.97 },
  { t0: 82.6, t1: 88.8, text: 'कुछ लोग स्टेशन पर नहीं उतरते… वो हमारे दिल में रह जाते हैं।', scr: 'कुछ लोग स्टेशन पर नहीं उतरते…|वो हमारे दिल में रह जाते हैं।', who: 'N', vo: 'n6', vt: 82.6, d: 4.67 },
  { t0: 89.3, t1: 95.0, text: 'अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!', scr: '', who: 'N', vo: 'n7', vt: 89.3, d: 4.91 },
];
export const DUR = 95.0;
const T_MID = 18.5, T_FB = 21.2, T_CRASH = 29.0, T_NOW = 35.0, T_STA = 43.0, T_OPEN = 44.6, T_GONE = 50.0, T_OUT = 58.4, T_GIVE = 62.0, T_CHIT = 68.2, T_CLOSE = 81.0, T_DEP = 82.6, END = 89.0;
const talk = (t, ids) => SUBS.some(S => ids.includes(S.vo) && t > S.vt && t < S.vt + S.d - 0.1) && BOIL.step % 3 !== 0;
const LOOK = (a, b) => ({ lk: [a, b] });
const SH = [
  { t: [0, 6.8], set: 'S1', hideR: 1, p: [[-0.07, 1.6, -14.36], [-0.07, 1.58, -14.28]], ...LOOK([-0.04, 1.43, MAAS_Z], [-0.04, 1.44, MAAS_Z]), fov: 50 },
  { t: [6.8, 8.6], set: 'S2', hideS: 1, p: [[-0.04, 1.47, -13.8], [-0.04, 1.47, -13.86]], ...LOOK([-0.05, 1.63, RZ], [-0.05, 1.63, RZ]), fov: 40 },
  { t: [8.6, 17.0], set: 'S3', p: [[0.62, 1.78, -15.35], [0.55, 1.76, -15.15]], ...LOOK([-0.1, 1.3, MAAS_Z], [-0.08, 1.32, MAAS_Z]), fov: 46 },
  { t: [17.0, T_FB], set: 'S4', p: [[0.12, 1.32, -14.25], [0.08, 1.26, -14.18]], ...LOOK([-0.04, 0.98, -13.93], [-0.04, 0.98, -13.93]), fov: 40 },
  { t: [T_FB, T_CRASH], set: 'S5', sepia: 1, p: [[0.6, 1.1, 2.6], [0.42, 1.11, 2.3]], ...LOOK([SEAT_X + 0.16, 0.98, MAA_Z + 0.08], [SEAT_X + 0.16, 1.0, MAA_Z + 0.08]), fov: 40 },
  { t: [T_CRASH, T_NOW], set: 'S6', sepia: 1, p: [[RX + 1.2, 0.5, 0.05], [RX + 1.05, 0.4, -0.15]], ...LOOK([RX + 0.68, 0.08, -0.6], [RX + 0.68, 0.07, -0.6]), fov: 48 },
  { t: [T_NOW, 40.6], set: 'S7', hideR: 1, p: [[-0.07, 1.58, -14.3], [-0.07, 1.56, -14.2]], ...LOOK([-0.04, 1.43, MAAS_Z], [-0.04, 1.43, MAAS_Z]), fov: 48 },
  { t: [40.6, T_STA], set: 'S7b', hideS: 1, p: [[-0.04, 1.47, -13.82], [-0.04, 1.47, -13.86]], ...LOOK([-0.05, 1.62, RZ], [-0.05, 1.62, RZ]), fov: 44 },
  { t: [T_STA, 46.8], set: 'S8', p: [[-0.6, 1.45, -17.4], [-0.55, 1.43, -17.8]], ...LOOK([CW, 1.0, DZ], [CW + 1.5, 0.9, DZ]), fov: 54 },
  { t: [46.8, T_GONE], set: 'S8b', p: [[CW + 1.55, 1.12, -20.15], [CW + 1.65, 1.12, -20.2]], ...LOOK([CW + 2.6, 1.05, -20.4], [CW + 2.6, 1.07, -20.42]), fov: 42 },
  { t: [T_GONE, 53.6], set: 'S9', p: [[0.2, 1.62, -13.4], [0.18, 1.62, -13.5]], ...LOOK([-0.05, 1.6, RZ], [-0.05, 1.62, RZ]), fov: 44 },
  { t: [53.6, T_OUT], set: 'S9b', hideR: 1, p: [[0.1, 1.62, -14.3], [0.0, 1.5, -14.5]], ...LOOK([SEAT_X + 0.25, 0.62, -14.95], [SEAT_X + 0.2, 0.55, -14.95]), fov: 50 },
  { t: [T_OUT, T_GIVE], set: 'S10', p: [[CW + 1.05, 1.45, -17.2], [CW + 1.1, 1.42, -17.4]], ...LOOK([CW + 1.5, 0.95, DZ], [CW + 1.95, 0.92, DZ]), fov: 54 },
  { t: [T_GIVE, T_CHIT], set: 'S11', hideR: 1, p: [[CW + 1.5, 1.25, -19.85], [CW + 1.55, 1.24, -19.9]], ...LOOK([CW + 2.45, 0.95, -20.5], [CW + 2.47, 0.97, -20.5]), fov: 44 },
  { t: [T_CHIT, 76.0], set: 'S11c', hideR: 1, p: [[CW + 1.6, 1.2, -20.1], [CW + 1.68, 1.2, -20.15]], ...LOOK([CW + 2.58, 1.12, -20.47], [CW + 2.58, 1.14, -20.47]), fov: 38 },
  { t: [76.0, T_DEP], set: 'S12', p: [[CW + 0.7, 1.58, -19.6], [CW + 0.78, 1.58, -19.68]], ...LOOK([CW + 1.75, 1.55, DZ], [CW + 1.75, 1.56, DZ]), fov: 40 },
  { t: [T_DEP, 99], set: 'S13', p: [[CW + 3.3, 1.6, -17.3], [CW + 3.4, 1.65, -17.0]], ...LOOK([CW + 0.1, 1.3, -24.4], [CW + 0.2, 1.3, -25.4]), fov: 52 },
];
const shotAt = t => SH.find(s => t >= s.t[0] && t < s.t[1]) || SH[SH.length - 1];

// ——— layers + drawing helpers ———
`DRAW`
function clock(t, S) {
  if (t > T_STA || S.sepia) return;
  const mid = t >= T_MID, pulse = mid && t < T_MID + 2.0 && BOIL.step % 4 < 2;
  box(190, 560, 140, 52, 'rgba(10,10,16,0.95)'); digits(SUBT, mid ? '12:00 AM' : '11:59 PM', 190, 562, 50, pulse ? '#ff5a4a' : mid ? '#ffd36a' : '#7fe0ff');
}
function title(t) {
  if (t < 2.4 || t > 5.4) return;
  const u = back1(pr(t, 2.4, 2.7)); box(540, 880, 380 * u + 1, 100 * u + 1, 'rgba(8,8,14,0.95)');
  wtext(SUBT, 'आख़िरी मेट्रो', 540, 915, { size: 110 * u + 1, col: '#f6e7c9' });
  const w = back1(pr(t, 2.9, 3.2)); box(540, 1040, 120 * w + 1, 44 * w + 1, 'rgba(160,30,40,0.95)');
  wtext(SUBT, 'भाग 2', 540, 1062, { size: 58 * w + 1, col: K.white });
}
function label(t, S) {
  if (S.sepia && t < T_FB + 3.0) tag(540, 760, '5 साल पहले…', '#f3d9a8', 58, 'rgba(40,24,10,0.9)');
}
function endCard(t) {
  if (t < END) return;
  const g = SUBT.g; g.save(); g.fillStyle = 'rgba(8,8,14,0.93)'; g.fillRect(0, 1180, W, 740); g.restore();
  wtext(SUBT, 'आज किसे फ़ोन करोगे? ❤️', 540, 1290, { size: 66, col: '#f6e7c9', reveal: pr(t, END + 0.05, END + 0.45) });
  wtext(SUBT, 'उसे ये कहानी भेजो 👇', 540, 1390, { size: 60, col: '#ffd36a', reveal: pr(t, END + 0.45, END + 0.85) });
  const u = back1(pr(t, END + 0.9, END + 1.2)); box(540, 1520, 340 * u + 1, 56 * u + 1, 'rgba(160,30,40,0.97)');
  wtext(SUBT, 'अगला पन्ना कल', 540, 1544, { size: 64 * u + 1, col: K.white });
  wtext(SUBT, 'Subscribe & Follow करो · @pannapalatkahani', 540, 1650, { size: 44, col: '#ffd36a', reveal: pr(t, END + 1.3, END + 1.8) });
}
function signText() {
  PLAT.updateMatrixWorld(true);
  const [a, b] = PLAT.userData.sign.map(v => proj(v.clone().applyMatrix4(PLAT.matrixWorld))); const h = Math.abs(b[1] - a[1]);
  if (h < 8 || a[0] < -200 || a[0] > W + 200) return;
  wtext(FACE.l, 'नई बस्ती', a[0], a[1] + h * 0.3, { size: h * 0.85, col: K.white });
}
function lidText(tf) {   // "बिट्टू" scratched on the lid
  if (!shown(tf)) return;
  tf.updateWorldMatrix(true, false); const c = V(0, 0.255, 0).applyMatrix4(tf.matrixWorld), e = V(0.05, 0.255, 0).applyMatrix4(tf.matrixWorld);
  if (cam.position.y < c.y + 0.05) return;
  const a = proj(c), b = proj(e), s = Math.hypot(b[0] - a[0], b[1] - a[1]);
  if (s < 12) return;
  wtext(FACE.l, 'बिट्टू', a[0], a[1] + s * 0.25, { size: s * 0.62, col: '#5e636e' });
}
function steam(tf, t) {   // warm kheer: soft steam from the tiffin
  if (!shown(tf)) return;
  tf.updateWorldMatrix(true, false); const a = proj(V(0, 0.28, 0).applyMatrix4(tf.matrixWorld)), b = proj(V(0.068, 0.28, 0).applyMatrix4(tf.matrixWorld)), s = Math.hypot(b[0] - a[0], b[1] - a[1]) / 68;
  if (s < 0.08) return;
  for (let i = 0; i < 3; i++) { const pts = []; for (let k = 0; k <= 12; k++) { const u = k / 12; pts.push([a[0] + (i - 1) * 24 * s + 14 * s * Math.sin(t * 2.2 + u * 5 + i), a[1] - 6 * s - u * 120 * s]); } line(GLOW, pts, { w: 7 * s, col: '#ffffff', p: 0.32 }); }
}
function flameGlow(t) {
  const fl = CAKE.userData.flame; if (!shown(fl)) return;
  fl.scale.set(0.8, 1.6 + 0.25 * Math.sin(t * 23) + 0.15 * Math.sin(t * 37), 0.8);
  fl.updateWorldMatrix(true, false); const a = proj(V(0, 0, 0).applyMatrix4(fl.matrixWorld)), b = proj(V(0.05, 0, 0).applyMatrix4(fl.matrixWorld)), r = Math.hypot(b[0] - a[0], b[1] - a[1]) * 4;
  const g = GLOW.g; g.save(); const gr = g.createRadialGradient(a[0], a[1], 0, a[0], a[1], r); gr.addColorStop(0, 'rgba(255,214,120,0.55)'); gr.addColorStop(1, 'rgba(255,190,90,0)'); g.fillStyle = gr; g.fillRect(a[0] - r, a[1] - r, 2 * r, 2 * r); g.restore();
}
function headGlow(c, k) {   // Amma in the train window: a soft light around her
  if (!shown(c.head)) return;
  c.head.updateWorldMatrix(true, false); const a = proj(V(0, 0, 0).applyMatrix4(c.head.matrixWorld)), b = proj(V(0.3, 0, 0).applyMatrix4(c.head.matrixWorld)), r = Math.hypot(b[0] - a[0], b[1] - a[1]) * 1.6;
  const g = GLOW.g; g.save(); const gr = g.createRadialGradient(a[0], a[1], 0, a[0], a[1], r); gr.addColorStop(0, `rgba(255,236,190,${0.5 * k})`); gr.addColorStop(1, 'rgba(255,236,190,0)'); g.fillStyle = gr; g.fillRect(a[0] - r, a[1] - r, 2 * r, 2 * r); g.restore();
}
function chitCard(t) {   // the folded chit inside the tiffin, in Maa's hand
  if (t < T_CHIT || t > 70.6) return;
  const u = back1(pr(t, T_CHIT, T_CHIT + 0.35)), a = 1 - pr(t, 70.2, 70.6);
  const g = SUBT.g; g.save(); g.globalAlpha = a; g.fillStyle = 'rgba(0,0,0,0.45)'; g.fillRect(0, 0, W, H);
  g.translate(540, 900); g.rotate(-0.05); g.scale(u, u);
  g.fillStyle = '#fff8e6'; g.strokeStyle = K.ink; g.lineWidth = 5; g.beginPath(); g.rect(-330, -230, 660, 460); g.fill(); g.stroke();
  g.strokeStyle = '#e4d6b5'; g.lineWidth = 3; g.beginPath(); g.moveTo(-330, 0); g.lineTo(330, 0); g.stroke();
  g.restore();
  for (const [txt, y, sz] of [['जन्मदिन मुबारक', 840, 72], ['मेरे बिट्टू ❤️', 940, 72], ['— माँ', 1050, 60]]) wtext(SUBT, txt, 540, y, { size: sz * u, col: '#2a3a8a', p: a, rot: -0.05 });
}

// ——— pose the world for time t ———
function rigPose(t) {   // Rohan: where, facing, mode
  if (t < T_STA) return { x: -0.05, z: RZ, yaw: 0, mode: t < 12 ? 'scared' : 'stand' };
  if (t < T_GONE + 2) { const y = t < T_GONE + 1.0 ? 2.9 : lerp(2.9, 0, eio(pr(t, T_GONE + 1.0, T_GONE + 2.0))); return { x: -0.05, z: RZ, yaw: t < 44.2 ? lerp(0, 2.9, eio(pr(t, 43.2, 44.2))) : y, mode: 'stand' }; }
  if (t < T_OUT) return { x: -0.05, z: RZ, yaw: 0, mode: 'stand' };
  if (t < T_GIVE) { const u = pr(t, T_OUT, 60.6); return { x: lerp(CW - 0.5, CW + 1.75, u), z: DZ, yaw: Math.PI / 2, mode: u < 1 ? 'walkhold' : 'hold' }; }
  if (t < 76.0) return { x: CW + 1.75, z: DZ, yaw: Math.PI / 2, mode: 'stand' };
  if (t < T_DEP) return { x: CW + 1.75, z: DZ, yaw: -0.86 + Math.PI * 0, mode: 'phone' };
  return { x: CW + 1.55, z: DZ + 1.0, yaw: -Math.PI / 2 + 0.3, mode: 'stand' };   // steps aside and watches the train leave
}
function poseWorld(t, S) {
  const plat = t >= T_STA && !S.sepia, sta = plat || S.set === 'S8';
  PLAT.visible = plat; MIR.visible = !plat && !S.sepia; ROAD.visible = S.set === 'S6';
  for (const m of TL) { const L = 156; let z = ((m.userData.i * 6 + t * 9) % L + L) % L - 110; m.position.set(m.userData.s * 7.6, 1.6, z); m.visible = !plat; }
  // doors of coach 2 (right side) at the station; the train leaves at the end
  const open = t < T_OPEN ? 0 : t < T_OPEN + 0.9 ? eio(pr(t, T_OPEN, T_OPEN + 0.9)) : t < T_CLOSE ? 1 : 1 - eio(pr(t, T_CLOSE, T_CLOSE + 0.9));
  for (const d of COACH2.userData.doors) if (d.s > 0) for (const L of d.leaves) { L.position.z = L.userData.h * 0.62 * open; L.position.x = d.s * 0.08 * Math.min(1, open * 5); }
  const dz = t > T_DEP + 0.8 ? -0.75 * Math.pow(t - T_DEP - 0.8, 2) : 0;
  COACH1.position.z = dz; COACH2.position.z = Z2 + dz;
  // Rohan
  const r = rigPose(t); RIG.root.position.set(r.x, 0, r.z); RIG.root.rotation.y = r.yaw; poseRig(RIG, r.mode, t);
  RIG.g.visible = !S.hideR && !S.sepia;
  // Bittu on his bench (facing the train)
  BIT.root.position.set(CW + 2.62, 0, -20.5); BIT.root.rotation.y = -Math.PI / 2; poseRig(BIT, t >= T_GIVE ? 'sithold' : 'sit', t);
  BIT.head.rotation.set(t < T_GIVE ? 0.28 : 0.2, 0, 0, 'YXZ'); BIT.g.visible = plat; CAKE.visible = plat;
  // Amma
  MAAS.g.visible = t < T_GONE && !S.hideS && !S.sepia; MAAS.head.rotation.set(-0.12, 0, 0, 'YXZ');
  MAAF.g.visible = S.set === 'S5'; MAAF.head.rotation.set(0.1, 0, 0, 'YXZ');
  MAAW.g.visible = S.set === 'S13'; MAAW.head.rotation.set(0, 0, 0, 'YXZ');
  // the tiffin: Amma's (part of her model) until she is gone; then this one: on the seat → Rohan's hands → Bittu's hands
  TIF.visible = t >= T_GONE && !S.sepia; TIF.rotation.set(0, 0, 0);
  if (t < T_OUT) TIF.position.set(SEAT_X + 0.05, 0.46, -14.95);
  else if (t < T_GIVE) { RIG.root.updateMatrixWorld(true); TIF.position.copy(V(0, 1.02, 0.42).applyMatrix4(RIG.root.matrixWorld)); }
  else { BIT.root.updateMatrixWorld(true); TIF.position.copy(V(0, 0.62, 0.4).applyMatrix4(BIT.root.matrixWorld)); }
}
function exps(t, S) {
  const R = { exp: { eyes: 'pop', brows: 'worried', mouth: 'wavy' }, look: [0, 0], sweat: 1 };
  if (t > 12) R.exp = { eyes: 'open', brows: 'worried', mouth: 'small' }, R.sweat = 0;
  if (S.set === 'S7b') R.exp = { eyes: 'sad', brows: 'sad', mouth: 'sad' };
  if (S.set === 'S9') R.exp = t < T_GONE + 1.6 ? { eyes: 'open', brows: 'flat', mouth: 'small' } : { eyes: 'pop', brows: 'up', mouth: 'o' };
  if (t >= T_OUT) R.exp = { eyes: 'open', brows: 'sad', mouth: 'small' };
  if (S.set === 'S12') R.exp = { eyes: 'teary', brows: 'sad', mouth: talk(t, ['r1']) ? 'open' : 'smile' };
  if (S.set === 'S13') R.exp = { eyes: 'calm', brows: 'sad', mouth: 'smile' };
  const Mx = { exp: { eyes: 'open', brows: 'sad', mouth: talk(t, ['m1', 'm2', 'm3']) ? 'open' : 'flat' }, look: [0, 0] };
  if (S.set === 'S3' || S.set === 'S4') Mx.exp.eyes = 'calm';
  if (S.set === 'S7') Mx.exp.eyes = 'teary';
  if (S.set === 'S5') Mx.exp = { eyes: 'happy', brows: 'flat', mouth: 'smile' };
  if (S.set === 'S13') Mx.exp = { eyes: 'happy', brows: 'flat', mouth: 'smile' };
  const B = { exp: { eyes: 'sad', brows: 'sad', mouth: 'sad' }, look: [0, 0.6] };
  if (t >= T_GIVE) B.exp = { eyes: 'pop', brows: 'up', mouth: talk(t, ['b1']) ? 'open' : 'o' }, B.look = [0, 0.5];
  if (t >= T_CHIT) B.exp = { eyes: 'squeeze', brows: 'sad', mouth: talk(t, ['b2']) ? 'open' : 'cry' }, B.tears = 1;
  if (t >= 75.0) B.exp = { eyes: 'happy', brows: 'sad', mouth: 'grin' }, B.tears = 1;
  return { R, M: Mx, B };
}

let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const S = shotAt(t); SEPIA = S.sepia ? 1 : 0;
  poseWorld(t, S);
  const e = eio(clamp((t - S.t[0]) / (S.t[1] - S.t[0])));
  let pos = S.p[0].map((v, i) => lerp(v, S.p[1][i], e)), look = S.lk[0].map((v, i) => lerp(v, S.lk[1][i], e));
  const shk = (t0, d, a) => t > t0 && t < t0 + d ? a * (1 - pr(t, t0, t0 + d)) : 0, sa = shk(T_CRASH, 0.6, 0.03);
  pos = [pos[0] + sa * Math.sin(t * 61), pos[1] + sa * Math.cos(t * 53), pos[2]];
  cam.fov = S.fov; cam.updateProjectionMatrix(); cam.position.set(...pos); cam.lookAt(V(...look));
  scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  drawRegions(Sh); glows(Sh, 1);
  const X = exps(t, S);
  faceOn(FACE, RIG, { ...X.R, skin: C3.rSkin, iris: '#3a2414', brow: '#1f1714', t }, 300);
  faceOn(FACE, BIT, { ...X.B, skin: '#c98d68', iris: '#2a1a10', brow: '#17110f', t }, 400);
  for (const [c, sd] of [[MAAS, 500], [MAAF, 560], [MAAW, 620]]) faceOn(FACE, c, { ...X.M, skin: C3.mSkin, fem: 1, iris: '#2a1c14', brow: '#b5b0a8', old: 1, glasses: 1, t }, sd);
  maskTo(FACE, Sh, ['rohan', 'maa', 'bittu']);
  if (S.sepia) for (const L of [FACE.f, FACE.l]) { const g = L.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(150,100,50,0.38)'; g.fillRect(0, 0, W, H); g.restore(); }
  if (PLAT.visible) signText();
  if (S.set === 'S4' || S.set === 'S11') { lidText(S.set === 'S4' ? MAAS.tiffin : TIF); }
  if (t >= T_GONE && t < 76) steam(TIF, t);
  if (S.set === 'S4') steam(MAAS.tiffin, t);
  if (CAKE.visible) flameGlow(t);
  if (S.set === 'S13') headGlow(MAAW, 1 - pr(t, 86.5, 88.5));
  { const g = FX.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    g.fillStyle = S.sepia ? 'rgba(70,40,10,0.18)' : t >= T_STA ? 'rgba(6,10,28,0.05)' : 'rgba(6,10,28,0.1)'; g.fillRect(0, 0, W, H);
    const fl = (t0, d, a0, col = '255,255,255') => { if (t > t0 && t < t0 + d) { g.fillStyle = `rgba(${col},${a0 * (1 - pr(t, t0, t0 + d))})`; g.fillRect(0, 0, W, H); } };
    fl(T_FB, 0.4, 0.5, '255,235,200'); fl(T_CRASH, 0.35, 0.85); fl(T_NOW, 0.4, 0.5, '255,235,200'); fl(T_MID, 0.3, 0.25, '255,90,70');
    if (t >= END) { g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(0, 0, W, H); }
    g.restore(); }
  badge(t); clock(t, S);
  if (!NOSUBS) { subTo(t); title(t); label(t, S); }
  chitCard(t);
  endCard(t);
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: S.sepia ? 0.6 : 0.42, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }

// ——— events (for the mix) ———
export const EV = [];
const ev = (t, type, o = {}) => EV.push({ t: +t.toFixed(3), type, ...o });
SUBS.forEach(S => { if (S.vo) ev(S.vt, 'voice', { id: S.vo, who: S.who }); });
ev(0, 'train', { dur: T_STA }); ev(6.8, 'heartbeat', { dur: 1.8 }); ev(T_MID, 'bell'); ev(T_FB, 'whoosh'); ev(T_CRASH, 'screech'); ev(T_NOW, 'whoosh');
ev(T_STA - 0.4, 'brake', { dur: 1.6 }); ev(T_STA + 0.8, 'chime'); ev(T_OPEN, 'doors'); ev(T_OPEN + 0.9, 'platform', { dur: DUR - T_OPEN - 0.9 }); ev(T_GONE + 1.0, 'whoosh'); ev(53.6, 'clink');
ev(T_OUT, 'walk', { dur: 2.2 }); ev(T_CHIT, 'paper'); ev(T_CLOSE - 0.6, 'beep', { dur: 0.6 }); ev(T_CLOSE, 'doors'); ev(T_DEP + 0.8, 'depart', { dur: 6.0 }); ev(END, 'write', { dur: 1.6 });
[['A', 0], ['B', 6.8], ['C', 8.6], ['D', 17.0], ['E', T_FB], ['F', T_CRASH], ['G', T_NOW], ['H', T_STA], ['I', 46.8], ['J', T_GONE], ['K', T_OUT], ['L', T_GIVE], ['M', T_CHIT], ['N', 76.0], ['O', T_DEP], ['Z', END]].forEach(([id, t]) => ev(t, 'cue', { id }));
