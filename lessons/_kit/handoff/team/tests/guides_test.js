// Guides (Tim, 21 Dec; home/guides.js + guides.css + guides.html):
//  - Home's Your path has a Guides button: the step-by-step pop-up, 3 guides as tabs, 6 steps each, Back/Next, arrows, Esc
//  - the groups guide gives the strand assessment BEFORE making groups (Tim's answer 3)
//  - guides.html shows all 6 steps; guides.html?print=all has a landscape poster + a portrait checklist per guide (6 sheets)
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/guides_test.js PORT
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8762), B = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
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
  await p.goto(B + 'guides.html#assess'); await p.waitForTimeout(800);
  ok((await p.$$('.awg-row')).length === 6, 'Guides page: 6 steps at once');
  ok((await p.$$('.awg-row h2 .awg-rq.req')).length === 3, 'assessments guide: 3 required (strand at the start, strand retest for Intervention groups and domain at the end)');
  await p.goto(B + 'guides.html?print=all'); await p.waitForTimeout(800);
  ok((await p.$$('.awg-land')).length === 3 && (await p.$$('.awg-port')).length === 3, 'print: a poster and a checklist for each guide');
  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  await b.close(); console.log(`guides_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
