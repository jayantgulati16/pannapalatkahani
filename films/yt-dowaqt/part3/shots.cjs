// node shots.cjs 120 156 ... : render only these frame indices
(async () => {
  const { chromium } = require('playwright'); const path = require('path');
  const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const k of process.argv.slice(2)) {
    const f = path.join(__dirname, 'frames', 'f' + String(k).padStart(4, '0'));
    await p.goto('file://' + f + '.html'); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: f + '.png' });
  }
  await br.close();
})();
