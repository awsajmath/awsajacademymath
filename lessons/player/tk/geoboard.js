/* Kit tool: geoboard (Geoboard: stretch bands between pegs).
   Set-up keys: { k: 'geoboard', size, shapes: [[[x, y], ...], ...], show: ["sides","vertices","area","perimeter","angles"], copy, label, unit }.
   size = pegs per side (3 to 11; 5 when not given; grows to fit the shapes). A shape is a list of pegs [column, row], counted
   from the TOP-LEFT peg (row 0 is the top row), so [[2,0],[4,1],[3,4],[1,4],[0,1]] is an upright pentagon; any polygon works
   (the G1 plus shape and 4-point star are hand-set lists of 12 and 8 pegs). Several shapes = several bands, each its own colour.
   show picks the readings under the picture (each "?" until tapped; sides and vertices when not given). copy: true draws the
   shapes on a board beside an empty one ("Copy this"). unit: the length unit of the readings ("cm"; units when not given).
   Tools audit 18 Dec, round 2 (Tim approved the mockup "Build it as shown": mockups/geoboard_mock2.html #A-#E,
   48-geoboard-round2-before-after.png). The look: a plain flat cream board with one thick dark outline and round corners (no
   wood, no gradient, no shadow), big solid near-black pegs (the corners of the band a little bigger), each band one thick solid
   stroke with round joins in a flat bright colour and a light tint inside (no gloss, no double line, no stretch shadow). Parts
   orange and green, answers blue, big bold labels, one idea a step.
   Show me (def.demo, the shared frame): the plan comes from the problem (P = probInfo: its words and its answers) and the
   set-up's band; a plan is offered only when it lands on the problem's own answer (its numbers, its shape word):
     perim   A B  count each side with jump arcs (orange, green), the sum growing under the board, then the side lengths and
                  the sum in blue: cm (m ...) when the problem says so, else units. A rectangle: top, side, the 2 that match,
                  add. Other shapes: 1 or 2 sides a step. A set-up with no band builds the problem's square or rectangle.
     sides   C    number the sides (orange), then the corners (green rings; "vertices" when the problem says vertices).
     angles       look at each corner, then the square corners marked green: how many right angles.
     name         count the sides, then what names it (right angles, equal sides, parallel sides, corners), the name in blue.
     draw         a shape to draw ("Draw a hexagon"): stretch the band peg by peg, close it, count sides and corners.
     area ...     (22 Dec) area by rows, half squares, two shapes compared, split, half of a rectangle, area and perimeter, a missing
                   side: the plans of tk/grid.js (AwsajPoly), read from the problem's own picture, drawn here with a band. And:
                   find the triangle / the shape with 4 sides, "it is a pentagon" (yes or no), every name, all squares are
                   rectangles, lines of symmetry, parallel and perpendicular lines, plot points and name the shape.
     line    D    a blank board: a horizontal / vertical line N spaces long (jump arcs, an arrow, the word); 1 of each.
   The last step has a Why line and a plain Class echo (TK.EQ.end). New parts pop in one after another (Web Animations;
   nothing moves with reduced motion). No plan: no Show me (Try it is the free board).
   Try it (mockup E): tap pegs to stretch the band, tap the first peg to close it (drag peg to peg works too); flat colour
   swatches under the board; a card says what to make ("Make a rectangle: 4 by 2"), a gentle hint when the band is not it
   yet ("That is 3 by 2. Make it 4 by 2."), then Yes! with the answer. Back takes back the last peg; Answer / Clear on the bar.
   The free board (no plan): every band move of the old tool: tap a corner then a peg to move it, drag a corner, Count sides,
   Squares (area and perimeter), readings under the picture, Pegs on each side / Take the band off behind the gear. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PC = window.AwsajPC; if (!TK || !W1 || !PC) return;
  const { clamp, int, esc, NS, P2S, R2S, elC, HELPBTN, size, fracHTML, fmt } = TK.util;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const MINN = 3, MAXN = 11, DW = 440, SH = 500;
  const SHOWS = ['sides', 'vertices', 'area', 'perimeter', 'angles'];
  const C = { ink: '#1A1614', ol: '#2B211B', brd: '#FFFDF7', peg: '#2E2A27', bl: '#1857b8', o: '#FFD8B5', oe: '#E07A1F', ot: '#C8620F', g: '#CDEEDB', ge: '#1E8A4C',
    mut: '#9C9085', card: '#EEF4FF', hint: '#FFF4DC', hinte: '#E8D2A8', hintt: '#5A3D00' };
  // the band colours: [stroke, tint]
  const BAND = { red: ['#e8352e', '#fde3e1'], purple: ['#7b3fe4', '#ece3fc'], teal: ['#0fa89a', '#d5f3ef'], pink: ['#e0428f', '#fbe0ed'], yellow: ['#f2b705', '#fdf3cf'], blue: ['#1f6fe0', '#dde9fb'] };
  const PALN = Object.keys(BAND), PAL = PALN.map(k => BAND[k][0]);
  const NAMEC = Object.assign({ '#1E88E5': 'blue', '#E53935': 'red', '#43A047': 'green', '#FB8C00': 'orange', '#D81B60': 'pink', '#8E44AD': 'purple', '#FDD835': 'yellow' },
    Object.fromEntries(PALN.map(k => [BAND[k][0].toUpperCase(), k])));
  const tintOf = c => { const k = PALN.find(x => BAND[x][0].toUpperCase() === String(c).toUpperCase()); return k ? BAND[k][1] : null; };
  if (!document.getElementById('tk-css-geoboard')) {
    const st = document.createElement('style'); st.id = 'tk-css-geoboard';
    st.textContent = `.wyt [data-gb-pop] { transform-box: fill-box; transform-origin: center; }
.wyt .gbx-t { pointer-events: none; font-family: Lexend, Andika, var(--ui, sans-serif); }
.wyt[data-tool="geoboard"] [data-peg], .wyt[data-tool="geoboard"] [data-sw], .wyt[data-tool="geoboard"] [data-band] { cursor: pointer; }
.wyt[data-tool="geoboard"] .gb-phit.sel, .wyt[data-tool="geoboard"] .gb-phit.tgt { fill: #1857b8; fill-opacity: .18; stroke: #1857b8; stroke-width: 4; }
.wyt[data-tool="geoboard"] .gbx-eq { display: inline-flex; align-items: center; gap: 8px; white-space: nowrap; font-size: calc(var(--k, 1) * 1em); }
.wyt.narrow[data-tool="geoboard"] .gbx-eq { font-size: calc(var(--kn, 1) * 1em); }
`;
    document.head.appendChild(st);
  }

  /* ---------------- shape math (pegs [column, row]) */
  const same = (a, b) => a && b && a[0] === b[0] && a[1] === b[1];
  // the corners of a closed band: repeated pegs and pegs in the middle of a straight side do not count
  function corners(pts) {
    let p = pts.filter((q, i) => !same(q, pts[(i + 1) % pts.length]));
    for (let k = 0; k < 3 && p.length > 2; k++) p = p.filter((q, i) => { const a = p[(i + p.length - 1) % p.length], b = p[(i + 1) % p.length]; return (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) !== 0 || ((q[0] - a[0]) * (b[0] - q[0]) + (q[1] - a[1]) * (b[1] - q[1])) < 0; });
    return p;
  }
  const rightAt = (p, i) => { const a = p[(i + p.length - 1) % p.length], q = p[i], b = p[(i + 1) % p.length]; return (a[0] - q[0]) * (b[0] - q[0]) + (a[1] - q[1]) * (b[1] - q[1]) === 0; };
  const len = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
  const d2 = (a, b) => (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2;
  const whole = x => Math.abs(x - Math.round(x)) < 1e-6;
  function crosses(p) { for (let i = 0; i < p.length; i++) for (let j = i + 2; j < p.length; j++) { if (i === 0 && j === p.length - 1) continue; if (PC.segX(p[i], p[(i + 1) % p.length], p[j], p[(j + 1) % p.length])) return true; } return false; }
  function counts(b) {
    const p = corners(b.pts), n = p.length;
    if (n < 3) return { sides: n, vertices: n, area: 0, perimeter: 0, angles: 0, cross: false, whole: true };
    const per = p.reduce((s, q, i) => s + len(q, p[(i + 1) % n]), 0);
    return { sides: n, vertices: n, area: Math.abs(PC.area(p)), perimeter: per, whole: whole(per), angles: p.filter((q, i) => rightAt(p, i)).length, cross: crosses(p) };
  }
  // shoelace on the screen (y down): > 0 is clockwise as we see it
  const sArea = p => p.reduce((s, q, i) => { const r = p[(i + 1) % p.length]; return s + q[0] * r[1] - r[0] * q[1]; }, 0) / 2;
  // the corners clockwise, starting at the top-left corner (so a rectangle's side 0 is its top)
  function orderCW(p0) {
    const p = p0.slice(); if (sArea(p) < 0) p.reverse();
    let k = 0; p.forEach((q, i) => { if (q[1] < p[k][1] || (q[1] === p[k][1] && q[0] < p[k][0])) k = i; });
    return p.slice(k).concat(p.slice(0, k));
  }
  const dirOf = (p, i) => { const a = p[i], b = p[(i + 1) % p.length]; return [b[0] - a[0], b[1] - a[1]]; };
  const par = (p, i, j) => { const u = dirOf(p, i), w = dirOf(p, j); return u[0] * w[1] - u[1] * w[0] === 0; };
  const axis = (p, i) => { const u = dirOf(p, i); return u[0] === 0 || u[1] === 0; };
  const POLY = { 3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon' };
  // what a band is: its corners (clockwise from the top left), its names, its best name
  function shapeInfo(pts) {
    const p = orderCW(corners(pts)), n = p.length, L2 = p.map((q, i) => d2(q, p[(i + 1) % n])), ra = n >= 3 ? p.filter((q, i) => rightAt(p, i)).length : 0;
    const names = new Set(), cr = n >= 3 && crosses(p); let best = POLY[n] || null;
    if (POLY[n] && !cr) names.add(POLY[n]);
    if (n === 4 && !cr) {
      const eq4 = L2.every(x => x === L2[0]), p02 = par(p, 0, 2), p13 = par(p, 1, 3);
      if (ra === 4 && eq4) { ['square', 'rectangle', 'rhombus', 'parallelogram'].forEach(x => names.add(x)); best = 'square'; }
      else if (ra === 4) { names.add('rectangle'); names.add('parallelogram'); best = 'rectangle'; }
      else if (eq4) { names.add('rhombus'); names.add('parallelogram'); best = 'rhombus'; }
      else if (p02 && p13) { names.add('parallelogram'); best = 'parallelogram'; }
      else if (p02 || p13) { names.add('trapezoid'); best = 'trapezoid'; }
      else if ((L2[0] === L2[1] && L2[2] === L2[3]) || (L2[1] === L2[2] && L2[3] === L2[0])) { names.add('kite'); best = 'kite'; }
    }
    if (n === 3 && !cr) { if (L2[0] === L2[1] || L2[1] === L2[2] || L2[2] === L2[0]) names.add('isosceles'); else names.add('scalene'); if (ra) names.add('right'); }
    return { p, n, ra, L2, lens: L2.map(Math.sqrt), names, best, cross: cr };
  }
  const areaHTML = a => { const w = Math.floor(a + 1e-9), h = a - w > 0.25; return (w || !h ? fmt(w) : '') + (h ? (w ? ' ' : '') + fracHTML(1, 2) : ''); };
  const areaTxt = a => { const w = Math.floor(a + 1e-9), h = a - w > 0.25; return (w || !h ? String(w) : '') + (h ? (w ? ' and ' : '') + 'a half' : ''); };

  /* ---------------- drawing (the design is 440 wide: the board is 400 square at x 20, y 16) */
  const f2 = v => +(+v).toFixed(2);
  const RR = (x, y, w, h, r) => `M${f2(x + r)} ${f2(y)}H${f2(x + w - r)}A${r} ${r} 0 0 1 ${f2(x + w)} ${f2(y + r)}V${f2(y + h - r)}A${r} ${r} 0 0 1 ${f2(x + w - r)} ${f2(y + h)}H${f2(x + r)}A${r} ${r} 0 0 1 ${f2(x)} ${f2(y + h - r)}V${f2(y + r)}A${r} ${r} 0 0 1 ${f2(x + r)} ${f2(y)}Z`;
  const TX = (x, y, t, { c = C.ink, sz = 22, w = 800, a = 'middle', halo = false } = {}) => `<text class="gbx-t" x="${f2(x)}" y="${f2(y)}" text-anchor="${a}" dominant-baseline="central" font-size="${f2(sz)}" font-weight="${w}" fill="${c}"${halo ? ` stroke="${halo === true ? C.brd : halo}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"` : ''}>${esc(t)}</text>`;
  const wOf = (t, sz) => [...String(t)].reduce((a, ch) => a + (/[ .,:]/.test(ch) ? 0.3 : /[0-9]/.test(ch) ? 0.62 : /[A-Z−+=?]/.test(ch) ? 0.7 : /[mw]/.test(ch) ? 0.88 : /[il]/.test(ch) ? 0.3 : 0.56), 0) * sz;
  const pD = (P, closed) => 'M' + P.map(q => f2(q[0]) + ' ' + f2(q[1])).join('L') + (closed ? 'Z' : '');
  const grp = (id, inner, o = {}) => inner ? `<g data-id="${id}"${o.pop ? ' data-gb-pop="1"' : ''}${o.seq != null ? ` data-seq="${o.seq}"` : ''} pointer-events="none">${inner}</g>` : '';
  // the board's pegs: n a side, sp apart; x0 the board's left edge offset (the copy board)
  function geo(n, x0) {
    const k = n <= 5 ? 1.08 : 1, sp = 400 / (n - 1 + 2 * k), m = sp * k, ox = (x0 || 0) + 20 + m, oy = 16 + m;
    return { n, sp, x0: x0 || 0, X: i => ox + i * sp, Y: j => oy + j * sp, P: q => [ox + q[0] * sp, oy + q[1] * sp], pr: Math.max(4.5, sp * 0.185), cr: Math.max(6, sp * 0.23), lw: Math.max(5, sp * 0.155) };
  }
  // a step's board in a wide, short room: only the rows (and columns) its shapes need, so the pegs and the shape stay big
  function geoR(D, side) {
    if (!side || !D.crop) return Object.assign(geo(D.n, 0), { rows: D.n, cols: D.n, bw: 400 });
    const [cols, rows] = D.crop, k = Math.max(cols, rows) <= 5 ? 1.08 : 1, sp = Math.min(400 / (rows - 1 + 2 * k), 640 / (cols - 1 + 2 * k)), m = sp * k, bw = sp * (cols - 1 + 2 * k), dy = (400 - sp * (rows - 1 + 2 * k)) / 2, ox = 20 + m, oy = 16 + m + dy;
    return { n: D.n, sp, x0: 0, X: i => ox + i * sp, Y: j => oy + j * sp, P: q => [ox + q[0] * sp, oy + q[1] * sp], pr: Math.max(4.5, sp * 0.185), cr: Math.max(6, sp * 0.23), lw: Math.max(5, sp * 0.155), rows, cols, bw, bh: 400 - 2 * dy, dy };
  }
  // the pegs a plan needs: the same for all its steps, so the board does not jump
  function cropOf(Ds) {
    const n = Ds[0].n, a = Ds.flatMap(D => D.bands.flatMap(b => b.pts).concat((D.dash || []).flatMap(d => d.v), (D.polys || []).flatMap(d => d.v), (D.cells || []).map(c => [c[0] + 1, c[1] + 1]), D.pegs || [], D.start ? [D.start] : [])); if (!a.length) return null;
    if (Ds.some(D => D.arrow || D.arrow2) || a.some(q => q[0] < -0.01 || q[1] < -0.01)) return null; const f = i => clamp(Math.ceil(Math.max(...a.map(q => q[i])) - 1e-6) + 1, 4, n); return [f(0), f(1)];
  }
  const boardG = (x0, o = '') => `<rect x="${x0 + 20}" y="16" width="400" height="400" rx="24" fill="${C.brd}" stroke="${C.ol}" stroke-width="6"${o}/>`;
  const pegG = (x, y, r, o = '') => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${f2(r)}" fill="${C.peg}"${o}/>`;
  const bandG = (P, c, o = {}) => {
    const w = o.w || 10, closed = o.closed !== false && P.length > 2;
    if (P.length === 2) return `<line x1="${f2(P[0][0])}" y1="${f2(P[0][1])}" x2="${f2(P[1][0])}" y2="${f2(P[1][1])}" stroke="${c}" stroke-width="${f2(w)}" stroke-linecap="round"${o.a || ''}/>`;
    return `<path d="${pD(P, closed)}" fill="none" stroke="${c}" stroke-width="${f2(w)}" stroke-linejoin="round" stroke-linecap="round"${o.a || ''}/>`;
  };
  const tintG = (P, c) => { const t = tintOf(c); return P.length > 2 ? `<path d="${pD(P, true)}" fill="${t || c}"${t ? '' : ' fill-opacity=".18"'} pointer-events="none"/>` : ''; };
  // a side's outward unit normal (away from the middle of the shape); a line: up when it goes across, left when it goes up
  function outN(P, i) {
    const a = P[i], b = P[(i + 1) % P.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
    let nx = (b[1] - a[1]) / L, ny = -(b[0] - a[0]) / L;
    if (P.length === 2) { if (Math.abs(ny) > Math.abs(nx) ? ny > 0 : nx > 0) { nx = -nx; ny = -ny; } return [nx, ny]; }
    const cx = P.reduce((s, q) => s + q[0], 0) / P.length, cy = P.reduce((s, q) => s + q[1], 0) / P.length, mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
    if ((mx + nx * 10 - cx) ** 2 + (my + ny * 10 - cy) ** 2 < (mx - cx) ** 2 + (my - cy) ** 2) { nx = -nx; ny = -ny; }
    return [nx, ny];
  }
  // two short sides meet in a notch: the second one's number goes inside the shape, so the two numbers are not on top of each other
  function sideN(P, i, sp) {
    const n = P.length, N = outN(P, i), a = P[i], b = P[(i + 1) % n], z = P[(i + n - 1) % n]; if (n < 5 || len(a, b) > sp * 1.3 || len(z, a) > sp * 1.3) return N;
    const mz = outN(P, (i + n - 1) % n), at = [(z[0] + a[0]) / 2 + mz[0] * sp * 0.6, (z[1] + a[1]) / 2 + mz[1] * sp * 0.6], me = [(a[0] + b[0]) / 2 + N[0] * sp * 0.6, (a[1] + b[1]) / 2 + N[1] * sp * 0.6];
    return len(at, me) < sp * 0.7 ? [-N[0], -N[1]] : N;
  }
  // a corner's outward unit direction (between its 2 sides, away from the inside)
  function outC(P, i) {
    const n = P.length, q = P[i], a = P[(i + n - 1) % n], b = P[(i + 1) % n];
    const u = [a[0] - q[0], a[1] - q[1]], w = [b[0] - q[0], b[1] - q[1]], lu = Math.hypot(...u) || 1, lw = Math.hypot(...w) || 1;
    let d = [-(u[0] / lu + w[0] / lw), -(u[1] / lu + w[1] / lw)]; const ld = Math.hypot(...d);
    if (ld < 1e-6) d = [-u[1] / lu, u[0] / lu]; else d = [d[0] / ld, d[1] / ld];
    const cx = P.reduce((s, z) => s + z[0], 0) / n, cy = P.reduce((s, z) => s + z[1], 0) / n;
    if ((q[0] + d[0] * 10 - cx) ** 2 + (q[1] + d[1] * 10 - cy) ** 2 < (q[0] - cx) ** 2 + (q[1] - cy) ** 2) d = [-d[0], -d[1]];
    return d;
  }
  // jump arcs along a side, one a space, numbered (each its own group: they pop in one after another)
  function hopsG(id, a, b, n, c, nrm, sp, seq0) {
    let o = ''; const dx = (b[0] - a[0]) / n, dy = (b[1] - a[1]) / n, ins = sp * 0.28, bulge = sp * 0.6, lab = sp * 0.8, sz = clamp(sp * 0.43, 16, 30);
    for (let i = 0; i < n; i++) {
      const p = [a[0] + dx * i, a[1] + dy * i], q = [a[0] + dx * (i + 1), a[1] + dy * (i + 1)], mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2;
      const arc = `<path d="M${f2(p[0] + nrm[0] * ins + dx * 0.14)} ${f2(p[1] + nrm[1] * ins + dy * 0.14)}Q${f2(mx + nrm[0] * bulge)} ${f2(my + nrm[1] * bulge)} ${f2(q[0] + nrm[0] * ins - dx * 0.14)} ${f2(q[1] + nrm[1] * ins - dy * 0.14)}" fill="none" stroke="${c}" stroke-width="${f2(clamp(sp * 0.077, 3.5, 5))}" stroke-linecap="round"/>`;
      o += grp(`${id}-${i}`, arc + TX(mx + nrm[0] * lab, my + nrm[1] * lab, String(i + 1), { sz, c, halo: true }), { seq: (seq0 || 0) + i });
    }
    return o;
  }
  const chipG = (x, y, t, fill, edge, { sz = 24, h = 38, w = null, c = C.ink } = {}) => { const ww = w || Math.max(h + 4, wOf(t, sz) + 24); return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, h / 2)}" fill="${fill}" stroke="${edge}" stroke-width="3"/>` + TX(x, y + 1, t, { sz, c }); };
  const numDot = (x, y, t, fill, r) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${f2(r)}" fill="${fill}" stroke="#fff" stroke-width="4"/>` + TX(x, y + 1, t, { sz: r * 1.15, c: '#fff' });
  // the square mark in a right-angled corner
  function raG(P, i, c, r) {
    const n = P.length, q = P[i], a = P[(i + n - 1) % n], b = P[(i + 1) % n], la = len(q, a), lb = len(q, b);
    const u = [(a[0] - q[0]) / la, (a[1] - q[1]) / la], w = [(b[0] - q[0]) / lb, (b[1] - q[1]) / lb];
    return `<path d="M${f2(q[0] + u[0] * r)} ${f2(q[1] + u[1] * r)}L${f2(q[0] + (u[0] + w[0]) * r)} ${f2(q[1] + (u[1] + w[1]) * r)}L${f2(q[0] + w[0] * r)} ${f2(q[1] + w[1] * r)}" fill="${C.g}" fill-opacity=".85" stroke="${c}" stroke-width="4" stroke-linejoin="round"/>`;
  }
  // tick marks (equal sides) and chevrons (parallel sides) across the middle of a side
  function tickG(a, b, k, c, sp) {
    const L = len(a, b) || 1, ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, h = sp * 0.2, gap = 9; let o = '';
    for (let j = 0; j < k; j++) { const off = (j - (k - 1) / 2) * gap, mx = (a[0] + b[0]) / 2 + ux * off, my = (a[1] + b[1]) / 2 + uy * off; o += `<line x1="${f2(mx - uy * h)}" y1="${f2(my + ux * h)}" x2="${f2(mx + uy * h)}" y2="${f2(my - ux * h)}" stroke="${c}" stroke-width="5" stroke-linecap="round"/>`; }
    return o;
  }
  function chevG(a, b, k, c, sp) {
    const L = len(a, b) || 1, ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, h = sp * 0.17, gap = 11; let o = '';
    for (let j = 0; j < k; j++) { const off = (j - (k - 1) / 2) * gap, mx = (a[0] + b[0]) / 2 + ux * off, my = (a[1] + b[1]) / 2 + uy * off;
      o += `<path d="M${f2(mx - ux * h - uy * h)} ${f2(my - uy * h + ux * h)}L${f2(mx)} ${f2(my)}L${f2(mx - ux * h + uy * h)} ${f2(my - uy * h - ux * h)}" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`; }
    return o;
  }
  // an arrow (a light halo under it)
  function arrowG(x1, y1, x2, y2, { c = C.bl, w = 6, head = 20, halo = true } = {}) {
    const L = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / L, uy = (y2 - y1) / L, bx = x2 - ux * head, by = y2 - uy * head, hw = head * 0.62, ex = x2 - ux * head * 0.6, ey = y2 - uy * head * 0.6;
    const d = `M${f2(x1)} ${f2(y1)}L${f2(ex)} ${f2(ey)}`, h = `M${f2(x2)} ${f2(y2)}L${f2(bx - uy * hw)} ${f2(by + ux * hw)}L${f2(bx + uy * hw)} ${f2(by - ux * hw)}Z`;
    return (halo ? `<path d="${d}" stroke="${C.brd}" stroke-width="${w + 7}" stroke-linecap="round" fill="none"/><path d="${h}" fill="${C.brd}" stroke="${C.brd}" stroke-width="8" stroke-linejoin="round"/>` : '') +
      `<path d="${d}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" fill="none"/><path d="${h}" fill="${c}" stroke="${c}" stroke-width="3" stroke-linejoin="round"/>`;
  }
  const readoutG = (x, y, t, { c = C.bl, sz = 28, h = 54 } = {}) => { const w = Math.max(110, wOf(t, sz) + 40); return `<path d="${RR(x - w / 2, y - h / 2, w, h, 14)}" fill="#fff" stroke="${c}" stroke-width="4"/>` + TX(x, y + 1, t, { c, sz }); };
  // the hand (Try it), as in the mockups
  let _u = 0;
  function handG(x, y, s, rot, o = {}) {
    const skin = o.skin || '#FFDDBF', skinD = o.skinD || '#F2C29C', line = o.line || C.ol, cuff = o.cuff || '#F6B26B', shine = o.shine || '#fff';
    const K = (w = 5) => `stroke="${line}" stroke-width="${f2(w / s)}" stroke-linejoin="round" stroke-linecap="round"`;
    const hd = 'M-11 11A11 11 0 0 1 11 11V48C11 38 29 36 30 47C30 40 45 40 46 51C46 46 57 48 57 58V88Q55 106 38 108H6Q-9 106 -11 94V88Q-30 86 -36 68Q-40 54 -29 54Q-20 55 -11 66Z', id = 'gbk' + (++_u);
    let g = `<path d="${RR(-10, 104, 60, 18, 5)}" fill="${cuff}" ${K(4)}/>`;
    g += `<clipPath id="${id}"><path d="${hd}"/></clipPath><path d="${hd}" fill="${skin}"/><g clip-path="url(#${id})"><path d="M30 60Q44 58 60 62V112H30Z" fill="${skinD}"/></g><path d="${hd}" fill="none" ${K()}/>`;
    g += `<path d="M11 48V66M30 47V62M46 51V63M-11 66Q-4 74 2 86" fill="none" ${K(3)}/><path d="M-5 16Q-4 9 2 8" fill="none" stroke="${shine}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`;
    return `<g transform="translate(${f2(x)} ${f2(y)})${rot ? ` rotate(${rot})` : ''} scale(${s})" pointer-events="none">${g}</g>`;
  }
  const colk = k => k === 'o' ? C.ot : k === 'g' ? C.ge : k === 'a' ? C.bl : k === 'm' ? C.mut : C.ink;
  // the sum line under the board: [[text, colour key], ...], as big as fits
  function sumG(y, parts, sz0, cx = DW / 2) {
    let sz = sz0 || 30; const W = () => parts.reduce((s, [t]) => s + wOf(t, sz), 0); while (W() > 410 && sz > 15) sz -= 1;
    let x = cx - W() / 2, o = '';
    parts.forEach(([t, k]) => { const w = wOf(t, sz); o += TX(x + w / 2, y, t, { sz, c: colk(k) }); x += w; });
    return o;
  }

  /* ---------------- Show me: the picture of a step (D, plain data) */
  // the size of a step's picture: the sum (or the read-out) under the board, or beside it in a wide, short room (side)
  const dimsOf = (D, side) => { const lo = !!(D.sum || D.ro); const w = Math.round(geoR(D, side).bw) + 40; return { W: lo && side ? w + 440 : w, H: lo && !side ? SH : 432, w }; };
  const FILLK = { o: [C.o, C.oe, C.ink], g: [C.g, C.ge, C.ink], y: ['#FFE784', '#C99700', C.ink], n: ['#fff', C.ink, C.ink], q: ['#fff', C.oe, C.ot], a: ['#fff', C.bl, C.bl], w: ['#fff', C.mut, C.ink], m: ['#fff', C.mut, C.ink] };
  // squares inside the band (rows orange and green), half squares, the parts of a split
  function moreUnder(D, g) {
    let o = ''; const R = {}; (D.cells || []).forEach(c => { (R[c[3]] = R[c[3]] || []).push(c); });
    Object.keys(R).forEach((k, i) => { o += grp('cl' + k + R[k][0][2], R[k].map(([x, y, h]) => `<rect x="${f2(g.X(x))}" y="${f2(g.Y(y))}" width="${f2(g.sp)}" height="${f2(g.sp)}" fill="${FILLK[h][0]}" stroke="${FILLK[h][1]}" stroke-width="2"/>`).join(''), { pop: true, seq: Math.min(i, 8) }); });
    (D.polys || []).forEach(p => { o += grp(p.id, `<path d="${pD(p.v.map(g.P), true)}" fill="${FILLK[p.k][0]}" fill-opacity="${p.id === 'fold' ? 0.75 : 1}" stroke="${FILLK[p.k][1]}" stroke-width="3" stroke-linejoin="round"/>`, { pop: true, seq: p.seq || 0 }); });
    return o;
  }
  function moreOver(D, g) {
    let o = ''; (D.walk || []).forEach(w => { const a = g.P(w.a), b = g.P(w.b); o += grp(w.id + w.k, `<line x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(b[0])}" y2="${f2(b[1])}" stroke="${FILLK[w.k][1]}" stroke-width="${f2(g.lw + 3)}" stroke-linecap="round"/>`, { pop: true, seq: w.seq || 0 }); });
    (D.dash || []).forEach(d => { o += grp(d.id, `<path d="${pD(d.v.map(g.P), !d.open)}" fill="none" stroke="${FILLK[d.k][1]}" stroke-width="${d.bold ? 7 : 5}" stroke-dasharray="13 10" stroke-linecap="round"/>`, { pop: true }); });
    if (D.sq) { const [a, b] = D.sq.map(l => l.map(g.P)), c = PC.segX(a[0], a[1], b[0], b[1]) ? null : null; void c; const x = meet(D.sq[0], D.sq[1]); if (x) { const X = g.P(x), u = [a, b].map(l => { const f = Math.hypot(l[1][0] - X[0], l[1][1] - X[1]) > Math.hypot(l[0][0] - X[0], l[0][1] - X[1]) ? l[1] : l[0], L = Math.hypot(f[0] - X[0], f[1] - X[1]) || 1; return [(f[0] - X[0]) / L, (f[1] - X[1]) / L]; }), r = g.sp * 0.34; o += grp('sqc', `<path d="M${f2(X[0] + u[0][0] * r)} ${f2(X[1] + u[0][1] * r)}L${f2(X[0] + (u[0][0] + u[1][0]) * r)} ${f2(X[1] + (u[0][1] + u[1][1]) * r)}L${f2(X[0] + u[1][0] * r)} ${f2(X[1] + u[1][1] * r)}" fill="${C.g}" stroke="${C.ge}" stroke-width="5" stroke-linejoin="round"/>`, { pop: true }); } }
    (D.tags || []).forEach(t => {
      const q = g.P([t.x, t.y]), k = FILLK[t.k] || FILLK.n; if (t.k === 'num') { o += grp(t.id, TX(q[0], q[1], t.t, { sz: clamp(g.sp * 0.42, 15, 30) }), { pop: true, seq: t.seq || 0 }); return; }
      if (t.dot) { o += grp(t.id, numDot(q[0], q[1], t.t, t.k === 'g' ? C.ge : C.ot, clamp(g.sp * 0.32, 14, 24)), { pop: true, seq: t.seq || 0 }); return; }
      const sz = clamp(Math.min(g.sp * 0.44, t.w ? t.w * g.sp / (wOf(t.t, 1) + 0.7) : 99), 17, 30), h = sz * 1.5, w = Math.max(h, wOf(t.t, sz) + 18), x = clamp(q[0], 22 + w / 2, 20 + g.bw - 2 - w / 2);
      o += grp(t.id, chipG(x, q[1], String(t.t), k[0], k[1], { sz, h, w, c: k[2] }), { pop: true, seq: t.seq || 0 });
    });
    return o;
  }
  const meet = (a, b) => { const d = [a[1][0] - a[0][0], a[1][1] - a[0][1]], e = [b[1][0] - b[0][0], b[1][1] - b[0][1]], z = d[0] * e[1] - d[1] * e[0]; if (!z) return null; const t = ((b[0][0] - a[0][0]) * e[1] - (b[0][1] - a[0][1]) * e[0]) / z; return [a[0][0] + d[0] * t, a[0][1] + d[1] * t]; };
  function showSVG(D, side) {
    const dm = dimsOf(D, side), wide = dm.W > dm.w, sx = wide ? dm.w + 220 : dm.w / 2, sy = wide ? 216 : 458;
    const g = geoR(D, side), sp = g.sp, b0 = D.bands[0], P = b0 ? b0.pts.map(g.P) : [], open = b0 && b0.open;
    let o = g.bh ? `<rect x="20" y="${f2(16 + g.dy)}" width="${f2(g.bw)}" height="${f2(g.bh)}" rx="24" fill="${C.brd}" stroke="${C.ol}" stroke-width="6"/>` : boardG(0);
    D.bands.forEach((b, k) => { if (!b.open && !b.plain) o += grp('tint' + k, tintG(b.pts.map(g.P), b.c)); });
    o += moreUnder(D, g);
    const big = new Set(); D.bands.forEach(b => b.pts.forEach(q => big.add(q.join(','))));
    if (D.start) big.add(D.start.join(',')); (D.pegs || []).forEach(q => big.add(q.join(',')));
    for (let i = 0; i < g.cols; i++) for (let j = 0; j < g.rows; j++) if (!big.has(i + ',' + j)) o += pegG(g.X(i), g.Y(j), g.pr);
    D.bands.forEach((b, k) => { o += grp('band' + k + (b.open ? 'o' + b.pts.length : ''), bandG(b.pts.map(g.P), b.c, { w: g.lw, closed: !b.open })); });
    [...big].forEach(t => { const q = t.split(',').map(Number); o += pegG(g.X(q[0]), g.Y(q[1]), g.cr); });
    if (D.start) { const s = g.P(D.start); o += grp('start', `<circle cx="${f2(s[0])}" cy="${f2(s[1])}" r="${f2(sp * 0.48)}" fill="none" stroke="${C.bl}" stroke-width="4" stroke-dasharray="7 7"/>`, { pop: true }); }
    // marks on band 0
    if (b0 && P.length >= 2) {
      const ns = open ? P.length - 1 : P.length === 2 ? 1 : P.length;
      (D.ra || []).forEach((i, k) => { o += grp('ra' + i, raG(P, i, C.ge, sp * 0.3), { pop: true, seq: k }); });
      (D.ticks || []).forEach(t => { o += grp('tk' + t.s, tickG(P[t.s], P[(t.s + 1) % P.length], t.k, colk(t.c), sp), { pop: true, seq: t.seq || 0 }); });
      (D.par || []).forEach(t => { o += grp('pa' + t.s, chevG(P[t.s], P[(t.s + 1) % P.length], t.k, colk(t.c), sp), { pop: true, seq: t.seq || 0 }); });
      (D.hops || []).forEach(h => { const a = b0.pts[h.s], b = b0.pts[(h.s + 1) % b0.pts.length], L = Math.round(len(a, b)); o += hopsG('h' + h.s, P[h.s], P[(h.s + 1) % P.length], L, colk(h.c), sideN(P, h.s, sp), sp, h.seq || 0); });
      (D.lens || []).forEach(l => { const a = P[l.s], b = P[(l.s + 1) % P.length], nr = sideN(P, l.s, sp), d = sp * 0.62 + 4, mx = (a[0] + b[0]) / 2 + nr[0] * d, my = (a[1] + b[1]) / 2 + nr[1] * d, sz = clamp(sp * 0.48, 20, 31);
        o += grp('l' + l.s, chipG(mx, my, String(l.t), l.c === 'g' ? C.g : C.o, l.c === 'g' ? C.ge : C.oe, { sz, h: sz * 1.55 }), { pop: true, seq: l.seq || 0 }); });
      (D.snum || []).forEach((s, k) => { if (s >= ns) return; const a = P[s], b = P[(s + 1) % P.length]; o += grp('sn' + s, numDot((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, String(k + 1), C.ot, clamp(sp * 0.36, 14, 24)), { pop: true, seq: k }); });
      (D.cnum || []).forEach((i, k) => { const q = P[i], d = outC(P, i), r = clamp(sp * 0.37, 12, 24), oc = D.cc === 'o';
        o += grp('cr' + i, `<circle cx="${f2(q[0])}" cy="${f2(q[1])}" r="${f2(r)}" fill="none" stroke="${oc ? C.oe : C.ge}" stroke-width="${f2(clamp(sp * 0.09, 4, 6))}"/>` +
          numDot(q[0] + d[0] * sp * 0.72, q[1] + d[1] * sp * 0.72, String(k + 1), oc ? C.ot : C.ge, clamp(sp * 0.33, 13, 22)), { pop: true, seq: k }); });
      if (D.arrow) { const a = P[0], b = P[1], hz = Math.abs(b[0] - a[0]) >= Math.abs(b[1] - a[1]), off = sp * 0.95;
        const x1 = Math.min(a[0], b[0]) + 22, x2 = Math.max(a[0], b[0]) - 22, y1 = Math.min(a[1], b[1]) + 22, y2 = Math.max(a[1], b[1]) - 22, ax = a[0] + (a[0] > 220 ? off : -off);
        o += grp('arw', hz ? arrowG(x1, a[1] + off, x2, a[1] + off) + arrowG(x2 - 20, a[1] + off, x1, a[1] + off, { halo: false }) : arrowG(ax, y1, ax, y2) + arrowG(ax, y2 - 20, ax, y1, { halo: false }), { pop: true }); }
    }
    // a second band's arrow (1 horizontal and 1 vertical line)
    if (D.arrow2 && D.bands[1]) { const P2 = D.bands[1].pts.map(g.P), a = P2[0], b = P2[1], off = sp * 0.95, y1 = Math.min(a[1], b[1]) + 22, y2 = Math.max(a[1], b[1]) - 22, ax = a[0] - off;
      o += grp('arw2', arrowG(ax, y1, ax, y2) + arrowG(ax, y2 - 20, ax, y1, { halo: false }), { pop: true }); }
    o += moreOver(D, g);
    if (D.sum) o += grp('sum', sumG(sy, D.sum, (D.sumSz || 30) + (wide ? 14 : 0), sx));
    if (D.ro) o += grp('ro', readoutG(sx, sy, D.ro, wide ? { sz: 42, h: 76 } : {}), { pop: true });
    return `<svg viewBox="0 0 ${dm.W} ${dm.H}" xmlns="${NS}" role="img" aria-label="${esc(D.aria || 'Geoboard')}">${o}</svg>`;
  }
  // the new parts of a step pop in, one after another (the old ones stay)
  const looks = h => h.replace(/\s(?:x|y|cx|cy|x1|x2|y1|y2|d|transform|width|height|r|font-size|stroke-width)="[^"]*"/g, '');
  function animate(ctx, prevD) {
    const svg = ctx.svg && ctx.svg(); if (!svg || RMQ() || !Element.prototype.animate) return null;
    const old = {}; if (prevD) { const d = document.createElement('div'); d.innerHTML = showSVG(prevD); d.querySelectorAll('[data-id]').forEach(e => { old[e.dataset.id] = looks(e.outerHTML); }); }
    let ms = 0; const an = [], go = (el, kf, o) => { ms = Math.max(ms, (o.delay || 0) + (o.duration || 380)); try { an.push(el.animate(kf, Object.assign({ duration: 380, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id, w = old[id]; if (w && w === looks(el.outerHTML)) return;
      const seq = el.dataset.seq != null ? +el.dataset.seq : 0, delay = 80 + seq * 260 + (id === 'sum' || id === 'ro' ? 240 : 0);
      if (el.hasAttribute('data-gb-pop')) go(el, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1.08)', offset: 0.65 }, { opacity: 1, transform: 'scale(1)' }], { delay });
      else go(el, [{ opacity: w ? 0.25 : 0 }, { opacity: 1 }], { delay, duration: 420 });
    });
    const done = Promise.all(an.map(x => x.finished.catch(() => {})));
    return { ms, done, stop: () => { an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }); } };
  }

  /* ---------------- reading the problem */
  const norm = t => String(t || '').replace(/[’‘`]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim();
  function answerText(P) {
    if (P && typeof P.answer === 'string') return norm(P.answer).replace(/^Answer:\s*/i, '');
    try {
      const el = TK.probEl && TK.probEl(); if (!el || !P || norm(TK.textOf(el)) !== norm(P.text)) return '';
      const sec = el.closest && el.closest('section'), one = sec && sec.querySelectorAll('.wcell, .acell, .ccell, .ecell, .ylist > li').length <= 1;
      const a = el.querySelector('.answer, .aval, .a') || (one ? sec.querySelector('.answer') : null);
      return a ? norm(a.textContent).replace(/^Answer:\s*/i, '') : '';
    } catch (e) { return ''; }
  }
  // the problem's words without the slide's furniture ("I Do", "Make it › See it ...", stars, list numbers)
  const cleanT = t => norm(t).replace(/^(?:(?:I|We|You) Do|Extra Practice|Warm-up \d*|Exit Ticket|Exit)\s*/i, '').replace(/M?Make it ›\s*S?See it ›\s*W?Write it ›\s*K?Know it/g, ' ')
    .replace(/★/g, ' ').replace(/(^|[\s.?!])\d\.\s+(?=[A-Z])/g, '$1 ').replace(/\s+/g, ' ').trim();
  const numsOf = t => (String(t).match(/\d+(?:\.\d+)?/g) || []).map(Number);
  const SHW = ['triangle', 'square', 'rectangle', 'rhombus', 'parallelogram', 'trapezoid', 'trapezium', 'kite', 'quadrilateral', 'pentagon', 'hexagon', 'heptagon', 'octagon', 'circle', 'oval', 'isosceles', 'scalene', 'equilateral'];
  const SHRE = new RegExp(`\\b(${SHW.join('|')})(?:es|s)?\\b|\\bright[- ]angled\\b|\\bright triangle\\b`, 'gi');
  const wordsOf = t => [...String(t).matchAll(SHRE)].map(m => { const w = m[0].toLowerCase(); return /right/.test(w) ? 'right' : (m[1] || w).toLowerCase().replace('trapezium', 'trapezoid'); });
  const UNITW = { cm: 'cm', mm: 'mm', m: 'm', km: 'km', ft: 'ft', yd: 'yd', feet: 'feet', in: 'in', inches: 'inches', unit: 'units', units: 'units' };
  function unitOf(text, at) {
    const re = /(?:^|[^\w.])\d+(?:\.\d+)?\s*(cm|mm|km|m|ft|yd|feet|inches|units?)(?![a-z])/i;      // also run together: '8 m3 m'
    const m = String(at || '').match(re) || String(text || '').match(re);
    return m ? UNITW[m[1].toLowerCase()] : null;
  }
  // not a plan: claims, sorting, pick-a-picture, open questions
  const EXC = /\bsays?\b|true or false|\btrue\b.*\bfalse\b|\bagree\b|\bexplain\b|\bcan it be\b|\bis (?:it|this|that) an?\b|\bwhich\b|\bsort\b|\bcircle (?:all|the (?!name\b|best\b))|\bdifferent\b|\bclosed\b|\bopen\b|\bhid(?:es|den|e)\b|\bsame\b|\bnot\b|\bwrong\b|\bright\?|\bmistake\b|\bequal parts\b|\bsymmetr/i;
  const okNums = (t, allowed) => numsOf(t).every(x => allowed.some(y => Math.abs(x - y) < 1e-6));
  const has = (list, x) => list.some(y => Math.abs(y - x) < 1e-6);
  // the problem's plan: { kind, ... } or null
  function readProb(S0, P) {
    const raw = norm(P && P.text), t = cleanT(raw), at = answerText(P), ans = ((P && P.ans) || []).map(Number).filter(Number.isFinite);
    if (!t || EXC.test(t)) return null;
    const n = S0.n, bands = (S0.copy ? S0.model : S0.bands) || [];
    // a line on a blank board
    const ln = t.match(/\b(?:draw|make|show)\s+(?:a|an|1|one)\s+(horizontal|vertical)\s+line\b(?:[^.]*?\b(\d+)\s*(?:squares?|spaces?|units?|cm|dots? apart)\s*long)?/i);
    const two = /\b(?:draw|make)\s+(?:1|one)\s+horizontal\s+line\s+and\s+(?:1|one)\s+vertical\s+line\b/i.test(t);
    if (two) {
      if (at && !(/across|horizontal/i.test(at) && /up and down|vertical/i.test(at))) return null;
      if (!okNums(t, [1]) || n < 5) return null;
      return { kind: 'hv', n };
    }
    if (ln) {
      const dir = ln[1].toLowerCase()[0], L = ln[2] ? +ln[2] : null, k = L || Math.min(4, n - 1), N = Math.max(n, k + 1);
      if (N > MAXN || k < 1) return null;
      if (at && !(dir === 'h' ? /across|horizontal|side to side/i : /up and down|vertical|top to bottom/i).test(at)) return null;
      if (!okNums(t, [k, 1])) return null;
      if (ans.length && !ans.every(x => x === k || x === 1)) return null;
      return { kind: 'line', dir, len: k, n: N, given: !!L };
    }
    const perimQ = /\bperimeter\b|\badd (?:all )?the sides\b|all the way around|distance around|\bwalks? (?:all )?(?:the way )?around\b|\bfence around\b|\bhow far\b[^.?]*\baround\b/i.test(t)
    // a word question about perimeter ("Perimeter means: the distance around, or the space inside?") has no number to find
      && !/\bperimeter (?:means|is)\b\s*:|\bwhat does perimeter mean\b|,? or the\b[^.?]*\?/i.test(t);
    if (perimQ) {
      if (/\barea\b/i.test(t)) return null;
      let pts = null, N = n;
      if (bands.length === 1) pts = bands[0].pts;
      else if (!bands.length) {
        // a blank board: the problem's own square or rectangle ("a square with sides of 5 cm", "6 m long and 4 m wide")
        const sq = t.match(/\bsquare\b[^.?]*?\b(?:sides? (?:of |is |are )?|each side (?:is )?)(\d+)/i) || (/\bsquare\b/i.test(t) && t.match(/\beach side is (\d+)/i));
        const rc = t.match(/(\d+)\s*(?:cm|m|mm|km|units?)?\s*long\s*(?:and|,)\s*(\d+)\s*(?:cm|m|mm|km|units?)?\s*wide/i) || t.match(/\brectangle\b[^.?]*?\b(\d+)\s*(?:cm|m|units?)?\s*by\s*(\d+)/i);
        const a = sq ? +sq[1] : rc ? +rc[1] : 0, b = sq ? +sq[1] : rc ? +rc[2] : 0;
        if (a >= 1 && b >= 1 && Math.max(a, b) + 1 <= MAXN && Number.isInteger(a) && Number.isInteger(b)) { pts = [[0, 0], [a, 0], [a, b], [0, b]]; N = Math.max(n, Math.max(a, b) + 1); }
      }
      if (!pts) return null;
      const I = shapeInfo(pts); if (I.n < 3 || I.cross || I.n > 10) return null;
      if (!I.lens.every(whole)) return null;
      const L = I.lens.map(Math.round), per = L.reduce((s, x) => s + x, 0);
      if (ans.length && !has(ans, per)) return null;
      // every number in the words is a side, the perimeter or the 1 of "= 1 cm"
      if (!okNums(t, L.concat([per, 1]))) return null;
      // a slanted side is counted only when the problem gives its length
      const tn = numsOf(t); if (I.p.some((q, i) => !axis(I.p, i) && !has(tn, L[i]))) return null;
      const unit = unitOf(t, at) || 'units';
      return { kind: 'perim', p: I.p, n: N, L, per, unit, rect: I.n === 4 && I.ra === 4, sq: I.best === 'square', info: I };
    }
    if (bands.length !== 1) return null;
    const I = shapeInfo(bands[0].pts); if (I.n < 3 || I.cross) return null;
    const cw = /\bvert(?:ices|ex)\b/i.test(t) ? 'vertices' : 'corners', sticks = /\bsticks?\b/i.test(t) && /\bballs?\b/i.test(t);
    const ask = t.split(/[.?!]/)[0];      // the question (before any answer the slide shows)
    const named = wordsOf(t.replace(/\bright angles?\b/gi, ' ')).filter(w => w !== 'circle' && w !== 'oval');
    const nameOk = w => w === 'right' ? I.names.has('right') : I.names.has(w);
    // how many right angles
    if (/\b(?:how many|count the|number of)\s+right angles?\b/i.test(t)) {
      if (named.length && !named.every(nameOk)) return null;
      if (ans.length && !has(ans, I.ra)) return null;
      if (!okNums(t, [I.ra, I.n])) return null;
      return { kind: 'angles', p: I.p, n, info: I, name: named[0] || null };
    }
    // name the shape
    if (/\bname (?:of )?(?:the|this) (?:shape|triangle|quadrilateral|polygon)\b|\bname the (?:shape|triangle|quadrilateral|polygon)\b|\bbest name\b|\bwrite the name\b|\bwhat (?:shape|kind of shape|type of shape) is\b|\bname it\b/i.test(t) && !/\b2 ways\b|\btwo ways\b|\bcount the (?:sides|vertices|corners)\b/i.test(t)) {
      let nm = null;
      const aw = wordsOf(at), choices = wordsOf(t.slice(ask.length));
      if (aw.length) nm = aw[0];
      else if (/\bbest name\b/i.test(t) && choices.includes(I.best)) nm = I.best;
      else { const c = [...new Set(choices)].filter(nameOk); if (c.length === 1) nm = c[0]; else if (!choices.length && /\bname (?:the|it)\b/i.test(t)) nm = I.best; }
      if (!nm || !nameOk(nm) || !NAMEPLAN[nm]) return null;
      if (/\bbest name\b/i.test(t) && nm !== I.best) return null;
      if (!okNums(t, [I.n, I.ra])) return null;
      return { kind: 'name', p: I.p, n, info: I, name: nm, word: nm === 'right' ? (/right[- ]angled/i.test(at + ' ' + t) ? 'right-angled triangle' : 'right triangle') : nm, cw };
    }
    // how many sides / corners
    const askS = /\bhow many (?:straight )?sides\b|\bcount the (?:straight )?sides\b|\bnumber of sides\b|\bsides and (?:corners|vertices)\b|\bsticks\b/i.test(t);
    const askC = /\bhow many (?:corners|vertices)\b|\bcount the (?:corners|vertices)\b|\bnumber of (?:corners|vertices)\b|\b(?:sides|sticks) and (?:corners|vertices|balls)\b|\bballs\b/i.test(t);
    const drawQ = t.match(/\b(?:draw|make|build|copy|complete)\s+(?:a|an|the)\s+(?:(?:tall|thin|big|small|long|short),?\s+)*(triangle|square|rectangle|pentagon|hexagon|octagon|quadrilateral|rhombus|trapezoid|parallelogram)\b/i);
    if (drawQ && !/\blast side\b|\bdashed\b/i.test(t)) {
      const nm = drawQ[1].toLowerCase();
      if (!nameOk(nm)) return null;
      if (!okNums(t, [I.n, I.ra].concat(I.lens.filter(whole).map(Math.round)))) return null;
      return { kind: 'draw', p: I.p, n, info: I, name: nm, cw };
    }
    if (askS || askC) {
      if (named.length && !named.every(nameOk)) return null;
      if (ans.length && !has(ans, I.n)) return null;
      if (!okNums(t, [I.n, I.ra])) return null;
      return { kind: 'sides', p: I.p, n, info: I, ask: askS && askC ? 'both' : askC ? 'corners' : 'sides', cw, sticks, name: named[0] || (POLY[I.n] && I.n !== 4 ? POLY[I.n] : ['square', 'rectangle'].includes(I.best) ? I.best : null) };
    }
    return null;
  }

  /* ---------------- the plans (Show me): [{ say, D }], the equation strip, Try it */
  const Aa = x => `<span class="dm-a">${esc(x)}</span>`, Oo = x => `<span class="dm-o">${esc(x)}</span>`, Gg = x => `<span class="dm-g">${esc(x)}</span>`;
  const cp = (D, o) => Object.assign(JSON.parse(JSON.stringify(D)), o || {});
  const pl = (k, w) => `${k} ${w}${k === 1 ? '' : 's'}`;
  const cwW = (k, cw) => cw === 'vertices' ? `${k} ${k === 1 ? 'vertex' : 'vertices'}` : pl(k, 'corner');
  const seqW = k => k > 6 ? `1 to ${k}` : Array.from({ length: k }, (_, i) => i + 1).join(', ');
  const Cap = w => w.charAt(0).toUpperCase() + w.slice(1);
  const aOf = w => /^[aeiou]/i.test(w) ? 'an' : 'a';
  const EQA = (x, on) => TK.EQ.a(x, on);
  const rng = k => Array.from({ length: k }, (_, i) => i);
  // what makes each name, for Show me: the marks of step 2, its words, the Why and the Class echo
  const cornersNP = (k, nm, why) => () => ({ D: { cnum: rng(k) }, say: `Count the corners: ${seqW(k)}. ${Gg(pl(k, 'corner'))}.`, sum: `${k} sides, ${k} corners`, why, echo: `${k} sides. ${k} corners. ${Cap(aOf(nm))} ${nm}.` });
  const NAMEPLAN = {
    triangle: cornersNP(3, 'triangle', '3 straight sides and 3 corners.'),
    quadrilateral: cornersNP(4, 'quadrilateral', 'Quad means 4. 4 sides, 4 corners.'),
    pentagon: cornersNP(5, 'pentagon', 'Penta means 5. 5 straight sides.'),
    hexagon: cornersNP(6, 'hexagon', 'Hexa means 6. 6 straight sides.'),
    heptagon: cornersNP(7, 'heptagon', 'Hepta means 7. 7 straight sides.'),
    octagon: cornersNP(8, 'octagon', 'Octo means 8. 8 straight sides.'),
    square: I => { const L = Math.round(I.lens[0]), w = whole(I.lens[0]);
      return { D: w ? { ra: rng(4), lens: rng(4).map(s => ({ s, t: L, c: 'g' })) } : { ra: rng(4), ticks: rng(4).map(s => ({ s, k: 1, c: 'g' })) },
        say: `${Gg('4 right angles')}. ${w ? `All 4 sides are ${L}.` : 'All 4 sides match.'}`, sum: '4 equal sides, 4 right angles', why: 'A square has 4 equal sides and 4 right angles.', echo: '4 equal sides. 4 square corners.' }; },
    rectangle: I => { const w = I.lens.every(whole), L = I.lens.map(Math.round);
      return { D: w ? { ra: rng(4), lens: rng(4).map(s => ({ s, t: L[s], c: s % 2 ? 'g' : 'o' })) } : { ra: rng(4), ticks: rng(4).map(s => ({ s, k: s % 2 ? 2 : 1, c: s % 2 ? 'g' : 'o' })) },
        say: `${Gg('4 right angles')}. ${Math.abs(I.L2[0] - I.L2[1]) < 1e-9 ? 'Opposite sides match.' : w ? `2 sides are ${L[0]}. 2 sides are ${L[1]}.` : '2 long sides, 2 short sides.'}`, sum: '4 right angles', why: '4 right angles. Opposite sides match.', echo: '4 square corners. A rectangle.' }; },
    rhombus: I => ({ D: { ticks: rng(4).map(s => ({ s, k: 1, c: 'g' })) }, say: `${Gg('All 4 sides')} match. ${I.ra ? '' : 'No right angles.'}`.trim(), sum: '4 equal sides', why: '4 equal sides. The corners are not square.', echo: '4 equal sides. A rhombus.' }),
    parallelogram: () => ({ D: { par: [{ s: 0, k: 1, c: 'o' }, { s: 2, k: 1, c: 'o' }, { s: 1, k: 2, c: 'g', seq: 1 }, { s: 3, k: 2, c: 'g', seq: 1 }] }, say: `${Oo('2 sides')} are parallel. ${Gg('2 more')} are parallel.`, sum: '2 pairs of parallel sides', why: 'Opposite sides are parallel.', echo: 'Opposite sides parallel. A parallelogram.' }),
    trapezoid: I => { const s = par(I.p, 0, 2) ? 0 : 1; return { D: { par: [{ s, k: 1, c: 'o' }, { s: s + 2, k: 1, c: 'o' }] }, say: `${Oo('1 pair')} of sides is parallel.`, sum: '1 pair of parallel sides', why: 'Only 1 pair of sides is parallel.', echo: '1 pair parallel. A trapezoid.' }; },
    isosceles: I => { const L2 = I.L2, pr = L2[0] === L2[1] ? [0, 1] : L2[1] === L2[2] ? [1, 2] : [2, 0]; return { D: { ticks: pr.map(s => ({ s, k: 1, c: 'g' })) }, say: `${Gg('2 sides')} are the same length.`, sum: '2 equal sides', why: '2 sides are the same length.', echo: '2 equal sides. Isosceles.' }; },
    right: I => ({ D: { ra: rng(3).filter(i => rightAt(I.p, i)) }, say: `${Gg('1 right angle')}: a square corner.`, sum: '1 right angle', why: 'It has 1 square corner.', echo: 'One square corner. A right triangle.' }),
  };
  function planOf(S0, P) {
    // the shape drawn in the problem comes before the set-up's band, when it fits on the board
    const DR = /\bperimeter\b|\barea\b|all the way around|distance around/i.test(String(P && P.text)) ? drawn() : [];
    if (DR.length === 1 && !S0.copy) { const v = DR[0].v; S0 = Object.assign({}, S0, { n: Math.max(5, S0.n > 8 ? 0 : S0.n, ...v.map(q => Math.max(q[0], q[1]) + 1)), bands: [Object.assign({ c: BAND.red[0] }, (S0.bands || [])[0], { pts: v.map(q => q.slice()) })] }); }
    const R = readProb(S0, P), q = R ? build(R) : null; if (q && !(DR.length === 1 && DR[0].A === 0)) { const V = window.AwsajArr ? window.AwsajArr.vals(P) : []; if (R.kind !== 'perim' || !V.length || V.some(x => Math.abs(x - R.per) < 1e-6)) return q; }
    return R && R.kind !== 'perim' ? null : more(S0, P);
  }
  function build(R) {
    const out = { kind: R.kind, R, steps: [], eq: () => '', tr: null, n: R.n };
    const D0band = c => ({ n: R.n, bands: [{ pts: R.p, c }], aria: `A band with ${R.p.length} sides on a geoboard` });
    if (R.kind === 'perim') {
      const L = R.L, k = L.length, u = R.unit, u1 = ({ units: 'unit', feet: 'foot', inches: 'inch' }[u] || u), colS = i => i % 2 ? 'g' : 'o', CL = i => (i % 2 ? Gg : Oo)(String(L[i]));
      const D0 = D0band(BAND.red[0]);
      const sumOf = upto => { const a = []; L.forEach((x, i) => { if (i) a.push([' + ', i < upto ? '' : 'm']); a.push(i < upto ? [String(x), colS(i)] : ['?', 'm']); }); return a; };
      const ex = L.join(' + ');
      let D = cp(D0, { hops: [], lens: [], sum: sumOf(0) });
      if (R.rect) {
        D = cp(D, { hops: [{ s: 0, c: 'o' }], sum: sumOf(1) }); out.steps.push({ say: `Count the top: ${seqW(L[0])}. Top: ${CL(0)}.`, D });
        D = cp(D, { hops: D.hops.concat([{ s: 1, c: 'g' }]), sum: sumOf(2) }); out.steps.push({ say: `Top: ${CL(0)}. Now the side: ${seqW(L[1])}. ${CL(1)}.`, D });
        D = cp(D, { hops: D.hops.concat([{ s: 2, c: 'o' }, { s: 3, c: 'g', seq: L[2] }]), sum: sumOf(4) }); out.steps.push({ say: `The bottom matches the top: ${CL(2)}. The other side: ${CL(3)}.`, D });
      } else {
        const gs = k <= 4 ? 1 : 2;
        for (let i = 0; i < k; i += gs) {
          const is = rng(Math.min(gs, k - i)).map(j => i + j), hops = D.hops.slice(), lens = D.lens.slice();
          let sq = 0; is.forEach(j => { if (axis(R.p, j)) { hops.push({ s: j, c: colS(j), seq: sq }); sq += L[j]; } else { lens.push({ s: j, t: L[j], c: colS(j), seq: sq }); sq++; } });
          D = cp(D, { hops, lens, sum: sumOf(i + is.length) });
          out.steps.push({ say: is.map(j => axis(R.p, j) ? `Side ${j + 1}: ${seqW(L[j])}. ${CL(j)}.` : `Side ${j + 1} slants: ${CL(j)}.`).join(' '), D });
        }
      }
      // the last step: each side's length, the sum, the perimeter in blue
      D = cp(D0, { lens: L.map((t, s) => ({ s, t, c: colS(s), seq: 0 })), sum: sumOf(k).concat([[' = ', ''], [String(R.per), 'a']]) });
      out.steps.push({ say: `Add all ${k} sides: ${ex}. ${Aa(R.per + ' ' + u)}.` + TK.EQ.end(`Each space is 1 ${u1}. Count each side once.`, `All the way around. ${R.per} ${u}.`), D });
      out.eq = on => `Perimeter: ${EQA(R.per + ' ' + u, on)}`;
      const w = Math.round(R.info.lens[0]), h = Math.round(R.info.lens[1]);
      out.tr = R.rect ? { mode: 'rect', w: Math.max(w, h), h: Math.min(w, h), title: R.sq ? `Make a square: ${w} by ${w}` : `Make a rectangle: ${Math.max(w, h)} by ${Math.min(w, h)}`, yes: `${ex} = ${R.per} ${u}.`, lens: true }
        : { mode: 'copy', pts: R.p, title: 'Stretch the band around the shape', yes: `${ex} = ${R.per} ${u}.`, lens: true };
      out.final = D;
    } else if (R.kind === 'sides') {
      const k = R.info.n, cw = R.cw, D0 = D0band(BAND.purple[0]);
      let D = cp(D0, { snum: rng(k), sum: [[pl(k, 'side'), 'o']] });
      out.steps.push({ say: `Count the sides: ${seqW(k)}. ${Oo(pl(k, 'side'))}.`, D });
      D = cp(D, { cnum: rng(k), sum: [[pl(k, 'side'), 'o'], ['   ', ''], [cwW(k, cw), 'g']] });
      out.steps.push({ say: `Count the ${cw}: ${seqW(k)}. ${Gg(cwW(k, cw))}.`, D });
      const nm = R.name;
      out.steps.push({ say: `${Oo(pl(k, 'side'))} and ${Gg(cwW(k, cw))}.${nm ? ` ${Cap(aOf(nm))} ${Aa(nm)}.` : ''}` +
        TK.EQ.end(R.sticks ? `Each stick is a side. Each ball is a ${cw === 'vertices' ? 'vertex' : 'corner'}.` : `Each side meets the next side at a ${cw === 'vertices' ? 'vertex' : 'corner'}.`, `${pl(k, 'side')}. ${cwW(k, cw)}.${nm ? ` ${Cap(aOf(nm))} ${nm}.` : ''}`), D });
      const CW = Cap(cw);
      out.eq = on => R.ask === 'sides' ? `Sides ${EQA(String(k), on)}` : R.ask === 'corners' ? `${CW} ${EQA(String(k), on)}` : `Sides ${EQA(String(k), on)} ${CW} ${EQA(String(k), on)}`;
      out.tr = shapeTr(R, nm, `${pl(k, 'side')}, ${cwW(k, cw)}.`);
      out.final = D;
    } else if (R.kind === 'angles') {
      const k = R.info.n, ra = R.info.ra, D0 = D0band(BAND.purple[0]);
      let D = cp(D0, { cnum: rng(k), cc: 'o', sum: [[pl(k, 'corner'), 'o']] });
      out.steps.push({ say: `Look at each corner: ${seqW(k)}.`, D });
      D = cp(D0, { ra: rng(k).filter(i => rightAt(R.p, i)), sum: [[pl(ra, 'right angle'), 'a']] });
      out.steps.push({ say: (ra ? `Square corners: ${seqW(ra)}. ${Aa(pl(ra, 'right angle'))}.` : `No square corners. ${Aa('0 right angles')}.`) + TK.EQ.end('A right angle is a square corner.', `Square corners. ${pl(ra, 'right angle')}.`), D });
      out.eq = on => `Right angles ${EQA(String(ra), on)}`;
      out.tr = { mode: 'copy', pts: R.p, title: 'Stretch the band around the shape', yes: `${pl(ra, 'right angle')}.`, ra: true };
      out.final = D;
    } else if (R.kind === 'name') {
      const I = R.info, k = I.n, NP = NAMEPLAN[R.name](I), D0 = D0band(BAND.purple[0]);
      let D = cp(D0, { snum: rng(k), sum: [[pl(k, 'side'), 'o']] });
      out.steps.push({ say: `Count the sides: ${seqW(k)}. ${Oo(pl(k, 'side'))}.`, D });
      D = cp(D0, Object.assign({ snum: NP.D.cnum ? rng(k) : [] }, NP.D, { sum: [[NP.sum, 'g']] }));
      out.steps.push({ say: NP.say, D });
      const wd = R.word;
      D = cp(D, { sum: [[wd, 'a']] });
      out.steps.push({ say: `${Cap(NP.sum)}. It is ${aOf(wd)} ${Aa(wd)}.` + TK.EQ.end(NP.why, NP.echo), D });
      out.eq = on => `Shape: ${EQA(wd, on)}`;
      out.tr = { mode: 'copy', pts: R.p, title: 'Stretch the band around the shape', yes: `It is ${aOf(wd)} ${wd}.`, lab: true };
      out.final = D;
    } else if (R.kind === 'draw') {
      const I = R.info, k = I.n, cw = R.cw, nm = R.name, D0 = { n: R.n, bands: [], aria: `Drawing ${aOf(nm)} ${nm} on a geoboard` };
      const half = Math.max(2, Math.ceil(k / 2) + 1);
      let D = cp(D0, { bands: [{ pts: R.p.slice(0, half), c: BAND.purple[0], open: true }], start: R.p[0] });
      out.steps.push({ say: 'Start on a peg. Stretch the band from corner to corner.', D });
      D = cp(D0, { bands: [{ pts: R.p, c: BAND.purple[0] }], snum: rng(k), sum: [[pl(k, 'side'), 'o']] });
      out.steps.push({ say: `Close the band. Count the sides: ${seqW(k)}. ${Oo(pl(k, 'side'))}.`, D });
      D = cp(D, { cnum: rng(k), sum: [[pl(k, 'side'), 'o'], ['   ', ''], [cwW(k, cw), 'g']] });
      out.steps.push({ say: `${Oo(pl(k, 'side'))} and ${Gg(cwW(k, cw))}. ${Cap(aOf(nm))} ${Aa(nm)}.` + TK.EQ.end(NAMEPLAN[nm] ? NAMEPLAN[nm](I).why : `${k} straight sides.`, `${pl(k, 'side')}. ${cwW(k, cw)}. ${Cap(aOf(nm))} ${nm}.`), D });
      out.eq = on => `${Cap(nm)}: ${EQA(pl(k, 'side'), on)}`;
      out.tr = shapeTr(R, nm, `${pl(k, 'side')}, ${cwW(k, cw)}.`);
      out.final = D;
    } else if (R.kind === 'line') {
      const N = R.n, k = R.len, h = R.dir === 'h', mid = Math.ceil((N - 1) / 2), st = Math.ceil((N - 1 - k) / 2);
      const a = h ? [st, mid] : [mid, st], b = h ? [st + k, mid] : [mid, st + k], word = h ? 'horizontal' : 'vertical', way = h ? 'across' : 'up and down';
      const D0 = { n: N, bands: [], aria: `A ${word} line on a geoboard` };
      let D = cp(D0, { start: a });
      out.steps.push({ say: 'Put the band on a peg.', D });
      D = cp(D0, { bands: [{ pts: [a, b], c: BAND.yellow[0] }], hops: [{ s: 0, c: 'o' }] });
      out.steps.push({ say: `Stretch it ${h ? 'across' : 'down'} ${pl(k, 'space')}: ${seqW(k)}.`, D });
      D = cp(D, { arrow: true, ro: word });
      out.steps.push({ say: `The band goes ${way}: ${seqW(k)}. A ${Aa(word)} line.` + TK.EQ.end(h ? 'Horizontal goes across, like the floor.' : 'Vertical goes up and down, like a wall.', h ? 'Across is horizontal.' : 'Up and down is vertical.'), D });
      out.eq = on => `Line ${way}: ${EQA(word, on)}`;
      out.tr = { mode: 'line', dir: R.dir, len: k, title: `Make a ${word} line${R.given ? `, ${pl(k, 'space')} long` : ''}`, yes: `It goes ${way}: ${word}.` };
      out.final = D;
    } else if (R.kind === 'hv') {
      const N = R.n, k = Math.min(3, N - 2), a = [1, 1], b = [1 + k, 1], c = [N - 2, N - 1 - k], d = [N - 2, N - 1];
      const D0 = { n: N, bands: [], aria: 'A horizontal line and a vertical line on a geoboard' };
      let D = cp(D0, { bands: [{ pts: [a, b], c: BAND.red[0] }], arrow: true });
      out.steps.push({ say: `This band goes across. It is ${Oo('horizontal')}.`, D });
      D = cp(D, { bands: D.bands.concat([{ pts: [c, d], c: BAND.teal[0] }]), arrow2: true });
      out.steps.push({ say: `This band goes up and down. It is ${Gg('vertical')}.`, D });
      D = cp(D, { sum: [['1 horizontal', 'a'], [' and ', ''], ['1 vertical', 'a']], sumSz: 26 });
      out.steps.push({ say: `${Aa('1 horizontal line')} and ${Aa('1 vertical line')}.` + TK.EQ.end('Horizontal goes across. Vertical goes up and down.', 'Across: horizontal. Up and down: vertical.'), D });
      out.eq = on => `Across ${EQA('1', on)} Up and down ${EQA('1', on)}`;
      out.tr = { mode: 'hv', title: 'Make 1 horizontal and 1 vertical line', yes: '1 horizontal line and 1 vertical line.' };
      out.final = D;
    }
    return out.steps.length >= 2 && out.steps.length <= 6 ? out : null;
  }
  // Try it for a shape: make one with the same name (a square, a rectangle, a triangle ...) or the same number of sides
  function shapeTr(R, nm, yes) {
    const k = R.info.n;
    if (nm && ['square', 'rectangle', 'triangle', 'pentagon', 'hexagon', 'octagon', 'quadrilateral', 'heptagon'].includes(nm)) return { mode: 'shape', k, name: nm, title: `Make ${aOf(nm)} ${nm}`, yes, lab: true };
    if (POLY[k] && !nm) return { mode: 'shape', k, name: null, title: `Make a shape with ${k} sides`, yes, lab: true };
    return { mode: 'copy', pts: R.p, title: 'Stretch the band around the shape', yes, lab: true };
  }
  /* ---------------- more kinds (22 Dec), in the same look: shapes that are named, picked, sorted by sides, checked, symmetry,
     parallel lines, plotted points; and every area / perimeter plan of tk/grid.js (AwsajPoly) drawn on this board with a band */
  const STD = { triangle: [[2, 0], [4, 3], [0, 3]], square: [[0, 0], [3, 0], [3, 3], [0, 3]], rectangle: [[0, 0], [4, 0], [4, 2], [0, 2]], quadrilateral: [[1, 0], [3, 0], [4, 3], [0, 2]], rhombus: [[2, 0], [4, 1], [2, 2], [0, 1]], parallelogram: [[1, 0], [4, 0], [3, 2], [0, 2]], trapezoid: [[1, 0], [3, 0], [4, 2], [0, 2]], pentagon: [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], hexagon: [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], octagon: [[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]], isosceles: [[2, 0], [4, 4], [0, 4]], right: [[0, 0], [3, 3], [0, 3]], scalene: [[1, 0], [4, 3], [0, 3]] };
  const stdN = pts => Math.max(5, ...pts.map(q => Math.max(q[0], q[1]) + 1));
  const shP = pts => { const G = window.AwsajPoly, p = orderCW(corners(pts)), v = p.map(q => q.slice()), n = v.length, ax = v.every((q, i) => axis(v, i)), s = { v, grid: true, sq: true, giv: Array(n).fill(false), miss: Array(n).fill(null), len: v.map((q, i) => +len(q, v[(i + 1) % n]).toFixed(2)), ax, rect: ax && n === 4, A: Math.abs(PC.area(p)), unit: '' }; if (ax) s.cells = G.cellsOf(v).F; if (s.rect) { s.C = Math.max(...v.map(q => q[0])) - Math.min(...v.map(q => q[0])); s.R = Math.max(...v.map(q => q[1])) - Math.min(...v.map(q => q[1])); } return s; };
  // the shapes drawn in the problem, when they fit on a board of pegs
  function drawn() { try { const S = window.AwsajPoly ? window.AwsajPoly.now() : []; return S.length && S.length <= 4 && S.every(s => s.v && s.v.length > 2 && s.v.length < 13 && !s.curve && s.v.every(q => Number.isInteger(q[0]) && Number.isInteger(q[1]) && q[0] <= 10 && q[1] <= 10)) ? S : []; } catch (e) { return []; } }
  // an AwsajPoly step (its picture: shapes with rows, labels, parts) drawn with bands
  function polyPlan(S0, P, S) {
    const G = window.AwsajPoly; if (!G || !G.plan) return null; const q = G.plan(P, S); if (!q || q.kind === 'grow' || q.kind === 'estimate') return null;
    const Ds = []; q.steps.forEach(st => { const T = {}; st.run(T); Ds.push(T.D || T.dm); }); if (Ds.some(d => !d || d.look !== 'poly')) return null;
    const m = Ds[0].S.length; if (Ds.some(d => d.S.length !== m)) return null; const ptsOf = s => s.v.concat(s.box || [], s.mv || [], ...(s.part || []).map(p => p.v), (s.add || []).flatMap(([r, c]) => [[c, r], [c + 1, r + 1]]));
    const B = rng(m).map(i => { const a = Ds.flatMap(d => ptsOf(d.S[i])); if (!a.every(p => Number.isInteger(p[0] * 2) && Number.isInteger(p[1] * 2))) return null; const x0 = Math.floor(Math.min(...a.map(p => p[0]))), y0 = Math.floor(Math.min(...a.map(p => p[1]))); return { x0, y0, w: Math.ceil(Math.max(...a.map(p => p[0]))) - x0, h: Math.ceil(Math.max(...a.map(p => p[1]))) - y0 }; }); if (B.some(b => !b)) return null;
    if (Ds.some(d => d.S.some(s => !s.v.every(p => Number.isInteger(p[0]) && Number.isInteger(p[1]))))) return null;
    // side by side, one peg apart; three or four shapes may take two rows
    let O = null, nx = 0, ny = 0; const put = rows => { const o = []; let y = 0, W = 0; rows.forEach(r => { let x = 0; r.forEach(i => { o[i] = [x - B[i].x0, y - B[i].y0]; x += B[i].w + 1; }); W = Math.max(W, x); y += Math.max(...r.map(i => B[i].h)) + 1; }); return { o, W, H: y }; };
    [[rng(m)]].concat(m > 2 ? [[rng(Math.ceil(m / 2)), rng(m).slice(Math.ceil(m / 2))]] : m === 2 ? [[[0], [1]]] : []).forEach(r => { const z = put(r); if (!O && z.W <= MAXN && z.H <= MAXN) { O = z.o; nx = z.W; ny = z.H; } }); if (!O) return null;
    // room for the side labels: not at the very edge
    const n = Math.max(m > 1 ? 0 : S0.n > 7 ? 5 : S0.n, nx, ny, 5), BC = [BAND.purple[0], BAND.teal[0], BAND.pink[0], BAND.yellow[0]], per = /perim|side|miss/.test(q.kind);
    const conv = d => {
      const o = { n, bands: [], cells: [], polys: [], walk: [], tags: [], dash: [], aria: 'A shape on a geoboard' };
      d.S.forEach((s, i) => {
        const T = p => [p[0] + O[i][0], p[1] + O[i][1]], cl = G.cellsOf(s.v), rs = [...new Set(cl.F.map(c => c[0]))].sort((a, b) => a - b); o.bands.push({ pts: s.v.map(T), c: per || s.walk != null ? BAND.red[0] : BC[i], plain: s.walk != null });
        if (s.rows != null || s.all) cl.F.forEach(([r, c]) => { const k = s.all || (rs.indexOf(r) < s.rows ? (rs.indexOf(r) % 2 ? 'g' : 'o') : null); if (k) o.cells.push([...T([c, r]), k, `${i}r${rs.indexOf(r)}`]); });
        if (s.num) cl.F.slice(0, s.num).forEach(([r, c], k) => o.tags.push({ id: `nu${k}`, x: T([c, r])[0] + 0.5, y: T([c, r])[1] + 0.5, t: String(k + 1), k: 'num', seq: k * 0.6 }));
        if (s.half) cl.H.forEach(([r, c], k) => { const p = G.clipP(s.v, c, r); o.polys.push({ id: `hf${i}-${k}`, v: p.map(T), k: 'g', seq: k }); });
        (s.add || []).forEach(([r, c], k) => o.cells.push([...T([c, r]), 'g', `ad${k}`]));
        (s.part || []).forEach((p, k) => { const X = p.v.map(a => a[0]), Y = p.v.map(a => a[1]); o.polys.push({ id: `pa${i}-${k}`, v: p.v.map(T), k: p.k === 'n' ? 'w' : p.k, seq: k }); if (p.t) { const at = T([(Math.min(...X) + Math.max(...X)) / 2, (Math.min(...Y) + Math.max(...Y)) / 2]); o.tags.push({ id: `pt${i}-${k}-${p.t}`, x: at[0], y: at[1], t: p.t, k: 'n', seq: k + 0.5, w: Math.max(...X) - Math.min(...X) }); } });
        if (s.walk != null) s.v.forEach((p, k) => { const hot = (s.hot || []).includes(k); if (k < s.walk || hot) o.walk.push({ id: `w${i}-${k}`, a: T(p), b: T(s.v[(k + 1) % s.v.length]), k: hot ? 'a' : k % 2 ? 'g' : 'o', seq: k }); });
        if (s.box) o.dash.push({ id: `bx${i}`, v: s.box.map(T), k: 'a' }); if (s.mv) o.dash.push({ id: `mv${i}`, v: s.mv.map(T), k: 'm' });
        if (s.hh) { o.dash.push({ id: `hh${i}`, v: [T([s.hh[0], s.hh[1]]), T([s.hh[2], s.hh[3]])], k: 'g', open: true }); o.tags.push({ id: `hl${i}`, x: T([s.hh[0], 0])[0] + 0.55, y: T([0, (s.hh[1] + s.hh[3]) / 2])[1], t: s.hh[4], k: 'g' }); }
        const pts = s.v.map(T), ins = (x, y) => G.inside(pts, x, y); (s.el || []).forEach((e, k) => { if (!e) return; const a = pts[k], b = pts[(k + 1) % pts.length], L = len(a, b), nx2 = (b[1] - a[1]) / L, ny2 = -(b[0] - a[0]) / L, mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, w = /[a-z]{1,2}$/i.test(e.t) && e.t.length > 2 ? 0.75 : 0.6; let x = mx + nx2 * w, y = my + ny2 * 0.6; const hit = o.tags.some(z => Math.abs(z.x - x) < 0.95 && Math.abs(z.y - y) < 0.75); if (hit) { x = mx - nx2 * w; y = my - ny2 * 0.6; void ins; } o.tags.push({ id: `el${i}-${k}-${e.k}`, x, y, t: e.t, k: e.k, seq: k }); });
        if (s.tot) s.tot.forEach((e, k) => { if (e && rs[k] != null) { const X = Math.max(...pts.map(a => a[0])); o.tags.push({ id: `to${i}-${k}`, x: X + 0.62, y: T([0, rs[k]])[1] + 0.5, t: e.t, k: e.k, seq: k }); } });
        if (m > 1) { const c = cl.F.length ? cl.F.map(([r, cc]) => T([cc + 0.5, r + 0.5])) : pts, X = c.map(a => a[0]), Y = c.map(a => a[1]), cx = (Math.min(...X) + Math.max(...X)) / 2, cy = (Math.min(...Y) + Math.max(...Y)) / 2, best = c.slice().sort((a, b) => (a[0] - cx) ** 2 + (a[1] - cy) ** 2 - (b[0] - cx) ** 2 - (b[1] - cy) ** 2)[0], nm = s.name || 'ABCD'[i]; o.tags.push({ id: `nm${i}${s.cap ? s.cap.k : ''}`, x: cl.F.length ? best[0] : cx, y: cl.F.length ? best[1] : cy, t: s.cap ? `${nm}: ${s.cap.t}` : nm, k: s.cap && s.cap.k === 'a' ? 'a' : 'n', seq: 1, big: 1 }); }
        else if (s.cap) { if (s.cap.k === 'a') o.ro = s.cap.t; else o.sum = [[s.cap.t, s.cap.k]]; }
      });
      return o;
    };
    const L = Ds.map(conv), fin = L[L.length - 1], p0 = L[0].bands[0].pts; if (L.some(d => d.bands.some(b => crosses(b.pts)))) return null;
    return { kind: q.kind, R: { n, p: p0 }, n, steps: q.steps.map((s, i) => ({ say: s.say, D: L[i] })), eq: q.eq, final: fin, tr: { mode: 'copy', pts: p0, title: 'Stretch the band around the shape', yes: (last => last || 'You made the shape.')((q.steps[q.steps.length - 1].say.split('<span class="dm-why')[0].replace(/<br>/g, ' ').replace(/<[^>]+>/g, '').trim())), lens: /perim/.test(q.kind), ar: /count|half|split/.test(q.kind) } };
  }
  function more(S0, P) {
    const ARR = window.AwsajArr; if (!ARR || !P) return null; const W = ARR.words(P), t = W.t.replace(/\s+/g, ' ').replace(/^(?:★\s*)+/, ''), at = norm(answerText(P) || W.at || ''), V = ARR.vals(P), bands = (S0.copy ? S0.model : S0.bands) || [], n0 = S0.n;
    const DR = drawn(), areaQ = /\barea\b|perimeter|(?:way|distance) around|how many (?:\w+ )?squares|missing (?:side|length)|side a\b|square units|count (?:all )?the squares/i.test(t);
    if (areaQ) {
      let q = DR.length ? polyPlan(S0, P, DR) : null; const any = window.AwsajPoly && window.AwsajPoly.now().length;
      if (!q && !any && bands.length === 1 && V.length && !/\bdraw\b|different/i.test(t)) { const I = shapeInfo(bands[0].pts); if (I.n > 2 && !I.cross) q = polyPlan(S0, P, [shP(bands[0].pts)]); }
      return q;
    }
    const I = bands.map(b => b.pts.length > 2 ? shapeInfo(b.pts) : null), polyB = rng(bands.length).filter(i => I[i] && I[i].n > 2 && !I[i].cross), lineB = rng(bands.length).filter(i => bands[i].pts.length === 2);
    const cw = /\bvert(?:ices|ex)\b/i.test(t) ? 'vertices' : 'corners', col = [BAND.purple[0], BAND.teal[0], BAND.pink[0]];
    const bOf = nm => { const i = polyB.find(i => I[i].best === nm) ?? (['rhombus', 'parallelogram', 'rectangle', 'trapezoid'].includes(nm) ? null : polyB.find(i => I[i].names.has(nm))); return i != null ? { pts: bands[i].pts, n: n0 } : STD[nm] ? { pts: STD[nm], n: stdN(STD[nm]) } : null; };
    const viaR = R => R ? build(R) : null, mkI = (b, o) => { const f = shapeInfo(b.pts); return Object.assign({ p: f.p, n: b.n, info: f, cw, sticks: /\bsticks?\b/i.test(t) }, o(f)); };
    const sidesR = (b, nm, ask) => viaR(mkI(b, f => ({ kind: 'sides', ask, name: nm || (POLY[f.n] && f.n !== 4 ? POLY[f.n] : ['square', 'rectangle'].includes(f.best) ? f.best : f.n === 4 ? 'quadrilateral' : null) })));
    const nameR = (b, nm) => NAMEPLAN[nm] && (nm === 'right' || shapeInfo(b.pts).names.has(nm)) ? viaR(mkI(b, () => ({ kind: 'name', name: nm, word: nm === 'right' ? 'right triangle' : nm === 'isosceles' ? 'isosceles triangle' : nm }))) : null;
    const pick = (D0, b, i) => cp(D0, { bands: [{ pts: b.pts, c: col[i % 3] }], n: Math.max(b.n, D0.n || 0) }), copyTr = (b, yes) => ({ mode: 'copy', pts: shapeInfo(b.pts).p, title: 'Stretch the band around the shape', yes, lab: true });
    const done = (kind, steps, eq, b, yes, tr) => ({ kind, R: { n: steps[0].D.n, p: shapeInfo(b.pts).p }, n: steps[0].D.n, steps, eq, final: steps[steps.length - 1].D, tr: tr || copyTr(b, yes) });
    const yn = at.match(/^\W*(yes|no|true|false)\b/i), YN = yn ? yn[1][0].toUpperCase() + yn[1].slice(1).toLowerCase() : null, tf = /true|false/i.test(t), says = b => tf ? (b ? 'True' : 'False') : b ? 'Yes' : 'No', agrees = b => !YN || /^(yes|true)$/i.test(YN) === b;
    /* a line of symmetry: does each side match across the line? */
    if (/symmetr/i.test(t) && !/complete|shade|circle all|circle the shapes|find the shapes|why|explain|both right|diagonal line/i.test(t)) {
      const i = polyB[0]; if (i == null) return null; const p = I[i].p, X = p.map(q => q[0]), Y = p.map(q => q[1]), cx = (Math.min(...X) + Math.max(...X)) / 2, cy = (Math.min(...Y) + Math.max(...Y)) / 2, key = p.map(q => q.map(x => x.toFixed(2)).join()).sort().join(' ');
      const isAx = (a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], d = dx * dx + dy * dy; return p.map(q => { const u = ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / d, f = [a[0] + u * dx, a[1] + u * dy]; return [2 * f[0] - q[0], 2 * f[1] - q[1]].map(x => (Math.abs(x) < 1e-9 ? 0 : x).toFixed(2)).join(); }).sort().join(' ') === key; };
      const x0 = Math.min(...X), x1 = Math.max(...X), y0 = Math.min(...Y), y1 = Math.max(...Y), all = [[[cx, y0], [cx, y1]], [[x0, cy], [x1, cy]]].concat(x1 - x0 === y1 - y0 ? [[[x0, y0], [x1, y1]], [[x0, y1], [x1, y0]]] : []).filter(l => isAx(...l)); const k = all.length, name = l => l[0][0] === l[1][0] ? 'vertical' : l[0][1] === l[1][1] ? 'horizontal' : 'diagonal';
      const D0 = { n: n0, bands: [{ pts: p, c: BAND.purple[0] }], aria: 'A shape and a line of symmetry' }, ln = (l, kk, id) => ({ id, v: l, k: kk, open: true, bold: 1 });
      // the corners that match across a line
      const pairs = l => { const o = []; p.forEach((q, a) => p.forEach((r, b) => { if (b > a) { const mx = (q[0] + r[0]) / 2, my = (q[1] + r[1]) / 2, on = (l[1][0] - l[0][0]) * (my - l[0][1]) - (l[1][1] - l[0][1]) * (mx - l[0][0]), pr = (r[0] - q[0]) * (l[1][0] - l[0][0]) + (r[1] - q[1]) * (l[1][1] - l[0][1]); if (Math.abs(on) < 1e-6 && Math.abs(pr) < 1e-6) o.push([q, r]); } })); return o; };
      const tg = l => pairs(l).slice(0, 4).flatMap(([a, b], z) => [a, b].map((q, y) => ({ id: `mt${z}${y}`, x: q[0], y: q[1], t: String(z + 1), k: z % 2 ? 'g' : 'o', dot: 1, seq: z })));
      if (/is the dashed line/i.test(t)) {
        const L = lineB.length ? bands[lineB[0]].pts : null; if (!L) return null; const ok = isAx(L[0], L[1]); if (!agrees(ok) || !YN) return null;
        return done('symmetry', [{ say: 'A line of symmetry makes 2 parts that match.', D: cp(D0, { dash: [ln(L, 'a', 'ln')] }) }, { say: ok ? 'Look across the line. The corners match: same number, same distance.' : 'Fold on the line. The corners do not land on each other.', D: cp(D0, { dash: [ln(L, 'a', 'ln')], tags: ok ? tg(L) : [] , polys: ok ? [] : foldP(p, L) }) }, { say: `The 2 parts ${ok ? 'match' : 'do not match'}. ${Aa(says(ok))}.` + TK.EQ.end(ok ? 'One part folds onto the other part.' : 'Equal parts are not enough. They need to fold onto each other.', ok ? 'Fold it. Both parts match.' : 'Fold it. The parts do not match.'), D: cp(D0, { dash: [ln(L, 'a', 'ln')], tags: ok ? tg(L) : [], polys: ok ? [] : foldP(p, L), ro: ok ? 'match' : 'no match' }) }], on => `Line of symmetry? ${EQA(says(ok), on)}`, { pts: p, n: n0 }, `${says(ok)}. The parts ${ok ? 'match' : 'do not match'}.`);
      }
      const how = /how many lines|write how many|has (?:\[\d+\] )?lines? of/i.test(t); if (how) { if (!k || !V.includes(k) && !(at.match(/\d/g) || []).includes(String(k))) return null; } const want = how ? all : all.filter(l => !/vertical/i.test(t) || name(l) === 'vertical').slice(0, 1); if (!want.length) return null; if (!how && at && /vertical|diagonal|horizontal/i.test(at) && !new RegExp(name(want[0]), 'i').test(at)) return null;
      const st = [{ say: 'A line of symmetry makes 2 parts that match.', D: cp(D0, {}) }]; want.slice(0, 4).forEach((l, z) => { const D = cp(D0, { dash: want.slice(0, z + 1).map((q, y) => ln(q, 'a', 'ln' + y)), tags: tg(l) }); st.push({ say: `${want.length > 1 ? `Line ${z + 1}: ${name(l)}.` : `Try the ${name(l)} line through the middle.`} The corners match across it.`, D }); });
      if (st.length > 5) return null; const end = how ? `${k} ${k === 1 ? 'line' : 'lines'} of symmetry` : `${name(want[0])} line`; st.push({ say: how ? `${pl(k, 'line')} of symmetry: ${Aa(end)}.` : `The parts match. Draw the ${Aa(end)}.`, D: cp(st[st.length - 1].D, { ro: how ? pl(k, 'line') : name(want[0]) }) }); if (how) st[st.length - 1].say = `Count the lines. ${Aa(end)}.`; st[st.length - 1].say += TK.EQ.end('Each part folds onto the other part.', 'Fold it. Both parts match.');
      return done('symmetry', st, on => how ? `Lines of symmetry: ${EQA(String(k), on)}` : `Line of symmetry: ${EQA(name(want[0]), on)}`, { pts: p, n: n0 }, `${Cap(end)}.`);
    }
    if (/symmetr/i.test(t)) return null;
    /* parallel or perpendicular */
    const pp = t.match(/are these lines (parallel|perpendicular)|(parallel|perpendicular) to this line/i);
    if (pp) {
      let a, b; const word = (pp[1] || pp[2]).toLowerCase(); if (pp[2]) { if (bands.length !== 1 || bands[0].pts.length !== 2) return null; a = bands[0].pts; } else if (lineB.length === 2) { a = bands[lineB[0]].pts; b = bands[lineB[1]].pts; } else if (bands.length === 1 && bands[0].pts.length === 3) { a = bands[0].pts.slice(0, 2); b = bands[0].pts.slice(1); } else return null;
      const d = l => [l[1][0] - l[0][0], l[1][1] - l[0][1]], n = n0;
      if (pp[2]) { const u = d(a); let o = null; if (word === 'parallel') [[0, 1], [0, 2], [1, 0], [2, 0], [0, -1], [0, -2], [-1, 0], [-2, 0]].forEach(s => { const c = a.map(q => [q[0] + s[0], q[1] + s[1]]); if (!o && c.every(q => q.every(x => x >= 0 && x < n)) && u[0] * s[1] - u[1] * s[0]) o = c; }); else { const m = a.map(q => q); rng(n).forEach(x => rng(n).forEach(y => { if (!o) { const c = [[x, y], [x - u[1], y + u[0]]]; const on = len(a[0], c[0]) + len(c[0], a[1]) - len(a[0], a[1]) < 1e-6; if (on && c[1].every(z => z >= 0 && z < n) && x + y > 0 && !same(c[0], a[0]) && !same(c[0], a[1])) o = c; } })); if (!o) rng(2).forEach(z => { [[-u[1], u[0]], [u[1], -u[0]]].forEach(w => { const c = [m[z], [m[z][0] + w[0], m[z][1] + w[1]]]; if (!o && c[1].every(x => x >= 0 && x < n)) o = c; }); }); } if (!o) return null; b = o; }
      const u = d(a), v = d(b), prl = u[0] * v[1] - u[1] * v[0] === 0, prp = u[0] * v[0] + u[1] * v[1] === 0, ok = word === 'parallel' ? prl : prp; if (!pp[2]) { const neg = /^\W*not\b/i.test(at); if (at && ok === neg) return null; } const mv = l => { const e = d(l), x = Math.abs(e[0]), y = Math.abs(e[1]); return !y ? `${x} across` : !x ? `${y} ${'down'}` : `${x} across, ${y} ${e[0] * e[1] < 0 ? 'up' : 'down'}`; };
      const D0 = { n, bands: [{ pts: a, c: BAND.red[0] }], aria: 'Two lines on a geoboard' }, D1 = cp(D0, { bands: D0.bands.concat([{ pts: b, c: BAND.teal[0] }]) }), res = pp[2] ? word : ok ? word : `not ${word}`;
      return done('lines', [{ say: `Look at this line. It goes ${mv(a)}.`, D: D0 }, { say: word === 'parallel' ? `This line goes ${mv(b)}. ${prl ? 'It goes the same way.' : 'It goes a different way.'}` : `This line goes ${mv(b)}. ${prp ? 'They make a square corner.' : 'They do not make a square corner.'}`, D: cp(D1, word !== 'parallel' && prp ? { sq: [a, b] } : {}) }, { say: `The lines are ${Aa(res)}.` + TK.EQ.end(word === 'parallel' ? 'Parallel lines stay the same distance apart.' : 'Perpendicular lines make a right angle.', word === 'parallel' ? 'Parallel lines never meet.' : 'Perpendicular lines: a square corner.'), D: cp(D1, Object.assign({ ro: res }, word !== 'parallel' && prp ? { sq: [a, b] } : {})) }], on => `Lines: ${EQA(res, on)}`, { pts: a, n }, '', { mode: 'line', dir: u[1] === 0 ? 'h' : 'v', len: Math.round(Math.max(Math.abs(u[0]), Math.abs(u[1]))), title: `Make a ${u[1] === 0 ? 'horizontal' : 'vertical'} line`, yes: 'You made a line.' });
    }
    /* every name of a shape; "All squares are rectangles" */
    const REL = { quadrilateral: ['4 sides', I0 => ({ snum: rng(4) })], parallelogram: ['2 pairs of parallel sides', () => NAMEPLAN.parallelogram().D], rectangle: ['4 right angles', () => ({ ra: rng(4) })], rhombus: ['4 equal sides', () => ({ ticks: rng(4).map(s => ({ s, k: 1, c: 'g' })) })], square: ['4 equal sides and 4 right angles', () => ({ ra: rng(4), ticks: rng(4).map(s => ({ s, k: 1, c: 'g' })) })] }, ORD = ['quadrilateral', 'parallelogram', 'rectangle', 'rhombus', 'square'];
    const ev = t.match(/every name for this (square|rectangle|rhombus|parallelogram)/i);
    if (ev) {
      const w = ev[1].toLowerCase(), b = bOf(w), f = shapeInfo(b.pts); if (!f.names.has(w)) return null; const yes = ORD.filter(x => f.names.has(x)), gp = [yes.slice(0, 1), yes.slice(1, 2), yes.slice(2)].filter(x => x.length), D0 = { n: b.n, bands: [{ pts: f.p, c: BAND.purple[0] }] };
      const st = gp.map(g => { const nm = g[g.length - 1], D = cp(D0, Object.assign({}, ...g.map(x => REL[x][1]()), { sum: [[REL[nm][0], 'g']], sumSz: 24 })); return { say: g.map(x => `${Cap(REL[x][0])}: ${bold(x)}.`).join(' '), D }; }); st.push({ say: `${yes.map(x => Aa(x)).join(', ')}.` + TK.EQ.end('One shape can have many names.', `A ${w} has ${yes.length} names.`), D: cp(D0, { ro: `${yes.length} names` }) });
      if (st.length < 3) st.splice(1, 0, { say: 'Look at the corners and the sides. No square corners. Not all the sides match.', D: cp(D0, {}) });
      return done('names', st, on => `Names: ${EQA(String(yes.length), on)}`, b, `It has ${yes.length} names.`);
    }
    const all = t.match(/\b(?:all|a) (square|rectangle|rhombus|parallelogram)(?:e?s)? (?:are|is) (?:an? )?(square|rectangle|rhombus|rhombuse|parallelogram|quadrilateral)s?\b/i);
    if (all && tf) {
      const a = all[1].toLowerCase(), c = all[2].toLowerCase().replace('rhombuse', 'rhombus'), b = { pts: STD[a], n: stdN(STD[a]) }, f = shapeInfo(b.pts), ok = f.names.has(c); if (YN && !agrees(ok)) return null; const D0 = { n: b.n, bands: [{ pts: f.p, c: BAND.purple[0] }] }, m1 = REL[a][1](), m2 = ok ? REL[c][1]() : c === 'square' ? (f.ra === 4 ? { lens: f.lens.every(whole) ? rng(4).map(s => ({ s, t: Math.round(f.lens[s]), c: s % 2 ? 'g' : 'o' })) : [] } : { cnum: rng(4) }) : c === 'rectangle' ? { cnum: rng(4) } : { lens: f.lens.every(whole) ? rng(4).map(s => ({ s, t: Math.round(f.lens[s]), c: s % 2 ? 'g' : 'o' })) : [] };
      const need = REL[c][0];
      return done('claim', [{ say: `This is ${aOf(a)} ${bold(a)}. It has ${Oo(REL[a][0])}.`, D: cp(D0, m1) }, { say: `${Cap(aOf(c))} ${bold(c)} needs ${Gg(need)}.`, D: cp(D0, Object.assign({}, m2, { sum: [[`${c}: ${need}`, 'g']], sumSz: 22 })) }, { say: `${ok ? `Every ${a} has ${need}.` : `This ${a} does not have ${need}.`} ${Aa(ok ? 'True' : 'False')}.` + TK.EQ.end(ok ? `So every ${a} is also ${aOf(c)} ${c}.` : `So not every ${a} is ${aOf(c)} ${c}.`, ok ? `Every ${a} is ${aOf(c)} ${c}.` : `Not every ${a} is ${aOf(c)} ${c}.`), D: cp(D0, Object.assign({}, m2, { ro: ok ? 'True' : 'False' })) }], on => `True or false? ${EQA(ok ? 'True' : 'False', on)}`, b, `${ok ? 'True' : 'False'}.`);
    }
    /* plot the points, join them, name the shape */
    const pt = [...t.matchAll(/\b([A-F]) \((\d+), (\d+)\)/g)];
    if (pt.length >= 3 && /join them/i.test(t) && polyB.length === 1) {
      const b = { pts: bands[polyB[0]].pts, n: n0 }, w = pt.map(m => [+m[2], n0 - 1 - m[3]]); if (keyOf(w) !== keyOf(b.pts)) return null; const f = shapeInfo(w), aw = wordsOf(at)[0], nm = aw && f.names.has(aw) ? aw : f.best; if (!nm || V.length && !aw && !V.includes(f.n) && !at) return null; const tags = pt.map((m, z) => ({ id: 'P' + z, x: w[z][0] + (w[z][0] > (n0 - 1) / 2 ? 0.45 : -0.45), y: w[z][1] + (w[z][1] > (n0 - 1) / 2 ? 0.45 : -0.45), t: m[1], k: 'n', seq: z })), D0 = { n: n0, bands: [], aria: 'Points on a geoboard' };
      return done('plot', [{ say: `Count across, then up. ${pt.slice(0, 4).map(m => `${m[1]}: ${m[2]} across, ${m[3]} up`).join('. ')}.`, D: cp(D0, { pegs: w, tags }) }, { say: `Join them in order: ${pt.map(m => m[1]).join(', ')}, and back to ${pt[0][1]}.`, D: cp(D0, { bands: [{ pts: w, c: BAND.purple[0] }], tags }) }, { say: `Count the sides: ${seqW(f.n)}. It is ${aOf(nm)} ${Aa(nm)}.` + TK.EQ.end(NAMEPLAN[nm] ? NAMEPLAN[nm](f).why : `${f.n} straight sides.`, `${pl(f.n, 'side')}. ${Cap(aOf(nm))} ${nm}.`), D: cp(D0, { bands: [{ pts: f.p, c: BAND.purple[0] }], snum: rng(f.n), ro: nm }) }], on => `Shape: ${EQA(nm, on)}`, b, `It is ${aOf(nm)} ${nm}.`);
    }
    if (/\d \+ \d|each term|count each shape|, \w+ and (?:squares|rectangles|rhombuses)|\bfits\b|for the door|2 ways|obtuse|acute|with \d pieces|\bsort\b|order|rule|\bhid|\bpaint|colou?r the shapes\.|join 2|lines? on the|make 2|make 4|different|not a |never|always|closed|curved|straight line|red line|\bsame\b|\bglue|in the (?:mouse|bag)|half|equal parts|polygons\b/i.test(t) && !/not a square\.? ?$|circle the shape/i.test(t)) return null;
    /* "A pentagon has __ sides. A triangle has __ sides." */
    const hs = [...t.matchAll(/\b(?:an?|the|does the|does an?) (triangle|square|rectangle|pentagon|hexagon|octagon|quadrilateral|rhombus)(?:s)? (?:has|have)\b(?: \[(\d+)\])? ?(?:straight )?(sides?|vert(?:ices|ex)|corners?|right angles?)/gi)].concat([...t.matchAll(/how many (sides|vertices|corners|right angles) does (?:an?|the) (triangle|square|rectangle|pentagon|hexagon|octagon|quadrilateral)/gi)].map(m => [m[0], m[2], null, m[1]]));
    const wt = x => /right/i.test(x) ? 'ra' : /side/i.test(x) ? 'sides' : 'corners';
    if (hs.length && !/says|build a/i.test(t)) {
      const L = hs.map(m => ({ nm: m[1].toLowerCase(), k: wt(m[3]) })), B = L.map(x => bOf(x.nm)); if (B.some(b => !b)) return null; const Q = L.map((x, i) => { const f = shapeInfo(B[i].pts); return x.k === 'ra' ? f.ra : f.n; }); if (V.length && !Q.every(x => V.includes(x))) return null;
      if (L.length === 1) return L[0].k === 'ra' ? viaR(mkI(B[0], () => ({ kind: 'angles', name: L[0].nm }))) : sidesR(B[0], L[0].nm, L[0].k); if (L.length > 3) return null;
      return multi(L.map((x, i) => ({ nm: x.nm, b: B[i], k: x.k })));
    }
    function multi(Z) {
      const st = Z.map((z, i) => { const f = shapeInfo(z.b.pts), D = { n: Math.max(...Z.map(q => q.b.n)), bands: [{ pts: f.p, c: col[i % 3] }], aria: `A ${z.nm} on a geoboard` }, s = z.k === 'sides'; return { say: `${Cap(z.nm)}. Count the ${s ? 'sides' : cw}: ${seqW(f.n)}. ${(s ? Oo : Gg)(s ? pl(f.n, 'side') : cwW(f.n, cw))}.`, D: cp(D, Object.assign(s ? { snum: rng(f.n) } : { cnum: rng(f.n) }, { sum: [[`${z.nm}: ${f.n}`, s ? 'o' : 'g']] })) }; }), last = Z[Z.length - 1], T = Z.map(z => { const f = shapeInfo(z.b.pts); return `${Cap(aOf(z.nm))} ${z.nm} has ${Aa(z.k === 'sides' ? pl(f.n, 'side') : cwW(f.n, cw))}`; });
      st.push({ say: T.join('. ') + '.' + TK.EQ.end('The number of sides tells the name.', Z.map(z => `${Cap(z.nm)}: ${shapeInfo(z.b.pts).n}`).join('. ') + '.'), D: cp(st[st.length - 1].D, { sum: Z.flatMap((z, i) => (i ? [['   ', '']] : []).concat([[`${z.nm}: ${shapeInfo(z.b.pts).n}`, 'a']])), sumSz: 24 }) });
      return done('multi', st, on => Z.map(z => `${Cap(z.nm)} ${EQA(String(shapeInfo(z.b.pts).n), on)}`).join(' '), last.b, `${Cap(last.nm)}.`);
    }
    // "A shape has 4 right angles ... Circle the name": the name that the lesson gives
    const an = wordsOf(at)[0] || wordsOf((t.match(/\[([a-z -]+)\]/i) || [])[1] || '')[0]; if (an && /circle the name|what is it\b|what type|my best name/i.test(t) && !/says/i.test(t)) { if (polyB.length === 1 && /this shape|for the shape|of the shape/i.test(t) && (!I[polyB[0]].names.has(an) || /best name/i.test(t) && I[polyB[0]].best !== an)) return null; const b = bOf(an); return b ? nameR(b, an) : null; } if (/what type/i.test(t)) return null;
    const oq = t.match(/count the (?:equal )?sides of the (square|rectangle|rhombus|triangle)/i); if (oq) return sidesR(bOf(oq[1].toLowerCase()), oq[1].toLowerCase(), 'sides');
    /* a claim about one shape: "Majid says it is a pentagon." "Is this shape a triangle?" */
    const cm = t.match(/(?:it is|this is|this shape is|is this(?: shape)?|is it) (?:a|an) (triangle|square|pentagon|hexagon|rectangle|quadrilateral)\b/i);
    if (cm && polyB.length && /\byes\b|\bno\b|true|false|is this|is it/i.test(t) && !/still|turned| or (?:a|an) /i.test(t)) {
      const w = cm[1].toLowerCase(); if (!YN && (polyB.length > 1 || tf)) return null; const want = YN ? /^(yes|true)$/i.test(YN) : null, i = polyB.find(i => (want == null || I[i].names.has(w) === want) && (!V.length || V.includes(I[i].n) || !V.some(x => x > 2))); if (i == null || YN && !want && !(V.includes(I[i].n) || new RegExp(`\\b${I[i].n} sides`).test(at))) return null; const f = I[i], ok = f.names.has(w), k = { triangle: 3, square: 4, rectangle: 4, quadrilateral: 4, pentagon: 5, hexagon: 6 }[w], D0 = { n: n0, bands: [{ pts: f.p, c: BAND.purple[0] }] }; if (!ok && f.n === k) return null;
      return done('claim', [{ say: `Count the sides: ${seqW(f.n)}. ${Oo(pl(f.n, 'side'))}.`, D: cp(D0, { snum: rng(f.n), sum: [[pl(f.n, 'side'), 'o']] }) }, { say: `${Cap(aOf(w))} ${bold(w)} has ${Gg(pl(k, 'side'))}.${w === 'square' && ok ? ' They are all the same.' : ''}`, D: cp(D0, { snum: rng(f.n), sum: [[`${w}: ${pl(k, 'side')}`, 'g']], sumSz: 26 }) }, { say: `${f.n} is ${ok ? 'the same as' : 'not'} ${k}. ${Aa(says(ok))}. It is ${ok ? '' : 'not '}${aOf(w)} ${w}.` + TK.EQ.end('The number of sides tells the name.', `${pl(f.n, 'side')}. ${ok ? '' : 'Not '}${aOf(w)} ${w}.`), D: cp(D0, { snum: rng(f.n), ro: says(ok) }) }], on => `${Cap(w)}? ${EQA(says(ok), on)}`, { pts: f.p, n: n0 }, `${says(ok)}. ${pl(f.n, 'side')}.`);
    }
    /* draw a shape by its name or its side */
    const dq = t.match(/\bdraw (?:a|an|the)? ?(?:(?:tall|thin|big|small),? )*(triangle|square|rectangle|pentagon|hexagon|octagon|quadrilateral|rhombus|(?:right(?:-angled| angled)?|isosceles) triangle)\b/i), sd = t.match(/each side is (\d+)|(\d+) by (\d+)|(\d+) (?:\w+ )?(?:long|across)[^.]*?(\d+) (?:\w+ )?(?:wide|down|tall)/i);
    if (dq && !/in the middle|above|2 ways/i.test(t)) {
      const w = dq[1].toLowerCase(), nm = /right/.test(w) ? 'right' : /isos/.test(w) ? 'isosceles' : w, a = sd ? +(sd[1] || sd[2] || sd[4]) : 0, c = sd ? +(sd[1] || sd[3] || sd[5]) : 0; let b = a && c && /square|rectangle/.test(nm) && a < 9 && c < 9 ? { pts: [[0, 0], [a, 0], [a, c], [0, c]], n: Math.max(5, a + 1, c + 1) } : /\d/.test(t.replace(/\[[^\]]*\]/g, '')) ? null : bOf(nm); if (!b) return null; const f = shapeInfo(b.pts); if (!f.names.has(nm)) return null; const R = mkI(b, () => ({ kind: 'draw', name: nm === 'right' ? 'triangle' : nm })); if (nm === 'right' || nm === 'isosceles') return nameR(b, nm); return viaR(R);
    }
    if (/\bdraw\b|\bhow would\b/i.test(t)) return null;
    /* find the shape that is named, or has that many sides: "Circle the triangle." "Circle the shapes with 4 sides." */
    const pn = t.match(/(?:circle|find|color|which (?:shape|one) is|which is) (?:all )?(?:the |a |an )?(?:shapes? that (?:are|is) )?(triangle|square|rectangle|pentagon|hexagon|octagon|quadrilateral|rhombus|parallelogram|isosceles triangle)s?\b/i), pk = t.match(/(?:shapes?|one) (?:that )?(?:with|has|have) (\d) (?:straight )?(sides|corners|vertices)|has (\d) (sides|corners|vertices)/i);
    if ((pn || pk) && polyB.length && !/says|build/i.test(t)) {
      const w = pn && !pk ? pn[1].toLowerCase().replace(' triangle', '') : null, k = pk ? +(pk[1] || pk[3]) : null, hit = i => w ? I[i].names.has(w) : I[i].n === k, yes = polyB.filter(hit), no = polyB.filter(i => !hit(i));
      if (k && !yes.length) { const nm = POLY[k]; if (!STD[nm] || polyB.length > 1) return null; return sidesR({ pts: STD[nm], n: stdN(STD[nm]) }, nm, /side/i.test(pk[2] || pk[4]) ? 'sides' : 'corners'); }
      if (!yes.length) return null; if (w === 'parallelogram') return nameR(bOf(w), w); const b = { pts: bands[yes[0]].pts, n: n0 };
      if (!no.length || w && !['triangle', 'square', 'rectangle', 'pentagon', 'hexagon', 'octagon', 'quadrilateral'].includes(w)) return w && ['square', 'rectangle', 'rhombus', 'isosceles'].includes(w) ? nameR(b, w) : sidesR(b, w || (POLY[k] === 'quadrilateral' ? I[yes[0]].best === 'square' || I[yes[0]].best === 'rectangle' ? I[yes[0]].best : 'quadrilateral' : POLY[k]), pk && !/side/i.test(pk[2] || pk[4]) ? 'corners' : 'sides');
      const s = !pk || /side/i.test(pk[2] || pk[4]), need = w ? { triangle: 3, square: 4, rectangle: 4, pentagon: 5, hexagon: 6, octagon: 8, quadrilateral: 4 }[w] : k, X = no.slice(0, 2).concat(yes.slice(0, 1)), Q = (w === 'square' || w === 'rectangle') ? 1 : 0, gw = w || `shape with ${k} ${s ? 'sides' : cw}`, cn = x => s ? pl(x, 'side') : cwW(x, cw);
      const why = i => { const f = I[i]; if (f.n !== need) return `${Cap(cn(f.n))}, not ${need}. ${w ? `Not ${aOf(w)} ${w}.` : 'Not this one.'}`; return w === 'square' && f.ra === 4 ? '4 square corners, but the sides are not all the same. Not a square.' : w === 'rectangle' ? '4 sides, but no square corners. Not a rectangle.' : `Not ${aOf(w)} ${w}.`; };
      const st = X.map((i, z) => { const f = I[i], D = { n: n0, bands: [{ pts: f.p, c: col[z % 3] }], aria: 'A shape on a geoboard' }, mk = s ? { snum: rng(f.n) } : { cnum: rng(f.n) }; if (hit(i)) return { say: `Count the ${s ? 'sides' : cw}: ${seqW(f.n)}. ${(s ? Oo : Gg)(cn(f.n))}.`, D: cp(D, Object.assign(mk, Q ? { ra: rng(4) } : {}, { sum: [[cn(f.n), s ? 'o' : 'g']] })) }; return { say: `Count the ${s ? 'sides' : cw}: ${seqW(f.n)}. ${why(i)}`, D: cp(D, Object.assign(mk, f.n === need && f.ra === 4 && f.lens.every(whole) ? { snum: [], lens: rng(4).map(q => ({ s: q, t: Math.round(f.lens[q]), c: q % 2 ? 'g' : 'o' })) } : {}, { sum: [[f.n === need ? `not ${aOf(w)} ${w}` : cn(f.n), 'm']] })) }; });
      const f = I[yes[0]]; st.push({ say: `This is the ${w ? Aa(w) : `shape with ${Aa(cn(k))}`}.` + TK.EQ.end(w ? (NAMEPLAN[w] ? NAMEPLAN[w](f).why : `${need} sides.`) : `It has ${cn(k)}.`, w ? `${pl(need, 'side')}. ${Cap(aOf(w))} ${w}.` : `Count the ${s ? 'sides' : cw}. ${k}.`), D: cp(st[st.length - 1].D, { sum: null, ro: w || cn(k) }) });
      return done('pick', st, on => w ? `Find the ${EQA(w, on)}` : `${s ? 'Sides' : Cap(cw)}: ${EQA(String(k), on)}`, b, w ? `${Cap(aOf(w))} ${w}.` : `${Cap(cn(k))}.`);
    }
    /* name it, or count its sides or corners */
    const aw = wordsOf(at).concat(wordsOf((t.match(/\[([a-z -]+)\]/i) || [])[1] || '')), nmQ = /\bname\b|what (?:shape|is it)|which shape\?|best name|what is this shape|is it an? [\w, ]+ or an? /i.test(t), cnt = /\bcount\b|how many|mark each|trace each|circle each/i.test(t), nums = V.filter(x => x > 2 && x < 13);
    const askS = /\bsides\b|\bsticks\b/i.test(t), askC = /\bvertices\b|\bcorners\b|\bvertex\b|\bballs\b|\bdots\b/i.test(t);
    if (nmQ || cnt || /circle the (?:shape|name|word)/i.test(t)) {
      let i = polyB.length === 1 ? polyB[0] : polyB.find(i => aw.length ? I[i].best === aw[0] : nums.includes(I[i].n)); if (i == null && aw.length) i = polyB.find(i => I[i].names.has(aw[0]));
      let b = i != null ? { pts: bands[i].pts, n: n0 } : null, f = b && shapeInfo(b.pts); if (b && aw.length && !f.names.has(aw[0])) { if (!(polyB.length === 1 && STD[aw[0]] && !bands[i])) b = null; } if (!b) return null; if (nums.length && !nums.includes(f.n) && !nums.includes(f.ra)) return null;
      if (/best name/i.test(t) && aw.length && f.best !== aw[0]) return null;
      const opt = wordsOf(t).filter(w => f.names.has(w)), nm = aw[0] || opt.filter(w => w === f.best)[0] || (nmQ ? opt[0] || f.best : null); if (/\bright angles?\b/i.test(t) && !askS) return viaR(mkI(b, () => ({ kind: 'angles', name: null })));
      if (cnt && (askS || askC) || !nmQ && !NAMEPLAN[nm]) return sidesR(b, nm && f.names.has(nm) && nm !== 'right' && nm !== 'isosceles' && nm !== 'scalene' ? nm : null, askS && askC ? 'both' : askC ? 'corners' : 'sides');
      if (polyB.length > 1 && !aw.length) return null; return nm ? nameR(b, nm) : null;
    }
    return null;
  }
  const bold = x => `<b>${esc(x)}</b>`;
  // the part of a shape on one side of a line, folded over it (it does not land on the other part)
  function foldP(p, L) {
    const [a, b] = L, dx = b[0] - a[0], dy = b[1] - a[1], d = dx * dx + dy * dy, sd = q => dx * (q[1] - a[1]) - dy * (q[0] - a[0]), O = []; p.forEach((q, i) => { const r = p[(i + 1) % p.length], s = sd(q), u = sd(r); if (s <= 1e-9) O.push(q); if (s * u < -1e-9) { const t = s / (s - u); O.push([q[0] + t * (r[0] - q[0]), q[1] + t * (r[1] - q[1])]); } });
    const R = O.map(q => { const u = ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / d, f = [a[0] + u * dx, a[1] + u * dy]; return [2 * f[0] - q[0], 2 * f[1] - q[1]]; }); return R.length > 2 ? [{ id: 'fold', v: R, k: 'o', seq: 1 }] : [];
  }

  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; ctx._unit = unitOf(cleanT(P && P.text), answerText(P)) || null; } catch (e) { /* the problem as read (tests) */ }
    // circle the shapes that fit, or the kind of triangle: look at the shapes of the problem first
    if (/circle (?:all )?the|what (?:type|kind) (?:of|is)/i.test(P && P.text || '')) { try { const G = window.AwsajPoly, q = G && G.geo && G.geo(P, { pegs: true }); if (q && /^(pick|triname)$/.test(q.kind)) return q; } catch (e) { /* the board's own plan */ } }
    let p = null; try { p = planOf(S0, P); } catch (e) { p = null; }
    if (p && p.steps.some(x => /NaN|undefined|Infinity/.test(x.say))) p = null;
    ctx._gb = p;
    // the kinds that need the problem's own picture (22 Dec, round 2: grid.js, AwsajPoly.geo): lines, symmetry, polygons, equal parts, drawing on pegs
    if (!p) { const G = window.AwsajPoly; try { const q = G && G.plan && /perimeter|\barea\b/i.test(P && P.text || '') ? G.plan(P) : null; if (q) return q; } catch (e) { /* no plan */ } return (G && G.geo ? G.geo(P, { pegs: true }) : null) || (window.AwsajArr && !/triangle|circle|^\s*\d+ [×÷+−] \d+ ?[a-z]* = \d+ ?[a-z]*\s*$/i.test(P && P.text || '') ? window.AwsajArr.more(P, { look: 'tiles' }) : null); }
    const Dz = p.steps.map(x => x.D).concat(p.final ? [p.final] : []), crop = cropOf(Dz); if (crop) Dz.forEach(D => { D.crop = crop; });
    const steps = p.steps.map((x, i) => { const j = JSON.stringify(x.D), prev = i ? p.steps[i - 1].D : { n: x.D.n, bands: x.D.bands.filter(b => !b.open) };
      return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: ctx2 => animate(ctx2, prev) }; });
    return {
      kind: p.kind, steps, tr: p.tr,
      eq: done => {
        const s = ctx.s || S0, tryM = ctx.mode === 'try', fin = done || (tryM && (!!s.all || !!(s.tr && s.tr.done)));
        const h = tryM && !fin ? esc(p.tr.title) : p.eq(fin), L = h.replace(/<[^>]+>/g, '').length + (fin ? 0 : 3), k = L > 22 ? Math.max(0.6, 22 / L) : 1, kn = L > 16 ? Math.max(0.55, 16 / L) : 1;
        return `<span class="gbx-eq" style="--k:${k.toFixed(2)};--kn:${kn.toFixed(2)}">${h}</span>`;
      },
    };
  }

  /* ---------------- Try it with a plan: the class makes the shape on an empty board (s.tr) */
  const freshTr = pc => ({ bands: [], dr: null, cur: null, nid: 0, lab: {}, ar: {}, len: {}, pc: pc || 'teal', done: false, hint: '' });
  const planTry = ctx => !!(ctx._gb && ctx.mode === 'try' && !ctx.s.dm);
  const BD = ctx => planTry(ctx) ? ctx.s.tr : ctx.s;
  const keyOf = p => p.map(q => q.join(',')).sort().join(' ');
  // is the class's band the one the plan asks for? -> done, or a hint
  function checkTry(ctx) {
    const s = ctx.s, T = s.tr, p = ctx._gb; if (!p || !T || T.done) return;
    const tr = p.tr, b = T.bands[T.bands.length - 1]; if (!b) return;
    const I = shapeInfo(b.pts); T.hint = '';
    const yes = () => { T.done = true; if (tr.lens) T.len[b.id] = true; if (tr.lab) T.lab[b.id] = true; if (tr.ra) T.ra = true; if (tr.ar) T.ar[b.id] = true; ctx.toast('Yes!'); };
    if (tr.mode === 'line' || tr.mode === 'hv') {
      const dOf = x => x.pts[0][1] === x.pts[1][1] ? 'h' : x.pts[0][0] === x.pts[1][0] ? 'v' : 's';
      if (tr.mode === 'hv') { const ds = T.bands.filter(x => x.pts.length === 2).map(dOf); if (ds.includes('h') && ds.includes('v')) return yes(); T.hint = ds.includes('s') ? 'Keep it straight: across or up and down.' : ds.includes('h') ? 'Now make one that goes up and down.' : 'Now make one that goes across.'; return; }
      const d = dOf(b), L = Math.round(len(b.pts[0], b.pts[1]));
      if (d === 's') { T.hint = tr.dir === 'h' ? 'Keep it straight across.' : 'Keep it straight up and down.'; return; }
      if (d !== tr.dir) { T.hint = tr.dir === 'h' ? 'That line goes up and down. Make it go across.' : 'That line goes across. Make it go up and down.'; return; }
      if (L !== tr.len) { T.hint = `That line is ${pl(L, 'space')}. Make it ${tr.len}.`; return; }
      return yes();
    }
    if (I.n < 3) return;
    if (tr.mode === 'rect') {
      if (!(I.n === 4 && I.ra === 4 && I.p.every((q, i) => axis(I.p, i)))) { T.hint = 'Make 4 square corners: a rectangle.'; return; }
      const a = Math.round(I.lens[0]), c = Math.round(I.lens[1]), w = Math.max(a, c), h = Math.min(a, c);
      if (w !== tr.w || h !== tr.h) { T.hint = `That is ${w} by ${h}. Make it ${tr.w} by ${tr.h}.`; return; }
      return yes();
    }
    if (tr.mode === 'copy') { if (keyOf(I.p) === keyOf(corners(tr.pts))) return yes(); T.hint = 'Stretch the band around the dashed shape.'; return; }
    if (tr.mode === 'shape') {
      if (I.n !== tr.k) { T.hint = `That shape has ${pl(I.n, 'side')}. ${tr.name ? `${Cap(aOf(tr.name))} ${tr.name} has` : 'Make one with'} ${tr.k}.`; return; }
      if (tr.name && !I.names.has(tr.name)) { T.hint = tr.name === 'square' ? 'Make all 4 sides the same, with square corners.' : tr.name === 'rectangle' ? 'Make 4 square corners.' : `Try again: ${aOf(tr.name)} ${tr.name}.`; return; }
      return yes();
    }
  }
  // what Try it says: [line 1, line 2] on the card
  function tryCard(ctx) {
    const s = ctx.s, T = s.tr, tr = ctx._gb.tr;
    if (s.all || T.done) return ['Yes! ' + tr.yes, ''];
    if (tr.mode === 'hv') return ['Tap a peg, then another peg in a straight line.', ''];
    if (tr.mode === 'line') return [`Tap a peg. Then tap a peg ${tr.len} spaces ${tr.dir === 'h' ? 'across' : 'down'}.`, ''];
    if (tr.mode === 'copy') return ['Tap pegs around the dashed shape.', 'Tap the first peg to close it.'];
    return ['Tap pegs to stretch the band.', 'Tap the first peg to close it.'];
  }
  // the step card at the bottom of the picture: a hand (a tick when done), the words
  function cardSVG(card, done, y0, x = 8, w = DW - 16, f1 = 20) {
    const max = w - 66 - 12, wrap = t => { const ws = String(t).split(' '), out = []; let cur = ''; ws.forEach(wd => { if (wOf((cur + ' ' + wd).trim(), f1) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const first = card[0] ? wrap(card[0]).length : 0, L = [].concat(...card.filter(Boolean).map(wrap)), h = 24 + L.length * f1 * 1.32, tx = x + 66, y = y0;
    let g = `<path d="${RR(x, y, w, h, 12)}" fill="${C.card}" pointer-events="none"/><path d="${RR(x, y, 6, h, 3)}" fill="${C.bl}" pointer-events="none"/>`;
    const cr = 21, ccx = x + 14 + cr;
    g += `<circle cx="${f2(ccx)}" cy="${f2(y + h / 2)}" r="${cr}" fill="${C.bl}" pointer-events="none"/>`;
    g += done ? TX(ccx, y + h / 2 + 1, '✓', { sz: 24, c: '#fff' }) : handG(ccx - 4, y + h / 2 - 13, 0.21, 0, { skin: '#fff', skinD: '#D5E2F4', line: '#fff', cuff: '#FFD34D', shine: C.bl });
    let yy = y + 12;
    L.forEach((t, i) => { g += TX(tx, yy + f1 * 0.66, t, { sz: f1, a: 'start', w: 700, c: done ? C.bl : i < first ? C.ink : C.bl }); yy += f1 * 1.32; });
    return { g, h };
  }
  const pillG = (y, t, cx = DW / 2, s0 = 17) => { const sz = wOf(t, s0) > 390 ? s0 - 2 : s0, w = Math.min(430, wOf(t, sz) + 40), h = sz * 2.6; return grp('hint', `<path d="${RR(cx - w / 2, y - h / 2, w, h, h / 2)}" fill="${C.hint}" stroke="${C.hinte}" stroke-width="3"/>` + TX(cx, y, t, { sz, c: C.hintt, w: 700 })); };

  /* ---------------- the board you touch (the free board, and Try it with a plan) */
  function boardSVG(ctx) {
    const s = ctx.s, B = BD(ctx), pt = planTry(ctx), p = ctx._gb, tr = pt ? p.tr : null;
    const copy = !pt && s.copy, x0 = copy ? DW + 20 : 0, Wd = copy ? 2 * DW + 20 : DW, g = geo(s.n, x0), sp = g.sp;
    let o = '';
    if (copy) {
      const m = geo(s.n, 0);
      o += boardG(0, ' opacity=".9"') + TX(DW / 2, 452, 'Copy this', { sz: 24, c: C.mut });
      s.model.forEach(b => { o += tintG(b.pts.map(m.P), b.c); });
      for (let x = 0; x < s.n; x++) for (let y = 0; y < s.n; y++) o += pegG(m.X(x), m.Y(y), m.pr);
      s.model.forEach(b => { o += bandG(b.pts.map(m.P), b.c, { w: m.lw }); });
    }
    o += boardG(x0, ` data-board="1"${ctx.sel && ctx.sel.board ? ' stroke-dasharray="14 10"' : ''}`);
    if (tr && tr.mode === 'copy') o += `<path d="${pD(corners(tr.pts).map(g.P), true)}" fill="none" stroke="${C.mut}" stroke-width="4" stroke-dasharray="9 8" stroke-linejoin="round" pointer-events="none"/>`;
    const colOf = b => s.col['b' + b.id] || b.c, all = !!s.all && !pt, cb = curBand(B), pk = ctx.sel && ctx.sel.peg;
    // tints, squares inside (area)
    B.bands.forEach(b => { o += tintG(b.pts.map(g.P), colOf(b));
      const cn = corners(b.pts);
      if (!pt && (s.ar[b.id] || (all && s.show.includes('area'))) && cn.length >= 3) {
        const id = (ctx._gid = ctx._gid || 'gb' + Math.random().toString(36).slice(2, 8)) + 'c' + b.id; let cells = '';
        for (let x = 0; x < s.n - 1; x++) for (let y = 0; y < s.n - 1; y++) cells += `<rect x="${f2(g.X(x))}" y="${f2(g.Y(y))}" width="${f2(sp)}" height="${f2(sp)}"/>`;
        o += `<clipPath id="${id}"><polygon points="${PC.pstr(cn.map(g.P))}"/></clipPath><g class="gb-cells" clip-path="url(#${id})" style="stroke:${colOf(b)}">${cells}</g>`;
      } });
    // the pegs (the current band's corners and the draft's last peg are drawn bigger, over the bands)
    const big = new Set(); if (cb) corners(cb.pts).forEach(q => big.add(q.join(','))); if (B.dr && B.dr.length) big.add(B.dr[B.dr.length - 1].join(',')); if (pk) big.add(pk);
    for (let x = 0; x < s.n; x++) for (let y = 0; y < s.n; y++) if (!big.has(x + ',' + y)) o += pegG(g.X(x), g.Y(y), g.pr, ` class="gbx-peg" data-pv="${x},${y}" pointer-events="none"`);
    // the bands: one thick solid stroke each; a hit area to tap it
    B.bands.forEach(b => { const P = b.pts.map(g.P), c = colOf(b), sel = ctx.sel && ctx.sel.band === b.id;
      o += bandG(P, c, { w: g.lw * (sel ? 1.45 : cb === b && B.bands.length > 1 ? 1.15 : 1), a: ' class="gbx-band" pointer-events="none"' });
      o += P.length > 2 ? `<polygon class="gb-hit" points="${PC.pstr(P)}" data-band="${b.id}" fill="transparent" stroke="transparent" stroke-width="${f2(sp * 0.45)}" stroke-linejoin="round"/>` : `<line class="gb-hit" x1="${f2(P[0][0])}" y1="${f2(P[0][1])}" x2="${f2(P[1][0])}" y2="${f2(P[1][1])}" data-band="${b.id}" stroke="transparent" stroke-width="${f2(sp * 0.45)}"/>`;
      // each side, unseen until Show steps lights it (data-side: band-side)
      const cp2 = corners(b.pts).map(g.P);
      if (cp2.length >= 3) cp2.forEach((a, i) => { const q = cp2[(i + 1) % cp2.length]; o += `<line class="gb-sd" data-side="${b.id}-${i}" x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(q[0])}" y2="${f2(q[1])}" stroke="none" pointer-events="none"/>`; });
    });
    // marks: side numbers, side lengths, right angles
    B.bands.forEach(b => { const cn = corners(b.pts); if (cn.length < 3) return; const P = cn.map(g.P);
      const lens = !pt ? (s.ar[b.id] || (all && s.show.includes('perimeter'))) : !!(B.len && B.len[b.id]);
      const nums = !pt ? !lens && (s.lab[b.id] || all) : !!B.lab[b.id];
      P.forEach((a, i) => { const q = P[(i + 1) % P.length], L = len(cn[i], cn[(i + 1) % cn.length]), nr = sideN(P, i, sp), mx = (a[0] + q[0]) / 2, my = (a[1] + q[1]) / 2;
        if (lens && whole(L)) { const sz = clamp(sp * 0.48, 20, 31), d = sp * 0.62 + 4; o += `<g class="gbx-lab" pointer-events="none">${chipG(mx + nr[0] * d, my + nr[1] * d, String(Math.round(L)), i % 2 ? C.g : C.o, i % 2 ? C.ge : C.oe, { sz, h: sz * 1.55 })}</g>`; }
        else if (nums) o += `<g class="gbx-lab" pointer-events="none">${numDot(mx, my, String(i + 1), C.ot, clamp(sp * 0.36, 14, 24))}</g>`; });
      if ((!pt && (s.show.includes('angles') || all)) || (pt && B.ra)) cn.forEach((q, i) => { if (rightAt(cn, i)) o += `<g class="gbx-ra" pointer-events="none">${raG(P, i, C.ge, sp * 0.3)}</g>`; });
    });
    // the band being stretched: solid in its colour; a dashed ring on the first peg (tap it to close)
    if (B.dr && B.dr.length) {
      const P = B.dr.map(g.P), c = BAND[B.pc] ? BAND[B.pc][0] : PAL[B.bands.length % PAL.length];
      if (P.length > 1) o += bandG(P, c, { w: g.lw, closed: false, a: ' pointer-events="none"' });
      if (B.dr.length >= 3) o += `<circle class="gb-first" cx="${f2(P[0][0])}" cy="${f2(P[0][1])}" r="${f2(sp * 0.42)}" fill="none" stroke="${C.bl}" stroke-width="4" stroke-dasharray="7 7" pointer-events="none"/>`;
    }
    [...big].forEach(t => { const q = t.split(',').map(Number), last = B.dr && same(B.dr[B.dr.length - 1], q); o += pegG(g.X(q[0]), g.Y(q[1]), g.cr, ` class="gbx-peg corner" data-pv="${t}" pointer-events="none"${last || pk === t ? ` stroke="${C.bl}" stroke-width="5"` : ''}`); });
    // the hand hint (Try it, before the first tap)
    if (tr && !B.bands.length && !B.dr && !B.done && !s.all) { const q = tr.mode === 'line' && tr.dir === 'v' ? [Math.ceil((s.n - 1) / 2), 0] : [Math.min(1, s.n - 1), Math.min(1, s.n - 1)], c = g.P(q);
      o += `<circle cx="${f2(c[0])}" cy="${f2(c[1])}" r="${f2(sp * 0.5)}" fill="none" stroke="${C.bl}" stroke-width="4" stroke-dasharray="7 7" pointer-events="none"/>` + handG(c[0] + 2, c[1] + 4, clamp(sp / 105, 0.36, 0.62), -24); }
    // the taps: each peg (over everything)
    for (let x = 0; x < s.n; x++) for (let y = 0; y < s.n; y++) o += `<g data-peg="${x},${y}"><circle class="gb-phit${pk === x + ',' + y ? ' sel' : ''}" cx="${f2(g.X(x))}" cy="${f2(g.Y(y))}" r="${f2(sp * 0.42)}" fill="transparent"/></g>`;
    // the colours under the board
    const cur = B.dr ? B.pc : cb ? (NAMEC[String(colOf(cb)).toUpperCase()] || null) : B.pc;
    // a wide, short room: the colours and the card stand beside the board (the board as big as the room allows)
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, side = !copy && rm.w > 40 && rm.h > 40 && rm.w / rm.h > 1.6, SX = DW + 220;
    PALN.forEach((nm, i) => { const k = side ? 1.3 : 1, x = side ? SX + (i % 3 - 1) * 96 : x0 + DW / 2 + (i - (PALN.length - 1) / 2) * 64, y = side ? 60 + Math.floor(i / 3) * 92 : 452, on = nm === cur;
      o += `<g data-sw="${nm}" aria-label="${Cap(nm)} band">${on ? `<circle cx="${x}" cy="${y}" r="${27 * k}" fill="#fff" stroke="${C.bl}" stroke-width="5"/>` : ''}<circle cx="${x}" cy="${y}" r="${18 * k}" fill="${BAND[nm][0]}"/><circle cx="${x}" cy="${y}" r="${31 * k}" fill="transparent"/></g>`; });
    let H = side ? 432 : 490;
    if (tr) {
      const done = !!(s.all || B.done);
      if (side) { const cd = cardSVG(tryCard(ctx), done, 272, DW + 20, 400, 25); if (B.hint) o += pillG(234, B.hint, SX, 19); o += cd.g; H = Math.max(432, 272 + cd.h + 8); }
      else { const cd = cardSVG(tryCard(ctx), done, 540); if (B.hint) o += pillG(510, B.hint); o += cd.g; H = 540 + cd.h + 8; }
    }
    const Wv = side ? DW + 440 : Wd;
    return { svg: `<svg viewBox="0 0 ${Wv} ${H}" xmlns="${NS}" role="img" aria-label="Geoboard ${s.n} by ${s.n} pegs, ${B.bands.length} bands">${o}</svg>`, W: Wv, H };
  }

  /* a wide, short room (a split beside the slide): the drawing gets room at its sides (the viewBox starts left of 0, so every
     coordinate stays the same), never smaller text; a tall room keeps the drawing as it is */
  function widen(ctx, svg, w, h) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    if (!(rm.w > 40 && rm.h > 40) || rm.w / rm.h <= w / h * 1.02) return { svg, W: w };
    const W = Math.min(Math.round(h * rm.w / rm.h), Math.round(w * 2.4)), ox = Math.round((W - w) / 2);
    return { svg: svg.replace(`viewBox="0 0 ${w} ${h}"`, `viewBox="${-ox} 0 ${W} ${h}"`), W };
  }

  /* ---------------- the bands (B: the free board's state, or Try it's s.tr) */
  const bandOf = (B, id) => B.bands.find(b => b.id === id) || null;
  const curBand = B => bandOf(B, B.cur) || B.bands[0] || null;
  const colName = (ctx, b) => NAMEC[String(ctx.s.col['b' + b.id] || b.c).toUpperCase()] || 'coloured';
  function newBand(ctx, B, pts) { const id = B.nid++, c = B.pc && BAND[B.pc] ? BAND[B.pc][0] : PAL[B.bands.length % PAL.length]; B.bands.push({ id, pts, c }); B.cur = id; return id; }
  function closeDraft(ctx, B) {
    if (!B.dr || B.dr.length < 3) { ctx.toast('A shape needs at least 3 pegs'); return false; }
    const id = newBand(ctx, B, B.dr); B.dr = null; const c = counts(bandOf(B, id));
    if (B === ctx.s.tr) { checkTry(ctx); if (!B.done && !B.hint) ctx.toast(`A shape with ${c.sides} sides`); }
    else ctx.toast(c.cross ? 'Sides cross: is it still a shape?' : `A shape with ${c.sides} sides`);
  }
  // Try it, a line: 2 pegs make a line band at once
  const lineMode = (ctx, B) => { const p = ctx._gb; return B === ctx.s.tr && !!p && (p.tr.mode === 'line' || p.tr.mode === 'hv'); };
  function addPeg(ctx, B, q) {
    if (!B.dr) B.dr = [q]; else if (!same(B.dr[B.dr.length - 1], q)) B.dr.push(q); else return false;
    if (lineMode(ctx, B) && B.dr.length === 2) {
      const keep = ctx._gb.tr.mode === 'hv' ? 1 : 0; B.bands = keep ? B.bands.slice(-keep) : [];
      newBand(ctx, B, B.dr); B.dr = null; checkTry(ctx);
    }
  }
  function moveCorner(ctx, B, ref, q) { const b = bandOf(B, ref.b); if (!b || !q) return false; if (same(b.pts[ref.i], q)) return false; b.pts[ref.i] = q; B.cur = b.id; if (B === ctx.s.tr) checkTry(ctx); }
  function takeCorner(ctx, B, ref) { const b = bandOf(B, ref.b); if (!b || b.pts.length <= 3) return false; b.pts.splice(ref.i, 1); }
  function takeBand(ctx, B, id) { B.bands = B.bands.filter(b => b.id !== id); delete ctx.s.col['b' + id]; delete B.lab[id]; delete B.ar[id]; if (B.cur === id) B.cur = B.bands.length ? B.bands[0].id : null; }
  function vertexAt(B, q) { const order = [B.cur].concat(B.bands.map(b => b.id)); for (const id of order) { const b = bandOf(B, id); if (!b) continue; const i = b.pts.findIndex(p => same(p, q)); if (i >= 0) return { b: b.id, i }; } return null; }
  function pickedCorner(ctx, B) { const p = ctx.sel && ctx.sel.peg; if (!p) return null; const q = p.split(',').map(Number), r = vertexAt(B, q); return r ? { q, ref: r } : null; }
  function setSwatch(ctx, nm) {
    const s = ctx.s, B = BD(ctx); if (!BAND[nm]) return false;
    return ctx.act(() => { B.pc = nm; if (!B.dr) { const b = curBand(B); if (b) { b.c = BAND[nm][0]; delete s.col['b' + b.id]; } } });
  }

  const def = {
    key: 'geoboard', ownTry: true, title: 'Geoboard', icon: '📌', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-geoboard', fluid: 'both',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.56, ctx.s.copy ? 1080 : 880),
    init(cfg) {
      const sh = (Array.isArray(cfg.shapes) ? cfg.shapes : Array.isArray(cfg.shape) ? [cfg.shape] : []).filter(Array.isArray)
        .map(p => p.filter(q => Array.isArray(q) && q.length >= 2).map(q => [Math.max(0, int(q[0], 0)), Math.max(0, int(q[1], 0))])).filter(p => p.length >= 2);
      const far = sh.reduce((m, p) => Math.max(m, ...p.map(q => Math.max(q[0], q[1]) + 1)), 0);
      const n = clamp(Math.max(int(cfg.size, 5), far), MINN, MAXN);
      const bands = sh.map(p => p.map(q => [Math.min(q[0], n - 1), Math.min(q[1], n - 1)])).map((pts, i) => ({ id: i, pts, c: PAL[i % PAL.length] }));
      const show = (Array.isArray(cfg.show) ? cfg.show : typeof cfg.show === 'string' ? [cfg.show] : []).map(x => String(x).toLowerCase()).map(x => x === 'corners' ? 'vertices' : x === 'right angles' ? 'angles' : x).filter(x => SHOWS.includes(x));
      const copy = cfg.copy === true && bands.length > 0, u = typeof cfg.unit === 'string' ? cfg.unit : typeof cfg.units === 'string' ? cfg.units : null;
      return Object.assign({ n, bands: copy ? [] : bands, model: copy ? bands : [], copy, nid: bands.length, cur: copy || !bands.length ? null : 0, dr: null,
        show: show.length ? show : ['sides', 'vertices'], lab: {}, ar: {}, pc: null, tr: freshTr() }, u && /^[a-z]{1,6}$/i.test(u) ? { unit: u } : {});
    },
    fix(ctx) {
      const s = ctx.s; s.bands = s.bands || []; s.model = s.model || []; s.lab = s.lab || {}; s.ar = s.ar || {}; s.show = s.show || ['sides', 'vertices'];
      if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); const f = freshTr(); Object.keys(f).forEach(k => { if (s.tr[k] === undefined) s.tr[k] = f[k]; });
    },
    band: (s, id) => bandOf(s, id),
    curBand: s => curBand(s),
    hasAnswer: ctx => !!ctx._gb,
    read(ctx) {
      const s = ctx.s; if (planTry(ctx) || s.dm) return [];
      const b = curBand(s), c = b ? counts(b) : { sides: 0, vertices: 0, area: 0, perimeter: 0, angles: 0, whole: true };
      const L = { sides: 'Sides', vertices: 'Vertices', area: 'Area (squares)', perimeter: `Perimeter (${ctx._unit || s.unit || 'units'})`, angles: 'Right angles' };
      return s.show.map(k => {
        if (k === 'area') return { k, label: L[k], val: areaTxt(c.area), html: areaHTML(c.area) };
        if (k === 'perimeter') return { k, label: L[k], val: c.whole ? String(Math.round(c.perimeter)) : 'about ' + fmt(Math.round(c.perimeter * 10) / 10) };
        return { k, label: L[k], val: String(c[k]) };
      });
    },
    resize(ctx, v) { const s = ctx.s; if (!Number.isInteger(v) || v < MINN || v > MAXN) return false; if (s.bands.concat(s.model).some(b => b.pts.some(q => q[0] >= v || q[1] >= v)) || (s.dr && s.dr.some(q => q[0] >= v || q[1] >= v))) return false; s.n = v; },
    note(ctx) {
      const s = ctx.s; if (planTry(ctx) || s.dm) return '';
      const b = curBand(s);
      if (ctx.sel && ctx.sel.peg) return 'Tap a peg to move the corner there.';
      if (s.dr) return s.dr.length >= 3 ? 'Tap the first peg to close the shape.' : 'Tap the next peg.';
      if (!b) return s.copy ? 'Copy the shape: tap pegs to stretch a band.' : 'Tap pegs to stretch a band. Tap the first peg to close it.';
      const c = counts(b);
      return (s.bands.length > 1 ? `Counting the ${esc(colName(ctx, b))} band.` : '') + (c.cross ? ' <b class="pc-warn">Sides cross</b>' : '');
    },
    summary(ctx) {
      const s = ctx.s, p = ctx._gb, T = s.tr;
      return { n: s.n, bands: s.bands.map(b => Object.assign({ pts: b.pts }, counts(b))), draft: s.dr, copy: s.copy, cur: s.cur, coloured: Object.keys(s.col).length, ink: s.ink.length,
        kind: p ? p.kind : null, demo: !!s.dm, plan: !!p, tr: p ? p.tr : null, tryBands: T.bands.map(b => ({ pts: b.pts, c: b.c })), tryDraft: T.dr, done: T.done, hint: T.hint, pc: (planTry(ctx) ? T : s).pc };
    },
    W: s => s.copy ? 2 * DW + 20 : DW,
    X0: s => s.copy ? DW + 20 : 0,
    pegXY(s, q, x0) { return geo(s.n, x0 == null ? (s.copy ? DW + 20 : 0) : x0).P(q); },
    draw(ctx) {
      const s = ctx.s;
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.D && window.AwsajArr && window.AwsajArr.draw(ctx, 'Geoboard')) { ctx._dmSvg = null; ctx.minFs = 0; return; }
      if (s.dm || (planTry(ctx) && s.all && ctx._gb.final)) {
        const D = s.dm || ctx._gb.final, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, side = rm.w > 40 && rm.h > 40 && rm.w / rm.h > 1.6;
        const dm = dimsOf(D, side), wv = widen(ctx, showSVG(D, side), dm.W, dm.H);
        if (ctx._dmSvg !== wv.svg || !ctx.svg()) { ctx.v.box.innerHTML = wv.svg; ctx._dmSvg = wv.svg; }
        ctx.minFs = wv.W > DW ? 0 : 20; size(ctx, wv.W, dm.H); return;
      }
      ctx._dmSvg = null;
      const r = boardSVG(ctx), wv = widen(ctx, r.svg, r.W, r.H);
      ctx.v.box.innerHTML = wv.svg;
      ctx.minFs = wv.W > DW ? 0 : 20; size(ctx, wv.W, r.H);
    },
    pegAt(s, p) { const g = geo(s.n, s.copy ? DW + 20 : 0), x = Math.round((p[0] - g.X(0)) / g.sp), y = Math.round((p[1] - g.Y(0)) / g.sp); if (x < 0 || y < 0 || x >= s.n || y >= s.n) return null; const c = g.P([x, y]); return Math.hypot(c[0] - p[0], c[1] - p[1]) <= g.sp * 0.5 ? [x, y] : null; },
    parts: '[data-band], [data-peg], [data-sw]',
    partLabel(ctx, el) { if (el.dataset.sw) return `${Cap(el.dataset.sw)} band`; if (el.dataset.peg) { const [x, y] = el.dataset.peg.split(','); return `Peg ${+x + 1} across, ${+y + 1} down`; } const b = bandOf(BD(ctx), +el.dataset.band); return b ? `The ${colName(ctx, b)} band, ${counts(b).sides} sides` : 'A band'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-band]'); return c ? 'b' + c.dataset.band : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^b\d+$/.test(id) || !bandOf(ctx.s, +id.slice(1))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    pickedCorner(ctx) { return pickedCorner(ctx, BD(ctx)); },
    controls(ctx) {
      const s = ctx.s;
      if (s.dm) return [];
      if (planTry(ctx)) {
        const T = s.tr, ln = ctx._gb.tr.mode === 'line' || ctx._gb.tr.mode === 'hv';
        const blank = !T.bands.length && !T.dr && !T.done && !T.hint;
        return [
          T.dr && T.dr.length >= 3 && !ln ? { t: 'btn', k: 'close', label: 'Close the shape', html: 'Close', ic: 'check', pri: true, run: () => closeDraft(ctx, T) } : null,
          { t: 'btn', k: 'back', label: 'Take back the last peg', html: 'Back', ic: 'undo', dis: (!T.dr && !T.bands.length) || T.done || !!s.all, why: T.done ? 'Clear starts again' : 'No band yet',
            run: () => { T.hint = ''; if (T.dr) { T.dr.pop(); if (!T.dr.length) T.dr = null; return; } const b = T.bands.pop(); if (!b) return false; T.dr = b.pts.length > 2 ? b.pts.slice() : [b.pts[0]]; } },
          { t: 'btn', k: 'clear', label: 'Clear: start Try it again', ic: 'trash', opt: true, dis: blank, why: 'Nothing to clear yet', run: () => { s.tr = freshTr(T.pc); ctx.sel = null; } },
        ];
      }
      const b = curBand(s), pc = pickedCorner(ctx, s), id = b ? b.id : -1;
      const vis = s.dr ? [
        { t: 'btn', k: 'close', label: 'Close the shape', html: 'Close', ic: 'check', pri: true, dis: s.dr.length < 3, why: 'A shape needs at least 3 pegs', run: () => closeDraft(ctx, s) },
        { t: 'btn', k: 'back', label: 'Take back the last peg', html: 'Back', ic: 'undo', run: () => { s.dr.pop(); if (!s.dr.length) s.dr = null; } },
      ] : pc ? [
        { t: 'btn', k: 'takec', label: 'Take this corner out', html: 'Take out', ic: 'minus', dis: bandOf(s, pc.ref.b).pts.length <= 3, why: 'A shape needs at least 3 corners',
          run: () => { takeCorner(ctx, s, pc.ref); ctx.sel = null; } },
        { t: 'btn', k: 'start', label: 'Start a new band here', html: 'New band', ic: 'plus', run: () => { s.dr = [pc.q]; ctx.sel = null; } },
      ] : !b ? [] : [
        { t: 'btn', k: 'count', label: s.lab[id] ? 'Hide the side numbers' : 'Count the sides', html: 'Count sides', ic: 'tap', on: !!s.lab[id], dis: !b, why: 'Stretch a band first',
          run: () => { s.cur = id; s.lab[id] = !s.lab[id]; if (s.lab[id]) { s.rev.sides = true; s.rev.vertices = true; } } },
        { t: 'btn', k: 'area', label: s.ar[id] ? 'Hide the squares' : 'Area and perimeter: the squares inside and each side\'s length', html: 'Squares', ic: 'split', on: !!s.ar[id], dis: !b, why: 'Stretch a band first',
          run: () => { s.cur = id; s.ar[id] = !s.ar[id]; if (s.ar[id]) ['area', 'perimeter'].forEach(k => { if (!s.show.includes(k)) s.show.push(k); }); } },
      ];
      return vis.concat([
        { t: 'step', k: 'size', label: 'Pegs on each side', val: s.n, min: MINN, max: MAXN, opt: true,
          inc: () => this.resize(ctx, s.n + 1), dec: () => { if (this.resize(ctx, s.n - 1) === false) { ctx.toast('A band is in the way'); return false; } } },
        s.dr ? { t: 'btn', k: 'drop', label: 'Throw this band away', ic: 'trash', opt: true, run: () => { s.dr = null; } } : null,
        { t: 'btn', k: 'take', label: 'Take the band off', ic: 'minus', opt: true, dis: !b, why: 'There are no bands', run: () => { takeBand(ctx, s, id); ctx.sel = null; } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !s.bands.length && !s.dr, why: 'The board is empty',
          run: () => { s.bands = []; s.dr = null; s.col = {}; s.lab = {}; s.ar = {}; s.cur = null; ctx.sel = null; } },
      ]);
    },
    // what the model shows (tools_touch_test): the readings on show, the numbers on the band's sides, the board's size
    shows(ctx) {
      const s = ctx.s, out = [String(s.n)];
      def.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      s.bands.forEach(b => { const n = corners(b.pts).length; if (n < 3) return;
        if (s.ar[b.id] || (s.all && s.show.includes('perimeter'))) corners(b.pts).forEach((p, i, a) => { const L = len(p, a[(i + 1) % n]); if (whole(L)) out.push(String(Math.round(L))); });
        else if (s.lab[b.id] || s.all) for (let i = 1; i <= n; i++) out.push(String(i)); });
      return out;
    },
    // a count that is the problem's answer: its reading is there (a "?"), so Show answer shows it
    hideAnswer(cfg, A) {
      const sh = (Array.isArray(cfg.shapes) ? cfg.shapes : Array.isArray(cfg.shape) ? [cfg.shape] : []).filter(p => Array.isArray(p) && p.length >= 3 && p.every(Array.isArray));
      if (!sh.length || cfg.copy === true) return cfg;
      const c = counts({ pts: sh[0].map(q => [int(q[0], 0), int(q[1], 0)]) }), show = (Array.isArray(cfg.show) ? cfg.show : cfg.show ? [cfg.show] : []).slice();
      const add = k => { if (!show.includes(k)) show.push(k); };
      if (A.hit(c.sides)) { add('sides'); if (!show.includes('vertices') && !cfg.show) add('vertices'); }
      if (A.hit(c.area)) add('area'); if (c.whole && A.hit(Math.round(c.perimeter))) add('perimeter'); if (c.angles && A.hit(c.angles)) add('angles');
      if (show.length) cfg.show = show;
      return cfg;
    },
    // Show steps of the free board (no Show me plan): one side a step, the corners, then the right angles, the squares inside
    // and the side lengths when they are asked; the last step is the answer
    steps(ctx) {
      if (ctx._gb) return [];
      const s = ctx.s, b = curBand(s); if (!b) return [];
      const c = counts(b), id = b.id; if (c.sides < 3) return [];
      const cn = corners(b.pts), out = [], per = c.sides > 7 ? 2 : 1, SD = i => `[data-side="${id}-${i}"]`, PV = q => `.gbx-peg[data-pv="${q[0]},${q[1]}"]`;
      for (let i = 0; i < c.sides; i += per) {
        const is = Array.from({ length: Math.min(per, c.sides - i) }, (_, k) => i + k), to = i + is.length;
        out.push({ say: to === 1 ? 'Side 1.' : `${is.length > 1 ? `Sides ${i + 1} and ${to}` : `Side ${to}`}. ${pl(to, 'side')} ${to === c.sides ? 'in all' : 'so far'}.`, hi: is.map(SD), run: S => { S.cur = id; S.lab[id] = true; if (to === c.sides) S.rev.sides = true; } });
      }
      out.push({ say: `${pl(c.vertices, 'corner')}. ${pl(c.sides, 'side')} and ${pl(c.vertices, 'corner')}.`, hi: cn.map(PV), run: S => { S.rev.vertices = true; } });
      if (s.show.includes('angles')) out.push({ say: c.angles ? `${pl(c.angles, 'right angle')}.` : 'There are no right angles.', hi: c.angles ? '.gbx-ra' : cn.map(PV), run: S => { S.rev.angles = true; } });
      if (s.show.includes('area')) out.push({ say: `Count the squares inside: ${areaTxt(c.area)}.`, hi: '.gb-cells', run: S => { S.ar[id] = true; S.lab[id] = false; S.rev.area = true; } });
      if (s.show.includes('perimeter')) {
        const ls = cn.map((q, i) => len(q, cn[(i + 1) % cn.length])), u = ctx._unit || s.unit || 'units';
        out.push({ say: c.whole ? `${ls.map(l => Math.round(l)).join(' + ')} = ${Math.round(c.perimeter)}. The perimeter is ${Math.round(c.perimeter)} ${u}.` : 'Some sides slant: they are longer than 1 space each.', hi: cn.map((q, i) => SD(i)), run: S => { S.ar[id] = true; S.lab[id] = false; S.rev.perimeter = true; } });
      }
      return out;
    },
    // a tap acts at once (no pop-up): pegs stretch a band; a corner is picked, then a peg moves it there; a band is picked
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s; if (s.dm || (ctx.mode === 'show' && ctx.dplan)) return;
      const pt = planTry(ctx), B = BD(ctx);
      const sw = el.closest && el.closest('[data-sw]'); if (sw) return setSwatch(ctx, sw.dataset.sw);
      if (pt && (B.done || s.all)) return;
      const pg = el.closest && el.closest('[data-peg]'), bd = el.closest && el.closest('[data-band]');
      if (pg) {
        const q = pg.dataset.peg.split(',').map(Number), pc = pickedCorner(ctx, B);
        if (pt) B.hint = B.hint && B.dr ? B.hint : B.hint;
        if (B.dr) {
          if (B.dr.length >= 3 && same(B.dr[0], q)) return ctx.act(() => closeDraft(ctx, B));
          if (same(B.dr[B.dr.length - 1], q)) return ctx.act(() => { B.dr.pop(); if (!B.dr.length) B.dr = null; });
          return ctx.act(() => { if (pt) B.hint = ''; return addPeg(ctx, B, q); });
        }
        if (pc) { if (same(pc.q, q)) { ctx.sel = null; return ctx.draw(); } ctx.sel = null; return ctx.act(() => moveCorner(ctx, B, pc.ref, q)); }
        const r = lineMode(ctx, B) ? null : vertexAt(B, q);
        if (r) { B.cur = r.b; ctx.sel = { peg: q.join(',') }; return ctx.draw(); }
        ctx.sel = null; return ctx.act(() => { if (pt) B.hint = ''; return addPeg(ctx, B, q); });
      }
      if (bd) { const id = +bd.dataset.band; B.cur = id; ctx.sel = ctx.sel && ctx.sel.band === id ? null : { band: id }; return ctx.draw(); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const { v } = ctx;
      const pre = (a, b) => { const svg = ctx.svg(); if (!svg) return; let l = svg.querySelector('.gb-pre'); if (!l) { l = document.createElementNS(NS, 'line'); l.setAttribute('class', 'gb-pre'); svg.appendChild(l); }
        l.setAttribute('x1', a[0]); l.setAttribute('y1', a[1]); l.setAttribute('x2', b[0]); l.setAttribute('y2', b[1]); };
      W1.gestures(ctx, {
        grab: el => { const s = ctx.s; if (s.dm || (ctx.mode === 'show' && ctx.dplan)) return null; const B = BD(ctx); if (planTry(ctx) && (B.done || s.all)) return null;
          const pg = el.closest && el.closest('[data-peg]'); if (!pg) return null; const q = pg.dataset.peg.split(',').map(Number);
          if (B.dr && same(B.dr[B.dr.length - 1], q)) return { peg: q }; const r = lineMode(ctx, B) ? null : vertexAt(B, q); return r ? { v: r, q } : { peg: q }; },
        over: (ref, p) => { const s = ctx.s, q = this.pegAt(s, p), from = this.pegXY(s, ref.v ? ref.q : ref.peg); pre(from, q ? this.pegXY(s, q) : p);
          v.box.querySelectorAll('.gb-phit.tgt').forEach(e => e.classList.remove('tgt'));
          if (q) { const e = v.box.querySelector(`[data-peg="${q.join(',')}"] .gb-phit`); if (e) e.classList.add('tgt'); }
          return q && !same(q, ref.v ? ref.q : ref.peg) ? { text: ref.v ? 'Move the corner here' : 'Stretch the band here', go: true } : { text: ref.v ? 'Drop it on a peg' : 'Stretch to a peg' }; },
        drop: (ref, p) => { const s = ctx.s, B = BD(ctx), q = this.pegAt(s, p); if (!q) return ctx.draw();
          if (ref.v) return ctx.act(() => moveCorner(ctx, B, ref.v, q));
          if (same(q, ref.peg)) return ctx.draw();
          ctx.act(() => { if (B === s.tr) B.hint = '';
            if (B.dr && same(B.dr[B.dr.length - 1], ref.peg)) { if (B.dr.length >= 3 && same(B.dr[0], q)) return closeDraft(ctx, B); return addPeg(ctx, B, q); }
            B.dr = [ref.peg]; return addPeg(ctx, B, q); }); },
        noRing: () => true,
      });
    },
    // the pegs to tap, in order, for Try it with a plan (tests)
    tryTarget(ctx) {
      const p = ctx._gb; if (!p) return null; const tr = p.tr, n = ctx.s.n;
      if (tr.mode === 'line') { const mid = Math.ceil((n - 1) / 2); return tr.dir === 'h' ? [[0, mid], [tr.len, mid]] : [[mid, 0], [mid, tr.len]]; }
      if (tr.mode === 'hv') return [[0, 0], [2, 0], [n - 1, 1], [n - 1, 3]];
      if (tr.mode === 'rect') return [[0, 0], [tr.w, 0], [tr.w, tr.h], [0, tr.h], [0, 0]];
      const c = corners(tr.pts || p.R.p); return c.concat([c[0]]);
    },
    pegC(ctx, q) { return P2S(ctx, ...this.pegXY(ctx.s, q)); },
    firstCorner(ctx) { const b = curBand(BD(ctx)); return b ? b.pts[0] : [1, 1]; },
    help: [
      { demo: 'tap', say: 'Tap pegs one after another to stretch a band.', show: ctx => ({ pts: [def.pegC(ctx, [0, ctx.s.n - 1]), def.pegC(ctx, [2, ctx.s.n - 1]), def.pegC(ctx, [2, ctx.s.n - 3])] }) },
      { demo: 'tap', say: 'Tap the first peg again to close the shape.', show: ctx => ({ tap: true, pts: [def.pegC(ctx, [0, ctx.s.n - 1])] }) },
      { demo: 'tap', say: 'Tap a colour under the board to colour the band.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-sw]') || def.pegC(ctx, [0, 0])] }) },
      { demo: 'drag', say: 'Drag a corner to another peg. Watch the shape change.', show: ctx => { const q = def.firstCorner(ctx); return { pts: [def.pegC(ctx, q), def.pegC(ctx, [Math.min(ctx.s.n - 1, q[0] + 1), q[1]])] }; } },
      { demo: 'field', say: 'Show me counts the sides, the corners or each space along the edge, one step at a time.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['"Make a square, 3 pegs by 3 pegs." Then ask how many sides.',
      'Counting pegs is not the side length: 4 pegs in a row make a side 3 spaces long. Count the jumps.',
      'Move one corner: is it still a square? A turned square is still a square.',
      'Several bands: each has its own colour. Tap a colour under the board.',
      'The gear has Pegs on each side, Take the band off and Clear.'],
    coach: [
      { at: ctx => { const g = geo(ctx.s.n, ctx.s.copy ? DW + 20 : 0); return R2S(ctx, g.X(0) - 40, g.Y(ctx.s.n - 1) - 40, 80, 80); }, say: 'Tap pegs one after another to stretch a band.', side: 'right' },
      { at: ctx => { const b = curBand(BD(ctx)); if (!b) return null; const p = def.pegXY(ctx.s, b.pts[0]); return R2S(ctx, p[0] - 40, p[1] - 40, 80, 80); }, say: 'Drag a corner to another peg.', side: 'right' },
      HELPBTN],
    counts, corners, shapeInfo, readProb, planOf,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    geoboard: ['📌 Geoboard', c => TK.open('geoboard', c)],
  });
})();
