/* Symmetry: the drawings and the shape geometry (tools audit 18 Dec; Tim approved the mockup "Build it as shown"). Approved
   mockup: mockups/symmetry_mock.html (panels A1, A-G), 36-symmetry-rebuild-before-after.png. The mockup's draw functions are
   here as they were: big clip-art shapes (a flat bright fill, a darker band bottom-right, a white shine near the top-left
   corner, a thick dark outline, a soft shadow), a thick dashed mirror line with a light halo, the fold result (a match: the
   half green; no match: the part that sticks out solid orange, the gap orange stripes), round tick / cross badges, numbered
   dots, chips, a readout bubble, arrows whose heads follow the curve, the grid with clip-art squares, the hand.
   window.AwsajSymArt is used by tk/symmetry.js. Every draw function returns an SVG string. Clip and pattern ids come from a
   counter that restarts with each picture (A.ids()), so the same picture draws the same text (Show me compares a step's parts
   with the step before: only what changed animates).
   Geometry: shape(name, box) -> { pts, circ? } (a circle or an oval keeps a 72-point outline for the folds), lineOf(spec),
   refl (a point across a line), clipSide (the part of a polygon on one side of a line), isSym (does a fold on this line
   land the shape on itself: the reflected corners are the corners), cands (the lines to try: through the middle and each
   corner or side middle, and up-down / side to side) and kindOf (up-down, side to side, corner to corner ...). */
