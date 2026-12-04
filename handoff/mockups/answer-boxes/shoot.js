// node shoot.js : screenshot every boxes-*.html here to a PNG (deviceScaleFactor 2)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const ctx = await b.newContext({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  for (const f of fs.readdirSync(__dirname).filter(f => /^boxes-.*\.html$/.test(f))) {
    await p.goto('file://' + path.join(__dirname, f)); await p.waitForFunction(() => document.body.dataset.ready === '1');
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, f.replace('.html', '.png')), fullPage: true }); console.log(f);
  }
  await b.close();
})();
