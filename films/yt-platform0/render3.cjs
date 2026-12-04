// node render3.cjs SHOT outdir t0 t1 fps [scale] [frameOffset] : renders a 3D-mix shot page over http
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [sid, out, t0, t1, fps, sc = '0.5', off = '0'] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: +sc });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(`http://127.0.0.1:8123/films/yt-platform0/shots/${sid}.html?s=${sc}`);
  await p.waitForFunction(() => window.READY3D === true, null, { timeout: 60000 }).catch(e => errs.push('READY3D timeout'));
  await p.evaluate(() => document.fonts.ready);
  const a = Math.round(+t0 * +fps), z = Math.round(+t1 * +fps);
  for (let i = a; i < z; i++) {
    await p.evaluate(t => window.setT(t), i / +fps);
    await p.screenshot({ path: `${out}/f${String(i + +off).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 88 });
  }
  if (errs.length) console.log(errs.slice(0, 5).join('\n'));
  await b.close();
})();
