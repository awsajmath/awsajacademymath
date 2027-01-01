// The Steps of sharing and grouping problems (audit 26-04a-02): the plates fill with the right number of counters, and the
// rings go round real groups, never round every counter.   node share_group_steps_test.js [PORT]
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8977;
// lesson, problem, kind, groups, in each group
const CASES = [
  ['g1-make-equal-groups-sharing', 'wedo-0', 'share', 4, 5], ['g1-make-equal-groups-sharing', 'wedo-2', 'group', 2, 9], ['g1-make-equal-groups-sharing', 'ido-1', 'share', 4, 3],
  ['g1-make-equal-groups-grouping', 'wedo-0', 'group', 5, 3], ['g1-make-equal-groups-grouping', 'wedo-1', 'group', 4, 5], ['g1-make-equal-groups-sharing', 'youdo-2', 'share', 3, 3],
  ['g1-divide-by-2', 'wedo-2', 'group', 2, 5], ['g1-odd-and-even-numbers', 'wedo-0', 'group', 4, 2], ['g2-divide-by-4', 'wedo-0', 'share', 4, 6],
  ['g3-multiply-and-divide-by-6', 'youdo-1', 'group', 5, 6], ['g3-multiply-and-divide-by-9', 'wedo-0', 'share', 9, 3], ['g3-12-times-table-and-division-facts', 'wedo-2', 'group', 4, 3],
];
(async () => {
  const b = await chromium.launch(); let bad = 0, n = 0; const ok = (c, m) => { n++; if (!c) { bad++; console.log('FAIL', m); } };
  const Q = CASES.slice(), one = async () => { while (Q.length) { const [L, q, kind, groups, each] = Q.shift(), id = L + ' ' + q;
    const c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); await c.route(/\/bundles\//, r => r.abort());
    const p = await c.newPage(); p.on('pageerror', e => ok(false, id + ' ' + e.message));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple&stems=auto`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajSteps && AwsajSteps.ready && window.AwsajCPATypes, null, { timeout: 60000 }); await p.waitForTimeout(500);
    await p.evaluate(q => AwsajSteps.open(q), q); await p.waitForFunction(() => AwsajSteps.state().open);
    const d = await p.evaluate(() => (AwsajSteps.state().pic || {}).deal); ok(d && d.kind === kind && d.groups === groups && d.each === each, `${id}: ${JSON.stringify(d)}`);
    let most = 0, was = -1, back = false, num = 0;
    for (let i = 0; i < 12; i++) { const s = await p.evaluate(() => { const s = AwsajSteps.state(), g = document.querySelector('.ps-short svg.ps-pic'); return { stage: s.stage, d: g ? g.querySelectorAll('.ps-dealt').length : 0, r: g ? g.querySelectorAll('.ps-group').length : 0, t: g ? g.querySelectorAll('text.ps-cnt').length : 0 }; });
      const v = kind === 'share' ? s.d : s.r; if (v < was) back = true; was = v; most = Math.max(most, v); num = Math.max(num, s.t); if (s.stage === 'know') break; await p.evaluate(() => AwsajSteps.next()); await p.waitForTimeout(150); }
    const want = kind === 'group' ? groups * (L.startsWith('g3-12') ? 2 : 1) : groups * each;
    if (kind === 'share' && !most) ok(num >= groups, `${id}: the parts of the bar have no number`); else ok(most === want, `${id}: ${most} drawn, ${want} wanted`);
    ok(!back, `${id}: something drawn was taken away again`); await c.close(); } };
  await Promise.all([one(), one(), one()]); await b.close();
  console.log(`${n - bad} of ${n} checks passed`); process.exit(bad ? 1 : 0);
})();
