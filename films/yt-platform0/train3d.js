// PLATFORM 0 — 3D train sets in our flat cel look (toon shading + fat ink edges) for the 2D/3D mix.
// The 2D rig characters are drawn in SVG on top; this module projects 3D anchor points so they sit in the 3D world.
import * as THREE from 'three';
import { LineSegments2 } from 'three/addons/lines/LineSegments2.js';
import { LineSegmentsGeometry } from 'three/addons/lines/LineSegmentsGeometry.js';
import { LineMaterial } from 'three/addons/lines/LineMaterial.js';

const W = 1920, H = 1080;
let renderer, scene, camera, inkMat, grad;
const MATS = {};
export const W3 = { anim: [] };

function gradMap() {
  const d = new Uint8Array([60, 60, 60, 255, 150, 150, 150, 255, 255, 255, 255, 255]);
  const t = new THREE.DataTexture(d, 3, 1, THREE.RGBAFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t;
}
function mat(col, emissive = 0, ei = 0) {
  const k = col + ':' + emissive + ':' + ei;
  if (!MATS[k]) MATS[k] = new THREE.MeshToonMaterial({ color: col, gradientMap: grad, emissive, emissiveIntensity: ei });
  return MATS[k];
}
function ink(mesh, thr = 30) {
  const eg = new THREE.EdgesGeometry(mesh.geometry, thr);
  const g = new LineSegmentsGeometry().fromEdgesGeometry(eg);
  const l = new LineSegments2(g, inkMat); l.computeLineDistances(); mesh.add(l); return mesh;
}
export function box(p, col, x0, y0, z0, x1, y1, z1, o = {}) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(Math.abs(x1 - x0), Math.abs(y1 - y0), Math.abs(z1 - z0)), o.m || mat(col, o.em || 0, o.ei || 0));
  m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
  if (o.ink !== false) ink(m); p.add(m); return m;
}
export function cyl(p, col, x, y, z, r, h, axis = 'y', seg = 12, o = {}) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, seg), o.m || mat(col, o.em || 0, o.ei || 0));
  m.position.set(x, y, z); if (axis === 'x') m.rotation.z = Math.PI / 2; if (axis === 'z') m.rotation.x = Math.PI / 2;
  if (o.ink !== false) ink(m, 40); p.add(m); return m;
}
function grp(p, x = 0, y = 0, z = 0) { const g = new THREE.Group(); g.position.set(x, y, z); p.add(g); return g; }
function textPlane(p, txt, x, y, z, w, h, col = '#e9ece6', bg = null, rotY = 0, font = 'bold 200px Kalam, sans-serif') {
  const c = document.createElement('canvas'); c.width = 512; c.height = Math.round(512 * h / w); const g = c.getContext('2d');
  if (bg) { g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height); }
  g.fillStyle = col; g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, c.width / 2, c.height / 2 + 6);
  const t = new THREE.CanvasTexture(c); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true }));
  m.position.set(x, y, z); m.rotation.y = rotY; p.add(m); return m;
}
function glowSprite(p, col, x, y, z, s, op = 0.6) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending }));
  sp.position.set(x, y, z); sp.scale.set(s, s, 1); p.add(sp); return sp;
}

export function init(canvas, scale) {
  grad = gradMap();
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W * scale, H * scale, false);
  canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
  inkMat = new LineMaterial({ color: 0x15121c, linewidth: Math.max(1.5, 3.2 * scale), resolution: new THREE.Vector2(W * scale, H * scale) });
  scene = new THREE.Scene(); camera = new THREE.PerspectiveCamera(55, W / H, 0.05, 200);
  return { scene, camera, renderer };
}

