// ठंडा बुर्ज — चार साहिबज़ादे (Ep 22, Jayant's topic 20 Dec 2026). Vertical 1080×1920, 24 fps. Clean cartoon engine (from ep-20261130).
// Present-day frame (Ansh 8 + Dadaji); history only through symbols — Guru Ji, Mata Gujri Ji and the Sahibzade are never shown or voiced.
import { layer, clear, line, fill, dab, handCircle, smooth, CAM, BOIL, WMUL, STYLE, W, H, sx, sy } from './crayon.js';
import { group, clearGroup, part, tube } from './rig.js';
import { clamp, lerp, hash, ss, eio, eo, ei } from '/core/lib.js';
STYLE.clean = true;

const NOSUBS = new URLSearchParams(location.search).get('nosubs') === '1';
const K = { ink: '#1d1b22', bone: '#fbf8f1', cream: '#f3ead2', white: '#ffffff', grey: '#9a9aa3', dgrey: '#55555f',
  wood: '#b57f52', woodD: '#7d5434', red: '#e2412f', green: '#4f9a5a', leaf: '#7cc36e', yellow: '#f5c63c', note: '#ffe46b', pink: '#f29ab8', pinkL: '#fbd3e0', orange: '#ec8a3c',
  skin: '#e2ab88', skinM: '#d9a27f', skinO: '#c98d68', water: '#9fd0f0', gold: '#e2a92f', goldL: '#ffd76a', copper: '#b8693a', copperL: '#d98c5a',
  pitambar: '#f2b632', maroon: '#7a2340', stone: '#3c3a46', stoneL: '#5a5866', saffron: '#e8863a', mud: '#a8754a', nightSky: '#1b2142',
  navy: '#2e3d66', jeans: '#5b6472', coat: '#26252d', robe: '#1d1c23', kurta: '#efe2c4', gown: '#bfd8e8', court: '#8a5a3c', courtD: '#5e3b26', wall: '#e9dcc0' };
const PAPER = [0.965, 0.955, 0.93];
const pr = (t, a, b) => clamp((t - a) / (b - a));
const rect = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
const rrect = (x0, y0, x1, y1, r) => { const p = []; for (const [cx, cy, a0] of [[x1 - r, y0 + r, -Math.PI / 2], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, Math.PI / 2], [x0 + r, y0 + r, Math.PI]]) for (let i = 0; i <= 6; i++) { const a = a0 + i / 6 * Math.PI / 2; p.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } return p; };
const back1 = u => { u = clamp(u) - 1; return 1 + u * u * (2.8 * u + 1.8); };
const oval = (cx, cy, rx, ry, n = 32) => Array.from({ length: n }, (_, i) => { const a = i / n * Math.PI * 2; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });

// ——— text: Devanagari needs whole words; reveal = clip wiping left → right ———
function wtext(L, str, x, y, o = {}) {
  const g = L.g, scr = !!o.screen, size = (o.size || 40) * (scr ? 1 : CAM.s);
  const st = BOIL.step, ba = BOIL.amp * (o.boil ?? 1), seed = o.seed || 1;
  g.save(); g.font = `${o.weight || 400} ${size}px Kalam`; g.textBaseline = 'alphabetic';
  const words = str.split(' '), sp = g.measureText(' ').width, wd = words.map(w => g.measureText(w).width);
  const tw = wd.reduce((a, b) => a + b, 0) + sp * (words.length - 1);
  g.translate(scr ? x : sx(x), scr ? y : sy(y)); if (o.rot) g.rotate(o.rot);
  let cx = o.align === 'left' ? 0 : -tw / 2;
  const rv = o.reveal ?? 1; if (rv <= 0) { g.restore(); return tw; }
  if (rv < 1) { g.beginPath(); g.rect(cx - 12, -size * 1.6, (tw + 24) * rv, size * 2.6); g.clip(); }
  g.fillStyle = o.col || K.bone; g.strokeStyle = o.col || K.bone;
  words.forEach((w, i) => {
    const jx = (hash(seed + i * 3.3 + st * 1.1) - .5) * 1.8 * ba, jy = (hash(seed + i * 7.1 + st * 2.3) - .5) * 1.8 * ba;
    const r = (hash(seed + i * 1.9) - .5) * 0.04 * (o.tilt ?? 1);
    g.save(); g.translate(cx + wd[i] / 2 + jx, jy); g.rotate(r);
    g.globalAlpha = o.p ?? 1;
    if (o.outline) { g.lineWidth = o.outline; g.strokeStyle = K.ink; g.lineJoin = 'round'; g.strokeText(w, -wd[i] / 2, 0); g.strokeStyle = o.col || K.bone; }
    g.fillText(w, -wd[i] / 2, 0);
    g.restore(); cx += wd[i] + sp;
  });
  g.restore(); return tw;
}
function poly(L, pts, col, p = 0.85, o = {}) { fill(L, pts, { col, p, gap: o.gap ?? 9, w: o.w ?? 10, ang: o.ang ?? 0.6, seed: o.seed ?? 1, boil: o.boil ?? 0.3, over: o.over ?? 4 }); }
function edge(L, pts, col, w = 4, p = 0.6, sd = 1, closed = true) { line(L, closed ? [...pts, pts[0]] : pts, { w, col, p, seed: sd, boil: 0.5 }); }

function ik(sh, hd, L1, L2, side, down) {
  let dx = hd[0] - sh[0], dy = hd[1] - sh[1]; let d = Math.hypot(dx, dy); const mx = L1 + L2 - 1;
  let tgt = hd; if (d > mx) { tgt = [sh[0] + dx / d * mx, sh[1] + dy / d * mx]; dx = tgt[0] - sh[0]; dy = tgt[1] - sh[1]; d = mx; }
  d = Math.max(d, 1e-3);
  const a = Math.atan2(dy, dx), B = Math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1));
  const e1 = [sh[0] + Math.cos(a + B) * L1, sh[1] + Math.sin(a + B) * L1], e2 = [sh[0] + Math.cos(a - B) * L1, sh[1] + Math.sin(a - B) * L1];
  const score = down ? e => e[1] : e => side * e[0];
  return [score(e1) > score(e2) ? e1 : e2, tgt];
}
// Expressive face (23 Nov, Jayant: "cartoon mein emotions ho"): almond eyes with iris + highlights, lids that droop, thick brows,
// filled mouths, blush, real tear streams. eyes: open | sad | teary | half | calm (closed, peaceful) | closed | squeeze (crying hard) | happy | pop | shut(=squeeze)
// brows: flat | worried | sad | angry | up | calm. mouth: small | smile | grin | open | o | sad | cry | flat | wavy | knowing | yell
function face(C, tp, s, sd) {
  const e = s.exp, lk = s.look || [0, 0], ey = -2, skinC = s.skinC || K.skin, ink = K.ink, lidCol = s.lidCol || ink;
  const eyes = e.eyes === 'shut' ? 'squeeze' : e.eyes, fem = s.fem;
  const W = 13, Hh = 9.5;
  for (const sg of [-1, 1]) {
    const cx = sg * 20, X = u => cx + sg * u;   // u > 0 = outer side
    const alm = [[X(-W), ey + 1], [X(-W * 0.45), ey - Hh], [X(W * 0.35), ey - Hh * 1.05], [X(W), ey - Hh * 0.15], [X(W * 0.55), ey + Hh * 0.75], [X(-W * 0.4), ey + Hh * 0.8]];
    if (eyes === 'calm' || eyes === 'closed') {
      line(C.l, tp(smooth([[X(-W), ey], [cx, ey + 5], [X(W), ey]], 5, false)), { w: 5, col: lidCol, seed: sd + 30 + sg });
      if (fem) line(C.l, tp([[X(W - 1), ey], [X(W + 6), ey - 3]]), { w: 3.5, col: lidCol, seed: sd + 31 + sg });
    } else if (eyes === 'happy') {
      line(C.l, tp(smooth([[X(-W), ey + 3], [cx, ey - 7], [X(W), ey + 3]], 5, false)), { w: 5.5, col: lidCol, seed: sd + 30 + sg });
    } else if (eyes === 'squeeze') {
      line(C.l, tp([[X(-W), ey - 6], [X(W * 0.6), ey + 1], [X(-W * 0.9), ey + 7]]), { w: 5.5, col: lidCol, seed: sd + 30 + sg });
    } else if (eyes === 'pop') {
      part(C, tp(handCircle(cx, ey, 14, sd + 26 + sg, 0, 18)), { col: K.white, p: 1, gap: 3, w: 5, seed: sd + 27 + sg }, { w: 4, col: ink, seed: sd + 28 + sg });
      dab(C.l, ...tp([[cx + lk[0] * 4, ey + lk[1] * 4]])[0], 4.5, { col: ink, p: 1, seed: sd + 32 + sg });
    } else {
      part(C, tp(smooth(alm, 4)), { col: K.white, p: 1, gap: 3, w: 5, seed: sd + 26 + sg }, null);
      const ic = tp([[cx + lk[0] * 5, ey + 1 + lk[1] * 3]])[0], kk = Math.abs(tp([[1, 0]])[0][0] - tp([[0, 0]])[0][0]);
      dab(C.l, ic[0], ic[1], 8.2 * kk, { col: s.iris || '#4a2c18', p: 1, gap: 2.5, w: 4, seed: sd + 32 + sg });
      dab(C.l, ic[0], ic[1], 4.6 * kk, { col: '#140b07', p: 1, gap: 2, w: 3, seed: sd + 33 + sg });
      dab(C.l, ic[0] + 2.6 * kk, ic[1] - 3.2 * kk, 2.6 * kk, { col: K.white, p: 1, gap: 1.2, w: 2.5, seed: sd + 34 + sg });
      dab(C.l, ic[0] - 2.4 * kk, ic[1] + 2.6 * kk, 1.3 * kk, { col: K.white, p: 1, gap: 1, w: 2, seed: sd + 35 + sg });
      // lids: sad = outer side droops, half = flat heavy lid, teary = sad + wet line
      let lid = null;
      if (eyes === 'sad' || eyes === 'teary') lid = [[X(-W - 2), ey - Hh * 1.0], [X(W + 2), ey - Hh * 0.4]];
      if (eyes === 'half') lid = [[X(-W - 2), ey - Hh * 0.15], [X(W + 2), ey - Hh * 0.15]];
      if (lid) {
        part(C, tp([[X(-W - 4), ey - Hh - 8], [X(W + 4), ey - Hh - 8], lid[1], lid[0]]), { col: skinC, p: 1, gap: 6, w: 8, seed: sd + 36 + sg }, null);
        line(C.l, tp(lid), { w: 5.5, col: lidCol, seed: sd + 37 + sg });
      } else line(C.l, tp(smooth(alm.slice(0, 4), 4, false)), { w: 5.5, col: lidCol, seed: sd + 37 + sg });
      if (eyes === 'teary') { line(C.l, tp(smooth([[X(-W * 0.6), ey + Hh * 0.55], [cx, ey + Hh * 0.8], [X(W * 0.5), ey + Hh * 0.6]], 4, false)), { w: 4, col: '#bfe6ff', seed: sd + 38 + sg }); dab(C.l, ic[0] - 2 * kk, ic[1] - 1 * kk, 1.8 * kk, { col: K.white, p: 1, seed: sd + 39 + sg }); }
      if (fem) line(C.l, tp([[X(W - 1), ey - Hh * 0.2], [X(W + 7), ey - Hh * 0.8]]), { w: 3.5, col: lidCol, seed: sd + 31 + sg });
    }
    // brows: [inner y, outer y]
    const bw = { flat: [-25, -25], worried: [-33, -22], sad: [-33, -21], angry: [-19, -30], up: [-35, -33], calm: [-27, -26], down: [-20, -26] }[e.brows || 'flat'] || [-25, -25];
    part(C, tp(smooth([[sg * 7, bw[0] + 2], [sg * 18, (bw[0] + bw[1]) / 2 - 3], [sg * 31, bw[1] + 1], [sg * 30, bw[1] + 4], [sg * 18, (bw[0] + bw[1]) / 2 + 2], [sg * 7, bw[0] + 6]], 3)), { col: s.browCol || '#2a1d18', p: 1, gap: 3, w: 4, seed: sd + 40 + sg }, null);
  }
  line(C.l, tp(smooth([[-2, 6], [3, 13], [-3, 15]], 4, false)), { w: 3, col: '#9a5f45', seed: sd + 44 });   // nose
  if (['happy', 'squeeze', 'teary'].includes(eyes) || ['grin', 'cry'].includes(e.mouth) || s.blush) for (const sg of [-1, 1]) dab(C.l, ...tp([[sg * 31, 15]])[0], 8 * Math.abs(tp([[1, 0]])[0][0] - tp([[0, 0]])[0][0]), { col: '#ef8a8a', p: 0.45, seed: sd + 45 + sg, sq: 0.6 });
  const m = e.mouth, MO = { col: '#6b2323', p: 1, gap: 3, w: 5, seed: sd + 50 }, ML = { w: 4, col: ink, seed: sd + 51 };
  if (m === 'open') part(C, tp(smooth([[-11, 24], [11, 24], [8, 33], [0, 35], [-8, 33]], 3)), MO, ML);
  else if (m === 'yell') part(C, tp(smooth([[-15, 20], [15, 20], [12, 37], [0, 41], [-12, 37]], 3)), MO, ML);
  else if (m === 'cry') { part(C, tp(smooth([[-17, 31], [-9, 23], [0, 25], [9, 23], [17, 31], [11, 39], [0, 41], [-11, 39]], 3)), MO, ML); part(C, tp(smooth([[-8, 37], [0, 34], [8, 37], [0, 40]], 3)), { col: '#e0767a', p: 1, seed: sd + 52 }, null); line(C.l, tp([[-8, 25.5], [8, 25.5]]), { w: 3.5, col: K.white, seed: sd + 53 }); }
  else if (m === 'grin') { part(C, tp(smooth([[-15, 21], [15, 21], [9, 32], [0, 35], [-9, 32]], 3)), MO, ML); line(C.l, tp([[-11, 23.5], [11, 23.5]]), { w: 4, col: K.white, seed: sd + 54 }); dab(C.l, ...tp([[0, 31]])[0], 4, { col: '#e0767a', p: 1, seed: sd + 55 }); }
  else if (m === 'o') part(C, tp(handCircle(0, 28, 6.5, sd + 56, 0, 14)), MO, ML);
  else if (m === 'flat') line(C.l, tp([[-9, 27], [9, 27]]), { w: 4, col: ink, seed: sd + 57 });
  else if (m === 'wavy') line(C.l, tp([[-12, 28], [-6, 24], [0, 29], [6, 24], [12, 28]]), { w: 4, col: ink, seed: sd + 57 });
  else if (m === 'sad') { line(C.l, tp(smooth([[-12, 31], [0, 25], [12, 31]], 5, false)), { w: 4.5, col: ink, seed: sd + 58 }); line(C.l, tp([[-4, 34], [4, 34]]), { w: 2.5, col: '#9a5f45', seed: sd + 59 }); }
  else if (m === 'smile') line(C.l, tp(smooth([[-13, 22], [0, 31], [13, 22]], 5, false)), { w: 4.5, col: ink, seed: sd + 58 });
  else if (m === 'knowing') line(C.l, tp(smooth([[-12, 25], [2, 30], [14, 21]], 5, false)), { w: 4.5, col: ink, seed: sd + 58 });
  else line(C.l, tp(smooth([[-6, 26], [0, 29], [6, 26]], 5, false)), { w: 4, col: ink, seed: sd + 58 });
  if (s.tears) {   // tear streams down both cheeks + falling drops
    const sq = eyes === 'squeeze';
    for (const sg of [-1, 1]) {
      const x0 = sg * (sq ? 22 : 24), y0 = ey + 8;
      line(C.l, tp(smooth([[x0, y0], [x0 + sg * 3, y0 + 18], [x0 + sg * 1, y0 + 34], [x0 + sg * 4, y0 + 46]], 4, false)), { w: 5, col: '#9fd8ff', p: 0.95, seed: sd + 60 + sg });
      const u = ((s.t || 0) * 1.3 + (sg > 0 ? 0.45 : 0)) % 1;
      dab(C.l, ...tp([[x0 + sg * 4, y0 + 48 + 40 * u]])[0], 4.5 * Math.abs(tp([[1, 0]])[0][0] - tp([[0, 0]])[0][0]), { col: '#9fd8ff', p: 1 - u, seed: sd + 62 + sg });
    }
  }
}

