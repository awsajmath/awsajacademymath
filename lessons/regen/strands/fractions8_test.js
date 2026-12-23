// Solvers for the Fractions round 8 types (r4, 18 Dec): fractions_missing, fractions_three, fractions_story2
// (lessons/regen/strands/fractions.js, section ROUND 8). Run by the shared runner:
//   node lessons/regen/strands_test.js 60 fractions
// They read only the frame, the story and the picture's colored parts, and work the answers out with exact fractions.
'use strict';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
const Q = (n, d = 1) => { const g = gcd(n, d) || 1; return d < 0 ? [-n / g, -d / g] : [n / g, d / g]; };
const qadd = (a, b) => Q(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const qsub = (a, b) => Q(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);
const qmul = (a, b) => Q(a[0] * b[0], a[1] * b[1]);
const qcmp = (a, b) => a[0] * b[1] - b[0] * a[1];
function num(s) {
  s = String(s).replace(/,/g, '');
  let m = /^(\d+) (\d+)\/(\d+)$/.exec(s); if (m) return Q(+m[1] * +m[3] + +m[2], +m[3]);
  m = /^(\d+)\/(\d+)$/.exec(s); if (m) return Q(+m[1], +m[2]);
  m = /^(\d+)(?:\.(\d+))?$/.exec(s); if (m) return Q(Number(m[1] + (m[2] || '')), 10 ** (m[2] || '').length);
  return null;
}
const parts = (s) => { const m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(s); return m ? { w: +(m[1] || 0), n: +m[2], d: +m[3] } : { w: +s, n: 0, d: 1 }; };
const dpOf = (s) => (String(s).split('.')[1] || '').length;
function fracOut(a) {
  const w = Math.floor(a[0] / a[1]), n = a[0] % a[1];
  if (n === 0) return [String(w)];
  return w ? [String(w), String(n), String(a[1])] : [String(n), String(a[1])];
}
function decOut(a) {
  let k = 0;
  while ((a[0] * 10 ** k) % a[1] && k < 6) k++;
  const v = Math.round(a[0] * 10 ** k / a[1]), s = String(v).padStart(k + 1, '0');
  return k ? s.slice(0, s.length - k) + '.' + s.slice(s.length - k) : s;
}
const money = (a) => { const h = a[0] * 100 / a[1], s = String(Math.round(h)).padStart(3, '0'); return s.slice(0, -2) + '.' + s.slice(-2); };
const FR = '(\\d+ \\d+\\/\\d+|\\d+\\/\\d+|\\d+)';
const D = '(\\d+(?:\\.\\d+)?)';
const fmtN = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');

const ADD_IDS = ['sp', 'si', 'rp', 'th', 'rm', 'ma', 'ws', 'wr', 'nm', 'nw'], SUB_IDS = ['sp', 'si', 'rp', 'rn'];

const solve = {
  fractions_missing(p, H) {
    let m = /^(\d+)\/(\d+) = (\[\]\/\d+(?: \+ \[\]\/\d+)+)$/.exec(p.frame);
    if (m) {
      const N = +m[1], d = +m[2], boxes = m[3].split(' + ').length;
      H.ok(/^Look at the colors\./.test(p.prompt), 'fractions_missing: colors prompt');
      const fills = [...H.part(p.picture, 'bar0').matchAll(/<rect [^>]*fill="([^"]+)"/g)].map((x) => x[1]);
      H.ok(fills.length === d, 'fractions_missing: the bar has ' + d + ' equal parts');
      const runs = [];
      fills.forEach((f) => { if (f === '#fff') return; if (runs.length && runs[runs.length - 1].f === f) runs[runs.length - 1].k++; else runs.push({ f, k: 1 }); });
      H.ok(new Set(runs.map((x) => x.f)).size === runs.length && runs.length === boxes, 'fractions_missing: one color for each box');
      H.ok(runs.reduce((s, x) => s + x.k, 0) === N, 'fractions_missing: the colors make ' + N + '/' + d);
      return { answer: runs.map((x) => String(x.k)), score: [boxes, d > 6 ? 1 : 0] };
    }
    m = /^(.+?) ([+−]) (\[\]\/(\d+)|\[\] \[\]\/(\d+)|\[\]) = (.+)$/.exec(p.frame);
    H.ok(!!m, 'fractions_missing: a sum with one missing part: ' + p.frame);
    const sub = m[2] === '−', a = num(m[1]), c = num(m[6]), pa = parts(m[1]), pc = parts(m[6]);
    const x = sub ? qsub(a, c) : qsub(c, a);
    H.ok(x[0] > 0, 'fractions_missing: the missing part is more than 0');
    const ids = sub ? SUB_IDS : ADD_IDS;
    if (m[4]) {
      const L = +m[4], X = x[0] * L / x[1];
      H.ok(Number.isInteger(X), 'fractions_missing: the numerator over ' + L + ' is a whole number');
      H.ok(/^Find the missing numerator\.$/.test(p.prompt), 'fractions_missing: numerator prompt');
      let id;
      if (pa.d === L && pc.d === L && !pa.w && !pc.w) id = qcmp(sub ? a : c, Q(1)) > 0 ? 'si' : 'sp';
      else if (pa.w) id = 'ma';
      else if (pa.d === 10 && L === 100) id = 'th';
      else if (pc.w) id = 'rm';
      else id = 'rp';
      return { answer: [String(X)], score: [ids.indexOf(id)] };
    }
    if (m[5]) {
      const L = +m[5], w = Math.floor(x[0] / x[1]), rest = qsub(x, Q(w)), n = rest[0] * L / rest[1];
      H.ok(Number.isInteger(n) && w >= 1 && n >= 1, 'fractions_missing: a mixed number over ' + L);
      return { answer: [String(w), String(n)], score: [ids.indexOf(pa.d === L && pc.d === L ? 'ws' : 'wr')] };
    }
    return { answer: fracOut(x), score: [ids.indexOf(sub ? 'rn' : pc.d === 1 ? 'nw' : 'nm')] };
  },
  fractions_three(p, H) {
    const m = /^(.+) = \[\]$/.exec(p.frame), toks = m[1].split(/ ([+−]) /);
    H.ok(toks.length === 5, 'fractions_three: three fractions');
    let t = num(toks[0]);
    const fs = [toks[0], toks[2], toks[4]].map(parts), ops = [toks[1], toks[3]];
    for (let i = 1; i < 5; i += 2) { t = toks[i] === '+' ? qadd(t, num(toks[i + 1])) : qsub(t, num(toks[i + 1])); H.ok(t[0] > 0, 'fractions_three: stays more than 0'); }
    const ds = fs.map((f) => f.d), mx = Math.max(...ds);
    let sc;
    if (ops.join('') === '++') sc = ds.every((d) => d === ds[0]) ? 0 : ds.every((d) => mx % d === 0) ? 1 : 2;
    else sc = ops.join('') === '−−' ? 4 : 3;
    return { answer: fracOut(t), score: [sc] };
  },
  fractions_family(p, H) {
    const m = /^(\d+)\/(\d+) = \[\]\/(\d+) = \[\]\/(\d+)$/.exec(p.frame), a = +m[1], b = +m[2], c = +m[3], e = +m[4];
    const bars = [0, 1, 2].map((i) => [...H.part(p.picture, 'bar' + i).matchAll(/<rect [^>]*fill="([^"]+)"/g)].map((x) => x[1]));
    H.ok(bars[0].length === b && bars[1].length === c && bars[2].length === e, 'fractions_family: the bars have ' + [b, c, e].join(', ') + ' parts');
    H.ok(bars[0].filter((f) => f !== '#fff').length === a, 'fractions_family: the top bar shows ' + a + '/' + b);
    H.ok((a * c) % b === 0 && (a * e) % b === 0, 'fractions_family: whole-number numerators');
    const down = c < b, unit = gcd(a, b) === 1 && a === 1, f2 = e / b;
    return { answer: [String(a * c / b), String(a * e / b)], score: [down ? 4 : (unit ? 0 : 2) + (f2 === 4 ? 1 : 0)] };
  },
  fractions_twoways(p, H) {
    const m = new RegExp('^(?:' + FR + ' × (\\d+)|(\\d+) × ' + FR + ') = \\[\\]\\/(\\d+) = \\[\\] \\[\\]\\/(\\d+)$').exec(p.frame);
    H.ok(!!m && m[5] === m[6], 'fractions_twoways: frame ' + p.frame);
    const x = parts(m[1] || m[4]), k = +(m[2] || m[3]), N = (x.w * x.d + x.n) * k, d = +m[5];
    H.ok(d === x.d && N > d && N % d !== 0, 'fractions_twoways: more than 1, not a whole number');
    return { answer: [String(N), String(Math.floor(N / d)), String(N % d)], score: [x.w ? 3 : x.n > 1 ? 2 : d === 2 && k <= 5 ? 0 : 1] };
  },
  fractions_story2(p, H) {
    const s = p.story;
    let m;
    if ((m = /has 10 (\w+)\. The 10 \1 are 1 whole\./.exec(s))) {
      const g = [...s.matchAll(/gives (\d+) \w+ to/g)].map((x) => +x[1]), left = 10 - g.reduce((a, b) => a + b, 0);
      H.ok(left > 0, 'fractions_story2: some are left');
      return { answer: [String(left), '10'], score: [g.length] };
    }
    if (/has 1 m of string \(100 cm\)\./.test(s)) {
      const g = [...s.matchAll(/cuts (\d+) cm for/g)].map((x) => +x[1]), left = 100 - g.reduce((a, b) => a + b, 0);
      return { answer: [String(left), decOut(Q(left, 100))], score: [g.length] };
    }
    if ((m = new RegExp('^A bottle has ' + D + ' L of juice\\. \\w+ drinks ' + D + ' L\\. Then \\w+ drinks ' + D + ' L\\.$').exec(s)) ||
        (m = new RegExp('^A ribbon is ' + D + ' m long\\. \\w+ cuts off ' + D + ' m\\. Then \\w+ cuts off ' + D + ' m\\.$').exec(s))) {
      const S = num(m[1]), left = qsub(qsub(S, num(m[2])), num(m[3]));
      H.ok(left[0] > 0, 'fractions_story2: some is left');
      return { answer: [decOut(left)], score: [qcmp(S, Q(1)) < 0 ? dpOf(m[1]) - 1 : dpOf(m[1]) + 1] };
    }
    if ((m = new RegExp('^A tank is ' + FR + ' full of water\\. \\w+ uses ' + FR + ' of the tank\\. Then \\w+ adds ' + FR + ' of the tank\\.$').exec(s))) {
      const R = qadd(qsub(num(m[1]), num(m[2])), num(m[3]));
      H.ok(R[0] > 0 && qcmp(R, Q(1)) < 0, 'fractions_story2: the tank is part full');
      return { answer: fracOut(R), score: [4] };
    }
    if ((m = new RegExp('(?:has|is) ' + FR + ' (?:kg|m)(?: of \\w+| long)?\\. \\w+ (?:uses|cuts off) ' + FR + ' (?:kg|m)\\. Then \\w+ (?:uses|cuts off) ' + FR + ' (?:kg|m)\\.$').exec(s))) {
      const R = qsub(qsub(num(m[1]), num(m[2])), num(m[3])), st = parts(m[1]), y1 = parts(m[2]), y2 = parts(m[3]);
      H.ok(R[0] > 0, 'fractions_story2: some is left');
      const sc = y2.d !== st.d && y2.d !== 1 ? 3 : y1.d === 1 ? 1 : y1.w ? 2 : 0;
      return { answer: fracOut(R), score: [sc] };
    }
    if ((m = /buys a book for QR (\d+\.\d\d) and a pen for QR (\d+\.\d\d)\. \w+ pays with QR (\d+)\./.exec(s))) {
      const c = qadd(num(m[1]), num(m[2]));
      return { answer: [money(c), money(qsub(num(m[3]), c))], score: [0] };
    }
    if ((m = /A comic costs QR (\d+\.\d\d)\. \w+ buys (\d+) comics\. \w+ pays with a QR (\d+) note\./.exec(s))) {
      const c = qmul(num(m[1]), Q(+m[2]));
      return { answer: [money(c), money(qsub(num(m[3]), c))], score: [1] };
    }
    if ((m = /Ribbon costs QR (\d+\.\d\d) for 1 m\. \w+ buys (\d+(?:\.\d)?) m\. \w+ pays with QR (\d+)\./.exec(s))) {
      const c = qmul(num(m[1]), num(m[2]));
      return { answer: [money(c), money(qsub(num(m[3]), c))], score: [2] };
    }
    if ((m = /has (\d+) kg of rice and (\d+) kg of rice\. \w+ shares all the rice into 10 equal bags\./.exec(s))) {
      const t = +m[1] + +m[2];
      return { answer: [decOut(Q(t, 10))], score: [t < 10 ? 0 : 1] };
    }
    const FQ = '(\\d+)/(\\d+)', of = (n, a, b) => { H.ok((n * a) % b === 0, 'fractions_story2: a whole number of ' + n); return n * a / b; };
    if ((m = new RegExp('^\\w+\'s (?:class|farm) has (\\d+) \\w+\\. ' + FQ + ' of the \\w+ are \\w+\\. ' + FQ + ' of the \\w+ (?:wear glasses|are white)\\.$').exec(s))) {
      return { answer: [fmtN(of(of(+m[1], +m[2], +m[3]), +m[4], +m[5]))], score: [0] };
    }
    if ((m = new RegExp('^\\w+ has QR (\\d+)\\. \\w+ spends ' + FQ + ' of it\\. Then \\w+ spends ' + FQ + ' of what is left\\.$').exec(s))) {
      const L = +m[1] - of(+m[1], +m[2], +m[3]);
      return { answer: [fmtN(L - of(L, +m[4], +m[5]))], score: [1] };
    }
    if ((m = new RegExp('^\\w+\'s school has ([\\d,]+) students\\. ' + FQ + ' of them are girls\\. The rest are boys\\. ' + FQ + ' of the boys play football\\.$').exec(s))) {
      const N = +m[1].replace(/,/g, ''), b = N - of(N, +m[2], +m[3]);
      return { answer: [fmtN(of(b, +m[4], +m[5]))], score: [2] };
    }
    if ((m = new RegExp('^\\w+\'s shop has (\\d+) boxes of dates\\. \\w+ sells ' + FQ + ' of the boxes on Monday and ' + FQ + ' of the boxes on Tuesday\\.$').exec(s))) {
      const N = +m[1], L = N - of(N, +m[2], +m[3]) - of(N, +m[4], +m[5]);
      H.ok(L > 0 && L !== N - L, 'fractions_story2: some boxes are left, not as many as were sold');
      return { answer: [fmtN(L)], score: [3] };
    }
    if ((m = new RegExp('^\\w+ drinks ' + FQ + ' of a bottle of juice\\. There is ([\\d,]+) ml left\\.$').exec(s))) {
      const a = +m[1], b = +m[2], L = +m[3].replace(/,/g, '');
      H.ok((L % (b - a)) === 0, 'fractions_story2: equal parts');
      return { answer: [fmtN(L / (b - a) * b)], score: [0] };
    }
    if ((m = new RegExp('^\\w+\'s school spends ' + FQ + ' of its money on books\\. It spends QR ([\\d,]+) on books\\.$').exec(s))) {
      const a = +m[1], b = +m[2], X = +m[3].replace(/,/g, ''), T = X / a * b;
      H.ok(X % a === 0, 'fractions_story2: equal parts');
      return { answer: [fmtN(T), fmtN(T - X)], score: [1] };
    }
    if ((m = new RegExp('^\\w+ has some money\\. \\w+ spends ' + FQ + ' of it on a book\\. \\w+ has QR ([\\d,]+) left\\.$').exec(s))) {
      const a = +m[1], b = +m[2], X = +m[3].replace(/,/g, '');
      H.ok(X % (b - a) === 0, 'fractions_story2: equal parts');
      return { answer: [fmtN(X / (b - a) * a)], score: [2] };
    }
    if ((m = /^\w+ draws a rectangle\. It is (\d+\.\d) cm long and (\d+\.\d) cm wide\.$/.exec(s))) {
      return { answer: [decOut(qmul(qadd(num(m[1]), num(m[2])), Q(2)))], score: [0] };
    }
    if ((m = new RegExp('^\\w+ has a (?:garden|rug) in the shape of a rectangle\\. It is ' + FR + ' m long and ' + FR + ' m wide\\.$').exec(s))) {
      const x = parts(m[1]), y = parts(m[2]), lw = qsub(num(m[1]), num(m[2]));
      H.ok(lw[0] >= 0, 'fractions_story2: the length is the longer side');
      return { answer: fracOut(qmul(qadd(num(m[1]), num(m[2])), Q(2))), score: [x.w && y.w ? 2 : 1] };
    }
    if ((m = new RegExp('^\\w+ draws a triangle\\. Its sides are ' + FR + ' cm, ' + FR + ' cm and ' + FR + ' cm\\.$').exec(s))) {
      const tri = [m[1], m[2], m[3]].map((x) => num(x)[0] / num(x)[1]).sort((x, y) => x - y);
      H.ok(tri[0] + tri[1] > tri[2], 'fractions_story2: 3 sides that make a triangle');
      return { answer: fracOut(qadd(qadd(num(m[1]), num(m[2])), num(m[3]))), score: [3] };
    }
    m = /has (\d+) dh\. \w+ has (\d+) dh\. 100 dh = QR 1\./.exec(s);
    H.ok(!!m, 'fractions_story2: a story the solver knows: ' + s);
    const t = +m[1] + +m[2];
    return { answer: [String(t), money(Q(t, 100))], score: [2] };
  }
};

const range = (n) => Array.from({ length: n }, (x, i) => i);
const params = {
  fractions_missing: [{}, { op: '−' }, { form: 'colors' }]
    .concat(range(10).map((i) => ({ tier: i, grades: ['G4'] })), range(4).map((i) => ({ op: '−', tier: i, grades: ['G4'] })), range(3).map((i) => ({ form: 'colors', tier: i, grades: ['G4'] }))),
  fractions_family: [{}].concat(range(5).map((i) => ({ tier: i, grades: ['G3'] }))),
  fractions_twoways: [{}].concat(range(4).map((i) => ({ tier: i, grades: ['G4'] }))),
  fractions_three: [{}].concat(range(5).map((i) => ({ tier: i, grades: ['G5'] }))),
  fractions_story2: [{ kind: 'take', num: 'tenths', grades: ['G3'] }, { kind: 'take', num: 'cm', grades: ['G3'] }, { kind: 'take', num: 'dec', grades: ['G4'] }, { kind: 'take', num: 'frac', grades: ['G4', 'G5'] },
    { kind: 'change', grades: ['G4', 'G5'] }, { kind: 'addsplit', grades: ['G3'] }, { kind: 'rest', grades: ['G5'] }, { kind: 'whole', grades: ['G4'] }, { kind: 'perim', grades: ['G5'] }]
    .concat(range(3).map((i) => ({ kind: 'take', num: 'tenths', tier: i, grades: ['G3'] })), range(3).map((i) => ({ kind: 'take', num: 'cm', tier: i, grades: ['G3'] })),
      range(4).map((i) => ({ kind: 'take', num: 'dec', tier: i, grades: ['G4'] })), range(5).map((i) => ({ kind: 'take', num: 'frac', tier: i, grades: ['G4'] })),
      range(3).map((i) => ({ kind: 'change', tier: i, grades: ['G5'] })), range(3).map((i) => ({ kind: 'addsplit', tier: i, grades: ['G3'] })),
      range(4).map((i) => ({ kind: 'rest', tier: i, grades: ['G4', 'G5'] })), range(3).map((i) => ({ kind: 'whole', tier: i, grades: ['G4', 'G5'] })), range(4).map((i) => ({ kind: 'perim', tier: i, grades: ['G4', 'G5'] })))
};
const pages = [
  [[{ type: 'fractions_missing', params: { grade: 'G4', tier: 2 } }], { count: 8, level: 'mixed' }],
  [[{ type: 'fractions_story2', params: { grade: 'G4', kind: 'take', num: 'frac' } }, { type: 'fractions_three', params: { grade: 'G5' } }], { count: 6, level: 'mixed' }]
];

module.exports = { strand: 'fractions8', solve: require('./fractions_test.js').withWords(solve), params, pages };
