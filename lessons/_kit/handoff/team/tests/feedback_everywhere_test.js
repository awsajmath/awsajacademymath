/* Every page, window and print page has a Feedback button that can be tapped (Tim, 26 Dec: "make sure all new surfaces slides and
   new pdf pages have the feedback button"). A new window or page: add it to SPOTS in lessons/player/sitefb.js (pages) or
   panelfb.js (the lesson player), or to MORE in lessons/_kit/add_sitefb.py, then add a line here.
   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/feedback_everywhere_test.js PORT [name]
   Notes are caught here: nothing is sent. (The print tabs open with no request catcher: Playwright holds their requests.) */
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright'), PORT = process.argv[2] || 8123, B = `http://127.0.0.1:${PORT}/`, Q = '?layout=aplus&bar=simple';
const W = (p, ms) => p.waitForTimeout(ms), les = (s, h) => 'lessons/' + s + '/' + Q + (h || ''), G3 = 'g3-identify-angles', X10 = 'g2-subtract-two-numbers-across-a-10';
const tap = async (p, s) => { await p.locator(s).locator('visible=true').first().click({ timeout: 15000 }); await W(p, 700); };
const g3 = f => async p => { await p.evaluate(() => localStorage.setItem('awsaj_route', '{"g":"G3"}')); await p.reload(); await p.waitForSelector('.pc-uh .pc-fam', { timeout: 30000 }); await W(p, 500); if (f) await f(p); };
const js = (ready, run) => async p => { await p.waitForFunction(ready, null, { timeout: 30000 }); await W(p, 1500); await p.evaluate(run); await W(p, 700); };
const PILL = '#sfbBtn';
// [name, page, what to open, the button, a chip its form must have]
const CASES = [
  ['Home', 'index.html', null, PILL], ['Number Fluency page', 'number-fluency.html', null, PILL, 'Timer problem'], ['Guides page', 'guides.html', null, PILL],
  ['Assessment paper', 'lessons/tests/view.html?paper=lessons/tests/g3-area/essential-pre.pdf', null, PILL, 'Answer key is wrong'],
  ['Family page', 'lessons/tests/view.html?paper=lessons/family/g3/nf-1.pdf', null, PILL, 'Arabic is wrong'],
  ['Challenge paper', 'lessons/tests/view.html?paper=lessons/challenge/g3/area.pdf', null, PILL, 'Answer guide is wrong'],
  ['Word cards page', 'lessons/player/wordwall.html?unit=G3.G.1', null, PILL, 'Arabic is wrong'],
  ['Word card on that page', 'lessons/player/wordwall.html?unit=G3.G.1', p => tap(p, '.card'), '.wco .sfb2', 'Arabic is wrong'],
  ['Catch-up paper', 'lessons/intervention/catchup-paper.html', null, PILL], ['Materials to print', 'lessons/materials/print.html', null, PILL],
  ['Catch-up path', 'lessons/intervention/geometry/index.html#catch=G3', null, PILL],
  ['Challenge window', 'index.html', g3(p => tap(p, '[data-challenge]')), '#chPop .sfb2', 'Answer guide is wrong'],
  ['Group window', 'index.html', g3(p => tap(p, 'a[href*="#slides&group"]')), '#gpPop .sfb2'],
  ['Assign window', 'index.html', g3(p => tap(p, '[data-assign-lesson]')), '.asg .sfb2', "Link doesn't work"],
  ['Print window', 'index.html', g3(async p => { await tap(p, '.ll-pdf'); await tap(p, '#gpPop .gp-p'); }), '.prp .sfb2', 'Pages cut off'],
  ['More resources', 'index.html', g3(p => tap(p, 'button:has-text("More resources")')), '.mr-h .sfb2', 'Link is broken'],
  ['Standard window', 'index.html', g3(async p => { await tap(p, 'button:has-text("More resources")'); await W(p, 1200); await tap(p, '[data-std]'); }), '.sp-pop .sfb2', 'Wrong standard'],
  ['Guide window', 'guides.html', js(() => window.AwsajGuides, () => AwsajGuides.open('groups', 0)), '.awg .sfb2'],
  ['Search results', 'index.html', async p => { await p.fill('.ss input', 'perimeter'); await p.waitForSelector('.ss-p .sfb2'); await W(p, 800); }, '.ss-p .sfb2', "Can't find a lesson"],
  ['This week ready', 'index.html', async p => { await W(p, 1500); await p.evaluate(async () => { const s = document.createElement('script'); s.src = 'home/weekready.js'; document.head.append(s); await new Promise(r => { s.onload = r; }); AwsajWeekReady.open(document.body, await AwsajProgressPage.loadAll(), { id: 'x', name: '5T', g: 'G3', path: 'standard' }); }); }, '.wkr .sfb2', 'Wrong lessons'],
  ['Exit ticket corrections', les(X10), async p => { await js(() => window.AwsajEndLesson && window.AwsajExitFix, () => AwsajEndLesson.open())(p); await tap(p, '.fe-t.tm button'); }, '#tmPage .pfb2', 'Reteach does not help'],
  ['Word card in a lesson', les(G3, '#slide=7'), async p => { await js(() => window.AwsajWords && AwsajWords.ready, () => 0)(p); await tap(p, '#kwLayer button'); }, '.wco .pfb2', 'Arabic is wrong'],
  ['Where we are', les(G3, '#sheet'), js(() => window.AwsajWhere && AwsajWhere.open, () => AwsajWhere.open()), '#wwbig .pfb2'],
  ['1 or 2 days', les('g5-short-division'), js(() => window.AwsajTwoDays && AwsajTwoDays.open, () => AwsajTwoDays.open()), '#twoStop .pfb2', 'Stops in the wrong place'],
  ['Number Fluency in a lesson', les(G3), js(() => window.AwsajNF, () => AwsajNF.open('run')), 'button[data-act="fb"]', 'Timer problem'],
  ['Print in a lesson', les(G3, '#print'), null, '.nph .pfb2', 'Pages cut off'],
  ['Steps', les(G3), js(() => window.AwsajSteps, () => AwsajSteps.open('warm-1')), '.ps-layer .pfb2', 'A step is wrong']];
