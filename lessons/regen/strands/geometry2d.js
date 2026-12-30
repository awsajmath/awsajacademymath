/* Elementary Math: Regenerate engine, Geometry strand, part 2 of 4: flat shapes. Needs geometry.js (Regen.geoKit).
 *   geo_sides      count the sides, the vertices, the corners, both, or the right angles
 *   geo_name       name the shape (circle the name, or write it)
 *   geo_yn         "Tiny says it is a square." Yes or No, and the number of sides
 *   geo_pick       circle the shape, the angle or the lines the words ask for (one, or all of them)
 *   geo_tri        equilateral, isosceles, scalene from the side lengths
 *   geo_sym        is the dashed line a line of symmetry
 *   geo_symcount   how many lines of symmetry (the key draws them)
 *   geo_symdraw    shade squares to make it symmetrical (teacher check)
 *   geo_regular    regular or irregular
 *   geo_perim      the perimeter of a regular polygon
 *   geo_quadtf     "All squares are rectangles." True or False
 *   geo_compose    the shape 2 shapes make
 *   geo_tiles      count the squares or triangles that make a shape
 *   geo_grid       draw a square or a rectangle on squared paper (teacher check)
 * Solvers: geometry2d_test.js (they measure the drawn points).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? (require('./geometry.js'), require('../regen.js')) : null);
  if (!Regen || !Regen.geoKit) throw new Error('geometry2d.js: load geometry.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, G = Regen.geoKit, reg = G.reg, f1 = G.f1, poly = G.poly, line = G.line, txt = G.txt, RED = G.RED, BLUE = G.BLUE, INK = G.INK, C = G.BOLD, P6 = G.PASTEL, rad = G.rad, an = G.an, cap = G.cap;

  // ================================================================ the shapes (points, y down; any size)
  function regular(n, a) { var o = []; for (var i = 0; i < n; i++) { var t = rad((a == null ? 90 - 180 / n * (n % 2 ? 0 : 1) : a) + 360 / n * i); o.push([Math.cos(t), -Math.sin(t)]); } return o; }
  var SH = {
    triangle: [regular(3), [[0, 0], [1.1, 1.8], [-1.1, 1.8]]], tri2: [[[0, 0], [2.6, 0.5], [0.5, 1.5]], [[0, 0], [2.2, 1.2], [0.3, 1.9]], [[0, 0], [1.6, 0.2], [2.9, 1.5]]],
    square: [[[0, 0], [1, 0], [1, 1], [0, 1]]], rectangle: [[[0, 0], [1.8, 0], [1.8, 1], [0, 1]], [[0, 0], [1, 0], [1, 1.7], [0, 1.7]]], rect2: [[[0, 0], [3.4, 0], [3.4, 1], [0, 1]]],
    pentagon: [regular(5)], pent2: [[[0, 1], [1, 0], [2, 1], [2, 2], [0, 2]], [[0, 0], [1.4, 0], [2, 0.8], [1.3, 1.7], [0, 1.5]], [[0, 0.3], [1.2, 0], [2.4, 0.6], [2, 1.6], [0.5, 1.7]]],
    hexagon: [regular(6)], hex2: [[[0.6, 0], [2.4, 0], [3, 0.7], [2.4, 1.4], [0.6, 1.4], [0, 0.7]], [[0, 0], [1, 0], [1, 1], [2, 1], [2, 2], [0, 2]], [[0.4, 0], [1.6, 0.1], [2.3, 1], [1.8, 1.9], [0.7, 1.8], [0, 0.9]]],
    heptagon: [regular(7), [[1, 0], [2, 1], [1.4, 1], [1.4, 2.2], [0.6, 2.2], [0.6, 1], [0, 1]]], octagon: [regular(8)], oct2: [[[0, 0], [1, 0], [1, 1], [2, 1], [2, 0], [3, 0], [3, 2], [0, 2]], [[0.8, 0], [2.4, 0], [3.2, 0.6], [3.2, 1.2], [2.4, 1.8], [0.8, 1.8], [0, 1.2], [0, 0.6]]],
    star: [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(function (i) { var t = rad(90 + 36 * i), r = i % 2 ? 0.45 : 1; return [r * Math.cos(t), -r * Math.sin(t)]; })],
    cross: [[[1, 0], [2, 0], [2, 1], [3, 1], [3, 2], [2, 2], [2, 3], [1, 3], [1, 2], [0, 2], [0, 1], [1, 1]]],
    rhombus: [[[1, 0], [2, 0.75], [1, 1.5], [0, 0.75]], [[0.6, 0], [1.6, 0], [1, 0.8], [0, 0.8]]], parallelogram: [[[0.6, 0], [2.6, 0], [2, 1.2], [0, 1.2]], [[0, 0], [2, 0], [2.7, 1.1], [0.7, 1.1]]], trapezoid: [[[0.6, 0], [2, 0], [2.6, 1.4], [0, 1.4]], [[0.5, 0], [1.5, 0], [2.6, 1.2], [0, 1.2]]], kite: [[[1, 0], [1.8, 0.9], [1, 2.6], [0.2, 0.9]], [[0.9, 0], [1.8, 0.7], [0.9, 2.2], [0, 0.7]]],
    righttri: [[[0, 0], [0, 1.6], [1.3, 1.6]], [[0, 0], [0, 1.2], [2, 1.2]]], isotri: [[[0, 0], [0.7, 2], [-0.7, 2]], [[0, 0], [1.4, 1], [-1.4, 1]]], righttrap: [[[0, 0], [1.3, 0], [2.3, 1.3], [0, 1.3]]], quad2: [[[0.4, 0], [2, 0.5], [2.4, 1.6], [0, 1.2]], [[0, 0.3], [1.5, 0], [2.2, 1.8], [0, 1.4]]]
  };
  SH.rhombus[1] = [[0.6, 0], [1.6, 0], [1, 0.8], [0, 0.8]];
  var SIDES = { triangle: 3, tri2: 3, righttri: 3, isotri: 3, square: 4, rectangle: 4, rect2: 4, rhombus: 4, parallelogram: 4, trapezoid: 4, righttrap: 4, kite: 4, quad2: 4, pentagon: 5, pent2: 5, hexagon: 6, hex2: 6, heptagon: 7, octagon: 8, oct2: 8, star: 10, cross: 12 };
  var NAME = { tri2: 'triangle', righttri: 'triangle', isotri: 'triangle', rect2: 'rectangle', pent2: 'pentagon', hex2: 'hexagon', oct2: 'octagon', quad2: 'shape with 4 sides', righttrap: 'trapezoid', half: 'half circle', open: 'open shape' };
  function nameOf(k) { return NAME[k] || k; }
  function turn(P, d) { var c = Math.cos(rad(d)), s = Math.sin(rad(d)); return P.map(function (p) { return [p[0] * c - p[1] * s, p[0] * s + p[1] * c]; }); }
  function bbox(P) { var x = P.map(function (p) { return p[0]; }), y = P.map(function (p) { return p[1]; }); return [Math.min.apply(null, x), Math.min.apply(null, y), Math.max.apply(null, x), Math.max.apply(null, y)]; }
  function fit(P, w, h, m) { var b = bbox(P), k = Math.min((w - 2 * m) / (b[2] - b[0]), (h - 2 * m) / (b[3] - b[1])); return P.map(function (p) { return [w / 2 + (p[0] - (b[0] + b[2]) / 2) * k, h / 2 + (p[1] - (b[1] + b[3]) / 2) * k]; }); }
  function points(s, w, h, m) { return fit(turn(SH[s.k][s.v % SH[s.k].length], s.t || 0), w, h, m == null ? 8 : m); }
  // a shape in a w x h box. s = {k kind, v form, t turn, c color, z size 0..1}
  function draw(s, w, h) {
    var m = 6 + (1 - (s.z || 1)) * w / 2;
    if (s.k === 'circle') { var r = Math.min(w, h) / 2 - m; return '<circle cx="' + f1(w / 2) + '" cy="' + f1(h / 2) + '" r="' + f1(r) + '" fill="' + s.c + '" stroke="' + INK + '" stroke-width="4"/>'; }
    if (s.k === 'oval') return '<ellipse cx="' + f1(w / 2) + '" cy="' + f1(h / 2) + '" rx="' + f1(w / 2 - m) + '" ry="' + f1(h / 3.4 - m / 2) + '" fill="' + s.c + '" stroke="' + INK + '" stroke-width="4"/>';
    if (s.k === 'half') return '<path d="M' + f1(m) + ',' + f1(h * 0.7) + ' A' + f1(w / 2 - m) + ',' + f1(w / 2 - m) + ' 0 0 1 ' + f1(w - m) + ',' + f1(h * 0.7) + ' Z" fill="' + s.c + '" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>';
    if (s.k === 'open') { var o = points({ k: 'pentagon', v: 0, t: s.t }, w, h, m); return '<polyline points="' + G.pts(o) + '" fill="none" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>'; }
    return poly(points(s, w, h, m), s.c);
  }
  var TURNS = [15, 20, 25, 35, 40, 55, 65];
  // the form of a kind at a level: 0 the usual one, upright; 1 turned; 2 an unusual one
  var ODDK = { triangle: 'tri2', rectangle: 'rect2', pentagon: 'pent2', hexagon: 'hex2', octagon: 'oct2' };
  function form(r, k, lv) { var kk = lv === 2 && ODDK[k] || k; return { k: kk, v: ri(r, 0, 5), t: lv === 0 ? 0 : k === 'square' && lv === 2 ? 45 : pick(r, TURNS), c: pick(r, C) }; }
  Regen.geoKit.shapeForm = form; Regen.geoKit.drawShape = draw; Regen.geoKit.shapePoints = points; Regen.geoKit.shapeName = nameOf;

  // ================================================================ geo_sides
  var WHAT = { sides: 'sides', vertices: 'vertices', corners: 'corners' };
  reg('geo_sides', {
    label: 'Count sides and vertices', grades: ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { PK: 1, K: 1, G1: 2, G2: 2, G3: 2, G4: 2, G5: 2 },
    tiers: function (P) {
      if (P.what === 'right') return [{ ks: ['square', 'rectangle'], lv: 0 }, { ks: ['righttri', 'righttrap'], lv: 0 }, { ks: ['rectangle', 'righttri', 'righttrap', 'square'], lv: 1 }];
      return [{ ks: ['triangle', 'tri2', 'righttri', 'isotri'] }, { ks: ['square', 'rectangle', 'rhombus', 'trapezoid', 'kite', 'parallelogram'] }, { ks: ['pentagon', 'pent2', 'hexagon', 'hex2'] }, { ks: ['heptagon', 'octagon', 'oct2'] }, { ks: ['star', 'cross'] }];
    },
    pick: function (r, t, P) { var k = pick(r, t.ks); return { k: k, v: ri(r, 0, 5), t: t.lv ? pick(r, TURNS) : t.lv === 0 ? 0 : pick(r, [0, 0, 10, 20, 340]), c: pick(r, P6) }; },
    build: function (v, P) {
      var w = P.what || 'sides', n = SIDES[v.k], Q = points(v, 260, 210, 14), pic = svgWrap(260, 210, poly(Q, v.c), 'a shape'), key, marks = '', o = Q.map(function (p) { return [130 + (p[0] - 130) * 0.8, 105 + (p[1] - 105) * 0.8]; });
      if (w === 'right') {
        n = { square: 4, rectangle: 4, righttri: 1, righttrap: 2 }[v.k];
        Q.forEach(function (p, i) { var a = Q[(i + Q.length - 1) % Q.length], b = Q[(i + 1) % Q.length], u = unit(p, a), q = unit(p, b); if (Math.abs(u[0] * q[0] + u[1] * q[1]) < 0.01) marks += '<polyline points="' + G.pts([[p[0] + u[0] * 18, p[1] + u[1] * 18], [p[0] + (u[0] + q[0]) * 18, p[1] + (u[1] + q[1]) * 18], [p[0] + q[0] * 18, p[1] + q[1] * 18]]) + '" fill="none" stroke="' + RED + '" stroke-width="4"/>'; });
        return { prompt: 'How many right angles does the shape have?', picture: pic, frame: 'Right angles: []', ans: [String(n)], meta: { format: 'number', max: 4, picSig: 1, keyPicture: G.addTo(pic, marks) },
          steps: [{ text: 'Hold a square corner on each corner.', change: SIDES[v.k] + ' corners to check', say: 'Turn the square corner to fit each corner of the shape.' }, { text: 'Count the corners that fit.', change: n + ' right ' + (n === 1 ? 'angle' : 'angles'), say: 'The square corner fits ' + n + (n === 1 ? ' time.' : ' times.') }], mistake: SIDES[v.k] === n ? '2: did not check every corner.' : SIDES[v.k] + ': counted every corner, not only the square ones.' };
      }
      var both = w === 'both', W1 = both ? 'sides' : w;
      Q.forEach(function (p, i) { var b = Q[(i + 1) % Q.length]; marks += w === 'sides' ? tick(p, b) : G.dot(p, 8, RED); if (both) marks += tick(p, b); });
      return { prompt: both ? 'Count the sides and vertices.' : 'Count the ' + W1 + '.', picture: pic, frame: both ? '[] sides   [] vertices' : '[] ' + W1, ans: both ? [String(n), String(n)] : [String(n)],
        meta: { format: 'number', max: n, picSig: 1, keyPicture: G.addTo(pic, marks) },
        steps: [{ text: w === 'sides' || both ? 'Mark one side. Start there.' : 'Mark one corner. Start there.', change: '1', say: w === 'sides' || both ? 'A side is a straight line.' : 'A ' + (w === 'corners' ? 'corner' : 'vertex') + ' is where 2 sides meet.' }, { text: 'Go around. Mark each one as you count.', change: '1, 2, 3, ...', say: 'Count each one once. Stop when you are back at the start.' }].concat(both ? [{ text: 'Count the vertices.', change: n + ' sides, ' + n + ' vertices', say: 'The 2 numbers are the same: ' + n + '.' }] : [{ text: 'The last number is how many.', change: n + ' ' + W1, say: 'There are ' + n + ' ' + W1 + '.' }]),
        mistake: (n - 1) + ': missed one. ' + (n + 1) + ': counted the first one twice.' };
    }
  });
  function unit(p, q) { var d = Math.hypot(q[0] - p[0], q[1] - p[1]); return [(q[0] - p[0]) / d, (q[1] - p[1]) / d]; }
  function tick(p, q) { var m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], u = unit(p, q); return line([m[0] - u[1] * 10, m[1] + u[0] * 10], [m[0] + u[1] * 10, m[1] - u[0] * 10], { c: RED, w: 5 }); }

  // ================================================================ geo_name
  // params: set k | g1 | quad; form circle | list | line; two (2 choices)
  var SETS = {
    k: [{ ks: ['circle', 'triangle', 'square', 'rectangle'], lv: 0 }, { ks: ['triangle', 'square', 'rectangle'], lv: 1 }, { ks: ['triangle', 'square', 'rectangle'], lv: 2 }],
    g1: [{ ks: ['triangle', 'square', 'rectangle'], lv: 0 }, { ks: ['pentagon', 'hexagon'], lv: 1 }, { ks: ['pentagon', 'hexagon', 'octagon'], lv: 2 }],
    quad: [{ ks: ['square', 'rectangle'], lv: 0 }, { ks: ['rhombus', 'trapezoid', 'parallelogram', 'kite'], lv: 0 }, { ks: ['rhombus', 'trapezoid', 'parallelogram', 'rectangle'], lv: 1 }]
  };
  var FACTS = { circle: 'It is round. It has no corners.', triangle: '3 straight sides', square: '4 equal sides and 4 right angles', rectangle: '4 right angles, 2 long sides and 2 short sides', pentagon: '5 straight sides', hexagon: '6 straight sides', octagon: '8 straight sides', rhombus: '4 equal sides, no right angles', trapezoid: 'only 1 pair of parallel sides', parallelogram: '2 pairs of parallel sides, no right angles', kite: '2 pairs of equal sides that are next to each other' };
  var ALLOW = { k: ['circle', 'triangle', 'square', 'rectangle'], g1: ['triangle', 'square', 'pentagon', 'hexagon', 'octagon'], quad: ['square', 'rectangle', 'rhombus', 'trapezoid', 'parallelogram', 'kite'] };
  var NOTWITH = { square: ['rectangle', 'rhombus', 'parallelogram', 'kite'], rectangle: ['parallelogram', 'square'], rhombus: ['parallelogram', 'square', 'kite'], parallelogram: ['rectangle', 'rhombus', 'square'], trapezoid: [], kite: ['rhombus', 'square'] };
  reg('geo_name', {
    label: 'Name the shape', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return SETS[P.set || (P.grade === 'K' ? 'k' : 'g1')]; },
    pick: function (r, t, P) {
      var set = P.set || (P.grade === 'K' ? 'k' : 'g1'), k = pick(r, t.ks), bad = set === 'quad' ? NOTWITH[k] : [], o = ALLOW[set].filter(function (x) { return x !== k && bad.indexOf(x) < 0 && !(set === 'g1' && k === 'rectangle' && x === 'square'); });
      return { s: form(r, k, t.lv), k: k, items: shuffle(r, [k].concat(shuffle(r, o).slice(0, P.two ? 1 : 2))) };
    },
    build: function (v, P) {
      var pic = svgWrap(260, 200, draw(v.s, 260, 200), 'a shape'), n = SIDES[v.k], q = P.set === 'quad', right = v.items.indexOf(v.k);
      var steps = [n ? { text: 'Count the straight sides.', change: n + ' sides', say: 'Touch each side as you count.' } : { text: 'Look at the edge.', change: 'round', say: 'It has no straight sides.' }];
      if (q) steps.push({ text: 'Look at the sides and the corners.', change: FACTS[v.k], say: 'Check for equal sides, parallel sides and right angles.' });
      steps.push({ text: 'Name the shape.', change: (q ? 'So it is ' : FACTS[v.k].replace(/\.$/, '') + ': ') + an(v.k), say: 'It is ' + an(v.k) + '. Turning it does not change its name.' });
      var out = { prompt: 'Circle the name of the shape.', picture: pic, ans: ['1'], steps: steps, mistake: 'A turned shape keeps its name.', meta: { max: 0, picSig: 1 } };
      if (P.form === 'line') { out.prompt = 'Write the name of the shape.'; out.frame = P.fr === 0 ? '' : 'It is ' + (/^o/.test(v.k) ? 'an' : 'a') + ' ____.'; if (P.fr === 0) out.frame = ''; out.line = [v.k]; out.frame = ''; }
      else out.choices = G.words(P, v.items, right, v.items.map(function (x) { return x === v.k ? '' : an(x) + ' has ' + (x === 'circle' ? 'no corners' : FACTS[x]); }));
      return out;
    }
  });

  // ================================================================ geo_yn
  // params: w sides | vertices; two (a second claim style)
  reg('geo_yn', {
    label: 'Is the name right?', grades: ['K', 'G1', 'G2', 'G3'],
    tiers: function () { return [{ ks: ['triangle', 'square', 'rectangle'], lv: 0 }, { ks: ['pentagon', 'hexagon'], lv: 1 }, { ks: ['pentagon', 'hexagon', 'octagon'], lv: 2 }]; },
    pick: function (r, t) { var k = pick(r, t.ks), yes = ri(r, 0, 2) === 0, o = ['triangle', 'square', 'pentagon', 'hexagon', 'octagon'].filter(function (x) { return SIDES[x] !== SIDES[k] && Math.abs(SIDES[x] - SIDES[k]) <= 2; }); return { s: form(r, k, t.lv), k: k, claim: yes ? k : pick(r, o) }; },
    build: function (v, P) {
      var n = SIDES[v.k], yes = v.claim === v.k, w = P.w || 'sides';
      return { prompt: 'Tiny says it is ' + an(v.claim) + '. Circle Yes or No.', picture: svgWrap(260, 200, draw(v.s, 260, 200), 'a shape'), frame: 'It has [] ' + w + '.', ans: [String(n)],
        choices: { style: 'circle', boxes: true, items: ['Yes', 'No'], right: yes ? 0 : 1, why: yes ? ['', an(v.k) + ' has ' + n + ' ' + w] : [an(v.claim) + ' has ' + SIDES[v.claim] + ' ' + w, ''] },
        steps: [{ text: 'Count the ' + w + '.', change: n + ' ' + w, say: 'Mark each one as you count.' }, { text: cap(an(v.claim)) + ' has ' + SIDES[v.claim] + '.', change: yes ? 'Yes. It has ' + n + ' ' + w + '.' : 'No. It has ' + n + ' ' + w + ': ' + an(v.k) + '.', say: yes ? 'The numbers match. Yes.' : 'The numbers do not match. No.' }],
        mistake: 'Did not count every one.', meta: { format: 'number', max: n, picSig: 1 } };
    }
  });

  // ================================================================ geo_pick
  // One rule per target: ok(r, lv) makes a right cell, no(r, lv) a wrong one. A cell = { b: its drawing, w: why it is wrong }.
  function S(r, k, lv, c) { var s = form(r, k, lv); if (c) s.c = c; return { b: draw(s, 120, 110), w: 'it is ' + an(nameOf(k)), k: nameOf(k) }; }
  function shapeRule(yes, no, w) { return { ok: function (r, lv) { return S(r, pick(r, yes), lv); }, no: function (r, lv, i) { var c = S(r, no[lv][i % no[lv].length], lv === 0 ? 0 : 1); if (w) c.w = w(c); return c; }, mix: no }; }
  function near(k, l0, l1, l2) { return shapeRule([k], [l0, l1, l2]); }
  function bySides(ks, no0, no1, no2, w) { return shapeRule(ks, [no0, no1, no2], w); }
  function ln(a, b, o) { return line(a, b, Object.assign({ w: 6, c: BLUE, at: ' data-l="1"' }, o || {})); }
  function ray(d, l, lv) { return [G.pol(60, 55, l || 50, d + 180), G.pol(60, 55, l || 50, d)]; }
  function dirLine(d) { var p = ray(d, 50); return ln(p[0], p[1]); }
  function pair(b, off, meet) { var c = [60, 55], u = G.pol(0, 0, 1, b), n = G.pol(0, 0, 1, b + 90); if (meet) { return ln(G.pol(60, 55, 50, b), G.pol(60, 55, 50, b + 180)) + ln(G.pol(60, 55, 50, b + 90 + off), G.pol(60, 55, 50, b + 270 + off)); } var A = [c[0] + n[0] * 20, c[1] + n[1] * 20], B = [c[0] - n[0] * 20, c[1] - n[1] * 20]; return ln(G.pol(A[0], A[1], 44, b), G.pol(A[0], A[1], 44, b + 180)) + ln(G.pol(B[0], B[1], 44, b + off), G.pol(B[0], B[1], 44, b + 180 + off)); }
  function angRule(kind) {
    function deg(r, k, lv) { return k === 'right' ? 90 : k === 'acute' ? (lv === 2 ? ri(r, 62, 72) : ri(r, 25, 55)) : k === 'obtuse' ? (lv === 2 ? ri(r, 108, 118) : ri(r, 125, 155)) : ri(r, 210, 300); }
    function mk(r, k, lv) { var d = deg(r, k, lv), b = lv === 0 ? (k === 'right' ? ri(r, 0, 3) * 90 : 0) : pick(r, [20, 40, 65, 110, 160, 200, 250, 290, 335]); return { b: G.angleCell(d, b, 120, 110), w: 'it is ' + an(k) + ' angle' }; }
    var O = ['acute', 'right', 'obtuse'].filter(function (x) { return x !== kind; });
    return { ok: function (r, lv) { return mk(r, kind, lv); }, no: function (r, lv, i) { return mk(r, O[i % 2], lv); } };
  }
  function lineRule(kind) {
    function mk(r, k, lv) { var d = lv === 0 ? 0 : lv === 1 ? pick(r, [20, 30, 160, 150]) : pick(r, [60, 70, 110, 120]), p = ray(d), dots = G.dot(p[0], 6), b = k === 'line' ? G.arrow([60, 55], p[0], { h: 15, w: 4 }) + G.arrow([60, 55], p[1], { h: 15, w: 4 }) : k === 'ray' ? G.arrow(p[0], p[1], { h: 15, w: 4 }) + dots : ln(p[0], p[1], { c: INK, w: 4 }) + dots + G.dot(p[1], 6); return { b: b, w: 'it is a ' + k }; }
    var O = ['line', 'ray', 'line segment'].filter(function (x) { return x !== kind; });
    return { ok: function (r, lv) { return mk(r, kind, lv); }, no: function (r, lv, i) { return mk(r, O[i % 2], lv); }, max: 2 };
  }
  var notStraight = function (c) { return c.k === 'circle' || c.k === 'oval' || c.k === 'half' ? 'it has a curved side' : c.k === 'open' ? 'it is not closed' : 'it is ' + an(c.k); };
  function dirRule(d) { var o = { horizontal: [90, 45, 135, 60, 120], vertical: [0, 45, 135, 30, 150], diagonal: [0, 90] }[d], g = { horizontal: [0], vertical: [90], diagonal: [45, 135, 30, 60, 120, 150] }[d]; return { ok: function (r) { return { b: dirLine(pick(r, g)), w: '' }; }, no: function (r, lv, i) { var x = lv === 2 && d !== 'diagonal' ? (d === 'horizontal' ? [15, 165, 90] : [75, 105, 0])[i % 3] : o[i % (lv ? o.length : 2)]; return { b: dirLine(x), w: x === 0 ? 'it goes across' : x === 90 ? 'it goes up and down' : 'it is slanted' }; }, one: 1 }; }
  function pairRule(perp) { return { ok: function (r, lv) { return { b: pair(lv === 0 ? ri(r, 0, 1) * 90 : pick(r, [20, 35, 70, 110, 150]), 0, perp), w: '' }; }, no: function (r, lv, i) { var b = lv === 0 ? ri(r, 0, 1) * 90 : pick(r, [20, 35, 70, 110, 150]), o = (lv === 2 ? 16 : 32) * (i % 2 ? 1 : -1); return perp ? (i % 3 === 1 ? { b: pair(b, 0), w: 'the lines are parallel' } : { b: pair(b, lv === 2 ? o * 1.6 : o * 1.2, 1), w: 'they do not meet at a right angle' }) : (i % 3 === 1 ? { b: pair(b, 0, 1), w: 'the lines cross' } : { b: pair(b, o), w: 'the lines get closer at one end' }); } }; }
  function lineSym(yes) { var A = ['isotri', 'square', 'rectangle', 'kite', 'pentagon', 'hexagon'], B = ['parallelogram', 'tri2', 'quad2', 'righttrap']; return { ok: function (r, lv) { return S(r, pick(r, lv === 0 ? ['square', 'rectangle', 'isotri'] : A), lv === 2 ? 1 : 0); }, no: function (r, lv, i) { var c = S(r, B[i % (lv ? 4 : 2) + (lv ? 0 : 0)], lv === 2 ? 1 : 0); c.w = 'it has no line of symmetry'; return c; } }; }
  function parSides() { return { ok: function (r, lv) { return S(r, pick(r, lv === 0 ? ['square', 'rectangle'] : ['parallelogram', 'trapezoid', 'rhombus', 'rectangle', 'hexagon']), lv === 2 ? 1 : 0); }, no: function (r, lv, i) { var c = S(r, ['triangle', 'kite', 'tri2', 'quad2'][i % 4], lv === 2 ? 1 : 0); c.w = 'no sides are parallel'; return c; } }; }
  function rightCorner() { return { ok: function (r, lv) { return S(r, pick(r, lv === 0 ? ['square', 'rectangle'] : ['righttri', 'righttrap', 'rectangle']), lv === 2 ? 1 : 0); }, no: function (r, lv, i) { var c = S(r, ['parallelogram', 'triangle', 'trapezoid', 'pentagon'][i % 4], lv === 2 ? 1 : 0); c.w = 'it has no square corner'; return c; } }; }
  var CURVY = [['circle', 'half'], ['circle', 'open', 'half'], ['half', 'open', 'oval']];
  var T2 = {
    'circle': near('circle', ['triangle', 'square', 'rectangle'], ['square', 'pentagon', 'triangle'], ['oval', 'hexagon', 'half']),
    'triangle': near('triangle', ['circle', 'square', 'rectangle'], ['square', 'pentagon', 'rectangle'], ['kite', 'half', 'trapezoid', 'rhombus']),
    'square': near('square', ['circle', 'triangle', 'pentagon'], ['rectangle', 'triangle', 'pentagon'], ['rectangle', 'rhombus', 'trapezoid']),
    'rectangle': near('rectangle', ['circle', 'triangle', 'pentagon'], ['triangle', 'trapezoid', 'pentagon'], ['parallelogram', 'trapezoid', 'kite']),
    'pentagon': near('pentagon', ['circle', 'triangle', 'square'], ['hexagon', 'square', 'triangle'], ['hexagon', 'trapezoid', 'heptagon']),
    'hexagon': near('hexagon', ['circle', 'triangle', 'square'], ['pentagon', 'octagon', 'square'], ['pentagon', 'heptagon', 'octagon']),
    'octagon': near('octagon', ['circle', 'triangle', 'square'], ['pentagon', 'hexagon', 'square'], ['heptagon', 'hexagon', 'pentagon']),
    'rhombus': near('rhombus', ['circle', 'triangle', 'rectangle'], ['rectangle', 'trapezoid', 'pentagon'], ['kite', 'parallelogram', 'trapezoid']),
    'shape with 3 sides': bySides(['triangle', 'tri2', 'righttri'], ['circle', 'square', 'pentagon'], ['square', 'pentagon', 'rectangle'], ['kite', 'half', 'trapezoid']),
    'shape with 4 sides': bySides(['square', 'rectangle', 'trapezoid', 'kite'], ['circle', 'triangle', 'hexagon'], ['triangle', 'pentagon', 'hexagon'], ['pentagon', 'tri2', 'half']),
    'shape with 5 sides': bySides(['pentagon', 'pent2'], ['circle', 'triangle', 'square'], ['hexagon', 'square', 'triangle'], ['hexagon', 'trapezoid', 'heptagon']),
    'shape with 6 sides': bySides(['hexagon', 'hex2'], ['circle', 'triangle', 'square'], ['pentagon', 'octagon', 'square'], ['pentagon', 'heptagon', 'octagon']),
    'shape with 4 vertices': bySides(['square', 'rectangle', 'trapezoid', 'kite'], ['circle', 'triangle', 'hexagon'], ['triangle', 'pentagon', 'hexagon'], ['pentagon', 'tri2', 'half']),
    'shape with 6 vertices': bySides(['hexagon', 'hex2'], ['circle', 'triangle', 'square'], ['pentagon', 'square', 'triangle'], ['pentagon', 'octagon', 'pent2']),
    'shape with 5 vertices': bySides(['pentagon', 'pent2'], ['circle', 'triangle', 'square'], ['hexagon', 'square', 'triangle'], ['hexagon', 'trapezoid', 'heptagon']),
    'quadrilateral': bySides(['square', 'rectangle', 'trapezoid', 'rhombus', 'parallelogram', 'kite'], ['circle', 'triangle', 'hexagon'], ['triangle', 'pentagon', 'hexagon'], ['pentagon', 'tri2', 'half']),
    'polygon': bySides(['triangle', 'square', 'pentagon', 'hexagon', 'trapezoid'], CURVY[0], CURVY[1], CURVY[2], notStraight),
    'regular polygon': { ok: function (r, lv) { return S(r, pick(r, ['triangle0', 'square', 'pentagon', 'hexagon'].map(function (x) { return x === 'triangle0' ? 'pentagon' : x; })), lv === 0 ? 0 : 1); }, no: function (r, lv, i) { var c = S(r, [['rectangle', 'righttri'], ['rectangle', 'pent2', 'trapezoid'], ['rhombus', 'pent2', 'hex2']][lv][i % (lv ? 3 : 2)], lv === 0 ? 0 : 1); c.w = 'the sides or the angles are not all equal'; return c; } },
    'right triangle': { ok: function (r, lv) { return S(r, 'righttri', lv ? 1 : 0); }, no: function (r, lv, i) { var c = S(r, lv === 0 ? ['triangle', 'isotri'][i % 2] : ['isotri', 'triangle', 'tri2'][i % 3], lv ? 1 : 0); c.w = 'it has no right angle'; return c; } },
    'acute angle': angRule('acute'), 'right angle': angRule('right'), 'obtuse angle': angRule('obtuse'),
    'line': lineRule('line'), 'ray': lineRule('ray'), 'line segment': lineRule('line segment'),
    'horizontal line': dirRule('horizontal'), 'vertical line': dirRule('vertical'), 'diagonal line': dirRule('diagonal'),
    'pair of parallel lines': pairRule(0), 'pair of perpendicular lines': pairRule(1),
    'shape with a line of symmetry': lineSym(1), 'shape with parallel sides': parSides(), 'shape with a right angle': rightCorner()
  };
  function plural(t) { return /^pair of/.test(t) ? t.replace('pair', 'pairs') : /^shape/.test(t) ? t.replace('shape', 'shapes') : /rhombus$/.test(t) ? t + 'es' : t + 's'; }
  var HOW = { 'circle': 'A circle is round.', 'right angle': 'A right angle is a square corner.', 'acute angle': 'An acute angle is smaller than a square corner.', 'obtuse angle': 'An obtuse angle is bigger than a square corner.', 'line': 'A line has 2 arrows.', 'ray': 'A ray has 1 endpoint and 1 arrow.', 'line segment': 'A line segment has 2 endpoints.', 'horizontal line': 'Horizontal means straight across.', 'vertical line': 'Vertical means straight up and down.', 'diagonal line': 'Diagonal means slanted.', 'pair of parallel lines': 'Parallel lines stay the same distance apart.', 'pair of perpendicular lines': 'Perpendicular lines meet at a right angle.', 'polygon': 'A polygon is closed. All its sides are straight.', 'regular polygon': 'Regular: all sides equal and all angles equal.', 'right triangle': 'A right triangle has 1 right angle.', 'quadrilateral': 'A quadrilateral has 4 straight sides.', 'shape with a line of symmetry': 'Fold it. The 2 halves must match.', 'shape with parallel sides': 'Parallel sides stay the same distance apart.', 'shape with a right angle': 'A right angle is a square corner.' };
  // params: t the target; all (circle all of them: 2 right of 4); letters; n (3 or 4 cells, one right)
  reg('geo_pick', {
    label: 'Circle the shape', grades: ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ lv: 0 }, { lv: 1 }, { lv: 2 }]; },
    pick: function (r, t, P) {
      var T = T2[P.t || 'triangle'], n = P.all ? P.n || 4 : P.n || 3, m = P.all ? P.m || 2 : 1;
      return G.tryPick('geo_pick', function () {
        var ord = shuffle(r, Array.apply(null, Array(n)).map(function (_, i) { return i; })), right = ord.slice(0, m).sort(), k = ri(r, 0, 2), cells = [], seen = {}, bad = false;
        for (var i = 0; i < n; i++) { var c = right.indexOf(i) >= 0 ? T.ok(r, t.lv) : T.no(r, t.lv, k++); if (seen[c.b]) bad = true; seen[c.b] = 1; cells.push(c); }
        return bad && !(T.one || T.max) ? null : { cells: cells, right: right, lv: t.lv };
      });
    },
    build: function (v, P) {
      var t = P.t || 'triangle', n = v.cells.length, letters = P.letters == null ? P.grade !== 'PK' : P.letters, names = letters ? 'ABCDEF'.slice(0, n).split('') : G.PLACE_N[n].map(function (x, i) { return 'the ' + (v.right.indexOf(i) >= 0 ? t : (v.cells[i].k || 'other one')) + ' (' + x + ')'; });
      var Cc = G.cells(v.cells.map(function (c) { return c.b; }), { letters: letters ? 1 : 0, w: 120, h: 110, label: 'shapes to circle' }), many = v.right.length > 1, s = /with (\d) (sides|vertices)/.exec(t), nm = G.setName(v.right, names), sd = SIDES[t];
      var how = HOW[t] || (s ? 'Count the ' + s[2] + '.' : cap(an(t)) + ' has ' + sd + ' sides.'), wh = v.cells.map(function (c, i) { return v.right.indexOf(i) >= 0 ? '' : c.w; });
      if (t === 'square') how = 'A square has 4 equal sides.'; if (t === 'rectangle') how = 'A rectangle has 4 square corners.'; if (t === 'rhombus') how = 'A rhombus has 4 equal sides.';
      return { prompt: many ? 'Circle all the ' + plural(t) + '.' : 'Circle the ' + t + '.', picture: Cc.pic, ans: ['1'], choices: G.pictureChoices(n, v.right, names, wh),
        steps: [{ text: how, change: 'look at each one', say: s || sd ? 'Touch and count around each shape.' : 'Check each picture in turn.' }, { text: 'A turned one still counts.', change: wh.map(function (x, i) { return x ? (letters ? names[i] + ': ' : '') + x : ''; }).filter(Boolean).slice(0, 3).join('; '), say: 'Turning it or changing its color does not change it.' }, { text: many ? 'Circle every one that fits.' : 'Circle the one that fits.', change: nm, say: 'Circle ' + nm + '.' }],
        mistake: 'Chose by how it is turned.', meta: { max: 0, keyPicture: Cc.key(v.right), t: t } };
    }
  });

  // ================================================================ geo_tri
  reg('geo_tri', {
    label: 'Name the triangle', grades: ['G3', 'G4', 'G5'],
    tiers: function () { return [{ mark: 1, d: 3 }, { mark: 0, d: 3 }, { mark: 0, d: 1 }]; },
    pick: function (r, t) {
      return G.tryPick('geo_tri', function () {
        var k = ri(r, 0, 2), a = ri(r, 4, 9), b, c;
        if (k === 0) { b = c = a; } else if (k === 1) { b = a; c = t.d === 1 ? a + pick(r, [1, -1]) : ri(r, 3, 12); if (Math.abs(c - a) < t.d) return null; }
        else { b = t.d === 1 ? a + 1 : a + ri(r, 2, 4); c = t.d === 1 ? a + 2 : b + ri(r, 2, 3); }
        var s = [a, b, c].slice().sort(function (x, y) { return x - y; }); if (s[2] >= s[0] + s[1] - 1 || s[0] < 3) return null;
        return { k: k, s: shuffle(r, [a, b, c]), mark: t.mark, turn: ri(r, 0, 3) * 90, c: pick(r, P6) };
      });
    },
    build: function (v, P) {
      var N = ['equilateral', 'isosceles', 'scalene'], a = v.s[0], b = v.s[1], c = v.s[2], x = (a * a + c * c - b * b) / (2 * a), Q = fit([[0, 0], [a, 0], [x, -Math.sqrt(c * c - x * x)]], 300, 230, 56), body = poly(Q, v.c), cen = [(Q[0][0] + Q[1][0] + Q[2][0]) / 3, (Q[0][1] + Q[1][1] + Q[2][1]) / 3];
      [a, b, c].forEach(function (L, i) { var p = Q[i], q = Q[(i + 1) % 3], m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], u = unit(cen, m); body += txt(m[0] + u[0] * 40, m[1] + u[1] * 26 + 8, L + ' cm', { s: 22 }); if (v.mark && v.k < 2 && v.s.filter(function (z) { return z === L; }).length > 1) body += tick(p, q).replace('/>', ' data-tick="1"/>'); });
      var eq = [3, 2, 0][v.k];
      return { prompt: 'Name the triangle. Circle the word.', picture: svgWrap(300, 230, body, 'a triangle'), ans: ['1'], choices: G.words(P, N, v.k, N.map(function (y, i) { return i === v.k ? '' : ['all 3 sides are equal', '2 sides are equal', 'no sides are equal'][i]; })),
        steps: [{ text: 'Compare the 3 sides.', change: v.s.map(function (z) { return z + ' cm'; }).join(', '), say: 'Look for sides with the same length.' }, { text: eq ? eq + ' sides are equal.' : 'No sides are equal.', change: N[v.k], say: 'The triangle is ' + N[v.k] + '.' }], mistake: 'Looked at the shape, not at the lengths.', meta: { max: 12 } };
    }
  });

  // ================================================================ symmetry
  function mirrorLine(w, h, d, dx) { var c = [w / 2 + (dx || 0), h / 2]; return [G.pol(c[0], c[1], 96, d), G.pol(c[0], c[1], 96, d + 180)]; }
  var SYMK = { 0: [['isotri', 90, 1], ['square', 90, 1], ['rectangle', 90, 1], ['pentagon', 90, 1], ['hexagon', 90, 1], ['kite', 90, 1], ['righttri', 90, 0], ['parallelogram', 90, 0], ['tri2', 90, 0], ['righttrap', 90, 0]],
    1: [['square', 0, 1], ['rectangle', 0, 1], ['hexagon', 0, 1], ['octagon', 0, 1], ['isotri', 0, 0], ['kite', 0, 0], ['pentagon', 0, 0], ['trapezoid', 0, 0]], 2: [['square', 45, 1], ['square', 135, 1], ['octagon', 45, 1], ['octagon', 135, 1], ['cross', 45, 1], ['rectangle', 'd', 0], ['rectangle', 'e', 0], ['parallelogram', 'd', 0], ['parallelogram', 'e', 0]] };
  reg('geo_sym', {
    label: 'Is it a line of symmetry?', grades: ['G3', 'G4', 'G5'],
    tiers: function () { return [{ lv: 0 }, { lv: 1 }, { lv: 2 }]; },
    pick: function (r, t) { var y = ri(r, 0, 1), o = SYMK[t.lv].filter(function (x) { return x[2] === y; }), s = pick(r, o); return { k: s[0], v: 0, d: s[1], yes: y, c: pick(r, P6) }; },
    build: function (v, P) {
      var W = 280, H = 210, Q = points(v, W, H, 24), L = v.d === 'd' ? [Q[0], Q[2]] : v.d === 'e' ? [Q[1], Q[3]] : mirrorLine(W, H, v.d);
      if (v.d === 'd' || v.d === 'e') { var u = unit(L[0], L[1]); L = [[L[0][0] - u[0] * 18, L[0][1] - u[1] * 18], [L[1][0] + u[0] * 18, L[1][1] + u[1] * 18]]; }
      return { prompt: 'Is the dashed line a line of symmetry? Circle Yes or No.', picture: svgWrap(W, H, poly(Q, v.c) + line(L[0], L[1], { c: RED, w: 4, dash: '10 8', cap: 'butt', at: ' data-m="1"' }), 'a shape and a dashed line'), ans: ['1'], choices: G.yesNo(v.yes, v.yes ? 'the 2 parts match when you fold' : 'the 2 parts do not match when you fold'),
        steps: [{ text: 'Think: fold on the dashed line.', change: 'fold', say: 'Picture one part folded over the other.' }, { text: v.yes ? 'The 2 parts match exactly.' : 'The 2 parts do not match.', change: v.yes ? 'match: Yes' : 'no match: No', say: v.yes ? 'Yes, it is a line of symmetry.' : 'No, it is not a line of symmetry.' }], mistake: 'Two equal parts are not enough. They must match when you fold.', meta: { max: 0 } };
    }
  });
  var LINES = { isotri: 1, kite: 1, trapezoid: 1, rectangle: 2, rhombus: 2, triangle: 3, square: 4, pentagon: 5, hexagon: 6, octagon: 8 };
  function symLines(P) {   // the lines of symmetry of the drawn points: [[p, q]]
    var n = P.length, c = [P.reduce(function (a, p) { return a + p[0]; }, 0) / n, P.reduce(function (a, p) { return a + p[1]; }, 0) / n], out = [], pts = P.concat(P.map(function (p, i) { var q = P[(i + 1) % n]; return [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; }));
    pts.forEach(function (p) {
      var u = unit(c, p), a = Math.atan2(u[1], u[0]); if (out.some(function (x) { var d = Math.abs(x - a) % Math.PI; return d < 0.02 || Math.PI - d < 0.02; })) return;
      if (P.every(function (q) { var x = q[0] - c[0], y = q[1] - c[1], d = x * u[0] + y * u[1], m = [c[0] + 2 * d * u[0] - x, c[1] + 2 * d * u[1] - y]; return P.some(function (z) { return Math.hypot(z[0] - m[0], z[1] - m[1]) < 1; }); })) out.push(a);
    });
    var R = Math.max.apply(null, P.map(function (p) { return Math.hypot(p[0] - c[0], p[1] - c[1]); })) + 14;
    return out.map(function (a) { return [[c[0] - R * Math.cos(a), c[1] - R * Math.sin(a)], [c[0] + R * Math.cos(a), c[1] + R * Math.sin(a)]]; });
  }
  // a line kept inside a w x h picture (both ends the same distance from its middle)
  function inBox(l, w, h) {
    var m = [(l[0][0] + l[1][0]) / 2, (l[0][1] + l[1][1]) / 2], d = [l[1][0] - m[0], l[1][1] - m[1]], k = 1;
    [[m[0], d[0], w], [m[1], d[1], h]].forEach(function (q) { var a = Math.abs(q[1]); if (a > 0.01) k = Math.min(k, (q[0] - 4) / a, (q[2] - 4 - q[0]) / a); });
    return [[m[0] - d[0] * k, m[1] - d[1] * k], [m[0] + d[0] * k, m[1] + d[1] * k]];
  }
  reg('geo_symcount', {
    label: 'Lines of symmetry', grades: ['G4', 'G5'],
    tiers: function () { return [{ ks: ['isotri', 'kite', 'trapezoid'] }, { ks: ['rectangle', 'rhombus', 'triangle'] }, { ks: ['square', 'pentagon', 'hexagon', 'octagon'] }]; },
    pick: function (r, t) { return { k: pick(r, t.ks), v: 0, t: pick(r, [0, 0, 90]), c: pick(r, P6) }; },
    build: function (v) {
      var Q = points(v, 260, 230, 26), pic = svgWrap(260, 230, poly(Q, v.c), 'a shape'), L = symLines(Q), n = LINES[v.k];
      return { prompt: 'Draw all the lines of symmetry. Write how many.', picture: pic, frame: 'Lines of symmetry: []', ans: [String(n)], meta: { format: 'number', max: n, picSig: 1, keyPicture: G.addTo(pic, L.map(function (l) { l = inBox(l, 260, 230); return line(l[0], l[1], { c: RED, w: 4, dash: '10 8', cap: 'butt', at: ' data-m="1"' }); }).join('')) },
        steps: [{ text: 'Try a fold up and down, then across.', change: 'vertical, horizontal', say: 'The 2 parts must match exactly.' }, { text: 'Try the slanted folds, corner to corner.', change: 'diagonal', say: 'Turn the page to see the slanted folds.' }, { text: 'Count the folds that match.', change: n + (n === 1 ? ' line' : ' lines'), say: 'There ' + (n === 1 ? 'is 1 line' : 'are ' + n + ' lines') + ' of symmetry.' }], mistake: n === 2 ? '4: the slanted folds do not match.' : n === 1 ? '2: only 1 fold matches.' : '2: missed the slanted folds.' };
    }
  });
  reg('geo_symdraw', {
    label: 'Make it symmetrical', grades: ['G4', 'G5'],
    tiers: function () { return [{ n: 3, ax: 'v' }, { n: 5, ax: 'v' }, { n: 7, ax: 'h' }]; },
    pick: function (r, t) {   // connected cells in the half next to the mirror
      var W = 4, H = 5, S0 = [[ri(r, 1, 3), 3]], tr = 0;
      while (S0.length < t.n && tr++ < 400) { var c = pick(r, S0), d = pick(r, [[0, 1], [1, 0], [0, -1], [-1, 0]]), q = [c[0] + d[0], c[1] + d[1]]; if (q[0] >= 0 && q[0] < H && q[1] >= 0 && q[1] < W && !S0.some(function (x) { return x[0] === q[0] && x[1] === q[1]; })) S0.push(q); }
      return { S: S0, ax: t.ax, c: pick(r, C.slice(0, 5)) };
    },
    build: function (v) {
      var z = 34, cols = v.ax === 'v' ? 8 : 5, rows = v.ax === 'v' ? 5 : 8, b = '', i, m = 8, cell = function (p, c, k) { var x = v.ax === 'v' ? p[1] : p[0], y = v.ax === 'v' ? p[0] : p[1]; return '<rect data-sq="' + k + '" x="' + (m + x * z) + '" y="' + (m + y * z) + '" width="' + z + '" height="' + z + '" fill="' + c + '"/>'; };
      var mir = v.S.map(function (p) { return [p[0], 7 - p[1]]; }), grid = '';
      for (i = 0; i <= cols; i++) grid += line([m + i * z, m], [m + i * z, m + rows * z], { c: '#6b7885', w: 1.6 }); for (i = 0; i <= rows; i++) grid += line([m, m + i * z], [m + cols * z, m + i * z], { c: '#6b7885', w: 1.6 });
      var L = v.ax === 'v' ? line([m + 4 * z, 1], [m + 4 * z, m * 2 + rows * z - 1], { c: RED, w: 5, dash: '10 7', cap: 'butt', at: ' data-m="1"' }) : line([1, m + 4 * z], [m * 2 + cols * z - 1, m + 4 * z], { c: RED, w: 5, dash: '10 7', cap: 'butt', at: ' data-m="1"' });
      var g = v.S.map(function (p) { return cell(p, v.c, 1); }).join(''), k = mir.map(function (p) { return cell(p, '#f3a6a6', 2); }).join(''), wrap = function (x) { return svgWrap(2 * m + cols * z, 2 * m + rows * z, x + grid + L, 'a pattern of squares'); }, A = v.S.length + ' more squares';
      return { prompt: 'Shade squares to make the pattern symmetrical.', picture: wrap(g), ans: [], mistake: 'Copied the pattern without flipping it.', steps: [{ text: 'Start with a shaded square by the red line.', change: 'the same distance on the other side', say: 'Count the squares from the red line.' }, { text: 'Shade its partner on the other side.', change: '1 for 1', say: 'Each shaded square has a partner.' }, { text: 'Do this for every shaded square.', change: 'shade ' + A, say: 'Fold on the red line to check. The 2 parts match.' }],
        meta: { check: 'teacher', answerText: 'shade ' + A, checkNote: 'Teacher check: every shaded square has a partner across the red line.', keyPicture: wrap(g + k), max: 8 } };
    }
  });

  // ================================================================ regular polygons
  reg('geo_regular', {
    label: 'Regular or irregular', grades: ['G3', 'G4', 'G5'],
    tiers: function () { return [{ y: ['square', 'pentagon', 'hexagon'], n: ['tri2', 'pent2', 'quad2'], t: 0 }, { y: ['triangle', 'pentagon', 'hexagon', 'octagon'], n: ['pent2', 'hex2', 'righttri', 'trapezoid'], t: 1 }, { y: ['square', 'pentagon', 'hexagon'], n: ['rectangle', 'rhombus'], t: 1 }]; },
    pick: function (r, t) { var y = ri(r, 0, 1), k = pick(r, y ? t.y : t.n); return { k: k, v: y || k === 'rhombus' ? 0 : ri(r, 0, 2), t: t.t ? pick(r, TURNS) : 0, c: pick(r, P6), yes: y }; },
    build: function (v, P) {
      var why = v.k === 'rectangle' ? 'the sides are not all equal' : v.k === 'rhombus' ? 'the angles are not all equal' : 'the sides are not all equal';
      return { prompt: 'Is the shape regular or irregular? Circle the word.', picture: svgWrap(260, 210, poly(points(v, 260, 210, 14), v.c), 'a shape'), ans: ['1'], choices: { style: 'circle', items: ['regular', 'irregular'], right: v.yes ? 0 : 1, why: v.yes ? ['', 'all the sides and all the angles are equal'] : [why, ''] },
        steps: [{ text: 'Are all the sides equal?', change: v.yes || v.k === 'rhombus' ? 'yes' : 'no', say: 'Compare the sides.' }, { text: 'Are all the angles equal?', change: (v.yes || v.k === 'rectangle' ? 'yes' : 'no') + ': ' + (v.yes ? 'regular' : 'irregular'), say: v.yes ? 'Both are equal, so it is regular.' : 'Regular needs both, so it is irregular.' }], mistake: 'Checked the sides or the angles, but not both.', meta: { max: 0 } };
    }
  });
  reg('geo_perim', {
    label: 'Perimeter of a regular polygon', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ ks: ['triangle', 'square'], hi: 5 }, { ks: ['pentagon', 'hexagon'], hi: 9 }, { ks: ['hexagon', 'octagon'], hi: 12, lo: 7 }]; },
    pick: function (r, t) { return G.tryPick('geo_perim', function () { var k = pick(r, t.ks), s = ri(r, t.lo || 2, t.hi); return !(k === 'hexagon' && t.lo && s < 10) && { k: k, s: s, c: pick(r, P6) }; }); },
    build: function (v) {
      var n = SIDES[v.k], Q = points({ k: v.k, v: 0 }, 260, 220, 34), lo = Q.map(function (p, i) { var q = Q[(i + 1) % n]; return [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; }).sort(function (a, b) { return b[1] - a[1]; })[0], a = n * v.s;
      return { prompt: 'A ' + (v.k === 'square' ? '' : 'regular ') + v.k + ' has sides of ' + v.s + ' cm. Find the perimeter.', picture: svgWrap(260, 220, poly(Q, v.c) + txt(lo[0], lo[1] + 26, v.s + ' cm', { s: 24 }), 'a regular polygon'), frame: '[] cm', ans: [String(a)],
        steps: [{ text: 'Count the sides.', change: n + ' sides', say: (/^o/.test(v.k) ? 'An ' : 'A ') + v.k + ' has ' + n + ' sides.' }, { text: 'Regular: every side is the same.', change: v.s + ' cm each', say: 'All the sides are ' + v.s + ' centimeters.' }, { text: 'Multiply the sides by the length.', change: n + ' × ' + v.s + ' = ' + a + ' cm', say: 'The perimeter is ' + a + ' centimeters.' }], mistake: (n + v.s) + ' cm: added the 2 numbers.', meta: { format: 'number', max: a } };
    }
  });

  // ================================================================ geo_quadtf
  var IS = { squares: ['rectangles', 'rhombuses', 'parallelograms', 'quadrilaterals'], rectangles: ['parallelograms', 'quadrilaterals'], rhombuses: ['parallelograms', 'quadrilaterals'], parallelograms: ['quadrilaterals'], trapezoids: ['quadrilaterals'] };
  var DEF = { squares: '4 equal sides and 4 right angles', rectangles: '4 right angles', rhombuses: '4 equal sides', parallelograms: '2 pairs of parallel sides', trapezoids: '1 pair of parallel sides', quadrilaterals: '4 sides', triangles: '3 sides' };
  var QT = [['squares', 'quadrilaterals'], ['rectangles', 'quadrilaterals'], ['rhombuses', 'quadrilaterals'], ['triangles', 'quadrilaterals'], ['squares', 'triangles'], ['rectangles', 'triangles'], ['trapezoids', 'quadrilaterals'], ['parallelograms', 'triangles']];
  reg('geo_quadtf', {
    label: 'Shape families', grades: ['G3', 'G4', 'G5'],
    tiers: function () { return [{ L: QT }, { L: [['squares', 'rectangles'], ['squares', 'rhombuses'], ['rectangles', 'squares'], ['rhombuses', 'squares'], ['quadrilaterals', 'squares']] }, { L: [['squares', 'parallelograms'], ['rectangles', 'parallelograms'], ['rhombuses', 'parallelograms'], ['parallelograms', 'rectangles'], ['parallelograms', 'rhombuses'], ['rectangles', 'rhombuses'], ['rhombuses', 'rectangles'], ['trapezoids', 'parallelograms']] }]; },
    pick: function (r, t) { return { p: pick(r, t.L) }; },
    build: function (v) {
      var a = v.p[0], b = v.p[1], t = (IS[a] || []).indexOf(b) >= 0, why = t ? 'every one has ' + DEF[b] : 'they do not always have ' + DEF[b];
      return { prompt: 'Circle True or False. All ' + a + ' are ' + b + '.', ans: ['1'], choices: G.trueFalse(t, why), steps: [{ text: 'What must ' + b + ' have?', change: b + ': ' + DEF[b], say: 'Think of the rule for ' + b + '.' }, { text: t ? 'All ' + a + ' have that.' : 'Not all ' + a + ' have that.', change: a + ': ' + DEF[a] + '. ' + (t ? 'True' : 'False'), say: t ? 'So the sentence is true.' : 'So the sentence is false.' }], mistake: 'Turned the sentence around.', meta: { max: 0 } };
    }
  });

  // ================================================================ geo_compose
  var sq = [[0, 0], [1, 0], [1, 1], [0, 1]], re = [[0, 0], [2, 0], [2, 1], [0, 1]], rt = [[0, 0], [0, 1], [1, 1]], eq = [[0.5, 0], [1, 0.866], [0, 0.866]], tz = [[0.5, 0], [1.5, 0], [2, 0.866], [0, 0.866]], rl = [[0, 0], [0, 1], [1.8, 1]], th = [[0, 0], [0, 1.6], [1, 1.6]];
  function sh(P, x, y) { return P.map(function (p) { return [p[0] + (x || 0), p[1] + (y || 0)]; }); }
  function fl(P) { return P.map(function (p) { return [-p[0], p[1]]; }); }
  function tn(P) { return P.map(function (p) { return [-p[0], -p[1]]; }); }
  var COMP = [
    { n: 'squares', p: sq, w: [sq, sh(sq, 1)], a: 'rectangle', no: ['circle', 'triangle'], lv: 0 }, { n: 'rectangles', p: re, w: [re, sh(re, 0, 1)], a: 'square', no: ['circle', 'triangle'], lv: 0 }, { n: 'half circles', half: 1, a: 'circle', no: ['square', 'triangle'], lv: 0 },
    { n: 'triangles', p: rt, w: [rt, sh(tn(rt), 1, 1)], a: 'square', no: ['circle', 'hexagon'], lv: 1 }, { n: 'triangles', p: rl, w: [rl, sh(tn(rl), 1.8, 1)], a: 'rectangle', no: ['circle', 'hexagon'], lv: 1 }, { n: 'triangles', p: th, w: [th, fl(th)], a: 'triangle', no: ['circle', 'square'], lv: 1 },
    { n: 'trapezoids', p: tz, w: [tz, sh(tn(tz), 2, 1.732)], a: 'hexagon', no: ['triangle', 'square'], lv: 2 }, { n: 'triangles', p: eq, w: [eq, sh(tn(eq), 1, 1.732)], a: 'rhombus', no: ['hexagon', 'circle'], lv: 2 }];
  reg('geo_compose', {
    label: 'Put 2 shapes together', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function () { return [{ lv: 0 }, { lv: 1 }, { lv: 2 }]; },
    pick: function (r, t) { var L = []; COMP.forEach(function (c, i) { if (c.lv === t.lv) L.push(i); }); var i = pick(r, L); return { i: i, o: pick(r, COMP[i].no), sw: ri(r, 0, 1), c: shuffle(r, [0, 1, 2, 3, 4]).slice(0, 2) }; },
    build: function (v) {
      var m = COMP[v.i], c1 = C[v.c[0]], c2 = C[v.c[1]], b = '', kb, items = v.sw ? [v.o, m.a] : [m.a, v.o], right = v.sw ? 1 : 0;
      var q = '<rect x="386" y="14" width="136" height="122" rx="12" fill="#fff" stroke="' + INK + '" stroke-width="3" stroke-dasharray="10 7"/>', plus = txt(148, 88, '+', { s: 38 }) + txt(346, 88, '=', { s: 38 });
      if (m.half) { var hc = function (x, d, c) { return '<path data-half="' + (d ? 'r' : 'l') + '" d="M' + x + ',22 A52,52 0 0 ' + (d ? 1 : 0) + ' ' + x + ',126 Z" fill="' + c + '" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>'; }; b = hc(94, 0, c1) + hc(214, 1, c2); kb = hc(454, 0, c1) + hc(454, 1, c2); }
      else { var bx = bbox(m.w[0].concat(m.w[1])), k = Math.min(118 / (bx[2] - bx[0]), 104 / (bx[3] - bx[1])), at = function (P, x) { var z = bbox(P); return P.map(function (p) { return [x + (p[0] - (z[0] + z[2]) / 2) * k, 75 + (p[1] - (z[1] + z[3]) / 2) * k]; }); }; b = poly(at(m.w[0], 74), c1, { at: ' data-piece="1"' }) + poly(at(m.w[1], 236), c2, { at: ' data-piece="2"' }); var j = function (P) { return P.map(function (p) { return [454 + (p[0] - (bx[0] + bx[2]) / 2) * k, 75 + (p[1] - (bx[1] + bx[3]) / 2) * k]; }); }; kb = poly(j(m.w[0]), c1, { at: ' data-join="1"' }) + poly(j(m.w[1]), c2, { at: ' data-join="2"' }); }
      return { prompt: 'Circle the shape the 2 ' + m.n + ' make.', picture: svgWrap(536, 150, b + plus + q + txt(454, 92, '?', { s: 48, c: '#8a96a3' }), 'two shapes put together'), ans: ['1'], choices: { style: 'circle', items: items, right: right, why: items.map(function (x) { return x === m.a ? '' : 'the 2 pieces do not make ' + an(x); }) },
        steps: [{ text: 'Move the 2 shapes together.', change: 'the sides touch', say: 'Slide them until 2 sides match.' }, { text: 'Look at the outside of the new shape.', change: 'the 2 ' + m.n + ' make ' + an(m.a), say: 'They make ' + an(m.a) + '.' }], mistake: 'Looked at 1 piece, not at the whole shape.', meta: { max: 0, keyPicture: svgWrap(536, 150, b + plus + q.replace('stroke-dasharray="10 7"', 'stroke="none" opacity="0"').replace('stroke="' + INK + '" ', '') + kb, 'two shapes put together') } };
    }
  });

  // ================================================================ geo_tiles
  // params: s square | triangle
  reg('geo_tiles', {
    label: 'Count the small shapes', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function (P) { return P.s === 'triangle' ? [{ n: [2, 3] }, { n: [4, 6] }, { n: [8, 9] }] : [{ n: [2, 3] }, { n: [4, 5, 6] }, { n: [8, 9, 10, 12] }]; },
    pick: function (r, t, P) { return { n: pick(r, t.n), s: P.s || 'square', c: pick(r, C), f: ri(r, 0, 1) }; },
    build: function (v) {
      var b = '', n = v.n, z = 52, W, H, i, j, RC = { 2: [1, 2], 3: [1, 3], 4: v.f ? [2, 2] : [1, 4], 5: [1, 5], 6: v.f ? [2, 3] : [1, 6], 8: [2, 4], 9: [3, 3], 10: [2, 5], 12: [3, 4] }[n], big;
      if (v.s === 'square') { W = RC[1] * z + 12; H = RC[0] * z + 12; for (i = 0; i < RC[0]; i++) for (j = 0; j < RC[1]; j++) b += poly([[6 + j * z, 6 + i * z], [6 + j * z + z, 6 + i * z], [6 + j * z + z, 6 + i * z + z], [6 + j * z, 6 + i * z + z]], v.c, { w: 3, at: ' data-t="1"' }); big = RC[0] === RC[1] ? 'square' : 'rectangle'; }
      else if (n === 9 || (n === 4 && v.f)) { var k = Math.sqrt(n), e = 150 / k, h = e * 0.866; W = 162; H = 142; big = 'triangle'; for (i = 0; i < k; i++) { var y = 6 + i * h, x = 81 - i * e / 2; for (j = 0; j <= i; j++) { b += poly([[x + j * e, y], [x + j * e + e / 2, y + h], [x + j * e - e / 2, y + h]], v.c, { w: 3, at: ' data-t="1"' }); if (j < i) b += poly([[x + j * e, y], [x + j * e + e, y], [x + j * e + e / 2, y + h]], v.c, { w: 3, at: ' data-t="1"' }); } } }
      else if (n === 3 || n === 6) { var kk = 64; W = n === 3 ? 2 * kk + 12 : 2 * kk + 12; big = n === 3 ? 'trapezoid' : 'hexagon'; var cx = kk + 6, cy = kk * 0.866 + 6; H = (n === 3 ? 1 : 2) * kk * 0.866 + 12; for (i = 0; i < n; i++) { b += poly([[cx, cy], G.pol(cx, cy, kk, i * 60), G.pol(cx, cy, kk, i * 60 + 60)], v.c, { w: 3, at: ' data-t="1"' }); } }
      else { var cols = n / 2 === 1 ? 1 : n === 4 ? 2 : 2, rows = n / 2 / cols, zz = n === 2 ? 110 : 70; W = cols * zz + 12; H = rows * zz + 12; big = cols === rows ? 'square' : 'rectangle'; for (i = 0; i < rows; i++) for (j = 0; j < cols; j++) { var X = 6 + j * zz, Y = 6 + i * zz; b += poly([[X, Y], [X + zz, Y], [X, Y + zz]], v.c, { w: 3, at: ' data-t="1"' }) + poly([[X + zz, Y], [X + zz, Y + zz], [X, Y + zz]], v.c, { w: 3, at: ' data-t="1"' }); } }
      return { prompt: 'Count the ' + v.s + 's in the ' + big + '.', picture: svgWrap(W, Math.round(H), b, 'a shape made of small shapes'), frame: '', ans: [String(n)], steps: [{ text: 'Touch each small ' + v.s + '. Say one number.', change: '1, 2, 3, ...', say: 'Count each one once.' }, { text: 'The last number is how many.', change: String(n), say: 'There are ' + n + ' ' + v.s + 's.' }], mistake: (n + 1) + ': counted the big shape too.', meta: { format: 'number', max: n, picSig: 1 } };
    }
  });

  // ================================================================ geo_grid (teacher check)
  // params: k rect | square
  reg('geo_grid', {
    label: 'Draw on squares', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ lo: 2, hi: 4 }, { lo: 4, hi: 6 }, { lo: 6, hi: 9 }]; },
    pick: function (r, t, P) { var a = ri(r, t.lo, t.hi); if (P.k === 'square') return { a: a > 6 ? ri(r, 5, 6) : a, b: 0, x: ri(r, 0, 2), hi: t.hi }; return { a: t.lo === 2 ? ri(r, 3, 4) : t.lo === 4 ? ri(r, 5, 6) : ri(r, 7, 9), b: t.lo === 2 ? ri(r, 1, 2) : t.lo === 4 ? ri(r, 2, 4) : ri(r, 3, 5), x: ri(r, 0, 1), hi: t.hi }; },
    build: function (v, P) {
      var z = 32, cols = 11, rows = 7, g = '', i, b = v.b || v.a, sqr = !v.b;
      for (i = 0; i <= cols; i++) g += line([4 + i * z, 4], [4 + i * z, 4 + rows * z], { c: '#9aa7b3', w: 1.5 }); for (i = 0; i <= rows; i++) g += line([4, 4 + i * z], [4 + cols * z, 4 + i * z], { c: '#9aa7b3', w: 1.5 });
      var pic = svgWrap(cols * z + 8, rows * z + 8, g, 'squared paper'), x = 4 + (1 + v.x) * z, y = 4 + Math.max(0, Math.floor((rows - b) / 2)) * z, A = sqr ? 'a square, ' + v.a + ' by ' + v.a : 'a rectangle, ' + v.a + ' by ' + b;
      return { prompt: sqr ? 'Draw a square. Each side is ' + v.a + ' squares long.' : 'Draw a rectangle. Make it ' + v.a + ' squares long and ' + b + ' squares wide.', picture: pic, ans: [], steps: [{ text: 'Start on a corner of a square.', change: 'count ' + v.a + ' squares across', say: 'Draw the first side with a ruler.' }, { text: 'Turn a square corner. Count again.', change: 'count ' + b + ' squares down', say: 'Follow the lines on the paper.' }, { text: 'Draw the last 2 sides.', change: A, say: 'Opposite sides are the same length.' }], mistake: 'Counted the lines, not the squares.',
        meta: { check: 'teacher', answerText: A, checkNote: 'Teacher check: ' + A + ', anywhere on the paper.', max: v.a, keyPicture: G.addTo(pic, '<rect data-ans="1" x="' + x + '" y="' + y + '" width="' + v.a * z + '" height="' + b * z + '" fill="none" stroke="' + RED + '" stroke-width="5"/>') } };
    }
  });
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'geometry2d' };
})(typeof window !== 'undefined' ? window : this);
