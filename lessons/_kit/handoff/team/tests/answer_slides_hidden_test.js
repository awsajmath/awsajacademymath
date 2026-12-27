// Answer slides start hidden (Tim 23 Dec): Warm-up answers, Check answers and You Do answers show no answer (green line, red
// box digits) on arrival, forward, by a jump or coming back. Next never shows one (Tim 26 Dec); Show answer shows all, then hides all.
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/answer_slides_hidden_test.js PORT [lesson,lesson]
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8000', BASE = `http://127.0.0.1:${PORT}/`;
const LESSONS = ['g5-understand-percentages', 'g3-divide-a-1-digit-number-by-10', 'k-find-a-quarter-of-an-object-or-a-shape', 'pk-sharing', 'g5-compare-and-order-any-integers', 'g3-patterns-on-the-multiplication-table']
  .filter(id => !process.argv[3] || process.argv[3].split(',').includes(id));
let passes = 0, fails = 0; const failList = [];
const ok = (c, m) => { if (c) { passes++; console.log('ok   ' + m); } else { fails++; failList.push(m); console.log('FAIL ' + m); } };
(async () => {
  const b = await chromium.launch();
  try {
    for (const id of LESSONS) {
      const p = await b.newPage({ viewport: { width: 1536, height: 864 }, serviceWorkers: 'block' }), errs = [];
      p.on('pageerror', e => errs.push(String(e)));
      await p.goto(BASE + `lessons/${id}/index.html?layout=aplus&bar=simple`); await p.waitForTimeout(3000);
      const go = i => p.evaluate(i => window.AwsajPlayer.nav.go(i), i).then(() => p.waitForTimeout(500));
      // per problem: 1 = all its answer marks are visible, 0 = none is, ? = some are
      const st = () => p.evaluate(() => [...document.querySelectorAll('#stage section.on :is(.acell, .ccell, .ylist.ans li)')].map(c => {
        const v = [...c.querySelectorAll('.aval, .a, .kd:not(.ans)')].filter(x => x.offsetParent && x.textContent.trim()).map(x => getComputedStyle(x).visibility === 'visible');
        return v.every(x => x) ? 1 : v.some(x => x) ? '?' : 0; }).join(''));
      const has = () => p.evaluate(() => { const a = window.AwsajPlayer.answer; return [a.has(), a.shown()].join(); });
      const btn = () => p.evaluate(() => { const x = [...document.querySelectorAll('#sbar button')].find(e => /^(Show|Hide) answer$/.test(e.textContent.trim())); return x ? { t: x.textContent.trim(), off: x.disabled || x.getAttribute('aria-disabled') === 'true' } : null; });
      const press = () => p.evaluate(() => [...document.querySelectorAll('#sbar button')].find(e => /^(Show|Hide) answer$/.test(e.textContent.trim())).click()).then(() => p.waitForTimeout(400));
      const list = await p.evaluate(() => window.AwsajPlayer.slides.map((s, i) => [i, ((s.querySelector('.bar span') || {}).textContent || '')]).filter(x => /answers$/.test(x[1])));
      ok(list.length >= 2, `${id}: ${list.length} answer slides`);
      for (const [i, name] of list) {
        await go(i - 1); await go(i);
        const s = await st(), none = '0'.repeat(s.length), all = '1'.repeat(s.length);
        ok(s.length > 0 && s === none, `${id} ${name}: hidden on arrival (${s})`);
        ok(await has() === 'true,false', `${id} ${name}: Show answer is ready`);
        const B = await btn(); if (B) ok(B.t === 'Show answer' && !B.off, `${id} ${name}: the button reads Show answer (${JSON.stringify(B)})`); else ok(false, `${id} ${name}: no Show answer button`);
        await p.evaluate(() => window.AwsajPlayer.step(1)); await p.waitForTimeout(300);
        ok(await st() === none, `${id} ${name}: moving to problem 1 shows no answer`);
        await go(i);
        await press(); ok(await st() === all, `${id} ${name}: Show answer shows them all`);
        ok(((await btn()) || {}).t === 'Hide answer', `${id} ${name}: the button reads Hide answer`);
        await press(); ok(await st() === none, `${id} ${name}: Hide answer hides them all`);
        await press(); await go(i + 1); await go(i);
        ok(await st() === none, `${id} ${name}: hidden again when the class comes back`);
      }
      // a warm-up set made with Easier / Same / Harder: its answers wait too
      const W = await p.evaluate(() => { const x = document.querySelector('.rgw-menu [data-act="same"], .rgw-menu [data-a="same"], .rgw-bs button:nth-child(2)'); if (!x) return false; x.click(); return true; });
      if (W && list[0][1] === 'Warm-up answers') {
        await p.waitForTimeout(1500); await go(list[0][0] - 1); await go(list[0][0]);
        const cards = () => p.evaluate(() => [...document.querySelectorAll('#stage section.on .acell .rgw-p')].map(d => [...d.querySelectorAll('.rgw-cw')].map(c => c.offsetParent ? 1 : 0).join('')).join());
        const c0 = await cards(), own = await st(), hid = '0'.repeat(own.length); ok(own.length > 0 && (c0 ? /^(10)(,10)*$/.test(c0) : own === hid), `${id} new warm-up set: the cards show no answer (${c0})`);
        await press(); const c1 = await cards(); ok(c1 ? /^(01)(,01)*$/.test(c1) : await st() === '1'.repeat(own.length), `${id} new warm-up set: Show answer shows the answers`);
      }
      ok(!errs.length, `${id}: no page errors ${errs.join(' | ').slice(0, 200)}`);
      await p.close();
    }
  } finally { await b.close(); }
  console.log(`\nanswer_slides_hidden_test: ${passes} passed, ${fails} failed`);
  if (fails) { console.log(failList.map(x => ' - ' + x).join('\n')); process.exit(1); }
})();
