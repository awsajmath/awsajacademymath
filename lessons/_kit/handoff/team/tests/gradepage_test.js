// The grade page as one chart with three rows (Tim, 23 Dec: "B: One chart, three rows"; home/pacing.js): 1 Domain, 2 Unit, 3 Lessons.
// Five tabs: Teach, Quarters, Units, Standards, Assessments. A domain opens its units, a unit opens its lessons and assessments in
// place, a standard opens every lesson for it, and every lesson is one line.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/gradepage_test.js PORT
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(() => { try { if (!sessionStorage.getItem('gpInit')) { localStorage.clear(); sessionStorage.setItem('gpInit', '1'); sessionStorage.setItem('awsajSeen', '1'); } } catch (e) { } });
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(BASE + 'index.html'); await p.waitForSelector('#maTop', { timeout: 20000 });
  for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
    await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(150);
    await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maUnits [data-unit]'); await p.waitForSelector('#maLessonList [data-lesson-row]'); await p.waitForTimeout(700);
    const R = await p.evaluate(() => {
      const U = document.querySelector('#maUnits'), P = U.querySelector('.pc-poster'), cells = [...U.querySelectorAll('.pc-rw.do [data-unit]')], sel = cells.find(e => e.getAttribute('aria-pressed') === 'true');
      const bg = e => getComputedStyle(e).backgroundColor;
      return { tab: U.dataset.tab, poster: !!P, rows: [...U.querySelectorAll('.pc-one > .pc-rw > .pc-rl')].map(e => e.textContent), selCol: sel && bg(sel.querySelector('.k')), days: (U.querySelector('[data-gp-days]') || {}).textContent,
        paces: U.querySelectorAll('.pc-poster [data-pace-btn]').length, n: cells.length, now: cells.filter(e => /This week/.test(e.textContent)).length, dates: cells.every(e => /\b(Aug|Sep|Oct|Nov|Dec|Jan|Feb|Mar|Apr|May|Jun)\b/.test(e.textContent) && /W\d\d/.test(e.textContent)),
        dls: U.querySelectorAll('[data-gp-dl]').length, tabs: [...U.querySelectorAll('[data-grade-tab]')].map(e => e.textContent).join(), over: document.documentElement.scrollWidth - innerWidth };
    });
    ok(R.tab === 'teach' && R.poster && R.rows.join() === '1Domain,2Unit,3Lessons', `${g}: opens on Teach, one chart: 1 Domain, 2 Unit, 3 Lessons (${R.rows})`);
    ok(R.selCol && R.selCol !== 'rgba(0, 0, 0, 0)', `${g}: the open domain is in its colour (${R.selCol})`);
    ok(/^(\d+|\u2713)$/.test(R.days || ''), `${g}: the countdown shows a number (${R.days})`);
    ok(R.paces === 3, `${g}: pacing Standard / Priority / Essential in the header`);
    ok(R.n > 1 && R.now >= 1 && R.dates, `${g}: ${R.n} domains, each with its dates and weeks, "This week" on one`);
    ok(R.dls >= (g === 'PK' ? 2 : 4), `${g}: Downloads menu (${R.dls} links)`);
    ok(R.tabs === 'Teach,Quarters,Units,Standards,Assessments', `${g}: the five tabs, no Overview (${R.tabs})`);
    ok(R.over <= 1, `${g}: no sideways scroll (${R.over})`);
    // another domain: its units follow; a unit opens its lessons
    const other = await p.evaluate(() => [...document.querySelectorAll('.pc-rw.do [data-unit]')].find(e => e.getAttribute('aria-pressed') !== 'true').dataset.unit);
    await p.click(`.pc-rw.do [data-unit="${other}"]`); await p.waitForTimeout(200);
    ok(await p.evaluate(u => document.querySelector(`.pc-rw.do [data-unit="${u}"]`).getAttribute('aria-pressed') === 'true' && [...document.querySelectorAll('#maLessonList [data-lesson-row]')].every(r => r.dataset.block === u), other), `${g}: a domain shows its own units and lessons`);
    await p.click('[data-gp-thisweek]'); await p.waitForTimeout(200);
    ok(await p.evaluate(() => /This week/.test(document.querySelector('.pc-rw.do [aria-pressed=true]').textContent)), `${g}: Go to this week comes back`);
    // Quarters: four quarters; a unit goes to its lessons
    await p.click('[data-grade-tab=quarters]'); await p.waitForTimeout(150);
    ok(await p.$$eval('[data-quarter]', L => L.length === 4 && L.every(e => e.querySelector('[data-plan-domain]'))), `${g}: Quarters: four quarters, each with its domains`);
    // Units: every unit has its dates, and opens its lessons in place
    await p.click('[data-grade-tab=units]'); await p.waitForTimeout(150);
    const U1 = await p.$$eval('[data-units-row]', L => ({ n: L.length, d: L.every(e => /W\d\d/.test(e.textContent)) })); await p.click('[data-units-row]'); await p.waitForTimeout(150);
    ok(U1.n > 2 && U1.d && await p.evaluate(() => document.querySelectorAll('.pc-uu.open [data-lesson-row]').length > 0), `${g}: Units: ${U1.n} units with their weeks; one opens its lessons in place`);
    if (g === 'G3') ok(await p.evaluate(() => /^D1/.test(document.querySelector('[data-units-row]').textContent)), 'G3: Units starts at D1');
    // Standards: a standard opens every lesson for it
    await p.click('[data-grade-tab=std]'); await p.waitForSelector('[data-std-row]'); await p.waitForTimeout(250);
    const S = await p.evaluate(() => { const c = [...document.querySelectorAll('[data-std-row]')], x = c.find(e => /[1-9]\d* lessons?/.test(e.textContent)); if (!x) return null; x.click(); return { code: x.dataset.stdRow, n: +/(\d+) lessons?/.exec(x.querySelector('small').textContent)[1] }; }); await p.waitForTimeout(250);
    ok(S && await p.evaluate(s => document.querySelector('[data-std-open]').dataset.stdOpen === s.code && document.querySelectorAll('[data-std-lesson-row]').length === s.n, S), `${g}: Standards: ${S && S.code} opens its ${S && S.n} lessons`);
    // Assessments: required first, then the unit's by pacing, then the weekly quizzes
    await p.click('[data-grade-tab=assess]'); await p.waitForTimeout(250);
    const As = await p.evaluate(() => { const C = [...document.querySelectorAll('[data-pace-col]')], Q = C.filter(e => e.closest('[data-as-week]') && e.querySelector('.ab3-blk'));
      return { req: document.querySelectorAll('[data-as-exam]').length, pc: new Set(C.map(e => e.dataset.paceCol)).size, wk: document.querySelectorAll('[data-as-week]').length, named: Q.length > 0 && Q.every(e => ((e.querySelector('.nm') || {}).textContent || '').length > 4),
        fit: C.every(e => { const q = e.querySelector('.ab3-blk'); return !q || q.getBoundingClientRect().right <= e.getBoundingClientRect().right + 1; }) }; });
    ok((As.req === 1 || g === 'PK') && As.pc === 3 && As.wk > 0 && As.named && As.fit, `${g}: Assessments: domain assessment, three pacings, every weekly quiz named, no button under the next column ${JSON.stringify(As)}`);
    // each type has its own heading that says what it tests; a week opens the lessons its quizzes test
    await p.evaluate(() => document.querySelector('.pc-wb').click()); await p.waitForTimeout(80);
    const Ty = await p.evaluate(() => { const S = [...document.querySelectorAll('[data-as-type]')], W = document.querySelector('[data-as-week]'); return { types: S.map(e => e.dataset.asType).join(), why: S.every(e => e.querySelector('.pc-th p').textContent.length > 30), odd: S.some(e => /undefined|NaN|null|\b0 (new )?question/.test(e.textContent)),
      lists: [...W.querySelectorAll('.pc-ac')].every(c => !c.querySelector('.ab3-blk') || c.querySelectorAll('li').length > 0) }; });
    ok(/unit,week$/.test(Ty.types) && (g === 'PK' || /domain/.test(Ty.types)) && Ty.why && !Ty.odd && Ty.lists, `${g}: Assessments: a heading for each type, what it tests, a week opens its lessons ${JSON.stringify(Ty)}`);
    await p.click('[data-grade-tab=teach]'); await p.waitForTimeout(100);
    // the year chart: a date stays on one line, above its weeks (home/help.css must not reach the chart). PK4: 18 tiles in the
    // year's order, each in the color of its kind of math, every color in the key, one tile marked This week
    const Yr = await p.evaluate(() => { const C = [...document.querySelectorAll('.pc-rw.do [data-unit]')], c = e => getComputedStyle(e).getPropertyValue('--c').trim();
      return { line: C.every(e => { const s = e.querySelector('small'), d = s.querySelector('strong'); return getComputedStyle(s).display === 'block' && d.getClientRects().length === 1 && d.offsetHeight < 30; }), order: C.map(e => e.dataset.unit).join(), cols: [...new Set(C.map(c))].length, key: document.querySelectorAll('.pc-kinds li').length, now: C.filter(e => e.classList.contains('st-now')).length }; });
    ok(Yr.line, `${g}: year chart: each date on one line ${JSON.stringify(Yr)}`);
    ok(g === 'PK' ? Yr.order === Array.from({ length: 18 }, (_, i) => i + 1).join() && Yr.cols === 5 && Yr.key === 5 && Yr.now <= 1 : Yr.key === 0, `${g}: year chart: PK4 has its five colors and their key ${JSON.stringify(Yr)}`);
  }
  // no standard's code on a lesson row (Tim, 25 Dec: it is on the slides and papers)
  ok(await p.evaluate(() => !document.querySelector('#maLessonList [data-std-all]') && !/\b(K|[1-8])\.[A-Z]+\.[A-Z]\.\d/.test(document.querySelector('#maLessonList').innerText)), 'no standard codes on the lesson rows');
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(150); await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('[data-gp-countdown]'); await p.waitForTimeout(1500);
  // G3: the countdown date is the domain assessment day the site gives everywhere (home/home.js yearAssessments)
  const C = await p.evaluate(() => new Promise(r => AwsajAssess.load('').then(as => { const cd = document.querySelector('[data-gp-countdown]').dataset.gpCountdown;
    const y = AwsajHome.yearAssessments({ grade: 'G3', pace: 'Standard', assess: { ccss: true }, iv: {} }, as, null, null).filter(e => e.kind === 'exam');
    const days = y.map(e => { const W = PACING.weekDates[e.wk], d = new Date(W.start + 'T00:00:00'); d.setDate(d.getDate() + e.day); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); });
    r({ cd, days }); })));
  ok(C.days.includes(C.cd), `G3: countdown date ${C.cd} is a domain assessment day (${C.days.join(', ')})`);
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`gradepage_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