// ------------------------------------------------------------------------------------------ outside platform (seen through the windows / from the platform)
function platform(p, opts = {}) {
  const g = grp(p, opts.x || 0, opts.y || 0, opts.z || 0);
  box(g, 0x3b4260, -60, -0.2, 0, 60, 0, 10);                      // platform floor (z 0..10)
  box(g, 0xe8c04a, -60, 0, 0, 60, 0.01, 0.18, { ink: false });     // yellow edge line
  box(g, 0x2a3350, -60, 0, 10, 60, 2.2, 10.3);                    // back wall
  box(g, 0x3a4257, -60, 4.0, -0.2, 60, 4.2, 10.3);                // roof
  const lights = [];
  for (let x = -52; x <= 52; x += 8) {
    box(g, 0x6a7388, x - 0.18, 0, 0.45, x + 0.18, 4.0, 0.8);        // pillars near the edge (never between camera and cast)
    if ((x + 4) % 16 === 0) {
      const tl = box(g, 0xf6ffd0, x - 0.6, 3.6, 1.4, x + 0.6, 3.68, 1.5, { em: 0xd8f07a, ei: 1.0 });
      lights.push(glowSprite(g, 'rgba(216,240,122,0.9)', x, 3.4, 1.5, 6, 0.55));
    }
  }
  // bench, cabin, board, clock
  box(g, 0x8a5a32, 4, 0.45, 8.6, 6.5, 0.55, 9.2); box(g, 0x8a5a32, 4, 0.55, 9.1, 6.5, 1.1, 9.2);
  box(g, 0x3f5f8a, -14, 0, 2.0, -9, 3.0, 4.0); box(g, 0x5a2e2a, -14.3, 3.0, 1.8, -8.7, 3.25, 4.1);
  box(g, 0x0c101e, -12.6, 1.2, 1.98, -10.8, 2.3, 2.0, { ink: true });
  textPlane(g, 'स्टेशन मास्टर', -11.5, 2.7, 1.95, 3.6, 0.45, '#f4efe3', '#3f5f8a', 0, 'bold 120px Kalam');
  const board = textPlane(g, 'प्लेटफ़ॉर्म नं. 0', 2.5, 3.3, 1.2, 2.4, 0.6, '#15121c', '#f2d24a', 0, 'bold 110px Kalam');
  W3.board = board;
  return { g, lights };
}

