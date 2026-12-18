// Solvers for the Multiplication and Division round 4 types (Dec 18): Tiny checks, Draw it, Circle the picture,
// Circle all (lessons/regen/strands/multdiv.js, section ROUND 4). Run by the shared runner:
//   node lessons/regen/strands_test.js 60 multdiv
// Each solver works the answer out from the student text and the picture only (counts data-obj things in data-part groups).
'use strict';

const N = (s) => Number(String(s).replace(/,/g, ''));
const objs = (svg) => (String(svg).match(/data-obj="/g) || []).length;
function partOf(svg, name, H) { return H.part(svg, name); }
function factors(n) { const f = []; for (let i = 1; i <= n; i++) if (n % i === 0) f.push(i); return f; }
function isPrime(n) { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
const band = (x, cuts) => { let i = 0; while (i < cuts.length && x > cuts[i]) i++; return i; };

// the claim's truth and its class (the tier it belongs to), from the sentence alone
function claim(s) {
  let m;
  if ((m = /^([\d,]+) × ([\d,]+) = ([\d,]+)$/.exec(s))) {
    const a = N(m[1]), b = N(m[2]), c = N(m[3]);
    if (a <= 1 || b <= 1) { const o = a <= 1 ? b : a; return { truth: a * b === c, kind: 'zero', cls: band(o, [12, 99]) }; }
    const big = Math.max(a, b), small = Math.min(a, b);
    const cls = small >= 13 ? 5 : big >= 1000 ? 4 : big >= 100 ? 3 : big >= 13 ? 2 : ([2, 5, 10].includes(a) || [2, 5, 10].includes(b)) && big <= 10 ? 0 : 1;
    return { truth: a * b === c, kind: 'mul', cls };
  }
  if ((m = /^([\d,]+) ÷ ([\d,]+) = ([\d,]+)$/.exec(s))) {
    const a = N(m[1]), b = N(m[2]), c = N(m[3]), q = a / b;
    const cls = b >= 12 ? (a >= 1000 ? 5 : 4) : a >= 1000 ? 3 : a >= 100 && q >= 12 ? 2 : q >= 12 ? 1 : 0;
    return { truth: q === c, kind: 'div', cls };
  }
  if ((m = /^([\d,]+) ÷ (\d+) = ([\d,]+) r (\d+)$/.exec(s))) {
    const a = N(m[1]), b = +m[2], q = N(m[3]), r = +m[4];
    return { truth: r < b && q * b + r === a, kind: 'rem', cls: b >= 12 ? 3 : a >= 1000 ? 2 : a >= 100 ? 1 : 0 };
  }
  if ((m = /^Half of (\d+) is (\d+)$/.exec(s))) return { truth: +m[1] === 2 * +m[2], kind: 'half', cls: band(+m[1] / 2, [5, 10, 24]) };
  if ((m = /^Double (\d+) is (\d+)$/.exec(s))) return { truth: 2 * +m[1] === +m[2], kind: 'double', cls: band(+m[1], [5, 10, 24]) };
  if ((m = /^([\d,]+) is (even|odd)$/.exec(s))) { const n = N(m[1]); return { truth: (n % 2 === 0) === (m[2] === 'even'), kind: 'even', cls: band(n, [20, 99]) }; }
  if ((m = /^([\d,]+) is a multiple of (\d+)$/.exec(s))) { const n = N(m[1]), d = +m[2]; return { truth: n % d === 0, kind: 'multiple', cls: [2, 5, 10].includes(d) ? 0 : d <= 4 ? 1 : d <= 9 ? 2 : 3 }; }
  if ((m = /^(\d+) is a factor of (\d+)$/.exec(s))) return { truth: +m[2] % +m[1] === 0, kind: 'factor', cls: band(+m[2], [20, 50]) };
  if ((m = /^(\d+), (\d+) and (\d+) are factors of (\d+)$/.exec(s))) { const n = +m[4]; return { truth: [m[1], m[2], m[3]].every((x) => n % +x === 0), kind: 'factors3', cls: band(n, [12, 30]) }; }
  if ((m = /^(\d+) is prime$/.exec(s))) return { truth: isPrime(+m[1]), kind: 'prime', cls: band(+m[1], [20, 50]) };
  if ((m = /^(?:All multiples of (\d+) are multiples of|Every number divisible by (\d+) is divisible by) (\d+)$/.exec(s))) {
    const a = +(m[1] || m[2]), b = +m[3], small = [2, 4, 5, 10];
    return { truth: a % b === 0, kind: 'allmult', cls: small.includes(a) && small.includes(b) ? 0 : Math.max(a, b) >= 12 ? 2 : 1 };
  }
  return null;
}

const solve = {
  multdiv_claim(p, H) {
    if (p.choices.style === 'rows') {
      const cs = p.choices.rows.map((r) => claim(r.text.replace(/\.$/, '')));
      H.ok(cs.every(Boolean), 'multdiv_claim: each line reads as a claim');
      cs.forEach((c, i) => H.ok(p.choices.rows[i].right === (c.truth ? 0 : 1), 'multdiv_claim: each line right'));
      return { answer: cs.map((c) => (c.truth ? 'True' : 'False')), score: [Math.max(...cs.map((c) => c.cls))] };
    }
    const s = p.frame.replace(/\.$/, ''), c = claim(s);
    H.ok(!!c, 'multdiv_claim: the claim reads as a sentence the solver knows');
    H.ok(p.story === '' || /^(Tiny|[A-Z][a-z]+) says:$/.test(p.story), 'multdiv_claim: a name says it');
    const it = p.choices.items, right = c.truth ? 0 : 1;
    H.ok(['True', 'Yes', 'Agree'].includes(it[0]) && it.length === 2, 'multdiv_claim: the positive item first');
    return { answer: [it[right]], right, score: [c.cls] };
  },
  multdiv_fairpic(p, H) {
    const two = (svg) => [objs(H.part(svg, 'g0')), objs(H.part(svg, 'g1'))];
    const cls = (m) => (m <= 3 ? 0 : m <= 5 ? 1 : m <= 8 ? 2 : 3);
    if (p.choices.style === 'picture') {
      const prs = [0, 1, 2].map((i) => two(H.part(p.picture, 'opt' + i)));
      const fair = prs.map((x) => x[0] === x[1] && x[0] > 0);
      H.ok(fair.filter(Boolean).length === 1, 'multdiv_fairpic: exactly one fair picture');
      const right = fair.indexOf(true);
      H.ok(/data-key="1"/.test(p.meta.keyPicture), 'multdiv_fairpic: the key loops the right picture');
      return { answer: ['ABC'[right]], right, score: [cls(Math.max(...prs.flat()))] };
    }
    const g = two(p.picture), right = g[0] === g[1] ? 0 : 1;
    H.ok(g[0] > 0 && g[1] > 0, 'multdiv_fairpic: both groups drawn');
    return { answer: [p.choices.items[right]], right, score: [cls(Math.max(...g))] };
  },
  multdiv_pkdraw(p, H) {
    const n = objs(H.part(p.picture, 'things'));
    let g = 0; while (H.part(p.picture, 'h' + g)) g++;
    const nums = (p.prompt.match(/\d+/g) || []).map(Number);
    H.ok(nums.includes(n) && (nums.includes(g) || /on the plates/.test(p.prompt)), 'multdiv_pkdraw: the words and the picture agree');
    const each = Math.floor(n / g), rem = n % g, one = /teddies/.test(p.prompt) ? 'teddy' : 'plate';
    const kp = p.meta.keyPicture;
    for (let i = 0; i < g; i++) H.ok(objs(H.part(kp, 'h' + i)) === each, 'multdiv_pkdraw: the key shows the same on every plate');
    H.ok(objs(H.part(kp, 'left')) === rem && !H.part(kp, 'things'), 'multdiv_pkdraw: the key shows the left over, the student picture the things');
    const score = [n > 12 ? 3 : g === 2 ? (n <= 4 ? 0 : 1) : 2];
    if (p.choices) { const right = p.choices.items.indexOf(String(each)); return { answer: [String(each)], right, score }; }
    if (p.meta.check === 'teacher') {
      const left = /left over/.test(p.prompt);
      H.ok(left ? rem > 0 : rem === 0, 'multdiv_pkdraw: fair share, or some left over');
      return { answer: [], key: left ? rem + ' left over' : each + ' on each ' + one, score };
    }
    H.ok(rem === 0, 'multdiv_pkdraw: equal groups');
    return { answer: [String(each)], score };
  },
  multdiv_pkgroup(p, H) {
    const n = objs(p.picture), nums = (p.prompt.match(/\d+/g) || []).map(Number), k = nums.find((x) => x !== n);
    H.ok(k >= 2 && k < n, 'multdiv_pkgroup: the group size is in the words');
    const left = /left over|left\?|what is left|Any left/i.test(p.prompt), ans = left ? n % k : Math.floor(n / k);
    H.ok(left ? n % k > 0 : n % k === 0, 'multdiv_pkgroup: no left over when counting groups');
    const score = [n <= 8 ? 0 : n <= 12 ? 1 : n <= 16 ? 2 : 3];
    if (p.choices) return { answer: [String(ans)], right: p.choices.items.indexOf(String(ans)), score };
    return { answer: [String(ans)], score };
  },
  multdiv_oddeven(p, H) {
    const cls = (x) => (x <= 5 ? 0 : x <= 10 ? 1 : x <= 20 ? 2 : x <= 99 ? 3 : 4), w = (x) => (x % 2 ? 'odd' : 'even');
    if (p.choices.style === 'rows') {
      const ns = p.choices.rows.map((r) => N(/^([\d,]+) is$/.exec(r.text)[1]));
      p.choices.rows.forEach((r, i) => H.ok(p.choices.items[r.right] === w(ns[i]), 'multdiv_oddeven: each line right'));
      return { answer: ns.map(w), score: [cls(Math.max(...ns))] };
    }
    const m = /\b(\d[\d,]*)\b/.exec(p.prompt), c = objs(p.picture), n = m ? N(m[1]) : c;
    if (p.picture) H.ok(c === n, 'multdiv_oddeven: the picture shows the number');
    return { answer: [w(n)], right: p.choices.items.indexOf(w(n)), score: [cls(n)] };
  },
  multdiv_circleall(p, H) {
    const m = /^Circle the (\d+) (?:multiples of (\d+)|factors of (\d+)|(prime) numbers|numbers divisible by (\d+)|(even) numbers)\. Write them, smallest first\.$/.exec(p.prompt);
    H.ok(!!m, 'multdiv_circleall: the prompt reads as expected');
    const shown = p.frame.split(/\s+/).map(N);
    const test = m[2] ? (x) => x % +m[2] === 0 : m[3] ? (x) => +m[3] % x === 0 : m[4] ? isPrime : m[5] ? (x) => x % +m[5] === 0 : (x) => x % 2 === 0;
    const good = shown.filter(test).sort((a, b) => a - b);
    H.ok(good.length === +m[1] && shown.length === 6 && new Set(shown).size === 6, 'multdiv_circleall: exactly the said number work');
    const mx = Math.max(...shown);
    const score = m[2] ? [[2, 5, 10].includes(+m[2]) ? 0 : +m[2] <= 4 ? 1 : +m[2] <= 9 ? 2 : 3] : m[3] ? [band(+m[3], [20, 50])] : m[4] ? [band(mx, [20, 50])]
      : m[5] ? [[2, 5, 10].includes(+m[5]) ? 0 : [3, 9].includes(+m[5]) ? 1 : 2] : [band(mx, [20, 99])];
    return { answer: good.map(H.fmt), score };
  }
};

const params = {
  multdiv_claim: [{ kind: 'zero' }, { kind: 'mul', ask: 'yesno', who: 'name' }, { kind: 'div', ask: 'correct' }, { kind: 'half', who: 'name', ask: 'correct' },
    { kind: 'double' }, { kind: 'even', ask: 'correct', who: 'name' }, { kind: 'multiple', ask: 'yesno' }, { kind: 'factor' }, { kind: 'factors3', ask: 'yesno', who: 'name' },
    { kind: 'prime', ask: 'yesno' }, { kind: 'rem' }, { kind: 'allmult' }, { kind: 'allmult', phrase: 'div', ask: 'yesno', who: 'name' }, { kind: 'mul', ask: 'agree' }, { kind: 'zero', who: 'none' }, { kind: 'factor', rows: 1 }, { kind: 'prime', rows: 1 }, { kind: 'mul', rows: 1 }],
  multdiv_fairpic: [{}, { ask: 'fairyes', obj: 'shell' }, { ask: 'equal' }, { ask: 'double' }, { ask: 'same' }, { ask: 'parts' }, { ask: 'pickfair', obj: 'cookie' }, { ask: 'pickeq' }],
  multdiv_pkdraw: [{}, { holder: 'teddies', obj: 'cookie' }, { form: 'onplates', obj: 'apple' }, { form: 'counters', obj: 'counter' }, { ask: 'circle', holder: 'teddies' }, { ask: 'left', obj: 'cookie' },
    { form: 'equal', obj: 'counter' }, { form: 'put', obj: 'coin' }, { obj: 'button', holder: 'teddies' }],
  multdiv_pkgroup: [{}, { circ: 1 }, { ask: 'left' }, { ask: 'left', circ: 1, obj: 'chick' }, { lead: 'Put {k} sheep in each field. How many fields do we need?', obj: 'sheep' },
    { lead: 'Show {k} raisins on each cookie. Count the cookies.', obj: 'raisin' }, { lead: 'Put {n} counters in groups of {k}. How many groups?', unit: 1, obj: 'counter' },
    { lead: 'Show {k} seeds in each pot. Find what is left.', ask: 'left', obj: 'seed' }],
  multdiv_oddeven: [{ form: 'pic' }, { form: 'pic', order: 'eo', lead: 'Show {n} counters in 2 groups. Circle even or odd.' }, { form: 'num', lead: 'Circle the pairs. Is {n} odd or even?' }, { form: 'num' }, { form: 'rows' }],
  multdiv_circleall: [{}, { kind: 'multiple', m: 6 }, { kind: 'factor' }, { kind: 'prime' }, { kind: 'divisible' }, { kind: 'divisible', m: 3 }, { kind: 'even' }]
};

const pages = [
  [[{ type: 'multdiv_claim', params: { grade: 'G3', kind: 'zero' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_fairpic', params: { grade: 'PK', ask: 'fairyes' } }], { count: 6, level: 'same' }],
  [[{ type: 'multdiv_pkdraw', params: { grade: 'PK' } }], { count: 6, level: 'mixed' }],
  [[{ type: 'multdiv_pkgroup', params: { grade: 'PK', circ: 1 } }], { count: 6, level: 'same' }],
  [[{ type: 'multdiv_oddeven', params: { grade: 'G2', form: 'num' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_circleall', params: { grade: 'G3', kind: 'multiple', m: 6 } }], { count: 8, level: 'same' }]
];

module.exports = { strand: 'multdiv4', solve, params, pages, names: ['Tiny'] };
