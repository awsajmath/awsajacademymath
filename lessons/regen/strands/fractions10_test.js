// Solvers for the Fractions round 10 types (r6, 19 Dec): fractions_which (circle the one: the numerator or denominator, a
// digit's value, a digit, a decimal, the word form, the number from its places, the decimal of a hundred square, the closer
// whole number) and fractions_wholeparts (circle the parts of a whole). lessons/regen/strands/fractions.js, ROUND 10.
// Run by the shared runner: node lessons/regen/strands_test.js 60 fractions
// They read only the prompt, the frame, the choices and the picture.
'use strict';

const PL = { hundreds: 2, tens: 1, ones: 0, tenths: -1, hundredths: -2, thousandths: -3, hundred: 2, ten: 1, one: 0, tenth: -1, hundredth: -2, thousandth: -3 };
const PLN = { 2: ['hundred', 'hundreds'], 1: ['ten', 'tens'], 0: ['one', 'ones'], '-1': ['tenth', 'tenths'], '-2': ['hundredth', 'hundredths'], '-3': ['thousandth', 'thousandths'] };
const fmt = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
// exact value of a decimal string in thousandths (BigInt-free: small numbers)
const th = (s) => { const [a, b = ''] = String(s).replace(/,/g, '').split('.'); return Number(a) * 1000 + Number((b + '000').slice(0, 3)); };
const dec = (d, pl) => (pl >= 0 ? fmt(d * 10 ** pl) : '0.' + '0'.repeat(-pl - 1) + d);
const words = (d, pl) => d + ' ' + PLN[pl][d === 1 ? 0 : 1];
const labels = (svg) => [...String(svg).matchAll(/<text[^>]*>(.*?)<\/text>/g)].map((m) => m[1].replace(/<[^>]+>/g, '').trim());
// the place of each digit of a number string: [{ d, pl }]
function places(s) {
  const [w, f = ''] = s.split('.'), o = [];
  for (let i = 0; i < w.length; i++) o.push({ d: +w[i], pl: w.length - 1 - i });
  for (let i = 0; i < f.length; i++) o.push({ d: +f[i], pl: -(i + 1) });
  return o;
}
function pickOne(p, H, rightItem, score, what) {
  const it = p.choices.items, idx = it.indexOf(rightItem);
  H.ok(idx >= 0 && it.filter((x) => x === rightItem).length === 1, what + ': the right item is there once');
  H.ok(new Set(it).size === it.length && it.every((x) => th(x) !== th(rightItem) || x === rightItem || !/^[\d.,]+$/.test(x)), what + ': no other item has the same value');
  const list = p.choices.style === 'list';
  return { answer: [list ? 'ABCD'[idx] : rightItem], right: idx, score };
}

