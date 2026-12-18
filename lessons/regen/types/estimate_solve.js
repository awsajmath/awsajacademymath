// Independent checker for the ESTIMATE family (lessons/regen/types/estimate.js), run by regen_test.js.
// Every answer is worked out from the prompt and the picture only: the end labels, the halfway mark,
// the arrows and their letters, the dot. Never from p.values or p.meta.
'use strict';

function texts(svg) {
  return [...String(svg).matchAll(/<text data-k="([a-z]+)" x="([-\d.]+)" y="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*>([^<]*)<\/text>/g)]
    .map((m) => ({ k: m[1], x: +m[2], y: +m[3], fs: +m[4], s: m[5] }));
}
function lines(svg, k) { return [...String(svg).matchAll(new RegExp('<line data-k="' + k + '" x1="([-\\d.]+)"', 'g'))].map((m) => +m[1]); }
// the line as drawn: its two end labels (left = start, right = end) and a reader x -> number
function readLine(p, H, what) {
  const svg = p.picture, ends = texts(svg).filter((t) => t.k === 'end').sort((u, v) => u.x - v.x);
  H.ok(ends.length === 2, what + ': the line has its 2 end labels');
  const a = H.num(ends[0].s), b = H.num(ends[1].s), xa = ends[0].x, xb = ends[1].x;
  const ticks = lines(svg, 'end');
  H.ok(ticks.length === 2 && Math.abs(ticks[0] - xa) < 0.01 && Math.abs(ticks[1] - xb) < 0.01, what + ': each end label sits under its end mark');
  const at = (x) => a + (x - xa) * (b - a) / (xb - xa), xOf = (v) => xa + (v - a) * (xb - xa) / (b - a);
  const half = lines(svg, 'half');
  if (half.length) H.ok(half.length === 1 && Math.abs(at(half[0]) - (a + b) / 2) < (b - a) * 0.001, what + ': the red mark is at halfway');
  layout(svg, H, what);
  return { a, b, len: b - a, h: (a + b) / 2, at, xOf, half: half.length };
}
// big, readable and nothing overlapping or cut off: text boxes estimated from the font size
function layout(svg, H, what) {
  const vb = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(svg), W = +vb[1], Ht = +vb[2];
  const box = texts(svg).map((t) => { const w = t.s.length * 0.6 * t.fs; return { x0: t.x - w / 2, x1: t.x + w / 2, y0: t.y - t.fs * 0.8, y1: t.y + t.fs * 0.2, t }; });
  H.ok(box.every((q) => q.x0 >= 0 && q.x1 <= W && q.y0 >= 0 && q.y1 <= Ht), what + ': no label is cut off');
  H.ok(box.every((q) => q.t.fs >= 28), what + ': labels are big (28 px or more)');
  let over = false;
  for (let i = 0; i < box.length; i++) for (let j = i + 1; j < box.length; j++) {
    const u = box[i], v = box[j];
    if (u.x0 < v.x1 + 4 && v.x0 < u.x1 + 4 && u.y0 < v.y1 && v.y0 < u.y1) over = true;
  }
  H.ok(!over, what + ': labels never overlap');
  const arrows = lines(svg, 'arrow').sort((x, y) => x - y);
  H.ok(arrows.every((x, i) => i === 0 || x - arrows[i - 1] >= 56), what + ': arrows are far apart');
}
function sizeOf(b) { if (b <= 10) return 0; if (b <= 20) return 1; let s = 2; while (b > Math.pow(10, s)) s++; return s; }

const solve = {
  est_arrow(p, H) {
    const what = 'est_arrow ' + p.grade, Lr = readLine(p, H, what), ax = lines(p.picture, 'arrow');
    H.ok(p.prompt === 'What number could the arrow show?', what + ': the question');
    H.ok(ax.length === 1 && !texts(p.picture).some((t) => t.k === 'letter'), what + ': one arrow, no letter');
    const est = Lr.at(ax[0]);
    H.ok(est > Lr.a && est < Lr.b && Math.abs(est - Lr.h) >= 0.05 * Lr.len, what + ': the arrow is clearly on one side of halfway');
    const vals = p.choices.items.map(H.num), d = vals.map((c) => Math.abs(c - est));
    const correct = vals.map((c, i) => i).filter((i) => d[i] <= 0.06 * Lr.len);
    H.ok(vals.every((c, i) => correct.indexOf(i) >= 0 || d[i] >= 0.2 * Lr.len), what + ': every wrong choice is far from the arrow');
    // how close the wrong choices are: 0 past an end, 1 other side of halfway, 2 same side as the arrow
    const level = Math.max(...vals.filter((c, i) => correct.indexOf(i) < 0).map((c) => (c < Lr.a || c > Lr.b ? 0 : (c - Lr.h) * (est - Lr.h) <= 0 ? 1 : 2)));
    return { answer: [p.choices.letters[correct[0]]], correct, score: [sizeOf(Lr.b), Lr.a > 0 ? 1 : 0, level] };
  },
  est_which(p, H) {
    const what = 'est_which ' + p.grade, Lr = readLine(p, H, what), m = /^Which arrow shows ([\d,]+)\?$/.exec(p.prompt), n = H.num(m[1]);
    H.ok(n > Lr.a && n < Lr.b, what + ': the number is on the line');
    const xs = lines(p.picture, 'arrow'), lt = texts(p.picture).filter((t) => t.k === 'letter');
    H.ok(xs.length === lt.length && xs.length >= 2, what + ': every arrow has a letter');
    const arrows = xs.map((x) => ({ x, v: Lr.at(x), L: (lt.find((t) => Math.abs(t.x - x) < 0.01) || {}).s }));
    H.ok(arrows.every((q) => q.L), what + ': each letter sits over its arrow');
    const good = arrows.filter((q) => Math.abs(q.v - n) <= 0.06 * Lr.len);
    H.ok(arrows.every((q) => good.indexOf(q) >= 0 || Math.abs(q.v - n) >= 0.2 * Lr.len), what + ': every wrong arrow is far from the number');
    const correct = p.choices.items.map((it, i) => i).filter((i) => good.some((q) => p.choices.items[i] === 'arrow ' + q.L));
    const level = Math.max(...arrows.filter((q) => good.indexOf(q) < 0).map((q) => ((q.v - Lr.h) * (n - Lr.h) <= 0 ? 1 : 2)));
    return { answer: good.map((q) => q.L), correct, score: [sizeOf(Lr.b), Lr.a > 0 ? 1 : 0, level, arrows.length] };
  },
  est_closer(p, H) {
    const what = 'est_closer ' + p.grade, m = /^Is ([\d,]+) closer to ([\d,]+) or to ([\d,]+)\?$/.exec(p.prompt);
    const n = H.num(m[1]), a = H.num(m[2]), b = H.num(m[3]), h = (a + b) / 2;
    H.ok(n > a && n < b && n !== h, what + ': the number is between the ends, not at halfway');
    if (p.picture) {
      const Lr = readLine(p, H, what), dot = texts(p.picture).filter((t) => t.k === 'dot');
      H.ok(Lr.a === a && Lr.b === b, what + ': the line has the same ends as the question');
      H.ok(dot.length === 1 && H.num(dot[0].s) === n && Math.abs(Lr.at(dot[0].x) - n) < 0.001 * (b - a), what + ': the dot shows the number in its place');
    }
    const want = n < h ? a : b, correct = p.choices.items.map((it, i) => i).filter((i) => H.num(p.choices.items[i]) === want);
    return { answer: [H.fmt(want)], correct, score: [sizeOf(b), a > 0 ? 1 : 0, p.picture ? 0 : 1, Math.abs(n - h) <= 0.2 * (b - a) ? 1 : 0] };
  },
  est_half(p, H) {
    const what = 'est_half ' + p.grade, m = /^What number is halfway between ([\d,]+) and ([\d,]+)\?$/.exec(p.prompt) || /^Find the midpoint of ([\d,]+) and ([\d,]+)\.$/.exec(p.prompt);
    if (/^Find the midpoint/.test(p.prompt)) H.ok(p.frame === 'The midpoint is [].', what + ': the midpoint sentence');
    const a = H.num(m[1]), b = H.num(m[2]);
    if (p.picture) {
      const Lr = readLine(p, H, what), q = texts(p.picture).filter((t) => t.k === 'ask');
      H.ok(Lr.a === a && Lr.b === b, what + ': the line has the same ends as the question');
      H.ok(q.length === 1 && q[0].s === '?' && Math.abs(Lr.at(q[0].x) - (a + b) / 2) < 0.001 * (b - a), what + ': the ? sits at halfway');
    }
    return { answer: [H.fmt((a + b) / 2)], score: [sizeOf(b), a > 0 ? 1 : 0, p.picture ? 0 : 1] };
  }
};

// demo entries: each lesson problem (Original) is drawn and solved like any other
function extra(H, R) {
  for (const type of Object.keys(solve)) {
    const def = R.TYPES[type];
    H.ok(def && def.demo && def.demo.length >= 2, type + ': has demo entries from lesson problems');
    for (const d of def.demo || []) {
      const p = R.build(type, d.params, d.values), s = solve[type](p, H), what = type + ' demo ' + d.label;
      if (p.choices) H.ok(s.correct.length === 1 && s.correct[0] === p.choices.right && p.answer === p.choices.letters[p.choices.right], what + ': the lesson problem solves to its answer');
      else H.ok(s.answer[0] === p.answer, what + ': the lesson problem solves to its answer');
      H.ok(/^(KG|Grade \d) · /.test(d.src), what + ': names its lesson');
    }
  }
}

module.exports = { solve, PARAMS: { est_arrow: [{}], est_which: [{}], est_closer: [{}], est_half: [{}, { word: 'midpoint', grades: 'G3 G4 G5' }] }, extra };
