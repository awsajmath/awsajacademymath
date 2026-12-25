// The guided strand assessment (lessons/tests/guided/, Tim 25 Dec): made-up students on all 8 strands, Forms A and B.
// Usage: node guided_strand_test.js [port]   (a web server on the repository's root)
const { chromium } = require('playwright');
const BASE = `http://127.0.0.1:${process.argv[2] || 8123}/`;
const S = ['counting-place-value', 'addition-subtraction', 'multiplication-division-operations', 'fractions-decimals-percentages', 'measurement', 'geometry', 'statistics-data', 'operations-algebra'];
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
// [what, right answers per grade, start, questions asked]
const KIDS = [['passes all', [3, 3, 3, 3, 3, 3, 3], '', 21], ['one slip in Kindergarten', [3, 1, 3, 2, 3, 1, 0], 'G4', 21], ['misses PK4 and Kindergarten', [0, 1], 'PK', 6], ['misses Grades 2 and 3', [3, 2, 3, 1, 1], 'G2', 15],
  ['only Grade 5 missed', [3, 3, 3, 3, 3, 3, 1], 'G5', 21], ['Grade 4 missed, Grade 5 passed', [3, 3, 3, 3, 3, 0, 2], '', 21], ['every second grade missed', [1, 3, 1, 3, 1, 3, 1], 'G5', 21]];
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }), p = await c.newPage(); const errs = [], sent = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('request', r => { if (r.method() !== 'GET') sent.push(r.url()); });
  const open = async (s, f) => { await p.goto(BASE + `lessons/tests/guided/?strand=${s}&form=${f}`); await p.click('[data-start]'); await p.waitForSelector('.gs-say p'); };
  // a mark by the page's own button; Date.now moves on so the double tap guard does not wait
  await c.addInitScript(() => { const real = Date.now; let add = 0; Date.now = () => real() + add; window.__skip = () => { add += 1000; }; });
  const mark = v => p.evaluate(v => { window.__skip(); document.querySelector(`[data-mark="${v ? 1 : 0}"]`).click(); }, v);
  const drawn = () => p.waitForFunction(() => { const f = document.querySelector('.gs-card iframe'), q = f && f.contentDocument && f.contentDocument.getElementById('gq'); return q && q.querySelector('.num') && /scale/.test(q.querySelector('.in').style.transform); }, null, { timeout: 8000 });
  for (const s of S) for (const f of 'AB') {
    await open(s, f); await drawn(); let bad = [];
    for (let i = 0; i < 21; i++) {
      const r = await p.evaluate(() => { document.querySelector('[data-ans]').click(); const d = document.querySelector('.gs-card iframe').contentDocument, q = d.getElementById('gq'), W = d.documentElement.clientWidth, H = d.documentElement.clientHeight;
        const rs = [...q.querySelectorAll('svg,.box,.ch,.prompt')].filter(x => !x.parentElement.closest('svg')).map(x => x.getBoundingClientRect());
        return { n: +q.querySelector('.num').textContent, words: q.querySelector('.prompt').textContent.trim().length, out: rs.some(r => r.left < -1 || r.top < -1 || r.right > W + 1 || r.bottom > H + 1), ans: (document.querySelector('.gs-ans strong') || {}).textContent || '', say: document.querySelector('.gs-say p').textContent }; });
      if (r.n !== i + 1 || !r.words || r.out || !r.ans || /undefined|null/.test(r.ans + r.say) || r.say.length < 16) bad.push([i + 1, r]);
      if (i < 20) await mark(true);
    }
    ok(!bad.length, `${s} ${f}: 21 questions, each with its number, words, answer, inside the card ${JSON.stringify(bad)}`);
    await mark(false); ok(await p.evaluate(() => document.querySelector('[data-place]').dataset.place === ''), `${s} ${f}: 20 of 21 right: no starting grade`);
  }
  for (const [what, R, start, asked] of KIDS) {
    await open('geometry', 'A'); let n = 0; const seq = R.flatMap(k => [0, 1, 2].map(i => i < k));
    while (await p.locator('[data-mark]').count()) { await mark(seq[n] === undefined ? false : seq[n]); n++; if (n > 21) break; }
    const place = await p.getAttribute('[data-place]', 'data-place'); ok(place === start && n === asked, `${what}: start ${start || 'none'}, ${asked} questions (got ${place || 'none'}, ${n})`);
    if (start) { await p.waitForSelector('[data-lesson] a'); const h = await p.getAttribute('[data-lesson] a', 'href'); const r = await p.request.get(new URL(h, p.url()).href); ok(r.ok(), `${what}: the first lesson opens (${h})`); }
    ok(start ? new RegExp('/geometry/#catch=' + start + '$').test(await p.getAttribute('[data-catch]', 'href')) : !await p.locator('[data-catch]').count(), `${what}: the Catch-up link ${start ? 'has the grade' : 'is not shown'}`);
  }
  // every strand and grade has a first lesson; Back, Stop, Go on, Next student
  await open('measurement', 'B'); await mark(false); await mark(true); await p.click('[data-back]'); ok(/Now: 2 of 3/.test(await p.innerText('.gs-tiles')), 'Back: one question back');
  await p.click('[data-stop]'); ok(/Stopped early/.test(await p.innerText('.gs-page')), 'Stop early: no starting grade'); await p.click('[data-go]'); ok(/Now: 2 of 3/.test(await p.innerText('.gs-tiles')), 'Go on: the same question');
  await p.evaluate(() => { window.__skip(); const m = document.querySelector('[data-mark="1"]'); m.click(); m.click(); }); ok(/Now: 3 of 3/.test(await p.innerText('.gs-tiles')), 'a double tap marks one question');
  await p.click('[data-stop]'); await p.click('[data-next]'); await p.click('[data-start]'); await p.waitForSelector('.gs-say p'); ok(/Now: 1 of 3/.test(await p.innerText('.gs-tiles')) && await p.isDisabled('[data-back]'), 'Next student: starts again at PK4, nothing left over');
  const st = await p.evaluate(() => JSON.stringify([{ ...localStorage }, { ...sessionStorage }, document.cookie, location.href]));
  ok(!/mark|student|G[1-5]|right/i.test(st.replace(/"href.*/, '')) && !sent.length, 'nothing is saved or sent: ' + st + sent.join());
  // the Catch-up link opens the Catch-up view at that grade, on every strand (a strand with no lesson there opens at the next grade)
  const ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  for (const s of S) for (const g of ORDER) {
    await p.goto('about:blank'); await p.goto(BASE + `lessons/intervention/${s}/#catch=${g}`); await p.waitForSelector('.cu-sec');
    const at = await p.inputValue('[data-cu-start-grade]'), first = await p.getAttribute('.cu-sec', 'data-cu-grade'), all = await p.$$eval('[data-cu-start-grade] option', o => o.map(x => x.value));
    const want = all.find(x => ORDER.indexOf(x) >= ORDER.indexOf(g)) || all[0]; ok(at === want && first === want, `${s} #catch=${g}: opens at ${want} (got ${at}, ${first})`);
  }
  // the button
  await p.goto(BASE + 'lessons/intervention/geometry/'); await p.waitForSelector('.pw-start .ab3-gd'); ok(/strand=geometry&form=A$/.test(await p.getAttribute('.pw-start .ab3-gd', 'href')), 'strand page: the Guided button, Form A');
  await p.click('.pw-start [data-ab3-i="1"]'); ok(/form=B$/.test(await p.getAttribute('.pw-start .ab3-gd', 'href')), 'strand page: Form B');
  ok(await p.evaluate(async () => (await fetch(document.querySelector('.pw-start .ab3-gd').href)).ok), 'the Guided button opens the page');
  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  console.log(`guided_strand_test: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
