/* Kit tool: grid (Grid paper) and its preset areatiles (Area tiles). Keys and set-up keys as before:
   { k: 'grid', cols, rows, split, label }, { k: 'areatiles', cols, rows } (w, h are read as cols, rows; 6 × 4 when not given).
   split shades the first `split` columns (old). cols or rows "?" with area (or total) is worked out and hidden until tapped.
   With no size, `grid` is still the whole-slide grid paper on / off (player.js).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a square = shade / unshade it (or, as the gear says, shade
   the rectangle from the top left to it); drag across squares = paint (from a shaded square it unshades); drag the round
   corner grip = bigger or smaller. The area (Squares) is a "?" beside the grid: tap it to show it.
   Under the picture: Columns − / +, Rows − / +. Behind the gear:
   A tap shades One square | A rectangle to it, Paper Squares | Dots, Shade every square, Clear the shading.
   Show steps: count the rows, then the area. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, T, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const P = 16;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const Q = s => clamp(Math.floor(Math.min(64, 1300 / s.C, 760 / s.R)), 24, 64);
  const key = (r, c) => r + '_' + c;
  const N = s => Object.keys(s.on).length;
  // the area "?" stands beside the grid (or under a wide one), where the room has space
  const LW = 190, LH = 96;
  const probNow = () => { const t = TK.textOf(TK.probEl()); return { text: t, ex: TK.probExpr(t) }; };
  // Show me (Area tiles redesign, Tim 11 Dec, mockup 5): the side lengths as yellow chips at the left and under the
  // rectangle, the rows lit one at a time (orange, green) with each row's count at the right, the area in blue at the end
  const DX = 130, DR = 120, DB = 86;
  // Show me "walk the edge" (round 2, Fable spec 12 Dec): room round the rectangle for a chip on each side, and under it
  // for the perimeter in blue
  const PM = { l: 120, t: 86, b: 86, a: 96 };
  const chipW = (n, u) => Math.max(64, String(u ? `${n} ${u}` : n).length * 19 + 30);
  function geoPm(s) {
    const q = Q(s), f = clamp(Math.max(s.R, s.C * 0.6) * q / 300, 1, 1.7), w = s.C * q, h = s.R * q;
    const side = Math.max(PM.l, chipW(s.R, s.unit) + 36), x0 = side * f, y0 = PM.t * f;
    const W = x0 + w + side * f, H = y0 + h + (PM.b + PM.a) * f;
    return { q, f, x0, y0, w, h, pm: true, side: false, gw: W, gh: H, W, H, at: (r, c) => [x0 + c * q, y0 + r * q] };
  }
  // the words' rectangle: "6 cm by 4 cm", "9 × 3", "3 rows of 5" (rows: true), or the problem's sum a × b
  const UN = '(cm|mm|km|m|in|ft|yd|units?)';
  function wordsRect(t, P) {
    // "3 rows of 5 dots. 3 × 5 =": the rows first (3 rows, not 3 columns)
    let m = t.match(/(?<![\d.])(\d{1,2})\s*rows?\s+of\s+(\d{1,2})(?!\d|\.\d)/i);
    if (m) return { R: +m[1], C: +m[2], u: '', rows: true };
    if ((m = t.match(new RegExp('(?<![\\d.])(\\d{1,2})\\s*' + UN + '?\\s*(?:by|×)\\s*(\\d{1,2})(?!\\d|\\.\\d)\\s*' + UN + '?', 'i')))) return { C: +m[1], R: +m[3], u: (m[2] || m[4] || '').toLowerCase().replace(/^unit$/, 'units') };
    if (P && P.ex && P.ex.op === '*' && P.ex.a > 0 && P.ex.b > 0) return { R: P.ex.a, C: P.ex.b, u: '' };
    return null;
  }
  // a shape that is not a rectangle: no area plan (tool audit round 2: a parallelogram was taught as 6 rows of 9)
  const NONRECT = /parallelogram|triangle|trapez|rhomb|kite|rectilinear|compound|l-shape|hexagon|pentagon|octagon|polygon|irregular/i;
  // a perimeter question on one rectangle or square: its sides from the words (C the long side on top), or null.
  // Not when the perimeter is given (a side is the answer), when the area is asked too, or for any other shape.
  function perOf(t, P) {
    t = lab(t);
    // the drawing shows a rectangle with its side lengths, or on squares: that rectangle
    const one = /perimeter/i.test(t) && !/\barea\b|perimeter\s*(?:is|=)\s*\d|has a perimeter|scale|enlarg|joined|draw|different|find (?:the )?(?:width|length)/i.test(t) ? oneShape() : null;
    if (one && one.s.rect && one.R <= 12 && !((t.match(/\d+(?:\.\d+)?(?=\s*(?:cm|mm|km|m|in|ft)\b)/g) || []).map(Number).some(x => x !== one.C && x !== one.R && x !== 1 && !/true|false|says|circle/i.test(t) && x !== 2 * (one.C + one.R)))) return { C: Math.max(one.C, one.R), R: Math.min(one.C, one.R), u: one.s.unit || (/\b1 cm\b|= ?\S* ?cm|cm\b/i.test(t) ? 'cm' : ''), sq: one.C === one.R };
    if (!/perimeter/i.test(t) || /\barea\b/i.test(t)) return null;
    if (/perimeter\s*(?:of|is|=)\s*\d|perimeter of [^.?]*?\b(?:is|=)\s*\d|has a perimeter/i.test(t)) return null;
    if (NONRECT.test(t) || /scale|enlarg|joined|represents|\bsquares\b|tiny|draw|different|explain|true or false|\bx\b|\b\d\.\s|\d\s*\/\s*\d|\d\.\d/i.test(t)) return null;
    const U = '\\s*' + UN + '\\b', lens = [...t.matchAll(new RegExp('(?<![\\d.])(\\d{1,2})' + U, 'gi'))], us = new Set(lens.map(x => x[2].toLowerCase().replace(/^unit$/, 'units')));
    if (us.size > 1) return null;                                                     // cm and mm: no plan
    const u = us.size ? [...us][0] : '', nums = [...new Set(lens.map(x => +x[1]))];
    let C, R, sq = false, m;
    if (/rectangle/i.test(t)) {
      const pairs = [...t.matchAll(new RegExp('(?<![\\d.])(\\d{1,2})(?:' + U + ')?\\s*(?:by|×|long and)\\s*(\\d{1,2})(?!\\d|\\.\\d)(?:' + U + ')?(?:\\s*wide)?', 'gi'))];
      const keys = new Set(pairs.map(p => [+p[1], +p[3]].sort((a, b) => b - a).join('_')));
      if (keys.size !== 1) return null;
      C = +pairs[0][1]; R = +pairs[0][3];
    } else if (/\bsquare\b(?!\s*(?:cm|mm|km|m|in|ft|yd|units?)\b)/i.test(t)) {
      if ((m = t.match(new RegExp('(?<![\\d.])(\\d{1,2})' + U + '\\s*square\\b', 'i')))) C = R = +m[1];
      else if (nums.length === 1) C = R = nums[0];
      else return null;
      sq = true;
    } else {
      // "Find the perimeter. 8 cm 3 cm" (the 2 side labels of a drawn rectangle): only when the answer says so
      const ans = (P && P.ans || []).map(Number);
      if (nums.length !== 2 || /\bsquare|side/i.test(t) || !ans.includes(2 * (nums[0] + nums[1]))) return null;
      [C, R] = nums;
    }
    if (C === R) sq = true;
    if (R > C) [C, R] = [R, C];
    if (!(C >= 1 && R >= 1 && C <= 20 && R <= 12)) return null;
    return { C, R, u, sq };
  }
  function geo(s) {
    if (s.dm === 2) return geoPm(s);
    if (s.dm) { const q = Q(s), f = clamp(Math.max(s.R, s.C * 0.6) * q / 300, 1, 1.7), dx = DX * f, gw = dx + s.C * q + DR * f, gh = P + s.R * q + DB * f;
      return { q, f, dx, dm: true, side: false, gw, gh, W: gw, H: gh, at: (r, c) => [dx + c * q, P + r * q] }; }
    const q = Q(s), gw = s.C * q + 2 * P + 30, gh = s.R * q + 2 * P + 30, side = s.C * q <= 2.2 * s.R * q;
    return { q, side, gw, gh, W: gw + (side ? LW : 0), H: gh + (side ? 0 : LH), at: (r, c) => [P + c * q, P + r * q] };
  }
  /* ---------------------------------------------------------------- the problem's own picture (22 Dec): Grid paper and Area tiles
     read the shapes drawn in the problem (squares, a shape on a grid, a shape with side labels) and work through them.
     A shape: { v: [[x, y] ...] corners in squares or units, len: each side's length, giv: the sides whose length is written,
     miss: the sides marked ? or a letter, unit, grid: true on squares, cells: [[r, c] ...] (whole squares), fills: a second color }.
     Kinds: area by counting rows, whole and half squares, split into rectangles, whole minus cut-out, perimeter side by side
     (missing sides first), a missing side, area and perimeter, compare shapes, shade more, growing pattern, triangle, parallelogram. */
  const POLY = window.AwsajPoly = {}, near = (a, b, e) => Math.abs(a - b) <= (e == null ? 1e-6 : e), rnd = x => Math.round(x * 100) / 100, fm = x => String(rnd(x));
  const areaOf = v => Math.abs(v.reduce((a, p, i) => { const q = v[(i + 1) % v.length]; return a + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2;
  const blank = f => !f || /^(none|white|#fff(fff)?|#fdfdfd|#fafafa|transparent)$/i.test(f);
  // corners only: no doubles, no point in the middle of a side; the top left corner first, clockwise
  function tidyV(v) {
    v = v.filter((p, i) => { const q = v[(i + 1) % v.length]; return !(near(p[0], q[0], 1e-3) && near(p[1], q[1], 1e-3)); });
    v = v.filter((p, i) => { const a = v[(i + v.length - 1) % v.length], b = v[(i + 1) % v.length]; return Math.abs((p[0] - a[0]) * (b[1] - p[1]) - (p[1] - a[1]) * (b[0] - p[0])) > 1e-3; });
    const s = v.reduce((a, p, i) => { const q = v[(i + 1) % v.length]; return a + p[0] * q[1] - q[0] * p[1]; }, 0); if (s < 0) v.reverse();
    let k = 0; v.forEach((p, i) => { if (p[1] < v[k][1] - 1e-6 || near(p[1], v[k][1]) && p[0] < v[k][0]) k = i; });
    return v.slice(k).concat(v.slice(0, k));
  }
  const axisV = v => v.length >= 4 && v.every((p, i) => { const q = v[(i + 1) % v.length]; return near(p[0], q[0], 0.02) || near(p[1], q[1], 0.02); });
  const inside = (v, x, y) => { let k = false; for (let i = 0, j = v.length - 1; i < v.length; j = i++) if ((v[i][1] > y) !== (v[j][1] > y) && x < (v[j][0] - v[i][0]) * (y - v[i][1]) / (v[j][1] - v[i][1]) + v[i][0]) k = !k; return k; };
  // the part of a shape in one square
  function clipP(v, x, y) {
    let P = v; [[0, x, 1], [0, x + 1, -1], [1, y, 1], [1, y + 1, -1]].forEach(([k, at, s]) => { const O = []; P.forEach((p, i) => { const q = P[(i + 1) % P.length], a = s * (p[k] - at) >= 0, b = s * (q[k] - at) >= 0; if (a) O.push(p); if (a !== b) { const t = (at - p[k]) / (q[k] - p[k]); O.push([p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])]); } }); P = O; });
    return P;
  }
  const clipA = (v, x, y) => { const P = clipP(v, x, y); return P.length > 2 ? areaOf(P) : 0; };
  function cellsOf(v) {
    const X = v.map(p => p[0]), Y = v.map(p => p[1]), F = [], H = [], O = [];
    for (let r = Math.floor(Math.min(...Y)); r < Math.max(...Y) - 1e-6; r++) for (let c = Math.floor(Math.min(...X)); c < Math.max(...X) - 1e-6; c++) { const a = clipA(v, c, r); if (a > 0.995) F.push([r, c]); else if (near(a, 0.5, 0.005)) H.push([r, c]); else if (a > 0.03) O.push([r, c, a]); }
    return { F, H, O };
  }
  // the outline of joined squares
  // half squares (triangles) beside the squares belong to the shape too
  function outline(cells, tris) {
    if (tris && tris.length) { const D = {}, ed = (a, b) => { const k = a.join() + '>' + b.join(), q = b.join() + '>' + a.join(); if (D[q]) D[q]--; else D[k] = (D[k] || 0) + 1; }; cells.forEach(([r, c]) => { const v = [[c, r], [c + 1, r], [c + 1, r + 1], [c, r + 1]]; v.forEach((p, i) => ed(p, v[(i + 1) % 4])); }); tris.forEach(v => v.forEach((p, i) => ed(p, v[(i + 1) % 3])));
      const G = {}; let m = 0, bad = false; Object.keys(D).forEach(k => { if (!D[k]) return; const [a, b] = k.split('>'); if (G[a]) bad = true; G[a] = b; m++; }); if (bad || !m) return null; const o = [], st = Object.keys(G)[0]; let k = st, n = 0; do { o.push(k.split(',').map(Number)); k = G[k]; n++; } while (k && k !== st && n < 400); return n === m ? tidyV(o) : null; }
    const S = new Set(cells.map(c => c.join())), E = {}; cells.forEach(([r, c]) => { [[-1, 0, c, r, c + 1, r], [0, 1, c + 1, r, c + 1, r + 1], [1, 0, c + 1, r + 1, c, r + 1], [0, -1, c, r + 1, c, r]].forEach(([a, b, x1, y1, x2, y2]) => { if (!S.has([r + a, c + b].join())) (E[[x1, y1].join()] = E[[x1, y1].join()] || []).push([x2, y2]); }); });
    const ks = Object.keys(E); if (!ks.length || ks.some(k => E[k].length > 1)) return null; const v = [], st = ks[0]; let k = st, n = 0; do { v.push(k.split(',').map(Number)); k = E[k][0].join(); n++; } while (k !== st && n < 400 && E[k]);
    return n === ks.length ? tidyV(v) : null;       // a hole, or squares that only touch at a corner: no outline
  }
  const LEN = /^\s*(\d+(?:\.\d+)?)\s*(cm|mm|km|m|in|ft|yd|units?|inches|feet)?\s*$/i, MISS = /^\s*(?:([a-z])|(\?))\s*(cm|mm|km|m|ft|in)?\s*(?:=\s*\?)?\s*$/;
  function readSvg(svg) {
    const I = { poly: [], rect: [], line: [], text: [], open: [], circ: [], dot: 0, odd: 0 };
    const walk = (e, tx, ty, sc) => {
      const tr = e.getAttribute && e.getAttribute('transform') || '', t = tr.match(/translate\(\s*(-?[\d.]+)[ ,]*(-?[\d.]+)?/), k = tr.match(/scale\(\s*(-?[\d.]+)/); if (/rotate|matrix/.test(tr)) { if (e.tagName !== 'text') I.odd++; }
      if (t) { tx += sc * +t[1]; ty += sc * +(t[2] || 0); } if (k) sc *= +k[1];
      const A = n => parseFloat(e.getAttribute(n)) || 0, f = e.getAttribute('fill') || '', st = e.getAttribute('stroke') || '', T = (x, y) => [tx + sc * x, ty + sc * y];
      switch (e.tagName) {
        case 'svg': if (e !== svg) { const vb = (e.getAttribute('viewBox') || '').split(/[ ,]+/).map(Number); tx += sc * A('x'); ty += sc * A('y'); if (vb.length === 4 && vb[2] > 0 && A('width')) { sc *= Math.min(A('width') / vb[2], (A('height') || A('width') * vb[3] / vb[2]) / vb[3]); tx -= sc * vb[0]; ty -= sc * vb[1]; } } [...e.children].forEach(c => walk(c, tx, ty, sc)); break;
        case 'g': if (e.getAttribute('opacity') === '0') break; [...e.children].forEach(c => walk(c, tx, ty, sc)); break;
        case 'rect': { if (e.getAttribute('opacity') === '0' || e.getAttribute('fill-opacity') === '0' && !A('stroke-width')) break; const [x, y] = T(A('x'), A('y')); I.rect.push({ x, y, w: A('width') * sc, h: A('height') * sc, f, st, sw: A('stroke-width') }); break; }
        case 'polygon': case 'polyline': { const n = (e.getAttribute('points') || '').match(/-?[\d.]+/g) || [], v = []; for (let i = 0; i + 1 < n.length; i += 2) v.push(T(+n[i], +n[i + 1])); if (v.length > 2 && e.tagName === 'polygon') I.poly.push({ v, f, st }); else if (v.length > 1 && e.tagName === 'polyline') I.open.push({ v, st, sw: A('stroke-width'), da: e.getAttribute('stroke-dasharray') }); break; }
        case 'path': { const d = e.getAttribute('d') || '', cur = /[CcQqAaSsTt]/.test(d); if (!cur && !/[hvlm]/.test(d.replace(/^m/, ''))) { d.split(/(?=M)/).forEach(s => { const v = []; let x = 0, y = 0; (s.match(/[MLHV][^MLHVZz]*/g) || []).forEach(q => { const n = (q.slice(1).match(/-?[\d.]+/g) || []).map(Number); if (q[0] === 'H') { x = n[0]; v.push(T(x, y)); } else if (q[0] === 'V') { y = n[0]; v.push(T(x, y)); } else for (let i = 0; i + 1 < n.length; i += 2) { x = n[i]; y = n[i + 1]; v.push(T(x, y)); } });
          if (v.length === 2) I.line.push({ a: v[0], b: v[1], st, sw: A('stroke-width'), da: e.getAttribute('stroke-dasharray') }); else if (v.length > 2 && (/[Zz]/.test(s) || !blank(f))) I.poly.push({ v, f, st }); else if (v.length > 2) I.open.push({ v, st, sw: A('stroke-width'), da: e.getAttribute('stroke-dasharray') }); }); }
        else if (cur && /[Zz]\s*$/.test(d) && e.getTotalLength) { try { const L = e.getTotalLength(), v = []; for (let i = 0; i < 160; i++) { const p = e.getPointAtLength(L * i / 160); v.push(T(p.x, p.y)); } I.poly.push({ v, f, st, curve: true }); } catch (x) { I.odd++; } } else I.odd++; break; }
        case 'line': I.line.push({ a: T(A('x1'), A('y1')), b: T(A('x2'), A('y2')), sw: A('stroke-width'), st, da: e.getAttribute('stroke-dasharray') }); break;
        case 'text': { const [x, y] = T(A('x'), A('y')), z = A('font-size') * sc || 16, s = e.textContent.replace(/\s+/g, ' ').trim(); if (s) I.text.push({ x: x + (e.getAttribute('text-anchor') === 'end' ? -1 : e.getAttribute('text-anchor') === 'start' || !e.getAttribute('text-anchor') ? 1 : 0) * s.length * z * 0.28, y: y - z * 0.33, s }); break; }
        case 'circle': case 'ellipse': I.dot++; if (e.tagName === 'circle') I.circ.push({ c: T(A('cx'), A('cy')), r: A('r') * sc, f }); break;
        default: break;
      }
    };
    walk(svg, 0, 0, 1);
    return I;
  }
  // side lengths from the labels round a shape; the ones not written come from the others
  function sides(v, texts) {
    const n = v.length, E = v.map((p, i) => { const q = v[(i + 1) % n]; return { a: p, b: q, px: Math.hypot(q[0] - p[0], q[1] - p[1]), h: near(p[1], q[1], 0.6), d: Math.sign(near(p[1], q[1], 0.6) ? q[0] - p[0] : q[1] - p[1]) }; }), len = Array(n).fill(null), giv = Array(n).fill(false), miss = Array(n).fill(null); let unit = ''; const cand = [];
    texts.forEach((t, k) => { if (t.ht) return; const m = t.s.match(LEN), q = !m && t.s.match(MISS); if (!m && !q) return; E.forEach((e, i) => { const dx = e.b[0] - e.a[0], dy = e.b[1] - e.a[1], u = ((t.x - e.a[0]) * dx + (t.y - e.a[1]) * dy) / (e.px * e.px), c = clamp(u, 0, 1), d = Math.hypot(t.x - e.a[0] - c * dx, t.y - e.a[1] - c * dy); if (u > -0.15 && u < 1.15 && d < 130) cand.push([d + Math.abs(u - 0.5) * 24, k, i, m, q]); }); });
    const ut = {}; let nl = 0; cand.sort((a, b) => a[0] - b[0]).forEach(([, k, i, m, q]) => { if (ut[k] || len[i] != null || miss[i]) return; ut[k] = 1; if (m) { len[i] = +m[1]; giv[i] = true; if (m[2]) unit = m[2].toLowerCase(); nl++; } else miss[i] = q[1] || '?'; });
    if (!nl) return null;
    const ax = E.every(e => e.h || near(e.a[0], e.b[0], 0.6));
    if (ax) {
      for (let go = 0; go < 4; go++) for (const h of [true, false]) {
        const J = E.map((e, i) => i).filter(i => E[i].h === h), un = J.filter(i => len[i] == null); if (!un.length) continue;
        if (un.length === 1) { const i = un[0], s = J.filter(j => j !== i).reduce((a, j) => a + E[j].d * len[j], 0), x = -s * E[i].d; if (x > 0) len[i] = rnd(x); }
        else un.forEach(i => { const j = J.find(j => len[j] != null && near(E[j].px, E[i].px, 0.8) && (h ? near(Math.min(E[j].a[0], E[j].b[0]), Math.min(E[i].a[0], E[i].b[0]), 1) : near(Math.min(E[j].a[1], E[j].b[1]), Math.min(E[i].a[1], E[i].b[1]), 1))); if (j != null) len[i] = len[j]; });
      }
      if (n === 4 && len.filter(x => x != null).length === 2 && near(E[0].px, E[1].px, 1)) len.forEach((x, i) => { if (x == null) len[i] = len.find(y => y != null); });
    }
    if (ax && n === 4 && len.some(x => x == null) && !miss.some(Boolean)) return null;      // one side of a rectangle is not written: nothing to guess
    // a triangle or a parallelogram with its base and its height written: the base gives the scale, the height is checked
    if (!ax && (n === 3 || n === 4)) {
      const ns = texts.map(t => t.s.match(LEN)).filter(Boolean).map(m => +m[1]), Y = v.map(p => p[1]), hp = Math.max(...Y) - Math.min(...Y), B = E.map((e, i) => i).filter(i => E[i].h && len[i] != null); for (const i of B) { const b = len[i], hv = (texts.find(t => t.ht && LEN.test(t.s)) || { s: '' }).s.match(LEN)?.[1] * 1 || ns.find(x => x !== b && near(x / (hp * b / E[i].px), 1, 0.08)); if (!hv) continue; const kx = b / E[i].px, ky = hv / hp, mx = Math.min(...v.map(p => p[0])), my = Math.min(...Y), V = v.map(p => [Math.round((p[0] - mx) * kx * 2) / 2, rnd((p[1] - my) * ky)]); return { v: V, len: V.map((p, j) => rnd(Math.hypot(V[(j + 1) % n][0] - p[0], V[(j + 1) % n][1] - p[1]))), giv, miss, unit, ax: false }; }
    }
    if (len.some(x => x == null)) { const ks = E.map((e, i) => len[i] != null ? len[i] / e.px : null).filter(Boolean), k = ks[0]; if (!ks.every(x => near(x / k, 1, 0.03))) return null; E.forEach((e, i) => { if (len[i] == null) len[i] = Math.round(e.px * k * 2) / 2; }); if (ax && n > 4 && nl < 2) return null; }
    // the corners again, in units (axis shapes); others by the scale
    let V; if (ax) { let x = 0, y = 0; V = E.map((e, i) => { const p = [x, y]; if (e.h) x = rnd(x + e.d * len[i]); else y = rnd(y + e.d * len[i]); return p; }); if (!near(x, 0, 0.01) || !near(y, 0, 0.01)) return null; }
    else { const k = E.reduce((a, e, i) => a + (giv[i] ? len[i] / e.px : 0), 0) / nl; V = v.map(p => [(p[0] - v[0][0]) * k, (p[1] - v[0][1]) * k]); }
    const mx = Math.min(...V.map(p => p[0])), my = Math.min(...V.map(p => p[1]));
    return { v: V.map(p => [rnd(p[0] - mx), rnd(p[1] - my)]), len, giv, miss, unit, ax };
  }
  POLY.read = el => {
    const out = [], svgs = el && el.querySelectorAll ? [...el.querySelectorAll('svg')].filter(s => !s.closest('.answer, .a, .hint, .tk-win, button') && !s.parentElement.closest('svg')) : [];
    svgs.forEach(svg => {
      let I; try { I = readSvg(svg); } catch (e) { return; } const T = I.text, sq = I.rect.filter(r => r.w > 9 && near(r.w, r.h, 0.8)); const mk = [];
      // 1 squares side by side
      const by = {}; sq.forEach(r => { const k = Math.round(r.w); (by[k] = by[k] || []).push(r); }); const best = Object.values(by).sort((a, b) => b.length - a.length)[0];
      if (best && best.length > 1 && !(I.poly.some(p => !blank(p.f) && areaOf(p.v) > 2 * best[0].w * best[0].w) && best.every(r => blank(r.f)))) {
        const s = best[0].w, M = new Map(); best.forEach(r => M.set(`${Math.round(r.x * 2) / 2},${Math.round(r.y * 2) / 2}`, r)); let L = [...M.values()]; const sh = L.filter(r => !blank(r.f)), all = L; if (sh.length) L = sh;
        const left = new Set(L); while (left.size) { const q = [[...left][0]], comp = []; left.delete(q[0]); while (q.length) { const c = q.pop(); comp.push(c); left.forEach(o => { if (near(Math.abs(o.x - c.x) + Math.abs(o.y - c.y), s, 1.6) && (near(o.x, c.x, 1.2) || near(o.y, c.y, 1.2))) { left.delete(o); q.push(o); } }); }
          const x0 = Math.min(...comp.map(c => c.x)), y0 = Math.min(...comp.map(c => c.y)), cells = comp.map(c => [Math.round((c.y - y0) / s), Math.round((c.x - x0) / s)]).sort((a, b) => a[0] - b[0] || a[1] - b[1]), fl = {}; comp.forEach(c => { (fl[c.f] = fl[c.f] || []).push([Math.round((c.y - y0) / s), Math.round((c.x - x0) / s)]); });
          const tr = I.poly.filter(p => !blank(p.f) && p.v.length === 3 && near(areaOf(p.v) / (s * s), 0.5, 0.03)).map(p => tidyV(p.v.map(q => [Math.round((q[0] - x0) / s), Math.round((q[1] - y0) / s)]))).filter(v => v.length === 3 && v.every(q => q[0] >= -1 && q[1] >= -1)); let vv = outline(cells, tr); if (tr.length && vv) { const mx = Math.min(0, ...vv.map(q => q[0])), my = Math.min(0, ...vv.map(q => q[1])); vv = vv.map(q => [q[0] - mx, q[1] - my]); }
          mk.push({ cells: tr.length ? null : cells, v: vv, grid: true, blank: !sh.length && blank(comp[0].f), px: [x0, y0, x0 + s * (1 + Math.max(...cells.map(c => c[1]))), y0 + s * (1 + Math.max(...cells.map(c => c[0])))], fl: Object.values(fl), s, cx: x0 + s, all: all.length, sh: sh.length }); }
      }
      // 2 a shape on grid lines
      const ll = l => Math.hypot(l.a[0] - l.b[0], l.a[1] - l.b[1]), long = a => { const m = Math.max(0, ...a.map(ll)); return a.filter(l => ll(l) >= m * 0.6); }, V = long(I.line.filter(l => near(l.a[0], l.b[0], 0.3))), H = long(I.line.filter(l => near(l.a[1], l.b[1], 0.3))), u = a => [...new Set(a.map(x => Math.round(x * 2) / 2))].sort((x, y) => x - y), xs = u(V.map(l => l.a[0])), ys = u(H.map(l => l.a[1]));
      const step = a => { const d = a.slice(1).map((x, i) => x - a[i]).filter(x => x > 7); return d.length ? Math.min(...d) : 0; }; let gx = step(xs), gy = step(ys);
      if (!mk.length) {
        const P = I.poly.filter(p => areaOf(p.v) > 250 && (!blank(p.f) || p.st && !blank(p.st))).map(p => Object.assign({}, p, { a: areaOf(p.v) })), R = I.rect.filter(r => r.w * r.h > 400).map(r => ({ v: [[r.x, r.y], [r.x + r.w, r.y], [r.x + r.w, r.y + r.h], [r.x, r.y + r.h]], f: r.f, st: r.st, a: r.w * r.h, r }));
        let C = P.length ? P : R.filter(r => !blank(r.f) || r.st && !blank(r.st)); const hasF = C.some(p => !blank(p.f)); if (hasF && C.length > 1) C = C.filter(p => !blank(p.f));
        // the same outline drawn twice
        const uq = []; C.forEach(p => { const c = p.v.reduce((a, q) => [a[0] + q[0] / p.v.length, a[1] + q[1] / p.v.length], [0, 0]); if (!uq.some(o => near(o.c[0], c[0], 1.5) && near(o.c[1], c[1], 1.5) && near(o.a / p.a, 1, 0.05))) uq.push(Object.assign(p, { c })); });
        uq.forEach(p => {
          let v = p.curve ? p.v : tidyV(p.v); if (v.length < 3) return; const X = v.map(q => q[0]), Y = v.map(q => q[1]), px = [Math.min(...X), Math.min(...Y), Math.max(...X), Math.max(...Y)];
          const inX = xs.filter(x => x > px[0] + 1 && x < px[2] - 1), inY = ys.filter(y => y > px[1] + 1 && y < px[3] - 1), rc = p.r && !gx !== !gy ? 0 : 1; void rc;
          let g = gx && (gy || gx) ? { x: gx, y: gy || gx, ox: xs[0], oy: ys.length ? ys[0] : px[1] } : null;
          // a rectangle cut by lines: its own rows and columns
          if (v.length === 4 && axisV(v.map(q => [q[0] / 40, q[1] / 40])) && (inX.length || inY.length)) { const c = inX.length + 1, r = inY.length + 1, sx = (px[2] - px[0]) / c, sy = (px[3] - px[1]) / r; if (inX.every((x, i) => near(x, px[0] + (i + 1) * sx, 1.5)) && inY.every((y, i) => near(y, px[1] + (i + 1) * sy, 1.5))) g = { x: sx, y: sy, ox: px[0], oy: px[1], own: true, eq: near(sx / sy, 1, 0.05) }; }
          T.forEach(t => { t.ht = false; }); if (v.length < 5 && !p.curve) { const up = I.line.filter(l => near(l.a[0], l.b[0], 1) && near(Math.abs(l.a[1] - l.b[1]), px[3] - px[1], 4) && l.a[0] > px[0] + 2 && l.a[0] < px[2] - 2)[0], h = up && T.filter(t => LEN.test(t.s) && t.y > px[1] && t.y < px[3]).sort((a, b) => Math.abs(a.x - up.a[0]) - Math.abs(b.x - up.a[0]))[0]; if (h && Math.abs(h.x - up.a[0]) < 70) h.ht = true; }
          const lb = T.length ? sides(v, T.filter(t => t.x > px[0] - 95 && t.x < px[2] + 95 && t.y > px[1] - 60 && t.y < px[3] + 60)) : null;
          let S = null; if (g && g.x > 7) { const w = v.map(q => [(q[0] - g.ox) / g.x, (q[1] - g.oy) / g.y]), ok = p.curve || w.every(q => near(q[0] * 2, Math.round(q[0] * 2), 0.12) && near(q[1] * 2, Math.round(q[1] * 2), 0.12)); if (ok) { const z = p.curve ? w : w.map(q => [Math.round(q[0] * 2) / 2, Math.round(q[1] * 2) / 2]), fx = Math.floor(Math.min(...z.map(q => q[0])) + 1e-6), fy = Math.floor(Math.min(...z.map(q => q[1])) + 1e-6), q = p.curve ? z.map(o => [o[0] - fx, o[1] - fy]) : tidyV(z.map(o => [o[0] - fx, o[1] - fy])); S = { v: q, grid: true, curve: p.curve, own: g.own, sq: g.own ? g.eq : true }; if (axisV(q) && q.every(o => Number.isInteger(o[0]) && Number.isInteger(o[1]))) S.cells = cellsOf(q).F; if (lb && lb.unit) S.unit = lb.unit; if (lb && !p.curve && lb.ax && lb.v.length === q.length && lb.len.some((x, i) => lb.giv[i] && !near(x, Math.hypot(q[(i + 1) % q.length][0] - q[i][0], q[(i + 1) % q.length][1] - q[i][1]), 0.01))) S = Object.assign({ grid: false }, lb); } }
          if (!S && lb) S = Object.assign({ grid: false }, lb); if (!S) S = { v: null, bad: true }; S.px = px; S.f = p.f; mk.push(S);
        });
      }
      // names: a letter by a shape
      const nm = T.filter(t => /^[A-Ea-e]$/.test(t.s)); mk.forEach(S => { if (S.miss && S.miss.some(m => m && m !== '?')) return; let b = null; nm.forEach(t => { const dx = Math.max(S.px[0] - t.x, 0, t.x - S.px[2]), dy = Math.max(S.px[1] - t.y, 0, t.y - S.px[3]), d = Math.hypot(dx, dy); if (d < 70 && (!b || d < b.d)) b = { d, s: t.s }; }); S.name = b ? b.s : null; });
      const ln = T.some(t => LEN.test(t.s)); mk.sort((a, b) => a.px[1] > b.px[3] ? 1 : b.px[1] > a.px[3] ? -1 : a.px[0] - b.px[0]).forEach(S => { S.svg = svgs.indexOf(svg); S.dots = I.dot; S.labs = ln; out.push(S); });
    });
    const NM = out.filter(s => s.name).map(s => s.name); if (new Set(NM).size !== NM.length) out.forEach(s => { s.name = null; });
    if (out.some(s => s.cells && !s.blank)) for (let i = out.length - 1; i >= 0; i--) if (out[i].blank && out[i].cells.length > 11) out.splice(i, 1);
    // the key ("this is 1 square unit") is not one of the shapes
    if (/(\bis|=)\s*1 square/i.test(el.textContent)) { const one = s => s.cells && s.cells.length === 1; if (out.some(s => !one(s))) for (let i = out.length - 1; i >= 0; i--) if (one(out[i])) out.splice(i, 1); }
    out.forEach(S => { if (!S.v) return; const n = S.v.length; if (!S.len) S.len = S.v.map((p, i) => { const q = S.v[(i + 1) % n]; return rnd(Math.hypot(q[0] - p[0], q[1] - p[1])); }); if (!S.giv) S.giv = Array(n).fill(false); if (!S.miss) S.miss = Array(n).fill(null); S.ax = axisV(S.v); S.rect = n === 4 && S.ax; S.A = areaOf(S.v); if (S.rect) { S.C = Math.max(...S.v.map(p => p[0])) - Math.min(...S.v.map(p => p[0])); S.R = Math.max(...S.v.map(p => p[1])) - Math.min(...S.v.map(p => p[1])); } });
    return out;
  };
  let memo = null;      // the shapes of the problem on the screen (read once)
  // You Do on the slide shows the words only; the picture is on the lesson's sheet (same data-q): read it from there
  const PG = {}, dir = () => location.pathname.replace(/[^/]*$/, ''), getPg = (f, sync) => { const u = dir() + f; if (PG[u] != null || !/\/lessons\/[^/]+\/$/.test(dir())) return PG[u] || ''; try { const x = new XMLHttpRequest(); x.open('GET', u, !sync); x.onload = () => { PG[u] = x.status === 200 ? new DOMParser().parseFromString(window.awsajPageOf ? window.awsajPageOf(x.responseText) : x.responseText, 'text/html') : ''; }; x.onerror = () => { PG[u] = ''; }; x.send(); } catch (e) { PG[u] = ''; } return PG[u] || ''; };
  setTimeout(() => ['sheet.html'].concat((window.LESSON || {}).review ? [] : 'extra.html').forEach(f => getPg(f)), 1500);   // a mixed review day has no Extra Practice page
  POLY.sheetEl = q => { for (const f of ['sheet.html', 'extra.html']) { const d = getPg(f, true), e = d && d.querySelector(`[data-q="${q}"]`); if (e) return document.importNode(e, true); } return null; };
  const probPic = () => { const el = TK.probEl(); if (!el || el.querySelector('svg')) return el; let q = ''; try { const c = window.AwsajPlayer.currentProblem(); q = String(c && c.key || ''); } catch (e) { q = ''; } return /^(youdo|warm|exit)-\d+$/.test(q) && /area|perimeter|squares?|rectangle|shape|side|part/i.test(el.textContent) && POLY.sheetEl(q) || el; };
  const shapesNow = () => { const p = TK.probEl(); if (!p) return []; if (!memo || memo.el !== p || memo.n !== p.querySelectorAll('svg').length) { let S = []; try { S = POLY.read(probPic()); } catch (e) { S = []; } memo = { el: p, n: p.querySelectorAll('svg').length, S }; } return memo.S; };
  POLY.now = shapesNow; POLY.cellsOf = cellsOf; POLY.clipP = clipP; POLY.inside = inside;
  /* the picture: D.S = the shapes side by side, all in the same size of square. Each: v, gr (squares drawn), rows (that many rows
     lit, orange / green), tot (a label by each row), half (half squares lit), part (colored parts: { v, k, t }), el (a label on
     each side { t, k }), walk (sides walked: thick, orange / green), add (squares put on), name, cap (under it), box (a dashed
     rectangle round it), mv (a piece shown where it came from) */
  function polyScene(D, w, h) {
    const ARR = window.AwsajArr, HUE = ARR.kit.HUE, chip = ARR.kit.chip, cw = ARR.kit.chipW, e1 = v => (+v).toFixed(1), L = D.S, fs = clamp(Math.min(w / (L.length > 2 ? 30 : 23), h / (D.big || 9.5)), 16, 32), gap = 26;
    const mk = side => { const M = L.map(s => { const X = s.v.map(p => p[0]).concat((s.box || []).map(p => p[0]), (s.add || []).map(c => c[1] + 1)), Y = s.v.map(p => p[1]).concat((s.box || []).map(p => p[1]), (s.add || []).map(c => c[0] + 1)), el = (s.el || []).filter(Boolean), lw = el.length ? Math.max(...el.map(t => cw(t.t, fs, t.k))) + 16 : 6, tw = s.tot ? Math.max(0, ...s.tot.map(t => t ? cw(t.t, fs, t.k) : 0)) + 14 : 0;
      return { W: Math.max(...X) - Math.min(0, ...X), H: Math.max(...Y), ox: Math.min(0, ...X), l: lw, r: Math.max(lw, tw), t: (el.length ? fs * 1.35 + 12 : 5) + (s.name ? fs * 1.35 + 6 : 0), b: (el.length ? fs * 1.35 + 12 : 5) + (s.cap && !side ? fs * 1.35 + 10 : 0), min: Math.max(s.cap ? cw(s.cap.t, fs, s.cap.k) : 0, s.name ? 40 : 0) }; }); if (side) M.forEach((m, i) => { const c = L[i].cap ? cw(L[i].cap.t, fs, L[i].cap.k) + 18 : 0; m.lb = m.r; const q = Math.max(m.l, m.r); m.r = q + c; m.l = q + c * (side === 1 ? 1 : 0.3); m.min = 0; });
    const mt = Math.max(...M.map(m => m.t)), mb = Math.max(...M.map(m => m.b)), sumW = M.reduce((a, m) => a + m.W, 0); let u = Math.min((w - 8 - M.reduce((a, m) => a + m.l + m.r, 0) - gap * (L.length - 1)) / sumW, (h - 6 - mt - mb) / Math.max(...M.map(m => m.H)), 74);
    const colW = u => M.map(m => Math.max(m.min, m.l + m.r + m.W * u)); while (u > 6 && colW(u).reduce((a, b) => a + b, 0) + gap * (L.length - 1) > w - 4) u *= 0.96;
    return { M, mt, mb, u, colW, side }; }; const A0 = mk(false), A1 = L.length === 1 && L[0].cap ? [mk(1), mk(2)] : [], { M, mt, mb, u, colW, side } = A1[0] && A1[0].u > A0.u * 1.04 && A1[0].u * 1.15 > A1[1].u ? A1[0] : A1[1] && A1[1].u > A0.u * 1.15 ? A1[1] : A0;
    const CW = colW(u), tw = CW.reduce((a, b) => a + b, 0) + gap * (L.length - 1), Hm = Math.max(...M.map(m => m.H)) * u, y0 = Math.max(mt + 2, (h - Hm - mt - mb) / 2 + mt); let x = Math.max(2, (w - tw) / 2), g = '';
    L.forEach((s, n) => {
      const m = M[n], x0 = x + (CW[n] - m.l - m.r - m.W * u) / 2 + m.l - m.ox * u, yb = y0 + (Hm - m.H * u) / 2, X = q => e1(x0 + q * u), Y = q => e1(yb + q * u), pd = v => 'M' + v.map(p => `${X(p[0])} ${Y(p[1])}`).join('L') + 'Z', pre = n ? `s${n}` : ''; x += CW[n] + gap;
      const cl = s.gr ? cellsOf(s.v) : { F: [], H: [], O: [] }, rs = [...new Set(cl.F.map(c => c[0]))].sort((a, b) => a - b);
      g += `<path d="${pd(s.v)}" fill="${s.paint || '#EEF3F9'}"/>`;
      if (s.rows != null || s.all) cl.F.forEach(([r, c]) => { const i = rs.indexOf(r), k = s.all || (i < s.rows ? (i % 2 ? 'g' : 'o') : null); if (k) g += `<g data-m="${pre}rw${i}."><rect x="${X(c)}" y="${Y(r)}" width="${e1(u)}" height="${e1(u)}" fill="${HUE[k][1]}" fill-opacity="${s.all ? 0.55 : 0.8}"/></g>`; });
      if (s.half) cl.H.concat(s.half === 'all' ? cl.O : []).forEach(([r, c], i) => { g += `<g data-m="${pre}hf${i}."><clipPath id="pc${n}_${r}_${c}"><rect x="${X(c)}" y="${Y(r)}" width="${e1(u)}" height="${e1(u)}"/></clipPath><path d="${pd(s.v)}" clip-path="url(#pc${n}_${r}_${c})" fill="${HUE.g[1]}" fill-opacity=".8"/></g>`; });
      (s.part || []).forEach((p, i) => { g += `<g data-m="${pre}pa${i}."><path d="${pd(p.v)}" fill="${HUE[p.k][0]}" stroke="${HUE[p.k][1]}" stroke-width="3"/></g>`; });
      (s.add || []).forEach(([r, c], i) => { g += `<g data-m="${pre}ad${i}."><rect x="${X(c)}" y="${Y(r)}" width="${e1(u)}" height="${e1(u)}" fill="${HUE.g[1]}" fill-opacity=".85" stroke="#fff" stroke-width="1.5"/></g>`; });
      if (s.gr) { const bx = s.box ? s.box : null, st = bx || s.curve ? '#a9b4bf' : '#8794a3', G = bx ? Array.from({ length: Math.round(m.H) }, (_, r) => Array.from({ length: Math.round(m.W) }, (_, c) => [r, c])).flat() : cl.F.concat(cl.H, cl.O); g += `<g fill="none" stroke="${st}" stroke-width="1.6">${G.map(([r, c]) => `<rect x="${X(c + (bx ? m.ox : 0))}" y="${Y(r)}" width="${e1(u)}" height="${e1(u)}"/>`).join('')}</g>`; }
      if (s.box) g += `<path data-m="${pre}bx" d="${pd(s.box)}" fill="none" stroke="#1857b8" stroke-width="4" stroke-dasharray="10 7"/>`;
      if (s.mv) g += `<path data-m="${pre}mv" d="${pd(s.mv)}" fill="none" stroke="#6B6158" stroke-width="3" stroke-dasharray="8 6"/>`;
      if (s.hh) g += `<path data-m="${pre}hh" d="M${X(s.hh[0])} ${Y(s.hh[1])}L${X(s.hh[2])} ${Y(s.hh[3])}" stroke="${HUE.g[1]}" stroke-width="5" stroke-dasharray="9 6"/>` + chip(`${pre}hl`, x0 + s.hh[0] * u + 10, yb + (s.hh[1] + s.hh[3]) / 2 * u, s.hh[4], fs, 'g', { a: 'start' });
      g += `<path data-m="${pre}out" d="${pd(s.v)}" fill="none" stroke="#1d2733" stroke-width="4" stroke-linejoin="round"/>`;
      const N = s.v.length; if (s.walk != null) s.v.forEach((p, i) => { if (i >= s.walk && !(s.hot || []).includes(i)) return; const q = s.v[(i + 1) % N], k = (s.hot || []).includes(i) ? 'a' : i % 2 ? 'g' : 'o'; g += `<path data-m="${pre}e${i}." d="M${X(p[0])} ${Y(p[1])}L${X(q[0])} ${Y(q[1])}" stroke="${HUE[k][1]}" stroke-width="9" stroke-linecap="round" fill="none"/>`; });
      const put = []; (s.part || []).forEach(p => { if (!p.t) return; const a = p.v.map(q => q[0]), b = p.v.map(q => q[1]), W0 = cw(p.t, fs * 0.8, 't') / 2 + 2; put.push([x0 + (Math.max(...a) + Math.min(...a)) / 2 * u, yb + (Math.max(...b) + Math.min(...b)) / 2 * u, W0, fs * 0.6]); }); if (s.hh) put.push([x0 + s.hh[0] * u + 10 + cw(s.hh[4], fs, 'g') / 2, yb + (s.hh[1] + s.hh[3]) / 2 * u, cw(s.hh[4], fs, 'g') / 2, fs * 0.7]);
      (s.el || []).map((t, i) => i).sort((b, a) => Math.hypot(s.v[(b + 1) % N][0] - s.v[b][0], s.v[(b + 1) % N][1] - s.v[b][1]) - Math.hypot(s.v[(a + 1) % N][0] - s.v[a][0], s.v[(a + 1) % N][1] - s.v[a][1])).forEach(i => {
        const t = s.el[i]; if (!t) return; const p = s.v[i], q = s.v[(i + 1) % N], dx = q[0] - p[0], dy = q[1] - p[1], d = Math.hypot(dx, dy), nx = dy / d, ny = -dx / d, W0 = cw(t.t, fs, t.k), hw = W0 / 2, hh = fs * 0.68, of = Math.abs(nx) * hw + Math.abs(ny) * fs * 0.67 + 9; let best = null;
        // the middle of the side, outside; if a label is there, along the side, then inside
        [1, -1].forEach(o => [0.5, 0.35, 0.65, 0.2, 0.8].forEach(f => { const x = x0 + (p[0] + dx * f) * u + nx * of * o, y = yb + (p[1] + dy * f) * u + ny * of * o; let nr = 0, c = (o < 0 ? 3 : 0) + Math.abs(f - 0.5) * 2; put.forEach(b => { const ox = hw + b[2] + 3 - Math.abs(x - b[0]), oy = hh + b[3] + 3 - Math.abs(y - b[1]); if (ox > 0 && oy > 0) c += 40 + Math.min(ox, oy); });
          for (let k = 0; k < N; k++) { const a = s.v[k], b = s.v[(k + 1) % N]; for (let z = 0; z <= 20; z++) { const X1 = x0 + (a[0] + (b[0] - a[0]) * z / 20) * u, Y1 = yb + (a[1] + (b[1] - a[1]) * z / 20) * u; if (Math.abs(X1 - x) < hw + 2 && Math.abs(Y1 - y) < hh + 1) { c += 12; break; } if (k !== i && !(z % 2) && Math.abs(X1 - x) < hw + 13 && Math.abs(Y1 - y) < hh + 13) nr = 4; } } c += nr; if (x - hw < 1 || x + hw > w - 1 || y - hh < 1 || y + hh > h - 1) c += 60; if (!best || c < best.c - 1e-6) best = { c, x, y }; }));
        put.push([best.x, best.y, hw, hh]); g += chip(`${pre}el${i}.`, best.x, best.y, t.t, fs, t.k); });
      if (s.tot) { const xr = x0 + Math.max(...s.v.map(p => p[0])) * u + 12; s.tot.forEach((t, i) => { if (t && rs[i] != null) g += chip(`${pre}tot${i}.`, xr, yb + (rs[i] + 0.5) * u, t.t, Math.min(fs, u * 0.8), t.k, { a: 'start' }); }); }
      if (s.num) cl.F.forEach(([r, c], i) => { if (i < s.num) g += `<text data-m="${pre}nu${i}." x="${X(c + 0.5)}" y="${Y(r + 0.5)}" font-size="${e1(u * 0.46)}" text-anchor="middle" dominant-baseline="central" font-weight="800" fill="#1d2733">${i + 1}</text>`; });
      (s.part || []).forEach((p, i) => { if (!p.t) return; const X0 = p.v.map(q => q[0]), Y0 = p.v.map(q => q[1]), a = Math.max(...X0) - Math.min(...X0); g += chip(`${pre}pt${i}.`, x0 + (Math.max(...X0) + Math.min(...X0)) / 2 * u, yb + (Math.max(...Y0) + Math.min(...Y0)) / 2 * u, p.t, Math.min(fs, Math.max(13, a * u / (cw(p.t, 1, 't') + 0.3))), p.tk || 'n'); });
      const xm = x0 + m.ox * u + m.W * u / 2; if (s.name) g += chip(`${pre}nm`, xm, yb - (m.t - fs * 1.35 - 6) - fs * 0.67 - 2, s.name, fs, 't');
      if (s.cap && side) g += chip(`${pre}cap`, x0 + m.ox * u + m.W * u + m.lb + 12, yb + m.H * u / 2, s.cap.t, fs, s.cap.k, { a: 'start' }); else if (s.cap) g += chip(`${pre}cap`, clamp(xm, cw(s.cap.t, fs, s.cap.k) / 2 + 3, w - 3 - cw(s.cap.t, fs, s.cap.k) / 2), y0 + Hm + mb - fs * 0.67 - 4, s.cap.t, fs, s.cap.k);
    });
    return { svg: g, W: w, H: h };
  }
  /* ---------------- the plans */
  const spn = (k, x) => `<span class="dm-${k}">${x}</span>`, bb = x => `<b>${x}</b>`;
  POLY.plan = (P, S0) => {
    const ARR = window.AwsajArr; if (!ARR || !ARR.kit || !P) return null; ARR.looks = ARR.looks || {}; ARR.looks.poly = polyScene;
    let S = (S0 || shapesNow()).filter(s => !s.paper);
    const W = ARR.words(P), t = W.t.replace(/\s+/g, ' '), at = W.at, V = ARR.vals(P), E = TK.EQ, ok = n => !V.length || V.some(x => near(x, n, 0.001)), okAll = a => a.every(ok);
    const pk = String(at || '').trim().match(/^\W*(true|false|yes|no)\b/i), claim = pk ? pk[1][0].toUpperCase() + pk[1].slice(1).toLowerCase() : null;
    if (!S.some(s => s.v && s.v.length)) S = []; else if (S.length > 1) { const q = S.filter(s => s.v && s.v.length === 4 && !s.ax); if (q.length === 1 && S.every(s => s === q[0] || s.v && s.v.length === 3)) S = q; }
    // no picture, only words: "A rectangle is 9 cm long and 4 cm wide." "A square has sides of 6 m."
    if (!S.length && /perimeter|\barea\b|(?:way|distance) around/i.test(t) && !/true|false|scale|enlarg|different|draw|joined|half of|fence costs|\btwice\b|circle|triangle|pentagon|hexagon|another|both/i.test(t)) {
      const N = '\\[?(\\d+)\\]?', U = '\\s*(cm|mm|km|m|in|ft|inches|feet|meters|centimeters|units?)', two = t.match(new RegExp(`${N}${U}(?: long| wide| tall)?(?:,| and| by| ×|\\.)*(?: it)?(?: is)? ${N}${U}`, 'i')), sq1 = /square/i.test(t) && !two && t.match(new RegExp(`(?:sides? (?:of|is|are)|each side is|square is) ${N}${U}`, 'i')), nu = (t.replace(/\[[^\]]*\]|\d+ square \w+|\bstep \d+/gi, '').match(/\d+/g) || []).length; const u = (two || sq1 || [])[2];
      if (two && nu <= 3 || sq1 && nu <= 2) { const a = +two?.[1] || +sq1[1], b = two ? +two[3] : a, C = Math.max(a, b), R = Math.min(a, b), k = { centimeters: 'cm', meters: 'm', inches: 'in', feet: 'ft', unit: '', units: '' }[u.toLowerCase()] ?? u.toLowerCase(); if (C / R < 7) S.push({ v: [[0, 0], [C, 0], [C, R], [0, R]], len: [C, R, C, R], giv: [true, true, true, true], miss: [null, null, null, null], unit: k, ax: true, rect: true, A: C * R, C, R, grid: false }); }
    }
    const wr = !S.length && !claim && t.match(/(\d+) (cm|m|ft|in)(?: long)?(?: and| by) (\d+) \2(?: wide)?\. (?:A (\d+) \2 by (\d+) \2 corner is cut out|A (?:pond|pool|patio|path) in it is (\d+) \2 by (\d+) \2)/i);
    if (wr) {
      const a = +wr[1], b = +wr[3], pond = !!wr[6], x = +(wr[4] || wr[6]), y = +(wr[5] || wr[7]), T = a * b, c = x * y, A = T - c, un = 'square ' + wr[2]; if (!(x < a && y < b && ok(A) && a <= 40)) return null; const [px, py] = pond ? [(a - x) / 2, (b - y) / 2] : [a - x, 0], big = [[0, 0], [a, 0], [a, b], [0, b]], cut = [[px, py], [px + x, py], [px + x, py + y], [px, py + y]], el = [null, null, { t: `${a} ${wr[2]}`, k: 'y' }, { t: `${b} ${wr[2]}`, k: 'y' }], B = o => ({ look: 'poly', S: [Object.assign({ v: big, el, paint: '#FFD8B5' }, o)] }), w = pond ? 'pond' : 'corner', sp = (k, x) => `<span class="dm-${k}">${x}</span>`;
      return { kind: 'cut', eq: d => `<b>area =</b> ${E.a(A, d)}`, steps: ARR.steps([{ say: `Think of the whole rectangle first.<br>${a} × ${b} = ${sp('o', T)}.`, D: B({ cap: { t: `whole ${T}`, k: 'o' } }), mv: [['in', 'el'], ['in', 'cap']] }, { say: `The ${w} is ${x} by ${y}.<br>${x} × ${y} = ${sp('g', c)}.`, D: B({ part: [{ v: cut, k: 'g', t: String(c) }], cap: { t: `whole ${T}`, k: 'o' } }), mv: [['in', 'pa'], ['in', 'pt']] }, { say: `Take away the ${w}.<br>${T} − ${c} = ${sp('a', A)} ${un}.` + E.end(`The ${w} is not part of the area.`, `Whole take away the ${w}.`), D: B({ part: [{ v: cut, k: 'g', t: String(c) }], cap: { t: `${A} ${un}`, k: 'a' } }), mv: [['in', 'cap']] }]) };
    }
    /* the parts of a shape, one color each: equal or not */
    if (S.length === 1 && S[0].cells && S[0].fl && S[0].fl.length > 1 && S[0].fl.length < 5 && /equal parts|parts equal|is each part|parts the same|thirds|halves|fourths/i.test(t) && !/split the|area of each|\bdraw\b|shade/i.test(t)) {
      const s = S[0], K = ['o', 'g', 'y', 'n'], fl = s.fl.slice().sort((a, b) => a[0][0] - b[0][0] || a[0][1] - b[0][1]), c = fl.map(x => x.length), eq = new Set(c).size === 1, v = fl.map(x => outline(x)); if (v.some(x => !x) || new Set(c).size === 1 && s.fl.length < 2) return null; const no = eq ? 'Equal' : 'Not equal', yn = claim ? (eq ? 'Yes' : 'No') : null; if (claim && /^(true|yes)$/i.test(claim) !== eq) return null; if (!claim && at && /equal/i.test(at) && /unequal|not equal/i.test(at) === eq) return null;
      const Z = (n, cp) => ({ look: 'poly', S: [{ v: s.v, gr: true, part: v.map((q, i) => ({ v: q, k: K[i], t: i < n ? String(c[i]) : null })), cap: cp }] }), sp = (k, x) => `<span class="dm-${k}">${x}</span>`;
      return { kind: 'parts', eq: d => `<b>${c.length} parts:</b> ${E.a(no.toLowerCase(), d)}`, steps: ARR.steps([{ say: `Equal parts have the same number of squares.<br>Count the first part: ${sp('o', c[0])}.`, D: Z(1), mv: [['light', 'pa0.'], ['in', 'pt0.']] }, { say: `Count every part: ${c.map((x, i) => sp(K[i] === 'n' ? 'o' : K[i], x)).join(', ')}.`, D: Z(9), mv: c.slice(1).map((_, i) => ['in', `pt${i + 1}.`]) }, { say: `${eq ? `Every part has ${c[0]} squares.` : 'The numbers are not all the same.'}<br>The parts are ${sp('a', no.toLowerCase())}.${yn ? ` ${sp('a', yn)}.` : ''}` + E.end(eq ? `${c.length} equal parts: each is 1 out of ${c.length}.` : 'Counting parts is not enough. Check the size.', 'Equal parts have the same area.'), D: Z(9, { t: no, k: 'a' }), mv: [['in', 'cap']] }]) };
    }
    if (!S.length || S.some(s => !s.v || !s.v.length) || S.length > 5) return null;
    const askP = /perimeter|(?:way|distance) around/i.test(t), askA = /\barea\b|how many (?:\w+ )?squares|count (?:all )?the squares|squares cover|number each square|how many tiles|use the split/i.test(t);
    const uu = /\b(?:in|=) (?:\w+ )?square (cm|m|mm|km|feet|inches)|(cm|mm|km|m)²|(?:perimeter|sides?|is|=)[^.?]*?\] ?(cm|m|mm|km|feet|inches)\b/i.exec(t), unit = (S[0].unit || (uu && (uu[1] || uu[2] || uu[3])) || (/1 square = 1 cm|each square is 1 cm/i.test(t) ? 'cm' : '')).toLowerCase(), un = unit ? ' ' + unit : ' units', sq = unit ? `square ${unit}` : /square units?/i.test(t) ? 'square units' : 'squares';
    const mk = (kind, eq, L) => ({ kind, eq: ARR.oneLine ? eq : eq, steps: ARR.steps(L) }), D = (...a) => ({ look: 'poly', S: a }), eqS = (w, u2) => (n => d => `<b>${w} =</b> ${E.a(n, d)}${u2 && u2.length < 3 && w.length < 6 ? ` <span class="eq-w">${u2}</span>` : ''}`);
    const pic = (s, o) => Object.assign({ v: s.v, gr: !!s.grid && s.sq !== false || undefined, name: s.name && S.length > 1 ? s.name.toUpperCase() : undefined }, o);
    const rowsOf = s => { const m = {}; s.cells.forEach(c => { m[c[0]] = (m[c[0]] || 0) + 1; }); return Object.keys(m).map(Number).sort((a, b) => a - b).map(r => m[r]); };
    const letter = (s, i) => s.name ? s.name.toUpperCase() : 'ABCDE'[i], hue = i => i % 2 ? 'g' : 'o';
    if (/symmetr|mirror|translat|reflect|enlarge|scale factor|right angle|parallel|volume|cube|bearing|coordinate|fraction|\b1\/\d|<sup>/i.test(t) || /\bdraw (?:a|2|two|any|lines?)\b(?!.*(?:rows and|make \d rows|make \d columns))/i.test(t) && !/step \d|split/i.test(t)) return null;
    /* 1 a growing pattern: how many squares in each step, what each step adds, the next step */
    const st = t.match(/step (\d+)/i);
    if (st && S.length >= 3 && S.every(s => s.cells && s.cells.length)) {
      const c = S.map(s => s.cells.length), d = c.slice(1).map((x, i) => x - c[i]), n = Math.max(...[...t.matchAll(/step (\d+)/gi)].map(m => +m[1])), k = n - S.length; if (!(k >= 1 && k <= 3) || !d.every(x => x === d[0] && x > 0)) return null;
      const seq = []; for (let i = 1; i <= k; i++) seq.push(c[c.length - 1] + d[0] * i); const end = seq[k - 1]; if (!ok(end) || claim) return null;
      const P0 = o => D(...S.map((s, i) => pic(s, { gr: true, all: hue(i), name: undefined, cap: o >= 1 ? { t: `${i + 1}: ${c[i]}`, k: 'n' } : null })));
      return mk('grow', eqS(`Step ${n}`, 'squares')(end), [{ say: `Count the squares in each step:<br>${c.map((x, i) => bb(x)).join(', ')}.`, D: P0(1), mv: S.map((s, i) => ['in', (i ? `s${i}` : '') + 'cap']) }, { say: `What changes? Each step has ${spn('o', d[0])} more.`, D: P0(1), mv: S.map((s, i) => ['light', (i ? `s${i}` : '') + 'rw']) },
        { say: `${seq.map((x, i) => `Step ${S.length + 1 + i}: ${x - d[0]} + ${spn('o', d[0])} = ${i === k - 1 ? spn('a', x) : bb(x)}`).join('.<br>')}.` + E.end(`Every step adds the same number.`, `Each step adds ${bb(d[0])}.`), D: P0(1) }]);
    }
    /* 2 shade more squares */
    const mo = t.match(/(?:area|make the area)\s*(?:of\s*)?(\d+) square/i);
    if (/shade \[?\s*\]?.*more|shade more/i.test(t) && S.length === 1 && S[0].cells && (mo || /make a square/i.test(t))) {
      const s = S[0], a = s.cells.length, C = Math.max(...s.v.map(p => p[0])), R = Math.max(...s.v.map(p => p[1])), n = mo ? +mo[1] : Math.max(C, R) ** 2, x = n - a; if (!(x > 0) || !ok(x)) return null; const on = new Set(s.cells.map(c => c.join())), add = [], put = (r, c) => { if (add.length < x && !on.has([r, c].join())) { on.add([r, c].join()); add.push([r, c]); } };
      const rr = mo ? R : Math.max(C, R), cc = mo ? C : rr; for (let r = 0; r < rr; r++) for (let c = 0; c < cc; c++) put(r, c); for (let c = cc; add.length < x && c < cc + 12; c++) for (let r = 0; r < rr; r++) put(r, c); if (add.length < x) return null;
      return mk('shade', d => `${E.g(a)}${E.op('+')}${E.a(x, d)}<span class="eq-op">=</span>${E.g(n)}`, [{ say: `Count the shaded squares: ${spn('o', a)}.`, D: D(pic(s, { all: 'o', num: a })), mv: [['pop', 'nu', { gap: 260 }]] }, { say: mo ? `We need ${spn('y', n)}. How many more?` : `A square has the same number of rows and columns: ${rr} rows of ${rr} = ${spn('y', n)}.`, D: D(pic(s, { all: 'o', box: mo ? null : [[0, 0], [rr, 0], [rr, rr], [0, rr]], cap: { t: `${a} + ? = ${n}`, k: 'y' } })), mv: [['in', 'cap,bx']] },
        { say: `Shade more and count on from ${a} to ${n}.<br>${n} − ${a} = ${spn('a', x)} more.` + E.end(`${a} + ${x} = ${n}`, `Count on to find how many more.`), D: D(pic(s, { all: 'o', add })), mv: [['pop', 'ad', { gap: 380 }]] }]);
    }
    /* 3 two or more shapes */
    if (S.length > 1) {
      const perC = askP && !/\barea\b/i.test(t); if (!perC && !(askA || /square units?/i.test(t))) return null; if (!perC && !S.every(s => s.cells)) return null; if (perC && !S.every(s => s.ax) || S.length > 4) return null;
      const val = s => perC ? rnd(s.len.reduce((a, b) => a + b, 0)) : s.cells.length, c = S.map(val), nm = S.map(letter), al = String(at || ''), word = perC ? 'perimeter' : 'area', big = /greate|larg|bigg|longe/i.test(t), small = /smalle|least/i.test(t), sel = t.match(/(area|perimeter) of (\d+)/i), notS = /\bnot\b/i.test(t); if (/part|same size|right\?|different from|difference|join|touch/i.test(t) && !/same area|greater area|same perimeter/i.test(t)) return null;
      let res, how; const L = [], many = (al.match(/true|false/gi) || []).length > 1;
      if (many) { res = nm.map((x, i) => `${x} is ${c[i]}`).join(', '); how = 'Now check each sentence.'; }
      else if (sel && !/true|circle one/i.test(t)) { const n = +sel[2], hit = nm.filter((x, i) => (c[i] === n) !== notS); if (!hit.length || hit.length === nm.length) return null; res = hit.join(' and '); how = `${hit.map(x => `${x} has ${notS ? c[nm.indexOf(x)] : n}`).join('. ')}.`; }
      else if (/order/i.test(t)) { const o = c.slice().sort((a, b) => big && !small ? b - a : a - b); res = o.join(', '); how = `${small || !big ? 'Smallest' : 'Greatest'} first.`; }
      else if (new Set(c).size === 1 || c.length === 2 && c[0] === c[1]) { res = /<, >/.test(t) ? `${nm[0]} = ${nm[1]}` : 'the same'; how = `${c.join(' = ')}.`; if (/greater|smaller/i.test(t) && !/<, >|same|\bgreater area than\b/i.test(t)) return null; }
      else if (/<, >/.test(t) && c.length === 2) { res = `${nm[0]} ${c[0] > c[1] ? '>' : '<'} ${nm[1]}`; how = `${c[0]} is ${c[0] > c[1] ? 'greater' : 'less'} than ${c[1]}.`; }
      else if (big || small || c.length === 2) { const m = (small && !big ? Math.min : Math.max)(...c), j = c.indexOf(m); if (c.filter(x => x === m).length > 1) return null; res = nm[j]; how = `${m} is the ${c.length > 2 ? (small && !big ? 'smallest' : 'greatest') : small && !big ? 'smaller' : 'greater'} ${word}.`; }
      else return null;
      if (V.length && !c.some(ok) || at && /^\W*[a-e]\b/i.test(al.trim()) && res.length === 1 && al.replace(/^\W*/, '')[0].toUpperCase() !== res) return null;
      const lo = nm.map(x => x), P0 = (k, a) => D(...S.map((s, i) => pic(s, Object.assign({ name: lo[i], cap: i < k ? { t: `${c[i]}`, k: a && res.split(/ and |, /).includes(nm[i]) ? 'a' : hue(i) } : null }, perC ? { walk: i < k ? s.v.length : 0, paint: '#fff' } : { all: i < k ? hue(i) : null })))), pre = i => i ? `s${i}` : '';
      S.forEach((s, i) => { const rw = !perC && rowsOf(s); L.push({ say: perC ? `${nm[i]}: add every side.<br>${s.len.map(fm).join(' + ')} = ${spn(hue(i), c[i])}.` : `${nm[i]}: count the squares. ${s.rect && rw.length > 1 && rw.length < 8 ? `${rw.length} rows of ${rw[0]} = ` : rw.length > 1 && rw.length < 7 ? `${rw.join(' + ')} = ` : ''}${spn(hue(i), c[i])}.`, D: P0(i + 1), mv: perC ? [['draw', pre(i) + 'e'], ['in', pre(i) + 'cap']] : [['pop', pre(i) + 'rw', { gap: Math.min(200, 2400 / c[i]) }], ['in', pre(i) + 'cap']] }); });
      L.push({ say: `${how}<br>${spn('a', res)}${claim && !/<, >/.test(t) ? '' : ''}.` + E.end(perC ? 'Perimeter is the way around.' : 'Area is how many squares cover the shape.', perC ? 'Add every side. Then compare.' : 'Count the squares. Then compare.'), D: P0(9, true), mv: [['in', S.map((s, i) => pre(i) + 'cap').join(',')]] });
      return mk('compare', d => `<b>${word}:</b> ${E.a(res, d)}`, L);
    }
    const s = S[0], n = s.v.length, len = s.len, Pm = rnd(len.reduce((a, b) => a + b, 0)), lab = (i, k, u2) => ({ t: fm(len[i]) + (u2 && unit && n <= 4 ? ' ' + unit : ''), k: k || 'y' }), mis = len.map((_, i) => i).filter(i => s.miss[i] || (!s.giv[i] && !s.grid && n > 4 && s.ax)), M1 = mis.filter(i => s.miss[i]);
    const cl = claim ? (r, w) => `<br>${spn('a', claim)}. ${w || ''}` : () => '';
    /* how a side that is not written is found: from the sides across from it */
    const find = i => { const h = near(s.v[i][1], s.v[(i + 1) % n][1]), J = s.v.map((_, j) => j).filter(j => near(s.v[j][1], s.v[(j + 1) % n][1]) === h), sg = j => { const a = s.v[j], b = s.v[(j + 1) % n]; return Math.sign(h ? b[0] - a[0] : b[1] - a[1]); }, op = J.filter(j => sg(j) !== sg(i)), sm = J.filter(j => sg(j) === sg(i) && j !== i); return op.length === 1 && sm.length ? { t: `${fm(len[op[0]])} − ${sm.map(j => fm(len[j])).join(' − ')} = `, op, sm } : !sm.length ? { t: `${op.map(j => fm(len[j])).join(' + ')} = `, op, sm } : null; };
    /* 4 a side is the answer: "Find a." or "The perimeter is 26 cm. Find the width." */
    const pg = t.match(/perimeter (?:is|of|=) ?(\d+)/i);
    if (pg && s.rect && /find (?:the )?(?:width|length|missing|side|a\b)|how (?:long|wide)/i.test(t) && near(+pg[1], Pm)) {
      const g = s.giv.findIndex(Boolean), a = g < 0 ? null : len[g], b = g < 0 ? null : len[(g + 1) % 4]; if (a == null || !ok(b)) return null; const el = (k, kb) => len.map((x, i) => i % 2 === g % 2 ? { t: fm(a) + un, k: k || 'y' } : { t: kb ? fm(b) + un : '?', k: kb || 'q' }), T = +pg[1];
      return mk('side', d => `<b>side =</b> ${E.a(fm(b), d)}<span class="eq-w">${unit}</span>`, [{ say: `The perimeter is ${spn('y', T)}: all 4 sides.<br>2 sides are ${spn('y', a)}.`, D: D(pic(s, { el: el(), paint: '#fff', walk: 0 })), mv: [['draw', 'out'], ['in', 'el']] }, { say: `Take away the 2 sides we know.<br>2 × ${a} = ${2 * a}. ${T} − ${2 * a} = ${bb(T - 2 * a)}.`, D: D(pic(s, { el: el('o'), paint: '#fff', walk: 0, cap: { t: `${T - 2 * a} for 2 sides`, k: 'g' } })), mv: [['in', 'cap']] },
        { say: `The other 2 sides are the same.<br>${T - 2 * a} ÷ 2 = ${spn('a', fm(b))}.` + E.end('Opposite sides are the same length. So the rest is shared by 2 equal sides.', 'Take away 2 sides. Then halve.'), D: D(pic(s, { el: el('o', 'a'), paint: '#fff', walk: 0 })), mv: [['in', 'el']] }]);
    }
    if (!askA && M1.length === 1 && /find a\b|find the missing (?:side|length)|missing side/i.test(t) && !/perimeter = |find the perimeter|the perimeter is/i.test(t)) {
      const i = M1[0], f = find(i); if (!f || !ok(len[i])) return null; const nm = s.miss[i], el = k => len.map((x, j) => j === i ? { t: k ? fm(x) : nm, k: k ? 'a' : 'q' } : s.giv[j] ? { t: fm(x), k: f.op.includes(j) ? 'o' : f.sm.includes(j) ? 'g' : 'n' } : null);
      const one = f.op.length === 1; return mk('miss', d => `<b>${nm === '?' ? 'side' : nm} =</b> ${E.a(fm(len[i]), d)}<span class="eq-w">${unit}</span>`, [{ say: `Find ${nm === '?' ? 'the missing side' : bb(nm)}. Look at the sides that go the same way.`, D: D(pic(s, { el: el(), paint: '#fff', walk: 0, hot: [i] })), mv: [['draw', `e${i}.`], ['in', 'el']] },
        { say: one ? `The long side is ${spn('o', fm(len[f.op[0]]))}. The short sides across from it make the same length.` : `This side is as long as the sides across from it: ${f.op.map(j => spn('o', fm(len[j]))).join(' and ')}.`, D: D(pic(s, { el: el(), paint: '#fff', walk: 0, hot: [i] })), mv: [['light', f.op.concat(f.sm).map(j => `el${j}.`)[0]]] },
        { say: `${f.t}${spn('a', fm(len[i]))}${un}.` + E.end(one ? `Check: ${f.sm.map(j => fm(len[j])).join(' + ')} + ${fm(len[i])} = ${fm(len[f.op[0]])}.` : 'Opposite sides cover the same length.', one ? 'Long side take away the short side.' : 'Add the sides across from it.'), D: D(pic(s, { el: el(1), paint: '#fff', walk: 0, hot: [i] })), mv: [['in', `el${i}.`]] }]);
    }
    if (!askA && M1.length === 2 && /find (?:the missing lengths |side )?a and (?:side )?b/i.test(t)) {
      const F = M1.map(find); if (F.some(f => !f) || !okAll(M1.map(i => len[i]))) return null; const el = k => len.map((x, j) => { const q = M1.indexOf(j); return q >= 0 ? { t: q < k ? fm(x) : s.miss[j], k: q < k ? 'a' : 'q' } : s.giv[j] ? { t: fm(x), k: F[0].op.concat(F[0].sm).includes(j) ? 'o' : 'g' } : null; }), z = k => D(pic(s, { el: el(k), paint: '#fff', walk: 0, hot: M1.slice(0, 2) }));
      const say = q => `${bb(s.miss[M1[q]])}: ${F[q].op.length === 1 && F[q].sm.length ? 'long side take away the short side' : 'add the sides across from it'}.<br>${F[q].t}${spn('a', fm(len[M1[q]]))}${un}.`;
      return mk('miss', d => `<b>${s.miss[M1[0]]} =</b> ${E.a(fm(len[M1[0]]), d)} <b>${s.miss[M1[1]]} =</b> ${E.a(fm(len[M1[1]]), d)}`, [{ say: `Find ${bb(s.miss[M1[0]])} and ${bb(s.miss[M1[1]])}.<br>Look at the sides that go the same way: across, or up and down.`, D: z(0), mv: [['draw', 'e'], ['in', 'el']] }, { say: say(0), D: z(1), mv: [['light', F[0].op.map(j => `el${j}.`)[0]], ['in', `el${M1[0]}.`]] }, { say: say(1) + E.end('Opposite sides cover the same length.', 'Use the sides across from it.'), D: z(2), mv: [['light', F[1].op.map(j => `el${j}.`)[0]], ['in', `el${M1[1]}.`]] }]);
    }
    /* the walk round a shape */
    const perSteps = (own, fin) => {
      const L = [], ms = s.ax && !s.grid ? mis.filter(i => find(i)) : [], el0 = k => len.map((x, i) => k || s.giv[i] ? { t: fm(x), k: 'y' } : s.grid ? null : n > 4 || M1.includes(i) ? { t: s.miss[i] || '?', k: 'q' } : null), same = len.every(x => near(x, len[0])), pc = o => D(pic(s, Object.assign({ paint: '#fff' }, o)));
      if (own) L.push({ say: `Perimeter is the way around the shape.<br>${s.grid ? 'Count along each side.' : `It has ${bb(n)} sides.`}`, D: pc({ el: el0(), walk: 0 }), mv: [['draw', 'out'], ['in', 'el']] });
      const known = new Set(len.map((_, i) => i).filter(i => s.giv[i])); if (ms.length && ms.length < 4 && n > 4) { L.push({ say: `Find the side${ms.length > 1 ? 's' : ''} with no number.<br>${ms.map(i => `${find(i).t}${spn('g', fm(len[i]))}`).join('.<br>')}.`, D: pc({ el: len.map((x, i) => ms.includes(i) ? { t: fm(x), k: 'g' } : { t: fm(x), k: 'y' }), walk: 0, hot: ms }), mv: [['draw', ms.map(i => `e${i}.`)[0]], ['in', ms.map(i => `el${i}.`).join(',')]] }); void known; }
      if (same && n !== 4 || same && n === 4) { L.push({ say: `All ${n} sides are the same: ${spn('y', fm(len[0]))}${un}.`, D: pc({ el: el0(1), walk: n }), mv: [['draw', 'e'], ['in', 'el']] }); return { L, sum: `${n} × ${fm(len[0])}` }; }
      const h = Math.ceil(n / 2), sum = a => rnd(a.reduce((x, y) => x + y, 0)), wel = k => len.map((x, i) => i < k ? { t: fm(x), k: hue(i) } : el0(ms.length)[i]);
      L.push({ say: `Start at a corner. Go along each side.<br>${len.slice(0, h).map((x, i) => spn(hue(i), fm(x))).join(' + ')} = ${bb(fm(sum(len.slice(0, h))))} so far.`, D: pc({ el: wel(h), walk: h }), mv: len.slice(0, h).flatMap((_, i) => [['draw', `e${i}.`], ['in', `el${i}.`]]) });
      L.push({ say: `Go on, back to the start.<br>${len.slice(h).map((x, i) => spn(hue(i + h), fm(x))).join(' + ')} = ${bb(fm(sum(len.slice(h))))}.`, D: pc({ el: wel(n), walk: n }), mv: len.slice(h).flatMap((_, i) => [['draw', `e${i + h}.`], ['in', `el${i + h}.`]]) }); void fin;
      return { L, sum: `${fm(sum(len.slice(0, h)))} + ${fm(sum(len.slice(h)))}`, h };
    };
    const wEnd = () => D(pic(s, { paint: '#fff', el: len.map((x, i) => ({ t: fm(x), k: len.every(y => near(y, len[0])) ? 'y' : hue(i) })), walk: n, cap: { t: `${fm(Pm)}${un}`, k: 'a' } }));
    /* the squares, row by row */
    const rowSteps = () => {
      const r = rowsOf(s), R = r.length, L = [], tot = k => r.map((x, i) => i < k ? { t: String(x), k: hue(i) } : null), z = (k, o) => D(pic(s, Object.assign({ gr: true, rows: k, tot: tot(k) }, o))); if (R > 12) return null;
      L.push({ say: `Area is how many squares cover the shape.<br>Count the first row: ${spn('o', r[0])}.`, D: z(1), mv: [['pop', 'rw0.', { gap: 220 }], ['in', 'tot0.']] });
      if (R > 1) L.push({ say: `Count every row: ${r.map((x, i) => spn(hue(i), x)).join(', ')}.`, D: z(R), mv: r.slice(1).flatMap((x, i) => [['pop', `rw${i + 1}.`, { gap: Math.min(200, 1500 / x) }], ['in', `tot${i + 1}.`]]) });
      return { L, r, sum: s.rect && R > 1 ? `${R} × ${r[0]}` : r.join(' + '), z };
    };
    const A = rnd(s.A);
    /* 5 area and perimeter of one shape */
    const splitRects = () => {      // cut into rectangles: the lesson's own cut when its areas say so
      if (!s.ax || s.rect && !(s.fl && s.fl.length === 2)) return null; const cuts = [], box = (x, y, x2, y2) => ({ v: [[x, y], [x2, y], [x2, y2], [x, y2]], w: rnd(x2 - x), h: rnd(y2 - y), a: rnd((x2 - x) * (y2 - y)) });
      if (s.fl && s.fl.length === 2) { const q = s.fl.map(c => { const X = c.map(k => k[1]), Y = c.map(k => k[0]); return box(Math.min(...X), Math.min(...Y), Math.max(...X) + 1, Math.max(...Y) + 1); }); if (near(q[0].a + q[1].a, A) && q.every((p, i) => p.a === s.fl[i].length)) cuts.push(q.sort((a, b) => a.v[0][0] + a.v[0][1] - b.v[0][0] - b.v[0][1])); }
      const ys = [...new Set(s.v.map(p => p[1]))].sort((a, b) => a - b), xs = [...new Set(s.v.map(p => p[0]))].sort((a, b) => a - b), slab = hz => { const K = hz ? ys : xs, O = hz ? xs : ys, B = []; for (let i = 0; i + 1 < K.length; i++) { const m = (K[i] + K[i + 1]) / 2, on = []; for (let j = 0; j + 1 < O.length; j++) { const q = (O[j] + O[j + 1]) / 2; if (hz ? inside(s.v, q, m) : inside(s.v, m, q)) { if (on.length && near(on[on.length - 1][1], O[j])) on[on.length - 1][1] = O[j + 1]; else on.push([O[j], O[j + 1]]); } } on.forEach(([a, b]) => { const l = B.find(o => near(o[2], a) && near(o[3], b) && near(o[1], K[i])); if (l) l[1] = K[i + 1]; else B.push([K[i], K[i + 1], a, b]); }); } return B.map(([a, b, c, d]) => hz ? box(c, a, d, b) : box(a, c, b, d)); };
      if (!s.rect) cuts.push(slab(true), slab(false)); const g = cuts.filter(c => c.length >= 2 && c.length <= 3 && near(c.reduce((a, p) => a + p.a, 0), A, 0.01)); return g.find(c => c.every(p => V.includes(p.a))) || g[0] || null;
    };
    const splitSteps = () => {
      const C = splitRects(); if (!C) return null; const NM = ['A', 'B', 'C'], K = ['o', 'g', 'y'], pt = k => C.map((p, i) => ({ v: p.v, k: K[i], t: i < k ? `${NM[i]} ${fm(p.a)}` : NM[i], tk: 'n' })), el = len.map((x, i) => s.grid && !s.giv[i] && s.sq !== false ? null : { t: fm(x), k: 'y' }), z = k => D(pic(s, { part: pt(k), el, gr: s.grid ? true : undefined }));
      return { L: [{ say: `Split the shape into ${bb(C.length)} rectangles: ${C.map((p, i) => spn(K[i], NM[i])).join(' and ')}.`, D: z(0), mv: C.map((p, i) => ['in', `pa${i}.,pt${i}.`]) }].concat(C.length === 2 ? C.map((p, i) => ({ say: `Area of ${NM[i]}: ${s.cells || s.grid ? `${fm(p.h)} rows of ${fm(p.w)}` : `${fm(p.w)} by ${fm(p.h)}`}.<br>${s.cells || s.grid ? `${fm(p.h)} × ${fm(p.w)}` : `${fm(p.w)} × ${fm(p.h)}`} = ${spn(K[i], fm(p.a))}.`, D: z(i + 1), mv: [['light', `pa${i}.`], ['in', `pt${i}.`]] })) : [{ say: C.map((p, i) => `${NM[i]}: ${fm(p.w)} × ${fm(p.h)} = ${spn(K[i], fm(p.a))}`).join('.<br>') + '.', D: z(3), mv: C.map((p, i) => ['in', `pt${i}.`]) }]), sum: C.map(p => fm(p.a)).join(' + '), z, C };
    };
    const whyS = 'The parts cover the whole shape.', capA = z => { const d = JSON.parse(JSON.stringify(z)); d.S[0].cap = { t: `${fm(A)} ${sq}`, k: 'a' }; return d; };
    if (askP && askA && !/inside a shape|is the distance/i.test(t)) {
      if (!ok(A) || !ok(Pm) || !s.ax || claim) return null; const a = s.rect ? null : splitSteps(); if (!s.rect && !a) return null; const w = s.v.length && len[0], h = len[1], el = len.map((x, i) => i < 2 ? lab(i, 'y', 1) : null), hb = !s.rect ? 0 : 1, L = [];
      if (hb) L.push({ say: `Area is the space inside.<br>${fm(h)} rows of ${fm(w)} squares.`, D: D(pic(s, { gr: s.grid || Number.isInteger(w) && Number.isInteger(h) && w <= 20, el, rows: h <= 14 ? h : undefined })), mv: [['pop', 'rw', { gap: Math.min(80, 2400 / A) }]] }, { say: `${fm(w)} × ${fm(h)} = ${spn('a', fm(A))} ${sq}.`, D: D(pic(s, { gr: true, el, rows: h <= 14 ? h : undefined, cap: { t: `Area ${fm(A)}`, k: 'a' } })), mv: [['in', 'cap']] });
      else { L.push(...a.L.slice(0, 1), { say: `${a.C.map((p, i) => `${'ABC'[i]}: ${fm(p.w)} × ${fm(p.h)} = ${fm(p.a)}`).join('. ')}.<br>${a.sum} = ${spn('a', fm(A))} ${sq}.`, D: Object.assign({}, a.z(3), { S: [Object.assign({}, a.z(3).S[0], { cap: { t: `Area ${fm(A)}`, k: 'a' } })] }), mv: [['in', 'pt'], ['in', 'cap']] }); }
      const p = perSteps(false); L.push({ say: `Perimeter is the way around.<br>Add every side: ${len.map((x, i) => spn(hue(i), fm(x))).join(' + ')}.`, D: D(pic(s, { paint: '#fff', walk: n, el: len.map((x, i) => ({ t: fm(x), k: hue(i) })) })), mv: len.flatMap((_, i) => [['draw', `e${i}.`]]) }); void p;
      L.push({ say: `The perimeter is ${spn('a', fm(Pm))}${un}.` + E.end('Area covers the inside. Perimeter goes around.', `Area is inside. Perimeter is around.`), D: wEnd(), mv: [['in', 'cap']] });
      return mk('both', d => `<span style="font-size:.76em"><b>area</b> ${E.a(fm(A), d)} <b>perimeter</b> ${E.a(fm(Pm), d)}</span>`, L);
    }
    if (askP) {
      if (!ok(Pm) || pg && !claim && !/true|false|right\?|wrong|correct/i.test(t) && near(+pg[1], Pm) || n > 12 || /number of squares|inside is|means/i.test(t)) return null;
      const w = perSteps(true, true); w.L.push({ say: `${w.sum} = ${spn('a', fm(Pm))}.<br>The perimeter is ${spn('a', fm(Pm) + un)}.${cl()}` + E.end(n > 4 ? 'Every side counts once. None is missed.' : 'Perimeter is the way around.', `Add every side to find the perimeter.`), D: wEnd(), mv: [['in', 'cap']] });
      return mk('perim', eqS('perimeter', unit || 'units')(fm(Pm)), w.L);
    }
    if (!askA) return null;
    /* 6 whole − cut-out */
    const HF = s.v.length ? (s.grid ? cellsOf(s.v) : { F: [], H: [], O: [] }) : null;
    if (/cut-?out/i.test(t) && n === 6 && s.ax && ok(A)) {
      const Wd = Math.max(...s.v.map(p => p[0])), Hd = Math.max(...s.v.map(p => p[1])), wh = rnd(Wd * Hd), co = rnd(wh - A), c = [[0, 0], [Wd, 0], [0, Hd], [Wd, Hd]].find(([x, y]) => !s.v.some(p => near(p[0], x) && near(p[1], y))), rv = s.v.find((p, i) => { const a = s.v[(i + n - 1) % n], b = s.v[(i + 1) % n]; return (p[0] - a[0]) * (b[1] - p[1]) - (p[1] - a[1]) * (b[0] - p[0]) < 0; }); if (!c || !rv) return null; const cw2 = rnd(Math.abs(c[0] - rv[0])), ch = rnd(Math.abs(c[1] - rv[1])), bx = [[0, 0], [Wd, 0], [Wd, Hd], [0, Hd]], cv = [[Math.min(c[0], rv[0]), Math.min(c[1], rv[1])], [Math.max(c[0], rv[0]), Math.min(c[1], rv[1])], [Math.max(c[0], rv[0]), Math.max(c[1], rv[1])], [Math.min(c[0], rv[0]), Math.max(c[1], rv[1])]], el = len.map(x => ({ t: fm(x), k: 'y' }));
      return mk('cut', eqS('area', sq)(fm(A)), [{ say: `Think of the whole rectangle first.<br>${fm(Wd)} × ${fm(Hd)} = ${spn('o', fm(wh))}.`, D: D(pic(s, { box: bx, el, cap: { t: `whole ${fm(wh)}`, k: 'o' } })), mv: [['in', 'bx'], ['in', 'cap']] }, { say: `The cut-out is ${fm(cw2)} by ${fm(ch)}.<br>${fm(cw2)} × ${fm(ch)} = ${spn('g', fm(co))}.`, D: D(pic(s, { box: bx, part: [{ v: cv, k: 'g', t: fm(co) }], el })), mv: [['in', 'pa'], ['in', 'pt']] },
        { say: `Whole − cut-out: ${fm(wh)} − ${fm(co)} = ${spn('a', fm(A))} ${sq}.` + E.end('Take away the part that is not there.', 'Whole take away the cut-out.'), D: D(pic(s, { el, cap: { t: `${fm(A)} ${sq}`, k: 'a' } })), mv: [['in', 'cap']] }]);
    }
    /* 7 an estimate: whole squares, then the part squares put together */
    if (/estimate/i.test(t) && s.curve && HF) {
      const F = HF.F.length, Oc = HF.H.length + HF.O.length, est = F + Math.round(Oc / 2), m = t.match(/1 square is (\d+)/) || t.match(/that is (\d+)/i), k = m && /×|m²|about/.test(t) ? +(t.match(/(\d+) m²/) || m)[1] : 1; const rg = String(at).replace(/,/g, '').match(/accept (\d+) to (\d+)/), v = est * k; if (rg ? !(v >= +rg[1] && v <= +rg[2]) : V.length && !V.some(x => Math.abs(x - v) <= 0.001)) return null; if (claim || /circle/i.test(t)) return null;
      return mk('estimate', d => `<b>area is about</b> ${E.a(v.toLocaleString('en-US'), d)}`, [{ say: `Count the whole squares first: ${spn('o', F)}.`, D: D(pic(s, { gr: true, curve: 1, all: 'o' })), mv: [['pop', 'rw', { gap: Math.min(200, 3000 / F) }]] }, { say: `Then the part squares: ${spn('g', Oc)}.<br>2 parts make about 1 whole. ${Oc} ÷ 2 is about ${bb(Math.round(Oc / 2))}.`, D: D(pic(s, { gr: true, curve: 1, all: 'o', half: 'all' })), mv: [['pop', 'hf', { gap: Math.min(200, 3000 / Oc) }]] },
        { say: `${F} + ${Math.round(Oc / 2)} = ${k > 1 ? bb(est) : spn('a', est)} squares.<br>${k > 1 ? `Each is ${k}. ${est} × ${k} = ${spn('a', v.toLocaleString('en-US'))}.` : `The area is about ${spn('a', est)} ${sq}.`}` + E.end('Some parts are big and some are small.', 'Whole squares first. Then the parts.'), D: D(pic(s, { gr: true, curve: 1, all: 'o', half: 'all', cap: { t: `about ${v.toLocaleString('en-US')}`, k: 'a' } })), mv: [['in', 'cap']] }]);
    }
    if (s.curve || !ok(A)) return null;
    /* 8 whole squares and half squares */
    if (HF && HF.H.length && !HF.O.length && (/half|count/i.test(t) || !(n === 3 || n === 4)) && HF.F.length + HF.H.length < 60) {
      const F = HF.F.length, H = HF.H.length, hv = H / 2; return mk('half', eqS('area', sq)(fm(A)), [...(F ? [{ say: `Count the whole squares: ${spn('o', F)}.`, try: { ask: `Count the whole squares: [[${F}]].` }, D: D(pic(s, { gr: true, all: 'o', num: F })), mv: [['pop', 'nu', { gap: Math.min(260, 3000 / F) }]] }] : []), { say: `Count the half squares: ${spn('g', H)}.<br>2 halves make 1 whole, so ${H} halves make ${bb(fm(hv))}.`, try: Number.isInteger(hv) ? { ask: `Count the half squares: [[${H}]].<br>2 halves make 1 whole. All the halves make [[${hv}]] whole ${hv === 1 ? 'square' : 'squares'}.`, hint: 'Count 1 part square at a time. 2 halves make 1 whole.' } : undefined, D: D(pic(s, { gr: true, all: F ? 'o' : null, half: true })), mv: [['pop', 'hf', { gap: 380 }]] },
        { say: `${F ? `${F} + ${fm(hv)} = ` : ''}${spn('a', fm(A))}.<br>The area is ${spn('a', fm(A))} ${sq}.${cl()}` + E.end('2 half squares cover the same as 1 square.', '2 halves make 1 whole square.'), D: D(pic(s, { gr: true, all: F ? 'o' : null, half: true, cap: { t: `${fm(A)} ${sq}`, k: 'a' } })), mv: [['in', 'cap']] }]);
    }
    /* 9 a triangle is half of a rectangle; a parallelogram makes a rectangle */
    if (n === 3) {
      const i = [0, 1, 2].find(i => near(s.v[i][1], s.v[(i + 1) % 3][1])); if (i == null) return null; const a = s.v[i], b = s.v[(i + 1) % 3], c = s.v[(i + 2) % 3], x1 = Math.min(a[0], b[0]), x2 = Math.max(a[0], b[0]), bs = rnd(x2 - x1), hg = rnd(Math.abs(c[1] - a[1])), rt = near(c[0], x1) || near(c[0], x2), bx = [[x1, Math.min(a[1], c[1])], [x2, Math.min(a[1], c[1])], [x2, Math.max(a[1], c[1])], [x1, Math.max(a[1], c[1])]]; if (c[0] < x1 - 0.01 || c[0] > x2 + 0.01 || !Number.isInteger(bs * 2) || !Number.isInteger(hg * 2)) return null;
      const T = rnd(bs * hg), el = [0, 1, 2].map(j => j === i ? { t: fm(bs), k: 'o' } : null), hh = [c[0], c[1], c[0], a[1], fm(hg)], z = o => D(pic(s, Object.assign({ gr: s.grid || undefined, box: bx, el, hh, paint: '#FFD8B5' }, o)));
      return mk('tri', eqS('area', sq)(fm(A)), [{ say: `The base is ${spn('o', fm(bs))}. The height is ${spn('g', fm(hg))}.`, D: z({ box: null }), mv: [['in', 'el'], ['draw', 'hh'], ['in', 'hl']] }, { say: `Draw the rectangle around it.<br>${fm(bs)} × ${fm(hg)} = ${bb(fm(T))}.`, D: z({ cap: { t: `rectangle ${fm(T)}`, k: 'n' } }), mv: [['in', 'bx'], ['in', 'cap']] },
        { say: `The triangle is half of the rectangle.<br>${fm(T)} ÷ 2 = ${spn('a', fm(A))} ${sq}.${cl()}` + E.end(rt ? '2 of these triangles make the rectangle.' : 'Each side of the height is half of its own rectangle.', 'A triangle is half of its rectangle.'), D: z({ cap: { t: `${fm(A)} ${sq}`, k: 'a' } }), mv: [['light', 'out'], ['in', 'cap']] }]);
    }
    if (n === 4 && !s.ax) {
      const tp = s.v.filter(p => near(p[1], s.v[0][1])).sort((a, b) => a[0] - b[0]), bt = s.v.filter(p => !near(p[1], s.v[0][1])).sort((a, b) => a[0] - b[0]); if (tp.length !== 2 || bt.length !== 2 || !near(bt[0][1], bt[1][1]) || !near(tp[1][0] - tp[0][0], bt[1][0] - bt[0][0])) return null; const bs = rnd(tp[1][0] - tp[0][0]), hg = rnd(bt[0][1] - tp[0][1]), dx = tp[0][0] - bt[0][0]; if (!dx || Math.abs(dx) > bs) return null;
      const el = s.v.map((p, i) => near(p[1], s.v[(i + 1) % 4][1]) && !near(p[1], s.v[0][1]) ? { t: fm(bs), k: 'o' } : null), xk = dx > 0 ? tp[0][0] : tp[1][0], tri = dx > 0 ? [bt[0], tp[0], [xk, bt[0][1]]] : [bt[1], tp[1], [xk, bt[0][1]]], mv = tri.map(p => [p[0] + (dx > 0 ? bs : -bs), p[1]]), xr = dx > 0 ? xk : xk - bs, R = [[xr, tp[0][1]], [xr + bs, tp[0][1]], [xr + bs, bt[0][1]], [xr, bt[0][1]]], hh = [xk, tp[0][1], xk, bt[0][1], fm(hg)];
      return mk('para', eqS('area', sq)(fm(A)), [{ say: `The base is ${spn('o', fm(bs))}. The height is ${spn('g', fm(hg))}. The height goes straight up.`, D: D(pic(s, { gr: s.grid || undefined, el, hh })), mv: [['in', 'el'], ['draw', 'hh'], ['in', 'hl']] }, { say: 'Cut off the triangle at the end.', D: D(pic(s, { gr: s.grid || undefined, el, part: [{ v: tri, k: 'g' }] })), mv: [['in', 'pa']] }, { say: 'Move it to the other end. Now it is a rectangle.', D: D({ v: R, gr: s.grid || undefined, el: [null, { t: fm(hg), k: 'g' }, { t: fm(bs), k: 'o' }, null], part: [{ v: mv, k: 'g' }], mv: tri, box: R.concat([]) }), try: ARR.try.slide(D({ v: R, gr: s.grid || undefined, el: [null, null, { t: fm(bs), k: 'o' }, null], part: [{ v: mv, k: 'g' }], mv: tri, box: R.concat([]) }), 'Drag the triangle to the other end. Make a rectangle.', dx > 0 ? -bs : bs, Math.abs(dx)), mv: [['slide', 'pa', { dx: dx > 0 ? -bs : bs, w: Math.abs(dx) }]] },
        { say: `The area is the same: base × height.<br>${fm(bs)} × ${fm(hg)} = ${spn('a', fm(A))} ${sq}.${cl()}` + E.end('The cut part moved. Nothing was added.', 'Parallelogram: base times height.'), D: D({ v: R, gr: s.grid || undefined, el: [null, { t: fm(hg), k: 'g' }, { t: fm(bs), k: 'o' }, null], cap: { t: `${fm(A)} ${sq}`, k: 'a' } }), mv: [['in', 'cap']] }]);
    }
    /* 10 a missing side of a rectangle from its area */
    const ag = t.match(/area (?:is|of|=) (\d+)/i);
    if (ag && s.rect && near(+ag[1], A) && /missing|find the (?:side|width|length)|how (?:wide|long)/i.test(t)) {
      const b = [s.R, s.C].find(x => V.length && V.includes(x) && (t.replace(/\[[^\]]*\]/g, ' ').match(/\d+/g) || []).map(Number).includes(rnd(A / x))) ; if (!b) return null; const a = rnd(A / b), k = s.R === a ? s : Object.assign({}, s, { v: [[0, 0], [b, 0], [b, a], [0, a]] });
      return mk('side', d => `${E.g(a)}${E.op('×')}${E.a(b, d)}<span class="eq-op">=</span>${E.g(fm(A))}`, [{ say: `The area is ${spn('y', fm(A))} ${sq}. One side is ${spn('y', a)}.`, D: D({ v: k.v, gr: true, el: [{ t: '?', k: 'q' }, null, null, { t: String(a), k: 'y' }] }), mv: [['in', 'el']] }, { say: `${a} rows make ${fm(A)}. How many squares are in each row?<br>${a} × ? = ${fm(A)}`, D: D({ v: k.v, gr: true, rows: a, el: [{ t: '?', k: 'q' }, null, null, { t: String(a), k: 'y' }] }), mv: [['pop', 'rw', { gap: Math.min(100, 2400 / A) }]] },
        { say: `${fm(A)} ÷ ${a} = ${spn('a', b)}. The side is ${spn('a', b)}${un}.` + E.end(`Check: ${a} × ${b} = ${fm(A)}.`, 'Area divided by one side.'), D: D({ v: k.v, gr: true, rows: a, el: [{ t: fm(b) + un, k: 'a' }, null, null, { t: String(a), k: 'y' }] }), mv: [['in', 'el0.']] }]);
    }
    /* 11 split into rectangles */
    if ((/A \+ B|\bA = |each part|split|into rectangles|L.?shape|compound/i.test(t) || !s.grid && !s.rect) && !(s.rect && !(s.fl && s.fl.length === 2))) {
      const q = splitSteps(); if (q) { q.L.push({ say: `Add the parts: ${q.sum} = ${spn('a', fm(A))} ${sq}.${cl()}` + E.end(whyS, 'Split the shape. Then add the parts.'), D: capA(q.z(3)), mv: [['in', 'cap']] }); return mk('split', eqS('area', sq)(fm(A)), q.L); }
    }
    /* 12 count the squares row by row; a rectangle: rows × how many in a row */
    if (s.rect && !s.cells && Number.isInteger(s.C) && Number.isInteger(s.R) && s.C <= 20 && s.R <= 14) { s.cells = cellsOf(s.v).F; s.grid = true; s.sq = true; }
    if (s.cells && s.cells.length <= 150) {
      const q = rowSteps(); if (!q) return null; const el = s.rect && s.giv.some(Boolean) ? len.map((x, i) => i === 0 || i === 3 ? lab(i, 'y', 1) : null) : null; if (el) q.L.forEach(x => { x.D.S[0].el = el; });
      const fin = q.z(q.r.length); fin.S[0].cap = { t: `${fm(A)} ${sq}`, k: 'a' }; if (el) fin.S[0].el = el;
      q.L.push({ say: `${q.r.length > 1 ? `${s.rect ? `${q.r.length} rows of ${q.r[0]}.<br>` : ''}${q.sum} = ` : ''}${spn('a', fm(A))}.<br>The area is ${spn('a', fm(A))} ${sq}.${cl()}` + E.end(s.rect ? 'Every row has the same number.' : 'Every square is counted once.', s.rect && q.r.length > 1 ? `${bb(q.r.length)} rows of ${bb(q.r[0])} is ${bb(fm(A))}.` : 'Count every row. Then add.'), D: fin, mv: [['in', 'cap']] });
      return mk('count', eqS(/how many squares|count the squares/i.test(t) && !/\barea\b/i.test(t) ? 'squares' : 'area', /how many squares|count the squares/i.test(t) && !/\barea\b/i.test(t) ? '' : sq)(fm(A)), q.L);
    }
    return null;
  };
  // the one shape in the problem's picture, when it has whole squares for sides (its size opens on the grid)
  const oneShape = () => { let S = []; try { S = shapesNow().filter(s => s.v && s.v.length); } catch (e) { S = []; } const s = S.length === 1 && !S[0].curve ? S[0] : null; if (!s) return null; const C = Math.max(...s.v.map(p => p[0])), R = Math.max(...s.v.map(p => p[1])); return s.v.every(p => Number.isInteger(p[0]) && Number.isInteger(p[1])) && C >= 1 && R >= 1 && C <= 20 && R <= 14 ? { s, C, R } : null; };
  const lab = t => String(t || '').replace(/(\d ?(?:cm|mm|km|m|in|ft))(?=\d)/g, '$1 ');      // "9 cm4 cm": two labels of a drawing
  /* ---------------------------------------------------------------- Area tiles: its own plans. A block of its own, because Grid
     paper above has helpers with the same names (cellsOf, inside, cover) */
  const TILE = (() => {
  /* Area tiles, Show me for the rest of its problems: a perimeter on paper of another size, rows and columns to count, a
     number squared, equal parts, a shape to make, a shape of 2 rectangles. Each plan sets the picture to the problem's own
     numbers in its first step; null when the shape is only in the slide's drawing. */
  const CL = { o: ['var(--dm-o)', 'var(--dm-ob)'], g: ['var(--dm-g)', 'var(--dm-gb)'], a: ['#CFE4FB', 'var(--dm-blue)'], y: ['var(--dm-y)', 'var(--dm-yb)'], v: ['var(--dm-p)', 'var(--dm-pb)'], n: ['#fff', '#8a96a3'] };
  const sp = (c, x) => `<span class="dm-${c}">${x}</span>`;
  const seqFill = (q, els) => { els = els.filter(Boolean); const ms = clamp(2200 / Math.max(1, els.length), 45, 260); els.forEach(e => q.to([e], [{ fill: '#fff' }, { fill: getComputedStyle(e).fill }], { ms })); return q; };
  const rowEls = (svg, a, b) => [...svg.querySelectorAll('.gp-c')].filter(e => +e.dataset.r >= a && +e.dataset.r < b);
  const rowMo = (a, b) => (q, svg) => { seqFill(q, rowEls(svg, a, b)); q.fade([...svg.querySelectorAll('.gp-n')].slice(a, b)); q.fade(svg.querySelectorAll('.gp-sum, .abox, .gp-ans')); };
  function rowsPlan(C, R, o) {
    const A = C * R, E = TK.EQ, sq = o.sq || 'squares', c1 = (n, w) => `${n} ${n === 1 ? w.replace(/s$/, '') : w}`, st = [];
    const set = S => { Object.assign(S, { C, R, unit: o.u || '', dm: 1, on: {}, col: {}, lit: 0, ball: 0, ch: o.count ? '' : null }); S.rev.a = false; };
    if (o.count) st.push({ say: `Count the rows: ${sp('y', R)}.`, run: S => { set(S); S.ch = 'r'; } });
    else st.push({ say: o.open || (o.u ? `The rectangle is ${sp('y', `${C} ${o.u}`)} long and ${sp('y', `${R} ${o.u}`)} wide.<br>Each small square is 1 ${sq.replace(/feet$/, 'foot').replace(/units$/, 'unit')}.` : `Draw ${sp('y', c1(R, 'rows'))} with ${sp('y', C)} in each row.`), run: set });
    const last = { say: (o.last || (R > 1 ? `${R} rows of ${C}: ${R} × ${C} = ${sp('a', A)}.` : `1 row of ${C} is ${sp('a', A)}.`)) + (o.tail || (o.area ? ` The area is ${sp('a', A)} ${sq}.` : '')) +
      E.end(o.why || (R > 1 ? 'Every row has the same number of squares.' : 'We count each square one time.'), o.echo || `${c1(R, 'rows')} of ${C} is ${E.b(A)}.`, ''), run: S => { S.lit = R; S.rev.a = true; S.ch = o.count ? 'rc' : null; }, mo: rowMo(R > 1 ? R - 1 : 0, R) };
    if (R > 1) st.push({ say: `Count ${o.count ? 'one' : 'the first'} row: ${sp('o', C)}.`, run: S => { S.lit = 1; if (o.count) S.ch = 'rc'; }, mo: rowMo(0, 1) });
    if (R > 2) st.push({ say: `Count on in ${C}s: ${Array.from({ length: R - 1 }, (_, i) => (i + 1) * C).join(', ')}.`, run: S => { S.lit = R - 1; }, mo: rowMo(1, R - 1) });
    st.push(last);
    return { kind: o.kind || 'rows', steps: st, eq: o.eq || (d => (o.count ? '<span class="eq-w">Squares</span>' : `${E.g(R)}<span class="eq-op">×</span>${E.g(C)}`) + `<span class="eq-op">=</span>${E.a(A, d)}`) };
  }
  // the 4 sides walked, on the words' own rectangle (the paper of the set-up may be bigger)
  function walkSteps(C, R, u, sq, open) {
    const un = u ? ' ' + u : '', Pm = 2 * (C + R), E = TK.EQ;
    const set = S => { Object.assign(S, { C, R, unit: u, dm: 2, on: {}, col: {}, walk: 0, go: 0, per: sq ? 'sq' : 'rect' }); S.rev.p = false; };
    return [{ say: open || `Perimeter is the way around the shape.<br>${sq ? `Each side is ${sp('y', C + un)}.` : `The sides are ${sp('y', C + un)} and ${sp('y', R + un)}.`}`, run: set },
      { say: `Go along the top: ${sp('o', C)}. Go down the side: ${sp('g', R)}.`, run: S => { set(S); S.walk = 2; S.go = 1; } },
      { say: sq ? `All 4 sides are the same: ${sp('y', C)}.` : `The other 2 sides are the same: ${sp('o', C)} and ${sp('g', R)}.`, run: S => { set(S); S.walk = 4; S.go = 1; } },
      { say: (sq ? `4 × ${C} = ${sp('a', Pm)}.` : `${C} + ${R} + ${C} + ${R} = ${sp('a', Pm)}.`) + ` The perimeter is ${sp('a', Pm + un)}.` + E.end(sq ? 'A square has 4 equal sides.' : 'Opposite sides of a rectangle are equal.', `The way around is ${E.b(Pm)}${un}.`, ''), run: S => { set(S); S.walk = 4; S.rev.p = true; }, mo: (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')) }];
  }
  const eqPer = (C, R, u, sq) => d => (sq ? `${TK.EQ.g(4)}<span class="eq-op">×</span>${TK.EQ.g(C)}` : [C, R, C, R].map(TK.EQ.g).join('<span class="eq-op">+</span>')) + `<span class="eq-op">=</span>${TK.EQ.a(2 * (C + R), d)}${u ? `<span class="eq-w">${u}</span>` : ''}`;
  const block = (x, y, w, h) => { const L = []; for (let r = y; r < y + h; r++) for (let c = x; c < x + w; c++) L.push(key(r, c)); return L; };
  const paint = (sh, L, k) => { L.forEach(x => { sh.c[x] = k; }); return sh; };
  const cellMo = L => (q, svg) => { seqFill(q, L.map(x => svg.querySelector(`[data-k="${x}"]`))); q.fade(svg.querySelectorAll('.sh-new')); };
  const num0 = (S, L) => L.forEach((x, i) => { S.sh.num[x] = i + 1; });
  const setSh = (S, sh) => { S.dm = 3; S.on = {}; S.col = {}; S.sh = sh; S.C = sh.C; S.R = sh.R; };
  /* The shape on the slide, as squares: set-up key cells: '1110/0011' (one shape), '1111/1100 | 111/111' (A and B). 0 empty,
     1 to 6 a square (its part), a b c d half a square (its square corner bottom left, bottom right, top left, top right).
     With no key the shape is read from the problem on screen (its squares carry data-cell). */
  const CELLS = /^[0-9a-d]+(\/[0-9a-d]+)*(\s*\|\s*[0-9a-d]+(\/[0-9a-d]+)*)*$/;
  function trim(rows) {
    const R = rows.map(r => r.split('')), used = r => r.some(x => x !== '0'); while (R.length && !used(R[0])) R.shift(); while (R.length && !used(R[R.length - 1])) R.pop();
    if (!R.length) return null; const cs = R[0].map((_, i) => R.some(r => r[i] && r[i] !== '0')), a = cs.indexOf(true), b = cs.lastIndexOf(true); return R.map(r => r.slice(a, b + 1).join(''));
  }
  const parseCells = t => { t = String(t || '').trim(); if (!CELLS.test(t)) return null; const L = t.split('|').map(x => x.trim().split('/')).map(x => { const w = Math.max(...x.map(y => y.length)); return trim(x.map(y => y.padEnd(w, '0'))); }).filter(Boolean); return L.length && L.length <= 6 && L.every(r => r.length <= 12 && r[0].length <= 16) ? L : null; };
  function cellsOf(el) {
    if (!el) return ''; const out = [], hue = [];
    el.querySelectorAll('svg').forEach(s => { if (s.closest('.answer, .wyt') || !s.querySelector('rect[data-cell]')) return; const G = new Map();
      s.querySelectorAll('rect[data-cell]').forEach(r => { const g = r.closest('g') || s; if (!G.has(g)) G.set(g, []); G.get(g).push(r); });
      G.forEach((rs, g) => { const n = (r, a) => +r.getAttribute(a), w = n(rs[0], 'width'), xs = rs.map(r => n(r, 'x')), ys = rs.map(r => n(r, 'y')), tri = [...g.querySelectorAll('polygon')].map(p => (p.getAttribute('points') || '').trim().split(/\s+/).map(z => z.split(',').map(Number))).filter(z => z.length === 3);
        const x0 = Math.min(...xs, ...tri.flat().map(z => z[0])), y0 = Math.min(...ys, ...tri.flat().map(z => z[1])), M = [], put = (x, y, v) => { const c = Math.round((x - x0) / w), r = Math.round((y - y0) / w); (M[r] = M[r] || [])[c] = v; };
        if (rs.some(r => n(r, 'width') !== w)) return;
        rs.forEach(r => { const f = String(r.getAttribute('fill')).toLowerCase(); if (/^(white|#fff(fff)?|none)$/.test(f)) return; if (!hue.includes(f)) hue.push(f); put(n(r, 'x'), n(r, 'y'), String(hue.indexOf(f) + 1)); });
        tri.forEach(z => { const X = z.map(p => p[0]), Y = z.map(p => p[1]), q = z.find((p, i) => z.every((o, j) => i === j || o[0] === p[0] || o[1] === p[1])); if (q) put(Math.min(...X), Math.min(...Y), (q[1] === Math.max(...Y) ? 'ab' : 'cd')[q[0] === Math.max(...X) ? 1 : 0]); });
        const W = Math.max(0, ...Array.from(M).map(r => r ? r.length : 0)), t = Array.from({ length: M.length }, (_, r) => Array.from({ length: W }, (_2, c) => (M[r] && M[r][c]) || '0').join('')).join('/'); if (W && t.replace(/[0/]/g, '').length > 1) out.push(t); }); });
    return out.length > 6 || hue.length > 6 ? '' : out.join(' | ');
  }
  const isRect = r => r.every(x => /^[1-9]+$/.test(x)), whole = r => r.join('').replace(/[^1-9]/g, '').length, halves = r => r.join('').replace(/[^a-d]/g, '').length;
  // the shapes side by side, in 2 lines when they are wide
  function place(shapes, names) {
    const wd = shapes.map(r => r[0].length), lim = wd.reduce((a, b) => a + b + 1, -1) <= 15 ? 99 : Math.max(12, ...wd), at = []; let x = 0, y = 0, tall = 0, C = 0;
    shapes.forEach((r, i) => { if (x && x + wd[i] > lim) { y += tall + (names ? 1.3 : 0.6); x = 0; tall = 0; } const L = []; r.forEach((t, j) => t.split('').forEach((v, c) => { if (v !== '0') L.push([`${y + j}_${x + c}`, v, j]); })); at.push({ x, y, w: wd[i], h: r.length, L, n: L.length }); x += wd[i] + 1; tall = Math.max(tall, r.length); C = Math.max(C, x - 1); });
    return { at, C, R: y + tall + (names ? 1.1 : 0) };
  }
  const joinA = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  function cellPlan(P, S0, I, t, low, ok) {
    const E = TK.EQ, sh = S0.cells, m0 = low.match(/cm²|m²|square units?|square cm|square m\b/), sq = !m0 ? 'squares' : /²/.test(m0[0]) ? 'square ' + m0[0][0].replace('c', 'cm') : m0[0].replace(/unit$/, 'units'); let m;
    const num = (o, L, from) => L.forEach((k, i) => { o[k] = (from || 0) + i + 1; });
    // colored parts of 1 shape: the same size?
    const parts = [...new Set(sh[0].join('').replace(/[^1-9]/g, ''))].sort();
    if (sh.length === 1 && parts.length > 1) {
      if (!/equal|each part|same size|parts/.test(low) || parts.length > 5) return null;
      const pl = place(sh), keys = parts.map(p => pl.at[0].L.filter(x => x[1] === p).map(x => x[0])), n = keys.map(k => k.length), k = parts.length, eq = n.every(x => x === n[0]), HU = ['o', 'g', 'y', 'v', 'a'], fr = ['', '', 'half', 'third', 'fourth', 'fifth'][k];
      if (I.exact && !(eq ? /\bequal/i.test(I.answer) && !/not equal/i.test(I.answer) : /not equal/i.test(I.answer))) return null;
      const who = I.claim ? I.claim.who : (low.match(/^([a-z]+) says/) || [])[1], Who = who ? who[0].toUpperCase() + who.slice(1) : '', yn = /^is each part|\bright\b/.test(low), word = yn ? (eq ? 'Yes' : 'No') : eq ? 'equal' : 'not equal';
      const mk = (S, c) => { const z = { C: pl.C, R: pl.R, c: {}, labs: [], num: {} }; keys.forEach((L, i) => { paint(z, L, HU[i]); if (i < c) num(z.num, L); }); setSh(S, z); }, mo = (a, b) => (q, svg) => keys.slice(a, b).flat().forEach(x => q.fade(svg.querySelectorAll(`[data-kn="${x}"]`), { ms: 330 }));
      const h = Math.ceil(k / 2), cnt = (a, b) => n.slice(a, b).map((x, i) => `Part ${a + i + 1} has ${sp(HU[a + i] === 'y' ? 'y' : HU[a + i] === 'v' ? 'p' : HU[a + i] === 'a' ? 'fb' : HU[a + i], x)}`).join('. ') + '.';
      return { kind: 'parts', eq: d => `<span class="eq-w">${k} parts</span><span class="eq-op">=</span>${E.a(word, d)}`, steps: [{ say: `The shape has ${k} parts. Each part has its own color.<br>Count the squares in each part.`, run: S => mk(S, 0) }, { say: cnt(0, h), run: S => mk(S, h), mo: mo(0, h) }, { say: cnt(h, k), run: S => mk(S, k), mo: mo(h, k) },
        { say: (eq ? `Every part has ${n[0]} squares. The parts are ${yn ? 'equal' : sp('a', 'equal')}.<br>Each part is 1/${k} of the area.` : `The parts do not have the same number of squares. They are ${yn ? 'not equal' : sp('a', 'not equal')}.`) + (yn ? ` ${sp('a', word)}${Who ? `, ${Who} is ${eq ? '' : 'not '}right` : ''}.` : '') + E.end(eq ? 'Equal parts have the same area.' : `${k === 2 ? 'Halves' : fr[0].toUpperCase() + fr.slice(1) + 's'} must be equal parts.`, eq ? `${k} equal parts. Each is ${E.b('1/' + k)}.` : `The parts are ${E.b('not equal')}.`, ''), run: S => mk(S, k) }] };
    }
    if (sh.length === 1) {
      const r = sh[0], pl = place(sh), L = pl.at[0].L, W = L.filter(x => /\d/.test(x[1])), H = L.filter(x => !/\d/.test(x[1])), n = W.length;
      const mk = (S, k, o) => { const z = { C: pl.C, R: pl.R, c: {}, labs: [], num: {}, half: Object.fromEntries(H.map(x => [x[0], x[1]])) }; paint(z, W.map(x => x[0]), 'y'); paint(z, H.map(x => x[0]), 'y'); W.slice(0, k).forEach((x, i) => { z.c[x[0]] = x[2] % 2 ? 'g' : 'o'; z.num[x[0]] = i + 1; }); setSh(S, Object.assign(z, o)); };
      const mo = (a, b) => (q, svg) => { const g = clamp(3200 / Math.max(1, b - a), 110, 380); W.slice(a, b).forEach(x => q.fade(svg.querySelectorAll(`[data-k="${x[0]}"], [data-kn="${x[0]}"]`), { ms: g })); };
      const area = /area|how many squares|count the squares/.test(low), only = !/area/.test(low);
      // more squares until the area is right, or until it is a square
      if ((m = low.match(/shade more squares\. make the area (\d+)/)) || /shade more squares to make a square/.test(low)) {
        const z = m ? +m[1] : Math.max(r.length, r[0].length) ** 2, need = z - n, sqr = !m, C = sqr ? Math.max(r.length, r[0].length) : Math.max(S0.C, r[0].length), Rr = sqr ? C : Math.max(S0.R, r.length), on = new Set(W.map(x => x[0])), add = []; if (H.length || need < 1 || need > 20 || !ok(z) || (I.exact && !ok(need))) return null;
        while (add.length < need) { let hit = null; for (let i = 0; i < Rr && !hit; i++) for (let c = 0; c < C && !hit; c++) if (!on.has(key(i, c)) && (sqr || [[i, c - 1], [i - 1, c], [i, c + 1], [i + 1, c]].some(p => on.has(key(p[0], p[1]))))) hit = key(i, c); if (!hit) return null; on.add(hit); add.push(hit); }
        const mz = (S, a, b) => { const y = { C, R: Rr, c: {}, labs: [], num: {}, paper: 1 }; paint(y, W.map(x => x[0]), 'o'); if (a) num(y.num, W.map(x => x[0])); paint(y, add.slice(0, b), 'g'); num(y.num, add.slice(0, b), n); setSh(S, y); };
        return { kind: 'more', eq: d => sqr ? `<span class="eq-w">Area of the square</span><span class="eq-op">=</span>${E.a(z, d)}` : `${E.g(n)}<span class="eq-op">+</span>${E.a(need, d)}<span class="eq-op">=</span>${E.g(z)}`, steps: [{ say: `Count the shaded squares: ${sp('o', n)}.`, run: S => mz(S, 1, 0), mo: (q, svg) => W.forEach(x => q.fade(svg.querySelectorAll(`[data-kn="${x[0]}"]`), { ms: 330 })) },
          { say: sqr ? `A square has the same number of rows and columns: ${sp('y', C)} rows of ${sp('y', C)}.` : `We need ${sp('y', z)}. Count on from ${n} as you shade.`, run: S => mz(S, 1, 0) },
          { say: `${sqr ? 'Shade the empty corners' : 'Shade'}: ${add.map((_, i) => n + i + 1).slice(0, 12).join(', ')}.`, run: S => mz(S, 1, need), mo: (q, svg) => add.forEach(x => q.fade(svg.querySelectorAll(`[data-k="${x}"], [data-kn="${x}"]`), { ms: 480 })) },
          { say: `You shaded ${sp('a', need)} more. ${sp('o', n)} + ${sp('g', need)} = ${sqr ? sp('a', z) : z}.${sqr ? ` The area is ${sp('a', `${z} ${sq}`)}.` : '<br>Other ways to shade work too.'}` + E.end(sqr ? `${C} rows of ${C} make a square.` : 'Each new square joins a side of the shape.', `${n} and ${E.b(need)} more is ${z}.`, ''), run: S => mz(S, 1, need) }] };
      }
      const cl = I.claim && I.claim.say.match(/area is (\d+) × (\d+) = (\d+)/), T0 = n + H.length / 2;
      if (!area || /cubes|estimate|perimeter|draw|which|\d rows|make a/.test(low) || !Number.isInteger(T0) || n > 60 || !(cl ? I.tf === (+cl[3] === T0) && ok(T0) : ok(T0)) || (I.claim && !cl) || (/true false/.test(low) && !cl)) return null;
      const per = r.map(x => x.replace(/[^1-9]/g, '').length), cut = per.length > 2 ? Math.ceil(per.length / 2) : per.length, upTo = k => per.slice(0, k).reduce((a, b) => a + b, 0), rw = (a, b) => per.slice(a, b).map((x, i) => `Row ${a + i + 1} has ${sp((a + i) % 2 ? 'g' : 'o', x)}`).join('. ') + '.';
      const small = per.length <= 6, st = [{ say: `${only ? 'Count each square one time.' : sq === 'squares' ? 'Area is how many squares cover the shape.' : `Each square is 1 ${sq.replace(/units$/, 'unit')}.`}<br>Count row by row.`, run: S => mk(S, 0) }];
      st.push({ say: small ? rw(0, cut) : `Count the first rows: ${upTo(cut)} so far.`, run: S => mk(S, upTo(cut)), mo: mo(0, upTo(cut)) }); if (cut < per.length) st.push({ say: small ? rw(cut, per.length) : `Count the rest. The last number is ${n}.`, run: S => mk(S, n), mo: mo(upTo(cut), n) });
      if (H.length) st.push({ say: `There are ${n} whole squares and ${sp('y', H.length)} half squares.<br>2 half squares make 1 whole square.`, run: S => mk(S, n), mo: (q, svg) => q.ring(svg.querySelectorAll('[data-half]'), { gap: 700 }) });
      const box = cl ? +cl[1] * +cl[2] : 0;
      st.push({ say: (H.length ? `${n} + ${H.length / 2} = ${sp('a', T0)}.` : `${per.join(' + ')} = ${sp('a', T0)}.`) + (only ? ` There are ${sp('a', `${T0} ${sq}`)}.` : ` The area is ${sp('a', `${T0} ${sq}`)}.`) + `${cl ? ` It is not ${cl[3]}. ${sp('a', I.tf ? 'True' : 'False')}.` : ''}` + E.end(cl ? `It is not a whole rectangle. ${box - T0} squares are missing.` : H.length ? 'Put 2 halves together to make 1 square.' : only ? 'The last number is how many.' : 'We count each square one time.', only ? `${E.b(T0)} squares.` : `The area is ${E.b(T0)} ${sq}.`, ''), run: S => mk(S, n, { tot: `${T0} ${sq}` }), mo: (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')) });
      return { kind: 'count', steps: st, eq: d => cl ? `<span class="eq-w">Is the area ${cl[3]}?</span>${E.a(I.tf ? 'True' : 'False', d)}` : `<span class="eq-w">${only ? 'How many squares?' : 'Area'}</span><span class="eq-op">${only ? '' : '='}</span>${E.a(`${T0}${only ? '' : ' ' + sq}`, d)}` };
    }
    // 2 or more shapes: count each one, then answer the question
    if (sh.some(halves) || sh.some(r => [...new Set(r.join('').replace(/0/g, ''))].length > 1) || sh.length > 4) return null;
    const n = sh.map(whole), k = sh.length, lc = /a b c|abc/.test(t), nm = 'ABCD'.slice(0, k).split('').map(x => lc ? x.toLowerCase() : x), pl = place(sh, 1), KS = pl.at.map(a => a.L.map(x => x[0])), HU = i => i % 2 ? 'g' : 'o';
    const inA = L => { if (!I.exact) return true; const a = (I.answer.replace(/\([^)]*\)/g, ' ').match(/^\s*(?:shape )?((?:[A-Da-d]\b[\s,]*(?:and\s+)?)+)/) || [])[1]; return !!a && a.replace(/and/g, '').replace(/[\s,]/g, '').toLowerCase() === L.join('').toLowerCase(); };
    let word = '', end = '', why = '', echo = '', win = [], q = '';
    if ((m = low.match(/(?:which|circle).*?shapes?.*?(does not|do not)? have an area of (\d+)|(?:which|circle).*?shapes?.*?(does not|do not)?.*?area of (\d+)/)) && !/true/.test(low)) { const N = +(m[2] || m[4]), no = /does not|do not/.test(low); win = n.map((x, i) => (x === N) !== no ? i : -1).filter(i => i >= 0); if (!win.length || !inA(win.map(i => nm[i]))) return null;
      word = joinA(win.map(i => nm[i])); q = no ? `Not ${N}` : `Area ${N}`; end = no ? `${sp('a', word)} has ${n[win[0]]} squares. It does not have ${N}.` : `${sp('a', word)} ${win.length > 1 ? 'have' : 'has'} an area of ${N} ${sq}.`; why = 'We count the squares, not how long it looks.'; echo = `${E.b(word)} ${win.length > 1 ? 'have' : 'has'} ${no ? n[win[0]] : N} squares.`; }
    else if ((m = low.match(/(greater|greatest|larger|largest|smaller|smallest|least) area/)) && !/order|true|says/.test(low)) { const up = /^(g|l[^e])/.test(m[1]), b = up ? Math.max(...n) : Math.min(...n); win = n.map((x, i) => x === b ? i : -1).filter(i => i >= 0); if (win.length !== 1 || (/^(which|circle)/.test(low) && I.exact && !inA([nm[win[0]]]) && !new RegExp(`${nm[win[0]]} has the ${m[1]} area`, 'i').test(I.answer))) return null;
      word = nm[win[0]]; q = `The ${m[1]} area`; const o = n.filter((_, i) => i !== win[0]), z = up ? Math.max(...o) : Math.min(...o); end = `${b} is ${k > 2 ? `the ${up ? 'greatest' : 'smallest'} number` : `${up ? 'greater' : 'less'} than ${z}`}. ${sp('a', word)} has the ${m[1]} area.`; why = `More squares means more area.`; echo = `${E.b(word)} has the ${m[1]} area.`; }
    else if (/order the shapes by area\. start with the smallest/.test(low)) { const o = n.map((x, i) => i).sort((a, b) => n[a] - n[b]); if (new Set(n).size < k || !inA(o.map(i => nm[i]))) return null; word = o.map(i => nm[i]).join(', '); win = o; q = 'Smallest first'; end = `The numbers in order: ${o.map(i => n[i]).join(', ')}.<br>Smallest first: ${sp('a', word)}.`; why = 'More squares means more area.'; echo = `The order is ${E.b(word)}.`; }
    else if (k === 2 && /<, > or =/.test(low)) { const c = n[0] > n[1] ? '>' : n[0] < n[1] ? '<' : '='; if (I.exact && !new RegExp(`a ${c} b`, 'i').test(I.answer)) return null; word = `${nm[0]} ${c} ${nm[1]}`; q = `${nm[0]} ? ${nm[1]}`; win = [0, 1]; end = `${n[0]} is ${c === '=' ? 'equal to' : c === '>' ? 'greater than' : 'less than'} ${n[1]}. So ${sp('a', word)}.`; why = c === '=' ? 'The same number of squares is the same area.' : 'More squares means more area.'; echo = `${n[0]} ${c} ${n[1]}, so ${E.b(word)}.`; }
    else if (k === 2 && /longer/.test(low) && /says/.test(low) && /greater area/.test(low) && /^no\b/i.test(I.answer) && n[0] < n[1] && sh[0][0].length > sh[1][0].length) { const w = I.claim ? I.claim.who : ''; word = 'No'; q = w ? `Is ${w} right?` : 'Is it right?'; win = [1]; end = `A is longer, but it has ${n[0]} squares. B has ${n[1]}.<br>${sp('a', 'No')}. B has the greater area.`; why = 'Area counts squares, not how long it is.'; echo = `${E.b('No')}. ${n[1]} is greater than ${n[0]}.`; }
    else if (/have the same area\. ?a?b? ?true false/.test(low) && k === 2 && I.tf != null) { if ((n[0] === n[1]) !== I.tf) return null; word = I.tf ? 'True' : 'False'; q = 'The same area?'; win = [0, 1]; end = `${n[0]} and ${n[1]} are ${I.tf ? 'the same' : 'not the same'}. ${sp('a', word)}.`; why = 'Different shapes can have the same area.'; echo = `${E.b(word)}. Both have ${n[0]} squares.`; if (!I.tf) echo = `${E.b(word)}. ${n[0]} is not ${n[1]}.`; }
    else if (/true or false for each/.test(low) && k === 2) { const st = [...t.matchAll(/\b([AB]) (?:has an area of (\d+) square units|has a greater area than ([AB])|([<>=]) ([AB]))/g)].map(x => { const a = n['AB'.indexOf(x[1])]; return [x[0], x[2] ? a === +x[2] : x[3] ? a > n['AB'.indexOf(x[3])] : x[4] === '>' ? a > n['AB'.indexOf(x[5])] : x[4] === '<' ? a < n['AB'.indexOf(x[5])] : a === n['AB'.indexOf(x[5])]]; }), v = st.map(x => x[1] ? 'True' : 'False'), av = I.answer.replace(/\([^)]*\)/g, '').match(/\b(True|False)\b/g) || []; if (st.length < 2 || st.length > 4 || (I.exact && av.join() !== v.join())) return null;
      word = v.join(', '); q = 'True or False'; win = []; end = st.map((x, i) => `${x[0]}: ${sp('a', v[i])}.`).join('<br>'); why = 'We count the squares to check.'; echo = `A is ${n[0]}. B is ${n[1]}.`; }
    else if (/find each area/.test(low) && !/says|order/.test(low) && n.every(ok)) { word = [...new Set(n)].length === 1 ? String(n[0]) : n.join(', '); q = 'Area'; win = n.map((_, i) => i); end = [...new Set(n)].length === 1 ? `${joinA(nm)} each have an area of ${sp('a', `${n[0]} ${sq}`)}.` : `${nm.map((x, i) => `${x} is ${sp('a', n[i])}`).join('. ')}.`; why = [...new Set(n)].length === 1 ? 'Different shapes can have the same area.' : 'We count each square one time.'; echo = [...new Set(n)].length === 1 ? `Each area is ${E.b(n[0])} ${sq}.` : nm.map((x, i) => `${x} is ${E.b(n[i])}`).join(', ') + '.'; }
    else return null;
    const mk = (S, c, fin) => { const z = { C: pl.C, R: pl.R, c: {}, labs: [], num: {}, names: pl.at.map((a, i) => [a.x + a.w / 2, a.y + a.h + 0.55, i < c ? `${nm[i]}: ${n[i]}` : nm[i], fin && win.includes(i) ? 'a' : '']) }; KS.forEach((L, i) => { paint(z, L, i < c ? (fin && win.includes(i) && win.length < k ? 'a' : HU(i)) : 'n'); if (i < c) num(z.num, L); }); setSh(S, z); };
    const mo = (a, b) => (q2, svg) => { const N = n.slice(a, b).reduce((x, y) => x + y, 0), g = clamp(3400 / N, 90, 320); for (let i = a; i < b; i++) { KS[i].forEach(x => q2.fade(svg.querySelectorAll(`[data-k="${x}"], [data-kn="${x}"]`), { ms: g })); q2.fade(svg.querySelectorAll(`[data-nm="${i}"]`)); } };
    const one = i => { const per = sh[i].map(x => x.replace(/0/g, '').length); return `${nm[i]} has ${per.length > 1 && per.length < 5 && k < 4 ? per.join(' + ') + ' = ' : ''}${sp(HU(i), n[i])} squares.`; }, gr = k === 4 ? [[0, 2], [2, 4]] : n.map((_, i) => [i, i + 1]);
    return { kind: 'shapes', eq: d => `<span class="eq-w">${q}</span>${E.a(word, d)}`, steps: [{ say: 'Area is how many squares cover a shape.<br>Count the squares in each shape.', run: S => mk(S, 0) }, ...gr.map(([a, b]) => ({ say: Array.from({ length: b - a }, (_, j) => one(a + j)).join('<br>'), run: S => mk(S, b), mo: mo(a, b) })),
      { say: end + E.end(why, echo, ''), run: S => mk(S, k, 1), mo: (q2, svg) => win.length && q2.ring(win.map(i => svg.querySelector(`[data-nm="${i}"]`)), { gap: 700 }) }] };
  }
  /* A shape drawn as one outline on the slide (a polygon with square corners, or a curve on grid paper): set-up key line:
     'C,R;0,0 4,0 4,1 5,1 5,4 0,4' in squares, more shapes after |, and a ;t at the end when the slide writes the side lengths.
     With no key it is read from the problem on screen: its scale is the grid lines, or the written side lengths. */
  const LINE = /^\d+,\d+;[-\d., |]+(;[ts])?$/, r2 = x => Math.round(x * 100) / 100;
  function pathPts(d) {
    const k = String(d).match(/[A-Za-z]|-?[\d.]+/g) || [], P = []; let i = 0, c = '', x = 0, y = 0; const n = () => +k[i++];
    while (i < k.length) { if (/[A-Za-z]/.test(k[i])) c = k[i++]; if (/z/i.test(c)) break; if (c === 'M' || c === 'L') { x = n(); y = n(); P.push([x, y]); }
      else if (c === 'C') { const [a, b, e, f, g, h] = [n(), n(), n(), n(), n(), n()]; for (let j = 1; j <= 12; j++) { const t = j / 12, u = 1 - t; P.push([u * u * u * x + 3 * u * u * t * a + 3 * u * t * t * e + t * t * t * g, u * u * u * y + 3 * u * u * t * b + 3 * u * t * t * f + t * t * t * h]); } x = g; y = h; } else return []; }
    const a = P[0], b = P[P.length - 1]; if (P.length > 2 && Math.hypot(a[0] - b[0], a[1] - b[1]) < 0.5) P.pop(); return P;
  }
  function lineOf(el) {
    if (!el) return ''; const out = []; let C = 0, R = 0, fl = '';
    for (const s of el.querySelectorAll('svg')) { if (s.closest('.answer, .wyt')) continue;
      const gs = new Map(), at = (e, a) => +e.getAttribute(a); s.querySelectorAll('polygon[data-cell], rect[data-cell], path[fill-opacity]').forEach(e => { if (/^(white|#fff(fff)?|none)$/i.test(e.getAttribute('fill') || '') || e.closest('defs')) return; const g = e.closest('g') || s; if (!gs.has(g)) gs.set(g, []); gs.get(g).push(e); });
      for (const [g, L] of gs) { const lines = [...(g.querySelectorAll('line').length ? g : s).querySelectorAll('line')], X = [...new Set(lines.map(l => at(l, 'x1')))].sort((a, b) => a - b), Y = [...new Set(lines.map(l => at(l, 'y1')))].sort((a, b) => a - b);
        const shp = L.map(e => e.tagName === 'path' ? pathPts(e.getAttribute('d')) : e.tagName === 'rect' ? [[at(e, 'x'), at(e, 'y')], [at(e, 'x') + at(e, 'width'), at(e, 'y')], [at(e, 'x') + at(e, 'width'), at(e, 'y') + at(e, 'height')], [at(e, 'x'), at(e, 'y') + at(e, 'height')]] : (e.getAttribute('points') || '').trim().split(/\s+/).map(z => z.split(',').map(Number)));
        if (shp.some(p => p.length < 3 || p.some(z => !Number.isFinite(z[0] + z[1])))) return '';
        const curve = L[0].tagName === 'path', len = p => p.reduce((a, z, i) => { const w = p[(i + 1) % p.length]; return a + Math.abs(z[0] - w[0]) + Math.abs(z[1] - w[1]); }, 0);
        if (!curve && shp.some(p => p.some((z, i) => { const w = p[(i + 1) % p.length]; return z[0] !== w[0] && z[1] !== w[1]; }))) return '';
        let q = 0, x0 = 0, y0 = 0; if (X.length > 2) { q = X[1] - X[0]; x0 = X[0]; y0 = Y[0]; C = Math.max(C, X.length - 1); R = Math.max(R, Y.length - 1); }
        else { const T = [...g.querySelectorAll('text')].map(e => (e.textContent.trim().match(/^(\d+) ?[a-z]+$/) || [])[1]).filter(Boolean).map(Number), ne = shp.reduce((a, p) => a + p.length, 0); if (T.length === ne) q = shp.reduce((a, p) => a + len(p), 0) / T.reduce((a, b) => a + b, 0);
          else if (!T.length && shp.length === 1) { q = Math.min(...shp[0].map((z, i) => { const w = shp[0][(i + 1) % shp[0].length]; return Math.abs(z[0] - w[0]) + Math.abs(z[1] - w[1]); })) / 2; fl = 's'; }
          else return ''; if (!fl) fl = 't'; }
        shp.forEach(p => { if (!(X.length > 2)) { x0 = Math.min(...p.map(z => z[0])); y0 = Math.min(...p.map(z => z[1])); } const z = p.map(w => [r2((w[0] - x0) / q), r2((w[1] - y0) / q)]); if (!(X.length > 2)) { C = Math.max(C, Math.ceil(Math.max(...z.map(w => w[0])))); R = Math.max(R, Math.ceil(Math.max(...z.map(w => w[1])))); } out.push(z.map(w => w.join(',')).join(' ')); }); } }
    return out.length && out.length <= 2 && C && C <= 20 && R <= 14 ? `${C},${R};${out.join('|')}${fl ? ';' + fl : ''}` : '';
  }
  const parseLine = t => { t = String(t || '').trim(); if (!LINE.test(t)) return null; const [a, b, f] = t.split(';'), [C, R] = a.split(',').map(Number); return { C, R, f: f || '', S: b.split('|').map(p => p.trim().split(' ').map(z => z.split(',').map(Number))) }; };
  const inside = (p, x, y) => { let r = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const [a, b] = p[i], [c, d] = p[j]; if ((b > y) !== (d > y) && x < (c - a) * (y - b) / (d - b) + a) r = !r; } return r; };
  const mid = (p, k) => { const [r, c] = k.split('_').map(Number); let n = 0, X = 0, Y = 0; for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) { const x = c + (i + 0.5) / 16, y = r + (j + 0.5) / 16; if (inside(p, x, y)) { n++; X += x; Y += y; } } return n ? [r2(X / n), r2(Y / n), n / 256] : [c + 0.5, r + 0.5, 1]; };
  const cover = (p, C, R) => { const M = {}; for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) { let k = 0; for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) if (inside(p, c + (i + 0.5) / 16, r + (j + 0.5) / 16)) k++; k /= 256; if (k > 0.02) M[key(r, c)] = k; } return M; };
  // an outline that is whole squares: its squares ('1110/1111'), else ''
  const lineCells = L => L && !L.f && L.S.every(p => p.every(z => Number.isInteger(z[0]) && Number.isInteger(z[1]))) ? L.S.map(p => { const M = cover(p, L.C, L.R); return Array.from({ length: L.R }, (_, r) => Array.from({ length: L.C }, (_2, c) => M[key(r, c)] ? '1' : '0').join('')).join('/'); }).join(' | ') : '';
  const paper = L => ({ C: L.C, R: L.R, c: {}, num: {}, labs: [], paper: 1 });
  // the walk round a shape with square corners: its sides counted, or added
  function aroundPlan(S0, I, t, low, ok, opts) {
    const L = S0.line, E = TK.EQ, um = low.match(/\d ?(cm|mm|km|m|in|ft|yd)\b/), u = um ? um[1] : '', un = u ? ' ' + u : '', sides = /count the sides/.test(low); if (!L || (L.f === 's' && !sides)) return null;
    const EDG = L.S.map(p => p.map((z, i) => { const w = p[(i + 1) % p.length]; return { a: z, b: w, n: Math.round((Math.abs(z[0] - w[0]) + Math.abs(z[1] - w[1])) * 100) / 100 }; }).filter(e => e.n > 0)); if (EDG.some(e => e.length > 10 || (!sides && e.some(x => !Number.isInteger(x.n))))) return null;
    const area = p => p.reduce((a, z, i) => { const w = p[(i + 1) % p.length]; return a + z[0] * w[1] - w[0] * z[1]; }, 0), two = L.S.length === 2;
    // the shapes side by side; each side: its color, its number, and which way is out
    const dx = [0, L.S[0].reduce((a, z) => Math.max(a, z[0]), 0) + 2.5], F = []; EDG.forEach((es, s) => { const cw = area(L.S[s]) > 0 ? 1 : -1; es.forEach(e => { const vx = Math.sign(e.b[0] - e.a[0]), vy = Math.sign(e.b[1] - e.a[1]); F.push({ s, x1: e.a[0] + dx[s], y1: e.a[1], x2: e.b[0] + dx[s], y2: e.b[1], n: e.n, ox: vy * cw, oy: -vx * cw }); }); });
    const C = two ? dx[1] + Math.max(...L.S[1].map(z => z[0])) : L.C, sums = EDG.map(es => es.reduce((a, e) => a + e.n, 0)), nE = F.length, half = two ? EDG[0].length : Math.ceil(nE / 2), Pm = sums[0];
    const mk = (S, k, all, fin) => setSh(S, Object.assign(paper(L), { C, paper: L.f ? 0 : 1, ed: F.map((e, i) => Object.assign({}, e, { c: i < k ? (i < half ? 'o' : 'g') : 'n', t: sides ? (i < k ? String(i + 1) : '') : i < k || all ? e.n + (L.f && !two ? un : '') : '', y: !sides && L.f ? 1 : 0 })), fillp: L.S.map((p, s) => p.map(z => [z[0] + dx[s], z[1]])), names: two ? L.S.map((p, s) => [dx[s] + Math.max(...p.map(z => z[0])) / 2, L.R / 2, 'AB'[s], '']) : [], sm: two, tot: fin || '' }));
    const mo = (a, b) => (q, svg) => { for (let i = a; i < b; i++) { q.draw(svg.querySelectorAll(`[data-ed="${i}"]`), { ms: 420 }); if (sides || !L.f) q.fade(svg.querySelectorAll(`[data-en="${i}"]`), { ms: 160 }); } }, moT = (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')), ns = F.map(e => e.n), G1 = ns.slice(0, half), G2 = ns.slice(half), s1 = G1.reduce((a, b) => a + b, 0), s2 = Pm - s1, col = (c, l) => l.map(x => sp(c, x));
    if (sides) { if (two || !ok(nE)) return null; const Ls = (a, b) => Array.from({ length: b - a }, (_, i) => a + i + 1).join(', ');
      return { kind: 'sides', eq: d => `<span class="eq-w">Sides</span><span class="eq-op">=</span>${E.a(nE, d)}`, steps: [{ say: 'A side is 1 straight line. It goes from corner to corner.', run: S => mk(S, 0) }, { say: `Start at a corner. Count: ${sp('o', Ls(0, half))}.`, run: S => mk(S, half), mo: mo(0, half) },
        { say: `Go on to the start: ${sp('g', Ls(half, nE))}.<br>The shape has ${sp('a', nE)} sides.` + E.end('We count each side one time.', `The shape has ${E.b(nE)} sides.`, ''), run: S => mk(S, nE), mo: mo(half, nE) }] }; }
    if (two) { const tf = I.tf; if (tf == null || !/same perimeter/.test(low) || (sums[0] === sums[1]) !== tf || !sums.every(ok)) return null; const w = tf ? 'True' : 'False', one = (s, c) => `${'AB'[s]}: ${EDG[s].map(e => e.n).join(' + ')} = ${sp(c, sums[s] + un)}.`;
      return { kind: 'around', eq: d => `<span class="eq-w">The same perimeter?</span>${E.a(w, d)}`, steps: [{ say: 'Perimeter is the way around a shape. Find each one.', run: S => mk(S, 0, 1) }, { say: `Go around ${one(0, 'o')}`, run: S => mk(S, half, 1), mo: mo(0, half) }, { say: `Go around ${one(1, 'g')}`, run: S => mk(S, nE, 1), mo: mo(half, nE) },
        { say: `${sums[0]} and ${sums[1]} are ${tf ? 'the same' : 'not the same'}. ${sp('a', w)}.` + E.end(tf ? 'Different shapes can have the same perimeter.' : 'The 2 sums are different.', `A is ${sums[0]}. B is ${E.b(sums[1])}.`, ''), run: S => mk(S, nE, 1) }] }; }
    if (!ok(Pm) || !/find the perimeter|circle the perimeter|which sum gives the perimeter/.test(low)) return null; const sum = /which sum/.test(low);
    // a choice: the option with every side in it once (in any order), or the total
    let pick = null; if (opts.length) { const srt = a => a.slice().sort((x, y) => x - y).join(); const h = opts.filter(o => sum ? !/×/.test(o.t) && srt(TK.numsIn(o.t).map(Number)) === srt(ns) : TK.numsIn(o.t)[0] === Pm); if (h.length !== 1 || !new RegExp(`^${h[0].id}\\)`).test(I.answer)) return null; pick = h[0].id + ')'; }
    const tot = `${Pm}${un}`, ot = sum && pick ? opts.find(o => o.id === pick[0]).t : '';
    return { kind: 'around', eq: d => sum ? `<span class="eq-w">The perimeter is</span>${E.a(ot, d)}` : `<span class="eq-w">Perimeter</span><span class="eq-op">=</span>${E.a(tot, d)}`, steps: [
      { say: `Perimeter is the way around the shape.<br>It has ${sp('y', nE)} sides.`, run: S => mk(S, 0, L.f) }, { say: `Go along ${half} sides: ${col('o', G1).join(' + ')} = ${sp('o', s1)}.`, run: S => mk(S, half, L.f), mo: mo(0, half) }, { say: `Go along the other ${nE - half} sides: ${col('g', G2).join(' + ')} = ${sp('g', s2)}.`, run: S => mk(S, nE, 1), mo: mo(half, nE) },
      { say: (sum ? `All ${nE} sides are in ${sp('a', `${pick} ${ot}`)}.<br>${sp('o', s1)} + ${sp('g', s2)} = ${Pm}. The perimeter is ${tot}.` : `Add: ${sp('o', s1)} + ${sp('g', s2)} = ${sp('a', Pm)}. The perimeter is ${sp('a', (pick ? pick + ' ' : '') + tot)}.`) + E.end('We add each side one time.', sum ? `${nE} sides, so ${E.b(nE)} numbers.` : `The way around is ${E.b(Pm)}${un}.`, ''), run: S => mk(S, nE, 1, tot), mo: moT }] };
  }
  /* Estimate the area of a curved shape: the whole squares numbered, then the part squares put together so that each group
     makes about 1 whole (the same number on its parts). Half squares are exact: 2 halves make 1. */
  function estPlan(S0, I, low, ok, opts) {
    const L = S0.line, E = TK.EQ; if (!L || L.S.length > 2 || L.f) return null; const k = L.S.length, dx = [0, k > 1 ? Math.max(...L.S[0].map(z => Math.ceil(z[0]))) + 1 : 0], u = /100 m²/.test(low) ? 'm' : 'cm';
    const D = L.S.map((p, s) => { const M = cover(p, 20, L.R), sh = {}; Object.entries(M).forEach(([x, v]) => { const [r, c] = x.split('_').map(Number); sh[key(r, c + dx[s])] = v; }); const W = Object.keys(sh).filter(x => sh[x] > 0.985), Q = Object.keys(sh).filter(x => sh[x] <= 0.985), hv = Q.length > 0 && Q.every(x => Math.abs(sh[x] - 0.5) < 0.06), rest = Q.slice().sort((a, b) => sh[b] - sh[a]), G = [];
      if (hv) while (rest.length > 1) G.push(rest.splice(0, 2)); else while (rest.length) { const g = [rest.shift()]; let v = sh[g[0]]; while (v < 0.85 && rest.length) { let b = 0, best = 9; rest.forEach((x, i) => { const e = Math.abs(v + sh[x] - 1); if (e < best) { best = e; b = i; } }); if (v + sh[rest[b]] > 1.3) break; v += sh[rest[b]]; g.push(rest.splice(b, 1)[0]); } if (v >= 0.5) G.push(g); }
      // the groups by size can be one too many ("5 + 7 = 12" for 10.9 squares): when the key has the closer number, the parts are shared again, each to the group that is least full
      if (!hv && k === 1) { const w = Q.reduce((a, x) => a + sh[x], 0), m = Math.round(w), key1 = TK.numsIn(I.answer)[0] / (/100 m²/.test(low) ? 100 : 1);
        if (m > 0 && G.length !== m && W.length + G.length !== key1 && W.length + m === key1) { const B = [...Array(m)].map(() => ({ v: 0, g: [] })); Q.slice().sort((a, b) => sh[b] - sh[a]).forEach(x => { const b = B.reduce((a, c) => c.v < a.v ? c : a); b.g.push(x); b.v += sh[x]; }); G.splice(0, G.length, ...B.map(b => b.g)); rest.length = 0; } }
      const mm = {}; Q.forEach(x => { const [r, c] = x.split('_').map(Number), a = mid(p, key(r, c - dx[s])); mm[x] = [a[0] + dx[s], a[1], a[2]]; });
      return { M: mm, W, Q, G, hv, odd: hv ? rest.length : 0, one: rest, sum: Object.values(sh).reduce((a, b) => a + b, 0) }; });
    if (D.some(d => !d.W.length || !d.Q.length)) return null;
    // the slide's own range ("accept 15 to 19"), else its number
    const R = [...I.answer.replace(/,(?=\d{3})/g, '').matchAll(/accept (\d+) to (\d+)/g)].map(x => [+x[1], +x[2]]), T = D.map(d => d.W.length + d.G.length), x100 = /100 m²/.test(low) ? 100 : 1;
    const mk = (S, w, g, tot, one) => { const z = Object.assign(paper(L), { gr: L.R, at: {}, C: k > 1 ? dx[1] + Math.max(...L.S[1].map(v => Math.ceil(v[0]))) : L.C, curve: L.S.map((p, s) => p.map(v => [r2(v[0] + dx[s]), v[1]])), cc: {}, names: [], tot: tot || '' });
      D.forEach((d, s) => { if (s < w) d.W.forEach((x, i) => { z.cc[x] = 'o'; z.num[x] = i + 1; }); if (s < g) { d.G.forEach((G, i) => G.forEach(x => { z.at[x] = D[s].M[x]; z.cc[x] = 'g'; if (D[s].M[x][2] > 0.1) z.num[x] = d.W.length + i + 1; })); if (one) d.one.forEach(x => { z.at[x] = D[s].M[x]; z.cc[x] = 'y'; z.num[x] = '½'; }); } if (k > 1) z.names.push([dx[s] + 3, L.R + 0.6, s < one ? `${'AB'[s]}: about ${T[s]}` : 'AB'[s], '']); }); if (k > 1) z.R += 1.2; setSh(S, z); };
    const cells = (s, svg, a) => a.map(x => svg.querySelector(`[data-kn="${x}"]`)), moW = s => (q, svg) => { D[s].W.forEach(x => q.fade(cells(s, svg, [x]), { ms: 200 })); }, moG = s => (q, svg) => { D[s].G.forEach(g => q.fade(cells(s, svg, g), { ms: 420 })); if (D[s].one.length) q.fade(cells(s, svg, D[s].one)); }, moT = (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')), sq = `square ${u}`;
    if (k > 1) { if (!/greater area/.test(low) || (R.length && T.some((v, i) => !R[i] || v < R[i][0] || v > R[i][1]))) return null; const w = T[0] > T[1] ? 'A' : 'B'; if (T[0] === T[1] || (I.exact && !new RegExp(`${w} has the greater area`, 'i').test(I.answer))) return null;
      const st = s => ({ say: `${'AB'[s]}: ${sp('o', D[s].W.length)} whole squares. The parts make about ${sp('g', D[s].G.length)} more.<br>${D[s].W.length} + ${D[s].G.length} = ${T[s]}. ${'AB'[s]} is about ${T[s]} ${sq}.`, run: S => mk(S, s + 1, s + 1, '', s + 1), mo: (q, svg) => { moW(s)(q, svg); moG(s)(q, svg); } });
      return { kind: 'estimate', eq: d => `<span class="eq-w">The greater area</span>${E.a(w, d)}`, steps: [{ say: 'Count the whole squares. Then put the part squares together.<br>Parts with the same number make about 1 whole.', run: S => mk(S, 0, 0) }, st(0), st(1), { say: `${Math.max(...T)} is greater than ${Math.min(...T)}. ${sp('a', w)} has the greater area.` + E.end('More squares means more area.', `${E.b(w)} has the greater area.`, ''), run: S => mk(S, 2, 2, '', 2) }] }; }
    const d = D[0], n = d.W.length, g = d.G.length;
    if (d.hv) { if (/estimate the|best estimate/.test(low)) return null; const h = d.Q.length, A = n + h / 2; if (!ok(n) || !ok(h)) return null; const tx = d.odd ? `${n + g} and a half` : String(A);
      return { kind: 'halves', eq: x => `<span class="eq-w">Area</span><span class="eq-op">=</span>${E.a(`${tx} ${sq}`, x)}`, steps: [{ say: 'The line cuts some squares in half. Look for the whole squares first.', run: S => mk(S, 0, 0) }, { say: `Count the whole squares: ${sp('o', n)}.`, run: S => mk(S, 1, 0), mo: moW(0) },
        { say: `There are ${h} half squares. 2 halves make 1 whole.<br>${h} halves make ${sp('g', d.odd ? `${g}½` : g)}.`, run: S => mk(S, 1, 1, '', 1), mo: moG(0) }, { say: `${sp('o', n)} + ${sp('g', d.odd ? `${g}½` : g)} = ${sp('a', d.odd ? `${n + g}½` : tx)}. The area is ${sp('a', tx)} ${sq}.` + E.end('2 half squares cover the same as 1 square.', `The area is ${E.b(tx)} ${sq}.`, ''), run: S => mk(S, 1, 1, `${tx} ${sq}`, 1), mo: moT }] }; }
    const V = T[0] * x100; let end = '', why = 'The parts are not exact, so we say about.', echo = `The area is about ${E.b(V.toLocaleString('en-US'))} ${sq}.`, ans = `about ${V.toLocaleString('en-US')} ${sq}`, q = 'Area';
    if (opts.length) { const o = opts.map(x => [x.id, TK.numsIn(x.t)[0]]).sort((a, b) => Math.abs(a[1] - T[0]) - Math.abs(b[1] - T[0])); if (!new RegExp(`^${o[0][0]}\\)`).test(I.answer)) return null; ans = `${o[0][0]}) ${o[0][1]} ${sq}`; q = 'Best estimate'; end = o[0][1] === T[0] ? `The best estimate is ${sp('a', ans)}.` : `The closest choice is ${sp('a', ans)}.`; echo = `The best estimate is ${E.b(o[0][1])} ${sq}.`; }
    else if (R.length ? V < R[0][0] || V > R[0][1] : Math.abs(T[0] - d.sum) > 1.6) return null;
    const m = low.match(/([a-z]+) says the shape touches (\d+) squares, so the area is \2/), who = m ? m[1][0].toUpperCase() + m[1].slice(1) : ''; if (/says|true|draw/.test(low) && !m) return null;
    if (m) { if (n + d.Q.length !== +m[2] || !/^no\b/i.test(I.answer)) return null; ans = 'No'; q = `Is ${who} right?`; end = `The area is about ${V} ${sq}, not ${m[2]}. ${sp('a', 'No')}, ${who} is not right.`; why = 'A part square is less than 1 square.'; }
    return { kind: 'estimate', eq: x => `<span class="eq-w">${q}</span>${E.a(ans, x)}`, steps: [{ say: m ? `${who} counts every square the shape touches as 1.<br>But some squares are only part covered.` : 'Look for the whole squares first. Then look at the part squares.', run: S => mk(S, 0, 0) }, { say: `Count the whole squares: ${sp('o', n)}.`, run: S => mk(S, 1, 0), mo: moW(0) },
      { say: `Put part squares together to make about 1 whole.<br>Parts with the same number go together. They make about ${sp('g', g)} more.`, run: S => mk(S, 1, 1), mo: moG(0) },
      { say: `${sp('o', n)} + ${sp('g', g)} = ${x100 > 1 || end ? T[0] : sp('a', T[0])}. ${x100 > 1 ? `That is about ${T[0]} squares. Each one is 100 square m.<br>${T[0]} × 100 = ${sp('a', V.toLocaleString('en-US'))}. The area is ${sp('a', ans)}.` : end || `The area is ${sp('a', ans)}.`}` + E.end(why, echo, ''), run: S => mk(S, 1, 1, m || opts.length ? `about ${V} ${sq}` : ans), mo: moT }] };
  }
  function tilePlan(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), glue = x => String(x).replace(/\b(cm|mm|km|m|in|ft|yd)(?=[\dA-Z])/g, '$1 '), ttl = String(P.title != null ? P.title : (window.LESSON || {}).title || ''), t0 = glue(I.text).trim(), t = (ttl && t0.startsWith(ttl) ? t0.slice(ttl.length) : t0).trim(), low = SM.lower(t), E = TK.EQ, all = [I.answer].concat(I.how).join(' ; '), nA = [I.answer].concat(I.exact ? [] : I.how).flatMap(x => TK.numsIn(x).concat(I.exact ? [] : TK.numsIn(String(x).replace(/(\d)\.(\d)/g, '$1. $2')))); // the how-to lines are run together: "5 + 2.14 cm"
    const ok = v => SM.agrees(I, v) || nA.includes(v), w0 = 'cm|mm|km|m|in|ft|yd|feet|units?', lens = [...t.matchAll(new RegExp(`(?<![\\d.,])(\\d{1,2})\\s*(${w0})\\b(?!²)`, 'gi'))].map(m => [+m[1], m[2].toLowerCase()]);
    const u = lens.length && new Set(lens.map(x => x[1])).size === 1 ? lens[0][1].replace(/^unit$/, 'units') : '', who = I.claim ? I.claim.who : '', fits = (C, R) => C >= 1 && R >= 1 && C <= 20 && R <= 12;
    let m;
    if (S0.line && /perimeter|count the sides/.test(low)) { const z = aroundPlan(S0, I, t, low, ok, I.opts); if (z) return z; }
    // choices of rectangles: "Which rectangles have a perimeter of 20 cm (and an area of 24)?" each one walked in turn
    if (I.opts.length >= 2 && I.opts.length <= 4 && (m = low.match(/which rectangles? (?:has|have) (?:an? area of (\d+) square cm and )?a perimeter of (\d+) (cm|m)\b/))) {
      const A = m[1] ? +m[1] : null, N = +m[2], v = m[3], O = I.opts.map(o => { const z = o.t.match(/^(\d+) (?:cm|m) by (\d+) (?:cm|m)/); return z ? [o.id, +z[1], +z[2]] : null; }); if (O.some(o => !o || !fits(o[1], o[2]))) return null;
      const hit = o => 2 * (o[1] + o[2]) === N && (A == null || o[1] * o[2] === A), H = O.filter(hit).map(o => o[0] + ')'); if (!H.length || (I.answer.match(/\b[a-d]\)/g) || []).join() !== H.join()) return null; const w = joinA(H);
      const st = O.map(o => { const p = 2 * (o[1] + o[2]), a = o[1] * o[2]; return { say: `${o[0]}) ${A == null ? '' : `Area: ${o[1]} × ${o[2]} = ${sp(a === A ? 'g' : 'o', a)}. `}Perimeter: ${o[1]} + ${o[2]} + ${o[1]} + ${o[2]} = ${sp(p === N ? 'g' : 'o', p)}.<br>${hit(o) ? 'Yes.' : 'No.'}`, run: S => { Object.assign(S, { C: o[1], R: o[2], unit: v, dm: 2, on: {}, col: {}, walk: 4, go: 0, per: o[1] === o[2] ? 'sq' : 'rect' }); S.rev.p = true; }, mo: (q, svg) => q.draw(svg.querySelectorAll('[data-e]')) }; });
      const z = O[O.length - 1], open = { say: A == null ? `Perimeter is the way around. Look for ${sp('y', `${N} ${v}`)}.` : `Look for 2 things: an area of ${sp('y', A)} and a perimeter of ${sp('y', N)}.`, run: S => { st[0].run(S); S.walk = 0; S.rev.p = false; } };
      return { kind: 'which', eq: d => `<span class="eq-w">Perimeter ${N}${A == null ? '' : `, area ${A}`}</span>${E.a(H.join(' '), d)}`, steps: (st.length > 4 ? [] : [open]).concat(st, [{ say: `${sp('a', w)} ${H.length > 1 ? 'have' : 'has'} ${A == null ? '' : `an area of ${A} square ${v} and `}a perimeter of ${N} ${v}.` + E.end(A == null ? 'Different rectangles can have the same perimeter.' : 'We check the area and the perimeter.', `The answer is ${E.b(w)}.`, ''), run: S => st[st.length - 1].run(S) }]) };
    }
    // a perimeter with something to work out first: 1 side of a square known, 2 squares joined
    if ((m = low.match(/i only know 1 side\. i cannot find the perimeter\D*(\d+) (cm|m)\b/)) && I.tf === false && ok(4 * +m[1]) && fits(+m[1], +m[1])) { const n = +m[1], W = walkSteps(n, n, m[2], true, `This is a square. We know 1 side: ${sp('y', `${n} ${m[2]}`)}.`); W[2].say = `A square has 4 equal sides. So every side is ${sp('y', n)}.`;
      W[3].say = `4 × ${n} = ${4 * n}. The perimeter is ${sp('a', `${4 * n} ${m[2]}`)}. ${sp('a', 'False')}, we can find it.` + E.end('A square has 4 equal sides.', `4 × ${n} is ${E.b(4 * n)}.`, ''); return { kind: 'perimeter', steps: W, eq: d => `<span class="eq-w">Is ${who || 'it'} right?</span>${E.a('False', d)}` }; }
    if ((m = low.match(/2 squares make a rectangle\. each square has sides of (\d+) (cm|m)\. find the perimeter/)) && ok(6 * +m[1]) && fits(2 * +m[1], +m[1])) { const n = +m[1], W = walkSteps(2 * n, n, m[2], false, `Join 2 squares side by side. The rectangle is ${n} + ${n} = ${sp('y', `${2 * n} ${m[2]}`)} long and ${sp('y', `${n} ${m[2]}`)} wide.`); return { kind: 'perimeter', steps: W, eq: eqPer(2 * n, n, m[2], false) }; }
    // the side across: opposite sides of a rectangle
    if (/^opposite sides of a rectangle are equal/.test(low) && lens.length === 1 && u && ok(lens[0][0])) { const n = lens[0][0], R = Math.max(2, Math.round(n * 0.6)), B = [[0, 0, n, 0, 0, -1], [n, 0, n, R, 1, 0], [n, R, 0, R, 0, 1], [0, R, 0, 0, -1, 0]];
      const mk = (S, k) => setSh(S, { C: n, R, c: {}, labs: [], num: {}, fillp: [[[0, 0], [n, 0], [n, R], [0, R]]], ed: B.map((b, i) => ({ x1: b[0], y1: b[1], x2: b[2], y2: b[3], ox: b[4], oy: b[5], c: i === 0 && k > 0 ? 'o' : i === 2 && k > 1 ? 'o' : 'n', t: i === 0 ? `${n} ${u}` : i === 2 ? (k > 1 ? `${n} ${u}` : '?') : '', y: i === 0 || k < 2 })) });
      return { kind: 'side', eq: d => `<span class="eq-w">The side across</span><span class="eq-op">=</span>${E.a(`${n} ${u}`, d)}`, steps: [{ say: `The top side is ${sp('y', `${n} ${u}`)}. Find the side across from it.`, run: S => mk(S, 0) }, { say: 'Opposite sides are across from each other. Look at the top side.', run: S => mk(S, 1), mo: (q, svg) => q.draw(svg.querySelectorAll('[data-ed="0"]')) }, { say: `The side across is the same length: ${sp('a', `${n} ${u}`)}.` + E.end('Opposite sides of a rectangle are equal.', `The side across is ${E.b(n)} ${u}.`, ''), run: S => mk(S, 2), mo: (q, svg) => q.draw(svg.querySelectorAll('[data-ed="2"]')) }] }; }
    // regular or irregular: a rectangle whose sides are not all equal
    if (/^circle regular or irregular for this rectangle/.test(low) && lens.length === 2 && lens[0][0] !== lens[1][0] && /irregular/i.test(I.answer) && fits(lens[0][0], lens[1][0])) { const [C, R] = [lens[0][0], lens[1][0]], W = walkSteps(C, R, u, false, 'Regular means: all sides are equal and all angles are equal.<br>This shape has 4 right angles. The angles are equal.'); W.length = 3; W[1].say = `Now look at the sides. The top is ${sp('o', C)}. The side is ${sp('g', R)}.`;
      W[2].say = `The sides are ${C}, ${R}, ${C} and ${R}. They are not all equal. It is ${sp('a', 'irregular')}.` + E.end('A regular shape has all sides equal.', `This rectangle is ${E.b('irregular')}.`, ''); return { kind: 'regular', steps: W, eq: d => `<span class="eq-w">Regular or irregular?</span>${E.a('irregular', d)}` }; }
    // the factor pairs of a number as rectangles
    if ((m = low.match(/^(?:write the factors of (\d+)\. then circle true or false|circle all the factor pairs of (\d+))/))) { const n = +(m[1] || m[2]), f = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) f.push([a, n / a]); if (n > 16 || f.length < 2 || f.length > 3) return null; const all2 = !!m[1], bad = all2 ? null : (low.match(/(\d+) × (\d+)/g) || []).map(x => x.split(' × ').map(Number)).filter(x => x[0] * x[1] !== n), fs = [...new Set(f.flat())].sort((a, b) => a - b); if (all2 && (!/true/i.test(I.answer) || !fs.every(ok))) return null;
      const pl = place(f.map(([r, c]) => Array(r).fill('1'.repeat(c))), 1), K = pl.at.map(a => a.L.map(x => x[0])), mk = (S, k) => { const sh = { C: pl.C, R: pl.R, c: {}, labs: [], names: pl.at.map((a, i) => [a.x + a.w / 2, a.y + a.h + 0.55, `${f[i][0]} × ${f[i][1]}`, '']).slice(0, k) }; K.slice(0, k).forEach((L, i) => paint(sh, L, i % 2 ? 'g' : 'o')); setSh(S, sh); }, w = f.map(x => x.join(' × ')).join(' and ');
      return { kind: 'pairs', eq: d => `<span class="eq-w">${all2 ? 'Factors' : 'Factor pairs'} of ${n}</span>${E.a(all2 ? fs.join(', ') : f.map(x => x.join(' × ')).join(', '), d)}`, steps: [{ say: `A factor pair of ${sp('y', n)} multiplies to make ${n}.<br>It makes a rectangle of ${n} squares.`, run: S => mk(S, 0) }, ...f.map(([r, c], i) => ({ say: `${r} row${r > 1 ? 's' : ''} of ${c}: ${r} × ${c} = ${n}. ${sp(i % 2 ? 'g' : 'o', `${r} × ${c}`)} is a factor pair.`, run: S => mk(S, i + 1), mo: cellMo(K[i]) })),
        { say: all2 ? `The factors are ${sp('a', fs.join(', '))}. Each pair makes a rectangle with an area of ${n}. ${sp('a', 'True')}.` + E.end('Rows times squares in each row is the area.', `The factors of ${n} are ${fs.join(', ')}.`, '') : `Circle ${sp('a', w)}.${bad.length ? ` ${bad[0].join(' × ')} is ${bad[0][0] * bad[0][1]}, not ${n}.` : ''}` + E.end(`Each pair makes ${n} squares.`, `${w} make ${n}.`, ''), run: S => mk(S, f.length) }] }; }
    // round counters leave gaps
    if ((m = low.match(/covers a rectangle with (\d+) counters\. is the area exactly \1/)) && /^no\b/i.test(I.answer) && S0.C * S0.R === +m[1]) { const set = (S, l) => { Object.assign(S, { C: S0.C, R: S0.R, unit: '', dm: 1, on: {}, col: {}, lit: l, ball: 1, ch: null }); S.rev.a = false; };
      return { kind: 'gaps', eq: d => `<span class="eq-w">Is the area exactly ${m[1]}?</span>${E.a('No', d)}`, steps: [{ say: `There are ${sp('y', S0.R)} rows of ${sp('y', S0.C)} counters. That is ${m[1]} counters.`, run: S => set(S, S0.R), mo: rowMo(0, S0.R) }, { say: 'Look between the counters. The white parts are gaps. No counter covers them.', run: S => { set(S, S0.R); S.gap = 1; }, mo: (q, svg) => q.fade(svg.querySelectorAll('.gp-gap')) }, { say: `The gaps are part of the rectangle too. ${sp('a', 'No')}, the area is not exactly ${m[1]}.` + E.end('Area units must cover with no gaps. Squares do.', `${E.b('No')}. Circles leave gaps.`, ''), run: S => { set(S, S0.R); S.gap = 1; } }] }; }
    // squares that touch only at the corners are not 1 shape
    if (/my 4 squares make 1 shape/.test(low) && /^no\b/i.test(I.answer) && /corner/.test(all)) { const L = [0, 1, 2, 3].map(i => key(i, i)), J = [key(1, 1), key(1, 2), key(2, 1), key(2, 2)], mk = (S, a) => setSh(S, Object.assign(paint({ C: 4, R: 4, c: {}, labs: [], num: {}, paper: 1 }, a ? J : L, a ? 'g' : 'o'), { dots: a ? [] : null }));
      return { kind: 'join', eq: d => `<span class="eq-w">Is ${who || 'it'} right?</span>${E.a('No', d)}`, steps: [{ say: `Here are 4 squares: ${sp('o', '1, 2, 3, 4')}.`, run: S => { mk(S); num0(S, L); }, mo: cellMo(L) }, { say: 'Look where they meet. They only touch at the corners. No sides join.', run: S => { mk(S); S.sh.dots = [[1, 1], [2, 2], [3, 3]]; }, mo: (q, svg) => q.ring([...svg.querySelectorAll('.sh-dot')], { gap: 500 }) }, { say: `1 shape needs squares that join side to side, like this. ${sp('a', 'No')}, ${who || 'it'} is not right.` + E.end('In 1 shape, the squares share sides.', 'Join side to side, not corner to corner.', ''), run: S => mk(S, 1), mo: cellMo(J) }] }; }
    // the same shape, turned
    if (/my shape is different from .* same area/.test(low) && S0.cells && S0.cells.length === 2 && /^no\b/i.test(I.answer)) { const [a, b] = S0.cells, turn = g => Array.from({ length: g[0].length }, (_, c) => g.map(r => r[c]).reverse().join('')), sig = g => g.join('/').replace(/[1-9]/g, '1'), n1 = whole(a), n2 = whole(b); let g = a, k = 0; while (k < 4 && sig(g) !== sig(b)) { g = turn(g); k++; } if (k === 4 || !k || n1 !== n2 || !ok(n1)) return null; const nm = [(low.match(/different from ([a-z]+)'s/) || [])[1], who.toLowerCase()].map(x => x ? x[0].toUpperCase() + x.slice(1) : '?');
      const mk = (S, c, tn) => { const pl = place([tn ? g : a, b], 1), z = { C: pl.C, R: pl.R, c: {}, labs: [], num: {}, names: pl.at.map((p, i) => [p.x + p.w / 2, p.y + p.h + 0.55, nm[i], '']) }; pl.at.forEach((p, i) => { paint(z, p.L.map(x => x[0]), i ? 'g' : 'o'); if (i < c) p.L.forEach((x, j) => { z.num[x[0]] = j + 1; }); }); setSh(S, z); }, nums2 = (q, svg) => svg.querySelectorAll('[data-kn]').forEach(e => q.fade([e], { ms: 200 }));
      return { kind: 'same', eq: d => `<span class="eq-w">Is ${who} right?</span>${E.a('No', d)}`, steps: [{ say: `Look at the 2 shapes. ${who} says: different shapes, the same area.`, run: S => mk(S, 0) }, { say: `Count: ${sp('o', n1)} squares and ${sp('g', n2)} squares. The areas are the same.`, run: S => mk(S, 2), mo: nums2 }, { say: `Turn ${nm[0]}'s shape. Now the 2 shapes match.`, run: S => mk(S, 0, 1) , mo: (q, svg) => q.to([...svg.querySelectorAll('[data-k]')].slice(0, n1), [{ transform: `rotate(${-90 * k}deg)`, transformOrigin: '20% 40%' }, { transform: 'rotate(0deg)', transformOrigin: '20% 40%' }], { ms: 1100 }) }, { say: `It is the same shape, turned. ${sp('a', 'No')}, ${who} is not right. The shapes are not different.` + E.end('A turned shape is still the same shape.', 'Same area. Same shape.', ''), run: S => mk(S, 0, 1) }] }; }
    // 2 grounds, each with a garden: the playing field is the rest
    if (/find each playing field/.test(low) && S0.cells && S0.cells.length === 2) { const sh = S0.cells, pl = place(sh, 1), G = sh.map(r => r.join('').replace(/[^1]/g, '').length), A = sh.map(whole), F = A.map((x, i) => x - G[i]), D = Math.abs(F[0] - F[1]), nm = (I.answer.match(/[A-Z][a-z]+ (?:Street|Road|Lane)/g) || []).slice(0, 2); if (nm.length < 2 || !F.every(ok)) return null;
      const mk = (S, k) => { const z = { C: pl.C, R: pl.R, c: {}, labs: [], names: pl.at.map((a, i) => [a.x + a.w / 2, a.y + a.h + 0.55, i < k ? `${nm[i]}: ${F[i]}` : nm[i], '']) }; pl.at.forEach(a => a.L.forEach(x => { z.c[x[0]] = x[1] === '1' ? 'o' : 'g'; })); setSh(S, z); };
      return { kind: 'field', eq: d => `<span class="eq-w">Difference</span><span class="eq-op">=</span>${E.a(`${D} square units`, d)}`, steps: [{ say: `Each school is ${sh[0].length} by ${sh[0][0].length}: ${A[0]} squares.<br>Take away the garden. The playing field is left.`, run: S => mk(S, 0) }, ...[0, 1].map(i => ({ say: `${nm[i]}: the garden is ${sp('o', G[i])}.<br>${A[i]} − ${G[i]} = ${sp('g', F[i])} squares of playing field.`, run: S => mk(S, i + 1), mo: (q, svg) => { q.light(pl.at[i].L.filter(x => x[1] !== '1').map(x => svg.querySelector(`[data-k="${x[0]}"]`))); q.fade(svg.querySelectorAll(`[data-nm="${i}"]`)); } })), { say: `The difference: ${Math.max(...F)} − ${Math.min(...F)} = ${sp('a', `${D} square units`)}.` + E.end('We subtract to find the difference.', `The difference is ${E.b(D)}.`, ''), run: S => mk(S, 2) }] }; }
    // 3 equal parts of different shapes
    if (/split the rectangle into 3 equal parts\. make (?:the parts|at least 2) different/.test(low) && S0.C === 6 && S0.R === 2 && ok(4)) { const P3 = [block(0, 0, 2, 2), [key(0, 2), key(1, 2), key(1, 3), key(1, 4)], [key(0, 3), key(0, 4), key(0, 5), key(1, 5)]], H3 = ['o', 'g', 'v'], mk = (S, k) => { const z = { C: 6, R: 2, c: {}, labs: [], num: {}, out: [[0, 0], [6, 0], [6, 2], [0, 2]] }; paint(z, block(0, 0, 6, 2), 'n'); P3.slice(0, k).forEach((L, i) => { paint(z, L, H3[i]); L.forEach((x, j) => { z.num[x] = j + 1; }); }); setSh(S, z); };
      return { kind: 'parts', eq: d => `<span class="eq-w">Each part</span><span class="eq-op">=</span>${E.a('4 squares', d)}`, steps: [{ say: `Count all the squares: 2 rows of 6 is ${sp('y', 12)}.`, run: S => mk(S, 0), mo: cellMo(block(0, 0, 6, 2)) }, { say: `3 equal parts: 12 ÷ 3 = ${sp('a', 4)}. Each part needs 4 squares.<br>Part 1 is a square: ${sp('o', 4)}.`, run: S => mk(S, 1), mo: cellMo(P3[0]) }, { say: `Part 2 is an L shape: ${sp('g', 4)}.`, run: S => mk(S, 2), mo: cellMo(P3[1]) }, { say: `Part 3 is what is left: ${sp('p', 4)}. All 3 parts have ${sp('a', '4 squares')}.<br>Other ways work too.` + E.end('Equal parts have the same area. They can look different.', `Each part has ${E.b(4)} squares.`, ''), run: S => mk(S, 3), mo: cellMo(P3[2]) }] }; }
    // a park of squares on a map, each 100 m²
    if ((m = low.match(/covers about (\d+) squares on a map\. 1 square is 100 m²/)) && ok(+m[1] * 100)) { const n = +m[1], w = n % 7 === 0 ? 7 : 5, h = Math.ceil(n / w), L = block(0, 0, w, h).slice(0, n), V = (n * 100).toLocaleString('en-US'), mk = (S, k, t) => { const z = { C: w, R: h, c: {}, labs: [], num: {}, curve: null, tot: t || '' }; paint(z, L, 'n'); paint(z, L.slice(0, k), 'g'); L.slice(0, k).forEach((x, i) => { z.num[x] = i + 1; }); setSh(S, z); };
      return { kind: 'estimate', eq: d => `${E.g(n)}<span class="eq-op">×</span>${E.g(100)}<span class="eq-op">=</span>${E.a(V, d)}`, steps: [{ say: `The park covers about ${sp('g', n)} squares.`, run: S => mk(S, n), mo: cellMo(L) }, { say: `1 square is ${sp('y', '100 square m')}. We have ${sp('g', n)} of them.`, run: S => { mk(S, n); L.forEach(x => { S.sh.num[x] = 100; }); }, mo: (q, svg) => q.fade(svg.querySelectorAll('[data-kn]')) }, { say: `${sp('g', n)} × 100 = ${sp('a', V)}. The area is about ${sp('a', `${V} square m`)}.` + E.end('Every square is worth 100 square m.', `The park is about ${E.b(V)} square m.`, ''), run: S => { mk(S, n, `about ${V} square m`); L.forEach(x => { S.sh.num[x] = 100; }); }, mo: (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')) }] }; }
    // 2 halves make 1 whole
    if (/^2 half squares make (?:_+ )?(?:1 )?whole square/.test(low)) { const mk = (S, k) => setSh(S, { C: 3, R: 2, c: {}, labs: [], num: {}, paper: 0, tri: k }); const mv = (q, svg) => q.to(svg.querySelectorAll('.sh-t2'), [{ transform: `translateX(${64 * 1.0}px)` }, { transform: 'translateX(0px)' }], { ms: 1100 });
      return { kind: 'halves', eq: d => `<span class="eq-w">2 half squares =</span>${E.a('1 whole square', d)}`, steps: [{ say: `Here are 2 half squares: ${sp('o', '1')} and ${sp('g', '2')}.`, run: S => mk(S, 1) }, { say: `Push them together. They make ${sp('a', '1')} whole square.` + E.end('Half and half is 1 whole.', `2 halves make ${E.b(1)} whole.`, ''), run: S => mk(S, 2), mo: mv }] }; }
    // circles leave gaps, squares do not
    if (/^which fills the rectangle with no gaps/.test(low) && /circle b\b/i.test(all)) { const set = (S, l, b, gp) => { Object.assign(S, { C: S0.C, R: S0.R, unit: '', dm: 1, on: {}, col: {}, lit: l, ball: b, ch: '', gap: gp, nn: 1 }); S.rev.a = false; };
      return { kind: 'gaps', eq: d => `<span class="eq-w">No gaps</span><span class="eq-op">=</span>${E.a('B', d)}`, steps: [{ say: 'A has circles. Look between the circles. There are gaps.', run: S => set(S, S0.R, 1, 1), mo: (q, svg) => q.fade(svg.querySelectorAll('.gp-gap')) }, { say: `B has squares. The squares touch side to side. There are no gaps. Circle ${sp('a', 'B')}.` + E.end('Squares fit together with no gaps.', `${E.b('B')} has no gaps.`, ''), run: S => set(S, S0.R, 0, 0), mo: rowMo(0, S0.R) }] }; }
    // the same number of squares, but bigger squares
    if (/says: "a and b have the same area\. they both have (\d+) squares/.test(low) && /^no\b.*bigger/i.test(I.answer) && S0.cells && S0.cells.length === 2) { const n = whole(S0.cells[0]), rw = S0.cells[0].length, cw = S0.cells[0][0].length; if (n !== rw * cw || whole(S0.cells[1]) !== n) return null; const z = 1.5, grid = (x, y, w, p) => { const L = []; for (let r = 0; r < rw; r++) for (let c = 0; c < cw; c++) L.push([x + c * w, y + r * w, w, p]); return L; };
      const mk = (S, k) => setSh(S, { C: Math.ceil(cw + 1 + cw * z), R: rw * z + 1.1, c: {}, labs: [], num: {}, big: grid(0, 0, 1, 'o').concat(grid(cw + 1, 0, z, 'g'), k ? [[cw + 1, 0, 1, 'o']] : []), names: [[cw / 2, rw * z + 0.6, `A: ${n}`, ''], [cw + 1 + cw * z / 2, rw * z + 0.6, `B: ${n}`, '']] });
      return { kind: 'same', eq: d => `<span class="eq-w">Is ${who} right?</span>${E.a('No', d)}`, steps: [{ say: `Count: A has ${sp('o', n)} squares. B has ${sp('g', n)} squares.`, run: S => mk(S, 0) }, { say: 'Now look at the size. Put 1 square from A on 1 square from B. The square in B is bigger.', run: S => mk(S, 1), mo: (q, svg) => { const e = [...svg.querySelectorAll('.sh-big')].pop(); q.to([e], [{ transform: `translateX(${-(cw + 1) * 64}px)` }, { transform: 'translateX(0px)' }], { ms: 1100 }); } }, { say: `The squares are not the same size. ${sp('a', 'No')}, ${who} is not right. B has more area.` + E.end('To compare, the squares must be the same size.', `${E.b('No')}. B has bigger squares.`, ''), run: S => mk(S, 1) }] }; }
    if (S0.line && /estimate|half squares|in half|touches \d+ squares/.test(low)) return estPlan(S0, I, low, ok, I.opts);
    if (/half squares/.test(low) && !S0.cells) return null;
    if (/cubes|estimate|triangle|angle\b/i.test(low.replace(/rectangle/g, ''))) return null;
    if (S0.cells && !/perimeter|^(?:make|draw) (?:a|2)/.test(low)) { const z = cellPlan(P, S0, I, t, low, ok); if (z) return z; if (S0.cells.length > 1 || !isRect(S0.cells[0])) return null; }
    // a perimeter, with or without the area
    if (/perimeter/.test(low) && !/which|circle|says|2 squares|draw/.test(low)) {
      if ((m = low.match(/area of (\d+) square (\w+)\. it is (\d+) \w+ long/))) {
        const A = +m[1], C = +m[3], R = A / C, un = m[2]; if (!Number.isInteger(R) || !fits(C, R) || !ok(R) || !ok(2 * (C + R))) return null;
        const W = walkSteps(C, R, un, C === R), base = S => { Object.assign(S, { C, R, unit: un, dm: 1, on: {}, col: {}, lit: 0, ball: 0, ch: 'c' }); S.rev.a = false; };
        W[2].say = `The width is ${sp('g', R)}. Go along 2 sides: ${sp('o', C)} and ${sp('g', R)}.<br>The other 2 sides are the same.`;
        return { kind: 'width', eq: d => `<span class="eq-w">Width</span>${E.a(R + ' ' + un, d)}<span class="eq-w">Perimeter</span>${E.a(2 * (C + R) + ' ' + un, d)}`, steps: [
          { say: `The area is ${sp('y', A)} square ${un}. The rectangle is ${sp('y', `${C} ${un}`)} long.<br>1 row is ${C} squares.`, run: S => { base(S); S.R = 1; S.lit = 1; }, mo: rowMo(0, 1) },
          { say: `Add rows of ${C} until you get ${A}: ${Array.from({ length: R }, (_, i) => (i + 1) * C).join(', ')}.<br>${A} ÷ ${C} = ${sp('a', R)}. The width is ${sp('a', `${R} ${un}`)}.`, run: S => { base(S); S.lit = R; S.ch = 'rc'; }, mo: rowMo(1, R) }, W[2], W[3]] };
      }
      if (/\barea\b/.test(low)) {
        if (lens.length !== 2 || !u) return null; const [C, R] = [lens[0][0], lens[1][0]], A = C * R, Pm = 2 * (C + R); if (!fits(C, R) || !ok(A) || !ok(Pm)) return null;
        const a = rowsPlan(C, R, { u, sq: 'square ' + u }).steps, W = walkSteps(C, R, u, C === R);
        W[2].say = `The perimeter is the way around: ${sp('o', C)}, ${sp('g', R)}, ${sp('o', C)}, ${sp('g', R)}.`;
        return { kind: 'both', eq: d => `<span class="eq-w">Area</span>${E.a(`${A} square ${u}`, d)}<span class="eq-w">Perimeter</span>${E.a(`${Pm} ${u}`, d)}`, steps: [a[0], a[1],
          { say: `${R} rows of ${C}: ${C} × ${R} = ${sp('a', A)}.<br>The area is ${sp('a', `${A} square ${u}`)}.`, run: a[a.length - 1].run, mo: rowMo(1, R) }, W[2], W[3]] };
      }
      const pr = perOf(t, Object.assign({}, P, { ans: (P.ans || []).concat(nA) })); if (!pr || !ok(2 * (pr.C + pr.R))) return null;
      return { kind: 'perimeter', steps: walkSteps(pr.C, pr.R, pr.u, pr.sq), eq: eqPer(pr.C, pr.R, pr.u, pr.sq) };
    }
    if (/perimeter/.test(low)) return null;
    if ((m = low.match(/^4 × (\d+) (cm|m) = /)) && fits(+m[1], +m[1]) && /sides/.test(all)) return { kind: 'perimeter', steps: walkSteps(+m[1], +m[1], m[2], true), eq: eqPer(+m[1], +m[1], m[2], true) };
    if ((m = low.match(/^2 × \((\d+) \+ (\d+)\) =/)) && u && fits(+m[1], +m[2]) && ok(2 * (+m[1] + +m[2]))) { const C = +m[1], R = +m[2], W = walkSteps(C, R, u, false, `The sides are ${sp('y', `${C} ${u}`)} and ${sp('y', `${R} ${u}`)}. This is the way around.`);
      W[2].say = `The other 2 sides are the same. So we have ${C} + ${R} two times.`; W[3].say = W[3].say.replace(/^.*?The perimeter/, `2 × (${C} + ${R}) = 2 × ${C + R} = ${sp('a', 2 * (C + R))}. The perimeter`);
      return { kind: 'perimeter', steps: W, eq: d => `<span class="eq-op">2 × (${C} + ${R}) =</span>${E.a(2 * (C + R), d)}` }; }
    if ((m = low.match(/^(\d+) \+ (\d+) \+ \1 \+ \2 =/)) && u && fits(+m[1], +m[2]) && ok(2 * (+m[1] + +m[2]))) return { kind: 'perimeter', steps: walkSteps(+m[1], +m[2], u, m[1] === m[2], `Add all 4 sides: ${sp('y', m[1])}, ${sp('y', m[2])}, ${sp('y', m[1])} and ${sp('y', m[2])}.`), eq: eqPer(+m[1], +m[2], u, false) };
    // a number squared
    if (/\d²(?!\s*=?\s*(?:cm|m)\b)|squared|square number/.test(low) && !/[a-z]²/.test(low)) {
      const ns = [...new Set([...low.matchAll(/(?<!\d)(\d{1,2})(?:²| squared)/g)].map(x => +x[1]))].filter(n => n > 0 && n <= 12);
      if (!ns.length && (m = low.match(/why (\d+) is a square number/)) && Number.isInteger(Math.sqrt(+m[1])) && +m[1] <= 144) { const n = Math.sqrt(+m[1]);
        return rowsPlan(n, n, { kind: 'square', open: `Draw ${sp('y', n)} rows of ${sp('y', n)} squares.`, last: `${sp('a', `${n} × ${n}`)} = ${m[1]}. The rows make a square.`, why: 'The number of rows is the number in each row.', echo: `${n} rows of ${n} make a square.`, eq: d => `${E.a(`${n} × ${n}`, d)}<span class="eq-op">=</span>${E.g(m[1])}` }); }
      if (ns.length === 2 && ns.every(n => ok(n * n))) { const a = ns.map(n => rowsPlan(n, n, { kind: 'square', open: `${n}² means ${sp('y', n)} × ${sp('y', n)}: ${n} rows of ${n}.` }).steps);
        const z = a[0][a[0].length - 1]; return { kind: 'square', eq: d => ns.map(n => `<span class="eq-w">${n}²</span><span class="eq-op">=</span>${E.a(n * n, d)}`).join(' '), steps: [a[0][0], { say: `${ns[0]} rows of ${ns[0]}: ${ns[0]} × ${ns[0]} = ${sp('a', ns[0] * ns[0])}.`, run: z.run, mo: rowMo(0, ns[0]) }, a[1][0], { say: a[1][a[1].length - 1].say, run: a[1][a[1].length - 1].run, mo: rowMo(0, ns[1]) }] }; }
      if (ns.length !== 1 || !ok(ns[0] * ns[0])) return null;
      const n = ns[0], v = I.claim ? TK.numsIn(I.claim.say.replace(/\d+²/g, '')).pop() : (m = low.match(/([a-z]+) says (\d+)/)) ? +m[2] : null, nm = who || (m ? m[1][0].toUpperCase() + m[1].slice(1) : '');
      if ((nm || I.tf != null) && v == null) return null;
      return rowsPlan(n, n, { kind: 'square', open: `${n}² means ${sp('y', n)} × ${sp('y', n)}: ${n} rows of ${n}.`, last: `${n} × ${n} = ${sp('a', n * n)}.`, tail: v == null ? '' : v === n * n ? ` ${nm} is right.${I.tf != null ? ` ${sp('a', 'True')}.` : ''}` : ` It is not ${v}. ${nm} is not right.${I.tf != null ? ` ${sp('a', 'False')}.` : ''}`,
        why: v === 2 * n ? `${v} is ${n} + ${n}. Squared means ${n} × ${n}.` : `Squared means the number times itself.`, echo: `${n} squared is ${E.b(n * n)}.`, eq: d => `<span class="eq-w">${n}²</span><span class="eq-op">=</span>${E.g(n)}<span class="eq-op">×</span>${E.g(n)}<span class="eq-op">=</span>${E.a(n * n, d)}` });
    }
    // the same squares, turned: 5 × 4 = 4 × ?
    if ((m = low.match(/^(\d+) × (\d+) = \2 ×/)) && fits(+m[2], +m[1]) && fits(+m[1], +m[2]) && ok(+m[1])) { const a = +m[1], b = +m[2], A = a * b, set = (S, C, R, ch) => { Object.assign(S, { C, R, dm: 1, on: {}, col: {}, lit: R, ball: 0, unit: '', ch }); S.rev.a = false; };
      return { kind: 'turn', eq: d => `${E.g(a)}<span class="eq-op">×</span>${E.g(b)}<span class="eq-op">=</span>${E.g(b)}<span class="eq-op">×</span>${E.a(a, d)}`, steps: [
        { say: `Draw ${sp('y', a)} rows of ${sp('y', b)}. That is ${A} squares.`, run: S => { set(S, b, a, null); }, mo: rowMo(0, a) },
        { say: `Turn it. Now there are ${sp('y', b)} rows. There are still ${A} squares.`, run: S => { set(S, a, b, 'r'); S.lit = 0; }, mo: (q, svg) => q.to(svg, [{ transform: 'rotate(-90deg)' }, { transform: 'rotate(0deg)' }], { ms: 900 }) },
        { say: `Count one row: ${sp('a', a)}. So ${a} × ${b} = ${b} × ${sp('a', a)}.` + E.end('Turning the rows does not change how many.', `${a} × ${b} = ${b} × ${E.b(a)}.`, ''), run: S => { set(S, a, b, null); S.lit = 1; }, mo: rowMo(0, 1) }] }; }
    // equal parts of a rectangle
    if ((m = low.match(/split the rectangle into (\d) equal parts/)) && !/different/.test(low)) { const k = +m[1], C = S0.C, R = S0.R, A = C * R, e = A / k, col = C % k === 0; if (!Number.isInteger(e) || (!col && R % k) || !ok(e) || !/shade/.test(low)) return null;
      const w = col ? C / k : C, h = col ? R : R / k, part = i => col ? block(i * w, 0, w, h) : block(0, i * h, w, h), ln = Array.from({ length: k - 1 }, (_, i) => col ? [(i + 1) * w, 0, (i + 1) * w, R] : [0, (i + 1) * h, C, (i + 1) * h]);
      const mk = (S, o) => setSh(S, Object.assign({ C, R, c: paint({ c: {} }, block(0, 0, C, R), 'n').c, labs: [], out: [[0, 0], [C, 0], [C, R], [0, R]] }, o));
      return { kind: 'parts', eq: d => `<span class="eq-w">Each part</span><span class="eq-op">=</span>${E.a(`${e} squares`, d)}`, steps: [
        { say: `Count all the squares: ${R} rows of ${C} is ${sp('y', A)}.`, run: S => mk(S), mo: cellMo(block(0, 0, C, R)) },
        { say: `Make ${sp('y', k)} equal parts: ${A} ÷ ${k} = ${sp('g', e)} squares in each part.`, run: S => mk(S) },
        { say: `Draw the lines. Each part has ${sp('g', e)} squares.`, run: S => mk(S, { ln }), mo: (q, svg) => q.draw(svg.querySelectorAll('.sh-ln')) },
        { say: `Shade ${sp('a', '1')} of the ${k} equal parts. That is ${sp('a', `1/${k}`)}.` + E.end('All the parts have the same area.', `${k} equal parts. Shade ${E.b(1)}.`, ''), run: S => { mk(S, { ln }); paint(S.sh, part(0), 'a'); }, mo: cellMo(part(0)) }] }; }
    // a shape to make: squares joined side to side, or 2 rectangles
    if (/^(?:make|draw|use the factor pairs|find all the rect) ?/.test(low) && !/shade more/.test(low) && (m = low.match(/area (?:of )?(\d+) (square units?|squares|cm²)/))) { const n = +m[1], sq = m[2].replace(/unit$/, 'units').replace('cm²', 'square cm'); if (n < 2 || n > 24) return null;
      if (/^draw 2 different/.test(low)) { const f = []; for (let a = Math.floor(Math.sqrt(n)); a >= 1; a--) if (n % a === 0) f.push([n / a, a]); if (f.length < 2) return null;
        const [[c1, r1], [c2, r2]] = f, C = c1 + 1 + c2, R = Math.max(r1, r2) + 1, A = block(0, 0, c1, r1), B = block(c1 + 1, 0, c2, r2), mk = (S, k) => { const sh = { C, R, c: {}, paper: 1, labs: [] }; if (k > 0) paint(sh, A, 'o'); if (k > 1) paint(sh, B, 'g'); setSh(S, sh); };
        return { kind: 'make', eq: d => `<span class="eq-w">Area</span><span class="eq-op">=</span>${E.g(`${n} ${sq}`)}`, steps: [{ say: `Each shape must have ${sp('y', n)} squares.<br>Here is one way.`, run: S => mk(S, 0) },
          { say: `Shape 1: ${r1} row${r1 > 1 ? 's' : ''} of ${c1}. ${r1} × ${c1} = ${sp('o', n)}.`, run: S => mk(S, 1), mo: cellMo(A) },
          { say: `Shape 2: ${r2} row${r2 > 1 ? 's' : ''} of ${c2}. ${r2} × ${c2} = ${sp('g', n)}.` + E.end('Different shapes can have the same area.', `Both have an area of ${E.b(n)} squares.`, ''), run: S => mk(S, 2), mo: cellMo(B) }] }; }
      if (/^(?:use the factor pairs|find all the rect|draw a rectangle)/.test(low)) { const f = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) f.push([a, n / a]); const one = /^draw a/.test(low), F = one ? f.slice(-1) : f; if (F.length > 4 || (!one && F.length < 2)) return null;
        const pl = place(F.map(([r, c]) => Array(r).fill('1'.repeat(c))), 1), K = pl.at.map(a => a.L.map(x => x[0])), mk = (S, k) => { const sh = { C: pl.C, R: pl.R, c: {}, labs: [], names: pl.at.map((a, i) => [a.x + a.w / 2, a.y + a.h + 0.55, `${F[i][0]} × ${F[i][1]}`, '']).slice(0, k) }; K.slice(0, k).forEach((L, i) => paint(sh, L, i % 2 ? 'g' : 'o')); setSh(S, sh); };
        const st = F.map(([r, c], i) => ({ say: `${r} row${r > 1 ? 's' : ''} of ${c}: ${sp('a', `${r} × ${c}`)} = ${n}.`, run: S => mk(S, i + 1), mo: cellMo(K[i]) })), lastS = st[st.length - 1]; lastS.say += (one ? ` The area is ${sq === 'squares' ? n + ' squares' : n + ' ' + sq}.<br>Other rectangles work too.` : `<br>That is all ${F.length} rectangles.`) + E.end('Rows times squares in each row is the area.', one ? `${F[0][0]} × ${F[0][1]} is ${E.b(n)}.` : `${F.length} rectangles have an area of ${n}.`, '');
        return { kind: 'pairs', eq: d => one ? `${E.a(`${F[0][0]} × ${F[0][1]}`, d)}<span class="eq-op">=</span>${E.g(n)}` : `<span class="eq-w">Area ${n}</span>${E.a(F.map(x => x.join(' × ')).join(', '), d)}`, steps: [{ say: one ? `Find 2 numbers that multiply to make ${sp('y', n)}.` : `Find every pair of numbers that multiply to make ${sp('y', n)}.`, run: S => mk(S, 0) }, ...st] }; }
      if (!/^(?:make|draw) a (?:compound )?shape/.test(low)) return null;
      const C = S0.C, R = S0.R; let L, w = Math.min(C - 1, Math.max(Math.ceil(Math.sqrt(n)), Math.ceil(n / Math.max(1, R - 1))));
      if (/compound/.test(low)) { const k = Math.floor(Math.sqrt(n - 1)), z = n - k * k; if (k + z > C || k > R || k < 2) return null; const A = block(0, 0, k, k), B = block(k, k - 1, z, 1), mk = (S, i) => { const sh = { C, R, c: {}, paper: 1, labs: [] }; if (i > 0) paint(sh, A, 'o'); if (i > 1) paint(sh, B, 'g'); setSh(S, sh); };
        return { kind: 'make', eq: d => `${E.g(k * k)}<span class="eq-op">+</span>${E.g(z)}<span class="eq-op">=</span>${E.a(n, d)}`, steps: [{ say: `A compound shape is 2 or more shapes joined.<br>We need ${sp('y', n)} squares in all.`, run: S => mk(S, 0) }, { say: `Draw a ${k} by ${k} square. That is ${sp('o', k * k)} squares.`, run: S => mk(S, 1), mo: cellMo(A) },
          { say: `Join 1 row of ${z}. ${sp('o', k * k)} + ${sp('g', z)} = ${sp('a', n)} squares.` + E.end('The 2 shapes join along a side.', `${k * k} + ${z} = ${E.b(n)} squares.`, ''), run: S => mk(S, 2), mo: cellMo(B) }] }; }
      if (n % w === 0 && n > w + 1 && n / w < R && w + 1 < C) w++;
      L = Array.from({ length: n }, (_, i) => key(Math.floor(i / w), i % w)); if (Math.ceil(n / w) > R) return null;
      const mk = (S, k) => setSh(S, paint({ C, R, c: {}, paper: 1, labs: [], num: Object.fromEntries(L.slice(0, k).map((x, i) => [x, i + 1])) }, L.slice(0, k), 'o')), to = (a, b) => (q, svg) => L.slice(a, b).forEach(x => { q.fade(svg.querySelectorAll(`[data-k="${x}"], [data-kn="${x}"]`), { ms: 380 }); });
      return { kind: 'make', eq: d => `<span class="eq-w">Area</span><span class="eq-op">=</span>${E.g(`${n} ${sq}`)}`, steps: [{ say: `We need ${sp('y', n)} ${sq}. Shade 1 square first.`, run: S => mk(S, 1), mo: to(0, 1) },
        { say: `Shade the next square, side to side. Count each one: ${Array.from({ length: n - 1 }, (_, i) => i + 1).slice(0, 9).join(', ')}${n > 10 ? ' ...' : ''}.`, run: S => mk(S, n - 1), mo: to(1, n - 1) },
        { say: `Shade number ${sp('a', n)} and stop. The area is ${sp('a', n)} ${sq}.<br>Other shapes work too.` + E.end('Every square joins a side of another square.', `The area is ${E.b(n)} ${sq}.`, ''), run: S => mk(S, n), mo: to(n - 1, n) }].filter((x, i) => n > 2 || i !== 1) }; }
    // a pond in a garden: whole take away part
    if ((m = low.match(/(\d+) (\w+) long and (\d+) \w+ wide\. an? (\w+) in it is (\d+) \w+ by (\d+)/))) { const [C, R, a, b] = [+m[1], +m[3], +m[5], +m[6]], un = m[2], A = C * R, B = a * b; if (!fits(C, R) || a > C - 2 || b > R - 2 || !ok(A - B)) return null;
      const x = Math.floor((C - a) / 2), y = Math.floor((R - b) / 2), W = block(0, 0, C, R), D = block(x, y, a, b), nm = m[4], big = (low.match(/^an? (\w+)/) || [])[1] || 'whole';
      const mk = (S, k) => { const sh = { C, R, c: {}, labs: [['t', 0, C, 0, `${C} ${un}`], ['l', 0, R, 0, `${R} ${un}`]], out: [[0, 0], [C, 0], [C, R], [0, R]], cut: [x, y, a, b], tags: [[x, y, a, b, nm, `${a} ${un} by ${b} ${un}`]] }; paint(sh, W, k > 0 ? 'o' : 'n'); if (k !== 1) paint(sh, D, k > 1 ? 'g' : 'n'); if (k > 2) sh.tot = `${A - B} square ${un}`; setSh(S, sh); };
      return { kind: 'cut', eq: d => `<span class="eq-w">whole</span><span class="eq-op">−</span><span class="eq-w">${nm}</span><span class="eq-op">=</span>${E.a(`${A - B} square ${un}`, d)}`, steps: [{ say: `The ${big} is ${sp('y', `${C} ${un}`)} by ${sp('y', `${R} ${un}`)}. The ${nm} is ${sp('y', `${a} ${un}`)} by ${sp('y', `${b} ${un}`)}.`, run: S => mk(S, 0) },
        { say: `The whole ${big}: ${C} × ${R} = ${sp('o', A)} square ${un}.`, run: S => mk(S, 1), mo: cellMo(W) }, { say: `The ${nm}: ${a} × ${b} = ${sp('g', B)} square ${un}.`, run: S => mk(S, 2), mo: cellMo(D) },
        { say: `Take away the ${nm}: ${sp('o', A)} − ${sp('g', B)} = ${sp('a', `${A - B} square ${un}`)}.` + E.end(`The ${nm} is not part of the area we want.`, `${A} − ${B} = ${E.b(A - B)}.`, ''), run: S => mk(S, 3), mo: (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')) }] }; }
    // an L of 6 sides, named in order round the shape: 2 rectangles, or the whole take away the cut-out
    if (/find the area|split it another way/.test(low) && lens.length === 6 && u) { const alt = /another way/.test(low); const [a, b, c, d, e, f] = lens.map(x => x[0]); if (a + c !== e || b + d !== f || !fits(e, f)) return null;
      const cut = /cut-out/.test(low), A = cut ? e * f : alt ? a * b : a * f, B = cut ? c * b : alt ? e * d : c * d, T0 = cut ? A - B : A + B; if (!ok(T0) && !(ok(A) && ok(B))) return null;
      const LA = cut ? block(0, 0, e, f) : alt ? block(0, 0, a, b) : block(0, 0, a, f), LB = cut ? block(a, 0, c, b) : alt ? block(0, b, e, d) : block(a, b, c, d), shp = block(0, 0, a, f).concat(block(a, b, c, d)), un = `square ${u}`;
      const mk = (S, k) => { const sh = { C: e, R: f, c: {}, out: [[0, 0], [a, 0], [a, b], [e, b], [e, f], [0, f]], labs: [['t', 0, a, 0, `${a} ${u}`], ['r', 0, b, a, `${b} ${u}`], ['t', a, e, b, `${c} ${u}`], ['r', b, f, e, `${d} ${u}`], ['b', 0, e, f, `${e} ${u}`], ['l', 0, f, 0, `${f} ${u}`]] };
        paint(sh, shp, 'n'); if (cut) { sh.cut = [a, 0, c, b]; if (k === 1) paint(sh, LA, 'o'); if (k > 1) { paint(sh, shp, 'o'); paint(sh, LB, 'g'); } if (k > 2) LB.forEach(x => delete sh.c[x]); }
        else { sh.ln = alt ? [[0, b, a, b]] : [[a, b, a, f]]; sh.tags = alt ? [[0, 0, a, b, 'A'], [0, b, e, d, 'B']] : [[0, 0, a, f, 'A'], [a, b, c, d, 'B']]; if (k > 0) paint(sh, LA, 'o'); if (k > 1) paint(sh, LB, 'g'); }
        if (k > 2) sh.tot = `${T0} ${un}`; setSh(S, sh); };
      return { kind: cut ? 'cut' : 'ell', eq: x => `<span class="eq-w">${cut ? 'whole' : 'A'}</span><span class="eq-op">${cut ? '−' : '+'}</span><span class="eq-w">${cut ? 'cut-out' : 'B'}</span><span class="eq-op">=</span>${E.a(`${T0} ${un}`, x)}`, steps: [
        { say: cut ? `Think of the whole rectangle: ${sp('y', `${e} ${u}`)} by ${sp('y', `${f} ${u}`)}.<br>The corner is cut out.` : `Split the shape ${alt ? 'another way:' : 'into'} 2 rectangles, A and B.`, run: S => mk(S, 0), mo: (q, svg) => q.draw(svg.querySelectorAll('.sh-ln, .sh-cut')) },
        { say: cut ? `Whole: ${e} × ${f} = ${sp('o', A)} ${un}.` : `A is ${a} ${u} by ${alt ? b : f} ${u}: ${a} × ${alt ? b : f} = ${sp('o', A)} ${un}.`, run: S => mk(S, 1), mo: cellMo(LA) }, { say: cut ? `Cut-out: ${c} × ${b} = ${sp('g', B)} ${un}.` : `B is ${alt ? e : c} ${u} by ${d} ${u}: ${alt ? e : c} × ${d} = ${sp('g', B)} ${un}.`, run: S => mk(S, 2), mo: cellMo(LB) },
        { say: `${cut ? 'Take away the cut-out' : 'Add A and B'}: ${sp('o', A)} ${cut ? '−' : '+'} ${sp('g', B)} = ${sp('a', `${T0} ${un}`)}.` + E.end(cut ? 'The cut-out is not part of the shape.' : alt ? 'Any way you split it, the area is the same.' : 'The 2 rectangles cover the whole shape.', `${A} ${cut ? '−' : '+'} ${B} = ${E.b(T0)}.`, ''), run: S => mk(S, 3), mo: (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')) }] }; }
    if (NONRECT.test(t) || /shaded|which|circle the shape|circle all|yes ?no|counters|shade more|not equal|split|fills|\bab\b|find the area of the shape/.test(low) && !/odd number of squares/.test(low)) return null;
    // a square of an odd number of squares
    if (/cannot make a square with an odd number/.test(low) && I.answer.match(/^No\b/i)) return rowsPlan(3, 3, { kind: 'odd', open: `Try ${sp('y', 9)} squares. 9 is an odd number.<br>Make ${sp('y', 3)} rows of ${sp('y', 3)}.`, last: `3 rows of 3 make a square with ${sp('a', 9)} squares. ${sp('a', 'No')}, ${who || 'that'} is not right.`, why: '9 is odd, and 3 rows of 3 make a square.', echo: '3 rows of 3 make a square.', eq: d => `<span class="eq-w">Is ${who} right?</span>${E.a('No', d)}` });
    // rows of squares: the words' rows, the 2 sides, the rows the answer names, or the set-up's own rectangle
    if ((m = low.match(/has (\d+) rows of (\d+) squares\. ([a-z]+) says there are (\d+) squares\. is \3 right/)) && I.answer) { const C = +m[2], R = +m[1], v = +m[4], A = C * R, nm = m[3][0].toUpperCase() + m[3].slice(1), yes = v === A; if (!fits(C, R) || !ok(A) || yes !== /^yes/i.test(I.answer)) return null;
      return rowsPlan(C, R, { kind: 'claim', last: `${R} rows of ${C}: ${R} × ${C} = ${sp('a', A)} squares${yes ? '' : `, not ${v}`}. ${sp('a', yes ? 'Yes' : 'No')}, ${nm} is ${yes ? '' : 'not '}right.`, why: v === C + R ? `${v} is ${R} + ${C}. We must count every row.` : null, eq: d => `<span class="eq-w">Is ${nm} right?</span>${E.a(yes ? 'Yes' : 'No', d)}` }); }
    const q0 = /count the rows|how many squares|count (?:all )?the squares/.test(low) && !/\d rows/.test(low), area = /\barea\b/.test(low), usq = u ? `square ${u}` : (m = low.match(/square (cm|m|units?|feet)\b/)) ? `square ${m[1].replace(/^unit$/, 'units')}` : 'squares';
    let d = null, eq; const cr = S0.cells && S0.cells.length === 1 && isRect(S0.cells[0]) ? [S0.cells[0][0].length, S0.cells[0].length] : null;
    if ((m = low.match(/(\d+) rows? (?:and|of) (\d+)/))) d = [+m[2], +m[1]];
    else if ((m = low.match(/^(\d+)((?: \+ \1)+) =/))) { d = [+m[1], m[2].split('+').length]; const [C, R] = d; eq = x => `${Array(R).fill(C).map(E.g).join('<span class="eq-op">+</span>')}<span class="eq-op">=</span>${E.a(C * R, x)}`; }
    else if ((m = low.match(/^(\d+) × (\d+) =\s*$/))) d = [+m[2], +m[1]];
    else if (cr && (area || q0) && ok(cr[0] * cr[1])) d = cr;
    else if (area && lens.length === 2 && u) d = [lens[0][0], lens[1][0]];
    else if ((area || q0) && (m = all.match(/(\d+) rows? of (\d+)/))) d = [+m[2], +m[1]];
    else if (area && /each square is/.test(low) && (m = I.answer.match(/^(\d+) × (\d+) = \d+/))) d = [+m[2], +m[1]];
    else if (q0 && !/shape/.test(low) && nA.includes(S0.C * S0.R)) d = [S0.C, S0.R];
    else if (area && /area of the rectangle/.test(low) && ok((S0.C - 2) * (S0.R - 2)) && S0.C > 3 && S0.R > 3) d = [S0.C - 2, S0.R - 2];
    if (!d || !fits(d[0], d[1])) return null; const [C, R] = d, A = C * R; if (!ok(A)) return null;
    if (I.tf != null) { const v = I.claim && (m = I.claim.say.match(/area of (\d+)/)) ? +m[1] : null; if (v == null || (v === A) !== I.tf) return null;
      return rowsPlan(C, R, { kind: 'claim', u, sq: usq, last: `${C} × ${R} = ${sp('a', A)}. The area is ${A} ${usq}${I.tf ? '' : `, not ${v}`}. ${sp('a', I.tf ? 'True' : 'False')}.`, why: v === C + R ? `${v} is ${C} + ${R}. For the area we multiply.` : 'Area is rows times squares in each row.', eq: x => `<span class="eq-w">Is the area ${v}?</span>${E.a(I.tf ? 'True' : 'False', x)}` }); }
    if (who || I.opts.length) return null;
    return rowsPlan(C, R, { u, sq: usq, area, count: q0 && !lens.length, eq: eq || (u ? x => `${E.g(C)}<span class="eq-op">×</span>${E.g(R)}<span class="eq-op">=</span>${E.a(A, x)}<span class="eq-w">${usq}</span>` : null), last: u ? `${C} × ${R} = ${sp('a', A)}.` : null, echo: area ? `The area is ${E.b(A)} ${usq}.` : null,
      open: /columns/.test(low) ? `Draw lines to make ${sp('y', R)} rows and ${sp('y', C)} columns.` : /^\d+ \+/.test(low) ? `${Array(R).fill(C).join(' + ')} is ${sp('y', R)} rows of ${sp('y', C)}.` : /^\d+ ×/.test(low) ? `${R} × ${C} means ${sp('y', R)} rows of ${sp('y', C)}.` : null });
  }
  return { CL, rowMo, cellsOf, parseCells, lineOf, parseLine, lineCells, place, isRect, tilePlan };
  })(), { CL, rowMo, parseCells, lineOf, parseLine, lineCells, place, isRect, tilePlan } = TILE;
  /* ---------------------------------------------------------------- shapes, lines and symmetry (22 Dec, round 2): Grid paper and
     Geoboard read the problem's own picture (its shapes, lines, dashed mirror line, shaded squares) and work through it.
     Kinds: complete the other half, squares shaded across a mirror line, a reflection that is right or wrong, lines of symmetry
     (draw, count, check, pick), parallel and perpendicular lines (check, pick, draw), vertical and horizontal lines, how far from
     the line, a shape with a given area or perimeter, the last sides of a shape, polygons (closed, straight sides, regular, name),
     kinds of triangles, equal parts, the perimeter of a regular shape. The answer is checked with the lesson's answer.
     The picture: D = { look: 'fig', F: [figure ...] }, a figure: { W, H, ox, oy (its box, in units), g: { C, R, pegs } or null,
     els: [{ m, t: 'poly' | 'line' | 'cell' | 'dot' | 'tag' | 'ra' | 'tick' | 'arrow', k: color, ... }], nm, cap } */
  const GEO = (() => {
    const FC = { s: ['#E4ECF5', '#1d2733'], o: ['#FFD8B5', '#e07a1f'], g: ['#CDEEDB', '#1e8a4c'], a: ['#D6E6FF', '#1857b8'], y: ['#FDE68A', '#b98a00'], r: ['none', '#d62828'], n: ['#fff', '#1d2733'], w: ['#fff', '#6B6158'], q: ['none', '#6B6158'] };
    const dst = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]), isRed = c => { const m = String(c || '').match(/^#([\da-f]{2})([\da-f]{2})([\da-f]{2})$/i); return /red/i.test(c || '') || !!m && parseInt(m[1], 16) > 170 && parseInt(m[2], 16) < 95 && parseInt(m[3], 16) < 95; };
    const refl = (p, [a, b]) => { const dx = b[0] - a[0], dy = b[1] - a[1], u = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy), f = [a[0] + u * dx, a[1] + u * dy]; return [2 * f[0] - p[0], 2 * f[1] - p[1]]; };
    const boxOf = P => { const X = P.map(p => p[0]), Y = P.map(p => p[1]); return [Math.min(...X), Math.min(...Y), Math.max(...X), Math.max(...Y)]; };
    const mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], rn = k => Array.from({ length: k }, (_, i) => i), Cp = w => w.charAt(0).toUpperCase() + w.slice(1), an = w => (/^[aeio]/i.test(w) ? 'an ' : 'a ') + w, plu = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
    const joinW = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
    /* ---- the picture */
    const capT = f => (f.nm || '') + (f.cap ? `${f.nm ? ': ' : ''}${f.cap.t}` : '');
    // every step keeps the same size: the room for the labels of the later steps is there from step 1
    const tagOut = (f, e) => { if (e.t !== 'tag' || !e.d) return false; if (!f.g || !e.p) return true; const x = e.p[0] + e.d[0] * 0.95, y = e.p[1] + e.d[1] * 0.95; return x < f.ox || y < f.oy || x > f.ox + f.W || y > f.oy + f.H; };
    const keep = L => { const D = L.map(x => x.D).filter(d => d && d.look === 'fig'), n = D.length && D[0].F.length; if (!n || D.some(d => d.F.length !== n)) return L; const k = { lab: D.some(d => d.F.some(f => f.nm || f.cap)), mg: D.some(d => d.F.some(f => f.els.some(e => tagOut(f, e)))), caps: rn(n).map(i => D.map(d => capT(d.F[i])).sort((a, b) => b.length - a.length)[0]) }; rn(n).forEach(i => { const b = boxOf(D.flatMap(d => { const f = d.F[i]; return [[f.ox, f.oy], [f.ox + f.W, f.oy + f.H]]; })); D.forEach(d => { Object.assign(d.F[i], { ox: b[0], oy: b[1], W: b[2] - b[0], H: b[3] - b[1] }); }); }); D.forEach(d => { d.keep = k; }); return L; };
    function scene(D, w, h) {
      const ARR = window.AwsajArr, chip = ARR.kit.chip, cw = ARR.kit.chipW, e1 = v => (+v).toFixed(1), F = D.F, n = F.length, fs = clamp(Math.min(w / (n > 3 ? 30 : 24), h / (n > 3 ? 11 : 9)), 16, 30), M = 16, kp = D.keep || {};
      const lab = kp.lab || F.some(f => f.nm || f.cap) ? fs * 1.35 + 14 : 0, mg = kp.mg || F.some(f => f.els.some(e => tagOut(f, e))) ? fs * 1.35 + 14 : 8;
      let best = null; for (let k = 1; k <= Math.min(3, n); k++) { const per = Math.ceil(n / k); if (k > 1 && n < 3 && w > h) continue; const rows = rn(k).map(i => F.slice(i * per, (i + 1) * per)).filter(r => r.length), gapX = 26;
        const minW = f => { let t = capT(f); const k = kp.caps && kp.caps[F.indexOf(f)]; if (k && k.length > t.length) t = k; return t ? cw(t, fs, 'n') + 4 : 0; };
        let u = 90; const colW = (r, u) => r.map(f => Math.max(f.W * u + 2 * mg, minW(f))), H = u => rows.reduce((a, r) => a + Math.max(...r.map(f => f.H)) * u + 2 * mg + lab, 0) + (rows.length - 1) * 8;
        while (u > 4 && (H(u) > h - 2 * M + 8 || rows.some(r => colW(r, u).reduce((a, b) => a + b, 0) + gapX * (r.length - 1) > w - 2 * M))) u *= 0.97; if (!best || u > best.u * 1.08) best = { u, rows, colW, H: H(u) }; }
      const { u, rows, colW } = best; let y = Math.max(M - 6, (h - best.H) / 2), g = '', idx = 0;
      rows.forEach(r => {
        const CW = colW(r, u), tw = CW.reduce((a, b) => a + b, 0) + 26 * (r.length - 1), Hm = Math.max(...r.map(f => f.H)) * u; let x = (w - tw) / 2;
        r.forEach((f, i) => {
          const x0 = x + (CW[i] - f.W * u) / 2 - f.ox * u, y0 = y + mg + (Hm - f.H * u) / 2 - f.oy * u, X = q => e1(x0 + q * u), Y = q => e1(y0 + q * u), pr = n > 1 ? `f${idx}-` : '', cx = x + CW[i] / 2; idx++; x += CW[i] + 26;
          const G = f.g; if (G) { if (G.pegs) { g += `<rect x="${X(-0.55)}" y="${Y(-0.55)}" width="${e1((G.C + 1.1) * u)}" height="${e1((G.R + 1.1) * u)}" rx="16" fill="#FFFDF7" stroke="#2B211B" stroke-width="4"/>`; for (let a = 0; a <= G.R; a++) for (let b = 0; b <= G.C; b++) g += `<circle cx="${X(b)}" cy="${Y(a)}" r="${e1(clamp(u * 0.07, 3, 6))}" fill="#2E2A27"/>`; }
            else { g += `<rect x="${X(0)}" y="${Y(0)}" width="${e1(G.C * u)}" height="${e1(G.R * u)}" fill="#fff"/>`; let p = ''; for (let a = 0; a <= G.R; a++) p += `M${X(0)} ${Y(a)}H${X(G.C)}`; for (let b = 0; b <= G.C; b++) p += `M${X(b)} ${Y(0)}V${Y(G.R)}`; g += `<path d="${p}" fill="none" stroke="#aab6c2" stroke-width="1.8"/>`; } }
          const lw = clamp(u * 0.09, 4, 7), late = [];
          f.els.forEach(e => {
            const c = FC[e.k] || FC.s, id = ` data-m="${pr}${e.m || 'z'}."`;
            if (e.t === 'cell') g += `<g${id}><rect x="${X(e.c)}" y="${Y(e.r)}" width="${e1(u)}" height="${e1(u)}" fill="${c[0]}" stroke="${c[1]}" stroke-width="3"/>${e.s ? `<text x="${X(e.c + 0.5)}" y="${Y(e.r + 0.53)}" text-anchor="middle" dominant-baseline="central" font-size="${e1(clamp(u * 0.5, 14, 30))}" font-weight="800" fill="#1d2733">${e.s}</text>` : ''}</g>`;
            else if (e.t === 'poly') g += `<path${id} d="${'M' + e.v.map(p => `${X(p[0])} ${Y(p[1])}`).join('L') + (e.open ? '' : 'Z')}" fill="${e.open || e.line ? 'none' : c[0]}"${e.op ? ` fill-opacity="${e.op}"` : ''} stroke="${e.nos ? 'none' : c[1]}" stroke-width="${e1(e.w || lw)}" stroke-linejoin="round" stroke-linecap="round"${e.dash ? ' stroke-dasharray="10 9"' : ''}/>`;
            else if (e.t === 'circ') g += `<circle${id} cx="${X(e.p[0])}" cy="${Y(e.p[1])}" r="${e1(e.r * u)}" fill="${c[0]}" stroke="${c[1]}" stroke-width="${e1(lw)}"/>`;
            else if (e.t === 'line') { const p = `x1="${X(e.a[0])}" y1="${Y(e.a[1])}" x2="${X(e.b[0])}" y2="${Y(e.b[1])}"`; (e.top ? late : { push: z => { g += z; } }).push(`<g${id}>${e.dash ? `<line ${p} stroke="#fff" stroke-width="${e1(lw + 4)}" stroke-opacity=".7"/>` : ''}<line ${p} stroke="${c[1]}" stroke-width="${e1(e.w || lw)}" stroke-linecap="round"${e.dash ? ' stroke-dasharray="13 10"' : ''}/></g>`); }
            else if (e.t === 'arrow') { const a = [x0 + e.a[0] * u, y0 + e.a[1] * u], b = [x0 + e.b[0] * u, y0 + e.b[1] * u], L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, z = clamp(u * 0.28, 11, 18), bx = b[0] - ux * z, by = b[1] - uy * z; late.push(`<g${id}><path d="M${e1(a[0])} ${e1(a[1])}L${e1(bx)} ${e1(by)}" stroke="#fff" stroke-width="9"/><path d="M${e1(a[0])} ${e1(a[1])}L${e1(bx)} ${e1(by)}" stroke="${c[1]}" stroke-width="5" stroke-linecap="round"/><path d="M${e1(b[0])} ${e1(b[1])}L${e1(bx - uy * z * 0.62)} ${e1(by + ux * z * 0.62)}L${e1(bx + uy * z * 0.62)} ${e1(by - ux * z * 0.62)}Z" fill="${c[1]}"/></g>`); }
            else if (e.t === 'dot') late.push(`<circle${id} cx="${X(e.p[0])}" cy="${Y(e.p[1])}" r="${e1(clamp(u * 0.17, 7, 12))}" fill="${c[1]}" stroke="#fff" stroke-width="2.5"/>`);
            else if (e.t === 'ra') { const q = e.p, z = clamp(u * 0.42, 15, 30) / u, un = v => { const L = dst(v, q) || 1; return [(v[0] - q[0]) / L * z, (v[1] - q[1]) / L * z]; }, a = un(e.a), b = un(e.b); late.push(`<path${id} d="M${X(q[0] + a[0])} ${Y(q[1] + a[1])}L${X(q[0] + a[0] + b[0])} ${Y(q[1] + a[1] + b[1])}L${X(q[0] + b[0])} ${Y(q[1] + b[1])}" fill="none" stroke="${c[1]}" stroke-width="4.5"/>`); }
            else if (e.t === 'tick') { const m = mid(e.a, e.b), L = dst(e.a, e.b) || 1, nx = -(e.b[1] - e.a[1]) / L, ny = (e.b[0] - e.a[0]) / L, z = clamp(u, 6, 11); late.push(`<path${id} d="M${e1(x0 + m[0] * u - nx * z)} ${e1(y0 + m[1] * u - ny * z)}L${e1(x0 + m[0] * u + nx * z)} ${e1(y0 + m[1] * u + ny * z)}" stroke="${c[1]}" stroke-width="5" stroke-linecap="round"/>`); }
            else if (e.t === 'tag') { const W0 = cw(e.s, fs, e.k), d = e.d || [0, 0], tx = x0 + e.p[0] * u + d[0] * (W0 / 2 + 11), ty = y0 + e.p[1] * u + d[1] * (fs * 0.68 + 11); late.push(chip(`${pr}${e.m || 'tag'}.`, clamp(tx, W0 / 2 + 2, w - W0 / 2 - 2), ty, e.s, fs, e.k)); }
          });
          g += late.join('');
          if (f.nm || f.cap) g += chip(`${pr}cap${f.cap ? '' : '0'}.`, cx, y + 2 * mg + Hm + fs * 0.68 + 5, (f.nm || '') + (f.cap ? `${f.nm ? ': ' : ''}${f.cap.t}` : ''), fs, f.cap ? f.cap.k : 't');
        });
        y += Hm + 2 * mg + lab + 8;
      });
      return { svg: g, W: w, H: h };
    }
    /* ---- the reader: the figures of the problem's picture */
    const lit = s => s && !/^(none|transparent)$/i.test(s);
    function figs(el) {
      const out = [], S = el && el.querySelectorAll ? [...el.querySelectorAll('svg')].filter(s => !s.closest('.answer, .a, .hint, .tk-win, button') && !s.parentElement.closest('svg') && s.getAttribute('viewBox') !== '0 0 24 24') : [];
      S.forEach(svg => {
        let I; try { I = readSvg(svg); } catch (e) { return; }
        const it = []; I.poly.forEach(p => { const v = p.curve ? p.v : tidyV(p.v.slice()); if (v.length > 2) it.push({ t: 'poly', v, f: p.f, st: p.st, curve: p.curve }); });
        I.rect.forEach(r => { if (r.w > 3 && r.h > 3) it.push({ t: 'poly', rc: r, v: [[r.x, r.y], [r.x + r.w, r.y], [r.x + r.w, r.y + r.h], [r.x, r.y + r.h]], f: r.f, st: r.st }); });
        I.line.forEach(l => it.push({ t: 'line', v: [l.a, l.b], st: l.st, sw: l.sw, da: l.da })); (I.open || []).forEach(l => it.push({ t: l.v.length === 2 ? 'line' : 'open', v: l.v, st: l.st, sw: l.sw, da: l.da })); (I.circ || []).forEach(c => it.push({ t: 'circ', c: c.c, r: c.r, f: c.f, v: [[c.c[0] - c.r, c.c[1] - c.r], [c.c[0] + c.r, c.c[1] + c.r]] }));
        if (!it.length) return; it.forEach(x => { x.b = boxOf(x.v); x.m = [(x.b[0] + x.b[2]) / 2, (x.b[1] + x.b[3]) / 2]; });
        let nm = I.text.filter(t => /^[A-Ha-h]$/.test(t.s)); if (nm.length < 2) nm = I.text.filter(t => /^[A-Z][a-z]{2,}$/.test(t.s)); if (new Set(nm.map(t => t.s)).size !== nm.length) nm = [];
        let C = []; if (nm.length > 1) { const by = nm.map(() => []); it.forEach(x => { let k = 0, bd = 1e9; nm.forEach((t, i) => { const d = Math.hypot(t.x - x.m[0], (t.y - x.m[1]) * 0.8); if (d < bd) { bd = d; k = i; } }); by[k].push(x); }); C = nm.map((t, i) => ({ nm: t.s, it: by[i] })).filter(c => c.it.length);
          const B = C.map(c => boxOf(c.it.flatMap(x => x.v))), ov = B.some((a, i) => B.some((b, j) => j > i && Math.min(a[2], b[2]) - Math.max(a[0], b[0]) > 4 && Math.min(a[3], b[3]) - Math.max(a[1], b[1]) > 4)); if (ov || C.length !== nm.length) C = []; }
        if (!C.length) { if (it.every(x => x.t === 'line' || x.t === 'open')) C = [{ it }]; else { const left = new Set(it); while (left.size) { const a = [[...left][0]], q = a.slice(); left.delete(a[0]); while (q.length) { const c = q.pop(); left.forEach(o => { if (Math.min(o.b[2], c.b[2]) - Math.max(o.b[0], c.b[0]) > -3 && Math.min(o.b[3], c.b[3]) - Math.max(o.b[1], c.b[1]) > -3) { left.delete(o); a.push(o); q.push(o); } }); } C.push({ it: a }); }
          const dots = C.filter(c => c.it.every(x => x.t === 'circ' && x.r < 7)); if (dots.length > 8) { const keep = C.filter(c => !dots.includes(c)); C = [{ it: dots.flatMap(c => c.it).concat(keep.flatMap(c => c.it)) }]; } } }
        C.forEach(c => { const f = fig(c.it, I.text); if (f) { f.nm = c.nm || null; out.push(f); } });
      });
      return out;
    }
    function fig(it, texts) {
      const f = { polys: [], circ: [], open: [], segs: [], dash: [], ticks: [], cells: [], dots: [], g: null, thin: [] }, eqs = a => { const u = [...new Set(a.map(x => Math.round(x * 2) / 2))].sort((x, y) => x - y); if (u.length < 3) return null; const s = u[1] - u[0]; return s > 7 && u.every((x, i) => near(x, u[0] + i * s, 1.2)) ? { o: u[0], s, n: u.length - 1 } : null; };
      const ln = it.filter(x => x.t === 'line' && !x.da && (x.sw || 1) < 2.6), V = ln.filter(l => near(l.v[0][0], l.v[1][0], 0.4)), H = ln.filter(l => near(l.v[0][1], l.v[1][1], 0.4)), gx = eqs(V.map(l => l.v[0][0])), gy = eqs(H.map(l => l.v[0][1])); let G = null; const used = new Set();
      if (gx && H.length > 1 && (gy && near(gx.s, gy.s, 1) || H.length === 2 || H.length === 3)) { const y = H.map(l => l.v[0][1]), a = Math.min(...y), b = Math.max(...y), R = Math.round((b - a) / gx.s); if (R > 0 && near((b - a) / gx.s, R, 0.05)) { G = { x: gx.o, y: a, s: gx.s, C: gx.n, R }; ln.forEach(l => used.add(l)); } }
      if (!G) { const sq = it.filter(x => x.rc && near(x.rc.w, x.rc.h, 0.8) && x.rc.w > 9), W = {}; sq.forEach(x => { const k = Math.round(x.rc.w); (W[k] = W[k] || []).push(x); }); const Q = Object.values(W).sort((a, b) => b.length - a.length)[0]; if (Q && Q.length >= 4) { const s = Q[0].rc.w, x0 = Math.min(...Q.map(x => x.rc.x)), y0 = Math.min(...Q.map(x => x.rc.y)); G = { x: x0, y: y0, s, C: Math.round((Math.max(...Q.map(x => x.rc.x)) - x0) / s) + 1, R: Math.round((Math.max(...Q.map(x => x.rc.y)) - y0) / s) + 1, sq: Q.filter(x => blank(x.f)).length > 2 }; if (Q.every(x => near((x.rc.x - x0) / s, Math.round((x.rc.x - x0) / s), 0.05) && near((x.rc.y - y0) / s, Math.round((x.rc.y - y0) / s), 0.05))) Q.forEach(x => { used.add(x); if (!blank(x.f)) f.cells.push([Math.round((x.rc.y - y0) / s), Math.round((x.rc.x - x0) / s)]); }); else G = null; } }
      if (!G) { const D = it.filter(x => x.t === 'circ' && x.r < 7), r0 = Math.min(...D.map(x => x.r)), d = D.filter(x => x.r < r0 + 0.6), a = eqs(d.map(x => x.c[0])), b = eqs(d.map(x => x.c[1])); if (d.length >= 12 && a && b && near(a.s, b.s, 1)) { G = { x: a.o, y: b.o, s: a.s, C: a.n, R: b.n, pegs: true }; d.forEach(x => used.add(x)); } }
      const all = boxOf(it.flatMap(x => x.v)), big = Math.max(all[2] - all[0], all[3] - all[1]) || 1, sc = G ? 1 / G.s : 6 / big, ox = G ? G.x : all[0], oy = G ? G.y : all[1], T = p => { const q = [(p[0] - ox) * sc, (p[1] - oy) * sc]; return G ? q.map(z => near(z * 2, Math.round(z * 2), 0.16) ? Math.round(z * 2) / 2 : z) : q; }, hasP = it.some(x => (x.t === 'poly' || x.t === 'circ' && x.r > 12) && !used.has(x));
      it.forEach(x => {
        if (used.has(x)) return; const v = x.v.map(T);
        if (x.t === 'poly') { if (G && x.rc && !blank(x.f) && near(x.rc.w, G.s, 0.8) && near(x.rc.h, G.s, 0.8)) f.cells.push([Math.round(v[0][1]), Math.round(v[0][0])]); else if (!blank(x.f) || lit(x.st)) f.polys.push({ v, f: x.f, curve: x.curve, A: areaOf(v), st: x.st }); }
        else if (x.t === 'circ') { if (x.r > 12) f.circ.push({ p: T(x.c), r: x.r * sc, f: x.f }); else f.dots.push(T(x.c)); }
        else if (x.da) f.dash.push({ a: v[0], b: v[1], red: isRed(x.st) });
        else if (x.t === 'open') { if (v.length > 2 || dst(...v) > 0.2) f.open.push({ v, st: x.st, red: isRed(x.st), sw: x.sw }); }
        else { const L = dst(v[0], v[1]); if (hasP && L < 6 * 0.16 && !G) f.ticks.push(v); else if (L > 0.3) f.segs.push({ a: v[0], b: v[1], red: isRed(x.st), sw: x.sw || 1 }); }
      });
      if (!G && f.polys.length) f.segs = f.segs.filter(g => { const m = mid(g.a, g.b); if (dst(g.a, g.b) < 1.5 && f.polys.some(p => p.v.some((q, i) => dst(mid(q, p.v[(i + 1) % p.v.length]), m) < 0.12))) { f.ticks.push([g.a, g.b]); return false; } return true; });
      // the same outline twice (white under the lines): once
      const P = []; f.polys.sort((a, b) => b.A - a.A).forEach(p => { if (P.some(q => near(q.A / p.A, 1, 0.02) && dst(q.v[0], p.v[0]) < 0.2 && q.v.length === p.v.length)) { if (!blank(p.f)) P.find(q => near(q.A / p.A, 1, 0.02) && dst(q.v[0], p.v[0]) < 0.2).f = p.f; return; } P.push(p); }); f.polys = P;
      // small empty boxes under a figure are for the answer, not a part of the figure
      if (!G && P.length > 1) { const B = boxOf(P[0].v); f.polys = P.filter((p, i) => { if (!i || p.v.length !== 4 || p.A > P[0].A * 0.6) return true; const b = boxOf(p.v); return !(b[1] > B[3] - 0.05 || b[3] < B[1] + 0.05); }); }
      if (G) f.g = { C: G.C, R: G.R, pegs: !!G.pegs, blank: !f.cells.length && !f.polys.length && !f.segs.length && !f.open.length && !f.dash.length }; const pts = f.polys.flatMap(p => p.v).concat(f.circ.flatMap(c => [[c.p[0] - c.r, c.p[1] - c.r], [c.p[0] + c.r, c.p[1] + c.r]]), f.open.flatMap(o => o.v), f.segs.flatMap(s => [s.a, s.b]), f.dash.flatMap(s => [s.a, s.b])); void texts;
      if (!pts.length && !f.g && !f.cells.length) return null; f.b = f.g ? [0, 0, f.g.C, f.g.R] : boxOf(pts); f.shape = f.polys.length ? f.polys[0] : f.circ.length ? { circ: f.circ[0], curve: true } : null; f.mir = (f.dash.find(d => d.red) || null); return f;
    }
    let memo = null; const now = () => { const p = TK.probEl(); if (!p) return []; if (!memo || memo.el !== p || memo.n !== p.querySelectorAll('svg').length) { let S = []; try { let e = p; if (![...p.querySelectorAll('svg')].some(s => !s.closest('.answer, .a, button') && s.getAttribute('viewBox') !== '0 0 24 24')) { let q = ''; try { q = String((window.AwsajPlayer.currentProblem() || {}).key || ''); } catch (x) { q = ''; } if (/^(pre|youdo|warm|exit)-\d+$/.test(q) && POLY_WORDS.test(p.textContent)) e = POLY.sheetEl(q) || p; } S = figs(e); } catch (x) { S = []; } memo = { el: p, n: p.querySelectorAll('svg').length, S }; } return memo.S; };
    const POLY_WORDS = /symmetr|mirror|reflect|shape|parallel|perpendicular|\blines?\b|polygon|triangle|quadrilateral|rectangle|square|parts?\b|halves|fourth|third|split|angle|regular|vert/i;
    /* ---- shape facts */
    const sidesL = v => v.map((p, i) => dst(p, v[(i + 1) % v.length])), angs = v => v.map((p, i) => { const a = v[(i + v.length - 1) % v.length], b = v[(i + 1) % v.length], x = Math.atan2(a[1] - p[1], a[0] - p[0]) - Math.atan2(b[1] - p[1], b[0] - p[0]); let d = Math.abs(x * 180 / Math.PI) % 360; d = ((x * 180 / Math.PI) % 360 + 360) % 360; return d; }).map(d => d), same = (a, t) => Math.max(...a) - Math.min(...a) <= t * Math.max(...a);
    const inAng = v => { const a = angs(v), s = a.reduce((x, y) => x + y, 0), w = (v.length - 2) * 180; return near(s, w, 3) ? a : a.map(x => 360 - x); };
    const PN = { 3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon' };
    const facts = v => { const L = sidesL(v), A = inAng(v), n = v.length, eS = same(L, 0.06), eA = same(A, 0.05), ra = A.filter(a => near(a, 90, 2.5)).length, pr = (i, j) => { const u = [v[(i + 1) % n][0] - v[i][0], v[(i + 1) % n][1] - v[i][1]], w = [v[(j + 1) % n][0] - v[j][0], v[(j + 1) % n][1] - v[j][1]]; return Math.abs(u[0] * w[1] - u[1] * w[0]) / (Math.hypot(...u) * Math.hypot(...w)) < 0.05; }; let best = PN[n], par = 0; if (n === 4) { par = pr(0, 2) + pr(1, 3); best = ra === 4 ? eS ? 'square' : 'rectangle' : eS ? 'rhombus' : par === 2 ? 'parallelogram' : par === 1 ? 'trapezoid' : 'quadrilateral'; } let tri = null; if (n === 3) { const s = L.slice().sort((a, b) => a - b), q = near(s[0] / s[1], 1, 0.035) || near(s[1] / s[2], 1, 0.035); tri = { side: eS ? 'equilateral' : q ? 'isosceles' : 'scalene', right: ra === 1 }; } return { n, L, A, eS, eA, ra, best, par, tri, reg: eS && eA }; };
    const isA = (F, w) => w === F.best || w === PN[F.n] || w === 'quadrilateral' && F.n === 4 || w === 'rectangle' && F.best === 'square' || w === 'rhombus' && F.best === 'square' || w === 'parallelogram' && F.par === 2 || w === 'triangle' && F.n === 3;
    /* ---- lines of symmetry */
    const seg = (p, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], u = clamp(((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy || 1), 0, 1); return Math.hypot(p[0] - a[0] - u * dx, p[1] - a[1] - u * dy); };
    const fits = (s, L) => { const v = s.v, b = boxOf(v), z = Math.hypot(b[2] - b[0], b[3] - b[1]); return v.every(p => { const q = refl(p, L); return s.curve ? v.some((a, i) => seg(q, a, v[(i + 1) % v.length]) < z * 0.025) : v.some(a => dst(a, q) < z * 0.03); }); };
    const thru = (s, c, a) => { const d = [Math.cos(a), Math.sin(a)], pr = s.v.map(p => (p[0] - c[0]) * d[0] + (p[1] - c[1]) * d[1]), lo = Math.min(...pr), hi = Math.max(...pr), z = (hi - lo) * 0.1; return [[c[0] + d[0] * (lo - z), c[1] + d[1] * (lo - z)], [c[0] + d[0] * (hi + z), c[1] + d[1] * (hi + z)]]; };
    function axes(s) {
      if (s.circ) return null; const v = s.v, RG = !s.curve && facts(v).reg, c = [v.reduce((a, p) => a + p[0], 0) / v.length, v.reduce((a, p) => a + p[1], 0) / v.length], A = [];
      const add = (a, k) => { a = ((a % Math.PI) + Math.PI) % Math.PI; if (!A.some(x => Math.min(Math.abs(x.a - a), Math.PI - Math.abs(x.a - a)) < 0.04)) A.push({ a, k }); }; if (s.curve) rn(36).forEach(i => add(i * Math.PI / 36)); else v.forEach((p, i) => { [[p, 'c'], [mid(p, v[(i + 1) % v.length]), 'm']].forEach(([q, k]) => { if (dst(q, c) > 0.05) add(Math.atan2(q[1] - c[1], q[0] - c[0]), k); }); });
      return A.map(x => ({ L: thru(s, c, x.a), n: near(x.a, Math.PI / 2, 0.04) ? 'vertical' : x.a < 0.04 || Math.PI - x.a < 0.04 ? 'horizontal' : 'diagonal' })).filter(x => s.curve || !RG ? fits(s, x.L) : true).sort((x, y) => ['vertical', 'horizontal', 'diagonal'].indexOf(x.n) - ['vertical', 'horizontal', 'diagonal'].indexOf(y.n));
    }
    // the part on one side of a line, and where it lands when it folds
    const cutP = (v, [a, b], sg) => { const dx = b[0] - a[0], dy = b[1] - a[1], sd = q => sg * (dx * (q[1] - a[1]) - dy * (q[0] - a[0])), O = []; v.forEach((q, i) => { const r = v[(i + 1) % v.length], s = sd(q), u = sd(r); if (s >= -1e-9) O.push(q); if (s * u < -1e-9) { const t = s / (s - u); O.push([q[0] + t * (r[0] - q[0]), q[1] + t * (r[1] - q[1])]); } }); return O; };
    /* ---- the parts of a shape cut by lines */
    function parts(f) {
      if (!f.polys.length) return null; const O = f.polys[0], S = f.polys.slice(1); let R = null; const cut = f.segs.filter(s => !s.red && dst(s.a, s.b) > 0.4);
      if (cut.length) { R = [O.v]; cut.forEach(s => { const L = [s.a, s.b]; R = R.flatMap(p => { const a = cutP(p, L, 1), b = cutP(p, L, -1); return a.length > 2 && b.length > 2 && areaOf(a) > 0.02 * O.A && areaOf(b) > 0.02 * O.A ? [a, b] : [p]; }); }); }
      else if (S.length > 1 && near(S.reduce((a, p) => a + p.A, 0) / O.A, 1, 0.03) && S.every(p => { const a = boxOf(p.v), b = boxOf(O.v); return a[0] > b[0] - 0.1 && a[1] > b[1] - 0.1 && a[2] < b[2] + 0.1 && a[3] < b[3] + 0.1; })) R = S.map(p => p.v); else if (S.length) R = f.polys.map(p => p.v); else return null;
      const cY = p => { const b = boxOf(p); return [(b[1] + b[3]) / 2, (b[0] + b[2]) / 2]; }; R = R.slice().sort((a, b) => { const x = cY(a), y = cY(b); return Math.abs(x[0] - y[0]) > 0.5 ? x[0] - y[0] : x[1] - y[1]; });
      const A = R.map(areaOf), T = A.reduce((a, b) => a + b, 0), sh = f.polys.filter(p => !blank(p.f) && p.A < T * 0.95), dif = new Set(f.polys.map(p => p.f)).size > 1; return { R, A, T, eq: same(A, 0.04), sh: dif ? sh.reduce((a, p) => a + p.A, 0) / T : 0 };
    }
    /* ---- a figure for the scene */
    const base = (f, o) => { o = o || {}; const e = []; const sh1 = f.polys.length > 1; f.polys.forEach((p, i) => e.push({ m: 'p' + i, t: 'poly', v: p.v, k: sh1 && i && !blank(p.f) && p.f !== f.polys[0].f && p.A < f.polys[0].A * 0.95 ? 'o' : o.k || 's' })); f.circ.forEach((c, i) => e.push({ m: 'c' + i, t: 'circ', p: c.p, r: c.r, k: o.k || 's' })); f.cells.forEach(([r, c], i) => e.push({ m: 'ce' + i, t: 'cell', r, c, k: 'o' })); f.open.forEach((x, i) => { if (!o.noOpen && (x.sw || 9) >= 3 && !(f.segs.length && x.v.length === 3 && (x.sw || 9) < 4)) e.push({ m: 'op' + i, t: 'poly', open: 1, v: x.v, k: 's' }); }); f.segs.forEach((s, i) => e.push({ m: 'sg' + i, t: 'line', a: s.a, b: s.b, k: s.red ? 'r' : o.sk ? o.sk[i % 2] : 's' })); f.dash.forEach((s, i) => { if (s.red && !o.noMir) e.push({ m: 'mi' + i, t: 'line', a: s.a, b: s.b, k: 'r', dash: 1, top: 1 }); }); return e; };
    const FG = (f, els, o) => { o = o || {}; const B = f.b, X = els.flatMap(e => e.v || (e.a ? [e.a, e.b] : e.t === 'cell' ? [[e.c, e.r], [e.c + 1, e.r + 1]] : e.t === 'circ' ? [[e.p[0] - e.r, e.p[1] - e.r], [e.p[0] + e.r, e.p[1] + e.r]] : [])), b = boxOf([[B[0], B[1]], [B[2], B[3]]].concat(X)), z = f.g && (f.g.pegs || o.pegs) ? 0.55 : 0; return { W: b[2] - b[0] + 2 * z, H: b[3] - b[1] + 2 * z, ox: b[0] - z, oy: b[1] - z, g: f.g ? { C: f.g.C, R: f.g.R, pegs: !!(f.g.pegs || o.pegs) } : null, els, nm: o.nm !== undefined ? o.nm : f.nm, cap: o.cap || null }; };
    /* ================================================================ the plans */
    function plan(P, opt) {
      const ARR = window.AwsajArr; if (!ARR || !ARR.kit || !P) return null; ARR.looks = ARR.looks || {}; ARR.looks.fig = scene; opt = opt || {};
      const W = ARR.words(P), t = W.t.replace(/\s+/g, ' ').replace(/^(?:★\s*)+/, ''), at = String(W.at || P.work || '').replace(/\s+/g, ' ').trim(), a0 = at.replace(/\([^)]*\)/g, ' '), F = now(), E = TK.EQ, pegs = !!opt.pegs, Dd = (...a) => ({ look: 'fig', F: a }), fd = (f, x, o) => FG(f, x, Object.assign({ pegs }, o));
      const yn = (at.match(/^\W*(yes|no|true|false|agree|disagree)\b/i) || [])[1], tf = /true or false|true false|\btrue\b.*\bfalse\b/i.test(t), sayV = ok => tf ? (ok ? 'True' : 'False') : /agree/i.test(t) && /disagree/i.test(t) ? (ok ? 'Agree' : 'Disagree') : ok ? 'Yes' : 'No', vOk = ok => !yn || /^(yes|true|agree)$/i.test(yn) === ok;
      const mk = (kind, eq, L) => L.length < 2 || L.some(x => /NaN|undefined/.test(x.say)) ? null : { kind, eq: d => typeof eq === 'function' ? eq(d) : `<b>${eq[0]}</b> ${E.a(eq[1], d)}`, steps: ARR.steps(keep(L)) }, A = x => spn('a', x), O = x => spn('o', x), G = x => spn('g', x), Bb = x => `<b>${x}</b>`, end = (a, b) => E.end(a, b);
      const nmOf = (f, i) => f.nm || 'ABCDEFGH'[i], V = ARR.vals(P);
      /* pick the figures that fit a rule; every figure is checked first */
      function pick(S, ok, cap, o) {
        const nms = S.map(nmOf), hit = nms.filter((_, i) => ok[i]); if (!hit.length || S.length < 2 || S.length > 8) return null; const low = nms.every(x => /^[a-h]$/.test(x)), one = nms.every(x => x.length === 1), L = one ? (a0.split(/[.:]/)[0].match(low ? /\b[a-h]\b/g : /\b[A-H]\b/g) || []) : [];
        if (L.length && !(L.length === hit.length && L.every(x => hit.includes(x)))) return null; if (!S.every(f => f.nm) && at && !L.length) return null; const Z = (n, fin) => Dd(...S.map((f, i) => fd(f, base(f, { k: fin && ok[i] ? 'a' : 's' }).concat(i < n && o.mark ? o.mark(f, i) : []), { nm: nms[i], cap: i < n ? { t: cap[i], k: fin && ok[i] ? 'a' : 'n' } : null })));
        const n = S.length, c = n <= 3 ? rn(n) : [Math.ceil(n / 2) - 1, n - 1], st = [{ say: o.rule, D: Z(0), mv: [['pop', 'f']] }]; c.forEach((e, j) => { const s = j ? c[j - 1] + 1 : 0; st.push({ say: rn(e - s + 1).map(k => `${Bb(nms[s + k])}: ${cap[s + k]}`).join('. ') + '.', D: Z(e + 1), mv: [['pop', rn(e - s + 1).map(k => `f${s + k}-cap`).join(',')]] }); });
        st.push({ say: `${o.fin || 'Circle'} ${A(joinW(hit))}.` + end(o.why, o.echo), D: Z(n, 1), mv: [['light', 'zz']] }); return mk('pick', [o.ask, joinW(hit)], st);
      }
      const one = F.length === 1 ? F[0] : null, T0 = t.toLowerCase();
      /* 1 a mirror line: the other half */
      const mir = one && one.mir, onG = one && one.g;
      const across = (p, L) => { const d = L[1][0] === L[0][0] ? Math.abs(p[0] - L[0][0]) : L[0][1] === L[1][1] ? Math.abs(p[1] - L[0][1]) : null; return d; };
      if (mir && onG && /complete|shade squares|reflect|symmetrical|distance|how many squares/i.test(t)) {
        const L = [mir.a.map(x => Math.round(x)), mir.b.map(x => Math.round(x))], vert = near(mir.a[0], mir.b[0], 0.1), hor = near(mir.a[1], mir.b[1], 0.1), diag = !vert && !hor; if (vert) { L[0] = [Math.round(mir.a[0] * 2) / 2, 0]; L[1] = [L[0][0], onG.R]; } if (hor) { L[0] = [0, Math.round(mir.a[1] * 2) / 2]; L[1] = [onG.C, L[0][1]]; } if (diag && !near(Math.abs(mir.b[0] - mir.a[0]), Math.abs(mir.b[1] - mir.a[1]), 0.3)) return null; if (diag) { const s = Math.sign((mir.b[0] - mir.a[0]) * (mir.b[1] - mir.a[1])); L[0] = s > 0 ? [0, 0] : [0, onG.R]; L[1] = s > 0 ? [onG.R, onG.R] : [onG.R, 0]; }
        const cc = c => { const q = refl([c[1] + 0.5, c[0] + 0.5], L); return [Math.round(q[1] - 0.5), Math.round(q[0] - 0.5)]; }, inG = c => c[0] >= 0 && c[1] >= 0 && c[0] < onG.R && c[1] < onG.C, side = p => Math.sign((L[1][0] - L[0][0]) * (p[1] - L[0][1]) - (L[1][1] - L[0][1]) * (p[0] - L[0][0]));
        // how many squares from the dot to the line
        if (/how many squares from/i.test(t) && one.dots.length === 1 && !diag) {
          const p = one.dots[0], d = across(p, L); if (!(d > 0 && d < 10 && Number.isInteger(d)) || V.length && !V.includes(d)) return null; const dir = vert ? [Math.sign(L[0][0] - p[0]), 0] : [0, Math.sign(L[0][1] - p[1])], hop = k => rn(k).flatMap(i => [{ m: 'h' + i, t: 'arrow', a: [p[0] + dir[0] * i, p[1] + dir[1] * i], b: [p[0] + dir[0] * (i + 1), p[1] + dir[1] * (i + 1)], k: i % 2 ? 'g' : 'o' }, { m: 'n' + i, t: 'tag', p: [p[0] + dir[0] * (i + 0.5), p[1] + dir[1] * (i + 0.5)], s: String(i + 1), k: i % 2 ? 'g' : 'o', d: vert ? [0, -1] : [1, 0] }]), B = [{ m: 'dot', t: 'dot', p, k: 's' }], Z = (k, c) => Dd(fd(one, base(one, { noOpen: 1 }).concat(B, hop(k)), { cap: c, nm: null }));
          return mk('distance', ['squares to the line =', String(d)], [{ say: 'Start at the dot. Go straight to the red line.', D: Z(0), mv: [['pop', 'dot']] }, { say: `Count each square: ${rn(d).map(i => (i % 2 ? G : O)(i + 1)).join(', ')}.`, D: Z(d), mv: [['pop', 'h'], ['pop', 'n']] }, { say: `The dot is ${A(plu(d, 'square'))} from the line.` + end('Count the squares, not the lines.', `${plu(d, 'square')} from the line.`), D: Z(d, { t: plu(d, 'square'), k: 'a' }), mv: [['in', 'cap']] }]);
        }
        if (one.cells.length) {
          const cs = one.cells, key2 = c => c.join(), S = new Set(cs.map(key2)), sd = c => side([c[1] + 0.5, c[0] + 0.5]), s0 = sd(cs[0]), lack = cs.filter(c => !S.has(key2(cc(c)))), dist = c => { const m = vert ? Math.abs(c[1] + 0.5 - L[0][0]) + 0.5 : hor ? Math.abs(c[0] + 0.5 - L[0][1]) + 0.5 : Math.abs(cc(c)[0] - c[0]); return Math.round(m); }, both = cs.some(c => sd(c) !== s0);
          if (/says|did .* reflect|right\?/i.test(t) && both) {
            const ok = !lack.length; if (!vOk(ok)) return null; const c = lack[0] || cs[0], q = cc(c), Z = (x, cp) => Dd(fd(one, base(one).concat(x), { cap: cp, nm: null }));
            const mine = cs.filter(x => sd(x) === s0), c1 = ok ? mine[0] : mine.find(x => !S.has(key2(cc(x)))) || c, q1 = cc(c1); void q; if (!inG(q1)) return null; return mk('reflected', ['Reflected?', sayV(ok)], [{ say: 'The red line is the mirror. Both sides need to match.', D: Z([]), mv: [['draw', 'mi']] }, { say: `This square is ${O(dist(c1))} from the line. Its partner needs to be ${G(dist(c1))} from the line too.`, D: Z([{ m: 'u', t: 'cell', r: c1[0], c: c1[1], k: 'y', s: String(dist(c1)) }, { m: 'v', t: 'poly', v: [[q1[1], q1[0]], [q1[1] + 1, q1[0]], [q1[1] + 1, q1[0] + 1], [q1[1], q1[0] + 1]], k: 'g', line: 1, dash: 1 }]), mv: [['pop', 'u'], ['pop', 'v']] }, { say: `${ok ? 'Every square has a partner.' : 'There is no square there. The pattern slid. It did not flip.'} ${A(sayV(ok))}.` + end('A reflection is the same distance on both sides.', 'Same distance. Other side of the line.'), D: Z([{ m: 'u', t: 'cell', r: c1[0], c: c1[1], k: 'y', s: String(dist(c1)) }, { m: 'v', t: 'poly', v: [[q1[1], q1[0]], [q1[1] + 1, q1[0]], [q1[1] + 1, q1[0] + 1], [q1[1], q1[0] + 1]], k: 'g', line: 1, dash: 1 }], { t: ok ? 'It is reflected' : 'Not reflected', k: 'a' }), mv: [['in', 'cap']] }]);
          }
          if (!/says|circle all/i.test(t) && lack.length && lack.map(cc).every(inG)) {
            const N = lack.map(cc), srt = lack.map((c, i) => i).sort((a, b) => dist(lack[a]) - dist(lack[b])), f1 = srt[0], n = N.length, Z = (k, fin) => Dd(fd(one, base(one).concat(srt.slice(0, k).flatMap((i, z) => [{ m: 'x' + z, t: 'cell', r: N[i][0], c: N[i][1], k: fin ? 'a' : 'g', s: z || fin ? '' : String(dist(lack[i])) }]), k && !fin ? [{ m: 'u', t: 'cell', r: lack[f1][0], c: lack[f1][1], k: 'o', s: String(dist(lack[f1])) }] : []), { nm: null, cap: fin ? { t: `${n} more ${n === 1 ? 'square' : 'squares'}`, k: 'a' } : null }));
            const d1 = dist(lack[f1]); return mk('shade', ['Shade', `${n} more`], [{ say: 'The red line is the mirror. Both sides need to match.', D: Z(0), mv: [['draw', 'mi']] }, { say: diag ? `Count across to the line, then go the same number down.<br>The first square goes here.` : `This square is number ${O(d1)} from the line.<br>Shade number ${G(d1)} on the other side.`, D: Z(1), mv: [['pop', 'u'], ['pop', 'x']] }, { say: 'Do the same for every square. Stay in the same ' + (vert ? 'row.' : hor ? 'column.' : 'path across the line.'), D: Z(n), mv: [['pop', 'x']] }, { say: `Shade ${A(`${n} more ${n === 1 ? 'square' : 'squares'}`)}. Now both sides match.` + end('Each square has a partner the same distance from the line.', 'Same distance. Other side of the line.'), D: Z(n, 1), mv: [['in', 'cap']] }]);
          }
          return null;
        }
        // a shape's half: a closed half or an open line that ends on the mirror
        const op = one.open.filter(o => o.v.length > 2).sort((a, b) => b.v.length - a.v.length)[0], H0 = one.polys[0] ? one.polys[0].v : op ? op.v : null; if (!H0 || diag) return null;
        if (/completed the shape|says|right\?/i.test(t)) {
          if (one.polys.length !== 2) return null; const w = one.polys[1].v.map(p => refl(p, L)), ok = one.polys[0].v.every(p => w.some(q => dst(p, q) < 0.2)); if (!vOk(ok)) return null; const M2 = one.polys[0].v.map(p => refl(p, L)), Z = (x, cp) => Dd(fd(one, [{ m: 'p0', t: 'poly', v: one.polys[0].v, k: 'o' }, { m: 'p1', t: 'poly', v: one.polys[1].v, k: 's' }].concat(x, [{ m: 'mi', t: 'line', a: L[0], b: L[1], k: 'r', dash: 1, top: 1 }]), { cap: cp, nm: null }));
          return mk('reflected', ['Is it right?', sayV(ok)], [{ say: 'The red line is the mirror. Both halves need to match.', D: Z([]), mv: [['draw', 'mi']] }, { say: 'Fold the orange half over the line. It lands in the green shape.', D: Z([{ m: 'mm', t: 'poly', v: M2, k: 'g', line: 1, dash: 1 }]), mv: [['draw', 'mm']] }, { say: `${ok ? 'The halves match.' : 'The second half does not match. It is a copy, not a flip.'} ${A(sayV(ok))}.` + end('A mirror flips the shape.', 'Fold it. Both halves match.'), D: Z([{ m: 'mm', t: 'poly', v: M2, k: 'g', line: 1, dash: 1 }], { t: ok ? 'The halves match' : 'Not a match', k: 'a' }), mv: [['in', 'cap']] }]);
        }
        if (/complete/i.test(t)) {
          const onL = p => near(across(p, L), 0, 0.05), v = H0.slice(), M2 = v.map(p => refl(p, L)); if (!M2.every(p => p[0] >= -0.01 && p[1] >= -0.01 && p[0] <= onG.C + 0.01 && p[1] <= onG.R + 0.01)) return null; let whole; if (one.polys[0]) { const i = v.findIndex((p, j) => onL(p) && onL(v[(j + 1) % v.length])); if (i < 0) return null; const r = v.slice(i + 1).concat(v.slice(0, i + 1)); whole = r.concat(r.slice().reverse().map(p => refl(p, L))); } else { if (!onL(v[0]) || !onL(v[v.length - 1])) return null; whole = v.concat(v.slice(1, -1).reverse().map(p => refl(p, L))); }
          whole = tidyV(whole.map(p => p.map(x => Math.round(x * 2) / 2))); const FA = facts(whole), aw = (at + ' ' + (t.match(/\[([a-z ]+)\]/i) || [])[1]).match(/triangle|square|rectangle|rhombus|trapezoid|parallelogram|pentagon|hexagon|octagon|quadrilateral|kite/i), ask = /name|the (rectangle|triangle|square|arrow)/i.test(t), nm0 = aw && /name/i.test(t) ? aw[0].toLowerCase() : (t.match(/complete the (rectangle|triangle|square|arrow)/i) || [])[1], nm = (nm0 || (/name/i.test(t) ? FA.best : null) || 'shape').toLowerCase(); if (nm !== 'arrow' && nm !== 'shape' && nm !== 'kite' && !isA(FA, nm)) return null; void ask;
          const C0 = v.filter(p => !onL(p)), Cs = C0.filter((p, i) => C0.findIndex(q => dst(p, q) < 0.1) === i), first = Cs[0], d1 = across(first, L), sd1 = side(first), Q = p => refl(p, L), arr = p => { const f = vert ? [L[0][0], p[1]] : [p[0], L[0][1]]; return [{ m: 'ua', t: 'arrow', a: p, b: f, k: 'o' }, { m: 'va', t: 'arrow', a: f, b: Q(p), k: 'g' }, { m: 'ut', t: 'tag', p: mid(p, f), s: fm(d1), k: 'o', d: vert ? [0, -1] : [1, 0] }, { m: 'vt', t: 'tag', p: mid(f, Q(p)), s: fm(d1), k: 'g', d: vert ? [0, -1] : [1, 0] }]; }; void sd1;
          const half = { m: 'half', t: 'poly', v, k: 'o', open: one.polys[0] ? 0 : 1 }, mi = { m: 'mi', t: 'line', a: L[0], b: L[1], k: 'r', dash: 1, top: 1 }, Z = (x, cp) => Dd(fd(one, [half].concat(x, [mi]), { cap: cp, nm: null })), dots = k => Cs.slice(0, k).flatMap((p, i) => [{ m: 'd' + i, t: 'dot', p, k: 'o' }, { m: 'e' + i, t: 'dot', p: Q(p), k: 'g' }]);
          return mk('complete', [nm === 'shape' ? 'The other half:' : 'Shape:', nm === 'shape' ? 'it matches' : nm], [{ say: 'The red line is the mirror. This is half of the shape.', D: Z([]), mv: [['draw', 'mi']] }, { say: `This corner is ${O(plu(+fm(d1), 'square'))} from the line.<br>Go ${G(plu(+fm(d1), 'square'))} on the other side.`, D: Z(arr(first).concat(dots(1))), mv: [['pop', 'd'], ['draw', 'ua'], ['in', 'ut'], ['pop', 'va'], ['in', 'vt'], ['pop', 'e']] }].concat(Cs.length > 1 ? [{ say: 'Do the same for every corner.', D: Z(dots(9)), mv: [['pop', 'd'], ['pop', 'e']] }] : [], [{ say: `Join the corners.${nm === 'shape' ? ` Both ${A('halves match')}.` : ` It is ${A(an(nm))}.`}${/sides and .*vertices/i.test(t) && FA.n && (!at || new RegExp(`${FA.n} sides`).test(at)) ? `<br>Count: ${A(FA.n)} sides and ${A(FA.n)} vertices.` : ''}` + end('Each corner is the same distance from the line.', 'Same distance. Other side of the line.'), D: Dd(fd(one, [{ m: 'wh', t: 'poly', v: whole, k: 'a' }].concat(dots(9), [mi]), { nm: null, cap: nm === 'shape' ? { t: 'Both halves match', k: 'a' } : { t: nm, k: 'a' } })), mv: [['draw', 'wh'], ['in', 'cap']] }]));
        }
      }
      if (/reflected correctly|symmetrical patterns/i.test(t) && F.length > 1 && F.every(f => f.mir && f.g && f.cells.length)) {
        const ok = F.map(f => { const L = [f.mir.a, f.mir.b], S = f.cells; return S.every(c => { const q = refl([c[1] + 0.5, c[0] + 0.5], L); return S.some(d => dst([d[1] + 0.5, d[0] + 0.5], q) < 0.3); }); }); return pick(F, ok, ok.map(o => o ? 'match' : 'no match'), { rule: 'Fold on the red line. Each square needs a partner the same distance away.', why: 'A slide does not match across the line.', echo: 'Same distance. Other side of the line.', ask: 'Reflected:' });
      }
      /* 2 lines of symmetry */
      if (/symmetr|fold on the line/i.test(t) && !/\bdraw a shape|shade|translat/i.test(t)) {
        const sh = F.filter(f => f.shape && !f.g).map(f => ({ f, s: f.shape.circ ? { circ: f.shape.circ, v: rn(48).map(i => [f.shape.circ.p[0] + f.shape.circ.r * Math.cos(i * Math.PI / 24), f.shape.circ.p[1] + f.shape.circ.r * Math.sin(i * Math.PI / 24)]) } : f.shape, ax: f.shape.circ ? null : axes(f.shape) }));
        if (!sh.length) { const m = t.match(/how many lines of symmetry does (?:an?|this) (square|rectangle|(?:regular |equilateral )?(?:triangle|pentagon|hexagon|octagon))/i); if (m) { const w = m[1].toLowerCase(), k = { triangle: 3, pentagon: 5, hexagon: 6, octagon: 8 }[w.split(' ').pop()], v = w === 'square' ? [[0, 0], [4, 0], [4, 4], [0, 4]] : w === 'rectangle' ? [[0, 0], [6, 0], [6, 4], [0, 4]] : regP(k, 2.6), f = { polys: [{ v }], circ: [], cells: [], open: [], segs: [], dash: [], b: boxOf(v), g: null }; sh.push({ f, s: { v }, ax: axes({ v }) }); } }
        const L0 = sh.length === 1 ? sh[0] : null, f = L0 && L0.f, sL = L0 && f.dash.find(d => d.red) || L0 && f.segs.find(s => s.red), axl = (x, i, k) => ({ m: 'ax' + i, t: 'line', a: x.L[0], b: x.L[1], k: k || 'a', dash: 1, top: 1 });
        if (L0 && sL && /is the dashed|is it a line|halves match|same|so it is a line|line of symmetry\?|right\?|wrong/i.test(t)) {
          const Ln = [sL.a, sL.b], ok = fits(Object.assign({}, L0.s, { curve: L0.s.curve || !!L0.s.circ }), Ln); if (!vOk(ok) || /is wrong/i.test(t) && ok) return null; const h1 = cutP(L0.s.v, Ln, 1), h2 = cutP(L0.s.v, Ln, -1), big = areaOf(h1) >= areaOf(h2) ? h1 : h2, sm = big === h1 ? h2 : h1; if (sm.length < 3) return null; const fo = sm.map(p => refl(p, Ln)), ml = { m: 'mi', t: 'line', a: Ln[0], b: Ln[1], k: 'r', dash: 1, top: 1 }, H = [{ m: 'hb', t: 'poly', v: big, k: 's' }, { m: 'hs', t: 'poly', v: sm, k: 'o' }], v0 = /wrong/i.test(t) ? null : sayV(ok);
          return mk('symmetry', ['Line of symmetry?', ok ? 'yes' : 'no'], [{ say: 'Fold on the red line. The 2 sides need to match.', D: Dd(fd(f, H.concat([ml]), { nm: null })), mv: [['draw', 'mi'], ['in', 'hs']] }, { say: `Fold the ${O('orange')} part over. ${ok ? 'It lands on the other part.' : 'It does not land on the other part.'}`, D: Dd(fd(f, [H[0], { m: 'hs', t: 'poly', v: sm, k: 'q', line: 1, dash: 1 }, { m: 'fo', t: 'poly', v: fo, k: 'o', op: 0.75 }, ml], { nm: null })), mv: [['pop', 'fo']] }, { say: `The 2 sides ${ok ? 'match' : 'do not match'}. ${v0 ? A(v0) : A('It is not a line of symmetry')}.` + end(ok ? 'One side folds onto the other side.' : 'Equal parts are not enough. They need to match when we fold.', ok ? 'Fold it. Both sides match.' : 'Fold it. The sides do not match.'), D: Dd(fd(f, [H[0], { m: 'hs', t: 'poly', v: sm, k: 'q', line: 1, dash: 1 }, { m: 'fo', t: 'poly', v: fo, k: 'o', op: 0.75 }, ml], { nm: null, cap: { t: ok ? 'The sides match' : 'The sides do not match', k: 'a' } })), mv: [['in', 'cap']] }]);
        }
        if (L0 && !sL && L0.ax && /how many|write how|draw (?:all )?the lines?|draw a line|find (?:all )?the lines?/i.test(t) && !/says/i.test(t)) {
          const X = L0.ax, k = X.length, how = /how many/i.test(t); if (!k || k > 8 || how && V.length && !V.includes(k)) return null; const b = base(f), Z = (n, cp) => Dd(fd(f, b.concat(X.slice(0, n).map((x, i) => axl(x, i, i % 2 ? 'g' : 'o'))), { nm: null, cap: cp })), wl = x => `${x.n}`;
          const st = [{ say: 'A line of symmetry: fold on it and both sides match.', D: Z(0), mv: [['pop', 'p']] }]; if (k <= 3) X.forEach((x, i) => st.push({ say: `${k > 1 ? `Line ${i + 1}` : 'Try this line'}: ${(i % 2 ? G : O)(wl(x))}. Fold. Both sides match.`, D: Z(i + 1), mv: [['draw', `ax${i}.`]] })); else { const n1 = X.filter(x => x.n !== 'diagonal').length || Math.floor(k / 2); st.push({ say: `Try straight up and straight across. ${plu(n1, 'line')} ${n1 === 1 ? 'works' : 'work'}.`, D: Z(n1), mv: [['draw', 'ax']] }, { say: `Turn the shape and fold again. ${k - n1} more ${k - n1 === 1 ? 'line works' : 'lines work'}.`, D: Z(k), mv: [['draw', 'ax']] }); }
          const fin = Dd(fd(f, b.concat(X.map((x, i) => axl(x, i))), { nm: null, cap: { t: how ? plu(k, 'line') : k === 1 ? `${wl(X[0])} line` : plu(k, 'line'), k: 'a' } })); st.push({ say: (how || k > 1 ? `Count the lines. ${A(`${plu(k, 'line')} of symmetry`)}.` : `Draw the ${A(`${wl(X[0])} line`)}.`) + end('Each side folds onto the other side.', 'Fold it. Both sides match.'), D: fin, mv: [['in', 'cap']] }); return mk('symmetry', ['Lines of symmetry:', String(k)], st);
        }
        if (sh.length > 1 && sh.length === F.length) {
          const cnt = sh.map(x => x.ax ? x.ax.length : 99), cap = cnt.map(c => c > 20 ? 'many lines' : plu(c, 'line'));
          if (/circle/i.test(t)) { const more = /more than 1/i.test(t), no = /no line|do not have|does not have/i.test(t), nn = (t.match(/exactly (\d)|with (\d) lines/i) || []).slice(1).find(Boolean); return pick(F, cnt.map(c => nn ? c === +nn : more ? c > 1 : no ? c === 0 : c > 0), cap, { rule: 'Fold each shape. Look for lines where both sides match.', mark: (f2, i) => (sh[i].ax || []).slice(0, 4).map((x, z) => axl(x, z, 'g')), why: 'Both sides match when we fold on the line.', echo: 'Fold it. Both sides match.', ask: more ? 'More than 1 line:' : 'Symmetry:' }); }
          if (/draw .*each shape/i.test(t) && sh.length < 6) { const X = sh.map(x => x.ax ? x.ax[0] : { L: thru(x.s, x.s.circ.p, Math.PI / 2), n: 'vertical' }); if (X.some(x => !x)) return null; const nms = F.every(x => x.nm), Z = (n, fin) => Dd(...F.map((x, i) => fd(x, base(x).concat(i < n ? [axl(X[i], 0, fin ? 'a' : 'g')] : []), { cap: i < n ? { t: X[i].n, k: fin ? 'a' : 'n' } : null }))), st = [{ say: 'A line of symmetry: fold on it and both sides match.', D: Z(0), mv: [['pop', 'f']] }]; const h = Math.ceil(F.length / 2); [h, F.length].forEach((n, j) => { if (j && n === h) return; st.push({ say: `${rn(n - (j ? h : 0)).map(i => { const q = i + (j ? h : 0); return `Shape ${nms ? F[q].nm : q + 1}: a ${G(X[q].n)} line`; }).join('. ')}.`, D: Z(n), mv: [['draw', rn(n - (j ? h : 0)).map(i => `f${i + (j ? h : 0)}-ax`)[0]]] }); }); st.push({ say: `Each shape has a ${A('line of symmetry')}.` + end('Both sides match when we fold.', 'Fold it. Both sides match.'), D: Z(F.length, 1), mv: [['light', 'zz']] }); return mk('symmetry', ['Lines:', joinW(X.map(x => x.n))], st); }
        }
        return null;
      }
      if (/draw a shape with (\d) sides and exactly 1 line of symmetry/i.test(t)) {
        const f = { polys: [], circ: [], cells: [], open: [], segs: [], dash: [], g: { C: 8, R: 6 }, b: [0, 0, 8, 6] }, v = [[4, 0], [6, 2], [4, 6], [2, 2]], m = { m: 'mi', t: 'line', a: [4, 0], b: [4, 6], k: 'r', dash: 1, top: 1 }, Z = (x, c) => Dd(fd(f, x.concat([m]), { cap: c })); if (!/4 sides/i.test(t)) return null;
        return mk('symdraw', ['Shape:', 'a kite'], [{ say: 'Draw the mirror line first.', D: Z([]), mv: [['draw', 'mi']] }, { say: `Draw 2 sides on one half. The corner is ${O('2 squares')} from the line.`, D: Z([{ m: 'ha', t: 'poly', open: 1, v: [[4, 0], [2, 2], [4, 6]], k: 'o' }]), mv: [['draw', 'ha']] }, { say: `Go ${G('2 squares')} on the other side. Join.`, D: Z([{ m: 'ha', t: 'poly', open: 1, v: [[4, 0], [2, 2], [4, 6]], k: 'o' }, { m: 'hb', t: 'poly', open: 1, v: [[4, 0], [6, 2], [4, 6]], k: 'g' }]), mv: [['draw', 'hb']] }, { say: `4 sides and 1 line of symmetry: ${A('a kite')}.` + end('The 2 halves match. No other fold matches.', '4 sides. 1 line of symmetry.'), D: Z([{ m: 'wh', t: 'poly', v, k: 'a' }], { t: 'a kite', k: 'a' }), mv: [['in', 'wh,cap']] }]);
      }
      /* 3 parallel and perpendicular lines */
      const lnsOf = f => { const S = f.segs.filter(s => dst(s.a, s.b) > 1).map(s => [s.a, s.b]); f.open.forEach(o => { if (o.v.length === 3 && !S.length && dst(o.v[0], o.v[1]) > 1) S.push([o.v[0], o.v[1]], [o.v[1], o.v[2]]); }); return S; }, dirV = l => { const d = dst(l[0], l[1]); return [(l[1][0] - l[0][0]) / d, (l[1][1] - l[0][1]) / d]; }, rel = S => { if (S.length !== 2) return null; const u = dirV(S[0]), v = dirV(S[1]), c = Math.abs(u[0] * v[1] - u[1] * v[0]), d = Math.abs(u[0] * v[0] + u[1] * v[1]); return c < 0.03 ? 'parallel' : d < 0.03 ? 'perpendicular' : 'neither'; };
      const meet = ([a, b], [c, d]) => { const r = [b[0] - a[0], b[1] - a[1]], s = [d[0] - c[0], d[1] - c[1]], z = r[0] * s[1] - r[1] * s[0]; if (Math.abs(z) < 1e-6) return null; const k = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / z; return [a[0] + r[0] * k, a[1] + r[1] * k]; };
      const raOf = S => { const p = meet(S[0], S[1]); if (!p) return []; const far = l => dst(l[0], p) > dst(l[1], p) ? l[0] : l[1]; return [{ m: 'ra', t: 'ra', p, a: far(S[0]), b: far(S[1]), k: 'g' }]; }, gapOf = S => { const u = dirV(S[0]), on = k => { const l = S[1], p = [l[0][0] + (l[1][0] - l[0][0]) * k, l[0][1] + (l[1][1] - l[0][1]) * k], s = (p[0] - S[0][0][0]) * u[0] + (p[1] - S[0][0][1]) * u[1]; return { m: 'gp' + k * 10, t: 'line', a: [S[0][0][0] + u[0] * s, S[0][0][1] + u[1] * s], b: p, k: 'g', dash: 1 }; }; return [on(0.25), on(0.75)]; };
      const PW = /parallel|perpendicular/i.test(t) && (/perpendicular/i.test(t) ? 'perpendicular' : 'parallel'), DEF = { parallel: 'Parallel lines stay the same distance apart.', perpendicular: 'Perpendicular lines make a right angle.' }, EC = { parallel: 'Same distance. They never meet.', perpendicular: 'They make a square corner.' };
      if (PW && !/quadrilateral|rhombus|name/i.test(t)) {
        const RL = F.map(f => rel(lnsOf(f))), W1 = /not (parallel|perpendicular)/i.test(t) ? null : PW, both = /parallel.*perpendicular/i.test(t); void W1;
        if (F.length === 1 && RL[0] && /are these|says|says the lines/i.test(t) && !/draw/i.test(t)) {
          const f = F[0], S = lnsOf(f), ok = RL[0] === PW, claimNot = /are not (?:parallel|perpendicular)/i.test(t), v = claimNot ? !ok : ok; if (yn ? !vOk(v) : at && /^\W*not\b/i.test(at) === ok) return null; const p = meet(S[0], S[1]), ex = !ok && PW === 'parallel' || ok && PW === 'perpendicular' ? S.flatMap((l, i) => { const e = dst(l[0], p) < dst(l[1], p) ? l[0] : l[1], o2 = e === l[0] ? l[1] : l[0]; return dst(o2, p) > dst(l[0], l[1]) + 0.05 && dst(e, p) < 8 ? [{ m: 'ex' + i, t: 'line', a: e, b: p, k: 'q', dash: 1 }] : []; }) : [], LL = S.map((l, i) => ({ m: 'sg' + i, t: 'line', a: l[0], b: l[1], k: i ? 'g' : 'o', w: 8 })), mk2 = PW === 'parallel' ? ok ? gapOf(S) : ex : ok ? ex.concat(raOf(S)) : [], res = yn ? sayV(v) : ok ? PW : `not ${PW}`, Z = (x, c) => Dd(fd(f, x.concat(LL), { nm: null, cap: c }));
          return mk('lines', [yn ? 'Right?' : 'The lines are', res], [{ say: DEF[PW] + ' Look at the 2 lines.', D: Z([]), mv: [['draw', 'sg']] }, { say: PW === 'parallel' ? ok ? 'Check the space. It is the same all the way along.' : ex.length ? 'Make the lines longer. They meet.' : 'The space gets smaller. The lines meet.' : ok ? `${ex.length ? 'Make the lines longer. ' : ''}They make a square corner.` : 'The corner is not a square corner.', D: Z(mk2), mv: [['draw', 'ex'], ['draw', 'gp'], ['pop', 'ra']] }, { say: `The lines are ${ok ? '' : 'not '}${yn ? PW : A(PW)}.${yn ? ` ${A(res)}.` : ''}${/length/i.test(t) && ok ? ' Length does not matter.' : ''}` + end(DEF[PW], EC[PW]), D: Z(mk2, { t: `${ok ? '' : 'not '}${PW}`, k: 'a' }), mv: [['in', 'cap']] }]);
        }
        if (F.length > 1 && RL.every(Boolean)) {
          const mkr = (f, i) => { const S = lnsOf(f); return RL[i] === 'parallel' ? gapOf(S) : RL[i] === 'perpendicular' ? raOf(S) : []; }, cp = RL.map(r => r === 'neither' ? both ? 'neither' : `not ${PW}` : r);
          if (/word for each|write/i.test(t) || both) { const n = F.length; if (n > 4) return null; const Z = (k, fin) => Dd(...F.map((f, i) => fd(f, base(f).concat(i < k ? mkr(f, i) : []), { nm: nmOf(f, i), cap: i < k ? { t: RL[i], k: fin ? 'a' : 'n' } : null }))); return mk('lines', ['Lines:', joinW(RL.map((r, i) => `${nmOf(F[i], i)} ${r}`))], [{ say: 'Parallel: same distance apart. Perpendicular: a right angle.', D: Z(0), mv: [['pop', 'f']] }].concat(F.map((f, i) => ({ say: `${Bb(nmOf(f, i))}: ${RL[i] === 'parallel' ? 'the space stays the same' : RL[i] === 'perpendicular' ? 'the lines make a square corner' : 'the lines cross, but not at a square corner'}. ${Cp(RL[i])}.`, D: Z(i + 1), mv: [['draw', `f${i}-gp`], ['pop', `f${i}-ra`], ['in', `f${i}-cap`]] })), [{ say: RL.map((r, i) => `${nmOf(F[i], i)} is ${A(r)}`).join('. ') + '.' + end('Look at the space and the corners.', 'Parallel: never meet. Perpendicular: square corner.'), D: Z(n, 1), mv: [['light', 'zz']] }])); }
          return pick(F, RL.map(r => r === PW), cp.map(c => c), { rule: DEF[PW], mark: mkr, why: DEF[PW], echo: EC[PW], ask: `${Cp(PW)}:` });
        }
        if (/pairs? of parallel sides/i.test(t) && F.length > 1 && F.every(f => f.polys.length)) { const k = +(t.match(/(\d) pairs?/) || [])[1] || 1, c = F.map(f => { const v = f.polys[0].v, n = v.length; let q = 0; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const a = dirV([v[i], v[(i + 1) % n]]), b = dirV([v[j], v[(j + 1) % n]]); if (Math.abs(a[0] * b[1] - a[1] * b[0]) < 0.03) q++; } return q; }); return pick(F, c.map(x => x === k), c.map(x => plu(x, 'pair')), { rule: 'Look at the sides across from each other. Are they the same distance apart?', why: DEF.parallel, echo: 'Parallel sides never meet.', ask: `${plu(k, 'pair')}:` }); }
        // draw a line parallel or perpendicular to this one
        const D1 = /draw a (?:line )?(?:parallel|perpendicular)? ?(?:line )?(parallel|perpendicular)? ?to (?:this|the) line/i.test(t), g1 = one && one.g ? one : null;
        if (D1 && g1 && lnsOf(g1).length === 1) {
          const l = lnsOf(g1)[0].map(p => p.map(Math.round)), s = l[0][0] <= l[1][0] ? l : [l[1], l[0]], dx = s[1][0] - s[0][0], dy = s[1][1] - s[0][1], C = g1.g.C, R = g1.g.R, ing = p => p[0] >= 0 && p[1] >= 0 && p[0] <= C && p[1] <= R; let q = null, at2 = null;
          if (PW === 'parallel') for (const o of dx && !dy ? [[0, 2], [0, 1], [0, -2], [0, -1]] : dx ? [[3, 0], [2, 0], [4, 0], [-3, 0], [-2, 0], [0, 1], [0, -1]] : [[2, 0], [-2, 0], [3, 0], [1, 0]]) { const c = s.map(p => [p[0] + o[0], p[1] + o[1]]); if (!q && c.every(ing)) q = c; } else { for (const c of rn(3).map(i => [s[0][0] + Math.round(dx * [0.5, 0, 1][i]), s[0][1] + Math.round(dy * [0.5, 0, 1][i])])) for (const w of [1, -1]) { if (q || Math.abs((c[0] - s[0][0]) * dy - (c[1] - s[0][1]) * dx) > 1e-6) continue; const k = dx && dy ? 1 : Math.min(1, 3 / Math.max(Math.abs(dx), Math.abs(dy))), e = [c[0] - Math.round(dy * k) * w, c[1] + Math.round(dx * k) * w]; if (ing(e) && dst(c, e) > 0.9) { q = [c, e]; at2 = c; } } } if (!q) return null;
          const way = (a, b) => { const x = Math.abs(b[0] - a[0]), y = b[1] - a[1]; return !y ? `${x} across` : !x ? `${Math.abs(y)} ${y < 0 ? 'up' : 'down'}` : `${x} across, ${Math.abs(y)} ${y < 0 ? 'up' : 'down'}`; }, q2 = q[0][0] <= q[1][0] ? q : [q[1], q[0]], base1 = { m: 'l1', t: 'line', a: s[0], b: s[1], k: 'o', w: 8 }, stp = (a, b, k, z) => { const c = [b[0], a[1]]; return (a[0] !== b[0] ? [{ m: z + 'h', t: 'arrow', a, b: c, k }] : []).concat(a[1] !== b[1] ? [{ m: z + 'v', t: 'arrow', a: c, b, k }] : []); }, straight = !dx || !dy, Z = (x, c) => Dd(fd(g1, [base1].concat(x), { nm: null, cap: c })), nl = k => ({ m: 'l2', t: 'line', a: q2[0], b: q2[1], k, w: 8 }), ra = at2 ? [{ m: 'ra', t: 'ra', p: at2, a: dst(s[0], at2) > 0.5 ? s[0] : s[1], b: q[1], k: 'a' }] : [];
          return mk('drawline', ['Draw a line', PW], [{ say: `Look at this line. It goes ${O(way(s[0], s[1]))}.`, D: Z(straight ? [] : stp(s[0], s[1], 'o', 'a')), mv: [['draw', 'l1'], ['pop', 'a']] }, { say: PW === 'parallel' ? `Start at a new dot. Go the same way: ${G(way(q2[0], q2[1]))}.` : `Start on the line. Go the other way: ${G(way(q2[0], q2[1]))}.`, D: Z([{ m: 'sd', t: 'dot', p: PW === 'parallel' ? q2[0] : at2, k: 'g' }].concat(straight ? [{ m: 'bz', t: 'arrow', a: PW === 'parallel' ? q2[0] : q[0], b: PW === 'parallel' ? q2[1] : q[1], k: 'g' }] : stp(q2[0], q2[1], 'g', 'b'))), mv: [['pop', 'sd'], ['pop', 'b']] }, { say: `Draw the line. The lines are ${A(PW)}.` + end(DEF[PW], EC[PW]), D: Z([nl('a')].concat(ra), { t: PW, k: 'a' }), mv: [['draw', 'l2'], ['pop', 'ra'], ['in', 'cap']] }]);
        }
        if (/draw 2 parallel lines/i.test(t) && /draw 2 perpendicular lines/i.test(t)) {
          const f = { polys: [], circ: [], cells: [], open: [], segs: [], dash: [], g: { C: 11, R: 4 }, b: [0, 0, 11, 4] }, p1 = (m, a, b, k) => ({ m, t: 'line', a, b, k, w: 8 }), Z = (x, c) => Dd(fd(f, x, { cap: c })), a = [p1('l1', [1, 1], [4, 1], 'o'), p1('l2', [1, 3], [4, 3], 'o')], b = [p1('l3', [6, 3], [9, 3], 'g'), p1('l4', [7, 0], [7, 3], 'g'), { m: 'ra', t: 'ra', p: [7, 3], a: [9, 3], b: [7, 0], k: 'g' }];
          return mk('drawline', ['Draw', 'parallel, perpendicular'], [{ say: `Draw a line across. Draw one more, ${O('2 squares')} under it.`, D: Z(a), mv: [['draw', 'l1'], ['draw', 'l2']] }, { say: 'The space stays the same. These are <b>parallel</b> lines.', D: Z(a.concat([{ m: 'gp0', t: 'line', a: [1.5, 1], b: [1.5, 3], k: 'q', dash: 1 }, { m: 'gp1', t: 'line', a: [3.5, 1], b: [3.5, 3], k: 'q', dash: 1 }])), mv: [['draw', 'gp']] }, { say: `Draw a line across and a line ${G('straight up')}. They make a square corner.`, D: Z(a.concat(b)), mv: [['draw', 'l3'], ['draw', 'l4'], ['pop', 'ra']] }, { say: `${A('Parallel')} on the left. ${A('Perpendicular')} on the right.` + end('Same distance apart. A right angle.', 'Parallel: never meet. Perpendicular: square corner.'), D: Z(a.concat(b, [{ m: 't1', t: 'tag', p: [2.5, 2], s: 'parallel', k: 'a' }, { m: 't2', t: 'tag', p: [7.12, 1.5], d: [1, 0], s: 'perpendicular', k: 'a' }])), mv: [['in', 't1,t2']] }]);
        }
        return null;
      }
      const hv = l => { const u = dirV(l); return Math.abs(u[0]) < 0.03 ? 'vertical' : Math.abs(u[1]) < 0.03 ? 'horizontal' : 'slanted'; };
      if (/\b(vertical|horizontal)\b/i.test(t) && /\bline\b/i.test(t) && F.length && F.every(f => lnsOf(f).length === 1) && !/draw/i.test(t)) {
        const H = F.map(f => hv(lnsOf(f)[0])), w = (t.match(/vertical|horizontal/i) || [''])[0].toLowerCase(), HD = { vertical: 'Vertical lines go up and down.', horizontal: 'Horizontal lines go across.', slanted: 'This line is slanted.' }, HE = { vertical: 'Vertical: up and down.', horizontal: 'Horizontal: side to side.' };
        if (F.length > 1) return pick(F, H.map(h => h === w), H, { rule: HD[w], why: HD[w], echo: HE[w], ask: `${Cp(w)}:` });
        const h = H[0], two = /horizontal or vertical|vertical or horizontal/i.test(t), ok = h === w, r = two ? h : sayV(ok); if (h === 'slanted' && two || !two && !vOk(ok)) return null; const Z = (x, c) => Dd(fd(F[0], base(F[0], { sk: ['o'] }).concat(x), { nm: null, cap: c })), l = lnsOf(F[0])[0];
        return mk('hv', ['The line is', two ? h : ok ? w : `not ${w}`], [{ say: 'Vertical goes up and down. Horizontal goes across.', D: Z([]), mv: [['draw', 'sg']] }, { say: `This line goes ${O(h === 'vertical' ? 'up and down' : h === 'horizontal' ? 'side to side' : 'on a slant')}.`, D: Z([{ m: 'aw', t: 'arrow', a: mid(l[0], l[1]), b: l[1], k: 'g' }, { m: 'ax', t: 'arrow', a: mid(l[0], l[1]), b: l[0], k: 'g' }]), mv: [['pop', 'aw,ax']] }, { say: `${two ? '' : `${A(r)}. `}The line is ${two ? A(h) : h}.` + end(HD[h], HE[h] || 'Not up and down. Not across.'), D: Z([], { t: h, k: 'a' }), mv: [['in', 'cap']] }]);
      }
      if (/is this a right angle/i.test(t) && one && lnsOf(one).length === 2) { const S = lnsOf(one), ok = rel(S) === 'perpendicular'; if (!vOk(ok)) return null; const LL = S.map((l, i) => ({ m: 'sg' + i, t: 'line', a: l[0], b: l[1], k: i ? 'g' : 'o', w: 8 })), Z = (x, c) => Dd(fd(one, LL.concat(x), { nm: null, cap: c })); return mk('angle', ['Right angle?', sayV(ok)], [{ say: 'A right angle is a square corner.', D: Z([]), mv: [['draw', 'sg']] }, { say: `Put a square in the corner. It ${ok ? 'fits' : 'does not fit'}.`, D: Z(raOf(S)), mv: [['pop', 'ra']] }, { say: `${A(sayV(ok))}. ${ok ? 'It is' : 'It is not'} a right angle.` + end('A square fits in a right angle.', 'Right angle: a square corner.'), D: Z(raOf(S), { t: ok ? 'right angle' : 'not a right angle', k: 'a' }), mv: [['in', 'cap']] }]); }
      /* 4 equal parts */
      const FRW = { halves: 2, half: 2, thirds: 3, third: 3, fourths: 4, fourth: 4, quarters: 4, quarter: 4, fifths: 5, sixths: 6, eighths: 8 };
      if (/\bparts?\b|split into|shaded|fourths|halves|thirds/i.test(t)) {
        const PT = F.map(parts), KP = ['o', 'g', 'y', 'n'], pe = (p, n, z) => p.R.map((v, i) => ({ m: 'pt' + i, t: 'poly', v, k: i < n ? KP[i % (p.R.length % 2 ? 3 : 2)] : 'n' })).concat(z ? p.R.slice(0, n).map((v, i) => ({ m: 'pn' + i, t: 'tag', p: [v.reduce((a, q) => a + q[0], 0) / v.length, v.reduce((a, q) => a + q[1], 0) / v.length], s: String(i + 1), k: 't' })) : []);
        const f = one, p = one && PT[0];
        if (p && p.R.length > 1 && p.R.length < 13 && !/\bdraw\b|shade |how many more/i.test(t) && /equal|same size|count the parts|how many parts/i.test(t) && !/fraction/i.test(t)) {
          const n = p.R.length, cnt = /count the|how many (?:equal )?parts/i.test(t), Z = (k, z, c) => Dd(fd(f, pe(p, k, z), { nm: null, cap: c }));
          if (cnt) { if (V.length && !V.includes(n)) return null; return mk('parts', ['Parts:', String(n)], [{ say: 'Look at the lines. They cut the shape into parts.', D: Z(0), mv: [['in', 'pt']] }, { say: `Count each part: ${n > 6 ? `1 to ${n}` : rn(n).map(i => i + 1).join(', ')}.`, D: Z(n, 1), mv: [['pop', 'pn']] }, { say: `There are ${A(plu(n, `${/equal/i.test(t) ? 'equal ' : ''}part`))}.` + end(p.eq ? 'All the parts are the same size.' : 'The parts are not the same size.', `Count each part one time. ${n}.`), D: Z(n, 1, { t: plu(n, 'part'), k: 'a' }), mv: [['in', 'cap']] }]); }
          const r = p.eq ? 'equal' : /unequal/i.test(t) ? 'unequal' : 'not equal'; if (yn ? !vOk(p.eq) : at && /^\W*(?:unequal|not equal)/i.test(at) === p.eq) return null; const srt = p.A.map((a, i) => i).sort((x, y) => p.A[x] - p.A[y]), lo = srt[0], hi = srt[n - 1], Y = Dd(fd(f, p.R.map((v, i) => ({ m: 'pt' + i, t: 'poly', v, k: p.eq ? 'g' : i === hi ? 'o' : i === lo ? 'g' : 'n' })), { nm: null })), Yf = JSON.parse(JSON.stringify(Y)); Yf.F[0].cap = { t: r === 'equal' ? `${n} equal parts` : `${n} parts, ${r}`, k: 'a' }; const q = /same size|yes or no/i.test(t) ? sayV(p.eq) : null;
          return mk('parts', ['The parts are', r], [{ say: `The shape has ${O(plu(n, 'part'))}.`, D: Z(n, 1), mv: [['pop', 'pt'], ['in', 'pn']] }, { say: p.eq ? 'Put one part on top of another. They are the same size.' : `The ${O('orange')} part is bigger. The ${G('green')} part is smaller.`, D: Y, mv: [['pop', 'pt']] }, { say: `${q ? `${A(q)}. ` : ''}The parts are ${A(r)}.` + end(p.eq ? 'Every part is the same size.' : 'Equal parts are all the same size.', p.eq ? 'Same size. Equal parts.' : 'Not the same size. Not equal.'), D: Yf, mv: [['in', 'cap']] }]);
        }
        if (F.length > 1 && PT.every(Boolean)) {
          const w = (t.match(/\b(halves|half|thirds?|fourths?|quarters?|fifths|sixths|eighths)\b/i) || [])[1], n = w ? FRW[w.toLowerCase()] || FRW[w.toLowerCase() + 's'] : +(t.match(/(\d) equal parts/) || [])[1], shq = /shaded/i.test(t), num = +(t.match(/\b(\d)\/\d/) || [])[1] || 1;
          if (/circle|which/i.test(t) && n) { const ok = PT.map(p => p.eq && p.R.length === n && (!shq || near(p.sh, num / n, 0.03))); return pick(F, ok, PT.map(p => p.eq ? `${p.R.length} equal` : 'not equal'), { rule: `${shq ? `One ${w} is 1 of ${n} equal parts.` : `${w ? Cp(w) + ' are' : 'Look for'} ${n} equal parts.`} Count the parts. Check the size.`, why: `${n} parts, all the same size.`, echo: `${n} equal parts. ${w ? Cp(w) + '.' : 'Same size.'}`, ask: 'Circle:' }); }
          if (/shaded more|who shaded/i.test(t) && F.length === 2 && F.every(x => x.nm) && PT.every(p => p.eq && p.sh) && near(PT[0].sh, PT[1].sh, 0.02) && near(PT[0].T, PT[1].T, PT[0].T * 0.05)) { const n2 = PT.map(p => p.R.length), Z = (k, c) => Dd(...F.map((x, i) => { const S = x.polys.filter(q => !blank(q.f) && q.A < PT[i].T * 0.95); return fd(x, PT[i].R.map((v, j) => ({ m: 'pt' + j, t: 'poly', v, k: 'n' })).concat(i < k ? S.map(q => ({ m: 'sh', t: 'poly', v: q.v, k: i ? 'g' : 'o' })) : []), { cap: i < k ? { t: `1 of ${n2[i]}`, k: c ? 'a' : 'n' } : null }); })); if (at && !/same/i.test(at)) return null; return mk('parts', ['Who shaded more?', 'the same'], [{ say: 'The 2 squares are the same size.', D: Z(0), mv: [['pop', 'f']] }, { say: `${F[0].nm}: 1 of ${n2[0]} equal parts. ${F[1].nm}: 1 of ${n2[1]} equal parts.`, D: Z(2), mv: [['pop', 'f0-sh,f1-sh'], ['in', 'f0-cap,f1-cap']] }, { say: `They shaded ${A('the same')}.` + end('The parts look different, but each is 1/' + n2[0] + ' of the same square.', 'Same whole. Same fraction. Same size.'), D: Z(2, 1), mv: [['light', 'zz']] }]); }
        }
        const sp = t.match(/split the (?:rectangle|shape|square) into (\d) equal parts/i), g = one && (one.g || one.polys[0] && one.segs.length && null);
        if (sp && g && !/different shapes/i.test(t)) { const n = +sp[1], C = g.C, R = g.R, T = C * R; if (T % n || n > 6) return null; const each = T / n; let part = null; if (C % n === 0) part = i => [i * C / n, 0, C / n, R]; else if (R % n === 0) part = i => [0, i * R / n, C, R / n]; else return null; const f0 = { b: [0, 0, C, R], g: { C, R }, nm: null }, K = ['o', 'g', 'y'], bx = (i, k, m) => { const [x, y, w, z] = part(i); return { m, t: 'poly', v: [[x, y], [x + w, y], [x + w, y + z], [x, y + z]], k, op: 0.7 }; }, ed = { m: 'ed', t: 'poly', line: 1, v: [[0, 0], [C, 0], [C, R], [0, R]], k: 's' }, sh = /shade 1 ?\/|shade one|shade 1/i.test(t); if (/two pairs/.test(t)) return null; const Z = (x, c) => Dd(fd(f0, [ed].concat(x), { cap: c }));
          return mk('split', [`Each part:`, plu(each, 'square')], [{ say: `Count the squares: ${R} rows of ${C} is ${spn('y', T)}.`, D: Z([]), mv: [['draw', 'ed']] }, { say: `Share ${T} squares into ${n} equal parts: ${T} ÷ ${n} = ${O(each)}.`, D: Z([bx(0, 'o', 'b0')]), mv: [['pop', 'b0']] }, { say: `Draw the lines. Every part has ${G(each)} squares.`, D: Z(rn(n).map(i => bx(i, K[i % (n % 2 ? 3 : 2)], 'b' + i))), mv: [['pop', 'b']] }, { say: `${sh ? `Shade 1 of the ${n} parts: ${A(`${each} squares`)}.` : `Each part has ${A(plu(each, 'square'))}.`}` + end('All the parts have the same number of squares.', `${n} equal parts. ${each} squares each.`), D: Z(rn(n).map(i => bx(i, sh ? i ? 'n' : 'a' : 'a', 'b' + i)), { t: `${each} squares${sh ? ` = 1/${n}` : ' in each part'}`, k: 'a' }), mv: [['in', 'b0,cap']] }]); }
        if (/split the (square|rectangle) into 2 parts that are not equal/i.test(t)) { const f0 = { b: [0, 0, 4, 4], g: null, nm: null }, Z = (x, c) => Dd(fd(f0, [{ m: 'sq', t: 'poly', v: [[0, 0], [4, 0], [4, 4], [0, 4]], k: 's' }].concat(x), { cap: c })), P2 = (k1, k2) => [{ m: 'q1', t: 'poly', v: [[0, 0], [1, 0], [1, 4], [0, 4]], k: k1 }, { m: 'q2', t: 'poly', v: [[1, 0], [4, 0], [4, 4], [1, 4]], k: k2 }]; return mk('split', ['The parts are', 'not equal'], [{ say: 'The middle line makes 2 equal parts. Do not draw it there.', D: Z([{ m: 'md', t: 'line', a: [2, 0], b: [2, 4], k: 'q', dash: 1 }]), mv: [['draw', 'md']] }, { say: 'Draw the line near one side.', D: Z(P2('g', 'o')), mv: [['pop', 'q']] }, { say: `One part is small. One part is big. They are ${A('not equal')}.` + end('Equal parts are the same size.', 'Not the same size. Not equal.'), D: Z(P2('g', 'o'), { t: 'not equal', k: 'a' }), mv: [['in', 'cap']] }]); }
      }
      /* 5 a shape with a given area or perimeter */
      const ga = t.match(/(?:draw|make|shade) a (shape|rectangle|square) (?:with|that has) an area of (\d+)(?! ?\d)/i), gp = t.match(/draw a (shape|rectangle|square) (?:with|that has) a perimeter of (\d+)/i), g2 = t.match(/draw (?:2|two) different rectangles?.*?area of (\d+)/i), un = (t.match(/(square (?:units?|cm|m|inches|feet)|squares?)\b/i) || ['', 'squares'])[1];
      const paper = (C, R) => ({ b: [0, 0, C, R], g: { C, R }, nm: null }), rowsC = (L, k, x0, y0, num) => { let z = 0; return L.flatMap((n, r) => rn(n).map(c => ({ m: `q${z}`, t: 'cell', r: r + (y0 || 0), c: c + (x0 || 0), k: k || (r % 2 ? 'g' : 'o'), s: num === false ? '' : String(++z) }))); };
      if ((ga || gp) && !/and (?:a|an) (?:area|perimeter)|perimeter.*area|area.*perimeter/i.test(t)) {
        if (ga) { const n = +ga[2], w = ga[1].toLowerCase(); if (!(n >= 3 && n <= 24)) return null; let L; if (w === 'square') { const s = Math.sqrt(n); if (!Number.isInteger(s)) return null; L = Array(s).fill(s); } else { let a = 0; for (let i = 2; i * i <= n; i++) if (n % i === 0) a = i; if (a) L = Array(a).fill(n / a); else { if (w === 'rectangle') L = n <= 13 ? [n] : null; else L = [Math.ceil(n / 2), Math.floor(n / 2)]; } } if (!L) return null; const C = Math.max(8, L[0] + 2), R = Math.max(4, L.length + 2), P0 = paper(C, R), cs = rowsC(L, null, 1, 1), Z = (k, c, fin) => Dd(fd(P0, (fin ? rowsC(L, 'a', 1, 1) : cs).slice(0, k), { cap: c })), run = (() => { let s = 0; return L.map(x => (s += x)); })();
          const st = [{ say: '1 square is 1 square unit. Start with 1 square.', D: Z(1), mv: [['pop', 'q']] }, { say: `Put squares side by side in a row: ${O(L[0])}.`, D: Z(L[0]), mv: [['pop', 'q']] }]; if (L.length > 1) st.push({ say: `Add ${L.length === 2 ? 'a row' : 'more rows'} that joins on full sides. Count: ${run.map((x, i) => (i % 2 ? G : O)(x)).join(', ')}.`, D: Z(n), mv: [['pop', 'q']] }); st.push({ say: `Stop at ${n}. The area is ${A(`${n} ${/square/.test(un) && un !== 'square' ? un : 'squares'}`)}.` + end('Any shape with ' + n + ' joined squares works.', `${n} squares. Area ${n}.`), D: Z(n, { t: `area = ${n}`, k: 'a' }, 1), mv: [['in', 'cap']] }); return mk('drawarea', ['Area =', String(n)], st); }
        const p = +gp[2]; if (p % 2 || p < 8 || p > 30) return null; const h = p / 2; let r = Math.floor(h / 2), c = h - r; if (/rectangle/i.test(gp[1]) && r === c) { r--; c++; } if (/square/i.test(gp[1]) && r !== c) return null; if (c > 9) return null; const P0 = paper(c + 2, r + 2), v = [[1, 1], [1 + c, 1], [1 + c, 1 + r], [1, 1 + r]], K = ['o', 'g'], sd = k => rn(k).flatMap(i => [{ m: 's' + i, t: 'line', a: v[i], b: v[(i + 1) % 4], k: K[i % 2], w: 9 }, { m: 'n' + i, t: 'tag', p: mid(v[i], v[(i + 1) % 4]), s: String(i % 2 ? r : c), k: K[i % 2], d: [[0, -1], [1, 0], [0, 1], [-1, 0]][i] }]), Z = (k, cp) => Dd(fd(P0, sd(k), { cap: cp }));
        return mk('drawper', ['Perimeter =', String(p)], [{ say: `Half of ${p} is ${h}. 1 long side and 1 short side make ${h}.`, D: Z(0), mv: [] }, { say: `Choose ${O(c)} and ${G(r)}: ${c} + ${r} = ${h}. Draw 2 sides.`, D: Z(2), mv: [['draw', 's0.'], ['draw', 's1.'], ['in', 'n']] }, { say: 'Draw the 2 sides across. They are the same.', D: Z(4), mv: [['draw', 's2.'], ['draw', 's3.'], ['in', 'n2,n3']] }, { say: `${O(c)} + ${G(r)} + ${O(c)} + ${G(r)} = ${A(p)}. The perimeter is ${A(p)}.` + end('Perimeter is the way around.', `Add every side. ${p}.`), D: Z(4, { t: `perimeter = ${p}`, k: 'a' }), mv: [['in', 'cap']] }]);
      }
      if (g2) { const n = +g2[1], Q = []; for (let i = 2; i * i <= n; i++) if (n % i === 0) Q.push([n / i, i]); if (Q.length < 2) Q.push([n, 1]); if (Q.length < 2 || n > 24) return null; const [q1, q3] = [Q[Q.length - 1], Q[Q.length - 2]], C = q1[0] + q3[0] + 3, R = Math.max(q1[1], q3[1]) + 1; if (C > 22) return null; const P0 = paper(C, R + 1), a = rowsC(Array(q1[1]).fill(q1[0]), 'o', 1, 1), b = rowsC(Array(q3[1]).fill(q3[0]), 'g', q1[0] + 2, 1).map(e => Object.assign(e, { m: 'z' + e.m })), Z = (x, c) => Dd(fd(P0, x, { cap: c })), al = x => x.map(e => Object.assign({}, e, { k: 'a' })); return mk('drawarea', ['Rectangles:', `${q1[0]} × ${q1[1]}, ${q3[0]} × ${q3[1]}`], [{ say: `Rows × squares in a row = ${n}. Find numbers that multiply to ${n}.`, D: Z([]), mv: [] }, { say: `${q1[1]} rows of ${q1[0]}: ${O(`${q1[1]} × ${q1[0]} = ${n}`)}.`, D: Z(a), mv: [['pop', 'q']] }, { say: `${q3[1]} ${q3[1] === 1 ? 'row' : 'rows'} of ${q3[0]}: ${G(`${q3[1]} × ${q3[0]} = ${n}`)}.`, D: Z(a.concat(b)), mv: [['pop', 'z']] }, { say: `2 different rectangles. Each has an area of ${A(`${n} square units`)}.` + end('Different sides can make the same area.', `Both have ${n} squares.`), D: Z(al(a).concat(al(b)), { t: `both: ${n} squares`, k: 'a' }), mv: [['in', 'cap']] }]); }
      const nA = t.match(/which (?:shape|one)s? (?:does|do) not have an area of (\d+)/i) || t.match(/(?:which|circle) .*?(?:has|have|with) an area of (\d+)/i);
      if (nA && F.length > 1 && F.every(f => f.cells.length)) { const n = +nA[1], neg = /not have/i.test(t), c = F.map(f => f.cells.length); return pick(F.map(f => Object.assign({}, f, { g: null, b: boxOf(f.cells.flatMap(([r, q]) => [[q, r], [q + 1, r + 1]])) })), c.map(x => neg ? x !== n : x === n), c.map(x => `${x} squares`), { rule: 'Count the squares in each shape.', why: 'Area is the number of squares.', echo: `Count the squares. Look for ${neg ? 'not ' : ''}${n}.`, ask: neg ? `Not ${n}:` : `Area ${n}:` }); }
      if (/squares make 1 shape/i.test(t) && one && one.cells.length) { const S = one.cells, ok = !!outline(S), B = boxOf(S.flatMap(([r, c]) => [[c, r], [c + 1, r + 1]])), f0 = { b: B, g: null, nm: null }; if (!vOk(ok) || ok) return null; const e = S.map(([r, c], i) => ({ m: 'ce' + i, t: 'cell', r, c, k: 'o' })), dots = []; S.forEach(([r, c], i) => S.slice(i + 1).forEach(([a, b]) => { if (Math.abs(r - a) === 1 && Math.abs(c - b) === 1) dots.push({ m: 'dt' + dots.length, t: 'dot', p: [Math.max(c, b), Math.max(r, a)], k: 'r' }); })); const Z = (x, c) => Dd(fd(f0, e.concat(x), { cap: c })); return mk('joined', ['1 shape?', sayV(ok)], [{ say: 'Squares in 1 shape join on a full side.', D: Z([]), mv: [['pop', 'ce']] }, { say: 'Look where these squares meet. They only touch at the corners.', D: Z(dots), mv: [['pop', 'dt']] }, { say: `${A(sayV(ok))}. The squares do not make 1 shape.` + end('A corner is a point. It does not join the squares.', 'Join on a full side.'), D: Z(dots, { t: 'not joined', k: 'a' }), mv: [['in', 'cap']] }]); }
      if (/cannot make a square with an odd number of squares/i.test(t)) { if (!vOk(false)) return null; const P0 = paper(9, 5), a = rowsC([3, 3, 3], null, 3, 1), Z = (k, c, z) => Dd(fd(P0, (z ? rowsC([3, 3, 3], 'a', 3, 1) : a).slice(0, k), { cap: c })); return mk('claim', ['Right?', sayV(false)], [{ say: 'A square has the same number of rows and columns. Try 3 and 3.', D: Z(3), mv: [['pop', 'q']] }, { say: `3 rows of 3: count ${O(3)}, ${G(6)}, ${O(9)}.`, D: Z(9), mv: [['pop', 'q']] }, { say: `9 is odd, and it makes a square. ${A(sayV(false))}.` + end('Odd × odd is odd: 3 × 3 = 9.', '3 rows of 3. 9 squares.'), D: Z(9, { t: '3 × 3 = 9', k: 'a' }, 1), mv: [['in', 'cap']] }]); }
      /* 6 finish the shape: the last side or sides */
      const lsd = /draw the last side|draw (\d|two|the last \d) sides to finish|1 side is drawn/i.test(t), op0 = one && one.g && (one.open.slice().sort((a, b) => b.v.length - a.v.length)[0] || one.segs.length && { v: chain(one.segs) });
      if (lsd && op0 && op0.v) {
        let v = op0.v.map(p => p.map(Math.round)), w = (t.match(/\b(square|rectangle|triangle|pentagon|hexagon|quadrilateral)\b/i) || [])[1]; if (!w) return null; w = w.toLowerCase(); let add = []; const f = Object.assign({}, one, { dots: [] }), n0 = v.length; v = v.filter((p, i) => i === 0 || dst(p, v[i - 1]) > 0.1); if (v.length > 2 && dst(v[0], v[v.length - 1]) < 0.1) return null; void n0;
        const strip = v.filter((p, i) => !i || i === v.length - 1 || Math.abs((p[0] - v[i - 1][0]) * (v[i + 1][1] - p[1]) - (p[1] - v[i - 1][1]) * (v[i + 1][0] - p[0])) > 1e-6); v = strip; if (v.length === 3 && /rectangle|square/.test(w)) add = [[v[0][0] + v[2][0] - v[1][0], v[0][1] + v[2][1] - v[1][1]]]; else if (v.length === 2 && w === 'rectangle') { const hz = v[0][1] === v[1][1], k = v[0][1] + 2 <= one.g.R ? 2 : -2; if (!hz) return null; add = [[v[1][0], v[1][1] + k], [v[0][0], v[0][1] + k]]; }
        const W2 = v.concat(add), FA = facts(tidyV(W2.slice())); if (!isA(FA, w) || W2.some(p => p[0] < 0 || p[1] < 0 || p[0] > one.g.C || p[1] > one.g.R)) return null; const g0 = { m: 'gv', t: 'poly', open: 1, v, k: 'o', w: 8 }, dt = (L, k, m) => L.map((p, i) => ({ m: m + i, t: 'dot', p, k })), nw = v.slice(-1).concat(add, [v[0]]), ns = nw.length - 1, Z = (x, c) => Dd(fd(f, [g0].concat(x), { nm: null, cap: c })), rule = { square: '4 equal sides and 4 square corners', rectangle: '4 square corners. Sides across are equal', triangle: '3 straight sides', quadrilateral: '4 straight sides' }[w] || `${FA.n} straight sides`;
        return mk('finish', ['Shape:', w], [{ say: `${Cp(an(w))} has ${rule}.`, D: Z([]), mv: [['draw', 'gv']] }, { say: `${plu(v.length - 1, 'side')} ${v.length === 2 ? 'is' : 'are'} drawn. ${add.length ? `Mark ${add.length === 1 ? 'the last corner' : `${add.length} corners`}: count the same spaces.` : 'Find the 2 ends that are open.'}`, D: Z(dt(v, 'o', 'd').concat(dt(add.length ? add : [v[0], v[v.length - 1]], 'g', 'e'))), mv: [['pop', 'd'], ['pop', 'e']] }, { say: `Join the dots with ${ns === 1 ? '1 straight line' : `${ns} straight lines`}. It is ${A(an(w))}.` + end(`It is closed. It has ${FA.n} sides.`, `${FA.n} sides. ${Cp(an(w))}.`), D: Z([{ m: 'nw', t: 'poly', open: 1, v: nw, k: 'a', w: 8 }].concat(dt(W2, 's', 'd')), { t: w, k: 'a' }), mv: [['draw', 'nw'], ['in', 'cap']] }]);
      }
      /* 7 what kind of shape */
      const SF = F.map(f => f.shape && !f.shape.circ && !f.shape.curve ? facts(f.shape.v) : null), tkd = F.length > 1 && F.some(f => f.ticks.length > 1);
      // little marks on the sides say which sides are equal: a triangle without them has none
      if (tkd) SF.forEach((x, i) => { if (x && x.tri && !F[i].ticks.length) x.tri.side = 'scalene'; });
      const opn = f => !f.shape && (f.open.length || f.segs.length > 1), why1 = (f, i) => opn(f) ? 'open' : !SF[i] ? 'curved' : `${SF[i].n} sides`, tk = (f, i, k) => SF[i] ? f.shape.v.map((p, j) => ({ m: 'tk' + j, t: 'tick', a: p, b: f.shape.v[(j + 1) % SF[i].n], k: k || 'g' })) : [];
      const numS = f => f.shape.v.map((p, i) => { const N = f.shape.v.length, V0 = f.shape.v, crs = j => { const a = V0[(j + N - 1) % N], b = V0[j % N], c = V0[(j + 1) % N]; return (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]); }, ar = V0.reduce((s, b, j) => { const c = V0[(j + 1) % N]; return s + b[0] * c[1] - c[0] * b[1]; }, 0), inw = [i, i + 1].some(j => crs(j) * ar < -1e-6) ? -1 : 1; const q = f.shape.v[(i + 1) % f.shape.v.length], d = dst(p, q), nx = (q[1] - p[1]) / d, ny = -(q[0] - p[0]) / d; return { m: 'n' + i, t: 'tag', p: mid(p, q), s: String(i + 1), k: i % 2 ? 'g' : 'o', d: [nx * inw, ny * inw] }; });
      if (F.length > 1 && F.every(f => f.shape || opn(f)) && /circle|which/i.test(t)) {
        if (/closed/i.test(t) && !/not closed/i.test(t)) { const st = /straight/i.test(t); return pick(F, F.map((f, i) => !opn(f) && (!st || !!SF[i])), F.map((f, i) => opn(f) ? 'open' : st && !SF[i] ? 'curved' : 'closed'), { rule: `Closed: no gaps. ${st ? 'Straight: no curves.' : 'Put your finger on the line. Can you go all the way around?'}`, why: 'A closed shape has no gap.', echo: 'No gaps. Closed.', ask: 'Closed:' }); }
        if (/regular/i.test(t) && !/irregular/i.test(t) || /multiply 1 side|all sides equal/i.test(t)) { if (!F.every((f, i) => SF[i])) return null; const rg = /regular/i.test(t); return pick(F, SF.map(x => rg ? x.reg : x.eS), SF.map(x => x.reg && rg ? 'regular' : x.eS ? rg ? 'corners not equal' : 'sides equal' : 'not equal'), { rule: rg ? 'Regular: all sides are equal and all angles are equal.' : 'Look for shapes with all sides equal.', mark: (f, i) => SF[i].eS ? tk(f, i) : [], why: rg ? 'Both need to be equal: sides and angles.' : 'All the sides are the same length.', echo: rg ? 'Equal sides. Equal angles. Regular.' : 'All sides the same length.', ask: rg ? 'Regular:' : 'Equal sides:' }); }
        if (/polygons?\b/i.test(t)) { return pick(F, F.map((f, i) => !!SF[i] && !opn(f)), F.map((f, i) => opn(f) ? 'open' : SF[i] ? `${SF[i].n} sides` : 'curved'), { rule: 'A polygon is closed. All its sides are straight.', why: 'No gaps and no curves.', echo: 'Closed. Straight sides. A polygon.', ask: 'Polygons:' }); }
        const tw = t.match(/circle (?:all )?the (?:(isosceles|equilateral|scalene|right|(?:right-angled|right)) )?(triangle|quadrilateral|rectangle|square|pentagon|hexagon|octagon|rhombus|parallelogram)(?:e?s)\b/i); if (tw) { const q = (tw[1] || '').toLowerCase().replace(/-.*/, ''), w = tw[2].toLowerCase(), sN = { triangle: 3, quadrilateral: 4, pentagon: 5, hexagon: 6, octagon: 8 }[w], hit = SF.map(x => !!x && isA(x, w) && (!q || !!x.tri && (q === 'right' ? x.tri.right : x.tri.side === q))), eqn = x => ({ equilateral: '3 equal', isosceles: '2 equal', scalene: 'none equal' }[x.tri.side]);
          const eqk = (f, i) => { const L = SF[i].L; if (SF[i].tri && SF[i].tri.side === 'scalene') return []; return tk(f, i, 'g').filter((_, a) => L.some((y, b) => b !== a && near(L[a] / y, 1, 0.045))); }, rk = (f, i) => { const v = f.shape.v, a = SF[i].A.findIndex(z => near(z, 90, 2.5)); return a < 0 ? [] : [{ m: 'ra', t: 'ra', p: v[a], a: v[(a + 1) % 3], b: v[(a + 2) % 3], k: 'g' }]; };
          if (q ? SF.every(x => x && x.tri) : true) { const def = { isosceles: 'Isosceles: 2 sides are equal.', equilateral: 'Equilateral: all 3 sides are equal.', scalene: 'Scalene: no sides are equal.', right: 'Right triangle: 1 square corner.' }[q] || (sN ? `${Cp(an(w))} is closed. It has ${sN} straight sides.` : null); if (def) return pick(F, hit, F.map((f, i) => q ? q === 'right' ? SF[i].tri.right ? 'square corner' : 'no' : eqn(SF[i]) : why1(f, i)), { rule: def, mark: (f, i) => q === 'right' ? rk(f, i) : q ? eqk(f, i) : [], why: q ? def : `Count the sides. Look for ${sN}.`, echo: q ? { isosceles: '2 equal sides. Isosceles.', equilateral: '3 equal sides. Equilateral.', scalene: 'No equal sides. Scalene.', right: 'One square corner. A right triangle.' }[q] : `${sN} straight sides. ${Cp(an(w))}.`, ask: `${Cp(q ? q : w + 's')}:` }); } }
      }
      const oa = t.match(/only shape ([A-H]) is (?:a|an) (\w+)/i); if (oa && F.length > 1 && SF.every(Boolean)) { const w = oa[2].toLowerCase(), h = SF.map(x => isA(x, w)), ok = h.every((x, i) => x === (nmOf(F[i], i) === oa[1])); if (!vOk(ok)) return null; const Z = (k, fin) => Dd(...F.map((f, i) => fd(f, base(f, { k: fin && h[i] ? 'a' : 's' }), { cap: i < k ? { t: `${SF[i].n} sides`, k: fin && h[i] ? 'a' : 'n' } : null }))), need = { triangle: 3, pentagon: 5, hexagon: 6, octagon: 8, quadrilateral: 4 }[w]; if (!need) return null; return mk('claim', ['True or false?', sayV(ok)], [{ say: `${Cp(an(w))} has ${O(`${need} straight sides`)}. Count each shape.`, D: Z(0), mv: [['pop', 'f']] }, { say: F.map((f, i) => `${nmOf(f, i)}: ${SF[i].n}`).join('. ') + '.', D: Z(F.length), mv: [['pop', F.map((_, i) => `f${i}-cap`).join(',')]] }, { say: `${joinW(F.map(nmOf).filter((_, i) => h[i]))} ${h.filter(Boolean).length > 1 ? 'are all' : 'is the only'} ${h.filter(Boolean).length > 1 ? w + 's' : w}. ${A(sayV(ok))}.` + end('The number of sides tells the name.', `${need} sides. ${Cp(an(w))}.`), D: Z(F.length, 1), mv: [['light', 'zz']] }]); }
      const l3 = /triangle/i.test(t) && /what (?:type|kind)/i.test(t) && (t.match(/\b\d+(?:\.\d+)?(?= ?(?:cm|m|in|mm|ft)\b)/g) || []).map(Number);
      if (l3 && l3.length === 3) { const [b, c, a] = l3.slice().sort((x, y) => new Set(l3).size === 2 ? (l3.filter(z => z === x).length - l3.filter(z => z === y).length) : y - x), X = (b * b + c * c - a * a) / (2 * b), Y2 = c * c - X * X; if (Y2 <= 0) return null; const k = 6 / Math.max(b, Math.sqrt(Y2)), h = Math.sqrt(Y2) * k, v = [[0, h], [b * k, h], [X * k, 0]], L3 = [b, a, c], n = new Set(l3).size, nm = n === 1 ? 'equilateral' : n === 2 ? 'isosceles' : 'scalene', f = { polys: [{ v }], circ: [], cells: [], open: [], segs: [], dash: [], b: boxOf(v) }; if (at && !new RegExp(nm, 'i').test(at)) return null;
        const tg = fin => L3.map((x, i) => { const p = v[i], q = v[(i + 1) % 3], d = dst(p, q); return { m: 'n' + i, t: 'tag', p: mid(p, q), s: `${x}`, k: fin && l3.filter(z => z === x).length > 1 ? 'o' : fin ? 'g' : 'y', d: [-(q[1] - p[1]) / d * -1 * -1, (q[0] - p[0]) / d] }; }), Z = (e, c) => Dd(fd(f, base(f).concat(e), { nm: null, cap: c })), nw = { equilateral: 'All 3 are equal', isosceles: '2 are equal', scalene: 'None are equal' }[nm];
        return mk('triname', ['Triangle:', nm], [{ say: `The sides are ${l3.join(', ')}.`, D: Z(tg()), mv: [['pop', 'n']] }, { say: `Compare the 3 sides. ${O(nw)}.`, D: Z(tg(1)), mv: [['pop', 'n']] }, { say: `It is ${A(`${an(nm)} triangle`)}.` + end({ equilateral: 'Equilateral: 3 equal sides.', isosceles: 'Isosceles: 2 equal sides.', scalene: 'Scalene: no equal sides.' }[nm], `${nw}. ${Cp(nm)}.`), D: Z(tg(1), { t: nm, k: 'a' }), mv: [['in', 'cap']] }]); }
      if (one && !one.g && (one.shape || opn(one))) {
        const x0 = SF[0], x = x0 && /all (?:the |its )?sides are equal/i.test(t) && same(x0.L, 0.09) ? Object.assign({}, x0, { eS: true, reg: x0.eA }) : x0, f = one, bad = opn(f) ? 'open' : !x ? 'curved' : null, Z = (e, c, k) => Dd(fd(f, base(f, { k }).concat(e || []), { nm: null, cap: c }));
        const qp = t.match(/is this shape (?:a )?(polygon|triangle)|this shape is (?:a )?(triangle)|so it is a (triangle)|why this is not a (triangle|polygon)/i);
        if (qp) { const w = (qp[1] || qp[2] || qp[3] || qp[4]).toLowerCase(), ok = !bad && (w === 'polygon' || x.n === 3); if (!vOk(ok) || qp[4] && ok) return null; const red = bad === 'open' ? 'There is a gap. The shape is open.' : bad ? 'One side is curved.' : `Count the straight sides: ${G(x.n)}.`; return mk('claim', [`${Cp(w)}?`, qp[4] ? 'no' : sayV(ok)], [{ say: w === 'polygon' ? 'A polygon is closed. All its sides are straight.' : 'A triangle is closed. It has 3 straight sides.', D: Z(), mv: [['pop', 'p']] }, { say: `Look at this shape. ${red}`, D: Z(x ? numS(f) : bad === 'open' ? gapD(f) : []), mv: [['pop', 'n'], ['pop', 'gd']] }, { say: `${qp[4] ? '' : `${A(sayV(ok))}. `}It is ${ok ? '' : qp[4] ? A('not') + ' ' : 'not '}a ${w}.` + end(ok ? `Closed, with ${plu(x.n, 'straight side')}.` : bad === 'open' ? 'A gap means the shape is not closed.' : bad ? 'A curved side is not a straight side.' : `It has ${x.n} sides, not 3.`, w === 'polygon' ? 'Closed. Straight sides. A polygon.' : 'Closed. 3 straight sides. A triangle.'), D: Z(x ? numS(f) : bad === 'open' ? gapD(f) : [], { t: ok ? `a ${w}` : `not a ${w}`, k: 'a' }), mv: [['in', 'cap']] }]); }
        if (x && /\bregular\b/i.test(t) && !/perimeter/i.test(t) && /is (?:this|the)|so it is|irregular/i.test(t)) { const ok = x.reg, r = /irregular/i.test(t) ? ok ? 'regular' : 'irregular' : sayV(ok); if (yn ? !vOk(ok) : at && /^\W*irregular/i.test(at) === ok) return null; const srt = x.A.map((a, i) => i).sort((a, b) => x.A[a] - x.A[b]), bi = srt[srt.length - 1], li = srt[0], v = f.shape.v, cd = x.eA ? [] : [{ m: 'gd0', t: 'dot', p: v[li], k: 'o' }, { m: 'gd1', t: 'dot', p: v[bi], k: 'g' }]; return mk('regular', ['Regular?', r], [{ say: 'Regular: all sides are equal and all angles are equal.', D: Z(), mv: [['pop', 'p']] }, { say: x.eS ? 'Check the sides. They are all the same length.' : 'Check the sides. They are not all the same length.', D: Z(x.eS ? tk(f, 0) : []), mv: [['pop', 'tk']] }, { say: x.eA ? 'Check the angles. They are all the same.' : `Check the angles. The ${G('green')} corner is wider than the ${O('orange')} corner.`, D: Z((x.eS ? tk(f, 0) : []).concat(cd)), mv: [['pop', 'gd']] }, { say: `${ok ? 'Both are equal' : `The ${x.eS ? 'angles' : 'sides'} are not equal`}. ${/irregular/i.test(t) ? `It is ${A(r)}` : A(r)}.` + end('Regular needs equal sides and equal angles.', ok ? 'Equal sides. Equal angles. Regular.' : 'Not all equal. Irregular.'), D: Z((x.eS ? tk(f, 0) : []).concat(cd), { t: ok ? 'regular' : 'irregular', k: 'a' }), mv: [['in', 'cap']] }]); }
        if (x && x.n === 3 && /name (?:the|this) triangle|what (?:kind|type) of triangle/i.test(t)) { let sd = x.tri.side; const ln = (t.match(/\b\d+(?:\.\d+)?(?= ?(?:cm|m|in|mm|ft)\b)/g) || []).map(Number); if (ln.length === 3) { const u = new Set(ln).size; sd = u === 1 ? 'equilateral' : u === 2 ? 'isosceles' : 'scalene'; } const two = /2 ways|two ways/i.test(t), rt = /right/i.test(at) || two || /right/i.test(t) && x.tri.right && !/isosceles|scalene/i.test(at); if (rt && !x.tri.right) return null; const nm = two ? `right and ${sd}` : rt ? 'right' : sd; if (at && !two && !new RegExp(rt ? 'right' : sd, 'i').test(at) || two && at && !new RegExp(sd, 'i').test(at)) return null; const v = f.shape.v, ri = x.A.findIndex(a => near(a, 90, 2.5)), ra = ri >= 0 && x.tri.right ? [{ m: 'ra', t: 'ra', p: v[ri], a: v[(ri + 1) % 3], b: v[(ri + 2) % 3], k: 'g' }] : [], L = x.L, eqI = sd === 'equilateral' ? [0, 1, 2] : sd === 'isosceles' ? [0, 1, 2].filter(i => [0, 1, 2].some(j => j !== i && near(L[i] / L[j], 1, 0.035))) : [], tks = tk(f, 0, 'o').filter((_, i) => eqI.includes(i)), ds = ln.length === 3 ? `The sides are ${ln.join(', ')}.` : 'Look at the 3 sides.', nw = { equilateral: 'All 3 are equal', isosceles: '2 are equal', scalene: 'None are equal' }[sd]; const S = [{ say: 'Check the sides. Then check the corners.', D: Z(), mv: [['pop', 'p']] }]; if (!rt || two) S.push({ say: `${ds} ${O(nw)}.`, D: Z(tks), mv: [['pop', 'tk']] }); if (rt) S.push({ say: `Look for a square corner. There is ${G('1 right angle')}.`, D: Z((two ? tks : []).concat(ra)), mv: [['pop', 'ra']] }); S.push({ say: `It is ${A(two ? `a right triangle and ${sd === 'scalene' ? 'a scalene' : 'an ' + sd} triangle` : `${an(nm)} triangle`)}.` + end({ equilateral: 'Equilateral: 3 equal sides.', isosceles: 'Isosceles: 2 equal sides.', scalene: 'Scalene: no equal sides.' }[sd] + (rt ? ' Right: 1 right angle.' : ''), rt && !two ? 'One square corner. A right triangle.' : `${nw}. ${Cp(sd)}.`), D: Z(tks.concat(rt ? ra : []), { t: nm, k: 'a' }), mv: [['in', 'cap']] }); return mk('triname', ['Triangle:', nm], S); }
        if (x && /count the sides|name (?:of )?(?:this|the) (?:shape|polygon)|write the name|name of this shape/i.test(t) && !/perimeter|triangle:/i.test(t)) { const wd = (a0 + ' ' + (t.match(/\[([a-z ]+)\]/i) || [])[1]).match(/triangle|square|rectangle|rhombus|trapezoid|parallelogram|pentagon|hexagon|heptagon|octagon|quadrilateral/i), ch = [...t.matchAll(/\b(triangle|square|rectangle|rhombus|trapezoid|pentagon|hexagon|heptagon|octagon|quadrilateral)s?\b/gi)].map(m => m[1].toLowerCase()).filter(w => isA(x, w)), nm = wd ? wd[0].toLowerCase() : ch[0] || (x.n > 4 ? PN[x.n] : null); if (!nm || !isA(x, nm) || x.n > 8) return null; const eqn = /equal|different/i.test(t.replace(/unequal/gi, '')) && /sides are/i.test(t); return mk('name', ['Name:', nm], [{ say: 'Count the straight sides.', D: Z(), mv: [['pop', 'p']] }, { say: `${x.n > 6 ? `1 to ${x.n}` : rn(x.n).map(i => i + 1).join(', ')}: ${G(plu(x.n, 'side'))}.`, D: Z(numS(f)), mv: [['pop', 'n']] }, { say: `${plu(x.n, 'side')}: it is ${A(an(nm))}.${eqn ? ` Its sides are ${A(x.eS ? 'equal' : 'different')}.` : ''}` + end('The number of sides tells the name.', `${plu(x.n, 'side')}. ${Cp(an(nm))}.`), D: Z(numS(f), { t: nm, k: 'a' }), mv: [['in', 'cap']] }]); }
      }
      if (/sort the triangles/i.test(t) && F.length > 1 && SF.every(x => x && x.n === 3)) { const k = SF.map(x => x.tri.side), nm = F.map(nmOf), G3 = ['equilateral', 'isosceles', 'scalene']; for (const g of G3) { const m = at.match(new RegExp(g + ':\\s*([A-H](?:(?:, | and )[A-H])*)', 'i')); if (m && m[1].match(/[A-H]/g).join() !== nm.filter((_, i) => k[i] === g).join()) return null; } const eqt = (f, i) => { const L = SF[i].L; return tk(f, i, 'o').filter((_, a) => L.some((y, b) => b !== a && near(L[a] / y, 1, 0.035))); }, Z = (q, fin) => Dd(...F.map((f, i) => fd(f, base(f).concat(eqt(f, i)), { cap: G3.indexOf(k[i]) < q ? { t: k[i], k: fin ? 'a' : 'n' } : null }))), st = [{ say: 'Look at the 3 sides of each triangle. How many are equal?', D: Z(0), mv: [['pop', 'f']] }], W3 = ['3 equal sides: equilateral', '2 equal sides: isosceles', 'No equal sides: scalene']; G3.forEach((g, q) => { const w = nm.filter((_, i) => k[i] === g); if (w.length) st.push({ say: `${W3[q]}. ${Bb(joinW(w))}.`, D: Z(q + 1), mv: [['pop', nm.map((_, i) => k[i] === g ? `f${i}-cap` : null).filter(Boolean).join(',')]] }); }); st.push({ say: G3.map(g => [g, nm.filter((_, i) => k[i] === g)]).filter(q => q[1].length).map(q => `${Cp(q[0])}: ${A(q[1].join(', '))}`).join('. ') + '.' + end('Equal sides tell the kind of triangle.', '3 equal, 2 equal, or none.'), D: Z(3, 1), mv: [['light', 'zz']] }); return mk('sorttri', ['Sorted:', G3.filter(g => k.includes(g)).map(g => nm.filter((_, i) => k[i] === g).join('')).join(' | ')], st); }
      /* 8 the perimeter of a regular shape: number of sides × one side */
      const rp = /perimeter|way around/i.test(t) && (t.match(/(?:regular|equilateral) (triangle|pentagon|hexagon|heptagon|octagon|decagon) .*?(?:sides? (?:of|are|is)|each side is) (\d+(?:\.\d+)?) ?(cm|mm|m|km|in|inches|ft|feet)?/i) || t.match(/\ban? (pentagon|hexagon|octagon|triangle) has \d equal sides\. each side is (\d+(?:\.\d+)?) ?(cm|mm|m|km|inches|feet|in|ft)?/i));
      if (rp) { const w = rp[1].toLowerCase(), n = { triangle: 3, pentagon: 5, hexagon: 6, heptagon: 7, octagon: 8, decagon: 10 }[w], s = +rp[2], T = rnd(n * s), u = rp[3] ? ' ' + rp[3].replace(/^in$/, 'in') : ''; if (V.length && !V.some(x => near(x, T, 0.001))) return null; const v = regP(n, 2.6), f = { b: boxOf(v), g: null, nm: null, polys: [{ v }], circ: [], cells: [], open: [], segs: [], dash: [] }, lb = k => rn(k).flatMap(i => { const p = v[i], q = v[(i + 1) % n], d = dst(p, q); return [{ m: 's' + i, t: 'line', a: p, b: q, k: i % 2 ? 'g' : 'o', w: 9 }, { m: 'n' + i, t: 'tag', p: mid(p, q), s: fm(s), k: i % 2 ? 'g' : 'o', d: [(q[1] - p[1]) / d, -(q[0] - p[0]) / d] }]; }), Z = (k, c) => Dd(fd(f, base(f).concat(lb(k)), { cap: c })); return mk('regper', ['Perimeter =', fm(T) + u], [{ say: `${Cp(an(w))} has ${O(`${n} sides`)}. They are all equal.`, D: Z(0), mv: [['pop', 'p']] }, { say: `Each side is ${G(fm(s) + u)}. Walk all the way around.`, D: Z(n), mv: [['pop', 's'], ['pop', 'n']] }, { say: `Add ${fm(s)} ${n} times: ${n} × ${fm(s)} = ${A(fm(T))}. The perimeter is ${A(fm(T) + u)}.` + end('All the sides are equal, so multiply.', `${n} sides of ${fm(s)}. ${fm(T)}.`), D: Z(n, { t: `${n} × ${fm(s)} = ${fm(T)}`, k: 'a' }), mv: [['in', 'cap']] }]); }
      /* 9 draw a kind of shape on the grid */
      const dr = !F.some(f => f.shape || f.cells.length || opn(f)) && t.match(/draw (?:a|an|2 different|two different|2|a different) ?(right(?:-angled| angled)? triangle|isosceles triangle|scalene triangle|quadrilateral|shape)s?\b/i);
      if (dr) {
        const w = dr[1].toLowerCase(), two = /draw (?:2|two)/i.test(t), not4 = /not quadrilaterals/i.test(t), nsq = /not a square/i.test(t), lg = !two && /right/.test(w) && t.match(/(\d+) squares and (\d+) squares/), P0 = lg ? paper(+lg[1] + 3, +lg[2] + 2) : paper(two ? 12 : 8, 5); let S; if (/right/.test(w)) S = [[[1, 1], [1, 4], [5, 4]], [[7, 1], [10, 1], [10, 4]]]; else if (/isos/.test(w)) S = [[[4, 1], [6, 4], [2, 4]], [[9, 0], [11, 4], [7, 4]]]; else if (/scalene/.test(w)) S = [[[2, 1], [7, 4], [1, 4]], [[8, 1], [11, 2], [9, 4]]]; else if (/quad/.test(w)) S = nsq ? [[[2, 1], [6, 1], [6, 4], [2, 4]]] : [[[1, 1], [4, 1], [4, 4], [1, 4]], [[8, 1], [10, 1], [11, 4], [7, 4]]]; else if (not4) S = [[[3, 1], [5, 4], [1, 4]], [[9, 0], [11, 2], [10, 4], [8, 4], [7, 2]]]; else return null; if (lg) S = [[[1, 1], [1, 1 + +lg[2]], [1 + +lg[1], 1 + +lg[2]]]]; if (!two) S = S.slice(0, 1); if (/different (?:sizes|names)/i.test(t)) return null;
        const ri = S.map(v => v.findIndex((p, i) => near(inAng(v)[i], 90, 1))), nameS = v => { const q = facts(v); return /tri/.test(w) ? null : q.best === 'quadrilateral' ? 'quadrilateral' : q.best; }, wn = /right/.test(w) ? 'right triangle' : w, rule = { r: 'A right triangle has 1 right angle: a square corner.', i: 'An isosceles triangle has 2 equal sides.', s: 'A scalene triangle has no equal sides.', q: nsq ? 'A quadrilateral has 4 straight sides. A square has 4 equal sides.' : not4 ? 'Quadrilaterals have 4 sides. Do not draw 4 sides.' : 'A quadrilateral has 4 straight sides.' }[/right/.test(w) ? 'r' : /isos/.test(w) ? 'i' : /scal/.test(w) ? 's' : 'q'], ex = (v, i) => /right/.test(w) ? [{ m: 'ra' + i, t: 'ra', p: v[ri[i]], a: v[(ri[i] + 1) % 3], b: v[(ri[i] + 2) % 3], k: 'g' }] : /isos/.test(w) ? [0, 2].map(j => ({ m: 'tk' + i + j, t: 'tick', a: v[j], b: v[(j + 1) % 3], k: 'g' })) : [], pol = (v, i, k) => ({ m: 'dw' + i, t: 'poly', v, k }), dts = (v, i) => v.map((p, j) => ({ m: `d${i}${j}`, t: 'dot', p, k: i ? 'g' : 'o' })), Z = (x, c) => Dd(fd(P0, x, { cap: c })), K = i => i ? 'g' : 'o', say2 = v => lg ? `Mark a corner on the grid lines. Go ${lg[1]} squares across. Go ${lg[2]} squares up.` : /right/.test(w) ? 'Mark a corner on the grid lines. Go across. Go up or down.' : /isos/.test(w) ? 'Mark 2 bottom corners. Mark the top corner above the middle.' : `Mark ${v.length} corners.`;
        const st = [{ say: rule + ' ' + say2(S[0]), D: Z(dts(S[0], 0)), mv: [['pop', 'd']] }, { say: `Join the corners with straight lines.${/isos/.test(w) ? ' The 2 long sides are equal.' : ''}`, D: Z([pol(S[0], 0, 'o')].concat(dts(S[0], 0), ex(S[0], 0))), mv: [['draw', 'dw0.'], ['pop', 'ra'], ['pop', 'tk']] }]; if (two) st.push({ say: `Draw a different one. ${/right/.test(w) ? 'Make the sides a different length.' : not4 ? 'This one has 5 sides.' : 'Change the length of the sides.'}`, D: Z(S.flatMap((v, i) => [pol(v, i, K(i))].concat(dts(v, i), ex(v, i)))), mv: [['pop', 'd1'], ['draw', 'dw1.']] }); const what = not4 ? 'a triangle and a pentagon' : two ? `2 different ${wn}s` : nsq ? 'a rectangle' : an(wn); void nameS; st.push({ say: `${two ? 'They are' : 'It is'} ${A(what)}.` + end(two ? 'Many answers work. Check the rule.' : lg ? 'The grid lines make the right angle.' : 'Other sizes work too. Check the rule.', /right/.test(w) ? 'One square corner. A right triangle.' : /isos/.test(w) ? '2 equal sides. Isosceles.' : /scal/.test(w) ? 'No equal sides. Scalene.' : not4 ? '3 sides. 5 sides. Not 4.' : '4 straight sides. A quadrilateral.'), D: Z(S.flatMap((v, i) => [pol(v, i, 'a')].concat(ex(v, i))), { t: what, k: 'a' }), mv: [['in', 'cap']] }); return mk('drawshape', ['Draw', what], st);
      }
      return null;
    }
    function gapD(f) { const e = f.open.flatMap(o => [o.v[0], o.v[o.v.length - 1]]).concat(f.segs.flatMap(s => [s.a, s.b])), lone = e.filter((p, i) => !e.some((q, j) => j !== i && dst(p, q) < 0.2)); return lone.slice(0, 2).map((p, i) => ({ m: 'gd' + i, t: 'dot', p, k: 'r' })); }
    function chain(S) { const v = [S[0].a, S[0].b], L = S.slice(1).map(s => [s.a, s.b]); for (let g = 0; g < 9 && L.length; g++) { const i = L.findIndex(l => l.some(p => dst(p, v[v.length - 1]) < 0.1 || dst(p, v[0]) < 0.1)); if (i < 0) return null; const l = L.splice(i, 1)[0], e = v[v.length - 1], a = l.findIndex(p => dst(p, e) < 0.1); if (a >= 0) v.push(l[1 - a]); else { const b = l.findIndex(p => dst(p, v[0]) < 0.1); v.unshift(l[1 - b]); } } return v; }
    function regP(n, r) { const a0 = -Math.PI / 2 + (n % 2 ? 0 : Math.PI / n); return rn(n).map(i => [r * Math.cos(a0 + i * 2 * Math.PI / n), r * Math.sin(a0 + i * 2 * Math.PI / n)]); }
    return { plan, now, figs, scene };
  })();
  POLY.figScene = GEO.scene; POLY.geo = (P, o) => { try { return GEO.plan(P, o); } catch (e) { if (window.__geoErr) window.__geoErr(e); return null; } };

  const def = {
    key: 'grid', aliases: ['areatiles'], title: 'Grid paper', icon: '▦', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-grid',
    titleFor: k => k === 'areatiles' ? 'Area tiles' : 'Grid paper',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(600, geo(ctx.s).W * 0.9 + 60)),
    init(cfg) {
      // a bare Area tiles chip (player.js gives 6 × 4 and _dflt): the problem's own rectangle when it has one
      if (cfg._dflt) { try { const r = TK.resolve('grid'), rc = r && r.cfg;
        const c2 = rc && (rc.cols != null || rc.w != null) ? Object.assign({}, rc, { k: cfg.k }) : { k: cfg.k }, c3 = this.fromProb(c2, probNow());
        if (c3 || c2.cols != null || c2.w != null) cfg = c3 || c2; } catch (e) { /* keep 6 by 4 */ } }
      const tiles = cfg.k === 'areatiles', c0 = cfg.cols != null ? cfg.cols : cfg.w, r0 = cfg.rows != null ? cfg.rows : cfg.h;
      const cq = isQ(c0), rq = isQ(r0), ar = num(cfg.area != null ? cfg.area : cfg.total, NaN);
      let C = int(c0, NaN), R = int(r0, NaN);
      // cols or rows "?" are worked out from the area (and hidden until tapped)
      if (cq && Number.isFinite(ar) && R > 0) C = Math.round(ar / R); if (rq && Number.isFinite(ar) && C > 0) R = Math.round(ar / C);
      C = clamp(Number.isFinite(C) ? C : tiles ? 6 : 10, 1, 40); R = clamp(Number.isFinite(R) ? R : tiles ? 4 : 10, 1, 30);
      const sp = clamp(int(cfg.split, 0), 0, C), on = {};
      if (Array.isArray(cfg.cells)) cfg.cells.forEach(([r, c]) => { if (r < R && c < C) on[key(r, c)] = 1; });
      if (sp && sp < C) for (let r = 0; r < R; r++) for (let c = 0; c < sp; c++) on[key(r, c)] = 1;
      const rev = {}; if (!cq) rev.c = true; if (!rq) rev.r = true; if ((cq || rq) && Number.isFinite(ar)) rev.a = true;
      const unit = typeof cfg.unit === 'string' && /^(cm|mm|km|m|in|ft|yd|units)$/.test(cfg.unit) ? cfg.unit : '';
      const per = cfg.per === 'sq' || cfg.per === 'rect' ? cfg.per : '';
      let cells = null; if (tiles) { let t = typeof cfg.cells === 'string' ? cfg.cells : ''; if (!t) try { t = TILE.cellsOf(TK.probEl()); } catch (e) { /* the set-up as written */ } cells = parseCells(t); }
      let line = null; if (tiles && !cells) { let t = typeof cfg.line === 'string' ? cfg.line : ''; if (!t) try { t = lineOf(TK.probEl()); } catch (e) { /* the set-up as written */ } line = parseLine(t); if (line && !line.f) cells = parseCells(lineCells(line)); if (line) { C = Math.max(C, line.C); R = Math.max(R, line.R); } }
      if (cells) { const pl = place(cells); if (pl.C <= 40 && Number.isInteger(pl.R)) { C = Math.max(C, pl.C); R = Math.max(R, pl.R); if (cells.length > 1 || !isRect(cells[0])) pl.at.forEach(a => a.L.forEach(x => { if (/\d/.test(x[1])) on[x[0]] = 1; })); } }
      return { C, R, on, cells, line, style: 'sq', tap: 'one', tiles, rev, unit, per, shd: Array.isArray(cfg.cells) ? 1 : 0 };
    },
    // a set-up with no size ("Area of a 5 cm by 3 cm rectangle", "3 rows of 5", "9 × 3 =" on Area tiles): the problem's
    // own rectangle (tool audit grid_0 loaded a 6 by 4 grid and gave 24 for 15). Not for perimeter.
    // Round 2 (Fable spec 12 Dec): a perimeter question on one rectangle or square loads that rectangle from its words
    // (per: 'rect' | 'sq'), whatever size the set-up gives (grid_perimeter_0 loaded 9 by 9 for a 7 cm square).
    // a 2-digit number times a 2-digit number needs the area model; a prime number or all the factors, the factor pairs
    redirect(c, P) { const t = P && P.text || '', p = t.match(/\bis (\d+) (?:a )?prime/i) || t.match(/(?:list|find) all (?:the )?factors of (\d+)(?!\d| and)/i); if (p && +p[1] <= 100) return { k: 'factorpairs', n: +p[1] };
      const A = window.AwsajArr, w = A && P ? A.words(P) : null; if (!w || /which part|only 30|missing number|circle|\bthen (?:it|he|she|they)\b/i.test(w.t) || /says .*=/i.test(w.t)) return null; const e = A.sums(w.t).concat(A.sums(w.at)).filter(q => q.op === '*' && q.a > 10 && q.b > 4 && q.a < 100 && q.b < 100 && (q.a > 12 || q.b > 12) && (q.a % 10 || q.b % 10)); return e.length && (e[0].a > 20 || e[0].b > 20 || /area model|split/i.test(w.t)) && !/perimeter|square units|shape|rectangle/i.test(w.t) ? { k: 'areamodel', a: e[0].a, b: e[0].b } : null; },
    fromProb(c, P) {
      const t = lab(P && P.text), one = /perimeter|\barea\b|squares|rows? of/i.test(t) && !/draw|shade|scale|enlarg/i.test(t) ? oneShape() : null;
      // a shape that is not a rectangle, or its area: it opens on the grid as it is drawn, shaded
      const asIs = o => { ['area', 'total', 'split', 'w', 'h'].forEach(x => { delete c[x]; }); return Object.assign(c, { cols: o.C, rows: o.R, unit: o.s.unit || '' }, o.s.rect ? {} : { cells: cellsOf(o.s.v).F }); };
      if (/perimeter/i.test(t)) {
        const pr = perOf(t, P); if (!pr) { return one && (!(P.ans || []).some(a => +a === one.C || +a === one.R) || !one.s.rect) ? asIs(one) : null; }
        ['area', 'total', 'split', 'w', 'h'].forEach(x => { delete c[x]; });
        return Object.assign(c, { cols: pr.C, rows: pr.R, unit: pr.u, per: pr.sq ? 'sq' : 'rect' });
      }
      if (one && !(one.s.rect && one.s.miss.some(Boolean)) && !(/missing side/i.test(t))) { const ans = window.AwsajArr ? window.AwsajArr.vals(P) : []; if (!ans.length || !one.s.rect || ans.includes(one.C * one.R)) return asIs(one); }
      if (c.k !== 'areatiles' && !/\barea\b|rows? of/i.test(t)) return null;
      if (NONRECT.test(t)) return null;
      const w = wordsRect(t, P); if (!w) return null;
      const C = w.C, R = w.R, u = w.u;
      if (!(C >= 1 && R >= 1 && C <= 20 && R <= 12)) return null;
      // a side that is the answer ("?") stays as the set-up has it
      if (isQ(c.cols) || isQ(c.rows) || isQ(c.w) || isQ(c.h)) return null;
      const c0 = int(c.cols != null ? c.cols : c.w, NaN), r0 = int(c.rows != null ? c.rows : c.h, NaN);
      if (Number.isFinite(c0) || Number.isFinite(r0)) {
        // the set-up's own rectangle when it is the words' one (turned round is fine, except "3 rows of 5": 3 rows);
        // the text only adds the unit
        if ((c0 === C && r0 === R) || (!w.rows && c0 === R && r0 === C)) return u && c.unit == null ? Object.assign(c, { unit: u }) : null;
        // a set-up that is not the words' rectangle (grid_area_0: 8 by 6 for "6 cm by 4 cm", area 24): the words win,
        // unless the answer says otherwise
        const ans = (P.ans || []).map(Number).filter(Number.isFinite);
        if (ans.length && !ans.includes(C * R)) return null;
        ['area', 'total', 'split', 'w', 'h'].forEach(x => { delete c[x]; });
      }
      return Object.assign(c, { cols: C, rows: R, unit: u });
    },
    // Area tiles: its own plans too, and each step moves (Grid paper keeps its 2 plans as they were)
    demo(ctx, P) {
      if (!ctx.start) return null; if (JSON.parse(ctx.start).tiles) { const d = this.demoTiles(ctx, P); if (d) return d; }
      const q = this.demoRect(ctx, P), t = String(P && P.text || ''), one = oneShape(), no = /cut.?out|\bpond\b|corner/i.test(t) || /^\W*(?:false|no)\b/i.test(window.AwsajArr ? window.AwsajArr.words(P).at || '' : '');
      if (q && /perimeter/i.test(t)) { let b = null; try { b = POLY.plan(P); } catch (e) { b = null; } if (b && b.kind === 'perim') return b; }      // the bigger picture
      if (q && !no && (!shapesNow().length || one && one.s.rect && !(one.s.fl && one.s.fl.length > 1) && !/\bA \+ B|each part|split/i.test(t))) { q.steps.forEach((x, i) => { x.anim = c => this.moves(c, i); }); return q; }
      let pl = null; try { pl = POLY.plan(P); } catch (e) { pl = null; } if (pl) return pl;
      // a plain fact ("5 × 4 ="): rows of squares
      try { const A = window.AwsajArr, m = t.trim().match(/^\W*(\d+) × (\d+) =?\s*$/); if (A && m && +m[1] <= 10 && +m[2] <= 12) { const G = A.goal(P, +m[1], +m[2], m[1] * m[2]); const r = G ? A.plan(G, { look: 'tiles' }) : null; if (r) return r; } } catch (e) { /* no plan */ } return POLY.geo(P) || (window.AwsajArr ? window.AwsajArr.more(P, { look: 'tiles' }) : null);
    },
    // the moves of the two older plans: the squares of the new rows come in, the sides are walked
    moves(ctx, i) {
      const M = window.AwsajMotion, svg = ctx.svg(), s = ctx.s; if (!M || !svg) return null; const q = M.seq(svg), all = k => [...svg.querySelectorAll(k)], W = ctx._gpW = ctx._gpW || {}; W[i] = s.dm === 2 ? s.walk : s.lit; const was = i ? W[i - 1] || 0 : 0;
      if (s.dm === 2) { const e = all('[data-e]').filter(x => +x.dataset.e >= was && +x.dataset.e < s.walk); if (i === 0) q.draw(all('[data-e]'), { gap: 300 }); else if (e.length) q.draw(e, { gap: 700 }); else q.fade(all('.abox, .gp-ans')); return q.play(); }
      if (i === 0) { q.appear(all('.gp-chip'), { gap: 300 }); return q.play(); }
      for (let r = was; r < (s.lit || 0); r++) { const e = all(`[data-r="${r}"]`); q.light(e); q.appear(e, { gap: Math.min(160, 1100 / e.length), with: true }); }
      const a = all('.abox, .gp-ans'); if (a.length) q.fade(a); return q.play();
    },
    demoTiles(ctx, P) {
      if (!ctx.start) return null; const S0 = JSON.parse(ctx.start), SM = window.AwsajSM; if (!S0.tiles || !SM) return null;
      const own = / says .*right\?|(true or false|true false)/i.test(P && P.text || '') ? null : this.demoRect(ctx, P), D = own || tilePlan(P, S0); if (!D) return null;
      if (own && !S0.per) { let was = 0; own.steps.forEach(x => { const X = JSON.parse(ctx.start), a = was; own.steps.slice(0, own.steps.indexOf(x) + 1).forEach(y => y.run(X)); const b = X.lit; if (b > a) x.mo = rowMo(a, b); was = b; }); }
      const d = SM.demo(ctx, Object.assign({ kind: S0.per ? 'perimeter' : 'area' }, D)); return d && Object.assign(d, { hidden: true });
    },
    demoRect(ctx, P) {
      if (!ctx.start) return null; if (P && P.text) P = Object.assign({}, P, { text: lab(P.text) });
      const S0 = JSON.parse(ctx.start), C = S0.C, R = S0.R, A = C * R, t = String(P && P.text || '');
      const ans = (P.ans || []).map(Number).filter(Number.isFinite);
      if (!S0.rev || !S0.rev.c || !S0.rev.r) return null;                            // a side is the answer: Try it only
      // perimeter words: the walk the edge plan, on the words' own rectangle, or no plan (round 2 area guard)
      if (/perimeter/i.test(t)) return this.perPlan(S0, P, ans);
      // the area plan only when the words ask for the area (or "rows of"), the shape is a rectangle, and rows × columns
      // is the answer: the words' rectangle, or the answer when the words give no size
      if (!/\barea\b|rows? of/i.test(t) || NONRECT.test(t) || C > 20 || R > 12) return null;
      const w = wordsRect(t, P);
      if (w ? !((w.C === C && w.R === R) || (!w.rows && w.C === R && w.R === C)) : !ans.length) return null;
      if (ans.length && !ans.includes(A)) return null;                               // never teach a number that is not the answer
      // "3 rows of 4. How many dots?": the same row count in the words' own words, no "area" and no "squares" unless
      // the problem says them
      const rw = /rows? of/i.test(t) && !/\barea\b/i.test(t), nm = rw ? ((t.match(/\b(squares|dots|counters)\b/i) || [])[1] || '').toLowerCase() : '';
      const u = S0.unit || '', side = n => u ? `${n} ${u}` : String(n), sq = u ? `square ${u}` : 'squares', E = TK.EQ, B = E.b;
      const SP = (c, x) => `<span class="dm-${c}">${x}</span>`, col = r => r % 2 ? 'g' : 'o', st = [], each = rw ? (nm ? ' ' + nm : '') : ' squares';
      st.push({ say: rw ? `There ${R > 1 ? 'are' : 'is'} ${SP('y', R)} row${R > 1 ? 's' : ''}.<br>Each row has ${SP('y', C)}${each}.`
        : u ? `The rectangle is ${SP('y', side(C))} long and ${SP('y', side(R))} wide.<br>Each small square is 1 square ${u}.`
        : `The rectangle is ${SP('y', C)} squares long and ${SP('y', R)} squares wide.`, run: S => { S.dm = 1; S.on = {}; S.col = {}; S.lit = 0; S.rev.a = false; S.ball = nm === 'dots' || nm === 'counters' ? 1 : 0; }, try: R <= 10 && window.AwsajArr && window.AwsajArr.try.rows({ look: nm === 'dots' || nm === 'counters' ? 'dots' : 'tiles', R, C, rl: { t: rw ? `${R} rows` : side(R), k: 'y' }, cl: { t: rw ? `${C} in each row` : side(C), k: 'y' } }, rw ? `Make ${SP('y', `${R} rows`)} of ${SP('y', C)}. Tap + to add a row.` : `The rectangle is ${SP('y', side(C))} long and ${SP('y', side(R))} wide.<br>Build it. Tap + to add a row of ${C} squares.`) || false });
      const row = r => ({ try: r === 0 ? false : { ask: `${r * C}, then ${SP(col(r), C)} more: [[${(r + 1) * C}]].`, hint: `Start at ${r * C}. Count ${C} more.` }, say: r === 0 ? `Count the first row: ${SP('o', C)}${each}.` : `${r * C}, then ${SP(col(r), C)} more: ${(r + 1) * C}.`, run: S => { S.lit = r + 1; }, hi: `[data-r="${r}"]` });
      if (R <= 5) for (let r = 0; r < R - 1; r++) st.push(row(r));
      else {
        st.push(row(0), row(1));
        const on = []; for (let r = 1; r < R; r++) on.push(r * C);
        st.push({ say: `Every row has ${C}. Count on in ${C}s:<br>${on.join(', ')}.`, run: S => { S.lit = R - 1; }, try: { ask: `Every row has ${C}. Count on in ${C}s:<br>${on.map((x, i) => i >= on.length - 2 ? `[[${x}]]` : x).join(', ')}.`, hint: `Each row is ${C} more.` } });
      }
      const rows = `${R} row${R > 1 ? 's' : ''} of ${C}`;
      st.push({ say: (rw ? (R > 1 ? `${R} × ${C} = ${SP('a', A)}.<br>` : '') + `${rows} is ${SP('a', A)}.`
        : (R > 1 ? `${rows}.<br>${R} × ${C} = ${SP('a', A)}.<br>` : `1 row of ${C}.<br>`) + `The area is ${SP('a', A)} ${sq}.`) +
        E.end(R > 1 && R <= 6 ? `Check: ${Array(R).fill(C).join(' + ')} = ${A}.` : R > 1 ? `Check: ${C} rows of ${R} is ${A} too.` : `Check: count them, 1 to ${C}.`,
          rw ? `${rows} is ${B(A)}.` : `${rows} is ${B(A)} ${sq}.`, ''),
        run: S => { S.lit = R; S.rev.a = true; }, hi: `[data-r="${R - 1}"]` });
      const eq = rw ? done => `${E.g(R)}<span class="eq-w">row${R > 1 ? 's' : ''} of</span>${E.g(C)}<span class="eq-op">=</span>${E.a(A, done)}`
        : done => `<span class="eq-w">Area of</span>${E.g(side(C))}<span class="eq-w">by</span>${E.g(side(R))}<span class="eq-op">=</span>${E.a(A, done)}<span class="eq-w">${sq}</span>`;
      return { eq, steps: st, hint: 'Drag the round corner to make the rectangle. Tap squares to shade them.' };
    },
    // the walk the edge plan (round 2, Fable spec 12 Dec): the rectangle with its sides in yellow, a blue dot walks the
    // top and the side (orange, green), then the other 2 sides; the perimeter in blue at the end
    perPlan(S0, P, ans) {
      const t = String(P && P.text || ''), pr = perOf(t, P), C = S0.C, R = S0.R, Pm = 2 * (C + R);
      if (!S0.per || !pr || pr.C !== C || pr.R !== R) return null;                  // the picture is not the words' shape
      if (ans.length && !ans.includes(Pm)) return null;
      const sq = S0.per === 'sq', u = S0.unit || '', E = TK.EQ, B = E.b, SP = (c, x) => `<span class="dm-${c}">${x}</span>`, un = u ? ' ' + u : '';
      const st = [
        { say: 'Perimeter is the way around the shape.', run: S => { S.dm = 2; S.on = {}; S.col = {}; S.walk = 0; S.go = 0; S.rev.p = false; } },
        { say: `Walk the top: ${SP('o', C)}. Walk the side: ${SP('g', R)}.`, run: S => { S.walk = 2; S.go = 1; } },
        { say: sq ? `All 4 sides are the same: ${SP('y', C)}.` : `The other 2 sides are the same: ${SP('o', C)} and ${SP('g', R)}.`, run: S => { S.walk = 4; S.go = 1; } },
        { say: (sq ? `4 × ${C} = ${SP('a', Pm)}.` : `${C} + ${R} + ${C} + ${R} = ${SP('a', Pm)}.`) + ` The perimeter is ${SP('a', Pm + un)}.` +
            E.end(sq ? 'A square has 4 sides the same.' : 'A rectangle has 2 long sides and 2 short sides.', `The way around is ${B(Pm)}${un}.`, ''),
          run: S => { S.walk = 4; S.go = 0; S.rev.p = true; } },
      ];
      const eq = done => (sq ? `<span class="eq-w">4</span><span class="eq-op">×</span>${E.g(C)}`
        : [C, R, C, R].map(E.g).join('<span class="eq-op">+</span>')) + `<span class="eq-op">=</span>${E.a(Pm, done)}${u ? `<span class="eq-w">${u}</span>` : ''}`;
      return { eq, steps: st, hint: 'Tap squares to shade them. Count the edges around the outside.' };
    },
    fix(ctx) { const s = ctx.s; s.on = s.on || {}; s.tap = s.tap || 'one'; },
    // no readings: columns and rows are the steppers under the picture, the area is a "?" on the picture
    read: () => [],
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'step', k: 'c', label: 'Columns', val: s.C, html: ctx.shown('c') ? String(s.C) : '?', min: 1, max: 40, inc: () => this.size(ctx, s.C + 1, s.R), dec: () => this.size(ctx, s.C - 1, s.R) },
        { t: 'step', k: 'r', label: 'Rows', val: s.R, html: ctx.shown('r') ? String(s.R) : '?', min: 1, max: 30, inc: () => this.size(ctx, s.C, s.R + 1), dec: () => this.size(ctx, s.C, s.R - 1) },
        { t: 'seg', k: 'tap', label: 'A tap shades', val: s.tap, opt: true, opts: [['one', 'One square'], ['rect', 'A rectangle to it']], pick: v => { s.tap = v; } },
        { t: 'seg', k: 'style', label: 'Paper', val: s.style, opt: true, opts: [['sq', 'Squares'], ['dots', 'Dots']], pick: v => { s.style = v; } },
        { t: 'btn', k: 'all', label: 'Shade every square', ic: 'fill', opt: true, dis: N(s) === s.C * s.R, why: 'Every square is shaded', run: () => { for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) s.on[key(r, c)] = 1; } },
        { t: 'btn', k: 'clr', label: 'Clear the shading', ic: 'trash', opt: true, dis: !N(s), why: 'Nothing is shaded', run: () => { s.on = {}; s.col = {}; } },
      ];
    },
    size(ctx, C, R) {
      if (C < 1 || R < 1) { ctx.toast(C < 1 ? 'The grid needs at least 1 column' : 'The grid needs at least 1 row'); return false; }
      if (C > 40 || R > 30) { ctx.toast(C > 40 ? 'That is the most columns (40)' : 'That is the most rows (30)'); return false; }
      this.resize(ctx.s, C, R);
    },
    // what the model shows (tools_touch_test): the columns and rows on show, the area and the shaded squares once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      if (ctx.shown('c')) out.push(String(s.C)); if (ctx.shown('r')) out.push(String(s.R));
      if (s.D && ctx.mode === 'show' && window.AwsajArr) return window.AwsajArr.words1(ctx).flatMap(x => x.match(/\d+/g) || []);
      if (ctx.shown('a')) { out.push(String(s.C * s.R)); if (N(s)) out.push(String(N(s))); }
      return out;
    },
    // columns or rows that are the problem's answer become a "?" (worked out from the area); the area is a "?" already
    hideAnswer(cfg, A) {
      const c = num(cfg.cols != null ? cfg.cols : cfg.w, NaN), r = num(cfg.rows != null ? cfg.rows : cfg.h, NaN);
      if (!Number.isFinite(c) || !Number.isFinite(r) || A.hit(c * r)) return cfg;
      if (A.hit(c)) { cfg.cols = '?'; cfg.area = c * r; } else if (A.hit(r)) { cfg.rows = '?'; cfg.area = c * r; }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one row a step (a few rows a step in a tall grid), its squares lit, with the running count;
    // the last row gives the area
    steps(ctx) {
      // a perimeter problem: no area steps (tool audit grid_3 counted 50 squares for a perimeter of 30 cm)
      // round 2: nor on a shape that is not a rectangle (grid_area_2 counted 54 for a parallelogram), nor on a problem
      // whose words do not ask for squares, an area or rows (a factor question counted "24 squares" for 8)
      try { const t = String(probNow().text || '').trim(); if (/perimeter/i.test(t) || NONRECT.test(t) || (t && !/\barea\b|rows? of|squares?\b/i.test(t))) return [];
        // sides in the words ("6 cm 5 cm 7 cm") that are not this grid's columns and rows: not this picture's area
        const L = [...t.matchAll(new RegExp('(?<![\\d.])(\\d{1,2})\\s*' + UN + '\\b', 'gi'))].map(x => +x[1]);
        if (L.length && !(L.includes(ctx.s.C) && L.includes(ctx.s.R))) return []; } catch (e) { /* */ }
      const s = ctx.s, out = [], g = Math.max(1, Math.ceil(s.R / 9)), C = s.C, A = C * s.R;
      for (let r0 = 0; r0 < s.R; r0 += g) {
        const rs = Array.from({ length: Math.min(g, s.R - r0) }, (_, k) => r0 + k), was = r0 * C, now = was + rs.length * C, last = r0 + g >= s.R;
        const nm = rs.length === 1 ? `Row ${r0 + 1}: ${C}` : `Rows ${r0 + 1} to ${r0 + rs.length}: ${rs.length} × ${C} = ${rs.length * C}`;
        out.push({ say: `${nm}. ` + (r0 ? `${was} + ${rs.length * C} = ${now}.` : `So far: ${now}.`) + (last ? ` ${s.R} rows of ${C} = ${A} squares.` : ''),
          run: S => { S.rev.c = true; S.rev.r = true; if (last) S.rev.a = true; }, hi: rs.map(r => `[data-r="${r}"]`) });
      }
      return out;
    },
    resize(s, C, R) { s.C = C; s.R = R; [s.on, s.col].forEach(o => Object.keys(o).forEach(k => { const [r, c] = k.split('_').map(Number); if (r >= R || c >= C) delete o[k]; })); },
    note(ctx) { if ((ctx.s.dm || ctx.s.D) && ctx.mode === 'show') return ''; const s = ctx.s, n = N(s); return n && ctx.shown('a') ? `<span class="w2-big">${n} of ${s.C * s.R} squares shaded</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { cols: s.C, rows: s.R, shaded: N(s), style: s.style, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if ((ctx.s.D || ctx.tr) && window.AwsajArr && window.AwsajArr.draw(ctx, 'The shape')) return;
      if (ctx.s.dm && !(ctx.mode === 'show' && ctx.dplan)) { ctx.s.dm = 0; ctx.s.lit = 0; if (ctx.s.sh) { ctx.s.sh = null; } }      // Try it: the plain grid
      if (ctx.s.dm === 2) return this.drawPm(ctx);
      if (ctx.s.dm === 3) return this.drawSh(ctx);
      if (ctx.s.dm) return this.drawDm(ctx);
      const { s, v } = ctx, G = geo(s), q = G.q, sel = ctx.sel || {}, dots = s.style === 'dots';
      let g = '';
      for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) {
        const [x, y] = G.at(r, c), k = key(r, c), cc = s.col[k];
        g += `<rect class="gp-c${s.on[k] ? ' on' : ''}${dots ? ' dots' : ''}${sel.k === k ? ' hi' : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"${cc ? ` style="fill:${cc}"` : ''}/>`;
      }
      if (dots) for (let r = 0; r <= s.R; r++) for (let c = 0; c <= s.C; c++) { const [x, y] = G.at(r, c); g += `<circle class="gp-dot" cx="${x}" cy="${y}" r="${Math.max(3, q * 0.08)}"/>`; }
      else g += `<rect class="gp-edge" x="${P}" y="${P}" width="${s.C * q}" height="${s.R * q}"/>`;
      const [gx, gy] = G.at(s.R, s.C);
      g += `<g data-grip="1"><circle class="gp-grip" cx="${gx}" cy="${gy}" r="16"/><rect class="w2-hit" x="${gx - 28}" y="${gy - 28}" width="56" height="56" rx="28"/></g>`;
      // the area: a "?" to tap until shown
      const on = ctx.shown('a'), shN = (s.tiles || s.shd) && N(s), lab = shN ? 'Shaded' : s.tiles ? 'Area' : 'Squares', val = String(shN || s.C * s.R), bw = Math.max(110, val.length * 26 + 40);
      const [lx, ly] = G.side ? [G.gw + LW / 2 - 10, P + s.R * q / 2 - 50] : [G.gw / 2 - bw / 2 - 20, G.gh + 10];
      const box = (x, y) => `<g data-q="a"><rect class="${on ? 'abox' : 'qbox'}" x="${x}" y="${y}" width="${bw}" height="66" rx="12"/>${T(x + bw / 2, y + 35, on ? val : '?', 38, on ? 'atxt' : 'qtxt')}</g>`;
      g += G.side ? T(lx, ly + 16, lab, 32, 't-muted', 'middle', 700) + box(lx - bw / 2, ly + 40)
        : T(lx - 10, ly + 35, lab + ' =', 32, 't-muted', 'end', 700) + box(lx, ly + 2);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Grid ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    drawDm(ctx) {
      const { s, v } = ctx, G = geo(s), q = G.q, lit = s.lit || 0, u = s.unit, lab = n => u ? `${n} ${u}` : String(n);
      let g = '';
      for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) {
        const [x, y] = G.at(r, c);
        // "3 rows of 4 dots" / "counters": a round counter in each place (round 2), not a square
        if (s.ball) { const k = r < lit ? (r % 2 ? 'g' : 'o') : '';
          g += `<circle class="gp-c" data-r="${r}" data-c="${c}" cx="${x + q / 2}" cy="${y + q / 2}" r="${q * 0.36}" style="fill:${k ? `var(--dm-${k})` : '#fff'};stroke:${k ? `var(--dm-${k}b)` : '#8a96a3'};stroke-width:2.5"/>`; }
        else g += `<rect class="gp-c${r < lit ? (r % 2 ? ' rg' : ' ro') : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"/>`;
      }
      const f = G.f, DXf = G.dx;
      // the gaps between round counters: a red mark in each
      if (s.ball && s.gap) for (let r = 1; r < s.R; r++) for (let c = 1; c < s.C; c++) { const [x, y] = G.at(r, c); g += `<path class="gp-gap" d="M${x} ${y - q * 0.2}L${x + q * 0.2} ${y}L${x} ${y + q * 0.2}L${x - q * 0.2} ${y}z" fill="#c62828"/>`; }
      if (!s.ball || s.gap) g += `<rect class="gp-edge" x="${DXf}" y="${P}" width="${s.C * q}" height="${s.R * q}"/>`;
      const chip = (cx, cy, txt) => { const w = Math.max(64, String(txt).length * 19 + 30) * f, h = 50 * f; return `<rect class="gp-chip" x="${cx - w / 2}" y="${cy - h / 2}" width="${w}" height="${h}" rx="${10 * f}"/>` + T(cx, cy + 2, txt, 30 * f, 'gp-chipt', 'middle', 800); };
      const ch = s.ch == null ? 'rc' : s.ch;                                          // the sides still to count stay off the picture
      g += (/r/.test(ch) ? chip(DXf / 2 - 4, P + s.R * q / 2, lab(s.R)) : '') + (/c/.test(ch) ? chip(DXf + s.C * q / 2, P + s.R * q + 44 * f, lab(s.C)) : '');
      const nx = DXf + s.C * q + 34;
      if (!s.nn) for (let r = 0; r < lit; r++) g += T(nx, P + r * q + q / 2 + 2, String(s.C), Math.min(34 * f, q * 0.7), 'gp-n ' + (r % 2 ? 'g' : 'o'), 'start', 800);
      if (s.rev.a && s.R > 1) { const y = P + s.R * q + 10, val = String(s.C * s.R), bw = (val.length * 22 + 30) * f;
        g += `<line class="gp-sum" x1="${nx - 6}" y1="${y}" x2="${nx - 8 + bw}" y2="${y}"/><rect class="abox" x="${nx - 8}" y="${y + 8}" width="${bw}" height="${50 * f}" rx="10"/>` + T(nx - 8 + bw / 2, y + 8 + 25 * f + 2, val, 32 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    // walk the edge: light unit squares inside, the 4 edges (walked: thick orange top and bottom, green sides), a yellow
    // chip by each side (the far 2 once walked), the blue dot, and the perimeter in a blue box under it at the end
    cellsOf, lineOf,
    drawPm(ctx) {
      const { s, v } = ctx, G = geo(s), q = G.q, f = G.f, u = s.unit, lab = n => u ? `${n} ${u}` : String(n), walk = s.walk || 0;
      const { x0, y0, w, h } = G, x1 = x0 + w, y1 = y0 + h, cn = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
      let g = '';
      for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) { const [x, y] = G.at(r, c); g += `<rect class="gp-c" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"/>`; }
      for (let e = 0; e < 4; e++) {
        const [a, b] = [cn[e], cn[(e + 1) % 4]], on = e < walk, k = e % 2 ? 'g' : 'o';
        g += `<line data-e="${e}" x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" style="stroke:${on ? `var(--dm-${k}b)` : '#1d2733'};stroke-width:${on ? 9 * f : 4};stroke-linecap:round"/>`;
      }
      const chip = (cx, cy, txt) => { const cw = Math.max(64, String(txt).length * 19 + 30) * f, ch = 50 * f; return `<rect class="gp-chip" x="${cx - cw / 2}" y="${cy - ch / 2}" width="${cw}" height="${ch}" rx="${10 * f}"/>` + T(cx, cy + 2, txt, 30 * f, 'gp-chipt', 'middle', 800); };
      const sx = (chipW(s.R, u) / 2 + 20) * f;
      g += chip(x0 + w / 2, y0 - 42 * f, lab(s.C)) + chip(x1 + sx, y0 + h / 2, lab(s.R));
      if (walk >= 4) g += chip(x0 + w / 2, y1 + 42 * f, lab(s.C)) + chip(x0 - sx, y0 + h / 2, lab(s.R));
      // the dot: from the top left corner, round the walked edges (still, with reduce motion)
      const at = cn[walk % 4], rd = 13 * f;
      g += `<circle cx="${at[0]}" cy="${at[1]}" r="${rd}" style="fill:var(--dm-blue);stroke:#fff;stroke-width:3"/>`;
      if (s.rev.p) { const val = lab(2 * (s.C + s.R)), bw = (val.length * 22 + 36) * f, by = y1 + 84 * f;
        g += `<rect class="abox" x="${x0 + w / 2 - bw / 2}" y="${by}" width="${bw}" height="${56 * f}" rx="12" style="stroke:var(--dm-blue);stroke-width:3;fill:#fff"/>` + T(x0 + w / 2, by + 28 * f + 2, val, 34 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}: the way around">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    // a shape of squares: its cells (part 1 orange, part 2 green, shaded blue), the sides in yellow, the area under it
    drawSh(ctx) {
      const { s, v } = ctx, h = s.sh, q = clamp(Math.floor(Math.min(64, 900 / h.C, 560 / h.R)), 24, 64), lb = h.labs.length || h.ed, f = clamp(Math.max(h.R, h.C * 0.6) * q / 330, 1, 1.4), mx = (lb ? 120 : 20) * f, mt = (lb ? 62 : 16) * f, mb = (h.ed || h.labs.some(x => x[0] === 'b') ? 70 : 16) * f + (lb || h.curve || h.tot ? 70 * f : 0), W = h.C * q + 2 * mx, H = mt + h.R * q + mb;
      const X = c => mx + c * q, Y = r => mt + r * q; let g = '';
      if (h.paper) for (let r = 0; r < (h.gr || h.R); r++) for (let c = 0; c < h.C; c++) g += `<rect x="${X(c)}" y="${Y(r)}" width="${q}" height="${q}" fill="#fff" stroke="#c3ccd6" stroke-width="2"/>`;
      Object.keys(h.c).forEach(k => { const [r, c] = k.split('_').map(Number), p = CL[h.c[k]], v = h.half && h.half[k];
        if (v) { const x = X(c), y = Y(r), z = { a: `${x},${y} ${x},${y + q} ${x + q},${y + q}`, b: `${x + q},${y} ${x + q},${y + q} ${x},${y + q}`, c: `${x},${y + q} ${x},${y} ${x + q},${y}`, d: `${x + q},${y + q} ${x + q},${y} ${x},${y}` }[v]; g += `<polygon data-half="1" data-k="${k}" points="${z}" style="fill:${p[0]};stroke:${p[1]};stroke-width:2.5"/>`; return; }
        g += `<rect data-k="${k}" x="${X(c)}" y="${Y(r)}" width="${q}" height="${q}" style="fill:${p[0]};stroke:${p[1]};stroke-width:2"/>`; });
      if (h.tri) { const a = q * 1.7, z = h.tri === 1 ? 32 : 0, x0 = X(1.5) - a / 2, y0 = Y(1) - a / 2; g += `<polygon class="sh-t1" points="${x0 - z},${y0} ${x0 - z},${y0 + a} ${x0 + a - z},${y0 + a}" style="fill:${CL.o[0]};stroke:${CL.o[1]};stroke-width:4"/><polygon class="sh-t2" points="${x0 + z},${y0} ${x0 + a + z},${y0} ${x0 + a + z},${y0 + a}" style="fill:${CL.g[0]};stroke:${CL.g[1]};stroke-width:4"/>`; }
      (h.big || []).forEach(([x, y, z, p]) => { g += `<rect class="sh-big" x="${X(x)}" y="${Y(y)}" width="${z * q}" height="${z * q}" style="fill:${CL[p][0]};stroke:${CL[p][1]};stroke-width:3"/>`; });
      (h.dots || []).forEach(d => { g += `<circle class="sh-dot" cx="${X(d[0])}" cy="${Y(d[1])}" r="13" style="fill:none;stroke:#c62828;stroke-width:5"/>`; });
      // an outline: a curve on the paper (its squares colored inside it), or a shape with its sides walked
      if (h.curve) { const id = 'gpc' + (def._id = (def._id || 0) + 1), pt = p => p.map(z => `${X(z[0])},${Y(z[1])}`).join(' '); g += `<clipPath id="${id}">${h.curve.map(p => `<polygon points="${pt(p)}"/>`).join('')}</clipPath>` + h.curve.map(p => `<polygon points="${pt(p)}" fill="#e4eef8"/>`).join('') + `<g clip-path="url(#${id})">${Object.keys(h.cc).map(k => { const [r, c] = k.split('_').map(Number); return `<rect data-k="${k}" data-kn="${k}" x="${X(c)}" y="${Y(r)}" width="${q}" height="${q}" fill="${CL[h.cc[k]][0]}"/>`; }).join('')}</g>`;
        for (let r = 0; r <= (h.gr || h.R); r++) g += `<line x1="${X(0)}" x2="${X(h.C)}" y1="${Y(r)}" y2="${Y(r)}" stroke="#8a96a3" stroke-width="2"/>`; for (let c = 0; c <= h.C; c++) g += `<line x1="${X(c)}" x2="${X(c)}" y1="${Y(0)}" y2="${Y(h.gr || h.R)}" stroke="#8a96a3" stroke-width="2"/>`;
        g += h.curve.map(p => `<polygon points="${pt(p)}" fill="none" stroke="#1d2733" stroke-width="5" stroke-linejoin="round"/>`).join(''); }
      if (h.fillp) g += h.fillp.map(p => `<polygon points="${p.map(z => `${X(z[0])},${Y(z[1])}`).join(' ')}" fill="#eef2f6"/>`).join('') + (h.paper ? Array.from({ length: h.R + 1 }, (_, r) => `<line x1="${X(0)}" x2="${X(h.C)}" y1="${Y(r)}" y2="${Y(r)}" stroke="#c3ccd6" stroke-width="2"/>`).join('') + Array.from({ length: h.C + 1 }, (_, c) => `<line x1="${X(c)}" x2="${X(c)}" y1="${Y(0)}" y2="${Y(h.R)}" stroke="#c3ccd6" stroke-width="2"/>`).join('') : '');
      if (h.ed) { const ec = { o: 'var(--dm-ob)', g: 'var(--dm-gb)', n: '#1d2733' }; g += h.ed.map((e, i) => `<line${e.c === 'n' ? '' : ` data-ed="${i}"`} x1="${X(e.x1)}" y1="${Y(e.y1)}" x2="${X(e.x2)}" y2="${Y(e.y2)}" stroke="${ec[e.c]}" stroke-width="${e.c === 'n' ? 5 : 11}" stroke-linecap="round"/>`).join('') + h.ed.map((e, i) => { if (!e.t) return ''; const w = (e.t.length * 18 + (h.sm ? 12 : 20)) * f, z = 42 * f, d = ((e.ox ? w : z) / 2 + 11) * (h.sm && e.ox && Math.abs(e.y1 - e.y2) === 1 ? -1 : 1), cx = X((e.x1 + e.x2) / 2) + e.ox * d, cy = Y((e.y1 + e.y2) / 2) + e.oy * d, p = e.c === 'n' || e.y ? CL.y : CL[e.c]; return `<g data-en="${i}"><rect x="${cx - w / 2}" y="${cy - z / 2}" width="${w}" height="${z}" rx="9" style="fill:${p[0]};stroke:${p[1]};stroke-width:2.5"/>${T(cx, cy + 2, e.t, 29 * f, '', 'middle', 800)}</g>`; }).join(''); }
      Object.entries(h.num || {}).forEach(([k, n]) => { const [r, c] = k.split('_').map(Number), a = h.at && h.at[k]; if (a) { const fs = Math.max(20, Math.min(30, q * (0.3 + 0.24 * a[2]))); g += `<g data-kn="${k}" style="paint-order:stroke;stroke:#fff;stroke-width:5;stroke-linejoin:round">${T(X(a[0]), Y(a[1]) + 1, n, fs, '', 'middle', 800)}</g>`; return; } g += `<g data-kn="${k}">${T(X(c) + q / 2, Y(r) + q / 2 + 2, n, Math.min(32, q * 0.6), '', 'middle', 800)}</g>`; });
      (h.names || []).forEach(([x, y, tx, c], i) => { const w = tx.length * 19 + 24; g += `<g data-nm="${i}">${c ? `<rect class="abox" x="${X(x) - w / 2}" y="${Y(y) - 22}" width="${w}" height="44" rx="10"/>` : ''}${T(X(x), Y(y) + 2, tx, 34, c ? 'gp-ans' : '', 'middle', 800)}</g>`; });
      if (h.out) g += `<polygon points="${h.out.map(p => `${X(p[0])},${Y(p[1])}`).join(' ')}" fill="none" stroke="#1d2733" stroke-width="5" stroke-linejoin="round"/>`;
      if (h.cut) { const [x, y, w, z] = h.cut; g += `<path class="sh-cut" d="M${X(x)} ${Y(y)}h${w * q}v${z * q}h${-w * q}z" fill="none" stroke="var(--dm-gb)" stroke-width="4" stroke-dasharray="10 8"/>`; }
      (h.ln || []).forEach(l => { g += `<line class="sh-ln" x1="${X(l[0])}" y1="${Y(l[1])}" x2="${X(l[2])}" y2="${Y(l[3])}" stroke="#1d2733" stroke-width="7"/>`; });
      const lines = z => { const n = z.slice(4), fs = Math.min(n.length > 1 ? 30 : 44, z[2] * q / (Math.max(...n.map(x => x.length)) * 0.56)); return n.map((x, i) => { const cy = Y(z[1] + z[3] / 2) + (i - (n.length - 1) / 2) * fs * 1.15 + 2, w = x.length * fs * 0.56 + 10; return `<rect x="${X(z[0] + z[2] / 2) - w / 2}" y="${cy - fs * 0.58}" width="${w}" height="${fs * 1.1}" rx="6" fill="#fff" opacity=".85"/>` + T(X(z[0] + z[2] / 2), cy, x, fs, '', 'middle', 800); }).join(''); };
      (h.tags || []).forEach(z => { g += lines(z); });
      h.labs.forEach(([e, a, b, at, txt]) => { const w = (txt.length * 17 + 24) * f, z = 44 * f, m = (a + b) / 2, near = e === 'r' && at < h.C, cx = e === 't' || e === 'b' ? X(m) : X(at) + (e === 'l' ? -1 : 1) * (w / 2 + 10), cy = e === 't' ? Y(at) - z / 2 - 9 : e === 'b' ? Y(at) + z / 2 + 9 : near ? Y(a + (b - a) * 0.38) : Y(m);
        g += `<rect class="gp-chip" x="${cx - w / 2}" y="${cy - z / 2}" width="${w}" height="${z}" rx="9"/>` + T(cx, cy + 2, txt, 28 * f, 'gp-chipt', 'middle', 800); });
      if (h.tot) { const w = (h.tot.length * 17 + 36) * f, y = H - 62 * f; g += `<rect class="abox" x="${W / 2 - w / 2}" y="${y}" width="${w}" height="${54 * f}" rx="11"/>` + T(W / 2, y + 27 * f + 2, h.tot, 32 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Shape made of squares">${g}</svg>`;
      size(ctx, W, H);
    },
    setOn(s, k, val) { if (val) s.on[k] = 1; else { delete s.on[k]; delete s.col[k]; } },
    parts: '[data-r], [data-q]',
    partLabel: (ctx, el) => el.dataset.q ? (ctx.s.tiles ? 'The area' : 'How many squares') : `Row ${+el.dataset.r + 1}, column ${+el.dataset.c + 1}`,
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-r]'); return c ? 'q' + key(c.dataset.r, c.dataset.c) : null; },
    getCol: (ctx, id) => ctx.s.col[id.slice(1)] || null,
    setCol(ctx, id, c) { const k = id.slice(1), [r, cc] = k.split('_').map(Number); if (!(r < ctx.s.R && cc < ctx.s.C)) return; if (c) { ctx.s.col[k] = c; ctx.s.on[k] = 1; } else delete ctx.s.col[k]; },
    // a tap acts at once (no pop-up): shade or unshade the square (or a rectangle from the top left to it, as the gear says)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const a = el.closest && el.closest('[data-q]');
      if (a) { if (ctx.shown('a')) { s.all = false; s.rev.a = false; } else s.rev.a = true; return ctx.draw(); }
      const q = el.closest && el.closest('[data-r]');
      if (q) {
        const r = +q.dataset.r, c = +q.dataset.c, k = key(r, c);
        if (s.tap === 'rect') return ctx.act(() => { for (let i = 0; i < s.R; i++) for (let j = 0; j < s.C; j++) this.setOn(s, key(i, j), i <= r && j <= c ? 1 : 0); ctx.toast(`${c + 1} × ${r + 1} = ${(c + 1) * (r + 1)}`); });
        return ctx.act(() => this.setOn(s, k, !s.on[k]));
      }
      if (el.closest && el.closest('[data-grip]')) ctx.toast('Drag the round grip to make the grid bigger or smaller');
    },
    sizeAt(ctx, p) { const s = ctx.s, q = Q(s); return [clamp(Math.round((p[0] - P) / q), 1, 40), clamp(Math.round((p[1] - P) / q), 1, 30)]; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-grip]')) ? { grip: true } : null,
        over: (ref, p) => { const [c, r] = this.sizeAt(ctx, p); return { text: `${c} × ${r}`, go: true }; },
        drop: (ref, p) => { const [c, r] = this.sizeAt(ctx, p); if (c === ctx.s.C && r === ctx.s.R) return ctx.draw(); ctx.act(() => this.resize(ctx.s, c, r)); },
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-r]'); if (!u) return; const k = key(u.dataset.r, u.dataset.c), s = ctx.s;
          if (first) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = s.on[k] ? 0 : 1; }
          if (g.seen.has(k)) return; g.seen.add(k); this.setOn(s, k, g.val); ctx.draw();
        },
        noRing: () => true,
      });
    },
    cellC(ctx, r, c) { const G = geo(ctx.s), [x, y] = G.at(r, c); return P2S(ctx, x + G.q / 2, y + G.q / 2); },
    gripC(ctx) { const G = geo(ctx.s), [x, y] = G.at(ctx.s.R, ctx.s.C); return P2S(ctx, x, y); },
    help: [
      { demo: 'paint', say: 'Drag across the squares to shade them.', show: ctx => ({ pts: [def.cellC(ctx, 0, 0), def.cellC(ctx, 0, Math.min(3, ctx.s.C - 1))] }) },
      { demo: 'tap', say: 'Tap a square to shade it. Tap it again to unshade it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(1, ctx.s.R - 1), Math.min(2, ctx.s.C - 1))] }) },
      { demo: 'step', say: 'Use Columns and Rows − and + to change the size.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="c"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Or drag the round grip to make the grid bigger or smaller.', show: ctx => { const a = def.gripC(ctx); return { pts: [a, a && [a[0] + 60, a[1] + 40]] }; } },
      { demo: 'field', say: 'Tap the ? to see how many squares.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q="a"]')] }) },
    ],
    tips: ['Ask "How many squares? How did you count them?" before showing the area; rows of the same size lead to multiplication.',
      'In the gear, "A tap shades: A rectangle to it" builds a rectangle with one tap (tap the square in row 3, column 4 for 4 × 3).',
      'The gear has Dots paper for drawing shapes with the pen, Shade every square and Clear the shading.',
      'Columns and Rows under the picture change the size; so does the round grip.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0, 0); return R2S(ctx, x, y, G.q * Math.min(3, ctx.s.C), G.q); }, say: 'Tap or drag across squares to shade them.', side: 'below' },
      { at: ctx => { const a = def.gripC(ctx); return a && { left: a[0] - 20, top: a[1] - 20, right: a[0] + 20, bottom: a[1] + 20, width: 40, height: 40 }; }, say: 'Drag the grip to change the size.', side: 'below' },
      HELPBTN],
    geo,
  };
  if (window.AwsajTap) window.AwsajTap.wrap(def, null, c => c.key === 'areatiles');      // Try it: answers in words are choices (tk/shapes2d.js)
  TK.define(def);
})();
