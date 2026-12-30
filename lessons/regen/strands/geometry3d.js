/* Elementary Math: Regenerate engine, Geometry strand, part 3 of 4: 3D shapes. Needs geometry.js and geometry2d.js.
 * The solids are the lessons' own drawings (a port of solid() in lessons/_kit/defs/_g1_shapes.py): shaded faces, hidden
 * edges dashed, so every edge and vertex is on the picture and can be counted.
 *   geo_solid       name the solid (circle the name, or write it)
 *   geo_solidcount  count faces, edges, vertices (or the straws and clay balls to build it)
 *   geo_solidyn     "Tiny says it has 9 edges." Yes or No, and the number
 *   geo_solidpick   circle the solid the words ask for
 *   geo_facename    the shape of a flat face
 *   geo_cubes       count the cubes in a shape
 *   geo_odd         circle the odd one out (flat shapes or solids)
 * Solvers: geometry3d_test.js (faces, edges and vertices are counted from the drawing).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? (require('./geometry2d.js'), require('../regen.js')) : null);
  if (!Regen || !Regen.geoKit || !Regen.geoKit.drawShape) throw new Error('geometry3d.js: load geometry.js and geometry2d.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, G = Regen.geoKit, reg = G.reg, f1 = G.f1, INK = '#1d2a36', an = G.an, cap = G.cap, RED = G.RED;
  var COL = ['#4f97dd', '#5cb85c', '#f2c418', '#9473d0', '#f28c28', '#e8609a'];

  // ================================================================ the solids
  function hex(c) { return [1, 3, 5].map(function (i) { return parseInt(c.slice(i, i + 2), 16); }); }
  function mixc(c, w) { return '#' + hex(c).map(function (v) { return ('0' + Math.round(v + (255 - v) * w).toString(16)).slice(-2); }).join(''); }
  function dark(c, w) { return '#' + hex(c).map(function (v) { return ('0' + Math.round(v * (1 - w)).toString(16)).slice(-2); }).join(''); }
  function shade(c, t) { return t >= 0.5 ? mixc(c, (t - 0.5) * 0.9) : dark(c, (0.5 - t) * 0.55); }   // t 0 dark to 1 light
  function ring(n, y, r) { var o = []; for (var i = 0; i < n; i++) { var a = Math.PI * 2 * (i + 0.5) / n; o.push([r * Math.cos(a), y, r * Math.sin(a)]); } return o; }
  function range(n, s) { var o = []; for (var i = 0; i < n; i++) o.push((s || 0) + i); return o; }
  function prismOf(n, h, r) { var V = ring(n, -h, r).concat(ring(n, h, r)), F = [range(n), range(n, n)]; for (var i = 0; i < n; i++) F.push([i, (i + 1) % n, n + (i + 1) % n, n + i]); return { V: V, F: F }; }
  function pyrOf(n, h, r) { var V = ring(n, -h, r).concat([[0, h, 0]]), F = [range(n)]; for (var i = 0; i < n; i++) F.push([i, (i + 1) % n, n]); return { V: V, F: F }; }
  function boxOf(a, b, c) { return { V: [[-a, -b, c], [a, -b, c], [a, -b, -c], [-a, -b, -c], [-a, b, c], [a, b, c], [a, b, -c], [-a, b, -c]], F: [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]] }; }
  var POLY = {
    cube: { m: boxOf(1, 1, 1), y: -32, p: 22 }, cuboid: { m: boxOf(1.6, 0.8, 0.9), y: -28, p: 22 }, tall: { m: boxOf(0.8, 1.45, 0.8), y: -32, p: 18 },
    pyramid: { m: { V: [[-1, -1, -1], [1, -1, -1], [1, -1, 1], [-1, -1, 1], [0, 1.05, 0]], F: [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]] }, y: -22, p: 16 },
    tetra: { m: { V: [[-1.05, -0.9, 0.6], [1.05, -0.9, 0.6], [0, -0.9, -1.2], [0, 1, 0]], F: [[0, 1, 2], [0, 1, 3], [1, 2, 3], [2, 0, 3]] }, y: -35, p: 18 },
    prism: { m: { V: [[-1, -0.8, 1.25], [1, -0.8, 1.25], [0, 0.85, 1.25], [-1, -0.8, -1.25], [1, -0.8, -1.25], [0, 0.85, -1.25]], F: [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]] }, y: -40, p: 30 },
    pentprism: { m: prismOf(5, 0.95, 1), y: -10, p: 24 }, hexprism: { m: prismOf(6, 0.9, 1.05), y: -8, p: 24 }, pentpyr: { m: pyrOf(5, 0.95, 1.05), y: -12, p: 20 }, hexpyr: { m: pyrOf(6, 0.95, 1.1), y: -8, p: 20 }
  };
  var CURVED = { sphere: 1, cylinder: 1, cone: 1 };
  var NAME = { cube: 'cube', cuboid: 'rectangular prism', tall: 'rectangular prism', pyramid: 'square-based pyramid', tetra: 'triangular pyramid', prism: 'triangular prism', pentprism: 'pentagonal prism', hexprism: 'hexagonal prism', pentpyr: 'pentagonal pyramid', hexpyr: 'hexagonal pyramid', sphere: 'sphere', cylinder: 'cylinder', cone: 'cone' };
  function proj(v, yaw, pit) { var a = G.rad(yaw), b = G.rad(pit), x = v[0] * Math.cos(a) + v[2] * Math.sin(a), z = -v[0] * Math.sin(a) + v[2] * Math.cos(a); return [x, v[1] * Math.cos(b) - z * Math.sin(b), v[1] * Math.sin(b) + z * Math.cos(b)]; }
  // counts of a kind: faces, edges, vertices (from the model itself)
  function fev(k) { var m = POLY[k].m; return { faces: m.F.length, vertices: m.V.length, edges: m.F.length + m.V.length - 2 }; }
  // the solid centered in a w x h box; o.flat (a cylinder or cone on its side)
  function solid(k, w, h, c, o) {
    o = o || {}; var pad = 8;
    if (CURVED[k]) return curved(k, w, h, c, o);
    var D = POLY[k], V = D.m.V, F = D.m.F, P = V.map(function (v) { return proj(v, o.yaw || D.y, D.p); }), xs = P.map(function (p) { return p[0]; }), ys = P.map(function (p) { return p[1]; }), x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys), s = Math.min((w - 2 * pad) / (x1 - x0), (h - 2 * pad) / (y1 - y0));
    var S = P.map(function (p) { return [w / 2 + (p[0] - (x0 + x1) / 2) * s, h / 2 - (p[1] - (y0 + y1) / 2) * s]; }), L = [-0.35, 0.8, 0.5], n0 = Math.hypot(L[0], L[1], L[2]), vis = [], light = [];
    F.forEach(function (f) {
      var a = P[f[0]], b = P[f[1]], q = P[f[2]], u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], v = [q[0] - a[0], q[1] - a[1], q[2] - a[2]], n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], fc = [0, 0, 0], cc = [0, 0, 0];
      f.forEach(function (i) { for (var j = 0; j < 3; j++) fc[j] += P[i][j] / f.length; }); P.forEach(function (p) { for (var j = 0; j < 3; j++) cc[j] += p[j] / P.length; });
      if (n[0] * (fc[0] - cc[0]) + n[1] * (fc[1] - cc[1]) + n[2] * (fc[2] - cc[2]) < 0) n = n.map(function (t) { return -t; });
      var l = Math.hypot(n[0], n[1], n[2]); vis.push(n[2] / l > 1e-6); light.push(Math.max(0, (n[0] * L[0] + n[1] * L[1] + n[2] * L[2]) / l / n0));
    });
    var E = {}, hid = '', body = '', ord = range(F.length).filter(function (i) { return vis[i]; }).sort(function (a, b) { return light[a] - light[b]; }), tones = { 1: [0.85], 2: [0.35, 0.85], 3: [0.22, 0.55, 0.9] }[ord.length] || ord.map(function (_, j) { return 0.2 + 0.7 * j / (ord.length - 1); });
    F.forEach(function (f, i) { f.forEach(function (p, j) { var q = f[(j + 1) % f.length], key = Math.min(p, q) + '-' + Math.max(p, q); (E[key] = E[key] || []).push(i); }); });
    Object.keys(E).forEach(function (key) { if (E[key].some(function (i) { return vis[i]; })) return; var e = key.split('-').map(Number); hid += '<line data-hid="1" x1="' + f1(S[e[0]][0]) + '" y1="' + f1(S[e[0]][1]) + '" x2="' + f1(S[e[1]][0]) + '" y2="' + f1(S[e[1]][1]) + '" stroke="' + INK + '" stroke-opacity="0.55" stroke-width="2.4" stroke-dasharray="7 6"/>'; });
    ord.forEach(function (i, j) { body += '<polygon data-face="1" points="' + G.pts(F[i].map(function (p) { return S[p]; })) + '" fill="' + shade(c, tones[j]) + '" stroke="' + INK + '" stroke-width="3.2" stroke-linejoin="round"/>'; });
    if (o.dots) S.forEach(function (p) { hid += G.dot(p, 6.5, RED); });
    return body + hid;
  }
  function curved(k, w, h, c, o) {
    var st = 'stroke="' + INK + '" stroke-width="3.2" stroke-linejoin="round"', dash = 'stroke="#7d8790" stroke-width="2.4" stroke-dasharray="7 6" fill="none"', b = '', z = Math.min(w, h) - 16, cx = w / 2, cy = h / 2;
    if (k === 'sphere') {
      var r = z / 2;
      return '<g data-solid="sphere"><circle cx="' + f1(cx) + '" cy="' + f1(cy) + '" r="' + f1(r) + '" fill="' + c + '" ' + st + '/><path d="M' + f1(cx - r * 0.93) + ',' + f1(cy + r * 0.2) + ' A' + f1(r) + ',' + f1(r) + ' 0 0 0 ' + f1(cx + r * 0.2) + ',' + f1(cy + r * 0.95) + ' A' + f1(r * 1.1) + ',' + f1(r * 1.1) + ' 0 0 1 ' + f1(cx - r * 0.93) + ',' + f1(cy + r * 0.2) + ' Z" fill="' + shade(c, 0.05) + '" opacity="0.6"/><ellipse cx="' + f1(cx - r * 0.35) + '" cy="' + f1(cy - r * 0.38) + '" rx="' + f1(r * 0.28) + '" ry="' + f1(r * 0.2) + '" fill="' + mixc(c, 0.6) + '"/></g>';
    }
    var rx = z * (k === 'cone' ? 0.42 : 0.36), ry = rx * (k === 'cone' ? 0.32 : 0.34), hg = z - (k === 'cone' ? ry : 2 * ry), top = cy - z / 2 + (k === 'cone' ? 0 : ry), bot = top + hg;
    var A = function (sw) { return ' A' + f1(rx) + ',' + f1(ry) + ' 0 0 ' + sw + ' '; };
    b = '<path data-back="1" d="M' + f1(cx - rx) + ',' + f1(bot) + A(1) + f1(cx + rx) + ',' + f1(bot) + '" ' + dash + '/>';
    if (k === 'cylinder') b += '<path d="M' + f1(cx - rx) + ',' + f1(top) + ' L' + f1(cx - rx) + ',' + f1(bot) + A(0) + f1(cx + rx) + ',' + f1(bot) + ' L' + f1(cx + rx) + ',' + f1(top) + ' Z" fill="' + c + '" ' + st + '/><rect x="' + f1(cx - rx * 0.7) + '" y="' + f1(top + ry) + '" width="' + f1(rx * 0.22) + '" height="' + f1(hg - ry * 0.4) + '" fill="' + mixc(c, 0.35) + '"/><path d="M' + f1(cx - rx) + ',' + f1(bot) + A(1) + f1(cx + rx) + ',' + f1(bot) + '" ' + dash + '/><ellipse data-flat="1" cx="' + f1(cx) + '" cy="' + f1(top) + '" rx="' + f1(rx) + '" ry="' + f1(ry) + '" fill="' + mixc(c, 0.45) + '" ' + st + '/>';
    else b += '<path d="M' + f1(cx) + ',' + f1(top) + ' L' + f1(cx - rx) + ',' + f1(bot) + A(0) + f1(cx + rx) + ',' + f1(bot) + ' Z" fill="' + c + '" ' + st + '/><path d="M' + f1(cx) + ',' + f1(top + 8) + ' L' + f1(cx - rx * 0.62) + ',' + f1(bot + ry * 0.6) + ' L' + f1(cx - rx * 0.42) + ',' + f1(bot + ry * 0.8) + ' Z" fill="' + mixc(c, 0.35) + '"/><path d="M' + f1(cx - rx) + ',' + f1(bot) + A(1) + f1(cx + rx) + ',' + f1(bot) + '" ' + dash + '/>';
    return '<g data-solid="' + k + '"' + (o.turn ? ' transform="rotate(' + o.turn + ' ' + f1(cx) + ' ' + f1(cy) + ')"' : '') + '>' + b + '</g>';
  }
  G.solid = solid; G.solidName = function (k) { return NAME[k]; };
  function nm(k, P) { return k === 'pyramid' && (P.pyr || ['PK', 'K', 'G1', 'G2'].indexOf(P.grade) >= 0 && P.pyr !== 0) ? 'pyramid' : NAME[k]; }
  var ABOUT = { cube: '6 square faces', cuboid: '6 faces, long and short edges', tall: '6 faces, long and short edges', pyramid: 'a square at the bottom and a point on top', tetra: '4 triangle faces', prism: '2 triangle faces and 3 rectangle faces', pentprism: '2 pentagon faces', hexprism: '2 hexagon faces', pentpyr: 'a pentagon at the bottom and a point on top', hexpyr: 'a hexagon at the bottom and a point on top', sphere: 'round all over, no flat face', cylinder: '2 flat circle faces and 1 curved surface', cone: '1 flat circle face and a point' };

  // ================================================================ geo_solid
  reg('geo_solid', {
    label: 'Name the 3D shape', grades: ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return ['PK', 'K', 'G1'].indexOf(P.grade) >= 0 ? [{ ks: ['cube', 'sphere', 'cone'] }, { ks: ['cylinder', 'cuboid', 'tall'] }, { ks: ['pyramid', 'prism'] }] : [{ ks: ['cube', 'sphere', 'cone', 'cylinder'] }, { ks: ['cuboid', 'tall', 'pyramid'] }, { ks: ['prism', 'tetra', 'hexprism'] }]; },
    pick: function (r, t, P) { var k = pick(r, t.ks), pool = ['cube', 'sphere', 'cone', 'cylinder', 'cuboid', 'pyramid'].concat(t.ks.indexOf('prism') >= 0 ? ['prism', 'prism'] : []).filter(function (x) { return NAME[x] !== NAME[k] && !(k === 'cube' && x === 'cuboid'); }), o = shuffle(r, pool).filter(function (x, i, a) { return a.indexOf(x) === i; }).slice(0, P.two ? 1 : 2); return { k: k, c: pick(r, COL), o: shuffle(r, [k].concat(o)) }; },
    build: function (v, P) {
      var N = nm(v.k, P), ans = N, out = { prompt: 'Circle the name of the shape.', picture: svgWrap(220, 200, solid(v.k, 220, 200, v.c), 'a 3D shape'), ans: ['1'], mistake: 'Did not look at the faces: flat or curved?', meta: { max: 0, picSig: 1 },
        steps: [{ text: CURVED[v.k] ? 'Look for a curved surface.' : 'Look at the flat faces.', change: ABOUT[v.k], say: 'Flat faces can stack. Curved surfaces can roll.' }, { text: 'Name the shape.', change: 'It is ' + an(ans), say: 'It is ' + an(ans) + '.' }] };
      if (P.form === 'line') { out.prompt = 'Write the name of the shape.'; out.line = v.k === 'pyramid' ? [N, N === 'pyramid' ? 'square-based pyramid' : 'square pyramid'] : v.k === 'tetra' ? [N, 'triangle-based pyramid'] : [N]; }
      else { var it = v.o.map(function (x) { return nm(x, P); }), i = v.o.indexOf(v.k); out.choices = G.words(P, it, i, v.o.map(function (x) { return x === v.k ? '' : an(nm(x, P)) + ' has ' + (x === 'sphere' ? 'no flat face' : ABOUT[x]); })); }
      return out;
    }
  });

  // ================================================================ geo_solidcount
  // params: what: list of faces, edges, vertices; build 1 (straws and clay balls)
  var UNITW = { faces: 'faces', edges: 'edges', vertices: 'vertices' };
  var HOWC = { faces: ['Count the faces you see. Then the hidden ones.', 'A face is a flat side of the shape.'], edges: ['Count the edges. Count the dashed ones too.', 'An edge is where 2 faces meet. Dashed edges are at the back.'], vertices: ['Count the vertices. Count the hidden one too.', 'A vertex is a corner where edges meet.'] };
  reg('geo_solidcount', {
    label: 'Faces, edges and vertices', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ ks: ['tetra', 'pyramid'] }, { ks: ['cube', 'cuboid', 'tall', 'prism'] }, { ks: ['pentprism', 'hexprism', 'hexpyr', 'pentpyr'] }]; },
    pick: function (r, t) { return { k: pick(r, t.ks), c: pick(r, COL) }; },
    build: function (v, P) {
      var n = fev(v.k), W = P.build ? ['edges', 'vertices'] : P.what || ['faces', 'edges', 'vertices'], lab = P.build ? { edges: 'straws', vertices: 'clay balls' } : UNITW, N = nm(v.k, Object.assign({}, P, { pyr: 0 })), pic = svgWrap(240, 210, solid(v.k, 240, 210, v.c), 'a 3D shape');
      return { prompt: P.build ? 'Count the straws and the clay balls to build this shape.' : W.length === 1 ? 'How many ' + W[0] + ' does the ' + N + ' have?' : 'Count the ' + G.setName(range(W.length), W) + '.', picture: pic, frame: W.map(function (w) { return '[] ' + lab[w]; }).join(W.length > 2 ? '\n' : '   '), ans: W.map(function (w) { return String(n[w]); }), join: ', ',
        meta: { format: 'number', max: Math.max.apply(null, W.map(function (w) { return n[w]; })), picSig: 1, keyPicture: W.indexOf('vertices') >= 0 ? svgWrap(240, 210, solid(v.k, 240, 210, v.c, { dots: 1 }), 'a 3D shape') : null },
        steps: (W.length === 1 ? [{ text: 'Find the ' + W[0] + ' on the shape.', change: N, say: HOWC[W[0]][1] }] : []).concat(W.map(function (w) { return P.build ? { text: w === 'edges' ? 'Each edge is a straw. Count the edges.' : 'Each vertex is a ball. Count the vertices.', change: n[w] + ' ' + lab[w], say: HOWC[w][1] } : { text: HOWC[w][0], change: n[w] + ' ' + w, say: W.length === 1 ? 'There are ' + n[w] + ' ' + w + '.' : HOWC[w][1] }; })),
        mistake: 'Did not count the hidden ' + (P.build ? 'edges' : W[0]) + ' at the back.' };
    }
  });

  // ================================================================ geo_solidyn
  // params: w faces | edges | vertices
  reg('geo_solidyn', {
    label: 'Is the count right?', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ ks: ['tetra', 'pyramid'] }, { ks: ['cube', 'cuboid', 'tall', 'prism'] }, { ks: ['pentprism', 'hexprism', 'hexpyr', 'pentpyr'] }]; },
    pick: function (r, t) { return { k: pick(r, t.ks), c: pick(r, COL), yes: ri(r, 0, 2) === 0 ? 1 : 0, off: pick(r, [1, 2]) }; },
    build: function (v, P) {
      var w = P.w || 'edges', n = fev(v.k)[w], claim = v.yes ? n : n - v.off, N = nm(v.k, Object.assign({}, P, { pyr: 0 }));
      return { prompt: 'Tiny says it has ' + claim + ' ' + w + '. Is Tiny right?', picture: svgWrap(240, 200, solid(v.k, 240, 200, v.c), 'a 3D shape'), frame: 'It has [] ' + w + '.', ans: [String(n)], leak: 'joined',
        choices: { style: 'circle', boxes: true, items: ['Yes', 'No'], right: v.yes ? 0 : 1, why: v.yes ? ['', 'the count is right: ' + n] : ['the hidden ' + w + ' are missed', ''] },
        steps: [{ text: HOWC[w][0], change: n + ' ' + w, say: HOWC[w][1] }, { text: 'Compare the 2 numbers.', change: (v.yes ? 'Yes: ' : 'No: ') + an(N) + ' has ' + n + ' ' + w, say: v.yes ? 'The numbers match. Yes.' : 'The numbers do not match. No.' }], mistake: 'Counted only the ' + w + ' in front.', meta: { format: 'number', max: n, picSig: 1 } };
    }
  });

  // ================================================================ geo_solidpick
  var FL = ['circle', 'square', 'triangle', 'hexagon', 'rectangle'];
  function tgt(ks, no, why) { return { ks: ks, no: no, why: why }; }
  var ROLL = ['sphere', 'cylinder', 'cone'], FLAT = ['cube', 'cuboid', 'pyramid', 'prism'];
  var T3 = {
    'cube': tgt(['cube'], [['sphere', 'cone', 'cylinder'], ['cylinder', 'cuboid', 'sphere'], ['cuboid', 'pyramid', 'tall']]), 'sphere': tgt(['sphere'], [['cube', 'cuboid', 'pyramid'], ['cone', 'cube', 'cylinder'], ['f-circle', 'cylinder', 'cone']]),
    'cylinder': tgt(['cylinder'], [['cube', 'pyramid', 'sphere'], ['sphere', 'cone', 'cube'], ['cone', 'tall', 'hexprism']]), 'cone': tgt(['cone'], [['cube', 'sphere', 'cuboid'], ['cylinder', 'cube', 'sphere'], ['pyramid', 'cylinder', 'f-triangle']]),
    'pyramid': tgt(['pyramid'], [['cube', 'sphere', 'cylinder'], ['cone', 'cuboid', 'cube'], ['cone', 'prism', 'f-triangle']]), 'rectangular prism': tgt(['cuboid', 'tall'], [['sphere', 'cone', 'pyramid'], ['cylinder', 'cube', 'pyramid'], ['cube', 'prism', 'f-rectangle']]),
    'shape that rolls': tgt(ROLL, [['cube', 'cuboid', 'pyramid'], ['tall', 'cube', 'pyramid'], ['prism', 'hexprism', 'tall']], 'it has only flat faces'), 'shape that stacks': tgt(['cube', 'cuboid', 'cylinder'], [['sphere', 'sphere', 'cone'], ['cone', 'sphere', 'pyramid'], ['cone', 'pyramid', 'sphere']], 'it has no flat top'),
    'shape with a curved surface': tgt(ROLL, [['cube', 'cuboid', 'pyramid'], ['tall', 'pyramid', 'cube'], ['prism', 'hexprism', 'tetra']], 'it has only flat faces'), 'shape with only flat faces': tgt(FLAT, [ROLL, ['cone', 'cylinder', 'sphere'], ['cylinder', 'cone', 'sphere']], 'it has a curved surface'),
    '3D shape': tgt(['cube', 'sphere', 'cylinder', 'cone', 'pyramid'], [['f-circle', 'f-square', 'f-triangle'], ['f-hexagon', 'f-rectangle', 'f-circle'], ['f-square', 'f-circle', 'f-triangle']], 'it is flat'), '2D shape': tgt(['f-circle', 'f-square', 'f-triangle', 'f-hexagon'], [['cube', 'sphere', 'cone'], ['pyramid', 'cylinder', 'cuboid'], ['sphere', 'cube', 'cone']], 'it is not flat')
  };
  function cell3(k, c, lv, w, h) { return /^f-/.test(k) ? '<g data-flat2="1">' + G.drawShape({ k: k.slice(2), v: 0, t: 0, c: c }, w, h) + '</g>' : solid(k, w, h, c, { turn: lv === 2 && (k === 'cylinder' || k === 'cone') ? 90 : lv === 1 && k === 'cone' ? 0 : 0 }); }
  function name3(k, P) { return /^f-/.test(k) ? k.slice(2) : nm(k, P); }
  var HOW3 = { 'shape that rolls': 'A curved surface can roll.', 'shape that stacks': 'It needs a flat top and a flat bottom.', 'shape with a curved surface': 'A curved surface is round, not flat.', 'shape with only flat faces': 'Every face must be flat.', '3D shape': 'You can hold a 3D shape. It is not flat.', '2D shape': 'A 2D shape is flat.' };
  reg('geo_solidpick', {
    label: 'Circle the 3D shape', grades: ['PK', 'K', 'G1', 'G2', 'G3', 'G4'],
    tiers: function () { return [{ lv: 0 }, { lv: 1 }, { lv: 2 }]; },
    pick: function (r, t, P) {
      var T = T3[P.t || 'cube'], n = P.n || (P.all ? 4 : 3), m = P.all ? 2 : 1, ord = shuffle(r, range(n)), right = ord.slice(0, m).sort(), ks = shuffle(r, T.ks), a = 0, b = 0, cs = shuffle(r, COL);
      return { right: right, lv: t.lv, cells: range(n).map(function (i) { return { k: right.indexOf(i) >= 0 ? ks[a++ % ks.length] : T.no[t.lv][b++ % 3], c: cs[i % 6] }; }) };
    },
    build: function (v, P) {
      var t = P.t || 'cube', T = T3[t], n = v.cells.length, letters = P.letters == null ? P.grade !== 'PK' : P.letters, names = letters ? 'ABCDEF'.slice(0, n).split('') : v.cells.map(function (c, i) { return 'the ' + name3(c.k, P) + ' (' + G.PLACE_N[n][i] + ')'; });
      var C = G.cells(v.cells.map(function (c) { return cell3(c.k, c.c, v.lv, 120, 110); }), { letters: letters, w: 120, h: 110, label: 'shapes to circle' }), many = v.right.length > 1, wh = v.cells.map(function (c, i) { return v.right.indexOf(i) >= 0 ? '' : T.why || 'it is ' + an(name3(c.k, P)); }), ans = G.setName(v.right, names), pl = /^shape/.test(t) ? t.replace('shape', 'shapes').replace('rolls', 'roll').replace('stacks', 'stack') : t + 's';
      return { prompt: many ? 'Circle all the ' + pl + '.' : 'Circle the ' + t + '.', picture: C.pic, ans: ['1'], choices: G.pictureChoices(n, v.right, names, wh), mistake: 'Looked at the color, not at the faces.', meta: { max: 0, keyPicture: C.key(v.right) },
        steps: [{ text: HOW3[t] || 'Look for ' + ABOUT[T.ks[0]] + '.', change: 'look at each one', say: HOW3[t] || cap(an(t)) + ' has ' + (t === 'sphere' ? 'no flat face. It is round all over.' : ABOUT[T.ks[0]] + '.') }, { text: 'Leave out the ones that do not fit.', change: wh.map(function (x, i) { return x ? (letters ? names[i] + ': ' : '') + x : ''; }).filter(Boolean).slice(0, 2).join('; '), say: 'Say why each one does not fit.' }, { text: many ? 'Circle every one that fits.' : 'Circle the one that fits.', change: ans, say: 'Circle ' + ans + '.' }] };
    }
  });

  // ================================================================ geo_facename
  var FACE = { cube: ['square'], cylinder: ['circle'], cone: ['circle'], cuboid: ['rectangle'], tall: ['rectangle'], tetra: ['triangle'], hexpyr: ['hexagon'], pentpyr: ['pentagon'] };
  reg('geo_facename', {
    label: 'The shape of a face', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function () { return [{ ks: ['cube', 'cylinder'] }, { ks: ['cone', 'cuboid', 'tall'] }, { ks: ['tetra', 'hexpyr', 'pentpyr'] }]; },
    pick: function (r, t) { var k = pick(r, t.ks), a = FACE[k][0], o = pick(r, ['circle', 'square', 'triangle', 'rectangle'].filter(function (x) { return x !== a && !(a === 'rectangle' && x === 'square') && !(k === 'hexpyr' || k === 'pentpyr' ? x === 'triangle' : 0); })); return { k: k, c: pick(r, COL), it: ri(r, 0, 1) ? [a, o] : [o, a] }; },
    build: function (v, P) {
      var a = FACE[v.k][0], i = v.it.indexOf(a), bot = { cylinder: 'on the end of the cylinder', cone: 'at the bottom of the cone', hexpyr: 'at the bottom of the pyramid', pentpyr: 'at the bottom of the pyramid', cube: 'on the cube', cuboid: 'on the front of the rectangular prism', tall: 'on the front of the rectangular prism', tetra: 'on the front of the pyramid' }[v.k];
      return { prompt: 'Circle the flat shape ' + bot + '.', picture: svgWrap(220, 190, solid(v.k, 220, 190, v.c), 'a 3D shape'), ans: ['1'], choices: { style: 'circle', items: v.it, right: i, why: v.it.map(function (x) { return x === a ? '' : 'the face is not ' + an(x); }) }, mistake: 'Named the 3D shape, not its face.', meta: { max: 0 },
        steps: [{ text: 'Find the flat face.', change: bot, say: 'A face is flat. Touch it.' }, { text: 'What shape is the face?', change: a, say: 'The face is ' + an(a) + '.' }] };
    }
  });

  // ================================================================ geo_cubes: count the cubes (every cube is seen)
  function cubeAt(x, y, z, s, c) { var X = function (a, b, d) { return [120 + (a - b) * s * 0.866, 0 + (a + b) * s * 0.5 - d * s]; }, f = function (P, t) { return '<polygon points="' + G.pts(P) + '" fill="' + shade(c, t) + '" stroke="' + INK + '" stroke-width="2.6" stroke-linejoin="round"' + (t > 0.8 ? ' data-top="1"' : '') + '/>'; };
    return f([X(x, y, z + 1), X(x + 1, y, z + 1), X(x + 1, y + 1, z + 1), X(x, y + 1, z + 1)], 0.95) + f([X(x, y + 1, z + 1), X(x + 1, y + 1, z + 1), X(x + 1, y + 1, z), X(x, y + 1, z)], 0.55) + f([X(x + 1, y, z + 1), X(x + 1, y + 1, z + 1), X(x + 1, y + 1, z), X(x + 1, y, z)], 0.2); }
  reg('geo_cubes', {
    label: 'Count the cubes', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function () { return [{ n: [2, 4], l: 1 }, { n: [5, 7], l: 1 }, { n: [8, 11], l: 1 }]; },
    pick: function (r, t) {   // a second layer only at the front left corner (or on a single row), so no cube is hidden
      return G.tryPick('geo_cubes', function () { var a = ri(r, 1, 4), b = ri(r, 1, 3), up = ri(r, 0, 2), H = [], n = 0, x, y; for (x = 0; x < a; x++) for (y = 0; y < b; y++) { var h = 1; H.push([x, y, h]); n += h; } H.forEach(function (q) { if (q[1] === b - 1 && q[0] < (b > 1 ? Math.min(up, 1) : up)) { q[2]++; n++; } }); return n >= t.n[0] && n <= t.n[1] && { H: H, n: n, c: pick(r, COL) }; });
    },
    build: function (v) {
      var s = 40, L = [], b; v.H.forEach(function (q) { for (var z = 0; z < q[2]; z++) L.push([q[0], q[1], z]); }); L.sort(function (p, q) { return (p[0] + p[1] + p[2]) - (q[0] + q[1] + q[2]) || p[2] - q[2]; });
      b = L.map(function (q) { return '<g data-cube="1">' + cubeAt(q[0], q[1], q[2], s, v.c) + '</g>'; }).join('');
      var mx = Math.max.apply(null, v.H.map(function (q) { return q[0]; })) + 1, my = Math.max.apply(null, v.H.map(function (q) { return q[1]; })) + 1, mz = Math.max.apply(null, v.H.map(function (q) { return q[2]; }));
      var x0 = 120 - my * s * 0.866 - 6, W = (mx + my) * s * 0.866 + 12, y0 = -mz * s - 6, Hh = (mx + my) * s * 0.5 + mz * s + 12;
      return { prompt: 'Count the cubes.', picture: svgWrap(Math.round(W), Math.round(Hh), '<g transform="translate(' + f1(-x0) + ',' + f1(-y0) + ')">' + b + '</g>', 'cubes'), frame: '[] cubes', ans: [String(v.n)], meta: { format: 'number', max: v.n, picSig: 1 }, mistake: (v.n + 1) + ': counted a cube twice.',
        steps: [{ text: 'Touch each cube. Say one number.', change: '1, 2, 3, ...', say: 'Count row by row, so you do not miss one.' }, { text: 'Count the cubes on top too.', change: v.n + ' cubes', say: 'There are ' + v.n + ' cubes.' }] };
    }
  });

  // ================================================================ geo_odd
  // params: d 2 (flat shapes) | 3 (solids) | m (1 of the other dimension); word (names the odd one)
  reg('geo_odd', {
    label: 'Odd one out', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function (P) { return [{ lv: 0 }, { lv: 1 }, { lv: 2 }]; },
    pick: function (r, t, P) {
      var d = P.d || 3, S2 = [[['circle', 'square'], ['triangle', 'circle'], ['square', 'circle'], ['circle', 'triangle']], [['triangle', 'square'], ['square', 'triangle'], ['rectangle', 'triangle'], ['triangle', 'rectangle']], [['pentagon', 'hexagon'], ['square', 'rectangle'], ['hexagon', 'pentagon'], ['rectangle', 'square']]][t.lv], S3 = [[['cube', 'sphere'], ['sphere', 'cube'], ['cube', 'cone'], ['sphere', 'cone']], [['cylinder', 'cone'], ['cone', 'cylinder'], ['cuboid', 'cylinder'], ['cylinder', 'cuboid']], [['cuboid', 'cube'], ['cone', 'pyramid'], ['pyramid', 'cone'], ['cube', 'cuboid']]][t.lv], p;
      if (d === 'm') { var a = pick(r, [['f-circle', 'sphere'], ['f-square', 'cube'], ['f-triangle', 'cone'], ['cube', 'f-square'], ['sphere', 'f-circle'], ['cone', 'f-triangle']]); p = a; } else p = pick(r, d === 2 ? S2 : S3).map(function (x) { return d === 2 ? 'f-' + x : x; });
      var three = t.lv === 0 || d !== 'm' ? [p[0], p[0], p[0]] : /^f-/.test(p[0]) ? shuffle(r, ['f-circle', 'f-square', 'f-triangle', 'f-hexagon']).slice(0, 3) : shuffle(r, ['cube', 'sphere', 'cone', 'cylinder', 'pyramid']).slice(0, 3);
      return { p: p, three: three, d: d, at: ri(r, 0, 3), cs: t.lv === 0 ? Array(4).fill(pick(r, COL)) : shuffle(r, COL).slice(0, 4), t: shuffle(r, [0, 20, 35, 50]), lv: t.lv };
    },
    build: function (v, P) {
      var j = 0, ks = range(4).map(function (i) { return i === v.at ? v.p[1] : v.three[j++]; }), letters = P.letters == null ? P.grade !== 'PK' : P.letters, C = G.cells(ks.map(function (k, i) { return /^f-/.test(k) && v.d === 2 ? '<g data-flat2="1">' + G.drawShape({ k: k.slice(2), v: 0, t: v.lv ? v.t[i] : 0, c: v.cs[i] }, 112, 106) + '</g>' : cell3(k, v.cs[i], 0, 112, 106); }), { letters: letters, w: 112, h: 106, gap: 14, label: 'four shapes' });
      var names = letters ? ['A', 'B', 'C', 'D'] : ks.map(function (k, i) { return 'the ' + name3(k, P) + ' (' + G.PLACE_N[4][i] + ')'; }), odd = name3(v.p[1], P), rest = v.d === 'm' ? (/^f-/.test(v.p[0]) ? 'flat shapes' : '3D shapes') : name3(v.p[0], P) + 's', why = v.d === 'm' ? (/^f-/.test(v.p[1]) ? 'it is flat' : 'it is a 3D shape') : 'it is ' + an(odd);
      return { prompt: 'Circle the odd one out.', picture: C.pic, ans: ['1'], choices: G.pictureChoices(4, [v.at], names, ks.map(function () { return 'it goes with the ' + rest; })), mistake: 'Looked at the color, not at the shape.', meta: { max: 0, keyPicture: C.key([v.at]) },
        steps: [{ text: 'Find 3 that go together.', change: '3 ' + rest, say: 'What is the same about 3 of them?' }, { text: 'Circle the one that is different.', change: names[v.at] + ': ' + why, say: 'It does not go with the others, because ' + why + '.' }] };
    }
  });
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'geometry3d' };
})(typeof window !== 'undefined' ? window : this);
