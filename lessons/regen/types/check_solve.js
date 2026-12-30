// Independent checker for lessons/regen/types/check.js. Each solver reads only the sentence the student sees,
// works out whether it is true (exact arithmetic, fractions by cross-multiplying), and sorts its kind into a
// difficulty score. Never p.values or p.meta.
'use strict';

const ITEMS = ['True', 'False'], YESNO = ['Yes', 'No'];
const OP = '([+−×÷])';
function sentence(p, H, num, what) {
  // the lesson's own wording: "True or False?" (A True, B False) or "Is Noor right?" (A Yes, B No, params.ask 'yesno')
  const yn = /^Is [A-Z][a-z]+ right\?$/.test(p.prompt);
  H.ok(yn || p.prompt === 'True or False?', what + ': the prompt is True or False? or Is <name> right?');
  H.ok(JSON.stringify(p.choices && p.choices.items) === JSON.stringify(yn ? YESNO : ITEMS), what + ': choices are ' + (yn ? 'Yes, No' : 'True, False') + ' (in that order)');
  H.ok(/^[A-Z][a-z]+ says:$/.test(p.story || ''), what + ': a name says the sentence');
  if (yn) H.ok(p.prompt === 'Is ' + p.story.replace(' says:', '') + ' right?', what + ': the question names the one who says it');
  const m = new RegExp('^(' + num + ') ' + OP + ' (' + num + ') = (' + num + ')\\.$').exec(p.frame);
  H.ok(!!m, what + ': the sentence reads as expected (' + p.frame + ')');
  return m;
}
function verdict(truth, score, p, H, what) {
  H.ok(!!p.key.mistake && p.key.mistake.length > 10, what + ': the key names the mistake');
  return { answer: [['A', 'B'][truth ? 0 : 1]], correct: [truth ? 0 : 1], score };
}
// decimals as exact (units, places)
const D = (s) => { s = String(s).replace(/,/g, ''); const i = s.indexOf('.'); return i < 0 ? [BigInt(s), 0] : [BigInt(s.replace('.', '')), s.length - i - 1]; };
const at = (x, dp) => x[0] * 10n ** BigInt(dp - x[1]);
const carry = (a, b) => { while (a > 0 && b > 0) { if (a % 10 + b % 10 >= 10) return true; a = Math.floor(a / 10); b = Math.floor(b / 10); } return false; };
const borrow = (a, b) => { while (b > 0) { if (a % 10 < b % 10) return true; a = Math.floor(a / 10); b = Math.floor(b / 10); } return false; };


// checkall_*: every line read on its own by the one-sentence solver; rows style, True and False, both kinds present,
// all lines different, the key names each false line's mistake
function solveAll(base) {
  return function (p, H) {
    const c = p.choices, lines = p.frame.split('\n'), what = p.type;
    H.ok(c && c.style === 'rows' && JSON.stringify(c.items) === JSON.stringify(ITEMS), what + ': rows of True, False');
    H.ok(p.prompt === 'Circle True or False for each one.', what + ': the prompt asks for each one');
    H.ok(lines.length === 3 && c.rows.length === 3 && lines.every((x, i) => x === c.rows[i].text), what + ': 3 lines, one per row');
    H.ok(new Set(lines).size === lines.length, what + ': the lines are all different');
    const res = lines.map((x, i) => module.exports.solve[base]({ prompt: 'True or False?', story: 'Noor says:', frame: x, choices: { items: ITEMS }, key: { mistake: c.rows[i].why || 'the line is true, worked out' } }, H));
    const correct = res.map((x) => x.correct[0]);
    H.ok(correct.some((x) => x === 0) && correct.some((x) => x === 1), what + ': True and False both appear');
    H.ok(c.rows.every((x, i) => x.right !== 1 || (x.why && p.key.mistake.indexOf((i + 1) + ': False. ' + x.why) >= 0)), what + ': the key names the mistake in each false line');
    return { answer: correct.map((x) => ITEMS[x]), correct, score: res.reduce((m, x) => (cmp(x.score, m) > 0 ? x.score : m), res[0].score) };
  };
}
function cmp(a, b) { for (let i = 0; i < Math.max(a.length, b.length); i++) { if ((a[i] || 0) !== (b[i] || 0)) return (a[i] || 0) - (b[i] || 0); } return 0; }

