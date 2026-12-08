// DO WAQT, EK RAAT — 3D sets (toon + ink edges, the PLATFORM 0 2D/3D-mix look) for Part 2 v2 (Jayant: "background 3d 2d mix").
// corridor(): the 2025 institute corridor with Lab-4 at the far end (z = -34).  basement(): the 2035 Shimla basement lab.
import * as T from '../../yt-platform0/train3d.js';
const THREE = T.THREE;
export { T, THREE };

function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return { t, c };
}
function plane(p, tex, x, y, z, w, h, rotY = 0, o = {}) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, transparent: !!o.transparent, toneMapped: false }));
  m.position.set(x, y, z); m.rotation.y = rotY; p.add(m); return m;
}
function label(p, txt, x, y, z, w, h, col, bg, rotY = 0, font = 'bold 150px Kalam, sans-serif') {
  const { t } = canvasTex(512, Math.round(512 * h / w), (g, W, H) => {
    if (bg) { g.fillStyle = bg; g.fillRect(0, 0, W, H); }
    g.fillStyle = col; g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, W / 2, H / 2 + 4);
  });
  return plane(p, t, x, y, z, w, h, rotY, { transparent: !bg });
}
function clockFace(p, x, y, z, rotY, hh, mm) {
  const { t } = canvasTex(256, 256, (g) => {
    g.fillStyle = '#f4efe3'; g.beginPath(); g.arc(128, 128, 120, 0, 7); g.fill(); g.lineWidth = 12; g.strokeStyle = '#2a2a2a'; g.stroke();
    for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; g.fillStyle = '#2a2a2a'; g.fillRect(128 + Math.sin(a) * 96 - 4, 128 - Math.cos(a) * 96 - 4, 8, 8); }
    const ah = (hh % 12 + mm / 60) / 12 * 6.283, am = mm / 60 * 6.283;
    g.lineCap = 'round'; g.lineWidth = 12; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(ah) * 55, 128 - Math.cos(ah) * 55); g.stroke();
    g.lineWidth = 8; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(am) * 88, 128 - Math.cos(am) * 88); g.stroke();
  });
  T.cyl(p, 0x2a2a2a, x, y, z, 0.27, 0.06, 'x', 24);
  return plane(p, t, x + (rotY < 0 ? -0.035 : 0.035), y, z, 0.5, 0.5, rotY, { transparent: true });
}

