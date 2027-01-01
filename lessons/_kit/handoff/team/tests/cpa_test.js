// cpa_test: Make it, See it, Write it (L6, lessons/player/cpa.js and the stage hook in probsteps.js).
//   node lessons/_kit/handoff/team/tests/cpa_test.js PORT
// Serve the repo root first: python3 -m http.server PORT
// Checks on G1 Add by making 10 (and K, G4 for the slide layer):
// - chips Make it > See it > Write it in the bar on Learn / I Do / first We Do only; the exit pill on the Exit only
// - the Steps open on Make it step 1; Next runs Make it, See it, then Write it step 1; Back from Write it step 1 goes to
//   the last See it step; a chip opens at its stage; AwsajSteps.go(k) lands on Write it
// - a later You Do: See it first, the "Make it if you need to" line opens the Make it steps
// - no page errors
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = +(process.argv[2] || 8977);
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(() => { window.AWSAJ_ASK_OFF = window.AWSAJ_STEPS_LONG = true; });   // one click a step here; the ask first clicks: ask_first_test.js; the shorter Steps: short_steps_test.js
  const st = () => p.evaluate(() => window.AwsajSteps.state());
  const qOn = i => p.evaluate(i => { const S = window.AwsajSteps, sec = window.AwsajPlayer.slides[i]; const f = S.list().find(x => sec.contains(S._item(x.q).el)); return f && f.q; }, i);
  for (const slug of ['k-number-bonds-to-10', 'g4-round-to-the-nearest-10-100-or-1000', 'g1-add-by-making-10']) {
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`); await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.list().length && window.AwsajCPA, null, { timeout: 15000 }); await wait(800);
    const r = await p.evaluate(() => { const S = window.AwsajPlayer.slides, fw = S.findIndex(s => s.dataset.sec === 'We Do');
      return S.map((s, i) => ({ sec: s.dataset.sec, chips: !!s.querySelector('.cpa-chips'), pill: !!s.querySelector('.cpa-pill'), first: i === fw })); });
    ok(r.every(x => !x.chips || ['Learn', 'I Do'].includes(x.sec) || x.first), `${slug}: chips only on Learn, I Do and the first We Do`);
    ok(r.filter(x => x.chips).length >= 2, `${slug}: chips on the teacher-led slides (${r.filter(x => x.chips).length})`);
    ok(r.every(x => x.pill === (x.sec === 'Exit')), `${slug}: the pill only on the Exit`);
  }
  // full flow on We Do 1 (slide 10)
  await p.evaluate(() => window.AwsajPlayer.nav.go(9)); await wait(800);
  const q = await qOn(9), pre = await p.evaluate(q => { const it = window.AwsajSteps._item(q); return window.AwsajCPA.pre(it.el); }, q);
  const nM = pre.lines.filter(x => x.stage === 'make').length, nS = pre.lines.filter(x => x.stage === 'see').length;
  ok(nM > 0 && nS > 0 && !pre.fold.length, `We Do 1: Make it and See it steps (${nM} + ${nS})`);
  await p.evaluate(q => window.AwsajSteps.open(q), q); await wait(1200);
  let s = await st();
  ok(s.stage === 'make' && s.pre === 1, `opens on Make it step 1 (${s.stage} ${s.pre})`);
  ok(await p.$eval('.ps-big .cpa-tag', e => e.textContent).catch(() => '') === 'MAKE IThands-on', 'the Make it tag on the step');
  await p.evaluate(() => window.AwsajSteps.next()); await wait(400);
  const set = await p.evaluate(() => { const S = window.AwsajSteps; const it = document.querySelector('.ps-layer'); return !!it; });
  ok(set, 'the Steps stay open on Make it step 2');
  for (let i = 1; i < nM + nS; i++) { if (i > 1) await p.evaluate(() => window.AwsajSteps.next()); await wait(250); }
  s = await st(); ok(s.stage === 'see' && s.pre === nM + nS, `Next runs Make it, then See it (${s.stage} ${s.pre})`);
  await p.evaluate(() => window.AwsajSteps.next()); await wait(600);
  s = await st(); ok(s.stage === 'write' && s.step === 1 && s.preTotal === nM + nS, `then Write it step 1 (${s.stage} ${s.step})`);
  ok((await p.$eval('.ps-prog', e => e.textContent).catch(() => '')).includes(`Step ${nM + nS + 1} of ${nM + nS + s.total + 1}`), 'the count runs on from Make it and See it (and counts Know it)');
  for (let i = 1; i < s.total; i++) { await p.evaluate(() => window.AwsajSteps.next()); await wait(200); }
  await p.evaluate(() => window.AwsajSteps.next()); await wait(400);
  const kn = await st(); ok(kn.stage === 'know' && kn.view === 'step', `after the last Write it step: Know it (${kn.stage})`);
  ok(await p.$eval('.ps-head .cpa-know.cpa-now', e => !!e).catch(() => false), 'the Know it chip is marked');
  ok(await p.$eval('.ps-big .cpa-t-know', e => !!e).catch(() => false), 'the step is tagged KNOW IT');
  await p.evaluate(() => window.AwsajSteps.next()); await wait(400); ok((await st()).view === 'all', 'Next after Know it: all the steps');
  await p.evaluate(() => window.AwsajSteps.back()); await wait(300); ok((await st()).stage === 'know', 'Back from all the steps: Know it');
  await p.evaluate(() => window.AwsajSteps.back()); await wait(300); s = await st(); ok(s.stage === 'write' && s.step === s.total, 'Back from Know it: the last Write it step');
  for (let i = 1; i < s.total; i++) { await p.evaluate(() => window.AwsajSteps.back()); await wait(150); }
  s = await st();
  await p.evaluate(() => window.AwsajSteps.back()); await wait(400);
  s = await st(); ok(s.stage === 'see' && s.pre === nM + nS, `Back from Write it step 1 goes to the last See it step (${s.stage} ${s.pre})`);
  await p.evaluate(() => window.AwsajSteps.go(2)); await wait(500);
  s = await st(); ok(s.stage === 'write' && s.step === 2, `go(2) lands on Write it step 2 (${s.stage} ${s.step})`);
  await p.evaluate(() => window.AwsajSteps.startOver()); await wait(400);
  s = await st(); ok(s.stage === 'make' && s.pre === 1, `Start over goes back to Make it step 1 (${s.stage} ${s.pre})`);
  await p.evaluate(() => window.AwsajSteps.close()); await wait(400);
  for (const [k, want] of [['see', 'see'], ['write', 'write'], ['make', 'make']]) {
    await p.evaluate(k => window.AwsajPlayer.slides[9].querySelector('.cpa-' + k).click(), k); await wait(1200);
    s = await st(); ok(s.open && s.stage === want, `the ${k} chip opens at ${want} (${s.stage})`);
    await p.evaluate(() => window.AwsajSteps.close()); await wait(300);
  }
  // later You Do (slide 13): See it first, the fold line opens Make it
  await p.evaluate(() => window.AwsajPlayer.nav.go(12)); await wait(800);
  const q2 = await qOn(12); await p.evaluate(q => window.AwsajSteps.open(q), q2); await wait(1200);
  s = await st(); ok(s.stage === 'see', `a later You Do opens on See it (${s.stage})`);
  ok(await p.$('.cpa-fold') !== null, 'the "Make it if you need to" line is there');
  await p.click('.cpa-fold'); await wait(400);
  s = await st(); ok(s.stage === 'make' && s.pre === 1 && !(await p.$('.cpa-fold')), `the line opens the Make it steps (${s.stage} ${s.pre})`);
  await p.evaluate(() => window.AwsajSteps.close());
  ok(!errs.length, `no page errors (${errs.join(' | ')})`);
  console.log(`cpa_test: ${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})();