// ---- statements (Tim, 5 Dec): compare decimals, place value words, a fraction of an amount, fractions and decimals.
// Each reads only the statement, works out its truth exactly and scores its kind.
function head(p, H, rx, what) {
  const yn = /^Is [A-Z][a-z]+ right\?$/.test(p.prompt);
  H.ok(yn || p.prompt === 'True or False?', what + ': the prompt is True or False? or Is <name> right?');
  H.ok(JSON.stringify(p.choices && p.choices.items) === JSON.stringify(yn ? YESNO : ITEMS), what + ': choices are True, False or Yes, No');
  H.ok(/^[A-Z][a-z]+ says:$/.test(p.story || ''), what + ': a name says the statement');
  const m = rx.exec(p.frame);
  H.ok(!!m, what + ': the statement reads as expected (' + p.frame + ')');
  return m;
}
const DEC = '\\d{1,3}(?:,\\d{3})*(?:\\.\\d+)?';
const places = (s) => (s.indexOf('.') < 0 ? 0 : s.length - s.indexOf('.') - 1);
const thou = (s) => at(D(s), 3);                                   // a decimal in thousandths (BigInt)
const UNITS = { one: 0, ones: 0, tenth: 1, tenths: 1, hundredth: 2, hundredths: 2, thousandth: 3, thousandths: 3 };
// one side of a place value statement: a decimal, or words "4 ones and 5 tenths" -> [value in thousandths, smallest place]
function pvSide(s, H, what) {
  if (new RegExp('^' + DEC + '$').test(s)) return [thou(s), places(s)];
  const parts = s.split(' and ');
  let v = 0n, pl = 0;
  for (const x of parts) {
    const m = /^(\d+) (ones?|tenths?|hundredths?|thousandths?)$/.exec(x);
    H.ok(!!m, what + ': a place value word (' + x + ')');
    if (!m) return [0n, 0];
    const n = BigInt(m[1]), u = UNITS[m[2]];
    H.ok((m[1] === '1') === !/s$/.test(m[2]), what + ': 1 ' + m[2].replace(/s$/, '') + ', otherwise plural');
    v += n * 10n ** BigInt(3 - u); pl = Math.max(pl, u);
  }
  return [v, pl];
}
const frac = (w, n, d) => [BigInt(w || 0) * BigInt(d) + BigInt(n), BigInt(d)];
const solveStatements = {
  check_compare(p, H) {
    const m = head(p, H, new RegExp('^(' + DEC + ') ([<>=]) (' + DEC + ')\\.$'), 'check_compare');
    if (!m) return verdict(false, [0], p, H, 'check_compare');
    const x = thou(m[1]), y = thou(m[3]), real = x > y ? '>' : x < y ? '<' : '=';
    H.ok(m[1] !== m[3], 'check_compare: two different numbers');
    const a = places(m[1]), b = places(m[3]);
    return verdict(real === m[2], [Math.max(a, b), a !== b ? 1 : 0], p, H, 'check_compare');
  },
  check_pvwords(p, H) {
    const m = head(p, H, /^(.+) = (.+)\.$/, 'check_pvwords');
    if (!m) return verdict(false, [0], p, H, 'check_pvwords');
    const L = pvSide(m[1], H, 'check_pvwords'), R = pvSide(m[2], H, 'check_pvwords');
    const wl = /[a-z]/.test(m[1]), wr = /[a-z]/.test(m[2]);   // the kind: the smallest place the words name
    H.ok(/[a-z]/.test(m[1] + m[2]), 'check_pvwords: place value words on one side');
    return verdict(L[0] === R[0], [Math.max(wl ? L[1] : 0, wr ? R[1] : 0)], p, H, 'check_pvwords');
  },
  check_fracof(p, H) {
    let m = head(p, H, /^(?:(\d+)\/(\d+) of ([\d,]+) = ([\d,]+)|If (\d+)\/(\d+) is ([\d,]+), the whole is ([\d,]+))\.$/, 'check_fracof');
    if (!m) return verdict(false, [0], p, H, 'check_fracof');
    let truth, k;
    if (m[1]) {
      const a = BigInt(m[1]), d = BigInt(m[2]), n = BigInt(H.num(m[3])), c = BigInt(H.num(m[4]));
      truth = a * n === c * d; k = a === 1n ? 0 : 1;
      H.ok(n % d === 0n, 'check_fracof: the amount splits into equal parts');
    } else {
      const a = BigInt(m[5]), d = BigInt(m[6]), q = BigInt(H.num(m[7])), w = BigInt(H.num(m[8]));
      truth = w * a === q * d; k = 2;
      H.ok(q % a === 0n, 'check_fracof: the part splits into equal parts');
    }
    return verdict(truth, [k], p, H, 'check_fracof');
  },
  check_fracdec(p, H) {
    const F = '(?:(\\d+) )?(\\d+)/(\\d+)';
    const m = head(p, H, new RegExp('^(?:' + F + ' = (' + DEC + ')|(' + DEC + ') = ' + F + ')\\.$'), 'check_fracdec');
    if (!m) return verdict(false, [0], p, H, 'check_fracdec');
    const f = m[3] ? frac(m[1], m[2], m[3]) : frac(m[6], m[7], m[8]), x = D(m[3] ? m[4] : m[5]);
    const truth = f[0] * 10n ** BigInt(x[1]) === x[0] * f[1];
    const d = Number(f[1]), k = d === 10 ? 0 : d === 100 ? 1 : [2, 4, 5].includes(d) ? 2 : 3;
    return verdict(truth, [k], p, H, 'check_fracdec');
  }
};

