// Place value chart Show me, round 2 (tools-audit/REDESIGN_SPEC_12DEC.md, section 1): compare 2 or 3 numbers on a
// chart with one row per number, read or write 1 number (the default plan), value of a digit, × and ÷ by 10 / 100 /
// 1,000 (sliding digits), + and − read from the words, and no plan (no Show me, no Steps) for rounding and other × ÷.
// The texts are real problems (tools-audit round 2 cases) plus the spec's own examples.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/pvchart_round2_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
// [name, text, answers, set-up, expected: null (no plan) or { n: steps, says: [[step, words]], last: words in the last step, val: the final picture }]
const CASES = [
  ['compare spec', 'Which is greater? 46, 64', [64], { digits: 46 }, { n: 3, rows: 2, says: [[0, 'Look at the biggest place first: the tens.'], [1, '4 tens and 6 tens. 6 tens is more.'], [2, 'So 64 is greater. 46 < 64.']], last: '64 is greater than 46.' }],
  ['compare same first place', 'Circle the greater number. 25402600', [2600], { digits: 2540, cols: ['Th', 'H', 'T', 'O'] }, { n: 4, rows: 2, says: [[1, 'Same thousands. Look at the next place: the hundreds.'], [2, '5 hundreds and 6 hundreds. 6 hundreds is more.']], last: 'So 2,600 is greater. 2,540 < 2,600.' }],
  ['compare decimals', '0.6 is greater than 0.58. Circle True or False. True False', [], { digits: '0.60', cols: ['O', 't', 'h'] }, { n: 4, rows: 2, says: [[2, '6 tenths and 5 tenths. 6 tenths is more.']], last: 'So 0.6 is greater. 0.6 > 0.58.' }],
  ['order 3', 'Order from smallest to greatest: 50,500 · 5,550 · 55,000 , ,', [], { digits: 50500, cols: ['HTh', 'TTh', 'Th', 'H', 'T', 'O'] }, { n: 4, rows: 3, says: [[0, 'Look at the biggest place first: the ten thousands.'], [1, '5,550 has no ten thousands. It is the smallest.'], [2, '50,500 and 55,000: same ten thousands. Look at the thousands: 0 and 5.'], [3, '0 thousands is less. So 5,550 < 50,500 < 55,000.']], last: '5,550 < 50,500 < 55,000', rank: [[1, 1, 1]], eqLong: true }],
  ['order 3 greatest first', 'Order from greatest to smallest: 50,500 · 5,550 · 55,000', [], { digits: 50500, cols: ['HTh', 'TTh', 'Th', 'H', 'T', 'O'] }, { n: 4, rows: 3, says: [[1, '50,500 and 55,000 have 5 ten thousands: the most.'], [2, '50,500 and 55,000: same ten thousands. Look at the thousands: 0 and 5.'], [3, '5 thousands is more. So 55,000 > 50,500 > 5,550.']], last: '55,000 > 50,500 > 5,550', eqLong: true }],
  ['order 3 decimals', 'Order the numbers from smallest to greatest. 0.5 0.45 0.54', [], { digits: '0.5', cols: ['O', 't', 'h'] }, { n: 5, rows: 3, says: [[1, 'Same ones. Look at the next place: the tenths.'], [2, '0.45 has 4 tenths: the fewest. It is the smallest.'], [3, '0.5 and 0.54: same tenths. Look at the hundredths: 0 and 4.'], [4, '0 hundredths is less.']], last: '0.45 < 0.5 < 0.54' }],
  ['order 2', 'Order from smallest to greatest: 64, 46', [], { digits: 64 }, { n: 2, rows: 2, says: [[1, '64 and 46: 6 and 4 tens. 4 tens is less. So 46 < 64.']], last: '46 < 64' }],
  ['order 4 too long', 'Order from smallest to greatest: 5,123 · 5,124 · 5,135 · 5,136', [], { digits: 5123, cols: ['Th', 'H', 'T', 'O'] }, null],
  ['smallest of 3', 'Circle the smallest. 0.50.450.54 b) 0.45', [0.45], { digits: '0.45', cols: ['O', 't', 'h'] }, { n: 4, rows: 3, last: 'So 0.45 is the smallest.' }],
  ['read 60', '6 boxes of 10. How many?', [60], { digits: 60 }, { n: 3, says: [[0, '6 tens. Write 6 in the tens place.'], [1, 'No ones. Write 0. It holds the place.']], last: 'The number is 60.', blank: ['2'] }],
  ['read inside 0', 'Write the number: 3 hundreds, 0 tens and 5 ones.', [305], { digits: 305 }, { n: 4, says: [[1, 'No tens. Write 0. It holds the place.']], last: 'The number is 305.' }],
  ['read periods', 'Write in digits: two million, eighty-three thousand and twelve.', [2083012], { digits: 2083012 }, { n: 4, says: [[0, '2 millions.'], [1, '83 thousands.'], [2, '12 ones.']], last: 'The number is 2,083,012.' }],
  ['not a read problem (the answer is "the rod")', 'Circle the ten: the rod or the cube?', [], { digits: 10, cols: ['T', 'O'] }, null],
  ['read, no answer in the data', 'A bead string has 6 tens and 7 ones. Write the number. The number is .', [], { digits: 67, cols: ['T', 'O'] }, { n: 3, says: [[0, '6 tens. Write 6 in the tens place.']], last: 'The number is 67.' }],
  ['read set-up not the answer', '★Find the value of 3 × (5 + 2).3 × (5 + 2) =21', [21], { digits: '5', cols: ['O'] }, null],
  ['value of a digit', 'What is the value of the 4 in 3,456?', [400], { digits: '3456', cols: ['Th', 'H', 'T', 'O'] }, { n: 2, rows: 1, says: [[0, 'Find the 4. It is in the hundreds place.'], [1, '4 hundreds is 400.']], last: 'The 4 is worth 400.', tag: '400' }],
  ['value worth', 'What is the 8 in 384 worth?', [80], { digits: 384 }, { n: 2, rows: 1, says: [[1, '8 tens is 80.']], tag: '80' }],
  ['value decimal', 'Write the value of the 5 in 2.035.', [0.005], { digits: '2.035', cols: ['O', 't', 'h', 'th'] }, { n: 2, rows: 1, says: [[1, '5 thousandths is 0.005.']], tag: '0.005' }],
  ['ones digit', 'The ones digit of 5,462 is', [2], { digits: 5462, cols: ['Th', 'H', 'T', 'O'] }, { n: 2, rows: 1, says: [[0, 'Find the ones place.'], [1, 'The ones digit is 2.']] }],
  ['× 10', '34 × 10 =', [340], { digits: '34', cols: ['Th', 'H', 'T', 'O'] }, { n: 3, rows: 1, says: [[0, 'Put 34 in the chart.'], [1, 'Times 10: every digit moves 1 place to the left.'], [2, 'Write 0 in the ones place.']], last: '34 × 10 = 340.', val: 340 }],
  ['× 100', '47 × 100 =', [4700], { digits: 47 }, { n: 3, rows: 1, says: [[2, 'Write 0 in the tens and ones places.']], val: 4700 }],
  ['÷ 100', '★ Which is equal to 48 ÷ 100? Circle it. a) 4.8b) 0.48c) 0.048d) 4,800', [0.48, 2], { digits: '48', cols: ['T', 'O', 't', 'h'] }, { n: 3, rows: 1, says: [[1, 'Divide by 100: every digit moves 2 places to the right.'], [2, 'Write 0 in the ones place.']], last: '48 ÷ 100 = 0.48.', val: 0.48 }],
  ['÷ 1,000', '4,000 ÷ 1,000 =', [4], { digits: 4000, cols: ['TTh', 'Th', 'H', 'T', 'O'] }, { n: 3, rows: 1, last: '4,000 ÷ 1,000 = 4.', val: 4 }],
  ['? ÷ 10', 'Find the missing number. ÷ 10 = 36', [], { digits: 360 }, { n: 3, rows: 1, says: [[0, 'Put 36 in the chart.'], [1, 'Undo ÷ 10: times 10.']], last: '360', val: 360 }],
  ['add (built)', '2,476 + 3,859 =', [6335], { digits: 2476, cols: ['Th', 'H', 'T', 'O'] }, { n: 6, last: '2,476 + 3,859 = 6,335.', val: 6335 }],
  ['sub (built)', '400 − 125 =', [275], { digits: '400', cols: ['H', 'T', 'O'] }, { n: 5, last: '400 − 125 = 275.', val: 275 }],
  ['column subtraction', '★Complete the column subtraction.HTO514241−4 − 1 = 3 · 11 − 4 = 7 · 4 − 2 = 2 · 273', [], { digits: 514 }, { n: 4, last: '514 − 241 = 273.', val: 273 }],
  ['difference A B', 'A is 2,000,000. B is 5,500,000. Find the difference. 010,000,000AB A = B = B − A =', [], { digits: 1000000, cols: ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'] }, { n: 3, last: '5,500,000 − 2,000,000 = 3,500,000.', val: 3500000 }],
  ['round', 'Round 4,682 to the nearest thousand.', [5000], { digits: '4,682', cols: ['Th', 'H', 'T', 'O'] }, { n: 4, rows: 1, says: [[1, '4,682 is between 4,000 and 5,000. Halfway is 4,500.']], last: '4,682 rounds to 5,000.', val: 5000 }],
  ['round 46', 'Round 46 to the nearest 10.', [50], { digits: '46' }, { n: 4, rows: 1, last: '46 rounds to 50.', val: 50 }],
  ['× one digit', 'Work out. 25 × 5 =', [], { digits: 125 }, { n: 4, rows: 1, says: [[1, '2 tens × 5 = 10 tens. 5 ones × 5 = 25 ones.']], last: '25 × 5 = 125.', val: 125 }],
  ['× two digits', 'Work out. 23 × 47 =', [], { digits: 23 }, null],
  ['× from a fact', 'I know 8 × 6 = 48. Complete. 80 × 6 = 8 × 600 =', [], { digits: '80', cols: ['Th', 'H', 'T', 'O'] }, { n: 4, rows: 1, last: '80 × 6 = 480.', val: 480 }],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`).catch(() => {});
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.pvchart, null, { timeout: 25000 });
  for (const [name, text, ans, cfg0, want] of CASES) {
    const r = await p.evaluate(([text, ans, cfg0]) => {
      const TK = window.AwsajTK, d = TK.defs.pvchart, ex = TK.probExpr(text);
      const ma = text.replace(/[□_]+/g, ' ? ').match(/(?<![\d.,])\?\s*([+\-−–×÷x])\s*(\d[\d,]*(?:\.\d+)?)\s*=\s*(\d[\d,]*(?:\.\d+)?)/);
      const exA = ma ? { a: null, op: { '+': '+', '−': '-', '-': '-', '×': '*', '÷': '/' }[ma[1]], b: +ma[2].replace(/,/g, ''), r: +ma[3].replace(/,/g, ''), miss: 'a' } : null;
      const P = { text, ex, exA, ans };
      let cfg = Object.assign({ k: 'pvchart' }, cfg0); const c3 = d.fromProb(Object.assign({}, cfg), P); if (c3) cfg = Object.assign({ k: 'pvchart' }, c3);
      const ctx = { key: 'pvchart', def: {} }, S0 = d.init(cfg, ctx); S0.col = { c: {}, d: {}, k: {} };
      const plan = d.demo({ start: JSON.stringify(S0) }, P);
      const hasAns = d.hasAnswer({ loaded: cfg, dplan: plan });
      if (!plan) return { none: true, hasAns, mode: S0.mode };
      const S = JSON.parse(JSON.stringify(S0)), seen = [];
      plan.steps.forEach((st, i) => { st.run(S); seen.push({ rank: Object.assign({}, S.rank || {}), out: (S.out || []).slice() }); });
      const strip = h => h.replace(/<span class="dm-whyl">.*$/, '').replace(/<br>/g, ' ').replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\s+/g, ' ').trim();
      const rowV = w => Object.keys(w.d).reduce((a, q) => a + w.d[q] * Math.pow(10, +q + 3), 0) / 1000;
      const val = S.mode === 'rows' ? (S.rows.length === 1 ? rowV(S.rows[0]) : null) : S.cols.reduce((a, q) => a + (S.n[q] || 0) * Math.pow(10, q + 3), 0) / 1000;
      const last = plan.steps[plan.steps.length - 1].say;
      return { n: plan.steps.length, says: plan.steps.map(s => strip(s.say)), last: last.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>'),
        why: /dm-whyl/.test(last) && /dm-echo/.test(last), blue: /dm-a/.test(last) && !plan.steps.slice(0, -1).some(s => /dm-a/.test(s.say)),
        eq0: plan.eq(false), eq1: plan.eq(true), rows: (S0.rows || S.rows || []).length, mode: S.mode, val, tag: S.tag ? S.tag.t : null, blank: Object.keys(S.blank || {}), hasAns, stepsN: plan.steps.length, seen, eqLong: /pv-eqfit/.test(plan.eq(false)) };
    }, [text, ans, cfg0]);
    if (want === null) { ok(r.none, `${name}: no plan (got ${r.n} steps: ${JSON.stringify(r.says)})`); ok(r.hasAns === false, `${name}: no Steps / answer button with no plan`); continue; }
    ok(!r.none, `${name}: Show me has a plan`); if (r.none) continue;
    ok(r.n === want.n, `${name}: ${r.n} steps (want ${want.n}) ${JSON.stringify(r.says)}`);
    ok(r.n >= 2 && r.n <= 8, `${name}: 2 to 8 steps`);
    (want.says || []).forEach(([i, w]) => ok((r.says[i] || '').startsWith(w), `${name}: step ${i + 1} "${r.says[i]}" (want "${w}")`));
    if (want.last) ok(r.last.includes(want.last), `${name}: the last step says "${want.last}" ("${r.last}")`);
    ok(r.why, `${name}: the last step has Why and Class echo`);
    ok(r.blue, `${name}: the answer is blue, and only on the last step`);
    ok(!/eq-a/.test(r.eq0) && /eq-a/.test(r.eq1), `${name}: the equation's answer box fills only at the end`);
    if (want.rows) ok(r.rows === want.rows, `${name}: ${r.rows} rows on the chart (want ${want.rows})`);
    if (want.val != null) ok(Math.abs(r.val - want.val) < 1e-9, `${name}: the picture ends on ${r.val} (want ${want.val})`);
    if (want.tag) ok(r.tag === want.tag, `${name}: the value tag ${r.tag} (want ${want.tag})`);
    // [step, row, its number]: the row is numbered and dimmed from that step (order problems)
    (want.rank || []).forEach(([i, row, n]) => ok(r.seen[i] && r.seen[i].rank[row] === n && r.seen[i].out.includes(row), `${name}: after step ${i + 1} row ${row} is numbered ${n} and dimmed ${JSON.stringify(r.seen[i])}`));
    if (want.eqLong) ok(r.eqLong, `${name}: the long equation is drawn smaller so it keeps one line`);
    if (want.blank) ok(JSON.stringify(r.blank) === JSON.stringify(want.blank), `${name}: empty places on the left stay empty ${JSON.stringify(r.blank)}`);
    ok(r.hasAns === true, `${name}: the tool keeps its answer button`);
  }
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