// ——— layers ———
const BG = { f: layer(), l: layer() }, GLOW = layer(), PE = group(), PROP = group(), FG = group(), FX = layer(), SUBK = layer(), SUBT = layer();

// ——— characters (Ep 10/11 cast: designs from Jayant's Gemini sheet, redrawn in our clean style) ———
const SPEC = {
  aarav: { top: K.navy, tee: K.white, collar: 1, len: 360, bottom: K.jeans, shoe: '#6b4a32', hair: 'curly', hairCol: '#2a1c16', skin: K.skinO, glasses: 1, iris: '#3a2414', sleeve: K.navy },
  meera: { fem: 1, top: K.coat, shirt: K.white, bands: 1, len: 350, bottom: '#2a2f36', shoe: K.ink, hair: 'long', hairCol: '#2b1d18', skin: K.skinM, bindi: 1, lineCol: '#5a5866' },
  papa: { top: K.kurta, len: 440, bottom: K.white, shoe: '#8a5a3a', hair: 'balding', hairCol: '#cfcbc4', moustache: '#dcd8d1', skin: K.skinO, browCol: '#bdb8b0', kurtaBtn: 1 },
  judge: { top: K.robe, shirt: K.white, bands: 1, len: 470, bottom: K.robe, shoe: K.ink, hair: 'side', hairCol: '#dad7d2', moustache: '#dad7d2', skin: K.skinM, browCol: '#c9c4bd', lineCol: '#5a5866' },
  khanna: { top: K.coat, shirt: K.white, bands: 1, len: 370, wide: 1.2, bottom: '#24232b', shoe: K.ink, hair: 'slick', hairCol: '#171214', moustache: '#171214', skin: K.skin, watch: 1, lineCol: '#5a5866' },
  aaravKid: { top: K.gown, gown: 1, len: 400, bottom: K.gown, shoe: K.skinO, hair: 'curly', hairCol: '#2a1c16', skin: K.skinO, glasses: 1, kid: 1 },
  meeraKid: { fem: 1, top: K.gown, gown: 1, len: 400, bottom: K.gown, shoe: K.skinM, hair: 'pigtails', hairCol: '#2b1d18', skin: K.skinM, kid: 1 },
};
function person3(C, s, sd) {
  const P0 = SPEC[s.kind], k = s.k ?? 1, hy = s.hy, hairCol = P0.hairCol || '#2a201e', wd = P0.wide || 1, hk = s.hk ?? (P0.kid ? 1.35 : 1);
  const P = (dx, dy) => [s.x + dx * k, hy + dy * k], tp = pts => pts.map(([a, b]) => P(a, b));
  const tw = pts => pts.map(([a, b]) => P(a * wd, b));
  const PH = (dx, dy) => [s.x + dx * k * hk, hy + dy * k * hk], th = pts => pts.map(([a, b]) => PH(a, b));
  WMUL.k = clamp(Math.sqrt(k), 0.45, 1.3);
  const lc = P0.lineCol || K.ink;
  const skinC = P0.skin, skin = { col: skinC, p: 1, gap: 7, w: 9, seed: sd + 1 }, O = (w, q, c = K.ink) => ({ w, col: c, seed: q, p: 0.9 });
  if (!s.seated && !s.bust) for (const [side, sg] of [['L', -1], ['R', 1]]) {   // legs
    const hip = P(sg * 24 * wd, 330), [kn, f] = ik(hip, s.feet[side], 178 * k, 178 * k, sg);
    part(C, tube([hip, kn, f], 44 * k * wd, 34 * k), { col: P0.bottom, p: 1, seed: sd + 2 + sg }, O(4, sd + 4 + sg, lc));
    part(C, smooth([[f[0] - 26 * k, f[1] - 10 * k], [f[0] + sg * 6 * k + 22 * k, f[1] - 12 * k], [f[0] + sg * 30 * k, f[1] + 4 * k], [f[0] - 22 * sg * k, f[1] + 10 * k]], 4), { col: P0.shoe, p: 1, seed: sd + 6 + sg }, O(4, sd + 8 + sg));
  }
  if (s.kneel) part(C, tp(smooth([[-70, 270], [70, 270], [120, 330], [116, 400], [-96, 404], [-84, 330]], 3)), { col: P0.bottom, p: 1, seed: sd + 168 }, O(4, sd + 169, lc));
  // hair behind the body
  if (P0.hair === 'long') part(C, th(smooth([[-58, -34], [-70, 30], [-78, 120], [-70, 210], [-82, 262], [-40, 276], [0, 250], [40, 276], [82, 262], [70, 210], [78, 120], [70, 30], [58, -34], [0, -72]].map(([a, b]) => [a, b > 0 && s.bust ? b * Math.min(1, ((s.bustL || 300) - 30) / 276) : b]), 4)), { col: hairCol, p: 1, seed: sd + 9 }, O(4, sd + 10));
  if (P0.hair === 'pigtails') for (const sg of [-1, 1]) { part(C, th(handCircle(sg * 60, 4, 22, sd + 11 + sg, 0, 18)), { col: hairCol, p: 1, seed: sd + 12 + sg }, O(4, sd + 13 + sg)); dab(C.l, ...PH(sg * 48, -6), 7 * k * hk, { col: K.red, p: 1, seed: sd + 14 + sg }); }
  if (P0.hair === 'bun') part(C, th(handCircle(0, -66, 30, sd + 11, 0, 20)), { col: hairCol, p: 1, seed: sd + 12 }, O(4, sd + 13));
  if (P0.hood) part(C, tw(smooth([[-60, 36], [-40, 14], [40, 14], [60, 36], [56, 96], [-56, 96]], 3)), { col: P0.hood, p: 1, seed: sd + 9 }, O(4, sd + 10, lc));
  const L = s.bust ? (s.bustL || 300) : P0.len;
  const y1 = Math.min(140, L - 40), y2 = Math.min(250, L - 25);
  part(C, tw(smooth([[-15, 48], [15, 48], [50, 62], [58, y1], [62, y2], [64, L - 10], [0, L], [-64, L - 10], [-62, y2], [-58, y1], [-50, 62]], 3)), { col: P0.top, p: 1, seed: sd + 14 }, O(5, sd + 15, lc));
  if (P0.tee) {   // open shirt over a white tee
    part(C, tw([[-24, 50], [24, 50], [22, L - 8], [-22, L - 8]]), { col: P0.tee, p: 1, seed: sd + 16 }, O(4, sd + 17));
    for (const sg of [-1, 1]) part(C, tw([[sg * 14, 46], [sg * 44, 60], [sg * 30, 96]]), { col: P0.top, p: 1, seed: sd + 18 + sg }, O(3.5, sd + 19 + sg));
  }
  if (P0.shirt) {   // coat / robe: white shirt V, lapels, advocate bands
    part(C, tw([[-22, 48], [22, 48], [0, 160]]), { col: P0.shirt, p: 1, seed: sd + 16 }, null);
    for (const sg of [-1, 1]) line(C.l, tw([[sg * 22, 50], [sg * 2, 160], [sg * 4, Math.min(230, L - 8)]]), { w: 4, col: lc, seed: sd + 18 + sg });
    if (P0.kind !== 'robe') for (const yy of [196, 246]) if (yy < L - 14) dab(C.l, ...P(0, yy), 5 * k, { col: '#6b6976', p: 1, seed: sd + 20 + yy });
    if (P0.bands) for (const sg of [-1, 1]) part(C, tw(rrect(sg > 0 ? 1 : -12, 54, sg > 0 ? 12 : -1, 104, 3)), { col: K.white, p: 1, seed: sd + 22 + sg }, O(2.5, sd + 24 + sg));
  }
  if (P0.stripes) for (let i = -2; i <= 2; i++) line(C.l, tw([[i * 22, 60], [i * 23, L - 12]]), { w: 4, col: P0.stripes, seed: sd + 30 + i });
  if (P0.pallu) part(C, tp(smooth([[-50, 58], [-26, 50], [50, 170], [60, Math.min(300, L - 10)], [34, Math.min(300, L - 10)], [-44, 120]], 4)), { col: P0.pallu, p: 1, seed: sd + 18 }, O(4, sd + 19));
  if (P0.hoodie) { for (const sg of [-1, 1]) line(C.l, tw([[sg * 12, 58], [sg * 14, 140]]), { w: 4, col: '#e9e6f0', seed: sd + 36 + sg }); if (!s.bust) line(C.l, tw([[-40, L - 110], [40, L - 110], [44, L - 40], [-44, L - 40], [-40, L - 110]]), { w: 3.5, col: '#5c5f70', seed: sd + 38 }); }
  if (P0.shawl) for (const sg of [-1, 1]) part(C, tw(smooth([[sg * 6, 50], [sg * 52, 58], [sg * 66, 150], [sg * 64, Math.min(330, L - 6)], [sg * 30, Math.min(336, L)], [sg * 26, 160]], 3)), { col: P0.shawl, p: 1, seed: sd + 32 + sg }, O(4, sd + 34 + sg));
  if (P0.kurtaBtn) { line(C.l, tw([[-16, 50], [0, 56], [16, 50]]), { w: 4, col: '#b9a77f', seed: sd + 16 }); for (let i = 0; i < 3; i++) dab(C.l, ...P(0, 78 + i * 32), 4.5 * k, { col: '#b9a77f', p: 1, seed: sd + 17 + i }); }
  if (P0.gown) for (let i = 0; i < 9; i++) dab(C.l, ...P(-40 + (i % 3) * 40, 110 + Math.floor(i / 3) * 80), 4 * k, { col: '#8fb3cb', p: 1, seed: sd + 16 + i });
  part(C, tp([[-11, 30], [11, 30], [12, 56], [-12, 56]]), skin, O(4, sd + 40));
  for (const sg of [-1, 1]) part(C, th(handCircle(sg * 50, 6, 11, sd + 41 + sg, 0, 16)), skin, O(4, sd + 43 + sg));
  part(C, th(handCircle(0, 0, 50, sd + 45, 0.06, 44)), skin, O(5, sd + 46));
  // hair on top of the head
  if (P0.hair === 'short') part(C, th(smooth([[-54, -2], [-54, -42], [-34, -64], [-4, -72], [30, -66], [52, -46], [55, -4], [46, -28], [28, -40], [-6, -44], [-30, -36], [-46, -20]], 4)), { col: hairCol, p: 1, seed: sd + 54 }, O(4, sd + 55));
  if (P0.hair === 'balding' || P0.hair === 'side') { for (const sg of [-1, 1]) part(C, th(smooth([[sg * 56, 6], [sg * 58, -30], [sg * 44, -48], [sg * 38, -30], [sg * 46, -10]], 4)), { col: hairCol, p: 1, seed: sd + 54 + sg }, O(3.5, sd + 56 + sg)); if (P0.hair === 'side') part(C, th(smooth([[-40, -46], [-10, -60], [30, -56], [44, -44], [10, -50], [-24, -44]], 4)), { col: hairCol, p: 1, seed: sd + 58 }, O(3, sd + 59)); else line(C.l, th(smooth([[-30, -52], [-8, -46], [8, -52]], 4, false)), { w: 3, col: '#b07a5c', seed: sd + 59 }); }
  if (P0.hair === 'slick') { part(C, th(smooth([[-54, -4], [-56, -44], [-30, -68], [10, -72], [44, -60], [56, -30], [55, -6], [46, -30], [20, -46], [-14, -50], [-40, -36]], 4)), { col: hairCol, p: 1, seed: sd + 54 }, O(4, sd + 55)); line(C.l, th(smooth([[-30, -58], [0, -64], [30, -58]], 4, false)), { w: 4, col: '#6b6470', seed: sd + 56 }); }
  if (P0.hair === 'curly') {
    const pts = []; for (let i = 0; i <= 18; i++) { const a = Math.PI * (0.96 + 1.08 * i / 18), r = 60 + (i % 2 ? 11 : 0); pts.push([Math.cos(a) * r, Math.sin(a) * r * 1.02 - 4]); }
    part(C, th(smooth([...pts, [50, -14], [34, -34], [16, -38], [0, -46], [-16, -38], [-34, -36], [-50, -16]], 3)), { col: hairCol, p: 1, seed: sd + 54 }, O(4, sd + 55));
    for (const [cx, cy, r] of [[-22, -42, 11], [2, -48, 12], [24, -40, 10]]) part(C, th(handCircle(cx, cy, r, sd + 57 + cx, 0, 14)), { col: hairCol, p: 1, seed: sd + 58 + cx }, O(3, sd + 59 + cx));
  }
  if (P0.hair === 'long') {
    part(C, th(smooth([[-56, 14], [-58, -38], [-36, -64], [0, -72], [36, -64], [58, -38], [56, 14], [48, -14], [26, -34], [2, -46], [-2, -46], [-26, -34], [-48, -14]], 4)), { col: hairCol, p: 1, seed: sd + 54 }, O(4, sd + 55));
    for (const sg of [-1, 1]) part(C, th(smooth([[sg * 58, -20], [sg * 46, -16], [sg * 44, 30], [sg * 50, 70], [sg * 64, 56], [sg * 62, 10]], 4)), { col: hairCol, p: 1, seed: sd + 60 + sg }, O(3.5, sd + 62 + sg));
  }
  if (P0.hair === 'pagri') {   // Sikh turban: wider than the head, peaked front, crossing folds
    const pc = P0.pagriCol, pd = P0.pagriD;
    part(C, th(smooth([[-62, -2], [-70, -46], [-58, -88], [-26, -112], [12, -116], [48, -100], [70, -62], [66, -2], [34, -16], [0, -28], [-32, -16]], 4)), { col: pc, p: 1, seed: sd + 54 }, O(5, sd + 55));
    for (let i = 0; i < 3; i++) { line(C.l, th(smooth([[-58 + i * 6, -14 - i * 18], [-10, -54 - i * 18], [40 + i * 4, -96 - i * 4]], 4, false)), { w: 4, col: pd, seed: sd + 56 + i }); line(C.l, th(smooth([[60 - i * 6, -14 - i * 18], [12, -56 - i * 18], [-34 - i * 4, -98 - i * 4]], 4, false)), { w: 4, col: pd, seed: sd + 60 + i }); }
    line(C.l, th(smooth([[-34, -14], [0, -28], [34, -14]], 4, false)), { w: 3, col: '#e9e2d0', seed: sd + 64 });   // thin under-cloth line (fifty)
  }
  if (P0.hair === 'patka') {   // kid's patka: cloth over the hair, a round knot on top
    const pc = P0.patkaCol, pd = P0.patkaD;
    part(C, th(handCircle(0, -78, 26, sd + 54, 0, 20)), { col: pc, p: 1, seed: sd + 55 }, O(4, sd + 56));
    part(C, th(smooth([[-56, 2], [-58, -40], [-36, -66], [0, -74], [36, -66], [58, -40], [56, 2], [40, -12], [0, -20], [-40, -12]], 4)), { col: pc, p: 1, seed: sd + 57 }, O(4, sd + 58));
    for (let i = 0; i < 2; i++) line(C.l, th(smooth([[-50, -20 - i * 18], [0, -44 - i * 14], [50, -20 - i * 18]], 4, false)), { w: 3.5, col: pd, seed: sd + 59 + i });
    line(C.l, th([[-8, -96], [8, -60]]), { w: 3.5, col: pd, seed: sd + 61 });
  }
  if (P0.hair === 'joora') {   // hair pulled up into a topknot covered with a small white rumal
    part(C, th(smooth([[-54, 0], [-54, -42], [-30, -64], [0, -70], [30, -64], [54, -42], [54, 0], [44, -24], [24, -36], [0, -40], [-24, -36], [-44, -24]], 4)), { col: hairCol, p: 1, seed: sd + 54 }, O(4, sd + 55));
    part(C, th(handCircle(0, -74, 24, sd + 56, 0, 18)), { col: K.white, p: 1, seed: sd + 57 }, O(4, sd + 58));
    line(C.l, th([[-20, -64], [20, -64]]), { w: 3.5, col: '#c9c6cf', seed: sd + 59 });
  }
  if (P0.hair === 'pigtails') part(C, th(smooth([[-54, 0], [-54, -42], [-30, -64], [0, -70], [30, -64], [54, -42], [54, 0], [44, -24], [24, -36], [2, -44], [-2, -44], [-24, -36], [-44, -24]], 4)), { col: hairCol, p: 1, seed: sd + 54 }, O(4, sd + 55));
  if (P0.beard) {   // full beard (Sikh elder): under the face features, from the ears round the chin
    part(C, th(smooth([[-52, -6], [-56, 30], [-46, 74], [-26, 104], [0, 116], [26, 104], [46, 74], [56, 30], [52, -6], [40, 10], [30, 34], [14, 40], [0, 38], [-14, 40], [-30, 34], [-40, 10]], 4)), { col: P0.beard, p: 1, seed: sd + 63 }, O(4, sd + 64, '#8f8a84'));
    for (let i = 0; i < 5; i++) line(C.l, th(smooth([[-30 + i * 15, 52], [-32 + i * 16, 80], [-26 + i * 13, 100]], 4, false)), { w: 2.5, col: '#c9c4bc', seed: sd + 65 + i });
  }
  face(C, th, { ...s, look: s.look || [0, 0], browCol: P0.browCol, skinC, fem: P0.fem, iris: P0.iris }, sd);
  if (P0.moustache) part(C, th(smooth([[-28, 14], [0, 7], [28, 14], [22, 21], [0, 15], [-22, 21]], 4)), { col: P0.moustache, p: 1, seed: sd + 66 }, O(3, sd + 67));
  if (P0.hair === 'bun') part(C, th(smooth([[-55, 2], [-52, -40], [-30, -62], [0, -66], [30, -62], [52, -40], [55, 2], [44, -24], [20, -36], [0, -38], [-20, -36], [-44, -24]], 5)), { col: hairCol, p: 1, seed: sd + 50 }, O(4, sd + 51));
  if (P0.hair === 'sweep') part(C, th(smooth([[-55, 0], [-58, -40], [-40, -66], [-4, -76], [36, -70], [58, -46], [56, -4], [46, -30], [26, -46], [0, -40], [-20, -54], [-42, -34]], 4)), { col: hairCol, p: 1, seed: sd + 54 }, O(4, sd + 55));
  if (P0.stubble) for (let i = 0; i < 18; i++) { const a = Math.PI * (0.15 + 0.7 * i / 17); dab(C.l, ...PH(Math.cos(a) * 40, 6 + Math.sin(a) * 36), 2.2 * k * hk, { col: '#6b5246', p: 0.7, seed: sd + 80 + i }); }
  if (P0.phones) { line(C.l, th(smooth([[-44, 46], [-20, 66], [20, 66], [44, 46]], 4, false)), { w: 7, col: '#2c2e3a', seed: sd + 85 }); for (const sg of [-1, 1]) part(C, th(rrect(sg * 46 - 16, 36, sg * 46 + 16, 74, 10)), { col: '#2c2e3a', p: 1, seed: sd + 86 + sg }, O(3, sd + 88 + sg)); }
  if (s.mark) { part(C, tp(rrect(-36, 86, 36, 114, 6)), { col: '#2a1416', p: 0.92, seed: sd + 90 }, null); digits(C.l, s.mark, ...P(0, 100), 19 * k, '#ff4a4a', { glow: 1 }); }
  if (P0.glasses) { for (const sg of [-1, 1]) line(C.l, th(handCircle(sg * 20, -2, 17, sd + 68 + sg, 0.08, 24)), { w: 4, col: '#3b2a22', seed: sd + 69 + sg }); line(C.l, th([[-4, -4], [4, -4]]), { w: 3.5, col: '#3b2a22', seed: sd + 71 }); if (s.glint) for (const sg of [-1, 1]) line(C.l, th([[sg * 20 - 8, -10], [sg * 20 - 2, -16]]), { w: 3, col: K.white, seed: sd + 72 + sg }); }
  if (P0.bindi) dab(C.l, ...PH(0, -24), 4 * k * hk, { col: K.red, p: 1, seed: sd + 74 });
  if (s.sweat) dab(C.l, ...PH(58, -24 + 18 * ((s.t * 1.4) % 1)), 7 * k, { col: K.water, p: 1, seed: sd + 79 });
  const arms = {};
  if (!s.bust || s.hands) {
    for (const [side, sg] of [['L', -1], ['R', 1]]) {
      const shp = P(sg * 46 * wd, 68), [el, hd] = ik(shp, s.hands[side], 118 * k, 110 * k, sg, s.elbowDown || (s.pose && s.pose[side] === 'flat')); arms[side] = hd; arms['e' + side] = el;
      part(C, tube([el, hd], 24 * k, 20 * k), skin, O(4, sd + 100 + sg));
      part(C, tube([shp, el, [lerp(el[0], hd[0], P0.tee ? 0.25 : 0.5), lerp(el[1], hd[1], P0.tee ? 0.25 : 0.5)]], 32 * k, 26 * k), { col: P0.sleeve || P0.top, p: 1, seed: sd + 102 + sg }, O(4, sd + 104 + sg, lc));
    }
    for (const side of ['L', 'R']) hand(C, arms['e' + side], arms[side], k, skin, skinC, (s.pose && s.pose[side]) || 'open', side === 'L' ? -1 : 1, sd + 110 + (side === 'L' ? 0 : 20));
    if (P0.watch) wristBand(C, arms, 'L', 'gold', k);
  }
  WMUL.k = 1;
  arms.k = k; s.head = PH(0, 0); return arms;
}

