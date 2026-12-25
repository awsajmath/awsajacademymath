/* Elementary Math: Regenerate engine, Measurement strand, PK and K picture comparisons with NO numbers (L4): which is
 * longer or shorter, taller or shorter, holds more.
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def) and uses Regen.kit.
 * Types (params from lessons/regen/strands/compare_params.py, read from the lesson problem's words and picture):
 *   cmp_length    worms, ribbons, pencils, bars or cube trains lying flat: "Circle the longer worm."           PK K
 *   cmp_height    cube towers, flowers, trees, children or bottles standing up: "Circle the taller tower."     PK K
 *   cmp_capacity  cups, glasses, buckets, jugs, bottles, bowls, tubs: "Circle the one that holds more."         PK K
 *
 * Tim's decisions (L4, 12 Dec; mockup l4b-compare-mockup.png):
 *  - The answer is "circle the picture" at every level (PK cannot read words). K adds the letter A / B (C) by each
 *    picture, as the K lessons do; the answer is then the letter. choices.style 'picture': the objects in the picture
 *    ARE the choices (regen.js choiceAnswer); the key draws a red loop round the right one (meta.keyPicture).
 *  - The ladder lives in the pictures: Easier = 2 things, a big difference, ends lined up; Same = 2 things, a smaller
 *    difference (still 15% or more), ends lined up; Harder = both kinds mixed: 2 things whose ends do NOT line up
 *    ("its end sticks out further" is the mistake), or 3 things lined up (find the longest). Heights: a big gap, a small
 *    gap, then not on the same floor (one stands on a box) or 3 things. Containers: a big difference, a smaller one,
 *    then 3 containers or tall and thin against short and wide ("the tall one holds more" is the mistake).
 *    A lesson problem that already does the Harder kind (P.off: "Compare the ends."; P.n3: "the tallest"; P.trap:
 *    "Tall or wide?") keeps that kind on its Harder tier (compare_params.py sets tier 2).
 *  - The lessons' own objects and drawing styles: look 'pk' copies _pk_b5.lengths / heights (wool worms, satin ribbons,
 *    six-sided pencils, multilink towers, a gray dashed start line, a gray floor); look 'k' copies _yb31.lens / tall
 *    (flat colored bars and pencils, cube trains, an orange dashed start line, letters A and B). Containers copy
 *    _pk_a.container (outlines with a pale blue inside).
 *  - The lesson's own question words ("Circle the longer worm.", "Find the shorter ribbon.", "Which can hold more?
 *    Circle."); 3 things use the -est word ("Circle the longest worm.").
 *
 * Solvers (compare_test.js) MEASURE THE PICTURE: each object is a <g data-obj="i"> group; the solver finds its drawn
 * extent (rects, circles, polygons, paths), the start line, the floor and any box under it, and the inside of each
 * container (<polygon data-inside="1">: area times width), then checks exactly one right answer with a clear margin.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('compare.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle;
  var INK = '#222', FONT = 'font-family="Andika, sans-serif"', KEY = '#c62828';

  function r1(x) { return Math.round(x * 10) / 10; }
  function rnd(r, a, b) { return a + r() * (b - a); }
  function svg(w, h, body) { return K.svgWrap(Math.round(w), Math.round(h), body, 'things to compare'); }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function R(x, y, w, h, f, extra) { return '<rect x="' + r1(x) + '" y="' + r1(y) + '" width="' + r1(w) + '" height="' + r1(h) + '" fill="' + f + '"' + (extra || '') + '/>'; }
  function C(cx, cy, rr, f, extra) { return '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(rr) + '" fill="' + f + '"' + (extra || '') + '/>'; }
  function E(cx, cy, rx, ry, f, extra) { return '<ellipse cx="' + r1(cx) + '" cy="' + r1(cy) + '" rx="' + r1(rx) + '" ry="' + r1(ry) + '" fill="' + f + '"' + (extra || '') + '/>'; }
  function PG(pts, f, extra) { return '<polygon points="' + pts.map(function (p) { return r1(p[0]) + ',' + r1(p[1]); }).join(' ') + '" fill="' + f + '"' + (extra || '') + '/>'; }
  function LN(x1, y1, x2, y2, col, w, extra) { return '<line x1="' + r1(x1) + '" y1="' + r1(y1) + '" x2="' + r1(x2) + '" y2="' + r1(y2) + '" stroke="' + col + '" stroke-width="' + w + '"' + (extra || '') + '/>'; }
  function ST(w) { return ' stroke="' + INK + '" stroke-width="' + w + '"'; }
  function pt(x, y) { return r1(x) + ',' + r1(y); }

  // the lessons' colors (_pk_a, _k_addition, _yb31 LCOL) and their names (the answer names the circled picture)
  var COL = { pink: '#e85d9a', orange: '#f28c28', blue: '#2f6fd1', red: '#d62828', green: '#3f9b3a', purple: '#7b4bb7', yellow: '#f2c300' };
  var LIGHT = { '#d62828': '#f6a5a5', '#2f6fd1': '#9cc0f0', '#3f9b3a': '#bfe6a8', '#f2c300': '#fff0a0', '#7b4bb7': '#cdb5e8', '#e85d9a': '#f8c4dc', '#f28c28': '#ffc999' };
  var DARK = { '#d62828': '#b83232', '#2f6fd1': '#1f4f9c', '#3f9b3a': '#2e7a2a', '#f2c300': '#c9a400', '#7b4bb7': '#563487', '#e85d9a': '#b8406f', '#f28c28': '#c2610e' };
  var KCOL = ['pink', 'blue', 'orange', 'green'];          // _yb31 LCOL: the K pictures color A, B, C in this order

  // ================================================================ things lying flat (_pk_b5 and _yb31.lens)
  function ribbon(L, col, x, y, h) {
    var n = Math.max(2, Math.floor(L / 46)), lt = LIGHT[col], b = PG([[x, y], [x + L, y], [x + L - 12, y + h / 2], [x + L, y + h], [x, y + h], [x + 12, y + h / 2]], col);
    for (var i = 1; i < n; i += 2) b += R(x + 14 + i * (L - 28) / n, y, (L - 28) / n, h, lt);
    b += LN(x + 14, y + h * 0.22, x + L - 14, y + h * 0.22, 'white', 3, ' stroke-linecap="round" opacity=".55"');
    return b + PG([[x, y], [x + L, y], [x + L - 12, y + h / 2], [x + L, y + h], [x, y + h], [x + 12, y + h / 2]], 'none', ST(2.4) + ' stroke-linejoin="round"');
  }
  function pencil(L, col, x, y, h) {
    var tip = h * 1.3, er = h * 0.55, band = h * 0.4, xb = x + er + band;
    return R(x, y + 1, er + 4, h - 2, '#f4a6b8', ' rx="' + r1(h * 0.25) + '"' + ST(2.2)) + R(x + er, y, band, h, '#c9ccd1', ST(2.2)) +
      LN(x + er + band * 0.35, y, x + er + band * 0.35, y + h, '#8a8f96', 1.4) + LN(x + er + band * 0.7, y, x + er + band * 0.7, y + h, '#8a8f96', 1.4) +
      R(xb, y, L - tip - er - band, h, col, ST(2.2)) + R(xb, y + h * 0.33, L - tip - er - band, h * 0.34, LIGHT[col], ' opacity=".7"') +
      PG([[x + L - tip, y], [x + L, y + h / 2], [x + L - tip, y + h]], '#f3d9b1', ST(2.2) + ' stroke-linejoin="round"') +
      PG([[x + L - tip * 0.32, y + h * 0.34], [x + L, y + h / 2], [x + L - tip * 0.32, y + h * 0.66]], col, ST(1.4));
  }
  function worm(L, col, x, y, h) {
    var b = R(x, y, L, h, col, ' rx="' + h / 2 + '"' + ST(2.4)), n = Math.max(2, Math.floor((L - h) / 34));
    for (var i = 1; i <= n; i++) {
      var xx = x + h * 0.25 + i * (L - h * 1.1) / (n + 1);
      b += '<path d="M' + pt(xx, y + 5) + ' Q' + pt(xx - 6, y + h / 2) + ' ' + pt(xx, y + h - 5) + '" fill="none"' + ST(1.6) + ' opacity=".35"/>';
    }
    b += R(x + h * 0.3, y + h * 0.16, L - h * 0.9, h * 0.16, LIGHT[col], ' rx="' + r1(h * 0.08) + '" opacity=".8"');
    var ex = x + L - h * 0.42, ey = y + h * 0.4;
    return b + C(ex, ey, h * 0.15, 'white', ST(1.4)) + C(ex + h * 0.04, ey, h * 0.07, INK) +
      '<path d="M' + pt(ex - h * 0.18, y + h * 0.68) + ' Q' + pt(ex, y + h * 0.82) + ' ' + pt(ex + h * 0.16, y + h * 0.66) + '" fill="none"' + ST(1.8) + ' stroke-linecap="round"/>' +
      C(ex - h * 0.26, y + h * 0.62, h * 0.07, '#f28aa0', ' opacity=".7"');
  }
  function barK(L, col, x, y, h) { return R(x, y, L, h, col, ' rx="7"' + ST(2)); }
  function pencilK(L, col, x, y, h) {
    return R(x, y, L - h * 0.9, h, col, ST(2)) + PG([[x + L - h * 0.9, y], [x + L, y + h / 2], [x + L - h * 0.9, y + h]], '#f5d9a8', ST(2)) +
      PG([[x + L - h * 0.3, y + h / 2 - h * 0.17], [x + L, y + h / 2], [x + L - h * 0.3, y + h / 2 + h * 0.17]], INK);
  }
  function train(n, col, x, y, s) { var b = ''; for (var j = 0; j < n; j++) b += R(x + j * s, y, s, s, col, ST(1.8)); return b; }
  var FLAT = { worm: { pk: [worm, 40] }, ribbon: { pk: [ribbon, 36], k: [barK, 34] }, pencil: { pk: [pencil, 30], k: [pencilK, 34] },
    bar: { pk: [barK, 24], k: [barK, 34] }, train: { pk: [train, 38], k: [train, 34] } };
  var NOUN = { worm: 'worm', ribbon: 'ribbon', pencil: 'pencil', bar: 'ribbon', train: 'train', tower: 'tower', flower: 'flower',
    tree: 'tree', kid: 'child', bottle: 'bottle' };
  var PLURAL = { child: 'children' };
  function plural(n) { return PLURAL[n] || n + 's'; }

  // the key: a loose red loop round the right picture (never inside another one's picture: it hugs its own box)
  function loop(b, W, H) {
    var x0 = Math.max(2, b[0] - 9), y0 = Math.max(2, b[1] - 8), x1 = Math.min(W - 2, b[2] + 9), y1 = Math.min(H - 2, b[3] + 8);
    return '<rect data-key="1" x="' + r1(x0) + '" y="' + r1(y0) + '" width="' + r1(x1 - x0) + '" height="' + r1(y1 - y0) + '" rx="' + r1(Math.min(24, (y1 - y0) / 2, (x1 - x0) / 2)) + '" fill="none" stroke="' + KEY + '" stroke-width="4"/>';
  }
  function withKey(pic, box) {
    var m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(pic);
    return pic.replace('</svg>', loop(box, +m[1], +m[2]) + '</svg>');
  }

  // items: [{ L (px, or cubes for a train), dx, col }], o: { kind, look, start, letters }
  function flatPic(items, o) {
    var f = (FLAT[o.kind] || FLAT.ribbon)[o.look] || FLAT[o.kind].pk || FLAT.ribbon.pk, draw = f[0], h = f[1];
    var k = o.look === 'k', lw = o.letters ? 30 : 0, x0 = k ? lw + 12 : 24, gap = k ? 26 : 34, y = k ? 8 : 18, body = '', boxes = [], mx = 0;
    items.forEach(function (it, i) {
      var x = x0 + (o.kind === 'train' ? it.dx * h : it.dx), L = o.kind === 'train' ? it.L * h : it.L;
      if (o.letters) body += '<text x="' + lw + '" y="' + r1(y + h / 2 + 30 * 0.36) + '" ' + FONT + ' font-size="30" font-weight="700" text-anchor="end">' + 'ABC'[i] + '</text>';
      body += '<g data-obj="' + i + '" data-kind="' + o.kind + '">' + draw(o.kind === 'train' ? it.L : L, it.col, x, y, h) + '</g>';
      boxes.push([x, y, x + L, y + h]);
      mx = Math.max(mx, x + L);
      y += h + gap;
    });
    var H = y - gap + (k ? 10 : 18);
    if (o.start) body = (k ? LN(x0, 0, x0, H, '#c4560c', 2.5, ' data-start="1" stroke-dasharray="7 5"') : LN(x0, 4, x0, H - 4, '#8a8f96', 3, ' data-start="1" stroke-dasharray="8 6"')) + body;
    var W = mx + 14;
    return { pic: svg(W, H, body), boxes: boxes, W: W, H: H };
  }

  // ================================================================ things standing up (_pk_b5.heights and _yb31.tall)
  function cubePK(x, y, s, col, stud) {
    var d = s * 0.14, o = R(x, y, s, s, col, ST(2)) + R(x + s - d, y + 1, d - 1, s - 2, DARK[col], ' opacity=".55"') +
      R(x + s * 0.2, y + s * 0.2, s * 0.5, s * 0.5, 'none', ' rx="' + r1(s * 0.08) + '" stroke="' + DARK[col] + '" stroke-width="1.6" opacity=".6"');
    if (stud) o += R(x + s * 0.3, y - s * 0.13, s * 0.4, s * 0.13, col, ' rx="' + r1(s * 0.04) + '"' + ST(1.6));
    return o;
  }
  // each upright thing: { w(h): its width, draw(cx, base, h, col) } (h in px, or cubes for a tower)
  var UP = {
    tower: { pk: { s: 40, w: function () { return 42; }, draw: function (cx, base, n, col) { var b = '', s = 40; for (var j = 0; j < n; j++) b += cubePK(cx - s / 2, base - (j + 1) * s, s, col, j === n - 1); return b; } },
      k: { s: 34, w: function () { return 34; }, draw: function (cx, base, n, col) { var b = '', s = 34; for (var j = 0; j < n; j++) b += R(cx - s / 2, base - (j + 1) * s, s, s, col, ST(1.8)); return b; } } },
    flower: { pk: { w: function () { return 70; }, draw: function (cx, base, h, col) {
      var hs = Math.min(32, h * 0.19), rr = hs * 0.86, cy = base - h + rr, b = LN(cx, base, cx, cy, '#3f9b3a', 5);
      b += E(cx + 10, base - h * 0.4, 12, 6, '#3f9b3a');
      for (var i = 0; i < 5; i++) { var a = i * 2 * Math.PI / 5 - Math.PI / 2; b += C(cx + Math.cos(a) * hs * 0.5, cy + Math.sin(a) * hs * 0.5, hs * 0.36, col, ST(1.8)); }
      return b + C(cx, cy, hs * 0.3, '#f2c300', ST(1.8)); } },
      k: { w: function (h) { return Math.max(h * 0.3, 50); }, draw: function (cx, base, h, col) {
        var rr = Math.max(h * 0.12, 9), cy = base - h + rr * 1.65, b = LN(cx, base, cx, cy, '#3f9b3a', 5) + E(cx + 12, base - h * 0.35, 12, 6, '#3f9b3a');
        [[0, -1], [1, 0], [0, 1], [-1, 0]].forEach(function (d) { b += C(cx + rr * 0.9 * d[0], cy + rr * 0.9 * d[1], rr * 0.75, col, ST(1.4)); });
        return b + C(cx, cy, rr * 0.6, '#f2c300', ST(1.4)); } } },
    tree: { pk: { w: function (h) { return h * 0.74; }, draw: function (cx, base, h, col) {
      var t = h * 0.07;
      return PG([[cx - t, base], [cx - t * 0.7, base - h * 0.5], [cx - t * 1.8, base - h * 0.62], [cx - t * 0.2, base - h * 0.56], [cx + t * 1.6, base - h * 0.66], [cx + t * 0.7, base - h * 0.5], [cx + t, base]], '#8a5a2b', ST(1.8) + ' stroke-linejoin="round"') +
        C(cx - h * 0.15, base - h * 0.66, h * 0.19, col, ST(2)) + C(cx + h * 0.15, base - h * 0.66, h * 0.19, col, ST(2)) + C(cx, base - h * 0.8, h * 0.2, col, ST(2)) +
        E(cx, base - h * 0.66, h * 0.26, h * 0.12, col) + C(cx - h * 0.06, base - h * 0.86, h * 0.05, 'white', ' opacity=".25"'); } },
      k: { w: function (h) { return Math.max(h * 0.6, 50); }, draw: function (cx, base, h) {
        var tw = Math.max(h * 0.09, 8);
        return R(cx - tw / 2, base - h * 0.35, tw, h * 0.35, '#8a5a2b', ST(1.6)) + PG([[cx, base - h], [cx + h * 0.28, base - h * 0.3], [cx - h * 0.28, base - h * 0.3]], '#3f9b3a', ST(2)); } } },
    kid: { pk: { w: function (h) { return Math.max(h * 0.42, 46); }, draw: kid }, k: { w: function (h) { return Math.max(h * 0.45, 50); }, draw: kid } },
    bottle: { pk: { w: function () { return 44; }, draw: function (cx, base, h, col) {
      var w = 40;
      return R(cx - w / 2, base - h * 0.75, w, h * 0.75, col, ' rx="10"' + ST(1.8)) + R(cx - 9, base - h * 0.9, 18, h * 0.15 + 4, col, ST(1.8)) +
        R(cx - 11, base - h, 22, h * 0.1 + 2, '#2f6fd1', ' rx="3"' + ST(1.8)); } } }
  };
  UP.bottle.k = UP.bottle.pk;
  // a simple standing child (_pk_b7.kid), feet on base, exactly h tall (the top of the hair)
  function kid(cx, base, h, shirt) {
    var rr = h * 0.15, hy = base - h + rr, b = '';
    b += R(cx - h * 0.14, base - h * 0.34, h * 0.1, h * 0.34, '#333') + R(cx + h * 0.04, base - h * 0.34, h * 0.1, h * 0.34, '#333');
    b += '<path d="M' + pt(cx - h * 0.2, base - h * 0.32) + ' L' + pt(cx - h * 0.17, hy + rr + 4) + ' L' + pt(cx + h * 0.17, hy + rr + 4) + ' L' + pt(cx + h * 0.2, base - h * 0.32) + ' Z" fill="' + shirt + '"' + ST(1.8) + '/>';
    b += C(cx, hy, rr, '#e9b98f', ST(1.8));
    b += '<path d="M' + pt(cx - rr, hy - rr * 0.1) + ' Q' + pt(cx - rr * 0.9, hy - rr * 1.12) + ' ' + pt(cx, hy - rr) + ' Q' + pt(cx + rr * 0.9, hy - rr * 1.12) + ' ' + pt(cx + rr, hy - rr * 0.1) + ' Q' + pt(cx, hy - rr * 0.6) + ' ' + pt(cx - rr, hy - rr * 0.1) + ' Z" fill="#4a2f1b"/>';
    b += C(cx - rr * 0.35, hy + rr * 0.05, rr * 0.1, INK) + C(cx + rr * 0.35, hy + rr * 0.05, rr * 0.1, INK);
    return b + '<path d="M' + pt(cx - rr * 0.35, hy + rr * 0.45) + ' Q' + pt(cx, hy + rr * 0.7) + ' ' + pt(cx + rr * 0.35, hy + rr * 0.45) + '" fill="none"' + ST(1.6) + '/>';
  }
  // a wooden box under a thing that does not stand on the floor (Harder): its top is the thing's floor
  function box(cx, base, w, h) {
    var b = R(cx - w / 2, base - h, w, h, '#c98a4a', ST(2));
    for (var y = base - h + 14; y < base - 6; y += 16) b += LN(cx - w / 2 + 3, y, cx + w / 2 - 3, y, '#8a5a2b', 1.6);
    return '<g data-stand="1">' + b + '</g>';
  }
  // items: [{ h (px or cubes), col, stand (px) }], o: { kind, look, letters }
  function upPic(items, o) {
    var U = UP[o.kind][o.look] || UP[o.kind].pk, k = o.look === 'k', s = U.s || 1, gap = k ? 60 : 50;
    var tall = function (it) { return (o.kind === 'tower' ? it.h * s + s * 0.13 : it.h) + (it.stand || 0); };
    var top = Math.max.apply(null, items.map(tall)) + 14, base = r1(top + 4), x = 16, body = '', boxes = [], xs = [];
    items.forEach(function (it, i) {
      var w = Math.max(U.w(it.h), it.stand ? 60 : 0), cx = x + w / 2, fl = base - (it.stand || 0);
      if (it.stand) body += box(cx, base, Math.max(U.w(it.h) + 18, 60), it.stand);
      body += '<g data-obj="' + i + '" data-kind="' + o.kind + '">' + U.draw(cx, fl, it.h, it.col) + '</g>';
      var hh = o.kind === 'tower' ? it.h * s + s * 0.13 : it.h;
      boxes.push([cx - U.w(it.h) / 2, fl - hh, cx + U.w(it.h) / 2, fl]);
      xs.push(cx);
      x += w + gap;
    });
    var W = x - gap + 16, Ht = base + 8;
    body += LN(2, base, W - 2, base, k ? '#555' : '#8a8f96', k ? 3 : 4, ' data-ground="1"');
    if (o.letters) { xs.forEach(function (cx, i) { body += '<text x="' + r1(cx) + '" y="' + r1(base + 38) + '" ' + FONT + ' font-size="30" font-weight="700" text-anchor="middle">' + 'ABC'[i] + '</text>'; }); Ht = base + 50; }
    return { pic: svg(W, Ht, body), boxes: boxes, W: W, H: Ht };
  }

  // ================================================================ containers (_pk_a.container: outlines, a pale blue inside)
  var WATER = '#eef7fd';
  // each: (cx, base, w, h) -> { body, inside: [[x, y] ...] (the space that holds water), x0, x1, top }
  var CONT = {
    glass: function (cx, base, w, h) {
      var tl = cx - w / 2, tr = cx + w / 2, bl = cx - w * 0.36, br = cx + w * 0.36, ins = [[tl, base - h], [tr, base - h], [br, base], [bl, base]];
      return { inside: ins, x0: tl, x1: tr, top: base - h, body: PG(ins, WATER, ST(3) + ' stroke-linejoin="round"') };
    },
    cup: function (cx, base, w, h) {
      var x0 = cx - w / 2, x1 = cx + w / 2, ins = [[x0, base - h], [x1, base - h], [x1, base], [x0, base]], k = w * 0.32;
      return { inside: ins, x0: x0, x1: x1 + k, top: base - h, body: PG(ins, WATER, ST(3) + ' stroke-linejoin="round"') +
        '<path d="M' + pt(x1, base - h * 0.8) + ' Q' + pt(x1 + k, base - h * 0.8) + ' ' + pt(x1 + k, base - h * 0.5) + ' Q' + pt(x1 + k, base - h * 0.2) + ' ' + pt(x1, base - h * 0.2) + '" fill="none"' + ST(Math.max(3, w * 0.05)) + '/>' };
    },
    bucket: function (cx, base, w, h) {
      var tl = cx - w / 2, tr = cx + w / 2, bl = cx - w * 0.37, br = cx + w * 0.37, ins = [[tl, base - h], [tr, base - h], [br, base], [bl, base]];
      return { inside: ins, x0: tl, x1: tr, top: base - h - h * 0.2, body: '<path d="M' + pt(tl + 4, base - h) + ' Q' + pt(cx, base - h - h * 0.4) + ' ' + pt(tr - 4, base - h) + '" fill="none"' + ST(3) + '/>' +
        PG(ins, WATER, ST(3) + ' stroke-linejoin="round"') + LN(tl, base - h, tr, base - h, '#d62828', 7) };
    },
    jug: function (cx, base, w, h) {
      var x0 = cx - w / 2, x1 = cx + w / 2, ins = [[x0, base - h], [x1, base - h], [x1, base], [x0, base]], k = w * 0.3;
      return { inside: ins, x0: x0 - 10, x1: x1 + k, top: base - h, body: PG([[x0, base - h], [x0 - 10, base - h - 8], [x0 + w * 0.25, base - h]], WATER, ST(2.6)) + PG(ins, WATER, ST(3) + ' stroke-linejoin="round"') +
        '<path d="M' + pt(x1, base - h * 0.85) + ' Q' + pt(x1 + k, base - h * 0.85) + ' ' + pt(x1 + k, base - h * 0.55) + ' Q' + pt(x1 + k, base - h * 0.25) + ' ' + pt(x1, base - h * 0.25) + '" fill="none"' + ST(Math.max(3, w * 0.05)) + '/>' };
    },
    bottle: function (cx, base, w, h) {
      var x0 = cx - w / 2, x1 = cx + w / 2, nw = Math.max(10, w * 0.36), sh = base - h * 0.68, nk = base - h * 0.84;
      var ins = [[cx - nw / 2, base - h], [cx + nw / 2, base - h], [cx + nw / 2, nk], [x1, sh], [x1, base], [x0, base], [x0, sh], [cx - nw / 2, nk]];
      return { inside: ins, x0: x0, x1: x1, top: base - h - 8, body: PG(ins, WATER, ST(3) + ' stroke-linejoin="round"') + R(cx - nw / 2 - 3, base - h - 8, nw + 6, 10, '#2f6fd1', ' rx="3"' + ST(1.8)) };
    },
    bowl: function (cx, base, w, h) {
      var ins = [], n = 16;
      for (var i = 0; i <= n; i++) { var a = Math.PI * i / n; ins.push([cx - Math.cos(a) * w / 2, base - h + Math.sin(a) * h]); }
      return { inside: ins, x0: cx - w / 2, x1: cx + w / 2, top: base - h, body: PG(ins, WATER, ST(3) + ' stroke-linejoin="round"') + LN(cx - w / 2 - 4, base - h, cx + w / 2 + 4, base - h, INK, 4, ' stroke-linecap="round"') };
    },
    tub: function (cx, base, w, h) {
      // a bath (the K lesson's own): open at the top, a rim that sticks out, round bottom corners, two feet
      var x0 = cx - w / 2, x1 = cx + w / 2, bt = base - 10, k = Math.min(18, h * 0.3), ins = [[x0, base - h], [x1, base - h], [x1, bt - k], [x1 - k, bt], [x0 + k, bt], [x0, bt - k]];
      return { inside: ins, x0: x0 - 6, x1: x1 + 6, top: base - h, body: PG(ins, WATER) +
        '<path d="M' + pt(x0, base - h) + ' L' + pt(x0, bt - k) + ' Q' + pt(x0, bt) + ' ' + pt(x0 + k, bt) + ' L' + pt(x1 - k, bt) + ' Q' + pt(x1, bt) + ' ' + pt(x1, bt - k) + ' L' + pt(x1, base - h) + '" fill="none"' + ST(3.4) + ' stroke-linejoin="round"/>' +
        LN(x0 - 6, base - h, x0 + 4, base - h, INK, 4, ' stroke-linecap="round"') + LN(x1 - 4, base - h, x1 + 6, base - h, INK, 4, ' stroke-linecap="round"') +
        LN(x0 + k, bt, x0 + k - 6, base, INK, 4) + LN(x1 - k, bt, x1 - k + 6, base, INK, 4) };
    }
  };
  var CNOUN = { glass: 'glass', cup: 'cup', bucket: 'bucket', jug: 'pitcher', bottle: 'bottle', bowl: 'bowl', tub: 'tub' };
  // the space inside: its area times its width (a round container's volume, up to a constant)
  function area(p) { var a = 0; for (var i = 0; i < p.length; i++) { var q = p[(i + 1) % p.length]; a += p[i][0] * q[1] - q[0] * p[i][1]; } return Math.abs(a) / 2; }
  function volume(p) { var xs = p.map(function (q) { return q[0]; }); return area(p) * (Math.max.apply(null, xs) - Math.min.apply(null, xs)); }
  function contPic(items, o) {
    var gap = 40, top = Math.max.apply(null, items.map(function (it) { return it.h * (it.kind === 'bucket' ? 1.22 : 1) + (it.kind === 'bottle' ? 8 : it.kind === 'jug' ? 8 : 0); })) + 12;
    var base = r1(top + 4), x = 14, body = '', boxes = [], xs = [];
    items.forEach(function (it, i) {
      var pre = it.kind === 'jug' ? 12 : 0, c = CONT[it.kind](x + pre + it.w / 2, base, it.w, it.h);
      var g = c.body.replace('<polygon points="' + c.inside.map(function (q) { return pt(q[0], q[1]); }).join(' ') + '"', '<polygon data-inside="1" points="' + c.inside.map(function (q) { return pt(q[0], q[1]); }).join(' ') + '"');
      body += '<g data-obj="' + i + '" data-kind="' + it.kind + '">' + g + '</g>';
      boxes.push([c.x0, c.top, c.x1, base]);
      xs.push(x + pre + it.w / 2);
      x = c.x1 + gap;
    });
    var W = x - gap + 14, Ht = base + 8;
    if (o.letters) { xs.forEach(function (cx, i) { body += '<text x="' + r1(cx) + '" y="' + r1(base + 38) + '" ' + FONT + ' font-size="30" font-weight="700" text-anchor="middle">' + 'ABC'[i] + '</text>'; }); Ht = base + 50; }
    return { pic: svg(W, Ht, body), boxes: boxes, W: W, H: Ht };
  }

  // ================================================================ the ladder
  // tier 0 (Easier) a big difference; tier 1 (Same) a smaller one (15% or more); tier 2 (Harder) ends not lined up /
  // not on the same floor / tall and thin, or 3 things. A lesson problem of the Harder kind sets tier 2 (compare_params.py).
  // af names the rung (as rulerjug's answer forms do): a lesson problem's params carry its own (compare_params.py), so the
  // size-key tier search (Regen.tierForSize) keeps the lesson's rung; the ladder audit skips af (ladder.js SKIP)
  function tiers() { return [{ lv: 0, af: 'big', simple: 1 }, { lv: 1, af: 'small', simple: 1 }, { lv: 2, af: 'hard', simple: 1 }]; }
  // which Harder kind: the lesson's own (off / n3 / trap), else mixed by the problem's own code
  function hardKind(r, P, other) { return P.n3 ? 'three' : (P.off || P.trap) ? other : r() < 0.5 ? other : 'three'; }
  var POS2 = ['top', 'bottom'], POS3 = ['top', 'middle', 'bottom'], SIDE2 = ['left', 'right'], SIDE3 = ['left', 'middle', 'right'];
  function posOf(n, i, rows) { return (rows ? (n === 3 ? POS3 : POS2) : (n === 3 ? SIDE3 : SIDE2))[i]; }
  function colorsFor(r, n, look) {
    if (look === 'k') return KCOL.slice(0, n);
    return shuffle(r, ['pink', 'orange', 'blue', 'red', 'green', 'purple']).slice(0, n);
  }
  // the question in the lesson's words. P.verb: circle | find | which; P.form: abs (long) | cmp (longer) | sup (longest)
  var WORDS = { long: ['long', 'longer', 'longest'], short: ['short', 'shorter', 'shortest'], tall: ['tall', 'taller', 'tallest'] };
  function adjOf(P, n, off) { var w = WORDS[P.word] || WORDS.long; return n === 3 ? w[2] : P.form === 'abs' && !off ? w[0] : w[1]; }
  function askWords(P, noun, adj, sup) {
    var v = P.verb || 'circle';
    if (v === 'who') return 'Find who is ' + (sup ? 'the ' : '') + adj + '.';
    if (v === 'which') return noun === 'one' ? 'Which one is ' + (sup ? 'the ' : '') + adj + '?' : 'Which ' + noun + ' is ' + (sup ? 'the ' : '') + adj + '?';
    return (v === 'find' ? 'Find' : 'Circle') + ' the ' + adj + ' ' + noun + '.';
  }
  function choiceItems(n, look, names, rows) {
    return names.map(function (nm, i) { return look === 'k' ? 'ABC'[i] : nm + ' (' + posOf(n, i, rows) + ')'; });
  }
  // the right one and the mistake behind each wrong one
  function finish(o) {
    var items = choiceItems(o.n, o.look, o.names, o.rows), why = items.map(function (x, i) { return i === o.right ? '' : o.why[i]; });
    var ans = items[o.right];
    o.steps.push({ text: 'Circle it.', change: ans, say: cap(o.names[o.right]) + ' ' + o.sayEnd + '.' });
    return { prompt: o.prompt, picture: o.pic.pic, steps: o.steps, ans: [ans], choices: { style: 'picture', items: items, right: o.right, why: why },
      mistake: '', meta: { keyPicture: withKey(o.pic.pic, o.pic.boxes[o.right]), kind: o.kind3 } };
  }

  // ---------------------------------------------------------------- cmp_length
  function lenRange(P) { return P.kind === 'train' ? [2, P.look === 'k' ? 9 : 9] : [110, P.look === 'k' ? 330 : 400]; }
  function lengthPick(r, t, P) {
    var kind = FLAT[P.kind] ? P.kind : 'worm', look = P.look === 'k' ? 'k' : 'pk', tr = kind === 'train', rg = lenRange(P), lo = rg[0], hi = rg[1];
    var lv = t.lv, k3 = lv === 2 ? hardKind(r, P, 'off') : 'two', n = k3 === 'three' ? 3 : 2, L = [], dx = [0, 0, 0];
    for (var tries = 0; tries < 200; tries++) {
      if (tr) {
        if (lv === 0) { var a = ri(r, 6, hi); L = [a, ri(r, 2, Math.floor(a / 2))]; }
        else if (k3 === 'three') { var c = ri(r, 2, 4), b = c + ri(r, 1, 2), a3 = b + ri(r, 1, 2); L = [a3, b, c]; }
        else { var a1 = ri(r, 4, 7); L = [a1, a1 - 1]; }
        if (k3 === 'off') dx[1] = ri(r, L[0] - L[1] + 1, L[0] - L[1] + 2);
      } else {
        var aa = Math.round(rnd(r, lv === 0 ? 300 : 250, k3 === 'off' ? Math.min(hi, 320) : hi));
        if (lv === 0) L = [aa, Math.round(Math.max(lo, rnd(r, aa / 2.8, aa / 1.9)))];
        else if (k3 === 'three') { var bb = Math.round(aa / rnd(r, 1.2, 1.38)); L = [aa, bb, Math.round(bb / rnd(r, 1.2, 1.38))]; }
        else L = [aa, Math.round(aa / rnd(r, 1.2, 1.42))];
        if (k3 === 'off') dx[1] = Math.round(L[0] - L[1] + rnd(r, 28, 60));
      }
      var lens = L.map(function (x, i) { return (tr ? x * FLAT.train[look][1] : x) + dx[i]; });
      if (Math.min.apply(null, L) < lo || Math.max.apply(null, lens) > (tr ? hi * FLAT.train[look][1] + 60 : hi + 60)) continue;
      if (k3 === 'off' && !(dx[1] >= (tr ? 1 : 50))) continue;
      break;
    }
    // L[0] is the longest. Order on the page: random (an offset thing keeps its offset)
    var order = shuffle(r, L.map(function (x, i) { return i; }));
    var cols = colorsFor(r, n, look);
    return { kind: kind, look: look, k3: k3, lv: lv, n: n, items: order.map(function (j, i) { return { L: L[j], dx: dx[j], col: cols[i] }; }),
      word: P.word === 'short' ? 'short' : 'long', form: P.form || 'cmp', verb: P.verb || 'circle', noun: P.noun || '', letters: look === 'k' };
  }
  function lengthBuild(v) {
    var P = { word: v.word, form: v.form, verb: v.verb }, noun = v.noun || NOUN[v.kind], adj = adjOf(P, v.n, v.k3 === 'off'), sup = v.n === 3, long = v.word !== 'short';
    var start = v.k3 !== 'off';
    var pic = flatPic(v.items.map(function (it) { return { L: it.L, dx: it.dx, col: COL[it.col] }; }), { kind: v.kind, look: v.look, start: start, letters: v.letters });
    var Ls = v.items.map(function (it) { return it.L; }), best = long ? Math.max.apply(null, Ls) : Math.min.apply(null, Ls), right = Ls.indexOf(best);
    var nm = noun === 'one' ? NOUN[v.kind] : noun;
    var names = v.items.map(function (it) { return 'the ' + it.col + ' ' + nm; });
    var prompt = askWords(P, noun, adj, sup);
    if (v.k3 === 'off') prompt = v.look === 'k' ? 'The ' + plural(nm) + ' do not start at the same line. ' + (v.verb === 'which' ? 'Which is ' + adj + '?' : prompt) : 'Compare the ends. ' + prompt;
    var why = v.items.map(function (it, i) {
      if (i === right) return '';
      var endsFurther = it.L + it.dx > v.items[right].L + v.items[right].dx;
      if (v.k3 === 'off') return long ? 'its end sticks out further, but it starts later' : 'its end does not go as far, but it starts sooner: it is longer';
      if (v.n === 3 && it.L !== (long ? Math.min : Math.max).apply(null, Ls)) return long ? 'longer than one, but not the longest' : 'shorter than one, but not the shortest';
      return long ? (endsFurther ? 'it starts later' : 'shorter: its end stops first') : 'longer: its end goes further';
    });
    var steps = [];
    if (start) steps.push({ text: 'Check the start line.', change: 'The starts line up.', say: 'All the ' + plural(nm) + ' start at the dashed line.' });
    else steps.push({ text: 'Compare the ends.', change: 'They start in different places.', say: 'Look where each one starts and where it stops.' });
    var dir = long ? 'goes the furthest' : 'stops first';
    if (!start) steps.push({ text: 'Line them up in your head.', change: cap(names[right]) + ' is ' + (long ? 'longer' : 'shorter') + '.', say: 'Slide them so the starts line up. Then compare the other ends.' });
    else steps.push({ text: 'Look at the other ends.', change: cap(names[right]) + ' ' + (v.n === 3 ? dir : long ? 'goes further' : 'stops first') + '.', say: long ? 'The one that goes further is longer.' : 'The one that stops first is shorter.' });
    return finish({ n: v.n, look: v.look, names: names, rows: true, right: right, why: why, steps: steps, prompt: prompt, pic: pic, kind3: v.k3,
      sayEnd: 'is the ' + adjOf({ word: v.word, form: 'cmp' }, v.n) + ' ' + nm });
  }

  // ---------------------------------------------------------------- cmp_height
  function heightPick(r, t, P) {
    var kind = UP[P.kind] ? P.kind : 'tower', look = P.look === 'k' && UP[kind].k ? 'k' : 'pk', cubes = kind === 'tower', s = cubes ? UP.tower[look].s : 1;
    var lv = t.lv, k3 = lv === 2 ? hardKind(r, P, 'off') : 'two', n = k3 === 'three' ? 3 : 2, H = [], st = [0, 0, 0];
    var lo = kind === 'kid' ? 90 : kind === 'bottle' ? 70 : 60, hi = kind === 'tree' ? 220 : 200;
    for (var tries = 0; tries < 200; tries++) {
      if (cubes) {
        if (lv === 0) { var a = ri(r, 5, 6); H = [a, ri(r, 1, Math.floor(a / 2))]; }
        else if (k3 === 'three') { var c = ri(r, 2, 3), b = c + 1, a3 = b + ri(r, 1, 2); H = [a3, b, c]; }
        else { var a1 = ri(r, 3, k3 === 'off' ? 5 : 6); H = [a1, a1 - 1]; }
        if (k3 === 'off') st[1] = (H[0] - H[1]) * s + ri(r, 22, 34);
      } else {
        var aa = Math.round(rnd(r, lv === 0 ? 170 : 150, k3 === 'off' ? 180 : hi));
        if (lv === 0) H = [aa, Math.round(rnd(r, aa / 2.8, aa / 1.9))];
        else if (k3 === 'three') { var bb = Math.round(aa / rnd(r, 1.2, 1.36)); H = [aa, bb, Math.round(bb / rnd(r, 1.2, 1.36))]; }
        else H = [aa, Math.round(aa / rnd(r, 1.2, 1.42))];
        if (k3 === 'off') st[1] = Math.round(H[0] - H[1] + rnd(r, 22, 40));
      }
      if (!cubes && Math.min.apply(null, H) < lo) continue;
      break;
    }
    var order = shuffle(r, H.map(function (x, i) { return i; })), cols = colorsFor(r, n, look);
    if (kind === 'tree' && look === 'k') cols = cols.map(function () { return 'green'; });
    return { kind: kind, look: look, k3: k3, lv: lv, n: n, items: order.map(function (j, i) { return { h: H[j], stand: st[j], col: cols[i] }; }),
      word: P.word === 'short' ? 'short' : 'tall', form: P.form || 'cmp', verb: P.verb || 'circle', noun: P.noun || '', letters: look === 'k' };
  }
  function heightBuild(v) {
    var P = { word: v.word, form: v.form, verb: v.verb }, noun = v.noun || NOUN[v.kind], adj = adjOf(P, v.n, v.k3 === 'off'), sup = v.n === 3, tall = v.word !== 'short';
    var pic = upPic(v.items.map(function (it) { return { h: it.h, stand: it.stand, col: COL[it.col] }; }), { kind: v.kind, look: v.look, letters: v.letters });
    var Hs = v.items.map(function (it) { return it.h; }), best = tall ? Math.max.apply(null, Hs) : Math.min.apply(null, Hs), right = Hs.indexOf(best);
    var nm = noun === 'one' ? NOUN[v.kind] : noun, sameCol = v.kind === 'tree' && v.look === 'k';
    var names = v.items.map(function (it, i) { return sameCol ? 'the ' + nm + ' on the ' + SIDE3[v.n === 3 ? i : i * 2] : 'the ' + it.col + ' ' + nm; });
    var prompt = askWords(P, noun, adj, sup);
    if (v.k3 === 'off') prompt = 'They do not stand on the same floor. ' + prompt;
    var why = v.items.map(function (it, i) {
      if (i === right) return '';
      if (v.k3 === 'off') return tall ? 'it stands on a box: its top is higher, but it is shorter' : 'its top is lower, but it stands on the floor: it is taller';
      if (v.n === 3 && it.h !== (tall ? Math.min : Math.max).apply(null, Hs)) return tall ? 'taller than one, but not the tallest' : 'shorter than one, but not the shortest';
      return tall ? 'shorter: its top is lower' : 'taller: its top is higher';
    });
    var steps = [];
    if (v.k3 === 'off') steps.push({ text: 'Look at where they stand.', change: 'One stands on a box.', say: 'The box is not part of it. Look at the bottom of each one.' });
    else steps.push({ text: 'Check the floor.', change: 'They stand on the same floor.', say: 'The bottoms line up on the floor.' });
    steps.push({ text: v.k3 === 'off' ? 'Compare from the bottoms.' : 'Compare the tops.', change: cap(names[right]) + ' is ' + (sup ? 'the ' + adj : tall ? 'taller' : 'shorter') + '.',
      say: tall ? 'The one that goes up the highest from its own bottom is tallest.' : 'The one that stops lowest from its own bottom is shortest.' });
    return finish({ n: v.n, look: v.look, names: names, rows: false, right: right, why: why, steps: steps, prompt: prompt, pic: pic, kind3: v.k3,
      sayEnd: 'is the ' + adjOf({ word: v.word, form: 'cmp' }, v.n) + ' ' + nm });
  }

  // ---------------------------------------------------------------- cmp_capacity
  var BIG = ['bucket', 'jug', 'tub'], SMALL = ['cup', 'glass'], SAME = ['glass', 'bottle', 'bucket', 'jug', 'cup'];
  var DIM = { glass: [60, 80], cup: [60, 62], bucket: [90, 84], jug: [70, 92], bottle: [54, 110], bowl: [120, 60], tub: [130, 70] };
  function capacityPick(r, t, P) {
    var look = P.look === 'k' ? 'k' : 'pk', lv = t.lv, k3 = lv === 2 ? hardKind(r, P, 'trap') : 'two', n = k3 === 'three' ? 3 : 2, its = [];
    var one = SAME.indexOf(P.kind) >= 0 ? P.kind : pick(r, SAME);
    if (lv === 0 && SAME.indexOf(P.kind) >= 0) {
      // the lesson's own container (two bottles): the same shape, one much bigger
      var d0 = DIM[one], s0 = rnd(r, 1.62, 1.8);
      its = [{ kind: one, w: Math.round(d0[0] * s0 * 0.95), h: Math.round(d0[1] * s0 * 0.95) }, { kind: one, w: Math.round(d0[0] * 0.95), h: Math.round(d0[1] * 0.95) }];
    } else if (lv === 0) {
      var bk = pick(r, BIG), sk = pick(r, SMALL), bw = Math.round(rnd(r, 120, 150)), sw = Math.round(rnd(r, 44, 56));
      its = [{ kind: bk, w: bw, h: Math.round(bk === 'tub' ? rnd(r, 84, 96) : rnd(r, 115, 140)) }, { kind: sk, w: sw, h: Math.round(rnd(r, 50, 66)) }];
    } else if (k3 === 'three') {
      var d = DIM[one], s1 = rnd(r, 1.16, 1.28), s2 = rnd(r, 1.16, 1.28);
      its = [1, s1, s1 * s2].reverse().map(function (s) { return { kind: one, w: Math.round(d[0] * s), h: Math.round(d[1] * s) }; });
    } else if (k3 === 'trap') {
      var wide = pick(r, ['bowl', 'tub']), thin = pick(r, ['glass', 'bottle']);
      its = [{ kind: wide, w: Math.round(rnd(r, 150, 175)), h: Math.round(rnd(r, 56, 70)) }, { kind: thin, w: Math.round(rnd(r, 34, 42)), h: Math.round(rnd(r, 160, 185)) }];
    } else {
      var dd = DIM[one], s = rnd(r, 1.2, 1.32);
      its = [{ kind: one, w: Math.round(dd[0] * s * 1.15), h: Math.round(dd[1] * s * 1.15) }, { kind: one, w: Math.round(dd[0] * 1.15), h: Math.round(dd[1] * 1.15) }];
    }
    var order = shuffle(r, its.map(function (x, i) { return i; }));
    return { look: look, lv: lv, k3: k3, n: n, items: order.map(function (j) { return its[j]; }), form: P.form || 'cmp', verb: P.verb || 'circle', noun: P.noun || '', letters: look === 'k' };
  }
  function capacityBuild(v) {
    var pic = contPic(v.items, { letters: v.letters }), sup = v.n === 3 || v.form === 'sup' && v.n === 3;
    var vols = v.items.map(function (it) { var c = CONT[it.kind](0, 0, it.w, it.h); return volume(c.inside); });
    var right = vols.indexOf(Math.max.apply(null, vols)), more = v.n === 3 ? 'the most' : 'more';
    var same = v.items.every(function (it) { return it.kind === v.items[0].kind; });
    var names = v.items.map(function (it) { return 'the ' + CNOUN[it.kind]; });
    var verb = v.verb, noun = v.noun, prompt;
    if (verb === 'which') prompt = noun ? 'Which ' + noun + ' holds ' + more + '?' : 'Which holds ' + more + '?';
    else if (verb === 'whichc') prompt = 'Which can hold ' + more + '? Circle.';
    else prompt = 'Circle the one that holds ' + more + '.';
    if (noun === 'bottle' && verb === 'which' && !same) prompt = 'Which holds ' + more + '?';
    if (v.k3 === 'trap') prompt = 'Tall or wide? ' + prompt;
    var tallest = v.items.map(function (it) { return it.h; }), why = v.items.map(function (it, i) {
      if (i === right) return '';
      if (v.k3 === 'trap') return 'it is taller, but thin: it holds less';
      if (v.n === 3 && vols[i] !== Math.min.apply(null, vols)) return 'bigger than one, but not the biggest';
      return 'smaller: it holds less';
    });
    var steps = [{ text: v.k3 === 'trap' ? 'Look at how tall and how wide.' : 'Look at how big each one is.', change: v.k3 === 'trap' ? 'One is tall and thin. One is short and wide.' : (same ? 'The same shape, not the same size.' : 'A big one and a small one.'),
      say: v.k3 === 'trap' ? 'Tall is not always more. Look at the space inside.' : 'The bigger the space inside, the more it holds.' },
      { text: 'Find the biggest space inside.', change: cap(names[right]) + (same ? ' on the ' + SIDE3[v.n === 3 ? right : right * 2] : '') + ' holds ' + more + '.', say: 'Imagine filling each one with water.' }];
    if (same) names = names.map(function (nm, i) { return nm; });
    return finish({ n: v.n, look: v.look, names: names, rows: false, right: right, why: why, steps: steps, prompt: prompt, pic: pic, kind3: v.k3, sayEnd: 'holds ' + more, tallest: tallest });
  }

  var D = {};
  D.cmp_length = {
    label: 'Compare lengths (no numbers): Circle the longer worm.', grades: ['PK', 'K'], defaults: { PK: 1, K: 1 }, tiers: tiers,
    pick: lengthPick, build: lengthBuild,
    demo: [{ label: 'PK Circle the longer worm.', params: { grade: 'PK', kind: 'worm', word: 'long', tier: 1 },
      values: { kind: 'worm', look: 'pk', k3: 'two', lv: 1, n: 2, items: [{ L: 380, dx: 0, col: 'pink' }, { L: 210, dx: 0, col: 'orange' }], word: 'long', form: 'cmp', verb: 'circle', noun: '', letters: false },
      src: 'PK_Compare_length, You Do 1: Circle the longer worm. (the pink worm, top)' },
    { label: 'K Circle the longer ribbon. (A B)', params: { grade: 'K', kind: 'ribbon', look: 'k', word: 'long', tier: 1 },
      values: { kind: 'ribbon', look: 'k', k3: 'two', lv: 1, n: 2, items: [{ L: 220, dx: 0, col: 'pink' }, { L: 330, dx: 0, col: 'blue' }], word: 'long', form: 'cmp', verb: 'circle', noun: '', letters: true },
      src: 'K_Compare_lengths_and_heights, You Do 3: Circle the longer ribbon. (B)' }]
  };
  D.cmp_height = {
    label: 'Compare heights (no numbers): Circle the taller tower.', grades: ['PK', 'K'], defaults: { PK: 1, K: 1 }, tiers: tiers,
    pick: heightPick, build: heightBuild,
    demo: [{ label: 'PK Circle the shorter tower.', params: { grade: 'PK', kind: 'tower', word: 'short', tier: 1 },
      values: { kind: 'tower', look: 'pk', k3: 'two', lv: 1, n: 2, items: [{ h: 6, stand: 0, col: 'red' }, { h: 3, stand: 0, col: 'blue' }], word: 'short', form: 'cmp', verb: 'circle', noun: '', letters: false },
      src: 'PK_Compare_height, You Do 2: Circle the shorter tower. (the blue tower)' }]
  };
  D.cmp_capacity = {
    label: 'Compare capacity (no numbers): Circle the one that holds more.', grades: ['PK', 'K'], defaults: { PK: 1, K: 1 }, tiers: tiers,
    pick: capacityPick, build: capacityBuild,
    demo: [{ label: 'PK Circle the one that holds more.', params: { grade: 'PK', kind: 'mixed', tier: 1 },
      values: { look: 'pk', lv: 0, k3: 'two', n: 2, items: [{ kind: 'cup', w: 46, h: 52 }, { kind: 'bucket', w: 136, h: 128 }], form: 'cmp', verb: 'circle', noun: '', letters: false },
      src: 'PK_Compare_capacity, You Do 1: Circle the one that holds more. (the bucket, right)' }]
  };
  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  if (typeof module !== 'undefined' && module.exports) module.exports = { volume: volume };
})(typeof window !== 'undefined' ? window : this);
