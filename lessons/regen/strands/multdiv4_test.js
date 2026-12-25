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
  // round 7 kinds (regen-80 round 5): dist, adj, pp, split3, combo, divby
  const val7 = (e) => String(e).split(/ ([+−]) /).reduce((acc, tok, i, arr) => {
    if (i % 2) return acc;
    const v = tok.split(' × ').map(N).reduce((x, y) => x * y, 1);
    return i === 0 ? v : arr[i - 1] === '+' ? acc + v : acc - v;
  }, 0);
  if ((m = /^(\d+) × (\d+) = (\d+) × (\d+) × (\d+)$/.exec(s))) {
    const a = +m[1], b = +m[2], n = m[5] === m[2] ? a : b;
    return { truth: +m[3] * +m[4] * +m[5] === a * b, kind: 'split3', cls: band(n, [9, 20]) };
  }
  if ((m = /^(\d+) × 9 = ([\d,]+) − (\d+)$/.exec(s))) return { truth: N(m[2]) - +m[3] === 9 * +m[1] && N(m[2]) === 10 * +m[1], kind: 'adj', cls: band(+m[1], [5, 12]) };
  if ((m = /^(\d\d) × (\d\d) = (\d+ × \d+(?: \+ \d+ × \d+)+)$/.exec(s))) {
    const a = +m[1], b = +m[2];
    return { truth: val7(m[3]) === a * b, kind: 'pp', cls: band(Math.max(Math.floor(a / 10), Math.floor(b / 10)), [2, 5]) };
  }
  if ((m = /^(\d+) × (\d+) = (\d+ × \d+ \+ \d+(?: × \d+)?)(?: = (\d+))?$/.exec(s))) {
    const a = +m[1], b = +m[2], v = val7(m[3]);
    return { truth: v === a * b && (!m[4] || +m[4] === v), kind: 'dist', cls: b >= 11 ? 2 : b <= 3 ? 0 : 1 };
  }
  if ((m = /^(\d+) [a-z]+ and (\d+) [a-z]+ make (\d+) choices$/.exec(s))) return { truth: +m[1] * +m[2] === +m[3], kind: 'combo', cls: band(Math.max(+m[1], +m[2]), [3, 6]) };
  if ((m = /^To find ([\d,]+) ÷ (\d+), I divide by (\d+), then by (\d+)$/.exec(s))) {
    const n = N(m[1]), d = +m[2];
    return { truth: +m[3] * +m[4] === d && n % d === 0, kind: 'divby', cls: band(n / d, [12, 99]) };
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
      return { answer: [], key: left ? rem + ' left over' : each + (one === 'teddy' ? ' for each ' : ' on each ') + one, score };
    }
    H.ok(rem === 0, 'multdiv_pkdraw: equal groups');
    return { answer: [String(each)], score };
  },
  multdiv_pkgroup(p, H) {
    const n = objs(p.picture), nums = (p.prompt.replace(/(^|\. )\d\. /g, "$1").match(/\d+/g) || []).map(Number), k = nums.find((x) => x !== n);   // not the step numbers "1. ... 2. ..."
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
    { kind: 'prime', ask: 'yesno' }, { kind: 'rem' }, { kind: 'allmult' }, { kind: 'allmult', phrase: 'div', ask: 'yesno', who: 'name' }, { kind: 'mul', ask: 'agree' }, { kind: 'zero', who: 'none' }, { kind: 'factor', rows: 1 }, { kind: 'prime', rows: 1 }, { kind: 'mul', rows: 1 },
    { kind: 'dist' }, { kind: 'dist', res: 1, who: 'tiny' }, { kind: 'adj', who: 'name', ask: 'yesno' }, { kind: 'pp', who: 'name' }, { kind: 'split3', who: 'none' }, { kind: 'combo', who: 'name' }, { kind: 'divby', ask: 'yesno' }],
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

