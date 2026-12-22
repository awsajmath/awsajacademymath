/* Regenerate engine: the WORD-PROBLEM BANK (family "wp"; L1, Tim 11 Dec).
 *
 * Five types, one per schema, all built by one builder from story FRAMES with number ranges:
 *   wp_puttogether  Put together   K to G5      a + b = w      (result: w; part: b)
 *   wp_takeaway     Take away      K to G5      a - b = r      (result: r; change: b; start: a)
 *   wp_compare      Compare        G1 to G5     a - b = d      (difference: d; bigger: a; smaller: b)
 *   wp_equalgroups  Equal groups   G2 to G5     g x e = t      (product: t; share: e; groups: g)
 *   wp_timesmany    Times as many  G4 and G5    k x e = t      (product: t; one: e; times: k)
 * Frames: lessons/regen/banks/wp_<name>.json, 12 per schema per grade (band 0 easy x5, band 1 medium x5, band 2 hard x2);
 * the shared names, settings and limits: banks/wp_style.json. A frame is written and checked once; the engine fills
 * the names and the numbers (in the frame's ranges and rules), and works out the answer, the bar model, the Write and
 * Solve lines, the Steps, the Why line and the key. Nothing is typed by hand.
 *   frame = { id, grade, band, unknown, text: "{A} has {a} dates. ...", unit, nums: { a: [lo, hi] | {set: [...]} },
 *             rule?: noregroup | regroup | tens | zeros, max?, min?, dec?: 1 (tenths), obj? (K picture), vocab? }
 * Tiers are the bands (0, 1, 2): Same, Easier and Harder pick a frame from the band; params.unknown (the lesson
 * problem's own unknown, from the hand tags in banks/wp_tags.json) is kept when the band has one. A practice page
 * (params.avoid) uses each frame once; when a band runs out, the nearest band lends one.
 * The problem carries meta.wp for the Read, Circle, Draw, Write, Solve card (lessons/player/regenview.js): the vocabulary
 * line (on screen and in the key, never on the printed student page), the rows (full Read, Circle, Draw, Write, Solve at
 * every level; Tim, 11 Dec: no fade), the bar (with ?), its key copy and a blank outline.
 * EDGE TIERS (wp_style.json edges; frames with "edge", 6 each, picked only by params.edge): below K within 3 and within 5,
 * below Grade 2 Equal groups a Grade 1 style tier with pictures and a small-groups tier, above Grade 5 Grade 6 numbers and
 * Grade 6 decimals to hundredths (dec: 2). The ladders (build_regen_matches.py wp_ladder) step into them, so every Easier
 * and Harder from a word problem is a word problem of the same schema.
 * node reads the JSON files; the browser reads window.RegenBanks (banks/wp_banks.js, built by banks/build_wp_banks.js).
 * types/wp_solve.js checks every frame and every problem.
 */
