// Independent solvers for lessons/regen/types/quick.js (qk_* types), run by lessons/regen/regen_test.js.
// Each works the answer out from the prompt, the story, the frame and the picture only (never p.values or p.meta),
// and gives a difficulty score (Easier < Same < Harder).
'use strict';
const PLACES = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
const num = (s) => Number(String(s).replace(/,/g, ''));
const nz = (n) => String(n).split('').filter((c) => c !== '0').length;
const digitAt = (n, k) => Math.floor(n / Math.pow(10, k)) % 10;
const len = (n) => String(Math.floor(n)).length;
function lex(a, b) { for (let i = 0; i < Math.max(a.length, b.length); i++) { if ((a[i] || 0) !== (b[i] || 0)) return (a[i] || 0) - (b[i] || 0); } return 0; }
function maxScore(list) { return list.reduce((m, x) => (lex(x, m) > 0 ? x : m)); }

const solve = {
  qk_digit(p, H) {
    const lines = p.frame.split('\n');
    let m;
    if ((m = /^In ([\d,]+) the (\d) is worth \[\]\.$/.exec(p.frame))) {
      H.ok(p.prompt === 'Complete.', 'qk_digit worth: Complete.');
      const n = num(m[1]), s = String(n), d = m[2], i = s.indexOf(d);
      H.ok(i >= 0 && s.indexOf(d, i + 1) < 0 && d !== '0', 'qk_digit worth: the digit is in the number once');
      const k = s.length - 1 - i;
      H.ok(k > 0, 'qk_digit worth: not the ones digit');
      return { answer: [H.fmt(+d * Math.pow(10, k))], score: [s.length, k] };
    }
    if ((m = /^What is the ([a-z ]+) digit in ([\d,]+)\?$/.exec(p.prompt))) {
      H.ok(p.frame === '[]', 'qk_digit digit: one box');
      const k = PLACES.indexOf(m[1]), n = num(m[2]);
      H.ok(k >= 0 && k < len(n), 'qk_digit digit: a place of the number');
      return { answer: [String(digitAt(n, k))], score: [len(n), k] };
    }
    // "796 has 7 hundreds and [] tens.": every bigger place is given, so [] can only be the digit ("796 has [] tens" could be 79)
    const rows = lines.map((l) => {
      const f = /^In ([\d,]+) the ([a-z ]+) digit is \[\]\.$/.exec(l);
      if (f) return f;
      const q = /^([\d,]+) has (?:(\d [a-z ]+?(?:, \d [a-z ]+?)*) and )?\[\] ([a-z ]+)\.$/.exec(l);
      if (!q) return null;
      const n = num(q[1]), k = PLACES.indexOf(q[3]), up = [];
      for (let j = len(n) - 1; j > k; j--) { const d = digitAt(n, j); up.push(d + ' ' + (d === 1 ? PLACES[j].replace(/s$/, '') : PLACES[j])); }
      H.ok(up.join(', ') === (q[2] || ''), 'qk_digit has: the bigger places are given, right and in order: ' + l);
      return [q[0], q[1], q[3]];
    });
    H.ok(rows.every(Boolean), 'qk_digit has: every line is "N has a hundreds and [] tens."');
    const got = rows.map((r) => ({ n: num(r[1]), k: PLACES.indexOf(r[2]) }));
    H.ok(got.every((g) => g.k >= 0), 'qk_digit has: a place name');
    const ans = got.map((g) => String(digitAt(g.n, g.k)));
    if (lines.length === 1) {
      const g = got[0], wr = /^Write the ([a-z ]+) in ([\d,]+)\.$/.exec(p.prompt);
      H.ok(p.prompt === 'Complete.' || (!!wr && PLACES.indexOf(wr[1]) === g.k && num(wr[2]) === g.n), 'qk_digit has: Complete. or Write the tens in N.');
      H.ok(g.k < len(g.n), 'qk_digit has: a place of the number');
      return { answer: ans, score: [len(g.n), g.k] };
    }
    H.ok(p.prompt === 'Complete.', 'qk_digit has2: Complete.');
    H.ok(new Set(got.map((g) => g.k)).size === got.length, 'qk_digit has2: a different place on each line');
    return { answer: ans, score: [Math.max(...got.map((g) => len(g.n))), ans.indexOf('0') >= 0 ? 1 : 0, lines.length] };
  },
  qk_units2(p, H) {
    H.ok(p.prompt === 'Complete.', 'qk_units2: Complete.');
    const lines = p.frame.split('\n');
    H.ok(lines.length === 2, 'qk_units2: 2 lines');
    const U = { tens: 10, hundreds: 100, thousands: 1000 };
    const got = lines.map((l) => {
      const a = /^([\d,]+) = \[\] (tens|hundreds|thousands)$/.exec(l), b = /^There are \[\] (tens|hundreds|thousands) in ([\d,]+)\.$/.exec(l);
      H.ok(!!(a || b), 'qk_units2: "N = [] tens" or "There are [] tens in N."');
      return a ? { n: num(a[1]), u: U[a[2]] } : { n: num(b[2]), u: U[b[1]] };
    });
    H.ok(got.every((g) => g.n % g.u === 0 && g.u === got[0].u), 'qk_units2: whole units, the same unit');
    const q = got.map((g) => g.n / g.u);
    return { answer: q.map(H.fmt), score: maxScore(q.map((x) => [nz(x), len(x) - 1])) };
  },
  qk_steps(p, H) {
    const lines = p.frame.split('\n');
    const d = lines.map((l) => /^([\d,]+) (more|less) than ([\d,]+) is \[\]\.$/.exec(l));
    if (d.every(Boolean)) {
      H.ok(p.prompt === 'Complete.', 'qk_steps delta: Complete.');
      H.ok(lines.length >= 2 && lines.length <= 3 && d.every((x) => x[1] === d[0][1]), 'qk_steps delta: 2 or 3 lines, one step');
      H.ok(d.some((x) => x[2] === 'more') && d.some((x) => x[2] === 'less'), 'qk_steps delta: more and less');
      const step = num(d[0][1]), got = d.map((x) => ({ s: num(x[3]), e: x[2] === 'more' ? num(x[3]) + step : num(x[3]) - step }));
      H.ok(got.every((g) => g.e > 0), 'qk_steps delta: whole numbers');
      const kind = got.some((g) => g.s % 50) ? 3 : got.some((g) => Math.max(g.s, g.e) > 500) ? 2 : got.some((g) => g.s % 100) ? 1 : 0;
      return { answer: got.map((g) => H.fmt(g.e)), score: [kind] };
    }
    const b = lines.map((l) => /^(Before|After) (\d+): \[\]$/.exec(l));
    H.ok(b.every(Boolean), 'qk_steps ba: "Before N: []" or "After N: []"');
    const got = b.map((x) => ({ n: +x[2], m: x[1] === 'After' ? +x[2] + 1 : +x[2] - 1 }));
    const w = /^Write the number (before|after) (\d+) and the number (before|after) (\d+)\.$/.exec(p.prompt);
    H.ok(p.prompt === 'Fill in the numbers.' || (!!w && lines.length === 2 && +w[2] === got[0].n && +w[4] === got[1].n && w[1] === b[0][1].toLowerCase() && w[3] === b[1][1].toLowerCase()), 'qk_steps ba: the question');
    const top = Math.max(...got.map((g) => g.n)), band = top <= 20 ? 0 : top <= 50 ? 1 : 2;
    const cross = got.some((g) => Math.floor(g.n / 10) !== Math.floor(g.m / 10)) ? 1 : 0;
    return { answer: got.map((g) => String(g.m)), score: [band, cross] };
  },
  qk_count(p, H) {
    const lines = p.frame.split('\n');
    if (lines.length === 2) {
      const m = /^Count in ([\d,]+)s from ([\d,]+), forwards and backwards\.$/.exec(p.prompt);
      H.ok(!!m, 'qk_count both: the question');
      const s = num(m[1]), a = num(m[2]);
      H.ok(lines.every((l) => l === H.fmt(a) + ', [], [], []'), 'qk_count both: 2 lines from the start number');
      const up = [1, 2, 3].map((i) => a + i * s), down = [1, 2, 3].map((i) => a - i * s);
      H.ok(down[2] >= 0, 'qk_count both: no numbers under 0');
      const big = s * 10, cr = (q) => [a, ...q].some((x, i, arr) => i > 0 && Math.floor(x / big) !== Math.floor(arr[i - 1] / big));
      return { answer: up.concat(down).map(H.fmt), score: [a % s ? 1 : 0, cr(up) || cr(down) ? 1 : 0, a <= 2 * s ? 0 : 1] };
    }
    const sep = p.frame.indexOf(' · ') >= 0 ? ' · ' : ', ', bits = p.frame.split(sep);
    const shown = bits.filter((x) => x !== '[]').map(num), nb = bits.length - shown.length;
    H.ok(bits.slice(0, shown.length).every((x) => x !== '[]') && nb >= 1, 'qk_count list: the numbers, then the boxes');
    const s = shown[1] - shown[0];
    H.ok(s > 0 && shown.every((x, i) => i === 0 || x - shown[i - 1] === s), 'qk_count list: the same step each time');
    const pm = /^Count in ([a-z]+|[\d,]+s)\.$/.exec(p.prompt), up = /^The numbers go up by ([\d,]+)\. Complete\.$/.exec(p.prompt);
    const W = { tens: 10, twos: 2, fives: 5, hundreds: 100 };
    H.ok((pm && (W[pm[1]] === s || num(pm[1].replace(/s$/, '')) === s)) || (up && num(up[1]) === s) || p.prompt === 'Complete.', 'qk_count list: the step in the question');
    const all = shown.slice(); for (let i = 0; i < nb; i++) all.push(all[all.length - 1] + s);
    const big = s * 10, a = shown[0], cr = all.some((x, i) => i > 0 && Math.floor(x / big) !== Math.floor(all[i - 1] / big));
    return { answer: all.slice(shown.length).map(H.fmt), score: [a % s ? 1 : 0, a % s && cr ? 1 : 0, a <= 2 * s ? 0 : 1] };
  },
  qk_track(p, H) {
    H.ok(p.frame === '' && /number track/.test(p.picture), 'qk_track: a number track, boxes below');
    const cells = H.svgTexts(p.picture);
    H.ok(cells.length === 6 && cells.slice(3).every((c) => c === '?') && cells.slice(0, 3).every((c) => /^\d+$/.test(c)), 'qk_track: 3 numbers, then 3 empty cells');
    const seq = cells.slice(0, 3).map(Number), dir = seq[1] - seq[0];
    H.ok(Math.abs(dir) === 1 && seq[2] - seq[1] === dir, 'qk_track: 1 more or 1 less each time');
    const back = dir < 0, way = back ? 'backwards' : 'forwards';
    H.ok(new RegExp('^(?:[A-Z][a-z]+ counts ' + way + ' from ' + seq[0] + '\\. Fill the 3 empty boxes\\.|Count ' + way + ' from ' + seq[0] + '\\.|Count ' + way + '\\. Complete the track\\.)$').test(p.prompt), 'qk_track: the question says the way');
    const blanks = [1, 2, 3].map((i) => seq[2] + i * dir), all = seq.concat(blanks);
    H.ok(Math.min(...all) >= 0, 'qk_track: no numbers under 0');
    const band = Math.max(...all) <= 20 ? 0 : 1, ten = blanks.some((x) => x % 10 === 0) ? 1 : 0, pass = blanks.slice(0, 2).some((x) => x % 10 === 0) ? 1 : 0;
    return { answer: blanks.map(String), score: [band, ten, pass] };
  },
  qk_between(p, H) {
    const t = p.story + ' ' + p.prompt;
    const m = /greater than (\d+) and less than (\d+)\./.exec(t) || /more than (\d+) cubes\. \S+ has fewer than (\d+) cubes\./.exec(t) || /number is greater than (\d+)\. It is less than (\d+)\./.exec(t);
    H.ok(!!m, 'qk_between: greater than a and less than b');
    const a = +m[1], b = +m[2], fit = [];
    for (let x = a + 1; x < b; x++) fit.push(x);
    H.ok(fit.length === 2 && (p.frame.match(/\[\]/g) || []).length === 2 && / \[\] or \[\]/.test(p.frame), 'qk_between: exactly 2 numbers fit, 2 boxes');
    const cr = Math.floor((a + 1) / 10) !== Math.floor((a + 2) / 10) || (a + 1) % 10 === 0 || (a + 2) % 10 === 0;
    const band = a <= 2 ? 0 : a <= 9 ? 1 : a <= 17 ? 2 : a <= 50 ? 3 : a <= 97 ? 4 : 5;
    return { answer: fit.map(String), score: [band, cr ? 1 : 0] };
  },
  qk_times10(p, H) {
    let m = /^10 × ([\d,]+) = \[\]$/.exec(p.frame);
    if (m) {
      const n = num(m[1]);
      H.ok(p.prompt === 'What is 10 times ' + m[1] + '?', 'qk_times10 times: the question');
      return { answer: [H.fmt(10 * n)], score: [len(10 * n), nz(n)] };
    }
    m = /^([\d,]+) ÷ ([\d,]+) = \[\]$/.exec(p.frame);
    H.ok(!!m && p.prompt === 'What is ' + m[1] + ' ÷ ' + m[2] + '?', 'qk_times10 ratio: the question');
    const a = num(m[1]), b = num(m[2]);
    H.ok(a % b === 0 && /^10+$/.test(String(a / b)), 'qk_times10 ratio: 10 or 100 times');
    return { answer: [H.fmt(a / b)], score: [len(a / b), len(a), nz(a)] };
  },
  qk_change(p, H) {
    let n, d, more, m;
    if ((m = /^What is ([\d,]+) (more|less) than ([\d,]+)\? Circle the digit that changes\.$/.exec(p.prompt))) {
      d = num(m[1]); more = m[2] === 'more'; n = num(m[3]);
      H.ok(p.frame === m[1] + ' ' + m[2] + ': []', 'qk_change what: the box');
    } else if ((m = /^\[\] is ([\d,]+) (more|less) than ([\d,]+)\.$/.exec(p.frame))) {
      d = num(m[1]); more = m[2] === 'more'; n = num(m[3]);
      H.ok(p.prompt === 'Complete. Circle the digit that changes.', 'qk_change complete: the question');
    } else {
      m = /^Find ([\d,]+) ([+−]) ([\d,]+)\. Circle the place that changes\.$/.exec(p.prompt);
      H.ok(!!m && p.frame === m[1] + ' ' + m[2] + ' ' + m[3] + ' = []', 'qk_change find: the question and the box');
      n = num(m[1]); more = m[2] === '+'; d = num(m[3]);
    }
    H.ok(/^10*$/.test(String(d)), 'qk_change: 1, 10, 100 or 1,000');
    const a = more ? n + d : n - d, k = len(d) - 1;
    const changed = PLACES.filter((x, j) => j < Math.max(len(n), len(a)) && digitAt(n, j) !== digitAt(a, j));
    H.ok(changed.length === 1, 'qk_change: exactly one digit changes');
    const right = p.choices.items.indexOf(changed[0]);
    H.ok(right >= 0 && p.choices.items.every((x) => PLACES.indexOf(x) >= 0), 'qk_change: the places to circle');
    return { correct: [right], answer: [H.fmt(a)], score: [len(n), len(n) === 2 ? (n < 20 ? 0 : n < 50 ? 1 : 2) : d > 1 && n % d === 0 ? 0 : /0/.test(String(n)) ? 2 : 1] };
  },
  qk_jumps(p, H) {
    const m = /^How many jumps from (\d+) to (\d+)\?$/.exec(p.prompt);
    H.ok(!!m && p.frame === '[] jumps' && /number line/.test(p.picture), 'qk_jumps: the question, the box, the line');
    const a = +m[1], b = +m[2], j = Math.abs(b - a);
    const labels = (String(p.picture).match(/>(\d+)<\/text>/g) || []).map((x) => +x.replace(/\D/g, ''));
    H.ok(labels.indexOf(a) >= 0 && labels.indexOf(b) >= 0 && labels.indexOf(j) < 0, 'qk_jumps: both numbers on the line, not the answer');
    return { answer: [String(j)], score: [b < a ? 1 : 0, j] };
  },
  qk_teen(p, H) {
    H.ok(p.prompt === 'Complete the number sentence.' && p.frame === '10 + [] = []', 'qk_teen: the sentence');
    const n = (String(p.picture).match(/<circle /g) || []).length;
    H.ok(n >= 11 && n <= 20, 'qk_teen: a teen number in the frames');
    return { answer: [String(n - 10), String(n)], score: [n < 14 ? 0 : n < 17 ? 1 : n < 20 ? 2 : 3] };
  },
  qk_tens(p, H) {
    const m = /^(\d) tens?\. Write the number\.$/.exec(p.prompt);
    if (m) { H.ok(p.frame === '[]', 'qk_tens num: one box'); return { answer: [String(10 * m[1])], score: [+m[1]] }; }
    const l = /^(\d+) is \[\] tens\.\n(\d+) is \[\] ones\.$/.exec(p.frame);
    H.ok(!!l && l[1] === l[2] && +l[1] % 10 === 0 && p.prompt === 'Complete the sentences.', 'qk_tens: N is [] tens. N is [] ones.');
    const n = +l[1];
    return { answer: [String(n / 10), String(n)], score: [n / 10] };
  }
};

