// Checker for the claim-then-box family (cb_* types, lessons/regen/types/claim.js), run by lessons/regen/regen_test.js.
// Every answer is worked out from the student-facing text and picture only (never p.values or p.meta): the solver reads
// the claim, works out on its own whether it is right (the item to circle) and the right fact (the boxes).
'use strict';
const R = require('../regen.js');
const P10 = (k) => Math.pow(10, k);
const W = { zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, thirteen: 13,
  fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60,
  seventy: 70, eighty: 80, ninety: 90 };
// "seven million, sixty thousand, five hundred twenty-six" -> 7060526 (read word by word, not with the engine's words())
function fromWords(s) {
  let total = 0, group = 0;
  for (const w of s.replace(/,/g, ' ').split(/\s+/).filter(Boolean)) {
    if (w === 'hundred') group *= 100;
    else if (w === 'thousand') { total += group * 1000; group = 0; } else if (w === 'million') { total += group * 1e6; group = 0; } else group += w.split('-').reduce((a, x) => { if (!(x in W)) throw new Error('word ' + x); return a + W[x]; }, 0);
  }
  return total + group;
}
function quoteOf(p, H, what) {
  const m = /Tiny says: \u201c(.*)\.\u201d$/.exec(p.story);
  H.ok(!!m, what + ': Tiny says: "the claim."');
  return m ? m[1] : '';
}
// the circled item and the common checks; truth worked out by the solver
function circle(p, H, what, truth, yn) {
  const items = yn ? ['Yes', 'No'] : ['True', 'False'];
  H.ok(JSON.stringify(p.choices.items) === JSON.stringify(items), what + ': the items are ' + items.join(' and ') + ' (in that order)');
  H.ok(p.choices.boxes === true && p.frame.indexOf('[]') >= 0, what + ': a row to circle, then the boxes');
  H.ok(/Then write the numbers?\.$/.test(p.prompt), what + ': the prompt asks for the number too');
  return truth ? 0 : 1;
}
function askYN(p) { return /^Is Tiny right\? Circle Yes or No\./.test(p.prompt); }
function askTF(p, H, what) { const tf = /^Circle True or False\./.test(p.prompt); H.ok(tf || askYN(p), what + ': Circle True or False, or Is Tiny right?'); return !tf; }

