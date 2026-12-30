// short_steps_test: the shorter Steps (Tim, 25 Dec, look B; shortLook in lessons/player/probsteps.js).
//   node lessons/_kit/handoff/team/tests/short_steps_test.js PORT
// Serve the repo root first: python3 -m http.server PORT
// Checks problems of 10 of the types, and one problem of another type:
// - a card for each step, the earlier cards stay on screen, one large picture, no See it step
// - the question first, then the answer; Back, a tap on an earlier card, Start over; Done closes
// - "More steps" opens the long version with every See it and Make it step
// - every card in view, and the Guide panel is not covered
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = +(process.argv[2] || 8977);
let pass = 0, fail = 0; const none = [];
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const CASES = [['g2-tell-the-time-to-the-minute', 'wedo-0', 7], ['g2-interpret-pictograms', 'wedo-1', 8], ['g1-solve-one-step-word-problems-within-20-using-bar-models', 'wedo-0', 8], ['g4-divide-by-10-100-and-1000', 'ido-1', 8],
  ['g2-add-and-subtract-100s', 'ido-0', 9], ['g1-subtract-two-2-digit-numbers-not-across-a-10', 'youdo-4', 10], ['g2-subtract-1s-across-a-10', 'ido-1', 9], ['g2-add-up-to-four-two-digit-numbers', 'ido-1', 10], ['g1-use-a-place-value-chart', 'ido-0', 7], ['g3-compare-numbers-to-10000', 'ido-0', 7],
  ['g1-the-5-and-10-times-tables', 'ido-0', 10], ['g2-reasoning-about-multiplication', 'ido-1', 10], ['g2-add-money-us-dollars-cents', 'ido-1', 10], ['g2-multiples-of-5-and-10', 'ido-1', 10],
  ['g2-equivalent-fractions-as-bar-models', 'ido-1', 10], ['g1-measure-in-litres', 'ido-0', 10], ['g2-what-is-perimeter', 'ido-1', 10], ['g3-describe-position-using-coordinates', 'ido-0', 10], ['k-add-equal-groups', 'ido-0', 10], ['g5-consolidation-of-arithmetic', 'ido-1', 11], ['pk-composition', 'warm-2', 8]];
