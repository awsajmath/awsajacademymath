/* node column_area_steps_test.js [port]   The Column method and the Area model, step by step (audit, 29 Dec 2026):
   while a step asks, its own digits are lit, not the ones of the step before; the rows of 46 × 27 are added one place at a time;
   3 ÷ 4 has Show me; a 0 is written when the sharing gets there; the Area model works one part at a time and says why a part is
   picked; the line on top is the problem's own sum; Try it asks (it never shows the digits) and an empty square is not wrong.
   Needs a server at the repo root. */
require('./teacher_view.js');
const { chromium } = require('playwright'), path = require('path');
const A = require(path.join(__dirname, '../../../../player/tk/always.js')), B = `http://127.0.0.1:${process.argv[2] || 8765}`;
let good = 0, bad = 0; const ok = (c, m) => { c ? good++ : (bad++, console.log('  FAIL ' + m)); };
(async () => {
  const b = await chromium.launch(), p = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' }).then(c => c.newPage());
  p.on('pageerror', e => ok(false, 'page error: ' + String(e).slice(0, 160))); await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await p.goto(B + '/lessons/g4-solve-problems-with-multiplication-and-division/index.html?layout=aplus&bar=simple'); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.evaluate(() => AwsajToolsLoad());
  const open = async (sum, tool) => { const cfg = A.read({ words: sum + ' = ?' })[tool]; await p.evaluate(c => { AwsajTK.live().forEach(x => { try { x.destroy(); } catch (e) { /* */ } }); AwsajAplus.openTool(c); }, cfg); await p.waitForTimeout(400); await press('Show me'); await p.waitForTimeout(150); };
  const press = t => p.evaluate(t => { const r = AwsajTK.live().slice(-1)[0].root, e = [...r.querySelectorAll('button')].find(x => x.offsetWidth && !x.disabled && x.textContent.trim() === t); if (e) e.click(); return !!e; }, t);
  const says = () => p.evaluate(() => { const c = AwsajTK.live().slice(-1)[0]; return c.dplan ? c.dplan.steps.map(s => s.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ')) : []; });
  // every picture of Show me: the card's words, asked or not, the lit columns, the digits on the paper, the line on top
  const walk = async () => { const L = []; for (let i = 0; i < 50; i++) {
    L.push(await p.evaluate(() => { const c = AwsajTK.live().slice(-1)[0], r = c.root, m = c._m, X = e => e.getBoundingClientRect(), heads = [...r.querySelectorAll('[data-h]')];
      return { i: c.stp.i, ask: !!c.stp.ask, t: (r.querySelector('.dm-card') || r).innerText.replace(/\s+/g, ' '), top: r.querySelector('.wy-eqn').innerText.replace(/\s+/g, ' '), digits: r.querySelectorAll('.wyt [data-it]').length,
        lit: [...r.querySelectorAll('.cm-band')].map(e => { const q = X(e); return heads.findIndex(h => { const z = X(h), x = z.x + z.width / 2; return x > q.x && x < q.right; }); }), old: r.querySelectorAll('.cm-new').length, pv: m && m.pv }; }));
    if (!(await press('Next step'))) break; await p.waitForTimeout(120); } return L; };

  await open('47 + 28', 'col'); let W = await walk(); const q = W.filter(x => x.ask && /^\d+ (Ones|Tens|Add)/i.test(x.t));
  ok(q.length >= 2, `47 + 28: ${q.length} questions`); q.forEach(x => { const want = /ones/i.test(x.t) ? 0 : 1; ok(x.lit.some(c => x.pv[c] === want), `47 + 28 "${x.t.slice(0, 40)}": its own column is lit`); ok(!x.old, '47 + 28: no digit of the step before is still orange'); });
  ok(await press('Again'), '47 + 28: Again'); await p.waitForTimeout(150); ok((await walk()).length === W.length, '47 + 28: Again has the same steps');
  await open('46 × 27', 'col'); let S = await says(); ok(S.filter(t => /\bAdd the (ones|tens|hundreds|thousands)/i.test(t)).length >= 3, '46 × 27: the rows are added one place at a time: ' + S.slice(-5).join(' | '));
  await open('3 ÷ 4', 'col'); W = await walk(); ok(W.length > 5, '3 ÷ 4 has Show me'); ok(W[W.length - 1].top.includes('0.75') && /^3 ÷ 4/.test(W[0].top), '3 ÷ 4 = 0.75 on top'); ok(!/too few/.test((await says()).join(' ')), '3 ÷ 4: nothing is left over');
  ok(W[0].digits < W[W.length - 1].digits - 3, '3 ÷ 4: the last 0 is not there at the start');
  await open('0.9 × 0.6', 'col'); W = await walk(); ok(/^0\.9 × 0\.6/.test(W[0].top) && /0\.54/.test(W[W.length - 1].top), '0.9 × 0.6: its own sum on top');

  // Try it: the squares are empty, one right digit is "right. Keep going", a wrong one is red, all of them give the answer on top
  await open('46 + 27', 'col'); await press('Try it'); await p.waitForTimeout(200);
  ok(await p.evaluate(() => { const c = AwsajTK.live().slice(-1)[0]; return c.s.mode === 'manual' && !c.root.querySelector('.cm-ans'); }), 'Try it shows no answer');
  const note = () => p.evaluate(() => { const c = AwsajTK.live().slice(-1)[0]; return { n: c.s.note, bad: c.root.querySelectorAll('.cm-slot.bad').length, top: c.root.querySelector('.wy-eqn').innerText.replace(/\s+/g, ' ') }; });
  await press('3'); await press('Check'); let N = await note(); ok(/right. Keep going/.test(N.n) && !N.bad, `one right digit: "${N.n}", ${N.bad} red`);
  ok(await p.evaluate(() => { const r = AwsajTK.live().slice(-1)[0].root, a = r.querySelector('.wy-mode').getBoundingClientRect(), c = r.querySelector('.cm-pad').getBoundingClientRect(); return c.top >= a.bottom - 1; }), 'the number keys do not cover Show me and Try it');
  await press('8'); await press('Check'); N = await note(); ok(N.bad === 1 && /1 to fix/.test(N.n), `one wrong digit: "${N.n}", ${N.bad} red`);
  await p.evaluate(() => { const c = AwsajTK.live().slice(-1)[0], m = c._m; c.s.sel = Object.keys(c.s.marks).find(k => c.s.marks[k] === false); c.s.typed = 0; c.draw(); }); await press('7'); await press('Check'); N = await note(); ok(/All right/.test(N.n) && /73/.test(N.top), `all right: "${N.n}", ${N.top}`);
  // long division goes 1 on top, 4 under the 7, 3 left, 5 down
  await open('75 ÷ 4', 'col'); await press('Try it'); await p.waitForTimeout(200); for (const d of '1435832') await press(d); await press('3'); await press('3'); await press('Check'); N = await note(); ok(/All right/.test(N.n), `75 ÷ 4 typed in the order it is written: "${N.n}"`);

  await open('46 × 27', 'area'); W = await walk(); ok(['20 × 40', '20 × 6', '7 × 40', '7 × 6'].every(x => W.some(y => y.ask && y.t.includes(x + ' = ?'))), 'area 46 × 27: each part is asked');
  await open('75 ÷ 4', 'area'); S = await says(); ok(/20 = 80 is more than 75/.test(S[1]), 'area 75 ÷ 4: says why 10'); W = await walk(); ok(W.some(x => x.ask && /75 − 40 = \?/.test(x.t)), 'area 75 ÷ 4: asks what is left');
  await open('0.3 × 0.4', 'area'); S = await says(); ok(/10 × 10 = 100/.test(S.join(' ')) && /Tenths times tenths make hundredths/.test(S.join(' ')), 'area 0.3 × 0.4: 100 parts');
  for (const [s, r] of [['1.2 ÷ 0.4', '3'], ['1.5 ÷ 4', '0.375']]) { await open(s, 'area'); W = await walk(); ok(W[0].top.startsWith(s) && W[W.length - 1].top.endsWith(r), `area ${s}: its own sum on top (${W[W.length - 1].top})`); }
  await open('2/3 × 3/4', 'area'); W = await walk(); ok(W.some(x => x.ask && /3 × 4 = \?/.test(x.t)) && W.some(x => x.ask && /2 × 3 = \?/.test(x.t)), 'area 2/3 × 3/4: both counts are asked');
  await b.close(); console.log(`column_area_steps_test: ${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
