// node check_pages.js <papers dir> [shots dir] : overflow check on every paper (no screenshots unless a shots dir is given
// and then only for the files listed after it). Checks: a card below the page bottom, a card or row wider than its box,
// and the family strip running into the footer.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [dir] = process.argv.slice(2);
  let b;
  try { b = await chromium.launch(); } catch (e) { b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }); }
  const p = await b.newPage({ viewport: { width: 900, height: 1300 } });
  let bad = 0, n = 0;
  for (const slug of fs.readdirSync(dir).sort()) {
    for (const f of ['warmup.html', 'homework.html']) {
      const file = path.resolve(dir, slug, f);
      if (!fs.existsSync(file)) continue;
      await p.goto('file://' + file, { waitUntil: 'load' });
      const r = await p.evaluate(() => {
        const out = [];
        document.querySelectorAll('.page').forEach((pg, i) => {
          const pr = pg.getBoundingClientRect();
          const foot = pg.querySelector('.foot');
          const fr = foot ? foot.getBoundingClientRect() : null;
          pg.querySelectorAll('.card, .fam, .tw table').forEach((c, j) => {
            const r = c.getBoundingClientRect();
            if ((fr && r.bottom > fr.top + 1) || r.bottom > pr.bottom - 8) out.push(`p${i + 1} ${c.className.split(' ')[0]}${j} runs into the footer or off the page`);
            if (c.scrollWidth > c.clientWidth + 1) out.push(`p${i + 1} ${c.className.split(' ')[0]}${j} too wide`);
          });
        });
        return out;
      });
      n++;
      if (r.length) { bad++; console.log(slug, f, r.join('; ')); }
    }
  }
  console.log(`checked ${n} papers, ${bad} with problems`);
  await b.close();
})();
