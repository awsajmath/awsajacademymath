/* Elementary Math: Regenerate engine, ESTIMATE family (estimating on a number line).
 *
 *   est_arrow  : "What number could the arrow show?"  a line with its 2 end labels and a halfway mark, one arrow,
 *                lettered choices A, B, C of numbers; exactly one is near the arrow, the others are past the end,
 *                on the other side of halfway, or (harder) on the same side but far from the arrow.
 *   est_which  : "Which arrow shows N?"  arrows labeled A, B (C) on the line; answered by letter.
 *   est_closer : "Is N closer to A or to B?"  A and B are the ends of the line; lettered choices A and B.
 *   est_half   : "What number is halfway between A and B?"  write-in digit boxes.
 *
 * Tiers go by line (0 to 10, 0 to 20, 10 to 20, 0 to 100, 40 to 50, 0 to 1,000, 300 to 400, ... 0 to 10,000,000,
 * 6,000,000 to 7,000,000) and then by how close the choices are. Every picture is read back by
 * lessons/regen/types/estimate_solve.js: the end labels, the halfway mark, the arrows and their letters.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, fmt = K.fmt, ri = K.ri;

  // ------------------------------------------------------------ lines
  // size s: 0 = 0 to 10, 1 = to 20, 2 = to 100, 3 = to 1,000 ... 7 = to 10,000,000 (by the end number b)
  function zeroEnd(s) { return s === 0 ? 10 : s === 1 ? 20 : Math.pow(10, s); }
  // a line for a tier: {a, b}; start lines begin at a multiple of their length (10 to 20, 40 to 50, 300 to 400 ...)
  function pickLine(r, t, wide) {
    if (!t.start) return { a: 0, b: zeroEnd(t.s) };
    if (t.s === 1) return { a: 10, b: 20 };
    var p = Math.pow(10, t.s - 1), m = wide && r() < 0.5 ? 2 : 1, a = ri(r, 2, 9 - m) * p;  // from 2p, so a 2-digit line never ends at 20
    return { a: a, b: a + m * p };
  }
  // the step the numbers move in: whole numbers on short lines, 1/100 of the line to 1,000, then 1/20 of the line
  function unitOf(len) { return len <= 20 ? 1 : len < 10000 ? len / 100 : len / 20; }
  function tierList(kindsZero, kindsStart) {
    var list = [];
    for (var s = 0; s <= 7; s++) {
      kindsZero.forEach(function (k, i) { list.push({ s: s, start: 0, kind: k, simple: i === 0 ? 1 : undefined }); });
      if (s >= 1) kindsStart.forEach(function (k) { list.push({ s: s, start: 1, kind: k }); });
    }
    list.forEach(function (t) { if (!t.simple) delete t.simple; });
    return list;
  }
  function findTier(list, want) {
    for (var i = 0; i < list.length; i++) if (Object.keys(want).every(function (k) { return list[i][k] === want[k]; })) return i;
    return 1;
  }
  // a whole number of units between lo and hi (shares of the line) that passes ok(), or null
  function sample(r, L, lo, hi, ok) {
    var len = L.b - L.a, u = unitOf(len), k0 = Math.ceil(lo * len / u - 1e-9), k1 = Math.floor(hi * len / u + 1e-9);
    if (k1 < k0) return null;
    for (var i = 0; i < 80; i++) { var v = L.a + ri(r, k0, k1) * u; if (ok(v)) return v; }
    return null;
  }
  function rel(L, v) { return (v - L.a) / (L.b - L.a); }

  // ------------------------------------------------------------ picture
  // The line fills the card width. End labels below the ends, a red halfway mark (no label), blue arrows
  // pointing down at the line, a capital letter over each lettered arrow, a red dot with its number for est_closer.
  var W = 500, FS = 30, BLUE = '#1F4E8C', RED = '#d62828';
  function textW(s, fs) { return String(s).length * 0.58 * (fs || FS); }
  function geom(a, b, lettered, o) {
    o = o || {};
    var L = Math.max(32, textW(fmt(a)) / 2 + 6), R = W - Math.max(32, textW(fmt(b)) / 2 + 6);
    if (o.dot != null) {
      // the dot's number is centered over the dot: move the ends in just enough that it stays inside the picture
      var f = (o.dot - a) / (b - a), hw = fmt(o.dot).length * 0.6 * 28 / 2 + 4;
      L = Math.max(L, (hw - f * R) / (1 - f));
      R = Math.min(R, (W - hw - (1 - f) * L) / f);
    }
    // the line sits as high as what is above it allows: arrows (with letters), the dot's number, or nothing
    var y = lettered ? 128 : (o.arrows || []).length ? 92 : o.dot != null ? 50 : 20;
    return { L: L, R: R, y: y, x: function (v) { return +(L + (v - a) / (b - a) * (R - L)).toFixed(2); } };
  }
  function estLine(a, b, o) {
    o = o || {};
    var arrows = o.arrows || [], lettered = arrows.some(function (q) { return q.label; }), g = geom(a, b, lettered, o), y = g.y, body = '';
    body += '<line x1="' + (g.L - 14) + '" y1="' + y + '" x2="' + (g.R + 14) + '" y2="' + y + '" stroke="#222" stroke-width="3"/>';
    [[a, g.L], [b, g.R]].forEach(function (e) {
      body += '<line data-k="end" x1="' + e[1] + '" y1="' + (y - 15) + '" x2="' + e[1] + '" y2="' + (y + 15) + '" stroke="#222" stroke-width="3"/>';
      body += '<text data-k="end" x="' + e[1] + '" y="' + (y + 50) + '" text-anchor="middle" font-size="' + FS + '" font-weight="700" font-family="Andika,sans-serif">' + fmt(e[0]) + '</text>';
    });
    if (o.half !== false) {
      var hx = g.x((a + b) / 2);
      body += '<line data-k="half" x1="' + hx + '" y1="' + (y - 11) + '" x2="' + hx + '" y2="' + (y + 11) + '" stroke="' + RED + '" stroke-width="3"/>';
      if (o.ask) body += '<text data-k="ask" x="' + hx + '" y="' + (y + 50) + '" text-anchor="middle" font-size="' + FS + '" font-weight="700" fill="' + RED + '" font-family="Andika,sans-serif">?</text>';
    }
    arrows.forEach(function (q) {
      var ax = g.x(q.v), top = q.label ? 50 : 8;
      body += '<line data-k="arrow" x1="' + ax + '" y1="' + top + '" x2="' + ax + '" y2="' + (y - 30) + '" stroke="' + BLUE + '" stroke-width="5"/>' +
        '<polygon points="' + (ax - 12) + ',' + (y - 30) + ' ' + (ax + 12) + ',' + (y - 30) + ' ' + ax + ',' + (y - 14) + '" fill="' + BLUE + '"/>';
      if (q.label) body += '<text data-k="letter" x="' + ax + '" y="40" text-anchor="middle" font-size="34" font-weight="700" fill="' + BLUE + '" font-family="Andika,sans-serif">' + q.label + '</text>';
    });
    if (o.dot != null) {
      var dx = g.x(o.dot);
      body += '<circle data-k="dot" cx="' + dx + '" cy="' + y + '" r="8" fill="' + RED + '"/>';
      body += '<text data-k="dot" x="' + dx + '" y="' + (y - 22) + '" text-anchor="middle" font-size="28" font-weight="700" fill="' + RED + '" font-family="Andika,sans-serif">' + fmt(o.dot) + '</text>';
    }
    return K.svgWrap(W, y + 62, body, 'number line from ' + fmt(a) + ' to ' + fmt(b));
  }

  // where a number sits, in words for the steps
  function sideWords(L, v) {
    var h = (L.a + L.b) / 2;
    return v < h ? 'before ' + fmt(h) + ', closer to ' + fmt(L.a) : 'after ' + fmt(h) + ', closer to ' + fmt(L.b);
  }
  function stepEnds(L) {
    return { text: 'Read the two ends.', change: fmt(L.a) + ' to ' + fmt(L.b), say: 'The line starts at ' + fmt(L.a) + ' and ends at ' + fmt(L.b) + '.' };
  }
  function stepHalf(L) {
    var h = (L.a + L.b) / 2;
    return { text: 'Find halfway. Look at the red mark.', change: 'halfway is ' + fmt(h), say: 'Halfway between ' + fmt(L.a) + ' and ' + fmt(L.b) + ' is ' + fmt(h) + '.' };
  }
  // ladder of grade defaults: {s, start, kind}
  function defaultsBy(map) { return function (P, list) { return findTier(list, map[P.grade] || map.G1); }; }

  // the wrong numbers for est_arrow / the other arrows for est_which
  function other(r, L, v) {  // inside the line, on the other side of halfway, far from v
    var h = (L.a + L.b) / 2, len = L.b - L.a;
    return sample(r, L, 0.05, 0.95, function (w) { return (w - h) * (v - h) < 0 && Math.abs(w - h) >= 0.08 * len && Math.abs(w - v) >= 0.25 * len; });
  }
  function same(r, L, v) {   // inside the line, on the same side of halfway, but far from v
    var h = (L.a + L.b) / 2, len = L.b - L.a;
    return sample(r, L, 0.05, 0.95, function (w) { return (w - h) * (v - h) > 0 && Math.abs(w - h) >= 0.08 * len && Math.abs(w - v) >= 0.25 * len; });
  }
  function out(r, L) {        // past an end of the line (never below 0)
    var len = L.b - L.a, u = unitOf(len);
    var lo = Math.ceil(0.1 * len / u), hi = Math.floor(0.6 * len / u);
    if (L.a > 0 && r() < 0.5) { var k = ri(r, lo, Math.min(hi, Math.floor(L.a / u) - 1)); if (k >= lo) return L.a - k * u; }
    return L.b + ri(r, lo, hi) * u;
  }

  // ------------------------------------------------------------ est_arrow
  Regen.register('est_arrow', {
    label: 'Estimate: what number could the arrow show?', ownOrder: true, grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function () { return tierList(['out', 'half', 'near'], ['out', 'half', 'near']); },
    defaultTier: defaultsBy({ K: { s: 1, start: 1, kind: 'half' }, G1: { s: 2, start: 0, kind: 'half' }, G2: { s: 3, start: 0, kind: 'half' },
      G3: { s: 3, start: 1, kind: 'half' }, G4: { s: 6, start: 1, kind: 'near' }, G5: { s: 7, start: 1, kind: 'half' } }),
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var L = pickLine(r, t), len = L.b - L.a;
        var v = sample(r, L, 0.05, 0.95, function (x) { return Math.abs(rel(L, x) - 0.5) >= 0.12; });
        if (v == null) continue;
        var w1, w2;
        if (t.kind === 'out') { w1 = out(r, L); w2 = out(r, L); }
        else if (t.kind === 'half') { w1 = other(r, L, v); w2 = r() < 0.5 ? other(r, L, v) : out(r, L); }
        else { w1 = same(r, L, v); w2 = r() < 0.5 ? other(r, L, v) : out(r, L); }
        if (w1 == null || w2 == null || Math.abs(w1 - w2) < 0.1 * len || Math.abs(w1 - v) < 0.25 * len || Math.abs(w2 - v) < 0.25 * len) continue;
        var nums = K.shuffle(r, [v, w1, w2]);
        return { a: L.a, b: L.b, v: v, nums: nums };
      }
      throw new Error('est_arrow: no line');
    },
    build: function (v) {
      var L = { a: v.a, b: v.b }, h = (L.a + L.b) / 2, right = v.nums.indexOf(v.v), items = v.nums.map(fmt);
      var why = v.nums.map(function (n) {
        if (n === v.v) return '';
        if (n < L.a || n > L.b) return fmt(n) + ' is not on this line.';
        if ((n - h) * (v.v - h) < 0) return fmt(n) + ' is on the other side of halfway.';
        return fmt(n) + ' is too far from the arrow.';
      });
      var wrong = v.nums.filter(function (n) { return n !== v.v; });
      var steps = [stepEnds(L), stepHalf(L),
        { text: 'Is the arrow before or after halfway?', change: sideWords(L, v.v), say: 'The arrow is ' + sideWords(L, v.v) + '.' },
        { text: 'Cross out the numbers that do not fit.', change: wrong.map(fmt).join(' and ') + ': no', say: why.filter(Boolean).join(' ') },
        { text: 'Choose the number near the arrow.', change: K.LETTERS[right] + ': ' + fmt(v.v), say: 'The arrow could show ' + fmt(v.v) + '.' }];
      return {
        prompt: 'What number could the arrow show?', picture: estLine(L.a, L.b, { arrows: [{ v: v.v }] }), ans: [items[right]],
        choices: { items: items, right: right, why: why }, steps: steps,
        mistake: why.filter(Boolean).join(' '), meta: { a: L.a, b: L.b, v: v.v, max: L.b }
      };
    },
    demo: [
      { label: 'G4, 200,000 to 300,000 (close choices)', params: { grade: 'G4', tier: findTierStatic('est_arrow', { s: 6, start: 1, kind: 'near' }) },
        values: { a: 200000, b: 300000, v: 280000, nums: [220000, 250000, 280000] },
        src: 'Grade 4 · Number line to 1,000,000 · You Do 6: "Estimate the number at the arrow. Circle it." a) 220,000 b) 250,000 c) 280,000 (exact numbers; arrow at 280,000, not 281,000)' },
      { label: 'G5, 6,000,000 to 7,000,000', params: { grade: 'G5' }, values: { a: 6000000, b: 7000000, v: 6800000, nums: [6200000, 6500000, 6800000] },
        src: 'Grade 5 · Number line to 10,000,000 · You Do 6: a) 6,200,000 b) 6,500,000 c) 6,800,000 (exact numbers; 6,500,000 sits on the halfway mark)' },
      { label: 'K, 10 to 20', params: { grade: 'K' }, values: { a: 10, b: 20, v: 19, nums: [12, 19, 23] },
        src: 'KG · Estimate on a number line to 20 · We Do 4: "The arrow is close to 20. What number could it be?" arrow at 19 (choices modeled)' },
      { label: 'G1, 0 to 100', params: { grade: 'G1' }, values: { a: 0, b: 100, v: 58, nums: [25, 58, 110] },
        src: 'Grade 1 · Estimate numbers on a number line · I Do 1: arrow at 58 on 0 to 100 (choices modeled)' }
    ]
  });

  // ------------------------------------------------------------ est_which
  Regen.register('est_which', {
    label: 'Estimate: which arrow shows the number?', ownOrder: true, grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function () { return tierList(['half2', 'half3', 'near3'], ['half2', 'half3', 'near3']); },
    defaultTier: defaultsBy({ K: { s: 1, start: 1, kind: 'half3' }, G1: { s: 2, start: 0, kind: 'half3' }, G2: { s: 3, start: 0, kind: 'half3' },
      G3: { s: 3, start: 1, kind: 'half3' }, G4: { s: 6, start: 0, kind: 'half3' }, G5: { s: 7, start: 0, kind: 'half3' } }),
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var L = pickLine(r, t), len = L.b - L.a;
        var n = sample(r, L, 0.05, 0.95, function (x) { return Math.abs(rel(L, x) - 0.5) >= 0.12; });
        if (n == null) continue;
        var ws = t.kind === 'half2' ? [other(r, L, n)] : t.kind === 'half3' ? [other(r, L, n), other(r, L, n)] : [same(r, L, n), other(r, L, n)];
        if (ws.some(function (w) { return w == null; })) continue;
        if (ws.length === 2 && Math.abs(ws[0] - ws[1]) < 0.2 * len) continue;
        var at = [n].concat(ws).sort(function (x, y) { return x - y; });
        return { a: L.a, b: L.b, n: n, at: at };
      }
      throw new Error('est_which: no line');
    },
    build: function (v) {
      var L = { a: v.a, b: v.b }, h = (L.a + L.b) / 2, right = v.at.indexOf(v.n), letters = K.LETTERS.slice(0, v.at.length);
      var items = letters.map(function (l) { return 'arrow ' + l; });
      var why = v.at.map(function (x, i) {
        if (x === v.n) return '';
        return 'Arrow ' + letters[i] + ' is ' + ((x - h) * (v.n - h) < 0 ? 'on the other side of halfway.' : 'too far from ' + fmt(v.n) + '.');
      });
      var steps = [stepEnds(L), stepHalf(L),
        { text: 'Is ' + fmt(v.n) + ' before or after halfway?', change: fmt(v.n) + ' is ' + sideWords(L, v.n), say: fmt(v.n) + (v.n < h ? ' is less than ' : ' is more than ') + fmt(h) + '.' },
        { text: 'Find the arrow in that place.', change: 'arrow ' + letters[right], say: why.filter(Boolean).join(' ') + ' Arrow ' + letters[right] + ' shows ' + fmt(v.n) + '.' }];
      return {
        prompt: 'Which arrow shows ' + fmt(v.n) + '?', picture: estLine(L.a, L.b, { arrows: v.at.map(function (x, i) { return { v: x, label: letters[i] }; }) }),
        ans: [items[right]], choices: { items: items, right: right, why: why }, steps: steps,
        mistake: why.filter(Boolean).join(' '), meta: { a: L.a, b: L.b, n: v.n, max: L.b }
      };
    },
    demo: [
      { label: 'K, 10 to 20, three arrows', params: { grade: 'K' }, values: { a: 10, b: 20, n: 18, at: [11, 14, 18] },
        src: 'KG · Estimate on a number line to 20 · You Do 6: "Which arrow shows 18? Circle." arrows at 11, 14, 18 (exact)' },
      { label: 'K, 40 to 50', params: { grade: 'K', tier: findTierStatic('est_which', { s: 2, start: 1, kind: 'near3' }) }, values: { a: 40, b: 50, n: 46, at: [42, 46, 49] },
        src: 'KG · Estimate on a number line to 50 · You Do 8: "Which arrow shows 46? Circle it." arrows at 42, 46, 49 (exact; 49 is only 3 away)' },
      { label: 'K, 0 to 100', params: { grade: 'K', tier: findTierStatic('est_which', { s: 2, start: 0, kind: 'half3' }) }, values: { a: 0, b: 100, n: 94, at: [15, 55, 94] },
        src: 'KG · The number line to 100 · We Do 5: "Where does 94 go? Circle the arrow." arrows at 15, 55, 94 (exact)' }
    ]
  });

  // ------------------------------------------------------------ est_closer
  Regen.register('est_closer', {
    label: 'Estimate: which end is the number closer to?', ownOrder: true, grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function () { return tierList(['pic-clear', 'pic-near', 'nopic-near'], ['pic-clear', 'pic-near', 'nopic-near']); },
    defaultTier: defaultsBy({ K: { s: 1, start: 1, kind: 'pic-clear' }, G1: { s: 2, start: 1, kind: 'pic-clear' }, G2: { s: 3, start: 1, kind: 'pic-near' },
      G3: { s: 4, start: 1, kind: 'pic-near' }, G4: { s: 5, start: 1, kind: 'pic-near' }, G5: { s: 6, start: 1, kind: 'pic-near' } }),
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var L = pickLine(r, t), near = /near/.test(t.kind);
        var n = sample(r, L, 0.04, 0.96, function (x) { var d = Math.abs(rel(L, x) - 0.5); return near ? d > 0.02 && d <= 0.2 : d >= 0.3; });
        if (n == null) continue;
        return { a: L.a, b: L.b, n: n, pic: !/nopic/.test(t.kind) };
      }
      throw new Error('est_closer: no number');
    },
    build: function (v) {
      var L = { a: v.a, b: v.b }, h = (L.a + L.b) / 2, right = v.n < h ? 0 : 1, items = [fmt(L.a), fmt(L.b)];
      var steps = [stepEnds(L),
        { text: 'Find halfway.' + (v.pic ? ' Look at the red mark.' : ''), change: 'halfway is ' + fmt(h), say: 'Halfway between ' + fmt(L.a) + ' and ' + fmt(L.b) + ' is ' + fmt(h) + '.' },
        { text: 'Is ' + fmt(v.n) + ' before or after halfway?', change: fmt(v.n) + (v.n < h ? ' < ' : ' > ') + fmt(h), say: fmt(v.n) + ' is ' + (v.n < h ? 'less' : 'more') + ' than ' + fmt(h) + '.' },
        { text: 'Choose the closer end.', change: fmt(v.n) + ' is closer to ' + items[right], say: (v.n < h ? 'Before' : 'After') + ' halfway, so it is closer to ' + items[right] + '.' }];
      return {
        prompt: 'Is ' + fmt(v.n) + ' closer to ' + items[0] + ' or to ' + items[1] + '?',
        picture: v.pic ? estLine(L.a, L.b, { dot: v.n }) : '', focus: v.pic ? '' : fmt(v.n), ans: [items[right]],
        choices: { items: items, right: right, why: items.map(function (x, i) { return i === right ? '' : x + ' is the far end: halfway is ' + fmt(h) + '.'; }) },
        steps: steps, mistake: 'Choosing ' + items[1 - right] + ' = not using halfway (' + fmt(h) + ').', meta: { a: L.a, b: L.b, n: v.n, max: L.b }
      };
    },
    demo: [
      { label: 'K, 10 to 20', params: { grade: 'K' }, values: { a: 10, b: 20, n: 12, pic: true },
        src: 'KG · Estimate on a number line to 20 · You Do 3: "Is 12 closer to 10 or to 20? Circle." (exact)' },
      { label: 'G2, 900 to 1,000', params: { grade: 'G2', tier: findTierStatic('est_closer', { s: 3, start: 1, kind: 'nopic-near' }) }, values: { a: 900, b: 1000, n: 934, pic: false },
        src: 'Grade 2 · Estimate on a number line to 1,000 · Exit 1: "Is 934 closer to 900 or 1,000?" (exact)' }
    ]
  });

  // ------------------------------------------------------------ est_half
  Regen.register('est_half', {
    label: 'Halfway between two numbers', ownOrder: true, grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function () { return tierList(['pic'], ['pic', 'nopic']); },
    defaultTier: defaultsBy({ K: { s: 2, start: 1, kind: 'pic' }, G1: { s: 2, start: 1, kind: 'pic' }, G2: { s: 3, start: 1, kind: 'pic' },
      G3: { s: 4, start: 1, kind: 'pic' }, G4: { s: 5, start: 1, kind: 'nopic' }, G5: { s: 7, start: 1, kind: 'pic' } }),
    pick: function (r, t) {
      // from 0: the end changes (0 to 14, 0 to 60, 0 to 800), so Same is not the same problem again (audit, 22 Dec)
      var L = t.start ? pickLine(r, t, true) : { a: 0, b: t.s === 0 ? 2 * ri(r, 2, 5) : t.s === 1 ? 2 * ri(r, 6, 10) : 2 * ri(r, 2, 5) * Math.pow(10, t.s - 1) };
      return { a: L.a, b: L.b, pic: t.kind === 'pic' };
    },
    build: function (v, P) {
      var d = v.b - v.a, h = d / 2, m = v.a + h, mid = P && P.word === 'midpoint';
      var steps = [{ text: 'Read the two ends.', change: fmt(v.a) + ' and ' + fmt(v.b), say: 'The numbers are ' + fmt(v.a) + ' and ' + fmt(v.b) + '.' },
        { text: 'Find the gap between them.', change: fmt(v.b) + ' − ' + fmt(v.a) + ' = ' + fmt(d), say: 'From ' + fmt(v.a) + ' to ' + fmt(v.b) + ' is ' + fmt(d) + '.' },
        { text: 'Halve the gap.', change: 'half of ' + fmt(d) + ' is ' + fmt(h), say: 'Half of ' + fmt(d) + ' is ' + fmt(h) + '.' },
        { text: 'Count on from ' + fmt(v.a) + '.', change: fmt(v.a) + ' + ' + fmt(h) + ' = ' + fmt(m), say: 'Halfway is ' + fmt(m) + '.' }];
      if (v.a === 0) steps.splice(1, 1, { text: 'The gap is the end number.', change: 'gap ' + fmt(d), say: 'The line starts at 0, so the gap is ' + fmt(d) + '.' });
      return {
        // params.word 'midpoint' (round 5): "Find the midpoint of 800 and 900. | The midpoint is []." (G3 to G5 lessons)
        prompt: mid ? 'Find the midpoint of ' + fmt(v.a) + ' and ' + fmt(v.b) + '.' : 'What number is halfway between ' + fmt(v.a) + ' and ' + fmt(v.b) + '?',
        frame: mid ? 'The midpoint is [].' : '',
        picture: v.pic ? estLine(v.a, v.b, { ask: true }) : '', ans: [fmt(m)], steps: steps,
        mistake: v.a === 0 ? fmt(d) + ' = the whole line, not half of it.' : fmt(h) + ' = half of the gap, not counted on from ' + fmt(v.a) + '.',
        meta: { a: v.a, b: v.b, max: v.b }
      };
    },
    demo: [
      { label: 'K, 10 to 20', params: { grade: 'K', tier: findTierStatic('est_half', { s: 1, start: 1, kind: 'pic' }) }, values: { a: 10, b: 20, pic: true },
        src: 'KG · Estimate on a number line to 20 · I Do 1: "Find halfway on the 10 to 20 line." (exact)' },
      { label: 'G2, 600 to 800', params: { grade: 'G2' }, values: { a: 600, b: 800, pic: true },
        src: 'Grade 2 · Estimate on a number line to 1,000 · You Do 1: "Find halfway between 600 and 800." (exact)' },
      { label: 'G4, 20,000 to 30,000', params: { grade: 'G4' }, values: { a: 20000, b: 30000, pic: false },
        src: 'Grade 4 · Round within 1,000,000 · Check 3: "What is halfway between 20,000 and 30,000?" (exact)' }
    ]
  });

  // tier index of a kind of tier (used by the demo entries above; the tier lists do not depend on params)
  function findTierStatic(type, want) {
    var list = type === 'est_half' ? tierList(['pic'], ['pic', 'nopic']) :
      type === 'est_closer' ? tierList(['pic-clear', 'pic-near', 'nopic-near'], ['pic-clear', 'pic-near', 'nopic-near']) :
      type === 'est_which' ? tierList(['half2', 'half3', 'near3'], ['half2', 'half3', 'near3']) : tierList(['out', 'half', 'near'], ['out', 'half', 'near']);
    return findTier(list, want);
  }
})(typeof window !== 'undefined' ? window : this);
