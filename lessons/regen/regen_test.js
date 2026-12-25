// Checker for the Regenerate engine (node lessons/regen/regen_test.js [runs]).
// Every answer is worked out here on its own, from the student-facing text and
// the picture, never from the engine's values.
'use strict';
const R = require('./regen.js');
const RUNS = +(process.argv[2] || 60);
let pass = 0, fail = 0;
const fails = {};
// SINK: when another script (lessons/regen/audit_ladder.js) checks one problem with checkOne(p), the failed checks go here
let SINK = null;
function ok(cond, what) {
  if (SINK) { if (!cond) SINK.push(what); return !!cond; }
  if (cond) { pass++; return true; }
  fail++; fails[what] = (fails[what] || 0) + 1;
  if (fails[what] <= 3) console.log('FAIL', what);
  return false;
}

// ---------------------------------------------------------- independent helpers
const num = (s) => Number(String(s).replace(/,/g, ''));
const digits = (n) => String(Math.floor(Math.abs(n))).length;
const innerZero = (n) => /0/.test(String(n).slice(1));
function fmt(n) { return Number(n).toLocaleString('en-US', { maximumFractionDigits: 6 }); }
function svgTexts(svg) { return [...String(svg).matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map((m) => m[1]); }
function countFill(svg, re) { return (String(svg).match(re) || []).length; }
// base-ten blocks and counters, counted from the drawing
function readBlocks(svg) {
  if (/place value counters/.test(svg)) {
    const cols = [...svg.matchAll(/<text[^>]*>(M|HTh|TTh|Th|H|T|O)<\/text>/g)].map((m) => m[1]);
    const place = { O: 0, T: 1, H: 2, Th: 3, TTh: 4, HTh: 5, M: 6 };
    const colors = ['#e04a3a', '#f2b705', '#3f9b3a', '#2f6fbd', '#8e44ad', '#d35400', '#16a085'];
    let n = 0;
    cols.forEach((c) => { const k = place[c]; n += countFill(svg, new RegExp('<circle[^>]*fill="' + colors[k] + '"', 'g')) * Math.pow(10, k); });
    return n;
  }
  const flats = countFill(svg, /<rect[^>]*fill="#8cc63f"/g), rods = countFill(svg, /<rect[^>]*fill="#f2c300"/g), cubes = countFill(svg, /<rect[^>]*fill="#d62828"/g);
  return flats * 100 + rods * 10 + cubes;
}
// lesson objects (pictures/objects.js): each one is a <g data-obj="kind" transform="translate(x y) scale(k)">body</g>
const OBJ = require('./pictures/objects.js');
function lessonObjs(svg) {
  const out = [], re = /<g data-obj="([a-z]+)" transform="translate\(([-\d.]+) ([-\d.]+)\) scale\(([\d.]+)\)">/g;
  let m;
  while ((m = re.exec(svg))) {
    const o = OBJ[m[1]], start = m.index + m[0].length;
    const body = o ? svg.substr(start, o.body.length) : '';
    const k = +m[4], b = o ? o.box : [0, 0, 0, 0];
    out.push({ kind: m[1], real: !!o && body === o.body && svg.substr(start + o.body.length, 4) === '</g>',
      x: +m[2] + b[0] * k, y: +m[3] + b[1] * k, w: b[2] * k, h: b[3] * k });
  }
  return out;
}
function countObjects(svg) {
  const lo = lessonObjs(svg);
  if (lo.length) return lo.length;
  return countFill(svg, /<circle[^>]*fill="#e04a3a"/g) + countFill(svg, /<rect[^>]*fill="#2f6fbd"/g) +
    countFill(svg, /<polygon[^>]*fill="#f2b705"/g) + countFill(svg, /<circle[^>]*fill="#3f9b3a"/g);
}
const W = { zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, thirteen: 13,
  fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60,
  seventy: 70, eighty: 80, ninety: 90 };
function parseWords(s) {
  let total = 0, cur = 0;
  for (const w of s.replace(/,/g, ' ').replace(/-/g, ' ').split(/\s+/).filter(Boolean)) {
    if (w in W) cur += W[w];
    else if (w === 'hundred') cur *= 100;
    else if (w === 'thousand') { total += cur * 1000; cur = 0; }
    else if (w === 'million') { total += cur * 1000000; cur = 0; }
    else throw new Error('word ' + w);
  }
  return total + cur;
}
// shift a decimal string by p places (exact, no floats)
function shift(str, p) {
  let [w, f = ''] = String(str).replace(/,/g, '').split('.');
  let d = w + f, pt = w.length + p;
  while (pt > d.length) d += '0';
  while (pt < 1) { d = '0' + d; pt++; }
  let out = d.slice(0, pt).replace(/^0+(?=\d)/, '') + (pt < d.length ? '.' + d.slice(pt) : '');
  if (out.includes('.')) out = out.replace(/0+$/, '').replace(/\.$/, '');
  return out;
}

// The rounding number line, read from the drawing: the two end labels (the candidates), halfway,
// the marked number and the arrow position, plus a layout check (nothing cut off or overlapping).
function readRoundLine(p, n, place, a) {
  const svg = p.picture, what = 'round: ';
  if (!ok(/aria-label="rounding number line"/.test(svg), what + 'draws a rounding number line')) return;
  const vb = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(svg), VW = +vb[1], VH = +vb[2];
  const texts = [...svg.matchAll(/<text x="([\d.]+)" y="([\d.]+)"[^>]*font-size="([\d.]+)"([^>]*)>([^<]*)<\/text>/g)]
    .map((m) => ({ x: +m[1], y: +m[2], fs: +m[3], attrs: m[4], t: m[5] }));
  const wid = (t) => [...t.t].reduce((w, c) => w + (c === ',' ? 0.3 : 0.58), 0) * t.fs;
  const cand = texts.filter((t) => /data-cand="1"/.test(t.attrs)).sort((u, v) => u.x - v.x);
  const halfT = texts.filter((t) => /data-half="1"/.test(t.attrs)), nT = texts.filter((t) => /data-n="1"/.test(t.attrs));
  ok(cand.length === 2, what + 'two end labels');
  ok(halfT.length === 1 && nT.length === 1, what + 'one halfway label and one marked number');
  if (cand.length !== 2 || halfT.length !== 1 || nT.length !== 1) return;
  const lo = num(cand[0].t), hi = num(cand[1].t), half = num(halfT[0].t);
  ok(hi - lo === place && lo % place === 0, what + 'the ends are the multiples of the place, one place apart');
  ok(lo <= n && n <= hi, what + 'the number lies between the ends');
  ok(half * 2 === lo + hi, what + 'halfway is halfway');
  ok(num(nT[0].t) === n, what + 'the marked number matches the prompt');
  ok(fmt(a) === cand[0].t || fmt(a) === cand[1].t, what + 'the answer is one of the two ends');
  ok(/>halfway<\/text>/.test(svg), what + 'the word halfway is shown');
  // marks: the ends and 9 inner marks, evenly spaced; the red halfway mark sits halfway between the end labels
  const ticks = [...svg.matchAll(/<line x1="([\d.]+)" y1="([\d.]+)" x2="\1" y2="([\d.]+)" stroke="#222"/g)].map((m) => +m[1]).sort((u, v) => u - v);
  const hm = /<line x1="([\d.]+)" y1="[\d.]+" x2="\1" y2="[\d.]+" stroke="#c0392b"[^>]*data-half="1"/.exec(svg);
  ok(ticks.length === 10 && !!hm, what + '10 equal jumps with a red halfway mark');
  if (!hm || ticks.length !== 10) return;
  const all = ticks.concat(+hm[1]).sort((u, v) => u - v), gap = (all[10] - all[0]) / 10;
  ok(all.every((x, i) => Math.abs(x - (all[0] + i * gap)) < 0.05), what + 'the marks are evenly spaced');
  ok(Math.abs(all[0] - cand[0].x) < 0.05 && Math.abs(all[10] - cand[1].x) < 0.05 && Math.abs(+hm[1] - halfT[0].x) < 0.05, what + 'labels sit under their marks');
  const ax = +/<line x1="([\d.]+)" y1="[\d.]+" x2="\1" y2="[\d.]+" stroke="#e07b00"[^>]*data-arrow="1"/.exec(svg)[1];
  ok(Math.abs(ax - (all[0] + (n - lo) / (hi - lo) * (all[10] - all[0]))) < 0.05, what + 'the arrow points at the number');
  const dot = /<circle cx="([\d.]+)"/.exec(svg);
  ok(dot && Math.abs(+dot[1] - ax) < 0.05, what + 'the dot on the line is at the number');
  // nothing cut off; the labels on one row never overlap
  ok(texts.every((t) => t.x - wid(t) / 2 >= 0 && t.x + wid(t) / 2 <= VW && t.y - t.fs * 0.8 >= 0 && t.y + t.fs * 0.25 <= VH), what + 'no label is cut off');
  const row = cand.concat(halfT).sort((u, v) => u.x - v.x);
  ok(row.every((t, i) => i === 0 || row[i - 1].x + wid(row[i - 1]) / 2 + 8 <= t.x - wid(t) / 2), what + 'the labels under the line never overlap');
  const box = /<rect x="([\d.-]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"/.exec(svg);
  ok(+box[1] >= 0 && +box[1] + +box[3] <= VW && ax > +box[1] && ax < +box[1] + +box[3], what + 'the number box is inside the picture, above the arrow');
  ok(wid(nT[0]) + 8 <= +box[3], what + 'the number fits in its box');
}
// circle problems: the indexes of the circle items that are right, by the solver's own test (null otherwise)
function circled(p, isRight) { return p.choices ? p.choices.items.map((x, i) => (isRight(x) ? i : -1)).filter((i) => i >= 0) : undefined; }

// ---------------------------------------------------------- independent solvers
// Each returns { answer: [strings], score: [difficulty tuple] }
const FAMILY_PARAMS = {};
const solve = {
  count(p) {
    const n = countObjects(p.picture), lo = lessonObjs(p.picture);
    if (lo.length) {
      const kinds = new Set(lo.map((o) => o.kind)), kind = lo[0].kind;
      ok(lo.every((o) => o.real), 'count: every object is the checked lesson drawing');
      ok(kinds.size === 1, 'count: one kind of object in a picture');
      ok(p.prompt === 'How many ' + OBJ[kind].many + '?' + (p.choices ? ' Circle the number.' : ''), 'count: the question names the object drawn');
      ok(lo.every((o) => Math.max(o.w, o.h) >= 24), 'count: each object is big enough to see');
      const vb = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(p.picture), W = +vb[1], H = +vb[2];
      ok(lo.every((o) => o.x >= -0.5 && o.y >= -0.5 && o.x + o.w <= W + 0.5 && o.y + o.h <= H + 0.5), 'count: no object is cut off');
      let overlap = false;
      for (let i = 0; i < lo.length; i++) for (let j = i + 1; j < lo.length; j++) {
        const a = lo[i], b = lo[j];
        if (a.x + a.w > b.x + 0.5 && b.x + b.w > a.x + 0.5 && a.y + a.h > b.y + 0.5 && b.y + b.h > a.y + 0.5) overlap = true;
      }
      ok(!overlap, 'count: objects never overlap (each one can be touched and counted)');
      ok(!/<text/.test(p.picture), 'count: no numbers drawn in the picture');
    }
    const scatter = /aria-label="objects"/.test(p.picture) ? 1 : 0;
    const bucket = [3, 5, 10, 20, 50, 99].findIndex((x) => n <= x);
    return { answer: [String(n)], score: [bucket, scatter], correct: circled(p, (x) => num(x) === n) };
  },
  moreless(p) {
    const m = /^Find ([\d,]+) (more|less) than ([\d,]+)\.$/.exec(p.prompt);
    const d = num(m[1]), n = num(m[3]), a = m[2] === 'more' ? n + d : n - d;
    if (p.picture) ok(readBlocks(p.picture) === n, 'moreless: picture shows the start number');
    const k = Math.log10(d), dig = Math.floor(n / d) % 10, cross = m[2] === 'more' ? dig === 9 : dig === 0;
    return { answer: [fmt(a)], score: [digits(n), cross ? 1 : 0, p.picture ? 0 : 1, n] };
  },
  tensones(p) {
    const n = readBlocks(p.picture);
    return { answer: [fmt(n)], score: [digits(n), innerZero(n) ? 1 : 0, n] };
  },
  partition(p) {
    const n = num(/^(?:Partition|Break (?:it |them )?apart) ([\d,]+)\.$/.exec(p.prompt)[1]);
    if (p.picture) ok(readBlocks(p.picture) === n, 'break apart: picture shows the number');
    const s = String(n), parts = [];
    for (let i = 0; i < s.length; i++) if (s[i] !== '0') parts.push(fmt(Number(s[i]) * Math.pow(10, s.length - 1 - i)));
    return { answer: parts, score: [digits(n), innerZero(n) ? 1 : 0, n] };
  },
  compare(p) {
    let a, b, correct;
    if (p.choices) {  // circle the greater (smaller) number: the two numbers are the circle items
      const w = /^Circle the (greater|smaller) number\.$/.exec(p.prompt);
      ok(!!w && p.choices.items.length === 2, 'compare circle: the prompt says greater or smaller; two numbers');
      [a, b] = p.choices.items.map(num);
      const want = w && w[1] === 'smaller' ? Math.min(a, b) : Math.max(a, b);
      correct = circled(p, (x) => num(x) === want);
      if (p.picture) ok(countObjects(p.picture) === a + b || readBlocks(p.picture) === a + b, 'compare circle: the picture shows the two numbers');
    } else { const m = /^([\d,]+) \[\] ([\d,]+)$/.exec(p.frame); a = num(m[1]); b = num(m[2]); }
    const sa = String(a), sb = String(b);
    let pre = 0; if (sa.length === sb.length) while (a !== b && sa[pre] === sb[pre]) pre++;
    if (a === b) pre = p.meta && p.meta.in ? 1 : 0;   // the same number twice: as hard as its level (every place to compare)
    return { correct, answer: [a > b ? '>' : a < b ? '<' : '='], score: [Math.max(digits(a), digits(b)), Math.max(a, b) > 5 ? 1 : 0, sa.length === sb.length ? 1 : 0, pre, -Math.abs(a - b) / Math.pow(10, Math.max(sa.length, sb.length) - 1)] };
  },
  order(p) {
    const nums = p.frame.split(/\s{2,}/).map(num), up = /smallest to greatest/.test(p.prompt);
    const s = nums.slice().sort((x, y) => (up ? x - y : y - x));
    const lead = new Set(nums.map((x) => String(x)[0])).size === 1 ? 1 : 0;
    return { answer: s.map(fmt), score: [digits(Math.max(...nums)), nums.length, lead, Math.max(...nums)] };
  },
  numberline(p) {
    const svg = p.picture;
    const ticks = [...svg.matchAll(/<line x1="([\d.]+)" y1="(\d+(?:\.\d+)?)" x2="\1" y2="([\d.]+)" stroke="#222"/g)].map((m) => +m[1]);
    const labels = [...svg.matchAll(/<text x="([\d.]+)"[^>]*>([\d,]+)<\/text>/g)].map((m) => ({ x: +m[1], v: num(m[2]) }));
    const ax = +/<line x1="([\d.]+)" y1="8"/.exec(svg)[1];
    const l0 = labels[0], l1 = labels[labels.length - 1];
    const val = l0.v + (ax - l0.x) * (l1.v - l0.v) / (l1.x - l0.x);
    ok(ticks.some((x) => Math.abs(x - ax) < 0.01), 'numberline: the arrow points at a tick mark');
    const intervals = ticks.length - 1, step = (l1.v - l0.v) / intervals;
    return { answer: [fmt(Math.round(val))], score: [digits(l1.v), -labels.length, /^10*$/.test(String(step)) ? 0 : 1, l0.v > 0 ? 1 : 0, intervals] };
  },
  round(p) {
    const m = /^Round ([\d,]+) to the nearest ([\d,]+)\.$/.exec(p.prompt), n = num(m[1]), place = num(m[2]);
    const below = n % place, down = n - below, a = below * 2 >= place ? down + place : down;
    readRoundLine(p, n, place, a);
    const dd = Math.floor(below / (place / 10));
    const kind = dd === 5 && Math.floor(n / place) % 10 !== 9 ? 1 : (a !== down && Math.floor(n / place) % 10 === 9 ? 2 : 0);
    return { answer: [fmt(a)], score: [digits(n), kind] };
  },
  digitvalue(p) {
    const m = /^(?:What is the value of the (\d) in ([\d,]+)\?|Circle the value of the (\d) in ([\d,]+)\.)$/.exec(p.prompt), d = m[1] || m[3], s = (m[2] || m[4]).replace(/,/g, '');
    ok(s.split(d).length === 2, 'digitvalue: the digit appears once');
    const k = s.length - 1 - s.indexOf(d);
    const val = Number(d) * Math.pow(10, k);
    return { answer: [fmt(val)], score: [s.length, p.picture ? 0 : 1], correct: circled(p, (x) => num(x) === val) };
  },
  times10(p) {
    const m = /^Find ([\d,.]+) (×|÷) ([\d,]+)\.$/.exec(p.prompt), pw = Math.log10(num(m[3]));
    const a = shift(m[1], m[2] === '×' ? pw : -pw);
    const [w, f = ''] = a.split('.');
    const ans = fmt(Number(w)) + (f ? '.' + f : '');
    const hops = countFill(p.picture, /<path d="M[^"]*Q[^"]*" fill="none" stroke="#C45500"/g);
    ok(hops === pw, 'times10: one hop per power of 10');
    ok(!svgTexts(p.picture).some((t) => /^\d{2,}/.test(t)), 'times10: hop labels never give the answer');
    const big = m[2] === '×' ? a : m[1], sig = big.replace(/[.,]/g, '').replace(/0+$/, '');
    // whole numbers: the size of the bigger number first, then the digits that move, then a 0 inside
    return { answer: [ans], score: [/\./.test(m[1] + a) ? 1 : 0, /\./.test(m[1] + a) ? 0 : digits(num(big)), sig.length, innerZero(sig) ? 1 : 0, num(big)] };
  },
  sequence(p) {
    const cells = svgTexts(p.picture);
    const step = num(/in ([\d,]+)s\./.exec(p.prompt)[1]), back = /Count back/.test(p.prompt);
    const firstKnown = cells.findIndex((c) => c !== '?');
    const start = num(cells[firstKnown]) - (back ? -1 : 1) * step * firstKnown;
    const seq = cells.map((c, i) => start + (back ? -1 : 1) * step * i);
    cells.forEach((c, i) => { if (c !== '?') ok(num(c) === seq[i], 'sequence: shown cells follow the rule'); });
    const ans = seq.filter((x, i) => cells[i] === '?').map(fmt);
    const lo = Math.min(...seq), hi = Math.max(...seq);
    ok(lo >= 0, 'sequence: no number below 0');
    if (p.grade !== 'G5' && step > 2 && step < 10 && step !== 5) ok(hi <= 200, 'sequence: a times-table step stays near the table');
    const cap = Math.max(step * 12, { PK: 10, K: 20, G1: 120, G2: 1000, G3: 1000, G4: 100000, G5: 1000000 }[p.grade]);
    const unit = step < 10 ? (cap <= 20 ? 10 : 100) : step < 100 ? 1000 : step < 1000 ? 10000 : 100000;
    const cross = Math.floor(lo / unit) !== Math.floor(hi / unit) && unit < cap ? 1 : 0;
    return { answer: ans, score: [lo % step ? 1 : 0, cross, back ? 1 : 0, lo <= 2 * step ? 0 : 1] };
  },
  numwords(p) {
    const n = parseWords(p.frame);
    return { answer: [fmt(n)], score: [digits(n), innerZero(n) ? 1 : 0, n] };
  }
};
// ---------------------------------------------------------- problem families (lessons/regen/types/)
// <family>.js registers its types with Regen.register; <family>_solve.js exports
//   { solve: { type(p, H) -> {answer, score, correct?} }, PARAMS: { type: [params] }, extra?(H, R) }.
// A choice problem's solver returns correct: the indexes of every choice that is right (exactly one must be).
const fs = require('fs'), path = require('path');
const H = { ok, num, fmt, digits, innerZero, svgTexts, countFill, readBlocks, lessonObjs, countObjects, parseWords, shift, OBJ, R };
const FAMILIES = [], EXTRA = [];
{
  const dir = path.join(__dirname, 'types');
  const files = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => /^[a-z0-9]+\.js$/.test(f)).sort() : [];
  for (const f of files) require(path.join(dir, f));
  for (const f of files) {
    const sf = path.join(dir, f.replace(/\.js$/, '_solve.js'));
    if (!fs.existsSync(sf)) { ok(false, 'family ' + f + ': has a _solve.js checker'); continue; }
    const m = require(sf);
    FAMILIES.push(f.replace(/\.js$/, ''));
    for (const t of Object.keys(m.solve || {})) solve[t] = (p) => m.solve[t](p, H);
    if (m.extra) EXTRA.push(m.extra);
    Object.assign(FAMILY_PARAMS, m.PARAMS || {});
  }
}
function lt(a, b) { for (let i = 0; i < Math.max(a.length, b.length); i++) { if ((a[i] || 0) < (b[i] || 0)) return true; if ((a[i] || 0) > (b[i] || 0)) return false; } return false; }

