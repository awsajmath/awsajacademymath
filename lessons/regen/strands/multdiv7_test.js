// Solvers for the Multiplication and Division round 7 types (regen-80 round 5, Dec 18 late night): count in 10s,
// circle the one that is the same, remainder questions, change the units, multiples, two steps with 10s, mental + and −,
// use factors, tens in a story, round the price and adjust (lessons/regen/strands/multdiv.js, section ROUND 7).
// The round 7 claim kinds (dist, adj, pp, split3, combo, divby) are solved in multdiv_test.js (multdiv_claim) below,
// through claim7. Run by the shared runner: node lessons/regen/strands_test.js 60 multdiv
// Each solver works the answer out from the student text and the picture only.
'use strict';

const N = (s) => Number(String(s).replace(/,/g, ''));
const LET = 'ABCD';
const band = (x, cuts) => { let i = 0; while (i < cuts.length && x > cuts[i]) i++; return i; };
const factors = (n) => { const a = []; for (let i = 1; i <= n; i++) if (n % i === 0) a.push(i); return a; };
// the value of a little sum: "5 × 9 + 2 × 9", "1,200 − 12", "7 × 5 × 100" (× before + and −)
const val = (e) => String(e).split(/ ([+−]) /).reduce((acc, tok, i, arr) => {
  if (i % 2) return acc;
  const v = tok.split(' × ').map(N).reduce((x, y) => x * y, 1);
  return i === 0 ? v : arr[i - 1] === '+' ? acc + v : acc - v;
}, 0);
const TENW = { twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };
const pickOne = (p, H, test, what) => {
  const items = p.choices.items, ok = items.map((x, i) => (test(x) ? i : -1)).filter((i) => i >= 0);
  H.ok(ok.length === 1 && new Set(items).size === items.length, what + ': exactly one right choice');
  const right = ok[0];
  return { right, answer: [p.choices.style === 'circle' ? items[right] : LET[right]] };
};

