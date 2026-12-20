// The Intervention strand page, wave 2 (Tim, 20 Dec; mockups 33 left, 31 Look 3, 29 A; lessons/intervention/pathway.js):
//  - the poster header: the strand colour block with the huge strand name and Short path | Full path, beside the black
//    countdown block; "How this works" opens its panel
//  - the countdown: "Pacing with" a grade's calendar (default: the grade the My Teaching group follows), the pathway itself
//    (the strand's share of the 38 school weeks) or my own dates; the choice is saved on the device
//  - steps across the top: 1 Strand assessment, 2 the grades as joined steps; the picked grade (gold) is the only grade
//    screen shown (3 Before, 4 lessons, 5 After); Open all shows every grade
//  - the strand page on its own (no school calendar): the countdown says so and My own dates still counts
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/strand_poster_test.js PORT
'use strict';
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
  await p.click('[data-pathway=intervention]'); await p.click('#maStrands [data-strand=counting-place-value]');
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
  ok(/The pathway itself/.test(PT) && /6\.7 of the 38 school weeks \(68 of 385 key lessons\)/.test(PT), 'the pathway itself: 6.7 of the 38 weeks (68 of 385 key lessons)');
  await p.check('[data-pw-pace-opt][value=own]'); await p.waitForTimeout(150);
  await p.fill('[data-pw-pace-z]', '2027-01-14'); await p.dispatchEvent('[data-pw-pace-z]', 'change'); await p.waitForTimeout(200);
  const OW = await p.evaluate(() => ({ n: +(document.querySelector('[data-pw-days]') || {}).dataset.pwDays, saved: JSON.parse(localStorage.getItem('awsajPathway:pace:counting-place-value')) }));
  ok(OW.n > 0 && OW.n <= 8 && OW.saved.mode === 'own' && OW.saved.z === '2027-01-14', `my own dates: counted and saved on the device ${JSON.stringify(OW)}`);
  await p.click('[data-pw-pace]');   // close the menu: Put back is in the block under it
  await p.click('[data-pw-pace-reset]'); await p.waitForTimeout(600);
  ok(/Grade 3 calendar/.test(await p.evaluate(() => document.querySelector('[data-pw-count]').innerText)), 'Put back: the grade calendar again');
  // steps across the top
  const S = await p.evaluate(() => ({ steps: [...document.querySelectorAll('[data-pw-step]')].map(b => b.dataset.pwStep + (b.getAttribute('aria-pressed') === 'true' ? '*' : '')),
    shown: [...document.querySelectorAll('.pw-rung')].filter(r => r.offsetParent).map(r => r.dataset.grade), heads: [...document.querySelectorAll('.pw-rung.cur .pwl-hb .pwl-n')].map(n => n.textContent).join('') }));
  ok(S.steps.includes('G1*') && S.shown.join() === 'G1' && S.heads === '345', `the group's starting grade is picked, its screen only (3 Before, 4 lessons, 5 After) ${JSON.stringify(S)}`);
  await p.click('[data-pw-step=G3]');
  ok(await p.evaluate(() => [...document.querySelectorAll('.pw-rung')].filter(r => r.offsetParent).map(r => r.dataset.grade).join() === 'G3' && localStorage.getItem('awsajPathway:step:counting-place-value') === 'G3'), 'a step shows that grade, saved on the device');
  ok(await p.evaluate(() => [...document.querySelectorAll('.pw-rung.cur .ab3')].length >= 2), 'the step checks use the three-part button');
  await p.click('[data-oc="1"]');
  ok(await p.evaluate(() => [...document.querySelectorAll('.pw-rung')].every(r => r.offsetParent) && !document.querySelector('[data-pw-step][aria-pressed=true]')), 'Open all: every grade, one under the other');
  await p.click('.pwp-how');
  ok(await p.evaluate(() => { const h = document.querySelector('[data-pw-how-panel]'); return !h.hidden && /When to give the assessments/.test(h.innerText); }), 'How this works opens its panel');
  ok(await p.evaluate(() => !/\u2014/.test(document.querySelector('#maStrand').innerText) && !/\bmust\b/i.test(document.querySelector('#maStrand').innerText)), 'wording: no em dash, no "must"');
  // the strand page on its own
  await p.goto(B + 'lessons/intervention/geometry/'); await p.waitForSelector('[data-pw-count] .pwp-big', { timeout: 20000 });
  ok(/No school calendar here/.test(await p.evaluate(() => document.querySelector('[data-pw-count]').innerText)), 'the page on its own: the countdown says it needs the school calendar');
  await p.click('[data-pw-pace]'); await p.check('[data-pw-pace-opt][value=own]'); await p.waitForTimeout(100);
  await p.fill('[data-pw-pace-z]', '2027-01-14'); await p.dispatchEvent('[data-pw-pace-z]', 'change'); await p.waitForTimeout(200);
  ok(await p.evaluate(() => +(document.querySelector('[data-pw-days]') || { dataset: {} }).dataset.pwDays === 8), 'the page on its own: my own dates count Sunday to Thursday (8 days)');
  ok(!errs.length, `no page errors ${JSON.stringify(errs.slice(0, 3))}`);
  await b.close();
  console.log(`strand_poster_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
