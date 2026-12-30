// Checker for the data types (lessons/regen/strands/data2.js): data_read, data_pick, data_claim, data_fill, data_draw, data_groups, data_key.
//   node lessons/regen/strands/data2_test.js [runs]     (runs lessons/regen/strands_test.js on this strand)
// Every answer is worked out here from the PICTURE and the words, never from the engine's values:
//   a table       its cells by row and column name; an empty cell comes from its row, its column or the total in the words
//   a line graph  each point's height against the scale numbers, its place against the labels at the bottom
//   other charts  charts_test.js readChart (bars against the scale, icons against the key, tally lines counted)
//   things        the drawn things counted one by one
// Then the question is read from the words: the names in it, and how many / more / in all / the most / when / true or false.
// A drawing's answer is read off its key picture, which must agree with the numbers the student page gives.
'use strict';
const CT = require('./charts_test.js');
const num = (s) => Number(String(s).replace(/,/g, ''));
const attrs = (tag) => { const o = {}; for (const m of tag.matchAll(/([\w:-]+)="([^"]*)"/g)) o[m[1]] = m[2]; return o; };
const un = (s) => s.replace(/&amp;/g, '&').replace(/&lt;/g, '<');
const sum = (a) => a.reduce((x, y) => x + y, 0);
const f = (v) => (Math.round(v * 100) / 100).toLocaleString('en-US');
const LONG = { mon: 'monday', tue: 'tuesday', wed: 'wednesday', thu: 'thursday', fri: 'friday', sat: 'saturday', sun: 'sunday', jan: 'january', feb: 'february', mar: 'march', apr: 'april', jun: 'june', jul: 'july', aug: 'august', sep: 'september', oct: 'october', nov: 'november', dec: 'december' };
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function texts(svg) { return [...String(svg).matchAll(/<text\b([^>]*)>([^<]*)<\/text>/g)].map((m) => ({ a: attrs(m[1]), w: un(m[2]) })); }
const label = (svg) => (/aria-label="([^"]*)"/.exec(svg) || [])[1] || '';
const things = (svg) => [...String(svg).matchAll(/data-obj="(\w+)"/g)].map((m) => m[1]);

