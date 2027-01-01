// Audit 4.0, January faults: the PK4 strand assessment of 4 January (home/teaching.js backWeek), the Grade 3 Base Ten domain
// assessment on the grade page header (index.html lateE), and Steps that count the solid a homework picture is marked with.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/audit4_january_test.js PORT
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const BASE = `http://127.0.0.1:${process.argv[2] || 8901}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

(async () => {
  const b = await chromium.launch();
  const open = async (url, day, store) => { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await ctx.addInitScript(([d, s]) => { window.AWSAJ_TODAY = d; Object.defineProperty(navigator, 'webdriver', { get: () => false }); sessionStorage.awsajSeen = '1'; localStorage.awsaj_tour = '1'; Object.keys(s).forEach(k => { localStorage[k] = JSON.stringify(s[k]); }); }, [day, store || {}]);
    const p = await ctx.newPage(); await p.goto(BASE + url, { waitUntil: 'domcontentloaded' }); return p; };
  const home = async (grade, day, given, marks) => { const p = await open('index.html', day, { awsaj_class: { grade }, awsaj_my_teaching_v1: { v: 1, groups: ['Standard', 'Priority', 'Essential'].map((x, i) =>
      ({ id: 'g' + i, name: x, path: 'grade', grade, pace: x, since: '2027-01-04', given: given || {}, moved: {}, marks: marks || {}, keep: {}, stop: {}, ok: {} })) } });
    await p.waitForSelector('#hm2Row [data-hm2-rc]'); await p.waitForTimeout(1500); const t = await p.$$eval('#hm2Row [data-hm2-rc]', L => L.map(e => e.innerText.replace(/\s+/g, ' '))); await p.context().close(); return t; };
  await Promise.all([
    home('PK', '2027-01-04').then(L => ok(L.length === 3 && L.every(t => /Strand assessment · Counting and Place Value Required · Mon 4 Jan \(today\)/.test(t)), 'PK4, 4 January: every pacing shows the strand assessment ' + L[0])),
    ...[['05', 'Represent 0 to 5', /first taught 24 Nov/], ['06', 'Composition', /first taught (29 Nov|30 Nov|1 Dec)/, { 'pk-represent-0-to-5.W15': ['t', '2027-01-05'] }],
      ['07', 'Find 6, 7 and 8', /first taught (8|10) Dec/, { 'pk-represent-0-to-5.W15': ['t', '2027-01-05'], 'pk-composition.W15': ['t', '2027-01-06'], 'pk-find-6-7-and-8': ['t', '2026-12-10'] }]].map(([d, n, when, marks]) =>
      home('PK', '2027-01-' + d, { 'strand:counting-place-value:d:9': 'g' }, marks).then(L => ok(L.every(t => t.includes(n + ' Review') && when.test(t) && !/Week 15/.test(t)), `PK4, ${d} January: every pacing shows the review lesson ${n} and no Week 15 quiz: ${L}`))),
    home('PK', '2027-01-10').then(L => ok(L.every(t => !/Strand assessment · Counting/.test(t)), 'PK4, 10 January: lessons again, not the strand assessment')),
    home('K', '2027-01-04').then(L => ok(L.every(t => !/Strand assessment/.test(t)), 'Kindergarten has lessons on 4 January: nothing changes')),
    (async () => { const p = await open('index.html', '2027-01-04'); await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('[data-gp-late]'); await p.waitForTimeout(800);
      const t = await p.innerText('[data-gp-countdown]'); ok(/Thu 7 Jan[\s\S]*Base Ten domain assessment, Sun 10 Jan[\s\S]*Tue 12 Jan/.test(t), 'Grade 3 header: the 3 required assessments in date order: ' + t); })(),
    ...[['g3-find-the-rule-in-an-input-output-table', 'How many edges?', /rectangular prism/, /rectangular prism has 12 edges/], ['g3-compare-decimals', 'How many vertices?', /square pyramid/, /square pyramid has 5 vertices/],
      ['g3-convert-between-pounds-and-pence', 'How many flat faces?', /cone/, /cone has 1 flat face\./]].map(async ([l, q, first, end]) => {
      const p = await open(`lessons/${l}/index.html?layout=aplus&bar=simple`, '2027-01-04'); await p.waitForFunction(() => window.AwsajSteps && AwsajSteps.ready && document.querySelector('section[data-q^=hw] .pp-pr'), null, { timeout: 25000 });
      await p.evaluate(q => { const x = [...document.querySelectorAll('section[data-q^=hw]')].find(x => (x.querySelector('.pp-pr') || {}).textContent.trim() === q); AwsajSteps.open(x.dataset.q); }, q); await p.waitForTimeout(1200);
      const txt = () => p.evaluate(() => { const e = [...document.querySelectorAll('#psWin,.ps-win,[class*=ps-][role=dialog]')].find(e => e.offsetWidth); return e ? e.innerText.replace(/\s+/g, ' ') : ''; });
      for (let k = 0; k < 40 && !(await txt()); k++) await p.waitForTimeout(250);
      const L = []; for (let k = 0; k < 9; k++) { L.push(await txt()); await p.evaluate(() => AwsajSteps.next()); await p.waitForTimeout(300); }
      ok(first.test(L[0]) && L.some(t => end.test(t)) && !L.some(t => /tens|rod/i.test(t)), `${l}: "${q}" counts the shape`); })]);
  await b.close();
  console.log(`audit4_january_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})().catch(e => { console.log('CRASH', e.message); process.exit(2); });
