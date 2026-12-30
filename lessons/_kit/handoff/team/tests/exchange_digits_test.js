// The small exchange digits (audit 26-04c-27) and answers that must wait for Show answer (26-04c-25), 27 Dec.
//   node exchange_digits_test.js PORT        (the site served from its top folder)
// 1. Every short division on a slide of these lessons: after Show answer each remainder stands as a small digit before the next
//    number, worked out here from the numbers on the slide. Before Show answer there is none.
// 2. Column multiplication: after Show answer the small digits (data-ex) are there, none is taken away by the filled boxes.
// 3. Slides whose picture gave the answer early: the answer's part of the picture comes with Show answer and goes with Hide.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path'), PORT = process.argv[2] || 8123, L = path.join(__dirname, '../../../..');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const DIVIDE = ['g4-short-division', 'g4-divide-a-4-digit-number-by-a-1-digit-number', 'g4-divide-with-remainders', 'g5-short-division', 'g5-divide-decimals-by-integers'];
// lesson: [[slide, small digits]]
const TIMES = { 'g3-multiply-a-2-digit-number-by-a-1-digit-number': [[10, '1'], [13, '1'], [22, '1'], [24, '4']], 'g3-multiply-a-3-digit-number-by-a-1-digit-number': [[9, '1'], [12, '2']],
  'g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number': [[21, '1,2']], 'g4-multiply-a-2-digit-number-by-a-2-digit-number': [[9, '1,1,2'], [13, '1,1,1'], [20, '1,2']],
  'g4-multiply-a-3-digit-number-by-a-2-digit-number': [[9, '1,1,1,1'], [17, '1,1']], 'g4-multiply-a-4-digit-number-by-a-2-digit-number': [[9, '1,1,1'], [10, '1,1,1,1,1']],
  'g5-multiply-decimals-by-integers': [[10, '2'], [17, '2,3'], [24, '5']], 'g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number': [[8, '1,1,2,4'], [9, '1,1,2,2,2,2']] };
// lesson: slides (counted from 1) where Show answer draws the answer into the picture
const LATE = { 'g4-subtract-from-a-mixed-number': [8, 12, 20], 'g4-subtract-two-mixed-numbers': [8, 14, 25], 'g3-divide-a-2-digit-number-by-a-1-digit-number-1': [8, 9, 10], 'g3-convert-between-pounds-and-pence': [10, 12], 'g3-multiply-by-10': [9, 22],
  'g2-turns-and-angles': [9, 14], 'k-make-equal-groups-grouping': [8], 'g4-recognise-equivalent-fractions': [9, 10], 'g5-factors': [10], 'g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number': [9, 10] };

const dividing = () => {   // in the page: [what the small digits must be, what they are] of the open slide's short division
  const s = AwsajPlayer.slides[AwsajPlayer.nav.cur ? AwsajPlayer.nav.cur() : window.__at], out = [];
  for (const p of s.querySelectorAll('svg path')) { const m = /^M ?([\d.]+) ([\d.]+) L ?([\d.]+) ([\d.]+) L ?([\d.]+) ([\d.]+)$/.exec((p.getAttribute('d') || '').trim()); if (!m || m[1] !== m[3] || m[4] !== m[6]) continue;
    const b = p.getBoundingClientRect(), T = [...p.closest('svg').querySelectorAll('text')].concat([...s.querySelectorAll('g[data-mg="pic"] text')]).filter((e, i, a) => a.indexOf(e) === i && /^\d$/.test(e.textContent.trim())).map(e => { const r = e.getBoundingClientRect(); return { v: +e.textContent, x: r.left + r.width / 2, y: r.top + r.height / 2, h: r.height }; }).filter(t => t.y > b.top && t.y < b.bottom + 6);
    const top = Math.max(...T.map(t => t.h)), big = T.filter(t => t.h > top * .8).sort((a, c) => a.x - c.x), small = T.filter(t => t.h <= top * .8 && t.x > b.left).sort((a, c) => a.x - c.x), n = big.shift().v; if (big[0].x < b.left) continue;
    let r = 0; const want = []; big.forEach((t, i) => { if (i && r) want.push(r); r = (r * 10 + t.v) % n; }); out.push([want.join(), small.map(t => t.v).join(), big.map(t => t.v).join('') + ' ÷ ' + n]); }
  return out;
};
(async () => {
  const b = await chromium.launch(), tab = async () => { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); await p.route(/googleapis|drive\.google|fonts\.g|youtube/, r => r.abort()); return p; };
  const open = async (p, s) => { await p.goto(`http://localhost:${PORT}/lessons/${s}/?layout=aplus&bar=simple&stems=auto`); await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && AwsajPlayer.answer && window.AwsajShowPic, null, { timeout: 40000 }); await p.waitForTimeout(900); };
  const go = async (p, n) => { await p.evaluate(n => { window.__at = n; AwsajPlayer.nav.go(n); }, n - 1); await p.waitForTimeout(350); }, toggle = async p => { await p.evaluate(() => AwsajPlayer.answer.toggle()); await p.waitForTimeout(400); };
  const marks = p => p.evaluate(() => [...AwsajPlayer.slides[window.__at].querySelectorAll('g[data-mg="pic"] text[data-ex]')].map(e => e.textContent.trim()).sort().join());
  const drawn = p => p.evaluate(() => AwsajPlayer.slides[window.__at].querySelectorAll('g[data-mg="pic"] *').length);
  const jobs = [
    ...DIVIDE.map(s => async p => { await open(p, s); let n = 0; const S = await p.evaluate(() => AwsajPlayer.slides.map((x, i) => /^(I Do|We Do|You Do|Exit|Extra)/.test((x.querySelector('.bar') || {}).textContent || '') && !/answers/i.test((x.querySelector('.bar') || {}).textContent) && x.querySelector('svg path') && x.querySelector('.answer') ? i + 1 : 0).filter(Boolean));
      for (const k of S) { await go(p, k); const a = await p.evaluate(dividing); if (!a.length) continue; n++; await toggle(p); const z = await p.evaluate(dividing);
        const worked = await p.evaluate(() => /^I Do/.test(AwsajPlayer.slides[window.__at].querySelector('.bar').textContent));      // an I Do may show the worked picture; its answer box still waits
        a.forEach(([w, g, q]) => ok(!g || worked && g === w, `${s} slide ${k}: ${q} shows ${g} before Show answer`)); z.forEach(([w, g, q]) => ok(w === g, `${s} slide ${k}: ${q} must show ${w || 'none'}, it shows ${g || 'none'}`)); }
      ok(n >= 5, `${s}: only ${n} short divisions found`); }),
    ...Object.entries(TIMES).map(([s, R]) => async p => { await open(p, s); for (const [k, w] of R) { await go(p, k); const a = await marks(p); await toggle(p); const z = await marks(p); ok(!a, `${s} slide ${k}: ${a} before Show answer`); ok(z === w, `${s} slide ${k}: small digits ${z || 'none'}, not ${w}`); } }),
    ...Object.entries(LATE).map(([s, R]) => async p => { await open(p, s); for (const k of R) { await go(p, k); const a = await drawn(p); await toggle(p); const z = await drawn(p); await toggle(p); const h = await drawn(p); ok(!a && z > 0 && !h, `${s} slide ${k}: marks before ${a}, on Show answer ${z}, after Hide ${h}`); } }) ];
  await Promise.all([0, 1, 2].map(async () => { const p = await tab(); while (jobs.length) { const j = jobs.shift(); try { await j(p); } catch (e) { ok(false, String(e).slice(0, 200)); } } }));
  await b.close(); console.log(`exchange_digits_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