// ---------------------------------------------------------- the picture as names and numbers: { rows, cols, V[r][c] (null: empty) }
function readTable(svg, H) {
  const T = texts(svg), rows = [], cols = [], V = [];
  T.forEach((t) => { if (t.a['data-row'] != null) rows[+t.a['data-row']] = t.w; if (t.a['data-col'] != null) cols[+t.a['data-col']] = t.w; });
  rows.forEach((r, i) => { V[i] = cols.map(() => null); });
  const L = {};
  T.forEach((t) => { if (t.a['data-at'] == null) return; const [r, c] = t.a['data-at'].split(',').map(Number); if (/^[\d,]+$/.test(t.w)) V[r][c] = num(t.w); else if (/^[a-z]$/.test(t.w)) L[t.w] = [r, c]; });
  const slots = []; for (const m of String(svg).matchAll(/<foreignObject\b([^>]*)>/g)) { const a = attrs(m[1]); if (a['data-at']) slots[+a['data-slot']] = a['data-at'].split(',').map(Number); }
  const given = V.map((r) => r.slice()), n = rows.length, m = cols.length, tr = n > 1 && rows[n - 1] === 'Total', tc = m > 1 && cols[m - 1] === 'Total';
  // empty cells from the totals, until nothing changes
  for (let go = true; go;) {
    go = false;
    const lines = [];
    if (tc) for (let r = 0; r < n; r++) lines.push(cols.map((_, c) => [r, c]));
    if (tr) for (let c = 0; c < m; c++) lines.push(rows.map((_, r) => [r, c]));
    lines.forEach((l) => {
      const e = l.filter(([r, c]) => V[r][c] == null); if (e.length !== 1) return;
      const parts = l.slice(0, -1), end = l[l.length - 1], isT = e[0] === end;
      const s = sum(parts.filter((x) => x !== e[0]).map(([r, c]) => V[r][c]));
      V[e[0][0]][e[0][1]] = isT ? s : V[end[0]][end[1]] - s; go = true;
    });
    if (!go) lines.forEach((l) => { const x = l.map(([r, c]) => V[r][c]); if (x.every((v) => v != null)) H.ok(sum(x.slice(0, -1)) === x[x.length - 1], 'data: a table adds up to its totals'); });
  }
  const nr = n - (tr ? 1 : 0), nc = m - (tc ? 1 : 0);
  return { k: 'table', rows: rows.slice(0, nr), cols: cols.slice(0, nc), V: V.slice(0, nr).map((r) => r.slice(0, nc)), all: V, given, L, slots, step: 1 };
}
function readLine(svg, H) {
  const T = texts(svg), sc = T.filter((t) => t.a['data-scale'] === '1').map((t) => ({ v: num(t.w), y: +t.a.y - 0.36 * t.a['font-size'] }));
  const p0 = sc[0], p1 = sc[sc.length - 1], per = (p1.v - p0.v) / (p1.y - p0.y), step = sc[1].v - sc[0].v;
  H.ok(sc.every((s) => Math.abs(p0.v + per * (s.y - p0.y) - s.v) < step * 0.02), 'data: the scale is even');
  const xs = T.filter((t) => t.a['data-x'] != null).map((t) => ({ w: t.w, x: +t.a.x }));
  const lines = [...svg.matchAll(/<polyline\b([^>]*data-line[^>]*)>/g)].map((m) => attrs(m[1])).map((a) => ({ col: a.stroke, pts: a.points.split(' ').map((q) => q.split(',').map(Number)) }));
  const ser = T.filter((t) => t.a['data-ser'] != null).map((t) => ({ w: t.w, col: t.a.fill }));
  const val = (y) => { const v = p0.v + per * (y - p0.y), q = Math.round(v / (step / 2)) * (step / 2); H.ok(Math.abs(v - q) < step * 0.06, 'data: every point is on a line or halfway'); return q; };
  const cols = lines.map((l) => (ser.length ? (ser.find((s) => s.col === l.col) || {}).w : ''));
  const V = xs.map((x) => lines.map((l) => { const p = l.pts.find((q) => Math.abs(q[0] - x.x) < 1); return p ? val(p[1]) : null; }));
  // the height of line 0 between two points
  const between = (x) => { const L = lines[0].pts, i = L.findIndex((q, j) => j && q[0] >= x - 0.5), a = L[i - 1], b = L[i]; const v = p0.v + per * (a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) - p0.y); return Math.round(v / (step / 8)) * (step / 8); };
  return { k: 'line', rows: xs.map((x) => x.w), cols, V, step, xs, between, minor: /#d5dde6/.test(svg), guide: /data-guide/.test(svg) };
}
// (a chart joined to its table has no name of its own: `as`)
function read(svg, H, as) {
  const l = as || label(svg);
  if (l === 'table') return readTable(svg, H);
  if (l === 'line graph') return readLine(svg, H);
  const c = CT.readChart({ picture: (as ? '<svg aria-label="' + as + '">' : '') + svg + (l === 'bar chart' ? '<!-- data-dbar="1": a bar may end halfway -->' : '') }, H);
  return { k: c.kind, rows: c.cats, cols: [''], V: c.vals.map((v) => [v]), step: c.k || c.step || 1, key: c.k, minor: /stroke-dasharray/.test(svg) };
}
// how hard the picture is: points between the lines, no light lines, a bigger scale, no dashed guide, bigger numbers
function hard(M) {
  const v = M.V.flat().filter((x) => x != null), mx = Math.max(...v);
  if (M.k === 'table' || M.k === 'tally' || M.k === 'block' || M.k === 'marks') return [mx];
  return [v.some((x) => Math.abs(x / M.step - Math.round(x / M.step)) > 1e-6) ? 1 : 0, M.minor ? 0 : 1, M.step, M.guide ? 0 : 1, mx];
}