// ------------------------------------------------------------------------------------------ Indian sleeper coach, interior (axis along z)
export function coachInterior(p, opts = {}) {
  const g = grp(p); const L = opts.L || 9;
  const night = opts.night !== false;
  const wallC = night ? 0x4a6a8a : 0xd9d2bf, berthC = 0x2f5a9a, berthS = 0x24467a, steel = 0xa8b0bc;
  box(g, 0x5a6070, -1.6, -0.05, -L, 1.6, 0, L);                     // floor
  box(g, wallC, -1.6, 2.9, -L, 1.6, 3.0, L);                          // ceiling
  box(g, wallC, 1.6, 0, -L, 1.7, 2.9, L);                             // aisle-side wall (behind camera, mostly unseen)
  const fans = [], lamps = [];
  for (let bz = -L + 1; bz < L - 0.5; bz += 2.0) {
    // window wall with an opening (x = -1.6)
    box(g, wallC, -1.7, 0, bz - 1.0, -1.6, 0.85, bz + 1.0);
    box(g, wallC, -1.7, 1.75, bz - 1.0, -1.6, 2.9, bz + 1.0);
    box(g, wallC, -1.7, 0.85, bz - 1.0, -1.6, 1.75, bz - 0.55);
    box(g, wallC, -1.7, 0.85, bz + 0.55, -1.6, 1.75, bz + 1.0);
    for (let k = -0.45; k <= 0.46; k += 0.15) cyl(g, steel, -1.62, 1.3, bz + k, 0.012, 0.9, 'y', 6);  // window bars
    box(g, 0x1a2a4a, -1.69, 0.85, bz - 0.55, -1.68, 1.75, bz + 0.55, { m: new THREE.MeshBasicMaterial({ color: 0x9fb8ff, transparent: true, opacity: 0.10 }), ink: false });
    // partitions + three-tier berths on each side of the bay
    for (const s of [-1, 1]) {
      const zp = bz + s * 0.98;
      box(g, wallC, -1.6, 0, zp - 0.03, -0.25, 2.9, zp + 0.03);
      for (const [y, lump] of [[0.45, false], [1.25, true], [2.05, true]]) {
        const z0 = zp - s * 0.62, z1 = zp - s * 0.02;
        box(g, berthC, -1.6, y - 0.1, Math.min(z0, z1), -0.3, y, Math.max(z0, z1));
        box(g, berthS, -1.6, y, Math.min(z0, z1), -0.3, y + 0.06, Math.max(z0, z1));
        if (lump && !(opts.emptyBay === bz)) {
          const cap = new THREE.Mesh(new THREE.CapsuleGeometry(0.2, 0.9, 4, 10), mat([0x7a3a52, 0x3a7a5a, 0x8a6a2a, 0x5a4a8a][Math.abs(Math.round(bz * 3 + y * 7 + s)) % 4]));
          cap.rotation.z = Math.PI / 2; cap.position.set(-0.95, y + 0.24, (z0 + z1) / 2); cap.scale.set(1, 1, 1.1); g.add(ink(cap, 50));
        }
      }
      // ladder between middle and upper berth
      cyl(g, steel, -0.32, 1.65, zp - s * 0.1, 0.015, 0.9, 'y', 6);
    }
    // side berths (aisle wall) + fan + lamp
    box(g, berthC, 1.0, 0.35, bz - 0.9, 1.6, 0.45, bz + 0.9); box(g, berthC, 1.0, 1.95, bz - 0.9, 1.6, 2.05, bz + 0.9);
    const fan = grp(g, -0.6, 2.82, bz); cyl(fan, 0x2b2f3a, 0, 0.05, 0, 0.08, 0.1); const bl = grp(fan, 0, 0, 0);
    for (let k = 0; k < 3; k++) { const b = box(bl, 0x3a3f55, -0.02, -0.01, 0, 0.02, 0.01, 0.42); b.rotation.y = k * 2.094; b.position.set(Math.sin(k * 2.094) * 0.21, 0, Math.cos(k * 2.094) * 0.21); }
    fans.push(bl);
    const lamp = box(g, 0x5aa0ff, -0.05, 2.86, bz - 0.15, 0.05, 2.9, bz + 0.15, { em: night ? 0x4a7cff : 0xffffff, ei: night ? 1.0 : 0.3 });
    lamps.push(lamp);
  }
  // door end (z = +L): door with window + wash-basin mirror
  box(g, wallC, -1.6, 0, L, 0.4, 2.9, L + 0.1); box(g, 0x6b3d2a, 0.4, 0, L, 1.6, 2.2, L + 0.1);
  box(g, 0x0c101e, 0.7, 1.2, L - 0.01, 1.3, 1.9, L, { ink: true });
  W3.fans = fans;
  return g;
}

