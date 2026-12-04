(async()=>{
const { chromium } = require('playwright');
const path = require('path');
const files = process.argv.slice(2);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
for (const f of files) {
  await p.goto('file://' + path.resolve(f));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({ path: f.replace('.html', '.png') });
}
await b.close();
})();
