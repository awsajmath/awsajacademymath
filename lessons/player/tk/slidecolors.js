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
  const ART = window.AwsajSlideArt || {}, INK = '#1d2733';
  /* ---------------- colors */
  const PAINT = { red: '#d62828', blue: '#2f6fd1', green: '#3f9b3a', yellow: '#f2c300', orange: '#f28c28', purple: '#7b4bb7', pink: '#e85d9a', brown: '#8a5a2b' };      // the slides' own
  const hex = c => { let m; if (!c || c === 'none') return ''; if ((m = /^#([0-9a-f]{3})$/i.exec(c))) return '#' + [...m[1]].map(x => x + x).join('').toLowerCase(); if (/^#[0-9a-f]{6}$/i.test(c)) return c.toLowerCase();
    if ((m = /^rgba?\(([\d.]+)[, ]+([\d.]+)[, ]+([\d.]+)(?:[, /]+([\d.]+))?/.exec(c))) return m[4] != null && +m[4] < .3 ? '' : '#' + [1, 2, 3].map(i => Math.round(+m[i]).toString(16).padStart(2, '0')).join(''); return ''; };
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const light = h => { const [r, g, b] = rgb(h); return (r * .299 + g * .587 + b * .114) / 255; };
  const tint = (h, k) => '#' + rgb(h).map(v => Math.round(v + (255 - v) * k).toString(16).padStart(2, '0')).join('');
  const dark = h => '#' + rgb(h).map(v => Math.round(v * .55).toString(16).padStart(2, '0')).join('');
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
      const t = { c, n, x: b.left, y: b.top, w, h, r: b.right, b: b.bottom };
      // a part of the thing under it (the light side of a cube, an eye, the stripe of a ribbon) is not one more thing
      if (out.some(q => t.x >= q.x - 1 && t.y >= q.y - 1 && t.r <= q.r + 1 && t.b <= q.b + 1 && w * h < q.w * q.h * .995)) return;
      const k = Math.max(w, h) / Math.min(w, h); t.k = /^(circle|ellipse)$/.test(e.tagName) ? (k < 1.15 ? 'disc' : '') : e.tagName === 'rect' && k < 1.15 ? 'cube' : k > 1.5 ? 'bar' : ''; if (b0) t.k = ''; t.z = Math.max(w, h);
      out.push(t);
    });
    return out;
  }
  // counters or cubes by color: [{ c, n, k: how many }], the first drawn first. Things much smaller than the others are left out
  function sets(T, kind) {
    const L = T.filter(t => t.k === kind), mx = Math.max(0, ...L.map(t => t.z)), G = []; L.filter(t => t.z > mx * .6).forEach(t => { const g = G.find(q => q.n === t.n); if (g) g.k++; else G.push({ c: t.c, n: t.n, k: 1, x: t.x, y: t.y }); }); return G;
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
  const solid = e => { const f = e.getAttribute('fill') || ''; return /^url/.test(f) || /^url/.test(getComputedStyle(e).fill) ? (() => { const g = e.ownerSVGElement.querySelector(((getComputedStyle(e).fill.match(/#[^"')]+/) || [])[0] || '#-')), t = g && g.querySelector('stop'); return t ? hex(getComputedStyle(t).stopColor) : ''; })() : hex(getComputedStyle(e).fill); };
  function pieces(svg) {
    const V = svg.getBoundingClientRect(), A = V.width * V.height, VM = Math.max(V.width, V.height), near = Math.max(1.5, VM * .011); if (!A) return []; const L = [];
    svg.querySelectorAll(SHAPES + ',polyline').forEach(e => {
      if (e.closest('defs, clipPath, mask, pattern, symbol, marker')) return; const st = getComputedStyle(e), o = e.closest('[opacity]'); if (st.display === 'none' || o && +o.getAttribute('opacity') < .3) return;
      const f = e.tagName === 'line' ? '' : solid(e), k = hex(st.stroke), z = k ? parseFloat(st.strokeWidth) * (e.getScreenCTM() || { a: 1 }).a : 0; const beads = !f && z >= 4 && st.strokeLinecap === 'round' && name(k);      // (a thick line of colored dots is a thing, a thin dashed one is a guide)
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
      return { n, c: n ? C[n].c : '', x: g.x, y: g.y, r: g.r, b: g.b, w: g.r - g.x, h: g.b - g.y, fr: boxes.some(t => !g.P.includes(t) && inside(g, t) && t.w * t.h < A * .5), sig: [...new Set(P.map(t => t.e.tagName))].sort().join(), E: P.map(t => t.e) }; });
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
  function cut(g, x, y, w, h, keep) {
    if (g.E.length > 160) return ''; if (g.svg == null) { const N = v => Math.round(v * 100) / 100; g.svg = g.E.map(e => { const st = getComputedStyle(e), m = e.getScreenCTM(), k = e.cloneNode(false); if (!m) return ''; [...k.attributes].forEach(a => { if (!/^(x|y|x1|y1|x2|y2|cx|cy|r|rx|ry|width|height|d|points)$/.test(a.name)) k.removeAttribute(a.name); });
      const f = e.tagName === 'line' ? 'none' : solid(e) || 'none', s = hex(st.stroke) || 'none', at = { fill: f, stroke: s, 'stroke-width': parseFloat(st.strokeWidth) || 0, 'stroke-linecap': st.strokeLinecap, 'stroke-linejoin': st.strokeLinejoin, transform: `matrix(${[m.a, m.b, m.c, m.d].map(v => Math.round(v * 1e4) / 1e4).join(' ')} ${N(m.e - g.x)} ${N(m.f - g.y)})` }; if (st.strokeDasharray !== 'none') at['stroke-dasharray'] = st.strokeDasharray; const o = e.closest('[opacity]'); if (o) at.opacity = o.getAttribute('opacity'); Object.keys(at).forEach(a => k.setAttribute(a, at[a])); return new XMLSerializer().serializeToString(k).replace(/ xmlns="[^"]*"/, ''); }).join(''); }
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
    const old = R0 && R0.box; R0 = { el, key, S, T, box, disc: sets(T, 'disc'), cube: sets(T, 'cube'), bar: bars(T), art: {} }; if (old) old.remove(); return R0;
  }
  /* ---------------- 1. things */
  // a thing's drawing as a list of shapes and places, without size and color: the same drawing on the slide has the same list
  const near = (a, b) => a.length === b.length && a.every((v, i) => v[0] === b[i][0] && [1, 2, 3, 4].every(j => Math.abs(v[j] - b[i][j]) < .06));
  const shapeList = E => { const B = E.map(e => e.getBoundingClientRect()), x = Math.min(...B.map(b => b.left)), y = Math.min(...B.map(b => b.top)), W = Math.max(...B.map(b => b.right)) - x, H = Math.max(...B.map(b => b.bottom)) - y; return W && H ? B.map((b, i) => [E[i].tagName, (b.left - x) / W, (b.top - y) / H, b.width / W, b.height / H]) : null; };
  const LIST = {};
  function listOf(k) {
    if (LIST[k]) return LIST[k]; const d = document.createElement('div'); d.style.cssText = 'position:absolute;left:0;top:0;width:200px;height:200px;visibility:hidden;pointer-events:none';
    d.innerHTML = `<svg viewBox="0 0 100 100" width="200" height="200">${ART[k][1].replace(/§/g, '#0a0b0c')}</svg>`; document.body.appendChild(d);
    const E = [...d.querySelectorAll('rect,circle,ellipse,polygon,path,line')], L = shapeList(E); d.remove(); return LIST[k] = { L: L || [], at: E.findIndex(e => e.getAttribute('fill') === '#0a0b0c') };
  }
  // the color this thing has on the slide ('' = it is not there)
  function colorOf(k) {
    const S = read(), a = ART[k]; if (!S || !a || !a[0]) return ''; if (k in S.art) return S.art[k];
    let c = ''; const { L, at } = listOf(k), n = L.length; if (n > 1 && at >= 0) S.S.some(s => { const E = [...s.querySelectorAll('rect,circle,ellipse,polygon,path,line')].filter(e => !e.closest('defs, clipPath')); if (E.length > 900) return false;
      for (let i = 0; i + n <= E.length; i++) { if (E[i].tagName !== L[0][0] || E[i + n - 1].tagName !== L[n - 1][0]) continue; const G = E.slice(i, i + n), g = G.every((e, j) => e.tagName === L[j][0]) && shapeList(G); if (g && near(g, L)) { c = hex(G[at].getAttribute('fill')); if (c) return true; } } return false; });
    return S.art[k] = c;
  }
  // the things on the slide: [{ k: 'bird', n: 5, c: its color }], each picture counted once
  function things() {
    const S = read(); if (!S) return []; if (S.th) return S.th; const out = [];
    S.S.forEach(s => { const E = [...s.querySelectorAll('rect,circle,ellipse,polygon,path,line')].filter(e => !e.closest('defs, clipPath')); if (E.length > 1200) return; const used = new Set();
      Object.keys(ART).map(k => [k, listOf(k)]).filter(q => q[1].L.length > 1).sort((a, b) => b[1].L.length - a[1].L.length).forEach(([k, { L, at }]) => { const n = L.length, tags = L.map(q => q[0]).join();
        for (let i = 0; i + n <= E.length; i++) { if (used.has(i) || E[i].tagName !== L[0][0] || used.has(i + n - 1)) continue; const G = E.slice(i, i + n); if (G.map(e => e.tagName).join() !== tags) continue; const g = shapeList(G); if (!g || !near(g, L)) continue;
          const c = at < 0 ? '' : hex(G[at].getAttribute('fill')), o = out.find(q => q.k === k && q.c === c); if (o) o.n++; else out.push({ k, n: 1, c }); for (let j = i; j < i + n; j++) used.add(j); i += n - 1; } }); });
    return S.th = out;
  }
  // the one kind of picture on the slide, when there are n of it (for a counting tool that has no picture named)
  const oneKind = n => { const t = things(), k = [...new Set(t.map(q => q.k))]; return k.length === 1 && t.reduce((a, q) => a + q.n, 0) === n ? k[0] : ''; };
  const ALIAS = { mug: 'cup', bear: 'teddy', tin: 'can', ladybird: 'ladybug', candy: 'sweet', starfish: '', palmtree: 'palm' };
  const kit = {}; [['red', '#e5484d #e53935 #e04b3c'], ['blue', '#3b7dd8 #3b82f6 #4a90e2 #1e6fd9'], ['green', '#2fb36b #3fae5a #5cb85c'], ['yellow', '#f5c518 #fdd835 #f5d04a'], ['orange', '#f28c28 #f5a623'], ['purple', '#9b59b6'], ['pink', '#ec7fb0 #ec4f9b'], ['brown', '#9c6b3f #a9713d #c98d4a']].forEach(([n, l]) => l.split(' ').forEach(h => { kit[h] = PAINT[n]; }));
  // the colors the kit gives a thing when nobody asks for one: they count as 'no color asked'
  const DEF = { apple: '#e5484d #e53935', ball: '#3b7dd8 #3b82f6', car: '#e5484d #e53935', teddy: '#9c6b3f', star: '#f5c518', flower: '#ec7fb0', fish: '#f28c28', cup: '#3b7dd8', spoon: '#2fb36b', sock: '#9b59b6', leaf: '#2fb36b', marble: '#3b7dd8', button: '#2fb36b', cookie: '#c98d4a', beanbag: '#f28c28', bun: '#e0a95a', duck: '#f5c518', chick: '#f5d04a', frog: '#2fb36b #3fae5a', shell: '#f4b6a6', strawberry: '#e5484d', pencil: '#f28c28', brick: '#c0533a', cat: '#f28c28 #f2a65a', dog: '#c98a4a #c98d4a', bird: '#4a90e2 #6db3e8', balloon: '#e53935 #e5484d', sweet: '#ec4f9b #ec7fb0', shoe: '#3b7dd8', pear: '#a8cf5a', seat: '#7fb9e2', bone: '#fff6e0', orange: '#f28c28', hat: '#9b59b6', book: '#3b7dd8' };
  // the slides' drawing of a thing, or null. c: a color the problem asks for ("red button"); none = the color it has on the slide
  function art(k, c) {
    k = String(k == null ? '' : k).toLowerCase(); if (k in ALIAS) k = ALIAS[k]; const a = ART[k]; if (!a) return null;
    c = hex(c); if (c === a[0] || (DEF[k] || '').includes(c || '-')) c = ''; return a[0] ? a[1].replace(/§/g, c ? kit[c] || c : colorOf(k) || a[0]) : a[1];
  }
  const has = k => { k = String(k == null ? '' : k).toLowerCase(); return !!ART[k in ALIAS ? ALIAS[k] : k]; };
  const main = k => { k = String(k == null ? '' : k).toLowerCase(); const a = ART[k in ALIAS ? ALIAS[k] : k]; return a ? a[0] || '#c98b4a' : ''; };
  // every thing as a function of its color, like the kit's own lists; the picture counters' list (tools2.js) uses them at once
  const icons = {}; Object.keys(ART).forEach(k => { icons[k] = c => art(k, c); });
  const I2 = (window.AwsajTools2 || {}).ICON; if (I2) Object.keys(I2).forEach(k => { if (icons[k]) I2[k] = icons[k]; });
  /* ---------------- 2. colors */
  // the kit's soft and strong shades of its two part colors, which change together
  const SOFT = { '#e07a1f': ['#fbe3cf', '#ffd8b5', '#ffe3c7'], '#1e8a4c': ['#d8efdf', '#cdeedb', '#d3f1df'] };
  const WORDS = 'red|blue|green|yellow|orange|purple|pink|brown', ROLE = new RegExp(`\\b(?:${WORDS})(?= (?:tower|train|cube|block|counter)s?\\b)|(?<=\\bCount the )(?:${WORDS})(?= (?:ones ?)?:)`, 'gi');
  // tool colors [{ c, n, k }] against the slide's: the same numbers -> pairs [from, to]. Two with one number go in order
  function pair(t, s, said) {
    // (a color the steps name goes first: "3 are yellow" with 3 blue ones too)
    const used = new Set(), P = []; t.forEach((g, a) => { const ok = (q, j) => !used.has(j) && q.k === g.k; let i = -1; if (a === t.length - 1 || t.filter(q => q.k === g.k).length === 1) s.forEach((q, j) => { if (ok(q, j) && said.has(q.n) && (i < 0 || said.at(q.n) > said.at(s[i].n))) i = j; }); if (i < 0) i = s.findIndex(ok); if (i >= 0) { used.add(i); P.push([g, s[i]]); } });
    const all = P.length === t.length; if (!P.length || !(all || P.some(([g]) => g.k > 1))) return null;
    return { P, score: P.length * 2 + (all ? 1 : 0) + (P.length === s.length ? 1 : 0), left: t.filter(g => !P.some(p => p[0] === g)) };
  }
  // lengths: as many of them, and longer is longer in both. stand: the slide's things stand on a floor
  function rank(t, s, stand) {
    if (t.length < 2 || t.length !== s.length || s.some(q => !q.n)) return null; const eq = (a, b) => Math.abs(a - b) <= Math.max(a, b) * .04;
    const cmp = (L, i, j) => eq(L[i].k, L[j].k) ? 0 : Math.sign(L[i].k - L[j].k), ok = S => t.every((_, i) => t.every((__, j) => cmp(t, i, j) === cmp(S, i, j)));
    let S = s; if (!ok(S)) { const o = t.map((g, i) => i).sort((a, b) => t[a].k - t[b].k), z = s.slice().sort((a, b) => a.k - b.k); S = []; o.forEach((i, k) => { S[i] = z[k]; }); if (!ok(S)) return null; }
    // things of one color ("the shorter tree"): the tool's words say taller and shorter where they said a color
    const one = new Set(S.map(q => q.n)).size < S.length, up = stand ? 'tall' : 'long', K = t.map(g => g.k), c = cmp(t, 0, 1);
    if (one && S.every((q, i) => S.every((z, j) => q.n !== z.n || !cmp(t, i, j)))) return new Set(S.map(q => q.n)).size < 2 && t.length === 2 ? null : { P: t.map((g, i) => [g, S[i]]), score: 9, left: [], say: null };      // the same length and the same color
    if (one && (new Set(t.map(g => g.n)).size < t.length || t.length > 3 || t.some((_, i) => t.some((__, j) => i < j && !cmp(t, i, j))))) return null;
    return { P: t.map((g, i) => [g, S[i]]), score: 9, left: [], say: !one ? null : t.length === 2 ? [c > 0 ? up + 'er' : 'shorter', c > 0 ? 'shorter' : up + 'er'] : K.map(k => k === Math.max(...K) ? up + 'est' : k === Math.min(...K) ? 'shortest' : 'middle') };
  }
  const picOf = ctx => ctx.v && ctx.v.box && ctx.v.box.querySelector('svg');
  // tools whose counters or cubes stand for the things on the slide, and tools that show their lengths
  const COUNT = /^(tenframe|counters|countmat|dotcards|dice|partwhole|partmat|cube|equalgroups|array|sharemat|share|compare|matchline|storymat|numbertrack)$/, LONG = /^(cube|barchart|barmodel|compare)$/;
  // look at the tool's own steps (each: draw one step, quietly) and find its colors on the slide -> ctx.sl { M: { from: to }, W: { word: word } }
  function learn(ctx, each) {
    ctx.sl = null; paintVars(ctx); const isN = COUNT.test(ctx.def.key), isL = LONG.test(ctx.def.key); if (!isN && !isL) return;
    const S = read(); if (!S) return;
    // the colors the steps name for the slide's own things ("the yellow ball"), not for the tool's ("the red tower")
    const text = ((ctx.dplan && ctx.dplan.steps) || []).map(z => String(z.say)).join(' ').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').replace(ROLE, ''), said = new Set((text.toLowerCase().match(new RegExp(`\\b(${WORDS})\\b`, 'g')) || []));
    said.at = n => text.toLowerCase().lastIndexOf(n);
    const R = [], take = r => { if (r) R.push(r); return r; };
    // pictures of one kind count like counters of their color: 5 blue birds, 5 blue counters
    const th = things().map(q => ({ c: q.c, n: name(q.c), k: q.n })).filter(q => q.n), P = isN ? [S.disc, S.cube, th].filter(s => s.length) : [];
    // "Color the others yellow": the steps say 3 are yellow, the slide has no yellow yet
    [...text.matchAll(new RegExp(`(\\d+) (?:are|is) (${WORDS})\\b`, 'g'))].forEach(m => P.forEach((s, i) => { if (!s.some(q => q.n === m[2])) P[i] = s.concat({ c: PAINT[m[2]], n: m[2], k: +m[1] }); }));
    // everything to count on the slide has one color: then so have the tool's things, however many it shows (box A of two boxes)
    const all = P.flat(), one = all.length && all.every(q => q.n === all[0].n) ? all[0] : null;
    // bars of a sum are not the two pictures of its story: only a problem about long, tall ... or the same proportions
    const isCmp = ctx.def.key === 'cube' && /\b(long|short|tall|high|height|length|bigger|smaller)/i.test(S.el.textContent || '');
    each(() => {
      if (ctx.def.key === 'matchline' && !(ctx.s.dm && ctx.s.dm.m)) return;      // cards: each picture has its own color already
      const v = picOf(ctx); if (!v || v.querySelector('.sl-cut')) return; const T = flat(v); if (!T) return;
      const d = sets(T, 'disc'), q = sets(T, 'cube'), b = bars(T);
      P.forEach(s => [d, q].forEach(t => { if (!t.length || t.length > 4) return; take(pair(t, s, said));
        // the slide's one color, split into two parts by the tool (5 and 4 of the 9 red dots): both parts are red
        if (t.length === 2 && s.length === 1 && t[0].k + t[1].k === s[0].k) take({ P: t.map(g => [g, s[0]]), score: 4, left: [] }); }));
      if (one) [d, q].forEach(t => { if (t.length === 1) take({ P: [[t[0], one]], score: 1, left: [] }); });
      if (isL) [q.length > 1 ? q : b].forEach(t => { if (t.length < 2 || t.length > 6) return; const L = longs(S, t.length), like = Z => Z.length && t.every((g, i) => { const m = Math.max(...t.map(q => q.k)), M = Math.max(...Z.map(q => q.k)); return Z.some(q => Math.abs(q.k / M - g.k / m) < .12); }), by = isCmp || like(L); if (!by) return; if (take(L.length ? rank(t, L, L.stand || ctx.def.key === 'cube' && !/\blong/i.test(text)) : null) || S.bar.length > 1 && take(rank(t, S.bar, true)) || t.length !== 2) return;
        // "Draw a longer worm": the slide has only the one to beat
        const g = longs(S, 1)[0], up = /\b(?:draw|show|make|build)\b[^.?]*\b(longer|taller|shorter)\b[^.?]*\bthan\b/i.exec(S.el.textContent || ''), w = t[0].k > t[1].k ? 1 : 0; if (g && g.n && up && t[0].k !== t[1].k) { const i = /short/i.test(up[1]) ? 1 - w : w; take({ P: [[t[i], g]], score: 5, left: [t[1 - i]] }); } });
    });
    if (!R.length) return; R.sort((a, b) => b.score - a.score);
    const M = {}, W = {}, seen = new Set(), on = [], put = (g, c, n) => { if (seen.has(g.c)) return; seen.add(g.c); on.push(n); if (g.c === c) return; M[g.c] = c; if (g.n !== n) W[g.n] = n; (SOFT[g.c] || []).forEach((h, i) => { M[h] = tint(c, i === 1 ? .68 : .8); }); };
    // the best match first; a later step may show one more color
    R.forEach(r => r.P.forEach(([g, s], i) => { if (seen.has(g.c)) return; put(g, s.c, s.n); if (r.say) W[g.n] = r.say[i]; }));
    // a color of the tool that is not on the slide must not look like one that is
    R[0].left.forEach(g => { if (!seen.has(g.c) && on.includes(g.n)) { const n = ['green', 'yellow', 'orange', 'purple'].find(x => !on.includes(x)); put(g, PAINT[n], n); } });
    // a color the steps name and the tool draws is the set-up's own ("the yellow ball"): no change
    if (!/^(tenframe|counters|countmat|dotcards|dice|partwhole|partmat|compare)$/.test(ctx.def.key) && Object.keys(W).some(n => said.has(n))) { paintVars(ctx); return; }
    if (Object.keys(M).length) ctx.sl = { M, W }; paintVars(ctx);
    // a moving step draws its own pictures between two draws of the tool: they get the colors before they are seen
    if (ctx.sl && !ctx._slo && window.MutationObserver) { ctx._slo = new MutationObserver(() => { if (ctx.sl) paint(ctx); ctx._slo.takeRecords(); }); ctx._slo.observe(ctx.v.box, { childList: true, subtree: true }); }
  }
  // the number boxes in the words (orange and green parts) take the new colors by css (tk.css, .wy-slo and .wy-slg)
  function paintVars(ctx) {
    const M = (ctx.sl || {}).M || {}, r = ctx.root; [['o', '#e07a1f'], ['g', '#1e8a4c']].forEach(([k, h]) => { r.classList.toggle('wy-sl' + k, !!M[h]); if (M[h]) { r.style.setProperty('--sl-' + k, tint(M[h], .68)); r.style.setProperty('--sl-' + k + 'b', M[h]); r.style.setProperty('--sl-' + k + 't', light(M[h]) > .55 ? '#8a6300' : M[h]); } });
  }
  // the tool's words: "the red tower" -> "the pink tower"
  const words = (ctx, h) => { const W = ctx.sl && ctx.sl.W; return !W || typeof h !== 'string' ? h : h.replace(new RegExp(`(\\bCount the (?:<[^>]*>)*)(${WORDS})\\b(?=(?:<[^>]*>)*(?: ones)?(?:<[^>]*>)* ?:)|\\b(${WORDS})\\b(?=(?:<[^>]*>)* (?:<[^>]*>)*(?:tower|train|cube|block|counter)s?\\b)`, 'gi'), (m, a, b, c) => { const w0 = b || c, w = W[w0.toLowerCase()]; return !w ? m : (a || '') + (w0[0] < 'a' ? w[0].toUpperCase() + w.slice(1) : w); }); };
  // the tool's picture, after each draw
  function paint(ctx) {
    const M = ctx.sl && ctx.sl.M, v = M && picOf(ctx); if (!v) return; const lit = [];
    // read all the colors first, then write them (they may come from an attribute, a style or a css class)
    const E = [...v.querySelectorAll('rect,circle,ellipse,polygon,polyline,path,line,text,tspan')].filter(e => !e._sl && !e.closest('defs, clipPath, .sl-cut, .pw-c.ans, .pw-lab, .pw-arrow, .pw-arrowh')).map(e => { const q = getComputedStyle(e); return [e, hex(q.fill), hex(q.stroke)]; });
    E.forEach(([e, f, k]) => { e._sl = 1; const c = M[f]; if (c) { const w = /^(text|tspan)$/.test(e.tagName); e.style.fill = w && light(c) > .55 ? dark(c) : c; if (light(c) > .55 && !w) lit.push(e); if (k && !M[k] && name(k) && name(k) !== 'blue' && k !== f && light(k) < light(f)) e.style.stroke = dark(c); } if (M[k]) e.style.stroke = M[k]; });
    v.querySelectorAll('text').forEach(t => { if (t._slw || t.querySelector('tspan')) return; t._slw = 1; const a = t.textContent, b = words(ctx, a); if (a !== b) t.textContent = b; });      // once for each text: a second time would turn red and blue back
    // a white number on a color that is now light is hard to read
    if (lit.length) { const B = E.filter(q => q[1] && !/^(text|tspan)$/.test(q[0].tagName)).map(q => [q[0], q[0].getBoundingClientRect()]); v.querySelectorAll('text').forEach(t => { if (hex(getComputedStyle(t).fill) !== '#ffffff') return; const b = t.getBoundingClientRect(), x = b.left + b.width / 2, y = b.top + b.height / 2; const on = B.filter(([, q]) => x > q.left && x < q.right && y > q.top && y < q.bottom).pop(); if (on && lit.includes(on[0])) { t.style.fill = INK; t.style.stroke = 'none'; } }); }
  }
  window.AwsajSlide = { art, has, things, oneKind, main, icons, colorOf, name, read, learn, paint, words, PAINT, flat, barsOf: bars, tint, dark, light, solid, circles, pieces, longs: n => { const S = read(); return S ? longs(S, n) : []; }, match, cut };
})();
