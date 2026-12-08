// node render3d.cjs ID t0 t1 [fps=24] [scale=1] : http://127.0.0.1:8123/films/yt-dowaqt/set3d/shot.html -> plates/ID/fNNNN.jpg + ID.json (anchors)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [id, t0, t1, fps = '24', sc = '1'] = process.argv.slice(2);
  const out = path.join(__dirname, 'plates', id); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(`http://127.0.0.1:8123/films/yt-dowaqt/set3d/shot.html?id=${id}&s=${sc}`);
  await p.waitForFunction(() => window.READY3D === true, null, { timeout: 90000 }).catch(() => errs.push('READY3D timeout'));
  const A = {}; const a = Math.round(+t0 * +fps), z = Math.max(a + 1, Math.round(+t1 * +fps));
  for (let i = a; i < z; i++) {
    A[i] = await p.evaluate(t => window.setT(t), i / +fps);
    await p.screenshot({ path: `${out}/f${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 90 });
  }
  const jf = path.join(__dirname, 'plates', id + '.json'); let old = {}; try { old = JSON.parse(fs.readFileSync(jf)); } catch (e) {}
  fs.writeFileSync(jf, JSON.stringify(Object.assign(old, A)));
  if (errs.length) console.log(errs.slice(0, 6).join('\n'));
  await b.close();
})();
