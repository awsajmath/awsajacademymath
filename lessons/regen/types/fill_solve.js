// Independent solvers for lessons/regen/types/fill.js (fl_* types), run by lessons/regen/regen_test.js.
// Each works the answer out from the prompt, the story, the frame and the picture only (never p.values or p.meta's
// numbers). An open answer (fl_digit with several right digits, fl_open): the solver works out every right answer, then
// checks that the key's example (the box) is one of them and that the key note lists them all.
'use strict';
const num = (s) => Number(String(s).replace(/,/g, ''));
const fmt = (n) => Number(n).toLocaleString('en-US');
function orList(a) { a = a.map(String); return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' or ' + a[a.length - 1]; }
function andList(a) { a = a.map(String); return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
function range(a, b) { const o = []; for (let i = a; i <= b; i++) o.push(i); return o; }
// the cells of a row: <g data-cell="i"><rect/>(<text>v</text>)?</g>; null for an empty one
function cells(pic, re) { return [...String(pic).matchAll(re)].map((m) => ({ id: m[1], v: m[2] == null ? null : num(m[2]) })); }
function slots(pic) { return [...String(pic).matchAll(/data-slot="(\d+)"/g)].map((m) => +m[1]); }
const band = (m) => (m <= 10 ? 0 : m <= 20 ? 1 : m <= 50 ? 2 : m < 100 ? 3 : m === 100 ? 4 : 5);
// the key of an open answer: every part of the answer is in its set (2 different ones for "Write 2 numbers"), the note says "For example"
function openKey(p, H, sets, what, twoOf) {
  const parts = p.answer.split(', ').map(Number);
  H.ok(parts.length === (twoOf ? 2 : sets.length), what + ': one example a box');
  parts.forEach((x, i) => H.ok((twoOf ? sets[0] : sets[i]).indexOf(x) >= 0, what + ': the example is a right answer'));
  if (twoOf) H.ok(parts[0] !== parts[1], what + ': 2 different numbers');
  H.ok(/^For example /.test(p.meta.keyNote || ''), what + ': the key note says it is an example');
  return parts.map(String);
}

const solve = {
  fl_track(p, H) {
    const c = cells(p.picture, /<g data-cell="(\d+)"><rect[^>]*\/>(?:<text[^>]*>([^<]*)<\/text>)?<\/g>/g), sl = slots(p.picture);
    const given = c.map((x, i) => [i, x.v]).filter((x) => x[1] != null), empty = c.map((x, i) => i).filter((i) => c[i].v == null);
    H.ok(c.length >= 4 && given.length >= 2 && empty.length >= 1 && sl.length === empty.length, 'fl_track: a track with numbers and an answer slot in each empty cell');
    const d = (given[1][1] - given[0][1]) / (given[1][0] - given[0][0]);
    H.ok([1, -1, 10, -10].indexOf(d) >= 0 && given.every((g) => g[1] === given[0][1] + (g[0] - given[0][0]) * d), 'fl_track: the numbers go up or down by 1 or 10');
    const val = (i) => given[0][1] + (i - given[0][0]) * d, vals = c.map((x, i) => val(i));
    const want = { '1 less each time. Write the numbers.': -1, 'Count in tens. Complete the track.': 10, 'This track counts backwards. Complete it.': -1, 'Fill in the track.': 1 }[p.prompt];
    let m;
    if (want != null) H.ok(d === want, 'fl_track: the question fits the track');
    else if ((m = /^1\. Complete the number track\. 2\. Say: \u201cThe number (after|before) (\d+) is ___\.\u201d$/.exec(p.prompt))) {
      const i = vals.indexOf(+m[2]);
      H.ok(Math.abs(d) === 1 && i >= 0 && c[i].v != null, 'fl_track: the Say number is on the track');
    } else H.ok(false, 'fl_track: a known question');
    H.ok(vals.every((x) => x >= 0), 'fl_track: whole numbers');
    const max = Math.max(...vals), off = Math.abs(d) === 10 && vals[0] % 10 !== 0;
    return { answer: empty.map((i) => fmt(vals[i])), score: Math.abs(d) === 10 ? [off ? 1 : 0, max > 50 ? 1 : 0, max > 100 ? 1 : 0] : [band(max)] };
  },
  fl_stairs(p, H) {
    const m = /^Count the (cubes|counters)\. Write the numbers\.$/.exec(p.prompt);
    H.ok(!!m, 'fl_stairs: the question');
    const groups = m[1] === 'cubes' ? [...p.picture.matchAll(/<g data-part="tower">(.*?)<\/g>/g)].map((g) => (g[1].match(/data-cube/g) || []).length)
      : [...p.picture.matchAll(/<g data-part="frame">(.*?)<\/g>/g)].map((g) => (g[1].match(/<circle /g) || []).length);
    H.ok(groups.length >= 3 && groups.every((n, i) => i === 0 || n === groups[i - 1] - 1) && groups[groups.length - 1] >= 1, 'fl_stairs: each one is 1 less, down to 1 or more');
    const f = p.frame.split(', ');
    H.ok(f.length === groups.length && f.every((x, i) => x === '[]' || +x === groups[i]) && f.indexOf('[]') >= 0, 'fl_stairs: the frame gives the first numbers, then boxes');
    return { answer: f.map((x, i) => (x === '[]' ? String(groups[i]) : null)).filter((x) => x != null), score: [groups[0] <= 5 ? 0 : groups[0] <= 8 ? 1 : 2] };
  },
  fl_table(p, H) {
    const heads = [...p.picture.matchAll(/<g data-head="(\d)"><rect[^>]*\/><text[^>]*>([^<]*)<\/text><\/g>/g)].map((m) => m[2]);
    H.ok(heads.join('|') === '1 less|Number|1 more', 'fl_table: the columns 1 less, Number, 1 more');
    const c = cells(p.picture, /<g data-cell="(\d+,\d)"><rect[^>]*\/>(?:<text[^>]*>([^<]*)<\/text>)?<\/g>/g), rows = {};
    c.forEach((x) => { const [r, k] = x.id.split(',').map(Number); (rows[r] = rows[r] || [])[k] = x.v; });
    const ans = [], mids = [];
    Object.keys(rows).sort().forEach((r) => {
      const [a, n, b] = rows[r];
      H.ok(n != null && (a == null || a === n - 1) && (b == null || b === n + 1), 'fl_table: each row is 1 less, the number, 1 more');
      mids.push(n);
      if (a == null) ans.push(fmt(n - 1));
      if (b == null) ans.push(fmt(n + 1));
    });
    H.ok(ans.length === slots(p.picture).length && ans.length >= 1, 'fl_table: an answer slot in each empty cell');
    H.ok(p.prompt === (rows[0][2] == null ? 'Fill in the table.' : 'Complete the table.'), 'fl_table: the question');
    const mx = Math.max(...mids);
    return { answer: ans, score: [mx <= 6 ? 0 : mx <= 9 ? 1 : mx <= 19 ? 2 : mx <= 49 ? 3 : 4] };
  },
  fl_chart(p, H) {
    const m = /^Write ([\d,]+) in the chart\.$/.exec(p.prompt);
    H.ok(!!m, 'fl_chart: the question');
    const n = num(m[1]), s = String(n), D = s.length;
    const cols = [...p.picture.matchAll(/<g data-col="(\d)"><rect[^>]*\/><text[^>]*>([^<]*)<\/text><\/g>/g)].map((x) => ({ k: +x[1], lab: x[2] }));
    const SHORT = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M'], WORDS = ['Ones', 'Tens', 'Hundreds', 'Thousands', 'Ten thousands', 'Hundred thousands', 'Millions'], IN = ['O', 'T', 'H'];
    const groups = [...p.picture.matchAll(/<g data-group="(\w+)">/g)].map((x) => x[1]);
    H.ok(cols.length === D && cols.every((c, i) => c.k === D - 1 - i), 'fl_chart: one column for each digit, biggest place first');
    H.ok(cols.every((c) => c.lab === SHORT[c.k]) || cols.every((c) => c.lab === WORDS[c.k]) || (groups.length === Math.ceil(D / 3) && cols.every((c) => c.lab === IN[c.k % 3])), 'fl_chart: each column names its place');
    H.ok(slots(p.picture).length === D, 'fl_chart: one box in each column');
    return { answer: s.split(''), score: [D, s.split('').filter((x) => x === '0').length] };
  },
  fl_square(p, H) {
    const c = cells(p.picture, /<g data-cell="(\d+,\d)"><rect[^>]*\/>(?:<text[^>]*>([^<]*)<\/text>)?<\/g>/g).map((x) => { const [r, k] = x.id.split(',').map(Number); return { r, k, v: x.v }; });
    const g = c.find((x) => x.v != null), val = (x) => g.v + (x.r - g.r) * 10 + (x.k - g.k);
    H.ok(!!g && c.every((x) => x.v == null || x.v === val(x)), 'fl_square: 1 more across, 10 more down');
    const first = val({ r: 0, k: 0 }), R = Math.max(...c.map((x) => x.r)) + 1;
    H.ok((first - 1) % 10 <= 5 && Math.max(...c.map((x) => x.k)) === 4, 'fl_square: 5 columns in one row of the square');
    const empty = c.filter((x) => x.v == null);
    H.ok(empty.length === slots(p.picture).length && empty.length >= 1, 'fl_square: an answer slot in each empty cell');
    H.ok(p.prompt === 'Complete the hundred square.' || p.prompt === 'Fill in the 120 chart.', 'fl_square: the question');
    const max = first + (R - 1) * 10 + 4;
    return { answer: empty.map((x) => fmt(val(x))), score: [max > 100 ? (first > 100 ? 1 : 2) : 0, max > 50 ? 1 : 0, max === 100 ? 1 : 0] };
  },
  fl_digit(p, H) {
    let m;
    if (p.prompt === 'The numbers are in ascending order. Write the missing digit.') {
      m = /^([\d,]+), ([\d]*)\[\]([\d]*), ([\d,]+)$/.exec(p.frame);
      H.ok(!!m, 'fl_digit order: 3 numbers, a box in the middle one');
      const a = num(m[1]), c = num(m[4]), ok = range(m[2] ? 0 : 1, 9).filter((d) => { const b = num(m[2] + d + m[3]); return a < b && b < c; });
      H.ok(ok.length === 1, 'fl_digit order: exactly one digit fits');
      return { answer: [String(ok[0])], score: [String(c).length, m[3].length] };
    }
    H.ok(p.prompt === 'Write a digit to make it true.', 'fl_digit: the question');
    let D = 0;
    const lines = p.frame.split('\n'), sets = lines.map((l) => {
      const q = /^([\d,[\]]+) ([<>]) ([\d,[\]]+)$/.exec(l);
      D = Math.max(D, q ? q[1].replace('[]', '0').replace(/,/g, '').length : 0);
      H.ok(!!q && (q[1] + q[3]).split('[]').length === 2, 'fl_digit: one box in a number sentence');
      const lead = /^\[\]/.test(q[1].indexOf('[]') >= 0 ? q[1] : q[3]);
      return range(lead ? 1 : 0, 9).filter((d) => { const a = num(q[1].replace('[]', d)), b = num(q[3].replace('[]', d)); return q[2] === '>' ? a > b : a < b; });
    });
    H.ok(sets.every((s) => s.length >= 1 && s.length <= 8), 'fl_digit: some digits work, not all');
    if (sets.every((s) => s.length === 1)) { H.ok(!p.meta.keyNote, 'fl_digit: one right digit, no example note'); return { answer: sets.map((s) => String(s[0])), score: [D] }; }
    H.ok(lines.length === 1, 'fl_digit: an open answer has one line');
    const ans = openKey(p, H, sets, 'fl_digit');
    H.ok(p.meta.keyNote.indexOf(orList(sets[0]) + '.') > 0, 'fl_digit: the key note lists every right digit');
    return { answer: ans, score: [D] };
  },
  fl_open(p, H) {
    let m, sets, two = false, top;
    if ((m = /^Write (2 numbers|a number) between (\d+) and (\d+)\.$/.exec(p.prompt))) {
      two = m[1] === '2 numbers';
      H.ok(p.frame === (two ? '[] and []' : '[]'), 'fl_open: the boxes');
      sets = [range(+m[2] + 1, +m[3] - 1)]; top = +m[3];
      H.ok(p.meta.keyNote.indexOf('Any ' + (two ? '2' : '1') + ' of ' + andList(sets[0]) + ' ') > 0, 'fl_open: the key note lists every right number');
    } else if ((m = /^\w+ writes numbers from greatest to smallest\. What could the missing number be\?$/.exec(p.prompt))) {
      const cards = [...p.picture.matchAll(/<g data-card="\d"><rect[^>]*\/><text[^>]*>([^<]*)<\/text><\/g>/g)].map((x) => x[1]);
      H.ok(cards.length === 3 && cards[1] === '?' && num(cards[0]) - num(cards[2]) >= 3 && p.frame === '[]', 'fl_open cards: greatest, ?, smallest');
      sets = [range(num(cards[2]) + 1, num(cards[0]) - 1)]; top = num(cards[0]);
      H.ok(p.meta.keyNote.indexOf(orList(sets[0])) > 0, 'fl_open: the key note lists every right number');
    } else if ((m = /^Write a number\. Make (\d+) > ___ true\.$/.exec(p.prompt))) {
      H.ok(p.frame === m[1] + ' > []', 'fl_open make: the sentence');
      sets = [range(0, +m[1] - 1)]; top = +m[1];
      H.ok(p.meta.keyNote.indexOf(orList(sets[0].slice().reverse())) > 0, 'fl_open: the key note lists every right number');
    } else {
      H.ok(p.prompt === 'Write a number that makes each one true.', 'fl_open: a known question');
      m = /^(\d+) is greater than \[\]\.\n\[\] is less than (\d+)\.$/.exec(p.frame);
      H.ok(!!m, 'fl_open gt: the 2 sentences');
      sets = [range(0, +m[1] - 1), range(0, +m[2] - 1)]; top = Math.max(+m[1], +m[2]);
      H.ok(p.meta.keyNote.indexOf('less than ' + m[1] + ' is right in the first box') > 0 && p.meta.keyNote.indexOf('less than ' + m[2] + ' is right in the second box') > 0, 'fl_open: the key note says what is right in each box');
    }
    return { answer: openKey(p, H, sets, 'fl_open', two), score: [top] };
  },
  fl_next(p, H) {
    H.ok(p.prompt === 'Circle the next number.', 'fl_next: the question');
    const m = /^([\d, ]+), (\.\.\.|\?)$/.exec(p.frame);
    H.ok(!!m, 'fl_next: the numbers, then ... or ?');
    const seq = m[1].split(', ').map(Number), d = seq[1] - seq[0];
    H.ok(seq.length >= 2 && (d === 1 || d === 10) && seq.every((x, i) => i === 0 || x - seq[i - 1] === d), 'fl_next: up by 1 or 10');
    const next = seq[seq.length - 1] + d, items = p.choices.items.map(Number);
    const correct = items.map((x, i) => (x === next ? i : -1)).filter((i) => i >= 0);
    const band3 = next <= 20 ? 0 : next <= 50 ? 1 : 2;
    return { correct, answer: [String(next)], score: d === 10 ? [next <= 30 ? 0 : next <= 60 ? 1 : 2] : [band3, next % 10 === 0 ? 1 : 0] };
  },
  fl_frames(p, H) {
    const m = /^Circle the ten frames? that shows? (10|20)\.$/.exec(p.prompt);
    H.ok(!!m, 'fl_frames: the question');
    const N = +m[1], sets = [...p.picture.matchAll(/<g data-part="([AB])">(.*?)<\/g>/g)].map((g) => ({ name: g[1], n: (g[2].match(/<circle /g) || []).length, boxes: (g[2].match(/<rect /g) || []).length }));
    H.ok(sets.length === 2 && sets.every((x) => x.boxes === N), 'fl_frames: A and B, each ' + N / 10 + ' ten frame(s)');
    const correct = p.choices.items.map((it, i) => (sets.find((x) => x.name === it) || {}).n === N ? i : -1).filter((i) => i >= 0);
    const w = sets.find((x) => x.n !== N);
    return { correct, answer: [p.choices.items[correct[0]]], score: [N, w ? w.n : 0] };
  },
  fl_words(p, H) {
    const lines = p.frame.split('\n'), sep = p.prompt === 'Write the number.' ? ': []' : ' = []';
    H.ok(lines.every((l) => l.endsWith(sep)), 'fl_words: word, then a box');
    const ns = lines.map((l) => H.parseWords(l.slice(0, -sep.length)));
    const okQ = p.prompt === 'Write the number.' || p.prompt === (lines.length > 1 ? 'Write the numbers in numerals.' : 'Write the number in numerals.') ||
      (lines.length === 1 && (p.prompt === 'Read the word. Write the number.' || p.prompt === 'Write ' + lines[0].slice(0, -sep.length) + ' as a numeral.'));
    H.ok(okQ, 'fl_words: the question');
    const mx = Math.max(...ns);
    return { answer: ns.map(String), score: [mx <= 9 ? 0 : mx <= 19 ? 1 : mx <= 99 ? 2 : 3, ns.some((n) => n > 20 && n < 100 && n % 10) ? 1 : 0] };
  },
  fl_parts(p, H) {
    const isPV = (x) => x > 0 && /^[1-9]0*$/.test(String(x));
    let m;
    if ((m = /^Write the numeral for ([\d, +]+)\.$/.exec(p.prompt))) {
      H.ok(p.frame === '[]', 'fl_parts numeral: one box');
      const parts = m[1].split(' + ').map(num), n = parts.reduce((a, b) => a + b, 0);
      H.ok(parts.every(isPV) && new Set(parts.map((x) => String(x).length)).size === parts.length, 'fl_parts: place value parts, one a place');
      const sorted = parts.every((x, i) => i === 0 || x < parts[i - 1]);
      return { answer: [fmt(n)], score: [String(n).length, sorted ? 0 : 1, /0/.test(String(n)) ? 1 : 0] };
    }
    const lines = p.frame.split('\n'), ans = [];
    let sc = [0, 0, 0];
    if (p.prompt === 'Find the whole.') {
      lines.forEach((l) => {
        const q = /^\[\] = ([\d, +]+)$/.exec(l); H.ok(!!q, 'fl_parts whole: [] = parts');
        const parts = q[1].split(' + ').map(num), n = parts.reduce((a, b) => a + b, 0);
        H.ok(parts.every(isPV) && new Set(parts.map((x) => String(x).length)).size === parts.length, 'fl_parts: place value parts, one a place');
        ans.push(fmt(n)); sc = [Math.max(sc[0], String(n).length), Math.max(sc[1], parts.every((x, i) => i === 0 || x < parts[i - 1]) ? 0 : 1), Math.max(sc[2], /0/.test(String(n)) ? 1 : 0)];
      });
      return { answer: ans, score: sc };
    }
    if (p.prompt === 'Complete.') {
      const q = /^([\d,]+) = ([\d, +[\]]+)$/.exec(p.frame); H.ok(!!q && lines.length === 1, 'fl_parts gaps: N = parts');
      const n = num(q[1]), bits = q[2].split(' + '), given = bits.filter((b) => b !== '[]').map(num);
      H.ok(given.every(isPV), 'fl_parts gaps: the parts shown are place values');
      const left = n - given.reduce((a, b) => a + b, 0), s = String(left), miss = [];
      for (let i = 0; i < s.length; i++) if (s[i] !== '0') miss.push(+s[i] * Math.pow(10, s.length - 1 - i));
      H.ok(miss.length === bits.filter((b) => b === '[]').length, 'fl_parts gaps: one place value part for each box');
      // in the sentence the parts go from the biggest place to the smallest
      let k = 0; const all = bits.map((b) => (b === '[]' ? miss[k++] : num(b)));
      H.ok(all.every((x, i) => i === 0 || x < all[i - 1]), 'fl_parts gaps: the places in order');
      return { answer: miss.map(fmt), score: [String(n).length] };
    }
    H.ok(/^Find the missing numbers?\.$/.test(p.prompt), 'fl_parts flex: the question');
    lines.forEach((l) => {
      const q = /^([\d,]+) = (\[\]|[\d,]+) \+ (\[\]|[\d,]+)$/.exec(l); H.ok(!!q && (q[2] === '[]') !== (q[3] === '[]'), 'fl_parts flex: N = a + b, one box');
      const n = num(q[1]), known = num(q[2] === '[]' ? q[3] : q[2]), a = n - known;
      H.ok(a > 0, 'fl_parts flex: a part left');
      const tens = q[2] === '[]' ? a : known;
      H.ok(tens % 10 === 0 && !isPV(n - tens) && tens !== Math.floor(n / 10) * 10, 'fl_parts flex: a ten moved (not the usual parts)');
      const moved = (n - n % 10 - tens) / 10;
      H.ok(moved >= 1 && moved <= 3, 'fl_parts flex: 1 to 3 tens moved');
      ans.push(fmt(a)); sc = [String(n).length, Math.max(sc[1], moved)];
    });
    return { answer: ans, score: [sc[0], sc[1] > 1 ? 1 : 0] };
  }
};

// each type's demo entries (real lesson problems, drawn by R.build) solve to their own answer
function extra(H, R) {
  for (const t of Object.keys(solve)) {
    const demo = R.TYPES[t].demo || [];
    H.ok(demo.length >= 1, t + ': has demo entries from real lesson problems');
    for (const d of demo) {
      const p = R.build(t, d.params, d.values), s = solve[t](p, H);
      H.ok(JSON.stringify(s.answer) === JSON.stringify(p.answer.split(', ')) && !!d.src, t + ' demo ' + d.label + ': answer is correct, names its lesson');
    }
  }
}

module.exports = {
  solve, extra,
  PARAMS: {
    fl_track: [{ step: 1, dir: 'back', pat: 'GG_G__', q: 'less', tier: 1 }, { step: 1, dir: 'on', pat: 'GG__G', q: 'fill', tier: 2 }, { step: 1, dir: 'back', pat: '___GG___', q: 'back', tier: 2, grades: 'K' },
      { step: 1, dir: 'on', pat: 'GG_____', q: 'say', sayw: 'after', tier: 3, grades: 'K' }, { step: 1, dir: 'on', pat: '__GG___', q: 'say', sayw: 'before', tier: 3, grades: 'K' },
      { step: 10, dir: 'on', pat: 'G_G_G', q: 'tens', tier: 1, grades: 'G1' }],
    fl_stairs: [{ obj: 'cubes', len: 4, given: 2, tier: 1 }, { obj: 'cubes', len: 5, given: 3, tier: 1 }, { obj: 'counters', len: 3, given: 0, tier: 1 }],
    fl_table: [{ rows: 1, blank: 'less', tier: 1 }, { rows: 2, blank: 'less', tier: 1 }, { rows: 1, blank: 'both', tier: 3, grades: 'K' }],
    fl_chart: [{ head: 'words', tier: 1, grades: 'G1 G2 G3' }, { head: 'short', tier: 5, grades: 'G4' }, { head: 'groups', tier: 4, grades: 'G5' }, { head: 'short', tier: 2, grades: 'G3' }],
    fl_square: [{ q: 'hundred', rows: 3, tier: 1, grades: 'K' }, { q: '120', rows: 2, tier: 1, grades: 'G1' },],
    fl_digit: [{ form: 'cmp', tier: 1, grades: 'G3' }, { form: 'cmp', tier: 1, grades: 'G4' }, { form: 'cmp', tier: 2, grades: 'G5' }, { form: 'cmp', uniq: 1, lines: 2, tier: 2, grades: 'G4 G5' }, { form: 'order', tier: 1, grades: 'G2' }],
    fl_next: [{ step: 1, given: 2, tier: 1 }, { step: 1, given: 3, form: 'q', wrong: 'skip', tier: 1 }, { step: 10, given: 3, form: 'q', tier: 1 }],
    fl_frames: [{ tier: 1 }, { tier: 2 }],
    fl_words: [{ form: 'eq', lines: 2, tier: 1, grades: 'G1' }, { form: 'as', tier: 3, grades: 'G1' }, { form: 'colon', lines: 3, tier: 3, grades: 'G1' }, { form: 'read', tier: 1, grades: 'G1' }, { form: 'eq', lines: 2, tier: 2, grades: 'K' }],
    fl_parts: [{ form: 'gaps', gaps: 2, tier: 1, grades: 'G4 G5' }, { form: 'whole', lines: 2, tier: 2, grades: 'G2 G3' }, { form: 'numeral', tier: 2, grades: 'G2 G3' }, { form: 'flex', lines: 2, tier: 1, grades: 'G3 G4' }, { form: 'flex', lines: 1, tier: 1, grades: 'G2 G3' }],
    fl_open: [{ form: 'two', tier: 1 }, { form: 'one', tier: 2 }, { form: 'gt', tier: 1 }, { form: 'make', tier: 1 }, { form: 'cards', tier: 1 }]
  }
};
