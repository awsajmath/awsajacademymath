/* Show me on the array family (Tim, 22 Dec: "Any tool flagged as best for a certain type of problem must be able to work
   through that problem"). Real problems, the real way in: open the lesson, go to the problem, tap the tool.
   node lessons/_kit/handoff/team/tests/showme_arr_test.js [port] ; ONLY=<tool> for one tool ; needs a server at the repo root
   Each row: lesson, problem, kind, a number of the lesson's answer. Checked on each: a plan of 3 to 5 steps (2 to 6 allowed), every sum in the
   words right, the answer (blue) not shown before the last working step, the lesson's answer shown at the end, nothing cut
   off or on top of something else, no page errors. MOTION rows: Back / Next in the middle of a move leaves the still picture. */
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright');
const port = process.argv[2] || 8998, only = process.env.ONLY;
const S = {
  array: [
    ['g3-multiply-by-1-and-0', 'ido-2', 'mul', '15'], ['g4-add-to-a-mixed-number', 'warm-2', 'mul', '24'], ['g1-make-equal-groups-sharing', 'youdo-0', 'div', '2'],
    ['g4-efficient-division', 'warm-1', 'div', '7'], ['g2-non-unit-fractions-of-a-set-of-objects', 'exit-1', 'frac', '10'], ['g1-find-a-third', 'wedo-2', 'frac', '4'],
    ['g4-compare-and-order-numbers-to-1000000', 'warm-2', 'words', '20'], ['g4-calculate-angles-on-a-straight-line', 'warm-2', 'words', '28'], ['g1-add-equal-groups', 'ido-0', 'add', '18'],
    ['g1-use-arrays', 'pre-0', 'add', '15'], ['g5-area-of-any-triangle', 'youdo-2', 'tell', '3'], ['g2-partition-a-rectangle-into-rows-and-columns-of-squares', 'pre-0', 'tell', '6'],
    ['g1-introduce-the-multiplication-symbol', 'youdo-5', 'miss', '2'], ['g3-correspondence-problems', 'youdo-4', 'miss', '3'], ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'youdo-2', 'turn', '36'],
    ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'youdo-7', 'turn', '35'], ['g5-find-the-area-of-a-rectangle-with-fractional-side-lengths', 'pre-0', 'area', '12'], ['g5-area-of-a-right-angled-triangle', 'pre-0', 'area', '24'],
    ['g3-factor-pairs', 'youdo-1', 'all', '8'], ['k-make-arrays', 'youdo-5', 'rows', '6']],
  equalgroups: [
    ['g2-how-many-ways', 'youdo-6', 'mul', '20'], ['g3-7-times-table-and-division-facts', 'ido-1', 'mul', '30'], ['g2-divide-by-4', 'warm-1', 'words', '5'],
    ['pk-sharing', 'ido-1', 'words', '10'], ['g1-divide-by-2', 'wedo-1', 'words', '7'], ['g2-divide-by-3', 'youdo-5', 'words', '6'],
    ['g1-the-5-times-table', 'pre-2', 'add', '15'], ['g1-introduce-the-multiplication-symbol', 'wedo-2', 'add', '18'], ['g1-interpret-pictograms-2-5-and-10', 'wedo-0', 'tell', '25'],
    ['g1-make-equal-groups', 'wedo-3', 'tell', '10'], ['g1-find-a-quarter', 'exit-0', 'words', '4'], ['g2-unit-fractions-of-a-set-of-objects', 'exit-0', 'words', '4'],
    ['g2-make-decisions', 'warm-1', 'words', '9'], ['g1-draw-pictograms-2-5-and-10', 'pre-2', 'words', '2'], ['k-unitising', 'ido-1', 'skip', '20'],
    ['g2-multiples-of-2', 'ido-0', 'skip', '20'], ['g5-fractions-as-division', 'warm-2', 'frac', '9'], ['g5-solve-problems-with-two-unknowns', 'youdo-1', 'div', '16'],
    ['g1-find-three-quarters', 'youdo-5', 'words', '9'], ['g2-link-multiplication-and-division', 'wedo-0', 'turn', '2']],
  areamodel: [
    ['g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model', 'wedo-2', 'mul', '1311'], ['g5-metric-measures', 'warm-0', 'mul', '72'], ['g4-efficient-division', 'wedo-3', 'div', '117'],
    ['g4-divide-a-4-digit-number-by-a-1-digit-number', 'ido-0', 'div', '2132'], ['g5-multiply-fractions-by-fractions', 'youdo-6', 'frac', '15'], ['g5-area-of-a-parallelogram', 'pre-2', 'miss', '4'],
    ['g3-area-as-multiplication', 'exit-1', 'area', '72']],
  factorpairs: [
    ['g4-factors', 'ido-1', 'all', '28'], ['g5-factors', 'ido-1', 'all', '18'], ['g4-common-factors', 'youdo-7', 'common', '15'],
    ['g5-primes-to-100', 'wedo-0', 'prime', '9'], ['g3-use-factor-pairs', 'wedo-0', 'split', '24'], ['g5-factors', 'pre-0', 'mul', '24'],
    ['g4-factors', 'youdo-4', 'factor', '56'], ['g3-use-factor-pairs', 'youdo-2', 'miss', '6']],
  sharemat: [
    ['g4-multi-step-word-problems-divide-and-interpret-the-remainder', 'youdo-2', 'words', '1'], ['g4-subtract-fractions', 'pre-2', 'words', '3'], ['g2-divide-by-4', 'youdo-0', 'words', '5'],
    ['g2-divide-by-8', 'youdo-0', 'words', '3'], ['g4-calculate-a-fraction-of-a-quantity', 'wedo-0', 'words', '8'], ['g2-non-unit-fractions-of-a-set-of-objects', 'youdo-2', 'words', '8'],
    ['g1-find-a-half', 'ido-2', 'words', '9'], ['g1-find-a-half', 'youdo-1', 'words', '5'], ['g1-doubling-and-halving', 'exit-1', 'words', '7'],
    ['k-find-a-half-of-a-quantity', 'youdo-0', 'words', '2'], ['pk-explore-even-and-odd', 'ido-1', 'pairs', '2'], ['pk-explore-grouping', 'wedo-2', 'group', '2'],
    ['k-make-equal-groups-sharing', 'youdo-6', 'share', '4'], ['k-recognise-a-half-of-a-quantity', 'youdo-6', 'fair', '3'], ['g2-odd-and-even-numbers', 'youdo-5', 'add', '5'],
    ['k-find-a-quarter-of-a-quantity', 'youdo-5', 'words', '2'], ['g1-find-the-whole', 'wedo-1', 'whole', '8'], ['k-find-a-half-of-a-quantity', 'youdo-6', 'frac', '4'],
    ['g1-find-a-quarter', 'youdo-6', 'tell', '8'], ['g1-divide-by-10', 'youdo-7', 'div', '10']],
  fracamount: [
    ['g5-fraction-of-an-amount-find-the-whole', 'youdo-0', 'words', '36'], ['g5-fraction-of-an-amount', 'wedo-2', 'words', '343']],
  grid: [
    ['g4-read-and-interpret-timetables', 'warm-1', 'words', '36'], ['g4-read-and-interpret-tables', 'warm-1', 'words', '20'], ['g3-count-squares', 'youdo-1', 'count', '10'],
    ['g3-area-as-multiplication', 'exit-0', 'count', '30'], ['g3-calculate-the-perimeter-of-rectilinear-shapes', 'youdo-2', 'perim', '32'], ['g3-perimeter-of-rectilinear-shapes', 'youdo-0', 'perim', '14'],
    ['g3-make-shapes', 'ido-1', 'compare', '6'], ['g5-area-and-perimeter', 'youdo-6', 'words', '9'], ['g4-area-of-compound-shapes', 'youdo-0', 'split', '36'],
    ['g5-angles-in-a-triangle', 'warm-2', 'words', '28'], ['g2-multiples-of-10', 'warm-1', 'mul', '12'], ['g5-area-of-a-triangle-counting-squares', 'ido-2', 'half', '8'],
    ['g4-perimeter-of-rectilinear-shapes', 'wedo-1', 'miss', '5'], ['g4-area-of-rectangles', 'wedo-2', 'both', ''], ['g2-estimate-on-a-number-line-to-1000', 'warm-2', 'words', '12'],
    ['g4-extend-growing-shape-patterns', 'exit-0', 'grow', '11'], ['g5-area-of-a-right-angled-triangle', 'wedo-0', 'tri', '9'], ['g4-estimate-area', 'ido-2', 'estimate', '2900'],
    ['g3-partition-shapes-into-equal-areas', 'ido-1', 'parts', '4'], ['g3-make-shapes', 'wedo-0', 'shade', '11']],
  geoboard: [
    ['g2-draw-polygons', 'pre-0', 'sides', '3'], ['k-understand-17-18-and-19', 'warm-1', 'sides', '3'], ['g3-calculate-the-perimeter-of-rectilinear-shapes', 'youdo-0', 'perim', '20'],
    ['g3-perimeter-of-a-rectangle', 'youdo-1', 'perim', '26'], ['k-recognise-and-name-2d-shapes', 'ido-0', 'name', '3'], ['g2-draw-polygons', 'wedo-2', 'name', '5'],
    ['g3-count-squares', 'wedo-1', 'count', '9'], ['g1-10s-and-1s-on-the-number-line-to-100', 'warm-0', 'pick', ''], ['g3-count-squares', 'wedo-2', 'compare', '6'],
    ['pk-identify-and-name-circles-and-triangles', 'youdo-3', 'draw', '3'], ['g2-right-angles', 'wedo-1', 'angles', '2'], ['g3-quadrilaterals', 'wedo-2', 'claim', '4'],
    ['g5-area-of-a-triangle-counting-squares', 'youdo-4', 'half', '16'], ['g5-powers-of-10', 'warm-3', 'symmetry', '4'], ['g5-area-and-perimeter', 'ido-0', 'both', ''],
    ['g5-area-of-a-right-angled-triangle', 'youdo-0', 'tri', '4'], ['g3-draw-2-d-shapes-on-a-grid', 'ido-0', 'plot', '4'], ['g2-parallel-and-perpendicular', 'ido-0', 'lines', ''],
    ['g3-make-shapes', 'youdo-1', 'shade', '9'], ['g5-classify-two-dimensional-figures-in-a-hierarchy', 'ido-0', 'names', '']],
};
const MOTION = { array: 0, equalgroups: 0, areamodel: 0, factorpairs: 0, sharemat: 0, fracamount: 0, grid: 1, geoboard: 1 };
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
// "3 + 4 = 7", "5 × 6 = 30", "17 ÷ 5 = 3 R 2": right?
const sums = t => { const bad = []; t.replace(/\d+\s*\/\s*\d+|½/g, 'x').replace(/(\d),(?=\d{3})/g, '$1').replace(/(?<![\d/.×÷+−=?]\s?)((?:\d+(?:\s*[+−×÷]\s*))+\d+)\s*=\s*(\d+)(?!\s*[/\d×÷+−])(?:\s*R\s*(\d+)|,?\s*(\d+) left)?/g, (m, l, r, q) => {
   const js = l.replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-'), v = Function('return ' + js)(); if (q ? !/^\d+\/\d+$/.test(js.replace(/\s/g, '')) || Math.floor(v) !== +r : Math.abs(v - r) > 1e-9) { if (!(js.includes('/') && Math.floor(v) === +r)) bad.push(m); } return m; }); return bad; };
(async () => {
  const b = await chromium.launch();
  const open = async (lesson, motion) => { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, reducedMotion: motion ? 'no-preference' : 'reduce' });
    await ctx.addInitScript(() => { try { localStorage.clear(); } catch (e) {} localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(String(e))); await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(`http://127.0.0.1:${port}/lessons/${lesson}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 40000 }); await p.waitForTimeout(700); return { p, ctx }; };
  const tap = (p, pk, key) => p.evaluate(async ([pk, key]) => { try { window.AwsajPlayer.guide(true); } catch (e) {} const T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, it = T.flatMap(t => t.items).find(i => i.key === pk); if (!it) return 'no problem';
    window.AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); await new Promise(r => setTimeout(r, 600)); const r = document.querySelector('.gbest-top[data-best]'); if (!r) return 'no tools'; const j = window.AwsajPlayer.bestParse(r).list.findIndex(c => c.k === key), bt = [...r.querySelectorAll('.gbb:not(.gbecho)')][j]; if (!bt) return 'no button';
    bt.click(); await new Promise(r => setTimeout(r, 800)); window.__c = window.AwsajTK.live().slice(-1)[0]; return window.__c && window.__c.dplan ? window.__c.dplan.steps.length : 'no plan'; }, [pk, key]);
  const look = p => p.evaluate(() => { const c = window.__c, svg = c.svg(), R = svg.getBoundingClientRect(), bad = [], card = document.querySelector('.dm-card'), q = card.cloneNode(true); q.querySelectorAll('.dm-n').forEach(x => x.remove()); q.querySelectorAll('.fr').forEach(x => x.replaceWith(` ${[...x.children].map(y => y.textContent).join('/')} `)); q.querySelectorAll('br').forEach(x => x.replaceWith(' . ')); q.querySelectorAll('.dm-whyl, .dm-echo').forEach(x => x.prepend(' . '));
    const T = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim() && getComputedStyle(t).display !== 'none').map(t => { const r = t.getBoundingClientRect(), k = r.height * 0.18; return { t: t.textContent, l: r.left, r: r.right, a: r.top + k, b: r.bottom - k }; });
    T.forEach((x, i) => { if (x.l < R.left - 2 || x.r > R.right + 2 || x.a < R.top - 2 || x.b > R.bottom + 2) bad.push('cut off: ' + x.t); T.slice(i + 1).forEach(y => { if (Math.min(x.r, y.r) - Math.max(x.l, y.l) > 1 && Math.min(x.b, y.b) - Math.max(x.a, y.a) > 1) bad.push(`on top: ${x.t} and ${y.t}`); }); });
    if (card.scrollHeight > card.clientHeight + 2 && getComputedStyle(card).overflow === 'hidden') bad.push('words cut off');
    return { bad, blue: !!card.querySelector('.dm-a') || [...svg.querySelectorAll('.atxt')].some(t => getComputedStyle(t).display !== 'none'), text: q.textContent.replace(/\s+/g, ' '), all: card.textContent + ' ' + T.map(x => x.t).join(' '), w: R.width, h: R.height }; });
  for (const key of Object.keys(S)) { if (only && only !== key) continue; const f0 = fail, p0 = pass;
    for (const [lesson, pk, kind, ans] of S[key]) { const nm = `${key} ${kind} ${lesson} ${pk}`, { p, ctx } = await open(lesson);
      try { const n = await tap(p, pk, key); ok(typeof n === 'number' && n >= 2 && n <= 6, `${nm}: ${n} steps`); if (typeof n !== 'number') { await ctx.close(); continue; }
        // two answers (area and perimeter, a and b, true or false for each) come one at a time
        const two = /both|miss|multi|tell|all|area|compare|side|parts/.test(kind); let last;
        for (let i = 1; i <= n; i++) { if (i > 1) { await p.evaluate(() => document.querySelector('.dm-next').click()); await p.waitForTimeout(120); } last = await look(p);
          ok(!last.bad.length, `${nm} step ${i}: ${last.bad.join('; ')}`); const s = sums(last.text); ok(!s.length, `${nm} step ${i}: wrong sum ${s.join('; ')}`); if (i < n && !two) ok(!last.blue, `${nm} step ${i}: the answer shows too early`); }
        ok(last.blue, `${nm}: no blue answer at the end`); if (ans) ok(last.all.replace(/(\d),(?=\d{3})/g, '$1').match(/\d+/g).includes(ans), `${nm}: the answer ${ans} is not shown at the end`);
        ok(/Why\?/.test(last.all) && /Class echo/.test(last.all), `${nm}: no Why or Class echo`); ok(!p.errs.length, `${nm}: ${p.errs[0]}`);
      } catch (e) { ok(false, `${nm}: ${String(e).slice(0, 160)}`); } await ctx.close(); }
    { const [lesson, pk] = S[key][MOTION[key]], { p, ctx } = await open(lesson, true), n = await tap(p, pk, key);
      for (let i = 2; i <= n; i++) { const r = await p.evaluate(async () => { document.querySelector('.dm-next').click(); await new Promise(r => setTimeout(r, 220)); const h = window.__c.hop; if (h && h.stop) h.stop(); await new Promise(r => setTimeout(r, 60)); const s = window.__c.svg(); return { run: s.getAnimations({ subtree: true }).filter(a => a.playState === 'running').length, extra: s.querySelectorAll('.mo-x').length }; });
        ok(!r.run && !r.extra, `${key} motion ${lesson} ${pk} step ${i}: stop leaves ${r.run} moving, ${r.extra} extra`); } ok(!p.errs.length, `${key} motion: ${p.errs[0]}`); await ctx.close(); }
    console.log(`${key}: ${S[key].length} problems, ${pass - p0} passed, ${fail - f0} failed`); }
  await b.close(); console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
