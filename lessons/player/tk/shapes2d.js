/* Kit tool: shapes2d (2D shapes). Key and set-up keys as before: { k: 'shapes2d', shapes: [name | { name, rotate, regular }],
   shape (one shape), show: ['sides', 'vertices', 'symmetry', 'angles'], hideNames, rotate, regular }.
   Every shape name the lessons use: circle, oval (ellipse), semicircle, triangle, right (angled) triangle, equilateral,
   isosceles and scalene triangles, square, rectangle (oblong), rhombus (diamond), parallelogram, trapezoid (trapezium),
   kite, quadrilateral, pentagon, hexagon, octagon (regular ...), star, house. Up to 8 shapes.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a shape = pick it (its name turns blue, its readings and
   round handle show; tap it again = let go); tap a side or a corner = count it (a numbered badge; tap again = uncount); tap
   the round handle = turn the shape 45°; tap a name "?" = show or hide it. Drag a shape to move it; drag its round handle
   to turn it. Under the picture, for the picked shape: Count (every side and corner), Symmetry (its lines of symmetry),
   Turn 45°; readings: Sides, Corners (and Lines of symmetry, Right angles), "?" until tapped. Behind the gear: Shape − / +
   (change the picked shape), Regular | Not regular (triangle, pentagon, hexagon, octagon), Show the angles, Mark equal
   sides, Line them up again, Clear the marks. Show steps: each shape's sides and corners (and lines of symmetry).
   Recolor a shape, a side or a corner with the magic pen. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, num, NS, P2S, R2S, elC, HELPBTN, pt, size, svgPt, T } = TK.util;
  if (!document.getElementById('tk-css-shapes2d')) {
    const st = document.createElement('style'); st.id = 'tk-css-shapes2d';
    // a narrow panel: the step's words take the full width, the buttons go in the row under them (the 5 shape tools)
    const nar = ['shapes2d', 'patternblocks', 'paperfold', 'symmetry', 'tangram'].map(k => { const q = `.wyt.narrow.dmstack[data-tool="${k}"] .wy-dm:has(.dm-card)`; return `${q} .dm-card { grid-column: 1 / -1; grid-row: 1; } ${q} .dm-nav { grid-column: 1; grid-row: 2; justify-self: start; } ${q} .dm-play, ${q} .dm-opt { grid-column: 2; grid-row: 2; }`; }).join(' ');
    st.textContent = nar + `.wyt .sh-body { stroke: none; cursor: grab; }
.wyt .sh-edge { fill: none; stroke: var(--ink); stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; pointer-events: none; }
.wyt .sh-edge.on { stroke: var(--jump); stroke-width: 8; }
.wyt .sh-side { fill: none; stroke: #000; stroke-opacity: 0; stroke-width: 26; stroke-linecap: round; pointer-events: stroke; cursor: pointer; }
.wyt .sh-vx { fill: #000; fill-opacity: 0; cursor: pointer; }
.wyt .sh-dot { stroke: var(--win); stroke-width: 2.5; pointer-events: none; }
.wyt .sh-sel { fill: none; stroke: var(--accent); stroke-width: 14; stroke-opacity: .35; stroke-linejoin: round; pointer-events: none; }
.wyt .sh-badge circle { stroke: var(--win); stroke-width: 2; } .wyt .sh-badge text { fill: #ffffff; }
.wyt .sh-sym { stroke: var(--mark); stroke-width: 3.5; stroke-dasharray: 12 8; pointer-events: none; }
.wyt .sh-ang { fill: var(--q-soft); fill-opacity: .85; stroke: var(--q); stroke-width: 2.5; pointer-events: none; }
.wyt .sh-rt { fill: none; stroke: var(--q); stroke-width: 3; pointer-events: none; }
.wyt .sh-tick { stroke: var(--ink); stroke-width: 3; stroke-linecap: round; pointer-events: none; }
.wyt .sh-handle { fill: var(--accent); stroke: var(--win); stroke-width: 3; cursor: grab; }
.wyt .sh-hline { stroke: var(--accent); stroke-width: 3; stroke-dasharray: 5 5; pointer-events: none; }
.wyt .sh-harr { fill: none; stroke: var(--accent-ink); stroke-width: 2.6; stroke-linecap: round; pointer-events: none; }
.wyt .sh-bg { fill: transparent; }`;
    document.head.appendChild(st);
  }
  const D2R = Math.PI / 180, W = 900;
  const FILLS = ['#cfe3f7', '#d9f0d3', '#fff0b8', '#fbd9cf', '#e4d9f7', '#d4f0ee', '#f7d9ea', '#e9e4d4'];
  const SIDEC = '#1E88E5', VXC = '#E53935';
  const regPts = (n, start) => Array.from({ length: n }, (x, k) => { const a = (start + k * 360 / n) * D2R; return [Math.sin(a), -Math.cos(a)]; });
  const arcPts = (cx, cy, rx, ry, a0, a1, n) => Array.from({ length: n + 1 }, (x, k) => { const a = (a0 + (a1 - a0) * k / n) * D2R; return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)]; });
  const stretch = (pts, kx) => pts.map(p => [p[0] * kx, p[1]]);
  const ALIAS = {
    trapezoid: 'trapezium', ellipse: 'oval', oblong: 'rectangle', diamond: 'rhombus', 'semi circle': 'semicircle',
    'right angled triangle': 'right triangle', 'right angle triangle': 'right triangle', equilateral: 'equilateral triangle', isosceles: 'isosceles triangle',
    scalene: 'scalene triangle', 'regular pentagon': 'pentagon', 'regular hexagon': 'hexagon', 'regular octagon': 'octagon', 'regular triangle': 'equilateral triangle',
  };
  const KEYS = ['circle', 'oval', 'semicircle', 'triangle', 'right triangle', 'equilateral triangle', 'isosceles triangle', 'scalene triangle', 'square', 'rectangle',
    'rhombus', 'parallelogram', 'trapezium', 'kite', 'quadrilateral', 'pentagon', 'hexagon', 'octagon', 'star', 'house', 'own shape'];
  const NAMES = { trapezium: 'trapezoid', 'own shape': 'shape' };          // the US word the lessons say
  const REGULAR = ['triangle', 'pentagon', 'hexagon', 'octagon'];
  const keyOf = v => { let s = String(v || '').toLowerCase().replace(/[-_]/g, ' ').replace(/\s+/g, ' ').trim(); if (ALIAS[s]) return ALIAS[s]; const t = s.replace(/s$/, ''); return ALIAS[t] || (KEYS.includes(t) ? t : KEYS.includes(s) ? s : null); };
  function symAxes(pts, eps) {
    const n = pts.length, c = [pts.reduce((a, p) => a + p[0], 0) / n, pts.reduce((a, p) => a + p[1], 0) / n], out = [], cand = [];
    pts.forEach((p, i) => { const q = pts[(i + 1) % n]; cand.push(p, [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]); });
    cand.forEach(p => {
      const dx = p[0] - c[0], dy = p[1] - c[1]; if (Math.hypot(dx, dy) < 1e-9) return;
      const a = ((Math.atan2(dy, dx) / D2R) % 180 + 180) % 180;
      if (out.some(o => Math.abs(o.a - a) < 0.5 || Math.abs(Math.abs(o.a - a) - 180) < 0.5)) return;
      const ux = Math.cos(a * D2R), uy = Math.sin(a * D2R);
      const ok = pts.every(q => { const vx = q[0] - c[0], vy = q[1] - c[1], t = vx * ux + vy * uy, rx = c[0] + 2 * t * ux - vx, ry = c[1] + 2 * t * uy - vy; return pts.some(r => Math.hypot(r[0] - rx, r[1] - ry) < (eps || 1e-3)); });
      if (ok) out.push({ p: c, a });
    });
    return out;
  }
  const GEO = {};
  // a set-up can give the slide's own outline as pts: 'x y,x y,...' (kept as the shape's reg). 'open ' in front: the outline is not
  // closed; 'curved ' in front: a side is curved. Near-equal sides and near-square corners of a drawn outline are snapped to equal
  const readPts = t => (String(t).match(/-?[\d.]+ -?[\d.]+/g) || []).map(p => p.split(' ').map(Number));
  // a shape in its own units (half-size 1, centred): outline, sides, vertices, symmetry lines, counts
  function geom(k, reg) {
    const own = typeof reg === 'string', id = k + (own ? '/' + reg : reg === false ? '/irr' : ''); if (GEO[id]) return GEO[id];
    let poly = null, curve = null, sides, verts, axes, many = false;
    const P = {
      square: [[-1, -1], [1, -1], [1, 1], [-1, 1]], rectangle: [[-1.6, -1], [1.6, -1], [1.6, 1], [-1.6, 1]],
      'right triangle': [[-1, -0.9], [-1, 0.9], [1.2, 0.9]], 'equilateral triangle': regPts(3, 0),
      'isosceles triangle': [[0, -1.25], [0.75, 1], [-0.75, 1]], 'scalene triangle': [[-1.3, 0.8], [1.3, 0.8], [-0.5, -0.9]],
      triangle: reg === false ? [[-1, 0.8], [1.2, 0.8], [-0.2, -1]] : regPts(3, 0),
      pentagon: reg === false ? [[-1, -0.1], [0, -1.1], [1, -0.1], [1, 1], [-1, 1]] : regPts(5, 0),
      hexagon: reg === false ? stretch(regPts(6, 30), 1.5) : regPts(6, 30), octagon: reg === false ? stretch(regPts(8, 22.5), 1.45) : regPts(8, 22.5),
      rhombus: [[0, -1.2], [0.8, 0], [0, 1.2], [-0.8, 0]], trapezium: [[-0.6, -0.8], [0.6, -0.8], [1.25, 0.8], [-1.25, 0.8]],
      kite: [[0, -1], [0.7, -0.35], [0, 1.35], [-0.7, -0.35]], parallelogram: [[-0.6, -0.8], [1.45, -0.8], [0.6, 0.8], [-1.45, 0.8]],
      quadrilateral: [[-1, -0.55], [0.75, -1], [1.15, 0.8], [-0.8, 0.95]],
      star: Array.from({ length: 10 }, (_, i) => { const a = i * 36 * D2R, r = i % 2 ? 0.42 : 1; return [r * Math.sin(a), -r * Math.cos(a)]; }),
      house: [[-1, -0.1], [0, -1.1], [1, -0.1], [1, 1], [-1, 1]],
    };
    if (own) { poly = readPts(reg); if (/^(open|curved) /.test(reg)) { curve = reg.split(' ')[0]; if (curve === 'curved') poly.push(poly[0].slice()); sides = [poly]; verts = []; axes = []; } }
    else if (P[k]) poly = P[k].map(p => p.slice());
    else if (k === 'circle' || k === 'oval') {
      curve = k; const rx = k === 'oval' ? 1.4 : 1, ry = k === 'oval' ? 0.9 : 1;
      poly = arcPts(0, 0, rx, ry, -90, 270, 72); sides = [poly]; verts = [];
      axes = (k === 'circle' ? [0, 45, 90, 135] : [0, 90]).map(a => ({ p: [0, 0], a })); many = k === 'circle';
    } else if (k === 'semicircle') {
      curve = k; const arc = arcPts(0, 0.4, 1.3, 1.3, 180, 360, 40);
      poly = arc; sides = [arc, [arc[arc.length - 1], arc[0]]]; verts = [arc[0], arc[arc.length - 1]]; axes = [{ p: [0, 0], a: 90 }];
    } else return null;
    if (!curve) { sides = poly.map((p, i) => [p, poly[(i + 1) % poly.length]]); verts = poly; }
    const xs = poly.map(p => p[0]), ys = poly.map(p => p[1]);
    const cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2;
    const sc = 1 / Math.max((Math.max(...xs) - Math.min(...xs)) / 2, (Math.max(...ys) - Math.min(...ys)) / 2);
    const tf = p => [(p[0] - cx) * sc, (p[1] - cy) * sc];
    poly = poly.map(tf); sides = sides.map(sd => sd.map(tf)); verts = verts.map(tf);
    if (curve) axes = axes.map(x => ({ p: tf(x.p), a: x.a })); else axes = symAxes(poly, own && 0.025);
    const nv = verts.length, len = sd => sd.length === 2 ? Math.hypot(sd[1][0] - sd[0][0], sd[1][1] - sd[0][1]) : -1;
    const angle = j => { if (curve) return null; const v = poly[j], a = poly[(j + nv - 1) % nv], b = poly[(j + 1) % nv], ux = a[0] - v[0], uy = a[1] - v[1], wx = b[0] - v[0], wy = b[1] - v[1];
      let d = Math.acos(clamp((ux * wx + uy * wy) / (Math.hypot(ux, uy) * Math.hypot(wx, wy)), -1, 1)) / D2R;
      // reflex corners (the star's inner points, the house has none): the inside angle is more than 180
      const cr = ux * wy - uy * wx, area = poly.reduce((s2, p, i) => s2 + p[0] * poly[(i + 1) % nv][1] - poly[(i + 1) % nv][0] * p[1], 0);
      if (cr * area > 0) d = 360 - d; return d; };
    const near = (L, e) => { const g = []; return L.map(v => { const h = g.find(x => Math.abs(x - v) <= e(x)); if (h == null) g.push(v); return h == null ? v : h; }); };
    let angs = verts.map((_, j) => angle(j)), lens = sides.map(len); if (own && !curve) { angs = near(angs.map(a => Math.abs(a - 90) < 1.5 ? 90 : a), () => 1.5); lens = near(lens, x => x * 0.014); }
    const right = angs.filter(a => a != null && Math.abs(a - 90) < 1).length;
    const info = curve === 'semicircle' ? { sides: '2', verts: '2', sym: '1', curved: 1 } : curve ? { sides: '1', verts: '0', sym: many ? 'many' : String(axes.length), curved: 1 }
      : { sides: String(nv), verts: String(nv), sym: String(axes.length), right };
    GEO[id] = { key: k, poly, sides, verts, axes, many, curve, info, lens, angs };
    return GEO[id];
  }
  const nameOf = sh => sh.label || NAMES[sh.n] || sh.n;
  const nice = n => (NAMES[n] || n);
  const listOf = v => Array.isArray(v) ? v : (typeof v === 'string' && v.trim() ? v.split(',').map(x => x.trim()).filter(Boolean) : []);
  // the shapes in rows; with the room's shape known (s.fitRa: its width over its height, kept with the shapes' places) the
  // shapes per row that draw them biggest, each as big as its cell and the room's height allow (Tim, 4 Dec: the picture
  // fills the tool area)
  function layout(s) {
    const n = s.shapes.length, ra = s.fitRa || 0, per0 = n <= 4 ? Math.max(1, n) : Math.ceil(n / 2);
    const one = per => {
      const rows = Math.ceil(n / per), cw = W / Math.max(per, 2), R0 = Math.min(98, cw * 0.3);
      if (!ra) return { per, rows, cw, R: R0, rowH: 2 * R0 * 1.2 + 120, top: 70 + R0 * 1.2 };
      const Rh = ((W / ra - 20) / rows - 104) / 2.42, R = clamp(Rh, Math.min(R0, 70), Math.min(cw * 0.4, 200));
      return { per, rows, cw, R, rowH: 2.42 * R + 104, top: 1.42 * R + 24 };
    };
    let L = one(per0);
    if (ra) for (let rows = 1; rows <= Math.min(3, n); rows++) { const c = one(Math.ceil(n / rows)); if (c.R > L.R * 1.03) L = c; }
    const { R, cw, per, rowH, rows, top } = L;
    return { R, cw, per, rowH, H: rows * rowH + 20, at: i => [cw * ((i % per) + 0.5) + (W - cw * per) / 2, top + Math.floor(i / per) * rowH] };
  }
  function place(s) { const L = layout(s); s.R = L.R; s.H = L.H; s.shapes.forEach((sh, i) => { [sh.x, sh.y] = L.at(i); }); }
  // a new room: the shapes in their places in the rows go to their new places, a shape moved elsewhere keeps its place
  // (its height scaled with the drawing)
  function refit(s, ra) {
    const old = layout(s); s.fitRa = Math.round(ra * 100) / 100;
    const L = layout(s); if (Math.abs(L.R - s.R) < 0.5 && Math.abs(L.H - s.H) < 0.5) return;
    s.shapes.forEach((sh, i) => { const [ox, oy] = old.at(i); if (Math.hypot(sh.x - ox, sh.y - oy) < 3) [sh.x, sh.y] = L.at(i); else sh.y = sh.y * L.H / (s.H || L.H); });
    s.R = L.R; s.H = L.H;
  }
  const world = (s, sh) => { const c = Math.cos(sh.rot * D2R), sn = Math.sin(sh.rot * D2R), R = s.R; return p => [sh.x + R * (p[0] * c - p[1] * sn), sh.y + R * (p[0] * sn + p[1] * c)]; };
  const P2 = pts => pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ');
  const handleAt = (s, sh) => { const a = sh.rot * D2R, d = s.R * 1.42; return [sh.x + d * Math.sin(a), sh.y - d * Math.cos(a)]; };
  const toggle = (a, x) => { const i = a.indexOf(x); if (i >= 0) a.splice(i, 1); else a.push(x); };

  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     window.AwsajShapeShow: the shapes' step picture, shared with Pattern blocks and Paper folding (both load after this file).
       draw(ctx, D)      a clean 640 x 340 picture: D.sh shapes (counted sides cs, corners cv, right angles rt, equal ticks eq,
                         parallel arrows par, fold lines sym, side labels lab, tag, letter lt, ring, dim), D.poly pieces, D.seg lines,
                         D.box labeled groups, D.txt words. Every item has an id, so auto() can move it from step to step
       auto(q, svg, was, D)  what is new draws itself, one mark at a time (a side, then its number); what moved slides
       plan(kind, eq, L) steps { say, D, mo } -> AwsajSM.demo plan; one / row / group lay shapes out; planOf the plans */
  const SM = window.AwsajSM, PW = 640, PH = 340;
  const PC = { o: ['#ffd8b5', '#c2600f'], g: ['#cdeedb', '#1e7a45'], y: ['#fde68a', '#b98a00'], a: ['#ffffff', '#1857b8'], p: ['#e6d9fb', '#6a3fc0'], b: ['#dbe8fb', '#1d2733'], w: ['#ffffff', '#1d2733'], n: ['#e9edf2', '#7b8896'],
    R: ['#f5aaa4', '#a8231b'], B: ['#a9c8f5', '#1857b8'], G: ['#a6dcb6', '#1e7a45'], Y: ['#fbdc62', '#8f6b00'], O: ['#fdc07a', '#b5560b'], T: ['#ecd9b5', '#8a6a35'] };   // the pattern blocks' own colors
  const INK = '#1d2733', f1 = v => (+v).toFixed(1), cap1 = t => t.replace(/^./, c => c.toUpperCase());
  const NUMW = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8 };
  const an = n => (/^(a|e|i|o|u)/.test(n) ? 'an ' : 'a ') + n;
  const pl = (n, w) => `${n} ${n === 1 ? w : w === 'vertex' ? 'vertices' : /(s|x)$/.test(w) ? w + 'es' : w + 's'}`;
  const upto = n => Array.from({ length: n }, (_, k) => k + 1);
  const cen = p => [p.reduce((a, q) => a + q[0], 0) / p.length, p.reduce((a, q) => a + q[1], 0) / p.length];
  // "3/4" is drawn as a fraction: 3 on top, a bar, 4 under it
  const isFr = t => /^[\d?]+\/[\d?]+$/.test(String(t));
  const dtext = (x, y, t, fs, c, k) => isFr(t) ? (([n, d]) => { const f = fs * 0.86, w = Math.max(n.length, d.length) * f * 0.6 + 6; return `<g${k ? ` data-m="${k}"` : ''}>${dtext(x, y - f * 0.62, n, f, c)}<line x1="${f1(x - w / 2)}" y1="${f1(y)}" x2="${f1(x + w / 2)}" y2="${f1(y)}" stroke="${c || INK}" stroke-width="${f1(Math.max(2.5, fs * 0.1))}" stroke-linecap="round"/>${dtext(x, y + f * 0.66, d, f, c)}</g>`; })(String(t).split('/')) : `<text x="${f1(x)}" y="${f1(y + fs * 0.05)}" font-size="${f1(fs)}" font-weight="800" fill="${c || INK}" text-anchor="middle" dominant-baseline="middle"${k ? ` data-m="${k}"` : ''}>${esc(t)}</text>`;
  const pill = (x, y, t, fs, c, k) => { const fr = isFr(t), w = Math.max(fs * 1.7, (fr ? Math.max(...String(t).split('/').map(z => z.length)) : String(t).length) * fs * 0.58 + fs * 0.9), h = fs * (fr ? 2.35 : 1.55); return `<g data-m="${k}"><rect x="${f1(x - w / 2)}" y="${f1(y - h / 2)}" width="${f1(w)}" height="${f1(h)}" rx="${f1(Math.min(h * 0.3, 14))}" fill="${PC[c][0]}" stroke="${PC[c][1]}" stroke-width="3"/>${dtext(x, y, t, fs, c === 'a' ? PC.a[1] : INK)}</g>`; };
  // a shape as numbers: sides, corners, equal sides, right angles, pairs of parallel sides, lines of symmetry
  function facts(sh) {
    const G = geom(sh.n, sh.reg), F = { G, curve: !!G.curve, ns: G.curve ? 0 : G.poly.length, nv: G.verts.length, rt: G.info.right || 0, sym: G.many ? Infinity : G.axes.length };
    F.odd = G.curve === 'open' ? 'not closed' : G.curve === 'curved' ? 'curved side' : '';
    F.eqs = !F.curve && G.lens.every(l => Math.abs(l - G.lens[0]) < 1e-3); F.eqa = !F.curve && G.angs.every(a => Math.abs(a - G.angs[0]) < 0.5);
    F.regular = F.eqs && F.eqa; const dir = G.sides.map(sd => Math.atan2(sd[1][1] - sd[0][1], sd[1][0] - sd[0][0]));
    F.par = []; if (!F.curve) for (let i = 0; i < F.ns; i++) for (let j = i + 1; j < F.ns; j++) if (Math.abs(Math.sin(dir[i] - dir[j])) < (typeof sh.reg === 'string' ? 0.025 : 1e-3)) F.par.push([i, j]);
    F.pairs = F.ns === 4 ? F.par.length : 0; F.same = F.curve ? 0 : Math.max(...G.lens.map(l => G.lens.filter(m => Math.abs(m - l) < 1e-3).length));
    F.obt = F.curve ? 0 : G.angs.filter(a => a > 91 && a < 180).length; F.acu = F.curve ? 0 : G.angs.filter(a => a < 89).length;
    return F;
  }
  // does the shape fit the name (a square is a rectangle too)
  const IS = {
    triangle: F => F.ns === 3, square: F => F.ns === 4 && F.eqs && F.rt === 4, rectangle: F => F.ns === 4 && F.rt === 4, rhombus: F => F.ns === 4 && F.eqs, parallelogram: F => F.pairs === 2,
    trapezium: F => F.pairs === 1, quadrilateral: F => F.ns === 4, pentagon: F => F.ns === 5, hexagon: F => F.ns === 6, octagon: F => F.ns === 8, circle: (F, s) => s.n === 'circle', oval: (F, s) => s.n === 'oval', semicircle: (F, s) => s.n === 'semicircle', kite: (F, s) => s.n === 'kite', star: (F, s) => s.n === 'star',
    'equilateral triangle': F => F.ns === 3 && F.same === 3, 'isosceles triangle': F => F.ns === 3 && F.same === 2, 'scalene triangle': F => F.ns === 3 && F.same < 2, 'right triangle': F => F.ns === 3 && F.rt === 1,
  };
  const fits = (n, sh) => !!(IS[n] && IS[n](facts(sh), sh));
  const RULE = { triangle: '3 straight sides and 3 corners', square: '4 equal sides and 4 right angles', rectangle: '4 sides and 4 right angles', rhombus: '4 equal sides', parallelogram: '2 pairs of parallel sides', trapezium: '1 pair of parallel sides', quadrilateral: '4 straight sides', pentagon: '5 straight sides', hexagon: '6 straight sides', octagon: '8 straight sides',
    'equilateral triangle': '3 equal sides', 'isosceles triangle': '2 equal sides', 'scalene triangle': 'no equal sides', 'right triangle': '1 right angle' };
  const NRE = /\b(equilateral triangle|isosceles triangle|scalene triangle|right(?:-angled)? triangle|triangle|square|rectangle|rhombus|parallelogram|trapezoid|trapezium|quadrilateral|pentagon|hexagon|octagon|semicircle|circle|oval|kite|star)(e?s)?\b(?!-based)/g;
  // "Circle it." is a thing to do, "a circle" is a shape
  const nounC = (t, i) => /(?:\b(?:an?|the|paper|is|this|that|each|big|small|circle|half|then|and|or|after|next|say|draw|ring|comes|whole|2|3|4)|[,;:·+=(])\s*$/.test(t.slice(0, i)) || /^circle(?:,|$|[a-z])/.test(t.slice(i)) || (i > 0 && /^circle[.;)]/.test(t.slice(i)));
  const namesIn = t => { const out = []; let m; NRE.lastIndex = 0; while ((m = NRE.exec(String(t).toLowerCase()))) { const k = keyOf(m[1].replace('-angled', '')); if (m[1] === 'circle' && !m[2] && !nounC(String(t).toLowerCase(), m.index)) continue; if (k) out.push({ k, at: m.index, many: !!m[2] }); } return out; };

  function shapeSvg(o) {
    const G = geom(o.n, o.reg), a = (o.rot || 0) * D2R, ca = Math.cos(a), sa = Math.sin(a), R = o.R, kx = o.kx || 1, ky = o.ky || 1, w = p => { const x = p[0] * R * kx, y = p[1] * R * ky; return [o.x + x * ca - y * sa, o.y + x * sa + y * ca]; };
    const poly = G.poly.map(w), k = o.id, sw = clamp(R * 0.05, 3.5, 6), C = PC[o.c || 'b'], br = clamp(R * 0.17, 14, 22), cx = o.x, cy = o.y; let h = '';
    const outw = (p, d) => { const c = cen(poly), dx = p[0] - c[0], dy = p[1] - c[1], l = Math.hypot(dx, dy) || 1; return [p[0] + dx / l * d, p[1] + dy / l * d]; };
    const mid = j => { const s = G.sides[j].map(w); return s.length === 2 ? [(s[0][0] + s[1][0]) / 2, (s[0][1] + s[1][1]) / 2] : s[Math.floor(s.length / 2)]; };
    // straight out from a side (not from the middle of the shape: a long side's number stays next to it)
    const off = (j, d) => { const s = G.sides[j].map(w), m = mid(j); if (s.length !== 2) return outw(m, d); let nx = s[1][1] - s[0][1], ny = s[0][0] - s[1][0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l; const c = cen(poly); if ((m[0] - c[0]) * nx + (m[1] - c[1]) * ny < 0) { nx = -nx; ny = -ny; } return [m[0] + nx * d, m[1] + ny * d]; };
    h += G.curve === 'open' ? `<polyline data-m="body" points="${P2(poly)}" fill="none" stroke="${C[1]}" stroke-width="${f1(sw)}" stroke-linejoin="round" stroke-linecap="round"/>` : `<polygon data-m="body" points="${P2(poly)}" fill="${o.fill || C[0]}" stroke="${o.open != null ? 'none' : C[1]}" stroke-width="${f1(sw)}" stroke-linejoin="round"/>`;
    if (o.open != null) G.sides.forEach((s, j) => { if (j < o.open) h += `<polyline data-m="dr${j}" points="${P2(s.map(w))}" fill="none" stroke="${C[1]}" stroke-width="${f1(sw + 2)}" stroke-linecap="round"/>`; });
    (o.sym || []).forEach((i, z) => { const ax = G.axes[i]; if (!ax) return; const u = Math.cos(ax.a * D2R), v = Math.sin(ax.a * D2R), ext = Math.max(...G.poly.map(q => Math.abs((q[0] - ax.p[0]) * u + (q[1] - ax.p[1]) * v))) + 0.16; const p = w([ax.p[0] - u * ext, ax.p[1] - v * ext]), q = w([ax.p[0] + u * ext, ax.p[1] + v * ext]);
      h += `<line data-m="sym${i}" x1="${f1(p[0])}" y1="${f1(p[1])}" x2="${f1(q[0])}" y2="${f1(q[1])}" stroke="#c02626" stroke-width="5" stroke-dasharray="13 8" stroke-linecap="round"/>`; if (o.symn) h += `<g data-m="syn${i}"><circle cx="${f1(q[0])}" cy="${f1(q[1])}" r="15" fill="#c02626"/>${dtext(q[0], q[1], z + 1, 20, '#fff')}</g>`; });
    if (o.rt) G.verts.forEach((v0, j) => { if (Math.abs(G.angs[j] - 90) > 1) return; const n = poly.length, V = poly[j], p = poly[(j + n - 1) % n], q = poly[(j + 1) % n], r = clamp(R * 0.2, 13, 24), e = z => { const l = Math.hypot(z[0] - V[0], z[1] - V[1]); return [(z[0] - V[0]) / l * r, (z[1] - V[1]) / l * r]; }, e1 = e(p), e2 = e(q);
      h += `<path data-m="rt${j}" d="M${f1(V[0] + e1[0])} ${f1(V[1] + e1[1])} L${f1(V[0] + e1[0] + e2[0])} ${f1(V[1] + e1[1] + e2[1])} L${f1(V[0] + e2[0])} ${f1(V[1] + e2[1])}" fill="none" stroke="${PC.g[1]}" stroke-width="${f1(clamp(R * 0.05, 4, 6))}"/>`; });
    if (o.ang) G.verts.forEach((v0, j) => { const n = poly.length, V = poly[j], p = poly[(j + n - 1) % n], q = poly[(j + 1) % n], c = o.ang[j]; if (!c) return; const r = R * 0.27, A1 = Math.atan2(p[1] - V[1], p[0] - V[0]); let d = Math.atan2(q[1] - V[1], q[0] - V[0]) - A1; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; const pts = upto(17).map(z => [V[0] + r * Math.cos(A1 + d * (z - 1) / 16), V[1] + r * Math.sin(A1 + d * (z - 1) / 16)]);
      h += `<polygon data-m="ang${j}" points="${P2([V].concat(pts))}" fill="${PC[c][0]}" stroke="${PC[c][1]}" stroke-width="4" stroke-linejoin="round"/>`; });
    if (o.eq && !G.curve) { const L = [...G.lens], grp = []; L.forEach(l => { if (!grp.some(g => Math.abs(g - l) < 1e-3)) grp.push(l); }); const tk = grp.length > 1 ? grp.filter(l => L.filter(m => Math.abs(m - l) < 1e-3).length > 1) : grp;
      G.sides.forEach((s, j) => { const gi = tk.findIndex(l => Math.abs(l - L[j]) < 1e-3); if (gi < 0) return; const [p, q] = s.map(w), m = mid(j), l = Math.hypot(q[0] - p[0], q[1] - p[1]), ux = (q[0] - p[0]) / l, uy = (q[1] - p[1]) / l, t = clamp(R * 0.12, 9, 15); let z = '';
        for (let i = 0; i <= gi; i++) { const d = (i - gi / 2) * 11, x = m[0] + ux * d, y = m[1] + uy * d; z += `<line x1="${f1(x - uy * t)}" y1="${f1(y + ux * t)}" x2="${f1(x + uy * t)}" y2="${f1(y - ux * t)}" stroke="#c02626" stroke-width="5" stroke-linecap="round"/>`; } h += `<g data-m="eq${j}">${z}</g>`; }); }
    if (o.par) facts(o).par.forEach((pr, i) => { if (o.par !== true && !o.par.includes(i)) return; pr.forEach((j, side) => { let [p, q] = G.sides[j].map(w); if (side) [p, q] = [q, p]; const l = Math.hypot(q[0] - p[0], q[1] - p[1]), ux = (q[0] - p[0]) / l, uy = (q[1] - p[1]) / l, t = clamp(R * 0.12, 9, 16); let z = '';
      for (let g = 0; g <= i; g++) { const at = 0.5 * l + (o.eq ? R * 0.3 : 0) + g * 13, x = p[0] + ux * at, y = p[1] + uy * at; z += `<polyline points="${f1(x - ux * t - uy * t)},${f1(y - uy * t + ux * t)} ${f1(x)},${f1(y)} ${f1(x - ux * t + uy * t)},${f1(y - uy * t - ux * t)}" fill="none" stroke="#1857b8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`; } h += `<g data-m="par${i}_${side}">${z}</g>`; }); });
    (o.hi || []).forEach(z => { const j = z[0]; h += `<polyline data-m="hi${j}${z[1]}" points="${P2(G.sides[j].map(w))}" fill="none" stroke="${PC[z[1]][1]}" stroke-width="${f1(sw + 4)}" stroke-linecap="round"/>`; });
    const bad = (p, n, c, m) => `<g data-m="${m}"><circle cx="${f1(p[0])}" cy="${f1(p[1])}" r="${f1(br)}" fill="${PC[c][0]}" stroke="${PC[c][1]}" stroke-width="3"/>${dtext(p[0], p[1], n, br * 1.3)}</g>`;
    if (o.cs) upto(Math.min(G.sides.length, o.cs === true ? 99 : o.cs)).forEach((n, j) => { h += `<polyline data-m="s${j}" points="${P2(G.sides[j].map(w))}" fill="none" stroke="${PC.o[1]}" stroke-width="${f1(sw + 3)}" stroke-linecap="round"/>` + (o.nob ? '' : bad(off(j, br + sw + 3), n, 'o', 'sb' + j)); });
    if (o.cv) upto(Math.min(G.verts.length, o.cv === true ? 99 : o.cv)).forEach((n, j) => { const p = w(G.verts[j]); h += `<circle data-m="v${j}" cx="${f1(p[0])}" cy="${f1(p[1])}" r="${f1(clamp(R * 0.075, 7, 11))}" fill="${PC.g[1]}"/>` + (o.nob ? '' : bad(outw(p, br + 10), n, 'g', 'vb' + j)); });
    (o.lab || []).forEach((t, j) => { if (t == null || t === '') return; const c = (o.labc && o.labc[j]) || 'y', fs = o.lfs || 28, ww = String(t).length * fs * 0.58 + fs, m = mid(j), s = G.sides[j].map(w), ho = Math.abs(s[1][1] - s[0][1]) / (Math.hypot(s[1][0] - s[0][0], s[1][1] - s[0][1]) || 1), p = off(j, 10 + fs * 0.8 * (1 - ho) + (ww / 2) * ho); void m; h += pill(p[0], p[1], t, fs, c, 'lb' + j + c + String(t).replace(/\W/g, '')); });
    const top = Math.min(...poly.map(p => p[1])), bot = Math.max(...poly.map(p => p[1])), lx = Math.min(...poly.map(p => p[0])), rx = Math.max(...poly.map(p => p[0]));
    if (o.lt) { const fs = clamp(R * 0.55, 26, 40); h += o.ltl ? dtext(cx - R - fs * 0.75, cy - R + fs * 0.5, o.lt, fs, INK, 'lt') : o.ltt ? dtext(cx, top - fs * 0.75, o.lt, fs, INK, 'lt') : dtext(cen(poly)[0], cen(poly)[1], o.lt, fs, INK, 'lt'); }
    const extra = o.cs && !o.nob || o.cv && !o.nob ? br * 2 + 8 : (o.lab || []).some(t => t != null && t !== '') ? 52 : 6, tfs = o.tfs || clamp(R * 0.33, 22, 28), ty = bot + extra + tfs * 0.85 + 4;
    if (o.tag) h += pill(cx, ty, o.tag, tfs, o.tc || 'o', 'tag' + String(o.tag).replace(/\W/g, ''));
    let g = `<g data-o="${k}"${o.dim ? ' opacity="0.3"' : ''}>${h}</g>`;
    if (o.ring) { const pad = 14 + (o.cs && !o.nob || o.cv && !o.nob ? br * 2 : 0), tw = o.tag ? (o.tag.length * tfs * 0.58 + tfs) / 2 + 8 : 0, lfs = clamp(R * 0.55, 26, 40), x0 = Math.min(lx - pad, cx - tw, o.lt && o.ltl ? cx - R - lfs * 1.35 : 640), x1 = Math.max(rx + pad, cx + tw), y0 = Math.max(4, o.lt && o.ltl ? Math.min(top - pad, cy - R - 6) : o.lt && o.ltt ? top - lfs * 1.35 - 6 : top - pad), y1 = Math.min(PH - 3, o.tag ? ty + tfs * 0.95 + 4 : bot + pad); g += `<rect data-o="ring${k}" data-r="1" x="${f1(Math.max(4, x0))}" y="${f1(y0)}" width="${f1(Math.min(PW - 4, x1) - Math.max(4, x0))}" height="${f1(y1 - y0)}" rx="22" fill="none" stroke="#1857b8" stroke-width="7"/>`; }
    return g;
  }
  const ppath = p => p.cv || 'M' + p.pts.map(q => f1(q[0]) + ' ' + f1(q[1])).join(' L') + (p.line ? '' : ' Z');
  function draw(ctx, D) {
    // the room changes height when a step's words are longer, and the kit draws again: the same step keeps its picture, so its motion goes on
    const bx = ctx.v.box, key = JSON.stringify(D); if (bx._dmKey === key && bx._dmSvg && bx._dmSvg.parentNode === bx) return void size(ctx, PW, PH);
    let g = '';
    (D.box || []).forEach(b => { g += `<g data-o="box${b.id}"><rect x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}" rx="22" fill="none" stroke="${PC[b.c || 'o'][1]}" stroke-width="5"/>${pill(b.x + b.w / 2, b.y, b.t, b.fs || 26, b.c || 'o', 'bl')}</g>`; });
    (D.poly || []).forEach(p => { const C = PC[p.c || 'b'], c = p.lc || cen(p.pts); g += `<g data-o="p${p.id}"${p.op != null ? ` opacity="${p.op}"` : ''}><path data-m="body" d="${ppath(p)}" fill="${p.nf ? 'none' : C[0]}" stroke="${p.s || C[1]}" stroke-width="${p.sw || 5}" stroke-linejoin="round" stroke-linecap="round"${p.dash ? ' stroke-dasharray="13 8"' : ''}/>${p.lb != null ? (p.lp ? pill(c[0], c[1], p.lb, p.fs || 26, p.lp, 'plb' + String(p.lb).replace(/\W/g, '')) : dtext(c[0], c[1], p.lb, p.fs || 30, INK, 'plb' + String(p.lb).replace(/\W/g, ''))) : ''}</g>`; });
    (D.sh || []).forEach(o => { g += shapeSvg(o); });
    (D.seg || []).forEach(l => { g += `<line data-o="l${l.id}" data-l="1" x1="${f1(l.a[0])}" y1="${f1(l.a[1])}" x2="${f1(l.b[0])}" y2="${f1(l.b[1])}" stroke="${l.s || '#c02626'}" stroke-width="${l.w || 6}" stroke-linecap="round"${l.dash ? ' stroke-dasharray="13 9"' : ''}/>`; });
    (D.dot || []).forEach(p => { g += `<g data-o="d${p.id}"><circle cx="${f1(p.x)}" cy="${f1(p.y)}" r="${p.r || 9}" fill="${PC[p.c || 'g'][1]}"/>${p.t ? dtext(p.x + (p.dx || 0), p.y + (p.dy == null ? -26 : p.dy), p.t, p.fs || 26) : ''}</g>`; });
    (D.txt || []).forEach(t => { g += `<g data-o="t${t.id}">${t.bare ? dtext(t.x, t.y, t.t, t.fs || 28, t.k) : pill(t.x, t.y, t.t, t.fs || 28, t.c || 'w', 'x' + String(t.t).replace(/\W/g, ''))}</g>`; });
    if (D.under) g = D.under + g;
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${PW} ${PH}" xmlns="${NS}" role="img" aria-label="${esc(D.al || 'The shapes in this step')}">${g}</svg>`;
    bx._dmKey = key; bx._dmSvg = bx.firstElementChild; size(ctx, PW, PH);
    // a label past the edge of the picture: show a little more room round it, so nothing is cut off
    try { const b = bx._dmSvg.getBBox(), x0 = Math.min(0, b.x - 5), y0 = Math.min(0, b.y - 5), x1 = Math.max(PW, b.x + b.width + 5), y1 = Math.max(PH, b.y + b.height + 5); if (b.width && (x0 < 0 || y0 < 0 || x1 > PW || y1 > PH)) bx._dmSvg.setAttribute('viewBox', [x0, y0, x1 - x0, y1 - y0].map(f1).join(' ')); } catch (e) { /* not on the page yet */ }
  }
  // the step's motion from what changed since the step before
  function auto(q, svg, was, D) {
    const el = id => svg.querySelector(`[data-o="${id}"]`), P = was || {}, kids = (id, re) => { const g = el(id); return g ? [...g.querySelectorAll('[data-m]')].filter(e => re.test(e.dataset.m)) : []; }, old = (L, id) => (L || []).find(x => x.id === id);
    const slide = (e, dx, dy, x, y, r, s) => q.to(e, [{ transform: `translate(${f1(dx)}px,${f1(dy)}px) rotate(${r || 0}deg) scale(${s || 1})`, transformOrigin: `${f1(x)}px ${f1(y)}px`, transformBox: 'view-box' }, { transform: 'translate(0,0) rotate(0deg) scale(1)', transformOrigin: `${f1(x)}px ${f1(y)}px`, transformBox: 'view-box' }], { ms: r && Math.abs(r) > 60 ? 1100 : 850 });
    const isNew = [], fresh = (L, M, pre) => (L || []).forEach(x => { if (!old(M, x.id)) isNew.push(pre + x.id); });
    fresh(D.box, P.box, 'box'); fresh(D.sh, P.sh, ''); fresh(D.poly, P.poly, 'p'); let f = isNew.filter(id => { const x = old(D.poly, id.slice(1)); return !(x && (x.fr || x.dr)); }).map(el).filter(Boolean); if (f.length && was) q.fade(f); else if (f.length) q.fade(f, { gap: f.length > 1 ? 160 : 0, ms: 300 });
    (D.poly || []).forEach(p => { const o = old(P.poly, p.id), c = cen(p.pts), e = el('p' + p.id); if (p.fr) return void slide(e, p.fr.dx || 0, p.fr.dy || 0, p.fr.cx == null ? c[0] : p.fr.cx, p.fr.cy == null ? c[1] : p.fr.cy, p.fr.r, p.fr.s); if (p.dr && !o) return void q.draw(e.querySelector('path'), { ms: 700 });
      if (o) { const d = cen(o.pts); if (Math.hypot(d[0] - c[0], d[1] - c[1]) > 2) slide(e, d[0] - c[0], d[1] - c[1], c[0], c[1]); else if (o.c !== p.c) q.light(e.querySelector('path'), { ms: 700 }); if (p.lb != null && o.lb !== p.lb) q.appear(kids('p' + p.id, /^plb/)); } });
    const many = (D.sh || []).length > 1; let moved = 0;
    (D.sh || []).forEach(s => {
      const o = old(P.sh, s.id) || (was ? null : {}), e = el(s.id); if (!e) return;
      if (s.fr) slide(e, s.fr.dx || 0, s.fr.dy || 0, s.x, s.y, s.fr.r);
      else if (o && o.x != null && (Math.abs(o.x - s.x) > 2 || Math.abs(o.y - s.y) > 2)) { slide(e, o.x - s.x, o.y - s.y, s.x, s.y, 0, o.R / s.R); moved++; }
      if (!o) return; const n0 = v => v === true ? 99 : +v || 0, g = many ? 90 : 420;
      if (n0(s.open) > n0(o.open)) for (let j = n0(o.open); j < n0(s.open); j++) { const d = kids(s.id, new RegExp('^dr' + j + '$')); if (d.length) q.draw(d, { ms: 650 }); }
      ['s', 'v'].forEach(t => { const now = n0(t === 's' ? s.cs : s.cv), bf = n0(t === 's' ? o.cs : o.cv); for (let j = bf; j < now; j++) { const m = kids(s.id, new RegExp('^' + t + j + '$')); if (!m.length) break; if (t === 's') q.draw(m, { ms: many ? 170 : 380 }); else q.appear(m, { ms: many ? 120 : 220 }); const b = kids(s.id, new RegExp('^' + t + 'b' + j + '$')); if (b.length) q.appear(b, { ms: many ? 90 : 200 }); } });
      if (s.ang) { const nw = kids(s.id, /^ang/).filter(x => !(o.ang && o.ang[+x.dataset.m.slice(3)])); if (nw.length) q.appear(nw, { gap: 350 }); }
      if (s.rt && !o.rt) q.appear(kids(s.id, /^rt/), { gap: many ? 120 : 400 });
      if (s.eq && !o.eq) q.appear(kids(s.id, /^eq/), { gap: many ? 90 : 300 });
      if (s.par && JSON.stringify(s.par) !== JSON.stringify(o.par)) q.appear(kids(s.id, /^par/), { gap: many ? 120 : 400 });
      (s.hi || []).forEach(z => { if (!(o.hi || []).some(y => y[0] === z[0] && y[1] === z[1])) q.draw(kids(s.id, new RegExp('^hi' + z[0] + z[1] + '$')), { ms: 550 }); });
      (s.sym || []).forEach(i => { if ((o.sym || []).includes(i)) return; if (s.fold !== false && !(s.fold === 'first' && i !== s.sym.find(z => !(o.sym || []).includes(z)))) foldMo(q, svg, s, i); q.fade(kids(s.id, new RegExp('^sym' + i + '$')), { ms: 250 }); const b = kids(s.id, new RegExp('^syn' + i + '$')); if (b.length) q.appear(b, { ms: 200 }); });
      if (s.lab) { const nl = kids(s.id, /^lb/).filter(x => { const j = +x.dataset.m.slice(2, 3); return !(o.lab && o.lab[j] === s.lab[j]); }); if (nl.length) q.appear(nl, { gap: 380 }); }
      if (s.tag && s.tag !== o.tag) q.appear(kids(s.id, /^tag/), { ms: 220 });
      void g;
    });
    void moved;
    (D.seg || []).forEach(l => { if (!old(P.seg, l.id)) q.draw(el('l' + l.id), { ms: 600 }); });
    (D.dot || []).forEach(l => { if (!old(P.dot, l.id)) q.appear(el('d' + l.id), { ms: 280 }); });
    (D.txt || []).forEach(t => { const o = old(P.txt, t.id), e = el('t' + t.id); if (!o) q.appear(e, { ms: 260 }); else if (o.t !== t.t) q.to(e, [{ opacity: 0 }, { opacity: 1 }], { ms: 350 }); });
    (D.sh || []).forEach(s => { const o = old(P.sh, s.id); if (s.ring && !(o && o.ring)) q.draw(el('ring' + s.id), { ms: 600 }); });
    return q;
  }
  // half of the shape folds over its line and lies on the other half (then the still picture is flat again)
  const clipHalf = (pts, p, u, side) => { const d = z => side * ((z[0] - p[0]) * -u[1] + (z[1] - p[1]) * u[0]), out = []; pts.forEach((a, i) => { const b = pts[(i + 1) % pts.length], da = d(a), db = d(b); if (da >= -1e-6) out.push(a); if ((da > 1e-6 && db < -1e-6) || (da < -1e-6 && db > 1e-6)) { const t = da / (da - db); out.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } }); return out; };
  function flapMo(q, host, half, p, deg, back) {
    const e = document.createElementNS(NS, 'polygon'); e.setAttribute('points', P2(half)); e.setAttribute('fill', '#f6a85e'); e.setAttribute('stroke', '#c2600f'); e.setAttribute('stroke-width', '4'); e.setAttribute('class', 'mo-x'); e.setAttribute('opacity', '0'); host.appendChild(e);
    const T = s => `rotate(${f1(deg)}deg) scaleY(${s}) rotate(${f1(-deg)}deg)`, or = { transformOrigin: `${f1(p[0])}px ${f1(p[1])}px`, transformBox: 'view-box' }, K = [[0, 1, 0], [0.03, 1, 0.95], [0.4, -1, 0.95], [0.62, -1, 0.95], [0.97, back ? 1 : -1, 0.95], [1, back ? 1 : -1, back ? 0 : 0.95]];
    q.to(e, K.map(([o, s, a]) => ({ offset: o, transform: T(s), opacity: a, ...or })), { ms: back ? 1900 : 1200 });
  }
  function foldMo(q, svg, s, i) {
    const G = geom(s.n, s.reg), ax = G.axes[i]; if (!ax) return; const a = (s.rot || 0) * D2R, w = p => { const x = p[0] * s.R * (s.kx || 1), y = p[1] * s.R * (s.ky || 1); return [s.x + x * Math.cos(a) - y * Math.sin(a), s.y + x * Math.sin(a) + y * Math.cos(a)]; };
    const p = w(ax.p), q2 = w([ax.p[0] + Math.cos(ax.a * D2R), ax.p[1] + Math.sin(ax.a * D2R)]), l = Math.hypot(q2[0] - p[0], q2[1] - p[1]), u = [(q2[0] - p[0]) / l, (q2[1] - p[1]) / l];
    flapMo(q, svg, clipHalf(G.poly.map(w), p, u, 1), p, Math.atan2(u[1], u[0]) / D2R, true);
  }
  const mirror = (pts, p, u) => pts.map(z => { const vx = z[0] - p[0], vy = z[1] - p[1], t = vx * u[0] + vy * u[1]; return [p[0] + 2 * t * u[0] - vx, p[1] + 2 * t * u[1] - vy]; });
  // a long list gets one pill for each thing, so the line can break
  const chips = t => t.replace(/<(\w+) class="(dm-[yoga])">([^<]{22,})<\/\1>/g, (x, el, c, v) => v.includes(', ') ? v.split(', ').map(z => `<${el} class="${c}">${z}</${el}>`).join(' ') : v.length > 34 ? `<b>${v}</b>` : x);
  function plan(kind, eq, L) {
    L = L.filter(Boolean).map(x => ({ ...x, say: chips(x.say) }));
    return { kind, eq, steps: L.map((x, i) => ({ say: x.say, run: S => { S.dm = x.D; }, mo: (q, svg) => { if (x.mo) x.mo(q, svg, i ? L[i - 1].D : null); else auto(q, svg, i ? L[i - 1].D : null, x.D); return q; } })) };
  }
  // laying out: one big shape; a row (or two) of shapes; labeled groups
  const one = (sh, o) => Object.assign({ id: 'a', n: sh.n, reg: sh.reg, rot: sh.rot || 0, x: PW / 2, y: 158, R: 116 }, o);
  const tight = z => { const G = geom(z.n, z.reg), w = [0, 1].map(k => Math.max(...G.poly.map(q => q[k])) - Math.min(...G.poly.map(q => q[k]))); return !!z.lt && typeof z.reg === 'string' && (G.angs.some(v => v > 180) || Math.min(...w) < (G.angs.length === 3 ? 1.1 : 0.7)); };
  function row(L, o) {
    const n = L.length, per = n <= 4 ? n : Math.ceil(n / 2), two = n > 4, cw = PW / Math.max(per, 2), R = two ? 50 : Math.min(cw * 0.37, 92);
    // a letter does not fit inside a thin shape or one with a corner that goes in: it goes above (one row) or at the left (two rows)
    const out = L.some(tight), at = q => two && (out && q.lt || q.ltt) ? Object.assign(q, { ltl: true }) : out && q.lt ? Object.assign(q, { ltt: true }) : q;
    return L.map((sh, i) => { const r = Math.floor(i / per), inRow = r ? n - per : per; return at(Object.assign({ id: 's' + i, n: sh.n, reg: sh.reg, rot: sh.rot || 0, x: PW / 2 + (i % per - (inRow - 1) / 2) * cw, y: two ? 62 + r * 168 : 140, R, nob: true, lt: sh.lt }, typeof o === 'function' ? o(sh, i) : o)); });
  }
  function group(L, G, o) {            // G: [{ t, ids, c }] -> boxes and the shapes in their places in them
    const k = G.length, bw = (PW - 12 * (k + 1)) / k, box = G.map((g, i) => ({ id: i, x: 12 + i * (bw + 12), y: 32, w: bw, h: 296, t: g.t, c: g.c || 'ogp'[i], fs: Math.min(28, (bw - 30) / (g.t.length * 0.62)) })), sh = [];
    G.forEach((g, i) => { const m = g.ids.length, c = m < 2 ? 1 : m < 5 ? 2 : 3, rs = Math.ceil(m / c), R = Math.min(52, bw / c * 0.4, 236 / rs * 0.42); g.ids.forEach((id, z) => { const s = L[id]; sh.push(Object.assign({ id: 's' + id, n: s.n, reg: s.reg, rot: s.rot || 0, x: box[i].x + bw * ((z % c) + 0.5) / c, y: 60 + 262 * (Math.floor(z / c) + 0.5) / rs, R, lt: s.lt, ltl: tight(s), c: s.c }, typeof o === 'function' ? o(s, id) : o)); }); });
    return { box, sh };
  }
  /* ---- the plans, by what the problem asks ---- */
  // agrees, but "6 + 6 + 6 + 6.24 cm" on a slide's step list is 24 cm (the space after the dot is lost)
  const okA = (I, v) => SM.agrees(I, v) || !I.exact && [].concat(v).every(x => new RegExp(`(^|\\D)${String(x).replace('.', '\\.')}(?!\\d)`).test([I.answer].concat(I.how).join(' ; ').replace(/(\d),(?=\d{3})/g, '$1')));
  // "Sides = 4" for an amount, "Circle: B" for words, "Is it a square? Yes" for a question
  const EQt = (l, v) => d => { const q = /[?:]$/.test(l), n = /[\d+×÷−]|sides|corners|vertices|triangles|lines|parts|pieces|angles?\b|perimeter|shaded|^side/i.test(l) && !/^(all|the parts|circle|because|equal|right angle$)/i.test(l); return `<span class="eq-op">${esc(l)}${q || n ? '' : ':'}</span>${n && !q ? '<span class="eq-op">=</span>' : ''}${TK.EQ.a(v, d)}`; };
  const nmv = k => nice(k), and = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  const lastHow = I => I.how.slice(-2).join(' ');
  const LET = 'ABCDEFGH';
  const lettersOf = I => { const t = I.exact ? I.answer.replace(/^circle /i, '').split(/[(;:]|\. /)[0] : ((I.how.join(' ').match(/(?:circle|fits:|with \d:)\s+((?:[A-H](?:, and |, | and )?)+)(?![a-z])/gi) || []).pop() || '').replace(/^\w+:?\s/, ''); const m = t.match(/\b[A-H]\b/g); return m ? m.map(x => LET.indexOf(x)) : null; };
  const nLet = I => { const m = I.text.match(/A\s?B(\s?C(\s?D(\s?E(\s?F(\s?G(\s?H)?)?)?)?)?)?/g); return m ? Math.max(...m.map(x => x.replace(/\s/g, '').length)) : 0; };
  const yn = I => { const m = (I.exact ? I.answer : I.how.slice().reverse().find(h => /\b(yes|no|true|false)\b/i.test(h)) || I.answer).match(I.exact ? /^\W*(yes|no|true|false)\b/i : /\b(yes|no|true|false)\b(?!.*\b(yes|no|true|false)\b)/i); return m ? /yes|true/i.test(m[1]) : null; };
  const ynWord = (I, v) => /true/i.test(I.text + I.answer) && !/yes/i.test(I.text + I.answer) ? (v ? 'True' : 'False') : v ? 'Yes' : 'No';
  const sameSet = (a, b) => a && b && a.length === b.length && a.every(x => b.includes(x));
  const cntSay = (n, w) => n <= 8 ? upto(n).join(', ') : `1, 2, 3 ... ${n}`;
  const shOf = (k, reg) => ({ n: k, reg: reg !== false, rot: 0 });

  // how many sides, corners, right angles: one shape (or 2 to 4, one at a time)
  function countPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low;
    if (!/how many|count|trace each|\bha(s|ve) +(\d+ )?(straight )?(sides|vertices|corners|right angles)|write how many|sides? *\.?$|attributes/.test(Q) || /(?<!this |the )shape has|draw|order|shaded|segments|sort|pattern|each term|perimeter|more vertices|more sides|straws|triangles in|squares in|fewer|sticks\.? to|build a|equal parts|how many parts/.test(Q)) return null;
    const nm = namesIn(Q.replace(/circle the name.*$/, '').replace(/2\. circle.*$/, '')).filter(x => !/^circle|vertex/.test(x.k) || /a circle|the circle/.test(Q)), wantName = /write (the )?name|circle the (name|shape)|it is an?\b|name (of )?the shape|name it/.test(Q);
    let S = L.slice(); const named = [...new Set(nm.map(x => x.k))];
    if (named.length === 1 && !wantName) S = [L.find(x => fits(named[0], x) && (named[0] !== 'quadrilateral')) || shOf(named[0] === 'quadrilateral' ? 'square' : named[0])];
    else if (named.length > 1 && named.length <= 4 && !wantName) S = named.map(k => L.find(x => fits(k, x)) || shOf(k));
    if (/quadrilateral has/.test(Q)) S = [L.find(x => fits('quadrilateral', x)) || shOf('quadrilateral')];
    const wR = /right angle/.test(Q), wS = /sides?\b|sticks/.test(Q.replace(/circle the shape with.*/, '')), wV = /vertic|vertex|corner|balls/.test(Q); if (!wR && !wS && !wV || /line|equal sides|angles? in the shape/.test(Q)) return null;
    if (S.length > 1) {
      if (S.length > 4 || wR || wantName && S.length > 1 && nLet(I) !== S.length) return null;
      const w = wV && !wS ? 'corner' : 'side', N = S.map(s => facts(s)).map(F => w === 'side' ? F.ns : F.nv), key = w === 'side' ? 'cs' : 'cv', both = wS && wV; if (!okA(I, N) || S.some(s => facts(s).curve)) return null;
      const vw = /vertic|vertex/.test(Q) ? 'vertex' : 'corner', W = w === 'side' ? 'side' : vw, D = (z, last) => ({ sh: row(S, (s, i) => ({ nob: false, [key]: i <= z ? true : 0, cv: both && i <= z ? true : key === 'cv' ? (i <= z ? true : 0) : 0, tag: i <= z ? pl(N[i], W) : null, tc: last ? 'a' : key === 'cs' ? 'o' : 'g', R: Math.min(88, 640 / S.length * 0.3) })) });
      const sum = /in all/.test(Q), tot = N.reduce((p, q) => p + q, 0); if (sum && !okA(I, tot)) return null;
      return plan('count each', EQt(sum ? `${N.join(' + ')}` : cap1(pl(2, W).replace('2 ', '')), sum ? String(tot) : N.join(', ')), S.map((s, i) => ({ say: `${i ? 'Then count' : 'Mark'} each ${W} of the ${nmv(s.n)}: ${(w === 'side' ? o : g)(cntSay(N[i]))}.` + (i === S.length - 1 && !sum && !both ? ` The numbers are ${a(N.join(', '))}.` + end(both ? 'Each corner is where 2 sides meet.' : `Each ${W} is counted one time.`, S.slice(-2).map((x, z) => `${cap1(an(nmv(x.n)))} has <b>${N[S.length - Math.min(2, S.length) + z]}</b>.`).join(' ')) : ''), D: D(i, i === S.length - 1 && !sum) }))
        .concat(sum ? [{ say: `Add: ${N.join(' + ')} = ${a(tot)}.` + end('In all means add.', `<b>${tot}</b> sides in all.`), D: { ...D(9), txt: [{ id: 1, x: 320, y: 306, t: `${N.join(' + ')} = ${tot}`, c: 'a' }] } }] : both ? [{ say: `Compare: the numbers are ${a('the same')}.` + end('Each corner is where 2 sides meet.', 'Same number of sides and corners.'), D: D(9, true) }] : []));
    }
    const s = S[0], F = facts(s); if (F.curve) return null;
    const nm0 = nmv(s.n), W = /corner|balls/.test(Q) && !/vert/.test(Q) ? 'corner' : 'vertex', sW = /stick/.test(I.answer + I.how.join(' ')) && /build/.test(I.key + I.text + (I.how[0] || '')) ? 'stick' : 'side', st = [], big = o2 => ({ sh: [one(s, o2)] });
    const v = []; if (wS) v.push(F.ns); if (wV) v.push(F.nv); if (wR) v.push(F.rt); if (!okA(I, v) && !(wantName && I.exact && !I.ans.length)) return null;
    const m = {}; let last = '';
    if (wS) { m.cs = 0; st.push({ say: `Look at the shape. A side is a straight line. Start at the top.`, D: big({}) }); st.push({ say: `Mark each side one time: ${o(cntSay(F.ns))}.`, D: big({ cs: true }) }); m.cs = true; last = `The last number is ${F.ns}: ${a(pl(F.ns, sW))}.`; }
    if (wV) { if (!wS) st.push({ say: `A ${W} is where 2 sides meet.`, D: big({}) }); st.push({ say: `Put a dot on each ${W}: ${g(cntSay(F.nv))}.`, D: big({ cs: wS ? true : 0, cv: true, nob: false }) }); m.cv = true; last = wS ? `${a(pl(F.ns, 'side'))} and ${a(pl(F.nv, W))}.` : `The last number is ${F.nv}: ${a(pl(F.nv, W))}.`; }
    if (wR) { if (!wS) st.push({ say: 'A right angle is a square corner. Test each corner with a paper corner.', D: big({}) }); st.push({ say: `Mark each corner that fits: ${g(cntSay(F.rt) || '0')}.`, D: big({ cs: m.cs, rt: true, cv: 0, ang: null, nob: false }) }); m.rt = true; last = wS ? `${a(pl(F.ns, 'side'))} and ${a(pl(F.rt, 'right angle'))}.` : `${a(pl(F.rt, 'right angle'))}.`; }
    const nameOk = wantName && !wR; if (nameOk) { const w = bestName(s, I); if (!w) return null; last += ` ${cap1(an(w).split(' ')[0])} ${F.ns}-sided shape like this is ${a(an(w))}.`.replace(/^ An? \d-sided shape like this is/, ` It is`); }
    const whys = wR ? (F.rt === 4 ? 'All 4 corners are square corners.' : 'Only square corners count.') : wS && !wV ? `We came back to the start, so we stop.` : wV && !wS ? `A shape has the same number of corners and sides.` : 'Each corner is where 2 sides meet.';
    st.push({ say: last + end(whys, wR ? `<b>${F.rt}</b> right ${F.rt === 1 ? 'angle' : 'angles'}.` : `A ${nm0} has <b>${v[0]}</b> ${wS ? 'sides' : W === 'vertex' ? 'vertices' : 'corners'}.`.replace(/^A (o)/, 'An $1')), D: big({ ...m, tag: wR ? pl(F.rt, 'right angle') : wantName ? bestName(s, I) : wS && wV ? `${F.ns} and ${F.nv}` : wS ? pl(F.ns, sW) : pl(F.nv, W), tc: 'a', y: 146, R: 104 }) });
    return plan(wR ? 'right angles' : wV && !wS ? 'corners' : 'sides', EQt(wR ? 'Right angles' : wS && wV ? 'Sides, corners' : wS ? (sW === 'stick' ? 'Sticks' : 'Sides') : W === 'vertex' ? 'Vertices' : 'Corners', v.join(', ')), st);
  }

  // the name the problem wants: the words it offers, else its answer's word, checked against the shape
  function bestName(s, I) {
    const A = namesIn(I.exact ? I.answer : I.answer + ' ' + lastHow(I)).map(x => x.k).filter(k => fits(k, s)); if (A.length) return nmv(A[A.length - 1]);
    const t = ((I.exact ? I.answer : lastHow(I)).toLowerCase().match(/\b(isosceles|scalene|equilateral)\b/) || [])[1]; if (t && fits(t + ' triangle', s)) return t + ' triangle';
    // no name on the slide's list: the picture's own name
    return !I.exact && !A.length && !namesIn(I.answer + ' ' + lastHow(I)).length && ['square', 'rectangle', 'triangle', 'pentagon', 'hexagon', 'octagon', 'circle', 'scalene triangle', 'isosceles triangle', 'equilateral triangle'].includes(s.n) && !/half circle/.test(I.low) ? nmv(s.n) : null;
  }
  const QUADK = ['square', 'rectangle', 'rhombus', 'parallelogram', 'trapezium', 'kite'];
  function namePlan(L, I) { if (!I.exact && L[0]) { const w = namesIn(SM.lower(I.how.slice(-1)[0] || '')).map(x => x.k); if (w.length === 1 && !fits(w[0], L[0])) return null; }
    const { o, g, a, y, end } = SM, Q = I.low;
    if (!/name (of |for )?(this |the )?(shape|triangle)|name the|name each|what (is this )?shape|(shape|this) (is this|called)|word that names|circle the (best )?name|which name|write the name|what is it|best name|shape is it|what type|name it|^circle the shape\b|what am i|equilateral\w* .*isosceles/.test(Q) || /draw|\bmake\b|sort|plot|next|different|shapes (can|do) you|fold|cut /.test(Q)) return null;
    const s = L.length === 1 ? L[0] : (() => { const A = namesIn(I.exact ? I.answer : lastHow(I)).map(x => x.k); return A.length ? L.find(x => A.includes(x.n)) || L.find(x => fits(A[A.length - 1], x)) : null; })(); if (!s) return null;
    const F = facts(s), nm = bestName(s, I); if (!nm) return null;
    const k = keyOf(nm), D = x => ({ sh: [one(s, x)] }), fin = (say, why, x) => ({ say: say + end(why, `It is ${an(nm).split(' ')[0]} <b>${nm}</b>.`), D: D({ ...x, tag: nm, tc: 'a', y: 142, R: 100 }) });
    if (F.curve) { if (k !== 'circle' && k !== 'oval') return null; return plan('name', EQt('The shape', nm), [{ say: 'Trace around the edge.', D: D({}) }, { say: `It is ${o('round')} all the way. It has no corners.`, D: D({ cs: true, nob: true }) }, fin(`The round shape is ${a(an(nm))}.`, 'A circle has no straight sides and no corners.', { cs: true, nob: true })]); }
    if (F.ns === 3 && /triangle/.test(k) && k !== 'triangle') {
      const two = /2 ways|and right|right.{0,12} and/.test(Q + ' ' + SM.lower(I.answer)); if (two) return null;
      const lens = TK.numsIn(Q).length >= 3 && /cm|sides of/.test(Q) ? TK.numsIn(Q).slice(0, 3) : null;
      if (k === 'right triangle') return plan('name triangle', EQt('The triangle', nm), [{ say: `Count the sides: ${o('1, 2, 3')}. It is a triangle.`, D: D({ cs: true }) }, { say: `Check the corners. One is a ${g('square corner')}.`, D: D({ rt: true }) }, fin(`1 right angle: ${a(an(nm))}.`, 'A right angle is a square corner.', { rt: true })]);
      const e = F.same === 3 ? 3 : F.same === 2 ? 2 : 0; let lab = null;
      if (lens) { const c = {}; lens.forEach(v => { c[v] = (c[v] || 0) + 1; }); const mx = Math.max(...Object.values(c)); if ((mx === 1 ? 0 : mx) !== e) return null; const pairV = +Object.keys(c).find(v => c[v] === mx), odd = +Object.keys(c).find(v => c[v] !== mx); lab = F.G.lens.map((l, j) => e === 2 ? (F.G.lens.filter(z => Math.abs(z - l) < 1e-3).length === 2 ? pairV : odd) : null); if (e !== 2) { const so = lens.slice().sort((p, q) => p - q), ord = F.G.lens.map((l, j) => [l, j]).sort((p, q) => p[0] - q[0]); lab = []; ord.forEach(([, j], z) => { lab[j] = so[z]; }); } lab = lab.map(v => v + ' cm'); }
      return plan('name triangle', EQt('The triangle', nm), [{ say: lens ? `The sides are ${and(lens.map(v => y(v + ' cm')))}.` : 'Look at the 3 sides. Are any the same length?', D: D({ lab }) }, { say: e ? `Mark the equal sides: ${o(e + ' equal sides')}.` : `Compare the sides: ${o('no equal sides')}.`, D: D({ lab, eq: e > 0, hi: e ? F.G.lens.map((l, j) => F.G.lens.filter(z => Math.abs(z - l) < 1e-3).length > 1 ? [j, 'o'] : null).filter(Boolean) : [[0, 'o'], [1, 'g'], [2, 'p']] }) }, fin(`${e ? e + ' equal sides' : 'No equal sides'}: ${a(nm)}.`, `${cap1(nm.split(' ')[0])} means ${e ? e + ' equal sides' : 'no equal sides'}.`, { lab, eq: e > 0 })]);
    }
    const st = [{ say: `Mark each side: ${o(cntSay(F.ns))}. It has ${pl(F.ns, 'side')}.`, D: D({ cs: true }) }];
    const opts = namesIn(Q).map(x => x.k).filter(x => QUADK.includes(x)), deep = F.ns === 4 && (QUADK.includes(k)) && (opts.length > 1 || !opts.includes(k) || k !== 'square' && k !== 'rectangle');
    if (deep) {
      const kin = /^k|^g1/.test(I.slug || '') ;void kin;
      if (k === 'square') st.push({ say: `Mark the equal sides: ${o('all 4 are equal')}.`, D: D({ eq: true }) }, { say: `Check the corners: ${g('4 right angles')}.`, D: D({ eq: true, rt: true }) }, fin(`4 equal sides and 4 right angles: ${a(an(nm))}.`, 'A rhombus does not need right angles. A square does.', { eq: true, rt: true }));
      else if (k === 'rectangle') st.push({ say: `Check the corners: ${g('4 right angles')}.`, D: D({ rt: true }) }, { say: `Compare the sides: ${o('2 long and 2 short')}. They are not all equal.`, D: D({ rt: true, eq: true }) }, fin(`4 right angles, sides not all equal: ${a(an(nm))}.`, 'A square has 4 equal sides. This shape does not.', { rt: true, eq: true }));
      else if (k === 'rhombus') st.push({ say: `Mark the equal sides: ${o('all 4 are equal')}.`, D: D({ eq: true }) }, { say: `Check the corners: ${g('no right angles')}.`, D: D({ eq: true, ang: ['g', 'g', 'g', 'g'] }) }, fin(`4 equal sides, no right angles: ${a(an(nm))}.`, 'A square needs right angles too.', { eq: true }));
      else if (k === 'parallelogram' || k === 'trapezium') { if (k === 'parallelogram' && F.rt + (F.eqs ? 1 : 0)) return null; st.push({ say: `Find sides that go the same way. Mark them with arrows: ${o(pl(F.pairs, 'pair'))} of parallel sides.`, D: D({ par: true }) }, fin(`${pl(F.pairs, 'pair')} of parallel sides${k === 'parallelogram' ? ', no right angles, sides not all equal' : ''}: ${a(an(nm))}.`, 'Parallel sides never meet.', { par: true })); }
      else st.push({ say: `Mark the equal sides: ${o('2 short, 2 long')}. Equal sides are next to each other.`, D: D({ eq: true }) }, fin(`This is ${a(an(nm))}.`, 'Equal sides meet at a corner in a kite.', { eq: true }));
    } else if (k === 'square') st.push({ say: `Compare the sides: ${g('all the same')}.`, D: D({ cs: true, nob: true, eq: true }) }, fin(`4 sides, all the same: ${a(an(nm))}.`, 'A square has 4 equal sides.', { eq: true }));
    else if (k === 'rectangle') st.push({ say: `Compare the sides: ${g('2 long and 2 short')}.`, D: D({ hi: [[0, 'g'], [2, 'g'], [1, 'o'], [3, 'o']] }) }, fin(`2 long sides, 2 short sides: ${a(an(nm))}.`, 'A rectangle has 4 square corners too.', { rt: true }));
    else st.push({ say: `Check: the sides are ${g('straight')} and the shape is closed.`, D: D({ cs: true, cv: true, nob: true }) }, fin(`${F.ns} straight sides: ${a(an(nm))}.`, `Every ${nm} has ${F.ns} sides.`, { cs: true }));
    return plan('name', EQt('The shape', nm), st);
  }
  // a shape with 6 straight sides: which name? (no picture: the shape is built side by side)
  function riddlePlan(L, I) {
    const { o, a, y, g, end } = SM, m = I.low.match(/(?:shape|polygon) (?:has|with) (\d|three|four|five|six|seven|eight) (?:straight )?(sides|vertices|corners|equal sides)/); if (!m || /draw|circle what|circle the shape\b|unequal|regular|sort|perimeter|not a |right angles|triangle\./.test(I.low) || nLet(I) > 2) return null;
    const n = NUMW[m[1]] || +m[1], k = keyOf(((namesIn(I.exact ? I.answer : I.answer + ' ' + lastHow(I)).pop()) || {}).k); if (!k) return null; let s = L.find(x => fits(k, x)) || shOf(k); if (facts(s).ns !== n) return null; if (/equal sides/.test(m[2]) && !facts(s).eqs) return null;
    const D = x => ({ sh: [one(s, x)] }), nm = nmv(k), noR = /no right angles/.test(I.low);
    return plan('riddle', EQt('The shape', nm), [{ say: `The clue is ${y(n + ' ' + (/equal/.test(m[2]) ? 'equal sides' : 'sides'))}. Start with 2 sides.`, D: D({ open: 2, fill: 'none' }) }, { say: `Draw more sides. Stop at ${n}.`, D: D({ open: n }) }, { say: `Count the sides: ${o(cntSay(n))}.`, D: D({ cs: true }) }, { say: `${cap1(an(nm).split(' ')[0])} shape with ${n} straight sides is ${a(an(nm))}.`.replace(/^An? shape/, 'A shape') + end(`Every ${nm} has ${n} sides${noR ? '' : ''}.`, `<b>${n}</b> sides: ${an(nm)}.`), D: D({ cs: true, tag: nm, tc: 'a', y: 142, R: 100 }) }]);
  }

  // what to look for, from the words: { t: the rule in words, test, mark: how the step shows it, tag }
  const upAx = s => { const G = geom(s.n, s.reg); return G.axes.map((x, i) => Math.abs((((x.a + (s.rot || 0)) % 180) + 180) % 180 - 90) < 1 ? i : -1).filter(i => i >= 0); };
  function ruleOf(q, forced) {
    const F = facts, ns = n => ({ t: `${n} straight sides`, short: `${n} sides`, test: s => F(s).ns === n, tag: s => F(s).curve ? 'round' : pl(F(s).ns, 'side'), mk: { cs: true }, do: 'Count the sides of each shape' });
    let m; if (/4 equal sides and 4 right angles/.test(q)) return nameRule('square');
    if ((m = q.match(/(\d|three|four|five|six|eight) (?:straight )?(corners|vertices)/))) { const n = NUMW[m[1]] || +m[1], w = m[2] === 'corners' ? 'corner' : 'vertex'; return { t: pl(n, w), short: pl(n, w), test: s => F(s).nv === n && !F(s).curve, tag: s => F(s).curve === true && !F(s).nv ? 'round' : pl(F(s).nv, w), mk: { cv: true }, do: `Count the ${m[2]} of each shape` }; }
    if ((m = q.match(/(\d|three|four|five|six|eight) (?:straight )?sides/))) return ns(NUMW[m[1]] || +m[1]);
    if (/more than 1 line of symmetry/.test(q)) return { t: 'more than 1 fold that matches', short: 'more than 1 line', test: s => F(s).sym > 1, tag: s => F(s).sym === Infinity ? 'many' : pl(F(s).sym, 'line'), mk: { symall: 1 }, do: 'Fold each shape. Count the folds that match' };
    if (/vertical line of symmetry/.test(q)) return { t: 'an up-down fold', short: 'a vertical line', test: s => upAx(s).length > 0, tag: s => upAx(s).length ? 'matches' : 'no match', mk: { symv: 1 }, do: 'Fold each shape on an up-down line. Do the halves match?' };
    if (/lines? of symmetry|symmetr/.test(q)) return { t: 'a fold that matches', short: 'a line of symmetry', test: s => F(s).sym > 0, tag: s => F(s).sym === Infinity ? 'many' : pl(F(s).sym, 'line'), mk: { symall: 1 }, do: 'Fold each shape. Do the halves match?' };
    if (/irregular polygon/.test(q)) return regRule(false); if (/regular polygon|which is regular|are regular/.test(q)) return regRule(true);
    if (/rectilinear/.test(q)) return { t: 'only square corners', short: 'only square corners', test: s => { const x = F(s); return !x.curve && x.G.angs.every(v => Math.abs(v - 90) < 1 || Math.abs(v - 270) < 1); }, tag: s => pl(F(s).rt, 'right angle').replace(/^0/, 'no').replace(' angle', ''), mk: { rt: true }, do: 'Test every corner with a square corner' };
    if (/2 pairs of parallel/.test(q)) return { t: '2 pairs of parallel sides', short: '2 pairs', test: s => F(s).pairs === 2, tag: s => pl(F(s).pairs || F(s).par.length, 'pair'), mk: { par: true }, do: 'Mark sides that go the same way' };
    if (/right angle/.test(q)) return { t: 'a square corner', short: 'a right angle', test: s => F(s).rt > 0, tag: s => F(s).rt ? pl(F(s).rt, 'right') : 'none', mk: { rt: true }, do: 'Check the corners of each shape' };
    if (/obtuse angle/.test(q)) return { t: 'a corner wider than a square corner', short: 'an obtuse angle', test: s => F(s).obt > 0, tag: s => F(s).obt ? pl(F(s).obt, 'obtuse').replace(/es$/, '') : 'none', mk: { obt: 1 }, do: 'Check the corners of each shape' };
    if (/all sides equal|multiply 1 side/.test(q)) return { t: 'all sides equal', short: 'all equal', test: s => F(s).eqs, tag: s => F(s).eqs ? 'all equal' : 'not equal', mk: { eq: true }, do: 'Compare the sides of each shape' };
    if (/quadrilateral/.test(q) && !/rectangles|rhombus/.test(q)) return { ...ns(4), name: 'quadrilateral' };
    if (/which shape is closed(?! with)/.test(q)) return { t: 'no gap: the line meets', short: 'no gap', test: s => F(s).odd !== 'not closed', tag: s => 'closed', mk: { cs: true, nob: true }, do: 'Trace around each shape. Look for a gap' };
    if (/polygon|closed with straight/.test(q)) return { t: 'only straight sides, and no gap', short: 'only straight sides', name: 'polygon', test: s => !F(s).curve, tag: s => F(s).curve ? 'curved' : 'straight', mk: { cs: true }, do: 'Trace the sides of each shape' };
    const N = namesIn(q).map(x => x.k), k = forced || N[0]; if (!k) return null;
    if (N.length > 1 && !forced && /(rectangles?, |rhombus\w*, )/.test(q)) return { t: '4 right angles or 4 equal sides', short: 'a match', test: s => N.some(z => fits(z, s)), tag: s => { const x = F(s); return x.rt === 4 && x.eqs ? 'both' : x.rt === 4 ? '4 right' : x.eqs ? '4 equal' : 'neither'; }, mk: { rt: true, eq: true }, do: 'Check the corners and the sides' };
    return nameRule(k);
  }
  const regRule = want => ({ t: want ? 'all sides equal and all angles equal' : 'sides or angles that are not all equal', short: want ? 'regular' : 'irregular', two: true, test: s => facts(s).regular === want && !facts(s).curve, tag: s => facts(s).regular ? 'regular' : 'irregular', mk: { eq: true }, do: 'Check the sides' });
  function nameRule(k) {
    const F = facts, nm = nmv(k);
    if (k === 'circle') return { name: nm, t: 'a round edge and no corners', short: 'round', test: s => s.n === 'circle', tag: s => s.n === 'circle' ? 'round' : F(s).curve ? 'curved' : pl(F(s).nv, 'corner'), mk: { cv: true }, do: 'Look for corners on each shape' };
    if (k === 'square') return { name: nm, t: '4 sides, all the same length', short: '4 equal sides', test: s => fits('square', s), tag: s => F(s).curve ? 'round' : pl(F(s).ns, 'side'), mk: { cs: true }, do: 'Count the sides of each shape', then: s => F(s).ns === 4, thenSay: '4 sides: are they all the same', thenTag: s => fits('square', s) ? 'all the same' : F(s).eqs ? 'no square corners' : 'not the same' };
    if (k === 'rectangle') return { name: nm, t: '4 sides: 2 long and 2 short', short: '2 long, 2 short', test: s => s.n === 'rectangle', tag: s => F(s).curve ? 'round' : pl(F(s).ns, 'side'), mk: { cs: true }, do: 'Count the sides of each shape', then: s => F(s).ns === 4, thenSay: '4 sides: find 2 long and 2 short', thenTag: s => s.n === 'rectangle' ? '2 long, 2 short' : F(s).eqs ? 'all the same' : 'no square corners', loose: s => fits('rectangle', s) };
    if (/isosceles|equilateral|scalene/.test(k)) return { name: nm, t: RULE[k], short: RULE[k], test: s => fits(k, s), tag: s => F(s).ns !== 3 ? 'not a triangle' : F(s).same === 1 ? 'none equal' : `${F(s).same} equal`, mk: { eq: true }, do: 'Mark the equal sides' };
    if (k === 'parallelogram') return { name: nm, t: RULE[k], short: '2 pairs', test: s => fits(k, s), tag: s => pl(F(s).pairs, 'pair'), mk: { par: true }, do: 'Mark the parallel sides' };
    if (k === 'semicircle' || k === 'oval' || k === 'kite' || k === 'star' || k === 'trapezium' || k === 'rhombus') return null;
    const n = { triangle: 3, pentagon: 5, hexagon: 6, octagon: 8, quadrilateral: 4 }[k]; if (!n) return null;
    return { name: nm, t: `${n} straight sides`, short: `${n} sides`, test: s => fits(k, s), tag: s => F(s).curve ? 'round' : pl(F(s).ns, 'side'), mk: { cs: true }, do: 'Count the sides of each shape' };
  }
  // the one that is different: every other shape has the same number of sides
  const oddRule = L => { const v = s => facts(s).curve ? 0 : facts(s).ns, N = L.map(v), k = [...new Set(N)]; if (L.length < 3 || k.length !== 2) return null; const one1 = k.find(x => N.filter(z => z === x).length === 1), t = x => x ? `${x} sides` : 'round'; if (one1 == null) return null; const most = k.find(x => x !== one1); return { t: one1 ? `${one1} sides. The others ${most ? `have ${most}` : 'are round'}` : 'a round edge. The others have straight sides', short: t(one1), test: s => v(s) === one1, tag: s => t(v(s)), mk: { cs: true }, do: 'Look at the sides of each shape', odd: true }; };
  const mkOf = (R, s) => R.mk.symall ? { sym: facts(s).sym === Infinity ? [0, 1, 2, 3] : s.G ? [] : geom(s.n, s.reg).axes.map((_, i) => i), lt: s.lt, ltt: true, fold: false } : R.mk.symv ? { sym: upAx(s), ltt: true } : R.mk.obt ? { ang: geom(s.n, s.reg).angs.map(v => v > 91 && v < 180 ? 'o' : null) } : R.mk;
  // Circle the ...: every shape is checked by the same rule, then the ones that fit get the ring
  function pickPlan(L, I) { if (/^circle each (vertex|corner)/.test(I.low)) return null;
    const { o, a, y, end } = SM, Q = I.low;
    if (!/circle|which|find|color/.test(Q) || /\bmake\b|sort|draw|how many|perimeter|true or false|line [ab]|circle equal|circle regular|circle the property|circle the name|circle the (label|rule|word|mistake)|2 mistakes|says|which angle|which line|horizontal|calculation|picture|pattern|next|above|below|left of|right of|position|front|more vertices|fewer|joins?\b|half|fourth|third|equal parts|cut |hold|2d|red\.|\bprint\b/.test(Q)) return null;
    const want0 = lettersOf(I), nl = I.exact && /\b[A-H]\b/.test(I.answer) || want0 && want0.length ? nLet(I) : 0, W = nl === L.length ? L.map((s, i) => ({ ...s, lt: LET[i] })) : L, q0 = Q.replace(/\bcircle (the|all|every|both|jaber|a\b)/, '$1').replace(/^circle\b/, '').replace(/circle (jaber's|what|it|your).*$/, '').replace(/ the (\w+ ?\w*) \((in|on|\d|left|right|middle|at|top).*$/, '').replace(/[abcdef]\)\s.*$/, ''); let S = W;
    const R = /different|odd one/.test(Q) ? oddRule(L) : ruleOf(q0); if (R && L.some(z => facts(z).odd)) { const t = R.tag; R.tag = z => facts(z).odd || t(z); } if (!R) return null;
    if (L.length < 2) return null; if (nl > 1 && nl !== L.length && /ABC/.test(I.text.replace(/\s/g, '')) && L.length !== nl) return null;
    let hit = S.map((s, i) => R.test(s) ? i : -1).filter(i => i >= 0); const all = /circle (all|every|the \w+s\b|both|2)|shapes|could be|color (the|all)|(circle|color|find) (the |both )?\d/.test(Q);
    const want = nl ? lettersOf(I) : null; if (R.loose && want && !sameSet(hit, want)) { hit = S.map((s, i) => R.loose(s) ? i : -1).filter(i => i >= 0); }
    const kn = Q.match(/(?:circle|find|color) (?:the |both )?([2-5]) (?!shapes that|answers)/); if (kn && hit.length !== +kn[1] || !kn && hit.length < 2 && /(?:circle|find|color|which) (?:all )?(?:the |both )?(circles|triangles|squares|rectangles|hexagons|shapes)\b/.test(Q)) return null; if (!hit.length || !all && hit.length > 1 || (want && !sameSet(hit, want))) return null; if (nl && !want) return null;
    if (!nl && !all) { const nm = namesIn(I.answer).map(x => x.k); if (nm.length && !nm.some(k => fits(k, S[hit[0]]))) return null; }
    const names = hit.map(i => S[i].lt || nmv(S[i].n)), res = nl ? and(names) : hit.length > 1 ? `${hit.length} shapes` : nmv(S[hit[0]].n), tg = (s, i) => ({ tag: R.tag(s), ...mkOf(R, s) });
    const who = R.name ? `${an(R.name)}` : 'the shape', st = [{ say: R.odd ? 'One shape is different. Look at every shape.' : R.name ? `${cap1(an(R.name))} has ${y(R.t)}.` : `We want ${hit.length > 1 || all ? 'each' : 'the'} shape with ${y(R.t)}.`, D: { sh: row(S, s => R.mk.symall || R.mk.symv ? { ltt: true } : {}) } }, { say: `${R.do}${/\?$/.test(R.do) ? '' : ':'} ${S.length < 5 ? o(S.map(R.tag).join(', ')) : ''}`.trim().replace(/:$/, '.').replace(/([^?])$/, (z, c) => /[.?]$/.test(z) ? z : z + '.'), D: { sh: row(S, tg) } }];
    let D2 = tg; const four = R.then ? S.map((s, i) => R.then(s) ? i : -1).filter(i => i >= 0) : [];
    if (R.then && four.length > (hit.length)) { D2 = (s, i) => four.includes(i) ? { tag: R.thenTag(s), tc: 'g', eq: true } : { ...tg(s), dim: true }; st.push({ say: `${R.thenSay}? Compare them.`.replace('short?', 'short.'), D: { sh: row(S, D2) } }); }
    if (R.two) { D2 = s => ({ eq: facts(s).eqs, ang: facts(s).eqs && !facts(s).eqa ? geom(s.n, s.reg).angs.map((v, j) => j % 2 ? 'o' : 'g') : null, rt: facts(s).eqs && facts(s).rt > 0, tag: R.tag(s) }); st[1] = { say: `Check the sides: ${o('are all the sides equal')}?`, D: { sh: row(S, s => ({ eq: facts(s).eqs, tag: facts(s).eqs ? 'equal' : 'not equal' })) } }; st.push({ say: 'Now check the angles of the shapes with equal sides.', D: { sh: row(S, D2) } }); }
    st.push({ say: `Circle ${nl || hit.length < 2 ? a(nl ? res : 'the ' + res) : a(hit.length + ' shapes')}.` + end(R.name ? `${hit.length > 1 ? 'They have' : 'It has'} ${R.t}.` : `${R.odd ? 'This shape has' : hit.length > 1 ? 'Only these shapes have' : 'Only this shape has'} ${R.t}.`, R.name && hit.length < 2 ? `The <b>${R.name}</b> has ${R.short}.`.replace('has round', 'is round') : `<b>${nl ? res : res}</b>: ${R.short}.`), D: { sh: row(S, (s, i) => ({ ...D2(s, i), ring: hit.includes(i), dim: !hit.includes(i) })) } });
    void who; void want; return plan('pick', EQt(nl ? 'Circle' : 'The shape', res), st);
  }
  // somebody says what the shape is (or the problem asks "Is it a ...?"): count, compare with the rule, then yes or no
  function claimPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low, w = yn(I); if (w == null || /always|can you|can it be|paint|sorted|correct|each one|every |joins|2 triangles|cuts|perimeter|same amount|half|fourth|symmetry|circle (the|all)|with \d sticks|this square is turned.*2|a \w+ is a \w+\.? |all |only shape|exactly|\bangle|join|regular|has 4 equal sides|cube|coordinates|polygon/.test(Q) && !/polygon\?|is (this|the) .{0,18}(regular|a polygon)/.test(Q)) return null;
    if (/regular/.test(Q)) return null;
    const c = (Q.match(/(?:says?:? ?(?:it is|["“]?(?:this is|it is))|is (?:it|this|this shape|the shape)( still)?|this is|drew|not) (not )?(?:an? )?(?:still )?(?:an? )?(\w+(?: triangle)?)/) || []); let k = keyOf(c[3]); const nk = namesIn(Q); if (!k && nk.length) k = nk[0].k; if (/polygon\?/.test(Q)) k = 'polygon'; if (!k) return null;
    const neg = /(says?|because).{0,40}\bnot an? /.test(Q) || /not a square\./.test(Q), T = k === 'polygon' ? (s => !facts(s).curve) : s => fits(k, s), truth = w === !neg;
    const s = L.find(x => T(x) === truth && (truth || x.n !== k)); if (!s) return null; const F = facts(s), nm = nmv(k), N = I.exact ? TK.numsIn(I.answer.replace(/a (triangle|square) (has|needs) \d.*/i, '')) : []; if (N.length && !F.curve && !N.includes(F.ns)) return null;
    if (/not straight|curved/.test(SM.lower(I.answer) + lastHow(I)) && !F.curve || /not closed/.test(SM.lower(I.answer))) return null;
    const need = k === 'polygon' ? 'only straight sides' : k === 'square' ? '4 sides, all the same' : k === 'rectangle' ? '4 sides and 4 square corners' : k === 'triangle' ? '3 straight sides' : RULE[k]; if (!need) return null;
    const D = x => ({ sh: [one(s, x)] }), who = I.claim ? I.claim.who : (I.text.match(/([A-Z][a-z]+) (?:says|drew)/) || [])[1], res = ynWord(I, w), st = [{ say: `${who && !neg ? `${who} says: ${an(nm)}. ` : ''}${cap1(an(nm))} needs ${y(need)}.`, D: D({}) }];
    if (F.curve) st.push({ say: `Trace the sides. One side is ${o('curved')}.`, D: D({ cs: true, nob: true }) }); else st.push({ say: `Count the sides: ${o(cntSay(F.ns))}.`, D: D({ cs: true }) });
    if (F.ns === 4 && k === 'square') st.push({ say: `Compare the sides: ${g(F.eqs ? 'all the same' : 'not all the same')}.`, D: D({ eq: true }) });
    if (F.rt === 4 && k === 'rectangle') st.push({ say: `Check the corners: ${g('4 square corners')}.`, D: D({ rt: true }) });
    const it = truth ? `It fits the rule. It is ${an(nm)}.` : F.curve ? `It has a curved side. It is not ${an(nm)}.` : `It has ${pl(F.ns, 'side')}, not ${k === 'polygon' ? 'straight sides' : RULE[k].match(/\d/)[0]}. It is not ${an(nm)}.`;
    if (!truth && !F.curve && k !== 'polygon' && +RULE[k].match(/\d/)[0] === F.ns) return null;
    st.push({ say: `${it} ${neg && truth ? `${who || 'That'} is wrong. ` : ''}${a(res)}.` + end(s.rot && truth ? 'Turning a shape does not change its sides.' : truth ? `Every ${nm} has ${need}.` : F.curve ? 'The sides must be straight.' : `${cap1(an(nm))} must have ${need}.`, truth ? `It is ${an(nm)}.` : `It is not ${an(nm)}.`), D: D({ cs: !F.curve || true, nob: F.curve, eq: k === 'square' && truth, y: 142, R: 100, tag: F.curve ? 'curved side' : pl(F.ns, 'side'), tc: 'a' }) });
    return plan('claim', EQt(neg ? (/right|agree/.test(Q) && who ? `Is ${who} right?` : `“Not ${an(nm)}”`) : `${cap1(an(nm))}?`, res), st);
  }
  // All squares are rectangles, a square is a rectangle; every name for a shape; always, sometimes, never
  const WHYN = { square: ['right angles and equal sides', { rt: true, eq: true }], rectangle: ['4 right angles', { rt: true }], rhombus: ['4 equal sides', { eq: true }], parallelogram: ['2 pairs of parallel sides', { par: true }], quadrilateral: ['4 straight sides', { cs: true, nob: true }], trapezium: ['1 pair of parallel sides', { par: true }] };
  function kindPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low, w = yn(I);
    if (/every name/.test(Q)) {
      const s = L[0], ks = ['quadrilateral', 'parallelogram', 'rectangle', 'rhombus', 'square'], yes = ks.filter(k => fits(k, s)), A = namesIn(I.answer.split('(')[0]).map(x => x.k); if (I.exact && A.length && !sameSet([...new Set(A)], yes)) return null; if (facts(s).ns !== 4) return null;
      const chip = (n, on) => ks.map((k, i) => ({ id: k, x: 500, y: 34 + i * 66, t: k, fs: 27, c: i >= n ? 'w' : yes.includes(k) ? (on ? 'a' : 'g') : 'n' })), F = facts(s), D = (x, n, on) => ({ sh: [one(s, { x: 180, y: 170, R: 122, ...x })], txt: chip(n, on) });
      const m1 = { cs: true, nob: true }, st = [{ say: `Count the sides: ${o('4 sides')}. It is a ${g('quadrilateral')}.`, D: D({ cs: true }, 1) }, { say: `Mark the parallel sides: ${o('2 pairs')}. It is a ${g('parallelogram')}.`, D: D({ par: true }, 2) },
        { say: F.rt === 4 ? `Check the corners: ${o('4 right angles')}. It is a ${g('rectangle')}.` : `Check the corners: ${o('no right angles')}. It is not a rectangle.`, D: D({ rt: true, ang: F.rt ? null : ['o', 'o', 'o', 'o'] }, 3) }, { say: F.eqs ? `Compare the sides: ${o('4 equal sides')}. It is a ${g('rhombus')}.` : `Compare the sides: ${o('not all equal')}. It is not a rhombus.`, D: D({ rt: true, eq: true }, 4) },
        { say: `${F.rt === 4 && F.eqs ? 'Right angles and equal sides: it is a square too.' : `It is not a square: ${F.rt !== 4 ? 'no right angles' : 'the sides are not all equal'}.`} It has ${a(yes.length + ' names')}.` + end('A shape can fit more than one rule.', `It has <b>${yes.length}</b> ${yes.length === 1 ? 'name' : 'names'}.`), D: D({ rt: true, eq: true }, 5, true) }]; void m1;
      return plan('every name', EQt('This shape', yes.length + ' names'), st);
    }
    let m = Q.match(/all (\w+?)e?s are (?:always )?(\w+?)e?s\b/) || Q.match(/(?:^|[.\s])an? (\w+) is (?:not )?an? (\w+)/); if (!m) return null; const A = keyOf(m[1]) || keyOf(m[1] + 'e'), B = keyOf(m[2]) || keyOf(m[2] + 'e'); if (!A || !B || !WHYN[B] || !WHYN[A] || /shape has/.test(Q)) return null;
    const sa = L.find(x => x.n === A) || shOf(A), sub = fits(B, sa), nA = nmv(A), nB = nmv(B), [why, mk] = WHYN[B], some = /always.{0,12}sometimes/.test(Q), because = /because it has|explain why/.test(Q);
    const back = fits(A, shOf(B)); let res; if (some) res = sub ? 'always' : back ? 'sometimes' : null; else res = because ? why : sub ? 'True' : 'False'; if (!res) return null;
    if (some ? !new RegExp(res, 'i').test(I.answer) : because ? !okA(I, TK.numsIn(why)) : w !== sub) return null;
    const sb = shOf(B), F = facts(sa), D = (l, x, z) => ({ sh: [one(sa, { id: 'a', x: 165, y: 145, R: 100, tag: nA, tc: 'o', ...l }), one(sb, { id: 'b', x: 475, y: 145, R: 100, tag: nB, tc: 'g', ...x })], txt: z });
    const got = sub ? why : B === 'square' ? (F.rt === 4 ? 'long and short sides' : F.eqs ? 'no right angles' : '') : B === 'rectangle' ? 'no right angles' : B === 'rhombus' ? 'long and short sides' : B === 'parallelogram' ? '1 pair only' : ''; if (!got) return null;
    const mA = { rt: F.rt > 0 && !!mk.rt, eq: !!mk.eq || !sub && /sides/.test(got), par: mk.par, cs: mk.cs, nob: true, ang: !sub && /no right/.test(got) ? ['p', 'p', 'p', 'p'] : null };
    return plan('kinds', EQt(some ? `${cap1(an(nA))} is ${an(nB)}` : because ? 'Because it has' : `All ${pl(2, nA).slice(2)} are ${pl(2, nB).slice(2)}`, res), [{ say: `${cap1(an(nB))} needs ${y(why === WHYN.square[0] ? '4 right angles and 4 equal sides' : why)}.`, D: D({}, { ...mk, nob: true }) }, { say: `Look at ${an(nA)}. It has ${o(got)}.`, D: D(mA, { ...mk, nob: true }) },
      some ? { say: `This ${nA} is not ${an(nB)}. Make the sides equal: now it is ${an(nB)}.`, D: D({ ...mA, n: B, reg: true, eq: true, tag: nA + ' too', rt: true }, { ...mk, nob: true }) } : null,
      { say: (some ? `So it is ${a('sometimes')} true.` : sub ? `Every ${nA} fits the rule. ${because ? `A ${nA} has ${a(why)}.` : a('True') + '.'}` : `This ${nA} does not fit the rule. ${a('False')}.`) + end(sub ? `Every ${nA} has ${why}.` : some ? `Only a ${nA} with 4 equal sides is a ${nB}.` : `One ${nA} that does not fit is enough.`, some ? `<b>Sometimes</b>, not always.` : sub ? `Every ${nA} is ${an(nB)}.` : `Not every ${nA} is ${an(nB)}.`), D: { ...D({ ...mA, ring: sub, ...(some ? { n: B, eq: true, tag: nA + ' too' } : {}) }, { ...mk, nob: true, ring: sub }) } }]);
  }
  // Regular or irregular: equal sides, then equal angles
  function regularPlan(L, I) {
    const { o, g, a, end } = SM, Q = I.low; if (!/regular/.test(Q) || /how many lines|perimeter|circle all|sort|draw|2 rules|circle the angle|length of|find the|has \d+ sides\. draw/.test(Q)) return null;
    const D = (l, L2) => ({ sh: l || L2 }); const word = f => f.regular ? 'regular' : 'irregular';
    if (/what makes/.test(Q)) { const T = [{ ...shOf('rhombus'), t: 'sides only' }, { ...shOf('rectangle'), t: 'angles only' }, { ...shOf('square'), t: 'both' }]; return plan('regular rule', EQt('Regular', 'equal sides and angles'), [{ say: `A rhombus has ${o('equal sides')}. Its angles are not equal: not regular.`, D: { sh: row(T, (s, i) => i ? { dim: true } : { eq: true, tag: 'sides', tc: 'o' }) } }, { say: `A rectangle has ${g('equal angles')}. Its sides are not equal: not regular.`, D: { sh: row(T, (s, i) => i === 2 ? { dim: true } : i ? { rt: true, tag: 'angles', tc: 'g' } : { eq: true, tag: 'sides', tc: 'o' }) } }, { say: `A square has both: ${a('all sides equal and all angles equal')}.` + end('Regular needs both.', 'Equal sides <b>and</b> equal angles.'), D: { sh: row(T, (s, i) => ({ eq: i !== 1, rt: i > 0, tag: ['sides', 'angles', 'both'][i], tc: 'oga'[i], ring: i === 2 })) } }]); }
    const alwaysT = /triangle is always regular/.test(Q); if (alwaysT) { const T = L.slice(0, 3); if (yn(I) !== false || T.every(s => facts(s).regular)) return null; return plan('regular', EQt('Always regular?', 'False'), [{ say: 'Regular means all sides equal and all angles equal. Look at some triangles.', D: { sh: row(T, {}) } }, { say: `Mark the equal sides: ${o(T.map(s => facts(s).same > 1 ? facts(s).same : 'none').join(', '))}.`, D: { sh: row(T, s => ({ eq: facts(s).same > 1, tag: facts(s).same > 1 ? `${facts(s).same} equal` : 'none equal' })) } }, { say: `Only one triangle has 3 equal sides. ${a('False')}.` + end('An equilateral triangle is the only regular triangle.', 'Not every triangle is regular.'), D: { sh: row(T, s => ({ eq: facts(s).same > 1, tag: facts(s).regular ? 'regular' : 'irregular', ring: facts(s).regular, dim: !facts(s).regular, tc: 'a' })) } }]); }
    if (L.length > 1 && (nLet(I) >= L.length || /word for each/.test(Q))) { const W = L.map((s, i) => ({ ...s, lt: LET[i] })), r = W.map(s => word(facts(s))); if (!W.every((s, i) => new RegExp(`${s.lt}[^;.]*\\b${r[i]}`, 'i').test(I.answer))) return null;
      return plan('regular', EQt('A and B', r.join(', ')), [{ say: 'Regular means all sides equal and all angles equal. Test both.', D: { sh: row(W, {}) } }, { say: `Check the angles: ${g('all right angles')}.`, D: { sh: row(W, { rt: true }) } }, { say: `Check the sides: ${o(W.map(s => facts(s).eqs ? 'equal' : 'not equal').join(', '))}.`, D: { sh: row(W, s => ({ rt: true, eq: true, tag: facts(s).eqs ? 'equal' : 'not equal' })) } }, { say: W.map((s, i) => `${s.lt} is ${a(r[i])}.`).join(' ') + end('Regular needs equal sides and equal angles.', W.map((s, i) => `${s.lt}: <b>${r[i]}</b>.`).join(' ')), D: { sh: row(W, (s, i) => ({ rt: true, eq: true, tag: r[i], tc: 'a' })) } }]); }
    const claim = /says|\?.*yes|polygon\?|is (a|the) \w+ (a )?regular/.test(Q) && !/regular irregular/.test(Q), wt = claim ? yn(I) : null; let s = L[0], F = facts(s);
    const A = SM.lower(I.answer), wantReg = claim ? (wt == null ? (/irregular/.test(A) ? false : /regular/.test(A) ? true : null) : wt) : /irregular/.test(A) ? false : /regular/.test(A) ? true : null; if (wantReg == null) return null;
    if (F.regular !== wantReg) { s = L.find(x => facts(x).regular === wantReg); if (!s || L.length < 2) { if (/5 equal sides/.test(Q) && !wantReg) s = L[0]; else return null; } F = facts(s); } if (F.regular !== wantReg || F.curve) return null;
    const fiveEq = /(\d) equal sides/.test(Q) && !F.eqs, D1 = x => ({ sh: [one(s, x)] }); if (fiveEq) return null; if (/point in/.test(A)) return null;
    const angs = F.eqa ? (F.rt ? { rt: true } : { ang: F.G.angs.map(() => 'g') }) : { ang: F.G.angs.map(v => v > 91 ? 'p' : v < 89 ? 'g' : 'y') }, res = claim ? ynWord(I, wantReg) : word(F);
    const lens = TK.numsIn(Q).length === 2 && F.ns === 4 && !F.eqs ? TK.numsIn(Q) : null, lab = lens ? [lens[0] + ' cm', lens[1] + ' cm'] : null;
    return plan('regular', EQt(claim ? 'Regular?' : 'The shape', res), [{ say: 'Regular means 2 things: all sides equal, and all angles equal.', D: D1({ lab }) }, { say: `Check the sides: ${o(F.eqs ? 'all equal' : 'not all equal')}.`, D: D1({ eq: true, lab }) }, { say: `Check the angles: ${g(F.eqa ? 'all equal' : 'not all equal')}.`, D: D1({ eq: true, lab, ...angs }) }, { say: (F.regular ? 'Both are equal.' : 'Regular needs both.') + ` It is ${a(word(F))}.${claim ? ` ${a(res)}.` : ''}` + end(F.regular ? 'All sides equal and all angles equal.' : F.eqs ? 'Equal sides are not enough.' : 'Equal angles are not enough.'.replace('Equal angles', F.eqa ? 'Equal angles' : 'Straight sides'), `It is <b>${word(F)}</b>.`), D: D1({ eq: true, ...angs, y: 140, R: 98, tag: word(F), tc: 'a' }) }]);
  }

  // sort into 2 or 3 groups, or put in order by the number of sides
  function sortPlan(L, I) {
    const { o, g, a, end } = SM, Q = I.low, W = L.map((s, i) => ({ ...s, lt: LET[i] })), A = I.exact ? I.answer : lastHow(I);
    if (/order/.test(Q) && /sides/.test(Q)) {
      if (nLet(I) !== L.length) return null; const N = W.map(s => facts(s).ns), ord = W.map((s, i) => i).sort((p, q) => N[p] - N[q]), res = ord.map(i => LET[i]).join(', '); if (new Set(N).size !== N.length) return null; const got = A.replace(/^.*order: ?/i, '').match(/\b[A-H]\b/g); if (!got || got.join(', ') !== res) return null;
      const tag = i => ({ tag: pl(N[i], 'side'), cs: N[i] > 0 }), R1 = row(W, (s, i) => tag(i)), R2 = row(ord.map(i => W[i]), {}), D2 = R2.map((z, p) => ({ ...z, ...tag(ord[p]), id: 's' + ord[p], tc: 'a' }));
      return plan('order', EQt('Fewest first', res), [{ say: 'We put the shapes in order: fewest sides first.', D: { sh: row(W, {}) } }, { say: `Count the sides of each shape: ${o(N.join(', '))}.`, D: { sh: R1 } }, { say: `Find the fewest: ${W[ord[0]].lt}. Then the next. Stop at the most.`, D: { sh: D2.map(z => ({ ...z, tc: 'o' })) } }, { say: `The order is ${a(res)}.` + end(`${ord.map(i => N[i]).join(', ')}: the numbers go up.`, `<b>${LET[ord[0]]}</b> has the fewest sides.`), D: { sh: D2 } }]);
    }
    if (!/\bsort\b|sorted|sorting rule|label for this group|which group/.test(Q) || /colou?r|2d shapes|3d|own rule|cube|size/.test(Q)) return null;
    const tail = I.text.replace(/^.*[A-H]{3,}/, '').toLowerCase(), F = s => facts(s), kinds = [];
    const PK = [[/not (?:an? )?triangles?/, 'not triangles', s => F(s).ns !== 3, 'not 3 sides'], [/triangles?/, 'triangles', s => F(s).ns === 3, '3 sides'], [/squares?/, 'squares', s => fits('square', s), '4 equal sides'], [/pentagons?/, 'pentagons', s => F(s).ns === 5, '5 sides'], [/hexagons?/, 'hexagons', s => F(s).ns === 6, '6 sides'], [/circles?/, 'circles', s => s.n === 'circle', 'round'], [/rectangles?/, 'rectangles', s => fits('rectangle', s), '4 right angles'],
      [/not (\d) sides/, null], [/(\d) sides/, null], [/(\d) sides/, null], [/straight/, 'straight sides', s => !F(s).curve, 'straight'], [/curved/, 'curved sides', s => F(s).curve, 'curved'], [/equilateral/, 'equilateral', s => F(s).ns === 3 && F(s).same === 3, '3 equal'], [/isosceles/, 'isosceles', s => F(s).same === 2, '2 equal'], [/scalene/, 'scalene', s => F(s).same < 2, 'none equal'], [/irregular/, 'irregular', s => !F(s).regular, 'irregular'], [/\bregular/, 'regular', s => F(s).regular, 'regular']];
    let q = (Q.match(/sort(?: the shapes)?: ?(.+?)\./) || [])[1] || ''; if (!q && !/wrong|right\?|correct|mistake|rule/.test(Q)) q = tail; q = q || Q.replace(/circle(?=\.| \d)/g, ''); if (/sort (the )?(triangles)/.test(Q)) q = tail;
    for (const [re, t, f, sh] of PK) { const m = q.match(re); if (!m) continue; if (t) kinds.push({ t, f, sh, at: m.index }); else { const n = +m[1], no = /^not/.test(m[0]); kinds.push({ t: m[0], f: s => (F(s).ns === n) !== no, sh: m[0], at: m.index }); } q = q.replace(re, x => '#'.repeat(x.length)); }
    kinds.sort((p, r) => p.at - r.at);
    const word = /straight|curved/.test(kinds.map(k => k.t).join()) ? s => F(s).curve ? 'curved' : 'straight' : /equilateral|scalene/.test(kinds.map(k => k.t).join()) ? s => F(s).same > 1 ? `${F(s).same} equal` : 'none equal' : /regular/.test(kinds.map(k => k.t).join()) ? s => F(s).regular ? 'both equal' : 'not both' : s => F(s).curve ? 'round' : pl(F(s).ns, 'side'), byE = /equal/.test(word(shOf('equilateral triangle'))) || /both/.test(word(W[0]));
    const tg = s => ({ tag: word(s), ...(byE ? { eq: true } : { cs: true }) }), row1 = row(W, {}), row2 = row(W, tg);
    // the sorted groups on the slide: which rule, or is the sort right?
    if (/label for this group/.test(Q)) { const hit = kinds.filter(k => W.every(k.f)); if (hit.length !== 1 || kinds.length < 2 || !okA(I, hit[0].t)) return null; const k = hit[0], X = W.map(s => ({ ...s, lt: null })), sq = k.t === 'squares';
      return plan('group label', EQt('The group', k.t), [{ say: 'Look at every shape in the group. What is the same?', D: { sh: row(X, {}) } }, { say: k.t === 'circles' ? `Trace each edge: ${o('round')} every time.` : `Count the sides of each shape: ${o(X.map(s => F(s).ns).join(', '))}.`, D: { sh: row(X, tg) } }, sq ? { say: `Compare the sides: ${g('all the same')}. Some are turned.`, D: { sh: row(X, s => ({ tag: '4 equal sides', tc: 'g', eq: true })) } } : null, { say: `They are all ${a(k.t)}.` + end(k.t === 'circles' ? 'A circle is round with no corners.' : `Every shape here has ${k.sh}.`, `All <b>${k.t}</b>.`), D: { ...group(X, [{ t: k.t, ids: X.map((_, i) => i), c: 'a' }], {}) } }]); }
    if (/sorting rule|how the shapes are sorted|write the (sorting )?rule/.test(Q)) { const key = s => F(s).curve ? 'circles' : F(s).ns === 4 && fits('square', s) && !W.some(z => F(z).ns === 4 && !fits('square', z)) ? 'squares' : pl(F(s).ns, 'side'), ks = [...new Set(W.map(key))]; if (ks.length !== 2) return null; const lab = ks, ids = lab.map(k => W.map((s, i) => key(s) === k ? i : -1).filter(i => i >= 0)), X = W.map(s => ({ ...s, lt: null })); if (!lab.every(l => { const n = l.match(/\d/); return n ? okA(I, +n[0]) || okA(I, { 3: 'triangles', 4: 'squares' }[n[0]] || '') : okA(I, l); })) return null;
      const G0 = group(X, ids.map((d, i) => ({ t: `group ${i + 1}`, ids: d })), {}), byS = /by shape/.test(Q); return plan('sort rule', EQt('Sorted', byS ? 'by shape' : lab.join(', ')), [{ say: 'Look at group 1. What is the same?', D: G0 }, { say: `Group 1: count the sides. ${o(ids[0].map(i => word(X[i])).join(', '))}.`, D: { box: G0.box, sh: G0.sh.map(z => ids[0].includes(+z.id.slice(1)) ? { ...z, cs: true, nob: true } : z) } }, { say: `Group 2: ${g(ids[1].map(i => word(X[i])).join(', '))}.`, D: { box: G0.box, sh: G0.sh.map(z => ({ ...z, cs: !F(z).curve || 0, nob: true })) } }, { say: `The rule is ${a(byS ? 'by shape' : lab.join(' and '))}.` + end('Every shape in a group is the same in one way.', byS ? 'Sorted by <b>shape</b>.' : `<b>${lab[0]}</b> and <b>${lab[1]}</b>.`), D: group(X, ids.map((d, i) => ({ t: lab[i], ids: d, c: 'a' })), {}) }]); }
    if (/sorted these|is \w+ right|correct|mistake/.test(Q)) { if (kinds.length !== 2) return null; const all3 = W.every(s => F(s).ns === 3) && /not triangles/.test(kinds.map(k => k.t).join()), names = kinds; let ids;
      if (all3) ids = [[0, 1], [2, 3].filter(i => i < W.length)]; else { const cut = W.findIndex(s => names[1].f(s)); if (cut < 1) return null; ids = [W.map((_, i) => i).filter(i => i < cut), W.map((_, i) => i).filter(i => i >= cut)]; }
      const X = W.map(s => ({ ...s, lt: null })), bad = ids.flatMap((d, z) => d.filter(i => !names[z].f(X[i]))), right = !bad.length, w = /mistake/.test(Q) ? null : yn(I); if (w != null && w !== right || /mistake/.test(Q) && !bad.length) return null; const res = w == null ? pl(bad.length, 'mistake') : ynWord(I, right), nn = /(\d) mistakes/.exec(Q); if (nn && +nn[1] !== bad.length) return null;
      const G0 = group(X, ids.map((d, i) => ({ t: names[i].t, ids: d })), {}), mark = (z, lim) => ids.slice(0, lim).some(d => d.includes(+z.id.slice(1))) ? { ...z, cs: true, nob: true } : z;
      return plan('check a sort', EQt(w == null ? 'Find' : 'Right?', res), [{ say: 'The label tells what must be in each group.', D: G0 }, { say: `${cap1(names[0].t)}: ${ids[0].map(i => o(names[0].t === 'squares' && F(X[i]).ns === 4 && !F(X[i]).eqs ? '2 long, 2 short' : word(X[i]))).join(' ')}`.replace(/$/, '.'), D: { box: G0.box, sh: G0.sh.map(z => mark(z, 1)) } }, { say: `${cap1(names[1].t)}: ${ids[1].map(i => g(word(X[i]))).join(' ')}.`, D: { box: G0.box, sh: G0.sh.map(z => mark(z, 2)) } }, { say: (bad.length ? `${bad.length === 1 ? 'One shape does' : `${bad.length} shapes do`} not fit the label. ` : 'Every shape fits its label. ') + `${a(res)}.` + end(bad.length ? cap1(bad.map(i => `the ${nmv(X[i].n)} is in the wrong group`).join('; ')) + '.' : `${cap1(names[0].t)} have ${names[0].sh}. ${cap1(names[1].t)} have ${names[1].sh}.`, bad.length ? 'Look for the one that does not fit.' : 'Every shape is in the right group.'), D: { box: G0.box, sh: G0.sh.map(z => bad.length ? { ...z, ring: bad.includes(+z.id.slice(1)), dim: !bad.includes(+z.id.slice(1)) } : { ...z, ring: false }) } }]); }
    const plain = !nLet(I) && !/\b[B-H]\b/.test(A), nmI = d => plain ? pl(d.length, 'shape') : and(d.map(i => LET[i])); if (!plain && nLet(I) !== L.length || kinds.length < 2) return null; if (plain) W.forEach(s => { s.lt = null; }); const ids = kinds.map(k => W.map((s, i) => k.f(s) ? i : -1).filter(i => i >= 0)); if (ids.flat().length > W.length || ids.some(d => !d.length)) return null; const rest = W.map((_, i) => i).filter(i => !ids.flat().includes(i));
    if (rest.length && !/no group/.test(I.answer)) return null; const ans = A.replace(/[·;]/g, '|'); if (!plain && (I.exact || /:/.test(A))) for (let z = 0; z < kinds.length; z++) { const seg = ans.split(/\||\. /).map(x => x.trim().replace(/^not an? /i, 'not ')).find(x => x.toLowerCase().startsWith(kinds[z].t.replace(/ sides$/, '').slice(0, 7))); if (!seg) return null; const got = (seg.split(':')[1] || '').match(/\b[A-H]\b/g); if (!got || !sameSet(got.map(x => LET.indexOf(x)), ids[z])) return null; }
    const G = group(W, kinds.map((k, i) => ({ t: k.t, ids: ids[i] })), {}), step = z => { const inn = ids.slice(0, z + 1).flat(), R = row(W, {}); void R; return { box: G.box, sh: G.sh.map(s => ({ ...s })).filter(s => inn.includes(+s.id.slice(1))) }; };
    return plan('sort', EQt('Sort', kinds.map((k, i) => `${k.t}: ${plain ? ids[i].length : ids[i].map(j => LET[j]).join(' ')}`).join('; ')), [{ say: `${byE ? 'Mark the equal sides of each shape' : /straight/.test(word(shOf('square'))) ? 'Look at the sides of each shape' : 'Count the sides of each shape'}: ${o(W.map(word).join(', '))}.`, D: { sh: row2 } }].concat(kinds.map((k, z) => ({ say: `${cap1(k.t)} (${k.sh}): move ${(z ? g : o)(nmI(ids[z]))}.`.replace(/\((.*?)\)/, (x, y2) => y2.toLowerCase() === k.t.toLowerCase() ? '' : x).replace(' :', ':'), D: step(z), mo: (q3, svg) => { const D = step(z), nw = D.sh.filter(s => ids[z].includes(+s.id.slice(1))); auto(q3, svg, { box: z ? G.box : [], sh: D.sh.map(s => nw.includes(s) ? { ...row1[+s.id.slice(1)] } : s) }, D); } })))
      .concat([{ say: `${kinds.map((k, z) => `${cap1(k.t)}: ${a(plain ? ids[z].length : ids[z].map(i => LET[i]).join(', '))}.`).join(' ')}` + end(plain ? `${ids.map(d => d.length).join(' + ')} = ${W.length}. Every shape is in a group.` : `${W.length} letters. ${rest.length ? `${and(rest.map(i => LET[i]))} fits no group.` : 'Each one is used 1 time.'}`, `${cap1(kinds[0].t)} here. ${cap1(kinds[1].t)} there.`), D: { box: G.box.map(b => ({ ...b, c: 'a' })), sh: G.sh } }]));
  }
  void row;
  // the distance round: every side gets its number, then we walk round and add
  const UN = { in: 'inches', inches: 'inches', inch: 'inches' };
  function perimPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low, T0 = I.text.replace(/,(?=\d{3})/g, '').replace(/ a\) .*$/, ''); if (!/perimeter|all the way around|distance around/.test(Q) && !/\d ?\+ ?\d.*=/.test(Q) || /distance around, or|which sum|circle all|write an expression|perimeter is$/.test(Q)) return null;
    const M = [...T0.replace(/(?:perimeter of|perimeter is) \d+(?:\.\d+)? ?\w+/gi, ' ').matchAll(/(\d+(?:\.\d+)?) ?(cm|mm|km|m|inches|inch|in)(?![b-z²])/g)].map(m => [+m[1], UN[m[2]] || m[2]]), u = (M[0] || [])[1] || ((T0.match(/perimeter (?:=|is) *(cm|mm|m|inches)/i) || T0.match(/= *(cm|mm|m|inches)\b/) || [])[1] || (/\binches\b/.test(T0) ? 'inches' : 'cm')); let V = M.map(m => m[0]); if (V.length === 6 && L[0] && facts(L[0]).ns === 3) V = V.slice(0, 3);
    const s0 = L[0], F0 = facts(s0), n = F0.curve ? 0 : F0.ns, given = (T0.match(/perimeter (?:of|is) (\d+(?:\.\d+)?)/i) || [])[1]; if (!n || /true false.*true false/.test(Q)) return null;
    const ex = T0.match(/(\d+) \+ (\d+)(?: \+ (\d+))?(?: \+ (\d+))?/); if (!V.length && ex) V = ex.slice(1).filter(Boolean).map(Number); if (!V.length && !given) { const m = I.answer.match(/(\d+) \+ (\d+) \+ (\d+)(?: \+ (\d+))?/); if (m && /ruler|marks/.test(Q)) V = m.slice(1).filter(Boolean).map(Number); }
    const mmcm = u === 'mm' && /in cm/.test(Q) ? V[0] : 0; if (mmcm) { if (V.some(v => v % 10)) return null; V = V.map(v => v / 10); }
    const U2 = mmcm ? 'cm' : u, w = v => `${v} ${U2}`, D = (s, x, t, tc) => ({ sh: [one(s, { y: 138, R: 104, ...x })], txt: t ? [{ id: 1, x: 320, y: 312, t, c: tc || 'w', fs: Math.min(30, 1000 / t.length) }] : null });
    // the length of one side, or the short side of a rectangle, from the perimeter
    if (given) {
      const P = +given;
      if (n !== 4 || fits('square', s0) || !V.length) { if (V.filter(v => v !== P).length) return null; const r = P / n, reg = shOf(s0.n); if (!okA(I, r) || !facts(reg).eqs) return null; const nm = nmv(s0.n); return plan('find 1 side', EQt(`${P} ÷ ${n}`, w(r)), [{ say: `The perimeter is ${y(w(P))}. That is all the way around.`, D: D(reg, { cs: true, nob: true }, `Perimeter ${w(P)}`, 'y') }, { say: `Count the equal sides: ${o(cntSay(n))}.`, D: D(reg, { cs: true }, `Perimeter ${w(P)}`, 'y') }, { say: `Share ${P} into ${n} equal sides: ${P} ÷ ${n} = ${g(r)}.`, D: D(reg, { cs: true, nob: true, lab: Array(n).fill('?'), labc: Array(n).fill('g') }, `${P} ÷ ${n} = ${r}`, 'g') }, { say: `Each side is ${a(w(r))}.` + end(`${n} × ${r} = ${P}. The sides are equal.`, `One side is <b>${r}</b> ${u}.`), D: D(reg, { lab: Array(n).fill(String(r)), labc: Array(n).fill('a') }, `${n} × ${r} = ${P}`, 'a') }]); }
      const b = V.find(v => v !== P), r = (P - 2 * b) / 2; if (!b || r <= 0 || !okA(I, r)) return null; const rr = clamp(b / r, 0.6, 2.4), K = { kx: rr >= 1 ? 1 : rr, ky: rr >= 1 ? 1.6 / rr : 1.6, R: 100 };
      return plan('find a side', EQt('The other side', w(r)), [{ say: `Two sides are ${y(w(b))}. The perimeter is ${y(w(P))}.`, D: D(shOf('rectangle'), { ...K, lab: [b, '?', b, '?'], labc: 'ygyg' }, `Perimeter ${w(P)}`, 'y') }, { say: `Add the 2 sides we know: ${b} + ${b} = ${o(2 * b)}.`, D: D(shOf('rectangle'), { ...K, lab: [b, '?', b, '?'], labc: 'ygyg', hi: [[0, 'o'], [2, 'o']] }, `${b} + ${b} = ${2 * b}`, 'o') }, { say: `Take it away: ${P} − ${2 * b} = ${g(P - 2 * b)}. That is the 2 other sides.`, D: D(shOf('rectangle'), { ...K, lab: [b, '?', b, '?'], labc: 'ygyg', hi: [[0, 'o'], [2, 'o'], [1, 'g'], [3, 'g']] }, `${P} − ${2 * b} = ${P - 2 * b}`, 'g') }, { say: `Share by 2: ${P - 2 * b} ÷ 2 = ${a(w(r))}.` + end('Opposite sides of a rectangle are equal.', `The side is <b>${r}</b> ${u}.`), D: D(shOf('rectangle'), { ...K, lab: [b, r, b, r], labc: 'yaya', hi: [[0, 'o'], [2, 'o'], [1, 'g'], [3, 'g']] }, `${b} + ${r} + ${b} + ${r} = ${P}`, 'a') }]);
    }
    if (!V.length) { if (/(\d+) × (\d+)|(\d+) cm = /.test(T0)) { const m = T0.match(/(\d+) × (\d+)/); V = [+m[2]]; } else return null; }
    const uq = [...new Set(V)], same = uq.length === 1 && (F0.eqs || fits('square', s0) || /equal|each side|regular|square/.test(Q));
    if (same) {
      const v = uq[0], P = Math.round(v * n * 1000) / 1000, nm = nmv(s0.n); if (!okA(I, P)) return null; const tf = I.tf != null ? ynWord(I, I.tf) : null, sums = upto(n).map(k => Math.round(k * v * 1000) / 1000);
      return plan('perimeter equal', EQt(`${n} × ${v}`, w(P)), [{ say: `The ${nm} has equal sides. Each side is ${mmcm ? `${y(mmcm + ' mm')} = ${y(w(v))}` : y(w(v))}.`, D: D(s0, { lab: F0.G.lens.map((_, j) => j ? null : v) }) }, { say: `Count the sides: ${o(cntSay(n))}. Write ${v} on each side.`, D: D(s0, { lab: Array(n).fill(v), cs: true, nob: true }, `${n} sides`, 'o') }, { say: `Go around and add ${v} each time: ${g(sums.join(', '))}.`, D: D(s0, { lab: Array(n).fill(v), cs: true, nob: true, hi: F0.G.lens.map((_, j) => [j, 'g']) }, n <= 6 ? Array(n).fill(v).join(' + ') : `${n} × ${v}`, 'g') }, { say: `The perimeter is ${a(w(P))}.${tf ? ` ${a(tf)}.` : ''}` + end(`${n} equal sides: ${n} × ${v} = ${P}.`, `All the way around is <b>${P}</b> ${U2}.`), D: D(s0, { lab: Array(n).fill(v), hi: F0.G.lens.map((_, j) => [j, 'g']) }, `${n} × ${v} = ${w(P)}`, 'a') }]);
    }
    if (n === 4 && fits('rectangle', s0)) {
      const [p, q] = uq; if (uq.length !== 2 || V.length > 4) return null; const b = Math.max(p, q), h = Math.min(p, q), P = Math.round(2 * (b + h) * 1000) / 1000; if (!okA(I, P)) return null; const rr = clamp(b / h, 1.15, 2.6), K = { ky: 1.6 / rr, R: 118 }, rs = shOf('rectangle'), add = [b, b + h, 2 * b + h, P].map(x => Math.round(x * 1000) / 1000);
      return plan('perimeter rectangle', EQt(`${b} + ${h} + ${b} + ${h}`, w(P)), [{ say: `One side is ${y(w(b))}. One side is ${y(w(h))}.`, D: D(rs, { ...K, lab: [b, h, null, null] }) }, { say: `Opposite sides are equal. Write ${o(b)} and ${g(h)} on the other sides.`, D: D(rs, { ...K, lab: [b, h, b, h], labc: 'yyog' }) }, { say: `Go around and add: ${b} + ${h} = ${add[1]}, + ${b} = ${add[2]}, + ${h} = ${P}.`.replace(new RegExp(`= ${P}\\.$`), '...'), D: D(rs, { ...K, lab: [b, h, b, h], labc: 'yyog', hi: [[0, 'o'], [1, 'g'], [2, 'o'], [3, 'g']] }, `${b} + ${h} + ${b} + ${h}`, 'w') }, { say: `The perimeter is ${a(w(P))}.` + end('Perimeter is all the way around: add all 4 sides.', `All the way around is <b>${P}</b> ${u}.`), D: D(rs, { ...K, lab: [b, h, b, h], labc: 'yyog', hi: [[0, 'o'], [1, 'g'], [2, 'o'], [3, 'g']] }, `${b} + ${h} + ${b} + ${h} = ${P}`, 'a') }]);
    }
    if (V.length === n && n >= 3) {
      let P = V.reduce((x, z) => x + z, 0); if (!okA(I, P)) return null; const so = V.slice(), lens = F0.G.lens, lab = []; if (n === 3) { const v2 = V.slice().sort((x, z) => x - z), od = lens.map((l, j) => [l, j]).sort((x, z) => x[0] - z[0]); od.forEach(([, j], z) => { lab[j] = v2[z]; }); } else so.forEach((v, j) => { lab[j] = v; });
      const run = []; let t = 0; lab.forEach((v, j) => { t += v; if (j && j < n - 1) run.push(`${t - v} + ${v} = ${t}`); }); const ex2 = lab.join(' + ');
      return plan('perimeter add', EQt(ex2, w(P)), [{ say: `The sides are ${lab.map(v => y(v)).join(' ')} ${u}. Start at one corner.`, D: D(s0, { lab }) }, { say: `Go around. Go along each side one time.`, D: D(s0, { lab, hi: lab.map((_, j) => [j, 'ogp'[j % 3]]) }, ex2) }, { say: `Add in order: ${o(run.join(', then '))}, then + ${lab[n - 1]}.`, D: D(s0, { lab, hi: lab.map((_, j) => [j, 'ogp'[j % 3]]) }, `${P - lab[n - 1]} + ${lab[n - 1]}`, 'o') }, { say: `The perimeter is ${a(w(P))}.` + end(`We added all ${n} sides.`, `All the way around is <b>${P}</b> ${u}.`), D: D(s0, { lab, hi: lab.map((_, j) => [j, 'ogp'[j % 3]]) }, `${ex2} = ${P}`, 'a') }]);
    }
    return null;
  }
  // opposite sides of a rectangle are equal
  function oppPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low; if (!/missing (side|length)|opposite sides|top \d+ cm/.test(Q) || !L.some(s => s.n === 'rectangle') || /perimeter|area/.test(Q)) return null;
    const V = [...I.text.matchAll(/(\d+) ?(cm|mm|m|in)(?=ab\b|[^a-z]|$)/g)].map(m => [+m[1], m[2]]), rs = shOf('rectangle'), D = x => ({ sh: [one(rs, { R: 118, ...x })] });
    if (!V.length) { if (!/equal or not equal/.test(Q)) return null; return plan('opposite sides', EQt('Opposite sides', 'equal'), [{ say: 'Opposite sides face each other.', D: D({}) }, { say: `The 2 ${o('long sides')} match.`, D: D({ hi: [[0, 'o'], [2, 'o']] }) }, { say: `The 2 ${g('short sides')} match.`, D: D({ hi: [[0, 'o'], [2, 'o'], [1, 'g'], [3, 'g']] }) }, { say: `Opposite sides of a rectangle are ${a('equal')}.` + end('They are the same length.', 'Opposite sides are <b>equal</b>.'), D: D({ eq: true, hi: [[0, 'o'], [2, 'o'], [1, 'g'], [3, 'g']] }) }]); }
    const u = V[0][1], v = [...new Set(V.map(x => x[0]))], both = /lengths a and b/.test(Q), b = v[0], h = v[1]; if (both && v.length !== 2 || !okA(I, both ? [b, h] : b)) return null; const rr = clamp(b / (h || b / 1.7), 1.3, 2.6), K = { ky: 1.6 / rr, y: 160 };
    return plan('opposite sides', EQt(both ? 'a, b' : 'Missing side', both ? `${b} ${u}, ${h} ${u}` : `${b} ${u}`), [{ say: 'The missing side is the "?". Find the side that faces it.'.replace('The missing side is the "?". Find the side that faces it.', both ? 'We want sides a and b. Find the side that faces each one.' : 'We want the side with the "?". Find the side that faces it.'), D: D({ ...K, lab: [`${b} ${u}`, h ? `${h} ${u}` : null, both ? 'a' : '?', both ? 'b' : null], labc: 'yyww' }) }, { say: `The bottom faces the top: ${o(`${b} ${u}`)}.`, D: D({ ...K, lab: [`${b} ${u}`, h ? `${h} ${u}` : null, both ? 'a' : '?', both ? 'b' : null], labc: 'yyww', hi: [[0, 'o'], [2, 'o']] }) }, both ? { say: `The left faces the right: ${g(`${h} ${u}`)}.`, D: D({ ...K, lab: [`${b} ${u}`, `${h} ${u}`, 'a', 'b'], labc: 'yyww', hi: [[0, 'o'], [2, 'o'], [1, 'g'], [3, 'g']] }) } : null, { say: (both ? `So a = ${a(`${b} ${u}`)} and b = ${a(`${h} ${u}`)}.` : `The missing side is ${a(`${b} ${u}`)}.`) + end('Opposite sides of a rectangle are equal.', 'Opposite sides are <b>equal</b>.'), D: D({ ...K, lab: [`${b} ${u}`, h ? `${h} ${u}` : null, `${b} ${u}`, both ? `${h} ${u}` : null], labc: 'yyaa', hi: [[0, 'o'], [2, 'o']].concat(both ? [[1, 'g'], [3, 'g']] : []) }) }]);
  }

  // lines of symmetry: every fold is made; the halves match or they do not
  const axA = (s, deg) => geom(s.n, s.reg).axes.findIndex(x => Math.abs(((x.a - deg) % 180 + 180) % 180) < 0.6);
  function symPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low; if (!/symmetr|cut|fold/.test(Q) || /circle (all )?the shapes|which line is vertical|other half|find the shapes|exactly 1|are both right|same shape|complete the/.test(Q) || !/symmetr/.test(Q)) return null; const s = L[0], F = facts(s), G = F.G, nm = nmv(s.n), D = x => ({ sh: [one(s, { y: 165, R: 126, ...x })] }), w = yn(I);
    const noFold = (line, t) => {           // the fold that does not match: the flap stays over, and sticks out
      const O = one(s, { y: 165, R: 126 }), P = G.poly.map(p => [O.x + p[0] * O.R, O.y + p[1] * O.R]), [A, B] = line(P), l = Math.hypot(B[0] - A[0], B[1] - A[1]), u = [(B[0] - A[0]) / l, (B[1] - A[1]) / l], half = clipHalf(P, A, u, 1), rest = clipHalf(P, A, u, -1), ex = 24, a1 = [A[0] - u[0] * ex, A[1] - u[1] * ex], b1 = [B[0] + u[0] * ex, B[1] + u[1] * ex], seg = [{ id: 'x', a: a1, b: b1, dash: true }], flap = mirror(half, A, u), deg = Math.atan2(u[1], u[0]) / D2R;
      const D0 = { sh: [O], seg }, D1 = { poly: [{ id: 'h', pts: half, c: 'n', nf: true, dash: true }, { id: 'r', pts: rest, c: 'b' }, { id: 'f', pts: flap, c: 'o' }], seg };
      return { D0, D1, mo: (q, svg) => { const f = svg.querySelector('[data-o="pf"]'), or = { transformOrigin: `${f1(A[0])}px ${f1(A[1])}px`, transformBox: 'view-box' }, T = k => ({ transform: `rotate(${f1(deg)}deg) scaleY(${k}) rotate(${f1(-deg)}deg)`, ...or }); q.wait(200); q.to(f, [T(-1), T(1)], { ms: 1300 }); }, t };
    };
    if (/how many|draw all|says.*circle has|has (?:_+ )?lines/.test(Q) || /has \d+ lines|a circle has/.test(Q)) {
      const k = namesIn(Q.replace(/a regular triangle.*?hexagon/, 'hexagon')).map(x => x.k), t = k.length ? L.find(x => fits(k[0], x) && x.n === k[0]) || L.find(x => fits(k[0], x)) || (k.length === 1 ? shOf(k[0]) : null) : s; if (!t) return null; const TF = facts(t), TG = TF.G, tn = nmv(t.n), E = x => ({ sh: [one(t, { y: 165, R: TF.ns > 4 || TF.curve ? 128 : 122, ...x })] });
      if (TF.sym === Infinity) { if (!/many|infinite|any/.test(I.answer + lastHow(I))) return null; const ff = I.tf != null || /true/.test(Q); return plan('count folds', EQt('Lines', 'many'), [{ say: 'Fold through the center. The halves match.', D: E({ sym: [2] }) }, { say: 'Turn the circle a little. Fold again. The halves match again.', D: E({ sym: [2, 1] }) }, { say: `Every line through the center works: ${o('many lines')}.`, D: E({ sym: [2, 1, 3, 0], fold: false }) }, { say: `A circle has ${a('many')} lines of symmetry.${ff ? ` ${a('False')}.` : ''}` + end('We can fold on any line through the center.', 'A circle has <b>many</b> lines.'), D: E({ sym: [2, 1, 3, 0] }) }]); }
      const N = TF.sym; if (!okA(I, N) || !N) return null; const corner = i => { const ax = TG.axes[i], u = [Math.cos(ax.a * D2R), Math.sin(ax.a * D2R)]; return TG.poly.some(p => Math.abs((p[0] - ax.p[0]) * -u[1] + (p[1] - ax.p[1]) * u[0]) < 1e-3); }, ids = TG.axes.map((_, i) => i); let G1 = ids.filter(i => !corner(i)), G2 = ids.filter(corner), nA = 'middle of a side to middle of a side', nB = 'corner to corner';
      if (TF.ns === 4 && G1.length === 2) nA = 'up and down, then across'; if (TF.ns % 2) { nB = 'corner to the middle of the side across'; } const st = [{ say: `A line of symmetry is a fold where ${y('both halves match')}.`, D: E({}) }], ln = (d, n0) => `${n0} ${n0 === 1 ? 'line' : 'lines'}`; let seen = [];
      const add = (G0, w2, c) => { if (!G0.length) return; if (G0.length > 4 || G0.length === 3 && TF.ns === 3) { const h1 = G0.slice(0, 1); st.push({ say: `Fold from ${w2}. The halves match: ${o('1 line')}.`, D: E({ sym: h1.slice(), symn: true }) }); seen = h1; st.push({ say: `Do it from every corner: ${g(upto(G0.length).join(', '))}.`, D: E({ sym: G0.slice(), symn: true, fold: false }) }); seen = G0.slice(); return; } const nx = seen.concat(G0); st.push({ say: `Fold ${/^up/.test(w2) ? w2 : 'from ' + w2}. The halves match: ${c(ln(0, G0.length))}.`, D: E({ sym: nx, symn: true, fold: G0.length > 2 ? 'first' : undefined, f0: seen.length }) }); seen = nx; };
      add(G1, nA, o); add(G2, nB, g); if (t.n === 'rectangle') { const nf = noFoldOf(t, P => [P[0], P[2]]); st.push({ say: `Try corner to corner. The corners do ${o('not')} meet. Not a line of symmetry.`, D: nf.D1, mo: nf.mo }); }
      st.push({ say: `Count the lines: ${a(N)}.` + end(TF.regular ? `All ${TF.ns} sides are equal: ${N} sides, ${N} lines.` : 'Every line is a fold where both halves match.', `A ${tn} has <b>${N}</b> ${N === 1 ? 'line' : 'lines'}.`.replace(/^A (o)/, 'An $1')), D: E({ sym: ids, symn: true, fold: false }) }); return st.length > 6 ? null : plan('count folds', EQt('Lines of symmetry', String(N)), st);
    }
    function noFoldOf(t, ln) { const O = one(t, { y: 165, R: 122 }), P = geom(t.n, t.reg).poly.map(p => [O.x + p[0] * O.R, O.y + p[1] * O.R]), [A, B] = ln(P), l = Math.hypot(B[0] - A[0], B[1] - A[1]), u = [(B[0] - A[0]) / l, (B[1] - A[1]) / l], half = clipHalf(P, A, u, 1), deg = Math.atan2(u[1], u[0]) / D2R; return { D1: { poly: [{ id: 'h', pts: half, c: 'n', nf: true, dash: true }, { id: 'r', pts: clipHalf(P, A, u, -1), c: 'b' }, { id: 'f', pts: mirror(half, A, u), c: 'o' }], seg: [{ id: 'x', a: [A[0] - u[0] * 22, A[1] - u[1] * 22], b: [B[0] + u[0] * 22, B[1] + u[1] * 22], dash: true }] }, mo: (q, svg) => { const f = svg.querySelector('[data-o="pf"]'), or = { transformOrigin: `${f1(A[0])}px ${f1(A[1])}px`, transformBox: 'view-box' }, T = k => ({ transform: `rotate(${f1(deg)}deg) scaleY(${k}) rotate(${f1(-deg)}deg)`, ...or }); q.wait(200); q.to(f, [T(-1), T(1)], { ms: 1300 }); } }; }
    if (/is the dashed line|is it a line of symmetry|does this|why \w+ is wrong/.test(Q)) {
      const no = w === false || /do not .*match/.test(SM.lower(I.answer + ' ' + lastHow(I))) || /why \w+ is wrong/.test(Q); if (w == null && !no) return null; const res = ynWord(I, !no);
      if (!no) { let i = s.n === 'square' && /diagonal/.test(I.answer) ? axA(s, 45) : axA(s, 90); if (i < 0) return null; return plan('fold', EQt('A line of symmetry?', res), [{ say: 'This is the line. Fold the shape on it.', D: D({ sym: [i], fold: false }) }, { say: `Fold it over. The halves ${g('match')}.`, D: { ...D({ sym: [i], fold: false }), again: 1 }, mo: (q, svg) => foldMo(q, svg, D({}).sh[0], i) }, { say: `Both halves match. ${a(res)}.` + end('Every corner meets a corner.', 'The halves <b>match</b>.'), D: D({ sym: [i], fold: false, y: 140, R: 100, tag: 'match', tc: 'a' }) }]); }
      const ln = s.n === 'right triangle' ? (/vertical/.test(Q) ? P => { const x = (P[0][0] + P[2][0]) / 2; return [[x, 30], [x, 300]]; } : P => [P[0], [(P[1][0] + P[2][0]) / 2, (P[1][1] + P[2][1]) / 2]]) : s.n === 'parallelogram' ? P => [[320, P[0][1]], [320, P[2][1]]] : F.ns === 4 && !F.eqs ? P => [P[0], P[2]] : null; if (!ln) return null; const nf = noFold(ln);
      return plan('fold', EQt(/why/.test(Q) ? 'The halves' : 'A line of symmetry?', /why/.test(Q) ? 'do not match' : res), [{ say: 'This is the line. Fold the shape on it.', D: nf.D0 }, { say: `Fold it over. A part ${o('sticks out')}.`, D: nf.D1, mo: nf.mo }, { say: `The halves do ${a('not match')}.${/why/.test(Q) ? '' : ` ${a(res)}.`}` + end('In a line of symmetry every corner meets a corner.', 'The halves do <b>not</b> match.'), D: { ...nf.D1, txt: [{ id: 1, x: 560, y: 40, t: 'no match', c: 'a', fs: 26 }] } }]);
    }
    if (/draw (the|a) (vertical )?lines? of symmetry/.test(Q)) {
      const X = L.slice(0, 4).map(z => ({ ...z })), ix = X.map(z => axA(z, 90)); if (ix.some(i => i < 0)) return null; const R1 = x => ({ sh: X.length > 1 ? row(X, x) : [one(X[0], { y: 165, R: 122, ...(typeof x === 'function' ? x(X[0], 0) : x) })] });
      return plan('draw the line', EQt('The line', 'down the middle'), [{ say: `Find the ${y('middle')} of the top.`, D: { ...R1({}), dot: R1({}).sh.map((z, i) => ({ id: i, x: z.x, y: z.y + Math.min(...geom(z.n, z.reg).poly.map(p => p[1])) * z.R, c: 'o' })) } }, { say: `Draw a straight line down. Fold on it: the halves ${g('match')}.`, D: R1((z, i) => ({ sym: [ix[i]] })) }, { say: `The line goes ${a('down the middle')}.` + end('The left half and the right half are the same.', 'Both halves <b>match</b>.'), D: R1((z, i) => ({ sym: [ix[i]], fold: false, ring: false })) }]);
    }
    return null;
  }

  // draw a shape: a corner, then side after side, back to the start
  function drawPlan(L, I) { if (/4 equal sides.*not regular/.test(I.low) && !(L[0] && L[0].n === 'rhombus')) return null;
    const { o, g, a, y, end } = SM, Q = I.low; if (!/\bdraw\b|make a (square|triangle)/.test(Q) || /last side of the perimeter|line of symmetry|lines of symmetry|other half|draw lines|draw (1|a|2) lines?|equal parts|pattern|next|each shape|in its group|15 sticks|above|copy|draw a box|dashed lines|crosses|1st|other way|squares\?/.test(Q)) return null;
    const m = Q.match(/draw (\d|two|three|a|an|the)? ?(different |tall, thin |small )?(.{0,40}?)(?=\.|$|\?)/) || [], cnt = /finish/.test(Q) ? 1 : NUMW[m[1]] || +m[1] || 1, nk = namesIn(m[3] || '').map(x => x.k); let not = /not (a |an )?(square|triangle|quadrilateral)/.test(Q), n = (Q.match(/(\d) (straight |equal )?(sides|vertices)/) || [])[1];
    let S = []; if (/last side|finish/.test(Q)) { const k = (namesIn(Q)[0] || {}).k; if (!k) return null; S = [shOf(k)]; } else if (nk.length && !/not (a|an|quad)/.test(m[3]) || nk.length && /that is not a square/.test(m[3]) && nk[0] !== 'square') { const k = nk[0]; if (cnt === 3 && k === 'quadrilateral') S = ['square', 'rectangle', 'trapezium'].map(z => shOf(z)); else if (cnt === 2 && k === 'quadrilateral') S = [shOf('square'), shOf('kite')]; else S = cnt === 2 ? [shOf(k), L.find((x, i) => i && fits(k, x)) || (k === 'triangle' ? shOf('right triangle') : k === 'hexagon' ? shOf('hexagon', false) : shOf(k))] : [/tall/.test(m[2] || '') ? shOf('isosceles triangle') : shOf(k)]; } else if (not || n) { const N = +n || 0; S = L.filter(x => { const F = facts(x); return !F.curve && (!N || F.ns === N) && (!/not (a |an )?square/.test(Q) || !fits('square', x)) && (!/or a rectangle/.test(Q) || !fits('rectangle', x)) && (!/not (a |an )?triangle/.test(Q) || F.ns !== 3) && (!/not quadri/.test(Q) || F.ns !== 4) && (!/equal sides/.test(Q) || F.eqs) && (!/not regular/.test(Q) || !F.regular); }).map(x => ({ ...x, rot: 0 })).slice(0, cnt); if (!S.length && N === 4 && /not a square/.test(Q)) S = [shOf('rectangle')]; if (!S.length && N) S = [shOf({ 3: 'triangle', 4: 'rectangle', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' }[N])]; }
    if (S.length !== cnt || !S.length || S.some(s => facts(s).curve)) return null; if (/quadrilaterals\. 2\./.test(Q)) return null;
    const sizes = [...I.text.matchAll(/(?:long|short|each) sides? (?:is )?(\d+) squares|(\d+) squares/gi)].map(z => +(z[1] || z[2])), box = s => { let w = 0, h = 0; if (fits('square', s)) w = h = sizes[0] || 3; else if (s.n === 'rectangle') { w = Math.max(...sizes, 0) || 4; h = sizes.length > 1 ? Math.min(...sizes) : 2; } return w ? { w, h } : null; };
    if (S.length > 1) { const same = S.every(s => s.n === S[0].n && s.reg === S[0].reg), nn = S.map(s => facts(s).ns), R = i => row(S, (s, j) => ({ open: j < i ? 99 : 0, fill: j < i ? PC.b[0] : 'none', cs: 0, tag: j < i ? (same ? pl(nn[j], 'side') : nmv(s.n)) : null, ...(same && j ? { R: 54 } : {}) })), e = /name/.test(Q) || !same; const sq = new Set(nn).size === 1;
      return plan('draw 2', EQt('Draw', same || sq && !e ? `${S.length} shapes, ${nn[0]} sides each` : S.map(s => nmv(s.n)).join(', ')), S.map((s, i) => ({ say: `${i ? 'Now a different one' : 'Draw the first shape'}: ${pl(nn[i], 'straight side')}. ${e ? `This is ${(i ? g : o)(an(nmv(s.n)))}.` : ''}`, D: { sh: R(i + 1).filter((_, j) => j <= i) } })).concat([{ say: `Count the sides of each: ${a(nn.join(', '))}.` + end(sq ? 'The shapes look different, but the number of sides is the same.' : 'Each shape is closed with straight sides.', sq ? `Each one has <b>${nn[0]}</b> sides.` : 'Straight sides. Closed shapes.'), D: { sh: R(9).map(z => ({ ...z, tc: 'a', cs: true, nob: true })) } }])); }
    const s = S[0], F = facts(s), nm = nmv(s.n), b = box(s), N = F.ns, u = b ? Math.min(46, 250 / b.h, 460 / b.w) : 0, K = b ? { R: b.w * u / 2, ky: s.n === 'rectangle' ? (b.h / b.w) * 1.6 : 1, y: 165 } : { y: 165, R: 126 }; let under = ''; if (b) { const x0 = 320 - b.w * u / 2, y0 = 165 - b.h * u / 2; for (let i = -Math.floor(x0 / u); x0 + i * u <= PW; i++) under += `<line x1="${f1(x0 + i * u)}" y1="0" x2="${f1(x0 + i * u)}" y2="${PH}" stroke="#d4dbe3" stroke-width="1.5"/>`; for (let i = -Math.floor(y0 / u); y0 + i * u <= PH; i++) under += `<line x1="0" y1="${f1(y0 + i * u)}" x2="${PW}" y2="${f1(y0 + i * u)}" stroke="#d4dbe3" stroke-width="1.5"/>`; }
    const D = (x, d) => ({ under, sh: [one(s, { ...K, fill: 'none', ...x })], dot: d }), v0 = one(s, K), G = F.G, p0 = G.verts[0], dot = [{ id: 0, x: v0.x + p0[0] * v0.R, y: v0.y + p0[1] * v0.R * (v0.ky || 1), c: 'g', r: 11 }], half = Math.ceil(N / 2), last = /last side/.test(Q), fin2 = /finish/.test(Q), wv = /vertices/.test(Q), rule = RULE[s.n] || `${N} straight sides`, asked = nk.length ? nm : `shape with ${N} sides`;
    const words = b ? (fits('square', s) ? `${b.w} squares each time` : `${b.w} across, then ${b.h} down`) : 'use a ruler', nmQ = /name/.test(Q) || !nk.length;
    const e2 = { say: `${N} straight sides, closed. ${last || fin2 ? `It is ${a(an(nm))}.` : nmQ ? `It is ${a(an(nm))}.` : `This is ${a(an(nm))}.`}${wv && /sides and/.test(Q) ? ` ${a(`${N} sides and ${N} vertices`)}.` : ''}` + end(`${cap1(an(nm))} has ${rule}.`, `<b>${N}</b> sides. Closed.`), D: D({ open: null, cs: true, cv: wv, fill: PC.b[0], R: K.R * (b ? 1 : 0.86), nob: false }) };
    if (last || fin2) { const op = last ? N - 1 : N - 2; return plan('finish it', EQt('Finish it', an(nm)), [{ say: `Count the sides we have: ${y(op)}. ${cap1(an(nm))} needs ${y(N)}.`, D: D({ open: op }, null) }, { say: `Find the 2 open ends.`, D: D({ open: op }, [0, op].map((j, i) => ({ id: i, x: v0.x + G.verts[j][0] * v0.R, y: v0.y + G.verts[j][1] * v0.R * (v0.ky || 1), c: 'o', r: 12 }))) }, { say: `Draw ${last ? 'a straight line from end to end' : 'the last 2 sides. End at the open end'}.`, D: D({ open: N }) }, e2]); }
    return plan('draw', EQt('Draw', nk.length ? an(nm) : an(nm)), [{ say: `${cap1(an(asked))}${nk.length ? ` has ${y(rule)}` : ` must have ${y(N + ' straight sides')}`}. Start with a dot.`.replace('A shape with ' + N + ' sides must have', 'The shape must have'), D: D({ open: 0 }, dot) }, { say: `Draw straight sides: ${o(upto(half).join(', '))}. ${cap1(words)}.`, D: D({ open: half }, dot) }, { say: `Keep going: ${o(upto(N).slice(half).join(', '))}. Go back to the start dot.`, D: D({ open: N }, dot) }, e2]);
  }
  // pattern blocks on the triangle grid: (a, b) -> a steps right, b steps up and right. Every set covers its outline exactly
  const LT = (O, u) => p => [O[0] + (p[0] + p[1] / 2) * u, O[1] - p[1] * u * 0.8660254];
  const HEX6 = [[1, 0], [0, 1], [-1, 1], [-1, 0], [0, -1], [1, -1]], BC = { triangle: 'G', rhombus: 'B', trapezoid: 'R', hexagon: 'Y', square: 'O' };
  const SETS = {
    'triangle 2': { all: [[0, 0], [2, 0], [0, 2]], p: [['trapezoid', [[0, 0], [2, 0], [1, 1], [0, 1]]], ['triangle', [[0, 1], [1, 1], [0, 2]]]] },
    'triangle 3': { all: [[0, 0], [2, 0], [0, 2]], p: [['triangle', [[0, 0], [1, 0], [0, 1]]], ['rhombus', [[1, 0], [1, 1], [0, 2], [0, 1]]], ['triangle', [[1, 0], [2, 0], [1, 1]]]] },
    'triangle 4': { all: [[0, 0], [2, 0], [0, 2]], p: [['triangle', [[0, 0], [1, 0], [0, 1]]], ['triangle', [[1, 0], [1, 1], [0, 1]]], ['triangle', [[1, 0], [2, 0], [1, 1]]], ['triangle', [[0, 1], [1, 1], [0, 2]]]] },
    'triangle hex': { all: [[0, 0], [3, 0], [0, 3]], p: [['hexagon', [[1, 0], [2, 0], [2, 1], [1, 2], [0, 2], [0, 1]]], ['triangle', [[0, 0], [1, 0], [0, 1]]], ['triangle', [[2, 0], [3, 0], [2, 1]]], ['triangle', [[0, 2], [1, 2], [0, 3]]]] },
    'hexagon 2': { all: HEX6, p: [['trapezoid', [[1, 0], [0, 1], [-1, 1], [-1, 0]]], ['trapezoid', [[-1, 0], [0, -1], [1, -1], [1, 0]]]] },
    'hexagon 3': { all: HEX6, p: [['rhombus', [[0, 0], [1, 0], [0, 1], [-1, 1]]], ['rhombus', [[0, 0], [-1, 1], [-1, 0], [0, -1]]], ['rhombus', [[0, 0], [0, -1], [1, -1], [1, 0]]]] },
    'hexagon 2 triangles 2 rhombuses': { all: HEX6, p: [['rhombus', [[0, 0], [1, 0], [0, 1], [-1, 1]]], ['rhombus', [[0, 0], [-1, 1], [-1, 0], [0, -1]]], ['triangle', [[0, 0], [0, -1], [1, -1]]], ['triangle', [[0, 0], [1, -1], [1, 0]]]] },
    'hexagon 4 triangles 1 rhombus': { all: HEX6, p: [['rhombus', [[0, 0], [1, 0], [0, 1], [-1, 1]]]].concat([2, 3, 4, 5].map(i => ['triangle', [[0, 0], HEX6[i], HEX6[(i + 1) % 6]]])) },
    'hexagon 1 trapezoid 3 triangles': { all: HEX6, p: [['trapezoid', [[1, 0], [0, 1], [-1, 1], [-1, 0]]]].concat([3, 4, 5].map(i => ['triangle', [[0, 0], HEX6[i], HEX6[(i + 1) % 6]]])) },
    'hexagon 6': { all: HEX6, p: HEX6.map((v, i) => ['triangle', [[0, 0], v, HEX6[(i + 1) % 6]]]) } };
  function setPlan(key, I, x) {
    const { o, g, a, end } = SM, Z = SETS[key], big = key.split(' ')[0], n = Z.p.length, at = big === 'hexagon' ? LT([320, 165], 142) : LT(key === 'triangle hex' ? [152, 308] : [142, 308], key === 'triangle hex' ? 112 : 178), P = Z.p.map((p, i) => ({ id: i, pts: p[1].map(at), c: BC[p[0]], k: p[0] })), all = Z.all.map(at), c0 = cen(all);
    const base = { id: 'z', pts: all, c: 'w', dash: true }, D = (k, t, wh) => ({ poly: [base].concat(P.slice(0, k).map((p, i) => ({ ...p, lb: t ? i + 1 : null, fs: 34 }))).concat(wh ? [{ id: 'ring', pts: all, nf: true, c: 'w', s: PC.a[1], sw: 9, dr: 1 }] : []) });
    const fly = (f, t) => (q, svg) => { for (let i = f; i < t; i++) { const c = cen(P[i].pts), dx = (c[0] - c0[0]) * 0.9, dy = (c[1] - c0[1]) * 0.9, l = Math.hypot(dx, dy) || 1, m = Math.max(1, 110 / l); q.to(svg.querySelector(`[data-o="p${i}"]`), [{ opacity: 0, transform: `translate(${f1(dx * m)}px,${f1(dy * m)}px)` }, { opacity: 1, offset: 0.3, transform: `translate(${f1(dx * m)}px,${f1(dy * m)}px)` }, { opacity: 1, transform: 'translate(0,0)' }], { ms: 750 }); } };
    const kinds = []; Z.p.forEach(p => { const e = kinds.find(k => k.k === p[0]); if (e) e.n++; else kinds.push({ k: p[0], n: 1 }); }); const list = and(kinds.map(k => pl(k.n, k.k === 'rhombus' ? 'rhombus' : k.k))), st = [{ say: `Here is the outline of a${big === 'triangle' ? ' big' : ''} ${big}. Fill it. No gaps.`, D: D(0) }];
    // blocks of one kind go in together; a mixed set goes in block by block, in order
    const runs = []; Z.p.forEach((p, i) => { const r = runs[runs.length - 1]; if (r && r.k === p[0]) r.t = i + 1; else runs.push({ k: p[0], f: i, t: i + 1 }); });
    runs.forEach((r, i) => st.push({ say: `${i ? 'Then put' : 'Put'} in ${(i % 2 ? g : o)(pl(r.t - r.f, r.k))}.${r.t === n && n > 1 ? ' It is full.' : ''}`, D: D(r.t), mo: fly(r.f, r.t) }));
    st.push({ say: `Count the pieces: ${x && x.pick ? cntSay(n) + `. ${a(list)}.` : a(cntSay(n))}.`.replace('..', '.') + ` ${x && x.pick ? '' : `${a(pl(n, 'piece'))}.`}` + end(`The pieces fill the ${big} with no gaps.`, `<b>${n}</b> pieces make a ${big}.`), D: D(n, 1, 1), mo: (q, svg) => { P.forEach((_, i) => q.appear(svg.querySelectorAll(`[data-o="p${i}"] [data-m^="plb"]`), { ms: 260 })); q.draw(svg.querySelector('[data-o="pring"] path'), { ms: 700 }); } });
    return plan('blocks', EQt(x && x.pick ? `The ${big}` : 'Pieces', x && x.pick ? list : String(n)), st);
  }
  function blockPlan(L, I) {
    const Q = I.low, A = SM.lower(I.answer + ' ' + (I.exact ? '' : I.how.join(' '))), nn = L.map(s => s.n), has = k => nn.includes(k), T = (k, x) => SETS[k] && okA(I, x && x.pick ? [] : SETS[k].p.length) ? setPlan(k, I, x) : null;
    const mix = Q.match(/show (\d \w+) and (\d \w+)/), mk = mix && SETS[`hexagon ${mix[1]} ${mix[2]}`]; if (mk) return setPlan(`hexagon ${mix[1]} ${mix[2]}`, I, { pick: true });
    if (/2 trapezoids make/.test(Q) && /hexagon/.test(A)) return pieceMake();
    if (/^circle the 2 shapes that make the (big )?triangle/.test(Q) && has('trapezium')) return setPlan('triangle 2', I, { pick: true });
    if (!/pieces|make a hexagon|bigger triangle|make the hexagon/.test(Q) || /cut|square/.test(Q)) return null;
    if (/bigger triangle/.test(Q) && /hexagon and 3 triangles/.test(A)) return T('triangle hex'); if (/hexagon/.test(Q)) return /2 shapes/.test(Q) ? T('hexagon 2') : T('hexagon 3');
    if (has('hexagon')) return T('hexagon 6'); if (has('rhombus')) return T('triangle 3'); if (has('trapezium')) return T('triangle 2'); return T('triangle 4');
    function pieceMake() { const p = setPlan('hexagon 2', I, { pick: true }); p.eq = EQt('2 trapezoids', 'hexagon'); const { a, end } = SM; p.steps[p.steps.length - 1].say = `Trace around: 6 sides. The 2 trapezoids make ${a('a hexagon')}.` + end('The long sides are inside now.', '2 trapezoids make a <b>hexagon</b>.'); p.steps[0].say = 'We have 2 trapezoids. Put the long sides together.'; return p; }
  }
  // cut or fold a shape on a line: the new shapes slide apart
  function cutPlan(L, I) {
    const { o, g, a, end } = SM, Q = I.low, m = Q.match(/(cut|fold)(?: the (square|rectangle))?(?: on the line| corner to corner)?\b|draw 1 line\.? make (2 triangles)|(?:shapes the) (cut) makes|(pieces) in the square/); if (!m || /paper|equal parts|half|halves|fourth/.test(Q)) return null;
    const A = SM.lower(m[3] || I.answer + (I.exact ? '' : ' ' + I.how.join(' '))), src = m[2] || (/ in the (square)/.exec(Q) || [])[1] || (['square', 'rectangle'].includes((L[0] || {}).n) ? L[0].n : 'square'), fold = m[1] === 'fold' && !/corner/.test(Q), N = namesIn(A).map(x => x.k).filter(k => k !== src || /triangle/.test(k)), k = /triangle/.test(A) ? 'triangle' : N[0] || (L[1] && L[1].n); if (!['triangle', 'rectangle', 'square'].includes(k) || k === src) return null;
    const J = JOIN[`${k}s ${src}`]; if (!J) return null; const ws = `${k}s`, up = J[3], d = up ? { dx: 0, dy: 26 } : k === 'triangle' ? { dx: 44, dy: 30 } : { dx: 60, dy: 0 }, B = J[1].filter(p => J[0].some(z => z[0] === p[0] && z[1] === p[1])), cnt = /pieces in/.test(Q); if (B.length < 2) return null; if (cnt && !okA(I, 2)) return null;
    const cut = { id: 'c', a: B[0], b: B[1], dash: true }, W = { id: 'z', pts: J[2], c: 'b' }, P = (s, x) => [0, 1].map(i => ({ id: i, pts: J[i].map(p => [p[0] + (s ? (i ? 1 : -1) * d.dx : 0), p[1] + (s ? (i ? 1 : -1) * d.dy : 0)]), c: 'og'[i], ...x })), res = cnt ? '2' : fold ? an(k) : `2 ${ws}`, line = k === 'triangle' ? 'from corner to corner' : up ? 'across the middle' : 'down the middle', sd = k === 'triangle' ? '3 sides and 3 corners' : k === 'square' ? '4 equal sides' : '2 long sides and 2 short sides';
    if (fold) { const H = up ? 0 : 1, half = J[H], p0 = B[0], c1 = cen(half), bg = half.map(p => [320 + (p[0] - c1[0]) * 1.45, 160 + (p[1] - c1[1]) * 1.45]); return plan('fold it', EQt(`Fold the ${src}`, res), [{ say: `Find the middle of the ${src}. Fold on this line.`, D: { poly: [W], seg: [cut] } }, { say: `Fold one part over. It ${o('covers the other part')}.`, D: { poly: [{ ...W, c: 'w', dash: true }, { id: 1, pts: half, c: 'o' }], seg: [cut] }, mo: (q, svg) => { q.fade(svg.querySelector('[data-o="p1"]'), { ms: 200 }); flapMo(q, svg, J[1 - H], p0, up ? 0 : 90); } }, { say: `Look at the new shape. It has ${g(sd)}. It is ${a(an(k))}.` + end(`The fold makes 2 equal parts. We see 1.`, `I see ${an(k).split(' ')[0]} <b>${k}</b>.`), D: { poly: [{ id: 1, pts: bg, c: 'o', fr: { dx: c1[0] - 320, dy: c1[1] - 160, s: 1 / 1.45 } }, { id: 't', pts: bg, nf: true, c: 'w', s: PC.a[1], sw: 9, dr: 1 }] } }]); }
    return plan('cut it', EQt(cnt ? 'Pieces' : `The ${src}`, res), [{ say: `This is ${an(src)}. ${/draw/.test(Q) ? `Draw a line ${o(line)}.` : `The line goes ${o(line)}.`}`, D: { poly: [W], seg: [cut] } }, { say: `${m[1] === 'fold' ? 'Open it. Look at the 2 parts' : cnt ? 'Look at the 2 parts' : 'Cut on the line. Move the pieces apart'}.`, D: { poly: P(1) }, mo: (q, svg) => P(1).forEach((_, i) => q.to(svg.querySelector(`[data-o="p${i}"]`), [{ transform: `translate(${(i ? -1 : 1) * d.dx}px,${(i ? -1 : 1) * d.dy}px)` }, { transform: 'translate(0,0)' }], { ms: 900, with: i > 0 })) }, { say: (cnt ? `Count the pieces: 1, 2. ${a('2 pieces')}.` : `Each piece has ${sd}. We made ${a(res)}.`) + end(`1 line makes 2 pieces.`, cnt ? 'I see <b>2</b> pieces.' : `The ${src} makes <b>2 ${ws}</b>.`), D: { poly: P(1).map((p, i) => ({ ...p, lb: i + 1, fs: 34 })) } }]);
  }
  // shapes that look like a triangle but are not (a curved side; an open side), and equal sides with angles that are not equal
  function oddTri(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low, A = SM.lower(I.answer + ' ' + (I.exact ? '' : I.how.join(' ') + ' ' + I.tp)), P = [[320, 25], [470, 245], [170, 245]], qd = (p, c, q) => upto(21).map(i => { const t = (i - 1) / 20; return [(1 - t) * (1 - t) * p[0] + 2 * t * (1 - t) * c[0] + t * t * q[0], (1 - t) * (1 - t) * p[1] + 2 * t * (1 - t) * c[1] + t * t * q[1]]; });
    if (/4 equal sides/.test(Q) && /no right angles/.test(Q) && /name|what am i/.test(Q) && (!I.exact || /rhombus/.test(A))) return namePlan([shOf('rhombus')], { ...I, low: 'name this shape', answer: 'rhombus', exact: true });
    if (/rules? for a regular/.test(Q)) return regularPlan([shOf('square')], { ...I, low: 'what makes a regular polygon' });
    if (/5 equal sides/.test(Q) && /not (all )?equal/.test(Q) || /all the sides are equal, so it is regular/.test(Q) && I.tf === false) { if (/irregular|not/.test(A) === false) return null;
      const S = 130, h = S * 0.8660254, X = 320 - S / 2, Y = 175, H = [[320, Y - h], [X + S, Y], [X + S, Y + S], [X, Y + S], [X, Y]], tick = H.map((p, i) => { const q = H[(i + 1) % 5], mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, l = Math.hypot(q[0] - p[0], q[1] - p[1]), nx = -(q[1] - p[1]) / l * 13, ny = (q[0] - p[0]) / l * 13; return { id: i, a: [mx - nx, my - ny], b: [mx + nx, my + ny], w: 6 }; }), base = { id: 'z', pts: H, c: 'b' }, wg = i => { const p = H[(i + 4) % 5], q = H[(i + 1) % 5], v = H[i], a1 = Math.atan2(p[1] - v[1], p[0] - v[0]); let d = Math.atan2(q[1] - v[1], q[0] - v[0]) - a1; while (d < -Math.PI) d += 2 * Math.PI; while (d > Math.PI) d -= 2 * Math.PI; return [v].concat(upto(17).map(j => [v[0] + 34 * Math.cos(a1 + d * (j - 1) / 16), v[1] + 34 * Math.sin(a1 + d * (j - 1) / 16)])); }, W = [0, 1, 2, 3, 4].map(i => ({ id: 'w' + i, pts: wg(i), c: 'ogyyg'[i], sw: 4 })), tf = /true or false/.test(Q), T = [{ id: 'p', x: 480, y: 80, t: '60°', c: 'o', fs: 26 }, { id: 'q', x: 480, y: 235, t: '90°', c: 'y', fs: 26 }];
      return plan('equal sides only', EQt(tf ? 'True or false' : 'The shape', tf ? 'False' : 'irregular'), [{ say: `Regular needs 2 things: ${o('equal sides')} and ${g('equal angles')}.`, D: { poly: [base] } }, { say: `Mark the sides: ${o('all 5 are equal')}.`, D: { poly: [base], seg: tick } }, { say: `Look at the angles. Some are small and some are big: ${g('not equal')}.`, D: { poly: [base].concat(W), seg: tick, txt: T } }, { say: `Equal sides only. It is ${tf ? 'not regular. ' + a('False') : a('irregular')}.` + end('The angles must be equal too.', 'Equal sides <b>and</b> equal angles.'), D: { poly: [base].concat(W), seg: tick, txt: T } }]); }
    if (!/triangle|polygon/.test(Q) || /circle (the|all)|name/.test(Q)) return null; const cv = /(sides are|side is|has a|one) (not straight|curved)|curved side|sides must be straight/.test(A) || /one curved side/.test(Q), op = /not closed/.test(A); if (!cv && !op || op && cv || !L.length) return null; const semi = /polygon/.test(Q) && L[0].n === 'semicircle'; if (/polygon/.test(Q) && !semi) return null; const w = yn(I) == null && /must be straight/.test(A) && /true or false/.test(Q) ? false : yn(I); if (!/explain why|not a (triangle|polygon)/.test(Q) && w !== false) return null;
    const res = w === false ? ynWord(I, false) : 'not a ' + (semi ? 'polygon' : 'triangle'), nm = semi ? 'polygon' : 'triangle', R = 130, curve = semi ? arcPts(320, 235, 160, 160, 180, 360, 40) : qd(P[1], [320, 315], P[2]), S = semi ? [[[480, 235], [160, 235]], curve] : cv ? [[P[2], P[0]], [P[0], P[1]], curve] : [[P[2], P[0]], [P[0], P[1]], [P[1], [285, 245]]], body = semi ? curve : cv ? [P[2], P[0]].concat(curve) : [P[2], P[0], P[1], [285, 245]]; void R;
    const ln = (i, c, hot) => ({ id: 's' + i, pts: S[i], line: true, nf: true, c: 'w', s: PC[c][1], sw: hot ? 11 : 7, dr: 1 }), base = op ? S.map((_, i) => ({ ...ln(i, 'b'), dr: 0 })) : [{ id: 'z', pts: body, c: 'b' }], str = semi ? [0] : [0, 1], last = S.length - 1;
    return plan('not a ' + nm, EQt(w === false ? `A ${nm}?` : 'This shape', res), [{ say: `A ${nm} has ${y(semi ? 'only straight sides' : '3 straight sides')}. The sides must close.`, D: { poly: base } }, { say: `Trace the straight ${semi ? 'side' : 'sides'}: ${g(semi ? '1' : cv ? '1, 2' : '1, 2, 3')}.`, D: { poly: base.concat((op ? [0, 1, 2] : str).map(i => ({ ...ln(i, 'g', 1), id: 'g' + i }))) } }, { say: cv ? `Trace the last side: it is ${o('curved')}.` : `Look at the bottom: there is ${o('a gap')}.`, D: { poly: base.concat((op ? [0, 1, 2] : str).map(i => ({ ...ln(i, 'g', 1), id: 'g' + i }))).concat(cv ? [{ ...ln(last, 'o', 1), id: 'o' }] : []), dot: op ? [{ id: 1, x: 285, y: 245, c: 'o', r: 12 }, { id: 2, x: 170, y: 245, c: 'o', r: 12 }] : null } }, { say: `${cv ? 'A curved side is not straight' : 'The shape is not closed'}. It is ${w === false ? `not a ${nm}. ${a(res)}` : a(res)}.` + end(cv ? `Every side of a ${nm} is straight.` : 'All the sides must join.', cv ? `<b>Curved</b> side: not a ${nm}.` : `Not closed: not a ${nm}.`), D: { poly: base.concat(cv ? [{ ...ln(last, 'o', 1), id: 'o' }] : []), dot: op ? [{ id: 1, x: 285, y: 245, c: 'o', r: 12 }, { id: 2, x: 170, y: 245, c: 'o', r: 12 }] : null, txt: [{ id: 'n', x: 320, y: 318, t: cv ? 'curved side' : 'not closed', c: 'a' }] } }]);
  }
  // a shape turns to fit its space: turning does not change its sides
  function turnPlan(L, I) {
    const { o, g, a, end } = SM, Q = I.low; if (!/turn (it|the \w+)|it is turned/.test(Q) || /slide|flip|true or false|which way|make the|abc.*it is turned|find my/.test(Q) && !/turn it to make|turn the \w+ to make/.test(Q)) return null;
    const s = L[0], A = SM.lower(I.answer), nk = namesIn(A)[0]; if (!s || nk && !fits(nk.k, s)) return null; const F = facts(s); if (F.curve) return null; const G = geom(s.n, s.reg), to0 = L[1] && L[1].n === s.n ? L[1].rot : 0, from = s.rot, tall = s.n === 'rectangle' ? 90 : 0, to = to0 === from ? (tall || (from ? 0 : 180)) : to0, R = 92, tx = 470, sx = 165, Y = 165, nm = nmv(s.n);
    const outl = G.poly.map(p => { const c = Math.cos(to * D2R), z = Math.sin(to * D2R); return [tx + (p[0] * c - p[1] * z) * R, Y + (p[0] * z + p[1] * c) * R]; }), base = { id: 'z', pts: outl, c: 'w', dash: true, sw: 6 }, D = (x, rot, e) => ({ poly: [base], sh: [{ id: 'a', n: s.n, reg: s.reg, rot, x, y: Y, R, c: 'o', nob: false, ...e }] }), sq = s.n === 'square', deg = ((to - from) % 360 + 360) % 360, d = deg > 180 ? deg - 360 : deg;
    return plan('turn it', EQt('It fits', `turned ${nm}`), [{ say: `Here is the ${o(nm)}. Here is its space.`, D: D(sx, from) }, { say: 'Slide it to the space. It does not fit yet.', D: D(tx, from) }, { say: `Turn it. Stop when it ${g('fits')}.`, D: { ...D(tx, to), sh: [{ ...D(tx, to).sh[0], fr: { r: -d } }] } }, { say: `It fits. It has ${pl(F.ns, 'side')}. It is still ${a(an(nm))}.` + end('Turning does not change the sides.', `I turned it. It is still ${an(nm).split(' ')[0]} <b>${nm}</b>.`.replace('I turned it. ', '')), D: D(tx, to, { cs: true, c: 'o' }) }]);
  }
  // two pieces slide together; pieces inside a shape are counted; blocks fill a hexagon
  const RC = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], sect = (cx, cy, r, a0, a1) => [[cx, cy]].concat(arcPts(cx, cy, r, r, a0, a1, 24));
  const JOIN = {
    'triangles square': [[[220, 55], [420, 55], [220, 255]], [[420, 55], [420, 255], [220, 255]], RC(220, 55, 200, 200)], 'triangles rectangle': [[[170, 65], [470, 65], [170, 245]], [[470, 65], [470, 245], [170, 245]], RC(170, 65, 300, 180)],
    'triangles triangle': [[[320, 45], [320, 255], [130, 255]], [[320, 45], [510, 255], [320, 255]], [[320, 45], [510, 255], [130, 255]]], 'squares rectangle': [RC(160, 75, 160, 160), RC(320, 75, 160, 160), RC(160, 75, 320, 160)], 'rectangles square': [RC(215, 50, 210, 105), RC(215, 155, 210, 105), RC(215, 50, 210, 210), 1],
    'half circles circle': [arcPts(320, 155, 110, 110, 90, 270, 30), arcPts(320, 155, 110, 110, -90, 90, 30), arcPts(320, 155, 110, 110, 0, 360, 60)], 'quarter circles semicircle': [sect(320, 230, 160, 180, 270), sect(320, 230, 160, 270, 360), arcPts(320, 230, 160, 160, 180, 360, 40)] };
  const sidePills = (pts, d) => pts.map((p, i) => { const q = pts[(i + 1) % pts.length], c = cen(pts), m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; let nx = q[1] - p[1], ny = p[0] - q[0]; const l = Math.hypot(nx, ny); nx /= l; ny /= l; if ((m[0] - c[0]) * nx + (m[1] - c[1]) * ny < 0) { nx = -nx; ny = -ny; } return { id: 'c' + i, x: m[0] + nx * d, y: m[1] + ny * d, t: String(i + 1), c: 'o', fs: 24 }; });
  function joinPlan(L, I) {
    const { o, g, a, end } = SM, Q = I.low.replace('semicircles', 'half circles'), m = Q.match(/2 (triangles|half circles|quarter circles|squares|rectangles)\W*(?:always )?(?:make|join)|joins? (?:the )?2 (triangles|half circles|quarter circles|squares|rectangles)|push .*2 (squares)|shape (?:the )?2 (squares|triangles|rectangles) make/) ; if (!m || /draw/.test(Q)) return null;
    let w = [...Q.matchAll(/2 (triangles|half circles|quarter circles|squares|rectangles) (?:always )?make/g)].pop(); w = w ? w[1] : m[1] || m[2] || m[3] || m[4]; const A = SM.lower(I.exact ? I.answer : I.answer + ' ' + lastHow(I)), tf = I.tf != null && /true/.test(Q) ? I.tf : null;
    const rk = tf != null ? (A.match(/make an? (?:larger |big )?(\w+)/) || [])[1] : /half circle/.test(A) && /quarter/.test(w) ? 'semicircle' : (namesIn(A)[0] || {}).k || (/big triangle/.test(A) ? 'triangle' : null), k = rk === 'semicircle' ? rk : keyOf(rk), J = JOIN[w + ' ' + k]; if (!J) return null;
    const nm = k === 'semicircle' ? 'half circle' : nmv(k), one1 = w.replace(/s$/, ''), up = J[3], d = up ? { dx: 0, dy: 24 } : { dx: 90, dy: 0 }, P = (sp, x) => ({ poly: [{ id: 1, pts: J[0].map(p => [p[0] - (sp ? d.dx : 0), p[1] - (sp ? d.dy : 0)]), c: 'o' }, { id: 2, pts: J[1].map(p => [p[0] + (sp ? d.dx : 0), p[1] + (sp ? d.dy : 0)]), c: 'g' }], ...x }), F = facts(shOf(k)), claimed = tf != null ? (namesIn((I.claim || {}).say || Q).pop() || {}).k : null; if (tf != null && (!claimed || tf !== (claimed === k))) return null;
    const O = { id: 'z', pts: J[2], nf: true, s: PC.a[1], sw: 9, c: 'w', dr: 1 }, n = J[2].length, cv = F.curve, pills = cv ? null : sidePills(J[2], 28);
    return plan('join', EQt(`2 ${w}`, nm), [{ say: `We have ${o('1 ' + one1)} and ${g('1 more ' + one1)}.`, D: P(1) }, { say: `Slide them together. ${/triang/.test(w) && k !== 'triangle' ? 'The long sides join.' : cv ? 'The straight sides join.' : 'Side to side.'} No gaps.`, D: P(0) }, { say: cv ? (k === 'circle' ? `Trace the new shape: ${o('round')} all the way.` : `Trace the new shape: ${o('1 curved side and 1 straight side')}.`) : `Count the sides of the new shape: ${o(cntSay(n))}.${k === 'square' ? ' All the same.' : k === 'rectangle' ? ' 2 long, 2 short.' : ''}`, D: { poly: P(0).poly.concat([{ ...O, s: PC.o[1] }]), txt: pills } },
      { say: `The 2 ${w} make ${a(an(nm))}.${tf != null ? ` ${a(ynWord(I, tf))}.` : ''}` + end(cv ? 'The straight sides are inside now.' : `The new shape has ${n} sides.`, `2 ${w} make ${an(nm).split(' ')[0]} <b>${nm}</b>.`), D: { poly: P(0).poly.concat([O]), txt: (pills || []).map(z => ({ ...z })).concat([{ id: 'r', x: 320, y: 312, t: nm, c: 'a', fs: 28 }]) } }]);
  }
  const TRI = (() => { const B = [[320, 25], [500, 310], [140, 310]], m = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], [x, y, z] = B, xy = m(x, y), yz = m(y, z), xz = m(x, z); return { all: B, p: [[x, xy, xz], [xz, yz, z], [xz, xy, yz], [xy, y, yz]] }; })();
  const PARTS = { 'triangle square 4': { all: RC(200, 40, 260, 260), p: [[[200, 40], [460, 40], [330, 170]], [[460, 40], [460, 300], [330, 170]], [[460, 300], [200, 300], [330, 170]], [[200, 300], [200, 40], [330, 170]]] }, 'triangle triangle 4': TRI,
    'triangle rectangle 4': { all: RC(80, 60, 480, 240), p: [[[80, 60], [320, 60], [80, 300]], [[320, 60], [320, 300], [80, 300]], [[320, 60], [560, 60], [320, 300]], [[560, 60], [560, 300], [320, 300]]] }, 'square rectangle 3': { all: RC(65, 85, 510, 170), p: [0, 1, 2].map(i => RC(65 + i * 170, 85, 170, 170)) }, 'square square 4': { all: RC(190, 40, 260, 260), p: [0, 1, 2, 3].map(i => RC(190 + (i % 2) * 130, 40 + (i >> 1) * 130, 130, 130)) } };
  function insidePlan(L, I) {
    const { o, a, end } = SM, m = I.low.match(/count the (small )?(triangles|squares)(?: in the (?:big )?(\w+))?/); if (!m) return null; const w = m[2].replace(/s$/, ''), h = m[3] || 'square', X = Object.keys(PARTS).find(k => k.startsWith(`${w} ${h} `) && okA(I, +k.slice(-1))); if (!X) return null; const P = PARTS[X], n = P.p.length, D = z => ({ poly: P.p.map((p, i) => ({ id: i, pts: p, c: i < z ? 'og'[i % 2] : 'b', lb: i < z ? i + 1 : null, fs: 40 })) });
    return plan('count inside', EQt(cap1(m[2]), String(n)), [{ say: `The lines cut the ${h} into small ${m[2]}.`, D: { poly: [{ id: 'z', pts: P.all, c: 'b' }] } }, { say: `Touch and count each ${w}: ${o(cntSay(n))}.`, D: D(n), mo: (q, svg) => { q.fade(svg.querySelectorAll('[data-o^="p"]'), { gap: 0 }); P.p.forEach((_, i) => { const e = svg.querySelector(`[data-o="p${i}"]`); q.appear(e.querySelector('text'), { ms: 250 }); q.light(e.querySelector('path'), { ms: 350 }); }); } }, { say: `The last number is ${n}: ${a(pl(n, w))}.` + end(w === 'triangle' ? 'Each small shape has 3 sides.' : 'Each small shape has 4 equal sides.', `<b>${n}</b> ${m[2]} inside.`), D: { ...D(n), txt: [{ id: 1, x: 320, y: 318, t: pl(n, w), c: 'a', fs: 26 }].filter(() => X !== 'triangle triangle 4') } }]);
  }
  const HX = i => { const t = (i * 60 - 120) * D2R; return [320 + 148 * Math.cos(t), 166 + 148 * Math.sin(t)]; };
  function hexPlan(L, I) {
    const { o, g, a, end } = SM, Q = I.low; if (!/show \d/.test(Q) || !L.some(s => s.n === 'hexagon')) return null; const SZ = { triangle: 1, rhombus: 2, trapezoid: 3 }, want = [...Q.matchAll(/(\d) (triangle|rhombus|trapezoid)/g)].map(m => [+m[1], m[2]]).sort((p, q) => SZ[q[1]] - SZ[p[1]]); if (!want.length || want.reduce((s, [n, k]) => s + n * SZ[k], 0) !== 6) return null;
    const pcs = []; let at = 0; want.forEach(([n, k], z) => { for (let i = 0; i < n; i++) { const v = upto(SZ[k] + 1).map(j => HX(at + j - 1)); pcs.push({ id: pcs.length, pts: SZ[k] === 3 ? v : [[320, 166]].concat(v), c: 'ogp'[z], k }); at += SZ[k]; } });
    const base = { id: 'z', pts: upto(6).map(i => HX(i - 1)), c: 'w' }, seg = upto(6).map(i => ({ id: i, a: [320, 166], b: HX(i - 1), dash: true, w: 3, s: '#7b8896' })), D = k => ({ poly: [base].concat(pcs.filter(p => k.includes(p.k)).map((p, i) => ({ ...p, lb: null, fr: { dx: (cen(p.pts)[0] - 320) * 0.8, dy: (cen(p.pts)[1] - 166) * 0.8 } }))), seg }), D9 = k => { const x = D(k); x.poly.forEach(p => delete p.fr); return x; }, nm = want.map(([n, k]) => pl(n, k)).join(' and ');
    return plan('fill a hexagon', EQt('Hexagon', nm), [{ say: 'The dashed lines cut the hexagon into 6 equal triangles.', D: { poly: [base], seg } }].concat(want.map(([n, k], z) => ({ say: `${SZ[k] > 1 ? `Join ${SZ[k]} triangles: 1 ${k}` : 'Each small one is a triangle'}. Show ${(z ? g : o)(pl(n, k))}.`, D: D9(want.slice(0, z + 1).map(x => x[1])), mo: (q, svg) => { const X = D(want.slice(0, z + 1).map(x => x[1])).poly.map(p => p.k && p.k !== k ? { ...p, fr: null } : p); auto(q, svg, { poly: X.filter(p => p.k !== k), seg }, { poly: X, seg }); } }))).concat([{ say: `The hexagon is full: ${a(nm)}.` + end(`${want.map(([n, k]) => n > 1 && SZ[k] > 1 ? `${n} × ${SZ[k]}` : n * SZ[k]).join(' + ')} = 6 small triangles. No gaps.`, `${want.map(([n, k]) => `<b>${n}</b> ${k}${n > 1 ? (k === 'rhombus' ? 'es' : 's') : ''}`).join(' and ')}.`), D: { poly: [base].concat(pcs.map(p => ({ ...p, lb: want.find(x => x[1] === p.k)[0] > 1 ? pcs.filter(x => x.k === p.k).indexOf(p) + 1 : 1 }))) } }]));
  }
  // angles: the corners of a triangle make a straight line; a shape is cut into triangles; opposite angles match
  const wedge = (V, p, q, r) => { const A = Math.atan2(p[1] - V[1], p[0] - V[0]); let d = Math.atan2(q[1] - V[1], q[0] - V[0]) - A; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return { V, A, d, pts: [V].concat(upto(21).map(i => [V[0] + r * Math.cos(A + d * (i - 1) / 20), V[1] + r * Math.sin(A + d * (i - 1) / 20)])) }; };
  function anglePlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low, deg = [...I.text.matchAll(/(\d+)°/g)].map(m => +m[1]);
    if (/right angle is|size of a right angle/.test(Q)) { if (!okA(I, 90)) return null; const s = shOf('square'), D = x => ({ sh: [one(s, x)] }); return plan('right angle', EQt('Right angle', '90°'), [{ say: 'Each corner of a square is a right angle.', D: D({ rt: true }) }, { say: `All the way around is ${o('360°')}. A right angle is 1 of 4 equal turns.`, D: { poly: [0, 1, 2, 3].map(i => ({ id: i, pts: sect(320, 165, 140, i * 90 - 90, i * 90), c: i ? 'n' : 'o', lb: i ? null : '1' })) } }, { say: `360 ÷ 4 = 90. A right angle is ${a('90°')}.` + end('4 right angles make a full turn.', 'A right angle is <b>90</b> degrees.'), D: { poly: [0, 1, 2, 3].map(i => ({ id: i, pts: sect(320, 165, 140, i * 90 - 90, i * 90), c: i ? 'n' : 'o', lb: '90°', fs: 34 })) } }]); }
    const poly = L[0] && facts(L[0]).ns >= 5 ? facts(L[0]).ns : /quadrilateral|cut|2 triangles/.test(Q) && L[0] && facts(L[0]).ns === 4 && /angles/.test(Q) && !/parallelogram|exactly/.test(Q) && (!deg.length || /split the quadrilateral into 2 triangles/.test(Q)) ? 4 : 0;
    if (poly && /angle|triangles?/.test(Q) && !/right angle|obtuse|acute/.test(Q)) {
      const n = poly, t = n - 2, S = t * 180, F = n === 4 && typeof L[0].reg === 'string' ? L[0] : shOf({ 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' }[n]), P = geom(F.n, F.reg).poly.map(p => [320 + p[0] * 150, 168 + p[1] * 150]), each = /each angle|1 angle|one angle|find (angle )?a\b|size of/.test(Q) && /÷/.test(I.how.join(' ') + I.tp + I.answer), jt = /how many triangles|draw lines?|cut the/.test(Q) && !okA(I, S), tf = I.tf; const v = each ? S / n : jt ? t : S; if (!okA(I, v)) return null;
      const T = upto(t).map(i => ({ id: i, pts: [P[0], P[i], P[i + 1]], c: 'ogpy'[(i - 1) % 4], lb: i, fs: 30 })), base = { id: 'z', pts: P, c: 'b' }, sm = S.toLocaleString('en-US');
      return plan('angles in a polygon', EQt(jt ? 'Triangles' : each ? 'Each angle' : 'Sum of the angles', jt ? String(t) : v.toLocaleString('en-US') + '°'), [{ say: `Count the sides: ${o(pl(n, 'side'))}. Start at 1 corner.`, D: { poly: [base], dot: [{ id: 0, x: P[0][0], y: P[0][1], c: 'g', r: 12 }] } }, { say: `Draw a line to each far corner: ${pl(n - 3, 'line')}.`, D: { poly: [base], seg: upto(n - 3).map(i => ({ id: i, a: P[0], b: P[i + 1] })), dot: [{ id: 0, x: P[0][0], y: P[0][1], c: 'g', r: 12 }] } }, { say: `Count the triangles: ${n} − 2 = ${jt ? a(t) : g(t)}.` + (jt ? end('There are always 2 fewer triangles than sides.', `<b>${n}</b> sides, <b>${t}</b> triangles.`) : ''), D: { poly: T } },
        jt ? null : { say: `The angles in 1 triangle make 180°. ${t} × 180 = ${each ? g(sm + '°') : a(sm + '°')}.${tf != null && !each ? ` ${a(ynWord(I, tf))}.` : ''}` + (each ? '' : end('The triangles fill all the angles of the shape.', `<b>${t}</b> triangles make <b>${sm}</b> degrees.`)), D: { poly: T.map(p => ({ ...p, lb: '180°', fs: n > 6 ? 20 : 24 })) } }, each ? { say: `The ${n} angles are equal: ${sm} ÷ ${n} = ${a(v + '°')}.` + end('It is regular, so all the angles are equal.', `Each angle is <b>${v}</b> degrees.`), D: { sh: [one(F, { y: 165, R: 128, ang: Array(n).fill('g') })], txt: [{ id: 1, x: 320, y: 168, t: v + '°', c: 'a', fs: 30 }] } } : null]);
    }
    if (/triangle/.test(Q) && (/sum|add up|sum to/.test(Q) || deg.length === 3) && okA(I, 180)) {
      const A = deg.length >= 3 && deg[0] + deg[1] + deg[2] === 180 ? deg.slice(0, 3) : [70, 50, 60], num = deg.length >= 3, bw = 270, h = bw / (1 / Math.tan(A[1] * D2R) + 1 / Math.tan(A[2] * D2R)), k = Math.min(1, 180 / h), x0 = 320 - bw * k / 2, X = [x0, 200], Y = [x0 + bw * k, 200], Z = [x0 + h * k / Math.tan(A[1] * D2R), 200 - h * k]; if (deg.length === 3 && !num) return null;
      const W1 = [wedge(X, Z, Y, 58), wedge(Z, Y, X, 58), wedge(Y, X, Z, 58)], ord = [1, 0, 2], C = 'ogp', lab = (w, t) => { const m = w.A + w.d / 2; return [w.V[0] + 92 * Math.cos(m), w.V[1] + 92 * Math.sin(m)]; }; const ang = [A[1], A[0], A[2]];
      const T0 = { id: 'z', pts: [X, Y, Z], c: 'b' }, O = [320, 316]; let cur = Math.PI; const F2 = W1.map((w, i) => { const s = Math.abs(w.d), p = [O].concat(upto(21).map(j => [O[0] + 66 * Math.cos(cur + s * (j - 1) / 20), O[1] + 66 * Math.sin(cur + s * (j - 1) / 20)])); const st0 = w.d > 0 ? w.A : w.A + w.d; const r = (st0 - cur) / D2R; cur += s; const c1 = cen(p); void c1; return { p, r, from: w.V }; });
      void ord; void lab; const small = i => ({ id: i, pts: W1[i].pts, c: C[i] }), lbs = W1.map((w, i) => { const m = w.A + w.d / 2, q = i === 1 ? [w.V[0] + 52, w.V[1] - 4] : [w.V[0] + (i ? 52 : -52), w.V[1] - 14]; void m; return { id: 'L' + i, x: q[0], y: q[1], t: ang[i] + '°', c: C[i], fs: 24 }; }), D2 = { poly: [{ ...T0, c: 'n' }].concat(F2.map((f, i) => ({ id: 'w' + i, pts: f.p, c: C[i], fr: { dx: f.from[0] - O[0], dy: f.from[1] - O[1], cx: O[0], cy: O[1], r: ((f.r + 540) % 360) - 180 } }))), seg: [{ id: 'b', a: [190, 316], b: [450, 316], s: INK }], txt: num ? lbs : null }, D3 = { ...D2, poly: D2.poly.map(p => ({ ...p, fr: null })), txt: (num ? lbs : []).concat([{ id: 'x', x: 540, y: 296, t: '180°', c: 'a', fs: 30 }]) };
      return plan('angles in a triangle', EQt(num ? ang.slice().sort(() => 0) && A.join(' + ') : 'Angles in a triangle', '180°'), [{ say: num ? `The 3 angles are ${A.map(v => y(v + '°')).join(' ')}.` : 'Color the 3 corners of the triangle.', D: { poly: [T0, small(0), small(1), small(2)], txt: num ? lbs : null } }, { say: 'Tear off the 3 corners. Put them side by side.', D: D2 }, num ? { say: `Add: ${A[0]} + ${A[1]} = ${o(A[0] + A[1])}. Then + ${A[2]}.`, D: { ...D2, poly: D3.poly } } : null, { say: `They make a straight line: ${a('180°')}.` + end('A straight line is half a turn: 180°.', 'A triangle has <b>180</b> degrees.'), D: D3 }]);
    }
    if (/sum of the angles in the square|4 × 90/.test(Q) && okA(I, 360)) { const s = shOf('square'), D = (n, x) => ({ sh: [one(s, { y: 150, R: 118, rt: true })], txt: upto(n).map(i => ({ id: i, x: [240, 400, 400, 240][i - 1], y: [72, 72, 228, 228][i - 1], t: '90°', c: 'g', fs: 26 })).concat(x ? [{ id: 'x', x: 320, y: 315, t: x, c: 'a', fs: 28 }] : []) }); return plan('angles in a square', EQt('4 × 90°', '360°'), [{ say: `A square has ${g('4 right angles')}.`, D: D(0) }, { say: `Each right angle is ${o('90°')}.`, D: D(4) }, { say: `Add 90 four times: ${o('90, 180, 270')} ...`, D: D(4) , mo: (q, svg) => q.ring(svg.querySelectorAll('[data-o^="t"] rect')) }, { say: `4 × 90 = ${a('360°')}.` + end('4 right angles make a full turn.', 'A square has <b>360</b> degrees.'), D: D(4, '4 × 90° = 360°') }]); }
    if (/parallelogram/.test(Q) && deg.length >= 2 && /find angle/.test(Q)) { const T = I.text.match(/(\d+)°(\d+)°([a-z])\d+°/); if (!T) return null; const x = +T[1], ob = +T[2]; if (x + ob !== 180 || !okA(I, x)) return null; const s = shOf('parallelogram'), z = one(s, { y: 165, R: 200 }), P = geom('parallelogram').poly.map(p => [z.x + p[0] * z.R, z.y + p[1] * z.R]), acute = [2, 0].filter(() => 1), aA = geom('parallelogram').angs, ac = [0, 1, 2, 3].filter(i => aA[i] < 90), ob2 = [0, 1, 2, 3].filter(i => aA[i] > 90), c = cen(P); void acute;
      const lb = (i, t, cc) => ({ id: 'q' + i, x: P[i][0] + (c[0] - P[i][0]) * 0.36, y: P[i][1] + (c[1] - P[i][1]) * 0.36, t, c: cc, fs: 26 }), an2 = (i, cc) => { const r = [null, null, null, null]; i.forEach(j => { r[j] = cc; }); return r; }, D = (ang, tx) => ({ sh: [{ ...z, ang }], txt: tx }), known = [lb(ac[0], x + '°', 'y'), lb(ob2[0], ob + '°', 'y'), lb(ob2[1], ob + '°', 'y')];
      return plan('opposite angles', EQt(`Angle ${T[3]}`, x + '°'), [{ say: `We want angle ${T[3]}. Find the angle that faces it.`, D: D(an2([ac[1]], 'g'), known.concat([lb(ac[1], T[3], 'w')])) }, { say: `The angle that faces it is ${o(x + '°')}.`, D: { ...D(an2(ac, 'o'), known.concat([lb(ac[1], T[3], 'w')])), seg: [{ id: 1, a: [P[ac[0]][0] + (c[0] - P[ac[0]][0]) * 0.56, P[ac[0]][1] + (c[1] - P[ac[0]][1]) * 0.56], b: [P[ac[1]][0] + (c[0] - P[ac[1]][0]) * 0.56, P[ac[1]][1] + (c[1] - P[ac[1]][1]) * 0.56], s: PC.o[1], dash: true }] } }, { say: `Opposite angles are equal: ${T[3]} = ${a(x + '°')}.` + end(`Check: ${x} + ${ob} + ${x} + ${ob} = 360.`, `Angle ${T[3]} is <b>${x}</b> degrees.`), D: D(an2(ac, 'o'), known.concat([lb(ac[1], x + '°', 'a')])) }]); }
    if (/exactly 3 right angles/.test(Q) && I.tf === false) { const s = shOf('square'), z = { y: 150, R: 118 }, D = (n, l, x) => ({ sh: [one(s, { ...z, rt: true })], txt: upto(4).map(i => ({ id: i, x: [240, 400, 400, 240][i - 1], y: [72, 72, 228, 228][i - 1], t: i < 4 ? '90°' : l, c: i < 4 ? 'g' : l === '?' ? 'w' : 'a', fs: 26 })).concat(x ? [{ id: 'x', x: 320, y: 315, t: x, c: 'w', fs: 28 }] : []) }); return plan('4th angle', EQt('360° − 270°', '90°'), [{ say: `3 angles are ${y('90°')}. The 4 angles make 360°.`, D: D(3, '?') }, { say: `Add the 3 right angles: 90 + 90 + 90 = ${o('270°')}.`, D: D(3, '?', '90 + 90 + 90 = 270') }, { say: `360 − 270 = ${g('90')}. The 4th angle is 90° too.`, D: D(3, '90°', '360 − 270 = 90') }, { say: `So all 4 angles are right angles. ${a('False')}.` + end('With 3 right angles the 4th must be 90°.', 'It has <b>4</b> right angles.'), D: D(3, '90°', '4 right angles') }]); }
    if (/count the angles in the shape|letters of the angles|name each angle/.test(Q)) return null;
    return null;
  }
  // a parallelogram: cut the triangle, slide it, and it is a rectangle
  function areaPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low; if (!/area/.test(Q) || !L.some(s => s.n === 'parallelogram') || /each one/.test(Q)) return null; const m = (I.answer + ' ; ' + I.how.join(' ')).match(/(\d+(?:\.\d+)?) × (\d+(?:\.\d+)?) = (\d+(?:\.\d+)?)/g); if (!m) return null; const [b, h, A] = m[0].match(/\d+(?:\.\d+)?/g).map(Number), w0 = yn(I); if (Math.abs(b * h - A) > 1e-9) return null; const nums = TK.numsIn(I.text), says = /says|right\?/.test(Q); if (says && w0 !== false) return null;
    const u = (I.text.match(/\d ?(cm|mm|m|km)\b/) || I.text.match(/(cm|m)(?=\d|²|ab|[A-Z ])/) || [])[1] || 'cm', sl = nums.find(v => v > h && v !== b && v < b * 3 && v !== A), k = Math.min(400 / (b + h * 0.45), 210 / h), W1 = b * k, H1 = h * k, sk = clamp(H1 * 0.55, 45, W1 * 0.45), x0 = 320 - (W1 + sk) / 2, yT = 50, yB = yT + H1, tri = dx => [[x0 + sk + dx, yT], [x0 + sk + dx, yB], [x0 + dx, yB]], rest = [[x0 + sk, yT], [x0 + sk + W1, yT], [x0 + W1, yB], [x0 + sk, yB]], tx = (id, x, y2, t, c) => ({ id, x, y: y2, t, c, fs: 27 }), lb = [tx('b', x0 + W1 / 2 + sk / 2, yB + 34, `${b} ${u}`, 'y')], hL = tx('h', x0 + sk + 46, (yT + yB) / 2, `${h} ${u}`, 'g');
    const cut = { id: 'h', a: [x0 + sk, yT], b: [x0 + sk, yB], dash: true, s: PC.g[1] };
    return plan('area', EQt(`${b} × ${h}`, `${A} ${u}²`), [{ say: `The base is ${y(`${b} ${u}`)}. The height goes straight up: ${g(`${h} ${u}`)}.${sl ? ` The slant side is not the height.` : ''}`, D: { poly: [{ id: 't', pts: tri(0), c: 'o' }, { id: 'r', pts: rest, c: 'b' }], seg: [cut], txt: lb.concat([hL]) } }, { say: `Cut off the ${o('triangle')}. Slide it to the other side.`, D: { poly: [{ id: 't', pts: tri(W1), c: 'o' }, { id: 'r', pts: rest, c: 'b' }], seg: [cut], txt: lb.map(z => ({ ...z, x: x0 + sk + W1 / 2 })).concat([hL]) } }, { say: `Now it is a rectangle: ${y(b)} by ${g(h)}. Nothing was added or lost.`, D: { poly: [{ id: 't', pts: tri(W1), c: 'o' }, { id: 'r', pts: rest, c: 'b' }, { id: 'z', pts: RC(x0 + sk, yT, W1, H1), nf: true, s: PC.a[1], sw: 8, c: 'w', dr: 1 }], seg: [cut], txt: lb.map(z => ({ ...z, x: x0 + sk + W1 / 2 })).concat([hL]) } },
      { say: `${b} × ${h} = ${a(`${A} ${u}²`)}.${says ? ` ${a('No')}: the slant side is not the height.` : ''}` + end('Area of a parallelogram is base × height.', `Base times height: <b>${A}</b>.`), D: { poly: [{ id: 'z', pts: RC(x0 + sk, yT, W1, H1), c: 'b' }], txt: lb.map(z => ({ ...z, x: x0 + sk + W1 / 2 })).concat([{ ...hL, x: x0 + sk + 46 }, { ...tx('A', x0 + sk + W1 / 2 + 40, (yT + yB) / 2, `${A} ${u}²`, 'a') }]) } }]);
  }
  // points on a grid: plot, join in order, name; or find the last corner
  function gridPlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low, pts = [...I.text.replace(/a\) .*$/, '').matchAll(/\((\d+), ?(\d+)\)/g)].map(m => [+m[1], +m[2]]); if (pts.length < 3 || /find 2 ways/.test(Q)) return null; const U = 45, X0 = 170, Y0 = 306, at = p => [X0 + p[0] * U, Y0 - p[1] * U], mx = Math.max(...pts.flat()); if (mx > 6) return null;
    let under = ''; for (let i = 0; i <= 6; i++) under += `<line x1="${X0 + i * U}" y1="${Y0}" x2="${X0 + i * U}" y2="${Y0 - 6 * U}" stroke="${i ? '#d4dbe3' : INK}" stroke-width="${i ? 2 : 4}"/><line x1="${X0}" y1="${Y0 - i * U}" x2="${X0 + 6 * U}" y2="${Y0 - i * U}" stroke="${i ? '#d4dbe3' : INK}" stroke-width="${i ? 2 : 4}"/>` + dtext(X0 + i * U, Y0 + 20, i, 22) + dtext(X0 - 20, Y0 - i * U, i, 22);
    const dots = (P, n, c) => P.slice(0, n).map((p, i) => ({ id: i, x: at(p)[0], y: at(p)[1], c: c || 'o', r: 10, t: LET[i], dy: -24, dx: 14 })), segs = (P, n) => P.slice(0, n).map((p, i) => ({ id: i, a: at(p), b: at(P[(i + 1) % P.length]), s: PC.g[1] }));
    if (/4th vertex|find d|fourth/.test(Q) && pts.length === 3) { const [A, B, C] = pts, d = [A[0] + C[0] - B[0], A[1] + C[1] - B[1]], v = [B[0] - A[0], B[1] - A[1]], w = [C[0] - B[0], C[1] - B[1]]; if (v[0] * w[0] + v[1] * w[1] || !new RegExp(`\\(${d[0]}, ?${d[1]}\\)`).test(I.answer)) return null; const P = [A, B, C, d], t = `(${d[0]}, ${d[1]})`, sq = Math.hypot(...v) === Math.hypot(...w), wd = w[0] ? `${Math.abs(w[0])} ${w[0] > 0 ? 'right' : 'left'}` : `${Math.abs(w[1])} ${w[1] > 0 ? 'up' : 'down'}`;
      return plan('last corner', EQt('4th vertex', t), [{ say: 'Plot the 3 points. A square corner is at B.', D: { under, dot: dots(P, 3) } }, { say: `From B to C go ${o(wd)}.`, D: { under, dot: dots(P, 3), seg: [segs(P, 2)[0], { ...segs(P, 2)[1], s: PC.o[1] }] } }, { say: `Do the same from A: ${g(wd)}.`, D: { under, dot: dots(P, 4), seg: segs(P, 2).concat([{ id: 3, a: at(A), b: at(d), s: PC.g[1] }]) } }, { say: `The last corner is ${a(t)}.` + end(`Opposite sides of a ${sq ? 'square' : 'rectangle'} are equal.`, `Go <b>${wd}</b> from A too.`), D: { under, poly: [{ id: 'f', pts: P.map(at), c: 'b' }], dot: dots(P, 4) } }]); }
    if (!/join/.test(Q)) return null; const n = pts.length; if (/true or false/.test(Q)) { if (I.tf !== false || !/around/.test(I.answer + I.how.join(' '))) return null; const c = cen(pts), R2 = pts.slice().sort((p, q) => Math.atan2(p[1] - c[1], p[0] - c[0]) - Math.atan2(q[1] - c[1], q[0] - c[0])); return plan('join in order', EQt('A rectangle?', 'False'), [{ say: 'Plot the points in order: A, B, C, D.', D: { under, dot: dots(pts, 4) } }, { say: `Join them in order. The lines ${o('cross')}.`, D: { under, dot: dots(pts, 4), seg: segs(pts, 4).map(z => ({ ...z, s: PC.o[1] })) } }, { say: `Crossed lines do not make a rectangle. ${a('False')}.` + end('A rectangle has 4 sides that do not cross.', 'The lines <b>cross</b>.'), D: { under, dot: dots(pts, 4), seg: segs(pts, 4).map(z => ({ ...z, s: PC.o[1] })) } }, { say: 'To make a square, go around the outside. False.', D: { under, dot: dots(pts, 4), seg: segs(R2, 4).map(z => ({ ...z, id: 'r' + z.id })) } }].slice(0, 3)); }
    const nm = (namesIn(I.answer)[0] || {}).k, k = nm || { 3: 'triangle' }[n]; if (!k) return null; const v = pts.map((p, i) => [pts[(i + 1) % n][0] - p[0], pts[(i + 1) % n][1] - p[1]]), rt = v.every((p, i) => !(p[0] * v[(i + 1) % n][0] + p[1] * v[(i + 1) % n][1])), eq = v.every(p => Math.hypot(...p) === Math.hypot(...v[0])), real = n === 3 ? 'triangle' : n === 4 ? (rt ? (eq ? 'square' : 'rectangle') : null) : { 5: 'pentagon', 6: 'hexagon' }[n]; if (!real || real !== k) return null; const w = nmv(k);
    return plan('plot and join', EQt('The shape', w), [{ say: `Plot ${LET[0]}: go across ${y(pts[0][0])}, then up ${y(pts[0][1])}.`, D: { under, dot: dots(pts, 1) } }, { say: `Plot the other points: ${o(LET.slice(1, n).split('').join(', '))}.`, D: { under, dot: dots(pts, n) } }, { say: `Join them in order. Go back to A.`, D: { under, dot: dots(pts, n), seg: segs(pts, n) } }, { say: `Count: ${n} sides${n === 4 ? ' and 4 right angles' : ''}. It is ${a(an(w))}.` + end(`${cap1(an(w))} has ${RULE[k]}.`, `<b>${n}</b> corners: ${an(w)}.`), D: { under, poly: [{ id: 'f', pts: pts.map(at), c: 'b' }], dot: dots(pts, n) } }]);
  }
  // the pattern, the place in a line, left and right
  function linePlan(L, I) {
    const { o, g, a, y, end } = SM, Q = I.low, LA = SM.lower(I.answer);
    if (/1st: a|2nd: a/.test(Q)) { const N = namesIn(Q).map(x => x.k); if (N.length !== 3) return null; const S = N.map(k => shOf(k)), od = ['1st', '2nd', '3rd'], D = (n, c) => ({ sh: row(S, (s, i) => ({ tag: od[i], tc: c || 'y' })).slice(0, n) }); return plan('order in a line', EQt('In order', N.map(nmv).join(', ')), S.map((s, i) => ({ say: `${od[i]}: draw ${(i % 2 ? g : o)(an(nmv(s.n)))}${i ? '' : ' at the front'}.`, D: D(i + 1) })).concat([{ say: `Say it from the front: ${a(N.map(nmv).join(', '))}.` + end('1st is at the front.', '1st, 2nd, 3rd.'), D: D(3, 'a') }])); }
    if (/left of|right of/.test(Q) && L.length > 1) {
      const W = L.map((s, i) => ({ ...s, lt: nLet(I) === L.length ? LET[i] : null })), cl = [...Q.matchAll(/(?:the (\w+) is )?to the (left|right) of the (\w+)/g)].map(m => ({ s: m[1] && keyOf(m[1]), d: m[2], r: keyOf(m[3]) })), ix = k => W.findIndex(s => s.n === k); if (cl.some(c => !c.r || ix(c.r) < 0)) return null; const arrow = (c, id, col) => { const R = row(W, {}), r = R[ix(c.r)], z = c.d === 'left' ? -1 : 1; return [{ id, a: [r.x + z * 40, 300], b: [r.x + z * 150, 300], s: PC[col][1], w: 8 }, { id: id + 'h', a: [r.x + z * 150, 300], b: [r.x + z * 130, 286], s: PC[col][1], w: 8 }, { id: id + 'k', a: [r.x + z * 150, 300], b: [r.x + z * 130, 314], s: PC[col][1], w: 8 }]; };
      const D = (hl, seg, ring) => ({ sh: row(W, (s, i) => ({ y: 150, c: hl.includes(i) ? 'y' : 'b', ring: ring === i })), seg }), c = cl[0], ri = ix(c.r);
      if (/true or false/.test(Q)) { const si = ix(c.s); if (si < 0) return null; const ok = c.d === 'left' ? si < ri : si > ri; if (yn(I) !== ok) return null; const sd = si < ri ? 'left' : 'right'; return plan('position', EQt('True or false', ok ? 'True' : 'False'), [{ say: `Find the ${y(nmv(c.r))}.`, D: D([ri]) }, { say: `Point ${o(c.d)} from the ${nmv(c.r)}. Is the ${nmv(c.s)} there?`, D: D([ri], arrow(c, 'a', 'o')) }, { say: `The ${nmv(c.s)} is on the ${sd}. ${a(ok ? 'True' : 'False')}.` + end(`Left is this way: ←. Right is this way: →.`, `The ${nmv(c.s)} is on the <b>${sd}</b>.`), D: D([ri], arrow({ ...c, d: sd }, 'b', 'g'), si) }]); }
      if (cl.length > 2 || !lettersOf(I) && !namesIn(LA).length) return null; const ok = W.map((s, i) => cl.every(z => z.d === 'left' ? i < ix(z.r) : i > ix(z.r)) ? i : -1).filter(i => i >= 0), t = cl.length > 1 ? (ok.length === 1 ? ok[0] : -1) : ri + (c.d === 'left' ? -1 : 1); if (t < 0 || !W[t]) return null; if (!namesIn(LA).some(x => x.k === W[t].n)) return null;
      return plan('position', EQt('The shape', `the ${nmv(W[t].n)}`), [{ say: `Find the ${y(nmv(c.r))}.`, D: D([ri]) }, { say: `Point ${o(c.d)} from the ${nmv(c.r)}.`, D: D([ri], arrow(c, 'a', 'o')) }, cl[1] ? { say: `Find the ${y(nmv(cl[1].r))}. Point ${g(cl[1].d)}.`, D: D([ri, ix(cl[1].r)], arrow(c, 'a', 'o').concat(arrow(cl[1], 'b', 'g'))) } : null, { say: `The shape there is ${a(`the ${nmv(W[t].n)}`)}${W[t].lt ? `: ${a(W[t].lt)}` : ''}.` + end(cl[1] ? 'It is between the two shapes.' : `It is next to the ${nmv(c.r)} on the ${c.d}.`, `The <b>${nmv(W[t].n)}</b> is on the ${c.d}.`), D: D(cl[1] ? [ri, ix(cl[1].r)] : [ri], arrow(c, 'a', 'o').concat(cl[1] ? arrow(cl[1], 'b', 'g') : []), t) }]);
    }
    if (/pattern|next (shape|2 shapes)|what comes next|, \?/.test(Q) || /next/.test(Q)) {
      const src = [Q, ...I.how.map(SM.lower)].map(t => namesIn(t.replace(/next.*$/, '').replace(/after .*$/, '').replace(/draw (them|it).*/, '')).map(x => x.k)).sort((p, q) => q.length - p.length)[0] || []; if (src.length < 3 || /two ways|make your own|not a|is this a repeating/.test(Q)) return null; let p = 0; for (let k = 1; k < src.length; k++) if (src.every((x, i) => i < k || x === src[i - k])) { p = k; break; }
      const full = /then it repeats/.test(Q); if (!p && full) p = src.length; if (!p || p > 3) return null; if (new Set(src.slice(0, p)).size < 2) return null; const need = full ? 0 : /next 2|which 2/.test(Q) ? 2 : 1, unit = src.slice(0, p), seq = full ? unit.concat(unit) : src.slice(), nx = upto(need).map(i => unit[(seq.length + i - 1) % p]), all = seq.concat(nx), ansN = namesIn(LA + ' ' + (I.exact ? '' : lastHow(I))).map(x => x.k); if (need && !nx.every(k => ansN.includes(k)) || need === 1 && I.exact && ansN[0] !== nx[0]) return null; if (all.length > 8 || all.some(k => !KEYS.includes(k))) return null;
      const S = all.map(k => shOf(k)), n = all.length, cw = Math.min(110, 620 / n), R = cw * 0.38, ln = (k, x) => S.slice(0, k).map((s, i) => ({ id: 's' + i, n: s.n, reg: true, rot: 0, x: 320 + (i - (n - 1) / 2) * cw, y: 130, R, c: i < seq.length ? 'og'[Math.floor(i / p) % 2] : 'b', ...(x ? x(i) : {}) })), box = r => upto(r).map(i => ({ id: i, a: [ln(n)[(i - 1) * p].x - cw * 0.4, 190], b: [ln(n)[Math.min(n, i * p) - 1].x + cw * 0.4, 190], s: PC['og'[(i - 1) % 2]][1], w: 8 })), rep = Math.floor(seq.length / p), nmL = unit.map(nmv).join(', '), qm = upto(need).map(i => ({ id: 'q' + i, x: ln(n)[seq.length + i - 1].x, y: 130, t: '?', c: 'w', fs: 32 }));
      if (full) return plan('pattern', EQt('It repeats', nmL), [{ say: `The part that repeats is ${o(nmL)}.`, D: { sh: ln(p), seg: box(1) } }, { say: `Draw it again: ${g(nmL)}.`, D: { sh: ln(n), seg: box(2) } }, { say: `${a(all.map(nmv).join(', '))}.` + end('The same part comes again and again.', 'Same order every time.'), D: { sh: ln(n), seg: box(2) } }]);
      return plan('pattern', EQt('Next', nx.map(nmv).join(', ')), [{ say: `Say the pattern: ${seq.map(nmv).join(', ')} ...`, D: { sh: ln(seq.length, () => ({ c: 'b' })), txt: qm } }, { say: `Find the part that repeats: ${o(nmL)}.`, D: { sh: ln(seq.length), seg: box(rep), txt: qm } }, { say: `After ${an(nmv(seq[seq.length - 1])).replace(/^an? /, '')} comes ${a(nx.map(nmv).join(', then '))}.` + end('The same part comes again and again.', `Next: <b>${nx.map(nmv).join(', ')}</b>.`), D: { sh: ln(n, i => i >= seq.length ? { ring: true } : {}), seg: box(rep) } }]);
    }
    return null;
  }
  // the problem's words without the lesson title (info leaves it in when the slide's step words come first)
  const infoOf = P => { const I = SM.info(P), t = String((P && P.title != null ? P.title : (window.LESSON || {}).title) || '').trim(); if (t && I.text.trim().startsWith(t)) { const x = I.text.trim().slice(t.length).replace(/^[★☆\s]+/, '').trim(); if (x) { I.text = x; I.low = SM.lower(x); } } return I; };
  function lettered(I, k) {
    const A = SM.lower(I.exact ? I.answer : I.how.join(' ; ')).replace(/order:.*/, ''), t = I.exact ? I.answer : I.how.join(' ; '), out = Array(k).fill(null), put = (l, n) => { const i = LET.indexOf(l); if (i >= 0 && i < k) out[i] = n; }; void A;
    [...t.matchAll(/([A-Za-z]+)s?: ((?:[A-H](?:, | and )?)+)(?![a-z])/g)].forEach(m => { const n = (namesIn(SM.lower(m[1]))[0] || {}).k; if (n) m[2].match(/[A-H]/g).forEach(l => put(l, n)); });
    [...t.matchAll(/\b([A-H]) \(?(\d)\b/g)].forEach(m => put(m[1], { 0: 'circle', 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' }[m[2]] || null));
    return out.every(Boolean) ? out.map(n => ({ n, reg: true, rot: 0 })) : null;
  }
  // the kinds left over: one small plan each, or the problem said again in the words of a plan above
  function morePlan(L, I, again) {
    const { o, g, a, y, end } = SM, Q = I.low, A = SM.lower(I.answer), s = L[0]; if (!s) return null; const F = facts(s), as = (low, answer, e) => again(e || L, { ...I, low, ...(answer != null ? { answer, exact: true, ans: TK.numsIn(answer), tf: null } : {}) });
    const W = L.map((z, i) => ({ ...z, lt: LET[i] })), nl = nLet(I), B = (z, x) => one(z, { y: 160, R: 118, ...x }), D = x => ({ sh: [B(s, x)] });
    let m;
    // Count for each of two named shapes
    if ((m = Q.match(/a (\w+) has (?:_+ )?(vertices|sides)\. a (\w+) has (?:_+ )?(?:vertices|sides)/)) && L.length === 2 && fits(keyOf(m[1]), L[0]) && fits(keyOf(m[3]), L[1])) { const vx = m[2] === 'vertices', key = vx ? 'cv' : 'cs', N = L.map(z => facts(z).ns), nm = [m[1], m[3]], w = vx ? 'vertices' : 'sides', E = (z, last) => ({ sh: row(L, (q, i) => ({ [key]: i <= z, tag: i <= z ? pl(N[i], vx ? 'vertex' : 'side') : null, tc: last ? 'a' : 'og'[i] })) });
      return plan('count each', EQt(cap1(w), N.join(', ')), [{ say: vx ? 'A vertex is a corner. 2 sides meet there.' : 'A side is a straight line.', D: E(-1) }, { say: `Count the ${w} of the ${nm[0]}: ${o(cntSay(N[0]))}.`, D: E(0) }, { say: `Count the ${w} of the ${nm[1]}: ${g(cntSay(N[1]))}.`, D: E(1) }, { say: `The ${nm[0]} has ${a(N[0])}. The ${nm[1]} has ${a(N[1])}.` + end(vx ? 'A shape has as many vertices as sides.' : 'We counted each side 1 time.', `${cap1(nm[0])}: <b>${N[0]}</b>. ${cap1(nm[1])}: <b>${N[1]}</b>.`), D: E(1, true) }]); }
    // Match each lettered shape to its name
    if (/match the shape to its name/.test(Q) && nl === L.length && nl > 2) { const ks = namesIn(I.text.replace(/^.*[A-H]{3,}/, '').replace(/(circle|square|triangle|rectangle|pentagon|hexagon|octagon)/g, ', $1 ')).map(z => z.k), nm = W.map(z => ks.find(k => k !== 'square' && k !== 'rectangle' ? fits(k, z) : k === 'square' ? fits(k, z) : fits(k, z) && !fits('square', z))); if (nm.some(z => !z) || new Set(nm).size !== nl) return null;
      return plan('match names', EQt('Match', nl + ' names'), [{ say: 'The sides tell us the name. Look at every shape.', D: { sh: row(W, {}) } }, { say: `Count the sides of each shape: ${o(W.map(z => facts(z).curve ? 'round' : facts(z).ns).join(', '))}.`, D: { sh: row(W, z => ({ cs: true, nob: true, tag: facts(z).curve ? 'round' : pl(facts(z).ns, 'side') })) } }, { say: W.map((z, i) => `${z.lt}: ${a(nmv(nm[i]))}.`).join(' ') + end('A round edge: circle. 3, 4, 5, 6 sides have their own names.'.replace('3, 4, 5, 6 sides have their own names.', 'Straight sides: count them.'), 'Count the sides. Say the name.'), D: { sh: row(W, (z, i) => ({ tag: nmv(nm[i]), tc: 'a' })) } }]); }
    if (/make your own rule/.test(Q) && /3 sides.*4 sides/.test(A)) return again(L, { ...I, low: 'sort: 3 sides and 4 sides.', answer: I.answer.replace(/^\s*e\.g\. /, '') });
    // "It has 4 equal sides, so it is a square": the corners decide too
    if (F.ns === 4 && /says/.test(Q) && /\bsquare\b/.test(Q) && I.tf != null && L.length === 1 && !/stick|cube|perimeter/.test(Q)) { const is = fits('square', s), neg = /not a square/.test(Q); if ((is !== neg) !== I.tf) return null; const nm = is ? 'square' : F.rt === 4 ? 'rectangle' : F.eqs ? 'rhombus' : ''; if (!nm || !is && I.exact && !new RegExp(nm).test(A)) return null;
      return plan('claim', EQt('True or false', ynWord(I, I.tf)), [{ say: `A square needs ${y('4 equal sides')} and ${y('4 right angles')}.`, D: D({}) }, { say: `Check the sides: ${o(F.eqs ? '4 equal sides' : '2 long, 2 short')}.`, D: D({ eq: true }) }, { say: `Check the corners: ${g(F.rt === 4 ? '4 right angles' : 'no right angles')}.`, D: D({ eq: true, rt: true, ang: F.rt ? null : ['g', 'g', 'g', 'g'] }) }, { say: `It is ${an(nm)}${is && s.rot ? ', turned' : ''}. ${a(ynWord(I, I.tf))}.` + end(is ? 'Turning a shape does not change its sides or corners.' : nm === 'rhombus' ? 'Equal sides are not enough.' : 'The 4 sides must be equal.', `It is ${an(nm).split(' ')[0]} <b>${nm}</b>.`), D: D({ eq: true, rt: true, y: 140, R: 98, tag: nm, tc: 'a' }) }]); }
    // horizontal and vertical sides
    if (/horizontal/.test(Q) && nl === L.length && nl > 1) { const dir = z => { const c = (z.rot || 0) * D2R, G = facts(z).G; return G.sides.map(sd => { const x = sd[1][0] - sd[0][0], v = sd[1][1] - sd[0][1], X = x * Math.cos(c) - v * Math.sin(c), Y = x * Math.sin(c) + v * Math.cos(c), t = Math.abs(Math.atan2(Y, X) / D2R); return t < 1.5 || t > 178.5 ? 'h' : Math.abs(t - 90) < 1.5 ? 'v' : ''; }); }, dd = W.map(dir), w = dd.map(d => d.includes('h') && d.includes('v') ? 'both' : d.includes('h') ? 'H' : d.includes('v') ? 'V' : 'neither'), hi = (i, t) => dd[i].map((d, j) => d && t.includes(d) ? [j, d === 'h' ? 'o' : 'g'] : null).filter(Boolean), E = (t, x) => ({ sh: row(W, (z, i) => ({ hi: hi(i, t), ...(x ? x(i) : {}) })) }), pick = /circle the shape/.test(Q), hit = w.map((z, i) => z === 'both' ? i : -1).filter(i => i >= 0);
      if (pick ? !sameSet(hit, lettersOf(I)) : !W.every((z, i) => new RegExp(`\\b${z.lt} ${w[i]}\\b`).test(I.answer))) return null; const res = pick ? and(hit.map(i => LET[i])) : W.map((z, i) => `${z.lt} ${w[i]}`).join(', ');
      return plan('horizontal and vertical', EQt(pick ? 'Circle' : 'Write', res), [{ say: `Horizontal goes ${o('side to side')}. Vertical goes ${g('up and down')}.`, D: E('') }, { say: `Trace the ${o('horizontal')} sides.`, D: E('h') }, { say: `Trace the ${g('vertical')} sides.`, D: E('hv') }, { say: (pick ? `Only ${a(res)} has both.` : `${a(res)}.`) + end('A slanted side is not horizontal and not vertical.', 'Flat sides. Up-down sides.'), D: E('hv', i => ({ tag: w[i], tc: 'a', ring: pick && hit.includes(i), dim: pick && !hit.includes(i) })) }]); }
    // two rules on one row: circle for one, a box for the other
    if (/1\. circle.*2\. draw a box/.test(Q) && nl === L.length) { const t2 = [...I.answer.matchAll(/(?:: |circle |box )((?:[A-H](?:, | and )?)+)/gi)].map(z => z[1].match(/[A-H]/g).map(c => LET.indexOf(c))); if (t2.length < 2) return null; const right = /right angle/.test(Q), R1 = right ? ['a right angle', z => facts(z).rt > 0, { rt: true }] : ['an acute angle', z => facts(z).acu > 0, null], R2 = right ? ['sides that meet at a right angle', z => facts(z).rt > 0, { rt: true }] : ['parallel sides', z => facts(z).par.length > 0, { par: true, ang: null }], hit = f => W.map((z, i) => f(z) ? i : -1).filter(i => i >= 0), h1 = hit(R1[1]), h2 = hit(R2[1]); if (!sameSet(h1, t2[0]) || !sameSet(h2, t2[1])) return null;
      const mk1 = z => right ? { rt: true } : { ang: facts(z).G.angs.map(v => v < 89 ? 'o' : null) }, l = h => and(h.map(i => LET[i]));
      return plan('two rules', EQt('Circle; box', `${h1.map(i => LET[i]).join(', ')}; ${h2.map(i => LET[i]).join(', ')}`), [{ say: `First rule: ${o(R1[0])}.${right ? '' : ' Acute is smaller than a right angle.'}`, D: { sh: row(W, {}) } }, { say: `Mark the angles. Circle ${o(l(h1))}.`, D: { sh: row(W, (z, i) => ({ ...mk1(z), ring: h1.includes(i) })) } }, { say: `Second rule: ${g(R2[0])}. ${right ? 'They are the same shapes.' : 'They never meet.'}`, D: { sh: row(W, (z, i) => ({ ...mk1(z), ...R2[2] })) } }, { say: `Circle ${a(l(h1))}. Box ${a(l(h2))}.` + end(right ? 'Perpendicular sides make a right angle.' : 'Some shapes fit both rules.', right ? 'A right angle: perpendicular sides.' : 'Small angles. Then parallel sides.'), D: { sh: row(W, (z, i) => ({ ...mk1(z), ...R2[2], tag: right ? (h1.includes(i) ? 'both' : 'none') : [h1.includes(i) ? 'acute' : '', h2.includes(i) ? 'parallel' : ''].filter(Boolean).join(', ') || 'none', tfs: right ? 24 : 20, tc: 'a' })) } }]); }
    // "Only A is a hexagon": the others can be too
    if ((m = Q.match(/only shape a is an? (\w+)/)) && L.length > 1) { const k = keyOf(m[1]), N = W.map(z => facts(z).ns), all = W.map((z, i) => fits(k, z) ? i : -1).filter(i => i >= 0), t = sameSet(all, [0]); if (!k || !RULE[k] || I.tf !== t) return null; return plan('claim', EQt('Only A?', t ? 'True' : 'False'), [{ say: `${cap1(an(nmv(k)))} has ${y(RULE[k])}. It can look different.`, D: { sh: row(W, {}) } }, { say: `Count the sides of each shape: ${o(N.join(', '))}.`, D: { sh: row(W, (z, i) => ({ cs: true, tag: pl(N[i], 'side') })) } }, { say: `${and(all.map(i => LET[i]))} ${all.length > 1 ? 'are hexagons'.replace('hexagon', nmv(k)) : 'is ' + an(nmv(k))}. ${a(t ? 'True' : 'False')}.` + end('The number of sides gives the name.', `They all have <b>${N[0]}</b> sides.`), D: { sh: row(W, (z, i) => ({ cs: true, nob: true, tag: all.includes(i) ? nmv(k) : pl(N[i], 'side'), tc: 'a' })) } }]); }
    // what perimeter is
    if (/^perimeter is/.test(Q) && F.ns === 4) { const G = F.G; return plan('what perimeter is', EQt('Perimeter', 'the distance around'), [{ say: `The ${o('space inside')} is the area.`, D: D({ c: 'o' }) }, { say: `Start at a corner. Go along ${g('every side')}.`, D: D({ hi: G.sides.map((_, j) => [j, 'g']) }) }, { say: `The perimeter is ${a('the distance around')}.` + end('We go along the sides, not inside.', 'Perimeter: <b>all the way around</b>.'), D: D({ hi: G.sides.map((_, j) => [j, 'a']) }) }]); }
    // name every angle of one shape
    if (/letters of the angles|count the angles in the shape|name each angle/.test(Q) && !F.curve) { const G = F.G, up = /name each/.test(Q), nm = G.angs.map((_, i) => up ? LET[i] : LET[i].toLowerCase()), k = G.angs.map(v => Math.abs(v - 90) < 1 ? 'right' : v < 90 ? 'acute' : 'obtuse'), of = t => nm.filter((_, i) => k[i] === t), cnt = /count/.test(Q); if (!okA(I, cnt ? [of('right').length, of('obtuse').length] : [])) return null;
      const O = B(s, { R: 140, y: 165 }), P = G.poly.map(p => [O.x + p[0] * O.R, O.y + p[1] * O.R]), c = cen(P), tx = P.map((p, i) => { const l = Math.hypot(p[0] - c[0], p[1] - c[1]); return { id: i, bare: true, x: p[0] + (p[0] - c[0]) / l * 26, y: p[1] + (p[1] - c[1]) / l * 20, t: nm[i], fs: 32 }; }), E = (rt, ob, ac, t2) => ({ sh: [{ ...O, rt, ang: k.map(z => z === 'obtuse' && ob ? 'p' : z === 'acute' && ac ? 'o' : null) }], txt: tx.concat(t2 || []) }), one2 = t => and(of(t)), n2 = t => cnt ? pl(of(t).length, t + ' angle') : `${one2(t)} ${of(t).length > 1 ? 'are' : 'is'} ${t}`, S = ['right', 'obtuse', 'acute'].filter(t => of(t).length);
      return plan('name the angles', EQt('Angles', cnt ? S.map(t => `${of(t).length} ${t}`).join(', ') : S.map(t => `${of(t).join(', ')}: ${t}`).join('; ')), [{ say: 'Test each corner with a right angle checker.', D: E() }, { say: `The checker fits: ${g(one2('right'))}. ${of('right').length > 1 ? 'They are right angles.' : 'It is a right angle.'}`, D: E(true) }, { say: `Wider than the checker: ${o(one2('obtuse'))}. ${of('obtuse').length > 1 ? 'They are' : 'It is'} obtuse.`, D: E(true, true) }, of('acute').length ? { say: `Smaller than the checker: ${o(one2('acute'))}. It is acute.`, D: E(true, true, true) } : null, { say: S.map(t => a(n2(t))).join('. ') + '.' + end('A right angle is a square corner.', 'Right fits. Obtuse is wider.'), D: E(true, true, true) }]); }
    if (/name this triangle 2 ways/.test(Q) && F.ns === 3 && F.rt === 1 && F.same === 2 && /isosceles/.test(A)) return plan('name triangle', EQt('Names', 'right and isosceles'), [{ say: 'Look at the angles. Then look at the sides.', D: D({}) }, { say: `It has ${g('1 right angle')}. It is a right triangle.`, D: D({ rt: true }) }, { say: `It has ${o('2 equal sides')}. It is isosceles.`, D: D({ rt: true, eq: true }) }, { say: `It is ${a('right')} and ${a('isosceles')}.` + end('One name is for the angle. One name is for the sides.', '1 right angle. 2 equal sides.'), D: D({ rt: true, eq: true }) }]);
    if (/one right angle\. is it right, acute or obtuse/.test(Q) && F.ns === 3 && F.rt === 1) return plan('name triangle', EQt('The triangle', 'right'), [{ say: 'Look at the biggest angle of the triangle.', D: D({}) }, { say: `It is a ${g('right angle')}.`, D: D({ rt: true }) }, { say: `So it is ${a('a right triangle')}.` + end('The biggest angle gives the name.', '1 right angle: a <b>right</b> triangle.'), D: D({ rt: true, y: 140, R: 98, tag: 'right triangle', tc: 'a' }) }]);
    if (/count the equal sides of the rhombus/.test(Q) && F.eqs) return plan('sides', EQt('Equal sides', '4'), [{ say: 'The small lines show which sides are equal.', D: D({}) }, { say: `Every side has the same mark.`, D: D({ eq: true }) }, { say: `Count them: 1, 2, 3, 4. There are ${a('4 equal sides')}.` + end('A rhombus has 4 equal sides.', '<b>4</b> equal sides.'), D: D({ eq: true, cs: true }) }]);
    if (/property that all parallelograms have/.test(Q) && F.pairs === 2 && !F.rt && !F.eqs) return plan('kinds', EQt('All have', '2 pairs of parallel sides'), [{ say: `Test each one. 4 right angles? ${o('No')}, this one has none.`, D: D({ ang: ['o', 'o', 'o', 'o'] }) }, { say: `4 equal sides? ${o('No')}, 2 are long and 2 are short.`, D: D({ eq: true }) }, { say: `Parallel sides? ${g('Yes')}, 2 pairs.`, D: D({ par: true }) }, { say: `Circle ${a('2 pairs of parallel sides')}.` + end('This is what makes a parallelogram.', '<b>2 pairs</b> of parallel sides.'), D: D({ par: true, y: 140, R: 98, tag: '2 pairs', tc: 'a' }) }]);
    if (/expression for the perimeter/.test(Q) && F.rt === 4 && /2a \+ 2b/.test(A)) { const lab = ['a', 'b', 'a', 'b'], lc = 'ogog', T = (t, c) => [{ id: 1, x: 320, y: 312, t, c, fs: 30 }], K = { y: 142, R: 128, ky: 0.95 }; return plan('perimeter expression', EQt('a + b + a + b', '2a + 2b'), [{ say: `The long sides are ${o('a')}. The short sides are ${g('b')}.`, D: { sh: [B(s, { ...K, lab, labc: lc })] } }, { say: 'Go around and add every side.', D: { sh: [B(s, { ...K, lab, labc: lc, hi: [[0, 'o'], [1, 'g'], [2, 'o'], [3, 'g']] })], txt: T('a + b + a + b', 'w') } }, { say: `Put the same letters together: ${o('a + a = 2a')}, ${g('b + b = 2b')}.`, D: { sh: [B(s, { ...K, lab, labc: lc, hi: [[0, 'o'], [1, 'g'], [2, 'o'], [3, 'g']] })], txt: T('a + a + b + b', 'w') } }, { say: `The perimeter is ${a('2a + 2b')}.` + end('There are 2 of each side.', '2 long sides and 2 short sides.'), D: { sh: [B(s, { ...K, lab, labc: lc, hi: [[0, 'o'], [1, 'g'], [2, 'o'], [3, 'g']] })], txt: T('2a + 2b', 'a') } }]); }
    if (/^\d × \d+ cm =/.test(Q) && F.eqs && +Q[0] === F.ns) return again(L, { ...I, text: `perimeter equal sides ${Q.match(/× (\d+)/)[1]} cm`, low: 'perimeter equal sides' });
    if (/dashed lines\. count the sides/.test(Q)) return as(`how many sides does a ${nmv(s.n)} have?`);
    if (/how many lines does a regular \w+ have/.test(Q)) return as(Q.replace('how many lines does', 'how many lines of symmetry does'));
    if (/circle the 2 shapes that are the same/.test(Q)) { const N = L.map(z => facts(z).ns), hit = N.map((n, i) => N.filter(q => q === n).length === 2 ? i : -1).filter(i => i >= 0); if (hit.length !== 2) return null; return plan('same', EQt('The same', `2 ${nmv(L[hit[0]].n)}s`), [{ say: 'Look at every shape. Which 2 match?', D: { sh: row(L, {}) } }, { say: `Count the sides: ${o(N.join(', '))}.`, D: { sh: row(L, (z, i) => ({ cs: true, tag: pl(N[i], 'side') })) } }, { say: `Circle ${a(`the 2 ${nmv(L[hit[0]].n)}s`)}.` + end(`They both have ${N[hit[0]]} sides.`, `<b>${N[hit[0]]}</b> sides and <b>${N[hit[0]]}</b> sides: the same.`), D: { sh: row(L, (z, i) => ({ cs: true, nob: true, tag: pl(N[i], 'side'), ring: hit.includes(i), dim: !hit.includes(i) })) } }]); }
    if (/notice about the shapes/.test(Q)) return as('sort the shapes: circles and triangles.', 'circles and triangles');
    if (/find a shape the same as mine/.test(Q) && (m = A.match(/\b(circle|triangle|square|rectangle)\b/))) return as(`circle the ${m[1]}.`, `the ${m[1]}`);
    if ((m = Q.match(/^this shape is a (\w+)\.?$/)) && L.length === 1 && fits(keyOf(m[1]), s)) return F.curve ? as('circle the name of this shape', m[1]) : as(`is this a ${m[1]}?`, 'Yes');
    if (/find the triangle\. say how/.test(Q)) return as('circle the triangle.', 'the triangle');
    if ((m = Q.match(/needs (wheels|a roof)\. find the shape/)) && L.length > 1) { const k = m[1] === 'wheels' ? 'circle' : 'triangle', p = as(`circle the ${k}.`, `the ${k}`); if (!p || !namesIn(A).some(z => z.k === k)) return null; p.steps[0].say = k === 'circle' ? `A wheel must roll. It must be ${y('round')}.` : `A roof has a point at the top. It has ${y('3 straight sides')}.`; return p; }
    if ((m = Q.match(/more (?:vertices|sides) than an? (\w+)\. it has fewer (?:vertices|sides) than an? (\w+)/)) && L.length > 2) { const lo = facts(shOf(keyOf(m[1]))).ns, hi = facts(shOf(keyOf(m[2]))).ns, N = L.map(z => facts(z).ns), hit = N.map((n, i) => n > lo && n < hi ? i : -1).filter(i => i >= 0); if (!hit.length) return null; const E = f => ({ sh: row(L, (z, i) => ({ cv: true, nob: true, tag: pl(N[i], 'vertex'), ...f(i) })) }); return plan('riddle', EQt('It could be', hit.map(i => nmv(L[i].n)).join(' or ')), [{ say: `Count the vertices of each shape: ${o(N.join(', '))}.`, D: E(() => ({})) }, { say: `It has more than ${y(lo)}. It is not ${an(nmv(keyOf(m[1])))}.`, D: E(i => ({ dim: N[i] <= lo })) }, { say: `It has fewer than ${y(hi)}. It is not a ${nmv(keyOf(m[2]))}.`, D: E(i => ({ dim: N[i] <= lo || N[i] >= hi })) }, { say: `It has ${a(hit.map(i => N[i]).join(' or '))} vertices. It could be a ${a(hit.map(i => nmv(L[i].n)).join(' or a '))}.` + end(`${hit.map(i => N[i]).join(' and ')} are between ${lo} and ${hi}.`, `More than ${lo}. Fewer than ${hi}.`), D: E(i => ({ ring: hit.includes(i), dim: !hit.includes(i), tc: hit.includes(i) ? 'a' : 'o' })) }]); }
    return null;
  }
  const NOT2D = /\b(cubes?|cylinders?|cones?|spheres?|pyramids?|prisms?|cuboids?|solids?|3d|2d|curved surface|faces?|straws|nets?)\b/;
  // the plan for a problem and its shapes (Pattern blocks and Paper folding ask too)
  function planFor(L, I) {
    if (!SM || !I || !I.text) return null; L = L.map(s => ({ n: s.n, reg: typeof s.reg === 'string' ? s.reg : s.reg !== false, rot: s.rot || 0 })); if (L.length === 1 && !L[0].rot && /upside down/i.test(I.text) && /triangle/.test(L[0].n)) L[0].rot = 180;
    if (NOT2D.test(I.low.replace(/\d(?=d\) )/g, '')) && !/count the triangles|3 cubes/.test(I.low)) return null;
    // which shape fits a space: only when the answer names it and turns it (the space is on the slide, not in the set-up)
    if (/fits the /.test(I.low)) return I.exact && /turn it/.test(I.answer) ? turnPlan(L, { ...I, low: 'turn it to make it fit' }) : null;
    const half = () => { const P = window.AwsajPaperShow; return P && P.planFor ? P.planFor(I, L[0]) : null; };
    const T = [perimPlan, oppPlan, anglePlan, areaPlan, gridPlan, linePlan, joinPlan, insidePlan, hexPlan, symPlan, blockPlan, cutPlan, oddTri, turnPlan, half, regularPlan, kindPlan, sortPlan, drawPlan, claimPlan, pickPlan, riddlePlan, countPlan, namePlan];
    for (const f of T) { const p = f(L, I); if (p) return p; }
    // the slide shows more lettered shapes than the set-up has: the answer names them all (triangles: A, C; squares: B, D), or its counts do (A 6, B 5)
    { const p = morePlan(L, I, (l, i) => { for (const f of T) { const q = f(l, i); if (q) return q; } return null; }); if (p) return p; }
    const k = nLet(I), Z = k > 2 && k !== L.length ? lettered(I, k) : null; if (Z) for (const f of T) { const p = f(Z, I); if (p) return p; } return null;
  }
  if (SM) window.AwsajShapeShow = { T: [sortPlan, pickPlan, claimPlan, namePlan, countPlan, drawPlan, regularPlan, kindPlan, symPlan], planFor, infoOf, plan, draw, auto, flapMo, PC, one, row, EQt, an, pl, cap1, upto, cen, arcPts, yn, ynWord, lettersOf, nLet, lastHow, namesIn, okA, cntSay, dtext, pill, f1, geom, facts, shOf, group, sidePills, RC, sect, PARTS, PW, PH, and, INK };

  const def = {
    key: 'shapes2d', title: '2D shapes', icon: '⬠', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-shapes2d', fluid: 'both',
    winW: (ctx, AW) => Math.min(880, AW * 0.5),
    init(cfg) {
      let list = cfg.shapes != null ? listOf(cfg.shapes) : cfg.shape != null ? [cfg.shape] : cfg.name != null ? [cfg.name] : ['square', 'rectangle', 'triangle', 'circle'];
      const show = new Set(listOf(cfg.show).map(x => String(x).toLowerCase().trim()));
      const opt = { sides: show.has('sides'), verts: show.has('vertices') || show.has('vertex') || show.has('corners'), sym: show.has('symmetry') || show.has('lines of symmetry'), ang: show.has('angles') || show.has('right angles') };
      let shapes = list.map(x => {
        const o = x && typeof x === 'object' ? x : { name: x }, k = keyOf(o.name || o.shape); if (!k) return null;
        const own = typeof o.pts === 'string' && readPts(o.pts).length > 2, reg = own ? o.pts : o.regular != null ? o.regular !== false : cfg.regular != null ? cfg.regular !== false : true;
        const sh = { n: k, reg, rot: num(o.rotate, num(cfg.rotate, 0)) || 0, sm: [], vm: [], sym: opt.sym, ang: [], eq: [] };
        const raw = String(o.name || o.shape).trim(); if (raw && raw.toLowerCase() !== k && !ALIAS[raw.toLowerCase()] && !/s$/.test(raw)) sh.label = raw;
        const G = geom(k, reg); if (opt.sides) sh.sm = G.sides.map((_, j) => j); if (opt.verts) sh.vm = G.verts.map((_, j) => j); if (opt.ang && !G.curve) sh.ang = G.verts.map((_, j) => j);
        return sh;
      }).filter(Boolean).slice(0, 8);
      if (!shapes.length) shapes = ['square', 'triangle', 'circle'].map(k => ({ n: k, reg: true, rot: 0, sm: [], vm: [], sym: opt.sym, ang: [], eq: [] }));
      const s = { shapes, cur: clamp(Math.round(num(cfg.cur, 0)) || 0, 0, shapes.length - 1), opt, hideNames: !!cfg.hideNames, rev: {} };
      if (!s.hideNames) shapes.forEach((_, i) => { s.rev['n' + i] = true; });
      place(s);
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.shapes.forEach(sh => { sh.sm = sh.sm || []; sh.vm = sh.vm || []; sh.ang = sh.ang || []; sh.eq = sh.eq || []; }); if (!s.R) place(s); s.cur = clamp(s.cur || 0, 0, s.shapes.length - 1); },
    read(ctx) {
      const s = ctx.s, i = s.cur, sh = s.shapes[i]; if (!sh) return [];
      // the shape's name is on the picture (a "?" under it with hideNames): the readings are its counts, "?" until tapped
      const G = geom(sh.n, sh.reg), out = [
        { k: 's' + i, label: G.curve ? 'Sides (curved)' : 'Sides', val: G.info.sides },
        { k: 'v' + i, label: 'Corners', val: G.info.verts }];
      if (s.opt.sym || sh.sym) out.push({ k: 'y' + i, label: 'Lines of symmetry', val: G.info.sym });
      if (s.opt.ang && !G.curve) out.push({ k: 'a' + i, label: 'Right angles', val: String(G.info.right) });
      return out;
    },
    // what the model shows (tools_touch_test): the counted sides and corners (their badges), the readings on show
    shows(ctx) {
      const s = ctx.s, out = [];
      s.shapes.forEach(sh => { if (sh.sm.length) out.push(String(sh.sm.length)); if (sh.vm.length) out.push(String(sh.vm.length)); });
      def.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      return out;
    },
    // a count that is the problem's answer: the sides / corners are not counted on Load, and that shape is the picked one
    hideAnswer(cfg, A) {
      const list = cfg.shapes != null ? listOf(cfg.shapes) : cfg.shape != null ? [cfg.shape] : cfg.name != null ? [cfg.name] : [];
      let hit = -1, n = 0, dS = false, dV = false;
      list.forEach(x => {
        const o = x && typeof x === 'object' ? x : { name: x }, k = keyOf(o.name || o.shape); if (!k || n >= 8) return;
        const reg = o.regular != null ? o.regular !== false : cfg.regular != null ? cfg.regular !== false : true, f = geom(k, reg).info;
        if (A.hit(+f.sides)) { dS = true; hit = n; } if (A.hit(+f.verts)) { dV = true; hit = n; } if (A.hit(+f.sym) || A.hit(+f.right)) hit = n;
        n++;
      });
      if (dS || dV) cfg.show = listOf(cfg.show).filter(x => { const y = String(x).toLowerCase().trim(); return !(dS && y === 'sides') && !(dV && /^(vertices|vertex|corners)$/.test(y)); });
      if (hit >= 0) cfg.cur = hit;
      return cfg;
    },
    // Show steps: one shape: each side lit and counted (the running count), then the corners, the lines of symmetry and
    // the right angles; more shapes: each shape in turn, lit (the picked one last)
    steps(ctx) {
      const s = ctx.s, all = G => [G.sides.map((_, j) => j), G.verts.map((_, j) => j)], pl = (n, w) => `${n} ${w}${String(n) === '1' ? '' : 's'}`;
      const nm = i => s.hideNames && !ctx.shown('n' + i) ? `Shape ${i + 1}` : nameOf(s.shapes[i]).replace(/^./, c => c.toUpperCase());
      if (s.shapes.length === 1) {
        const sh = s.shapes[0], G = geom(sh.n, sh.reg), f = G.info, [sm, vm] = all(G), list = n => Array.from({ length: Math.min(+n, 12) }, (_, k) => k + 1).join(', '), out = [];
        const ns = G.sides.length, round = G.curve === 'circle' || G.curve === 'oval';
        if (round) out.push({ say: `A ${nameOf(sh)} has 1 curved side`, hi: '[data-s="0"] [data-side]', run: S => { S.shapes[0].sm = sm.slice(); S.rev.s0 = true; } });
        else if (ns <= 6) sm.forEach(j => out.push({ say: j ? `Side ${j + 1}: ${j} + 1 = ${pl(j + 1, 'side')}` : 'Side 1: 1 side', hi: `[data-s="0"] [data-side="${j}"]`,
          run: S => { S.shapes[0].sm = sm.slice(0, j + 1); if (j === ns - 1) S.rev.s0 = true; } }));
        else out.push({ say: `Count the sides: ${list(f.sides)}${G.curve ? ' (1 is curved)' : ''}`, hi: '[data-s="0"] [data-side]', run: S => { S.shapes[0].sm = sm.slice(); S.rev.s0 = true; } });
        out.push({ say: +f.verts ? `Count the corners: ${list(f.verts)}. ${pl(f.verts, 'corner')}` : 'A curve has no corners: 0 corners', hi: +f.verts ? '[data-s="0"] .sh-vx' : '[data-s="0"] .sh-body', run: S => { S.shapes[0].vm = vm.slice(); S.rev.v0 = true; } });
        if (s.opt.sym || sh.sym) out.push({ say: f.sym === 'many' ? 'Fold on any line through the middle: it has many lines of symmetry' : `Fold on each dashed line: ${pl(f.sym, 'line')} of symmetry`, hi: '[data-s="0"] .sh-sym', run: S => { S.shapes[0].sym = true; S.rev.y0 = true; } });
        if (s.opt.ang && !G.curve) out.push({ say: `${pl(String(f.right), 'right angle')}`, hi: '[data-s="0"] .sh-rt', run: S => { S.shapes[0].ang = vm.slice(); S.rev.a0 = true; } });
        return out;
      }
      const order = s.shapes.map((_, i) => i).filter(i => i !== s.cur).concat([s.cur]);
      return order.slice(-8).map(i => {
        const sh = s.shapes[i], G = geom(sh.n, sh.reg), f = G.info, [sm, vm] = all(G), sy = s.opt.sym || sh.sym;
        return { say: `${nm(i)}: ${pl(f.sides, G.curve === 'circle' || G.curve === 'oval' ? 'curved side' : 'side')} and ${pl(f.verts, 'corner')}${sy ? `, ${f.sym === 'many' ? 'many' : f.sym} line${f.sym === '1' ? '' : 's'} of symmetry` : ''}`,
          hi: `[data-s="${i}"] .sh-body`,
          run: S => { const T = S.shapes[i]; S.cur = i; T.sm = sm.slice(); T.vm = vm.slice(); S.rev['s' + i] = true; S.rev['v' + i] = true; if (sy) { T.sym = true; S.rev['y' + i] = true; } } };
      });
    },
    counted(sh) { const G = geom(sh.n, sh.reg); return sh.sm.length === G.sides.length && sh.vm.length === G.verts.length; },
    controls(ctx) {
      const s = ctx.s, i = s.cur, sh = s.shapes[i]; if (!sh) return [];
      const G = geom(sh.n, sh.reg), on = this.counted(sh), hidN = s.hideNames && !ctx.shown('n' + i), ki = KEYS.indexOf(sh.n);
      const allAng = !G.curve && sh.ang.length === G.verts.length, marks = s.shapes.some(x => x.sm.length || x.vm.length || x.ang.length || x.eq.length || x.sym);
      const keep = () => { ctx.sel = { s: i }; };
      return [
        { t: 'btn', k: 'count', label: on ? 'Hide the counting' : 'Count sides and corners', html: 'Count', ic: 'tap', on, run: () => { keep(); this.countAll(sh); } },
        { t: 'btn', k: 'sym', label: sh.sym ? 'Hide the lines of symmetry' : 'Show lines of symmetry', html: 'Symmetry', ic: 'split', on: !!sh.sym, run: () => { keep(); sh.sym = !sh.sym; } },
        { t: 'btn', k: 'turn', label: 'Turn the shape 45°', html: 'Turn', ic: 'turn', run: () => { keep(); this.turn(sh, 45); ctx.toast(`Turned to ${sh.rot}°: it is still a ${hidN ? 'shape' : nameOf(sh)}`); } },
        { t: 'step', k: 'shape', label: 'Shape', val: ki, html: hidN ? '?' : esc(nice(sh.n)), min: 0, max: KEYS.length - 1, opt: true,
          inc: () => { keep(); this.setShape(s, i, KEYS[ki + 1]); }, dec: () => { keep(); this.setShape(s, i, KEYS[ki - 1]); } },
        REGULAR.includes(sh.n) ? { t: 'seg', k: 'reg', label: 'Regular: equal sides and equal angles', val: sh.reg !== false ? 1 : 0, opt: true, opts: [[1, 'Regular'], [0, 'Not regular']],
          pick: v => { keep(); sh.reg = !!+v; sh.sm = []; sh.vm = []; sh.ang = []; sh.eq = []; def.clearCols(s, i); } } : null,
        G.curve ? null : { t: 'btn', k: 'ang', label: allAng ? 'Hide the angles' : 'Show the angles', ic: 'mark', opt: true, on: allAng,
          run: () => { keep(); sh.ang = allAng ? [] : G.verts.map((_, j) => j); if (!allAng) ctx.toast(G.info.right ? `${G.info.right} right angle${G.info.right === 1 ? '' : 's'}: the small squares` : 'No right angles'); } },
        G.curve ? null : { t: 'btn', k: 'eq', label: sh.eq.length ? 'Take the equal side marks off' : 'Mark equal sides', ic: 'mark', opt: true, on: !!sh.eq.length,
          run: () => { keep(); if (sh.eq.length) { sh.eq = []; return; } const grp = []; G.lens.forEach((L, j) => { if (L > 0 && !grp.some(k => Math.abs(G.lens[k] - L) < 1e-3) && G.lens.filter(l => Math.abs(l - L) < 1e-3).length > 1) grp.push(j); });
            if (!grp.length) { ctx.toast('No two sides are the same length'); return false; } sh.eq = grp; } },
        { t: 'btn', k: 'line', label: 'Line them up again', ic: 'join', opt: true, run: () => { place(s); s.shapes.forEach(x => { x.rot = 0; }); } },
        { t: 'btn', k: 'clear', label: 'Clear the marks', ic: 'reset', opt: true, dis: !marks, why: 'There are no marks yet', run: () => s.shapes.forEach(x => { x.sm = []; x.vm = []; x.ang = []; x.eq = []; x.sym = false; }) },
      ];
    },
    setShape(s, i, k) { const sh = s.shapes[i]; if (!KEYS.includes(k)) return false; sh.n = k; delete sh.label; sh.sm = []; sh.vm = []; sh.ang = []; sh.eq = []; def.clearCols(s, i); },
    clearCols(s, i) { Object.keys(s.col).forEach(id => { if (id === 'f' + i || id.startsWith('s' + i + '_') || id.startsWith('v' + i + '_')) delete s.col[id]; }); },
    summary: ctx => ({ shapes: ctx.s.shapes.map(sh => ({ name: nameOf(sh), rot: sh.rot, sides: sh.sm.length, corners: sh.vm.length, sym: sh.sym })), current: ctx.s.cur, coloured: Object.keys(ctx.s.col).length, ink: ctx.s.ink.length }),
    demo(ctx, P) { if (!SM) return null; const I = infoOf(P), s = JSON.parse(ctx.start || JSON.stringify(ctx.s)), p = planFor(s.shapes, I); return p ? SM.demo(ctx, p) : null; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return draw(ctx, ctx.s.dm);
      { const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }; if (rm.w > 40 && rm.h > 40) refit(ctx.s, rm.w / rm.h); }
      const { s, v } = ctx, R = s.R, sel = ctx.sel || {}, H = Math.max(s.H, ...s.shapes.map(sh => sh.y + R * 1.7));
      let g = `<rect class="sh-bg" data-bg="1" x="0" y="0" width="${W}" height="${H}"/>`;
      s.shapes.forEach((sh, i) => {
        const G = geom(sh.n, sh.reg), w = world(s, sh), poly = G.poly.map(w), cur = i === s.cur;
        let h = `<g data-s="${i}">`;
        if (sel.s === i || (sel.many && sel.many.includes(i))) h += `<polygon class="sh-sel" points="${P2(poly)}"/>`;
        h += `<polygon class="sh-body" points="${P2(poly)}" style="fill:${esc(s.col['f' + i] || FILLS[i % FILLS.length])}"/>`;
        // angles: a square for a right angle, an arc for any other
        sh.ang.forEach(j => {
          if (G.curve || j >= poly.length) return; const n = poly.length, vv = poly[j], a = poly[(j + n - 1) % n], c = poly[(j + 1) % n], r = R * 0.26;
          const u1 = [a[0] - vv[0], a[1] - vv[1]], u2 = [c[0] - vv[0], c[1] - vv[1]], l1 = Math.hypot(...u1), l2 = Math.hypot(...u2), e1 = [u1[0] / l1, u1[1] / l1], e2 = [u2[0] / l2, u2[1] / l2];
          if (Math.abs(G.angs[j] - 90) < 1) { const q = r * 0.7; h += `<path class="sh-rt" d="M${(vv[0] + e1[0] * q).toFixed(1)} ${(vv[1] + e1[1] * q).toFixed(1)} L${(vv[0] + (e1[0] + e2[0]) * q).toFixed(1)} ${(vv[1] + (e1[1] + e2[1]) * q).toFixed(1)} L${(vv[0] + e2[0] * q).toFixed(1)} ${(vv[1] + e2[1] * q).toFixed(1)}"/>`; }
          else {
            const a1 = Math.atan2(e1[1], e1[0]); let dA = Math.atan2(e2[1], e2[0]) - a1; while (dA > Math.PI) dA -= 2 * Math.PI; while (dA <= -Math.PI) dA += 2 * Math.PI;
            if (G.angs[j] > 180) dA = dA > 0 ? dA - 2 * Math.PI : dA + 2 * Math.PI;
            const pts = Array.from({ length: 17 }, (x, k) => [vv[0] + r * Math.cos(a1 + dA * k / 16), vv[1] + r * Math.sin(a1 + dA * k / 16)]);
            h += `<path class="sh-ang" d="M${vv[0].toFixed(1)} ${vv[1].toFixed(1)} L${pts.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' L')} Z"/>`;
          }
        });
        if (sh.sym) G.axes.forEach(ax => {
          const ca = Math.cos(ax.a * D2R), sa = Math.sin(ax.a * D2R), ext = Math.max(...G.poly.map(q => Math.abs((q[0] - ax.p[0]) * ca + (q[1] - ax.p[1]) * sa)));
          const p = w(ax.p), a = (ax.a + sh.rot) * D2R, L = R * (ext + 0.2), dx = Math.cos(a) * L, dy = Math.sin(a) * L;
          h += `<line class="sh-sym" x1="${(p[0] - dx).toFixed(1)}" y1="${(p[1] - dy).toFixed(1)}" x2="${(p[0] + dx).toFixed(1)}" y2="${(p[1] + dy).toFixed(1)}"/>`;
        });
        G.sides.forEach((sd, j) => { const pts = sd.map(w), c = s.col['s' + i + '_' + j]; h += `<polyline class="sh-edge${sh.sm.includes(j) ? ' on' : ''}" points="${P2(pts)}"${c ? ` style="stroke:${esc(c)}"` : ''}/>`; });
        // equal sides: the same number of ticks across each side of one length
        sh.eq.forEach((j0, grp) => { const L0 = G.lens[j0]; if (L0 < 0) return; G.sides.forEach((sd, j) => {
          if (Math.abs(G.lens[j] - L0) > 1e-3) return; const [p, q] = sd.map(w), m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy), ux = dx / l, uy = dy / l;
          for (let t = 0; t <= grp; t++) { const o = (t - grp / 2) * 9, cx = m[0] + ux * o, cy = m[1] + uy * o; h += `<line class="sh-tick" x1="${(cx - uy * 11).toFixed(1)}" y1="${(cy + ux * 11).toFixed(1)}" x2="${(cx + uy * 11).toFixed(1)}" y2="${(cy - ux * 11).toFixed(1)}"/>`; }
        }); });
        G.sides.forEach((sd, j) => { h += `<polyline class="sh-side" data-side="${j}" points="${P2(sd.map(w))}"/>`; });
        const out = (p, d) => { const dx = p[0] - sh.x, dy = p[1] - sh.y, L = Math.hypot(dx, dy) || 1; return [p[0] + dx / L * d, p[1] + dy / L * d]; };
        const badge = (p, n, c) => `<g class="sh-badge"><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="15" style="fill:${c}"/>${T(p[0].toFixed(1), (p[1] + 1).toFixed(1), String(n), 18, '', 'middle', 700)}</g>`;
        sh.sm.forEach((j, k) => { const pts = G.sides[j] ? G.sides[j].map(w) : null; if (!pts) return; const m = pts.length === 2 ? [(pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2] : pts[Math.floor(pts.length / (G.curve === 'semicircle' ? 2 : 8))]; h += badge(out(m, 26), k + 1, SIDEC); });
        G.verts.forEach((v0, j) => {
          const p = w(v0), on = sh.vm.includes(j), c = s.col['v' + i + '_' + j];
          if (on || c) h += `<circle class="sh-dot" cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="10" style="fill:${esc(c || VXC)}"/>`;
          if (on) h += badge(out(p, 32), sh.vm.indexOf(j) + 1, VXC);
          h += `<circle class="sh-vx" data-v="${j}" cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="18"/>`;
        });
        const name = nameOf(sh), fs = clamp((layout(s).cw - 16) / (name.length * 0.56), 16, 28 * clamp(R / 98, 1, 1.3)), by = Math.max(...poly.map(p => p[1])) + (sh.sm.length || sh.vm.length ? 42 : 20) + fs * 0.7;
        if (s.hideNames && !ctx.shown('n' + i)) h += `<g data-q="n${i}"><rect class="qbox" x="${sh.x - 46}" y="${by - 22}" width="92" height="44" rx="10"/>${T(sh.x, by + 1, '?', 28, 'qtxt')}</g>`;
        else h += T(sh.x.toFixed(1), by.toFixed(1), name, fs.toFixed(1), cur ? 't-acc' : 't-ink');
        if (cur) { const [hx, hy] = handleAt(s, sh), a = sh.rot * D2R, e = [sh.x + s.R * 1.08 * Math.sin(a), sh.y - s.R * 1.08 * Math.cos(a)];
          h += `<line class="sh-hline" x1="${e[0].toFixed(1)}" y1="${e[1].toFixed(1)}" x2="${hx.toFixed(1)}" y2="${hy.toFixed(1)}"/><g data-turn="${i}"><circle class="sh-handle" cx="${hx.toFixed(1)}" cy="${hy.toFixed(1)}" r="20"/>` +
            `<path class="sh-harr" d="M${(hx - 8).toFixed(1)} ${(hy + 4).toFixed(1)} A9 9 0 1 1 ${(hx + 7).toFixed(1)} ${(hy + 6).toFixed(1)}"/></g>`; }
        g += h + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H.toFixed(0)}" xmlns="${NS}" role="img" aria-label="2D shapes">${g}</svg>`;
      size(ctx, W, +H.toFixed(0));
    },
    parts: '.sh-body, [data-side], [data-v]',
    partLabel(ctx, el) { const i = +el.closest('[data-s]').dataset.s, sh = ctx.s.shapes[i], n = ctx.s.hideNames && !ctx.shown('n' + i) ? `Shape ${i + 1}` : nameOf(sh); return el.dataset.side != null ? `${n}: side ${+el.dataset.side + 1}` : el.dataset.v != null ? `${n}: corner ${+el.dataset.v + 1}` : n; },
    part(ctx, el) {
      const g = el.closest && el.closest('.wyt [data-s]'); if (!g) return null; const i = g.dataset.s;
      if (el.dataset && el.dataset.side != null) return 's' + i + '_' + el.dataset.side;
      if (el.dataset && el.dataset.v != null) return 'v' + i + '_' + el.dataset.v;
      return el.classList && el.classList.contains('sh-body') ? 'f' + i : null;
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    countAll(sh) { const G = geom(sh.n, sh.reg), on = sh.sm.length === G.sides.length && sh.vm.length === G.verts.length; sh.sm = on ? [] : G.sides.map((_, j) => j); sh.vm = on ? [] : G.verts.map((_, j) => j); return !on; },
    turn(sh, d) { sh.rot = ((sh.rot + d) % 360 + 360) % 360; },
    // a tap acts at once (no pop-up): a "?" shows (or hides); a shape is picked; a side or a corner is counted (or uncounted);
    // the round handle turns the shape 45°
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q, on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      const g = el.closest && el.closest('[data-s]');
      if (!g) { if (ctx.sel) { ctx.sel = null; ctx.draw(); } return; }
      const i = +g.dataset.s, sh = s.shapes[i]; if (!sh) return;
      if (el.closest('[data-turn]')) { ctx.act(() => { s.cur = i; this.turn(sh, 45); }); ctx.sel = { s: i }; ctx.draw(); return ctx.toast(`Turned to ${sh.rot}°`); }
      if (el.dataset && el.dataset.v != null) { const j = +el.dataset.v; ctx.sel = { s: i }; return ctx.act(() => { s.cur = i; toggle(sh.vm, j); }); }
      if (el.dataset && el.dataset.side != null) { const j = +el.dataset.side; ctx.sel = { s: i }; return ctx.act(() => { s.cur = i; toggle(sh.sm, j); }); }
      if (s.cur === i && ctx.sel && ctx.sel.s === i) ctx.sel = null; else { s.cur = i; ctx.sel = { s: i }; }
      ctx.draw();
    },
    mount(ctx) {
      const { v } = ctx; let g = null;
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg()) return; const sg = e.target.closest('[data-s]'), turn = e.target.closest('[data-turn]');
        const p = svgPt(ctx.svg(), e), i = sg ? +sg.dataset.s : -1, sh = i >= 0 ? ctx.s.shapes[i] : null;
        g = { x: e.clientX, y: e.clientY, p, i, el: e.target, mode: null, turn: !!turn, x0: sh && sh.x, y0: sh && sh.y };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const s = ctx.s;
        if (!g.mode) {
          if (Math.hypot(e.clientX - g.x, e.clientY - g.y) < 12) return;
          TK.closePops(); g.mode = g.turn ? 'turn' : g.i >= 0 ? 'move' : 'none';
          if (g.mode !== 'none') { ctx.save(); s.cur = g.i; }
        }
        if (g.mode === 'none') return;
        const p = svgPt(ctx.svg(), e);
        if (g.mode === 'move') { const sh = s.shapes[g.i]; sh.x = clamp(g.x0 + p[0] - g.p[0], 20, W - 20); sh.y = clamp(g.y0 + p[1] - g.p[1], 20, s.H + s.R); ctx.sel = { s: g.i }; ctx.draw(); }
        else if (g.mode === 'turn') { const sh = s.shapes[g.i], a = Math.atan2(p[0] - sh.x, -(p[1] - sh.y)) / D2R; sh.rot = ((Math.round(a / 15) * 15) % 360 + 360) % 360; ctx.draw(); }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null;
        if (!G0.mode) return e.type === 'pointerup' && this.tap(ctx, G0.el, pt(e));
        if (G0.mode === 'turn') ctx.toast(`Turned to ${ctx.s.shapes[G0.i].rot}°`);
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    // drawing-unit points for help, coach and tests
    sideMid(ctx, i, j) { const s = ctx.s, sh = s.shapes[i], G = geom(sh.n, sh.reg), w = world(s, sh), sd = G.sides[j].map(w); const m = sd.length === 2 ? [(sd[0][0] + sd[1][0]) / 2, (sd[0][1] + sd[1][1]) / 2] : sd[Math.floor(sd.length / 4)]; return m; },
    vert(ctx, i, j) { const s = ctx.s, sh = s.shapes[i]; return world(s, sh)(geom(sh.n, sh.reg).verts[j]); },
    centre: (ctx, i) => { const sh = ctx.s.shapes[i]; return [sh.x, sh.y]; },
    handle: (ctx, i) => handleAt(ctx.s, ctx.s.shapes[i]),
    help: [
      { demo: 'tap', say: 'Tap a shape to pick it. Count, Symmetry and Turn under the picture work on it.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.centre(ctx, 0))] }) },
      { demo: 'tap', say: 'Tap each side to count it. Tap each corner to count it too.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.sideMid(ctx, 0, 0))] }) },
      { demo: 'drag', say: 'Drag the round handle to turn the shape. It is still the same shape.', show: ctx => { const i = ctx.s.cur, sh = ctx.s.shapes[i], [hx, hy] = def.handle(ctx, i), d = Math.hypot(hx - sh.x, hy - sh.y); return { pts: [P2S(ctx, hx, hy), P2S(ctx, sh.x + d * 0.7, sh.y - d * 0.7), P2S(ctx, sh.x + d, sh.y)] }; } },
      { demo: 'tap', say: 'Tap Symmetry: fold on a dashed line and both halves match.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="sym"]')] }) },
      { demo: 'field', say: 'Tap a ? to see how many sides or corners.', show: ctx => ({ tap: true, pts: [elC(ctx, `.wy-f [data-k="s${ctx.s.cur}"]`)] }) },
    ],
    tips: ['Turn a square 45°: it is still a square. Students often call it a diamond.',
      'Count sides by tapping each one: the numbers stop double counting.',
      'Mark equal sides (in the gear) on an isosceles triangle, a kite and a rhombus to compare them.',
      'hideNames: true shows ? under each shape; students name it, then tap to check.',
      'Show the angles (in the gear) on a right triangle: only one is a right angle.',
      'Shape − and + in the gear change the picked shape; Regular | Not regular is there too.'],
    coach: [
      { at: ctx => { const s = ctx.s, sh = s.shapes[0]; return R2S(ctx, sh.x - s.R, sh.y - s.R, 2 * s.R, 2 * s.R); }, say: 'Tap a side or a corner to count it.', side: 'right' },
      { at: ctx => { const [x, y] = def.handle(ctx, ctx.s.cur); return R2S(ctx, x - 22, y - 22, 44, 44); }, say: 'Drag this handle to turn the shape.', side: 'right' },
      HELPBTN],
    geom, keyOf, KEYS, layout,
  };
  TK.define(def);
})();
