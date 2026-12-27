/* One press of Next or Back is one step, also on a slow board (27 Dec): with a slide that takes 0.8 s to draw, the click after the press counted too
   and a slide was skipped (simplebar.js quickTap). Two quick presses on purpose are still two steps, and the keyboard and a touch count once.
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/next_press_test.js PORT */
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = +(process.argv[2] || 8977); let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  for (const slow of [0, 800]) {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', hasTouch: true }), p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/g4-multiples/index.html#slide=6`); await p.waitForSelector('#lyBot [data-sb=next]', { timeout: 60000 }); await p.waitForTimeout(3000);
    await p.evaluate(ms => { const step = AwsajPlayer.step; window.__n = []; AwsajPlayer.step = d => { __n.push(d); const t = performance.now(); while (performance.now() - t < ms); return step(d); }; }, slow);
    const steps = async f => { await p.evaluate(() => { __n.length = 0; }); await f(); await p.waitForTimeout(900 + slow * 3); return p.evaluate(() => __n.join(' ')); };
    const N = '#lyBot [data-sb=next]', B = '#lyBot [data-sb=back]', q = await p.locator(N).boundingBox(), x = q.x + q.width / 2, y = q.y + q.height / 2, L = `a slide takes ${slow} ms`;
    for (let i = 0; i < 3; i++) { const s = await steps(() => p.click(N)); ok(s === '1', `${L}: one press of Next is one step (${s})`); }
    let s = await steps(() => p.click(B)); ok(s === '-1', `${L}: one press of Back is one step back (${s})`);
    s = await steps(async () => { await p.mouse.move(x, y); await p.mouse.down(); await p.mouse.up(); await p.waitForTimeout(150); await p.mouse.down(); await p.mouse.up(); }); ok(s === '1 1', `${L}: two quick presses are two steps (${s})`);
    s = await steps(() => p.touchscreen.tap(x, y)); ok(s === '1', `${L}: one touch is one step (${s})`);
    ok(!errs.length, `${L}: page errors ${errs}`); await c.close();
  }
  await b.close(); console.log(`next_press_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
