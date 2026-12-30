// Steps from the lesson guide fit the problem they play on (lessons/player/probsteps.js, guideSteps / guideMisfit):
// - a guide note often covers two problems ("1. Ones first: ... 2. Tens: ... 3. Read the answers: 30 and 45.") while the
//   Steps draw one of them (90 − 60 = 30): its steps are not used there (a teacher must never see another problem's answer);
// - every Steps run from a guide paragraph, on its last step, names only numbers the run shows: the problem it draws, the card's words;
// - the guide reader finds a step number after a sentence ("= 5. 2. Tens"), never an answer ("= 3. 3. Write 37."): no step starts
//   with a list number ("3. Write 37."); the older reading (kept, as on main, where the new one does not fit) is only noted;
// - the whole answer: on a card with no answer boxes, every number of the answer key is in the last step (Tim, 10 Dec:
//   g5-form-ordered-pairs-from-corresponding-terms You Do 3 ended "Make a pair from each column." with no pairs);
// - fractions stay fractions (Tim, 10 Dec: g4-multiply-a-mixed-number-by-an-integer I Do 3 showed 1¼ as "1 1 4" and 3¾ as
//   "334"): the problem line stacks each fraction of the card, the last step stacks the answer's, the Guide panel reads 3 3/4;
// - the picture fits (Tim, 10 Dec: the area of a shape and groups to count drawn as a tens and ones chart): a guide run never
//   draws the place value chart for a card with its own picture or with no tens and ones in its words, nor plain number
//   chips for a card with its own picture.
//   node lessons/_kit/handoff/team/tests/probsteps_guidefit_test.js PORT [lesson slug ...]
// - the split (Tim, 11 Dec): a source whose answer is not the card's is skipped, and with none left the Steps button goes
//   (g1-add-to-the-next-10 Exit 1: the engine's "70 + −3 = 67"); a picture that does not fit gives steps in words beside the
//   card's own picture (g4-area-of-compound-shapes I Do 1: no number line for an area); the last step shows the whole
//   answer (g3-compare-areas Extra Practice 3: True. True. False.); no step lost (g5-form-expressions You Do 3: 3 steps)
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
// g1-add-and-subtract-10s (the two-problem notes) and lessons whose problems gained guide Steps with the "= 5. 2." reading
const LESSONS = process.argv.length > 3 ? process.argv.slice(3) : ['g1-add-and-subtract-10s', 'g1-add-two-2-digit-numbers-not-across-a-10', 'g2-add-and-subtract-10s', 'g3-add-two-4-digit-numbers-one-exchange', 'g1-subtract-two-2-digit-numbers-not-across-a-10',
  'g4-multiply-a-mixed-number-by-an-integer', 'g3-what-is-area', 'g1-order-objects-and-numbers', 'g5-form-ordered-pairs-from-corresponding-terms',
  'g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10', 'g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern',
  'g1-add-to-the-next-10', 'g2-use-arrays', 'g2-what-is-perimeter', 'g4-percentages-as-fractions',
  'g4-area-of-compound-shapes', 'g3-compare-areas', 'g5-form-expressions', 'g4-equivalent-fractions-and-decimals-hundredths', 'k-1-more-1-less'];
// problems whose guide steps do not fit the card (Tim's check of 10 random gains, 10 Dec), with why
// (problems here that have Write it steps since the L5 passes open from those instead: g2-use-arrays youdo-4, g4-percentages-as-fractions ido-1;
//  g2-what-is-perimeter youdo-5 has a written list since #182, checked for its verdict "Circle No." instead)
const MISFIT = { 'g1-add-to-the-next-10': { 'youdo-0': 'picture' }, 'g2-use-arrays': { 'youdo-4': 'picture' }, 'g2-what-is-perimeter': { 'youdo-5': 'answer' },
  'g4-percentages-as-fractions': { 'ido-1': 'picture' } };