// ——— hands with real fingers (Jayant, 25 Nov: "haatho ki ungaliya") ———
// pose: open (relaxed) | spread (scared / waving) | fist | point | grip (holding something) | flat (palm on mouth)
function hand(C, el, hd, k, skin, skinC, pose, sg, sd) {
  let dx = hd[0] - el[0], dy = hd[1] - el[1]; const d = Math.hypot(dx, dy) || 1; dx /= d; dy /= d;
  const ang = Math.atan2(dy, dx), O = q => ({ w: 3.5, col: K.ink, seed: q, p: 0.9 });
  const at = (a, r) => [hd[0] + Math.cos(ang + a) * r * k, hd[1] + Math.sin(ang + a) * r * k];
  const spec = { open: [[-0.3, 38], [-0.1, 43], [0.1, 42], [0.3, 35]], spread: [[-0.75, 40], [-0.26, 46], [0.22, 45], [0.66, 37]], fist: [[-0.3, 14], [-0.1, 15], [0.1, 15], [0.3, 14]],
    point: [[-0.3, 14], [-0.04, 48], [0.12, 15], [0.3, 14]], grip: [[-0.3, 22], [-0.1, 24], [0.1, 24], [0.3, 21]], flat: [[-0.17, 42], [-0.06, 46], [0.06, 45], [0.17, 40]] }[pose] || [];
  const fw = 9.5 * k, base = 10;
  spec.forEach(([a, L], i) => { const b = at(a * 0.6, base), tip = at(a, base + L); part(C, tube([b, tip], fw * 1.05, fw * 0.9), skin, O(sd + i)); });
  const ta = pose === 'spread' ? 1.25 : pose === 'fist' || pose === 'grip' ? 0.9 : 1.05, tl = pose === 'fist' ? 16 : 28;   // thumb on the inner side
  part(C, tube([at(-sg * 0.9, 6), at(-sg * ta, 6 + tl)], fw * 1.15, fw), skin, O(sd + 6));
  part(C, smooth([at(Math.PI - 0.55, 20), at(-1.3, 16), at(-0.45, 19), at(0.45, 19), at(1.3, 16), at(Math.PI + 0.55, 20)], 4), skin, O(sd + 8));   // the palm, over the finger roots
  if (pose === 'fist' || pose === 'grip') for (let i = 0; i < 3; i++) line(C.l, [at(-0.28 + i * 0.28, 14), at(-0.2 + i * 0.28, 20)], { w: 2.5, col: '#9a5f45', seed: sd + 10 + i });
}
const AH = 680;
function stand(kind, x, gy, k, t, o = {}) {
  const hy = gy - AH * k - (SPEC[kind].kid ? 18 * k : 0);
  return { kind, t, x, gy, k, hy, hk: o.hk, feet: o.feet || { L: [x - 42 * k, gy], R: [x + 42 * k, gy] }, hands: o.hands || { L: [x - 78 * k, hy + 320 * k], R: [x + 78 * k, hy + 320 * k] }, exp: o.exp || { eyes: 'open', brows: 'flat', mouth: 'small' }, look: o.look || [0, 0], sweat: o.sweat, tears: o.tears, blush: o.blush, glint: o.glint, pose: o.pose, elbowDown: o.elbowDown, mark: o.mark };
}
function seat(kind, x, t, o = {}) {
  const k = o.k ?? 1, hy = o.hy ?? 2010, gy = hy + 600;
  return { kind, t, x, gy, k, hy, hk: o.hk, seated: 1, kneel: o.kneel, feet: { L: [x - 40, gy], R: [x + 40, gy] }, hands: o.hands || { L: [x - 90 * k, hy + 300 * k], R: [x + 90 * k, hy + 300 * k] }, exp: o.exp || { eyes: 'open', brows: 'flat', mouth: 'smile' }, look: o.look || [0, 0], sweat: o.sweat, tears: o.tears, blush: o.blush, glint: o.glint, pose: o.pose, elbowDown: o.elbowDown, mark: o.mark };
}
function bust(kind, x, hy, k, t, o = {}) { return { kind, t, x, hy, k, hk: o.hk, bust: 1, bustL: o.L || 300, hands: o.hands, exp: o.exp || { eyes: 'open', brows: 'flat', mouth: 'smile' }, look: o.look || [0, 0], sweat: o.sweat, tears: o.tears, blush: o.blush, glint: o.glint, pose: o.pose, elbowDown: o.elbowDown, mark: o.mark }; }
function talking(t, a, b) { return t > a && t < b && BOIL.step % 3 ? 'open' : 'small'; }

