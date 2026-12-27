/* slide_echo_test: the slides and the Class echo say the right thing (second audit #6, #7, #9, #39, 27 Dec)
     node lessons/_kit/handoff/team/tests/slide_echo_test.js PORT          (serve the repo root first)
   - every decimal point box on Warm-up, Check and You Do answers is filled after Show answer
   - the "what do I already know?" boxes hold the right numbers (12 lessons where they were wrong)
   - the Class echo shows < and >, never &lt; code
   - the Steps window's Class echo is the Guide's, and it finishes with the whole sum */
require('./teacher_view.js');
const { chromium } = require('playwright'), PORT = process.argv[2] || 8123;
let pass = 0, fail = 0; const ok = (c, m) => { c ? pass++ : (fail++, console.log('FAIL', m)); };
const CHECK = { 'g2-equivalent-fractions-on-a-number-line': '2/4 2/4 1 1', 'g3-add-fractions-and-mixed-numbers': '3 2 5 4 1 2', 'g3-add-two-or-more-fractions': '3 4 3 4', 'g3-count-beyond-1': '3 3/5 1 1',
  'g3-subtract-from-mixed-numbers': '3 2/6 8 8', 'g4-decimal-sequences': '70 70', 'g4-equivalent-fractions-and-decimals': '50 4', 'g4-equivalent-fractions-decimals-and-percentages': '20', 'g4-subtract-fractions': '6 6', 'g4-thousandths-as-fractions': '10' };
const POINTS = ['g3-tenths-as-decimals', 'g4-decimal-sequences', 'g4-order-and-compare-decimals-same-number-of-decimal-places', 'g5-add-and-subtract-decimals'];
const SIGNS = ['g3-compare-decimals', 'k-compare-any-two-numbers', 'g4-compare-and-order-numbers-to-100000'];
const ECHO = [['g1-add-by-making-10', 'wedo-0', '7 + 6 = 13.'], ['g3-compare-decimals', 'wedo-0', '0.3'], ['g4-multiply-a-3-digit-number-by-a-2-digit-number', 'wedo-0', '214 × 32 = 6,848.'], ['g2-tell-the-time-to-5-minutes', 'warm-3', '60 − 24 = 36.']];
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1366, height: 768 } });
  await p.route(/googleapis|drive\.google|fonts\.g|youtube/, r => r.abort());
  const open = async s => { await p.goto(`http://localhost:${PORT}/lessons/${s}/?layout=aplus&bar=simple&stems=auto`); await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic && window.AwsajSteps && window.AwsajStems, null, { timeout: 30000 }); await p.waitForTimeout(600); };
  const go = async n => { await p.evaluate(n => AwsajPlayer.nav.go(n), n); await p.waitForTimeout(250); };
  for (const [s, want] of Object.entries(CHECK)) { await open(s); const n = await p.evaluate(() => AwsajPlayer.slides.findIndex(x => x.dataset.sec === 'Check')); await go(n);
    const got = await p.evaluate(n => [...AwsajPlayer.slides[n].querySelectorAll('.ccell')].flatMap(c => { const t = c.querySelector('.aval'), R = AwsajMagic.solve(c, '', false); return [...R.boxes, ...R.cells].map(x => x.getAttribute('data-an') || ''); }).filter(Boolean).join(' '), n);
    await p.evaluate(() => AwsajPlayer.answer.toggle()); await p.waitForTimeout(300);
    const shown = await p.evaluate(n => [...AwsajPlayer.slides[n].querySelectorAll('.sbox[data-an], [data-cell="1"][data-an]')].filter(x => x.getAttribute('data-mg-rev') !== '1').length, n);
    const w = want.split(' '); ok(got.split(' ').every(v => w.includes(v)) && got, `${s} Check boxes: ${got}`); ok(shown === 0, `${s}: ${shown} Check boxes stay empty`); }
  for (const s of POINTS) { await open(s); const L = await p.evaluate(() => AwsajPlayer.slides.map((x, i) => x.querySelector('.jbox > .jp') && /answers/i.test((x.querySelector('.bar') || {}).textContent || '') ? i : -1).filter(i => i >= 0));
    for (const n of L) { await go(n); await p.evaluate(() => AwsajPlayer.answer.toggle()); await p.waitForTimeout(400);
      const e = await p.evaluate(n => [...AwsajPlayer.slides[n].querySelectorAll('.jbox > .jp.ans')].filter(x => x.getClientRects().length && !/198, 40, 40/.test(getComputedStyle(x, '::after').backgroundColor)).length, n); ok(e === 0, `${s} slide ${n + 1}: ${e} decimal points stay empty`); } }
  for (const s of SIGNS) { await open(s); const N = await p.evaluate(() => AwsajPlayer.slides.length), bad = []; let seen = 0;
    for (let n = 6; n < Math.min(N, 26); n++) { await go(n); const t = await p.evaluate(() => [...document.querySelectorAll('.g3echo, .g3m-echo')].map(e => e.textContent).join(' ')); if (/&(lt|gt|amp);/.test(t)) bad.push(n + 1); if (/[<>]/.test(t)) seen++; }
    ok(!bad.length, `${s}: code in the Class echo on slides ${bad}`); ok(seen, `${s}: no < or > seen in the Class echo`); }
  for (const [s, q, end] of ECHO) { await open(s);
    const r = await p.evaluate(q => { const d = document.createElement('div'); d.innerHTML = LESSON.guideProblems[q].html; const h = [...d.querySelectorAll('h4')].find(x => /^ELL/.test(x.textContent)), g = AwsajStems.sayOf(h.nextElementSibling.textContent).replace(/[*[\]]/g, '').replace(/\s+[/|]\s+/g, ' ');
      const o = AwsajCPA.sayOf({ it: { q }, data: { src: {} } }); return { g, s: o.say.join(' '), h: o.html.join('') }; }, q);
    ok(r.g === r.s, `${s} ${q}: Steps says "${r.s}", the Guide says "${r.g}"`); ok(r.s.includes(end), `${s} ${q}: "${r.s}" has no "${end}"`); ok(!/&amp;/.test(r.h), `${s} ${q}: code in the Steps echo`); }
  await b.close(); console.log(`slide_echo_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