// ---------------------------------------------------------- what to sweep
const PARAMS = {
  count: [{}, { form: 'circle' }], tensones: [{}], partition: [{}], numberline: [{}], digitvalue: [{}, { form: 'circle' }], numwords: [{}],
  compare: [{}, { form: 'circle' }, { form: 'circle', which: 'greater' }, { form: 'circle', which: 'smaller' }],
  moreless: [{ delta: 1, dir: 'more' }, { delta: 1, dir: 'less' }, { delta: 10, dir: 'more' }, { delta: 10, dir: 'less' }, { delta: 100, dir: 'more' },
    { delta: 100, dir: 'less' }, { delta: 1000, dir: 'more' }, { delta: 10000, dir: 'less' }, { delta: 100000, dir: 'more' }],
  order: [{ dir: 'up' }, { dir: 'down' }],
  round: [{ place: 10 }, { place: 100 }, { place: 1000 }, { place: 10000 }, { place: 100000 }],
  times10: [{ op: '×', power: 1 }, { op: '÷', power: 1 }, { op: '×', power: 2 }, { op: '÷', power: 2 }, { op: '×', power: 3 }, { op: '÷', power: 3 }],
  sequence: [{ step: 1 }, { step: 2 }, { step: 5 }, { step: 10 }, { step: 3 }, { step: 50 }, { step: 100 }]
};
Object.assign(PARAMS, FAMILY_PARAMS);
if (require.main === module) for (const t of Object.keys(R.TYPES)) ok(!!solve[t], 'type ' + t + ': has an independent solver');
const BOX_CM = { PK: 2.0, K: 2.0, G1: 1.5, G2: 1.5, G3: 1.2, G4: 1.2, G5: 1.2 };
const BANNED = /\btest\b|\bTA\b|—|colour|favourite|centre|metre|litre|grey|behaviour/i;

