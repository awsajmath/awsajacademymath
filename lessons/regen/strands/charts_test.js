// Checker for the chart types (lessons/regen/strands/charts.js): chart_bar, chart_pict, chart_tally.
//   node lessons/regen/strands/charts_test.js [runs]     (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is worked out here from the PICTURE and the words, never from the engine's values:
//   a bar chart   the scale numbers' positions give the scale; each bar's end is read against it (a block diagram: its
//                 colored blocks are counted); each bar belongs to the category label under (or beside) it
//   a pictogram   the key ("= 2 cars") and the key icon's area; each row's icons are measured (a half or quarter icon is
//                 that share of the key icon's area) and multiplied by the key
//   tally marks   every mark is one line (a gate's line across is the 5th)
// Then the question is read from the words: which categories it names, and how many / how many more / fewer / in all /
// the most / the least.
'use strict';

const num = (s) => Number(String(s).replace(/,/g, ''));
const FORM = { abc: 0, box: 1, line: 2 };
function formOf(p) { return p.choices ? 'abc' : p.line ? 'line' : 'box'; }
const attrs = (tag) => { const o = {}; for (const m of tag.matchAll(/([\w:-]+)="([^"]*)"/g)) o[m[1]] = m[2]; return o; };
function texts(svg) {
  return [...String(svg).matchAll(/<text\b([^>]*)>([^<]*)<\/text>/g)].map((m) => { const a = attrs(m[1]); return { x: +a.x, y: +a.y, fs: +a['font-size'], scale: a['data-scale'] === '1', label: a['data-label'] === '1', w: m[2].replace(/&amp;/g, '&') }; });
}
function shoelace(pts) { let a = 0; for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; a += p[0] * q[1] - q[0] * p[1]; } return Math.abs(a) / 2; }
// every pictogram icon: its centre and its area
function iconsOf(svg) {
  const out = [];
  for (const m of String(svg).matchAll(/<(rect|circle|polygon|path)\b([^>]*data-icon="1"[^>]*)>/g)) {
    const a = attrs(m[2]);
    if (m[1] === 'rect') out.push({ cx: +a.x + a.width / 2, cy: +a.y + a.height / 2, area: a.width * a.height });
    else if (m[1] === 'circle') out.push({ cx: +a.cx, cy: +a.cy, area: Math.PI * a.r * a.r });
    else if (m[1] === 'polygon') {
      const pts = a.points.split(' ').map((p) => p.split(',').map(Number));
      const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
      out.push({ cx: (Math.min(...xs) + Math.max(...xs)) / 2, cy: (Math.min(...ys) + Math.max(...ys)) / 2, area: shoelace(pts) });
    } else {
      // a slice of a circle: M centre L start A r,r 0 large 1 end Z (clockwise from the start)
      const d = /M([-\d.]+),([-\d.]+) L([-\d.]+),([-\d.]+) A([\d.]+),[\d.]+ 0 (\d) 1 ([-\d.]+),([-\d.]+) Z/.exec(a.d);
      const [cx, cy, sx, sy, r, , ex, ey] = d.slice(1).map(Number);
      let ang = Math.atan2(ey - cy, ex - cx) - Math.atan2(sy - cy, sx - cx);
      while (ang <= 0) ang += 2 * Math.PI;
      out.push({ cx, cy, area: ang / 2 * r * r });
    }
  }
  return out;
}
const near = (x, q) => Math.abs(x - Math.round(x / q) * q) < 0.02 * q;

