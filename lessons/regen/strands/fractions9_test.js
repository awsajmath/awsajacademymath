// Solvers for the Fractions round 9 types (r5, 18 Dec late): fractions_partwhole, fractions_morewhole, fractions_exprows,
// fractions_bounds, fractions_measorder (lessons/regen/strands/fractions.js, section ROUND 9). Run by the shared runner:
//   node lessons/regen/strands_test.js 60 fractions
// They read only the prompt, the frame, the story and the picture (its labels, its shaded and crossed parts).
'use strict';

const PL = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, eighth: 8, eighths: 8 };
const PLW = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['quarter', 'quarters'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 8: ['eighth', 'eighths'] };
const words = (k, d) => k + ' ' + PLW[d][k === 1 ? 0 : 1];
const labels = (svg) => [...String(svg).matchAll(/<text[^>]*>(.*?)<\/text>/g)].map((m) => m[1].replace(/<[^>]+>/g, '').trim());
const fmt = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
// a decimal as an exact count of thousandths (strings in, strings out)
const th = (s) => { const [a, b = ''] = String(s).replace(/,/g, '').split('.'); return BigInt(a + (b + '000').slice(0, 3)); };
function thStr(u) {
  const neg = u < 0n; if (neg) u = -u;
  let w = (u / 1000n).toString(), f = (u % 1000n).toString().padStart(3, '0').replace(/0+$/, '');
  return (neg ? '-' : '') + fmt(w) + (f ? '.' + f : '');
}