// ——— the word meter ———
const BAND = { cyan: ['#47e8f0', '#0f3a44'], red: ['#ff4a4a', '#4a0f12'], green: ['#4cf08a', '#0f3f22'], off: ['#55555f', '#1f1f26'], gold: [K.gold, K.goldL] };
function sglow(x, y, r, col, a, sd = 1) { for (let i = 0; i < 4; i++) poly(GLOW, handCircle(x, y, r * (1 - i * 0.2), sd + i, 0, 30), col, a * 0.32, { seed: sd + i }); }
function fxGlow(x, y, r, col, a, sd = 1) { for (let i = 0; i < 3; i++) dab(FX, x, y, r * (1 - i * 0.28), { col, p: a * 0.3, seed: sd + i }); }
function wristBand(C, arms, side, state, k = arms.k || 1, blink = 1) {   // the band on a forearm (full-body shots)
  const e = arms['e' + side], h = arms[side]; if (!e) return;
  const dx = h[0] - e[0], dy = h[1] - e[1], d = Math.hypot(dx, dy) || 1, ux = dx / d, uy = dy / d, nx = -uy, ny = ux;
  const c = [lerp(e[0], h[0], 0.72), lerp(e[1], h[1], 0.72)], hl = 13 * k, hw = 17 * k;
  const q = (a, b) => [c[0] + ux * a + nx * b, c[1] + uy * a + ny * b];
  if (state === 'gold') { part(C, [q(-hl, -hw), q(hl, -hw), q(hl, hw), q(-hl, hw)], { col: K.gold, p: 1, seed: 901 }, { w: 3, col: K.ink, seed: 902 }); return; }
  part(C, [q(-hl, -hw), q(hl, -hw), q(hl, hw), q(-hl, hw)], { col: '#2a2a33', p: 1, seed: 903 }, { w: 3, col: K.ink, seed: 904 });
  const [lit] = BAND[state]; poly(C.l, [q(-hl * 0.6, -hw * 0.55), q(hl * 0.6, -hw * 0.55), q(hl * 0.6, hw * 0.55), q(-hl * 0.6, hw * 0.55)], lit, blink, { seed: 905 });
  if (blink > 0.05) fxGlow(c[0], c[1], 34 * k, lit, blink, 906);
}
function digits(L, str, x, y, size, col, o = {}) {   // digital numbers (world coords unless o.screen)
  const g = L.g, scr = !!o.screen, sz = size * (scr ? 1 : CAM.s);
  g.save(); g.font = `700 ${sz}px "DejaVu Sans Mono", monospace`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.translate(scr ? x : sx(x), scr ? y : sy(y)); if (o.rot) g.rotate(o.rot);
  if (o.glow) { g.shadowColor = col; g.shadowBlur = sz * 0.35; }
  g.globalAlpha = o.p ?? 1; g.fillStyle = col; g.fillText(str, 0, 0); g.restore();
}
function fmt(n) { if (n < 10000) return String(Math.max(0, Math.round(n))).padStart(4, '0'); const s = String(Math.round(n)); const last3 = s.slice(-3), rest = s.slice(0, -3); return rest.replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + last3; }
function bandBig(C, x, y, s, value, state, o = {}) {   // close-up of a wrist with the band (world coords; forearm left→right)
  const skinC = o.skin || K.skinM, sd = o.sd || 950;
  const f = o.flip ? -1 : 1;
  if (!o.noArm) {
    const hx = x + f * 470 * s, hy2 = y - 14 * s;
    for (let i = 0; i < 4; i++) part(C, tube([[hx + f * 40 * s, hy2 - 60 * s + i * 40 * s], [hx + f * 120 * s, hy2 - 66 * s + i * 42 * s]], 40 * s, 34 * s), { col: skinC, p: 1, seed: sd + 20 + i }, { w: 4, col: K.ink, seed: sd + 24 + i });
    part(C, smooth([[hx - f * 60 * s, hy2 - 90 * s], [hx + f * 70 * s, hy2 - 96 * s], [hx + f * 110 * s, hy2 - 20 * s], [hx + f * 80 * s, hy2 + 90 * s], [hx - f * 60 * s, hy2 + 86 * s]], 4), { col: skinC, p: 1, seed: sd + 28 }, { w: 5, col: K.ink, seed: sd + 29 });
    part(C, tube([[x - f * 1300 * s, y + 40 * s], [x + f * 420 * s, y - 10 * s]], 200 * s, 165 * s), { col: skinC, p: 1, seed: sd }, { w: 5, col: K.ink, seed: sd + 1 });
    if (o.sleeve) part(C, tube([[x - f * 1500 * s, y + 44 * s], [x - f * 330 * s, y + 22 * s]], 240 * s, 225 * s), { col: o.sleeve, p: 1, seed: sd + 2 }, { w: 5, col: o.sleeveLine || K.ink, seed: sd + 3 }); }
  const [lit, dark] = BAND[state], bw = 210 * s, bh = 230 * s;
  part(C, rrect(x - bw / 2 - 30 * s, y - bh / 2 - 10 * s, x + bw / 2 + 30 * s, y + bh / 2 + 10 * s, 36 * s), { col: '#2a2a33', p: 1, seed: sd + 4 }, { w: 5, col: K.ink, seed: sd + 5 });
  const scr = rrect(x - bw / 2 - 10 * s, y - bh / 2 + 22 * s, x + bw / 2 + 10 * s, y + bh / 2 - 22 * s, 22 * s);
  part(C, scr, { col: dark, p: 1, seed: sd + 6 }, { w: 6, col: lit, seed: sd + 7 });
  const blink = o.blink ?? 1;
  if (blink > 0.05) sglow(x, y, (o.noArm ? 190 : 300) * s, lit, (o.noArm ? 0.45 : 0.7) * blink, sd + 8);
  const txt = typeof value === 'string' ? value : fmt(value), fs = (txt.length > 6 ? 300 / txt.length : 62) * s * (o.fs || 1);
  if (blink > 0.05) digits(C.l, txt, x, y + 2 * s, fs * 1.1, lit, { glow: 1, p: blink });
  if (o.cap) wtext(C.l, o.cap, x, y + bh / 2 + 90 * s, { size: 46 * s, weight: 700, col: o.capCol || K.ink, seed: sd + 9, tilt: 0 });
}

// ——— props ———
function sketchbook(C, x, y, s, sd = 700, open = 0, page = null) {   // held at (x, y); open: show the drawing page facing camera
  const w = 150 * s, h = 190 * s;
  part(C, rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10 * s), { col: '#c99a62', p: 1, seed: sd }, { w: 4, col: K.ink, seed: sd + 1 });
  if (open) { part(C, rrect(x - w / 2 + 10 * s, y - h / 2 + 10 * s, x + w / 2 - 10 * s, y + h / 2 - 10 * s, 6 * s), { col: K.white, p: 1, seed: sd + 2 }, null); if (page) page(C, x, y, s); }
  for (let i = 0; i < 7; i++) dab(C.l, x - w / 2 + 4 * s, y - h / 2 + 18 * s + i * 26 * s, 6 * s, { col: '#555', p: 1, seed: sd + 3 + i });
}
function caseFile(C, x, y, s, sd = 720) {
  part(C, smooth([[x - 90 * s, y - 120 * s], [x - 20 * s, y - 120 * s], [x - 6 * s, y - 136 * s], [x + 50 * s, y - 136 * s], [x + 60 * s, y - 120 * s], [x + 90 * s, y - 120 * s], [x + 90 * s, y + 120 * s], [x - 90 * s, y + 120 * s]], 2), { col: '#c58f55', p: 1, seed: sd }, { w: 4, col: K.ink, seed: sd + 1 });
  line(C.l, [[x - 70 * s, y - 40 * s], [x + 60 * s, y - 40 * s]], { w: 4, col: '#8a5f36', seed: sd + 2 });
}
function gavel(C, x, y, s, a = 0, sd = 740) {
  const c = Math.cos(a), si = Math.sin(a), R = (u, v) => [x + u * c - v * si, y + u * si + v * c];
  part(C, tube([R(0, 0), R(0, -150 * s)], 16 * s, 14 * s), { col: K.woodD, p: 1, seed: sd }, { w: 3, col: K.ink, seed: sd + 1 });
  part(C, [R(-60 * s, -150 * s), R(60 * s, -150 * s), R(60 * s, -200 * s), R(-60 * s, -200 * s)], { col: K.wood, p: 1, seed: sd + 2 }, { w: 4, col: K.ink, seed: sd + 3 });
}

// ——— text boxes ———
function box(cx, cy, hw, hh, col = 'rgba(20,19,26,0.93)', L = SUBT) {
  const g = L.g; g.save(); g.fillStyle = col; g.beginPath();
  for (let i = 0; i <= 60; i++) { const a = i / 60 * Math.PI * 2, px = Math.cos(a), py = Math.sin(a), sq = Math.pow(Math.abs(px), 0.3) * Math.sign(px), sqy = Math.pow(Math.abs(py), 0.5) * Math.sign(py), nn = 1 + 0.03 * Math.sin(a * 7 + 1.3) + 0.02 * Math.sin(a * 17); g.lineTo(cx + sq * hw * nn, cy + sqy * hh * nn); }
  g.closePath(); g.fill(); g.restore();
}
function tag(x, y, txt, col = K.goldL, size = 40, bg) { const g = SUBT.g; g.save(); g.font = `700 ${size}px Kalam`; const w = g.measureText(txt).width; g.restore(); box(x, y, w / 2 + 22, size * 0.62, bg); wtext(SUBT, txt, x, y + size * 0.36, { screen: true, size, weight: 700, col, seed: 7 + x, tilt: 0 }); }

const finish = (comp, vig = 0.15) => {
  comp.paperCam(CAM.x * 0.6, CAM.y * 0.6, CAM.s / 0.6); comp.clean = true; comp.begin(PAPER);
  comp.crayon(BG.f.c); comp.crayon(BG.l.c); comp.crayon(GLOW.c); comp.group(PE); comp.group(PROP); comp.group(FG); comp.crayon(FX.c); comp.knock(SUBK.c); comp.crayon(SUBT.c);
  comp.finish({ vig, emb: 0, bright: 1, lamp: [0.5, 0.5, 1, 0] });
};


// ═══════════════════════ ठंडा बुर्ज — चार साहिबज़ादे (Jayant's topic, 20 Dec 2026) ═══════════════════════
// RESPECT RULES (SGPC objects to depicting the Gurus / Sahibzade): Guru Ji, Mata Gujri Ji and the Sahibzade are NEVER shown —
// no face, no body, no voice. History is told by Dadaji's voice over symbols: fort + two kesri nishan, the open tower, a shawl and
// two pairs of small juttis, Moti Ram Mehra's hands with milk, the throne's shadow + trays of gold, the low door + small feet,
// the rising brick wall with kesri light, Todar Mal's upright gold coins. Present-day frame: Ansh (8) + Dadaji.
SPEC.anshBed = { top: '#3c6fb4', len: 360, bottom: '#2c3c5c', shoe: K.ink, hair: 'joora', hairCol: '#1d1512', skin: K.skinM, kid: 1, iris: '#3a2414' };
SPEC.ansh = { top: '#3c6fb4', len: 360, bottom: '#2c3c5c', shoe: '#6b4a32', hair: 'patka', patkaCol: '#ec8a2c', patkaD: '#c96a14', hairCol: '#1d1512', skin: K.skinM, kid: 1, iris: '#3a2414' };
SPEC.dadaji = { top: '#efe6d2', len: 450, bottom: K.white, shoe: '#6b4a32', hair: 'pagri', pagriCol: '#2c3d73', pagriD: '#1d2a55', beard: '#f2efe9', moustache: '#f2efe9', skin: K.skinO, browCol: '#e9e5de', kurtaBtn: 1, shawl: '#7d7a86', lineCol: '#3a3540' };
SPEC.sangat = { fem: 1, top: '#c9576a', len: 430, bottom: '#c9576a', shoe: K.woodD, hair: 'bun', hairCol: '#6e6a66', skin: K.skinM, pallu: '#e8e2d4', shawl: '#e8e2d4' };
const KESRI = '#f08a1c', KESRI_L = '#ffc46a';

// ——— voice script: A = Ansh, D = Dadaji (dialogue), H = Dadaji telling the history (short lines), N = narrator (closing) ———
export const SUBS = [
  { t0: 0.2, t1: 3.1, text: 'इतनी ठंड में… मैं गुरुद्वारे नहीं जाऊँगा!', who: 'A', vo: 'a1', vt: 0.2 },
  { t0: 3.3, t1: 10.0, text: 'जिस उम्र में तुम रज़ाई से नहीं निकलते… उस उम्र में दो बच्चों ने एक बादशाह को ‘ना’ कह दिया था।', scr: 'जिस उम्र में तुम रज़ाई से नहीं निकलते…|उस उम्र में दो बच्चों ने बादशाह को ‘ना’ कहा था।', who: 'D', vo: 'd1', vt: 3.3 },
  { t0: 10.6, t1: 17.8, text: 'चमकौर की गढ़ी में… गुरु जी के दो बड़े साहिबज़ादे — अठारह और चौदह साल के — हज़ारों की फ़ौज के सामने उतर गए।', scr: 'चमकौर की गढ़ी… बड़े साहिबज़ादे, 18 और 14 साल के…|हज़ारों की फ़ौज के सामने उतर गए।', who: 'H', vo: 'h2', vt: 10.6 },
  { t0: 18.0, t1: 24.2, text: 'उधर दो छोटे साहिबज़ादे, दादी माँ गुजरी जी के साथ… सरहिंद के ठंडे बुर्ज में क़ैद थे।', scr: 'छोटे साहिबज़ादे, दादी माँ गुजरी जी के साथ…|सरहिंद के ठंडे बुर्ज में क़ैद।', who: 'H', vo: 'h3', vt: 18.0 },
  { t0: 24.4, t1: 31.0, text: 'न कंबल, न आग… बस बर्फ़ जैसी हवा। बाबा मोती राम मेहरा चुपके से उनके लिए गरम दूध लाए।', scr: 'न कंबल, न आग… बर्फ़ जैसी हवा।|बाबा मोती राम मेहरा चुपके से दूध लाए।', who: 'H', vo: 'h4', vt: 24.4 },
  { t0: 32.4, t1: 38.6, text: 'अगले दिन दरबार में… सोना, जागीरें, सब कुछ दिया गया… शर्त एक थी — धर्म छोड़ दो।', scr: 'दरबार में सोना, जागीरें… सब कुछ दिया गया…|शर्त एक — धर्म छोड़ दो।', who: 'H', vo: 'h5', vt: 32.4 },
  { t0: 38.8, t1: 44.8, text: 'दरवाज़ा छोटा रखा गया, ताकि सिर झुके… पर उन्होंने पहले पैर आगे रखे — सिर नहीं झुकाया।', scr: 'दरवाज़ा छोटा रखा, ताकि सिर झुके…|उन्होंने पहले पैर रखे — सिर नहीं झुका।', who: 'H', vo: 'h6', vt: 38.8 },
  { t0: 45.0, t1: 49.4, text: 'उन्हें ज़िंदा दीवार में चिनवा दिया गया…', who: 'H', vo: 'h7', vt: 45.0 },
  { t0: 51.0, t1: 53.8, text: 'वो सिर्फ़ नौ और छह साल के थे।', scr: 'वो सिर्फ़ 9 और 6 साल के थे।', who: 'H', vo: 'h7b', vt: 51.0 },
  { t0: 54.2, t1: 61.2, text: 'उनके अंतिम संस्कार के लिए दीवान टोडर मल ने सोने की मोहरें खड़ी करके ज़मीन ख़रीदी — दुनिया की सबसे महँगी ज़मीन।', scr: 'दीवान टोडर मल ने सोने की मोहरें खड़ी करके|ज़मीन ख़रीदी — दुनिया की सबसे महँगी ज़मीन।', who: 'H', vo: 'h8', vt: 54.2 },
  { t0: 62.4, t1: 65.6, text: 'उनके जूते भी… बस इतने ही छोटे थे।', who: 'D', vo: 'd9', vt: 62.4 },
  { t0: 66.8, t1: 69.4, text: 'दादाजी… चलो, गुरुद्वारे चलते हैं।', who: 'A', vo: 'a2', vt: 66.8 },
  { t0: 76.1, t1: 80.2, text: 'अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!', scr: 'अगली कहानी देखने के लिए…|Subscribe और Follow करो!', who: 'N', vo: 'n1', vt: 76.1 },
];
export const DUR = 80.3;
function toStory(t) { return t; }
const END = 75.8, T_LAST = 49.6, T_WEAR = 71.4;

