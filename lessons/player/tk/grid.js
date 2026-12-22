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
    t = String(t || '');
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
      const area = /area|how many squares|count the squares/.test(low);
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
      const small = per.length <= 6, st = [{ say: `${sq === 'squares' ? 'Area is how many squares cover the shape.' : `Each square is 1 ${sq.replace(/units$/, 'unit')}.`}<br>Count row by row.`, run: S => mk(S, 0) }];
      st.push({ say: small ? rw(0, cut) : `Count the first rows: ${upTo(cut)} so far.`, run: S => mk(S, upTo(cut)), mo: mo(0, upTo(cut)) }); if (cut < per.length) st.push({ say: small ? rw(cut, per.length) : `Count the rest. The last number is ${n}.`, run: S => mk(S, n), mo: mo(upTo(cut), n) });
      if (H.length) st.push({ say: `There are ${n} whole squares and ${sp('y', H.length)} half squares.<br>2 half squares make 1 whole square.`, run: S => mk(S, n), mo: (q, svg) => q.ring(svg.querySelectorAll('[data-half]'), { gap: 700 }) });
      const box = cl ? +cl[1] * +cl[2] : 0;
      st.push({ say: (H.length ? `${n} + ${H.length / 2} = ${sp('a', T0)}.` : `${per.join(' + ')} = ${sp('a', T0)}.`) + ` The area is ${sp('a', `${T0} ${sq}`)}.${cl ? ` It is not ${cl[3]}. ${sp('a', I.tf ? 'True' : 'False')}.` : ''}` + E.end(cl ? `It is not a whole rectangle. ${box - T0} squares are missing.` : H.length ? 'Put 2 halves together to make 1 square.' : 'We count each square one time.', `The area is ${E.b(T0)} ${sq}.`, ''), run: S => mk(S, n, { tot: `${T0} ${sq}` }), mo: (q, svg) => q.fade(svg.querySelectorAll('.abox, .gp-ans')) });
      return { kind: 'count', steps: st, eq: d => cl ? `<span class="eq-w">Is the area ${cl[3]}?</span>${E.a(I.tf ? 'True' : 'False', d)}` : `<span class="eq-w">Area</span><span class="eq-op">=</span>${E.a(`${T0} ${sq}`, d)}` };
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
  function tilePlan(P, S0) {
    const SM = window.AwsajSM; if (!SM) return null;
    const I = SM.info(P), glue = x => String(x).replace(/\b(cm|mm|km|m|in|ft|yd)(?=[\dA-Z])/g, '$1 '), ttl = String(P.title != null ? P.title : (window.LESSON || {}).title || ''), t0 = glue(I.text).trim(), t = (ttl && t0.startsWith(ttl) ? t0.slice(ttl.length) : t0).trim(), low = SM.lower(t), E = TK.EQ, all = [I.answer].concat(I.how).join(' ; '), nA = [I.answer].concat(I.exact ? [] : I.how).flatMap(x => TK.numsIn(x).concat(I.exact ? [] : TK.numsIn(String(x).replace(/(\d)\.(\d)/g, '$1. $2')))); // the how-to lines are run together: "5 + 2.14 cm"
    const ok = v => SM.agrees(I, v) || nA.includes(v), w0 = 'cm|mm|km|m|in|ft|yd|feet|units?', lens = [...t.matchAll(new RegExp(`(?<![\\d.,])(\\d{1,2})\\s*(${w0})\\b(?!²)`, 'gi'))].map(m => [+m[1], m[2].toLowerCase()]);
    const u = lens.length && new Set(lens.map(x => x[1])).size === 1 ? lens[0][1].replace(/^unit$/, 'units') : '', who = I.claim ? I.claim.who : '', fits = (C, R) => C >= 1 && R >= 1 && C <= 20 && R <= 12;
    let m;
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
      if (sp && sp < C) for (let r = 0; r < R; r++) for (let c = 0; c < sp; c++) on[key(r, c)] = 1;
      const rev = {}; if (!cq) rev.c = true; if (!rq) rev.r = true; if ((cq || rq) && Number.isFinite(ar)) rev.a = true;
      const unit = typeof cfg.unit === 'string' && /^(cm|mm|km|m|in|ft|yd|units)$/.test(cfg.unit) ? cfg.unit : '';
      const per = cfg.per === 'sq' || cfg.per === 'rect' ? cfg.per : '';
      let cells = null; if (tiles) { let t = typeof cfg.cells === 'string' ? cfg.cells : ''; if (!t) try { t = cellsOf(TK.probEl()); } catch (e) { /* the set-up as written */ } cells = parseCells(t); }
      if (cells) { const pl = place(cells); if (pl.C <= 40 && Number.isInteger(pl.R)) { C = Math.max(C, pl.C); R = Math.max(R, pl.R); if (cells.length > 1 || !isRect(cells[0])) pl.at.forEach(a => a.L.forEach(x => { if (/\d/.test(x[1])) on[x[0]] = 1; })); } }
      return { C, R, on, cells, style: 'sq', tap: 'one', tiles, rev, unit, per };
    },
    // a set-up with no size ("Area of a 5 cm by 3 cm rectangle", "3 rows of 5", "9 × 3 =" on Area tiles): the problem's
    // own rectangle (tool audit grid_0 loaded a 6 by 4 grid and gave 24 for 15). Not for perimeter.
    // Round 2 (Fable spec 12 Dec): a perimeter question on one rectangle or square loads that rectangle from its words
    // (per: 'rect' | 'sq'), whatever size the set-up gives (grid_perimeter_0 loaded 9 by 9 for a 7 cm square).
    fromProb(c, P) {
      const t = String(P && P.text || '');
      if (/perimeter/i.test(t)) {
        const pr = perOf(t, P); if (!pr) return null;
        ['area', 'total', 'split', 'w', 'h'].forEach(x => { delete c[x]; });
        return Object.assign(c, { cols: pr.C, rows: pr.R, unit: pr.u, per: pr.sq ? 'sq' : 'rect' });
      }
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
      if (!ctx.start) return null; const S0 = JSON.parse(ctx.start), SM = window.AwsajSM; if (!S0.tiles || !SM) return this.demoRect(ctx, P);
      const own = / says .*right\?|(true or false|true false)/i.test(P && P.text || '') ? null : this.demoRect(ctx, P), D = own || tilePlan(P, S0); if (!D) return null;
      if (own && !S0.per) { let was = 0; own.steps.forEach(x => { const X = JSON.parse(ctx.start), a = was; own.steps.slice(0, own.steps.indexOf(x) + 1).forEach(y => y.run(X)); const b = X.lit; if (b > a) x.mo = rowMo(a, b); was = b; }); }
      const d = SM.demo(ctx, Object.assign({ kind: S0.per ? 'perimeter' : 'area' }, D)); return d && Object.assign(d, { hidden: true });
    },
    demoRect(ctx, P) {
      if (!ctx.start) return null;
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
    note(ctx) { if (ctx.s.dm && ctx.mode === 'show') return ''; const s = ctx.s, n = N(s); return n && ctx.shown('a') ? `<span class="w2-big">${n} of ${s.C * s.R} squares shaded</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { cols: s.C, rows: s.R, shaded: N(s), style: s.style, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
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
      const on = ctx.shown('a'), shN = s.tiles && N(s), lab = shN ? 'Shaded' : s.tiles ? 'Area' : 'Squares', val = String(shN || s.C * s.R), bw = Math.max(110, val.length * 26 + 40);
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
      const ch = s.ch == null ? 'rc' : s.ch;                                          // the sides still to count stay off the picture
      g += (/r/.test(ch) ? chip(DXf / 2 - 4, P + s.R * q / 2, lab(s.R)) : '') + (/c/.test(ch) ? chip(DXf + s.C * q / 2, P + s.R * q + 44 * f, lab(s.C)) : '');
      const nx = DXf + s.C * q + 34;
      for (let r = 0; r < lit; r++) g += T(nx, P + r * q + q / 2 + 2, String(s.C), Math.min(34 * f, q * 0.7), 'gp-n ' + (r % 2 ? 'g' : 'o'), 'start', 800);
      if (s.rev.a && s.R > 1) { const y = P + s.R * q + 10, val = String(s.C * s.R), bw = (val.length * 22 + 30) * f;
        g += `<line class="gp-sum" x1="${nx - 6}" y1="${y}" x2="${nx - 8 + bw}" y2="${y}"/><rect class="abox" x="${nx - 8}" y="${y + 8}" width="${bw}" height="${50 * f}" rx="10"/>` + T(nx - 8 + bw / 2, y + 8 + 25 * f + 2, val, 32 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    // walk the edge: light unit squares inside, the 4 edges (walked: thick orange top and bottom, green sides), a yellow
    // chip by each side (the far 2 once walked), the blue dot, and the perimeter in a blue box under it at the end
    cellsOf,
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
      const rm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, at = cn[walk % 4], rd = 13 * f;
      const from = walk === 2 ? 0 : 2, path = [0, 1, 2].map(k => cn[(from + k) % 4]);
      const mv = s.go && !rm && walk ? `<animateMotion dur="1.6s" fill="freeze" path="M${path.map(p => `${p[0] - at[0]},${p[1] - at[1]}`).join(' L')}"/>` : '';
      g += `<circle cx="${at[0]}" cy="${at[1]}" r="${rd}" style="fill:var(--dm-blue);stroke:#fff;stroke-width:3">${mv}</circle>`;
      if (s.rev.p) { const val = lab(2 * (s.C + s.R)), bw = (val.length * 22 + 36) * f, by = y1 + 84 * f;
        g += `<rect class="abox" x="${x0 + w / 2 - bw / 2}" y="${by}" width="${bw}" height="${56 * f}" rx="12" style="stroke:var(--dm-blue);stroke-width:3;fill:#fff"/>` + T(x0 + w / 2, by + 28 * f + 2, val, 34 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}: the way around">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    // a shape of squares: its cells (part 1 orange, part 2 green, shaded blue), the sides in yellow, the area under it
    drawSh(ctx) {
      const { s, v } = ctx, h = s.sh, q = clamp(Math.floor(Math.min(64, 900 / h.C, 560 / h.R)), 24, 64), lb = h.labs.length, f = clamp(Math.max(h.R, h.C * 0.6) * q / 330, 1, 1.4), mx = (lb ? 120 : 20) * f, mt = (lb ? 62 : 16) * f, mb = (h.labs.some(x => x[0] === 'b') ? 70 : 16) * f + (lb ? 70 * f : 0), W = h.C * q + 2 * mx, H = mt + h.R * q + mb;
      const X = c => mx + c * q, Y = r => mt + r * q; let g = '';
      if (h.paper) for (let r = 0; r < h.R; r++) for (let c = 0; c < h.C; c++) g += `<rect x="${X(c)}" y="${Y(r)}" width="${q}" height="${q}" fill="#fff" stroke="#c3ccd6" stroke-width="2"/>`;
      Object.keys(h.c).forEach(k => { const [r, c] = k.split('_').map(Number), p = CL[h.c[k]], v = h.half && h.half[k];
        if (v) { const x = X(c), y = Y(r), z = { a: `${x},${y} ${x},${y + q} ${x + q},${y + q}`, b: `${x + q},${y} ${x + q},${y + q} ${x},${y + q}`, c: `${x},${y + q} ${x},${y} ${x + q},${y}`, d: `${x + q},${y + q} ${x + q},${y} ${x},${y}` }[v]; g += `<polygon data-half="1" data-k="${k}" points="${z}" style="fill:${p[0]};stroke:${p[1]};stroke-width:2.5"/>`; return; }
        g += `<rect data-k="${k}" x="${X(c)}" y="${Y(r)}" width="${q}" height="${q}" style="fill:${p[0]};stroke:${p[1]};stroke-width:2"/>`; });
      Object.entries(h.num || {}).forEach(([k, n]) => { const [r, c] = k.split('_').map(Number); g += `<g data-kn="${k}">${T(X(c) + q / 2, Y(r) + q / 2 + 2, n, Math.min(32, q * 0.6), '', 'middle', 800)}</g>`; });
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
  TK.define(def);
})();
