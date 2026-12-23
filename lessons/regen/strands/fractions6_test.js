// Solvers for the Fractions round 6 type (r3, 18 Dec): fraction and decimal word problems, fractions_story
// (lessons/regen/strands/fractions.js, section ROUND 6). Run by the shared runner:
//   node lessons/regen/strands_test.js 60 fractions
// The solver reads the story and the question only: it finds the numbers, works out the operation from the story's
// words (adds, uses, cuts off, each, of them, That is ... of), and does the sum with exact fractions.
'use strict';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
const Q = (n, d = 1) => { const g = gcd(n, d) || 1; return d < 0 ? [-n / g, -d / g] : [n / g, d / g]; };
const qadd = (a, b) => Q(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const qsub = (a, b) => Q(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);
const qmul = (a, b) => Q(a[0] * b[0], a[1] * b[1]);
const qdiv = (a, b) => Q(a[0] * b[1], a[1] * b[0]);
const qcmp = (a, b) => a[0] * b[1] - b[0] * a[1];
function num(s) {
  s = String(s).replace(/,/g, '');
  let m = /^(\d+) (\d+)\/(\d+)$/.exec(s); if (m) return Q(+m[1] * +m[3] + +m[2], +m[3]);
  m = /^(\d+)\/(\d+)$/.exec(s); if (m) return Q(+m[1], +m[2]);
  m = /^(\d+)(?:\.(\d+))?$/.exec(s); if (m) return Q(Number(m[1] + (m[2] || '')), 10 ** (m[2] || '').length);
  return null;
}
const parts = (s) => { const m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(s); return { w: +(m[1] || 0), n: +m[2], d: +m[3] }; };
const dpOf = (s) => (String(s).split('.')[1] || '').length;
const fmtInt = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
function fracOut(a) {
  const w = Math.floor(a[0] / a[1]), n = a[0] % a[1];
  if (n === 0) return [fmtInt(w)];
  return w ? [String(w), String(n), String(a[1])] : [String(n), String(a[1])];
}
function decOut(a) {
  let k = 0, u = a[0], d = a[1];
  while ((u * 10 ** k) % d && k < 6) k++;
  const v = Math.round(u * 10 ** k / d), s = String(v).padStart(k + 1, '0');
  return k ? fmtInt(s.slice(0, s.length - k)) + '.' + s.slice(s.length - k) : fmtInt(s);
}
const FR = '(\\d+ \\d+\\/\\d+|\\d+\\/\\d+)';
const D = '(\\d[\\d,]*(?:\\.\\d+)?)';
// the add / subtract / compare rank: same denominators, related, any; with 0, 1 or 2 mixed numbers
const ADDRANK = { same0: 0, same1: 1, same2: 2, related0: 3, related1: 4, any0: 5, related2: 6, any2: 7 };
function relOf(a, b) { return a === b ? 'same' : Math.max(a, b) % Math.min(a, b) === 0 ? 'related' : 'any'; }

function solveStory(p, H) {
  const s = p.story, q = p.prompt, all = s + ' ' + q;
  let m;
  // ---- decimals: times, share, round
  if ((m = new RegExp('runs ' + D + ' km every day for (\\d+) days').exec(s)) || (m = new RegExp('buys (\\d+) bags of dates\\. Each bag has a mass of ' + D + ' kg').exec(s)) ||
      (m = new RegExp('costs QR ' + D + '\\. \\w+ buys (\\d+) bottles').exec(s))) {
    const x = /bags of dates/.test(s) ? m[2] : m[1], n = /bags of dates/.test(s) ? +m[1] : +m[2];
    return { answer: [decOut(qmul(num(x), Q(n)))], score: [dpOf(x) === 1 ? 0 : num(x)[0] < num(x)[1] ? 1 : 2] };
  }
  if ((m = new RegExp('has (\\d+) rods\\. Together they are ' + D + ' m long').exec(s)) || (m = new RegExp('is ' + D + ' m long\\. \\w+ cuts it into (\\d+) equal pieces').exec(s)) ||
      (m = new RegExp('each week for (\\d+) weeks\\. \\w+ saves QR ' + D + ' in all').exec(s))) {
    const rev = /rods|weeks/.test(s), x = rev ? m[2] : m[1], n = rev ? +m[1] : +m[2], a = qdiv(num(x), Q(n)), out = decOut(a);
    return { answer: [out], score: [dpOf(out) === 1 ? 0 : a[0] < a[1] ? 1 : 2] };
  }
  if ((m = new RegExp('It costs QR ' + D + '\\.').exec(s)) && /nearest riyal/.test(q)) {
    const x = num(m[1]), w = Math.floor(x[0] / x[1]), r = qsub(x, Q(w));
    return { answer: [fmtInt(qcmp(r, Q(1, 2)) >= 0 ? w + 1 : w)], score: [/0$/.test(m[1]) ? 0 : 1] };
  }
  if ((m = new RegExp('weighs ' + D + ' kg').exec(s)) && /1 decimal place/.test(q)) {
    const x = num(m[1]), t = qmul(x, Q(10)), w = Math.floor(t[0] / t[1]), r = qsub(t, Q(w));
    return { answer: [decOut(Q(qcmp(r, Q(1, 2)) >= 0 ? w + 1 : w, 10))], score: [2] };
  }
  // ---- fractions: one number and a fraction
  if ((m = new RegExp('has (?:a ribbon )?(\\d+) (?:m long|cups of rice|liters of juice|m of rope)\\. .*?\\b(1\\/\\d+) (?:m|cup|liter)\\b').exec(s)) && /^How many (pieces|bowls|cups) does/.test(q)) {
    const n = +m[1], d = parts(m[2]).d;
    return { answer: [fmtInt(n * d)], score: [n > 6 || d > 6 ? 2 : n > 3 || d > 4 ? 1 : 0] };
  }
  if ((m = new RegExp('has ' + FR + ' of a (?:pizza|cake|bar of chocolate)\\. (?:\\w+ cuts it into )?(\\d+) (?:equal pieces|children share it equally|friends share it equally)').exec(s))) {
    const f = parts(m[1]), k = +m[2];
    return { answer: fracOut(qdiv(num(m[1]), Q(k))), score: [f.n % k === 0 ? 0 : f.n === 1 ? 1 : f.d >= 7 || k >= 5 ? 3 : 2] };
  }
  if ((m = new RegExp('It is ' + FR + ' m long and ' + FR + ' m wide').exec(s)) || (m = new RegExp('A recipe needs ' + FR + ' cups of \\w+\\. \\w+ makes ' + FR + ' of the recipe').exec(s))) {
    const x = parts(m[1]), y = parts(m[2]);
    if (/recipe/.test(s)) return { answer: fracOut(qmul(num(m[1]), num(m[2]))), score: [y.n === 1 && y.d === 2 ? 0 : y.n === 1 ? 1 : 2, x.w ? 1 : 0] };
    return { answer: fracOut(qmul(num(m[1]), num(m[2]))), score: [areaRank(x, y)] };
  }
  if ((m = new RegExp('uses ' + FR + ' cups of rice for 1 pot\\. \\w+ makes (\\d+) pots').exec(s)) || (m = new RegExp('drinks ' + FR + ' L of juice each day\\. \\w+ drinks juice for (\\d+) days').exec(s)) ||
      (m = new RegExp('A ribbon is ' + FR + ' m long\\. \\w+ needs (\\d+) ribbons').exec(s)) || (m = new RegExp('has (\\d+) bottles of juice\\. Each bottle has ' + FR + ' L').exec(s))) {
    const rev = /bottles of juice\. Each/.test(s), f = rev ? m[2] : m[1], n = rev ? +m[1] : +m[2], x = parts(f), a = qmul(num(f), Q(n));
    if (a[0] > a[1]) H.ok(/Write a mixed number\.$/.test(q), 'fractions_story: times asks for a mixed number');
    return { answer: fracOut(a), score: [x.w ? 3 : x.n > 1 ? 2 : n >= 6 ? 1 : 0] };
  }
  if ((m = new RegExp('runs ([\\d,]+) m\\. That is ' + FR + ' of the race').exec(s)) || (m = new RegExp(FR + ' of the ribbon is ([\\d,]+) cm').exec(s)) ||
      (m = new RegExp(FR + ' of them are red\\. \\w+ has ([\\d,]+) red stickers').exec(s)) || (m = new RegExp('reads ([\\d,]+) pages\\. That is ' + FR + ' of the book').exec(s))) {
    const rev = /^(?:\d+ )?\d+\/\d+$/.test(m[1]), f = parts(rev ? m[1] : m[2]), pv = num(rev ? m[2] : m[1]), W = qmul(qdiv(pv, Q(f.n)), Q(f.d));
    H.ok(W[1] === 1, 'fractions_story: whole is a whole number');
    return { answer: [fmtInt(W[0])], score: f.n === 1 ? [0, pv[0] > 10 ? 2 : f.d === 2 ? 0 : 1] : [1, W[0] > 100 ? 1 : 0] };
  }
  if ((m = /(\d+\/\d+) of (?:them|it|the boxes)\b/.exec(s))) {
    const f = parts(m[1]), N = num((/QR ([\d,]+)|([\d,]+) (?:students|ml|date palms|people|boxes)/.exec(s) || []).slice(1).find(Boolean));
    if (/in a class/.test(s)) H.ok(N[0] <= 32, 'fractions_story: a class has 32 students or fewer');
    const part = qmul(N, Q(f.n, f.d)), rest = /left\?$|rest/.test(all);
    H.ok(part[1] === 1, 'fractions_story: the part is a whole number');
    const a = rest ? qsub(N, part) : part, n = N[0];
    return { answer: [fmtInt(a[0])], score: f.n === 1 ? [0, n > 20 ? 1 : 0] : [1, n > 200 ? 2 : n > 60 ? 1 : 0] };
  }
  // ---- two amounts: add, take away, compare (fractions or decimals)
  const vals = [...s.matchAll(/(?:QR )?(\d+ \d+\/\d+|\d+\/\d+|\d[\d,]*\.\d+|\d+)(?= (?:km|m|L|kg)\b|\.| and)/g)].map((x) => x[1]).filter((x) => !/^\d+$/.test(x) || /QR \d+\.| 1 m long|QR 1\./.test(s));
  H.ok(vals.length === 2, 'fractions_story: two amounts in the story (' + vals.join(', ') + ')');
  const [xs, ys] = vals, x = num(xs), y = num(ys);
  const add = /\badds\b|\bThen\b|\band a\b|\band \d/.test(s) || /in all\?|total/.test(q);
  const diff = !add && /farther|taller|more kg|longer/.test(q);
  const a = add ? qadd(x, y) : qsub(x, y);
  H.ok(a[0] > 0, 'fractions_story: the answer is more than 0');
  // the amounts make sense (audit, 22 Dec): nobody drinks 8 L or walks 6 km to school
  if (/drinks .* L of water/.test(s)) H.ok(qcmp(a, Q(5, 2)) <= 0, 'fractions_story: nobody drinks more than 2 1/2 L');
  if (/to school/.test(s)) H.ok(qcmp(x, Q(3)) <= 0 && qcmp(y, Q(3)) <= 0, 'fractions_story: nobody walks more than 3 km to school');
  if (/\//.test(xs + ys)) {
    const px = parts(xs), py = parts(ys), mix = (px.w ? 1 : 0) + (py.w ? 1 : 0);
    return { answer: fracOut(a), score: [ADDRANK[relOf(px.d, py.d) + mix]], kind: add ? 'add' : diff ? 'diff' : 'sub' };
  }
  const dx = dpOf(xs), dy = dpOf(ys);
  if (add) return { answer: [decOut(a)], score: [dx === 1 && dy === 1 ? 0 : dx === 2 && dy === 2 ? 1 : 2] };
  return { answer: [decOut(a)], score: [xs === '1' ? (dy === 2 ? 0 : 1) : dx === 2 ? 2 : 3] };
}
function areaRank(x, y) {
  const mx = (x.w ? 1 : 0) + (y.w ? 1 : 0);
  if (mx === 2) return 4;
  if (mx === 1) return 3;
  const u = (x.n === 1 ? 1 : 0) + (y.n === 1 ? 1 : 0);
  return u === 2 ? 0 : u === 1 ? 1 : 2;
}

const solve = {
  fractions_story(p, H) {
    if (p.choices) {
      const m = new RegExp('^(\\w+) (?:eats|runs|drinks|has) ' + FR + '\\b.*?\\. (\\w+) (?:eats|runs|drinks|has) ' + FR + '\\b').exec(p.story);
      H.ok(!!m, 'fractions_story: who: two names and two amounts');
      const x = num(m[2]), y = num(m[4]), px = parts(m[2]), py = parts(m[4]);
      const big = qcmp(x, y) > 0 ? m[1] : m[3], right = p.choices.items.indexOf(big);
      H.ok(qcmp(x, y) !== 0 && right >= 0 && p.choices.items.length === 2, 'fractions_story: who: one name has more');
      const sc = px.w || py.w ? 4 : px.d === py.d ? 0 : px.n === py.n ? 1 : relOf(px.d, py.d) === 'related' ? 2 : 3;
      return { answer: [big], right, score: [sc] };
    }
    if (/^Find the area of the rectangle\.$/.test(p.prompt)) {
      const len = /data-part="len" data-v="([^"]+)"/.exec(p.picture), wid = /data-part="wid" data-v="([^"]+)"/.exec(p.picture);
      H.ok(!!len && !!wid, 'fractions_story: area: both sides are labeled');
      const t = H.svgTexts(p.picture).join(' ');
      [len[1], wid[1]].forEach((v) => { const f = parts(v); H.ok(t.indexOf(String(f.n)) >= 0 && t.indexOf(String(f.d)) >= 0, 'fractions_story: area: the label shows ' + v); });
      return { answer: fracOut(qmul(num(len[1]), num(wid[1]))), score: [areaRank(parts(len[1]), parts(wid[1]))] };
    }
    return solveStory(p, H);
  }
};

const G = { add: ['G4', 'G5'], sub: ['G4', 'G5'], diff: ['G4', 'G5'], of: ['G4', 'G5'], ofleft: ['G4', 'G5'], whole: ['G1', 'G4', 'G5'], times: ['G4', 'G5'], divunit: ['G5'], fdiv: ['G5'],
  area: ['G5'], recipe: ['G5'], who: ['G4', 'G5'], dadd: ['G3', 'G4', 'G5'], dsub: ['G3', 'G4', 'G5'], dmul: ['G5'], ddiv: ['G5'], dround: ['G3', 'G4'] };
const TN = { add: 8, of: 5, ofleft: 5, whole: 5, times: 4, divunit: 3, fdiv: 4, area: 5, recipe: 4, who: 5, dadd: 3, dsub: 4, dmul: 3, ddiv: 3, dround: 3 };
const params = {
  fractions_story: Object.keys(G).map((k) => ({ kind: k, grades: G[k] }))
    .concat([{ kind: 'area', form: 'pic', grades: ['G5'] }, { kind: 'add', w1: 1, grades: ['G4', 'G5'] }, { kind: 'add', w1: 1, tier: 3, grades: ['G4'] }])
    .concat([].concat(...Object.keys(G).map((k) => Array.from({ length: TN[k] || TN.add }, (x, i) => ({ kind: k, tier: i, grades: [G[k][G[k].length - 1]] })))))
};
const pages = [
  [[{ type: 'fractions_story', params: { grade: 'G4', kind: 'sub' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'fractions_story', params: { grade: 'G5', kind: 'dmul' } }, { type: 'fractions_story', params: { grade: 'G5', kind: 'who' } }], { count: 6, level: 'mixed' }]
];

module.exports = { strand: 'fractions6', solve: require('./fractions_test.js').withWords(solve), params, pages };