// ——— shots: [t0, t1, set, cam from, cam to] ———
const SHOTS = [
  [0.0, 3.2, 'room', [900, 2250, 0.92], [880, 2230, 0.98]],      // frame 1: Ansh in a razai cocoon, Dadaji by the bed — conflict
  [3.2, 10.0, 'room', [930, 2230, 0.98], [700, 2160, 1.55]],     // Dadaji's line → slow push in to Ansh's face
  [10.0, 18.0, 'chamkaur', [5200, 2320, 0.85], [5300, 2420, 1.05]],
  [18.0, 21.6, 'burj', [8200, 2100, 0.8], [8200, 1950, 0.95]],
  [21.6, 27.4, 'burjIn', [11000, 2500, 1.15], [11010, 2560, 1.6]],
  [27.4, 31.0, 'milk', [14000, 2400, 1.0], [14000, 2400, 1.12]],
  [31.0, 32.3, 'room', [690, 2165, 1.7], [690, 2160, 1.78]],      // Ansh listening — worried
  [32.3, 38.7, 'darbar', [17000, 2280, 0.85], [17000, 2450, 1.0]],
  [38.7, 44.9, 'door', [20000, 2880, 1.0], [20000, 2980, 1.2]],
  [44.9, 54.0, 'wall', [23000, 2250, 0.85], [23000, 2150, 0.95]],
  [54.0, 61.6, 'coins', [26000, 2700, 1.15], [26000, 2600, 0.85]],
  [61.6, 64.6, 'room', [785, 2975, 2.2], [785, 2965, 2.4]],       // Ansh's own small juttis by the bed — held, clear of the subtitles
  [64.6, 66.8, 'room', [690, 2165, 1.72], [690, 2150, 1.9]],      // his face — tears
  [66.8, 69.6, 'room', [900, 2250, 0.95], [880, 2240, 1.0]],      // he gets out: "चलो"
  [69.6, 71.6, 'room', [800, 2870, 2.0], [800, 2860, 2.1]],       // his feet go into the small juttis (rhymes with the door)
  [71.6, 75.8, 'gurdwara', [29000, 2580, 0.85], [29000, 2620, 0.93]],
  [75.8, 80.3, 'room', [900, 2250, 0.92], [900, 2250, 0.94]],     // loop: the empty razai, no juttis + end card
];
function shotAt(t) { return SHOTS.find(s => t >= s[0] && t < s[1]) || SHOTS[SHOTS.length - 1]; }
const HITS = [[T_LAST, 10]];
function shake(t) {
  let x = 0, y = 0;
  for (const [h, a] of HITS) { const d = t - h; if (d < 0 || d > 0.5) continue; const e = a * Math.exp(-d / 0.08); x += (hash(BOIL.step * 3.1 + h) - .5) * 2 * e; y += (hash(BOIL.step * 5.7 + h) - .5) * 2 * e; }
  return [x, y];
}

function bgPart(pts, col, lc = K.ink, w = 4, sd = 1) { poly(BG.f, pts, col, 1, { seed: sd }); edge(BG.l, pts, lc, w, 1, sd + 1); }
// ——— small props ———
function jutti(C, x, y, s, col, sd, flip = 1) {   // a small embroidered jutti, side view, curled toe
  const P = (u, v) => [x + u * s * flip, y + v * s];
  part(C, smooth([P(-62, 0), P(48, 0), P(80, -6), P(96, -30), P(84, -26), P(70, -14), P(40, -32), P(-8, -40), P(-48, -34), P(-64, -16)], 3), { col, p: 1, seed: sd }, { w: 4, col: K.ink, seed: sd + 1 });
  line(C.l, [P(-60, -4), P(60, -4)], { w: 5, col: '#5a3a22', seed: sd + 2 });
  for (let i = 0; i < 6; i++) dab(C.l, ...P(-30 + i * 14, -22 + Math.sin(i) * 4), 4 * s, { col: K.goldL, p: 1, seed: sd + 3 + i });
  line(C.l, smooth([P(-40, -30), P(0, -38), P(40, -26)], 4, false), { w: 3, col: K.gold, seed: sd + 10 });
}
function lota(C, x, y, s, sd, steam = 0, t = 0) {   // brass lota with milk
  part(C, smooth([[x - 60 * s, y - 40 * s], [x - 70 * s, y + 10 * s], [x - 50 * s, y + 60 * s], [x + 50 * s, y + 60 * s], [x + 70 * s, y + 10 * s], [x + 60 * s, y - 40 * s], [x + 30 * s, y - 60 * s], [x + 36 * s, y - 80 * s], [x - 36 * s, y - 80 * s], [x - 30 * s, y - 60 * s]], 3), { col: K.gold, p: 1, seed: sd }, { w: 4, col: K.ink, seed: sd + 1 });
  part(C, oval(x, y - 80 * s, 36 * s, 10 * s, 20), { col: '#fbf7ec', p: 1, seed: sd + 2 }, { w: 3, col: K.ink, seed: sd + 3 });
  line(C.l, smooth([[x - 40 * s, y - 20 * s], [x - 46 * s, y + 20 * s], [x - 30 * s, y + 46 * s]], 4, false), { w: 4, col: K.goldL, seed: sd + 4 });
  if (steam) for (let i = 0; i < 3; i++) { const u = ((t * 0.6) + i / 3) % 1; line(FX, smooth([[x + (i - 1) * 18 * s, y - 92 * s - u * 120 * s], [x + (i - 1) * 18 * s + 14 * s * Math.sin(t * 3 + i), y - 120 * s - u * 120 * s], [x + (i - 1) * 18 * s - 8 * s, y - 150 * s - u * 120 * s]], 4, false), { w: 7 * s, col: '#ffffff', p: steam * 0.5 * (1 - u), seed: sd + 10 + i }); }
}
function oldHands(C, x, y, s, sd, skinC = K.skinO, sleeve = '#e9e2d0') {   // two old hands holding something at (x, y), arms from the right
  const skin = { col: skinC, p: 1, gap: 7, w: 9, seed: sd };
  for (const [dy, sg] of [[-50, -1], [50, 1]]) {
    const hd = [x + 70 * s, y + dy * s], el = [x + 330 * s, y + dy * s * 1.6 + 120 * s];
    part(C, tube([[x + 900 * s, y + dy * 2 * s + 260 * s], el, hd], 40 * s, 34 * s), { col: sleeve, p: 1, seed: sd + 2 + sg }, { w: 4, col: K.ink, seed: sd + 4 + sg });
    hand(C, el, hd, 1.9 * s, skin, skinC, 'grip', sg, sd + 10 + sg * 20);
    for (let i = 0; i < 3; i++) line(C.l, [[hd[0] + (30 + i * 12) * s, hd[1] - 20 * s], [hd[0] + (36 + i * 12) * s, hd[1] + 16 * s]], { w: 2.5, col: '#8a5a3c', seed: sd + 40 + i + sg * 5 });   // wrinkles
  }
}
function coin(C, x, y, s, sd, lit = 1) {   // a gold mohar standing on its edge
  part(C, oval(x, y - 34 * s, 15 * s, 34 * s, 22), { col: K.gold, p: 1, seed: sd }, { w: 3, col: '#7a5410', seed: sd + 1 });
  line(C.l, [[x - 4 * s, y - 58 * s], [x - 6 * s, y - 12 * s]], { w: 3 * s, col: K.goldL, p: lit, seed: sd + 2 });
}
function nishan(C, x, y, s, sd, t, wave = 1) {   // a kesri Nishan on a pole (top of pole at x, y)
  part(C, tube([[x, y], [x, y + 520 * s]], 12 * s, 12 * s), { col: '#d8d2c4', p: 1, seed: sd }, { w: 3, col: K.ink, seed: sd + 1 });
  const fl = (u, v) => [x + u * s, y + 30 * s + v * s + Math.sin(t * 5 + u * 0.03) * 10 * s * wave * (u / 220)];
  part(C, smooth([fl(4, 0), fl(230, 70), fl(4, 150)], 2), { col: KESRI, p: 1, seed: sd + 2 }, { w: 4, col: K.ink, seed: sd + 3 });
  part(C, [[x - 10 * s, y - 34 * s], [x + 10 * s, y - 34 * s], [x + 6 * s, y], [x - 6 * s, y]], { col: '#d8d2c4', p: 1, seed: sd + 4 }, { w: 3, col: K.ink, seed: sd + 5 });   // spear tip
}

// ——— SET: Ansh's room, 5:45 on a foggy winter morning ———
function drawRoom(t, o = {}) {
  const B = BG;
  poly(B.f, rect(-600, 800, 2900, 2800), '#4a5274', 1, { seed: 10 });
  for (let i = 0; i < 18; i++) line(B.l, [[-560 + i * 200, 820], [-560 + i * 200, 2790]], { w: 3, col: '#535c80', seed: 11 + i });
  poly(B.f, rect(-600, 2800, 2900, 3900), '#7a5a42', 1, { seed: 30 });
  for (let i = 0; i < 7; i++) line(B.l, [[-600, 2860 + i * 140], [2900, 2860 + i * 140]], { w: 3, col: '#6a4c36', seed: 31 + i });
  line(B.l, [[-600, 2800], [2900, 2800]], { w: 6, col: '#4a3424', seed: 38 });
  // window with fog
  part(PROP, rect(1290, 1230, 1690, 1870), { col: '#8a6040', p: 1, seed: 40 }, { w: 5, col: K.ink, seed: 41 });
  poly(PROP.l, rect(1315, 1255, 1665, 1845), '#c4ccdc', 1, { seed: 42 });
  for (let i = 0; i < 6; i++) dab(PROP.l, 1340 + hash(i * 2.1) * 300, 1300 + hash(i * 3.7) * 500 + Math.sin(t * 0.4 + i) * 20, 90, { col: '#eef1f6', p: 0.5, seed: 43 + i });
  line(PROP.l, [[1490, 1255], [1490, 1845]], { w: 8, col: '#8a6040', seed: 50 }); line(PROP.l, [[1315, 1550], [1665, 1550]], { w: 8, col: '#8a6040', seed: 51 });
  sglow(1490, 1550, 420, '#dfe6f5', 0.25, 52);
  // framed वाहेगुरु
  part(PROP, rrect(470, 1360, 810, 1600, 14), { col: '#b98a3c', p: 1, seed: 60 }, { w: 5, col: K.ink, seed: 61 });
  poly(PROP.l, rrect(495, 1385, 785, 1575, 8), '#fbf3df', 1, { seed: 62 });
  wtext(PROP.l, 'वाहेगुरु', 640, 1505, { size: 74, weight: 700, col: '#8a3a1a', seed: 63, tilt: 0 });
  // wall clock 5:45
  part(PROP, handCircle(1010, 1330, 70, 70, 0, 30), { col: K.white, p: 1, seed: 71 }, { w: 5, col: K.ink, seed: 72 });
  line(PROP.l, [[1010, 1330], [1010 + Math.cos(-Math.PI / 2 + 5.75 / 12 * Math.PI * 2) * 34, 1330 + Math.sin(-Math.PI / 2 + 5.75 / 12 * Math.PI * 2) * 34]], { w: 6, col: K.ink, seed: 73 });
  line(PROP.l, [[1010, 1330], [1010 + Math.cos(-Math.PI / 2 + 0.75 * Math.PI * 2) * 52, 1330 + Math.sin(-Math.PI / 2 + 0.75 * Math.PI * 2) * 52]], { w: 4, col: K.ink, seed: 74 });
  // side table, steel glass, warm lamp
  part(PROP, rect(110, 2480, 330, 2800), { col: K.woodD, p: 1, seed: 80 }, { w: 4, col: K.ink, seed: 81 });
  part(PROP, [[180, 2380], [240, 2380], [232, 2480], [188, 2480]], { col: '#c9ccd6', p: 1, seed: 82 }, { w: 3, col: K.ink, seed: 83 });
  sglow(220, 2300, 380, '#ffcf8a', 0.35, 84);
  // the bed
  part(PROP, rect(300, 2420, 1250, 2620), { col: K.wood, p: 1, seed: 90 }, { w: 5, col: K.ink, seed: 91 });
  part(PROP, rect(270, 2200, 330, 2800), { col: K.woodD, p: 1, seed: 92 }, { w: 4, col: K.ink, seed: 93 });
  part(PROP, rect(1220, 2340, 1280, 2800), { col: K.woodD, p: 1, seed: 94 }, { w: 4, col: K.ink, seed: 95 });
  part(PROP, rrect(330, 2300, 560, 2430, 40), { col: '#f3ead2', p: 1, seed: 96 }, { w: 4, col: K.ink, seed: 97 });   // pillow
  if (o.cocoon) {   // the razai hood behind Ansh's head
    part(PROP, smooth([[470, 2470], [460, 2160], [520, 1990], [640, 1940], [760, 1990], [820, 2160], [810, 2470]], 4), { col: '#a8324a', p: 1, seed: 100 }, { w: 5, col: K.ink, seed: 101 });
  }
  if (o.empty) {   // crumpled razai, nobody inside
    part(PROP, smooth([[420, 2440], [520, 2330], [700, 2380], [860, 2320], [1060, 2390], [1200, 2440], [1180, 2520], [440, 2520]], 4), { col: '#a8324a', p: 1, seed: 110 }, { w: 5, col: K.ink, seed: 111 });
    for (let i = 0; i < 14; i++) dab(PROP.l, 480 + (i % 7) * 105, 2400 + Math.floor(i / 7) * 60 + (i % 2) * 14, 9, { col: K.yellow, p: 1, seed: 112 + i });
    line(PROP.l, smooth([[560, 2380], [700, 2430], [840, 2370]], 4, false), { w: 4, col: '#6e1f30', seed: 130 });
  }
}
function razaiFront(t, x, hy, k) {   // the razai wrapped round Ansh, up to his chin
  part(FG, smooth([[x - 190, 2560], [x - 200, hy + 160], [x - 150, hy + 70], [x - 70, hy + 54], [x, hy + 66], [x + 70, hy + 54], [x + 150, hy + 70], [x + 200, hy + 160], [x + 220, 2560]], 4), { col: '#b23a52', p: 1, seed: 140 }, { w: 5, col: K.ink, seed: 141 });
  for (let i = 0; i < 18; i++) dab(FG.l, x - 150 + (i % 6) * 60, hy + 150 + Math.floor(i / 6) * 90 + (i % 2) * 20, 9, { col: K.yellow, p: 1, seed: 142 + i });
  line(FG.l, smooth([[x - 40, hy + 60], [x - 10, hy + 220], [x - 30, 2540]], 4, false), { w: 4, col: '#7a2034', seed: 170 });
  const shiver = Math.sin(t * 40) * 1.5; return shiver;
}