// ---------------------------------------------------------- the words
// the names in a question, in order: { r: rows, c: columns }
function namesIn(M, q) {
  let s = ' ' + q.toLowerCase().replace(/[‘’]/g, "'") + ' ';
  const hits = [], numeric = M.k === 'line' && M.rows.every((r) => /^\d+$/.test(r));
  const cand = [];
  M.rows.forEach((w, i) => { if (!numeric) cand.push({ w: w.toLowerCase(), ax: 'r', i }); });
  M.cols.forEach((w, i) => { if (w) cand.push({ w: w.toLowerCase(), ax: 'c', i }); });
  cand.slice().forEach((c) => { if (LONG[c.w]) cand.push({ w: LONG[c.w], ax: c.ax, i: c.i }); if (/^\w+$/.test(c.w)) { cand.push({ w: c.w + 's', ax: c.ax, i: c.i }); cand.push({ w: c.w.replace(/y$/, 'ies'), ax: c.ax, i: c.i }); if (/s$/.test(c.w)) cand.push({ w: c.w.replace(/s$/, ''), ax: c.ax, i: c.i }); } });
  cand.sort((a, b) => b.w.length - a.w.length).forEach((c) => {
    const re = new RegExp("(?<![\\w-])" + esc(c.w) + "(?![\\w-])", 'g');
    s = s.replace(re, (m, at) => { hits.push({ ax: c.ax, i: c.i, at }); return '#'.repeat(m.length); });
  });
  if (numeric) {
    const t = s.replace(/\d[\d,]* ?(cm|m|km|°c|liters?|cars|beats)(?![\w])/g, (m) => '#'.repeat(m.length));
    const u = "(?:days?|weeks?|minutes?|hours?|years?|o'clock|months?)";
    const add = (n, at) => { const i = M.rows.indexOf(String(n)); if (i >= 0) hits.push({ ax: 'r', i, at }); };
    for (const m of t.matchAll(new RegExp(u + ' (\\d+)(?: to (?:' + u + ' )?(\\d+))?|(\\d+) ' + u, 'g'))) { if (m[1]) { add(m[1], m.index); if (m[2]) add(m[2], m.index + 1); } else add(m[3], m.index); }
  }
  hits.sort((a, b) => a.at - b.at);
  const uniq = (ax) => hits.filter((h) => h.ax === ax).map((h) => h.i).filter((x, i, a) => a.indexOf(x) === i);
  return { r: uniq('r'), c: uniq('c') };
}
const cell = (M, r, c) => M.V[r][c == null ? 0 : c];
const rowT = (M, r) => sum(M.V[r]), colT = (M, c) => sum(M.V.map((x) => x[c]));
// the amount a set of names stands for
function amount(M, r, c) { return r != null && c != null ? cell(M, r, c) : r != null ? rowT(M, r) : c != null ? colT(M, c) : sum(M.V.flat()); }
// what one question asks: [value] or [first number, second number, difference]
function answer(M, q, H) {
  const N = namesIn(M, q), Q = q.toLowerCase(), at = N.c.length ? N.c[0] : null, single = M.cols.length < 2;
  let m;
  if (/estimate/.test(Q)) {
    m = /(\d+) and a half/.exec(Q);
    const X = (w) => M.xs.find((x) => x.w === String(w)).x;
    if (m) return [M.between((X(m[1]) + X(+m[1] + 1)) / 2)];
    m = /(?:day|week|hour|minute|year) (\d+)\.?$/.exec(Q); return [M.between(X(m[1]))];
  }
  if ((m = /in which (?:year|day|week|month|hour|minute)\b.*?([\d,]+) ?(?:cm|m|km|°c)/.exec(Q))) { const h = M.V.map((r, i) => i).filter((i) => M.V[i][0] === num(m[1])); H.ok(h.length === 1, 'data_read: one point at that height'); return [Number(M.rows[h[0]])]; }
  if ((m = /count the \w+ when (\w+) is (above|below) ([\d,]+)/.exec(Q))) { const c = N.c[0]; return [M.V.filter((r) => (m[2] === 'above' ? r[c] > num(m[3]) : r[c] < num(m[3]))).length]; }
  // a cell nobody can read: the words give the total
  if (M.k === 'table' && M.V.some((r) => r.some((v) => v == null)) && /^\d|sold [\d,]+/.test(q)) {
    const tot = num((/([\d,]+)/.exec(q) || [0, 0])[1]), first = q.split(/\. /)[0], ask = q.slice(first.length), e = M.V.findIndex((r) => r[0] == null), br = /\(([^)]*)\)/.exec(first);
    const rng = br ? namesIn(M, br[1]).r : M.rows.map((_, i) => i);
    H.ok(namesIn(M, ask).r[0] === e && rng.indexOf(e) >= 0, 'data_read: the question asks for the empty cell');
    return [tot - sum(rng.filter((i) => i !== e).map((i) => M.V[i][0]))];
  }
  if (/\bmore\b|warmer|colder|fewer|\bless\b|\bfall\b|went up|\bgrow\b|\bgrew\b|went down/.test(Q)) {
    let a, b;
    if (N.r.length >= 2) { a = amount(M, N.r[0], single ? 0 : at); b = amount(M, N.r[1], single ? 0 : at); }
    else if (N.c.length >= 2) { a = amount(M, N.r.length ? N.r[0] : null, N.c[0]); b = amount(M, N.r.length ? N.r[0] : null, N.c[1]); }
    else throw new Error('two names: ' + q + ' ' + JSON.stringify(N));
    const neg = /colder|fewer|\bless\b|went up|\bgrow\b|\bgrew\b/.test(Q);
    if (neg) [a, b] = [b, a];
    H.ok(a > b, 'data_read: the first number is greater');
    return [a, b, a - b];
  }
  if (/in all|altogether|voted|in the table|on the 2/.test(Q) && !(N.r.length === 1 && single)) {
    if (N.r.length >= 2) return [sum(N.r.map((r) => amount(M, r, single ? 0 : at)))];
    return [amount(M, N.r.length ? N.r[0] : null, at)];
  }
  if (/^read the bar\.$/.test(Q) && M.rows.length === 1) return [M.V[0][0]];
  if (!N.r.length && !N.c.length) { if (/in all|altogether|voted|how many/.test(Q)) return [sum(M.V.flat())]; throw new Error('no names: ' + q); }
  return [amount(M, N.r.length ? N.r[0] : null, single ? null : at)];
}
// is a sentence about the picture true?
function truth(M, s, H) {
  const Q = s.toLowerCase(), N = namesIn(M, s), single = M.cols.length < 2, at = N.c.length ? N.c[0] : null;
  let m;
  if ((m = /^1 \w+ (?:stands for|=) (\d+)/.exec(Q))) return M.key === +m[1];
  if (/every (year|month|day|week)/.test(Q)) { const up = /taller|up|warmer|more/.test(Q); return M.cols.every((_, c) => M.V.every((r, i) => !i || (up ? r[c] > M.V[i - 1][c] : r[c] < M.V[i - 1][c]))); }
  if ((m = /^more .* together than /.exec(Q))) return amount(M, N.r[0], 0) + amount(M, N.r[1], 0) > amount(M, N.r[2], 0);
  if ((m = /([\d,]+) more\b.*\bthan\b/.exec(Q))) return amount(M, N.r[0], single ? 0 : at) - amount(M, N.r[1], single ? 0 : at) === num(m[1]);
  if (/\bthe (most|fewest|least)\b/.test(Q)) { const v = M.V.map((_, i) => rowT(M, i)); return v[N.r[0]] === (/most/.test(Q) ? Math.max(...v) : Math.min(...v)); }
  if ((m = /is (warmer|colder|hotter) than/.exec(Q))) { const d = cell(M, N.r[0], N.c[0]) - cell(M, N.r[0], N.c[1]); return m[1] === 'colder' ? d < 0 : d > 0; }
  // one amount: the number that is not the place on the axis
  let t = Q.replace(/\b(day|week|minute|hour|year)s? \d+/g, ' ').replace(/after \d+ (day|week|minute|hour|year)s?/g, ' ').replace(/\d+ o'clock/g, ' ');
  M.rows.concat(M.cols).forEach((w) => { if (/\d/.test(w) && w.length > 1) t = t.replace(w.toLowerCase(), ' '); });
  const n = t.match(/\d[\d,]*/g) || [];
  if (n.length !== 1) throw new Error('one number: ' + s);
  return amount(M, N.r.length ? N.r[0] : null, single ? 0 : at) === num(n[0]);
}

// ---------------------------------------------------------- the types
const solve = {};
solve.data_read = (p, H) => {
  const M = read(p.picture, H), qs = p.prompt.split('\n').filter((l) => /^\d\. /.test(l)).map((l) => l.replace(/^\d\. /, ''));
  let out = [];
  const fr = p.choices ? '' : p.frame;
  if (qs.length) qs.forEach((q, i) => { if (/on the 2 days/.test(q)) q = qs[i - 1].replace(/more.*?on/, 'on').replace('than', 'and').replace('?', ' in all?'); const a = answer(M, q, H); out.push(a[a.length - 1]); });
  else if (/^\w[\w ]*: \[\]/m.test(fr)) fr.split('\n').forEach((l) => out.push(answer(M, l.split(':')[0], H)[0]));
  else { const a = answer(M, p.prompt, H); out = /\[\] − \[\] = \[\]/.test(fr) ? a : [a[a.length - 1]]; }
  const s = { answer: out.map(f), score: [p.choices ? 0 : 1].concat(hard(M)) };
  if (p.choices) { s.right = p.choices.items.findIndex((t) => num((/[\d,]+/.exec(t) || [])[0]) === out[0]); s.answer = [p.choices.style === 'list' ? 'ABCD'[s.right] : p.choices.items[s.right]]; s.score[0] = 0; }
  return s;
};
solve.data_pick = (p, H) => {
  const M = read(p.picture, H), Q = p.prompt.toLowerCase(), it = p.choices ? p.choices.items : [], one = (l) => { const h = l.map((x, i) => (x ? i : -1)).filter((i) => i >= 0); H.ok(h.length === 1, 'data_pick: one right choice'); return h[0]; };
  const rowOf = (t) => { const n = namesIn(M, t).r; return n.length ? n[0] : M.rows.indexOf((/\d+/.exec(t) || [])[0]); };
  let right, m, gap = 0;
  if ((m = /more than ([\d,]+)/.exec(Q))) {
    const n = num(m[1]), fit = M.rows.filter((_, i) => M.V[i][0] > n), ring = [...p.meta.keyPicture.matchAll(/data-ring="([^"]*)"/g)].map((x) => un(x[1]));
    H.ok(fit.length > 1 && fit.length < M.rows.length && ring.join() === fit.join() && !/data-ring/.test(p.picture), 'data_pick: the key circles every one that fits');
    return { answer: [], key: fit.join(', '), score: hard(M) };
  }
  if (/^compare /.test(Q)) { const n = namesIn(M, p.prompt).r, a = M.V[n[0]][0], b = M.V[n[1]][0]; right = it.indexOf(a > b ? '>' : a < b ? '<' : '='); gap = Math.abs(a - b); }
  else if ((m = /which 2 \w+ make ([\d,]+)/.exec(Q))) { right = one(it.map((t) => sum(namesIn(M, t).r.map((i) => M.V[i][0])) === num(m[1]))); gap = null; }
  else if (!/winner/.test(Q) && (m = /([\d,]+) ?(?:°c|cm|m|km)/.exec(Q))) {
    const c = namesIn(M, p.prompt).c[0] || 0;
    H.ok(M.V.filter((r) => r[c] === num(m[1])).length === 1, 'data_pick: one point at that height');
    right = one(it.map((t) => M.V[rowOf(t)][c] === num(m[1]))); gap = null;
  } else {
    const v = it.map((t) => rowT(M, rowOf(t))), all = M.V.map((_, i) => rowT(M, i)), lo = /least|fewest|winner|coldest|smallest/.test(Q), best = lo ? Math.min(...all) : Math.max(...all);
    H.ok(lo || /most|hottest|greatest|tallest/.test(Q), 'data_pick: the words say most or least');
    right = one(v.map((x) => x === best));
    const s = v.slice().sort((a, b) => (lo ? a - b : b - a)); gap = Math.abs(s[0] - s[1]);
  }
  return { answer: [p.choices.style === 'list' ? 'ABCD'[right] : it[right]], right, score: gap == null ? hard(M) : [hard(M).length > 1 ? hard(M)[0] : 0, -gap] };
};
solve.data_claim = (p, H) => {
  const M = read(p.picture, H), sc = hard(M);
  if (p.choices.style === 'rows') { const a = p.choices.rows.map((r) => (truth(M, r.text, H) ? 'True' : 'False')); p.choices.rows.forEach((r, i) => H.ok(p.choices.items[r.right] === a[i], 'data_claim: each line is right')); return { answer: a, score: sc }; }
  const m = /“([^”]*)”/.exec(p.story || p.prompt), t = truth(M, m ? m[1] : p.prompt.replace(/ ?Circle True or False\./, ''), H), w = p.choices.items.indexOf('Yes') >= 0 ? (t ? 'Yes' : 'No') : t ? 'True' : 'False';
  return { answer: [w], right: p.choices.items.indexOf(w), score: sc };
};
const countOf = (l, rows) => rows.map((r) => l.filter((k) => k === r).length);
solve.data_fill = (p, H) => {
  const l = label(p.picture);
  if (l === 'pictures and a table') { const t = readTable(H.part(p.picture, 'chart'), H), n = countOf(things(H.part(p.picture, 'src')), t.rows); return { answer: n.map(String), score: [Math.max(...n)] }; }
  if (l === 'tally chart') { const M = read(p.picture, H), v = M.V.map((r) => r[0]); return { answer: v.map(String), score: [Math.max(...v)] }; }
  const M = readTable(p.picture, H), ask = [...p.frame.matchAll(/([a-z]) = \[\]/g)].map((m) => M.L[m[1]]), at = ask.length ? ask : M.slots;
  return { answer: at.map(([r, c]) => f(M.all[r][c])), score: [Math.max(...M.V.flat())] };
};
solve.data_draw = (p, H) => {
  const l = label(p.picture), key = p.meta.keyPicture;
  if (l === 'tally marks') { const n = +/\d+/.exec(p.prompt)[0], M = read(key, H); H.ok(M.V[0][0] === n && !/<line/.test(p.picture), 'data_draw: the key has that many marks'); return { answer: [], key: M.V[0][0] + ' tally marks', score: [n] }; }
  const two = /^pictures|^table/.test(l), own = l.replace(/^.* and (?:an? )?/, '');      // the source beside the chart, and the chart's own kind
  const K = read(two ? H.part(key, 'chart') : key, H, two ? own : ''), blank = two ? H.part(p.picture, 'chart') : p.picture, src = H.part(p.picture, 'src');
  H.ok(!two || H.part(key, 'src') === src, 'data_draw: the key keeps the numbers beside the chart');
  // the numbers the student page gives: a table, tally marks or things beside the chart, or the words
  const nums = {};
  if (/^pictures/.test(l)) countOf(things(src), K.rows).forEach((n, i) => { nums[i] = n; });
  else if (src) read(src, H, /<g data-part="row0"/.test(src) ? 'tally chart' : 'table').V.forEach((r, i) => { nums[i] = r[0]; });
  else {
    texts(p.picture).forEach((t) => { if (t.a['data-num'] != null) nums[+t.a['data-num']] = num(t.w); });
    if (/<g data-part="row0"/.test(p.picture)) K.rows.forEach((_, i) => { nums[i] = (H.part(p.picture, 'row' + i).match(/<line\b/g) || []).length; });
  }
  const say = p.prompt.replace(/The scale (?:goes up|counts) in \d+s\./, '').replace(/1 \w+ (?:=|stands for) \d+ [\w ]+\.?/, ''), nm = namesIn(K, say).r, sn = say.match(/\d+/g) || [];
  if (nm.length === 1 && sn.length === 1) { if (nums[nm[0]] != null) H.ok(nums[nm[0]] === +sn[0], 'data_draw: the words and the table agree'); nums[nm[0]] = +sn[0]; }
  if (/^Draw the bars: /.test(say)) { const list = say.slice(15).replace(/\.$/, '').split(', ').map((x) => x.split(' ')); H.ok(list.length === K.rows.length, 'data_draw: a number for every bar'); list.forEach(([w, n]) => { nums[K.rows.indexOf(w)] = +n; }); }
  const ask = nm.length && /\bfor\b|chose/.test(say) ? nm : K.rows.map((_, i) => i);
  H.ok(ask.every((i) => nums[i] === K.V[i][0]), 'data_draw: the key picture shows the numbers given');
  // nothing drawn yet where the student draws; the bars already there are the same in the key
  if (/tally chart$/.test(l)) H.ok(!/<line\b/.test(blank.replace(/<line[^>]*data-frame[^>]*>/g, '')), 'data_draw: no marks yet');
  else { const B = read(blank, H, two ? own : ''); ask.forEach((i) => H.ok(B.V[i][0] === 0, 'data_draw: nothing drawn yet')); B.V.forEach((r, i) => { if (ask.indexOf(i) < 0) H.ok(r[0] === K.V[i][0] || r[0] === 0, 'data_draw: the bars there stay'); }); }
  const k = /in (\d+)s\./.exec(p.prompt) || /(?:=|stands for) (\d+) /.exec(p.prompt); if (k && K.k !== 'tally') H.ok(K.step === +k[1], 'data_draw: the words say the scale or key of the picture');
  return { answer: [], key: ask.map((i) => K.rows[i] + (/\d/.test(K.rows[i]) ? ': ' : ' ') + f(K.V[i][0])).join(', '), score: hard(K) };
};
const many = (k) => (k === 'fish' || k === 'sheep' ? k : k + 's');
solve.data_groups = (p, H) => {
  const svg = p.picture, Q = p.prompt;
  if (/that is not an? /.test(Q)) {
    const w = /not an? (\w+)\./.exec(Q)[1], l = things(svg), o = l.filter((k) => k !== w), g = [...p.meta.keyPicture.matchAll(/data-ring="(\w+)"/g)].map((m) => m[1]);
    H.ok(o.length === 1 && g.join() === o.join() && !/data-ring/.test(svg) && /not an [aeiou]|not a [^aeiou]/.test(Q), 'data_groups: one is different, and the key circles it');
    return { answer: [], key: 'the ' + o[0], score: [l.length] };
  }
  if (/^Circle all the /.test(Q)) {
    const w = /all the (\w+)\./.exec(Q)[1], l = things(svg), n = l.filter((k) => many(k) === w).length, rings = [...p.meta.keyPicture.matchAll(/data-ring="(\w+)"/g)].map((m) => m[1]);
    H.ok(rings.length === n && rings.every((k) => many(k) === w) && !/data-ring/.test(svg), 'data_groups: every one is circled in the key');
    return { answer: [], key: 'the ' + n + ' ' + w, score: [l.length] };
  }
  if (/^Count each group\. Find/.test(Q)) {
    // the things in the tray, counted for each row of the table
    const tray = things(H.part(svg, 'src')), row = things(H.part(svg, 'tab')), n = row.map((k) => tray.filter((x) => x === k).length);
    H.ok(new Set(row).size === row.length && tray.every((k) => row.includes(k)) && n.every((x) => x > 0), 'data_groups: every thing has its row');
    return { answer: n.concat([sum(n)]).map(String), score: [Math.max(...n)] };
  }
  // each thing belongs to the hoop it stands in
  const hoops = [...svg.matchAll(/<ellipse cx="([\d.]+)"[^>]*rx="104"/g)].map((m) => +m[1]), names = texts(svg).filter((t) => +t.a.y < 40).map((t) => t.w), parts = svg.split(/<ellipse(?=[^>]*rx="104")/).slice(1).map(things);
  H.ok(hoops.length === names.length, 'data_groups: every group has its name');
  if (/wrong group/.test(Q)) {
    const odd = []; parts.forEach((l, i) => l.forEach((k) => { if (many(k) !== names[i]) odd.push('the ' + k + ' with the ' + names[i]); })); H.ok(odd.length === 1, 'data_groups: one thing is in the wrong group');
    const kp = p.meta.keyPicture.split(/<ellipse(?=[^>]*rx="104")/).slice(1), at = kp.findIndex((s) => /data-ring/.test(s)); H.ok(odd[0] === 'the ' + /data-ring="(\w+)"/.exec(kp[at])[1] + ' with the ' + names[at], 'data_groups: the key circles it');
    return { answer: [], key: odd[0], score: [things(svg).length] };
  }
  parts.forEach((l, i) => H.ok(l.every((k) => many(k) === names[i]), 'data_groups: everything matches its group'));
  const n = parts.map((l) => l.length);
  if (/fewer|more/.test(Q)) { const right = (n[0] > n[1]) === /more/.test(Q) ? 0 : 1; return { answer: [names[right]], right, score: [-Math.abs(n[0] - n[1])] }; }
  H.ok(false, 'data_groups: question not known'); return null;
};
solve.data_key = (p, H) => {
  let m = /^The data is ([\d, ]+) and (\d+)\./.exec(p.prompt);
  if (m) {
    // the best key: every number is a whole number of circles, and no row needs more than 12
    const d = m[1].split(', ').map(Number).concat([+m[2]]), ks = p.choices.items.map((t) => +/= (\d+)$/.exec(t)[1]), fit = ks.map((k) => d.every((x) => x % k === 0) && Math.max(...d) / k <= 12), right = fit.indexOf(true);
    H.ok(fit.filter(Boolean).length === 1, 'data_key: one best key');
    return { answer: ['ABCD'[right]], right, score: [Math.max(...d) / ks[right]] };
  }
  if (p.picture) {
    // the circles of each row, by their height against the names
    const T = texts(p.picture), C = [...p.picture.matchAll(/<circle\b([^>]*data-icon="1"[^>]*)>/g)].map((x) => attrs(x[1])), rows = T.filter((t) => t.a['data-label'] === '1').map((t) => ({ w: t.w, n: C.filter((c) => Math.abs(+c.cy - (+t.a.y - 9)) < 12).length })), key = T.find((t) => t.a['data-scale'] === '1').w;
    if ((m = /^(\w+) has (\d+) /.exec(p.prompt))) {
      const n = rows.find((r) => r.w === m[1]).n, right = p.choices.items.findIndex((t) => parseInt(t, 10) * n === +m[2]);
      H.ok(/^= \? /.test(key) && p.choices.items.filter((t) => parseInt(t, 10) * n === +m[2]).length === 1, 'data_key: one key fits, and it is not shown');
      return { answer: ['ABCD'[right]], right, score: [n] };
    }
    const k = +/stands for (\d+)/.exec(p.prompt)[1]; H.ok(key.indexOf('= ' + k + ' ') === 0, 'data_key: the words and the key agree');
    return { answer: [String(rows[0].n * k)], score: [rows[0].n] };
  }
  const n = p.prompt.match(/\d+/g).map(Number), v = n[2] / n[1];
  return { answer: [String(v)], score: [v] };
};

// ---------------------------------------------------------- answers on the student page: the numbers of a scale, a table or a name are there to read
const clean = (t) => String(t).replace(/<[^>]*>/g, ' ');
const leak = {
  // a difference may equal a number that is drawn; what may never show is the answer in the words
  data_read: (p, text, H) => { const s = solve.data_read(p, H).answer.map(num), w = clean(p.prompt + ' ' + p.frame).replace(/\b(day|week|minute|hour|year|Class|Grade)s? \d+\w?|\d+ (o'clock|days?|weeks?|minutes?|hours?|years?)|\d and a half|\b\d\. | 2 days/g, ' '), nn = (w.match(/\d[\d,]*/g) || []).map(num); return nn.indexOf(s[s.length - 1]) >= 0; },
  data_fill: (p, text, H) => { const M = label(p.picture) === 'table' ? readTable(p.picture, H) : null; return !!M && M.slots.some(([r, c]) => M.given[r][c] != null); },
  data_draw: () => false,          // the numbers to draw are given; the solver checks nothing is drawn yet
  data_groups: (p) => /data-ring/.test(p.picture),
  data_key: (p, text) => (clean(text).match(/\d+/g) || []).slice(1).indexOf(p.answerParts[0]) >= 0,
};

const params = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, 'data2_cases.json'), 'utf8'));
module.exports = { strand: 'data2', strandId: 'statistics-data', solve, params, pages: [], leak, read, answer };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'data2'], { stdio: 'inherit' });
  process.exit(r.status);
}
