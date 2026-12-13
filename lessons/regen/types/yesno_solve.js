// Independent checker for lessons/regen/types/yesno.js. Each solver reads only what the student sees (the question, or
// the statement and "True or False?"), works out the truth on its own, and scores the difficulty from the numbers it
// reads. Never p.values or p.meta.
'use strict';

const YN = ['Yes', 'No'], TF = ['True', 'False'];

// the question (Yes / No) or the statement (True / False): returns the text to read and checks the choices
function readQ(p, H, what) {
  const tf = p.prompt === 'True or False?';
  H.ok(JSON.stringify(p.choices && p.choices.items) === JSON.stringify(tf ? TF : YN), what + ': choices are ' + (tf ? 'True, False' : 'Yes, No') + ' (in that order)');
  H.ok(tf ? !!p.frame && !/\?$/.test(p.frame) : !p.frame && /\?$/.test(p.prompt), what + ': a question with Yes / No, or a statement with True / False');
  H.ok(!p.picture && !p.story, what + ': words only');
  return { tf, text: tf ? p.frame : p.prompt };
}
function verdict(truth, score, p, H, what) {
  const right = truth ? 0 : 1;
  H.ok(!!p.key.mistake && p.key.mistake.length > 10, what + ': the key names the mistake');
  H.ok(p.choices.why[1 - right] && !p.choices.why[right], what + ': the wrong choice has its mistake');
  return { answer: [['A', 'B'][right]], correct: [right], score };
}
const gcd = (a, b) => (b ? gcd(b, a % b) : a);
const mClass = (m) => ([2, 5, 10].includes(m) ? 0 : [3, 4].includes(m) ? 1 : 2);

module.exports = {
  solve: {
    yn_multiple(p, H) {
      const { tf, text } = readQ(p, H, 'yn_multiple');
      const RX = tf ? [
        [/^([\d,]+) is a multiple of (\d+)\.$/, 'N m', false], [/^(\d+) is a factor of ([\d,]+)\.$/, 'm N', false], [/^([\d,]+) is divisible by (\d+)\.$/, 'N m', false],
        [/^([\d,]+) ÷ (\d+) has a remainder\.$/, 'N m', true], [/^([\d,]+) can be shared into (\d+) equal groups\.$/, 'N m', false],
        [/^Share ([\d,]+) into (\d+) equal groups\. Some are left over\.$/, 'N m', true], [/^You can make (\d+) equal rows with ([\d,]+) counters\.$/, 'm N', false]]
        : [[/^Is ([\d,]+) a multiple of (\d+)\?$/, 'N m', false], [/^Is (\d+) a factor of ([\d,]+)\?$/, 'm N', false], [/^Is ([\d,]+) divisible by (\d+)\?$/, 'N m', false],
          [/^Does ([\d,]+) ÷ (\d+) have a remainder\?$/, 'N m', true], [/^Can ([\d,]+) be shared into (\d+) equal groups\?$/, 'N m', false],
          [/^Share ([\d,]+) into (\d+) equal groups\. Is any left over\?$/, 'N m', true], [/^Can you make (\d+) equal rows with ([\d,]+) counters\?$/, 'm N', false]];
      let N = 0, m = 0, inv = false, hit = false;
      for (const [rx, order, iv] of RX) {
        const x = rx.exec(text);
        if (!x) continue;
        hit = true; inv = iv;
        [N, m] = order === 'N m' ? [H.num(x[1]), +x[2]] : [H.num(x[2]), +x[1]];
      }
      H.ok(hit, 'yn_multiple: the question reads as expected');
      H.ok(N > m && m >= 2, 'yn_multiple: the number is bigger than the divisor');
      // the truth by repeated subtraction, not by %
      let left = N; while (left >= m) left -= m;
      const divides = left === 0, D = String(N).length;
      return verdict(inv ? !divides : divides, [D >= 3 ? D : 0, mClass(m), N <= 5 * m ? 0 : N <= 10 * m ? 1 : 2], p, H, 'yn_multiple');
    },
    yn_prime(p, H) {
      const { tf, text } = readQ(p, H, 'yn_prime');
      const x = (tf ? /^(\d+) is a prime number\.$/ : /^Is (\d+) (?:a prime number|prime)\?$/).exec(text);
      H.ok(!!x, 'yn_prime: the question reads as expected');
      const N = +x[1];
      let prime = N >= 2;
      for (let d = 2; d * d <= N; d++) if (N % d === 0) prime = false;
      return verdict(prime, [N <= 20 ? 0 : N <= 50 ? 1 : 2], p, H, 'yn_prime');
    },
    yn_equiv(p, H) {
      const { tf, text } = readQ(p, H, 'yn_equiv');
      const x = (tf ? /^(\d+)\/(\d+) = (\d+)\/(\d+)\.$/ : /^Is (\d+)\/(\d+) equivalent to (\d+)\/(\d+)\?$/).exec(text);
      H.ok(!!x, 'yn_equiv: the question reads as expected');
      const [a, b, c, d] = x.slice(1, 5).map(Number);
      H.ok(a < b && c < d, 'yn_equiv: proper fractions');
      // equivalent: both in simplest form are the same fraction
      const g1 = gcd(a, b), g2 = gcd(c, d), same = a / g1 === c / g2 && b / g1 === d / g2;
      const big = Math.max(b, d);
      return verdict(same, [big <= 12 ? 0 : big <= 30 ? 1 : 2], p, H, 'yn_equiv');
    }
  },
  PARAMS: {
    yn_multiple: [{}, { ask: 'factor' }, { ask: 'divisible', grades: 'G4 G5' }, { ask: 'remainder' }, { ask: 'share', grades: 'K G1 G2 G3' }, { ask: 'left', m: 5, grades: 'G3 G4 G5' }, { ask: 'rows', grades: 'G2 G3' }, { ask: 'rows', m: 4, words: 'tf', grades: 'G2' },
      { m: 2 }, { m: 3, words: 'tf' }, { m: 6 }, { m: 10, grades: 'G2 G3' }, { m: 4, ask: 'factor', words: 'tf' }, { m: 12, grades: 'G3 G4 G5' }, { m: 9, ask: 'divisible', grades: 'G5' }],
    yn_prime: [{}, { words: 'tf' }, { short: 1 }],
    yn_equiv: [{}, { dir: 'down' }, { words: 'tf' }]
  },
  // Yes and No come up about evenly
  extra(H, R) {
    for (const t of ['yn_multiple', 'yn_prime', 'yn_equiv']) {
      for (const g of R.TYPES[t].grades) for (const pr of module.exports.PARAMS[t]) {
        if (pr.grades && pr.grades.split(' ').indexOf(g) < 0) continue;
        const P = Object.assign({ grade: g }, pr); delete P.grades;
        R.tiers(t, P).forEach((tier, i) => {
          let yes = 0; const n = 60;
          for (let s = 1; s <= n; s++) if (R.generate(t, Object.assign({ tier: i }, P), 'same', s).choices.right === 0) yes++;
          H.ok(yes >= n * 0.25 && yes <= n * 0.75, t + ' ' + g + ' ' + JSON.stringify(pr) + ' tier ' + i + ': Yes and No mixed about evenly');
        });
      }
    }
  }
};
