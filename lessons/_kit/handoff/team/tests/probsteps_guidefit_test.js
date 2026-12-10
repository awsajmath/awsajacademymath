// Steps from the lesson guide fit the problem they play on (lessons/player/probsteps.js, guideSteps / guideFits):
// - a guide note often covers two problems ("1. Ones first: ... 2. Tens: ... 3. Read the answers: 30 and 45.") while the
//   Steps draw one of them (90 − 60 = 30): its steps are not used there (a teacher must never see another problem's answer);
// - every guide Steps run, on its last step, names only numbers the run shows: the problem it draws, the card's words;
// - the guide reader finds a step number after a sentence ("= 5. 2. Tens"), never an answer ("= 3. 3. Write 37."): no step starts
//   with a list number ("3. Write 37."), and the word problem You Do 3 of g1-add-and-subtract-10s gets its 4 steps.
//   node lessons/_kit/handoff/team/tests/probsteps_guidefit_test.js PORT [lesson slug ...]
// Serve the repo root first: python3 -m http.server PORT
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
// g1-add-and-subtract-10s (the two-problem notes) and lessons whose problems gained guide Steps with the "= 5. 2." reading
const LESSONS = process.argv.length > 3 ? process.argv.slice(3) : ['g1-add-and-subtract-10s', 'g1-add-two-2-digit-numbers-not-across-a-10', 'g2-add-and-subtract-10s', 'g3-add-two-4-digit-numbers-one-exchange', 'g1-subtract-two-2-digit-numbers-not-across-a-10'];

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
  return { q: st.problem, source: st.source, last, bad: nums(last).filter(n => !fits(n)), split: st.steps.filter((t, i) => t.startsWith((i + 1) + '. ')) };
};

(async () => {
  const b = await chromium.launch();
  for (const slug of LESSONS) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 }); await wait(600);
    const list = await p.evaluate(() => window.AwsajSteps.list().filter(x => x.sources.includes('guide') && !x.sources.includes('engine') && !x.sources.includes('paper')).map(x => x.q));
    const bad = [];
    for (const q of list) {
      const opened = await p.evaluate(q => window.AwsajSteps.open(q), q); await wait(200);
      if (!opened) { bad.push(q + ' (did not open)'); continue; }
      const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
      for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next());
      await wait(150);
      const r = await p.evaluate(LAST);
      if (r.source === 'guide' && r.bad.length) bad.push(`${q}: "${r.last}" names ${r.bad.join(', ')}`);
      if (r.source === 'guide' && r.split.length) bad.push(`${q}: a step starts with a list number (${r.split.join(' / ')})`);
      await p.evaluate(() => window.AwsajSteps.close());
    }
    ok(list.length > 0, `${slug}: problems with guide steps (${list.length})`);
    ok(!bad.length, `${slug}: every guide Steps run's last step names only numbers the run shows; no step starts with its own list number (${bad.join(' | ')})`);
    ok(!errs.length, `${slug}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    if (slug === 'g1-add-and-subtract-10s') {
      const r = await p.evaluate(() => ({ unfit: window.AwsajSteps.unfit(), y3: (window.AwsajSteps._item('youdo-3') || {}).guide }));
      ok(['youdo-0', 'youdo-2'].every(q => r.unfit.includes(q)), `${slug}: the two-problem notes (You Do 1, 2: "Read the answers: 30 and 45") do not fit their cards (${r.unfit.join(', ')})`);
      ok(r.y3 && r.y3.length === 4 && /^Write both on the grid/.test(r.y3[3].text), `${slug}: You Do 3 (one problem) keeps its 4 guide steps (${r.y3 && r.y3.map(s => s.text).join(' / ')})`);
      // two questions, one answer box ("Find how many now. Find how many are left."): no "So there are 30 now."
      { await p.evaluate(() => window.AwsajSteps.open('youdo-3')); const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
        for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next());
        const st = await p.evaluate(() => window.AwsajSteps.state());
        ok(!st.steps.some(t => /\bSo there are 30 now\b/.test(t)), `${slug} youdo-3: no "So" sentence that answers the wrong question (${st.steps[st.steps.length - 1]})`);
        await p.evaluate(() => window.AwsajSteps.close()); }
      for (const q of ['youdo-0', 'youdo-2']) {
        const opened = await p.evaluate(q => window.AwsajSteps.open(q), q);
        if (opened) { const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
          for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next());
          const st = await p.evaluate(() => window.AwsajSteps.state());
          ok(!st.steps.some(t => /\b(45|67)\b/.test(t)), `${slug} ${q}: no step names the other problem's answer (${st.steps.join(' / ')})`);
          await p.evaluate(() => window.AwsajSteps.close()); }
        else ok(true, `${slug} ${q}: no Steps`);
      }
    }
    console.log(`  ${slug}: ${list.length} guide runs checked`);
    await ctx.close();
  }
  await b.close();
  console.log(`probsteps_guidefit: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