// ------------------------------------------------------------------ 2025 corridor
export function corridor(scene, opts = {}) {
  const g = new THREE.Group(); scene.add(g);
  const Z0 = 6, Z1 = -34.5, X = 1.7, H = 3.0;
  scene.background = new THREE.Color(0x101820);
  scene.fog = new THREE.Fog(0x1a2630, 14, 46);
  scene.add(new THREE.AmbientLight(0xc8d6e0, 0.9));
  const key = new THREE.DirectionalLight(0xfff0d8, 0.6); key.position.set(-2, 6, 4); scene.add(key);
  T.box(g, 0x5d6874, -X, -0.1, Z1, X, 0, Z0);                                   // floor
  for (const x of [-0.9, 0.9]) T.box(g, 0x6e7a86, x - 0.02, 0.0, Z1, x + 0.02, 0.006, Z0, { ink: false });
  for (let z = Z0; z > Z1; z -= 1.2) T.box(g, 0x55606c, -X, 0.0, z - 0.02, X, 0.004, z, { ink: false });
  for (const s of [-1, 1]) {
    T.box(g, 0xd9ddd6, s * X - 0.05, 0, Z1, s * X + 0.05, H, Z0);              // wall
    T.box(g, 0x4f7a78, s * X - s * 0.06, 0, Z1, s * X, 1.05, Z0);                // teal wainscot
    T.box(g, 0x2f4a48, s * X - s * 0.07, 1.05, Z1, s * X, 1.1, Z0);
  }
  T.box(g, 0xb9c0c6, -X, H, Z1, X, H + 0.1, Z0);                                 // ceiling
  const lights = [];
  for (let z = Z0 - 2; z > Z1; z -= 4) {
    T.box(g, 0xfffbe8, -0.35, H - 0.06, z - 0.6, 0.35, H - 0.01, z + 0.6, { em: 0xfff1c8, ei: 1.2 });
    lights.push(T.glowSprite(g, 'rgba(255,240,200,0.9)', 0, H - 0.25, z, 2.6, 0.35));
  }
  for (const z of [0, -12, -24]) { const pl = new THREE.PointLight(0xfff0d0, 10, 12, 1.4); pl.position.set(0, 2.6, z); scene.add(pl); }
  // side doors
  const names = ['LAB-1', 'LAB-2', 'LAB-3', 'STORE', 'LAB-5'];
  let k = 0;
  for (let z = -3; z > -30; z -= 6) {
    const s = (k % 2) ? 1 : -1;
    T.box(g, 0x7a5232, s * X - s * 0.08, 0, z - 0.55, s * X - s * 0.02, 2.15, z + 0.55);
    T.box(g, 0x9ad0e0, s * X - s * 0.09, 1.3, z - 0.15, s * X - s * 0.08, 1.8, z + 0.15, { em: 0x6ab0c8, ei: 0.3 });
    T.cyl(g, 0xc8b070, s * X - s * 0.12, 1.0, z + 0.4, 0.03, 0.12, 'x');
    label(g, names[k % names.length], s * X - s * 0.1, 2.4, z, 0.9, 0.22, '#f4efe3', '#2f4a48', s * -Math.PI / 2, 'bold 120px KalamL, sans-serif');
    k++;
  }
  // furniture: bench, extinguisher, notice board, plant, clock 10:05
  T.box(g, 0x8a5a32, -X + 0.1, 0.42, -8.5, -X + 0.5, 0.5, -6.5); for (const z of [-8.3, -6.7]) T.box(g, 0x3a3a3a, -X + 0.15, 0, z - 0.04, -X + 0.45, 0.42, z + 0.04);
  T.cyl(g, 0xc8202a, X - 0.15, 0.35, -10.5, 0.1, 0.62); T.cyl(g, 0x222222, X - 0.15, 0.72, -10.5, 0.03, 0.12);
  T.box(g, 0x8a6a42, X - 0.09, 1.2, -15.2, X - 0.06, 2.0, -13.8);
  for (let i = 0; i < 5; i++) T.box(g, [0xf4efe3, 0xffe36a, 0xbfe0ff][i % 3], X - 0.1, 1.3 + (i % 2) * 0.35, -15.0 + i * 0.25, X - 0.095, 1.55 + (i % 2) * 0.35, -14.8 + i * 0.25, { ink: false });
  T.cyl(g, 0x7a4a2a, -X + 0.3, 0.22, -19, 0.18, 0.44); const leaf = new THREE.Mesh(new THREE.SphereGeometry(0.38, 12, 10), T.mat(0x3a8a4a)); leaf.position.set(-X + 0.3, 0.75, -19); g.add(leaf);
  clockFace(g, X - 0.07, 2.35, -4.5, -Math.PI / 2, opts.hh || 10, opts.mm || 5);
  // LAB-4 steel door at the end with a round porthole
  T.box(g, 0x6a747e, -X, 0, Z1 - 0.1, X, H, Z1);
  T.box(g, 0x8a96a2, -0.8, 0, Z1 + 0.02, 0.8, 2.35, Z1 + 0.1);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.05, 10, 32), T.mat(0x3a424a)); ring.position.set(0, 1.55, Z1 + 0.12); g.add(ring);
  const glass = new THREE.Mesh(new THREE.CircleGeometry(0.25, 32), new THREE.MeshBasicMaterial({ color: opts.portCol || 0x5ff3ff })); glass.position.set(0, 1.55, Z1 + 0.11); g.add(glass);
  const pglow = T.glowSprite(g, opts.portGlow || 'rgba(95,243,255,0.9)', 0, 1.55, Z1 + 0.3, 1.6, 0.6);
  label(g, 'LAB-4', 0, 2.6, Z1 + 0.12, 1.0, 0.3, '#ffb02e', '#20262c', 0, 'bold 140px KalamL, sans-serif');
  return { g, lights, glass, pglow };
}

