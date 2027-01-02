// The Intervention strand page, wave 2 (Tim, 20 Dec; mockups 33 left, 31 Look 3, 29 A; lessons/intervention/pathway.js):
//  - the poster header: the strand colour block with the huge strand name and Short path | Full path, beside the black
//    countdown block; Help opens for the strand page
//  - the countdown: "Pacing with" a grade's calendar (default: the grade the My Teaching group follows), the pathway itself
//    (the strand's share of the 38 school weeks) or my own dates; the choice is saved on the device
//  - steps across the top: 1 Strand assessment, 2 the grades as joined steps; the picked grade (gold) is the only grade
//    screen shown (3 Before, 4 lessons, 5 After); Open all shows every grade
//  - the strand page on its own: home/calendar.js gives it the school calendar, so the countdown counts as in the home app
//    (a moved assessment day too); without that file it says so and My own dates still counts
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/strand_poster_test.js PORT
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const TODAY = '2027-01-04';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await ctx.addInitScript(t => { window.AWSAJ_TODAY = t; if (sessionStorage.getItem('spInit')) return; sessionStorage.setItem('spInit', '1'); sessionStorage.setItem('awsajSeen', '1'); localStorage.clear();
    localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify({ v: 1, name: 'T', grades: ['G3'], groups: [{ id: 'g1', name: 'Falcons', path: 'iv', strand: 'counting-place-value', start: 'G1', follow: 'G3', since: '2026-12-01' }] })); }, TODAY);
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300);
  await p.click('#maStrands [data-strand=counting-place-value]');
  await p.waitForSelector('#maStrand [data-pw-days]', { timeout: 20000 });
  const P0 = await p.evaluate(() => { const h = document.querySelector('.pwp'), l = h.querySelector('.pwp-l'), r = h.querySelector('.pwp-r');
    return { name: h.querySelector('.pwp-t').innerText.replace(/\s+/g, ' '), bg: getComputedStyle(l).backgroundColor, dark: getComputedStyle(r).backgroundColor, fs: parseFloat(getComputedStyle(h.querySelector('.pwp-t b')).fontSize),
      views: !!h.querySelector('.pw-views [data-view=crit]') && !!h.querySelector('.pw-views [data-view=full]'), kick: r.querySelector('.pwp-ck').innerText, side: l.getBoundingClientRect().right <= r.getBoundingClientRect().left + 1 }; });
  ok(/^Counting and place value\.$/.test(P0.name) && P0.bg === 'rgb(122, 154, 194)' && P0.dark === 'rgb(26, 22, 20)' && P0.fs >= 56 && P0.side, `poster: the strand name in the strand colour beside the black block ${JSON.stringify(P0)}`);
  ok(P0.views && /Falcons/i.test(P0.kick), `poster: Short path | Full path; the countdown names the group ${P0.kick}`);
  // the countdown against the site calendar: the school days from today to the stop day
  const C = await p.evaluate(() => { const box = document.querySelector('[data-pw-count]'); return { n: +box.querySelector('[data-pw-days]').dataset.pwDays, txt: box.innerText }; });
  const exp = await p.evaluate(() => new Promise(res => AwsajProgressPage.loadAll().then(D => { const t = window.AWSAJ_TODAY;
    const v = AwsajTeaching.view(AwsajTeaching.store.get().groups[0], D), L = v.lists.filter(x => x.kind !== 'enrich'), c = L.find(x => x.z >= t); res({ z: c.z, name: c.name }); })));
  if (process.env.SP_DEBUG) console.log(JSON.stringify(C), JSON.stringify(exp));
  ok(C.n > 0 && C.n < 60 && /Pacing with:\s*Grade 3 calendar/.test(C.txt) && C.txt.includes(exp.name.replace(/\s+/g, ' ')), `grade calendar: ${C.n} school days left to the domain assessment (${exp.z}, ${exp.name})`);
  await p.click('[data-pw-pace]'); ok(await p.evaluate(() => !document.querySelector('[data-pw-pace-menu]').hidden), 'Pacing with opens its menu');
  await p.check('[data-pw-pace-opt][value=path]'); await p.waitForTimeout(200);
  const PT = await p.evaluate(() => document.querySelector('[data-pw-count]').innerText);
  // the strand's share of the year: its key lessons out of all of them, in the 38 weeks (the numbers change when a lesson is added)
  const M = /([\d.]+) of the 38 school weeks \((\d+) of (\d+) key lessons\)/.exec(PT); ok(/The pathway itself/.test(PT) && M && Math.abs(+M[1] - 38 * M[2] / M[3]) < 0.06, `the pathway itself: the weeks fit the key lessons (${M && M[0]})`);
  await p.check('[data-pw-pace-opt][value=own]'); await p.waitForTimeout(150);
  await p.fill('[data-pw-pace-z]', '2027-01-14'); await p.dispatchEvent('[data-pw-pace-z]', 'change'); await p.waitForTimeout(200);
  const OW = await p.evaluate(() => ({ n: +(document.querySelector('[data-pw-days]') || {}).dataset.pwDays, saved: JSON.parse(localStorage.getItem('awsajPathway:pace:counting-place-value')) }));
  ok(OW.n > 0 && OW.n <= 8 && OW.saved.mode === 'own' && OW.saved.z === '2027-01-14', `my own dates: counted and saved on the device ${JSON.stringify(OW)}`);
  await p.click('[data-pw-pace]');   // close the menu: Put back is in the block under it
  await p.click('[data-pw-pace-reset]'); await p.waitForTimeout(600);
  ok(/Grade 3 calendar/.test(await p.evaluate(() => document.querySelector('[data-pw-count]').innerText)), 'Put back: the grade calendar again');
  // steps across the top
  const S = await p.evaluate(() => ({ steps: [...document.querySelectorAll('[data-pw-step]')].map(b => b.dataset.pwStep + (b.getAttribute('aria-pressed') === 'true' ? '*' : '')),
    shown: [...document.querySelectorAll('.pw-rung')].filter(r => r.offsetParent).map(r => r.dataset.grade), checks: [...document.querySelectorAll('.pw-rung')].filter(r => r.offsetParent).map(r => [/Before/.test(r.innerText), r.querySelectorAll('.pc-iv').length > 0, /After/.test(r.innerText)]).join() }));
  ok(S.steps.includes('G1*') && S.shown.join() === 'G1' && S.checks === 'true,true,true', `the group's starting grade is picked, its lessons only (Before, lessons, After) ${JSON.stringify(S)}`);
  await p.click('[data-pw-step=G3]');
  ok(await p.evaluate(() => [...document.querySelectorAll('.pw-rung')].filter(r => r.offsetParent).map(r => r.dataset.grade).join() === 'G3' && localStorage.getItem('awsajPathway:step:counting-place-value') === 'G3'), 'a step shows that grade, saved on the device');
  ok(await p.evaluate(() => [...document.querySelectorAll('.pw-rung.cur .ab3')].length >= 2), 'the step checks use the three-part button');
  await p.click('#awHelpBtn'); await p.waitForSelector('.ah-panel');
  ok(/You are on: Intervention strand/.test(await p.innerText('.ah-side')), 'Help opens for the strand page'); await p.keyboard.press('Escape');
  ok(await p.evaluate(() => !/\u2014/.test(document.querySelector('#maStrand').innerText) && !/\bmust\b/i.test(document.querySelector('#maStrand').innerText)), 'wording: no em dash, no "must"');
  // the strand page on its own (W3 Fixes, 20 Dec): it loads home/calendar.js (made from index.html by
  // lessons/_kit/build_calendar.js), so its countdown counts the same as in the home app
  const cnt = () => p.evaluate(() => { const b = document.querySelector('[data-pw-count]'), d = b && b.querySelector('[data-pw-days]'); return { n: d ? +d.dataset.pwDays : null, txt: b ? b.innerText : '' }; });
  await p.goto(B + 'lessons/intervention/counting-place-value/'); await p.waitForSelector('[data-pw-count] .pwp-big', { timeout: 20000 });
  let SA = await cnt();
  ok(SA.n === C.n && /Pacing with:\s*Grade 3 calendar/.test(SA.txt) && SA.txt.includes(exp.name.replace(/\s+/g, ' ')) && !/No school calendar/.test(SA.txt), `the page on its own: the same countdown as the home app (${SA.n} = ${C.n}, ${exp.name})`);
  ok(await p.evaluate(() => !!(window.AWSAJ_CAL && window.AWSAJ_CAL.weekDates) && !window.PACING && !!document.querySelector('script[src$="home/calendar.js"]')), 'the page on its own: the calendar comes from home/calendar.js (no home app data on the page)');
  // a group's moved domain assessment day counts on both (Falcons follow Grade 3; OA ends Thu 7 Jan; moved to Tue 12 Jan)
  await p.evaluate(() => { const o = JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')); o.groups[0].moved = { 'exam:G3:1': '2027-01-12' }; localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(o)); });
  await p.reload(); await p.waitForSelector('[data-pw-count] [data-pw-days]', { timeout: 20000 }); SA = await cnt();
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 }); await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300);
  await p.click('#maStrands [data-strand=counting-place-value]'); await p.waitForSelector('#maStrand [data-pw-days]', { timeout: 20000 });
  const HM = await cnt();
  ok(SA.n === 6 && HM.n === 6, `a moved domain assessment day (Tue 12 Jan): 6 school days on the page on its own and in the home app (${SA.n}, ${HM.n})`);
  // no group for this strand: the grade the teacher teaches (Grade 3), the same stop as the group's own calendar
  await p.evaluate(() => { const o = JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')); delete o.groups[0].moved; localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(o)); });
  await p.goto(B + 'lessons/intervention/geometry/'); await p.waitForSelector('[data-pw-count] [data-pw-days]', { timeout: 20000 });
  // (Audit 4, INT-03) the grade is in another domain now: the page says so and counts to the day the grade starts this strand
  SA = await cnt(); ok(SA.n > C.n && /Grade 3 is in .* now\. It starts this strand on /.test(SA.txt), `the page on its own, no group: the domain the grade is in and the day this strand starts (${SA.n})`);
  await p.click('[data-pw-pace]'); await p.check('[data-pw-pace-opt][value=path]'); await p.waitForTimeout(200);
  SA = await cnt(); ok(SA.n > 0 && /The pathway itself/.test(SA.txt), `the page on its own: the pathway itself counts too (${SA.n})`);
  await p.check('[data-pw-pace-opt][value=own]'); await p.waitForTimeout(100);
  await p.fill('[data-pw-pace-z]', '2027-01-14'); await p.dispatchEvent('[data-pw-pace-z]', 'change'); await p.waitForTimeout(200);
  SA = await cnt(); ok(SA.n === 8 && SA.n === OW.n, `the page on its own: my own dates count the school calendar like the home app (8: Mon 4 to Thu 7 Jan, then Sun 10 to Wed 13) (${SA.n}, home ${OW.n})`);
  // without home/calendar.js (the file missing): the countdown says it needs the calendar and my own dates count Sunday to Thursday
  const ctx2 = await b.newContext({ viewport: { width: 1440, height: 900 } });   // a new browser profile: the first one keeps the file in its cache
  await ctx2.addInitScript(t => { window.AWSAJ_TODAY = t; }, TODAY);
  const q = await ctx2.newPage(); q.on('pageerror', e => errs.push(String(e)));
  await q.route('**/home/calendar.js', r => r.fulfill({ status: 404, body: '' }));
  await q.goto(B + 'lessons/intervention/statistics-data/'); await q.waitForSelector('[data-pw-count] .pwp-big', { timeout: 20000 });
  const NC = await q.evaluate(() => document.querySelector('[data-pw-count]').innerText.replace(/\s+/g, ' '));
  ok(/No school calendar here/.test(NC), 'no calendar file: the countdown says it needs the school calendar (' + NC + ')');
  await q.click('[data-pw-pace]'); await q.check('[data-pw-pace-opt][value=own]'); await q.waitForTimeout(100);
  await q.fill('[data-pw-pace-z]', '2027-01-14'); await q.dispatchEvent('[data-pw-pace-z]', 'change'); await q.waitForTimeout(200);
  ok(await q.evaluate(() => +(document.querySelector('[data-pw-days]') || { dataset: {} }).dataset.pwDays === 8), 'no calendar file: my own dates count Sunday to Thursday (8 days)');
  await ctx2.close();
  ok(!errs.length, `no page errors ${JSON.stringify(errs.slice(0, 3))}`);
  await b.close();
  console.log(`strand_poster_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
