// Solvers for the Fractions round 5 types (18 Dec): Tiny checks, circle the shape, shade it, circle all, lettered picks,
// rows and columns, scaling (lessons/regen/strands/fractions.js, section ROUND 5). Run by the shared runner:
//   node lessons/regen/strands_test.js 60 fractions
// Each solver works the answer out from the student text and the picture only.
'use strict';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
const Q = (n, d = 1) => { const g = gcd(n, d) || 1; return d < 0 ? [-n / g, -d / g] : [n / g, d / g]; };
const qadd = (a, b) => Q(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const qsub = (a, b) => Q(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);
const qmul = (a, b) => Q(a[0] * b[0], a[1] * b[1]);
const qdiv = (a, b) => Q(a[0] * b[1], a[1] * b[0]);
const qeq = (a, b) => a[0] * b[1] === b[0] * a[1];
const qcmp = (a, b) => a[0] * b[1] - b[0] * a[1];
// '3/4', '2 3/4', '0.25', '1,360', '4'
function num(s) {
  s = String(s).replace(/,/g, '');
  let m = /^(\d+) (\d+)\/(\d+)$/.exec(s); if (m) return Q(+m[1] * +m[3] + +m[2], +m[3]);
  m = /^(\d+)\/(\d+)$/.exec(s); if (m) return Q(+m[1], +m[2]);
  m = /^(\d+)(?:\.(\d+))?$/.exec(s); if (m) return Q(Number(m[1] + (m[2] || '')), 10 ** (m[2] || '').length);
  return null;
}
const dpOf = (s) => (String(s).split('.')[1] || '').length;
const WORDS = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, eighth: 8, eighths: 8, tenth: 10, tenths: 10 };
const FR = '(?:\\d+ )?\\d+\\/\\d+';
const DEC = '\\d[\\d,]*(?:\\.\\d+)?';

// the claim's truth and its class (the tier), from the sentence alone
function claim(s, prompt) {
  let m;
  if ((m = /^(Half|A quarter|(\d+)\/(\d+)) of (\d+) (?:is|=) (\d+)$/.exec(s))) {
    const a = m[1] === 'Half' ? [1, 2] : m[1] === 'A quarter' ? [1, 4] : [+m[2], +m[3]], n = +m[4];
    const f = m[1] === 'Half' ? 0 : m[1] === 'A quarter' ? 1 : a[0] === 1 ? 2 : 3;
    return { truth: n * a[0] === +m[5] * a[1], cls: [f, n > 60 ? 1 : 0] };
  }
  if ((m = /^(\d+)\/(\d+) is a unit fraction$/.exec(s))) return { truth: m[1] === '1', cls: [+m[2] <= 4 ? 0 : +m[2] <= 10 ? 1 : 2] };
  if ((m = /^(?:(\d+)\/(\d+)|(\d+) (\w+)) is (less than|equal to|more than) 1 whole$/.exec(s))) {
    const n = +(m[1] || m[3]), d = m[2] ? +m[2] : WORDS[m[4]];
    const rel = n < d ? 'less than' : n === d ? 'equal to' : 'more than';
    return { truth: rel === m[5], cls: [m[2] ? 1 : 0, n > d ? 1 : 0] };
  }
  if ((m = new RegExp('^(' + FR + '|' + DEC + ') (?:is (greater|less) than|(>|<)) (' + FR + '|' + DEC + ')$').exec(s))) {
    const x = num(m[1]), y = num(m[4]), gt = (m[2] || '') === 'greater' || m[3] === '>', c = qcmp(x, y);
    if (/\//.test(m[1])) {
      const a = /(\d+)\/(\d+)/.exec(m[1]), b = /(\d+)\/(\d+)/.exec(m[4]), ds = new Set([+a[2], +b[2]]);
      const k = a[2] === b[2] ? 0 : a[1] === '1' && b[1] === '1' ? 1 : a[1] === b[1] ? 2 : ds.has(10) && ds.has(100) ? 4 : ds.has(100) && ds.has(1000) ? 5 : 3;
      return { truth: gt ? c > 0 : c < 0, cls: [0, k] };
    }
    const dx = dpOf(m[1]), dy = dpOf(m[4]);
    return { truth: gt ? c > 0 : c < 0, cls: [1, Math.max(dx, dy), dx !== dy ? 1 : 0] };
  }
  if ((m = /^(?:After ([\d.]+) comes ([\d.]+)|([\d.]+), ([\d.]+), ([\d.]+))$/.exec(s))) {
    const x = m[1] || m[4], y = m[2] || m[5], dp = dpOf(x), step = Q(1, 10 ** dp);
    if (m[3]) { const p = m[3]; if (!qeq(qadd(num(p), step), num(x))) return null; }
    return { truth: qeq(qadd(num(x), step), num(y)), cls: [dp, Number(x.split('.')[0]) > 0 || /\.99$/.test(x) ? 1 : 0] };
  }
  if ((m = /^([\d.]+) rounds to ([\d.]+)( to 1 decimal place| to the nearest tenth)?$/.exec(s))) {
    const from = dpOf(m[1]), to = m[3] ? 1 : 0, u = Number(m[1].replace('.', '')), sh = 10 ** (from - to);
    const rem = u % sh, dn = (u - rem) / sh, res = rem * 2 >= sh ? dn + 1 : dn;
    const want = to ? (res / 10).toFixed(1) : String(res);
    const next = Math.floor(rem / (sh / 10)), kept = dn % 10;
    const k = next === 5 ? 1 : to && kept === 9 && res > dn ? 2 : 0;
    return { truth: m[2] === want, cls: [from, to, from === 1 && u >= 100 ? 1 : 0, k] };
  }
  if ((m = /^(\d+)\/(\d+) = ([\d.]+)$/.exec(s))) {
    const d = +m[2];
    return { truth: qeq(num(m[1] + '/' + m[2]), num(m[3])), cls: [d === 10 ? 0 : d === 100 ? 1 : d <= 5 ? 2 : 3] };
  }
  if ((m = /^(?:(\d+) ones, (\d+) tenths and (\d+) thousandths|(\d+) ones and (\d+) (tenths|hundredths)|(\d+) thousandths) is ([\d.]+)$/.exec(s))) {
    let v, k;
    if (m[1]) { v = Q(+m[1] * 1000 + +m[2] * 100 + +m[3], 1000); k = 2; }
    else if (m[4]) { v = Q(+m[4] * (m[6] === 'tenths' ? 10 : 100) + +m[5], m[6] === 'tenths' ? 10 : 100); k = m[6] === 'tenths' ? 0 : 1; }
    else { v = Q(+m[7], 1000); k = 3; }
    return { truth: qeq(v, num(m[8])), cls: [k] };
  }
  if ((m = /^(\d+)\/(\d+) = (\d+)\/(\d+)$/.exec(s))) {
    return { truth: qeq(Q(+m[1], +m[2]), Q(+m[3], +m[4])), cls: [m[1] === '1' ? 0 : 1, +m[2] > +m[4] ? 1 : 0] };
  }
  if ((m = new RegExp('^(' + FR + ') ([+−×]) (' + FR + '|\\d+) = (' + FR + '|\\d+)$').exec(s))) {
    const a = num(m[1]), b = num(m[3]), op = m[2], v = op === '+' ? qadd(a, b) : op === '−' ? qsub(a, b) : qmul(a, b), shown = num(m[4]);
    const da = +/\/(\d+)$/.exec(m[1])[1], db = /\//.test(m[3]) ? +/\/(\d+)$/.exec(m[3])[1] : 0;
    const ma = / /.test(m[1]), mb = / /.test(m[3]);
    if (/finished/.test(prompt)) {
      const f = /^(\d+) (\d+)\/(\d+)$/.exec(m[4]);
      if (!f || !qeq(v, shown)) return null;   // a finished-or-not claim always has the right value
      const k = op === '×' ? 2 : da === db ? 0 : (da % db === 0 || db % da === 0) ? 1 : 3;
      return { truth: +f[2] < +f[3], cls: [k] };
    }
    const k = !ma && !mb && da === db ? 0 : ma && !mb && op === '+' ? 1 : ma && !mb ? 2 : !ma && !mb ? 3 : 4;
    return { truth: qeq(v, shown), cls: [k] };
  }
  if ((m = /^([\d.]+) ([+−×÷]) ([\d.]+) = ([\d.,]+)$/.exec(s))) {
    const a = num(m[1]), b = num(m[3]), op = m[2], v = op === '+' ? qadd(a, b) : op === '−' ? qsub(a, b) : op === '×' ? qmul(a, b) : qdiv(a, b);
    return { truth: qeq(v, num(m[4])), cls: ['+−×÷'.indexOf(op)] };
  }
  return null;
}

