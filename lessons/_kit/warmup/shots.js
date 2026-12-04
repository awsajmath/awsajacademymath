// node shots.js <out dir> <file.html>:<pages>[:name] ...   screenshot pages of rendered papers (1-based, e.g. 1,2)
// e.g. node shots.js /tmp/s papers/g2-x/warmup.html:1,2:g2-warmup
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [out, ...specs] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1300 }, deviceScaleFactor: Number(process.env.DSF || 1) });
  for (const sp of specs) {
    const [file, pages, name] = sp.split(':');
    await p.goto('file://' + path.resolve(file), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const els = await p.$$('.page');
    for (const n of pages.split(',').map(Number)) {
      const f = path.join(out, `${name || path.basename(path.dirname(file)) + '-' + path.basename(file, '.html')}-p${n}.png`);
      await els[n - 1].screenshot({ path: f });
      console.log(f);
    }
  }
  await b.close();
})();
