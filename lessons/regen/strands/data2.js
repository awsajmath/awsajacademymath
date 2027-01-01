/* Elementary Math: Regenerate engine, data (Statistics and Data): tables, two-way tables, line graphs, charts to draw,
 * tally charts, groups to sort and count, and the key of a picture graph.
 *
 * Load after lessons/regen/regen.js and strands/charts.js (its drawings of bars, blocks, picture graphs and tally marks).
 * Types:
 *   data_read    read a table, a line graph or a chart and find a number: one value, how many more, a total, two questions   G1 to G5
 *   data_pick    circle the row, day, sign or pair that fits: the most, the least, when it was 25                              G1 to G5
 *   data_claim   a claim about the data: True or False, Yes or No, one line or three                                          G1 to G5
 *   data_fill    fill the empty cells of a table: missing numbers, totals, tally marks counted, pictures counted                G1 to G4
 *   data_draw    draw the bars, blocks, circles or tally marks (the teacher checks it against the finished picture)           G1 to G3
 *   data_groups  count each group and the total; more or fewer; the one in the wrong group; circle all the ...                PK, K
 *   data_key     1 circle = 10: how many circles show 30?                                                                     G2, G3
 *
 * params come from the lesson problem's own picture and words (strands/data2_params.py): S is the scene (the table's rows
 * and columns, the graph's scale, its colors), q the lesson's words with {a} {b} {c} for rows, {s} {t} for columns or
 * lines, {n} for a number, asks what to work out, M the biggest number the lesson shows, h: 1 when a value sits halfway.
 *
 * The ladder: the same picture and the same question at every level.
 *   a table        Easier: numbers with one digit fewer. Same: the lesson's size. Harder: one digit more (G1: to 30).
 *   a line graph   Easier: every point on a line of the scale, and a dashed line shows where to look. Same: the lesson's
 *                  scale. Harder: points halfway between two lines.
 *   bars, pictures Easier: short bars, every one on a line (whole icons). Same: the lesson's. Harder: halfway (half icons).
 *   which one      the top two are far apart, then closer, then as close as the picture can show.
 * Numbers that stand in the picture to be read (a table's cells, a scale) are marked data-tool / data-scale: they are not
 * a leaked answer. Solvers: data2_test.js.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('data2.js: load regen.js first');
  var CH = (root && root.RegenStrands && root.RegenStrands.charts) || (typeof require !== 'undefined' ? require('./charts.js') : null);
  if (!CH || !CH.util.draw) throw new Error('data2.js: load charts.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, D = CH.util.draw, T = D.T;
  var INK = '#222', FONT = 'font-family="Andika, sans-serif"', MINUS = '−', PAL = ['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828', '#8e44ad', '#f28c28'];
  var FULL = { mon: 'Monday', tue: 'Tuesday', wed: 'Wednesday', thu: 'Thursday', fri: 'Friday', sat: 'Saturday', sun: 'Sunday', jan: 'January', feb: 'February', mar: 'March',
    apr: 'April', jun: 'June', jul: 'July', aug: 'August', sep: 'September', oct: 'October', nov: 'November', dec: 'December' };

  function r1(x) { return Math.round(x * 10) / 10; }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function F(v) { return K.fmt(Math.round(v * 100) / 100); }
  function sum(xs) { return xs.reduce(function (a, b) { return a + b; }, 0); }
  function max(xs) { return Math.max.apply(null, xs); }
  function min(xs) { return Math.min.apply(null, xs); }
  function range(n) { var o = []; for (var i = 0; i < n; i++) o.push(i); return o; }
  function whole(x) { return Math.abs(x - Math.round(x)) < 1e-9; }
  function low(s) { return /^[A-Z][a-z]/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s; }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function wide(s, fs) { return String(s).length * fs * 0.58; }
  function single(u) { var m = { children: 'child', people: 'person' }; return m[u] || u.replace(/ies$/, 'y').replace(/([^s])s$/, '$1'); }
  function plural(u) { var m = { child: 'children', person: 'people', fish: 'fish', sheep: 'sheep', 'piece of fruit': 'pieces of fruit' }; return m[u] || (/s$/.test(u) || u === 'children' || u === 'people' ? u : u + 's'); }
  function unitFor(u, k) { return !u ? '' : k === 1 ? single(u) : plural(single(u)); }
  // 1 hour, 2 hours
  function tidy(s) {
    return s.replace(/\b(\d+) (hour|week|minute|vote|book|sticker|shell|car|point)s?\b(?! \d)/g, function (m, n, w) { return n + ' ' + w + (n === '1' ? '' : 's'); })
      .replace(/\b1 children\b/g, '1 child').replace(/  +/g, ' ').replace(/ \./g, '.').trim();
  }

  // ================================================================ the scene: names, sizes of numbers
  function fullName(rows, i) { var r = String(rows[i]); return r === 'Sun' && rows.indexOf('Sat') < 0 && rows.indexOf('Mon') < 0 ? r : FULL[r.toLowerCase()] || r; }    // Sun, Rain, Wind: the weather, not a day
  function rowName(S, i) { return fullName(S.rows, i); }
  // the lesson's words with the names, numbers and key of this problem
  function fill(q, P, nm, sm, x) {
    var S = P.S;
    x = x || {};
    return tidy(String(q || '').replace(/\{([abcd])(cap|low)?\}/g, function (m, k, c) { var s = String(rowName(S, nm['abcd'.indexOf(k)])); return c === 'low' ? low(s) : c === 'cap' ? cap(s) : s; })
      .replace(/\{([stuv])(cap|low)?\}/g, function (m, k, c) { var s = String(S.cols[sm['stuv'.indexOf(k)]]); return c === 'low' ? low(s) : c === 'cap' ? cap(s) : s; })
      .replace(/\{n\}/g, x.n == null ? '' : typeof x.n === 'string' ? x.n : F(x.n)).replace(/\{k\}/g, x.k == null ? '' : F(x.k)).replace(/\{unit\}/g, unitFor(S.unit, x.k))
      .replace(/\{list\}/g, x.list || '').replace(/\{both\}/g, x.both || '').replace(/\{things\}/g, x.things || ''));
  }
  // a harder scale for a lesson that already reads halfway: the next one a teacher would draw
  var NEXT = { 1: 2, 2: 10, 4: 10, 5: 20, 10: 20, 20: 50, 25: 50, 50: 100, 100: 200, 200: 500, 500: 2000, 1000: 2000 };
  function scaled(S) { return S.k !== 'table' && S.k !== 'tally' && S.k !== 'count'; }
  // the numbers a level uses: { vals: every value, need(V flat): does the set belong to this level, step, top, half }
  function level(P, z) {
    var S = P.S, M = P.M || 9, g = P.grade, out;
    if (!scaled(S)) {
      var lo, hi, mn;
      if (S.k === 'tally') { out = M <= 10 ? [[2, 5, 4], [3, 10, 7], [8, 19, 12]] : [[2, 9, 6], [6, 16, 11], [14, 27, 19]]; }
      else if (M < 10) out = [[1, Math.max(3, Math.floor(M / 2)), 2], [2, 9, Math.max(4, Math.floor(M / 2) + 1)], g === 'G1' || g === 'K' ? [6, 20, 12] : [11, 40, 21]];
      else if (g === 'G1') out = [[2, 9, 6], [3, Math.max(16, M), 11], [12, 30, Math.max(17, M + 1)]];
      else if (M < 100) out = [[2, 9, 6], [M < 20 ? 3 : 11, Math.max(M, 16), 11], g === 'G2' || g === 'G3' ? [15, 95, Math.max(40, M + 1)] : [101, 400, 200]];
      else out = [[10, 99, 40], [100, Math.max(M, 400), 130], [1000, 9000, 2000]];
      lo = out[z][0]; hi = out[z][1]; mn = out[z][2];
      return { vals: range(hi - lo + 1).map(function (i) { return i + lo; }), need: function (xs) { return max(xs) >= mn; }, z: z };
    }
    var step = S.kk || S.step, n = S.kk ? Math.max(S.rows.length === 1 ? 8 : 5, Math.min(8, Math.ceil(M / step))) : Math.max(S.rows.length === 1 && S.f !== 'k' ? 6 : 0, Math.round(S.top / S.step)), h = P.h ? 1 : 0, half, small = 0, big = 0, st = step;
    if (S.f === 'k') {                                                       // a block diagram: no half blocks, a taller one
      var tp = [Math.floor(S.top / 2), S.top, S.top + 5][z], t0 = z === 2 ? S.top + 5 : S.top;
      return { vals: range(tp).map(function (i) { return i + 1; }), step: S.step, top: t0, half: 0, n: t0, unit: 1, need: function (xs) { return max(xs) > [0, Math.floor(S.top / 2), S.top][z]; }, z: z };
    }
    // the light lines halfway are the lesson's help: Harder takes them away and keeps the scale
    if (h) { half = z ? 1 : 0; if (z === 2 && !(S.k === 'line' && S.minor)) st = S.k === 'line' && step === 2 ? 4 : NEXT[step] || step * 2; }
    else { half = z === 2 ? 1 : 0; if (z === 2 && step % 2) st = step * 2; small = z === 0 && S.k !== 'line'; big = z === 1 && S.k !== 'line'; }
    if (half && (st / 2) % 1) st = NEXT[st] || st * 2;
    if (st !== step && /°/.test(S.yl || '')) n = Math.ceil(S.top / st);    // a temperature stays one the weather can have
    var u = half ? st / 2 : st, cut = S.rows.length === 1 && S.k === 'bar' ? Math.floor(n / 2) : Math.min(n - 1, Math.max(4, Math.floor(n / 2))), vals = [];
    for (var v = u; v <= (small ? cut * st : n * st) + 1e-9; v += u) vals.push(v);
    if (/heart/i.test(S.yl || '')) vals = vals.filter(function (q) { return q >= 50; });         // a heart rate a person can have
    return { vals: vals, step: st, top: n * st, half: half, unit: u, n: n, z: z,
      need: function (xs) { return (!half || xs.some(function (x) { return !whole(x / st); })) && (!big || max(xs) > cut * st); } };
  }
  function on(L, v) { return whole(v / L.step); }

  // the values of the scene: V[row][column]
  function sample(r, P, L) {
    var S = P.S, n = S.rows.length, m = S.cols.length, V = S.rows.map(function () { return []; }), j, i;
    for (j = 0; j < m; j++) {
      var col = [];
      if (S.k === 'line') {
        if (S.dir) {
          for (i = 0; i < n; i++) col.push(pick(r, L.vals));
          if (L.vals.length > n || !P.hole && L.vals.length === n) col = shuffle(r, L.vals.slice()).slice(0, n);
          col.sort(function (a, b) { return S.dir > 0 ? a - b : b - a; });
          if (S.z && S.dir > 0) col[0] = 0;
        } else {                                                             // a smooth change from point to point
          var k = ri(r, 0, L.vals.length - 1), jump = L.half ? 4 : 2;
          for (i = 0; i < n; i++) { col.push(L.vals[k]); var d = 0; while (!d) d = ri(r, -jump, jump); k = k + d < 0 || k + d >= L.vals.length ? k - d : k + d; k = Math.max(0, Math.min(L.vals.length - 1, k)); }
        }
      } else {
        var pool = shuffle(r, L.vals.slice());
        for (i = 0; i < n; i++) col.push(pool.length >= n ? pool[i] : pick(r, L.vals));
      }
      for (i = 0; i < n; i++) V[i][j] = col[i];
    }
    if (S.k === 'line' && m === 2) {                                         // two lines that do not hide each other; Doha stays the warmer one
      if (S.over) V.forEach(function (q) { if (q[0] < q[1]) q.reverse(); });
      if (V.filter(function (q) { return q[0] === q[1]; }).length > 1) return sample(r, P, L);
    }
    return V;
  }
  function flatV(V) { return V.reduce(function (a, r) { return a.concat(r); }, []); }

  // ================================================================ what a question works out
  function rowSum(V, i) { return sum(V[i]); }
  function colSum(V, j) { return sum(V.map(function (r) { return r[j]; })); }
  function value(o, P, V, nm, sm, n) {
    var c = sm.length ? sm[0] : 0, a = nm[0], b = nm[1];
    switch (o) {
      case 'one': return V[a][c];
      case 'more': case 'fall': return V[a][c] - V[b][c];
      case 'less': case 'rise': return V[b][c] - V[a][c];
      case 'moreT': return rowSum(V, a) - rowSum(V, b);
      case 'moreS': return V[a][sm[0]] - V[a][sm[1]];
      case 'lessS': return V[a][sm[1]] - V[a][sm[0]];
      case 'moreC': return colSum(V, sm[0]) - colSum(V, sm[1]);
      case 'totR': return rowSum(V, a);
      case 'totC': return colSum(V, c);
      case 'total': return colSum(V, 0);
      case 'grand': return sum(flatV(V));
      case 'sum': return sum(nm.map(function (i) { return V[i][c]; }));
      case 'miss': case 'miss2': return V[a][0];
      case 'when': return Number(P.S.rows[a]);
      case 'est': return P.hole && P.hole.length ? (V[a - 1][c] + V[a + 1][c]) / 2 : (V[a][c] + V[a + 1][c]) / 2;
      case 'above': return V.filter(function (r) { return r[c] > n; }).length;
      case 'key': return P.kk;
    }
    throw new Error('data2: unknown question ' + o);
  }
  // the two numbers a difference compares, the bigger first
  function pairOf(o, V, nm, sm) {
    var c = sm.length ? sm[0] : 0, a = nm[0], b = nm[1], x, y;
    if (o === 'moreT') { x = rowSum(V, a); y = rowSum(V, b); }
    else if (o === 'moreS' || o === 'lessS') { x = V[a][sm[0]]; y = V[a][sm[1]]; }
    else if (o === 'moreC') { x = colSum(V, sm[0]); y = colSum(V, sm[1]); }
    else { x = V[a][c]; y = V[b][c]; }
    return [Math.max(x, y), Math.min(x, y)];
  }
  var DIFF = { more: 1, less: 1, rise: 1, fall: 1, moreT: 1, moreS: 1, lessS: 1, moreC: 1 };
  var ORDER = { rise: 1, fall: 1 };

  // ================================================================ drawing: tables
  // cells: text for every cell ("r,c", the totals row is r = n, the totals column c = m); o.slot: {"r,c": box index};
  // o.red: a lettered cell's color
  function drawTable(S, cell, o) {
    o = o || {};
    var n = S.rows.length + (S.tr ? 1 : 0), m = S.cols.length + (S.tc ? 1 : 0), fs = o.fs || 26, rh = o.rh || 54, b = '', i, j, x, y;
    var head = S.cols.concat(S.tc ? ['Total'] : []), side = S.rows.concat(S.tr ? ['Total'] : []);
    var w0 = Math.max(110, Math.round(max(side.concat([S.hd || '']).map(function (c) { return wide(c, fs); })) + 26)), ws = head.map(function (h, c) {
      var most = max(range(n).map(function (r) { return wide(cell(r, c), fs); }).concat([wide(h, fs)]));
      return Math.max(o.slot ? 112 : 96, Math.round(most + 26)); });
    var xs = [2 + w0]; ws.forEach(function (w) { xs.push(xs[xs.length - 1] + w); });
    var box = function (bx, by, bw, f) { return '<rect x="' + bx + '" y="' + by + '" width="' + bw + '" height="' + rh + '" fill="' + f + '" stroke="' + INK + '" stroke-width="2.2"/>'; };
    b += box(2, 2, w0, '#dcebfa') + (S.hd ? T(2 + w0 / 2, 2 + rh / 2 + fs * 0.36, S.hd, fs, { tool: 1 }) : '');
    head.forEach(function (h, c) { b += box(xs[c], 2, ws[c], '#dcebfa') + '<text data-col="' + c + '" x="' + r1(xs[c] + ws[c] / 2) + '" y="' + r1(2 + rh / 2 + fs * 0.36) + '" ' + FONT + ' font-size="' + fs + '" font-weight="700" fill="' + INK + '" text-anchor="middle" data-tool="1">' + esc(h) + '</text>'; });
    side.forEach(function (s, r) {
      y = 2 + (r + 1) * rh;
      b += box(2, y, w0, S.rf || 'white') + '<text data-row="' + r + '" x="' + r1(2 + w0 / 2) + '" y="' + r1(y + rh / 2 + fs * 0.36) + '" ' + FONT + ' font-size="' + fs + '" font-weight="700" fill="' + INK + '" text-anchor="middle" data-tool="1">' + esc(s) + '</text>';
      head.forEach(function (h, c) {
        var t = cell(r, c), k = r + ',' + c, sl = o.slot && o.slot[k] != null;
        b += box(xs[c], y, ws[c], 'white');
        if (sl) b += '<foreignObject data-slot="' + o.slot[k] + '" data-at="' + k + '" x="' + (xs[c] + 4) + '" y="' + (y + 3) + '" width="' + (ws[c] - 8) + '" height="' + (rh - 6) + '"></foreignObject>';
        else if (t !== '') b += '<text data-at="' + k + '" data-tool="1" x="' + r1(xs[c] + ws[c] / 2) + '" y="' + r1(y + rh / 2 + fs * 0.36) + '" ' + FONT + ' font-size="' + fs + '" font-weight="' + (/^[ab]$/.test(t) ? '700" fill="#d62828' : '400" fill="' + INK) + '" text-anchor="middle">' + esc(t) + '</text>';
      });
    });
    return D.svg(xs[xs.length - 1] + 4, 4 + (n + 1) * rh, b, 'table');
  }
  function cellOf(S, V) {
    var n = S.rows.length, m = S.cols.length;
    return function (r, c) { return r < n && c < m ? V[r][c] : r < n ? rowSum(V, r) : c < m ? colSum(V, c) : sum(flatV(V)); };
  }

  // ================================================================ drawing: line graphs
  // o: guide (the row a dashed line shows: up to the point and across), across (a value: across to the line), hole (a row with no point)
  function drawLine(S, V, L, o) {
    o = o || {};
    var fs = 25, n = S.rows.length, two = S.cols.length > 1, lw = wide(F(L.top), fs), x0 = Math.round((S.yl ? 45 : 8) + lw + 22), y0 = (S.title ? 40 : 14) + (two ? 36 : 0);
    var Wd = Math.max(360, Math.min(620, (n - 1) * 74)), Hd = Math.max(230, Math.min(330, L.n * 34)), gapx = Wd / (n - 1), b = '';
    var X = function (i) { return x0 + 14 + i * gapx; }, Y = function (v) { return y0 + Hd - Hd * v / L.top; }, R = X(n - 1) + 14, c2 = S.xc || INK, k;
    range(n).forEach(function (i) { b += '<line x1="' + r1(X(i)) + '" y1="' + y0 + '" x2="' + r1(X(i)) + '" y2="' + (y0 + Hd) + '" stroke="#b9c4d0" stroke-width="1.2"/>'; });
    for (k = 0; k <= L.n; k++) {
      var y = Y(k * L.step);
      if (S.minor && L.z < 2 && k < L.n) b += '<line x1="' + x0 + '" y1="' + r1(Y((k + 0.5) * L.step)) + '" x2="' + r1(R) + '" y2="' + r1(Y((k + 0.5) * L.step)) + '" stroke="#d5dde6" stroke-width="1.2"/>';
      b += '<line x1="' + (x0 - 7) + '" y1="' + r1(y) + '" x2="' + r1(R) + '" y2="' + r1(y) + '" stroke="#b9c4d0" stroke-width="1.6"/>' + T(x0 - 12, y + fs * 0.36, F(k * L.step), fs, { a: 'end', w: '400', scale: 1 });
    }
    var xw = max(S.rows.map(function (s) { return wide(s, fs); })), xf = xw > gapx - 4 ? Math.max(15, Math.floor(fs * (gapx - 4) / xw)) : fs;
    S.rows.forEach(function (s, i) { b += '<text data-x="' + i + '" x="' + r1(X(i)) + '" y="' + (y0 + Hd + 32) + '" ' + FONT + ' font-size="' + xf + '" font-weight="400" fill="' + INK + '" text-anchor="middle" data-tool="1">' + esc(s) + '</text>'; });
    b += '<path d="M' + x0 + ',' + (y0 - 8) + ' V' + (y0 + Hd) + ' H' + r1(R + 8) + '" fill="none" stroke="' + INK + '" stroke-width="2.8"/>';
    if (S.xl) b += T((x0 + R) / 2, y0 + Hd + 68, S.xl, fs).replace('fill="' + INK + '"', 'fill="' + c2 + '"');
    if (S.yl) { var yf = Math.min(fs, Math.floor((Hd + 40) / (String(S.yl).length * 0.6))); b += T(31, y0 + Hd / 2, S.yl, yf, { rot: 1 }).replace('fill="' + INK + '"', 'fill="' + (S.yc || INK) + '"'); }
    if (S.title) b += T((x0 + R) / 2, 26, S.title, fs + 1, { tool: 1 });
    if (o.guide != null) o.guide.forEach(function (g) { b += '<path data-guide="1" d="M' + r1(X(g[0])) + ',' + (y0 + Hd) + ' V' + r1(Y(V[g[0]][g[1] || 0])) + ' H' + x0 + '" fill="none" stroke="#e07b00" stroke-width="3" stroke-dasharray="7 5"/>'; });
    if (o.across != null) b += '<path data-guide="1" d="M' + x0 + ',' + r1(Y(o.across)) + ' H' + r1(R) + '" fill="none" stroke="#e07b00" stroke-width="3" stroke-dasharray="7 5"/>';
    S.cols.forEach(function (c, j) {
      var col = (S.ser[j] || {}).c || PAL[j], pts = range(n).filter(function (i) { return i !== o.hole; });
      b += '<polyline data-line="' + j + '" points="' + pts.map(function (i) { return r1(X(i)) + ',' + r1(Y(V[i][j])); }).join(' ') + '" fill="none" stroke="' + col + '" stroke-width="3.6"/>';
      pts.forEach(function (i) {
        var px = X(i), py = Y(V[i][j]);
        if (S.mk === 'x') b += '<path d="M' + r1(px - 7) + ',' + r1(py - 7) + ' L' + r1(px + 7) + ',' + r1(py + 7) + ' M' + r1(px - 7) + ',' + r1(py + 7) + ' L' + r1(px + 7) + ',' + r1(py - 7) + '" fill="none" stroke="' + col + '" stroke-width="3.2"/>';
        else b += '<circle cx="' + r1(px) + '" cy="' + r1(py) + '" r="6" fill="' + col + '"/>';
      });
      if (two) { var lx = x0 + 20 + j * Math.max(170, wide(S.cols[0], fs) + 80); b += '<line x1="' + r1(lx) + '" y1="' + (y0 - 24) + '" x2="' + r1(lx + 34) + '" y2="' + (y0 - 24) + '" stroke="' + col + '" stroke-width="4"/>' +
        '<text data-ser="' + j + '" x="' + r1(lx + 42) + '" y="' + (y0 - 15) + '" ' + FONT + ' font-size="' + fs + '" font-weight="700" fill="' + col + '" text-anchor="start" data-tool="1">' + esc(c) + '</text>'; }
    });
    return D.svg(R + 16, y0 + Hd + (S.xl ? 80 : 44), b, 'line graph');
  }
  // the scene's picture
  function chartS(S, L) {
    var Q = Object.assign({}, S, { cols: S.cs && S.cs[0] ? S.cs : undefined, cats: S.rows });
    if (S.kk) { Q.k = L.step; Q.unit = unitFor(S.unit, L.step); if (!Q.f) Q.f = 't'; if (S.cs && S.cs.length > 1) Q.cols = S.cs; }
    if (!S.col && S.kk) Q.col = '#f2c300';
    Q.s = Math.min(Q.s || 40, 44); Q.fs = Math.min(Q.fs || 26, 28); Q.cfs = Math.min(Q.cfs || Q.fs, 26);
    delete Q.rh; delete Q.lw;
    if (S.k === 'bar') { Q.fs = Math.min(Q.fs, 26); if (Q.yfs) Q.yfs = Math.min(Q.yfs, 26); }
    if (S.kk) Q.w = 0;
    return Q;
  }
  function drawScene(P, V, L, o) {
    var S = P.S, one = V.map(function (r) { return r[0]; });
    if (S.k === 'table') return drawTable(S, function (r, c) { var k = P.bl && P.bl.some(function (b) { return b[0] === r && b[1] === c; }); return k ? '?' : F(cellOf(S, V)(r, c)); });
    if (S.k === 'line') return drawLine(S, V, L, o);
    var Q = chartS(S, L), sc = { step: L.step, top: L.top, unit: L.unit, half: S.half && L.half && L.z < 2 ? 1 : 0 };
    if (S.k === 'bar') return D.bar(Q, S.rows, one, sc);
    if (S.k === 'pict') return D.pict(Q, S.rows, one, sc);
    if (S.k === 'tally') return D.tally(Q, S.rows, one);
    if (S.k === 'dbar') return D.dbar(Object.assign(Q, { step: L.step, top: L.top }), S.rows, [0, 1].map(function (j) { return V.map(function (r) { return r[j]; }); }), { keys: S.cols, cols: S.cs, minor: S.minor && L.z < 2 ? L.step / 2 : 0 });
    throw new Error('data2: no picture for ' + S.k);
  }

  // ================================================================ steps
  function nameCell(S, i, j) { return rowName(S, i) + (S.cols.length > 1 ? ', ' + S.cols[j] : ''); }
  function xWord(P, i) {                                                     // "day 3", "10 o'clock", "week 5" for a graph whose labels are numbers
    var S = P.S, r = S.rows[i], u = /day|week|year|minute|hour|clock|month/i.exec(S.xl || '');
    if (!/^\d/.test(r)) return rowName(S, i);
    return !u ? r : /clock/i.test(S.xl) ? r + " o'clock" : u[0].toLowerCase() + ' ' + r;
  }
  function readStep(P, L, V, i, j) {
    var S = P.S, v = V[i][j || 0], w = S.k === 'line' ? xWord(P, i) : rowName(S, i), who = w + (S.cols.length > 1 ? ', ' + S.cols[j || 0] : '');
    if (S.k === 'table') return { text: 'Find the ' + rowName(S, i) + ' row' + (S.cols.length > 1 ? ' and the ' + S.cols[j || 0] + ' column.' : '.'), change: who + ': ' + F(v), say: S.cols.length > 1 ? 'The number is where the row and the column meet.' : 'Go across the row to its number.' };
    if (S.k === 'tally') return { text: 'Count the marks for ' + w + ' in 5s.', change: who + ': ' + F(v), say: 'Each gate is 5. Then count on the single marks.' };
    if (S.k === 'pict') { var ic = v / L.step, f = Math.floor(ic + 1e-9), pt = ic - f; return { text: 'Count the icons for ' + w + '. Use the key.', change: who + ': ' + F(v), say: (f ? f + (f === 1 ? ' whole icon' : ' whole icons') : '') + (pt > 0.01 ? (f ? ' and ' : '') + 'half an icon' : '') + '. 1 icon is ' + L.step + '.' }; }
    if (S.k === 'line') return { text: 'Go up from ' + w + ' to the ' + (S.cols.length > 1 ? S.cols[j || 0] + ' ' : '') + 'line.', change: who + ': ' + F(v), say: on(L, v) ? 'Then go across to the scale.' : 'Then go across. It is halfway between ' + F(v - L.step / 2) + ' and ' + F(v + L.step / 2) + '.' };
    return { text: 'Read the ' + w + ' bar' + (S.cols.length > 1 ? ' for ' + S.cols[j || 0] : '') + '.', change: who + ': ' + F(v), say: S.f === 'k' ? 'Count the blocks, or read the scale.' : on(L, v) ? 'Go from the top of the bar across to the scale.' : 'The bar stops halfway between ' + F(v - L.step / 2) + ' and ' + F(v + L.step / 2) + '.' };
  }
  function addSay(xs) { return max(xs) > 9 ? 'Add the ones first, then the tens.' : 'Add them one at a time.'; }
  function totalStep(name, xs) { return { text: 'Add to find the ' + name + ' total.', change: xs.map(F).join(' + ') + ' = ' + F(sum(xs)), say: addSay(xs) }; }
  // the steps to work one question out, and its likely mistakes (each a number and what went wrong)
  function workOut(P, L, V, o, nm, sm, n, ans) {
    var S = P.S, c = sm.length ? sm[0] : 0, a = nm[0], b = nm[1], st = [], wr = [], N = S.rows.length, nb = a != null ? (a + 1 < N ? a + 1 : a - 1) : 0, line = S.k === 'line';
    var col = V.map(function (r) { return r[c]; });
    if (o === 'one') {
      st.push(readStep(P, L, V, a, c));
      if (V[nb]) wr.push([V[nb][c], line ? 'read the point next to it' : 'read the row next to it']);
      if (S.cols.length > 1) wr.unshift([V[a][1 - c > -1 && c < 2 ? 1 - c : 0], line ? 'read the other line' : 'read the wrong column']);
      if (S.kk) wr.push([Math.ceil(V[a][c] / L.step), 'counted the icons, did not use the key']);
      if (L.step) wr.push([V[a][c] + L.step, 'read one line too high']);
    } else if (o === 'when') {
      st.push({ text: 'Find ' + F(n) + ' on the scale. Go across.', change: F(n), say: 'Go across until you meet the line.' });
      st.push({ text: 'Go down to the bottom.', change: xWord(P, a), say: 'The label at the bottom is the answer.' });
      wr.push([Number(S.rows[nb]), 'stopped at the point next to it']);
    } else if (DIFF[o]) {
      var p = pairOf(o, V, nm, sm);
      if (o === 'moreT') { [a, b].forEach(function (i) { st.push(S.tc ? { text: 'Read the ' + rowName(S, i) + ' total.', change: rowName(S, i) + ': ' + F(rowSum(V, i)), say: 'Use the Total column.' } : totalStep(rowName(S, i), V[i])); }); wr.push([Math.abs(V[a][0] - V[b][0]), 'used only the ' + S.cols[0] + ' column']); }
      else if (o === 'moreC') sm.forEach(function (j) { st.push(totalStep(S.cols[j], V.map(function (r) { return r[j]; }))); });
      else if (o === 'moreS' || o === 'lessS') { st.push(readStep(P, L, V, a, sm[0])); st.push(readStep(P, L, V, a, sm[1])); }
      else { st.push(readStep(P, L, V, a, c)); st.push(readStep(P, L, V, b, c)); }
      st.push({ text: 'Find the difference. Subtract.', change: F(p[0]) + ' ' + MINUS + ' ' + F(p[1]) + ' = ' + F(p[0] - p[1]), say: 'The difference is the gap between the two numbers.' });
      wr.push([p[0] + p[1], 'added, not subtracted'], [p[0], 'read one number only']);
    } else if (o === 'totR') {
      if (S.tc) st.push({ text: 'Find the ' + rowName(S, a) + ' row.', change: V[a].map(F).join(' and '), say: 'All of the row, not one column.' });
      else st.push({ text: 'Find the ' + rowName(S, a) + ' row.', change: V[a].map(function (v, j) { return S.cols[j] + ' ' + F(v); }).join(', '), say: 'Use every number in the row.' });
      st.push({ text: 'Add the row.', change: V[a].map(F).join(' + ') + ' = ' + F(ans), say: addSay(V[a]) });
      wr.push([V[a][0], 'read one column only']);
    } else if (o === 'totC' || o === 'total' || o === 'grand') {
      if (o === 'grand') { V.forEach(function (r, i) { if (st.length < 4) st.push(totalStep(rowName(S, i), r)); }); st.push({ text: 'Add all the rows.', change: V.map(function (r, i) { return F(rowSum(V, i)); }).join(' + ') + ' = ' + F(ans), say: 'Count every number once.' }); }
      else {
        st.push({ text: S.cols.length > 1 ? 'Find the ' + S.cols[c] + (line ? ' line.' : ' column.') : 'Read every row.', change: col.map(F).join(', '), say: 'Use every number once.' });
        st.push({ text: 'Add them all.', change: col.map(F).join(' + ') + ' = ' + F(ans), say: addSay(col) });
      }
      wr.push([ans - (o === 'grand' ? V[N - 1][0] : col[N - 1]), 'missed the last number']);
    } else if (o === 'sum') {
      nm.forEach(function (i) { st.push(readStep(P, L, V, i, c)); });
      var xs = nm.map(function (i) { return V[i][c]; });
      st.push({ text: 'Add them.', change: xs.map(F).join(' + ') + ' = ' + F(ans), say: addSay(xs) });
      wr.push([Math.abs(xs[0] - xs[1]), 'subtracted, not added']);
    } else if (o === 'miss' || o === 'miss2') {
      var rest = (o === 'miss' ? range(N).filter(function (i) { return i !== a; }) : [b]).map(function (i) { return V[i][0]; });
      if (rest.length > 1) st.push({ text: 'Add the numbers you know.', change: rest.map(F).join(' + ') + ' = ' + F(sum(rest)), say: addSay(rest) });
      else st.push({ text: 'Find the number you know.', change: rowName(S, b) + ': ' + F(rest[0]), say: 'It is in the table.' });
      st.push({ text: 'Subtract from the total.', change: F(n) + ' ' + MINUS + ' ' + F(sum(rest)) + ' = ' + F(ans), say: 'The total take away the part you know is the missing part.' });
      wr.push([n + sum(rest), 'added, not subtracted']);
    } else if (o === 'est') {
      var hl = P.hole && P.hole.length, i0 = hl ? a - 1 : a, i1 = a + 1, x = V[i0][c], y = V[i1][c];
      st.push({ text: 'Read the points on each side.', change: xWord(P, i0) + ': ' + F(x) + ', ' + xWord(P, i1) + ': ' + F(y), say: 'The answer is between these two.' });
      st.push({ text: 'Find halfway between them.', change: 'halfway between ' + F(min([x, y])) + ' and ' + F(max([x, y])) + ' is ' + F(ans), say: 'It is an estimate: there is no point there.' });
      wr.push([x, 'read the point before'], [y, 'read the point after']);
    } else if (o === 'above') {
      st.push({ text: 'Find ' + F(n) + ' on the scale. Go across.', change: 'above ' + F(n), say: 'Look at the points higher than this line.' });
      st.push({ text: 'Count the points above it.', change: V.map(function (r, i) { return r[c] > n ? rowName(S, i) : ''; }).filter(Boolean).join(', ') + ': ' + F(ans), say: 'A point on the line is not above it.' });
      wr.push([V.filter(function (r) { return r[c] >= n; }).length, 'counted a point on the line'], [N - ans, 'counted the points below']);
    }
    return { steps: st, wrong: wr.filter(function (w) { return w[0] > 0 && whole(w[0]) && Math.abs(w[0] - ans) > 1e-9; }) };
  }

  // ---------------------------------------------------------------- rows and columns a new problem names
  function pickNames(r, P, k, ord) {
    if (P.fix) return P.fix.slice();
    var N = P.S.rows.length, ids = shuffle(r, range(N)).slice(0, k);
    return ord ? ids.sort(function (a, b) { return a - b; }) : ids;
  }
  function pickCols(r, P, k) { return shuffle(r, range(P.S.cols.length)).slice(0, k); }
  function tiers3() { return [{ z: 0 }, { z: 1 }, { z: 2 }].map(function (t) { return Object.assign({ simple: 1 }, t); }); }
  function def(o) { return Object.assign({ defaults: {}, tiers: tiers3, defaultTier: function () { return 1; }, ownOrder: true }, o); }
  function tries(name, n, f) { for (var i = 0; i < n; i++) { var g = f(); if (g) return g; } throw new Error(name + ': no values'); }
  var TAB = { k: 'table', hd: 'Day', rows: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday'], cols: ['Books'], tr: 0, tc: 0, rf: '#e9f2fb', fs: 26 };
  function norm(P, d) { return Object.assign({}, P && P.S ? {} : d, P); }

  // ================================================================ data_read
  Regen.register('data_read', def({
    label: 'Read a table or a graph', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    pick: function (r, t, P0) {
      var P = norm(P0, { S: TAB, M: 30, q: 'Find the books on {a}.', asks: [{ o: 'one', u: 'books' }], nn: 1, ns: 0 }), S = P.S, L = level(P, t.z), A = P.asks, line = S.k === 'line';
      return tries('data_read', 6000, function () {
        var V = sample(r, P, L), o0 = A[0].o;
        if (!L.need(flatV(V))) return null;
        var hole = P.hole && P.hole.length ? P.hole[0] : null;
        var nm = pickNames(r, P, o0 === 'when' ? 1 : P.nn != null ? P.nn : 1, ORDER[o0]), sm = pickCols(r, P, P.ns || 0), n = null;
        if (o0 === 'est') nm = [hole != null ? hole : ri(r, 0, S.rows.length - 2)];
        else if (hole != null && nm.indexOf(hole) >= 0) return null;
        if (P.bl && !/^miss/.test(o0) && nm.some(function (i) { return P.bl.some(function (b) { return b[0] === i; }); })) return null;    // never asks for an empty cell
        var c = sm.length ? sm[0] : 0;
        if (o0 === 'when') { n = V[nm[0]][c]; if (V.filter(function (x) { return x[c] === n; }).length !== 1) return null; }
        if (o0 === 'miss') n = colSum(V, 0);
        if (o0 === 'miss2') n = V[nm[0]][0] + V[nm[1]][0];
        if (o0 === 'above') { n = L.step * ri(r, 1, L.n - 1); if (V.every(function (x) { return x[c] !== n; })) return null; }
        // halfway levels: the asked value itself is the halfway one
        if (L.half && scaled(S) && o0 !== 'est' && o0 !== 'above' && nm.length && !nm.some(function (i) { return !on(L, V[i][c]) || (sm[1] != null && !on(L, V[i][sm[1]])); })) return null;
        var res = [];
        for (var i = 0; i < A.length; i++) {
          var ids = A[i].a ? A[i].a.map(function (x) { return nm[x]; }) : nm, a = value(A[i].o, P, V, ids, sm, n);
          if (!whole(a) || a <= 0 && A[i].o !== 'when') return null;
          if (a === 1 && /s$|children|people/.test(A[i].u || '')) return null;
          if (A[i].o === 'one' && ids.length && V.some(function (x, k) { return k !== ids[0] && Math.abs(k - ids[0]) < 2 && x[c] === a; }) && !S.dir) return null;
          if (A[i].o === 'grand' && a > 999999) return null;
          res.push(a);
        }
        if (o0 === 'est') {
          var hl = hole != null, x = V[hl ? nm[0] - 1 : nm[0]][c], y = V[nm[0] + 1][c], d = Math.abs(x - y) / L.step, mid = on(L, res[0]);
          if (hl) V[nm[0]][c] = (x + y) / 2;
          if (t.z === 0 ? !(on(L, x) && on(L, y) && d === 2) : t.z === 1 ? !(on(L, x) && on(L, y) && !mid && (d === 1 || hl && d === 3)) : !(!on(L, x) && !on(L, y) && d > 0 && d <= 2)) return null;
        }
        return { t: t, V: V, nm: nm, sm: sm, n: n };
      });
    },
    build: function (v, P0) {
      var P = norm(P0, { S: TAB, M: 30, q: 'Find the books on {a}.', asks: [{ o: 'one', u: 'books' }], nn: 1, ns: 0 }), S = P.S, L = level(P, v.t.z), V = v.V, A = P.asks, nm = v.nm, sm = v.sm, c = sm.length ? sm[0] : 0;
      var o0 = A[0].o, dr = {}, hole = P.hole && P.hole.length ? P.hole[0] : null;
      if (hole != null) dr.hole = hole;
      if (S.k === 'line' && v.t.z === 0) {
        if (o0 === 'when' || o0 === 'above') dr.across = v.n;
        else if (o0 === 'est') dr.guide = [[hole != null ? nm[0] - 1 : nm[0], c], [nm[0] + 1, c]];
        else if (o0 === 'moreS' || o0 === 'lessS') dr.guide = [[nm[0], sm[0]], [nm[0], sm[1]]];
        else dr.guide = nm.map(function (i) { return [i, c]; });
      }
      var steps = [], ans = [], frame = [], say = [], wrong = [];
      A.forEach(function (k, i) {
        var ids = k.a ? k.a.map(function (x) { return nm[x]; }) : nm, a = value(k.o, P, V, ids, sm, v.n), w = workOut(P, L, V, k.o, ids, sm, v.n, a), u = fill(k.u || '', P, nm, sm), pre = k.pre ? fill(k.pre, P, nm, sm) + ' ' : '';
        steps = steps.concat(w.steps); wrong = wrong.concat(w.wrong.map(function (x) { return [x[0], x[1], a]; }));
        if (k.fr === 's') { var p = pairOf(k.o, V, ids, sm); frame.push('[] ' + MINUS + ' [] = []' + (u ? ' ' + u : '')); ans.push(F(p[0]), F(p[1]), F(a)); say.push(F(p[0]) + ' ' + MINUS + ' ' + F(p[1]) + ' = ' + F(a)); }
        else { frame.push((A.length > 1 && !k.pre ? (i + 1) + '. ' : '') + pre + '[]' + (u ? ' ' + u : '')); ans.push(F(a)); say.push((A.length > 1 && !k.pre ? (i + 1) + '. ' : '') + pre + F(a) + (u ? ' ' + u : '')); }
      });
      var core = { prompt: fill(P.q, P, nm, sm, { n: v.n }), picture: drawScene(P, V, L, dr), meta: { max: max(flatV(V)) } };
      var last = say[say.length - 1];
      steps = steps.filter(function (s, i) { return !steps.some(function (q, j) { return j < i && q.change === s.change; }); });
      if (steps.length > 5) steps = steps.filter(function (s, i) { return i >= steps.length - 5; });
      if (P.abc) {
        var a0 = value(o0, P, V, nm, sm, v.n), its = [[F(a0), '']], more = wrong.concat([[a0 + 10, 'made a mistake with the tens'], [a0 + 1, 'counted one too many'], [a0 + 2, 'counted two too many']]);
        more.forEach(function (w) { var s = F(w[0]); if (its.length < 3 && !its.some(function (x) { return x[0] === s; })) its.push([s, w[1]]); });
        var od = shuffle(K.mulberry(Math.round(a0 * 31 + sum(flatV(V)))), [0, 1, 2]);
        core.choices = { style: 'list', items: od.map(function (i) { return its[i][0]; }), right: od.indexOf(0), why: od.map(function (i) { return its[i][1]; }) };
        core.ans = [F(a0)]; core.prompt += ' Circle.';
        steps.push({ text: 'Circle the answer.', change: F(a0), say: 'The answer is ' + F(a0) + '.' });
      } else {
        core.frame = frame.join('\n'); core.ans = ans;
        if (ans.length > 1 || A[0].pre) core.meta.answerText = say.join(', ');
        steps.push({ text: ans.length > 1 ? 'Write the answers.' : 'Write the answer.', change: A.length > 1 ? say.join(', ') : last, say: 'Check it with the picture again.' });
      }
      core.steps = steps;
      var bad = wrong.filter(function (w) { return ans.indexOf(F(w[0])) < 0; })[0];
      core.mistake = bad ? F(bad[0]) + ' = ' + bad[1] + '.' : 'Read each number again.';
      return core;
    }
  }));

  // ================================================================ data_pick
  function gapUnits(P, L) { return scaled(P.S) ? (L.half ? L.step / 2 : L.unit) : 1; }
  Regen.register('data_pick', def({
    label: 'Circle the one that fits', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    pick: function (r, t, P0) {
      var P = norm(P0, { S: TAB, M: 30, q: 'Circle the day with the most books.', ask: 'most', ch: 'list', ns: 0 }), S = P.S, A = P.ask, z = t.z;
      // the gap between the closest two: far apart, closer, then as close as the picture can show
      var byGap = A === 'most' || A === 'least' || A === 'sign', L = level(byGap ? Object.assign({}, P, { h: 0 }) : P, byGap ? (scaled(S) ? (z === 2 && S.f !== 'k' ? 2 : 1) : 1) : z), sc = scaled(S);
      return tries('data_pick', 8000, function () {
        var V = sample(r, P, L), sm = pickCols(r, P, P.ns || 0), c = sm.length ? sm[0] : 0;
        if (!byGap && !L.need(flatV(V))) return null;
        if (A === 'all') {                                                   // two or more fit, one does not; from Same on one stands exactly on the number
          var xs = flatV(V), nn = pick(r, xs.filter(whole)), up = xs.filter(function (x) { return x > nn; }).length;
          return up < 2 || up === xs.length || nn < 2 && t.z || nn < 1 ? null : { t: t, V: V, nm: [], sm: [], n: nn, L: L.z };
        }
        var tot = V.map(function (x) { return S.cols.length > 1 && !sm.length ? sum(x) : x[c]; }), id = range(S.rows.length);
        if (byGap) {
          var d;
          if (A === 'sign') { var nm = pickNames(r, P, 2); d = Math.abs(tot[nm[0]] - tot[nm[1]]); }
          else { id.sort(function (a, b) { return A === 'most' ? tot[b] - tot[a] : tot[a] - tot[b]; }); d = Math.abs(tot[id[0]] - tot[id[1]]); }
          if (sc ? (z === 0 ? d < 2 * L.step : z === 1 ? Math.abs(d - (S.f === 'k' ? 1 : L.step)) > 1e-9 : S.f === 'k' ? d !== 1 || max(tot) < S.top - 1 : Math.abs(d - L.step / 2) > 1e-9)
            : z === 0 ? d < Math.max(4, Math.min(6, P.M / 4)) : z === 1 ? d < 2 || d > 3 : d !== 1) return null;
          if (sc && S.f === 'k' && z === 1 && (d !== 2)) { if (d < 2 || d > 2) return null; }
          return { t: t, V: V, nm: A === 'sign' ? nm : [id[0]], sm: sm, id: id, L: L.z };
        }
        if (A === 'when') {
          var i = ri(r, 0, S.rows.length - 1), n = V[i][c];
          if (V.filter(function (x) { return x[c] === n; }).length !== 1 || (L.half && on(L, n))) return null;
          return { t: t, V: V, nm: [i], sm: sm, n: n, L: L.z };
        }
        // a pair with a total: 3 pairs of the rows, only one with it
        var p = shuffle(r, id).slice(0, 3), prs = [[p[0], p[1]], [p[2], p[1]], [p[0], p[2]]], ss = prs.map(function (q) { return tot[q[0]] + tot[q[1]]; });
        if (ss[0] === ss[1] || ss[0] === ss[2] || !whole(ss[0]) || (L.half && on(L, tot[p[0]]) && on(L, tot[p[1]]))) return null;
        return { t: t, V: V, nm: p, sm: sm, prs: prs, n: ss[0], L: L.z, w: ri(r, 0, 2) };
      });
    },
    build: function (v, P0) {
      var P = norm(P0, { S: TAB, M: 30, q: 'Circle the day with the most books.', ask: 'most', ch: 'list', ns: 0 }), S = P.S, A = P.ask, V = v.V, sm = v.sm, c = sm.length ? sm[0] : 0;
      var byGap = A === 'most' || A === 'least' || A === 'sign', L = level(byGap ? Object.assign({}, P, { h: 0 }) : P, v.L), steps = [], items, right, why, mistake;
      var both = S.cols.length > 1 && !sm.length, tot = V.map(function (x) { return both ? sum(x) : x[c]; }), dr = {};
      if (A === 'when' && v.t.z === 0 && S.k === 'line') dr.across = v.n;
      if (A === 'all') {
        var pic0 = drawScene(P, V, L, dr), fit = range(S.rows.length).filter(function (i) { return tot[i] > v.n; }), said = fit.map(function (i) { return S.rows[i]; }).join(', '), i0 = 0;
        var ringed = pic0.replace(/<text\b[^>]*data-label="1"[^>]*>([^<]*)<\/text>/g, function (m, w) {
          var i = i0++, x = +/ x="([-\d.]+)"/.exec(m)[1], y = +/ y="([-\d.]+)"/.exec(m)[1], fs = +/font-size="([\d.]+)"/.exec(m)[1];
          return m + (fit.indexOf(i) < 0 ? '' : '<ellipse data-ring="' + w + '" cx="' + x + '" cy="' + r1(y - fs * 0.33) + '" rx="' + r1(wide(w, fs) / 2 + 9) + '" ry="' + r1(fs * 0.58) + '" fill="none" stroke="#d62828" stroke-width="4"/>');
        });
        var same = range(S.rows.length).filter(function (i) { return tot[i] === v.n; });
        return { prompt: fill(P.q, P, [], [], { n: v.n }), picture: pic0, ans: [], mistake: same.length ? S.rows[same[0]] + ' = ' + F(v.n) + ' is not more than ' + F(v.n) + '.' : 'One missed: check every one.',
          steps: [{ text: 'Read each one.', change: S.rows.map(function (w, i) { return w + ' ' + F(tot[i]); }).join(', '), say: 'Go one by one, so none is missed.' }, { text: 'Which numbers are more than ' + F(v.n) + '?', change: fit.map(function (i) { return F(tot[i]); }).join(', '), say: F(v.n) + ' is not more than ' + F(v.n) + '.' }, { text: 'Circle the names on the chart.', change: said, say: 'Count the circles: ' + fit.length + '.' }],
          meta: { max: max(tot), check: 'teacher', keyPicture: ringed, checkNote: 'Teacher check: ' + said + (fit.length === 1 ? ' is' : ' are') + ' circled.', answerText: said } };
      }
      if (A === 'sign') {
        var a = v.nm[0], b = v.nm[1], x = tot[a], y = tot[b];
        items = ['>', '<', '=']; right = x > y ? 0 : 1;
        why = items.map(function (s, i) { return i === right ? '' : s === '=' ? F(x) + ' and ' + F(y) + ' are not equal' : F(x) + ' is ' + (x > y ? 'greater' : 'less') + ' than ' + F(y); });
        steps = [readStep(P, L, V, a, c), readStep(P, L, V, b, c), { text: 'Compare the numbers. Circle the sign.', change: F(x) + ' ' + items[right] + ' ' + F(y), say: 'The open side of the sign faces the greater number.' }];
        mistake = items[1 - right] + ' = turned the sign around.';
      } else if (A === 'pair') {
        var od = [v.w, (v.w + 1) % 3, (v.w + 2) % 3], nms = v.prs.map(function (q) { return rowName(S, q[0]) + ' and ' + rowName(S, q[1]); }), tt = v.prs.map(function (q) { return F(tot[q[0]]) + ' + ' + F(tot[q[1]]) + ' = ' + F(tot[q[0]] + tot[q[1]]); });
        items = od.map(function (i) { return nms[i]; }); right = od.indexOf(0); why = od.map(function (i) { return i ? tt[i] : ''; });
        steps = [{ text: 'Read each bar.', change: v.nm.map(function (i) { return rowName(S, i) + ' ' + F(tot[i]); }).join(', '), say: 'Go across to the scale.' },
          { text: 'Add the pairs.', change: tt[1] + ', ' + tt[2], say: 'These two pairs do not make ' + F(v.n) + '.' }, { text: 'Circle the pair that makes ' + F(v.n) + '.', change: tt[0] + ': ' + nms[0], say: 'Only one pair fits.' }];
        mistake = nms[1] + ' = ' + tt[1] + ', not ' + F(v.n) + '.';
      } else {
        var R = v.nm[0], ids = range(S.rows.length);
        var close = ids.filter(function (i) { return i !== R; }).sort(function (p, q) { return Math.abs(tot[p] - tot[R]) - Math.abs(tot[q] - tot[R]); });
        ids = [R].concat(close.slice(0, 3)).sort(function (p, q) { return p - q; });
        items = ids.map(function (i) { return S.k === 'line' && /clock/.test(S.xl || '') ? S.rows[i] + " o'clock" : S.k === 'line' ? xWord(P, i) === rowName(S, i) ? S.rows[i] : xWord(P, i) : String(S.rows[i]); });
        right = ids.indexOf(R);
        if (A === 'when') {
          why = ids.map(function (i) { return i === R ? '' : 'it was ' + F(tot[i]) + ' then'; });
          steps = [{ text: 'Find ' + F(v.n) + ' on the scale. Go across.', change: F(v.n), say: on(L, v.n) ? 'Go across until you meet the ' + (sm.length ? S.cols[c] + ' ' : '') + 'line.' : 'It is halfway between ' + F(v.n - L.step / 2) + ' and ' + F(v.n + L.step / 2) + '.' },
            { text: 'Go down to the bottom.', change: items[right], say: 'The label under the point is the answer.' }, { text: 'Circle the answer.', change: items[right], say: 'Check the other points: they are not at ' + F(v.n) + '.' }];
        } else {
          var most = A === 'most', s2 = close[0];
          why = ids.map(function (i) { return i === R ? '' : F(tot[i]) + ' is ' + (most ? 'less' : 'greater') + ' than ' + F(tot[R]); });
          if (both) ids.slice(0, 4).forEach(function (i) { steps.push(totalStep(rowName(S, i), V[i])); });
          else steps.push({ text: P.race ? 'The winner has the smallest time.' : most ? 'Look for the greatest number.' : 'Look for the smallest number.', change: S.k === 'line' ? 'the ' + (most ? 'highest' : 'lowest') + ' point' : ids.map(function (i) { return S.rows[i] + ' ' + F(tot[i]); }).join(', '), say: P.race ? 'A smaller time is faster.' : 'Compare the numbers one by one.' });
          steps.push({ text: 'Compare the closest two.', change: F(tot[R]) + (most ? ' > ' : ' < ') + F(tot[s2]), say: 'They are close, so check them again.' });
          steps.push({ text: 'Circle the answer.', change: items[right], say: 'It has the ' + (most ? 'most.' : 'least.') });
        }
        var w0 = ids.indexOf(close[0]);
        mistake = items[w0] + ' = ' + why[w0] + '.';
      }
      return { prompt: fill(P.q, P, v.nm, sm, { n: v.n }), picture: drawScene(P, V, L, dr), choices: { style: P.ch || 'circle', items: items, right: right, why: why }, ans: [items[right]], steps: steps, mistake: mistake, meta: { max: max(flatV(V)) } };
    }
  }));

  // ================================================================ data_claim
  var CLAIM = { S: TAB, M: 30, who: 'Tiny', cl: [{ q: '{n} books on {a}.', o: 'one', nm: 1, ns: 0 }], tf: 'True', tail: 'Circle True or False.' };
  function oneClaim(r, P, L, V, c, truth) {
    var S = P.S, nm = pickNames(r, P, c.nm, ORDER[c.o]), sm = pickCols(r, P, c.ns), x, y;
    var ck = sm.length ? sm[0] : 0;
    if (c.o === 'cmpS') { x = V[nm[0]][sm[0]]; y = V[nm[0]][sm[1]]; if (x === y || (x > y) !== truth) return null; return { nm: nm, sm: sm, tr: truth }; }
    if (c.o === 'isMost') { var m = max(V.map(function (q) { return q[0]; })), is = V[nm[0]][0] === m; if (is !== truth || V.filter(function (q) { return q[0] === m; }).length > 1) return null; return { nm: nm, sm: sm, tr: truth }; }
    if (c.o === 'sumgt') { x = V[nm[0]][0] + V[nm[1]][0]; y = V[nm[2]][0]; if (x === y || !whole(x) || (x > y) !== truth) return null; return { nm: nm, sm: sm, tr: truth }; }
    var a = value(c.o, Object.assign({ kk: L.step }, P), V, nm, sm, null);
    if (!whole(a) || a <= 0) return null;
    if (c.o === 'more' && a === 1) return null;
    if (truth) return { nm: nm, sm: sm, tr: true, n: a };
    // a false claim is a real mistake: the next row, one column only, a line too high, added
    var w = c.o === 'key' ? [[1, 'did not read the key'], [2, 'did not read the key'], [5, 'did not read the key'], [10, 'did not read the key']] : workOut(P, L, V, c.o, nm, sm, null, a).wrong;
    if (scaled(S) && c.o !== 'key') w = w.concat([[a - (L.unit || 1), 'read the scale one step too low'], [a + (L.unit || 1), 'read the scale one step too high']]);
    w = w.filter(function (q) { return q[0] !== a && q[0] > 0 && whole(q[0]); });
    if (!w.length) return null;
    var k = pick(r, w);
    return { nm: nm, sm: sm, tr: false, n: k[0], why: k[1] };
  }
  function claimText(P, L, c, v) {
    var k = Object.assign({}, P);
    return cap(c.o === 'key' ? tidy(c.q.replace('{n}', F(v.n)).replace('{unit}', unitFor(P.S.unit, v.n))) : fill(c.q, k, v.nm, v.sm, { n: v.n }));
  }
  function truthOf(P, L, V, c, v) {                                          // the true numbers behind a claim, and what is wrong with a false one
    var S = P.S, a, st;
    if (c.o === 'cmpS') { a = v.sm.map(function (j) { return S.cols[j] + ' ' + F(V[v.nm[0]][j]); }).join(', '); return { st: [readStep(P, L, V, v.nm[0], v.sm[0]), readStep(P, L, V, v.nm[0], v.sm[1])], right: a, why: a }; }
    if (c.o === 'isMost') { var i = range(S.rows.length).sort(function (p, q) { return V[q][0] - V[p][0]; })[0]; a = rowName(S, i) + ' has the most: ' + F(V[i][0]); return { st: [{ text: 'Find the greatest number.', change: a, say: 'Compare every row.' }], right: a, why: a }; }
    if (c.o === 'sumgt') { var x = V[v.nm[0]][0], y = V[v.nm[1]][0], z = V[v.nm[2]][0]; a = F(x) + ' + ' + F(y) + ' = ' + F(x + y) + ', and ' + rowName(S, v.nm[2]) + ' is ' + F(z); return { st: [readStep(P, L, V, v.nm[0], 0), readStep(P, L, V, v.nm[1], 0), { text: 'Add. Compare with ' + rowName(S, v.nm[2]) + '.', change: a, say: 'Which one is greater?' }], right: a, why: a }; }
    if (c.o === 'key') { a = '1 ' + S.sym + ' = ' + L.step + ' ' + unitFor(S.unit, L.step); return { st: [{ text: 'Read the key.', change: a, say: 'The key tells what one icon stands for.' }], right: a, why: 'the key says ' + a }; }
    a = value(c.o, P, V, v.nm, v.sm, null); st = workOut(P, L, V, c.o, v.nm, v.sm, null, a).steps;
    return { st: st, right: 'it is ' + F(a), why: F(v.n || 0) + ' comes from: ' + (v.why || 'read it wrong') + '; it is ' + F(a) };
  }
  Regen.register('data_claim', def({
    label: 'True or False about the data', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    pick: function (r, t, P0) {
      var P = norm(P0, CLAIM), L = level(P, t.z), cl = P.cl;
      return tries('data_claim', 6000, function () {
        var V = sample(r, P, L), xs = [], seen = {};
        if (!L.need(flatV(V))) return null;
        if (cl.length === 1) { var x = oneClaim(r, P, L, V, cl[0], r() < 0.5); return x && (!(L.half && scaled(P.S)) || cl[0].o === 'key' || x.nm.some(function (i) { return !on(L, V[i][x.sm[0] || 0]); }) || !x.nm.length) ? { t: t, V: V, xs: [x] } : null; }
        var truth = shuffle(r, [true, false, r() < 0.5]);
        for (var k = 0; k < 3; k++) {
          var c = cl[k % cl.length], y = null;
          for (var j = 0; j < 12 && !y; j++) y = oneClaim(r, P, L, V, c, truth[k]);
          if (!y) return null;
          var s = claimText(P, L, c, y);
          if (seen[s]) return null;
          seen[s] = 1; xs.push(y);
        }
        return { t: t, V: V, xs: xs };
      });
    },
    build: function (v, P0) {
      var P = norm(P0, CLAIM), S = P.S, L = level(P, v.t.z), V = v.V, cl = P.cl, items = P.tf === 'Yes' ? ['Yes', 'No'] : ['True', 'False'], dr = {};
      var T3 = v.xs.map(function (x, k) { return truthOf(P, L, V, cl[k % cl.length], x); }), tx = v.xs.map(function (x, k) { return claimText(P, L, cl[k % cl.length], x); });
      if (S.k === 'line' && v.t.z === 0) dr.guide = v.xs.slice(0, 1).filter(function (x) { return x.nm.length; }).map(function (x) { return [x.nm[0], x.sm[0] || 0]; });
      var core = { picture: drawScene(P, V, L, dr), meta: { max: max(flatV(V)) } };
      if (cl.length === 1) {
        var R = v.xs[0].tr ? 0 : 1, a = items[R];
        if (P.who) { core.story = 'Tiny says: “' + tx[0] + '”'; core.prompt = fill(P.tail, P, [], []).replace(/\{\w+\}/g, ''); } else core.prompt = tx[0] + ' ' + P.tail;
        core.choices = { style: 'circle', items: items, right: R, why: items.map(function (s, i) { return i === R ? '' : R ? T3[0].why : T3[0].right + ', so it is right'; }) };
        core.ans = [a];
        core.steps = T3[0].st.slice(-4).concat([{ text: 'Compare with the words.', change: T3[0].right, say: R ? 'The words do not match the picture.' : 'The words match the picture.' }, { text: 'Circle ' + items.join(' or ') + '.', change: a, say: 'The answer is ' + a + '.' }]);
        core.mistake = items[1 - R] + ' = ' + core.choices.why[1 - R] + '.';
      } else {
        var rows = v.xs.map(function (x, k) { return { text: tx[k], right: x.tr ? 0 : 1, why: x.tr ? '' : T3[k].why }; });
        core.prompt = P.q; core.frame = '';
        core.choices = { style: 'rows', items: items, rows: rows }; core.ans = rows.map(function (x) { return items[x.right]; });
        core.steps = rows.map(function (x, k) { return { text: 'Check line ' + (k + 1) + ' in the picture.', change: T3[k].right + ', so ' + items[x.right], say: 'Read it, then compare it with the words.' }; })
          .concat([{ text: 'Circle ' + items.join(' or ') + ' on each line.', change: core.ans.map(function (s, i) { return (i + 1) + ' ' + s; }).join(', '), say: 'Check each line on its own.' }]);
        core.mistake = rows.map(function (x, k) { return x.right ? (k + 1) + ': ' + x.why + '.' : ''; }).filter(Boolean).join(' ');
        delete core.frame;
      }
      return core;
    }
  }));

  // ================================================================ data_fill
  // pictures to count: scattered in rows, mixed
  var THINGS = ['apple', 'banana', 'fish', 'bird', 'duck', 'frog', 'car', 'ball', 'star', 'flower', 'sheep', 'cow', 'shell', 'cookie', 'orange', 'camel'];
  function many(k) { return { fish: 'fish', sheep: 'sheep', strawberry: 'strawberries' }[k] || k + 's'; }
  function shapeOf(kind, x, y, s, col) {
    if (kind === 'square' || kind === 'triangle' || kind === 'circle' || kind === 'star') return '<g data-obj="' + kind + '">' + D.sym(kind, x, y, s, col, 1).replace(' data-icon="1"', '') + '</g>';
    var o = Regen.drawObj(kind, x, y, s, 1);
    return /data-obj=/.test(o) ? o : '<g data-obj="' + kind + '">' + o + '</g>';
  }
  var SCOL = { square: '#2f6fd1', triangle: '#f2c300', circle: '#d62828', star: '#3f9b3a' };
  function drawable(k) { return SCOL[k] || THINGS.indexOf(k) >= 0; }
  function kindsFor(S) {                                                     // the lesson's own things when the engine can draw them
    var used = {}, pool = /animal|pet/i.test([S.hd, S.unit].join(' ')) ? ['duck', 'frog', 'fish', 'bird', 'sheep', 'cow', 'camel'] : THINGS; S.rows.forEach(function (k) { if (drawable(k)) used[k] = 1; });
    return S.rows.map(function (k) { if (drawable(k)) return k; var j = pool.filter(function (x) { return !used[x]; })[0]; used[j] = 1; return j; });
  }
  function strip(kinds, ns, seed, W) {
    var all = []; kinds.forEach(function (k, i) { for (var j = 0; j < ns[i]; j++) all.push(k); });
    all = shuffle(K.mulberry(seed), all);
    var s = 42, per = Math.max(6, Math.min(10, Math.floor((W - 16) / (s + 8)))), rows = Math.ceil(all.length / per), b = '';
    b += '<rect x="2" y="2" width="' + (per * (s + 8) + 16) + '" height="' + (rows * (s + 8) + 12) + '" rx="10" fill="white" stroke="#9aa7b4" stroke-width="2"/>';
    all.forEach(function (k, i) { b += shapeOf(k, 10 + (i % per + 0.5) * (s + 8), 8 + (Math.floor(i / per) + 0.5) * (s + 8), s - 4, SCOL[k]); });
    return { b: b, w: per * (s + 8) + 20, h: rows * (s + 8) + 18 };
  }
  function sizeOf(svg) { var m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(svg); return [+m[1], +m[2]]; }
  // two pictures as one: a above b (or side by side), each in its own named part
  function join(a, b, label, side) {
    var A = sizeOf(a), B = sizeOf(b), put = function (s, x, y, z, nm) { return '<g data-part="' + nm + '">' + s.replace(/^<svg [^>]*>/, '<svg x="' + r1(x) + '" y="' + r1(y) + '" width="' + z[0] + '" height="' + z[1] + '" viewBox="0 0 ' + z[0] + ' ' + z[1] + '">') + '</g>'; };
    if (side) { var h = Math.max(A[1], B[1]); return D.svg(A[0] + 24 + B[0], h, put(a, 0, 0, A, 'src') + put(b, A[0] + 24, 0, B, 'chart'), label); }
    var w = Math.max(A[0], B[0]);
    return D.svg(w, A[1] + 18 + B[1], put(a, (w - A[0]) / 2, 0, A, 'src') + put(b, (w - B[0]) / 2, A[1] + 18, B, 'chart'), label);
  }
  function gates(n) { var g = Math.floor(n / 5), l = n % 5; return (g ? g + (g === 1 ? ' gate' : ' gates') + ' of 5' + (l ? ', and ' + l + ' more.' : '.') : l + (l === 1 ? ' single mark.' : ' single marks.')); }
  function countLevel(z) { return [[1, 3, 2], [3, 6, 4], [5, 9, 7]][z]; }
  function sampleIn(r, n, L) { var pool = shuffle(r, range(L[1] - L[0] + 1).map(function (i) { return i + L[0]; })), xs = range(n).map(function (i) { return pool[i % pool.length]; }); return max(xs) >= L[2] ? xs : null; }
  var TWO = { k: 'table', hd: '', rows: ['Football', 'Tennis'], cols: ['Boys', 'Girls'], tr: 0, tc: 1, rf: 'white', fs: 26 };
  // fill the blanks one at a time: the row or column with only one empty cell
  function deduce(S, V, bl) {
    var n = S.rows.length, m = S.cols.length, C = cellOf(S, V), left = bl.map(function (b) { return b.join(','); }), out = [], guard = 0;
    while (left.length && guard++ < 20) {
      var hit = null;
      for (var q = 0; q < left.length && !hit; q++) {
        var p = left[q].split(',').map(Number), ln = [];
        if (S.tc && (p[0] < n || S.tr)) ln.push(range(m + 1).map(function (c) { return [p[0], c]; }));
        if (S.tr && (p[1] < m || S.tc)) ln.push(range(n + 1).map(function (r) { return [r, p[1]]; }));
        ln.forEach(function (L) {
          if (hit || L.filter(function (x) { return left.indexOf(x.join(',')) >= 0; }).length !== 1) return;
          var parts = L.slice(0, -1), end = L[L.length - 1], isT = end[0] === p[0] && end[1] === p[1], v = C(p[0], p[1]);
          var oth = parts.filter(function (x) { return !(x[0] === p[0] && x[1] === p[1]); }).map(function (x) { return C(x[0], x[1]); });
          hit = { at: left[q], v: v, row: L[0][0] === p[0] && L[1][0] === p[0], tot: isT, ch: isT ? oth.map(F).join(' + ') + ' = ' + F(v) : F(C(end[0], end[1])) + ' ' + MINUS + ' ' + (oth.length > 1 ? F(sum(oth)) : F(oth[0])) + ' = ' + F(v) };
        });
      }
      if (!hit) return null;
      out.push(hit); left = left.filter(function (x) { return x !== hit.at; });
    }
    return left.length ? null : out;
  }
  Regen.register('data_fill', def({
    label: 'Fill in the table', grades: ['G1', 'G2', 'G3', 'G4'],
    pick: function (r, t, P0) {
      var P = norm(P0, { S: TWO, M: 14, q: 'Find the totals.', bl: [[0, 2], [1, 2]] }), S = P.S;
      return tries('data_fill', 3000, function () {
        if (P.kind === 'count') { var xs = sampleIn(r, S.rows.length, countLevel(t.z)); return xs ? { t: t, xs: xs, seed: Math.floor(r() * 1e6) } : null; }
        var L = level(P, t.z), V;
        if (P.kind === 'tally') { V = shuffle(r, L.vals.slice()).slice(0, S.rows.length); return L.need(V) ? { t: t, xs: V } : null; }
        V = sample(r, P, L);
        if (!L.need(flatV(V)) || !deduce(S, V, P.bl)) return null;
        return { t: t, V: V, one: P.nm && P.bl.length === 1 ? ri(r, 0, S.rows.length - 1) : null };
      });
    },
    build: function (v, P0) {
      var P = norm(P0, { S: TWO, M: 14, q: 'Find the totals.', bl: [[0, 2], [1, 2]] }), S = P.S, pic, steps = [], ans, mistake, slot = {};
      if (P.kind === 'count' || P.kind === 'tally') {
        var kinds = P.kind === 'count' ? kindsFor(S) : S.rows, Q = { hd: S.hd, rows: kinds, cols: [S.th || 'Total'], rf: 'white' };
        kinds.forEach(function (k, i) { slot[i + ',0'] = i; });
        ans = v.xs.map(F);
        if (P.kind === 'count') {
          var st0 = strip(kinds, v.xs, v.seed, 460);
          pic = join(D.svg(st0.w, st0.h, st0.b, 'pictures'), drawTable(Q, function () { return ''; }, { slot: slot, rh: 60 }), 'pictures and a table');
        } else pic = drawTallyTable(S, v.xs, slot);
        kinds.forEach(function (k, i) { if (steps.length < 5) steps.push(P.kind === 'count' ? { text: 'Count each ' + k + '. Mark it as you count.', change: k + ': ' + v.xs[i], say: 'Touch and count, so none is counted twice.' } : { text: 'Count the marks for ' + k + ' in 5s.', change: k + ': ' + v.xs[i], say: gates(v.xs[i]) }); });
        steps.push({ text: 'Write the totals.', change: ans.join(', '), say: 'One number in each row.' });
        var g = v.xs[0];
        mistake = P.kind === 'count' ? (g + 1) + ' for ' + kinds[0] + ' = counted one twice.' : v.xs.some(function (x) { return x >= 5; }) ? 'A gate counted as 4: a gate is 5.' : 'One mark missed.';
        return { prompt: P.q, picture: pic, ans: ans, frame: '', steps: steps, mistake: mistake, meta: { slots: ans.length, max: max(v.xs), answerText: kinds.map(function (k, i) { return k + ' ' + v.xs[i]; }).join(', ') } };
      }
      var V = v.V, bl = P.bl, nm = P.nm || [];
      if (v.one != null) { nm = [v.one]; bl = [[v.one, bl[0][1]]]; }
      var C = cellOf(S, V), let_ = P.let || {}, val = {}, D2, need = P.let ? bl.filter(function (b) { return (P.ask || ['a']).indexOf(let_[b.join(',')]) >= 0; }) : bl;
      // a letter the question does not ask for gets a step only when the asked one needs it
      D2 = deduce(S, V, need.concat(bl.filter(function (b) { return need.indexOf(b) < 0; })));
      if (P.let) { var lastN = 0; D2.forEach(function (h, i) { if (need.some(function (b) { return b.join(',') === h.at; })) lastN = i; }); D2 = D2.slice(0, lastN + 1); }
      bl.forEach(function (b) { val[b.join(',')] = C(b[0], b[1]); });
      var q = fill(P.q, P, nm, []);
      D2.slice(0, 5).forEach(function (h) {
        steps.push({ text: let_[h.at] ? 'Find ' + let_[h.at] + '. Use its ' + (h.row ? 'row.' : 'column.') : (h.tot ? 'Add the ' : 'Look at the ') + (h.row ? 'row: ' + S.rows.concat(['Total'])[+h.at.split(',')[0]] : 'column: ' + S.cols.concat(['Total'])[+h.at.split(',')[1]]) + '.', change: h.ch, say: h.tot ? 'The total is all the parts together.' : 'The total take away the part you know.' });
      });
      var bad = D2[0], wrongN = null, m0 = /^([\d,]+) (\+|−) ([\d,]+) = /.exec(bad.ch);
      if (m0) wrongN = m0[2] === '+' ? Math.abs(Number(m0[1].replace(/,/g, '')) - Number(m0[3].replace(/,/g, ''))) : Number(m0[1].replace(/,/g, '')) + Number(m0[3].replace(/,/g, ''));
      mistake = wrongN ? F(wrongN) + ' = ' + (bad.tot ? 'subtracted, not added.' : 'added, not subtracted.') : 'Add every number in the row.';
      if (P.let) {
        var ask = P.ask || ['a'], at = {}; Object.keys(let_).forEach(function (k) { at[let_[k]] = val[k]; });
        ans = ask.map(function (l) { return F(at[l]); });
        var txt = ask.map(function (l) { return l + ' = ' + F(at[l]); }).join(', ');
        steps.push({ text: 'Write the answer.', change: txt, say: 'Check: each row and column adds up to its total.' });
        return { prompt: q, picture: drawTable(S, function (r, c) { return let_[r + ',' + c] || F(C(r, c)); }), frame: ask.map(function (l) { return l + ' = []'; }).join('\n'), ans: ans, steps: steps.slice(-6), mistake: mistake, meta: { max: max(flatV(V)), answerText: txt } };
      }
      bl.forEach(function (b, i) { slot[b.join(',')] = i; });
      ans = bl.map(function (b) { return F(C(b[0], b[1])); });
      steps.push({ text: 'Write the numbers in the table.', change: ans.join(', '), say: 'Check: each row' + (S.tr ? ' and column' : '') + ' adds up to its total.' });
      return { prompt: q, picture: drawTable(S, function (r, c) { return F(C(r, c)); }, { slot: slot, rh: 60 }), frame: '', ans: ans, steps: steps, mistake: mistake,
        meta: { slots: ans.length, max: max(flatV(V)), answerText: bl.map(function (b) { return S.rows.concat(['Total'])[b[0]] + ', ' + S.cols.concat(['Total'])[b[1]] + ': ' + F(C(b[0], b[1])); }).join('; ') } };
    }
  }));
  // a tally chart with an empty Total column
  function drawTallyTable(S, xs, slot) {
    var fs = 26, rh = 60, w0 = Math.max(120, Math.round(max(S.rows.concat([S.hd || '']).map(function (c) { return wide(c, fs); })) + 24)), mw = max(xs.map(function (x) { return D.marks(x, 34, 11, 17, 0, 0, 3.2).w; })), w1 = Math.max(150, Math.round(mw + 36)), w2 = 112, b = '';
    var hd = [S.hd || '', 'Tally', S.th || 'Total'], xx = [2, 2 + w0, 2 + w0 + w1], ww = [w0, w1, w2], box = function (x, y, w, f) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + rh + '" fill="' + f + '" stroke="' + INK + '" stroke-width="2.2"/>'; };
    hd.forEach(function (h, i) { b += box(xx[i], 2, ww[i], '#dcebfa') + T(xx[i] + ww[i] / 2, 2 + rh / 2 + fs * 0.36, h, fs, { tool: 1 }); });
    S.rows.forEach(function (c, i) {
      var y = 2 + (i + 1) * rh;
      b += box(xx[0], y, w0, 'white') + T(xx[0] + w0 / 2, y + rh / 2 + fs * 0.36, c, fs, { lab: 1, tool: 1 }) + box(xx[1], y, w1, 'white') + '<g data-part="row' + i + '" transform="translate(' + (xx[1] + 18) + ',' + (y + 13) + ')">' + D.marks(xs[i], 34, 11, 17, 0, 0, 3.2).b + '</g>' + box(xx[2], y, w2, 'white');
      b += '<foreignObject data-slot="' + slot[i + ',0'] + '" x="' + (xx[2] + 4) + '" y="' + (y + 3) + '" width="' + (w2 - 8) + '" height="' + (rh - 6) + '"></foreignObject>';
    });
    return D.svg(xx[2] + w2 + 4, 4 + (S.rows.length + 1) * rh, b, 'tally chart');
  }

  // ================================================================ data_draw
  // a picture graph's table with the numbers (or tally marks) beside the row names, and the icons drawn or left out
  function pictTable(S, L, src, ns, show) {
    var fs = 25, s = 36, gap = 8, rh = 56, nk = L.n, b = '', words = src === 'table' || src === 'tally', R = S.rows;
    var h = S.hd || ['', ''], w0 = Math.max(104, Math.round(max(R.concat([h[0]]).map(function (c) { return wide(c, fs); })) + 22));
    var w1 = !words ? 0 : src === 'tally' ? Math.max(130, Math.round(max(ns.map(function (x) { return D.marks(x, 32, 10, 15, 0, 0, 3).w; })) + 30)) : Math.max(96, Math.round(wide(h[1], fs) + 20));
    var h3 = words ? S.h3 : h[1], w2 = Math.max(Math.round(nk * (s + gap) + 22), Math.round(wide(h3 || '', fs) + 20)), y0 = s + 24, W = w0 + w1 + w2 + 4;
    var kt = '= ' + L.step + ' ' + unitFor(S.unit, L.step), kw = 62 + s + 14 + wide(kt, fs), kx = Math.max(4, W - kw - 4);
    b += T(kx, s / 2 + 8 + fs * 0.36, 'Key:', fs, { a: 'start' }) + D.sym(S.sym, kx + 62 + s / 2, s / 2 + 8, s, S.col, 1) + T(kx + 62 + s + 10, s / 2 + 8 + fs * 0.36, kt, fs, { a: 'start', scale: 1 });
    var box = function (x, y, w, f) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + rh + '" fill="' + f + '" stroke="' + INK + '" stroke-width="2.2"/>'; };
    b += box(2, y0, w0, '#dcebfa') + T(2 + w0 / 2, y0 + rh / 2 + fs * 0.36, h[0], fs) + (words ? box(2 + w0, y0, w1, '#dcebfa') + T(2 + w0 + w1 / 2, y0 + rh / 2 + fs * 0.36, h[1], fs) : '') + box(2 + w0 + w1, y0, w2, '#dcebfa') + T(2 + w0 + w1 + w2 / 2, y0 + rh / 2 + fs * 0.36, h3 || '', fs);
    R.forEach(function (c, i) {
      var y = y0 + (i + 1) * rh;
      b += box(2, y, w0, 'white') + T(2 + w0 / 2, y + rh / 2 + fs * 0.36, c, fs, { lab: 1 });
      if (words) b += box(2 + w0, y, w1, 'white') + (src === 'tally' ? '<g data-part="row' + i + '" transform="translate(' + (2 + w0 + 16) + ',' + (y + 12) + ')">' + D.marks(ns[i], 32, 10, 15, 0, 0, 3).b + '</g>' : '<text data-num="' + i + '" x="' + r1(2 + w0 + w1 / 2) + '" y="' + r1(y + rh / 2 + fs * 0.36) + '" ' + FONT + ' font-size="' + fs + '" font-weight="400" fill="' + INK + '" text-anchor="middle" data-tool="1">' + F(ns[i]) + '</text>');
      b += box(2 + w0 + w1, y, w2, 'white');
      if (show) b += D.icons({ sym: S.sym, s: s }, ns[i] / L.step, {}, 2 + w0 + w1 + 10, y + rh / 2, gap, S.col);
    });
    return D.svg(Math.max(W, kx + kw + 4), y0 + (R.length + 1) * rh + 4, b, 'pictogram');
  }
  var DRAW0 = { S: { k: 'bar', f: 'b', o: 'v', w: 422, h: 304, fs: 26, tw: '400', cfs: 26, cw: '700', step: 1, top: 6, cs: ['#5fb5ee'], rows: ['Apple', 'Pear', 'Plum'], hd: ['Choice', 'Children'] }, M: 5, h: 0, to: 'bar', src: 'table', q: 'Draw the bars. Use the table.' };
  Regen.register('data_draw', def({
    label: 'Draw the data', grades: ['G1', 'G2', 'G3'],
    pick: function (r, t, P0) {
      var P = norm(P0, DRAW0), S = P.S, n = S.rows.length;
      return tries('data_draw', 4000, function () {
        if (P.to === 'tally' && P.src === 'words') { var R = P.M <= 10 ? [[2, 5], [6, 10], [11, 19]] : [[4, 10], [11, 19], [20, 34]]; return { t: t, xs: [ri(r, R[t.z][0], R[t.z][1])] }; }
        if (P.src === 'count') { var c = sampleIn(r, n, countLevel(t.z)); return c ? { t: t, xs: c, seed: Math.floor(r() * 1e6) } : null; }
        var L = level(P, t.z), xs = L.vals.length >= n ? shuffle(r, L.vals.slice()).slice(0, n) : range(n).map(function () { return pick(r, L.vals); });
        if (!L.need(xs) || xs.some(function (x) { return !whole(x); })) return null;
        var who = null;
        if (P.only) { who = shuffle(r, range(n)).slice(0, P.only).sort(); if (!L.need(who.map(function (i) { return xs[i]; }))) return null; if (/children|blocks/.test(P.q) && who.some(function (i) { return xs[i] === 1; })) return null; }
        return { t: t, xs: xs, who: who };
      });
    },
    build: function (v, P0) {
      var P = norm(P0, DRAW0), S = P.S, xs = v.xs, steps = [], pic, key, text, note, mistake, q, L;
      if (P.to === 'tally') {
        if (P.src === 'words') {
          var N = xs[0], g = Math.floor(N / 5), l = N % 5, st = { mh: 50, ms: 13, mg: 22, sw: 3.2 };
          pic = D.svg(460, 96, '<rect x="3" y="3" width="454" height="90" rx="10" fill="white" stroke="#9aa7b4" stroke-width="2.4" stroke-dasharray="8 6"/>', 'tally marks');
          key = D.tallyMarks(st, N); text = N + ' tally marks';
          if (g) steps.push({ text: 'Draw gates of 5.', change: range(g).map(function (i) { return 5 * (i + 1); }).join(', '), say: 'A gate is 4 marks and 1 across.' });
          steps.push({ text: l ? 'Draw the single marks.' : 'Stop: there are no single marks.', change: l ? range(l).map(function (i) { return 5 * g + i + 1; }).join(', ') : String(N), say: l ? 'Count on from ' + 5 * g + '.' : 'The gates make ' + N + '.' });
          steps.push({ text: 'Count the marks again.', change: text, say: (g ? g + (g === 1 ? ' gate' : ' gates') : '') + (g && l ? ' and ' : '') + (l ? l + (l === 1 ? ' mark' : ' marks') : '') + ' make ' + N + '.' });
          return { prompt: fill(P.q, P, [], [], { n: N }), picture: pic, ans: [], steps: steps, mistake: N >= 5 ? '5 marks standing up = the 5th mark goes across.' : 'A gate for ' + N + ' = a gate is 5.',
            meta: { max: N, check: 'teacher', keyPicture: key, checkNote: 'Teacher check: ' + text + ', in gates of 5.', answerText: text } };
        }
        var kd = kindsFor(S), Q = { head: [S.hd || 'Shape', 'Tally'], fs: 26 }, st1 = strip(kd, xs, v.seed, 460), a0 = D.svg(st1.w, st1.h, st1.b, 'pictures');
        pic = join(a0, D.tally(Q, kd, xs.map(function () { return 0; })), 'pictures and a tally chart'); key = join(a0, D.tally(Q, kd, xs), 'pictures and a tally chart');
        text = kd.map(function (k, i) { return k + ' ' + xs[i]; }).join(', ');
        kd.forEach(function (k, i) { if (steps.length < 5) steps.push({ text: 'Count each ' + k + '. Draw 1 mark each.', change: k + ': ' + xs[i], say: 'Cross out each one as you mark it. The 5th mark goes across.' }); });
        steps.push({ text: 'Check each row.', change: text, say: 'Count the marks in 5s.' });
        return { prompt: P.q, picture: pic, ans: [], steps: steps, mistake: '5 marks standing up = the 5th mark goes across.', meta: { max: max(xs), check: 'teacher', keyPicture: key, checkNote: 'Teacher check: the marks match this chart.', answerText: text } };
      }
      L = P.src === 'count' ? { step: 1, n: 9, top: 9, half: 0, unit: 1, z: v.t.z } : level(P, v.t.z);
      var draw = v.who || range(S.rows.length), rows = P.src === 'count' ? kindsFor(S) : S.rows, S2 = Object.assign({}, S, { rows: rows });
      var Nm = function (i) { return fullName(rows, i); };
      text = draw.map(function (i) { return rows[i] + (/\d/.test(rows[i]) ? ': ' : ' ') + F(xs[i]); }).join(', ');
      q = fill(P.q, Object.assign({}, P, { S: S2 }), draw, [], { n: xs[draw[0]], k: L.step, list: text, both: draw.map(Nm).join(' and ') });
      if (P.src === 'words' && P.only && rows.length > 1 && P.q.indexOf('chose') < 0 && L.step === 1) q = q.replace(/The scale (counts|goes up) in 1s\. ?/, '');
      if (P.to === 'pict') {
        pic = pictTable(S2, L, P.src, xs, false); key = pictTable(S2, L, P.src, xs, true);
        if (P.src === 'count') { var st2 = strip(rows, xs, v.seed, 460); var a2 = D.svg(st2.w, st2.h, st2.b, 'pictures'); pic = join(a2, pic, 'pictures and a pictogram'); key = join(a2, key, 'pictures and a pictogram'); }
        steps.push({ text: 'Read the key.', change: '1 ' + S.sym + ' = ' + L.step + ' ' + unitFor(S.unit, L.step), say: 'Each ' + S.sym + ' stands for ' + L.step + '.' });
        draw.forEach(function (i) {
          if (steps.length > 4) return;
          var ic = xs[i] / L.step, f = Math.floor(ic + 1e-9), hf = ic - f > 0.01;
          steps.push({ text: 'Draw the ' + S.sym + 's for ' + Nm(i) + '.', change: rows[i] + (/\d/.test(rows[i]) ? ' (' + F(xs[i]) + ')' : ' ' + F(xs[i])) + ': ' + (f ? f : '') + (hf ? (f ? ' and a half' : 'half') : ''), say: L.step === 1 ? 'Draw 1 ' + S.sym + ' for each one.' : 'Count in ' + L.step + 's to ' + F(xs[i]) + (hf ? '. The last one is a half.' : '.') });
        });
        steps.push({ text: 'Check each row with the key.', change: text, say: 'Count the ' + S.sym + 's again in ' + L.step + 's.' });
        mistake = L.step === 1 ? 'One ' + S.sym + ' too many: draw 1 for each.' : F(xs[draw[0]]) + ' ' + S.sym + 's = did not use the key.';
        note = 'Teacher check: the ' + S.sym + 's match this chart.';
      } else {
        var Q2 = chartS(S2, L), sc = { step: L.step, top: L.top, unit: L.unit, half: S.half && L.z < 2 ? 1 : 0 }, given = xs.map(function (x, i) { return draw.indexOf(i) < 0 && (P.given || P.src === 'table') ? x : 0; });
        var hasSrc = P.src === 'table' || P.src === 'tally', blk = S.f === 'k';
        key = D.bar(Q2, rows, xs.map(function (x, i) { return draw.indexOf(i) >= 0 || given[i] ? x : 0; }), sc);
        pic = D.bar(Q2, rows, given, sc);
        if (hasSrc) {
          var tb = P.src === 'tally' ? D.tally({ head: [(S.hd || [''])[0], 'Tally'], fs: 24 }, rows, xs) : drawTable({ hd: (S.hd || [''])[0], rows: rows, cols: [(S.hd || ['', 'Number'])[1]], rf: 'white' }, function (r) { return F(xs[r]); }, { fs: 24, rh: 48 });
          key = join(tb, key, blk ? 'table and block diagram' : 'table and bar chart', true);
          pic = join(tb, pic, blk ? 'table and block diagram' : 'table and bar chart', true);
        }
        steps.push({ text: 'Read the scale.', change: 'each line is ' + F(L.step), say: 'Count up the lines in ' + F(L.step) + 's.' });
        draw.forEach(function (i) {
          if (steps.length > 4) return;
          steps.push({ text: (blk ? 'Shade the blocks for ' : 'Draw the bar for ') + Nm(i) + '.', change: rows[i] + ' ' + F(xs[i]) + (blk || on(L, xs[i]) ? '' : ': halfway between ' + F(xs[i] - L.step / 2) + ' and ' + F(xs[i] + L.step / 2)), say: blk ? 'Start at the bottom. Shade 1 block for each one.' : on(L, xs[i]) ? 'Stop at the line for ' + F(xs[i]) + '.' : 'Stop halfway between the two lines.' });
        });
        steps.push({ text: blk ? 'Check each column.' : 'Check each bar.', change: text, say: 'Read it back across to the scale.' });
        mistake = L.half ? 'A bar on the line = it stops halfway between two lines.' : 'One line too high: start counting at 0.';
        note = 'Teacher check: the ' + (blk ? 'blocks' : 'bars') + ' match this chart.';
      }
      return { prompt: q, picture: pic, ans: [], steps: steps, mistake: mistake, meta: { max: max(xs), check: 'teacher', keyPicture: key, checkNote: note, answerText: text } };
    }
  }));

  // ================================================================ data_groups
  var GK = ['apple', 'banana', 'ball', 'car', 'frog', 'duck', 'fish', 'star', 'cookie', 'flower', 'orange', 'balloon', 'bird', 'shell'];
  function hoop(cx, kinds, name, o) {                                        // a hoop with its things, its name on top (and a box under it)
    var n = kinds.length, per = n <= 4 ? 2 : 3, rows = Math.ceil(n / per), b = '<ellipse cx="' + cx + '" cy="142" rx="104" ry="106" fill="white" stroke="' + INK + '" stroke-width="3"/>' + (name ? T(cx, 26, name, 24, { tool: 1 }) : '');
    kinds.forEach(function (k, i) { var row = Math.floor(i / per), inRow = Math.min(per, n - row * per), x = cx + (i % per - (inRow - 1) / 2) * 52, y = 142 + (row - (rows - 1) / 2) * 54; b += shapeOf(k, x, y, 44, SCOL[k]); if (o && o.ring === i) b += '<circle cx="' + r1(x) + '" cy="' + r1(y) + '" r="29" fill="none" stroke="#d62828" stroke-width="4" data-ring="' + k + '"/>'; });
    return b;
  }
  Regen.register('data_groups', def({
    label: 'Sort and count groups', grades: ['PK', 'K', 'G1'],
    pick: function (r, t, P) {
      var A = P.ask || 'count', n = P.gs || 2, z = t.z, ks = shuffle(r, GK);
      return tries('data_groups', 2000, function () {
        if (A === 'count') { var L = (n === 3 ? [[1, 2, 2], [2, 4, 3], [4, 6, 5]] : [[1, 3, 2], [3, 6, 4], [5, 9, 7]])[z], xs = range(n).map(function () { return ri(r, L[0], L[1]); }); return max(xs) >= L[2] && (n > 2 || xs[0] !== xs[1]) ? { t: t, ks: ks.slice(0, n), xs: xs, all: shuffle(r, [].concat.apply([], xs.map(function (x, i) { return range(x).map(function () { return ks[i]; }); }))) } : null; }
        if (A === 'more' || A === 'fewer') { var a = ri(r, 1, 9), b = ri(r, 1, 9), d = Math.abs(a - b); return (z === 0 ? d >= 3 && max([a, b]) <= 7 : z === 1 ? d === 2 && min([a, b]) > 2 : d === 1 && min([a, b]) > 3) ? { t: t, ks: ks.slice(0, 2), xs: [a, b] } : null; }
        if (A === 'wrong') { var c = [3, 5, 7][z]; return { t: t, ks: ks.slice(0, 2), xs: [c, c], w: ri(r, 0, 1), at: ri(r, 0, c - 1) }; }
        if (A === 'not') { var nn = [3, 5, 8][z], al = range(nn - 1).map(function () { return ks[0]; }); al.push(ks[1]); return { t: t, ks: ks.slice(0, 2), xs: [1], all: shuffle(r, al) }; }
        var m = [2, 3, 5][z] + ri(r, 0, z ? 1 : 0), oth = [3, 4, 6][z], kk = [2, 3, 4][z], all = range(m).map(function () { return ks[0]; });
        for (var i = 0; i < oth; i++) all.push(ks[1 + i % (kk - 1)]);
        return { t: t, ks: ks.slice(0, kk), xs: [m], all: shuffle(r, all) };
      });
    },
    build: function (v, P) {
      var A = P.ask || 'count', ks = v.ks, xs = v.xs, W = ks.length * 224 + 8, b = '', steps = [], text;
      if (A === 'not') {
        var an = function (k) { return (/^[aeiou]/.test(k) ? 'an ' : 'a ') + k; }, rw = v.all.length > 5 ? 4 : 5, gg = function (key) { return D.svg(Math.min(rw, v.all.length) * 84 + 12, Math.ceil(v.all.length / rw) * 84 + 12, v.all.map(function (k, i) { var x = 48 + (i % rw) * 84, y = 48 + Math.floor(i / rw) * 84; return shapeOf(k, x, y, 60, SCOL[k]) + (key && k === ks[1] ? '<circle cx="' + x + '" cy="' + y + '" r="39" fill="none" stroke="#d62828" stroke-width="4" data-ring="' + k + '"/>' : ''); }).join(''), 'things to sort'); };
        text = 'the ' + ks[1];
        return { prompt: 'Circle the one that is not ' + an(ks[0]) + '.', picture: gg(false), ans: [], mistake: 'Circled ' + an(ks[0]) + ': look for the one that is different.', meta: { max: v.all.length, check: 'teacher', keyPicture: gg(true), checkNote: 'Teacher check: ' + text + ' is circled.', answerText: text },
          steps: [{ text: 'Say the name of each picture.', change: 'Is it ' + an(ks[0]) + '?', say: 'Point to each one.' }, { text: 'Circle the one that is different.', change: text, say: 'It is not ' + an(ks[0]) + '.' }] };
      }
      if (A === 'all') {
        var per = v.all.length <= 5 ? 3 : v.all.length <= 8 ? 4 : 5, rows = Math.ceil(v.all.length / per), g = function (key) { return D.svg(per * 84 + 12, rows * 84 + 12, v.all.map(function (k, i) { var x = 48 + (i % per) * 84, y = 48 + Math.floor(i / per) * 84; return shapeOf(k, x, y, 60, SCOL[k]) + (key && k === ks[0] ? '<circle cx="' + x + '" cy="' + y + '" r="39" fill="none" stroke="#d62828" stroke-width="4" data-ring="' + k + '"/>' : ''); }).join(''), 'things to sort'); };
        text = 'the ' + xs[0] + ' ' + many(ks[0]);
        return { prompt: 'Circle all the ' + many(ks[0]) + '.', picture: g(false), ans: [], mistake: 'One missed: look at every picture.', meta: { max: v.all.length, check: 'teacher', keyPicture: g(true), checkNote: 'Teacher check: ' + text + ' are circled.', answerText: text },
          steps: [{ text: 'Look at the first picture.', change: 'Is it one of the ' + many(ks[0]) + '?', say: 'Say yes or no for each picture.' }, { text: 'Circle each one that matches.', change: 'one by one', say: 'Look at every picture, row by row.' }, { text: 'Count the circles.', change: text, say: 'There are ' + xs[0] + '.' }] };
      }
      if (A === 'wrong') {
        var sets = ks.map(function (k, i) { return range(xs[i]).map(function (j) { return i === v.w && j === v.at ? ks[1 - i] : k; }); }), dr = function (key) { return D.svg(W, 256, sets.map(function (s, i) { return hoop(112 + i * 224, s, many(ks[i]), key && i === v.w ? { ring: v.at } : null); }).join(''), 'two groups'); };
        text = 'the ' + ks[1 - v.w] + ' with the ' + many(ks[v.w]);
        return { prompt: 'Circle the one in the wrong group.', picture: dr(false), ans: [], mistake: 'Circled one that belongs: read the name of the group.', meta: { max: xs[0], check: 'teacher', keyPicture: dr(true), checkNote: 'Teacher check: ' + text + ' is circled.', answerText: text },
          steps: [{ text: 'Read the name of each group.', change: many(ks[0]) + ', ' + many(ks[1]), say: 'Everything in the group should match its name.' }, { text: 'Look at each one in the group.', change: 'Does it match?', say: 'Point to each one and say its name.' }, { text: 'Circle the one that does not match.', change: text, say: 'It belongs in the other group.' }] };
      }
      var cnt = A === 'count';
      if (!cnt) ks.forEach(function (k, i) { b += hoop(112 + i * 224, range(xs[i]).map(function () { return k; }), many(k)); });
      ks.forEach(function (k, i) { steps.push({ text: 'Count the ' + many(k) + '.', change: many(k) + ': ' + xs[i], say: 'Touch each one and count.' }); });
      if (!cnt) {
        var R = (xs[0] > xs[1]) === (A === 'more') ? 0 : 1;
        steps.push({ text: 'Which group has ' + A + '? Circle it.', change: many(ks[R]), say: xs[R] + ' is ' + A + ' than ' + xs[1 - R] + '.' });
        return { prompt: P.q || 'Count each group. Circle the group with ' + A + '.', picture: D.svg(W, 256, b, 'two groups'), choices: { style: 'circle', items: ks.map(many), right: R, why: ks.map(function (k, i) { return i === R ? '' : xs[i] + ' is not ' + A + ' than ' + xs[R]; }) }, ans: [many(ks[R])], steps: steps, mistake: many(ks[1 - R]) + ' = ' + xs[1 - R] + ' is not ' + A + ' than ' + xs[R] + '.', meta: { max: max(xs) } };
      }
      var tot = sum(xs);
      // the things all mixed in a tray, and the table to fill, as in the lesson: the class sorts, then counts
      var pr = v.all.length <= 6 ? 3 : v.all.length <= 12 ? 4 : 5, nr = Math.ceil(v.all.length / pr), tw = pr * 58 + 20, th = nr * 58 + 20, rh = 58, tb = (ks.length + 2) * rh, H = Math.max(th, tb) + 8, x0 = tw + 34, ty = (H - th) / 2, by = (H - tb) / 2;
      b += '<g data-part="src"><rect x="4" y="' + ty + '" width="' + tw + '" height="' + th + '" rx="16" fill="#fbf3e6" stroke="#8a6d3b" stroke-width="2.4"/>' + v.all.map(function (k, i) { return shapeOf(k, 14 + (i % pr + 0.5) * 58, ty + 10 + (Math.floor(i / pr) + 0.5) * 58, 44, SCOL[k]); }).join('') + '</g><g data-part="tab">';
      range(ks.length + 2).forEach(function (i) {
        var y = by + i * rh, f = i ? 'white' : '#dcebfa', cell = function (x, w, c) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + rh + '" fill="' + c + '" stroke="' + INK + '" stroke-width="2.2"/>'; };
        b += cell(x0, 100, i > ks.length ? '#dcebfa' : f) + cell(x0 + 100, 110, f) + (i === 0 ? T(x0 + 155, y + 38, 'Count', 26) : i > ks.length ? T(x0 + 50, y + 38, 'Total', 26) : shapeOf(ks[i - 1], x0 + 50, y + rh / 2, 42, SCOL[ks[i - 1]]));
        if (i) b += '<foreignObject data-slot="' + (i - 1) + '" x="' + (x0 + 104) + '" y="' + (y + 3) + '" width="102" height="' + (rh - 6) + '"></foreignObject>';
      });
      b += '</g>';
      steps.push({ text: 'Count them all, or add.', change: xs.join(' + ') + ' = ' + tot, say: 'Start at ' + max(xs) + ' and count on.' });
      steps.push({ text: 'Write the numbers.', change: xs.concat([tot]).join(', '), say: 'The total is all the groups together.' });
      return { prompt: P.q || 'Count each group. Find the total.', picture: D.svg(x0 + 214, H, b, 'groups'), frame: '', ans: xs.concat([tot]).map(String), steps: steps, mistake: (tot - 1) + ' = missed one when counting them all.', meta: { slots: ks.length + 1, max: tot, answerText: ks.map(function (k, i) { return many(k) + ' ' + xs[i]; }).join(', ') + ', total ' + tot } };
    }
  }));

  // ================================================================ data_key
  Regen.register('data_key', def({
    label: 'Use the key of a picture graph', grades: ['G2', 'G3'],
    pick: function (r, t, P) {
      var ks = [2, 5, 10], L = (P.gs || 3) <= 4 ? [[1, 2], [3, 5], [6, 10]][t.z] : [[2, 4], [5, 9], [10, 12]][t.z];
      if (P.ask) return tries('data_key', 400, function () {
        var M2 = P.ask === 'best' ? [[3, 4], [5, 8], [9, 12]][t.z] : [[2, 3], [4, 5], [6, 7]][t.z], k = pick(r, P.ask === 'amount' && t.z < 2 ? [2, 5, 10] : t.z === 2 ? [5, 10, 20] : ks), n = ri(r, M2[0], M2[1]);
        if (P.ask === 'best') { if (k * n < 13) return null; var a = ri(r, 1, n - 1), b = ri(r, 1, n - 1); k = k > 10 ? 10 : k; if (a === b) return null; var big = { 2: 50, 5: 100, 10: 200 }[k]; return { t: t, k: k, n: n, ns: shuffle(r, [a, b, n]).map(function (x) { return x * k; }), it: shuffle(r, [1, k, big]) }; }
        var its = shuffle(r, [k].concat(shuffle(r, [1, 2, 5, 10, 20].filter(function (x) { return x !== k; })).slice(0, 2)));
        return n === k ? null : { t: t, k: k, n: n, o: ri(r, 1, n + 1), it: its.sort(function (x, y) { return x - y; }) };
      });
      return tries('data_key', 200, function () { var k = pick(r, ks), n = ri(r, L[0], L[1]); return n === k ? null : { t: t, k: k, n: n }; });
    },
    build: function (v, P) {
      var N = v.k * v.n, S = { rows: [], cols: [], unit: P.unit || '' }, one = v.n === 1;
      if (P.ask === 'best') {
        var it = v.it.slice().sort(function (x, y) { return x - y; }), big = max(v.ns), lst = v.ns.slice(0, -1).join(', ') + ' and ' + v.ns[v.ns.length - 1], hi = it[2];
        return { prompt: 'The data is ' + lst + '. Which key is best? Circle.', choices: { style: 'list', items: it.map(function (k) { return '1 circle = ' + k; }), right: 1, why: [big + ' needs ' + big + ' circles, too many', '', hi + ' is too big for these numbers'] }, ans: ['1 circle = ' + v.k],
          steps: [{ text: 'Try 1 circle = 1.', change: big + ' circles for ' + big, say: 'That is too many circles to draw.' }, { text: 'Try 1 circle = ' + hi + '.', change: big + ' is less than ' + hi, say: 'You cannot draw even 1 whole circle.' }, { text: 'Circle the key that fits.', change: '1 circle = ' + v.k, say: 'Count in ' + v.k + 's: ' + v.ns.map(function (x) { return x / v.k; }).join(', ') + ' circles.' }], mistake: '1 circle = 1: ' + big + ' needs too many circles.', meta: { max: big } };
      }
      if (P.ask) {
        var am = P.ask === 'amount', rw = P.rows && P.rows.length ? P.rows : ['Ali'], cn = [v.n, v.o], u = S.unit, s = 46, x0 = 118, W = x0 + Math.max(4, max(am ? [v.n] : cn)) * 54 + 16, b = '';
        rw = rw.slice(0, am ? 1 : 2);
        rw.forEach(function (w, i) { var y = 4 + i * 66; b += '<rect x="4" y="' + y + '" width="' + (W - 8) + '" height="66" fill="white" stroke="' + INK + '" stroke-width="2.2"/><path d="M' + (x0 - 8) + ',' + y + ' v66" stroke="' + INK + '" stroke-width="2.2"/>' + T(57, y + 42, w, 26, { lab: 1 }) + D.icons({ sym: 'circle', s: s }, cn[i], {}, x0 + 4, y + 33, 8, '#f6a04d'); });
        var ky = 4 + rw.length * 66 + 38;
        b += T(62, ky + 9, 'Key:', 26) + D.sym('circle', x0 + 27, ky, s, '#f6a04d', 1) + T(x0 + 60, ky + 9, '= ' + (am ? v.k : '?') + ' ' + u, 26, { a: 'start', scale: 1 });
        var pc = D.svg(W, ky + 34, b, 'pictogram');
        if (am) return { prompt: '1 circle stands for ' + v.k + ' ' + u + '. How many ' + u + '?', picture: pc, frame: '[] ' + u, ans: [String(N)], steps: [{ text: 'Read the key.', change: '1 circle = ' + v.k + ' ' + u, say: 'Each circle stands for ' + v.k + '.' }, { text: 'Count in ' + v.k + 's.', change: range(v.n).map(function (i) { return v.k * (i + 1); }).join(', '), say: 'Touch 1 circle each time you count.' }, { text: 'Write the answer.', change: N + ' ' + u, say: v.n + ' × ' + v.k + ' = ' + N + '.' }], mistake: v.n + ' = counted the circles, not the ' + u + '.', meta: { max: N } };
        var R = v.it.indexOf(v.k), nm = function (k) { return k + ' ' + unitFor(u, k); };
        return { prompt: rw[0] + ' has ' + N + ' ' + u + '. What does 1 circle stand for? Circle.', picture: pc, choices: { style: 'list', items: v.it.map(nm), right: R, why: v.it.map(function (k, i) { return i === R ? '' : v.n + ' circles would be ' + v.n * k; }) }, ans: [nm(v.k)],
          steps: [{ text: 'Count the circles for ' + rw[0] + '.', change: v.n + ' circles', say: 'Only this row.' }, { text: 'Share the ' + N + ' ' + u + ' between the circles.', change: N + ' ÷ ' + v.n + ' = ' + v.k, say: 'Each circle stands for the same number.' }, { text: 'Circle the answer.', change: nm(v.k), say: 'Check: ' + v.n + ' × ' + v.k + ' = ' + N + '.' }], mistake: v.it.filter(function (k) { return k !== v.k; }).map(function (k) { return nm(k) + ' = ' + v.n + ' circles would be ' + v.n * k; })[0] + '.', meta: { max: N } };
      }
      return { prompt: fill(P.q || '1 circle = {k}. How many circles show {n}?', { S: S }, [], [], { n: N, k: v.k }), frame: '[] ' + (one ? 'circle' : 'circles'), ans: [String(v.n)],
        steps: [{ text: 'Read the key.', change: '1 circle = ' + v.k, say: 'Each circle stands for ' + v.k + '.' }, { text: 'Count in ' + v.k + 's to ' + N + '.', change: range(v.n).map(function (i) { return v.k * (i + 1); }).join(', '), say: 'Draw 1 circle each time you count.' },
          { text: 'Count how many circles.', change: N + ' ÷ ' + v.k + ' = ' + v.n, say: v.n + (one ? ' circle shows ' : ' circles show ') + N + '.' }], mistake: N + ' = drew 1 circle for each one.', meta: { max: N } };
    }
  }));

  var names = ['data_read', 'data_pick', 'data_claim', 'data_fill', 'data_draw', 'data_groups', 'data_key'];
  var api = { strand: 'data2', strandId: 'statistics-data', types: names };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.data2 = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
