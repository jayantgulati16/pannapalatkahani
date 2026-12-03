// Transparent PNG frames of the flat cast: node films/ep-20261205f/png.mjs <q> <outdir> <t0> <t1> <fps>   (one browser)
import fs from 'fs'; import path from 'path';
import { openDemo, closeServer } from '../../core/render/page.mjs';
const [q, out, t0, t1, fps] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const { browser, page } = await openDemo('films/ep-20261205f', { w: 1080, h: 1920, q, warnings: true });
const a = +t0, b = +t1, f = +fps || 24;
for (let i = Math.round(a * f); i <= Math.round(b * f); i++) {
  const url = await page.evaluate(t => { window.render(t); return window.OUT.toDataURL('image/png'); }, i / f);
  fs.writeFileSync(path.join(out, String(i).padStart(5, '0') + '.png'), Buffer.from(url.split(',')[1], 'base64'));
}
await browser.close(); closeServer(); console.log('ok');
