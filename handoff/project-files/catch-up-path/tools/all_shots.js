// node all_shots.js PORT OUTDIR (site served from the repo root)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const PORT = process.argv[2];
const OUT = process.argv[3];
const B = 'http://localhost:' + PORT + '/lessons/intervention/';
const M = 'multiplication-division-operations';

async function run(b, D, info, job) {
  const [id, view, mode, shot] = job;
  const p = await b.newPage({ viewport: { width: 1366, height: 900 }, deviceScaleFactor: shot ? 1.5 : 1 });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.addInitScript(() => { window.AWSAJ_TODAY = '2026-12-30'; });
  await p.goto(B + id + '/');
  await p.waitForSelector('.pw-views [data-view=catch]');
  await p.waitForTimeout(1800);
  await p.click('.pw-views [data-view=' + view + ']');
  await p.addScriptTag({ path: path.join(__dirname, 'mock.js') });
  await p.addScriptTag({ path: path.join(__dirname, 'all.js') });
  await p.evaluate(() => document.querySelectorAll('body *').forEach(e => {
    const q = getComputedStyle(e).position;
    if (q === 'fixed') e.style.setProperty('visibility', 'hidden', 'important');
    if (q === 'sticky') e.style.setProperty('position', 'static', 'important');
  }));
  if (view === 'catch') await p.evaluate(d => { window.cuMock(d); }, D);
  const r = mode ? await p.evaluate(a => window.allMock(a[0], a[1]), [mode, view]) : { h: await p.evaluate(() => document.documentElement.scrollHeight) };
  console.log(id.slice(0, 12), view, mode, JSON.stringify(r));
  if (shot) {
    await p.waitForTimeout(300);
    const y = await p.evaluate(() => document.querySelector('.pc-bar').getBoundingClientRect().top + scrollY - 14);
    const n = (mode || 'now') + '-' + view;
    info[n] = { h: r.h, total: r.total };
    await p.screenshot({ path: OUT + '/' + n + '.png', fullPage: true, clip: { x: 0, y, width: 1366, height: Math.min(2700, r.h - y) } });
  }
  await p.close();
}

(async () => {
  const b = await chromium.launch();
  const D = await (await fetch(B + 'catchup.json')).json();
  const info = {};
  const jobs = [[M, 'crit', '', true]];
  for (const m of ['A', 'B']) for (const v of ['catch', 'crit', 'full']) jobs.push([M, v, m, true]);
  for (const id of ['fractions-decimals-percentages', 'geometry']) for (const v of ['catch', 'full']) jobs.push([id, v, 'B', false]);
  const worker = async () => { while (jobs.length) await run(b, D, info, jobs.shift()); };
  await Promise.all([worker(), worker(), worker()]);
  fs.writeFileSync(OUT + '/all.json', JSON.stringify(info));
  await b.close();
})();
