// The Today line under the header of every grade page (Audit 4, SD-17; home/pacing.js todayLine): today's lesson or the next one,
// with PDF, Slides and All buttons. All buttons shows the same lesson in the list. On the first screen of a school computer.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/today_line_test.js PORT [picture folder]
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8841), DIR = A.find(a => /^\//.test(a)), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const DAYS = ['2027-01-03', '2027-01-04', '2027-01-06', '2027-03-02', '2027-06-20'], GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
(async () => {
  const b = await chromium.launch();
  const day = async (D, w, hgt) => {
    const ctx = await b.newContext({ viewport: { width: w, height: hgt } }), errs = [];
    await ctx.clock.setFixedTime(new Date(D + 'T09:00:00'));
    await ctx.addInitScript(d => { window.AWSAJ_TODAY = d; try { sessionStorage.setItem('awsajSeen', '1'); } catch (e) { } }, D);
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(BASE + 'index.html'); await p.waitForSelector('#maTiles', { timeout: 20000 });
    const seen = {};
    for (const g of GR) {
      await p.evaluate(() => document.querySelector('[data-nav=home]').click()); await p.waitForTimeout(150);
      await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maUnits [data-unit]'); await p.waitForTimeout(500);
      const R = await p.evaluate(() => { const t = document.querySelector('[data-today-line]'); if (!t) return { none: 1, nn: !!document.querySelector('[data-no-new]') }; const r = t.getBoundingClientRect(), bs = [...t.querySelectorAll('button,a')].map(e => e.getBoundingClientRect());
        return { iso: t.dataset.todayLine, tag: t.querySelector('em').textContent, name: t.querySelector(':scope>b').textContent, n: bs.length, small: Math.min(...bs.map(q => q.height)), bottom: r.bottom, over: Math.max(...bs.map(q => q.right)) > innerWidth || document.documentElement.scrollWidth > innerWidth + 1, nn: !!document.querySelector('[data-no-new]') }; });
      const id = `${D} ${w} ${g}`; seen[g] = R.none ? 'none' + (R.nn ? ' no-new' : '') : `${R.tag} ${R.iso} ${R.name}${R.nn ? ' (no-new week)' : ''}`;
      if (DIR && (g === 'G3' || R.nn)) await p.screenshot({ path: `${DIR}/${D}-${w}-${g}.png` });
      if (R.none) { ok(D > '2027-06-01', id + ': has a Today line'); continue; }
      ok(R.iso >= D && (R.tag === 'Today') === (R.iso === D), `${id}: today or the next day ${JSON.stringify(R)}`);
      ok(R.n === 3 && R.small >= 44 && !R.over, `${id}: three big buttons that fit ${JSON.stringify(R)}`);
      if (w > 1000) ok(R.bottom < hgt, `${id}: on the first screen`);
      await p.click('[data-today-see]'); await p.waitForTimeout(1200);
      const S = await p.evaluate(iso => { const e = [...document.querySelectorAll(`#maLessonList [data-date="${iso}"]`)]; const r = e[0] && e[0].getBoundingClientRect(); return { t: e.map(x => x.textContent).join(' '), vis: !!r && r.top < innerHeight && r.bottom > 0 }; }, R.iso);
      ok(S.t.includes(R.name) && S.vis, `${id}: All buttons shows "${R.name}" in the list: ${S.t.slice(0, 90)} ${S.vis}`);
    }
    ok(!errs.length, `${D}: no page errors ${errs.slice(0, 2)}`); await ctx.close(); return [D, w, seen];
  };
  const out = await Promise.all([...DAYS.map(d => day(d, 1366, 768)), day('2027-01-04', 390, 844)]);
  if (DIR) console.log(JSON.stringify(out, null, 1));
  await b.close(); console.log(`today_line_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
