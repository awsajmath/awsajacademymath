// Screenshot one stretch of weeks of a grade's lesson list (Standard), files served from disk.
//   node handoff/ops-algebra-strand/weeks_shot.js OUT.png G3 W12 W15
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..') + '/';
const [, , OUT, G, A, Z] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1366, height: 900 }, deviceScaleFactor: 1 })).newPage();
  await p.route('**/*', r => { const u = new URL(r.request().url()); if (u.host !== 'site.local') return r.fulfill({ status: 204, body: '' });
    let f = ROOT + decodeURIComponent(u.pathname).replace(/^\//, ''); if (f.endsWith('/')) f += 'index.html';
    return fs.existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' }); });
  await p.goto('http://site.local/index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  await p.click(`#maTiles [data-tile=${G}]`); await p.waitForSelector('#maUnits [data-unit]');
  await p.waitForFunction(() => !/Loading the lessons/.test(document.querySelector('#maLessonList').textContent), null, { timeout: 20000 });
  const wn = w => +w.slice(1);
  for (const id of await p.evaluate(() => [...document.querySelectorAll('#maUnits [data-unit]')].map(e => e.dataset.unit))) {
    await p.click(`#maUnits [data-unit="${id}"]`); await p.waitForTimeout(300);
    if (await p.$('#maLessonList [data-pace-btn="Standard"]')) { await p.click('#maLessonList [data-pace-btn="Standard"]'); await p.waitForTimeout(300); }
    const box = await p.evaluate(([a, z]) => { const rs = [...document.querySelectorAll('#maLessonList [data-lesson-row]')].filter(r => +r.dataset.week.slice(1) >= a && +r.dataset.week.slice(1) <= z);
      if (!rs.length) return null; const t = Math.min(...rs.map(r => r.getBoundingClientRect().top + scrollY)), bt = Math.max(...rs.map(r => r.getBoundingClientRect().bottom + scrollY));
      const L = document.querySelector('#maLessonList').getBoundingClientRect();
      return { x: L.left, y: t - 8, width: L.width, height: bt - t + 16, rows: rs.map(r => r.dataset.week + ' ' + r.querySelector('.t b').textContent + (r.dataset.other ? ' [' + r.innerText.match(/Review|Early start|Extra lesson|Finishes a unit|Not in a unit yet/)?.[0] + ']' : '')) }; }, [wn(A), wn(Z)]);
    if (!box) continue;
    await p.screenshot({ path: OUT, clip: { x: box.x, y: box.y, width: box.width, height: box.height }, fullPage: true });
    console.log(`block ${id}:\n  ` + box.rows.join('\n  ')); break;
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