(function () {
  'use strict';
  const OL = '#2B211B', LW = 5;
  const C = { ink: '#1A1614', mut: '#6B6158', bl: '#1857b8', bk: '#0D47A1', o: '#FFD8B5', oe: '#E07A1F', ot: '#7A3A00', g: '#CDEEDB', ge: '#1E8A4C', gt: '#0E5A2E',
    gnf: '#7ED69B', gnd: '#1E8A4C', orf: '#FFB061', ord: '#C8620F', y: '#fde68a', ye: '#d4a514', paper: '#F6F3EC', hint: '#FFF4DC', hinte: '#E8D2A8', hintt: '#5A3D00', glow: '#9CC4FF', glowO: '#FFC999' };
  const COL = {
    yellow: { f: '#FFD23F', d: '#F2A60C', b: '#FFF1B8', back: '#FFE989', backd: '#F2C230' },
    pink: { f: '#FF8FB1', d: '#E0577F', b: '#FFD6E3', back: '#FFC2D4', backd: '#F08AA8' },
    blue: { f: '#6FB7FF', d: '#3B86D6', b: '#D3E8FF', back: '#BFDDFF', backd: '#86B8EA' },
    purple: { f: '#B892F0', d: '#8A62C9', b: '#E6D9FA', back: '#DCC8F7', backd: '#B596E0' },
    teal: { f: '#5ED3C0', d: '#2EA593', b: '#CDF3EC', back: '#B5EDE3', backd: '#7FD1C3' },
    green: { f: '#7ED69B', d: '#3FA765', b: '#D6F3DF', back: '#C3EDD0', backd: '#8FD3A6' },
    orange: { f: '#FFB061', d: '#E07A1F', b: '#FFE2C2', back: '#FFD6AD', backd: '#F2A866' } };
  let _u = 0, _p = 's';
  const ids = p => { _u = 0; _p = p || 's'; };
  const uid = k => `${_p}${k}${++_u}`;
  const f2 = n => +(+n).toFixed(2);
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const G = (x, y, s, inner, rot = 0) => `<g transform="translate(${f2(x)} ${f2(y)})${rot ? ` rotate(${rot})` : ''} scale(${s})">${inner}</g>`;
  const SK = (s, w = LW, c = OL) => `stroke="${c}" stroke-width="${f2(w / s)}" stroke-linejoin="round" stroke-linecap="round"`;
  const RR = (x, y, w, h, r) => `M${f2(x + r)} ${f2(y)}H${f2(x + w - r)}A${r} ${r} 0 0 1 ${f2(x + w)} ${f2(y + r)}V${f2(y + h - r)}A${r} ${r} 0 0 1 ${f2(x + w - r)} ${f2(y + h)}H${f2(x + r)}A${r} ${r} 0 0 1 ${f2(x)} ${f2(y + h - r)}V${f2(y + r)}A${r} ${r} 0 0 1 ${f2(x + r)} ${f2(y)}Z`;
  const TX = (x, y, t, { c = C.ink, sz = 22, w = 800, a = 'middle', halo = false } = {}) => `<text class="sy-t" x="${f2(x)}" y="${f2(y)}" text-anchor="${a}" dominant-baseline="central" font-size="${sz}" font-weight="${w}" fill="${c}"${halo ? ` stroke="${halo === true ? C.paper : halo}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"` : ''}>${esc(t)}</text>`;
  // the width of a text (Lexend, weight 800) in drawing units
  const wOf = (t, sz) => [...String(t)].reduce((a, ch) => a + (/[ .,:]/.test(ch) ? 0.3 : /[0-9]/.test(ch) ? 0.62 : /[A-Z]/.test(ch) ? 0.7 : /[mw]/.test(ch) ? 0.88 : /[il]/.test(ch) ? 0.3 : 0.56), 0) * sz;

  /* an arrow with a head that follows the curve. bend > 0 curves to the left of travel */
  function arrow(x1, y1, x2, y2, { c = C.bl, w = 6, bend = 0, head = 20, halo = true } = {}) {
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1, nx = dy / L, ny = -dx / L;
    const cx = (x1 + x2) / 2 + nx * bend, cy = (y1 + y2) / 2 + ny * bend;
    let ux = x2 - cx, uy = y2 - cy; const ul = Math.hypot(ux, uy) || 1; ux /= ul; uy /= ul;
    const bx = x2 - ux * head, by = y2 - uy * head, px = -uy, py = ux, hw = head * 0.62;
    const ex = x2 - ux * head * 0.6, ey = y2 - uy * head * 0.6;
    const d = `M${f2(x1)} ${f2(y1)}Q${f2(cx)} ${f2(cy)} ${f2(ex)} ${f2(ey)}`;
    const h = `M${f2(x2)} ${f2(y2)}L${f2(bx + px * hw)} ${f2(by + py * hw)}L${f2(bx - px * hw)} ${f2(by - py * hw)}Z`;
    let o = '';
    if (halo) o += `<path d="${d}" fill="none" stroke="${C.paper}" stroke-width="${w + 7}" stroke-linecap="round"/><path d="${h}" fill="${C.paper}" stroke="${C.paper}" stroke-width="8" stroke-linejoin="round"/>`;
    o += `<path class="sy-arc" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
    o += `<path class="sy-head" d="${h}" fill="${c}" stroke="${c}" stroke-width="3" stroke-linejoin="round"/>`;
    return o;
  }
  /* a readout bubble (the answer, blue) */
  function readout(x, y, txt, { c = C.bl, w = 0, h = 54, sz = 30 } = {}) {
    const ww = w || Math.max(92, wOf(txt, sz) + 34);
    return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, 14)}" fill="#fff" stroke="${c}" stroke-width="4"/>` + TX(x, y + 1, txt, { c, sz });
  }
  /* a chip label */
  function chip(x, y, txt, fill, edge, { w = 0, sz = 21, c = C.ink, h = 38 } = {}) {
    const ww = w || wOf(txt, sz) + 26;
    return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, h / 2)}" fill="${fill}" stroke="${edge}" stroke-width="3"/>` + TX(x, y + 1, txt, { sz, c });
  }
  /* the hand (Try it: where to tap) */
  function hand(x, y, s = 1, rot = 0, { skin = '#FFDDBF', skinD = '#F2C29C', line = OL, cuff = '#F6B26B', shine = '#fff' } = {}) {
    const K = (w = LW) => SK(s, w, line);
    const hd = 'M-11 11A11 11 0 0 1 11 11V48C11 38 29 36 30 47C30 40 45 40 46 51C46 46 57 48 57 58V88Q55 106 38 108H6Q-9 106 -11 94V88Q-30 86 -36 68Q-40 54 -29 54Q-20 55 -11 66Z';
    const id = uid('h');
    let o = `<path d="${RR(-10, 104, 60, 18, 5)}" fill="${cuff}" ${K(4)}/>`;
    o += `<clipPath id="${id}"><path d="${hd}"/></clipPath><path d="${hd}" fill="${skin}"/><g clip-path="url(#${id})"><path d="M30 60Q44 58 60 62V112H30Z" fill="${skinD}"/></g><path d="${hd}" fill="none" ${K()}/>`;
    o += `<path d="M11 48V66M30 47V62M46 51V63M-11 66Q-4 74 2 86" fill="none" ${K(3)}/>`;
    o += `<path d="M-5 16Q-4 9 2 8" fill="none" stroke="${shine}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`;
    return G(x, y, s, o, rot);
  }
  /* round badges */
  const tick = (x, y, r = 26) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${C.gnd}" stroke="#fff" stroke-width="5"/><path d="M${f2(x - r * 0.45)} ${f2(y + r * 0.02)}L${f2(x - r * 0.1)} ${f2(y + r * 0.36)}L${f2(x + r * 0.48)} ${f2(y - r * 0.34)}" fill="none" stroke="#fff" stroke-width="${f2(r * 0.26)}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const cross = (x, y, r = 26) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${C.ord}" stroke="#fff" stroke-width="5"/><path d="M${f2(x - r * 0.36)} ${f2(y - r * 0.36)}L${f2(x + r * 0.36)} ${f2(y + r * 0.36)}M${f2(x + r * 0.36)} ${f2(y - r * 0.36)}L${f2(x - r * 0.36)} ${f2(y + r * 0.36)}" stroke="#fff" stroke-width="${f2(r * 0.26)}" stroke-linecap="round"/>`;
  const numDot = (x, y, n, fill = C.gnd, r = 19) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${fill}" stroke="#fff" stroke-width="4"/>` + TX(x, y + 1, n, { sz: r * 1.15, c: '#fff' });

  /* ---------- geometry ---------- */
  const P = pts => 'M' + pts.map(p => f2(p[0]) + ' ' + f2(p[1])).join('L') + 'Z';
  const cen = pts => { let x = 0, y = 0; pts.forEach(p => { x += p[0]; y += p[1]; }); return [x / pts.length, y / pts.length]; };
  const bbox = pts => { const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]); return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) }; };
  // a point across the line through A and B
  function refl([x, y], [ax, ay], [bx, by]) { const dx = bx - ax, dy = by - ay, L = dx * dx + dy * dy, t = ((x - ax) * dx + (y - ay) * dy) / L, px = ax + t * dx, py = ay + t * dy; return [2 * px - x, 2 * py - y]; }
  // a point part way through a fold: k = 1 where it is, 0 on the line, −1 folded over
  function foldPt([x, y], [ax, ay], [bx, by], k) { const dx = bx - ax, dy = by - ay, L = dx * dx + dy * dy, t = ((x - ax) * dx + (y - ay) * dy) / L, px = ax + t * dx, py = ay + t * dy; return [px + (x - px) * k, py + (y - py) * k]; }
  const side = (p, A, B) => (B[0] - A[0]) * (p[1] - A[1]) - (B[1] - A[1]) * (p[0] - A[0]);
  // the part of a polygon on one side of the line AB (sd = +1 or −1)
  function clipSide(pts, A, B, sd) {
    const f = p => sd * side(p, A, B), o = [];
    for (let i = 0; i < pts.length; i++) {
      const p = pts[i], q = pts[(i + 1) % pts.length], fp = f(p), fq = f(q);
      if (fp >= 0) o.push(p);
      if ((fp >= 0) !== (fq >= 0)) { const t = fp / (fp - fq); o.push([p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])]); }
    }
    return o;
  }
  const area = pts => { let a = 0; for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; a += p[0] * q[1] - q[0] * p[1]; } return Math.abs(a / 2); };
  const inside = (pt, pts) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const a = pts[i], b = pts[j]; if (((a[1] > pt[1]) !== (b[1] > pt[1])) && pt[0] < (b[0] - a[0]) * (pt[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; };
  const regPoly = (cx, cy, r, n, rot = -90) => Array.from({ length: n }, (_, i) => { const a = (rot + i * 360 / n) * Math.PI / 180; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });

  /* the shapes, in a unit box (y down), with a colour each. A name the tool does not know: null */
  const ALIAS = { 'regular pentagon': 'pentagon', 'regular hexagon': 'hexagon', 'regular octagon': 'octagon', 'isosceles triangle': 'triangle', 'isosceles trapezoid': 'trapezoid', 'equilateral triangle': 'equilateral', 'regular triangle': 'equilateral', 'scalene right triangle': 'right triangle', 'right-angled triangle': 'right triangle', 'right angled triangle': 'right triangle', diamond: 'rhombus', ellipse: 'oval', 'arrow right': 'arrow' };
  const UNIT = {
    square: { pts: [[0, 0], [1, 0], [1, 1], [0, 1]], col: 'blue', reg: 4 },
    rectangle: { pts: [[0, 0], [1.67, 0], [1.67, 1], [0, 1]], col: 'blue' },
    pentagon: { pts: regPoly(0, 0, 1, 5, -90), col: 'purple', reg: 5 },
    hexagon: { pts: regPoly(0, 0, 1, 6, 0), col: 'yellow', reg: 6 },
    octagon: { pts: regPoly(0, 0, 1, 8, 22.5), col: 'teal', reg: 8 },
    equilateral: { pts: regPoly(0, 0, 1, 3, -90), col: 'teal', reg: 3 },
    triangle: { pts: [[0.5, 0], [1, 1.25], [0, 1.25]], col: 'teal' },
    'right triangle': { pts: [[0, 0], [0, 1.45], [1, 1.45]], col: 'purple' },
    kite: { pts: [[0.5, 0], [1, 0.38], [0.5, 1.3], [0, 0.38]], col: 'teal' },
    trapezoid: { pts: [[0.24, 0], [0.76, 0], [1, 0.62], [0, 0.62]], col: 'purple' },
    parallelogram: { pts: [[0.29, 0], [1.29, 0], [1, 0.77], [0, 0.77]], col: 'pink' },
    rhombus: { pts: [[0.31, 0], [0.62, 0.5], [0.31, 1], [0, 0.5]], col: 'yellow' },
    arrow: { pts: [[0, 0.3], [0.62, 0.3], [0.62, 0], [1.1, 0.5], [0.62, 1], [0.62, 0.7], [0, 0.7]], col: 'blue' },
    circle: { circ: [0, 0, 1, 1], col: 'purple' },
    oval: { circ: [0, 0, 1.35, 1], col: 'pink' },
  };
  const NAMES = Object.keys(UNIT);
  const canon = n => { const t = String(n || '').toLowerCase().trim().replace(/\s+/g, ' '); return UNIT[t] ? t : ALIAS[t] && UNIT[ALIAS[t]] ? ALIAS[t] : null; };
  // the shape fitted in a box { cx, cy, w, h }: { name, pts, circ: [cx, cy, rx, ry] | null, col, reg }
  function shape(name, box) {
    const k = canon(name); if (!k) return null;
    const U = UNIT[k];
    if (U.circ) {
      const [, , rx, ry] = U.circ, s = Math.min(box.w / (2 * rx), box.h / (2 * ry)), R = [rx * s, ry * s];
      const pts = Array.from({ length: 72 }, (_, i) => { const a = i * 5 * Math.PI / 180; return [box.cx + R[0] * Math.cos(a), box.cy + R[1] * Math.sin(a)]; });
      return { name: k, pts, circ: [box.cx, box.cy, R[0], R[1]], col: U.col, reg: 0 };
    }
    const b = bbox(U.pts), uw = b.x1 - b.x0, uh = b.y1 - b.y0, s = Math.min(box.w / uw, box.h / uh);
    const pts = U.pts.map(([x, y]) => [box.cx + (x - (b.x0 + uw / 2)) * s, box.cy + (y - (b.y0 + uh / 2)) * s]);
    return { name: k, pts, circ: null, col: U.col, reg: U.reg || 0 };
  }
  const near = (a, b, tol) => Math.hypot(a[0] - b[0], a[1] - b[1]) < tol;
  // does a fold on the line A-B land the shape on itself? (every corner lands on a corner; a circle: the line goes through its middle)
  function isSym(S, A, B) {
    const bb = bbox(S.pts), tol = Math.max(bb.x1 - bb.x0, bb.y1 - bb.y0) * 0.012;
    if (S.circ) {
      const c = [S.circ[0], S.circ[1]], d = Math.abs(side(c, A, B)) / Math.hypot(B[0] - A[0], B[1] - A[1]);
      if (d > tol) return false;
      if (Math.abs(S.circ[2] - S.circ[3]) < tol) return true;
      const ang = Math.abs(Math.atan2(B[1] - A[1], B[0] - A[0]) * 180 / Math.PI) % 180;
      return ang < 1 || Math.abs(ang - 90) < 1 || ang > 179;
    }
    return S.pts.every(p => { const q = refl(p, A, B); return S.pts.some(r => near(q, r, tol)); });
  }
  // a line { A, B } through two points, long enough to cross the shape (for the drawing it is clipped: ends())
  const mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  function middleOf(S) { if (S.circ) return [S.circ[0], S.circ[1]]; const b = bbox(S.pts); return [(b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2]; }
  // the named lines: vertical / horizontal through the middle of the shape, the diagonals (corner to corner), slant (a right
  // triangle: from the right angle to the middle of the long side)
  function lineOf(S, spec) {
    const m = middleOf(S), n = S.pts.length, t = String(spec || 'vertical').toLowerCase();
    if (/^(v|vertical|up-down|updown)$/.test(t)) return { A: [m[0], m[1] - 10], B: [m[0], m[1] + 10], kind: 'v' };
    if (/^(h|horizontal|across|side to side)$/.test(t)) return { A: [m[0] - 10, m[1]], B: [m[0] + 10, m[1]], kind: 'h' };
    if (S.circ) return { A: [m[0] - 10, m[1] - 10], B: [m[0] + 10, m[1] + 10], kind: 'cc' };
    if (/^(d|diagonal|d1|corner)$/.test(t) && n >= 4) return { A: S.pts[0], B: S.pts[2], kind: 'cc' };
    if (/^(d2|diagonal2|antidiagonal)$/.test(t) && n >= 4) return { A: S.pts[1], B: S.pts[3], kind: 'cc' };
    if (/^(slant|median)$/.test(t) && n === 3) {
      // the right angle (the corner whose sides are at right angles), to the middle of the side across from it
      let k = 0, best = 1e9; S.pts.forEach((p, i) => { const a = S.pts[(i + 2) % 3], b = S.pts[(i + 1) % 3]; const d = Math.abs((a[0] - p[0]) * (b[0] - p[0]) + (a[1] - p[1]) * (b[1] - p[1])); if (d < best) { best = d; k = i; } });
      return { A: S.pts[k], B: mid(S.pts[(k + 1) % 3], S.pts[(k + 2) % 3]), kind: 'cm' };
    }
    return null;
  }
  // how a line is said: up-down, side to side, corner to corner, middle to middle (the middles of 2 sides), corner to middle
  function kindOf(S, L) {
    const ang = ((Math.atan2(L.B[1] - L.A[1], L.B[0] - L.A[0]) * 180 / Math.PI) + 360) % 180;
    const onL = p => Math.abs(side(p, L.A, L.B)) / Math.hypot(L.B[0] - L.A[0], L.B[1] - L.A[1]) < 1.5;
    if (S.circ) return 'cc';
    const nC = S.pts.filter(onL).length, nM = S.pts.map((p, i) => mid(p, S.pts[(i + 1) % S.pts.length])).filter(onL).length;
    const t = nC >= 2 ? 'cc' : nC === 1 && nM >= 1 ? 'cm' : nM >= 2 ? 'mm' : nC === 1 ? 'cm' : 'x';
    // a regular shape with 5 or more sides is said by corners and side middles (its up-down line is one of them)
    if (S.reg >= 5) return t;
    if (Math.abs(ang - 90) < 1) return 'v';
    if (ang < 1 || ang > 179) return 'h';
    return t;
  }
  const KIND_WORD = { v: 'up-down', h: 'side to side', cc: 'corner to corner', mm: 'middle to middle', cm: 'corner to middle', x: 'across' };
  // the lines to try (through the middle of the corners: each corner, each side middle; up-down and side to side), no two the same
  function cands(S) {
    const out = [], g = S.circ ? [S.circ[0], S.circ[1]] : cen(S.pts), m = middleOf(S);
    const add = (A, B) => {
      if (Math.hypot(B[0] - A[0], B[1] - A[1]) < 1) return;
      const ang = ((Math.atan2(B[1] - A[1], B[0] - A[0]) * 180 / Math.PI) + 360) % 180;
      if (out.some(l => { const d = Math.abs(l.ang - ang); return Math.min(d, 180 - d) < 1.5 && Math.abs(side(l.A, A, B)) / Math.hypot(B[0] - A[0], B[1] - A[1]) < 2; })) return;
      out.push({ A, B, ang });
    };
    if (S.circ) { for (let i = 0; i < 8; i++) { const a = i * 22.5 * Math.PI / 180; add([g[0] - Math.cos(a) * 10, g[1] - Math.sin(a) * 10], [g[0] + Math.cos(a) * 10, g[1] + Math.sin(a) * 10]); } }
    else {
      add([m[0], m[1] - 10], [m[0], m[1] + 10]); add([m[0] - 10, m[1]], [m[0] + 10, m[1]]);
      S.pts.forEach(p => add(g, p));
      S.pts.forEach((p, i) => add(g, mid(p, S.pts[(i + 1) % S.pts.length])));
    }
    return out.map(l => Object.assign(l, { sym: isSym(S, l.A, l.B), kind: kindOf(S, l) }));
  }
  // the 2 ends of a line where it crosses the box around the shape (pad drawing units past it)
  function ends(S, L, pad = 24) {
    const b = bbox(S.pts), D = Math.hypot(b.x1 - b.x0, b.y1 - b.y0), m = middleOf(S);
    const dx = L.B[0] - L.A[0], dy = L.B[1] - L.A[1], len = Math.hypot(dx, dy) || 1, ux = dx / len, uy = dy / len;
    const t0 = (m[0] - L.A[0]) * ux + (m[1] - L.A[1]) * uy, N = 240;
    let a = null, z = null;
    for (let i = 0; i <= N; i++) { const t = t0 - D + 2 * D * i / N, q = [L.A[0] + ux * t, L.A[1] + uy * t]; if (inside(q, S.pts)) { if (a == null) a = t; z = t; } }
    if (a == null) { a = t0 - D / 2; z = t0 + D / 2; }
    return [[L.A[0] + ux * (a - pad), L.A[1] + uy * (a - pad)], [L.A[0] + ux * (z + pad), L.A[1] + uy * (z + pad)]];
  }

  /* ---------- drawing ---------- */
  // a clip-art shape: fill, a dark band bottom-right, a white shine near the top-left corner, a thick outline
  function shapeArt(pts, col, { sh = 9, shine = true, shadow = true, w = LW, circ = null } = {}) {
    const d = circ ? `M${f2(circ[0] - circ[2])} ${f2(circ[1])}A${f2(circ[2])} ${f2(circ[3])} 0 1 0 ${f2(circ[0] + circ[2])} ${f2(circ[1])}A${f2(circ[2])} ${f2(circ[3])} 0 1 0 ${f2(circ[0] - circ[2])} ${f2(circ[1])}Z` : P(pts), id = uid('k'), [cx] = cen(pts);
    let o = '';
    if (shadow) { const ys = Math.max(...pts.map(p => p[1])), xs = pts.map(p => p[0]); o += `<ellipse cx="${f2(cx + 6)}" cy="${f2(ys + 14)}" rx="${f2((Math.max(...xs) - Math.min(...xs)) * 0.46)}" ry="9" fill="#3A2A1A" opacity=".13"/>`; }
    o += `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="${col.d}"/><g clip-path="url(#${id})"><path d="${d}" transform="translate(${-sh} ${-sh})" fill="${col.f}"/></g>`;
    if (shine && circ) {
      const [x, y, rx, ry] = circ;
      o += `<path d="M${f2(x - rx * 0.72)} ${f2(y - ry * 0.36)}A${f2(rx * 0.8)} ${f2(ry * 0.8)} 0 0 1 ${f2(x - rx * 0.3)} ${f2(y - ry * 0.74)}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".9"/>`;
    } else if (shine && pts.length >= 3) {
      // a short white streak inset along the edges at the top-left-most corner
      let k = 0, best = 1e9; pts.forEach((p, i) => { const v = p[0] + p[1]; if (v < best) { best = v; k = i; } });
      const n = pts.length, a = pts[(k - 1 + n) % n], v = pts[k], b = pts[(k + 1) % n];
      const la = Math.hypot(a[0] - v[0], a[1] - v[1]) || 1, lb = Math.hypot(b[0] - v[0], b[1] - v[1]) || 1;
      const bis = [(a[0] - v[0]) / la + (b[0] - v[0]) / lb, (a[1] - v[1]) / la + (b[1] - v[1]) / lb];
      const bl = Math.hypot(...bis) || 1, inset = Math.min(20, Math.min(la, lb) * 0.22), V = [v[0] + bis[0] / bl * inset, v[1] + bis[1] / bl * inset];
      const ln = (q, t) => { const L = Math.hypot(q[0] - v[0], q[1] - v[1]) || 1; return [V[0] + (q[0] - v[0]) / L * t, V[1] + (q[1] - v[1]) / L * t]; };
      const ta = Math.min(46, la * 0.3), tb = Math.min(46, lb * 0.3), A2 = ln(a, ta), B2 = ln(b, tb);
      o += `<path d="M${f2(A2[0])} ${f2(A2[1])}L${f2(V[0])} ${f2(V[1])}L${f2(B2[0])} ${f2(B2[1])}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>`;
      if (la > 60) { const D2 = ln(a, ta + 16); o += `<circle cx="${f2(D2[0])}" cy="${f2(D2[1])}" r="4" fill="#fff" opacity=".9"/>`; }
    }
    o += `<path d="${d}" fill="none" ${SK(1, w)}/>`;
    return o;
  }
  /* a thick dashed mirror line with a light halo */
  const mirror = (A, B, { c = C.ink, w = 7 } = {}) => `<line x1="${f2(A[0])}" y1="${f2(A[1])}" x2="${f2(B[0])}" y2="${f2(B[1])}" stroke="${C.paper}" stroke-width="${w + 8}" stroke-linecap="round"/><line class="sy-ml" x1="${f2(A[0])}" y1="${f2(A[1])}" x2="${f2(B[0])}" y2="${f2(B[1])}" stroke="${c}" stroke-width="${w}" stroke-dasharray="18 12" stroke-linecap="round"/>`;
  const solidLine = (A, B, c, w = 8) => `<line x1="${f2(A[0])}" y1="${f2(A[1])}" x2="${f2(B[0])}" y2="${f2(B[1])}" stroke="${C.paper}" stroke-width="${w + 7}" stroke-linecap="round"/><line class="sy-ln" x1="${f2(A[0])}" y1="${f2(A[1])}" x2="${f2(B[0])}" y2="${f2(B[1])}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
  const dashLine = (A, B, c, w = 6, o = 0.9) => `<line class="sy-ln" x1="${f2(A[0])}" y1="${f2(A[1])}" x2="${f2(B[0])}" y2="${f2(B[1])}" stroke="${c}" stroke-width="${w}" stroke-dasharray="12 9" stroke-linecap="round" opacity="${o}"/>`;
  // a line to tap (Try it): a soft glow under a thin dashed line; tint: blue (to try), orange (tried, no), green (a match)
  const glowLine = (A, B, tint) => { const g = tint === 'o' ? C.glowO : tint === 'g' ? '#A8E3BC' : C.glow, c = tint === 'o' ? C.ord : tint === 'g' ? C.gnd : C.bl;
    return `<line x1="${f2(A[0])}" y1="${f2(A[1])}" x2="${f2(B[0])}" y2="${f2(B[1])}" stroke="${g}" stroke-width="22" stroke-linecap="round" opacity=".6"/><line x1="${f2(A[0])}" y1="${f2(A[1])}" x2="${f2(B[0])}" y2="${f2(B[1])}" stroke="${c}" stroke-width="${tint === 'g' ? 6 : 4}" stroke-dasharray="${tint === 'g' ? 'none' : '10 9'}" stroke-linecap="round" opacity=".85"/>`; };
  const ghost = pts => `<path d="${P(pts)}" fill="none" stroke="#9C9085" stroke-width="4" stroke-dasharray="9 8" stroke-linejoin="round"/>`;
  const hatchDef = (id, c) => `<pattern id="${id}" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#FFF1E2"/><rect width="5" height="12" fill="${c}" opacity=".55"/></pattern>`;
  /* the fold result: the half that stays (base), the folded half on it (flap). A match: the half green; no match: where the
     flap sticks out solid orange, the gap (base not covered) orange stripes, where they meet green */
  function foldResult(base, flap, { match, shine = true }) {
    if (match) return shapeArt(base, COL.green, { shadow: false, sh: 8, shine });
    const hid = uid('p'), cb = uid('c'), db = P(base), df = P(flap);
    let o = `<defs>${hatchDef(hid, C.ord)}</defs><clipPath id="${cb}"><path d="${db}"/></clipPath>`;
    o += `<path d="${db}" fill="url(#${hid})"/>`;
    o += `<path d="${df}" fill="${C.orf}"/>`;
    o += `<g clip-path="url(#${cb})"><path d="${df}" fill="${C.gnf}"/></g>`;
    o += `<path d="${db}" fill="none" stroke="${C.ord}" stroke-width="4" stroke-dasharray="9 7" stroke-linejoin="round"/>`;
    o += `<path d="${df}" fill="none" ${SK(1, LW)}/>`;
    return o;
  }
  /* where the flap sticks out and where the gap is, sampled: { over: { n, at: [x, y] }, gap: { n, at } } (n: a share of the half) */
  function misfit(base, flap) {
    const b = bbox(base.concat(flap)), N = 46, dx = (b.x1 - b.x0) / N, dy = (b.y1 - b.y0) / N;
    const o = { over: { n: 0, sx: 0, sy: 0 }, gap: { n: 0, sx: 0, sy: 0 } }; let nb = 0;
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const q = [b.x0 + (i + 0.5) * dx, b.y0 + (j + 0.5) * dy], ib = inside(q, base), iff = inside(q, flap);
      if (ib) nb++;
      const t = iff && !ib ? o.over : ib && !iff ? o.gap : null; if (t) { t.n++; t.sx += q[0]; t.sy += q[1]; }
    }
    const fin = t => ({ n: nb ? t.n / nb : 0, at: t.n ? [t.sx / t.n, t.sy / t.n] : null });
    return { over: fin(o.over), gap: fin(o.gap) };
  }
  /* the grid's squares: a clip-art square (orange: given, green: copied); 'bad': a dashed orange square (a wrong tap) */
  const cellArt = (x, y, cs, f, d) => `<rect x="${f2(x + 2)}" y="${f2(y + 2)}" width="${f2(cs - 4)}" height="${f2(cs - 4)}" rx="5" fill="${d}"/><rect x="${f2(x + 2)}" y="${f2(y + 2)}" width="${f2(cs - 4)}" height="${f2(cs - 11)}" rx="5" fill="${f}"/><path d="M${f2(x + 9)} ${f2(y + 10)}h${f2(cs * 0.32)}" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".85"/><rect x="${f2(x + 2)}" y="${f2(y + 2)}" width="${f2(cs - 4)}" height="${f2(cs - 4)}" rx="5" fill="none" stroke="${OL}" stroke-width="3.5"/>`;
  const cellO = (x, y, cs) => cellArt(x, y, cs, C.orf, '#E9872C'), cellG = (x, y, cs) => cellArt(x, y, cs, C.gnf, '#43AE68');
  const cellBad = (x, y, cs) => `<rect x="${f2(x + 4)}" y="${f2(y + 4)}" width="${f2(cs - 8)}" height="${f2(cs - 8)}" rx="6" fill="#FFF1E2" stroke="${C.ord}" stroke-width="4" stroke-dasharray="8 6"/>` + TX(x + cs / 2, y + cs / 2 + 1, '?', { sz: Math.min(26, cs * 0.55), c: C.ord });
  function gridLines(x0, y0, cols, rows, cs) {
    let s = '';
    for (let c = 0; c <= cols; c++) s += `<line x1="${f2(x0 + c * cs)}" y1="${f2(y0)}" x2="${f2(x0 + c * cs)}" y2="${f2(y0 + rows * cs)}" stroke="#A89C8E" stroke-width="2"/>`;
    for (let r = 0; r <= rows; r++) s += `<line x1="${f2(x0)}" y1="${f2(y0 + r * cs)}" x2="${f2(x0 + cols * cs)}" y2="${f2(y0 + r * cs)}" stroke="#A89C8E" stroke-width="2"/>`;
    return s + `<rect x="${f2(x0)}" y="${f2(y0)}" width="${f2(cols * cs)}" height="${f2(rows * cs)}" fill="none" stroke="#6B6158" stroke-width="3"/>`;
  }

  window.AwsajSymArt = { C, COL, OL, LW, ids, uid, f2, esc, RR, TX, wOf, arrow, readout, chip, hand, tick, cross, numDot, P, cen, bbox, refl, foldPt, side, clipSide, area, inside,
    regPoly, NAMES, canon, shape, isSym, lineOf, kindOf, KIND_WORD, cands, ends, middleOf, mid, shapeArt, mirror, solidLine, dashLine, glowLine, ghost, hatchDef, foldResult, misfit,
    cellArt, cellO, cellG, cellBad, gridLines, SK };
})();