// lettered choices (DESIGN_RULES 2, option 5): 2 to 4 different items, exactly one right, the answer is its letter
function checkChoices(p, s, what) {
  const c = p.choices;
  if (c.style === 'circle') return checkCircle(p, s, what);
  if (c.style === 'rows') return checkRows(p, s, what);
  if (c.style === 'picture') return checkPicture(p, s, what);
  ok(c.style === 'list' && c.items.length >= 2 && c.items.length <= 4, what + ': 2 to 4 lettered choices');
  ok(JSON.stringify(c.letters) === JSON.stringify(['A', 'B', 'C', 'D'].slice(0, c.items.length)), what + ': choices lettered A, B, C');
  ok(new Set(c.items).size === c.items.length, what + ': the choices are all different');
  ok(Array.isArray(s.correct) && s.correct.length === 1, what + ': exactly one choice is right');
  ok(s.correct && s.correct[0] === c.right && p.answer === c.letters[c.right], what + ': answer is correct');
  ok(p.boxes.length === 0 && p.answerParts.length === 1, what + ': a choice problem has no digit boxes');
  ok(c.items.every((x) => !/<svg/.test(x)), what + ': choices are plain text');
}
// circle in place (DESIGN_RULES 2, "when the choices ARE the question"): 2 to 4 different items, no letters,
// exactly one right (worked out by the solver), the answer is that item, and the key names every wrong item's mistake.
// Same size, one line and centered is a matter for the demo (looked at with Playwright).
function checkCircle(p, s, what) {
  const c = p.choices;
  ok(c.items.length >= 2 && c.items.length <= 4, what + ': 2 to 4 circle items');
  ok(c.letters.length === 0, what + ': circle items have no letters');
  ok(new Set(c.items).size === c.items.length, what + ': the circle items are all different');
  ok(Array.isArray(s.correct) && s.correct.length === 1, what + ': exactly one circle item is right');
  ok(s.correct && s.correct[0] === c.right && p.answer === c.items[c.right], what + ': answer is correct');
  ok(p.boxes.length === 0 && p.answerParts.length === 1 && p.answerParts[0] === p.answer, what + ': a circle problem has no digit boxes');
  // the PK and K picture family (types/pk.js) circles words too: double / not double, odd / even, Yes / No, fewer / more
  ok(c.items.every((x) => /^[\d,]+$/.test(x) || (/^pk_/.test(p.type) && /^[A-Za-z ]+$/.test(x))), what + ': circle items are plain numbers');
  ok(c.items.every((x, i) => i === c.right || (c.why[i] && p.key.mistake.indexOf(x + ' = ' + c.why[i]) >= 0)), what + ': the key names the mistake behind each wrong item');
  ok(!c.items.some((x) => /^0$/.test(x)) || c.items[c.right] === '0', what + ': no 0 as a wrong item');
  ok(/Circle/.test(p.prompt), what + ': the prompt says Circle');
}
// circle the picture (choices.style 'picture', types/pk.js as strands/compare.js): the things drawn ARE the choices; the items
// name them for the key (the letter A, B, C by each set at K); exactly one is right; the key picture loops it
// audit, 22 Dec: words the key must never say ("1 jumps", "1 groups of 10", "Counting in 1s instead of 1s", "the red mark" with no line)
function checkWords(p, what) {
  const w = [p.story, p.prompt, p.frame, p.key.mistake].concat(p.steps.map((x) => [x.text, x.change, x.say].join(' | '))).join(' | ');
  const one = /(?:^|[^\d.,/:$])1 (ones|tens|hundreds|thousands|jumps|groups|places|zeros|steps)\b/.exec(w);
  if (/^(order$|numberline$|num_|round|moreless$|sequence$|est_|nl_|qk_|cb_|yn_|rd_|sort_(round|count)|(tiny|tf|story)_(numberline|round|moreless)$|pk_(pattern|turn)$)/.test(p.type)) ok(!one, what + ': singular after 1 (' + (one ? one[0].trim() : '') + ')');
  ok(!/in 1s,? (instead of|not in) 1s/.test(w), what + ': the mistake is not the right way');
  if (!p.picture) ok(!/the red mark|the arrow (before|closer)|ends of the line/i.test(w), what + ': no words about a picture that is not there');
}
function checkPicture(p, s, what) {
  const c = p.choices;
  ok(c.items.length >= 2 && c.items.length <= 4 && new Set(c.items).size === c.items.length, what + ': 2 to 4 different pictures to circle');
  ok(c.letters.length === 0, what + ': picture choices have no list letters');
  ok(Array.isArray(s.correct) && s.correct.length === 1, what + ': exactly one picture is right');
  ok(s.correct && s.correct[0] === c.right && p.answer === c.items[c.right], what + ': answer is correct');
  ok(p.boxes.length === 0 && !!(p.meta && p.meta.keyPicture), what + ': no digit boxes; the key draws the circled picture');
  ok(c.items.every((x, i) => i === c.right || c.why[i]), what + ': the key names the mistake behind each wrong picture');
  ok(/Circle|Color|Find/.test(p.prompt), what + ': the prompt says Circle');
}
// rows (True or False for each one): 2 to 4 lines, each with the same 2 items to circle and its own right one (worked
// out by the solver); the answer lists each line's item; no letters, no digit boxes
function checkRows(p, s, what) {
  const c = p.choices;
  ok(c.rows.length >= 2 && c.rows.length <= 4 && c.items.length === 2, what + ': 2 to 4 lines, 2 items each');
  ok(c.letters.length === 0, what + ': rows have no letters');
  ok(Array.isArray(s.correct) && s.correct.length === c.rows.length && s.correct.every((x, i) => x === c.rows[i].right), what + ': each line\'s answer is correct');
  ok(JSON.stringify(p.answerParts) === JSON.stringify(c.rows.map((x) => c.items[x.right])), what + ': the answer parts are the lines\' items');
  ok(p.answer === p.answerParts.map((x, i) => (i + 1) + ' ' + x).join(', '), what + ': the answer lists each line');
  ok(p.boxes.length === 0, what + ': no digit boxes');
}
// a row to circle AND answer boxes (choices.boxes, regen.js choiceAnswer; round 8): the circle checks (exactly one right
// item, worked out by the solver; the key names the mistake behind the wrong one) and the box checks (the solver's own
// answer, one space per digit); one [] in the frame for each box; the answer is the item, then the boxes' answer
function checkBoth(p, s, what) {
  const c = p.choices, item = c.items[c.right];
  ok(c.style === 'circle' && c.items.length >= 2 && c.items.length <= 4 && c.letters.length === 0 && new Set(c.items).size === c.items.length, what + ': 2 to 4 different circle items, no letters');
  ok(Array.isArray(s.correct) && s.correct.length === 1 && s.correct[0] === c.right, what + ': exactly the one right item');
  ok(c.items.every((x, i) => i === c.right || (c.why[i] && p.key.mistake.indexOf(x + ' = ' + c.why[i]) >= 0)), what + ': the key names the mistake behind each wrong item');
  ok(/Circle/.test(p.prompt), what + ': the prompt says Circle');
  ok(p.boxes.length >= 1 && (p.frame.match(/\[\]/g) || []).length === p.boxes.length, what + ': one [] in the frame for each box');
  const boxAns = p.answer.slice(item.length + 2);
  ok(p.answer.indexOf(item + '; ') === 0 && p.key.answer === item + ' (circled); ' + boxAns, what + ': the answer is the circled item, then the boxes');
  ok(JSON.stringify(s.answer) === JSON.stringify(boxAns.split(p.answerParts.length > 1 ? ', ' : '\u0000')), what + ': the boxes\' answer is correct');
  p.answerParts.forEach((part, i) => {
    const shown = s.answer[i] || '', b = p.boxes[i];
    ok(b.n === shown.replace(/[,.]/g, '').length && part === shown.replace(/[,.]/g, ''), what + ': box has one space per digit');
    ok((shown.match(/,/g) || []).length === b.commas.length, what + ': commas sit between the spaces');
  });
  ok(p.answerDigits.length === p.boxes.length, what + ': answerDigits matches boxes');
}
// the PK and K families' words (22 Dec audit): "1 counter", never "1 counters"; "There is 1"; no double full stop; every
// problem has a mistake line on the key
const ONE_MANY = /(^|[^\d.,\/+−×=-] ?)\b1 (?:more |fewer |red |blue |yellow |big )?(?:apples|balls|birds|boxes|cars|cats|circles|counters|cubes|digits|dots|fingers|frogs|groups|pairs|plates|spots|stars|tens|ones|worms|candles|candies|cookies)\b/;
function checkWords(p, what) {
  if (!/^(pk_|count$|cmp_most$|match_|tiny_count$)/.test(p.type)) return;
  const t = [p.story, p.prompt, p.key.mistake, p.key.answer, ...p.steps.map((x) => [x.text, x.change, x.say].join(' | '))];
  ok(!t.some((x) => ONE_MANY.test(x || '') || /\bare 1\b(?! (?:more|less))/.test(x || '')), what + ': 1 of a thing is singular');
  ok(!t.some((x) => /[^.]\.\.(?!\.)|\.;/.test(x || '')), what + ': no double full stop');
  ok(!!(p.key.mistake || '').replace(/[.\s]/g, ''), what + ': the key names a mistake');
}
function checkProblem(p, what) {
  checkWords(p, what);
  const s = solve[p.type](p);
  if (p.choices) {
    if (p.choices.boxes) checkBoth(p, s, what); else checkChoices(p, s, what);
    ok(p.boxSize === BOX_CM[p.grade], what + ': box size for the grade');
    ok(p.steps.length >= 2 && p.steps.length <= 6, what + ': 2 to 6 steps');
    ok(p.steps.every((st) => st.text && st.text.split(' ').length <= 12 && st.say), what + ': each step is short, with teacher words');
    const last = p.steps[p.steps.length - 1].change;
    ok(p.choices.style === 'rows' ? last === p.answer : last.indexOf(p.choices.items[p.choices.right]) >= 0 || new RegExp('\\b' + p.answer + '\\b').test(last), what + ': the last step gives the answer');
    if (p.choices.boxes) ok(s.answer.every((a) => last.indexOf(a) >= 0), what + ': the last step gives the boxes\' answer too');
    const visible = [p.prompt, p.story, p.frame, p.key.mistake, ...p.choices.items, ...p.steps.map((x) => x.text + ' ' + x.say + ' ' + x.change)].join(' ');
    ok(!BANNED.test(visible), what + ': US spelling, no em dashes, no banned words');
    keyWords(p, visible, what);
    ok(!/<svg/.test(p.prompt + p.frame), what + ': text has no markup');
    return s;
  }
  if (p.line) {
    // a writing line (regen.js lineAnswer, as strands_test.js): no boxes; the key lists every right way, the solver reads each back
    ok(s.answer.length === 1 && s.answer[0] === p.answer, what + ': answer is correct');
    ok(p.boxes.length === 0 && p.line.accept[0] === p.answer && new Set(p.line.accept).size === p.line.accept.length && p.key.answer === p.line.accept.join(' or '), what + ': a line answer has no boxes; the key lists every right way once');
    ok(typeof s.value === 'function' && p.line.accept.every((a) => s.value(a)), what + ': every way the key lists is right');
    ok(p.boxSize === BOX_CM[p.grade], what + ': box size for the grade');
    ok(!p.line.accept.some((a) => R.studentText(p).replace(/\s+/g, ' ').toLowerCase().indexOf(a.toLowerCase()) >= 0), what + ': answer not on the student page');
    ok(p.steps.length >= 2 && p.steps.length <= 6, what + ': 2 to 6 steps');
    ok(p.steps.every((st) => st.text && st.text.split(' ').length <= 12 && st.say), what + ': each step is short, with teacher words');
    ok(p.steps[p.steps.length - 1].change.indexOf(p.answer) >= 0, what + ': the last step gives the answer');
    const visible = [p.prompt, p.story, p.frame, p.key.mistake, ...p.steps.map((x) => x.text + ' ' + x.say + ' ' + x.change)].join(' ');
    ok(!BANNED.test(visible), what + ': US spelling, no em dashes, no banned words');
    keyWords(p, visible, what);
    ok(!/<svg/.test(p.prompt + p.frame), what + ': text has no markup');
    return s;
  }
  if (p.meta && p.meta.check === 'teacher') {
    // a drawing (types/pk.js Draw it, as strands_test.js): no boxes, nothing the app can mark; the key is a finished picture
    // (meta.keyPicture) the teacher checks the drawing against, and the solver reads that picture on its own (s.key)
    ok(p.boxes.length === 0 && p.answerParts.length === 0 && !!p.meta.keyPicture && typeof s.key === 'string' && s.key === p.answer, what + ': a drawing has a key picture the solver reads');
    ok(p.boxSize === BOX_CM[p.grade], what + ': box size for the grade');
    ok(p.steps.length >= 2 && p.steps.length <= 6, what + ': 2 to 6 steps');
    ok(p.steps.every((st) => st.text && st.text.split(' ').length <= 12 && st.say), what + ': each step is short, with teacher words');
    ok(p.steps[p.steps.length - 1].change.indexOf(p.answer) >= 0, what + ': the last step gives the answer');
    const visible = [p.prompt, p.story, p.frame, p.key.mistake, ...p.steps.map((x) => x.text + ' ' + x.say + ' ' + x.change)].join(' ');
    ok(!BANNED.test(visible), what + ': US spelling, no em dashes, no banned words');
    keyWords(p, visible, what);
    ok(!/<svg/.test(p.prompt + p.frame), what + ': text has no markup');
    return s;
  }
  ok(JSON.stringify(s.answer) === JSON.stringify(p.answer.split(p.answerParts.length > 1 ? (p.type === 'partition' ? ' + ' : ', ') : '\u0000')),
    what + ': answer is correct');
  // joined boxes: one space per digit, commas between spaces, decimal circles for a point
  p.answerParts.forEach((part, i) => {
    const shown = s.answer[i] || '', b = p.boxes[i];
    if (b.symbol) { ok(b.n === 1 && /^[<>=]$/.test(part), what + ': symbol box'); return; }
    ok(b.n === shown.replace(/[,.]/g, '').length && part === shown.replace(/[,.]/g, ''), what + ': box has one space per digit');
    ok((shown.match(/,/g) || []).length === b.commas.length, what + ': commas sit between the spaces');
    ok(!!b.point === shown.includes('.'), what + ': decimal circles only for a decimal');
  });
  ok(p.answerDigits.length === p.boxes.length, what + ': answerDigits matches boxes');
  ok(p.boxSize === BOX_CM[p.grade], what + ': box size for the grade');
  // no answer in the student page text
  const text = R.studentText(p);
  const toks = (text.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, ''));
  if (p.leak === 'ends') {
    // the two end labels are the candidates (like the lessons); without them the answer must not be on the page
    const rest = R.studentText(Object.assign({}, p, { picture: p.picture.replace(/<text[^>]*data-cand="1"[^>]*>[^<]*<\/text>/g, '') }));
    const rt = (rest.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, ''));
    ok(!s.answer.some((a) => rt.includes(a.replace(/,/g, ''))), what + ': answer not on the student page (beyond the two end candidates)');
  } else if (p.type === 'order' || p.leak === 'joined') ok(text.replace(/\s+/g, ' ').indexOf(p.answer) < 0, what + ': answer not on the student page');
  else if (p.type !== 'compare') ok(!s.answer.some((a) => toks.includes(a.replace(/,/g, ''))), what + ': answer not on the student page');
  else ok(!/[<>=]/.test(p.frame), what + ': answer not on the student page');
  // steps: short, numbered, the last one gives the answer
  ok(p.steps.length >= 2 && p.steps.length <= 6, what + ': 2 to 6 steps');
  ok(p.steps.every((st) => st.text && st.text.split(' ').length <= 12 && st.say), what + ': each step is short, with teacher words');
  ok(p.steps[p.steps.length - 1].change.indexOf(s.answer[s.answer.length - 1]) >= 0, what + ': the last step fills the answer');
  // wording
  const visible = [p.prompt, p.story, p.frame, p.key.mistake, ...p.steps.map((x) => x.text + ' ' + x.say + ' ' + x.change)].join(' ');
  ok(!BANNED.test(visible), what + ': US spelling, no em dashes, no banned words');
  keyWords(p, visible, what);
  ok(!/<svg/.test(p.prompt + p.frame), what + ': text has no markup');
  return s;
}

