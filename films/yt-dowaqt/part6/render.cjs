// node render.cjs [from] [to] : frames/fNNNN.html -> frames/fNNNN.png (2 parallel pages)
(async () => {
  const { chromium } = require('playwright');
  const fs = require('fs'), path = require('path');
  const dir = path.join(__dirname, 'frames');
  let files = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  const a = +(process.argv[2] || 0), b = +(process.argv[3] || files.length);
  files = files.slice(a, b);
  const br = await chromium.launch();
  const work = async (list) => {
    const p = await br.newPage({ viewport: { width: 1920, height: 1080 } });
    for (const f of list) {
      await p.goto('file://' + path.join(dir, f));
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: path.join(dir, f.replace('.html', '.png')) });
    }
  };
  const half = Math.ceil(files.length / 2);
  await Promise.all([work(files.slice(0, half)), work(files.slice(half))]);
  await br.close();
})();