const solve = {
  cb_powers(p, H) {
    if (/^Is \d/.test(p.prompt)) {
      const m = /^Is ([\d,]+) × ([\d,]+) × ([\d,]+) the same as ([\d,]+) × ([\d,]+)\? Circle Yes or No\./.exec(p.prompt);
      H.ok(!!m && p.story === '', 'cb_powers same: the question');
      const n = H.num(m[1]), a = H.num(m[2]), b = H.num(m[3]), c = H.num(m[5]);
      H.ok(H.num(m[4]) === n, 'cb_powers same: the same number both sides');
      H.ok(p.frame === m[1] + ' × ' + m[2] + ' × ' + m[3] + ' = []\n' + m[4] + ' × ' + m[5] + ' = []', 'cb_powers same: the frame');
      return { correct: [circle(p, H, 'cb_powers', n * a * b === n * c, true)], answer: [H.fmt(n * a * b), H.fmt(n * c)], score: [Math.log10(a * b), H.digits(n)] };
    }
    const yn = askTF(p, H, 'cb_powers'), q = /^× ([\d,]+), then × ([\d,]+) is × ([\d,]+)$/.exec(quoteOf(p, H, 'cb_powers'));
    const f = /^([\d,]+) × ([\d,]+) × ([\d,]+) = \[\]$/.exec(p.frame);
    const a = H.num(q[1]), b = H.num(q[2]), c = H.num(q[3]), n = H.num(f[1]);
    H.ok(H.num(f[2]) === a && H.num(f[3]) === b, 'cb_powers: the box multiplies by the same powers of 10');
    return { correct: [circle(p, H, 'cb_powers', a * b === c, yn)], answer: [H.fmt(n * a * b)], score: [Math.log10(a * b), H.digits(n)] };
  },
  cb_next(p, H) {
    let m = /^Tiny counts in 50s: \u201c([\d,]+), ([\d,]+), ([\d,]+), ([\d,]+)\.\u201d$/.exec(p.story);
    if (m) {
      const yn = askTF(p, H, 'cb_next'), a = [1, 2, 3].map((i) => H.num(m[i])), claim = H.num(m[4]);
      H.ok(a[1] - a[0] === 50 && a[2] - a[1] === 50, 'cb_next fifty: the count goes up in 50s');
      H.ok(p.frame === 'After ' + m[3] + ' comes [].', 'cb_next fifty: the box');
      const nx = a[2] + 50, c = a[2];
      const kind = c % 50 ? 4 : c === 950 ? 3 : c >= 550 ? 2 : c % 100 ? 1 : 0;
      return { correct: [circle(p, H, 'cb_next', claim === nx, yn)], answer: [H.fmt(nx)], score: [kind] };
    }
    const yn = askTF(p, H, 'cb_next');
    m = /^After (\d+) comes (\d+)$/.exec(quoteOf(p, H, 'cb_next'));
    H.ok(!!m, 'cb_next: After x comes y');
    const x = +m[1];
    H.ok(p.frame === 'After ' + m[1] + ' comes [].', 'cb_next: the box');
    return { correct: [circle(p, H, 'cb_next', +m[2] === x + 1, yn)], answer: [String(x + 1)], score: [x <= 18 ? 0 : x < 50 ? 1 : x < 99 ? 2 : 3] };
  },
  cb_calc(p, H) {
    const yn = askTF(p, H, 'cb_calc'), c = quoteOf(p, H, 'cb_calc');
    let m;
    if ((m = /^([\d,]+) × ([\d,]+) = ([\d,]+)$/.exec(c))) {
      const a = H.num(m[1]), b = H.num(m[2]), ans = a * b, UN = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands'];
      const i = String(a).length - 1, j = String(b).length - 1, d1 = a / P10(i), d2 = b / P10(j);
      H.ok(d1 === Math.floor(d1) && d2 === Math.floor(d2) && d1 < 10 && d2 < 10 && j >= 1, 'cb_calc: a basic fact with multiples of 10');
      H.ok(p.frame === d1 + ' ' + UN[i] + ' × ' + d2 + ' ' + UN[j] + ' = [] ' + UN[i + j] + '\n' + m[1] + ' × ' + m[2] + ' = []', 'cb_calc: the place value line, then the number sentence');
      return { correct: [circle(p, H, 'cb_calc', H.num(m[3]) === ans, yn)], answer: [String(d1 * d2), H.fmt(ans)], score: [i + j, (d1 * d2) % 10 === 0 ? 1 : 0] };
    }
    if ((m = /^([\d,]+) ÷ ([\d,]+) = ([\d,]+)$/.exec(c))) {
      const a = H.num(m[1]), b = H.num(m[2]);
      H.ok(a % b === 0, 'cb_calc: divides exactly');
      H.ok(p.frame === m[1] + ' ÷ ' + m[2] + ' = []', 'cb_calc: the box');
      return { correct: [circle(p, H, 'cb_calc', H.num(m[3]) * b === a, yn)], answer: [H.fmt(a / b)], score: [H.digits(a), H.digits(b)] };
    }
    m = /^The (\d) in ([\d,]+) is ([\d,]+) times the (\d) in ([\d,]+)$/.exec(c);
    H.ok(!!m && m[1] === m[4], 'cb_calc: the same digit in two numbers');
    const x = H.num(m[2]), y = H.num(m[5]), k = x / y;
    H.ok(String(x).replace(/0+$/, '') === m[1] && String(y).replace(/0+$/, '') === m[1], 'cb_calc: each number is the digit and zeros');
    H.ok(p.frame === m[2] + ' is [] times ' + m[5] + '.', 'cb_calc: the box');
    return { correct: [circle(p, H, 'cb_calc', H.num(m[3]) === k, yn)], answer: [H.fmt(k)], score: [Math.log10(k), H.digits(x)] };
  },
  cb_round(p, H) {
    const yn = askTF(p, H, 'cb_round'), m = /^([\d,]+) rounded to the nearest ([\d,]+) is ([\d,]+)$/.exec(quoteOf(p, H, 'cb_round'));
    const n = H.num(m[1]), pl = H.num(m[2]), lo = Math.floor(n / pl) * pl, ans = n - lo >= pl / 2 ? lo + pl : lo;
    H.ok(p.frame === m[1] + ' rounded to the nearest ' + m[2] + ' is [].', 'cb_round: the box rounds the same number');
    const k = Math.round(Math.log10(pl)), dd = Math.floor(n / P10(k - 1)) % 10, dk = Math.floor(n / pl) % 10;
    const kind = n < pl ? 0 : dk === 9 && dd >= 5 ? 3 : dd === 5 ? 2 : 1;
    return { correct: [circle(p, H, 'cb_round', H.num(m[3]) === ans, yn)], answer: [H.fmt(ans)], score: [H.digits(n), kind] };
  },
  cb_units(p, H) {
    const yn = askTF(p, H, 'cb_units');
    let m;
    if ((m = /^Tiny has (\d+) groups? of 10\. Tiny has (\d+) more\. Tiny says: \u201cThat is ([\d,]+)\.\u201d$/.exec(p.story))) {
      const g = +m[1], k = +m[2], ans = g * 10 + k;
      H.ok(p.frame === 'The number is [].', 'cb_units groups: the box');
      return { correct: [circle(p, H, 'cb_units', H.num(m[3]) === ans, yn)], answer: [H.fmt(ans)], score: [1, k < 10 ? 0 : k === 10 ? 2 : 3, g >= 5 ? 1 : 0] };
    }
    const c = quoteOf(p, H, 'cb_units');
    if ((m = /^(\d+) tens is equal to ([\d,]+)$/.exec(c))) {
      const t = +m[1];
      H.ok(p.frame === t + ' tens = []', 'cb_units tens: the box');
      return { correct: [circle(p, H, 'cb_units', H.num(m[2]) === t * 10, yn)], answer: [H.fmt(t * 10)], score: [0, t <= 5 ? 0 : t <= 9 ? 1 : 2] };
    }
    if ((m = /^(1 ten|\d+ tens) and (\d+) ones is ([\d,]+)$/.exec(c))) {
      const t = parseInt(m[1], 10), o = +m[2];
      H.ok(o >= 10 && p.frame === m[1] + ' and ' + o + ' ones is [].', 'cb_units flex: more than 9 ones; the box');
      return { correct: [circle(p, H, 'cb_units', H.num(m[3]) === t * 10 + o, yn)], answer: [H.fmt(t * 10 + o)], score: [2, t >= 7 ? 1 : 0, o >= 13 ? 1 : 0] };
    }
    if ((m = /^([\d,]+) is ([\d,]+) (tens|ones)$/.exec(c))) {
      const x = H.num(m[1]), y = H.num(m[2]), right = m[3] === 'tens' ? y * 10 === x : y === x;
      H.ok(x % 10 === 0 && p.frame === m[1] + ' = [] tens', 'cb_units ones: a multiple of 10; the box');
      return { correct: [circle(p, H, 'cb_units', right, yn)], answer: [H.fmt(x / 10)], score: [4, H.digits(x), x % 100 === 0 && x >= 100 ? 1 : 0] };
    }
    // place value parts in any order: "8 ones, 3 hundreds and 9 tens is 839"
    m = /^(.*) is ([\d,]+)$/.exec(c);
    const val = { hundred: 100, ten: 10, one: 1 }, parts = m[1].split(/, | and /).map((s) => /^(\d) (hundred|ten|one)s?$/.exec(s));
    H.ok(parts.every(Boolean) && new Set(parts.map((x) => x[2])).size === parts.length, 'cb_units order: each place once');
    const ans = parts.reduce((a, x) => a + +x[1] * val[x[2]], 0);
    H.ok(p.frame === 'The number is [].', 'cb_units order: the box');
    const hund = parts.some((x) => x[2] === 'hundred') ? 1 : 0;
    return { correct: [circle(p, H, 'cb_units', H.num(m[2]) === ans, yn)], answer: [H.fmt(ans)], score: [3, hund, hund && parts.length === 2 ? 1 : 0] };
  },
  cb_count(p, H) {
    const yn = askTF(p, H, 'cb_count'), m = /^There (?:are|is) (\d+) ([a-z ]+)$/.exec(quoteOf(p, H, 'cb_count')), n = H.countObjects(p.picture);
    H.ok(/^There are \[\] [a-z ]+\.$/.test(p.frame), 'cb_count: the box');
    const scatter = /aria-label="objects"/.test(p.picture) ? 1 : 0, bucket = [3, 5, 10, 20, 50, 99].findIndex((x) => n <= x);
    return { correct: [circle(p, H, 'cb_count', +m[1] === n, yn)], answer: [String(n)], score: [bucket, scatter] };
  },
  cb_midpoint(p, H) {
    const yn = askTF(p, H, 'cb_midpoint'), m = /^The midpoint of ([\d,]+) and ([\d,]+) is ([\d,]+)$/.exec(quoteOf(p, H, 'cb_midpoint'));
    const a = H.num(m[1]), b = H.num(m[2]), mid = (a + b) / 2;
    H.ok(p.frame === 'The midpoint is [].' && b > a && mid === Math.floor(mid), 'cb_midpoint: the box; a whole midpoint');
    return { correct: [circle(p, H, 'cb_midpoint', H.num(m[3]) === mid, yn)], answer: [H.fmt(mid)], score: [Math.log10(b - a)] };
  },
  cb_words(p, H) {
    const yn = askTF(p, H, 'cb_words'), m = /^Tiny writes ([a-z ,-]+) as ([\d,]+)\.$/.exec(p.story);
    H.ok(!!m, 'cb_words: what Tiny writes');
    const n = fromWords(m[1]);
    H.ok(p.frame === (n < 1000 ? m[1] + ' = []' : 'The number is [].'), 'cb_words: the box reads the same words (a long number: The number is)');
    const g = [Math.floor(n / 1e6), Math.floor(n / 1e3) % 1000, n % 1000];
    const score = n < 1000 ? [3, n % 10 === 0 ? 0 : Math.floor(n / 10) % 10 === 0 ? 2 : 1] : [H.digits(n), g[1] < 100 ? 1 : 0];
    return { correct: [circle(p, H, 'cb_words', H.num(m[2]) === n, yn)], answer: [H.fmt(n)], score };
  }
};

