// node shoot_sheets.js DIR [names...]  -> DIR/<name>.png, a full-page shot of each DIR/<name>.html (model_sheet.py html)
const {chromium} = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]);
const names = process.argv.slice(3).length ? process.argv.slice(3) : fs.readdirSync(dir).filter(f => f.endsWith('.html')).map(f => f.slice(0, -5));
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1600, height: 900}});
  for (const n of names) {
    await p.goto('file://' + path.join(dir, n + '.html'), {waitUntil: 'load'}); await p.waitForTimeout(300);
    await p.screenshot({path: path.join(dir, n + '.png'), fullPage: true});
    console.log(n);
  }
  await b.close();
})();
