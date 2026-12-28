/* The large window on an MW4K sheet (Ana, 28 Dec: tools on the sheets go large and work as in a lesson).
     node lessons/_kit/handoff/team/tests/mw4k_large_test.js [port]
   The sheet itself is never used: Drive's answer is a blank page made here, and the problems come from home/mw4k_steps.json and home/mw4k_p1. */
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8000;
const CASES = [['steps of our own', '1sQIR9e4K7cFmVjLHa8r7os3emeKeH1ge', 'G2'], ['a tool in Steps', '1mnzQ7g0lCgx3MhRfOvJjPbhH22DFd4Yi', 'K'], ['a ratio', '1g7HoqUZ6t9podnmCiNB-YVyQ1CSoo5Ms', 'G5']];
const SIZES = [[1366, 768], [1280, 640], [820, 1180]];
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), c0 = await b.newContext(), q = await c0.newPage(); await q.setContent('<p>A page of our own</p>'); const pdf = await q.pdf({ width: '8.5in', height: '11in' }); await c0.close();
  const jobs = CASES.flatMap(c => SIZES.map(v => [c, v]));
  await Promise.all([1, 2, 3].map(async () => { while (jobs.length) {
    const [[what, id, g], [w, h]] = jobs.shift(), T = `${what} ${w}x${h}: `, c = await b.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: 'reduce' }), p = await c.newPage(), er = [];
    p.on('pageerror', e => er.push(String(e).slice(0, 140)));
    await p.route('**/www.googleapis.com/**', r => r.fulfill({ body: pdf, contentType: 'application/pdf', headers: { 'access-control-allow-origin': '*' } }));
    await p.goto(`http://localhost:${PORT}/lessons/sheet/?id=${id}&t=Sheet&g=${g}`);
    await p.waitForFunction(() => document.querySelector('.mw-lg') && !document.getElementById('mwCover') && window.AwsajTK, null, { timeout: 60000 }); await p.waitForTimeout(800);
    const look = () => p.evaluate(() => { const V = e => { if (!e) return null; const r = e.getBoundingClientRect(); return r.width && r.height ? { l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height } : null; }, q = s => V(document.querySelector(s)), line = document.querySelector('#apTwLine');
      return { big: document.documentElement.classList.contains('ap-tw'), act: AwsajAplus.S.active, pane: q('#mwSteps'), lg: q('.mw-lg'), line: line && V(line) ? line.querySelector('.tw-t').textContent.trim() : '', n: line && V(line) ? line.querySelector('.tw-n').textContent : '', back: line ? line.querySelector('.tw-x').textContent : '', name: AwsajSheetNav.name(),
        next: V([...document.querySelectorAll('#mwSteps .dm-next, #mwSteps .go .m')].find(e => e.offsetWidth)), whole: q('#mwWhole') }; });
    const next = async () => { await p.evaluate(() => AwsajSheetNav.step(1)); await p.waitForTimeout(700); };
    let s = await look(); ok(!s.big, T + 'the sheet opens with the tools beside it');
    if (w <= 900) { ok(!s.lg, T + 'no larger window on a narrow screen, as in a lesson'); ok(!er.length, T + er[0]); await c.close(); continue; }
    const small = s.pane.w; ok(s.lg && s.lg.h >= 44 && s.lg.w >= 44, T + 'Steps has the larger window button');
    await p.click('.mw-lg'); await p.waitForTimeout(700); s = await look();
    ok(s.big && s.pane.w > small * 2 && s.pane.w > w * .85, T + 'Steps takes the room of the sheet'); ok(!s.line && s.lg, T + 'its own way back, no second line'); ok(s.next && s.next.b <= h && s.next.r <= w, T + 'Next step is in sight');
    await next(); s = await look(); ok(s.big && /Problem 2/.test(s.name), T + 'Next problem keeps Steps large');
    await p.click('.mw-lg'); await p.waitForTimeout(500); s = await look(); ok(!s.big && s.act === 'guide' && Math.abs(s.pane.w - small) < 4, T + 'back to the sheet');
    // a tool of this problem in its own tab
    await p.evaluate(() => AwsajAplus.openTool(Object.assign({}, AwsajAplus.sheetBest[0]))); await p.waitForTimeout(600);
    await p.evaluate(() => [...document.querySelectorAll('.tpl')].find(e => !e.hidden && e.offsetWidth).click()); await p.waitForTimeout(600); s = await look(); const l2 = s.line;
    ok(s.big && /^tool:/.test(s.act), T + 'the tool goes large'); ok(l2.length > 4 && s.n === '2', T + 'the problem is in the line on top: ' + l2); ok(s.back === 'Back to the sheet', T + 'the way back names the sheet');
    await next(); s = await look(); ok(s.big && /^tool:/.test(s.act) && s.n === '3' && s.line !== l2, T + 'Next problem: the tool stays large, the line has the new problem'); ok(!s.whole, T + 'no Whole page button over the tool');
    // a tool that is not one of the problem's own: Next opens Steps, still large
    await p.evaluate(() => { AwsajAplus.openTool({ k: 'geoboard' }); }); await p.waitForTimeout(600); await p.evaluate(() => { if (!document.documentElement.classList.contains('ap-tw')) [...document.querySelectorAll('.tpl')].find(e => !e.hidden && e.offsetWidth).click(); }); await p.waitForTimeout(500);
    await next(); s = await look(); ok(s.big && s.act === 'guide' && !s.line, T + 'from another tool, Next opens Steps large');
    ok(!er.length, T + 'no page error ' + er[0]); await c.close();
  } }));
  await b.close(); console.log(`mw4k_large_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