module.exports = {
  solve: {
    check_addsub(p, H) {
      const m = sentence(p, H, '[\\d,]+', 'check_addsub');
      const a = H.num(m[1]), b = H.num(m[3]), c = H.num(m[4]), add = m[2] === '+';
      H.ok(add || m[2] === '−', 'check_addsub: + or −');
      const truth = add ? a + b === c : a - b === c, big = Math.max(a, b);
      const single = String(b).replace(/0/g, '').length === 1 && a >= 100;   // a 3-digit number and 1s, 10s or 100s
      let k;
      if (big <= 20 && (add ? a + b : a) <= 20) k = (add ? a + b : a) <= 5 ? 0 : (add ? a + b : a) <= 10 ? 1 : 2;
      else if (a % 10 === 0 && b % 10 === 0 && big < 100 && (!add || a + b <= 100)) return verdict(truth, [3, 1], p, H, 'check_addsub'); // tens only
      else if (single && !(add ? carry(a, b) : borrow(a, b))) k = 4;
      else if (big < 100 && !(add ? carry(a, b) : borrow(a, b))) k = 3;
      else if (big >= 100 && big < 1000 && !(add ? carry(a, b) : borrow(a, b))) k = 5.5; // 3-digit, no exchange
      else k = 3 + String(big).length;          // 2-digit with an exchange 5, 3-digit 6, 4-digit 7, 5-digit 8
      return verdict(truth, [k], p, H, 'check_addsub');
    },
    check_multdiv(p, H) {
      const m = sentence(p, H, '[\\d,]+', 'check_multdiv');
      const a = H.num(m[1]), b = H.num(m[3]), c = H.num(m[4]), mul = m[2] === '×';
      H.ok(mul || m[2] === '÷', 'check_multdiv: × or ÷');
      const truth = mul ? a * b === c : a === b * c;
      const pow = (x) => x === 10 || x === 100 || x === 1000;
      let k;
      if (mul) k = pow(b) ? 3 : a <= 12 && b <= 12 ? ([2, 5].includes(a) || [2, 5].includes(b) ? 0 : 1) : 5;
      else k = pow(b) ? 4 : a <= 144 && b <= 12 && a / b <= 12 ? 2 : 6;
      if (!mul && truth) H.ok(a % b === 0, 'check_multdiv: the division is exact');
      return verdict(truth, [k], p, H, 'check_multdiv');
    },
    check_decimal(p, H) {
      const m = sentence(p, H, '[\\d,]+(?:\\.\\d+)?', 'check_decimal');
      const A = D(m[1]), B = D(m[3]), C = D(m[4]), op = m[2];
      let truth, k;
      if (op === '+' || op === '−') {
        const dp = Math.max(A[1], B[1], C[1]), r = op === '+' ? at(A, dp) + at(B, dp) : at(A, dp) - at(B, dp);
        truth = r === at(C, dp);
        k = op === '−' ? 1 : A[1] !== B[1] ? 2 : 0;
      } else if (op === '×') {
        const pr = [A[0] * B[0], A[1] + B[1]], dp = Math.max(pr[1], C[1]);
        truth = at(pr, dp) === at(C, dp);
        k = B[1] === 0 && /^10+$/.test(String(B[0])) ? [3, 0, String(B[0]).length - 1] : B[1] === 0 ? [3, 1] : [4];
      } else {
        const dp = Math.max(A[1], C[1]) + B[1] + 4;
        truth = at(A, dp) === at([C[0] * B[0], C[1] + B[1]], dp);
        k = B[1] === 0 && !/^10+$/.test(String(B[0])) ? [3, 1] : [3, 0, String(B[0]).length - 1];
      }
      return verdict(truth, Array.isArray(k) ? k : [k], p, H, 'check_decimal');
    },
    check_fraction(p, H) {
      const m = sentence(p, H, '\\d+ \\d+/\\d+|\\d+/\\d+|\\d+', 'check_fraction');
      const fr = (s) => { const w = / /.test(s) ? s.split(' ') : ['0', s], q = w[1].split('/'), d = BigInt(q[1] || 1); return [BigInt(w[0]) * d + BigInt(q[0]), d]; };
      const x = fr(m[1]), y = fr(m[3]), z = fr(m[4]), op = m[2];
      let r;
      if (op === '+') r = [x[0] * y[1] + y[0] * x[1], x[1] * y[1]];
      else if (op === '−') r = [x[0] * y[1] - y[0] * x[1], x[1] * y[1]];
      else if (op === '×') r = [x[0] * y[0], x[1] * y[1]];
      else r = [x[0] * y[1], x[1] * y[0]];
      const truth = r[0] * z[1] === z[0] * r[1];
      const k = / /.test(m[1]) ? 4 : op === '÷' ? 5 : op === '×' ? 1 : x[1] === y[1] ? (op === '+' ? 0 : 6) : op === '+' ? 2 : 3;
      return verdict(truth, [k], p, H, 'check_fraction');
    }
  },
  PARAMS: { checkall_addsub: [{}, { op: '−' }, { op: '+' }], checkall_decimal: [{}, { op: '×' }, { op: '÷' }], check_compare: [{}], check_pvwords: [{}], check_fracof: [{}], check_fracdec: [{}],
    checkall_compare: [{}], checkall_pvwords: [{}], checkall_fracof: [{}], checkall_fracdec: [{}], checkall_multdiv: [{}], checkall_fraction: [{}], check_addsub: [{}, { ask: 'yesno' }], check_multdiv: [{}, { ask: 'yesno' }], check_decimal: [{}, { ask: 'yesno' }], check_fraction: [{}, { ask: 'yesno' }] },
  extra(H) {
    const R = H.R;
    // a card follows the lesson's one operation (Tim, 5 Dec): every line of a subtraction card is a subtraction
    for (const op of ['+', '−']) for (const g of R.TYPES.checkall_addsub.grades) R.tiers('checkall_addsub', { grade: g }).forEach((tier, i) => {
      for (let s = 1; s <= 6; s++) {
        const p = R.generate('checkall_addsub', { grade: g, tier: i, op }, 'same', s);
        H.ok(p.frame.split('\n').every((x) => x.indexOf(' ' + op + ' ') > 0 && x.indexOf(' ' + (op === '+' ? '−' : '+') + ' ') < 0), 'checkall_addsub ' + g + ' tier ' + i + ' op ' + op + ': every line uses the lesson\'s operation');
      }
    });
    for (const op of ['×', '÷']) for (const g of R.TYPES.checkall_decimal.grades) R.tiers('checkall_decimal', { grade: g, op }).forEach((tier, i) => {
      for (const lv of ['easier', 'same', 'harder']) {
        const p = R.generate('checkall_decimal', { grade: g, tier: i, op }, lv, 3);
        H.ok(p.frame.split('\n').every((x) => x.indexOf(' ' + op + ' ') > 0), 'checkall_decimal ' + g + ' op ' + op + ' tier ' + i + ' ' + lv + ': every line uses the lesson\'s operation');
      }
    });
    for (const t of ['check_addsub', 'check_multdiv', 'check_decimal', 'check_fraction', 'check_compare', 'check_pvwords', 'check_fracof', 'check_fracdec']) {
      for (const g of R.TYPES[t].grades) {
        R.tiers(t, { grade: g }).forEach((tier, i) => {
          let trues = 0; const n = 40;
          for (let s = 1; s <= n; s++) if (R.generate(t, { grade: g, tier: i }, 'same', s).choices.right === 0) trues++;
          H.ok(trues >= n * 0.25 && trues <= n * 0.75, t + ' ' + g + ' tier ' + i + ': True and False mixed about evenly');
        });
      }
      for (const d of R.TYPES[t].demo || []) {
        const o = R.build(t, d.params, d.values), s = module.exports.solve[t](o, H);
        H.ok(s.correct[0] === o.choices.right, t + ' demo ' + d.label + ': Original answer is right');
      }
    }
  }
};
Object.assign(module.exports.solve, solveStatements);
for (const b of ['addsub', 'multdiv', 'decimal', 'fraction', 'compare', 'pvwords', 'fracof', 'fracdec']) module.exports.solve['checkall_' + b] = solveAll('check_' + b);
