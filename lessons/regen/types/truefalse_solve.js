// Independent checker for lessons/regen/types/truefalse.js. Each solver reads only the prompt
// (the statement the student sees), works out whether it is true, and scores the difficulty from
// the statement: [number of digits, kind (plain first), ...]. Never p.values or p.meta.
'use strict';

const PLACES = { one: 0, ones: 0, ten: 1, tens: 1, hundred: 2, hundreds: 2, thousand: 3, thousands: 3 };
const ITEMS = ['True', 'False'];

function statement(p, H, re, what) {
  const m = /^(.*) True or False\?$/.exec((p.frame + ' True or False?'));
  H.ok(!!m, what + ': the prompt is a statement, then True or False?');
  // the lesson's own question: True or False? (A True, B False) or Is Noor right? (A Yes, B No, params.ask 'yesno')
  const yn = /^Is [A-Z][a-z]+ right\?$/.test(p.prompt);
  H.ok(yn || p.prompt === 'True or False?', what + ': the prompt is True or False? or Is <name> right?');
  H.ok(JSON.stringify(p.choices && p.choices.items) === JSON.stringify(yn ? ['Yes', 'No'] : ITEMS), what + ': choices are ' + (yn ? 'Yes, No' : 'True, False') + ' (in that order)');
  H.ok(!p.story || /^[A-Z][a-z]+ says:$/.test(p.story), what + ': a name says the statement');
  if (yn) H.ok(p.prompt === 'Is ' + String(p.story).replace(' says:', '') + ' right?', what + ': the question names the one who says it');
  const s = m ? re.exec(m[1]) : null;
  H.ok(!!s, what + ': the statement reads as expected');
  return s;
}
function verdict(truth, score, p, H, what) {
  const right = truth ? 0 : 1;
  // the key names a mistake; a false statement shows one (the key says what the right number is)
  H.ok(!!p.key.mistake && p.key.mistake.length > 10, what + ': the key names the mistake');
  return { answer: [['A', 'B'][right]], correct: [right], score };
}
const digitsOf = (n) => String(n).length;

