/* The answer key of each MW4K sheet, for the sheet page in the player (lessons/sheet/): home/mw4k_keys.json
   {sheet Drive id: answer key Drive id}, from the site's own list (window.WORKSHEETS in index.html). Ids only, no files.
   usage: (python3 -m http.server 8811 from the repo root) node lessons/_kit/build_mw4k_keys.js [port] */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto(`http://localhost:${process.argv[2] || 8811}/index.html`, { waitUntil: 'load' });
  await p.waitForFunction(() => window.WORKSHEETS && window.WORKSHEETS.s.length);
  const k = await p.evaluate(() => { const o = {}; WORKSHEETS.s.forEach(s => { if (s[0] && s[3]) o[s[0]] = s[3]; }); return o; });
  await b.close();
  fs.writeFileSync(path.resolve(__dirname, '..', '..', 'home', 'mw4k_keys.json'), JSON.stringify(k));
  console.log(Object.keys(k).length + ' answer keys');
})();
