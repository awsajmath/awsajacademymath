// The Column method on every problem that adds, subtracts, multiplies or divides, and the Area model on every problem that multiplies or
// divides (Ana, 29 Dec 2026: "That tool should always be available for any of those 4"). player/tk/always.js reads the sum and adds the tool.
//   node always_tools_test.js [--node] [lesson ...]        --node: only the reading of sums, no browser        (starts its own small server; under a minute)
require('./teacher_view.js');
const http = require('http'), fs = require('fs'), path = require('path'), ROOT = path.resolve(__dirname, '..', '..', '..', '..', '..'), LES = path.join(ROOT, 'lessons');
const A = require(path.join(LES, 'player/tk/always.js')), { T, words } = require(path.join(LES, 'sheet/types.js'));
let ok = 0, bad = 0; const is = (c, w, x) => { if (c) ok++; else { bad++; console.log('FAIL', w, x === undefined ? '' : JSON.stringify(x)); } };
const sum = c => !c ? '' : c.nums ? c.nums.join(' + ') : c.mode === 'divide' ? `${c.area} ÷ ${c.b}` : `${c.a} ${{ '+': '+', '-': '−', x: '×', '÷': '÷' }[c.op || 'x']} ${c.b}`;

// words, printed answer -> the sum in the Column method, in the Area model
[['24 + 13 = ?', '', '24 + 13', ''], ['302 − 47 =', '', '302 − 47', ''], ['6 × 4 = ?', '', '6 × 4', '6 × 4'], ['96 ÷ 4 =', '', '96 ÷ 4', '96 ÷ 4'], ['12 + 9 + 30 = ?', '', '12 + 9 + 30', ''],
  ['? + 5 = 9', '4', '9 − 5', ''], ['? × 7 = 56', '8', '56 ÷ 7', '56 ÷ 7'], ['(3 + 5) × 4 =', '32', '3 + 5', '8 × 4'], ['2.45 + 1.3 =', '', '2.45 + 1.3', ''], ['1.2 ÷ 0.4 =', '3', '12 ÷ 4', '12 ÷ 4'], ['1.5 ÷ 3 = ?', '0.5', '1.5 ÷ 3', '15 ÷ 3'],
  ['Subtract the money. QR 5 and 50 dh − QR 2 and 10 dh = QR and dh', 'QR 3 and 40 dh', '5.50 − 2.10', ''], ['What is 10 less than 44?', '34', '44 − 10', ''], ['What is 10 times the size of 264?', '2,640', '264 × 10', '264 × 10'],
  ['Aisha has 18 shells. Aisha gets 33 more. How many now?', '51', '18 + 33', ''], ['1 box has 10 dates. How many dates in 38 boxes?', '380', '38 × 10', '38 × 10'],
  // an empty box leaves no mark in the words, so two number sentences run into one (30 Dec 2026)
  ['Break apart 45 in 2 ways. 45 = 40 + 45 = 30 +', '5 · 15', '45 − 40', ''], ['62 = 50 + 62 = + 32', '12; 30', '62 − 50', ''], ['There are equal groups of . × = 6 + = 6', '2 groups of 3 · 2 × 3 = 6 · 3 + 3 = 6', '2 × 3', '2 × 3'],
  ['Ali has 3 cards. Bilal has 4 times as many cards as Ali. 12 = × 12 is times as many as 3.', '12 = 4 × 3. 12 is 4 times as many as 3.', '4 × 3', '4 × 3'], ['Complete. + 0.4 = 1 + 0.1 = 1', '0.6 · 0.9', '1 − 0.4', ''],
  ['Use the fact. 3 + 5 = 8. 83 + 5 = 53 + 5 =', '88; 58', '83 + 5', ''], ['3 × 7 = 9 × 7 =', '21; 63', '3 × 7', '3 × 7'], ['20 + 13 = 30 + ?', '3', '20 + 13', ''],
  ['Find the missing numbers. 500 + = 900 − 300 = 400', '400. 700.', '900 − 500', ''], ['3 × = 18 ÷ 9 = 5', '6; 45', '18 ÷ 3', '18 ÷ 3'], ['8 boxes. 3 counters in each box. Find how many counters. groups of 3 × 3 =', '8 groups of 3. 8 × 3 = 24', '8 × 3', '8 × 3'],
  ['Complete. 738 = 700 + + 8', '30', '738 − 708', ''], ['Complete. 124,306 = 100,000 + + 4,000 + 300 + 6', '20,000', '124306 − 104306', ''], ['Use factors. Complete. 36 × 4 = 12 × 36 × 4 =', '12; 144', '36 × 4', '36 × 4'],
  ['Break apart 0.235 in 2 ways. Complete. 0.235 = 0.2 + 0.03 + 0.235 = 0.2 + + 0.015', '0.005. 0.02.', '0.235 − 0.23', ''],
  ['One part is 4. The whole is 10 or less. Find 3 bonds. 4 + = 4 + = 4 + =', '0, 1, 4 and 5 also work for the other part.', '', ''],
  ['(−3, 4) is translated 5 squares right and 6 squares down. Write the new coordinates.', '(2, −2)', '', ''], ['Which is more: 1 or 7?', '7', '', ''],
  // no whole numbers or decimals to line up
  ['1/2 + 3/4 =', '1 1/4', '', ''],
  // fractions to add or subtract: the wholes or the tops alone are only a part of the work (31 Dec 2026)
  ['Find 3 1/5 − 4/5 .', '3 1/5 = 2 6/5 ; 6 − 4 = 2 ; 2 2/5', '', ''], ['Find 1 2/5 + 2 1/5 .', '1 + 2 = 3; 2/5 + 1/5 = 3/5; 3 3/5', '', ''], ['3/5 of 10 + 1/5 of 10 =', '6 + 2 = 8', '6 + 2', ''], ['3/8 + 2/8 = 5,204 − 1,368 =', '', '5204 − 1368', ''], ['What time is it? 3:45', '', '', ''], ['Round 345 to the nearest 10', '350', '', ''], ['Circle the shorter straw.', '', '', ''], ['7 − 9 =', '−2', '', '']
].forEach(([w, key, col, area]) => { const r = A.read({ words: w, key, row: [] }), sw = s => s.split(/ [×+] /).sort().join(); is(sw(sum(r.col)) === sw(col), `Column method for "${w}"`, r.col); is(sw(sum(r.area)) === sw(area), `Area model for "${w}"`, r.area); });

