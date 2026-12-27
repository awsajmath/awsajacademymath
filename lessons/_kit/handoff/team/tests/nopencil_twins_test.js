/* No writing access: the board must show the problem that is on the slide.
   1. Two problems with the same words and answer: "On the board" in the Support tab opens the one on this slide.
   2. A problem with no picture shows its own words, never a button's icon.
   node nopencil_twins_test.js [PORT]   (python3 -m http.server PORT at the repo root) */
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8123, B = `http://localhost:${PORT}/lessons/`;
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
  p.on('pageerror', e => ok(false, 'page error: ' + e.message));
  for (const [id, keys] of [['pk-bonds-to-10-2-parts', ['hw-1', 'hw-2', 'hw-3', 'hw-4', 'hw-5', 'hw-6']], ['pk-1-less', ['hw-1', 'hw-2', 'hw-3', 'hw-4']]]) {
    await p.goto(`${B}${id}/index.html`);
    await p.waitForFunction(() => window.AwsajNopencil && window.AwsajPlayer && AwsajPlayer.nav && window.AwsajNav && AwsajNav.toc && document.querySelector('.ap-tab[data-id=support]'));
    await p.waitForTimeout(1500);
    for (const k of keys) {
      const it = await p.evaluate(k => { let f; AwsajNav.toc.forEach(t => t.items.forEach(x => { if (!f && x.key === k) f = x; })); AwsajPlayer.nav.go(f.slide, -1); return { label: f.label, text: f.text }; }, k);
      await p.waitForTimeout(900);
      await p.click('.ap-tab[data-id=support]');
      const btn = p.locator('.np-strip .np-board:visible').first();
      await btn.waitFor({ timeout: 5000 }).catch(() => { });
      if (!await btn.count()) { ok(false, `${id} ${k}: no No writing strip in Support`); continue; }
      await btn.click(); await p.waitForTimeout(300);
      const r = await p.evaluate(() => { const o = document.querySelector('#npOv'); return o && {
        label: o.querySelector('.np-lbl').textContent, icon: !!o.querySelector('.np-ref > svg.lu, .np-zwrap > svg.lu'),
        shown: !!o.querySelector('.np-ref svg, .np-ref img, .np-zwrap svg, .np-zwrap img, .np-qw, .np-tile') }; });
      ok(r && r.label === it.label, `${id} ${k}: the board opened "${r && r.label}", not "${it.label}"`);
      ok(r && !r.icon, `${id} ${k}: a button's icon stands in for the picture`);
      ok(r && r.shown, `${id} ${k}: nothing of the problem on the board`);
      await p.evaluate(() => AwsajNopencil.close());
    }
  }
  await b.close();
  console.log(`${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
