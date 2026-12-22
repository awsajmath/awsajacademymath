/* Kit tool: position (on, under, next to, in front of, behind, above, far from). Key and set-up keys as before:
   { k: 'position', obj: 'teddy' | 'ball' | 'cat' | 'car' | 'apple' | 'cup' ..., hide: true (the position word is ? until shown), color,
   spot: 'on' | 'under' | 'next' | 'front' | 'behind' | 'above' | 'far' (or the words: 'next to', 'in front of', ...: where it starts) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the picture to a place (it settles on the nearest place);
   tap a dashed circle = put it there; tap the table = put it on the table; tap the picture = show the word (tap again: ?).
   Under the picture: the position word (a "?" to show when hidden) and Say it. Behind the gear: Picture (which thing),
   Hide the word after each move / Show the word. Show steps: find the table, look at the thing, then the word. */
/* ---------------- window.AwsajJobs: a problem's own picture, worked step by step (Tim, 22 Dec: tools are improved, not taken off)
   A set-up with `job` opens one of the pictures below instead of the tool's free picture; without `job` nothing changes.
     wrap(def)          adds the jobs to a tool (Turns, Pattern blocks, Paper folding, Walk the edge, Position, Grid map, Side and top
                        view call it just before TK.define); J[job] = (c, K) => ({ kind, eq, steps: [{ say, D }] })
     D = { el: [...] }  a 640 x 360 picture. Every element has an id i and a place x, y, r (turn in degrees): from one step to the next
                        an element that moved slides or turns to its new place (via: [[x, y, r], ...] stops on the way), a new line
                        draws itself, anything else new comes in; w: 1 = together with the one before
     types  p polygon (p: points round 0,0)  c circle / oval (R, ry)  l line (d)  a part of a turn (R, a0, a1: degrees clockwise from up)
            t words  b a label in a box  g a blue ring (W, H)  m a picture (t: name, z: size)  h arrow or clock hand (len)
   Try it: the first step's picture. Tap a thing = ring it; tap a block or an arrow = turn it; drag a block to move it. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, SM = window.AwsajSM; if (!TK || !W1 || !SM || window.AwsajJobs) return;
  const { esc, NS, size, HELPBTN } = TK.util, W = 640, H = 360, INK = '#1d2733', BLUE = '#1857b8';
  const C = { o: ['#ffd8b5', '#c2600f'], g: ['#cdeedb', '#1e7a45'], y: ['#fde68a', '#b98a00'], a: ['#ffffff', BLUE], b: ['#dbe8fb', INK], w: ['#ffffff', INK], n: ['#eef1f5', '#7b8896'], r: ['#f5aaa4', '#a8231b'], p: ['#e6d9fb', '#6a3fc0'], k: ['#dbe8fb', BLUE],
    G: ['#4caf50', '#1d5c22'], O: ['#f28c28', '#8a4a08'], R: ['#e8524a', '#8c1f19'], Y: ['#f5c518', '#7d6200'], B: ['#3b7dd8', '#173f7a'], V: ['#8e5cc4', '#4c2a78'], N: ['#7a4a22', '#3f2510'], S: ['#cfd6de', INK], T: ['#e9b97e', '#7a5226'], L: ['#7cc4ee', '#1d5b83'], P: ['#ee5fa0', '#8a1f50'] };
  // a narrow panel: the words get the full width, the buttons stand under them
  if (!document.getElementById('jb-css')) { const e = document.createElement('style'), q = '.wyt.narrow.dmstack:has(svg.jb) .wy-dm:has(.dm-card)'; e.id = 'jb-css'; e.textContent = `${q} .dm-card { grid-column: 1 / -1; grid-row: 1; } ${q} .dm-nav { grid-column: 1; grid-row: 2; justify-self: start; } ${q} .dm-play, ${q} .dm-opt { grid-column: 2; grid-row: 2; justify-self: end; }`; document.head.appendChild(e); }
  const f1 = v => (+v).toFixed(1), rad = d => d * Math.PI / 180, up = (r, d) => [r * Math.sin(rad(d)), -r * Math.cos(rad(d))], cap = t => t[0].toUpperCase() + t.slice(1), an = w => (/^[aeiou]/.test(w) ? 'an ' : 'a ') + w, pl = (n, w) => `${n} ${n === 1 ? w : w + 's'}`, upto = n => Array.from({ length: n }, (_, i) => i + 1);
  const and = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1], eqA = (l, v) => d => `<span class="eq-op">${esc(l)}</span>${TK.EQ.a(v, d)}`;
  /* the shapes, one block side = 100 (points round the middle, y down) */
  const reg = (n, r, a0) => upto(n).map(i => up(r, a0 + (i - 1) * 360 / n)), ctr = p => { const x = p.map(q => q[0]), y = p.map(q => q[1]), cx = (Math.min(...x) + Math.max(...x)) / 2, cy = (Math.min(...y) + Math.max(...y)) / 2; return p.map(q => [q[0] - cx, q[1] - cy]); };
  const h3 = 86.6, SHP = {
    triangle: reg(3, 57.7, 0), square: ctr([[0, 0], [100, 0], [100, 100], [0, 100]]), rectangle: ctr([[0, 0], [130, 0], [130, 65], [0, 65]]), 'two squares': ctr([[0, 0], [130, 0], [130, 65], [0, 65]]), strip: ctr([[0, 0], [30, 0], [30, 110], [0, 110]]), hexagon: reg(6, 62, 30), pentagon: reg(5, 62, 0), rhombus: ctr([[50, 0], [150, 0], [100, h3], [0, h3]]), trapezoid: ctr([[35, 0], [105, 0], [140, 60], [0, 60]]),
    parallelogram: ctr([[40, 0], [140, 0], [100, 55], [0, 55]]), 'corner triangle': [[-33.3, -33.3], [66.7, -33.3], [-33.3, 66.7]], 'long triangle': ctr([[0, 0], [150, 75], [0, 75]]), sail: ctr([[0, 0], [62, 105], [0, 105]]), roof: ctr([[75, 0], [150, 62], [0, 62]]), kite: ctr([[35, 0], [70, 42], [35, 115], [0, 42]]), 'thin triangle': ctr([[0, 60], [75, 0], [125, 32]]),
    arrowhead: ctr([[50, 0], [100, 115], [50, 72], [0, 115]]), 'L shape': ctr([[0, 0], [55, 0], [55, 55], [110, 55], [110, 105], [0, 105]]), 'house shape': ctr([[50, 0], [100, 38], [100, 110], [0, 110], [0, 38]]), 'cut square': ctr([[0, 0], [90, 0], [40, 40], [40, 72], [90, 110], [0, 110]]), star: upto(12).map(i => up(i % 2 ? 62 : 36, (i - 1) * 30)), 'notch shape': ctr([[0, 0], [60, 0], [60, 38], [38, 38], [38, 74], [60, 74], [60, 112], [0, 112]]),
    chevron: ctr([[60, 0], [120, 62], [92, 92], [60, 58], [28, 92], [0, 62]]), 'corner shape': ctr([[0, 0], [110, 0], [110, 55], [62, 55], [62, 110], [0, 110]]), 'clipped square': ctr([[32, 0], [110, 0], [110, 110], [0, 110], [0, 32]]), octagon: reg(8, 60, 22.5), 'odd pentagon': ctr([[0, 12], [78, 0], [112, 40], [92, 92], [16, 100]]), tee: ctr([[0, 0], [70, 0], [70, 20], [50, 20], [50, 50], [20, 50], [20, 20], [0, 20]]), flag: ctr([[0, 0], [62, 24], [10, 48], [10, 110], [0, 110]]), house: ctr([[50, 0], [100, 45], [100, 105], [0, 105], [0, 45]]), 'arrow': ctr([[50, 0], [100, 52], [70, 52], [70, 115], [30, 115], [30, 52], [0, 52]]),
    semicircle: [[-58, 25]].concat(upto(25).map(i => [58 * Math.cos(rad(180 + i * 7.2)), 25 + 58 * Math.sin(rad(180 + i * 7.2))])) };
  const ROUND = { circle: 0, oval: 0, semicircle: 1 }, SIDES = n => n in ROUND ? ROUND[n] : SHP[n].length;
  // what a child calls it (a turned or a long one keeps its name)
  const CALL = { 'corner triangle': 'triangle', 'long triangle': 'triangle', 'thin triangle': 'triangle', sail: 'triangle', roof: 'triangle', strip: 'rectangle', 'two squares': 'rectangle', 'house shape': 'pentagon', 'odd pentagon': 'pentagon', 'clipped square': 'pentagon' }, call = n => CALL[n] || n;
  const pts = (n, k) => SHP[n].map(p => [p[0] * k, p[1] * k]);
  // a shape as an element, k = its size (1 = the block)
  const sh = (i, n, x, y, k, o) => n === 'circle' ? { i, t: 'c', x, y, R: 54 * k, c: 'Y', sh: n, ...o } : n === 'oval' ? { i, t: 'c', x, y, R: 60 * k, ry: 37 * k, c: 'Y', sh: n, ...o } : { i, t: 'p', x, y, p: pts(n, k), c: 'G', sh: n, ...(n === 'two squares' ? { cut: [[0, -32.5 * k], [0, 32.5 * k]] } : {}), ...o };
  const txt = (i, x, y, t, fs, c, o) => ({ i, t: 't', x, y, tx: String(t), fs: fs || 28, c: c || INK, ...o }), lab = (i, x, y, t, c, fs, o) => ({ i, t: 'b', x, y, tx: String(t), fs: fs || 28, c: c || 'w', ...o }), line = (i, d, s, sw, o) => ({ i, t: 'l', d, s: s || INK, sw: sw || 6, ...o }), ring = (i, x, y, w, h, o) => ({ i, t: 'g', x, y, W: w, H: h, ...o }), pic = (i, n, x, y, z, o) => ({ i, t: 'm', x, y, tx: n, z, ...o });
  const lw = (t, fs) => Math.max(fs * 1.7, String(t).length * fs * 0.56 + fs * 0.9);
  // pictures the map set does not have (100 x 100)
  const pk = 'stroke="#1c2733" stroke-width="4" stroke-linejoin="round"', PX = {
    star: `<path d="${reg(10, 1, 0).map((p, i) => (i ? 'L' : 'M') + f1(50 + p[0] * (i % 2 ? 18 : 44)) + ' ' + f1(52 + p[1] * (i % 2 ? 18 : 44))).join('')}Z" fill="#f28c28" ${pk}/>`, heart: `<path d="M50 88 C4 56 8 18 32 18 Q46 18 50 34 Q54 18 68 18 C92 18 96 56 50 88Z" fill="#e2574c" ${pk}/>`,
    car: `<path d="M6 66 V50 Q8 44 22 42 L34 24 H64 L78 42 Q94 44 94 54 V66 Z" fill="#e2574c" ${pk}/><path d="M38 30 H48 V42 H31 Z M54 30 H62 L70 42 H54 Z" fill="#cfe8fa" ${pk}/><circle cx="27" cy="68" r="11" fill="#3b4450" ${pk}/><circle cx="73" cy="68" r="11" fill="#3b4450" ${pk}/>`, ball: `<circle cx="50" cy="50" r="38" fill="#3b82f6" ${pk}/><path d="M16 34 Q50 58 84 34" fill="none" stroke="#fff" stroke-width="8"/>`,
    wolf: `<path d="M16 12 L38 28 H62 L84 12 V52 L50 90 L16 52 Z" fill="#8b96a3" ${pk}/><path d="M34 60 L50 90 L66 60 Q50 50 34 60Z" fill="#fff" ${pk}/><circle cx="36" cy="46" r="5" fill="#1c2733"/><circle cx="64" cy="46" r="5" fill="#1c2733"/><circle cx="50" cy="82" r="6" fill="#1c2733"/>`, door: `<rect x="22" y="8" width="56" height="84" fill="#a8703f" ${pk}/><circle cx="66" cy="52" r="5" fill="#f6c945" ${pk}/>`,
    carpet: `<rect x="6" y="28" width="88" height="46" rx="6" fill="#ee7fb0" ${pk}/><rect x="18" y="38" width="64" height="26" fill="none" stroke="#fff" stroke-width="4"/>`, fence: `<path d="M4 44 H96 M4 66 H96" stroke="#a8703f" stroke-width="10"/><path d="M12 30 h10 v56 h-10z M36 30 h10 v56 h-10z M60 30 h10 v56 h-10z M82 30 h10 v56 h-10z" fill="#c98a4b" ${pk}/>`,
    log: `<rect x="8" y="34" width="80" height="36" rx="16" fill="#a8703f" ${pk}/><ellipse cx="84" cy="52" rx="11" ry="18" fill="#e9c79a" ${pk}/>`, x: `<path d="M20 20 L80 80 M80 20 L20 80" stroke="#c02626" stroke-width="16" stroke-linecap="round"/>`, box: `<rect x="8" y="16" width="84" height="74" fill="#d9a05f" ${pk}/><path d="M8 36 H92 M50 16 V36" stroke="#1c2733" stroke-width="4"/>`,
    hay: `<rect x="4" y="24" width="92" height="66" rx="5" fill="#f0c94d" ${pk}/><path d="M4 46 H96 M4 68 H96 M30 24 V90 M70 24 V90" stroke="#b98a00" stroke-width="4"/>`, bench: `<path d="M4 34 H96 V48 H4Z M14 48 H26 V90 H14Z M74 48 H86 V90 H74Z" fill="#b9793f" ${pk}/>`, table: `<path d="M4 22 H96 V36 H4Z M12 36 H22 V92 H12Z M78 36 H88 V92 H78Z" fill="#c98a4b" ${pk}/>`,
    eye: `<path d="M4 50 Q50 6 96 50 Q50 94 4 50Z" fill="#fff" ${pk}/><circle cx="50" cy="50" r="17" fill="#1857b8" ${pk}/>` };
  function one(e, X) {
    const c = C[e.c] || [e.c, INK], P = p => p.map(q => f1(q[0]) + ',' + f1(q[1])).join(' '), sw = e.sw || 5, x = X ? X.x : e.x || 0, y = X ? X.y : e.y || 0, r = X && X.r != null ? X.r : e.r || 0; let h = '';
    const dash = e.dash ? ' stroke-dasharray="12 9"' : '';
    if (e.t === 'p') h = `<polygon points="${P(e.p)}" fill="${e.nf ? 'none' : c[0]}" stroke="${e.s || c[1]}" stroke-width="${sw}" stroke-linejoin="round"${dash}/>` + (e.cut ? `<path d="M${f1(e.cut[0][0])} ${f1(e.cut[0][1])} L${f1(e.cut[1][0])} ${f1(e.cut[1][1])}" stroke="${e.s || c[1]}" stroke-width="${sw}"/>` : '') + (e.lb != null ? `<text transform="rotate(${-r})" font-size="${e.fs || 30}" font-weight="800" fill="${INK}" text-anchor="middle" dominant-baseline="central">${esc(e.lb)}</text>` : '');
    else if (e.t === 'c') h = `<ellipse rx="${f1(e.R)}" ry="${f1(e.ry || e.R)}" fill="${e.nf ? 'none' : c[0]}" stroke="${e.s || c[1]}" stroke-width="${sw}"${dash}/>` + (e.lb != null ? `<text font-size="${e.fs || 30}" font-weight="800" fill="${INK}" text-anchor="middle" dominant-baseline="central">${esc(e.lb)}</text>` : '');
    else if (e.t === 'l') h = `<path d="${e.d}" fill="none" stroke="${e.s}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"${dash}/>`;
    else if (e.t === 'a') { const f = Math.abs(e.a1 - e.a0) > 180 ? 1 : 0, s = e.a1 > e.a0 ? 1 : 0, A = k => { const p = up(k, e.a0), q = up(k, e.a1); return `M${f1(p[0])} ${f1(p[1])} A${f1(k)} ${f1(k)} 0 ${f} ${s} ${f1(q[0])} ${f1(q[1])}`; }; h = `<path d="${A(e.R / 2)}" fill="none" stroke="${c[0]}" stroke-width="${f1(e.R)}"/><path d="${A(e.R)}" fill="none" stroke="${c[1]}" stroke-width="6"/>`; }
    else if (e.t === 't') h = `<text font-size="${e.fs}" font-weight="800" fill="${e.c}" text-anchor="middle" dominant-baseline="central" paint-order="stroke" stroke="#fff" stroke-width="${e.fs > 20 ? 5 : 3}">${esc(e.tx)}</text>`;
    else if (e.t === 'b') { const w = lw(e.tx, e.fs), hh = e.fs * 1.5; h = `<rect x="${f1(-w / 2)}" y="${f1(-hh / 2)}" width="${f1(w)}" height="${f1(hh)}" rx="11" fill="${c[0]}" stroke="${c[1]}" stroke-width="3"/><text y="1" font-size="${e.fs}" font-weight="800" fill="${e.c === 'a' ? BLUE : INK}" text-anchor="middle" dominant-baseline="central">${esc(e.tx)}</text>`; }
    else if (e.t === 'g') h = `<rect x="${f1(-e.W / 2)}" y="${f1(-e.H / 2)}" width="${f1(e.W)}" height="${f1(e.H)}" rx="18" fill="none" stroke="${e.s || BLUE}" stroke-width="7"/>`;
    else if (e.t === 'm') { const f = PX[e.tx] ? () => PX[e.tx] : window.AwsajMapPics && window.AwsajMapPics(e.tx); h = f ? `<svg x="${f1(-e.z / 2)}" y="${f1(-e.z / 2)}" width="${f1(e.z)}" height="${f1(e.z)}" viewBox="0 0 100 100" overflow="visible">${f()}</svg>` : `<rect x="${-e.z / 2}" y="${-e.z / 4}" width="${e.z}" height="${e.z / 2}" rx="8" fill="#fff" stroke="${INK}" stroke-width="3"/><text font-size="${f1(Math.min(24, e.z / e.tx.length * 1.5))}" font-weight="800" text-anchor="middle" dominant-baseline="central">${esc(e.tx)}</text>`; }
    else if (e.t === 'h') { const L = e.len, w = e.w1 || 12, hd = Math.min(34, L * 0.3), col = c[0] === '#ffffff' ? c[1] : c[1]; h = e.hand ? `<line y1="14" y2="${-L}" stroke="${e.s || col}" stroke-width="${w}" stroke-linecap="round"/>` : `<path d="M${-w / 2} 0 V${f1(-L + hd)} H${f1(-w / 2 - hd * 0.38)} L0 ${-L} L${f1(w / 2 + hd * 0.38)} ${f1(-L + hd)} H${w / 2} V0 Z" fill="${e.s || col}" stroke="#fff" stroke-width="2.5"/>`; }
    return `<g data-id="${esc(e.i)}"${e.dr || e.tn ? ' style="cursor:grab"' : ''}${e.o != null ? ` opacity="${e.o}"` : ''} transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(r)})${e.sx != null ? ` scale(${e.sx} 1)` : ''}">${h}</g>`;
  }
  function draw(ctx, D, T) {
    const bx = ctx.v.box, w = D.W || W, hh = D.H || H, key = JSON.stringify([D, T]); if (ctx.mode === 'show' && bx._jbKey === key && bx._jbSvg && bx._jbSvg.parentNode === bx) return void size(ctx, w, hh);
    let g = D.el.map(e => one(e, T && T.at[e.i])).join('');
    if (T) Object.keys(T.rg).forEach(i => { const e = D.el.find(q => q.i === i); if (!e) return; const [a, b] = ext(e), p = T.at[i] || e; g += one(ring('u' + i, p.x, p.y, a + 26, b + 26)); });
    bx.innerHTML = `<svg class="jb" viewBox="0 0 ${w} ${hh}" xmlns="${NS}" role="img" aria-label="${esc(D.al || 'The picture of the problem')}">${g}</svg>`; bx._jbKey = key; bx._jbSvg = bx.firstElementChild; size(ctx, w, hh);
    // nothing is cut off: a little more room when a label goes past the edge
    try { const b = bx._jbSvg.getBBox(), x0 = Math.min(0, b.x - 6), y0 = Math.min(0, b.y - 6), x1 = Math.max(w, b.x + b.width + 6), y1 = Math.max(hh, b.y + b.height + 6); if (b.width && (x0 < 0 || y0 < 0 || x1 > w || y1 > hh)) bx._jbSvg.setAttribute('viewBox', [x0, y0, x1 - x0, y1 - y0].map(f1).join(' ')); } catch (e) { /* not on the page yet */ }
  }
  const ext = e => e.t === 'p' ? [0, 1].map(k => Math.max(...e.p.map(q => q[k])) - Math.min(...e.p.map(q => q[k]))) : e.t === 'c' ? [2 * e.R, 2 * (e.ry || e.R)] : e.t === 'm' ? [e.z, e.z] : e.t === 'b' ? [lw(e.tx, e.fs), e.fs * 1.5] : [60, 60];
  function motion(q, svg, was, D) {
    const old = {}; (was ? was.el : []).forEach(e => { old[e.i] = e; }); const ch = D.el.filter(e => { const o = old[e.i]; return !o || o.x !== e.x || o.y !== e.y || (o.r || 0) !== (e.r || 0) || (o.sx == null ? 1 : o.sx) !== (e.sx == null ? 1 : e.sx) || e.via; });
    if (!was) { q.fade([...svg.querySelectorAll('[data-id]')], { ms: 450 }); return q; }
    const n = ch.filter(e => !e.w).length, k = n > 14 ? 0.35 : n > 8 ? 0.55 : 1;
    ch.forEach(e => { const el = svg.querySelector(`[data-id="${CSS.escape(e.i)}"]`), o = old[e.i], wi = e.w ? { with: true } : {}; if (!el) return;
      if (!o) { const ln = el.querySelectorAll('path, line'); if (e.t === 'l' && !e.dash || e.t === 'a') q.draw(ln, { ms: (e.ms || 600) * k, gap: 0, ...wi }); else if (e.t === 'g') q.draw(el.querySelector('rect'), { ms: 600 * k, ...wi }); else q.fade(el, { ms: 380 * k, ...wi }); return; }
      const fl = e.sx != null || o.sx != null, S = [[o.x || 0, o.y || 0, o.r || 0, o.sx == null ? 1 : o.sx]].concat(e.via || [], [[e.x || 0, e.y || 0, e.r || 0, e.sx == null ? 1 : e.sx]]), kf = [], m = S.length - 1, T = z => `translate(${f1(z[0])}px,${f1(z[1])}px) rotate(${f1(z[2])}deg)${fl ? ` scaleX(${z[3]})` : ''}`;
      S.forEach((z, j) => { if (j) kf.push({ offset: (j - 0.25) / m, transform: T(z) }); kf.push({ offset: j / m, transform: T(z), easing: 'ease-in-out' }); });
      q.to(el, kf, { ms: (e.ms || (m > 1 ? 620 : 850)) * m * (m > 1 ? 1 : k), ...wi }); });
    return q;
  }
  const J = {};
  const K = { SHP, SIDES, call, sh, pts, txt, lab, line, ring, pic, up, rad, cap, an, pl, and, upto, eqA, lw, ext, C, INK, BLUE, W, H, y: SM.y, o: SM.o, g: SM.g, a: SM.a, end: SM.end, J };
  // the answer step: its words, the set-up's own last words (also: "Circle *A*."), then Why and Class echo
  const mark = t => t.replace(/\*([^*]+)\*/g, (_, z) => SM.a(z)), fin = (c, say, why, echo) => say + (c.also ? ' ' + mark(c.also) : '') + SM.end(c.why || why, c.echo || echo);
  K.fin = fin; K.mark = mark;
  function planOf(c) { const f = J[c.job]; if (!f) return null; try { const p = f(c, K); return p && p.steps.length > 1 ? p : null; } catch (e) { console.warn('job', c.job, e); return null; } }
  function wrap(def) {
    const o = Object.assign({}, def), on = ctx => !!(ctx && ctx.s && ctx.s.job); let cur = false;
    const via = (k, f) => { const was = o[k]; def[k] = function (ctx, ...z) { return on(ctx) ? f.call(def, ctx, ...z) : typeof was === 'function' ? was.call(def, ctx, ...z) : was; }; if (was == null && ['ctrlAt', 'winW'].includes(k)) delete def[k]; };
    def.init = (c, ctx) => { cur = !!(c && c.job && planOf(c)); if (!cur) return o.init.call(def, c, ctx); const p = planOf(c); return { job: c, D: p.steps[0].D, tr: { at: {}, rg: {} }, rev: {} }; };
    if (o.redirect) def.redirect = (c, P) => c && c.job ? null : o.redirect.call(def, c, P);
    def.hideAnswer = (c, A) => c && c.job || !o.hideAnswer ? c : o.hideAnswer.call(def, c, A);
    via('demo', ctx => { const s = JSON.parse(ctx.start), p = planOf(s.job); return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map((x, i) => ({ say: x.say, run: S => { S.dm = x.D; }, mo: (q, svg) => motion(q, svg, i ? p.steps[i - 1].D : null, x.D) })) }); });
    via('draw', ctx => { const s = ctx.s; cur = true; draw(ctx, s.dm && ctx.mode === 'show' ? s.dm : s.D, s.dm && ctx.mode === 'show' ? null : s.tr); });
    via('read', () => []); via('steps', () => []); if (o.hasAnswer) via('hasAnswer', () => false); if (o.answer) via('answer', () => {}); if (o.fix) via('fix', () => {});
    via('controls', ctx => [{ t: 'btn', k: 'jclear', label: 'Start again', ic: 'reset', run: () => { ctx.s.tr = { at: {}, rg: {} }; } }]);
    via('shows', ctx => (ctx.s.dm && ctx.mode === 'show' ? ctx.s.dm : ctx.s.D).el.map(e => e.tx).filter(Boolean));
    via('summary', ctx => ({ job: ctx.s.job.job, ringed: Object.keys(ctx.s.tr.rg), moved: ctx.s.tr.at, coloured: 0, ink: (ctx.s.ink || []).length }));
    via('part', () => null); via('getCol', () => null); via('setCol', () => {}); if (typeof o.ctrlAt === 'function') via('ctrlAt', () => 'under');
    def.partLabel = (ctx, el) => on(ctx) ? 'A thing' : o.partLabel ? o.partLabel.call(def, ctx, el) : 'Part'; def.parts = (o.parts ? o.parts + ', ' : '') + '[data-tapme]';
    const idOf = (ctx, el) => { const g = el && el.closest && el.closest('[data-id]'), e = g && ctx.s.D.el.find(z => z.i === g.dataset.id); return e || null; };
    via('tap', (ctx, el) => { const s = ctx.s, e = idOf(ctx, el); if (ctx.mode === 'show' && s.dm) return; if (!e) return; TK.closePops();
      if (e.tn) return ctx.act(() => { const p = s.tr.at[e.i] || { x: e.x, y: e.y, r: e.r || 0 }; s.tr.at[e.i] = { ...p, r: (p.r + e.tn) % 360 }; });
      if (e.rg || e.dr || e.sh || e.t === 'm') return ctx.act(() => { if (s.tr.rg[e.i]) delete s.tr.rg[e.i]; else s.tr.rg[e.i] = 1; }); });
    def.mount = ctx => { if (!on(ctx)) return o.mount && o.mount.call(def, ctx); let off = [0, 0];
      W1.gestures(ctx, { noRing: () => true, grab: el => { const e = idOf(ctx, el); return e && e.dr && !(ctx.mode === 'show' && ctx.s.dm) ? { e, f: 1 } : null; },
        over: (ref, p) => { const e = ref.e, at = ctx.s.tr.at[e.i] || { x: e.x, y: e.y, r: e.r || 0 }; if (ref.f) { off = [p[0] - at.x, p[1] - at.y]; ref.f = 0; } ref.to = { x: p[0] - off[0], y: p[1] - off[1], r: at.r }; const g = ctx.v.box.querySelector(`[data-id="${CSS.escape(e.i)}"]`); if (g) g.setAttribute('transform', `translate(${f1(ref.to.x)} ${f1(ref.to.y)}) rotate(${at.r})`); return { text: '' }; },
        drop: ref => { if (!ref.to) return; const c = v => (a, b) => Math.max(a, Math.min(b, v)); ctx.act(() => { ctx.s.tr.at[ref.e.i] = { x: c(ref.to.x)(10, W - 10), y: c(ref.to.y)(10, H - 10), r: ref.to.r }; }); } }); };
    const mid = ctx => { const r = ctx.v.box.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
    const HP = [{ demo: 'tap', say: 'Tap a shape or a picture to ring it. Tap an arrow or a block to turn it.', show: ctx => ({ tap: true, pts: [mid(ctx)] }) }, { demo: 'drag', say: 'Drag a block to move it. Then press Show me to see the steps.', show: ctx => { const m = mid(ctx); return { pts: [[m[0] - 80, m[1]], m] }; } }];
    const swap = (k, v) => { const z = o[k]; Object.defineProperty(def, k, { configurable: true, enumerable: true, get: () => cur ? v : z }); };
    swap('help', HP); swap('tips', ['Ask students to say what will happen before each step.', 'Show me works the problem step by step.']); swap('coach', [HELPBTN]);
    return def;
  }
  window.AwsajJobs = { wrap, K, J, planOf };
})();
/* Position and Side and top view: the set-up field job (Tim, 22 Dec), drawn by window.AwsajJobs.
     row    { items: [names or shapes, '' = empty], ask: 'middle' | 'right' | 'left', of }      a finger moves along the row
     stack  { ask: 'color' | 'draw', n, top, bottom, mid }                                      top and bottom; above and below
     spots  { obj, base: 'table' | 'box' | 'bench' | 'hay', seq: ['in', 'behind', 'on'], ask: 'move' | 'copy' | 'differ' }
     scene  { ask: 'say' | 'copy' }                                                             tree, cat, house, girl, car: opposite, between, behind, in front
     view   { a, b, ask: 'two' | 'hidden' | 'find' }                                            the same 2 things seen from the front and from the back */