const solve = {
  fractions_which(p, H) {
    const P = p.prompt;
    let m;
    if ((m = /^(?:Circle the (numerator|denominator) of (\d+)\/(\d+)\.|In (\d+)\/(\d+), which number is the (numerator|denominator)\? Circle\.|(\d+)\/(\d+): which number is the (numerator|denominator)\? Circle\.|Circle the (numerator|denominator)\.|Which number is the (numerator|denominator)\?)$/.exec(P))) {
      const w = m[1] || m[6] || m[9] || m[10] || m[11];
      let n = +(m[2] || m[4] || m[7]), d = +(m[3] || m[5] || m[8]);
      if (!n) { const l = labels(p.picture); H.ok(l.length === 2, 'fractions_which: the fraction is drawn'); n = +l[0]; d = +l[1]; }
      H.ok(n !== d && p.choices.items.join(' ') === n + ' ' + d, 'fractions_which: the items are the numerator and the denominator');
      return pickOne(p, H, String(w === 'numerator' ? n : d), [n > d ? 2 : d <= 5 ? 0 : 1], 'fractions_which');
    }
    if ((m = /^(?:In ([\d.]+), what is the (\d) worth\? Circle it\.|What is the (\d) in ([\d.]+) worth\? Circle it\.|Circle the value of the (\d) in ([\d.]+)\.)$/.exec(P))) {
      const s = m[1] || m[4] || m[6], dg = +(m[2] || m[3] || m[5]), at = places(s).filter((x) => x.d === dg);
      H.ok(at.length === 1, 'fractions_which: worth: the digit is in the number once');
      const words1 = /[a-z]/.test(p.choices.items[0]);
      const dp = (s.split('.')[1] || '').length;
      return pickOne(p, H, words1 ? words(dg, at[0].pl) : dec(dg, at[0].pl), [dp], 'fractions_which: worth');
    }
    if ((m = /^Which digit of ([\d.]+) is in the (tenths|hundredths|thousandths) place\? Circle\.$/.exec(P))) {
      const at = places(m[1]).filter((x) => x.pl === PL[m[2]])[0];
      H.ok(p.choices.items.every((x) => places(m[1]).some((y) => String(y.d) === x)), 'fractions_which: digit: every item is a digit of the number');
      return pickOne(p, H, String(at.d), [-at.pl - 1], 'fractions_which: digit');
    }
    if ((m = /^(?:Circle (\d+) (tenths?|hundredths?|thousandths?)\.|Which is (\d+) (tenths?|hundredths?|thousandths?)\? Circle one\.|Which decimal is (\d+) (tenths?|hundredths?|thousandths?)\? Circle it\.)$/.exec(P))) {
      const d = +(m[1] || m[3] || m[5]), pl = PL[m[2] || m[4] || m[6]];
      H.ok((d === 1) === !/s$/.test(m[2] || m[4] || m[6]), 'fractions_which: find: one tenth, 2 tenths');
      return pickOne(p, H, dec(d, pl), [-pl - 1], 'fractions_which: find');
    }
    if ((m = /^Circle the word form of (0\.\d+)\.$/.exec(P))) {
      const ps = places(m[1]), last = ps[ps.length - 1];
      H.ok(ps.slice(0, -1).every((x) => x.d === 0), 'fractions_which: wordform: one digit');
      return pickOne(p, H, words(last.d, last.pl), [-last.pl - 1], 'fractions_which: wordform');
    }
    if ((m = /^Which number has (.+)\? Circle it\.$/.exec(P))) {
      const parts = [...m[1].matchAll(/(\d) (ones?|tenths?|hundredths?|thousandths?)/g)];
      H.ok(parts.map((x) => x[0]).join(' ').length > 0 && m[1].replace(/,| and/g, '').split(' ').length === parts.length * 2, 'fractions_which: parts: the places are listed');
      let u = 0; parts.forEach((x) => { u += +x[1] * 10 ** (PL[x[2]] + 3); });
      const want = p.choices.items.filter((x) => th(x) === u);
      H.ok(want.length === 1, 'fractions_which: parts: one item has that value');
      return pickOne(p, H, want[0], [parts.length - 1], 'fractions_which: parts');
    }
    if ((m = /^(\d+) squares are shaded\. Circle the decimal\.$/.exec(P))) {
      const k = +m[1], sq = (String(p.picture).match(/<rect [^>]*fill="#9ecbe8"/g) || []).length, all = (String(p.picture).match(/<rect [^>]*width="26"/g) || []).length;
      H.ok(sq === k && all === 100, 'fractions_which: squares: a hundred square with ' + k + ' shaded');
      return pickOne(p, H, (k / 100).toFixed(2), [k > 9 ? 1 : 0], 'fractions_which: squares');
    }
    if ((m = /^Is ([\d.]+) closer to (\d+) or (\d+)\? Circle (?:it|the number)\.$/.exec(P))) {
      const x = th(m[1]), a = +m[2], b = +m[3];
      H.ok(b === a + 1 && x > a * 1000 && x < b * 1000 && x * 2 !== (a + b) * 1000 && p.choices.items.join(' ') === a + ' ' + b, 'fractions_which: closer: between the two whole numbers, not halfway');
      return pickOne(p, H, String(x * 2 < (a + b) * 1000 ? a : b), [(m[1].split('.')[1] || '').length], 'fractions_which: closer');
    }
    if ((m = /^(?:Write the (tenths|hundredths|thousandths) digit in ([\d.]+)\.|What is the (tenths|hundredths|thousandths) digit in ([\d.]+)\?)$/.exec(P))) {
      const pl = PL[m[1] || m[3]], s = m[2] || m[4], at = places(s).filter((x) => x.pl === pl);
      H.ok(at.length === 1 && places(s).filter((x) => x.d === at[0].d).length === 1 && p.frame === (m[3] ? 'The ' + m[3] + ' digit is [].' : '[]'), 'fractions_which: write the digit: one box, the digit once');
      return { answer: [String(at[0].d)], score: [-pl - 1] };
    }
    if ((m = /^10 (ones|tenths|hundredths|thousandths) (?:make 1 ___|= \?)\. Circle\.$/.exec(P)) || (m = /^10 (ones|tenths|hundredths|thousandths) = \? Circle\.$/.exec(P))) {
      const sm = PL[m[1]], up = sm + 1, eq = /= \?/.test(P);
      const want = eq ? '1 ' + (up === 0 ? 'whole' : PLN[up][0]) : PLN[up][0];
      return pickOne(p, H, want, [-sm], 'fractions_which: exch');
    }
    if ((m = /^((?:10 × )+10) = \? Circle\.$/.exec(P)) || (m = /^Which is equal to 10([²³⁴⁵])\? Circle it\.$/.exec(P))) {
      const n = m[1].includes('10') ? m[1].split(' × ').length : { '²': 2, '³': 3, '⁴': 4, '⁵': 5 }[m[1]];
      return pickOne(p, H, fmt(10 ** n), [n], 'fractions_which: pow');
    }
    if ((m = /^Circle (how many places|which way|what undoes)(?: the digits move for)? ([×÷]) (10|100|1,000)\.$/.exec(P))) {
      const pw = { 10: 1, 100: 2, '1,000': 3 }[m[3]], inv = m[2] === '×' ? '÷' : '×';
      const want = m[1] === 'how many places' ? String(pw) : m[1] === 'which way' ? (m[2] === '×' ? 'left' : 'right') : inv + ' ' + m[3];
      return pickOne(p, H, want, [pw], 'fractions_which: moves');
    }
    H.ok(false, 'fractions_which: a known question: ' + P);
    return { answer: ['?'], score: [0] };
  },
  fractions_inwholes(p, H) {
    const W = { half: 2, halves: 2, thirds: 3, quarters: 4, fifths: 5, sixths: 6, eighths: 8, ninths: 9, tenths: 10, twelfths: 12 };
    const cut = (svg) => { const ps = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => H.part(svg, 'pie' + i)).filter(Boolean); return ps.map((g) => (g.match(/<path /g) || []).length); };
    const band = (t) => (t <= 12 ? 0 : t <= 30 ? 1 : 2);
    let m;
    if ((m = /^(?:How many (\w+) make one whole\?|Count the (\w+) in 1 whole\.)$/.exec(p.prompt))) {
      const d = W[m[1] || m[2]], c = cut(p.picture), b = H.part(p.picture, 'bar0'), bc = b ? (b.match(/<rect /g) || []).length : 0;
      H.ok((c.length === 1 && c[0] === d && !b) || (!c.length && bc === d && !H.part(p.picture, 'bar1')), 'fractions_inwholes: one circle (or bar) cut in ' + d);
      H.ok(p.frame === '[] ' + (m[1] || m[2]), 'fractions_inwholes: one frame');
      return { answer: [String(d)], score: [d <= 4 ? 0 : d <= 8 ? 1 : 2] };
    }
    if ((m = /^There are (\d+) (\w+) in 1 whole\. Find the \2 in (\d+) wholes\.$/.exec(p.prompt)) || (m = /^The pizzas are cut into ()(\w+)\. How many \2 are there\?$/.exec(p.prompt))) {
      const d = W[m[2]], c = cut(p.picture), n = m[3] ? +m[3] : c.length;
      H.ok((!m[1] || +m[1] === d) && c.length === n && c.every((x) => x === d), 'fractions_inwholes: ' + n + ' circles, each cut in ' + d);
      return { answer: [String(n * d)], score: [band(n * d)] };
    }
    if ((m = /^(\d+) wholes\. Each whole is (\d+) parts\. Find how many parts\.$/.exec(p.prompt))) {
      H.ok(p.frame === m[1] + ' × ' + m[2] + ' = []', 'fractions_inwholes: parts frame');
      return { answer: [String(+m[1] * +m[2])], score: [band(+m[1] * +m[2])] };
    }
    m = /^([A-Z][a-z]+) has (\d+) cakes\. \1 cuts each cake (?:in (half)|into (\w+))\.$/.exec(p.story);
    H.ok(!!m && p.prompt === 'How many ' + (m[3] ? 'halves' : m[4]) + ' are there?', 'fractions_inwholes: cake story');
    const t = +m[2] * (m[3] ? 2 : W[m[4]]);
    return { answer: [String(t)], score: [band(t)] };
  },
  fractions_wholeparts(p, H) {
    const PARTS = { house: ['door', 'window', 'roof', 'wall', 'step'], tree: ['leaf', 'trunk', 'branch', 'root'], car: ['wheel', 'door', 'window', 'seat', 'light'],
      hand: ['finger', 'thumb', 'nail', 'palm'], bike: ['wheel', 'seat', 'pedal', 'bell'], chair: ['leg', 'seat', 'back'] };
    const m = /^(?:The|A) (\w+) is the whole\. (?:Circle the parts of the \1\.|Circle all the parts\.) Write the letters\.$/.exec(p.prompt);
    H.ok(!!m && !!PARTS[m[1]], 'fractions_wholeparts: a known whole');
    const items = p.frame.split(/; {6}/), L = [];
    items.forEach((x, i) => { const w = x.replace(/^[A-F]\) {2}/, ''); H.ok(x.startsWith('ABCDEF'[i] + ')  '), 'fractions_wholeparts: lettered in order'); if (PARTS[m[1]].includes(w)) L.push('ABCDEF'[i]); });
    H.ok(L.length >= 2 && L.length < items.length, 'fractions_wholeparts: some cards are parts, some are not');
    return { answer: [L.join(', ')], value: (a) => a.replace(/ and /g, ', ') === L.join(', '), score: [items.length] };
  }
};

