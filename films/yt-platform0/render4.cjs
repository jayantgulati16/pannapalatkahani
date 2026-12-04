// node render4.cjs queue.json worker outdir [scale] | node render4.cjs --check timeline.json outdir [ids...]
const { chromium } = require('playwright'); const fs = require('fs');
const URL = id => `http://127.0.0.1:8123/films/yt-platform0/shots2/${id}.html`;
async function open(b, id, sc) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: sc }); const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(URL(id) + `?s=${sc}`);
  if (await p.$('#gl')) await p.waitForFunction(() => window.READY3D === true, null, { timeout: 90000 }).catch(() => errs.push('READY3D timeout'));
  await p.evaluate(() => document.fonts.ready); return [p, errs];
}
(async () => {
  const args = process.argv.slice(2); const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist'] });
  if (args[0] === '--check') {
    const tl = JSON.parse(fs.readFileSync(args[1])); const out = args[2]; const only = args.slice(3); fs.mkdirSync(out, { recursive: true });
    for (const s of tl.shots) { if (only.length && !only.includes(s.id)) continue; const [p, errs] = await open(b, s.id, 0.25);
      for (const [k, t] of [[0, s.t0 + 0.4], [1, (s.t0 + s.t1) / 2], [2, s.t1 - 0.4]]) { try { await p.evaluate(t => window.setT(t), t); } catch (e) { errs.push(String(e).slice(0, 160)); }
        await p.screenshot({ path: `${out}/${String(Math.round(s.out0 * 10)).padStart(5, '0')}_${s.id}_${k}.jpg`, type: 'jpeg', quality: 70 }); }
      if (errs.length) console.log(s.id, errs.slice(0, 3)); await p.close(); }
  } else {
    const [qf, w, out, sc = '0.5'] = args; const Q = JSON.parse(fs.readFileSync(qf))[+w]; const fps = 24; fs.mkdirSync(out, { recursive: true });
    for (const s of Q) { const [p, errs] = await open(b, s.id, +sc); const o0 = Math.round(s.out0 * fps), n = Math.round((s.t1 - s.t0) * fps);
      for (let i = 0; i < n; i++) { const f = `${out}/f${String(o0 + i).padStart(5, '0')}.jpg`; if (fs.existsSync(f)) continue;
        await p.evaluate(t => window.setT(t), s.t0 + i / fps); await p.screenshot({ path: f, type: 'jpeg', quality: 88 }); }
      if (errs.length) console.log(s.id, errs.slice(0, 3)); await p.close(); console.log('done', s.id); }
  }
  await b.close();
})();
