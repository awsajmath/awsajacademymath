// Checker for the PK / K picture comparisons with no numbers (lessons/regen/strands/compare.js): longer or shorter,
// taller or shorter, holds more.
//   node lessons/regen/strands/compare_test.js [runs]   (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is MEASURED FROM THE PICTURE here: each thing is a <g data-obj="i"> group; its drawn extent comes from its
// rects, circles, ellipses, lines, polygons and paths (curves sampled), never from the engine's values. Lengths: the x
// extent, the dashed start line (lined up or not). Heights: the y extent above the floor or above the box it stands on.
// Containers: the space inside (<polygon data-inside="1">), its area times its width. The circled picture must be the
// only right one, with a clear margin (15% or more in length or height, 45% or more in what a container holds), and the
// words must agree with the picture (longer: 2 things, longest: 3; "Compare the ends." only when the ends do not line up).
'use strict';

const PALETTE = { '#e85d9a': 'pink', '#f28c28': 'orange', '#2f6fd1': 'blue', '#d62828': 'red', '#3f9b3a': 'green', '#7b4bb7': 'purple', '#f2c300': 'yellow' };
const MARGIN = 1.15, CMARGIN = 1.45, EASY = 1.7, CEASY = 3.5;

// the groups <g ATTR="i" ...> ... </g> in order, with their attributes
function groups(svg, attr) {
  const s = String(svg), out = [], re = new RegExp('<g ' + attr + '="(\\d+)"([^>]*)>', 'g');
  let m;
  while ((m = re.exec(s))) {
    let depth = 0, j = m.index;
    const g = /<g\b|<\/g>/g; g.lastIndex = m.index;
    let k;
    while ((k = g.exec(s))) { if (k[0] === '</g>') depth--; else depth++; if (depth === 0) { j = g.lastIndex; break; } }
    out.push({ i: +m[1], attrs: m[2], body: s.slice(m.index, j) });
  }
  return out;
}
const num = (t, k) => { const m = new RegExp('\\b' + k + '="([-\\d.]+)"').exec(t); return m ? +m[1] : null; };
// the drawn extent of some SVG: [x0, y0, x1, y1]
function extent(body) {
  const xs = [], ys = [], P = (x, y) => { xs.push(x); ys.push(y); };
  for (const m of body.matchAll(/<rect\b[^>]*>/g)) { const t = m[0], x = num(t, 'x'), y = num(t, 'y'); P(x, y); P(x + num(t, 'width'), y + num(t, 'height')); }
  for (const m of body.matchAll(/<circle\b[^>]*>/g)) { const t = m[0], r = num(t, 'r'); P(num(t, 'cx') - r, num(t, 'cy') - r); P(num(t, 'cx') + r, num(t, 'cy') + r); }
  for (const m of body.matchAll(/<ellipse\b[^>]*>/g)) { const t = m[0]; P(num(t, 'cx') - num(t, 'rx'), num(t, 'cy') - num(t, 'ry')); P(num(t, 'cx') + num(t, 'rx'), num(t, 'cy') + num(t, 'ry')); }
  for (const m of body.matchAll(/<line\b[^>]*>/g)) { const t = m[0]; P(num(t, 'x1'), num(t, 'y1')); P(num(t, 'x2'), num(t, 'y2')); }
  for (const m of body.matchAll(/<polygon\b[^>]*points="([^"]+)"/g)) pts(m[1]).forEach((q) => P(q[0], q[1]));
  for (const m of body.matchAll(/<path\b[^>]*\sd="([^"]+)"/g)) pathPoints(m[1]).forEach((q) => P(q[0], q[1]));
  return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
}
function pts(s) { return s.trim().split(/\s+/).map((q) => q.split(',').map(Number)); }
// the points a path passes through (M, L, Q, C; curves sampled, so a control point outside the curve is not counted)
function pathPoints(d) {
  const tok = d.match(/[MLQCZ]|-?[\d.]+,-?[\d.]+/g) || [], out = [];
  let cmd = '', cur = null, buf = [];
  for (const t of tok) {
    if (/^[MLQCZ]$/.test(t)) { cmd = t; buf = []; continue; }
    const p = t.split(',').map(Number);
    if (cmd === 'M' || cmd === 'L') { cur = p; out.push(p); }
    else if (cmd === 'Q') { buf.push(p); if (buf.length === 2) { for (let s = 1; s <= 20; s++) { const u = s / 20, a = (1 - u) * (1 - u), b = 2 * u * (1 - u), c = u * u; out.push([a * cur[0] + b * buf[0][0] + c * buf[1][0], a * cur[1] + b * buf[0][1] + c * buf[1][1]]); } cur = buf[1]; buf = []; } }
    else if (cmd === 'C') { buf.push(p); if (buf.length === 3) { for (let s = 1; s <= 20; s++) { const u = s / 20, a = (1 - u) ** 3, b = 3 * u * (1 - u) ** 2, c = 3 * u * u * (1 - u), e = u ** 3; out.push([a * cur[0] + b * buf[0][0] + c * buf[1][0] + e * buf[2][0], a * cur[1] + b * buf[0][1] + c * buf[1][1] + e * buf[2][1]]); } cur = buf[2]; buf = []; } }
  }
  return out;
}
// the thing's color: the palette color it uses most
function colorOf(body) {
  const n = {};
  for (const m of body.matchAll(/fill="(#[0-9a-f]{6})"/g)) if (PALETTE[m[1]]) n[m[1]] = (n[m[1]] || 0) + 1;
  const best = Object.keys(n).sort((a, b) => n[b] - n[a])[0];
  return best ? PALETTE[best] : '';
}
const letters = (svg) => [...String(svg).matchAll(/<text[^>]*>([A-C])<\/text>/g)].map((m) => m[1]);
const NOUNS = { worm: ['worm'], ribbon: ['ribbon'], bar: ['ribbon'], pencil: ['pencil'], train: ['train'], tower: ['tower'], flower: ['flower'], tree: ['tree'], kid: ['child'], bottle: ['bottle'] };
const POS = { 2: { rows: ['top', 'bottom'], cols: ['left', 'right'] }, 3: { rows: ['top', 'middle', 'bottom'], cols: ['left', 'middle', 'right'] } };