const solve = {
  fractions_intervals(p, H) {
    let dm;
    // round 10 (r6): draw the marks at the dots (and mark point A); the key draws them in red
    if ((dm = /^(?:Draw marks to split the line into (\d+) equal intervals\.(?: Use the dots\.)?|1\. Split the line into (\d+) equal intervals\. 2\. Mark (\d+)\/(\d+) as point A\.)$/.exec(p.prompt))) {
      const d = +(dm[1] || dm[2]), svg = String(p.picture), key = String(p.meta.keyPicture), xs = (s) => [...s.matchAll(/<circle data-dot="1" cx="([\d.]+)"/g)].map((m) => +m[1]);
      const dots = xs(svg), ends = [...svg.matchAll(/<line data-t="1" x1="([\d.]+)"/g)].map((m) => +m[1]);
      H.ok(ends.length === 2 && labels(svg).join(' ') === '0 1' && dots.length === d - 1 && dots.every((x, i) => Math.abs(x - (ends[0] + (ends[1] - ends[0]) * (i + 1) / d)) < 0.02), 'fractions_intervals: draw: a line from 0 to 1 with a dot where each mark goes');
      const km = [...key.matchAll(/<line data-k="1" x1="([\d.]+)"/g)].map((m) => +m[1]);
      H.ok(km.length === d - 1 && km.every((x, i) => Math.abs(x - dots[i]) < 0.02) && !/data-k=/.test(svg), 'fractions_intervals: draw: the key has a red mark at each dot');
      let txt = d === 2 ? '1 mark, at the dot' : (d - 1) + ' marks, one at each dot';
      if (dm[2]) {
        const k = +dm[3], A = /<g data-part="pointA"><circle cx="([\d.]+)"/.exec(key);
        H.ok(+dm[4] === d && k > 0 && k < d && !!A && Math.abs(+A[1] - (ends[0] + (ends[1] - ends[0]) * k / d)) < 0.02, 'fractions_intervals: drawmark: A sits at ' + k + '/' + d);
        txt += '. A at ' + k + '/' + d;
      }
      return { answer: [], key: txt, score: [d <= 4 ? 0 : d <= 7 ? 1 : d <= 10 ? 2 : 3] };
    }
    const svg = String(p.picture), ticks = (svg.match(/data-t="1"/g) || []).length, d = ticks - 1, score = [d <= 4 ? 0 : d <= 7 ? 1 : d <= 10 ? 2 : 3];
    if (!svg) {
      const rows = [...(p.prompt + '\n' + p.frame).matchAll(/(\d+) equal intervals/g)].map((m) => +m[1]);
      H.ok(rows.length >= 1 && /How many marks do you draw between 0 and 1\?$/.test(p.prompt), 'fractions_intervals: need wording');
      const ds = rows.length > 1 ? rows : rows;
      return { answer: ds.map((x) => String(x - 1)), score: [Math.max(...ds) <= 4 ? 0 : Math.max(...ds) <= 7 ? 1 : Math.max(...ds) <= 10 ? 2 : 3] };
    }
    H.ok(d >= 2 && labels(svg).join(' ') === '0 1', 'fractions_intervals: a line from 0 to 1 with ' + d + ' intervals');
    if (/^How many equal intervals from 0 to 1\?/.test(p.prompt)) return { answer: [String(d), String(d)], score };
    if (/^How many equal intervals\?$/.test(p.prompt)) return { answer: [String(d)], score };
    if (/^(What fraction is each interval\?|Write the fraction over each interval\.)$/.test(p.prompt)) return { answer: ['1', String(d)], score };
    if (/^Count the marks between 0 and 1\./.test(p.prompt)) return { answer: [String(d - 1), String(d)], score };
    const m = /^\S+ says the point is at (\d+)\/(\d+)\.$/.exec(p.story);
    H.ok(!!m, 'fractions_intervals: claim wording');
    const cx = +/<g data-part="dot"><circle cx="([\d.]+)"/.exec(svg)[1], k = Math.round((cx - 40) / 520 * d);
    H.ok(Math.abs(40 + 520 * k / d - cx) < 0.5 && k > 0 && k < d, 'fractions_intervals: the point sits on a mark');
    const yes = +m[1] * d === k * +m[2];
    H.ok(yes || (+m[1] === k && +m[2] === d + 1), 'fractions_intervals: a wrong claim counts the marks');
    return { answer: [yes ? 'Yes' : 'No'], right: yes ? 0 : 1, score };
  },
  fractions_circled(p, H) {
    const svg = String(p.picture), n = (svg.match(/data-part="thing\d+"/g) || []).length, rings = (svg.match(/data-part="ring"/g) || []).length;
    H.ok(rings === 1 && n >= 2, 'fractions_circled: one ring');
    const per = [...Array(n).keys()].map((i) => (H.part(svg, 'thing' + i).match(/data-c="1"/g) || []).length);
    H.ok(per.every((x) => x === per[0]), 'fractions_circled: equal parts (or equal groups)');
    H.ok(/groups/.test(p.frame) === (per[0] > 1), 'fractions_circled: groups when each plate has more than 1');
    return { answer: [String(n), String(n)], score: [n <= 4 ? 0 : n <= 7 ? 1 : 2] };
  },
  fractions_partwhole(p, H) {
    const W = labels(H.part(p.picture, 'whole'))[0], A = labels(H.part(p.picture, 'part1'))[0], B = labels(H.part(p.picture, 'part2'))[0];
    H.ok(+A + +B === +W && +A !== +B, 'fractions_partwhole: the 2 parts make the whole');
    const score = [+W <= 5 ? 0 : +W <= 10 ? 1 : +W <= 20 ? 2 : 3];
    if (/Which number is the whole\?$/.test(p.prompt)) return { answer: [W], score };
    if (/Complete\.$/.test(p.prompt)) { H.ok(p.frame === 'The whole is []. The parts are [] and [].', 'fractions_partwhole: both frame'); return { answer: [W, A, B], score }; }
    if (/Circle the (whole|greater part)\.$/.test(p.prompt)) {
      const want = /whole/.test(p.prompt) ? W : String(Math.max(+A, +B));
      H.ok(p.choices.items.slice().sort().join() === [W, A, B].sort().join(), 'fractions_partwhole: the choices are the 3 numbers');
      return { answer: [want], right: p.choices.items.indexOf(want), score };
    }
    const m = /^(\S+) says (\d+) is the whole\.$/.exec(p.story);
    H.ok(!!m && /^Is \S+ right\? Circle Yes or No\.$/.test(p.prompt), 'fractions_partwhole: claim wording');
    const yes = m[2] === W;
    H.ok(yes || m[2] === A || m[2] === B, 'fractions_partwhole: the claim names a number in the model');
    return { answer: [yes ? 'Yes' : 'No'], right: yes ? 0 : 1, score };
  },
  fractions_morewhole(p, H) {
    const svg = p.picture, rects = [...svg.matchAll(/<rect [^>]*fill="([^"]+)"/g)].map((x) => x[1]), paths = [...svg.matchAll(/<path [^>]*fill="([^"]+)"/g)].map((x) => x[1]);
    const cells = paths.length ? paths : rects, d = cells.length, crossed = (svg.match(/data-x="1"/g) || []).length;
    const k = crossed || cells.filter((f) => f !== '#fff').length;
    H.ok(!crossed || cells.every((f) => f === '#fff'), 'fractions_morewhole: crossed parts are not shaded');
    const text = (p.story + ' ' + p.prompt + ' ' + p.frame);
    const c10 = /^(?:(\d+) (?:(parts?)|(half|halves|quarters?|thirds?)) (?:is|are) shaded\. How much is not shaded\? Circle it\.|How much is shaded\? Circle it\.)$/.exec(p.prompt);
    if (c10) {
      if (c10[1]) H.ok(+c10[1] === k && (!c10[3] || PL[c10[3]] === d), 'fractions_morewhole: the words say how many are shaded');
      const NW = { one: 1, two: 2, three: 3, four: 4, five: 5 }, want = c10[1] ? d - k : k;
      const valOf = (x) => { if (x === 'one whole') return 1; const q = /^(\w+) (\w+)$/.exec(x); return q ? (NW[q[1]] || +q[1]) / PL[q[2]] : NaN; };
      const hit = p.choices.items.map((x, i) => [x, i]).filter(([x]) => Math.abs(valOf(x) - want / d) < 1e-9);
      H.ok(hit.length === 1 && p.choices.items.every((x) => !isNaN(valOf(x))), 'fractions_morewhole: exactly one choice has the value');
      const i = hit.length ? hit[0][1] : 0;
      return { answer: [p.choices.style === 'circle' ? p.choices.items[i] : 'ABCD'[i]], right: i, score: [d === 5 || d === 8 ? 2 : k === 1 ? 0 : 1, d >= 4 ? 1 : 0] };
    }
    const den = [...text.matchAll(/\b(halves|thirds|quarters|fifths|sixths|eighths|half|third|quarter|fifth|sixth|eighth)\b/g)].map((x) => PL[x[1]]);
    H.ok(den.length > 0 && den.every((x) => x === d), 'fractions_morewhole: the words name the parts the picture has (' + d + ')');
    const said = /(\d+) (half|halves|third|thirds|quarter|quarters|fifth|fifths|sixth|sixths|eighth|eighths) (?:is|are) shaded|eats (\d+) |(\d+) \w+ ha(?:s|ve) olives/.exec(text);
    if (said) H.ok(+(said[1] || said[3] || said[4]) === k, 'fractions_morewhole: the words say how many are shaded or eaten');
    const m = d - k, score = [d === 5 || d === 8 ? 2 : k === 1 ? 0 : 1, d >= 4 ? 1 : 0];
    if (p.choices) {
      const want = words(m, d);
      H.ok(p.choices.items.filter((x) => { const q = /^(\d+) (\w+)$/.exec(x); return q && +q[1] * d === m * PL[q[2]]; }).length === 1, 'fractions_morewhole: exactly one choice has the value');
      return { answer: [want], right: p.choices.items.indexOf(want), score };
    }
    if (/^\[\] \w+ and \[\] \w+ make one whole\.$/.test(p.frame)) return { answer: [String(k), String(m)], score };
    return { answer: [String(m)], score };
  },
  fractions_exprows(p, H) {
    const sup = { '¹': 1, '²': 2, '³': 3 }, lines = p.frame.split('\n');
    H.ok(lines.length === 3, 'fractions_exprows: 3 rows');
    let maxdp = 0;
    const ans = lines.map((L) => {
      const m = /^([\d,]+(?:\.\d+)?) ([×÷]) 10([¹²³]) = \[\]$/.exec(L);
      H.ok(!!m, 'fractions_exprows: a row reads x × 10ⁿ = []: ' + L);
      const x = th(m[1]), f = 10n ** BigInt(sup[m[3]]);
      maxdp = Math.max(maxdp, (m[1].split('.')[1] || '').length);
      const res = m[2] === '×' ? x * f : x / f;
      H.ok(m[2] === '×' || x % f === 0n, 'fractions_exprows: at most 3 decimal places');
      return thStr(res);
    });
    if (!/Complete\./.test(p.prompt)) H.ok(false, 'fractions_exprows: prompt');
    const same = new Set(lines.map((L) => L.split(' ')[0])).size === 1;
    const x0 = th(lines[0].split(' ')[0]);
    const big = same ? (lines[0].includes('÷') ? [x0 >= 1000000n ? 0 : x0 % 10000n === 0n ? 1 : x0 >= 100000n ? 2 : 3] : [maxdp === 0 ? (x0 < 10000n ? 0 : 1) : maxdp + 1]) : [maxdp];
    return { answer: ans, score: big };
  },
  fractions_bounds(p, H) {
    const m = /^A number has (1|2) decimal places?\. It rounds to (\d+(?:\.\d)?)\. Find the smallest and the largest number it can be\.$/.exec(p.prompt);
    H.ok(!!m && p.frame === 'smallest: []  largest: []', 'fractions_bounds: wording');
    const dp = +m[1], T = th(m[2]), half = dp === 1 ? 500n : 50n, step = dp === 1 ? 100n : 10n;
    H.ok(dp === 1 ? !m[2].includes('.') : m[2].includes('.'), 'fractions_bounds: rounds to a whole number (1 place) or a tenth (2 places)');
    const pad = (u) => { const s = thStr(u); const [a, b = ''] = s.split('.'); return a + '.' + (b + '00').slice(0, dp); };
    const lo = pad(T - half), hi = pad(T + half - step);
    return { answer: [lo, hi], score: [dp === 1 ? (T < 10000n ? 0 : 1) : m[2].endsWith('.0') ? 3 : 2] };
  },
  fractions_measorder(p, H) {
    const m = /^Order the (masses|heights|distances)\. Start with the (smallest|shortest)\.$/.exec(p.prompt);
    H.ok(!!m, 'fractions_measorder: wording');
    const cards = [0, 1, 2, 3].map((i) => labels(H.part(p.picture, 'card' + i))[0]);
    const unit = cards[0].split(' ')[1];
    H.ok(cards.every((c) => c.split(' ')[1] === unit) && p.frame === '[] ' + unit + ', [] ' + unit + ', [] ' + unit + ', [] ' + unit, 'fractions_measorder: one unit on every card and in the frame');
    const vals = cards.map((c) => c.split(' ')[0]), sorted = vals.slice().sort((a, b) => (th(a) < th(b) ? -1 : th(a) > th(b) ? 1 : 0));
    H.ok(new Set(vals.map((x) => String(th(x)))).size === 4, 'fractions_measorder: 4 different values');
    const dps = vals.map((x) => (x.split('.')[1] || '').length), mx = Math.max(...dps), mixed = new Set(dps).size > 1 ? 1 : 0;
    return { answer: sorted, score: [mx, mixed] };
  }
};

