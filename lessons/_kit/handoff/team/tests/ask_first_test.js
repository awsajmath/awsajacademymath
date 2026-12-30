/* The Steps ask first and answer on the next click (Tim, 23 Dec: "let it set up the ones and tens and highlight the ones, then
   after show the answer as 13 - change for all problems"). Every problem of a few lessons is clicked through in the real page:
   while a step asks, its result is not in its words, not new in the picture and not in the answer box; the next click shows it
   on the same step number; Back never asks. Run: node lessons/_kit/handoff/team/tests/ask_first_test.js <port> [slug ...] */
require('./teacher_view.js');
const { chromium } = require('playwright');
const port = process.argv[2] || 8991, SL = process.argv.slice(3).length ? process.argv.slice(3) : ['g2-add-fractions', 'g4-short-division', 'g1-add-by-making-10', 'g3-add-two-4-digit-numbers-one-exchange', 'g5-add-and-subtract-decimals', 'g3-perimeter-of-a-rectangle'];
let ok = 0, bad = 0; const check = (c, m) => { if (c) ok++; else { bad++; console.log('  FAIL ' + m); } };
const esc = s => s.replace(/[.\/]/g, '\\$&'), has = (t, r) => new RegExp(`(?<![\\d,./])${esc(r)}(?!\\d|[,./]\\d)`).test(t);
(async () => {
  const b = await chromium.launch();
  for (const slug of SL) {
    const p = await b.newPage({ viewport: { width: 1366, height: 768 }, reducedMotion: 'reduce' }), errs = []; await p.addInitScript(() => { window.AWSAJ_STEPS_LONG = true; }); p.on('pageerror', e => errs.push(e.message)); p.on('console', m => /cpa pic|motion/i.test(m.text()) && errs.push(m.text()));
    const r = await p.goto(`http://localhost:${port}/lessons/${slug}/index.html?layout=aplus&bar=simple`); if (!r.ok()) { console.log('  (no lesson ' + slug + ')'); await p.close(); continue; }
    await p.waitForFunction(() => window.AwsajSteps && AwsajSteps.ready && AwsajSteps.list().length && window.AwsajCPATypes, null, { timeout: 60000 });
    const list = await p.evaluate(() => AwsajSteps.list().map(x => x.q)); let asked = 0;
    for (const q of list) {
      const R = await p.evaluate(async q => {
        const w = ms => new Promise(r => setTimeout(r, ms)), out = [];
        const see = () => { const L = document.querySelector('.ps-layer'); if (!L) return null; const s = AwsajSteps.state() || {}, x = L.querySelector('.ps-big .ps-w');
          return { ask: s.ask || null, stage: L.dataset.stage, end: L.classList.contains('ps-all') || L.classList.contains('cpa-know'), of: (L.querySelector('.ps-of') || {}).textContent, words: x ? x.textContent.trim() : '',
            pic: [...L.querySelectorAll('.ps-parts svg text')].filter(t => !t.querySelector('text') && (!t.checkVisibility || t.checkVisibility({ opacityProperty: true, visibilityProperty: true }))).map(t => t.textContent.trim()), box: [...L.querySelectorAll('.ps-bx, .ps-ans, .ps-fill')].map(t => t.textContent.trim()).join('|') }; };
        await AwsajSteps.open(q); await w(120);
        for (let i = 0; i < 60; i++) { const v = see(); if (!v || v.end) break; out.push(v); AwsajSteps.next(); await w(90); }
        AwsajSteps.back(); await w(40); const back = see(); AwsajSteps.close(); return { out, back };
      }, q);
      R.out.forEach((v, i) => { if (!v.ask) return; asked++; const n = R.out[i + 1], at = `${slug} ${q} ${v.stage} ${v.of} "${v.words}"`;
        check(/\?/.test(v.words) || v.ask.res == null, at + ': a ? stands for the result');
        check(n && n.of === v.of && n.stage === v.stage && !(n.words === v.words), at + ': the next click answers on the same step');
        const pv = R.out.slice(0, i).reverse().find(x => !x.ask); const was = pv ? pv.pic.slice() : [], fresh = v.pic.filter(t => { const j = was.indexOf(t); if (j < 0) return true; was.splice(j, 1); return false; });
        if (v.ask.res != null && i && pv && pv.stage === v.stage) { const r = v.ask.res, many = l => l.filter(t => t === r).length, line = [+r - 1, +r + 1].every(x => v.pic.includes(String(x)));      // a digit of the problem's own numbers, or a label of a number line, is not the answer: with the answer one more comes
          check(line || !fresh.some(t => t === r && !has(v.words, r)) || n && many(n.pic) > many(v.pic), at + `: ${v.ask.res} is already in the picture`); } });
      check(R.out.length < 60, `${slug} ${q}: the steps come to an end`);
      check(!R.back || !R.back.ask, `${slug} ${q}: Back shows a step with its answer`);
    }
    check(!errs.length, `${slug}: no script errors (${errs.slice(0, 2).join(' / ')})`); console.log(`${slug}: ${list.length} problems, ${asked} questions`);
    if (slug === 'g2-add-fractions') {   // 45 + 38: 5 + 8 = ? with the ones lit, then 13 inside the ones column
      const m = await p.evaluate(async () => { const w = ms => new Promise(r => setTimeout(r, ms)), T = () => document.querySelector('.ps-layer .ps-big .ps-w').textContent, box = () => { const t = [...document.querySelectorAll('.ps-parts svg.ps-col text')].find(x => /^(\?|13)$/.test(x.textContent.trim())), c = [...document.querySelectorAll('.ps-parts svg.ps-col rect')][0]; const a = t.getBoundingClientRect(), d = c.getBoundingClientRect(); return { t: t.textContent.trim(), inside: a.left >= d.left && a.right <= d.right }; };
        await AwsajSteps.open('warm-1', { stage: 'write' }); await w(600); AwsajSteps.next(); await w(900); const a = [T(), box()]; AwsajSteps.next(); await w(900); const z = [T(), box()]; AwsajSteps.close(); return { a, z }; });
      check(/5 \+ 8 = \?/.test(m.a[0]) && m.a[1].t === '?' && m.a[1].inside, '45 + 38: the ones ask 5 + 8 = ? ' + JSON.stringify(m.a)); check(/5 \+ 8 = 13/.test(m.z[0]) && m.z[1].t === '13' && m.z[1].inside, '45 + 38: then 13, inside the ones column ' + JSON.stringify(m.z));
    }
    await p.close();
  }
  await b.close(); console.log(`ask_first: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
