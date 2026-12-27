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
    if (H < 14 || H >= 345) return L > .72 ? 'pink' : 'red'; if (H < 42) return L < .43 || S < .5 ? 'brown' : 'orange'; if (H < 68) return L < .33 ? 'brown' : 'yellow'; if (H < 172) return 'green'; if (H < 252) return 'blue'; if (H < 295) return 'purple'; return 'pink';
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
  const listB = (E, B) => { const x = Math.min(...B.map(b => b.left)), y = Math.min(...B.map(b => b.top)), W = Math.max(...B.map(b => b.right)) - x, H = Math.max(...B.map(b => b.bottom)) - y; return W && H ? B.map((b, i) => [E[i].tagName, (b.left - x) / W, (b.top - y) / H, b.width / W, b.height / H]) : null; }, shapeList = E => listB(E, E.map(e => e.getBoundingClientRect()));
  const pen = E => E.map(e => e.tagName === 'path' ? (e.getAttribute('d') || '').replace(/[^a-z]|e-?\d/gi, '').toUpperCase() : '').join();      // how its lines go (M L Q Z): a shirt and a bowl have so few shapes that others pass for them
  const LIST = {};
  function listOf(k) {
    if (LIST[k]) return LIST[k]; const d = document.createElement('div'); d.style.cssText = 'position:absolute;left:0;top:0;width:200px;height:200px;visibility:hidden;pointer-events:none';
    d.innerHTML = `<svg viewBox="0 0 100 100" width="200" height="200">${ART[k][1].replace(/§/g, '#0a0b0c')}</svg>`; document.body.appendChild(d);
    const E = [...d.querySelectorAll('rect,circle,ellipse,polygon,path,line')], L = shapeList(E); d.remove(); return LIST[k] = { L: L || [], pen: pen(E), at: E.findIndex(e => e.getAttribute('fill') === '#0a0b0c') };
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
          out.push({ k: base(k), d: k, c: at < 0 ? '' : hex(G[at].getAttribute('fill')) || hex(getComputedStyle(G[at]).fill), i: si * 2000 + i }); for (let j = i; j < i + n; j++) used.add(j); i += n - 1; } });
      E.forEach((e, i) => { if (!used.has(i)) R.un.push(e); }); });
    return R.fo = out.sort((a, b) => a.i - b.i);
  }
  // the color this thing has on the slide ('' = it is not there)
  const colorOf = k => { const q = found().find(z => z.k === k && z.c); return q ? q.c : k === 'star' || k === 'heart' ? shapeCol(k) : ''; };
  // the things on the slide: [{ k: 'bird', n: 5, c: its color }], each picture counted once
  function things() {
    const R = read(); if (!R) return []; if (R.th) return R.th; const out = [];
    found().forEach(q => { const k = q.k.replace(/^solid /, ''), o = out.find(z => z.k === k && z.c === q.c); if (o) o.n++; else out.push({ k, n: 1, c: q.c }); }); return R.th = out;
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
    return R.sh = L.length > 40 ? [] : L.filter(q => q.z > mx * .06 && !F.includes(q) && !by(q));
  }
  // the color of the slide's triangle ('' = there is none): c = the color asked for ("the red triangle"), the i-th of them when there are n
  function shapeCol(k, c, i, n) {
    let L = shapes().filter(q => q.k === k); if (c) { const w = name(kit[hex(c)] || c); L = L.filter(q => name(q.c) === w); } if (L.some(q => name(q.c))) L = L.filter(q => name(q.c)); return !L.length ? '' : (L.length === n && L[i] || L[0]).c;
  }
  // the one kind of picture on the slide, when there are n of it (for a counting tool that has no picture named)
  const oneKind = n => { const t = things(), k = [...new Set(t.map(q => q.k))]; return k.length === 1 && t.reduce((a, q) => a + q.n, 0) === n ? k[0] : ''; };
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
    return a[0] ? dye(a, to ? (name(q && q.c) === name(to) ? q.c : to) : (q && q.c) || colorOf(k) || a[0]) : a[1];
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
    const R = read(); if (!R || !L.length) return null; const t = things().filter(q => has(q.k)), num = q => +q.n || 1, sum = l => l.reduce((a, q) => a + num(q), 0), n = sum(L), N = sum(t), is = q => t.some(z => z.k === key(q.kind)), as = q => ({ kind: q.k, n: q.n, color: q.c }), kinds = [...new Set(t.map(q => q.k))];
    if (t.length) {
      if (L.every(is)) return L.length > 1 && n < N && N <= 12 && kinds.length > new Set(L.map(q => key(q.kind))).size && L.every(q => t.some(z => z.k === key(q.kind) && z.n === num(q))) ? t.map(as) : null;      // the slide has a duck too
      if (t.length === 1) return L.map(q => Object.assign({}, q, { kind: t[0].k, color: t[0].c }));      // two balls, a big and a small one: two dogs
      // each of its things is one of the slide's: the same kind, or as many of them (and the same color, if there is a choice)
      const free = t.slice(), take = f => { const i = free.findIndex(f); return i < 0 ? null : free.splice(i, 1)[0]; }, M = L.map(q => take(z => z.k === key(q.kind) && z.n === num(q))), hue = q => name(kit[hex(q.color)] || PAINT[word(q.color)] || q.color);
      [q => z => z.n === num(q) && name(z.c) === hue(q), q => z => z.n === num(q)].forEach(f => L.forEach((q, i) => { M[i] = M[i] || take(f(q)); }));
      if (M.every(Boolean)) return L.length > 1 && N <= 12 ? t.map(as) : M.map((q, i) => Object.assign({}, L[i], as(q)));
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
  const SOFT = { '#e07a1f': ['#fbe3cf', '#ffd8b5', '#ffe3c7'], '#1e8a4c': ['#d8efdf', '#cdeedb', '#d3f1df'] };
  const WORDS = 'red|blue|green|yellow|orange|purple|pink|brown', ROLE = new RegExp(`\\b(?:${WORDS})(?= (?:tower|train|cube|block|counter)s?\\b)|(?<=\\bCount the )(?:${WORDS})(?= (?:ones ?)?:)`, 'gi');
  // tool colors [{ c, n, k }] against the slide's: the same numbers -> pairs [from, to]. Two with one number go in order
  function pair(t, s, said) {
    // (a color the steps name goes first: "3 are yellow" with 3 blue ones too)
    const used = new Set(), P = []; t.forEach((g, a) => { const ok = (q, j) => !used.has(j) && q.k === g.k; let i = -1; if (a === t.length - 1 || t.filter(q => q.k === g.k).length === 1) s.forEach((q, j) => { if (ok(q, j) && said.has(q.n) && (i < 0 || said.at(q.n) > said.at(s[i].n))) i = j; }); if (i < 0) i = s.findIndex(ok); if (i >= 0) { used.add(i); P.push([g, s[i]]); } });
    const all = P.length === t.length; if (!P.length || !(all || P.some(([g]) => g.k > 1))) return null;
    return { P, score: P.length * 2 + (all ? 1 : 0) + (P.length === s.length ? 1 : 0), left: t.filter(g => !P.some(p => p[0] === g)) };
  }
  // lengths: as many of them, and longer is longer in both
  function rank(t, s) {
    if (t.length < 2 || t.length !== s.length || (t.length > 2 && new Set(s.map(q => q.n)).size !== s.length)) return null; const eq = (a, b) => Math.abs(a - b) <= Math.max(a, b) * .04;
    const cmp = (L, i, j) => eq(L[i].k, L[j].k) ? 0 : Math.sign(L[i].k - L[j].k), ok = S => t.every((_, i) => t.every((__, j) => cmp(t, i, j) === cmp(S, i, j)));
    let S = s; if (!ok(S)) { const o = t.map((g, i) => i).sort((a, b) => t[a].k - t[b].k), z = s.slice().sort((a, b) => a.k - b.k); S = []; o.forEach((i, k) => { S[i] = z[k]; }); if (!ok(S)) return null; }
    // two things of one color ("the shorter tree"): the tool's words say taller and shorter where they said a color
    const one = t.length === 2 && S[0].n === S[1].n, c = cmp(t, 0, 1); if (one && !c && t[0].n === t[1].n) return null;
    return { P: t.map((g, i) => [g, S[i]]), score: 9, left: [], say: one && c ? [c > 0 ? 'taller' : 'shorter', c > 0 ? 'shorter' : 'taller'] : null };
  }
  const picOf = ctx => ctx.v && ctx.v.box && ctx.v.box.querySelector('svg');
  // tools whose counters or cubes stand for the things on the slide, and tools that show their lengths
  const COUNT = /^(tenframe|counters|countmat|dotcards|dice|partwhole|partmat|cube|equalgroups|array|sharemat|share|compare|matchline|storymat|numbertrack)$/, LONG = /^(cube|matchline|unitmeasure|barchart|barmodel|compare)$/;
  // look at the tool's own steps (each: draw one step, quietly) and find its colors on the slide -> ctx.sl { M: { from: to }, W: { word: word } }
  function learn(ctx, each) {
    ctx.sl = null; paintVars(ctx); const isN = COUNT.test(ctx.def.key), isL = LONG.test(ctx.def.key); if (!isN && !isL) return;
    const S = read(); if (!S) return;
    // the colors the steps name for the slide's own things ("the yellow ball"), not for the tool's ("the red tower")
    const text = ((ctx.dplan && ctx.dplan.steps) || []).map(z => String(z.say)).join(' ').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').replace(ROLE, ''), said = new Set((text.toLowerCase().match(new RegExp(`\\b(${WORDS})\\b`, 'g')) || []));
    said.at = n => text.toLowerCase().lastIndexOf(n);
    const R = [], take = r => { if (r) R.push(r); };
    // pictures of one kind count like counters of their color: 5 blue birds, 5 blue counters
    const th = things().map(q => ({ c: q.c, n: name(q.c), k: q.n })).filter(q => q.n), P = isN ? [S.disc, S.cube, th].filter(s => s.length) : [];
    // "Color the others yellow": the steps say 3 are yellow, the slide has no yellow yet
    [...text.matchAll(new RegExp(`(\\d+) (?:are|is) (${WORDS})\\b`, 'g'))].forEach(m => P.forEach((s, i) => { if (!s.some(q => q.n === m[2])) P[i] = s.concat({ c: PAINT[m[2]], n: m[2], k: +m[1] }); }));
    // everything to count on the slide has one color: then so have the tool's things, however many it shows (box A of two boxes)
    const all = P.flat(), one = all.length && all.every(q => q.n === all[0].n) ? all[0] : null;
    each(() => {
      const v = picOf(ctx), T = v && flat(v); if (!T) return;
      const d = sets(T, 'disc'), q = sets(T, 'cube'), b = bars(T);
      P.forEach(s => [d, q].forEach(t => { if (!t.length || t.length > 4) return; take(pair(t, s, said));
        // the slide's one color, split into two parts by the tool (5 and 4 of the 9 red dots): both parts are red
        if (t.length === 2 && s.length === 1 && t[0].k + t[1].k === s[0].k) take({ P: t.map(g => [g, s[0]]), score: 4, left: [] }); }));
      if (one) [d, q].forEach(t => { if (t.length === 1) take({ P: [[t[0], one]], score: 1, left: [] }); });
      if (isL && S.bar.length > 1 && S.bar.length < 7) { if (q.length > 1) take(rank(q, S.bar)); if (b.length > 1 && !q.length) take(rank(b, S.bar)); }
    });
    // things that already stand in the slide's own colors (a brown teddy, a yellow duck) do not swap them
    const own = new Set(th.map(q => q.c)); if (R.some(r => r.P.some(([g, q]) => own.has(g.c) && g.c !== q.c))) return;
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
    const E = [...v.querySelectorAll('rect,circle,ellipse,polygon,polyline,path,line,text,tspan')].filter(e => !e._sl && !e.closest('defs, clipPath, .pw-c.ans, .pw-lab, .pw-arrow, .pw-arrowh')).map(e => { const q = getComputedStyle(e); return [e, hex(q.fill), hex(q.stroke)]; });
    E.forEach(([e, f, k]) => { e._sl = 1; const c = M[f]; if (c) { const w = /^(text|tspan)$/.test(e.tagName); e.style.fill = w && light(c) > .55 ? dark(c) : c; if (light(c) > .55 && !w) lit.push(e); if (k && !M[k] && name(k) && name(k) !== 'blue' && k !== f && light(k) < light(f)) e.style.stroke = dark(c); } if (M[k]) e.style.stroke = M[k]; });
    v.querySelectorAll('text').forEach(t => { if (t._slw || t.querySelector('tspan')) return; t._slw = 1; const a = t.textContent, b = words(ctx, a); if (a !== b) t.textContent = b; });      // once for each text: a second time would turn red and blue back
    // a white number on a color that is now light is hard to read
    if (lit.length) { const B = E.filter(q => q[1] && !/^(text|tspan)$/.test(q[0].tagName)).map(q => [q[0], q[0].getBoundingClientRect()]); v.querySelectorAll('text').forEach(t => { if (hex(getComputedStyle(t).fill) !== '#ffffff') return; const b = t.getBoundingClientRect(), x = b.left + b.width / 2, y = b.top + b.height / 2; const on = B.filter(([, q]) => x > q.left && x < q.right && y > q.top && y < q.bottom).pop(); if (on && lit.includes(on[0])) { t.style.fill = INK; t.style.stroke = 'none'; } }); }
  }
  window.AwsajSlide = { art, has, solid, things, shapes, shapeCol, oneOf, instead, others, story, FLAT, found, oneKind, main, icons, colorOf, name, read, learn, paint, words, PAINT, flat, barsOf: bars };
})();
