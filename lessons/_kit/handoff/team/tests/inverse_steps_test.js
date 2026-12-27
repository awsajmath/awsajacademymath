// M12 "Missing-number problems use inverse operations" (Tim, 8 Dec; mockups m-jobs/m12-mockups; lessons/player/probsteps.js
// invParse / invModel / drawInv). Opens every routed Steps view and steps through it:
// - columns (gap over 8, G2 and up): step 1 the inverse ("58 + ? = 75, so ? = 75 − 58") with the part-whole bar; then the
//   column subtraction, one column a step, the exchange shown ("Exchange 1 ten for 10 ones"); last the check by adding back
//   with the Why "Addition and subtraction undo each other.";
// - count on (gap of 8 or less): jumps of 1 on a number line that shows both numbers, the jumps on the last step;
// - the goal line "We find: ...", one step per Next, earlier steps grey, the answer never before the last step (the
//   answer box empty, the answer not in the notes or the picture), the final answer equals the problem's answer;
// - nothing outside the Steps view at 1366 x 768; house words (no em dash, no "test", "exchange" not regroup or borrow).
// The five mockup problems always; every page in handoff/inverse-ops/pages.json (inverse_scan.py pages) with --all.
//   node lessons/_kit/handoff/team/tests/inverse_steps_test.js PORT                 (the mockup problems)
//   node lessons/_kit/handoff/team/tests/inverse_steps_test.js PORT --all 1/8 --record   (one eighth of every page; writes
//        handoff/inverse-ops/routed-1of8.json for inverse_scan.py list)
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const fs = require('fs'), path = require('path');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
const PORT = +(process.argv[2] || 8977), ARGS = process.argv.slice(3);
const ALL = ARGS.includes('--all'), RECORD = ARGS.includes('--record'), SH = (ARGS.find(a => /^\d+\/\d+$/.test(a)) || '1/1').split('/').map(Number);
const ROOT = path.resolve(__dirname, '../../../../..');
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const WORDS = /—|\btests?\b|regroup|borrow/i;
const CASES = [
  { url: 'lessons/paper/?src=lessons/papers/g3-understand-the-whole/homework-core.json', q: 'q-14', ans: '17', route: 'columns', M: 6, ex: true },
  { url: 'lessons/paper/?src=lessons/papers/g3-partition-a-mixed-number/homework-core.json', q: 'q-12', ans: '6', route: 'count on', M: 3 },
  { url: 'lessons/paper/?src=lessons/papers/g3-6-times-table-and-division-facts/homework-core.json', q: 'q-14', ans: '23', route: 'columns', M: 6, ex: true }
];
const VIEW = () => { const b = document.querySelector('.ps-layer'); if (!b) return null; const r = b.getBoundingClientRect();
  const t = e => e ? e.textContent.replace(/\s+/g, ' ').trim() : '';
  const out = [];
  b.querySelectorAll('.ps-parts svg, .ps-big .ps-note, .ps-q, .ps-head button, .ps-stepnav button').forEach(e => { const q = e.getBoundingClientRect(); if (q.width && (q.left < r.left - 2 || q.right > r.right + 2 || q.bottom > r.bottom + 2 || q.top < r.top - 2)) out.push(e.tagName + '.' + String(e.className.baseVal != null ? e.className.baseVal : e.className)); });
  const svgT = [...b.querySelectorAll('.ps-parts svg text')].map(x => x.textContent.trim());
  return { goal: t(b.querySelector('.ps-goal')), now: t(b.querySelector('.ps-notes .ps-note.ps-now .ps-w')), notes: [...b.querySelectorAll('.ps-notes .ps-note')].map(t), was: b.querySelectorAll('.ps-notes .ps-note.ps-was').length,
    boxes: [...b.querySelectorAll('.ps-q .ps-abox')].map(e => e.classList.contains('ps-filled') ? [...e.querySelectorAll('.kd')].map(x => x.textContent.trim()).join('') : ''),
    q: t(b.querySelector('.ps-q')), svgT, bar: !!b.querySelector('.inv-whole'), miss: !!b.querySelector('.inv-miss'), tick: !!b.querySelector('.inv-tick'), col: !!b.querySelector('svg.ps-col'), hops: b.querySelectorAll('svg.ps-hops path.ps-hop').length,
    why: t(b.querySelector('.ps-why')), over: out, inWin: r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, words: b.textContent }; };