const solve = {
  multdiv_count10(p, H) {
    const pr = String(p.prompt), st = String(p.story || ''), f = String(p.frame || '');
    let m, s;
    if ((m = /^Circle ([a-z]+)\.$/.exec(pr))) {
      const n = TENW[m[1]]; H.ok(n, 'count10: a tens word');
      return Object.assign(pickOne(p, H, (x) => N(x) === n, 'count10'), { score: [n <= 30 ? 0 : n <= 60 ? 1 : 2] });
    }
    if ((m = /^(\d+), (\d+), (\d+), \? Circle\.$/.exec(pr)) || (m = /^(\d+), (\d+), (\d+), \?$/.exec(f))) {
      const a = +m[1], b = +m[2], c = +m[3]; H.ok(b - a === 10 && c - b === 10, 'count10: counted in 10s');
      s = a === 0 ? 0 : a % 10 === 0 ? 1 : 2;
      return Object.assign(pickOne(p, H, (x) => N(x) === c + 10, 'count10'), { score: [s] });
    }
    const yes = (ok) => { const right = ok ? 0 : 1; H.ok(p.choices.items[right] === (ok ? 'Yes' : 'No'), 'count10: Yes then No'); return right; };
    if ((m = /^([A-Z][a-z]+) starts at (\d+) and counts in 10s\.$/.exec(st))) {
      const a = +m[2], x = +/say (\d+)\?$/.exec(pr)[1], ok = x > a && (x - a) % 10 === 0;
      const right = yes(ok); return { answer: [p.choices.items[right]], right, score: [a < 5 ? 0 : a < 10 ? 1 : 2] };
    }
    if ((m = /says: There are (\d+) full ten frames, so there are (\d+) counters\.$/.exec(st))) {
      const k = (String(p.picture).match(/data-part="ten"/g) || []).length;
      H.ok(k === +m[1] && (String(p.picture).match(/data-obj="counter"/g) || []).length === 10 * k, 'count10: the frames drawn match the words');
      const right = yes(+m[2] === 10 * k); return { answer: [p.choices.items[right]], right, score: [k <= 2 ? 0 : k <= 5 ? 1 : 2] };
    }
    if ((m = /needs (\d+) apples\.$/.exec(st))) {
      const k = (String(p.picture).match(/data-part="ten"/g) || []).length;
      H.ok((String(p.picture).match(/data-obj="/g) || []).length === 10 * k, 'count10: groups of 10 apples');
      const right = yes(10 * k >= +m[1]); return { answer: [p.choices.items[right]], right, score: [k <= 4 ? 0 : k <= 7 ? 1 : 2] };
    }
    H.ok(false, 'count10: a question the solver knows'); return {};
  },
  multdiv_eqchoice(p, H) {
    const pr = String(p.prompt), st = String(p.story || ''), items = p.choices.items;
    let m;
    if ((m = /^Which is the same as (\d+) × (\d+)\? Circle\.$/.exec(pr))) {
      const a = +m[1], b = +m[2], want = a * b;
      // the same value, and not just the same numbers added (a + b) or the sum itself
      const r = pickOne(p, H, (x) => /[×−]/.test(x) && val(x) === want && x !== a + ' + ' + b, 'eqchoice');
      const adj = items.some((x) => /−/.test(x));
      return Object.assign(r, { score: [adj ? band(b, [9, 99]) : a > 10 ? 2 : b <= 5 ? 0 : 1] });
    }
    if ((m = /^Which fact is double (\d+) × (\d+)\? Circle\.$/.exec(pr))) {
      const a = +m[1], b = +m[2];
      return Object.assign(pickOne(p, H, (x) => val(x) === 2 * a * b, 'eqchoice'), { score: [band(a, [5, 9])] });
    }
    if ((m = /^Which part of (\d+) × (\d+) is ([\d,]+) × (\d+)\? Circle it\.$/.exec(pr))) {
      const a = +m[1], b = +m[2], x = N(m[3]), y = +m[4];
      const parts = [Math.floor(a / 10) * 10 * Math.floor(b / 10) * 10, Math.floor(a / 10) * 10 * (b % 10), (a % 10) * Math.floor(b / 10) * 10, (a % 10) * (b % 10)];
      H.ok(items.every((it) => parts.includes(N(it))) && parts.includes(x * y), 'eqchoice: the choices are the 4 parts');
      return Object.assign(pickOne(p, H, (it) => N(it) === x * y, 'eqchoice'), { score: [band(Math.max(Math.floor(a / 10), Math.floor(b / 10)), [2, 5])] });
    }
    if ((m = /finds (\d+) × (\d+) with only (\d+) × (\d+) and (\d) × (\d)\.$/.exec(st))) {
      const a = +m[1], b = +m[2];
      // the two missing parts: tens of one × ones of the other
      const t1 = Math.floor(a / 10) * 10, o1 = a % 10, t2 = Math.floor(b / 10) * 10, o2 = b % 10;
      H.ok(+m[3] === t1 && +m[4] === t2 && +m[5] === o1 && +m[6] === o2, 'eqchoice: the two parts used');
      return Object.assign(pickOne(p, H, (it) => it === t1 + ' × ' + o2 + ' and ' + o1 + ' × ' + t2, 'eqchoice'), { score: [band(Math.max(Math.floor(a / 10), Math.floor(b / 10)), [2, 5])] });
    }
    if ((m = /^Which one is equal to (\d+) × ([\d,]+)\? Circle it\.$/.exec(pr))) {
      const want = +m[1] * N(m[2]);
      return Object.assign(pickOne(p, H, (x) => val(x) === want, 'eqchoice'), { score: [band(N(m[2]), [90, 900])] });
    }
    if ((m = /^Find the missing number\. ([\d,]+) ÷ ___ = ([\d,]+)\. Circle it\.$/.exec(pr))) {
      const n = N(m[1]), q = N(m[2]);
      return Object.assign(pickOne(p, H, (x) => N(x) * q === n, 'eqchoice'), { score: [band(n / q, [20, 35])] });
    }
    if ((m = /^Circle the factor pair of (\d+)\.$/.exec(pr))) {
      const n = +m[1];
      return Object.assign(pickOne(p, H, (x) => val(x) === n, 'eqchoice'), { score: [band(n, [20, 50])] });
    }
    if ((m = /^Circle the way that is the same as ÷ (\d+)\.$/.exec(pr))) {
      const d = +m[1];
      return Object.assign(pickOne(p, H, (x) => { const q = /^÷ (\d+), then ÷ (\d+)$/.exec(x); return q && +q[1] * +q[2] === d; }, 'eqchoice'), { score: [band(d, [10, 18])] });
    }
    if ((m = /^Is ([\d,]+) divisible by 9\? Circle the answer\.$/.exec(pr))) {
      const n = N(m[1]), ds = String(n).split('').reduce((s, x) => s + +x, 0), yes = n % 9 === 0;
      return Object.assign(pickOne(p, H, (x) => x === (yes ? 'Yes' : 'No') + ', the digit sum is ' + ds, 'eqchoice'), { score: [band(n, [99, 999])] });
    }
    H.ok(false, 'eqchoice: a question the solver knows: ' + pr); return {};
  },
  multdiv_remq(p, H) {
    const pr = String(p.prompt), st = String(p.story || ''), f = String(p.frame || '');
    let m;
    if (/^Write the greatest remainder you can have\.$/.test(pr)) {
      const ds = (f.match(/÷ (\d+): \[\]/g) || []).map((x) => +/\d+/.exec(x)[0]);
      H.ok(ds.length === 3, 'remq: three divisors');
      return { answer: ds.map((d) => String(d - 1)), score: [Math.max(...ds) <= 5 ? 0 : Math.max(...ds) <= 9 ? 1 : 2] };
    }
    if ((m = /^Which division has a remainder of (\d+)\? Circle\.$/.exec(pr))) {
      const r = +m[1], ns = p.choices.items.map((x) => /^([\d,]+) ÷ (\d+)$/.exec(x));
      H.ok(ns.every(Boolean), 'remq: four divisions');
      return Object.assign(pickOne(p, H, (x) => { const q = /^([\d,]+) ÷ (\d+)$/.exec(x); return N(q[1]) % +q[2] === r; }, 'remq'), { score: [band(N(ns[0][1]), [99, 999])] });
    }
    if ((m = /^([A-Z][a-z]+) says: ([\d,]+) ÷ (\d+) = ([\d,]+) r (\d+)\.$/.exec(st))) {
      const n = N(m[2]), d = +m[3];
      H.ok(+m[5] >= d && N(m[4]) * d + +m[5] === n, 'remq: the claim adds up, but its remainder is too big');
      return { answer: [H.fmt(Math.floor(n / d)), String(n % d), String(d)], score: [band(n, [99, 999])] };
    }
    if ((m = /^([A-Z][a-z]+) divides a number by (\d+)\. [A-Z][a-z]+ gets a remainder of (\d+)\.$/.exec(st))) {
      const d = +m[2], r = +m[3], ok = r < d, right = ok ? 0 : 1;
      H.ok(p.choices.items[right] === (ok ? 'Yes' : 'No'), 'remq: Yes then No');
      return { answer: [p.choices.items[right]], right, score: [d <= 5 ? 0 : d <= 9 ? 1 : 2] };
    }
    H.ok(false, 'remq: a question the solver knows'); return {};
  },
  multdiv_convert(p, H) {
    const pr = String(p.prompt), f = String(p.frame);
    let m;
    if ((m = /^1 week is 7 days\. Find the days in (\d+) weeks\.$/.exec(pr))) {
      H.ok(f === m[1] + ' × 7 = [] days', 'convert: the weeks frame');
      return { answer: [String(7 * m[1])], score: [band(+m[1], [5, 10])] };
    }
    const u = /1 ([a-zA-Z]+) = ([\d,]+) ([a-zA-Z]+)\.|([\d,]+) ([a-zA-Z]+) = 1 ([a-zA-Z]+)\./.exec(pr);
    H.ok(u, 'convert: the unit fact');
    const big = u[1] || u[6], k = N(u[2] || u[4]), small = u[3] || u[5];
    if ((m = new RegExp(' ([\\d,]+) ' + big + '(?: long)?\\. Find its [a-z]+ in ' + small + '\\.$').exec(pr))) {
      return { answer: [H.fmt(N(m[1]) * k)], score: [band(k, [10, 100])] };
    }
    m = new RegExp(' ([\\d,]+) ' + small + '(?: long)?\\. .* in ' + big + '\\?$').exec(pr);
    H.ok(m && N(m[1]) % k === 0, 'convert: a whole number of ' + big);
    return { answer: [H.fmt(N(m[1]) / k)], score: [band(k, [10, 100])] };
  },
  multdiv_multiples(p, H) {
    const pr = String(p.prompt), f = String(p.frame);
    let m;
    if ((m = /^Write the next multiple of (\d+) after ([\d,]+), and the one before [\d,]+\.$/.exec(pr))) {
      const k = +m[1], n = N(m[2]); H.ok(n % k === 0, 'multiples: a multiple');
      return { answer: [H.fmt(n + k), H.fmt(n - k)], score: [band(n, [40, 100])] };
    }
    m = /^(?:Complete the multiples of|Write the next 3 multiples of) (\d+)\.$/.exec(pr);
    H.ok(m, 'multiples: a list');
    const k = +m[1], given = f.split(', ').filter((x) => x !== '[]').map(N), blanks = f.split(', ').filter((x) => x === '[]').length;
    H.ok(given.every((x, i) => x === k * (i + 1)), 'multiples: the list starts at ' + k);
    const ans = []; for (let i = given.length + 1; i <= given.length + blanks; i++) ans.push(H.fmt(k * i));
    return { answer: ans, score: [[2, 5, 10].includes(k) ? 0 : k <= 4 ? 1 : k <= 9 ? 2 : k <= 12 ? 3 : k <= 19 ? 4 : k <= 29 ? 5 : 6] };
  },
  multdiv_steps10(p, H) {
    const pr = String(p.prompt);
    let m;
    if ((m = /^Show the 2 steps for (\d+) × ([\d,]+)\.$/.exec(pr))) {
      const a = +m[1], bz = N(m[2]), z = Math.pow(10, String(bz).length - 1), b = bz / z, x = a * b;
      return { answer: [String(x), String(x), H.fmt(x * z)], score: [band(z, [10, 100]), a] };
    }
    m = /^Show the 2 steps for ([\d,]+) ÷ (\d+)\.$/.exec(pr);
    H.ok(m && N(m[2]) % 10 === 0, 'steps10: ÷ a tens number');
    const n = N(m[1]), d = N(m[2]), m1 = n / 10, q = m1 / (d / 10);
    H.ok(Number.isInteger(q), 'steps10: exact');
    return { answer: [H.fmt(m1), H.fmt(m1), H.fmt(q)], score: [band(q, [9, 90])] };
  },
  multdiv_mental(p, H) {
    const pr = String(p.prompt), f = String(p.frame);
    let m;
    const cls = (a, b) => (b < 10 ? 0 : Math.max(a, b) < 100 ? 1 : 2);
    if ((m = /^Work out ([\d,]+) \+ ([\d,]+) in your head\.$/.exec(pr))) { const a = N(m[1]), b = N(m[2]); return { answer: [H.fmt(a + b)], score: [cls(a, b)] }; }
    if ((m = /^Work out ([\d,]+) − ([\d,]+) in your head\.$/.exec(pr))) {
      const a = N(m[1]), b = N(m[2]), q = /= ([\d,]+) − ([\d,]+) = \[\]$/.exec(f);
      H.ok(q && N(q[1]) - N(q[2]) === a - b, 'mental: the same difference');
      return { answer: [H.fmt(a - b)], score: [band(b, [9, 99])] };
    }
    if ((m = /^Work out ([\d,]+) − ([\d,]+)\. Count on\.$/.exec(pr))) {
      const a = N(m[1]), b = N(m[2]), q = /^From [\d,]+ to ([\d,]+) is \[\]\n/.exec(f), X = N(q[1]);
      H.ok(X > b && X < a, 'mental: count on through a round number');
      return { answer: [H.fmt(X - b), H.fmt(a - X), H.fmt(a - b)], score: [band(a, [200, 2000])] };
    }
    if (/^(?:Partition|Break apart) to add\.$/.test(pr)) {
      const q = /^([\d,]+) \+ ([\d,]+)\n/.exec(f), a = N(q[1]), b = N(q[2]);
      return { answer: [H.fmt(a - a % 10 + b - b % 10), String(a % 10 + b % 10), H.fmt(a + b)], score: [Math.max(a, b) >= 100 ? 2 : a % 10 + b % 10 < 10 ? 0 : 1] };
    }
    if ((m = /^Round and adjust: QR ([\d,]+) \+ QR ([\d,]+)$/.exec(pr))) {
      const a = N(m[1]), b = N(m[2]), up = (x) => Math.ceil(x / 10) * 10;
      return { answer: [H.fmt(up(a) + up(b)), H.fmt(a + b)], score: [band(Math.max(a, b), [49, 99])] };
    }
    H.ok(false, 'mental: a question the solver knows'); return {};
  },
  multdiv_usefactors(p, H) {
    const pr = String(p.prompt), f = String(p.frame), st = String(p.story || '');
    let m;
    if ((m = /^A [a-z]+ has (\d+) [a-z]+\.$/.exec(st))) {
      const a = +m[1], k = +/in (\d+) [a-z]+\? Use a factor pair of (\d+)\.$/.exec(pr)[1], x = +/ × (\d+) × \[\] = /.exec(f)[1];
      H.ok(k % x === 0 && new RegExp('= ' + a * x + ' × \\[\\] =').test(f), 'usefactors: the first factor and its product');
      return { answer: [String(k / x), String(k / x), H.fmt(a * k)], score: [band(a, [15, 40])] };
    }
    m = /^(\d+) × (\d+) = (\d+) × \[\]$/m.exec(f);
    H.ok(m && +m[1] % +m[3] === 0, 'usefactors: a factor of the first number');
    const a = +m[1], b = +m[2], pp = +m[3];
    return { answer: [String(a / pp * b), H.fmt(a * b)], score: [band(a, [15, 40])] };
  },
  multdiv_tenstory(p, H) {
    const st = String(p.story), nums = (st.replace(/\b1 bus/, '').match(/\d[\d,]*/g) || []).map(N);
    H.ok(nums.length === 2, 'tenstory: two numbers');
    const k = Math.max(...nums), n = Math.min(...nums);
    H.ok(k % 10 === 0 && n < 10, 'tenstory: a tens number and a 1-digit number');
    return { answer: [H.fmt(n * k)], score: [k >= 100 ? 2 : k <= 50 && n <= 5 ? 0 : 1] };
  },
  multdiv_adjprice(p, H) {
    const st = String(p.story);
    let m;
    if ((m = /^(\d+) children go on a trip\. A ticket costs QR (\d+)\.$/.exec(st))) {
      const n = +m[1], c = +m[2], q = /Use (\d+) × (\d+), then adjust\.$/.exec(p.prompt);
      H.ok(q && +q[1] === c && +q[2] === n + 1, 'adjprice: round the children up by 1');
      return { answer: [H.fmt(c * (n + 1)), H.fmt(c * (n + 1)), H.fmt(c * n)], score: [band(n, [9, 39])] };
    }
    m = /^A [a-z]+ costs QR ([\d,]+)\. A school buys (\d+) [a-z]+\.$/.exec(st);
    H.ok(m, 'adjprice: the price story');
    const c = N(m[1]), k = +m[2];
    return { answer: [H.fmt((c + 1) * k), H.fmt(c * k)], score: [band(c, [500, 3500])] };
  }
};

const params = {
  multdiv_count10: [{ form: 'name' }, { form: 'next' }, { form: 'nextq' }, { form: 'say' }, { form: 'frames' }, { form: 'enough' }],
  multdiv_eqchoice: ['dist', 'double', 'part', 'tens', 'adj', 'miss', 'div', 'fpair', 'way', 'nine'].map((f) => ({ form: f })),
  multdiv_remq: [{ form: 'greatest' }, { form: 'which' }, { form: 'fix' }, { form: 'can' }],
  multdiv_convert: [{ dir: 'mul', fr: 'eq' }, { dir: 'div', fr: 'eq', u: 'mass' }, { dir: 'div', fr: 'unit' }, { dir: 'mul', fr: 'unit', u: 'cap' }, { u: 'week', grades: ['G3'] }],
  multdiv_multiples: [{ form: 'seq', grades: ['G3', 'G5'] }, { form: 'seq', wd: 'next3', grades: ['G3', 'G5'] }, { form: 'nb', m: 2, grades: ['G2'] }],
  multdiv_steps10: [{ op: '×' }, { op: '÷' }],
  multdiv_mental: ['plain', 'same', 'near', 'part', 'round'].map((f) => ({ form: f })),
  multdiv_usefactors: [{ form: 'split' }, { form: 'whole' }, { form: 'story' }],
  multdiv_tenstory: [{ ctx: 'ticket' }, { ctx: 'pages' }, { ctx: 'run' }],
  multdiv_adjprice: [{ form: 'price' }, { form: 'count' }]
};

const pages = [
  [[{ type: 'multdiv_eqchoice', params: { grade: 'G4', form: 'part' } }], { count: 6, level: 'mixed' }],
  [[{ type: 'multdiv_remq', params: { grade: 'G4', form: 'greatest' } }], { count: 6, level: 'mixed' }]
];

const DV7 = { dbl: [[2, 5], [6, 10], [11, 12]], treble: [[2, 5], [6, 10], [11, 12]], dd: [[2, 5], [6, 10], [11, 12]], ddd: [[2, 5], [6, 10], [11, 12]],
  tenplus: [[2, 5], [6, 12], [13, 19]], split: [[3, 9], [11, 19], [21, 25]], hd: [[4, 10], [12, 20], [22, 48]], both5: [[11, 13], [14, 19], [21, 29]] };
const dvCls = (f, a) => DV7[f].findIndex((g) => a >= g[0] && a <= g[1]);
solve.multdiv_derive = function (p, H) {
  const pr = String(p.prompt), st = String(p.story || ''), f = String(p.frame);
  let m, form, a, ans;
  if ((m = /^Use the 3s to find the 6s\. 6 is double 3\.$/.exec(pr))) { const q = /^(\d+) × 3 = (\d+)\n\1 × 6 = \[\]$/.exec(f); H.ok(q && +q[2] === 3 * q[1], 'derive: the 3s fact'); a = +q[1]; form = 'dbl'; ans = [6 * a]; }
  else if ((m = /^Treble the 3s fact\. (\d+) × 3 = (\d+)\.$/.exec(pr))) { a = +m[1]; H.ok(+m[2] === 3 * a, 'derive: the 3s fact'); form = 'treble'; ans = [9 * a]; }
  else if ((m = /^Work out (\d+) × 8 another way\. 8 is 4 and 4\.$/.exec(pr))) { a = +m[1]; form = 'dd'; ans = [4 * a, 8 * a]; }
  else if ((m = /^Work out (\d+) × 8\. Double, double, double\.$/.exec(pr))) { a = +m[1]; form = 'ddd'; ans = [2 * a, 4 * a, 8 * a]; }
  else if ((m = /method: (\d+) × 12 = \1 × 10 \+ \1 × 2\.$/.exec(st))) { a = +m[1]; form = 'split'; ans = [10 * a, 2 * a, 12 * a]; }
  else if ((m = /^Use 10 × (\d+) to find 11 × \1\.$/.exec(pr))) { a = +m[1]; form = 'tenplus'; ans = [10 * a, 10 * a, 11 * a]; }
  else if ((m = /^Halve one number\. Double the other\. Work out (\d+) × 5\.$/.exec(pr))) { a = +m[1]; H.ok(a % 2 === 0, 'derive: an even number to halve'); form = 'hd'; ans = [a / 2, 5 * a]; }
  else if ((m = /^([A-Z][a-z]+) and ([A-Z][a-z]+) work out (\d+) × 5\.$/.exec(st))) {
    a = +m[3]; H.ok(m[1] !== m[2], 'derive: two names'); const q = /^(\d+) \+ (\d+) = \[\]\n/.exec(f);
    H.ok(q && +q[1] === 5 * (a - a % 10) && +q[2] === 5 * (a % 10), 'derive: the tens and ones times 5'); form = 'both5'; ans = [5 * a, 10 * a, 10 * a, 5 * a];
  }
  H.ok(form, 'derive: a question the solver knows');
  return { answer: ans.map(String), score: [dvCls(form, a)] };
};
// exact values in thousandths
const th = (s) => { const [w, d = ''] = String(s).replace(/,/g, '').split('.'); return Number(w) * 1000 + Number((d + '000').slice(0, 3)); };
const side = (e) => { const t = e.split(' '); let v = th(t[0]); for (let i = 1; i < t.length; i += 2) { const k = N(t[i + 1]); v = t[i] === '×' ? v * k : v / k; } return v; };
solve.multdiv_cmp10 = function (p, H) {
  const q = /^([\d.,]+(?: [×÷] [\d,]+)+)   \?   ([\d.,]+(?: [×÷] [\d,]+)+)$/.exec(String(p.frame));
  H.ok(q, 'cmp10: two sides');
  const l = side(q[1]), r = side(q[2]), rel = Math.abs(l - r) < 1e-9 ? '=' : l < r ? '<' : '>';
  const right = p.choices.items.indexOf(rel), x = q[1].split(' ')[0], dp = (x.split('.')[1] || '').length;
  return { answer: [rel], right, score: [dp] };
};
params.multdiv_derive = ['dbl', 'treble', 'dd', 'ddd', 'split', 'tenplus', 'hd', 'both5'].map((f) => ({ form: f }));
params.multdiv_cmp10 = [{ op: '×' }, { op: '÷' }];

// the school and trip stories have no person in them (A school buys ..., A box has ...)
module.exports = { strand: 'multdiv7', solve, params, pages, storyNoName: true };
