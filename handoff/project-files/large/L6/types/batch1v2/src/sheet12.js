const { chromium } = require('playwright');
const fs = require('fs');
const { frame, css } = require('./base.js');
const { A, B } = require('./x12.js');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2250, height: 1000 }, deviceScaleFactor: 2 });
  const col = (hd, cls, line, s, pic) => `<div><div class="hd ${cls}">${hd}</div><div class="cap" style="font-weight:400;font-size:19px;color:#1d2433;margin:0 0 6px">${line}</div>
<div class="cap">Check it, step 7 of 7: rows appear one at a time; shown after the last row</div>${frame({ goal: s.goal, q: s.q(''), steps: s.steps, cur: 7, pic })}</div>`;
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}.hd.o{color:#4B5563}</style></head><body><div class="page"><h1>02b What 12 × 12 looks like in Check it: two options</h1>
<div class="cols">${col('OPTION A <small>all 12 strips</small>', 'o', 'All 12 strips of 12 and the 12s chart. Rows come in one at a time, 12 to 144.', A, A.pic(12))}
${col('OPTION B <small>recommended</small>', 'a', 'The first 10 strips join into one block, 10 × 12 = 120. Then 2 more strips come in: 132, 144.', B, B.pic(2))}</div></div></body></html>`;
  fs.writeFileSync('/tmp/l6v3/m-x12.html', html);
  await p.goto('file:///tmp/l6v3/m-x12.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  await (await p.$('.page')).screenshot({ path: '/tmp/l6v3/out/02b-check-it-12x12.png' });
  console.log('wrote 02b');
  await b.close();
})();
