// Answers stay hidden until Show answer is pressed (Tim 26 Dec): on every slide with several problems (Warm-up, Check, You Do
// answers, Exit ticket) and in the PDF view, moving to a problem shows no answer; Show answer shows the answer of the problem
// in focus only; the next problem starts hidden; the button always says what the screen shows.
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/answer_focus_test.js PORT [lesson,lesson]
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8000', BASE = `http://127.0.0.1:${PORT}/`;
const LESSONS = process.argv[3] ? process.argv[3].split(',') : ['g3-one-step-multiplication-and-division-word-problems', 'pk-sharing', 'g3-divide-by-10', 'g4-add-and-subtract-decimals-across-1'];
let passes = 0; const failList = [];
const ok = (c, m) => { if (c) passes++; else { failList.push(m); console.log('FAIL ' + m); } };
async function lesson(b, id) {
  const p = await b.newPage({ viewport: { width: 1550, height: 1000 }, serviceWorkers: 'block' }), errs = [], wait = t => p.waitForTimeout(t);
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto(BASE + `lessons/${id}/index.html?layout=aplus&bar=simple`); await wait(3000);
  const btn = () => p.evaluate(() => ([...document.querySelectorAll('#sbar button')].find(e => /^(Show|Hide) answer$/.test(e.textContent.trim())) || { textContent: '' }).textContent.trim());
  const press = async () => { await p.evaluate(() => [...document.querySelectorAll('#sbar button')].find(e => /^(Show|Hide) answer$/.test(e.textContent.trim())).click()); await wait(180); };
  const next = async () => { await p.evaluate(() => [...document.querySelectorAll('#sbar button')].find(e => e.textContent.trim() === 'Next').click()); await wait(180); };
  // for each problem on the slide: does any answer show in it (or, on an exit ticket, in its part of the answer line)?
  const st = () => p.evaluate(() => { const sec = document.querySelector('#stage section.on'), vis = x => x.getClientRects().length && getComputedStyle(x).visibility === 'visible';
    const line = sec.querySelector('.answer'), lp = line && !line.hidden ? [...line.querySelectorAll('.lp')] : [];
    return window.AwsajPlayer.probs().map((c, k) => (c.classList.contains('wshow') || (lp[k] && vis(lp[k])) || [...c.querySelectorAll('.aval, .ylist.ans .a, .kd, [data-mg="note"], [data-mg="txt"], [data-mg="pic"], .mg-a, .mg-pick, .mg-tok')].some(vis) || [...c.querySelectorAll('.a')].some(vis) ? 1 : 0)).join(''); });
  const list = await p.evaluate(() => window.AwsajPlayer.slides.map((s, i) => [i, ((s.querySelector('.bar span') || {}).textContent || ''), s.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell').length]).filter(x => x[2] > 1));
  for (const [i, name, n] of list) {
    const T = `${id} ${name}`, none = '0'.repeat(n), only = k => none.slice(0, k) + '1' + none.slice(k + 1);
    await p.evaluate(i => window.AwsajPlayer.nav.go(i), i); await wait(180);
    ok(await st() === none, `${T}: hidden on arrival (${await st()})`);
    for (let k = 0; k < n; k++) {
      await next(); const s = await st(), w = await btn();
      ok(s === none, `${T}: Next to problem ${k + 1} shows no answer (${s})`); ok(w !== 'Hide answer', `${T} ${k + 1}: the button does not say Hide answer`);
      if (!(await p.evaluate(() => window.AwsajPlayer.answer.has()))) continue;
      await press(); ok(await st() === only(k) && await btn() === 'Hide answer', `${T}: Show answer shows only answer ${k + 1} (${await st()}, ${await btn()})`);
      if (k + 1 < n) { await next(); ok(await st() === only(k) && await btn() !== 'Hide answer', `${T}: after answer ${k + 1}, the next problem is hidden (${await st()}, ${await btn()})`);
        await p.evaluate(() => window.AwsajPlayer.step(-1)); await wait(180); ok(await btn() === 'Hide answer', `${T}: back on problem ${k + 1} the button says Hide answer`); }
      await press(); ok(await st() === none && await btn() === 'Show answer', `${T}: Hide answer hides answer ${k + 1} (${await st()})`);
    }
    // the whole slide: all of them, then none
    await p.evaluate(i => window.AwsajPlayer.nav.go(i), i); await wait(180);
    if (await p.evaluate(() => window.AwsajPlayer.answer.has())) {
      await press(); ok(/1/.test(await st()) && await btn() === 'Hide answer', `${T}: on the whole slide Show answer shows them (${await st()})`); if (!/^1+$/.test(await st())) console.log(`note ${T}: whole slide ${await st()}`);
      await press(); ok(await st() === none && await btn() === 'Show answer', `${T}: then hides them all (${await st()})`);
      await press(); await p.evaluate(i => window.AwsajPlayer.nav.go(i + 1), i); await wait(250); await p.evaluate(i => window.AwsajPlayer.nav.go(i), i); await wait(180);
      ok(await st() === none && await btn() === 'Show answer', `${T}: hidden again when the class comes back (${await st()})`);
    }
  }
  // the PDF view, one problem in focus (the whole page in view: Show answer answers the whole page)
  await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await wait(3000);
  const sh = () => p.evaluate(() => [...document.querySelectorAll('#sheet iframe.hframe')].flatMap(f => f.contentDocument ? [...f.contentDocument.querySelectorAll('[data-q][data-mg-rev="1"]')].map(x => x.dataset.q) : []).join());
  const q = () => p.evaluate(() => (window.AwsajPlayer.nav.sheetQ() || {}).q);
  await next(); await p.evaluate(() => window.AwsajAplus.refocus()); await wait(600);            // zoomed in to one problem (Focus)
  for (let k = 0; k < 4; k++) {
    await next(); await wait(400); const w = await btn(), Q = await q();
    ok(await sh() === '' && w !== 'Hide answer', `${id} PDF ${Q}: no answer shows (${await sh()}, ${w})`);
    if (!(await p.evaluate(() => window.AwsajPlayer.answer.has()))) continue;
    await press(); ok(await sh() === Q && await btn() === 'Hide answer', `${id} PDF ${Q}: Show answer shows only this one (${await sh()}, ${await btn()})`);
    await next(); await wait(500); ok(await btn() !== 'Hide answer', `${id} PDF: the problem after ${Q} is hidden`);
    await p.evaluate(() => window.AwsajPlayer.step(-1)); await wait(600); if (await btn() === 'Hide answer') await press();
    ok(await sh() === '', `${id} PDF ${Q}: hidden again (${await sh()})`);
  }
  ok(!errs.length, `${id}: no page errors ${errs.join(' | ').slice(0, 300)}`);
  await p.close(); console.log('done ' + id);
}
(async () => {
  const b = await chromium.launch();
  try { const L = LESSONS.slice(); await Promise.all([0, 1, 2, 3].map(async () => { while (L.length) await lesson(b, L.shift()); })); } finally { await b.close(); }
  console.log(`\nanswer_focus_test: ${passes} passed, ${failList.length} failed`);
  if (failList.length) process.exit(1);
})();