// ------------------------------------------------------------------------------------------ Indian coach, exterior (axis along x, side facing +z)
export function coachExterior(p, x0, opts = {}) {
  const g = grp(p, x0, 0, 0); const Lc = 11; const body = opts.body ?? 0x2a4f8a, stripe = opts.stripe ?? 0xd9d2bf;
  const lit = opts.lit; // null | 'blue' | 'sick' | 'dark'
  box(g, body, -Lc, 0.45, -1.6, Lc, 3.9, 1.6);
  const roof = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 1.7, 2 * Lc, 24, 1, false, Math.PI * 0.62, Math.PI * 0.76), mat(0x3a4257));
  roof.rotation.z = Math.PI / 2; roof.position.set(0, 2.65, 0); g.add(ink(roof, 35));
  box(g, stripe, -Lc, 2.9, 1.6, Lc, 3.05, 1.62, { ink: false }); box(g, stripe, -Lc, 1.05, 1.6, Lc, 1.15, 1.62, { ink: false });
  const winCol = lit === 'sick' ? 0xb8d84a : lit === 'blue' ? 0x2a3a6a : 0x07080d;
  const winEm = lit === 'sick' ? 0xa9c447 : lit === 'blue' ? 0x3050a0 : 0x000000;
  const wins = [];
  for (let x = -Lc + 2.3; x < Lc - 2.0; x += 1.45) {
    const w = box(g, winCol, x - 0.45, 1.55, 1.6, x + 0.45, 2.55, 1.63, { em: winEm, ei: lit === 'sick' ? 0.9 : 0.5 });
    if (lit === 'sick' && opts.people !== false) { const sp = silhouettes(Math.round((x + 31) * 7)); sp.position.set(x, 2.02, 1.636); g.add(sp); }
    if (opts.eyes && lit === 'dark' && Math.round(x * 10) % 3 === 0) { const e = eyesPlane(); e.position.set(x, 2.1, 1.64); g.add(e); }
    for (let k = -0.36; k <= 0.37; k += 0.12) cyl(g, 0xa8b0bc, x + k, 2.05, 1.645, 0.012, 1.0, 'y', 6, { ink: false });
    wins.push(w);
  }
  const doors = [];
  for (const dx of [-Lc + 1.0, Lc - 1.0]) {
    box(g, 0x05060a, dx - 0.45, 0.45, 1.58, dx + 0.45, 2.6, 1.6, { ink: false });             // dark door opening
    const hinge = grp(g, dx - 0.45, 0, 1.62);
    const leaf = box(hinge, body, 0, 0.45, 0, 0.9, 2.6, 0.06); box(hinge, 0x0c101e, 0.2, 1.7, 0.061, 0.7, 2.3, 0.07, { ink: false });
    hinge.rotation.y = opts.doorsOpen ? -1.9 : 0; doors.push(hinge);
    for (const hx of [dx - 0.55, dx + 0.55]) cyl(g, 0xe8c04a, hx, 1.5, 1.68, 0.025, 1.6, 'y', 8);   // grab rails
    box(g, 0x2b2f3a, dx - 0.45, 0.1, 1.6, dx + 0.45, 0.16, 1.95); box(g, 0x2b2f3a, dx - 0.45, 0.3, 1.6, dx + 0.45, 0.36, 1.85);  // steps
  }
  if (opts.num) textPlane(g, opts.num, opts.numX ?? 0, 3.4, 1.63, 2.6, 0.9, opts.numCol || '#e9ece6', null, 0, 'bold 260px Kalam');
  // undercarriage, bogies, wheels
  box(g, 0x15171f, -Lc + 0.5, -0.2, -1.3, Lc - 0.5, 0.45, 1.3);
  const wheels = [];
  for (const bx of [-Lc + 2.5, Lc - 2.5]) {
    box(g, 0x2b2f3a, bx - 1.4, -0.35, -1.2, bx + 1.4, 0.2, 1.2);
    for (const wx of [bx - 0.9, bx + 0.9]) { const w = cyl(g, 0x3a3f4a, wx, -0.4, 1.25, 0.46, 0.12, 'z', 16); wheels.push(w); cyl(g, 0x8a93a8, wx, -0.4, 1.32, 0.12, 0.04, 'z', 10); }
  }
  g.userData = { doors, wheels, wins };
  return g;
}

