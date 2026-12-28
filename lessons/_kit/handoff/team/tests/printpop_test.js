// Show or Print on the site (Ana, 28 Dec 2026; home/grouppop.js, home/printpop.js). A lesson row's buttons ask Show or Print; Print
// opens the lesson's Print screen over the page with only that part checked, and closing leaves the page where it was.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/printpop_test.js PORT [--shots DIR]
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8741', BASE = `http://127.0.0.1:${PORT}/`, si = process.argv.indexOf('--shots'), DIR = si > 0 ? process.argv[si + 1] : '';
const S = 'g5-divide-a-whole-number-by-a-unit-fraction';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1600, height: 850 }, deviceScaleFactor: DIR ? 2 : 1 });
  ctx.setDefaultTimeout(8000); await ctx.addInitScript(() => { window.AWSAJ_TODAY = '2027-01-03'; window.print = () => { window.top.__printed = (window.top.__printed || []).concat(window.document.title + (window === window.top ? ' TOP' : '')); }; });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const errs = [], p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message));
  const shot = n => (DIR ? p.screenshot({ path: `${DIR}/${n}.png` }) : null);
  await p.goto(BASE + 'index.html'); await p.waitForTimeout(2500);
  await p.evaluate(() => [...document.querySelectorAll('button,a')].find(e => /^5\s*Grade 5/.test(e.innerText.trim())).click());
  const row = k => p.locator(`a[${k}*="${S}"]`).first(), B = row('data-hw-lesson'); await B.waitFor({ timeout: 15000 });
  await B.evaluate(e => window.scrollBy(0, e.getBoundingClientRect().top - 420)); await p.waitForTimeout(500); await shot('row');
  ok(!(await p.$('[data-print-lesson]')), 'no Print button on the lesson rows');
  const y = await p.evaluate(() => scrollY), url = p.url(), F = p.frameLocator('.prp iframe');
  const pages = async () => { await p.waitForSelector('.prp.on', { timeout: 30000 }); const h = await p.waitForSelector('.prp iframe'), f = await h.contentFrame(); await f.waitForFunction(() => /\d page/.test((document.querySelector('.pz-print small') || {}).textContent || ''), null, { timeout: 40000 }); await p.waitForTimeout(150); return f; };
  const on = f => f.evaluate(() => [...document.querySelectorAll('.pz [data-pick].on')].map(x => x.dataset.pick).join());
  // every button asks, and Print checks its own part
  const parts = { 'data-sheet-lesson': '', 'data-open-lesson': 'slides', 'data-hw-lesson': 'hw', 'data-xp-lesson': 'extra', 'data-mastery-lesson': 'ms' };
  for (const [k, w] of Object.entries(parts)) {
    const a = row(k); if (!(await a.count())) { ok(false, 'no ' + k); continue; }
    await a.click(); ok(await p.locator('#gpPop .gp-b').allInnerTexts().then(t => t.join().replace(/\s/g, '') === 'Show,Print'), k + ' asks Show or Print'); if (w === 'hw') await shot('ask');
    await p.click('#gpPop .gp-p'); const f = await pages(), got = await on(f); ok(w ? got === w : /wedo/.test(got) && !/extra|slides|hw|ms/.test(got), `${k}: Print checks only that part (${got})`);
    if (w === 'hw') { await shot('print'); ok(/^Print · Divide a whole number/.test(await p.innerText('#prpT')), 'title: ' + await p.innerText('#prpT'));
      await f.evaluate(() => document.querySelector('.pz-print').click()); const pr = await p.evaluate(() => window.__printed || []); ok(pr.length === 1 && !/TOP/.test(pr[0]), 'prints the pages, not the site: ' + pr);
      await f.evaluate(() => document.querySelector('.t-extra').click()); await pages(); ok(await on(f) === 'extra,hw', 'another part can be added (' + await on(f) + ')'); }
    await p.click('.prp-x'); ok(!(await p.$('.prp')) && await p.evaluate(() => scrollY) === y && p.url() === url && ctx.pages().length === 1, k + ': x closes it, same page and place');
  }
  // Group: 2 or 3 groups, each with Show and Print
  await row('data-group-view').click(); ok(await p.locator('#gpPop .gp-b').count() === 4, 'Group: Show and Print for 2 and for 3 groups'); await shot('group'); await p.keyboard.press('Escape'); ok(!(await p.$('#gpPop')), 'Escape closes it');
  await row('data-group-view').click(); await p.click('#gpPop .gp-r:nth-of-type(3) .gp-p, #gpPop .gp-p >> nth=1'); ok(await on(await pages()) === 'g3stu', '3 groups, Print: the 3 group packet');
  await F.locator('.pz-print').press('Escape'); await p.waitForTimeout(100); ok(!(await p.$('.prp')) && await p.evaluate(() => scrollY) === y, 'Escape closes it, same place');
  await B.click(); await p.click('.gp-p'); await p.waitForSelector('.prp'); await p.mouse.click(4, 400); ok(!(await p.$('.prp')), 'a tap outside closes it, even while it loads');
  // the settings: Show or Print with no question
  await p.evaluate(() => localStorage.setItem('awsajPrintSet', '{"press":"print"}')); await B.click(); ok(!(await p.$('#gpPop')) && await on(await pages()) === 'hw', 'setting Print: no question'); await p.click('.prp-x'); await p.evaluate(() => localStorage.removeItem('awsajPrintSet'));
  // Ctrl and a tap: a new tab, as before
  const [n] = await Promise.all([ctx.waitForEvent('page'), row('data-xp-lesson').click({ modifiers: ['Control'] })]); ok(/#extra/.test(n.url() + await n.waitForURL(/#extra/).then(() => ''))
    , 'Ctrl and a tap: the lesson in a new tab'); await n.close();
  // More resources: the support lessons and the MW4K sheets ask too
  await p.locator(`[data-lesson-row]:has(a[data-hw-lesson*="${S}"]) [data-more-res]`).first().click(); await p.waitForTimeout(1500);
  const sup = p.locator('.mr-lad a').first(); if (await sup.count()) { await sup.click(); ok(await p.locator('#gpPop .gp-b').count() === 2, 'a support lesson asks Show or Print'); await shot('support'); await p.keyboard.press('Escape'); } else ok(false, 'no support lesson in More resources');
  const mw = p.locator('.ws-a').first(); if (await mw.count()) { await mw.click(); ok(await p.locator('#gpPop .gp-b').count() === 2, 'an MW4K sheet asks Show or Print'); await shot('mw4k');
    const [m] = await Promise.all([ctx.waitForEvent('page'), p.click('#gpPop .gp-p')]); ok(/lessons\/sheet\/\?.*id=.*&print=1/.test(m.url()), 'MW4K Print: ' + m.url()); await m.close(); } else ok(false, 'no MW4K sheet in More resources');
  await p.setViewportSize({ width: 820, height: 1100 }); await B.scrollIntoViewIfNeeded(); await B.click(); await p.click('.gp-p'); const f = await pages();
  ok(await f.evaluate(() => document.querySelector('.pz').scrollWidth <= document.querySelector('.pz').clientWidth + 1), 'fits an iPad'); await shot('ipad');
  ok(!errs.length, 'no script errors: ' + errs.slice(0, 3)); console.log(`printpop: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