// the question's word: { dir: +1 (long, tall: the biggest) or -1 (short: the smallest), n: 2 or 3 (-est), word }
function asks(H, p, what, re) {
  const m = re.exec(p.prompt);
  H.ok(!!m, what + ': the question says which to find');
  if (!m) return { dir: 1, n: 2 };
  const w = m[1].toLowerCase();
  return { dir: /^short/.test(w) ? -1 : 1, n: /est$/.test(w) ? 3 : 2, word: w };
}
// exactly one right one, with a margin a child can see; the circled item names it (K: its letter)
function choose(H, p, what, objs, vals, dir, margin, rows) {
  const n = objs.length, order = vals.map((v, i) => i).sort((a, b) => dir * (vals[b] - vals[a]));
  const best = order[0], second = order[1];
  const ratio = dir > 0 ? vals[best] / vals[second] : vals[second] / vals[best];
  H.ok(ratio >= margin, what + ': one clear right picture (a ' + Math.round((margin - 1) * 100) + '% difference or more)');
  const L = letters(p.picture), ch = p.choices;
  H.ok(ch && ch.style === 'picture' && ch.items.length === n, what + ': circle the picture: one choice per thing drawn');
  if (L.length) H.ok(L.join('') === 'ABC'.slice(0, n) && ch.items.join('') === L.join(''), what + ': the letters by the pictures are the choices');
  else ch.items.forEach((it, i) => {
    const pos = (rows ? POS[n].rows : POS[n].cols)[i];
    H.ok(it.endsWith('(' + pos + ')') && it.indexOf(objs[i].name.replace('jug', 'pitcher')) >= 0, what + ': each choice names its picture and where it is');
  });
  return { best, ratio, answer: [ch.items[best]] };
}
// the things in order (top to bottom for things lying flat, left to right for things standing up)
function things(H, p, what, rows) {
  const objs = groups(p.picture, 'data-obj').map((g) => {
    const e = extent(g.body), kind = (/data-kind="(\w+)"/.exec(g.attrs) || [])[1];
    return { i: g.i, e, kind, body: g.body, name: '' };
  });
  H.ok(objs.length >= 2 && objs.length <= 3 && objs.every((o, i) => o.i === i), what + ': 2 or 3 things drawn');
  for (let i = 1; i < objs.length; i++) H.ok(rows ? objs[i].e[1] > objs[i - 1].e[3] - 1 : objs[i].e[0] > objs[i - 1].e[2] - 1, what + ': the things do not overlap, in order');
  return objs;
}

