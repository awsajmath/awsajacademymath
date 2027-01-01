/* Elementary Math: Regenerate engine, charts (Statistics and Data): problems that READ a bar chart, a block diagram, a
 * pictogram or tally marks / a tally chart.
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def) and uses Regen.kit.
 * Types:
 *   chart_bar    read a bar chart or block diagram: how many, how many more / fewer, the total, which is most / least  G1 to G5
 *   chart_pict   read a pictogram (the key: 1 icon = k, half and quarter icons as the lesson draws them)               G1 to G3
 *   chart_tally  count tally marks; read a tally chart (how many more, which has more)                                  G1 to G3
 *
 * Tim, 12 Dec: COPY THE LESSON'S OWN CHART. params.S is the lesson's chart style, read from the lesson's own picture by
 * lessons/regen/strands/charts_params.py: its colors (one or many), bars standing up or lying down, the scale step and
 * top, the title and axis words, the font sizes; a pictogram's icon, its color(s), its key and its table or rows look; a
 * tally chart's headings. The categories (apple, banana ...) are the lesson's own; the numbers are new and honest (a bar
 * ends exactly at its value on the scale; a half icon is half the icon's area).
 * params: S (style), ask (one | more | fewer | total | sum | most | least | more2 | count), q (the lesson's own question,
 * {a} {b} {c} = the categories it names), n (how many categories it names), unit (the printed word after the box:
 * "children", "more"), fr ('sentence': "[] − [] = []"), ch (circle | list, for most / least), nch, hl (1: the lesson
 * problem itself reads between the scale's marks).
 * The answer ladder (Tim): Easier = A/B/C choices whose wrong options are real mistakes (the bar next to it, the line
 * above, the icons counted without the key), Same = number boxes with the lesson's printed words, Harder = a writing line
 * whose key lists every right way; Harder reads a bar between the gridlines (the scale in 2s, or the lesson's own scale)
 * or a part of an icon. Most / least: the category names to circle at every level; the gap between the top two bars
 * shrinks one level at a time (Easier 4 units or more, Same 2, Harder 1: half a step).
 * The numbers on a scale (the axis, the key's "= 2") are marked data-scale="1": part of the tool, not the answer
 * (regen.js leaks). Solvers: charts_test.js (they read the bars against the axis, count icons times the key, count the
 * tally lines; never the engine's values).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('charts.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle;
  var INK = '#222', FONT = 'font-family="Andika, sans-serif"';
  var PAL = ['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828', '#8e44ad', '#f28c28'];
  var MINUS = '−';

  function r1(x) { return Math.round(x * 10) / 10; }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function T(x, y, s, fs, o) {
    o = o || {};
    return '<text x="' + r1(x) + '" y="' + r1(y) + '" ' + FONT + ' font-size="' + fs + '" font-weight="' + (o.w || '700') + '" fill="' + INK +
      '" text-anchor="' + (o.a || 'middle') + '"' + (o.rot ? ' transform="rotate(-90 ' + r1(x) + ' ' + r1(y) + ')"' : '') + (o.scale ? ' data-scale="1"' : '') +
      (o.lab ? ' data-label="1"' : '') + (o.tool ? ' data-tool="1"' : '') + (o.key ? ' data-keylabel="1"' : '') + '>' + esc(s) + '</text>';
  }
  function svg(w, h, body, label) {
    w = Math.ceil(w); h = Math.ceil(h);
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h + '" role="img" aria-label="' + label + '">' + body + '</svg>';
  }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function fill(q, names) {
    return String(q).replace(/\{([abc])(cap|low)?\}/g, function (m, k, c) { var s = names['abc'.indexOf(k)]; return s == null ? m : c === 'cap' ? cap(s) : c === 'low' && !/^[A-Z]{2}|^[A-Z][a-z]*[A-Z]/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s; });
  }
  function words(n, one, many) { return n === 1 ? one : many; }
  function list3(xs) { return xs.length <= 2 ? xs.join(' and ') : xs.slice(0, -1).join(', ') + ' and ' + xs[xs.length - 1]; }
  function nstr(v) { return String(v); }

  // ================================================================ the scale of a chart, and the values it can show
  // A chart's readable unit: a bar chart's step (s0), half a step (s1: the scale in 2s when the lesson's step is odd);
  // a pictogram's key (s0), a part of an icon (s1: half, or a quarter where the lesson draws quarters).
  function scaleOf(P, s1) {
    var S = P.S;
    if (P.kind === 'bar') {
      if (S.f === 'k') return { step: S.step, top: S.top, unit: 1, cell: 1 };
      if (!s1) return { step: S.step, top: S.top, unit: S.step };
      var hs = S.step % 2 ? 2 * S.step : S.step;
      return { step: hs, top: Math.ceil(S.top / hs) * hs, unit: hs / 2, half: 1 };
    }
    if (P.kind === 'pict') {
      var parts = S.parts > 1 ? S.parts : 1, M = Math.max(6, S.max || 6, NUM_ASK[P.ask] ? 0 : Math.ceil((catsOf(P).length + 2) * g2Of(P) / S.k) + 1);  // room for a gap of 4 and the rest below
      return { k: S.k, unit: s1 && parts > 1 ? S.k / parts : S.k, parts: s1 ? parts : 1, max: M };
    }
    return { unit: 1 };
  }
  // the gap between the top two (Easier, Same, Harder of a most / least question): 4 units or more, 2, 1 (the Harder unit)
  function g2Of(P) {
    var S = P.S;
    if (P.kind === 'bar') return S.f === 'k' ? 1 : (S.step % 2 ? S.step : S.step / 2);
    if (P.kind === 'pict') return S.parts > 1 ? S.k / S.parts : S.k;
    return 1;
  }
  // every value the chart can show (smallest first)
  function valuesOf(P, sc, s1) {
    var out = [], S = P.S, v;
    if (P.kind === 'bar') {
      // a block diagram has no half blocks: its Harder values are the big ones (the top half of the scale)
      if (S.f === 'k') { for (v = s1 ? Math.ceil(S.top / 2) : 1; v <= (s1 ? S.top : S.top - 1); v++) out.push(v); return out; }
      for (v = sc.unit; v <= sc.top - (sc.half ? sc.unit : 0) + 1e-9; v += sc.unit) out.push(Math.round(v * 100) / 100);
      return out;
    }
    if (P.kind === 'pict') { for (v = sc.unit; v <= sc.max * sc.k + 1e-9; v += sc.unit) out.push(Math.round(v * 100) / 100); return out; }
    if (P.S.f === 'm') { for (v = s1 ? 11 : 3; v <= (s1 ? 24 : 10); v++) out.push(v); return out; }
    for (v = s1 ? 6 : 2; v <= (s1 ? 19 : 12); v++) out.push(v);
    return out;
  }
  // a value between the marks (s1): a half step on a bar chart, a part of an icon on a pictogram
  function between(P, sc, v) { return P.kind === 'bar' ? (sc.half && Math.abs(v / sc.step - Math.round(v / sc.step)) > 1e-6) : P.kind === 'pict' ? Math.abs(v / sc.k - Math.round(v / sc.k)) > 1e-6 : false; }

  // ================================================================ drawing: bar charts (the lessons' two bar chart helpers)
  // S.f 'a': _yb54.bar_chart (bold scale numbers with tick marks, a title, the axis word turned); 'b': _yb55.bar_graph
  // (light gridlines, plain scale numbers, bold categories, optional turned axis word); 'k': a block diagram (one block per
  // child, empty blocks drawn light).
  // a font that fits its room: scale numbers one step apart, a category name in its slot
  function fitFs(fs, room) { return Math.max(12, Math.min(fs, Math.floor(room))); }
  function longest(cats) { return Math.max.apply(null, cats.map(function (c) { return String(c).length; })); }
  function barColor(S, i) { var c = S.cols && S.cols.length ? S.cols : PAL; return c[i % c.length]; }
  function drawBar(S, cats, vals, sc) {
    var n = cats.length, fs = S.fs || 24, cfs = S.cfs || fs, b = '', step = sc.step, top = sc.top, k, y, x;
    if (S.f === 'k') return drawBlocks(S, cats, vals, sc);
    var W = Math.max(S.w || 500, 300), Hh = Math.max(S.h || 300, 240);
    if (S.f === 'a' && S.o === 'h') {
      var L = 30 + Math.max.apply(null, cats.map(function (c) { return String(c).length; })) * cfs * 0.56, R = W - 24, T0 = 16 + (S.title ? 30 : 0);
      var B0 = Hh - 46 - (S.xlab ? 26 : 0), ph = B0 - T0, pw = R - L;
      for (k = 0; k * step <= top + 1e-9; k++) {
        x = L + pw * k * step / top;
        b += '<line x1="' + r1(x) + '" y1="' + T0 + '" x2="' + r1(x) + '" y2="' + B0 + '" stroke="#c9d1da" stroke-width="1.4"/>';
        b += T(x, B0 + fs + 8, k * step, fitFs(fs, pw * step / top / (String(top).length * 0.62)), { w: S.tw, scale: 1 });
        if (sc.half && k * step < top) { var xx = L + pw * (k + 0.5) * step / top; b += '<line x1="' + r1(xx) + '" y1="' + T0 + '" x2="' + r1(xx) + '" y2="' + B0 + '" stroke="#e3e8ee" stroke-width="1.2" stroke-dasharray="5 5"/>'; }
      }
      var slot = ph / n, bh = Math.min(slot * 0.6, 60);
      cfs = fitFs(cfs, slot * 0.9);
      cats.forEach(function (c, i) {
        var yy = T0 + slot * i + (slot - bh) / 2;
        if (vals[i]) b += '<rect x="' + r1(L) + '" y="' + r1(yy) + '" width="' + r1(pw * vals[i] / top) + '" height="' + r1(bh) + '" fill="' + barColor(S, i) + '" stroke="' + INK + '" stroke-width="2" data-bar="1"/>';
        b += T(L - 12, yy + bh / 2 + cfs * 0.36, c, cfs, { a: 'end', w: S.cw, lab: 1 });
      });
      b += '<path d="M' + r1(L) + ',' + (T0 - 6) + ' V' + B0 + ' H' + (R + 6) + '" fill="none" stroke="' + INK + '" stroke-width="2.6"/>';
      if (S.xlab) b += T((L + R) / 2, Hh - 8, S.xlab, fs);
      if (S.title) b += T(W / 2, 28, S.title, S.tfs || fs + 2);
      return svg(W, Hh, b, 'bar chart');
    }
    var lw = String(top).length * fs * 0.62;
    // room for every scale number at the lesson's own size: a scale in 1s to 10 makes the chart taller, not the numbers tiny
    Hh = Math.max(Hh, Math.min(560, top / step * fs * 1.25 + 110 + (S.title ? 30 : 0)));
    if (S.f === 'a') {
      var yfa = S.yfs || fs, L0 = Math.max(70, lw + 30) + (S.ylab ? Math.round(yfa * 1.1) : 0), B1 = Hh - 50 - (S.xlab ? 26 : 0), R0 = W - 14, T1 = 16 + (S.title ? 30 : 0);
      var ph2 = B1 - T1, pw2 = R0 - L0, sfa = fitFs(fs, ph2 * step / top * 0.8);
      for (k = 0; k * step <= top + 1e-9; k++) {
        y = B1 - ph2 * k * step / top;
        b += '<line x1="' + r1(L0) + '" y1="' + r1(y) + '" x2="' + r1(R0) + '" y2="' + r1(y) + '" stroke="#c9d1da" stroke-width="1.4"/>';
        b += '<line x1="' + r1(L0 - 8) + '" y1="' + r1(y) + '" x2="' + r1(L0) + '" y2="' + r1(y) + '" stroke="' + INK + '" stroke-width="2"/>';
        b += T(L0 - 12, y + sfa * 0.36, k * step, sfa, { a: 'end', w: S.tw, scale: 1 });
        if (sc.half && k * step < top) { var yh = B1 - ph2 * (k + 0.5) * step / top; b += '<line x1="' + r1(L0) + '" y1="' + r1(yh) + '" x2="' + r1(R0) + '" y2="' + r1(yh) + '" stroke="#e3e8ee" stroke-width="1.2" stroke-dasharray="5 5"/>'; }
      }
      var sl = pw2 / n, bw = Math.min(sl * 0.62, 90);
      cfs = fitFs(cfs, sl * 0.92 / (longest(cats) * 0.6));
      cats.forEach(function (c, i) {
        var xx = L0 + sl * i + (sl - bw) / 2;
        if (vals[i]) { var yy = B1 - ph2 * vals[i] / top; b += '<rect x="' + r1(xx) + '" y="' + r1(yy) + '" width="' + r1(bw) + '" height="' + r1(B1 - yy) + '" fill="' + barColor(S, i) + '" stroke="' + INK + '" stroke-width="2" data-bar="1"/>'; }
        b += T(L0 + sl * i + sl / 2, B1 + cfs + 8, c, cfs, { w: S.cw, lab: 1 });
      });
      b += '<path d="M' + r1(L0) + ',' + (T1 - 6) + ' V' + r1(B1) + ' H' + r1(R0) + '" fill="none" stroke="' + INK + '" stroke-width="2.6"/>';
      if (S.ylab) b += T(Math.round(yfa * 1.05 + 4), (T1 + B1) / 2, S.ylab, yfa, { rot: 1 });
      if (S.xlab) b += T((L0 + R0) / 2, Hh - 10, S.xlab, fs);
      if (S.title) b += T(W / 2, 28, S.title, S.tfs || fs + 2);
      return svg(W, Hh, b, 'bar chart');
    }
    // 'b': _yb55.bar_graph
    var yfb = S.yfs || fs - 2, x0 = Math.max(S.ylab ? 96 : 70, lw + (S.ylab ? 30 + Math.round(yfb * 1.1) : 22)), y0 = 18, Hg = Hh - 38 - cfs, gap = S.gap || 36;
    var sfb = fitFs(fs, Hg * step / top * 0.8);
    var cw = Math.min(S.bw || 104, (W - 8 - x0 - gap) / n - gap);
    if (cw < 40) { cw = 40; }
    cfs = fitFs(cfs, (cw + gap) * 0.95 / (longest(cats) * 0.6));
    var Wd = x0 + n * (cw + gap) + gap + 8;
    for (k = 0; k * step <= top + 1e-9; k++) {
      y = y0 + Hg - Hg * k * step / top;
      b += '<line x1="' + r1(x0) + '" y1="' + r1(y) + '" x2="' + r1(x0 + n * (cw + gap) + gap) + '" y2="' + r1(y) + '" stroke="#b9c6d3" stroke-width="1.6"/>';
      b += T(x0 - 10, y + sfb * 0.36, k * step, sfb, { a: 'end', w: S.tw || '400', scale: 1 });
      if (sc.half && k * step < top) { var yq = y0 + Hg - Hg * (k + 0.5) * step / top; b += '<line x1="' + r1(x0) + '" y1="' + r1(yq) + '" x2="' + r1(x0 + n * (cw + gap) + gap) + '" y2="' + r1(yq) + '" stroke="#dbe3eb" stroke-width="1.2" stroke-dasharray="5 5"/>'; }
    }
    cats.forEach(function (c, i) {
      var xx = x0 + gap + i * (cw + gap);
      if (vals[i]) b += '<rect x="' + r1(xx) + '" y="' + r1(y0 + Hg - Hg * vals[i] / top) + '" width="' + r1(cw) + '" height="' + r1(Hg * vals[i] / top) + '" fill="' + barColor(S, i) + '" stroke="' + INK + '" stroke-width="2.4" data-bar="1"/>';
      b += T(xx + cw / 2, y0 + Hg + cfs + 10, c, cfs, { w: S.cw || '700', lab: 1 });
    });
    b += '<line x1="' + r1(x0) + '" y1="' + (y0 - 6) + '" x2="' + r1(x0) + '" y2="' + r1(y0 + Hg) + '" stroke="' + INK + '" stroke-width="3"/>';
    b += '<line x1="' + r1(x0) + '" y1="' + r1(y0 + Hg) + '" x2="' + r1(x0 + n * (cw + gap) + gap) + '" y2="' + r1(y0 + Hg) + '" stroke="' + INK + '" stroke-width="3"/>';
    if (S.ylab) b += T(Math.round(yfb * 1.05 + 4), y0 + Hg / 2, S.ylab, yfb, { rot: 1 });
    return svg(Wd, y0 + Hg + cfs + 20, b, 'bar chart');
  }
  // a block diagram (_yb36.blocks): one block per child in a column, the empty blocks light, the scale on the left
  function drawBlocks(S, cats, vals, sc) {
    var n = cats.length, fs = S.fs || 22, cfs = S.cfs || fs, top = sc.top, b = '';
    var cw = Math.max(70, Math.min(96, Math.max.apply(null, cats.map(function (c) { return String(c).length; })) * cfs * 0.6 + 12));
    var ch = Math.max(24, Math.min(30, 300 / top)), x0 = 46, y0 = 25;
    cats.forEach(function (c, i) {
      var x = x0 + i * cw;
      for (var j = 0; j < top; j++) {
        var on = j < vals[i], y = y0 + (top - 1 - j) * ch;
        b += '<rect x="' + r1(x) + '" y="' + r1(y) + '" width="' + r1(cw) + '" height="' + r1(ch) + '" fill="' + (on ? barColor(S, i) : 'white') + '" stroke="' + (on ? INK : '#9a9a9a') + '" stroke-width="' + (on ? 1.8 : 1.2) + '"' + (on ? ' data-block="1"' : '') + '/>';
      }
      b += T(x + cw / 2, y0 + top * ch + cfs + 8, c, cfs, { w: S.cw || '700', lab: 1 });
    });
    var sfk = fitFs(fs, ch * sc.step * 0.62);
    for (var k = 0; k <= top; k += sc.step) b += T(x0 - 8, y0 + (top - k) * ch + sfk * 0.36, k, sfk, { a: 'end', w: S.tw || '400', scale: 1 });
    b += '<line x1="' + x0 + '" y1="' + r1(y0 + top * ch) + '" x2="' + r1(x0 + n * cw) + '" y2="' + r1(y0 + top * ch) + '" stroke="' + INK + '" stroke-width="2.4"/>';
    return svg(x0 + n * cw + 8, y0 + top * ch + cfs + 16, b, 'block diagram');
  }

  // ================================================================ drawing: pictograms (_yb52.pictogram, _yb55.pic_graph)
  function symPts(kind, cx, cy, s) {
    var h = s / 2, pts = [], i;
    if (kind === 'triangle') return [[cx, cy - h * 0.9], [cx + h * 0.95, cy + h * 0.8], [cx - h * 0.95, cy + h * 0.8]];
    if (kind === 'star') { for (i = 0; i < 10; i++) { var rr = i % 2 ? h * 0.45 : h, a = (-90 + 36 * i) * Math.PI / 180; pts.push([cx + rr * Math.cos(a), cy + rr * Math.sin(a)]); } return pts; }
    return [[cx - h * 0.85, cy - h * 0.85], [cx + h * 0.85, cy - h * 0.85], [cx + h * 0.85, cy + h * 0.85], [cx - h * 0.85, cy + h * 0.85]];
  }
  // the left part of a polygon (x <= xc), as its own polygon (no clipPath)
  function clipLeft(pts, xc) {
    var out = [];
    for (var i = 0; i < pts.length; i++) {
      var a = pts[i], b = pts[(i + 1) % pts.length], ina = a[0] <= xc + 1e-9, inb = b[0] <= xc + 1e-9;
      if (ina) out.push(a);
      if (ina !== inb) { var t = (xc - a[0]) / (b[0] - a[0]); out.push([xc, a[1] + t * (b[1] - a[1])]); }
    }
    return out;
  }
  function polyStr(pts) { return pts.map(function (p) { return r1(p[0]) + ',' + r1(p[1]); }).join(' '); }
  // the x where the left part of the polygon has share f of its area (found by halving: the lessons' half star is a half)
  function areaOf(pts) { var a = 0; for (var i = 0; i < pts.length; i++) { var p = pts[i], q = pts[(i + 1) % pts.length]; a += p[0] * q[1] - q[0] * p[1]; } return Math.abs(a) / 2; }
  function cutFor(pts, f) {
    var xs = pts.map(function (p) { return p[0]; }), lo = Math.min.apply(null, xs), hi = Math.max.apply(null, xs), A = areaOf(pts);
    for (var i = 0; i < 40; i++) { var m = (lo + hi) / 2; if (areaOf(clipLeft(pts, m)) < f * A) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }
  function sym(kind, cx, cy, s, col, part) {
    var st = ' stroke="' + INK + '" stroke-width="2.2" data-icon="1"', h = s / 2;
    if (kind === 'circle') {
      var r = h * 0.9;
      if (part >= 1) return '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(r) + '" fill="' + col + '"' + st + '/>';
      // a part of a circle: a slice from the top, clockwise (the lessons' quarter, half and three quarters)
      var a = 2 * Math.PI * part, ex = cx + r * Math.sin(a), ey = cy - r * Math.cos(a);
      return '<path d="M' + r1(cx) + ',' + r1(cy) + ' L' + r1(cx) + ',' + r1(cy - r) + ' A' + r1(r) + ',' + r1(r) + ' 0 ' + (part > 0.5 ? 1 : 0) + ' 1 ' + r1(ex) + ',' + r1(ey) + ' Z" fill="' + col + '"' + st + '/>';
    }
    var pts = symPts(kind, cx, cy, s);
    if (part < 1) pts = clipLeft(pts, cutFor(pts, part));
    if (kind === 'square' && part >= 1) return '<rect x="' + r1(cx - h * 0.85) + '" y="' + r1(cy - h * 0.85) + '" width="' + r1(s * 0.85) + '" height="' + r1(s * 0.85) + '" fill="' + col + '"' + st + '/>';
    return '<polygon points="' + polyStr(pts) + '" fill="' + col + '"' + st + '/>';
  }
  function icons(S, n, sc, x, cy, gap, col) {
    // n icons' worth (n may end in a part: 3.5, 2.25), left to right from x
    var b = '', full = Math.floor(n + 1e-9), part = Math.round((n - full) * 4) / 4, s = S.s || 40;
    for (var j = 0; j < full + (part > 0 ? 1 : 0); j++) b += sym(S.sym, x + s / 2 + j * (s + gap), cy, s, col, j === full ? part : 1);
    return b;
  }
  function keyText(S) { return '= ' + S.k + ' ' + S.unit; }
  function drawPict(S, cats, vals, sc) {
    var fs = S.fs || 26, s = S.s || 40, b = '', most = Math.max.apply(null, vals.map(function (v) { return v / S.k; }).concat([5]));
    var slots = Math.max(5, Math.ceil(most - 1e-9));
    if (S.f === 'r') {
      // rows (pic_graph): the label column, one row per category, the key under it
      // the label column fits its longest label ("Monday", "Team A" crossed the line at 120; 22 Dec audit)
      var lw = Math.max(S.lw || 120, Math.round(Math.max.apply(null, cats.map(function (c) { return String(c).length; })) * fs * 0.58 + 22)), rh = S.rh || s + 18, gap = s * 0.22, Wd = Math.max(S.w || 0, lw + 20 + slots * (s + gap) + 12), y;
      cats.forEach(function (c, i) {
        y = 6 + i * rh;
        b += '<rect x="4" y="' + y + '" width="' + (Wd - 8) + '" height="' + rh + '" fill="white" stroke="' + INK + '" stroke-width="2"/>';
        b += '<line x1="' + lw + '" y1="' + y + '" x2="' + lw + '" y2="' + (y + rh) + '" stroke="' + INK + '" stroke-width="2"/>';
        b += T(lw / 2, y + rh / 2 + fs * 0.36, c, fs, { lab: 1 });
        b += icons(S, vals[i] / S.k, sc, lw + 14, y + rh / 2, gap, (S.cols && S.cols[i]) || S.col);
      });
      var ky = 6 + cats.length * rh + 14 + s / 2;
      b += T(lw - 14, ky + fs * 0.36, 'Key:', fs, { a: 'end' }) + sym(S.sym, lw + 14 + s / 2, ky, s, S.col, 1) + T(lw + 26 + s, ky + fs * 0.36, keyText(S), fs, { a: 'start', scale: 1 });
      return svg(Wd, ky + s / 2 + 10, b, 'pictogram');
    }
    // a table (pictogram): the key above on the right, a heading row, the category and its icons in each row
    var head = S.head || ['', ''], rh2 = s + 20, gap2 = s * 0.22;
    var cw0 = Math.max(130, Math.round(Math.max.apply(null, cats.concat([head[0]]).map(function (c) { return String(c).length; })) * fs * 0.58 + 26));
    var cw1 = Math.max(Math.round(slots * (s + gap2) + 24), Math.round(String(head[1]).length * fs * 0.55 + 20));
    var Wt = cw0 + cw1 + 4, kt = keyText(S), kw = 6 + fs * 2.4 + s + 12 + kt.length * fs * 0.52 + 10, y0 = s + 28;
    var kx = Wt - kw - 2, ky2 = s / 2 + 10;
    b += T(kx + 6, ky2 + fs * 0.36, 'Key:', fs, { a: 'start' }) + sym(S.sym, kx + 6 + fs * 2.4 + s / 2, ky2, s, S.col, 1) + T(kx + 6 + fs * 2.4 + s + 12, ky2 + fs * 0.36, kt, fs, { a: 'start', scale: 1 });
    [[2, cw0, head[0]], [2 + cw0, cw1, head[1]]].forEach(function (c) {
      b += '<rect x="' + c[0] + '" y="' + y0 + '" width="' + c[1] + '" height="' + rh2 + '" fill="#dcebfa" stroke="' + INK + '" stroke-width="2.2"/>' + T(c[0] + c[1] / 2, y0 + rh2 / 2 + fs * 0.36, c[2], fs);
    });
    cats.forEach(function (c, i) {
      var y = y0 + (i + 1) * rh2;
      b += '<rect x="2" y="' + y + '" width="' + cw0 + '" height="' + rh2 + '" fill="white" stroke="' + INK + '" stroke-width="2.2"/>' + T(2 + cw0 / 2, y + rh2 / 2 + fs * 0.36, c, fs, { lab: 1 });
      b += '<rect x="' + (2 + cw0) + '" y="' + y + '" width="' + cw1 + '" height="' + rh2 + '" fill="white" stroke="' + INK + '" stroke-width="2.2"/>';
      b += icons(S, vals[i] / S.k, sc, 2 + cw0 + 14, y + rh2 / 2, gap2, (S.cols && S.cols[i]) || S.col);
    });
    return svg(Math.max(Wt + 2, kx + kw + 4), y0 + (cats.length + 1) * rh2 + 4, b, 'pictogram');
  }

  // ================================================================ drawing: tally marks (_yb36.tally_marks) and tally charts
  function marks(n, h, step, gx, x0, y0, sw) {
    var b = '', x = x0, k = 0;
    while (n > 0) {
      k = Math.min(5, n);
      for (var i = 0; i < Math.min(4, k); i++) b += '<line x1="' + r1(x + i * step) + '" y1="' + r1(y0) + '" x2="' + r1(x + i * step) + '" y2="' + r1(y0 + h) + '" stroke="' + INK + '" stroke-width="' + sw + '" stroke-linecap="round"/>';
      if (k === 5) { b += '<line x1="' + r1(x - 6) + '" y1="' + r1(y0 + h * 0.82) + '" x2="' + r1(x + 3 * step + 6) + '" y2="' + r1(y0 + h * 0.18) + '" stroke="' + INK + '" stroke-width="' + sw + '" stroke-linecap="round"/>'; x += 4 * step + gx; }
      else x += k * step + gx * 0.3;
      n -= k;
    }
    return { b: b, w: Math.max(0, x - x0 - (k === 5 ? gx : gx * 0.3)) };
  }
  function drawTallyMarks(S, n) {
    var h = S.mh || 50, step = S.ms || 13, gx = S.mg || 22, sw = S.sw || 3.2, m = marks(n, h, step, gx, 10, 8, sw);
    return svg(m.w + 22, h + 16, '<g data-part="tally">' + m.b + '</g>', 'tally marks');
  }
  function drawTallyChart(S, cats, vals) {
    var fs = S.fs || 26, head = S.head || ['', 'Tally'], rh = 52, w0 = Math.max(150, Math.round(Math.max.apply(null, cats.concat([head[0]]).map(function (c) { return String(c).length; })) * fs * 0.6 + 30));
    var mw = Math.max.apply(null, vals.map(function (v) { return marks(v, rh * 0.62, 11, 17, 0, 0, 3.2).w; }));
    var w1 = Math.max(200, Math.round(mw + 40)), b = '';
    [[2, w0, head[0]], [2 + w0, w1, head[1]]].forEach(function (c) { b += '<rect x="' + c[0] + '" y="2" width="' + c[1] + '" height="' + rh + '" fill="#dcebfa" stroke="' + INK + '" stroke-width="2.2"/>' + T(c[0] + c[1] / 2, 2 + rh / 2 + fs * 0.36, c[2], fs); });
    cats.forEach(function (c, i) {
      var y = 2 + (i + 1) * rh, m = marks(vals[i], rh * 0.62, 11, 17, 0, 0, 3.2);
      b += '<rect x="2" y="' + y + '" width="' + w0 + '" height="' + rh + '" fill="white" stroke="' + INK + '" stroke-width="2.2"/>' + T(2 + w0 / 2, y + rh / 2 + fs * 0.36, c, fs, { lab: 1 });
      b += '<rect x="' + (2 + w0) + '" y="' + y + '" width="' + w1 + '" height="' + rh + '" fill="white" stroke="' + INK + '" stroke-width="2.2"/>';
      b += '<g data-part="row' + i + '" transform="translate(' + r1(2 + w0 + 24) + ',' + r1(y + rh * 0.19) + ')">' + m.b + '</g>';
    });
    return svg(w0 + w1 + 4, 2 + (cats.length + 1) * rh + 2, b, 'tally chart');
  }

  // ================================================================ the problem
  function kindOf(type) { return type === 'chart_bar' ? 'bar' : type === 'chart_pict' ? 'pict' : 'tally'; }
  var NUM_ASK = { one: 1, more: 1, fewer: 1, total: 1, sum: 1, count: 1 };
  function tiersOf(P) {
    if (!NUM_ASK[P.ask]) return [{ s: 0, af: 'pick0', g: 4 }, { s: 0, af: 'pick1', g: 2 }, { s: 1, af: 'pick2', g: 1 }];
    if (P.hl) return [{ s: 1, af: 'abc' }, { s: 1, af: 'box' }, { s: 1, af: 'line' }];
    return [{ s: 0, af: 'abc' }, { s: 0, af: 'box' }, { s: 1, af: 'line' }];
  }
  function catsOf(P) { return (P.S && P.S.cats) || ['A', 'B', 'C']; }
  function normP(type, P) {
    var Q = Object.assign({}, P);
    Q.kind = kindOf(type);
    Q.S = Object.assign({}, P.S || defaultS(type, P));
    Q.ask = P.ask || (Q.kind === 'tally' && Q.S.f === 'm' ? 'count' : 'one');
    return Q;
  }
  function defaultS(type) {
    if (type === 'chart_bar') return { f: 'a', o: 'v', w: 500, h: 360, fs: 24, tw: '700', cfs: 24, cw: '700', step: 1, top: 10, cols: PAL.slice(0, 4), cats: ['apple', 'banana', 'grapes', 'orange'], title: 'Our favorite fruit', tfs: 26, ylab: 'children', yfs: 24 };
    if (type === 'chart_pict') return { f: 't', sym: 'circle', k: 1, unit: 'child', fs: 26, s: 40, col: '#f2c300', cats: ['yellow', 'green', 'blue', 'purple'], head: ['Color', 'Number of children'], parts: 1 };
    return { f: 'm' };
  }

  // the values of every category: distinct, the asked ones placed as the tier needs
  function pickValues(r, P, t) {
    var sc = scaleOf(P, !!t.s), all = valuesOf(P, sc, !!t.s), cats = catsOf(P), n = cats.length;
    var grid = all.filter(function (v) { return !between(P, sc, v); }), half = all.filter(function (v) { return between(P, sc, v); });
    if (P.kind === 'tally' && P.S.f === 'm') return { sc: sc, vals: [pick(r, all)], idx: [0] };
    for (var tries = 0; tries < 400; tries++) {
      var idx = shuffle(r, cats.map(function (c, i) { return i; })), vals = new Array(n), ok = true;
      if (!NUM_ASK[P.ask]) {
        // most / least: the right one and the runner-up exactly the tier's gap apart (Easier: 4 units or more)
        var g2 = g2Of(P), gap = t.g * g2, pool = t.s ? all : grid, right = idx[0], second = idx[1];
        var most = P.ask !== 'least';
        var cand = pool.filter(function (v) { return pool.some(function (w) { return t.g >= 4 ? (most ? v - w >= gap : w - v >= gap) : Math.abs((most ? v - w : w - v) - gap) < 1e-9; }); });
        if (t.s && half.length) cand = cand.filter(function (v) { return between(P, sc, v); });
        if (!cand.length) return null;
        vals[right] = pick(r, cand);
        var sec = pool.filter(function (w) { return t.g >= 4 ? (most ? vals[right] - w >= gap : w - vals[right] >= gap) : Math.abs((most ? vals[right] - w : w - vals[right]) - gap) < 1e-9; });
        if (!sec.length) continue;
        vals[second] = pick(r, sec);
        var rest = pool.filter(function (w) { return most ? w < vals[second] - 1e-9 : w > vals[second] + 1e-9; });
        for (var j = 2; j < n; j++) {
          var opts = rest.filter(function (w) { return vals.indexOf(w) < 0; });
          if (!opts.length) { ok = false; break; }
          vals[idx[j]] = pick(r, opts);
        }
        if (!ok) continue;
        return { sc: sc, vals: vals, idx: [right, second] };
      }
      var need = P.ask === 'one' ? 1 : P.ask === 'total' ? 0 : P.ask === 'sum' && P.nm && P.nm.length === 3 ? 3 : 2;
      var asked = idx.slice(0, need);
      // the asked ones first (distinct), then the others (distinct while the scale has room; a short scale repeats one)
      var order = asked.concat(idx.filter(function (i) { return asked.indexOf(i) < 0; }));
      for (var oi = 0; oi < n; oi++) {
        var i = order[oi], isAsk = asked.indexOf(i) >= 0;
        // the asked bars: between the marks on the Harder chart, on the marks otherwise; the others: on the marks
        var hp = half;
        // a Harder pictogram row: whole icons and a part (not a part alone), when the key leaves room
        if (P.kind === 'pict' && half.some(function (w) { return w > sc.k; })) hp = half.filter(function (w) { return w > sc.k; });
        var pool2 = (isAsk && t.s && half.length ? hp : grid).filter(function (w) { return vals.indexOf(w) < 0; });
        if (P.ask === 'total' && t.s && i === idx[0] && half.length) pool2 = half.filter(function (w) { return vals.indexOf(w) < 0; });
        if (!pool2.length && !isAsk) pool2 = grid.filter(function (w) { return asked.every(function (a) { return vals[a] !== w; }); });
        if (!pool2.length) { ok = false; break; }
        vals[i] = pick(r, pool2);
      }
      if (!ok) continue;
      if ((P.ask === 'more' || P.ask === 'fewer') && P.ask === 'more' ? vals[asked[0]] <= vals[asked[1]] : (P.ask === 'fewer' && vals[asked[0]] >= vals[asked[1]])) {
        var tmp = vals[asked[0]]; vals[asked[0]] = vals[asked[1]]; vals[asked[1]] = tmp;
      }
      // a printed word ("[ ] children") reads wrong after 1: no answer of 1 when the lesson prints a word
      var av = asked.map(function (i) { return vals[i]; });
      var ans1 = P.ask === 'one' ? av[0] : P.ask === 'total' ? sumOf(vals) : (P.ask === 'more' || P.ask === 'fewer') ? Math.abs(av[0] - av[1]) : sumOf(av);
      if (P.unit && Math.abs(ans1 - 1) < 1e-9) continue;
      return { sc: sc, vals: vals, idx: asked };
    }
    return null;
  }

  function sumOf(xs) { return xs.reduce(function (a, b) { return a + b; }, 0); }
  function fmtv(v) { return String(Math.round(v * 100) / 100); }

  // reading one category: the words a teacher says, for the steps
  function readStep(P, sc, cats, vals, i) {
    var c = cats[i], v = vals[i];
    if (P.kind === 'bar' && P.S.f === 'k') return { text: 'Count the blocks for ' + c + '.', change: c + ': ' + fmtv(v), say: 'Count the colored blocks, or read the scale.' };
    if (P.kind === 'bar') {
      if (between(P, sc, v)) {
        var lo = Math.floor(v / sc.step) * sc.step, hi = lo + sc.step;
        return { text: 'Read the ' + c + ' bar.', change: c + ': halfway between ' + lo + ' and ' + hi + ', so ' + fmtv(v), say: 'The bar stops halfway between two lines.' };
      }
      return { text: 'Read the ' + c + ' bar.', change: c + ': ' + fmtv(v), say: 'Go from the end of the bar across to the scale.' };
    }
    if (P.kind === 'pict') {
      var nIc = v / sc.k, full = Math.floor(nIc + 1e-9), part = Math.round((nIc - full) * 4) / 4, sym = P.S.sym;
      var pw = part === 0.5 ? 'a half' : part === 0.25 ? 'a quarter' : part === 0.75 ? 'three quarters' : '';
      if (sc.k === 1) return { text: 'Count the ' + sym + 's for ' + c + '.', change: c + ': ' + fmtv(v), say: '1 ' + sym + ' stands for 1.' };
      return { text: 'Count the ' + sym + 's for ' + c + '. Use the key.', change: c + ': ' + (full ? full + (pw ? ' and ' + pw : '') : pw) + ' × ' + sc.k + ' = ' + fmtv(v), say: '1 ' + sym + ' stands for ' + sc.k + (pw ? '; ' + pw + ' stands for ' + fmtv(sc.k * part) : '') + '.' };
    }
    var g = Math.floor(v / 5), l = v % 5;
    return { text: 'Count the tally marks for ' + c + '.', change: c + ': ' + (g ? g + ' ' + words(g, 'gate', 'gates') + ' of 5' + (l ? ' and ' + l : '') : l) + ' = ' + v, say: 'Count the gates in 5s, then count on.' };
  }

  function build(type) {
    return function (v, P0) {
      var P = normP(type, P0 || {}), t = v.t, cats = catsOf(P), vals = v.vals, sc = scaleOf(P, !!t.s), S = P.S;
      var names = v.idx.map(function (i) { return (S.full || cats)[i]; });
      var pic;
      if (P.kind === 'bar') pic = drawBar(S, cats, vals, sc);
      else if (P.kind === 'pict') pic = drawPict(S, cats, vals, sc);
      else pic = S.f === 'm' ? drawTallyMarks(S, vals[0]) : drawTallyChart(S, cats, vals);
      var core = { picture: pic, meta: { max: Math.max.apply(null, vals), vals: vals } };
      var steps = [], ans, why = [], wrong = [];
      var unit = P.unit || '', q = P.q ? fill(P.q, names) : '';
      if (!NUM_ASK[P.ask]) {
        // most / least / which has more: circle the category
        var most = P.ask !== 'least', right = v.idx[0];
        var order = cats.map(function (c, i) { return i; }).sort(function (a, b) { return most ? vals[b] - vals[a] : vals[a] - vals[b]; });
        var items = cats.slice(), ri0 = right;
        if ((P.ch === 'list' && P.nch && P.nch < cats.length) || (P.ch !== 'list' && P.ask !== 'more2' && cats.length > 4)) {
          var keep = [right, v.idx[1]].concat(shuffle(K.mulberry(Math.round(sumOf(vals) * 7)), cats.map(function (c, i) { return i; }).filter(function (i) { return i !== right && i !== v.idx[1]; }))).slice(0, P.ch === 'list' && P.nch ? P.nch : 4).sort(function (a, b) { return a - b; });
          items = keep.map(function (i) { return cats[i]; }); ri0 = keep.indexOf(right);
        } else if (P.ask === 'more2') { items = v.idx.slice().sort(function (a, b) { return a - b; }).map(function (i) { return cats[i]; }); ri0 = items.indexOf(cats[right]); }
        var whyOf = function (c) { var i = cats.indexOf(c); return i === right ? '' : c + ' has ' + fmtv(vals[i]) + (most ? ', fewer than ' : ', more than ') + cats[right]; };
        core.prompt = q || (most ? 'Which is the most popular? Circle.' : 'Which is the least popular? Circle.');
        core.choices = { style: P.ch === 'list' ? 'list' : 'circle', items: items, right: ri0, why: items.map(whyOf) };
        steps.push({ text: most ? 'Find the biggest amount.' : 'Find the smallest amount.', change: order.slice(0, 2).map(function (i) { return cats[i] + ' ' + fmtv(vals[i]); }).join(', '), say: most ? 'Look for the longest bar or row.' : 'Look for the shortest bar or row.' });
        steps.push({ text: 'Check the next one.', change: fmtv(vals[order[0]]) + (most ? ' > ' : ' < ') + fmtv(vals[order[1]]), say: 'Compare the two closest ones on the scale.' });
        steps.push({ text: 'Circle the answer.', change: cats[right], say: cats[right].charAt(0).toUpperCase() + cats[right].slice(1) + (most ? ' has the most.' : ' has the least.') });
        core.ans = [cats[right]]; core.steps = steps;
        core.mistake = cats[order[1]] + ' = ' + whyOf(cats[order[1]]) + '.';
        return core;
      }
      var A = vals[v.idx[0]], B = vals[v.idx[1]], tot = sumOf(vals), parts = null, accept;
      if (P.ask === 'count') {
        ans = A;
        var g = Math.floor(A / 5), l = A % 5;
        steps.push({ text: 'Count the gates in 5s.', change: g ? Array.from({ length: g }, function (x, i) { return 5 * (i + 1); }).join(', ') : '0 gates', say: 'Each gate is 5: 4 marks and 1 across.' });
        steps.push({ text: 'Count on the single marks.', change: l ? Array.from({ length: l }, function (x, i) { return 5 * g + i + 1; }).join(', ') : 'no single marks', say: 'Count on in 1s.' });
        wrong = [[g * 4 + l, 'counted a gate as 4, not 5'], [A - 1, 'missed one mark'], [A + 1, 'counted one mark twice']];
        core.prompt = q || 'Count the tally marks.';
      } else if (P.ask === 'one') {
        ans = A;
        steps.push(readStep(P, sc, cats, vals, v.idx[0]));
        var nb = vals[v.idx[0] + 1 < cats.length ? v.idx[0] + 1 : v.idx[0] - 1];
        if (P.kind === 'bar') {
          var above = between(P, sc, A) ? Math.ceil(A / sc.step) * sc.step : A + sc.step;
          wrong = [[nb, 'read the bar next to it'], [above, 'read the line above the bar'], [A - sc.unit, 'read the line below the bar']];
        } else if (P.kind === 'pict') {
          wrong = sc.k > 1 ? [[Math.ceil(A / sc.k - 1e-9), 'counted the icons, did not use the key'], [nb, 'read the row next to it'], [Math.ceil(A / sc.k - 1e-9) * sc.k, 'counted a part of an icon as a whole icon']]
            : [[nb, 'read the row next to it'], [A + 1, 'counted one icon twice'], [A - 1, 'missed one icon']];
        } else wrong = [[nb, 'read the row next to it'], [A - 1, 'missed one mark']];
      } else if (P.ask === 'more' || P.ask === 'fewer') {
        ans = Math.abs(A - B);
        steps.push(readStep(P, sc, cats, vals, v.idx[0]));
        steps.push(readStep(P, sc, cats, vals, v.idx[1]));
        steps.push({ text: 'Find the difference: subtract.', change: fmtv(Math.max(A, B)) + ' ' + MINUS + ' ' + fmtv(Math.min(A, B)) + ' = ' + fmtv(ans), say: 'How many more is the gap between them.' });
        wrong = [[A + B, 'added, not subtracted'], [Math.max(A, B), 'read one ' + (P.kind === 'pict' ? 'row' : 'bar') + ' only'], [Math.min(A, B), 'read one ' + (P.kind === 'pict' ? 'row' : 'bar') + ' only']];
        if (P.fr === 'sentence') parts = [Math.max(A, B), Math.min(A, B), ans];
      } else if (P.ask === 'sum') {
        var sv = v.idx.map(function (i) { return vals[i]; });
        ans = sumOf(sv);
        v.idx.forEach(function (i) { steps.push(readStep(P, sc, cats, vals, i)); });
        steps.push({ text: 'Add them.', change: sv.map(fmtv).join(' + ') + ' = ' + fmtv(ans), say: / or /.test(q) && !/in all/i.test(q) ? 'Count every child who chose one of them: add.' : 'In all means add.' });
        var rest0 = cats.map(function (c, i) { return i; }).filter(function (i) { return v.idx.indexOf(i) < 0; });
        wrong = [[sv.length === 2 ? Math.abs(A - B) : ans - sv[sv.length - 1], sv.length === 2 ? 'subtracted, not added' : 'left one out'], [tot, 'added every ' + (P.kind === 'pict' ? 'row' : 'bar')], [rest0.length ? ans + vals[rest0[0]] : ans + 1, 'added one more']];
      } else {
        ans = tot;
        steps.push({ text: 'Read every ' + (P.kind === 'pict' ? 'row' : P.kind === 'bar' ? 'bar' : 'row') + '.', change: cats.map(function (c, i) { return c + ' ' + fmtv(vals[i]); }).join(', '), say: 'Read each one against the ' + (P.kind === 'pict' ? 'key.' : 'scale.') });
        steps.push({ text: 'Add them all.', change: vals.map(fmtv).join(' + ') + ' = ' + fmtv(tot), say: 'In all means add every one.' });
        wrong = [[tot - vals[vals.length - 1], 'missed one ' + (P.kind === 'pict' ? 'row' : 'bar')], [tot + vals[0], 'counted one ' + (P.kind === 'pict' ? 'row' : 'bar') + ' twice']];
      }
      ans = Math.round(ans * 100) / 100;
      // more wrong choices, so Easier always has 3: one step of the scale off
      var u1 = P.kind === 'bar' ? sc.step : P.kind === 'pict' ? sc.k : 1;
      wrong = wrong.concat([[ans + u1, 'read one ' + (P.kind === 'tally' ? 'mark' : 'step') + ' too many'], [ans - u1, 'read one ' + (P.kind === 'tally' ? 'mark' : 'step') + ' too few'], [ans + 2 * u1, 'read two steps too many']]);
      var A_ = fmtv(ans), uw = unit;
      var words0 = uw ? A_ + ' ' + uw : A_;
      var whole = Math.abs(ans - Math.round(ans)) < 1e-9;
      wrong = wrong.filter(function (w) { return w[0] > 0 && Math.abs(w[0] - ans) > 1e-9 && Math.round(w[0] * 100) === w[0] * 100 && (!whole || Math.abs(w[0] - Math.round(w[0])) < 1e-9); });
      if (t.af === 'abc') {
        var seen = {}, its = [[A_, '']];
        seen[A_] = 1;
        wrong.forEach(function (w) { var s = fmtv(w[0]); if (!seen[s] && its.length < 3) { seen[s] = 1; its.push([s, w[1]]); } });
        if (its.length < 2) throw new Error('charts: no wrong choice');
        var ord = shuffle(K.mulberry(Math.round(tot * 13 + ans * 7)), its.map(function (x, i) { return i; }));
        core.choices = { items: ord.map(function (i) { return its[i][0]; }), right: ord.indexOf(0), why: ord.map(function (i) { return its[i][1]; }) };
        core.prompt = q.replace(/ Write the number\.$/, '') + ' Circle the answer.';
        steps.push({ text: 'Circle the answer.', change: words0, say: 'The answer is ' + words0 + '.' });
        core.ans = [A_];
      } else if (t.af === 'line') {
        accept = [words0];
        if (P.fr === 'sentence' && parts) accept = [fmtv(ans) + ' more', parts[0] + ' ' + MINUS + ' ' + parts[1] + ' = ' + fmtv(ans)];
        if (accept.indexOf(A_) < 0) accept.push(A_);
        // a pictogram's key names the thing counted: "15 ice creams" is right too
        if (!uw && P.kind === 'pict' && S.unit && (P.ask === 'one' || P.ask === 'sum' || P.ask === 'total')) {
          var ku = ans === 1 ? S.unit : S.unit === 'child' ? 'children' : /s$/.test(S.unit) ? S.unit : S.unit + 's';
          accept.push(A_ + ' ' + ku);
        }
        var scaleNote = P.kind === 'bar' && t.s && sc.step !== S.step && !/scale/i.test(q) ? 'The scale goes up in ' + sc.step + 's. ' : '';
        core.prompt = scaleNote + q.replace(/ Write the number\.$/, '') + ' Write the answer.';
        core.line = accept;
        core.ans = [accept[0]];
        steps.push({ text: 'Write the answer.', change: accept[0], say: 'The answer is ' + accept[0] + '.' });
      } else {
        core.prompt = q;
        if (parts) { core.frame = '[] ' + MINUS + ' [] = []'; core.ans = parts.map(fmtv); steps.push({ text: 'Write the number sentence.', change: parts[0] + ' ' + MINUS + ' ' + parts[1] + ' = ' + A_, say: 'Bigger number first, then subtract.' }); }
        else { core.frame = '[]' + (uw ? ' ' + uw : ''); core.ans = [A_]; steps.push({ text: 'Write the answer.', change: words0, say: 'The answer is ' + words0 + '.' }); }
      }
      if (!core.prompt) core.prompt = 'Use the chart.';
      core.steps = steps.slice(-6);
      core.mistake = wrong.length ? fmtv(wrong[0][0]) + ' = ' + wrong[0][1] + '.' : '';
      core.meta.answerText = t.af === 'box' && parts ? parts[0] + ' ' + MINUS + ' ' + parts[1] + ' = ' + A_ : undefined;
      if (core.meta.answerText === undefined) delete core.meta.answerText;
      return core;
    };
  }

  // ================================================================ double bar charts (G5 Dual bar charts: _yb56.dbar)
  // params.S.f 'd' (chart_bar): the lesson's double bar graph, copied: 2 series (S.keys, S.cols: blue and orange), the key on
  // top, the scale (S.step, S.top: 2s to 16, 200s to 1,000), S.minor light lines, the turned axis word, the lesson's sizes
  // (S.fs, S.ph, S.cw). A lesson chart of 1 series (the Check problem: no S.keys) is drawn the same way.
  // params: ask one (a series on a label: "How many children had {s} on {a}?") | more | fewer (between the 2 series on a
  // label, the first named the bigger) | diff ("Find the difference between {s} and {t} in {a}.") | total (both bars of a
  // label "in all"); q the lesson's words ({a} the label, {s} {t} the series it names, in order), ser the series named
  // (more, fewer, diff), unit the printed word after the box ({s} when it is the series itself: "[ ] children").
  // The ladder (Tim, 12 Dec): Easier DROPS TO 1 BAR: a plain bar chart, no key (one: the asked series, its own color, its
  // name on top; more / diff / total: the asked label's 2 bars side by side, the label on top), every bar on a labeled line,
  // A/B/C choices whose wrong ones are real mistakes (the line above / below, the next label's bar; added, not
  // subtracted). Same: both bars and the key, light lines halfway, the asked bar on a light line, number boxes with the
  // lesson's printed words. Harder: both bars and the key, no light lines, the asked bar halfway between two lines, a
  // writing line; a wrong answer is the other color's bar. A 1-series lesson chart: Easier and Same on the lines, Harder
  // between.
  var CNAME = { '#2f6fd1': 'blue', '#f2a33a': 'orange', '#f2c300': 'yellow', '#3f9b3a': 'green', '#d62828': 'red', '#8e44ad': 'purple', '#f28c28': 'orange' };
  function colorName(c) {
    c = String(c || '').toLowerCase();
    if (CNAME[c]) return CNAME[c];
    var m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/.exec(c);
    if (!m) return 'colored';
    var R = parseInt(m[1], 16) / 255, G = parseInt(m[2], 16) / 255, B = parseInt(m[3], 16) / 255, mx = Math.max(R, G, B), mn = Math.min(R, G, B), d = mx - mn, h = 0;
    if (d < 0.08) return mx > 0.6 ? 'gray' : 'black';
    h = mx === R ? ((G - B) / d) % 6 : mx === G ? (B - R) / d + 2 : (R - G) / d + 4;
    h = (h * 60 + 360) % 360;
    return h < 15 || h >= 340 ? 'red' : h < 45 ? 'orange' : h < 70 ? 'yellow' : h < 170 ? 'green' : h < 260 ? 'blue' : h < 300 ? 'purple' : 'pink';
  }
  var DCOLS = ['#2f6fd1', '#f2a33a'];
  // ser: 1 or 2 lists of values (one per category); o: keys (the key on top), cols, catCols (1 series: a color per bar),
  // minor (light lines), title, cw
  function drawDbar(S, cats, ser, o) {
    var n = cats.length, fs = S.fs || 24, ph = S.ph || 250, top = S.top, step = S.step, two = ser.length === 2, b = '', v;
    var cw = o.cw || (S.cw && S.cats && n === S.cats.length ? S.cw : Math.max(96, Math.min(150, Math.floor(560 / n))));
    var kf = fs - 2, xl = Math.round(kf * 1.15 + 2);   // the turned axis word: its tall letters stay inside the left edge (Andika)
    // the lesson's left edge (70), wider when the scale's numbers are long ("1,000") so the turned axis word never touches them
    var x0 = Math.max(70, Math.round((S.ylab ? xl + kf * 0.62 : 4) + 12 + K.fmt(top).length * kf * 0.56)), y0 = 64, Wd = cw * n;
    var Y = function (x) { return y0 + ph - ph * x / top; };
    if (o.title) b += T(x0 + Wd / 2, 24, o.title, fs + 2);
    if (o.keys) {
      // the lesson's key: 2 squares 170 apart (a long first name moves the second square on, so the two never touch)
      var g2 = Math.max(170, Math.round(34 + String(o.keys[0]).length * kf * 0.56 + 18)), kx = x0 + Wd / 2 - 150 - (g2 - 170) / 2;
      o.keys.forEach(function (k, i) {
        var x = kx + (i ? g2 : 0);
        b += '<rect x="' + r1(x) + '" y="36" width="26" height="20" fill="' + o.cols[i] + '" stroke="' + INK + '" stroke-width="1.6" data-key="1"/>';
        b += T(x + 34, 53, k, kf, { a: 'start', key: 1 });
      });
    }
    if (o.minor) for (v = 0; v <= top + 1e-9; v += o.minor) b += '<line x1="' + x0 + '" y1="' + r1(Y(v)) + '" x2="' + (x0 + Wd) + '" y2="' + r1(Y(v)) + '" stroke="#e3e8ef" stroke-width="1.2"/>';
    for (v = 0; v <= top + 1e-9; v += step) {
      b += '<line x1="' + x0 + '" y1="' + r1(Y(v)) + '" x2="' + (x0 + Wd) + '" y2="' + r1(Y(v)) + '" stroke="#b9c4d2" stroke-width="1.6"/>';
      b += T(x0 - 10, Y(v) + kf * 0.36, K.fmt(v), kf, { w: '400', a: 'end', scale: 1 });
    }
    cats.forEach(function (c, i) {
      var cx = x0 + cw * (i + 0.5), bw = cw * 0.3;
      ser.forEach(function (vals, j) {
        var x = two ? (j === 0 ? cx - bw - 2 : cx + 2) : cx - bw / 2, val = vals[i];
        if (val) b += '<rect x="' + r1(x) + '" y="' + r1(Y(val)) + '" width="' + r1(bw) + '" height="' + r1(ph * val / top) + '" fill="' + (o.catCols ? o.catCols[i] : o.cols[j]) + '" stroke="' + INK + '" stroke-width="1.8" data-bar="1"/>';
      });
      b += T(cx, y0 + ph + fs + 6, c, kf, { w: '400', lab: 1, tool: o.tool });
    });
    b += '<line x1="' + x0 + '" y1="' + (y0 + ph) + '" x2="' + (x0 + Wd) + '" y2="' + (y0 + ph) + '" stroke="' + INK + '" stroke-width="3"/>';
    b += '<line x1="' + x0 + '" y1="' + (y0 - 6) + '" x2="' + x0 + '" y2="' + (y0 + ph) + '" stroke="' + INK + '" stroke-width="3"/>';
    if (S.ylab) b += T(xl, y0 + ph / 2, S.ylab, kf, { rot: 1 });
    var Hd = y0 + ph + fs + 18;
    // o.work: the lesson's working space under the chart (a light box, its name in small gray letters: not part of the chart)
    if (o.work) b += '<rect x="8" y="' + (Hd + 8) + '" width="' + (x0 + Wd) + '" height="' + o.work + '" rx="10" fill="none" stroke="#c9d1da" stroke-width="1.6" stroke-dasharray="6 6"/>' +
      '<text x="22" y="' + (Hd + 30) + '" ' + FONT + ' font-size="16" font-style="italic" fill="#7b8794" text-anchor="start">working space</text>';
    return svg(x0 + Wd + 16, Hd + (o.work ? o.work + 16 : 0), '<g data-dbar="1">' + b + '</g>', two ? 'double bar chart' : 'bar chart');
  }
  function dTwo(S) { return !!(S.keys && S.keys.length === 2); }
  function dTiers(P) { return dTwo(P.S) ? [{ s: 0, af: 'abc' }, { s: 1, af: 'box' }, { s: 2, af: 'line' }] : [{ s: 0, af: 'abc' }, { s: 0, af: 'box' }, { s: 2, af: 'line' }]; }
  function dOn(S, x) { return Math.abs(x / S.step - Math.round(x / S.step)) < 1e-9; }
  function dPick(r, P, t) {
    var S = P.S, two = dTwo(S), n = S.cats.length, step = S.step, top = S.top, h = step / 2, v;
    var grid = [], half = [];
    for (v = step; v <= top + 1e-9; v += step) grid.push(v);
    for (v = step + h; v < top - 1e-9; v += step) half.push(v);
    var all = grid.concat(half), inner = grid.filter(function (x) { return x >= 2 * step && x <= top - step; });
    // a number printed on the page (the key's "Grade 4", the words) is never the answer (the leak check)
    var seen = ((S.keys || []).join(' ') + ' ' + S.cats.join(' ') + ' ' + (P.q || '') + ' ' + (P.unit || '')).match(/\d[\d,]*/g) || [];
    seen = seen.map(function (x) { return x.replace(/,/g, ''); });
    for (var tries = 0; tries < 500; tries++) {
      // each series' bars differ from one another while the scale has room (a chart of honest, varied data)
      var V = (two ? [0, 1] : [0]).map(function () { var pool = shuffle(r, (t.s ? all : grid).slice()); return S.cats.map(function (c, i) { return pool.length >= n ? pool[i] : pick(r, pool); }); });
      var d = ri(r, 0, n - 1), s = P.ask === 'one' ? (two ? ri(r, 0, 1) : 0) : -1, ser = P.ser || [0, 1], ans;
      var nb = d + 1 < n ? d + 1 : d - 1;
      if (P.ask === 'one') {
        var A = pick(r, t.s ? half : inner);
        V[s][d] = A;
        if (V[s].some(function (x, i) { return i !== d && x === A; }) && (t.s ? all : grid).length > n) continue;
        if (V[s][nb] === A || (two && V[1 - s][d] === A)) continue;
        if (!t.s && Math.abs(V[s][nb] - A) === step) continue;   // the next bar is not the line above / below: 3 different mistakes
        ans = A;
      } else {
        var hp = ri(r, 0, 1), a = pick(r, t.s ? (hp ? half : all) : grid), b2 = pick(r, t.s ? (hp ? all : half) : grid);
        if (a === b2) continue;
        if ((P.ask === 'more' && a < b2) || (P.ask === 'fewer' && a > b2)) { var tmp = a; a = b2; b2 = tmp; }
        V[ser[0]][d] = a; V[ser[1]][d] = b2;
        ans = P.ask === 'total' ? a + b2 : Math.abs(a - b2);
        if (two && V[ser[0]][nb] === V[ser[1]][nb]) continue;
      }
      if (P.unit && ans === 1) continue;
      if (seen.indexOf(String(ans)) >= 0) continue;
      return { V: V, d: d, s: s };
    }
    return null;
  }
  function dBuild(v, P) {
    var S = P.S, t = v.t, two = dTwo(S), cats = S.cats, full = S.full || cats, d = v.d, V = v.V, step = S.step, h = step / 2;
    var keys = S.keys || [], cols = S.cols && S.cols.length >= (two ? 2 : 1) ? S.cols : DCOLS, single = two && t.s === 0;
    var ser = P.ask === 'one' ? [v.s] : (P.ser || [0, 1]);
    var nb = d + 1 < cats.length ? d + 1 : d - 1;
    function fillD(x) {
      return fill(x, [full[d]]).replace(/\{([st])(cap|low)?\}/g, function (m, k, c) {
        var w = keys[ser[k === 's' ? 0 : 1]];
        return w == null ? m : c === 'cap' ? cap(w) : c === 'low' ? w.charAt(0).toLowerCase() + w.slice(1) : w;
      });
    }
    var q = fillD(P.q || ''), unit = fillD(P.unit || ''), pic;
    if (single && P.ask === 'one') pic = drawDbar(S, cats, [V[v.s]], { cols: [cols[v.s]], title: keys[v.s] });
    else if (single) pic = drawDbar(S, [keys[ser[0]], keys[ser[1]]], [[V[ser[0]][d], V[ser[1]][d]]], { catCols: [cols[ser[0]], cols[ser[1]]], title: full[d], cw: 150 });
    else if (two) pic = drawDbar(S, cats, V, { keys: keys, cols: cols, minor: t.s === 1 ? h : 0 });
    else pic = drawDbar(S, cats, V, { cols: [cols[0]], minor: t.s ? 0 : S.minor });
    var cn = function (j) { return colorName(cols[j]); };
    function where(x) {
      if (dOn(S, x)) return 'on the line for ' + K.fmt(x);
      return (t.s === 1 ? 'on the light line halfway between ' : 'halfway between ') + K.fmt(x - h) + ' and ' + K.fmt(x + h) + ', so ' + K.fmt(x);
    }
    function readD(j) {
      var x = V[j][d];
      if (single && P.ask === 'one') return { text: 'Read the bar for ' + full[d] + '.', change: cats[d] + ': ' + where(x), say: 'Go from the end of the bar across to the scale.' };
      if (single) return { text: 'Read the ' + keys[j] + ' bar.', change: keys[j] + ': ' + where(x), say: 'Go from the end of the bar across to the scale.' };
      if (!two) return { text: 'Read the bar for ' + full[d] + '.', change: cats[d] + ': ' + where(x), say: dOn(S, x) ? 'Go from the end of the bar across to the scale.' : 'The bar stops halfway between two lines.' };
      return { text: 'Read the ' + cn(j) + ' bar for ' + full[d] + '.', change: keys[j] + ' (' + cn(j) + '): ' + where(x), say: dOn(S, x) ? 'Go from the end of the bar across to the scale.' : 'The bar stops halfway between two lines.' };
    }
    var steps = [], wrong = [], ans;
    if (two && !single) steps.push({ text: 'Read the key.', change: keys.map(function (k, j) { return k + ' is ' + cn(j); }).join(', '), say: 'The key tells which color is which.' });
    var above = function (x) { return dOn(S, x) ? x + step : Math.ceil(x / step) * step; }, below = function (x) { return dOn(S, x) ? x - step : Math.floor(x / step) * step; };
    if (P.ask === 'one') {
      var s0 = v.s, A = V[s0][d];
      ans = A;
      steps.push(readD(s0));
      if (two && !single) wrong.push([V[1 - s0][d], 'read the ' + cn(1 - s0) + ' bar (' + keys[1 - s0] + '), not the ' + cn(s0) + ' one']);
      else wrong.push([V[s0][nb], 'read the bar for ' + full[nb]]);
      wrong.push([above(A), 'read the line above the bar'], [below(A), 'read the line below the bar']);
      if (two && !single) wrong.push([V[s0][nb], 'read the bar for ' + full[nb]]);
    } else {
      var a = V[ser[0]][d], b2 = V[ser[1]][d], o2 = two ? [V[ser[0]][nb], V[ser[1]][nb]] : null;
      steps.push(readD(ser[0]), readD(ser[1]));
      if (P.ask === 'total') {
        ans = a + b2;
        steps.push({ text: 'Add the two bars.', change: K.fmt(a) + ' + ' + K.fmt(b2) + ' = ' + K.fmt(ans), say: 'In all means add.' });
        wrong.push([Math.abs(a - b2), 'subtracted, not added'], [Math.max(a, b2), 'read one bar only']);
        if (!single) wrong.push([o2[0] + o2[1], 'added the bars for ' + full[nb]]);
      } else {
        ans = Math.abs(a - b2);
        steps.push({ text: 'Find the difference: subtract.', change: K.fmt(Math.max(a, b2)) + ' ' + MINUS + ' ' + K.fmt(Math.min(a, b2)) + ' = ' + K.fmt(ans), say: P.ask === 'diff' ? 'The difference: take the smaller from the bigger.' : 'How many more: take the smaller from the bigger.' });
        wrong.push([a + b2, 'added, not subtracted'], [Math.max(a, b2), 'read one bar only']);
        if (!single) wrong.push([Math.abs(o2[0] - o2[1]), 'compared the bars for ' + full[nb]]);
      }
    }
    wrong = wrong.concat([[ans + step, 'read one step too many'], [ans - step, 'read one step too few'], [ans + 2 * step, 'read two steps too many']]);
    wrong = wrong.filter(function (w) { return w[0] > 0 && w[0] !== ans && Math.abs(w[0] - Math.round(w[0])) < 1e-9; });
    var A_ = K.fmt(ans), words0 = unit ? A_ + ' ' + unit : A_;
    var core = { picture: pic, meta: { max: Math.max.apply(null, [].concat.apply([], V)), vals: [].concat.apply([], V) } };
    if (t.af === 'abc') {
      var sn = {}, its = [[A_, '']];
      sn[A_] = 1;
      wrong.forEach(function (w) { var x = K.fmt(w[0]); if (!sn[x] && its.length < 3) { sn[x] = 1; its.push([x, w[1]]); } });
      if (its.length < 3) throw new Error('charts: dbar needs 3 choices');
      var ord = shuffle(K.mulberry(Math.round(ans * 7 + d * 13 + V[0][nb])), [0, 1, 2]);
      core.choices = { items: ord.map(function (i) { return its[i][0]; }), right: ord.indexOf(0), why: ord.map(function (i) { return its[i][1]; }) };
      core.prompt = q + ' Circle the answer.';
      steps.push({ text: 'Circle the answer.', change: words0, say: 'The answer is ' + words0 + '.' });
      core.ans = [A_];
    } else if (t.af === 'line') {
      var accept = [words0];
      if (accept.indexOf(A_) < 0) accept.push(A_);
      // the number in words too ("nine"), when no word of the page has it inside
      var page = (q + ' ' + pic.replace(/<[^>]+>/g, ' ')).toLowerCase(), wd = ans <= 20 ? K.words(ans) : '';
      if (wd && page.indexOf(wd) < 0) accept.push(wd);
      core.prompt = q + ' Write the answer.';
      core.line = accept;
      core.ans = [accept[0]];
      steps.push({ text: 'Write the answer.', change: accept[0], say: 'The answer is ' + accept[0] + '.' });
    } else {
      core.prompt = q;
      core.frame = '[]' + (unit ? ' ' + unit : '');
      core.ans = [A_];
      steps.push({ text: 'Write the answer.', change: words0, say: 'The answer is ' + words0 + '.' });
    }
    core.steps = steps.slice(-6);
    core.mistake = wrong.length ? K.fmt(wrong[0][0]) + ' = ' + wrong[0][1] + '.' : '';
    return core;
  }

  // ================================================================ double bar charts, round 3 (L4 round 3: the 6 left)
  // The lesson's own chart at every level (both series, the key, the lesson's light lines when it has them). params.ask:
  //   dmost  "Which sport did the most Grade 5 students choose? Circle one." (ser: the series named). Easier: circle 1 of 3
  //          labels (A/B/C), a clear winner (2 steps or more ahead); the wrong ones are the most of the other series and
  //          the fewest. Same: the lesson's labels to circle (P.ch circle | list), the runner-up 1 step behind and a taller
  //          bar of the other series. Harder: write the label on a line, the top 2 bars half a step apart (one ends halfway).
  //   dgap   "Which sport has a difference of {g} between the grades? Circle one." Easier: circle 1 of 3, every bar on a line,
  //          the other differences a step or more away from g. Same: the lesson's labels, one difference half a step off.
  //          Harder: write the label, g ends halfway (odd), two differences half a step off.
  //   both   "How many more students chose {a} than {b}? Use both grades." (2 steps: add each label's 2 bars, subtract).
  //          Easier: A/B/C (wrong: one grade only; everything added), every bar on a line. Same: the lesson's working space
  //          and the final answer in boxes ("[] more students"). Harder: a writing line (the key: 7, seven), 2 asked bars
  //          halfway.
  //   mo     "Mo says: “More {s} students chose {a} than {t}.” Explain why Mo is wrong." Same: the lesson's 3 boxes
  //          ("Grade 4: [] Grade 5: [] Grade [] has more."). Easier: A/B/C pairs of numbers (wrong: the colors swapped,
  //          another label's bars). Harder: a writing line, "Grade 4 has 4 more", a bar halfway.
  //   draw   "Draw the {s} bars. {s}: Blue 6, Yellow 9 ..." The series' bars are left out; the student draws them; the key is
  //          the finished chart (meta.keyPicture) and the teacher checks (meta.check 'teacher'). Easier: every value on a
  //          line; Same: 2 values halfway (the lesson); Harder: every value halfway.
  // A label answer on a writing line: the labels under the chart are the tool the student reads (data-tool, as the scale's
  // data-scale), not a leak of the answer.
  var MORE_ASK = { dmost: 1, dgap: 1, both: 1, mo: 1, draw: 1 };
  function mTiers(P) {
    if (P.ask === 'draw') return [{ s: 0, af: 'draw' }, { s: 1, af: 'draw' }, { s: 2, af: 'draw' }];
    if (P.ask === 'dmost' || P.ask === 'dgap') return [{ s: 0, af: 'abc' }, { s: 1, af: 'pick' }, { s: 2, af: 'line' }];
    return [{ s: 0, af: 'abc' }, { s: 1, af: 'box' }, { s: 2, af: 'line' }];
  }
  function mVals(S) {
    var grid = [], half = [], v, h = S.step / 2;
    for (v = S.step; v <= S.top + 1e-9; v += S.step) grid.push(v);
    for (v = S.step + h; v < S.top - 1e-9; v += S.step) half.push(v);
    return { grid: grid, half: half, all: grid.concat(half) };
  }
  function mSeen(P) {
    var S = P.S, s = ((S.keys || []).join(' ') + ' ' + S.cats.join(' ') + ' ' + (P.q || '').replace(/\{g\}/g, ' ') + ' ' + (P.unit || '')).match(/\d[\d,]*/g) || [];
    return s.map(function (x) { return +x.replace(/,/g, ''); });
  }
  // n values from a pool, all different while the pool has room
  function mDraw(r, pool, n) { var p = shuffle(r, pool.slice()); return Array.from({ length: n }, function (x, i) { return p.length >= n ? p[i] : pick(r, p); }); }
  function argTop(xs, most) {
    var best = most ? Math.max.apply(null, xs) : Math.min.apply(null, xs);
    return xs.filter(function (x) { return x === best; }).length === 1 ? xs.indexOf(best) : -1;
  }
  function isHalf(S, x) { return !dOn(S, x); }
  function mPick(r, P, t) {
    var S = P.S, n = S.cats.length, step = S.step, h = step / 2, VV = mVals(S), seen = mSeen(P);
    var pool = t.s ? VV.all : VV.grid;
    for (var tries = 0; tries < 2000; tries++) {
      var V = [mDraw(r, pool, n), mDraw(r, pool, n)], d = 0, e = 0;
      if (P.ask === 'dmost') {
        var j = P.ser[0], o = 1 - j, R0 = argTop(V[j], true), om = argTop(V[o], true), fw = argTop(V[j], false);
        if (R0 < 0 || om < 0 || om === R0) continue;
        var rest = V[j].filter(function (x, i) { return i !== R0; }), gap = V[j][R0] - Math.max.apply(null, rest);
        if (t.s === 0 ? gap < 2 * step || fw < 0 || fw === om : t.s === 1 ? gap !== step || V[o][om] <= V[j][R0] : gap !== h || V[o][om] <= V[j][R0]) continue;
        return { t: t, V: V, d: R0 };
      }
      if (P.ask === 'dgap') {
        var G = V[0].map(function (x, i) { return Math.abs(x - V[1][i]); });
        if (G.some(function (x) { return x === 0; })) continue;
        d = ri(r, 0, n - 1);
        var g = G[d], others = G.filter(function (x, i) { return i !== d; }), off = others.map(function (x) { return Math.abs(x - g); });
        if (off.some(function (x) { return x === 0; }) || g > 3 * step) continue;
        if (t.s === 0 ? off.some(function (x) { return x < step; }) || g % step : t.s === 1 ? off.filter(function (x) { return x === h; }).length < 1 : !isHalf(S, g) || off.filter(function (x) { return x === h; }).length < 2) continue;
        return { t: t, V: V, d: d, g: g };
      }
      if (P.ask === 'both') {
        d = ri(r, 0, n - 1); e = ri(r, 0, n - 1);
        if (d === e) continue;
        var Ta = V[0][d] + V[1][d], Tb = V[0][e] + V[1][e], ans = Ta - Tb, d0 = V[0][d] - V[0][e], d1 = V[1][d] - V[1][e];
        if (ans < 2 || seen.indexOf(ans) >= 0) continue;
        if (t.s === 0 && (d0 <= 0 || d1 <= 0)) continue;
        if (t.s === 2 && [V[0][d], V[1][d], V[0][e], V[1][e]].filter(function (x) { return isHalf(S, x); }).length < 2) continue;
        return { t: t, V: V, d: d, e: e };
      }
      if (P.ask === 'mo') {
        d = ri(r, 0, n - 1);
        var c = ri(r, 0, 1), big = 1 - c, a0 = V[0][d], a1 = V[1][d];
        if (V[c][d] >= V[big][d] || seen.indexOf(a0) >= 0 || seen.indexOf(a1) >= 0) continue;
        if (t.s === 0 && V[big][d] - V[c][d] < step) continue;
        if (t.s === 2 && !isHalf(S, a0) && !isHalf(S, a1)) continue;
        // Easier's third choice: another label's pair, not the same numbers either way round
        var other = S.cats.map(function (x, i) { return i; }).filter(function (i) { return i !== d && !((V[0][i] === a0 && V[1][i] === a1) || (V[0][i] === a1 && V[1][i] === a0)); });
        if (!other.length) continue;
        return { t: t, V: V, d: d, c: c, e: other[0] };
      }
      // draw: the other series as the lesson has it (any value); the drawn series: on the lines, 2 halfway, every one halfway
      var dj = P.ser[0], nh = t.s === 0 ? 0 : t.s === 1 ? Math.min(2, n) : n;
      var hv = mDraw(r, VV.half, nh), gv = mDraw(r, VV.grid, n - nh), mix = shuffle(r, hv.concat(gv));
      V[dj] = mix;
      V[1 - dj] = mDraw(r, VV.all, n);
      if (V[dj].some(function (x, i) { return x === V[1 - dj][i]; }) || new Set(V[dj]).size < Math.min(n, VV.all.length)) continue;
      return { t: t, V: V, d: 0 };
    }
    return null;
  }
  function mBuild(v, P) {
    var S = P.S, t = v.t, cats = S.cats, full = S.full || cats, V = v.V, step = S.step, h = step / 2, n = cats.length;
    var keys = S.keys, cols = S.cols && S.cols.length >= 2 ? S.cols : DCOLS, cn = function (j) { return colorName(cols[j]); };
    var ser = P.ask === 'mo' ? [v.c, 1 - v.c] : (P.ser || [0, 1]);
    function fillK(x, names) {
      return fill(x, names).replace(/\{([st])(cap|low)?\}/g, function (m, k, c) {
        var w = keys[ser[k === 's' ? 0 : 1]];
        return w == null ? m : c === 'cap' ? cap(w) : c === 'low' ? w.charAt(0).toLowerCase() + w.slice(1) : w;
      });
    }
    var lineAns = t.af === 'line' && (P.ask === 'dmost' || P.ask === 'dgap');
    var o = { keys: keys, cols: cols, minor: S.minor || 0, tool: lineAns ? 1 : 0 };
    var core = { meta: { max: Math.max.apply(null, [].concat.apply([], V)), vals: [].concat.apply([], V) } };
    var keyStep = { text: 'Read the key.', change: keys.map(function (k, j) { return k + ' is ' + cn(j); }).join(', '), say: 'The key tells which color is which.' };
    var steps = [keyStep];
    var F = K.fmt, A_, words0, unit = P.unit || '';
    function on(x) { return dOn(S, x) ? F(x) : F(x) + ' (halfway between ' + F(x - h) + ' and ' + F(x + h) + ')'; }
    function names(i) { var a = [full[i], full[i].toLowerCase(), cats[i], cats[i].toLowerCase()], out = []; a.forEach(function (x) { if (out.indexOf(x) < 0) out.push(x); }); return out; }
    if (P.ask === 'dmost' || P.ask === 'dgap') {
      var right = v.d, q, items, ri0, why;
      core.picture = drawDbar(S, cats, V, o);
      if (P.ask === 'dmost') {
        var j = P.ser[0], oo = 1 - j, om = argTop(V[oo], true), fw = argTop(V[j], false);
        var ord = cats.map(function (x, i) { return i; }).sort(function (a, b) { return V[j][b] - V[j][a]; });
        q = fillK(P.q, []);
        steps.push({ text: 'Look at the ' + cn(j) + ' bars only.', change: cats.map(function (c, i) { return c + ' ' + F(V[j][i]); }).join(', '), say: keys[j] + ' is ' + cn(j) + '. Cover the ' + cn(oo) + ' bars.' });
        steps.push({ text: 'Find the tallest ' + cn(j) + ' bar.', change: full[ord[0]] + ' ' + on(V[j][ord[0]]) + ' > ' + full[ord[1]] + ' ' + F(V[j][ord[1]]), say: 'Compare the two tallest ' + cn(j) + ' bars.' });
        why = function (i) { return i === right ? '' : i === om ? 'the most for ' + keys[oo] + ' (the ' + cn(oo) + ' bars), not ' + keys[j] : i === fw ? 'the fewest ' + keys[j] : full[i] + ' has ' + F(V[j][i]) + ', fewer than ' + full[right]; };
        core.mistake = full[om] + ' = the tallest bar of all is ' + keys[oo] + ' (' + cn(oo) + '), not ' + keys[j] + '.';
        items = [right, om, fw];
      } else {
        var G = V[0].map(function (x, i) { return Math.abs(x - V[1][i]); }), g = v.g;
        q = fillK(P.q, []).replace('{g}', F(g));
        steps.push({ text: 'Find the difference for each ' + (/^which ([a-z]+)/i.exec(q) || [0, 'label'])[1] + '.', change: full.map(function (c, i) { return c + ' ' + F(Math.max(V[0][i], V[1][i])) + ' ' + MINUS + ' ' + F(Math.min(V[0][i], V[1][i])) + ' = ' + F(G[i]); }).join(', '), say: 'Take the smaller bar from the bigger bar.' });
        steps.push({ text: 'Find the difference of ' + F(g) + '.', change: full[right] + ': ' + F(G[right]), say: 'Check every one.' });
        var near2 = cats.map(function (x, i) { return i; }).filter(function (i) { return i !== right; }).sort(function (a, b) { return Math.abs(G[a] - g) - Math.abs(G[b] - g) || a - b; });
        why = function (i) { return i === right ? '' : F(Math.max(V[0][i], V[1][i])) + ' ' + MINUS + ' ' + F(Math.min(V[0][i], V[1][i])) + ' = ' + F(G[i]) + ', not ' + F(g); };
        core.mistake = full[near2[0]] + ' = ' + why(near2[0]) + '.';
        items = [right, near2[0], near2[1]];
      }
      if (t.af === 'abc') {
        var sh = shuffle(K.mulberry(V[0][0] * 31 + V[1][1] * 7 + right), [0, 1, 2]);
        core.choices = { items: sh.map(function (k) { return full[items[k]]; }), right: sh.indexOf(0), why: sh.map(function (k) { return why(items[k]); }) };
        core.prompt = q.replace(/ Circle one\.$/, '') + ' Circle the answer.';
        steps.push({ text: 'Circle the answer.', change: full[right], say: full[right] + ' is the answer.' });
        core.ans = [full[right]];
      } else if (t.af === 'pick') {
        // the lesson's own labels to circle (4 at most: the right one, the closest ones, then the next in the chart's order)
        var keep = cats.map(function (c, i) { return i; });
        if (keep.length > 4) keep = items.concat(P.ask === 'dmost' ? [ord[1]] : []).concat(keep).filter(function (i, k, a) { return a.indexOf(i) === k; }).slice(0, 4).sort(function (x, y) { return x - y; });
        core.choices = { style: P.ch === 'list' ? 'list' : 'circle', items: keep.map(function (i) { return cats[i]; }), right: keep.indexOf(right), why: keep.map(function (i) { return why(i); }) };
        core.prompt = q;
        steps.push({ text: 'Circle the answer.', change: cats[right], say: full[right] + ' is the answer.' });
        core.ans = [cats[right]];
      } else {
        core.line = names(right);
        core.prompt = q.replace(/ Circle one\.$/, '') + ' Write it.';
        steps.push({ text: 'Write the answer.', change: full[right], say: full[right] + ' is the answer.' });
        core.ans = [full[right]];
      }
      core.steps = steps;
      return core;
    }
    if (P.ask === 'both') {
      var a = v.d, b = v.e, Ta = V[0][a] + V[1][a], Tb = V[0][b] + V[1][b], ans = Ta - Tb, d0 = V[0][a] - V[0][b], d1 = V[1][a] - V[1][b];
      var qb = fillK(P.q, [full[a], full[b]]);
      core.picture = drawDbar(S, cats, V, Object.assign({}, o, { work: t.af === 'abc' ? 0 : 110 }));
      steps.push({ text: 'Add the 2 bars for ' + full[a] + '.', change: full[a] + ': ' + F(V[0][a]) + ' + ' + F(V[1][a]) + ' = ' + F(Ta), say: 'Use both grades: the ' + cn(0) + ' bar and the ' + cn(1) + ' bar.' });
      steps.push({ text: 'Add the 2 bars for ' + full[b] + '.', change: full[b] + ': ' + F(V[0][b]) + ' + ' + F(V[1][b]) + ' = ' + F(Tb), say: 'Find 2 totals first.' });
      steps.push({ text: 'Subtract the totals.', change: F(Ta) + ' ' + MINUS + ' ' + F(Tb) + ' = ' + F(ans), say: 'How many more means subtract.' });
      var one = [d0, d1].filter(function (x) { return x > 0 && x !== ans; }).sort(function (x, y) { return y - x; });
      var wrong = (one.length ? [[one[0], 'used one grade only']] : []).concat([[Ta + Tb, 'added, not subtracted'], [Ta, 'the total for ' + full[a] + ' only'], [ans + step, 'read one step too many']]);
      A_ = F(ans); words0 = unit ? A_ + ' ' + unit : A_;
      core.mistake = F(wrong[0][0]) + ' = ' + wrong[0][1] + '.';
      if (t.af === 'abc') {
        var sn = {}, its = [[A_, '']]; sn[A_] = 1;
        wrong.forEach(function (w) { var x = F(w[0]); if (!sn[x] && its.length < 3 && w[0] > 0) { sn[x] = 1; its.push([x, w[1]]); } });
        var sh2 = shuffle(K.mulberry(ans * 7 + a * 13 + b), [0, 1, 2]);
        core.choices = { items: sh2.map(function (k) { return its[k][0]; }), right: sh2.indexOf(0), why: sh2.map(function (k) { return its[k][1]; }) };
        core.prompt = qb + ' Circle the answer.';
        steps.push({ text: 'Circle the answer.', change: words0, say: 'The answer is ' + words0 + '.' });
        core.ans = [A_];
      } else if (t.af === 'line') {
        var acc = [words0];
        if (acc.indexOf(A_) < 0) acc.push(A_);
        var wd = ans <= 20 ? K.words(ans) : '';
        if (wd && (qb + ' ' + core.picture.replace(/<[^>]+>/g, ' ')).toLowerCase().indexOf(wd) < 0) acc.push(wd);
        core.line = acc; core.prompt = qb + ' Write the answer.'; core.ans = [acc[0]];
        steps.push({ text: 'Write the answer.', change: acc[0], say: 'The answer is ' + acc[0] + '.' });
      } else {
        core.prompt = qb; core.frame = '[]' + (unit ? ' ' + unit : ''); core.ans = [A_];
        steps.push({ text: 'Write the answer.', change: words0, say: 'The answer is ' + words0 + '.' });
      }
      core.steps = steps.slice(-6);
      return core;
    }
    if (P.ask === 'mo') {
      var dd = v.d, cl = v.c, bg = 1 - cl, x0 = V[0][dd], x1 = V[1][dd], kn = keys.map(function (k) { return /^(.*?) ?(\d+)$/.exec(k); });
      var qm = fillK(P.q, [full[dd]]), who = (/^([A-Z][a-z]+) says/.exec(qm) || [0, 'Mo'])[1], diff = V[bg][dd] - V[cl][dd];
      core.picture = drawDbar(S, cats, V, o);
      steps.push({ text: 'Read the ' + cn(0) + ' bar for ' + full[dd] + '.', change: keys[0] + ': ' + on(x0), say: 'Put your ruler on the top of the bar. Read across.' });
      steps.push({ text: 'Read the ' + cn(1) + ' bar for ' + full[dd] + '.', change: keys[1] + ': ' + on(x1), say: 'Put your ruler on the top of the bar. Read across.' });
      core.mistake = keys[0] + ': ' + F(x1) + ', ' + keys[1] + ': ' + F(x0) + ' = the colors swapped: ' + keys[0] + ' is ' + cn(0) + '.';
      if (t.af === 'abc') {
        var pair = function (p0, p1) { return keys[0] + ': ' + F(p0) + ', ' + keys[1] + ': ' + F(p1); };
        var ee = v.e, its2 = [[pair(x0, x1), ''], [pair(x1, x0), 'the colors swapped'], [pair(V[0][ee], V[1][ee]), 'read the bars for ' + full[ee]]];
        var sh3 = shuffle(K.mulberry(x0 * 11 + x1 * 5 + dd), [0, 1, 2]);
        core.choices = { items: sh3.map(function (k) { return its2[k][0]; }), right: sh3.indexOf(0), why: sh3.map(function (k) { return its2[k][1]; }) };
        core.prompt = qm.replace(/ Explain why \w+ is wrong\.$/, ' Which numbers show why ' + who + ' is wrong? Circle the answer.');
        steps.push({ text: 'Circle the answer.', change: its2[0][0], say: keys[bg] + ' has more, so ' + who + ' is wrong.' });
        core.ans = [its2[0][0]];
      } else if (t.af === 'line') {
        var bigK = keys[bg], acc2 = [bigK + ' has ' + F(diff) + ' more', bigK + ' has ' + F(diff) + ' more ' + P.noun, bigK + ', ' + F(diff) + ' more', bigK + ': ' + F(diff) + ' more'];
        steps.push({ text: 'Subtract: the bigger bar minus the smaller.', change: F(V[bg][dd]) + ' ' + MINUS + ' ' + F(V[cl][dd]) + ' = ' + F(diff), say: keys[bg] + ' has more, so ' + who + ' is wrong.' });
        core.line = acc2;
        core.prompt = qm.replace(/ Explain why (\w+) is wrong\.$/, ' Explain why $1 is wrong: which ' + kn[0][1].toLowerCase() + ' has more, and how many more? Write it.');
        steps.push({ text: 'Write the answer.', change: acc2[0], say: acc2[0] + '.' });
        core.ans = [acc2[0]];
      } else {
        core.prompt = qm;
        core.frame = keys[0] + ': [] ' + keys[1] + ': [] ' + kn[0][1] + ' [] has more.';
        core.ans = [F(x0), F(x1), kn[bg][2]];
        core.join = '; ';
        core.leak = 'joined';   // the grade's own number ("Grade [4] has more") is one of the 2 printed on the page by design
        core.meta.answerText = keys[0] + ': ' + F(x0) + ', ' + keys[1] + ': ' + F(x1) + ', ' + keys[bg] + ' has more';
        steps.push({ text: 'The taller bar has more.', change: keys[0] + ': ' + F(x0) + ', ' + keys[1] + ': ' + F(x1) + ', ' + kn[0][1] + ' ' + kn[bg][2] + ' has more', say: keys[bg] + ' has more, so ' + who + ' is wrong.' });
      }
      core.steps = steps;
      return core;
    }
    // draw: the series' bars left out; the key is the finished chart
    var dj = P.ser[0], blank = V.map(function (row, k) { return k === dj ? row.map(function () { return 0; }) : row; });
    var list = cats.map(function (c, i) { return c + ' ' + F(V[dj][i]); }).join(', ');
    core.picture = drawDbar(S, cats, blank, o);
    core.meta.keyPicture = drawDbar(S, cats, V, o);
    core.meta.check = 'teacher';
    core.meta.checkNote = 'Teacher check: the ' + keys[dj] + ' bars match this chart.';
    core.meta.answerText = list;
    core.prompt = fillK(P.q, []).replace('{list}', list);
    core.ans = [];
    var onL = cats.map(function (c, i) { return i; }).filter(function (i) { return dOn(S, V[dj][i]); }), hfL = cats.map(function (c, i) { return i; }).filter(function (i) { return !dOn(S, V[dj][i]); });
    steps = [{ text: 'Read the key: ' + keys[dj] + ' is ' + cn(dj) + '.', change: keys[dj] + ' is ' + cn(dj), say: 'Draw the ' + keys[dj] + ' bars in ' + cn(dj) + ', next to the ' + cn(1 - dj) + ' ones.' },
      { text: 'Read the scale.', change: 'each line is ' + F(step), say: 'Count the lines in ' + F(step) + 's.' }];
    if (onL.length) steps.push({ text: 'Draw the bars that end on a line.', change: onL.map(function (i) { return cats[i] + ' ' + F(V[dj][i]); }).join(', '), say: 'The top of the bar is on the line for its number.' });
    if (hfL.length) steps.push({ text: 'Draw the bars that end halfway.', change: hfL.map(function (i) { return cats[i] + ' ' + on(V[dj][i]); }).join(', '), say: 'An odd number ends halfway between two lines.' });
    steps.push({ text: 'Check each bar.', change: list, say: 'Read each bar back across to the scale.' });
    core.steps = steps;
    core.mistake = hfL.length ? 'A bar for ' + F(V[dj][hfL[0]]) + ' drawn to a line: it ends halfway between ' + F(V[dj][hfL[0]] - h) + ' and ' + F(V[dj][hfL[0]] + h) + '.' : 'Each line is ' + F(step) + ': the bar for ' + F(V[dj][0]) + ' stops at the line labeled ' + F(V[dj][0]) + ', not ' + F(V[dj][0]) + ' lines up.';
    return core;
  }

  function def(type, label, grades) {
    return {
      label: label, grades: grades, formLadder: true, defaults: {},
      tiers: function (P) { var Q = normP(type, P); return (Q.S.f === 'd' ? (MORE_ASK[Q.ask] ? mTiers(Q) : dTiers(Q)) : tiersOf(Q)).map(function (t) { return Object.assign({ simple: 1 }, t); }); },
      defaultTier: function () { return 1; },
      pick: function (r, t, P0) {
        var P = normP(type, P0);
        if (P.S.f === 'd' && MORE_ASK[P.ask]) { var gm = mPick(r, P, t); if (gm) return gm; throw new Error(type + ': no values'); }
        if (P.S.f === 'd') { for (var j = 0; j < 20; j++) { var gd = dPick(r, P, t); if (gd) return { t: t, V: gd.V, d: gd.d, s: gd.s }; } throw new Error(type + ': no values'); }
        for (var i = 0; i < 20; i++) { var got = pickValues(r, P, t); if (got) return { t: t, vals: got.vals, idx: got.idx }; }
        throw new Error(type + ': no values');
      },
      build: (function (b0) { return function (v, P0) { var P = normP(type, P0 || {}); return P.S.f === 'd' ? (MORE_ASK[P.ask] ? mBuild(v, P) : dBuild(v, P)) : b0(v, P0); }; })(build(type))
    };
  }
  var D = {
    chart_bar: def('chart_bar', 'Read a bar chart', ['G1', 'G2', 'G3', 'G4', 'G5']),
    chart_pict: def('chart_pict', 'Read a picture graph', ['G1', 'G2', 'G3']),
    chart_tally: def('chart_tally', 'Count tally marks; read a tally chart', ['G1', 'G2', 'G3'])
  };
  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'charts', strandId: 'statistics-data', types: Object.keys(D), defs: D, util: { scaleOf: scaleOf, fill: fill, colorName: colorName,
    draw: { T: T, svg: svg, marks: marks, sym: sym, icons: icons, bar: drawBar, pict: drawPict, tally: drawTallyChart, tallyMarks: drawTallyMarks, dbar: drawDbar } } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.charts = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
