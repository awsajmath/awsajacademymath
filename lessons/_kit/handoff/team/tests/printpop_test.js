// Print on the lessons page (Tim, 24 Dec): a lesson row's Print opens the Print menu over the page (home/printpop.js), the
// pages to print open in the same window, and closing leaves the page where it was.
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
  const B = p.locator(`a[data-print-lesson*="${S}"]`).first(); await B.waitFor({ timeout: 15000 });
  await B.evaluate(e => window.scrollBy(0, e.getBoundingClientRect().top - 420)); await p.waitForTimeout(500);
  const y = await p.evaluate(() => scrollY), url = p.url(); await shot('row');
  const F = p.frameLocator('.prp iframe'), D = F.frameLocator('#ppDoc'), opened = async () => { await p.waitForSelector('.prp.on', { timeout: 30000 }); await p.waitForTimeout(500); };
  // the page is shown at 90%, and Playwright misplaces a click in a frame there: a real mouse click, at the place worked out here
  const tap = async (sel, inDoc) => { await (inDoc ? D : F).locator(sel).first().waitFor({ timeout: 40000 }); await p.waitForTimeout(150);
    const at = await p.evaluate(([sel, inDoc]) => { const f = document.querySelector('.prp iframe'), a = f.getBoundingClientRect(), k = a.width / f.contentWindow.innerWidth; let d = f.contentDocument; if (inDoc) d = d.querySelector('#ppDoc').contentDocument;
      const e = d.querySelector(sel); e.scrollIntoView({ block: 'nearest' }); const r = e.getBoundingClientRect(); return [a.left + (r.left + r.width / 2) * k, a.top + (r.top + r.height / 2) * k]; }, [sel, inDoc]); await p.mouse.click(...at); await p.waitForTimeout(150); };
  const t0 = Date.now(); await B.click(); await opened(); console.log('  opens in ' + (Date.now() - t0 - 500) + ' ms');
  ok(ctx.pages().length === 1 && p.url() === url, 'no new tab, same page');
  ok(/^Print · Divide a whole number/.test(await p.innerText('#prpT')), 'title: ' + await p.innerText('#prpT'));
  ok(await F.locator('.pm-row').count() > 1 && await F.locator('.pp-go').isEnabled(), 'the menu shows'); await shot('menu');
  await tap('[data-ro=lesson]'); ok(await F.locator('.pm-chips').count() === 1, 'Parts opens');
  // the pages
  await tap('.pp-go'); await D.locator('#ppbar button').waitFor({ timeout: 40000 }); await p.waitForTimeout(1500);
  ok(await p.locator('.prp.doc').count() === 1 && await D.locator('.page').count() >= 2 && ctx.pages().length === 1, 'the pages open in the same window'); await shot('pages');
  await tap('#ppbar button', true); const pr = await p.evaluate(() => window.__printed || []);
  ok(pr.length === 1 && /· Print$/.test(pr[0]), 'prints the pages, not the site: ' + pr);
  await p.click('.prp-k'); ok(await F.locator('#ppDoc').count() === 0 && await F.locator('.pp-go').isVisible() && !(await p.$('.prp.doc')), 'Back goes to the menu');
  // the practice sheet builder comes over the menu
  await tap('[data-build]'); await F.locator('#xbOv > *').first().waitFor(); await p.waitForTimeout(400); await shot('builder');
  ok(await F.locator('#xbOv').evaluate(e => { const r = e.firstElementChild.getBoundingClientRect(), t = document.elementFromPoint(r.left + r.width / 2, r.top + 20); return e.contains(t); }), 'the builder is on top');
  await p.click('.prp-x'); ok(!(await p.$('.prp')) && await p.evaluate(() => scrollY) === y && await B.evaluate(e => e === document.activeElement), 'x closes; same place, back on the button');
  // Escape, from inside the frame: pages, menu, closed
  await B.click(); await opened(); await tap('.pp-go'); await D.locator('#ppbar button').waitFor({ timeout: 40000 });
  await D.locator('#ppbar button').press('Escape'); ok(!(await p.$('.prp.doc')) && !!(await p.$('.prp')), 'Escape on the pages: back to the menu');
  await F.locator('.pp-go').press('Escape'); ok(!(await p.$('.prp')) && await p.evaluate(() => scrollY) === y, 'Escape on the menu: closed, same place');
  await B.click(); await p.waitForSelector('.prp'); await p.mouse.click(8, 400); ok(!(await p.$('.prp')), 'a tap outside closes it, even while it loads');
  const [n] = await Promise.all([ctx.waitForEvent('page'), B.click({ modifiers: ['Control'] })]); await n.waitForSelector('#navPrintBox.open', { timeout: 30000 });
  ok(/#print$/.test(n.url()) && await n.locator('#navPrintBox .nph').isVisible(), 'Ctrl and a tap: the lesson in a new tab, as before'); await shot2(n);
  const [d] = await Promise.all([ctx.waitForEvent('page'), n.locator('#navPrintBox .pp-go').click()]); await d.waitForSelector('#ppbar', { timeout: 40000 }); ok(true, 'the lesson\'s own Print still uses a tab'); await d.close(); await n.close();
  await p.setViewportSize({ width: 820, height: 1100 }); await B.scrollIntoViewIfNeeded(); await B.click(); await opened();
  ok(await F.locator('.npb').evaluate(e => e.scrollWidth <= e.clientWidth + 1), 'fits an iPad'); await shot('ipad');
  ok(!errs.length, 'no script errors: ' + errs.slice(0, 3)); console.log(`printpop: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
  async function shot2(q) { if (DIR) { await q.setViewportSize({ width: 1600, height: 850 }); await q.waitForTimeout(600); await q.screenshot({ path: DIR + '/before.png' }); } }
})().catch(e => { console.error(e); process.exit(1); });