(function () {
  'use strict';
  const A = window.AwsajJobs; if (!A) return;
  const { J, K } = A, { SHP, sh, txt, lab, line, ring, pic, cap, an, pl, upto, and, eqA, fin, C, INK, BLUE, y, o, g, a } = K, GR = '#7b8896', f1 = v => (+v).toFixed(1), sq = (i, x, yy, z, c, o2) => ({ i, t: 'p', x, y: yy, p: [[-z / 2, -z / 2], [z / 2, -z / 2], [z / 2, z / 2], [-z / 2, z / 2]], c, ...o2 });
  const thing = (i, n, x, yy, z, o2) => SHP[n] || n === 'circle' ? sh(i, n, x, yy, z / 118, { c: { circle: 'P', square: 'O', triangle: 'G' }[n] || 'B', ...o2 }) : pic(i, n, x, yy, z, o2);
  J.row = c => {
    const L = c.items, n = L.length, w = 620 / n, X = i => 10 + w * (i + 0.5), Y = 170, z = Math.min(w * 0.78, 150), B = L.map((_, i) => sq('b' + i, X(i), Y, w - 8, 'w', { w: 1 })), P = L.map((q, i) => q ? thing('p' + i, q, X(i), Y, z, { w: 1 }) : null).filter(Boolean), base = [...(c.boxes ? B : []), ...P], lt = c.letters ? L.map((_, i) => txt('l' + i, X(i), Y + z / 2 + 42, 'ABCDEF'[i], 34)) : [], S = [];
    if (c.ask === 'middle') { const m = (n - 1) / 2, dn = (i, k) => ({ i, t: 'c', x: X(k), y: 46, R: 16, c: 'o' }); S.push({ say: `There are ${y(n + ' things')} in a row.`, D: { el: [...base, ...lt, dn('d0', 0), { ...dn('d1', n - 1), w: 1 }] } }, { say: `Start at the 2 ends. Move ${o('1 step in')} from each side.`, D: { el: [...base, ...lt, dn('d0', m), { ...dn('d1', m), w: 1 }] } }, { say: `They meet here. There is ${g('1 thing on each side')}.`, D: { el: [...base, ...lt, dn('d0', m), { ...dn('d1', m), w: 1 }, ring('r0', X(0), Y, z + 22, z + 22, { s: C.g[1] }), ring('r1', X(n - 1), Y, z + 22, z + 22, { s: C.g[1] })] } }, { say: fin(c, `${a(cap(c.letters ? 'ABCDEF'[m] + ', the ' + L[m] : 'the ' + L[m]))} is in the middle.`, 'The middle one has the same number of things on each side.', 'The <b>middle</b>: 1 on each side.'), D: { el: [...base, ...lt, ring('g', X(m), Y, z + 26, z + 26)] } }); return { kind: 'find the middle', eq: eqA('In the middle:', c.letters ? 'ABCDEF'[m] : 'the ' + L[m]), steps: S }; }
    const f = L.indexOf(c.of), dr = c.ask === 'left' ? -1 : 1, side = c.ask || 'right', T = L.map((q, i) => i).filter(i => L[i] && (i - f) * dr > 0), end = dr > 0 ? n - 1 : 0, ar = { i: 'ar', t: 'h', x: X(f), y: Y + w / 2 + 40, r: 90 * dr, len: Math.abs(X(end) - X(f)) + 20, w1: 12, s: C.o[1], c: 'k' }, dt = (i, via) => ({ i: 'dt', t: 'c', x: X(i), y: Y - w / 2 - 26, R: 15, c: 'r', ...(via ? { via, ms: 600 } : {}) }); S.push({ say: `Find ${y('the ' + c.of)}. Put your finger on it.`, D: { el: [...base, dt(f), txt('lf', 60, 330, 'left', 28), txt('rt', 580, 330, 'right', 28)] } }, { say: `${cap(side)} is ${o('this way')}.`, D: { el: [...base, dt(f), ar, txt('lf', 60, 330, 'left', 28), txt('rt', 580, 330, 'right', 28)] } }, { say: `Move your finger ${side}. Stop at each shape: ${and(T.map(i => L[i]))}.`, D: { el: [...base, dt(end, upto(Math.abs(end - f) - 1).map(k => [X(f + k * dr), Y - w / 2 - 26, 0])), ar, txt('lf', 60, 330, 'left', 28), txt('rt', 580, 330, 'right', 28)] } }, { say: fin(c, `Circle ${a(and(T.map(i => 'the ' + L[i])))}.`, `They are on the ${side} side of the ${c.of}.`, `To the <b>${side}</b> of the ${c.of}.`), D: { el: [...base, ar, ...T.map(i => ring('g' + i, X(i), Y, w - 2, w - 2)), txt('lf', 60, 330, 'left', 28), txt('rt', 580, 330, 'right', 28)] } }); return { kind: 'left and right of it', eq: eqA(`To the ${side}:`, and(T.map(i => 'the ' + L[i]))), steps: S };
  };
  J.stack = c => {
    if (c.ask === 'draw') { const z = 106, Y = i => 62 + i * 116, B = [0, 1, 2].map(i => sq('b' + i, 320, Y(i), z + 6, 'w', { w: 1 })), M = thing('m', c.mid, 320, Y(1), 84), up2 = { i: 'u', t: 'h', x: 230, y: Y(1), r: 0, len: 128, w1: 12, s: C.o[1], c: 'k' }, dn = { i: 'd', t: 'h', x: 230, y: Y(1), r: 180, len: 128, w1: 12, s: C.g[1], c: 'k' }, la = lab('la', 130, Y(0), 'above', 'o', 30), lb = lab('lb', 130, Y(2), 'below', 'g', 30), wait = (i, n, x) => thing(i, n, x, 180, 84); return { kind: 'above and below', eq: eqA('Above; below:', `${c.top}; ${c.bottom}`), steps: [{ say: `Find ${y('the ' + c.mid)}. It is in the middle.`, D: { el: [...B, M, wait('A', c.top, 480), wait('B', c.bottom, 580)] } }, { say: `Above is ${o('up')}. Go up 1 box.`, D: { el: [...B, M, up2, la, wait('A', c.top, 480), wait('B', c.bottom, 580)] } }, { say: `Draw ${an(c.top)} there. It is above the ${c.mid}.`, D: { el: [...B, M, up2, la, thing('A', c.top, 320, Y(0), 84), wait('B', c.bottom, 580)] } }, { say: `Below is ${g('down')}. Go down 1 box. Draw ${an(c.bottom)}.`, D: { el: [...B, M, up2, dn, la, lb, thing('A', c.top, 320, Y(0), 84), thing('B', c.bottom, 320, Y(2), 84)] } }, { say: fin(c, `The ${c.top} is ${a('above')} the ${c.mid}. The ${c.bottom} is ${a('below')} it.`, 'Above is higher up. Below is lower down.', 'Up is <b>above</b>. Down is <b>below</b>.'), D: { el: [...B, M, la, lb, thing('A', c.top, 320, Y(0), 84), thing('B', c.bottom, 320, Y(2), 84), ring('g', 320, Y(0), 122, 118), ring('h', 320, Y(2), 122, 118)] } }] }; }
    const n = c.n, z = Math.min(84, 340 / n), Y = i => 180 + (i - (n - 1) / 2) * z, B = upto(n).map((_, i) => sq('b' + i, 320, Y(i), z, 'w', { w: 1 })), pt = (i, k) => ({ ...sq('c' + i, 320, Y(i), z, k) }), dt = (i, via) => ({ i: 'h', t: 'h', x: 200, y: Y(i), r: 90, len: 66, w1: 12, s: C.o[1], c: 'k', ...(via ? { via, ms: 500 } : {}) }), CC = { red: 'R', blue: 'B', green: 'G', yellow: 'Y' }; return { kind: 'top and bottom', eq: eqA('Top; bottom:', `${c.top}; ${c.bottom}`), steps: [{ say: `Here is a tower of ${y(n + ' cubes')}. Start on the table.`, D: { el: [...B, line('tb', 'M150 356 H490', '#a8703f', 9), dt(n - 1)] } }, { say: `Go up, cube by cube, to ${o('the top')}. No cube is higher.`, D: { el: [...B, line('tb', 'M150 356 H490', '#a8703f', 9), dt(0, upto(n - 2).map(k => [200, Y(n - 1 - k), 90]))] } }, { say: `Color the top cube ${c.top}.`, D: { el: [...B, line('tb', 'M150 356 H490', '#a8703f', 9), dt(0), pt(0, CC[c.top])] } }, { say: `Go down to ${g('the bottom')}. No cube is lower. Color it ${c.bottom}.`, D: { el: [...B, line('tb', 'M150 356 H490', '#a8703f', 9), dt(n - 1, upto(n - 2).map(k => [200, Y(k), 90])), pt(0, CC[c.top]), pt(n - 1, CC[c.bottom])] } }, { say: fin(c, `The top cube is ${a(c.top)}. The bottom cube is ${a(c.bottom)}.`, 'Top is the highest. Bottom is the lowest.', 'Highest: <b>top</b>. Lowest: <b>bottom</b>.'), D: { el: [...B, line('tb', 'M150 356 H490', '#a8703f', 9), pt(0, CC[c.top]), pt(n - 1, CC[c.bottom]), lab('t1', 450, Y(0), 'top', 'a', 32), lab('t2', 470, Y(n - 1), 'bottom', 'a', 32)] } }] };
  };
  // one thing at a place: where it stands, and if it is drawn before (behind) the base
  const SP = { on: [0, -1], under: [0, 0.32], in: [0, -0.62], behind: [0, -0.5], 'in front of': [0, 0.42], 'next to': [1.05, 0.2] };
  const BASE = { box: (x, yy, s) => [{ i: 'bs', t: 'p', x, y: yy, c: '#e3b678', s: INK, p: [[-0.5 * s, -0.34 * s], [0.5 * s, -0.34 * s], [0.5 * s, 0.4 * s], [-0.5 * s, 0.4 * s]] }, { i: 'bh', t: 'p', x, y: yy, c: '#8a5f33', s: INK, p: [[-0.41 * s, -0.25 * s], [0.41 * s, -0.25 * s], [0.41 * s, 0.31 * s], [-0.41 * s, 0.31 * s]] }], table: (x, yy, s) => [pic('bs', 'table', x, yy, s)], bench: (x, yy, s) => [pic('bs', 'bench', x, yy, s)], hay: (x, yy, s) => [pic('bs', 'hay', x, yy, s)], log: (x, yy, s) => [pic('bs', 'log', x, yy, s)] };
  function spot(c, w, x, yy, s, id, via) { const p = SP[w], z = s * 0.46, B = BASE[c.base](x, yy, s).map(e => ({ ...e, i: id + e.i, w: 1 })), top = c.base === 'box' ? -0.34 : c.base === 'hay' ? -0.26 : c.base === 'bench' || c.base === 'log' ? -0.16 : -0.28, py = w === 'on' ? yy + top * s - z / 2 + 2 : w === 'under' ? yy + 0.24 * s : w === 'in' ? yy + 0.03 * s : w === 'behind' ? yy + top * s - z * 0.2 : w === 'in front of' ? yy + 0.4 * s - z * 0.42 : yy + 0.18 * s, O = pic(id + 'ob', c.obj, x + p[0] * s * 0.72, py, z, { dr: 1, ...(via ? { via, ms: 700 } : {}) }); return w === 'behind' ? [O, ...B] : [...B, O]; }
  J.spots = c => {
    const ob = c.obj, bs = c.base, S = [], t = w => `${w} the ${bs}`, WH = { on: 'On is on top.', under: 'Under is below, near the floor.', in: 'In is inside.', behind: 'Behind is at the back.', 'in front of': 'In front is on our side.', 'next to': 'Next to is beside it.' };
    if (c.ask === 'differ' || c.ask === 'copy') { const [w1, w2] = c.seq, P1 = spot(c, w1, 160, 200, 250, 'a'), P2 = c.ask === 'copy' ? [...BASE[bs](480, 200, 250).map(e => ({ ...e, i: 'bbs', w: 1 }))] : spot(c, w2, 480, 200, 250, 'b'), mid = line('md', 'M320 20 V340', GR, 4, { dash: 1 }), q = (P, k) => P.find(e => e.i === k + 'ob'), o1 = q(P1, 'a'), hh = (i, e, k) => ring(i, e.x, e.y, e.z + 14, e.z + 14, { s: k });
      if (c.ask === 'copy') { const o2 = { ...o1, i: 'cp', x: o1.x + 320, y: o1.y }; const wait = { ...o1, i: 'cp', x: 480, y: 40, z: o1.z }; return { kind: 'the same place', eq: eqA(`The ${ob}:`, t(w1)), steps: [{ say: `Look at the picture. Where is ${y('the ' + ob)}?`, D: { el: [...P1, mid, ...P2, wait] } }, { say: `It is ${o(t(w1))}. ${WH[w1]}`, D: { el: [...P1, mid, ...P2, wait, hh('r', o1, C.o[1])] } }, { say: `Move the other ${ob} to the same place.`, D: { el: [...P1, mid, ...P2, o2, hh('r', o1, C.o[1])] } }, { say: fin(c, `Draw the ${ob} ${a(t(w1))}.`, 'The same place means the same position word.', `The ${ob} is <b>${w1}</b> the ${bs}.`), D: { el: [...P1, mid, ...P2, o2, hh('g', o2, BLUE)] } }] }; }
      const o2 = q(P2, 'b'); if (c.who) return { kind: 'say what each one sees', eq: eqA(`The ${ob}:`, `${w1}; ${w2}`), steps: [{ say: `The same ${ob} and the same ${bs}. ${c.who[0]} and ${c.who[1]} stand on 2 sides.`, D: { el: [...P1, mid, ...P2, txt('n1', 160, 26, `${c.who[0]} sees`, 28), txt('n2', 480, 26, `${c.who[1]} sees`, 28)] } }, { say: `${c.who[0]} sees all of ${o('the ' + ob)}. It covers a part of the ${bs}.`, D: { el: [...P1, mid, ...P2, txt('n1', 160, 26, `${c.who[0]} sees`, 28), txt('n2', 480, 26, `${c.who[1]} sees`, 28), hh('r1', o1, C.o[1])] } }, { say: `${c.who[1]} sees all of ${g('the ' + bs)}. It covers a part of the ${ob}.`, D: { el: [...P1, mid, ...P2, txt('n1', 160, 26, `${c.who[0]} sees`, 28), txt('n2', 480, 26, `${c.who[1]} sees`, 28), hh('r1', o1, C.o[1]), ring('r2', 480, 208, 262, 170, { s: C.g[1] })] } }, { say: fin(c, `${c.who[0]}: the ${ob} is ${a(t(w1))}. ${c.who[1]}: the ${ob} is ${a(t(w2))}.`, 'The thing that covers the other one is in front.', `<b>${cap(w1)}</b> for ${c.who[0]}. <b>${cap(w2)}</b> for ${c.who[1]}.`), D: { el: [...P1, mid, ...P2, txt('n1', 160, 26, `${c.who[0]} sees`, 28), txt('n2', 480, 26, `${c.who[1]} sees`, 28), lab('w1', 160, 352, w1, 'a', 28), lab('w2', 480, 352, w2, 'a', 28)] } }] }; return { kind: 'what is different', eq: eqA('Different:', 'the ' + ob), steps: [{ say: 'Look at the 2 pictures. Compare each thing.', D: { el: [...P1, mid, ...P2] } }, { say: `The ${bs} is the same in both.`, D: { el: [...P1, mid, ...P2, ring('b1', 160, 208, 262, 210, { s: C.g[1] }), ring('b2', 480, 208, 262, 210, { s: C.g[1] })] } }, { say: `Here the ${ob} is ${o(t(w1))}.`, D: { el: [...P1, mid, ...P2, hh('r1', o1, C.o[1]), lab('w1', 160, 352, w1, 'o', 28)] } }, { say: `Here the ${ob} is ${o(t(w2))}.`, D: { el: [...P1, mid, ...P2, hh('r1', o1, C.o[1]), hh('r2', o2, C.o[1]), lab('w1', 160, 352, w1, 'o', 28), lab('w2', 480, 352, w2, 'o', 28)] } }, { say: fin(c, `Circle ${a('the ' + ob)}. It is in a different place.`, 'The things are the same. The place changed.', `<b>${cap(w1)}</b> here. <b>${cap(w2)}</b> there.`), D: { el: [...P1, mid, ...P2, hh('g1', o1, BLUE), hh('g2', o2, BLUE), lab('w1', 160, 352, w1, 'w', 28), lab('w2', 480, 352, w2, 'w', 28)] } }] }; }
    const T = c.seq, st = { x: 95, y: 260 }; const B0 = BASE[bs](370, 210, 270).map(e => ({ ...e, i: 'x' + e.i })); S.push({ say: `Here is ${y('the ' + ob)}. Listen for the place word.`, D: { el: [...B0, pic('xob', ob, st.x, st.y, 124, { dr: 1 })] } }); T.forEach((w, i) => S.push({ say: `Put the ${ob} ${o(w)} the ${bs}. ${WH[w]}`, D: { el: [...spot(c, w, 370, 210, 270, 'x', i ? [[590, 90, 0]] : null), lab('w', 100, 60, w, 'o', 34)] } })); S.push({ say: fin(c, `${cap(T.map(w => a(w)).join(', then '))}: we moved the ${ob} ${pl(T.length, 'time')}.`.replace(/^<span[^>]*>\w/, m => m.slice(0, -1) + m.slice(-1).toUpperCase()), 'The place word tells where it goes.', `Listen: <b>${T.join('</b>, <b>')}</b>.`), D: { el: [...spot(c, T[T.length - 1], 370, 210, 270, 'x'), ...T.map((w, i) => lab('z' + i, 100, 60 + i * 66, w, 'a', 32))] } }); return { kind: 'move it to the place', eq: eqA('The places:', T.join(', ')), steps: S };
  };
  J.peek = c => { const ob = c.obj, X = 320, Y = 190, bx = yy => pic('bx', c.base || 'box', X, yy, 210), O = pic('ob', ob, X, Y + 8, 120), gr = line('gr', 'M60 306 H580', C.g[1], 8); return { kind: 'lift and look', eq: eqA('From the front:', `I can't see the ${ob}`), steps: [{ say: `We stand at ${y('the front')}. We see only the box.`, D: { el: [gr, O, bx(Y + 6)] } }, { say: `Where is the ${ob}? Lift the box and look.`, D: { el: [gr, O, bx(66)].map(e => e.i === 'bx' ? { ...e, z: 210, x: 520, y: 110 } : e) } }, { say: `${o(`The ${ob} is here`)}. It was behind the box.`, D: { el: [gr, O, { ...bx(110), x: 520 }, ring('r', X, Y + 8, 138, 138, { s: C.o[1] })] } }, { say: `Put the box back. Now walk to ${g('the back')}. The ${ob} is on our side.`, D: { el: [gr, { ...bx(Y + 6) }, { ...O, i: 'ob2' }, { ...O, o: 0.01 }] } }, { say: fin(c, `From the front: ${a(`I can't see the ${ob}`)}. From the back: ${a(`I can see the ${ob}`)}.`, 'The box is in the way at the front.', 'Front: hidden. Back: we <b>see</b> it.'), D: { el: [gr, { ...bx(Y + 6) }, { ...O, i: 'ob2' }, ring('g', X, Y + 8, 138, 138)] } }] }; };
  J.level = c => { const L = c.items, X = [190, 450], Y = h => 300 - h * 42, w = c.name || 'balloon', P = L.map((h, i) => pic('p' + i, w, X[i], Y(h), 130)), hi = L[0] > L[1] ? 0 : 1, lo = 1 - hi, st = yy => ({ i: 'st', t: 'p', x: 320, y: yy, p: [[-300, -7], [300, -7], [300, 7], [-300, 7]], c: 'o', dr: 1 }), sd = ['on the left', 'on the right']; return { kind: 'a level stick', eq: eqA('Higher:', `the ${w} ${sd[hi]}`), steps: [{ say: `Hold ${y('a flat stick')} under the ${w}s.`, D: { el: [...P, st(344)] } }, { say: `Move it up to the top of ${o('this ' + w)}.`, D: { el: [...P, st(Y(L[lo]) - 68)] } }, { say: `The other ${w} is ${g('above the stick')}. It is further up.`, D: { el: [...P, st(Y(L[lo]) - 68), ring('r', X[hi], Y(L[hi]), 142, 142, { s: C.g[1] })] } }, { say: fin(c, `Circle ${a(`the ${w} ${sd[hi]}`)}. It is higher.`, 'Higher means further up.', 'Above the stick: <b>higher</b>.'), D: { el: [...P, st(Y(L[lo]) - 68), ring('g', X[hi], Y(L[hi]), 142, 142)] } }] }; };
  J.scene = c => { const T = { tree: [90, 150, 130], cat: [40, 236, 84], house: [330, 140, 160], girl: [555, 160, 120], car: [330, 292, 110] }, D = c.items || ['tree', 'cat', 'house', 'girl', 'car'], Q = n => { const t = T[n]; return pic('p' + n, n, t[0], t[1], t[2]); }, gr = line('gr', 'M20 346 H620', C.g[1], 8), al = D.map(Q), R = (n, k, i) => { const t = T[n]; return ring(i || 'r' + n, t[0], t[1], t[2] + 10, t[2] + 10, { s: k }); }, br = line('br', 'M150 44 V30 H555 V80', C.o[1], 6), cp = c.ask === 'copy', S = [];
    if (cp) { const o2 = ns => ns.map(Q), dash = D.map(n => { const t = T[n]; return sq('d' + n, t[0], t[1], t[2], 'w', { s: GR, dash: 1, w: 1 }); }); return { kind: 'build the same scene', eq: eqA('The same scene:', 'each thing in its place'), steps: [{ say: `Start with the 2 ends: ${o('the tree')} and ${o('the girl')}. They are opposite.`, D: { el: [gr, ...dash, ...o2(['tree', 'girl'])] } }, { say: `Put the house ${g('in between')}.`, D: { el: [gr, ...dash, ...o2(['tree', 'girl', 'house'])] } }, { say: `Put the cat ${g('by the tree')}.`, D: { el: [gr, ...dash, ...o2(['tree', 'girl', 'house', 'cat'])] } }, { say: `Put the car ${g('in front of the house')}.`, D: { el: [gr, ...dash, ...o2(D)] } }, { say: fin(c, `It is ${a('the same scene')}. Each thing is in the same place.`, 'Same things, same places: the same scene.', 'Same thing. <b>Same place</b>.'), D: { el: [gr, ...al, ...D.map(n => ({ ...R(n, BLUE), sw: 4 }))] } }] }; }
    S.push({ say: 'Look at the scene. Say where each thing is.', D: { el: [gr, ...al] } }, { say: `The girl is ${o('opposite')} the tree: on the other side.`, D: { el: [gr, ...al, br, R('girl', C.o[1])] } }, { say: `The house is ${g('in between')} the tree and the girl.`, D: { el: [gr, ...al, br, R('house', C.g[1])] } }, { say: `The car is ${o('in front of')} the house.`, D: { el: [gr, ...al, R('car', C.o[1])] } }, { say: fin(c, `The girl is ${a('opposite')} the tree. The house is ${a('in between')}. The car is ${a('in front')}.`, 'We say a place with the things near it.', 'Opposite. In between. In front.'), D: { el: [gr, ...al, lab('l1', 555, 254, 'opposite', 'a', 24), lab('l2', 330, 36, 'in between', 'a', 24), lab('l3', 476, 300, 'in front', 'a', 24)] } }); return { kind: 'say each place', eq: eqA('The house:', 'in between'), steps: S }; };
  // the two things seen from one side: near = the thing that stands closer
  const seen = (id, x, near, far, big) => { const z = 150, tall = { giraffe: 1, cow: 1 }; const F = pic(id + 'f', far, x, tall[far] ? 126 : 150, tall[far] ? 150 : z, { w: 1 }), N = pic(id + 'n', near, x + (tall[near] ? 0 : 0), tall[near] ? 178 : 190, big ? 176 : z, { w: 1 }); return [F, N]; };
  J.view = c => {
    const { a: t, b, ask = 'two' } = c, p1 = c.names || ['Ali', 'Sara'], S = [], tk = (id, n, yy, z) => pic(id, n, 320, yy, z || 92), top = [{ i: 'fl', t: 'p', x: 320, y: 180, c: '#e3f1da', s: INK, p: [[-120, -112], [120, -112], [120, 112], [-120, 112]] }, tk('B', b, 150), tk('A', t, 232)], eye = (i, yy, r, x) => pic(i, 'child', x || 320, yy, 62), f = c.front || 'front';
    void eye; const who = (k, yy) => [pic('k' + k, k ? 'girl' : 'child', 90, yy, 96), txt('kn' + k, 90, yy + 62, p1[k], 26)], frame = (x, k) => sq('fr' + k, x, 170, 262, '#f4f8fc', { w: 1 }), nm = (k, x) => txt('fn' + k, x, 330, ask === 'two' ? `${p1[k]} sees` : ['from the front', 'from the back'][k], 26);
    // step 1: from above: who stands where
    const map = [{ i: 'fl', t: 'p', x: 370, y: 180, c: '#e3f1da', s: INK, p: [[-160, -100], [160, -100], [160, 100], [-160, 100]] }, pic('B', b, 370, 142, 92), pic('A', t, 370, 226, 92)], P = (k, yy) => [pic('k' + k, k ? 'girl' : 'child', 370, yy, 66), txt('kn' + k, 480, yy, ask === 'two' ? p1[k] : k ? 'back' : 'front', 28)], look = (k) => ({ i: 'lk' + k, t: 'h', x: 330, y: k ? 60 : 300, r: k ? 180 : 0, len: 80, w1: 12, s: k ? C.g[1] : C.o[1], c: 'k' });
    void top; void who; const Q = [...map, ...P(0, 322), ...P(1, 38)];
    const vis = [seen('u', 165, t, b), seen('v', 475, b, t)];
    if (ask === 'find') { const X = [200, 440], T2 = [pic('T', b, 200, 170, 220), pic('O', t, 440, 185, 200)], h = (x, yy, via) => ({ i: 'hd', t: 'c', x, y: yy, R: 24, nf: 1, c: 'o', s: C.o[1], sw: 8, ...(via ? { via } : {}) }); void X; return { kind: 'find it and say where', eq: eqA(`The ${t}:`, `next to the ${b}`), steps: [{ say: `Which one is ${y('the ' + t)}?`, D: { el: [...T2, h(60, 320)] } }, { say: `This is ${o(an(b))}. It is not the ${t}.`, D: { el: [...T2, h(200, 170)] } }, { say: `This is ${g('the ' + t)}.`, D: { el: [...T2, h(440, 185)] } }, { say: fin(c, `Circle ${a('the ' + t)}. It is next to the ${b}.`, 'Say the name. Then say where it is.', `The ${t} is <b>next to</b> the ${b}.`), D: { el: [...T2, ring('g', 440, 185, 226, 226)] } }] }; }
    if (ask === 'hidden') { // the thing is behind the box from the front
      const m2 = [{ i: 'fl', t: 'p', x: 370, y: 180, c: '#e3f1da', s: INK, p: [[-160, -100], [160, -100], [160, 100], [-160, 100]] }, pic('A', t, 370, 134, 84), pic('B', b, 370, 222, 96)], Q2 = [...m2, ...P(0, 322), ...P(1, 38)], fr = [frame(165, 0), frame(475, 1)], v0 = [pic('u1', b, 165, 180, 190, { w: 1 })], v1 = [pic('v1', b, 475, 160, 190, { w: 1 }), pic('v2', t, 475, 220, 128, { w: 1 })], ok = c.right !== false;
      void ok; return { kind: 'can you see it?', eq: eqA('We see it from', 'the back'), steps: [{ say: `Look from above. The ${y(t)} is on 1 side of the ${b}.`, D: { el: Q2 } }, { say: `Look from ${o('the front')}. The ${b} is in the way.`, D: { el: [...Q2, look(0)] } }, { say: `From the front we see only the ${b}. ${o(`We can't see the ${t}`)}.`, D: { el: [...fr, ...v0, nm(0, 165), nm(1, 475)] } }, { say: `Go to ${g('the back')}. Now the ${t} is on our side.`, D: { el: [...fr, ...v0, ...v1, nm(0, 165), nm(1, 475)] } }, { say: fin(c, c.words || `From the front: I ${a("can't see")} the ${t}. From the back: I ${a('can see')} it.`, 'A thing can hide behind another thing.', `Front: hidden. Back: we <b>see</b> it.`), D: { el: [...fr, ...v0, ...v1, nm(0, 165), nm(1, 475), ring('g', 475, 170, 276, 276)] } }] }; }
    const fr = [frame(165, 0), frame(475, 1)]; return { kind: 'two sides, two views', eq: eqA(`The ${t}:`, 'in front; behind'), steps: [{ say: `Look from above. ${y(p1[0])} is on 1 side. ${y(p1[1])} is on the other side.`, D: { el: Q } }, { say: `${p1[0]} looks this way. ${o(`The ${t} is close`)}. The ${b} is far.`, D: { el: [...Q, look(0)] } }, { say: `${p1[1]} looks this way. ${g(`The ${b} is close`)}. The ${t} is far.`, D: { el: [...Q, look(0), look(1)] } }, { say: 'This is what each one sees.', D: { el: [...fr, ...vis.flat(), nm(0, 165), nm(1, 475)] } }, { say: fin(c, `${p1[0]}: the ${t} is ${a('in front of')} the ${b}. ${p1[1]}: the ${t} is ${a('behind')} the ${b}.`, `The ${t} did not move. The person stands in another place.`, `Same ${t}. <b>Different</b> side.`), D: { el: [...fr, ...vis.flat(), nm(0, 165), nm(1, 475), lab('q0', 165, 366, 'in front', 'a', 26), lab('q1', 475, 366, 'behind', 'a', 26)], H: 390 } }].map((q, i) => ({ ...q, D: { ...q.D, H: i > 2 ? 390 : 360 } })) };
  };
})();
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { esc, NS, P2S, elC, HELPBTN, size } = TK.util;
  const W = 900, H = 600, TB = { x0: 300, x1: 640, top: 270, floor: 480 };
  // the places: where the object sits (x, y = its feet), its scale and whether it is drawn behind the table
  const SPOTS = {
    on: { x: 470, y: TB.top, s: 1, w: 'on' }, under: { x: 410, y: TB.floor, s: 0.9, w: 'under' }, next: { x: 760, y: TB.floor, s: 1, w: 'next to' },
    front: { x: 540, y: 570, s: 1.15, w: 'in front of' }, behind: { x: 560, y: 420, s: 0.75, back: true, w: 'behind' }, above: { x: 470, y: 150, s: 1, w: 'above' },
    far: { x: 110, y: TB.floor, s: 0.85, w: 'far from' },
  };
  const ORDER = ['on', 'under', 'next', 'front', 'behind', 'above', 'far'];
  const OBJS = ['teddy', 'ball', 'cat', 'car', 'apple', 'cup', 'fish', 'flower', 'star'];
  const nm = o => o === 'teddy' ? 'teddy' : String(o);
  /* the two things and the word that the problem itself is about ("Circle the cat under the table.", "The star is to the _ of the
     circle."): the scene opens with those, never with a teddy and a table that are not in the question; null = not sure */
  const PW = 'in front of|next to|on top of|on the top of|inside|behind|under|below|above|beside|on|in', WD = { 'on top of': 'on', 'on the top of': 'on', inside: 'in', beside: 'next to' };
  const NO = /^(word|shape|shapes|animal|thing|things|fruit|picture|one|place|words|model|map|same|copy|seat|other|back|front|left|right|middle|top|bottom|dashed|slide|whole|path|end)$/;
  function fromWords(P) {
    const SM = window.AwsajSM; if (!SM || !P) return null;
    const two = x => String(x || '').replace(/(parking) (lot)|(soccer) (field)|(palm) (trees?)/g, z => z.replace(' ', '_')), I = SM.info(P), Q = two(I.low.replace(/[←→★]/g, ' ').replace(/\s+/g, ' ')), how = (I.how || []).join(' ').toLowerCase().replace(/l-hand side: ?/g, ''), A = two(String(I.answer || '').toLowerCase().replace(/[“”]/g, '')), n1 = '(?:the |a |an |my |your )?(?:blue |red |purple |green |yellow )?([a-z_]+)';
    if (/draw where|compare|sees|can see|see it|from each side|which seat|circle the seat|different|same|find where each|circle all/.test(Q)) return null;
    const mk = (a, w, b, b2) => { if (!a || !b || a === b || NO.test(a) || NO.test(b)) return null; w = WD[w] || w; [a, b, b2] = [a, b, b2].map(x => x && x.replace('_', ' ')); return /left|right/.test(w) ? { it: [a, w + ' of', b], ask: w } : { it: b2 ? [a, 'between', b, b2] : [a, w, b], ask: w }; }; let m;
    // left or right: the answer says which side
    if ((m = Q.match(/(?:draw|put|show) an? (\w+) to the (left|right) of the (\w+)/))) return mk(m[1], m[2], m[3]);
    if ((m = A.match(/the (\w+) is to the (left|right) of the (\w+)/))) return mk(m[1], m[2], m[3]);
    if ((m = Q.match(/the (\w+) is to the (left|right) of the (\w+)/)) && /^true/.test(A)) return mk(m[1], m[2], m[3]);
    if ((m = Q.match(/(?:is )?the (\w+) (?:is )?(?:to the )?(?:left (?:of )?or right of|left or right of|to the of) (?:the )?(\w+)/)) || (m = Q.match(/the (\w+) is to the of the (\w+)/))) { const s = A || how, l = /\bleft\b/.test(s), r = /\bright\b/.test(s); return l !== r ? mk(m[1], l ? 'left' : 'right', m[2]) : null; }
    if ((m = Q.match(/circle the \w+ to the (left|right) of the (\w+)/))) { const t = (A.match(/the (\w+)/) || how.match(/circle (?:the )?(\w+)\.?\s*$/) || [])[1]; return mk(t, m[1], m[2]); }
    // between two things
    if ((m = Q.match(/circle the \w+ between the (\w+) and the (\w+)/)) && A) return mk((A.match(/(?:the )?(\w+)/) || [])[1], 'between', m[1], m[2]);
    if ((m = Q.match(/the (\w+) is between the and the/)) && A) { const z = A.match(/(\w+) and (?:the )?(\w+)/); return z ? mk(m[1], 'between', z[1], z[2]) : null; }
    // two words to choose from: the answer is one of them
    if ((m = Q.match(/the (\w+) (?:is )?(on|under|above|below|behind|in) (?:or )?(on|under|above|below|behind|in) the (\w+)/))) { const s = A || how, h = [m[2], m[3]].filter(w => new RegExp('\\b' + w + '\\b').test(s)); return h.length === 1 ? mk(m[1], h[0], m[4]) : null; }
    if ((m = Q.match(new RegExp(`(?:which|circle the) \\w+ (?:is )?(above|below|under|next to) the (\\w+)`))) && NO.test((Q.match(/(?:which|circle the) (\w+)/) || [])[1])) { const t = ((A || (Q.match(/\? (.*)$/) || [])[1] || '').match(/the (\w+)/) || [])[1]; return mk(t, m[1], m[2]); }
    if ((m = Q.match(/(?:place for|draw) the (\w+)/)) && !/next to|above|below/.test(Q)) { const z = A.match(new RegExp(`(${PW}) the (\\w+)`)); return z ? mk(m[1], z[1], z[2]) : null; }
    // no words in the question (a picture): the steps of the answer name the two things
    if ((m = how.match(/find the (\w+)\. (?:look at )?the (\w+)(?: is (?:higher|lower|further \w+))?\. circle (above|below|under|left|right|on)\b(?! or)/))) return mk(m[2], m[3], m[1]);
    if ((m = how.match(/find the (\w+)\. look at the (\w+)\. circle (above|below|under|left|right|on)\b(?! or)/))) return mk(m[2], m[3], m[1]);
    if ((m = how.match(/look at the (\w+) and the (\w+)\. the \1 is (?:higher|lower)\. circle (above|below|under)/))) return mk(m[1], m[3], m[2]);
    if ((m = how.match(/find the (\w+)\. go (up|down)\. draw an? (\w+)/))) return mk(m[3], m[2] === 'up' ? 'above' : 'below', m[1]);
    // the words say it: circle, draw, show or find a thing in its place; else the answer's own sentence
    if ((m = Q.match(new RegExp(`(?:circle|draw|show|color|put|find|point to|which) ${n1} (?:is |goes )?(${PW}) (?:the |a )?(\\w+)`)))) return mk(m[1], m[2], m[3]);
    if ((m = A.match(new RegExp(`${n1} (?:is|are|goes) (?:only )?(${PW}) (?:the |a )(\\w+)`)))) return mk(m[1], m[2], m[3]);
    return null;
  }
  const def = {
    key: 'position', title: 'Position', icon: '🧸', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-position',
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    // Tim, 13 Dec: one tool. Position opens Position scene (tk/placescene.js) with the same thing and place
    redirect(c, P) {
      if (!(window.AwsajTK.defs || {}).placescene) return null;
      const own = fromWords(P); if (own) return { k: 'placescene', scene: 'table', items: [own.it], ask: own.ask, hide: true };
      const said = P && (P.text || P.note) ? 0 : 1;   // a problem about other things: the scene is there to use, with no answer of its own
      // the word: spot / at, else the first position word in the label ("Position word: in front of"); with no word at all the
      // thing starts next to the table with no answer asked (18 Dec audit: every set-up without a spot opened as "next to")
      let w = String(c.spot || c.at || '').toLowerCase().trim();
      if (!w && c.label) { const m = String(c.label).toLowerCase().replace(/^[^:]*:/, '').match(/\b(in front of|next to|behind|under|below|above|on|in)\b/); if (m) w = m[0]; }
      if (w === 'below') w = 'under';
      if (w === 'in') return { k: 'placescene', scene: 'table', items: [[String(c.obj || 'teddy'), 'in', 'box']], ask: said ? 'in' : '', hide: c.hide !== false };
      const k = SPOTS[w] ? w : ORDER.find(x => SPOTS[x].w === w) || null, word = k ? SPOTS[k].w : 'next to';
      return { k: 'placescene', scene: 'table', items: [[String(c.obj || 'teddy'), word, 'table']], ask: k && said ? word : '', hide: c.hide !== false };
    },
    init(cfg) {
      const I = (window.AwsajTools2 || {}).ICON || {}, obj = I[String(cfg.obj || 'teddy').toLowerCase()] ? String(cfg.obj || 'teddy').toLowerCase() : 'teddy';
      const w = String(cfg.spot || cfg.at || '').toLowerCase().trim(), spot = SPOTS[w] ? w : ORDER.find(k => SPOTS[k].w === w) || 'next';
      return { obj, spot, hide: !!cfg.hide, colr: W2.colHex(cfg.color) || null, rev: cfg.hide ? {} : { w: true } };
    },
    read(ctx) { const s = ctx.s; return [{ k: 'w', label: `The ${nm(s.obj)} is … the table`, val: SPOTS[s.spot].w, big: true }]; },
    controls(ctx) {
      const s = ctx.s, I = (window.AwsajTools2 || {}).ICON || {};
      return [
        { t: 'btn', k: 'say', label: 'Say it: hear where it is', html: 'Say it', ic: 'speak', noUndo: true, run: () => this.say(ctx) },
        { t: 'seg', k: 'obj', label: 'Picture', val: s.obj, opt: true, opts: OBJS.filter(o => I[o]).map(o => [o, o]), pick: v => { s.obj = v; } },
        { t: 'seg', k: 'hide', label: 'The word', val: s.hide ? 1 : 0, opt: true, opts: [[0, 'Shows'], [1, '? after each move']], pick: v => { s.hide = !!+v; s.rev.w = !s.hide; if (s.hide) s.all = false; } },
      ];
    },
    say(ctx) { const s = ctx.s; ctx.toast(s.hide && !ctx.shown('w') ? `Where is the ${nm(s.obj)}? Say it, then tap the ? to check.` : `The ${nm(s.obj)} is ${SPOTS[s.spot].w} the table.`); },
    // what the model shows (tools_touch_test): the position word when it shows (no numbers)
    shows(ctx) { return ctx.shown('w') ? [SPOTS[ctx.s.spot].w] : []; },
    // Show steps: find the table (lit), look at the thing (lit), then the word (both lit)
    steps(ctx) {
      const s = ctx.s, p = SPOTS[s.spot], T = '[data-table] > rect', O = '[data-obj] > rect';
      return [{ say: 'Find the table.', hi: T, run: S => { S.rev.w = false; } },
        { say: `Now look at the ${nm(s.obj)}.`, hi: O, run: S => { S.rev.w = false; } },
        { say: `The ${nm(s.obj)} is ${p.w} the table.`, hi: [O, T], run: S => { S.rev.w = true; } }];
    },
    summary: ctx => { const s = ctx.s; return { obj: s.obj, spot: s.spot, word: SPOTS[s.spot].w, hide: s.hide, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    objSVG(ctx, x, y, sc) {
      const s = ctx.s, I = (window.AwsajTools2 || {}).ICON || {}, f = I[s.obj] || I.teddy, size0 = 170 * sc;
      const fill = s.col.o || s.colr || W2.COLN[W2.KIND_COL[s.obj] || 'brown'] || '#9c6b3f';
      return `<g data-obj="1" class="w4-pos${(ctx.sel || {}).obj ? ' sel' : ''}"><rect class="w2-hit" x="${x - size0 / 2 - 8}" y="${y - size0 - 8}" width="${size0 + 16}" height="${size0 + 16}" rx="18"/>` +
        `<svg class="w2-pic" x="${x - size0 / 2}" y="${y - size0}" width="${size0}" height="${size0}" viewBox="0 0 100 100" overflow="visible">${f ? f(fill) : ''}</svg></g>`;
    },
    table(ctx) {
      const c = ctx.s.col.t, st = c ? ` style="fill:${c}"` : '', hi = (ctx.sel || {}).table ? ' hi' : '';
      return `<g data-table="1"><rect class="w4-top${hi}" x="${TB.x0}" y="${TB.top}" width="${TB.x1 - TB.x0}" height="26" rx="6"${st}/>` +
        `<rect class="w4-leg" x="${TB.x0 + 14}" y="${TB.top + 26}" width="24" height="${TB.floor - TB.top - 26}"${st}/><rect class="w4-leg" x="${TB.x1 - 38}" y="${TB.top + 26}" width="24" height="${TB.floor - TB.top - 26}"${st}/></g>`;
    },
    draw(ctx) {
      const { s, v } = ctx, sp = SPOTS[s.spot], sel = ctx.sel || {};
      let g = `<rect class="w4-sky" x="0" y="0" width="${W}" height="${TB.floor}"/><rect class="w4-floor" x="0" y="${TB.floor}" width="${W}" height="${H - TB.floor}"/>`;
      ORDER.forEach(k => { if (k === s.spot) return; const p = SPOTS[k], r = 34 * p.s + 6;
        g += `<g data-spot="${k}"><circle class="w4-spot${sel.spot === k ? ' hi' : ''}" cx="${p.x}" cy="${p.y - 70 * p.s}" r="${Math.max(r, 32)}"/></g>`; });
      const o = this.objSVG(ctx, sp.x, sp.y, sp.s), t = this.table(ctx);
      g += sp.back ? o + t : t + o;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="A ${esc(nm(s.obj))} and a table">${g}</svg>`;
      size(ctx, W, H);
    },
    put(ctx, k) { const s = ctx.s; if (s.spot === k) return false; s.spot = k; if (s.hide) s.rev.w = false; },
    nearest(p) { let best = null, bd = 1e9; ORDER.forEach(k => { const q = SPOTS[k], d = Math.hypot(p[0] - q.x, p[1] - (q.y - 70 * q.s)); if (d < bd) { bd = d; best = k; } }); return best; },
    parts: '[data-obj], [data-spot], [data-table]',
    partLabel: (ctx, el) => el.dataset.obj ? 'The ' + nm(ctx.s.obj) : el.dataset.spot ? 'A place' : 'The table',
    part(ctx, el) { const o = el.closest && el.closest('.wyt [data-obj], .wyt [data-table]'); return o ? (o.dataset.obj ? 'o' : 't') : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'o' && id !== 't') return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a dashed circle puts the picture there, the table puts it on the table, the
    // picture shows its word (tap again: the word is ? again)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const o = el.closest && el.closest('[data-obj]'), sp = el.closest && el.closest('[data-spot]'), t = el.closest && el.closest('[data-table]');
      if (sp) return ctx.act(() => this.put(ctx, sp.dataset.spot));
      if (t) { if (s.spot === 'on') return this.say(ctx); return ctx.act(() => this.put(ctx, 'on')); }
      if (o) { const on = ctx.shown('w'); ctx.act(() => { s.rev.w = !on; if (on) s.all = false; }); if (!on) this.say(ctx); }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => el.closest && el.closest('[data-obj]') ? { o: 1 } : null,
        over: (ref, p) => { const k = this.nearest(p); v.box.querySelectorAll('.w4-spot').forEach(c => c.classList.toggle('hi', c.parentNode.dataset.spot === k)); return { text: ctx.s.hide && !ctx.shown('w') ? 'Put it here' : SPOTS[k].w + ' the table', go: true }; },
        drop: (ref, p) => { const k = this.nearest(p); if (!ctx.act(() => this.put(ctx, k))) ctx.draw(); },
        noRing: () => true,
      });
    },
    spotC(ctx, k) { const p = SPOTS[k]; return P2S(ctx, p.x, p.y - 70 * p.s); },
    help: [
      { demo: 'drag', say: 'Drag the picture to a new place.', show: ctx => ({ pts: [def.spotC(ctx, ctx.s.spot), def.spotC(ctx, ctx.s.spot === 'on' ? 'next' : 'on')] }) },
      { demo: 'tap', say: 'Tap a dashed circle to put the picture there.', show: ctx => ({ tap: true, pts: [def.spotC(ctx, ctx.s.spot === 'above' ? 'far' : 'above')] }) },
      { demo: 'tap', say: 'Tap the table to put the picture on it.', show: ctx => ({ tap: true, pts: [P2S(ctx, (TB.x0 + TB.x1) / 2, TB.top + 12)] }) },
      { demo: 'field', say: 'Say where it is. Tap the ? to check the word.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="w"]')] }) },
    ],
    tips: ['Move the picture and ask "Where is the teddy?" Students answer in a full sentence.',
      'In the gear, set the word to ? after each move, so students say it first; tap the ? to check.',
      'In front of and behind: the picture grows or hides behind the table, like real life.',
      'Ask a student to give directions: "Put the ball under the table."'],
    coach: [
      { at: ctx => { const p = def.spotC(ctx, ctx.s.spot); return p && { left: p[0] - 50, top: p[1] - 60, right: p[0] + 50, bottom: p[1] + 60, width: 100, height: 120 }; }, say: 'Drag the picture to a new place.', side: 'left' },
      { at: ctx => { const p = def.spotC(ctx, 'above'); return p && { left: p[0] - 36, top: p[1] - 36, right: p[0] + 36, bottom: p[1] + 36, width: 72, height: 72 }; }, say: 'Tap a dashed circle to put it there.', side: 'right' },
      HELPBTN],
    SPOTS,
  };
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);
  TK.define(def);
})();