const solve = {
  fractions_claim(p, H) {
    const s = p.frame.replace(/\.$/, ''), c = claim(s, p.prompt);
    H.ok(!!c, 'fractions_claim: the claim reads as a sentence the solver knows: ' + s);
    if (!c) return { answer: ['?'], score: [0] };
    H.ok(p.story === '' || /^[A-Z][a-z]+ (says|counts):$/.test(p.story), 'fractions_claim: a name says it');
    H.ok(!/\bTiny\b/.test(JSON.stringify([p.story, p.prompt, p.frame, p.steps, p.key])), 'fractions_claim: the name is the problem\'s own name, never Tiny');
    const it = p.choices.items, right = c.truth ? 0 : 1;
    H.ok(['True', 'Yes', 'Agree'].includes(it[0]) && it.length === 2, 'fractions_claim: the positive item first');
    const want = /True or False/.test(p.prompt) ? 'True' : /Agree/.test(p.prompt) ? 'Agree' : 'Yes';
    H.ok(it[0] === want, 'fractions_claim: the items are the ones the prompt names');
    return { answer: [it[right]], right, score: c.cls };
  }
};

const params = {
  fractions_claim: ['fracof', 'unit', 'whole', 'cmpfrac', 'cmpdec', 'next', 'round', 'fracdec', 'pvw', 'mixsum', 'decsum', 'equiv'].map((k, i) => ({ kind: k, ask: ['tf', 'yesno', 'agree'][i % 3] }))
    .concat([].concat(...Object.entries({ fracof: 5, unit: 3, whole: 3, cmpfrac: 6, cmpdec: 4, next: 4, round: 6, fracdec: 4, pvw: 4, mixsum: 5, finished: 4, decsum: 4, equiv: 3 })
      .map(([k, n]) => Array.from({ length: n }, (x, i) => ({ kind: k, tier: i, ask: k === 'finished' ? 'finished' : 'yesno', grades: ['G4'] })))))
    .concat([{ kind: 'finished', ask: 'finished' }, { kind: 'cmpdec', sym: 1, who: 'none' }, { kind: 'fracof', eq: 1, exp: 1 }, { kind: 'next', form: 'count', ask: 'yesno' }, { kind: 'cmpfrac', sym: 1, ask: 'yesno' }])
};

const pages = [
  [[{ type: 'fractions_claim', params: { grade: 'G4', kind: 'round', ask: 'tf' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'fractions_claim', params: { grade: 'G3', kind: 'cmpdec', ask: 'yesno' } }], { count: 8, level: 'same' }]
];

module.exports = { strand: 'fractions5', solve, params, pages, names: ['Tiny'] };
