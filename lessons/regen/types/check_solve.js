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
      else if (single && !(add ? carry(a, b) : borrow(a, b))) k = 4;
      else if (big < 100 && !(add ? carry(a, b) : borrow(a, b))) k = 3;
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
        k = B[1] === 0 && /^10+$/.test(String(B[0])) ? 3 : 4;
      } else {
        const dp = Math.max(A[1], C[1]) + B[1] + 4;
        truth = at(A, dp) === at([C[0] * B[0], C[1] + B[1]], dp);
        k = 3;
      }
      return verdict(truth, [k], p, H, 'check_decimal');
    },
    check_fraction(p, H) {
      const m = sentence(p, H, '\\d+/\\d+|\\d+', 'check_fraction');
      const fr = (s) => { const q = s.split('/'); return [BigInt(q[0]), BigInt(q[1] || 1)]; };
      const x = fr(m[1]), y = fr(m[3]), z = fr(m[4]), op = m[2];
      let r;
      if (op === '+') r = [x[0] * y[1] + y[0] * x[1], x[1] * y[1]];
      else if (op === '−') r = [x[0] * y[1] - y[0] * x[1], x[1] * y[1]];
      else if (op === '×') r = [x[0] * y[0], x[1] * y[1]];
      else r = [x[0] * y[1], x[1] * y[0]];
      const truth = r[0] * z[1] === z[0] * r[1];
      const k = op === '×' ? 1 : x[1] === y[1] ? 0 : op === '+' ? 2 : 3;
      return verdict(truth, [k], p, H, 'check_fraction');
    }
  },
  PARAMS: { checkall_addsub: [{}], checkall_multdiv: [{}], checkall_decimal: [{}], checkall_fraction: [{}], check_addsub: [{}, { ask: 'yesno' }], check_multdiv: [{}, { ask: 'yesno' }], check_decimal: [{}, { ask: 'yesno' }], check_fraction: [{}, { ask: 'yesno' }] },
  extra(H) {
    const R = H.R;
    for (const t of ['check_addsub', 'check_multdiv', 'check_decimal', 'check_fraction']) {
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
for (const b of ['addsub', 'multdiv', 'decimal', 'fraction']) module.exports.solve['checkall_' + b] = solveAll('check_' + b);