// ---------------------------------------------------------- reading the picture
function readChart(p, H) {
  const svg = p.picture, T = texts(svg);
  const labels = T.filter((t) => t.label);
  const cats = labels.map((t) => t.w);
  if (/aria-label="tally marks"/.test(svg)) return { kind: 'marks', cats: [], vals: [(svg.match(/<line\b/g) || []).length] };
  if (/aria-label="tally chart"/.test(svg)) {
    const groups = [...svg.matchAll(/<g data-part="row\d+" transform="translate\(([-\d.]+),([-\d.]+)\)">(.*?)<\/g>/g)];
    const vals = labels.map((l) => { const g = groups.find((x) => Math.abs(+x[2] + 16 - (l.y - l.fs * 0.36)) < 20); return g ? (g[3].match(/<line\b/g) || []).length : 0; });
    return { kind: 'tally', cats, vals, unit: 1 };
  }
  if (/aria-label="pictogram"/.test(svg)) {
    const key = T.find((t) => t.scale && /^= \d+ /.test(t.w)), k = +/^= (\d+)/.exec(key.w)[1];
    const ic = iconsOf(svg), ky = key.y - key.fs * 0.36;
    const keyIcon = ic.filter((i) => i.cx < key.x).sort((a, b) => Math.abs(a.cy - ky) - Math.abs(b.cy - ky))[0];
    const vals = labels.map((l) => {
      const cy = l.y - l.fs * 0.36;
      const mine = ic.filter((i) => i !== keyIcon && Math.abs(i.cy - cy) < 18 && i.cx > l.x);
      const share = mine.reduce((s, i) => s + i.area / keyIcon.area, 0);
      H.ok(near(share, 0.25), 'chart_pict: every icon is a whole icon, a half or a quarter');
      return Math.round(share * 4) / 4 * k;
    });
    const parts = ic.some((i) => i !== keyIcon && Math.abs(i.area / keyIcon.area - 1) > 0.02);
    return { kind: 'pict', cats, vals, k, unit: parts ? k / 4 : k };
  }
  // a bar chart or a block diagram: the scale
  const sc = T.filter((t) => t.scale).map((t) => ({ v: num(t.w), x: t.x, y: t.y - (t.fs || 20) * 0.36 }));
  H.ok(sc.length >= 3, 'chart_bar: the scale has its numbers');
  const vert = Math.abs(sc[0].x - sc[1].x) < 1;          // the numbers in a column: the bars stand up
  const pos = (s) => (vert ? s.y : s.x), a = pos(sc[0]), per = (pos(sc[sc.length - 1]) - a) / (sc[sc.length - 1].v - sc[0].v);
  H.ok(sc.every((s) => Math.abs(pos(s) - (a + per * (s.v - sc[0].v))) < 0.6), 'chart_bar: the scale numbers are evenly spaced');
  const step = sc[1].v - sc[0].v;
  if (/aria-label="block diagram"/.test(svg)) {
    const blocks = [...svg.matchAll(/<rect\b([^>]*data-block="1"[^>]*)>/g)].map((m) => attrs(m[1]));
    const vals = labels.map((l) => blocks.filter((b) => +b.x <= l.x && l.x <= +b.x + +b.width).length);
    // each column's top block meets the scale's mark for its count
    labels.forEach((l, i) => {
      const mine = blocks.filter((b) => +b.x <= l.x && l.x <= +b.x + +b.width);
      if (mine.length) { const topY = Math.min(...mine.map((b) => +b.y)); H.ok(Math.abs((topY - (sc[0].y - sc[0].v * per)) / per - vals[i]) < 0.05 || Math.abs(sc[0].y + vals[i] * per - topY) < 1, 'chart_bar: the blocks reach the scale mark for their count'); }
    });
    return { kind: 'block', cats, vals, step, unit: 1 };
  }
  const bars = [...svg.matchAll(/<rect\b([^>]*data-bar="1"[^>]*)>/g)].map((m) => attrs(m[1]));
  const zero = vert ? Math.max(...sc.map((s) => s.y)) : Math.min(...sc.map((s) => s.x));
  const vals = labels.map((l) => {
    const b = bars.find((r) => (vert ? +r.x <= l.x && l.x <= +r.x + +r.width : +r.y <= l.y && l.y - l.fs <= +r.y + +r.height));
    if (!b) return 0;
    const end = vert ? +b.y : +b.x + +b.width, v = (end - (vert ? zero : zero)) / per;
    return Math.round(v * 100) / 100;
  });
  const half = /stroke-dasharray/.test(svg);
  vals.forEach((v) => H.ok(near(v, half ? step / 2 : step), 'chart_bar: every bar ends on a scale line' + (half ? ' or halfway between two' : '')));
  return { kind: 'bar', cats, vals: vals.map((v) => Math.round(v / (half ? step / 2 : step)) * (half ? step / 2 : step)), step, unit: half ? step / 2 : step };
}

// ---------------------------------------------------------- reading the question
// a chart's short day and month names, and the full names a question uses
const FULL = { mon: 'Monday', tue: 'Tuesday', wed: 'Wednesday', thu: 'Thursday', fri: 'Friday', sat: 'Saturday', sun: 'Sunday',
  jan: 'January', feb: 'February', mar: 'March', apr: 'April', jun: 'June', jul: 'July', aug: 'August', sep: 'September', oct: 'October', nov: 'November', dec: 'December' };
