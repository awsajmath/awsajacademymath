/* Elementary Math: Regenerate engine, Multiplication and Division strand
 * (strand id multiplication-division-operations in lessons/intervention/pathways.json).
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def)
 * and uses the helpers in Regen.kit. In node: require('./strands/multdiv.js') after
 * require('./regen.js'); in the browser: <script src="strands/multdiv.js"> after regen.js.
 *
 * Type names are prefixed multdiv_ (handoff/regen-strands/README.md). Short names below.
 * Types (all number, picture or model problems; word problems come later from checked banks):
 *   multdiv_groups    equal groups: how many in all?                       G1 to G3
 *   multdiv_array     arrays: write the multiplication for the rows          G2 to G3
 *   multdiv_share     share into equal groups / put into groups of           G1 to G3
 *   multdiv_double    double and halve                                       K to G2 (G3, G5 prereqs)
 *   multdiv_fact      times-table facts, × and ÷ (tables 2 to 12)            G2 to G4 (G5 prereqs)
 *   multdiv_missing   missing number in a × or ÷ fact                        G2 to G4
 *   multdiv_compare   <, > or = with × and ÷ (reasoning about multiplication) G2 to G3
 *   multdiv_tens      × and ÷ with multiples of 10, 100, 1,000 (2 steps)     G3 to G5
 *   multdiv_column    column multiplication (up to 4-digit × 2-digit)        G3 to G5
 *   multdiv_area      area model multiplication                              G3 to G4
 *   multdiv_divide    short division, then long division (no remainder)      G3 to G5
 *   multdiv_remainder division with a remainder                              G3 to G5
 *   multdiv_factors   find all the factors (G5: factor pairs, fixed rows)     G3 to G5
 *   multdiv_orderops  order of operations, with brackets (up to 3 layers)    G5
 *   multdiv_machine   function machines (1 and 2 steps, forward and back)    G4 to G5
 *   multdiv_three     multiply three numbers (easiest pair first)            G3 to G4
 *   multdiv_primefactors  a number as a product of primes (factor trees)     G5
 *   multdiv_story     one-step word problems: multiply, share, group, how many needed  G2 to G5
 * Round 1 (Dec 11), each in the lesson's own words and frame (params from lessons/regen/strands/multdiv_params.py):
 *   multdiv_family    complete the fact family (4 facts, numbers given)       G2 to G3
 *   multdiv_divfacts  a × b = p. Write the 2 division facts                  G2 to G4
 *   multdiv_twofacts  two multiplications for an array                        G2 to G3
 *   multdiv_fourfacts 4 facts for an array                                    G2
 *   multdiv_doublefact use the 3s to find the 6s (h: 2, 3, 4)                 G2 to G3
 *   multdiv_adjust    × 9 from × 10, × 99 / 101 / 999 from × 100 or 1,000 (m) G3 to G5
 *   multdiv_split     split a factor: 7 = 5 + 2, 11 = 10 + 1 (factor, parts)  G3
 *   multdiv_related   tens and hundreds from a known fact (op)                G3 to G5
 *   multdiv_timesas   p = a × b: p is [] times as many as b                   G4
 *   multdiv_nextfact  one or two more (fewer) groups from a known fact (dir) G2 to G5
 *   multdiv_divfactors divide by factors in two steps                         G4 to G5
 * Round 3 (Dec 18):
 *   multdiv_combos    combinations: 4 shirts. 3 caps. How many combinations?   G3
 *   multdiv_timesword times as many stories: bigger, how many times, smaller, more and times   G4
 *   multdiv_onezero   × and ÷ by 1 and 0 (the lesson's own 2 or 3 lines), "0 flowers in each vase"   G3
 *   multdiv_twostep   multiply, then take away: 4 boxes of 9 pens, gives away 6   G3 to G4
 *   multdiv_pkshare   share between teddies: how many each, or the left over   PK
 *   multdiv_x5        × 5: multiply by 10, then halve                          G3 to G5
 * × and ÷ by 10, 100, 1,000 use the CPV type times10 (hops); counting in steps uses sequence.
 *
 * Pictures follow the lessons' own models (lessons/_kit/defs/_g2_mult.py groups and plates,
 * _w10_g2g3.py arrays, g4 area model grid, _w07_g4.py short division, model_colors.py).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('multdiv.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, mulberry = K.mulberry, fmt = K.fmt, nd = K.nd,
    digitAt = K.digitAt, randD = K.randD, svgWrap = K.svgWrap, storyName = K.storyName;

  // ------------------------------------------------------------ colors (lessons/_kit/model_colors.py, _g2_mult.py)
  var C = {
    plate: '#fff8e1', blue: '#2f86d6', red: '#e04a3a', yel: '#f2c300', dot: '#2f6fd1', ink: '#222',
    tens: '#dbeaf7', ones: '#fde3c0', corner: '#e9eef4',
    head: { 3: '#d3e3f8', 2: '#d6ecd0', 1: '#fdeebd', 0: '#f8cfca', 4: '#e8d9f0', 5: '#f6dcc8' },
    rule: '#fdeebd', io: '#ffffff'
  };
  var FONT = 'font-family="Andika,sans-serif"';
  var PLACE_SHORT = K.PLACE_SHORT;
  function T(x, y, s, fs, extra) {
    return '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-size="' + (fs || 26) + '" font-weight="700" ' + FONT + (extra ? ' ' + extra : '') + '>' + s + '</text>';
  }
  function ctr(x, y, r, fill) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + fill + '" stroke="#222" stroke-width="1.3"/>'; }
  function plural(n, one, many) { return n === 1 ? one : (many || one + 's'); }

  // dice positions inside one group (as in _g2_mult.py), as fractions of the group box
  var POS = {
    1: [[.5, .5]], 2: [[.3, .5], [.7, .5]], 3: [[.29, .66], [.5, .3], [.71, .66]],
    4: [[.31, .31], [.69, .31], [.31, .69], [.69, .69]], 5: [[.27, .27], [.73, .27], [.5, .5], [.27, .73], [.73, .73]],
    6: [[.27, .25], [.73, .25], [.27, .5], [.73, .5], [.27, .75], [.73, .75]]
  };
  // n equal groups of k counters: plates (k up to 6) or boxes with 2 rows of 5 places (k 7 to 10)
  function groupsPic(n, k) {
    var r = 10, gap = 16, body = '', W, H, perRow;
    // plates grow for 5 and 6 so the counters do not touch; groups per row: the layout closest to a card's shape
    if (k <= 6) { W = H = k >= 5 ? 92 : 5 * r + 16; } else { W = 5 * 2.3 * r + 16; H = 2 * 2.3 * r + 16; }
    perRow = 1;
    for (var q = 1, best = 1e9; q <= Math.min(n, 5); q++) {
      var rr = Math.ceil(n / q), cost = Math.abs(Math.log((q * W + (q - 1) * gap) / (rr * H + (rr - 1) * gap) / 1.3));
      if (cost < best - 1e-9) { best = cost; perRow = q; }
    }
    for (var g = 0; g < n; g++) {
      var x0 = 4 + (g % perRow) * (W + gap), y0 = 4 + Math.floor(g / perRow) * (H + gap);
      if (k <= 6) {
        body += '<circle cx="' + (x0 + W / 2) + '" cy="' + (y0 + H / 2) + '" r="' + (W / 2) + '" fill="' + C.plate + '" stroke="#222" stroke-width="2"/>';
        POS[k].forEach(function (p) { body += ctr(x0 + p[0] * W, y0 + p[1] * H, r, C.blue); });
      } else {
        body += '<rect x="' + x0 + '" y="' + y0 + '" width="' + W + '" height="' + H + '" rx="10" fill="' + C.plate + '" stroke="#222" stroke-width="2"/>';
        for (var i = 0; i < k; i++) body += ctr(x0 + 8 + ((i % 5) + .5) / 5 * (W - 16), y0 + 8 + (Math.floor(i / 5) + .5) / 2 * (H - 16), r, C.blue);
      }
    }
    var cols = Math.min(n, perRow), rows = Math.ceil(n / perRow);
    return svgWrap(8 + cols * W + (cols - 1) * gap, 8 + rows * H + (rows - 1) * gap, body, 'equal groups');
  }
  // an array of counters: rows by cols
  function arrayPic(rows, cols, color, label) {
    var r = 12, gap = 32, body = '';
    for (var i = 0; i < rows; i++) for (var j = 0; j < cols; j++) body += ctr(8 + r + j * gap, 8 + r + i * gap, r, color || C.red);
    return svgWrap(16 + 2 * r + (cols - 1) * gap, 16 + 2 * r + (rows - 1) * gap, body, label || 'array');
  }
  // loose counters in rows of 10 (a small gap after 5), color per block
  function rowsBlock(n, color, y0, r) {
    r = r || 11; var gap = 2 * r + 7, body = '';
    for (var i = 0; i < n; i++) {
      var c = i % 10, row = Math.floor(i / 10);
      body += ctr(6 + r + c * gap + (c >= 5 ? 12 : 0), y0 + r + row * gap, r, color);
    }
    return { body: body, w: 12 + 2 * r + 9 * gap + 12, h: Math.ceil(n / 10) * gap - 7 + 2 };
  }
  function loosePic(n, color) {
    var b = rowsBlock(n, color || C.red, 4);
    return svgWrap(b.w, b.h + 8, b.body, 'counters');
  }
  // counters to share (on top) and n empty plates (below)
  function sharePic(total, n) {
    var b = rowsBlock(total, C.red, 4), R = 32, gap = 18, y = b.h + 30 + R, body = b.body;
    var pw = n * 2 * R + (n - 1) * gap, W = Math.max(b.w + 12, pw + 8), x0 = (W - pw) / 2;
    for (var i = 0; i < n; i++) body += '<circle cx="' + (x0 + R + i * (2 * R + gap)) + '" cy="' + y + '" r="' + R + '" fill="' + C.plate + '" stroke="#222" stroke-width="2"/>';
    return svgWrap(W, y + R + 4, body, 'counters and plates');
  }
  // double: n red, then n yellow (two-color counters)
  function doublePic(n) {
    var a = rowsBlock(n, C.red, 4), b = rowsBlock(n, C.yel, a.h + 22);
    return svgWrap(a.w, a.h + b.h + 30, a.body + '<line x1="4" y1="' + (a.h + 13) + '" x2="' + (a.w - 4) + '" y2="' + (a.h + 13) + '" stroke="#bbb" stroke-width="2" stroke-dasharray="5 5"/>' + b.body, 'double');
  }
  // area model grid: columns = parts of a, rows = parts of b; product cells left empty
  // key: each product cell filled in red (#d62828)
  function areaPic(colsParts, rowsParts, key) {
    var cw = 130, rh = 76, hw = 96, fs = 32, body = '', x0 = 4, y0 = 4;
    body += '<rect x="' + x0 + '" y="' + y0 + '" width="' + hw + '" height="' + rh + '" fill="' + C.corner + '" stroke="#555" stroke-width="2.4"/>' + T(x0 + hw / 2, y0 + rh / 2 + fs * .36, '×', fs);
    colsParts.forEach(function (v, i) {
      var x = x0 + hw + i * cw;
      body += '<rect x="' + x + '" y="' + y0 + '" width="' + cw + '" height="' + rh + '" fill="' + (v >= 10 ? C.tens : C.ones) + '" stroke="#555" stroke-width="2.4"/>' + T(x + cw / 2, y0 + rh / 2 + fs * .36, fmt(v), fs, 'data-h="c"');
    });
    rowsParts.forEach(function (u, j) {
      var y = y0 + (j + 1) * rh;
      body += '<rect x="' + x0 + '" y="' + y + '" width="' + hw + '" height="' + rh + '" fill="' + (u >= 10 ? C.tens : C.ones) + '" stroke="#555" stroke-width="2.4"/>' + T(x0 + hw / 2, y + rh / 2 + fs * .36, fmt(u), fs, 'data-h="r"');
      colsParts.forEach(function (v, i) {
        body += '<rect x="' + (x0 + hw + i * cw) + '" y="' + y + '" width="' + cw + '" height="' + rh + '" fill="#fff" stroke="#555" stroke-width="2.4"/>';
        if (key) body += T(x0 + hw + i * cw + cw / 2, y + rh / 2 + fs * .36, fmt(u * v), fs, 'fill="#d62828" data-cell="' + j + '-' + i + '"');
      });
    });
    if (rowsParts.length < 2) return svgWrap(8 + hw + colsParts.length * cw, 8 + (rowsParts.length + 1) * rh, body, 'area model');
    // 4 parts: "Add the parts" beside the model, a column for each place, as on the slides and papers (S4, _kit/area_add.py)
    var parts = [], total = 0, bw = 56, bh = 50, x1 = 8 + hw + colsParts.length * cw + 50, col = '';
    rowsParts.forEach(function (u) { colsParts.forEach(function (v) { parts.push(u * v); total += u * v; }); });
    var n = String(total).length, W = n * bw;
    col += T(x1 + W / 2, 18, 'Add the parts', 20, 'fill="#444"');
    ['Th', 'H', 'T', 'O'].slice(-n).forEach(function (t, i) { col += T(x1 + (i + .5) * bw, 42, t, 20, 'fill="#444"'); });
    parts.concat([total]).forEach(function (v, j) {
      var y = 50 + j * bh + (j === parts.length ? 12 : 0), d = String(v); while (d.length < n) d = ' ' + d;
      for (var i = 0; i < n; i++) {
        col += '<rect x="' + (x1 + i * bw) + '" y="' + y + '" width="' + bw + '" height="' + bh + '" fill="#fff" stroke="#555" stroke-width="2.2"/>';
        if (key && d[i] !== ' ') col += T(x1 + (i + .5) * bw, y + bh / 2 + 34 * .36, d[i], 34, 'fill="#d62828" data-add="' + j + '"');
      }
    });
    var yl = 50 + parts.length * bh;
    col += T(x1 - 24, yl - bh / 2 + 13, '+', 36) + '<line x1="' + (x1 - 38) + '" y1="' + (yl + 6) + '" x2="' + (x1 + W + 2) + '" y2="' + (yl + 6) + '" stroke="#222" stroke-width="4"/>';
    return svgWrap(x1 + W + 4, yl + 12 + bh + 4, '<g transform="translate(0 46)">' + body + '</g>' + col, 'area model and adding the parts');
  }
  // column multiplication layout: place value headers, the two numbers, the answer line
  // key: the finished method, partial-product rows (2-digit multiplier) and the total in red (#d62828)
  function columnPic(a, b, width, key) {
    var cw = 52, hh = 34, fs = 32, body = '', sa = String(a), sb = String(b), n = width;
    var x0 = 4 + cw; // one spare column on the left for the × sign
    for (var i = 0; i < n; i++) {
      var k = n - 1 - i, x = x0 + i * cw;
      body += '<rect x="' + x + '" y="4" width="' + cw + '" height="' + hh + '" fill="' + (C.head[k] || '#eee') + '" stroke="#555" stroke-width="1.5"/>' +
        '<text x="' + (x + cw / 2) + '" y="' + (4 + hh * .7) + '" text-anchor="middle" font-size="16" font-weight="700" fill="#333" ' + FONT + '>' + PLACE_SHORT[k] + '</text>';
    }
    function row(s, y, tag) {
      var out = '';
      for (var i = 0; i < s.length; i++) out += T(x0 + (n - s.length + i) * cw + cw / 2, y, s[i], fs, 'data-row="' + tag + '"');
      return out;
    }
    var y1 = 4 + hh + 44, y2 = y1 + 50;
    body += row(sa, y1, 'a') + row(sb, y2, 'b') + T(4 + cw / 2, y2, '×', fs);
    var yl = y2 + 16, rh = 56, xr = x0 + n * cw;
    // a 2-digit multiplier gets one empty row per partial product, a line, then the total row
    var parts = sb.length > 1 ? sb.length : 0, yb = yl + rh * (parts + 1);
    body += '<line x1="4" y1="' + yl + '" x2="' + xr + '" y2="' + yl + '" stroke="#222" stroke-width="3"/>';
    for (i = 1; i < parts; i++) body += '<line x1="' + x0 + '" y1="' + (yl + rh * i) + '" x2="' + xr + '" y2="' + (yl + rh * i) + '" stroke="#ccc" stroke-width="1.2"/>';
    if (parts) body += T(4 + cw / 2, yl + rh * parts - 14, '+', fs) + '<line x1="4" y1="' + (yl + rh * parts) + '" x2="' + xr + '" y2="' + (yl + rh * parts) + '" stroke="#222" stroke-width="3"/>';
    body += '<line x1="4" y1="' + yb + '" x2="' + xr + '" y2="' + yb + '" stroke="#222" stroke-width="3"/>';
    if (key) {
      var KEY = 'fill="#d62828"', o = b % 10, tn = b - o;
      if (parts) { body += row(String(a * o), yl + rh - 16, 'p1" ' + KEY + ' data-k="1') + row(String(a * tn), yl + 2 * rh - 16, 'p2" ' + KEY + ' data-k="1'); }
      body += row(String(a * b), yb - 16, 't" ' + KEY + ' data-k="1');
    }
    for (i = 0; i <= n; i++) body += '<line x1="' + (x0 + i * cw) + '" y1="' + (4 + hh) + '" x2="' + (x0 + i * cw) + '" y2="' + yb + '" stroke="#ccc" stroke-width="1.2"/>';
    return svgWrap(xr + 6, yb + 6, body, 'column multiplication');
  }
  // short division: divisor, bracket, dividend digits; empty cells for the answer above
  // key: the answer digits in red in the top row, over their places (no leading zeros)
  function busPic(dividend, divisor, key) {
    var d = String(dividend), s = String(divisor), cell = 52, fs = 32, n = d.length, dw = s.length * 26 + 30;
    var ox = 4 + dw, oy = 30, body = '';
    for (var i = 0; i < n; i++) {
      var k = n - 1 - i;
      body += '<text x="' + (ox + i * cell + cell / 2) + '" y="22" text-anchor="middle" font-size="16" font-weight="700" fill="#666" ' + FONT + '>' + (PLACE_SHORT[k] || '') + '</text>';
      for (var j = 0; j < 2; j++) body += '<rect x="' + (ox + i * cell) + '" y="' + (oy + j * cell) + '" width="' + cell + '" height="' + cell + '" fill="#fff" stroke="#c9d3dd" stroke-width="1.2"/>';
      body += T(ox + i * cell + cell / 2, oy + cell * 1.5 + fs * .36, d[i], fs, 'data-dvd="1"');
    }
    body += '<path d="M ' + ox + ' ' + (oy + 2 * cell - 4) + ' L ' + ox + ' ' + (oy + cell) + ' L ' + (ox + n * cell) + ' ' + (oy + cell) + '" fill="none" stroke="#222" stroke-width="3.5"/>';
    body += T(4 + dw / 2 - 4, oy + cell * 1.5 + fs * .36, s, fs, 'data-dvs="1"');
    if (key) { var qs = String(dividend / divisor); for (i = 0; i < qs.length; i++) body += T(ox + (n - qs.length + i) * cell + cell / 2, oy + cell / 2 + fs * .36, qs[i], fs, 'fill="#d62828" data-q="1"'); }
    return svgWrap(ox + n * cell + 6, oy + 2 * cell + 6, body, 'short division');
  }
  // function machine: input → rule boxes → output; '?' marks the unknown end
  function machinePic(input, rules, output) {
    if (rules.length > 1) return machinePicTall(input, rules, output);
    var bw = 96, rw = 104, h = 62, ag = 46, fs = 28, x = 4, y = 6, body = '';
    function box(w, s, fill, tag, dashed) {
      var out = '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="10" fill="' + fill + '" stroke="#222" stroke-width="2.5"' + (dashed ? ' stroke-dasharray="7 5"' : '') + '/>' +
        T(x + w / 2, y + h / 2 + fs * .36, s, fs, 'data-m="' + tag + '"' + (s === '?' ? ' fill="#1F4E8C"' : ''));
      x += w; return out;
    }
    function arrow() {
      var x1 = x + 6, x2 = x + ag - 6, cy = y + h / 2;
      x += ag;
      return '<line x1="' + x1 + '" y1="' + cy + '" x2="' + (x2 - 10) + '" y2="' + cy + '" stroke="#555" stroke-width="3"/>' +
        '<polygon points="' + (x2 - 10) + ',' + (cy - 7) + ' ' + x2 + ',' + cy + ' ' + (x2 - 10) + ',' + (cy + 7) + '" fill="#555"/>';
    }
    body += box(bw, input == null ? '?' : fmt(input), C.io, 'in', input == null);
    rules.forEach(function (rl) { body += arrow() + box(rw, rl[0] + ' ' + fmt(rl[1]), C.rule, 'rule'); });
    body += arrow() + box(bw, output == null ? '?' : fmt(output), C.io, 'out', output == null);
    return svgWrap(x + 4, h + 12, body, 'function machine');
  }
  // 2 or more steps: top to bottom, so the machine fills a tall card (side by side it drew too small)
  function machinePicTall(input, rules, output) {
    var w = 150, h = 62, ag = 44, fs = 30, x = 6, y = 4, body = '', cx = x + w / 2;
    function box(s, fill, tag, dashed) {
      var out = '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="10" fill="' + fill + '" stroke="#222" stroke-width="2.5"' + (dashed ? ' stroke-dasharray="7 5"' : '') + '/>' +
        T(cx, y + h / 2 + fs * .36, s, fs, 'data-m="' + tag + '"' + (s === '?' ? ' fill="#1F4E8C"' : ''));
      y += h; return out;
    }
    function arrow() { // a down arrow; the line ends where its head starts
      var y1 = y + 6, y2 = y + ag - 6;
      y += ag;
      return '<line x1="' + cx + '" y1="' + y1 + '" x2="' + cx + '" y2="' + (y2 - 10) + '" stroke="#555" stroke-width="3" data-down="1"/>' +
        '<polygon points="' + (cx - 7) + ',' + (y2 - 10) + ' ' + cx + ',' + y2 + ' ' + (cx + 7) + ',' + (y2 - 10) + '" fill="#555"/>';
    }
    body += box(input == null ? '?' : fmt(input), C.io, 'in', input == null);
    rules.forEach(function (rl) { body += arrow() + box(rl[0] + ' ' + fmt(rl[1]), C.rule, 'rule'); });
    body += arrow() + box(output == null ? '?' : fmt(output), C.io, 'out', output == null);
    return svgWrap(w + 12, y + 4, body, 'function machine');
  }

  // ------------------------------------------------------------ small helpers
  function inRange(r, lo, hi, test) {
    for (var t = 0; t < 600; t++) { var v = ri(r, lo, hi); if (!test || test(v)) return v; }
    throw new Error('multdiv: no number in range');
  }
  function storyOn(P, r, line) { return P.story ? line.replace('{name}', storyName(r)) : ''; }
  function countList(step, n) { var a = []; for (var i = 1; i <= n; i++) a.push(fmt(i * step)); return a.join(', '); }
  function factorsOf(n) { var f = []; for (var i = 1; i <= n; i++) if (n % i === 0) f.push(i); return f; }

  var D = {};

  // ---- 1. equal groups: how many in all?
  // tiers: the total grows (2 to 10 groups of 2 to 10)
  D.multdiv_groups = {
    label: 'Equal groups: how many in all?', grades: ['G1', 'G2', 'G3'],
    defaults: { G1: 1, G2: 2, G3: 3 },
    tiers: function () {
      return [{ lo: 4, hi: 10, ks: [2, 5], simple: 1 }, { lo: 11, hi: 20, ks: [2, 5, 10], simple: 1 }, { lo: 21, hi: 36, ks: [3, 4, 5, 6], simple: 1 },
        { lo: 37, hi: 60, ks: [5, 6, 7, 8, 9, 10], simple: 1 }, { lo: 61, hi: 100, ks: [7, 8, 9, 10], simple: 1 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var k = pick(r, t.ks), n = ri(r, 2, 10), tot = n * k;
        if (tot < t.lo || tot > t.hi || n === k) continue;
        return { n: n, k: k, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('multdiv_groups');
    },
    build: function (v, P) {
      var tot = v.n * v.k, r = mulberry(v.ctx || 1), box = v.k > 6;
      var where = box ? 'box' : 'plate';
      var steps = [
        { text: 'Count the groups.', change: v.n + ' groups', say: 'Point to each ' + where + '. How many ' + (box ? 'boxes' : 'plates') + '?' },
        { text: 'Count in one group.', change: v.k + ' in each group', say: 'Every group has the same number.' },
        { text: 'Count in ' + v.k + 's.', change: countList(v.k, v.n), say: 'Count in ' + v.k + 's with me. One number for each group.' },
        { text: 'Write the multiplication.', change: v.n + ' × ' + v.k + ' = ' + tot, say: v.n + ' groups of ' + v.k + ' is ' + tot + '.' }];
      return {
        prompt: 'How many counters in all?', frame: v.n + ' groups of ' + v.k + ' = []', picture: groupsPic(v.n, v.k), ans: [String(tot)],
        story: storyOn(P, r, '{name} puts counters ' + (box ? 'in boxes.' : 'on plates.')), steps: steps,
        mistake: (v.n + v.k) + ' = added the numbers, not groups of ' + v.k + '.', meta: { n: v.n, k: v.k, total: tot }
      };
    }
  };

  // ---- 2. arrays: write the multiplication for the rows
  D.multdiv_array = {
    label: 'Arrays: write the multiplication', grades: ['G2', 'G3'],
    defaults: { G2: 1, G3: 2 },
    tiers: function () {
      return [{ lo: 4, hi: 12, simple: 1 }, { lo: 13, hi: 24, simple: 1 }, { lo: 25, hi: 40, simple: 1 }, { lo: 41, hi: 72, simple: 1 }, { lo: 73, hi: 144, simple: 1 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var rows = ri(r, 2, 12), cols = ri(r, 2, 12), tot = rows * cols;
        if (tot < t.lo || tot > t.hi || rows === cols || rows > 10) continue;
        return { rows: rows, cols: cols };
      }
      throw new Error('multdiv_array');
    },
    build: function (v) {
      var tot = v.rows * v.cols;
      var steps = [
        { text: 'Count the rows.', change: v.rows + ' rows', say: 'A row goes across. How many rows?' },
        { text: 'Count in one row.', change: v.cols + ' in each row', say: 'Every row has the same number.' },
        { text: 'Count in ' + v.cols + 's, one row at a time.', change: countList(v.cols, v.rows), say: v.rows + ' rows of ' + v.cols + '.' },
        { text: 'Write the multiplication.', change: v.rows + ' × ' + v.cols + ' = ' + tot, say: v.rows + ' times ' + v.cols + ' is ' + tot + '.' }];
      return {
        prompt: 'Write the multiplication for the rows.', frame: '[] × [] = []', picture: arrayPic(v.rows, v.cols), ans: [String(v.rows), String(v.cols), String(tot)], join: ', ',
        steps: steps, mistake: (v.rows + v.cols) + ' = added the rows and the columns.', meta: { rows: v.rows, cols: v.cols, total: tot }
      };
    }
  };

  // ---- 3. share into equal groups (kind share) or put into groups of k (kind group)
  D.multdiv_share = {
    label: 'Share or group equally', grades: ['G1', 'G2', 'G3'],
    defaults: { G1: 1, G2: 2, G3: 3 },
    tiers: function () {
      return [{ lo: 4, hi: 10, simple: 1 }, { lo: 11, hi: 20, simple: 1 }, { lo: 21, hi: 30, simple: 1 }, { lo: 31, hi: 50, simple: 1 }, { lo: 51, hi: 72, simple: 1 }];
    },
    pick: function (r, t, P) {
      var kind = P.kind || 'share';
      for (var tries = 0; tries < 400; tries++) {
        var n = ri(r, 2, kind === 'share' ? 6 : 10), k = ri(r, 2, 10), tot = n * k;
        if (tot < t.lo || tot > t.hi || n === k) continue;
        return { n: n, k: k, kind: kind, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('multdiv_share');
    },
    build: function (v, P) {
      var tot = v.n * v.k, r = mulberry(v.ctx || 1), steps;
      if (v.kind === 'share') {
        steps = [
          { text: 'Count the plates.', change: v.n + ' plates', say: 'We share ' + tot + ' counters onto ' + v.n + ' plates.' },
          { text: 'Put 1 on each plate. Do it again.', change: 'one each, again and again', say: 'Give one to each plate, then one more each.' },
          { text: 'Stop when all are shared.', change: tot + ' ÷ ' + v.n, say: 'Each plate must have the same number.' },
          { text: 'Count one plate.', change: tot + ' ÷ ' + v.n + ' = ' + v.k, say: 'Each plate has ' + v.k + '.' }];
        return {
          prompt: 'Share ' + tot + ' counters onto ' + v.n + ' plates. How many on each plate?', frame: tot + ' ÷ ' + v.n + ' = []',
          picture: sharePic(tot, v.n), ans: [String(v.k)], story: storyOn(P, r, '{name} shares counters onto plates.'), steps: steps,
          mistake: (tot - v.n) + ' = took away ' + v.n + ' instead of sharing.', meta: { n: v.n, k: v.k, total: tot, kind: 'share' }
        };
      }
      steps = [
        { text: 'Make a group of ' + v.k + '.', change: 'ring ' + v.k, say: 'Ring ' + v.k + ' counters.' },
        { text: 'Make more groups of ' + v.k + '.', change: countList(v.k, Math.min(v.n, 3)) + ' ...', say: 'Count in ' + v.k + 's as you ring.' },
        { text: 'Stop when none are left.', change: tot + ' ÷ ' + v.k, say: 'No counters are left over.' },
        { text: 'Count the groups.', change: tot + ' ÷ ' + v.k + ' = ' + v.n, say: 'There are ' + v.n + ' groups of ' + v.k + '.' }];
      return {
        prompt: 'Put ' + tot + ' counters in groups of ' + v.k + '. How many groups?', frame: tot + ' ÷ ' + v.k + ' = []',
        picture: loosePic(tot), ans: [String(v.n)], story: storyOn(P, r, '{name} puts counters in groups.'), steps: steps,
        mistake: v.k + ' = wrote the group size, not the number of groups.', meta: { n: v.n, k: v.k, total: tot, kind: 'group' }
      };
    }
  };

  // ---- 4. double and halve (params.op 'double' | 'half')
  function dclass(n) { return n <= 5 ? 0 : n <= 10 ? 1 : n <= 19 ? 2 : n % 10 === 0 ? 3 : 4; }
  D.multdiv_double = {
    label: 'Double and halve', grades: ['K', 'G1', 'G2', 'G3', 'G5'],
    defaults: { K: 1, G1: 2, G2: 3, G3: 3, G5: 3 },  // G3 and G5: prereq doubles (Double 16 =)
    tiers: function () {
      return [{ c: 0, lo: 2, hi: 5, pic: true, simple: 1 }, { c: 1, lo: 6, hi: 10, pic: true, simple: 1 }, { c: 2, lo: 11, hi: 19, pic: true, simple: 1 },
        { c: 3, lo: 20, hi: 50, simple: 1 }, { c: 4, lo: 21, hi: 49, simple: 1 }];
    },
    pick: function (r, t, P) {
      var n = inRange(r, t.lo, t.hi, function (x) {
        if (dclass(x) !== t.c) return false;
        return t.c !== 4 || x % 10 <= 4; // no regrouping when doubling a 2-digit number
      });
      return { n: n, op: P.op || 'double', ctx: Math.floor(r() * 1e9) };
    },
    build: function (v, P) {
      var n = v.n, m = 2 * n, steps, pic = dclass(n) <= 2, r = mulberry(v.ctx || 1);
      if (v.op === 'half') {
        steps = [{ text: 'Share ' + m + ' into 2 equal groups.', change: m + ' ÷ 2', say: 'Half means 2 equal parts.' }];
        if (n >= 20) steps.push({ text: 'Halve the tens, then the ones.', change: Math.floor(m / 10) + ' tens → ' + (Math.floor(m / 10) / 2) + ' tens', say: 'Half of the tens, then half of the ones.' });
        else steps.push({ text: 'Find the double that makes ' + m + '.', change: '? + ? = ' + m, say: 'Which number added to itself makes ' + m + '?' });
        steps.push({ text: 'Each half is the same.', change: 'half of ' + m + ' = ' + n, say: 'Half of ' + m + ' is ' + n + '.' });
        return {
          prompt: 'Find half of ' + m + '.', frame: 'Half of ' + m + ' = []', picture: pic ? loosePic(m) : '', ans: [String(n)],
          story: !pic ? '' : storyOn(P, r, '{name} shares ' + m + ' counters with a friend.'), steps: steps,
          mistake: (m === 4 ? '3 = took away 1, not half.' : (m - 2) + ' = took away 2, not half.'), meta: { n: n, op: 'half', pic: pic }
        };
      }
      steps = [{ text: 'Double means the same number again.', change: n + ' + ' + n, say: 'Double ' + n + ' is ' + n + ' and ' + n + ' more.' }];
      if (n >= 20) steps.push({ text: 'Double the tens, then the ones.', change: Math.floor(n / 10) + ' tens → ' + 2 * Math.floor(n / 10) + ' tens', say: 'Double the tens. Then double the ones.' });
      else steps.push({ text: 'Count on ' + n + ' from ' + n + '.', change: n + ', then ' + n + ' more', say: 'Start at ' + n + '. Count on ' + n + '.' });
      steps.push({ text: 'Write the double.', change: 'double ' + n + ' = ' + m, say: 'Double ' + n + ' is ' + m + '.' });
      return {
        prompt: 'Double ' + n + '.', frame: 'Double ' + n + ' = []', picture: pic ? doublePic(n) : '', ans: [String(m)],
        story: !pic ? '' : storyOn(P, r, '{name} has ' + n + ' red counters and ' + n + ' yellow counters.'), steps: steps,
        mistake: (n === 2 ? '3 = added 1, not 2.' : (n + 2) + ' = added 2, not ' + n + '.'), meta: { n: n, op: 'double', pic: pic }
      };
    }
  };

  // ---- 5. times-table facts (params.table 2..12, params.op '×' | '÷')
  function aClass(a) { return a <= 5 ? 0 : a <= 10 ? 1 : 2; }
  D.multdiv_fact = {
    label: 'Times-table facts', grades: ['G2', 'G3', 'G4', 'G5'],
    defaults: { G2: 1, G3: 2, G4: 2, G5: 2 },  // G5: prereq facts
    tiers: function () {
      return [{ lo: 2, hi: 5, pic: true, simple: 1 }, { lo: 2, hi: 5, simple: 1 }, { lo: 6, hi: 10, simple: 1 }, { lo: 11, hi: 12, simple: 1 }];
    },
    pick: function (r, t, P) {
      var tb = P.table || 3;
      return { a: inRange(r, t.lo, t.hi, function (a) { return a !== tb; }), t: tb, op: P.op || '×', pic: !!t.pic };
    },
    build: function (v) {
      var p = v.a * v.t, steps, mul = v.op === '×';
      var near = v.a > 10 ? '10 × ' + v.t + ' = ' + 10 * v.t : v.a >= 6 ? '5 × ' + v.t + ' = ' + 5 * v.t : '';
      if (mul) {
        steps = [{ text: v.a + ' × ' + v.t + ' means ' + v.a + ' groups of ' + v.t + '.', change: v.a + ' groups of ' + v.t, say: 'Read it as ' + v.a + ' groups of ' + v.t + '.' }];
        if (near) steps.push({ text: 'Start from a fact you know.', change: near, say: 'Use a fact you know, then count on in ' + v.t + 's.' });
        else steps.push({ text: 'Count in ' + v.t + 's.', change: countList(v.t, v.a), say: 'Count in ' + v.t + 's with me.' });
        steps.push({ text: 'Write the answer.', change: v.a + ' × ' + v.t + ' = ' + p, say: v.a + ' times ' + v.t + ' is ' + p + '.' });
        return {
          prompt: 'Find ' + v.a + ' × ' + v.t + '.', frame: v.a + ' × ' + v.t + ' = []', picture: v.pic ? arrayPic(v.a, v.t, C.dot) : '', ans: [String(p)], steps: steps,
          mistake: (v.a + v.t) + ' = added, not multiplied.', meta: { a: v.a, t: v.t, op: '×' }
        };
      }
      steps = [
        { text: p + ' ÷ ' + v.t + ': how many groups of ' + v.t + '?', change: '? × ' + v.t + ' = ' + p, say: 'Division is the inverse of multiplication.' },
        { text: 'Count in ' + v.t + 's to ' + p + '.', change: v.a > 6 ? '..., ' + countList(v.t, v.a).split(', ').slice(-2).join(', ') : countList(v.t, v.a), say: 'Count in ' + v.t + 's. Keep track with your fingers.' },
        { text: 'Write the answer.', change: p + ' ÷ ' + v.t + ' = ' + v.a, say: p + ' divided by ' + v.t + ' is ' + v.a + '.' }];
      return {
        prompt: 'Find ' + p + ' ÷ ' + v.t + '.', frame: p + ' ÷ ' + v.t + ' = []', picture: v.pic ? arrayPic(v.a, v.t, C.dot) : '', ans: [String(v.a)], steps: steps,
        mistake: (p - v.t) + ' = subtracted, not divided.', meta: { a: v.a, t: v.t, op: '÷' }
      };
    }
  };

  // ---- 6. missing number in a fact (params.table)
  D.multdiv_missing = {
    label: 'Missing number in a × or ÷ fact', grades: ['G2', 'G3', 'G4'],
    defaults: { G2: 1, G3: 2, G4: 3 },
    tiers: function () {
      return [{ lo: 2, hi: 5, form: 'mul', simple: 1 }, { lo: 2, hi: 5, form: 'div' }, { lo: 6, hi: 10, form: 'mul', simple: 1 }, { lo: 6, hi: 10, form: 'div' }, { lo: 11, hi: 12, form: 'div' }];
    },
    pick: function (r, t, P) {
      var tb = P.table || 4, a = inRange(r, t.lo, t.hi, function (x) { return x !== tb; });
      var form = t.form === 'mul' ? 'mul' : pick(r, ['divisor', 'dividend']);
      return { a: a, t: tb, form: form };
    },
    build: function (v) {
      var p = v.a * v.t, frame, ans, steps;
      if (v.form === 'mul') {
        frame = '[] × ' + v.t + ' = ' + p; ans = v.a;
        steps = [{ text: 'How many groups of ' + v.t + ' make ' + p + '?', change: '? × ' + v.t + ' = ' + p, say: 'Count in ' + v.t + 's until you reach ' + p + '.' },
          { text: 'Use the inverse.', change: p + ' ÷ ' + v.t, say: 'Divide to find the missing factor.' },
          { text: 'Write the missing number.', change: v.a + ' × ' + v.t + ' = ' + p, say: v.a + ' groups of ' + v.t + ' is ' + p + '.' }];
      } else if (v.form === 'divisor') {
        frame = p + ' ÷ [] = ' + v.a; ans = v.t;
        steps = [{ text: p + ' shared into how many groups gives ' + v.a + '?', change: p + ' ÷ ? = ' + v.a, say: 'Think of the fact family.' },
          { text: 'Use the inverse.', change: v.a + ' × ? = ' + p, say: v.a + ' times what is ' + p + '?' },
          { text: 'Write the missing number.', change: p + ' ÷ ' + v.t + ' = ' + v.a, say: p + ' divided by ' + v.t + ' is ' + v.a + '.' }];
      } else {
        frame = '[] ÷ ' + v.t + ' = ' + v.a; ans = p;
        steps = [{ text: 'Something shared by ' + v.t + ' gives ' + v.a + '.', change: '? ÷ ' + v.t + ' = ' + v.a, say: 'What number did we start with?' },
          { text: 'Use the inverse: multiply.', change: v.a + ' × ' + v.t, say: 'Multiply to undo the division.' },
          { text: 'Write the missing number.', change: p + ' ÷ ' + v.t + ' = ' + v.a, say: v.a + ' times ' + v.t + ' is ' + p + '.' }];
      }
      return {
        prompt: 'Find the missing number.', frame: frame, picture: '', ans: [String(ans)], steps: steps,
        mistake: v.form === 'dividend' ? (v.a + v.t) + ' = added, not multiplied.' : (p - (v.form === 'mul' ? v.t : v.a)) + ' = subtracted, not divided.',
        meta: { a: v.a, t: v.t, form: v.form }
      };
    }
  };

  // ---- 7. <, > or = with × and ÷
  D.multdiv_compare = {
    label: 'Compare × and ÷ with <, > or =', grades: ['G2', 'G3'],
    defaults: { G2: 1, G3: 2 },
    tiers: function () { return [{ kind: 'swap', simple: 1 }, { kind: 'shared', simple: 1 }, { kind: 'whole' }, { kind: 'calc' }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var L, R;
        if (t.kind === 'swap') { var a = ri(r, 2, 10), b = ri(r, 2, 10); if (a === b) continue; L = [a, '×', b]; R = [b, '×', a];
          if (r() < 0.4) { R[2] = a + (a === 2 || a < 10 && r() < 0.5 ? 1 : -1); if (R[2] === b) continue; }  // not always "=": 4 × 5 and 5 × 3
        }
        else if (t.kind === 'shared') {
          var f = ri(r, 2, 10), x = ri(r, 2, 10), y = ri(r, 2, 10); if (x === y || x === f || y === f) continue;
          L = r() < 0.5 ? [x, '×', f] : [f, '×', x]; R = r() < 0.5 ? [y, '×', f] : [f, '×', y];
          if (L[0] === R[2] && L[2] === R[0]) continue;
          if (L[2] === R[0] && Math.abs(L[0] - R[2]) === 1) continue; // that is the level below (4 × 5 and 5 × 3)
        } else if (t.kind === 'whole') {
          var ds = shuffle(r, [2, 3, 4, 5, 6, 10]).slice(0, 2), lcm = ds[0] * ds[1] / gcd(ds[0], ds[1]), w = lcm * ri(r, 1, Math.max(1, Math.floor(60 / lcm)));
          if (w / ds[0] === ds[1] || w > 60 || w < 6) continue;
          L = [w, '÷', ds[0]]; R = [w, '÷', ds[1]];
        } else {
          var p = ri(r, 2, 10), q = ri(r, 2, 10), m = ri(r, 2, 10), n = ri(r, 2, 10);
          if (p * q === m * n && r() < 0.6) continue; // mostly < or >
          if (p === m || p === n || q === m || q === n) continue;
          L = [p, '×', q]; R = [m, '×', n];
        }
        return { L: L, R: R };
      }
      throw new Error('multdiv_compare');
    },
    build: function (v) {
      var lv = val(v.L), rv = val(v.R), sym = lv > rv ? '>' : lv < rv ? '<' : '=';
      var ls = v.L.join(' '), rs = v.R.join(' '), steps;
      if (v.L[1] === '×' && v.L[0] === v.R[2] && v.L[2] === v.R[0]) {
        steps = [{ text: 'Look at the numbers.', change: 'the same numbers, swapped', say: 'The factors are the same, in a new order.' },
          { text: 'Swapping the factors does not change the answer.', change: lv + ' and ' + rv, say: 'An array turned around has the same number.' }];
      } else if (v.L[1] === '÷') {
        steps = [{ text: 'The same whole: ' + v.L[0] + '.', change: 'share into ' + v.L[2] + ' or ' + v.R[2], say: 'More groups means fewer in each group.' },
          { text: 'Work out each side.', change: lv + ' and ' + rv, say: ls + ' is ' + lv + '. ' + rs + ' is ' + rv + '.' }];
      } else {
        steps = [{ text: 'Work out the left side.', change: ls + ' = ' + lv, say: ls + ' is ' + lv + '.' },
          { text: 'Work out the right side.', change: rs + ' = ' + rv, say: rs + ' is ' + rv + '.' }];
      }
      steps.push({ text: 'Write the sign.', change: ls + ' ' + sym + ' ' + rs, say: lv + (sym === '>' ? ' is greater than ' : sym === '<' ? ' is less than ' : ' is equal to ') + rv + '.' });
      return {
        prompt: 'Write <, > or =.', frame: ls + ' [] ' + rs, picture: '', ans: [sym], steps: steps,
        mistake: (sym === '=' ? '>' : sym === '>' ? '<' : '>') + ' = compared the numbers, not the answers.', meta: { L: v.L, R: v.R }
      };
    }
  };
  function gcd(a, b) { return b ? gcd(b, a % b) : a; }
  function val(e) { return e[1] === '×' ? e[0] * e[2] : e[0] / e[2]; }

  // ---- 8. × and ÷ with multiples of 10, 100, 1,000, in 2 steps (params.op)
  D.multdiv_tens = {
    label: '× and ÷ with multiples of 10, 100, 1,000', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 2, G5: 3 },
    defaultTier: function (P) { return { G3: 1, G4: 2, G5: 3 }[P.grade]; },
    tiers: function () {
      return [{ D: 1, z: 1, simple: 1 }, { D: 1, z: 2, simple: 1 }, { D: 1, z: 3, simple: 1 }, { D: 2, z: 1, simple: 1 }, { D: 2, z: 2, simple: 1 }];
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 400; tries++) {
        var a = t.D === 1 ? ri(r, 2, 9) : ri(r, 11, 25), b = ri(r, 2, 9);
        if (a % 10 === 0 || a === b) continue;
        return { a: a, b: b, z: t.z, op: P.op || '×' };
      }
      throw new Error('multdiv_tens');
    },
    build: function (v) {
      var f = Math.pow(10, v.z), B = v.b * f, prod = v.a * B, hop = v.z + (v.z > 1 ? ' places' : ' place');
      if (v.op === '÷') {
        var steps = [
          { text: 'Split ' + fmt(B) + ' into ' + v.b + ' × ' + fmt(f) + '.', change: '÷ ' + fmt(f) + ', then ÷ ' + v.b, say: 'Divide by ' + fmt(f) + ' first. Then divide by ' + v.b + '.' },
          { text: '÷ ' + fmt(f) + ': the digits move ' + hop + ' right.', change: fmt(prod) + ' ÷ ' + fmt(f) + ' = ' + fmt(prod / f), say: 'Each digit moves ' + hop + ' to the right.' },
          { text: 'Now divide by ' + v.b + '.', change: fmt(prod / f) + ' ÷ ' + v.b + ' = ' + v.a, say: 'Use a times-table fact.' }];
        return {
          prompt: 'Find ' + fmt(prod) + ' ÷ ' + fmt(B) + '.', frame: fmt(prod) + ' ÷ ' + fmt(B) + ' = []', picture: '', ans: [fmt(v.a)], steps: steps,
          mistake: fmt(prod / v.b) + ' = divided by ' + v.b + ' only.', meta: { a: v.a, b: v.b, z: v.z, op: '÷' }
        };
      }
      var s2 = [
        { text: 'Split ' + fmt(B) + ' into ' + v.b + ' × ' + fmt(f) + '.', change: '× ' + v.b + ', then × ' + fmt(f), say: 'Multiply by ' + v.b + ' first. Then multiply by ' + fmt(f) + '.' },
        { text: 'Multiply by ' + v.b + '.', change: v.a + ' × ' + v.b + ' = ' + v.a * v.b, say: 'Use a fact you know.' },
        { text: '× ' + fmt(f) + ': the digits move ' + hop + ' left.', change: fmt(v.a * v.b) + ' × ' + fmt(f) + ' = ' + fmt(prod), say: 'Each digit moves ' + hop + ' to the left. Zeros hold the places.' }];
      return {
        prompt: 'Find ' + v.a + ' × ' + fmt(B) + '.', frame: v.a + ' × ' + fmt(B) + ' = []', picture: '', ans: [fmt(prod)], steps: s2,
        mistake: fmt(v.a * v.b) + ' = forgot to multiply by ' + fmt(f) + '.', meta: { a: v.a, b: v.b, z: v.z, op: '×' }
      };
    }
  };

  // ---- 9. column multiplication
  function carries(a, m) { // does a × m (1 digit) regroup?
    var s = String(a); for (var i = 0; i < s.length; i++) if (Number(s[i]) * m >= 10) return true; return false;
  }
  D.multdiv_column = {
    label: 'Column multiplication', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 3, G5: 5 },
    tiers: function () {
      return [{ A: 2, B: 1, carry: false, simple: 1 }, { A: 2, B: 1, carry: true, simple: 1 }, { A: 3, B: 1, carry: true, simple: 1 }, { A: 4, B: 1, carry: true, simple: 1 },
        { A: 2, B: 2, simple: 1 }, { A: 3, B: 2, simple: 1 }, { A: 4, B: 2, simple: 1 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 600; tries++) {
        var a = randD(r, t.A), b = t.B === 1 ? ri(r, 2, 9) : ri(r, 12, 59);
        if (String(a).indexOf('0') >= 0 && r() < 0.7) continue;
        if (t.B === 1 && carries(a, b) !== t.carry) continue;
        if (t.B === 2 && b % 10 === 0) continue;
        return { a: a, b: b };
      }
      throw new Error('multdiv_column');
    },
    build: function (v) {
      var p = v.a * v.b, width = nd(p), steps = [];
      if (v.b < 10) {
        var s = String(v.a), carry = 0;
        for (var k = 0; k < s.length && steps.length < 4; k++) {
          var d = digitAt(v.a, k), x = d * v.b + carry, last = k === s.length - 1;
          steps.push({
            text: K.PLACE[k][0].toUpperCase() + K.PLACE[k].slice(1) + ': ' + d + ' × ' + v.b + (carry ? ' + ' + carry : '') + ' = ' + x + '.',
            change: last ? fmt(x) + ' ' + K.PLACE[k] : (x >= 10 ? 'write ' + (x % 10) + ', carry ' + Math.floor(x / 10) : 'write ' + x),
            say: x >= 10 && !last ? 'Exchange ' + Math.floor(x / 10) + ' into the next place.' : 'Write it in the ' + K.PLACE[k] + ' place.'
          });
          carry = Math.floor(x / 10);
        }
        if (s.length > 4) steps = steps.slice(0, 4);
      } else {
        var o = v.b % 10, tn = v.b - o;
        steps.push({ text: 'Multiply by the ones: ' + fmt(v.a) + ' × ' + o + '.', change: fmt(v.a * o), say: 'First multiply by the ones digit.' });
        steps.push({ text: 'Multiply by the tens: ' + fmt(v.a) + ' × ' + tn + '.', change: fmt(v.a * tn), say: 'Put a 0 in the ones first. Then multiply by ' + tn / 10 + '.' });
        steps.push({ text: 'Add the two rows.', change: fmt(v.a * o) + ' + ' + fmt(v.a * tn), say: 'Line up the places and add.' });
      }
      steps.push({ text: 'Read the answer.', change: fmt(v.a) + ' × ' + v.b + ' = ' + fmt(p), say: fmt(v.a) + ' times ' + v.b + ' is ' + fmt(p) + '.' });
      return {
        prompt: 'Find ' + fmt(v.a) + ' × ' + v.b + '.', frame: fmt(v.a) + ' × ' + v.b + ' = []', picture: columnPic(v.a, v.b, width), ans: [fmt(p)], steps: steps,
        mistake: v.b < 10 ? (noCarry(v.a, v.b) !== p ? fmt(noCarry(v.a, v.b)) + ' = forgot to add the carried digits.' : fmt(v.a + v.b) + ' = added, not multiplied.') : fmt(v.a * (v.b % 10) + v.a * Math.floor(v.b / 10)) + ' = forgot the 0 in the tens row.',
        meta: { a: v.a, b: v.b, keyPicture: columnPic(v.a, v.b, width, true) }
      };
    }
  };
  function noCarry(a, b) { var s = String(a), out = ''; for (var i = 0; i < s.length; i++) out += String(i ? (Number(s[i]) * b) % 10 : Number(s[i]) * b); return Number(out); }

  // ---- 10. area model
  // params.op '÷' (Find 96 ÷ 4. Use the area model.): the side and the area of each part are given (80 and 16); the parts of
  // the top side are left to find (20 and 4). The parts are the hundreds, tens and ones of the answer.
  var AD_TIERS = [{ op: '÷', A: 2, B: 1, simple: 1 }, { op: '÷', A: 3, B: 1, simple: 1 }, { op: '÷', A: 3, B: 2, simple: 1 }, { op: '÷', A: 4, B: 2, simple: 1 }];
  function adParts(q) { var s = String(q), out = []; for (var i = 0; i < s.length; i++) if (s[i] !== '0') out.push(Number(s[i]) * Math.pow(10, s.length - 1 - i)); return out; }
  function adPick(r, t) {
    for (var tries = 0; tries < 800; tries++) {
      var d = t.B === 1 ? ri(r, 2, 9) : ri(r, 12, 48), lo = Math.pow(10, t.A - 1), hi = 10 * lo - 1, q = ri(r, Math.ceil(lo / d), Math.floor(hi / d));
      if (q < 11 || d % 10 === 0 || q === d || adParts(q).length < 2) continue;
      return { n: q * d, d: d };
    }
    throw new Error('multdiv_area ÷');
  }
  function adPic(d, parts, key) {
    var cw = 150, rh = 76, hw = 96, fs = 32, x0 = 4, y0 = 4, body = '';
    parts.forEach(function (u, i) {
      var x = x0 + hw + i * cw;
      body += '<rect x="' + x + '" y="' + y0 + '" width="' + cw + '" height="' + rh + '" fill="' + (u >= 10 ? C.tens : C.ones) + '" stroke="#555" stroke-width="2.4"/>' +
        (key ? T(x + cw / 2, y0 + rh / 2 + fs * .36, fmt(u), fs, 'fill="#d62828" data-top="' + i + '"') : '') +
        '<rect x="' + x + '" y="' + (y0 + rh) + '" width="' + cw + '" height="' + rh * 1.3 + '" fill="#fff" stroke="#555" stroke-width="2.4"/>' + T(x + cw / 2, y0 + rh * 1.65 + fs * .36, fmt(u * d), fs, 'data-area="' + i + '"');
    });
    body += '<rect x="' + x0 + '" y="' + (y0 + rh) + '" width="' + hw + '" height="' + rh * 1.3 + '" fill="' + C.ones + '" stroke="#555" stroke-width="2.4"/>' + T(x0 + hw / 2, y0 + rh * 1.65 + fs * .36, String(d), fs, 'data-h="r"');
    return svgWrap(8 + hw + parts.length * cw, 8 + rh * 2.3, body, 'area model');
  }
  function adBuild(v) {
    var q = v.n / v.d, us = adParts(q), as = us.map(function (u) { return u * v.d; }), e = fmt(v.n) + ' ÷ ' + v.d;
    return {
      prompt: 'Find ' + e + '. Use the area model.', frame: e + ' = []', picture: adPic(v.d, us), ans: [fmt(q)],
      steps: [{ text: 'The areas make ' + fmt(v.n) + '.', change: as.map(fmt).join(' + ') + ' = ' + fmt(v.n), say: 'The side is ' + v.d + '. Find the top.' },
        { text: 'Divide each area by ' + v.d + '.', change: as.map(function (x, i) { return fmt(x) + ' ÷ ' + v.d + ' = ' + fmt(us[i]); }).join(', '), say: 'Write each answer on top.' },
        { text: 'Add the parts on top.', change: us.map(fmt).join(' + ') + ' = ' + fmt(q), say: fmt(v.n) + ' divided by ' + v.d + ' is ' + fmt(q) + '.' }],
      mistake: fmt(us[0]) + ' = divided only the first part.', meta: { n: v.n, d: v.d, max: v.n, keyPicture: adPic(v.d, us, true) }
    };
  }
  D.multdiv_area = {
    label: 'Area model: multiply or divide', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 2, G5: 2 },
    tiers: function (P) {
      if (P && P.op === '÷') return AD_TIERS;
      return [{ a: [11, 19], b: [2, 9], simple: 1 }, { a: [21, 99], b: [2, 9], simple: 1 }, { a: [11, 99], b: [11, 99], small: true, simple: 1 }, { a: [11, 99], b: [11, 99], small: false, simple: 1 }];
    },
    pick: function (r, t) {
      if (t.op === '÷') return adPick(r, t);
      for (var tries = 0; tries < 600; tries++) {
        var a = ri(r, t.a[0], t.a[1]), b = ri(r, t.b[0], t.b[1]);
        if (a % 10 === 0 || b % 10 === 0) continue;
        if (b >= 10) {
          var sm = a % 10 <= 3 && b % 10 <= 3;
          if (sm !== t.small) continue;
        }
        return { a: a, b: b };
      }
      throw new Error('multdiv_area');
    },
    build: function (v) {
      if (v.n) return adBuild(v);
      var ta = v.a - v.a % 10, oa = v.a % 10, cols = [ta, oa], rows = v.b >= 10 ? [v.b - v.b % 10, v.b % 10] : [v.b];
      var parts = [], steps = [{ text: 'Split ' + v.a + ' into ' + ta + ' + ' + oa + '.', change: ta + ' and ' + oa, say: 'Break apart into tens and ones.' }];
      rows.forEach(function (u) { cols.forEach(function (c) { parts.push(u * c); }); });
      if (rows.length === 1) {
        steps.push({ text: 'Multiply each part by ' + v.b + '.', change: ta + ' × ' + v.b + ' = ' + ta * v.b + ', ' + oa + ' × ' + v.b + ' = ' + oa * v.b, say: 'Fill each box: tens first.' });
      } else {
        steps.push({ text: 'Multiply the tens row.', change: fmt(rows[0] * ta) + ' and ' + fmt(rows[0] * oa), say: rows[0] + ' times each part.' });
        steps.push({ text: 'Multiply the ones row.', change: fmt(rows[1] * ta) + ' and ' + fmt(rows[1] * oa), say: rows[1] + ' times each part.' });
      }
      steps.push({ text: 'Add all the parts.', change: parts.map(fmt).join(' + ') + ' = ' + fmt(v.a * v.b), say: 'Add the boxes to find the total.' });
      return {
        prompt: 'Find ' + v.a + ' × ' + v.b + '. Use the area model.', frame: v.a + ' × ' + v.b + ' = []', picture: areaPic(cols, rows), ans: [fmt(v.a * v.b)], steps: steps,
        mistake: rows.length === 1 ? fmt(ta * v.b) + ' = forgot the ones part.' : fmt(ta * rows[0] + oa * rows[1]) + ' = multiplied only tens by tens and ones by ones.', meta: { a: v.a, b: v.b, keyPicture: areaPic(cols, rows, true) }
      };
    }
  };

  // ---- 11. short and long division, no remainder
  function exchanges(dividend, d) { // short division: any remainder carried between places?
    var s = String(dividend), rem = 0, any = false;
    for (var i = 0; i < s.length; i++) { var x = rem * 10 + Number(s[i]); rem = x % d; if (rem && i < s.length - 1) any = true; if (i === 0 && x < d) any = true; }
    return any;
  }
  // a real wrong answer: a 0 left out of the answer; each digit divided alone (the exchanged ones forgotten); one group too many
  function divMistake(n, d) {
    var q = n / d, z = Number(String(q).replace(/0/g, '')), alone = 0;
    if (/0\d/.test(String(q)) || (d < 10 && q % 10 === 0)) return fmt(z) + ' = left out the 0.';
    if (d < 10) {
      String(n).split('').forEach(function (c) { alone = alone * 10 + Math.floor(Number(c) / d); });
      if (alone && alone !== q) return fmt(alone) + ' = forgot the exchanged numbers.';
      return fmt(q + 1) + ' = one group too many: ' + fmt(q + 1) + ' × ' + d + ' = ' + fmt((q + 1) * d) + '.';
    }
    return fmt(q + 1) + ' = one group too many: ' + fmt(q + 1) + ' × ' + d + ' = ' + fmt((q + 1) * d) + '.';
  }
  D.multdiv_divide = {
    label: 'Short and long division', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 3, G5: 5 },
    tiers: function () {
      return [{ A: 2, B: 1, ex: false, simple: 1 }, { A: 2, B: 1, ex: true, simple: 1 }, { A: 3, B: 1, ex: true, simple: 1 }, { A: 4, B: 1, ex: true, simple: 1 },
        { A: 5, B: 1, ex: true, simple: 1 }, { A: 3, B: 2, simple: 1 }, { A: 4, B: 2, simple: 1 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var d = t.B === 1 ? ri(r, 2, 9) : ri(r, 12, 48), lo = Math.pow(10, t.A - 1), hi = Math.pow(10, t.A) - 1;
        var q = ri(r, Math.ceil(lo / d), Math.floor(hi / d)), n = q * d;
        if (n < lo || n > hi || q < 2 || q === d) continue;
        if (t.B === 1 && exchanges(n, d) !== t.ex) continue;
        if (t.B === 2 && d % 10 === 0) continue;
        return { n: n, d: d };
      }
      throw new Error('multdiv_divide');
    },
    build: function (v) {
      var q = v.n / v.d, s = String(v.n), steps = [], rem = 0, started = false;
      if (v.d < 10) {
        for (var i = 0; i < s.length; i++) {
          var x = rem * 10 + Number(s[i]), qd = Math.floor(x / v.d); rem = x % v.d;
          if (!started && qd === 0 && i < s.length - 1) { steps.push({ text: x + ' ÷ ' + v.d + ' = 0 r ' + rem + '. Exchange.', change: 'carry ' + rem, say: x + ' is less than ' + v.d + '. Move it to the next place.' }); continue; }
          started = true;
          if (steps.length < 4) steps.push({ text: x + ' ÷ ' + v.d + ' = ' + qd + (rem ? ' r ' + rem + '.' : '.'), change: 'write ' + qd + (rem ? ', carry ' + rem : ''), say: rem ? 'Exchange the ' + rem + ' into the next place.' : 'Write ' + qd + ' above.' });
        }
        if (steps.length > 4) steps = steps.slice(0, 4);
      } else {
        steps.push({ text: 'List some multiples of ' + v.d + '.', change: countList(v.d, 5), say: 'Multiples help us divide.' });
        steps.push({ text: 'Divide, multiply, subtract, bring down.', change: 'D, M, S, B', say: 'Repeat the 4 steps for each place.' });
        steps.push({ text: 'Check: multiply the answer by ' + v.d + '.', change: fmt(q) + ' × ' + v.d + ' = ' + fmt(v.n), say: 'The inverse checks our answer.' });
      }
      steps.push({ text: 'Read the answer.', change: fmt(v.n) + ' ÷ ' + v.d + ' = ' + fmt(q), say: fmt(v.n) + ' divided by ' + v.d + ' is ' + fmt(q) + '.' });
      return {
        prompt: 'Find ' + fmt(v.n) + ' ÷ ' + v.d + '.', frame: fmt(v.n) + ' ÷ ' + v.d + ' = []', picture: busPic(v.n, v.d), ans: [fmt(q)], steps: steps,
        mistake: divMistake(v.n, v.d), meta: { n: v.n, d: v.d, keyPicture: busPic(v.n, v.d, true) }
      };
    }
  };

  // ---- 12. division with a remainder
  D.multdiv_remainder = {
    label: 'Division with remainders', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 3, G5: 4 },
    tiers: function () {
      return [{ A: 2, B: 1, hi: 30, pic: true, simple: 1 }, { A: 2, B: 1, simple: 1 }, { A: 3, B: 1, simple: 1 }, { A: 4, B: 1, simple: 1 }, { A: 3, B: 2, simple: 1 }, { A: 4, B: 2, simple: 1 }];
    },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var d = t.B === 1 ? (t.pic ? ri(r, 2, 5) : ri(r, 3, 9)) : ri(r, 12, 36);
        var lo = Math.max(Math.pow(10, t.A - 1), t.pic ? 11 : 0), hi = t.hi || Math.pow(10, t.A) - 1, n = ri(r, lo, hi);
        var q = Math.floor(n / d), rm = n % d;
        if (!rm || q < 2 || q === d || q === rm) continue;
        if (t.A === 2 && !t.pic && q > 12) continue;
        return { n: n, d: d, pic: !!t.pic };
      }
      throw new Error('multdiv_remainder');
    },
    build: function (v) {
      var q = Math.floor(v.n / v.d), rm = v.n % v.d, steps;
      if (v.pic) {
        steps = [{ text: 'Ring groups of ' + v.d + '.', change: countList(v.d, Math.min(q, 3)) + ' ...', say: 'Count in ' + v.d + 's as you ring.' },
          { text: 'Count the groups.', change: q + ' groups', say: 'There are ' + q + ' full groups.' },
          { text: 'Count the counters left over.', change: rm + ' left over', say: rm + ' is less than ' + v.d + ', so it is the remainder.' }];
      } else {
        steps = [{ text: 'Divide each place, from the left.', change: fmt(v.n) + ' ÷ ' + v.d, say: 'Use short division, or long division for a 2-digit number.' },
          { text: 'Find the biggest multiple of ' + v.d + ' you can.', change: fmt(q) + ' × ' + v.d + ' = ' + fmt(q * v.d), say: 'How many whole groups?' },
          { text: 'Find what is left over.', change: fmt(v.n) + ' − ' + fmt(q * v.d) + ' = ' + rm, say: 'The remainder must be less than ' + v.d + '.' }];
      }
      steps.push({ text: 'Write the answer and the remainder.', change: fmt(q) + ' r ' + rm, say: fmt(v.n) + ' divided by ' + v.d + ' is ' + fmt(q) + ' remainder ' + rm + '.' });
      return {
        prompt: 'Find ' + fmt(v.n) + ' ÷ ' + v.d + '.', frame: fmt(v.n) + ' ÷ ' + v.d + ' = [] r []', picture: v.pic ? loosePic(v.n) : '', ans: [fmt(q), String(rm)], join: ' r ',
        steps: steps, mistake: fmt(q - 1) + ' r ' + (rm + v.d) + ' = the remainder is bigger than ' + v.d + '.', meta: { n: v.n, d: v.d, q: q, r: rm, pic: v.pic }
      };
    }
  };

  // ---- 13. all the factors of a number
  // G3 and G4: one joined box per factor (Tim, 4 Dec: the count of boxes is a helpful check there).
  // G5: factor pairs (Tim, 4 Dec), one row "[] × []" per pair. Every problem in a tier has the SAME
  // number of rows (the most pairs any number in the tier has), so the rows do not tell how many pairs
  // there are; rows not needed stay empty ("Some rows may be empty."). An empty row is a part made of a
  // space: the engine draws it as one blank digit space and the key leaves it blank (meta.emptyOk).
  var G5_PAIRS = [{ lo: 6, hi: 20, fmin: 3, fmax: 6, simple: 1 }, { lo: 21, hi: 50, fmin: 3, fmax: 8, simple: 1 },
    { lo: 51, hi: 100, fmin: 3, fmax: 8, simple: 1 }, { lo: 51, hi: 100, fmin: 9, fmax: 12, simple: 1 }];
  function pairsOf(n) { var out = []; for (var i = 1; i * i <= n; i++) if (n % i === 0) out.push([i, n / i]); return out; }
  G5_PAIRS.forEach(function (t) {
    t.rows = 0;
    for (var x = t.lo; x <= t.hi; x++) { var c = factorsOf(x).length; if (c >= t.fmin && c <= t.fmax) t.rows = Math.max(t.rows, pairsOf(x).length); }
  });
  D.multdiv_factors = {
    label: 'Find all the factors (G5: factor pairs)', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 1, G5: 2 },
    tiers: function (P) {
      if (P && P.grade === 'G5') return G5_PAIRS.map(function (t) { return Object.assign({}, t); });
      return [{ lo: 6, hi: 20, simple: 1 }, { lo: 21, hi: 50, simple: 1 }, { lo: 51, hi: 100, simple: 1 }];
    },
    pick: function (r, t) {
      var n = inRange(r, t.lo, t.hi, function (x) { var f = factorsOf(x).length; return f >= (t.fmin || 3) && f <= (t.fmax || 8); });
      return t.rows ? { n: n, rows: t.rows } : { n: n };
    },
    build: function (v, P) {
      if (P && P.grade === 'G5') return factorPairs(v);
      var f = factorsOf(v.n), pairs = [];
      for (var i = 0; i < f.length && f[i] * f[i] <= v.n; i++) pairs.push(f[i] + ' × ' + v.n / f[i]);
      var steps = [
        { text: 'Start with 1 × ' + v.n + '.', change: '1 × ' + v.n, say: '1 and the number itself are always factors.' },
        { text: 'Try 2, 3, 4 and so on.', change: pairs.join(', '), say: 'Does it divide with none left over?' },
        { text: 'Stop when the pairs meet.', change: f.length + ' factors', say: 'When the pairs turn around, we have them all.' },
        { text: 'List them from smallest to greatest.', change: f.join(', '), say: 'The factors of ' + v.n + ' are ' + f.join(', ') + '.' }];
      return {
        prompt: 'Find all the factors of ' + v.n + '.', frame: '', picture: '', ans: f.map(String), join: ', ', leak: 'joined', steps: steps,
        mistake: 'Missing a pair (for example ' + pairs[pairs.length - 1] + ').', meta: { n: v.n, count: f.length }
      };
    }
  };
  function factorPairs(v) {
    var pr = pairsOf(v.n), fc = factorsOf(v.n).length, rows = v.rows;
    if (!rows) G5_PAIRS.forEach(function (t) { if (!rows && v.n >= t.lo && v.n <= t.hi && fc >= t.fmin && fc <= t.fmax) rows = t.rows; });
    rows = Math.max(rows || 0, pr.length);
    var ans = [];
    for (var i = 0; i < rows; i++) ans.push(i < pr.length ? String(pr[i][0]) : ' ', i < pr.length ? String(pr[i][1]) : ' ');
    var text = pr.map(function (q) { return q[0] + ' × ' + q[1]; }), last = pr[pr.length - 1];
    var steps = [
      { text: 'Start with 1 × ' + v.n + '.', change: '1 × ' + v.n, say: '1 and the number itself are always a pair.' },
      { text: 'Try 2, 3, 4 and so on, in order.', change: text.slice(1, 3).join(', ') || 'no more yet', say: 'Does it divide with none left over? Then write the pair.' },
      { text: 'Stop when the pairs meet.', change: last[0] + ' × ' + last[1], say: 'When the next pair turns around, we have them all.' },
      { text: 'Leave the other rows empty.', change: text.join(', ') + (rows > pr.length ? '; ' + (rows - pr.length) + ' empty' : '') + ' ', say: 'The factor pairs of ' + v.n + ' are ' + text.join(', ') + '.' }];
    return {
      prompt: 'Find all the factor pairs of ' + v.n + '. Some rows may be empty.', frame: '', picture: '', ans: ans, join: ', ', leak: 'joined', steps: steps,
      mistake: 'Missing a pair (for example ' + text[text.length - 1] + '), or writing a pair twice.',
      meta: { n: v.n, rows: rows, format: 'pairs', join: '×', emptyOk: true, answerText: text.join(', ') }
    };
  }

  // ---- 14. order of operations (G5)
  D.multdiv_orderops = {
    label: 'Order of operations', grades: ['G5'],
    defaults: { G5: 1 },
    tiers: function () { return [{ kind: 'mix2', simple: 1 }, { kind: 'mix3', simple: 1 }, { kind: 'br2', simple: 1 }, { kind: 'br3', simple: 1 }, { kind: 'br4', simple: 1 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var a = ri(r, 2, 20), b = ri(r, 2, 9), c = ri(r, 2, 9), d = ri(r, 2, 9), e, s, steps;
        if (t.kind === 'mix2') {
          if (r() < 0.5) { e = a + ' + ' + b + ' × ' + c; s = [[b + ' × ' + c, b * c], [a + ' + ' + b * c, a + b * c]]; }
          else { if (a < b * c) a = b * c + ri(r, 1, 20); e = a + ' − ' + b + ' × ' + c; s = [[b + ' × ' + c, b * c], [a + ' − ' + b * c, a - b * c]]; }
        } else if (t.kind === 'mix3') {
          var p = b * c; e = a + ' + ' + p + ' ÷ ' + c + ' × ' + d; s = [[p + ' ÷ ' + c, b], [b + ' × ' + d, b * d], [a + ' + ' + b * d, a + b * d]];
        } else if (t.kind === 'br2') {
          if (r() < 0.5) { e = '(' + a + ' + ' + b + ') × ' + c; s = [[a + ' + ' + b, a + b], [(a + b) + ' × ' + c, (a + b) * c]]; }
          else { a = b + ri(r, 2, 9); e = '(' + a + ' − ' + b + ') × ' + c; s = [[a + ' − ' + b, a - b], [(a - b) + ' × ' + c, (a - b) * c]]; }
        } else if (t.kind === 'br4') { // three layers: { [ ( ) ] }, as in the G5 lesson ({50 − [4 × (2 + 3)]} ÷ 3)
          var u = ri(r, 1, 6), w = ri(r, 1, 6), k = ri(r, 2, 5), in2 = k * (u + w), q = ri(r, 2, 9), dv = ri(r, 2, 6);
          if (r() < 0.5) {
            var top = in2 + dv * q; if (top > 120) continue;
            e = '{' + top + ' − [' + k + ' × (' + u + ' + ' + w + ')]} ÷ ' + dv;
            s = [[u + ' + ' + w, u + w], [k + ' × ' + (u + w), in2], [top + ' − ' + in2, dv * q], [dv * q + ' ÷ ' + dv, q]];
          } else {
            var big = in2 * q, add = ri(r, 2, 9); if (big > 150) continue;
            e = '{' + big + ' ÷ [' + k + ' × (' + u + ' + ' + w + ')]} + ' + add;
            s = [[u + ' + ' + w, u + w], [k + ' × ' + (u + w), in2], [big + ' ÷ ' + in2, q], [q + ' + ' + add, q + add]];
          }
        } else {
          var x = ri(r, 2, 9), y = ri(r, 1, 9), m = ri(r, 2, 5), z = ri(r, 1, 9), in1 = x + y, mid = in1 * m;
          if (mid - z <= 0) continue;
          e = '[(' + x + ' + ' + y + ') × ' + m + '] − ' + z; s = [[x + ' + ' + y, in1], [in1 + ' × ' + m, mid], [mid + ' − ' + z, mid - z]];
        }
        var ans = s[s.length - 1][1];
        if (ans <= 0 || ans > 400) continue;
        return { e: e, s: s, kind: t.kind };
      }
      throw new Error('multdiv_orderops');
    },
    build: function (v) {
      var first = /\(/.test(v.e) ? 'Parentheses first, from the inside out.' : '× and ÷ first, from left to right.';
      var steps = [{ text: first, change: 'step 1: ' + v.s[0][0], say: /\(/.test(v.e) ? 'Work out the parentheses before anything else.' : 'Multiply and divide before you add or subtract.' }];
      v.s.forEach(function (st, i) {
        steps.push({ text: 'Step ' + (i + 1) + ': ' + st[0] + '.', change: st[0] + ' = ' + st[1], say: st[0] + ' is ' + st[1] + '.' });
      });
      var ans = v.s[v.s.length - 1][1];
      var naive = leftToRight(v.e);
      return {
        prompt: 'Find the value.', frame: v.e + ' = []', picture: '', ans: [fmt(ans)], steps: steps,
        mistake: ooMistake(v.e, ans, naive), meta: { e: v.e, kind: v.kind }
      };
    }
  };
  // the mistake with one pair of round brackets is the brackets left out: × first ((11 − 9) × 4 from left to right is right)
  function ooMistake(e, ans, naive) {
    var ok = function (x) { return x !== ans && x > 0 && Number.isInteger(x); }, m = / × (\d+)/.exec(e);
    if (/\(/.test(e) && !/\{/.test(e)) {
      var t = e.replace(/[\[\]()]/g, '').split(' ').map(function (x) { return /^\d+$/.test(x) ? Number(x) : x; });
      for (var i = 1; i < t.length; i += 2) if (t[i] === '×') { t.splice(i - 1, 3, t[i - 1] * t[i + 1]); i -= 2; }
      var x = leftToRight(t.join(' '));
      return ok(x) ? fmt(x) + ' = did × before the parentheses.' : 'Doing × ' + m[1] + ' before the parentheses.';
    }
    return ok(naive) ? fmt(naive) + ' = worked from left to right only.' : 'Working from left to right only.';
  }
  function leftToRight(e) {
    var t = e.replace(/[\[\]{}()]/g, '').split(' '), acc = Number(t[0]);
    for (var i = 1; i < t.length; i += 2) {
      var n = Number(t[i + 1]), o = t[i];
      acc = o === '+' ? acc + n : o === '−' ? acc - n : o === '×' ? acc * n : acc / n;
    }
    return Math.round(acc * 100) / 100;
  }

  // ---- 15. function machines (G4, G5)
  D.multdiv_machine = {
    label: 'Function machines', grades: ['G4', 'G5'],
    defaults: { G4: 1, G5: 1 },
    tiers: function () { return [{ steps: 1, back: false, simple: 1 }, { steps: 2, back: false, simple: 1 }, { steps: 1, back: true, simple: 1 }, { steps: 2, back: true, simple: 1 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var input = ri(r, 2, 12), rules = [], x = input;
        for (var i = 0; i < t.steps; i++) {
          var op = i === 0 ? pick(r, ['×', '+', '−', '×']) : pick(r, ['+', '−']), n;
          if (op === '×') n = ri(r, 2, 10); else n = ri(r, 2, 20);
          if (op === '−' && x - n <= 0) { op = '+'; }
          x = op === '×' ? x * n : op === '+' ? x + n : x - n;
          rules.push([op, n]);
        }
        if (t.steps === 2 && rules[0][0] !== '×') continue;
        if (x === input || x > 200) continue;
        if (rules.some(function (rl) { return rl[1] === (t.back ? input : x); })) continue;
        return { input: input, rules: rules, output: x, back: t.back };
      }
      throw new Error('multdiv_machine');
    },
    build: function (v) {
      var steps = [], chain = [v.input];
      v.rules.forEach(function (rl) { var x = chain[chain.length - 1]; chain.push(rl[0] === '×' ? x * rl[1] : rl[0] === '+' ? x + rl[1] : x - rl[1]); });
      if (!v.back) {
        v.rules.forEach(function (rl, i) {
          steps.push({ text: 'Do ' + rl[0] + ' ' + rl[1] + '.', change: chain[i] + ' ' + rl[0] + ' ' + rl[1] + ' = ' + chain[i + 1], say: 'Put ' + chain[i] + ' into the machine. Do ' + rl[0] + ' ' + rl[1] + '.' });
        });
        steps.unshift({ text: 'Start with the input.', change: 'input ' + v.input, say: 'The input goes in on the left.' });
        steps.push({ text: 'Write the output.', change: 'output ' + v.output, say: 'The output is ' + v.output + '.' });
      } else {
        steps.push({ text: 'Start with the output. Work backward.', change: 'output ' + v.output, say: 'Undo the last box first.' });
        var inv = { '×': '÷', '+': '−', '−': '+' };
        for (var i = v.rules.length - 1; i >= 0; i--) {
          var rl = v.rules[i];
          steps.push({ text: 'Undo ' + rl[0] + ' ' + rl[1] + ': do ' + inv[rl[0]] + ' ' + rl[1] + '.', change: chain[i + 1] + ' ' + inv[rl[0]] + ' ' + rl[1] + ' = ' + chain[i], say: 'Do the inverse.' });
        }
        steps.push({ text: 'Write the input.', change: 'input ' + v.input, say: 'The input is ' + v.input + '.' });
      }
      return {
        prompt: v.back ? 'Find the input.' : 'Find the output.', frame: '', picture: machinePic(v.back ? null : v.input, v.rules, v.back ? v.output : null),
        ans: [String(v.back ? v.input : v.output)], steps: steps,
        mistake: v.back ? 'Doing the rule forward, not the inverse.' : 'Doing the steps in the wrong order.', meta: { rules: v.rules, back: v.back }
      };
    }
  };

  // ---- 16. multiply three numbers (G3 Multiply three numbers): find the easiest pair first
  // tiers: a pair that makes 10 (2 and 5, with c arrays of a × b drawn), small products, bigger products, one factor is 10
  function threeClass(f) {
    if (f.indexOf(10) >= 0) return 3;
    if (f.indexOf(2) >= 0 && f.indexOf(5) >= 0) return 0;
    return f[0] * f[1] * f[2] <= 60 ? 1 : 2;
  }
  // c groups, each an a × b array of counters (one <g data-part="arr"> per group)
  function threeArrays(a, b, c) {
    var r = 9, gap = 24, pad = 10, gw = 2 * pad + 2 * r + (b - 1) * gap, gh = 2 * pad + 2 * r + (a - 1) * gap, sp = 16, per = 1, body = '';
    // groups per row: the layout closest to a card's shape (a little taller than wide), so the picture fills its area
    for (var k = 1, best = 1e9; k <= Math.min(c, 4); k++) {
      var rr = Math.ceil(c / k), ratio = (k * gw + (k - 1) * sp) / (rr * gh + (rr - 1) * sp), cost = Math.abs(Math.log(ratio / 0.9));
      if (cost < best - 1e-9) { best = cost; per = k; }
    }
    for (var g = 0; g < c; g++) {
      var x0 = 4 + (g % per) * (gw + sp), y0 = 4 + Math.floor(g / per) * (gh + sp), part = '<rect x="' + x0 + '" y="' + y0 + '" width="' + gw + '" height="' + gh + '" rx="10" fill="' + C.plate + '" stroke="#222" stroke-width="2"/>';
      for (var i = 0; i < a; i++) for (var j = 0; j < b; j++) part += ctr(x0 + pad + r + j * gap, y0 + pad + r + i * gap, r, C.dot);
      body += '<g data-part="arr">' + part + '</g>';
    }
    var rows = Math.ceil(c / per);
    return svgWrap(8 + per * gw + (per - 1) * sp, 8 + rows * gh + (rows - 1) * sp, body, c + ' groups of ' + a + ' rows of ' + b);
  }
  D.multdiv_three = {
    label: 'Multiply three numbers', grades: ['G3', 'G4'],
    defaults: { G3: 1, G4: 2 },
    tiers: function () { return [{ c: 0, pic: true, simple: 1 }, { c: 1, pic: true, simple: 1 }, { c: 2, simple: 1 }, { c: 3, simple: 1 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var f;
        if (t.c === 0) f = shuffle(r, [2, 5, ri(r, 2, 9)]);
        else if (t.c === 3) f = shuffle(r, [10, ri(r, 2, 9), ri(r, 2, 9)]);
        else f = [ri(r, 2, 9), ri(r, 2, 9), ri(r, 2, 9)];
        var prod = f[0] * f[1] * f[2];
        if (threeClass(f) !== t.c || prod > 300) continue;
        if (t.c === 1 && prod < 12) continue;
        if (t.pic && (f[0] > 5 || f[1] > 6 || f[2] > 5)) continue; // a drawable picture: a rows × b columns, c groups
        return { f: f, pic: !!t.pic };
      }
      throw new Error('multdiv_three');
    },
    build: function (v) {
      var f = v.f, prod = f[0] * f[1] * f[2], first, rest;
      if (f.indexOf(2) >= 0 && f.indexOf(5) >= 0 && f.indexOf(10) < 0) { first = [2, 5]; }
      else if (f.indexOf(10) >= 0) { first = f.filter(function (x, i) { return i !== f.indexOf(10); }); }
      else { first = f.slice().sort(function (x, y) { return x - y; }).slice(0, 2); }
      rest = f.slice(); first.forEach(function (x) { rest.splice(rest.indexOf(x), 1); });
      var pp = first[0] * first[1], expr = f.join(' × ');
      var steps = [
        { text: 'Find the easiest pair to multiply first.', change: first[0] + ' × ' + first[1], say: pp === 10 ? '2 × 5 makes 10. Ten is easy to multiply.' : 'We can multiply in any order.' },
        { text: 'Multiply the pair.', change: first[0] + ' × ' + first[1] + ' = ' + pp, say: first[0] + ' times ' + first[1] + ' is ' + pp + '.' },
        { text: 'Multiply by the last number.', change: pp + ' × ' + rest[0] + ' = ' + prod, say: pp + ' times ' + rest[0] + ' is ' + prod + '.' },
        { text: 'Write the answer.', change: expr + ' = ' + prod, say: expr + ' is ' + prod + '.' }];
      return {
        prompt: v.pic ? 'Find ' + expr + '. Use the groups.' : 'Find ' + expr + '.', frame: expr + ' = []', picture: v.pic ? threeArrays(f[0], f[1], f[2]) : '',
        ans: [String(prod)], steps: steps,
        mistake: (f[0] + f[1] + f[2]) + ' = added the numbers, not multiplied.', meta: { f: f, pic: v.pic }
      };
    }
  };

  // ---- 17. prime factors (G5 Primes to 100: factor trees). Smallest first, one box per prime.
  function primeFactors(n) { var out = [], d = 2; while (n > 1) { while (n % d === 0) { out.push(d); n /= d; } d++; } return out; }
  D.multdiv_primefactors = {
    label: 'Write a number as a product of primes', grades: ['G5'],
    defaults: { G5: 1 },
    tiers: function () { return [{ k: 2, hi: 50, simple: 1 }, { k: 3, hi: 100, simple: 1 }, { k: 4, hi: 200, simple: 1 }]; },
    pick: function (r, t) {
      var n = inRange(r, 6, t.hi, function (x) { var p = primeFactors(x); return p.length === t.k && p[p.length - 1] <= 23 && p[0] !== p[p.length - 1]; });
      return { n: n };
    },
    build: function (v) {
      var p = primeFactors(v.n), a = p[0], b = v.n / a;
      var steps = [
        { text: 'Split ' + v.n + ' into a factor pair.', change: v.n + ' = ' + a + ' × ' + b, say: 'Start with the smallest prime that divides it.' },
        { text: 'Is each number prime? Split again if not.', change: b + (p.length > 2 ? ' = ' + p.slice(1).join(' × ') : ' is prime'), say: 'A prime has only 2 factors: 1 and itself.' },
        { text: 'Write the primes, smallest first.', change: v.n + ' = ' + p.join(' × '), say: v.n + ' is ' + p.join(' times ') + '.' }];
      return {
        prompt: 'Write ' + v.n + ' as a product of prime numbers. Smallest first.', frame: v.n + ' = ' + p.map(function () { return '[]'; }).join(' × '),
        picture: '', ans: p.map(String), join: ', ', leak: 'joined', steps: steps,
        mistake: p.length > 2 ? v.n + ' = ' + a + ' × ' + b + ' = stopped before every number is prime.' : 'Writing 1 × ' + v.n + ': 1 is not a prime number.', meta: { n: v.n, join: '×', answerText: p.join(' × ') }
      };
    }
  };

  // ================================================================ round 2 (Dec 11): derived facts, fact families,
  // related facts. Each keeps the lesson's own question and frame. params come from the lesson's words
  // (lessons/regen/strands/multdiv_params.py): table pairs, splits, the near number, the operation.
  function cls12(a) { return a <= 5 ? 0 : a <= 10 ? 1 : a <= 12 ? 2 : a <= 30 ? 3 : a <= 99 ? 4 : 5; }
  function pcls(p) { return p <= 20 ? 0 : p <= 40 ? 1 : p <= 72 ? 2 : 3; }
  // c: the size class of the lesson's own numbers (multdiv_params.py reads it from the words, so Same keeps it)
  var PROD_TIERS = [{ c: 0, lo: 4, hi: 20, simple: 1 }, { c: 1, lo: 21, hi: 40, simple: 1 }, { c: 2, lo: 41, hi: 72, simple: 1 }, { c: 3, lo: 73, hi: 144, simple: 1 }];
  function pickPair(r, t, maxRows, name) {
    for (var tries = 0; tries < 600; tries++) {
      var a = ri(r, 2, 12), b = ri(r, 2, 12), p = a * b;
      if (p < t.lo || p > t.hi || a === b || (maxRows && a > maxRows)) continue;
      return { a: a, b: b };
    }
    throw new Error(name);
  }

  // ---- 18. fact families: complete the 4 facts (G2, G3: "Complete the fact family for the array. 6 × 7 = [] ...")
  D.multdiv_family = {
    label: 'Fact families: complete the 4 facts', grades: ['G2', 'G3'],
    defaults: { G2: 1, G3: 2 },
    tiers: function () { return PROD_TIERS; },
    pick: function (r, t) { var v = pickPair(r, t, 10, 'multdiv_family'); v.pic = t.hi <= 72; return v; },
    build: function (v) {
      var a = v.a, b = v.b, p = a * b;
      var steps = [
        { text: v.pic ? 'Read the array.' : 'Find the two factors.', change: v.pic ? a + ' rows of ' + b : a + ' and ' + b, say: v.pic ? 'Count the rows. Count one row.' : 'The facts use ' + a + ', ' + b + ' and ' + p + '.' },
        { text: 'Multiply. The order does not change the answer.', change: a + ' × ' + b + ' = ' + p + ', ' + b + ' × ' + a + ' = ' + p, say: a + ' groups of ' + b + ' is ' + p + '.' },
        { text: 'Divide ' + p + ' by ' + a + '.', change: p + ' ÷ ' + a + ' = ' + b, say: p + ' shared into ' + a + ' groups is ' + b + ' in each.' },
        { text: 'Divide ' + p + ' by ' + b + '.', change: p + ' ÷ ' + b + ' = ' + a, say: 'The two factors swap places.' }];
      return {
        prompt: v.pic ? 'Complete the fact family for the array.' : 'Complete the fact family.',
        frame: a + ' × ' + b + ' = []\n' + b + ' × ' + a + ' = []\n' + p + ' ÷ ' + a + ' = []\n' + p + ' ÷ ' + b + ' = []',
        picture: v.pic ? arrayPic(a, b) : '', ans: [String(p), String(p), String(b), String(a)], join: ', ', leak: 'joined', steps: steps,
        mistake: p + ' ÷ ' + a + ' = ' + a + ' = wrote the same factor, not the other one.', meta: { a: a, b: b, max: p }
      };
    }
  };

  // ---- 19. the 2 division facts from a multiplication (G3: "6 × 7 = 42. Write the 2 division facts.")
  D.multdiv_divfacts = {
    label: 'Write the 2 division facts', grades: ['G2', 'G3', 'G4'],
    defaults: { G2: 1, G3: 1, G4: 2 },
    tiers: function () { return PROD_TIERS; },
    pick: function (r, t) { return pickPair(r, t, 0, 'multdiv_divfacts'); },
    build: function (v) {
      var a = v.a, b = v.b, p = a * b;
      var steps = [
        { text: 'Find the whole and the two factors.', change: 'whole ' + p + ', factors ' + a + ' and ' + b, say: 'In a division fact the whole comes first.' },
        { text: 'Divide by ' + a + '.', change: p + ' ÷ ' + a + ' = ' + b, say: a + ' × ' + b + ' = ' + p + ', so ' + p + ' ÷ ' + a + ' = ' + b + '.' },
        { text: 'Divide by ' + b + '.', change: p + ' ÷ ' + b + ' = ' + a, say: 'The two factors swap places.' }];
      return {
        prompt: a + ' × ' + b + ' = ' + p + '. Write the 2 division facts.', frame: p + ' ÷ ' + a + ' = []\n' + p + ' ÷ ' + b + ' = []',
        picture: '', ans: [String(b), String(a)], join: ', ', leak: 'joined', steps: steps,
        mistake: p + ' ÷ ' + a + ' = ' + a + ' = wrote the same factor, not the other one.', meta: { a: a, b: b, max: p }
      };
    }
  };

  // ---- 20. two multiplications (or 4 facts) for an array (G2: "Write two multiplications for the array.")
  // Rows first (as the lessons' keys write them): rows × columns, then columns × rows; divisions: whole ÷ rows, whole ÷ columns.
  function arrayFacts(four) {
    return {
      label: four ? 'Write 4 facts for an array' : 'Write two multiplications for an array', grades: ['G2', 'G3'],
      defaults: { G2: 1, G3: 2 },
      tiers: function () { return PROD_TIERS.slice(0, 3); },
      pick: function (r, t) { return pickPair(r, t, 10, 'multdiv_arrayfacts'); },
      build: function (v) {
        var a = v.a, b = v.b, p = a * b, ans = [a, b, p, b, a, p], frame = '[] × [] = []\n[] × [] = []';
        var steps = [
          { text: 'Count the rows. Count one row.', change: a + ' rows of ' + b, say: 'A row goes across.' },
          { text: 'Write rows times one row.', change: a + ' × ' + b + ' = ' + p, say: a + ' rows of ' + b + ' is ' + p + '.' },
          { text: 'Swap the factors. The total stays the same.', change: b + ' × ' + a + ' = ' + p, say: 'Turn the array. ' + b + ' columns of ' + a + '.' }];
        if (four) {
          ans = ans.concat([p, a, b, p, b, a]); frame += '\n[] ÷ [] = []\n[] ÷ [] = []';
          steps.push({ text: 'Share the total into the rows.', change: p + ' ÷ ' + a + ' = ' + b, say: p + ' shared into ' + a + ' rows is ' + b + ' in each.' });
          steps.push({ text: 'Share the total into the columns.', change: p + ' ÷ ' + b + ' = ' + a, say: 'The factors swap places again.' });
        }
        return {
          prompt: four ? 'Here is an array. Write 4 facts.' : 'Write two multiplications for the array.', frame: frame, picture: arrayPic(a, b),
          ans: ans.map(String), join: ', ', leak: 'joined', steps: steps,
          mistake: (a + b) + ' = added the rows and the columns.', meta: { a: a, b: b, max: p, answerText: a + ' × ' + b + ' = ' + p + ', ' + b + ' × ' + a + ' = ' + p + (four ? ', ' + p + ' ÷ ' + a + ' = ' + b + ', ' + p + ' ÷ ' + b + ' = ' + a : '') + ' (the facts in either order)' }
        };
      }
    };
  }
  D.multdiv_twofacts = arrayFacts(false);
  D.multdiv_fourfacts = arrayFacts(true);
  D.multdiv_fourfacts.grades = ['G2'];
  D.multdiv_fourfacts.defaults = { G2: 1 };

  // ---- 21. double a fact (params.h: the 2s to find the 4s, 3s to find the 6s, 4s to find the 8s)
  D.multdiv_doublefact = {
    label: 'Double a fact: use the 3s to find the 6s', grades: ['G2', 'G3'],
    defaults: { G2: 1, G3: 1 },
    tiers: function () { return [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 10, simple: 1 }, { c: 2, lo: 11, hi: 12, simple: 1 }]; },
    pick: function (r, t, P) {
      var h = P.h || (P.grade === 'G2' ? 2 : 3);
      return { a: inRange(r, t.lo, t.hi, function (a) { return a !== h && a !== 2 * h; }), h: h };
    },
    build: function (v) {
      var a = v.a, h = v.h, p = a * h;
      var steps = [
        { text: 'Find ' + a + ' × ' + h + '.', change: a + ' × ' + h + ' = ' + p, say: 'Count in ' + h + 's, or use a fact you know.' },
        { text: 'The ' + 2 * h + 's are double the ' + h + 's.', change: a + ' × ' + 2 * h + ' = double ' + p, say: 'Each group is twice as big.' },
        { text: 'Double ' + p + '.', change: p + ' + ' + p + ' = ' + 2 * p, say: 'Double ' + p + ' is ' + 2 * p + '.' }];
      return {
        prompt: 'Use the ' + h + 's to find the ' + 2 * h + 's.', frame: a + ' × ' + h + ' = []\nDouble it: ' + a + ' × ' + 2 * h + ' = []',
        picture: '', ans: [String(p), String(2 * p)], join: ', ', leak: 'joined', steps: steps,
        mistake: (p + 2) + ' = added 2, not doubled.', meta: { a: a, h: h, h2: 2 * h, max: 2 * p }
      };
    }
  };

  // ---- 22. near ten, hundred or thousand: × 9 from × 10, × 99 from × 100, × 101, × 999 (params.m)
  function adjustTiers(m) {
    return m === 9 || m === 11 ? [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 10, simple: 1 }, { c: 2, lo: 11, hi: 12, simple: 1 }]
      : [{ c: 0, lo: 11, hi: 30, simple: 1 }, { c: 1, lo: 31, hi: 99, simple: 1 }, { c: 2, lo: 101, hi: 500, simple: 1 }];
  }
  D.multdiv_adjust = {
    label: 'Use × 10 or × 100, then adjust', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 1, G5: 1 },
    tiers: function (P) { return adjustTiers(P.m || (P.grade === 'G3' ? 9 : 99)); },
    pick: function (r, t, P) {
      var m = P.m || (P.grade === 'G3' ? 9 : 99);
      return { a: inRange(r, t.lo, t.hi, function (a) { return a % 10 !== 0; }), m: m };
    },
    build: function (v) {
      var a = v.a, m = v.m, near = m === 9 || m === 11 ? 10 : m === 999 ? 1000 : 100, up = m > near, big = a * near, res = a * m;
      var sign = up ? '+' : '−', A = fmt(a), N = fmt(near), M = fmt(m);
      var steps = [
        { text: 'Find ' + A + ' × ' + N + '.', change: A + ' × ' + N + ' = ' + fmt(big), say: 'Multiplying by ' + N + ' is quick.' },
        { text: A + ' × ' + M + ' is 1 group of ' + A + ' ' + (up ? 'more' : 'less') + '.', change: fmt(big) + ' ' + sign + ' ' + A, say: M + ' groups is 1 group ' + (up ? 'more than ' : 'less than ') + N + ' groups.' },
        { text: (up ? 'Add ' : 'Take away ') + A + '.', change: fmt(big) + ' ' + sign + ' ' + A + ' = ' + fmt(res), say: A + ' × ' + M + ' is ' + fmt(res) + '.' }];
      return {
        prompt: 'Find ' + A + ' × ' + M + '. Use ' + A + ' × ' + N + ', then ' + (up ? 'add' : 'take away') + ' ' + A + '.',
        frame: A + ' × ' + N + ' = []\n' + A + ' × ' + M + ' = [] ' + sign + ' ' + A + ' = []',
        picture: '', ans: [fmt(big), fmt(big), fmt(res)], join: ', ', leak: 'joined', steps: steps,
        mistake: fmt(up ? big + 1 : big - 1) + ' = ' + (up ? 'added' : 'took away') + ' 1, not 1 group of ' + A + '.', meta: { a: a, m: m, max: big }
      };
    }
  };

  // ---- 23. split a factor (params.factor and params.parts: 7 = 5 + 2, 11 = 10 + 1, 12 = 10 + 2, 9 = 6 + 3, 6 = 5 + 1)
  var SPLITS = { 6: [5, 1], 7: [5, 2], 8: [5, 3], 9: [6, 3], 11: [10, 1], 12: [10, 2] };
  D.multdiv_split = {
    label: 'Split a factor: 7 × 8 is 5 × 8 and 2 × 8', grades: ['G3'],
    defaults: { G3: 1 },
    tiers: function () { return [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 10, simple: 1 }, { c: 2, lo: 11, hi: 12, simple: 1 }]; },
    pick: function (r, t, P) {
      var n = P.factor && SPLITS[P.factor] ? P.factor : 7, parts = P.parts && P.parts[0] + P.parts[1] === n ? P.parts : SPLITS[n];
      return { b: inRange(r, t.lo, t.hi, function (b) { return b !== n && parts.indexOf(b) < 0; }), n: n, x: parts[0], y: parts[1] };
    },
    build: function (v) {
      var b = v.b, n = v.n, x = v.x, y = v.y;
      var steps = [
        { text: n + ' groups is ' + x + ' groups and ' + y + (y === 1 ? ' group.' : ' groups.'), change: n + ' = ' + x + ' + ' + y, say: 'Split ' + n + ' into ' + x + ' and ' + y + '.' },
        { text: 'Find ' + x + ' × ' + b + ' and ' + y + ' × ' + b + '.', change: x * b + ' and ' + y * b, say: 'These are facts we know.' },
        { text: 'Add the two parts.', change: x * b + ' + ' + y * b + ' = ' + n * b, say: n + ' × ' + b + ' is ' + n * b + '.' }];
      return {
        prompt: 'Split ' + n + ' into ' + x + ' + ' + y + '.', frame: x + ' × ' + b + ' = []\n' + y + ' × ' + b + ' = []\n' + n + ' × ' + b + ' = []',
        picture: '', ans: [String(x * b), String(y * b), String(n * b)], join: ', ', leak: 'joined', steps: steps,
        mistake: (x * b + y) + ' = added ' + y + ', not ' + y + (y === 1 ? ' group of ' : ' groups of ') + b + '.', meta: { b: b, n: n, max: n * b }
      };
    }
  };

  // ---- 24. related facts: tens and hundreds from a known fact (params.op: "I know 8 × 7 = 56." or "I know 36 ÷ 4 = 9.")
  var REL_TIERS = [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 9, simple: 1 }, { c: 2, lo: 11, hi: 12, simple: 1 }, { c: 3, lo: 13, hi: 99, simple: 1 }];
  D.multdiv_related = {
    label: 'Related facts: tens and hundreds', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 2, G5: 2 },
    tiers: function () { return REL_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 600; tries++) {
        var a = ri(r, t.lo, t.hi), b = ri(r, 2, t.lo > 12 ? 9 : t.hi), big = Math.max(a, b);
        if (a === 10 || b === 10 || a === b || big < t.lo || big > t.hi) continue;
        return { a: a, b: b, op: P.op === '÷' ? '÷' : '×' };
      }
      throw new Error('multdiv_related');
    },
    // params.tens 1: the lesson's first line in tens ("4 × 6 tens = [] tens", "21 tens ÷ 7 = [] tens"); params.side 'b':
    // the tens and hundreds on the second factor, as the lesson writes them (4 × 60, 4 × 600)
    build: function (v, P) {
      var a = v.a, b = v.b, p = a * b, steps, frame, ans, prompt, tens = P && P.tens, sb = P && P.side === 'b' && v.op === '×';
      if (v.op === '×') {
        prompt = 'I know ' + a + ' × ' + b + ' = ' + fmt(p) + '. Complete.';
        frame = sb ? a + ' × ' + fmt(b * 10) + ' = []\n' + a + ' × ' + fmt(b * 100) + ' = []' : fmt(a * 10) + ' × ' + b + ' = []\n' + fmt(a * 100) + ' × ' + b + ' = []'; ans = [fmt(p * 10), fmt(p * 100)];
        if (tens) { frame = (sb ? a + ' × ' + b + ' tens' : a + ' tens × ' + b) + ' = [] tens\n' + frame; ans.unshift(fmt(p)); }
        steps = sb ? [
          { text: fmt(b * 10) + ' is ' + b + ' tens.', change: a + ' × ' + b + ' tens = ' + fmt(p) + ' tens', say: 'Use the fact we know, with tens.' },
          { text: fmt(p) + ' tens is ' + fmt(p * 10) + '.', change: a + ' × ' + fmt(b * 10) + ' = ' + fmt(p * 10), say: 'The answer is 10 times as big.' },
          { text: 'Now ' + a + ' × ' + b + ' hundreds.', change: a + ' × ' + fmt(b * 100) + ' = ' + fmt(p * 100), say: fmt(p) + ' hundreds is ' + fmt(p * 100) + '.' }] : [
          { text: fmt(a * 10) + ' is ' + a + ' tens.', change: a + ' tens × ' + b + ' = ' + fmt(p) + ' tens', say: 'Use the fact we know, with tens.' },
          { text: fmt(p) + ' tens is ' + fmt(p * 10) + '.', change: fmt(a * 10) + ' × ' + b + ' = ' + fmt(p * 10), say: 'The answer is 10 times as big.' },
          { text: 'Now ' + a + ' hundreds × ' + b + '.', change: fmt(a * 100) + ' × ' + b + ' = ' + fmt(p * 100), say: fmt(p) + ' hundreds is ' + fmt(p * 100) + '.' }];
      } else {
        prompt = 'I know ' + fmt(p) + ' ÷ ' + b + ' = ' + a + '. Complete.';
        frame = fmt(p * 10) + ' ÷ ' + b + ' = []\n' + fmt(p * 100) + ' ÷ ' + b + ' = []'; ans = [fmt(a * 10), fmt(a * 100)];
        if (tens) { frame = fmt(p) + ' tens ÷ ' + b + ' = [] tens\n' + frame; ans.unshift(String(a)); }
        steps = [
          { text: fmt(p * 10) + ' is ' + fmt(p) + ' tens.', change: fmt(p) + ' tens ÷ ' + b + ' = ' + a + ' tens', say: 'Use the fact we know, with tens.' },
          { text: a + ' tens is ' + fmt(a * 10) + '.', change: fmt(p * 10) + ' ÷ ' + b + ' = ' + fmt(a * 10), say: 'The answer is 10 times as big.' },
          { text: 'Now ' + fmt(p) + ' hundreds ÷ ' + b + '.', change: fmt(p * 100) + ' ÷ ' + b + ' = ' + fmt(a * 100), say: a + ' hundreds is ' + fmt(a * 100) + '.' }];
      }
      return {
        prompt: prompt, frame: frame, picture: '', ans: ans, join: ', ', leak: 'joined', steps: steps,
        mistake: (v.op === '×' ? fmt(p * 1000) + ' = wrote too many zeros.' : fmt(a * 1000) + ' = wrote too many zeros.'), meta: { a: a, b: b, op: v.op, max: p * 100 }
      };
    }
  };

  // ---- 25. times as many: two sentences from one multiplication (G4: "42 = 6 × 7. Write two sentences.")
  // how many more, never one of the two right numbers (6 = 2 × 3: 6 − 3 is 3, so use 6 − 2)
  function taMistake(a, b) { var p = a * b, d = p - b === a || p - b === b ? p - a : p - b; return d + ' = found how many more, not how many times.'; }
  D.multdiv_timesas = {
    label: 'Times as many: two sentences', grades: ['G4'],
    defaults: { G4: 1 },
    tiers: function () { return [{ c: 0, lo: 4, hi: 25, simple: 1 }, { c: 1, lo: 26, hi: 60, simple: 1 }, { c: 2, lo: 61, hi: 144, simple: 1 }]; },
    pick: function (r, t) {
      for (var tries = 0; tries < 600; tries++) {
        var a = ri(r, 2, 12), b = ri(r, 2, 12), p = a * b;
        if (a === b || p < t.lo || p > t.hi) continue;
        return { a: a, b: b };
      }
      throw new Error('multdiv_timesas');
    },
    build: function (v) {
      var a = v.a, b = v.b, p = a * b;
      var steps = [
        { text: p + ' = ' + a + ' × ' + b + ' means ' + a + ' groups of ' + b + '.', change: a + ' groups of ' + b, say: p + ' is ' + a + ' groups of ' + b + '.' },
        { text: p + ' is ' + a + ' times as many as ' + b + '.', change: p + ' is ' + a + ' times as many as ' + b, say: 'The first factor tells how many times.' },
        { text: 'Swap the factors.', change: p + ' is ' + b + ' times as many as ' + a, say: p + ' is also ' + b + ' groups of ' + a + '.' }];
      return {
        prompt: p + ' = ' + a + ' × ' + b + '. Write two sentences.', frame: p + ' is [] times as many as ' + b + '.\n' + p + ' is [] times as many as ' + a + '.',
        picture: '', ans: [String(a), String(b)], join: ', ', leak: 'joined', steps: steps,
        mistake: taMistake(a, b), meta: { a: a, b: b, max: p }
      };
    }
  };

  // ---- 26. one or two more (or fewer) groups from a known fact (params.dir '+' | '−')
  // G2, G3: "Use 12 × 3 = 36 to find 14 × 3. 14 × 3 = 36 + []"   G4, G5: "Use 45 × 5 = 225 to find 45 × 6." (the group comes first)
  var NEXT_TIERS = [
    { k: 0, g: ['G2', 'G3'], simple: 1 }, { k: 1, g: ['G2', 'G3', 'G4', 'G5'], simple: 1 }, { k: 2, g: ['G2', 'G3', 'G4', 'G5'], simple: 1 },
    { k: 3, g: ['G4', 'G5'], simple: 1 }, { k: 4, g: ['G4', 'G5'], simple: 1 }];
  function nextClass(g, k, d) { return g <= 10 && k <= 10 && d === 1 && [2, 5, 10].indexOf(g) >= 0 ? 0 : g <= 10 && k <= 10 && d === 1 ? 1 : g <= 12 ? 2 : k <= 9 ? 3 : 4; }
  D.multdiv_nextfact = {
    label: 'Use a fact: one or two more groups', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return NEXT_TIERS.filter(function (t) { return t.g.indexOf(P.grade) >= 0; }); },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var dir = P.dir === '−' ? '−' : '+';
      for (var tries = 0; tries < 800; tries++) {
        var g, k, d = 1;
        if (t.k === 0) { g = pick(r, [2, 5, 10]); k = ri(r, 2, 9); }
        else if (t.k === 1) { g = ri(r, 3, 9); k = ri(r, 3, 9); }
        else if (t.k === 2) { g = ri(r, 3, 9); k = pick(r, [10, 11, 12]); d = ri(r, 1, 2); }
        else if (t.k === 3) { g = ri(r, 13, 99); k = ri(r, 3, 8); }
        else { g = ri(r, 13, 99); k = ri(r, 10, 19); }
        if (dir === '−' && k - d < 2) continue;
        if (g % 10 === 0 || g === k || nextClass(g, k, d) !== t.k) continue;
        return { g: g, k: k, d: d, dir: dir, first: t.k >= 3 || P.grade === 'G4' || P.grade === 'G5' ? 'g' : 'k' };
      }
      throw new Error('multdiv_nextfact');
    },
    build: function (v) {
      var g = v.g, k = v.k, d = v.d, up = v.dir === '+', k2 = up ? k + d : k - d, p = g * k, dg = d * g, res = g * k2;
      var f = function (x) { return v.first === 'g' ? fmt(g) + ' × ' + x : x + ' × ' + fmt(g); };
      var sign = up ? '+' : '−', grp = d === 1 ? '1 group' : d + ' groups';
      var steps = [
        { text: f(k2) + ' is ' + grp + ' of ' + fmt(g) + ' ' + (up ? 'more' : 'less') + '.', change: k2 + ' = ' + k + ' ' + sign + ' ' + d, say: 'Compare the number of groups.' },
        { text: (up ? 'Add ' : 'Take away ') + grp + ' of ' + fmt(g) + '.', change: fmt(p) + ' ' + sign + ' ' + fmt(dg), say: grp + ' of ' + fmt(g) + ' is ' + fmt(dg) + '.' },
        { text: 'Work it out.', change: fmt(p) + ' ' + sign + ' ' + fmt(dg) + ' = ' + fmt(res), say: f(k2) + ' is ' + fmt(res) + '.' }];
      return {
        prompt: 'Use ' + f(k) + ' = ' + fmt(p) + ' to find ' + f(k2) + '.', frame: f(k2) + ' = ' + fmt(p) + ' ' + sign + ' [] = []',
        picture: '', ans: [fmt(dg), fmt(res)], join: ', ', leak: 'joined', steps: steps,
        mistake: fmt(up ? p + d : p - d) + ' = ' + (up ? 'added ' : 'took away ') + d + ', not ' + grp + ' of ' + fmt(g) + '.', meta: { g: g, k: k, d: d, dir: v.dir, max: Math.max(p, res) }
      };
    }
  };

  // ---- 27. divide by factors (G4, G5: "Find 396 ÷ 6. 6 = 2 × 3: divide by 2, then by 3.")
  var DIVF = { 4: [2, 2], 6: [2, 3], 8: [2, 4], 9: [3, 3], 12: [3, 4], 14: [2, 7], 15: [5, 3], 16: [4, 4], 18: [2, 9], 24: [4, 6], 25: [5, 5], 32: [4, 8], 35: [5, 7], 36: [6, 6], 40: [10, 4], 45: [5, 9] };
  var DIVF_TIERS = [{ big: 0, ds: [4, 6, 8, 9], nlo: 2, nhi: 2, simple: 1 }, { big: 0, ds: [4, 6, 8, 9], nlo: 3, nhi: 3, simple: 1 },
    { big: 1, ds: [12, 14, 15, 16, 18, 24, 25], nlo: 3, nhi: 3, simple: 1 }, { big: 1, ds: [12, 14, 15, 16, 18, 24, 25, 32, 35, 36, 40, 45], nlo: 4, nhi: 4, simple: 1 }];
  D.multdiv_divfactors = {
    label: 'Divide by factors: two steps', grades: ['G4', 'G5'],
    defaults: { G4: 1, G5: 2 },
    tiers: function () { return DIVF_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var d = pick(r, t.ds), q = ri(r, 2, 999), n = q * d;
        if (nd(n) < t.nlo || nd(n) > t.nhi || q % 10 === 0) continue;
        return { n: n, d: d };
      }
      throw new Error('multdiv_divfactors');
    },
    build: function (v) {
      var n = v.n, d = v.d, x = DIVF[d][0], y = DIVF[d][1], m = n / x, q = n / d, N = fmt(n);
      var steps = [
        { text: 'Split ' + d + ' into ' + x + ' × ' + y + '.', change: d + ' = ' + x + ' × ' + y, say: 'Dividing by ' + d + ' is dividing by ' + x + ', then by ' + y + '.' },
        { text: 'Divide by ' + x + '.', change: N + ' ÷ ' + x + ' = ' + fmt(m), say: N + ' divided by ' + x + ' is ' + fmt(m) + '.' },
        { text: 'Then divide by ' + y + '.', change: fmt(m) + ' ÷ ' + y + ' = ' + fmt(q), say: 'So ' + N + ' ÷ ' + d + ' = ' + fmt(q) + '.' }];
      return {
        prompt: 'Find ' + N + ' ÷ ' + d + '. Use ' + d + ' = ' + x + ' × ' + y + '.', frame: N + ' ÷ ' + x + ' = []\n[] ÷ ' + y + ' = []',
        picture: '', ans: [fmt(m), fmt(m), fmt(q)], join: ', ', leak: 'joined', steps: steps,
        mistake: x + y !== d && n % (x + y) === 0 ? fmt(n / (x + y)) + ' = divided by ' + (x + y) + ' (' + x + ' + ' + y + '), not ' + x + ' × ' + y + '.' : fmt(m) + ' = stopped after the first step.',
        meta: { n: n, d: d, max: n }
      };
    }
  };

  // ---- 28. combinations (G3 Correspondence problems: "4 shirts. 3 caps. How many combinations? | 4 × 3 = []")
  // params.kind: two (default), three (3 kinds of things: "2 breads. 3 fillings. 2 drinks. How many meals?"), back ("There are
  // 12 combinations. There are 4 shirts. How many caps? | 4 × [] = 12"); params.blank 1: the frame is "[] × [] = []" (the
  // student writes the multiplication); params.unit 1: the frame ends with the word ("4 × 3 = [] combinations");
  // params.style: menu ("A menu has 4 breads and 5 fillings."), cafe ("A cafe has 3 breads, 2 fillings and 3 drinks.").
  // Tiers (c): the biggest number of choices 2 to 3, 4 to 5, 6 to 8, 9 to 12 (three kinds: the other two are 2 or 3).
  var COMBO2 = [['shirts', 'caps', 'combinations'], ['cups', 'juices', 'drinks'], ['sandwiches', 'drinks', 'meals'], ['breads', 'fillings', 'sandwiches'],
    ['cones', 'flavors', 'ice creams'], ['shirts', 'shorts', 'outfits'], ['ice cream flavors', 'sauces', 'choices'], ['pizza bases', 'toppings', 'pizzas']];
  var COMBO3 = [['breads', 'fillings', 'drinks', 'meals'], ['shirts', 'shorts', 'caps', 'outfits'], ['cones', 'flavors', 'sauces', 'ice creams'], ['rice dishes', 'salads', 'juices', 'meals']];
  var COMBO_TIERS = [{ c: 0, lo: 2, hi: 3, simple: 1 }, { c: 1, lo: 4, hi: 5, simple: 1 }, { c: 2, lo: 6, hi: 8, simple: 1 }, { c: 3, lo: 9, hi: 12, simple: 1 }];
  D.multdiv_combos = {
    label: 'Combinations: multiply the choices', grades: ['G3'],
    defaults: { G3: 1 },
    tiers: function () { return COMBO_TIERS; },
    pick: function (r, t, P) {
      var kind = ['three', 'back'].indexOf(P.kind) >= 0 ? P.kind : 'two', n = kind === 'three' ? 3 : 2, f = [];
      for (var i = 0; i < n; i++) f.push(ri(r, 2, kind === 'three' ? Math.min(3, t.hi) : t.hi));
      f[kind === 'back' ? 1 : ri(r, 0, n - 1)] = ri(r, t.lo, t.hi);   // back: the missing number carries the tier
      var style = kind === 'three' ? (P.style === 'cafe' ? 'cafe' : '') : kind === 'two' && P.style === 'menu' ? 'menu' : '';
      // a menu or a cafe has food: those sets only
      var sets = style ? (n === 3 ? [0, 2, 3] : [2, 3, 4, 6, 7]) : (n === 3 ? COMBO3 : COMBO2).map(function (x, i) { return i; });
      return { kind: kind, f: f, set: pick(r, sets), style: style, blank: !!P.blank && kind !== 'back', unit: !!P.unit && kind !== 'back' };
    },
    build: function (v) {
      var f = v.f, s = (v.kind === 'three' ? COMBO3 : COMBO2)[v.set], p = f.reduce(function (a, b) { return a * b; }, 1), things = s[s.length - 1];
      var parts = f.map(function (x, i) { return x + ' ' + s[i]; }), expr = f.join(' × ');
      if (v.kind === 'back') {
        return {
          prompt: 'There are ' + p + ' ' + things + '. There are ' + parts[0] + '. How many ' + s[1] + '?', frame: f[0] + ' × [] = ' + p,
          picture: '', ans: [String(f[1])],
          steps: [{ text: 'The ' + things + ' are ' + s[0] + ' times ' + s[1] + '.', change: f[0] + ' × [] = ' + p, say: 'Each of the ' + s[0] + ' goes with every one of the ' + s[1] + '.' },
            { text: 'Find the missing factor.', change: p + ' ÷ ' + f[0] + ' = ' + f[1], say: 'What times ' + f[0] + ' makes ' + p + '?' },
            { text: 'Write the answer.', change: f[1] + ' ' + s[1], say: 'There are ' + f[1] + ' ' + s[1] + '.' }],
          mistake: (p - f[0]) + ' = subtracted, not divided.', meta: { f: f, kind: 'back', max: Math.max.apply(null, f) }
        };
      }
      var lead = v.style === 'menu' ? 'A menu has ' + parts.join(' and ') + '.' : v.style === 'cafe' ? 'A cafe has ' + parts[0] + ', ' + parts[1] + ' and ' + parts[2] + '.' : parts.join('. ') + '.';
      var frame = (v.blank ? f.map(function () { return '[]'; }).join(' × ') : expr) + ' = []' + (v.unit ? ' ' + things : '');
      var ans = v.blank ? f.map(String).concat([String(p)]) : [String(p)];
      var steps = [{ text: 'Each choice goes with every other choice.', change: parts.join(', '), say: 'Each of the ' + s[0] + ' goes with every one of the ' + s[1] + '.' },
        { text: 'Multiply the numbers of choices.', change: expr, say: 'We do not add. We multiply.' },
        { text: 'Work it out.', change: expr + ' = ' + p, say: 'There are ' + p + ' ' + things + '.' }];
      return {
        prompt: lead + ' How many ' + things + '?', frame: frame, picture: '', ans: ans, join: v.blank ? ', ' : undefined, leak: v.blank ? 'joined' : '',
        steps: steps, mistake: (function (sm) { return sm === p ? f[0] + ' = counted only one kind of choice.' : sm + ' = added the choices, not multiplied.'; })(f.reduce(function (a, b) { return a + b; }, 0)),
        meta: { f: f, kind: v.kind, max: Math.max.apply(null, f), answerText: v.blank ? expr + ' = ' + p : undefined }
      };
    }
  };

  // ---- 29. times as many in a story (G4 Multiplicative comparison: "A cat weighs 12 pounds. A dog weighs 4 times as much.")
  // params.kind: bigger (find the bigger amount: t × a), times (how many times as many: b = n × a), smaller (b is t times
  // as much as the smaller one: b ÷ t), moretimes (how many more? how many times as many?); params.ctx: count, money,
  // length, height, weight (the lesson's own kind of amount). Tiers (c), by the bigger amount b = t × a: up to 25 (a and t
  // up to 5), 26 to 90 (times-table facts), 91 to 225 (a 11 to 25), 226 to 891 (a 26 to 99); t 2 to 9. Story text: local names, riyals as QR beside the price, US customary units as the lessons.
  var TW_COUNT = ['stickers', 'cards', 'marbles', 'shells', 'stamps', 'books', 'beads'];
  var TW_MONEY = [['pen', 'book'], ['ball', 'bike'], ['cup', 'lamp'], ['notebook', 'bag'], ['cap', 'jacket'], ['pencil', 'game']];
  var TW_LONG = { length: [['string', 'rope', 'feet', 'long'], ['ribbon', 'scarf', 'inches', 'long'], ['stick', 'pole', 'feet', 'long']],
    height: [['bush', 'tree', 'feet', 'tall'], ['box', 'shelf', 'inches', 'tall'], ['plant', 'wall', 'inches', 'tall']] };
  var TW_WEIGHT = [['cat', 'dog'], ['puppy', 'goat'], ['chick', 'lamb'], ['rabbit', 'sheep']];
  var TW_TIERS = [{ c: 0, lo: 2, hi: 5, th: 5, blo: 4, bhi: 25, simple: 1 }, { c: 1, lo: 3, hi: 10, th: 9, blo: 26, bhi: 90, simple: 1 },
    { c: 2, lo: 11, hi: 25, th: 9, blo: 91, bhi: 225, simple: 1 }, { c: 3, lo: 26, hi: 99, th: 9, blo: 226, bhi: 891, simple: 1 }];
  function an(w) { return /^[aeiou]/.test(w) ? 'an ' + w : 'a ' + w; }
  D.multdiv_timesword = {
    label: 'Times as many: word problem', grades: ['G4'],
    defaults: { G4: 1 },
    tiers: function () { return TW_TIERS; },
    pick: function (r, t, P) {
      var kind = ['times', 'smaller', 'moretimes'].indexOf(P.kind) >= 0 ? P.kind : 'bigger';
      var ctx = ['money', 'length', 'height', 'weight'].indexOf(P.ctx) >= 0 ? P.ctx : 'count';
      if (kind === 'moretimes' && (ctx === 'length' || ctx === 'height')) ctx = 'count';
      var a, m;
      do { a = ri(r, t.lo, t.hi); m = ri(r, 2, t.th); } while (a * m < t.blo || a * m > t.bhi || (a === 2 && m === 2));
      var list = ctx === 'count' ? TW_COUNT : ctx === 'money' ? TW_MONEY : ctx === 'weight' ? TW_WEIGHT : TW_LONG[ctx];
      var n1 = storyName(r), n2 = storyName(r);
      while (n2 === n1) n2 = storyName(r);
      return { kind: kind, ctx: ctx, a: a, m: m, set: ri(r, 0, list.length - 1), n1: n1, n2: n2 };
    },
    build: function (v) {
      var a = v.a, m = v.m, b = a * m, A = fmt(a), B = fmt(b), M = String(m), k = v.kind, cx = v.ctx, q, who, unitA, unitB, sent, l;
      var amt = function (x) { return cx === 'money' ? 'QR ' + x : cx === 'count' ? x : x + ' ' + it[2]; };
      var it = cx === 'count' ? [TW_COUNT[v.set]] : cx === 'money' ? TW_MONEY[v.set] : cx === 'weight' ? TW_WEIGHT[v.set].concat(['pounds']) : TW_LONG[cx][v.set];
      if (cx === 'count') {
        var th = it[0];
        l = v.n2.charAt(0).toLowerCase();
        q = k === 'bigger' ? v.n1 + ' has ' + A + ' ' + th + '. ' + v.n2 + ' has ' + M + ' times as many. How many ' + th + ' does ' + v.n2 + ' have?'
          : k === 'times' ? v.n1 + ' has ' + A + ' ' + th + '. ' + v.n2 + ' has ' + B + '. How many times as many does ' + v.n2 + ' have?'
          : k === 'smaller' ? v.n2 + ' has ' + B + ' ' + th + '. That is ' + M + ' times as many as ' + v.n1 + ' has. How many ' + th + ' does ' + v.n1 + ' have?'
          : v.n2 + ' has ' + B + ' ' + th + '. ' + v.n1 + ' has ' + A + '. How many more? How many times as many?';
        sent = (k === 'smaller' ? v.n1 : v.n2) + ' has [] ' + th + '.';
        if (k === 'smaller') l = v.n1.charAt(0).toLowerCase();
      } else if (cx === 'money') {
        var lo = it[0], hi = it[1];
        q = k === 'bigger' ? 'A ' + lo + ' costs QR ' + A + '. A ' + hi + ' costs ' + M + ' times as much as the ' + lo + '. How much is the ' + hi + '?'
          : k === 'times' ? 'A ' + lo + ' costs QR ' + A + '. A ' + hi + ' costs QR ' + B + '. How many times as much is the ' + hi + '?'
          : k === 'smaller' ? 'A ' + hi + ' costs QR ' + B + '. It costs ' + M + ' times as much as ' + an(lo) + '. How much does the ' + lo + ' cost?'
          : 'A ' + hi + ' costs QR ' + B + '. A ' + lo + ' costs QR ' + A + '. How much more? How many times as much?';
        l = (k === 'smaller' ? lo : hi).charAt(0);
        sent = 'The ' + (k === 'smaller' ? lo : hi) + ' costs QR [].';
      } else {
        var verb = cx === 'weight' ? 'weighs' : 'is', adj = cx === 'weight' ? '' : ' ' + it[3], u = it[2];
        var much = cx === 'weight' ? 'as much' : 'as ' + it[3], cmpq = cx === 'weight' ? 'heavy' : it[3];
        q = k === 'bigger' ? 'A ' + it[0] + ' ' + verb + ' ' + A + ' ' + u + adj + '. A ' + it[1] + ' ' + verb + ' ' + M + ' times ' + much + '. ' + (cx === 'weight' ? 'What does the ' + it[1] + ' weigh?' : 'How ' + it[3] + ' is the ' + it[1] + '?')
          : k === 'times' ? 'A ' + it[1] + ' ' + verb + ' ' + B + ' ' + u + adj + '. A ' + it[0] + ' ' + verb + ' ' + A + ' ' + u + adj + '. How many times as ' + cmpq + ' is the ' + it[1] + '?'
          : k === 'smaller' ? 'A ' + it[1] + ' ' + verb + ' ' + B + ' ' + u + adj + '. That is ' + M + ' times ' + much + ' as the ' + it[0] + '. ' + (cx === 'weight' ? 'What does the ' + it[0] + ' weigh?' : 'How ' + it[3] + ' is the ' + it[0] + '?')
          : 'A ' + it[1] + ' weighs ' + B + ' pounds. A ' + it[0] + ' weighs ' + A + ' pounds. How many more pounds? How many times as heavy?';
        l = (k === 'smaller' ? it[0] : it[1]).charAt(0);
        sent = 'The ' + (k === 'smaller' ? it[0] : it[1]) + ' ' + verb + ' [] ' + u + adj + '.';
      }
      void unitA; void unitB; void who;
      var frame, ans, steps, mistake;
      if (k === 'bigger') {
        frame = l + ' = [] × []\n' + sent; ans = [M, A, B];
        steps = [{ text: M + ' times as much: multiply by ' + M + '.', change: l + ' = ' + M + ' × ' + A, say: 'Times as many means equal groups of the smaller amount.' },
          { text: 'Work it out.', change: M + ' × ' + A + ' = ' + B, say: M + ' groups of ' + A + ' is ' + B + '.' },
          { text: 'Write the answer.', change: amt(B), say: 'The answer is ' + amt(B) + '.' }];
        mistake = fmt(a + m) + ' = added ' + M + ', not ' + M + ' times as much.';
      } else if (k === 'times') {
        frame = B + ' = n × ' + A + '\nn = []'; ans = [M];
        steps = [{ text: 'Write the equation.', change: B + ' = n × ' + A, say: 'How many groups of ' + A + ' make ' + B + '?' },
          { text: 'Divide to find n.', change: 'n = ' + B + ' ÷ ' + A + ' = ' + M, say: 'Check: ' + M + ' × ' + A + ' = ' + B + '.' },
          { text: 'Write the answer.', change: M + ' times', say: 'It is ' + M + ' times as much.' }];
        mistake = fmt(b - a) + ' = found how many more, not how many times.';
      } else if (k === 'smaller') {
        frame = B + ' = ' + M + ' × ' + l + '\n' + l + ' = ' + B + ' ÷ ' + M + ' = ' + (cx === 'money' ? 'QR []' : cx === 'count' ? '[]' : '[] ' + it[2]); ans = [A];
        steps = [{ text: 'The bigger amount is ' + M + ' times the smaller one.', change: B + ' = ' + M + ' × ' + l, say: 'We know the bigger amount. Find the smaller one.' },
          { text: 'Divide by ' + M + '.', change: B + ' ÷ ' + M + ' = ' + A, say: 'Check: ' + M + ' × ' + A + ' = ' + B + '.' },
          { text: 'Write the answer.', change: amt(A), say: 'The answer is ' + amt(A) + '.' }];
        mistake = fmt(b * m) + ' = multiplied, not divided.';
      } else {
        frame = (cx === 'money' ? 'More: QR ' + B + ' − QR ' + A + ' = QR []' : 'More: ' + B + ' − ' + A + ' = []') + '\nTimes: ' + B + ' ÷ ' + A + ' = []'; ans = [fmt(b - a), M];
        steps = [{ text: 'How many more: subtract.', change: B + ' − ' + A + ' = ' + fmt(b - a), say: 'More than means the difference.' },
          { text: 'How many times as many: divide.', change: B + ' ÷ ' + A + ' = ' + M, say: 'Times as many means equal groups.' },
          { text: 'Write both answers.', change: fmt(b - a) + ' more, ' + M + ' times', say: 'Two questions, two answers.' }];
        mistake = fmt(b - a) + ' for both = found how many more, not how many times.';
      }
      var join = ans.length > 1 ? ', ' : undefined;
      return {
        prompt: q, frame: frame, picture: '', ans: ans, join: join, leak: join ? 'joined' : '', steps: steps, mistake: mistake,
        meta: { a: a, m: m, b: b, kind: k, ctx: cx, max: b, answerText: k === 'bigger' ? M + ' × ' + A + ' = ' + B + ' (the factors in either order)' : undefined }
      };
    }
  };

  // ---- 30. multiply and divide by 1 and 0 (G3 Multiply by 1 and 0, Divide a number by 1 and itself)
  // params.forms: the lesson's own lines, in order: 'a×1' (3 × 1 = []), '1×a', 'a×0', '0×a', 'a÷1', 'a÷a'; with params.kind
  // missing: '1×?' (1 × [] = 14), '?×1', 'a×?0' (12 × [] = 0), '?÷1' ([] ÷ 1 = 18), 'a÷?1' (15 ÷ [] = 1); params.kind vase: "There are
  // 8 vases. There are 0 flowers in each vase. Write a multiplication." (params.k 0 or 1). Tiers (c): numbers 2 to 5, 6 to 10,
  // 11 to 20, 21 to 99, 100 to 999 (the lessons go up to 379 × 0).
  var OZ_TIERS = [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 10, simple: 1 }, { c: 2, lo: 11, hi: 20, simple: 1 }, { c: 3, lo: 21, hi: 99, simple: 1 }, { c: 4, lo: 100, hi: 999, simple: 1 }];
  var OZ_VASE = [['vases', 'vase', 'flower', 'flowers'], ['plates', 'plate', 'strawberry', 'strawberries'], ['boxes', 'box', 'pen', 'pens'], ['bags', 'bag', 'apple', 'apples'], ['cups', 'cup', 'straw', 'straws']];
  var OZ_LINE = {
    'a×1': function (n) { return [fmt(n) + ' × 1 = []', n, n + ' groups of 1 is ' + n + '.']; }, '1×a': function (n) { return ['1 × ' + fmt(n) + ' = []', n, '1 group of ' + n + ' is ' + n + '.']; },
    'a×0': function (n) { return [fmt(n) + ' × 0 = []', 0, n + ' groups of 0 is 0.']; }, '0×a': function (n) { return ['0 × ' + fmt(n) + ' = []', 0, '0 groups of ' + n + ' is 0.']; },
    'a÷1': function (n) { return [fmt(n) + ' ÷ 1 = []', n, n + ' shared into 1 group is ' + n + '.']; }, 'a÷a': function (n) { return [fmt(n) + ' ÷ ' + fmt(n) + ' = []', 1, n + ' shared into ' + n + ' groups is 1 each.']; },
    '1×?': function (n) { return ['1 × [] = ' + fmt(n), n, '1 times ' + n + ' is ' + n + '.']; }, '?×1': function (n) { return ['[] × 1 = ' + fmt(n), n, n + ' times 1 is ' + n + '.']; },
    'a×?0': function (n) { return [fmt(n) + ' × [] = 0', 0, 'Only times 0 makes 0.']; }, '?÷1': function (n) { return ['[] ÷ 1 = ' + fmt(n), n, n + ' divided by 1 is ' + n + '.']; },
    'a÷?1': function (n) { return [fmt(n) + ' ÷ [] = 1', n, 'A number divided by itself is 1.']; }
  };
  D.multdiv_onezero = {
    label: 'Multiply and divide by 1 and 0', grades: ['G3'],
    defaults: { G3: 0 },
    tiers: function () { return OZ_TIERS; },
    pick: function (r, t, P) {
      if (P.kind === 'vase') return { kind: 'vase', n: ri(r, t.lo, t.hi), k: P.k === 1 ? 1 : 0, set: ri(r, 0, OZ_VASE.length - 1) };
      var forms = (P.forms && P.forms.length >= 2 && P.forms.every(function (f) { return OZ_LINE[f]; })) ? P.forms.slice() : ['a×1', '1×a', 'a×0'];
      // "[] ÷ 1 = 18" then "15 ÷ [] = 1" would print the two answers side by side ("18 15"): that pair goes the other way round
      var at = forms.indexOf('?÷1');
      if (at >= 0 && forms[at + 1] === 'a÷?1') { forms[at] = 'a÷?1'; forms[at + 1] = '?÷1'; }
      var ns = [];
      forms.forEach(function (f, i) { ns.push(i ? inRange(r, t.lo, t.hi, function (x) { return ns.indexOf(x) < 0; }) : ri(r, t.lo, t.hi)); });
      return { kind: 'lines', forms: forms, ns: ns };
    },
    build: function (v) {
      if (v.kind === 'vase') {
        var s = OZ_VASE[v.set], n = v.n, k = v.k, N = fmt(n);
        return {
          prompt: 'There are ' + N + ' ' + s[0] + '. ' + (k ? 'There is 1 ' + s[2] : 'There are 0 ' + s[3]) + (s[1] === 'plate' ? ' on each ' : ' in each ') + s[1] + '. Write a multiplication.',
          frame: '[] × [] = []', picture: '', ans: [N, String(k), fmt(n * k)], join: ', ', leak: 'joined',
          steps: [{ text: 'Count the groups.', change: N + ' ' + s[0], say: 'Each ' + s[1] + ' is a group.' },
            { text: 'Find how many in each group.', change: k + ' in each ' + s[1], say: k ? 'There is 1 in each group.' : 'There are none in each group.' },
            { text: 'Write the multiplication.', change: N + ' × ' + k + ' = ' + fmt(n * k), say: N + ' groups of ' + k + ' is ' + fmt(n * k) + '.' }],
          mistake: k ? '1 = wrote 1, not ' + N + ' groups of 1.' : N + ' = thought groups of 0 make ' + N + '.', meta: { n: n, k: k, kind: 'vase', max: n }
        };
      }
      var L = v.forms.map(function (f, i) { return OZ_LINE[f](v.ns[i]); });
      var miss = v.forms.some(function (f) { return f.indexOf('?') >= 0; }), div = v.forms.every(function (f) { return f.indexOf('÷') >= 0; });
      var steps = L.map(function (x, i) { return { text: (miss ? 'Find the missing number in line ' : 'Work out line ') + (i + 1) + '.', change: x[0].replace('[]', fmt(x[1])), say: x[2] }; });
      steps.unshift({ text: div ? 'Dividing by 1 does not change the number.' : 'Times 1 keeps the number. Times 0 makes 0.', change: div ? 'a ÷ 1 = a, a ÷ a = 1' : 'a × 1 = a, a × 0 = 0', say: div ? 'A number divided by itself is 1.' : 'Groups of 0 make 0.' });
      return {
        prompt: miss ? (L.length > 1 ? 'Find the missing numbers.' : 'Find the missing number.') : 'Complete.', frame: L.map(function (x) { return x[0]; }).join('\n'),
        picture: '', ans: L.map(function (x) { return fmt(x[1]); }), join: ', ', leak: 'joined', steps: steps,
        mistake: div ? '0 = thought dividing a number by itself makes 0.' : 'the number itself for × 0 = thought times 0 keeps the number.',
        meta: { forms: v.forms, ns: v.ns, max: Math.max.apply(null, v.ns) }
      };
    }
  };

  // ---- 31. two steps: equal groups, then some go (G3 times-table lessons' You Do 7: "Sara has 4 boxes of 9 pens. She gives
  // away 6 pens. How many pens does Sara have now? | 4 × 9 = [] − 6 = []"; G4 "8 boxes of 25 pens. 64 are sold."). Multiply,
  // then subtract, on two lines. params.unit 1: the answer line ends with the things. Tiers (c): groups of 2, 5 or 10; of 3 to 9;
  // of 11 or 12; of 15 to 30; of 35 to 75 (G4).
  var TS_SET = [['boxes', 'box', 'pens'], ['boxes', 'box', 'eggs'], ['boxes', 'box', 'muffins'], ['packs', 'pack', 'pencils'], ['bags', 'bag', 'dates'],
    ['trays', 'tray', 'cookies'], ['packs', 'pack', 'stickers'], ['boxes', 'box', 'crayons']];
  var TS_TIERS = [{ c: 0, ks: [2, 5, 10], nlo: 2, nhi: 6, simple: 1 }, { c: 1, ks: [3, 4, 6, 7, 8, 9], nlo: 3, nhi: 9, simple: 1 },
    { c: 2, ks: [11, 12], nlo: 3, nhi: 9, simple: 1 }, { c: 3, ks: [15, 16, 18, 20, 24, 25, 30], nlo: 3, nhi: 9, simple: 1 },
    { c: 4, ks: [35, 36, 40, 45, 48, 50, 60, 75], nlo: 3, nhi: 9, simple: 1 }];
  D.multdiv_twostep = {
    label: 'Two steps: multiply, then take away', grades: ['G3', 'G4'],
    defaults: { G3: 1, G4: 2 },
    tiers: function () { return TS_TIERS; },
    pick: function (r, t, P) {
      var k = pick(r, t.ks), n = inRange(r, t.nlo, t.nhi, function (x) { return x !== k; }), p = n * k;
      var c = inRange(r, 2, Math.min(p - 2, t.c >= 4 ? 99 : t.c >= 2 ? 30 : 20), function (x) { return x !== n && x !== k && x !== p - x; });
      return { n: n, k: k, c: c, set: ri(r, 0, TS_SET.length - 1), fr: ri(r, 0, 2), name: storyName(r), unit: !!P.unit };
    },
    build: function (v) {
      var s = TS_SET[v.set], N = v.name, n = v.n, k = v.k, c = v.c, p = n * k, th = s[2];
      var story = v.fr === 0 ? N + ' has ' + n + ' ' + s[0] + ' of ' + k + ' ' + th + '. ' + N + ' gives away ' + c + ' ' + th + '.'
        : v.fr === 1 ? N + ' has ' + n + ' ' + s[0] + '. Each ' + s[1] + ' has ' + k + ' ' + th + '. ' + N + ' uses ' + c + ' ' + th + '.'
          : N + ' buys ' + n + ' ' + s[0] + ' of ' + k + ' ' + th + '. ' + N + ' gives ' + c + ' ' + th + ' to friends.';
      var prompt = v.fr === 0 ? 'How many ' + th + ' does ' + N + ' have now?' : 'How many ' + th + ' are left?';
      return {
        story: story, prompt: prompt, frame: n + ' × ' + k + ' = []\n[] − ' + c + ' = []' + (v.unit ? ' ' + th : ''), picture: '',
        ans: [fmt(p), fmt(p), fmt(p - c)], join: ', ', leak: 'joined',
        steps: [{ text: 'Find how many in all first.', change: n + ' × ' + k + ' = ' + fmt(p), say: n + ' groups of ' + k + ' is ' + fmt(p) + '.' },
          { text: 'Then take away ' + c + '.', change: fmt(p) + ' − ' + c + ' = ' + fmt(p - c), say: c + ' ' + th + ' are gone, so we subtract.' },
          { text: 'Write the answer.', change: fmt(p - c) + ' ' + th, say: 'There are ' + fmt(p - c) + ' ' + th + ' left.' }],
        mistake: fmt(p) + ' = stopped after the first step.', meta: { n: n, k: k, c: c, max: p }
      };
    }
  };

  // ---- 32. PK sharing between teddies ("Share 6 shells between 2 teddies. Find how many each." / "Share 7 strawberries
  // between 2 teddies. Find the left over."). params.kind: each (default) or left. Picture: the things to share as red
  // counters on top, the teddies below (head and two ears, data-teddy). Tiers (c): 2 to 5 things between 2 teddies; 6 or 7
  // between 2 to 4; 8 to 10 between 2 to 4; 11 or 12 (Harder, past 10).
  var PK_THINGS = ['shells', 'buttons', 'dates', 'strawberries', 'cookies', 'apples'], PK_KIND = ['shell', 'button', 'date', 'strawberry', 'cookie', 'apple'];
  var PKS_TIERS = [{ c: 0, lo: 2, hi: 5, g: [2], simple: 1 }, { c: 1, lo: 6, hi: 7, g: [2, 3, 4], simple: 1 }, { c: 2, lo: 8, hi: 10, g: [2, 3, 4], simple: 1 }, { c: 3, lo: 11, hi: 12, g: [2, 3, 4], simple: 1 }];
  function teddiesPic(total, n, kind) {   // the things are the ones in the words (shells, dates ...), not counters
    var b = thingRows4(kind, total, 6, 42, 6, 4), R = 26, gap = 30, y = b.h + 34 + R, body = b.body;
    var pw = n * 2 * (R + 8) + (n - 1) * gap, W = Math.max(b.w + 12, pw + 8), x0 = (W - pw) / 2;
    for (var i = 0; i < n; i++) {
      var cx = x0 + R + 8 + i * (2 * (R + 8) + gap);
      body += '<g data-teddy="1"><circle cx="' + (cx - R * 0.75) + '" cy="' + (y - R * 0.8) + '" r="10" fill="#c58b4a" stroke="#222" stroke-width="1.5"/>' +
        '<circle cx="' + (cx + R * 0.75) + '" cy="' + (y - R * 0.8) + '" r="10" fill="#c58b4a" stroke="#222" stroke-width="1.5"/>' +
        '<circle cx="' + cx + '" cy="' + y + '" r="' + R + '" fill="#c58b4a" stroke="#222" stroke-width="2"/>' +
        '<circle cx="' + (cx - 9) + '" cy="' + (y - 6) + '" r="3" fill="#222"/><circle cx="' + (cx + 9) + '" cy="' + (y - 6) + '" r="3" fill="#222"/></g>';
    }
    return svgWrap(W, y + R + 6, body, 'things to share and teddies');
  }
  D.multdiv_pkshare = {
    label: 'Share between teddies', grades: ['PK'],
    defaults: { PK: 1 },
    tiers: function () { return PKS_TIERS; },
    pick: function (r, t, P) {
      var kind = P.kind === 'left' ? 'left' : 'each';
      for (var tries = 0; tries < 400; tries++) {
        var g = pick(r, t.g), tot = ri(r, t.lo, t.hi), rem = tot % g;
        if (kind === 'each' ? rem !== 0 : rem === 0 || tot < g) continue;
        return { kind: kind, g: g, tot: tot, th: ri(r, 0, PK_THINGS.length - 1) };
      }
      throw new Error('multdiv_pkshare');
    },
    build: function (v) {
      var th = PK_THINGS[v.th], each = Math.floor(v.tot / v.g), rem = v.tot % v.g, left = v.kind === 'left';
      return {
        prompt: 'Share ' + v.tot + ' ' + th + ' between ' + v.g + ' teddies. ' + (left ? 'Find the left over.' : 'Find how many each.'),
        frame: left ? '[] left over' : '[] each', picture: teddiesPic(v.tot, v.g, PK_KIND[v.th]), ans: [String(left ? rem : each)],
        steps: [{ text: 'Give one to each teddy.', change: '1 each', say: 'One for you, one for you.' },
          { text: 'Keep going around the teddies.', change: each + ' each', say: 'Stop when there are not enough for every teddy.' },
          left ? { text: 'Count what is left.', change: rem + ' left over', say: rem + ' left over. It is not fair to give it to one teddy.' }
            : { text: 'Count one teddy\'s share.', change: each + ' each', say: 'Each teddy has ' + each + '. It is fair.' }],
        mistake: left ? (each === v.tot % v.g ? v.tot + ' = counted all of them, not the left over.' : each + ' = counted one teddy\'s share, not the left over.') : v.tot + ' = counted all of them, not one share.',
        meta: { tot: v.tot, g: v.g, kind: v.kind, max: v.tot }
      };
    }
  };

  // ---- 33. × 5: multiply by 10, then halve (G3 Efficient multiplication, G5 Solve problems with multiplication:
  // "Work out 18 × 5. Multiply by 10, then halve. | 18 × 10 = [] Half of [] = []"; G5 "[] ÷ 2 = []").
  // params.half: 'sign' (the second line is [] ÷ 2 = []), else the words "Half of"; params.verb: 'Find' or 'Work out'.
  // Tiers (c): 3 to 9 (Easier: a times-table fact), 11 to 30, 31 to 99, 100 to 999, 1,000 to 9,999 (never a multiple of 10).
  var X5_TIERS = [{ c: 0, lo: 3, hi: 9, simple: 1 }, { c: 1, lo: 11, hi: 30, simple: 1 }, { c: 2, lo: 31, hi: 99, simple: 1 }, { c: 3, lo: 100, hi: 999, simple: 1 }, { c: 4, lo: 1000, hi: 9999, simple: 1 }];
  D.multdiv_x5 = {
    label: '× 5: multiply by 10, then halve', grades: ['G3', 'G4', 'G5'],
    defaults: { G3: 1, G4: 2, G5: 3 },
    tiers: function () { return X5_TIERS; },
    pick: function (r, t, P) {
      return { a: inRange(r, t.lo, t.hi, function (x) { return x % 10 !== 0; }), sign: P.half === 'sign', verb: P.verb === 'Find' ? 'Find' : 'Work out' };
    },
    build: function (v) {
      var a = v.a, A = fmt(a), t = a * 10, h = a * 5;
      return {
        prompt: v.verb + ' ' + A + ' × 5. Multiply by 10, then halve.', frame: A + ' × 10 = []\n' + (v.sign ? '[] ÷ 2 = []' : 'Half of [] = []'),
        picture: '', ans: [fmt(t), fmt(t), fmt(h)], join: ', ', leak: 'joined',
        steps: [{ text: 'Multiply by 10.', change: A + ' × 10 = ' + fmt(t), say: 'Each digit moves one place to the left.' },
          { text: '5 is half of 10. Halve it.', change: fmt(t) + ' ÷ 2 = ' + fmt(h), say: 'Half of ' + fmt(t) + ' is ' + fmt(h) + '.' },
          { text: 'Write the answer.', change: A + ' × 5 = ' + fmt(h), say: A + ' times 5 is ' + fmt(h) + '.' }],
        mistake: fmt(t) + ' = multiplied by 10 and did not halve.', meta: { a: a, max: t }
      };
    }
  };

  // ------------------------------------------------------------ the lessons' own problems (Original, for the demo)
  function demo(type, label, grade, tier, values, src, extra) {
    (D[type].demo = D[type].demo || []).push({ label: label, params: Object.assign({ grade: grade, tier: tier }, extra || {}), values: values, src: src });
  }
  demo('multdiv_groups', 'G2, 3 groups of 5', 'G2', 1, { n: 3, k: 5 }, 'Grade 2 · Multiplication: equal groups · I Do 1');
  demo('multdiv_array', 'G2, 4 rows of 6', 'G2', 1, { rows: 4, cols: 6 }, 'Grade 2 · Use arrays · You Do 1');
  demo('multdiv_share', 'G3, share 24 into 6', 'G3', 2, { n: 6, k: 4, kind: 'share' }, 'Grade 3 · Multiply and divide by 6 · We Do 1', { kind: 'share' });
  demo('multdiv_share', 'G2, groups of 3', 'G2', 1, { n: 4, k: 3, kind: 'group' }, 'Grade 2 · The 3 times-table · You Do 1 (groups of 3)', { kind: 'group' });
  demo('multdiv_double', 'G2, double 6', 'G2', 1, { n: 6, op: 'double' }, 'Grade 2 · Doubling and halving · We Do 1', { op: 'double' });
  demo('multdiv_double', 'G2, half of 10', 'G2', 1, { n: 5, op: 'half' }, 'Grade 2 · Doubling and halving · Exit ticket 2', { op: 'half' });
  demo('multdiv_fact', 'G3, 7 × 6', 'G3', 2, { a: 7, t: 6, op: '×', pic: false }, 'Grade 3 · Multiply and divide by 6 · You Do 3', { table: 6, op: '×' });
  demo('multdiv_fact', 'G3, 90 ÷ 9', 'G3', 2, { a: 10, t: 9, op: '÷', pic: false }, 'Grade 3 · Multiply and divide by 9 · You Do 3', { table: 9, op: '÷' });
  demo('multdiv_missing', 'G2, [] × 4 = 28', 'G2', 2, { a: 7, t: 4, form: 'mul' }, 'Grade 2 · The 4 times-table · You Do 6', { table: 4 });
  demo('multdiv_compare', 'G2, 5 × 6 and 4 × 6', 'G2', 1, { L: [5, '×', 6], R: [4, '×', 6] }, 'Grade 2 · Reasoning about multiplication · We Do 2');
  demo('multdiv_tens', 'G4, 12 × 20', 'G4', 3, { a: 12, b: 2, z: 1, op: '×' }, 'Grade 4 · Multiples of 10, 100 and 1,000 · We Do 1', { op: '×' });
  demo('multdiv_tens', 'G4, 6,400 ÷ 200', 'G4', 4, { a: 32, b: 2, z: 2, op: '÷' }, 'Grade 4 · Multiples of 10, 100 and 1,000 · We Do 3', { op: '÷' });
  demo('multdiv_column', 'G4, 4,132 × 6', 'G4', 3, { a: 4132, b: 6 }, 'Grade 4 · Multiply up to a 4-digit number by a 1-digit number · You Do 5');
  demo('multdiv_column', 'G4, 35 × 23', 'G4', 4, { a: 35, b: 23 }, 'Grade 4 · Multiply 2-digit by 2-digit · We Do 1');
  demo('multdiv_column', 'G5, 4,267 × 34', 'G5', 6, { a: 4267, b: 34 }, 'Grade 5 · Multiply up to a 4-digit number by a 2-digit number · I Do 2');
  demo('multdiv_area', 'G4, 42 × 32', 'G4', 2, { a: 42, b: 32 }, 'Grade 4 · Multiply 2-digit by 2-digit (area model) · We Do 1');
  demo('multdiv_divide', 'G4, 756 ÷ 6', 'G4', 2, { n: 756, d: 6 }, 'Grade 4 · Short division · We Do 2');
  demo('multdiv_remainder', 'G4, 27 ÷ 4', 'G4', 0, { n: 27, d: 4, pic: true }, 'Grade 4 · Divide with remainders · You Do 1');
  demo('multdiv_factors', 'G4, factors of 45', 'G4', 1, { n: 45 }, 'Grade 4 · Factors · We Do 3');
  demo('multdiv_factors', 'G5, factor pairs of 24', 'G5', 1, { n: 24 }, 'Grade 5 · Factors · I Do 3 (work in order, stop when the pairs meet)');
  demo('multdiv_orderops', 'G5, 4 + 3 × 5', 'G5', 0, { e: '4 + 3 × 5', s: [['3 × 5', 15], ['4 + 15', 19]], kind: 'mix2' }, 'Grade 5 · Order of operations · You Do 1');
  demo('multdiv_machine', 'G5, input 3, × 5, + 4', 'G5', 1, { input: 3, rules: [['×', 5], ['+', 4]], output: 19, back: false }, 'Grade 5 · 2-step function machines · Exit ticket 1');

  demo('multdiv_orderops', 'G5, three layers', 'G5', 4, { e: '{50 − [4 × (2 + 3)]} ÷ 3', s: [['2 + 3', 5], ['4 × 5', 20], ['50 − 20', 30], ['30 ÷ 3', 10]], kind: 'br4' }, 'Grade 5 · Evaluate expressions with parentheses · You Do 5');
  demo('multdiv_three', 'G3, 2 × 5 × 7', 'G3', 0, { f: [2, 5, 7], pic: false }, 'Grade 3 · Multiply three numbers · You Do 3');
  demo('multdiv_three', 'G3, 3 × 6 × 10', 'G3', 3, { f: [3, 6, 10], pic: false }, 'Grade 3 · Multiply three numbers · You Do 4');
  demo('multdiv_primefactors', 'G5, 30', 'G5', 1, { n: 30 }, 'Grade 5 · Primes to 100 · Exit ticket 2 (factor tree)');
  demo('multdiv_primefactors', 'G5, 24', 'G5', 2, { n: 24 }, 'Grade 5 · Primes to 100 · We Do 3 (factor tree)');


  // ---- 16. one-step word problems: multiply, share, group, how many needed (params.kind: mul, share, group, needed, full)
  // Hand-written story frames in Qatar settings (US spelling), with the numbers from the tier, so a practice page never
  // runs out of stories: 16 settings x 2 frames per kind. The answer box carries the unit (box: "[] dates").
  //   mul     Noor has 6 boxes. Each box has 4 dates. How many dates does Noor have in all?
  //   share   Noor shares 24 dates equally into 4 boxes. How many dates are in each box?
  //   group   Noor has 24 dates. Noor puts 4 dates in each box. How many boxes does Noor fill?
  //   needed  Noor has 26 dates. Each box holds 4 dates. How many boxes are needed for all the dates?   (rounds up)
  //   full    Noor has 26 dates. Each box holds 4 dates. How many full boxes can Noor make?             (rounds down)
  var SET = [
    ['box', 'boxes', 'date', 'dates'], ['bag', 'bags', 'orange', 'oranges'], ['pack', 'packs', 'pencil', 'pencils'],
    ['tray', 'trays', 'cookie', 'cookies'], ['basket', 'baskets', 'mango', 'mangoes'], ['jar', 'jars', 'candy', 'candies'],
    ['shelf', 'shelves', 'book', 'books'], ['crate', 'crates', 'melon', 'melons'], ['net', 'nets', 'ball', 'balls'],
    ['cup', 'cups', 'straw', 'straws'], ['row', 'rows', 'chair', 'chairs'], ['plate', 'plates', 'samosa', 'samosas'],
    ['carton', 'cartons', 'egg', 'eggs'], ['case', 'cases', 'bottle', 'bottles'], ['can', 'cans', 'crayon', 'crayons'], ['bag', 'bags', 'marble', 'marbles']];
  var PLACE_AT = ['at the souq', 'at school', 'at the park', 'at the Corniche', 'at Katara', 'at the desert camp', 'at the market', 'at the club'];
  function inn(s) { return ['shelf', 'plate', 'tray'].indexOf(s[0]) >= 0 ? 'on' : 'in'; }   // on each shelf, in each box
  // every story starts with the name (the strand checker's rule); 2 frames per kind
  var FRAMES = {
    mul: [
      function (s, n, a, b) { return n + ' has ' + a + ' ' + s[1] + '. Each ' + s[0] + ' has ' + b + ' ' + s[3] + '. How many ' + s[3] + ' does ' + n + ' have in all?'; },
      function (s, n, a, b, at) { return n + ' sees ' + a + ' ' + s[1] + ' ' + at + '. Each ' + s[0] + ' has ' + b + ' ' + s[3] + '. How many ' + s[3] + ' are there in all?'; }],
    share: [
      function (s, n, a, b) { return n + ' shares ' + a + ' ' + s[3] + ' equally into ' + b + ' ' + s[1] + '. How many ' + s[3] + ' are ' + inn(s) + ' each ' + s[0] + '?'; },
      function (s, n, a, b, at) { return n + ' has ' + a + ' ' + s[3] + ' ' + at + '. ' + n + ' puts them equally into ' + b + ' ' + s[1] + '. How many ' + s[3] + ' are ' + inn(s) + ' each ' + s[0] + '?'; }],
    group: [
      function (s, n, a, b) { return n + ' has ' + a + ' ' + s[3] + '. ' + n + ' puts ' + b + ' ' + s[3] + ' ' + inn(s) + ' each ' + s[0] + '. How many ' + s[1] + ' does ' + n + ' fill?'; },
      function (s, n, a, b, at) { return n + ' sees ' + a + ' ' + s[3] + ' ' + at + '. Each ' + s[0] + ' has ' + b + ' ' + s[3] + '. How many ' + s[1] + ' are there?'; }],
    needed: [
      function (s, n, a, b) { return n + ' has ' + a + ' ' + s[3] + '. Each ' + s[0] + ' holds ' + b + ' ' + s[3] + '. How many ' + s[1] + ' are needed for all the ' + s[3] + '?'; },
      function (s, n, a, b, at) { return n + ' has ' + a + ' ' + s[3] + ' ' + at + '. ' + n + ' puts ' + b + ' ' + s[3] + ' ' + inn(s) + ' each ' + s[0] + '. How many ' + s[1] + ' does ' + n + ' need for all the ' + s[3] + '?'; }],
    full: [
      function (s, n, a, b) { return n + ' has ' + a + ' ' + s[3] + '. Each ' + s[0] + ' holds ' + b + ' ' + s[3] + '. How many full ' + s[1] + ' can ' + n + ' make?'; },
      function (s, n, a, b, at) { return n + ' has ' + a + ' ' + s[3] + ' ' + at + '. ' + n + ' puts ' + b + ' ' + s[3] + ' ' + inn(s) + ' each ' + s[0] + '. How many ' + s[1] + ' are full?'; }]
  };
  // tiers: q is the number of groups (or the share), b the group size; f = tables 2, 5 and 10 only
  var STORY_TIERS = [
    { k: 'f25', qlo: 2, qhi: 10, blo: 2, bhi: 10, f: 1, g: ['G2', 'G3'] }, { k: 'fact', qlo: 3, qhi: 12, blo: 3, bhi: 12, g: ['G2', 'G3', 'G4', 'G5'] },
    { k: '2d1d', qlo: 13, qhi: 99, blo: 3, bhi: 9, g: ['G2', 'G3', 'G4', 'G5'] }, { k: '3d1d', qlo: 100, qhi: 999, blo: 3, bhi: 9, g: ['G3', 'G4', 'G5'] },
    { k: '2d2d', qlo: 13, qhi: 60, blo: 13, bhi: 40, g: ['G4', 'G5'] }];
  D.multdiv_story = {
    label: 'Word problem: multiply or divide (one step)', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) {
      return STORY_TIERS.filter(function (t) { return t.g.indexOf(P.grade) >= 0; });
    },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var kind = P.kind || 'mul';
      for (var tries = 0; tries < 400; tries++) {
        var q = ri(r, t.qlo, t.qhi), b = ri(r, t.blo, t.bhi);
        if (t.f && [2, 5, 10].indexOf(b) < 0) continue;
        if (!t.f && t.k === 'fact' && ([2, 5, 10].indexOf(b) >= 0 || [2, 5, 10].indexOf(q) >= 0)) continue;
        if (q === b || (kind === 'needed' && q + 1 === b)) continue;
        var rem = kind === 'needed' || kind === 'full' ? ri(r, 1, b - 1) : 0;
        return { kind: kind, q: q, b: b, rem: rem, set: ri(r, 0, SET.length - 1), fr: ri(r, 0, 1), at: ri(r, 0, PLACE_AT.length - 1), name: storyName(r) };
      }
      throw new Error('multdiv_story: no numbers');
    },
    build: function (v) {
      var s = SET[v.set], n = v.name, q = v.q, b = v.b, tot = q * b + v.rem, text, ans, steps, unit, mistake;
      var swap = v.kind === 'mul' && v.fr === 0;
      if (v.kind === 'mul') {
        text = FRAMES.mul[v.fr](s, n, fmt(q), fmt(b), PLACE_AT[v.at]); ans = q * b; unit = s[3];
        steps = [{ text: fmt(q) + ' groups of ' + fmt(b) + '. Multiply.', change: fmt(q) + ' × ' + fmt(b), say: 'Equal groups: we multiply.' },
          { text: 'Work it out.', change: fmt(q) + ' × ' + fmt(b) + ' = ' + fmt(ans), say: 'Multiply the numbers.' },
          { text: 'Write the answer with its unit.', change: fmt(ans) + ' ' + unit, say: 'There are ' + fmt(ans) + ' ' + unit + '.' }];
        mistake = fmt(q + b) + ' = added, not multiplied.';
      } else if (v.kind === 'share' || v.kind === 'group') {
        var size = v.kind === 'share' ? q : b, parts = v.kind === 'share' ? b : q;
        text = FRAMES[v.kind][v.fr](s, n, fmt(tot), fmt(v.kind === 'share' ? b : b), PLACE_AT[v.at]);
        ans = v.kind === 'share' ? q : q; unit = v.kind === 'share' ? s[3] : s[1];
        steps = [{ text: v.kind === 'share' ? 'Share ' + fmt(tot) + ' into ' + fmt(b) + ' equal groups.' : 'How many groups of ' + fmt(b) + ' in ' + fmt(tot) + '?', change: fmt(tot) + ' ÷ ' + fmt(b), say: 'Equal groups: we divide.' },
          { text: 'Work it out.', change: fmt(tot) + ' ÷ ' + fmt(b) + ' = ' + fmt(ans), say: 'Check: ' + fmt(ans) + ' × ' + fmt(b) + ' = ' + fmt(tot) + '.' },
          { text: 'Write the answer with its unit.', change: fmt(ans) + ' ' + unit, say: 'The answer is ' + fmt(ans) + ' ' + unit + '.' }];
        mistake = fmt(tot - b) + ' = subtracted, not divided.';
        void size; void parts; void swap;
      } else {
        var up = v.kind === 'needed';
        text = FRAMES[v.kind][v.fr](s, n, fmt(tot), fmt(b), PLACE_AT[v.at]); ans = up ? q + 1 : q; unit = s[1];
        steps = [{ text: 'How many groups of ' + fmt(b) + ' in ' + fmt(tot) + '?', change: fmt(tot) + ' ÷ ' + fmt(b) + ' = ' + fmt(q) + ' r ' + v.rem, say: 'Divide. There is a remainder.' },
          { text: up ? 'The ' + v.rem + ' left need one more ' + s[0] + '.' : 'The ' + v.rem + ' left do not fill a ' + s[0] + '.', change: up ? fmt(q) + ' + 1 = ' + fmt(ans) : fmt(q) + ' full ' + s[1], say: up ? 'Every one needs a place, so add 1.' : 'Only count the full ones.' },
          { text: 'Write the answer with its unit.', change: fmt(ans) + ' ' + unit, say: 'The answer is ' + fmt(ans) + ' ' + unit + '.' }];
        mistake = up ? fmt(q) + ' = forgot the ' + v.rem + ' left over.' : fmt(q + 1) + ' = counted the part-full ' + s[0] + ' too.';
      }
      var sent = text.match(/[^.?]+[.?]/g).map(function (x) { return x.trim(); });
      return {
        story: sent.slice(0, -1).join(' '), prompt: sent[sent.length - 1], frame: '[] ' + unit, picture: '', ans: [fmt(ans)], steps: steps,
        mistake: mistake, meta: { kind: v.kind, q: q, b: b, rem: v.rem }
      };
    }
  };

  // ======================================================================== ROUND 4 (Dec 18): the four new kinds
  // Tiny checks (multdiv_claim, multdiv_fairpic), Draw it (multdiv_pkdraw), Circle the picture / the number
  // (multdiv_fairpic pick, multdiv_pkgroup, multdiv_oddeven) and Circle all with a fixed count (multdiv_circleall).
  // Solvers: lessons/regen/strands/multdiv4_test.js. Params from the lesson's words: multdiv_params.py ROUND4.
  var TF4 = ['True', 'False'], YN4 = ['Yes', 'No'], yn4 = ['yes', 'no'], AG4 = ['Agree', 'Disagree'];
  function cap4(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function isPrime4(n) { if (n < 2) return false; for (var d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
  function fill4(t, o) { return t.replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? String(o[k]) : m; }); }
  function digitsNoCarry4(a, b) { var s = String(a), out = 0; for (var i = 0; i < s.length; i++) out = out * 10 + (i ? (Number(s[i]) * b) % 10 : Number(s[i]) * b); return out; }
  function carries4(a, b) { var x = a, c = 0; while (x > 0) { if ((x % 10) * b + c >= 10) return true; x = Math.floor(x / 10); } return false; }

  // ---- things to draw: the lessons' own objects (regen.js drawObj, data-obj="kind") and a few PK extras
  var EXTRA4 = {
    button: { one: 'button', many: 'buttons', draw: function (x, y, s) { var R = s * 0.4, h = R * 0.32; return '<g data-obj="button"><circle cx="' + x + '" cy="' + y + '" r="' + R + '" fill="#2f86d6" stroke="#222" stroke-width="1.5"/>' + [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(function (q) { return '<circle cx="' + (x + q[0] * h) + '" cy="' + (y + q[1] * h) + '" r="' + (R * 0.13) + '" fill="#fff"/>'; }).join('') + '</g>'; } },
    raisin: { one: 'raisin', many: 'raisins', draw: function (x, y, s) { return '<g data-obj="raisin"><ellipse cx="' + x + '" cy="' + y + '" rx="' + s * 0.3 + '" ry="' + s * 0.22 + '" fill="#5b3a29" stroke="#222" stroke-width="1.3"/></g>'; } },
    seed: { one: 'seed', many: 'seeds', draw: function (x, y, s) { return '<g data-obj="seed"><ellipse cx="' + x + '" cy="' + y + '" rx="' + s * 0.22 + '" ry="' + s * 0.32 + '" fill="#c99a3b" stroke="#222" stroke-width="1.3"/></g>'; } },
    coin: { one: 'coin', many: 'coins', draw: function (x, y, s) { return '<g data-obj="coin"><circle cx="' + x + '" cy="' + y + '" r="' + s * 0.4 + '" fill="#f2c300" stroke="#8a6d00" stroke-width="2"/><circle cx="' + x + '" cy="' + y + '" r="' + s * 0.27 + '" fill="none" stroke="#8a6d00" stroke-width="1.3"/></g>'; } },
    cake: { one: 'cake', many: 'cakes', draw: function (x, y, s) { var w = s * 0.74, h = s * 0.5; return '<g data-obj="cake"><rect x="' + (x - w / 2) + '" y="' + (y - h / 2) + '" width="' + w + '" height="' + h + '" rx="5" fill="#f6c6d8" stroke="#222" stroke-width="1.5"/><rect x="' + (x - w / 2) + '" y="' + (y - h / 2) + '" width="' + w + '" height="' + h * 0.35 + '" rx="5" fill="#fff" stroke="#222" stroke-width="1.2"/></g>'; } }
  };
  function thing4(kind, x, y, s) {
    if (EXTRA4[kind]) return EXTRA4[kind].draw(x, y, s);
    var o = Regen.drawObj(kind, x, y, s);
    return /data-obj=/.test(o) ? o : '<g data-obj="' + kind + '">' + o + '</g>';
  }
  function noun4(kind, n) { return EXTRA4[kind] ? (n === 1 ? EXTRA4[kind].one : EXTRA4[kind].many) : Regen.objNoun(kind, n); }
  // a row (or rows) of n things, s across, starting at (x0, y0); returns { body, w, h }
  function thingRows4(kind, n, per, s, x0, y0) {
    var body = '', rows = Math.ceil(n / per);
    for (var i = 0; i < n; i++) body += thing4(kind, x0 + (i % per) * s + s / 2, y0 + Math.floor(i / per) * s + s / 2, s);
    return { body: body, w: Math.min(n, per) * s, h: rows * s };
  }
  function plate4(cx, cy, R) {
    return '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + R + '" ry="' + R * 0.72 + '" fill="#fff" stroke="#222" stroke-width="3"/>' +
      '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + R * 0.7 + '" ry="' + R * 0.46 + '" fill="none" stroke="#999" stroke-width="1.6"/>';
  }
  function hoop4(cx, cy, R) { return '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + R + '" ry="' + R * 0.8 + '" fill="none" stroke="#2f86d6" stroke-width="3.5"/>'; }
  // m things inside a plate or hoop centered at (cx, cy), radius R
  function inside4(kind, m, cx, cy, R, s) {
    var per = m <= 3 ? m : m <= 4 ? 2 : m <= 6 ? 3 : m <= 8 ? 4 : 5, rows = Math.ceil(m / per), body = '';
    for (var i = 0; i < m; i++) {
      var row = Math.floor(i / per), inRow = row === rows - 1 ? m - row * per : per, col = i % per;
      body += thing4(kind, cx + (col - (inRow - 1) / 2) * s, cy + (row - (rows - 1) / 2) * s * 0.92, s);
    }
    return body;
  }
  function plateR4(m) { return m <= 2 ? 50 : m <= 4 ? 58 : m <= 6 ? 70 : m <= 8 ? 82 : 96; }
  function sizeIn4(m) { return m <= 4 ? 36 : m <= 6 ? 32 : m <= 8 ? 30 : 28; }

  // ---- 34. Tiny checks: one claim, True or False (Yes or No, Agree or Disagree), the right fact in the key.
  // params.kind: zero (× 0 and × 1), mul, div, half, double, even, multiple, factor, factors3 (3 numbers are factors of n),
  // prime, rem (a ÷ b = q r R), allmult (All multiples of a are multiples of b; params.phrase 'div': divisible by).
  // params.ask: tf (Circle True or False.), yesno (Is Tiny right?), correct (Is Tiny correct?), agree. params.who: tiny | name.
  // A false claim is a real mistake of its kind; true and false are about even by the seed.
  var CL_TIERS = {
    zero: [{ c: 0, lo: 2, hi: 12 }, { c: 1, lo: 13, hi: 99 }, { c: 2, lo: 100, hi: 9999 }],
    mul: [{ c: 0, k: 'f25' }, { c: 1, k: 'fact' }, { c: 2, k: '2d1d' }, { c: 3, k: '3d1d' }, { c: 4, k: '4d1d' }, { c: 5, k: '2d2d' }],
    div: [{ c: 0, k: 'fact' }, { c: 1, k: '2d1d' }, { c: 2, k: '3d1d' }, { c: 3, k: '4d1d' }, { c: 4, k: '3d2d' }, { c: 5, k: '4d2d' }],
    half: [{ c: 0, lo: 2, hi: 5 }, { c: 1, lo: 6, hi: 10 }, { c: 2, lo: 11, hi: 24 }, { c: 3, lo: 25, hi: 49 }],
    double: [{ c: 0, lo: 2, hi: 5 }, { c: 1, lo: 6, hi: 10 }, { c: 2, lo: 11, hi: 24 }, { c: 3, lo: 25, hi: 49 }],
    even: [{ c: 0, lo: 3, hi: 20 }, { c: 1, lo: 21, hi: 99 }, { c: 2, lo: 100, hi: 999 }],
    multiple: [{ c: 0, ms: [2, 5, 10] }, { c: 1, ms: [3, 4] }, { c: 2, ms: [6, 7, 8, 9] }, { c: 3, ms: [11, 12] }],
    factor: [{ c: 0, lo: 6, hi: 20 }, { c: 1, lo: 21, hi: 50 }, { c: 2, lo: 51, hi: 100 }],
    factors3: [{ c: 0, lo: 6, hi: 12 }, { c: 1, lo: 13, hi: 30 }, { c: 2, lo: 31, hi: 60 }],
    prime: [{ c: 0, lo: 2, hi: 20 }, { c: 1, lo: 21, hi: 50 }, { c: 2, lo: 51, hi: 99 }],
    rem: [{ c: 0, k: '2d1d' }, { c: 1, k: '3d1d' }, { c: 2, k: '4d1d' }, { c: 3, k: '3d2d' }],
    allmult: [{ c: 0, pairs: [[10, 5], [10, 2], [4, 2], [5, 10], [2, 10], [2, 4]] }, { c: 1, pairs: [[6, 3], [9, 3], [8, 4], [6, 2], [3, 6], [3, 9], [4, 8], [2, 6]] },
      { c: 2, pairs: [[12, 4], [12, 6], [15, 5], [18, 6], [4, 12], [6, 12], [5, 15], [6, 18]] }]
  };
  Object.keys(CL_TIERS).forEach(function (k) { CL_TIERS[k].forEach(function (t) { t.simple = 1; }); });
  var CL_DEF = { zero: 0, mul: 1, div: 1, half: 1, double: 0, even: 0, multiple: 1, factor: 1, factors3: 0, prime: 1, rem: 1, allmult: 0 };
  // one claim: { s: the sentence, right: the right fact, work: the first step, why: the mistake (false claims) }
  function claimOf(kind, r, t, truth, P) {
    var a, b, q, R, n, m, x, sent, right, work, why;
    if (kind === 'zero') {
      a = ri(r, t.lo, t.hi); var f = pick(r, ['a×0', '0×a', 'a×1', '1×a']), one = f.indexOf('1') >= 0;
      var e = f === 'a×0' ? fmt(a) + ' × 0' : f === '0×a' ? '0 × ' + fmt(a) : f === 'a×1' ? fmt(a) + ' × 1' : '1 × ' + fmt(a), v = one ? a : 0, w = one ? a + 1 : a;
      return { s: e + ' = ' + fmt(truth ? v : w), right: e + ' = ' + fmt(v), work: one ? 'Times 1 does not change the number.' : 'Times 0 always makes 0.',
        why: one ? 'Added 1, not multiplied by 1.' : 'Thought times 0 leaves the number the same.' };
    }
    if (kind === 'mul') {
      for (var i = 0; i < 300; i++) {
        var wrong, wy;
        if (t.k === 'f25') { a = pick(r, [2, 5, 10]); b = ri(r, 2, 10); if (a === b) continue; wrong = a * (b + (r() < 0.5 ? 1 : -1)); wy = 'Used the next fact.'; }
        else if (t.k === 'fact') { a = ri(r, 3, 12); b = ri(r, 3, 12); if ([5, 10].indexOf(a) >= 0 || [5, 10].indexOf(b) >= 0) continue; wrong = a * (b + (r() < 0.5 ? 1 : -1)); wy = 'Used the next fact.'; }
        else if (t.k === '2d2d') { a = ri(r, 13, 99); b = ri(r, 13, 99); if (a % 10 === 0 || b % 10 === 0) continue; wrong = a * (b % 10) + a * Math.floor(b / 10); wy = 'Forgot the 0 when multiplying by the tens.'; }
        else {
          var lo = t.k === '2d1d' ? 13 : t.k === '3d1d' ? 100 : 1000; a = ri(r, lo, lo * 10 - 1); b = ri(r, 3, 9);
          if (a % 10 === 0 || !carries4(a, b)) continue; wrong = digitsNoCarry4(a, b); wy = 'Forgot to add the exchanged numbers.';
        }
        if (wrong === a * b || wrong <= 0) continue;
        if (r() < 0.5 && t.k !== '2d2d') { var s0 = a; a = b; b = s0; }
        var ex = fmt(a) + ' × ' + fmt(b);
        return { s: ex + ' = ' + fmt(truth ? a * b : wrong), right: ex + ' = ' + fmt(a * b), work: 'Work out ' + ex + '.', why: wy };
      }
      throw new Error('multdiv_claim mul');
    }
    if (kind === 'div') {
      for (var j = 0; j < 300; j++) {
        var bad, by;
        if (t.k === 'fact') { b = ri(r, 3, 11); q = ri(r, 2, 11); }
        else if (t.k === '2d1d') { b = ri(r, 3, 7); q = ri(r, 13, 33); }
        else if (t.k === '3d1d') { b = ri(r, 3, 9); q = ri(r, 12, 333); }
        else if (t.k === '4d1d') { b = ri(r, 3, 9); q = ri(r, 112, 3333); }
        else if (t.k === '3d2d') { b = ri(r, 12, 35); q = ri(r, 13, 60); }
        else { b = ri(r, 12, 45); q = ri(r, 25, 400); }
        a = b * q;
        var digits = t.k === '2d1d' ? [10, 99] : t.k === '3d1d' || t.k === '3d2d' ? [100, 999] : t.k === '4d1d' || t.k === '4d2d' ? [1000, 9999] : [6, 121];
        if (a < digits[0] || a > digits[1] || b === 10) continue;
        if (/[1-9]0+[1-9]/.test(String(q)) && b < 10) { bad = Number(String(q).replace(/0/g, '')); by = 'Left out the 0 in the answer.'; }
        else { bad = q + (r() < 0.5 ? 1 : -1); by = 'Counted one group too ' + (bad > q ? 'many.' : 'few.'); }
        if (bad === q || bad <= 0) continue;
        var dx = fmt(a) + ' ÷ ' + fmt(b);
        return { s: dx + ' = ' + fmt(truth ? q : bad), right: dx + ' = ' + fmt(q), work: 'Work out ' + dx + '.', why: by };
      }
      throw new Error('multdiv_claim div');
    }
    if (kind === 'half') {
      n = ri(r, t.lo, t.hi); m = 2 * n; x = m - 2 === n ? n + 1 : m - 2;
      return { s: 'Half of ' + m + ' is ' + (truth ? n : x), right: 'Half of ' + m + ' is ' + n, work: 'Share ' + m + ' into 2 equal groups.', why: x === m - 2 ? 'Took away 2, not half.' : 'Counted one too many.' };
    }
    if (kind === 'double') {
      n = ri(r, t.lo, t.hi); x = n + 1;
      return { s: 'Double ' + n + ' is ' + (truth ? 2 * n : x), right: 'Double ' + n + ' is ' + 2 * n, work: 'Add ' + n + ' and ' + n + '.', why: 'Added 1, not ' + n + '.' };
    }
    if (kind === 'even') {
      for (var k = 0; k < 200; k++) {
        n = ri(r, t.lo, t.hi); var tens = Math.floor(n / 10) % 10;
        if (n >= 10 && tens % 2 === n % 2) continue;      // the tens digit tells the other story (the real mistake)
        var isE = n % 2 === 0, says = truth ? isE : !isE, d = n % 10;
        return { s: fmt(n) + ' is ' + (says ? 'even' : 'odd'), right: fmt(n) + ' is ' + (isE ? 'even' : 'odd'), work: 'Look at the ones digit: ' + d + '.',
          why: n >= 10 ? 'Looked at the tens digit, not the ones digit.' : 'Did not make pairs.' };
      }
    }
    if (kind === 'multiple') {
      m = pick(r, t.ms); q = ri(r, m <= 5 ? 3 : 2, m <= 5 ? 19 : 12); n = m * q;
      var off = ri(r, 1, m - 1), nn = truth ? n : n + off;
      return { s: fmt(nn) + ' is a multiple of ' + m, right: truth ? fmt(n) + ' = ' + q + ' × ' + m : fmt(nn) + ' = ' + q + ' × ' + m + ' + ' + off,
        work: 'Is ' + fmt(nn) + ' in the ' + m + ' times table?', why: 'It is not in the ' + m + ' times table.' };
    }
    if (kind === 'factor') {
      for (var g = 0; g < 300; g++) {
        n = ri(r, t.lo, t.hi); var fs = factorsOf(n).filter(function (y) { return y > 1 && y < n; });
        if (!fs.length) continue;
        a = truth ? pick(r, fs) : ri(r, 2, Math.floor(n / 2)); if (!truth && n % a === 0) continue;
        return { s: a + ' is a factor of ' + n, right: n % a === 0 ? a + ' × ' + n / a + ' = ' + n : n + ' ÷ ' + a + ' has a remainder', work: 'Does ' + a + ' divide ' + n + ' exactly?', why: a + ' does not divide ' + n + ' exactly.' };
      }
    }
    if (kind === 'factors3') {
      for (var h = 0; h < 300; h++) {
        n = ri(r, t.lo, t.hi); var f3 = factorsOf(n);
        if (f3.length < 4) continue;
        var three = truth ? shuffle(r, f3.slice(1)).slice(0, 3).sort(function (u, w) { return u - w; }) : [2 * n, 3 * n, 4 * n];
        return { s: three[0] + ', ' + three[1] + ' and ' + three[2] + ' are factors of ' + n, right: 'The factors of ' + n + ' are ' + f3.join(', '),
          work: 'List the factors of ' + n + '.', why: 'Mixed up factors and multiples.' };
      }
    }
    if (kind === 'prime') {
      for (var p = 0; p < 300; p++) {
        n = ri(r, t.lo, t.hi); var pr = isPrime4(n);
        if (pr !== truth) continue;
        if (!truth && n % 2 === 0) continue;            // the real mistake: an odd number that is not prime
        var fd = 0; for (var d2 = 2; d2 < n; d2++) if (n % d2 === 0) { fd = d2; break; }
        return { s: n + ' is prime', right: pr ? n + ' has only 2 factors: 1 and ' + n : n === 1 ? '1 has only 1 factor' : n + ' = ' + fd + ' × ' + n / fd,
          work: 'Find the factors of ' + n + '.', why: 'Thought every odd number is prime.' };
      }
    }
    if (kind === 'rem') {
      for (var z = 0; z < 300; z++) {
        b = t.k === '3d2d' ? ri(r, 12, 25) : ri(r, 3, 9); R = ri(r, 1, b - 1);
        q = t.k === '2d1d' ? ri(r, 3, Math.floor((99 - R) / b)) : t.k === '3d2d' ? ri(r, 5, 60) : t.k === '3d1d' ? ri(r, 12, 300) : ri(r, 112, 3000);
        a = b * q + R;
        var lim = t.k === '2d1d' ? [10, 99] : t.k === '4d1d' ? [1000, 9999] : [100, 999];
        if (a < lim[0] || a > lim[1] || q < 2) continue;
        var dz = fmt(a) + ' ÷ ' + b;
        return { s: dz + ' = ' + fmt(truth ? q : q - 1) + ' r ' + (truth ? R : R + b), right: dz + ' = ' + fmt(q) + ' r ' + R, work: 'Work out ' + dz + '.', why: 'The remainder is bigger than ' + b + '.' };
      }
    }
    if (kind === 'allmult') {
      for (var y2 = 0; y2 < 50; y2++) {
        var pr2 = pick(r, t.pairs); a = pr2[0]; b = pr2[1];
        if ((a % b === 0) !== truth) continue;
        var dv = P.phrase === 'div';
        return { s: dv ? 'Every number divisible by ' + a + ' is divisible by ' + b : 'All multiples of ' + a + ' are multiples of ' + b,
          right: a % b === 0 ? a + ' = ' + a / b + ' × ' + b : a * (b % a === 0 ? 1 : 1) + ' is not a multiple of ' + b,
          work: 'Is ' + a + ' a multiple of ' + b + '?', why: a + ' is not a multiple of ' + b + '.' };
      }
    }
    throw new Error('multdiv_claim: no claim for ' + kind);
  }
  D.multdiv_claim = {
    label: 'Check the claim: True or False', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return CL_TIERS[P.kind] || CL_TIERS.mul; },
    defaultTier: function (P) { return CL_DEF[P.kind] != null ? CL_DEF[P.kind] : 1; },
    pick: function (r, t, P) {
      var truth = r() < 0.5, kind = CL_TIERS[P.kind] ? P.kind : 'mul';
      if (P.rows) {
        // True or False for each one: 3 claims of the kind, not all the same answer, no claim twice
        for (var tr = 0; tr < 200; tr++) {
          var ts = [r() < 0.5, r() < 0.5, r() < 0.5], cs = ts.map(function (x) { return claimOf(kind, r, t, x, P); });
          if (ts[0] === ts[1] && ts[1] === ts[2]) continue;
          if (cs[0].s === cs[1].s || cs[1].s === cs[2].s || cs[0].s === cs[2].s) continue;
          return { kind: kind, rows: cs.map(function (c, i) { return { s: c.s, right: c.right, why: c.why, truth: ts[i] }; }) };
        }
        throw new Error('multdiv_claim rows');
      }
      var c = claimOf(kind, r, t, truth, P);
      return { kind: kind, truth: truth, s: c.s, right: c.right, work: c.work, why: c.why, ctx: Math.floor(r() * 1e9) };
    },
    build: function (v, P) {
      if (v.rows) {
        return {
          prompt: 'Circle True or False.', picture: '', ans: v.rows.map(function (x) { return x.truth ? 'True' : 'False'; }),
          choices: { style: 'rows', items: TF4.slice(), rows: v.rows.map(function (x) { return { text: x.s + '.', right: x.truth ? 0 : 1, why: x.truth ? '' : x.why + ' ' + x.right + '.' }; }) },
          steps: [{ text: 'Check each sentence.', change: v.rows.map(function (x) { return x.right; }).join('; '), say: 'Work out each one first.' },
            { text: 'True if it matches. False if not.', change: v.rows.map(function (x) { return x.truth ? 'True' : 'False'; }).join(', '), say: 'Circle True or False each time.' }],
          mistake: v.rows.filter(function (x) { return !x.truth; }).map(function (x) { return x.s + ': ' + x.why + ' ' + x.right + '.'; }).join(' '),
          meta: { kind: v.kind }
        };
      }
      var name = P.who === 'name' ? storyName(mulberry(v.ctx || 1)) : P.who === 'none' ? '' : 'Tiny', ask = P.ask || 'tf';
      var items = ask === 'yesno' || ask === 'correct' ? YN4 : ask === 'agree' ? AG4 : TF4, right = v.truth ? 0 : 1, it = items[right];
      var why = ['', '']; why[1 - right] = v.truth ? 'Checking too fast: ' + v.right + '.' : v.why;
      var prompt = !name && ask !== 'tf' ? 'Is it right? Circle Yes or No.' : ask === 'yesno' ? 'Is ' + name + ' right? Circle Yes or No.' : ask === 'correct' ? 'Is ' + name + ' correct? Circle Yes or No.' : ask === 'agree' ? 'Circle Agree or Disagree.' : 'Circle True or False.';
      var last = ask === 'tf' || !name ? (v.truth ? 'So it is true.' : 'So it is false.') : ask === 'agree' ? (v.truth ? 'So we agree.' : 'So we disagree.') : (v.truth ? 'So ' + name + ' is right.' : 'So ' + name + ' is not right.');
      return {
        story: name ? name + ' says:' : '', frame: v.s + '.', prompt: prompt, picture: '', ans: [it], choices: { style: 'circle', items: items.slice(), right: right, why: why },
        steps: [{ text: v.work, change: v.right, say: 'Work it out first. Then compare.' },
          { text: name ? 'Compare with what ' + name + ' says.' : 'Compare with the sentence.', change: v.truth ? 'the same' : 'not the same', say: v.truth ? 'It matches.' : 'It does not match.' },
          { text: last, change: it, say: 'Circle ' + it + '.' }],
        mistake: v.truth ? it + '. ' + v.right + '.' : it + '. ' + v.right + '. ' + (name ? name + ': ' : '') + v.why,
        meta: { kind: v.kind, truth: v.truth }
      };
    }
  };

  // ---- 35. Fair or not (equal groups) in a picture: Yes or No, or circle the one fair picture (A, B, C).
  // params.ask: fair (Is it fair?), fairyes (Compare the plates. Circle yes if it is fair.), equal (Are the groups equal?),
  // double (Is it a double? Circle Yes or No.), same (The same? Circle yes or no.), parts (Are the 2 parts equal?),
  // pickfair (Circle the plates that are fair.), pickeq (Circle the equal groups.). params.obj: the lesson's things.
  // Tiers (c) by the most in one group: 2 or 3; 4 or 5 (2 apart when not fair); 6 to 8 (1 or 2 apart); 9 or 10 (1 apart).
  var FP_TIERS = [{ c: 0, lo: 2, hi: 3, d: [1, 2], simple: 1 }, { c: 1, lo: 4, hi: 5, d: [2, 3], simple: 1 }, { c: 2, lo: 6, hi: 8, d: [1, 2], simple: 1 }, { c: 3, lo: 9, hi: 10, d: [1, 1], simple: 1 }];
  var FP_ASK = {
    fair: 'Is it fair?', fairyes: 'Compare the plates. Circle yes if it is fair.', equal: 'Are the groups equal?', double: 'Is it a double? Circle Yes or No.',
    same: 'The same? Circle yes or no.', parts: 'Are the 2 parts equal?', pickfair: 'Circle the plates that are fair.', pickeq: 'Circle the equal groups.'
  };
  function fpPair(r, t, fair) {
    var big = ri(r, t.lo, t.hi);
    if (fair) return [big, big];
    var d = ri(r, t.d[0], t.d[1]); if (big - d < 1) d = big - 1;
    return r() < 0.5 ? [big, big - d] : [big - d, big];
  }
  // two plates (or hoops) side by side at (x0, y0); returns { body, w, h }
  function fpTwo(pair, obj, hoop, x0, y0) {
    var m = Math.max(pair[0], pair[1]), R = plateR4(m), s = sizeIn4(m), body = '', gap = 28;
    pair.forEach(function (k, i) {
      var cx = x0 + R + i * (2 * R + gap), cy = y0 + R * 0.8;
      body += '<g data-part="g' + i + '">' + (hoop ? hoop4(cx, cy, R) : plate4(cx, cy, R)) + inside4(obj, k, cx, cy, R, s) + '</g>';
    });
    return { body: body, w: 4 * R + gap, h: 1.6 * R };
  }
  D.multdiv_fairpic = {
    label: 'Fair or not: equal groups in a picture', grades: ['PK', 'K', 'G1', 'G2'],
    defaults: { PK: 1, K: 1, G1: 2, G2: 2 },
    tiers: function () { return FP_TIERS; },
    pick: function (r, t, P) {
      var pickForm = /^pick/.test(P.ask || ''), objs = P.obj ? [P.obj] : ['counter', 'cookie', 'apple', 'strawberry', 'shell'];
      var obj = pick(r, objs);
      if (!pickForm) { var fair = r() < 0.5; return { pairs: [fpPair(r, t, fair)], right: fair ? 0 : 1, obj: obj }; }
      var right = ri(r, 0, 2), pairs = [];
      for (var i = 0; i < 3; i++) pairs.push(fpPair(r, t, i === right));
      return { pairs: pairs, right: right, obj: obj };
    },
    build: function (v, P) {
      var ask = FP_ASK[P.ask] ? P.ask : 'fair', hoop = ['equal', 'parts', 'pickeq', 'double'].indexOf(ask) >= 0, nounG = hoop ? 'group' : 'plate';
      if (!/^pick/.test(ask)) {
        var p2 = v.pairs[0], two = fpTwo(p2, v.obj, hoop, 6, 6), lower = ask === 'fairyes' || ask === 'same', items = lower ? yn4 : YN4;
        var fairT = p2[0] === p2[1], it = items[v.right], why = ['', ''];
        why[1 - v.right] = fairT ? 'Did not count both ' + nounG + 's.' : 'One ' + nounG + ' has more.';
        var word = ask === 'double' ? (fairT ? 'It is a double.' : 'It is not a double.') : hoop ? (fairT ? 'The groups are equal.' : 'The groups are not equal.') : (fairT ? 'It is fair.' : 'It is not fair.');
        return {
          prompt: FP_ASK[ask], picture: svgWrap(two.w + 12, two.h + 12, two.body, 'two ' + nounG + 's'), ans: [it],
          choices: { style: 'circle', items: items.slice(), right: v.right, why: why },
          steps: [{ text: 'Count the first ' + nounG + '.', change: String(p2[0]), say: 'There are ' + p2[0] + ' on the first ' + nounG + '.' },
            { text: 'Count the other ' + nounG + '.', change: String(p2[1]), say: 'There are ' + p2[1] + ' on the other ' + nounG + '.' },
            { text: word, change: it, say: (fairT ? 'They are the same. ' : 'They are not the same. ') + 'Circle ' + it + '.' }],
          mistake: it + '. ' + p2[0] + ' and ' + p2[1] + (fairT ? ' are the same.' : ' are not the same.'), meta: { max: Math.max(p2[0], p2[1]) }
        };
      }
      // pick: three pictures A, B, C, one above the other; the key loops the right one
      var body = '', y = 4, W = 0, boxes = [];
      v.pairs.forEach(function (pr, i) {
        var tw = fpTwo(pr, v.obj, hoop, 64, y);
        body += '<g data-part="opt' + i + '">' + tw.body + '</g>' + T(26, y + tw.h / 2 + 12, 'ABC'[i], 34, 'fill="#2f86d6"');
        boxes.push([2, y - 2, tw.w + 70, tw.h + 4]); W = Math.max(W, tw.w + 72); y += tw.h + 18;
      });
      var pic = svgWrap(W, y, body, 'three pictures'), rb = boxes[v.right];
      var key = svgWrap(W, y, body + '<rect data-key="1" x="' + rb[0] + '" y="' + rb[1] + '" width="' + rb[2] + '" height="' + rb[3] + '" rx="18" fill="none" stroke="#d62828" stroke-width="5"/>', 'three pictures');
      var L = 'ABC'[v.right], whyP = v.pairs.map(function (pr, i) { return i === v.right ? '' : pr[0] + ' and ' + pr[1] + ' are not the same'; });
      return {
        prompt: FP_ASK[ask], picture: pic, ans: [L], choices: { style: 'picture', items: ['A', 'B', 'C'], right: v.right, why: whyP },
        steps: [{ text: 'Count each ' + nounG + ' in A, B and C.', change: v.pairs.map(function (pr, i) { return 'ABC'[i] + ': ' + pr[0] + ' and ' + pr[1]; }).join(', '), say: 'Count carefully.' },
          { text: 'Find the ' + nounG + 's that are the same.', change: v.pairs[v.right][0] + ' and ' + v.pairs[v.right][1], say: 'Equal means the same number.' },
          { text: 'Circle it.', change: L, say: 'Circle ' + L + '.' }],
        mistake: '', meta: { keyPicture: key, max: Math.max.apply(null, v.pairs.map(function (pr) { return Math.max(pr[0], pr[1]); })) }
      };
    }
  };

  // ---- 36. Draw it: share things between plates (teddies, groups). The engine draws the things and the EMPTY plates;
  // the student draws. The key picture (meta.keyPicture) shows the things on the plates. params.form: between
  // (Share 8 cookies between 2 teddies. Draw them.), onplates (Share the 6 apples. Draw them on the 3 plates.), counters
  // (Draw the 4 counters on the 2 plates.), equal (G2: Share 12 counters into 3 equal groups. Draw them. There are 3 equal
  // groups of [].), put (G2: Put the 6 coins into 3 equal groups. Draw them. There are [] coins in each group.);
  // params.ask: draw (a drawing the teacher checks), circle (Circle how many each: 3 numbers), left (Circle the one left over).
  // params.holder: plates | teddies; params.obj: the lesson's things.
  // Tiers (c): 2 to 4 between 2; 6 to 10 between 2; 6 to 12 between 3 or 4; 14 to 20 between 2 to 5.
  var PD_TIERS = [{ c: 0, lo: 2, hi: 4, g: [2], simple: 1 }, { c: 1, lo: 5, hi: 11, g: [2], simple: 1 }, { c: 2, lo: 6, hi: 12, g: [3, 4], simple: 1 }, { c: 3, lo: 14, hi: 20, g: [2, 3, 4, 5], simple: 1 }];
  function teddy4(cx, y, R) {
    return '<g data-teddy="1"><circle cx="' + (cx - R * 0.75) + '" cy="' + (y - R * 0.8) + '" r="' + R * 0.38 + '" fill="#c58b4a" stroke="#222" stroke-width="1.5"/>' +
      '<circle cx="' + (cx + R * 0.75) + '" cy="' + (y - R * 0.8) + '" r="' + R * 0.38 + '" fill="#c58b4a" stroke="#222" stroke-width="1.5"/>' +
      '<circle cx="' + cx + '" cy="' + y + '" r="' + R + '" fill="#c58b4a" stroke="#222" stroke-width="2"/>' +
      '<circle cx="' + (cx - R * 0.35) + '" cy="' + (y - R * 0.2) + '" r="3" fill="#222"/><circle cx="' + (cx + R * 0.35) + '" cy="' + (y - R * 0.2) + '" r="3" fill="#222"/></g>';
  }
  // the things on top (or none, in the key) and g plates below (with each on every plate in the key; left over beside)
  function sharePic4(obj, n, g, holder, key, hoop) {
    var each = Math.floor(n / g), rem = n % g, s = n <= 10 ? 44 : 36, per = Math.min(n, 10), top = thingRows4(obj, n, per, s, 0, 0);
    var R = Math.max(plateR4(each) * 0.9, 48), gap = 22, pw = g * 2 * R + (g - 1) * gap, W = Math.max(top.w, pw) + 16, body = '';
    var ty = holder === 'teddies' ? 2.6 * R : 0, y0 = top.h + 30, cy = y0 + ty + R * 0.75;
    if (!key) body += '<g data-part="things" transform="translate(' + ((W - top.w) / 2) + ',6)">' + top.body + '</g>';
    var x0 = (W - pw) / 2;
    for (var i = 0; i < g; i++) {
      var cx = x0 + R + i * (2 * R + gap);
      if (holder === 'teddies') body += teddy4(cx, y0 + R * 1.1, R * 0.8);
      body += '<g data-part="h' + i + '">' + (hoop ? hoop4(cx, cy, R) : plate4(cx, cy, R)) + (key ? inside4(obj, each, cx, cy, R, Math.min(sizeIn4(each), R * 0.6)) : '') + '</g>';
    }
    var H = cy + R * 0.8 + 8;
    if (key && rem) {
      var lr = thingRows4(obj, rem, rem, s, 0, 0);
      body += '<g data-part="left" transform="translate(' + ((W - lr.w) / 2) + ',' + (H + 6) + ')">' + lr.body + '</g>' +
        '<ellipse data-key="1" cx="' + (W / 2) + '" cy="' + (H + 6 + s / 2) + '" rx="' + (lr.w / 2 + 14) + '" ry="' + (s / 2 + 10) + '" fill="none" stroke="#d62828" stroke-width="4"/>';
      H += s + 24;
    } else if (!key && rem) H += s + 24;
    return svgWrap(W, H, body, 'things to share and ' + holder);
  }
  D.multdiv_pkdraw = {
    label: 'Draw it: share between plates', grades: ['PK', 'K', 'G2'],
    defaults: { PK: 1, K: 1, G2: 2 },
    tiers: function () { return PD_TIERS; },
    pick: function (r, t, P) {
      var left = P.ask === 'left';
      for (var i = 0; i < 400; i++) {
        var g = pick(r, t.g), n = ri(r, t.lo, t.hi);
        if (left ? n % g === 0 || n < g : n % g !== 0) continue;
        if (P.ask === 'circle' && n / g === g) continue;
        if ((P.form === 'equal' || P.form === 'put') && n / g === g) continue;   // the answer is not the number of groups
        return { n: n, g: g, obj: P.obj || pick(r, ['cookie', 'apple', 'strawberry', 'date', 'shell']) };
      }
      throw new Error('multdiv_pkdraw');
    },
    build: function (v, P) {
      var form = P.form || 'between', holder = P.holder === 'teddies' ? 'teddies' : 'plates', g2 = form === 'equal' || form === 'put';
      var ask = g2 ? 'box' : (P.ask || 'draw'), n = v.n, g = v.g, each = Math.floor(n / g), rem = n % g, th = noun4(v.obj, n), hn = g2 ? 'groups' : holder;
      var prompt = form === 'onplates' ? 'Share the ' + n + ' ' + th + '. Draw them on the ' + g + ' plates.'
        : form === 'counters' ? 'Draw the ' + n + ' ' + th + ' on the ' + g + ' plates.'
          : form === 'equal' ? 'Share ' + n + ' ' + th + ' into ' + g + ' equal groups. Draw them.'
            : form === 'put' ? 'Put the ' + n + ' ' + th + ' into ' + g + ' equal groups. Draw them.'
              : 'Share ' + n + ' ' + th + ' between ' + g + ' ' + holder + '. ' + (ask === 'circle' ? 'Circle how many each.' : ask === 'left' ? 'Circle the one left over.' : 'Draw them.');
      if (ask === 'left' && rem > 1) prompt = prompt.replace('Circle the one left over.', 'Circle the ones left over.');
      var pic = sharePic4(v.obj, n, g, holder, false, g2), key = sharePic4(v.obj, n, g, holder, true, g2), one = holder === 'teddies' ? 'teddy' : 'plate';
      var steps = [{ text: 'Give one to each ' + (g2 ? 'group' : one) + '.', change: '1 each', say: 'One for you, one for you.' },
        { text: 'Keep going around.', change: each + ' each', say: 'Stop when there are not enough for every ' + (g2 ? 'group' : one) + '.' }];
      var core = { prompt: prompt, picture: pic, steps: steps, meta: { keyPicture: key, n: n, g: g, max: n } };
      if (ask === 'box') {
        core.frame = form === 'equal' ? 'There are ' + g + ' equal groups of [].' : 'There are [] ' + th + ' in each group.';
        core.ans = [String(each)];
        steps.push({ text: 'Count one group.', change: each + ' in each group', say: 'Each group has ' + each + '.' });
        core.mistake = n + ' = counted all of them, not one group.';
      } else if (ask === 'circle') {
        var its = [each, each + 1, n].filter(function (x, i, a) { return a.indexOf(x) === i; });
        if (its.length < 3) its = [Math.max(1, each - 1) === each ? each + 2 : each - 1, each, n].sort(function (a, b) { return a - b; });
        its.sort(function (a, b) { return a - b; });
        var whyC = its.map(function (x) { return x === each ? '' : x === n ? 'counted all of them, not one share' : x > each ? 'gave one too many' : 'gave one too few'; });
        core.ans = [String(each)]; core.choices = { style: 'circle', items: its.map(String), right: its.indexOf(each), why: whyC };
        steps.push({ text: 'Count one ' + one + '\'s share. Circle it.', change: String(each), say: 'Each ' + one + ' has ' + each + '. Circle ' + each + '.' });
        core.mistake = '';
      } else {
        core.ans = []; core.meta.check = 'teacher';
        core.meta.answerText = ask === 'left' ? rem + ' left over' : each + (one === 'teddy' ? ' for each ' : ' on each ') + one;
        core.meta.checkNote = 'Teacher check: ' + core.meta.answerText + (ask === 'left' ? ' (' + each + (one === 'teddy' ? ' for each ' : ' on each ') + one + ').' : '.');
        steps.push(ask === 'left' ? { text: 'Circle the left over.', change: core.meta.answerText, say: 'It is not fair to give it to one ' + one + '.' }
          : { text: 'Draw them on the plates.', change: core.meta.answerText, say: 'Each ' + one + ' has ' + each + '. It is fair.' });
        core.mistake = ask === 'left' ? 'Giving the left over to one ' + one + ': then it is not fair.' : 'Unequal plates: one plate has more.';
      }
      return core;
    }
  };

  // ---- 37. Grouping: make groups of k and count the groups (or the left over). The things are in the picture.
  // params.lead: the lesson's own words ({k} the group size, {n} the things, {t} the things' name); params.ask: count | left;
  // params.circ: the lesson circles the number (3 numbers to circle); params.unit: the box is "[] groups"; params.obj.
  // Tiers (c) by the number of things: 4 to 8; 9 to 12; 13 to 16; 17 to 20 (groups of 2 to 5, at least 2 groups).
  var PG_TIERS = [{ c: 0, lo: 4, hi: 8, ks: [2, 3], simple: 1 }, { c: 1, lo: 9, hi: 12, ks: [2, 3, 4], simple: 1 }, { c: 2, lo: 13, hi: 16, ks: [3, 4, 5], simple: 1 }, { c: 3, lo: 17, hi: 20, ks: [3, 4, 5], simple: 1 }];
  D.multdiv_pkgroup = {
    label: 'Make equal groups: how many groups?', grades: ['PK', 'K', 'G1', 'G2', 'G3'],
    defaults: { PK: 0, K: 1, G1: 1, G2: 1, G3: 1 },
    tiers: function () { return PG_TIERS; },
    pick: function (r, t, P) {
      var left = P.ask === 'left';
      for (var i = 0; i < 400; i++) {
        var k = pick(r, t.ks), n = ri(r, t.lo, t.hi), q = Math.floor(n / k);
        if (q < 2 || (left ? n % k === 0 : n % k !== 0) || q === k || n % k === k) continue;
        return { n: n, k: k, obj: P.obj || pick(r, ['counter', 'cube', 'sheep', 'cow', 'chick', 'shell']), per: n <= 10 ? n : Math.ceil(n / 2) };
      }
      throw new Error('multdiv_pkgroup');
    },
    build: function (v, P) {
      var n = v.n, k = v.k, q = Math.floor(n / k), rem = n % k, left = P.ask === 'left', ans = left ? rem : q, th = noun4(v.obj, n);
      var base = left ? 'Put the {t} in groups of {k}. How many are left over?' : 'Put the {t} in groups of {k}. How many groups?';
      var prompt = fill4(P.lead || base, { k: k, n: n, t: th });
      var s = n <= 10 ? 48 : 42, rows = thingRows4(v.obj, n, v.per, s, 6, 6);
      var core = {
        prompt: prompt, picture: svgWrap(rows.w + 12, rows.h + 12, rows.body, th), steps: [
          { text: 'Count ' + k + '. Draw a loop around them.', change: '1 group of ' + k, say: k + ' in a group.' },
          { text: 'Keep making groups of ' + k + '.', change: q + ' groups of ' + k + (rem ? ', ' + rem + ' left' : ''), say: rem ? 'There are not enough for one more group.' : 'None are left.' }],
        meta: { n: n, k: k, max: n }
      };
      if (P.circ) {
        var its = left ? [0, 1, 2, 3].filter(function (x) { return x < k; }).slice(0, 3) : [q - 1, q, q + 1];
        if (left && its.indexOf(rem) < 0) its = [rem - 1, rem, rem + 1].filter(function (x) { return x >= 0; });
        if (its.length < 2) its = [rem, rem + 1];
        var whyG = its.map(function (x) { return x === ans ? '' : left ? (x > ans ? 'counted one too many left' : 'counted one too few left') : (x > ans ? 'counted one group too many' : 'missed a group'); });
        core.ans = [String(ans)]; core.choices = { style: 'circle', items: its.map(String), right: its.indexOf(ans), why: whyG }; core.mistake = '';
        core.steps.push({ text: left ? 'Count the left over. Circle it.' : 'Count the groups. Circle the number.', change: String(ans), say: 'Circle ' + ans + '.' });
      } else {
        core.frame = P.unit ? '[] groups' : left ? '[] left over' : '[]'; core.ans = [String(ans)];
        core.steps.push({ text: left ? 'Count the ones left over.' : 'Count the groups.', change: left ? rem + ' left over' : q + ' groups', say: left ? rem + ' left over.' : 'There are ' + q + ' groups.' });
        core.mistake = left ? (q === rem ? n + ' = counted all the things, not the left over.' : q + ' = counted the groups, not the left over.') : n + ' = counted all the things, not the groups.';
      }
      return core;
    }
  };

  // ---- 38. Odd or even: circle odd or even (in the lesson's order). params.form: pic (PK: the counters are in the
  // picture), num (G2: Is 15 odd or even? with the pairs drawn up to 20), rows (Circle odd or even. 3 lines);
  // params.lead: the lesson's own words ({n}); params.order: 'eo' (even first, "Circle even or odd.").
  // Tiers (c): 2 to 5; 6 to 10; 11 to 20; 21 to 99; 100 to 999 (num and rows; PK stops at 20).
  var OE_TIERS = [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 10, simple: 1 }, { c: 2, lo: 11, hi: 20, simple: 1 }, { c: 3, lo: 21, hi: 99, simple: 1 }, { c: 4, lo: 100, hi: 999, simple: 1 }];
  function pairsPic4(n) {
    var s = 46, body = '', cols = Math.ceil(n / 2);
    for (var i = 0; i < n; i++) body += thing4('counter', 8 + Math.floor(i / 2) * s + s / 2, 8 + (i % 2) * s + s / 2, s);
    return svgWrap(cols * s + 16, 2 * s + 16, body, 'counters');
  }
  D.multdiv_oddeven = {
    label: 'Odd or even', grades: ['PK', 'G2', 'G3'],
    defaults: { PK: 1, G2: 2, G3: 3 },
    tiers: function (P) { return P.form === 'pic' ? OE_TIERS.slice(0, 3) : OE_TIERS; },
    pick: function (r, t, P) {
      if (P.form === 'rows') {
        for (var i = 0; i < 200; i++) {
          var ns = [ri(r, t.lo, t.hi), ri(r, t.lo, t.hi), ri(r, t.lo, t.hi)];
          if (ns[0] === ns[1] || ns[1] === ns[2] || ns[0] === ns[2]) continue;
          var ev = ns.filter(function (x) { return x % 2 === 0; }).length;
          if (ev === 0 || ev === 3) continue;
          return { ns: ns };
        }
      }
      return { ns: [ri(r, t.lo, t.hi)] };
    },
    build: function (v, P) {
      var items = P.order === 'eo' ? ['even', 'odd'] : ['odd', 'even'], word = function (x) { return x % 2 ? 'odd' : 'even'; };
      if (P.form === 'rows') {
        return {
          prompt: 'Circle odd or even.', picture: '', ans: v.ns.map(word),
          choices: { style: 'rows', items: items, rows: v.ns.map(function (x) { var w = word(x), ri2 = items.indexOf(w); return { text: x + ' is', right: ri2, why: ri2 ? (x < 10 ? 'did not make pairs' : 'looked at the wrong digit') : '' }; }).map(function (row, i) { if (row.right > 0 && !row.why) row.why = 'mixed up odd and even'; return row; }) },
          steps: [{ text: 'Look at the ones digit of each number.', change: v.ns.map(function (x) { return x % 10; }).join(', '), say: '0, 2, 4, 6 and 8 are even.' },
            { text: 'Even numbers make pairs with none left.', change: v.ns.map(function (x) { return x + ' ' + word(x); }).join(', '), say: '1, 3, 5, 7 and 9 are odd.' },
            { text: 'Circle odd or even each time.', change: v.ns.map(word).join(', '), say: 'Circle the word.' }],
          mistake: Math.max.apply(null, v.ns) < 10 ? 'Mixing up odd and even: odd numbers have 1 left over.' : 'Looking at the tens digit, not the ones digit.', meta: { max: Math.max.apply(null, v.ns) }
        };
      }
      var n = v.ns[0], w = word(n), right = items.indexOf(w), why = ['', '']; why[1 - right] = n % 2 ? 'one is left over, so it is not even' : 'no one is left over, so it is not odd';
      var pic = P.form === 'pic' || n <= 20 ? (P.form === 'pic' ? (function () { var rw = thingRows4('counter', n, Math.min(n, 10), 46, 6, 6); return svgWrap(rw.w + 12, rw.h + 12, rw.body, 'counters'); })() : pairsPic4(n)) : '';
      var base = P.form === 'pic' ? 'Count all the counters. Circle ' + items[0] + ' or ' + items[1] + '.' : 'Is ' + fmt(n) + ' odd or even?';
      var prompt = fill4(P.lead || base, { n: fmt(n) });
      var pairs = Math.floor(n / 2);
      return {
        prompt: prompt, picture: pic, ans: [w], choices: { style: 'circle', items: items, right: right, why: why },
        steps: [n <= 20 ? { text: 'Make pairs.', change: pairs + (pairs === 1 ? ' pair' : ' pairs'), say: 'Put them 2 by 2.' } : { text: 'Look at the ones digit.', change: String(n % 10), say: 'The ones digit tells us.' },
          { text: n % 2 ? 'There is 1 left over.' : 'There are none left over.', change: n % 2 ? '1 left over' : '0 left over', say: n % 2 ? 'Odd numbers have 1 left over.' : 'Even numbers make pairs.' },
          { text: 'Circle ' + w + '.', change: w, say: fmt(n) + ' is ' + w + '.' }],
        mistake: '', meta: { n: n, max: n }
      };
    }
  };

  // ---- 39. Circle all (a fixed number right): multiples of m, factors of n, primes, divisible by m, even numbers.
  // Write-in, as the sorting family does (types/sort.js): the numbers big in the frame, and the student writes the right
  // ones smallest first; the prompt says how many. params.kind: multiple (m), factor (n), prime, divisible (m), even.
  var CA_TIERS = {
    multiple: [{ c: 0, ms: [2, 5, 10], hi: 99 }, { c: 1, ms: [3, 4], hi: 60 }, { c: 2, ms: [6, 7, 8, 9], hi: 108 }, { c: 3, ms: [11, 12], hi: 144 }],
    factor: [{ c: 0, lo: 8, hi: 20 }, { c: 1, lo: 21, hi: 50 }, { c: 2, lo: 51, hi: 100 }],
    prime: [{ c: 0, lo: 1, hi: 20 }, { c: 1, lo: 21, hi: 50 }, { c: 2, lo: 51, hi: 99 }],
    divisible: [{ c: 0, ms: [2, 5, 10], lo: 20, hi: 999 }, { c: 1, ms: [3, 9], lo: 30, hi: 999 }, { c: 2, ms: [4, 6], lo: 40, hi: 999 }],
    even: [{ c: 0, lo: 1, hi: 20 }, { c: 1, lo: 21, hi: 99 }, { c: 2, lo: 100, hi: 999 }]
  };
  Object.keys(CA_TIERS).forEach(function (k) { CA_TIERS[k].forEach(function (t) { t.simple = 1; }); });
  function uniq4(a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); }
  // one number that is shown but does not work, and why
  function caMistake(v) {
    var x = v.shown.filter(function (y) { return v.ans.indexOf(y) < 0; })[0], f = 2, why;
    if (v.kind === 'multiple') why = 'it is not in the ' + v.m + ' times table';
    else if (v.kind === 'factor') why = 'it does not divide ' + v.n + ' exactly';
    else if (v.kind === 'divisible') why = fmt(x) + ' ÷ ' + v.m + ' leaves ' + x % v.m + ' over';
    else if (v.kind === 'prime') { while (x > 1 && x % f) f++; why = x === 1 ? '1 has only 1 factor' : x + ' = ' + f + ' × ' + x / f; }
    else why = 'its ones digit is ' + x % 10 + ', so it is odd';
    return 'Circling ' + fmt(x) + ': ' + why + '.';
  }
  D.multdiv_circleall = {
    label: 'Circle all: multiples, factors, primes', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return CA_TIERS[P.kind] || CA_TIERS.multiple; },
    defaultTier: function (P) { return { multiple: 1, factor: 1, prime: 0, divisible: 1, even: 1 }[P.kind] || 1; },
    pick: function (r, t, P) {
      var kind = CA_TIERS[P.kind] ? P.kind : 'multiple';
      for (var tries = 0; tries < 400; tries++) {
        var m = t.ms ? (t.ms.indexOf(P.m) >= 0 ? P.m : pick(r, t.ms)) : 0, n = 0, good = [], bad = [], test, want = ri(r, 2, 3);
        if (kind === 'multiple') { test = function (x) { return x % m === 0; }; while (good.length < want) good.push(m * ri(r, 2, Math.floor(t.hi / m))); for (var i = 0; i < 12; i++) { var g0 = m * ri(r, 2, Math.floor(t.hi / m)); bad.push(g0 + ri(r, 1, Math.min(m - 1, 2)) * (r() < 0.5 ? -1 : 1)); bad.push(g0 % 10 + 10 * ri(r, 1, 9)); } }
        else if (kind === 'factor') { n = ri(r, t.lo, t.hi); var fs = factorsOf(n); if (fs.length < 4) continue; test = function (x) { return n % x === 0; }; want = Math.min(fs.length, ri(r, 3, 4)); good = shuffle(r, fs).slice(0, want); for (var j = 2; j <= n + 1; j++) if (n % j) bad.push(j); bad.push(2 * n); }
        else if (kind === 'prime') { test = isPrime4; for (var p = t.lo; p <= t.hi; p++) (isPrime4(p) ? good : bad).push(p); good = shuffle(r, good).slice(0, want); bad = bad.filter(function (x) { return x === 1 || x % 2 === 1 || x === t.hi; }); }
        else if (kind === 'divisible') { test = function (x) { return x % m === 0; }; while (good.length < want) good.push(m * ri(r, Math.ceil(t.lo / m), Math.floor(t.hi / m))); for (var d = 0; d < 12; d++) bad.push(ri(r, t.lo, t.hi)); }
        else { test = function (x) { return x % 2 === 0; }; while (good.length < want + 1) good.push(2 * ri(r, Math.ceil(t.lo / 2), Math.floor(t.hi / 2))); want = good.length; for (var e = 0; e < 12; e++) bad.push(2 * ri(r, Math.ceil(t.lo / 2), Math.floor(t.hi / 2)) + 1); }
        good = uniq4(good); bad = uniq4(bad.filter(function (x) { return x > 0 && !test(x) && good.indexOf(x) < 0 && (t.lo == null || (x >= t.lo && x <= t.hi) || kind === 'factor'); }));
        if (good.length !== want || bad.length < 3) continue;
        var shown = good.concat(shuffle(r, bad).slice(0, 6 - want));
        if (shown.length !== 6) continue;
        var ans = good.slice().sort(function (a, b) { return a - b; }), joined = ans.map(fmt).join(' ');
        for (var s2 = 0; s2 < 40; s2++) { shown = shuffle(r, shown); if (shown.map(fmt).join(' ').indexOf(joined) < 0) break; }
        if (shown.map(fmt).join(' ').indexOf(joined) >= 0) continue;
        return { kind: kind, m: m, n: n, shown: shown, ans: ans };
      }
      throw new Error('multdiv_circleall');
    },
    build: function (v) {
      var k = v.ans.length, what = v.kind === 'multiple' ? 'multiples of ' + v.m : v.kind === 'factor' ? 'factors of ' + v.n : v.kind === 'prime' ? 'prime numbers'
        : v.kind === 'divisible' ? 'numbers divisible by ' + v.m : 'even numbers';
      var rule = v.kind === 'multiple' ? 'Is it in the ' + v.m + ' times table?' : v.kind === 'divisible' ? 'Divide by ' + v.m + '. Is nothing left over?' : v.kind === 'factor' ? 'Does it divide ' + v.n + ' exactly?' : v.kind === 'prime' ? 'Does it have only 2 factors?' : 'Is the ones digit 0, 2, 4, 6 or 8?';
      return {
        prompt: 'Circle the ' + k + ' ' + what + '. Write them, smallest first.', frame: v.shown.map(fmt).join('     '), picture: '', ans: v.ans.map(fmt), join: ', ', leak: 'joined',
        steps: [{ text: 'Check each number.', change: rule, say: rule },
          { text: 'Circle the ' + k + ' that work.', change: v.ans.map(fmt).join(', '), say: 'These ' + k + ' work.' },
          { text: 'Write them, smallest first.', change: v.ans.map(fmt).join(', '), say: 'Smallest first.' }],
        mistake: caMistake(v), meta: { kind: v.kind, max: Math.max.apply(null, v.shown) }
      };
    }
  };
  // ------------------------------------------------------------------------ multdiv_lines (round 4b)
  // A frame of number lines with boxes. The lesson's frame is a template (P.tpl): letters are the lesson's numbers,
  // B is a box, " / " splits lines. P.cls gives each letter's size (level:e, the number is m x 10^e), P.cons the
  // lesson's own links between numbers (a*b=c, c*10=d, c+e=f), P.blk whether each box is whole (i) or a decimal (d).
  // A line with no full side that starts with a box carries the line above; "B + B = B" adds the two lines above.
  function gcd5(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a || 1; }
  function Q5(n, d) { d = d == null ? 1 : d; if (d < 0) { n = -n; d = -d; } var g = gcd5(n, d); return { n: n / g, d: d / g }; }
  function qadd5(a, b) { return Q5(a.n * b.d + b.n * a.d, a.d * b.d); }
  function qsub5(a, b) { return Q5(a.n * b.d - b.n * a.d, a.d * b.d); }
  function qmul5(a, b) { return Q5(a.n * b.n, a.d * b.d); }
  function qdiv5(a, b) { return b.n === 0 ? null : Q5(a.n * b.d, a.d * b.n); }
  function qeq5(a, b) { return !!a && !!b && a.n === b.n && a.d === b.d; }
  function qterm5(a) { var d = a.d; while (d % 2 === 0) d /= 2; while (d % 5 === 0) d /= 5; return d === 1 && a.d <= 10000; }
  function qnum5(s) { s = String(s).replace(/,/g, ''); var p = s.split('.'); var dp = p[1] ? p[1].length : 0; return Q5(Number(p[0] + (p[1] || '')), Math.pow(10, dp)); }
  function qstr5(a) {
    if (a.d === 1) return fmt(a.n);
    var dp = 0, f = 1; while (f % a.d && dp < 6) { f *= 10; dp++; }
    var s = (a.n / a.d).toFixed(dp).replace(/0+$/, '').replace(/\.$/, '');
    return Regen.kit.fmtDec ? Regen.kit.fmtDec(s) : s;
  }
  function qev5(seg) { // × ÷ before + −
    var terms = [], ops = [], cur = seg[0];
    for (var j = 1; j < seg.length; j += 2) {
      var o = seg[j], x = seg[j + 1];
      if (o === '×') cur = qmul5(cur, x); else if (o === '÷') { cur = qdiv5(cur, x); if (!cur) return null; }
      else { terms.push(cur); ops.push(o); cur = x; }
    }
    terms.push(cur);
    var v = terms[0];
    for (var k = 0; k < ops.length; k++) v = ops[k] === '+' ? qadd5(v, terms[k + 1]) : qsub5(v, terms[k + 1]);
    return v;
  }
  function qsolve5(seg, V) {
    function at(x) { return qev5(seg.map(function (t) { return t === 'B' ? x : t; })); }
    var a = at(Q5(0)), b = at(Q5(1)), c = at(Q5(2));
    if (a && b && c && qeq5(qsub5(b, a), qsub5(c, b)) && !qeq5(a, b)) return qdiv5(qsub5(V, a), qsub5(b, a));
    if (b && c && qeq5(qmul5(c, Q5(2)), b) && V.n !== 0) return qdiv5(b, V);
    return null;
  }
  // lines: [[seg, seg...], ...]; a seg is a list of Q / op / 'B'. Returns {boxes, vals, kinds} or null.
  function qlines5(lines) {
    var vals = [], boxes = [], kinds = [];
    for (var i = 0; i < lines.length; i++) {
      var segs = lines[i].map(function (s) { return s.slice(); });
      if (segs.length < 2) return null;
      if (segs.length === 2 && segs[0].length === 3 && segs[0][0] === 'B' && segs[0][2] === 'B' && (segs[0][1] === '+' || segs[0][1] === '−') && segs[1].length === 1 && segs[1][0] === 'B' && vals.length >= 2) {
        var r = segs[0][1] === '+' ? qadd5(vals[vals.length - 2], vals[vals.length - 1]) : qsub5(vals[vals.length - 2], vals[vals.length - 1]);
        if (r.n < 0) return null;
        boxes.push(vals[vals.length - 2], vals[vals.length - 1], r); vals.push(r); kinds.push('sum'); continue;
      }
      var hasB = function (s) { return s.indexOf('B') >= 0; }, kind = 'line';
      var full = segs.filter(function (s) { return !hasB(s); });
      if (!full.length && segs[0][0] === 'B' && vals.length) { segs[0][0] = vals[vals.length - 1]; boxes.push(vals[vals.length - 1]); kind = 'carry'; full = segs.filter(function (s) { return !hasB(s); }); }
      if (!full.length || segs.some(function (s) { return s.filter(function (t) { return t === 'B'; }).length > 1; })) return null;
      var V = qev5(full[0]);
      if (!V || V.n < 0 || full.some(function (s) { return !qeq5(qev5(s), V); })) return null;
      for (var k = 0; k < segs.length; k++) if (hasB(segs[k])) {
        var x = qsolve5(segs[k], V);
        if (!x || x.n < 0 || !qterm5(x)) return null;
        boxes.push(x);
      }
      vals.push(V); kinds.push(kind);
    }
    return { boxes: boxes, vals: vals, kinds: kinds };
  }
  function lvl5(q) { // the size level of m, where the number is m x 10^e and m does not end in 0
    var f = 1; while (f % q.d && f < 1e7) f *= 10;
    var m = q.n * f / q.d; while (m && m % 10 === 0) m /= 10;
    return m <= 1 ? -1 : m <= 5 ? 0 : m <= 9 ? 1 : m <= 12 ? 2 : m <= 99 ? 3 : m <= 999 ? 4 : m <= 9999 ? 5 : 6;
  }
  function e5(q) { // the power of ten: 320 is 32 x 10^1, 0.75 is 75 x 10^-2
    var e = 0, f = 1; while (f % q.d && e > -8) { f *= 10; e--; }
    var m = q.n * f / q.d; while (m && m % 10 === 0) { m /= 10; e++; }
    return e;
  }
  var LN_RANGE = [[2, 5], [6, 9], [11, 12], [13, 99], [100, 999], [1000, 9999], [10000, 99999]];
  var LN_DEF = {
    G1: { tpl: 'a × 2 = B / 2 × a = B', cls: 'a:1:0', cons: '', lead: 'Complete.', blk: 'ii' },
    G2: { tpl: 'a × 2 = B / a × 5 = B / a × 10 = B', cls: 'a:1:0', cons: '', lead: 'Complete.', blk: 'iii' },
    G3: { tpl: 'a × b = B / b × a = B / c ÷ a = B', cls: 'a:1:0,b:1:0,c:3:0', cons: 'a*b=c', lead: 'Complete.', blk: 'iii' },
    G4: { tpl: 'a × 100 = B / b ÷ 10 = B', cls: 'a:3:0,b:3:1', cons: 'a*10=b', lead: 'Complete.', blk: 'ii' },
    G5: { tpl: 'a ÷ 10 = B / a ÷ 100 = B / a ÷ 1000 = B', cls: 'a:4:0', cons: '', lead: 'Complete.', blk: 'ddd' }
  };
  function lnSpec5(P) {
    var S = P.tpl ? P : (LN_DEF[P.grade] || LN_DEF.G3);
    var key = JSON.stringify([S.tpl, S.cls, S.cons, S.blk, S.lead, S.dis, S.at, S.let, S.tf, S.off]);
    if (lnSpec5.cache[key]) return lnSpec5.cache[key];
    var vars = String(S.cls).split(',').filter(Boolean).map(function (c) { var p = c.split(':'); return { name: p[0], lv: +p[1], e: +p[2] }; });
    var cons = String(S.cons || '').split(';').filter(Boolean).map(function (c) { var m = /^([a-j]|[\d.]+)([*+-])([a-j]|[\d.]+)=([a-j])$/.exec(c); return m ? { x: m[1], op: m[2], y: m[3], z: m[4] } : null; }).filter(Boolean);
    var lines = String(S.tpl).split(' / ').map(function (l) { return l.split(' = ').map(function (s) { return s.split(' '); }); });
    // blk: one entry a box, "i" (whole) or "d" (decimal), then the box's size level in the lesson ("i3"); old "iid" has no level
    var blk = /,|\d/.test(String(S.blk || '')) ? String(S.blk).split(',') : String(S.blk || '').split('');
    var spec = { S: S, vars: vars, cons: cons, lines: lines, blk: blk.map(function (b) { return b.charAt(0); }), blv: blk.map(function (b) { return b.length > 1 ? +b.slice(1) : null; }), lead: S.lead || '', top: 0 };
    vars.forEach(function (v) { v.free = !cons.some(function (c) { return c.z === v.name; }); if (v.free) spec.top = Math.max(spec.top, v.lv); });
    spec.max = Math.max.apply(null, vars.map(function (v) { return v.lv; }).concat([0]));
    lnSpec5.cache[key] = spec;
    return spec;
  }
  lnSpec5.cache = {};
  function lnTry5(r, spec, shift, strict, noLines) {
    strict = strict || 0;
    var val = {};
    function get(t) { return /^[a-j]$/.test(t) ? val[t] : qnum5(t); }
    for (var i = 0; i < spec.vars.length; i++) {
      var v = spec.vars[i], got = null;
      for (var j = 0; j < spec.cons.length && !got; j++) {
        var c = spec.cons[j];
        if (c.z !== v.name) continue;
        var x = get(c.x), y = get(c.y);
        if (x && y) got = c.op === '*' ? qmul5(x, y) : c.op === '-' ? qsub5(x, y) : qadd5(x, y);
      }
      if (!got) {
        var lv = Math.max(0, Math.min(6, v.lv + (v.lv === spec.top ? shift : 0))), rg = LN_RANGE[lv], m = 0;
        for (var t = 0; t < 30; t++) { m = ri(r, rg[0], rg[1]); if (m % 10) break; }
        if (m % 10 === 0) return null;
        got = v.e >= 0 ? Q5(m * Math.pow(10, v.e)) : Q5(m, Math.pow(10, -v.e));
      }
      if (got.n <= 0 || got.n > 1e8 || (v.e >= 0 && got.d !== 1) || !qterm5(got)) return null;
      if (!v.free && (e5(got) !== v.e || Math.abs(lvl5(got) - v.lv) > 1 + 2 * Math.abs(shift))) return null; // a linked number keeps its zeros and stays near its size (Easier, Harder: it may move with the numbers it comes from)
      val[v.name] = got;
    }
    var ok = spec.cons.every(function (c) { var x = get(c.x), y = get(c.y); return qeq5(c.op === '*' ? qmul5(x, y) : c.op === '-' ? qsub5(x, y) : qadd5(x, y), val[c.z]); });
    if (!ok) return null;
    var seen = {}, mx = -1;
    for (var k0 in val) mx = Math.max(mx, lvl5(val[k0]));
    // Same: the lesson's largest size; Easier: smaller; Harder: the free numbers move up a size (a fixed 9 or 11 may stay the largest)
    if (spec.vars.length && (shift < 0 ? mx >= spec.max : shift > 0 ? mx < spec.max : mx !== spec.max)) return null;
    for (var k in val) { var s = val[k].n + '/' + val[k].d; if (seen[s] || (val[k].d === 1 && /^10*$/.test(String(val[k].n)))) return null; seen[s] = 1; }
    if (noLines) return { val: val };
    var lines = spec.lines.map(function (l) { return l.map(function (sg) { return sg.map(function (t) { return t === 'B' || /^[×÷+−]$/.test(t) ? t : get(t); }); }); });
    var res = qlines5(lines);
    if (!res || res.boxes.length !== spec.blk.length) return null;
    for (var b = 0; b < res.boxes.length; b++) {
      var bx = res.boxes[b];
      if ((spec.blk[b] === 'i') !== (bx.d === 1) || bx.n > 1e8) return null;
      if (!shift && strict < 2 && spec.blv[b] != null && Math.abs((bx.n === 0 ? -1 : lvl5(bx)) - spec.blv[b]) > strict) return null; // Same: each box the lesson's size (then near it)
    }
    return { val: val, res: res };
  }
  function lnOk5(spec, shift) {
    var k = 'ok' + shift;
    if (spec[k] == null) {
      var r = mulberry(12345 + shift), n = 0, sig = {};
      for (var i = 0; i < 300; i++) { var g = lnTry5(r, spec, shift); if (g) { n++; sig[JSON.stringify(g.val)] = 1; } }
      spec[k] = n >= 3 ? Object.keys(sig).length : 0;
    }
    return spec[k];
  }
  // a real wrong answer for the first line "x op y = []": digits not moved (× and ÷ 10, 100, 1,000), or the wrong operation
  function lnMistake5(rows, filled) {
    for (var i = 0; i < rows.length; i++) {
      var m = /^([\d,.]+) ([×÷+−]) ([\d,.]+) = \[\]$/.exec(rows[i]); if (!m) continue;
      var x = qnum5(m[1]), y = qnum5(m[3]), o = m[2], ans = qnum5(filled[i].split(' = ')[1]), at = rows.length > 1 ? 'Line ' + (i + 1) + ': ' : '', w, why;
      if (/^1(,000|00|0)$/.test(m[3]) && (o === '×' || o === '÷')) { w = x; why = 'did not move the digits'; }
      else if (o === '×') { w = qadd5(x, y); why = 'added, not multiplied'; }
      else if (o === '÷') { w = qsub5(x, y); why = 'subtracted, not divided'; }
      else if (o === '+') { w = x.n * y.d >= y.n * x.d ? qsub5(x, y) : qsub5(y, x); why = 'subtracted, not added'; }
      else { w = qadd5(x, y); why = 'added, not subtracted'; }
      if (w.n <= 0 || qeq5(w, ans)) continue;
      return at + qstr5(w) + ' = ' + why + '.';
    }
    return '';
  }
  D.multdiv_lines = {
    label: 'Number lines with boxes: chains, facts, ×/÷ 10, 100, 1,000', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function (P) {
      var spec = lnSpec5(P), out = [];
      // the steps beyond the next one (c -2, c 2, c 3) are for a practice page of 8 when the lesson's own size has few problems
      if (spec.top > 1 && lnOk5(spec, -1) >= 2 && lnOk5(spec, -2) >= 2) out.push({ c: -2, simple: 1 });
      if (spec.top > 0 && lnOk5(spec, -1) >= 2) out.push({ c: -1, simple: 1 });
      out.push({ c: 0 });
      for (var h = 1; h <= 3 && spec.top + h <= 6 && lnOk5(spec, h) >= 2; h++) out.push({ c: h });
      return out;
    },
    defaultTier: function (P) { return this.tiers(P).findIndex(function (t) { return t.c === 0; }); },
    pick: function (r, t, P) {
      var spec = lnSpec5(P);
      for (var s = 0; s < 4; s++) {
        var shift = s < 3 ? (t.c || 0) : 0;
        for (var tries = 0; tries < 300; tries++) { var g = lnTry5(r, spec, shift, s < 3 ? s : 2); if (g) return { val: g.val, res: g.res, shift: shift }; }
      }
      throw new Error('multdiv_lines: no numbers for ' + spec.S.tpl);
    },
    build: function (v, P) {
      var spec = lnSpec5(P), val = v.val, res = v.res;
      function show(t) { return t === 'B' ? '[]' : /^[×÷+−]$/.test(t) ? t : qstr5(/^[a-j]$/.test(t) ? val[t] : qnum5(t)); }
      var rows = spec.lines.map(function (l) { return l.map(function (sg) { return sg.map(show).join(' '); }).join(' = '); });
      var ans = res.boxes.map(qstr5), bi = 0;
      var filled = rows.map(function (row) { return row.replace(/\[\]/g, function () { return ans[bi++]; }); });
      var lead = String(spec.lead).replace(/\{([a-j])\}/g, function (m0, k) { return val[k] ? qstr5(val[k]) : m0; }).trim();
      var steps = [], per = Math.ceil(filled.length / 4);
      for (var i = 0; i < filled.length; i += per) {
        var kind = res.kinds[i], part = filled.slice(i, i + per).join('; ');
        steps.push({ text: kind === 'carry' ? 'Start with the answer above.' : kind === 'sum' ? 'Put the two answers together.' : (per > 1 ? 'Work out these lines.' : 'Work out line ' + (i + 1) + '.'), change: part, say: part + '.' });
      }
      steps.push({ text: 'Write the numbers in the boxes.', change: ans.join(', '), say: 'The boxes are ' + ans.join(', ') + '.' });
      var tens = /[×÷] 1(,000|00|0)\b/.test(rows.join(' '));
      var mistake = lnMistake5(rows, filled) || (res.kinds.indexOf('carry') >= 0 ? 'Starting the next line again instead of using the answer above.'
        : tens ? 'Moving the digits the wrong way, or the wrong number of places.' : 'Not checking that both sides are equal.');
      var max = 0; Object.keys(val).forEach(function (k) { max = Math.max(max, val[k].n / val[k].d); });
      return {
        prompt: lead || 'Complete.', frame: (P.know ? 'I know: ' : '') + rows.join('\n'), picture: '', ans: ans, join: ', ', leak: ans.length > 1 ? 'joined' : '', // one box: whole numbers are compared (3 is not on the page because 33 is)
        steps: steps.slice(0, 6), mistake: mistake, meta: { max: max, lines: rows.length }
      };
    }
  };
  // ------------------------------------------------------------------------ multdiv_tfrows, multdiv_pick (round 4b)
  // Both reuse the lines template (lnSpec5 / lnTry5). multdiv_tfrows: each line is "left = right" (no box); P.tf says
  // which lines are true in the lesson (T or F) and P.off moves a false line's single number by the lesson's own gap
  // ("6 × 6 = 32" is 4 less than 36). multdiv_pick: the last line is "E = B"; the choices are the answer and the lesson's
  // kinds of wrong answer (P.dis: p:k the answer x 10^k, +x / -x the answer plus or minus a letter's number, +5 / -5,
  // rev the digits swapped), the answer at the lesson's place (P.at), lettered or circled in place (P.let).
  function sideVal5(side, get) { return qev5(side.map(function (t) { return /^[×÷+−]$/.test(t) ? t : get(t); })); }
  function tfApply5(spec, val, r) {
    function get(t) { return /^[a-j]$/.test(t) ? val[t] : qnum5(t); }
    var offs = String(spec.S.off || '').split(',').filter(Boolean);
    for (var i = 0; i < offs.length; i++) {
      var p = offs[i].split(':'), row = spec.lines[+p[0]], k = qnum5(p[1].replace(/^-/, '')), neg = p[1].charAt(0) === '-';
      if (!row) return false;
      var one = row[1].length === 1 && /^[a-j]$/.test(row[1][0]) ? 1 : row[0].length === 1 && /^[a-j]$/.test(row[0][0]) ? 0 : -1;
      if (one < 0) return false;
      var v = sideVal5(row[1 - one], get); if (!v) return false;
      if (r && r() < 0.5) { // the other answer: a true line gets a small gap, a false line gets none
        if (k.n === 0) { var big = qnum5(v.d === 1 && v.n >= 20 ? 10 : 1).n, g0 = Math.max(1, Math.floor(r() * 3) + 1) * big; k = Q5(g0); neg = r() < 0.5 && v.n / v.d > g0; } else k = Q5(0);
      }
      var w = neg ? qsub5(v, k) : qadd5(v, k);
      if (w.n <= 0 || !qterm5(w)) return false;
      val[row[one][0]] = w;
    }
    return true;
  }
  function tfRows5(spec, val) {
    function get(t) { return /^[a-j]$/.test(t) ? val[t] : qnum5(t); }
    return spec.lines.map(function (row) { var l = sideVal5(row[0], get), r = sideVal5(row[1], get); return { l: l, r: r, truth: !!l && !!r && qeq5(l, r) }; });
  }
  var TF_DEF = {
    G2: { tpl: 'a × 2 = c / a × 5 = d / a × 10 = e', cls: 'a:1:0,c:3:0,d:3:0,e:1:1', cons: '', tf: 'TTT', off: '0:0,1:0,2:0', lead: 'Circle True or False.' },
    G3: { tpl: 'a × b = c / d ÷ a = e', cls: 'a:1:0,b:1:0,c:3:0,d:3:0,e:1:0', cons: 'a*b=d', tf: 'FT', off: '0:-4,1:0', lead: 'Circle True or False.' },
    G4: { tpl: 'a × 10 = b / c ÷ 10 = d', cls: 'a:3:0,b:3:1,c:3:2,d:3:1', cons: 'a*100=c', tf: 'TT', off: '0:0,1:0', lead: 'Circle True or False.' },
    G5: { tpl: 'a × 5 = b / a × 50 = c', cls: 'a:3:0,b:3:0,c:3:1', cons: '', tf: 'TT', off: '0:0,1:0', lead: 'Circle True or False.' }
  };

  function tfSpec5(P) {
    var S = P.tpl ? P : (TF_DEF[P.grade] || TF_DEF.G3);
    var spec = lnSpec5(S);
    spec.tf = String(S.tf || '');
    return spec;
  }
  function tfTurn5(row) { var l = row[0], r = row[1]; return l.length === 3 && r.length === 3 && l[1] === '÷' && r[1] === '÷' && l[0] === r[2] && l[2] === r[0]; }
  function tfTry5(r, spec, shift) {
    for (var t = 0; t < 400; t++) {
      var g = lnTry5(r, spec, shift, 2, true);
      if (!g) continue;
      if (!tfApply5(spec, g.val, r)) continue;
      var mx = -1; for (var k0 in g.val) mx = Math.max(mx, lvl5(g.val[k0]));
      if (shift < 0 ? mx >= spec.max : shift > 0 ? mx <= spec.max : mx !== spec.max) continue;
      var seen = {}, dup = false, setv = {};
      String(spec.S.off || '').split(',').filter(Boolean).forEach(function (o) { var row = spec.lines[+o.split(':')[0]]; if (row) row.forEach(function (sd) { if (sd.length === 1) setv[sd[0]] = 1; }); });
      for (var k in g.val) { if (setv[k]) continue; var s = g.val[k].n + '/' + g.val[k].d; if (seen[s]) dup = true; seen[s] = 1; }
      if (dup) continue;
      // 42 ÷ 6 = 6 ÷ 42 (turned round): the left side is a whole number, as in the lesson, never 65 ÷ 8
      if (spec.lines.some(function (row) { return tfTurn5(row) && !(function (q) { return q && q.d === 1 && q.n > 1; })(sideVal5(row[0], function (x) { return /^[a-j]$/.test(x) ? g.val[x] : qnum5(x); })); })) continue;
      var rows = tfRows5(spec, g.val);
      var offRows = String(spec.S.off || '').split(',').filter(Boolean).map(function (o) { return +o.split(':')[0]; });
      if (rows.some(function (x, i) { return offRows.indexOf(i) < 0 && (x.truth ? 'T' : 'F') !== spec.tf.charAt(i); })) continue;
      return { val: g.val, rows: rows };
    }
    return null;
  }
  function tfOk5(spec, shift) {
    var k = 'tf' + shift;
    if (spec[k] == null) { var r = mulberry(4242 + shift), sig = {}; for (var i = 0; i < 12; i++) { var g = tfTry5(r, spec, shift); if (g) sig[JSON.stringify(g.val)] = 1; } spec[k] = Object.keys(sig).length; }
    return spec[k];
  }
  function lnShow5(t, val) { return /^[×÷+−]$/.test(t) ? t : qstr5(/^[a-j]$/.test(t) ? val[t] : qnum5(t)); }
  D.multdiv_tfrows = {
    label: 'True or False for each number sentence', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) {
      var spec = tfSpec5(P), out = [];
      if (spec.top > 0 && tfOk5(spec, -1) >= 2) out.push({ c: -1, simple: 1 });
      out.push({ c: 0 });
      if (spec.top < 6 && tfOk5(spec, 1) >= 2) out.push({ c: 1 });
      return out;
    },
    defaultTier: function (P) { return this.tiers(P).findIndex(function (t) { return t.c === 0; }); },
    pick: function (r, t, P) {
      var spec = tfSpec5(P), g = tfTry5(r, spec, t.c || 0) || tfTry5(r, spec, 0);
      if (!g) throw new Error('multdiv_tfrows: no numbers for ' + spec.S.tpl);
      // the lines in a new order each time (as multdiv_circlex), so True and False are not always in the lesson's order
      return { val: g.val, ord: K.shuffle(r, spec.lines.map(function (x, k) { return k; })) };
    },
    build: function (v, P) {
      var spec = tfSpec5(P), val = v.val, ord = v.ord || spec.lines.map(function (x, k) { return k; });
      var lines = ord.map(function (k) { return spec.lines[k]; }), rows0 = tfRows5(spec, val), rows = ord.map(function (k) { return rows0[k]; });
      var texts = lines.map(function (row) { return row.map(function (sd) { return sd.map(function (t) { return lnShow5(t, val); }).join(' '); }).join(' = '); });
      var work = rows.map(function (x, i) { var sd = lines[i][0].map(function (t) { return lnShow5(t, val); }).join(' '); return sd + ' = ' + qstr5(x.l); });
      var ans = rows.map(function (x) { return x.truth ? 'True' : 'False'; });
      var why = rows.map(function (x, i) {
        if (x.truth) return '';
        if (tfTurn5(lines[i])) return 'The order matters in division: ' + work[i] + ', and the other side is less than 1.';
        return 'The two sides are not equal: ' + qstr5(x.l) + ' and ' + qstr5(x.r) + '.';
      });
      var lead = String(spec.lead).replace(/\{([a-j])\}/g, function (m0, k) { return val[k] ? qstr5(val[k]) : m0; }).trim();
      var steps = [{ text: 'Work out both sides of each one.', change: work.join('; '), say: 'Work out each side first.' },
        { text: 'True if the two sides are equal.', change: ans.join(', '), say: 'Circle True or False each time.' }];
      var mistake = rows.map(function (x, i) { return x.truth ? '' : texts[i] + ': ' + why[i]; }).filter(Boolean).join(' ') || 'Circling False when the two sides are the same numbers in a new order.';
      var max = 0; Object.keys(val).forEach(function (k) { max = Math.max(max, val[k].n / val[k].d); });
      if (texts.length === 1) {
        var right = rows[0].truth ? 0 : 1, w2 = ['', '']; w2[1 - right] = rows[0].truth ? 'Both sides are ' + qstr5(rows[0].l) + '.' : why[0];
        return { prompt: lead || 'Circle True or False.', frame: texts[0], picture: '', ans: [ans[0]], choices: { style: 'circle', items: TF4.slice(), right: right, why: w2 },
          steps: steps, mistake: mistake, meta: { max: max } };
      }
      return {
        prompt: lead || 'Circle True or False.', picture: '', ans: ans,
        choices: { style: 'rows', items: TF4.slice(), rows: texts.map(function (tx, i) { return { text: tx, right: rows[i].truth ? 0 : 1, why: why[i] }; }) },
        steps: steps, mistake: mistake, meta: { max: max }
      };
    }
  };
  var PK_DEF = {
    G2: { tpl: 'a × b = B', cls: 'a:0:0,b:1:0', cons: '', blk: 'i3', lead: 'What is {a} × {b}? Circle it.', dis: '-a,+a', at: 1, let: 0 },
    G3: { tpl: 'a × b = B', cls: 'a:1:0,b:1:0', cons: '', blk: 'i3', lead: 'What is {a} × {b}? Circle it.', dis: '-a,+a,rev', at: 1, let: 1 },
    G4: { tpl: 'a × 100 = B', cls: 'a:3:0', cons: '', blk: 'i', lead: 'What is {a} × 100? Circle it.', dis: 'p:1,p:-1', at: 1, let: 0 },
    G5: { tpl: 'a ÷ 100 = B', cls: 'a:3:0', cons: '', blk: 'd2', lead: 'Which is equal to {a} ÷ 100? Circle it.', dis: 'p:1,p:-1,p:4', at: 1, let: 1 }
  };
  function pkSpec5(P) { var S = P.tpl ? P : (PK_DEF[P.grade] || PK_DEF.G3); var spec = lnSpec5(S); spec.dis = String(S.dis || '').split(',').filter(Boolean); spec.at = +S.at || 0; spec.let = +S.let || 0; return spec; }
  function pkOpts5(r, spec, val, A) {
    function get(t) { return /^[a-j]$/.test(t) ? val[t] : qnum5(t); }
    var out = [];
    for (var i = 0; i < spec.dis.length; i++) {
      var c = spec.dis[i], d = null, m;
      if ((m = /^p:(-?\d)$/.exec(c))) d = +m[1] >= 0 ? qmul5(A, Q5(Math.pow(10, +m[1]))) : qdiv5(A, Q5(Math.pow(10, -m[1])));
      else if ((m = /^([+-])([a-j]|[\d.]+)$/.exec(c))) d = m[1] === '+' ? qadd5(A, get(m[2])) : qsub5(A, get(m[2]));
      else if ((m = /^([xq]):(\d)$/.exec(c))) d = m[1] === 'x' ? qmul5(A, Q5(+m[2])) : qdiv5(A, Q5(+m[2]));
      else if (c === 'rev' && A.d === 1 && A.n >= 10) d = Q5(+String(A.n).split('').reverse().join(''));
      else if ((m = /^v:([a-j]):(-?\d)$/.exec(c))) d = +m[2] >= 0 ? qmul5(val[m[1]], Q5(Math.pow(10, +m[2]))) : qdiv5(val[m[1]], Q5(Math.pow(10, -m[2])));
      else if (/^(sum|dif|op|cat)$/.test(c)) {
        var q = spec.lines[spec.lines.length - 1][0], x = get(q[0]), y = get(q[2]), o = q[1];
        if (q.length !== 3 || !x || !y) d = null;
        else if (c === 'sum') d = qadd5(x, y); else if (c === 'dif') d = Q5(Math.abs(qsub5(x, y).n), qsub5(x, y).d);
        else if (c === 'op') d = o === '÷' ? qmul5(x, y) : qdiv5(x, y);
        else d = x.d === 1 && y.d === 1 ? Q5(+(String(x.n) + String(y.n))) : null;
      }
      out.push(d);
    }
    return out;
  }
  function pkTry5(r, spec, shift) {
    for (var t = 0; t < 300; t++) {
      var g = lnTry5(r, spec, shift, t < 150 ? 0 : 1);
      if (!g) continue;
      var A = g.res.boxes[g.res.boxes.length - 1], ds = pkOpts5(r, spec, g.val, A), all = [A].concat(ds), seen = {}, bad = false;
      all.forEach(function (x) { if (!x || x.n < 0 || !qterm5(x) || x.n > 1e9) bad = true; else { var s = x.n + '/' + x.d; if (seen[s]) bad = true; seen[s] = 1; } });
      if (bad) continue;
      return { val: g.val, A: A, ds: ds };
    }
    return null;
  }
  function pkOk5(spec, shift) {
    var k = 'pk' + shift;
    if (spec[k] == null) { var r = mulberry(777 + shift), sig = {}; for (var i = 0; i < 12; i++) { var g = pkTry5(r, spec, shift); if (g) sig[JSON.stringify(g.val)] = 1; } spec[k] = Object.keys(sig).length; }
    return spec[k];
  }
  D.multdiv_pick = {
    label: 'Circle the answer (×, ÷, known facts, × 10, 100, 1,000)', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) {
      var spec = pkSpec5(P), out = [];
      if (spec.top > 0 && pkOk5(spec, -1) >= 2) out.push({ c: -1, simple: 1 });
      out.push({ c: 0 });
      if (spec.top < 6 && pkOk5(spec, 1) >= 2) out.push({ c: 1 });
      return out;
    },
    defaultTier: function (P) { return this.tiers(P).findIndex(function (t) { return t.c === 0; }); },
    pick: function (r, t, P) {
      var spec = pkSpec5(P), g = pkTry5(r, spec, t.c || 0) || pkTry5(r, spec, 0);
      if (!g) throw new Error('multdiv_pick: no numbers for ' + spec.S.tpl);
      return g;
    },
    build: function (v, P) {
      var spec = pkSpec5(P), val = v.val, A = v.A;
      var items = v.ds.map(qstr5), at = Math.min(spec.at, items.length);
      items.splice(at, 0, qstr5(A));
      var lines = spec.lines.map(function (l) { return l.map(function (sg) { return sg.map(function (t) { return t === 'B' ? '?' : lnShow5(t, val); }).join(' '); }).join(' = '); });
      var q = lines[lines.length - 1].replace(/ = \?$/, '');
      var lead = String(spec.lead).replace(/\{([a-j])\}/g, function (m0, k) { return val[k] ? qstr5(val[k]) : m0; }).trim();
      var why = items.map(function (x, i) { return i === at ? '' : x + ' is not ' + q + '.'; });
      var given = lines.slice(0, -1).join(' ');
      return {
        prompt: lead || ('What is ' + q + '? Circle it.'), frame: '', picture: '', ans: [qstr5(A)],
        choices: spec.let ? { items: items, right: at, why: why } : { style: 'circle', items: items, right: at, why: why },
        steps: [{ text: given ? 'Start from ' + given + '.' : 'Work out ' + q + '.', change: q + ' = ' + qstr5(A), say: q + ' = ' + qstr5(A) + '.' },
          { text: 'Find it in the choices.', change: qstr5(A), say: 'Circle ' + qstr5(A) + '.' }],
        mistake: 'Picking a number that looks close: ' + why.filter(Boolean)[0],
        meta: { max: Math.max.apply(null, Object.keys(val).map(function (k) { return val[k].n / val[k].d; })) }
      };
    }
  };
  // ------------------------------------------------------------------------ multdiv_dbl (round 4b)
  // Doubles in words and boxes (PK to G2). params.form: is (Double 3 is [].), back (Double [] is 8: find the number
  // doubled), backc (circle the number doubled to make 10), same (the same number in both boxes: [] + [] = 8),
  // miss (lines "Double [] = 14", "Half of [] = 5", "Halve [] = 10"; params.seq Db,Hb,Hv,D,H), half (Half of 14 = [] or
  // Halve 6 = []; params.hv), dfact (doubles facts: 18 = [] + []; params.k lines). params.lead: the lesson's words
  // ({n} the number, {m} its double). Tiers c by the number n: 1 to 5, 6 to 10, 11 to 20, 21 to 50.
  var DB_TIERS = [{ c: 0, lo: 1, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 10, simple: 1 }, { c: 2, lo: 11, hi: 20, simple: 1 }, { c: 3, lo: 21, hi: 49, simple: 1 }];
  D.multdiv_dbl = {
    label: 'Doubles in words and boxes', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function () { return DB_TIERS; },
    defaultTier: function (P) { return { PK: 0, K: 1, G1: 1, G2: 2 }[P.grade] || 1; },
    pick: function (r, t, P) {
      var form = P.form || 'is', k = form === 'miss' ? String(P.seq || 'Db,Hb').split(',').length : form === 'dfact' ? (+P.k || 1) : 1, ns = [];
      var lo = Math.max(t.lo, form === 'same' || form === 'dfact' || form === 'back' || form === 'backc' ? 2 : 1);
      for (var tries = 0; tries < 200 && ns.length < k; tries++) { var n = ri(r, lo, t.hi); if (ns.indexOf(n) < 0 && (n % 10 <= 4 || t.c < 3)) ns.push(n); }
      if (ns.length < k) throw new Error('multdiv_dbl');
      return { ns: ns, ord: Math.floor(r() * 6) };
    },
    build: function (v, P) {
      var form = P.form || 'is', n = v.ns[0], m = 2 * n, frame, ans, prompt, choices = null, steps, mistake;
      var lead = P.lead ? fill4(P.lead, { n: n, m: m }) : '';
      if (form === 'is' || form === 'back') {
        frame = form === 'is' ? 'Double ' + n + ' is [].' : 'Double [] is ' + m + '.';
        ans = [String(form === 'is' ? m : n)];
        prompt = lead || (form === 'is' ? 'Complete.' : 'Find the number doubled to make ' + m + '.');
      } else if (form === 'backc') {
        var its = [n, m, n === 1 ? 3 : n - 1].sort(function (a, b) { return a - b; }), right = its.indexOf(n);
        if (v.ord % 2) its.reverse(); right = its.indexOf(n);
        prompt = lead || 'Circle the number doubled to make ' + m + '.'; frame = ''; ans = [String(n)];
        choices = { style: 'circle', items: its.map(String), right: right, why: its.map(function (x) { return x === n ? '' : 'Double ' + x + ' is ' + 2 * x + ', not ' + m + '.'; }) };
      } else if (form === 'same') {
        prompt = lead || 'Write the same number in both boxes.'; frame = '[] + [] = ' + m; ans = [String(n), String(n)];
      } else if (form === 'half') {
        prompt = lead || 'Find half of ' + m + '.'; frame = (P.hv ? 'Halve ' : 'Half of ') + m + ' = []'; ans = [String(n)];
      } else if (form === 'dfact') {
        prompt = lead || 'Complete the doubles facts.';
        frame = v.ns.map(function (x) { return 2 * x + ' = [] + []'; }).join('\n');
        ans = []; v.ns.forEach(function (x) { ans.push(String(x), String(x)); });
      } else { // miss
        var seq = String(P.seq || 'Db,Hb').split(',');
        prompt = lead || 'Find the missing numbers.'; ans = [];
        frame = seq.map(function (c, i) {
          var x = v.ns[i];
          if (c === 'Db') { ans.push(String(x)); return 'Double [] = ' + 2 * x; }
          if (c === 'Hb' || c === 'Hv') { ans.push(String(2 * x)); return (c === 'Hv' ? 'Halve' : 'Half of') + ' [] = ' + x; }
          if (c === 'D') { ans.push(String(2 * x)); return 'Double ' + x + ' = []'; }
          ans.push(String(x)); return 'Half of ' + 2 * x + ' = []';
        }).join('\n');
      }
      steps = [{ text: 'Double means the same number again.', change: v.ns.map(function (x) { return x + ' + ' + x + ' = ' + 2 * x; }).join('; '), say: 'Double ' + n + ' is ' + n + ' and ' + n + ' more.' },
        { text: form === 'is' || form === 'D' ? 'Write the double.' : 'Write the number.', change: ans.join(', '), say: 'The answer is ' + ans.join(', ') + '.' }];
      mistake = form === 'is' ? (n === 1 ? '3: added 2, not 1.' : (n + 1) + ': added 1, not ' + n + '.') : form === 'half' || form === 'miss' ? 'Halving when it doubles (or doubling when it halves).' : m + ': wrote the double, not the number that was doubled.';
      var out = { prompt: prompt, frame: frame, picture: '', ans: ans, steps: steps, mistake: mistake, meta: { n: n, max: Math.max.apply(null, v.ns) } };
      if (ans.length > 1) { out.join = ', '; out.leak = 'joined'; }
      if (choices) out.choices = choices;
      return out;
    }
  };
  // ------------------------------------------------------------------------ multdiv_units (round 4b)
  // Place-value units: 1 hundred = [] tens, 10 tens = [] hundred, How many hundreds are in 300?, How many hundreds make
  // 1 thousand?  params.form eq | rev | in | make, params.u1 (the bigger unit) and params.u2 (the smaller): 0 ones, 1 tens,
  // 2 hundreds, 3 thousands; params.pre 1: "Complete." first. Tiers c by the count: 1, 2 to 9, 10 to 99.
  var UN_W = [['one', 'ones'], ['ten', 'tens'], ['hundred', 'hundreds'], ['thousand', 'thousands']];
  function unw4(k, u) { return k + ' ' + UN_W[u][k === 1 ? 0 : 1]; }
  D.multdiv_units = {
    label: 'Ones, tens, hundreds, thousands', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ c: 0, lo: 1, hi: 1, simple: 1 }, { c: 1, lo: 2, hi: 9, simple: 1 }, { c: 2, lo: 11, hi: 99, simple: 1 }]; },
    defaultTier: function () { return 0; },
    pick: function (r, t, P) {
      var k = ri(r, t.lo, t.hi); if (k % 10 === 0) k++;
      return { k: k };
    },
    build: function (v, P) {
      var form = P.form || 'eq', u1 = P.u1 != null ? +P.u1 : 2, u2 = P.u2 != null ? +P.u2 : u1 - 1, f = Math.pow(10, u1 - u2), k = v.k, frame, prompt, ans, work;
      if (form === 'rev') { frame = unw4(k * f, u2) + ' = [] ' + UN_W[u1][k === 1 ? 0 : 1]; ans = k; work = fmt(k * f) + ' ÷ ' + fmt(f) + ' = ' + k; }
      else if (form === 'in') { frame = 'How many ' + UN_W[u2][1] + ' are in ' + fmt(k * Math.pow(10, u1)) + '? [] ' + UN_W[u2][1]; ans = k * f; work = fmt(k * Math.pow(10, u1)) + ' ÷ ' + fmt(Math.pow(10, u2)) + ' = ' + fmt(k * f); }
      else if (form === 'make') { frame = 'How many ' + UN_W[u2][1] + ' make ' + unw4(k, u1) + '? [] ' + UN_W[u2][1]; ans = k * f; work = unw4(k, u1) + ' = ' + fmt(k * f) + ' ' + UN_W[u2][1]; }
      else { frame = unw4(k, u1) + ' = [] ' + UN_W[u2][1]; ans = k * f; work = k + ' × ' + fmt(f) + ' = ' + fmt(k * f); }
      prompt = form === 'in' || form === 'make' ? 'Write the number.' : 'Complete.';
      return {
        prompt: prompt, frame: frame, picture: '', ans: [fmt(ans)],
        steps: [f === 1 ? { text: 'Look at the ' + UN_W[u2][0] + 's digit and the zeros.', change: fmt(k * Math.pow(10, u1)) + ' = ' + unw4(k, u2), say: 'Read the number in ' + UN_W[u2][1] + '.' }
          : { text: '1 ' + UN_W[u1][0] + ' is ' + fmt(f) + ' ' + UN_W[u2][1] + '.', change: '1 ' + UN_W[u1][0] + ' = ' + fmt(f) + ' ' + UN_W[u2][1], say: '1 ' + UN_W[u1][0] + ' is ' + fmt(f) + ' ' + UN_W[u2][1] + '.' },
          { text: f === 1 ? 'Write how many ' + UN_W[u2][1] + '.' : form === 'rev' ? 'Divide by ' + fmt(f) + '.' : 'Multiply by ' + fmt(f) + '.', change: work, say: work + '.' }],
        mistake: form === 'rev' ? fmt(k * f * f) + ': multiplied instead of dividing.' : f === 1 ? fmt(k * Math.pow(10, u1)) + ': wrote the whole number, not how many ' + UN_W[u2][1] + '.' : fmt(k) + ': wrote the same number, but each ' + UN_W[u1][0] + ' is ' + fmt(f) + ' ' + UN_W[u2][1] + '.',
        meta: { k: k }
      };
    }
  };
  // ------------------------------------------------------------------------ multdiv_circlex (round 4b)
  // Circle all the calculations that equal a number (or that find a division, or that are true). The lines template:
  // each option is a row "option = target" (params.eq 1: the rows are the lesson's own number sentences, shown whole);
  // params.tf says which rows are right in the lesson; the answer is the letters of the right options. params.cxl is the
  // lesson's instruction (not params.lead: the engine would put it in place of the prompt and drop 'Write the letters.').
  var CX_DEF = {
    G2: { tpl: 'a × 2 = c / 2 × a = c / d × 2 = c', cls: 'a:1:0,c:3:0,d:1:0', cons: 'a*2=c', tf: 'TTF', off: '', lead: 'Circle all that equal {c}.' },
    G3: { tpl: 'a × b = c / b × a = c / d × b = c', cls: 'a:1:0,b:2:0,c:3:0,d:1:0', cons: 'a*b=c', tf: 'TTF', off: '', lead: 'Circle all the facts that equal {c}.' },
    G4: { tpl: 'b ÷ 10 = a / c ÷ 100 = a / c ÷ 10 = a', cls: 'a:3:1,b:3:2,c:3:3', cons: 'a*10=b;a*100=c;b*10=c', tf: 'TTF', off: '', lead: 'Circle all that equal {a}.' },
    G5: { tpl: 'h ÷ b ÷ b = h ÷ f / h ÷ d ÷ d = h ÷ f / h ÷ c ÷ a = h ÷ f / h ÷ e ÷ b = h ÷ f', cls: 'a:0:0,b:1:0,c:1:0,d:3:0,e:0:1,f:3:0,g:3:0,h:5:0', cons: '3*b=d;2*c=d;2*d=f;a*c=f;b*b=f;f*g=h', tf: 'TFTF', off: '', lead: 'Circle all the ways that find {h} ÷ {f}.' }
  };
  // the letters on a writing line: 'a, c' (the usual way) or 'a and c' / 'a, b and d'
  function andList5(L) { var w = [L.join(', ')]; if (L.length > 1) w.push(L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1]); return w; }
  function cxSpec5(P) { var S = P.tpl ? Object.assign({}, P, { lead: P.cxl || '' }) : (CX_DEF[P.grade] || CX_DEF.G3); var spec = lnSpec5(S); spec.tf = String(S.tf || ''); return spec; }
  D.multdiv_circlex = {
    label: 'Circle all the calculations that match', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) {
      var spec = cxSpec5(P), out = [];
      if (spec.top > 0 && tfOk5(spec, -1) >= 2) out.push({ c: -1, simple: 1 });
      out.push({ c: 0 });
      if (spec.top < 6 && tfOk5(spec, 1) >= 2) out.push({ c: 1 });
      return out;
    },
    defaultTier: function (P) { return this.tiers(P).findIndex(function (t) { return t.c === 0; }); },
    pick: function (r, t, P) {
      var spec = cxSpec5(P);
      for (var i = 0; i < 4; i++) {
        var g = tfTry5(r, spec, i < 3 ? (t.c || 0) : 0);
        if (g && g.rows.some(function (x) { return x.truth; }) && g.rows.some(function (x) { return !x.truth; })) {
          // the cards in a new order each time, so the right letters are not always the lesson's (a, b, d)
          var ord = spec.lines.map(function (x, k) { return k; }); return { val: g.val, ord: K.shuffle(r, ord) };
        }
      }
      throw new Error('multdiv_circlex: no numbers for ' + spec.S.tpl);
    },
    build: function (v, P) {
      var spec = cxSpec5(P), val = v.val, rows = tfRows5(spec, val), L = 'abcd', ord = v.ord || rows.map(function (x, k) { return k; });
      rows = ord.map(function (k) { return rows[k]; });
      var opts = ord.map(function (k) { return spec.lines[k]; }).map(function (row) { var sd = P.eq ? row : [row[0]]; return sd.map(function (x) { return x.map(function (t) { return lnShow5(t, val); }).join(' '); }).join(' = '); });
      var right = []; rows.forEach(function (x, i) { if (x.truth) right.push(L[i]); });
      var lead = String(spec.lead).replace(/\{([a-j])\}/g, function (m0, k) { return val[k] ? qstr5(val[k]) : m0; }).trim();
      var work = rows.map(function (x, i) { return L[i] + ': ' + qstr5(x.l) + (P.eq ? (x.truth ? ' (true)' : ' (not ' + qstr5(x.r) + ')') : ''); });
      return {
        prompt: (lead || 'Circle all that match.') + ' Write the letters.', frame: opts.map(function (o, i) { return L[i] + ') ' + o; }).join('\n'), picture: '',
        ans: right, join: ', ', leak: 'joined', line: andList5(right),
        steps: [{ text: 'Work out each one.', change: work.join('; '), say: 'Work out each card first.' },
          { text: 'Circle the ones that match.', change: right.join(', '), say: 'Write the letters: ' + right.join(', ') + '.' }],
        mistake: 'Circling a card that looks close but does not match (' + opts[rows.findIndex(function (x) { return !x.truth; })] + ').',
        meta: { max: Math.max.apply(null, Object.keys(val).map(function (k) { return val[k].n / val[k].d; })) }
      };
    }
  };
  // ------------------------------------------------------------------------ multdiv_divcheck (round 4b)
  // Divisibility checks, a Yes or No on each line: "Check 702 for 3, 6 and 9. | ÷ 3? ÷ 6? ÷ 9?" (params.form 'check') or
  // one divisor and two numbers, "Use the digit sum. Divisible by 9? | 63: ÷ 9? 57: ÷ 9?" (form 'list'). params.ds = the
  // divisors; the tier is the number of digits (c 0: 2 digits ... c 3: 5 digits), the lesson's own number of digits is Same.
  function dsum5(n) { return String(n).split('').reduce(function (a, d) { return a + +d; }, 0); }
  function divWhy5(n, d) {
    var r = n % d, q = Math.floor(n / d), base = fmt(n) + ' ÷ ' + d + (r ? ' = ' + fmt(q) + ' r ' + r + '.' : ' = ' + fmt(q) + '.');
    if (d === 3 || d === 9) return 'Digit sum ' + dsum5(n) + (dsum5(n) % d ? ' is not' : ' is') + ' divisible by ' + d + '. ' + base;
    if (d === 2 || d === 5 || d === 10) return 'The ones digit is ' + (n % 10) + '. ' + base;
    if (d === 4) return 'The last two digits make ' + (n % 100) + '. ' + base;
    if (d === 6) return (n % 2 ? 'It is odd. ' : 'It is even. ') + 'Digit sum ' + dsum5(n) + '. ' + base;
    return base;
  }
  D.multdiv_divcheck = {
    label: 'Divisible? Yes or No for each line', grades: ['G4', 'G5'],
    tiers: function () { return [{ c: 0, simple: 1 }, { c: 1 }, { c: 2 }, { c: 3 }]; },
    defaultTier: function (P) { var c = P.c == null ? 1 : P.c; return Math.max(0, Math.min(3, c)); },
    pick: function (r, t, P) {
      var ds = String(P.ds || '3,6,9').split(',').map(Number), lo = Math.pow(10, t.c + 1), hi = lo * 10 - 1, form = P.form || 'check';
      var k = form === 'list' ? (P.k || 2) : 1, ns = [];
      for (var tries = 0; tries < 200 && ns.length < k; tries++) {
        var n = ri(r, lo, hi);
        if (ri(r, 0, 1) && form === 'check') { var m = ds[0]; n = m * ri(r, Math.ceil(lo / m), Math.floor(hi / m)); }
        if (form === 'list') { var want = ns.length % 2 === 0; if ((n % ds[0] === 0) !== want) continue; }
        if (n % 10 === 0 && ds.indexOf(10) < 0 || ns.indexOf(n) >= 0) continue;
        ns.push(n);
      }
      if (ns.length < k) throw new Error('multdiv_divcheck: no numbers');
      if (form === 'list' && ri(r, 0, 1)) ns.reverse();
      return { ns: ns, ds: ds, form: form };
    },
    build: function (v, P) {
      var rows = [];
      if (v.form === 'list') v.ns.forEach(function (n) { rows.push({ n: n, d: v.ds[0], text: fmt(n) + ': ÷ ' + v.ds[0] + '?' }); });
      else v.ds.forEach(function (d) { rows.push({ n: v.ns[0], d: d, text: '÷ ' + d + '?' }); });
      rows.forEach(function (x) { x.yes = x.n % x.d === 0; x.why = divWhy5(x.n, x.d); });
      var dl = v.ds.length === 1 ? String(v.ds[0]) : v.ds.slice(0, -1).join(', ') + ' and ' + v.ds[v.ds.length - 1];
      var nl = v.ns.map(fmt), nlist = nl.length === 1 ? nl[0] : nl.slice(0, -1).join(', ') + ' and ' + nl[nl.length - 1];
      var prompt = v.form === 'list' ? (P.dl || 'Use the digit sum. Divisible by ' + v.ds[0] + '?') + ' Check ' + nlist + '.' : 'Check ' + fmt(v.ns[0]) + ' for ' + dl + '.' + (P.exp ? ' Explain.' : '');
      var ans = rows.map(function (x) { return x.yes ? 'Yes' : 'No'; });
      return {
        prompt: prompt, picture: '', ans: ans,
        choices: { style: 'rows', items: YN4.slice(), rows: rows.map(function (x) { return { text: x.text, right: x.yes ? 0 : 1, why: x.why }; }) },
        steps: [{ text: 'Use the rule for each number.', change: rows.map(function (x) { return x.why; }).join(' '), say: 'Check each rule.' },
          { text: 'Yes if it divides with none left over.', change: ans.join(', '), say: 'Circle Yes or No each time.' }],
        mistake: 'Using the wrong rule, like the ones digit for 3 or 9 (the digit sum is the rule).',
        meta: { digits: String(v.ns[0]).length }
      };
    }
  };
  // ------------------------------------------------------------------------ demo cards (demo_strands.html: the lesson's own problem)
  // the demo's params carry the tier the lesson problem gets (coverage tier_for: the c 0 step), as the player's do
  function at0(def, P) { return Object.assign({}, P, { tier: def.tiers(P).findIndex(function (t) { return t.c === 0; }) }); }
  function qv5(m) { var v = {}; Object.keys(m).forEach(function (k) { v[k] = Q5(m[k]); }); return v; }
  function lnDemo5(P, m) {
    var spec = lnSpec5(P), val = qv5(m);
    var lines = spec.lines.map(function (l) { return l.map(function (sg) { return sg.map(function (t) { return t === 'B' || /^[×÷+−]$/.test(t) ? t : (/^[a-j]$/.test(t) ? val[t] : qnum5(t)); }); }); });
    return { val: val, res: qlines5(lines), shift: 0 };
  }
  var DEMO_LN = { grade: 'G5', tpl: 'a × b = c / e ÷ b = B / e ÷ a = B / d × b = B', cls: 'a:1:0,b:1:0,c:3:0,d:1:1,e:3:1', cons: 'a*b=c;a*10=d;b*d=e;c*10=e', lead: 'Use {a} × {b} = {c}.', blk: 'i1,i1,i3', c: 0, know: 1 };
  D.multdiv_lines.demo = [{ label: 'G5 Reason from known facts: I know 6 × 8 = 48', params: at0(D.multdiv_lines, DEMO_LN), values: lnDemo5(DEMO_LN, { a: 6, b: 8, c: 48, d: 60, e: 480 }),
    src: 'G5 Reason_from_known_facts wedo 1: "Use 6 × 8 = 48. | I know: 6 × 8 = 48  480 ÷ 8 =  480 ÷ 6 =  60 × 8 ="' }];
  var DEMO_LN2 = { grade: 'G5', tpl: 'c × 10 = d / c × a = d − B = B / c × b = d + B = B', cls: 'a:1:0,b:2:0,c:3:0,d:3:1', cons: 'c*10=d;1+10=b;10-1=a', lead: 'Use {c} × 10 = {d}.', blk: 'i3,i4,i3,i4', c: 0, know: 1 };
  D.multdiv_lines.demo.push({ label: 'G5 Reason from known facts: 48 × 9 and 48 × 11 from 48 × 10', params: at0(D.multdiv_lines, DEMO_LN2), values: lnDemo5(DEMO_LN2, { a: 9, b: 11, c: 48, d: 480 }),
    src: 'G5 Reason_from_known_facts youdo 4: "Use 48 × 10 = 480. | I know: 48 × 10 = 480  48 × 9 = 480 − [] = []  48 × 11 = 480 + [] = []"' });
  var DEMO_CX = { grade: 'G4', tpl: 'b ÷ 10 = a / c ÷ 100 = a / c ÷ 10 = a / d ÷ 1000 = a', cls: 'a:1:1,b:1:2,c:1:3,d:1:4', cons: 'a*10=b;a*100=c;a*1000=d;b*10=c;b*100=d;c*10=d', cxl: 'Circle all that equal {a}.', tf: 'TTFT', off: '', eq: 0, c: 0 };
  D.multdiv_circlex.demo = [{ label: 'G4 Divide by 10, 100 and 1,000: circle all that equal 60', params: at0(D.multdiv_circlex, DEMO_CX), values: { val: qv5({ a: 60, b: 600, c: 6000, d: 60000 }) },
    src: 'G4 Divide_by_10_100_and_1000 youdo 6: "Circle all that equal 60. | 600 ÷ 10  6,000 ÷ 100  6,000 ÷ 10  60,000 ÷ 1,000"' }];
  D.multdiv_divcheck.demo = [{ label: 'G5 Rules of divisibility: check 702 for 3, 6 and 9', params: { grade: 'G5', form: 'check', ds: '3,6,9', c: 1, exp: 1 }, values: { ns: [702], ds: [3, 6, 9], form: 'check' },
    src: 'G5 Rules_of_divisibility exit 1: "Check 702 for 3, 6 and 9. Explain. | ÷ 3? ÷ 6? ÷ 9?"' }];
  var DEMO_TF = { grade: 'G3', tpl: 'b × i = c × g / e ÷ c = h ÷ c / a × j = d × f', cls: 'a:0:0,b:1:0,c:1:0,d:1:0,e:3:0,f:0:2,g:1:2,h:3:1,i:1:2,j:1:2', cons: '2*a=c;2*f=i;a*100=f;b*100=g;c*d=e;c*100=i;d*100=j;e*10=h', lead: 'Circle True or False for each one.', tf: 'TFT', off: '', c: 0 };
  D.multdiv_tfrows.demo = [{ label: 'G3 Related facts: True or False for each one', params: at0(D.multdiv_tfrows, DEMO_TF), values: { val: qv5({ a: 4, b: 6, c: 8, d: 9, e: 72, f: 400, g: 600, h: 720, i: 800, j: 900 }) },
    src: 'G3 Related_facts_multiplication_and_division youdo 5: "Circle True or False for each one. | 6 × 800 = 8 × 600  72 ÷ 8 = 720 ÷ 8  4 × 900 = 9 × 400"' }];
  // ======================================================================== ROUND 4 END

  // ======================================================================== ROUND 5 (Dec 18, evening)
  // multdiv_whichop (circle the number sentence, the operation or the equation), multdiv_remstory (remainder word
  // problems: full groups and the left over, how many are needed, circle the number of boxes), multdiv_tenframes (K: groups
  // of 10 in a picture, count the groups and count in 10s). The lesson's own words are params; the tier is the size (c).

  // ---- multdiv_whichop. params.kind: groups ("Circle the number sentence for 4 groups of 3."; params.lead "Circle {a}
  // groups of {b}." keeps the lesson's words), share ("Share 12 into 3 equal groups."), means ("Circle what 5 × 4 means."),
  // op (a story: circle × or ÷), times ("15 is 3 times as many as 5. Circle the equation.", lettered). params.ops: the
  // lesson's signs in its choices ('+×−'). The choices come in a new order each time; exactly one is right.
  // Tiers (c): numbers 2 to 5; 2 to 9; 6 to 12.
  var WO_TIERS = [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 2, hi: 9, simple: 1 }, { c: 2, lo: 6, hi: 12, simple: 1 }];
  var WO_SET = [['bags', 'bag', 'candies'], ['boxes', 'box', 'pens'], ['plates', 'plate', 'dates'], ['packs', 'pack', 'stickers'], ['trays', 'tray', 'cookies'], ['jars', 'jar', 'candies']];
  function woPair(r, t, need) {
    for (var i = 0; i < 400; i++) {
      var a = ri(r, t.lo, t.hi), b = ri(r, t.lo, t.hi);
      if (t.c === 1 && (Math.max(a, b) < 6 || Math.min(a, b) > 5)) continue;
      if (need && !need(a, b)) continue;
      return [a, b];
    }
    throw new Error('multdiv_whichop: no numbers');
  }
  D.multdiv_whichop = {
    label: 'Circle the number sentence or the operation', grades: ['G2', 'G3', 'G4'],
    defaults: { G2: 0, G3: 0, G4: 1 },
    tiers: function () { return WO_TIERS; },
    pick: function (r, t, P) {
      var kind = P.kind || 'groups', ops = String(P.ops || (kind === 'share' ? '÷−×' : '+×−'));
      if (kind === 'greater') {
        // two calculations with × 0 or × 1 (the number first or second); "They are equal." is the third choice
        var hi = [20, 99, 999][Math.min(2, t.c)], lo = [2, 21, 100][Math.min(2, t.c)], fs = ['a×0', '0×a', 'a×1', '1×a'], e = [];
        for (var j = 0; j < 2; j++) e.push([pick(r, fs), ri(r, lo, hi)]);
        if (r() < 0.4) e[1][1] = e[0][1];
        if (e[0][0] === e[1][0] && e[0][1] === e[1][1]) e[1][0] = e[0][0] === 'a×0' ? 'a×1' : 'a×0';
        return { kind: kind, e: e, a: e[0][1], b: e[1][1], ord: [0, 1, 2] };
      }
      var ab = woPair(r, t, function (a, b) { return a !== b && (ops.indexOf('−') < 0 || kind === 'share' || a > b) && (kind !== 'times' || a * b !== a + b); });
      var v = { kind: kind, a: ab[0], b: ab[1], ops: ops, set: ri(r, 0, WO_SET.length - 1), div: kind === 'op' ? r() < 0.5 : false, name: storyName(r) };
      var n = kind === 'times' ? 4 : kind === 'means' || kind === 'op' ? 2 : ops.length;
      v.ord = shuffle(r, Array.apply(null, { length: n }).map(function (x, i) { return i; }));
      return v;
    },
    build: function (v, P) {
      var a = v.a, b = v.b, p = a * b, items, right, prompt, story = '', steps, why, mistake, lett = false;
      if (v.kind === 'groups' || v.kind === 'share') {
        var sh = v.kind === 'share', x = sh ? p : a, y = sh ? b : b;
        // share: p shared into b groups (p ÷ b); groups: a groups of b (a × b)
        items = v.ops.split('').map(function (o) { return (sh ? fmt(p) : a) + ' ' + o + ' ' + (sh ? b : b); });
        right = v.ops.indexOf(sh ? '÷' : '×');
        prompt = sh ? fill4(P.lead || 'Share {n} into {b} equal groups. Circle the number sentence.', { n: fmt(p), b: b }) : fill4(P.lead || 'Circle the number sentence for {a} groups of {b}.', { a: a, b: b });
        steps = sh ? [{ text: 'Share means divide.', change: fmt(p) + ' shared into ' + b + ' groups', say: 'Sharing into equal groups is division.' },
          { text: 'The whole comes first.', change: fmt(p) + ' ÷ ' + b, say: 'Circle ' + fmt(p) + ' ÷ ' + b + '.' }]
          : [{ text: 'Equal groups means multiply.', change: a + ' groups of ' + b, say: a + ' groups of ' + b + ' is ' + a + ' times ' + b + '.' },
            { text: 'Find the × sentence.', change: a + ' × ' + b, say: 'Circle ' + a + ' × ' + b + '.' }];
        why = items.map(function (s, i) { return i === right ? '' : (s.indexOf('+') >= 0 ? 'adds the numbers' : s.indexOf('−') >= 0 ? 'takes away' : s.indexOf('×') >= 0 ? 'multiplies, but sharing divides' : 'divides, but equal groups multiply'); });
        mistake = 'Circling ' + items[right === 0 ? 1 : 0] + ': it does not show ' + (sh ? 'sharing' : 'equal groups') + '.';
      } else if (v.kind === 'greater') {
        var ex = v.e.map(function (x) { return x[0].replace('a', fmt(x[1])).replace('×', ' × '); });
        var ev = v.e.map(function (x) { return x[0].indexOf('0') >= 0 ? 0 : x[1]; });
        items = [ex[0], ex[1], 'They are equal.']; right = ev[0] === ev[1] ? 2 : ev[0] > ev[1] ? 0 : 1; lett = true;
        prompt = 'Which is greater? Circle it.';
        steps = [{ text: 'Times 0 makes 0. Times 1 keeps the number.', change: ex[0] + ' = ' + fmt(ev[0]) + ', ' + ex[1] + ' = ' + fmt(ev[1]), say: 'Do not work it out the long way.' },
          { text: 'Compare the two answers.', change: items[right], say: right === 2 ? 'They are the same.' : items[right] + ' is greater.' }];
        why = [right === 0 ? '' : ex[0] + ' = ' + fmt(ev[0]), right === 1 ? '' : ex[1] + ' = ' + fmt(ev[1]), right === 2 ? '' : 'they are not the same'];
        mistake = 'Thinking times 0 keeps the number.';
        p = Math.max(v.a, v.b);
      } else if (v.kind === 'means') {
        items = [a + ' groups of ' + b, a + ' + ' + b]; right = 0;
        prompt = fill4(P.lead || 'Circle what {a} × {b} means.', { a: a, b: b });
        steps = [{ text: 'The first number is the number of groups.', change: a + ' groups', say: a + ' × ' + b + ' means ' + a + ' groups of ' + b + '.' },
          { text: 'Circle the groups.', change: items[0], say: 'It is not ' + a + ' + ' + b + '.' }];
        why = ['', 'adds the numbers'];
        mistake = 'Circling ' + a + ' + ' + b + ': × is not +.';
      } else if (v.kind === 'op') {
        var s = WO_SET[v.set];
        story = v.div ? fmt(p) + ' ' + s[2] + ' go ' + (s[1] === 'plate' || s[1] === 'tray' ? 'on ' : 'into ') + a + ' ' + s[0] + '. Each ' + s[1] + ' gets the same. ' + v.name + ' wants to find how many ' + (s[1] === 'plate' || s[1] === 'tray' ? 'on' : 'in') + ' each ' + s[1] + '.'
          : 'There are ' + a + ' ' + s[0] + '. There are ' + b + ' ' + s[2] + (s[1] === 'plate' || s[1] === 'tray' ? ' on' : ' in') + ' each ' + s[1] + '. ' + v.name + ' wants to find how many ' + s[2] + ' in all.';
        items = ['×', '÷']; right = v.div ? 1 : 0;
        prompt = 'Circle × or ÷.';
        steps = v.div ? [{ text: 'The total is shared equally.', change: fmt(p) + ' into ' + a + ' ' + s[0], say: 'Sharing equally is division.' }, { text: 'Circle ÷.', change: '÷', say: fmt(p) + ' ÷ ' + a + ' = ' + b + '.' }]
          : [{ text: 'There are equal groups.', change: a + ' groups of ' + b, say: 'Equal groups, find the total: multiply.' }, { text: 'Circle ×.', change: '×', say: a + ' × ' + b + ' = ' + fmt(p) + '.' }];
        why = v.div ? ['the total is given, so we share it', ''] : ['', 'nothing is shared'];
        mistake = v.div ? 'Circling ×: the total is already given.' : 'Circling ÷: the groups are put together.';
      } else {
        // times: p is a times as many as b
        var big = Math.max(a, b), sm = Math.min(a, b);
        items = [fmt(p) + ' = ' + a + ' + ' + b, fmt(p) + ' = ' + a + ' × ' + b, b + ' = ' + a + ' × ' + fmt(p), fmt(p) + ' = ' + big + ' − ' + sm]; right = 1; lett = true;
        prompt = fill4(P.lead || '{p} is {a} times as many as {b}. Circle the equation.', { p: fmt(p), a: a, b: b });
        steps = [{ text: 'Times as many means multiply.', change: a + ' times ' + b, say: fmt(p) + ' is ' + a + ' groups of ' + b + '.' },
          { text: 'The total is on its own.', change: fmt(p) + ' = ' + a + ' × ' + b, say: 'Circle ' + fmt(p) + ' = ' + a + ' × ' + b + '.' }];
        why = ['adds, not times', '', 'the numbers are in the wrong places', 'takes away, not times'];
        mistake = 'Circling ' + fmt(p) + ' = ' + a + ' + ' + b + ': times as many is not more.';
      }
      var ord = v.ord && v.ord.length === items.length ? v.ord : items.map(function (x, i) { return i; });
      var its = ord.map(function (i) { return items[i]; }), wy = ord.map(function (i) { return why[i]; }), rt = ord.indexOf(right);
      return {
        story: story, prompt: prompt, frame: '', picture: '', ans: [items[right]],
        choices: lett ? { items: its, right: rt, why: wy } : { style: 'circle', items: its, right: rt, why: wy },
        steps: steps, mistake: mistake, meta: { kind: v.kind, max: p }
      };
    }
  };

  // ---- multdiv_remstory: remainder word problems. params.kind: left (full groups and the left over), up (how many are
  // needed for all: one more for the left over), upc (circle it: q, q r r, q + 1), seats (tables needed and the empty seats
  // at the last table). params.form (left): eq ("n ÷ k = [] r []"), lab (eq, then "Full boxes: []" "Left over: []"),
  // words ("[] full packs, [] bottles not packed"), fill (eq, then "[] boxes can be filled."); (up): unit ("[] boxes"), eq.
  // params.ctx: the lesson's things (RS_CTX). The left over is never 0. Tiers (c): n up to 50 (÷ 2 to 5); 2 digits (÷ 3
  // to 9); 3 digits (÷ 3 to 9); 4 digits (÷ 3 to 9); 3 digits ÷ 12 to 25; 4 digits ÷ 12 to 35.
  var RS_TIERS = [{ c: 0, lo: 11, hi: 50, dlo: 2, dhi: 5, simple: 1 }, { c: 1, lo: 51, hi: 99, dlo: 3, dhi: 9, simple: 1 }, { c: 2, lo: 100, hi: 999, dlo: 3, dhi: 9, simple: 1 },
    { c: 3, lo: 1000, hi: 9999, dlo: 3, dhi: 9, simple: 1 }, { c: 4, lo: 200, hi: 999, dlo: 12, dhi: 25, simple: 1 }, { c: 5, lo: 1000, hi: 9999, dlo: 12, dhi: 35, simple: 1 }];
  // [things, one holder, holders, put sentence ({N} name, {n} things, {k} per holder)]
  var RS_CTX = {
    pencils: ['pencils', 'box', 'boxes', '{N} packs {n} pencils in boxes of {k}.'],
    bottles: ['bottles', 'pack', 'packs', 'A shop has {n} water bottles. {N} packs them in packs of {k}.'],
    eggs: ['eggs', 'box', 'boxes', '{N} has {n} eggs. The eggs go in boxes of {k}.'],
    sticks: ['sticks', 'triangle', 'triangles', '{N} makes triangles with {n} sticks. Each triangle uses {k} sticks.'],
    cookies: ['cookies', 'box', 'boxes', '{N} bakes {n} cookies. 1 box holds {k} cookies.'],
    cupcakes: ['cupcakes', 'box', 'boxes', '{N} has {n} cupcakes. 1 box holds {k} cupcakes.'],
    visitors: ['people', 'ride', 'rides', '{n} people go on a ride with {N}. {k} people fit on the ride at a time.'],
    people: ['people', 'table', 'tables', '{n} people come to a party with {N}. Each table seats {k} people.']
  };
  D.multdiv_remstory = {
    label: 'Remainder word problems', grades: ['G4', 'G5'],
    defaults: { G4: 2, G5: 2 },
    tiers: function () { return RS_TIERS; },
    pick: function (r, t, P) {
      for (var i = 0; i < 400; i++) {
        var k = ri(r, t.dlo, t.dhi), n = ri(r, t.lo, t.hi), q = Math.floor(n / k), rem = n % k;
        if (!rem || q < 2 || (P.kind === 'upc' && rem === q)) continue;
        return { n: n, k: k, name: storyName(r) };
      }
      throw new Error('multdiv_remstory: no numbers');
    },
    build: function (v, P) {
      var kind = P.kind || 'left', c = RS_CTX[P.ctx] || RS_CTX[kind === 'seats' ? 'people' : kind === 'left' ? 'pencils' : 'cookies'];
      var n = v.n, k = v.k, q = Math.floor(n / k), rem = n % k, N = fmt(n), Q = fmt(q), story = fill4(c[3], { N: v.name, n: N, k: k });
      var th1 = { cookies: 'cookie', people: 'person', boxes: 'box' }[c[0]] || c[0].replace(/s$/, ''), over = rem === 1 ? th1 : c[0];
      var th = c[0], hs = c[2], div = N + ' ÷ ' + k + ' = ' + Q + ' r ' + rem;
      var steps = [{ text: 'Divide the things by the size of one ' + c[1] + '.', change: div, say: N + ' ÷ ' + k + ' is ' + Q + ' with ' + rem + ' left over.' }];
      var prompt, frame, ans, mistake, choices = null, ansText = null;
      if (kind === 'left') {
        prompt = P.ctx === 'sticks' ? 'How many triangles? How many sticks are left over?' : 'How many full ' + hs + '? How many ' + th + ' are left over?';
        var f = P.form || 'eq';
        if (f === 'words') { frame = '[] full ' + hs + ', [] ' + th + ' left over'; ans = [Q, String(rem)]; }
        else if (f === 'lab') { frame = N + ' ÷ ' + k + ' = [] r []\nFull ' + hs + ': []\nLeft over: []'; ans = [Q, String(rem), Q, String(rem)]; }
        else if (f === 'fill') { prompt = 'How many ' + hs + ' can be filled?'; frame = N + ' ÷ ' + k + ' = [] r []\n[] ' + hs + ' can be filled.'; ans = [Q, String(rem), Q]; }
        else { frame = N + ' ÷ ' + k + ' = [] r []'; ans = [Q, String(rem)]; }
        steps.push({ text: 'The quotient is the full ' + hs + '.', change: Q + ' full ' + hs, say: 'Each full ' + c[1] + ' has ' + k + '.' });
        steps.push({ text: 'The remainder is left over.', change: ans.join(', '), say: rem + ' ' + over + (rem === 1 ? ' is' : ' are') + ' left over.' });
        mistake = fmt(q + 1) + ' = counted the left over as a full ' + c[1] + '.';
      } else if (kind === 'seats') {
        prompt = 'How many ' + hs + ' are needed? How many empty seats are at the last ' + c[1] + '?';
        frame = N + ' ÷ ' + k + ' = [] r []\n' + cap4(hs) + ': []\nEmpty seats: []'; ans = [Q, String(rem), fmt(q + 1), String(k - rem)];
        steps.push({ text: 'The left over ' + over + (rem === 1 ? ' needs a ' : ' need a ') + c[1] + ' too.', change: Q + ' + 1 = ' + fmt(q + 1), say: 'One more ' + c[1] + ' for the ' + rem + ' left over.' });
        steps.push({ text: 'Find the empty seats at the last ' + c[1] + '.', change: k + ' − ' + rem + ' = ' + (k - rem) + '; ' + ans.join(', '), say: k + ' seats, ' + rem + ' ' + over + '.' });
        mistake = Q + ' ' + hs + ' = forgot the ' + (rem === 1 ? 'person' : 'people') + ' left over.';
      } else {
        prompt = 'How many ' + hs + ' are needed for all the ' + th + '?';
        steps.push({ text: 'The left over ' + over + (rem === 1 ? ' needs' : ' need') + ' one more ' + c[1] + '.', change: Q + ' + 1 = ' + fmt(q + 1), say: rem + ' ' + over + (rem === 1 ? ' still needs a ' : ' still need a ') + c[1] + '.' });
        if (kind === 'upc') {
          prompt += ' Circle it.'; frame = ''; ans = [fmt(q + 1)];
          var items = [Q, Q + ' r ' + rem, fmt(q + 1)];
          choices = { items: items, right: 2, why: ['the ' + rem + ' left over ' + over + (rem === 1 ? ' has no ' : ' have no ') + c[1], 'there is no part of a ' + c[1], ''] };
          steps.push({ text: 'Circle it.', change: fmt(q + 1), say: 'We need ' + fmt(q + 1) + ' ' + hs + '.' });
        } else {
          frame = (P.form === 'eq' ? N + ' ÷ ' + k + ' = [] r []\n' : '') + '[] ' + hs; ans = (P.form === 'eq' ? [Q, String(rem)] : []).concat([fmt(q + 1)]);
          steps.push({ text: 'Write the ' + hs + ' needed.', change: fmt(q + 1) + ' ' + hs, say: 'We need ' + fmt(q + 1) + ' ' + hs + '.' });
        }
        mistake = Q + ' = forgot the ' + rem + ' ' + over + ' left over.';
      }
      var out = { story: story, prompt: prompt, frame: frame, picture: '', ans: ans, join: ', ', leak: ans.length > 1 ? 'joined' : '', steps: steps, mistake: mistake, meta: { n: n, k: k, max: n } };
      if (choices) out.choices = choices;
      return out;
    }
  };

  // ---- multdiv_tenframes (K): k groups of 10 in a picture; count the groups, then count in 10s. params.form: frames
  // ("I have [] full ten frames. I have [] in total."), trays ("[] trays of 10 muffins", "[] muffins"), groups
  // ("[] groups of 10", "[] apples in all"). Picture: each group is a frame of 2 rows of 5 (data-part="ten").
  // Tiers (c): 1 group; 2 to 4; 5 to 7; 8 to 10 groups.
  var TFR_TIERS = [{ c: 0, lo: 1, hi: 1, simple: 1 }, { c: 1, lo: 2, hi: 4, simple: 1 }, { c: 2, lo: 5, hi: 7, simple: 1 }, { c: 3, lo: 8, hi: 10, simple: 1 }];
  var TFR_FORM = {
    frames: { obj: 'counter', noun: 'counters', ask: 'How many counters?', frame: 'I have [] full ten frames.\nI have [] in total.', box: '#ffffff', unit: 'full ten frames' },
    trays: { obj: 'muffin', noun: 'muffins', ask: 'How many muffins?', frame: '[] trays of 10 muffins\n[] muffins', box: '#e9d3b0', unit: 'trays' },
    groups: { obj: 'apple', noun: 'apples', ask: 'How many apples?', frame: '[] groups of 10\n[] apples in all', box: '#fff8e1', unit: 'groups' }
  };
  function muffin5(x, y, s) {
    var w = s * 0.62, h = s * 0.34;
    return '<g data-obj="muffin"><path d="M' + (x - w / 2) + ' ' + y + ' L' + (x + w / 2) + ' ' + y + ' L' + (x + w * 0.36) + ' ' + (y + h) + ' L' + (x - w * 0.36) + ' ' + (y + h) + ' Z" fill="#c98a4b" stroke="#222" stroke-width="1.3"/>' +
      '<ellipse cx="' + x + '" cy="' + y + '" rx="' + w * 0.56 + '" ry="' + s * 0.24 + '" fill="#8b5a2b" stroke="#222" stroke-width="1.3"/></g>';
  }
  function tenFramesPic5(k, form, perMax) {
    var F = TFR_FORM[form] || TFR_FORM.frames, s = 30, W = 5 * s + 12, H = 2 * s + 12, gap = 18, per = perMax ? Math.min(k, perMax) : k <= 4 ? k : k <= 6 ? 3 : 4 /* 5 in a row printed small */, body = '';
    for (var g = 0; g < k; g++) {
      var x0 = 6 + (g % per) * (W + gap), y0 = 6 + Math.floor(g / per) * (H + gap), cell = '';
      cell += '<rect x="' + x0 + '" y="' + y0 + '" width="' + W + '" height="' + H + '" rx="8" fill="' + F.box + '" stroke="#222" stroke-width="2.5"/>';
      for (var i = 0; i < 10; i++) {
        var cx = x0 + 6 + (i % 5) * s + s / 2, cy = y0 + 6 + Math.floor(i / 5) * s + s / 2;
        if (form === 'frames') cell += '<rect x="' + (cx - s / 2) + '" y="' + (cy - s / 2) + '" width="' + s + '" height="' + s + '" fill="none" stroke="#222" stroke-width="1.2"/>' + '<g data-obj="counter">' + ctr(cx, cy, s * 0.36, C.red) + '</g>';
        else cell += form === 'trays' ? muffin5(cx, cy - 2, s) : thing4(F.obj, cx, cy, s * 0.95);
      }
      body += '<g data-part="ten">' + cell + '</g>';
    }
    var cols = Math.min(k, per), rows = Math.ceil(k / per);
    return svgWrap(12 + cols * W + (cols - 1) * gap, 12 + rows * H + (rows - 1) * gap, body, 'groups of ten');
  }
  D.multdiv_tenframes = {
    label: 'Groups of 10: count the groups, count in 10s', grades: ['K', 'G1'],
    defaults: { K: 1, G1: 1 },
    tiers: function () { return TFR_TIERS; },
    pick: function (r, t) { return { k: ri(r, t.lo, t.hi) }; },
    build: function (v, P) {
      var F = TFR_FORM[P.form] || TFR_FORM.frames, k = v.k, tot = 10 * k;
      return {
        prompt: F.ask, frame: F.frame, picture: tenFramesPic5(k, P.form || 'frames'), ans: [String(k), String(tot)], join: ', ', leak: 'joined',
        steps: [{ text: 'Count the ' + F.unit + '.', change: k + ' ' + (k === 1 ? F.unit.replace(/s$/, '') : F.unit), say: 'Touch each one. Each has 10.' },
          { text: 'Count in 10s.', change: countList(10, k), say: 'Say a ten for each one.' },
          { text: 'Write both numbers.', change: k + ', ' + tot, say: 'There are ' + tot + ' ' + F.noun + '.' }],
        mistake: k + ' ' + (k === 1 ? F.noun.replace(/s$/, '') : F.noun) + ' = counted the ' + F.unit + ', not the ' + F.noun + '.', meta: { k: k, max: tot }
      };
    }
  };
  // ---- multdiv_twofacts with params.mix: one × fact and one ÷ fact for the array (G2 3 and 4 times tables)
  (function () {
    var base = D.multdiv_twofacts.build;
    D.multdiv_twofacts.build = function (v, P) {
      var o = base(v, P);
      if (!P.mix) return o;
      var a = v.a, b = v.b, p = a * b;
      o.prompt = P.mix === 2 ? 'Here is an array: ' + a + ' rows of ' + b + '. Write a × fact and a ÷ fact.' : 'Write one × fact and one ÷ fact for the array.';
      o.frame = '[] × [] = []\n[] ÷ [] = []';
      o.ans = [a, b, p, p, a, b].map(String);
      o.steps = [o.steps[0], o.steps[1], { text: 'Share the total into the rows.', change: p + ' ÷ ' + a + ' = ' + b, say: p + ' shared into ' + a + ' rows is ' + b + ' in each.' }];
      o.mistake = (a + b) + ' = added the rows and the columns.';
      o.meta.answerText = a + ' × ' + b + ' = ' + p + ', ' + p + ' ÷ ' + a + ' = ' + b + ' (or ' + b + ' × ' + a + ' = ' + p + ', ' + p + ' ÷ ' + b + ' = ' + a + ')';
      return o;
    };
  })();
  // ---- multdiv_timesas with params.form (round 5): the lesson's own ask. fill ("Fill in both numbers.", no equation
  // given), one (one sentence), div ("How many times as many? | 20 ÷ 4 = [] 20 is [] times as many as 4."), eq ("24 is 6
  // times as many as 4. Write the equation. | [] = [] × []"), sent ("Write a sentence and an equation. | 10 is [] times as
  // many as 2. 10 = [] × []"), story ("Ali has 3 cards. Bilal has 4 times as many cards as Ali. | 12 = [] × [] ...").
  (function () {
    var base = D.multdiv_timesas.build, basePick = D.multdiv_timesas.pick;
    var TA_SET = [['cards', 'card'], ['stickers', 'sticker'], ['marbles', 'marble'], ['books', 'book'], ['shells', 'shell']];
    D.multdiv_timesas.pick = function (r, t, P) {
      var v = basePick.call(this, r, t, P);
      if (P.form === 'story') { v.n1 = storyName(r); do { v.n2 = storyName(r); } while (v.n2 === v.n1); v.set = ri(r, 0, TA_SET.length - 1); }
      return v;
    };
    D.multdiv_timesas.build = function (v, P) {
      var o = base(v, P), a = v.a, b = v.b, p = a * b, f = P.form;
      if (!f) return o;
      var sen = p + ' is [] times as many as ' + b + '.';
      if (f === 'fill') { o.prompt = 'Fill in both numbers.'; return o; }
      o.steps = [o.steps[0], { text: p + ' is ' + a + ' groups of ' + b + '.', change: p + ' = ' + a + ' × ' + b, say: 'How many ' + b + 's make ' + p + '? ' + a + '.' }];
      if (f === 'one') { o.prompt = 'Fill in the number.'; o.frame = sen; o.ans = [String(a)]; o.leak = ''; }
      else if (f === 'div') { o.prompt = 'How many times as many?'; o.frame = p + ' ÷ ' + b + ' = []\n' + sen; o.ans = [String(a), String(a)]; }
      else if (f === 'eq') { o.prompt = p + ' is ' + a + ' times as many as ' + b + '. Write the equation.'; o.frame = '[] = [] × []'; o.ans = [String(p), String(a), String(b)]; }
      else if (f === 'sent') { o.prompt = 'Write a sentence and an equation.'; o.frame = sen + '\n' + p + ' = [] × []'; o.ans = [String(a), String(a), String(b)]; }
      else if (f === 'story') {
        var s = TA_SET[v.set || 0];
        o.story = v.n1 + ' has ' + b + ' ' + s[0] + '. ' + v.n2 + ' has ' + a + ' times as many ' + s[0] + ' as ' + v.n1 + '.';
        o.prompt = 'Complete.'; o.frame = p + ' = [] × []\n' + sen; o.ans = [String(a), String(b), String(a)];
      }
      o.steps[1].change += '; ' + o.ans.join(', ');
      o.mistake = taMistake(a, b);
      return o;
    };
  })();
  // ---- multdiv_estimate (round 5): estimates. params.kind: mul ("Estimate 4,812 × 2. Circle the closest." the choices 10
  // times apart; params.lead the lesson's words, params.n 3 or 4 choices), sub ("Which is the best estimate of 720 − 290?"
  // round to the nearest 100; choices 100 apart and the sum), notmore ("Circle the one that is not more than 96. 4 × 20 = 80
  // 4 × 30 = 120"), div ("Estimate 834 ÷ 18. | 800 ÷ 20 = []"). Numbers are never near a rounding edge.
  // Tiers (c): mul 3 digits × 1 digit, 4 digits × 1 digit, 4 digits × 2 digits; sub 3 digits, 4 digits; notmore ÷ 2 to 5,
  // 6 to 9, 11 to 25; div 3 digits ÷ 2 digits (to 20 to 50), 4 digits ÷ 2 digits.
  var ES_TIERS = { mul: [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }], sub: [{ c: 0, simple: 1 }, { c: 1, simple: 1 }],
    notmore: [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }], div: [{ c: 0, simple: 1 }, { c: 1, simple: 1 }],
    // round 6: then (estimate first, then the exact product): 2 digits × 2 digits (each to the nearest 10), 4 digits × 1 digit
    // (to the nearest 100), 4 digits × 2 digits (the thousands, and the nearest 10)
    then: [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }] };
  function esNear(r, lead, p) { var u = Math.pow(10, p), off = ri(r, -Math.floor(u * 0.28), Math.floor(u * 0.28)); return lead * u + off; }
  D.multdiv_estimate = {
    label: 'Estimate: circle the closest, round and work it out', grades: ['G4', 'G5'],
    defaults: { G4: 1, G5: 1 },
    // kind then at G4: the top tier (4-digit × 2-digit) is Grade 5, so a G4 lesson below it gets no Harder step past c1
    tiers: function (P) { var ts = ES_TIERS[P.kind] || ES_TIERS.mul; return P.kind === 'then' && P.grade === 'G4' && !(P.c >= 2) ? ts.slice(0, 2) : ts; },
    defaultTier: function (P) { return P.kind === 'sub' || P.kind === 'div' ? 0 : 1; },
    pick: function (r, t, P) {
      var kind = ES_TIERS[P.kind] ? P.kind : 'mul', c = t.c;
      for (var i = 0; i < 400; i++) {
        if (kind === 'mul') {
          var la = ri(r, 1, 9), a = esNear(r, la, c === 0 ? 2 : 3), b, rb;
          if (c < 2) { b = ri(r, 2, 9); rb = b; } else { rb = 10 * ri(r, 2, 9); b = rb + ri(r, -3, 3); if (b === rb) continue; }
          if (a === la * Math.pow(10, c === 0 ? 2 : 3) || la * rb < 2 || String(a).length !== (c === 0 ? 3 : 4)) continue;
          var n = P.n === 4 ? 4 : 3, ra0 = la * Math.pow(10, c === 0 ? 2 : 3), e0 = ra0 * rb, oks = [];
          // the smallest choice stays a whole number of 10 or more
          for (var at0 = 1; at0 < n; at0++) if (e0 % Math.pow(10, at0) === 0 && e0 / Math.pow(10, at0) >= 10) oks.push(at0);
          if (!oks.length) continue;
          return { kind: kind, a: a, b: b, ra: ra0, rb: rb, at: oks[ri(r, 0, oks.length - 1)], n: n };
        }
        if (kind === 'sub') {
          var p = c === 0 ? 2 : 3, ra2 = ri(r, 4, 9), rs = ri(r, 1, ra2 - 2), x = esNear(r, ra2, p), y = esNear(r, rs, p);
          if (x % Math.pow(10, p) === 0 || y % Math.pow(10, p) === 0 || String(x).length !== p + 1 || String(y).length !== p + 1) continue;
          // the choices are 1 step apart: the rounded one must also be the closest to the exact answer (673 − 426 = 247 is closer to 200 than to 300)
          if (Math.abs((x - y) - (ra2 - rs) * Math.pow(10, p)) > 0.4 * Math.pow(10, p)) continue;
          // where the best estimate sits among the 3 choices in a row (the sum is the 4th); with rs 1 the sum would be a 4th step up
          var at2 = ri(r, 0, ra2 - rs >= 3 ? 2 : 1);
          if (at2 === 0 && rs === 1) at2 = 1;
          return { kind: kind, a: x, b: y, ra: ra2 * Math.pow(10, p), rb: rs * Math.pow(10, p), at: at2 };
        }
        if (kind === 'then') {
          var off = function (lo, hi) { var o = ri(r, lo, hi); return r() < 0.5 ? -o : o; }, ta, tb, tra, trb;
          if (c === 0) { tra = 10 * ri(r, 2, 9); trb = 10 * ri(r, 2, 9); ta = tra + off(1, 4); tb = trb + off(1, 4); }
          else if (c === 1) { tra = 100 * ri(r, 11, 99); trb = ri(r, 3, 9); ta = tra + off(1, 30); tb = trb; if (tra % 1000 === 0) continue; }
          else { tra = 1000 * ri(r, 2, 8); trb = 10 * ri(r, 2, 6); ta = tra + off(50, 280); tb = trb + off(1, 4); }
          if (ta === tb || ta % 10 === 0) continue;
          return { kind: kind, a: ta, b: tb, ra: tra, rb: trb };
        }
        if (kind === 'notmore') {
          var k = c === 0 ? ri(r, 2, 5) : c === 1 ? ri(r, 6, 9) : ri(r, 11, 25), m = ri(r, 1, 9) * 10, lo2 = k * m, n2 = ri(r, lo2 + 1, lo2 + k * 10 - 1);
          return { kind: kind, k: k, m: m, n: n2, sw: r() < 0.5 };
        }
        var d0 = 10 * ri(r, 2, 5), q = c === 0 ? ri(r, 11, 49) : ri(r, 110, 490), n0 = d0 * q, dd = d0 + ri(r, -3, 3), nn = n0 + ri(r, -Math.floor(n0 * 0.02), Math.floor(n0 * 0.02));
        if (q % 10 === 0 || dd === d0 || nn === n0 || (c === 0) !== (n0 < 1000) || n0 >= 10000) continue;
        // the lesson rounds the number to the nearest 100 (834 to 800): keep n0 a multiple of 100 and nn rounding to it
        if (n0 % 100 || Math.round(nn / 100) * 100 !== n0) continue;
        return { kind: 'div', a: nn, b: dd, ra: n0, rb: d0 };
      }
      throw new Error('multdiv_estimate: no numbers');
    },
    build: function (v, P) {
      var A = fmt(v.a), B = fmt(v.b);
      if (v.kind === 'then') {
        // params.form: given ("Find 3,504 × 5. Estimate first: 3,500 × 5 = 17,500."), first ("Estimate first: 40 × 20. Then work
        // out 35 × 23."), est ("Find 4,267 × 34. Estimate first. | Estimate: 4,000 × 30 = []")
        var est2 = v.ra * v.rb, ex2 = v.a * v.b, RA = fmt(v.ra), RB = fmt(v.rb), f3 = P.form || 'est', pr3, fr3, an3;
        if (f3 === 'given') { pr3 = 'Find ' + A + ' × ' + B + '. Estimate first: ' + RA + ' × ' + RB + ' = ' + fmt(est2) + '.'; fr3 = A + ' × ' + B + ' = []'; an3 = [fmt(ex2)]; }
        else if (f3 === 'first') { pr3 = 'Estimate first: ' + RA + ' × ' + RB + '. Then work out ' + A + ' × ' + B + '.'; fr3 = RA + ' × ' + RB + ' = []\n' + A + ' × ' + B + ' = []'; an3 = [fmt(est2), fmt(ex2)]; }
        else if (f3 === 'thenmul') { pr3 = 'Estimate ' + A + ' × ' + B + '. Then multiply.'; fr3 = 'Estimate: ' + RA + ' × ' + RB + ' = []\n' + A + ' × ' + B + ' = []'; an3 = [fmt(est2), fmt(ex2)]; }
        else { pr3 = 'Find ' + A + ' × ' + B + '. Estimate first.'; fr3 = 'Estimate: ' + RA + ' × ' + RB + ' = []\n' + A + ' × ' + B + ' = []'; an3 = [fmt(est2), fmt(ex2)]; }
        return { prompt: pr3, frame: fr3, picture: '', ans: an3, join: ', ', leak: an3.length > 1 ? 'joined' : '',
          steps: [{ text: 'Estimate with the rounded numbers.', change: RA + ' × ' + RB + ' = ' + fmt(est2), say: A + ' is about ' + RA + '. ' + B + ' is about ' + RB + '.' },
            { text: 'Work out the exact answer.', change: A + ' × ' + B + ' = ' + fmt(ex2), say: 'Use the column method.' },
            { text: 'Check it is close to the estimate.', change: fmt(ex2) + ' is close to ' + fmt(est2), say: 'The answer makes sense.' }],
          mistake: v.b >= 10 ? fmt(v.a * (v.b % 10) + v.a * Math.floor(v.b / 10)) + ' = forgot the 0 for the tens.' :
            est2 !== ex2 ? fmt(est2) + ' = wrote the estimate, not the exact answer.' : fmt(v.a + v.b) + ' = added, not multiplied.', meta: { max: v.a } };
      }
      if (v.kind === 'notmore') {
        var f1 = v.k + ' × ' + v.m + ' = ' + fmt(v.k * v.m), f2 = v.k + ' × ' + (v.m + 10) + ' = ' + fmt(v.k * (v.m + 10)), its = v.sw ? [f2, f1] : [f1, f2], rt = v.sw ? 1 : 0;
        var wy = ['', '']; wy[1 - rt] = fmt(v.k * (v.m + 10)) + ' is more than ' + fmt(v.n);
        return { prompt: 'Circle the one that is not more than ' + fmt(v.n) + '.', frame: '', picture: '', ans: [f1], choices: { style: 'circle', items: its, right: rt, why: wy },
          steps: [{ text: 'Look at each answer.', change: fmt(v.k * v.m) + ' and ' + fmt(v.k * (v.m + 10)), say: 'Which is not more than ' + fmt(v.n) + '?' },
            { text: 'Circle the one that is not more.', change: f1, say: fmt(v.k * v.m) + ' is less than ' + fmt(v.n) + '.' }],
          mistake: 'Circling the one that is more than ' + fmt(v.n) + '.', meta: { max: v.n } };
      }
      if (v.kind === 'div') {
        var e = v.ra / v.rb;
        return { prompt: 'Estimate ' + A + ' ÷ ' + B + '.', frame: fmt(v.ra) + ' ÷ ' + v.rb + ' = []', picture: '', ans: [fmt(e)],
          steps: [{ text: 'Round the numbers.', change: A + ' is about ' + fmt(v.ra) + ', ' + B + ' is about ' + v.rb, say: 'Round to numbers that divide easily.' },
            { text: 'Divide the rounded numbers.', change: fmt(v.ra) + ' ÷ ' + v.rb + ' = ' + fmt(e), say: 'The answer is about ' + fmt(e) + '.' }],
          mistake: fmt(e * 10) + ' = put one 0 too many.', meta: { max: v.a } };
      }
      var est = v.kind === 'mul' ? v.ra * v.rb : v.ra - v.rb, opts, at = v.at, q = A + (v.kind === 'mul' ? ' × ' : ' − ') + B;
      if (v.kind === 'sub' && P.form === 'work') {
        // "Estimate 680 − 410. Round to the nearest 100. | 680 − 410 ≈ [] − [] = []" (params.near: the rounding said and the numbers in the frame)
        var u = v.ra >= 1000 ? '1,000' : '100';
        return { prompt: 'Estimate ' + q + '.' + (P.near ? ' Round to the nearest ' + u + '.' : ''), frame: (P.near ? q + ' ' : '') + '≈ [] − [] = []', picture: '',
          ans: [fmt(v.ra), fmt(v.rb), fmt(est)],
          steps: [{ text: 'Round each number to the nearest ' + u + '.', change: fmt(v.ra) + ' and ' + fmt(v.rb), say: A + ' is about ' + fmt(v.ra) + '. ' + B + ' is about ' + fmt(v.rb) + '.' },
            { text: 'Subtract the rounded numbers.', change: fmt(v.ra) + ' − ' + fmt(v.rb) + ' = ' + fmt(est), say: 'The estimate is ' + fmt(est) + '.' }],
          mistake: fmt(v.ra + v.rb) + ' = added, not subtracted.', meta: { max: v.a } };
      }
      if (v.kind === 'mul') { opts = []; for (var i = 0; i < v.n; i++) opts.push(est * Math.pow(10, i - at)); }
      else { var st = 100 * Math.pow(10, String(v.ra).length - 3); at = v.at == null ? 1 : v.at; opts = [est - at * st, est + (1 - at) * st, est + (2 - at) * st, v.ra + v.rb]; }
      var items = opts.map(fmt), lead = v.kind === 'mul' ? fill4(P.lead || 'Estimate {a} × {b}. Circle the closest.', { a: A, b: B }) : fill4(P.lead || 'Which is the best estimate of {a} − {b}? Circle it.', { a: A, b: B });
      var why = items.map(function (x, i) { return i === at ? '' : x + ' is far from ' + q; });
      return { prompt: lead, frame: '', picture: '', ans: [fmt(est)], choices: { items: items, right: at, why: why },
        steps: [{ text: 'Round each number.', change: fmt(v.ra) + (v.kind === 'mul' ? ' × ' : ' − ') + fmt(v.rb), say: A + ' is about ' + fmt(v.ra) + '. ' + B + ' is about ' + fmt(v.rb) + '.' },
          { text: 'Work out the rounded numbers.', change: fmt(est), say: 'The best estimate is ' + fmt(est) + '.' }],
        mistake: v.kind === 'mul' ? 'Picking a choice with one 0 too many or too few.' : fmt(v.ra + v.rb) + ' = added, not subtracted.', meta: { max: Math.max(v.a, v.b) } };
    }
  };
  D.multdiv_estimate.demo = [{ label: 'G5 Multiply 4-digit by 2-digit: the best estimate', params: { grade: 'G5', kind: 'mul', n: 4, lead: 'Which is the best estimate for {a} × {b}? Circle.', tier: 2 },
    values: { kind: 'mul', a: 2031, b: 29, ra: 2000, rb: 30, at: 2, n: 4 }, src: 'G5 Multiply_up_to_a_4_digit_number_by_a_2_digit_number youdo 3: "Which is the best estimate for 2,031 × 29? Circle."' },
    { label: 'G5 Mental calculations: estimate a difference', params: { grade: 'G5', kind: 'sub', form: 'work', near: 1, tier: 0 }, values: { kind: 'sub', a: 680, b: 410, ra: 700, rb: 400 },
      src: 'G5 Mental_calculations_and_estimation wedo 2: "Estimate 680 − 410. Round to the nearest 100."' }];
  D.multdiv_whichop.demo = [{ label: 'G3 One-step problems: circle the number sentence for 4 groups of 3', params: { grade: 'G3', kind: 'groups', ops: '+×−', tier: 0 }, values: { kind: 'groups', a: 4, b: 3, ops: '+×−', set: 0, ord: [0, 1, 2] },
    src: 'G3 One_step_multiplication_and_division_word_problems prereq 1: "Circle the number sentence for 4 groups of 3. 4 + 3  4 × 3  4 − 3"' },
    { label: 'G4 Times as many: circle the equation', params: { grade: 'G4', kind: 'times', tier: 0 }, values: { kind: 'times', a: 3, b: 5, ops: '+×−', set: 0, ord: [0, 1, 2, 3] },
      src: 'G4 Multiplicative_comparison_times_as_many youdo 3: "15 is 3 times as many as 5. Circle the equation."' }];
  D.multdiv_remstory.demo = [{ label: 'G4 Solve problems: full boxes and the left over', params: { grade: 'G4', kind: 'left', form: 'lab', ctx: 'pencils', tier: 2 }, values: { n: 735, k: 6, name: 'Noor' },
    src: 'G4 Solve_problems_mult_and_div wedo 1: "Pencils are packed in boxes of 6. There are 735 pencils. How many full boxes? How many pencils are left over?"' },
    { label: 'G5 Long division with remainders: circle how many boxes', params: { grade: 'G5', kind: 'upc', ctx: 'cupcakes', tier: 4 }, values: { n: 380, k: 15, name: 'Noor' },
      src: 'G5 Long_division_with_remainders wedo 3: "380 cupcakes go in boxes. 1 box holds 15. How many boxes are needed for all the cupcakes? Circle it."' }];
  D.multdiv_tenframes.demo = [{ label: 'K Count in 10s: trays of 10 muffins', params: { grade: 'K', form: 'trays', tier: 1 }, values: { k: 3 },
    src: 'K Count_in_10s youdo 1: "How many muffins? | [] trays of 10 muffins"' }];
  // ======================================================================== ROUND 5 END

  // ======================================================================== ROUND 6 (Dec 18, night)
  // multdiv_multistep: two-step stories in the lesson's own frame (G2 to G5). params.form: mulmul (a × b, then × c), muldiv
  // (a × b, then ÷ d), change (buy, pay with a note, find the change), sum (a × p + b × q), divmul (the price of 1, then of k),
  // empty (rows × seats, then the empty ones), compare (who has more: circle the name), enough (is it enough: circle Yes or
  // No), upcost (packs needed for all, then the cost). params.ctx: the lesson's story; params.fr: its frame. The tier is the
  // size (c): 0 small facts, 1 times-table facts, 2 one 2-digit number, 3 two 2-digit or a 3-digit number, 4 bigger.
  var MS_CS = { mulmul: [0, 1, 2, 3, 4], muldiv: [0, 1, 2, 3, 4], change: [0, 1, 2, 3, 4], sum: [1, 2, 3, 4], divmul: [1, 2, 3, 4], empty: [2, 3, 4],
    compare: [0, 1, 2, 3], enough: [0, 1, 2], upcost: [1, 2, 3, 4] };
  var MS_CTX = {
    packbox: ['bottles', 'cans', 'juice boxes', 'pens'], rows: ['eggs', 'chocolates', 'cupcakes'], shelves: [['library', 'bookcases', 'bookcase', 'shelves', 'shelf', 'books'], ['school', 'cupboards', 'cupboard', 'shelves', 'shelf', 'files']],
    tiles: [['floor', 'tiles', 'tile'], ['wall', 'tiles', 'tile'], ['garden', 'stones', 'stone']], share: ['stickers', 'cards', 'pencils', 'beads'], machines: [['toys', 'machine'], ['cups', 'machine'], ['balls', 'machine']],
    buy: [['notebook', 'notebooks'], ['pen', 'pens'], ['ruler', 'rulers'], ['book', 'books']], school: [['printer', 'printers'], ['laptop', 'laptops'], ['desk', 'desks'], ['camera', 'cameras']],
    raise: [['children', 'raise', 'How much do they raise altogether?'], ['classes', 'collect', 'How much do they collect altogether?']],
    buy2: [['tickets', 'drinks'], ['books', 'pens'], ['shirts', 'caps']], balls: [['football', 'footballs'], ['chair', 'chairs'], ['tablet', 'tablets']], laptops: [['laptop', 'laptops'], ['printer', 'printers'], ['table', 'tables']],
    car: [['parking lot', 'spaces', 'cars are parked', 'Find the number of empty spaces.', 'Empty spaces']], cinema: [['movie theater', 'seats', 'people sit down', 'Find the number of empty seats.', 'Empty seats']],
    packets: [['packets', 'stickers'], ['boxes', 'pens'], ['bags', 'marbles']], combos: [['bands', 'clips'], ['shirts', 'caps'], ['cones', 'flavors']],
    pencils: [['Pencils', 'sets', 'children', 'The teacher', 'Are there enough pencils?']], juice: [['juice', 'bottle', 'liters']],
    cakes: [['cakes', 'box']], balloons: [['Balloons', 'packs', 'pack', 'balloons']]
  };
  function msPick(r, form, c) {
    var R = function (lo, hi) { return ri(r, lo, hi); }, v = null;
    for (var i = 0; i < 500 && !v; i++) {
      if (form === 'mulmul') {
        var a = c === 0 ? R(2, 5) : c === 1 ? R(2, 6) : c === 2 ? R(2, 9) : c === 3 ? R(11, 30) : R(31, 60);
        var b = c === 0 ? R(2, 5) : c === 1 ? R(2, 6) : c === 2 ? R(2, 9) : c === 3 ? R(11, 30) : R(11, 40);
        var cc = c === 0 ? R(2, 5) : c === 1 ? R(3, 9) : c === 2 ? R(11, 30) : c === 3 ? R(11, 30) : R(11, 40);
        if (c === 1 && Math.max(a, b, cc) < 6) continue;
        if (a === b && b === cc) continue;
        v = { a: a, b: b, c: cc };
      } else if (form === 'muldiv') {
        a = c === 0 ? R(2, 5) : c <= 3 ? R(2, 9) : R(11, 40);
        b = c === 0 ? R(2, 5) : c === 1 ? R(2, 9) : c === 2 ? R(11, 30) : c === 3 ? 100 * R(1, 9) : R(11, 60);
        var d = c === 0 ? R(2, 5) : R(2, 9), p = a * b;
        if (c === 1 && Math.max(a, b, d) < 6) continue;
        if (p % d || p / d < 2 || d === a || d === b || a === b) continue;
        v = { a: a, b: b, d: d };
      } else if (form === 'change') {
        a = c === 0 ? R(2, 5) : R(2, 9);
        var pr = c === 0 ? R(2, 5) : c === 1 ? R(6, 12) : c === 2 ? R(13, 99) : c === 3 ? R(101, 999) : R(1001, 2499);
        var Ys = c === 0 ? [20, 50] : c === 1 ? [20, 50, 100] : c === 2 ? [100, 200, 500, 1000] : c === 3 ? [1000, 2000, 5000, 10000] : [5000, 10000, 20000, 50000];
        var Y = Ys.filter(function (y) { return y > a * pr; })[0];
        if (!Y || pr % 10 === 0 || a === pr || Y === 2 * a * pr) continue;  // change must not equal the cost (the common mistake)
        v = { a: a, p: pr, Y: Y };
      } else if (form === 'sum') {
        a = c <= 2 ? R(2, 9) : c === 3 ? R(11, 20) : R(21, 60); b = c <= 2 ? R(2, 9) : c === 3 ? R(2, 20) : R(21, 60);
        pr = c === 1 ? R(2, 9) : R(11, 99); var q = c === 1 ? R(2, 9) : R(11, 99);
        if (a === b || pr === q) continue;
        v = { a: a, b: b, p: pr, q: q };
      } else if (form === 'divmul') {
        var n = c <= 3 ? R(2, 9) : R(11, 30), u = c === 1 ? R(2, 12) : c === 2 ? R(13, 99) : R(10, 99) * 10, k = R(2, 9);
        if (k === n || u === n) continue;
        v = { n: n, u: u, k: k };
      } else if (form === 'empty') {
        a = c === 2 ? R(11, 30) : c === 3 ? R(11, 60) : R(100, 400); b = c === 2 ? R(3, 9) : R(11, 30);
        var tot = a * b, P = R(Math.ceil(tot / 3), tot - 5);
        if (a === b || P % 10 === 0 && c < 4) continue;
        if (c === 4) P = 10 * Math.floor(P / 10);
        v = { a: a, b: b, P: P };
      } else if (form === 'compare') {
        var f = function () { return c === 0 ? pick(r, [2, 3, 4, 5, 10]) : R(2, 9); };
        a = f(); b = c >= 2 ? R(11, 30) : f(); cc = f(); d = c >= 2 ? R(11, 30) : f();
        if (c === 3) { a = R(11, 30); cc = R(11, 30); }
        var x = a * b, y = cc * d;
        if (a === cc || b === d || a === b && cc === d || x === y || Math.abs(x - y) > 0.3 * Math.max(x, y)) continue;
        if (a === d && b === cc) continue;
        if (c === 1 && Math.max(a, b, cc, d) < 6) continue;
        v = { a: a, b: b, c: cc, d: d };
      } else if (form === 'enough') {
        k = c === 0 ? pick(r, [2, 5, 10]) : R(3, 9); n = c <= 1 ? R(3, 9) : R(11, 15);
        if (c === 1 && k === 5) continue;
        var yes = r() < 0.5, dl = R(1, 5), need = yes ? n * k - dl : n * k + dl;
        if (n === k || need < 3) continue;
        v = { k: k, n: n, need: need };
      } else if (form === 'upcost') {
        k = c <= 2 ? R(3, 9) : R(11, 25); need = c === 1 ? R(11, 60) : c === 2 ? R(61, 99) : c === 3 ? R(100, 999) : R(1000, 2999);
        pr = c <= 2 ? R(2, 9) : R(5, 20);
        if (need % k === 0 || need < 2 * k || pr === k) continue;
        v = { k: k, need: need, p: pr };
      }
    }
    if (!v) throw new Error('multdiv_multistep: no numbers for ' + form);
    return v;
  }
  // Grade 2 stays with times-table facts (c 0 and 1): a 2-digit × 1-digit Harder (c 2 and up) is above grade (round 7 fix);
  // a Grade 2 lesson whose own numbers are bigger keeps its own tier
  function msCs(P) {
    var cs = MS_CS[P.form] || MS_CS.mulmul;
    if (P.grade !== 'G2') return cs;
    var top = Math.max(1, P.c != null ? P.c : 1), g2 = cs.filter(function (c) { return c <= top; });
    return g2.length ? g2 : cs.slice(0, 1);
  }
  D.multdiv_multistep = {
    label: 'Two-step word problems', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return msCs(P).map(function (c) { return { c: c, simple: 1 }; }); },
    defaultTier: function (P) { var cs = msCs(P), i = cs.indexOf(P.c); return i >= 0 ? i : Math.floor(cs.length / 2); },
    pick: function (r, t, P) {
      var form = MS_CS[P.form] ? P.form : 'mulmul', v = msPick(r, form, t.c);
      v.set = ri(r, 0, 9); v.name = storyName(r);
      var o = K.NAMES.filter(function (x) { return x !== v.name; }); v.name2 = pick(r, o);
      return v;
    },
    build: function (v, P) {
      var form = MS_CS[P.form] ? P.form : 'mulmul', N = v.name, fr = P.fr || '', ctx = P.ctx, out;
      var L = function (list) { return list[v.set % list.length]; };
      if (form === 'mulmul') {
        var a = v.a, b = v.b, c = v.c, ab = a * b, abc = ab * c, story, prompt, th, unit = '';
        ctx = ctx || 'packbox';
        if (ctx === 'rows') { th = L(MS_CTX.rows); story = cap4(th) + ' come in boxes of ' + a + ' rows of ' + b + '.'; prompt = 'Find the ' + th + ' in ' + c + ' boxes.'; unit = th; }
        else if (ctx === 'shelves') { var s = L(MS_CTX.shelves); story = 'The ' + s[0] + ' has ' + a + ' ' + s[1] + '. Each ' + s[2] + ' has ' + b + ' ' + s[3] + '. Each ' + s[4] + ' has ' + c + ' ' + s[5] + '.'; prompt = 'Find the ' + s[5] + '.'; unit = s[5]; }
        else if (ctx === 'tiles') { s = L(MS_CTX.tiles); story = 'A ' + s[0] + ' has ' + a + ' rows of ' + b + ' ' + s[1] + '. Each ' + s[2] + ' costs QR ' + c + '.'; prompt = 'Find the cost of all the ' + s[1] + '.'; unit = s[1]; }
        else { th = L(MS_CTX.packbox); story = 'A pack has ' + a + ' ' + th + '. A box holds ' + b + ' packs. A shop orders ' + c + ' boxes.'; prompt = 'How many ' + th + '?'; unit = th; }
        var frame, ans;
        if (fr === 'n') { frame = a + ' × ' + b + ' = n, n = []\nn × ' + c + ' = []'; ans = [ab, abc]; }
        else if (fr === 'two') { frame = a + ' × ' + b + ' = []\n[] × ' + c + ' = [] ' + unit; ans = [ab, ab, abc]; }
        else if (fr === 'three') { frame = a + ' × ' + b + ' × ' + c + ' = [] ' + unit; ans = [abc]; }
        else if (fr === 'cost') { frame = a + ' × ' + b + ' = [] ' + unit + '\n[] × ' + c + ' = QR []'; ans = [ab, ab, abc]; }
        else { frame = ctx === 'tiles' ? 'QR []' : '[] ' + unit; ans = [abc]; }
        out = { story: story, prompt: prompt, frame: frame, ans: ans.map(fmt),
          steps: [{ text: 'Multiply the first two numbers.', change: a + ' × ' + b + ' = ' + fmt(ab), say: a + ' groups of ' + b + ' is ' + fmt(ab) + '.' },
            { text: 'Multiply by the last number.', change: fmt(ab) + ' × ' + c + ' = ' + fmt(abc), say: c + ' groups of ' + fmt(ab) + ' is ' + fmt(abc) + '.' }],
          mistake: fmt(a + b + c) + ' = added the numbers, not multiplied.', meta: { max: Math.max(a, b, c) } };
      } else if (form === 'muldiv') {
        a = v.a; b = v.b; var d = v.d; ab = a * b; var q = ab / d;
        ctx = ctx || 'share';
        if (ctx === 'machines') { s = L(MS_CTX.machines); story = a + ' machines make ' + s[0] + '. Each machine makes ' + fmt(b) + ' ' + s[0] + '. The ' + s[0] + ' are packed into ' + d + ' boxes equally.'; prompt = 'How many ' + s[0] + ' are in each box?'; th = s[0]; }
        else { th = L(MS_CTX.share); story = a + ' packs of ' + b + ' ' + th + ' are shared between ' + d + ' people.'; prompt = 'How many ' + th + ' does each person get?'; }
        if (fr === 'n') { frame = a + ' × ' + fmt(b) + ' = n, n = []\nn ÷ ' + d + ' = [] ' + th; ans = [ab, q]; }
        else { frame = '[] ' + th; ans = [q]; }
        out = { story: story, prompt: prompt, frame: frame, ans: ans.map(fmt),
          steps: [{ text: 'Find how many in all.', change: a + ' × ' + fmt(b) + ' = ' + fmt(ab), say: a + ' groups of ' + fmt(b) + ' is ' + fmt(ab) + '.' },
            { text: 'Share them equally.', change: fmt(ab) + ' ÷ ' + d + ' = ' + fmt(q), say: fmt(ab) + ' shared into ' + d + ' groups is ' + fmt(q) + ' each.' }],
          mistake: fmt(ab) + ' = stopped after the first step.', meta: { max: Math.max(a, b, d) } };
      } else if (form === 'change') {
        a = v.a; var p = v.p, Y = v.Y, cost = a * p;
        if (ctx === 'school') { s = L(MS_CTX.school); story = 'A school buys ' + a + ' ' + s[1] + ' at QR ' + fmt(p) + ' each. It pays with QR ' + fmt(Y) + '.'; prompt = 'Find the change.'; }
        else { s = L(MS_CTX.buy); story = '1 ' + s[0] + ' costs QR ' + fmt(p) + '. ' + N + ' buys ' + a + ' ' + s[1] + '. ' + N + ' pays with QR ' + fmt(Y) + '.'; prompt = 'How much change does ' + N + ' get?'; }
        out = { story: story, prompt: prompt, frame: 'QR []', ans: [fmt(Y - cost)],
          steps: [{ text: 'Find the cost.', change: a + ' × ' + fmt(p) + ' = ' + fmt(cost), say: a + ' things at QR ' + fmt(p) + ' cost QR ' + fmt(cost) + '.' },
            { text: 'Take the cost from the money paid.', change: fmt(Y) + ' − ' + fmt(cost) + ' = ' + fmt(Y - cost), say: 'The change is QR ' + fmt(Y - cost) + '.' }],
          mistake: fmt(cost) + ' = gave the cost, not the change.', meta: { max: Y } };
      } else if (form === 'sum') {
        a = v.a; b = v.b; p = v.p; q = v.q; var s1 = a * p, s2 = b * q;
        if (ctx === 'buy2') { s = L(MS_CTX.buy2); story = 'A class buys ' + a + ' ' + s[0] + ' at QR ' + p + ' each. Then it buys ' + b + ' ' + s[1] + ' at QR ' + q + ' each.'; prompt = 'Find how much it pays.'; }
        else { s = L(MS_CTX.raise); story = a + ' ' + s[0] + ' ' + s[1] + ' QR ' + p + ' each. ' + b + ' ' + s[0] + ' ' + s[1] + ' QR ' + q + ' each.'; prompt = s[2]; }
        out = { story: story, prompt: prompt, frame: 'QR []', ans: [fmt(s1 + s2)],
          steps: [{ text: 'Work out the first part.', change: a + ' × ' + p + ' = ' + fmt(s1), say: a + ' times QR ' + p + ' is QR ' + fmt(s1) + '.' },
            { text: 'Work out the second part.', change: b + ' × ' + q + ' = ' + fmt(s2), say: b + ' times QR ' + q + ' is QR ' + fmt(s2) + '.' },
            { text: 'Add the two parts.', change: fmt(s1) + ' + ' + fmt(s2) + ' = ' + fmt(s1 + s2), say: 'Altogether it is QR ' + fmt(s1 + s2) + '.' }],
          mistake: fmt(s1) + ' = forgot the second part.', meta: { max: Math.max(a, b, p, q) } };
      } else if (form === 'divmul') {
        var n = v.n, u = v.u, k = v.k, T = n * u;
        if (ctx === 'laptops') {
          s = L(MS_CTX.laptops); story = 'A school pays QR ' + fmt(T) + ' for ' + n + ' ' + s[1] + '. Each ' + s[0] + ' costs the same.'; prompt = 'Find the cost of 1 ' + s[0] + '. Then find the cost of ' + k + ' ' + s[1] + '.';
          frame = '1 ' + s[0] + ': QR []\n' + k + ' ' + s[1] + ': QR []'; ans = [u, u * k];
        } else {
          s = L(MS_CTX.balls); story = 'A school pays QR ' + fmt(T) + ' for ' + n + ' ' + s[1] + '. It buys ' + k + ' more ' + s[1] + ' at the same price.'; prompt = 'How much do the ' + k + ' ' + s[1] + ' cost?';
          frame = 'QR ' + fmt(T) + ' ÷ ' + n + ' = QR []\nQR [] × ' + k + ' = QR []'; ans = [u, u, u * k];
        }
        out = { story: story, prompt: prompt, frame: frame, ans: ans.map(fmt),
          steps: [{ text: 'Find the cost of 1.', change: fmt(T) + ' ÷ ' + n + ' = ' + fmt(u), say: 'Share QR ' + fmt(T) + ' into ' + n + ' equal parts.' },
            { text: 'Multiply by ' + k + '.', change: fmt(u) + ' × ' + k + ' = ' + fmt(u * k), say: k + ' of them cost QR ' + fmt(u * k) + '.' }],
          mistake: fmt(u) + ' = gave the cost of 1 only.', meta: { max: T } };
      } else if (form === 'empty') {
        a = v.a; b = v.b; var Pk = v.P, tt = a * b;
        s = ctx === 'cinema' ? MS_CTX.cinema[0] : MS_CTX.car[0];
        story = 'A ' + s[0] + ' has ' + a + ' rows of ' + b + ' ' + s[1] + '. ' + fmt(Pk) + ' ' + s[2] + '.';
        out = { story: story, prompt: s[3], frame: a + ' × ' + b + ' = []\n' + s[4] + ': []', ans: [fmt(tt), fmt(tt - Pk)],
          steps: [{ text: 'Find all the ' + s[1] + '.', change: a + ' × ' + b + ' = ' + fmt(tt), say: a + ' rows of ' + b + ' is ' + fmt(tt) + '.' },
            { text: 'Take away the full ones.', change: fmt(tt) + ' − ' + fmt(Pk) + ' = ' + fmt(tt - Pk), say: fmt(tt - Pk) + ' ' + s[1] + ' are empty.' }],
          mistake: fmt(tt) + ' = stopped after the first step.', meta: { max: tt } };
      } else if (form === 'compare') {
        a = v.a; b = v.b; c = v.c; d = v.d;
        var X = N, Yn = v.name2, x = a * b, y = c * d, win = x > y ? 0 : 1;
        if (ctx === 'combos') {
          s = L(MS_CTX.combos); story = X + ': ' + a + ' ' + s[0] + ', ' + b + ' ' + s[1] + '. ' + Yn + ': ' + c + ' ' + s[0] + ', ' + d + ' ' + s[1] + '.'; prompt = 'Who has more combinations? Circle.';
        } else {
          s = L(MS_CTX.packets); story = X + ' has ' + a + ' ' + s[0] + ' of ' + b + ' ' + s[1] + '. ' + Yn + ' has ' + c + ' ' + s[0] + ' of ' + d + ' ' + s[1] + '.'; prompt = 'Who has more? Circle.';
        }
        var who = [X, Yn];
        out = { story: story, prompt: prompt, frame: X + ': ' + a + ' × ' + b + '\n' + Yn + ': ' + c + ' × ' + d, ans: [who[win]],
          choices: { style: 'circle', items: who.slice(), right: win, why: win ? [X + ' has ' + x + ', less than ' + y, ''] : ['', Yn + ' has ' + y + ', less than ' + x] },
          steps: [{ text: 'Multiply for ' + X + '.', change: a + ' × ' + b + ' = ' + x, say: X + ' has ' + x + '.' },
            { text: 'Multiply for ' + Yn + '.', change: c + ' × ' + d + ' = ' + y, say: Yn + ' has ' + y + '.' },
            { text: 'Compare. Circle the name.', change: Math.max(x, y) + ' > ' + Math.min(x, y) + ', so ' + who[win], say: who[win] + ' has more.' }],
          mistake: 'Looking at one number only, not the product.', meta: { max: Math.max(a, b, c, d) } };
      } else if (form === 'enough') {
        k = v.k; n = v.n; var need = v.need, have = n * k, ok = have >= need;
        if (ctx === 'juice') {
          story = 'A bottle holds ' + k + ' liters of juice. ' + N + ' needs ' + need + ' liters. ' + N + ' has ' + n + ' bottles.'; prompt = 'Is that enough? Circle Yes or No.';
        } else {
          story = 'Pencils come in sets of ' + k + '. There are ' + need + ' children. The teacher has ' + n + ' sets.'; prompt = 'Are there enough pencils? Circle Yes or No.';
        }
        out = { story: story, prompt: prompt, frame: n + ' × ' + k, ans: [ok ? 'Yes' : 'No'],
          choices: { style: 'circle', items: YN4.slice(), right: ok ? 0 : 1, why: ok ? ['', fmt(have) + ' is more than ' + need] : [fmt(have) + ' is less than ' + need, ''] },
          steps: [{ text: 'Find how many there are.', change: n + ' × ' + k + ' = ' + have, say: n + ' groups of ' + k + ' is ' + have + '.' },
            { text: 'Compare with ' + need + '.', change: have + (ok ? ' > ' : ' < ') + need + ', so ' + (ok ? 'Yes' : 'No'), say: ok ? 'That is enough.' : 'That is not enough.' }],
          mistake: 'Comparing ' + n + ' with ' + need + ', not ' + have + '.', meta: { max: need } };
      } else {
        k = v.k; need = v.need; p = v.p; q = Math.floor(need / k); var rem = need % k, bx = q + 1;
        if (ctx === 'balloons') {
          story = 'Balloons come in packs of ' + k + '. 1 pack costs QR ' + p + '. ' + N + ' needs ' + fmt(need) + ' balloons.'; frame = 'QR []'; ans = [bx * p];
        } else {
          story = 'A box of ' + k + ' cakes costs QR ' + p + '. ' + N + ' needs ' + fmt(need) + ' cakes.'; frame = fmt(need) + ' ÷ ' + k + ' = [] r []\nBoxes: []\nCost: QR []'; ans = [q, rem, bx, bx * p];
        }
        out = { story: story, prompt: 'How much does ' + N + ' pay?', frame: frame, ans: ans.map(fmt),
          steps: [{ text: 'Divide to find the packs.', change: fmt(need) + ' ÷ ' + k + ' = ' + fmt(q) + ' r ' + rem, say: 'There are ' + rem + ' left over.' },
            { text: 'The left over need one more.', change: fmt(q) + ' + 1 = ' + fmt(bx), say: N + ' needs ' + fmt(bx) + '.' },
            { text: 'Multiply by the price.', change: fmt(bx) + ' × ' + p + ' = ' + fmt(bx * p), say: N + ' pays QR ' + fmt(bx * p) + '.' }],
          mistake: fmt(q * p) + ' = forgot the ' + rem + ' left over.', meta: { max: need } };
      }
      out.picture = '';
      if (!out.choices) { out.join = ', '; out.leak = 'joined'; }
      return out;
    }
  };
  // ---- multdiv_repadd (G2 to G4): equal groups as repeated addition. params.form: total ("Find the total. 5 + 5 + 5 = []"),
  // add ("Add the 2s."), asmul ("Write as a multiplication. 5 + 5 + 5 = [] × 5"), both ("Write the addition and the
  // multiplication. 3 + 3 + 3 = [] / [] × 3 = []"), read (an array of n rows: "Read the rows. 5 + 5 + 5 = [] / 3 × 5 = []"),
  // groups (the groups drawn: "Look at the groups. 5 + 5 + 5 = [] / [] × 5 = []"). Tiers (c): groups of 2, 5 or 10 (2 to 5
  // groups); of 3, 4 (3 to 5 groups); of 6 to 9 (3 to 6 groups).
  // round 7: a lowest tier of 2 groups (5 + 5), so tier 0 lessons get an Easier
  var RA_TIERS = [{ c: 'e', ks: [2, 5, 10], lo: 2, hi: 2, simple: 1 }, { c: 0, ks: [2, 5, 10], lo: 3, hi: 5, simple: 1 }, { c: 1, ks: [3, 4], lo: 3, hi: 5, simple: 1 }, { c: 2, ks: [6, 7, 8, 9], lo: 3, hi: 6, simple: 1 }];
  function raArray(n, k) {
    var s = Math.min(34, Math.floor(420 / Math.max(k, 1))), body = '';
    for (var i = 0; i < n; i++) {
      var row = '';
      for (var j = 0; j < k; j++) row += ctr(8 + j * s + s / 2, 8 + i * s + s / 2, s * 0.38, C.red);
      body += '<g data-part="row">' + row + '</g>';
    }
    return svgWrap(16 + k * s, 16 + n * s, body, 'an array of counters');
  }
  D.multdiv_repadd = {
    label: 'Equal groups: repeated addition and multiplication', grades: ['G2', 'G3', 'G4'],
    defaults: { G2: 1, G3: 2, G4: 2 },
    tiers: function () { return RA_TIERS; },
    pick: function (r, t, P) {
      for (var i = 0; i < 200; i++) {
        var k = pick(r, t.ks), n = ri(r, t.lo, t.hi);
        if (n === k && (P.form === 'asmul' || P.form === 'both' || P.form === 'groups')) continue;
        return { n: n, k: k, name: storyName(r) };
      }
      throw new Error('multdiv_repadd: no numbers');
    },
    build: function (v, P) {
      var n = v.n, k = v.k, t = n * k, f = P.form || 'total', sum = [];
      for (var i = 0; i < n; i++) sum.push(k);
      var add = sum.join(' + '), prompt, frame, ans, story = '', pic = '';
      if (f === 'asmul') { prompt = 'Write as a multiplication.'; frame = add + ' = [] × ' + k; ans = [n]; }
      else if (f === 'both') { prompt = 'Write the addition and the multiplication.'; frame = add + ' = []\n[] × ' + k + ' = []'; ans = [t, n, t]; }
      else if (f === 'read') { story = v.name + ' makes an array of counters.'; prompt = 'Read the rows.'; frame = add + ' = []\n' + n + ' × ' + k + ' = []'; ans = [t, t]; pic = raArray(n, k); }
      else if (f === 'groups') { prompt = 'Look at the groups.'; frame = add + ' = []\n[] × ' + k + ' = []'; ans = [t, n, t]; pic = groupsPic(n, k); }
      else { prompt = f === 'add' ? 'Add the ' + k + 's.' : 'Find the total.'; frame = add + ' = []'; ans = [t]; }
      var steps = [{ text: 'Count the groups of ' + k + '.', change: n + ' groups of ' + k, say: 'There are ' + n + ' ' + k + 's.' },
        { text: 'Count in ' + k + 's.', change: countList(k, n), say: 'Count in ' + k + 's with me.' }];
      steps.push({ text: f === 'asmul' ? 'Write the number of groups.' : 'Write the total.', change: f === 'asmul' ? add + ' = ' + n + ' × ' + k : f === 'total' || f === 'add' ? add + ' = ' + t : n + ' × ' + k + ' = ' + t + '; ' + ans.join(', '), say: n + ' groups of ' + k + ' is ' + t + '.' });
      return { story: story, prompt: prompt, frame: frame, picture: pic, ans: ans.map(String), join: ', ', leak: ans.length > 1 ? 'joined' : '', steps: steps,
        mistake: f === 'asmul' ? k + ' = wrote the number in each group, not the number of groups.' : n + k === t ? (t + k) + ' = added one ' + k + ' too many.' : (n + k) + ' = added the number of groups to ' + k + '.', meta: { n: n, k: k, max: t } };
    }
  };

  // ---- multdiv_placediv (G4): divide one place at a time. params.form: place ("Find 648 ÷ 2, one place at a time." Each
  // digit divides with none left over: 6 hundreds ÷ 2 = [] hundreds ...), digit ("Find 552 ÷ 6. Write the digit in the
  // hundreds place." or "What goes in the tens place?": the digit there is 0, then the answer). params.at: the place named
  // (hundreds or tens). Tiers (c): 3 digits; 4 digits; 4 digits with greater divisors.
  // round 7: a lowest tier (2 digits one place at a time; ÷ 2 for the 0 digit), so tier 0 lessons get an Easier
  var PDV_TIERS = [{ c: 'e', d: 2, pb: [2, 4], db: [2, 2], simple: 1 }, { c: 0, d: 3, pb: [2, 3], db: [3, 9], simple: 1 }, { c: 1, d: 4, pb: [2, 2], db: [3, 5], simple: 1 }, { c: 2, d: 4, pb: [3, 4], db: [6, 9], simple: 1 }];
  var PDV_PLACE = ['ones', 'tens', 'hundreds', 'thousands'];
  D.multdiv_placediv = {
    label: 'Divide one place at a time', grades: ['G4'],
    defaults: { G4: 1 },
    tiers: function () { return PDV_TIERS; },
    pick: function (r, t, P) {
      var f = P.form || 'place';
      for (var i = 0; i < 600; i++) {
        var b = ri(r, t.pb[0], t.pb[1]), q, a, ds;
        if (f === 'place') {
          ds = []; for (var j = 0; j < t.d; j++) ds.push(ri(r, 1, Math.floor(9 / b)));
          q = Number(ds.join('')); a = q * b;
          if (String(a).length !== t.d || new Set(ds).size < 2) continue;
          return { a: a, b: b };
        }
        // digit: the quotient has a 0 in the place named (a 0 the student must write): the greatest place when it holds fewer
        // than b (552 ÷ 6: 5 hundreds, no 6s), else a 0 digit in the quotient (9,306 ÷ 3 = 3,102: 0 tens)
        var at = P.at === 'tens' ? 1 : 2, nd7 = Math.max(t.d, at + 1), lead = at === nd7 - 1;
        b = ri(r, t.db[0], t.db[1]);
        q = ri(r, Math.ceil(Math.pow(10, nd7 - 1) / b), Math.floor((Math.pow(10, nd7) - 1) / b));
        a = q * b;
        if (String(a).length !== nd7) continue;
        if (lead ? Math.floor(a / Math.pow(10, at)) >= b : Math.floor(q / Math.pow(10, at)) % 10 !== 0) continue;
        if (!lead && String(q).replace(/0/g, '').length < String(q).length - 1) continue; // one 0 only
        return { a: a, b: b, at: at };
      }
      throw new Error('multdiv_placediv: no numbers');
    },
    build: function (v, P) {
      var a = v.a, b = v.b, q = a / b, A = fmt(a);
      if ((P.form || 'place') === 'place') {
        var s = String(a), lines = [], ans = [];
        for (var i = 0; i < s.length; i++) {
          var pl = PDV_PLACE[s.length - 1 - i], d = Number(s[i]), x = d / b;
          lines.push(d + ' ' + pl + ' ÷ ' + b + ' = [] ' + pl); ans.push(x);
        }
        lines.push(A + ' ÷ ' + b + ' = []'); ans.push(fmt(q));
        return { prompt: 'Find ' + A + ' ÷ ' + b + ', one place at a time.', frame: lines.join('\n'), picture: '', ans: ans.map(String), join: ', ', leak: 'joined',
          steps: [{ text: 'Divide each place by ' + b + '.', change: s.split('').map(function (d) { return d + ' ÷ ' + b + ' = ' + d / b; }).join(', '), say: 'Start with the greatest place.' },
            { text: 'Put the places together.', change: A + ' ÷ ' + b + ' = ' + fmt(q) + '; ' + ans.map(String).join(', '), say: 'The answer is ' + fmt(q) + '.' }],
          mistake: fmt(q * 10) + ' = wrote a 0 that is not there.', meta: { max: a } };
      }
      var pa = v.at != null ? v.at : P.at, at = pa === 1 || pa === 'tens' ? 1 : 2, name = PDV_PLACE[at],   // a lesson's own problem names the place
          dig = Math.floor(q / Math.pow(10, at)) % 10;
      var prompt = 'Find ' + A + ' ÷ ' + b + '. ' + (at === 2 ? 'Write the digit in the hundreds place.' : 'What goes in the tens place?');
      return { prompt: prompt, frame: 'In the ' + name + ' place I write []\n' + A + ' ÷ ' + b + ' = []', picture: '', ans: [String(dig), fmt(q)], join: ', ', leak: 'joined',
        steps: [{ text: 'Look at the ' + name + '.', change: 'no group of ' + b + ' fits, so 0', say: 'There are not enough ' + name + ' to share. Write 0 and exchange.' },
          { text: 'Divide the rest, one place at a time.', change: A + ' ÷ ' + b + ' = ' + fmt(q) + '; 0, ' + fmt(q), say: 'Keep the 0 so the places stay right.' }],
        mistake: /0/.test(String(q)) ? fmt(Number(String(q).replace(/0/g, ''))) + ' = left out the 0.'
          : 'Writing 1 in the ' + name + ' place: ' + (function (h) { return h + ' ' + (h === 1 ? name.replace(/s$/, '') : name); })(Math.floor(a / Math.pow(10, at))) + ' cannot make ' + b + ' groups, so write 0.', meta: { max: a } };
    }
  };
  demo('multdiv_multistep', 'G2, who has more?', 'G2', 1, { a: 7, b: 3, c: 3, d: 9, set: 0, name: 'Omar', name2: 'Eman' }, 'Grade 2 · The 3 times-table · You Do 6', { form: 'compare', ctx: 'packets', c: 1 });
  demo('multdiv_multistep', 'G3, change from QR 50', 'G3', 1, { a: 3, p: 12, Y: 50, set: 0, name: 'Ali', name2: 'Noor' }, 'Grade 3 · 12 times-table and division facts · You Do 7', { form: 'change', ctx: 'buy', c: 1 });
  demo('multdiv_multistep', 'G3, 3 × 4 × 5 books', 'G3', 0, { a: 3, b: 4, c: 5, set: 0, name: 'Ali', name2: 'Noor' }, 'Grade 3 · Multiply three numbers · You Do 6', { form: 'mulmul', ctx: 'shelves', fr: 'three', c: 0 });
  demo('multdiv_repadd', 'G2, read the rows', 'G2', 1, { n: 3, k: 5, name: 'Maha' }, 'Grade 2 · Use arrays · I Do', { form: 'read', c: 0 });
  demo('multdiv_repadd', 'G2, add and multiply', 'G2', 2, { n: 3, k: 3, name: 'Maha' }, 'Grade 2 · Multiply by 3 · You Do 2', { form: 'both', c: 1 });
  demo('multdiv_placediv', 'G4, 648 ÷ 2 by places', 'G4', 1, { a: 648, b: 2 }, 'Grade 4 · Short division · You Do', { form: 'place', c: 0 });
  demo('multdiv_placediv', 'G4, 9,306 ÷ 3 tens digit', 'G4', 2, { a: 9306, b: 3, at: 1 }, 'Grade 4 · Divide 4 digits by 1 digit · Exit 1', { form: 'digit', at: 'tens', c: 1 });
  demo('multdiv_estimate', 'G4, estimate first: 40 × 20', 'G4', 0, { kind: 'then', a: 35, b: 23, ra: 40, rb: 20 }, 'Grade 4 · Multiply 2-digit by 2-digit · We Do 0', { kind: 'then', form: 'first', c: 0 });
  // ======================================================================== ROUND 6 END

  // ======================================================================== ROUND 7 (regen-80 round 5, Dec 18 late night)
  // Count in 10s (K), circle the one that is the same (lettered), remainder questions, change the units, multiples,
  // two steps with 10s, mental + and − (G5), use factors, tens in a story, round the price and adjust.
  function shuf7(r, n) { return shuffle(r, Array.apply(null, { length: n }).map(function (x, i) { return i; })); }
  function lettered7(items, right, why, ord) {
    var o = ord && ord.length === items.length ? ord : items.map(function (x, i) { return i; });
    return { items: o.map(function (i) { return items[i]; }), right: o.indexOf(right), why: o.map(function (i) { return why[i] || ''; }) };
  }

  // ---- multdiv_count10 (K): count in 10s. params.form: name ("Circle fifty." 15 50), next ("10, 20, 30, ? Circle."
  // 31 40), nextq ("Count in 10s. What comes next? Circle." 20, 30, 40, ? / 41 50 60), say ("Saad starts at 6 and
  // counts in 10s. Will Saad say 26?" Yes No), frames ("Tiny says: There are 3 full ten frames, so there are 3
  // counters. Is Tiny right?" with the frames drawn), enough (groups of 10 drawn; "needs 40": Yes No).
  // Tiers (c): small; middle; big (each form reads its own sizes, C10).
  var C10_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  var TENW7 = { 2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty', 9: 'ninety' };
  var TEENW7 = { 2: 'twelve', 3: 'thirteen', 4: 'fourteen', 5: 'fifteen', 6: 'sixteen', 7: 'seventeen', 8: 'eighteen', 9: 'nineteen' };
  D.multdiv_count10 = {
    label: 'Count in 10s: circle, Yes or No', grades: ['K'],
    defaults: { K: 1 },
    tiers: function () { return C10_TIERS; },
    pick: function (r, t, P) {
      var f = P.form || 'next', c = t.c, name = storyName(r), v = { name: name, ord: shuf7(r, f === 'nextq' || (f === 'name' && c === 2) ? 3 : 2) };
      if (f === 'name') { v.k = c === 0 ? ri(r, 2, 3) : c === 1 ? ri(r, 4, 6) : ri(r, 7, 9); return v; }
      if (f === 'next' || f === 'nextq') {
        // three numbers counted in 10s, then the next one: c 0 from 0, c 1 from a ten, c 2 from a number that is not a ten
        v.s = c === 0 ? 0 : c === 1 ? 10 * ri(r, 1, 4) : ri(r, 1, 9) + 10 * ri(r, 0, 3);
        return v;
      }
      if (f === 'say') {
        v.s = c === 0 ? ri(r, 1, 4) : c === 1 ? ri(r, 5, 9) : ri(r, 1, 9) + 10 * ri(r, 1, 3);
        var top = c === 0 ? 50 : 99, j = ri(r, 1, Math.floor((top - v.s) / 10));
        v.truth = r() < 0.5;
        v.x = v.s + 10 * j;
        if (!v.truth) { var d = pick(r, [-2, -1, 1, 2]); v.x += d; if (v.x <= v.s + 1 || v.x > top) v.x -= 2 * d; }
        return v;
      }
      if (f === 'frames') {
        v.n = c === 0 ? 2 : c === 1 ? ri(r, 3, 5) : ri(r, 6, 9);
        v.truth = r() < 0.5;
        v.say = v.truth ? 10 * v.n : r() < 0.6 ? v.n : 10 * v.n + pick(r, [-1, 1]);
        return v;
      }
      // enough: k groups of 10, needs x (a ten)
      v.k = c === 0 ? ri(r, 2, 4) : c === 1 ? ri(r, 5, 7) : ri(r, 8, 9);
      v.truth = r() < 0.5;
      v.x = 10 * (v.truth ? ri(r, Math.max(2, v.k - 2), v.k) : ri(r, v.k + 1, Math.min(10, v.k + 2)));
      return v;
    },
    build: function (v, P) {
      var f = P.form || 'next', items, right, why, prompt, frame = '', story = '', pic = '', steps, mistake, it;
      if (f === 'name') {
        var k = v.k, w = TENW7[k];
        items = [String(10 + k), String(10 * k)]; why = [TEENW7[k] + ' is ' + (10 + k), ''];
        if (v.ord.length === 3) { items.push(String(10 * k + k)); why.push(w + '-' + ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'][k] + ' is ' + (11 * k)); }
        right = 1; prompt = 'Circle ' + w + '.';
        steps = [{ text: w + ' ends in ty.', change: w + ' is ' + k + ' tens', say: w + ' means ' + k + ' tens.' },
          { text: k + ' tens is ' + 10 * k + '.', change: String(10 * k), say: 'Circle ' + 10 * k + '.' }];
        mistake = 'Circling ' + (10 + k) + ': that is ' + TEENW7[k] + '.';
      } else if (f === 'next' || f === 'nextq') {
        var s = v.s, seq = [s, s + 10, s + 20], nx = s + 30;
        items = [String(nx + 1), String(nx)]; why = ['counted on 1, not 10', ''];
        if (f === 'nextq') { items.push(String(nx + 10)); why.push('jumped 2 tens'); }
        right = 1;
        if (f === 'nextq') { prompt = 'Count in 10s. What comes next? Circle.'; frame = seq.join(', ') + ', ?'; }
        else prompt = seq.join(', ') + ', ? Circle.';
        steps = [{ text: 'Each number is 10 more.', change: seq.join(', '), say: 'The tens go up by 1.' },
          { text: 'Add 10 to ' + seq[2] + '.', change: String(nx), say: 'Circle ' + nx + '.' }];
        mistake = 'Circling ' + (nx + 1) + ': counted on 1, not 10.';
      } else if (f === 'say' || f === 'frames' || f === 'enough') {
        items = YN4.slice(); right = v.truth ? 0 : 1; it = items[right]; why = ['', ''];
        if (f === 'say') {
          story = v.name + ' starts at ' + v.s + ' and counts in 10s.'; prompt = 'Will ' + v.name + ' say ' + v.x + '?';
          var list = []; for (var y = v.s; y <= Math.max(v.x, v.s) + 10 && list.length < 10; y += 10) list.push(y);
          steps = [{ text: 'Count in 10s from ' + v.s + '.', change: list.join(', '), say: 'The ones digit stays ' + (v.s % 10) + '.' },
            { text: 'Is ' + v.x + ' there?', change: it, say: v.truth ? v.x + ' is in the count.' : v.x + ' ends in ' + (v.x % 10) + ', not ' + (v.s % 10) + '.' }];
          why[1 - right] = v.truth ? 'the ones digit is ' + (v.s % 10) : v.x + ' does not end in ' + (v.s % 10);
          mistake = v.truth ? 'No: forgot that the ones digit stays the same.' : 'Yes: ' + v.x + ' is close, but the ones digit is not ' + (v.s % 10) + '.';
        } else if (f === 'frames') {
          story = 'Tiny says: There are ' + v.n + ' full ten frames, so there are ' + v.say + ' counters.';
          prompt = 'Is Tiny right? Circle Yes or No.'; pic = tenFramesPic5(v.n, 'frames', 3);
          steps = [{ text: 'Each full ten frame has 10.', change: v.n + ' tens', say: 'Count in 10s.' },
            { text: 'Count in 10s: ' + countList(10, v.n) + '.', change: 10 * v.n + ' counters', say: 'There are ' + 10 * v.n + ' counters.' },
            { text: v.truth ? 'Tiny is right.' : 'Tiny is not right.', change: it, say: 'Circle ' + it + '.' }];
          why[1 - right] = v.truth ? 'there are ' + 10 * v.n + ' counters' : 'there are ' + 10 * v.n + ' counters, not ' + v.say;
          mistake = v.truth ? 'No. There are ' + 10 * v.n + ' counters.' : 'Yes: ' + (v.say === v.n ? 'counted the frames, not the counters.' : 'counted one too ' + (v.say > 10 * v.n ? 'many.' : 'few.'));
        } else {
          story = v.name + ' has these groups of 10 apples. ' + v.name + ' needs ' + v.x + ' apples.'; prompt = 'Does ' + v.name + ' have enough?';
          pic = tenFramesPic5(v.k, 'groups', 3);
          steps = [{ text: 'Count the groups in 10s.', change: countList(10, v.k), say: v.name + ' has ' + 10 * v.k + ' apples.' },
            { text: 'Compare ' + 10 * v.k + ' and ' + v.x + '.', change: it, say: v.truth ? 'It is enough.' : 'It is not enough.' }];
          why[1 - right] = v.name + ' has ' + 10 * v.k;
          mistake = v.truth ? 'No: counted the groups, not the apples.' : 'Yes: ' + 10 * v.k + ' is less than ' + v.x + '.';
        }
        return { story: story, prompt: prompt, frame: frame, picture: pic, ans: [it], choices: { style: 'circle', items: items, right: right, why: why }, steps: steps, mistake: mistake, meta: { form: f } };
      }
      var L = lettered7(items, right, why, v.ord);
      return { story: story, prompt: prompt, frame: frame, picture: pic, ans: [items[right]], choices: { style: 'circle', items: L.items, right: L.right, why: L.why }, steps: steps, mistake: mistake, meta: { form: f } };
    }
  };

  // ---- multdiv_eqchoice (G3 to G5): circle the one that is the same (A, B, C, D). params.form: dist ("Which is the same
  // as 7 × 9?" 5 × 9 + 2 × 9), double ("Which fact is double 6 × 3?"), part ("Which part of 27 × 34 is 20 × 4?"), tens
  // ("Which one is equal to 7 × 500?"), adj ("Which is the same as 37 × 99?"), miss (Tiny uses only 2 parts of the area
  // model: what is missing?), div ("Find the missing number. 2,852 ÷ ___ = 124."), fpair ("Circle the factor pair of 14."),
  // way ("Circle the way that is the same as ÷ 8."), nine ("Is 261 divisible by 9? Circle the answer.").
  // The wrong choices are real mistakes. Tiers (c): small; middle (the lessons); big.
  var EQ_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  var EQ_DEF = { dist: 1, double: 1, part: 1, tens: 1, adj: 1, miss: 1, div: 1, fpair: 1, way: 0, nine: 1 };
  function eqPick(r, f, c) {
    var a, b, p, q, its, why, i;
    if (f === 'dist') {
      // a = p + q; a × b = p × b + q × b
      a = c === 2 ? pick(r, [11, 12]) : ri(r, 6, 9); p = a > 10 ? 10 : 5; q = a - p; b = c === 0 ? ri(r, 2, 5) : c === 1 ? ri(r, 6, 10) : ri(r, 3, 9);
      if (a === b) b = b === 10 ? 9 : b + 1;
      return { a: a, b: b, items: [p + ' × ' + b + ' + ' + q, p + ' × ' + b + ' + ' + q + ' × ' + b, a + ' + ' + b, p + ' + ' + q + ' × ' + b], right: 1,
        why: ['adds ' + q + ', not ' + q + ' × ' + b, '', 'adds, not times', 'forgets ' + p + ' × ' + b] };
    }
    if (f === 'double') {
      for (i = 0; i < 200; i++) {
        a = c === 0 ? ri(r, 2, 5) : c === 1 ? ri(r, 6, 9) : ri(r, 10, 12); b = c === 0 ? ri(r, 2, 3) : c === 1 ? ri(r, 2, 5) : ri(r, 3, 6);
        if (a === b || b === 2 * a || 2 * b === a) continue;
        its = [a + ' × ' + 3 * b, a + ' × ' + 2 * b, 2 * a + ' × ' + a, b + ' × ' + b];
        var vals = [3 * a * b, 2 * a * b, 2 * a * a, b * b];
        if (vals.filter(function (x) { return x === 2 * a * b; }).length !== 1 || new Set(its).size !== 4) continue;
        return { a: a, b: b, items: its, right: 1, why: ['that is 3 times ' + b, '', 'doubles ' + a + ' and changes ' + b, 'uses ' + b + ' twice'] };
      }
    }
    if (f === 'part' || f === 'miss') {
      for (i = 0; i < 300; i++) {
        var t1 = c === 0 ? ri(r, 1, 2) : c === 1 ? ri(r, 2, 5) : ri(r, 6, 9), o1 = c === 0 ? ri(r, 1, 4) : c === 1 ? ri(r, 2, 9) : ri(r, 6, 9);
        var t2 = c === 0 ? ri(r, 1, 2) : c === 1 ? ri(r, 2, 5) : ri(r, 6, 9), o2 = c === 0 ? ri(r, 1, 4) : c === 1 ? ri(r, 2, 9) : ri(r, 6, 9);
        if (c === 1 && Math.max(t1, t2) < 3) continue;
        a = 10 * t1 + o1; b = 10 * t2 + o2;
        var parts = [100 * t1 * t2, 10 * t1 * o2, 10 * o1 * t2, o1 * o2];
        if (a === b || new Set(parts).size < 4) continue;
        if (f === 'miss') return { a: a, b: b, t1: t1, o1: o1, t2: t2, o2: o2, items: [10 * t1 + ' × ' + o2 + ' and ' + o1 + ' × ' + 10 * t2, 'Nothing', a + ' + ' + b], right: 0, why: ['', 'the area model has 4 parts', 'adds, not times'] };
        return { a: a, b: b, ask: [10 * t1, o2], items: parts.map(fmt), right: 1, why: [fmt(10 * t1) + ' × ' + fmt(10 * t2), '', o1 + ' × ' + fmt(10 * t2), o1 + ' × ' + o2] };
      }
    }
    if (f === 'tens') {
      // a × (b × 10^k): the right one splits it as a × b × 10^k
      a = ri(r, 3, 9); b = ri(r, 2, 9); var z = c === 0 ? 10 : c === 1 ? 100 : 1000;
      if (a === b) b = b === 9 ? 8 : b + 1;
      return { a: a, b: b, z: z, items: [a + ' × ' + b + ' × ' + fmt(z / 10), a + ' × ' + b + ' × ' + fmt(z), a + ' × ' + fmt(b * 10) + ' × ' + fmt(z)], right: 1,
        why: ['one 0 is missing', '', 'one 0 too many'] };
    }
    if (f === 'adj') {
      // a × 9 (99, 999) = a × 10 (100, 1,000) − a
      var m = c === 0 ? 9 : c === 1 ? 99 : 999, ten = m + 1;
      a = c === 0 ? ri(r, 12, 49) : c === 1 ? ri(r, 12, 89) : ri(r, 12, 89);
      if (a % 10 === 0 || a === m) a++;
      return { a: a, m: m, items: [fmt(a * ten) + ' − ' + m, fmt(a * ten) + ' − ' + a, fmt(a * ten) + ' + ' + a, a + ' + ' + m], right: 1,
        why: ['takes away ' + m + ', not 1 group of ' + a, '', 'adds 1 group, not takes it away', 'adds, not times'] };
    }
    if (f === 'div') {
      for (i = 0; i < 300; i++) {
        var d = c === 0 ? ri(r, 11, 19) : c === 1 ? ri(r, 21, 35) : ri(r, 36, 89); q = c === 0 ? ri(r, 21, 99) : ri(r, 101, c === 1 ? 299 : 999);
        var sw = Number(String(d).split('').reverse().join('')), wr = [d - 2, sw !== d && sw > 9 && sw % 10 !== 0 ? sw : d + 2, d + 10];
        if (new Set(wr.concat([d])).size < 4 || wr.some(function (x) { return x < 10; })) continue;
        its = [String(d), String(wr[0]), String(wr[1])];
        return { n: d * q, d: d, q: q, items: its, right: 0, why: ['', fmt(wr[0] * q) + ' ÷ ' + wr[0] + ' = ' + fmt(q), fmt(wr[1] * q) + ' ÷ ' + wr[1] + ' = ' + fmt(q)] };
      }
    }
    if (f === 'fpair') {
      for (i = 0; i < 300; i++) {
        var n = c === 0 ? ri(r, 6, 20) : c === 1 ? ri(r, 21, 50) : ri(r, 51, 100), fs = factorsOf(n).filter(function (y) { return y > 1 && y * y <= n; });
        if (!fs.length) continue;
        a = pick(r, fs); b = n / a;
        var w1 = [a + 1, b - 1], w2 = [a, b + 1];
        if (b - 1 < 2 || w1[0] * w1[1] === n || w2[0] * w2[1] === n || (w1[0] === w2[0] && w1[1] === w2[1])) continue;
        return { n: n, a: a, b: b, items: [a + ' × ' + b, w1[0] + ' × ' + w1[1], w2[0] + ' × ' + w2[1]], right: 0,
          why: ['', w1[0] + ' × ' + w1[1] + ' = ' + w1[0] * w1[1], w2[0] + ' × ' + w2[1] + ' = ' + w2[0] * w2[1]] };
      }
    }
    if (f === 'way') {
      for (i = 0; i < 300; i++) {
        var dv = pick(r, c === 0 ? [6, 8, 9, 10] : c === 1 ? [12, 14, 15, 16, 18] : [20, 24, 28, 30, 32, 36]);
        var fps = factorsOf(dv).filter(function (y) { return y > 1 && y < dv && y * y <= dv; }); if (!fps.length) continue;
        var x = pick(r, fps), sums = [];
        for (var u = 2; u <= dv - 2; u++) if (u * (dv - u) !== dv) sums.push([u, dv - u]);
        if (sums.length < 2) continue;
        var s1 = pick(r, sums), s2 = pick(r, sums);
        if (s1[0] === s2[0] || s1[0] === s2[1]) continue;
        its = ['÷ ' + x + ', then ÷ ' + dv / x, '÷ ' + s1[0] + ', then ÷ ' + s1[1], '÷ ' + s2[0] + ', then ÷ ' + s2[1]];
        if (new Set(its).size < 3) continue;
        return { d: dv, x: x, items: its, right: 0, why: ['', s1[0] + ' + ' + s1[1] + ' = ' + dv + ', but ' + s1[0] + ' × ' + s1[1] + ' = ' + s1[0] * s1[1], s2[0] + ' + ' + s2[1] + ' = ' + dv + ', but ' + s2[0] + ' × ' + s2[1] + ' = ' + s2[0] * s2[1]] };
      }
    }
    if (f === 'nine') {
      // a number ending in 1, 3, 5, 7 (odd), its digit sum a multiple of 9 or not
      for (i = 0; i < 300; i++) {
        var nn = c === 0 ? ri(r, 41, 99) : c === 1 ? ri(r, 101, 999) : ri(r, 1001, 9999);
        if (nn % 2 === 0) continue;
        var ds = String(nn).split('').reduce(function (s0, y) { return s0 + Number(y); }, 0), yes = nn % 9 === 0;
        if (r() < 0.5 !== yes && i < 250) continue;
        its = yes ? ['Yes, the digit sum is ' + ds, 'No, it ends in ' + (nn % 10), 'No, it is odd'] : ['No, the digit sum is ' + ds, 'Yes, it ends in ' + (nn % 10), 'Yes, it is odd'];
        return { n: nn, ds: ds, yes: yes, items: its, right: 0, why: ['', 'the ones digit does not tell us', 'odd numbers can be divisible by 9'] };
      }
    }
    throw new Error('multdiv_eqchoice: no numbers for ' + f);
  }
  D.multdiv_eqchoice = {
    label: 'Circle the one that is the same', grades: ['G3', 'G4', 'G5'],
    tiers: function () { return EQ_TIERS; },
    defaultTier: function (P) { return EQ_DEF[P.form || 'dist'] != null ? EQ_DEF[P.form || 'dist'] : 1; },
    pick: function (r, t, P) {
      var f = P.form || 'dist', v = eqPick(r, f, t.c);
      v.ord = shuf7(r, v.items.length); v.name = storyName(r);
      return v;
    },
    build: function (v, P) {
      var f = P.form || 'dist', prompt, story = '', steps, a = v.a, b = v.b, R = v.items[v.right];
      if (f === 'dist') {
        prompt = 'Which is the same as ' + a + ' × ' + b + '? Circle.';
        steps = [{ text: 'Split ' + a + ' into ' + (a > 10 ? 10 : 5) + ' and ' + (a - (a > 10 ? 10 : 5)) + '.', change: a + ' × ' + b + ' = ' + R, say: 'Both parts are groups of ' + b + '.' },
          { text: 'Check: ' + fmt(a * b) + '.', change: R, say: 'Circle ' + R + '.' }];
      } else if (f === 'double') {
        prompt = 'Which fact is double ' + a + ' × ' + b + '? Circle.';
        steps = [{ text: a + ' × ' + b + ' = ' + a * b + '. Double it.', change: String(2 * a * b), say: 'Double ' + a * b + ' is ' + 2 * a * b + '.' },
          { text: 'Double the ' + b + ' to ' + 2 * b + '.', change: R, say: a + ' groups of ' + 2 * b + ' is double ' + a + ' groups of ' + b + '.' }];
      } else if (f === 'part') {
        prompt = 'Which part of ' + a + ' × ' + b + ' is ' + fmt(v.ask[0]) + ' × ' + v.ask[1] + '? Circle it.';
        steps = [{ text: 'Find the 4 parts of the area model.', change: v.items.join(', '), say: 'Tens and ones times tens and ones.' },
          { text: 'Work out ' + fmt(v.ask[0]) + ' × ' + v.ask[1] + '.', change: R, say: 'Circle ' + R + '.' }];
      } else if (f === 'miss') {
        story = 'Tiny finds ' + a + ' × ' + b + ' with only ' + 10 * v.t1 + ' × ' + 10 * v.t2 + ' and ' + v.o1 + ' × ' + v.o2 + '.'; prompt = 'Circle what is missing.';
        steps = [{ text: 'The area model has 4 parts.', change: 10 * v.t1 + ' × ' + 10 * v.t2 + ', ' + 10 * v.t1 + ' × ' + v.o2 + ', ' + v.o1 + ' × ' + 10 * v.t2 + ', ' + v.o1 + ' × ' + v.o2, say: 'Tens and ones times tens and ones.' },
          { text: 'Two parts are missing.', change: R, say: 'Circle ' + R + '.' }];
      } else if (f === 'tens') {
        prompt = 'Which one is equal to ' + a + ' × ' + fmt(b * v.z) + '? Circle it.';
        steps = [{ text: fmt(b * v.z) + ' = ' + b + ' × ' + fmt(v.z) + '.', change: a + ' × ' + fmt(b * v.z) + ' = ' + R, say: 'Split off the 10s.' },
          { text: 'Check: ' + fmt(a * b * v.z) + '.', change: R, say: 'Circle ' + R + '.' }];
      } else if (f === 'adj') {
        prompt = 'Which is the same as ' + a + ' × ' + v.m + '? Circle.';
        steps = [{ text: v.m + ' is 1 less than ' + fmt(v.m + 1) + '.', change: a + ' × ' + fmt(v.m + 1) + ' = ' + fmt(a * (v.m + 1)), say: 'Multiply by ' + fmt(v.m + 1) + ' first.' },
          { text: 'Take away 1 group of ' + a + '.', change: R, say: 'Circle ' + R + '.' }];
      } else if (f === 'div') {
        prompt = 'Find the missing number. ' + fmt(v.n) + ' ÷ ___ = ' + fmt(v.q) + '. Circle it.';
        steps = [{ text: 'Use the inverse: ' + fmt(v.n) + ' ÷ ' + fmt(v.q) + '.', change: fmt(v.n) + ' ÷ ' + fmt(v.q) + ' = ' + v.d, say: 'Or try each card: ' + fmt(v.q) + ' × card.' },
          { text: 'Check: ' + fmt(v.q) + ' × ' + v.d + ' = ' + fmt(v.n) + '.', change: R, say: 'Circle ' + R + '.' }];
      } else if (f === 'fpair') {
        prompt = 'Circle the factor pair of ' + v.n + '.';
        steps = [{ text: 'Multiply each pair.', change: v.items.map(function (x) { var q = x.split(' × '); return x + ' = ' + q[0] * q[1]; }).join(', '), say: 'A factor pair multiplies to ' + v.n + '.' },
          { text: 'Find ' + v.n + '.', change: R, say: 'Circle ' + R + '.' }];
      } else if (f === 'way') {
        prompt = 'Circle the way that is the same as ÷ ' + v.d + '.';
        steps = [{ text: v.d + ' = ' + v.x + ' × ' + v.d / v.x + '.', change: R, say: 'The two numbers must multiply to ' + v.d + '.' },
          { text: 'Adding to ' + v.d + ' does not work.', change: R, say: 'Circle ' + R + '.' }];
      } else {
        prompt = 'Is ' + fmt(v.n) + ' divisible by 9? Circle the answer.';
        steps = [{ text: 'Add the digits.', change: String(v.n).split('').join(' + ') + ' = ' + v.ds, say: 'The digit sum tells us.' },
          { text: v.yes ? v.ds + ' is a multiple of 9.' : v.ds + ' is not a multiple of 9.', change: R, say: 'Circle ' + R + '.' }];
      }
      var L = lettered7(v.items, v.right, v.why, v.ord), wrong = v.items[v.right === 0 ? 1 : 0];
      return { story: story, prompt: prompt, frame: '', picture: '', ans: [R], choices: { items: L.items, right: L.right, why: L.why },
        steps: steps, mistake: 'Circling ' + wrong + ': ' + v.why[v.right === 0 ? 1 : 0] + '.', meta: { form: f } };
    }
  };

  // ---- multdiv_remq (G4, G5): remainder questions. params.form: greatest ("Write the greatest remainder you can have.
  // ÷ 7: [] ÷ 4: [] ÷ 9: []"), which ("Which division has a remainder of 2? Circle." four divisions in a row), fix ("Saad
  // says: 263 ÷ 3 = 86 r 5. Explain why Saad is wrong." 263 ÷ 3 = [] r []; The remainder must be less than []), can
  // ("Saad divides a number by 8. Saad gets a remainder of 9. Can Saad be right?" Yes No).
  // Tiers (c): small (2 digits, ÷ 2 to 5); the lessons (3 digits, ÷ 3 to 9); big (4 digits, ÷ 6 to 12).
  var RQ_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  D.multdiv_remq = {
    label: 'Remainders: the greatest, which one, fix it', grades: ['G4', 'G5'],
    defaults: { G4: 1, G5: 1 },
    tiers: function () { return RQ_TIERS; },
    pick: function (r, t, P) {
      var f = P.form || 'greatest', c = t.c, lo = [2, 3, 6][c], hi = [5, 9, 12][c], v = { name: storyName(r) };
      if (f === 'greatest') {
        // three divisors; the greatest sets the tier (to 5, 6 to 9, 10 to 12)
        for (var g = 0; g < 300; g++) {
          var ds = []; while (ds.length < 3) { var d = ri(r, [2, 3, 7][c], hi); if (ds.indexOf(d) < 0) ds.push(d); }
          if (Math.max.apply(null, ds) < [2, 6, 10][c]) continue;
          v.ds = ds; return v;
        }
      }
      if (f === 'which') {
        for (var i = 0; i < 300; i++) {
          v.d = ri(r, Math.max(4, lo), Math.max(5, hi)); v.n0 = ri(r, [11, 101, 1001][c], [95, 995, 9995][c]); v.rr = ri(r, 1, v.d - 1);
          var rs = [0, 1, 2, 3].map(function (k) { return (v.n0 + k) % v.d; });
          if (rs.indexOf(v.rr) < 0 || v.d === 10) continue;
          v.rs = rs; return v;
        }
      }
      if (f === 'fix') {
        for (var j = 0; j < 300; j++) {
          v.d = ri(r, lo, Math.min(hi, 9)); v.n = ri(r, [21, 101, 1001][c], [99, 999, 9999][c]); v.q = Math.floor(v.n / v.d); v.rr = v.n % v.d;
          if (v.q < 3 || v.d === 10 || v.rr === 0) continue;
          return v;
        }
      }
      // can: divisor d (2 to 5, 6 to 9, 10 to 12), remainder said
      v.d = ri(r, [2, 6, 10][c], hi); v.truth = r() < 0.5;
      v.rr = v.truth ? ri(r, 1, v.d - 1) : ri(r, v.d, v.d + 3);
      return v;
    },
    build: function (v, P) {
      var f = P.form || 'greatest';
      if (f === 'greatest') {
        return { prompt: 'Write the greatest remainder you can have.', frame: v.ds.map(function (d) { return '÷ ' + d + ': []'; }).join('\n'), picture: '',
          ans: v.ds.map(function (d) { return String(d - 1); }), join: ', ', leak: 'joined',
          steps: [{ text: 'The remainder is less than the divisor.', change: 'less than ' + v.ds.join(', '), say: 'If it were the same, we could make one more group.' },
            { text: 'Take 1 from each divisor.', change: v.ds.map(function (d) { return d - 1; }).join(', '), say: 'The greatest remainder is 1 less.' }],
          mistake: v.ds.join(', ') + ' = wrote the divisor; then there is one more group.', meta: { max: Math.max.apply(null, v.ds) } };
      }
      if (f === 'which') {
        var items = [0, 1, 2, 3].map(function (k) { return fmt(v.n0 + k) + ' ÷ ' + v.d; }), right = v.rs.indexOf(v.rr);
        var why = v.rs.map(function (x) { return 'remainder ' + x; }); why[right] = '';
        return { prompt: 'Which division has a remainder of ' + v.rr + '? Circle.', frame: '', picture: '', ans: [items[right]], choices: { items: items, right: right, why: why },
          steps: [{ text: 'Find a multiple of ' + v.d + ' near ' + fmt(v.n0) + '.', change: fmt(v.n0 - v.rs[0]) + ' ÷ ' + v.d + ' has no remainder', say: 'Then count on.' },
            { text: 'Count on ' + v.rr + '.', change: items[right], say: 'Circle ' + items[right] + '.' }],
          mistake: 'Circling ' + items[(right + 1) % 4] + ': ' + why[(right + 1) % 4] + '.', meta: { max: v.n0 + 3 } };
      }
      if (f === 'fix') {
        var A = fmt(v.n), wq = v.q - 1, wr = v.rr + v.d;
        return { story: v.name + ' says: ' + A + ' ÷ ' + v.d + ' = ' + fmt(wq) + ' r ' + wr + '.', prompt: 'Explain why ' + v.name + ' is wrong.',
          frame: A + ' ÷ ' + v.d + ' = [] r []\nThe remainder must be less than [].', picture: '', ans: [fmt(v.q), String(v.rr), String(v.d)], join: ', ', leak: 'joined',
          steps: [{ text: 'The remainder ' + wr + ' is not less than ' + v.d + '.', change: wr + ' > ' + v.d, say: 'One more group of ' + v.d + ' fits.' },
            { text: 'Make one more group.', change: A + ' ÷ ' + v.d + ' = ' + fmt(v.q) + ' r ' + v.rr, say: fmt(wq) + ' + 1 = ' + fmt(v.q) + ', ' + wr + ' − ' + v.d + ' = ' + v.rr + '.' },
            { text: 'The remainder must be less than ' + v.d + '.', change: fmt(v.q) + ', ' + v.rr + ', ' + v.d, say: 'Check: ' + v.d + ' × ' + fmt(v.q) + ' + ' + v.rr + ' = ' + A + '.' }],
          mistake: fmt(wq) + ' r ' + wr + ' = stopped one group too soon.', meta: { max: v.n } };
      }
      var it = v.truth ? 'Yes' : 'No', rt = v.truth ? 0 : 1, wy = ['', ''];
      wy[1 - rt] = v.truth ? v.rr + ' is less than ' + v.d : v.rr + ' is not less than ' + v.d;
      return { story: v.name + ' divides a number by ' + v.d + '. ' + v.name + ' gets a remainder of ' + v.rr + '.', prompt: 'Can ' + v.name + ' be right? Circle Yes or No.', frame: '', picture: '',
        ans: [it], choices: { style: 'circle', items: YN4.slice(), right: rt, why: wy },
        steps: [{ text: 'The remainder must be less than ' + v.d + '.', change: 'remainder ' + v.rr, say: 'If not, one more group of ' + v.d + ' fits.' },
          { text: v.truth ? v.rr + ' is less than ' + v.d + '.' : v.rr + ' is not less than ' + v.d + '.', change: it, say: 'Circle ' + it + '.' }],
        mistake: v.truth ? 'No: thought the remainder must be small.' : 'Yes: forgot that ' + v.d + ' more makes another group.', meta: { max: v.d } };
    }
  };

  // ---- multdiv_convert (G3, G4): change the units. params.dir: mul (big unit to small: "1 m = 100 cm. A rope is 13 m long.
  // Find its length in cm."), div (small to big: "A bag of rice has a mass of 8,000 g. 1,000 g = 1 kg. What is its mass
  // in kg?"); params.fr: eq (13 × 100 = [] cm) or unit ([] m); params.u: len, mass, cap (the lesson's kind, kept at
  // × 1,000). Weeks to days (params.u week, G3: "1 week is 7 days. Find the days in 3 weeks."). Tiers (c): × 10 (cm, mm);
  // × 100 (m, cm); × 1,000 (kg and g, km and m, L and mL); weeks: up to 5, 6 to 10, 11 to 12.
  var CV_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  var CV_SET = {
    mm: { k: 10, big: 'cm', small: 'mm', thing: 'A pencil', ask: 'length', verb: 'is', adj: 'long' },
    cm: { k: 100, big: 'm', small: 'cm', thing: 'A rope', ask: 'length', verb: 'is', adj: 'long' },
    g: { k: 1000, big: 'kg', small: 'g', thing: 'A bag of rice', ask: 'mass', verb: 'has a mass of', adj: '' },
    m: { k: 1000, big: 'km', small: 'm', thing: 'A road', ask: 'length', verb: 'is', adj: 'long' },
    mL: { k: 1000, big: 'L', small: 'mL', thing: 'A pitcher of juice', ask: 'capacity', verb: 'holds', adj: '' }
  };
  D.multdiv_convert = {
    label: 'Change the units (× or ÷ 10, 100, 1,000)', grades: ['G3', 'G4'],
    defaults: { G3: 1, G4: 1 },
    tiers: function () { return CV_TIERS; },
    pick: function (r, t, P) {
      if (P.u === 'week') return { n: t.c === 0 ? ri(r, 2, 5) : t.c === 1 ? ri(r, 6, 10) : ri(r, 11, 12) };
      var key = t.c === 0 ? 'mm' : t.c === 1 ? 'cm' : P.u === 'mass' ? 'g' : P.u === 'cap' ? 'mL' : pick(r, ['g', 'm', 'mL']);
      return { key: key, n: t.c === 0 ? ri(r, 3, 19) : ri(r, 3, 49) };
    },
    build: function (v, P) {
      if (P.u === 'week') {
        return { prompt: '1 week is 7 days. Find the days in ' + v.n + ' weeks.', frame: v.n + ' × 7 = [] days', picture: '', ans: [String(7 * v.n)],
          steps: [{ text: 'Each week has 7 days.', change: v.n + ' groups of 7', say: v.n + ' weeks is ' + v.n + ' sevens.' },
            { text: 'Multiply.', change: v.n + ' × 7 = ' + 7 * v.n, say: 'There are ' + 7 * v.n + ' days.' }],
          mistake: (v.n + 7) + ' = added 7, not multiplied.', meta: { max: 7 * v.n } };
      }
      var s = CV_SET[v.key], K0 = fmt(s.k), n = v.n, big = n * s.k, mul = (P.dir || 'mul') === 'mul', eq = (P.fr || 'eq') === 'eq';
      var fact = '1 ' + s.big + ' = ' + K0 + ' ' + s.small + '.', facti = K0 + ' ' + s.small + ' = 1 ' + s.big + '.', prompt, frame, ans;
      if (mul) {
        prompt = fact + ' ' + s.thing + ' ' + s.verb + ' ' + n + ' ' + s.big + (s.adj ? ' ' + s.adj : '') + '. Find its ' + s.ask + ' in ' + s.small + '.';
        frame = eq ? n + ' × ' + K0 + ' = [] ' + s.small : '[] ' + s.small; ans = [fmt(big)];
      } else {
        prompt = s.thing + ' ' + s.verb + ' ' + fmt(big) + ' ' + s.small + (s.adj ? ' ' + s.adj : '') + '. ' + facti + ' What is its ' + s.ask + ' in ' + s.big + '?';
        frame = eq ? fmt(big) + ' ÷ ' + K0 + ' = [] ' + s.big : '[] ' + s.big; ans = [String(n)];
      }
      return { prompt: prompt, frame: frame, picture: '', ans: ans,
        steps: [{ text: mul ? 'Big unit to small unit: multiply.' : 'Small unit to big unit: divide.', change: (mul ? '× ' : '÷ ') + K0, say: '1 ' + s.big + ' is ' + K0 + ' ' + s.small + '.' },
          { text: mul ? 'Multiply by ' + K0 + '.' : 'Divide by ' + K0 + '.', change: mul ? n + ' × ' + K0 + ' = ' + fmt(big) : fmt(big) + ' ÷ ' + K0 + ' = ' + n, say: 'The answer is ' + ans[0] + ' ' + (mul ? s.small : s.big) + '.' }],
        mistake: mul ? fmt(n * s.k / 10) + ' = one 0 missing.' : s.k >= 100 ? fmt(big * 10 / s.k) + ' = divided by ' + fmt(s.k / 10) + ', not ' + K0 + '.' : fmt(n + 1) + ' = counted one too many.', meta: { max: big } };
    }
  };

  // ---- multdiv_multiples (G2, G3, G5): params.form: seq ("Complete the multiples of 13." 13, 26, 39, [], [], [] ...; params.wd next3: "Look
  // at the shaded multiples of 9. Write the next 3." 9, 18, 27, [], [], []), nb ("Write the next multiple of 2 after 30,
  // and the one before 30." Next: [] Before: []). Tiers (c) seq: 2, 5, 10; 3, 4; 6 to 9; 11, 12; 13 to 19; 21 to 29;
  // 31 to 49. nb (the 2s): to 40; to 100; 3 digits.
  var ML_TIERS = [{ c: 0, ms: [2, 5, 10], simple: 1 }, { c: 1, ms: [3, 4], simple: 1 }, { c: 2, ms: [6, 7, 8, 9], simple: 1 }, { c: 3, ms: [11, 12], simple: 1 },
    { c: 4, lo: 13, hi: 19, simple: 1 }, { c: 5, lo: 21, hi: 29, simple: 1 }, { c: 6, lo: 31, hi: 49, simple: 1 }];
  var MLNB_TIERS = [{ c: 0, lo: 6, hi: 40, simple: 1 }, { c: 1, lo: 42, hi: 98, simple: 1 }, { c: 2, lo: 102, hi: 998, simple: 1 }];
  D.multdiv_multiples = {
    label: 'Multiples: complete the list, the next and the one before', grades: ['G2', 'G3', 'G5'],
    tiers: function (P) { return P.form === 'nb' ? MLNB_TIERS : ML_TIERS; },
    defaultTier: function (P) { return P.form === 'nb' ? 0 : P.grade === 'G5' ? 4 : P.grade === 'G2' ? 0 : 2; },
    pick: function (r, t, P) {
      if (P.form === 'nb') { var m = P.m || 2; return { m: m, n: m * ri(r, Math.ceil(t.lo / m), Math.floor(t.hi / m)) }; }
      var mm = t.ms ? pick(r, t.ms) : ri(r, t.lo, t.hi);
      if (mm % 10 === 0 && mm > 10) mm++;
      return { m: mm };
    },
    build: function (v, P) {
      var m = v.m;
      if (P.form === 'nb') {
        var n = v.n;
        return { prompt: 'Write the next multiple of ' + m + ' after ' + fmt(n) + ', and the one before ' + fmt(n) + '.', frame: 'Next: []\nBefore: []', picture: '', ans: [fmt(n + m), fmt(n - m)], join: ', ', leak: 'joined',
          steps: [{ text: 'Count on ' + m + '.', change: fmt(n) + ' + ' + m + ' = ' + fmt(n + m), say: 'The next multiple is ' + m + ' more.' },
            { text: 'Count back ' + m + '.', change: fmt(n) + ' − ' + m + ' = ' + fmt(n - m) + '; ' + fmt(n + m) + ', ' + fmt(n - m), say: 'The one before is ' + m + ' less.' }],
          mistake: fmt(n + 1) + ', ' + fmt(n - 1) + ' = counted in 1s, not ' + m + 's.', meta: { max: n + m } };
      }
      var next3 = P.wd === 'next3', given = 3, blanks = next3 ? 3 : 5, seq = [], ans = [];
      for (var i = 1; i <= given + blanks; i++) (i <= given ? seq : ans).push(fmt(m * i));
      return { prompt: next3 ? 'Write the next 3 multiples of ' + m + '.' : 'Complete the multiples of ' + m + '.', frame: seq.join(', ') + ', ' + ans.map(function () { return '[]'; }).join(', '), picture: '',
        ans: ans, join: ', ', leak: 'joined',
        steps: [{ text: 'Each multiple is ' + m + ' more.', change: seq.join(', '), say: 'Count on in ' + m + 's.' },
          { text: 'Keep adding ' + m + '.', change: ans.join(', '), say: 'The last one is ' + ans[ans.length - 1] + '.' }],
        mistake: fmt(m * (given + 1) + 1) + ' = added one too many.', meta: { max: m * (given + blanks) } };
    }
  };

  // ---- multdiv_steps10 (G4): show the 2 steps for a multiple of 10, 100 or 1,000. "Show the 2 steps for 13 × 300."
  // 13 × 3 = [], [] × 100 = []; "Show the 2 steps for 4,200 ÷ 70." 4,200 ÷ 10 = [], [] ÷ 7 = []. params.op × or ÷.
  // Tiers (c): × or ÷ tens with a 1-digit fact; hundreds (or a 2-digit number); thousands.
  var ST_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  D.multdiv_steps10 = {
    label: 'Show the 2 steps: × or ÷ by a multiple of 10', grades: ['G4'],
    defaults: { G4: 1 },
    tiers: function () { return ST_TIERS; },
    pick: function (r, t, P) {
      var z = [10, 100, 1000][t.c];
      if ((P.op || '×') === '×') return { a: t.c === 0 ? ri(r, 3, 9) : ri(r, 11, t.c === 1 ? 25 : 15), b: ri(r, 2, 9), z: z };
      // ÷: (b × q) × z ÷ (b × 10): divide by 10, then by b
      var b = ri(r, 3, 9), q = ri(r, 2, 9); z = [10, 10, 100][t.c];
      return { b: b, q: q, z: z, n: b * q * z * (t.c === 0 ? 1 : 10) };
    },
    build: function (v, P) {
      if ((P.op || '×') === '×') {
        var a = v.a, b = v.b, z = v.z, p = a * b, bz = fmt(b * z);
        return { prompt: 'Show the 2 steps for ' + a + ' × ' + bz + '.', frame: a + ' × ' + b + ' = []\n[] × ' + fmt(z) + ' = []', picture: '', ans: [String(p), String(p), fmt(p * z)], join: ', ', leak: 'joined',
          steps: [{ text: bz + ' = ' + b + ' × ' + fmt(z) + '.', change: a + ' × ' + b + ' = ' + p, say: 'Multiply by ' + b + ' first.' },
            { text: 'Then multiply by ' + fmt(z) + '.', change: p + ' × ' + fmt(z) + ' = ' + fmt(p * z) + '; ' + p + ', ' + p + ', ' + fmt(p * z), say: 'The digits move ' + (String(z).length - 1) + ' places.' }],
          mistake: fmt(p * z / 10) + ' = one 0 missing.', meta: { max: p * z } };
      }
      var n = v.n, d = v.b * 10, m1 = n / 10, q = m1 / v.b;
      return { prompt: 'Show the 2 steps for ' + fmt(n) + ' ÷ ' + d + '.', frame: fmt(n) + ' ÷ 10 = []\n[] ÷ ' + v.b + ' = []', picture: '', ans: [fmt(m1), fmt(m1), fmt(q)], join: ', ', leak: 'joined',
        steps: [{ text: d + ' = 10 × ' + v.b + '.', change: fmt(n) + ' ÷ 10 = ' + fmt(m1), say: 'Divide by 10 first.' },
          { text: 'Then divide by ' + v.b + '.', change: fmt(m1) + ' ÷ ' + v.b + ' = ' + fmt(q) + '; ' + fmt(m1) + ', ' + fmt(m1) + ', ' + fmt(q), say: 'The answer is ' + fmt(q) + '.' }],
        mistake: fmt(q * 10) + ' = forgot to divide by 10.', meta: { max: n } };
    }
  };

  // ---- multdiv_mental (G5): mental + and −. params.form: plain ("Work out 39 + 13 in your head." 39 + 13 = []), same
  // ("Work out 34 − 29 in your head." 34 − 29 = 35 − 30 = []), near ("Work out 3,001 − 2,999."), part ("Partition to add."
  // 20 + 40 = [], 5 + 8 = [], 25 + 48 = []), round ("Round and adjust: QR 49 + QR 79" QR 50 + QR 80 = QR [], QR 49 + QR
  // 79 = QR []). Tiers (c): small (2-digit + 1-digit, or 100s); the lessons (2-digit + 2-digit, 1,000s); big (3-digit,
  // 10,000s).
  var MN_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  D.multdiv_mental = {
    label: 'Mental + and − (break apart, round and adjust, same difference)', grades: ['G5'],
    defaults: { G5: 1 },
    tiers: function () { return MN_TIERS; },
    pick: function (r, t, P) {
      var f = P.form || 'plain', c = t.c;
      for (var i = 0; i < 300; i++) {
        var a, b;
        if (f === 'near') { var X = [100, 1000, 10000][c]; return { X: X, s: ri(r, 1, 3), u: ri(r, 1, 3) }; }
        if (f === 'round') {
          a = c === 0 ? 10 * ri(r, 2, 5) - 1 : c === 1 ? 10 * ri(r, 2, 9) - pick(r, [1, 1, 2]) : 10 * ri(r, 11, 49) - pick(r, [1, 2]);
          b = c === 0 ? 10 * ri(r, 2, 4) - 1 : c === 1 ? 10 * ri(r, 2, 9) - pick(r, [1, 1, 2]) : 10 * ri(r, 11, 49) - pick(r, [1, 2]);
          if (a === b || (c === 1 && Math.max(a, b) < 50)) continue;
          return { a: a, b: b };
        }
        a = c === 0 ? ri(r, 21, 89) : c === 1 ? ri(r, 21, 79) : ri(r, 121, 789);
        b = c === 0 ? ri(r, 3, 9) : c === 1 ? ri(r, 12, 59) : ri(r, 21, 189);
        if (f === 'same') {
          // a − b with b 1 or 2 less than a ten
          var k = pick(r, [1, 1, 2]); b = (c === 0 ? 10 : c === 1 ? 10 * ri(r, 2, 6) : 10 * ri(r, 11, 59)) - k;
          a = b + (c === 0 ? ri(r, 3, 19) : c === 1 ? ri(r, 3, 29) : ri(r, 11, 199));
          if (a % 10 === 0) continue;
          return { a: a, b: b, k: k };
        }
        if (f === 'part' && c === 0) { b = ri(r, 12, 59); if (a % 10 === 0 || b % 10 === 0 || (a % 10) + (b % 10) >= 10) continue; return { a: a, b: b }; }
        if (a % 10 === 0 || b % 10 === 0 || (a % 10) + (b % 10) < 10) continue;
        return { a: a, b: b };
      }
      return { a: 37, b: 45 };
    },
    build: function (v, P) {
      var f = P.form || 'plain', a = v.a, b = v.b, prompt, frame, ans, steps, mistake;
      if (f === 'near') {
        var hi = v.X + v.s, lo = v.X - v.u, dd = v.s + v.u;
        prompt = 'Work out ' + fmt(hi) + ' − ' + fmt(lo) + '. Count on.'; frame = 'From ' + fmt(lo) + ' to ' + fmt(v.X) + ' is []\nFrom ' + fmt(v.X) + ' to ' + fmt(hi) + ' is []\n' + fmt(hi) + ' − ' + fmt(lo) + ' = []'; ans = [String(v.u), String(v.s), String(dd)];
        steps = [{ text: 'The numbers are close. Count on.', change: fmt(lo) + ' → ' + fmt(v.X) + ' is ' + v.u, say: 'Count on to ' + fmt(v.X) + '.' },
          { text: fmt(v.X) + ' → ' + fmt(hi) + ' is ' + v.s + '.', change: v.u + ' + ' + v.s + ' = ' + dd, say: 'The difference is ' + dd + '.' }];
        mistake = fmt(Math.abs(v.s - v.u)) + ' = took away the small parts, not counted on.';
      } else if (f === 'same') {
        var A1 = a + v.k, B1 = b + v.k;
        prompt = 'Work out ' + fmt(a) + ' − ' + fmt(b) + ' in your head.'; frame = fmt(a) + ' − ' + fmt(b) + ' = ' + fmt(A1) + ' − ' + fmt(B1) + ' = []'; ans = [fmt(a - b)];
        steps = [{ text: 'Add ' + v.k + ' to both numbers.', change: fmt(A1) + ' − ' + fmt(B1), say: 'The difference stays the same.' },
          { text: 'Take away the ten.', change: fmt(A1) + ' − ' + fmt(B1) + ' = ' + fmt(a - b), say: 'The answer is ' + fmt(a - b) + '.' }];
        mistake = fmt(a - b + v.k) + ' = changed only one number.';
      } else if (f === 'part') {
        var ta = a - a % 10, tb = b - b % 10, oa = a % 10, ob = b % 10;
        prompt = 'Break apart to add.'; frame = fmt(a) + ' + ' + fmt(b) + '\n' + fmt(ta) + ' + ' + fmt(tb) + ' = []\n' + oa + ' + ' + ob + ' = []\n' + fmt(a) + ' + ' + fmt(b) + ' = []';
        ans = [fmt(ta + tb), String(oa + ob), fmt(a + b)];
        steps = [{ text: 'Add the tens.', change: fmt(ta) + ' + ' + fmt(tb) + ' = ' + fmt(ta + tb), say: 'Tens first.' },
          { text: 'Add the ones.', change: oa + ' + ' + ob + ' = ' + (oa + ob), say: 'Then the ones.' },
          { text: 'Put them together.', change: fmt(ta + tb) + ' + ' + (oa + ob) + ' = ' + fmt(a + b) + '; ' + ans.join(', '), say: 'The answer is ' + fmt(a + b) + '.' }];
        mistake = fmt(a + b - 10) + ' = forgot the new ten.';
      } else if (f === 'round') {
        var ra = a + (10 - a % 10) % 10, rb = b + (10 - b % 10) % 10, adj = (ra - a) + (rb - b);
        prompt = 'Round and adjust: QR ' + fmt(a) + ' + QR ' + fmt(b); frame = 'QR ' + fmt(ra) + ' + QR ' + fmt(rb) + ' = QR []\nQR ' + fmt(a) + ' + QR ' + fmt(b) + ' = QR []';
        ans = [fmt(ra + rb), fmt(a + b)];
        steps = [{ text: 'Round both prices up.', change: 'QR ' + fmt(ra) + ' + QR ' + fmt(rb) + ' = QR ' + fmt(ra + rb), say: 'Easy numbers first.' },
          { text: 'We added QR ' + adj + ' too much. Take it away.', change: 'QR ' + fmt(ra + rb) + ' − QR ' + adj + ' = QR ' + fmt(a + b) + '; ' + ans.join(', '), say: 'The answer is QR ' + fmt(a + b) + '.' }];
        mistake = fmt(ra + rb + adj) + ' = adjusted the wrong way.';
      } else {
        prompt = 'Work out ' + fmt(a) + ' + ' + fmt(b) + ' in your head.'; frame = fmt(a) + ' + ' + fmt(b) + ' = []'; ans = [fmt(a + b)];
        var tb2 = b - b % 10;
        steps = [{ text: tb2 ? 'Add the tens: ' + fmt(a) + ' + ' + fmt(tb2) + '.' : 'Make the next ten.', change: tb2 ? fmt(a + tb2) : fmt(a) + ' + ' + (10 - a % 10) + ' = ' + fmt(a + 10 - a % 10), say: 'Keep the first number whole.' },
          { text: 'Add the ones: ' + (b % 10) + '.', change: fmt(a + b), say: 'The answer is ' + fmt(a + b) + '.' }];
        mistake = fmt(a + b - 10) + ' = forgot the new ten.';
      }
      return { prompt: prompt, frame: frame, picture: '', ans: ans, join: ', ', leak: ans.length > 1 ? 'joined' : '', steps: steps, mistake: mistake || fmt(Number(ans[ans.length - 1].replace(/,/g, '')) + 10) + ' = added 10 too many.', meta: { max: Math.max(a || 0, b || 0, v.X || 0) } };
    }
  };

  // ---- multdiv_usefactors (G3, G5): use a factor pair to multiply. params.form: split ("Use factors. Complete. 16 × 6 =
  // 8 × 2 × 6, 16 × 6 = 8 × [], 16 × 6 = []"), whole ("Use factors. Complete. 36 × 4 = 12 × [], 36 × 4 = []": 36 = 12 ×
  // 3), story ("A box has 15 crayons. How many crayons are in 8 boxes? Use a factor pair of 8." 15 × 8 = 15 × 2 × [] =
  // 30 × [] = [] crayons). Tiers (c): small (a to 20); the lessons (to 40); big (to 99).
  var UF_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  var UF_CTX = [['box', 'boxes', 'crayons'], ['pack', 'packs', 'pencils'], ['bag', 'bags', 'dates'], ['tray', 'trays', 'cups']];
  D.multdiv_usefactors = {
    label: 'Use a factor pair to multiply', grades: ['G3', 'G5'],
    defaults: { G3: 1, G5: 1 },
    tiers: function () { return UF_TIERS; },
    pick: function (r, t, P) {
      var f = P.form || 'split', hi = [15, 40, 99][t.c], lo = [6, 16, 41][t.c];
      for (var i = 0; i < 400; i++) {
        if (f === 'story') {
          var a0 = ri(r, lo, Math.min(hi, 49)), m = pick(r, [4, 6, 8]);
          if (a0 % 10 === 0) continue;
          return { a: a0, m: m, x: 2, set: ri(r, 0, UF_CTX.length - 1) };
        }
        var a = ri(r, lo, hi), fs = factorsOf(a).filter(function (y) { return y > 1 && y < a && (f === 'whole' ? y >= 3 && a / y >= 3 : y >= 2); });
        if (!fs.length || a % 10 === 0) continue;
        var p = pick(r, fs), q = a / p, b = ri(r, 2, 9);
        if (q === 2 && b === 2) continue; // 2 + 2 = 2 × 2: the mistake would be right
        if (f === 'whole') { if (q * b > 12 && t.c < 2 || q === b) continue; }
        return { a: a, p: p, q: q, b: b };
      }
      throw new Error('multdiv_usefactors');
    },
    build: function (v, P) {
      var f = P.form || 'split', a = v.a, prompt, frame, ans, story = '', steps;
      if (f === 'story') {
        var s = UF_CTX[v.set], y = v.m / v.x, ax = a * v.x;
        story = 'A ' + s[0] + ' has ' + a + ' ' + s[2] + '.'; prompt = 'How many ' + s[2] + ' are in ' + v.m + ' ' + s[1] + '? Use a factor pair of ' + v.m + '.';
        frame = a + ' × ' + v.m + ' = ' + a + ' × ' + v.x + ' × [] = ' + ax + ' × [] = [] ' + s[2]; ans = [String(y), String(y), fmt(a * v.m)];
        steps = [{ text: v.m + ' = ' + v.x + ' × ' + y + '.', change: a + ' × ' + v.x + ' × ' + y, say: 'Split ' + v.m + ' into a factor pair.' },
          { text: 'Double first: ' + a + ' × 2 = ' + ax + '.', change: ax + ' × ' + y, say: 'Then multiply by ' + y + '.' },
          { text: 'Multiply.', change: ax + ' × ' + y + ' = ' + fmt(a * v.m) + '; ' + ans.join(', '), say: 'There are ' + fmt(a * v.m) + ' ' + s[2] + '.' }];
        return { story: story, prompt: prompt, frame: frame, picture: '', ans: ans, join: ', ', leak: 'joined', steps: steps, mistake: v.x + y === v.m ? fmt(ax) + ' = stopped after the first step.' : fmt(a * (v.x + y)) + ' = added the factors, not multiplied.', meta: { max: a * v.m } };
      }
      var p = v.p, q = v.q, b = v.b, tot = a * b;
      if (f === 'whole') {
        prompt = 'Use factors. Complete.'; frame = a + ' × ' + b + ' = ' + p + ' × []\n' + a + ' × ' + b + ' = []'; ans = [String(q * b), fmt(tot)];
        steps = [{ text: a + ' = ' + p + ' × ' + q + '.', change: a + ' × ' + b + ' = ' + p + ' × ' + q + ' × ' + b, say: 'Use a factor pair of ' + a + '.' },
          { text: q + ' × ' + b + ' = ' + q * b + '.', change: p + ' × ' + q * b, say: 'Multiply the small numbers first.' },
          { text: 'Multiply.', change: p + ' × ' + q * b + ' = ' + fmt(tot) + '; ' + ans.join(', '), say: 'The answer is ' + fmt(tot) + '.' }];
      } else {
        prompt = 'Use factors. Complete.'; frame = a + ' × ' + b + ' = ' + p + ' × ' + q + ' × ' + b + '\n' + a + ' × ' + b + ' = ' + p + ' × []\n' + a + ' × ' + b + ' = []'; ans = [String(q * b), fmt(tot)];
        steps = [{ text: 'Multiply ' + q + ' × ' + b + ' first.', change: q + ' × ' + b + ' = ' + q * b, say: 'Change the order to make it easy.' },
          { text: 'Then multiply by ' + p + '.', change: p + ' × ' + q * b + ' = ' + fmt(tot) + '; ' + ans.join(', '), say: 'The answer is ' + fmt(tot) + '.' }];
      }
      return { prompt: prompt, frame: frame, picture: '', ans: ans, join: ', ', leak: 'joined', steps: steps, mistake: fmt(p * (q + b)) + ' = added ' + q + ' and ' + b + ', not multiplied.', meta: { max: tot } };
    }
  };

  // ---- multdiv_tenstory (G3): a 1-digit number times a multiple of 10 in a story. params.ctx: ticket ("1 bus ticket
  // costs QR 30. How much do 7 tickets cost?" 7 × 30 = QR []), pages ("Omar reads 7 books. Each book has 40 pages. How
  // many pages does Omar read?" [] pages), run ("Sara runs 30 m. She runs it 6 times. How many meters does she run?" []
  // m). Tiers (c): tens to 50 × 2 to 5; tens × 2 to 9; hundreds × 2 to 9.
  var TNS_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  D.multdiv_tenstory = {
    label: 'Multiply by a multiple of 10 in a story', grades: ['G3'],
    defaults: { G3: 1 },
    tiers: function () { return TNS_TIERS; },
    pick: function (r, t) {
      var n = t.c === 0 ? ri(r, 2, 5) : ri(r, 3, 9), k = t.c === 0 ? 10 * ri(r, 2, 5) : t.c === 1 ? 10 * ri(r, 2, 9) : 100 * ri(r, 2, 9);
      if (t.c === 1 && k <= 50 && n <= 5) n = ri(r, 6, 9);
      return { n: n, k: k, name: storyName(r) };
    },
    build: function (v, P) {
      var n = v.n, k = v.k, p = n * k, ctx = P.ctx || 'ticket', N = v.name, story, prompt, frame, unit;
      if (ctx === 'pages') { story = N + ' reads ' + n + ' books. Each book has ' + k + ' pages.'; prompt = 'How many pages does ' + N + ' read?'; frame = '[] pages'; unit = 'pages'; }
      else if (ctx === 'run') { story = N + ' runs ' + fmt(k) + ' m. ' + N + ' runs it ' + n + ' times.'; prompt = 'How many meters does ' + N + ' run?'; frame = '[] m'; unit = 'm'; }
      else { story = '1 bus ticket costs QR ' + fmt(k) + '. ' + N + ' buys ' + n + ' tickets.'; prompt = 'How much do ' + n + ' tickets cost?'; frame = n + ' × ' + fmt(k) + ' = QR []'; unit = 'riyals'; }
      var z = k % 100 === 0 ? 100 : 10, f = k / z;
      return { story: story, prompt: prompt, frame: frame, picture: '', ans: [fmt(p)],
        steps: [{ text: 'Write the multiplication.', change: n + ' × ' + fmt(k), say: n + ' groups of ' + fmt(k) + '.' },
          { text: 'Use ' + n + ' × ' + f + ' = ' + n * f + '.', change: n * f + (z === 100 ? ' hundreds' : ' tens'), say: fmt(k) + ' is ' + f + (z === 100 ? ' hundreds.' : ' tens.') },
          { text: 'Write the answer.', change: fmt(p) + ' ' + unit, say: 'The answer is ' + fmt(p) + '.' }],
        mistake: fmt(n * f) + ' = forgot the ' + (z === 100 ? 'hundreds' : 'tens') + '.', meta: { max: p } };
    }
  };

  // ---- multdiv_adjprice (G5): round the price, multiply, adjust. params.form: price ("A laptop costs QR 1,999. A school
  // buys 3 laptops. Find the total cost." QR 2,000 × 3 = QR [], Total: QR []), count ("19 children go on a trip. A ticket
  // costs QR 24. Find the total cost. Use 24 × 20, then adjust." 24 × 20 = QR [], QR [] − QR 24 = QR []).
  // Tiers (c): QR 99 (or 9 children); QR 999 (19, 29); QR 1,999 to 9,999 (39 to 99 children).
  var AP_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  var AP_THING = [['laptop', 'laptops'], ['tablet', 'tablets'], ['desk', 'desks'], ['printer', 'printers']];
  D.multdiv_adjprice = {
    label: 'Round the price and adjust', grades: ['G5'],
    defaults: { G5: 1 },
    tiers: function () { return AP_TIERS; },
    pick: function (r, t, P) {
      if ((P.form || 'price') === 'count') {
        var n = t.c === 0 ? 9 : t.c === 1 ? 10 * ri(r, 2, 4) - 1 : 10 * ri(r, 5, 9) - 1, pp = ri(r, 12, 49);
        if (pp % 10 === 0) pp++;
        return { n: n, p: pp };
      }
      var R = t.c === 0 ? 100 * ri(r, 1, 3) : t.c === 1 ? 1000 * ri(r, 1, 3) : 1000 * ri(r, 4, 9);
      return { R: R, k: ri(r, 3, 9), set: ri(r, 0, AP_THING.length - 1) };
    },
    build: function (v, P) {
      if ((P.form || 'price') === 'count') {
        var n = v.n, p = v.p, n1 = n + 1, big = p * n1;
        return { story: n + ' children go on a trip. A ticket costs QR ' + p + '.', prompt: 'Find the total cost. Use ' + p + ' × ' + n1 + ', then adjust.',
          frame: p + ' × ' + n1 + ' = QR []\nQR [] − QR ' + p + ' = QR []', picture: '', ans: [fmt(big), fmt(big), fmt(big - p)], join: ', ', leak: 'joined',
          steps: [{ text: n + ' is 1 less than ' + n1 + '.', change: p + ' × ' + n1 + ' = ' + fmt(big), say: 'Multiply by ' + n1 + ' first.' },
            { text: 'Take away 1 ticket.', change: fmt(big) + ' − ' + p + ' = ' + fmt(big - p) + '; ' + fmt(big) + ', ' + fmt(big) + ', ' + fmt(big - p), say: 'The total is QR ' + fmt(big - p) + '.' }],
          mistake: fmt(big - 1) + ' = took away 1, not 1 ticket.', meta: { max: big } };
      }
      var R = v.R, k = v.k, c = R - 1, s = AP_THING[v.set], tot = c * k;
      return { story: 'A ' + s[0] + ' costs QR ' + fmt(c) + '. A school buys ' + k + ' ' + s[1] + '.', prompt: 'Find the total cost.',
        frame: 'QR ' + fmt(R) + ' × ' + k + ' = QR []\nTotal: QR []', picture: '', ans: [fmt(R * k), fmt(tot)], join: ', ', leak: 'joined',
        steps: [{ text: 'Round QR ' + fmt(c) + ' to QR ' + fmt(R) + '.', change: 'QR ' + fmt(R) + ' × ' + k + ' = QR ' + fmt(R * k), say: 'Each price is QR 1 more.' },
          { text: 'Take away QR ' + k + ', QR 1 for each ' + s[0] + '.', change: fmt(R * k) + ' − ' + k + ' = ' + fmt(tot) + '; ' + fmt(R * k) + ', ' + fmt(tot), say: 'The total is QR ' + fmt(tot) + '.' }],
        mistake: fmt(R * k - 1) + ' = took away QR 1, not QR ' + k + '.', meta: { max: R * k } };
    }
  };

  demo('multdiv_count10', 'K, will Saad say 26?', 'K', 1, { name: 'Saad', s: 6, x: 26, truth: true, ord: [0, 1] }, 'KG · Count in 10s · Exit 1', { form: 'say', c: 1 });
  demo('multdiv_count10', 'K, 3 full ten frames', 'K', 1, { name: 'Saad', n: 3, say: 3, truth: false, ord: [0, 1] }, 'KG · Count in 10s · You Do 7', { form: 'frames', c: 1 });
  demo('multdiv_eqchoice', 'G3, the same as 7 × 9', 'G3', 1, { a: 7, b: 9, items: ['5 × 9 + 2', '5 × 9 + 2 × 9', '7 + 9', '5 + 2 × 9'], right: 1, why: ['adds 2, not 2 × 9', '', 'adds, not times', 'forgets 5 × 9'], ord: [0, 1, 2, 3] }, 'Grade 3 · Multiply and divide by 7 · You Do 5', { form: 'dist', c: 1 });
  demo('multdiv_eqchoice', 'G4, part of 27 × 34', 'G4', 1, { a: 27, b: 34, ask: [20, 4], items: ['600', '80', '210', '28'], right: 1, why: ['20 × 30', '', '7 × 30', '7 × 4'], ord: [0, 1, 2, 3] }, 'Grade 4 · Multiply 2-digit by 2-digit (area model) · You Do 2', { form: 'part', c: 1 });
  demo('multdiv_remq', 'G4, the greatest remainder', 'G4', 1, { ds: [7, 4, 9] }, 'Grade 4 · Divide with remainders · We Do 2', { form: 'greatest', c: 1 });
  demo('multdiv_remq', 'G5, 263 ÷ 3 = 86 r 5', 'G5', 1, { name: 'Saad', n: 263, d: 3, q: 87, rr: 2 }, 'Grade 5 · Short division · You Do 7', { form: 'fix', c: 1 });
  demo('multdiv_convert', 'G4, 13 m in cm', 'G4', 1, { key: 'cm', n: 13 }, 'Grade 4 · Multiply by 10, 100 and 1,000 · You Do 6', { dir: 'mul', fr: 'eq', c: 1 });
  demo('multdiv_multiples', 'G5, multiples of 13', 'G5', 4, { m: 13 }, 'Grade 5 · Introduction to long division · Check 1', { form: 'seq', c: 4 });
  demo('multdiv_mental', 'G5, break apart 25 + 48', 'G5', 1, { a: 25, b: 48 }, 'Grade 5 · Mental calculations and estimation · You Do 0', { form: 'part', c: 1 });
  demo('multdiv_usefactors', 'G5, 16 × 6 = 8 × 2 × 6', 'G5', 1, { a: 16, p: 8, q: 2, b: 6 }, 'Grade 5 · Solve problems with multiplication · We Do 0', { form: 'split', c: 1 });
  demo('multdiv_tenstory', 'G3, 7 tickets at QR 30', 'G3', 1, { n: 7, k: 30, name: 'Ali' }, 'Grade 3 · Related facts · We Do 3', { ctx: 'ticket', c: 1 });
  demo('multdiv_adjprice', 'G5, 3 laptops at QR 1,999', 'G5', 1, { R: 2000, k: 3, set: 0 }, 'Grade 5 · Solve problems with multiplication · You Do 6', { form: 'price', c: 1 });
  // ---- multdiv_derive (G3): use a fact you know. params.form: dbl ("Use the 3s to find the 6s. 6 is double 3." 4 × 3 = 12,
  // 4 × 6 = []), treble ("Treble the 3s fact. 4 × 3 = 12." 4 × 9 = 12 + 12 + 12 = []), dd ("Work out 6 × 8 another way. 8
  // is 4 and 4." 6 × 4 = [], Double = []), ddd ("Work out 7 × 8. Double, double, double."), split ("Use Tiny's method: 13 ×
  // 12 = 13 × 10 + 13 × 2." 13 × 12 = [] + [] = []), tenplus (10 × 11 = [], [] + 11 = []), hd ("Halve one number. Double the
  // other. Work out 12 × 5."), both5 ("Omar and Ebtisam work out 14 × 5. Use both ways."). Tiers (c): the number that is
  // multiplied, in the ranges of DV7 (small; the lessons; big).
  var DV7 = { dbl: [[2, 5], [6, 10], [11, 12]], treble: [[2, 5], [6, 10], [11, 12]], dd: [[2, 5], [6, 10], [11, 12]], ddd: [[2, 5], [6, 10], [11, 12]],
    tenplus: [[2, 5], [6, 12], [13, 19]], split: [[3, 9], [11, 19], [21, 25]], hd: [[4, 10], [12, 20], [22, 48]], both5: [[11, 13], [14, 19], [21, 29]] };
  var DV_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  D.multdiv_derive = {
    label: 'Use a fact you know (double, treble, split, halve and double)', grades: ['G3'],
    defaults: { G3: 1 },
    tiers: function () { return DV_TIERS; },
    pick: function (r, t, P) {
      var f = DV7[P.form] ? P.form : 'dbl', rg = DV7[f][t.c];
      for (var i = 0; i < 100; i++) {
        var a = ri(r, rg[0], rg[1]);
        if (f === 'hd' && a % 2) continue;
        if ((f === 'both5' || f === 'split') && a % 10 === 0) continue;
        if (f === 'tenplus' && a === 10) continue;
        var n1 = storyName(r), n2 = storyName(r);
        if (n1 === n2) continue;
        return { a: a, n1: n1, n2: n2 };
      }
      return { a: rg[0] + (f === 'hd' && rg[0] % 2 ? 1 : 0), n1: 'Omar', n2: 'Eman' };
    },
    build: function (v, P) {
      var f = DV7[P.form] ? P.form : 'dbl', a = v.a, story = '', prompt, frame, ans, steps, mistake;
      if (f === 'dbl') {
        prompt = 'Use the 3s to find the 6s. 6 is double 3.'; frame = a + ' × 3 = ' + 3 * a + '\n' + a + ' × 6 = []'; ans = [String(6 * a)];
        steps = [{ text: a + ' × 3 = ' + 3 * a + '.', change: 'double ' + 3 * a, say: '6 is double 3, so double the answer.' }, { text: 'Double ' + 3 * a + '.', change: a + ' × 6 = ' + 6 * a, say: 'The answer is ' + 6 * a + '.' }];
        mistake = (3 * a + 3) + ' = added 3, not doubled.';
      } else if (f === 'treble') {
        prompt = 'Treble the 3s fact. ' + a + ' × 3 = ' + 3 * a + '.'; frame = a + ' × 9 = ' + 3 * a + ' + ' + 3 * a + ' + ' + 3 * a + ' = []'; ans = [String(9 * a)];
        steps = [{ text: '9 is 3 threes.', change: 'treble ' + 3 * a, say: 'Add ' + 3 * a + ' three times.' }, { text: 'Add.', change: a + ' × 9 = ' + 9 * a, say: 'The answer is ' + 9 * a + '.' }];
        mistake = 6 * a + ' = doubled, not trebled.';
      } else if (f === 'dd') {
        prompt = 'Work out ' + a + ' × 8 another way. 8 is 4 and 4.'; frame = a + ' × 4 = []\nDouble = []'; ans = [String(4 * a), String(8 * a)];
        steps = [{ text: 'Work out ' + a + ' × 4.', change: a + ' × 4 = ' + 4 * a, say: '8 is double 4.' }, { text: 'Double it.', change: 'Double ' + 4 * a + ' = ' + 8 * a + '; ' + 4 * a + ', ' + 8 * a, say: a + ' × 8 = ' + 8 * a + '.' }];
        mistake = (4 * a + 4) + ' = added 4, not doubled.';
      } else if (f === 'ddd') {
        prompt = 'Work out ' + a + ' × 8. Double, double, double.'; frame = 'Double ' + a + ' = []\nDouble again = []\nDouble again = []'; ans = [String(2 * a), String(4 * a), String(8 * a)];
        steps = [{ text: '8 is 2 × 2 × 2.', change: 'double 3 times', say: 'Double, double, double.' }, { text: 'Double ' + a + ', then double again.', change: 2 * a + ', ' + 4 * a + ', ' + 8 * a, say: a + ' × 8 = ' + 8 * a + '.' }];
        mistake = 6 * a + ' = doubled ' + a + ' and added ' + a + ' and ' + a + '.';
      } else if (f === 'split') {
        story = 'Use Tiny\'s method: ' + a + ' × 12 = ' + a + ' × 10 + ' + a + ' × 2.'; prompt = 'Complete.'; frame = a + ' × 12 = [] + [] = []'; ans = [String(10 * a), String(2 * a), String(12 * a)];
        steps = [{ text: 'Split 12 into 10 and 2.', change: a + ' × 10 = ' + 10 * a + ', ' + a + ' × 2 = ' + 2 * a, say: 'Multiply each part.' }, { text: 'Add the parts.', change: 10 * a + ' + ' + 2 * a + ' = ' + 12 * a + '; ' + ans.join(', '), say: 'The answer is ' + 12 * a + '.' }];
        mistake = (10 * a + 2) + ' = added 2, not ' + a + ' × 2.';
      } else if (f === 'tenplus') {
        prompt = 'Use 10 × ' + a + ' to find 11 × ' + a + '.'; frame = '10 × ' + a + ' = []\n[] + ' + a + ' = []'; ans = [String(10 * a), String(10 * a), String(11 * a)];
        steps = [{ text: 'Work out 10 × ' + a + '.', change: 10 * a + '', say: '11 groups is 10 groups and 1 more.' }, { text: 'Add 1 more ' + a + '.', change: 10 * a + ' + ' + a + ' = ' + 11 * a + '; ' + ans.join(', '), say: '11 × ' + a + ' = ' + 11 * a + '.' }];
        mistake = (10 * a + 1) + ' = added 1, not 1 group of ' + a + '.';
      } else if (f === 'hd') {
        prompt = 'Halve one number. Double the other. Work out ' + a + ' × 5.'; frame = a + ' × 5 = [] × 10\nSo ' + a + ' × 5 = []'; ans = [String(a / 2), String(5 * a)];
        steps = [{ text: 'Halve ' + a + '. Double 5.', change: a / 2 + ' × 10', say: 'Half of ' + a + ' is ' + a / 2 + '. Double 5 is 10.' }, { text: 'Multiply by 10.', change: a / 2 + ' × 10 = ' + 5 * a + '; ' + ans.join(', '), say: 'The answer is ' + 5 * a + '.' }];
        mistake = 10 * a + ' = doubled 5 but did not halve ' + a + '.';
      } else {
        var tt = a - a % 10, o = a % 10;
        story = v.n1 + ' and ' + v.n2 + ' work out ' + a + ' × 5.'; prompt = 'Use both ways.'; frame = 5 * tt + ' + ' + 5 * o + ' = []\n' + a + ' × 10 = []\nHalf of [] = []'; ans = [String(5 * a), String(10 * a), String(10 * a), String(5 * a)];
        steps = [{ text: v.n1 + ': ' + tt + ' × 5, then ' + o + ' × 5, then add.', change: 5 * tt + ' + ' + 5 * o + ' = ' + 5 * a, say: 'Split ' + a + ' into tens and ones.' },
          { text: v.n2 + ': ' + a + ' × 10, then halve.', change: a + ' × 10 = ' + 10 * a + ', half is ' + 5 * a + '; ' + ans.join(', '), say: 'Both ways give ' + 5 * a + '.' }];
        mistake = 10 * a + ' = forgot to halve.';
      }
      return { story: story, prompt: prompt, frame: frame, picture: '', ans: ans, join: ', ', leak: ans.length > 1 ? 'joined' : '', steps: steps, mistake: mistake, meta: { max: 12 * a } };
    }
  };

  // ---- multdiv_cmp10 (G5): compare with × or ÷ 10, 100, 1,000. params.op × ("Compare. Circle <, > or =. 7.2 × 10 × 10 ?
  // 7.2 × 1,000") or ÷ ("5.7 ÷ 10 ? 57 ÷ 100"). The right side is the same number moved the same (=), or one place too
  // far or too short (< or >). Tiers (c): whole numbers; 1 decimal place; 2 decimal places.
  var CP_TIERS = [{ c: 0, simple: 1 }, { c: 1, simple: 1 }, { c: 2, simple: 1 }];
  D.multdiv_cmp10 = {
    label: 'Compare: × and ÷ by 10, 100, 1,000', grades: ['G5'],
    defaults: { G5: 1 },
    tiers: function () { return CP_TIERS; },
    pick: function (r, t, P) {
      var dp = t.c, m = ri(r, dp === 0 ? 12 : 11, dp === 2 ? 999 : 99);
      if (m % 10 === 0) m++;
      return { m: m, dp: dp, rel: pick(r, ['<', '>', '=']), sh: pick(r, [0, 1]) };
    },
    build: function (v, P) {
      var div = P.op === '÷', dp = v.dp, x = v.m / Math.pow(10, dp), X = K.fmtDec ? K.fmtDec(x, dp) : x.toFixed(dp), left, right, lv, rv;
      function show(n, d) { return d <= 0 ? fmt(Math.round(n)) : n.toFixed(d); }
      // values in thousandths (whole numbers) so the comparison is exact
      var base = v.m * Math.pow(10, 3 - dp);
      if (!div) {
        left = X + ' × 10 × 10'; lv = base * 100;
        if (v.rel === '=') { right = v.sh ? show(x / 10, dp + 1) + ' × 1,000' : X + ' × 100'; rv = base * 100; }
        else if (v.rel === '<') { right = X + ' × 1,000'; rv = base * 1000; }
        else { right = X + ' × 10'; rv = base * 10; }
      } else {
        left = X + ' ÷ 10'; lv = base / 10;
        if (v.rel === '=') { right = show(x * 10, Math.max(0, dp - 1)) + ' ÷ 100'; rv = base / 10; }
        else if (v.rel === '<') { right = X + ' ÷ 100'; rv = base / 100; }
        else { right = show(x * 10, Math.max(0, dp - 1)) + ' ÷ 10'; rv = base; }
      }
      var rel = lv < rv ? '<' : lv > rv ? '>' : '=', items = ['<', '>', '='], right0 = items.indexOf(rel);
      var why = items.map(function (s) { return s === rel ? '' : 'the two sides are not ' + (s === '=' ? 'equal' : s === '<' ? 'less' : 'greater'); });
      return { prompt: 'Compare. Circle <, > or =.', frame: left + '   ?   ' + right, picture: '', ans: [rel], choices: { style: 'circle', items: items, right: right0, why: why },
        steps: [{ text: 'Work out the left side.', change: left + ' = ' + show(lv / 1000, 3).replace(/\.?0+$/, ''), say: 'Each × 10 moves the digits 1 place.' },
          { text: 'Work out the right side.', change: right + ' = ' + show(rv / 1000, 3).replace(/\.?0+$/, ''), say: 'Count the places.' },
          { text: 'Compare.', change: rel, say: 'Circle ' + rel + '.' }],
        mistake: rel === '=' ? 'Circling <: counted the zeros, not the places moved.' : 'Circling =: the digits move a different number of places.', meta: { max: v.m } };
    }
  };
  demo('multdiv_derive', 'G3, halve and double 12 × 5', 'G3', 1, { a: 12, n1: 'Omar', n2: 'Eman' }, 'Grade 3 · Efficient multiplication · We Do 3', { form: 'hd', c: 1 });
  demo('multdiv_cmp10', 'G5, 7.2 × 10 × 10 and 7.2 × 1,000', 'G5', 1, { m: 72, dp: 1, rel: '<', sh: 0 }, 'Grade 5 · Multiply by 10, 100 and 1,000 · We Do 3', { op: '×', c: 1 });
  // ======================================================================== ROUND 7 END
  // ---- multdiv_claim, round 7 kinds (True or False, Yes or No): dist ("7 × 4 = 5 × 4 + 2 = 22", "7 × 12 = 7 × 10 + 2":
  // the second part not multiplied), adj ("7 × 9 = 70 − 7": take away 1 group), pp ("23 × 57 = 20 × 50 + 3 × 7": only 2
  // of the 4 parts), split3 ("12 × 4 = 2 × 6 × 4"; false: "18 × 7 = 10 × 8 × 7", a split by adding), combo ("3 rides
  // and 5 games make 8 choices": added, not multiplied), divby ("To find 252 ÷ 6, I divide by 3, then by 3": divide by a
  // factor pair, not two numbers that add to 6). P.res: the sentence ends with its value ("= 22").
  CL_TIERS.dist = [{ c: 0 }, { c: 1 }, { c: 2 }]; CL_TIERS.adj = [{ c: 0 }, { c: 1 }, { c: 2 }]; CL_TIERS.pp = [{ c: 0 }, { c: 1 }, { c: 2 }];
  CL_TIERS.split3 = [{ c: 0 }, { c: 1 }, { c: 2 }]; CL_TIERS.combo = [{ c: 0 }, { c: 1 }, { c: 2 }]; CL_TIERS.divby = [{ c: 0 }, { c: 1 }, { c: 2 }];
  ['dist', 'adj', 'pp', 'split3', 'combo', 'divby'].forEach(function (k) { CL_TIERS[k].forEach(function (t) { t.simple = 1; }); CL_DEF[k] = 1; });
  var CL_COMBO = [['rides', 'games'], ['shirts', 'hats'], ['drinks', 'snacks'], ['breads', 'fillings']];
  claimOf = (function (old) {
    return function (kind, r, t, truth, P) {
      var a, b, p, q, i, sent, right, c = t.c;
      if (kind === 'dist') {
        if (c === 2) { a = ri(r, 3, 9); b = pick(r, [11, 12]); p = 10; q = b - 10; }
        else { a = pick(r, [6, 7, 8, 9]); b = c === 0 ? ri(r, 2, 3) : ri(r, 4, 9); p = 5; q = a - 5; if (a === b) b = b === 9 ? 8 : b + 1; }
        var split2 = c === 2, good = split2 ? a + ' × ' + p + ' + ' + a + ' × ' + q : p + ' × ' + b + ' + ' + q + ' × ' + b, bad = split2 ? a + ' × ' + p + ' + ' + q : p + ' × ' + b + ' + ' + q;
        var gv = a * b, bv = split2 ? a * p + q : p * b + q;
        sent = a + ' × ' + b + ' = ' + (truth ? good : bad) + (P.res ? ' = ' + (truth ? gv : bv) : '');
        return { s: sent, right: a + ' × ' + b + ' = ' + good + ' = ' + gv, work: 'Split ' + (split2 ? b : a) + ' into ' + p + ' and ' + q + '.', why: 'Added ' + q + ', not ' + q + (q === 1 ? ' group.' : ' groups.') };
      }
      if (kind === 'adj') {
        a = c === 0 ? ri(r, 2, 5) : c === 1 ? ri(r, 6, 12) : ri(r, 13, 49);
        if (a === 9 || a % 10 === 0) a++;
        return { s: a + ' × 9 = ' + fmt(10 * a) + ' − ' + (truth ? a : 1), right: a + ' × 9 = ' + fmt(10 * a) + ' − ' + a + ' = ' + fmt(9 * a), work: 'Work out ' + a + ' × 10, then take away 1 group of ' + a + '.', why: 'Took away 1, not 1 group of ' + a + '.' };
      }
      if (kind === 'pp') {
        for (i = 0; i < 200; i++) {
          var t1 = c === 0 ? ri(r, 1, 2) : c === 1 ? ri(r, 2, 5) : ri(r, 6, 9), o1 = c === 0 ? ri(r, 1, 4) : ri(r, 2, 9), t2 = c === 0 ? ri(r, 1, 2) : c === 1 ? ri(r, 2, 5) : ri(r, 6, 9), o2 = c === 0 ? ri(r, 1, 4) : ri(r, 2, 9);
          a = 10 * t1 + o1; b = 10 * t2 + o2; if (a === b || (c === 1 && Math.max(t1, t2) < 3)) continue;
          var all = 10 * t1 + ' × ' + 10 * t2 + ' + ' + 10 * t1 + ' × ' + o2 + ' + ' + o1 + ' × ' + 10 * t2 + ' + ' + o1 + ' × ' + o2;
          return { s: a + ' × ' + b + ' = ' + (truth ? all : 10 * t1 + ' × ' + 10 * t2 + ' + ' + o1 + ' × ' + o2), right: a + ' × ' + b + ' = ' + fmt(a * b), work: 'An area model for ' + a + ' × ' + b + ' has 4 parts.', why: 'Left out ' + 10 * t1 + ' × ' + o2 + ' and ' + o1 + ' × ' + 10 * t2 + '.' };
        }
      }
      if (kind === 'split3') {
        for (i = 0; i < 300; i++) {
          var n = c === 0 ? pick(r, [4, 6, 8, 9]) : c === 1 ? pick(r, [12, 14, 15, 16, 18, 20]) : pick(r, [21, 22, 24, 25, 26, 27, 28, 32, 33, 34, 35, 36]);
          var o = ri(r, 2, 9); if (o === n) continue;
          var fs = factorsOf(n).filter(function (y) { return y > 1 && y < n; }); if (!fs.length) continue;
          var x = pick(r, fs), y2 = n / x;
          var ax = n >= 10 ? Math.floor(n / 10) * 10 : ri(r, 2, n - 2), ay = n - ax;
          if (ay < 2 || ax * ay === n) { if (n < 10) { ax = n - 2; ay = 2; if (ax * ay === n) continue; } else continue; }
          var pair = truth ? x + ' × ' + y2 : ax + ' × ' + ay, ex = n >= 10 ? n + ' × ' + o + ' = ' + pair + ' × ' + o : o + ' × ' + n + ' = ' + o + ' × ' + pair;
          return { s: ex, right: n + ' = ' + x + ' × ' + y2 + ', so ' + (n >= 10 ? n + ' × ' + o : o + ' × ' + n) + ' = ' + fmt(n * o), work: 'Is ' + pair + ' the same as ' + n + '?', why: ax + ' × ' + ay + ' is ' + ax * ay + ', not ' + n + '.' };
        }
      }
      if (kind === 'combo') {
        for (i = 0; i < 100; i++) {
          var hi7 = [3, 6, 9][c], lo7 = [2, 4, 7][c]; a = ri(r, 2, hi7); b = ri(r, 2, hi7);
          if (a * b === a + b || Math.max(a, b) < lo7) continue;
          var w = pick(r, CL_COMBO);
          return { s: a + ' ' + w[0] + ' and ' + b + ' ' + w[1] + ' make ' + (truth ? a * b : a + b) + ' choices', right: a + ' × ' + b + ' = ' + a * b + ' choices', work: 'Each of the ' + a + ' ' + w[0] + ' goes with each of the ' + b + ' ' + w[1] + '.', why: 'Added, not multiplied.' };
        }
      }
      if (kind === 'divby') {
        for (i = 0; i < 300; i++) {
          var d = pick(r, c === 0 ? [4, 6, 8, 9] : c === 1 ? [6, 8, 9, 12] : [12, 14, 15, 16, 18, 24]);
          var fp = factorsOf(d).filter(function (y) { return y > 1 && y * y <= d; }); if (!fp.length) continue;
          var f1 = pick(r, fp), f2 = d / f1, s1 = d >= 10 ? 10 : ri(r, 2, d - 2), s2 = d - s1;
          if (s2 < 2 || s1 * s2 === d) continue;
          var qq = c === 0 ? ri(r, 3, 12) : c === 1 ? ri(r, 13, 99) : ri(r, 101, 499), N = d * qq;
          var A = truth ? [f1, f2] : [s1, s2];
          return { s: 'To find ' + fmt(N) + ' ÷ ' + d + ', I divide by ' + A[0] + ', then by ' + A[1], right: d + ' = ' + f1 + ' × ' + f2 + ', so divide by ' + f1 + ', then by ' + f2 + '. ' + fmt(N) + ' ÷ ' + d + ' = ' + fmt(qq), work: 'Do ' + A[0] + ' and ' + A[1] + ' multiply to ' + d + '?', why: s1 + ' + ' + s2 + ' = ' + d + ', but ' + s1 + ' × ' + s2 + ' = ' + s1 * s2 + '.' };
        }
      }
      return old(kind, r, t, truth, P);
    };
  })(claimOf);


  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'multdiv', strandId: 'multiplication-division-operations', types: Object.keys(D), defs: D };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.multdiv = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
