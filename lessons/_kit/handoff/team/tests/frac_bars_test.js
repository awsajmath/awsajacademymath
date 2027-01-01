// The Steps picture of a problem with a fraction is made from the problem as shown, with its fraction lines (28 Dec 2026;
// lessons/player/probsteps.js fracModel and drawFrac). 1/5 × 6 was read as "1 5 × 6" and drew 5 groups of 6 dots; 2/9 drew 29
// counters; 5/6 was two number boxes; 3/20 L was "320 L".
// - each kind draws its own picture, with the right number of pieces and the right answer on the last step;
// - a fraction × a whole number: the pieces go on the bar one group at a time, and the bars that are full say "1 whole";
// - the picture does not say the answer before its step does;
// - pictures that were right (5 of 30 loaves counted, 24 shared into 4 groups) stay.
//   node lessons/_kit/handoff/team/tests/frac_bars_test.js PORT
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const { chromium } = require('./long_steps');
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
// [lesson, problem, what it is, scene, pieces on the bars (or null), what the last picture must say, what the first may not say]
const L = [
  ['g4-multiply-a-unit-fraction-by-an-integer', 'mastery-1', '1/5 × 6', 'times', 6, ['1 whole', '6 5'], '1 whole'],
  ['g4-multiply-a-non-unit-fraction-by-an-integer', 'mastery-18', '7/8 × 5, a story', 'times', 35, ['1 whole', '35 8'], '1 whole'],
  ['g3-add-two-or-more-fractions', 'mastery-14', '2/5 + 4/5', 'add', 6, ['1 whole', '2 5 + 4 5 = 1 1 5'], '1 1 5'],
  ['g5-subtract-mixed-numbers', 'mastery-15', '2 3/5 − 1 1/2', 'take', 26, ['2 3 5 − 1 1 2 = 1 1 10'], '= 1 1 10'],
  ['g5-divide-a-whole-number-by-a-unit-fraction', 'mastery-3', '2 ÷ 1/3', 'whole', 6, ['2 ÷ 1 3 = 6'], '= 6'],
  ['g5-divide-any-fraction-by-an-integer', 'mastery-5', '5/8 ÷ 4', 'share', null, ['1 share', '5 8 ÷ 4 = 5 32'], '5 32'],
  ['g5-multiply-fractions-by-fractions', 'mastery-1', '3/4 × 2/5', 'area', null, ['3 4 × 2 5 = 3 10'], '3 10'],
  ['g4-recognise-equivalent-fractions', 'mastery-27', '2/5 and 17/20', 'two', null, ['2 5 < 17 20'], '<'],
  ['g5-fraction-of-an-amount', 'mastery-8', '3/10 of 120', 'of', null, ['120', '36'], null],
  ['g4-convert-improper-fractions-to-mixed-numbers', 'mastery-15', '7 cups, 2 in a pitcher', 'parts', 7, ['1 whole', '7 2'], '7 2'],
  ['g4-thousandths-as-decimals', 'mastery-1', '86/1000 as a decimal', 'nums', null, ['86 1000', '0.086'], '0.086'],
];
const KEEP = [['g2-unit-fractions-of-a-set-of-objects', 'mastery-16', '1/6 of 30 loaves']];
(async () => {
  const b = await chromium.launch(), Q = L.concat(KEEP.map(k => [...k, ''])).slice();
  await Promise.all([0, 1, 2].map(async () => {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, reducedMotion: 'no-preference' }); await ctx.addInitScript(() => { window.AWSAJ_ASK_OFF = true; });
    const p = await ctx.newPage();
    while (Q.length) { const [slug, q, name, scene, pieces, last, not] = Q.shift();
      await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`);
      await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 });
      const R = await p.evaluate(async q => {
        const S = window.AwsajSteps, w = ms => new Promise(r => setTimeout(r, ms)), look = () => { const s = document.querySelector('.ps-layer .ps-parts svg.ps-frac'); return s ? { cls: s.getAttribute('class'), t: [...s.querySelectorAll('text')].map(t => t.textContent.trim()).join(' '), n: s.querySelectorAll('.ps-pc').length, r: [...s.querySelectorAll('.ps-pc')].reduce((a, g) => a + g.querySelectorAll('rect').length, 0), d: [...s.querySelectorAll('.ps-pcin')].map(g => parseFloat(getComputedStyle(g).animationDelay)) } : null; };
        const it = S._item(q), P = window.AwsajPlayer, i = P.slides.indexOf(it.el.closest('section')); if (i >= 0) P.nav.go(i); await w(150);
        await S.open(q); S.go(1); await w(250); const a = look(); S.go(S.state().total); await w(250);
        const z = look(); let e = z; const M = S.state().total; for (let k = M; !e && k > 1; k--) { S.go(k - 1); await w(150); e = look(); }
        return { a, z: e }; }, q);
      if (!scene) { ok(!R.a && !R.z, `${name}: its picture was right and stays`); continue; }
      ok(R.a && R.z, `${name}: a fraction picture on the first and the last step`); if (!R.a || !R.z) continue;
      ok(R.z.cls.includes('ps-frac-' + scene), `${name}: its kind is ${scene} (${R.z.cls})`);
      if (pieces) ok(R.a.r === pieces && R.z.r === pieces, `${name}: ${pieces} pieces (${R.a.r}, ${R.z.r})`);
      last.forEach(t => ok(R.z.t.includes(t), `${name}: the last picture says "${t}" (${R.z.t})`));
      if (not) ok(!R.a.t.includes(not), `${name}: the first picture does not say "${not}" yet (${R.a.t})`);
      if (scene === 'times') ok(R.a.d.length === R.a.n && R.a.d.every((d, i, A) => !i || d > A[i - 1]), `${name}: the pieces go on one group after the other (${R.a.d})`);
    }
    await ctx.close(); }));
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
