/* shapes3d: the stock 2D and 3D shape library and the shape counting Steps (M10, Tim 8 Dec).
   One shared file: each shape is drawn from its own named vertices, edges and faces (3D shapes in one fixed view, hidden
   edges dashed), so Steps, slides, papers and assessments can draw it and light one edge, face or vertex at a time.
     AwsajShapes.lib            the shapes, by name: {dim, name, ...}
     AwsajShapes.find(text)     the shape a problem names ("triangular prism", "cube", "hexagon"), or null
     AwsajShapes.parts(name)    the drawn parts: {edges, faces, vertices (3D) | sides, corners (2D)}, each a list of
                                {d (SVG path), area, hidden, label, at [x, y]}, plus the outline and the view size
     AwsajShapes.model(src)     the Steps model for "How many edges / faces / vertices / sides / corners": a solid's parts
                                lit group by group (top 4 + bottom 4 + sides 4), a 2D or round shape's one per Next, hidden parts
                                (dashed) counted last in their group, the total in the answer box and
                                a Why that fits the shape ("a triangular prism has 3 + 3 + 3 = 9 edges"); null when the problem
                                is not a single count of one named shape, or when the count does not match the answer key
     AwsajShapes.draw(m, st, H) the SVG for step st.k (H: the Steps colors C and the tag() helper)
   Used by lessons/player/probsteps.js (buildModel0 and the draw switch). */