// ---- round 4b: multdiv_lines. Reads the frame's lines and works out every box (independent of the generator).
{
  const lv = (x) => { let s = String(+x.toFixed(6)).replace('.', '').replace(/^0+/, ''); s = s.replace(/0+$/, ''); const m = +s; return m <= 1 ? -1 : m <= 5 ? 0 : m <= 9 ? 1 : m <= 12 ? 2 : m <= 99 ? 3 : m <= 999 ? 4 : m <= 9999 ? 5 : 6; };
  const ev = (seg) => { // × ÷ first
    const terms = []; const ops = []; let cur = seg[0];
    for (let j = 1; j < seg.length; j += 2) { const o = seg[j], x = seg[j + 1]; if (o === '×') cur *= x; else if (o === '÷') cur /= x; else { terms.push(cur); ops.push(o); cur = x; } }
    terms.push(cur); let v = terms[0]; ops.forEach((o, k) => { v = o === '+' ? v + terms[k + 1] : v - terms[k + 1]; }); return v;
  };
  const near = (a, b) => Math.abs(a - b) < 1e-7 * Math.max(1, Math.abs(b));
  const solveSeg = (seg, V) => { // try the box as an unknown: linear, or a divisor
    const at = (x) => ev(seg.map((t) => (t === 'B' ? x : t)));
    const a = at(0), b = at(1), c = at(2);
    if (isFinite(a) && near(b - a, c - b) && !near(a, b)) return (V - a) / (b - a);
    return at(1) / V;
  };
  const show = (x, H) => { const r = +x.toFixed(6); if (Number.isInteger(r)) return H.fmt(r); const [i, d] = String(r).split('.'); return H.fmt(+i) + '.' + d; };
  module.exports.solve.multdiv_lines = function (p, H) {
    const lines = String(p.frame).replace(/^I know: /, '').split('\n').map((l) => l.split(' = ').map((sg) => sg.split(' ').map((t) => (t === '[]' ? 'B' : /^[×÷+−]$/.test(t) ? t : N(t)))));
    const vals = [], boxes = [];
    for (const segs0 of lines) {
      const segs = segs0.map((s) => s.slice());
      if (segs.length === 2 && segs[0].length === 3 && segs[0][0] === 'B' && segs[0][2] === 'B' && segs[1].length === 1 && segs[1][0] === 'B') {
        const x = vals[vals.length - 2], y = vals[vals.length - 1], r = segs[0][1] === '+' ? x + y : x - y;
        boxes.push(x, y, r); vals.push(r); continue;
      }
      let full = segs.filter((s) => !s.includes('B'));
      if (!full.length && segs[0][0] === 'B') { segs[0][0] = vals[vals.length - 1]; boxes.push(vals[vals.length - 1]); full = segs.filter((s) => !s.includes('B')); }
      H.ok(full.length > 0, 'multdiv_lines: each line has a full side');
      const V = ev(full[0]);
      H.ok(full.every((s) => near(ev(s), V)), 'multdiv_lines: the full sides agree');
      for (const s of segs) if (s.includes('B')) { H.ok(s.filter((t) => t === 'B').length === 1, 'multdiv_lines: one box a side'); boxes.push(solveSeg(s, V)); }
      vals.push(V);
    }
    H.ok(boxes.every((b) => isFinite(b) && b >= 0), 'multdiv_lines: every box is a number');
    const shown = (String(p.prompt) + ' ' + String(p.frame)).match(/\d[\d,]*(?:\.\d+)?/g) || [];
    const score = [Math.max(-1, ...shown.map((x) => lv(N(x)))), shown.reduce((a, x) => a + lv(N(x)), 0)];
    return { answer: boxes.map((b) => show(b, H)), score };
  };
  module.exports.params.multdiv_lines = [{},
    { tpl: 'd × c = d × b × B = B × a = B', cls: 'a:0:0,b:0:0,c:1:0,d:3:0', cons: 'a*b=c', lead: 'Use a factor pair of {c}. Complete.', blk: 'iii', c: 0, grades: ['G3'] },
    { tpl: 'd ÷ B = a / B ÷ 10 = b / c ÷ 100 = B', cls: 'a:4:-3,b:4:-2,c:4:-1,d:4:0', cons: 'a*1000=d', lead: 'Find the missing numbers.', blk: 'idd', c: 0, grades: ['G5'] },
    { tpl: 'a × c = B / 1 × c = B / B + B = B', cls: 'a:0:0,b:1:0,c:1:0', cons: 'a+1=b', lead: 'Work out {b} × {c}. Break apart {b} into {a} and 1.', blk: 'iiiii', c: 0, grades: ['G3'] },
    { tpl: 'd ÷ b = B / e ÷ b = B / f ÷ b = B', cls: 'a:0:0,b:0:0,c:3:0,d:3:1,e:3:2,f:5:0', cons: 'a*b=c;c+e=f;c*10=d;c*100=e;d*10=e', lead: '{c} ÷ {b} = {a}. Use it.', blk: 'iii', c: 0, grades: ['G4'] },
    { tpl: 'a × c = B / B × b = B', cls: 'a:0:0,b:0:0,c:0:0', cons: '', lead: 'Write the multiplications for the arrays.', blk: 'iii', c: 0, grades: ['G3'] },
    { tpl: 'd ÷ b = B / d ÷ a = B', cls: 'a:1:0,b:1:0,c:3:0,d:3:1', cons: 'a*b=c;c*10=d', lead: 'Use {a} × {b} = {c}.', blk: 'ii', c: 0, grades: ['G5'] },
    { tpl: 'c × b = d / e × b = B / c × f = B / a × b = B', cls: 'a:1:-1,b:1:0,c:1:0,d:3:0,e:1:1,f:1:2', cons: 'a*10=c;a*100=e;b*c=d;b*100=f;c*10=e', lead: 'Use {c} × {b} = {d}.', blk: 'i3,i3,d3', know: 1, c: 0, grades: ['G5'] },
    { tpl: 'c × 10 = d / c × a = d − B = B / c × b = d + B = B', cls: 'a:1:0,b:2:0,c:3:0,d:3:1', cons: 'c*10=d;1+10=b;10-1=a', lead: 'Use {c} × 10 = {d}.', blk: 'i3,i4,i3,i4', know: 1, c: 0, grades: ['G5'] }];
  module.exports.pages.push([[{ type: 'multdiv_lines', params: { grade: 'G4', tpl: 'a ÷ 10 = B / b ÷ 100 = B / c ÷ 1000 = B', cls: 'a:3:1,b:3:2,c:3:3', cons: 'a*10=b;a*100=c;b*10=c', lead: 'Complete.', blk: 'iii', c: 0 } }], { count: 6, level: 'mixed' }]);
}