(function (root) {
  'use strict';
  var NODE = typeof module !== 'undefined' && module.exports;
  var Regen = NODE ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick;
  var TYPES = ['wp_puttogether', 'wp_takeaway', 'wp_compare', 'wp_equalgroups', 'wp_timesmany'];

  function load(name) {
    if (NODE) return require('../banks/' + name + '.json');
    return root.RegenBanks && root.RegenBanks[name];
  }
  var STYLE = load('wp_style');
  if (!STYLE) { if (typeof console !== 'undefined') console.warn('Regen wp: load banks/wp_banks.js before types/wp.js'); return; }

  var MINUS = '−', TIMES = '×', DIV = '÷';
  var WHOLE = '#fff8e1', PART = '#d6ecd0', GAPC = '#ffe9a8', NAVY = '#1F4E8C', KEYC = '#d62828', INK = '#222';
  var FONT = 'font-family="Andika,sans-serif"';
  var ADD = { wp_puttogether: 1, wp_takeaway: 1, wp_compare: 1 };
  // the three numbers of each schema (the third is worked out from the first two) and which one each unknown asks for
  var VARS = { wp_puttogether: ['a', 'b', 'w'], wp_takeaway: ['a', 'b', 'r'], wp_compare: ['a', 'b', 'd'], wp_equalgroups: ['g', 'e', 't'], wp_timesmany: ['k', 'e', 't'] };

  // ------------------------------------------------------------ numbers (integers; tenths frames work in tenths)
  function digitsOf(n) { return String(Math.abs(n)).split('').reverse().map(Number); }
  function carries(x, y) { var a = digitsOf(x), b = digitsOf(y); for (var i = 0; i < Math.max(a.length, b.length); i++) if ((a[i] || 0) + (b[i] || 0) >= 10) return true; return false; }
  function borrows(x, y) { var a = digitsOf(x), b = digitsOf(y); for (var i = 0; i < b.length; i++) if ((a[i] || 0) < b[i]) return true; return false; }
  function drawOne(r, spec, sc, rule) {
    if (spec && spec.set) return pick(r, spec.set) * sc;
    var lo = Math.round(spec[0] * sc), hi = Math.round(spec[1] * sc);
    if (rule === 'tens') return ri(r, Math.ceil(lo / 10), Math.floor(hi / 10)) * 10;
    return ri(r, lo, hi);
  }
  // draw a frame's numbers: { a, b, w } (or r, d / g, e, t / k, e, t), all integers (tenths when frame.dec)
  function draw(r, type, fr) {
    var sc = scale(fr), V = VARS[type], N = fr.nums, rule = fr.rule;
    for (var tries = 0; tries < 400; tries++) {
      // tenths: the measures are in tenths; a group count or a times number stays whole
      var v = {}, x = drawOne(r, N[V[0]], ADD[type] ? sc : 1, rule), y = drawOne(r, N[V[1]], sc, rule);
      if (rule === 'zeros') {          // the start is a round number (400, 9,000): the exchange crosses zeros
        var p = Math.pow(10, String(x).length - 1); x = Math.max(p, Math.round(x / p) * p);
        if (y % 10 === 0) continue;
      }
      v[V[0]] = x; v[V[1]] = y;
      var whole;
      if (type === 'wp_puttogether') { v.w = x + y; whole = v.w; if (rule === 'noregroup' && carries(x, y) || rule === 'regroup' && !carries(x, y)) continue; }
      else if (ADD[type]) {
        if (x <= y) continue;
        v[V[2]] = x - y; whole = x;
        if (rule === 'noregroup' && borrows(x, y) || (rule === 'regroup' || rule === 'zeros') && !borrows(x, y)) continue;
      } else {
        if (x < 2 || y < 2) continue;
        v.t = x * y; whole = v.t;       // tenths x a whole number = tenths
      }
      if (fr.max != null && whole > fr.max * sc) continue;
      if (fr.min != null && whole < fr.min * sc) continue;
      var vals = V.map(function (k) { return v[k]; });
      // never "1 dates": every number is 2 or more (an edge frame's fr.one names a number the story writes with no unit
      // after it, "{B} brings {b} more.", so 1 reads well there)
      if (V.some(function (k, i) { return vals[i] < (fr.one && fr.one.indexOf(k) >= 0 ? 1 : 2); })) continue;
      if (vals[0] === vals[1] || vals[0] === vals[2] || vals[1] === vals[2]) continue;   // the answer is never a number on the page
      if (fr.dec) {                     // tenths (dec 1) or hundredths (dec 2): every measure has a tenths (hundredths) digit (the group count and the times stay whole)
        var meas = ADD[type] ? V : ['e', 't'];   // (g and k are whole numbers)
        if (meas.some(function (k) { return v[k] % 10 === 0; })) continue;
      }
      return v;
    }
    throw new Error(type + ': no numbers for frame ' + fr.id);
  }
  // a number as the page shows it: a tenths frame shows its measures with one decimal place (a count or a times stays whole)
  var WHOLEVAR = { g: 1, k: 1 };
  function show(n, fr, k) { return fr.dec && !WHOLEVAR[k] ? K.fmt((n / scale(fr)).toFixed(fr.dec)) : K.fmt(n); }
  // a frame's numbers are whole (1), in tenths (dec 1: 10) or in hundredths (dec 2, the Grade 6 edge tier: 100)
  function scale(fr) { return Math.pow(10, fr.dec || 0); }

  // ------------------------------------------------------------ names (a boy and a girl, either first: balanced)
  function names(r) {
    var g = r() < 0.5, A = pick(r, g ? STYLE.girls : STYLE.boys), B = pick(r, g ? STYLE.boys : STYLE.girls);
    return { A: A, B: B };
  }
  function fill(fr, v, nm, sc) {
    return fr.text.replace(/\{([A-Za-z])\}/g, function (m, k) {
      if (k === 'A' || k === 'B') return nm[k];
      if (v[k] == null) throw new Error(fr.id + ': no number for {' + k + '}');
      return show(v[k], fr, k);
    });
  }
  // sentences end with . ? ! and a space (a decimal point has a digit after it)
  function sentences(text) { return String(text).replace(/([.?!])\s+/g, '$1\u0001').split('\u0001').map(function (x) { return x.trim(); }).filter(Boolean); }

  // ------------------------------------------------------------ the bar models (lessons/_kit/defs/_wordprob.py bar_svg, ported)
  function T(x, y, s, fs, col) {
    var c = col || (String(s).charAt(0) === '?' ? NAVY : INK);
    return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" font-size="' + (fs || 26) + '" font-weight="700" text-anchor="middle" ' + FONT + ' fill="' + c + '">' + s + '</text>';
  }
  function R(x, y, w, h, fill, dash) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h + '" fill="' + fill + '" stroke="' + (dash ? '#c0392b' : INK) + '" stroke-width="2.5"' + (dash ? ' stroke-dasharray="7 5"' : '') + '/>';
  }
  // a label: the number, "?" (navy), the key's answer (red), or nothing (the blank outline for the student to fill)
  function lab(L, i, mode) { var s = L.text[i]; if (mode === 'blank') return ''; if (mode === 'key' && i === L.ans) return { s: L.keyText, c: KEYC }; return { s: s, c: null }; }
  // a label in a box maxW wide: a long number (Grade 6: 1,234,567) gets a smaller font so it stays inside its box
  function put(x, y, l, fs, maxW) {
    if (!l) return '';
    if (maxW) fs = Math.max(14, Math.min(fs, Math.floor((maxW - 10) / (0.6 * String(l.s).length))));
    return T(x, y, l.s, fs, l.c);
  }
  function share(x, total) { return Math.max(0.24, Math.min(0.76, x / total)); }
  // Put together, Take away: the whole on top, the two parts below (sized by value, kept readable)
  function partWhole(L, mode) {
    var W = 400, h = 58, f = share(L.v[0], L.v[0] + L.v[1]), body = '';
    body += R(6, 6, W, h, WHOLE) + put(6 + W / 2, 6 + h / 2 + 9, lab(L, 2, mode), 28, W);
    body += R(6, h + 18, W * f, h, PART) + put(6 + W * f / 2, h + 18 + h / 2 + 9, lab(L, 0, mode), 26, W * f);
    body += R(6 + W * f, h + 18, W * (1 - f), h, L.take ? '#fde2dc' : PART) + put(6 + W * f + W * (1 - f) / 2, h + 18 + h / 2 + 9, lab(L, 1, mode), 26, W * (1 - f));
    return K.svgWrap(W + 12, 2 * h + 24, body, L.title);
  }
  // Compare: the bigger amount's bar on top, the smaller below, the gap dashed
  function compareBars(L, mode) {
    var W = 400, h = 52, f = share(L.v[1], L.v[0]), body = '';
    body += R(6, 6, W, h, WHOLE) + put(6 + W / 2, 6 + h / 2 + 9, lab(L, 0, mode), 26, W);
    body += R(6, h + 18, W * f, h, PART) + put(6 + W * f / 2, h + 18 + h / 2 + 9, lab(L, 1, mode), 26, W * f);
    body += R(6 + W * f, h + 18, W * (1 - f), h, GAPC, true) + put(6 + W * f + W * (1 - f) / 2, h + 18 + h / 2 + 9, lab(L, 2, mode), 26, W * (1 - f));
    return K.svgWrap(W + 12, 2 * h + 24, body, L.title);
  }
  // equal boxes in width w (at most 10 drawn; more show as 4 ... 1)
  function boxes(x0, y, w, n, h, l, fill) {
    var out = '', i, bw;
    if (n <= 10) { bw = w / n; for (i = 0; i < n; i++) out += R(x0 + i * bw, y, bw, h, fill) + put(x0 + (i + 0.5) * bw, y + h / 2 + 8, l, n > 6 ? 18 : 22, bw); return out; }
    bw = w / 6;
    [l, l, l, l, { s: '...', c: null }, l].forEach(function (t, j) { out += (j !== 4 ? R(x0 + j * bw, y, bw, h, fill) : '') + put(x0 + (j + 0.5) * bw, y + h / 2 + 8, t, 20, bw); });
    return out;
  }
  // Equal groups (the total on top, equal groups below) and Times as many (one bar, then the bar k times as long).
  // When the count is the unknown, the student copy shows one group (one bar) and a dashed rest: "? groups", "? times".
  function groupBars(L, mode) {
    var W = 420, x0 = 6, body = '', n = L.n, hide = L.cntUnknown && mode !== 'key';
    var each = lab(L, 1, mode), tot = lab(L, 2, mode), cnt = lab(L, 0, mode);
    var rest = function (x, y, w, h, word) { return R(x, y, w, h, 'none', true) + (mode === 'blank' ? '' : T(x + w / 2, y + h / 2 + 8, word, 22)); };
    if (L.tm) {
      var lx = 96, bx = x0 + lx, BW = W - lx, one = BW / (hide ? 4 : Math.min(n, 10));
      body += R(bx, 8, one, 40, PART) + put(bx + one / 2, 36, each, 22) + T(x0 + lx / 2, 35, 'one', 18);
      if (hide) body += R(bx, 60, one, 40, WHOLE) + put(bx + one / 2, 88, each, 22) + rest(bx + one, 60, BW - one, 40, '? times');
      else {
        body += boxes(bx, 60, BW, n, 40, each, WHOLE);
        if (cnt) body += T(x0 + lx / 2, 87, cnt.s + ' times', 18, cnt.c);
      }
      body += '<path d="M' + bx + ' 108 v8 H' + (bx + BW) + ' v-8" fill="none" stroke="' + INK + '" stroke-width="2.5"/>' + put(bx + BW / 2, 140, tot, 24);
      return K.svgWrap(W + 12, 150, body, L.title);
    }
    body += R(x0, 8, W, 42, WHOLE) + put(x0 + W / 2, 37, tot, 26);
    if (hide) { var bw = W / 4; body += R(x0, 60, bw, 42, PART) + put(x0 + bw / 2, 89, each, 24) + rest(x0 + bw, 60, W - bw, 42, '? groups'); }
    else body += boxes(x0, 60, W, n, 42, each, PART);
    return K.svgWrap(W + 12, 110, body, L.title);
  }

  // ------------------------------------------------------------ K: the objects (the teacher reads the story aloud)
  function objRow(kind, n, x0, y, s, cross, from) {
    var out = '';
    for (var i = 0; i < n; i++) {
      var x = x0 + i * s + s / 2;
      out += Regen.drawObj(kind, x, y, s * 0.92, 1);
      if (cross && i >= from) out += '<path d="M' + (x - s * 0.36) + ' ' + (y - s * 0.36) + ' L' + (x + s * 0.36) + ' ' + (y + s * 0.36) + ' M' + (x + s * 0.36) + ' ' + (y - s * 0.36) + ' L' + (x - s * 0.36) + ' ' + (y + s * 0.36) + '" stroke="' + KEYC + '" stroke-width="5" stroke-linecap="round"/>';
    }
    return out;
  }
  function kPicture(type, uk, kind, join, v) {
    var s = 46, body = '', W, H;
    function box(x, y, w, h) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="12" fill="#fff" stroke="#555" stroke-width="2.5"/>'; }
    function word(x, y, t) { return '<text x="' + x + '" y="' + y + '" font-size="20" font-weight="700" ' + FONT + ' fill="#555">' + t + '</text>'; }
    if (type === 'wp_puttogether' && uk === 'result') {          // two groups side by side
      var w1 = v.a * s + 16, w2 = v.b * s + 16;
      body = box(2, 2, w1, s + 16) + objRow(kind, v.a, 10, 10 + s / 2, s) + box(w1 + 22, 2, w2, s + 16) + objRow(kind, v.b, w1 + 30, 10 + s / 2, s);
      W = w1 + w2 + 26; H = s + 20;
    } else if (type === 'wp_puttogether' && uk === 'part' && !join) {    // the whole: a in a box, the rest outside
      var wa = v.a * s + 16;
      body = box(2, 2, wa, s + 16) + objRow(kind, v.a, 10, 10 + s / 2, s) + objRow(kind, v.b, wa + 18, 10 + s / 2, s);
      W = wa + 22 + v.b * s; H = s + 20;
    } else if (type === 'wp_puttogether') {                     // join, change unknown: First a, Now w
      body = word(2, 22 + s / 2, 'First') + objRow(kind, v.a, 70, 14 + s / 2, s) + word(2, 40 + s * 1.5, 'Now') + objRow(kind, v.w, 70, 32 + s * 1.5, s);
      W = 74 + Math.max(v.a, v.w) * s; H = 2 * s + 40;
    } else if (uk === 'result') {                                // take away: the start, the part that goes crossed out
      body = objRow(kind, v.a, 4, 6 + s / 2, s, true, v.a - v.b);
      W = 8 + v.a * s; H = s + 12;
    } else if (uk === 'change') {                                // First a, Now r
      body = word(2, 22 + s / 2, 'First') + objRow(kind, v.a, 70, 14 + s / 2, s) + word(2, 40 + s * 1.5, 'Now') + objRow(kind, v.r, 70, 32 + s * 1.5, s);
      W = 74 + v.a * s; H = 2 * s + 40;
    } else {                                                     // start: Now r, and the b that went (crossed out)
      body = word(2, 22 + s / 2, 'Now') + objRow(kind, v.r, 70, 14 + s / 2, s) + word(2, 40 + s * 1.5, 'Gone') + objRow(kind, v.b, 70, 32 + s * 1.5, s, true, 0);
      W = 74 + Math.max(v.r, v.b) * s; H = 2 * s + 40;
    }
    return K.svgWrap(Math.ceil(W), Math.ceil(H), body, 'objects');
  }
  // the Grade 1 style Equal groups edge tier (below Grade 2): g boxes side by side, e objects in each
  function groupPicture(kind, g, e) {
    var s = 42, bw = e * s + 16, gap = 18, body = '';
    for (var i = 0; i < g; i++) {
      var x = 2 + i * (bw + gap);
      body += '<rect x="' + x + '" y="2" width="' + bw + '" height="' + (s + 16) + '" rx="12" fill="#fff" stroke="#555" stroke-width="2.5"/>' + objRow(kind, e, x + 8, 10 + s / 2, s);
    }
    return K.svgWrap(Math.ceil(g * bw + (g - 1) * gap + 4), s + 20, body, 'objects');
  }

  // ------------------------------------------------------------ the routine: Write, Solve, Check, Why, vocabulary, mistake
  var SCHEMA = { wp_puttogether: 'Put together', wp_takeaway: 'Take away', wp_compare: 'Compare', wp_equalgroups: 'Equal groups', wp_timesmany: 'Times as many' };
  var COUNT_ON = 8;     // M12 (Tim, 8 Dec): a missing part with a gap of 8 or less: count on in small jumps
  function routine(type, uk, v, fr, prompt) {
    var f = function (k) { return show(v[k], fr, k); }, Q = '?', out = {};
    var add = function (x, y) { return f(x) + ' + ' + f(y); }, sub = function (x, y) { return f(x) + ' ' + MINUS + ' ' + f(y); };
    var big = function (x, y) { return v[x] >= v[y] ? add(x, y) : add(y, x); };
    var countOn = function (from, to, gap) { return !fr.dec && v[gap] <= COUNT_ON; };
    var q = String(prompt).toLowerCase(), jumps = function (x) { return x + (x === '1' ? ' jump' : ' jumps'); };
    if (type === 'wp_puttogether') {
      if (uk === 'result') { out.eq = f('a') + ' + ' + f('b') + ' = ' + Q; out.solve = big('a', 'b') + ' = ' + f('w'); out.check = sub('w', 'b') + ' = ' + f('a'); out.op = '+'; out.why = 'Why? Point to the whole.';
        out.vocab = 'In all: put the parts together.'; out.mistake = v.a !== v.b ? show(Math.abs(v.a - v.b), fr) + ' = subtracted, not added.' : ''; }
      else { out.eq = f('a') + ' + ' + Q + ' = ' + f('w'); out.op = MINUS; out.why = 'Why? Point to the missing part.'; out.vocab = 'The rest: find the missing part.';
        if (countOn('a', 'w', 'b')) { out.solve = 'count on from ' + f('a') + ' to ' + f('w') + ': ' + jumps(f('b')); out.change = f('a') + ' + ' + f('b') + ' = ' + f('w'); }
        else out.solve = sub('w', 'a') + ' = ' + f('b');
        out.check = add('a', 'b') + ' = ' + f('w'); out.mistake = show(v.w + v.a, fr) + ' = added the whole and the part.'; }
    } else if (type === 'wp_takeaway') {
      if (uk === 'result') { out.eq = sub('a', 'b') + ' = ' + Q; out.solve = sub('a', 'b') + ' = ' + f('r'); out.check = big('r', 'b') + ' = ' + f('a'); out.op = MINUS;
        out.why = 'Why? Point to the part left.'; out.vocab = 'Left: take away.'; out.mistake = show(v.a + v.b, fr) + ' = added, not taken away.'; }
      else if (uk === 'change') { out.eq = f('a') + ' ' + MINUS + ' ' + Q + ' = ' + f('r'); out.op = MINUS; out.why = 'Why? Point to the part that goes.'; out.vocab = 'Some go: find the part that goes.';
        if (countOn('r', 'a', 'b')) { out.solve = 'count on from ' + f('r') + ' to ' + f('a') + ': ' + jumps(f('b')); out.change = f('r') + ' + ' + f('b') + ' = ' + f('a'); }
        else out.solve = sub('a', 'r') + ' = ' + f('b');
        out.check = sub('a', 'b') + ' = ' + f('r'); out.mistake = show(v.a + v.r, fr) + ' = added the two numbers.'; }
      else { out.eq = Q + ' ' + MINUS + ' ' + f('b') + ' = ' + f('r'); out.solve = big('b', 'r') + ' = ' + f('a'); out.check = sub('a', 'b') + ' = ' + f('r'); out.op = '+';
        out.why = 'Why? Point to the whole.'; out.vocab = 'At the start: find the whole. Add.'; out.mistake = v.b !== v.r ? show(Math.abs(v.b - v.r), fr) + ' = subtracted, not added back.' : ''; }
    } else if (type === 'wp_compare') {
      if (uk === 'difference') { out.eq = sub('a', 'b') + ' = ' + Q; out.op = MINUS; out.why = 'Why? Point to the gap.';
        out.vocab = /fewer/.test(q) ? 'How many fewer: find the difference.' : 'How many more: find the difference.';
        if (countOn('b', 'a', 'd')) { out.solve = 'count on from ' + f('b') + ' to ' + f('a') + ': ' + jumps(f('d')); out.change = f('b') + ' + ' + f('d') + ' = ' + f('a'); }
        else out.solve = sub('a', 'b') + ' = ' + f('d');
        out.check = add('b', 'd') + ' = ' + f('a'); out.mistake = show(v.a + v.b, fr) + ' = added, not compared.'; }
      else if (uk === 'bigger') { out.eq = f('b') + ' + ' + f('d') + ' = ' + Q; out.solve = big('b', 'd') + ' = ' + f('a'); out.check = sub('a', 'd') + ' = ' + f('b'); out.op = '+';
        out.why = 'Why? Point to the longer bar.'; out.vocab = /longer/.test(q) ? 'Longer: add the difference.' : 'More: add the difference.';
        out.mistake = v.b !== v.d ? show(Math.abs(v.b - v.d), fr) + ' = subtracted, but this one is more.' : ''; }
      else { out.eq = sub('a', 'd') + ' = ' + Q; out.solve = sub('a', 'd') + ' = ' + f('b'); out.check = big('b', 'd') + ' = ' + f('a'); out.op = MINUS;
        out.why = 'Why? Point to the shorter bar.';
        out.vocab = /fewer/.test(prompt + ' ' + (fr.text || '')) ? 'Fewer: subtract the difference.' : /shorter/.test(fr.text) ? 'Shorter: subtract the difference.' : 'Less: subtract the difference.';
        out.mistake = show(v.a + v.d, fr) + ' = added, but this one is less.'; }
    } else {
      var tm = type === 'wp_timesmany', n = tm ? 'k' : 'g';
      if (uk === 'product') { out.eq = f(n) + ' ' + TIMES + ' ' + f('e') + ' = ' + Q; out.solve = out.eq.replace(Q, f('t')); out.check = f('t') + ' ' + DIV + ' ' + f(n) + ' = ' + f('e'); out.op = TIMES;
        out.vocab = tm ? 'Times as many: multiply.' : 'Each: equal groups. Multiply.'; out.mistake = show(v[n] * scale(fr) + v.e, fr) + ' = added, not multiplied.'; }
      else if (uk === 'share' || uk === 'one') { out.eq = f('t') + ' ' + DIV + ' ' + f(n) + ' = ' + Q; out.solve = out.eq.replace(Q, f('e')); out.check = f(n) + ' ' + TIMES + ' ' + f('e') + ' = ' + f('t'); out.op = DIV;
        out.vocab = tm ? 'Times as many: divide for one bar.' : 'Equally: share. Divide.'; out.mistake = v.t > v[n] * scale(fr) ? show(v.t - v[n] * scale(fr), fr) + ' = subtracted, not divided.' : show(v.t * v[n], fr) + ' = multiplied, not divided.'; }
      else { out.eq = f('t') + ' ' + DIV + ' ' + f('e') + ' = ' + Q; out.solve = out.eq.replace(Q, f(n)); out.check = f(n) + ' ' + TIMES + ' ' + f('e') + ' = ' + f('t'); out.op = DIV;
        out.vocab = tm ? 'How many times: divide.' : 'Groups of: divide by the group size.'; out.mistake = show(v.t - v.e, fr, fr.dec ? 'e' : 't') + ' = subtracted, not divided.'; }
      out.why = tm ? 'Why? Point to one bar.' : 'Why? Point to one group.';
      // the inverse fact names the whole numbers: a tenths frame keeps its decimals in each number (fmt above)
    }
    if (fr.vocab) out.vocab = fr.vocab;
    return out;
  }
  // the first column that needs an exchange, in its own words ("Exchange 1 hundred for 10 tens ...")
  var UNIT = ['one', 'ten', 'hundred', 'thousand', 'ten thousand', 'hundred thousand', 'million', 'ten million'];
  function places(x, y, op) {
    var a = digitsOf(x), b = digitsOf(y);
    for (var i = 0; i < Math.max(a.length, b.length); i++) if (op === '+' ? (a[i] || 0) + (b[i] || 0) >= 10 : (a[i] || 0) < (b[i] || 0))
      return op === '+' ? ' Exchange 10 ' + UNIT[i] + 's for 1 ' + UNIT[i + 1] + ' when you need to.' : ' Exchange 1 ' + UNIT[i + 1] + ' for 10 ' + UNIT[i] + 's when you need to.';
    return '';
  }
  // the exchange the Solve line needs (house word "exchange"; Tim, 11 Dec)
  function exchange(type, uk, v) {
    if (type === 'wp_puttogether' && uk === 'result' || type === 'wp_takeaway' && uk === 'start' || type === 'wp_compare' && uk === 'bigger') {
      var p = type === 'wp_puttogether' ? [v.a, v.b] : type === 'wp_takeaway' ? [v.b, v.r] : [v.b, v.d];
      return places(p[0], p[1], '+');
    }
    if (type === 'wp_equalgroups' || type === 'wp_timesmany') return '';
    var q = type === 'wp_puttogether' ? [v.w, v.a] : type === 'wp_takeaway' ? (uk === 'result' ? [v.a, v.b] : [v.a, v.r]) : (uk === 'difference' ? [v.a, v.b] : [v.a, v.d]);
    return places(q[0], q[1], MINUS);
  }

  // ------------------------------------------------------------ the type
  var DEMO = {
    wp_puttogether: [{ label: 'K, put together (pictures)', params: { grade: 'K' }, values: { id: 'k-pt-e1', seed: 3 }, src: 'Bank frame k-pt-e1' },
      { label: 'G3, missing part', params: { grade: 'G3' }, values: { id: 'g3-pt-m2', seed: 5 }, src: 'Bank frame g3-pt-m2' }],
    wp_takeaway: [{ label: 'K, take away (pictures)', params: { grade: 'K' }, values: { id: 'k-ta-e2', seed: 2 }, src: 'Bank frame k-ta-e2' },
      { label: 'G2, start unknown', params: { grade: 'G2' }, values: { id: 'g2-ta-h1', seed: 4 }, src: 'Bank frame g2-ta-h1' }],
    wp_compare: [{ label: 'G2, how many more', params: { grade: 'G2' }, values: { id: 'g2-cmp-e1', seed: 1 }, src: 'Bank frame g2-cmp-e1' },
      { label: 'G5, decimals', params: { grade: 'G5' }, values: { id: 'g5-cmp-h1', seed: 6 }, src: 'Bank frame g5-cmp-h1' }],
    wp_equalgroups: [{ label: 'G2, equal groups of 5', params: { grade: 'G2' }, values: { id: 'g2-eg-e1', seed: 1 }, src: 'Bank frame g2-eg-e1' },
      { label: 'G4, share', params: { grade: 'G4' }, values: { id: 'g4-eg-m3', seed: 2 }, src: 'Bank frame g4-eg-m3' }],
    wp_timesmany: [{ label: 'G4, times as many', params: { grade: 'G4' }, values: { id: 'g4-tm-e2', seed: 1 }, src: 'Bank frame g4-tm-e2' },
      { label: 'G4, one bar unknown (hard)', params: { grade: 'G4' }, values: { id: 'g4-tm-h2', seed: 2 }, src: 'Bank frame g4-tm-h2' }]
  };
  var SIGFRAME = {};      // a problem's signature -> its frame id (a practice page's avoid list says which frames are used)

  function wpType(type) {
    var bank = load(type);
    if (!bank) { if (typeof console !== 'undefined') console.warn('Regen wp: no bank ' + type); return; }
    var frames = bank.frames, byId = {}, grades = STYLE.schemas[type].grades.slice();
    frames.forEach(function (fr) { byId[fr.id] = fr; });
    // a grade's frames; params.edge picks an edge tier instead (wp_style.json edges: within 3 and within 5 below K, Grade 6 above
    // Grade 5 ...), which is never part of the grade's own bands
    function inGrade(g, edge) { return frames.filter(function (fr) { return fr.grade === g && (fr.edge || '') === (edge || ''); }); }
    function sigOf(p) { return type + '|' + p.prompt + '|' + p.frame + '|' + p.ans; }

    function build(v, P) {
      var fr = byId[v.id];
      if (!fr) throw new Error(type + ': no frame ' + v.id);
      var r = K.mulberry(K.fnv(type + '|' + v.id + '|' + v.seed)), nums = v.nums || draw(r, type, fr), nm = v.names || names(r);
      var text = fill(fr, nums, nm), s = sentences(text), story = s.slice(0, -1).join(' '), prompt = s[s.length - 1];
      var V = VARS[type], key = STYLE.schemas[type].unknowns[fr.unknown], ans = show(nums[key], fr, key);
      // the two numbers on the page, in the order the story gives them
      var shown = (fr.text.match(/\{([a-z])\}/g) || []).map(function (m) { return m[1]; });
      var known = shown.map(function (k) { return show(nums[k], fr, k); });
      var rt = routine(type, fr.unknown, nums, fr, prompt), xch = fr.dec || /^count on/.test(rt.solve) ? '' : exchange(type, fr.unknown, nums);
      var schema = SCHEMA[type], art = /^[AEIOU]/.test(schema) ? 'an' : 'a';
      // the bar: labels in the schema's order, "?" for the unknown
      var L = { text: [], v: [], ans: -1, keyText: ans, title: schema + ' bar model' };
      var lbl = function (k) { return k === key ? '?' : show(nums[k], fr, k); };
      var picture, pictureKey, pictureBlank, barWords;
      if (type === 'wp_puttogether' || type === 'wp_takeaway') {
        var order = type === 'wp_puttogether' ? ['a', 'b', 'w'] : ['r', 'b', 'a'];
        L.v = [nums[order[0]], nums[order[1]]]; L.text = order.map(lbl); L.ans = order.indexOf(key); L.take = type === 'wp_takeaway';
        barWords = 'whole ' + L.text[2] + ', parts ' + L.text[0] + ' and ' + L.text[1];
        picture = partWhole(L); pictureKey = partWhole(L, 'key'); pictureBlank = partWhole(L, 'blank');
      } else if (type === 'wp_compare') {
        L.v = [nums.a, nums.b]; L.text = ['a', 'b', 'd'].map(lbl); L.ans = ['a', 'b', 'd'].indexOf(key);
        barWords = L.text[0] + ' and ' + L.text[1] + ', the gap ' + L.text[2];
        picture = compareBars(L); pictureKey = compareBars(L, 'key'); pictureBlank = compareBars(L, 'blank');
      } else {
        var n = type === 'wp_timesmany' ? 'k' : 'g';
        L.text = [n, 'e', 't'].map(lbl); L.ans = [n, 'e', 't'].indexOf(key); L.n = nums[n]; L.tm = type === 'wp_timesmany'; L.cntUnknown = key === n;
        barWords = L.cntUnknown ? 'total ' + L.text[2] + ', ' + (L.tm ? 'one bar ' : 'groups of ') + L.text[1] :
          L.tm ? 'one bar ' + L.text[1] + ', ' + L.text[0] + ' times, total ' + L.text[2] : L.text[0] + ' groups of ' + L.text[1] + ', total ' + L.text[2];
        picture = groupBars(L); pictureKey = groupBars(L, 'key'); pictureBlank = groupBars(L, 'blank');
      }
      var pics = P.grade === 'K' || !!fr.obj;
      if (pics) {                          // Kindergarten (and the Grade 1 style edge tier): the objects are the picture
        picture = pictureKey = type === 'wp_equalgroups' ? groupPicture(fr.obj, nums.g, nums.e) : kPicture(type, fr.unknown, fr.obj, fr.band === 2, nums);
        pictureBlank = '';
      }
      var echo = P.grade === 'K' || P.grade === 'G1';
      var drawText = P.grade === 'K' ? 'Show it with counters.' : pics ? 'Show the groups with counters.' : 'Draw ' + art + ' ' + schema + ' bar.';
      var steps = [
        { text: echo ? 'Read it two times. Class echo.' : 'Read it two times.', change: '', say: echo ? 'I read a short part. You say it back.' : 'Read the story. Then read it again.' },
        { text: 'Circle ' + known[0] + ' and ' + known[1] + '.', change: known.join(', ') + ', ' + fr.unit, say: 'Circle the numbers. Circle the word ' + fr.unit + '.' },
        { text: drawText, change: pics ? schema : barWords, say: schema + '. ' + rt.vocab },
        { text: 'Write ' + rt.eq + (/\?$/.test(rt.eq) ? '' : '.'), change: rt.eq, say: '? is the number we find.' },
        { text: 'Solve: ' + rt.solve + '.', change: rt.change || rt.solve, say: 'Check: ' + rt.check + '.' + xch },
        { text: rt.why, change: ans + ' ' + fr.unit, say: 'The answer is ' + ans + ' ' + fr.unit + '.' }
      ];
      var core = {
        story: story, prompt: prompt, frame: '[] ' + fr.unit, picture: picture, ans: [ans], steps: steps, mistake: rt.mistake,
        meta: {
          // a Grade 6 edge tier (drawn with Grade 5 params, there is no Grade 6 in the engine) says Grade 6 on the card and the page
          gradeLabel: fr.edge && STYLE.edges[fr.edge] && STYLE.edges[fr.edge].ladderGrade === 'G6' ? 'Grade 6' : undefined,
          id: fr.id, band: fr.band, max: Math.max.apply(null, V.map(function (k) { return nums[k] / scale(fr); })),
          wp: { schema: schema, unknown: fr.unknown, band: fr.band, rows: 'full', vocab: rt.vocab, eq: rt.eq,
            eqKey: rt.eq.replace('?', ans), known: known, unit: fr.unit, grade: P.grade, readAloud: P.grade === 'K', pics: pics, draw: drawText, edge: fr.edge || '',
            pictureKey: pictureKey, pictureBlank: pictureBlank, why: rt.why, solve: rt.solve }
        }
      };
      SIGFRAME[sigOf({ prompt: prompt, frame: core.frame, ans: K.answerFrom([ans]).answer })] = fr.id;
      return core;
    }

    Regen.register(type, {
      label: 'Word problem: ' + SCHEMA[type], grades: grades, bank: bank, family: 'wp', schema: SCHEMA[type], defaults: {},
      defaultTier: function () { return 1; },
      tiers: function (P) {
        var bands = [];
        inGrade(P.grade, P.edge).forEach(function (fr) { if (bands.indexOf(fr.band) < 0) bands.push(fr.band); });
        return bands.sort().map(function (b) { return { band: b, simple: 1 }; });
      },
      pick: function (r, t, P) {
        var all = inGrade(P.grade, P.edge), list = all.filter(function (fr) { return fr.band === t.band; });
        if (P.frame) list = all.filter(function (fr) { return fr.id === P.frame; });       // the checker draws one frame
        if (!list.length) throw new Error(type + ': no frame for ' + P.grade + ' band ' + t.band);
        if (P.avoid && P.avoid.length) {
          var used = P.avoid.map(function (s) { return SIGFRAME[s]; }).filter(Boolean);
          var fresh = all.filter(function (fr) { return used.indexOf(fr.id) < 0; });
          var gap = function (fr) { return Math.abs(fr.band - t.band); };
          if (fresh.length && !P.frame) { var g0 = Math.min.apply(null, fresh.map(gap)); list = fresh.filter(function (fr) { return gap(fr) === g0; }); }
        }
        // the lesson problem's own unknown (a hand tag) is kept when this band has it
        if (P.unknown && !P.frame) { var same = list.filter(function (fr) { return fr.unknown === P.unknown; }); if (same.length) list = same; }
        return { id: pick(r, list).id, seed: ri(r, 1, 999999) };
      },
      build: build,
      demo: DEMO[type]
    });
  }
  TYPES.forEach(wpType);

  var api = { TYPES: TYPES, VARS: VARS, STYLE: STYLE, sentences: sentences, draw: draw, show: show, SCHEMA: SCHEMA };
  if (NODE) module.exports = api;
  else root.RegenWP = api;
})(typeof window !== 'undefined' ? window : this);