(function () {
  'use strict';
  if (window.AwsajShapes) return;
  const R2 = Math.PI / 180;
  const NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
  const POLY = { 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' };

  /* ---------------------------------------------------------------- 3D: vertices, faces; edges come from the faces */
  const ngon = (n, r, rot) => Array.from({ length: n }, (_, i) => { const a = (rot + i * 360 / n) * R2; return [r * Math.cos(a), r * Math.sin(a)]; });
  function prism(n, base, H, lying) {
    // base: points [u, v]; vertical prism: base in the x z plane at y = 0 and y = H; lying (triangular prism): ends at x = +- H/2
    const P = lying ? base.map(([u, v]) => [-H / 2, v, u]).concat(base.map(([u, v]) => [H / 2, v, u]))
      : base.map(([u, v]) => [u, 0, v]).concat(base.map(([u, v]) => [u, H, v]));
    const F = [{ v: base.map((_, i) => i), name: lying ? 'end' : 'bottom' }, { v: base.map((_, i) => n + i), name: lying ? 'end' : 'top' }];
    for (let i = 0; i < n; i++) F.push({ v: [i, (i + 1) % n, n + (i + 1) % n, n + i], name: lying ? 'rectangle' : 'side' });
    const grp = (a, b) => (a < n && b < n) ? (lying ? 'end' : 'bottom') : (a >= n && b >= n) ? (lying ? 'end' : 'top') : (lying ? 'long' : 'side');
    return { P, F, grp };
  }
  function pyramid(n, base, H) {
    const P = base.map(([u, v]) => [u, 0, v]).concat([[0, H, 0]]);
    const F = [{ v: base.map((_, i) => i), name: 'base' }];
    for (let i = 0; i < n; i++) F.push({ v: [i, (i + 1) % n, n], name: 'triangle' });
    return { P, F, grp: (a, b) => (a < n && b < n) ? 'base' : 'slant' };
  }
  const box = (w, h, d) => prism(4, [[-w / 2, d / 2], [w / 2, d / 2], [w / 2, -d / 2], [-w / 2, -d / 2]], h);

  /* the library: name, words that name it, how it is built, and its Why lines */
  const LIB = {
    'cube': { dim: 3, words: ['cube', 'cubes'], build: () => box(1.2, 1.2, 1.2), n: 4, kind: 'prism', base: 'square' },
    'cuboid': { dim: 3, words: ['cuboid', 'cuboids', 'rectangular prism', 'rectangular prisms', 'rectangular box'], build: () => box(1.9, 1, 1), n: 4, kind: 'prism', base: 'rectangle' },
    'triangular prism': { dim: 3, words: ['triangular prism', 'triangular prisms'], build: () => prism(3, [[-0.65, 0], [0.65, 0], [0, 1.05]], 2, true), n: 3, kind: 'prism', base: 'triangle', lying: true },
    'pentagonal prism': { dim: 3, words: ['pentagonal prism', 'pentagonal prisms'], build: () => prism(5, ngon(5, 0.75, 90), 1.3), n: 5, kind: 'prism', base: 'pentagon' },
    'hexagonal prism': { dim: 3, words: ['hexagonal prism', 'hexagonal prisms'], build: () => prism(6, ngon(6, 0.75, 90), 1.3), n: 6, kind: 'prism', base: 'hexagon' },
    'square pyramid': { dim: 3, words: ['square pyramid', 'square-based pyramid', 'square based pyramid', 'square pyramids'], build: () => pyramid(4, ngon(4, 0.95, 45), 1.4), n: 4, kind: 'pyramid', base: 'square' },
    'triangular pyramid': { dim: 3, words: ['triangular pyramid', 'triangle-based pyramid', 'triangle based pyramid', 'tetrahedron', 'triangular pyramids'], build: () => pyramid(3, ngon(3, 0.95, 90), 1.35), n: 3, kind: 'pyramid', base: 'triangle' },
    'pentagonal pyramid': { dim: 3, words: ['pentagonal pyramid'], build: () => pyramid(5, ngon(5, 0.95, 90), 1.4), n: 5, kind: 'pyramid', base: 'pentagon' },
    'cylinder': { dim: 3, words: ['cylinder', 'cylinders'], kind: 'round' },
    'cone': { dim: 3, words: ['cone', 'cones'], kind: 'round' },
    'sphere': { dim: 3, words: ['sphere', 'spheres'], kind: 'round' },
    'triangle': { dim: 2, words: ['triangle', 'triangles'], pts: () => [[0, -1], [1.05, 0.75], [-1.05, 0.75]] },
    'square': { dim: 2, words: ['square', 'squares'], pts: () => [[-1, -1], [1, -1], [1, 1], [-1, 1]] },
    'rectangle': { dim: 2, words: ['rectangle', 'rectangles', 'oblong'], pts: () => [[-1.5, -0.85], [1.5, -0.85], [1.5, 0.85], [-1.5, 0.85]] },
    'rhombus': { dim: 2, words: ['rhombus'], pts: () => [[0, -1.1], [0.8, 0], [0, 1.1], [-0.8, 0]] },
    'parallelogram': { dim: 2, words: ['parallelogram'], pts: () => [[-0.9, -0.8], [1.6, -0.8], [0.9, 0.8], [-1.6, 0.8]] },
    'trapezoid': { dim: 2, words: ['trapezoid', 'trapezium'], pts: () => [[-0.8, -0.8], [0.8, -0.8], [1.5, 0.8], [-1.5, 0.8]] },
    'kite': { dim: 2, words: ['kite'], pts: () => [[0, -1.2], [0.85, -0.3], [0, 1.2], [-0.85, -0.3]] },
    'quadrilateral': { dim: 2, words: ['quadrilateral'], pts: () => [[-1.1, -0.7], [0.9, -1], [1.3, 0.8], [-0.8, 0.9]] },
    'pentagon': { dim: 2, words: ['pentagon', 'pentagons'], pts: () => ngon(5, 1.1, -90) },
    'hexagon': { dim: 2, words: ['hexagon', 'hexagons'], pts: () => ngon(6, 1.1, 0) },
    'heptagon': { dim: 2, words: ['heptagon'], pts: () => ngon(7, 1.1, -90) },
    'octagon': { dim: 2, words: ['octagon', 'octagons'], pts: () => ngon(8, 1.1, 22.5) },
    'circle': { dim: 2, words: ['circle', 'circles'], round: true },
    'semicircle': { dim: 2, words: ['semicircle', 'semi-circle', 'half circle'], round: true }
  };
  Object.keys(LIB).forEach(k => { LIB[k].name = k; });

  /* the view: turned 30 degrees, tipped 20 degrees so the top shows; x right, y up */
  const YAW = -32 * R2, PITCH = 22 * R2;   // the same view as the 3D shapes tool (tk/shapes3d.js)
  const view = ([x, y, z]) => { const x1 = x * Math.cos(YAW) + z * Math.sin(YAW), z1 = -x * Math.sin(YAW) + z * Math.cos(YAW);
    return [x1, y * Math.cos(PITCH) - z1 * Math.sin(PITCH), y * Math.sin(PITCH) + z1 * Math.cos(PITCH)]; };
  const sub = (a, b) => a.map((v, i) => v - b[i]), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], mean = L => L[0].map((_, i) => L.reduce((s, p) => s + p[i], 0) / L.length);
  const f1 = v => v.toFixed(1);
  const pathOf = pts => 'M' + pts.map(p => f1(p[0]) + ',' + f1(p[1])).join(' L') + ' Z';

  // fit points (screen y down) into a box W x H with a margin; returns the mapper
  function fitter(pts, W, H, m) {
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    const k = Math.min((W - 2 * m) / (x1 - x0 || 1), (H - 2 * m) / (y1 - y0 || 1)), ox = (W - (x1 - x0) * k) / 2, oy = (H - (y1 - y0) * k) / 2;
    return p => [ox + (p[0] - x0) * k, oy + (p[1] - y0) * k];
  }
  // a tag place: from the point, outward from the middle of the shape
  const away = (p, c, d) => { const dx = p[0] - c[0], dy = p[1] - c[1], L = Math.hypot(dx, dy) || 1; return [p[0] + dx / L * d, p[1] + dy / L * d]; };

  const W0 = 640, H0 = 480, M0 = 70;
  const cache = {};
  function parts(name) {
    if (cache[name]) return cache[name];
    const s = LIB[name]; if (!s) return null;
    let out;
    if (s.dim === 3 && s.build) out = polyParts(s);
    else if (s.dim === 3) out = roundParts(s);
    else out = flatParts(s);
    out.shape = s; if (window.AwsajTools3d || s.dim === 2) cache[name] = out; return out;
  }
  // the shape from the shared 3D library (tools3d.js, the 3D shapes touch tool's own solids), so the Steps and the tool show
  // the same shape (Tim, 11 Dec: one library); a shape it does not have (pentagonal prism, pentagonal pyramid) is built here
  function fromTool(s) {
    const T3 = window.AwsajTools3d; if (!T3 || !T3.solid) return null;
    let m = null; try { m = T3.solid(s.name === 'cuboid' ? 'cuboid' : s.name); } catch (e) { m = null; }
    if (!m || m.sphere || !m.V || !m.V.length || m.F.some(f => f.flat === false)) return null;
    const P = m.V, ys = P.map(p => p[1]), xs = P.map(p => p[0]), y0 = Math.min(...ys), y1 = Math.max(...ys), x0 = Math.min(...xs), x1 = Math.max(...xs);
    const lying = s.name === 'triangular prism', pyr = s.kind === 'pyramid', eq = (a, b) => Math.abs(a - b) < 1e-6;
    const grp = (a, b) => { const A = P[a], B = P[b];
      if (pyr) return eq(A[1], y0) && eq(B[1], y0) ? 'base' : 'slant';
      if (lying) return eq(A[0], B[0]) ? 'end' : 'long';
      return eq(A[1], B[1]) ? (eq(A[1], y1) ? 'top' : 'bottom') : 'side'; };
    const F = m.F.map(f => { const v = f.v, ally = v.every(i => eq(P[i][1], P[v[0]][1])), allx = v.every(i => eq(P[i][0], P[v[0]][0]));
      const name = pyr ? (ally ? 'base' : 'triangle') : lying ? (allx ? 'end' : 'rectangle') : ally ? (eq(P[v[0]][1], y1) ? 'top' : 'bottom') : 'side';
      return { v, name }; });
    void x0; void x1;
    return { P, F, grp, color: m.color };
  }
  function polyParts(s) {
    // a hexagonal prism is turned a little more: in the shared view its back edges are right behind its front edges
    const g = fromTool(s) || s.build(), tn = s.name === 'hexagonal prism' ? 15 * R2 : 0;
    const P3 = tn ? g.P.map(([x, y, z]) => [x * Math.cos(tn) + z * Math.sin(tn), y, z * Math.cos(tn) - x * Math.sin(tn)]) : g.P, C3 = mean(P3);
    // outward normals, seen from the front (+z after the view)
    const faces = g.F.map(f => { const p = f.v.map(i => P3[i]); let n = cross(sub(p[1], p[0]), sub(p[2], p[0]));
      if (dot(n, sub(mean(p), C3)) < 0) n = n.map(x => -x);
      const nv = sub(view(n), view([0, 0, 0])); return { v: f.v, name: f.name, front: nv[2] > 1e-6 }; });
    const scr0 = P3.map(p => { const v = view(p); return [v[0], -v[1]]; });
    const fit = fitter(scr0, W0, H0, M0), S = scr0.map(fit), mid = mean(S);
    const ek = {}, edges = [];
    faces.forEach((f, fi) => f.v.forEach((a, i) => { const b = f.v[(i + 1) % f.v.length], key = Math.min(a, b) + '-' + Math.max(a, b);
      if (!ek[key]) { ek[key] = { a: Math.min(a, b), b: Math.max(a, b), faces: [] }; edges.push(ek[key]); } ek[key].faces.push(fi); }));
    const E = edges.map(e => { const hidden = e.faces.every(fi => !faces[fi].front), A = S[e.a], B = S[e.b];
      return { d: `M${f1(A[0])},${f1(A[1])} L${f1(B[0])},${f1(B[1])}`, hidden, label: g.grp(e.a, e.b), at: away(mean([A, B]), mid, 34), a: e.a, b: e.b }; });
    // an edge's number goes beside its middle. If another number is there, or an edge runs through it, it moves along its
    // own edge (or to the other side) to the clearest place
    const far = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]), toLine = (p, A, B) => { const u = [B[0] - A[0], B[1] - A[1]], t = Math.max(0, Math.min(1, ((p[0] - A[0]) * u[0] + (p[1] - A[1]) * u[1]) / (u[0] * u[0] + u[1] * u[1] || 1))); return far(p, [A[0] + u[0] * t, A[1] + u[1] * t]); };
    const set = []; E.forEach((e, i) => { const A = S[e.a], B = S[e.b], l = far(A, B) || 1, nx = (A[1] - B[1]) / l, ny = (B[0] - A[0]) / l; let best = null;
      const cost = p => set.reduce((t, q) => t + Math.max(0, 48 - far(p, q)) * 4, 0) + E.reduce((t, o) => t + Math.max(0, 26 - toLine(p, S[o.a], S[o.b])), 0);
      const c0 = cost(e.at); if (c0 > 0) [.5, .4, .6, .3, .7, .22, .78].forEach(t => [30, -30].forEach(d => { const p = [A[0] + (B[0] - A[0]) * t + nx * d, A[1] + (B[1] - A[1]) * t + ny * d], c = cost(p) + Math.abs(t - .5) * 10; if (p[0] > 14 && p[0] < W0 - 14 && p[1] > 18 && p[1] < H0 - 18 && (!best || c < best.c - 1e-6)) best = { p, c }; }));
      if (best && best.c < c0) e.at = best.p; set.push(e.at); });
    const F = faces.map(f => { const pts = f.v.map(i => S[i]); return { d: pathOf(pts), area: true, hidden: !f.front, label: f.name, at: mean(pts), v: f.v }; });
    const V = S.map((p, i) => ({ d: `M${f1(p[0])},${f1(p[1])} m-11,0 a11,11 0 1,0 22,0 a11,11 0 1,0 -22,0`, dot: true, hidden: faces.every(f => !f.v.includes(i) || !f.front), label: '', at: away(p, mid, 36), p, i }));
    // count order: the ring we can see first, then the next; hidden ones last (Tim: dashed, counted last)
    const order = L => L.map((x, i) => [x, i]).sort((u, w) => (u[0].hidden - w[0].hidden) || (rank(u[0].label) - rank(w[0].label)) || (u[1] - w[1])).map(u => u[0]);
    const rank = l => ['top', 'end', 'side', 'rectangle', 'long', 'base', 'triangle', 'slant', 'bottom', ''].indexOf(l);
    return { edges: order(E), faces: order(F), vertices: order(V), outline: F.filter(f => !f.hidden), lines: E, W: W0, H: H0, color: g.color || null };
  }
  // cylinder, cone, sphere: drawn by hand in the same view
  function roundParts(s) {
    const cx = W0 / 2, rx = 150, ry = 46, top = 90, bot = 380, E = [], F = [], V = [], out = [];
    const ell = (y, half) => half === 'front' ? `M${cx - rx},${y} A${rx},${ry} 0 0 0 ${cx + rx},${y}` : half === 'back' ? `M${cx - rx},${y} A${rx},${ry} 0 0 1 ${cx + rx},${y}` : `M${cx - rx},${y} A${rx},${ry} 0 1 0 ${cx + rx},${y} A${rx},${ry} 0 1 0 ${cx - rx},${y} Z`;
    let lines = [];
    if (s.name === 'cylinder') {
      E.push({ d: ell(top), hidden: false, label: 'top', at: [cx + rx + 40, top] }, { d: ell(bot, 'front') + ' ' + ell(bot, 'back'), hidden: false, label: 'bottom', at: [cx + rx + 40, bot + 10], dashBack: ell(bot, 'back') });
      F.push({ d: ell(top), area: true, flat: true, label: 'flat top', at: [cx, top + 8] },
        { d: `M${cx - rx},${top} L${cx - rx},${bot} A${rx},${ry} 0 0 0 ${cx + rx},${bot} L${cx + rx},${top} A${rx},${ry} 0 0 1 ${cx - rx},${top} Z`, area: true, curved: true, label: 'curved surface', at: [cx, (top + bot) / 2 + 20] },
        { d: ell(bot), area: true, flat: true, hidden: true, label: 'flat bottom', at: [cx, bot + 8] });
      out.push({ d: `M${cx - rx},${top} L${cx - rx},${bot} A${rx},${ry} 0 0 0 ${cx + rx},${bot} L${cx + rx},${top} A${rx},${ry} 0 0 1 ${cx - rx},${top} Z` }, { d: ell(top), lid: true });
      lines = [{ d: ell(top) }, { d: `M${cx - rx},${top} L${cx - rx},${bot} A${rx},${ry} 0 0 0 ${cx + rx},${bot} L${cx + rx},${top}` }, { d: ell(bot, 'back'), hidden: true }];
    } else if (s.name === 'cone') {
      const ax = [cx, 60];
      E.push({ d: ell(bot, 'front') + ' ' + ell(bot, 'back'), label: 'round the base', at: [cx + rx + 40, bot + 10], dashBack: ell(bot, 'back') });
      F.push({ d: `M${ax[0]},${ax[1]} L${cx + rx},${bot} A${rx},${ry} 0 0 1 ${cx - rx},${bot} Z`, area: true, curved: true, label: 'curved surface', at: [cx, 260] },
        { d: ell(bot), area: true, flat: true, hidden: true, label: 'flat base', at: [cx, bot + 8] });
      V.push({ p: ax, d: `M${ax[0]},${ax[1]} m-11,0 a11,11 0 1,0 22,0 a11,11 0 1,0 -22,0`, dot: true, label: 'the point', at: [ax[0] + 46, ax[1]] });
      out.push({ d: `M${ax[0]},${ax[1]} L${cx + rx},${bot} A${rx},${ry} 0 0 1 ${cx - rx},${bot} Z` });
      lines = [{ d: `M${cx - rx},${bot} L${ax[0]},${ax[1]} L${cx + rx},${bot} A${rx},${ry} 0 0 1 ${cx - rx},${bot}` }, { d: ell(bot, 'back'), hidden: true }];
    } else {
      const R = 170, cy = 240;
      F.push({ d: `M${cx - R},${cy} A${R},${R} 0 1 0 ${cx + R},${cy} A${R},${R} 0 1 0 ${cx - R},${cy} Z`, area: true, curved: true, label: 'curved surface', at: [cx, cy + 20] });
      out.push({ d: F[0].d });
      lines = [{ d: F[0].d }, { d: `M${cx - R},${cy} A${R},44 0 0 0 ${cx + R},${cy}`, thin: true }, { d: `M${cx - R},${cy} A${R},44 0 0 1 ${cx + R},${cy}`, hidden: true }];
    }
    return { edges: E, faces: F, vertices: V, outline: out, lines, round: true, W: W0, H: H0 };
  }
  function flatParts(s) {
    if (s.round) {
      const cx = W0 / 2, cy = s.name === 'circle' ? 240 : 300, R = 180, sides = [], corners = [], lines = [];
      if (s.name === 'circle') { const d = `M${cx - R},${cy} A${R},${R} 0 1 0 ${cx + R},${cy} A${R},${R} 0 1 0 ${cx - R},${cy} Z`; sides.push({ d, curved: true, label: 'curved side', at: [cx + R + 50, cy] }); lines.push({ d }); return { sides, corners, outline: [{ d }], lines, W: W0, H: H0, round: true }; }
      const arc = `M${cx - R},${cy} A${R},${R} 0 0 1 ${cx + R},${cy}`, flat = `M${cx - R},${cy} L${cx + R},${cy}`;
      sides.push({ d: arc, curved: true, label: 'curved side', at: [cx, cy - R - 34] }, { d: flat, label: 'straight side', at: [cx, cy + 52] });
      [[cx - R, cy], [cx + R, cy]].forEach(p => corners.push({ p, d: `M${p[0]},${p[1]} m-11,0 a11,11 0 1,0 22,0 a11,11 0 1,0 -22,0`, dot: true, at: [p[0] + (p[0] < cx ? -40 : 40), p[1] + 30] }));
      lines.push({ d: arc + ' Z' }); return { sides, corners, outline: [{ d: arc + ' Z' }], lines, W: W0, H: H0, round: true };
    }
    const fit = fitter(s.pts(), W0, H0, M0 + 10), S = s.pts().map(fit), mid = mean(S), n = S.length;
    const sides = S.map((p, i) => { const q = S[(i + 1) % n]; return { d: `M${f1(p[0])},${f1(p[1])} L${f1(q[0])},${f1(q[1])}`, label: '', at: away(mean([p, q]), mid, 38) }; });
    const corners = S.map(p => ({ p, d: `M${f1(p[0])},${f1(p[1])} m-11,0 a11,11 0 1,0 22,0 a11,11 0 1,0 -22,0`, dot: true, at: away(p, mid, 40) }));
    return { sides, corners, outline: [{ d: pathOf(S) }], lines: [{ d: pathOf(S) }], W: W0, H: H0 };
  }

  /* ---------------------------------------------------------------- which shape, what to count */
  const ALL = Object.keys(LIB).flatMap(k => LIB[k].words.map(w => [w, k])).sort((a, b) => b[0].length - a[0].length);
  // the shapes a text names, in the order it names them ("A pentagon has □ sides. A triangle has □ sides.")
  function find(text) {
    let rest = ' ' + String(text || '').toLowerCase().replace(/[^a-z\- ]/g, ' ') + ' ';
    const hits = [];
    ALL.forEach(([w, k]) => { const re = new RegExp(`\\b${w.replace(/-/g, '\\-')}\\b`, 'g');
      rest = rest.replace(re, (m, at) => { hits.push([at, k, w]); return ' '.repeat(m.length); }); });
    // the problem's own word for it, singular ("rectangular prism", "square-based pyramid")
    return hits.sort((a, b) => a[0] - b[0]).map(h => ({ k: h[1], w: LIB[h[1]].words.includes(h[2].replace(/s$/, '')) ? h[2].replace(/s$/, '') : h[2] }));
  }
  // what to count, in the order the text asks
  function whatOf(P, dim) {
    const t = String(P || '').toLowerCase(), w = [];
    const at = (re) => { const m = re.exec(t); return m ? m.index : -1; };
    [['edges', at(/\bedges?\b/)], ['faces', at(/\b(faces?|surfaces?)\b/)], [dim === 2 ? 'corners' : 'vertices', Math.max(at(/\b(vertices|vertex|vertexes)\b/), -1)],
      [dim === 2 ? 'corners' : 'vertices', at(/\bcorners?\b/)], ['sides', dim === 2 ? at(/\bsides?\b/) : -1]]
      .filter(x => x[1] >= 0).sort((a, b) => a[1] - b[1]).forEach(x => { if (!w.includes(x[0])) w.push(x[0]); });
    return w;
  }
  // the name tells you about the shape (Ana, 11 Dec): short, kid and ELL friendly word help on the last step
  const WORDHELP = {
    'triangle': 'Tri means 3, angle means corner. A triangle has 3 angles.',
    'quadrilateral': 'Quad means 4, lateral means side. A quadrilateral has 4 sides.',
    'square': 'All its sides are the same length and all its corners are square corners.',
    'rectangle': 'All its corners are square corners.',
    'rhombus': 'All its sides are the same length.',
    'pentagon': 'Penta means 5, gon means angle (corner). A pentagon has 5 angles.',
    'hexagon': 'Hexa means 6, gon means angle (corner). A hexagon has 6 angles.',
    'heptagon': 'Hepta means 7, gon means angle (corner). A heptagon has 7 angles.',
    'octagon': 'Octa means 8 (an octopus has 8 arms), gon means angle (corner). An octagon has 8 angles.',
    'circle': 'A circle is round: one curved side, no corners.',
    'semicircle': 'Semi means half: half a circle.',
    'cube': 'Every face of a cube is a square, all the same size.',
    'cuboid': 'A prism has 2 ends that match, joined by flat faces. This one is a box shape: its faces are rectangles.',
    'triangular prism': 'A prism has 2 ends that match, joined by flat faces. Triangular means its ends are triangles.',
    'pentagonal prism': 'A prism has 2 ends that match, joined by flat faces. Pentagonal means its ends are pentagons.',
    'hexagonal prism': 'A prism has 2 ends that match, joined by flat faces. Hexagonal means its ends are hexagons.',
    'square pyramid': 'A pyramid has a flat base and triangle faces that meet at one point at the top. This base is a square.',
    'triangular pyramid': 'A pyramid has a flat base and triangle faces that meet at one point at the top. This base is a triangle.',
    'pentagonal pyramid': 'A pyramid has a flat base and triangle faces that meet at one point at the top. This base is a pentagon.',
    'cylinder': 'A cylinder has two circle faces joined by a curved surface, like a can.',
    'cone': 'A cone has one circle face and a curved surface that comes to a point, like an ice cream cone.',
    'sphere': 'A sphere is round all over, like a ball.'
  };
  const SING = { edges: 'edge', faces: 'face', vertices: 'vertex', sides: 'side', corners: 'corner' };
  const WHAT = { edges: 'An edge is where 2 faces meet.', faces: 'A face is a flat side of the shape.', vertices: 'A vertex is a corner, where edges meet.',
    sides: 'A side is one line of the shape.', corners: 'A corner is where 2 sides meet.' };
  function whyFor(s, what, N, list, own) {
    const n = s.n, nm = own || s.name, a = /^[aeiou]/.test(nm) ? 'an' : 'a';
    if (s.kind === 'prism') {
      if (what === 'edges') return `Each edge is where 2 faces meet; ${a} ${nm} has ${n} + ${n} + ${n} = ${N} edges (${n} on each ${s.base} end and ${n} joining them).`;
      if (what === 'faces') return `${a[0].toUpperCase() + a.slice(1)} ${nm} has 2 ${s.base} ends and ${n} faces around the sides: 2 + ${n} = ${N} faces.`;
      if (what === 'vertices') return `${a[0].toUpperCase() + a.slice(1)} ${nm} has ${n} vertices on each ${s.base} end: ${n} + ${n} = ${N} vertices.`;
    }
    if (s.kind === 'pyramid') {
      if (what === 'edges') return `Each edge is where 2 faces meet; ${a} ${nm} has ${n} edges around the ${s.base} base and ${n} up to the top: ${n} + ${n} = ${N} edges.`;
      if (what === 'faces') return `${a[0].toUpperCase() + a.slice(1)} ${nm} has 1 ${s.base} base and ${n} triangles: 1 + ${n} = ${N} faces.`;
      if (what === 'vertices') return `${a[0].toUpperCase() + a.slice(1)} ${nm} has ${n} vertices around the base and 1 at the top: ${n} + 1 = ${N} vertices.`;
    }
    if (s.kind === 'round') {
      if (!N && s.name === 'sphere') return what === 'edges' ? 'A sphere is one curved surface: no 2 faces meet anywhere, so it has 0 edges.' : what === 'vertices' ? 'A sphere has no edges, so there is no point where edges meet: 0 vertices.' : 'A sphere has no flat faces: it is all one curved surface.';
      if (!N) return what === 'vertices' ? `The edges of ${a} ${nm} are curved circles; they never meet at a point, so it has 0 vertices.` : `${a[0].toUpperCase() + a.slice(1)} ${nm} has 0 ${what}.`;
      const cur = list.filter(x => x.curved).length, flat = list.length - cur;
      if (what === 'faces') return flat && N === list.length ? `${a[0].toUpperCase() + a.slice(1)} ${nm} has ${flat} flat face${flat > 1 ? 's' : ''} and ${cur} curved surface: ${list.length} in all.` : `We count the flat faces of the ${nm}: ${N}.`;
      if (what === 'edges') return `An edge is where 2 surfaces meet; on ${a} ${nm} that is the curved line${N > 1 ? 's' : ''} round the flat face${N > 1 ? 's' : ''}: ${N}.`;
      if (what === 'vertices') return `${a[0].toUpperCase() + a.slice(1)} ${nm} has 1 vertex: the point at the top.`;
    }
    if (s.dim === 2) {
      if (s.round) return s.name === 'circle' ? `A circle has 1 curved side and no corners: there is nowhere 2 sides meet.` : `A semicircle has 1 curved side and 1 straight side; they meet at 2 corners.`;
      if (what === 'sides') return `Each side is a straight line from one corner to the next; going around the ${nm} once we pass ${N} sides.`;
      return `Each ${what === 'vertices' ? 'vertex' : 'corner'} is where 2 sides meet; going around the ${nm} once we pass ${N} ${what}.`;
    }
    return '';
  }

  /* each group of edges has its own color, not a number on each edge (Tim, 23 Dec): count one color, then add. The same three
     colors as See it (S3_COL in cpa_types.js). The green is dark, so a student who cannot tell red from green sees a light and
     a dark line; the group's word under its number does not need the color at all. */
  const EDGE_COL = ['#d62828', '#1565C0', '#14532D'];
  const edgeWords = s => s.kind === 'pyramid' ? ['bottom', 'up to the top'] : s.lying ? ['front', 'back', 'long edges'] : ['top', 'bottom', 'sides'];

  /* a solid's parts in the groups we count them in (Tim, 23 Dec: the same groups as See it and the sum we say: 4 + 4 + 4):
     [{t: what to count, L: the parts, the hidden ones last}], or null (round and 2D shapes: one by one) */
  function groupsOf(s, what, list, faces) {
    if (s.dim !== 3 || !(s.kind === 'prism' || s.kind === 'pyramid') || !['edges', 'faces', 'vertices'].includes(what)) return null;
    const n = s.n, idx = x => what === 'edges' ? [x.a, x.b] : what === 'faces' ? x.v : [x.i];
    // a box lies on one of its sides, so its two ends are not its top and bottom: go by the faces with these names
    const named = l => (faces || []).find(f => f.label === l && f.v), T = named('top'), Bm = named('bottom'), byName = s.kind === 'prism' && !s.lying && T && Bm;
    const at = x => { const v = idx(x); return byName ? (v.every(i => Bm.v.includes(i)) ? 0 : v.every(i => T.v.includes(i)) ? 1 : 2) : v.every(i => i < n) ? 0 : v.every(i => i >= n) ? 1 : 2; }, G = [0, 1, 2].map(k => list.filter(x => at(x) === k)), W = { edges: 'edges', faces: 'faces', vertices: 'vertices' }[what];
    let out;
    if (s.kind === 'pyramid') out = what === 'faces' ? [['Count the face on the bottom', G[0]], ['Count the faces that go up to the top', G[2]]] : what === 'edges' ? [['Count the edges around the bottom', G[0]], ['Count the edges that go up to the top', G[2]]] : [['Count the vertices around the bottom', G[0]], ['Count the vertex at the top', G[1]]];
    else if (s.lying) { const front = list.some(x => x.v) ? 0 : (G[0].filter(x => x.hidden).length <= G[1].filter(x => x.hidden).length ? 0 : 1), a = G[front], b = G[1 - front];
      out = what === 'faces' ? [['Count the 2 triangle faces at the ends', G[0].concat(G[1])], ['Count the faces around the sides', G[2]]] : [[`Count the ${W} of the front triangle`, a], [`Count the ${W} of the back triangle`, b]].concat(what === 'edges' ? [['Count the long edges that join the 2 triangles', G[2]]] : []); }
    else out = what === 'faces' ? [['Count the top and the bottom', G[1].concat(G[0])], ['Count the faces around the sides', G[2]]] : [[`Count the ${W} ${what === 'edges' ? 'around' : 'on'} the top`, G[1]], [`Count the ${W} ${what === 'edges' ? 'around' : 'on'} the bottom`, G[0]]].concat(what === 'edges' ? [['Count the edges that go up the sides', G[2]]] : []);
    return out.every(g => g[1].length) && out.reduce((t, g) => t + g[1].length, 0) === list.length ? out.map(([t, L]) => ({ t, L })) : null;
  }

  // the Steps model; src: {prompt, answer, keys, steps}. One part per answer box: one shape and several things to count
  // ("A rectangular prism has □ faces, □ edges and □ vertices"), or several shapes and one thing ("A pentagon has □ sides.
  // A triangle has □ sides.")
  function model(src) {
    const P = String(src.prompt || ''), A = String(src.answer || ''), keys = (src.keys || []).map(k => String(k).replace(/,/g, '').trim()).filter(Boolean);
    if (!/\b(edges?|faces?|vertex|vertices|corners?|sides?|surfaces?)\b/i.test(P)) return null;
    // no answer box key: the one number in the answer ("A cube has 6 faces.")
    if (!keys.length) { const an = (A.replace(/^\s*answer:\s*/i, '').match(/\d+/g) || []); if (an.length === 1) keys.push(an[0]); }
    if (!keys.length || keys.some(k => !/^\d+$/.test(k))) return null;
    // other questions about shapes keep their own steps: more or fewer, in all, nets, perimeter, how many shapes
    if (/\b(nets?|missing|more|fewer|difference|total|altogether|in all|both|each of|perimeter|cm|straws?|stickers?|how many (cubes|shapes|prisms|pyramids)|agree|yes|true|which|name the|write the name|still|symmetry|lines of)\b/i.test(P)) return null;
    let found = find(P);
    // named only in the answer ("How many faces? □ faces", "A cube has 6 faces."): only when the card has no picture of
    // its own we could count on instead
    if (!found.length && !src.pic && !(keys.length === 1 && /\b(draw|make|name it|it is an?)\b/i.test(P))) found = find(A.replace(/^\s*answer:\s*/i, ''));
    // the one solid the problem's own picture is marked with (data-solid)
    if (!found.length && src.solid) found = find(src.solid);
    if (!found.length) return null;
    const names = found.map(x => x.k), word = {}; found.forEach(x => { word[x.k] = word[x.k] || x.w; });
    const dim = LIB[names[0]].dim, whats = whatOf(P, dim);
    if (!whats.length || names.some(n => LIB[n].dim !== dim)) return null;
    let pairs;
    if (names.length === 1 && whats.length === keys.length) pairs = whats.map(w => [names[0], w]);
    else if (whats.length === 1 && names.length === keys.length) pairs = names.map(n => [n, whats[0]]);
    else return null;
    const segs = [], script = [], views = [];
    for (let j = 0; j < pairs.length; j++) {
      const [key, W] = pairs[j], s = LIB[key], pr = parts(key), K = +keys[j], nm = word[key] || key;
      // the word the problem uses: vertices or corners on a 2D shape
      const Wd = W === 'corners' && /\bvert(ex|ices)\b/i.test(P) ? 'vertices' : W;
      let list = pr[W]; if (!list) return null;
      // round shapes: "faces" may mean the flat faces only (the answer key says which)
      if (s.kind === 'round' && W === 'faces' && K !== list.length) { const flat = list.filter(x => !x.curved); if (flat.length === K) list = flat; }
      if (list.length !== K) return null;
      const wt = s.dim === 2 && Wd === 'vertices' ? 'A vertex is a corner, where 2 sides meet.' : WHAT[Wd];
      const grp = groupsOf(s, W, list, pr.faces); if (grp) list = grp.flatMap(g => g.L);
      const one = SING[Wd], a = /^[aeiou]/.test(nm) ? 'an' : 'a', anyHidden = list.some(x => x.hidden), sg = j;
      segs.push({ nm, W, K, list, pr, why: whyFor(s, Wd, K, pr[W] || list, nm) });
      const intro = pairs.length > 1 && j > 0 && pairs[j - 1][0] === key ? `Now the ${Wd}. ${wt}` : `${wt} We count each ${one} of the ${nm} once.`;
      script.push({ text: intro, say: `${j && pairs[j - 1][0] === key ? '' : `This is ${a} ${nm}. `}${wt} We count each ${one} once.${anyHidden ? ' Dashed lines are at the back: we count them last.' : ''}`, ask: `Where is one ${one}? Point to it.`, lit: [] });
      views.push({ sg, n: 0 });
      if (!K) { const wh0 = pairs.findIndex(p => p[0] === key) === j ? (WORDHELP[key] || '') : '';
        script.push({ text: `Look for ${one === 'vertex' ? 'vertices' : one + 's'}. There are none: 0.${wh0 ? ' Word help: ' + wh0 : ''}`, say: `We look for ${Wd}. The ${nm} has none. So it has 0 ${Wd}.`, fill: [j], lit: [0] }); views.push({ sg, n: 0, final: true }); continue; }
      const wh = pairs.findIndex(p => p[0] === key) === j ? (WORDHELP[key] || '') : '';
      if (grp) {
        let at = 0; const ks = grp.map(g => g.L.length), sum = ks.join(' + ');
        segs[segs.length - 1].num = grp.flatMap(g => g.L.map((_, i) => i + 1));
        if (W === 'edges') Object.assign(segs[segs.length - 1], { grp: grp.flatMap((g, i) => g.L.map(() => i)), words: edgeWords(s) });
        grp.forEach((g, i) => { const k = ks[i], from = at; at += k; script.push({ text: `${g.t}: ${k}.`, say: `${g.t}. ${k}.${g.L.some(x => x.hidden) ? ' Some are at the back. They are dashed.' : ''}`, lit: [k] }); views.push({ sg, n: at, from, run: ks.slice(0, i + 1).join(' + ') }); });
        script.push({ text: `Add the ${ks.length} numbers: ${sum}.`, say: `Now we add: ${sum}.`, lit: ks }); views.push({ sg, n: K, from: K, run: `${sum} = ?` });
        script.push({ text: `So ${sum} = ${K}. ${a[0].toUpperCase() + a.slice(1)} ${nm} has ${K} ${Wd}.${wh ? ' Word help: ' + wh : ''}`, say: `${sum} = ${K}. The ${nm} has ${K} ${Wd}.${wh ? ' ' + wh : ''}`, fill: [j], lit: [K] }); views.push({ sg, n: K, final: true, run: `${sum} = ${K}` });
        continue;
      }
      list.forEach((x, i) => { const first = i > 0 && x.hidden && !list[i - 1].hidden, lab = x.label ? ` (${x.label})` : '';
        script.push({ text: first ? `Now the hidden ${Wd} (dashed, at the back): ${i + 1}${lab}.` : `${i + 1}${lab}.`, say: first ? `Now the ${Wd} we cannot see. They are dashed. ${i + 1}.` : `${i + 1}.`, lit: [i + 1] }); views.push({ sg, n: i + 1 }); });
      const fl = Wd === 'faces' && /\bflat faces?\b/i.test(P) ? 'flat ' : '';   // the problem's own words (a cone has 1 flat face)
      script.push({ text: `The ${nm} has ${K} ${fl}${K === 1 ? one : Wd}.${wh ? ' Word help: ' + wh : ''}`, say: `We counted ${K}. The ${nm} has ${K} ${fl}${K === 1 ? one : Wd}.${wh ? ' ' + wh : ''}`, fill: [j], lit: [K] }); views.push({ sg, n: K, final: true });
    }
    const L = segs[segs.length - 1];
    return { kind: 'shape', vis: 'shape', segs, views, script, ans: keys.join(', '), why: 'Why? ' + (segs.length > 1 && segs.every(x => x.nm === segs[0].nm) ? segs.map(x => x.why).filter((w, i, a) => a.indexOf(w) === i).join(' ') : L.why) };
  }

  /* ---------------------------------------------------------------- draw step st.k */
  // edges in color groups: the solid in pale gray, each counted edge in its group's color (the group counted now is thicker),
  // and the sum under it with each number in the color of its edges
  function drawEdges(v, sg, C) {
    const pr = sg.pr, L = sg.list;
    let g = (pr.outline || []).map(o => `<path d="${o.d}" fill="#F1F4F8"/>`).join('');
    const plain = pr.lines.filter(l => !L.slice(0, v.n).includes(l));
    plain.filter(l => l.hidden).forEach(l => { g += `<path d="${l.d}" fill="none" stroke="#8A95A3" stroke-width="5" stroke-dasharray="14 11" stroke-linecap="round"/>`; });
    plain.filter(l => !l.hidden).forEach(l => { g += `<path d="${l.d}" fill="none" stroke="#6B7785" stroke-width="7" stroke-linecap="round"/>`; });
    // the edges at the back first, so that no dashed line runs over a front edge
    L.map((x, i) => ({ x, i })).filter(o => o.i < v.n).sort((a, b) => !!b.x.hidden - !!a.x.hidden).forEach(({ x, i }) => {
      const now = v.from != null && i >= v.from && !v.final;
      g += `<path d="${x.d}" fill="none" stroke="${EDGE_COL[sg.grp[i]]}" stroke-width="${now ? 19 : 14}"${x.hidden ? ' stroke-dasharray="17 13"' : ''} stroke-linecap="${x.hidden ? 'butt' : 'round'}"${now ? ' class="ps-now"' : ''}/>`; });
    // the sum: a number is as wide as its word needs
    const w = Math.max(pr.W, 700), x0 = (pr.W - w) / 2, y = pr.H + 74, toks = v.run ? v.run.split(' ') : [];
    let q = 0, sum = true;
    const cells = toks.map(t => { if (t === '=') sum = false; const k = sum && /^\d+$/.test(t) ? q++ : -1; return { t, k, w: k >= 0 ? Math.max(96, sg.words[k].length * 17 + 14) : /\d|\?/.test(t) ? 110 : 56 }; });
    let x = pr.W / 2 - cells.reduce((a, c) => a + c.w, 0) / 2;
    const run = cells.map(c => { const cx = f1(x + c.w / 2); x += c.w; const col = c.k >= 0 ? EDGE_COL[c.k] : /^\d+$/.test(c.t) ? C.res : '#222';
      return `<tspan x="${cx}" y="${y}" fill="${col}">${c.t}</tspan>`; }).join(' ');
    x = pr.W / 2 - cells.reduce((a, c) => a + c.w, 0) / 2;
    const words = cells.map(c => { const cx = f1(x + c.w / 2); x += c.w; return c.k < 0 ? '' : `<text x="${cx}" y="${y + 40}" text-anchor="middle" font-size="29" font-weight="700" fill="${EDGE_COL[c.k]}">${sg.words[c.k]}</text>`; }).join('');
    return `<svg class="ps-svg ps-shape" viewBox="${x0} 0 ${w} ${pr.H + 130}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="${sg.nm}: count the ${sg.W}" font-family="Lexend, Andika, sans-serif">${g}<text class="ps-run" text-anchor="middle" font-size="80" font-weight="700">${run}</text>${words}</svg>`;
  }
  function draw(m, st, H) {
    const C = H.C, tag = H.tag, v = m.views[Math.min(st.k, m.views.length - 1)], sg = m.segs[v.sg], pr = sg.pr, s = pr.shape, n = v.n, L = sg.list;
    if (sg.grp) return drawEdges(v, sg, C);
    // the tool's own colour for the shape (tools3d.js), lighter on top
    const fillC = pr.color || (s.dim === 3 ? '#CDE8C2' : '#D6E6FA'), topC = pr.color ? 'rgba(255,255,255,0.35)' : '#E4F3DD';
    let g = '';
    // the shape: visible faces, then every line (hidden ones dashed)
    (pr.outline || []).forEach(o => { g += `<path d="${o.d}" fill="${o.lid ? topC : fillC}" stroke="none"/>`; });
    if (s.dim === 3 && !pr.round) pr.faces.filter(f => !f.hidden && /top/.test(f.label)).forEach(f => { g += `<path d="${f.d}" fill="${topC}"/>`; });
    const lines = pr.round || s.dim === 2 ? pr.lines : pr.lines.map(e => ({ d: e.d, hidden: e.hidden }));
    lines.filter(l => l.hidden).forEach(l => { g += `<path d="${l.d}" fill="none" stroke="#5F6B7A" stroke-width="5" stroke-dasharray="14 11" stroke-linecap="round"/>`; });
    lines.filter(l => !l.hidden).forEach(l => { g += `<path d="${l.d}" fill="none" stroke="#222" stroke-width="${l.thin ? 3 : 7}" stroke-linejoin="round" stroke-linecap="round"/>`; });
    // counted parts: done in green-gray with their number, the one counted now in gold
    let tags = '';
    L.forEach((x, i) => { if (i >= n) return; const now = (v.from != null ? i >= v.from : i === n - 1) && !v.final, col = v.final ? C.res : now ? C.now : '#3C8D40';
      const dash = x.hidden ? ' stroke-dasharray="16 10"' : '';
      if (x.area) g += `<path d="${x.d}" fill="${now ? C.nowFill : '#BFE3C0'}" fill-opacity="${x.hidden ? 0.45 : 0.9}" stroke="${col}" stroke-width="${now ? 9 : 6}"${dash} stroke-linejoin="round"${now ? ' class="ps-now"' : ''}/>`;
      else if (x.dot) g += `<path d="${x.d}" fill="${col}" stroke="#fff" stroke-width="3"${now ? ' class="ps-now"' : ''}/>` + (now ? `<circle cx="${f1(x.p ? x.p[0] : x.at[0])}" cy="${f1(x.p ? x.p[1] : x.at[1])}" r="26" fill="none" stroke="${C.now}" stroke-width="6"/>` : '');
      else { g += `<path d="${x.d}" fill="none" stroke="${col}" stroke-width="${now ? 15 : 11}"${dash} stroke-linecap="round"${now ? ' class="ps-now"' : ''}/>`;
        if (x.dashBack && !now) g += `<path d="${x.dashBack}" fill="none" stroke="${col}" stroke-width="9" stroke-dasharray="14 11"/>`; }
      tags += tag(x.at[0], x.at[1] + 12, String(sg.num ? sg.num[i] : i + 1), v.final ? 'res' : now ? 'now' : 'done', 34); });
    // counted in groups: the sum so far, big, under the shape
    if (v.run != null || sg.num) { const w = Math.max(pr.W, 700), x0 = (pr.W - w) / 2, r = v.run || '';
      return `<svg class="ps-svg ps-shape" viewBox="${x0} 0 ${w} ${pr.H + 120}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="${sg.nm}: count the ${sg.W}" font-family="Lexend, Andika, sans-serif">${g}${tags}<text class="ps-run" x="${pr.W / 2}" y="${pr.H + 90}" text-anchor="middle" font-size="84" font-weight="700" fill="${v.final ? C.res : C.given}">${r}</text></svg>`; }
    // one by one: the running count, big, beside the shape
    const run = `<text class="ps-run" x="${pr.W + 30}" y="${pr.H / 2 + 50}" font-size="140" font-weight="700" fill="${C.given}">= ${n}</text>`;
    const Wt = pr.W + 60 + (String(n).length + 2) * 84;
    return `<svg class="ps-svg ps-shape" viewBox="0 0 ${Wt} ${pr.H}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="${sg.nm}: count the ${sg.W}" font-family="Lexend, Andika, sans-serif">${g}${tags}${run}</svg>`;
  }

  window.AwsajShapes = { lib: LIB, find, parts, model, draw, whatOf };
})();