const solve = {
  cmp_length(p, H) {
    const what = 'cmp_length', objs = things(H, p, what, true), n = objs.length;
    const q = asks(H, p, what, /\b(longest|longer|long|shortest|shorter|short)\b/i);
    H.ok(q.n === n || (q.n === 2 && n === 2), what + ': "-est" for 3 things, "-er" or "long" for 2');
    const sl = /<line[^>]*data-start="1"[^>]*>/.exec(p.picture), x0s = objs.map((o) => o.e[0]);
    const lined = !!sl && x0s.every((x) => Math.abs(x - num(sl[0], 'x1')) < 0.6);
    if (sl) H.ok(lined, what + ': a start line: every thing starts on it');
    else H.ok(Math.max(...x0s) - Math.min(...x0s) > 20, what + ': no start line: the ends do not line up');
    const ends = /Compare the ends\.|do not start at the same line\./.test(p.prompt);
    H.ok(ends === !lined, what + ': "Compare the ends." exactly when the ends do not line up');
    objs.forEach((o) => {
      H.ok(!!NOUNS[o.kind], what + ': a lesson object');
      o.name = 'the ' + colorOf(o.body) + ' ' + NOUNS[o.kind][0];
    });
    H.ok(new RegExp('\\b(' + NOUNS[objs[0].kind].join('|') + '|one|' + NOUNS[objs[0].kind][0] + 's)\\b').test(p.prompt), what + ': the question names the thing drawn');
    if (objs[0].kind === 'train') objs.forEach((o) => { const c = (o.body.match(/<rect /g) || []).length, w = num(o.body.match(/<rect\b[^>]*>/)[0], 'width'); H.ok(Math.abs(c * w - (o.e[2] - o.e[0])) < 0.6, what + ': a train is its cubes, side by side'); });
    const L = objs.map((o) => o.e[2] - o.e[0]), c = choose(H, p, what, objs, L, q.dir, MARGIN, true);
    if (!lined) {
      // the mistake Harder is about: the wrong one's end sticks out further (longer?) or the right one's does (shorter?)
      const far = objs.map((o) => o.e[2]), other = c.best === 0 ? 1 : 0;
      H.ok(n === 2 && (q.dir > 0 ? far[other] > far[c.best] + 10 : far[c.best] > far[other] + 10), what + ': ends not lined up: the end that sticks out further is the trap');
    }
    const lv = n === 3 || !lined ? 2 : Math.max(...L) / Math.min(...L) >= EASY ? 0 : 1;
    return { answer: c.answer, right: c.best, score: [lv] };
  },
  cmp_height(p, H) {
    const what = 'cmp_height', objs = things(H, p, what, false), n = objs.length;
    const q = asks(H, p, what, /\b(tallest|taller|tall|shortest|shorter|short)\b/i);
    H.ok(q.n === n || (q.n === 2 && n === 2), what + ': "-est" for 3 things, "-er" or "tall" for 2');
    const gl = /<line[^>]*data-ground="1"[^>]*>/.exec(p.picture);
    H.ok(!!gl, what + ': a floor');
    const floor = num(gl[0], 'y1'), stands = groups(p.picture.replace(/<g data-stand="1">/g, '<g data-stand="0">'), 'data-stand').map((g) => extent(g.body));
    let off = 0;
    const hs = objs.map((o) => {
      const bot = o.e[3];
      if (Math.abs(bot - floor) < 0.6) return bot - o.e[1];
      const s = stands.find((b) => Math.abs(b[1] - bot) < 0.6 && b[0] <= o.e[0] + 1 && b[2] >= o.e[2] - 1 && Math.abs(b[3] - floor) < 0.6);
      H.ok(!!s, what + ': each thing stands on the floor or on a box on the floor');
      off++;
      return bot - o.e[1];
    });
    H.ok(off <= 1, what + ': at most one thing on a box');
    H.ok(/do not stand on the same floor\./.test(p.prompt) === off > 0, what + ': "not on the same floor" exactly when one stands on a box');
    objs.forEach((o) => { H.ok(!!NOUNS[o.kind], what + ': a lesson object'); o.name = 'the ' + colorOf(o.body) + ' ' + NOUNS[o.kind][0]; });
    H.ok(new RegExp('\\b(' + NOUNS[objs[0].kind][0] + '|one|' + NOUNS[objs[0].kind][0] + 's)\\b').test(p.prompt) || (objs[0].kind === 'kid' && /\bFind who is\b/.test(p.prompt)), what + ': the question names the thing drawn');
    // K trees are all green: the letters name them
    const c = choose(H, p, what, objs, hs, q.dir, MARGIN, false);
    if (off) {
      const tops = objs.map((o) => o.e[1]), other = c.best === 0 ? 1 : 0;
      H.ok(n === 2 && (q.dir > 0 ? tops[other] < tops[c.best] - 10 : tops[c.best] < tops[other] - 10), what + ': on a box: the top that reaches higher is the trap');
    }
    const lv = n === 3 || off ? 2 : Math.max(...hs) / Math.min(...hs) >= EASY ? 0 : 1;
    return { answer: c.answer, right: c.best, score: [lv] };
  },
  cmp_capacity(p, H) {
    const what = 'cmp_capacity', objs = things(H, p, what, false), n = objs.length;
    const q = asks(H, p, what, /holds? (the most|more)\b/i);
    H.ok((q.word === 'the most') === (n === 3), what + ': "the most" for 3 things, "more" for 2');
    const vol = objs.map((o) => {
      const ins = [...o.body.matchAll(/<polygon data-inside="1" points="([^"]+)"/g)];
      H.ok(ins.length === 1, what + ': one inside space per container');
      const P = pts(ins[0][1]), xs = P.map((x) => x[0]), ys = P.map((x) => x[1]);
      let a = 0; for (let i = 0; i < P.length; i++) { const r = P[(i + 1) % P.length]; a += P[i][0] * r[1] - r[0] * P[i][1]; }
      o.tall = Math.max(...ys) - Math.min(...ys);
      o.name = 'the ' + o.kind;
      return Math.abs(a) / 2 * (Math.max(...xs) - Math.min(...xs));
    });
    const c = choose(H, p, what, objs, vol, 1, CMARGIN, false);
    const trap = objs.some((o, i) => i !== c.best && o.tall > objs[c.best].tall * 1.3);
    H.ok(/^Tall or wide\?/.test(p.prompt) === trap, what + ': "Tall or wide?" exactly when the taller one holds less');
    if (!trap && n === 2) H.ok(objs[c.best].tall >= Math.min(...objs.map((o) => o.tall)), what + ': two things: the bigger one is not the shorter one');
    const lv = n === 3 || trap ? 2 : c.ratio >= CEASY ? 0 : 1;
    return { answer: c.answer, right: c.best, score: [lv] };
  }
};