function named(q, cats) {
  const hits = [];
  const al = cats.map((c) => FULL[c.toLowerCase()] || c);
  [...cats, ...al].sort((a, b) => b.length - a.length).forEach((c0) => {
    const c = c0, ci = cats.indexOf(c0) >= 0 ? cats.indexOf(c0) : al.indexOf(c0);
    const re = new RegExp('(?<![\\w-])' + c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?=s?(?![\\w-]))', 'gi');
    for (const m of q.matchAll(re)) if (!hits.some((h) => !(m.index + m[0].length <= h.i || m.index >= h.i + h.n))) hits.push({ i: m.index, n: m[0].length, c: ci });
  });
  return hits.sort((a, b) => a.i - b.i).map((h) => h.c);
}
function solveChart(p, H) {
  const ch = readChart(p, H), { cats, vals } = ch;
  const q = p.prompt.replace(/^The scale goes up in \d+s\. /, '').replace(/ (?:Circle|Write) the answer\.$/, ''), ql = q.toLowerCase();
  // the instruction word "Circle" (Circle. / Circle the ...) is not the category circle
  const nm = [...new Set(named(q.replace(/(^|[.?!] )Circle(?=[.]| the | all )/g, '$1~'), cats))];
  let ans = null, pick = null;
  if (ch.kind === 'marks' || /count the tally marks/.test(ql)) ans = vals[0];
  else if (/how many (?:more|fewer)/.test(ql)) { H.ok(nm.length === 2, 'chart: how many more names two'); ans = Math.abs(vals[nm[0]] - vals[nm[1]]); }
  else if (/^are there more /.test(ql)) pick = vals[nm[0]] > vals[nm[1]] ? nm[0] : nm[1];
  else if (/\b(?:most|biggest|tallest|greatest)\b/.test(ql) && !/how many/.test(ql)) pick = vals.indexOf(Math.max(...vals));
  else if (/\b(?:least|fewest|smallest)\b/.test(ql) && !/how many/.test(ql)) pick = vals.indexOf(Math.min(...vals));
  else if (/in all|altogether|in total|in the class|voted\b|total\b/.test(ql) && nm.length < 2) ans = vals.reduce((a, b) => a + b, 0);
  else if (nm.length >= 2) ans = nm.reduce((s, i) => s + vals[i], 0);
  else if (nm.length === 1) ans = vals[nm[0]];
  else if (cats.length === 1) ans = vals[0];
  H.ok(ans != null || pick != null, 'chart: the question is read (' + p.prompt + ')');
  // the score: Easier < Same < Harder
  let score;
  if (pick != null) {
    const pool = /^are there more /.test(ql) ? nm.map((i) => vals[i]) : vals, v = vals[pick];
    H.ok(pool.filter((x) => x === v).length === 1, 'chart: exactly one is the most (least)');
    const rest = pool.filter((x) => x !== v), gap = Math.min(...rest.map((x) => Math.abs(x - v)));
    score = [-gap / (ch.unit || 1) * (ch.kind === 'bar' && ch.unit !== ch.step ? 1 : 2)];
    score = [-gap];
    const item = cats[pick];
    if (p.choices.style === 'circle') return { answer: [item], right: p.choices.items.indexOf(item), score };
    return { answer: [String.fromCharCode(65 + p.choices.items.indexOf(item))], right: p.choices.items.indexOf(item), score };
  }
  const A = String(Math.round(ans * 100) / 100);
  const value = (s) => { const m = /^(?:(\d+) − (\d+) = )?(\d+)(?: [a-zA-Z -]+)?$/.exec(String(s).trim()); return !!m && +m[3] === +A && (!m[1] || +m[1] - +m[2] === +A); };
  score = [FORM[formOf(p)]];
  if (p.choices) H.ok(p.choices.items.length === 3 && new Set(p.choices.items).size === 3, 'chart: Easier has 3 different choices (A, B, C)');
  if (p.choices) { const i = p.choices.items.indexOf(A); return { answer: [String.fromCharCode(65 + i)], right: i, score }; }
  if (p.line) return { answer: [p.line.accept.find(value) || '?'], value, score };
  if (/^\[\] − \[\] = \[\]$/.test(p.frame)) { const big = nm.map((i) => vals[i]).sort((a, b) => b - a); return { answer: [String(big[0]), String(big[1]), A], score }; }
  return { answer: [A], score };
}
const solve = { chart_bar: solveChart, chart_pict: solveChart, chart_tally: solveChart };

