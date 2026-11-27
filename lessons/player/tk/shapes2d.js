/* Kit tool: shapes2d (2D shapes). Key and set-up keys as before: { k: 'shapes2d', shapes: [name | { name, rotate, regular }],
   shape (one shape), show: ['sides', 'vertices', 'symmetry', 'angles'], hideNames, rotate, regular }.
   Every shape name the lessons use: circle, oval (ellipse), semicircle, triangle, right (angled) triangle, equilateral,
   isosceles and scalene triangles, square, rectangle (oblong), rhombus (diamond), parallelogram, trapezoid (trapezium),
   kite, quadrilateral, pentagon, hexagon, octagon (regular ...), star, house. Up to 8 shapes.
   Gestures: drag a shape to move it; drag its round handle to turn it; tap a shape, a side or a corner -> bubble;
   draw a ring round shapes to act on them together. Header: the tapped shape's sides, corners (vertices), lines of
   symmetry and name ("?" until shown; the name is a choice list). Recolour a shape, a side or a corner. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, num, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size, svgPt, T } = TK.util;
  if (!document.getElementById('tk-css-shapes2d')) {
    const st = document.createElement('style'); st.id = 'tk-css-shapes2d';
    st.textContent = `.wyt .sh-body { stroke: none; cursor: grab; }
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
.wyt .sh-bg { fill: transparent; }
/* a long choice list (the shape names) in 3 columns, so it fits a 768 px screen */
.wy-kp.choice:has(.kp-keys > button:nth-child(9)) { width: 640px; }
.wy-kp.choice .kp-keys:has(> button:nth-child(9)) { grid-template-columns: repeat(3, 1fr); }
.wy-kp.choice .kp-keys:has(> button:nth-child(9)) > button { font-size: 16px; line-height: 1.1; padding: 0 10px; }`;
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
    'rhombus', 'parallelogram', 'trapezium', 'kite', 'quadrilateral', 'pentagon', 'hexagon', 'octagon', 'star', 'house'];
  const NAMES = { trapezium: 'trapezoid' };          // the US word the lessons say
  const REGULAR = ['triangle', 'pentagon', 'hexagon', 'octagon'];
  const keyOf = v => { let s = String(v || '').toLowerCase().replace(/[-_]/g, ' ').replace(/\s+/g, ' ').trim(); if (ALIAS[s]) return ALIAS[s]; const t = s.replace(/s$/, ''); return ALIAS[t] || (KEYS.includes(t) ? t : KEYS.includes(s) ? s : null); };
  function symAxes(pts) {
    const n = pts.length, c = [pts.reduce((a, p) => a + p[0], 0) / n, pts.reduce((a, p) => a + p[1], 0) / n], out = [], cand = [];
    pts.forEach((p, i) => { const q = pts[(i + 1) % n]; cand.push(p, [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]); });
    cand.forEach(p => {
      const dx = p[0] - c[0], dy = p[1] - c[1]; if (Math.hypot(dx, dy) < 1e-9) return;
      const a = ((Math.atan2(dy, dx) / D2R) % 180 + 180) % 180;
      if (out.some(o => Math.abs(o.a - a) < 0.5 || Math.abs(Math.abs(o.a - a) - 180) < 0.5)) return;
      const ux = Math.cos(a * D2R), uy = Math.sin(a * D2R);
      const ok = pts.every(q => { const vx = q[0] - c[0], vy = q[1] - c[1], t = vx * ux + vy * uy, rx = c[0] + 2 * t * ux - vx, ry = c[1] + 2 * t * uy - vy; return pts.some(r => Math.hypot(r[0] - rx, r[1] - ry) < 1e-3); });
      if (ok) out.push({ p: c, a });
    });
    return out;
  }
  const GEO = {};
  // a shape in its own units (half-size 1, centred): outline, sides, vertices, symmetry lines, counts
  function geom(k, reg) {
    const id = k + (reg === false ? '/irr' : ''); if (GEO[id]) return GEO[id];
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
    if (P[k]) poly = P[k].map(p => p.slice());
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
    if (curve) axes = axes.map(x => ({ p: tf(x.p), a: x.a })); else axes = symAxes(poly);
    const nv = verts.length, len = sd => sd.length === 2 ? Math.hypot(sd[1][0] - sd[0][0], sd[1][1] - sd[0][1]) : -1;
    const angle = j => { if (curve) return null; const v = poly[j], a = poly[(j + nv - 1) % nv], b = poly[(j + 1) % nv], ux = a[0] - v[0], uy = a[1] - v[1], wx = b[0] - v[0], wy = b[1] - v[1];
      let d = Math.acos(clamp((ux * wx + uy * wy) / (Math.hypot(ux, uy) * Math.hypot(wx, wy)), -1, 1)) / D2R;
      // reflex corners (the star's inner points, the house has none): the inside angle is more than 180
      const cr = ux * wy - uy * wx, area = poly.reduce((s2, p, i) => s2 + p[0] * poly[(i + 1) % nv][1] - poly[(i + 1) % nv][0] * p[1], 0);
      if (cr * area > 0) d = 360 - d; return d; };
    const angs = verts.map((_, j) => angle(j)), right = angs.filter(a => a != null && Math.abs(a - 90) < 1).length;
    const info = curve === 'semicircle' ? { sides: '2', verts: '2', sym: '1', curved: 1 } : curve ? { sides: '1', verts: '0', sym: many ? 'many' : String(axes.length), curved: 1 }
      : { sides: String(nv), verts: String(nv), sym: String(axes.length), right };
    GEO[id] = { key: k, poly, sides, verts, axes, many, curve, info, lens: sides.map(len), angs };
    return GEO[id];
  }
  const nameOf = sh => sh.label || NAMES[sh.n] || sh.n;
  const nice = n => (NAMES[n] || n);
  const listOf = v => Array.isArray(v) ? v : (typeof v === 'string' && v.trim() ? v.split(',').map(x => x.trim()).filter(Boolean) : []);
  function layout(s) {
    const n = s.shapes.length, per = n <= 4 ? Math.max(1, n) : Math.ceil(n / 2), rows = Math.ceil(n / per), cw = W / Math.max(per, 2);
    const R = Math.min(98, cw * 0.3), rowH = 2 * R * 1.2 + 120;
    return { R, cw, per, rowH, H: rows * rowH + 20, at: i => [cw * ((i % per) + 0.5) + (W - cw * per) / 2, 70 + Math.floor(i / per) * rowH + R * 1.2] };
  }
  function place(s) { const L = layout(s); s.R = L.R; s.H = L.H; s.shapes.forEach((sh, i) => { [sh.x, sh.y] = L.at(i); }); }
  const world = (s, sh) => { const c = Math.cos(sh.rot * D2R), sn = Math.sin(sh.rot * D2R), R = s.R; return p => [sh.x + R * (p[0] * c - p[1] * sn), sh.y + R * (p[0] * sn + p[1] * c)]; };
  const P2 = pts => pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ');
  const handleAt = (s, sh) => { const a = sh.rot * D2R, d = s.R * 1.42; return [sh.x + d * Math.sin(a), sh.y - d * Math.cos(a)]; };
  const toggle = (a, x) => { const i = a.indexOf(x); if (i >= 0) a.splice(i, 1); else a.push(x); };

  const def = {
    key: 'shapes2d', title: '2D shapes', icon: '⬠', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-shapes2d',
    winW: (ctx, AW) => Math.min(880, AW * 0.5),
    init(cfg) {
      let list = cfg.shapes != null ? listOf(cfg.shapes) : cfg.shape != null ? [cfg.shape] : cfg.name != null ? [cfg.name] : ['square', 'rectangle', 'triangle', 'circle'];
      const show = new Set(listOf(cfg.show).map(x => String(x).toLowerCase().trim()));
      const opt = { sides: show.has('sides'), verts: show.has('vertices') || show.has('vertex') || show.has('corners'), sym: show.has('symmetry') || show.has('lines of symmetry'), ang: show.has('angles') || show.has('right angles') };
      let shapes = list.map(x => {
        const o = x && typeof x === 'object' ? x : { name: x }, k = keyOf(o.name || o.shape); if (!k) return null;
        const reg = o.regular != null ? o.regular !== false : cfg.regular != null ? cfg.regular !== false : true;
        const sh = { n: k, reg, rot: num(o.rotate, num(cfg.rotate, 0)) || 0, sm: [], vm: [], sym: opt.sym, ang: [], eq: [] };
        const raw = String(o.name || o.shape).trim(); if (raw && raw.toLowerCase() !== k && !ALIAS[raw.toLowerCase()] && !/s$/.test(raw)) sh.label = raw;
        const G = geom(k, reg); if (opt.sides) sh.sm = G.sides.map((_, j) => j); if (opt.verts) sh.vm = G.verts.map((_, j) => j); if (opt.ang && !G.curve) sh.ang = G.verts.map((_, j) => j);
        return sh;
      }).filter(Boolean).slice(0, 8);
      if (!shapes.length) shapes = ['square', 'triangle', 'circle'].map(k => ({ n: k, reg: true, rot: 0, sm: [], vm: [], sym: opt.sym, ang: [], eq: [] }));
      const s = { shapes, cur: 0, opt, hideNames: !!cfg.hideNames, rev: {} };
      if (!s.hideNames) shapes.forEach((_, i) => { s.rev['n' + i] = true; });
      place(s);
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.shapes.forEach(sh => { sh.sm = sh.sm || []; sh.vm = sh.vm || []; sh.ang = sh.ang || []; sh.eq = sh.eq || []; }); if (!s.R) place(s); s.cur = clamp(s.cur || 0, 0, s.shapes.length - 1); },
    read(ctx) {
      const s = ctx.s, i = s.cur, sh = s.shapes[i]; if (!sh) return [];
      const G = geom(sh.n, sh.reg), out = [
        { k: 's' + i, label: G.curve ? 'Sides (curved)' : 'Sides', val: G.info.sides },
        { k: 'v' + i, label: 'Corners', val: G.info.verts }];
      if (s.opt.sym || sh.sym) out.push({ k: 'y' + i, label: 'Lines of symmetry', val: G.info.sym, small: true });
      if (s.opt.ang && !G.curve) out.push({ k: 'a' + i, label: 'Right angles', val: String(G.info.right), small: true });
      out.push({ k: 'n' + i, label: s.shapes.length > 1 ? `Shape ${i + 1}` : 'Shape', val: nameOf(sh), big: true });
      return out;
    },
    edit: new Proxy({}, { get: (o, k) => typeof k === 'string' && /^n\d+$/.test(k) ? ctx => ({ title: 'Change this shape', value: ctx.s.shapes[+k.slice(1)].n, choice: KEYS.map(x => [x, nice(x)]),
      ok: v => { const sh = ctx.s.shapes[+k.slice(1)]; if (!KEYS.includes(v)) return false; sh.n = v; delete sh.label; sh.sm = []; sh.vm = []; sh.ang = []; sh.eq = []; def.clearCols(ctx.s, +k.slice(1)); } }) : undefined }),
    clearCols(s, i) { Object.keys(s.col).forEach(id => { if (id === 'f' + i || id.startsWith('s' + i + '_') || id.startsWith('v' + i + '_')) delete s.col[id]; }); },
    extras(ctx) {
      const s = ctx.s, sh = s.shapes[s.cur]; if (!sh || !REGULAR.includes(sh.n)) return '';
      return `<div class="wy-seg" role="group" aria-label="Regular or not"><button type="button" data-reg="1" aria-pressed="${sh.reg !== false}" title="Regular: equal sides and equal angles" aria-label="Regular"><span class="lg">Regular</span><span class="sh">Reg.</span></button>` +
        `<button type="button" data-reg="0" aria-pressed="${sh.reg === false}" title="Not regular" aria-label="Not regular"><span class="lg">Not regular</span><span class="sh">Not</span></button></div>`;
    },
    headClick(ctx, b) {
      if (b.dataset.reg == null) return; const sh = ctx.s.shapes[ctx.s.cur], r = b.dataset.reg === '1'; if (sh.reg === r) return;
      ctx.act(() => { sh.reg = r; sh.sm = []; sh.vm = []; sh.ang = []; sh.eq = []; def.clearCols(ctx.s, ctx.s.cur); });
    },
    note(ctx) { const s = ctx.s; return s.shapes.length > 1 ? `Shape ${s.cur + 1} of ${s.shapes.length}: tap a shape to read it.` : ''; },
    summary: ctx => ({ shapes: ctx.s.shapes.map(sh => ({ name: nameOf(sh), rot: sh.rot, sides: sh.sm.length, corners: sh.vm.length, sym: sh.sym })), current: ctx.s.cur, coloured: Object.keys(ctx.s.col).length, ink: ctx.s.ink.length }),
    draw(ctx) {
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
        const by = Math.max(...poly.map(p => p[1])) + (sh.sm.length || sh.vm.length ? 62 : 38), name = nameOf(sh), fs = clamp((layout(s).cw - 16) / (name.length * 0.56), 16, 28);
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
    colAct(s, id, hint, label) { return { id: 'col', ic: 'palette', label: label || 'Colour', hint, colour: { get: () => s.col[id] || null, set: x => { if (x) s.col[id] = x; else delete s.col[id]; } } }; },
    countAll(sh) { const G = geom(sh.n, sh.reg), on = sh.sm.length === G.sides.length && sh.vm.length === G.verts.length; sh.sm = on ? [] : G.sides.map((_, j) => j); sh.vm = on ? [] : G.verts.map((_, j) => j); return !on; },
    turn(sh, d) { sh.rot = ((sh.rot + d) % 360 + 360) % 360; },
    shapeActs(ctx, i) {
      const s = ctx.s, sh = s.shapes[i]; if (!sh) return null; ctx.sel = { s: i };
      const G = geom(sh.n, sh.reg), counted = sh.sm.length === G.sides.length && sh.vm.length === G.verts.length;
      return { title: s.hideNames && !ctx.shown('n' + i) ? `Shape ${i + 1}` : nameOf(sh), acts: [
        { id: 'count', ic: 'tap', label: counted ? 'Hide the counting' : 'Count sides and corners', hint: 'Or tap each side and corner', pri: true, run: () => { this.countAll(sh); } },
        { id: 'sym', ic: 'split', label: sh.sym ? 'Hide the lines of symmetry' : 'Show lines of symmetry', hint: 'Fold on a line: both halves match', run: () => { sh.sym = !sh.sym; } },
        { id: 'turn', ic: 'reset', label: 'Turn 45°', hint: 'Or drag the round handle', run: () => this.turn(sh, 45) },
        this.colAct(s, 'f' + i, 'Colour the shape')] };
    },
    sideActs(ctx, i, j) {
      const s = ctx.s, sh = s.shapes[i]; if (!sh) return null; ctx.sel = { s: i };
      const G = geom(sh.n, sh.reg), on = sh.sm.includes(j), L0 = G.lens[j], grp = sh.eq.findIndex(k => Math.abs(G.lens[k] - L0) < 1e-3), same = G.lens.filter(l => Math.abs(l - L0) < 1e-3).length;
      return { title: `Side ${j + 1}`, acts: [
        { id: 'count', ic: 'tap', label: on ? 'Uncount this side' : 'Count this side', hint: 'Tap each side to count them', pri: true, run: () => toggle(sh.sm, j) },
        { id: 'eq', ic: 'mark', label: grp >= 0 ? 'Take the marks off' : 'Mark equal sides', hint: G.curve ? 'Only straight sides have a length' : same > 1 ? `${same} sides are this long` : 'No other side is this long', dis: !!G.curve && L0 < 0, why: 'A curved side cannot be matched', run: () => { if (grp >= 0) sh.eq.splice(grp, 1); else sh.eq.push(j); if (grp < 0) ctx.toast(same > 1 ? `${same} sides are the same length` : 'No other side is this long'); } },
        this.colAct(s, 's' + i + '_' + j, 'Colour this side')] };
    },
    vertActs(ctx, i, j) {
      const s = ctx.s, sh = s.shapes[i]; if (!sh) return null; ctx.sel = { s: i };
      const G = geom(sh.n, sh.reg), on = sh.vm.includes(j), a = G.angs[j], shownA = sh.ang.includes(j);
      const what = a == null ? '' : Math.abs(a - 90) < 1 ? 'This is a right angle' : a < 90 ? 'Smaller than a right angle' : 'Bigger than a right angle';
      return { title: `Corner ${j + 1}`, acts: [
        { id: 'count', ic: 'tap', label: on ? 'Uncount this corner' : 'Count this corner', hint: 'Tap each corner to count them', pri: true, run: () => toggle(sh.vm, j) },
        { id: 'ang', ic: 'mark', label: shownA ? 'Hide the angle' : 'Show the angle', hint: 'Is it a right angle?', dis: a == null, why: 'A curve meets a line here: there is no angle to show', run: () => { toggle(sh.ang, j); if (!shownA) ctx.toast(what); } },
        this.colAct(s, 'v' + i + '_' + j, 'Colour this corner')] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s, sel = ref.ids.filter(i => i < s.shapes.length); if (!sel.length) return null; ctx.sel = { many: sel };
      const cs = sel.map(i => s.col['f' + i] || null), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      return { title: `${sel.length} shape${sel.length === 1 ? '' : 's'} circled`, acts: [
        { id: 'col', ic: 'palette', label: 'Colour them', hint: 'Show a group in one colour', pri: true, colour: { get: () => same, set: x => sel.forEach(i => { if (x) s.col['f' + i] = x; else delete s.col['f' + i]; }) } },
        { id: 'count', ic: 'tap', label: 'Count sides and corners', hint: 'For every circled shape', run: () => { const on = !sel.every(i => { const sh = s.shapes[i], G = geom(sh.n, sh.reg); return sh.sm.length === G.sides.length && sh.vm.length === G.verts.length; }); sel.forEach(i => { const sh = s.shapes[i], G = geom(sh.n, sh.reg); sh.sm = on ? G.sides.map((_, j) => j) : []; sh.vm = on ? G.verts.map((_, j) => j) : []; }); } },
        { id: 'turn', ic: 'reset', label: 'Turn them 45°', hint: 'Each turns round its middle', run: () => sel.forEach(i => this.turn(s.shapes[i], 45)) }] };
    },
    bgActs(ctx) {
      const s = ctx.s; ctx.sel = null;
      const marks = s.shapes.some(sh => sh.sm.length || sh.vm.length || sh.ang.length || sh.eq.length || sh.sym);
      return { title: 'The shapes', acts: [
        { id: 'line', ic: 'join', label: 'Line them up again', hint: 'Back to their places, not turned', pri: true, run: () => { place(s); s.shapes.forEach(sh => { sh.rot = 0; }); } },
        { id: 'clear', ic: 'reset', label: 'Clear the marks', hint: 'Counting, angles, ticks and lines', dis: !marks, why: 'There are no marks yet', run: () => s.shapes.forEach(sh => { sh.sm = []; sh.vm = []; sh.ang = []; sh.eq = []; sh.sym = false; }) }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q; ctx.act(() => { s.rev[k] = true; }); return; }
      const g = el.closest && el.closest('[data-s]');
      if (!g) { if (el.closest && el.closest('[data-bg]')) ctx.bubble(at, () => this.bgActs(ctx)); return; }
      const i = +g.dataset.s; if (s.cur !== i) s.cur = i;
      if (el.dataset && el.dataset.v != null) { const j = +el.dataset.v; ctx.sel = { s: i }; ctx.draw(); return ctx.bubble(at, () => this.vertActs(ctx, i, j)); }
      if (el.dataset && el.dataset.side != null) { const j = +el.dataset.side; ctx.sel = { s: i }; ctx.draw(); return ctx.bubble(at, () => this.sideActs(ctx, i, j)); }
      if (el.closest('[data-turn]')) { ctx.draw(); return ctx.bubble(at, () => this.shapeActs(ctx, i)); }
      ctx.sel = { s: i }; ctx.draw(); ctx.bubble(at, () => this.shapeActs(ctx, i));
    },
    mount(ctx) {
      const { v } = ctx; let g = null, lasso = null;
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
          TK.closePops(); g.mode = g.turn ? 'turn' : g.i >= 0 ? 'move' : 'lasso';
          if (g.mode === 'lasso') { lasso = document.createElementNS(NS, 'rect'); lasso.setAttribute('class', 'wy-lasso'); lasso.setAttribute('rx', 16); ctx.svg().appendChild(lasso); }
          else { ctx.save(); s.cur = g.i; }
        }
        const p = svgPt(ctx.svg(), e);
        if (g.mode === 'move') { const sh = s.shapes[g.i]; sh.x = clamp(g.x0 + p[0] - g.p[0], 20, W - 20); sh.y = clamp(g.y0 + p[1] - g.p[1], 20, s.H + s.R); ctx.sel = { s: g.i }; ctx.draw(); }
        else if (g.mode === 'turn') { const sh = s.shapes[g.i], a = Math.atan2(p[0] - sh.x, -(p[1] - sh.y)) / D2R; sh.rot = ((Math.round(a / 15) * 15) % 360 + 360) % 360; ctx.draw(); }
        else {
          const x = Math.min(p[0], g.p[0]), y = Math.min(p[1], g.p[1]), w = Math.abs(p[0] - g.p[0]), h = Math.abs(p[1] - g.p[1]);
          Object.entries({ x, y, width: w, height: h }).forEach(([a, b]) => lasso.setAttribute(a, b));
          g.ids = s.shapes.map((sh, i) => sh.x > x && sh.x < x + w && sh.y > y && sh.y < y + h ? i : -1).filter(i => i >= 0);
        }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null; if (lasso) { lasso.remove(); lasso = null; }
        if (!G0.mode) return e.type === 'pointerup' && this.tap(ctx, G0.el, pt(e));
        if (G0.mode === 'turn') ctx.toast(`Turned to ${ctx.s.shapes[G0.i].rot}°`);
        if (G0.mode === 'lasso') { if (G0.ids && G0.ids.length) { const ref = { ids: G0.ids }; ctx.sel = { many: G0.ids }; ctx.draw(); return ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); } ctx.draw(); }
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    // drawing-unit points for help, coach and tests
    sideMid(ctx, i, j) { const s = ctx.s, sh = s.shapes[i], G = geom(sh.n, sh.reg), w = world(s, sh), sd = G.sides[j].map(w); const m = sd.length === 2 ? [(sd[0][0] + sd[1][0]) / 2, (sd[0][1] + sd[1][1]) / 2] : sd[Math.floor(sd.length / 4)]; return m; },
    vert(ctx, i, j) { const s = ctx.s, sh = s.shapes[i]; return world(s, sh)(geom(sh.n, sh.reg).verts[j]); },
    centre: (ctx, i) => { const sh = ctx.s.shapes[i]; return [sh.x, sh.y]; },
    handle: (ctx, i) => handleAt(ctx.s, ctx.s.shapes[i]),
    help: [
      { demo: 'tap', say: 'Tap a shape. A bubble counts its sides and corners, or turns it.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.centre(ctx, 0))] }) },
      { demo: 'tap', say: 'Tap each side to count it. Tap Mark equal sides to compare them.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.sideMid(ctx, 0, 0))] }) },
      { demo: 'drag', say: 'Drag the round handle to turn the shape. It is still the same shape.', show: ctx => { const i = ctx.s.cur, sh = ctx.s.shapes[i], [hx, hy] = def.handle(ctx, i), d = Math.hypot(hx - sh.x, hy - sh.y); return { pts: [P2S(ctx, hx, hy), P2S(ctx, sh.x + d * 0.7, sh.y - d * 0.7), P2S(ctx, sh.x + d, sh.y)] }; } },
      { demo: 'tap', say: 'Tap Show lines of symmetry: fold on a line and both halves match.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.centre(ctx, ctx.s.shapes.length > 1 ? 1 : 0))] }) },
      { demo: 'field', say: 'Tap a ? to see the count. Tap the shape name to change the shape.', show: ctx => ({ tap: true, pts: [elC(ctx, `.wy-f [data-k="n${ctx.s.cur}"]`)] }) },
    ],
    tips: ['Turn a square 45°: it is still a square. Students often call it a diamond.',
      'Count sides by tapping each one: the numbers stop double counting.',
      'Mark equal sides on an isosceles triangle, a kite and a rhombus to compare them.',
      'hideNames: true shows ? under each shape; students name it, then tap to check.',
      'Show the angle on each corner of a right triangle: only one is a right angle.'],
    coach: [
      { at: ctx => { const s = ctx.s, sh = s.shapes[0]; return R2S(ctx, sh.x - s.R, sh.y - s.R, 2 * s.R, 2 * s.R); }, say: 'Tap a shape to count its sides and corners.', side: 'right' },
      { at: ctx => { const [x, y] = def.handle(ctx, ctx.s.cur); return R2S(ctx, x - 22, y - 22, 44, 44); }, say: 'Drag this handle to turn the shape.', side: 'right' },
      HELPBTN],
    geom, keyOf, KEYS, layout,
  };
  void ellipse;
  TK.define(def);
})();
