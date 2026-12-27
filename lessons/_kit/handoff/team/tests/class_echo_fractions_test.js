/* class_echo_fractions_test: a fraction in the Class echo is stacked ("5 2/3" on one line can be read as 52/3; 27 Dec)
     node lessons/_kit/handoff/team/tests/class_echo_fractions_test.js PORT [lesson ...]      (serve the repo root first)
   - every script of the lesson: no 2/3 left on one line, and the words themselves unchanged
   - on the slide the strip holds its lines, inside the slide and under the problem; the Guide's Class echo box is stacked too
   - the last card of Steps (Know it) and its Make it line are stacked; the PDF view's banner stays on the screen */
require('./teacher_view.js');
const { chromium } = require('playwright'), PORT = process.argv[2] || 8123;
const L = process.argv.length > 3 ? process.argv.slice(3) : ['g3-partition-a-mixed-number', 'g3-hundredths-as-fractions', 'g4-thousandths-as-fractions', 'g4-find-fractions-equivalent-to-a-non-unit-fraction', 'g5-add-mixed-numbers', 'g4-subtract-from-a-mixed-number-breaking-the-whole'];
let pass = 0, fail = 0; const ok = (c, m) => { c ? pass++ : (fail++, console.log('  FAIL ' + m)); };
async function run(b, slug) {
  const p = await b.newPage({ viewport: { width: 1366, height: 768 } }), errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html`);
  await p.waitForFunction(() => window.AwsajSteps && window.AwsajPlayer && window.AwsajStems && window.AwsajStems.sayHtml && window.AwsajCPA && document.querySelector('.pm [data-pm=steps]'), null, { timeout: 30000 }); await p.waitForTimeout(700);
  const R = await p.evaluate(async () => {
    const W = t => new Promise(r => setTimeout(r, t)), S = window.AwsajStems, P = window.AwsajPlayer, A = window.AwsajSteps, G = window.LESSON.guideProblems || {}, o = { scripts: 0, bad: [], seen: 0, know: 0 };
    const flat = e => { const c = e.cloneNode(true); c.querySelectorAll('.st-fr, .ps-fr, .g3fr').forEach(x => x.replaceWith(' ')); return /\d\s*\/\s*\d/.test(c.textContent) ? c.textContent.trim().slice(0, 90) : ''; };
    const list = [];
    for (const q in G) { const d = document.createElement('div'); d.innerHTML = G[q].html || ''; const h = [...d.querySelectorAll('h4')].find(x => /^\s*ELL/i.test(x.textContent)), t = h && h.nextElementSibling ? S.sayOf(h.nextElementSibling.textContent) : '';
      if (!/\d\]?\/\[?\d/.test(t)) continue; o.scripts++; d.innerHTML = S.sayHtml(t, true); const f = flat(d); if (f) o.bad.push(`${q}: on one line "${f}"`);
      const n = x => x.replace(/[*[\]|_]|\s\/\s/g, '').replace(/\s+/g, ''); if (n(d.textContent) !== n(t)) o.bad.push(`${q}: the words changed "${d.textContent}"`);
      const e = document.querySelector(`.pm[data-q="${CSS.escape(q)}"]`); if (e && e.closest('section')) list.push([q, e]); }
    const pick = list.filter((x, i) => i % Math.max(1, Math.floor(list.length / 7)) === 0).slice(0, 8);
    for (const [q, e] of pick) { const sec = e.closest('section'); P.nav.go([...P.slides].indexOf(sec)); await W(200); if (sec.querySelectorAll('.pm').length > 1) continue;
      S.toggleEcho(); await W(350);
      const s = document.querySelector('#stemLayer .st-say'); if (s && s.offsetHeight) { o.seen++; const w = s.querySelector('.st-own'), r = s.getBoundingClientRect(), g = document.querySelector('#stage').getBoundingClientRect(), a = sec.querySelector(':scope > .fillarea');
        if (!w.querySelector('.st-fr')) o.bad.push(`${q}: strip not stacked`); if (w.scrollHeight > s.clientHeight) o.bad.push(`${q}: strip too low, ${w.scrollHeight} in ${s.clientHeight}`);
        if (r.top < g.top || r.bottom > g.bottom + 1) o.bad.push(`${q}: strip outside the slide`); if (a && a.getBoundingClientRect().bottom > r.top + 1) o.bad.push(`${q}: strip over the problem`); }
      const m = [...document.querySelectorAll('.g3m-echo, .g3echo')].filter(x => x.offsetParent); m.forEach(x => { const f = flat(x); if (f) o.bad.push(`${q}: Guide "${f}"`); });
      S.toggleEcho(); await W(60);
      A.open(q); for (let k = 0; k < 60 && (A.state() || {}).problem !== q; k++) await W(50); await W(80);
      for (let k = 0; k < 24; k++) { const n = [...document.querySelectorAll('.ps-next')].find(x => x.offsetParent && !x.disabled); if (!n || /Done/.test(n.textContent)) break; n.click(); await W(70); }
      const c = [...document.querySelectorAll('.cpa-echo')].filter(x => x.offsetParent); if (c.length) { o.know++; c.forEach(x => { const f = flat(x); if (f) o.bad.push(`${q}: Steps "${f}"`); }); if (!c.some(x => x.querySelector('.st-fr'))) o.bad.push(`${q}: Steps not stacked`); }
      document.querySelectorAll('.ps-cards .ps-cw').forEach(x => { const f = x.offsetParent && flat(x); if (f) o.bad.push(`${q}: Make it "${f}"`); });
      document.querySelectorAll('.ps-cards .st-mx, .cpa-echo .st-mx, #guide .st-mx').forEach(x => { if (x.offsetParent && x.getClientRects().length > 1) o.bad.push(`${q}: "${x.textContent}" is on two lines`); });
      A.close(); await W(60); }
    return o; });
  // the PDF view, opened with its button: Next until a problem whose echo has a fraction
  await p.locator('button.pdf[data-lv=pdf]').first().click(); await p.waitForFunction(() => window.AwsajPlayer.nav.mode() === 'sheet' && window.AwsajPlayer.nav.sheetQ(), null, { timeout: 20000 }); await p.waitForTimeout(1200);
  R.pdf = await p.evaluate(async () => { const W = t => new Promise(r => setTimeout(r, t)), S = window.AwsajStems, N = window.AwsajPlayer.nav, next = () => [...document.querySelectorAll('button')].find(x => x.offsetParent && /^\s*Next\s*$/.test(x.textContent));
    for (let k = 0; k < 30 && !/\d\]?\/\[?\d/.test(S.sheetStem()); k++) { const n = next(); if (!n) break; n.click(); await W(120); }
    if (!/\d\]?\/\[?\d/.test(S.sheetStem())) return 'no fraction problem reached'; await W(500); if (!S.echoOn()) S.toggleEcho(); await W(400);
    const x = document.getElementById('stemBanner'), r = x.getBoundingClientRect(); if (x.hidden || !r.height) return 'not shown'; if (!x.querySelector('.st-fr')) return 'not stacked'; return r.top < 0 || r.bottom > innerHeight || x.scrollHeight > x.clientHeight + 1 ? 'off the screen' : ''; });
  if (process.env.SHOT) await p.screenshot({ path: `${process.env.SHOT}/pdf-${slug}.png` });
  ok(!R.pdf, `${slug}: PDF banner ${R.pdf}`);
  ok(R.scripts, slug + ': no script with a fraction'); R.bad.forEach(m => ok(false, slug + ' ' + m)); pass += R.scripts + R.seen + R.know; ok(R.seen, slug + ': the strip never showed'); ok(!errs.length, slug + ': page errors ' + errs.slice(0, 2));
  console.log(`  ${slug}: ${R.scripts} scripts, ${R.seen} strips, ${R.know} Steps, PDF banner ${R.pdf || 'right'}`); await p.close();
}
(async () => { const b = await chromium.launch(), J = [...L];
  await Promise.all([0, 1, 2].map(async () => { while (J.length) { const s = J.shift(); try { await run(b, s); } catch (e) { ok(false, s + ' crashed: ' + e.message.slice(0, 200)); } } }));
  await b.close(); console.log(`class_echo_fractions_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })();
