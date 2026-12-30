/* Measurement, round 2: perimeter, area and volume with the lessons' pictures.
 *
 *   ms_rect    a rectangle or square (side labels, a grid, or words only): perimeter, area, both, a missing side
 *   ms_shape   L and T shapes with side labels or on a grid: perimeter, area (A + B, whole - cut-out), missing sides
 *   ms_poly    triangles, other polygons and regular polygons: perimeter, a missing side
 *   ms_count   squares on a grid (rectangles, any shape, half squares): count, compare A and B, choose, shade more
 *   ms_cubes   cubes (layers, steps with hidden cubes, A and B): the volume
 *   ms_box     a cuboid with side labels or in words: the volume, the height
 *   ms_solid   a solid of 2 prisms: A, B and the total
 * Every flat shape is one polygon drawn to scale, so area2_test.js measures the picture itself.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (!Regen || !ms) throw new Error('area2.js: load regen.js and ms_kit.js first');
  var ri = ms.ri, pick = ms.pick, fmt = ms.fmt, st = ms.st, MINUS = ms.MINUS;

  // ------------------------------------------------------------ units of area and volume, as the lesson writes them
  function sqU(u, s) { return s === 'sup' ? u + '²' : s === 'units' ? 'square units' : s === 'squares' ? 'squares' : 'square ' + u; }
  function cuU(u, s) { return s === 'cubes' ? 'cubes' : s === 'units' ? 'cubic units' : u === 'inch' || u === 'in' ? 'cubic inches' : u + '³'; }
  function len(n, u) { return n + ' ' + (u === 'inch' ? (n === 1 ? 'inch' : 'inches') : u === 'feet' ? (n === 1 ? 'foot' : 'feet') : u); }

  // ------------------------------------------------------------ one polygon, drawn to scale
  // pts in units (clockwise, y down); o = { grid, labels: { edge: text }, red: { edge: 1 }, fill, w, h, cut, split, name }
  function areaOf(pts) { var s = 0; pts.forEach(function (p, i) { var q = pts[(i + 1) % pts.length]; s += p[0] * q[1] - q[0] * p[1]; }); return Math.abs(s) / 2; }
  function perOf(pts) { return pts.reduce(function (s, p, i) { var q = pts[(i + 1) % pts.length]; return s + Math.hypot(p[0] - q[0], p[1] - q[1]); }, 0); }
  function ext(pts) { return [Math.max.apply(0, pts.map(function (p) { return p[0]; })), Math.max.apply(0, pts.map(function (p) { return p[1]; }))]; }
  function draw(pts, o) {
    var e = ext(pts), W = e[0], H = e[1], fs = o.fs || 20;
    var s = o.scale || (o.grid ? Math.min(34, 380 / (W + 2), 260 / (H + 2)) : Math.min((o.w || 320) / W, (o.h || 220) / H));
    var lw = o.labels ? 74 : 6, ox = (o.grid ? s : lw), oy = (o.grid ? s : o.labels ? 34 : 6), b = '';
    var X = function (x) { return ox + x * s; }, Y = function (y) { return oy + y * s; };
    if (o.grid) {
      var g = '', i;
      for (i = 0; i <= W + 2; i++) g += ms.line(i * s, 0, i * s, (H + 2) * s, 'stroke="#a9bccb" stroke-width="1"');
      for (i = 0; i <= H + 2; i++) g += ms.line(0, i * s, (W + 2) * s, i * s, 'stroke="#a9bccb" stroke-width="1"');
      b += ms.part('grid', g);
    }
    b += ms.poly(pts.map(function (p) { return [X(p[0]), Y(p[1])]; }), o.fill || ms.CREAM, 'data-shape="' + (o.name || 'S') + '" stroke="' + ms.INK + '" stroke-width="2.6" stroke-linejoin="round"');
    if (o.grid) {   // the squares inside the shape, so they can be counted
      (o.cells || []).forEach(function (c) { b += ms.rect(X(c[0]), Y(c[1]), s, s, 'none', 'stroke="#33536b" stroke-width="1"'); });
    }
    if (o.cut) b += ms.poly(o.cut.map(function (p) { return [X(p[0]), Y(p[1])]; }), 'none', 'stroke="' + ms.RED + '" stroke-width="2" stroke-dasharray="6 4"');
    if (o.split) b += ms.line(X(o.split[0]), Y(o.split[1]), X(o.split[2]), Y(o.split[3]), 'stroke="' + ms.RED + '" stroke-width="2.4" stroke-dasharray="6 4"');
    (o.names || []).forEach(function (n) { b += ms.txt(X(n[1]), Y(n[2]) + 8, n[0], 22, ' font-weight="700" fill="#1f4e8c"'); });
    pts.forEach(function (p, k) {
      if (!o.labels || o.labels[k] == null) return;
      var q = pts[(k + 1) % pts.length], dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy), nx = dy / L, ny = -dx / L;   // outward for clockwise points
      var t = String(o.labels[k]), half = t.length * fs * 0.28, off = 8 + Math.abs(nx) * half + Math.abs(ny) * fs * 0.5;
      b += ms.txt(X((p[0] + q[0]) / 2) + nx * off, Y((p[1] + q[1]) / 2) + ny * off + fs * 0.35, t, fs, ' data-side="' + k + '"' + (o.red && o.red[k] ? ' fill="' + ms.RED + '" font-weight="700"' : ''));
    });
    var w = o.grid ? (W + 2) * s : W * s + 2 * lw, h = o.grid ? (H + 2) * s : H * s + 2 * oy;
    return { svg: ms.svg(w + 2, h + 2, b, 'a shape'), body: b, w: w, h: h, s: s };
  }
  function rectPts(L, W) { return [[0, 0], [L, 0], [L, W], [0, W]]; }
  function rectCells(L, W) { var c = []; for (var x = 0; x < L; x++) for (var y = 0; y < W; y++) c.push([x, y]); return c; }
  // two shapes side by side with their letters
  function pair(a, b, na, nb) {
    var h = Math.max(a.h, b.h);
    return ms.svg(a.w + b.w + 50, h + 34, ms.part('A', a.body) + '<g transform="translate(' + ms.r1(a.w + 46) + ' 0)">' + ms.part('B', b.body) + '</g>' +
      ms.txt(a.w / 2, h + 26, na || 'A', 22, ' font-weight="700"') + ms.txt(a.w + 46 + b.w / 2, h + 26, nb || 'B', 22, ' font-weight="700"'), 'shapes A and B');
  }

  // ================================================================ 1. rectangles and squares
  ms.fam('ms_rect', {
    label: 'Rectangles: perimeter and area', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function (P) {
      return P.pic === 'grid' && P.sq ? [{ lo: 2, hi: 3 }, { lo: 4, hi: 6 }, { lo: 7, hi: 9 }, { lo: 10, hi: 12 }] : P.pic === 'grid' ? [{ lo: 2, hi: 4 }, { lo: 5, hi: 6 }, { lo: 7, hi: 9 }, { lo: 10, hi: 12 }]
        : [{ lo: 2, hi: 4 }, { lo: 5, hi: 8 }, { lo: 9, hi: 12 }, { lo: 13, hi: 20 }, { lo: 21, hi: 40 }];
    },
    make: function (r, t, P) {
      var u = P.u || 'cm', sq = !!P.sq, L = ri(r, t.lo, t.hi), W = sq ? L : ri(r, Math.max(1, L > 12 ? 2 : 1, Math.ceil(L / 7)), L - 1);
      if (P.ask === 'W' || P.ask === 'WA' || P.ask === 'WAP') W = Math.max(2, W);
      if (P.pic === 'grid' && P.ask === 'A' && L > 2 && W < 2) W = 2;
      if (L > 12 && (P.ask !== 'P' && P.ask !== 'W') && W > 9) W = ri(r, 2, 9);
      if (!sq && L === W) return null;
      var a = sqU(u, P.au), p = 2 * (L + W), A = L * W, v = { L: L, W: W, P: p, A: A, u: u }, c = { ans: [], mistake: '' };
      var add = L + ' + ' + W + ' + ' + L + ' + ' + W, U = len(2, u).slice(2), F = P.fr || 'eq';
      var q = P.q ? ms.say(P.q, v) : '';
      var S1 = st(sq ? 'All 4 sides are ' + L + ' ' + U + '.' : 'Find the length and the width.', len(L, u) + ' and ' + len(W, u), 'Opposite sides of a rectangle are equal.');
      if (P.pic === 'lab') { var lb = {}; lb[2] = len(L, u); if (!sq) lb[1] = len(W, u); c.picture = draw(rectPts(L, W), { labels: lb, fill: P.ask === 'P' ? ms.CREAM : ms.BLUE }).svg; }
      if (P.pic === 'grid') c.picture = draw(rectPts(L, W), { grid: 1, cells: P.ask === 'P' ? [] : rectCells(L, W), fill: P.ask === 'P' ? ms.CREAM : ms.BLUE }).svg;
      if (P.ask === 'P') {
        c.prompt = q || 'Find the perimeter.';
        if (F === 'calc') {
          c.prompt = q || 'Circle the calculation for the perimeter.'; if (A === p || A === L + W) return null;
          c.choices = ms.choices(r, '2 × (' + L + ' + ' + W + ')', [[L + ' + ' + W, 'adds only 2 sides'], ['2 × ' + L + ' + ' + W, 'doubles only the length'], [L + ' × ' + W, 'finds the area']]);
          c.steps = [S1, st('A rectangle has 2 lengths and 2 widths.', '2 × ' + L + ' and 2 × ' + W, 'Every side counts.'), st('Add, then double.', '2 × (' + L + ' + ' + W + ')', 'That is ' + p + ' ' + U + '.')];
          c.ans = []; c.mistake = L + ' + ' + W + ' = added only 2 sides.'; return c;
        }
        if (F === 'abc') {
          c.choices = ms.choices(r, p + ' ' + U, [[(L + W) + ' ' + U, 'added only 2 sides'], [A !== p ? A + ' ' + U : null, 'found the area'], [(p + 2) + ' ' + U, 'counted a side wrongly']]);
          c.steps = [S1, st('Add all 4 sides.', add + ' = ' + p, 'Go all the way around.'), st('Write the unit.', p + ' ' + U, 'The perimeter is ' + p + ' ' + U + '.')];
          c.mistake = (L + W) + ' ' + U + ' = added only 2 sides.'; return c;
        }
        var fr = { eq: ['Perimeter = [] ' + U, [p]], the: ['The perimeter is [] ' + U + '.', [p]], one: ['[] ' + U, [p]], sum4: ['[] + [] + [] + [] = [] ' + U, [L, W, L, W, p]],
          given: [add + ' = [] ' + U, [p]], x4: ['4 × ' + L + ' = [] ' + U, [p]], two: ['2 × ' + L + ' + 2 × ' + W + ' = [] ' + U, [p]], br: ['2 × (' + L + ' + ' + W + ') = [] ' + U, [p]],
          dbl2: ['2 × ' + L + ' = [] ' + U + '\n2 × ' + W + ' = [] ' + U + '\n[] + [] = [] ' + U, [2 * L, 2 * W, 2 * L, 2 * W, p]],
          then: [L + ' + ' + W + ' = [] ' + U + '\n2 × [] = [] ' + U, [L + W, L + W, p]] }[F];
        if (!fr) throw new Error('ms_rect: frame ' + F);
        c.frame = fr[0]; c.ans = fr[1];
        c.steps = [S1, F === 'dbl2' || F === 'two' ? st('Double each side.', 2 * L + ' and ' + 2 * W, 'There are 2 of each side.') : F === 'then' || F === 'br' ? st('Add the length and the width.', L + ' + ' + W + ' = ' + (L + W), 'That is half of the way around.') : st('Go around the shape.', sq ? '4 sides of ' + L : add, 'Every side counts once.'),
          st(sq && F === 'x4' ? 'Multiply by 4.' : F === 'then' || F === 'br' ? 'Double it.' : 'Add.', (F === 'then' || F === 'br' ? '2 × ' + (L + W) : F === 'x4' ? '4 × ' + L : F === 'dbl2' || F === 'two' ? 2 * L + ' + ' + 2 * W : add) + ' = ' + p, 'The perimeter is ' + len(p, u) + '.')];
        c.mistake = (L + W) + ' ' + U + ' = added only 2 sides.';
      } else if (P.ask === 'A') {
        c.prompt = q || 'Find the area.';
        if (F === 'yn') {
          var ok = r() < 0.4, wr = L + W === A ? A + 1 : L + W, X = ok ? A : wr;
          c.prompt = ms.say(P.q || 'Tiny says, “The area is {X} ' + a + '.” Circle Yes or No.', Object.assign({ X: X }, v));
          c.choices = { items: ['Yes', 'No'], right: ok ? 0 : 1, why: ok ? ['', W + ' × ' + L + ' = ' + A] : ['added the 2 sides', ''], style: 'circle', boxes: true };
          c.frame = 'Area = [] ' + a; c.ans = [A];
          c.steps = [st('Find the 2 sides.', W + ' and ' + L, 'Look at the rows and the squares in each row.'), st('Multiply.', W + ' × ' + L + ' = ' + A, ok ? 'It is the same number. Yes.' : 'It is not ' + X + '. No.')];
          c.leak = 'joined'; return c;
        }
        var fa = { eq: ['Area = [] ' + a, [A]], the: ['The area is [] ' + a + '.', [A]], one: ['[] ' + a, [A]], x: ['[] × [] = [] ' + a, [W, L, A]], given: [L + ' × ' + W + ' = [] ' + a, [A]],
          xeq: ['[] × [] = []\nArea = [] ' + a, [W, L, A, A]], rows: ['[] rows of [] squares\n[] × [] = [] ' + a, [W, L, W, L, A]], rowsthe: ['[] rows of [] squares\nThe area is [] ' + a + '.', [W, L, A]] }[F];
        if (!fa) throw new Error('ms_rect: frame ' + F);
        c.frame = fa[0]; c.ans = fa[1];
        c.steps = [P.pic === 'grid' ? st('Count the rows and the squares in 1 row.', W + ' rows of ' + L, 'Each row has the same number of squares.') : st('Find the 2 side lengths.', len(W, u) + ' and ' + len(L, u), 'Area is how much the shape covers.'),
          st('Multiply.', W + ' × ' + L + ' = ' + A, 'Rows times squares in each row.'), st('Write the unit.', A + ' ' + a, 'Area is in ' + a + '.')];
        c.mistake = L + W === A ? p + ' = found the perimeter.' : (L + W) + ' = added the sides, not multiplied.';
      } else if (P.ask === 'AP') {
        c.prompt = q || 'Find the area and the perimeter.';
        c.frame = 'Area = [] ' + a + '\nPerimeter = [] ' + U; c.ans = [A, p]; if (A === p) return null;
        c.steps = [S1, st('Area: multiply the 2 sides.', L + ' × ' + W + ' = ' + A, 'Area is the space inside.'), st('Perimeter: add all 4 sides.', add + ' = ' + p, 'Perimeter is the distance around.')];
        c.mistake = 'Area and perimeter mixed up.';
      } else if (P.ask === 'S') {
        L = W = ri(r, t.lo, t.hi); p = 4 * L; v = { P: p, u: u };
        c.prompt = ms.say(P.q || 'A square has a perimeter of {P} ' + u + '. Find the length of 1 side.', v);
        c.frame = F === 'div' ? p + ' ÷ 4 = [] ' + U : F === 'check' ? p + ' ÷ 4 = [] ' + U + '\nCheck: 4 × [] = ' + p : F === 'one' ? '[] ' + U : '1 side = [] ' + U; c.ans = F === 'check' ? [L, L] : [L];
        c.steps = [st('A square has 4 equal sides.', '4 equal sides', 'Share the perimeter between the 4 sides.'), st('Divide by 4.', p + ' ÷ 4 = ' + L, 'Check: 4 × ' + L + ' = ' + p + '.')];
        c.mistake = (p - 4) + ' ' + U + ' = subtracted 4, not divided by 4.';
      } else if (P.ask === 'W') {
        c.prompt = ms.say(P.q || 'The perimeter of a rectangle is {P} ' + u + '. The length is {L} ' + u + '. Find the width.', v);
        c.frame = F === 'the' ? 'The width is [] ' + U + '.' : 'Width = [] ' + U; c.ans = [W];
        c.steps = [st('Add the 2 lengths.', L + ' + ' + L + ' = ' + 2 * L, 'A rectangle has 2 lengths.'), st('Take them from the perimeter.', p + ' ' + MINUS + ' ' + 2 * L + ' = ' + 2 * W, 'What is left is the 2 widths.'), st('Halve it.', 2 * W + ' ÷ 2 = ' + W, 'The width is ' + len(W, u) + '.')];
        c.mistake = (p - L) + ' ' + U + ' = took away only 1 length.';
        if (P.pic === 'lab') c.picture = draw(rectPts(L, W), { labels: { 0: len(L, u), 1: '?' }, red: { 1: 1 } }).svg;
      } else if (P.ask === 'WA' || P.ask === 'WAP') {
        c.prompt = ms.say(P.q || 'A rectangle has an area of {A} ' + a + '. It is {L} ' + u + ' long. Find the width.', v);
        c.frame = P.ask === 'WAP' ? 'Width = [] ' + U + '\nPerimeter = [] ' + U : F === 'x' ? L + ' × [] = ' + A + '\nThe side is [] ' + U + '.' : 'Width = [] ' + U;
        c.ans = P.ask === 'WAP' ? [W, p] : F === 'x' ? [W, W] : [W];
        c.steps = [st('Area is length times width.', L + ' × ? = ' + A, 'One side is missing.'), st('Divide the area by the side you know.', A + ' ÷ ' + L + ' = ' + W, 'The missing side is ' + len(W, u) + '.')];
        if (P.ask === 'WAP') c.steps.push(st('Add all 4 sides.', add + ' = ' + p, 'The perimeter is ' + len(p, u) + '.'));
        c.mistake = (A - L) + ' = subtracted, not divided.';
        if (P.pic === 'lab') c.picture = draw(rectPts(L, W), { labels: { 0: len(L, u), 1: '?' }, red: { 1: 1 }, fill: ms.BLUE }).svg;
      } else if (P.ask === 'rows') {   // does each rectangle have this perimeter (area)? 3 lines, Yes or No
        var per = P.of !== 'A', goal, list = [], i;
        goal = per ? p : A;
        if (L < 4) W = ri(r, 1, L - 1);
        p = 2 * (L + W); A = L * W; goal = per ? p : A;
        for (i = L - 1; i > 1; i--) { if (per ? L + W - i <= i && L + W - i > 0 : A % i === 0 && A / i <= i) { list.push([i, per ? L + W - i : A / i]); break; } }
        list.push([L, W > 1 && r() < 0.5 ? W - 1 : W + 1 < L ? W + 1 : W - 1 || 2]); list.push([L - 1, W]); list.push([L - 1, W + 2]);
        list = list.filter(function (x) { return x[0] >= x[1] && x[1] > 0; });
        list = ms.shuffle(r, [[L, W]].concat(ms.shuffle(r, list).slice(0, 2))); if (list.length < 3) return null;
        var has = function (x) { return per ? 2 * (x[0] + x[1]) === goal : x[0] * x[1] === goal; };
        if (!list.some(has) || list.every(has)) return null;
        c.prompt = 'Is the ' + (per ? 'perimeter ' + goal + ' ' + U : 'area ' + goal + ' ' + a) + '? Circle Yes or No for each rectangle.';
        c.choices = { style: 'rows', items: ['Yes', 'No'], rows: list.map(function (x) {
          var g = per ? 2 * (x[0] + x[1]) : x[0] * x[1];
          return { text: x[0] + ' ' + U + ' by ' + x[1] + ' ' + U, right: g === goal ? 0 : 1, why: 'it is ' + g };
        }) };
        c.steps = list.map(function (x, k) { var g = per ? 2 * (x[0] + x[1]) : x[0] * x[1]; return st('Rectangle ' + (k + 1) + '.', (per ? '2 × (' + x[0] + ' + ' + x[1] + ') = ' : x[0] + ' × ' + x[1] + ' = ') + g + ': ' + (g === goal ? 'Yes' : 'No'), g === goal ? 'It matches.' : 'It does not match ' + goal + '.'); });
        c.mistake = per ? 'Added only 2 sides.' : 'Added the sides, not multiplied.'; c.ans = [];
      } else throw new Error('ms_rect: ask ' + P.ask);
      if (c.ans.length > 1) c.leak = 'joined';
      return c;
    }
  });

  // ================================================================ 2. L and T shapes
  // L: a W by H rectangle with a cw by ch corner cut out (corner 0 top right, 1 bottom right, 2 bottom left, 3 top left)
  function Lpts(W, H, cw, ch, k) {
    if (k === 0) return [[0, 0], [W - cw, 0], [W - cw, ch], [W, ch], [W, H], [0, H]];
    if (k === 1) return [[0, 0], [W, 0], [W, H - ch], [W - cw, H - ch], [W - cw, H], [0, H]];
    if (k === 2) return [[0, 0], [W, 0], [W, H], [cw, H], [cw, H - ch], [0, H - ch]];
    return [[cw, 0], [W, 0], [W, H], [0, H], [0, ch], [cw, ch]];
  }
  function cutPts(W, H, cw, ch, k) {
    var x = k === 0 || k === 1 ? W - cw : 0, y = k === 0 || k === 3 ? 0 : H - ch;
    return [[x, y], [x + cw, y], [x + cw, y + ch], [x, y + ch]];
  }
  var NOTCH = [[1, 2], [2, 3], [3, 4], [4, 5]];   // the 2 edges beside the cut-out, by corner
  ms.fam('ms_shape', {
    label: 'L shapes: perimeter and area', grades: ['G3', 'G4', 'G5'],
    tiers: function (P) { return P.pic === 'grid' ? [{ lo: 3, hi: 4 }, { lo: 5, hi: 6 }, { lo: 7, hi: 8 }, { lo: 9, hi: 10 }] : [{ lo: 4, hi: 6 }, { lo: 7, hi: 9 }, { lo: 10, hi: 12 }, { lo: 13, hi: 18 }]; },
    make: function (r, t, P) {
      var u = P.u || 'cm', a = sqU(u, P.au), big = ri(r, t.lo, t.hi), oth = ri(r, Math.max(3, big - 4), big), W = r() < 0.65 ? big : oth, H = W === big ? oth : big;
      var cw = ri(r, 1, W - 1), ch = ri(r, 1, H - 1), k = P.ask === 'AB' || P.ask === 'cut' ? 0 : ri(r, 0, 3), F = P.fr || 'eq', T = P.kind === 'T';
      if (T) { if (W < 3) return null; cw = ri(r, 1, Math.floor((W - 1) / 2)); }
      var pts = T ? [[0, 0], [W, 0], [W, H - ch], [W - cw, H - ch], [W - cw, H], [cw, H], [cw, H - ch], [0, H - ch]] : Lpts(W, H, cw, ch, k);
      var s = Math.min(320 / W, 220 / H), i;
      if (P.pic !== 'grid') {   // the labels beside the cut-out have room, no side is too short for its label
        var ll = len(18, u).length;
        if (ch * s / 2 < 37 && Math.abs(cw * s / 2 - 8 - ll * 5.6) < 11 * ll) return null;
        if (cw * s < 60 || ch * s < 34 || (W - cw) * s < 52 || (H - ch) * s < 36) return null;
        if (T && (W - 2 * cw) * s < 60) return null;
      }
      var ed = pts.map(function (p, j) { var q = pts[(j + 1) % pts.length]; return Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]); });
      var per = ed.reduce(function (x, y) { return x + y; }, 0), area = areaOf(pts), c = { ans: [], mistake: '' }, U = len(2, u).slice(2);
      var lab = {}, red = {}, o = { fill: /^(A|AB|cut|mA|AP|calcA)$/.test(P.ask) ? ms.SKY : ms.CREAM };
      ed.forEach(function (n, j) { lab[j] = len(n, u); });
      var nt = T ? [2, 3] : NOTCH[k], hz = function (j) { return pts[j][1] === pts[(j + 1) % pts.length][1]; };
      var sum = ed.join(' + '), v = { u: u };
      var q = P.q ? ms.say(P.q, v) : '';
      var around = [st('Start at 1 corner. Go all the way around.', ed.length + ' sides', 'Check off each side as you add it.'), st('Add all the sides.', sum + ' = ' + per, 'The perimeter is ' + per + ' ' + U + '.')];
      if (P.pic === 'grid') { o.grid = 1; lab = null; if (o.fill === ms.SKY) { o.fill = ms.BLUE; o.cells = cellsOf(pts); } }
      // which side is hidden: a = the sum or the difference of 2 opposite sides
      function hide(j, name) {
        var h = hz(j), same = ed.map(function (n, m) { return m; }).filter(function (m) { return hz(m) === h && m !== j; });
        var L = Math.max.apply(0, same.map(function (m) { return ed[m]; }).concat(ed[j])), rest = same.filter(function (m) { return !(ed[m] === L && L !== ed[j]); });
        lab[j] = name; red[j] = 1;
        if (ed[j] === L) return { v: ed[j], calc: same.map(function (m) { return ed[m]; }).join(' + ') };
        var others = same.map(function (m) { return ed[m]; }).filter(function (x) { return x !== L; });
        return { v: ed[j], calc: [L].concat(others).join(' ' + MINUS + ' ') };
      }
      if (P.ask === 'P') {
        c.prompt = q || 'Find the perimeter.';
        c.frame = F === 'sides' ? 'The shape has [] sides.\nPerimeter = [] ' + U : F === 'the' ? 'The perimeter is [] ' + U + '.' : F === 'one' ? '[] ' + U : 'Perimeter = [] ' + U;
        c.ans = F === 'sides' ? [ed.length, per] : [per]; c.steps = around;
        if (F === 'given') { c.frame = sum + ' = [] ' + U; }
        c.mistake = (per - ed[1]) + ' ' + U + ' = missed 1 side.';
        if (F === 'abc') { c.frame = ''; c.ans = []; c.choices = ms.choices(r, per + ' ' + U, [[(per - ed[1]) + ' ' + U, 'missed a side'], [(per - ed[2]) + ' ' + U, 'missed a side'], [(per + 1) + ' ' + U, 'added wrongly']]); c.steps = [around[0], st('Add all the sides.', sum + ' = ' + per + ' ' + U, 'The perimeter is ' + per + ' ' + U + '.')]; }
        if (F === 'tf') {
          var good = r() < 0.4, sh = ed.slice(); if (!good) sh.splice(ri(r, 1, ed.length - 2), 1);
          var tot = sh.reduce(function (x, y) { return x + y; }, 0);
          c.prompt = 'Tiny adds ' + sh.join(' + ') + ' = ' + tot + '. Tiny says: “The perimeter is ' + tot + ' ' + U + '.” Circle True or False.';
          c.choices = { items: ['True', 'False'], right: good ? 0 : 1, why: good ? ['', 'Tiny added all ' + ed.length + ' sides'] : ['Tiny missed a side', ''], style: 'circle', boxes: true };
          c.frame = 'Perimeter = [] ' + U; c.ans = [per]; c.leak = 'joined';
        }
      } else if (P.ask === 'm') {   // one missing side
        var j = P.long ? ed.indexOf(Math.max(W, H)) : pick(r, nt), nm = P.nm || '?', m = hide(j, nm);
        if (ed.filter(function (x, z) { return z !== j; }).indexOf(m.v) >= 0) return null;   // the answer would stand on another side
        c.prompt = q || 'Find the missing side.'; c.frame = (F === 'calc' ? m.calc + ' = [] ' : F === 'nm' ? nm + ' = [] ' : '[] ') + U; c.ans = [m.v];
        if (F === 'abc') { var pr = m.calc.split(' '), alt = pr[1] === '+' ? MINUS : '+'; if (pr.length !== 3) return null; c.frame = ''; c.ans = []; var x1 = +pr[0], x2 = +pr[2]; if (alt === MINUS && x1 <= x2) { var z0 = x1; x1 = x2; x2 = z0; } if (x1 === x2) return null; c.choices = ms.choices(r, m.calc + ' = ' + m.v, [[x1 + ' ' + alt + ' ' + x2 + ' = ' + (alt === '+' ? x1 + x2 : x1 - x2), 'used the wrong operation'], [pr[0] + ' × ' + pr[2] + ' = ' + pr[0] * pr[2], 'multiplied']], 3); }
        c.steps = [st('Find the sides that go the same way.', hz(j) ? 'across' : 'up and down', 'Long side = the short sides together.'), st(/\+/.test(m.calc) ? 'Whole: add the parts.' : 'Part: subtract from the whole.', m.calc + ' = ' + m.v, 'The missing side is ' + len(m.v, u) + '.')];
        c.mistake = 'Used a side that goes the other way.';
      } else if (P.ask === 'mP' || P.ask === 'mA' || P.ask === 'ab' || P.ask === 'abP') {
        var two = P.ask[0] === 'a', n1 = two ? 'a' : (P.nm || '?'), j1 = nt[0], j2 = nt[1], m1 = hide(two ? j1 : pick(r, nt), n1), m2 = two ? hide(j2, 'b') : null;
        c.prompt = q || ((two ? 'Find a and b.' : 'Find the missing side.') + (P.ask === 'ab' ? '' : ' Then find the ' + (P.ask === 'mA' ? 'area.' : 'perimeter.')));
        c.steps = [st('Find ' + (two ? 'side a.' : 'the missing side.'), m1.calc + ' = ' + m1.v, 'Long side = the short sides together.')];
        if (two) c.steps.push(st('Find side b.', m2.calc + ' = ' + m2.v, 'Use the sides that go the same way.'));
        c.ans = two ? [m1.v, m2.v] : [m1.v];
        c.frame = two ? 'a = [] ' + U + '\nb = [] ' + U : (P.nm ? n1 : 'Missing side') + ' = [] ' + U;
        if (F === 'ponly') { c.ans = []; c.frame = ''; }
        if (P.ask === 'mP' || P.ask === 'abP') { c.frame += (c.frame ? '\n' : '') + 'Perimeter = [] ' + U; c.ans.push(per); c.steps.push(around[1]); }
        if (P.ask === 'mA') { c.frame += '\nArea = [] ' + a; c.ans.push(area); c.steps.push(st('Split it into 2 rectangles.', 'A and B', 'Find each area.'), st('Whole rectangle take away the cut-out.', W + ' × ' + H + ' ' + MINUS + ' ' + cw + ' × ' + ch + ' = ' + area, 'Or add A and B.')); }
        c.mistake = 'Left out the missing side.';
      } else if (P.ask === 'A' || P.ask === 'AB' || P.ask === 'AP') {
        // A: the full-height part, B: the low part beside the cut-out (corner 0)
        var pa = [W - cw, H], pb = [cw, H - ch], A = pa[0] * pa[1], B = pb[0] * pb[1];
        if (A + B !== area) throw new Error('ms_shape: parts');
        c.prompt = q || (P.ask === 'AP' ? 'Find the area and the perimeter.' : 'Find the area.');
        c.steps = [st('Split the shape into 2 rectangles, A and B.', 'A and B', 'The cut makes 2 rectangles.'), st('Find each area.', pa[0] + ' × ' + pa[1] + ' = ' + A + ' and ' + pb[0] + ' × ' + pb[1] + ' = ' + B, 'Multiply the sides of each part.'), st('Add the 2 areas.', A + ' + ' + B + ' = ' + area, 'The area is ' + area + ' ' + a + '.')];
        if (P.ask === 'AB') { o.split = [W - cw, ch, W - cw, H]; o.names = [['A', (W - cw) / 2, H * 0.62], ['B', W - cw / 2, ch + (H - ch) / 2]]; c.frame = F === 'sum' ? 'A = []\nB = []\nA + B = [] ' + a : 'A = [] ' + a + '\nB = [] ' + a + '\nTotal = [] ' + a; c.ans = [A, B, area]; }
        else if (P.ask === 'AP') { c.frame = 'Area = [] ' + a + '\nPerimeter = [] ' + U; c.ans = [area, per]; if (area === per) return null; c.steps.push(around[1]); }
        else { c.frame = F === 'eq' ? 'Area = [] ' + a : '[] ' + a; c.ans = [area]; if (P.pic === 'grid') c.steps = [st('Split the shape into 2 rectangles.', pa[0] * pa[1] + ' and ' + B, 'Count the rows in each part.'), st('Add the 2 parts.', A + ' + ' + B + ' = ' + area, 'The area is ' + area + ' ' + a + '.')]; }
        c.mistake = W * H + ' = forgot the cut-out corner.';
      } else if (P.ask === 'cut') {
        o.cut = cutPts(W, H, cw, ch, k);
        c.prompt = q || 'Find the area. Whole rectangle ' + MINUS + ' cut-out.';
        c.frame = F === 'one' ? '[] ' + a : 'Whole = [] ' + a + '\nCut-out = [] ' + a + '\nArea = [] ' + a; c.ans = F === 'one' ? [area] : [W * H, cw * ch, area];
        c.steps = [st('Find the whole rectangle.', W + ' × ' + H + ' = ' + W * H, 'Fill in the corner.'), st('Find the cut-out.', cw + ' × ' + ch + ' = ' + cw * ch, 'It is the missing corner.'), st('Subtract.', W * H + ' ' + MINUS + ' ' + cw * ch + ' = ' + area, 'The area is ' + area + ' ' + a + '.')];
        c.mistake = W * H + ' = forgot to take away the cut-out.';
      } else if (P.ask === 'calcA' || P.ask === 'calcP') {
        if (P.ask === 'calcA') { c.choices = ms.choices(r, (W - cw) + ' × ' + H + ' + ' + cw + ' × ' + (H - ch), [[(W - cw) + ' × ' + H + ' + ' + W + ' × ' + (H - ch), 'counts the corner part 2 times'], [W + ' × ' + H, 'forgets the cut-out']], 3); c.prompt = q || 'Which calculation finds the area of this shape? Circle it.'; }
        else { if (W * H === per) return null; c.choices = ms.choices(r, sum, [[W + ' + ' + H, 'adds only 2 sides'], [ed.filter(function (x, z) { return z !== 1 && z !== 2; }).join(' + '), 'misses 2 sides'], [W + ' × ' + H, 'multiplies']]); c.prompt = q || 'Which sum gives the perimeter? Circle it.'; }
        c.steps = [st(P.ask === 'calcA' ? 'Split the shape into 2 rectangles.' : 'Count the sides.', P.ask === 'calcA' ? 'A and B' : ed.length + ' sides', 'Use every part once.'), st('Write the calculation.', c.choices.items[c.choices.right], P.ask === 'calcA' ? 'That is ' + area + '.' : 'That is ' + per + '.')];
        c.mistake = 'Left out a part or counted a part 2 times.';
      } else throw new Error('ms_shape: ask ' + P.ask);
      if (lab) o.labels = lab; o.red = red;
      c.picture = draw(pts, o).svg;
      if (c.ans.length > 1) c.leak = 'joined';
      return c;
    }
  });
  function inside(pts, x, y) {
    var hit = false;
    for (var i = 0, j = pts.length - 1; i < pts.length; j = i++) { var a = pts[i], b = pts[j]; if ((a[1] > y) !== (b[1] > y) && x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]) hit = !hit; }
    return hit;
  }
  function cellsOf(pts) { var e = ext(pts), c = []; for (var x = 0; x < e[0]; x++) for (var y = 0; y < e[1]; y++) if (inside(pts, x + 0.5, y + 0.5) && inside(pts, x + 0.1, y + 0.15) && inside(pts, x + 0.9, y + 0.85) && inside(pts, x + 0.9, y + 0.15) && inside(pts, x + 0.1, y + 0.85)) c.push([x, y]); return c; }

  // ================================================================ 3. triangles, other polygons, regular polygons
  var REG = { 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' };
  function regPts(n, s) { var R = s / 2 / Math.sin(Math.PI / n), p = [], i; for (i = 0; i < n; i++) { var g = -Math.PI / 2 - (n % 2 ? 0 : Math.PI / n) + 2 * Math.PI * i / n; p.push([R * Math.cos(g), R * Math.sin(g)]); } var mx = Math.min.apply(0, p.map(function (q) { return q[0]; })), my = Math.min.apply(0, p.map(function (q) { return q[1]; })); return p.map(function (q) { return [q[0] - mx, q[1] - my]; }); }
  function triPts(a, b, c) { var x = (a * a + c * c - b * b) / (2 * a), y = Math.sqrt(c * c - x * x), m = Math.min(0, x); return [[x - m, 0], [a - m, y], [-m, y]]; }   // sides: 0 = b, 1 = a (the base), 2 = c
  ms.fam('ms_poly', {
    label: 'Polygons: perimeter', grades: ['G2', 'G3', 'G4'],
    tiers: [{ lo: 2, hi: 4 }, { lo: 5, hi: 8 }, { lo: 9, hi: 12 }, { lo: 13, hi: 20 }],
    make: function (r, t, P) {
      var u = P.u || 'cm', U = len(2, u).slice(2), c = { ans: [] }, F = P.fr || 'eq', q, pts, ed, lab = {}, big = ri(r, t.lo, t.hi);
      var end = function (p) { return F === 'the' ? 'The perimeter is [] ' + U + '.' : 'Perimeter = [] ' + U; };
      if (P.kind === 'reg') {
        var n = P.n || pick(r, [3, 5, 6, 8]), p = n * big, nm = (n === 4 ? '' : 'regular ') + REG[n];
        q = P.q ? ms.say(P.q, { s: big, P: p }) : 'Find the perimeter of the ' + nm + '.';
        c.prompt = q; pts = regPts(n, big); lab[n === 4 ? 2 : Math.floor(n / 2)] = len(big, u);
        if (!P.nopic) c.picture = draw(pts, { labels: lab, fill: ms.SKY, h: 150, w: 200 }).svg;
        var add = Array(n).fill(big).join(' + ');
        c.frame = F === 'given' ? add + ' = [] ' + U : F === 'x' ? n + ' × ' + big + ' = [] ' + U : F === 'sidesx' ? 'The ' + REG[n] + ' has [] sides.\n[] × ' + big + ' = [] ' + U : F === 'both' ? add + ' = [] ' + U + '\n' + n + ' × ' + big + ' = [] ' + U : end(p);
        c.ans = F === 'sidesx' ? [n, n, p] : F === 'both' ? [p, p] : [p];
        c.steps = [st('Count the equal sides.', n + ' sides', 'A ' + nm + ' has ' + n + ' equal sides.'), st('Multiply the side by ' + n + '.', n + ' × ' + big + ' = ' + p, 'The perimeter is ' + len(p, u) + '.')];
        c.mistake = (n + big) + ' = added the number of sides, not multiplied.';
        if (F === 'abc') { c.frame = ''; c.ans = []; c.choices = ms.choices(r, p + ' ' + U, [[(n + big) + ' ' + U, 'added'], [(p - big) + ' ' + U, 'missed 1 side'], [(p + big) + ' ' + U, 'counted 1 side too many']]); c.steps[1].change += ' ' + U; }
        if (P.ask === 'side') { c.prompt = P.q ? q : 'A ' + nm + ' has a perimeter of ' + p + ' ' + U + '. How long is 1 side?'; c.picture = ''; c.frame = '1 side = [] ' + U; c.ans = [big]; c.steps = [c.steps[0], st('Divide the perimeter by ' + n + '.', p + ' ÷ ' + n + ' = ' + big, 'Check: ' + n + ' × ' + big + ' = ' + p + '.')]; c.mistake = (p - n) + ' = subtracted, not divided.'; }
      } else {
        if (P.n === 5 || P.kind === 'pent') {   // a house shape: 2 equal walls, a floor, 2 roof sides
          var w = big, h1 = ri(r, Math.max(1, Math.ceil(w / 3)), w), f = ri(r, Math.ceil(w * 0.6), Math.max(Math.ceil(w * 0.6), Math.floor(w * 0.9)));
          if (2 * f <= w) return null; var hy = Math.sqrt(f * f - w * w / 4);
          pts = [[w / 2, 0], [w, hy], [w, hy + h1], [0, hy + h1], [0, hy]]; ed = [f, h1, w, h1, f];
        } else if (P.kind === 'quad') {   // 2 equal sloping sides
          var tb = ri(r, Math.max(1, Math.ceil(big / 2)), big - 1), lg = ri(r, Math.max(1, Math.ceil(big / 3)), big), dx = (big - tb) / 2, hh = Math.sqrt(lg * lg - dx * dx);
          if (!(hh > big * 0.3)) return null;
          pts = [[dx, 0], [dx + tb, 0], [big, hh], [0, hh]]; ed = [tb, lg, big, lg];
        } else {
          var b2 = ri(r, Math.max(2, Math.ceil(big * 0.55)), big), c2 = ri(r, Math.max(2, Math.ceil(big * 0.55)), big);
          if (b2 + c2 <= big * 1.12) return null; pts = triPts(big, b2, c2); ed = [b2, big, c2];
        }
        var s = Math.min(230 / ext(pts)[0], 150 / ext(pts)[1]); if (Math.min.apply(0, ed) * s < 40) return null;
        ed.forEach(function (x, i) { lab[i] = len(x, u); });
        var tot = ed.reduce(function (x, y) { return x + y; }, 0), sum = ed.join(' + ');
        c.prompt = P.q ? ms.say(P.q, { P: tot, a: ed[0], b: ed[1], c: ed[2] }) : 'Find the perimeter.';
        if (P.ask === 'miss') {
          var j = ri(r, 0, ed.length - 1), rest = ed.filter(function (x, i) { return i !== j; }), rs = tot - ed[j];
          if (rest.indexOf(ed[j]) >= 0) return null;
          lab[j] = '?'; c.prompt = 'The perimeter is ' + tot + ' ' + U + '. Find the missing side.'; c.frame = 'Missing side = [] ' + U; c.ans = [ed[j]];
          c.steps = [st('Add the sides you know.', rest.join(' + ') + ' = ' + rs, 'Leave the missing side.'), st('Take them from the perimeter.', tot + ' ' + MINUS + ' ' + rs + ' = ' + ed[j], 'The missing side is ' + len(ed[j], u) + '.')];
          c.mistake = rs + ' = stopped after adding.';
          var red = {}; red[j] = 1; c.picture = draw(pts, { labels: lab, red: red, fill: ms.SKY, w: 230, h: 150 }).svg; return c;
        }
        c.frame = F === 'given' ? sum + ' = [] ' + U : F === 'one' ? '[] ' + U : end(tot); c.ans = [tot];
        c.steps = [st('Read every side.', ed.length + ' sides', 'Go around the shape once.'), st('Add all the sides.', sum + ' = ' + tot, 'The perimeter is ' + len(tot, u) + '.')];
        c.mistake = (tot - ed[ed.length - 1]) + ' = missed 1 side.';
        if (!P.nopic) c.picture = draw(pts, { labels: lab, fill: ms.SKY, w: 230, h: 150 }).svg;
      }
      if (c.ans.length > 1) c.leak = 'joined';
      return c;
    }
  });

  // ================================================================ 4. squares on a grid
  // a shape of whole squares: columns of heights h, standing on one line (then maybe turned upside down)
  function hist(r, area, maxH) {
    for (var g = 0; g < 200; g++) {
      var n = ri(r, 2, Math.min(7, area - 1)), h = [], left = area, i;
      for (i = 0; i < n; i++) { var x = i === n - 1 ? left : ri(r, 1, Math.min(maxH, left - (n - 1 - i))); h.push(x); left -= x; }
      if (h[n - 1] < 1 || h[n - 1] > maxH || h.every(function (y) { return y === h[0]; })) continue;
      return h;
    }
    return null;
  }
  function histPts(h, up) {
    var H = Math.max.apply(0, h), p = [], x = 0, y = function (k) { return H - k; };
    p.push([0, y(h[0])]);
    h.forEach(function (k, i) { x = i + 1; p.push([x, y(k)]); if (i < h.length - 1 && h[i + 1] !== k) p.push([x, y(h[i + 1])]); });
    p.push([h.length, H], [0, H]);
    p = p.filter(function (q, i) { var a = p[(i + p.length - 1) % p.length], b = p[(i + 1) % p.length]; return !((a[0] === q[0] && q[0] === b[0]) || (a[1] === q[1] && q[1] === b[1])); });
    return up ? p : p.map(function (q) { return [q[0], H - q[1]]; }).reverse();
  }
  function shapeOf(r, area, kind) {
    if (kind === 'rect') { var f = []; for (var w = 1; w <= 5; w++) if (area % w === 0 && area / w >= w && area / w <= 10) f.push(w); if (!f.length) return null; var W = pick(r, f.length > 1 ? f.filter(function (x) { return x > 1; }) : f); return rectPts(area / W, W); }
    var h = hist(r, area, 4); return h && histPts(h, r() < 0.6);
  }
  ms.fam('ms_count', {
    label: 'Area on a grid', grades: ['G2', 'G3', 'G4', 'G5'],
    // a triangle that cuts its squares in half has few sizes: 2, 8, 18, 32 (half a square) and 4, 9, 16, 25, 36
    tiers: function (P) { return P.kind === 'tri' ? [{ lo: 2, hi: 4 }, { lo: 5, hi: 18 }, { lo: 19, hi: 36 }] : [{ lo: 4, hi: 6 }, { lo: 7, hi: 10 }, { lo: 11, hi: 16 }, { lo: 17, hi: 24 }]; },
    make: function (r, t, P) {
      var A = ri(r, t.lo, t.hi), kind = P.kind || 'any', au = sqU(P.u || 'cm', P.au || 'squares'), c = { ans: [] }, F = P.fr || 'the', u = P.u || 'cm';
      var fin = function (n) { return F === 'eq' ? 'Area = [] ' + au : F === 'one' ? '[] ' + au : 'The area is [] ' + au + '.'; };
      var pic = function (p, nm) { return draw(p, { grid: 1, cells: cellsOf(p), fill: ms.BLUE, name: nm }); };
      if (P.ask === 'half') {   // whole squares and half squares: a slope of n half squares on a block a squares wide
        var n = ri(r, 1, 5), a = ri(r, P.kind === 'tri' ? 0 : 1, 5), fl = a * n + n * (n - 1) / 2; var iso = P.kind === 'tri' && r() < 0.5, m = 0; if (P.kind === 'tri') { a = 0; m = ri(r, 1, iso ? 6 : 4); n = iso ? 2 * m : 2 * m; fl = iso ? m * m - m : n * (n - 1) / 2; }
        var tz = P.kind !== 'tri' && r() < 0.6, k = ri(r, 1, 3); if (tz) { a = ri(r, 1, 6); n = 2 * k; fl = a * k + k * (k - 1); }
        A = fl + n / 2; if (A < t.lo || A > t.hi || fl < 1) return null; if (n % 2 && !P.odd) return null;
        var p = [[0, 0], [a, 0], [a + n, n], [0, n]]; if (!a) p = [[0, 0], [n, n], [0, n]]; if (iso) p = [[m, 0], [2 * m, m], [0, m]];
        if (tz) p = [[k, 0], [k + a, 0], [a + 2 * k, k], [0, k]];
        else if (r() < 0.5) p = p.map(function (q) { return [a + n - q[0], q[1]]; }).reverse();
        c.prompt = P.q || 'Count the squares and the half squares. Find the area.';
        c.frame = '[] whole squares and [] half squares\n' + fin(A); if (F === 'only') c.frame = '[] ' + au;
        c.ans = F === 'only' ? [A] : [fl, n, A]; c.leak = 'joined'; if (n === 1) c.frame = c.frame.replace('half squares', 'half square');
        c.picture = pic(p).svg;
        c.steps = [st('Count the whole squares.', fl, 'Mark each one as you count.'), st('Count the half squares.', n + ' halves = ' + n / 2 + ' whole', '2 half squares make 1 whole square.'), st('Add.', fl + ' + ' + n / 2 + ' = ' + A, 'The area is ' + A + ' ' + au + '.')];
        c.mistake = (fl + n) + ' = counted each half square as 1 whole square.';
        return c;
      }
      if (P.ask === 'per') {   // the distance around, on a grid of 1 cm squares
        var s = shapeOf(r, A, kind); if (!s) return null; var pe = perOf(s);
        c.prompt = P.q || 'Each square is 1 cm. Find the perimeter of the shape.'; if (pe === A) return null;
        c.frame = P.fr === 'the' ? 'The perimeter is [] cm.' : 'Perimeter = [] cm'; c.ans = [pe]; c.picture = draw(s, { grid: 1, cells: [], fill: ms.CREAM }).svg;
        if (P.fr === 'sides') { c.frame = 'The shape has [] sides.\nPerimeter = [] cm'; c.ans = [s.length, pe]; c.leak = 'joined'; }
        var es = s.map(function (q, i) { var z = s[(i + 1) % s.length]; return Math.abs(q[0] - z[0]) + Math.abs(q[1] - z[1]); });
        c.steps = [st('Start at 1 corner. Count each side.', es.length + ' sides', 'Count the edges, not the squares inside.'), st('Add all the sides.', es.join(' + ') + ' = ' + pe, 'The perimeter is ' + pe + ' cm.')];
        c.mistake = A + ' cm = counted the squares inside.';
        if (P.fr === 'abc') { c.frame = ''; c.ans = []; c.choices = ms.choices(r, pe + ' cm', [[A + ' cm', 'counted the squares inside'], [(pe - 2) + ' cm', 'missed 2 edges'], [(pe + 2) + ' cm', 'counted 2 edges twice']], 3); c.steps[1].change += ' cm'; }
        if (P.fr === 'yn') { var ok = r() < 0.4, X = ok ? pe : A; c.prompt = ms.say(P.q || 'Tiny says the perimeter is {X} cm. Is Tiny right?', { X: X }); c.choices = { items: ['Yes', 'No'], right: ok ? 0 : 1, why: ok ? ['', 'the way around is ' + pe + ' cm'] : ['counted the squares inside', ''], style: 'circle', boxes: true }; c.leak = 'joined'; }
        return c;
      }
      if (P.ask === 'cmp') {   // A and B: circle the greater (smaller), or find each area and write the sign
        var B = A + pick(r, P.eq && r() < 0.3 ? [0] : [-2, -1, 1, 2]); if (B < 3) return null;
        var pa = shapeOf(r, A, r() < 0.4 ? 'rect' : 'any'), pb = shapeOf(r, B, r() < 0.4 ? 'rect' : 'any'); if (!pa || !pb) return null;
        c.picture = pair(pic(pa, 'A'), pic(pb, 'B'));
        c.steps = [st('Count the squares in A.', 'A = ' + A, 'Mark each square.'), st('Count the squares in B.', 'B = ' + B, 'Mark each square.')];
        if (P.fr === 'sign') {
          var sg = A > B ? '>' : A < B ? '<' : '='; c.prompt = P.q || 'Find each area. Then write <, > or =.';
          c.frame = 'A: [] ' + au + '\nB: [] ' + au + '\nA [] B'; c.ans = [A, B, sg]; c.steps.push(st('Compare the areas.', A + ' ' + sg + ' ' + B, sg === '=' ? 'The areas are equal.' : 'The open side is at the greater area.')); c.leak = 'joined'; c.mistake = 'Compared how long the shapes look, not the squares.';
        } else {
          var small = P.fr === 'small', w = (A > B) !== small ? 'A' : 'B'; if (A === B) return null;
          c.prompt = P.q || 'Circle the shape with the ' + (small ? 'smaller' : 'greater') + ' area.';
          c.choices = { items: ['A', 'B'], right: w === 'A' ? 0 : 1, why: w === 'A' ? ['', 'it has ' + B + ' squares, not ' + A] : ['it has ' + A + ' squares, not ' + B, ''], style: 'circle' };
          c.steps.push(st('Circle the ' + (small ? 'smaller' : 'greater') + ' area.', w, small ? 'Fewer squares, a smaller area.' : 'More squares, a greater area.'));
        }
        return c;
      }
      if (P.ask === 'more') {   // shade more squares to make the area
        var have = ri(r, Math.max(2, Math.floor(A / 3)), A - 2), m = A - have, sh = shapeOf(r, have, 'any') || shapeOf(r, have, 'rect'); if (!sh || m === have) return null;
        c.prompt = ms.say(P.q || 'Shade more squares. Make the area {A} square units.', { A: A }); c.frame = 'Shade [] more squares.'; c.ans = [m];
        c.picture = pic(sh).svg; c.steps = [st('Count the shaded squares.', have, 'Mark each one.'), st('Count on to ' + A + '.', have + ' + ' + m + ' = ' + A + ': shade ' + m, 'Join the new squares side to side.')]; c.mistake = A + ' = shaded ' + A + ' more squares.';
        return c;
      }
      if (P.ask === 'which') {   // which shape has this area? 3 shapes with letters, 2 on the grid at most here
        var arr = ms.shuffle(r, [A, A + 1, A - 1]), svgs = arr.map(function (x) { return shapeOf(r, x, 'any'); }); if (svgs.some(function (x) { return !x; })) return null;
        var ds = svgs.map(function (x, i) { return draw(x, { grid: 1, cells: cellsOf(x), fill: ms.BLUE, name: 'ABC'[i], scale: 22 }); }), X0 = 0, H = Math.max.apply(0, ds.map(function (d) { return d.h; })), b = '';
        ds.forEach(function (d, i) { b += '<g transform="translate(' + ms.r1(X0) + ' 0)">' + ms.part('ABC'[i], d.body) + '</g>' + ms.txt(X0 + d.w / 2, H + 26, 'ABC'[i], 22, ' font-weight="700"'); X0 += d.w + 24; });
        c.picture = ms.svg(X0 - 20, H + 34, b, 'shapes A, B and C'); var ix = arr.indexOf(A);
        c.prompt = ms.say(P.q || 'Which shape has an area of {A} ' + au + '? Circle.', { A: A });
        c.choices = { items: ['A', 'B', 'C'], right: ix, why: arr.map(function (x) { return x === A ? '' : 'it has ' + x + ' squares'; }), style: 'circle' };
        c.steps = [st('Count the squares in each shape.', arr.join(', '), 'Mark each square.'), st('Find ' + A + '.', 'ABC'[ix], 'This shape has ' + A + ' squares.')]; return c;
      }
      if (P.ask === 'two') { var q1 = shapeOf(r, A, 'any'), B2 = pick(r, [A, A + 1, A - 1]), q2 = shapeOf(r, B2, 'any'); if (!q1 || !q2) return null; c.prompt = P.q || 'Look at the 2 shapes. Find each area.'; c.frame = 'A = [] ' + au + '\nB = [] ' + au; c.ans = [A, B2]; c.leak = 'joined'; c.picture = pair(pic(q1, 'A'), pic(q2, 'B')); c.steps = [st('Count the squares in A.', A, 'Mark each square.'), st('Count the squares in B.', B2, 'Mark each square.')]; c.mistake = 'Missed a square or counted one 2 times.'; return c; }
      var z = shapeOf(r, A, kind); if (!z) return null;
      c.prompt = P.q || 'Find the area of the shape.'; c.frame = fin(A); c.ans = [A]; c.picture = pic(z).svg;
      c.steps = [st('Mark each square as you count.', 'Count by rows.', 'Count every square 1 time.'), st('Write the area.', A + ' ' + au, 'The area is ' + A + ' ' + au + '.')];
      if (F === 'cover') { c.frame = 'The shape covers [] squares.\nThe area is [] ' + au + '.'; c.ans = [A, A]; }
      if (A === 1) return null; c.mistake = perOf(z) === A ? (A - 1) + ' = missed a square.' : perOf(z) + ' = counted the edges, not the squares.';
      return c;
    }
  });

  // ================================================================ 5. cubes
  var FACE = { blue: ['#8fc0ee', '#c9e1f8', '#5f97cb'], gold: ['#f5c55b', '#fbe3a4', '#d59a26'], grey: ['#d9dce3', '#eef0f4', '#b3b8c4'] };
  // stacks: h[z][x] cubes high (z = 0 is the front row); drawn from the back to the front
  function cubes(h, col, s, x0) {
    var D = h.length, W = h[0].length, H = Math.max.apply(0, [].concat.apply([], h)), d = s * 0.42, f = FACE[col || 'blue'], b = '';
    for (var z = D - 1; z >= 0; z--) for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
      if (h[z][x] <= y) continue;
      var X = (x0 || 0) + 2 + x * s + z * d, Y = 2 + (H - y - 1) * s + (D - z) * d, e = 'stroke="#333" stroke-width="1.2" stroke-linejoin="round"';
      b += '<g data-cube="' + x + ',' + y + ',' + z + '">' + ms.rect(X, Y, s, s, f[0], e) + ms.poly([[X, Y], [X + d, Y - d], [X + s + d, Y - d], [X + s, Y]], f[1], e) + ms.poly([[X + s, Y], [X + s + d, Y - d], [X + s + d, Y + s - d], [X + s, Y + s]], f[2], e) + '</g>';
    }
    return { body: b, w: W * s + D * d + 4, h: H * s + D * d + 4 };
  }
  function block(l, w, h) { return Array(w).fill(0).map(function () { return Array(l).fill(h); }); }
  ms.fam('ms_cubes', {
    label: 'Volume: count the cubes', grades: ['G4', 'G5'],
    tiers: function (P) { return P.kind === 'layers' ? [{ lo: 8, hi: 12 }, { lo: 13, hi: 20 }, { lo: 21, hi: 32 }, { lo: 33, hi: 80 }] : [{ lo: 3, hi: 5 }, { lo: 6, hi: 10 }, { lo: 11, hi: 16 }, { lo: 17, hi: 27 }]; },
    make: function (r, t, P) {
      var cu = cuU(P.u || 'cm', P.cu), c = { ans: [] }, F = P.fr || 'one', l, w, h, V;
      if (P.kind === 'cmp') {
        var one = function () { var a = ri(r, 1, 4), b = ri(r, 1, 3), d = ri(r, 1, 4); return [a, b, d, a * b * d]; }, A = one(), B = one();
        if (Math.max(A[3], B[3]) < t.lo || Math.max(A[3], B[3]) > t.hi || A[3] === B[3] || Math.abs(A[3] - B[3]) > 5) return null;
        var da = cubes(block(A[0], A[1], A[2]), 'blue', 30), db = cubes(block(B[0], B[1], B[2]), 'blue', 30);
        c.picture = pair(da, db); c.prompt = P.q || 'Circle the shape with the greater volume.'; var wn = A[3] > B[3] ? 0 : 1;
        c.choices = { items: ['A', 'B'], right: wn, why: wn ? ['it has only ' + A[3] + ' cubes', ''] : ['', 'it has only ' + B[3] + ' cubes'], style: 'circle', boxes: true };
        c.frame = 'A = [] ' + cu + '\nB = [] ' + cu; c.ans = [A[3], B[3]]; c.leak = 'joined';
        c.steps = [st('Count the cubes in A.', A[3], 'Count 1 layer, then the layers.'), st('Compare with B.', A[3] + ' and ' + B[3], (wn ? 'B' : 'A') + ' has more cubes, so it has the greater volume.')]; return c;
      }
      if (P.kind === 'steps') {   // each layer smaller than the one below; some cubes are hidden
        l = ri(r, 2, 4); w = ri(r, 1, 3); h = ri(r, 2, 3); var L = [l], i;
        for (i = 1; i < h; i++) { var nx = L[i - 1] - ri(r, 1, 2); if (nx < 1) return null; L.push(nx); }
        V = L.reduce(function (x, y) { return x + y * w; }, 0); if (V < t.lo || V > t.hi) return null;
        var m = Array(w).fill(0).map(function () { return Array(l).fill(0).map(function (_, x) { return L.filter(function (k) { return x < k; }).length; }); });
        c.picture = (function (d) { return ms.svg(d.w, d.h, d.body, 'a solid made of cubes'); })(cubes(m, 'blue', 40));
        var per = L.map(function (k) { return k * w; });
        c.prompt = P.q || (w > 1 ? 'Each cube is 1 cm³. Some cubes are hidden. Find the volume.' : 'Each cube is 1 cm³. Find the volume.'); if (w === 1 && /hidden/.test(c.prompt)) return null;
        c.frame = F === 'sum' ? per.map(function () { return '[]'; }).join(' + ') + ' = [] ' + cu : '[] ' + cu; c.ans = F === 'sum' ? per.concat(V) : [V]; if (c.ans.length > 1) c.leak = 'joined';
        c.steps = [st('Start with the bottom layer.', l + ' × ' + w + ' = ' + per[0], 'Count the cubes you cannot see too.'), st('Count each layer above it.', per.slice(1).join(' and '), 'Each layer is smaller.'), st('Add the layers.', per.join(' + ') + ' = ' + V, 'The volume is ' + V + ' ' + cu + '.')];
        c.mistake = 'Counted only the cubes you can see.'; return c;
      }
      l = ri(r, 2, 6); w = ri(r, 1, 4); h = ri(r, 1, 4); V = l * w * h; if (V < t.lo || V > t.hi || (P.kind === 'layers' && (h < 2 || w < 2))) return null;
      c.picture = (function (d) { return ms.svg(d.w, d.h, d.body, 'a solid made of cubes'); })(cubes(block(l, w, h), 'blue', V > 30 ? 34 : 40));
      if (P.nopic) c.picture = '';
      c.prompt = P.q ? ms.say(P.q, { b: l * w, h: h }) : 'Each cube is 1 cm³. Find the volume.';
      c.frame = F === 'x' ? '[] × [] = [] ' + cu : F === 'xx' ? '[] × [] × [] = [] ' + cu : '[] ' + cu; c.ans = F === 'x' ? [l * w, h, V] : F === 'xx' ? [l, w, h, V] : [V]; if (c.ans.length > 1) c.leak = 'joined';
      c.steps = [st('Count the cubes in 1 layer.', l + ' × ' + w + ' = ' + l * w, 'Count the hidden cubes too.'), st('Multiply by the number of layers.', l * w + ' × ' + h + ' = ' + V, 'The volume is ' + V + ' ' + cu + '.')];
      c.mistake = 'Counted only the cubes you can see.'; return c;
    }
  });

  // ================================================================ 6. a cuboid with its 3 lengths
  function box(l, w, h, u, s, col, o) {   // one prism to scale (the depth at 0.45), labels at the front edges
    o = o || {}; var d = w * s * 0.42, f = FACE[col], x = o.x || 0, y = (o.y || 0) + d, e = 'stroke="#333" stroke-width="2" stroke-linejoin="round"';
    var X2 = x + l * s, Y2 = y + h * s;
    return ms.part(o.name || 'box', ms.rect(x, y, l * s, h * s, f[0], e) + ms.poly([[x, y], [x + d, y - d], [X2 + d, y - d], [X2, y]], f[1], e) + ms.poly([[X2, y], [X2 + d, y - d], [X2 + d, Y2 - d], [X2, Y2]], f[2], e), ' data-u="' + ms.r1(s) + '"');
  }
  ms.fam('ms_box', {
    label: 'Volume of a cuboid', grades: ['G5'],
    tiers: [{ lo: 2, hi: 4 }, { lo: 5, hi: 6 }, { lo: 7, hi: 9 }, { lo: 10, hi: 12 }],
    make: function (r, t, P) {
      var u = P.u || 'cm', cu = cuU(u, P.cu), l = ri(r, t.lo, t.hi), w = ri(r, 2, Math.min(l, 8)), h = ri(r, 2, Math.min(9, l + 2 > t.hi ? t.hi : l + 2)), V = l * w * h, c = { ans: [] }, F = P.fr || 'xx', v = { l: l, w: w, h: h, V: V };
      if (P.ask === 'h') {
        c.prompt = ms.say(P.q || 'The volume is {V} ' + cu + '. The base is {l} ' + u + ' by {w} ' + u + '. Find the height.', v);
        if (h === l || h === w) return null; c.frame = F === 'x' ? l + ' × ' + w + ' × [] = ' + V : 'Height = [] ' + u; c.ans = [h];
        c.steps = [st('Find 1 layer: length times width.', l + ' × ' + w + ' = ' + l * w, 'That is the base.'), st('Divide the volume by 1 layer.', V + ' ÷ ' + l * w + ' = ' + h, 'The height is ' + h + ' ' + u + '.')];
        c.mistake = l * w + ' = found the base, not the height.'; return c;
      }
      c.prompt = P.q ? ms.say(P.q, v) : 'Find the volume.';
      if (!P.nopic) {
        var s = Math.min(230 / (l + w * 0.42), 190 / (h + w * 0.42)), d = w * s * 0.42, x0 = 70;
        c.picture = ms.svg(x0 + l * s + d + 80, h * s + d + 36, box(l, w, h, u, s, 'blue', { x: x0, y: 4 }) + ms.txt(x0 + l * s / 2, h * s + d + 28, l + ' ' + u, 19, ' data-dim="l"') + ms.txt(x0 - 34, 4 + d + h * s / 2 + 6, h + ' ' + u, 19, ' data-dim="h"') + ms.left(x0 + l * s + d / 2 + 8, 4 + d / 2 + h * s + 10, w + ' ' + u, 19, ' data-dim="w"'), 'a cuboid');
      }
      c.frame = F === 'one' ? '[] ' + cu : '[] × [] × [] = [] ' + cu; c.ans = F === 'one' ? [V] : [l, w, h, V]; if (c.ans.length > 1) c.leak = 'joined';
      c.steps = [st('Find the length, width and height.', l + ', ' + w + ' and ' + h, 'Volume uses all 3 lengths.'), st('Multiply length and width.', l + ' × ' + w + ' = ' + l * w, 'That is 1 layer.'), st('Multiply by the height.', l * w + ' × ' + h + ' = ' + V, 'The volume is ' + V + ' ' + cu + '.')];
      c.mistake = (l + w + h) + ' = added the 3 lengths, not multiplied.'; return c;
    }
  });

  // ================================================================ 7. a solid of 2 prisms side by side
  ms.fam('ms_solid', {
    label: 'Volume of 2 prisms', grades: ['G5'],
    tiers: function (P) { return P.kind === 'cubes' ? [{ lo: 6, hi: 9 }, { lo: 10, hi: 16 }, { lo: 17, hi: 28 }, { lo: 29, hi: 44 }] : [{ lo: 10, hi: 40 }, { lo: 41, hi: 90 }, { lo: 91, hi: 180 }, { lo: 181, hi: 400 }]; },
    make: function (r, t, P) {
      var u = P.u || 'cm', cb = P.kind === 'cubes', cu = cb ? 'cubes' : cuU(u, P.cu), M = t.k > 1 ? 9 : 6; if (cb) M = 4;
      var la = ri(r, 1, M - 1), lb = ri(r, 1, M), w = ri(r, cb ? 1 : 2, cb ? 3 : Math.min(M, 5)), ha = ri(r, 2, cb ? 4 : M), hb = ri(r, 1, ha - 1), A = la * w * ha, B = lb * w * hb, V = A + B, c = {};
      if (V < t.lo || V > t.hi || A === B) return null;
      if (P.words) {
        var w2 = ri(r, 1, 4); B = lb * w2 * hb; V = A + B; if (V < t.lo || V > t.hi || A === B) return null;
        c.prompt = 'Prism A is ' + la + ' ' + u + ' by ' + w + ' ' + u + ' by ' + ha + ' ' + u + '. Prism B is ' + lb + ' ' + u + ' by ' + w2 + ' ' + u + ' by ' + hb + ' ' + u + '. Find the total volume.';
        c.steps = [st('Find the volume of A.', la + ' × ' + w + ' × ' + ha + ' = ' + A, 'Multiply the 3 lengths.'), st('Find the volume of B.', lb + ' × ' + w2 + ' × ' + hb + ' = ' + B, 'Multiply the 3 lengths.'), st('Add.', A + ' + ' + B + ' = ' + V, 'The total is ' + V + ' ' + cu + '.')];
      } else if (cb) {
        var s = 34, m1 = cubes(block(la, w, ha), 'blue', s), H = ha * s + w * s * 0.42 + 4, m2 = cubes(block(lb, w, hb), 'gold', s, la * s);
        c.picture = ms.svg(la * s + m2.w, H + 30, '<g transform="translate(0 ' + ms.r1(H - m2.h) + ')">' + ms.part('B', m2.body) + '</g>' + ms.part('A', m1.body) + ms.txt(la * s / 2, H + 22, 'A', 20, ' font-weight="700"') + ms.txt(la * s + lb * s / 2, H + 22, 'B', 20, ' font-weight="700"'), 'a solid of 2 blocks of cubes');
        c.prompt = P.q || 'Count the cubes in A. Count the cubes in B. Find the total.';
        c.steps = [st('Count the cubes in A.', la * w + ' × ' + ha + ' = ' + A, '1 layer times the layers.'), st('Count the cubes in B.', lb * w + ' × ' + hb + ' = ' + B, '1 layer times the layers.'), st('Add.', A + ' + ' + B + ' = ' + V, 'There are ' + V + ' cubes.')];
      } else {
        var z = Math.min(250 / (la + lb + w * 0.42), 180 / (ha + w * 0.42)), d = w * z * 0.42, x0 = 70, y0 = 6, by = y0 + d + ha * z;
        if (la * z < 46 || lb * z < 46 || hb * z < 30 || d < 14 || (ha - hb) * z < 26) return null;
        c.picture = ms.svg(x0 + (la + lb) * z + d + 84, by + 34, box(lb, w, hb, u, z, 'gold', { x: x0 + la * z, y: by - hb * z - d, name: 'B' }) + box(la, w, ha, u, z, 'blue', { x: x0, y: y0, name: 'A' }) +
          ms.txt(x0 + la * z / 2, by + 25, la + ' ' + u, 18, ' data-dim="la" fill="#1f5fae"') + ms.txt(x0 + la * z + lb * z / 2, by + 25, lb + ' ' + u, 18, ' data-dim="lb" fill="#8a5a00"') +
          ms.txt(x0 - 34, y0 + d + ha * z / 2 + 6, ha + ' ' + u, 18, ' data-dim="ha" fill="#1f5fae"') + ms.left(x0 + (la + lb) * z + d + 6, by - d - hb * z / 2 + 6, hb + ' ' + u, 18, ' data-dim="hb" fill="#8a5a00"') +
          ms.left(x0 + (la + lb) * z + d / 2 + 8, by - d / 2 + 16, w + ' ' + u, 18, ' data-dim="w" fill="#8a5a00"') + ms.txt(x0 + la * z / 2, by - hb * z / 2 + 7, 'A', 20, ' font-weight="700"') + ms.txt(x0 + la * z + lb * z / 2, by - hb * z / 2 + 7, 'B', 20, ' font-weight="700"'), 'a solid of 2 prisms');
        c.prompt = P.q || 'Find the volume of the solid.';
        c.steps = [st('Find the volume of A.', la + ' × ' + w + ' × ' + ha + ' = ' + A, 'Multiply the 3 lengths.'), st('Find the volume of B.', lb + ' × ' + w + ' × ' + hb + ' = ' + B, 'B is as wide as A.'), st('Add.', A + ' + ' + B + ' = ' + V, 'The total is ' + V + ' ' + cu + '.')];
      }
      c.frame = 'A = [] ' + cu + '\nB = [] ' + cu + '\nTotal = [] ' + cu; c.ans = [A, B, V]; c.leak = 'joined'; c.mistake = 'Found only 1 of the 2 prisms.'; return c;
    }
  });

  // ================================================================ 8. a rectangle split into A and B
  ms.fam('ms_split', {
    label: 'Area: split a rectangle', grades: ['G3', 'G4'],
    tiers: [{ lo: 3, hi: 5 }, { lo: 6, hi: 8 }, { lo: 9, hi: 11 }, { lo: 12, hi: 14 }],
    make: function (r, t, P) {
      var L = ri(r, t.lo, t.hi), W = ri(r, 2, Math.min(8, L)), a = L > 5 && r() < 0.6 ? 5 : ri(r, 1, L - 1), b = L - a, s = Math.min(34, 340 / L), c = {}, x0 = 34, y0 = 32, A = a * W, B = b * W;
      if (a < 1 || b < 1 || A === B && L > 3 && r() < 0.8) return null;
      var bd = '', x, y; for (x = 0; x < L; x++) for (y = 0; y < W; y++) bd += ms.rect(x0 + x * s, y0 + y * s, s, s, x < a ? ms.BLUE : ms.ORANGE, 'data-cell="' + (x < a ? 'A' : 'B') + '" stroke="#5a7a93" stroke-width="1"');
      bd += ms.rect(x0, y0, L * s, W * s, 'none') + ms.line(x0 + a * s, y0, x0 + a * s, y0 + W * s, 'stroke="' + ms.RED + '" stroke-width="3"') + ms.txt(x0 + a * s / 2, y0 - 9, a, 19) + ms.txt(x0 + a * s + b * s / 2, y0 - 9, b, 19) + ms.txt(x0 - 18, y0 + W * s / 2 + 7, W, 19);
      bd += ms.txt(x0 + a * s / 2, y0 + W * s / 2 + 8, 'A', 22, ' font-weight="700"') + ms.txt(x0 + a * s + b * s / 2, y0 + W * s / 2 + 8, 'B', 22, ' font-weight="700"');
      c.picture = ms.svg(x0 + L * s + 8, y0 + W * s + 6, bd, 'a rectangle split into 2 parts');
      c.prompt = P.q ? ms.say(P.q, { W: W, L: L, a: a, b: b }) : 'Find the area of each part. Add.';
      c.frame = 'A = []\nB = []\nA + B = [] square units'; c.ans = [A, B, A + B]; c.leak = 'joined';
      c.steps = [st('Find the area of A.', W + ' × ' + a + ' = ' + A, 'Rows times squares in each row.'), st('Find the area of B.', W + ' × ' + b + ' = ' + B, 'It has the same number of rows.'), st('Add the 2 parts.', A + ' + ' + B + ' = ' + (A + B), 'So ' + W + ' × ' + L + ' = ' + (A + B) + '.')];
      c.mistake = 'Found only 1 of the 2 parts.'; return c;
    }
  });

  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'area2', strandId: 'measurement', geo: { draw: draw } };
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
