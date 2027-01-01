// M14 "Rounding Steps teach the rule" (Tim, 8 Dec; mockup D in handoff/mockups/rounding/D3.png, D4.png; lessons/player/probsteps.js
// roundModel / drawRound / decideHTML). On a G3 round to 10, a G4 round to 1,000, a G5 decimal, one number to three places,
// a paper question and an assessment key:
// - full screen Steps, the goal line "We find: ...", one step per Next, earlier steps grey, the Why pill on the last step;
// - the number big, its place circled, the neighbor underlined; the rule card in Tim's words ("5 or more, up the score" /
//   "4 or less, let it rest"; Tim, 22 Dec, as in the Rounding tool); the Rounding mountain (the ball on the neighbor
//   from the decide step); the place value chart from the roll up step; every digit after it 0 only on the last step;
// - "You decide": Rest and Up buttons (46 px or more), Yes for the right one, Look again for the other, Start over clears it;
// - the answer box empty until the step that finds it, then the problem's own answer; the number line's answer (green)
//   only on the last step;
// - nothing outside the Steps view at 1366 x 768; house words (no em dash, no "test").
// The five lesson problems this test used to run on the mountain (G3 73 and 27 to 10, G4 4,630 to 1,000, G4 2,755 to 10, 100
// and 1,000, G5 5.47 to a tenth) now have Write it entries (18 Dec): they are checked as WRITE cases below (the rounding
// model with the entry's own steps, the number line alone, no mountain and no rhyme, the So line last, the answer and Why).
//   node lessons/_kit/handoff/team/tests/rounding_steps_test.js PORT
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const WORDS = /—|–|\btests?\b|regroup/i;
// the Rounding mountain run: papers and assessment keys (no Write it data there)
const CASES = [
  { tag: 'G3 paper (homework)', url: 'lessons/paper/?src=lessons/papers/g3-round-to-the-nearest-10/homework-core.json', n: '272', ans: ['270'], M: 5, up: false, place: 'tens', nobox: true },
  { tag: 'G3 paper that rounds up', url: 'lessons/paper/?src=lessons/papers/g3-round-to-the-nearest-100/homework-support.json', n: '246', ans: ['250'], M: 5, up: true, place: 'tens', nobox: true },
  { tag: 'G5 assessment key', url: 'lessons/paper/?pdf=lessons/tests/g5-decimals/priority-pre-key.pdf', n: '3.3', ans: ['3'], M: 5, up: false, place: 'ones', nobox: true }
];
const VIEW = () => { const b = document.querySelector('.ps-layer'); if (!b) return null; const r = b.getBoundingClientRect(), sv = b.querySelector('.ps-parts svg');
  const t = e => e ? e.textContent.replace(/\s+/g, ' ').trim() : '';
  const out = [];
  b.querySelectorAll('.ps-parts svg, .ps-note, .ps-q, .ps-head button, .ps-decide button').forEach(e => { const q = e.getBoundingClientRect(); if (q.width && (q.left < r.left - 2 || q.right > r.right + 2 || q.bottom > r.bottom + 2)) out.push(e.tagName + '.' + String(e.className.baseVal != null ? e.className.baseVal : e.className)); });
  return { side: b.classList.contains('ps-side'), popup: !!b.closest('#pspop'), goal: t(b.querySelector('.ps-goal')), now: t(b.querySelector('.ps-note.ps-now')), was: b.querySelectorAll('.ps-note.ps-was').length,
    boxes: [...b.querySelectorAll('.ps-q .ps-abox')].map(e => e.classList.contains('ps-filled') ? [...e.querySelectorAll('.kd, .ps-sep.on, .js:not(.ps-sep)')].map(x => x.classList.contains('kd') ? x.textContent.trim() : x.classList.contains('jp') ? '.' : x.dataset.c || ',').join('') : ''),
    circle: !!b.querySelector('.rd-circle'), under: !!b.querySelector('.rd-under'), ball: !!b.querySelector('.rd-ball'), zero: b.querySelectorAll('.rd-zero').length, ans: b.querySelectorAll('.rd-ans').length,
    chart: !!b.querySelector('.rd-chart'), rule: /5 or more, up the score/.test(t(sv)) && /4 or less, let it rest/.test(t(sv)), rhyme: /Raise the score/i.test(b.textContent), mountain: /Rounding mountain/.test(t(sv)), line: !!b.querySelector('.ps-round-line'),
    why: t(b.querySelector('.ps-why')), dec: [...b.querySelectorAll('.ps-decide button')].map(x => { const q = x.getBoundingClientRect(); return { v: x.dataset.v, w: q.width, h: q.height }; }),
    fb: t(b.querySelector('.ps-dfb')), over: out, inWin: r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, words: b.textContent }; };

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */;
  for (const c of CASES) {
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/${c.url}${c.url.includes('?') ? '&' : '?'}layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 45000 }); await wait(300);
    // papers are rebuilt from time to time, so the question is found by its words, not by its number
    c.q = await p.evaluate(n => { const e = [...document.querySelectorAll('[data-q]')].find(x => x.textContent.replace(/\s+/g, ' ').includes('Round ' + n + ' to ') && window.AwsajSteps.has(x.dataset.q)); return e ? e.dataset.q : ''; }, c.n);
    const has = await p.evaluate(q => window.AwsajSteps.has(q), c.q);
    ok(has, `${c.tag}: ${c.q} has Steps`); if (!has) { await p.close(); continue; }
    await p.evaluate(q => window.AwsajSteps.open(q), c.q); await wait(700);
    const s0 = await p.evaluate(() => window.AwsajSteps.state());
    ok(s0.visual === 'round' && s0.total === c.M, `${c.tag}: the rounding model, ${c.M} steps (${s0.visual}, ${s0.total})`);
    ok(s0.mode === 'popup', `${c.tag}: full screen (${s0.mode})`);
    const finals = c.ans.map((_, j) => j === 0 ? 4 : 4 + 3 * j);
    let v;
    for (let k = 0; k < c.M; k++) {
      if (k) { await p.evaluate(() => window.AwsajSteps.next()); await wait(250); }
      v = await p.evaluate(VIEW);
      const last = k === c.M - 1, done = finals.filter(f => f <= k).length;
      ok(v.inWin && !v.over.length, `${c.tag} step ${k + 1}: nothing outside the Steps view (${v.over.join(', ')})`);
      if (!c.nobox) ok(v.boxes.filter(Boolean).length === done, `${c.tag} step ${k + 1}: ${done} answer boxes filled (${JSON.stringify(v.boxes)})`);
      ok(v.was === k, `${c.tag} step ${k + 1}: earlier steps grey (${v.was})`);
      ok(v.circle && v.rule && !v.rhyme && v.mountain, `${c.tag} step ${k + 1}: the circled place, the rule card, the Rounding mountain`);
      ok(!WORDS.test(v.words), `${c.tag} step ${k + 1}: house words`);
      if (!last && !finals.includes(k)) ok(!v.why && !v.ans && (finals.includes(k) || !v.zero), `${c.tag} step ${k + 1}: no answer yet (why ${!!v.why}, line ${v.ans}, zeros ${v.zero})`);
      if (k === 0) { ok(new RegExp('^We find: ' + c.n.replace(/[.,]/g, '\\$&') + ' to the nearest').test(v.goal), `${c.tag}: the goal line (${v.goal})`);
        ok(new RegExp(`Circle the ${c.place} digit`).test(v.now), `${c.tag} step 1: circle the ${c.place} digit (${v.now})`); ok(!v.under && !v.ball && !v.chart, `${c.tag} step 1: only the circle so far`); }
      if (k === 1) { ok(/Underline its neighbor/.test(v.now) && v.under && !v.ball, `${c.tag} step 2: the neighbor underlined (${v.now})`); }
      if (k === 2) {
        ok(/^3\s*You decide: look at \d\. Let it rest, or up the score\?/.test(v.now) && v.ball && !v.chart, `${c.tag} step 3: You decide, the ball on the mountain, no chart yet (${v.now})`);
        ok(v.dec.length === 2 && v.dec.every(d => d.w >= 46 && d.h >= 46), `${c.tag} step 3: Rest and Up buttons, 46 px or more (${JSON.stringify(v.dec)})`);
        const wrong = c.up ? 'rest' : 'up', right = c.up ? 'up' : 'rest';
        await p.click(`.ps-decide button[data-v="${wrong}"]`); await wait(150); v = await p.evaluate(VIEW);
        ok(/^Look again/.test(v.fb) && !/rhyme/i.test(v.fb), `${c.tag} step 3: ${wrong} gets "Look again", no rhyme (${v.fb})`);
        await p.click(`.ps-decide button[data-v="${right}"]`); await wait(150); v = await p.evaluate(VIEW);
        ok(/^Yes!/.test(v.fb) && (await p.evaluate(() => window.AwsajSteps.state().step)) === 3, `${c.tag} step 3: ${right} gets "Yes!", the step stays (${v.fb})`);
        ok(v.boxes.every(x => !x), `${c.tag} step 3: deciding shows no answer`);
      }
      if (k === 3 && c.M === 5) { ok(new RegExp(c.up ? 'is 5 or more\\. Up the score!.*rolls up' : 'is 4 or less\\. Let it rest\\..*rests').test(v.now) && v.chart && !v.zero, `${c.tag} step 4: ${c.up ? 'rolls up' : 'rests'}, the chart, the digits after it not 0 yet (${v.now})`); }
      if (last) {
        if (!c.nobox) ok(JSON.stringify(v.boxes) === JSON.stringify(c.ans), `${c.tag} last step: the answer ${c.ans.join(', ')} (${JSON.stringify(v.boxes)})`);
        ok(v.ans === 1 && v.zero >= 1 && /^Why\?/.test(v.why), `${c.tag} last step: the number line answer, digits after it 0, the Why pill (${v.ans}, ${v.zero}, ${v.why})`);
        ok(new RegExp(c.ans[c.ans.length - 1].replace(/[.,]/g, '\\$&')).test(v.now), `${c.tag} last step: says the answer (${v.now})`);
      }
    }
    // Start over: step 1, the choice cleared
    await p.evaluate(() => window.AwsajSteps.startOver()); await wait(200);
    await p.evaluate(() => { window.AwsajSteps.next(); window.AwsajSteps.next(); }); await wait(250);
    v = await p.evaluate(VIEW);
    ok(!v.fb && v.dec.length === 2, `${c.tag}: Start over clears the choice`);
    await p.evaluate(() => window.AwsajSteps.close()); await wait(150);
    ok(!errs.length, `${c.tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await p.close();
  }
  // the five lesson problems with Write it entries: the entry's own steps on the number line, no mountain, no rhyme
  const WRITE = [
    { tag: 'G3 73 to 10 (Write it)', url: 'lessons/g3-round-to-the-nearest-10/index.html', q: 'ido-0', ans: ['70'], M: 6 },
    { tag: 'G3 27 to 10 (Write it)', url: 'lessons/g3-round-to-the-nearest-10/index.html', q: 'youdo-0', ans: ['30'], M: 6 },
    { tag: 'G4 4,630 to 1,000 (Write it)', url: 'lessons/g4-round-to-the-nearest-10-100-or-1000/index.html', q: 'youdo-2', ans: ['5,000'], M: 6 },
    { tag: 'G4 2,755 to 10, 100, 1,000 (Write it)', url: 'lessons/g4-round-to-the-nearest-10-100-or-1000/index.html', q: 'ido-1', ans: ['2,760', '2,800', '3,000'], M: 8 },
    { tag: 'G5 5.47 to a tenth (Write it)', url: 'lessons/g5-round-decimals/index.html', q: 'ido-1', ans: ['5.5'], M: 6 }];
  for (const c of WRITE) {
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/${c.url}?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 45000 }); await wait(300);
    const has = await p.evaluate(q => window.AwsajSteps.has(q), c.q);
    ok(has, `${c.tag}: ${c.q} has Steps`); if (!has) { await p.close(); continue; }
    await p.evaluate(q => window.AwsajSteps.open(q), c.q); await wait(700);
    const s0 = await p.evaluate(() => window.AwsajSteps.state());
    ok(s0.visual === 'round' && s0.total === c.M, `${c.tag}: the rounding model with the entry's ${c.M} steps (${s0.visual}, ${s0.total})`);
    let v;
    for (let k = 0; k < c.M; k++) {
      if (k) { await p.evaluate(() => window.AwsajSteps.next()); await wait(250); }
      v = await p.evaluate(VIEW);
      const last = k === c.M - 1;
      ok(v.inWin && !v.over.length, `${c.tag} step ${k + 1}: nothing outside the Steps view (${v.over.join(', ')})`);
      ok(v.was === k, `${c.tag} step ${k + 1}: earlier steps grey (${v.was})`);
      ok(v.line && !v.mountain && !v.rhyme && !v.dec.length, `${c.tag} step ${k + 1}: the number line alone, no mountain, no rhyme, no Rest or Up`);
      ok(!WORDS.test(v.words), `${c.tag} step ${k + 1}: house words`);
      ok(last === /^\d+\s*So\b/.test(v.now), `${c.tag} step ${k + 1}: only the last step starts with So (${v.now})`);
      if (k === 0) ok(v.boxes.every(x => !x) && !v.why, `${c.tag} step 1: no answer yet`);
      if (last) {
        if (v.boxes.length) ok(JSON.stringify(v.boxes) === JSON.stringify(c.ans), `${c.tag} last step: the answer ${c.ans.join(', ')} (${JSON.stringify(v.boxes)})`);
        ok(c.ans.every(a => v.now.includes(a)), `${c.tag} last step: says the answer (${v.now})`);
        ok(v.ans >= 1 && /^Why\?/.test(v.why), `${c.tag} last step: the green jump to the answer, the Why pill (${v.ans}, ${v.why})`);
      }
    }
    await p.evaluate(() => window.AwsajSteps.close()); await wait(150);
    ok(!errs.length, `${c.tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await p.close();
  }
  // the assessment's student view: no answer, so no rounding Steps
  { const p = await ctx.newPage();
    await p.goto(`http://localhost:${PORT}/lessons/paper/?pdf=lessons/tests/g4-place-value/standard-pre.pdf&layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 45000 });
    ok(!(await p.evaluate(() => window.AwsajSteps.has('q-6'))), 'assessment student view: no Steps that give the answer'); await p.close(); }
  await b.close();
  console.log(`rounding_steps: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
