// node shoot.js : screenshots current.html and variant-*.html to PNG (deviceScaleFactor 2)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ deviceScaleFactor: 2, viewport: { width: 900, height: 600 } });
  for (const f of fs.readdirSync(__dirname).filter(f => /^(current|variant-\d[a-z]?)\.html$/.test(f))) {
    await p.goto('file://' + path.join(__dirname, f));
    await p.evaluate(() => document.fonts.ready);
    await p.locator('#wrap').screenshot({ path: path.join(__dirname, f.replace('.html', '.png')) });
  }
  await b.close();
})();