// the key's words (audit, 22 Dec): 1 ten, never "1 tens"; the common mistake is a wrong answer, never the right one;
// Yes / No problems never say "Choosing False"
// (the place value types; tf_moreless, cb_*, match_* ... still say "1 tens": other groups of the audit)
const KEYWORDS = /^(compare$|numwords$|tensones$|(?:partition|break (?:it |them )?apart)$|digitvalue$|pv_|times10$|fl_|tiny_|tf_(?:compare|place|frame)$|sort_|check_(?:compare|pvwords)$|checkall_(?:compare|pvwords)$)/;
function keyWords(p, visible, what) {
  if (!KEYWORDS.test(p.type)) return;
  ok(!/(?:^|[^\d,.+×÷−]) ?1 (?:tens|ones|hundreds|thousands|digits)\b/.test(visible), what + ': 1 ten, 1 one, 1 digit (no s after 1)');
  const m = p.key.mistake || '', wrong = /^([\d,.]+\d|\d) = /.exec(m);
  ok(!wrong || wrong[1] !== p.answer, what + ': the common mistake is not the right answer');
  if (p.type === 'pv_commas') ok(m.indexOf(p.answer) < 0, what + ': the common mistake is not the right answer');
  if (p.choices && (p.choices.items || []).indexOf('Yes') >= 0) ok(!/Choosing (?:True|False)/.test(m), what + ': the mistake names Yes or No');
}