// every MW4K problem of whole numbers and decimals: no sum without the two tools
{ const DIR = path.join(ROOT, 'home/mw4k_p1'), left = [], n = { col: 0, area: 0 };
  for (const f of fs.readdirSync(DIR)) for (const e of Object.values(JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8')))) for (const g of [e].concat(e.more || [])) for (const x of g.p || []) {
    if (!/^(add|sub|mul|div|addm|miss|more_less|volume|order_ops|joined)$/.test(x[0]) || /\//.test(JSON.stringify(x))) continue;
    const m = T[x[0]](...x.slice(1)), r = A.read({ words: String(m.q).replace(/<[^>]+>/g, ' '), key: String(m.ans), row: m.tools }), has = k => m.tools.some(t => t.k === k);
    if (has('column') || r.col) n.col++; else left.push(m.q);
    if (/[×÷]/.test(m.q) && (has('areamodel') || r.area)) n.area++; }
  is(n.col > 15000 && left.length < n.col * .01, 'MW4K problems without a Column method', [n, left.length, left.slice(0, 6)]); }

// a sheet's own list names them too
{ const { pick } = require(path.join(LES, '_kit/build_mw4k_tools.js')), ks = (n, g) => pick(n, g).map(c => c.k + (c.op || ''));
  [['Math - Multiplication · 12 Arrays', 'G3', 'columnx'], ['Math - Division · 05 Sharing Equally', 'G3', 'column÷'], ['Math - Addition · 02 Ten Frames', 'K', 'column+']].forEach(([n, g, k]) => { const l = ks(n, g); is(l.includes(k) && (k === 'column+' || l.includes('areamodel')), n, l); is(l.filter(x => x === 'areamodel').length < 2, n + ': no second copy', l); });
  is(!ks('Math - Fractions · 18 Adding Proper Fractions', 'G4').some(k => /^column/.test(k)), 'fractions have no columns'); }

// every sum of the problem is a part of the tool, in order; a missing number is put back in its own line (audit 4, PT-06)
[['5 × = 35 ÷ 4 = 8', '7; 32', '35 ÷ 5|8 × 4'], ['3 bags of 5 dates. 9 are eaten. How many are left?', '6', '3 × 5|15 − 9']].forEach(([w, key, want]) => {
  const p = A.parts('column', { words: w, key, row: [] }), t = ((p && (p.list || p)) || []).map(x => x.x).join('|'); is(t === want, `parts of "${w}"`, p); });

if (process.argv.includes('--node')) { console.log(`always_tools_test: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0); }
const { chromium } = require('playwright'), args = process.argv.slice(2).filter(a => !/^--/.test(a));
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => fs.readFile(path.join(ROOT, decodeURIComponent(q.url.split('?')[0])), (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(q.url.split('?')[0])] || 'application/octet-stream' }); r.end(b); }));
// lesson: [problem, tools the row must have]
const CASES = args.length ? args.map(s => [s, null]) : [['g4-solve-problems-with-multiplication-and-division', { 'youdo-1': 'column areamodel', 'hw-2': 'column areamodel' }], ['k-addition-problems', { 'ido-0': 'column' }], ['g5-introduction-to-long-division', { 'youdo-1': 'column areamodel' }]];
srv.listen(0, '127.0.0.1', async () => {
  const b = await chromium.launch();
  await Promise.all(CASES.map(async ([slug, want]) => {
    const p = await (await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' })).newPage(), er = []; p.on('pageerror', e => er.push(String(e).slice(0, 160))); p.setDefaultTimeout(60000);
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
    await p.goto(`http://127.0.0.1:${srv.address().port}/lessons/${slug}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready);
    await p.evaluate(async () => { try { AwsajPlayer.guide(true); } catch (e) { /* open already */ } await window.AwsajToolsLoad(); });
    const Q = want ? Object.keys(want) : await p.evaluate(() => AwsajNav.toc.flatMap(t => t.items).filter(i => i.slide != null && /^(ido|wedo|youdo|exit)-/.test(i.key)).map(i => i.key).slice(0, 8));
    for (const q of Q) {
      await p.evaluate(k => { const i = AwsajNav.toc.flatMap(t => t.items).find(z => z.key === k); AwsajPlayer.nav.go(i.slide, i.pick != null ? i.pick : -1); }, q); await p.waitForTimeout(600);
      const row = await p.evaluate(() => { const r = document.querySelector('#guideBody > .gbest-top, #guide > .gbest-top'); return r ? { k: [...r.querySelectorAll('.gbb')].map(x => x.dataset.k).filter(Boolean), own: [...r.querySelectorAll('.g3al')].map(x => x.dataset.k), wide: [...r.querySelectorAll('.gbb')].some(x => x.scrollWidth > x.clientWidth + 1 || x.getBoundingClientRect().right > r.getBoundingClientRect().right + 1) } : { k: [], own: [] }; });
      if (want) want[q].split(' ').forEach(k => is(row.k.includes(k), `${slug} ${q}: ${k} is in the row`, row.k));
      is(row.own.every(k => row.k.filter(x => x === k).length === 1), `${slug} ${q}: no second copy`, row.k); is(!row.wide, `${slug} ${q}: the buttons fit the row`);
      for (const k of row.own) {      // each added tool opens with a Show me
        await p.evaluate(k => document.querySelector(`.gbest-top .g3al[data-k="${k}"]`).click(), k); await p.waitForFunction(k => AwsajTK.live().some(c => c.key === k), k); await p.waitForTimeout(400);
        const n = await p.evaluate(k => { const c = AwsajTK.live().find(c => c.key === k); return c.dplan ? c.dplan.steps.length : 0; }, k); is(n > 1, `${slug} ${q}: ${k} has a Show me`, n);
        await p.evaluate(() => AwsajAplus.activate('guide')); await p.waitForTimeout(200);
      }
    }
    is(!er.length, slug + ' has no page error', er);
  }));
  await b.close(); srv.close(); console.log(`always_tools_test: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
});
