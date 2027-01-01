/* node ask_says_test.js [port]   Audit #62 and #63 (25 Dec):
   1 a question in Show me does not say its own answer ("3 of the 4 equal parts are shaded: ?", "3 + 2 = 5. 3/7 + 2/7 = ?"),
     and a fair question keeps its numbers (6 − 0 = ?, "The last number is 3. There are ?")
   2 a short screen (1280 x 640): with the step card beside the picture, Next step and Play steps stay in sight on every step.
   Real lessons and their own Best tools. Needs a server on the repo (python3 -m http.server 8977). */
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright'), B = `http://127.0.0.1:${process.argv[2] || 8977}`;
let good = 0, bad = 0; const ok = (c, m) => { c ? good++ : (bad++, console.log('  FAIL ' + m)); };
// [lesson, problem, tool, words a question must have, words no question may have]
const SAYS = [
  ['g1-recognise-three-quarters', 'pre-2', 'fractionbar', '? of the ? equal parts are shaded', '2 of the 4'],
  ['g2-subtract-fractions', 'pre-0', 'fractionbar', '3 + 2 = ?', '3 + 2 = 5'],
  ['g3-equivalent-fractions-on-a-number-line', 'ido-0', 'fractionlines', '? twelfths', '8 twelfths'],
  ['g1-divide-by-5', 'wedo-0', 'countingstick', '? jumps of 5 make 25', '5 jumps of 5'],
  ['g3-11-times-table-and-division-facts', 'exit-0', 'countingstick', '27 … ?', '… 90'],
  ['g4-find-fractions-equivalent-to-a-non-unit-fraction', 'ido-2', 'fractionbar', '? fourteenths', '6 fourteenths'],
  ['g1-compare-numbers', 'pre-2', 'compare', '14 is ? than 20', '14 is less'],
  ['g1-compare-lengths-and-heights', 'ido-0', 'unitmeasure', '7 ? 10', '<'],
  ['g3-count-squares', 'warm-3', 'column', '6 − 0 = ?', null],
  ['pk-composition-of-1-2-and-3', 'warm-2', 'countmat', 'The last number is 3. There are ?', null]
];
const SHORT = [['g4-mental-strategies', 'youdo-6', 'column'], ['g5-short-division', 'youdo-5', 'column'], ['g5-short-division', 'youdo-3', 'areamodel'], ['g1-add-equal-groups', 'wedo-2', 'array']];
(async () => {
  const br = await chromium.launch();
  const open = async (w, h, L, q, k) => {
    const c = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: 'reduce' }), p = await c.newPage(); p.on('pageerror', e => ok(false, `${L}: page error ${e.message}`));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(`${B}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready, null, { timeout: 60000 }); await p.waitForTimeout(500);
    const at = await p.evaluate(async ([q, k]) => {
      const P = AwsajPlayer, W = ms => new Promise(r => setTimeout(r, ms)), N = AwsajNav.toc, T = typeof N === 'function' ? N() : N; P.guide(true);
      const it = T.flatMap(t => t.items).find(i => i.key === q && i.slide != null); P.nav.go(it.slide, it.pick != null ? it.pick : -1); await W(600);
      const row = document.querySelector('.gbest-top[data-best]'), i = P.bestParse(row).list.findIndex(x => (P.toolSwap(Object.assign({}, x)) || x).k === k); if (i < 0) return -1;
      row.querySelectorAll('.gbb:not(.gbecho)')[i].click(); return i;
    }, [q, k]);
    if (at < 0) return [c, null];
    await p.waitForFunction(() => window.AwsajTK && AwsajTK.live().length); await p.waitForTimeout(900); return [c, p];
  };
  const walk = async p => {
    const out = [];
    for (let i = 0; i < 60; i++) {
      const o = await p.evaluate(() => {
        const r = AwsajTK.live().pop().root, d = r.querySelector('.wy-dm'), seen = e => { const x = e.getBoundingClientRect(), t = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2); return !!t && e.contains(t); };
        const n = d.querySelector('.dm-next'), y = d.querySelector('.dm-play'), k = d.querySelector('.dm-card');
        return { ask: k.classList.contains('ask'), t: d.querySelector('.dm-t').innerText.replace(/\s+/g, ' ').replace(/ ([.,:])/g, '$1').trim(), next: n.dataset.dm, seen: seen(n) && (!y || seen(y)) };
      });
      out.push(o); if (o.next !== 'next') break;
      await p.evaluate(() => AwsajTK.live().pop().root.querySelector('.wy-dm .dm-next').click()); await p.waitForTimeout(120);
    }
    return out;
  };
  for (const [L, q, k, has, not] of SAYS) {
    const [c, p] = await open(1366, 768, L, q, k); ok(p, `${L} ${q}: ${k} is a Best tool`);
    if (p) { const a = (await walk(p)).filter(x => x.ask).map(x => x.t); ok(a.some(t => t.includes(has)), `${L} ${q} ${k}: asks "${has}": ${a.join(' / ')}`); if (not) ok(!a.some(t => t.includes(not)), `${L} ${q} ${k}: does not say "${not}": ${a.join(' / ')}`); }
    await c.close();
  }
  for (const [L, q, k] of SHORT) {
    const [c, p] = await open(1280, 640, L, q, k); ok(p, `${L} ${q}: ${k} is a Best tool`);
    if (p) { const s = await walk(p), h = s.filter(x => !x.seen); ok(s.length > 2 && !h.length, `${L} ${q} ${k}: buttons in sight, hidden on: ${h.map(x => x.t.slice(0, 40)).join(' / ')}`); }
    await c.close();
  }
  await br.close(); console.log(`${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
