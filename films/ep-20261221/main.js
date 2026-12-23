// Entry: renders the film; ?test=model draws a model sheet
import { makeComp } from './gl.js';
import { BOIL } from './crayon.js';
const Q = new URLSearchParams(location.search);
const comp = makeComp(document.getElementById('gl'));
await Promise.all(['400 40px Kalam', '700 40px Kalam'].map(f => document.fonts.load(f, 'अआ बारिश ab')));
const M = await import('./film.js');
// time map (tmap.js): video time τ -> film time; ?film=1 renders raw film time (stills/comic use film times)
const TM = Q.get('film') ? null : await import('./tmap.js').catch(() => null);
const lin = (x, A, B) => { if (x <= A[0]) return B[0] + x - A[0]; for (let i = 1; i < A.length; i++) if (x <= A[i]) return B[i - 1] + (x - A[i - 1]) * (B[i] - B[i - 1]) / (A[i] - A[i - 1]); return B[B.length - 1] + x - A[A.length - 1]; };
const toFilm = τ => TM ? lin(τ, TM.TV, TM.TF) : τ, toVideo = t => TM ? lin(t, TM.TF, TM.TV) : t;
window.DUR = TM ? +toVideo(M.DUR).toFixed(3) : M.DUR;
window.EV = TM ? M.EV.map(e => { const o = { ...e, t: +toVideo(e.t).toFixed(3) }; if (e.dur != null) o.dur = +(toVideo(e.t + e.dur) - toVideo(e.t)).toFixed(3); return o; }) : M.EV;
window.TEXTS = M.TEXTS;
const test = Q.get('test');
window.render = τ => { const t = toFilm(τ); BOIL.step = Math.floor(τ * 12 + 1e-6); test ? M.testFrame(comp, t, test) : M.frame(comp, t); };
window.READY = true;
