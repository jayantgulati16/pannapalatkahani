const SH = [
  { t: [0, T.r1], set: 'R0' }, { t: [T.r1, T.app], set: 'R1' }, { t: [T.app, T.cu_panic], set: 'APP' }, { t: [T.cu_panic, T.app_b], set: 'PANIC' },
  { t: [T.app_b, T.s1b], set: 'APP' }, { t: [T.s1b, T.s2], set: 'S1B' }, { t: [T.s2, T.s3], set: 'S2' }, { t: [T.s3, T.s4], set: 'S3' },
  { t: [T.s4, T.lid + 0.35], set: 'S4' }, { t: [T.lid + 0.35, T.paint], set: 'S4B' }, { t: [T.paint, T.diary], set: 'PAINT' }, { t: [T.diary, T.cry], set: 'DIARY' }, { t: [T.cry, T.s6], set: 'CRY' },
  { t: [T.s6, T.s6c], set: 'APPG' }, { t: [T.s6c, T.s7], set: 'S6C' }, { t: [T.s7, T.s8], set: 'S7' }, { t: [T.s8, 99], set: 'S8' },
];
const shotAt = t => SH.find(s => t >= s.t[0] && t < s.t[1]) || SH[SH.length - 1];
const talk = (t, ids) => SUBS.some(S => ids.includes(S.vo) && t > S.vt && t < S.vt + S.d - 0.08) && Math.floor(t * 12) % 3 !== 0;
`DRAW`
const FT = group();
function phoneGlow(ph, k = 1) {
  if (!shown(ph) || !ph.userData.screen.visible) return;
  ph.updateWorldMatrix(true, false); const a = proj(V(0, 0, 0.02).applyMatrix4(ph.matrixWorld)), b = proj(V(0.3, 0, 0.02).applyMatrix4(ph.matrixWorld)), r = Math.hypot(b[0] - a[0], b[1] - a[1]) * 1.2;
  if (!(r > 1)) return;
  const g = GLOW.g; g.save(); const gr = g.createRadialGradient(a[0], a[1], 0, a[0], a[1], r); gr.addColorStop(0, `rgba(255,80,90,${0.5 * k})`); gr.addColorStop(1, 'rgba(255,80,90,0)'); g.fillStyle = gr; g.fillRect(a[0] - r, a[1] - r, 2 * r, 2 * r); g.restore();
}
function poseHug(A, P, t) {   // Aarav hugs Papa; Papa pats his head (after the surprise)
  for (const s of [-1, 1]) { A.arms[s].sj.rotation.set(-1.3, s * 0.2, -s * 0.15); A.arms[s].ej.rotation.set(-0.8, s * 0.75, 0); }
  A.head.rotation.set(0.15, 0.35, 0.1, 'YXZ');
  const pat = t > T.s8 + 1.3, w = pat ? 0.12 * Math.sin(t * 9) : 0;
  P.arms[1].sj.rotation.set(pat ? -2.25 + w : -0.4, 0, pat ? 0.35 : 0.5); P.arms[1].ej.rotation.set(pat ? -1.0 : -0.6, 0, 0);
  P.arms[-1].sj.rotation.set(pat ? -0.95 : -0.35, 0, pat ? -0.3 : -0.5); P.arms[-1].ej.rotation.set(pat ? -1.4 : -0.6, 0, pat ? 0.5 : 0);
}
function poseWorld(t, S) {
  const A = C.aarav, P = C.papa, set = S.set;
  A.g.visible = false; P.g.visible = false; PH.visible = false; for (const h of [...HALVES, ...HALVES2]) h.visible = false; NEWS.visible = false;
  A.g.rotation.set(0, 0, 0); P.g.rotation.set(0, 0, 0); A.head.rotation.set(0, 0, 0); P.head.rotation.set(0, 0, 0); A.root.scale.setScalar(1);
  for (const s of [-1, 1]) P.legs[s].hj.visible = true;
  DOOR.rotation.y = 0; ALM.forEach(d => { d.rotation.y = 0; d.visible = !['CRY', 'S6C', 'S4B'].includes(set); }); LID.rotation.x = 0;
  if (set === 'R0') { put(P, 39.6, -0.85, 0); poseRig(P, 'sit', t); P.head.rotation.set(0, 0.25, 0, 'YXZ'); }
  if (['R1', 'APP', 'PANIC', 'S1B'].includes(set)) { put(A, 40.9, 1.05, Math.PI + 0.45); poseRig(A, set === 'PANIC' || set === 'APP' ? 'phone' : 'stand', t); if (set !== 'R1' && set !== 'S1B') { PH.visible = true; PH.userData.screen.visible = true; }
    if (set === 'S1B') { for (const s of [-1, 1]) { A.arms[s].sj.rotation.set(-0.9, 0, s * 0.35); A.arms[s].ej.rotation.set(-2.0, 0, 0); } } put(P, 39.6, -0.85, 0); poseRig(P, 'sit', t); }
  if (set === 'S2') {
    put(A, 41.75, 0.95, Math.PI - 0.12); poseRig(A, 'stand', t);
    if (t < T.leave) { put(P, 43.1, -1.7, 0); poseRig(P, 'wave', t); }
    else if (t < T.doorclose) { const u = clamp((t - T.leave) / (T.doorclose - T.leave)); put(P, 43.1, lerp(-1.7, -2.45, u), Math.PI); poseRig(P, 'walk', t); }
    const op = t < T.leave - 0.2 ? 0 : t < T.doorclose - 0.25 ? eio(clamp((t - T.leave + 0.2) / 0.35)) : 1 - eio(clamp((t - T.doorclose + 0.25) / 0.25));
    DOOR.rotation.y = 1.25 * op;
  }
  if (set === 'S3') { const u = clamp((t - T.s3) / (T.s4 - T.s3)); put(A, lerp(41.6, 38.6, u), lerp(0.9, 0.2, u), -Math.PI / 2 - 0.15); poseRig(A, 'run', t); }
  if (['S4', 'S4B', 'PAINT', 'DIARY', 'CRY'].includes(set)) {
    const ua = eio(clamp((t - T.alm) / 1.1)), ul = eio(clamp((t - T.lid) / 0.9));
    ALM.forEach((d, i) => d.rotation.y = (i === 0 ? -1 : 1) * 1.75 * ua); LID.rotation.x = -1.75 * ul;
    const kneel = t > T.lid + 0.4;
    { const uw = clamp((t - T.s4 - 0.2) / 1.6); put(A, lerp(59.85, 60.5, uw), lerp(-0.9, -1.25, uw), 2.2); } poseRig(A, set === 'CRY' ? 'cry' : 'stand', t);
    if (kneel && set !== 'CRY') { A.hips.position.y = 0.55; for (const s of [-1, 1]) { A.legs[s].hj.rotation.x = -1.2; A.legs[s].kj.rotation.x = 1.9; A.arms[s].sj.rotation.set(-0.9, 0, s * 0.15); A.arms[s].ej.rotation.set(-0.6, 0, 0); } A.tor.rotation.x = 0.35; A.head.rotation.set(0.35, 0, 0, 'YXZ'); }
  }
  if (set === 'APPG' || set === 'S6C') { ALM.forEach((d, i) => d.rotation.y = (i === 0 ? -1 : 1) * 1.75); LID.rotation.x = -1.75; put(A, 60.5, -1.25, 2.2); poseRig(A, 'phone', t); PH.visible = true; PH.userData.screen.visible = true; }
  if (set === 'S7') { const op = eio(clamp((t - T.s7) / 0.45)); DOOR.rotation.y = 1.25 * op; put(P, 43.1, lerp(-2.45, -1.9, eio(clamp((t - T.s7) / 0.8))), 0); poseRig(P, t < T.s7 + 0.8 ? 'walk' : 'stand', t);
    if (t > T.p3) { P.arms[1].sj.rotation.set(-1.0, 0, 0.35); P.arms[1].ej.rotation.set(-1.4, 0, 0); } }
  if (set === 'S8') {
    DOOR.rotation.y = 1.25; put(P, 43.1, -1.9, 0); poseRig(P, 'stand', t);
    const u = clamp((t - T.s8) / 0.8); A.root.scale.setScalar(0.94);
    if (u < 1) { put(A, lerp(41.7, 42.97, u), lerp(0.8, -1.62, u), Math.PI - 0.5 * (1 - u)); poseRig(A, 'run', t); }
    else { put(A, 42.97, -1.62, Math.PI + 0.12); poseRig(A, 'stand', t); poseHug(A, P, t); }
  }
}
const LOOKS = { aarav: { skin: '#b07a55', iris: '#2a1c14', brow: '#16110f' }, papa: { skin: '#b47f5a', iris: '#2a1c14', brow: '#1c1816', mooch: '#1c1816', rect: 1 } };
const HEADN = { aarav: 'aarav', papa: 'papaE' };
function faces(t, S) {
  const set = S.set, F = {};
  F.papa = { exp: { eyes: 'open', brows: 'worried', mouth: talk(t, ['p0']) ? 'open' : 'knowing' }, look: [0.3, 0] };
  F.aarav = { exp: { eyes: 'pop', brows: 'up', mouth: 'o' } };
  if (set === 'PANIC') F.aarav = { exp: { eyes: 'pop', brows: 'worried', mouth: 'wavy' }, look: [0, 0.6], sweat: 1 };
  if (set === 'S1B') F.aarav = { exp: { eyes: 'teary', brows: 'worried', mouth: talk(t, ['a1']) ? 'yell' : 'cry' }, sweat: 1, tears: 1 };
  if (set === 'S2') { F.papa = { exp: { eyes: 'open', brows: 'calm', mouth: talk(t, ['p1']) ? 'open' : 'smile' } }; F.aarav = { exp: { eyes: 'teary', brows: 'sad', mouth: 'sad' } }; }
  if (set === 'S3') F.aarav = { exp: { eyes: 'open', brows: 'worried', mouth: 'flat' }, look: [-0.5, 0] };
  if (set === 'S4' || set === 'S4B') F.aarav = { exp: { eyes: t > T.lid + 0.6 ? 'teary' : 'open', brows: t > T.lid + 0.6 ? 'sad' : 'worried', mouth: t > T.lid + 0.6 ? 'o' : 'small' }, look: [0, 0.6] };
  if (set === 'CRY') F.aarav = { exp: { eyes: 'squeeze', brows: 'sad', mouth: 'cry' }, tears: 1 };
  if (set === 'S6C') F.aarav = { exp: { eyes: 'teary', brows: 'flat', mouth: talk(t, ['a2']) ? 'open' : 'flat' }, tears: 1, look: [0, 0.3] };
  if (set === 'S7') F.papa = { exp: { eyes: 'open', brows: 'angry', mouth: talk(t, ['p3']) ? 'yell' : 'flat' } };
  if (set === 'S8') { const hugged = t > T.s8 + 0.8; F.aarav = { exp: { eyes: 'squeeze', brows: 'sad', mouth: 'smile' }, tears: 1 };
    F.papa = !hugged ? { exp: { eyes: 'pop', brows: 'up', mouth: 'o' } } : t < T.s8 + 1.4 ? { exp: { eyes: 'open', brows: 'up', mouth: 'o' } } : { exp: { eyes: 'happy', brows: 'calm', mouth: 'smile' } }; }
  return F;
}
function headCam(c, dist, yaw, dy = 0.02, fov = 30, ly = -0.05) { const h = headW(c); return { pos: [h.x + Math.sin(yaw) * dist, h.y + dy, h.z + Math.cos(yaw) * dist], look: [h.x, h.y + ly, h.z], fov }; }
const easeO = u => 1 - (1 - u) ** 3;
function camFor(t, S, e) {
  const set = S.set, A = C.aarav, P = C.papa;
  if (set === 'R0') return headCam(P, lerp(0.95, 0.8, e), 0.55, 0.0, 30);
  if (set === 'R1') { const k = easeO(clamp((t - T.r1) / 0.25)); return headCam(A, 1.15 - 0.2 * k, Math.PI + 0.6, 0.03, 30, -0.03); }
  if (set === 'APP') return { pos: [41.5, 1.5, 0.2], look: [40.0, 1.3, -2.0], fov: 50 };
  if (set === 'PANIC') return headCam(A, lerp(1.15, 0.98, e), Math.PI + 0.6, 0.03, 30, -0.03);
  if (set === 'S1B') return headCam(A, lerp(1.05, 0.95, e), Math.PI + 0.45, 0.03, 30, -0.03);
  if (set === 'S2') { const h = headW(P); return { pos: [lerp(41.45, 41.6, e), 1.58, lerp(2.15, 1.85, e)], look: [43.1, 1.35, -1.9], fov: 40 }; }
  if (set === 'S3') return { pos: [lerp(40.4, 39.9, e), 1.4, 2.6], look: [lerp(40.6, 39.6, e), 0.95, 0.3], fov: 50 };
  if (set === 'S4') { return { pos: [lerp(59.3, 59.45, e), lerp(1.55, 1.5, e), lerp(0.7, 0.4, e)], look: [61.1, 1.0, -1.85], fov: 46 }; }
  if (set === 'S4B') { const h = headW(A); return { pos: [lerp(61.3, 61.2, e), 0.95, lerp(-1.1, -1.2, e)], look: [h.x, h.y - 0.08, h.z], fov: 42 }; }
  if (set === 'PAINT' || set === 'DIARY' || set === 'APPG') return { pos: [59.95, 1.15, -0.85], look: [61.3, 0.4, -1.95], fov: 46 };
  if (set === 'CRY') return headCam(A, lerp(1.2, 1.02, e), 2.2 - 0.25, 0.03, 30, -0.05);
  if (set === 'S6C') return headCam(A, lerp(1.15, 1.0, e), 2.2, 0.03, 30, -0.05);
  if (set === 'S7') { const h = headW(P); return { pos: [lerp(42.75, 42.85, e), 1.62, lerp(-0.6, -0.85, e)], look: [h.x, h.y - 0.08, h.z], fov: 36 }; }
  if (set === 'S8') { const h = headW(P); return { pos: [lerp(44.5, 44.4, e), 1.6, lerp(-0.9, -1.1, e)], look: [h.x - 0.15, h.y - 0.22, h.z], fov: 40 }; }
}
let ready = false;
export function frame(comp, t) {
  if (!ready) { build(); ready = true; }
  const S = shotAt(t);
  poseWorld(t, S); scene.updateMatrixWorld(true);
  const e = eio(clamp((t - S.t[0]) / Math.min(8, S.t[1] - S.t[0])));
  let { pos, look, fov, up } = camFor(t, S, e);
  const shk = (t0, d, a) => t > t0 && t < t0 + d ? a * (1 - (t - t0) / d) : 0, sa = shk(T.r1, 0.4, 0.02) + shk(T.a1, 0.5, 0.018) + shk(T.doorclose, 0.3, 0.012) + shk(T.flash, 0.4, 0.015) + shk(T.p3, 0.3, 0.01);
  const fr = Math.round(t * 24), flip = fr % 2 ? 1 : -1; pos = [pos[0] + sa * 0.9 * flip, pos[1] + sa * 0.6 * flip, pos[2]];
  cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(...pos); cam.up.set(0, 1, 0); cam.lookAt(V(...look));
  if (S.set === 'PANIC') cam.rotateZ(-4.5 * Math.PI / 180); if (S.set === 'S1B') cam.rotateZ(4 * Math.PI / 180);
  scene.updateMatrixWorld(true);
  const Sh = shapes(snap(N, scene, cam), { minArea: 14 });
  [SC, FACE, FACER].forEach(clearGroup); [GLOW, FX, SUBK, SUBT].forEach(clear);
  const cu = ['R0', 'R1', 'PANIC', 'S1B', 'CRY', 'S6C', 'S7'].includes(S.set), blurAll = ['APP', 'PAINT', 'DIARY', 'APPG'].includes(S.set);
  if (cu || blurAll) {
    const fd = blurAll ? 0 : cam.position.distanceTo(V(...look)) + 0.35, farSh = {}, nearSh = {};
    for (const id in Sh) (regionDist(+id) > fd ? farSh : nearSh)[id] = Sh[id];
    drawRegions(farSh); paintTextures(farSh); blurLayer(SC.f, blurAll ? 14 : 8); blurLayer(SC.l, blurAll ? 14 : 8);
    drawRegions(nearSh); paintTextures(nearSh);
  } else { drawRegions(Sh); paintTextures(Sh); }
  glows(Sh, 1); phoneGlow(PH, 0.8);
  if (!blurAll) { const Fc = faces(t, S);
    for (const k of ['aarav', 'papa']) {
      if (!shown(C[k].head)) continue;
      let ex = Fc[k].exp; if (['open', 'pop', 'half', 'sad', 'teary'].includes(ex.eyes) && blinkAt(t, k === 'aarav' ? 1 : 2)) ex = { ...ex, eyes: 'closed' };
      clearGroup(FT); faceOn(FT, C[k], { ...LOOKS[k], ...Fc[k], exp: ex, t }, k === 'aarav' ? 300 : 340); maskTo(FT, Sh, [HEADN[k]]);
      for (const L of ['k', 'f', 'l']) { const g = FACE[L].g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(FT[L].c, 0, 0); g.restore(); }
    } }
  { const g = FX.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    const red = ['APP', 'PANIC', 'S1B'].includes(S.set), room = ['S4', 'S4B', 'PAINT', 'DIARY', 'CRY', 'APPG', 'S6C'].includes(S.set);
    if (red) { g.fillStyle = `rgba(120,10,30,${0.16 + 0.06 * Math.sin(t * 7)})`; g.fillRect(0, 0, W, H); }
    else if (room) { g.fillStyle = 'rgba(255,200,120,0.12)'; g.fillRect(0, 0, W, H); }
    else { g.fillStyle = 'rgba(255,230,170,0.08)'; g.fillRect(0, 0, W, H); }
    g.restore(); }
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.group(SC); comp.group(FACER); comp.crayon(GLOW.c); comp.group(FACE); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig: 0.4, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
}
export function testFrame(comp, t) { frame(comp, t); }
export const EV = [];
