/* The shape, solid and fraction tools show the slide's own shapes (audit #47: young students match by color). Part of tk/slidecolors.js,
   for tools that draw shapes instead of counters:
     1. Flat shapes (SHAPE). Each shape of the tool finds its shape on the slide (its letter, kind, size, place) and takes that color,
        also white when the slide only draws an outline. Marks on it (counted sides, right angles) keep their colors, with a light edge.
     2. Fractions (PART). The shaded parts take the slide's shading color; so do the numbers and boxes that belong to them.
     3. Solids (SOLID). A cube, a cone ... takes the color of the slide's one, darker at the side.
     4. fit(L): the shapes a tool is going to draw (planFor in tk/shapes2d.js) come in the slide's order, with the slide's own outline
        (a turned square, a thin triangle, an arrow with 6 sides).
   It hangs on AwsajSlide.learn / paint / words, so tk.js calls it like the other tools' colors. No match = the tool keeps its colors. */
(function () {
  'use strict';
  const S = window.AwsajSlide; if (!S || window.AwsajSlideShapes) return;
  const SHAPE = /^(shapes2d|patternblocks|paperfold|geoboard|shapehunt|shapepicture|tangram|symmetry|walkedge|grid|quadgrid|areamodel)$/, PART = /^(fractionbar|fractionstrips|fractioncircles|partition|fractionlines|mixedfrac|fracamount|decimalgrid|piegraph)$/, SOLID = /^(shapes3d|shapehunt|volume)$/;
  const INK = '#1d2733', Q = 'rect,circle,ellipse,polygon,path';
  /* ---------------- colors */
  const hex = c => { let m; if (!c || c === 'none') return ''; if ((m = /^#([0-9a-f]{3})$/i.exec(c))) return '#' + [...m[1]].map(x => x + x).join('').toLowerCase(); if (/^#[0-9a-f]{6}$/i.test(c)) return c.toLowerCase();
    if ((m = /^rgba?\(([\d.]+)[, ]+([\d.]+)[, ]+([\d.]+)(?:[, /]+([\d.]+))?/.exec(c))) return m[4] != null && +m[4] < .3 ? '' : '#' + [1, 2, 3].map(i => Math.round(+m[i]).toString(16).padStart(2, '0')).join(''); return ''; };
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), out = a => '#' + a.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
  const light = h => { const [r, g, b] = rgb(h); return (r * .299 + g * .587 + b * .114) / 255; }, tint = (h, k) => out(rgb(h).map(v => v + (255 - v) * k)), dim = (h, k) => out(rgb(h).map(v => v * k));
  const hsl = h => { const [r, g, b] = rgb(h).map(v => v / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn, L = (mx + mn) / 2; return [d ? 60 * (mx === r ? ((g - b) / d + 6) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4) : 0, d ? d / (1 - Math.abs(2 * L - 1)) : 0, L, d]; };
  const mk = (H, s, L) => { const a = s * Math.min(L, 1 - L), f = n => { const k = (n + H / 30) % 12; return 255 * (L - a * Math.max(-1, Math.min(k - 3, 9 - k, 1))); }; return out([f(0), f(8), f(4)]); };
  const strong = (h, l) => { if (light(h) <= l || !tinted(h)) return h; let [H, s, L] = hsl(h), c = h; s = Math.max(s, .6); while (light(c) > l && L > .05) c = mk(H, s, L -= .03); return c; };      // the same color, dark enough for a line or a number
  const tinted = h => { if (!h) return false; const [, , L, d] = hsl(h); return d >= .045 && L < .965 && L > .14; };
  // the kit's two part colors, in all their shades: o orange, g green
  const fam = h => { if (!h) return ''; const [H, s, L, d] = hsl(h); return d < .09 || s < .25 || L > .955 ? '' : H >= 17 && H < 43 ? 'o' : H >= 88 && H < 172 ? 'g' : ''; };
  // a color's word, pale ones too ('light blue' for a tint next to its own color)
  const word = h => { const [H, , L] = hsl(h); return !tinted(h) ? 'white' : S.name(h) || (H < 14 || H >= 335 ? 'pink' : H < 42 ? 'orange' : H < 68 ? 'yellow' : H < 172 ? 'green' : H < 252 ? 'blue' : L > .8 && H > 295 ? 'pink' : 'purple'); };
  /* ---------------- shapes in a picture */
  const near = (a, b, e) => Math.abs(a - b) <= e;
  // the corners of an element on the screen, or null when a side is curved
  function corners(e) {
    const t = e.tagName, m = e.getScreenCTM(); if (!m) return null; let P = null;
    if (t === 'rect') { const x = +e.getAttribute('x') || 0, y = +e.getAttribute('y') || 0, w = +e.getAttribute('width'), h = +e.getAttribute('height'); P = [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]; }
    else if (t === 'polygon') { const n = (e.getAttribute('points') || '').match(/-?[\d.]+(?:e-?\d+)?/g) || []; P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([+n[i], +n[i + 1]]); }
    else if (t === 'path') { const d = e.getAttribute('d') || ''; if (/[acqstACQST]/.test(d) || (d.match(/m/gi) || []).length > 1) return null; let x = 0, y = 0; P = []; (d.match(/[a-z][^a-z]*/gi) || []).forEach(s => { const k = s[0], n = (s.slice(1).match(/-?[\d.]+(?:e-?\d+)?/g) || []).map(Number), r = k === k.toLowerCase(); if (/z/i.test(k)) return;
      if (/h/i.test(k)) n.forEach(v => { x = r ? x + v : v; P.push([x, y]); }); else if (/v/i.test(k)) n.forEach(v => { y = r ? y + v : v; P.push([x, y]); }); else for (let i = 0; i + 1 < n.length; i += 2) { x = r ? x + n[i] : n[i]; y = r ? y + n[i + 1] : n[i + 1]; P.push([x, y]); } }); }
    if (!P || P.length < 3 || P.length > 26) return null;
    P = P.map(([x, y]) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]);
    // the same corner twice, or a point in the middle of a side, is no corner
    for (let i = 0; i < P.length && P.length > 2;) { const a = P[(i + P.length - 1) % P.length], b = P[i], c = P[(i + 1) % P.length], u = [b[0] - a[0], b[1] - a[1]], v = [c[0] - b[0], c[1] - b[1]], l = Math.hypot(...u), k = Math.hypot(...v); if (l < .8 || k < .8 || Math.abs(u[0] * v[1] - u[1] * v[0]) / (l * k) < .03 && u[0] * v[0] + u[1] * v[1] > 0) P.splice(i, 1); else i++; }
    return P.length > 2 ? P : null;
  }
  function kindOf(P) {
    const n = P.length; if (n !== 4) return n + 'c'; const s = P.map((p, i) => [P[(i + 1) % 4][0] - p[0], P[(i + 1) % 4][1] - p[1]]), l = s.map(v => Math.hypot(...v)), mx = Math.max(...l);
    const right = s.filter((v, i) => { const w = s[(i + 1) % 4]; return Math.abs(v[0] * w[0] + v[1] * w[1]) / (l[i] * l[(i + 1) % 4]) < .05; }).length, eq = l.every(v => near(v, l[0], mx * .045)), par = [0, 1].filter(i => Math.abs(s[i][0] * s[i + 2][1] - s[i][1] * s[i + 2][0]) / (l[i] * l[i + 2]) < .06).length;
    return right === 4 ? (eq ? 'square' : 'rectangle') : eq ? 'rhombus' : par === 2 ? 'parallelogram' : par ? 'trapezoid' : near(l[0], l[1], mx * .05) && near(l[2], l[3], mx * .05) || near(l[1], l[2], mx * .05) && near(l[3], l[0], mx * .05) ? 'kite' : '4c';
  }
  // the closed shapes of a picture: [{ e, c color ('' = only an outline), k kind, P corners, x, y, w, h, lt letter }]. tool: a tool's picture, not the slide's
  function shapes(svg, tool) {
    const V = svg.getBoundingClientRect(), A = V.width * V.height; if (!A) return []; let L = [];
    const E = [...svg.querySelectorAll(Q)]; if (E.length > (tool ? 700 : 1500)) return [];
    E.forEach(e => {
      if (e.closest('defs, clipPath, mask, pattern, symbol, marker, [data-tt], [data-ring], .pw-c, .sh-handle')) return; const st = getComputedStyle(e), f0 = e._ssf || hex(st.fill), sk = hex(st.stroke); if (!f0 && (tool || !sk || st.strokeDasharray !== 'none')) return;
      if (f0 && light(f0) > .93 && st.strokeDasharray !== 'none') return;      // an empty place, to be filled
      if (e.tagName === 'rect' && +e.getAttribute('rx') > (tool ? 5 : 4)) return;
      const b = e.getBoundingClientRect(), w = b.width, h = b.height; if (w * h < A * .0011 || Math.min(w, h) < Math.max(w, h) * .06 || w * h < 30) return; const o = e.closest('[opacity]'); if (!tool && o && +o.getAttribute('opacity') < .3) return;
      let P = corners(e), k; if (P) k = kindOf(P); else { if (e.tagName === 'path' && !/z\s*$/i.test(e.getAttribute('d') || '') && !f0) return; if (e.tagName === 'path' && (e.getAttribute('d').match(/m/gi) || []).length > 1) return; k = e.tagName === 'path' ? 'curve' : Math.max(w, h) / Math.min(w, h) < 1.12 ? 'circle' : 'oval'; }
      const t = { e, c: f0 === '#ffffff' ? '' : f0, sk, k, P, x: b.left, y: b.top, w, h, r: b.right, b: b.bottom, cx: b.left + w / 2, cy: b.top + h / 2, a: w * h };
      // the same outline drawn once more on top
      const d = L.find(q => near(q.x, t.x, 2) && near(q.y, t.y, 2) && near(q.w, w, 3) && near(q.h, h, 3)); if (d) { if (t.c) Object.assign(d, t, { sk: sk || d.sk }); return; } L.push(t);
    });
    const mx = Math.max(0, ...L.map(t => t.a)), T = [...svg.querySelectorAll('text')].map(t => { const b = t.getBoundingClientRect(); return { t: t.textContent.trim(), x: b.left + b.width / 2, y: b.top + b.height / 2, h: b.height }; }).filter(t => t.t);
    L = L.filter(t => t.a > mx * (tool ? .02 : .005) && !(t.c && t.c !== '#ffffff' && light(t.c) < .2 && !S.name(t.c)));
    // a number in its circle or box is not a shape of the problem
    if (!tool && L.some(t => tinted(t.c))) L = L.filter(t => t.c || t.P || !(S.name(t.sk) || T.some(q => near(q.x, t.cx, 6) && near(q.y, t.cy, 8) && q.h > t.h * .4)));
    if (tool) L = L.filter(t => !((t.sk === '#1857b8' && t.e.tagName !== 'polygon' ? !t.c || t.k === 'curve' : t.a < mx * .14 && /^(circle|square|rectangle|curve)$/.test(t.k)) && T.some(q => near(q.x, t.cx, 6) && near(q.y, t.cy, 6) && q.h > t.h * .5)));
    // a frame, a card or a hoop round other shapes; a whole that is cut into parts
    const inn = (q, t) => q !== t && q.x >= t.x - 2 && q.y >= t.y - 2 && q.r <= t.r + 2 && q.b <= t.b + 2 && q.a < t.a * .93;
    L.forEach(t => { const I = L.filter(q => inn(q, t)); t.box = I.length && !(t.k === 'curve' && tinted(t.c) && light(t.c) < .93) && (!tinted(t.c) || I.length > 1 && I.reduce((a, q) => a + q.a, 0) > t.a * .6 || I.some(q => q.a > t.a * .1) && light(t.c) > .9); });
    L = L.filter(t => !t.box);
    const AB = T.filter(t => /^[A-H]$/.test(t.t)); if (AB.length > 1) L.forEach(t => { const q = AB.map(z => ({ z, d: Math.hypot(z.x - t.cx, z.y - t.cy) })).sort((a, b) => a.d - b.d)[0]; if (q.d < Math.max(t.w, t.h) * .55 + 50 && !L.some(o => o !== t && Math.hypot(q.z.x - o.cx, q.z.y - o.cy) < q.d - 1)) t.lt = q.z.t; });
    return L;
  }
  /* ---------------- solids on the slide: touching faces of one color, lighter and darker (lessons/_kit/defs/_g1_shapes.py draws them) */
  function solids(svg) {
    const V = svg.getBoundingClientRect(); if (!V.width) return []; const E = [...svg.querySelectorAll(Q)].filter(e => !e.closest('defs, clipPath')); if (E.length > 700) return []; const G = [];
    E.forEach(e => { const st = getComputedStyle(e), c = e._ssf || hex(st.fill), n = c && word(c), b = e.getBoundingClientRect(), a = b.width * b.height; if (!tinted(c) || light(c) > .93 || a < V.width * V.height * .0002) return; const t = { e, c, n, a, x: b.left, y: b.top, r: b.right, b: b.bottom, sk: st.stroke !== 'none' }, H = hsl(c)[0];
      const g = G.find(q => t.x <= q.r + .8 && t.r >= q.x - .8 && t.y <= q.b + .8 && t.b >= q.y - .8 && (t.x <= q.r - 3 && t.r >= q.x + 3 || t.y <= q.b - 3 && t.b >= q.y + 3) && (d => Math.min(d, 360 - d) < 26)(Math.abs(hsl(q.L[0].c)[0] - H))); if (g) { g.L.push(t); g.x = Math.min(g.x, t.x); g.y = Math.min(g.y, t.y); g.r = Math.max(g.r, t.r); g.b = Math.max(g.b, t.b); } else G.push({ L: [t], x: t.x, y: t.y, r: t.r, b: t.b }); });
    return G.map(g => {
      const L = g.L, C = [...new Set(L.map(t => t.c))]; if (C.length < 2 || L.length < 2) return null; const tag = k => L.filter(t => t.e.tagName === k), pg = tag('polygon').length > 1 && C.length > 2 ? tag('polygon').concat(tag('rect')) : tag('polygon'), nP = pg.map(t => (corners(t.e) || []).length); let k = '', c = '';
      if (pg.length > 1 && pg.length === L.length) { if (C.length < 3 && !L[0].e.parentNode.querySelector('[stroke-dasharray]')) return null;      // two flat pieces side by side
        const S3 = [...new Set(pg.map(t => t.c))].sort((a, b) => light(b) - light(a)); c = S3.length > 2 ? S3[Math.floor(S3.length / 2)] : pg.slice().sort((a, b) => b.a - a.a)[0].c; g.tone = [S3[0], c, S3[S3.length - 1]];
        k = nP.some(n => n === 6) ? 'hexagonal prism' : nP.every(n => n === 3) ? 'pyramid' : nP.includes(3) ? 'triangular prism' : 'cuboid'; if (k === 'cuboid') { const f = pg.find(t => t.c === c), P = f && corners(f.e); if (P && P.length === 4) { const a = Math.hypot(P[1][0] - P[0][0], P[1][1] - P[0][1]), b = Math.hypot(P[2][0] - P[1][0], P[2][1] - P[1][1]); g.asp = Math.max(a, b) / Math.min(a, b); if (g.asp < 1.22) k = 'cube'; } } }
      else { if (pg.length || tag('circle').length && !tag('ellipse').length) return null; const big = L.filter(t => /^(path|circle)$/.test(t.e.tagName)).sort((a, b) => b.a - a.a)[0]; if (!big) return null; c = big.c; k = big.e.tagName === 'circle' ? 'sphere' : tag('ellipse').some(t => t.sk) ? 'cylinder' : 'cone'; }
      return { k, c, asp: g.asp || 1, n: word(c), x: g.x, y: g.y, cx: (g.x + g.r) / 2, cy: (g.y + g.b) / 2, tone: g.tone || [tint(c, .45), c, dim(c, .75)], els: L.map(t => t.e) };
    }).filter(Boolean);
  }
  const rows = L => L.slice().sort((a, b) => Math.abs(a.cy - b.cy) > Math.min(a.h || 40, b.h || 40) * .6 ? a.cy - b.cy : a.cx - b.cx);
  // the slide, read once for each problem
  let R0 = null;
  function read() {
    const r = S.read(); if (!r) return null; if (R0 && R0.r === r) return R0; const sol = r.S.flatMap(solids), face = new Set(sol.flatMap(s => s.els));
    const all = r.S.flatMap(v => shapes(v)), flat = all.filter(t => !face.has(t.e)); { const m = flat.filter(t => tinted(t.c)).map(t => t.a).sort((a, b) => a - b), md = m[m.length >> 1]; if (md) for (let i = flat.length - 1; i >= 0; i--) if (!flat[i].c && !flat[i].P && !flat[i].lt && flat[i].a > md * 2.5) flat.splice(i, 1); }      // empty hoops to sort into
    flat.forEach(t => { if (t.lt && r.S.length > 1 && flat.filter(q => q.lt === t.lt).length > 1) delete t.lt; });
    return R0 = { r, all: rows(all), flat: rows(flat), sol: rows(sol.map(s => Object.assign(s, { h: 60 }))) };
  }
  // parts of one figure: shapes side by side, as big as each other
  const touch = (a, b) => a.x <= b.r + 3 && a.r >= b.x - 3 && a.y <= b.b + 3 && a.b >= b.y - 3;
  const cut = L => L.filter(t => L.some(q => q !== t && touch(t, q) && near(q.a, t.a, t.a * .12)));
  /* ---------------- which slide shape is this tool shape? */
  function pairs(T, F, key) {
    const box = L => { const x = Math.min(...L.map(t => t.cx)), y = Math.min(...L.map(t => t.cy)); return [x, y, Math.max(...L.map(t => t.cx)) - x || 1, Math.max(...L.map(t => t.cy)) - y || 1, Math.max(...L.map(t => t.a))]; }, a = box(T), b = box(F), one = F.every(f => f.c === F[0].c), C = [], out = new Map(), used = new Set();
    const ang = P => P ? P.length : 0;
    T.forEach((t, i) => F.forEach((f, j) => {
      let c = t.k === f.k ? 0 : ang(t.P) && ang(t.P) === ang(f.P) ? .9 : !t.P && !f.P ? 1.2 : 3; if (t.lt && f.lt) c += t.lt === f.lt ? -5 : 4;
      c += Math.min(.5, Math.abs(Math.log(t.w / t.h) - Math.log(f.w / f.h)) * .5) + Math.min(.5, Math.abs(t.a / a[4] - f.a / b[4]) * .5) + (T.length > 1 && F.length > 1 ? .5 * Math.hypot((t.cx - a[0]) / a[2] - (f.cx - b[0]) / b[2], ((t.cy - a[1]) / a[3] - (f.cy - b[1]) / b[3]) * .6) : 0);
      const n = t.c && S.name(t.c), m = f.c && S.name(f.c); if (n && n === m) c -= 1.2; else if (n && F.some(q => q.c && S.name(q.c) === n)) c += 1.5; if (!f.c && t.c && F.some(q => q.c && q.k === f.k)) c += 1.5; C.push([c, i, j]);
    }));
    C.sort((p, q) => p[0] - q[0]); C.forEach(([c, i, j]) => { if (out.has(i) || used.has(j) || c > (T.length === 1 && F.length === 1 && !T[i].P === !F[j].P ? 9 : 2.2)) return; out.set(i, F[j]); used.add(j); });
    // more of them than on the slide (one more copy, a corner cut off): the same kind has the same color
    C.forEach(([c, i, j]) => { if (!out.has(i) && (c < 2.2 || one && !T[i].P === !F[j].P)) out.set(i, F[j]); });
    return out;
  }
  const picOf = ctx => ctx.v && ctx.v.box && ctx.v.box.querySelector('svg');
  const idOf = e => { const g = e.closest('[data-o], [data-id], [data-i], [data-k]'); return g ? ['o', 'id', 'i', 'k'].map(k => g.dataset[k]).find(v => v != null) : ''; };
  const saidOf = ctx => ((ctx.dplan && ctx.dplan.steps) || []).map(z => String(z.say)).join(' ').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').toLowerCase();
  const NOT = '(?! (?:dashed|line|dot|arrow|cubes))';
  function learn(ctx, each) {
    ctx.sl = null; vars(ctx); const key = ctx.def.key, R = read(); if (!R) return; const said = saidOf(ctx), has = n => new RegExp(`\\b${n}\\b${NOT}`).test(said), prob = ((R.r.el.textContent || '') + '').toLowerCase();
    let ss = /^(areamodel|array|grid)$/.test(key) ? learnCut(ctx, R, each) : null; if (ss || key === 'array') { /* found, or not a picture for the rules below */ } else if (key === 'angle') ss = learnAngle(ctx, R, each) || learnShape(ctx, R, each, has, prob); else if (PART.test(key)) ss = learnPart(ctx, R, each, has); else { const f = SHAPE.test(key) && learnShape(ctx, R, each, has, prob), s = SOLID.test(key) && learnSolid(ctx, R, each, has); if (f || s) ss = Object.assign({ W: {} }, f, s); }
    if (!ss) return; ctx.sl = Object.assign({ M: {}, W: {} }, ss, { ss: true }); vars(ctx);
    if (!ctx._slo && window.MutationObserver) { ctx._slo = new MutationObserver(() => { if (ctx.sl) S.paint(ctx); ctx._slo.takeRecords(); }); ctx._slo.observe(ctx.v.box, { childList: true, subtree: true }); }
  }
  /* ---------------- 1a. one figure cut in two colors (area A and area B): a part takes the slide's color at the same place */
  function learnCut(ctx, R, each) {
    const F = R.flat.filter(t => tinted(t.c)), C = [...new Set(F.map(t => t.c))]; if (C.length !== 2 || C[0] === C[1]) return null; const B = frame(F);
    if (F.some(t => F.length > 1 && !F.some(q => q !== t && touch(t, q))) || F.reduce((a, t) => a + t.w * t.h, 0) < (B.r - B.x) * (B.b - B.y) * .5) return null;
    const cp = { F, B }, V = { o: new Set(), g: new Set() }; let hit = 0;
    each(() => { const v = picOf(ctx); if (!v) return; const L = cutParts(v), two = L.some(t => fam(t.c) === 'o') && L.some(t => fam(t.c) === 'g'); placed(cp, L).forEach(([t, c]) => { hit++; if (two) V[fam(t.c)].add(c); }); });
    if (!hit) return null; const one = V.o.size === 1 && V.g.size === 1 && [...V.o][0] !== [...V.g][0]; return { cp, W: {}, box: one ? { o: [...V.o][0], g: [...V.g][0] } : null };
  }
  const frame = L => ({ x: Math.min(...L.map(t => t.x)), y: Math.min(...L.map(t => t.y)), r: Math.max(...L.map(t => t.r)), b: Math.max(...L.map(t => t.b)) });
  const cutParts = v => shapes(v, true).filter(t => fam(t.c) && t.a > 60);
  function placed(cp, L) {
    if (!L.length) return []; const b = frame(L), B = cp.B; if (Math.abs(Math.log((b.r - b.x) / (b.b - b.y) * (B.b - B.y) / (B.r - B.x))) > .5) return [];
    return L.map(t => { if (t.w > (b.r - b.x) * .95 && t.h > (b.b - b.y) * .95) return null; const x = B.x + (t.cx - b.x) / (b.r - b.x) * (B.r - B.x), y = B.y + (t.cy - b.y) / (b.b - b.y) * (B.b - B.y), f = cp.F.find(q => x >= q.x - 1 && x <= q.r + 1 && y >= q.y - 1 && y <= q.b + 1); return f ? [t, f.c] : null; }).filter(Boolean);
  }
  const paintCut = (ctx, v) => placed(ctx.sl.cp, cutParts(v)).forEach(([t, c]) => { if (!t.e._ssf) t.e._ssf = t.c; t.e.style.fill = c; if (t.sk && fam(t.sk)) t.e.style.stroke = dim(c, .45); });
  /* ---------------- 1. flat shapes */
  function learnShape(ctx, R, each, has, prob) {
    const key = ctx.def.key, F = R.flat, flatSol = /^(shapes2d|patternblocks)$/.test(key) ? R.sol : []; if (!F.length && !flatSol.length) return null; const col = F.filter(t => tinted(t.c)), P = cut(F), mix = P.length > 1 && P.some(t => tinted(t.c)) && P.some(t => !t.c);
    if (!col.length && !flatSol.length && !/^(shapes2d|patternblocks|paperfold)$/.test(key)) return null;
    const CC = [...new Set(col.map(t => t.c))], sh = { K: {}, F, mix: mix && CC.length === 1 ? CC[0] : '', no: new Set(), white: !col.length, sol: flatSol, has }, seen = {}, tone = {}; let hit = 0;
    if (mix && !sh.mix) return null;
    if (key === 'paperfold' && CC.length === 1 && col.every(t => /^(curve|circle)$/.test(t.k))) sh.mix = CC[0];      // slices of a circle on the slide, a strip in the tool: the shaded parts
    each(() => { const v = picOf(ctx); if (!v) return; if (flatSol.length) hit += solids(v).filter(z => solFor(sh, z)).length; plan(ctx, sh, v).forEach(([t, c]) => { hit++; const n = t.c && S.name(t.c); if (n && c) (tone[n] = tone[n] || new Set()).add(c); if (n && c) (seen[n] = seen[n] || new Set()).add(word(c)); }); });
    // a color the steps name must stay the color in the picture: its word changes too, or the shape keeps its color
    const W = {}, all = Object.keys(seen).filter(has); { const TN = [...new Set(Object.keys(tone).flatMap(n => [...tone[n]]))]; all.forEach(n => { const [c, more] = [...tone[n]]; if (c && !more && TN.some(q => q !== c && word(q) === word(c) && light(c) - light(q) > .1)) seen[n] = new Set(['light ' + word(c)]); }); } /* purple and light purple */ all.forEach(n => { const to = [...seen[n]]; if (to.length === 1 && to[0] === n) return; if (to.length !== 1 || to[0] === 'white' || new RegExp(`\\b${n}\\b`).test(prob) || all.some(m => m !== n && seen[m].has(to[0]))) sh.no.add(n); else W[n] = to[0]; });
    if (sh.no.size) Object.keys(W).forEach(n => { sh.no.add(n); delete W[n]; });
    return hit ? { sh, W } : null;
  }
  // a solid drawn flat by the tool: the slide's solid of that kind, unless the steps name another color
  const solFor = (sh, z) => { const L = sh.sol, s = L.find(q => q.k === z.k) || /^cub/.test(z.k) && L.find(q => /^cub/.test(q.k)) || (L.every(q => q.n === L[0].n) ? L[0] : null); return s && (s.n === z.n || !sh.has(z.n)) ? s : null; };
  const BOARD = /^#(fffdf7|f6f3ec|fffbea|fafbfc|fffefa)$/;
  // the tool's shapes in this picture and their new colors: [[shape, color]]
  function plan(ctx, sh, v) {
    const key = ctx.def.key; let T = shapes(v, true).filter(t => !BOARD.test(t.c) && t.c !== '#1857b8' && (t.sk || /^(geoboard|symmetry|grid)$/.test(key))); if (!sh.F.length) return []; if (/^(shapes2d|patternblocks)$/.test(key)) { const Z = new Set(solids(v).flatMap(z => z.els)); if (Z.size) T = T.filter(t => !Z.has(t.e)); } if (/^(geoboard|tangram)$/.test(key)) { const mp = Math.max(0, ...T.filter(t => t.e.tagName === 'path').map(t => t.a)); T = T.filter(t => t.e.tagName === 'path' || key === 'geoboard' && t.k === 'circle' && mp && t.a > mp * .4 && S.name(t.sk)); } if (key === 'angle') T = T.filter(t => t.e.tagName === 'polygon' && t.a > 6000); if (key === 'shapehunt') T = T.filter(t => /^#(cfe3f7|d9f0d3|fff0b8|fbd9cf|e4d9f7)$/.test(t.c)); if (!T.length) return [];
    if (sh.mix && /^(geoboard|grid|walkedge)$/.test(key)) { const mx = Math.max(...T.map(t => t.a)); return T.filter(t => t.e.tagName !== 'rect' && t.a > mx * .25).map(t => [t, sh.mix]); }      // squares colored on a grid: the tool draws them as one shape
    if (sh.mix) return T.filter(t => fam(t.c)).map(t => [t, sh.mix]);      // shaded parts of a figure
    if (!/^(grid|walkedge|quadgrid)$/.test(key)) T = T.filter(t => t.c || idOf(t.e) && sh.F.every(f => f.c)); if (!T.length || T.length > 60) return [];
    if (sh.white) T = T.filter(t => !fam(t.c) || key === 'patternblocks' && light(t.c) < .75);
    if (key === 'areamodel' && T.length !== sh.F.filter(f => tinted(f.c)).length) return [];
    const pt = t => fam(t.c) || key === 'paperfold' && t.c === '#dbe8fb';
    const ids = T.map(t => { const i = idOf(t.e); return i ? i + '/' + t.k : ''; }), free = T.filter((t, i) => !ids[i] || !(ids[i] in sh.K)); let m = new Map(); if (free.length) m = pairs(free, sh.F);
    return T.map((t, i) => { const j = free.indexOf(t); let c = j < 0 ? sh.K[ids[i]] : m.has(j) ? m.get(j).c || '#ffffff' : null; if (j >= 0 && c && ids[i]) sh.K[ids[i]] = c; return c ? [t, c] : null; }).filter(Boolean).map((q, i, A) => { const f = A.find(z => pt(z[0]) && z[0].k === q[0].k && near(z[0].a, q[0].a, q[0].a * .1)); return f && pt(q[0]) && T.length < sh.F.length && word(f[1]) !== word(q[1]) ? [q[0], f[1]] : q; });      // 2 parts of one cut shape: one color
  }
  function paintShape(ctx, v) {
    const sh = ctx.sl.sh, done = []; if (sh.sol.length) solids(v).map(z => [z, solFor(sh, z)]).forEach(([z, s]) => { if (!s) return; z.els.forEach(e => { const f = e._ssf || (e._ssf = hex(getComputedStyle(e).fill)), d = light(f) - light(z.c); e.style.fill = d > .03 ? s.tone[0] : d < -.03 ? s.tone[2] : s.c; }); });
    plan(ctx, sh, v).forEach(([t, c]) => {
      const e = t.e, n = t.c && S.name(t.c); if (n && sh.no.has(n)) return; if (!e._ssf) e._ssf = t.c || '#ffffff'; const geo = ctx.def.key === 'geoboard' && !t.sk; done.push([t, c, e]);
      e.style.fill = geo && light(c) < .72 ? tint(c, .45) : c;
      // an edge in the old color goes with it; the band of the geoboard is its strong shade
      if (geo) { const d = e.getAttribute('d'), b = d && [...v.querySelectorAll('path')].find(q => q !== e && q.getAttribute('d') === d && hex(getComputedStyle(q).stroke)); if (b && c !== '#ffffff') b.style.stroke = strong(c, .5); }
      else if (t.sk && t.sk !== '#1857b8' && S.name(t.sk)) e.style.stroke = c === '#ffffff' ? INK : light(c) > .7 ? INK : dim(c, .45);
    });
    if (done.length) marks(v, done);
  }
  // what stands on a colored shape stays easy to see: dark or white numbers, a light edge round lines
  function marks(v, done) {
    const on = b => { const x = b.left + b.width / 2, y = b.top + b.height / 2; return done.filter(([t]) => x > t.x && x < t.r && y > t.y && y < t.b).pop(); };
    v.querySelectorAll('text').forEach(t => { const b = t.getBoundingClientRect(), d = on(b); if (!d) return; const c = hex(getComputedStyle(t).fill), box = t.previousElementSibling; if (box && /^(rect|circle|path)$/.test(box.tagName) && box !== d[2] && hex(getComputedStyle(box).fill)) return; if (light(d[1]) < .5 && (c === INK || c === '#1a1614')) t.style.fill = '#fff'; else if (light(d[1]) >= .5 && c === '#ffffff') t.style.fill = INK; });
    const K = done.filter(d => light(d[1]) < .72); if (K.length) v.querySelectorAll('line, polyline, path').forEach(e => { if (e._ssl || done.some(d => d[2] === e)) return; const st = getComputedStyle(e), c = hex(st.stroke); if (hex(st.fill) || !c || !S.name(c)) return; const b = e.getBoundingClientRect(), d = on(b); if (!d || !(light(d[1]) < .72)) return; e._ssl = 1; e.style.filter = 'drop-shadow(0 0 1.2px #fff) drop-shadow(0 0 1.2px #fff)'; });
  }
  /* ---------------- 2. shaded parts */
  // 1 to 3 circles with a number in them (a part-whole model) are not shaded parts; ten 0.1 counters are
  const numIn = (R, t) => R.r.S.some(v => [...v.querySelectorAll('text')].some(e => { const b = e.getBoundingClientRect(); return /\d/.test(e.textContent) && near(b.left + b.width / 2, t.cx, t.w * .3) && near(b.top + b.height / 2, t.cy, t.h * .3); }));
  function learnPart(ctx, R, each, has) {
    // answer cards and pictures of things have other colors: only parts next to parts, or a figure on its own
    let F = R.flat.filter(t => tinted(t.c)); if (F.length < 4 && F.every(t => t.k === 'circle' && numIn(R, t))) return null; const P = cut(R.flat).filter(t => tinted(t.c)); if (P.length) F = P; if (!F.length) return null;
    const C = []; F.forEach(t => { const g = C.find(q => q.c === t.c); if (g) g.k++; else C.push({ c: t.c, k: 1 }); }); if (C.length > 2 || ctx.def.key === 'piegraph' && C.length < 2) return null;
    let O = 0, G = 0, both = false; each(() => { const v = picOf(ctx); if (!v) return; const L = parts(v), o = L.filter(t => t.f === 'o'), g = L.filter(t => t.f === 'g'); O = Math.max(O, o.length); G = Math.max(G, g.length); if (o.some(a => g.some(b => near(a.cy, b.cy, 4) && near(a.h, b.h, 4) && touch(a, b)))) both = true; });
    if (!O && !G) return null; const m = {};
    if (C.length === 1) { const c = C[0].c, two = O && G && (both || has('green') || has('orange')); m.o = c; m.g = two ? (light(c) > .82 ? strong(c, .62) : tint(c, .5)) : c; }
    else { let [a, b] = C; if (O && !G && b.k === O && a.k !== O || O && G && O !== G && a.k === G && b.k === O) [a, b] = [b, a]; m.o = a.c; m.g = b.c; }
    const W = {}, nm = c => word(c), no = nm(m.o), ng = nm(m.g); if (has('orange') && no !== 'orange') W.orange = no; if (has('green') && ng !== 'green') W.green = ng === no ? (light(m.g) > light(m.o) ? 'light ' : 'dark ') + ng : ng;
    return { pt: m, W, M: { '#e07a1f': m.o, '#1e8a4c': m.g } };
  }
  function parts(v) { const V = v.getBoundingClientRect(), L = []; v.querySelectorAll(Q).forEach(e => { if (e.closest('defs, clipPath')) return; const f = fam(e._ssf || hex(getComputedStyle(e).fill)); if (!f) return; const b = e.getBoundingClientRect(); if (b.width * b.height < V.width * V.height * .0004) return; L.push({ e, f, cy: b.top + b.height / 2, x: b.left, y: b.top, r: b.right, b: b.bottom, h: b.height }); }); return L; }
  function paintPart(ctx, v) {
    const m = ctx.sl.pt, big = [], E = [...v.querySelectorAll('rect,circle,ellipse,polygon,polyline,path,line,text,tspan')].filter(e => !e._ssp && !e.closest('defs, clipPath')).map(e => { const s = getComputedStyle(e); return [e, hex(s.fill), hex(s.stroke)]; });
    E.forEach(([e, f, k]) => { e._ssp = 1; const a = fam(f), b = fam(k), txt = /^(text|tspan)$/.test(e.tagName), L = f && hsl(f)[2]; if (e.tagName === 'rect' && getComputedStyle(e).strokeDasharray !== 'none') return;
      if (a) { const c = m[a]; e._ssf = f; e.style.fill = txt || L < .5 && e.tagName !== 'rect' ? strong(c, .38) : L > .895 ? tint(c, .7) : c; if (!txt && L >= .5) big.push([e, c, e.getBoundingClientRect()]); }
      if (b && !txt) e.style.stroke = strong(m[b], .42); });
    const D = big.filter(q => light(q[1]) < .5); if (D.length) v.querySelectorAll('text, line[stroke-linecap]').forEach(t => { const st = getComputedStyle(t), b = t.getBoundingClientRect(), x = b.left + b.width / 2, y = b.top + b.height / 2, d = D.find(q => x > q[2].left && x < q[2].right && y > q[2].top && y < q[2].bottom); if (!d) return; if (t.tagName === 'text') t.style.fill = '#fff'; else if (light(hex(st.stroke) || '#ffffff') < .35 && b.width < d[2].width * .8 && b.height < d[2].height * .5) t.style.stroke = '#fff'; });
  }
  /* ---------------- 2b. parts of one angle: a part takes the color of the slide's part with the same number, or the same place */
  function learnAngle(ctx, R, each) {
    let F = []; R.r.S.some(v => { const P = [...v.querySelectorAll('path')].map(e => { const n = /^M([-\d.]+)[ ,]+([-\d.]+) *L([-\d.]+)[ ,]+([-\d.]+) *A.*?([-\d.]+)[ ,]+([-\d.]+) *Z$/i.exec((e.getAttribute('d') || '').trim()), c = hex(getComputedStyle(e).fill); if (!n || !tinted(c)) return null; const [x, y, x1, y1, x2, y2] = n.slice(1).map(Number), b = e.getBoundingClientRect(), up = Math.atan2(y - (y1 + y2) / 2, (x1 + x2) / 2 - x), a = Math.min(...[[x1, y1], [x2, y2]].map(q => ((Math.atan2(y - q[1], q[0] - x) - up + 9 * Math.PI) % (2 * Math.PI)) - Math.PI)); return { c, id: x.toFixed(0) + ',' + y.toFixed(0), a: ((up + a) * 180 / Math.PI + 721) % 360, b }; }).filter(Boolean); const Q0 = P.filter(p => p.id === P[0].id);
      if (Q0.length > 1 && Q0.length < 5 && new Set(Q0.map(p => p.c)).size === Q0.length) { F = Q0.sort((a, b) => a.a - b.a); F.v = v; return true; } return false; });
    if (!F.length) return null; F.v.querySelectorAll('text').forEach(t => { const n = /^\d+°?$/.test(t.textContent.trim()) && parseInt(t.textContent, 10); if (!n) return; const b = t.getBoundingClientRect(), x = b.left + b.width / 2, y = b.top + b.height / 2, f = F.map(p => [Math.hypot(p.b.left + p.b.width / 2 - x, p.b.top + p.b.height / 2 - y), p]).sort((a, b) => a[0] - b[0]); if (f[0][0] < f[1][0] * .8) f[0][1].n = f[0][1].n || n; });
    const T = []; each(() => { const v = picOf(ctx); if (v) v.querySelectorAll('path[data-s]').forEach(e => { const i = +e.dataset.s, l = v.querySelector(`[data-sl="${i}"]`), n = l ? parseInt(l.textContent, 10) : 0, k = SEC[hex(getComputedStyle(e).stroke)], t = T[i] = T[i] || {}; if (n) t.n = n; if (k && k !== 'b') t.k = t.k || k; }); });
    if (T.filter(Boolean).length !== F.length) return null; const U = new Set(), C = T.map(t => { const f = t.n && F.filter(p => p.n === t.n); if (f && f.length === 1 && !U.has(f[0]) && T.filter(q => q.n === t.n).length === 1) { U.add(f[0]); return f[0].c; } return ''; });
    C.forEach((c, i) => { if (c) return; const f = !U.has(F[i]) ? F[i] : F.find(p => !U.has(p)); U.add(f); C[i] = f.c; }); const box = {}; T.forEach((t, i) => { if (t.k && !box[t.k]) box[t.k] = C[i]; }); return { ang: C, box, W: {} };
  }
  const SEC = { '#ffd8b5': 'o', '#cdeedb': 'g', '#e6d9fb': 'p', '#dbe8fb': 'b' };
  function paintAngle(ctx, v) { ctx.sl.ang.forEach((c, i) => { v.querySelectorAll(`path[data-s="${i}"]`).forEach(e => { e.style.stroke = c; }); v.querySelectorAll(`path[data-se="${i}"]`).forEach(e => { e.style.stroke = strong(c, .45); }); }); }
  /* ---------------- 3. solids */
  const K3 = k => String(k || '').toLowerCase().replace('rectangular prism', 'cuboid').replace(/(square|triangular)(-based)? pyramid|tetrahedron/, 'pyramid').trim();
  function learnSolid(ctx, R, each, has) {
    const L = R.sol, key = ctx.def.key;
    if (key === 'volume') { if (!L.length) return null; const n = new Set(L.map(s => s.n)), of = m => L.filter(s => s.n === m).sort((a, b) => b.els.length - a.els.length)[0];
      if (n.size === 2) { const P = [...n].map(of), V = R.r.S.flatMap(v => [...v.querySelectorAll('text')]), at = l => { const t = V.find(t => t.textContent.trim() === l); if (!t) return null; const b = t.getBoundingClientRect(); return P.slice().sort((p, q) => Math.hypot(p.cx - b.left, p.cy - b.top) - Math.hypot(q.cx - b.left, q.cy - b.top))[0]; }, A = at('A'), B = at('B'); return A && B && A !== B ? { vol: A.tone, vol2: B.tone, box: { o: A.c, g: B.c } } : null; }
      if (n.size !== 1) return null; const T = of(L[0].n).tone; return { vol: T, box: { o: T[1], g: tint(T[1], .55) } }; }
    const KF = { circle: 'circle', '3c': 'triangle', square: 'square', rectangle: 'rectangle' }, fl = R.flat.filter(t => tinted(t.c) && KF[t.k]).map(t => ({ k: KF[t.k], c: t.c, n: word(t.c), flat: 1 })); if (!L.length && !fl.length) return null;
    // orange and green faces that the steps name, or edges and corners marked in those colors: the tool keeps them
    const named = has('orange') || has('green'); let faces = 0, mark = false; each(() => { const v = picOf(ctx); if (!v || mark) return; v.querySelectorAll('[data-ds]').forEach(g => { g.querySelectorAll(Q + ',line').forEach(e => { const st = getComputedStyle(e), f = (e.hasAttribute('data-f') || e.tagName === 'circle' && +e.getAttribute('r') > 40) && !e.hasAttribute('fill-opacity'); if (f) { if (fam(hex(st.fill))) faces++; } else if ((fam(hex(st.fill)) || fam(hex(st.stroke)))) mark = true; }); }); });
    return { sol: L.concat(fl), keep: mark, named, box: faces && !mark && !named && L.length ? (L.every(q => q.n === L[0].n) ? { o: L[0].c, g: tint(L[0].c, .55) } : { o: '#d5dde7', g: '#eaeff5' }) : null };
  }
  function solidFor(ctx, names) { const F = ctx.sl.sol, L = F.filter(s => !s.flat), used = new Set(), one = L.length && L.every(s => s.n === L[0].n); return names.map(n => { const k = K3(n), f = F.find(s => s.flat && s.k === k); if (f) return f; if (!L.length || /^(circle|square|triangle|rectangle)$/.test(k)) return null; let j = L.findIndex((s, i) => !used.has(i) && s.k === k); if (k === 'cuboid') L.forEach((s, i) => { if (!used.has(i) && s.k === k && s.asp > L[j].asp + .05) j = i; }); if (j < 0 && /^(cube|cuboid)$/.test(k)) j = L.findIndex((s, i) => !used.has(i) && /^(cube|cuboid)$/.test(s.k)); if (j >= 0) { used.add(j); return L[j]; } return L.find(s => s.k === k) || (one || names.length === 1 && L.length === 1 ? L[0] : null); }); }
  function paintSolid(ctx, v) {
    if (ctx.sl.vol) { const T = ctx.sl.vol, T2 = ctx.sl.vol2, FC = { n: ['#eef3fa', '#d5e0ee', '#b3c4d9'], o: ['#ffdfba', '#ffbf7a', '#e39a4d'], O: ['#ffe9d0', '#ffd2a1', '#ecb177'], g: ['#c8efd2', '#8fd6a5', '#5fb47c'], G: ['#dcf6e3', '#b0e4c0', '#82c89a'] }, M = {}; 'oOgG'.split('').forEach(k => FC[k].forEach((h, i) => { M[h] = T2 && /g/i.test(k) ? (k === 'g' ? T2[i] : tint(T2[i], .35)) : k === 'o' ? T[i] : tint(T[i], k === 'O' ? .35 : k === 'g' ? .55 : .72); }));
      v.querySelectorAll('polygon, path, rect').forEach(e => { if (e._ssp) return; e._ssp = 1; const f = hex(getComputedStyle(e).fill); if (M[f]) e.style.fill = M[f]; });
      if (T2) v.querySelectorAll('text, line, path').forEach(e => { if (e._sst) return; e._sst = 1; const st = getComputedStyle(e), f = fam(hex(st.fill)), k = fam(hex(st.stroke)), z = q => strong((q === 'o' ? T : T2)[1], .4); if (f && e.tagName === 'text') e.style.fill = z(f); if (k) e.style.stroke = z(k); }); return; }
    if (ctx.def.key === 'shapehunt') { const G = [...v.querySelectorAll('g[data-s]')].filter(g => g.querySelector('[data-f]')); solidFor(ctx, G.map(g => [...g.querySelectorAll('text')].map(t => t.textContent.trim()).pop())).forEach((s, i) => { if (!s) return; G[i].querySelectorAll('circle').forEach(e => { if (/^url/.test(e.getAttribute('fill') || '')) e.style.fill = s.c; }); const E = [...G[i].querySelectorAll('[data-f]')].map(e => [e, e._ssf || (e._ssf = hex(getComputedStyle(e).fill))]), mx = Math.max(...E.map(q => q[1] ? light(q[1]) : 0)); E.forEach(([e, f]) => { if (!f) return; const k = light(f) / mx, c = k > .985 && E.length > 1 ? tint(s.c, .3) : dim(s.c, 1 - (1 - k) * .9); e.style.fill = c; }); }); return; }
    const D = [...v.querySelectorAll('[data-ds]')]; if (!D.length) return; const nm = (v.getAttribute('aria-label') || '').split(', '), Z = solidFor(ctx, D.map(g => nm[+g.dataset.ds]));
    const X = D.map(g => { const E = [...g.querySelectorAll('[data-f]')].filter(e => !e.hasAttribute('fill-opacity')).map(e => { const f = e._ssf || (e._ssf = hex(getComputedStyle(e).fill)); return [e, f, f === hex(e.dataset.b) ? 'b' : fam(f) || 'x']; }); return { E, m: [...new Set(E.map(q => q[2]))] }; });
    const say = ctx.sl.named && ctx.stp && ctx.dplan && ctx.dplan.steps[ctx.stp.i - 1], teach = ctx.sl.keep || !!say && /\b(orange|green)\b/i.test(String(say.say).replace(/<[^>]*>/g, ' '));      // the step that says 'flat faces are green' shows it; the others have the slide's colors
         // orange and green faces that the steps talk about
    const FL = Z.find((s, i) => s && s.flat);
    X.forEach((x, i) => { const s = Z[i]; if (!teach && FL && !x.E.length && s) { D[i].querySelectorAll('circle, rect, polygon').forEach(e => { if (fam(e._ssf || hex(getComputedStyle(e).fill))) { e._ssf = e._ssf || hex(getComputedStyle(e).fill); e.style.fill = s.c; } }); return; } if (!teach && FL && !s) x.E.forEach(([e, f, m]) => { if (m !== 'b' && m !== 'x') e.style.fill = FL.c; });
      if (!s || !x.E.length || teach && (x.m[0] !== 'b' || x.m.length > 1)) return; const two = x.m.length > 1; const mx = Math.max(...x.E.map(q => light(q[1])));
      x.E.forEach(([e, f, m]) => { if (two && !s.flat) { const q = m === 'g' ? s.tone[0] : dim(s.c, Math.min(1, .55 + .45 * light(f) / mx)); e.style.fill = q; if (hex(getComputedStyle(e).stroke) && e.tagName !== 'circle') e.style.stroke = q; return; } const k = e.tagName === 'circle' ? 1 : light(f) / mx, c = k > .985 && x.E.length > 1 ? tint(s.c, x.E.length < 5 ? .3 : .12) : dim(s.c, 1 - (1 - k) * 1.6); e.style.fill = c; if (hex(getComputedStyle(e).stroke) && e.tagName !== 'circle') e.style.stroke = c; });
      D[i].querySelectorAll('path[stroke="#5b6877"]').forEach(e => { e.style.stroke = light(s.c) < .45 ? '#dfe6ee' : '#3a4654'; }); });
  }
  /* ---------------- the hooks */
  // the number boxes in the steps' words take the parts' colors (tk.css, .wy-slo and .wy-slg)
  function vars(ctx) { const m = (ctx.sl || {}).pt || (ctx.sl || {}).box || {}, r = ctx.root; ['o', 'g', 'p'].forEach(k => { const c = m[k]; r.classList.toggle('wy-sl' + k, !!c); if (c) { r.style.setProperty('--sl-' + k, light(c) > .75 ? c : tint(c, .62)); r.style.setProperty('--sl-' + k + 'b', strong(c, .5)); r.style.setProperty('--sl-' + k + 't', strong(c, .38)); } }); }
  { const e = document.createElement('style'); e.textContent = '.wyt.wy-slp .dm-p { background: var(--sl-p); border-color: var(--sl-pb); }'; document.head.appendChild(e); }
  const mine = k => k === 'angle' || SHAPE.test(k) || PART.test(k) || SOLID.test(k), L0 = S.learn, P0 = S.paint, W0 = S.words;
  // an array takes the slide's two areas first; else its counters belong to slidecolors.js
  S.learn = (ctx, each) => { if (mine(ctx.def.key)) return learn(ctx, each); if (ctx.def.key === 'array') { learn(ctx, each); if (ctx.sl) return; } return L0(ctx, each); };
  S.paint = ctx => { if (!ctx.sl || !ctx.sl.ss) return P0(ctx); const v = picOf(ctx); if (!v) return; if (ctx.sl.pt) paintPart(ctx, v); if (ctx.sl.ang) paintAngle(ctx, v); if (ctx.sl.cp) paintCut(ctx, v); if (ctx.sl.sh) paintShape(ctx, v); if (ctx.sl.sol || ctx.sl.vol) paintSolid(ctx, v); };
  S.words = (ctx, h) => { if (!ctx.sl || !ctx.sl.ss) return W0(ctx, h); const W = ctx.sl.W || {}, k = Object.keys(W); return !k.length || typeof h !== 'string' ? h : h.replace(new RegExp(`\\b(${k.join('|')})\\b${NOT}(?![^<]*>)`, 'gi'), m => { const w = W[m.toLowerCase()]; return m[0] < 'a' ? w[0].toUpperCase() + w.slice(1) : w; }); };
  /* ---------------- 4. the slide's order and outlines */
  const N4 = { square: ['square'], rectangle: ['rectangle'], rhombus: ['rhombus', 'square'], parallelogram: ['parallelogram'], trapezium: ['trapezoid'], kite: ['kite'], quadrilateral: ['4c', 'trapezoid', 'kite', 'parallelogram'] }, NC = { pentagon: 5, house: 5, hexagon: 6, octagon: 8, star: 10 };
  const isK = (n, f) => /triangle/.test(n) ? f.k === '3c' : N4[n] ? N4[n].includes(f.k) : NC[n] ? !!f.P && f.P.length === NC[n] : n === 'circle' || n === 'oval' ? f.k === n : n === 'semicircle' ? f.k === 'curve' : false;
  const norm = P => { const x = P.map(p => p[0]), y = P.map(p => p[1]), a = Math.min(...x), b = Math.min(...y), w = Math.max(...x) - a, h = Math.max(...y) - b, s = 2 / Math.max(w, h); return P.map(p => [(p[0] - a - w / 2) * s, (p[1] - b - h / 2) * s]); };
  const far = (A, B) => A.length !== B.length ? 9 : Math.max(...A.map(p => Math.min(...B.map(q => Math.hypot(p[0] - q[0], p[1] - q[1])))));
  // L: [{ n: name, reg, rot }] -> the same shapes in the slide's order; geom(n, reg) gives the outline the tool would draw
  function fit(L, geom) {
    let F; try { const R = read(); F = R && !R.sol.length ? R.flat : null; } catch (e) { return L; } if (!F || F.length !== L.length || L.length > 8 || cut(F).length) return L;
    const left = L.slice(), out = []; if (F.every(f => f.lt)) F = F.slice().sort((a, b) => a.lt < b.lt ? -1 : 1);
    for (const f of F) { const i = left.findIndex(s => isK(s.n, f)); if (i < 0) return L; const s = left.splice(i, 1)[0]; let o = s;
      if (f.P && typeof s.reg !== 'string') { const G = geom(s.n, s.reg), a = (s.rot || 0) * Math.PI / 180, c = Math.cos(a), z = Math.sin(a), A = G && !G.curve && norm(G.poly.map(p => [p[0] * c - p[1] * z, p[0] * z + p[1] * c])), B = norm(f.P); if (A && far(A, B) > .16) o = { n: s.n, reg: B.map(p => p.map(v => +v.toFixed(3)).join(' ')).join(','), rot: 0 }; }
      out.push(o); }
    return out;
  }
  window.AwsajSlideShapes = { fit, shapes, solids, read };
})();