// ——— SET: Chamkaur, a night of fog; the small fort, two kesri nishan go out to face a sea of torches ———
function drawChamkaur(t) {
  const B = BG, X0 = 5200;
  for (let i = 0; i < 5; i++) poly(B.f, rect(X0 - 1500, 900 + i * 360, X0 + 1500, 1260 + i * 360), ['#151a33', '#1a2040', '#21284c', '#2a3156', '#343a60'][i], 1, { seed: 201 + i });
  dab(B.l, X0 + 380, 1350, 70, { col: '#e9e6d6', p: 0.9, seed: 210 }); sglow(X0 + 380, 1350, 260, '#bfc8e8', 0.3, 211);
  poly(B.f, rect(X0 - 1500, 2700, X0 + 1500, 3900), '#1c1a1e', 1, { seed: 212 });
  for (let i = 0; i < 4; i++) dab(B.l, X0 - 1200 + ((i * 700 + t * 40) % 2600), 2620, 380, { col: '#8a94b4', p: 0.08, seed: 214 + i });   // low fog, thin
  // the army: a sea of torches on the right and left, beyond the fort
  for (let i = 0; i < 140; i++) {
    const side = i % 2 ? 1 : -1, x = X0 + side * (430 + hash(i * 1.7) * 560), y = 2600 + hash(i * 2.9) * 420;
    const fl = 0.7 + 0.3 * Math.sin(t * 9 + i * 1.3); dab(B.l, x, y, 6 + hash(i) * 4, { col: '#ffc06a', p: fl, seed: 220 + i }); if (i % 3 === 0) fxGlow(x, y, 38, '#ff8a2a', 0.3 * fl, 400 + i);
    if (i % 4 === 0) line(B.l, [[x, y + 8], [x, y + 60]], { w: 3, col: '#0e0d12', seed: 560 + i });
  }
  // the garhi (mud fort)
  const fx = X0, fy = 2760;
  part(PROP, [[fx - 380, fy], [fx - 380, fy - 380], [fx + 380, fy - 380], [fx + 380, fy]], { col: '#6b4a34', p: 1, seed: 700 }, { w: 5, col: K.ink, seed: 701 });
  for (let i = 0; i < 9; i++) part(PROP, rect(fx - 380 + i * 90, fy - 440, fx - 330 + i * 90, fy - 380), { col: '#6b4a34', p: 1, seed: 702 + i }, { w: 4, col: K.ink, seed: 712 + i });
  for (const sg of [-1, 1]) part(PROP, rect(fx + sg * 380 - 70, fy - 560, fx + sg * 380 + 70, fy), { col: '#5c3e2c', p: 1, seed: 730 + sg }, { w: 5, col: K.ink, seed: 732 + sg });
  part(PROP, smooth([[fx - 90, fy], [fx - 90, fy - 170], [fx, fy - 240], [fx + 90, fy - 170], [fx + 90, fy]], 4), { col: '#2a1a12', p: 1, seed: 740 }, { w: 4, col: K.ink, seed: 741 });
  sglow(fx, fy - 100, 200, '#ffb24a', 0.3, 742);
  // two kesri nishan come out of the gate and go toward the torches (carried — the bearers are never shown)
  const u = ei(pr(t, 11.4, 17.6));
  for (const [i, dx] of [[0, -30], [1, 50]]) {
    const s = lerp(0.55, 0.85, u), x = lerp(fx + dx, fx + 380 + dx * 3, u), base = lerp(fy - 10, fy + 120, u) + Math.abs(Math.sin(t * 6 + i)) * -10;
    nishan(FG, x, base - 520 * s, s, 750 + i * 10, t + i);
    sglow(x + 80 * s, base - 470 * s, 160 * s, KESRI_L, 0.35, 770 + i);
  }
}
// ——— SET: the Thanda Burj — a tall open stone tower in the freezing night ———
function drawBurj(t) {
  const B = BG, X0 = 8200;
  poly(B.f, rect(X0 - 1200, 700, X0 + 1200, 3000), '#1d2a4a', 1, { seed: 500 });
  for (let i = 0; i < 4; i++) poly(B.f, rect(X0 - 1200, 700 + i * 500, X0 + 1200, 1200 + i * 500), ['#16223e', '#1b2846', '#22304f', '#2b3a5a'][i], 1, { seed: 501 + i });
  dab(B.l, X0 - 420, 1150, 60, { col: '#eef0f6', p: 0.9, seed: 510 }); sglow(X0 - 420, 1150, 240, '#cfd8f0', 0.3, 511);
  poly(B.f, rect(X0 - 1200, 3000, X0 + 1200, 3600), '#2a2c38', 1, { seed: 512 });
  // the tower
  const tx = X0, top = 1280, base = 3000, hw = 230;
  part(PROP, [[tx - hw, base], [tx - hw + 20, top + 300], [tx + hw - 20, top + 300], [tx + hw, base]], { col: '#6d7486', p: 1, seed: 520 }, { w: 5, col: K.ink, seed: 521 });
  for (let r = 0; r < 12; r++) for (let c = 0; c < 4; c++) { const y = top + 340 + r * 115, x = tx - hw + 40 + c * 115 + (r % 2) * 50; if (x < tx + hw - 40) line(PROP.l, [[x, y], [x + 80, y]], { w: 3, col: '#565c6e', seed: 530 + r * 4 + c }); }
  part(PROP, rect(tx - hw - 30, top + 250, tx + hw + 30, top + 310), { col: '#7c8396', p: 1, seed: 580 }, { w: 4, col: K.ink, seed: 581 });
  // the open room on top: pillars + arches, nothing to stop the wind
  for (const x of [tx - hw, tx - 20, tx + hw - 40]) part(PROP, rect(x - 10, top + 20, x + 50, top + 260), { col: '#7c8396', p: 1, seed: 590 + x }, { w: 4, col: K.ink, seed: 595 + x });
  part(PROP, rect(tx - hw - 30, top - 20, tx + hw + 30, top + 30), { col: '#7c8396', p: 1, seed: 600 }, { w: 4, col: K.ink, seed: 601 });
  poly(PROP.l, rect(tx - hw + 50, top + 40, tx - 30, top + 250), '#0e1424', 1, { seed: 602 }); poly(PROP.l, rect(tx + 40, top + 40, tx + hw - 50, top + 250), '#0e1424', 1, { seed: 603 });
  const fl = 0.75 + 0.25 * Math.sin(t * 8);
  dab(PROP.l, tx + 110, top + 230, 9, { col: '#ffcf6a', p: fl, seed: 604 }); fxGlow(tx + 110, top + 225, 70, '#ffb24a', 0.6 * fl, 605);   // one small diya inside
  // icy wind + frost
  for (let i = 0; i < 9; i++) { const y = 1100 + hash(i * 2.3) * 1600, x = X0 - 1100 + ((t * 700 + i * 330) % 2200); line(FX, [[x, y], [x + 220, y - 30]], { w: 4, col: '#e8f0ff', p: 0.35, seed: 610 + i }); }
  for (let i = 0; i < 40; i++) dab(FX, X0 - 1100 + ((hash(i * 1.1) * 2200 + t * 140) % 2200), 900 + ((hash(i * 2.7) * 2200 + t * 90) % 2200), 5, { col: '#ffffff', p: 0.7, seed: 650 + i });
}
function drawBurjIn(t) {   // inside: cold stone, an old white shawl, two pairs of small juttis, a diya
  const B = BG, X0 = 11000;
  poly(B.f, rect(X0 - 900, 1400, X0 + 900, 2600), '#3a4258', 1, { seed: 700 });
  for (let r = 0; r < 8; r++) for (let c = 0; c < 8; c++) { const x = X0 - 900 + c * 240 + (r % 2) * 120, y = 1440 + r * 150; part(PROP, rrect(x, y, x + 224, y + 136, 10), { col: ['#4a5268', '#454d62', '#50586e'][(r + c) % 3], p: 1, seed: 710 + r * 8 + c }, { w: 3, col: '#2a3042', seed: 780 + r * 8 + c }); }
  poly(B.f, rect(X0 - 900, 2600, X0 + 900, 3400), '#505668', 1, { seed: 850 });
  for (let i = 0; i < 6; i++) line(B.l, [[X0 - 900, 2660 + i * 110], [X0 + 900, 2660 + i * 110]], { w: 3, col: '#40455a', seed: 851 + i });
  for (let i = 0; i < 30; i++) dab(B.l, X0 - 880 + hash(i * 3.3) * 1760, 2610 + hash(i * 1.9) * 30, 10, { col: '#dfe9ff', p: 0.6, seed: 860 + i });   // frost on the floor edge
  // the shawl, folded on the stone
  part(PROP, smooth([[X0 - 360, 2660], [X0 - 300, 2520], [X0 - 120, 2500], [X0 - 60, 2560], [X0 - 80, 2680], [X0 - 350, 2700]], 4), { col: '#f2efe6', p: 1, seed: 900 }, { w: 4, col: K.ink, seed: 901 });
  line(PROP.l, smooth([[X0 - 300, 2560], [X0 - 200, 2600], [X0 - 100, 2570]], 4, false), { w: 3, col: '#cfc9bb', seed: 902 });
  // two pairs of small juttis
  jutti(PROP, X0 + 40, 2700, 0.85, '#d9601e', 910); jutti(PROP, X0 + 70, 2730, 0.85, '#d9601e', 920);
  jutti(FG, X0 + 260, 2700, 0.72, '#2f5aa8', 930); jutti(FG, X0 + 290, 2726, 0.72, '#2f5aa8', 940);
  // the diya
  const dx = X0 + 520, dy = 2690, fl = 0.8 + 0.2 * Math.sin(t * 9);
  part(FG, smooth([[dx - 50, dy - 20], [dx + 50, dy - 20], [dx + 30, dy + 10], [dx - 30, dy + 10]], 3), { col: '#b8693a', p: 1, seed: 950 }, { w: 4, col: K.ink, seed: 951 });
  part(FG, smooth([[dx, dy - 80 - 6 * fl], [dx + 12, dy - 40], [dx, dy - 26], [dx - 12, dy - 40]], 4), { col: '#ffc24a', p: 1, seed: 952 }, null);
  sglow(dx, dy - 50, 260, '#ffb24a', 0.45 * fl, 953);
  for (let i = 0; i < 6; i++) { const y = 1500 + hash(i * 2.1) * 900, x = X0 - 900 + ((t * 600 + i * 330) % 1800); line(FX, [[x, y], [x + 180, y - 20]], { w: 3, col: '#e8f0ff', p: 0.3, seed: 960 + i }); }
}

// ——— SET: Moti Ram Mehra's hands bring warm milk through the tower grille ———
function drawMilk(t) {
  const B = BG, X0 = 14000;
  poly(B.f, rect(X0 - 900, 1300, X0 + 900, 3500), '#2a3044', 1, { seed: 1000 });
  for (let r = 0; r < 14; r++) for (let c = 0; c < 8; c++) { const x = X0 - 900 + c * 240 + (r % 2) * 120, y = 1320 + r * 160; line(B.l, [[x, y], [x + 220, y]], { w: 3, col: '#1f2434', seed: 1010 + r * 8 + c }); }
  bgPart(rect(X0 - 330, 1800, X0 + 330, 2900), '#0b0f1c', '#5a6076', 6, 1130);
  sglow(X0, 2300, 360, '#ffcf8a', 0.3 * pr(t, 28.2, 29.2), 1132);
  const u = eo(pr(t, 27.6, 29.8)), hx = lerp(X0 + 760, X0 - 40, u), hy = 2300;
  lota(PROP, hx, hy, 1.5, 1140, 1, t);
  oldHands(PROP, hx + 30, hy + 10, 1.3, 1160);
  for (let i = 0; i < 6; i++) part(FG, rect(X0 - 300 + i * 120, 1810, X0 - 282 + i * 120, 2890), { col: '#3b3f4c', p: 1, seed: 1200 + i }, { w: 3, col: K.ink, seed: 1210 + i });   // bars in front
  for (let i = 0; i < 20; i++) dab(FX, X0 - 880 + ((hash(i * 1.1) * 1760 + t * 120) % 1760), 1300 + ((hash(i * 2.7) * 2200 + t * 80) % 2200), 5, { col: '#ffffff', p: 0.6, seed: 1220 + i });
}
// ——— SET: the court — a huge throne in shadow, trays of gold pushed forward ———
function drawDarbar(t) {
  const B = BG, X0 = 17000;
  poly(B.f, rect(X0 - 1100, 900, X0 + 1100, 2900), '#3a1420', 1, { seed: 1300 });
  for (const ax of [-700, 0, 700]) { part(PROP, smooth([[X0 + ax - 260, 2900], [X0 + ax - 260, 1500], [X0 + ax, 1200], [X0 + ax + 260, 1500], [X0 + ax + 260, 2900]], 4), { col: '#55202e', p: 1, seed: 1310 + ax }, { w: 5, col: '#24090f', seed: 1311 + ax }); }
  poly(B.f, rect(X0 - 1100, 2900, X0 + 1100, 3700), '#2a0e16', 1, { seed: 1320 });
  for (let i = 0; i < 6; i++) line(B.l, [[X0 - 1100, 2960 + i * 120], [X0 + 1100, 2960 + i * 120]], { w: 3, col: '#3a141e', seed: 1321 + i });
  // the throne: a black shape with a gold edge — nobody's face
  part(PROP, smooth([[X0 - 420, 2900], [X0 - 420, 1900], [X0 - 300, 1600], [X0, 1460], [X0 + 300, 1600], [X0 + 420, 1900], [X0 + 420, 2900]], 4), { col: '#0c0608', p: 1, seed: 1330 }, { w: 9, col: K.gold, seed: 1331 });
  part(PROP, smooth([[X0 - 200, 2900], [X0 - 200, 2100], [X0, 1880], [X0 + 200, 2100], [X0 + 200, 2900]], 4), { col: '#000000', p: 1, seed: 1332 }, null);
  sglow(X0, 1700, 500, '#e2a92f', 0.18, 1333);
  // trays of gold and jewels slide forward, toward the boys (off screen, where the camera stands)
  const u = eo(pr(t, 32.8, 36.4));
  for (const [i, dx] of [[0, -330], [1, 330]]) {
    const x = X0 + dx * lerp(1, 0.75, u), y = lerp(2520, 2700, u), s = lerp(0.9, 1.2, u);
    part(FG, oval(x, y, 230 * s, 62 * s, 32), { col: K.gold, p: 1, seed: 1340 + i }, { w: 5, col: '#7a5410', seed: 1341 + i });
    for (let j = 0; j < 16; j++) dab(FG.l, x + (hash(j * 1.3 + i) - 0.5) * 300 * s, y - 20 * s - hash(j * 2.1 + i) * 50 * s, 18 * s, { col: j % 5 === 0 ? '#d8392f' : j % 7 === 0 ? '#3fae5a' : K.goldL, p: 1, seed: 1350 + j + i * 20 });
    const hx = x + (i ? 1 : -1) * 260 * s; part(FG, tube([[hx + (i ? 400 : -400), y + 200], [hx, y + 10]], 60 * s, 50 * s), { col: '#2f6a4a', p: 1, seed: 1380 + i }, { w: 4, col: K.ink, seed: 1382 + i });   // courtiers' sleeves
  }
  if (t > 36.6) for (let i = 0; i < 12; i++) dab(FX, X0 - 400 + hash(i * 3.1) * 800, 2450 + hash(i * 1.7) * 300, 8, { col: K.goldL, p: 0.5 + 0.5 * Math.sin(t * 6 + i), seed: 1390 + i });
}