// used by audit_ladder.js: the failed checks of one problem (the solver works out its answer on its own)
module.exports = { checkOne(p) { SINK = []; try { if (!solve[p.type]) SINK.push('no solver'); else checkProblem(p, p.type); } catch (e) { SINK.push('solver threw: ' + e.message); } const out = SINK; SINK = null; return out; }, has: (t) => !!solve[t] };
if (require.main === module) {
const t0 = Date.now();
let problems = 0;
for (const type of Object.keys(R.TYPES)) {
  for (const grade of R.TYPES[type].grades) {
    for (const params of PARAMS[type] || [{}]) {
      // params.grades (as strands_test.js): this setting is only made for those grades
      if (params.grades && params.grades.split(' ').indexOf(grade) < 0) continue;
      const P = Object.assign({ grade }, params), what = type + ' ' + grade + ' ' + JSON.stringify(params); delete P.grades;
      for (let seed = 1; seed <= RUNS; seed++) {
        const e = R.generate(type, P, 'easier', seed), s = R.generate(type, P, 'same', seed), h = R.generate(type, P, 'harder', seed);
        problems += 3;
        const se = checkProblem(e, what), ss = checkProblem(s, what), sh = checkProblem(h, what);
        // the same seed remakes the same problem and key
        if (seed <= 5) ok(JSON.stringify(R.generate(type, P, 'same', 'v' + seed)) === JSON.stringify(s), what + ': same code, same problem');
        // easier < same < harder
        // (a type with def.ownTier or def.namedTier can sit on the lowest or the highest level: "Draw an arrow at 550,000" is the top for G4)
        const own = R.TYPES[type].ownTier || R.TYPES[type].namedTier;
        if (!(own && e.tier === s.tier)) ok(lt(se.score, ss.score), what + ': easier is easier than same');
        if (!(own && h.tier === s.tier)) ok(lt(ss.score, sh.score), what + ': harder is harder than same');
      }
      // different codes give different problems
      const sigs = new Set(); for (let seed = 1; seed <= 20; seed++) sigs.add(R.signature(R.generate(type, P, 'same', seed)));
      ok(sigs.size >= 3, what + ': codes give new problems');
      // the example is a twin with its own steps
      const ex = R.example(type, P, 7);
      ok(ex.example && ex.steps.length >= 2 && ex.type === type, what + ': example twin');
      checkProblem(ex, what + ' example');
    }
  }
}

// audit, 22 Dec: every level of every track, not only the ones around the default (K counts in 10s went to -10 on one level)
for (const grade of R.TYPES.sequence.grades) for (const step of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 50, 100]) for (const dir of [undefined, 'back']) {
  const P = Object.assign({ grade, step }, dir ? { dir } : {}), n = R.tiers('sequence', P).length;
  for (let tier = 0; tier < n; tier++) for (let seed = 1; seed <= 5; seed++) checkProblem(R.generate('sequence', Object.assign({}, P, { tier }), 'same', seed), 'sequence ' + grade + ' step ' + step + ' tier ' + tier);
}

