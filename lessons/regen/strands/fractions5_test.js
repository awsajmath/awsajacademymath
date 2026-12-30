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
  if ((m = /^(?:(\d+) ones?, (\d+) tenths? and (\d+) thousandths?|(\d+) ones? and (\d+) (tenths?|hundredths?)|(\d+) thousandths?) is ([\d.]+)$/.exec(s))) {
    let v, k;
    if (m[1]) { v = Q(+m[1] * 1000 + +m[2] * 100 + +m[3], 1000); k = 2; }
    else if (m[4]) { v = Q(+m[4] * (/^tenth/.test(m[6]) ? 10 : 100) + +m[5], /^tenth/.test(m[6]) ? 10 : 100); k = /^tenth/.test(m[6]) ? 0 : 1; }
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

// ---------------------------------------------------------- shapes (fractions_shapepick, fractions_shade)
const BLUE = '#9ecbe8';
// one shape in <g data-part="shape0">: its parts (rects, or circle sectors), equal or not, and how many are blue
function readParts(H, svg, what) {
  const g = H.part(svg, 'shape0');
  if (!g) return null;
  const shape = (/data-shape="(\w+)"/.exec(g) || [])[1];
  let parts = [...g.matchAll(/<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="([^"]+)"/g)].filter((m) => m[5] !== 'none').map((m) => ({ a: +m[3] * +m[4], fill: m[5] }));
  if (!parts.length) {
    parts = [...g.matchAll(/<path d="M ([\d.]+) ([\d.]+) L ([\d.-]+) ([\d.-]+) A [\d.]+ [\d.]+ 0 [01] 1 ([\d.-]+) ([\d.-]+) Z" fill="([^"]+)"/g)].map((m) => {
      const cx = +m[1], cy = +m[2]; let da = Math.atan2(+m[6] - cy, +m[5] - cx) - Math.atan2(+m[4] - cy, +m[3] - cx);
      while (da <= 1e-9) da += 2 * Math.PI;
      return { a: da, fill: m[7] };
    });
    if (!parts.length && /<circle/.test(g)) parts = [{ a: 1, fill: '#fff' }];
    else H.ok(Math.abs(parts.reduce((t, x) => t + x.a, 0) - 2 * Math.PI) < 1e-3, what + ': the sectors make a whole circle');
  }
  const mn = Math.min(...parts.map((x) => x.a)), mx = Math.max(...parts.map((x) => x.a)), eq = mx / mn < 1.005;
  H.ok(eq || mn / mx <= 0.81, what + ': unequal parts look unequal');
  return { shape, n: parts.length, k: parts.filter((x) => x.fill === BLUE).length, eq, ratio: mn / mx };
}
const SAY = { 'one half': [1, 2], half: [1, 2], '1 quarter': [1, 4], 'one quarter': [1, 4], 'three quarters': [3, 4] };
// "one half", "3/8", "6 tenths", "45 hundredths", "0.35": [n, d] as said (never reduced)
function said(t) {
  let m;
  if (SAY[t]) return SAY[t].slice();
  if ((m = /^(\d+)\/(\d+)$/.exec(t))) return [+m[1], +m[2]];
  if ((m = /^(\d+) (tenths?|hundredths?)$/.exec(t))) return [+m[1], /^tenth/.test(m[2]) ? 10 : 100];
  if ((m = /^0\.(\d+)$/.exec(t))) return [+m[1], 10 ** m[1].length];
  return null;
}
function spAsk(words) {
  let m;
  if ((m = /^with (\d+) equal parts$/.exec(words))) return { ask: 'nparts', n: +m[1] };
  if (/^with equal parts$/.test(words)) return { ask: 'equal' };
  if (/1 equal part shaded/.test(words)) return { ask: 'unit' };
  if (/three quarters/.test(words)) return { ask: 'frac', f: [3, 4] };
  if (/quarter/.test(words)) return { ask: 'frac', f: [1, 4] };
  if (/third/.test(words)) return { ask: 'frac', f: [1, 3] };
  if (/half/.test(words)) return { ask: 'frac', f: [1, 2] };
  return null;
}
solve.fractions_shapepick = function (p, H) {
  const m = /^Circle (all )?the ([a-z]+?)s? (.+)\.$/.exec(p.prompt), A = m && spAsk(m[3]);
  H.ok(!!A, 'fractions_shapepick: a known question');
  const opts = [];
  for (let i = 0; i < 4; i++) { const g = H.part(p.picture, 'opt' + i); if (g) opts.push(readParts(H, g, 'fractions_shapepick')); }
  const right = opts.map((o, i) => [o, i]).filter(([o]) => o.eq && (A.ask === 'equal' || (A.ask === 'nparts' ? o.n === A.n : A.ask === 'unit' ? o.k === 1 : o.k * A.f[1] === A.f[0] * o.n))).map(([, i]) => i);
  const L = right.map((i) => 'ABCD'[i]), subtle = opts.some((o) => !o.eq && o.ratio >= 0.57) ? 1 : 0;
  H.ok(opts.some((o) => !o.eq), 'fractions_shapepick: one wrong shape has parts that are not equal');
  if (m[1]) {
    H.ok(right.length >= 1 && right.length < opts.length, 'fractions_shapepick: some shapes are right, some are not');
    return { answer: [L.join(', ')], value: (a) => a.replace(/ and /g, ', ') === L.join(', '), score: [opts.length, subtle] };
  }
  H.ok(right.length === 1 && p.choices.items.join('') === 'ABCD'.slice(0, opts.length), 'fractions_shapepick: one shape is right');
  return { answer: [L[0]], right: right[0], score: [opts.length, subtle] };
};
const dBand5 = (d) => (d <= 5 ? 0 : d <= 8 ? 1 : d <= 12 ? 2 : 3);
solve.fractions_shade = function (p, H) {
  let m;
  const key = p.meta && p.meta.keyPicture;
  if ((m = /^Shade the bottom bar to show the same amount\. Complete\.$/.exec(p.prompt))) {
    const f = /^(\d+)\/(\d+) = \[\]\/(\d+)$/.exec(p.frame), a = +f[1], b = +f[2], B = +f[3];
    const top = H.part(p.picture, 'bar0'), bot = H.part(p.picture, 'bar1');
    const cnt = (g) => (g.match(/<rect /g) || []).length, blue = (g) => (g.match(new RegExp('fill="' + BLUE + '"', 'g')) || []).length;
    H.ok(cnt(top) === b && blue(top) === a && cnt(bot) === B && blue(bot) === 0 && B % b === 0, 'fractions_shade: same: the top bar shows the fraction, the bottom bar is cut and white');
    const kb = H.part(key, 'bar1');
    H.ok(blue(kb) * b === a * B, 'fractions_shade: same: the key bottom bar shows the same amount');
    const c = B / b;
    return { answer: [String(a * c)], score: [B <= 6 ? 0 : B <= 9 ? 1 : B <= 12 ? 2 : 3] };
  }
  // round 10 (r6): draw the line(s) that split the shape (the key shows equal parts, none shaded)
  if ((m = /^(?:Draw 1 line\. Split the [a-z ]+ (?:into 2 equal parts|in half)\.|Draw a line to make 2 equal parts\.|Draw lines\. Split the [a-z ]+ into (\d) equal parts\.|Draw lines to make (\d) equal parts\.)$/.exec(p.prompt))) {
    const d = +(m[1] || m[2] || 2), s = readParts(H, p.picture, 'fractions_shade'), k = readParts(H, key, 'fractions_shade');
    H.ok(s.n === 1 && k.n === d && k.eq && k.k === 0, 'fractions_shade: line: an uncut shape; the key cut in ' + d + ' equal parts');
    const lines = d === 2 ? 1 : k.shape === 'bar' ? d - 1 : k.shape === 'pie' ? (d % 2 ? d : d / 2) : 2;
    const where = k.shape === 'pie' && d % 2 ? ' from the center' : k.shape === 'bar' && d > 2 ? ' across the bar' : ' through the middle';
    return { answer: [], key: 'For example, ' + lines + (lines === 1 ? ' line' : ' lines') + where + ': ' + d + ' equal parts', score: [{ 2: 0, 4: 1, 3: 2, 8: 3 }[d]] };
  }
  // round 10: shade an improper fraction (or a mixed number) on the bars, then convert
  if ((m = /^Shade ((\d+) (\d+)\/(\d+)|(\d+)\/(\d+)) on the bars\. Then convert\.$/.exec(p.prompt))) {
    const d = +(m[4] || m[6]), n = m[5] ? +m[5] : +m[2] * d + +m[3], nb = [0, 1, 2, 3, 4, 5].filter((i) => H.part(p.picture, 'bar' + i)).length;
    const cnt = (g) => (g.match(/<rect /g) || []).length, blue = (g) => (g.match(new RegExp('fill="' + BLUE + '"', 'g')) || []).length;
    H.ok([...Array(nb).keys()].every((i) => cnt(H.part(p.picture, 'bar' + i)) === d && blue(H.part(p.picture, 'bar' + i)) === 0), 'fractions_shade: bars: white bars of ' + d + ' parts');
    const kb = [...Array(nb).keys()].map((i) => blue(H.part(key, 'bar' + i)));
    H.ok(kb.reduce((a, b) => a + b, 0) === n && kb.slice(0, -1).every((x) => x === d) && kb[nb - 1] > 0 && kb[nb - 1] < d, 'fractions_shade: bars: the key fills whole bars first, the last one in part');
    const w = Math.floor(n / d), r = n % d;
    if (m[5]) { H.ok(p.frame === m[1] + ' = [] []/' + d, 'fractions_shade: bars: mixed frame'); return { answer: [String(w), String(r)], score: [nb] }; }
    H.ok(p.frame === m[1] + ' = []/' + d, 'fractions_shade: bars: improper frame');
    return { answer: [String(n)], score: [nb] };
  }
  if ((m = /^Shade the bottom bar\. Find a fraction equivalent to (\d+)\/(\d+)\.$/.exec(p.prompt))) {
    const a = +m[1], b = +m[2], top = H.part(p.picture, 'bar0'), bot = H.part(p.picture, 'bar1');
    const cnt = (g) => (g.match(/<rect /g) || []).length, blue = (g) => (g.match(new RegExp('fill="' + BLUE + '"', 'g')) || []).length, B = cnt(bot);
    H.ok(cnt(top) === b && blue(top) === a && blue(bot) === 0 && B % b === 0 && B > b && p.frame === a + '/' + b + ' = []', 'fractions_shade: find: the top bar shows the fraction, the bottom bar is cut and white');
    H.ok(blue(H.part(key, 'bar1')) * b === a * B, 'fractions_shade: find: the key bottom bar shows the same amount');
    return { answer: [String(a * B / b), String(B)], score: [B <= 6 ? 0 : B <= 9 ? 1 : B <= 12 ? 2 : 3] };
  }
  if ((m = /^Split the ([a-z ]+) into (\d+) equal parts\. Shade 1 part\. Write the fraction\.$/.exec(p.prompt))) {
    const d = +m[2], s = readParts(H, p.picture, 'fractions_shade'), k = readParts(H, key, 'fractions_shade');
    H.ok(s.n === 1 && k.n === d && k.eq && k.k === 1, 'fractions_shade: split: an uncut shape; the key cut in equal parts');
    return { answer: ['1', String(d)], score: [d === 2 ? 0 : d === 3 ? 1 : d === 4 ? 2 : 3] };
  }
  m = /^(?:(?:Color|Shade) (.+?) of the ([a-z ]+)\.|Shade the ([a-z ]+) to show (0\.\d+)\.|Shade (.+?)\.)( Write the (fraction|decimal)\.)?$/.exec(p.prompt);
  H.ok(!!m, 'fractions_shade: a known question');
  const f = said(m[1] || m[4] || m[5]), s = readParts(H, p.picture, 'fractions_shade'), k = readParts(H, key, 'fractions_shade');
  H.ok(!!f && s.n === f[1] && s.eq && s.k === 0 && k.n === f[1] && k.k === f[0], 'fractions_shade: a white shape in equal parts; the key colors the fraction');
  const words = SAY[m[1]] ? 1 : 0;
  const score = words ? [f[0] === 1 && f[1] === 2 ? 0 : f[0] === 1 ? 1 : 2, s.shape === 'pie' ? 1 : 0] : m[7] === 'decimal' || m[4] || /tenth|hundredth/.test(m[1] || m[5] || '') ? [f[1] === 10 ? 0 : 1] : [dBand5(f[1])];
  if (m[7] === 'fraction') return { answer: [String(f[0]), String(f[1])], score };
  if (m[7] === 'decimal') return { answer: [(f[0] / f[1]).toFixed(f[1] === 10 ? 1 : 2)], score };
  return { answer: [], key: f[0] + ' of ' + f[1] + ' parts colored', score };
};

