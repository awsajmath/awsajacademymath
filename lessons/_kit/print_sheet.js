// Prints a render_sheet2 HTML file to an A4 PDF with Chrome, after its page-filling script has run.
//   node print_sheet.js sheet.html out.pdf      (prints a one-line JSON report)
// Uses Playwright from PLAYWRIGHT_PATH, the global install, or /opt/node-tools.
const path = require('path');
let pw;
for (const p of [process.env.PLAYWRIGHT_PATH, 'playwright', '/opt/node-tools/node_modules/playwright']) {
  if (!p) continue; try { pw = require(p); break; } catch (e) { }
}
if (!pw) { console.error('Playwright not found: npm install playwright'); process.exit(2); }
(async () => {
  const b = await pw.chromium.launch({ args: ['--no-sandbox'] });
  const pg = await b.newPage();
  await pg.goto('file://' + path.resolve(process.argv[2]));
  await pg.waitForFunction(() => window.__done === true, null, { timeout: 60000 });
  await pg.evaluate(() => document.fonts.ready);
  const report = await pg.evaluate(() => {
    const pages = [...document.querySelectorAll('.page')].map(p => {
      const b = p.querySelector('.pbody'); return { over: b.scrollHeight > b.clientHeight + 2 };
    });
    const yd = [...document.querySelectorAll('.page')].findIndex(p => p.querySelector('.sec-youdo'));
    // where each problem sits: page, top and bottom as a fraction of the page (the lesson player's guide follows this)
    const map = [];
    document.querySelectorAll('.page').forEach((pg, pi) => {
      const pr = pg.getBoundingClientRect();
      pg.querySelectorAll('[data-q]').forEach(el => { const r = el.getBoundingClientRect();
        map.push({ q: el.dataset.q, p: pi, t: +((r.top - pr.top) / pr.height).toFixed(4), b: +((r.bottom - pr.top) / pr.height).toFixed(4),
                   l: +((r.left - pr.left) / pr.width).toFixed(4), r: +((r.right - pr.left) / pr.width).toFixed(4) }); });
    });
    return { map, pages: pages.length, youdoPage: yd + 1, level: (window.__report||{}).level, overflow: pages.map((x, i) => x.over ? i + 1 : 0).filter(Boolean) };
  });
  await pg.pdf({ path: process.argv[3], format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 }, preferCSSPageSize: true });
  console.log(JSON.stringify(report));
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