module.exports = {
  solve: {
    tf_compare(p, H) {
      const s = statement(p, H, /^([\d,]+) ([<>]) ([\d,]+)\.$/, 'tf_compare');
      const x = H.num(s[1]), y = H.num(s[3]), truth = s[2] === '>' ? x > y : x < y;
      const big = Math.max(x, y), small = Math.min(x, y), D = digitsOf(big);
      let kind;
      if (D === 1) kind = big - small === 1 ? 1 : 0;
      else if (digitsOf(small) < D) kind = 1;
      else kind = String(big)[0] === String(small)[0] ? 2 : 0;
      return verdict(truth, [D, kind], p, H, 'tf_compare');
    },
    tf_moreless(p, H) {
      const s = statement(p, H, /^([\d,]+) (more|less) than ([\d,]+) is ([\d,]+)\.$/, 'tf_moreless');
      const d = H.num(s[1]), n = H.num(s[3]), c = H.num(s[4]), more = s[2] === 'more';
      const m = more ? n + d : n - d, dig = Math.floor(n / d) % 10, cross = more ? dig === 9 : dig === 0;
      return verdict(c === m, [digitsOf(n), cross ? 1 : 0], p, H, 'tf_moreless');
    },
    tf_place(p, H) {
      let s = /^In ([\d,]+), the (\d) is worth ([\d,]+)\. True or False\?$/.exec((p.frame + ' True or False?'));
      if (s) {
        statement(p, H, /^In ([\d,]+), the (\d) is worth ([\d,]+)\.$/, 'tf_place');
        const str = String(H.num(s[1])), d = s[2];
        H.ok(str.split(d).length === 2, 'tf_place: the digit appears once');
        const k = str.length - 1 - str.indexOf(d), val = Number(d) * Math.pow(10, k);
        const zeroBelow = /0/.test(str.slice(str.length - k));
        return verdict(H.num(s[3]) === val, [str.length, zeroBelow ? 3 : 2], p, H, 'tf_place');
      }
      s = statement(p, H, /^((?:\d+ (?:ones?|tens?|hundreds?|thousands?)(?:, | and )?)+) is ([\d,]+)\.$/, 'tf_place');
      const bits = [...s[1].matchAll(/(\d+) (ones?|tens?|hundreds?|thousands?)/g)];
      const n = bits.reduce((a, b) => a + Number(b[1]) * Math.pow(10, PLACES[b[2]]), 0);
      H.ok(bits.every((b) => (Number(b[1]) === 1) === !/s$/.test(b[2])), 'tf_place: 1 ten, 2 tens (singular and plural)');
      const missing = bits.length < digitsOf(n);
      return verdict(H.num(s[2]) === n, [digitsOf(n), missing ? 1 : 0], p, H, 'tf_place');
    },
    tf_partition(p, H) {
      const s = statement(p, H, /^([\d,]+(?: \+ [\d,]+)*) = ([\d,]+(?: \+ [\d,]+)*)\.$/, 'tf_partition');
      const L = s[1].split(' + ').map(H.num), R = s[2].split(' + ').map(H.num);
      let n, parts, truth, kind;
      if (L.length === 1) {               // 538 = 500 + 30 + 8: plain, or a new way (flex: the first part is not the first digit's value)
        n = L[0]; parts = R; truth = parts.reduce((a, b) => a + b, 0) === n;
        kind = String(parts[0])[0] !== String(n)[0] ? 3 : 0;
      } else {                            // 7 + 60 = 67: parts out of order, or in order with a 0 place
        H.ok(R.length === 1, 'tf_partition: one number on one side');
        parts = L; n = parts.reduce((a, b) => a + b, 0); truth = R[0] === n;
        const desc = parts.every((x, i) => i === 0 || parts[i - 1] > x);
        kind = desc ? 2 : 1;
        if (desc) H.ok(/0/.test(String(n).slice(1)), 'tf_partition: parts in order have a 0 place');
      }
      return verdict(truth, [digitsOf(n), kind, digitsOf(n) === 2 && n <= 15 ? 0 : 1], p, H, 'tf_partition');
    },
    tf_round(p, H) {
      const s = statement(p, H, /^([\d,]+) rounded to the nearest ([\d,]+) is ([\d,]+)\.$/, 'tf_round');
      const n = H.num(s[1]), place = H.num(s[2]), c = H.num(s[3]);
      const below = n % place, down = n - below, a = below * 2 >= place ? down + place : down;
      const dd = Math.floor(below / (place / 10)), dk = Math.floor(n / place) % 10;
      const kind = dd === 5 && dk !== 9 ? 1 : (a !== down && dk === 9 ? 2 : 0);
      return verdict(c === a, [digitsOf(n), kind], p, H, 'tf_round');
    }
  },
  PARAMS: {
    tf_compare: [{}, { ask: 'yesno' }], tf_place: [{}, { ask: 'yesno' }], tf_partition: [{}, { ask: 'yesno' }],
    tf_moreless: [{ delta: 1, dir: 'more' }, { delta: 1, dir: 'less' }, { delta: 10, dir: 'more' }, { delta: 10, dir: 'less' }, { delta: 100, dir: 'more' },
      { delta: 100, dir: 'less' }, { delta: 1000, dir: 'more' }, { delta: 10000, dir: 'less' }, { delta: 100000, dir: 'more' }, { delta: 10, dir: 'more', ask: 'yesno' }],
    tf_round: [{ place: 10 }, { place: 100 }, { place: 1000 }, { place: 10000 }, { place: 100000 }, { place: 100, ask: 'yesno' }]
  },
  // True and False come up about evenly; every demo entry builds and its Original is right
  extra(H, R, RUNS) {
    for (const t of ['tf_compare', 'tf_moreless', 'tf_place', 'tf_partition', 'tf_round']) {
      const def = R.TYPES[t];
      for (const g of def.grades) for (const pr of module.exports.PARAMS[t] || [{}]) {
        const P = Object.assign({ grade: g }, pr), n = 100;
        R.tiers(t, P).forEach((tier, i) => {
          let trues = 0;
          for (let s = 1; s <= n; s++) if (R.generate(t, Object.assign({ tier: i }, P), 'same', s).choices.right === 0) trues++;
          H.ok(trues >= n * 0.25 && trues <= n * 0.75, t + ' ' + g + ' ' + JSON.stringify(pr) + ' tier ' + i + ': True and False mixed about evenly');
        });
      }
      for (const d of def.demo || []) {
        const o = R.build(t, d.params, d.values), s = module.exports.solve[t](o, H);
        H.ok(s.correct[0] === o.choices.right, t + ' demo ' + d.label + ': Original answer is right');
        H.ok(d.params.tier == null || d.params.tier < R.tiers(t, d.params).length, t + ' demo ' + d.label + ': tier exists');
      }
    }
  }
};