// Easier is hidden on the easiest kind (Tim, 4 Dec): canEasier
for (const type of Object.keys(R.TYPES)) {
  for (const grade of R.TYPES[type].grades) {
    for (const params of PARAMS[type] || [{}]) {
      if (params.grades && params.grades.split(' ').indexOf(grade) < 0) continue;
      const P = Object.assign({ grade }, params), what = 'canEasier ' + type + ' ' + grade + ' ' + JSON.stringify(params); delete P.grades;
      const n = R.tiers(type, P).length;
      if (!((R.TYPES[type].ownTier || R.TYPES[type].namedTier) && P.tier == null)) ok(R.canEasier(type, P) === true, what + ': a default lesson problem can go easier');
      ok(R.canEasier(type, Object.assign({}, P, { tier: 0 })) === false, what + ': the lowest tier hides Easier');
      for (const tier of [0, 1, n - 1]) {
        const Q = Object.assign({}, P, { tier }), s = R.generate(type, Q, 'same', tier + 3), e = R.generate(type, Q, 'easier', tier + 3);
        ok(s.canEasier === (tier > 0) && R.canEasier(s) === (tier > 0), what + ': a problem knows if it can go easier');
        if (tier > 0) ok(e.tier < s.tier, what + ': Easier really steps down when it is shown');
        ok(R.canEasier(e) === (e.tier > 0), what + ': the easier problem knows too');
        // stepping down from the problem on screen ends at the lowest tier, where Easier is hidden
        let cur = s, guard = 0;
        while (R.canEasier(cur) && guard++ < 40) {
          const next = R.generate(type, Object.assign({}, P, { tier: cur.tier }), 'easier', guard);
          if (!ok(next.tier < cur.tier, what + ': each Easier press goes lower')) break;
          cur = next;
        }
        ok(cur.tier === 0 && !R.canEasier(cur), what + ': Easier presses end on the easiest kind');
      }
      const o = R.build(type, Object.assign({}, P, { tier: 0 }), R.generate(type, Object.assign({}, P, { tier: 0 }), 'same', 9).values);
      ok(R.canEasier(o) === false, what + ': Original on the lowest tier hides Easier');
    }
  }
}