// in the page: the numbers the open run shows (the model it draws, the Steps' own words and drawing, the card's words),
// and the numbers its last step names (its words, not the Why pill)
const LAST = () => {
  const S = window.AwsajSteps, st = S.state(), it = S._item(st.problem), NUM = /\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?/g;
  const nums = s => (String(s || '').match(NUM) || []).map(x => +x.replace(/,/g, ''));
  const seen = [], walk = (o, d) => { if (d > 6 || o == null) return; if (typeof o === 'number') seen.push(o); else if (Array.isArray(o)) o.forEach(x => walk(x, d + 1)); else if (typeof o === 'object' && !(o instanceof Node)) Object.values(o).forEach(x => walk(x, d + 1)); };
  walk(it && it.data && it.data.model, 0);
  const layer = document.querySelector('.ps-layer'), c = layer.cloneNode(true);
  c.querySelectorAll('.ps-note, .ps-notes').forEach(x => x.remove());
  const card = it.el.cloneNode(true); card.querySelectorAll('.answer, .aval, .ps-layer, template, style, script').forEach(x => x.remove());
  // shown: those numbers and the results the run's own steps work out ("6 + 7 = 13"); a digit of one of them, in ones,
  // tens or hundreds ("6 tens", "40"), counts too
  const shown = seen.concat(nums(c.textContent), nums(card.textContent), nums(st.goal), ...st.steps.map(t => [...t.matchAll(/=\s*(\d[\d,]*(?:\.\d+)?)/g)].map(x => +x[1].replace(/,/g, ''))));
  // the card's answer key: an equation of it counts when it works on numbers shown ("Altogether: 215 + 345 = 560" after the
  // run draws 215 + 130 = 345), never the other problem of a card with two ("75 − 30 = 45" on the run for 90 − 60)
  const key = String(it.ans || (it.el.querySelector('.answer') || {}).textContent || '').replace(/[−–]/g, '-').replace(/×/g, '*').replace(/÷/g, '/');
  const eqs = [...key.matchAll(/(\d[\d,]*(?:\.\d+)?)\s*([-+*/])\s*(\d[\d,]*(?:\.\d+)?)\s*=\s*(\d[\d,]*(?:\.\d+)?)/g)].map(x => [x[1], x[3], x[4]].map(v => +v.replace(/,/g, '')));
  for (let more = true; more;) { more = false; for (const [a, b2, r] of eqs) if (!shown.includes(r) && shown.includes(a) && shown.includes(b2)) { shown.push(r); more = true; } }
  const digits = new Set(shown.filter(x => x >= 0).join('').replace(/\D/g, '').split(''));
  const fits = n => shown.some(x => Math.abs(x - n) < 1e-9) || (/^\d0*$/.test(String(n)) && digits.has(String(n)[0]));
  const last = st.steps[st.steps.length - 1] || '';
  // the whole answer: the answer key's numbers (not its notes in brackets) in the last step as shown (its words and the answer
  // written beside them), on a card with no answer boxes
  const frT = e => { if (!e) return ''; const x = e.cloneNode(true); x.querySelectorAll('.sfrac').forEach(f => f.replaceWith(' ' + f.querySelector('.fn').textContent + '/' + f.querySelector('.fd').textContent + ' ')); return x.textContent; };
  const ansT = String(it.ans || frT(it.el.querySelector('.answer'))).replace(/^\s*answer:\s*/i, '');
  const ln = layer.querySelector('.ps-note.ps-last'), lc = ln ? ln.cloneNode(true) : null; if (lc) lc.querySelectorAll('.ps-why, .ps-n').forEach(x => x.remove());
  // a stacked fraction read as n/d ("6 2/3", never "6 23")
  if (lc) lc.querySelectorAll('.ps-fr').forEach(f => { const n = f.querySelector('.ps-fn'), d = f.querySelector('.ps-fd'); f.replaceWith(' ' + (n ? n.textContent : '') + '/' + (d ? d.textContent : '') + ' '); });
  const lastShown = lc ? [...lc.querySelectorAll('.ps-fr')].map(f => f.textContent).join(' ') + ' ' + [...lc.childNodes].map(e => e.textContent).join(' ') + ' ' + [...lc.querySelectorAll('.ps-w > *, .ps-c')].map(e => e.textContent).join(' ') : '';   // its parts apart ("count on 1." then "44", never 1.44)
  const ansRes = ansT.replace(/\([^)]*\)/g, ' ')   // its notes in brackets ("(6 > 5)") are not the answer (S17 fix 4)
    .split(/\s*·\s*/).map(x => /=/.test(x) && !/[<>]/.test(x) ? x.slice(x.lastIndexOf('=') + 1) : x).join(' · ');
  const partial = (it.boxes || []).length ? [] : nums(ansRes).filter(n => !nums(lastShown).some(x => Math.abs(x - n) < 1e-9));
  // fractions: the card's fractions (not the answer key, nor the list of steps to finish) stacked in the problem line; the answer's stacked in the last step
  const cardFr = [...card.querySelectorAll('.sfrac')].filter(f => !f.closest('.ms-ck')).length, qFr = layer.querySelectorAll('.ps-q .ps-fr').length;
  // an answer fraction counts only where the last step names it flattened ("3 3/4" shown as "334"), not where it gives
  // another part of the answer ("30%" for "3/10 = 30%")
  const flat = [...it.el.querySelectorAll('.answer .sfrac')].map(f => f.textContent.replace(/\D/g, '')).filter(x => x.length > 1);
  const ansFr = ln && flat.some(x => ln.textContent.replace(/\s/g, '').includes(x)) ? 1 : 0, lastFr = ln ? ln.querySelectorAll('.ps-fr').length : 0;
  // the picture: the card's own picture and its words
  const pic = [...card.querySelectorAll('.wvis, .pvis, .cvis, .evis, .vis, svg, img')].some(e => !e.closest('.pm, button, .badge, .wtag'));   // its own picture (not a menu icon)
  const pvWords = /\b(tens?|ones|hundreds?|thousands?|place value|digits?|base[ -](?:10|ten)|rods?|flats?)\b/i.test(card.textContent + ' ' + st.steps.join(' '));
  const mk = it.data && it.data.model ? it.data.model.kind : '';
  const picBad = (mk === 'pv' && (pic || !pvWords)) || (mk === 'chips' && pic);
  return { q: st.problem, source: st.source, gnew: S.guideNew().includes(st.problem), last, bad: nums(last).filter(n => !fits(n)), split: st.steps.filter((t, i) => t.startsWith((i + 1) + '. ')),
    partial, ansT, fr: cardFr > qFr ? `${qFr} of ${cardFr} fractions stacked in the problem line` : ansFr && !lastFr ? 'the answer\'s fraction not stacked in the last step' : '', picBad: picBad ? `${mk} for a card ${pic ? 'with its own picture' : 'with no tens and ones'}` : '' };
};

