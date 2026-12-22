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
    const I = { poly: [], rect: [], line: [], text: [], dot: 0, odd: 0 };
    const walk = (e, tx, ty, sc) => {
      const tr = e.getAttribute && e.getAttribute('transform') || '', t = tr.match(/translate\(\s*(-?[\d.]+)[ ,]*(-?[\d.]+)?/), k = tr.match(/scale\(\s*(-?[\d.]+)/); if (/rotate|matrix/.test(tr)) { if (e.tagName !== 'text') I.odd++; }
      if (t) { tx += sc * +t[1]; ty += sc * +(t[2] || 0); } if (k) sc *= +k[1];
      const A = n => parseFloat(e.getAttribute(n)) || 0, f = e.getAttribute('fill') || '', st = e.getAttribute('stroke') || '', T = (x, y) => [tx + sc * x, ty + sc * y];
      switch (e.tagName) {
        case 'svg': if (e !== svg) { const vb = (e.getAttribute('viewBox') || '').split(/[ ,]+/).map(Number); tx += sc * A('x'); ty += sc * A('y'); if (vb.length === 4 && vb[2] > 0 && A('width')) { sc *= Math.min(A('width') / vb[2], (A('height') || A('width') * vb[3] / vb[2]) / vb[3]); tx -= sc * vb[0]; ty -= sc * vb[1]; } } [...e.children].forEach(c => walk(c, tx, ty, sc)); break;
        case 'g': if (e.getAttribute('opacity') === '0') break; [...e.children].forEach(c => walk(c, tx, ty, sc)); break;
        case 'rect': { if (e.getAttribute('opacity') === '0' || e.getAttribute('fill-opacity') === '0' && !A('stroke-width')) break; const [x, y] = T(A('x'), A('y')); I.rect.push({ x, y, w: A('width') * sc, h: A('height') * sc, f, st, sw: A('stroke-width') }); break; }
        case 'polygon': case 'polyline': { const n = (e.getAttribute('points') || '').match(/-?[\d.]+/g) || [], v = []; for (let i = 0; i + 1 < n.length; i += 2) v.push(T(+n[i], +n[i + 1])); if (v.length > 2 && e.tagName === 'polygon') I.poly.push({ v, f, st }); break; }
        case 'path': { const d = e.getAttribute('d') || '', cur = /[CcQqAaSsTt]/.test(d); if (!cur && !/[hvlm]/.test(d.replace(/^m/, ''))) { d.split(/(?=M)/).forEach(s => { const v = []; let x = 0, y = 0; (s.match(/[MLHV][^MLHVZz]*/g) || []).forEach(q => { const n = (q.slice(1).match(/-?[\d.]+/g) || []).map(Number); if (q[0] === 'H') { x = n[0]; v.push(T(x, y)); } else if (q[0] === 'V') { y = n[0]; v.push(T(x, y)); } else for (let i = 0; i + 1 < n.length; i += 2) { x = n[i]; y = n[i + 1]; v.push(T(x, y)); } });
          if (v.length === 2) I.line.push({ a: v[0], b: v[1] }); else if (v.length > 2 && (/[Zz]/.test(s) || !blank(f))) I.poly.push({ v, f, st }); }); }
        else if (cur && /[Zz]\s*$/.test(d) && e.getTotalLength) { try { const L = e.getTotalLength(), v = []; for (let i = 0; i < 160; i++) { const p = e.getPointAtLength(L * i / 160); v.push(T(p.x, p.y)); } I.poly.push({ v, f, st, curve: true }); } catch (x) { I.odd++; } } else I.odd++; break; }
        case 'line': I.line.push({ a: T(A('x1'), A('y1')), b: T(A('x2'), A('y2')), sw: A('stroke-width') }); break;
        case 'text': { const [x, y] = T(A('x'), A('y')), z = A('font-size') * sc || 16, s = e.textContent.replace(/\s+/g, ' ').trim(); if (s) I.text.push({ x: x + (e.getAttribute('text-anchor') === 'end' ? -1 : e.getAttribute('text-anchor') === 'start' || !e.getAttribute('text-anchor') ? 1 : 0) * s.length * z * 0.28, y: y - z * 0.33, s }); break; }
        case 'circle': case 'ellipse': I.dot++; break;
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
  const PG = {}, dir = () => location.pathname.replace(/[^/]*$/, ''), getPg = (f, sync) => { const u = dir() + f; if (PG[u] != null || !/\/lessons\/[^/]+\/$/.test(dir())) return PG[u] || ''; try { const x = new XMLHttpRequest(); x.open('GET', u, !sync); x.onload = () => { PG[u] = x.status === 200 ? new DOMParser().parseFromString(x.responseText, 'text/html') : ''; }; x.onerror = () => { PG[u] = ''; }; x.send(); } catch (e) { PG[u] = ''; } return PG[u] || ''; };
  setTimeout(() => ['sheet.html', 'extra.html'].forEach(f => getPg(f)), 1500);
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
        { say: `The other 2 sides are the same.<br>${T - 2 * a} ÷ 2 = ${spn('a', fm(b))}.` + E.end(`Check: ${a} + ${fm(b)} + ${a} + ${fm(b)} = ${T}.`, 'Take away 2 sides. Then halve.'), D: D(pic(s, { el: el('o', 'a'), paint: '#fff', walk: 0 })), mv: [['in', 'el']] }]);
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
      const F = HF.F.length, H = HF.H.length, hv = H / 2; return mk('half', eqS('area', sq)(fm(A)), [...(F ? [{ say: `Count the whole squares: ${spn('o', F)}.`, D: D(pic(s, { gr: true, all: 'o', num: F })), mv: [['pop', 'nu', { gap: Math.min(260, 3000 / F) }]] }] : []), { say: `Count the half squares: ${spn('g', H)}.<br>2 halves make 1 whole, so ${H} halves make ${bb(fm(hv))}.`, D: D(pic(s, { gr: true, all: F ? 'o' : null, half: true })), mv: [['pop', 'hf', { gap: 380 }]] },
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
      return mk('para', eqS('area', sq)(fm(A)), [{ say: `The base is ${spn('o', fm(bs))}. The height is ${spn('g', fm(hg))}. The height goes straight up.`, D: D(pic(s, { gr: s.grid || undefined, el, hh })), mv: [['in', 'el'], ['draw', 'hh'], ['in', 'hl']] }, { say: 'Cut off the triangle at the end.', D: D(pic(s, { gr: s.grid || undefined, el, part: [{ v: tri, k: 'g' }] })), mv: [['in', 'pa']] }, { say: 'Move it to the other end. Now it is a rectangle.', D: D({ v: R, gr: s.grid || undefined, el: [null, { t: fm(hg), k: 'g' }, { t: fm(bs), k: 'o' }, null], part: [{ v: mv, k: 'g' }], mv: tri, box: R.concat([]) }), mv: [['slide', 'pa', { dx: dx > 0 ? -bs : bs, w: Math.abs(dx) }]] },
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
      return { C, R, on, style: 'sq', tap: 'one', tiles, rev, unit, per, sh: Array.isArray(cfg.cells) ? 1 : 0 };
    },
    // a set-up with no size ("Area of a 5 cm by 3 cm rectangle", "3 rows of 5", "9 × 3 =" on Area tiles): the problem's
    // own rectangle (tool audit grid_0 loaded a 6 by 4 grid and gave 24 for 15). Not for perimeter.
    // Round 2 (Fable spec 12 Dec): a perimeter question on one rectangle or square loads that rectangle from its words
    // (per: 'rect' | 'sq'), whatever size the set-up gives (grid_perimeter_0 loaded 9 by 9 for a 7 cm square).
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
    demo(ctx, P) {
      if (!ctx.start) return null; const q = this.demoOld(ctx, P), t = String(P && P.text || ''), one = oneShape(), no = /cut.?out|\bpond\b|corner/i.test(t) || /^\W*(?:false|no)\b/i.test(window.AwsajArr ? window.AwsajArr.words(P).at || '' : '');
      if (q && /perimeter/i.test(t)) { let b = null; try { b = POLY.plan(P); } catch (e) { b = null; } if (b && b.kind === 'perim') return b; }      // the bigger picture
      if (q && !no && (!shapesNow().length || one && one.s.rect && !(one.s.fl && one.s.fl.length > 1) && !/\bA \+ B|each part|split/i.test(t))) { q.steps.forEach((x, i) => { x.anim = c => this.moves(c, i); }); return q; }
      let pl = null; try { pl = POLY.plan(P); } catch (e) { pl = null; } if (pl) return pl;
      // a plain fact ("5 × 4 ="): rows of squares
      try { const A = window.AwsajArr, m = t.trim().match(/^\W*(\d+) × (\d+) =?\s*$/); if (A && m && +m[1] <= 10 && +m[2] <= 12) { const G = A.goal(P, +m[1], +m[2], m[1] * m[2]); return G ? A.plan(G, { look: 'tiles' }) : null; } } catch (e) { /* no plan */ } return null;
    },
    // the moves of the two older plans: the squares of the new rows come in, the sides are walked
    moves(ctx, i) {
      const M = window.AwsajMotion, svg = ctx.svg(), s = ctx.s; if (!M || !svg) return null; const q = M.seq(svg), all = k => [...svg.querySelectorAll(k)], W = ctx._gpW = ctx._gpW || {}; W[i] = s.dm === 2 ? s.walk : s.lit; const was = i ? W[i - 1] || 0 : 0;
      if (s.dm === 2) { const e = all('[data-e]').filter(x => +x.dataset.e >= was && +x.dataset.e < s.walk); if (i === 0) q.draw(all('[data-e]'), { gap: 300 }); else if (e.length) q.draw(e, { gap: 700 }); else q.fade(all('.abox, .gp-ans')); return q.play(); }
      if (i === 0) { q.appear(all('.gp-chip'), { gap: 300 }); return q.play(); }
      for (let r = was; r < (s.lit || 0); r++) { const e = all(`[data-r="${r}"]`); q.light(e); q.appear(e, { gap: Math.min(160, 1100 / e.length), with: true }); }
      const a = all('.abox, .gp-ans'); if (a.length) q.fade(a); return q.play();
    },
    demoOld(ctx, P) {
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
        : `The rectangle is ${SP('y', C)} squares long and ${SP('y', R)} squares wide.`, run: S => { S.dm = 1; S.on = {}; S.col = {}; S.lit = 0; S.rev.a = false; S.ball = nm === 'dots' || nm === 'counters' ? 1 : 0; } });
      const row = r => ({ say: r === 0 ? `Count the first row: ${SP('o', C)}${each}.` : `${r * C}, then ${SP(col(r), C)} more: ${(r + 1) * C}.`, run: S => { S.lit = r + 1; }, hi: `[data-r="${r}"]` });
      if (R <= 5) for (let r = 0; r < R - 1; r++) st.push(row(r));
      else {
        st.push(row(0), row(1));
        const on = []; for (let r = 1; r < R; r++) on.push(r * C);
        st.push({ say: `Every row has ${C}. Count on in ${C}s:<br>${on.join(', ')}.`, run: S => { S.lit = R - 1; } });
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
      if (ctx.s.D && window.AwsajArr && window.AwsajArr.draw(ctx, 'The shape')) return;
      if (ctx.s.dm && !(ctx.mode === 'show' && ctx.dplan)) { ctx.s.dm = 0; ctx.s.lit = 0; }      // Try it: the plain grid
      if (ctx.s.dm === 2) return this.drawPm(ctx);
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
      const on = ctx.shown('a'), lab = s.tiles ? 'Area' : 'Squares', val = String(s.sh ? N(s) : s.C * s.R), bw = Math.max(110, val.length * 26 + 40);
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
      if (!s.ball) g += `<rect class="gp-edge" x="${DXf}" y="${P}" width="${s.C * q}" height="${s.R * q}"/>`;
      const chip = (cx, cy, txt) => { const w = Math.max(64, String(txt).length * 19 + 30) * f, h = 50 * f; return `<rect class="gp-chip" x="${cx - w / 2}" y="${cy - h / 2}" width="${w}" height="${h}" rx="${10 * f}"/>` + T(cx, cy + 2, txt, 30 * f, 'gp-chipt', 'middle', 800); };
      g += chip(DXf / 2 - 4, P + s.R * q / 2, lab(s.R)) + chip(DXf + s.C * q / 2, P + s.R * q + 44 * f, lab(s.C));
      const nx = DXf + s.C * q + 34;
      for (let r = 0; r < lit; r++) g += T(nx, P + r * q + q / 2 + 2, String(s.C), Math.min(34 * f, q * 0.7), 'gp-n ' + (r % 2 ? 'g' : 'o'), 'start', 800);
      if (s.rev.a && s.R > 1) { const y = P + s.R * q + 10, val = String(s.C * s.R), bw = (val.length * 22 + 30) * f;
        g += `<line class="gp-sum" x1="${nx - 6}" y1="${y}" x2="${nx - 8 + bw}" y2="${y}"/><rect class="abox" x="${nx - 8}" y="${y + 8}" width="${bw}" height="${50 * f}" rx="10"/>` + T(nx - 8 + bw / 2, y + 8 + 25 * f + 2, val, 32 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    // walk the edge: light unit squares inside, the 4 edges (walked: thick orange top and bottom, green sides), a yellow
    // chip by each side (the far 2 once walked), the blue dot, and the perimeter in a blue box under it at the end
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
  TK.define(def);
})();
