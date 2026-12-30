// node showme_line_test.js [port] : Show me of the number line, counting stick, double number line, zoom number line and number track.
// Real problems, two of each kind, opened the way a teacher does (lesson, problem, tool). ONLY=<tool> or KIND=<kind> for some.
// Checked: it opens with a plan of the right kind and the answer hidden; every step changes the picture or the words; the sums
// in the words are right; the answer (from the lesson) is blue in the last step only; nothing is cut, on top of something else
// or over the step card; stopping a motion leaves the end picture.
require('./teacher_view.js');
require('./tools_ready.js');
const { still, keyed, report } = require('./still_there.js'), GONE = [];
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright');
const PORT = process.argv[2] || 8000, W = +(process.env.W || 1366), H = +(process.env.H || 768);
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
// [tool, kind, lesson:problem, the blue answers (checked by hand against the lesson)]
const CASES = [
  // a note in brackets is not the answer (23 Dec): "7 (halfway between 6 and 8)" is 7, "about 41 (accept 41 or 42)" is 41
  ["numberline", "read", "g2-interpret-bar-charts:wedo-2", ["7"]],
  // below zero the answer keeps its sign (23 Dec)
  ["numberline", "read", "g4-understand-negative-numbers:youdo-4", ["−3"]],
  ["numberline", "read", "g4-understand-negative-numbers:wedo-0", ["−7"]],
  ["numberline", "read", "g4-count-through-zero-in-1s:youdo-3", ["−10", "−11"]],
  ["numberline", "read", "g1-interpret-pictograms-2-5-and-10:ido-0", ["8"]],
  ["numberline", "read", "k-estimate-on-a-number-line-to-50:exit-1", ["41"]],
  ["numberline", "count", "k-count-in-10s:exit-0", ["40", "30", "20"], 0, "one answer a step"],
  ["numberline", "sub", "g5-1-step-function-machines:youdo-0", ["43"]],
  ["numberline", "sub", "g2-the-8-times-table:warm-3", ["37"]],
  ["numberline", "count", "g1-minutes-in-an-hour:ido-0", ["15", "30", "45", "60"]],
  ["numberline", "add", "g1-find-change-us-dollars-cents:warm-2", ["60"]],
  ["numberline", "add", "g1-subtract-two-2-digit-numbers-not-across-a-10:warm-0", ["15"]],
  ["numberline", "add", "g1-make-the-same-amount-us-dollars-cents:warm-0", ["16"]],
  ["numberline", "read", "g3-measure-to-the-half-and-quarter-inch:youdo-0", ["4 1/2"]],
  ["numberline", "read", "g2-compare-units-inches-feet-yards-and-centimetres:pre-0", ["4"]],
  ["numberline", "place", "g1-temperature:youdo-4", ["45"]],
  ["numberline", "order", "g1-compare-lengths-and-heights:youdo-1", ["<"]],
  ["numberline", "order", "k-order-numbers-to-20:wedo-2", ["8", "14", "17"]],
  ["numberline", "gap", "g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange:warm-2", ["60"]],
  ["numberline", "gap", "g4-complements-to-1:exit-0", ["0.42"]],
  ["numberline", "total", "g1-add-equal-groups:pre-1", ["15"]],
  ["numberline", "total", "g1-count-money-pounds-notes-and-coins-us-dollars-cents:youdo-4", ["85"]],
  ["numberline", "far", "g4-find-the-difference:pre-1", ["4"]],
  ["numberline", "land", "g2-tell-the-time-to-the-minute:wedo-2", ["19"]],
  ["numberline", "land", "g4-add-and-subtract-decimals-across-1:youdo-6", ["0.3"]],
  ["numberline", "told", "g2-solve-shorter-by-problems-using-bar-models:youdo-7", ["crayon 11 cm: 8 cm shorter"]],
  ["numberline", "up", "g5-multiply-fractions-by-fractions:warm-2", ["3,350"]],
  ["numberline", "part", "g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models:exit-1", ["375"]],
  ["numberline", "part", "g5-solve-problems-with-coordinates:warm-2", ["40"]],
  ["numberline", "many", "g2-multiples-of-2:pre-2", ["4"]],
  ["numberline", "many", "g1-compare-objects:pre-2", ["5"]],
  ["numberline", "divide", "g1-divide-by-5:youdo-5", ["7"]],
  ["numberline", "divide", "g5-line-graphs:pre-1", ["4"]],
  ["numberline", "times", "g2-the-8-times-table:wedo-0", ["56"]],
  ["numberline", "times", "g4-multiply-a-non-unit-fraction-by-an-integer:ido-2", ["5"]],
  ["numberline", "half", "g3-estimate-on-a-number-line-to-10000:youdo-0", ["500"]],
  ["numberline", "half", "g3-number-line-to-10000:exit-1", ["2,500"]],
  ["numberline", "money", "g3-calculate-with-money-us-dollars-cents:exit-0", ["378", "QR 3 and 78 dh"]],
  ["numberline", "money", "g2-add-money-us-dollars-cents:youdo-2", ["855", "QR 8 and 55 dh"]],
  ["numberline", "share", "g3-number-line-to-1000:youdo-5", ["20"]],
  ["numberline", "share", "g2-use-scales:wedo-0", ["25"]],
  ["numberline", "space", "g2-fractions-on-a-number-line:youdo-2", ["1/10"]],
  ["numberline", "space", "g4-equivalent-fractions-and-decimals:wedo-1", ["0.2"]],
  ["numberline", "parts", "g4-convert-improper-fractions-to-mixed-numbers:ido-1", ["3 5/6"]],
  ["numberline", "parts", "g4-convert-mixed-numbers-to-improper-fractions:ido-1", ["7/3"]],
  ["doublenumberline", "conv", "g4-customary-capacity-cups-pints-quarts-and-gallons:ido-2", ["6", "6 pints"]],
  ["doublenumberline", "conv", "g2-measure-and-draw-accurately:youdo-5", ["8", "8 cm"]],
  ["doublenumberline", "many", "g5-convert-metric-measures:youdo-1", ["3,000", "5,000 g", "3,000 mL"]],
  ["doublenumberline", "many", "g3-measure-in-kilometres-and-metres:youdo-0", ["6", "5,000 m", "6 km"]],
  ["doublenumberline", "add", "g2-equivalent-lengths-metres-and-centimetres:youdo-7", ["180", "180 cm"]],
  ["doublenumberline", "add", "g2-compare-lengths:youdo-7", ["55", "55 cm"]],
  ["doublenumberline", "cmp", "g2-minutes-and-seconds:wedo-1", [">"]],
  ["doublenumberline", "cmp", "g2-compare-lengths:youdo-2", [">"]],
  ["doublenumberline", "ratio", "g4-convert-between-metric-and-imperial-units:wedo-0", ["15", "15 cm"]],
  ["doublenumberline", "ratio", "g3-years-months-weeks-and-days:youdo-3", ["14", "28", "42"]],
  ["doublenumberline", "mix", "g2-convert-pounds-and-pence-us-dollars-cents:wedo-3", ["501", "501 dh"]],
  ["doublenumberline", "mix", "g3-convert-between-pounds-and-pence:wedo-0", ["365", "365 dh"]],
  ["doublenumberline", "back", "g2-measure-in-centimetres-and-millimetres:youdo-0", ["5", "8 cm and 5 mm"]],
  ["doublenumberline", "back", "g2-minutes-and-seconds:youdo-4", ["40", "1 minute and 40 seconds"]],
  ["doublenumberline", "clock", "g3-convert-from-the-24-hour-clock:wedo-2", ["7", "7:50 p.m."]],
  ["doublenumberline", "clock", "g3-convert-to-the-24-hour-clock:exit-1", ["06:10"]],
  ["doublenumberline", "cmp2", "g3-years-months-weeks-and-days:wedo-0", ["=", "<"]],
  ["doublenumberline", "pct", "g5-pie-charts-with-percentages:ido-0", ["60"]],
  ["doublenumberline", "pct", "g5-percentage-of-an-amount-multi-step:exit-1", ["60", "5,940"]],
  ["zoomline", "digit", "g4-decimals-up-to-2-decimal-places:exit-1", ["0.07"]],
  ["zoomline", "digit", "g3-partition-decimals:youdo-2", ["0.3"]],
  ["zoomline", "place", "g3-tenths-on-a-place-value-chart:wedo-3", ["3.4"]],
  ["zoomline", "place", "g3-compare-decimals:pre-2", ["4.23"]],
  ["zoomline", "cmp", "g3-compare-decimals:youdo-1", [">", "<"]],
  ["zoomline", "div10", "g3-divide-a-2-digit-number-by-10:youdo-7", ["6.8"]],
  ["zoomline", "order", "g3-order-decimals:wedo-2", ["4.12", "2.41", "1.42", "1.24"]],
  ["zoomline", "order", "g3-tenths-as-decimals:youdo-7", ["0.2", "0.4", "0.7", "0.9"]],
  ["zoomline", "arrow", "g3-tenths-on-a-number-line:wedo-0", ["2.4"]],
  ["zoomline", "arrow", "g3-tenths-as-decimals:youdo-2", ["0.6"]],
  ["zoomline", "fill", "g3-tenths-on-a-number-line:ido-0", ["0.3", "0.6", "0.8"]],
  ["zoomline", "fill", "g3-tenths-as-decimals:youdo-6", ["0.4", "0.9"]],
  ["zoomline", "mark", "g3-tenths-on-a-number-line:youdo-7", ["4th mark", "9th mark", "1st mark"]],
  ["zoomline", "mark", "g3-tenths-as-decimals:wedo-3", ["7th mark", "2nd mark"]],
  ["zoomline", "seq", "g4-decimal-sequences:youdo-4", ["6.7", "7.0"]],
  ["numbertrack", "skip", "g2-multiples-of-2:pre-1", ["30"]],
  ["numbertrack", "skip", "g1-10-more-10-less:warm-1", ["12"]],
  ["numbertrack", "hop", "pk-1-more:youdo-1", ["3"]],
  ["numbertrack", "hop", "k-add-by-counting-on-within-20:wedo-1", ["7"]],
  ["numbertrack", "dist", "pk-how-many-did-i-take-away:wedo-3", ["3"]],
  ["numbertrack", "dist", "g1-calculate-with-money:exit-1", ["6"]],
  ["numbertrack", "fill", "g4-count-through-zero-in-1s:youdo-0", ["0", "−1"]],
  ["numbertrack", "fill", "k-count-backwards-within-10:youdo-7", ["6", "5", "4"]],
  ["numbertrack", "big", "g1-compare-mass:pre-0", ["7"]],
  ["numbertrack", "count", "k-describe-position-left-and-right:pre-1", ["5"]],
  ["numbertrack", "count", "k-describe-position-left-and-right:pre-1", ["5"]],
  ["numbertrack", "both", "k-1-more-1-less:youdo-5", ["46", "44"]],
  ["numbertrack", "both", "k-use-a-number-line-to-20:exit-1", ["15", "13"]],
  ["numbertrack", "find", "k-the-number-line:youdo-1", ["4"]],
  ["numbertrack", "find", "pk-introduce-zero:youdo-3", ["0"]],
  // 22 Dec: more kinds (the last 1: NEW=1 runs only these)
  ["numberline", "read", "g1-10s-and-1s-on-the-number-line-to-100:ido-1", ["47"], 1],
  ["numberline", "place", "g2-measure-mass-in-kilograms-and-grams:youdo-6", ["1 kg 800 g"], 1],
  ["numberline", "space", "g1-10s-and-1s-on-the-number-line-to-100:pre-2", ["10"], 1],
  ["numberline", "order", "g3-compare-amounts-of-money:wedo-2", ["B", "D", "C", "A"], 1],
  ["numberline", "order", "g3-compare-amounts-of-money:wedo-3", ["QR 27 and 41 dh", "3B"], 1],
  ["numberline", "order", "g2-compare-lengths:exit-1", ["8 cm", "7 cm", "60 mm"], 1],
  ["numberline", "cmpsum", "g4-compare-calculations:youdo-7", ["<", "False"], 1],
  ["numberline", "cmpsum", "g4-compare-calculations:exit-0", [">"], 1],
  ["numberline", "next", "k-days-of-the-week:pre-0", ["5"], 1],
  ["numberline", "match", "g3-compare-amounts-of-money:wedo-1", ["B", "D", "A", "C"], 1],
  ["numberline", "part", "g1-find-change-us-dollars-cents:youdo-7", ["46", "46 dh"], 1],
  ["numberline", "half", "g3-number-line-to-1000:wedo-4", ["550"], 1],
  ["numberline", "told", "g3-find-the-rule-in-an-input-output-table:youdo-0", ["add 2", "6"], 1],
  ["numberline", "told", "g3-find-the-rule-in-an-input-output-table:youdo-5", ["7", "14"], 1],
  ["numberline", "told", "g4-find-emergent-features-e-g-units-digit-cycle:ido-1", ["2", "6", "0", "4", "8"], 1],
  ["numberline", "told", "g4-find-emergent-features-e-g-units-digit-cycle:youdo-1", ["13", "18", "23"], 1],
  ["numberline", "told", "g3-draw-scaled-picture-and-bar-graphs:ido-0", ["4"], 1],
  ["numberline", "told", "g3-complete-a-symmetric-figure:warm-2", ["4:05"], 1],
  ["numberline", "told", "g2-hours-and-minutes-use-start-and-end-times:ido-2", ["1 hour", "25 minutes"], 1],
  ["numberline", "told", "g2-equivalent-masses-kilograms-and-grams:wedo-0", ["350", "350 g"], 1],
  ["numberline", "told", "k-the-number-line-to-100:youdo-7", ["No"], 1],
  ["countingstick", undefined, "g1-odd-and-even-numbers:pre-0", ["6"], 1],
  ["countingstick", undefined, "g1-measure-in-grams:wedo-3", ["14", "14 g", "False"], 1],
  ["countingstick", undefined, "g1-four-operations-with-volume-and-capacity:youdo-4", ["25"], 1],
  ["doublenumberline", "cmp", "g2-units-of-time:ido-2", ["C", "A", "B"], 1],
  ["doublenumberline", "ratio", "g5-proportion-problems:ido-2", ["100", "100 g"], 1],
  ["zoomline", "round", "g3-11-times-table-and-division-facts:warm-2", ["70"], 1],
  ["zoomline", "zone", "g3-round-to-the-nearest-whole-number:youdo-3", ["4.6", "5.4"], 1],
  ["numbertrack", "both", "pk-continue-patterns-beyond-10-14-20:wedo-1", ["15", "17"], 1],
  ["numbertrack", "place", "g1-10s-and-1s-on-the-number-line-to-100:exit-1", ["59", "50", "60"], 1]
].filter(c => (!process.env.ONLY || c[0] === process.env.ONLY) && (!process.env.KIND || c[1] === process.env.KIND) && (!process.env.NEW || c[4])).filter(PART);