// ——— SET: the low door — two pairs of small feet step through first ———
function drawDoor(t) {
  const B = BG, X0 = 20000;
  poly(B.f, rect(X0 - 1000, 1600, X0 + 1000, 2950), '#6b5a48', 1, { seed: 1400 });
  for (let r = 0; r < 10; r++) for (let c = 0; c < 9; c++) { const x = X0 - 1000 + c * 230 + (r % 2) * 115, y = 1630 + r * 132; line(B.l, [[x, y], [x + 210, y]], { w: 3, col: '#57483a', seed: 1410 + r * 9 + c }); }
  poly(B.f, rect(X0 - 1000, 2950, X0 + 1000, 3900), '#4a3e34', 1, { seed: 1520 });
  const door = smooth([[X0 - 170, 2950], [X0 - 170, 2620], [X0, 2520], [X0 + 170, 2620], [X0 + 170, 2950]], 4);
  bgPart(door, '#1a1210', '#3a2a1e', 8, 1530);
  const glow = pr(t, 40.2, 42.2);
  sglow(X0, 2800, 320, KESRI_L, 0.25 + 0.45 * glow, 1532);
  // feet: out of the small door, toward us (juttis + white churidar up to the knee) — nothing above the knee is ever shown
  const u = ei(pr(t, 40.4, 43.8));
  for (const [i, dx, col] of [[0, -70, '#d9601e'], [1, 80, '#2f5aa8']]) {
    const s = lerp(0.42, 1.0, u) * (i ? 0.9 : 1), y = lerp(2920, 3280, u), x = X0 + dx * lerp(0.7, 2.0, u);
    for (const [k, fx] of [[0, -46], [1, 46]]) {
      const step = Math.max(0, Math.sin((u * 3 + k * 0.5 + i * 0.25) * Math.PI)) * 30 * s;
      const fxp = x + fx * s, fyp = y - step;
      part(PROP, tube([[fxp, fyp - 300 * s], [fxp, fyp - 40 * s]], 50 * s, 44 * s), { col: '#f2efe6', p: 1, seed: 1540 + i * 10 + k }, { w: 4, col: K.ink, seed: 1544 + i * 10 + k });
      jutti(PROP, fxp - 10 * s, fyp, 0.9 * s, col, 1560 + i * 20 + k * 10);
    }
  }
}
// ——— SET: the wall rises, brick by brick; kesri light behind it ———
function drawWall(t) {
  const B = BG, X0 = 23000;
  poly(B.f, rect(X0 - 1100, 900, X0 + 1100, 3700), '#1c1420', 1, { seed: 1800 });
  const rise = pr(t, 45.2, T_LAST), out = t >= T_LAST, back = pr(t, 50.6, 52.0);
  const glow = out ? 0.18 * back : 0.3 + 0.7 * pr(t, 46.0, T_LAST);
  sglow(X0, 1900, 900, KESRI_L, 0.6 * glow, 1801); sglow(X0, 1900, 500, '#fff2c8', 0.5 * glow, 1802);
  if (!out) for (let i = 0; i < 16; i++) { const a = -Math.PI / 2 + (i - 7.5) * 0.18; line(GLOW, [[X0, 1900], [X0 + Math.cos(a) * 1600, 1900 + Math.sin(a) * 1600]], { w: 40, col: KESRI_L, p: 0.12 * glow, seed: 1810 + i }); }
  const rows = 15, shown = rise * rows;
  for (let r = 0; r < rows; r++) {
    const v = clamp(shown - r); if (v <= 0) break;
    const y = 3150 - (r + 1) * 125;
    for (let c = 0; c < 6; c++) {
      const x = X0 - 640 + c * 220 + (r % 2 ? 110 : 0); if (x > X0 + 620) continue;
      const dy = (1 - eo(v)) * -140;
      part(PROP, rrect(x, y + dy, x + 205, y + 112 + dy, 8), { col: out ? ['#5a3022', '#522c20', '#603424'][(r + c) % 3] : ['#b5603c', '#a8553a', '#c06a44'][(r + c) % 3], p: 1, seed: 1830 + r * 7 + c }, { w: 4, col: '#2a1008', seed: 1940 + r * 7 + c });
    }
  }
  poly(B.f, rect(X0 - 1100, 3150, X0 + 1100, 3700), '#2a2024', 1, { seed: 2050 });
  if (out && back > 0) { line(FX, [[X0 - 640, 1270], [X0 + 640, 1270]], { w: 6, col: KESRI_L, p: 0.8 * back, seed: 2055 }); fxGlow(X0, 1260, 300, KESRI_L, 0.5 * back, 2056); }   // a thin line of light above the wall
  if (out && back > 0) for (let i = 0; i < 14; i++) { const u = ((t - 50.6) * 0.3 + hash(i * 1.7)) % 1; dab(FX, X0 - 600 + hash(i * 2.9) * 1200, 1250 - 500 * u, 6, { col: KESRI_L, p: 0.7 * (1 - u) * back, seed: 2060 + i }); }
}

// ——— SET: Todar Mal's gold coins stood on the ground, row after row ———
function drawCoins(t) {
  const B = BG, X0 = 26000;
  poly(B.f, rect(X0 - 1300, 1000, X0 + 1300, 2350), '#e8c98a', 1, { seed: 2100 });
  sglow(X0, 1900, 900, '#fff0c4', 0.5, 2101);
  poly(B.f, rect(X0 - 1300, 2350, X0 + 1300, 3800), '#8a5e3a', 1, { seed: 2102 });
  for (let i = 0; i < 9; i++) line(B.l, [[X0 - 1300, 2420 + i * 140], [X0 + 1300, 2420 + i * 140]], { w: 3, col: '#7a5030', seed: 2103 + i });
  const rows = 7, LR = 3;
  for (let r = 0; r < rows; r++) {
    const y = 2440 + r * 150, s = 0.6 + r * 0.1, n = 26 - r * 2;
    for (let c = 0; c < n; c++) { const x = X0 - 1200 + c * (2400 / n) + (r % 2) * 30; if (r === LR && Math.abs(x - X0) < 60) continue; coin(r <= LR ? PROP : FG, x, y, s, 2200 + r * 40 + c, 0.6 + 0.4 * Math.sin(t * 3 + c + r)); }
  }
  // the last coin, set down by old hands (Todar Mal's) in the middle row
  const lx = X0 + 20, ly = 2440 + LR * 150, u = eo(pr(t, 54.6, 57.2));
  coin(PROP, lx, lerp(ly - 240, ly, u), 0.9 * 1.25, 2600, 1);
  if (u < 1 || t < 58.0) oldHands(PROP, lx - 55, lerp(ly - 270, ly - 30, u) - 80 * pr(t, 57.4, 58.2), 0.7, 2620, K.skinO, '#f2efe6');
  for (let i = 0; i < 18; i++) dab(FX, X0 - 1200 + hash(i * 2.1) * 2400, 2300 + hash(i * 3.3) * 1100, 10, { col: '#fff6c8', p: 0.5 + 0.5 * Math.sin(t * 5 + i), seed: 2700 + i });
}
// ——— SET: the gurdwara on a foggy morning; Ansh does seva with warm milk ———
function drawGurdwara(t) {
  const B = BG, X0 = 29000, yo = 300;
  poly(B.f, rect(X0 - 1200, 900, X0 + 1200, 2700), '#c9d3e2', 1, { seed: 2800 });
  for (let i = 0; i < 6; i++) dab(B.l, X0 - 1100 + hash(i * 2.3) * 2200 + Math.sin(t * 0.3 + i) * 40, 1500 + hash(i * 1.9) * 900, 300, { col: '#eef1f6', p: 0.45, seed: 2801 + i });
  // the gurdwara (background layer): white building, golden domes, kesri nishan
  bgPart(rect(X0 - 520, 1700 + yo, X0 + 520, 2700), '#f6f3ea', '#7a7580', 5, 2810);
  bgPart(smooth([[X0 - 240, 1700 + yo], [X0 - 250, 1560 + yo], [X0 - 160, 1430 + yo], [X0, 1360 + yo], [X0 + 160, 1430 + yo], [X0 + 250, 1560 + yo], [X0 + 240, 1700 + yo]], 4), '#e8c25a', '#8a6a1a', 5, 2812);
  bgPart([[X0 - 8, 1360 + yo], [X0 + 8, 1360 + yo], [X0 + 4, 1270 + yo], [X0 - 4, 1270 + yo]], '#e8c25a', '#8a6a1a', 3, 2814);
  for (const sg of [-1, 1]) bgPart(smooth([[X0 + sg * 460 - 60, 1700 + yo], [X0 + sg * 460 - 64, 1620 + yo], [X0 + sg * 460, 1560 + yo], [X0 + sg * 460 + 64, 1620 + yo], [X0 + sg * 460 + 60, 1700 + yo]], 4), '#e8c25a', '#8a6a1a', 4, 2816 + sg * 3);
  for (let i = 0; i < 4; i++) bgPart(smooth([[X0 - 390 + i * 230, 2700], [X0 - 390 + i * 230, 2020 + yo], [X0 - 320 + i * 230, 1940 + yo], [X0 - 250 + i * 230, 2020 + yo], [X0 - 250 + i * 230, 2700]], 4), '#dfe6ef', '#7a7580', 4, 2820 + i * 3);
  bgPart(rect(X0 + 700, 1940 + yo, X0 + 820, 2700), '#f6f3ea', '#7a7580', 4, 2850);
  poly(B.f, rect(X0 - 1200, 2700, X0 + 1200, 3900), '#d8d2c6', 1, { seed: 2852 });
  for (let i = 0; i < 8; i++) line(B.l, [[X0 - 1200 + i * 320, 2700], [X0 - 1500 + i * 400, 3900]], { w: 3, col: '#c4bdb0', seed: 2853 + i });
  nishan(PROP, X0 + 760, 1240 + yo, 1.3, 2840, t, 0.8);
  // seva table: a big steel pateela of milk
  part(FG, rect(X0 - 560, 2960, X0 - 120, 3020), { col: K.woodD, p: 1, seed: 2870 }, { w: 4, col: K.ink, seed: 2871 });
  for (const sg of [-1, 1]) part(FG, rect(X0 - 340 + sg * 190 - 14, 3020, X0 - 340 + sg * 190 + 14, 3300), { col: K.woodD, p: 1, seed: 2872 + sg }, { w: 3, col: K.ink, seed: 2874 + sg });
  part(FG, smooth([[X0 - 490, 2960], [X0 - 510, 2790], [X0 - 180, 2790], [X0 - 200, 2960]], 3), { col: '#c9ccd6', p: 1, seed: 2876 }, { w: 4, col: K.ink, seed: 2877 });
  part(FG, oval(X0 - 345, 2790, 165, 26, 24), { col: '#fbf7ec', p: 1, seed: 2878 }, { w: 3, col: K.ink, seed: 2879 });
  for (let i = 0; i < 3; i++) { const u = ((t * 0.5) + i / 3) % 1; line(FX, smooth([[X0 - 400 + i * 50, 2770 - u * 200], [X0 - 380 + i * 50 + 20 * Math.sin(t * 2 + i), 2710 - u * 200], [X0 - 400 + i * 50, 2650 - u * 200]], 4, false), { w: 9, col: '#ffffff', p: 0.5 * (1 - u), seed: 2880 + i }); }
}
// ——— text: chips, title, end card ———
const SUBY = 1560;
const SUBCOL = { A: '#ffe9a8', D: '#ffd9a8', H: K.white, N: K.white };
const WHO = { A: 'अंश', D: 'दादाजी' };
function subTo(t) {
  const S = SUBS.find(s => t >= s.t0 && t < s.t1); if (!S) return;
  const txt = S.scr ?? S.text; if (!txt) return;
  const lines = txt.split('|'), size0 = 66, lh = size0 * 1.28;
  const g = SUBK.g; g.save(); g.font = `700 ${size0}px Kalam`; const tw = Math.max(...lines.map(l => g.measureText(l).width)); g.restore();
  const sc = tw > 980 ? 980 / tw : 1, size = size0 * sc;
  const g2 = SUBT.g, top = SUBY - 60, bot = SUBY + (lines.length - 1) * lh * sc + 40;
  const grd = g2.createLinearGradient(0, top - 60, 0, bot + 60); grd.addColorStop(0, 'rgba(0,0,0,0)'); grd.addColorStop(0.3, 'rgba(0,0,0,0.45)'); grd.addColorStop(0.7, 'rgba(0,0,0,0.45)'); grd.addColorStop(1, 'rgba(0,0,0,0)');
  g2.save(); g2.fillStyle = grd; g2.fillRect(0, top - 60, W, bot - top + 120); g2.restore();
  if (WHO[S.who]) { const nw = 26 + 19 * WHO[S.who].length; box(540, top - 18, nw / 2 + 16, 28, SUBCOL[S.who]); wtext(SUBT, WHO[S.who], 540, top - 6, { screen: true, size: 36, weight: 700, col: K.ink, seed: 5, tilt: 0 }); }
  lines.forEach((ln, i) => wtext(SUBT, ln, 540, SUBY + 24 + i * lh * sc, { screen: true, size, weight: 700, col: SUBCOL[S.who], outline: 9, reveal: pr(t, S.t0 + i * 0.3, S.t0 + i * 0.3 + 0.4), seed: 11 + S.t0 * 3 + i, tilt: 0 }));
}
export const TEXTS = t => { const S = SUBS.find(s => t >= s.t0 && t < s.t1); const tx = S && (S.scr ?? S.text); if (!tx) return []; const n = tx.split('|').length; return [{ id: 's' + S.t0, text: tx.replace(/\|/g, ' '), x0: 20, y0: SUBY - 110, x1: 1060, y1: SUBY + 60 + (n - 1) * 85 }]; };
const CHIPS = [[12.4, 17.6, 'चमकौर की गढ़ी'], [18.3, 21.5, 'ठंडा बुर्ज · सरहिंद'], [27.8, 31.0, 'बाबा मोती राम मेहरा'], [32.7, 35.8, 'सरहिंद का दरबार'], [36.0, 38.6, 'शर्त: धर्म छोड़ दो'], [39.0, 41.8, 'छोटा दरवाज़ा — ताकि सिर झुके'], [42.6, 44.8, 'सिर नहीं झुका'],
  [51.4, 53.9, '9 और 6 साल'], [54.4, 57.8, 'दीवान टोडर मल'], [58.0, 61.5, 'दुनिया की सबसे महँगी ज़मीन'], [72.0, 75.7, 'शहीदी सप्ताह · नमन']];