const PARAMS = {
  cb_powers: [{}, { ask: 'yesno' }, { form: 'same' }],
  cb_calc: [{ op: 'mul' }, { op: 'mul', ask: 'yesno' }, { op: 'div' }, { op: 'div', ask: 'yesno' }, { op: 'times' }, { op: 'times', ask: 'yesno' }],
  cb_round: [{ place: 10 }, { place: 10, ask: 'yesno' }, { place: 100 }, { place: 1000, grades: 'G4 G5' }],
  cb_units: [{ form: 'tens' }, { form: 'tens', ask: 'yesno' }, { form: 'groups', grades: 'G1 G2' }, { form: 'flex', grades: 'G1 G2' }, { form: 'order', ask: 'yesno', grades: 'G2' }, { form: 'ones', ask: 'yesno', grades: 'G2' }],
  cb_count: [{}, { ask: 'yesno' }],
  cb_midpoint: [{}, { ask: 'yesno' }],
  cb_words: [{}, { ask: 'yesno' }],
  cb_next: [{ grades: 'K G1' }, { ask: 'yesno', grades: 'K G1' }, { grades: 'G2' }, { ask: 'yesno', grades: 'G2' }, { tier: 2, grades: 'K' }, { ask: 'yesno', tier: 3, grades: 'G2' }]
};
function extra(H) {
  for (const t of Object.keys(PARAMS)) {
    const demo = R.TYPES[t].demo || [];
    H.ok(demo.length >= 2, t + ': has demo entries from real lesson problems');
    for (const d of demo) {
      const p = R.build(t, d.params, d.values), s = solve[t](canon(p, H, t), H);
      H.ok(s.correct[0] === p.choices.right && p.answer === p.choices.items[s.correct[0]] + '; ' + s.answer.join(', '), t + ' demo ' + d.label + ': answer is correct');
      H.ok(!!d.src, t + ' demo: names its lesson');
    }
  }
}
// the local name (regen.js nameMistakes) is read as "Tiny" again, after checking it is one of the names and used all through
const NAMES = R.kit.MISTAKE_NAMES;
function canon(p, H, t) {
  const all = JSON.stringify(p);
  H.ok(!/\bTiny\b/.test(all), t + ': no "Tiny" left in the problem');
  const used = NAMES.filter((n) => new RegExp('\\b' + n + '\\b').test(all));
  if (!used.length) return p;   // a plain question (Is 46 x 10 x 10 the same as 46 x 20?) names no one
  H.ok(used.length === 1, t + ': one local name all through the problem (' + used.join(', ') + ')');
  const rx = new RegExp('\\b' + used[0] + '\\b', 'g');
  return JSON.parse(all, (k, v) => (typeof v === 'string' ? v.replace(rx, 'Tiny') : v));
}
const wrapped = {};
Object.keys(solve).forEach((t) => { wrapped[t] = function (p, H) { return solve[t](canon(p, H, t), H); }; });
module.exports = { solve: wrapped, PARAMS, extra };