const tok = (s, n) => new RegExp('(^|[^\\d.])' + n.replace(/[,.]/g, '') + '(?!\\d|\\.\\d)').test(String(s).replace(/(\d),(?=\d{3}\b)/g, '$1'));
const formOf = (goal, first) => /^Write the number sentence/.test(first) ? 'word problem' : (g => /^\d[\d,]* \+ \? = /.test(g) ? 'a + ? = c' : /^\? \+ /.test(g) ? '? + b = c' : /^\d[\d,]* = \d[\d,]* \+ \?$/.test(g) ? 'c = a + ?' : /^\d[\d,]* = \? \+ /.test(g) ? 'c = ? + b' : /^\d[\d,]* − \? = /.test(g) ? 'a − ? = c' : /^\d[\d,]* = \d[\d,]* − \?$/.test(g) ? 'c = a − ?' : g)(goal.replace(/^We find:\s*/, ''));

async function run(p, c, rec) {
  const tag = `${c.url.replace(/^lessons\/(paper\/\?(src|pdf)=lessons\/)?/, '')} ${c.q}`;
  await p.evaluate(q => window.AwsajSteps.open(q), c.q); await wait(500);
  const s0 = await p.evaluate(() => window.AwsajSteps.state());
  const route = s0.visual === 'inv' ? 'columns' : s0.visual === 'hops' ? 'count on' : s0.visual;
  ok(route === 'columns' || route === 'count on', `${tag}: routed (${s0.visual})`);
  if (c.route) ok(route === c.route && s0.total === c.M, `${tag}: ${c.route}, ${c.M} steps (${route}, ${s0.total})`);
  const M = s0.total, ans = String(c.ans || '').replace(/,/g, ''); let v, v0;
  for (let k = 0; k < M; k++) {
    if (k) { await p.evaluate(() => window.AwsajSteps.next()); await wait(160); }
    v = await p.evaluate(VIEW); if (!k) v0 = v;
    const last = k === M - 1, A = ans || ((s0.steps[M - 1].match(/\d[\d,]*/g) || ['']).pop()).replace(/,/g, ''), given = (s0.goal.match(/\d[\d,]*/g) || []).map(x => x.replace(/,/g, ''));
    ok(v.inWin && !v.over.length, `${tag} step ${k + 1}: nothing outside the Steps view (${v.over.join(', ')})`);
    ok(v.was === k, `${tag} step ${k + 1}: earlier steps grey (${v.was})`);
    ok(!WORDS.test(v.words), `${tag} step ${k + 1}: house words (${(v.words.match(WORDS) || [''])[0]})`);
    if (!last) {
      ok(v.boxes.every(x => !x), `${tag} step ${k + 1}: the answer box is empty (${JSON.stringify(v.boxes)})`);
      const early = v.notes.filter(n => tok(n.replace(/^\d+\s*/, ''), A));
      if (!(route === 'columns' && +A < 10) && !given.includes(A)) ok(!early.length, `${tag} step ${k + 1}: the answer ${A} is not in the notes yet (${early.join(' / ')})`);
      if (+A >= 10 && !given.includes(A)) ok(!v.svgT.some(x => tok(x, A)), `${tag} step ${k + 1}: the answer ${A} is not in the picture yet`);
      ok(!v.why, `${tag} step ${k + 1}: no Why yet`);
    }
    if (route === 'columns') {
      if (k === 0) ok(v.bar && v.miss && /^1\s*We find the missing number: we use the inverse\. .*, so \? = [\d,]+ − [\d,]+\.$/.test(v.notes[0].replace(/^1\s*/, '1 ').replace(/^1 Write the number sentence: [^.]*\.\s*/, '1 ')), `${tag} step 1: the inverse with the part-whole bar (${v.notes[0]})`);
      if (k === 1) ok(v.col && /^Write [\d,]+ − [\d,]+ in columns/.test(v.now), `${tag} step 2: write it in columns (${v.now})`);
      if (k > 1 && !last) ok(v.col, `${tag} step ${k + 1}: the columns`);
      if (last) ok(v.bar && v.tick && /^Check: add back\. /.test(v.now) && v.why === 'Why? Addition and subtraction undo each other.', `${tag} last step: the check by adding back, the Why (${v.now} | ${v.why})`);
    } else {
      if (!last) ok(v.hops === 0, `${tag} step ${k + 1}: no jumps yet (${v.hops})`);
      if (last) ok(v.hops >= 1 && v.hops <= 8 && /^Jump 1 at a time to [\d,]+: \d jumps?\. So /.test(v.now), `${tag} last step: jumps of 1 (${v.hops}, ${v.now})`);
    }
    if (last) {
      ok(tok(v.now, A), `${tag} last step: says the answer ${A} (${v.now})`);
      if (v.boxes.length) ok(v.boxes[0] === A, `${tag} last step: the answer box ${A} (${JSON.stringify(v.boxes)})`);
      if (c.ex) ok(s0.steps.some(x => /Exchange 1 ten for 10 ones/.test(x)), `${tag}: the exchange is shown`);
    }
  }
  ok(/^We find: /.test(v0.goal), `${tag}: the goal line (${v0.goal})`);
  if (rec) rec.push({ url: c.url, grade: c.grade, source: c.source, q: c.q, text: /^Write the number sentence/.test(s0.steps[0]) ? v0.q.replace(/^\d+\s+/, '') : s0.goal.replace(/^We find:\s*/, ''), form: formOf(s0.goal, s0.steps[0]), route, ans: c.ans || '?', steps: M });
  await p.evaluate(() => window.AwsajSteps.close()); await wait(80);
}

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */;
  const rec = [], skipped = {};
  let pages = CASES.map(c => ({ url: c.url, cases: [c] }));
  if (ALL) { const all = JSON.parse(fs.readFileSync(path.join(ROOT, 'handoff/inverse-ops/pages.json'))).pages; const [i, n] = SH;
    pages = all.filter((x, j) => j % n === i - 1); }
  const t0 = Date.now();
  for (const pg of pages) {
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    try {
      await p.goto(`http://localhost:${PORT}/${pg.url}${pg.url.includes('?') ? '&' : '?'}layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
      await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 45000 }); await wait(150);
      let cases = pg.cases;
      if (!cases) {
        const res = await p.evaluate(async () => { const L = window.AwsajSteps.list(), out = [];
          for (const x of L) { const r = await Promise.race([window.AwsajSteps._resolve(x.q), new Promise(z => setTimeout(() => z(null), 8000))]).catch(() => null); out.push({ q: x.q, inv: r && r.inv || '', skip: r && r.invSkip || '', key: r && r.key || '' }); }
          return out; });
        res.forEach(r => { if (r.skip) skipped[r.skip] = (skipped[r.skip] || 0) + 1; });
        cases = res.filter(r => r.inv).map(r => ({ url: pg.url, q: r.q, grade: pg.grade, source: pg.source, ans: (r.key.match(/\d[\d,]*/) || [''])[0] }));
      }
      for (const c of cases) await run(p, Object.assign({ grade: pg.grade, source: pg.source }, c), rec);
      ok(!errs.length, `${pg.url}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    } catch (e) { ok(false, `${pg.url}: ${String(e.message).split('\n')[0]}`); }
    await p.close();
  }
  await b.close();
  if (RECORD) { const f = path.join(ROOT, `handoff/inverse-ops/routed-${SH[0]}of${SH[1]}.json`); fs.writeFileSync(f, JSON.stringify({ routed: rec, skipped }, null, 0)); console.log('wrote', f); }
  console.log(`inverse_steps: ${pages.length} pages, ${rec.length || CASES.length} routed problems, ${Math.round((Date.now() - t0) / 1000)} s`);
  console.log(`inverse_steps: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