let bad = 0; const ok = (y, n) => { if (!y) bad++; console.log((y ? 'ok   ' : 'FAIL ') + n); };
(async () => {
  const b = await chromium.launch(), only = process.argv[3] && new RegExp(process.argv[3]), list = CASES.filter(c => !only || only.test(c[0]));
  const one = async ([name, url, act, sel, chip]) => {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 } }), posts = []; const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => { const q = r.request(); if (!/\/api\/feedback$/.test(q.url())) return r.abort(); if (q.method() === 'POST') posts.push(q.postDataJSON());
      return r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, body: '{"ok":true}' }); });
    try {
      await p.goto(B + url); await W(p, 1500); if (act) await act(p);
      const player = await p.evaluate(() => !!window.AwsajPlayer), box = player ? '#fbm' : '#sfbM', F = player ? ['#fbText', '#fbm button.go'] : ['#sfbText', '#sfbSend'];
      await p.locator(sel).first().click({ timeout: 15000 }); await p.waitForSelector(box + '.open'); await W(p, 150);
      const chips = await p.$$eval(box + ' [data-t]', e => e.map(x => x.dataset.t)); if (chip && !chips.includes(chip)) throw new Error('no chip ' + chip + ' in ' + chips);
      await p.keyboard.type('a test b'); if (await p.inputValue(F[0]) !== 'a test b') throw new Error('the typing went somewhere else');
      const fit = await p.$eval(F[1], e => { const r = e.getBoundingClientRect(); return r.bottom <= innerHeight && r.top >= 0; }); if (!fit) throw new Error('Send is off the screen');
      await p.click(F[1]); await W(p, 400); if (posts.length !== 1 || !/a test b/.test(posts[0].note)) throw new Error('sent ' + posts.length);
      ok(!errs.length, name + (errs.length ? ': ' + errs[0] : ''));
    } catch (e) { ok(false, name + ': ' + String(e.message).split('\n')[0].slice(0, 200)); } await c.close(); };
  // a page made to print, in its own tab (a lesson prints from its own window since 28 Dec; Number Fluency still opens a tab)
  const tab = async () => { const c = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await c.newPage(); try { await p.goto(B + 'number-fluency.html'); await p.waitForFunction(() => window.AwsajNF); await W(p, 1000); await p.click('[data-do=rec]'); await W(p, 1200);
    const [q] = await Promise.all([c.waitForEvent('page'), p.locator('#nfRoot [data-act*="print"]:visible').first().click()]); await q.waitForSelector(PILL, { timeout: 30000 }); await q.click(PILL);
    ok(/Page to print/.test(await q.innerText('#sfbM .sub')), 'A print tab'); await q.emulateMedia({ media: 'print' }); ok(!await q.isVisible(PILL), 'not on the paper'); } catch (e) { ok(false, 'print tab: ' + e.message.split('\n')[0]); } await c.close(); };
  await Promise.all([tab(), ...[0, 1, 2, 3].map(async () => { while (list.length) await one(list.shift()); })]);
  await b.close(); console.log(bad ? bad + ' failed' : 'all passed'); process.exit(bad ? 1 : 0);
})();