// ---- round 4b: multdiv_tfrows and multdiv_pick (read the sentences or the question, work them out)
{
  const ev = (s) => { // "6 × 24" or "4,500 − 99": × ÷ first
    const t = s.trim().split(' ').map((x) => (/^[×÷+−]$/.test(x) ? x : N(x)));
    const terms = []; const ops = []; let cur = t[0];
    for (let j = 1; j < t.length; j += 2) { const o = t[j], x = t[j + 1]; if (o === '×') cur *= x; else if (o === '÷') cur /= x; else { terms.push(cur); ops.push(o); cur = x; } }
    terms.push(cur); let v = terms[0]; ops.forEach((o, k) => { v = o === '+' ? v + terms[k + 1] : v - terms[k + 1]; }); return v;
  };
  const near = (a, b) => Math.abs(a - b) < 1e-7 * Math.max(1, Math.abs(b));
  const lv = (x) => { let s = String(+(+x).toFixed(6)).replace('.', '').replace(/^0+/, '').replace(/0+$/, ''); const m = +s; return m <= 1 ? -1 : m <= 5 ? 0 : m <= 9 ? 1 : m <= 12 ? 2 : m <= 99 ? 3 : m <= 999 ? 4 : m <= 9999 ? 5 : 6; };
  const score = (txt) => { const l = (String(txt).match(/\d[\d,]*(?:\.\d+)?/g) || []).map((x) => lv(N(x))); return [Math.max(-1, ...l), l.reduce((a, x) => a + x, 0)]; };
  const truth = (sn) => { const [l, r] = sn.split(' = '); return near(ev(l), ev(r)); };
  module.exports.solve.multdiv_tfrows = function (p, H) {
    if (p.choices.style === 'rows') {
      const ts = p.choices.rows.map((r) => truth(r.text));
      ts.forEach((t, i) => H.ok(p.choices.rows[i].right === (t ? 0 : 1), 'multdiv_tfrows: each line right'));
      return { answer: ts.map((t) => (t ? 'True' : 'False')), score: score(p.choices.rows.map((r) => r.text).join(' ')) };
    }
    const t = truth(p.frame);
    return { answer: [t ? 'True' : 'False'], right: t ? 0 : 1, score: score(p.frame) };
  };
  const show = (x, H) => { const r = +x.toFixed(6); if (Number.isInteger(r)) return H.fmt(r); const [i, d] = String(r).split('.'); return H.fmt(+i) + '.' + d; };
  module.exports.solve.multdiv_pick = function (p, H) {
    const pr = String(p.prompt), ex = [...pr.matchAll(/[\d,.]*\d(?: [×÷+−] [\d,.]*\d)+/g)].filter((m) => !/^ = [\d,]/.test(pr.slice(m.index + m[0].length)));
    H.ok(ex.length > 0, 'multdiv_pick: the question has a calculation');
    const A = show(ev(ex[ex.length - 1][0]), H), it = p.choices.items;
    H.ok(it.filter((x) => x === A).length === 1, 'multdiv_pick: exactly one choice is the answer');
    const right = it.indexOf(A);
    return { answer: [p.choices.style === 'circle' ? A : 'ABCD'[right]], right, score: score(pr) };
  };
  module.exports.params.multdiv_tfrows = [{},
    { tpl: 'c × b = e / 10 × b + a × b = f / d × b = g', cls: 'a:0:0,b:0:0,c:1:0,d:3:0,e:3:0,f:3:0,g:1:1', cons: 'a+1=b;1+1=a;10-2=c', lead: 'Circle True or False for each one.', tf: 'TTF', off: '0:0,1:0,2:-3', c: 0, grades: ['G3'] },
    { tpl: 'a × c × b = b × c × a', cls: 'a:0:0,b:0:0,c:1:0', cons: '2*a=b', lead: 'Circle True or False.', tf: 'T', off: '', c: 0, grades: ['G3'] }];
  module.exports.params.multdiv_pick = [{},
    { tpl: 'c × a = d / c × b = B', cls: 'a:0:0,b:1:0,c:1:0,d:3:0', cons: '2*a=b;a*c=d', lead: '{c} × {a} = {d}. Which is {c} × {b}? Circle.', blk: 'i3', dis: '-36,v:a:1,cat', at: 2, let: 1, c: 0, grades: ['G3'] },
    { tpl: 'b ÷ a = B', cls: 'a:0:1,b:3:3', cons: '', lead: '{b} ÷ {a} = ? Circle the answer.', blk: 'i3', dis: 'p:-1,p:1,op', at: 1, let: 1, c: 0, grades: ['G5'] },
    { tpl: 'a × 100 = B', cls: 'a:3:-1', cons: '', lead: '', blk: 'i3', dis: 'p:-1,p:1', at: 1, let: 0, c: 0, grades: ['G5'] }];
}

