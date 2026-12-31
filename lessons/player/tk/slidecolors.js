/* A tool shows the same things and colors as the slide (Tim, 26 Dec, #47 of the second audit: young students match by color, and in
   some length lessons the class heard "the red tower is longer" when the pink ribbon was).
     1. Things. AwsajSlide.art(name) = the slides' own drawing of a cat, a ball, a mug ... (tk/slideart.js), in the color it has on this
        slide. The kit's picture lists (tools2.js ICON, p1.js, matchline, pattern maker ...) ask here first.
     2. Colors. learn(ctx) looks at the flat colored things on the slide (counters, cubes, ribbons) and at the ones the tool draws in
        its steps. When the numbers (or the lengths) match, the tool's colors change to the slide's: in its picture, in the number
        boxes and in its words ("the pink tower"). No match = the tool keeps its own colors.
   Nothing is written in the lessons: it is read from the picture on the screen, so Same, Easier and Harder follow too. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || window.AwsajSlide) return;
  const ART = window.AwsajSlideArt || {}, INK = '#1d2733', BLACK = '#1d2733';
  /* ---------------- colors */
  const PAINT = { red: '#d62828', blue: '#2f6fd1', green: '#3f9b3a', yellow: '#f2c300', orange: '#f28c28', purple: '#7b4bb7', pink: '#e85d9a', brown: '#8a5a2b' };      // the slides' own
  const hex = c => { let m; if (!c || c === 'none') return ''; if ((m = /^#([0-9a-f]{3})$/i.exec(c))) return '#' + [...m[1]].map(x => x + x).join('').toLowerCase(); if (/^#[0-9a-f]{6}$/i.test(c)) return c.toLowerCase();
    if ((m = /^rgba?\(([\d.]+)[, ]+([\d.]+)[, ]+([\d.]+)(?:[, /]+([\d.]+))?/.exec(c))) return m[4] != null && +m[4] < .3 ? '' : '#' + [1, 2, 3].map(i => Math.round(+m[i]).toString(16).padStart(2, '0')).join(''); return ''; };
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const light = h => { const [r, g, b] = rgb(h); return (r * .299 + g * .587 + b * .114) / 255; };
  const tint = (h, k) => '#' + rgb(h).map(v => Math.round(v + (255 - v) * k).toString(16).padStart(2, '0')).join('');
  const dark = h => '#' + rgb(h).map(v => Math.round(v * .55).toString(16).padStart(2, '0')).join('');
  const darker = h => { let k = .6, c = h; while (light(c) > .3 && k > .1) { c = '#' + rgb(h).map(v => Math.round(v * k).toString(16).padStart(2, '0')).join(''); k -= .1; } return c; };
  // the word for a color, '' for white, black, gray and pale ones (paper, frames, ink)
  function name(h) {
    h = hex(h); if (!h) return ''; const [r, g, b] = rgb(h).map(v => v / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn, L = (mx + mn) / 2; if (d < .16 || L > .87 || L < .14) return '';
    const S = d / (1 - Math.abs(2 * L - 1)); if (S < .2) return ''; const H = 60 * (mx === r ? ((g - b) / d + 6) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4);
    if (H < 14 || H >= 345) return L > .72 ? 'pink' : 'red'; if (H < 42) return L < .43 || S < .7 ? 'brown' : 'orange'; if (H < 68) return L < .33 ? 'brown' : 'yellow'; if (H < 172) return 'green'; if (H < 252) return 'blue'; if (H < 295) return 'purple'; return 'pink';
  }
  /* ---------------- what a picture shows: its flat colored things, in the order they are drawn */
  const SHAPES = 'rect,circle,ellipse,polygon,path,line';
  function flat(svg) {
    const V = svg.getBoundingClientRect(); if (!V.width || !V.height) return null;
    const A = V.width * V.height, out = [];
    svg.querySelectorAll(SHAPES).forEach(e => {
      if (e.closest('defs, clipPath, mask, pattern, symbol, marker')) return;
      const st = getComputedStyle(e); let c = e.tagName === 'line' ? '' : hex(st.fill), n = name(c), b0 = null;
      // a stem or a string drawn as a thick line joins its flower
      if (!n && !c && /^(path|line)$/.test(e.tagName) && st.strokeDasharray === 'none') { const z = parseFloat(st.strokeWidth) * (e.getScreenCTM() || { a: 0 }).a, q = e.getBoundingClientRect(); n = name(st.stroke); if (!n || z < 3 || Math.min(q.width, q.height) > Math.max(q.width, q.height) * .3) return; c = hex(st.stroke); b0 = { left: q.left - z / 2, right: q.right + z / 2, top: q.top, bottom: q.bottom, width: q.width + z, height: q.height }; }
      if (!n) return;
      const o = e.closest('[opacity]'); if (o && +o.getAttribute('opacity') < .3) return;
      const b = b0 || e.getBoundingClientRect(), w = b.width, h = b.height; if (w * h < 40 || w * h < A * .0004) return;
      const t = { c, n, e, x: b.left, y: b.top, w, h, r: b.right, b: b.bottom };
      // a part of the thing under it (the light side of a cube, an eye, the stripe of a ribbon) is not one more thing
      if (out.some(q => t.x >= q.x - 1 && t.y >= q.y - 1 && t.r <= q.r + 1 && t.b <= q.b + 1 && w * h < q.w * q.h * .995)) return;
      const k = Math.max(w, h) / Math.min(w, h); t.k = /^(circle|ellipse)$/.test(e.tagName) ? (k < 1.15 ? 'disc' : '') : e.tagName === 'rect' && k < 1.15 ? 'cube' : k > 1.5 ? 'bar' : ''; if (b0) t.k = ''; t.z = Math.max(w, h); t.g = e.tagName + (e.tagName === 'path' ? ' ' + (e.getAttribute('d') || '').replace(/[^a-z]/gi, '') : '');
      out.push(t);
    });
    return out;
  }
  // counters or cubes by color: [{ c, n, k: how many }], the first drawn first. Things much smaller than the others are left out
  function sets(T, kind) {
    const L = T.filter(t => t.k === kind), mx = Math.max(0, ...L.map(t => t.z)), G = []; L.filter(t => t.z > mx * .6).forEach(t => { const g = G.find(q => q.n === t.n); if (g) g.k++; else G.push({ c: t.c, n: t.n, k: 1, x: t.x, y: t.y }); }); return G;
  }
  // the same shape in the same size, again and again (dates, candles, wavy counters): one thing each. The kind with most paint is the thing, not its leaf or its shine
  // (B: places that are taken, by a picture we know: 3 stars beside 5 fish)
  function alike(T, B) {
    const hit = (t, q) => t.x < q.r - 1 && t.r > q.x + 1 && t.y < q.b - 1 && t.b > q.y + 1; if (B) T = T.filter(t => !B.some(q => hit(t, q)));
    const G = []; T.forEach(t => { const g = G.find(q => q.g === t.g && Math.abs(q.w - t.w) < q.w * .12 && Math.abs(q.h - t.h) < q.h * .12 && (q.p !== 'rect' || q.n === t.n)); if (g) { g.L.push(t); g.A += t.w * t.h; } else G.push({ g: t.g, p: t.g.split(' ')[0], n: t.n, w: t.w, h: t.h, L: [t], A: t.w * t.h }); });
    const out = [], R = G.filter(g => g.L.length > 1 && g.L.length < 31).sort((a, z) => z.A - a.A);
    R.forEach(g => { if (g.A > R[0].A * .25 && !g.L.some(t => out.some(q => hit(t, q)))) out.push(...g.L); }); return out;
  }
  const byColor = L => { const G = []; L.forEach(t => { const g = G.find(q => q.n === t.n); if (g) g.k++; else G.push({ c: t.c, n: t.n, k: 1 }); }); return G; };
  // black dots (dice, dominoes, a ladybug's spots): alike, on a white card or when the problem says dots or spots. Never eyes and wheels
  const DOTS = /\b(dots?|spots?|dic?e|domino(es)?)\b/i;
  function blackDots(S, text) {
    const L = [], says = DOTS.test(text);
    S.forEach(s => s.querySelectorAll('circle').forEach(e => { if (e.closest('defs, clipPath, mask, pattern, symbol, marker')) return; const f = hex(getComputedStyle(e).fill); if (!f || light(f) > .2) return; const b = e.getBoundingClientRect(); if (b.width < 5) return;
      if (!says) { const x = b.left + b.width / 2, y = b.top + b.height / 2, on = [...s.querySelectorAll('rect,circle,ellipse,path,polygon')].filter(q => q !== e && !(q.compareDocumentPosition(e) & 2)).filter(q => { const z = q.getBoundingClientRect(); return x > z.left && x < z.right && y > z.top && y < z.bottom && z.width > b.width * 2 && hex(getComputedStyle(q).fill); }).pop(), c = on && hex(getComputedStyle(on).fill); if (!on || on.tagName !== 'rect' || light(c) < .9) return; }
      L.push(b.width); }));
    if (!L.length) return []; const mx = Math.max(...L), n = L.filter(w => w > mx * .85).length; return n === L.length || says ? [{ c: BLACK, n: 'black', k: n }] : [];
  }
  // ribbons, worms, trains, towers, flowers: things to compare, one color each. Shapes that touch are one thing, in the color it has most of:
  // [{ c, n, k: length or height }], from the top (from the left when they stand)
  function bars(T) {
    let G = []; T.forEach(t => { const near = G.filter(g => t.x <= g.r + 2 && t.r >= g.x - 2 && t.y <= g.b + 2 && t.b >= g.y - 2), q = { x: t.x, y: t.y, r: t.r, b: t.b, A: { [t.n]: t.w * t.h }, C: { [t.n]: t.c } };
      near.forEach(g => { q.x = Math.min(q.x, g.x); q.y = Math.min(q.y, g.y); q.r = Math.max(q.r, g.r); q.b = Math.max(q.b, g.b); Object.keys(g.A).forEach(n => { q.A[n] = (q.A[n] || 0) + g.A[n]; q.C[n] = g.C[n]; }); }); G = G.filter(g => !near.includes(g)); G.push(q); });
    if (G.length < 2 || G.length > 24) return []; const sp = k => Math.max(...G.map(g => g[k])) - Math.min(...G.map(g => g[k])), side = sp('x') > sp('y') && sp('b') < sp('x') * .5;      // side by side: they stand
    const L = G.map(g => { const w = n => g.A[n] * (/green|brown/.test(n) ? .25 : 1), n = Object.keys(g.A).sort((a, b) => w(b) - w(a))[0];      // a pink flower is pink, not the green of its stem
      return { n, c: g.C[n], k: side ? g.b - g.y : g.r - g.x, x: g.x, y: g.y }; }), mx = Math.max(...L.map(g => g.k));
    return L.filter(g => g.k > mx * .15).sort((a, b) => side ? a.x - b.x : a.y - b.y);
  }
  // the whole things of a picture, each cut out of it: a giraffe with its spots, a worm with its eye, a paper clip. Shapes that touch are one
  // thing; frames, the floor, dashed lines and a scale's arm are not. -> [{ n, c: its main color, x, y, r, b, w, h, sig, E: its shapes }]
  const solidCol = e => { const f = e.getAttribute('fill') || ''; return /^url/.test(f) || /^url/.test(getComputedStyle(e).fill) ? (() => { const g = e.ownerSVGElement.querySelector(((getComputedStyle(e).fill.match(/#[^"')]+/) || [])[0] || '#-')), t = g && g.querySelector('stop'); return t ? hex(getComputedStyle(t).stopColor) : ''; })() : hex(getComputedStyle(e).fill); };
  function pieces(svg) {
    const V = svg.getBoundingClientRect(), A = V.width * V.height, VM = Math.max(V.width, V.height), near = Math.max(1.5, VM * .011); if (!A) return []; const L = [];
    svg.querySelectorAll(SHAPES + ',polyline').forEach(e => {
      if (e.closest('defs, clipPath, mask, pattern, symbol, marker')) return; const st = getComputedStyle(e), o = e.closest('[opacity]'); if (st.display === 'none' || o && +o.getAttribute('opacity') < .3) return;
      const f = e.tagName === 'line' ? '' : solidCol(e), k = hex(st.stroke), z = k ? parseFloat(st.strokeWidth) * (e.getScreenCTM() || { a: 1 }).a : 0; const beads = !f && z >= 4 && st.strokeLinecap === 'round' && name(k);      // (a thick line of colored dots is a thing, a thin dashed one is a guide)
      if (!f && !k || !f && st.strokeDasharray !== 'none' && !beads || k && st.strokeDasharray !== 'none' && !name(f) && !beads) return;
      const q = e.getBoundingClientRect(), p = z / 2, t = { e, f, k, z, n: name(f) || (!f && z >= 3 ? name(k) : ''), x: q.left - p, y: q.top - p, r: q.right + p, b: q.bottom + p }; t.w = t.r - t.x; t.h = t.b - t.y; if (t.w * t.h > A * .6 && !t.n) return;
      t.paper = !f || light(f) > .93; t.thin = Math.min(t.w, t.h) < VM * (/^(line|rect)$/.test(e.tagName) ? .035 : .015) && Math.max(t.w, t.h) > Math.min(t.w, t.h) * 5; t.frame = !t.n && t.paper && e.tagName === 'rect'; L.push(t);
    });
    const hit = (p, q) => p.x <= q.r + near && p.r >= q.x - near && p.y <= q.b + near && p.b >= q.y - near, inside = (p, q) => p.x >= q.x - 2 && p.r <= q.r + 2 && p.y >= q.y - 2 && p.b <= q.b + 2;
    const join = P => { let G = []; P.forEach(t => { const N = G.filter(g => hit(t, g)), q = { x: t.x, y: t.y, r: t.r, b: t.b, P: [t] }; N.forEach(g => { q.x = Math.min(q.x, g.x); q.y = Math.min(q.y, g.y); q.r = Math.max(q.r, g.r); q.b = Math.max(q.b, g.b); q.P.push(...g.P); }); G = G.filter(g => !N.includes(g)); G.push(q); }); return G; };
    // a row of measuring cubes under a thing is not a part of it
    const SQ = L.filter(t => t.e.tagName === 'rect' && t.f && !L.some(q => q !== t && q.w * q.h > t.w * t.h * 1.3 && inside(t, q))), units = new Set(); SQ.forEach(t => { if (units.has(t)) return; const R = SQ.filter(q => q.f === t.f && Math.abs(q.y - t.y) < 2 && Math.abs(q.h - t.h) < 2 && Math.abs(q.w - t.w) < 2); if (R.length < 2 || t.w > t.h * 1.6 || t.w < t.h * .6) return;
      const x = Math.min(...R.map(q => q.x)), r = Math.max(...R.map(q => q.r)); if (L.some(q => !SQ.some(z => z === q && Math.abs(z.w - z.h) < z.h * .4) && !q.thin && q.w > t.w * .45 && (Math.abs(q.b - t.y) < t.h * .9 || Math.abs(q.y - t.b) < t.h * .9) && q.r > x && q.x < r && (q.n || q.paper))) R.forEach(q => units.add(q)); });
    if (units.size) for (let i = L.length - 1; i >= 0; i--) if (units.has(L[i]) || [...units].some(q => inside(L[i], q))) L.splice(i, 1);
    const boxes = L.filter(t => t.frame && t.w > VM * .15 && t.h > VM * .06);
    // the colored parts first; gray and black ones (shoes, a handle) join the one thing they touch when they are smaller than it
    const size = g => Math.max(g.r - g.x, g.b - g.y), C0 = L.filter(t => t.n), T0 = C0.filter(t => t.thin), G0 = T0.length ? join(C0.filter(t => !t.thin)) : [];
    // a start line that two things stand on is not a part of them (the stem of a flower is)
    const bar = new Set(T0.filter(t => { const N = G0.filter(g => hit(t, g)).map(size).sort((a, b) => b - a); return N.length > 1 && N[1] > N[0] * .5 && N[1] > size(t) * .25; })); let G = join(C0.filter(t => !bar.has(t))), rest = L.filter(t => !t.n);
    for (let go = 0; go < 3; go++) rest = rest.filter(t => { const N = G.filter(g => hit(t, g)); if (N.length !== 1) return !N.some(g => inside(t, g)); const g = N[0], inn = inside(t, g), body = t.frame && t.w > t.h * 2.5 && Math.abs(t.h - (g.b - g.y)) < t.h * .4 && Math.abs(t.y - g.y) < t.h * .25;      // the white body of a marker with a purple cap
      if (!inn && !body && (t.thin && !(t.w < (g.r - g.x) * .6 && t.h < (g.b - g.y) * .6) || t.frame || size(t) > size(g) * .8 || t.paper && t.w * t.h > (g.r - g.x) * (g.b - g.y) * .6)) return true;
      g.P.push(t); g.x = Math.min(g.x, t.x); g.y = Math.min(g.y, t.y); g.r = Math.max(g.r, t.r); g.b = Math.max(g.b, t.b); return false; });
    G = G.concat(join(rest.filter(t => !t.frame && !t.thin && !(t.e.tagName === 'rect' && !name(t.f) && light(t.f || '#ffffff') > .8)).filter(t => !G.some(g => hit(t, g))))); const mx = Math.max(0, ...G.map(size));
    return G.filter(g => size(g) > mx * .12 && (g.r - g.x) * (g.b - g.y) > A * .0012).map(g => { const C = {}; g.P.forEach(t => { const n = t.n || (t.f && light(t.f) < .93 && light(t.f) > .2 && !t.paper ? 'gray' : !t.f && t.k ? 'gray' : ''); if (n) { const q = C[n] = C[n] || { a: 0, c: t.f || t.k, m: 0 }, a = t.w * t.h; q.a += a; if (a > q.m) { q.m = a; q.c = t.f || t.k; } } });
      const w = n => C[n].a * (n === 'brown' ? .25 : n === 'green' ? .6 : n === 'gray' ? .1 : 1), n = Object.keys(C).sort((p, q) => w(q) - w(p))[0] || '', P = g.P.slice().sort((p, q) => L.indexOf(p) - L.indexOf(q));
      return { n, c: n ? C[n].c : '', x: g.x, y: g.y, r: g.r, b: g.b, w: g.r - g.x, h: g.b - g.y, fr: boxes.some(t => !g.P.includes(t) && inside(g, t) && t.w * t.h < A * .5), sig: [...new Set(P.map(t => t.e.tagName))].sort().join(), E: P.map(t => t.e), M: P.map(t => t.e.getScreenCTM()) }; });
  }
  // the things to compare, longest side by side: [{ n, c, k: length (or height when they stand), x, y ... }], from the top or from the left; stand: they stand on one floor
  function longs(S, n) {
    if (S.lg && S.lg[n]) return S.lg[n]; if (!S.lg) S.lg = {}; if (!S.pc) { S.pc = S.S.flatMap(pieces); if (S.pc.some(g => g.fr) && S.pc.some(g => !g.fr)) S.pc = S.pc.filter(g => !g.fr); } let G = S.pc;      // what is in an answer box already is not one to compare
    if (G.length !== n) { const by = {}; G.forEach(g => { (by[g.sig] = by[g.sig] || []).push(g); }); const one = Object.values(by).filter(q => q.length === n); const col = G.filter(g => g.n && g.n !== 'gray'), big = G.filter(g => Math.max(g.w, g.h) > Math.max(...G.map(q => Math.max(q.w, q.h))) * .3); const tk = g => Math.min(g.w, g.h), fat = G.filter(g => tk(g) > Math.max(...G.map(tk)) * .45), str = fat.length === n && G.length === n + 1;      // (the string between two things)
      G = n > 1 && one.length === 1 ? one[0] : str ? fat : col.length === n ? col : big.length === n ? big : []; }
    if (!G.length) return S.lg[n] = []; const row = n > 1 ? G.every((g, i) => G.every((q, j) => i >= j || (g.r <= q.x + 2 || q.r <= g.x + 2) && g.b > q.y && q.b > g.y)) : G[0].h > G[0].w, side = row && !G.every(g => g.w > g.h * 1.8);
    const Z = G.map(g => Object.assign({}, g, { k: side ? g.h : g.w })).sort((a, b) => row ? a.x - b.x : a.y - b.y); Z.stand = side; return S.lg[n] = Z;
  }
  // a picture graph of plain circles on the slide: { c: their one color or '' }, else null
  function circles() { const S = read(); if (!S) return null; const n = S.S.reduce((a, s) => a + s.querySelectorAll('circle').length, 0), key = n === 1 && /\bcircles?\b/i.test(S.el.textContent || '') && /\bkey\b/i.test(S.el.textContent || '');      // (only the key has a circle: the children draw the graph)
    if (n < 3 && !key || things().length) return null; return { c: S.disc.length === 1 && (key || S.disc[0].k > 1) ? S.disc[0].c : '' }; }
  // one of them as a drawing: its own shapes in its own colors, w wide and h high (it may be pulled a little to fit)
  // (M: where each shape stood when the thing was measured. The slide moves and gets smaller when a tool opens beside it: a place read
  // later put the things beside the pans of the scale; Audit 3.0)
  function cut(g, x, y, w, h, keep) {
    if (g.E.length > 160) return ''; if (g.svg == null) { const N = v => Math.round(v * 100) / 100; g.svg = g.E.map((e, i) => { const st = getComputedStyle(e), m = g.M ? g.M[i] : e.getScreenCTM(), k = e.cloneNode(false); if (!m) return ''; [...k.attributes].forEach(a => { if (!/^(x|y|x1|y1|x2|y2|cx|cy|r|rx|ry|width|height|d|points)$/.test(a.name)) k.removeAttribute(a.name); });
      const f = e.tagName === 'line' ? 'none' : solidCol(e) || 'none', s = hex(st.stroke) || 'none', at = { fill: f, stroke: s, 'stroke-width': parseFloat(st.strokeWidth) || 0, 'stroke-linecap': st.strokeLinecap, 'stroke-linejoin': st.strokeLinejoin, transform: `matrix(${[m.a, m.b, m.c, m.d].map(v => Math.round(v * 1e4) / 1e4).join(' ')} ${N(m.e - g.x)} ${N(m.f - g.y)})` }; if (st.strokeDasharray !== 'none') at['stroke-dasharray'] = st.strokeDasharray; const o = e.closest('[opacity]'); if (o) at.opacity = o.getAttribute('opacity'); Object.keys(at).forEach(a => k.setAttribute(a, at[a])); return new XMLSerializer().serializeToString(k).replace(/ xmlns="[^"]*"/, ''); }).join(''); }
    return `<svg class="sl-cut" x="${x}" y="${y}" width="${w}" height="${h}" viewBox="0 0 ${g.w} ${g.h}" preserveAspectRatio="${keep || 'none'}" overflow="visible">${g.svg}</svg>`;
  }
  // the slide's things for a tool's things of these lengths (nm: their names): one for each, or null. Longer must be longer in both, and a color in a name must be the color it has
  // same: only with the same proportions too (a tool that may show other lengths than the picture)
  function match(len, nm, same) {
    const S = read(); if (!S || !len.length) return null; const L = longs(S, len.length); if (L.length !== len.length) return null; const eq = (a, b) => Math.abs(a - b) <= Math.max(a, b) * .06, ok = Z => len.every((v, i) => len.every((u, j) => (eq(v, u) ? 0 : Math.sign(v - u)) === (eq(Z[i].k, Z[j].k) ? 0 : Math.sign(Z[i].k - Z[j].k)))) && !(nm || []).some((t, i) => { const w = (String(t).toLowerCase().match(new RegExp(`\\b(${WORDS})\\b`)) || [])[1]; return w && Z[i].n && w !== Z[i].n; });
    const px = Z => len.every((v, i) => Math.abs(v / Math.max(...len) - Z[i].k / Math.max(...Z.map(q => q.k))) < .15), col = (nm || []).some(t => new RegExp(`\\b(${WORDS})\\b`, 'i').test(t));
    let Z = L; if (!ok(Z)) { const o = len.map((v, i) => i).sort((a, b) => len[a] - len[b]), z = L.slice().sort((a, b) => a.k - b.k); Z = []; o.forEach((i, k) => { Z[i] = z[k]; }); if (!ok(Z) || !col && !px(Z)) return null; } if (same && !px(Z)) return null; Z.stand = L.stand; return Z;
  }
  // the slide's pictures (never the answer's), read once for each problem
  let R0 = null;
  function read() {
    const el = TK.slideEl ? TK.slideEl() : TK.probEl(); if (!el || !el.querySelector) return null;
    const S = [...el.querySelectorAll('svg')].filter(s => !s.parentElement.closest('svg') && !s.closest('.answer, .a, .wansv, .aval, button, .badge, .ps-btn, .wy-pic, .wyt')), key = S.map(s => s.innerHTML.length).join() + '|' + (el.textContent || '').length;
    if (R0 && R0.el === el && R0.key === key) return R0;
    // a problem on a slide with several is kept off the screen: its pictures are measured on a copy, 600 wide, that nobody sees
    let box = null; S.forEach((s, i) => { if (s.getBoundingClientRect().width || !s.getAttribute('viewBox')) return; const k = s.cloneNode(true), v = s.getAttribute('viewBox').split(/[ ,]+/); k.style.cssText = `position:absolute;left:0;top:0;width:600px;height:${600 * v[3] / v[2]}px;max-width:none;max-height:none`; if (!box) { box = document.createElement('div'); box.style.cssText = 'position:fixed;left:0;top:0;width:0;height:0;overflow:hidden;visibility:hidden;pointer-events:none'; box.setAttribute('aria-hidden', 'true'); document.body.appendChild(box); } box.appendChild(k); S[i] = k; });
    const T = []; let seen = false; S.forEach(s => { const f = flat(s); if (f) { seen = true; T.push(...f); } }); if (!seen) { if (box) box.remove(); return null; }
    const old = R0 && R0.box; R0 = { el, key, S, T, box, disc: sets(T, 'disc'), cube: sets(T, 'cube'), bar: bars(T), like: alike(T), art: {} }; R0.dot = R0.disc.length || R0.cube.length ? [] : blackDots(S, el.textContent || ''); if (old) old.remove(); return R0;
  }
  /* ---------------- 1. things */
  // a thing's drawing as a list of shapes and places, without size and color: the same drawing on the slide has the same list
  const near = (a, b) => a.length === b.length && a.every((v, i) => v[0] === b[i][0] && [1, 2, 3, 4].every(j => Math.abs(v[j] - b[i][j]) < .06));
  const listB = (E, B) => { const x = Math.min(...B.map(b => b.left)), y = Math.min(...B.map(b => b.top)), W = Math.max(...B.map(b => b.right)) - x, H = Math.max(...B.map(b => b.bottom)) - y; return W && H ? B.map((b, i) => [E[i].tagName, (b.left - x) / W, (b.top - y) / H, b.width / W, b.height / H]) : null; }, shapeList = E => listB(E, E.map(e => e.getBoundingClientRect()));
  const pen = E => E.map(e => e.tagName === 'path' ? (e.getAttribute('d') || '').replace(/[^a-z]|e-?\d/gi, '').toUpperCase() : '').join();      // how its lines go (M L Q Z): a shirt and a bowl have so few shapes that others pass for them
  const LIST = {};
  function listOf(k) {
    if (!ART[k]) k = 'solid ' + k; if (LIST[k]) return LIST[k]; if (!ART[k]) return { L: [], own: '', pen: '', at: -1 }; const d = document.createElement('div'); d.style.cssText = 'position:absolute;left:0;top:0;width:200px;height:200px;visibility:hidden;pointer-events:none';
    d.innerHTML = `<svg viewBox="0 0 100 100" width="200" height="200">${ART[k][1].replace(/§/g, '#0a0b0c')}</svg>`; document.body.appendChild(d);
    const E = [...d.querySelectorAll('rect,circle,ellipse,polygon,path,line')], L = shapeList(E); let own = '', A = .2; (L || []).forEach((q, i) => { const c = hex(E[i].getAttribute('fill') || getComputedStyle(E[i]).fill); if (q[3] * q[4] > A && name(c)) { A = q[3] * q[4]; own = c; } }); d.remove(); return LIST[k] = { L: L || [], own, pen: pen(E), at: E.findIndex(e => e.getAttribute('fill') === '#0a0b0c') };
  }
  // 'car~2' is one more drawing of a car that some slides use: they are all a car
  const base = k => k === 'bear' ? 'teddy' : k.replace(/~\d+$/, ''), KEYS = {}; Object.keys(ART).forEach(k => { const b = base(k); (KEYS[b] = KEYS[b] || []).push(k); }); let ORDER = null;
  // every picture of a thing on the slide, in the order they stand: { k: 'car', d: its drawing in ART, c: its color, i: number of its first shape }. R.un: the shapes that are no part of one
  function found() {
    const R = read(); if (!R) return []; if (R.fo) return R.fo; const out = []; R.un = [];
    ORDER = ORDER || Object.keys(ART).map(k => { const q = listOf(k); return { k, L: q.L, pen: q.pen, at: q.at, tags: q.L.map(v => v[0]).join() }; }).filter(q => q.L.length > 1).sort((a, b) => b.L.length - a.L.length);
    R.S.forEach((s, si) => { const E = [...s.querySelectorAll('rect,circle,ellipse,polygon,path,line')].filter(e => !e.closest('defs, clipPath')); if (E.length > 1200) return; const used = new Set(), T = E.map(e => e.tagName), all = T.join() + ',', B = E.map(e => e.getBoundingClientRect());
      ORDER.forEach(({ k, L, at, tags, pen: P }) => { const n = L.length; if (n > E.length || !all.includes(tags + ',')) return;
        for (let i = 0; i + n <= E.length; i++) { if (used.has(i) || T[i] !== L[0][0] || used.has(i + n - 1)) continue; if (L.some((v, j) => v[0] !== T[i + j])) continue; const G = E.slice(i, i + n), g = listB(G, B.slice(i, i + n)); if (!g || !near(g, L) || /^(shirt|bowl)$/.test(k) && P !== pen(G)) continue;
          out.push({ k: base(k), d: k, c: at < 0 ? '' : hex(G[at].getAttribute('fill')) || hex(getComputedStyle(G[at]).fill), i: si * 2000 + i, e: E[i] }); const Z = B.slice(i, i + n); (R.at = R.at || []).push({ x: Math.min(...Z.map(b => b.left)), y: Math.min(...Z.map(b => b.top)), r: Math.max(...Z.map(b => b.right)), b: Math.max(...Z.map(b => b.bottom)) }); for (let j = i; j < i + n; j++) used.add(j); i += n - 1; } });
      E.forEach((e, i) => { if (!used.has(i)) R.un.push(e); }); });
    return R.fo = out.sort((a, b) => a.i - b.i);
  }
  // the color this thing has on the slide ('' = it is not there)
  const colorOf = k => { const q = found().find(z => z.k === k && z.c); return q ? q.c : k === 'star' || k === 'heart' ? shapeCol(k) : ''; };
  // the things on the slide: [{ k: 'bird', n: 5, c: its color }], each picture counted once
  function things() {
    const R = read(); if (!R) return []; if (R.th) return R.th; const out = [];
    R.each = [];
    found().forEach(q => { const k = q.k.replace(/^solid /, ''); R.each.push({ k, c: q.c, e: q.e }); const o = out.find(z => z.k === k && z.c === q.c); if (o) o.n++; else out.push({ k, n: 1, c: q.c }); }); return R.th = out;
  }
  /* the flat shapes on the slide by name, in order: [{ k: 'triangle', c: its color }] (white for one that is only a line). A card or a frame round other things is no shape */
  const len = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  function corners(e) {
    if (e.tagName === 'polygon') { const v = (e.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number), P = []; for (let i = 0; i + 1 < v.length; i += 2) P.push([v[i], v[i + 1]]); return P; }
    const d = e.getAttribute('d') || ''; if (/[^MLHVZmlhvz\d\s.,e-]/.test(d) || !/z\s*$/i.test(d)) return null; const P = []; let x = 0, y = 0;
    for (const m of d.matchAll(/([MLHVZmlhvz])([^MLHVZmlhvz]*)/g)) { const v = (m[2].match(/-?\d*\.?\d+(?:e-?\d+)?/g) || []).map(Number), C = m[1].toUpperCase(), r = m[1] !== C; if (C === 'Z') continue; if (C === 'M' && P.length) return null;
      if (C === 'H') v.forEach(a => { x = r ? x + a : a; P.push([x, y]); }); else if (C === 'V') v.forEach(a => { y = r ? y + a : a; P.push([x, y]); }); else for (let i = 0; i + 1 < v.length; i += 2) { x = r ? x + v[i] : v[i]; y = r ? y + v[i + 1] : v[i + 1]; P.push([x, y]); } }
    return P;
  }
  const NM = new WeakMap(), shapeName = e => { if (!NM.has(e)) NM.set(e, nameOf(e)); return NM.get(e); };
  function nameOf(e) {
    const t = e.tagName, a = k => parseFloat(e.getAttribute(k)) || 0; if (t === 'circle') return 'circle'; if (t === 'ellipse') { const k = a('rx') / a('ry'); return k > .94 && k < 1.06 ? 'circle' : 'oval'; }
    if (t === 'rect') { const w = a('width'), h = a('height'); return a('rx') > Math.min(w, h) * .3 ? '' : Math.abs(w - h) < Math.max(w, h) * .04 ? 'square' : 'rectangle'; }
    if (t === 'path' && /^M[^A-Za-z]*(?:[CcQqAaSsLl][^A-Za-z]*){2,8}[Zz]?\s*$/.test(e.getAttribute('d') || '') && /[CcQqAa]/.test(e.getAttribute('d'))) return heart(e) ? 'heart' : '';
    let P = t === 'polygon' || t === 'path' ? corners(e) : null; if (!P) return ''; P = P.filter((p, i) => len(p, P[(i + 1) % P.length]) > .01); const n = P.length; if (n < 3 || n > 12) return '';
    const S = P.map((p, i) => len(p, P[(i + 1) % n])), mx = Math.max(...S), eq = (x, y) => Math.abs(x - y) < mx * .04; if (n === 3) return 'triangle'; if (n === 6 || n === 5 || n === 8) { let s = 0; P.forEach((p, i) => { const q = P[(i + 1) % n], r = P[(i + 2) % n]; s += Math.sign((q[0] - p[0]) * (r[1] - q[1]) - (q[1] - p[1]) * (r[0] - q[0])); }); return Math.abs(s) === n ? { 5: 'pentagon', 6: 'hexagon', 8: 'octagon' }[n] : ''; }
    if (n === 10) { const cx = P.reduce((q, p) => q + p[0], 0) / 10, cy = P.reduce((q, p) => q + p[1], 0) / 10, R = P.map(p => len(p, [cx, cy])); return R.every((r, i) => (r > R[(i + 1) % 10]) === (i % 2 === (R[0] > R[1] ? 0 : 1))) ? 'star' : ''; }
    if (n !== 4) return ''; const D = P.map((p, i) => { const q = P[(i + 1) % 4]; return [(q[0] - p[0]) / S[i], (q[1] - p[1]) / S[i]]; }), par = (u, v) => Math.abs(u[0] * v[1] - u[1] * v[0]) < .05, right = Math.abs(D[0][0] * D[1][0] + D[0][1] * D[1][1]) < .05, p1 = par(D[0], D[2]), p2 = par(D[1], D[3]);
    if (p1 && p2) return right ? (eq(S[0], S[1]) ? 'square' : 'rectangle') : eq(S[0], S[1]) ? 'rhombus' : 'parallelogram'; if (p1 || p2) return 'trapezoid'; return eq(S[0], S[1]) && eq(S[2], S[3]) || eq(S[1], S[2]) && eq(S[3], S[0]) ? 'kite' : '';
  }
  // a heart: two round tops with a dip between them, and one point at the bottom
  function heart(e) { try { const b = e.getBBox(); if (b.width < b.height * .75 || b.width > b.height * 1.4) return false; const n = e.getTotalLength(), P = Array.from({ length: 41 }, (_, i) => { const p = e.getPointAtLength(n * i / 40); return [(p.x - b.x) / b.width, (p.y - b.y) / b.height]; }), near2 = (x, y, r) => P.some(p => len(p, [x, y]) < r); return near2(.5, 1, .06) && near2(.25, .02, .1) && near2(.75, .02, .1) && P.some(p => Math.abs(p[0] - .5) < .06 && p[1] > .1 && p[1] < .4) && !P.some(p => p[1] > .9 && Math.abs(p[0] - .5) > .2); } catch (x) { return false; } }
  const SKIN = /^#(f2c9a0|e9b98f|f1c9a0|e6b98a|c98a5a)$/;      // a round face is no circle, and the body under it no triangle
  function shapes() {
    const R = read(); if (!R) return []; if (R.sh) return R.sh; found(); const V = R.S.reduce((a, s) => { const b = s.getBoundingClientRect(); return a + b.width * b.height; }, 0);
    const B = R.un.map(e => { const b = e.getBoundingClientRect(), st = getComputedStyle(e), f = hex(st.fill); return { e, b, z: b.width * b.height, f, s: hex(st.stroke), o: f || hex(st.stroke) }; }).filter(q => q.z > Math.max(60, V * .0012) && q.o && Math.min(q.b.width, q.b.height) > 6);
    const hold = (q, i, f) => B.some((r, j) => j > i && f(r) && r.z < q.z * .8 && r.b.left + r.b.width / 2 > q.b.left && r.b.left + r.b.width / 2 < q.b.right && r.b.top + r.b.height / 2 > q.b.top && r.b.top + r.b.height / 2 < q.b.bottom), L = B.filter((q, i) => !hold(q, i, r => !name(q.f) || name(r.f) && name(r.f) !== name(q.f))).map((q, i) => ({ k: shapeName(q.e), c: q.f || '#ffffff', z: q.z, cube: hold(q, B.indexOf(q), r => shapeName(r.e) === 'square'), b: q.b })).filter(q => q.k), mx = Math.max(0, ...L.map(q => q.z));
    const F = L.filter(q => SKIN.test(q.c)), by = q => F.some(f => f !== q && q.b.left < f.b.right && q.b.right > f.b.left && q.b.top < f.b.bottom + 3 && q.b.bottom > f.b.top - 3);
    return R.sh = L.length > 40 ? [] : L.filter(q => (q.z > mx * .06 || /^(star|heart)$/.test(q.k)) && !F.includes(q) && !by(q));
  }
  // the color of the slide's triangle ('' = there is none): c = the color asked for ("the red triangle"), the i-th of them when there are n
  function shapeCol(k, c, i, n) {
    let L = shapes().filter(q => q.k === k); if (c) { const w = name(kit[hex(c)] || c); L = L.filter(q => name(q.c) === w); } if (L.some(q => name(q.c))) L = L.filter(q => name(q.c)); return !L.length ? '' : (L.length === n && L[i] || L[0]).c;
  }
  // the one kind of picture on the slide, when there are n of it (for a counting tool that has no picture named)
  const oneKind = n => { const t = things(), k = [...new Set(t.map(q => q.k))]; return k.length === 1 && t.reduce((a, q) => a + q.n, 0) === n ? k[0] : ''; };
  // the picture a counting tool uses for its n things. One the slide or the problem has stays; else the slide's own: its one kind when there are n of
  // it, or plain counters when it shows n dots or counters (stars for the 3 dots of a die are not the same thing)
  function kindFor(k, n) {
    const S = read(); k = String(k || 'counter').toLowerCase(); if (!S) return k; const T = things(), q = k in ALIAS ? ALIAS[k] : k, b = q.replace(/s$/, ''); if (T.some(t => t.k === q) || (k !== 'counter' && b && probText(S).toLowerCase().includes(b.slice(0, 5)))) return k;
    const o = oneKind(n) || oneKind(2 * n); if (o) return o; if (k === 'counter' || T.length || !ART[q]) return k; const sum = L => L.reduce((a, g) => a + g.k, 0); return sum(S.disc) === n || sum(S.dot) === n || /\b(fingers?|dots?|counters?)\b/i.test(probText(S)) ? 'counter' : k;
  }
  // the color of n cubes or counters: the set of n on the slide, or the color the problem names ("Count only the yellow cubes")
  function setCol(k, n) { const S = read(); if (!S || !/^(cube|counter)s?$/.test(k)) return ''; const A = /^cube/.test(k) ? S.cube : S.disc, L = A.filter(g => g.k === n), t = probText(S).toLowerCase(), N = A.filter(q => new RegExp(`\\b${q.n} ${k}`).test(t)), g = N.length === 1 ? N[0] : L.length === 1 ? L[0] : null; if (g || A.length || /^counter/.test(k)) return g ? g.c : ''; const Q = things().filter(q => q.k === 'cube'); return Q.length === 1 ? Q[0].c : ''; }
  // the colors of the things of one kind, one by one, when they are not all the same (5 beanbags in 5 colors)
  function eachOf(k) { const S = read(); if (!S) return null; things(); k = k in ALIAS ? ALIAS[k] : k; const L = (S.each || []).filter(t => t.k === k && t.c).sort((a, b) => a.e.compareDocumentPosition(b.e) & 4 ? -1 : 1).map(t => t.c === (ART[k] || [])[0] ? t.c.slice(0, 6) + (t.c[6] === 'f' ? 'e' : (parseInt(t.c[6], 16) + 1).toString(16)) : t.c); return new Set(L).size > 1 ? L : null; }      // (one step off the drawing's own color: art() takes that one for "none asked")
  const ALIAS = { mug: 'cup', bear: 'teddy', tin: 'can', ladybird: 'ladybug', candy: 'sweet', starfish: '', palmtree: 'palm' };
  const kit = {}; [['red', '#e5484d #e53935 #e04b3c'], ['blue', '#3b7dd8 #3b82f6 #4a90e2 #1e6fd9'], ['green', '#2fb36b #3fae5a #5cb85c'], ['yellow', '#f5c518 #fdd835 #f5d04a'], ['orange', '#f28c28 #f5a623'], ['purple', '#9b59b6'], ['pink', '#ec7fb0 #ec4f9b'], ['brown', '#9c6b3f #a9713d #c98d4a']].forEach(([n, l]) => l.split(' ').forEach(h => { kit[h] = PAINT[n]; }));
  // the colors the kit gives a thing when nobody asks for one: they count as 'no color asked'
  const DEF = { apple: '#e5484d #e53935', ball: '#3b7dd8 #3b82f6', car: '#e5484d #e53935', teddy: '#9c6b3f', star: '#f5c518', flower: '#ec7fb0', fish: '#f28c28', cup: '#3b7dd8', spoon: '#2fb36b', sock: '#9b59b6', leaf: '#2fb36b', marble: '#3b7dd8', button: '#2fb36b', cookie: '#c98d4a', beanbag: '#f28c28', bun: '#e0a95a', duck: '#f5c518', chick: '#f5d04a', frog: '#2fb36b #3fae5a', shell: '#f4b6a6', strawberry: '#e5484d', pencil: '#f28c28', brick: '#c0533a', cat: '#f28c28 #f2a65a', dog: '#c98a4a #c98d4a', bird: '#4a90e2 #6db3e8', balloon: '#e53935 #e5484d', sweet: '#ec4f9b #ec7fb0', shoe: '#3b7dd8', pear: '#a8cf5a', seat: '#7fb9e2', bone: '#fff6e0', orange: '#f28c28', hat: '#9b59b6', book: '#3b7dd8' };
  // one color of a drawing changes, and with it the light and dark sides of that color (solids, boxes)
  const hsl = h => { const [r, g, b] = rgb(h).map(v => v / 255), M = Math.max(r, g, b), m = Math.min(r, g, b), d = M - m, l = (M + m) / 2; return [!d ? 0 : 60 * (M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4), !d ? 0 : d / (1 - Math.abs(2 * l - 1)), l]; };
  const ofHsl = (h, s, l) => { const a = s * Math.min(l, 1 - l), f = n => { const k = (n + h / 30) % 12; return Math.round(255 * (l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)))).toString(16).padStart(2, '0'); }; return '#' + f(0) + f(8) + f(4); };
  function dye(a, to) {
    let h = a[1]; if (a[2] && to !== a[0]) { const m = hsl(a[0]), t = hsl(to); h = h.replace(/#[0-9a-f]{6}\b/gi, x => { const q = hsl(x); if (q[1] < .15 || Math.min(Math.abs(q[0] - m[0]), 360 - Math.abs(q[0] - m[0])) > 25) return x; return ofHsl(t[0], t[1], q[2] > m[2] ? t[2] + (1 - t[2]) * (q[2] - m[2]) / (1 - m[2]) : t[2] * q[2] / m[2]); }); }
    return h.replace(/§/g, to);
  }
  // the slides' drawing of a thing, or null. c: a color the problem asks for ("red button"); none = the color it has on the slide.
  // Two cars on the slide: i = which one
  function art(k, c, i) {
    k = String(k == null ? '' : k).toLowerCase(); if (k in ALIAS) k = ALIAS[k]; if (!ART[k]) return null;
    c = hex(c); const L = found().filter(q => q.k === k); if (c === ART[k][0] || c === '#c98b4a' || (DEF[k] || '').includes(c || '-') && !(i == null && L.some(q => name(q.c) === name(kit[c] || c)) && L.some(q => name(q.c) !== name(kit[c] || c)))) c = ''; const to = c && (kit[c] || c), q = (to && L.find(z => name(z.c) === name(to))) || (!to && L[i || 0]) || L[0], a = ART[q ? q.d : k];
    return a[0] ? dye(a, to ? (q && name(q.c) === name(to) ? q.c : to) : (q && q.c) || colorOf(k) || a[0]) : a[1];
  }
  // a 3D shape as it stands on the slide, or null
  const SOLID = { 'rectangular prism': 'cuboid', 'square pyramid': 'pyramid' }, solid = (k, c, i) => { k = 'solid ' + (SOLID[k] || k); return found().some(q => q.k === k) ? art(k, c, i) : null; };
  const has = k => { k = String(k == null ? '' : k).toLowerCase(); return !!ART[k in ALIAS ? ALIAS[k] : k]; };
  const main = k => { k = String(k == null ? '' : k).toLowerCase(); const a = ART[k in ALIAS ? ALIAS[k] : k]; return a ? a[0] || '#c98b4a' : ''; };
  // every thing as a function of its color, like the kit's own lists; the picture counters' list (tools2.js) uses them at once
  const icons = {}; Object.keys(KEYS).forEach(k => { if (!/^solid /.test(k)) icons[k] = c => art(k, c); });
  const I2 = (window.AwsajTools2 || {}).ICON; if (I2) Object.keys(I2).forEach(k => { if (icons[k]) I2[k] = icons[k]; }); if (I2 && icons.bus) { I2.bus = icons.bus; const K = window.AwsajTools2.KIND_COL; if (K) K.bus = K.bus || ART.bus[0]; }
  // "a red one" in a pattern of colors, as the slide has it: a red counter, a red star, a red button (100 x 100). null = a cube, or nothing red there
  const LINE = `stroke="${INK}" stroke-width="4" stroke-linejoin="round"`, FLAT = { circle: c => `<circle cx="50" cy="50" r="42" fill="${c}" ${LINE}/>`, triangle: c => `<path d="M50 10L92 86H8Z" fill="${c}" ${LINE}/>`, square: c => `<rect x="12" y="12" width="76" height="76" fill="${c}" ${LINE}/>`, rectangle: c => `<rect x="5" y="24" width="90" height="52" fill="${c}" ${LINE}/>` };
  function oneOf(col) {
    const t = things().filter(q => q.c), ks = [...new Set(t.map(q => q.k))]; if (ks.length === 1 && has(ks[0]) && t.some(q => name(q.c) === col)) return art(ks[0], PAINT[col]);
    const h = shapes().filter(q => name(q.c) === col), q = h[0]; return !q || h.some(z => z.cube) || h.some(z => z.k !== q.k) ? null : FLAT[q.k] ? FLAT[q.k](q.c) : has(q.k) ? art(q.k, q.c) : null;
  }
  /* a set-up that names other things than the slide ("3 teddies", the slide has 3 cats) takes the slide's own things.
     L: [{ kind, n, color, size }] -> the same list with the slide's things, or null (no change) */
  const word = k => String(k == null ? '' : k).toLowerCase(), key = k => { k = word(k); return k in ALIAS ? ALIAS[k] : k; };
  function instead(L) {
    const R = read(); if (!R || !L.length) return null; const t = things().filter(q => has(q.k)), num = q => +q.n || 1, sum = l => l.reduce((a, q) => a + num(q), 0), n = sum(L), N = sum(t), is = q => t.some(z => z.k === key(q.kind)) || /^(star|heart)$/.test(word(q.kind)) && !!shapeCol(word(q.kind)), as = q => ({ kind: q.k, n: q.n, color: q.c }), kinds = [...new Set(t.map(q => q.k))];
    if (t.length) {
      const hue = q => name(kit[hex(q.color)] || PAINT[word(q.color)] || q.color);
      // yellow apples in the set-up, red ones on the slide, and the problem asks for no color: red
      const txt = probText(R).toLowerCase(), paintAs = q => { const w = hue(q), z = t.filter(x => x.k === key(q.kind)), c = z.length === 1 ? z[0].c : z.length ? '' : shapeCol(word(q.kind)); return !q.color || !c || name(c) === w || L.filter(x => key(x.kind) === key(q.kind)).length > 1 || new RegExp(`\\b${w}\\b`).test(txt) ? q : Object.assign({}, q, { color: c }); };
      if (L.every(is)) return L.some(q => paintAs(q) !== q) && !(L.length > 1 && n < N) ? L.map(paintAs) : L.length > 1 && n < N && N <= 12 && kinds.length > new Set(L.map(q => key(q.kind))).size && L.every(q => t.some(z => z.k === key(q.kind) && z.n === num(q))) ? t.map(as) : null;      // the slide has a duck too
      if (t.length === 1) return L.map(q => Object.assign({}, q, { kind: t[0].k, color: t[0].c }));      // two balls, a big and a small one: two dogs
      // each of its things is one of the slide's: the same kind, or as many of them (and the same color, if there is a choice)
      const free = t.slice(), take = f => { const i = free.findIndex(f); return i < 0 ? null : free.splice(i, 1)[0]; }, M = L.map(q => take(z => z.k === key(q.kind) && z.n === num(q)));
      [q => z => z.n === num(q) && name(z.c) === hue(q), q => z => z.n === num(q)].forEach(f => L.forEach((q, i) => { M[i] = M[i] || take(f(q)); }));
      if (M.every(Boolean)) return L.length > 1 && N <= 12 ? t.map(as) : M.map((q, i) => Object.assign({}, L[i], as(q)));
      if (L.length > t.length) return M.some(Boolean) ? L.map((q, i) => M[i] ? Object.assign({}, q, as(M[i])) : q) : null;      // a group with no picture we know stays
      return (L.length > 1 || n === 1 || n === N) && N <= 12 ? t.map(as) : null;
    }
    if (!L.every(q => /^(cube|counter|ball)$/.test(word(q.kind)))) return null;
    // counters and flat shapes: circles on the slide are counters here, not cubes
    const a = shapes(), h = a.filter(q => name(q.c)), G = []; h.forEach(q => { const k = q.cube ? 'cube' : q.k, g = G.find(z => z.k === k && z.c === q.c); if (g) g.n++; else G.push({ k, c: q.c, n: 1 }); });
    const v = l => l.map(num).sort().join(), kn = k => k === 'circle' ? 'counter' : k; if (G.length && G.length < 7 && !G.some(q => q.k === 'cube') && (v(G) === v(L) || sum(G) === n)) return G.map(q => ({ kind: kn(q.k), n: q.n, color: q.c }));
    // beads to color: as many counters as the set-up says, in the slide's red and blue
    const one = [...new Set((h.length ? h : a).map(q => q.k))]; return one.length === 1 && one[0] === 'circle' ? L.map(q => { const c = h.find(z => name(z.c) === name(kit[hex(q.color)] || PAINT[word(q.color)] || q.color)); return Object.assign({}, q, { kind: 'counter', color: c ? c.c : q.color || PAINT.red }); }) : null;
  }
  /* "frog" and "not frog": what stands with the frogs only to be another thing is one of the slide's other things (changes `items`).
     The box's own things, and a slide that has them all, stay as they are */
  function others(items, groups, ans) {
    const g = groups.map(q => word(q)), n = g.findIndex(q => /^(not |no match|not the same|odd one out)/.test(q)); if (groups.length !== 2 || n < 0) return; const m = /^(?:not (?:an? )?|same as (?:the )?|the same as |matches the )?(\w+)$/.exec(g[1 - n]), of = m ? key(m[1]) : '', t = things().filter(q => has(q.k)); if (!of || !has(of) || !t.some(q => q.k === of)) return;
    const on = k => t.some(q => q.k === key(k)), free = t.map(q => q.k).filter((k, i, a) => a.indexOf(k) === i && k !== of && !items.some(x => key(word(x).split(' ').pop()) === k)); if (Array.isArray(ans) && items.some((x, i) => key(x) !== of && has(x) && +ans[i] !== n && ans[i] !== groups[n])) return;
    items.forEach((x, i) => { if (free.length && has(x) && key(x) !== of && !on(x)) items[i] = free.shift(); });
  }
  // a story ("5 apples, 2 more"): the slide's one kind of thing, and the colors of the first ones and of the others when the slide has two
  function story(item, a, b) {
    const t = things().filter(q => has(q.k)), ks = [...new Set(t.map(q => q.k))]; let k = key(item); if (!ks.includes(k)) { if (ks.length !== 1) return { item }; k = ks[0]; }
    const c = t.filter(q => q.k === k && q.c), x = c.length === 2 && a !== b ? c.find(q => q.n === a) : null, y = x && c.find(q => q !== x && q.n === b);
    return { item: k === key(item) ? item : k, cols: y ? [x.c, y.c] : c.length === 2 && a === b ? [c[0].c, c[1].c] : null };
  }
  /* ---------------- 2. colors */
  // the kit's soft and strong shades of its two part colors, which change together
  const SOFT = { '#e07a1f': ['#fbe3cf', '#ffd8b5', '#ffe3c7', '#fff1e3', '#fdeedc'], '#1e8a4c': ['#d8efdf', '#cdeedb', '#d3f1df', '#e6f6ec', '#e6f4df'], '#7b4fd1': ['#e6dcfa', '#e6dcfa', '#f1ebfd'] };
  // the part-whole mat's own shades of the two (counters, edges, the ones that came later)
  const MAT = { '#e07a1f': [['#f2a154', 0], ['#d9822b', 0], ['#f9cfa0', .5]], '#1e8a4c': [['#8cc47c', 0], ['#4e9a3e', 0]] };
  const WORDS = 'red|blue|green|yellow|orange|purple|pink|brown', ROLE = new RegExp(`\\b(?:${WORDS})(?= (?:tower|train|cube|block|counter)s?\\b)|(?<=\\bCount the )(?:${WORDS})(?= ?(?:ones ?)?:)|(?<=\\b(?:counters?|it) )(?:${WORDS})(?=\\.)|(?<=\\bThe )(?:${WORDS})(?= ones? (?:is|are) the other part)`, 'gi');
  // tool colors [{ c, n, k }] against the slide's: the same numbers -> pairs [from, to]. Two with one number go in order
  function pair(t, s, said) {
    // (a color the steps name goes first: "3 are yellow" with 3 blue ones too)
    const used = new Set(), P = []; t.forEach((g, a) => { const ok = (q, j) => !used.has(j) && q.k === g.k; let i = -1; if (a === t.length - 1 || t.filter(q => q.k === g.k).length === 1) s.forEach((q, j) => { if (ok(q, j) && said.has(q.n) && (i < 0 || said.at(q.n) > said.at(s[i].n))) i = j; }); if (i < 0) i = s.findIndex(ok); if (i >= 0) { used.add(i); P.push([g, s[i]]); } });
    const all = P.length === t.length; if (!P.length || !(all || P.some(([g]) => g.k > 1))) return null;
    return { P, score: P.length * 2 + (all ? 1 : 0) + (P.length === s.length ? 1 : 0), left: t.filter(g => !P.some(p => p[0] === g)) };
  }
  // the parts a part-whole model shows, from its numbers (its picture shows each counter twice: in the whole and in the part)
  const PARTC = ['#e07a1f', '#1e8a4c', '#7b4fd1', '#c99a06'];
  function partsOf(ctx) {
    const s = ctx.s, W1 = window.AwsajW1; let v = []; try { v = ctx.def.key === 'partmat' ? [s.a, s.b] : W1.solvePW(s.whole, s.parts, s.st || {}).parts.map(p => p.v); } catch (e) { return []; }
    v = v.map(x => x == null || x === '' ? NaN : +x); return v.length > 1 && v.length < 5 && v.every(x => Number.isInteger(x) && x >= 0 && x <= 20) && v.some(Boolean) ? v.map((k, i) => ({ c: PARTC[i], n: name(PARTC[i]), k })).filter(g => g.k) : [];
  }
  // lengths: as many of them, and longer is longer in both. stand: the slide's things stand on a floor
  function rank(t, s, stand) {
    if (t.length < 2 || t.length !== s.length || s.some(q => !q.n || (q.n === 'gray' && light(q.c) < .2))) return null;      // a black bracket or outline is not a thing's color: a black bar hides its number
    const eq = (a, b) => Math.abs(a - b) <= Math.max(a, b) * .04;
    const cmp = (L, i, j) => eq(L[i].k, L[j].k) ? 0 : Math.sign(L[i].k - L[j].k), ok = S => t.every((_, i) => t.every((__, j) => cmp(t, i, j) === cmp(S, i, j)));
    let S = s; if (!ok(S)) { const o = t.map((g, i) => i).sort((a, b) => t[a].k - t[b].k), z = s.slice().sort((a, b) => a.k - b.k); S = []; o.forEach((i, k) => { S[i] = z[k]; }); if (!ok(S)) return null; }
    // things of one color ("the shorter tree"): the tool's words say taller and shorter where they said a color
    const one = new Set(S.map(q => q.n)).size < S.length, up = stand ? 'tall' : 'long', K = t.map(g => g.k), c = cmp(t, 0, 1);
    if (one && S.every((q, i) => S.every((z, j) => q.n !== z.n || !cmp(t, i, j)))) return new Set(S.map(q => q.n)).size < 2 && t.length === 2 ? null : { P: t.map((g, i) => [g, S[i]]), score: 9, left: [], say: null };      // the same length and the same color
    if (one && (new Set(t.map(g => g.n)).size < t.length || t.length > 3 || t.some((_, i) => t.some((__, j) => i < j && !cmp(t, i, j))))) return null;
    return { P: t.map((g, i) => [g, S[i]]), score: 9, left: [], say: !one ? null : t.length === 2 ? [c > 0 ? up + 'er' : 'shorter', c > 0 ? 'shorter' : up + 'er'] : K.map(k => k === Math.max(...K) ? up + 'est' : k === Math.min(...K) ? 'shortest' : 'middle') };
  }
  // the words of the problem, without its answer
  const probText = S => { if (S.txt == null) { const k = S.el.cloneNode(true); k.querySelectorAll('.answer, .a, .aval, .wansv, svg, button, style, script').forEach(e => e.remove()); S.txt = (k.textContent || '').replace(/\s+/g, ' '); } return S.txt; };
  const picOf = ctx => ctx.v && ctx.v.box && ctx.v.box.querySelector('svg');
  // tools whose counters or cubes stand for the things on the slide, and tools that show their lengths
  const COUNT = /^(tenframe|counters|countmat|dotcards|dice|partwhole|partmat|cube|equalgroups|array|factorpairs|sharemat|share|compare|matchline|storymat|factfamily)$/, LONG = /^(cube|barchart|barmodel|compare)$/;
  const MINE = /^(tenframe|counters|countmat|dotcards|dice|partwhole|partmat|factfamily|array|factorpairs)$/;      // the ones whose parts may all take one color, with a ring for the second
  // the drawn steps of button 4 and up (tk/extrawork.js, extra_*.js): their counters and cubes, each color as one group. true: its colors are settled
  const WORK = /^(objects|numbertrack|cubes|tenframe|counters|countmat|dotcards|cube|equalgroups|sharemat|share|compare|matchline)$/, ALIKE = { bear: 'teddy', teddy: 'teddy', ladybird: 'ladybug', leave: 'leaf' };
  const stem = w => { const k = String(w).toLowerCase().replace(/[^a-z ]/g, '').trim().split(' ').pop().replace(/(ss|sh|ch|x)es$/, '$1').replace(/([^s])s$/, '$1').replace(/y$/, 'ie'); return ALIKE[k] || k; };
  // the color of everything beside a name on the slide (Ali: 5 green cubes), '' = none or more than one
  function rowCol(S, w) {
    for (const v of S.S) for (const e of v.querySelectorAll('text')) { if (e.textContent.trim().toLowerCase() !== w) continue; const b = e.getBoundingClientRect(), y = (b.top + b.bottom) / 2, L = S.T.filter(t => t.x > b.right - 2 && t.y < y && t.b > y && t.h < b.height * 5 && light(t.c) < .86); if (L.length && L.every(t => t.n === L[0].n)) return L[0].c; }
    return '';
  }
  // a counter, a cube or a tower of cubes, not a drawn apple or mug
  const plain = g => { if (!g) return false; const L = [...g.querySelectorAll(SHAPES)]; return L.length < 3 || L.every(e => e.tagName === 'rect'); };
  function learnWork(ctx, each) {
    const S = read(); if (!S) return false;
    const say = ctx.dplan.steps.map(z => String(z.say)).join(' ').replace(/<[^>]*>/g, ' ').toLowerCase(), G = [];      // G: the tool's colors, with the place and the row name of each
    each(() => {
      const v = picOf(ctx); if (!v || !v.querySelector('[data-wk]')) return; const T = (flat(v) || []).filter(t => (t.k === 'disc' || t.k === 'cube' && ctx.def.key !== 'numbertrack') && light(t.c) < .86 && plain(t.e.closest('[data-wk]'))), mx = Math.max(0, ...T.map(t => t.z)); if (!T.length) return;
      const N = [...v.querySelectorAll('text')].map(e => ({ w: e.textContent.trim(), b: e.getBoundingClientRect() })).filter(q => /[a-z]{2}/i.test(q.w));
      const now = []; T.filter(t => t.z > mx * .6).forEach(t => { let g = now.find(q => q.c === t.c); if (!g) now.push(g = { c: t.c, n: t.n, t: t.k, k: 0, L: [] }); g.k++; g.L.push(t); });
      now.forEach(g => { const x = Math.min(...g.L.map(t => t.x)), y = Math.min(...g.L.map(t => t.y)), b = Math.max(...g.L.map(t => t.b)), e = Math.max(...g.L.map(t => t.r)), l = N.find(q => q.b.right <= x + 4 && (q.b.top + q.b.bottom) / 2 > y && (q.b.top + q.b.bottom) / 2 < b) || N.find(q => q.b.top > b - 4 && (q.b.left + q.b.right) / 2 > x && (q.b.left + q.b.right) / 2 < e && !N.some(z => z !== q && Math.abs(z.b.top - q.b.top) < 6 && z.b.right > x && z.b.left < e)); if (l) { g.lab = l.w.replace(/:?\s*\d*$/, '').toLowerCase(); g.w = stem(l.w.replace(/[:\d].*$/, '')); g.low = /^[a-z]{3,}s(?=:|$)/.test(l.w); } });
      // two colors that touch (5 and 1 more on one ten frame) are two parts, not two groups
      const touch = (g, h) => !g.L.every(p => h.L.every(q => Math.max(q.x - p.r, p.x - q.r, q.y - p.b, p.y - q.b) > mx * .2));
      now.forEach(g => { let o = G.find(q => q.c === g.c); if (!o) G.push(o = { c: g.c, n: g.n, t: g.t, k: 0, by: new Set() }); o.k = Math.max(o.k, g.k); o.p = Math.min(...g.L.map(t => t.x + t.y * 9)); o.w = o.w || g.w; o.lab = o.lab || g.lab; o.low = o.low || g.low; now.forEach(h => { if (h !== g && touch(g, h)) o.by.add(h.c); }); });
    });
    if (!G.length || G.length > 6 || G.some(g => new RegExp(`\\b${g.n}\\b`).test(say))) return false;
    const th = things().map(q => ({ c: q.c || listOf(q.k).own, k: q.n, w: q.k === 'apple' && name(q.c) === 'orange' ? 'orange' : stem(q.k) })).map(q => Object.assign(q, { n: name(q.c) })).filter(q => q.n), set = to => { const M = {}, W = {}; G.forEach((g, i) => { if (to[i] && to[i].c !== g.c) { M[g.c] = to[i].c; if (to[i].n !== g.n) W[g.n] = to[i].n; } }); if (Object.keys(M).length) { ctx.sl = { M, W }; paintVars(ctx); watch(ctx); } return true; };
    // the rows have names: balls take the color of the slide's balls
    const by = G.map(g => { const L = g.w ? th.filter(q => q.w === g.w) : []; const f = g.w === 'circle' ? S.disc : /^(cube|square)$/.test(g.w || '') ? S.cube : []; if (!L.length && f.length === 1) return f[0]; const c = !L.length && g.low ? colorOf(g.w) : ''; return L.length && L.every(q => q.n === L[0].n) ? L[0] : name(c) ? { c, n: name(c) } : null; }); if (by.every(Boolean)) return set(by);
    // or the names stand on the slide too (Swim, Run, Jump; Ali, Sara): the color of that row or bar. A second color in one tower (2 more) stays apart
    const main = G.filter((g, i) => g.lab && !G.some((h, j) => h.lab === g.lab && (h.k > g.k || h.k === g.k && j < i))), at = main.length > 1 && G.every(g => g.lab) ? barCols(main.map(g => g.lab)) || main.map(g => rowCol(S, g.lab)) : [];
    const free = (g, L) => { if (!L.includes(g.n)) return g; const n = ['yellow', 'orange', 'blue', 'green'].find(x => !L.includes(x)); return { n, c: PAINT[n] }; };
    if (at.length && at.every(Boolean)) { const L = at.map(c => name(c)); return set(G.map(g => { const i = main.indexOf(g); return i < 0 ? free(g, L) : { c: at[i], n: L[i] }; })); }
    // a row of things that have no color on the slide (gray spoons, worms still to draw) keeps the tool's color
    if (G.some((g, i) => g.low && !by[i])) { const L = by.filter(Boolean).map(q => q.n); return set(G.map((g, i) => by[i] || free(g, L))); }
    // a ten and some ones: the rod and the cubes of the slide
    const rod = byColor(S.bar.filter(q => q.n && !S.cube.some(z => z.n === q.n))), ones = S.cube.length !== 1 ? -1 : G.length === 2 && G[0].k === G[1].k ? (rod.length && G[0].k === S.cube[0].k ? +(S.cube[0].x < S.bar.find(q => q.n === rod[0].n).x === G[0].p > G[1].p) : -1) : G.map(g => g.k).lastIndexOf(S.cube[0].k); if (G.length === 2 && rod.length === 1 && ones >= 0 && G[1 - ones].k % 10 === 0) return set(G.map((g, i) => i === ones ? S.cube[0] : rod[0]));
    const more = th.concat(byColor(alike(S.T, S.at || [])).filter(q => !th.some(g => g.n === q.n))), same = [S.cube, S.disc, more].find(L => L.length === G.length && G.every((g, i) => L[i].k === g.k)), only = G.length > 1 && new Set(G.map(g => g.k)).size === G.length ? G.map(g => more.filter(q => q.k === g.k)) : [];
    if (same) return set(same); if (only.length && only.length === more.length && only.every(L => L.length === 1)) return set(only.map(L => L[0]));
    // marbles and cubes: each kind has its own color
    if (G.length === 2 && G[0].t !== G[1].t && S.disc.length === 1 && S.cube.length === 1) return set(G.map(g => S[g.t][0]));
    let all = [S.disc, S.cube, th].flat(); if (all.length && G.length > 1) all.push(...S.bar.filter(q => q.n)); const sum = G.reduce((a, g) => a + g.k, 0), apart = G.every(g => !g.by.size);
    // no counter, cube or known picture: things that look alike, but not the two fields the white sheep stand in
    if (!all.length && S.dot.length) return false;
    if (!all.length && S.like.length) { const wide = Math.max(...S.S.map(v => v.getBoundingClientRect().width)); if (Math.max(...S.like.map(t => t.w)) > wide * .3) return true; all = byColor(S.like); }
    if (!all.length) return false;
    // everything to count on the slide has one color. Parts that touch stay two colors: only the first one takes it
    const one = all.every(q => q.n === all[0].n) ? all[0] : [S.cube, S.disc].map(L => L.find(q => q.k === sum && sum > 3)).find(Boolean);
    if (one && light(one.c) > .86) return true;      // a pale box to write in
    if (one && apart) return set(G.map(() => one));
    if (one) { const on = []; return set(G.map(g => { if (on.some(h => h.by.has(g.c))) return free(g, [one.n]); on.push(g); return one; })); }
    // as many as on the slide in all: each one can take its own color (3 beanbags: red, red, yellow). Or every color is one of the slide's already
    if (S.disc.length > 1 && S.disc.reduce((a, q) => a + q.k, 0) === sum || th.length > 1 && th.reduce((a, q) => a + q.k, 0) === sum) return false;
    return G.length > 1 && apart && G.every(g => all.some(q => q.n === g.n));
  }
  // look at the tool's own steps (each: draw one step, quietly) and find its colors on the slide -> ctx.sl { M: { from: to }, W: { word: word } }
  function learn(ctx, each) {
    ctx.sl = null; paintVars(ctx); if (WORK.test(ctx.def.key) && /^x-/.test((ctx.dplan || {}).kind || '') && learnWork(ctx, each)) return; const isN = COUNT.test(ctx.def.key), isL = LONG.test(ctx.def.key); if (!isN && !isL) return;
    let S = read(); if (!S) return; if (/^(array|factorpairs)$/.test(ctx.def.key) && S.disc.length === 1 && S.disc[0].k === 1) S = Object.assign({}, S, { disc: [], like: [] });      // one circle round a number is not a counter
    // the colors the steps name for the slide's own things ("the yellow ball"), not for the tool's ("the red tower")
    const raw = ((ctx.dplan && ctx.dplan.steps) || []).map(z => String(z.say)).join(' ').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' '), text = raw.replace(ROLE, ''), said = new Set((text.toLowerCase().match(new RegExp(`\\b(${WORDS})\\b`, 'g')) || []));
    said.at = n => text.toLowerCase().lastIndexOf(n);
    const R = [], take = r => { if (r) R.push(r); return r; };
    // pictures of one kind count like counters of their color: 5 blue birds, 5 blue counters
    const th = things().map(q => { const c = q.c || listOf(q.k).own; return { c, n: name(c), k: q.n }; }).filter(q => q.n), like = isN ? byColor(S.like) : []; if (th.length && isN) th.push(...byColor(alike(S.T, S.at || [])).filter(q => !th.some(g => g.n === q.n)));
    const P = isN ? [S.disc, S.cube, th].filter(s => s.length) : [], mine = MINE.test(ctx.def.key);
    // no counter, cube or known picture: things that look alike (5 dates, 7 wavy counters); then black dots
    const guess = isN && !P.length && like.length && !things().length && !S.dot.length; if (guess) P.push(like); if (mine && S.dot.length) { if (/^(dice|dotcards)$/.test(ctx.def.key)) P.length = 0; if (!P.length) P.push(S.dot); }
    // "Color the others yellow": the steps say 3 are yellow, the slide has no yellow yet
    [...text.matchAll(new RegExp(`(\\d+) (?:are|is) (${WORDS})\\b`, 'g'))].forEach(m => P.forEach((s, i) => { if (!s.some(q => q.n === m[2])) P[i] = s.concat({ c: PAINT[m[2]], n: m[2], k: +m[1] }); }));
    // the problem's own words: "Color 6 red, 2 yellow, 2 blue" (nothing has a color on the slide yet)
    const asked = mine ? (el => { const L = []; [...el.matchAll(new RegExp(`\\b(\\d+) (${WORDS})\\b`, 'gi'))].forEach(m => { const n = m[2].toLowerCase(); if (!L.some(q => q.n === n)) L.push({ c: PAINT[n], n, k: +m[1] }); }); return L; })(probText(S)) : [];
    if (asked.length) { if (!P.length) P.push(asked); else P.forEach((s, i) => { const x = asked.filter(q => !s.some(g => g.n === q.n)); if (x.length) P[i] = s.concat(x); }); }
    // everything to count on the slide has one color: then so have the tool's things, however many it shows (box A of two boxes)
    const all = P.flat(), one = all.length && all.every(q => q.n === all[0].n) ? all[0] : null, pw = /^(partwhole|partmat|factfamily)$/.test(ctx.def.key), rows = /^(array|factorpairs)$/.test(ctx.def.key) && !/\b(split|add the parts)\b/i.test(raw);      // rows are seen without a ring; 5 columns and 1 more are not
    // the slide's things one by one, in the order they are drawn: 4 red and 2 yellow stay 4 and 2 on a ten frame that counts 5 and 1
    const row = mine && ctx.def.key !== 'countmat' && !one && P.length && !/\b(each|every|equal) groups?\b/i.test(raw) ? [S.T.filter(t => t.k === 'disc'), S.T.filter(t => t.k === 'cube'), S.like, (S.each || []).filter(t => t.c).sort((a, b) => a.e.compareDocumentPosition(b.e) & 4 ? -1 : 1)].map(L => { const mx = Math.max(0, ...L.map(t => t.z || 0)); return L.filter(t => (t.z || 0) >= mx * .6).map(t => t.c); }).filter(L => L.length > 1 && L.length < 21) : [];
    // "Make 5 counters green. The blue ones are the other part.": these two need 2 colors, and here blue is not the answer's
    const ANS = '#1857b8', split = /\b(counters?|it) green\./.test(raw);
    const TC = new Set(), match = t => { if (!split) t = t.filter(g => g.c !== ANS); if (!t.length || t.length > 4) return; t.forEach(g => TC.add(g.c)); const n = t.reduce((a, g) => a + g.k, 0), own = split || t.some(g => said.has(g.n));
      P.forEach(s => { let r = pair(t, s, said); if (guess && r && r.left.length) r = null; take(r);      // (4 arrows and 5 + 4 counters: the arrows are not the counters)
        if (!mine) { if (one && !own && t.length > 1 && ctx.def.key === 'equalgroups') { take({ P: t.map(g => [g, one]), score: 12, left: [], same: true }); return; }      // groups in turn orange and green: the slide's 3 hands have one color
          if (t.length === 2 && s.length === 1 && n === s[0].k) take({ P: t.map(g => [g, s[0]]), score: 4, left: [] }); return; }
        // things of one color on the slide, in parts in the tool (6 and 4 of the 10 strawberries; 4 balls and 1 more): the parts have that color too
        if (one && t.length > 1 && !own && (r || s.some(q => (guess ? q.k === n || q.k === n * 2 : q.k >= n) || (rows && !guess && q.k > 1) || (pw && (q.k === n || t.some(g => g.k === q.k)))))) take({ P: t.map(g => [g, one]), score: 12, left: [], same: true, ring: rows ? [] : t.slice(1).map(g => g.c) });
        // one color on the slide has as many as the tool shows in all (3 rows of 5 beside 15 red and 15 blue)
        const g1 = !one && !own && t.length > 1 && !(r && !r.left.length) && s.find(q => q.k === n && n > 3); if (g1) take({ P: t.map(g => [g, g1]), score: 7, left: [], same: true, ring: rows ? [] : t.slice(1).map(g => g.c) });
        // two plates with 2 red and 3 yellow each: the tool shows one of them
        [2, 3, 4].forEach(m => { if (!r && t.length > 1 && t.length === s.length) { const z = pair(t.map(g => Object.assign({}, g, { k: g.k * m })), s, said); if (z && !z.left.length) take(Object.assign(z, { P: z.P.map(([g, q]) => [t.find(x => x.c === g.c), q]), score: 5 })); } }); });
      if (one && t.length === 1 && !(guess && one.k !== t[0].k) && !(S.dot.length && S.dot[0].k === t[0].k && one.k !== t[0].k && one.n !== 'black')) take({ P: [[t[0], one]], score: 1, left: [] });
      const o = n > 1 && (split ? t.length === 1 : !own) && row.find(L => L.length === n); if (o) take({ P: [], O: o, of: t.map(g => g.c), score: t.length * 2, left: [] });
    };
    if (isN && pw) match(partsOf(ctx));
    // bars of a sum are not the two pictures of its story: only a problem about long, tall ... or the same proportions
    const isCmp = ctx.def.key === 'cube' && /\b(long|short|tall|high|height|length|bigger|smaller)/i.test(S.el.textContent || '');
    each(() => {
      if (ctx.def.key === 'cube' && ctx.s.work && (ctx.s.work.do === 'stack' || ctx.s.work.do === 'ratio' && ctx.s.work.cols)) return;      // these set-ups have the slide's colors already
      if (ctx.def.key === 'matchline' && !(ctx.s.dm && ctx.s.dm.m)) return;      // cards: each picture has its own color already
      const v = picOf(ctx); if (!v || v.querySelector('.sl-cut')) return; const T = flat(v); if (!T) return;
      const d = sets(T, 'disc'), q = sets(T, 'cube'), b = bars(T);
      if (isN) [d, q].forEach(t => { if (!pw || (t.length === 1 && !PARTC.includes(t[0].c))) match(t); });
      if (isL) [q.length > 1 ? q : b].forEach(t => { if (t.length < 2 || t.length > 6) return; const L = longs(S, t.length), like = Z => Z.length && t.every((g, i) => { const m = Math.max(...t.map(q => q.k)), M = Math.max(...Z.map(q => q.k)); return Z.some(q => Math.abs(q.k / M - g.k / m) < .12); }), by = isCmp || like(L); if (!by) return; if (take(L.length ? rank(t, L, L.stand || ctx.def.key === 'cube' && !/\blong/i.test(text)) : null) || S.bar.length > 1 && take(rank(t, S.bar, true)) || t.length !== 2) return;
        // "Draw a longer worm": the slide has only the one to beat
        const g = longs(S, 1)[0], up = /\b(?:draw|show|make|build)\b[^.?]*\b(longer|taller|shorter)\b[^.?]*\bthan\b/i.exec(S.el.textContent || ''), w = t[0].k > t[1].k ? 1 : 0; if (g && g.n && up && t[0].k !== t[1].k) { const i = /short/i.test(up[1]) ? 1 - w : w; take({ P: [[t[i], g]], score: 5, left: [t[1 - i]] }); } });
    });
    // things that already stand in the slide's own colors (a brown teddy, a yellow duck) do not swap them
    const own = new Set(th.map(q => q.c)); if (R.some(r => r.P.some(([g, q]) => own.has(g.c) && g.c !== q.c))) return;
    if (!R.length) return; R.sort((a, b) => b.score - a.score);
    const M = {}, W = {}, seen = new Set(), on = [], put = (g, c, n) => { if (seen.has(g.c)) return; seen.add(g.c); on.push(n); if (g.c === c) return; M[g.c] = c; if (g.n !== n) W[g.n] = n; (SOFT[g.c] || []).forEach((h, i) => { M[h] = tint(c, i === 1 ? .68 : i > 2 ? .84 : .8); }); const HT = { '#e07a1f': '#8a4308', '#1e8a4c': '#0f5a2f' }[g.c]; if (HT) M[HT] = darker(c); if (ctx.def.key === 'partmat') (MAT[g.c] || []).forEach(([h, k]) => { M[h] = k ? tint(c, k) : c; }); };
    // a row of the slide's own colors, counter by counter: the words' number boxes are gray then, not orange and green
    const rowOf = R[0].O || (R.find(q => q.O) || {}).O, inRow = () => { const of = [...new Set(R.filter(q => q.O === rowOf).flatMap(q => q.of))].filter(c => !seen.has(c)); if (!rowOf || !of.length || (!R[0].O && of.some(c => R.some(q => !q.O && q.P.some(p => p[0].c === c))))) return null;
      const z = { O: rowOf, of, box: {}, M: {} }; of.slice().forEach(h => { z.box[h] = '#7d8a99'; (SOFT[h] || []).forEach(x => { z.M[x] = '#eef1f5'; }); }); if (pw) Object.assign(z.M, { '#d9822b': '#7d8a99', '#4e9a3e': '#7d8a99' }); if (ctx.def.key === 'partmat') of.push('#f2a154', '#8cc47c', '#f9cfa0'); return z; };
    if (R[0].O) { ctx.sl = Object.assign({ W: {} }, inRow()); paintVars(ctx); watch(ctx); return; }
    // the best match first; a later step may show one more color
    R.forEach(r => !r.O && r.P.forEach(([g, s], i) => { if (seen.has(g.c)) return; put(g, s.c, s.n); if (r.say) W[g.n] = r.say[i]; }));
    // a color of the tool that is not on the slide must not look like one that is
    R[0].left.forEach(g => { if (!seen.has(g.c) && on.includes(g.n)) { const n = ['green', 'yellow', 'orange', 'purple'].find(x => !on.includes(x)); put(g, PAINT[n], n); } });
    // "How many blue make 10?": one color of the problem is not on the slide, one part of the tool has none yet
    if (mine) { const q = [...new Set((probText(S).toLowerCase().match(new RegExp(`\\b(${WORDS})\\b`, 'g')) || []))].filter(n => !on.includes(n)), u = PARTC.filter(c => TC.has(c) && !seen.has(c)); if (q.length === 1 && u.length === 1 && on.length && !R[0].same) put({ c: u[0], n: name(u[0]) }, PAINT[q[0]], q[0]); }
    // a color the steps name and the tool draws is the set-up's own ("the yellow ball"): no change
    if (!/^(tenframe|counters|countmat|dotcards|dice|partwhole|partmat|compare)$/.test(ctx.def.key) && Object.keys(W).some(n => said.has(n))) { paintVars(ctx); return; }
    // the second part in the first part's color: a ring marks it, and "Count the green" says "Count the new ones"
    const ring = {}, more = {}; const first = R.filter(q => q.ring).map(q => q.P[0][0].c); R.forEach(q => (q.ring || []).forEach(c => { if (first.includes(c)) return; if (!pw) ring[c] = 1; more[name(c)] = 1; }));
    if (Object.keys(M).length) ctx.sl = { M, W, ring, more, same: R.some(q => q.same) }; let C = null; if (M[ANS]) { C = M[ANS]; delete M[ANS]; ctx.sl.C = C; }
    const z = inRow(); if (z) ctx.sl = { M: Object.assign(z.M, M), W, ring, more, O: z.O, of: z.of, C, box: Object.assign(z.box, M) };
    paintVars(ctx); if (ctx.sl) watch(ctx);
  }
    // a moving step draws its own pictures between two draws of the tool: they get the colors before they are seen
  function watch(ctx) {
    if (!ctx._slo && window.MutationObserver) { ctx._slo = new MutationObserver(() => { if (ctx.sl) paint(ctx); ctx._slo.takeRecords(); }); ctx._slo.observe(ctx.v.box, { childList: true, subtree: true }); }
  }
  // the number boxes in the words (orange and green parts) take the new colors by css (tk.css, .wy-slo and .wy-slg)
  function paintVars(ctx) {
    const M = (ctx.sl || {}).box || (ctx.sl || {}).M || {}, r = ctx.root; [['o', '#e07a1f'], ['g', '#1e8a4c'], ['p', '#7b4fd1']].forEach(([k, h]) => { r.classList.toggle('wy-sl' + k, !!M[h]); if (M[h]) { r.style.setProperty('--sl-' + k, tint(M[h], .68)); r.style.setProperty('--sl-' + k + 'b', M[h]); r.style.setProperty('--sl-' + k + 't', light(M[h]) > .55 ? '#8a6300' : M[h]); } });
  }
  const rest = A => A[A.length - 1].slice(A[A.length - 2] + A[0].length);
  // the tool's words: "the red tower" -> "the pink tower"
  const COLW = new RegExp(`(\\bCount the (?:<[^>]*>)*)(${WORDS})\\b(?=(?:<[^>]*>)*(?: ones)?(?:<[^>]*>)* ?:)|\\b(${WORDS})\\b(?=(?:<[^>]*>)* (?:<[^>]*>)*(tower|train|cube|block|counter|part|row|dot)s?\\b)|(?<=\\b(?:counters?|it) )(${WORDS})(?=\\.)|(?<=\\bThe )(${WORDS})(?= ones? (?:is|are) the other part)`, 'gi'), NTH = { orange: 'first', green: 'second', purple: 'third' };
  function words(ctx, h) {
    const sl = ctx.sl, W = sl && sl.W; if (!W || typeof h !== 'string') return h;
    return h.replace(COLW, function (m, a, b, c, d, e, g) {
      const w0 = b || c || e || g, k = w0.toLowerCase(), cap = w => w0[0] < 'a' ? w[0].toUpperCase() + w.slice(1) : w;
      // both parts have one color (or every counter its own): "the second part", "the new ones"
      if ((sl.same || sl.O) && /^(part|row)$/i.test(d || '') && NTH[k]) return cap(NTH[k]);
      if ((sl.more || {})[k] || (sl.O && k === 'green')) return b ? a + (/^(?:<[^>]*>)* ones/.test(rest(arguments)) ? 'new' : 'new ones') : cap('other');
      const w = W[k]; return !w ? m : (a || '') + cap(w);
    });
  }
  // a label of the tool that names a color ("Red 4, Yellow 6")
  const label = (ctx, w) => { const sl = ctx.sl, k = w.toLowerCase(); if (!sl) return w; if (sl.same || sl.O) return k === 'red' ? 'Part 1' : 'Part 2'; const n = (sl.W || {})[k]; return n ? n[0].toUpperCase() + n.slice(1) : w; };
  // a counter of the second part, when both parts have one color: a wide dark ring (a black dot is gray)
  function mark(e, c) { if (c === BLACK) { e.style.fill = '#66717e'; return; } const r = e.getBBox().width / 2; if (r < 8) return; e.style.stroke = INK; e.style.strokeWidth = String(Math.round(r * .2 * 10) / 10); }
  // the tool's picture, after each draw
  function paint(ctx) {
    const M = ctx.sl && ctx.sl.M, v = M && picOf(ctx); if (!v) return; const lit = [];
    // read all the colors first, then write them (they may come from an attribute, a style or a css class)
    const E = [...v.querySelectorAll('rect,circle,ellipse,polygon,polyline,path,line,text,tspan')].filter(e => (!e._sl || ctx.sl.O) && !e.closest('defs, clipPath, .sl-cut, .pw-lab, .pw-arrow, .pw-arrowh')).map(e => { const q = getComputedStyle(e); return [e, e._f0 || (e._f0 = hex(q.fill)), hex(q.stroke)]; });
    // counter by counter, in the slide's order (a part-whole model: the whole from the first one, each part from its own)
    const O = ctx.sl.O, of = ctx.sl.of; if (O) { const at = {}, base = { w: 0 }; if (ctx.def.key === 'partwhole') { let n = 0; partsOf(ctx).forEach((g, i) => { base['p' + i] = n; n += g.k; }); }
      E.forEach(([e, f, k]) => { if (!/^(circle|rect)$/.test(e.tagName) || !of.includes(f)) return; e._sl = 1; const p = (e.closest('[data-c]') || { dataset: {} }).dataset.c || 'w', i = (base[p] || 0) + (at[p] = (at[p] || 0) + 1) - 1, c = O[i] || (of.includes(f) && '#7d8a99'); if (!c) return; if (e.style.fill !== c) e.style.fill = c; if (k) e.style.stroke = dark(c); if (light(c) > .55) lit.push(e); }); }
    const ring = ctx.sl.ring || {}, rings = [];
    E.forEach(([e, f, k]) => { if (e._sl) return; e._sl = 1; const an = e.matches('.pw-c.ans'); if (an) k = ''; const c = M[f] || (ctx.sl.C && f === '#1857b8' && e.tagName === 'circle' ? ctx.sl.C : ''); if (c) { const w = /^(text|tspan)$/.test(e.tagName); e.style.fill = w && light(c) > .55 ? dark(c) : c; if (light(c) > .55 && !w) lit.push(e); if (k && !M[k] && name(k) && name(k) !== 'blue' && k !== f && light(k) < light(f)) e.style.stroke = dark(c); } if (M[k]) e.style.stroke = M[k]; if (ring[f] && !Object.keys(ctx.s.ring || {}).length && /^(circle|rect)$/.test(e.tagName)) rings.push([e, c || f]); });
    // a counter with its number on it needs no ring
    if (rings.length) { const N = [...v.querySelectorAll('text')].map(t => { const b = t.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; }); rings.forEach(([e, c]) => { const b = e.getBoundingClientRect(); if (c === BLACK || !N.some(([x, y]) => x > b.left && x < b.right && y > b.top && y < b.bottom)) mark(e, c); }); }
    v.querySelectorAll('text').forEach(t => { if (t._slw || t.querySelector('tspan')) return; t._slw = 1; const a = t.textContent, b = words(ctx, a); if (a !== b) t.textContent = b; });      // once for each text: a second time would turn red and blue back
    // a white number on a color that is now light is hard to read
    if (lit.length) { const B = E.filter(q => q[1] && !/^(text|tspan)$/.test(q[0].tagName)).map(q => [q[0], q[0].getBoundingClientRect()]); v.querySelectorAll('text').forEach(t => { if (hex(getComputedStyle(t).fill) !== '#ffffff') return; const b = t.getBoundingClientRect(), x = b.left + b.width / 2, y = b.top + b.height / 2; const on = B.filter(([, q]) => x > q.left && x < q.right && y > q.top && y < q.bottom).pop(); if (on && lit.includes(on[0])) { t.style.fill = INK; t.style.stroke = 'none'; } }); }
  }
  // the one color of all the cubes and counters on the slide ('' = there are more, or none)
  function hue() { const S = read(); if (!S) return ''; const a = [S.disc, S.cube].flat(), L = a.length ? a : byColor(S.like); return L.length && L.every(q => q.n && q.n === L[0].n) ? L[0].c : ''; }
  // the one color of everything on the slide (a row of blue flags), '' = there are more
  function tone() { const S = read(); if (!S || !S.T.length) return ''; return S.T.every(t => t.n === S.T[0].n) ? S.T[0].c : ''; }
  // a clock face with I to XII on the slide: the tool's clock has them too
  const ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
  let rom = [0, false];      // asked 12 times for each draw: the slide is looked at once
  function hour(k) { if (performance.now() - rom[0] > 400) rom = [performance.now(), isRoman()]; return rom[1] ? ROMAN[k] : String(k); }
  function isRoman() { const S = read(); if (S && S.roman == null) S.roman = S.S.some(v => { const t = [...v.querySelectorAll('text')].map(e => e.textContent.trim()); return t.includes('XII') && t.includes('VI') && t.includes('IX'); }); return !!(S && S.roman); }
  // the colors of the slide's bar graph, by the names under its bars; null = no such graph
  function barCols(names) {
    const S = read(); if (!S || names.length < 2) return null; const lc = t => String(t).trim().toLowerCase();
    for (const v of S.S) {
      const X = [...v.querySelectorAll('text')].map(e => ({ t: lc(e.textContent), b: e.getBoundingClientRect() })), B = [...v.querySelectorAll('rect')].map(e => ({ c: hex(getComputedStyle(e).fill), b: e.getBoundingClientRect() })).filter(q => q.c && q.c !== '#ffffff' && q.b.height > q.b.width * .15);
      const L = names.map(n => X.find(q => q.t === lc(n))); if (L.some(q => !q) || Math.max(...L.map(q => q.b.top)) - Math.min(...L.map(q => q.b.top)) > 8) continue;
      const C = L.map(q => { const x = q.b.left + q.b.width / 2, f = B.filter(z => x > z.b.left && x < z.b.right && z.b.bottom <= q.b.top + 4 && q.b.top - z.b.bottom < 40); return f.length === 1 ? f[0].c : ''; }); if (C.every(c => name(c))) return C;
    }
    return null;
  }
  window.AwsajSlide = { hue, tone, hour, barCols, art, has, solid, things, shapes, shapeCol, oneOf, instead, others, story, FLAT, found, oneKind, kindFor, eachOf, setCol, main, icons, colorOf, name, read, learn, paint, words, label, PAINT, flat, barsOf: bars, tint, dark, light, circles, pieces, solidCol, longs: n => { const S = read(); return S ? longs(S, n) : []; }, match, cut };
})();