const range = (n) => Array.from({ length: n }, (x, i) => i);
const params = {
  fractions_partwhole: [{}, { model: 'bar' }, { ask: 'circle' }, { ask: 'both', model: 'bar' }, { ask: 'greater', model: 'bar' }, { ask: 'claim', model: 'bar' }]
    .concat(range(4).map((i) => ({ tier: i, model: 'bar', ask: 'greater', grades: ['G1'] })), range(4).map((i) => ({ tier: i, ask: 'claim', grades: ['G1'] }))),
  fractions_morewhole: [{}, { ask: 'and' }, { ask: 'not' }, { ask: 'olives' }, { ask: 'more' }, { ask: 'eat' }, { ask: 'notc' }, { ask: 'howc' }, { ask: 'notc', q: 'parts', words: 1, letters: 1, grades: ['G1'] }, { ask: 'notc', words: 1, letters: 1, tier: 2, grades: ['G1'] }, { ask: 'howc', words: 1, nch: 4, grades: ['G1'] }]
    .concat(range(3).map((i) => ({ tier: i, ask: 'not', grades: ['G2'] })), range(2).map((i) => ({ tier: i, ask: 'eat', grades: ['G2'] }))),
  fractions_exprows: [{}, { op: '÷' }, { form: 'mixed' }, { exp: 1, op: '÷' }]
    .concat(range(4).map((i) => ({ tier: i, grades: ['G5'] })), range(4).map((i) => ({ tier: i, op: '÷', grades: ['G5'] })), range(4).map((i) => ({ tier: i, op: '÷', exp: 1, grades: ['G5'] })), range(3).map((i) => ({ tier: i, form: 'mixed', grades: ['G5'] }))),
  fractions_bounds: [{}].concat(range(4).map((i) => ({ tier: i, grades: ['G4'] }))),
  fractions_intervals: [{}, { ask: 'howmany' }, { ask: 'which' }, { ask: 'over' }, { ask: 'marks' }, { ask: 'need' }, { ask: 'need', rows: 2 }, { ask: 'claim' }]
    .concat(range(4).map((i) => ({ tier: i, ask: 'need', rows: 2, grades: ['G3'] })), range(4).map((i) => ({ tier: i, ask: 'claim', grades: ['G5'] })),
      [{ ask: 'draw' }, { ask: 'draw', dots: 1 }, { ask: 'drawmark' }], range(4).map((i) => ({ tier: i, ask: 'draw', grades: ['G3'] })), range(4).map((i) => ({ tier: i, ask: 'drawmark', grades: ['G3'] }))),
  fractions_circled: [{}].concat(range(3).map((i) => ({ tier: i, grades: ['G1'] }))),
  fractions_measorder: [{}, { unit: 'm', word: 'heights' }, { unit: 'km', word: 'distances', start: 'shortest' }].concat(range(5).map((i) => ({ tier: i, unit: 'kg', grades: ['G4'] })))
};
const pages = [
  [[{ type: 'fractions_partwhole', params: { grade: 'G1' } }, { type: 'fractions_morewhole', params: { grade: 'G2', ask: 'not' } }], { count: 6, level: 'mixed' }],
  [[{ type: 'fractions_exprows', params: { grade: 'G5' } }, { type: 'fractions_bounds', params: { grade: 'G4' } }, { type: 'fractions_measorder', params: { grade: 'G4' } }], { count: 6, level: 'mixed' }]
];

// the model's numbers are the tool the student reads (data-tool="1", as regen.js leaks() takes them out): the answer must
// not be in the words or in any other picture text
const leak = {
  fractions_partwhole(p) {
    const rest = [p.story, p.prompt, p.frame, labels(String(p.picture).replace(/<text[^>]*data-tool="1"[^>]*>[^<]*<\/text>/g, '')).join(' ')].join(' ');
    const toks = rest.match(/\d+/g) || [];
    return String(p.answer).split(', ').some((a) => toks.includes(a));
  }
};

module.exports = { strand: 'fractions9', solve: require('./fractions_test.js').withWords(solve), params, pages, leak };