(async () => {
  const b = await chromium.launch();
  const page = async L => { const c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' }), p = await c.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajSteps && AwsajSteps.ready && window.AwsajCPATypes, null, { timeout: 60000 }); await wait(800); return p; };
  const look = p => p.evaluate(() => { const B = document.querySelector('.ps-short'), s = AwsajSteps.state(); if (!B) return { open: s.open }; const L = B.querySelector('.ps-cards'), g = document.querySelector('#guideBody');
    return { open: true, at: s.short.at, of: s.short.of, ask: !!s.ask, stage: s.stage, cards: L.querySelectorAll('.ps-card').length, now: (L.querySelector('.ps-cnow') || {}).textContent || '', over: L.scrollHeight - L.clientHeight, top: !!B.querySelector('.ps-qh:not([hidden])'), nowIn: (n => { if (!n) return true; const r = n.getBoundingClientRect(), l = L.getBoundingClientRect(); return r.top >= l.top - 2 && r.bottom <= l.bottom + 2; })(L.querySelector('.ps-cnow')), pic: !!B.querySelector('.ps-parts svg'), know: !B.querySelector('.ps-know').hidden && !B.querySelector('.ps-whyonly'),   // the Why alone sits under the last step card
       guide: !g || B.getBoundingClientRect().right <= g.getBoundingClientRect().left + 4 }; });
  const Q = CASES.slice(); await Promise.all([1, 2, 3, 4].map(async () => { while (Q.length) { const [L, q, max] = Q.shift();
    const p = await page(L); await p.evaluate(q => AwsajSteps.open(q), q); await wait(500);
    { const got = []; for (let i = 0; i < 6; i++) { await p.keyboard.press('Tab'); got.push(await p.evaluate(() => { const a = document.activeElement; return a.closest('.ps-short') ? a.className : 'outside'; })); }
      ok(!/^outside/.test(got[0]) && ['ps-next', 'ps-x', 'pfb2'].every(c => got.some(g => g.includes(c))), `${L}: Tab reaches Next step, Close and Feedback (${got})`); }
    let s = await look(p), n = 0, prev = 0; ok(s.open && s.at === 1, `${L}: opens on card 1`);
    while (s.open && n < 20) {
      ok(s.stage !== 'see', `${L} ${s.at}: no See it step`); ok(s.over <= (s.know ? 135 : s.top ? 75 : 1), `${L} ${s.at}: every card in view, at the end (or with the problem's picture at the top) only the first one or two scroll up (${s.over})`); ok(s.nowIn, `${L} ${s.at}: this step's card is whole`); ok(s.pic, `${L} ${s.at}: a picture`); ok(s.guide, `${L} ${s.at}: the Guide is not covered`);
      ok(s.know ? s.cards === s.of - 1 : s.cards === s.at, `${L} ${s.at}: the earlier cards stay (${s.cards} of ${s.at})`); if (s.ask) ok(/\?/.test(s.now), `${L} ${s.at}: the question first`);
      { const f = await p.evaluate(() => Math.min(...[...document.querySelectorAll('.ps-short .ps-card *, .ps-short .ps-know *, .ps-short .ps-stepnav *')].filter(e => e.getClientRects().length && !e.closest('svg, .ps-big') && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(e => parseFloat(getComputedStyle(e).fontSize)))); ok(f >= 13.9, `${L} ${s.at}: no words under 14 px (${f})`); }
      { const h = await p.evaluate(() => Math.max(...[...document.querySelectorAll('.ps-short .ps-stepnav button')].map(e => e.getBoundingClientRect().height))); ok(h <= 70, `${L} ${s.at}: no button higher than 70 px (${Math.round(h)})`); }
      ok(s.at >= prev, `${L}: forward`); prev = s.at; await p.evaluate(() => AwsajSteps.next()); n++; await wait(200); s = await look(p);
    }
    ok(!s.open && n <= max, `${L}: Done closes after ${n} clicks (at most ${max})`);
    await p.evaluate(q => AwsajSteps.open(q), q); await wait(300); for (let i = 0; i < 3; i++) await p.evaluate(() => AwsajSteps.next()); await wait(200);
    const at = (await look(p)).at; await p.evaluate(() => AwsajSteps.back()); await wait(200); ok((await look(p)).at === at - 1, `${L}: Back goes one card back`);
    await p.click('.ps-short .ps-card[data-at="0"]'); await wait(200); ok((await look(p)).at === 1, `${L}: a tap on card 1`);
    await p.evaluate(() => AwsajSteps.next()); await p.evaluate(() => AwsajSteps.startOver()); await wait(200); ok((await look(p)).at === 1, `${L}: Start over`);
    if (await p.evaluate(() => !document.querySelector('.ps-short .ps-more').hidden)) {
    await p.click('.ps-short .ps-more'); await wait(900); const lg = await p.evaluate(() => { const s = AwsajSteps.state(); return { open: s.open, short: s.short, pre: s.preTotal }; }); ok(lg.open && !lg.short && lg.pre > 1, `${L}: More steps opens the long version`); } else none.push(L);   // no extra steps to show, so no link (probsteps.js)
    ok(!p.errs.length, `${L}: no page errors ${p.errs[0] || ''}`); await p.context().close();
  } }));
  const p = await page('g1-add-by-making-10');
  ok(await p.evaluate(() => AwsajSteps.list().every(x => AwsajSteps._short(x.q))), 'every problem type has the shorter Steps');
  await p.evaluate(() => { window.AWSAJ_STEPS_LONG = true; AwsajSteps.open('ido-0'); }); await wait(400); ok(await p.evaluate(() => AwsajSteps.state().open && !AwsajSteps.state().short), 'the switch gives the long Steps');
  ok(none.length <= 3, `More steps is there on most problems (not on ${none.join(', ')})`);
  await b.close(); console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