function chips(t) {
  const L = CHIPS.find(l => t >= l[0] && t < l[1]); if (!L) return;
  const g = SUBT.g; g.save(); g.font = '700 56px Kalam'; const w = g.measureText(L[2]).width; g.restore();
  const big = /9 और 6|सबसे महँगी|नहीं झुका|शर्त/.test(L[2]);
  box(540, 760, w / 2 + 40, 56, big ? 'rgba(150,60,10,0.95)' : 'rgba(10,10,18,0.9)');
  wtext(SUBT, L[2], 540, 781, { screen: true, size: 56, weight: 700, col: big ? K.white : KESRI_L, reveal: pr(t, L[0] + 0.1, L[0] + 0.5), seed: 61 + L[0], tilt: 0 });
}
function title(t) {
  if (t < 10.0 || t > 12.8) return;
  const u = back1(pr(t, 10.0, 10.35)), fade = 1 - pr(t, 12.4, 12.8);
  box(540, 880, 360 * u + 1, 100 * u + 1, `rgba(10,10,18,${0.95 * fade})`);
  wtext(SUBT, 'ठंडा बुर्ज', 540, 915, { screen: true, size: 112 * u + 1, weight: 700, col: KESRI_L, seed: 81, tilt: 0, p: fade });
  const w = back1(pr(t, 10.5, 10.8)); box(540, 1035, 270 * w + 1, 40 * w + 1, `rgba(150,60,10,${0.95 * fade})`);
  wtext(SUBT, 'चार साहिबज़ादों की कहानी', 540, 1053, { screen: true, size: 48 * w + 1, weight: 700, col: K.white, seed: 82, tilt: 0, p: fade });
}
function endCard(t) {
  if (t < END) return;
  const g = SUBT.g; g.save(); g.fillStyle = 'rgba(10,8,12,0.95)'; g.fillRect(0, 1180, W, 740); g.restore();
  wtext(SUBT, 'नमन 🙏 चार साहिबज़ादे', 540, 1290, { screen: true, size: 70, weight: 700, col: KESRI_L, reveal: pr(t, END + 0.05, END + 0.4), seed: 90, tilt: 0 });
  wtext(SUBT, 'उसे भेजो जिसे ये कहानी पता होनी चाहिए', 540, 1395, { screen: true, size: 54, weight: 700, col: '#ffe9c8', reveal: pr(t, END + 0.4, END + 0.8), seed: 91, tilt: 0 });
  const u = back1(pr(t, END + 0.9, END + 1.2)); box(540, 1520, 340 * u + 1, 56 * u + 1, 'rgba(150,60,10,0.97)');
  wtext(SUBT, 'अगला पन्ना कल', 540, 1544, { screen: true, size: 64 * u + 1, weight: 700, col: K.white, seed: 93, tilt: 0 });
  wtext(SUBT, 'Subscribe & Follow करो · @pannapalatkahani', 540, 1650, { screen: true, size: 44, weight: 700, col: KESRI_L, reveal: pr(t, END + 1.3, END + 1.8), seed: 94, tilt: 0 });
}

// ——— events (for the mix) ———
export const EV = [];
const ev = (t, type, o = {}) => EV.push({ t: +t.toFixed(3), type, ...o });
SUBS.forEach(S => { if (S.vo) ev(S.vt, 'voice', { id: S.vo, who: S.who }); });
ev(0, 'room', { dur: 10.0 }); ev(10.0, 'whoosh'); ev(10.0, 'wind', { dur: 8.0 }); ev(18.0, 'wind', { dur: 13.0 }); ev(27.6, 'step'); ev(31.0, 'room', { dur: 1.3 }); ev(32.3, 'whoosh'); ev(33.2, 'slide'); ev(37.6, 'clink');
ev(38.7, 'whoosh'); ev(40.8, 'step'); ev(41.8, 'step'); ev(42.8, 'step'); ev(44.9, 'whoosh'); for (let i = 0; i < 15; i++) ev(45.2 + i * (T_LAST - 45.2) / 15, 'brick'); ev(T_LAST, 'gong'); ev(T_LAST, 'silence', { dur: 1.2 }); ev(54.0, 'whoosh'); ev(57.2, 'coin');
ev(61.6, 'room', { dur: 8.0 }); ev(65.6, 'silence', { dur: 1.1 }); ev(67.4, 'razai'); ev(70.2, 'step'); ev(70.8, 'step'); ev(71.6, 'whoosh'); ev(71.6, 'birds', { dur: 4.2 }); ev(END, 'write', { dur: 1.6 });
[['A', 0], ['B', 3.3], ['C', 10.0], ['D', 18.0], ['E', 27.4], ['E2', 31.0], ['F', 32.3], ['G', 38.7], ['H', 44.9], ['I', T_LAST], ['I2', 51.0], ['J', 54.0], ['K', 61.6], ['K2', 65.6], ['K3', 66.8], ['L', 71.6], ['Z', END]].forEach(([id, t]) => ev(t, 'cue', { id }));

// ——— one frame ———
export function frame(comp, t) { return frameS(comp, toStory(t)); }
function frameS(comp, t) {
  const S = shotAt(t), set = S[2];
  const e = ss((t - S[0]) / (S[1] - S[0]));
  CAM.x = lerp(S[3][0], S[4][0], e); CAM.y = lerp(S[3][1], S[4][1], e); CAM.s = lerp(S[3][2], S[4][2], e);
  const [shx, shy] = shake(t); CAM.x += shx / CAM.s; CAM.y += shy / CAM.s;
  BOIL.amp = 0;
  [PE, PROP, FG].forEach(clearGroup);
  [BG.f, BG.l, GLOW, FX, SUBK, SUBT].forEach(clear);
  const tint = (col, a) => { const g = FX.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); };
  const flash = (t0, d, col = '#ffffff', a0 = 0.6) => { if (t > t0 && t < t0 + d) tint(col, a0 * (1 - pr(t, t0, t0 + d))); };
  let vig = 0.45;
  if (set === 'room') {
    const start = t < 10, cocoon = t < 66.8, up = t >= 66.8 && t < END, empty = t >= END, feetShot = t >= 69.6 && t < 71.6;
    drawRoom(t, { cocoon, empty: !cocoon });
    if (t < T_WEAR && !feetShot) { jutti(FG, 765, 2900, 0.8, '#d9601e', 3000); jutti(FG, 805, 2930, 0.8, '#d9601e', 3010); }   // Ansh's own small juttis by the bed
    const ax = 640, ahy = 2150, ak = 1.0;
    if (cocoon) {   // Ansh in the razai cocoon
      const sp = (a, b) => talking(t, a, b) === 'open';
      let exp, tears = false;
      if (t < 3.2) exp = { eyes: 'squeeze', brows: 'angry', mouth: sp(0.2, 3.0) ? 'yell' : 'flat' };
      else if (t < 7.0) exp = { eyes: 'open', brows: 'flat', mouth: 'small' };
      else if (t < 10) exp = { eyes: 'open', brows: 'up', mouth: 'o' };
      else if (t < 32.3) exp = { eyes: 'teary', brows: 'worried', mouth: 'small' };
      else if (t < 65.6) exp = { eyes: 'teary', brows: 'sad', mouth: 'sad' }, tears = t > 63.6;
      else exp = { eyes: 'squeeze', brows: 'sad', mouth: 'cry' }, tears = true;
      person3(PROP, bust('anshBed', ax + Math.sin(t * 40) * (t < 3.2 ? 1.5 : 0), ahy, ak, t, { L: 200, exp, look: t < 3.2 ? [0, 0] : t >= 61.6 ? [0.3, 0.6] : [0.8, -0.2], tears, blush: t < 3.2 || t > 65.6 }), 100);
      razaiFront(t, ax, ahy, ak);
    }
    const dx = 1180, dgy = 2820, dk = 1.0, dhy = dgy - AH * dk;
    if (start || up || empty) {
      const talkD = t >= 3.3 && t < 10.0, warm = up;
      if (!empty) person3(PE, stand('dadaji', dx, dgy, dk, t, { exp: warm ? { eyes: 'teary', brows: 'up', mouth: 'smile' } : talkD ? { eyes: 'open', brows: 'calm', mouth: talking(t, 3.3, 10.0) } : { eyes: 'calm', brows: 'calm', mouth: 'smile' }, look: [-0.8, 0.2],
        pose: { L: 'open', R: talkD ? 'point' : 'open' }, hands: talkD ? { L: [dx - 70, dhy + 330], R: [dx - 150, dhy + 210] } : warm ? { L: [dx - 120, dhy + 250], R: [dx + 70, dhy + 330] } : undefined, tears: warm }), 300);
    }
    if (up && !feetShot) {   // Ansh stands by the bed, wiping his eyes, ready to go
      const kx = 700, kgy = 2820, khy = kgy - AH * 0.82 - 18 * 0.82;
      person3(FG, stand('anshBed', kx, kgy, 0.82, t, { exp: { eyes: 'open', brows: 'flat', mouth: talking(t, 66.8, 69.2) }, look: [0.8, -0.3], tears: true, pose: { L: 'open', R: 'fist' }, hands: { L: [kx - 70, khy + 280], R: [kx + 40, khy + 70] } }), 500);
    }
    if (feetShot) {   // his feet come down into the small juttis — the same step as at the door
      const u = ei(pr(t, 69.8, 70.9));
      for (const [k, fx, jy] of [[0, 765, 2900], [1, 805, 2930]]) {
        const fy = lerp(jy - 260, jy - 4, clamp(u * 1.15 - k * 0.15));
        part(FG, tube([[fx + 4, fy - 520], [fx + 4, fy - 30]], 46, 40), { col: '#2c3c5c', p: 1, seed: 3100 + k }, { w: 4, col: K.ink, seed: 3102 + k });
        part(FG, smooth([[fx - 34, fy - 30], [fx + 40, fy - 32], [fx + 56, fy - 6], [fx - 30, fy]], 3), { col: K.skinM, p: 1, seed: 3104 + k }, { w: 3.5, col: K.ink, seed: 3106 + k });
        jutti(FG, fx, jy, 0.8, '#d9601e', 3110 + k * 10);
      }
    }
    if (t < 10 || (t >= 61.6 && t < 66.8)) tint('#0a1028', 0.18);
    vig = empty ? 0.35 : t >= 61.6 && t < 66.8 ? 0.55 : 0.4;
  } else if (set === 'chamkaur') { drawChamkaur(t); vig = 0.6; }
  else if (set === 'burj') { drawBurj(t); vig = 0.6; }
  else if (set === 'burjIn') { drawBurjIn(t); tint('#0a1430', 0.12); vig = 0.6; }
  else if (set === 'milk') { drawMilk(t); vig = 0.6; }
  else if (set === 'darbar') { drawDarbar(t); vig = 0.6; }
  else if (set === 'door') { drawDoor(t); vig = 0.55; }
  else if (set === 'wall') { drawWall(t); if (t >= T_LAST && t < 50.6) tint('#000000', 0.85 * (1 - pr(t, 50.2, 50.6))); vig = 0.65; }
  else if (set === 'coins') { drawCoins(t); vig = 0.4; }
  else if (set === 'gurdwara') {
    drawGurdwara(t);
    const X0 = 29000, kx = X0 - 20, kgy = 3120, kk = 0.82, khy = kgy - AH * kk - 18 * kk;
    const ka = person3(PE, stand('ansh', kx, kgy, kk, t, { exp: { eyes: 'happy', brows: 'up', mouth: 'smile' }, look: [1, 0], pose: { L: 'open', R: 'grip' }, hands: { L: [kx - 60, khy + 300], R: [kx + 150, khy + 230] } }), 600);
    part(PE, smooth([[ka.R[0] + 4, ka.R[1] - 46], [ka.R[0] + 50, ka.R[1] - 46], [ka.R[0] + 44, ka.R[1] + 30], [ka.R[0] + 10, ka.R[1] + 30]], 2), { col: '#c9ccd6', p: 1, seed: 620 }, { w: 3, col: K.ink, seed: 621 });   // steel glass
    for (let i = 0; i < 2; i++) { const u = ((t * 0.6) + i / 2) % 1; line(FX, smooth([[ka.R[0] + 20 + i * 14, ka.R[1] - 56 - u * 90], [ka.R[0] + 30 + i * 14, ka.R[1] - 90 - u * 90], [ka.R[0] + 20 + i * 14, ka.R[1] - 120 - u * 90]], 4, false), { w: 6, col: '#ffffff', p: 0.5 * (1 - u), seed: 622 + i }); }
    const sx0 = X0 + 300, sgy = 3120, sk = 0.95;
    person3(PE, stand('sangat', sx0, sgy, sk, t, { exp: { eyes: 'happy', brows: 'up', mouth: 'smile' }, look: [-1, 0.3], pose: { L: 'open', R: 'open' }, hands: { L: [sx0 - 140, sgy - AH * sk + 260], R: [sx0 + 70, sgy - AH * sk + 330] } }), 700);
    const dxx = X0 + 520, dgy2 = 3040, dk2 = 0.75;
    person3(PE, stand('dadaji', dxx, dgy2, dk2, t, { exp: { eyes: 'happy', brows: 'up', mouth: 'smile' }, look: [-1, 0] }), 800);
    vig = 0.3;
  }
  if (!NOSUBS) { subTo(t); chips(t); }
  title(t);
  endCard(t);
  finish(comp, vig);
}

// ——— design sheet: ?test=cast ———
export function testFrame(comp, t, test) {
  [PE, PROP, FG].forEach(clearGroup); [BG.f, BG.l, GLOW, FX, SUBK, SUBT].forEach(clear); BOIL.amp = 0;
  CAM.x = 40000; CAM.y = 2400; CAM.s = 1.0;
  const W0 = 39460, H0 = 1440;
  poly(BG.f, rect(39000, 1000, 41000, 3800), '#e9e2d2', 1, { seed: 1 });
  const lab = (x, y, a, b) => { tag(x, y, a, K.ink, 44, 'rgba(255,255,255,0.92)'); if (b) wtext(SUBT, b, x, y + 58, { screen: true, size: 30, weight: 700, col: '#3a3540', seed: 3 + x, tilt: 0 }); };
  const dk = 0.95, dx = W0 + 300, dgy = H0 + 1100;
  person3(PE, stand('dadaji', dx, dgy, dk, t, { exp: { eyes: 'open', brows: 'calm', mouth: 'smile' }, look: [0.3, 0] }), 100);
  lab(300, 1180, 'दादाजी', 'नीली पगड़ी · सफ़ेद दाढ़ी · शॉल');
  const ak = 0.95, ax = W0 + 780, agy = H0 + 1100;
  person3(PROP, stand('ansh', ax, agy, ak, t, { exp: { eyes: 'happy', brows: 'up', mouth: 'smile' }, look: [-0.3, 0] }), 300);
  lab(780, 1180, 'अंश · 8', 'केसरी पटका');
  person3(FG, bust('anshBed', W0 + 300, H0 + 1560, 1.1, t, { L: 160, exp: { eyes: 'squeeze', brows: 'angry', mouth: 'yell' } }), 500);
  person3(FG, bust('dadaji', W0 + 780, H0 + 1560, 1.1, t, { L: 160, exp: { eyes: 'teary', brows: 'up', mouth: 'smile' }, tears: true }), 700);
  finish(comp, 0.15);
}
