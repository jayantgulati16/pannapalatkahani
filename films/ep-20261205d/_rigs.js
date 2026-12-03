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