// practice pages: 8 to 12 problems, no duplicates, key matches, stable by code
const pages = [
  [[{ type: 'moreless', params: { grade: 'G2', delta: 10, dir: 'more' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'moreless', params: { grade: 'G2', delta: 10, dir: 'more' } }], { count: 12, level: 'same' }],
  [[{ type: 'tensones', params: { grade: 'G1' } }, { type: 'partition', params: { grade: 'G1' } }, { type: 'compare', params: { grade: 'G1' } }], { count: 10, layout: 'sections' }],
  [[{ type: 'round', params: { grade: 'G4', place: 1000 } }, { type: 'digitvalue', params: { grade: 'G4' } }, { type: 'times10', params: { grade: 'G4', op: '×', power: 1 } }], { count: 9, layout: 'mixed' }],
  [[{ type: 'count', params: { grade: 'K' } }], { count: 8, level: 'easier' }],
  [[{ type: 'sequence', params: { grade: 'G1', step: 5 } }], { count: 12, level: 'harder' }],
  [[{ type: 'numberline', params: { grade: 'G5' } }, { type: 'order', params: { grade: 'G5', dir: 'up' } }], { count: 8, layout: 'sections' }]
];
for (const [items, opts] of pages) for (let seed = 1; seed <= Math.max(5, RUNS / 4); seed++) {
  const pg = R.practicePage(items, opts, seed), what = 'practice ' + items.map((i) => i.type).join('+');
  ok(pg.problems.length === opts.count && pg.key.length === opts.count, what + ': count');
  const sigs = pg.problems.map((p) => R.signature(p));
  ok(new Set(sigs).size === sigs.length, what + ': no duplicate problems');
  ok(pg.problems.every((p, i) => pg.key[i].answer === p.answer), what + ': key matches page');
  pg.problems.forEach((p) => { problems++; checkProblem(p, what); });
  ok(JSON.stringify(R.practicePage(items, opts, 'v' + seed)) === JSON.stringify(pg), what + ': same code, same page');
}
let threw = false; try { R.practicePage([{ type: 'count', params: { grade: 'K' } }], { count: 3 }, 1); } catch (e) { threw = true; }
ok(threw, 'practice: count under 4 is refused');

// each family's own extra checks (banks, demo entries ...)
for (const fn of EXTRA) fn(H, R, RUNS);

// def.ownTier (regen.js sameTier): Same holds the lesson's own number, params.d, also at the ends of the ladder
for (const [t, P, lo, hi] of [['pk_shows', { grade: 'PK', d: 2 }, 1, 3], ['pk_shows', { grade: 'K', d: 20, lt: 1 }, 16, 20], ['pk_words', { grade: 'G1', ask: 'lgt', d: 41 }, 18, 99], ['pk_fingers', { grade: 'PK', ask: 'count', d: 2 }, 1, 3], ['pk_setpick', { grade: 'K', which: 'n', d: 10 }, 9, 10]])
  for (let s = 1; s <= 10; s++) { const p = R.generate(t, P, 'same', s); ok(p.meta.max >= lo && p.meta.max <= hi, t + ' d ' + P.d + ': Same keeps the lesson\'s own number size'); }

// speed: one problem in well under a second
const t1 = Date.now(); for (let i = 0; i < 200; i++) R.generate('moreless', { grade: 'G4', delta: 1000, dir: 'less' }, 'harder', i);
ok((Date.now() - t1) / 200 < 50, 'speed: under 50 ms a problem');

console.log(`${problems} problems, ${pass} checks passed, ${fail} failed (${((Date.now() - t0) / 1000).toFixed(1)} s)`);
for (const k in fails) console.log('  ' + fails[k] + ' x ' + k);
process.exit(fail ? 1 : 0);
}