// each type's demo entries (real lesson problems, drawn by R.build) solve to their own answer
function extra(H, R) {
  for (const t of Object.keys(solve)) {
    const demo = R.TYPES[t].demo || [];
    H.ok(demo.length >= 1, t + ': has demo entries from real lesson problems');
    for (const d of demo) {
      const p = R.build(t, d.params, d.values), s = solve[t](p, H);
      H.ok(JSON.stringify(s.answer) === JSON.stringify((p.choices && p.choices.boxes ? p.answer.slice(p.answer.indexOf('; ') + 2) : p.answer).split(', ')) && !!d.src, t + ' demo ' + d.label + ': answer is correct, names its lesson');
    }
  }
}

module.exports = {
  solve, extra,
  PARAMS: {
    qk_digit: [{ form: 'worth', grades: 'G2 G3 G4 G5' }, { form: 'digit', grades: 'G2 G3 G4 G5' }, { form: 'has' }, { form: 'has', q: 'write', grades: 'G1 G2' }, { form: 'has2', grades: 'G2 G3' },
      { form: 'worth', tier: 10, grades: 'G4 G5' }, { form: 'digit', tier: 3, grades: 'G3' }, { form: 'has2', tier: 2, grades: 'G2' }, { form: 'has', q: 'write', tier: 1, grades: 'G1' }],
    qk_units2: [{ form: 'eq', u: 10 }, { form: 'there', u: 10 }, { form: 'there', u: 100, grades: 'G4 G5' }, { form: 'there', u: 10, tier: 1, grades: 'G4' }, { form: 'there', u: 100, tier: 2, grades: 'G4' }],
    qk_steps: [{ form: 'delta', d: 50, grades: 'G2 G3' }, { form: 'delta', d: 50, lines: 2, grades: 'G2' }, { form: 'ba', grades: 'K G1' }, { form: 'ba', q: 'write', grades: 'K G1' },
      { form: 'ba', tier: 2, grades: 'K' }, { form: 'ba', q: 'write', tier: 1, grades: 'K' }],
    qk_count: [{ step: 10, q: 'tens', grades: 'K G1 G2' }, { step: 10, given: 4, blanks: 1, q: 'none', grades: 'G1' }, { step: 100, q: 'up', sep: ' · ', given: 2, grades: 'G2 G3 G4 G5' },
      { step: 100000, given: 2, blanks: 1, grades: 'G4 G5' }, { step: 10000, given: 2, blanks: 1, sep: ' · ', grades: 'G4 G5' }, { form: 'both', step: 10, grades: 'G1 G2' },
      { step: 100000, given: 2, blanks: 1, tier: 1, grades: 'G4' }, { step: 100, q: 'up', sep: ' · ', given: 2, tier: 2, grades: 'G4' },
      { step: 10000, given: 2, blanks: 1, sep: ' · ', tier: 1, grades: 'G5' }, { form: 'both', step: 10, tier: 1, grades: 'G1' }],
    qk_track: [{ dir: 'on', q: 'name' }, { dir: 'back', q: 'name' }, { dir: 'back', q: 'from' }, { dir: 'back', q: 'track' },
      { dir: 'on', q: 'name', lo: 50, tier: 1, grades: 'K' }, { dir: 'back', q: 'name', lo: 50, tier: 2, grades: 'K' }, { dir: 'back', q: 'from', lo: 50, tier: 2, grades: 'K' }, { dir: 'back', q: 'track', lo: 50, tier: 2, grades: 'K' }],
    qk_between: [{ q: 'riddle' }, { q: 'name' }, { q: 'cubes', grades: 'K' }, { q: 'riddle', tier: 3, grades: 'G1' }, { q: 'name', tier: 3, grades: 'K' }, { q: 'cubes', tier: 1, grades: 'K' }],
    qk_times10: [{ form: 'times' }, { form: 'ratio' }, { form: 'times', tier: 3, grades: 'G4' }, { form: 'times', tier: 1, grades: 'G4' }, { form: 'times', tier: 2, grades: 'G4' }, { form: 'ratio', tier: 1, grades: 'G4' }, { form: 'ratio', tier: 2, grades: 'G4' }],
    qk_change: [{ delta: 1, dir: 'more', grades: 'K G1 G2' }, { delta: 100, dir: 'more', order: 'up', grades: 'G2 G3' }, { delta: 1, dir: 'less', q: 'complete', order: 'up', grades: 'G2' }, { delta: 100, dir: 'less', q: 'find', grades: 'G3 G4 G5' }, { delta: 1000, dir: 'more', q: 'find', grades: 'G4 G5' },
      { delta: 1, dir: 'more', q: 'what', order: 'down', tier: 1, grades: 'K' }, { delta: 1, dir: 'less', q: 'complete', order: 'up', tier: 3, grades: 'G2' }, { delta: 100, dir: 'less', q: 'find', tier: 3, grades: 'G4' }, { delta: 100, dir: 'more', q: 'what', order: 'up', tier: 1, grades: 'G2' }],
    qk_jumps: [{ tier: 1 }, { tier: 2 }, { tier: 3 }, { tier: 2, grades: 'G1' }],
    qk_teen: [{ tier: 1 }, { tier: 2 }, { tier: 1, grades: 'G1' }],
    qk_tens: [{ form: 'both' }, { form: 'num' }, { form: 'both', tier: 1, grades: 'K' }, { form: 'num', tier: 1, grades: 'K' }]
  }
};
