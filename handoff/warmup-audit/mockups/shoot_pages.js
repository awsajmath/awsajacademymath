// node shoot_pages.js <html file> <out prefix>: one PNG per .page, plus an overflow check.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [file, prefix] = process.argv.slice(2);
  let b;
  try { b = await chromium.launch(); } catch (e) { b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }); }
  const p = await b.newPage({ viewport: { width: 900, height: 1300 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.resolve(file), { waitUntil: 'load' });
  await p.waitForTimeout(700);
  const pages = await p.$$('.page');
  for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: `${prefix}-${i + 1}.png` });
  const bad = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const pr = pg.getBoundingClientRect();
      pg.querySelectorAll('.card').forEach((c, j) => {
        const r = c.getBoundingClientRect();
        if (r.bottom > pr.bottom - 14) out.push(`page ${i + 1} card ${j + 1} below page`);
        if (c.scrollWidth > c.clientWidth + 1) out.push(`page ${i + 1} card ${j + 1} too wide`);
      });
    });
    return out;
  });
  console.log(file, pages.length, 'pages', bad.length ? bad.join('; ') : 'no overflow');
  await b.close();
})();