const range = (n) => Array.from({ length: n }, (x, i) => i);
const params = {
  fractions_which: [{ kind: 'worth' }, { kind: 'worth', say: 'words', q: 'in' }, { kind: 'worth', q: 'value', letters: 1 }, { kind: 'digit' }, { kind: 'find' }, { kind: 'find', q: 'which' }, { kind: 'find', q: 'whichdec', letters: 1 },
    { kind: 'find', nch: 3 }, { kind: 'wordform' }, { kind: 'parts', letters: 1 }, { kind: 'squares' }, { kind: 'closer' }, { kind: 'closer', tail: 'number' },
    { kind: 'numden', w: 'numerator' }, { kind: 'numden', q: 'in' }, { kind: 'numden', q: 'colon' }, { kind: 'numden', w: 'numerator', q: 'pic' }, { kind: 'numden', q: 'picq' }]
    .concat(range(4).map((i) => ({ kind: 'worth', tier: i, grades: ['G4'] })), range(4).map((i) => ({ kind: 'worth', say: 'words', q: 'in', tier: i, grades: ['G4'] })),
      range(3).map((i) => ({ kind: 'digit', tier: i, grades: ['G4'] })), range(3).map((i) => ({ kind: 'find', tier: i, grades: ['G5'] })), range(3).map((i) => ({ kind: 'find', nch: 3, tier: i, grades: ['G5'] })),
      range(3).map((i) => ({ kind: 'wordform', tier: i, grades: ['G5'] })), range(3).map((i) => ({ kind: 'parts', tier: i, letters: 1, grades: ['G3'] })), range(2).map((i) => ({ kind: 'squares', tier: i, grades: ['G4'] })),
      range(3).map((i) => ({ kind: 'closer', tier: i, grades: ['G3'] })), range(3).map((i) => ({ kind: 'numden', tier: i, q: 'in', grades: ['G4'] })),
      [{ kind: 'digit', write: 1 }, { kind: 'digit', write: 1, q: 'what' }, { kind: 'exch' }, { kind: 'exch', q: 'eq' }, { kind: 'pow' }, { kind: 'pow', q: 'exp', letters: 1 }, { kind: 'moves' }, { kind: 'moves', q: 'way' }, { kind: 'moves', q: 'undo' }],
      range(3).map((i) => ({ kind: 'digit', write: 1, tier: i, grades: ['G3'] })), range(4).map((i) => ({ kind: 'exch', tier: i, grades: ['G3'] })), range(4).map((i) => ({ kind: 'exch', q: 'eq', tier: i, grades: ['G4'] })),
      range(4).map((i) => ({ kind: 'pow', tier: i, grades: ['G5'] })), range(3).map((i) => ({ kind: 'moves', q: 'undo', tier: i, grades: ['G4'] })), range(3).map((i) => ({ kind: 'moves', q: 'way', tier: i, grades: ['G4'] }))),
  fractions_inwholes: [{}, { ask: 'cut' }, { ask: 'pizzas' }, { ask: 'parts' }, { ask: 'one' }, { ask: 'one', q: 'count' }]
    .concat(range(3).map((i) => ({ tier: i, grades: ['G3'] })), range(3).map((i) => ({ tier: i, ask: 'cut', grades: ['G4'] })), range(3).map((i) => ({ tier: i, ask: 'one', grades: ['G4'] }))),
  fractions_wholeparts: [{}, { ask: 'all' }].concat(range(4).map((i) => ({ tier: i, grades: ['G1'] })))
};
const pages = [[[{ type: 'fractions_which', params: { grade: 'G4', kind: 'worth' } }, { type: 'fractions_which', params: { grade: 'G4', kind: 'numden' } }], { count: 6, level: 'mixed' }]];

module.exports = { strand: 'fractions10', solve, params, pages };
