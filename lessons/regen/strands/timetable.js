/* Elementary Math: Regenerate engine, Measurement strand, TIMETABLES AND TIME LINES (L4 round 3, G3 and G4; all times are
 * 24-hour as in the lessons, except the G3 "1:40 p.m." time line, which keeps its p.m.).
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def) and uses Regen.kit.
 * Types (params from lessons/regen/strands/timetable_params.py, read from the lesson problem's words and picture):
 *   tt_read   read a time from a timetable: "Find when Train 2 gets to the Museum.", "The 12:30 bus leaves the bus
 *             station. Write the time it arrives at the Pool.", the next bus, the latest bus                     G4
 *   tt_long   how long from a timetable: "Find how long Bus B takes from School to the Library."                 G4
 *   tt_line   how long on a time line: "Find the duration from 10:45 to 11:10." (count on to the o'clock)       G4
 *   tt_later  the time later on a time line: "It is 11:49. Find the time 52 minutes later."                        G3
 *
 * Tim's decisions (L4 round 3, 13 Dec; mockup l4c-timetable-mockup.png, survey group 1):
 *  - Each problem COPIES ITS LESSON'S OWN PICTURE. Timetables: look 'yb63' (G4_Calculate_with_timetables, _yb63.ttable:
 *    a blue head row "Train 1 / Train 2", stop names down the side, a gray cell where a train does not stop) or 'yb59'
 *    (G4_Read_and_interpret_timetables, _yb59_tab.bus / train / sbus: no head row, stop names in pale blue down the side,
 *    each bus named by its time at the first stop, a dash where it does not stop, sometimes a red ring on the cell to
 *    start from). Time lines: 'or' (_yb63.tline: orange jumps with a red ?) or 'bl' (_yb56.tline: blue jumps with their
 *    minutes or a box, a box under a tick to write in).
 *  - Timetables are honest: every column goes down in time (no train is earlier at a later stop), and no train passes
 *    another (each row goes up from left to right), so "the next train" always has one answer.
 *  - Every type climbs the answer ladder (form tiers abc, box, line; def.formLadder):
 *      tt_read   Easier circle 1 of 3 times (the wrong ones: the wrong column, the wrong row); Same the lesson's own
 *                question with [][]:[][] boxes; Harder the lesson's own "next train" step (at a stop at a time, gets on
 *                the next train, when does it reach another stop) on a writing line; the key lists every right form
 *                (10:55, 10.55, 10:55 a.m., 10:55 am).
 *      tt_long   Easier circle 1 of 3 durations (subtracted like numbers, only the last jump); Same read 2 rows of one
 *                column, count on, [] minutes (or [] h [] min); Harder the next train, then how long its trip is, on a
 *                writing line (49, 49 minutes, 49 min).
 *      tt_line   Easier circle 1 of 3 durations (only the last jump; "1015 - 950 = 65", subtracted like numbers); Same the
 *                lesson's time line with the o'clock shown and minute boxes; Harder (Tim chose B) the SAME time line with
 *                the o'clock left as a blank box (the child's working, not marked) and the duration on a writing line.
 *      tt_later  Easier circle 1 of 3 times (kept the hour; added all the minutes to the o'clock); Same the lesson's time
 *                line, its jumps shown, [][]:[][]; Harder the o'clock and the jumps left blank, the time on a line.
 *  - Lesson problems the generator does not ask stay uncovered (explain, True / False, "why is the box gray", the day plan's
 *    word answer, "the train that does not stop").
 *
 * Solvers (timetable_test.js) READ THE PICTURE: the table's cells (each <rect data-cell> and the text in it, gray cells
 * and dashes), the time line's ticks (data-tick), their labels and boxes; never the engine's values.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('timetable.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle;
  var INK = '#222', RED = '#d62828', ORANGE = '#f08a24', BLU = '#2f6fd1', FONT = 'font-family="Andika, sans-serif"';

  function r1(x) { return Math.round(x * 10) / 10; }
  function two0(n) { return (n < 10 ? '0' : '') + n; }
  function hm(m) { return two0(Math.floor(m / 60)) + ':' + two0(m % 60); }
  function h12(m) { var H = Math.floor(m / 60); return (((H + 11) % 12) + 1) + ':' + two0(m % 60); }
  function ampm(m) { return Math.floor(m / 60) < 12 ? 'a.m.' : 'p.m.'; }
  function T(x, y, s, fs, w, fill, anchor, extra) {
    return '<text x="' + r1(x) + '" y="' + r1(y) + '" ' + FONT + ' font-size="' + fs + '" font-weight="' + (w || '700') + '" fill="' + (fill || INK) +
      '" text-anchor="' + (anchor || 'middle') + '"' + (extra || '') + '>' + s + '</text>';
  }
  function svg(w, h, body, label) { return K.svgWrap(Math.ceil(w), Math.ceil(h), body, label); }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

  // ================================================================ the right ways to write an answer (the Harder keys)
  // a time: 24-hour as the lesson (10:55, 10.55; 8:43 too when it has a leading zero), and the same time with a.m. / p.m.
  function timeForms(m, pm) {
    var H = Math.floor(m / 60), M = two0(m % 60), out = [];
    var add = function (s) { if (out.indexOf(s) < 0) out.push(s); };
    if (pm) { // a 12-hour lesson ("1:40 p.m."): the 12-hour time first, then the same time on the 24-hour clock
      add(h12(m) + ' ' + ampm(m)); add(h12(m) + ' ' + ampm(m).replace(/\./g, '')); add(h12(m).replace(':', '.') + ' ' + ampm(m)); add(hm(m)); add(hm(m).replace(':', '.'));
      return out;
    }
    add(hm(m)); add(hm(m).replace(':', '.'));
    if (H < 10) { add(H + ':' + M); add(H + '.' + M); }
    add(h12(m) + ' ' + ampm(m)); add(h12(m) + ' ' + ampm(m).replace(/\./g, ''));
    return out;
  }
  // a duration: 49 · 49 minutes · 49 min; 1 h 15 min · 1 hour 15 minutes · 75 minutes · 75 min
  function durText(d, fw) {
    if (d < 60) return d + ' minute' + (d === 1 ? '' : 's');
    var H = Math.floor(d / 60), M = d % 60;
    return fw === 'hour' ? H + ' hour' + (H > 1 ? 's' : '') + ' ' + M + ' minute' + (M === 1 ? '' : 's') : H + ' h ' + M + ' min';
  }
  function durForms(d, fw) {
    if (d < 60) return [d + ' minutes', d + ' min', String(d)];   // the key shows the unit, as the longer times do
    var H = Math.floor(d / 60), M = d % 60, a = H + ' h ' + M + ' min', b = H + ' hour' + (H > 1 ? 's' : '') + ' ' + M + ' minute' + (M === 1 ? '' : 's');
    return (fw === 'hour' ? [b, a] : [a, b]).concat([d + ' minutes', d + ' min']);
  }
  // count on: [to the o'clock, whole hours, the rest] (the lessons' jumps), as labels
  function countOn(s, e) {
    var oc = Math.ceil(s / 60) * 60, out = [];
    if (oc >= e) return [{ from: s, to: e, d: e - s }];
    if (oc > s) out.push({ from: s, to: oc, d: oc - s });
    var last = Math.floor(e / 60) * 60;
    for (var h = oc; h < last; h += 60) out.push({ from: h, to: h + 60, d: 60 });
    if (e > last) out.push({ from: last, to: e, d: e - last });
    return out;
  }
  function jumpLab(d) { return d % 60 === 0 ? d / 60 + ' h' : d + ' min'; }

  // ================================================================ the lessons' timetables
  // look yb63: _yb63.ttable (a head row of trains or buses); look yb59: _yb59_tab (no head row; a bus is named by its time
  // at the first stop). seg: minutes between stops; hw: minutes between trains; t0: first time (minutes); sj: how much a
  // train's own minutes between two stops may differ from the others; skip: trains that miss a middle stop (gray / dash).
  var NETS = {
    metro: { look: 'yb63', name: 'metro', word: 'train', unit: 'Train', ids: ['1', '2', '3'], stops: ['Al Wakra', 'Airport', 'Museum', 'Stadium'], seg: [10, 19], hw: [25, 30, 35, 40], t0: [6, 17], sj: 2, skip: 1 },
    bus: { look: 'yb63', name: 'bus', word: 'bus', unit: 'Bus', ids: ['A', 'B', 'C'], stops: ['School', 'Souq', 'Park', 'Library'], seg: [10, 20], hw: [25, 30, 35, 40], t0: [6, 15], sj: 2, skip: 1 },
    rbus: { look: 'yb59', word: 'bus', ncol: 3, stops: ['Bus station', 'School', 'Pool', 'Health center', 'Library'], seg: [6, 26], hw: [60], t0: [7, 15], sj: 0, skip: 0, fs: 36, rh: 54 },
    rtrain: { look: 'yb59', word: 'train', ncol: 4, stops: ['Al Bahar', 'Souq Road', 'Park', 'Museum', 'City Center'], seg: [12, 24], hw: [20, 40], t0: [6, 13], sj: 2, skip: 2, fs: 36, rh: 54 },
    rsbus: { look: 'yb59', word: 'bus', ncol: 3, stops: ['Palm Street', 'Sports Club', 'Market', 'School'], seg: [8, 14], hw: [20], t0: [6, 14], sj: 0, skip: 0, fs: 38, rh: 58 }
  };
  // "the Airport", "School" (the lessons' own words)
  var BARE = { 'Al Wakra': 1, School: 1, 'Al Bahar': 1, 'Souq Road': 1, 'City Center': 1, 'Palm Street': 1 };
  function at(stop) { return BARE[stop] ? stop : 'the ' + (stop === 'Bus station' ? 'bus station' : stop); }
  function ncolOf(N) { return N.ncol || N.ids.length; }
  // a table: cols[c][row] = minutes, or null where that train does not stop
  function makeTable(r, net, long) {
    var N = NETS[net], ns = N.stops.length, nc = ncolOf(N);
    for (var tries = 0; tries < 400; tries++) {
      var lo = long ? Math.max(N.seg[0], 17) : N.seg[0], hi = long ? Math.max(N.seg[1], 28) : N.seg[1], seg = [];
      for (var i = 0; i < ns - 1; i++) seg.push(ri(r, lo, hi));
      var hw = pick(r, N.hw), t0 = ri(r, N.t0[0] * 12, N.t0[1] * 12) * 5, cols = [];
      var skipCols = N.skip ? shuffle(r, [1, 2, nc - 1].filter(function (c, k, a) { return c < nc && a.indexOf(c) === k; })).slice(0, N.skip === 2 ? ri(r, 1, 2) : (r() < 0.75 ? 1 : 0)) : [];
      for (var c = 0; c < nc; c++) {
        var dep = t0 + c * hw + (N.sj && c ? pick(r, [-5, 0, 0, 5]) : 0), col = [dep];
        for (var k = 0; k < ns - 1; k++) col.push(col[k] + seg[k] + (N.sj ? ri(r, -N.sj, N.sj) : 0));
        if (skipCols.indexOf(c) >= 0) {
          // an express: it misses one middle stop (two on the long train line) and saves a few minutes after it
          var miss = shuffle(r, range(1, ns - 2)).slice(0, N.skip === 2 && ns > 4 ? ri(r, 1, 2) : 1);
          miss.forEach(function (m) { var save = ri(r, 2, 4); col[m] = null; for (var q = m + 1; q < ns; q++) col[q] -= save; });
        }
        cols.push(col);
      }
      if (okTable(cols) && Math.max.apply(null, cols.map(function (cl) { return cl[ns - 1]; })) < 22 * 60) return cols;
    }
    throw new Error('timetable: no table');
  }
  function range(a, b) { var o = []; for (var i = a; i <= b; i++) o.push(i); return o; }
  // honest: each column goes down in time; each row goes up from left to right (no train passes another); first row full
  function okTable(cols) {
    var ns = cols[0].length;
    for (var c = 0; c < cols.length; c++) {
      if (cols[c][0] == null || cols[c][ns - 1] == null) return false;
      var prev = -1;
      for (var i = 0; i < ns; i++) if (cols[c][i] != null) { if (cols[c][i] < prev + 4) return false; prev = cols[c][i]; }
    }
    for (var row = 0; row < ns; row++) {
      var p = -1;
      for (var c2 = 0; c2 < cols.length; c2++) if (cols[c2][row] != null) { if (cols[c2][row] <= p + 2) return false; p = cols[c2][row]; }
    }
    return true;
  }
  function colName(N, cols, c) { return N.look === 'yb63' ? N.unit + ' ' + N.ids[c] : 'the ' + hm(cols[c][0]) + ' ' + N.word; }

  // the picture: one <rect data-cell> per cell, its text inside (data-scale: the table is the tool, regen.js leaks)
  function drawTable(net, cols, ring) {
    var N = NETS[net], ns = N.stops.length, nc = cols.length, b = '', W, H;
    if (N.look === 'yb63') {
      var cw0 = 185, cw = 132, rh = 58, fs = 34, y = 4;
      var head = [''].concat(N.ids.slice(0, nc).map(function (id) { return N.unit + ' ' + id; }));
      var rows = [head].concat(N.stops.map(function (s, i) { return [s].concat(cols.map(function (cl) { return cl[i] == null ? '' : hm(cl[i]); })); }));
      W = cw0 + cw * nc + 8; H = rh * rows.length + 8;
      rows.forEach(function (cells, rr) {
        var x = 4;
        cells.forEach(function (t, c) {
          var w = c ? cw : cw0, fill = rr === 0 ? '#dcebfa' : c === 0 ? '#eef1f4' : t === '' ? '#d9dde2' : 'white';
          b += '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + rh + '" fill="' + fill + '" stroke="' + INK + '" stroke-width="2.2" data-cell="0"/>';
          if (t !== '') b += T(c === 0 ? x + 14 : x + w / 2, y + rh / 2 + fs * 0.36, t, fs, rr === 0 || c === 0 ? '700' : '400', INK, c === 0 ? 'start' : 'middle', ' data-scale="1"');
          x += w;
        });
        y += rh;
      });
      return { w: W, h: H, body: '<g data-part="ttable" data-look="yb63">' + b + '</g>' };
    }
    // pad 20 (the lesson's 24 less 4): the 4-train table stays under 760 wide, so it prints at full size on a practice page
    var fs2 = N.fs, rh2 = N.rh, pad = 20, rows2 = N.stops.map(function (s, i) { return [s].concat(cols.map(function (cl) { return cl[i] == null ? '–' : hm(cl[i]); })); });
    var cwl = [];
    for (var c = 0; c <= nc; c++) cwl.push(Math.max(100, Math.max.apply(null, rows2.map(function (rw) { return rw[c].length * fs2 * (c === 0 ? 0.6 : 0.56) + pad; }))));
    W = cwl.reduce(function (a, x) { return a + x; }, 0) + 8; H = rh2 * ns + 8;
    var yy = 4;
    rows2.forEach(function (cells, rr) {
      var x = 4;
      cells.forEach(function (t, c) {
        b += '<rect x="' + r1(x) + '" y="' + yy + '" width="' + r1(cwl[c]) + '" height="' + rh2 + '" fill="' + (c === 0 ? '#e9f2fb' : 'white') + '" stroke="' + INK + '" stroke-width="2.4" data-cell="0"/>';
        b += T(x + cwl[c] / 2, yy + rh2 / 2 + fs2 * 0.36, t, fs2, c === 0 ? '700' : '400', INK, 'middle', ' data-scale="1"');
        if (ring && ring[0] === rr && ring[1] === c - 1) b += '<rect x="' + r1(x + 4) + '" y="' + (yy + 4) + '" width="' + r1(cwl[c] - 8) + '" height="' + (rh2 - 8) + '" rx="' + (rh2 / 2 - 4) + '" fill="none" stroke="' + RED + '" stroke-width="3.6" data-ring="1"/>';
        x += cwl[c];
      });
      yy += rh2;
    });
    return { w: W, h: H, body: '<g data-part="ttable" data-look="yb59">' + b + '</g>' };
  }
  function tablePic(net, cols, ring) { var d = drawTable(net, cols, ring); return svg(d.w, d.h, d.body, 'a ' + (NETS[net].word) + ' timetable'); }
  function lead(N) { return N.look === 'yb63' ? 'Use the ' + N.name + ' timetable. ' : ''; }

  // ================================================================ the lessons' time lines
  // 'or' (_yb63.tline): times placed by the square root of their minutes; orange arcs with a label ('?' red); blanks = an
  // empty box under the tick. Each tick is <line data-tick="i">; its label <text data-tl="i">, or <rect data-tb="i">.
  function arrow(x2, y2, cx, cy, col) {
    var dx = x2 - cx, dy = y2 - cy, L = Math.sqrt(dx * dx + dy * dy) || 1, ux = dx / L, uy = dy / L, bx = x2 - ux * 14, by = y2 - uy * 14;
    return '<polygon points="' + r1(x2) + ',' + r1(y2) + ' ' + r1(bx - uy * 5) + ',' + r1(by + ux * 5) + ' ' + r1(bx + uy * 5) + ',' + r1(by - ux * 5) + '" fill="' + col + '"/>';
  }
  function lineOr(times, jumps, blanks) {
    var w = 560, fs = 32, gaps = [], sp = [], i;
    for (i = 0; i + 1 < times.length; i++) { gaps.push(Math.max(times[i + 1] - times[i], 1)); sp.push(Math.max(Math.sqrt(gaps[i]), 3.6)); }
    var tot = sp.reduce(function (a, x) { return a + x; }, 0), x0 = 50, x1 = w - 50, xs = [x0];
    sp.forEach(function (s) { xs.push(xs[xs.length - 1] + (x1 - x0) * s / tot); });
    var y0 = 40 + fs + 44, b = '<line x1="' + (x0 - 24) + '" y1="' + y0 + '" x2="' + (x1 + 24) + '" y2="' + y0 + '" stroke="' + INK + '" stroke-width="3"/>';
    xs.forEach(function (x, k) {
      b += '<line data-tick="' + k + '" x1="' + r1(x) + '" y1="' + (y0 - 12) + '" x2="' + r1(x) + '" y2="' + (y0 + 12) + '" stroke="' + INK + '" stroke-width="2.6"/>';
      if (blanks.indexOf(k) >= 0) b += '<rect data-tb="' + k + '" x="' + r1(x - fs * 1.6) + '" y="' + (y0 + 16) + '" width="' + r1(fs * 3.2) + '" height="' + r1(fs * 1.5) + '" rx="4" fill="white" stroke="' + INK + '" stroke-width="2.2"/>';
      else b += T(x, y0 + 18 + fs, hm(times[k]), fs, '700', INK, 'middle', ' data-tl="' + k + '"');
    });
    jumps.forEach(function (lab, k) {
      var xa = xs[k], xc = xs[k + 1], mid = (xa + xc) / 2;
      b += '<path d="M' + r1(xa + 3) + ',' + (y0 - 13) + ' Q' + r1(mid) + ',' + (y0 - 62) + ' ' + r1(xc - 3) + ',' + (y0 - 13) + '" fill="none" stroke="' + ORANGE + '" stroke-width="3.2"/>' + arrow(xc - 3, y0 - 13, mid, y0 - 62, ORANGE);
      b += T(mid, y0 - 46, lab, fs, '700', lab === '?' ? RED : INK, 'middle', ' data-jl="' + k + '"');
    });
    return { w: w, h: Math.round(y0 + 26 + fs * 1.6), body: '<g data-part="tline" data-look="or">' + b + '</g>' };
  }
  // 'bl' (_yb56.tline): positions 0..1 (by the minutes, no gap under 0.22); blue arcs; a label, or '' = a blue box above
  function lineBl(times, jumps, blanks, fmtT) {
    var w = 600, fs = 28, x0 = 72, y = 120, tot = times[times.length - 1] - times[0], ps = times.map(function (t) { return (t - times[0]) / tot; }), g = 0.25, n = ps.length, k;
    for (k = 1; k < n - 1; k++) ps[k] = Math.max(ps[k], ps[k - 1] + g);
    for (k = n - 2; k > 0; k--) ps[k] = Math.min(ps[k], ps[k + 1] - g);
    var X = function (p) { return x0 + w * p; }, b = '<line x1="' + (x0 - 20) + '" y1="' + y + '" x2="' + (x0 + w + 20) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="3"/>';
    ps.forEach(function (p, k) {
      b += '<line data-tick="' + k + '" x1="' + r1(X(p)) + '" y1="' + (y - 14) + '" x2="' + r1(X(p)) + '" y2="' + (y + 14) + '" stroke="' + INK + '" stroke-width="3"/>';
      if (blanks.indexOf(k) >= 0) b += '<rect data-tb="' + k + '" x="' + r1(X(p) - 62) + '" y="' + (y + 22) + '" width="124" height="' + Math.round(fs * 1.7) + '" fill="white" stroke="' + INK + '" stroke-width="2.4"/>';
      else b += T(X(p), y + 26 + fs * 0.7, (fmtT || hm)(times[k]), fs, '700', INK, 'middle', ' data-tl="' + k + '"');
    });
    jumps.forEach(function (lab, k) {
      var a = X(ps[k]), c = X(ps[k + 1]), mid = (a + c) / 2, hgt = Math.min(70, (c - a) * 0.45 + 20), cy = y - 6 - hgt * 1.6;
      b += '<path d="M' + r1(a) + ',' + (y - 6) + ' Q' + r1(mid) + ',' + r1(cy) + ' ' + r1(c - 4) + ',' + (y - 8) + '" fill="none" stroke="' + BLU + '" stroke-width="3.4"/>' + arrow(c, y - 6, mid, cy, BLU);
      if (lab) b += T(mid, y - 12 - hgt * 0.8 - 8, lab, fs - 2, '700', BLU, 'middle', ' data-jl="' + k + '"');
      else b += '<rect data-jb="' + k + '" x="' + r1(mid - 50) + '" y="' + r1(y - 22 - hgt * 0.8 - fs * 1.3) + '" width="100" height="' + Math.round(fs * 1.4) + '" fill="white" stroke="' + BLU + '" stroke-width="2.4"/>';
    });
    return { w: 2 * x0 + w, h: Math.round(y + 34 + fs * 1.7), body: '<g data-part="tline" data-look="bl">' + b + '</g>' };
  }
  function linePic(st, times, jumps, blanks, fmtT) {
    var d = st === 'bl' ? lineBl(times, jumps, blanks || [], fmtT) : lineOr(times, jumps, blanks || []);
    return svg(d.w, d.h, d.body, 'a time line');
  }

  // ================================================================ choices (Easier): 3 lettered choices, real mistakes
  // items [[text, why, sortKey]]: no repeats; sorted by the sort key (times / durations in order, as the mockup)
  function choices3(right, wrong) {
    var seen = {}, items = [right];
    seen[right[0]] = 1;
    wrong.forEach(function (w) { if (w && !seen[w[0]] && items.length < 3) { seen[w[0]] = 1; items.push(w); } });
    if (items.length < 3) return null;
    var sorted = items.slice().sort(function (a, b) { return a[2] - b[2]; });
    // the numbers in order put the answer in the middle nearly every time (one mistake too short, one too long): turn the
    // three round by their own values, so the answer is A, B or C (22 Dec audit)
    var turn = (right[2] * 7 + sorted[0][2] + sorted[2][2] * 3) % 3;
    sorted = sorted.slice(turn).concat(sorted.slice(0, turn));
    return { items: sorted.map(function (x) { return x[0]; }), right: sorted.indexOf(right), why: sorted.map(function (x) { return x === right ? '' : x[1]; }) };
  }
  function mistakeOf(ch) { return ch.items.map(function (x, i) { return i === ch.right ? '' : x + ' = ' + ch.why[i]; }).filter(Boolean).join('; ') + '.'; }

  var FORMS = ['abc', 'box', 'line'];
  function formTiers() { return FORMS.map(function (af) { return { af: af, simple: 1 }; }); }
  var WHO = [['Sara', 'She'], ['Huda', 'She'], ['Laila', 'She'], ['Omar', 'He'], ['Ali', 'He'], ['Noor', 'She'], ['Yousef', 'He'], ['Maha', 'She']];
  function anyCell(cols, c, i) { return cols[c] && cols[c][i] != null; }

  // the next train after time t at stop a (the lessons' "next bus": the first time in row a after t)
  function nextCol(cols, a, t) { for (var c = 0; c < cols.length; c++) if (cols[c][a] != null && cols[c][a] > t) return c; return -1; }
  // pick a stop a, a later stop b and a time t at a: the next train c stops at both, the one before it stops at a
  function pickNext(r, cols, minDur, maxDur) {
    var ns = cols[0].length, cand = [];
    for (var c = 1; c < cols.length; c++) for (var a = 0; a < ns - 1; a++) for (var b = a + 1; b < ns; b++) {
      if (!anyCell(cols, c, a) || !anyCell(cols, c, b)) continue;
      var pc = -1; for (var q = c - 1; q >= 0; q--) if (cols[q][a] != null) { pc = q; break; }
      if (pc < 0 || cols[c][a] - cols[pc][a] < 4) continue;
      var d = cols[c][b] - cols[c][a];
      if (minDur != null && (d < minDur || d > maxDur || d % 60 === 0 || !crosses(cols[c][a], cols[c][b]))) continue;
      cand.push([c, a, b, pc]);
    }
    if (!cand.length) return null;
    var z = pick(r, cand), t = cols[z[3]][z[1]] + ri(r, 1, cols[z[0]][z[1]] - cols[z[3]][z[1]] - 2);
    return { c: z[0], a: z[1], b: z[2], pc: z[3], t: t };
  }
  function crosses(s, e) { return Math.floor(s / 60) !== Math.floor(e / 60) && e % 60 !== 0 && s % 60 !== 0; }

  var D = {};
  // ================================================================ 1. read a time from the timetable
  // params: net (metro | bus | rbus | rtrain | rsbus), q (col | leaves | first | on | nextonly | latest | next: the lesson's
  // own question), ring (a red ring on the cell to start from, as the lesson's I Do), tier (0 abc, 1 box, 2 line)
  function baseQ(N) { return N.look === 'yb63' ? 'col' : 'first'; }
  D.tt_read = {
    label: 'Read a time from the timetable: Train 2 gets to the Museum at [][]:[][].', grades: ['G4'],
    defaults: { G4: 1 }, formLadder: true,
    tiers: formTiers,
    pick: function (r, t, P) {
      var net = NETS[P.net] ? P.net : 'metro', N = NETS[net];
      for (var tries = 0; tries < 200; tries++) {
        var cols = makeTable(r, net, false), ns = N.stops.length, nc = cols.length;
        var q = t.af === 'line' ? 'next' : t.af === 'abc' ? baseQ(N) : (P.q || baseQ(N));
        if (q === 'next' && t.af !== 'line') q = baseQ(N);
        var v = { net: net, cols: cols, af: t.af, q: q, ring: !!P.ring && t.af !== 'line', who: pick(r, WHO) };
        if (q === 'next' || q === 'nextonly') {
          var nx = pickNext(r, cols);
          if (!nx) continue;
          if (q === 'nextonly') { v.a = nx.a; v.t = nx.t; v.c = nx.c; v.ans = cols[nx.c][nx.a]; v.pc = nx.pc; }
          else { v.a = nx.a; v.b = nx.b; v.t = nx.t; v.c = nx.c; v.pc = nx.pc; v.ans = cols[nx.c][nx.b]; }
          return v;
        }
        if (q === 'latest') {
          // the latest bus from a that is at b by time T: bus c is at b before T, bus c + 1 after it
          var lc = [];
          for (var c = 0; c + 1 < nc; c++) for (var a = 0; a < ns - 1; a++) for (var b = a + 1; b < ns; b++)
            if (anyCell(cols, c, a) && anyCell(cols, c, b) && anyCell(cols, c + 1, a) && anyCell(cols, c + 1, b) && cols[c + 1][b] - cols[c][b] >= 4) lc.push([c, a, b]);
          if (!lc.length) continue;
          var z = pick(r, lc);
          v.c = z[0]; v.a = z[1]; v.b = z[2]; v.t = cols[z[0]][z[2]] + ri(r, 1, cols[z[0] + 1][z[2]] - cols[z[0]][z[2]] - 1);
          if (v.t % 5) v.t = Math.min(cols[z[0] + 1][z[2]] - 1, Math.ceil(v.t / 5) * 5);
          if (v.t <= cols[z[0]][z[2]]) continue;
          v.ans = cols[z[0]][z[1]];
          return v;
        }
        // read one cell: column c, from stop a (the first stop, or a stop given in the question) to stop b
        var cc = ri(r, 0, nc - 1), aa = q === 'on' || (q === 'leaves' && r() < 0.4) ? ri(r, 1, ns - 2) : 0, bb = ri(r, Math.max(1, aa + 1), ns - 1);
        if (q === 'col') aa = 0;
        if (!anyCell(cols, cc, aa) || !anyCell(cols, cc, bb)) continue;
        v.c = cc; v.a = aa; v.b = bb; v.ans = cols[cc][bb];
        if (t.af === 'abc') {
          // the wrong column (the same stop, the next or the last train), the wrong row (the same train, the next stop)
          var wc = [cc + 1, cc - 1].filter(function (x) { return x >= 0 && x < nc && anyCell(cols, x, bb); })[0];
          var wr = [bb + 1, bb - 1].filter(function (x) { return x > aa && x < ns && anyCell(cols, cc, x); })[0];
          if (wc == null || wr == null || cols[wc][bb] === cols[cc][wr]) continue;
          v.wc = wc; v.wr = wr;
        }
        return v;
      }
      throw new Error('tt_read: no problem');
    },
    build: function (v, P) {
      var N = NETS[v.net], cols = v.cols, S = N.stops, core = { meta: { look: N.look, net: v.net } }, q = v.q;
      var ring = v.ring && (q === 'first' || q === 'on') ? [v.a, v.c] : null;
      core.picture = tablePic(v.net, cols, ring);
      var ans = hm(v.ans), name = colName(N, cols, v.c), who = v.who || WHO[0], prompt, frame = null, steps = [];
      if (q === 'col') {
        prompt = lead(N) + 'Find when ' + name + ' gets to ' + at(S[v.b]) + '.';
        frame = name + ' gets to ' + at(S[v.b]) + ' at []:[].';
        steps = [{ text: 'Find the ' + name + ' column.', change: name, say: 'Put your finger on ' + name + ' at the top.' },
          { text: 'Find the ' + S[v.b] + ' row.', change: S[v.b], say: 'Find ' + at(S[v.b]) + ' at the side.' },
          { text: 'Read where they meet.', change: ans, say: name + ' gets to ' + at(S[v.b]) + ' at ' + ans + '.' }];
      } else if (q === 'leaves' || q === 'on' || q === 'first') {
        var st = hm(cols[v.c][v.a]);
        if (q === 'leaves') {
          prompt = lead(N) + name + ' leaves ' + at(S[v.a]) + ' at ' + st + '. Find when it gets to ' + at(S[v.b]) + '.';
          frame = name + ' gets to ' + at(S[v.b]) + ' at []:[].';
        } else if (q === 'first') {
          prompt = 'The ' + st + ' ' + N.word + ' leaves ' + at(S[0]) + '. ' + (v.af === 'abc' ? 'Circle the time it is at ' + at(S[v.b]) + '.' : 'Write the time it arrives at ' + at(S[v.b]) + '.');
          frame = 'It arrives at []:[].';
        } else {
          prompt = who[0] + ' is at ' + at(S[v.a]) + '. ' + who[1] + ' gets on the ' + st + ' ' + N.word + '. Write the time it arrives at ' + at(S[v.b]) + '.';
          frame = 'It arrives at []:[].';
        }
        steps = [{ text: 'Find ' + st + ' at ' + at(S[v.a]) + '.', change: st, say: 'That is the ' + N.word + '. Keep your finger on it.' },
          { text: 'Go down the same column.', change: S[v.b], say: 'Stay in this column. Stop at ' + at(S[v.b]) + '.' },
          { text: 'Read the time.', change: ans, say: 'It arrives at ' + at(S[v.b]) + ' at ' + ans + '.' }];
      } else if (q === 'nextonly') {
        prompt = lead(N) + 'It is ' + hm(v.t) + ' at ' + at(S[v.a]) + '. Find the time of the next ' + N.word + '.';
        frame = 'The next ' + N.word + ' is at []:[].';
        steps = [{ text: 'Find the ' + S[v.a] + ' row.', change: S[v.a], say: 'Read the times at ' + at(S[v.a]) + ' from left to right.' },
          { text: 'Find the first time after ' + hm(v.t) + '.', change: hm(cols[v.pc][v.a]) + ' is gone', say: hm(cols[v.pc][v.a]) + ' is before ' + hm(v.t) + '. That ' + N.word + ' has gone.' },
          { text: 'Write the next time.', change: ans, say: 'The next ' + N.word + ' is at ' + ans + '.' }];
        core.mistake = hm(cols[v.pc][v.a]) + ' = the ' + N.word + ' before ' + hm(v.t) + ': it has gone.';
      } else if (q === 'latest') {
        prompt = who[0] + ' must be at ' + at(S[v.b]) + ' by ' + hm(v.t) + '. ' + who[1] + ' waits at ' + at(S[v.a]) + '. Find the latest ' + N.word + ' ' + who[1].toLowerCase() + ' can take.';
        frame = 'The ' + N.word + ' at []:[]';
        steps = [{ text: 'Find the ' + S[v.b] + ' row.', change: S[v.b], say: 'Which ' + N.word + (N.word === 'bus' ? 'es' : 's') + ' get there by ' + hm(v.t) + '?' },
          { text: 'Find the last time before ' + hm(v.t) + '.', change: hm(cols[v.c][v.b]), say: hm(cols[v.c + 1][v.b]) + ' is too late.' },
          { text: 'Go up that column to ' + S[v.a] + '.', change: ans, say: 'The ' + N.word + ' at ' + ans + '.' }];
        core.mistake = hm(cols[v.c + 1][v.a]) + ' = this ' + N.word + ' gets to ' + at(S[v.b]) + ' after ' + hm(v.t) + '; ' + hm(cols[v.c][v.b]) + ' = the time it arrives, not the time it leaves.';
      } else { // next: the Harder rung (the lesson's own 2 steps), on a writing line
        var nxt = hm(cols[v.c][v.a]);
        prompt = lead(N) + who[0] + ' is at ' + at(S[v.a]) + ' at ' + hm(v.t) + '. ' + who[1] + ' gets on the next ' + N.word + '. ' +
          (N.look === 'yb63' ? 'Find when it gets to ' + at(S[v.b]) + '.' : 'Write the time it arrives at ' + at(S[v.b]) + '.');
        steps = [{ text: 'Find the ' + S[v.a] + ' row.', change: S[v.a], say: 'Read the times at ' + at(S[v.a]) + '.' },
          { text: 'Find the next ' + N.word + ' after ' + hm(v.t) + '.', change: nxt, say: hm(cols[v.pc][v.a]) + ' has gone. The next one is at ' + nxt + '.' },
          { text: 'Go down that column to ' + S[v.b] + '.', change: S[v.b], say: 'Stay in the same column.' },
          { text: 'Write the time.', change: ans, say: 'It gets to ' + at(S[v.b]) + ' at ' + ans + '.' }];
        var prev = cols[v.pc][v.b];
        core.mistake = (prev != null ? hm(prev) + ' = took the ' + N.word + ' before ' + hm(v.t) + ' (it has gone); ' : '') + nxt + ' = the time it leaves ' + at(S[v.a]) + ', not when it gets to ' + at(S[v.b]) + '.';
        core.prompt = prompt;
        core.line = timeForms(v.ans);
        core.ans = [ans];
        core.steps = steps;
        return core;
      }
      core.prompt = prompt;
      if (v.af === 'abc') {
        var wcN = colName(N, cols, v.wc);
        var ch = choices3([ans, '', v.ans], [[hm(cols[v.wc][v.b]), wcN + ' (the wrong column)', cols[v.wc][v.b]], [hm(cols[v.c][v.wr]), at(S[v.wr]) + ' (the wrong row)', cols[v.c][v.wr]]]);
        if (q === 'col') core.prompt = prompt + ' Circle the answer.';
        core.choices = ch;
        core.ans = [ans];
        core.mistake = mistakeOf(ch);
        steps[steps.length - 1] = { text: 'Circle the time.', change: ans, say: steps[steps.length - 1].say };
        core.steps = steps;
        return core;
      }
      core.frame = frame; core.ans = [two0(Math.floor(v.ans / 60)), two0(v.ans % 60)]; core.join = ':'; core.leak = 'joined';
      if (!core.mistake) {
        var oc = [v.c + 1, v.c - 1].filter(function (x) { return x >= 0 && x < cols.length && anyCell(cols, x, v.b); })[0];
        core.mistake = oc != null ? hm(cols[oc][v.b]) + ' = read across the row: ' + (N.look === 'yb63' ? colName(N, cols, oc) : 'the ' + hm(cols[oc][0]) + ' ' + N.word) + '.' : hm(cols[v.c][v.b - 1 >= 0 && cols[v.c][v.b - 1] != null ? v.b - 1 : v.b + 1]) + ' = read the wrong row.';
      }
      core.steps = steps;
      return core;
    }
  };

  // ================================================================ 2. how long? from the timetable
  // params: net, q (col: "Find how long Bus B takes from School to the Library." | first: "Find how long the 07:20 bus takes
  // from Palm Street to School." | at: "The 09:30 train is at the Park at 10:22. Find how long the trip from the Park to
  // City Center takes." | takes: "Ali takes the 09:10 train from Al Bahar to City Center. Find how long the trip takes."),
  // span (min: under an hour | hm: 1 h to 2 h), fw (hmin: [] h [] min | hour: [] hour [] minutes), tier
  function durFrame(N, span, fw) {
    if (span === 'hm') return N.look === 'yb63' ? (fw === 'hour' ? 'The duration is [] hour [] minutes.' : 'The duration is [] h [] min.') : (fw === 'hmin' ? '[] h [] min' : '[] hour [] minutes');
    return N.look === 'yb63' ? 'The duration is [] minutes.' : '[] minutes';
  }
  function durAns(d, span) { return span === 'hm' ? [String(Math.floor(d / 60)), String(d % 60)] : [String(d)]; }
  function countSteps(s, e, fw) {
    var J = countOn(s, e), st = [];
    st.push({ text: 'Count on from ' + hm(s) + ' to ' + hm(J[0].to) + '.', change: jumpLab(J[0].d), say: hm(s) + ' to ' + hm(J[0].to) + ' is ' + jumpLab(J[0].d) + '.' });
    if (J.length > 2) st.push({ text: 'Jump the whole hours.', change: J.slice(1, -1).map(function (j) { return jumpLab(j.d); }).join(' + '), say: hm(J[1].from) + ' to ' + hm(J[J.length - 2].to) + '.' });
    if (J.length > 1) st.push({ text: 'Count on to ' + hm(e) + '.', change: jumpLab(J[J.length - 1].d), say: hm(J[J.length - 1].from) + ' to ' + hm(e) + ' is ' + jumpLab(J[J.length - 1].d) + '.' });
    st.push({ text: 'Add the jumps.', change: J.map(function (j) { return jumpLab(j.d); }).join(' + ') + ' = ' + durText(e - s, fw), say: 'The duration is ' + durText(e - s, fw) + '.' });
    return st;
  }
  // the usual mistakes: subtracted like numbers (1015 - 950 = 65), only the last jump, the hours forgotten
  function likeNumbers(s, e) { return (Math.floor(e / 60) * 100 + e % 60) - (Math.floor(s / 60) * 100 + s % 60); }
  function durChoices(s, e, fw, extra, strat) {
    var d = e - s, J = countOn(s, e), last = J[J.length - 1].d, wr = [];
    var ln = likeNumbers(s, e);
    if (strat === 'hr') {
      // the whole hours first (08:10, 09:10, 09:16): the hours forgotten, one hour too many, subtracted like numbers
      var H = Math.floor(d / 60), m = d % 60;
      wr.push([durText(m, fw), 'forgot the hour' + (H > 1 ? 's' : ''), m]);
      wr.push([durText(d + 60, fw), 'jumped one hour too many', d + 60]);
      if (H > 1) wr.push([durText(d - 60, fw), 'jumped one hour too few', d - 60]);
      return choices3([durText(d, fw), '', d], wr);
    }
    if (J.length === 1) {
      // one jump inside the hour (08:10 to 08:37): counted on to the next o'clock, or read only the end's minutes
      wr.push([durText(60 - s % 60, fw), 'counted on to ' + hm(Math.ceil(s / 60) * 60), 60 - s % 60]);
      wr.push([durText(e % 60, fw), 'only read the minutes of ' + hm(e), e % 60]);
      wr.push([durText(s % 60 + e % 60, fw), 'added the minutes', s % 60 + e % 60]);
      return choices3([durText(d, fw), '', d], wr);
    }
    if (ln !== d) wr.push([d >= 60 && ln >= 100 && ln % 100 < 60 ? durText(Math.floor(ln / 100) * 60 + ln % 100, fw) : ln + ' minutes', hm(e).replace(':', '') + ' − ' + hm(s).replace(':', '') + ', subtracted like numbers', d >= 60 && ln >= 100 && ln % 100 < 60 ? Math.floor(ln / 100) * 60 + ln % 100 : ln]);
    if (J.length > 1) wr.push([durText(d - J[0].d, fw), 'only counted from ' + hm(J[1].from) + ' (missed the first jump)', d - J[0].d]);
    if (J.length > 1 && last !== d - J[0].d) wr.push([durText(last, fw), 'only the last jump', last]);
    if (d >= 60) wr.push([durText(d % 60, fw), 'forgot the hour', d % 60]);
    (extra || []).forEach(function (x) { wr.push(x); });
    return choices3([durText(d, fw), '', d], wr);
  }
  D.tt_long = {
    label: 'How long from the timetable: Bus B from School to the Library. [] minutes', grades: ['G4'],
    defaults: { G4: 1 }, formLadder: true,
    tiers: formTiers,
    pick: function (r, t, P) {
      var net = NETS[P.net] ? P.net : 'bus', N = NETS[net], span = P.span === 'hm' ? 'hm' : 'min';
      var lo = span === 'hm' ? 61 : 20, hi = span === 'hm' ? 119 : 59;
      for (var tries = 0; tries < 300; tries++) {
        var cols = makeTable(r, net, span === 'hm'), ns = N.stops.length, nc = cols.length, v = { net: net, cols: cols, af: t.af, span: span, fw: P.fw || (N.look === 'yb63' ? 'hmin' : 'hour'), who: pick(r, WHO) };
        if (t.af === 'line') {
          var nx = pickNext(r, cols, lo, hi);
          if (!nx) continue;
          v.q = 'next'; v.c = nx.c; v.a = nx.a; v.b = nx.b; v.t = nx.t; v.pc = nx.pc;
          return v;
        }
        var q = P.q || (N.look === 'yb63' ? 'col' : 'first');
        if (t.af === 'abc' && q === 'at') q = 'first';
        var cand = [];
        for (var c = 0; c < nc; c++) for (var a = 0; a < ns - 1; a++) for (var b = a + 1; b < ns; b++) {
          if ((q === 'first' || q === 'takes') && a !== 0) continue;
          if (q === 'at' && a === 0) continue;
          if (!anyCell(cols, c, a) || !anyCell(cols, c, b)) continue;
          var d = cols[c][b] - cols[c][a];
          if (d >= lo && d <= hi && crosses(cols[c][a], cols[c][b]) && (span !== 'hm' || (d % 60) >= 3)) cand.push([c, a, b]);
        }
        if (!cand.length) continue;
        var z = pick(r, cand);
        v.q = q; v.c = z[0]; v.a = z[1]; v.b = z[2];
        if (t.af === 'abc') {
          var s = cols[v.c][v.a], e = cols[v.c][v.b], oc = [v.c + 1, v.c - 1].filter(function (x) { return x >= 0 && x < nc && anyCell(cols, x, v.a) && anyCell(cols, x, v.b) && cols[x][v.b] - cols[x][v.a] !== e - s; })[0];
          var ex = oc != null ? [[durText(cols[oc][v.b] - cols[oc][v.a], v.fw), colName(N, cols, oc) + ' (the wrong column)', cols[oc][v.b] - cols[oc][v.a]]] : [];
          if (!durChoices(s, e, v.fw, ex)) continue;
        }
        return v;
      }
      throw new Error('tt_long: no problem');
    },
    build: function (v, P) {
      var N = NETS[v.net], cols = v.cols, S = N.stops, core = { meta: { look: N.look, net: v.net } }, who = v.who || WHO[0];
      var s = cols[v.c][v.a], e = cols[v.c][v.b], d = e - s, name = colName(N, cols, v.c), prompt;
      core.picture = tablePic(v.net, cols, null);
      var read = { text: 'Read ' + S[v.a] + ' and ' + S[v.b] + ' for ' + (N.look === 'yb63' ? name : 'this ' + N.word) + '.', change: hm(s) + ' and ' + hm(e), say: 'It leaves ' + at(S[v.a]) + ' at ' + hm(s) + ' and gets to ' + at(S[v.b]) + ' at ' + hm(e) + '.' };
      if (v.q === 'next') {
        prompt = lead(N) + who[0] + ' is at ' + at(S[v.a]) + ' at ' + hm(v.t) + '. ' + who[1] + ' gets on the next ' + N.word + '. Find how long the trip to ' + at(S[v.b]) + ' takes.';
        core.prompt = prompt;
        core.steps = [{ text: 'Find the next ' + N.word + ' at ' + S[v.a] + '.', change: hm(s), say: hm(cols[v.pc][v.a]) + ' has gone. The next one is at ' + hm(s) + '.' },
          { text: 'Go down that column to ' + S[v.b] + '.', change: hm(e), say: 'It gets to ' + at(S[v.b]) + ' at ' + hm(e) + '.' }].concat(countSteps(s, e, v.fw).slice(-1));
        core.steps[core.steps.length - 1].text = 'Count on from ' + hm(s) + ' to ' + hm(e) + '.';
        var pe = cols[v.pc][v.b], ln = likeNumbers(s, e);
        core.mistake = (pe != null && cols[v.pc][v.a] != null && pe - cols[v.pc][v.a] !== d ? durText(pe - cols[v.pc][v.a], v.fw) + ' = timed the ' + N.word + ' before ' + hm(v.t) + ' (it has gone); ' : '') + (ln !== d ? ln + ' = ' + hm(e).replace(':', '') + ' − ' + hm(s).replace(':', '') + ', subtracted like numbers.' : '');
        if (!core.mistake) core.mistake = durText(e - v.t, v.fw) + ' = counted from ' + hm(v.t) + ', not from when the ' + N.word + ' leaves.';
        core.line = durForms(d, v.fw);
        core.ans = [core.line[0]];
        return core;
      }
      if (v.q === 'col') prompt = lead(N) + 'Find how long ' + name + ' takes from ' + at(S[v.a]) + ' to ' + at(S[v.b]) + '.';
      else if (v.q === 'first') prompt = 'Find how long the ' + hm(s) + ' ' + N.word + ' takes from ' + at(S[v.a]) + ' to ' + at(S[v.b]) + '.';
      else if (v.q === 'at') prompt = 'The ' + hm(cols[v.c][0]) + ' ' + N.word + ' is at ' + at(S[v.a]) + ' at ' + hm(s) + '. Find how long the trip from ' + at(S[v.a]) + ' to ' + at(S[v.b]) + ' takes.';
      else prompt = who[0] + ' takes the ' + hm(s) + ' ' + N.word + ' from ' + at(S[v.a]) + ' to ' + at(S[v.b]) + '. Find how long the trip takes.';
      core.steps = [read].concat(countSteps(s, e, v.fw));
      if (core.steps.length > 6) core.steps.splice(2, 1);
      if (v.af === 'abc') {
        var nc = cols.length, oc = [v.c + 1, v.c - 1].filter(function (x) { return x >= 0 && x < nc && anyCell(cols, x, v.a) && anyCell(cols, x, v.b) && cols[x][v.b] - cols[x][v.a] !== d; })[0];
        var ch = durChoices(s, e, v.fw, oc != null ? [[durText(cols[oc][v.b] - cols[oc][v.a], v.fw), colName(N, cols, oc) + ' (the wrong column)', cols[oc][v.b] - cols[oc][v.a]]] : []);
        core.prompt = prompt + ' Circle the answer.';
        core.choices = ch; core.ans = [durText(d, v.fw)]; core.mistake = mistakeOf(ch);
        core.steps[core.steps.length - 1] = { text: 'Circle the duration.', change: durText(d, v.fw), say: core.steps[core.steps.length - 1].say };
        return core;
      }
      core.prompt = prompt;
      core.frame = durFrame(N, v.span, v.fw); core.ans = durAns(d, v.span); core.leak = 'joined'; core.meta.answerText = durText(d, v.fw);
      var l2 = likeNumbers(s, e), J2 = countOn(s, e);
      core.mistake = J2.length === 1 ? (60 - s % 60) + ' = counted on to the next o\'clock; ' + e % 60 + ' = only read the minutes of ' + hm(e) + '.' :
        (l2 !== d ? l2 + ' = ' + hm(e).replace(':', '') + ' − ' + hm(s).replace(':', '') + ', subtracted like numbers; ' : '') + J2[J2.length - 1].d + ' = only the last jump.';
      return core;
    }
  };

  // ================================================================ 3. how long? on a time line
  // params: st (or | bl: the lesson's time line), strat (oc: to the o'clock, the whole hours, the rest | hr: the whole hours,
  // then the rest | one: one jump inside the hour), span (min | hm), labs (q: a red ? on each jump | show: the jumps' minutes
  // | box: a box above each jump), mid (show | blank: the middle ticks), fw (hmin | hour), q (the lesson's question, {s} and
  // {e} the times), fr (the lesson's frame with [] for the boxes; show: the jumps then " = [] h [] min"), tier
  function lineTimes(s, e, strat) {
    if (strat === 'hr') { var H = Math.floor((e - s) / 60); return [s, s + H * 60, e]; }
    var J = countOn(s, e);
    return [s].concat(J.map(function (j) { return j.to; }));
  }
  function jumpsOf(times) { var o = []; for (var i = 0; i + 1 < times.length; i++) o.push(times[i + 1] - times[i]); return o; }
  D.tt_line = {
    label: 'How long on a time line: Find the duration from 10:45 to 11:10. [] minutes', grades: ['G4'],
    defaults: { G4: 1 }, formLadder: true,
    tiers: formTiers,
    pick: function (r, t, P) {
      var strat = P.strat || 'oc', span = strat === 'hr' ? 'hm' : strat === 'one' ? 'min' : P.span === 'hm' ? 'hm' : 'min';
      if (t.af === 'line' && strat === 'one') strat = 'oc';
      for (var tries = 0; tries < 200; tries++) {
        var s, e;
        if (strat === 'one') { var hh = ri(r, 7, 16); s = hh * 60 + ri(r, 1, 7) * 5; e = s + ri(r, 15, 45); if (Math.floor(e / 60) !== hh || e % 60 === 0) continue; }
        else if (strat === 'hr') { var H = span === 'hm' ? ri(r, 1, 2) : 1; s = ri(r, 7, 15) * 60 + ri(r, 1, 11) * 5; e = s + H * 60 + ri(r, 3, 29); }
        else if (span === 'hm') { s = ri(r, 7, 16) * 60 + ri(r, 30, 57); var a = 60 - s % 60; e = Math.ceil(s / 60) * 60 + 60 + ri(r, 3, 29); if (a + e % 60 >= 58 || a < 3) continue; }
        else { s = ri(r, 7, 16) * 60 + ri(r, 25, 57); var a2 = 60 - s % 60, b2 = ri(r, 3, 40); e = Math.ceil(s / 60) * 60 + b2; if (a2 < 3 || e - s < 12 || e - s > 59) continue; }
        if (s % 60 === 0 || e % 60 === 0 || e >= 22 * 60) continue;
        var v = { s: s, e: e, af: t.af, strat: strat, span: span };
        if (t.af === 'abc' && !durChoices(s, e, P.fw || (P.st === 'bl' ? 'hour' : 'hmin'), null, strat)) continue;
        return v;
      }
      throw new Error('tt_line: no problem');
    },
    build: function (v, P) {
      var st = P.st === 'bl' ? 'bl' : 'or', fw = P.fw || (st === 'bl' ? 'hour' : 'hmin'), s = v.s, e = v.e, d = e - s;
      var times = lineTimes(s, e, v.strat), J = jumpsOf(times), labs = P.labs || (st === 'bl' ? 'show' : 'q');
      var mids = times.map(function (x, i) { return i; }).slice(1, -1);
      var blankMid = v.af === 'line' || (P.mid === 'blank' && v.af !== 'abc');
      var lab = J.map(function (j) { return labs === 'show' && v.af !== 'line' ? jumpLab(j) : st === 'bl' ? '' : '?'; });
      if (labs === 'box' && st === 'or') lab = J.map(function () { return '?'; });
      var core = { meta: { look: st, strat: v.strat } };
      core.picture = linePic(st, times, lab, blankMid ? mids : []);
      var q = P.q || 'Find the duration from {s} to {e}.';
      var prompt = q.replace('{s}', hm(s)).replace('{e}', hm(e));
      var ocWord = v.strat === 'hr' ? 'Write the time in the box.' : 'Write the o\'clock in the box' + (mids.length > 1 ? 'es.' : '.');
      var steps;
      if (v.strat === 'hr') {
        steps = [{ text: 'Jump the whole hours from ' + hm(s) + '.', change: hm(times[1]), say: hm(s) + ' to ' + hm(times[1]) + ' is ' + jumpLab(J[0]) + '.' },
          { text: 'Count on to ' + hm(e) + '.', change: jumpLab(J[1]), say: hm(times[1]) + ' to ' + hm(e) + ' is ' + J[1] + ' minutes.' },
          { text: 'Add the jumps.', change: jumpLab(J[0]) + ' + ' + jumpLab(J[1]) + ' = ' + durText(d, fw), say: 'The trip takes ' + durText(d, fw) + '.' }];
      } else steps = countSteps(s, e, fw);
      if (v.af === 'line') {
        core.prompt = prompt + ' ' + ocWord;
        core.line = durForms(d, fw); core.ans = [core.line[0]];
        var ln = likeNumbers(s, e);
        core.mistake = (ln !== d && v.strat !== 'hr' ? ln + ' = ' + hm(e).replace(':', '') + ' − ' + hm(s).replace(':', '') + ', subtracted like numbers; ' : '') + J[J.length - 1] + ' = only the last jump.';
        core.steps = steps;
        return core;
      }
      if (v.af === 'abc') {
        var ch = durChoices(s, e, fw, null, v.strat);
        core.prompt = prompt + ' Circle the answer.';
        core.choices = ch; core.ans = [durText(d, fw)]; core.mistake = mistakeOf(ch);
        steps[steps.length - 1] = { text: 'Circle the duration.', change: durText(d, fw), say: steps[steps.length - 1].say };
        core.steps = steps;
        return core;
      }
      core.prompt = prompt;
      var fr = P.fr || (st === 'bl' ? (v.span === 'hm' ? '[] hour [] minutes' : '[] minutes') : (v.span === 'hm' ? 'The duration is [] h [] min.' : 'The duration is [] minutes.'));
      if (labs === 'show' && /=/.test(fr)) fr = J.map(jumpLab).join(' + ') + ' = ' + fr.split('=').slice(-1)[0].trim();
      if (v.span === 'hm') fr = fr.replace(/\[\] hours?\b/, Math.floor(d / 60) > 1 ? '[] hours' : '[] hour');
      core.frame = fr; core.ans = durAns(d, v.span); core.leak = 'joined'; core.meta.answerText = durText(d, fw);
      var l3 = likeNumbers(s, e);
      core.mistake = (l3 !== d && v.strat !== 'hr' ? l3 + ' = ' + hm(e).replace(':', '') + ' − ' + hm(s).replace(':', '') + ', subtracted like numbers; ' : '') + (J.length > 1 ? J[J.length - 1] + ' = only the last jump.' : (60 - s % 60) + ' = counted on to the next o\'clock.');
      core.steps = steps;
      return core;
    }
  };

  // ================================================================ 4. the time later, on a time line (G3)
  // params: pm (the lesson's 12-hour p.m. time: "It is 1:40 p.m."), tier
  function tstr(m, pm) { return pm ? h12(m) + ' ' + ampm(m) : hm(m); }
  D.tt_later = {
    label: 'The time later on a time line: It is 11:49. Find the time 52 minutes later.', grades: ['G3'],
    defaults: { G3: 1 }, formLadder: true,
    tiers: formTiers,
    pick: function (r, t, P) {
      for (var tries = 0; tries < 200; tries++) {
        var hh = P.pm ? ri(r, 13, 21) : ri(r, 7, 20), s = hh * 60 + ri(r, 30, 57), a = 60 - s % 60, n = ri(r, 15, 59), b = n - a;
        if (a < 3 || b < 3) continue;
        return { s: s, n: n, af: t.af, pm: !!P.pm };
      }
      throw new Error('tt_later: no problem');
    },
    build: function (v) {
      var s = v.s, n = v.n, e = s + n, oc = Math.ceil(s / 60) * 60, a = oc - s, b = e - oc, pm = v.pm, core = { meta: { look: 'bl' } };
      var line = v.af === 'line';
      core.picture = linePic('bl', [s, oc, e], line ? ['', ''] : ['+' + a + ' min', '+' + b + ' min'], line ? [1, 2] : [2], pm ? h12 : null);
      var prompt = 'It is ' + tstr(s, pm) + (pm ? '' : '.') + ' Find the time ' + n + ' minutes later.', ans = tstr(e, pm);
      var dot = function (x) { return /\.$/.test(x) ? x : x + '.'; };
      var steps = [{ text: 'Jump to the next o\'clock.', change: '+' + a + ' min', say: dot(tstr(s, pm) + ' + ' + a + ' minutes is ' + tstr(oc, pm)) },
        { text: 'Find the minutes left.', change: n + ' − ' + a + ' = ' + b, say: b + ' minutes are left to jump.' },
        { text: dot('Jump on from ' + tstr(oc, pm)), change: ans, say: dot(tstr(oc, pm) + ' + ' + b + ' minutes is ' + ans) }];
      var kept = Math.floor(s / 60) * 60 + b, plusOc = oc + n;
      if (v.af === 'abc') {
        var ch = choices3([ans, '', e], [[tstr(kept, pm), 'kept the hour', kept], [tstr(plusOc, pm), 'added all ' + n + ' minutes to ' + (pm ? h12(oc) : hm(oc)), plusOc]]);
        core.prompt = prompt + ' Circle the answer.';
        core.choices = ch; core.ans = [ans]; core.mistake = mistakeOf(ch); core.steps = steps;
        steps[2] = { text: 'Circle the time.', change: ans, say: steps[2].say };
        return core;
      }
      core.mistake = tstr(kept, pm) + ' = kept the hour; ' + tstr(plusOc, pm) + ' = added all ' + n + ' minutes to ' + (pm ? h12(oc) : hm(oc)) + '.';
      core.steps = steps;
      if (line) {
        core.prompt = prompt + ' Write the o\'clock in the box.';
        core.line = timeForms(e, pm); core.ans = [core.line[0]];
        return core;
      }
      core.prompt = prompt;
      core.frame = n + ' minutes later it is []:[]' + (pm ? ' ' + ampm(e) : '.');
      core.ans = pm ? [String(((Math.floor(e / 60) + 11) % 12) + 1), two0(e % 60)] : [two0(Math.floor(e / 60)), two0(e % 60)];
      core.join = ':'; core.leak = 'joined'; core.meta.answerText = ans;
      return core;
    }
  };

  // ================================================================ the lessons' own problems (demo_strands.html Original)
  var M = function (s) { return s == null ? null : +s.slice(0, 2) * 60 + +s.slice(3); };
  var CALC_METRO = [['09:50', '10:02', '10:18', '10:35'], ['10:20', '10:32', '10:48', '11:05'], ['10:50', null, '11:16', '11:33']].map(function (c) { return c.map(M); });
  var CALC_BUS = [['07:45', '07:58', '08:12', '08:30'], ['08:10', '08:23', '08:37', '08:55'], ['08:40', null, '09:06', '09:20']].map(function (c) { return c.map(M); });
  var READ_BUS = [['12:30', '12:37', '13:03', '13:20', '13:35'], ['13:30', '13:37', '14:03', '14:20', '14:35'], ['14:30', '14:37', '15:03', '15:20', '15:35']].map(function (c) { return c.map(M); });
  var READ_TRAIN = [['08:10', '08:41', '09:02', '09:16', '09:33'], ['08:30', null, '09:20', null, '09:49'], ['09:10', '09:41', '10:02', null, '10:31'], ['09:30', '10:01', '10:22', '10:36', '10:53']].map(function (c) { return c.map(M); });
  var READ_SBUS = [['06:40', '06:52', '07:05', '07:15'], ['07:00', '07:12', '07:25', '07:35'], ['07:20', '07:32', '07:45', '07:55']].map(function (c) { return c.map(M); });
  D.tt_read.demo = [
    { label: 'Calculate You Do 2: Train 2 to the Museum', params: { grade: 'G4', net: 'metro', q: 'col', tier: 1 },
      values: { net: 'metro', cols: CALC_METRO, af: 'box', q: 'col', c: 1, a: 0, b: 2, ans: M('10:48') }, src: 'G4_Calculate_with_timetables You Do 2: Use the metro timetable. Find when Train 2 gets to the Museum. (10:48)' },
    { label: 'Calculate I Do 2: Bus B leaves School at 08:10', params: { grade: 'G4', net: 'bus', q: 'leaves', tier: 1 },
      values: { net: 'bus', cols: CALC_BUS, af: 'box', q: 'leaves', c: 1, a: 0, b: 2, ans: M('08:37') }, src: 'G4_Calculate_with_timetables I Do 2: Bus B leaves School at 08:10. Find when it gets to the Park. (08:37)' },
    { label: 'Read I Do 1: the 12:30 bus to the Pool', params: { grade: 'G4', net: 'rbus', q: 'first', ring: 1, tier: 1 },
      values: { net: 'rbus', cols: READ_BUS, af: 'box', q: 'first', ring: true, c: 0, a: 0, b: 2, ans: M('13:03') }, src: 'G4_Read_and_interpret_timetables I Do 1: The 12:30 bus leaves the bus station. Write the time it arrives at the Pool. (13:03)' },
    { label: 'Read We Do 2: Omar gets on the 10:01 train', params: { grade: 'G4', net: 'rtrain', q: 'on', ring: 1, tier: 1 },
      values: { net: 'rtrain', cols: READ_TRAIN, af: 'box', q: 'on', ring: true, c: 3, a: 1, b: 3, ans: M('10:36'), who: ['Omar', 'He'] }, src: 'G4_Read_and_interpret_timetables We Do 2: Omar is at Souq Road. He gets on the 10:01 train. Write the time it arrives at the Museum. (10:36)' },
    { label: 'Read You Do 2: circle the time at the Market', params: { grade: 'G4', net: 'rsbus', q: 'first', tier: 0 },
      values: { net: 'rsbus', cols: READ_SBUS, af: 'abc', q: 'first', c: 0, a: 0, b: 2, ans: M('07:05'), wc: 1, wr: 3 }, src: 'G4_Read_and_interpret_timetables You Do 2: The 06:40 bus leaves Palm Street. Circle the time it is at the Market. (07:05)' },
    { label: 'Calculate Exit 2: the next bus at the Souq', params: { grade: 'G4', net: 'bus', q: 'nextonly', tier: 1 },
      values: { net: 'bus', cols: CALC_BUS, af: 'box', q: 'nextonly', c: 1, a: 1, pc: 0, t: M('08:20'), ans: M('08:23') }, src: 'G4_Calculate_with_timetables Exit 2: It is 08:20 at the Souq. Find the time of the next bus. (08:23)' },
    { label: 'Read You Do 4: the latest bus', params: { grade: 'G4', net: 'rsbus', q: 'latest', tier: 1 },
      values: { net: 'rsbus', cols: READ_SBUS, af: 'box', q: 'latest', c: 1, a: 1, b: 3, t: M('07:40'), ans: M('07:12'), who: ['Sara', 'She'] }, src: 'G4_Read_and_interpret_timetables You Do 4: Sara must be at School by 07:40. She waits at the Sports Club. Find the latest bus she can take. (07:12)' },
    { label: 'Read I Do 2: the next bus from the Health center', params: { grade: 'G4', net: 'rbus', q: 'next', tier: 2 },
      values: { net: 'rbus', cols: READ_BUS, af: 'line', q: 'next', c: 1, a: 3, b: 4, pc: 0, t: M('13:55'), ans: M('14:35'), who: ['Huda', 'She'] }, src: 'G4_Read_and_interpret_timetables I Do 2: Huda is at the Health center at 13:55. 1. Find the next bus. 2. Write the time it arrives at the Library. (14:20; 14:35)' }
  ];
  D.tt_long.demo = [
    { label: 'Calculate You Do 4: Train 1 from Al Wakra to the Stadium', params: { grade: 'G4', net: 'metro', q: 'col', span: 'min', tier: 1 },
      values: { net: 'metro', cols: CALC_METRO, af: 'box', q: 'col', span: 'min', fw: 'hmin', c: 0, a: 0, b: 3 }, src: 'G4_Calculate_with_timetables You Do 4: Find how long Train 1 takes from Al Wakra to the Stadium. (45 minutes)' },
    { label: 'Read You Do 3: the 07:20 bus to School', params: { grade: 'G4', net: 'rsbus', q: 'first', span: 'min', tier: 1 },
      values: { net: 'rsbus', cols: READ_SBUS, af: 'box', q: 'first', span: 'min', fw: 'hour', c: 2, a: 0, b: 3 }, src: 'G4_Read_and_interpret_timetables You Do 3: Find how long the 07:20 bus takes from Palm Street to School. (35)' },
    { label: 'Read You Do 7: Ali takes the 09:10 train', params: { grade: 'G4', net: 'rtrain', q: 'takes', span: 'hm', fw: 'hour', tier: 1 },
      values: { net: 'rtrain', cols: READ_TRAIN, af: 'box', q: 'takes', span: 'hm', fw: 'hour', c: 2, a: 0, b: 4, who: ['Ali', 'He'] }, src: 'G4_Read_and_interpret_timetables You Do 7: Ali takes the 09:10 train from Al Bahar to City Center. Find how long the trip takes. (1 hour 21 minutes)' }
  ];
  D.tt_line.demo = [
    { label: 'Calculate You Do 1: 10:45 to 11:10', params: { grade: 'G4', st: 'or', strat: 'oc', span: 'min', labs: 'q', tier: 1 },
      values: { s: M('10:45'), e: M('11:10'), af: 'box', strat: 'oc', span: 'min' }, src: 'G4_Calculate_with_timetables You Do 1: Find the duration from 10:45 to 11:10. (25 minutes)' },
    { label: 'Calculate You Do 3: 13:50 to 15:05', params: { grade: 'G4', st: 'or', strat: 'oc', span: 'hm', labs: 'q', fr: 'The duration is [] h [] min.', tier: 1 },
      values: { s: M('13:50'), e: M('15:05'), af: 'box', strat: 'oc', span: 'hm' }, src: 'G4_Calculate_with_timetables You Do 3: Find the duration from 13:50 to 15:05. (1 h 15 min)' },
    { label: 'Read We Do 3: the 08:10 train to the Museum', params: { grade: 'G4', st: 'bl', strat: 'hr', span: 'hm', labs: 'box', mid: 'blank', fw: 'hour', q: 'The {s} train leaves Al Bahar. Find how long the trip to the Museum takes.', fr: '[] hour [] minutes', tier: 1 },
      values: { s: M('08:10'), e: M('09:16'), af: 'box', strat: 'hr', span: 'hm' }, src: 'G4_Read_and_interpret_timetables We Do 3: The 08:10 train leaves Al Bahar. Find how long the trip to the Museum takes. (1 hour 6 minutes)' }
  ];
  D.tt_later.demo = [
    { label: 'G3 Hours, minutes and seconds I Do 3: 11:49 + 52 minutes', params: { grade: 'G3', tier: 1 },
      values: { s: M('11:49'), n: 52, af: 'box', pm: false }, src: 'G3_Hours_minutes_and_seconds I Do 3: It is 11:49. Find the time 52 minutes later. (12:41)' },
    { label: 'G3 Analogue and digital I Do 3: 1:40 p.m. + 35 minutes', params: { grade: 'G3', pm: 1, tier: 1 },
      values: { s: M('13:40'), n: 35, af: 'box', pm: true }, src: 'G3_Convert_between_analogue_and_digital_times I Do 3: It is 1:40 p.m. Find the time 35 minutes later. (2:15 p.m.)' }
  ];

  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'timetable', strandId: 'measurement', types: Object.keys(D), defs: D, util: { NETS: NETS, countOn: countOn, timeForms: timeForms, durForms: durForms, hm: hm } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.timetable = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