const params = {
  cmp_length: [{ kind: 'worm', grades: ['PK'] }, { kind: 'pencil', word: 'short', grades: ['PK'] }, { kind: 'ribbon', verb: 'find', grades: ['PK'] },
    { kind: 'bar', verb: 'which', grades: ['PK'] }, { kind: 'pencil', off: 1, tier: 2, verb: 'find', grades: ['PK'] }, { kind: 'ribbon', form: 'abs', grades: ['PK'] },
    { kind: 'ribbon', look: 'k', grades: ['K'] }, { kind: 'train', look: 'k', grades: ['K'] }, { kind: 'pencil', look: 'k', off: 1, tier: 2, verb: 'which', grades: ['K'] }],
  cmp_height: [{ kind: 'tower', grades: ['PK'] }, { kind: 'tower', word: 'short', grades: ['PK'] }, { kind: 'flower', n3: 1, tier: 2, grades: ['PK'] }, { kind: 'tree', form: 'abs', grades: ['PK'] },
    { kind: 'kid', verb: 'who', grades: ['PK'] }, { kind: 'kid', verb: 'find', noun: 'one', grades: ['PK'] }, { kind: 'bottle', word: 'short', form: 'abs', grades: ['PK'] }, { kind: 'tower', look: 'k', grades: ['K'] },
    { kind: 'flower', look: 'k', grades: ['K'] }, { kind: 'tree', look: 'k', word: 'short', grades: ['K'] }],
  cmp_capacity: [{ kind: 'mixed', grades: ['PK'] }, { kind: 'bottle', verb: 'which', noun: 'bottle', grades: ['PK'] }, { kind: 'glass', n3: 1, tier: 2, grades: ['PK'] },
    { kind: 'mixed', trap: 1, tier: 2, grades: ['PK'] }, { kind: 'mixed', look: 'k', verb: 'whichc', grades: ['K'] }]
};
const pages = [
  [[{ type: 'cmp_length', params: { grade: 'PK', kind: 'worm' } }, { type: 'cmp_height', params: { grade: 'PK', kind: 'tower' } }], { count: 6, level: 'mixed' }],
  [[{ type: 'cmp_capacity', params: { grade: 'K', look: 'k', verb: 'whichc' } }], { count: 4, level: 'mixed' }]
];

