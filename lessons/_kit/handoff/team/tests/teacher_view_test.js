/* Tests must see a lesson as a teacher sees it (teacher_view.js).
   1. Every script in this folder that opens a browser has the line require('./teacher_view.js').
   2. A lesson opened by a test, with nothing added to the address, is the teacher's lesson: the A+ layout, the one bar, the "I can" line on,
      no tour over it. The old layouts still open when the address asks for them, and ?tour=1 still opens the tour.
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/teacher_view_test.js PORT */
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const PORT = +(process.argv[2] || 8977), L = `http://127.0.0.1:${PORT}/lessons/g3-fractions-on-a-number-line/index.html`;
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
for (const f of fs.readdirSync(__dirname).filter(f => f.endsWith('.js') && !/^(teacher_view|tools_ready)\.js$/.test(f))) {
  const s = fs.readFileSync(path.join(__dirname, f), 'utf8');
  if (/\bchromium\b/.test(s)) ok(/^require\('\.\/teacher_view\.js'\);/m.test(s), `${f} opens a browser without require('./teacher_view.js')`);
}
(async () => {
  const b = await chromium.launch();
  const open = async (q, by) => {
    const c = by === 'page' ? null : await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }), p = c ? await c.newPage() : await b.newPage({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
    await p.goto(L + q); await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.nav && window.AwsajStems && window.AwsajBar, null, { timeout: 60000 }); await p.waitForTimeout(3000);
    const r = await p.evaluate(() => ({ robot: navigator.webdriver, aplus: document.documentElement.classList.contains('aplus'), bar: AwsajBar.on, ican: AwsajStems.ican(), tour: !!(window.AwsajTour && document.querySelector('#flTour')) }));
    await p.close(); if (c) await c.close(); return r;
  };
  for (const by of ['context', 'page']) {
    const r = await open('', by); ok(!r.robot && r.aplus && r.bar && r.ican && !r.tour, `opened with a new ${by}: not the teacher's view ${JSON.stringify(r)}`);
  }
  const o = await open('?layout=classic&bar=full&stems=0'); ok(!o.aplus && !o.bar && !o.ican, `the address asks for the old view: ${JSON.stringify(o)}`);
  const t = await open('?tour=1'); ok(t.tour, `?tour=1 opens the tour: ${JSON.stringify(t)}`);
  await b.close(); console.log(`teacher_view_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
