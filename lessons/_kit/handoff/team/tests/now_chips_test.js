// "This week" on the domain and the unit, "Today" on today's lesson, one chip style (Tim, 26 Dec; home/pacing.js).
//   node lessons/_kit/handoff/team/tests/now_chips_test.js PORT     (SHOTS=folder saves pictures)
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), BASE = `http://127.0.0.1:${PORT}/`, SHOTS = process.env.SHOTS;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const DAYS = ['2026-10-14', '2027-01-04', '2027-01-05', '2027-03-09'], GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'], SIZES = [[1440, 900], [1366, 768], [1024, 768], [600, 900]];

(async () => {
  const b = await chromium.launch(); let todays = 0;
  const jobs = []; DAYS.forEach((d, i) => GRADES.forEach(g => jobs.push([d, g, SIZES[(i + GRADES.indexOf(g)) % 4]])));
  jobs.push(['2027-01-04', 'G3', SIZES[1]], ['2027-01-04', 'G3', SIZES[3]], ['2027-01-09', 'G3', SIZES[0]]);
  const go = async () => { while (jobs.length) {
    const [day, g, [w, hh]] = jobs.shift(), at = `${g} ${day} ${w}`;
    const ctx = await b.newContext({ viewport: { width: w, height: hh } });
    await ctx.addInitScript(([day, g]) => { window.AWSAJ_TODAY = day; const D = Date, t = new D(day + 'T09:00:00').getTime(); window.Date = class extends D { constructor(...a) { a.length ? super(...a) : super(t); } static now() { return t; } };
      sessionStorage.setItem('awsajSeen', '1'); localStorage.setItem('awsaj_route', JSON.stringify({ g })); }, [day, g]);
    const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(BASE + 'index.html'); await p.waitForSelector('#maLessonList [data-lesson-row]', { timeout: 30000 }); await p.waitForTimeout(900);
    // every unit of the domain shown: open each, and compare its lessons' weeks with its chip
    const n = await p.locator('.pc-rw.un [data-gp-unit]').count(), wk = await p.evaluate(() => document.querySelector('[data-gp-thisweek]').dataset.gpThisweek);
    if (SHOTS) await p.screenshot({ path: `${SHOTS}/${at.replace(/ /g, '-')}.png`, fullPage: true });
    const none = [];   // units with the chip but no lesson this week: only when no unit of the domain has one
    let some = false;
    for (let i = 0; i < n; i++) {
      await p.locator('.pc-rw.un [data-gp-unit]').nth(i).click(); await p.waitForTimeout(120);
      const R = await p.evaluate(([i, wk, day]) => { const c = document.querySelectorAll('.pc-rw.un [data-gp-unit]')[i], chip = c.querySelector('[data-now-chip]'), rows = [...document.querySelectorAll('#maLessonList [data-lesson-row]')], dom = document.querySelector('.pc-rw.do em.now');
        const st = e => { const s = getComputedStyle(e); return [s.backgroundColor, s.color, s.fontWeight, s.borderRadius, s.textTransform].join(); }, box = e => e.getBoundingClientRect();
        const hit = (a, z) => { a = box(a); z = box(z); return a.left < z.right - 1 && z.left < a.right - 1 && a.top < z.bottom - 1 && z.top < a.bottom - 1; };
        const T = [...document.querySelectorAll('#maLessonList [data-now-chip=lesson]')], inC = chip && (() => { const a = box(chip), z = box(c); return a.left >= z.left && a.right <= z.right + 1 && a.top >= z.top && a.bottom <= z.bottom; })();
        const m = /W(\d\d)(?:\D+(\d\d))?/.exec(c.querySelector('small').textContent), k = +wk.slice(1);
        return { span: !!m && +m[1] <= k && k <= +(m[2] || m[1]), chip: chip && chip.textContent, want: rows.some(r => r.dataset.week === wk), inC, over: chip && ['b', 'small', '.n'].some(s => hit(chip, c.querySelector(s))), same: !chip || !dom || dom.closest('.many') || st(chip) === st(dom),
          today: T.map(e => e.closest('[data-lesson-row]').dataset.date).join(), wantT: rows.filter(r => r.dataset.date === day).map(r => r.dataset.date).join(), txt: T.every(e => e.textContent === 'Today'),
          cut: T.some(e => { const a = box(e), z = box(e.closest('.pc-t')); return a.right > z.right + 1 || a.width < 30 || hit(e, e.closest('.pc-t').querySelector('b')); }), sameT: T.every(e => !dom || dom.closest('.many') || st(e) === st(dom)), wide: document.documentElement.scrollWidth - innerWidth }; }, [i, wk, day]);
      if (R.want) some = true; if (R.chip && !R.want) none.push([i + 1, R.span]); ok(!R.want || R.chip === 'This week', `${at}: unit ${i + 1} has lessons this week but no chip`);
      ok(!R.chip || (R.inC && !R.over), `${at}: unit ${i + 1} chip sits in its cell, clear of the words`);
      ok(R.today === R.wantT && R.txt, `${at}: unit ${i + 1} Today on [${R.today}], wanted [${R.wantT}]`);
      ok(!R.cut, `${at}: unit ${i + 1} Today chip cut off or on the name`);
      ok(R.same && R.sameT, `${at}: the chips look like the domain's`);
      ok(R.wide <= 1, `${at}: page is ${R.wide} px too wide`);
      if (R.today) todays++;
    }
    ok(!none.length || (!some && none.every(z => z[1])), `${at}: chip on a unit that is not this week's (${none})`);
    ok(!errs.length, `${at}: ${errs[0]}`); await ctx.close();
  } };
  await Promise.all([go(), go(), go()]);
  ok(todays >= 10, `Today was seen ${todays} times`);
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