function silhouettes(seed) {
  const c = document.createElement('canvas'); c.width = 180; c.height = 200; const g = c.getContext('2d');
  let r = seed * 9301 + 49297; const rnd = () => ((r = (r * 9301 + 49297) % 233280) / 233280);
  const n = 1 + Math.floor(rnd() * 3);
  for (let k = 0; k < n; k++) {
    const x = 30 + (k + 0.5) * (120 / n) + (rnd() - 0.5) * 16, y = 70 + rnd() * 20, tilt = (rnd() - 0.5) * 0.4;
    g.save(); g.translate(x, y); g.rotate(tilt); g.fillStyle = '#07080c';
    g.beginPath(); g.ellipse(0, 0, 20, 26, 0, 0, Math.PI * 2); g.fill(); g.fillRect(-8, 20, 16, 20);
    g.beginPath(); g.moveTo(-44, 200); g.bezierCurveTo(-44, 70, -24, 44, 0, 42); g.bezierCurveTo(24, 44, 44, 70, 44, 200); g.fill();
    g.fillStyle = '#e8f0ff'; g.fillRect(-10, -4, 6, 3); g.fillRect(4, -4, 6, 3); g.restore();
  }
  const m = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1.0), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true }));
  return m;
}
function eyesPlane() {
  const c = document.createElement('canvas'); c.width = 128; c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(64, 32, 0, 64, 32, 40); gr.addColorStop(0, 'rgba(200,215,255,0.35)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 64);
  g.fillStyle = '#eef3ff'; g.beginPath(); g.ellipse(48, 32, 7, 4, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(80, 32, 7, 4, 0, 0, 7); g.fill();
  return new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.25), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
}
export function bloodHand(p, x, y, z) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.fillStyle = 'rgba(179,22,44,0.92)';
  g.beginPath(); g.ellipse(64, 80, 26, 30, 0, 0, 7); g.fill();
  for (const [dx, h] of [[-24, 40], [-9, 52], [6, 54], [21, 46]]) { g.beginPath(); g.roundRect(64 + dx - 6, 80 - 26 - h, 12, h + 10, 6); g.fill(); }
  g.beginPath(); g.roundRect(30, 76, 14, 34, 7); g.fill(); g.fillRect(56, 104, 6, 24); g.fillRect(72, 106, 5, 18);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(0.45, 0.45), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  m.position.set(x, y, z); p.add(m); return m;
}
export function fields(p) {   // daytime countryside outside the coach (x < -1.7), slides along z
  const g = grp(p);
  box(g, 0x6cc46a, -60, -1.2, -200, -1.8, -1.0, 200, { ink: false });
  box(g, 0x4ea84c, -60, -1.0, -200, -12, -0.95, 200, { ink: false });
  for (let z = -200; z < 200; z += 9) {
    const x = -6 - ((z * 37) % 17 + 17) % 17;
    cyl(g, 0x6b4a2e, x, 0.2, z, 0.12, 2.4, 'y', 6);
    const crown = new THREE.Mesh(new THREE.SphereGeometry(1.2, 10, 8), mat(0x3a9a4a)); crown.position.set(x, 2.0, z); g.add(ink(crown, 50));
  }
  for (let z = -200; z < 200; z += 14) { cyl(g, 0x5a5a66, -3.0, 1.2, z, 0.06, 4.4, 'y', 6); }
  return g;
}

export function rails(p) {
  const g = grp(p); box(g, 0x151a2a, -80, -1.0, -3, 80, -0.85, 1.8, { ink: false });
  for (const z of [-0.75, 0.75]) box(g, 0x8a93a8, -80, -0.85, z - 0.04, 80, -0.78, z + 0.04);
  for (let x = -80; x < 80; x += 0.7) box(g, 0x3a2a22, x - 0.12, -0.9, -1.2, x + 0.12, -0.84, 1.2, { ink: false });
  return g;
}

export function project(v) { // world -> 1920x1080 page coords + metres-per-pixel scale
  const p = new THREE.Vector3(v[0], v[1], v[2]).project(camera);
  const up = new THREE.Vector3(v[0], v[1] + 1.7, v[2]).project(camera);
  return { x: (p.x + 1) / 2 * W, y: (1 - p.y) / 2 * H, h: Math.abs((up.y - p.y) / 2 * H) };
}
export function setCam(pos, look, fov = 55, roll = 0) {
  camera.position.set(...pos); camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(...look); camera.rotateZ(roll);
}
export function render() { renderer.render(scene, camera); }
export { THREE, platform, glowSprite, mat, grp };