// ---------------------------------------------------------- circle all (fractions_circleall)
const PARTW = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, eighth: 8, eighths: 8, tenth: 10, tenths: 10, hundredth: 100, hundredths: 100 };
// an item's value: 2.5, 3/4, 2 1/3, "2 and 5 tenths", "35 hundredths", "4 quarters", "0.2 + 0.4", "45 ÷ 10", "4 + 0.5"
function itemVal(s) {
  let m;
  if ((m = /^(.+) ([+−÷]) (.+)$/.exec(s))) {
    const a = itemVal(m[1]), b = itemVal(m[3]);
    if (!a || !b) return null;
    return m[2] === '+' ? qadd(a, b) : m[2] === '−' ? qsub(a, b) : qdiv(a, b);
  }
  if ((m = /^(\d+) and (\d+) (tenths?|hundredths?)$/.exec(s))) return qadd(Q(+m[1]), Q(+m[2], PARTW[m[3]]));
  if ((m = /^(\d+) (halves|half|thirds?|quarters?|fifths?|sixths?|eighths?|tenths?|hundredths?)$/.exec(s))) return Q(+m[1], PARTW[m[2]]);
  return num(s);
}
const dpS = (s) => Math.max(0, ...(String(s).match(/\d\.(\d+)/g) || []).map((x) => x.split('.')[1].length));
const PLACE = { tenths: 1, hundredths: 2, thousandths: 3, tenth: 1, hundredth: 2, thousandth: 3 };
function caRule(lead) {
  let m;
  const val = (x) => itemVal(x);
  if ((m = /^Circle all the numbers between ([\d.]+) and ([\d.]+)\.$/.exec(lead))) { const a = num(m[1]), b = num(m[2]); return { kind: 'between', ok: (s) => qcmp(num(s), a) > 0 && qcmp(num(s), b) < 0, half: /\.5$/.test(m[1]) ? 1 : 0 }; }
  if ((m = /^Circle (?:all the numbers|the number) (greater|less) than ([\d.]+)\.$/.exec(lead))) { const x = num(m[2]), g = m[1] === 'greater'; return { kind: 'greater', ok: (s) => (g ? qcmp(num(s), x) > 0 : qcmp(num(s), x) < 0), xdp: dpOf(m[2]) }; }
  if ((m = /^Circle (?:all the numbers that round|the number that rounds) to ([\d.]+)\.$/.exec(lead))) {
    const to = dpOf(m[1]);
    return { kind: 'roundto', xdp: to, ok: (s) => { const f = dpOf(s), u = Number(s.replace('.', '')), sh = 10 ** (f - to), rem = u % sh, res = (u - rem) / sh + (rem * 2 >= sh ? 1 : 0); return qeq(Q(res, 10 ** to), num(m[1])); } };
  }
  if ((m = /^Circle (?:all the numbers|the number|the one) equal to ([\d.]+)\.$/.exec(lead))) { const x = num(m[1]); return { kind: 'eqdec', xdp: dpOf(m[1]), ok: (s) => qeq(itemVal(s), x) }; }
  if ((m = /^Circle (?:all the numbers|the number|all that have) with (\d) (tenths?|hundredths?|thousandths?)\.$/.exec(lead.replace('that have', 'that have with')))) { const p = PLACE[m[2]]; return { kind: 'digit', p, ok: (s) => (s.split('.')[1] || '').charAt(p - 1) === m[1] }; }
  if ((m = /^Circle the fractions? equivalent to (\d+)\/(\d+)\.$/.exec(lead))) { const x = Q(+m[1], +m[2]); return { kind: 'equiv', ok: (s) => qeq(num(s), x), cls: [x[0] === 1 && +m[1] === 1 ? 0 : 1, +m[2] !== x[1] ? 1 : 0] }; }
  if ((m = /^Circle (?:all )?the (unit|non-unit|improper|mixed|fractions? in (?:its|their) simplest)/.exec(lead))) {
    const w = m[1];
    const ok = (s) => { const f = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(s); const n = +f[2], d = +f[3]; return w === 'unit' ? !f[1] && n === 1 : w === 'non-unit' ? !f[1] && n > 1 : w === 'improper' ? !f[1] && n >= d : w === 'mixed' ? !!f[1] : gcd(n, d) === 1; };
    return { kind: 'ftype', ok, bands: /simplest/.test(w) ? [6, 10] : [4, 10] };
  }
  if ((m = /^Circle (?:all the sums that equal|the sum that equals|all the pairs that make|the pair that makes|all the calculations with the answer|the calculation with the answer|all the additions that make|the 2 bonds that make) ([\d.]+)\.$/.exec(lead))) { const x = num(m[1]); return { kind: 'sum', x, ok: (s) => qeq(val(s), x) }; }
  if ((m = /^Circle (?:all the sums that are|the sum that is) more than ([\d.]+)\.$/.exec(lead))) { const x = num(m[1]); return { kind: 'sum', x, ok: (s) => qcmp(val(s), x) > 0 }; }
  if ((m = /^Circle (?:all that are|the one that is) equal to (.+)\.$|^Circle all the ways to show (.+)\.$/.exec(lead))) { m[1] = m[1] || m[2]; }
  if (m && /equal to|ways to show/.test(lead)) { const x = val(m[1]); return { kind: 'same', ok: (s) => qeq(val(s), x), cls: [/tenth|\/10$|^0\.\d$/.test(m[1]) ? 0 : /hundredth|\/100$|^0\.\d\d$/.test(m[1]) ? 1 : 2] }; }
  if ((m = /^Circle (?:all that equal|the one that equals) ([\d.]+)\.$/.exec(lead))) { const x = num(m[1]); return { kind: 'divten', ok: (s) => qeq(val(s), x), cls: [dpOf(m[1]), qcmp(x, Q(1)) >= 0 ? 1 : 0] }; }
  if ((m = /^Circle (\d+ (?:tenths?|hundredths?))\.$/.exec(lead))) { const x = val(m[1]); return { kind: 'same', ok: (s) => qeq(val(s), x), cls: [/tenth/.test(m[1]) ? 0 : 1] }; }
  if (/^Circle all the ones that are 1 whole\.$/.test(lead)) return { kind: 'whole', ok: (s) => qeq(val(s), Q(1)) };
  if ((m = /^Circle the (greater|smaller|greatest|smallest) (number|fraction)\.$/.exec(lead))) return { kind: 'max', big: /^g/.test(m[1]), n: /est$/.test(m[1]) ? 4 : 2 };
  return null;
}
solve.fractions_circleall = function (p, H) {
  const one = !!p.choices;
  let lead = one ? p.prompt : p.prompt.replace(/ Write the letters\.$/, '');
  lead = lead.replace(/^A unit fraction has 1 on top\. Circle the unit fractions\.$/, 'Circle all the unit fractions.').replace(/^A non-unit fraction has more than 1 on top\. Circle them\.$/, 'Circle all the non-unit fractions.');
  // "Which ..." asks the same as "Circle ..."
  lead = lead.replace(/^Which (number|fraction) is (?:the )?(greater|smaller|greatest|smallest)\? Circle it\.$/, 'Circle the $2 $1.')
    .replace(/^Which number is (greater|less) than (.+)\? Circle it\.$/, 'Circle the number $1 than $2.').replace(/^Which number has (.+)\? Circle it\.$/, 'Circle the number with $1.')
    .replace(/^Which are equal to (.+)\? Circle all that apply\.$/, 'Circle all that are equal to $1.').replace(/^Which numbers round to (.+)\? Circle all that apply\.$/, 'Circle all the numbers that round to $1.');
  const items = one ? p.choices.items : p.frame.split(/; {6}/).map((x) => x.replace(/^[A-E]\) {2}/, ''));
  if (!one) H.ok(p.frame.split(/; {6}/).every((x, i) => x.startsWith('ABCDE'[i] + ')  ')), 'fractions_circleall: the items are lettered A, B, C in order');
  const R = caRule(lead);
  H.ok(!!R, 'fractions_circleall: a known question: ' + lead);
  if (!R) return { answer: ['?'], score: [0] };
  H.ok(items.every((s) => !!itemVal(s)), 'fractions_circleall: every item is a number the solver reads');
  let right;
  if (R.kind === 'max') {
    const vs = items.map(itemVal), best = vs.reduce((b, v, i) => (qcmp(v, vs[b]) * (R.big ? 1 : -1) > 0 ? i : b), 0);
    H.ok(vs.filter((v) => qeq(v, vs[best])).length === 1 && items.length === R.n, 'fractions_circleall: one greatest (smallest), the count the words say');
    right = [best];
  } else right = items.map((s, i) => [s, i]).filter(([s]) => R.ok(s)).map(([, i]) => i);
  H.ok(right.length >= 1 && right.length < items.length, 'fractions_circleall: some are right, some are not');
  const mx = Math.max(...items.map(dpS)), dens = items.map((s) => +(/\/(\d+)$/.exec(s) || [0, 0])[1]);
  const score = {
    between: () => [R.half, mx], greater: () => [R.xdp, mx], roundto: () => [R.xdp, mx], digit: () => [R.p],
    eqdec: () => [R.xdp, items.some((s) => / and |tenth|hundredth/.test(s)) ? 1 : 0], equiv: () => R.cls, same: () => R.cls, divten: () => R.cls,
    ftype: () => { const d = Math.max(...dens); return [d <= R.bands[0] ? 0 : d <= R.bands[1] ? 1 : 2]; },
    sum: () => [qcmp(R.x, Q(2)) >= 0 ? 1 : 0, mx],
    whole: () => [items.some((s) => /fifth|sixth|eighth/.test(s)) ? 1 : 0, items.some((s) => /third/.test(s)) ? 1 : 0],
    max: () => [items.length, /\//.test(items[0]) ? (new Set(dens).size > 1 ? 1 : 0) : (new Set(items.map(dpS)).size > 1 ? 1 : 0)]
  }[R.kind]();
  if (one) {
    H.ok(right.length === 1, 'fractions_circleall: one is right');
    return { answer: [items[right[0]]], right: right[0], score };
  }
  const L = right.map((i) => 'ABCDE'[i]);
  return { answer: [L.join(', ')], value: (a) => a.replace(/ and /g, ', ') === L.join(', '), score };
};