// ---- round 4b: multdiv_circlex (circle all the cards that match)
{
  const ev = (s) => {
    const t = s.trim().split(' ').map((x) => (/^[×÷+−]$/.test(x) ? x : N(x)));
    const terms = []; const ops = []; let cur = t[0];
    for (let j = 1; j < t.length; j += 2) { const o = t[j], x = t[j + 1]; if (o === '×') cur *= x; else if (o === '÷') cur /= x; else { terms.push(cur); ops.push(o); cur = x; } }
    terms.push(cur); let v = terms[0]; ops.forEach((o, k) => { v = o === '+' ? v + terms[k + 1] : v - terms[k + 1]; }); return v;
  };
  const near = (a, b) => Math.abs(a - b) < 1e-7 * Math.max(1, Math.abs(b));
  const lv = (x) => { let s = String(+(+x).toFixed(6)).replace('.', '').replace(/^0+/, '').replace(/0+$/, ''); const m = +s; return m <= 1 ? -1 : m <= 5 ? 0 : m <= 9 ? 1 : m <= 12 ? 2 : m <= 99 ? 3 : m <= 999 ? 4 : m <= 9999 ? 5 : 6; };
  const EX = '[\\d,.]*\\d(?: [×÷+−] [\\d,.]*\\d)*';
  module.exports.solve.multdiv_circlex = function (p, H) {
    const pr = String(p.prompt), lines = String(p.frame).split('\n');
    H.ok(/ Write the letters\.$/.test(pr), 'multdiv_circlex: asks for letters');
    let tgt = null, m;
    if ((m = new RegExp('(?:product of|an answer of|equal|equal to) (' + EX + ')\\.').exec(pr))) tgt = ev(m[1]);
    if ((m = new RegExp('ways that find (' + EX + ')\\.').exec(pr))) tgt = ev(m[1]);
    const right = [];
    lines.forEach((ln, i) => {
      m = /^([a-d])\) (.*)$/.exec(ln); H.ok(m && m[1] === 'abcd'[i], 'multdiv_circlex: lettered cards');
      const parts = m[2].split(' = ');
      let ok;
      if (parts.length === 2) ok = near(ev(parts[0]), ev(parts[1]));
      else { H.ok(tgt != null, 'multdiv_circlex: a target in the question'); ok = near(ev(parts[0]), tgt); }
      if (ok) right.push(m[1]);
    });
    H.ok(right.length >= 1 && right.length < lines.length, 'multdiv_circlex: some right, some wrong');
    const nums = (pr + ' ' + lines.map((l) => l.slice(3)).join(' ')).match(/\d[\d,]*(?:\.\d+)?/g) || [];
    const want = right.join(',');
    const value = (a) => String(a).replace(/ and /g, ', ').split(', ').map((x) => x.trim()).sort().join(',') === want;
    return { answer: [right.join(', ')], value, score: [Math.max(-1, ...nums.map((x) => lv(N(x)))), nums.reduce((a, x) => a + lv(N(x)), 0)] };
  };
  module.exports.params.multdiv_circlex = [{},
    { tpl: 'a × b = c / b × a = c / a × d = c / e × b = c', cls: 'a:1:0,b:2:0,c:3:0,d:1:0,e:0:0', cons: 'a*b=c', cxl: 'Circle all the facts with a product of {c}.', tf: 'TTFF', off: '', eq: 0, c: 0, grades: ['G3'] },
    { tpl: 'e × a = f / f ÷ b = d / b × g = f / i ÷ a = h', cls: 'a:0:0,b:1:0,c:3:0,d:0:1,e:1:1,f:3:1,g:0:2,h:1:2,i:3:2', cons: 'a*b=c;a*e=f;a*100=g;b*g=i;b*10=e;c*10=f;c*100=i;f*10=i', cxl: 'I know {b} × {a} = {c}. Which facts are true?', tf: 'TTFT', off: '1:0,3:0', eq: 1, c: 0, grades: ['G3'] },
    { tpl: 'h ÷ b ÷ b = h ÷ f / h ÷ d ÷ d = h ÷ f / h ÷ c ÷ a = h ÷ f / h ÷ e ÷ b = h ÷ f', cls: 'a:0:0,b:1:0,c:1:0,d:3:0,e:0:1,f:3:0,g:3:0,h:5:0', cons: '3*b=d;2*c=d;2*d=f;a*c=f;b*b=f;f*g=h', cxl: 'Circle all the ways that find {h} ÷ {f}.', tf: 'TFTF', off: '', eq: 0, c: 0, grades: ['G5'] }];
}