// Tim's ladder: Harder mixes both kinds (unless the lesson problem is already one kind); the K look has letters, PK none
function extra(H, runs) {
  const R = H.R, kinds = (t, P) => { const s = new Set(); for (let i = 1; i <= 40; i++) s.add(R.generate(t, P, 'harder', i).meta.kind); return [...s].sort().join(' '); };
  H.ok(kinds('cmp_length', { grade: 'PK', kind: 'worm' }) === 'off three', 'cmp_length: Harder mixes ends not lined up and 3 things');
  H.ok(kinds('cmp_height', { grade: 'PK', kind: 'tower' }) === 'off three', 'cmp_height: Harder mixes not on the same floor and 3 things');
  H.ok(kinds('cmp_capacity', { grade: 'PK' }) === 'three trap', 'cmp_capacity: Harder mixes tall and thin and 3 things');
  H.ok(kinds('cmp_length', { grade: 'PK', kind: 'pencil', off: 1 }) === 'off', 'cmp_length: a "Compare the ends." lesson keeps that kind');
  H.ok(kinds('cmp_height', { grade: 'PK', kind: 'flower', n3: 1 }) === 'three', 'cmp_height: a "tallest" lesson keeps 3 things');
  for (let s = 1; s <= Math.max(5, runs / 6); s++) for (const lv of ['easier', 'same', 'harder']) {
    const pk = R.generate('cmp_length', { grade: 'PK', kind: 'worm' }, lv, s), k = R.generate('cmp_height', { grade: 'K', kind: 'tower', look: 'k' }, lv, s);
    H.ok(!/<text/.test(pk.picture), 'PK: no words or letters in the picture');
    H.ok(letters(k.picture).length >= 2, 'K: the letters A and B under the pictures');
    H.ok(/data-key="1"/.test(pk.meta.keyPicture) && !/data-key/.test(pk.picture), 'the key loops the right picture; the student picture has no loop');
    H.ok(lv !== 'easier' || pk.prompt === 'Circle the longer worm.', 'Easier and Same keep the lesson\'s own words');
  }
}

module.exports = { strand: 'compare', strandId: 'measurement', solve, params, pages, extra, storyNoName: true };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'compare'], { stdio: 'inherit' });
  process.exit(r.status);
}
