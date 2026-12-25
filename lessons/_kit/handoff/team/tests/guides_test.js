// Guides (Tim, 21 Dec; home/guides.js + guides.css + guides.html):
//  - Home's Your path has a Guides button: the step-by-step pop-up, 3 guides as tabs, 6 steps each, Back/Next, arrows, Esc
//  - the groups guide gives the strand assessment BEFORE making groups (Tim's answer 3)
//  - How this works on Home, a grade page, My Teaching, Assessments and Number Fluency starts the section guide: it lights up
//    each part of the page (the light is on the screen, the card is on the screen), Next to the end, Esc closes it
//  - guides.html shows all 6 steps; guides.html?print=all has a landscape poster + a portrait checklist per guide (6 sheets)
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/guides_test.js PORT
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8762), B = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const onScreen = p => p.evaluate(() => { const c = document.querySelector('.awg-tc'), r = c.getBoundingClientRect(), z = 1;
  const h = document.querySelector('.awg-hole'), hr = h.getBoundingClientRect(), found = c.dataset.awgFound === '1';
  return { card: r.top >= 0 && r.bottom <= innerHeight + 1 && r.left >= 0 && r.right <= innerWidth + 1, hole: !found || (hr.bottom > 0 && hr.top < innerHeight), found }; });
async function tour(p, L, btn, minFound) {
  await p.click(btn); await p.waitForSelector('.awg-tc', { timeout: 5000 }).catch(() => { });
  const n = await p.evaluate(() => document.querySelectorAll('.awg-td button').length);
  ok(n >= 3, `${L}: section guide opens with its parts (${n})`);
  let found = 0;
  for (let i = 0; i < n; i++) {
    const s = await onScreen(p); if (s.found) found++;
    ok(s.card && s.hole, `${L} part ${i + 1}: card and light on the screen ${JSON.stringify(s)}`);
    if (i < n - 1) { await p.click('[data-awt-next]'); await p.waitForTimeout(150); }
  }
  ok(found >= minFound, `${L}: lights up at least ${minFound} parts (${found})`);
  await p.keyboard.press('Escape'); ok(!(await p.$('.awg-tour')), `${L}: Esc closes it`);
}
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(B + 'index.html'); await p.waitForTimeout(2500);
  await p.click('[data-act=guides]'); await p.waitForSelector('.awg-p');
  ok((await p.$$('.awg-tabs [data-awg-tab]')).length === 3, 'pop-up: 3 guides as tabs');
  ok((await p.$$('.awg-dots li')).length === 6, 'pop-up: 6 steps');
  await p.keyboard.press('ArrowRight');
  ok(/Give the assessment/.test(await p.textContent('.awg-l h2')), 'groups guide: step 2 is Give the assessment (before Make your groups)');
  for (let i = 0; i < 5; i++) await p.click('[data-awg-next]');
  ok(await p.getAttribute('.awg', 'data-awg-guide') === 'groups' && /Moving/.test(await p.textContent('.awg-tabs .on')), 'Next after step 6 moves to the next guide');
  await p.keyboard.press('Escape'); ok(!(await p.$('.awg')), 'pop-up: Esc closes it');
  await tour(p, 'Home', '[data-howto=home]', 3);
  await p.evaluate(() => [...document.querySelectorAll('#maTop button')].find(x => x.innerText.trim() === '3').click()); await p.waitForTimeout(1500);
  await tour(p, 'Grade 3 page', '[data-howto=grade]', 5);
  await p.evaluate(() => [...document.querySelectorAll('button,a')].find(x => x.innerText.trim().startsWith('My Teaching')).click()); await p.waitForTimeout(1200);
  await tour(p, 'My Teaching', '[data-howto=teaching]', 3);
  await p.evaluate(() => [...document.querySelectorAll('button,a')].find(x => x.innerText.trim().startsWith('Assessments')).click()); await p.waitForTimeout(1200);
  await tour(p, 'Assessments', '[data-howto=assess-home]', 3);
  await p.goto(B + 'number-fluency.html'); await p.waitForTimeout(1500);
  await tour(p, 'Number Fluency', '[data-do=how]', 5);
  await p.goto(B + 'guides.html#assess'); await p.waitForTimeout(800);
  ok((await p.$$('.awg-row')).length === 6, 'Guides page: 6 steps at once');
  ok((await p.$$('.awg-row h2 .awg-rq.req')).length === 3, 'assessments guide: 3 required (strand at the start, strand retest for Intervention groups and domain at the end)');
  await p.goto(B + 'guides.html?print=all'); await p.waitForTimeout(800);
  ok((await p.$$('.awg-land')).length === 3 && (await p.$$('.awg-port')).length === 3, 'print: a poster and a checklist for each guide');
  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  await b.close(); console.log(`guides_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