// ---- round 4b: multdiv_divcheck (divisible? Yes or No on each line)
module.exports.solve.multdiv_divcheck = function (p, H) {
  const pr = String(p.prompt), rows = p.choices.rows;
  let m = /^Check ([\d,]+) for ([\d, andfor]+)\./.exec(pr), pairs;
  if (m) {
    const n = N(m[1]);
    pairs = rows.map((r) => { const d = /^÷ (\d+)\?$/.exec(r.text); H.ok(!!d, 'multdiv_divcheck: a line the solver knows'); return [n, +d[1]]; });
  } else pairs = rows.map((r) => { const d = /^([\d,]+): ÷ (\d+)\?$/.exec(r.text); H.ok(!!d, 'multdiv_divcheck: a line the solver knows'); return [N(d[1]), +d[2]]; });
  const ans = pairs.map(([n, d]) => (n % d === 0 ? 'Yes' : 'No'));
  ans.forEach((a, i) => H.ok(rows[i].right === (a === 'Yes' ? 0 : 1), 'multdiv_divcheck: each line right'));
  return { answer: ans, score: [Math.max(...pairs.map(([n]) => String(n).length))] };
};
module.exports.params.multdiv_divcheck = [{}, { form: 'check', ds: '3,9', c: 1 }, { form: 'check', ds: '3,6,9', c: 1, exp: 1 }, { form: 'check', ds: '3,9,5', c: 2 },
  { form: 'list', ds: '9', k: 2, c: 0, dl: 'Use the digit sum. Divisible by 9?' }, { form: 'list', ds: '4', k: 3, c: 1, dl: 'Divisible by 4?' }];