// the numbers of the scale (data-scale) are the tool, not the answer: the answer may not be anywhere else on the page
function noScale(p, text0, H) {
  const pic = p.picture.replace(/<text[^>]*data-scale="1"[^>]*>[^<]*<\/text>/g, '');
  const text = H.R.studentText(Object.assign({}, p, { picture: pic }));
  if (p.line) { const flat = text.replace(/\s+/g, ' ').toLowerCase(); return p.line.accept.some((a) => flat.indexOf(a.toLowerCase()) >= 0); }
  const toks = (text.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, ''));
  return p.answerParts.some((a) => toks.includes(String(a).replace(/,/g, '')));
}
const leak = { chart_bar: noScale, chart_pict: noScale, chart_tally: noScale };

// ---------------------------------------------------------- what to sweep (the lessons' own chart looks)
const BAR_A = { f: 'a', o: 'v', w: 502, h: 360, fs: 24, tw: '700', cfs: 24, cw: '700', step: 1, top: 10, cols: ['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828'], title: 'Our favorite fruit', tfs: 26, ylab: 'children', yfs: 24, cats: ['apple', 'banana', 'grapes', 'orange'] };
const BAR_AH = { f: 'a', o: 'h', w: 506, h: 320, fs: 24, tw: '700', cfs: 24, cw: '700', step: 2, top: 10, cols: ['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828'], title: 'Our favorite sport', tfs: 26, xlab: 'children', half: 1, cats: ['soccer', 'basketball', 'swimming', 'running'] };
const BAR_A10 = { f: 'a', o: 'v', w: 515, h: 360, fs: 24, tw: '700', cfs: 24, cw: '700', step: 10, top: 80, cols: ['#2f6fd1', '#f2c300', '#3f9b3a'], title: 'Points in a game', tfs: 26, ylab: 'points', yfs: 24, half: 1, cats: ['Sam', 'Ali', 'Teddy'] };
const BAR_B = { f: 'b', o: 'v', w: 544, h: 302, fs: 34, tw: '400', cfs: 34, cw: '700', step: 2, top: 10, bw: 80, gap: 24, cols: ['#5fb5ee', '#f6a04d', '#8fd18a', '#ffd84d'], ylab: 'Children', yfs: 32, cats: ['Art', 'Music', 'PE', 'Math'] };
const BAR_B1 = { f: 'b', o: 'v', w: 394, h: 264, fs: 26, tw: '400', cfs: 26, cw: '700', step: 1, top: 8, bw: 104, gap: 36, cols: ['#e8574f', '#5aa9e6'], cats: ['Red', 'Blue'] };
const BAR_B4 = { f: 'b', o: 'v', w: 608, h: 452, fs: 34, tw: '400', cfs: 34, cw: '700', step: 4, top: 20, bw: 104, gap: 36, cols: ['#5fb5ee', '#f6a04d', '#8fd18a', '#ffd84d'], ylab: 'Children', yfs: 32, cats: ['Apple', 'Banana', 'Grape', 'Orange'] };
const BAR_B5 = { f: 'b', o: 'v', w: 494, h: 302, fs: 34, tw: '400', cfs: 34, cw: '700', step: 5, top: 30, bw: 80, gap: 24, cols: ['#5fb5ee', '#f6a04d', '#8fd18a'], ylab: 'Children', yfs: 32, cats: ['Walk', 'Car', 'Bus'] };
const BLOCK = { f: 'k', o: 'v', w: 390, h: 323, fs: 22, tw: '400', cfs: 22, cw: '700', step: 1, top: 10, cols: ['#c59be6', '#8fd18a', '#5fb5ee', '#ffd84d'], cell: 1, cats: ['cat', 'dog', 'fish', 'bird'] };
const PICT_T = { f: 't', w: 452, h: 389, sym: 'square', k: 2, unit: 'cars', fs: 26, s: 40, col: '#5fb5ee', head: ['Color', 'Number of cars'], parts: 2, max: 6, cats: ['red', 'blue', 'white', 'yellow'] };
const PICT_STAR = { f: 't', w: 401, h: 449, sym: 'star', k: 10, unit: 'ice creams', fs: 26, s: 40, col: '#f6a04d', head: ['Day', 'Ice creams sold'], parts: 2, max: 4, cats: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'] };
const PICT_1 = { f: 't', w: 517, h: 389, sym: 'square', k: 1, unit: 'child', fs: 26, s: 40, col: '#5fb5ee', head: ['Sandwich', 'Number of children'], parts: 1, max: 7, cats: ['cheese', 'egg', 'chicken', 'tuna'] };
const PICT_TRI = { f: 't', w: 452, h: 329, sym: 'triangle', k: 1, unit: 'teacher', fs: 26, s: 40, col: '#7cc16b', head: ['Lunch', 'Number of teachers'], parts: 1, max: 6, cats: ['fish', 'rice', 'salad'] };
const PICT_R4 = { f: 'r', w: 462, h: 408, sym: 'circle', k: 4, unit: 'points', fs: 34, s: 67, lw: 150, rh: 80, col: '#5fb5ee', parts: 4, max: 4, cats: ['Team A', 'Team B', 'Team C', 'Team D'] };
const PICT_R2 = { f: 'r', w: 626, h: 328, sym: 'circle', k: 2, unit: 'books', fs: 34, s: 67, lw: 170, rh: 80, col: '#c59be6', parts: 2, max: 5, cats: ['Sara', 'Omar', 'Huda'] };
const PICT_RC = { f: 'r', w: 428, h: 228, sym: 'circle', k: 1, unit: 'child', fs: 26, s: 44, lw: 120, rh: 58, col: '#5fb5ee', cols: ['#e8574f', '#5aa9e6', '#8fd18b'], parts: 1, max: 6, cats: ['Red', 'Blue', 'Green'] };
const TALLY_T = { f: 't', fs: 26, head: ['Shape', 'Tally'], cats: ['square', 'triangle', 'circle'] };
const g = (x) => ({ grades: [x] });
const params = {
  chart_bar: [
    Object.assign(g('G2'), { S: BAR_A, ask: 'one', q: 'Find how many children chose {a}.', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_A, ask: 'more', q: 'Find how many more children chose {a} than {b}.', fr: 'sentence', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_A, ask: 'total', q: 'Use the fruit chart. Find how many children are in the class.', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_AH, ask: 'one', q: 'The scale goes up in 2s. Find how many children chose {a}.', unit: 'children', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: BAR_A10, ask: 'one', q: 'Find how many points {a} got.', unit: 'points', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: BAR_A10, ask: 'most', q: 'Circle the day with the most children.', ch: 'list', nch: 3, af: 'pick1', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B, ask: 'one', q: 'How many children chose {a}?', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_B1, ask: 'more', q: 'How many more chose {a} than {b}?', unit: 'more', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B4, ask: 'fewer', q: 'How many fewer children chose {a} than {b}?', unit: 'fewer children', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B4, ask: 'sum', q: 'How many children chose {a} and {b} in all?', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B5, ask: 'one', q: 'How many children {a} to school?', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: BLOCK, ask: 'one', q: 'Find how many children chose a {a}.', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: BLOCK, ask: 'least', q: 'Circle the least popular pet.', ch: 'circle', af: 'pick1', hl: 0 }),
    Object.assign(g('G1'), { S: BLOCK, ask: 'sum', q: 'Find how many children chose a {a}, a {b} or a {c}. Write the number.', nm: [0, 1, 2], af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: Object.assign({}, BAR_B, { cats: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], full: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'] }), ask: 'sum', q: 'How many hours of sun on {a} and {b} in all?', nm: [0, 1], unit: 'hours', af: 'box', hl: 1 }),
    Object.assign(g('G3'), { S: Object.assign({}, BAR_B, { cats: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], full: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'] }), ask: 'more', q: 'How many more hours of sun on {a} than on {b}?', nm: [0, 1], unit: 'more hours', af: 'box', hl: 0 })
  ],
  chart_pict: [
    Object.assign(g('G2'), { S: PICT_T, ask: 'more', q: 'Find how many more {a} cars than {b} cars.', unit: 'more', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: PICT_STAR, ask: 'one', q: 'Find how many ice creams were sold on {a}.', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: PICT_STAR, ask: 'most', q: 'On which day were the most ice creams sold? Circle.', ch: 'circle', af: 'pick1', hl: 0 }),
    Object.assign(g('G1'), { S: PICT_1, ask: 'one', q: 'Find how many children chose {a}.', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: PICT_1, ask: 'sum', q: 'Find how many children chose {a} or {b}.', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: PICT_TRI, ask: 'most', q: 'Which lunch did the most teachers have? Circle.', ch: 'circle', af: 'pick1', hl: 0 }),
    Object.assign(g('G3'), { S: PICT_R4, ask: 'one', q: 'How many points did {a} score?', unit: 'points', af: 'box', hl: 1 }),
    Object.assign(g('G3'), { S: PICT_R4, ask: 'total', q: 'How many points did the 4 teams score in all?', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: PICT_R2, ask: 'one', q: 'How many books did {a} read?', unit: 'books', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: PICT_RC, ask: 'one', q: 'How many chose {a}?', unit: 'children', af: 'box', hl: 0 })
  ],
  chart_tally: [
    Object.assign(g('G1'), { S: { f: 'm', mh: 70, ms: 18, mg: 30, sw: 3.2 }, ask: 'count', q: 'Count the tally marks.', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: { f: 'm' }, ask: 'count', q: 'Count the tally marks.', af: 'box', hl: 1 }),
    Object.assign(g('G1'), { S: TALLY_T, ask: 'more', q: 'Find how many more {a}s than {b}s.', unit: 'more', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: TALLY_T, ask: 'more2', q: 'Are there more {a}s or {b}s? Circle.', ch: 'circle', af: 'pick1', hl: 0 })
  ]
};
const pages = [
  [[{ type: 'chart_bar', params: Object.assign({ grade: 'G2' }, params.chart_bar[0], { grades: undefined }) }], { count: 8, level: 'mixed' }],
  [[{ type: 'chart_pict', params: Object.assign({ grade: 'G2' }, params.chart_pict[0], { grades: undefined }) }, { type: 'chart_tally', params: { grade: 'G1', S: { f: 'm' }, ask: 'count', q: 'Count the tally marks.', af: 'box', hl: 0 } }], { count: 8, layout: 'sections' }]
];
pages.forEach((pg) => pg[0].forEach((it) => { delete it.params.grades; }));

// ---------------------------------------------------------- strand checks the shared runner calls (extra)
function extra(H) {
  const R = H.R;
  // Easier / Same / Harder: choices, boxes, a line, one step each; the Harder bar sits between two scale lines
  const P = Object.assign({ grade: 'G2' }, params.chart_bar[0]); delete P.grades;
  for (let s = 1; s <= 10; s++) {
    const e = R.generate('chart_bar', P, 'easier', s), m = R.generate('chart_bar', P, 'same', s), h = R.generate('chart_bar', P, 'harder', s);
    H.ok(e.choices && e.choices.items.length === 3 && !m.choices && m.boxes.length === 1 && h.line && h.line.accept.length >= 2, 'chart_bar: Easier choices, Same a box, Harder a line');
    H.ok(/The scale goes up in 2s\./.test(h.prompt) && /stroke-dasharray/.test(h.picture), 'chart_bar: Harder reads the scale in 2s, a bar between the lines');
    H.ok(m.frame === '[] children', 'chart_bar: Same keeps the printed words');
  }
  // the ladder core keeps all three answer forms
  const LD = require('../ladder.js');
  const c = LD.core('chart_bar', Object.assign({}, P, { tier: 1 }));
  H.ok(c.tiers.join() === '0,1,2' && c.at === 1, 'chart_bar: the ladder core is choices, boxes, line (' + c.tiers.join() + ')');
  // the lesson's colors and look are kept
  const q = R.generate('chart_bar', P, 'same', 3);
  H.ok(['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828'].every((c2) => q.picture.indexOf(c2) >= 0) && q.picture.indexOf('Our favorite fruit') >= 0, 'chart_bar: the lesson\'s colors and title');
  // the scale numbers do not block an answer that is on the scale, but a number elsewhere does
  H.ok(!noScale(q, "", H), 'chart_bar: the scale is not a leak');
}

module.exports = { strand: 'charts', strandId: 'statistics-data', solve, params, pages, leak, extra, readChart };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'charts'], { stdio: 'inherit' });
  process.exit(r.status);
}
