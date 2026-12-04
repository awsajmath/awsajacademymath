// Before/after screenshots for ops-algebra-strand, served from disk through Playwright routing (no local server needed).
//   node handoff/ops-algebra-strand/shots.js OUTDIR
// Writes, at 1366 px: lesson list of the Operations & Algebraic Thinking block and of the last block before Enrichment,
// Standard pacing, for Grades 2 to 5; the Intervention pathway page (all strands) and, when it exists, the Operations and
// Algebra strand page. Also prints each block's lesson list.
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..') + '/';
const OUT = path.resolve(process.argv[2] || path.join(__dirname, 'shots'));
fs.mkdirSync(OUT, { recursive: true });
async function page(b) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  await p.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.host !== 'site.local') return r.fulfill({ status: 204, body: '' });
    let f = ROOT + decodeURIComponent(u.pathname).replace(/^\//, '');
    if (f.endsWith('/')) f += 'index.html';
    return fs.existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' });
  });
  return p;
}
(async () => {
  const b = await chromium.launch();
  const p = await page(b);
  await p.goto('http://site.local/index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  const log = [];
  for (const g of ['G2', 'G3', 'G4', 'G5']) {
    await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(150);
    await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maUnits [data-unit]');
    await p.waitForFunction(() => !/Loading the lessons/.test(document.querySelector('#maLessonList').textContent), null, { timeout: 20000 });
    const blocks = await p.evaluate(() => [...document.querySelectorAll('#maUnits [data-unit]')].map(e => ({ id: e.dataset.unit, t: e.innerText.replace(/\s+/g, ' ').trim() })));
    log.push(`${g}: ` + blocks.map(x => x.id + '=' + x.t).join(' | '));
    const pick = blocks.filter(x => /Operations & Algebraic|Operations and Algebra/.test(x.t));
    const core = blocks.filter(x => x.id !== 'E'); const last = core[core.length - 1];
    if (!pick.includes(last)) pick.push(last);
    for (const x of pick) {
      await p.click(`#maUnits [data-unit="${x.id}"]`); await p.waitForTimeout(300);
      if (await p.$('#maLessonList [data-pace-btn="Standard"]')) { await p.click('#maLessonList [data-pace-btn="Standard"]'); await p.waitForTimeout(300); }
      const name = `${g.toLowerCase()}-block${x.id}-${x.t.replace(/^D\d+ /, '').replace(/This week/, '').trim().toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/-+$/, '')}.png`;
      await (await p.$('#maLessonList')).screenshot({ path: path.join(OUT, name) });
      const rows = await p.evaluate(() => [...document.querySelectorAll('#maLessonList [data-lesson-row]')].map(r => r.dataset.week + ' ' + (r.dataset.lessonUnit || '-') + ' ' + r.querySelector('.t b').textContent));
      log.push(`  ${name}\n    ` + rows.join('\n    '));
    }
  }
  const q = await page(b);
  await q.goto('http://site.local/lessons/intervention/'); await q.waitForTimeout(2500);
  await q.screenshot({ path: path.join(OUT, 'intervention-strands.png'), fullPage: true });
  if (fs.existsSync(path.join(ROOT, 'lessons/intervention/operations-algebra/index.html'))) {
    await q.goto('http://site.local/lessons/intervention/operations-algebra/'); await q.waitForTimeout(2500);
    await q.screenshot({ path: path.join(OUT, 'strand-operations-algebra.png'), fullPage: true });
  }
  fs.writeFileSync(path.join(OUT, 'lesson-lists.txt'), log.join('\n') + '\n');
  console.log(log.join('\n').slice(0, 4000));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