// ---------------------------------------------------------- scaling (fractions_scale) and rows and columns (fractions_grid)
const scTier = (f) => { const q = num(f); return !/\//.test(f) ? 0 : /^1\//.test(f) && q[0] === 1 && f.split('/')[0] === '1' ? 1 : qcmp(q, Q(1)) < 0 ? 2 : 3; };
solve.fractions_scale = function (p, H) {
  let m;
  const it = p.choices.items;
  if ((m = /^Circle the product that is greater than (\d+)\.$/.exec(p.prompt))) {
    const n = +m[1], fs = it.map((s) => /^(\S+) × (\d+)$/.exec(s));
    H.ok(fs.every((f) => f && +f[2] === n), 'fractions_scale: each product has ' + n);
    const right = fs.map((f, i) => [f, i]).filter(([f]) => qcmp(num(f[1]), Q(1)) > 0).map(([, i]) => i);
    H.ok(right.length === 1, 'fractions_scale: one product is greater');
    return { answer: [it[right[0]]], right: right[0], score: [/\//.test(fs[right[0]][1]) ? 1 : 0] };
  }
  let f, n;
  if ((m = /^Circle\. Is (\S+) × (\d+) greater or less than (\d+)\?$/.exec(p.prompt))) { H.ok(m[2] === m[3], 'fractions_scale: the same number'); f = m[1]; n = m[3]; }
  else if ((m = /^Circle\. Is (\S+) greater or less than 1\?$/.exec(p.prompt))) { f = m[1]; n = '1'; }
  else { m = /^(\S+) × (\d+) ○ (\d+)$/.exec(p.frame); H.ok(!!m && m[2] === m[3] && /^Compare\. Do not multiply\./.test(p.prompt), 'fractions_scale: a compare frame'); f = m[1]; n = m[3]; }
  const c = qcmp(num(f), Q(1)), want = p.frame ? (c > 0 ? '>' : c < 0 ? '<' : '=') : c > 0 ? 'greater' : 'less';
  const i = it.indexOf(want);
  H.ok(i >= 0, 'fractions_scale: the answer is a choice');
  return { answer: [want], right: i, score: [scTier(f)] };
};
function readGrid(H, svg) {
  const g = H.part(svg, 'grid'), r = /<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"/.exec(g);
  const xs = [...g.matchAll(/data-line="down" x1="([\d.]+)"/g)].map((x) => +x[1]), ys = [...g.matchAll(/data-line="across" x1="[\d.]+" y1="([\d.]+)"/g)].map((x) => +x[1]);
  const X = [+r[1], ...xs, +r[1] + +r[3]], Y = [+r[2], ...ys, +r[2] + +r[4]];
  const w = X.slice(1).map((x, i) => x - X[i]), h = Y.slice(1).map((y, i) => y - Y[i]);
  const all = w.concat(h), same = Math.max(...all) - Math.min(...all) < 0.05;
  return { cols: xs.length + 1, rows: ys.length + 1, down: xs.length, across: ys.length, same, W: +r[3], H: +r[4] };
}
const grBand = (n) => (n <= 6 ? 0 : n <= 12 ? 1 : 2);
solve.fractions_grid = function (p, H) {
  const G = readGrid(H, p.picture);
  if (/^Are these same-size squares\?/.test(p.prompt)) {
    H.ok(G.down > 0 && G.across > 0, 'fractions_grid: the rectangle is cut both ways');
    const i = G.same ? 0 : 1;
    return { answer: [p.choices.items[i]], right: i, score: [grBand(G.rows * G.cols)] };
  }
  let m, rows = G.rows, cols = G.cols;
  if ((m = /^1\. Draw (?:lines to make (\d+) rows and (\d+) columns|the lines across to make (\d+) rows|the lines down to make (\d+) columns)\. 2\. Count the squares\.$/.exec(p.prompt))) {
    if (m[1]) { H.ok(G.down === 0 && G.across === 0, 'fractions_grid: draw: an empty rectangle'); rows = +m[1]; cols = +m[2]; }
    else if (m[3]) { H.ok(G.across === 0 && G.down > 0, 'fractions_grid: draw across: the columns are there'); rows = +m[3]; }
    else { H.ok(G.down === 0 && G.across > 0, 'fractions_grid: draw down: the rows are there'); cols = +m[4]; }
    H.ok(Math.abs(G.W / cols - G.H / rows) < 0.05, 'fractions_grid: the rows and columns make squares');
    const k = readGrid(H, p.meta.keyPicture);
    H.ok(k.rows === rows && k.cols === cols && k.same, 'fractions_grid: the key shows the squares');
    return { answer: [String(rows * cols)], score: [grBand(rows * cols)] };
  }
  H.ok(G.same, 'fractions_grid: same-size squares');
  if (/^Count the squares\.$/.test(p.prompt)) return { answer: [String(rows * cols)], score: [grBand(rows * cols)] };
  H.ok(/^Count the rows\. Count the squares in one row\. Count all the squares\.$/.test(p.prompt), 'fractions_grid: a known question');
  return { answer: [String(rows), String(cols), String(rows * cols)], score: [grBand(rows * cols)] };
};

const params = {
  fractions_claim: ['fracof', 'unit', 'whole', 'cmpfrac', 'cmpdec', 'next', 'round', 'fracdec', 'pvw', 'mixsum', 'decsum', 'equiv'].map((k, i) => ({ kind: k, ask: ['tf', 'yesno', 'agree'][i % 3] }))
    .concat([].concat(...Object.entries({ fracof: 5, unit: 3, whole: 3, cmpfrac: 6, cmpdec: 4, next: 4, round: 6, fracdec: 4, pvw: 4, mixsum: 5, finished: 4, decsum: 4, equiv: 3 })
      .map(([k, n]) => Array.from({ length: n }, (x, i) => ({ kind: k, tier: i, ask: k === 'finished' ? 'finished' : 'yesno', grades: ['G4'] })))))
    .concat([{ kind: 'finished', ask: 'finished' }, { kind: 'cmpdec', sym: 1, who: 'none' }, { kind: 'fracof', eq: 1, exp: 1 }, { kind: 'next', form: 'count', ask: 'yesno' }, { kind: 'cmpfrac', sym: 1, ask: 'yesno' }]),
  fractions_shapepick: ['equal', 'nparts', 'half', 'quarter', 'third', 'threeq', 'unit'].map((a) => ({ ask: a, grades: ['K', 'G1', 'G3'] }))
    .concat(['equal', 'half', 'quarter', 'threeq', 'unit'].map((a) => ({ ask: a, all: 1, grades: ['G1'] })))
    .concat([{ ask: 'nparts', n: 3, noun: 'shape' }, { ask: 'half', words: 'with half shaded', all: 1 }, { ask: 'equal', all: 1, words: 'with equal parts', grades: ['K'] }]),
  fractions_shade: [{ form: 'color', grades: ['G1', 'G2'] }, { form: 'write', grades: ['G1', 'G3'] }, { form: 'split', grades: ['G1', 'G3'] }, { form: 'dec', grades: ['G4'] }, { form: 'same', grades: ['G3'] },
    { form: 'color', fw: 'digits', grades: ['G3'] }, { form: 'color', fw: 'dec', grades: ['G4'] }, { form: 'color', fw: 'tenths', verb: 'Shade', grades: ['G4'] }, { form: 'dec', fw: 'digits', grades: ['G4'] },
    { form: 'color', fw: 'words', bar: 'rectangle', grades: ['G1'] }, { form: 'split', bar: 'rectangle', grades: ['G3'] },
    { form: 'line', grades: ['K', 'G1'] }, { form: 'line', k: 1, grades: ['K'] }, { form: 'line', bar: 'rectangle', half: 1, grades: ['G1'] }, { form: 'line', tier: 0, grades: ['G1'] },
    { form: 'bars', grades: ['G4'] }, { form: 'bars', dir: 'toimp', grades: ['G4'] }, { form: 'bars', tier: 0, grades: ['G4'] }, { form: 'bars', tier: 2, dir: 'toimp', grades: ['G4'] },
    { form: 'same', ask: 'find', grades: ['G4'] }, { form: 'same', ask: 'find', tier: 1, grades: ['G4'] }],
  fractions_circleall: ['between', 'greater', 'roundto', 'eqdec', 'digit', 'equiv', 'sum', 'same', 'divten', 'whole', 'max', 'min'].map((k) => ({ kind: k }))
    .concat(['unit', 'nonunit', 'improper'].map((w) => ({ kind: 'ftype', what: w })))
    .concat([{ kind: 'ftype', what: 'mixed', one: 1 }, { kind: 'ftype', what: 'simplest', one: 1 }, { kind: 'ftype', what: 'unit', one: 1, grades: ['G3'] }, { kind: 'greater', rel: 'less' },
      { kind: 'sum', op: '−' }, { kind: 'sum', bond: 1 }, { kind: 'sum', rel: 'gt' }, { kind: 'same', tform: 'words' }, { kind: 'same', tform: 'frac', one: 1 }, { kind: 'eqdec', one: 1 },
      { kind: 'ftype', what: 'unit', hint: 1, tier: 1, grades: ['G4'] }, { kind: 'ftype', what: 'nonunit', hint: 1, tier: 1, grades: ['G4'] }, { kind: 'ftype', what: 'nonunit', hint: 1 },
      { kind: 'max', vals: 'frac' }, { kind: 'min', vals: 'frac' }, { kind: 'roundto', one: 1 }, { kind: 'divten', one: 1 }, { kind: 'sum', bond: 1, one: 1 },
      { kind: 'same', lead: 'Circle all the ways to show {x}.', tform: 'words' }, { kind: 'whole', grades: ['G2'] },
      { kind: 'digit', lead: 'Circle all that have {x}.' }, { kind: 'sum', bond: 1, lead: 'Circle the 2 bonds that make {x}.' }, { kind: 'sum', lead: 'Circle all the additions that make {x}.' },
      { kind: 'eqdec', one: 1, lead: 'Circle the one equal to {x}.' }, { kind: 'max', ask: 'which' }, { kind: 'greater', rel: 'less', one: 1, ask: 'which' }, { kind: 'digit', one: 1, ask: 'which' },
      { kind: 'same', ask: 'which' }, { kind: 'roundto', ask: 'which' }]),
  fractions_scale: ['gl', 'cmp', 'one', 'prod'].map((f) => ({ form: f })),
  fractions_grid: ['count', 'all', 'draw', 'same'].map((f) => ({ form: f })).concat([{ form: 'draw', part: 'across' }, { form: 'draw', part: 'down' }])
};

const pages = [
  [[{ type: 'fractions_claim', params: { grade: 'G4', kind: 'round', ask: 'tf' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'fractions_claim', params: { grade: 'G3', kind: 'cmpdec', ask: 'yesno' } }], { count: 8, level: 'same' }],
  [[{ type: 'fractions_scale', params: { grade: 'G5', form: 'cmp' } }, { type: 'fractions_grid', params: { grade: 'G2', form: 'count' } }], { count: 6, level: 'mixed' }],
  [[{ type: 'fractions_shapepick', params: { grade: 'G1', ask: 'half' } }, { type: 'fractions_shade', params: { grade: 'G1', form: 'write' } }], { count: 8, level: 'mixed' }]
];

module.exports = { strand: 'fractions5', solve: require('./fractions_test.js').withWords(solve), params, pages, names: ['Tiny'] };