(async () => {
  const b = await chromium.launch();
  for (const slug of LESSONS) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 }); await wait(600);
    const list = await p.evaluate(() => window.AwsajSteps.list().filter(x => x.sources.includes('guide') && !x.sources.includes('engine') && !x.sources.includes('paper')).map(x => x.q));
    const bad = [], part = [], frac = [], pics = [], older = [];
    for (const q of list) {
      const opened = await p.evaluate(q => window.AwsajSteps.open(q), q); await wait(200);
      if (!opened) { bad.push(q + ' (did not open)'); continue; }
      const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
      for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next());
      await wait(450);
      const r = await p.evaluate(LAST);
      if (r.source === 'guide' && r.bad.length) (r.gnew ? bad : older).push(`${q}: "${r.last}" names ${r.bad.join(', ')}`);
      if (r.source === 'guide' && r.split.length) (r.gnew ? bad : older).push(`${q}: a step starts with a list number (${r.split.join(' / ')})`);
      if (r.source === 'guide' && r.gnew && r.partial.length) part.push(`${q}: the last step "${r.last}" misses ${r.partial.join(', ')} of "${r.ansT}"`);
      if (r.fr) frac.push(`${q}: ${r.fr}`);
      if (r.source === 'guide' && r.gnew && r.picBad) pics.push(`${q}: ${r.picBad}`);
      await p.evaluate(() => window.AwsajSteps.close());
    }
    ok(list.length > 0, `${slug}: problems with guide steps (${list.length})`);
    ok(!bad.length, `${slug}: every guide Steps run's last step names only numbers the run shows; no step starts with its own list number (${bad.join(' | ')})`);
    ok(!part.length, `${slug}: every Steps run from a guide paragraph reaches the whole answer (${part.join(' | ')})`);
    ok(!frac.length, `${slug}: fractions stay fractions in the Steps (${frac.join(' | ')})`);
    ok(!pics.length, `${slug}: every Steps run from a guide paragraph draws a picture that fits the card (${pics.join(' | ')})`);
    ok(!errs.length, `${slug}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    if (slug === 'g1-add-and-subtract-10s') {
      const r = await p.evaluate(() => ({ unfit: window.AwsajSteps.unfit(), why: window.AwsajSteps.unfitWhy(), y3: (window.AwsajSteps._item('youdo-3') || {}).guide }));
      // since the add-sub-one-place pass, You Do 1 and 2 have Write it steps for both problems of the card (no guide note is used)
      const wr = await p.evaluate(async () => { const o = {}; for (const q of ['youdo-0', 'youdo-2']) { await window.AwsajSteps.open(q); const st = window.AwsajSteps.state(); o[q] = { src: st.source, last: st.steps[st.steps.length - 1] }; window.AwsajSteps.close(); } return o; });
      const W2 = { 'youdo-0': /\b30\b.*\b45\b/, 'youdo-2': /\b51\b.*\b67\b/ };
      ok(['youdo-0', 'youdo-2'].every(q => r.unfit.includes(q) || (wr[q].src === 'write' && W2[q].test(wr[q].last))), `${slug}: the two-problem notes (You Do 1, 2: "Read the answers: 30 and 45") do not fit their cards, or Write it steps show both answers (${r.unfit.join(', ')} / ${JSON.stringify(wr)})`);
      // its guide's last step "Write both on the grid." names neither answer: the Steps either do not take it, or write both
      // answers beside it (S17 fix 4)
      let last3 = '';
      if (r.y3 && /^Write both on the grid/.test(r.y3[r.y3.length - 1].text) && await p.evaluate(() => window.AwsajSteps.open('youdo-3'))) {
        const M = (await p.evaluate(() => window.AwsajSteps.state())).total; for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next()); await wait(300);
        last3 = await p.evaluate(() => (document.querySelector('.ps-layer .ps-note.ps-last') || {}).textContent || ''); await p.evaluate(() => window.AwsajSteps.close()); }
      // since #182 the note is a written list (no fit check); it passes when the last step still shows both answers
      ok(!r.y3 || !/^Write both on the grid/.test(r.y3[r.y3.length - 1].text) /* another problem there now, its last step names its answer */ || (r.why['youdo-3'] === 'answer' || (/\b60\b/.test(last3) && /\b30\b/.test(last3))) && (!(r.y3 && /^Write both on the grid/.test(r.y3[r.y3.length - 1].text)) || (/\b60\b/.test(last3) && /\b30\b/.test(last3))), `${slug}: You Do 3 (answers 60 and 30; its guide's last step "Write both on the grid." names neither) does not take the guide steps, or shows both answers beside the last step (${r.why['youdo-3']}: ${last3})`);
      // two questions, one answer box ("Find how many now. Find how many are left."): no "So there are 30 now."
      if (await p.evaluate(() => window.AwsajSteps.open('youdo-3'))) { const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
        for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next());
        const st = await p.evaluate(() => window.AwsajSteps.state());
        ok(!st.steps.some(t => /\bSo there are 30 now\b/.test(t)), `${slug} youdo-3: no "So" sentence that answers the wrong question (${st.steps[st.steps.length - 1]})`);
        await p.evaluate(() => window.AwsajSteps.close()); }
      for (const q of ['youdo-0', 'youdo-2']) {
        const opened = await p.evaluate(q => window.AwsajSteps.open(q), q);
        if (opened) { const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
          for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next());
          const st = await p.evaluate(() => window.AwsajSteps.state());
          ok(st.source === 'write' || !st.steps.some(t => /\b(45|67)\b/.test(t)), `${slug} ${q}: no step names the other problem's answer, unless Write it steps cover both problems (${st.source}: ${st.steps.join(' / ')})`);
          await p.evaluate(() => window.AwsajSteps.close()); }
        else ok(true, `${slug} ${q}: no Steps`);
      }
    }
    // Tim's examples (10 Dec)
    const runOf = async q => { if (!await p.evaluate(q => window.AwsajSteps.open(q), q)) return null; const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
      for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next()); await wait(200);
      const r = await p.evaluate(async () => { const st = window.AwsajSteps.state(), g = await window.AwsajSteps.guide(st.problem);
        return { st, q: document.querySelector('.ps-layer .ps-q').textContent, qFr: [...document.querySelectorAll('.ps-layer .ps-q .ps-fr')].map(f => f.textContent), lastFr: [...document.querySelectorAll('.ps-layer .ps-note.ps-last .ps-fr')].map(f => f.textContent), guide: JSON.stringify(g), last: (document.querySelector('.ps-layer .ps-note.ps-last') || {}).textContent || '' }; });
      await p.evaluate(() => window.AwsajSteps.close()); return r; };
    if (slug === 'g4-multiply-a-mixed-number-by-an-integer') { const r = await runOf('ido-2');
      ok(r && r.qFr.includes('14') && r.lastFr.includes('34') && !/334/.test(r.st.steps.join(' ')) && /3 3\/4/.test(r.guide) && !/334/.test(r.guide),
        `${slug} ido-2: 1 1/4 × 3 and 3 3/4 stay fractions in the problem line, the last step and the Guide panel (${r && r.q} / ${r && r.st.steps.slice(-1)} / ${r && r.lastFr})`); }
    if (slug === 'g3-what-is-area' || slug === 'g1-order-objects-and-numbers') { const q = slug === 'g3-what-is-area' ? 'youdo-3' : 'youdo-0', r = await runOf(q);
      ok(!r || r.st.source !== 'guide' || r.st.visual !== 'pv', `${slug} ${q}: no tens and ones chart from the guide steps (${r && r.st.source} ${r && r.st.visual})`); }
    if (slug === 'g5-form-ordered-pairs-from-corresponding-terms') { const r = await runOf('youdo-2');
      ok(!r || r.st.source !== 'guide' || /\(2, 8\)/.test(r.st.steps.join(' ') + ' ' + r.last), `${slug} youdo-2: no guide run that stops before the pairs (${r && r.st.source}: ${r && r.last})`); }
    if (slug === 'g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10') { await runOf('youdo-4');
      const w = await p.evaluate(async () => { const S = window.AwsajSteps; await S.open('youdo-4'); const st = S.state(); S.close(); return { why: S.unfitWhy()['youdo-4'], src: st.source, last: st.steps[st.steps.length - 1] }; });
      ok(w.why === 'picture' || w.why === 'answer' || (w.src === 'write' && /^So circle No\b.*\b27\b/.test(w.last)), `${slug} youdo-4: the guide steps (34 - 4, 30 - 3, last step "Amna is wrong." for the answer "No") are not used with the number line of Amna's 7 - 4; Write it steps end "So circle No. ... 27" (${JSON.stringify(w)})`); }
    if (/^g5-multiply-and-divide-decimals-by-powers-of-10/.test(slug)) { const r = await runOf('ido-0');
      ok(!r || r.st.source !== 'guide' || /600/.test(r.st.steps.join(' ')), `${slug} ido-0: no guide run whose last step ("Count the zeros.") and one box (60) leave out 600 and 6,000 (${r && r.st.source})`); }
    // a problem that has Write it steps since (L5) opens from them, so the guide steps that do not fit are not used
    for (const [q, want] of Object.entries(MISFIT[slug] || {})) { const r = await runOf(q);
      const w = await p.evaluate(q => window.AwsajSteps.unfitWhy()[q], q); ok(w === want || (r && r.st.source === 'write') || (q === 'youdo-5' && slug === 'g2-what-is-perimeter' && r && /Circle No\b/.test(r.st.steps.join(' '))), `${slug} ${q}: the guide steps do not fit (${want}), or Write it steps are used: ${w || (r && r.st.source)}`); }
    // the split (Tim, 11 Dec)
    if (slug === 'g1-add-to-the-next-10') {
      // 67 + □ = 70 is read in the slide's order (once read as 70 + □ = 67, the engine's answer was −3): Steps for 3
      const r = await p.evaluate(async () => { const S = window.AwsajSteps; await S._resolve('exit-0'); const d = S._item('exit-0').data; return { h: S.hidden()['exit-0'] || '', a: d ? d.src.answer : null, w: d && d.src.from === 'write' ? d.src.steps[d.src.steps.length - 1].text : '' }; });
      ok(!r.h && (r.a === '3' || /^So the jump is 3\. 67 \+ 3 = 70\.$/.test(r.w)),   /* or its own Write it steps, since 22 Dec */ `${slug} exit-0: 67 + □ = 70 gets the engine's Steps for 3, not −3 (${JSON.stringify(r)})`); }
    if (slug === 'g4-equivalent-fractions-and-decimals-hundredths') { await p.waitForFunction(() => window.AwsajSteps.pruned, null, { timeout: 30000 }).catch(() => { });
      const r = await p.evaluate(async () => { const S = window.AwsajSteps, o = { h: S.hidden(), btn: !!S._item('pre-1').cl.querySelector('[data-pm="steps"]') }; if (await S.open('pre-1')) { const st = S.state(); o.src = st.source; o.last = st.steps[st.steps.length - 1]; S.close(); } return o; });
      // since the fraction-decimal-percent pass it has Write it steps for the card's 100 (never the engine's 10)
      ok((r.h['pre-1'] && !r.btn) || (r.src === 'write' && /\b100\b/.test(r.last) && !/\b10 hundredths\b/.test(r.last)), `${slug} pre-1: the engine's answer 10 for 1 whole = □ hundredths is not the card's 100: no Steps, no button, or Write it steps for 100 (${JSON.stringify(r)})`); }
    if (slug === 'g4-area-of-compound-shapes') { const r = await runOf('ido-0'); const pic = await p.evaluate(async () => { await window.AwsajSteps.open('ido-0'); const v = document.querySelector('.ps-vis'); const o = { vis: v && v.dataset.vis, own: !!(v && v.querySelector('.ps-ownpic')) }; window.AwsajSteps.close(); return o; });
      ok(r && pic.vis === 'words' && pic.own, `${slug} ido-0: steps in words beside the card's own shape, no number line (${JSON.stringify(pic)})`); }
    if (slug === 'g3-compare-areas') { const r = await runOf('youdo-5'); const L = r && r.st.steps.slice(-1)[0];
      const last = await p.evaluate(async () => { await window.AwsajSteps.open('youdo-5'); const M = window.AwsajSteps.state().total; for (let k = 1; k < M; k++) window.AwsajSteps.next(); const t = document.querySelector('.ps-note.ps-last').textContent; window.AwsajSteps.close(); return t; });
      ok(/True\. True\. False\./.test(last), `${slug} youdo-5: the last step shows the whole answer True. True. False. (${last})`); }
    if (slug === 'g5-form-expressions') { const r = await runOf('youdo-2');
      ok(r && r.st.steps.length === 3 && !r.st.steps.some(t => /\b3\. Write/.test(t)), `${slug} youdo-2: 3 steps, none lost (${r && r.st.steps.join(' / ')})`); }
    if (older.length) console.log(`  note ${slug}: the older guide reading, as on main: ${older.join(' | ')}`);
    console.log(`  ${slug}: ${list.length} guide runs checked`);
    await ctx.close();
  }
  await b.close();
  console.log(`probsteps_guidefit: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
