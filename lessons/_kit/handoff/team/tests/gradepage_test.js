// The grade page, wave 2 (Tim, 20 Dec: mockups 33 right and 30 A): poster in the open domain's colour with the countdown and the
// pacing, the year strip, two tabs (Teach, Plan the year), Downloads menu; the old tabs are still reachable under Plan the year.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/gradepage_test.js PORT
'use strict';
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
    await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maUnits [data-unit]'); await p.waitForTimeout(1200);
    const R = await p.evaluate(() => {
      const U = document.querySelector('#maUnits'), P = U.querySelector('.gp-poster'), strip = [...U.querySelectorAll('.gp-year [data-unit]')];
      const sel = strip.find(e => e.getAttribute('aria-pressed') === 'true');
      return { tab: U.dataset.tab, poster: !!P, col: P && getComputedStyle(P.querySelector('.gp-hl')).backgroundColor, selCol: sel && getComputedStyle(sel).backgroundColor,
        days: (U.querySelector('[data-gp-days]') || {}).textContent, paces: U.querySelectorAll('.gp-poster [data-pace-btn]').length, n: strip.length,
        here: !!U.querySelector('.gp-year [data-this-week]'), selWeeks: sel && sel.querySelector('small').textContent.split(' \u00b7 ')[0], meta: (U.querySelector('[data-block-summary]') || {}).textContent || '',
        dls: U.querySelectorAll('[data-gp-dl]').length, list: !!U.querySelector('#maLessonList [data-lesson-row]'), unitsPanel: U.querySelectorAll('.gp-units [data-gp-unit]').length,
        overlap: strip.some((e, i) => i && e.getBoundingClientRect().left < strip[i - 1].getBoundingClientRect().right - 1) };
    });
    ok(R.tab === 'teach' && R.poster, `${g}: opens on Teach with the poster`);
    ok(R.col && R.col === R.selCol, `${g}: the poster has the open domain's colour (${R.col} / ${R.selCol})`);
    ok(/^(\d+|\u2713)$/.test(R.days || ''), `${g}: the countdown shows a number (${R.days})`);
    ok(R.paces === 3, `${g}: pacing Standard / Priority / Essential in the header`);
    ok(R.n > 1 && R.here && !R.overlap, `${g}: year strip with ${R.n} blocks, "This week", no overlap`);
    ok(R.meta.startsWith(R.selWeeks), `${g}: the strip and the poster give the same weeks (${R.selWeeks} / ${R.meta})`);
    ok(R.dls >= (g === 'PK' ? 2 : 4), `${g}: Downloads menu (${R.dls} links)`);
    ok(R.list, `${g}: Teach lists the lessons`);
    // another domain from the strip: the poster follows; "Back to this week's domain" comes back
    const other = await p.evaluate(() => [...document.querySelectorAll('.gp-year [data-unit]')].find(e => e.getAttribute('aria-pressed') !== 'true').dataset.unit);
    await p.click(`.gp-year [data-unit="${other}"]`); await p.waitForTimeout(300);
    ok(await p.evaluate(u => document.querySelector(`.gp-year [data-unit="${u}"]`).getAttribute('aria-pressed') === 'true' && document.querySelector('.gp-poster').dataset.gpPoster === u, other), `${g}: a strip block opens its domain in the poster`);
    if (await p.$('[data-gp-thisdomain]')) { await p.click('[data-gp-thisdomain]'); await p.waitForTimeout(200); }
    // Plan the year: the four old tabs open in place
    await p.click('[data-grade-tab=plan]'); await p.waitForTimeout(300);
    ok(await p.evaluate(() => document.querySelector('#maUnits').dataset.tab === 'plan' && document.querySelectorAll('[data-plan-part]').length === 4), `${g}: Plan the year has the four panels`);
    for (const k of ['overview', 'units', 'ccss', 'assess']) {
      await p.click(`[data-plan-part=${k}] .gp-pt`); await p.waitForTimeout(500);
      ok(await p.evaluate(k => { const e = document.querySelector(`[data-plan-part=${k}] .gp-pbody`); return !!e && e.innerText.length > 100; }, k), `${g}: Plan the year > ${k} opens`);
      // the Units panel numbers domains as the strip does (audit 20 Dec: NBT showed D3)
      if (g === 'G3' && k === 'units') ok(await p.evaluate(() => /D1\s*NBT/.test(document.querySelector('[data-plan-part=units] .gp-pbody').innerText)), 'G3: Units panel: D1 is Base Ten');
    }
    // the Units panel numbers domains as the strip does (audit 20 Dec)
    await p.click('[data-grade-tab=teach]'); await p.waitForTimeout(200);
  }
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