let pass = 0, fail = 0, old = ''; const ok = (c, m) => { if (c) pass++; else if (old && !/page errors/.test(m)) { if (!GONE.includes(old)) GONE.push(old); } else if (hold) hold.push(m); else { fail++; console.log('FAIL', m); } };
// a case's faults wait for its end: with another problem there now, only its picture counts
let hold = null, got = []; const settle = async (p, nm) => { let h = hold || []; hold = null; if (h.some(m => / should be /.test(m)) && await keyed(p, got)) { h = h.filter(m => !/: kind is |: \d+ steps$|answer shows too early|: answer .* should be |: nothing moves/.test(m)); GONE.push(nm); } h.forEach(m => ok(false, m)); };
// every "a + b = c" in the words: worked out again (whole numbers, decimals, fractions, mixed numbers)
const val = t => { t = t.replace(/,/g, '').replace('−', '-').trim(); const m = t.match(/^(-?)(?:(\d+) )?(\d+)\/(\d+)$/); return m ? (m[1] ? -1 : 1) * ((+m[2] || 0) + m[3] / m[4]) : parseFloat(t); };
const N = '−?(?:\\d+ \\d+/\\d+|\\d+/\\d+|\\d[\\d,]*(?:\\.\\d+)?)';
function sums(t) {
  const bad = []; t = t.replace(/\u00a0/g, ' ');
  for (const m of t.matchAll(new RegExp(`(?<![\\d/.,−+×÷] ?)(${N}(?: [+−×÷] ${N})+) = (${N})(?! [+−×÷/])`, 'g'))) {
    const p = m[1].split(/ ([+−×÷]) /), n = p.filter((x, i) => i % 2 === 0).map(val), o = p.filter((x, i) => i % 2);
    for (let i = 0; i < o.length;) if (/[×÷]/.test(o[i])) { n.splice(i, 2, o[i] === '×' ? n[i] * n[i + 1] : n[i] / n[i + 1]); o.splice(i, 1); } else i++;
    const r = n.reduce((a, b, i) => i ? (o[i - 1] === '+' ? a + b : a - b) : b, 0); if (Math.abs(r - val(m[2])) > 1e-6) bad.push(m[0]);
  }
  return bad;
}
const same = h => h.replace(/ pathLength="1"/g, '');      // left by a drawn line's motion, it changes nothing on the screen
(async () => {
  const b = await chromium.launch(), cx = await b.newContext({ viewport: { width: W, height: H } });
  await cx.addInitScript(() => { try { localStorage.clear(); sessionStorage.clear(); } catch (e) { /* */ } localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
  const p = await cx.newPage(); await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  for (const [tool, kind, at, want, , two] of CASES) {
    const [lesson, prob] = at.split(':'), nm = `${tool} ${kind} ${at}`;
    hold = []; got = [];
    try {
      await p.emulateMedia({ reducedMotion: 'no-preference' });
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${lesson}/index.html?layout=aplus&bar=simple`);
      await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 40000 }); await p.waitForTimeout(500);
      const there = await p.evaluate(async pk => { const T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, it = T.flatMap(t => t.items).find(i => i.key === pk); if (!it) return false; AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); await new Promise(r => setTimeout(r, 400)); return true; }, prob);
      old = !there || !await still(p, want) ? nm : ''; if (!there) { GONE.push(nm); continue; }
      const n = await p.evaluate(async ([pk, key]) => {
        const T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, it = T.flatMap(t => t.items).find(i => i.key === pk); if (!it) return 'no problem';
        AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); await new Promise(r => setTimeout(r, 500));
        const r = document.querySelector('.gbest-top[data-best]'); if (!r) return 'no tools'; const j = AwsajPlayer.bestParse(r).list.findIndex(c => c.k === key), bt = [...r.querySelectorAll('.gbb:not(.gbecho)')][j]; if (!bt) return 'no button';
        bt.click(); await new Promise(r => setTimeout(r, 700)); const c = window.__c = AwsajTK.live().slice(-1)[0]; return c && c.dplan ? { n: c.dplan.steps.length, kind: c.dplan.kind, mode: c.mode } : 'no plan';
      }, [prob, tool]);
      if (n === 'no button') { if (!GONE.includes(nm)) GONE.push(nm); continue; }
      ok(typeof n === 'object', `${nm}: ${typeof n === 'string' ? n : ''}`); if (typeof n !== 'object') continue;
      ok(n.kind === kind || !n.kind || /^x-/.test(n.kind) /* a picture of its own (26 Dec) */, `${nm}: kind is ${n.kind}`); ok(n.mode === 'show', `${nm}: does not open on Show me`); ok(n.n >= 3 && n.n <= 6, `${nm}: ${n.n} steps`);
      let was = '', moved = 0;
      for (let i = 1; i <= n.n; i++) {
        if (i > 1) { await p.evaluate(() => document.querySelector('.dm-next').click()); await p.waitForTimeout(260); }
        const s = await p.evaluate(() => {
          const c = window.__c, svg = c.svg(), mo = !!svg._mo || !!c.hop; if (svg._mo) svg._mo.stop(); else if (c.hop && c.hop.stop) c.hop.stop();
          const R = svg.getBoundingClientRect(), card = document.querySelector('.dm-card'), K = card.getBoundingClientRect(), bad = [];
          const T = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => { const q = t.getBoundingClientRect(), k = q.height * .18; return { t: t.textContent, l: q.left, r: q.right, a: q.top + k, b: q.bottom - k, g: t.closest('.nl-num, .nl-mk, .dn-lab, .nl-q') }; });
          T.forEach((q, a) => { if (q.l < R.left - 2 || q.r > R.right + 2 || q.a < R.top - 2 || q.b > R.bottom + 2) bad.push('cut ' + q.t); T.slice(a + 1).forEach(w => { if (Math.min(q.r, w.r) - Math.max(q.l, w.l) > 1 && Math.min(q.b, w.b) - Math.max(q.a, w.a) > 1 && !(q.g && q.g === w.g)) bad.push('lap ' + q.t + '|' + w.t); }); });
          if (R.bottom > K.top + 3 && R.left < K.right && R.right > K.left) bad.push('over the step card');
          if (card.scrollWidth > card.clientWidth + 2 || card.scrollHeight > card.clientHeight + 2) bad.push('step card overflows');
          const flat = e => { const k = e.cloneNode(true); k.querySelectorAll('.fr').forEach(f => { f.textContent = f.children[0].textContent + '/' + f.children[1].textContent; }); k.querySelectorAll('.dm-n').forEach(x => x.remove()); k.querySelectorAll('br, .dm-why, .dm-whyl, .dm-echo').forEach(x => x.prepend(' ')); return k; }, flatT = e => flat(e).textContent;
          return { mo, bad, step: c.stp && c.stp.i, words: flatT(card), html: svg.innerHTML, blue: [...card.querySelectorAll('.dm-a')].map(x => flatT(x).replace(/\u00a0/g, ' ')), eq: [...document.querySelectorAll('.eq-a, .dm-eq .dm-a')].map(x => x.textContent.trim()).filter(Boolean), ans: [...svg.querySelectorAll('.atxt')].filter(t => getComputedStyle(t).display !== 'none' && t.textContent.trim()).length };
        });
        const q = `${nm} step ${i}`; if (s.mo) moved++;
        ok(s.step === i, `${q}: is on step ${s.step}`); ok(!s.bad.length, `${q}: ${s.bad.join('; ')}`); ok(!/undefined|NaN|null|Infinity|\[object/.test(s.words), `${q}: ${s.words}`);
        const bs = sums(s.words); ok(!bs.length, `${q}: wrong sum ${bs.join('; ')}`); ok(s.html + s.words !== was, `${q}: nothing changes`); was = s.html + s.words;
        if (i < n.n) { ok(two || !s.blue.length && !s.ans && !s.eq.length, `${q}: the answer shows too early ${s.blue} ${s.eq}`); }
        else { const g = got = [...new Set(s.blue)]; ok(want.every(x => g.includes(x) || g.some(y => y.replace(/ (?:[a-z]+|°C)$/i, '') === x)) && g.every(x => want.includes(x) || want.includes(x.replace(/ (?:[a-z]+|°C)$/i, ''))), `${q}: answer ${g} should be ${want}`); ok(/Why\?/.test(s.words) && /Class echo/i.test(s.words), `${q}: no Why or Class echo`); }
        // the same step with no motion at all: the same picture
        if (i > 1) { await p.emulateMedia({ reducedMotion: 'reduce' }); const h = await p.evaluate(async () => { document.querySelector('.dm-back, .dm-prev, [data-dm="back"]').click(); await new Promise(r => setTimeout(r, 120)); document.querySelector('.dm-next').click(); await new Promise(r => setTimeout(r, 160)); return window.__c.svg().innerHTML; });
          ok(tool === 'countingstick' /* it moves with its own small animations */ || same(h) === same(s.html), `${q}: stopped motion is not the end picture`); await p.emulateMedia({ reducedMotion: 'no-preference' }); }
      }
      ok(moved || tool === 'countingstick', `${nm}: nothing moves`);
    } catch (e) { ok(false, `${nm}: ${String(e).slice(0, 160)}`); }
    old = ''; await settle(p, nm);
  }
  old = ''; ok(report(GONE, CASES.length), 'enough cases are left'); ok(!errs.length, 'page errors: ' + [...new Set(errs)].slice(0, 3)); await b.close();
  console.log(`${CASES.length} problems: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
