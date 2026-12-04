// node render.cjs page.html outdir dur fps [t0]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [page_, out, dur, fps, t0='0', t1] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 0.5 });
  await p.goto('file://' + path.resolve(page_)); await p.evaluate(() => document.fonts.ready);
  const n = Math.round(+dur * +fps), a = Math.round(+t0 * +fps), z = t1 ? Math.round(+t1 * +fps) : n;
  for (let i = a; i < z; i++) {
    await p.evaluate(t => window.setT(t), i / +fps);
    await p.screenshot({ path: `${out}/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 88 });
  }
  await b.close();
})();