// ---- round 4b: multdiv_dbl (doubles in words and boxes)
module.exports.solve.multdiv_dbl = function (p, H) {
  const f = String(p.frame), pr = String(p.prompt), ans = [], ns = [];
  let m;
  if (p.choices) { m = /doubled to make (\d+)/.exec(pr); const n = +m[1] / 2; return { answer: [String(n)], right: p.choices.items.indexOf(String(n)), score: [n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : 3] }; }
  for (const line of f.split('\n')) {
    if ((m = /^Double (\d+) (?:is|=) \[\]\.?$/.exec(line))) { ans.push(String(2 * m[1])); ns.push(+m[1]); }
    else if ((m = /^Double \[\] (?:is|=) (\d+)\.?$/.exec(line))) { ans.push(String(m[1] / 2)); ns.push(m[1] / 2); }
    else if ((m = /^(?:Half of|Halve) \[\] = (\d+)$/.exec(line))) { ans.push(String(2 * m[1])); ns.push(+m[1]); }
    else if ((m = /^(?:Half of|Halve) (\d+) = \[\]$/.exec(line))) { ans.push(String(m[1] / 2)); ns.push(m[1] / 2); }
    else if ((m = /^\[\] \+ \[\] = (\d+)$/.exec(line)) || (m = /^(\d+) = \[\] \+ \[\]$/.exec(line))) { ans.push(String(m[1] / 2), String(m[1] / 2)); ns.push(m[1] / 2); }
    else H.ok(false, 'multdiv_dbl: a line the solver knows: ' + line);
  }
  H.ok(ns.every((x) => Number.isInteger(x)), 'multdiv_dbl: whole numbers');
  const n = Math.max(...ns);
  return { answer: ans, score: [n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : 3] };
};
module.exports.params.multdiv_dbl = [{}, { form: 'back', lead: 'Find the number that was doubled to make {m}.' }, { form: 'backc' }, { form: 'same', grades: ['K', 'G1'] }, { form: 'half', hv: 1 },
  { form: 'dfact', k: 3 }, { form: 'miss', seq: 'Db,Hv,Db' }, { form: 'miss', seq: 'Db,Hb' }, { form: 'is', lead: 'Count {n} and {n}. Complete: double {n} is ___.' }];

// ---- round 4b: multdiv_units
{
  const U = { one: 0, ones: 0, ten: 1, tens: 1, hundred: 2, hundreds: 2, thousand: 3, thousands: 3 };
  module.exports.solve.multdiv_units = function (p, H) {
    const f = String(p.frame); let m, a, k;
    if ((m = /^([\d,]+) (\w+) = \[\] (\w+)$/.exec(f))) { k = N(m[1]); const u = U[m[2]], v = U[m[3]]; a = u > v ? k * 10 ** (u - v) : k / 10 ** (v - u); k = u > v ? k : a; }
    else if ((m = /^How many (\w+) are in ([\d,]+)\? \[\] \w+$/.exec(f))) { const n = N(m[2]); a = n / 10 ** U[m[1]]; k = a; }
    else if ((m = /^How many (\w+) make (\d+) (\w+)\? \[\] \w+$/.exec(f))) { k = +m[2]; a = k * 10 ** (U[m[3]] - U[m[1]]); }
    H.ok(a != null && Number.isInteger(a), 'multdiv_units: a frame the solver knows');
    return { answer: [H.fmt(a)], score: [k === 1 ? 0 : k <= 9 ? 1 : 2] };
  };
  module.exports.params.multdiv_units = [{}, { form: 'rev', u1: 2, u2: 1 }, { form: 'in', u1: 2, u2: 2 }, { form: 'in', u1: 1, u2: 1 }, { form: 'make', u1: 3, u2: 2 }, { form: 'eq', u1: 1, u2: 0, pre: 1 }];
}
