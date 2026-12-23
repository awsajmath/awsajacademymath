// Help access, wave 4 (Tim, 19 Dec; home/howto.js + howto.css):
//  - (21 Dec) "How this works" starts the section guide (home/guides.js); its See as a list opens the panel below
//  - "How this works" in the header block of Home, the grade page, the Assessments pages (all, a grade, a strand) and
//    number-fluency.html opens the one shared panel: cream, black heading bar, numbered gold circles, no "must"; Close and Esc
//  - the strand page's own How this works panel closes with Esc too
//  - every button, chip and assessment name on Home, a grade page, Assessments, My Teaching, a strand page and
//    number-fluency.html has the site's black tip (a title for tips.js, or its own tip: the name chips, My Teaching pop-ups)
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/howto_test.js PORT
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8762), B = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const MT = { v: 1, name: 'Ms Noor', grades: ['G3'], groups: [
  { id: 't1', name: 'Tigers', path: 'grade', grade: 'G3', pace: 'Standard', since: '2026-12-01' },
  { id: 'f1', name: 'Falcons', path: 'iv', strand: 'counting-place-value', start: 'G1', follow: 'G3', since: '2026-12-01' }] };
const SEL = 'button, [role=button], a.ll-b, a[class*="btn"], .ab3 a, .ab3 button, [class*="chip"], .al-rt, .hm2-aup b, .hm2-at, summary';
const untipped = p => p.evaluate(SEL => {
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2 && getComputedStyle(e).visibility !== 'hidden'; };
  const has = e => { if (e.closest('.an-chip') || (e.matches('.mt-ci,.mt-achip,.mt-tt,.mt-mb') && e.getAttribute('aria-haspopup'))) return true;
    for (let t = e; t && t.nodeType === 1; t = t.parentElement) if ((t.getAttribute('title') || t.dataset.awtip || '').trim()) return true; return false; };
  const all = [...document.querySelectorAll(SEL)].filter(vis).filter(e => !e.closest('#awTip,.aw-hw'));
  return { n: all.length, tips: !!window.AwsajTips, miss: all.filter(e => !window.AwsajTips || !has(e)).map(e => (e.innerText || '').trim().slice(0, 30)) };
}, SEL);
async function panel(p, L, btn) {
  // 21 Dec (Guides): the button now starts the section guide (lights up each part); its "See as a list" opens the shared panel
  await p.click(btn || '[data-howto]:visible');
  const tour = await p.waitForSelector('.awg-tc [data-awt-list]', { timeout: 5000 }).catch(() => null);
  ok(!!tour, `${L}: How this works starts the section guide`);
  if (tour) await tour.click();
  await p.waitForSelector('.aw-hw .aw-hwp', { timeout: 5000 }).catch(() => { });
  const P = await p.evaluate(() => { const w = document.querySelector('.aw-hwp'); if (!w) return null;
    return { bg: getComputedStyle(w).backgroundColor, bar: getComputedStyle(w.querySelector('.aw-hwh')).backgroundColor, n: w.querySelectorAll('.aw-hws li i').length,
      gold: getComputedStyle(w.querySelector('.aw-hws li i')).backgroundColor, txt: w.innerText, close: !!w.querySelector('.aw-hwc') }; });
  ok(P && P.bg === 'rgb(246, 238, 220)' && P.bar === 'rgb(26, 22, 20)' && P.n >= 3 && P.n <= 5 && P.gold === 'rgb(246, 201, 106)' && P.close, `${L}: the shared panel (cream, black bar, 3-5 gold circles, Close) ${JSON.stringify(P && { bg: P.bg, bar: P.bar, n: P.n })}`);
  ok(P && !/\bmust\b/i.test(P.txt) && /what to do next/i.test(P.txt), `${L}: guidance words, no "must", what to do next`);
  await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  ok(!(await p.$('.aw-hw')), `${L}: Esc closes it`);
}
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await ctx.addInitScript(mt => { window.AWSAJ_TODAY = '2027-01-04'; if (sessionStorage.getItem('hw')) return; sessionStorage.setItem('hw', '1'); sessionStorage.setItem('awsajSeen', '1'); localStorage.clear(); localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(mt)); }, MT);
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  const tips = async L => { await p.waitForTimeout(600); const T = await untipped(p); ok(T.n > 5 && T.tips && !T.miss.length, `${L}: every button, chip and assessment name has a tip (${T.n} checked) ${T.miss.slice(0, 5).join(' | ')}`); };
  await p.goto(B + 'index.html'); await p.waitForSelector('#maClass'); await p.waitForTimeout(1500);
  await panel(p, 'Home'); await tips('Home');
  ok(await p.evaluate(() => /Home/.test(location.hash + document.querySelector('#maClass').dataset.class) || !!document.querySelector('#maClass')), 'Home: Esc in the panel stays on Home');
  await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('#maUnits [data-unit]'); await p.waitForTimeout(1200);
  ok(!!(await p.$('.gp-poster [data-howto=grade]')), 'grade page: How this works in the poster');
  await panel(p, 'grade page'); await tips('grade page');
  ok(!!(await p.$('#maUnits')), 'grade page: Esc in the panel keeps the grade page');
  await p.click('#maTop [data-nav=assess]'); await p.waitForSelector('[data-al-grade]'); await p.waitForTimeout(500);
  await panel(p, 'Assessments', '[data-howto=assess-home]'); await tips('Assessments');
  await p.click('[data-al-grade=G3]'); await p.waitForSelector('.al-row'); await p.waitForTimeout(400);
  await panel(p, 'Assessments: Grade 3', '[data-howto=assess-grade]'); await tips('Assessments: Grade 3');
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300); await p.click('#maTop [data-nav=assess]'); await p.waitForSelector('[data-al-strand]');
  await p.click('[data-al-strand=geometry]'); await p.waitForSelector('.al-row'); await p.waitForTimeout(400);
  await panel(p, 'Assessments: a strand', '[data-howto=assess-strand]'); await tips('Assessments: a strand');
  await p.click('#maTop [data-nav=track]'); await p.waitForSelector('[data-mt-page]'); await tips('My Teaching');
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300);
  await p.click('#maStrands [data-strand=counting-place-value]'); await p.waitForSelector('#maStrand [data-pw-days]', { timeout: 20000 });
  await tips('strand page');
  await p.click('.pwp-how'); await p.waitForTimeout(200);
  ok(await p.evaluate(() => !document.querySelector('[data-pw-how-panel]').hidden), 'strand page: How this works opens its panel');
  await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.querySelector('[data-pw-how-panel]') && document.querySelector('[data-pw-how-panel]').hidden), 'strand page: Esc closes it and stays on the page');
  await p.goto(B + 'number-fluency.html'); await p.waitForTimeout(1500);
  await panel(p, 'Number Fluency', '[data-do=how]'); await tips('Number Fluency');
  // the tip itself: black, gold title
  const h = p.locator('[data-drill=four]'); await h.evaluate(e => e.scrollIntoView({ block: 'center' })); await h.hover(); await p.waitForTimeout(700);
  ok(await p.evaluate(() => { const t = document.getElementById('awTip'); return t && !t.hidden && t.querySelector('b').textContent === 'Four boxes' && getComputedStyle(t.querySelector('b')).color !== getComputedStyle(t.querySelector('.t')).color; }), 'a tip shows with its gold title');
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`howto_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
