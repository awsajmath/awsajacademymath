// The corner "+" button's tip names only what is in its group now: while the Guide's Must say has Show me, the group hides its
// own Show me (probmenu.css), so the tip leaves it out; with the Guide closed it is back in both.
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/probmenu_tip_test.js PORT
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const B = `http://127.0.0.1:${process.argv[2] || 8741}/`;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
(async () => {
  const b = await chromium.launch();
  await Promise.all(['g3-multiply-by-1-and-0', 'g2-multiplication-equal-groups', 'g5-multiply-fractions-by-integers'].map(async slug => {
    const p = await b.newPage({ viewport: { width: 1366, height: 768 } }), errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${B}lessons/${slug}/#slide=8`); await p.waitForFunction(() => document.documentElement.classList.contains('g3-showme') && [...document.querySelectorAll('.pm > .pm-b')].some(e => e.offsetParent), null, { timeout: 20000 }).catch(() => { });
    const look = () => p.evaluate(() => { const e = [...document.querySelectorAll('.pm > .pm-b')].find(x => x.offsetParent); if (!e) return null; const g = e.parentNode.querySelector('.pm-g > [data-pm="steps"]');
      return { on: document.documentElement.classList.contains('g3-showme'), tip: e.title, name: e.getAttribute('aria-label'), inGroup: !!g && getComputedStyle(g).display !== 'none' }; });
    let r = await look(); ok(r && r.on && !r.inGroup && !/Show me/.test(r.tip) && r.name === r.tip && /Same/.test(r.tip), `${slug}: Guide open, the tip leaves Show me out ${JSON.stringify(r)}`);
    await p.evaluate(() => document.documentElement.classList.remove('g3-showme')); await p.waitForTimeout(60);
    r = await look(); ok(r && r.inGroup && /Show me/.test(r.tip) && r.name === r.tip, `${slug}: Show me back in the group, the tip names it ${JSON.stringify(r)}`);
    ok(!errs.length, slug + ': page errors ' + errs.slice(0, 2)); await p.close();
  }));
  await b.close(); console.log(`probmenu_tip_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