// ------------------------------------------------------------------ 2035 Shimla basement
export function basement(scene, opts = {}) {
  const g = new THREE.Group(); scene.add(g);
  scene.background = new THREE.Color(0x0a0806);
  scene.fog = new THREE.Fog(0x120c08, 6, 16);
  scene.add(new THREE.AmbientLight(0x6a5444, 0.85));
  const W = 3.2, D0 = 2.5, D1 = -4.5, H = 2.7;
  const { t: brick } = canvasTex(512, 512, (c, w, h) => {
    c.fillStyle = '#3a2a20'; c.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 32) for (let x = -((y / 32) % 2) * 32; x < w; x += 64) {
      const v = 70 + ((x * 7 + y * 13) % 30); c.fillStyle = `rgb(${v + 20},${v - 10},${v - 30})`; c.fillRect(x + 3, y + 3, 58, 26);
    }
  });
  brick.wrapS = brick.wrapT = THREE.RepeatWrapping; brick.repeat.set(3, 1.6);
  const bm = new THREE.MeshToonMaterial({ map: brick });
  const wall = (x0, y0, z0, x1, y1, z1) => { const m = new THREE.Mesh(new THREE.BoxGeometry(Math.abs(x1 - x0), Math.abs(y1 - y0), Math.abs(z1 - z0)), bm); m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); g.add(m); return m; };
  wall(-W, 0, D1 - 0.1, W, H, D1); wall(-W - 0.1, 0, D1, -W, H, D0); wall(W, 0, D1, W + 0.1, H, D0);
  const { t: wood } = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#4a3020'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) { c.fillStyle = '#3a2416'; c.fillRect(0, y, w, 3); } });
  wood.wrapS = wood.wrapT = THREE.RepeatWrapping; wood.repeat.set(4, 4);
  const fl = new THREE.Mesh(new THREE.BoxGeometry(2 * W, 0.1, D0 - D1), new THREE.MeshToonMaterial({ map: wood })); fl.position.set(0, -0.05, (D0 + D1) / 2); g.add(fl);
  T.box(g, 0x2a1e16, -W, H, D1, W, H + 0.1, D0, { ink: false });
  for (let x = -W + 0.8; x < W; x += 1.6) T.box(g, 0x3a2a1e, x - 0.08, H - 0.16, D1, x + 0.08, H, D0);   // beams
  // high window with snow (back wall, left)
  T.box(g, 0x2a1c14, -2.3, 1.55, D1 + 0.01, -0.9, 2.45, D1 + 0.09);
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(1.25, 0.75), new THREE.MeshBasicMaterial({ color: 0x1a2a48 })); sky.position.set(-1.6, 2.0, D1 + 0.1); g.add(sky);
  T.box(g, 0x2a1c14, -1.63, 1.6, D1 + 0.1, -1.57, 2.4, D1 + 0.12); T.box(g, 0x2a1c14, -2.25, 1.97, D1 + 0.1, -0.95, 2.03, D1 + 0.12);
  const snowBank = new THREE.Mesh(new THREE.PlaneGeometry(1.25, 0.18), new THREE.MeshBasicMaterial({ color: 0xdfe8f4 })); snowBank.position.set(-1.6, 1.7, D1 + 0.105); g.add(snowBank);
  const flakes = [];
  for (let i = 0; i < 40; i++) { const f = new THREE.Mesh(new THREE.CircleGeometry(0.012 + (i % 3) * 0.006, 6), new THREE.MeshBasicMaterial({ color: 0xffffff })); f.position.set(-2.2 + (i * 0.37) % 1.2, 1.65 + (i * 0.53) % 0.75, D1 + 0.108); g.add(f); flakes.push(f); }
  // server rack (right back) with LEDs
  T.box(g, 0x14161c, 1.9, 0, D1 + 0.1, 2.7, 2.1, D1 + 0.8);
  const leds = [];
  for (let r = 0; r < 14; r++) for (let c = 0; c < 5; c++) { const col = [0x5ff3ff, 0x7ed957, 0xffb02e][(r + c) % 3]; leds.push(T.box(g, col, 2.0 + c * 0.08, 0.2 + r * 0.13, D1 + 0.81, 2.04 + c * 0.08, 0.24 + r * 0.13, D1 + 0.83, { em: col, ei: 1.0, ink: false })); }
  // desk with monitors + photo frame (left)
  T.box(g, 0x6a4428, -2.9, 0.74, -2.4, -1.4, 0.8, -1.2); for (const [x, z] of [[-2.85, -2.35], [-1.45, -2.35], [-2.85, -1.25], [-1.45, -1.25]]) T.box(g, 0x3a2416, x - 0.03, 0, z - 0.03, x + 0.03, 0.74, z + 0.03);
  T.box(g, 0x0a0c10, -2.7, 0.85, -2.3, -2.05, 1.3, -2.25, { em: 0x0a1a2a, ei: 0.4 }); T.box(g, 0x0a0c10, -2.0, 0.85, -2.3, -1.5, 1.3, -2.25, { em: 0x0a1a2a, ei: 0.4 });
  label(g, 'राघव ❤ तारा', -2.25, 0.93, -1.6, 0.3, 0.22, '#5a3a1a', '#e8c890', 0.5, 'bold 70px Kalam, sans-serif');
  // basement door (right wall) with the keypad countdown
  T.box(g, 0x5a4232, W - 0.08, 0, -1.6, W - 0.02, 2.1, -0.4);
  T.cyl(g, 0xc8b070, W - 0.12, 1.0, -0.55, 0.03, 0.12, 'x');
  const kp = canvasTex(256, 128, () => {});
  const keypad = plane(g, kp.t, W - 0.09, 1.35, -1.2, 0.36, 0.18, -Math.PI / 2);
  const kglow = T.glowSprite(g, 'rgba(255,40,60,0.9)', W - 0.2, 1.35, -1.2, 0.9, 0.5);
  function setKeypad(txt) {
    const c = kp.c.getContext('2d'); c.fillStyle = '#0b0e14'; c.fillRect(0, 0, 256, 128);
    c.fillStyle = '#ff3a4a'; c.font = 'bold 84px KalamL, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, 128, 70); kp.t.needsUpdate = true;
  }
  setKeypad(opts.keypad || '12:00');
  // the Kshan-Setu console: table + empty helmet stand + copper cables to the rack
  T.box(g, 0x3a3f52, -0.55, 0, -2.2, 0.55, 0.9, -1.6);
  T.box(g, 0xb8743a, -0.6, 0.9, -2.25, 0.6, 0.97, -1.55);
  const cables = [];
  for (let i = 0; i < 5; i++) {
    const pts = [new THREE.Vector3(-0.4 + i * 0.2, 0.95, -1.9), new THREE.Vector3(0.2 + i * 0.25, 0.3, -2.6), new THREE.Vector3(1.9, 0.15 + i * 0.12, D1 + 0.5)];
    const tube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.022, 6, false), T.mat(0xc9773a)); g.add(tube); cables.push(tube);
  }
  const cglow = T.glowSprite(g, 'rgba(95,243,255,0.9)', 0, 1.2, -1.9, 1.8, 0.0);
  // hanging bulb
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 10), new THREE.MeshBasicMaterial({ color: 0xffe7a8 })); bulb.position.set(0, 2.25, -0.6); g.add(bulb);
  T.box(g, 0x111111, -0.005, 2.32, -0.605, 0.005, H, -0.595, { ink: false });
  const bl = new THREE.PointLight(0xffb860, 14, 9, 1.4); bl.position.set(0, 2.2, -0.6); scene.add(bl);
  const bglow = T.glowSprite(g, 'rgba(255,190,110,0.9)', 0, 2.25, -0.6, 1.4, 0.55);
  const cyanL = new THREE.PointLight(0x5ff3ff, 0, 6, 1.5); cyanL.position.set(0, 1.4, -1.4); scene.add(cyanL);
  return { g, flakes, leds, setKeypad, bulb, bl, bglow, cyanL, cglow, kglow };
}

export function snow(B, t) { B.flakes.forEach((f, i) => { f.position.y = 1.65 + ((i * 0.53 - t * (0.12 + (i % 3) * 0.05)) % 0.75 + 0.75) % 0.75; }); }
