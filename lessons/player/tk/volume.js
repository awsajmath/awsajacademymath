/* Kit tool: volume (a rectangular prism built from cubes, layer by layer). Key and set-up keys as before: { k: 'volume', l, w, h
   (1-10, "?" = find it), unit: 'cm³' | 'm³' | 'cubes', layers: true (build layer by layer: starts with 1 layer), built, volume,
   answer, answers, label: 'Prism A: 3 by 2 by 4' (the first prism of a composite solid), b: { l, w, h } (the second),
   stack: [[2, 1, 1], [1, 0, 0]] (a solid that is not a box: how tall each place is, front row first), vs: [{ l, w, h } or
   { stack }, ...] (the solids A, B, C to compare) }. On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag up on the cubes = build a layer, drag
   down = take one off; drag sideways = turn it; tap a layer = count it (its cubes, said under the picture); tap an edge's "?"
   = show it (tap again: ? again). Under the picture: Layers − / + (how many layers are built), Turn it, and the volume (a
   "?" to show). Behind the gear: Length, Width, Height − / +, Units (cm³ | m³ | cubes), Build it all.
   Show steps: one layer built and lit a step with the cubes so far, then the volume. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, num, NS, P2S, elC, HELPBTN, size, fmt } = TK.util;
  const KEYS = ['l', 'w', 'h'], WORD = { l: 'length', w: 'width', h: 'height' }, DEF = { l: 4, w: 3, h: 2 };
  const LAYER = ['#5b9be6', '#f2a541', '#58b368', '#e5677a', '#9b7fd4', '#4fb8c4', '#e8c547', '#c98b5a', '#7a8aa0', '#d07ad0'];
  const tint = (hex, k) => { const n = parseInt(hex.slice(1), 16), f = c => clamp(Math.round(c * k), 0, 255); return '#' + [f(n >> 16), f((n >> 8) & 255), f(n & 255)].map(x => x.toString(16).padStart(2, '0')).join(''); };
  const vu = s => /³$/.test(s.unit) ? { lin: s.unit.replace(/³$/, ''), vol: s.unit } : { lin: '', vol: s.unit };
  const volTxt = (s, n) => vu(s).vol === 'cubes' ? W2.plural(n, 'cube') : fmt(n) + ' ' + vu(s).vol;
  const linTxt = (s, n) => vu(s).lin ? n + ' ' + vu(s).lin : String(n);
  // the drawing's geometry for the current turn: P(x, y, z) -> drawing units; the view is tight round the prism and its
  // edge numbers (no empty margins: the cubes draw as big as the room allows), as wide as the room's shape (fluid: 'both')
  // with the prism in the middle
  const K = 60, PAD = 8;
  function geo(s, ra) {
    const tw = s.turn % 2, L = tw ? s.d.w : s.d.l, D = tw ? s.d.l : s.d.w, Hh = s.d.h, c30 = 0.866, k = K;
    const P0 = (x, y, z) => [(x - z) * c30 * k, (x + z) * 0.5 * k - y * k];
    const a = P0(0, 0, D), b = P0(L, 0, D), c = P0(L, 0, 0), t = P0(0, Hh, D);
    const labs = [[(a[0] + b[0]) / 2 - 24, (a[1] + b[1]) / 2 + 38], [(b[0] + c[0]) / 2 + 42, (b[1] + c[1]) / 2 + 34], [a[0] - 76, (a[1] + t[1]) / 2 - 10]];
    const xs = [a[0], c[0], ...labs.map(q => q[0] - 64), ...labs.map(q => q[0] + 64)], ys = [P0(0, Hh, 0)[1], b[1], ...labs.map(q => q[1] - 30), ...labs.map(q => q[1] + 48)];
    const x0 = Math.min(...xs) - PAD, y0 = Math.min(...ys) - PAD, wb = Math.max(...xs) + PAD - x0, H = Math.max(...ys) + PAD - y0;
    if (ra == null) ra = s._ra || 0;
    const W = Math.max(wb, ra > 0 ? Math.min(H * ra, wb * 2.5) : 0), ox = -x0 + (W - wb) / 2, oy = -y0;
    return { L, D, Hh, k, W, H, labs: labs.map(q => [q[0] + ox, q[1] + oy]), kx: tw ? 'w' : 'l', kz: tw ? 'l' : 'w', P: (x, y, z) => { const q = P0(x, y, z); return [q[0] + ox, q[1] + oy]; } };
  }
  const r1 = v => Math.round(v * 10) / 10;
  const P2 = pts => pts.map(p => r1(p[0]) + ',' + r1(p[1])).join(' ');
  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     The slide's own way of drawing cubes (a flat front, the depth going back to the right), so the picture is the problem's:
       box       1 layer row by row, then the layers one on top of the other, then cubes in a layer × layers (cube numbers,
                 estimates, a claim, water in a tank, "write 3 lengths" too)
       height    the volume and the base are known: layers go in until the volume is reached
       stack     a solid that is not a box (cfg.stack: how tall each place is, [front row, next row back, ...]): its layers
                 lift apart so the hidden cubes show, each layer is counted, they close and are added
       two       a composite solid: it splits into prism A (orange) and prism B (green), each is filled, then add
       vs        2 to 4 solids side by side (cfg.vs: [{ l, w, h } or { stack }]): the volume of each, then compare / choose
     No plan when the words ask something else, or the sum does not agree with the answer. */
  const SM = window.AwsajSM, esc = TK.util.esc, INK = '#1d2733', f1 = v => Math.round(v * 10) / 10;
  const FC = { n: ['#eef3fa', '#d5e0ee', '#b3c4d9'], o: ['#ffdfba', '#ffbf7a', '#e39a4d'], O: ['#ffe9d0', '#ffd2a1', '#ecb177'], g: ['#c8efd2', '#8fd6a5', '#5fb47c'], G: ['#dcf6e3', '#b0e4c0', '#82c89a'], p: ['#e6dbfb', '#cbb6f3', '#a68bdc'] };
  const LC = { o: '#b3540a', O: '#b3540a', g: '#1e7a43', G: '#1e7a43', p: '#6b3fc0', y: '#8a6400', b: '#1857b8', n: INK };
  const DX = 0.5, DY = 0.42, PX = (x, y, z) => [x + z * DX, -(y + z * DY)];
  const grid = (l, w, h) => Array.from({ length: w }, () => Array(l).fill(h)), total = G => G.reduce((s, r) => s + r.reduce((a, b) => a + b, 0), 0), tallOf = G => Math.max(...G.map(r => Math.max(...r))), layN = (G, y) => G.reduce((s, r) => s + r.filter(h => h > y).length, 0);
  /* a solid in a step: { G: heights | sq: n (a flat square of n × n), n: layers built (all), rows: rows of the first layer, c: color of
     each layer [..] or one, lift: gap between layers, out: [l, w, h] the empty prism (dashed at the back), L: { l, w, h: words }, La: where they go,
     num: 'c' cubes 1, 2, 3 | 'l' layers 1, 2, 3, cnt: [words at the right of each layer], name, cap: [words], capC, ring, at: [x, y, z], smooth } */
  function ext(o) {          // the room it takes, in cubes
    if (o.sq) return [0, -o.sq, o.sq, 0];
    const G = o.G, l = o.out ? Math.max(o.out[0], G[0].length) : G[0].length, w = o.out ? Math.max(o.out[1], G.length) : G.length, h = Math.max(o.out ? o.out[2] : 0, tallOf(G), 0) + (o.lift || 0) * (tallOf(G) - 1);
    return [0, -(h + w * DY), l + w * DX, 0];
  }
  const capH = o => (o.cap ? o.cap.length * 32 + 6 : 0), LWd = t => Math.max(30, t.length * 14 + 16);
  function layV(D, W, H) {
    const S = D.S, joint = S.some(o => o.at), n = S.length, foot = (D.note ? 62 : 8), Hc = H - foot, out = [];
    // room for the words round a solid (px): left, top, right, bottom
    const pads = o => { const p = [6, 6, 6, 8]; ['l', 'w', 'h'].forEach(k => { const t = o.L && o.L[k]; if (!t) return; const w = (o.La || {})[k] || { l: 'b', w: 'r', h: 'l' }[k], x = LWd(t); if (w === 'l') p[0] = Math.max(p[0], x); if (w === 'r' && k === 'h') p[2] = Math.max(p[2], x); if (w === 'r' && k === 'w') p[2] = Math.max(p[2], x * 0.8); if (w === 'tr') p[2] = Math.max(p[2], x * 0.8); if (w === 'tl') p[0] = Math.max(p[0], x * 0.8); if (w === 'b') p[3] = Math.max(p[3], 38); if (w === 't') p[1] = Math.max(p[1], 36); }); if (o.cnt || o.cntW) p[2] = Math.max(p[2], (o.cntW || 110)); return p; };
    if (joint) {
      const B = S.map(o => { const e = ext(o), q = PX(...o.at); return [e[0] + q[0], e[1] + q[1], e[2] + q[0], e[3] + q[1]]; }), x0 = Math.min(...B.map(b => b[0])), y0 = Math.min(...B.map(b => b[1])), x1 = Math.max(...B.map(b => b[2])), y1 = Math.max(...B.map(b => b[3])), P = S.map(pads).reduce((a, b) => a.map((v, i) => Math.max(v, b[i]))), ch = Math.max(...S.map(capH)), fw = D.fw || x1 - x0, fh = D.fh || y1 - y0;
      const u = Math.min((W - P[0] - P[2]) / fw, (Hc - P[1] - P[3] - ch) / fh, 110), ox = P[0] + (W - P[0] - P[2] - (x1 - x0) * u) / 2 - x0 * u, oy = P[1] + (Hc - P[1] - P[3] - ch - (y1 - y0) * u) / 2 - y0 * u;
      S.forEach(o => { const q = PX(...o.at); out.push({ x: ox + q[0] * u, y: oy + q[1] * u, u, cy: Hc - ch }); }); return out;
    }
    const E = S.map(ext), P = S.map(pads), ch = Math.max(...S.map(capH)), nm = S.some(o => o.name) ? 38 : 0, gap = n > 1 ? 22 : 0, sumE = E.reduce((s, e) => s + e[2] - e[0], 0), sumP = P.reduce((s, p) => s + p[0] + p[2], 0) + gap * (n - 1) + 16 * n;
    const mh = Math.max(...E.map(e => e[3] - e[1])), pt = Math.max(...P.map(p => p[1])) + nm, pb = Math.max(...P.map(p => p[3])), u0 = Math.max(4, Math.min((W - sumP) / sumE, (Hc - pt - pb - ch - (n > 1 ? 12 : 0)) / mh, n > 1 ? 90 : 110));
    let u = u0; const wide = u => E.map((e, i) => (e[2] - e[0]) * u + P[i][0] + P[i][2] + 20), cmOf = cw => S.map((o, i) => Math.max(cw[i], n > 1 ? Math.min((W - gap * (n - 1)) / n, Math.max(...(o.cap || ['']).map(t => t.length * 13 + 20))) : 0));
    for (let j = 0; j < 40 && n > 1 && cmOf(wide(u)).reduce((a, b) => a + b, 0) + gap * (n - 1) > W; j++) u *= 0.96;          // the widest one next to three narrow captions
    const cw = wide(u), cm = cmOf(cw), tw = cm.reduce((a, b) => a + b, 0) + gap * (n - 1), k = tw > W ? (W - gap * (n - 1)) / (tw - gap * (n - 1)) : 1, ex = Math.max(0, W - tw) / (n + 1);
    let x = ex; const base = pt + (Hc - pt - pb - ch - mh * u) / 2 + mh * u;
    S.forEach((o, i) => { const c = cm[i] * k; out.push({ x: x + (c - cw[i]) / 2 + 8 + P[i][0] - E[i][0] * u, y: base, u, x0: x, w: c, y0: Math.max(2, base - mh * u - pt), cy: base + pb }); x += c + gap + ex; });
    return out;
  }
  function solidV(o, u, i) {
    const pt = (x, y, z) => { const q = PX(x, y, z); return f1(q[0] * u) + ',' + f1(q[1] * u); }, sw = f1(Math.max(1.4, Math.min(3, u / 18))), T = (x, y, t, fs, c, an, at) => `<text ${at || ''} x="${f1(x)}" y="${f1(y)}" font-size="${f1(fs)}" font-weight="800" fill="${c}" text-anchor="${an || 'middle'}" dominant-baseline="central">${esc(t)}</text>`;
    let g = '', over = '';
    if (o.sq) { for (let y = 0; y < o.sq; y++) { g += `<g data-lay="${i}_${y}"><g data-row="${i}_${y}_0">`; for (let x = 0; x < o.sq; x++) g += `<polygon points="${pt(x, y, 0)} ${pt(x + 1, y, 0)} ${pt(x + 1, y + 1, 0)} ${pt(x, y + 1, 0)}" fill="${FC[o.c || 'o'][1]}" stroke="${INK}" stroke-width="${sw}"/>`; g += '</g></g>'; } }
    const G = o.G, l = G ? G[0].length : 0, w = G ? G.length : 0, h = G ? tallOf(G) : 0, n = o.sq ? 0 : o.n == null ? h : o.n, up = y => y * (1 + (o.lift || 0));
    const poly = (p, f) => `<polygon points="${p}" fill="${f}" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/>`;
    if (o.out) { const [L, B, C] = o.out, ln = (a, b, d) => `<line x1="${pt(...a).split(',')[0]}" y1="${pt(...a).split(',')[1]}" x2="${pt(...b).split(',')[0]}" y2="${pt(...b).split(',')[1]}" stroke="${INK}" stroke-width="${d ? 2.5 : 3.5}" stroke-linecap="round" ${d ? 'stroke-dasharray="3 9"' : ''}/>`;
      if (!o.sm) g += `<g data-out="${i}">` + [[[0, 0, B], [L, 0, B]], [[0, 0, B], [0, C, B]], [[0, 0, 0], [0, 0, B]]].map(q => ln(q[0], q[1], 1)).join('') + '</g>';
      const E = [[[0, 0, 0], [L, 0, 0]], [[L, 0, 0], [L, 0, B]], [[0, 0, 0], [0, C, 0]], [[L, 0, 0], [L, C, 0]], [[L, 0, B], [L, C, B]], [[0, C, 0], [L, C, 0]], [[L, C, 0], [L, C, B]], [[0, C, 0], [0, C, B]], [[0, C, B], [L, C, B]]];
      if (n < C || o.tank) over += `<g data-out="${i}">` + E.map(q => ln(q[0], q[1], 0)).join('') + '</g>'; }
    if (o.sm) { const k = FC[o.c || 'n']; g += `<g data-lay="${i}_0"><g data-row="${i}_0_0">` + poly(`${pt(0, h, 0)} ${pt(l, h, 0)} ${pt(l, h, w)} ${pt(0, h, w)}`, k[0]) + poly(`${pt(l, 0, 0)} ${pt(l, 0, w)} ${pt(l, h, w)} ${pt(l, h, 0)}`, k[2]) + poly(`${pt(0, 0, 0)} ${pt(l, 0, 0)} ${pt(l, h, 0)} ${pt(0, h, 0)}`, k[1]) + '</g></g>'; }
    else if (G) for (let y = 0; y < n; y++) {
      const c = FC[Array.isArray(o.c) ? o.c[y % o.c.length] : o.c || 'n'], R = y === 0 && o.rows != null ? o.rows : w; g += `<g data-lay="${i}_${y}">`; const Y = up(y), at = (x, z) => z >= 0 && z < R && x >= 0 && x < l && G[z][x] > y;
      for (let z = R - 1; z >= 0; z--) { g += `<g data-row="${i}_${y}_${z}">`; for (let x = 0; x < l; x++) { if (!at(x, z)) continue; 
        // every layer has its top: the next one drops in over it
        g += poly(`${pt(x, Y + 1, z)} ${pt(x + 1, Y + 1, z)} ${pt(x + 1, Y + 1, z + 1)} ${pt(x, Y + 1, z + 1)}`, c[0]); if (!at(x + 1, z)) g += poly(`${pt(x + 1, Y, z)} ${pt(x + 1, Y, z + 1)} ${pt(x + 1, Y + 1, z + 1)} ${pt(x + 1, Y + 1, z)}`, c[2]); if (!at(x, z - 1)) g += poly(`${pt(x, Y, z)} ${pt(x + 1, Y, z)} ${pt(x + 1, Y + 1, z)} ${pt(x, Y + 1, z)}`, c[1]); }
        g += '</g>'; }
      g += '</g>';
    }
    const tag = (x, y, t, c, at) => { const r = Math.min(20, Math.max(Math.min(13, u * 0.44), u * 0.33)); return `<g ${at}><circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="#fff" stroke="${c}" stroke-width="2.5"/>${T(x, y + 1, t, Math.max(Math.min(16, u * 0.7), r * 1.15), c)}</g>`; };
    if (o.num === 'l' && u >= 18) for (let y = 0; y < n; y++) over += tag(0.5 * u, -(up(y) + 0.5) * u, String(y + 1), LC.g, `data-num="${i}_${y}"`);
    if (o.num === 'c') { let k = 0; for (let y = 0; y < n; y++) for (let x = 0; x < l; x++) if (G[0][x] > y) { k++; over += tag((x + 0.5) * u, -(up(y) + 0.5) * u, String(k), INK, `data-num="${i}_${k - 1}"`); } }
    if (o.cnt) o.cnt.forEach((t, y) => { if (t) over += T((l + w * DX) * u + 12, -(up(y) + 0.5 + w * DY * 0.5) * u, t, 24, LC[Array.isArray(o.c) ? o.c[y % o.c.length] : o.c || 'n'], 'start', `data-cnt="${i}_${y}"`); });
    const L = o.L || {}, La = Object.assign({ l: 'b', w: 'r', h: 'l' }, o.La), [ol, ow, oh] = o.out || [l, w, h], lc = LC[o.Lc || 'y'], put = (k, x, y, an) => { over += T(x, y, L[k], 25, lc, an, `data-dim="${i}_${k}"`); };
    if (L.l) La.l === 't' ? put('l', (ol / 2 + ow * DX) * u, -(oh + ow * DY) * u - 18) : put('l', ol / 2 * u, 22);
    if (L.w) La.w === 'tr' ? put('w', (ol + ow * DX) * u + 10, -(oh + ow * DY) * u + 10, 'start') : La.w === 'tl' ? put('w', ow * DX / 2 * u - 12, -(oh + ow * DY / 2) * u - 8, 'end') : put('w', (ol + ow * DX / 2) * u + 14, -ow * DY / 2 * u + 12, 'start');
    if (L.h) La.h === 'r' ? put('h', (ol + ow * DX) * u + 12, -(ow * DY + oh / 2) * u, 'start') : put('h', -12, -(o.tank && n ? n : oh) / 2 * u, 'end');
    if (o.tag) { const r = Math.max(15, Math.min(24, u * 0.42)); over += `<g data-tag="${i}"><circle cx="${f1(ol / 2 * u)}" cy="${f1(-(o.tagY || oh / 2) * u)}" r="${f1(r)}" fill="#fff" stroke="${INK}" stroke-width="2.5"/>${T(ol / 2 * u, -(o.tagY || oh / 2) * u + 1, o.tag, r * 1.15, INK)}</g>`; }
    return g + over;
  }
  const roomV = ctx => { const r = ctx.room ? ctx.room() : { w: 0, h: 0 }, w = r.w > 60 ? r.w : 620, h = r.h > 30 ? r.h : 330, k = Math.max(1, 250 / h, 400 / w); return [Math.round(w * k), Math.round(h * k)]; };
  // the last step's words take room: its answer is in them and in the strip, so a low picture drops its own note
  const lean = (D, H) => D && D.ans && D.note && H < 300 ? Object.assign({}, D, { note: null }) : D;
  function drawDm(ctx, D) {
    const [W, H] = roomV(ctx); D = lean(D, H); const C = layV(D, W, H), T = (x, y, t, fs, c, at) => `<text ${at || ''} x="${f1(x)}" y="${f1(y)}" font-size="${f1(fs)}" font-weight="800" fill="${c}" text-anchor="middle" dominant-baseline="central">${esc(t)}</text>`, fit = (t, fs, w) => Math.min(fs, Math.max(15, w / (t.length * 0.56)));
    let g = '';
    D.S.forEach((o, i) => { const c = C[i]; if (o.ring && c.w) g += `<rect data-ring="${i}" x="${f1(c.x0 + 2)}" y="${f1(c.y0)}" width="${f1(c.w - 4)}" height="${f1(c.cy + capH(o) - c.y0 + 2)}" rx="18" fill="#eaf2fe" stroke="${LC.b}" stroke-width="5"/>`; });
    // the prism at the back / below is drawn first
    D.S.forEach((o, i) => { const c = C[i]; g += `<g transform="translate(${f1(c.x)} ${f1(c.y)})"><g data-sol="${i}">${solidV(o, c.u, i)}</g></g>`;
      if (o.name && c.w) g += T(c.x0 + c.w / 2, c.y0 + 20, o.name, 26, INK);
      if (o.cap && c.w) g += `<g data-cap="${i}">${o.cap.map((t, j) => T(c.x0 + c.w / 2, c.cy + 18 + j * 32, t, fit(t, 25, c.w - 6), LC[o.capC || 'n'])).join('')}</g>`; });
    if (D.note) { const fs = fit(D.note, 32, W - 60), w = Math.min(W - 8, D.note.length * fs * 0.56 + 44); g += `<g data-note="1"><rect x="${f1(W / 2 - w / 2)}" y="${H - 54}" width="${f1(w)}" height="50" rx="12" fill="#fff" stroke="${D.ans ? LC.b : INK}" stroke-width="3.5"/>${T(W / 2, H - 28, D.note, fs, D.ans ? LC.b : INK)}</g>`; }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Solids made of cubes">${g}</svg>`; size(ctx, W, H);
  }
  // rows drop in one by one, then whole layers; solids and lifted layers slide to their new place; then the words
  function moveDm(A, B) {
    return (q, svg, ctx) => {
      B = lean(B, roomV(ctx)[1]); const $ = s => [...svg.querySelectorAll(s)], one = s => svg.querySelector(s), [W, H] = roomV(ctx), a = A ? layV(A, W, H) : [], b = layV(B, W, H), has = (o, y, z) => o && (o.sq ? y < o.sq : o.sm ? y === 0 : y < (o.n == null ? tallOf(o.G) : o.n) && z < (y === 0 && o.rows != null ? o.rows : o.G.length)), same = (p, o) => p && !!p.sq === !!o.sq && (o.sq ? p.sq === o.sq : JSON.stringify(p.G) === JSON.stringify(o.G) && !!p.sm === !!o.sm);
      let first = true; const later = [];
      B.S.forEach((o, i) => { const p = A && A.S[i], el = one(`[data-sol="${i}"]`); if (!el) return;
        if (same(p, o)) { const k = a[i].u / b[i].u, dx = a[i].x - b[i].x, dy = a[i].y - b[i].y; if (Math.abs(dx) + Math.abs(dy) > 2 || Math.abs(k - 1) > 0.02) { q.to(el, [{ transform: `translate(${f1(dx)}px,${f1(dy)}px) scale(${k.toFixed(3)})` }, { transform: 'translate(0,0) scale(1)' }], { ms: 800, with: !first }); first = false; }
          if (o.G && (o.lift || 0) !== (p.lift || 0)) for (let y = 1; y < tallOf(o.G); y++) { const e = one(`[data-lay="${i}_${y}"]`); if (e) q.to(e, [{ transform: `translate(0,${f1(-((p.lift || 0) - (o.lift || 0)) * y * b[i].u)}px)` }, { transform: 'translate(0,0)' }], { ms: 1000, with: !first }); first = false; }
          if (o.G && !o.sm && JSON.stringify(o.c) !== JSON.stringify(p.c)) q.fade($(`[data-lay^="${i}_"]`).filter(e => { const y = +e.dataset.lay.split('_')[1]; return has(p, y, 0) && (Array.isArray(o.c) ? o.c[y % o.c.length] : o.c) !== (Array.isArray(p.c) ? p.c[y % p.c.length] : p.c); }), { ms: 500, with: !first }), first = false; } });
      B.S.forEach((o, i) => { const p = A && A.S[i], old = same(p, o) ? p : null, G = o.G, drop = 46;
        if (!old && (!A || !A.S.length)) return; if (!old && !(o.anim || o.sq)) { q.fade(one(`[data-sol="${i}"]`), { ms: 450 }); return; }
        const n = o.sq || (o.sm ? 1 : o.n == null ? tallOf(G) : o.n), rows = $(`[data-row^="${i}_0_"]`).filter(e => !has(old, 0, +e.dataset.row.split('_')[2])).sort((x, y) => y.dataset.row.split('_')[2] - x.dataset.row.split('_')[2]), kf = [{ transform: `translateY(${-drop}px)`, opacity: 0 }, { transform: 'none', opacity: 1 }];
        rows.forEach(e => q.to(e, kf, { ms: rows.length > 5 ? 240 : 380 }));
        for (let y = 1; y < n; y++) if (!has(old, y, 0)) q.to(one(`[data-lay="${i}_${y}"]`), kf, { ms: n > 6 ? 300 : 480 }); });
      const olds = new Set(); if (A) A.S.forEach((o, i) => { if (same(o, B.S[i] || {})) { Object.keys(o.L || {}).forEach(k => o.L[k] && B.S[i].L && B.S[i].L[k] === o.L[k] && olds.add(`dim${i}_${k}`)); if (o.num === B.S[i].num) { const c = o.n == null ? tallOf(o.G) : o.n; for (let j = 0; j < (o.num === 'c' ? 99 : c); j++) olds.add(`num${i}_${j}`); } (o.cnt || []).forEach((t, y) => t && (B.S[i].cnt || [])[y] === t && olds.add(`cnt${i}_${y}`)); if ((o.cap || []).join() === (B.S[i].cap || []).join()) olds.add('cap' + i); if (o.ring) olds.add('ring' + i); if (o.tag) olds.add('tag' + i); } });
      const nw = k => $(`[data-${k}]`).filter(e => !olds.has(k + e.dataset[k])); void later;
      nw('num').forEach((e, _, L) => q.fade(e, { ms: L.length > 6 ? 150 : 260 })); nw('cnt').forEach(e => q.fade(e, { ms: 380 })); if (nw('dim').length) q.fade(nw('dim'), { ms: 350 }); if (nw('tag').length && A) q.fade(nw('tag'), { ms: 250 }); nw('cap').forEach(e => q.fade(e, { ms: 350 }));
      q.draw(nw('ring'), { gap: 300, ms: 700 }); if (B.note && !(A && A.note === B.note)) q.fade($('[data-note]'), { ms: 350 });
      return q;
    };
  }
  function planV(s, st, I) {
    const { y, o, g, a } = SM, Q = I.low.replace(/^compare volume /, ''), A = I.exact ? SM.lower(I.answer) : '', all = Q + ' ; ' + A, E1 = SM.end, saw = v => [].concat(v).every(x => new RegExp('(^|\\D)' + x + '(?!\\d)').test(SM.lower([I.answer].concat(I.how).join(' ; ')).replace(/(\d),(\d{3})/g, '$1$2'))), ends = (I.how.join(' ; ').replace(/(\d),(\d{3})/g, '$1$2').match(/= (\d+)(?!.*= \d)/) || [])[1], hit = v => SM.agrees(I, v) || (!I.exact && saw(v));
    const wh = (n, w) => `${fmt(n)} ${n === 1 ? w : w + 's'}`, { l, w, h } = s.d, V = l * w * h, G0 = grid(l, w, h), txt = I.text + ' ; ' + (I.exact ? I.answer : '');
    // the unit is the problem's own: cubic inches, cubic units, cm³, m³, cubes, or a bare number for "2 × 3 × 4 ="
    const bare = /^[\d\s×x=_.?²³]+$/.test(I.text) || (/=\s*$/.test(I.text) && !/cm|\bm\b|³|cube/.test(Q)), vol = /cubic in/.test(all) ? 'cubic inches' : /cubic units/.test(all) ? 'cubic units' : /cm³|cm3/.test(txt) ? 'cm³' : /\bm³/.test(txt) ? 'm³' : /\d m\b/.test(txt) ? 'm³' : /\d cm\b/.test(txt) ? 'cm³' : /how many (small )?cubes|count the cubes|cubes$|cubed|³/.test(Q) ? 'cubes' : bare ? '' : s.unit === 'cubes' ? 'cubes' : s.unit || 'cm³', lin = vol === 'cm³' ? 'cm' : vol === 'm³' ? 'm' : vol === 'cubic inches' && /in/.test(Q) ? 'in.' : '';
    const vt = n => vol === 'cubes' ? wh(n, 'cube') : vol ? `${fmt(n)} ${vol}` : fmt(n), lt = n => lin ? `${n} ${lin}` : String(n), G1 = TK.EQ.g, A1 = TK.EQ.a, op = t => `<span class="eq-op">${esc(t)}</span>`, eqP = (L, r) => d => L.map((n, i) => (i ? op('×') : '') + G1(n)).join('') + op('=') + A1(r, d), plan = (kind, eq, S) => ({ kind, eq, steps: S }), n1 = t => +String(t).replace(/,/g, '');
    const LAY = h => ['o'].concat(Array.from({ length: Math.max(0, h - 1) }, (_, i) => i % 2 ? 'O' : 'o')).map((c, i) => (i % 2 ? 'O' : 'o'));
    const claim = I.claim || ((Q.match(/([a-z]+) says (?:the volume is )?"?.*?(\d+) cm/) || [])[2] ? { who: (I.text.match(/([A-Z][a-z]+) says/) || [])[1] || 'The claim', say: 'the volume is ' + Q.match(/says .*?(\d+) cm/)[1] } : null);
    // a box built up: opts.lead (first line), .show: the whole solid is on the slide (count it), .last(sum line) for a claim or a choice
    function box(d, op2 = {}) {
      const { l, w, h } = d, lw = l * w, V = lw * h, G = grid(l, w, h), ds = op2.show, L = ds ? null : { l: lt(l), w: lt(w), h: op2.hq ? '?' : lt(h) }, out = [l, w, op2.tall || h], c = LAY(h), tank = !!op2.tall, S = [], ab = op2.about ? 'about ' : '', big = Math.max(l, w, h);
      const D = x => Object.assign({ S: [Object.assign({ G, out, L, tank }, x)] }, {}), note = (x, t, z) => Object.assign(D(x), { note: t, ans: z });
      const last = (line, ans) => ({ say: (op2.last ? op2.last(line, V) : `${line} ${!vol || op2.nv ? '' : vol === 'cubes' ? `There are ${a(vt(V))}.` : `The volume is ${a(ab + vt(V))}.`}`.trim()) + E1(op2.why || (h === 1 ? 'Each row has the same number of cubes.' : 'Every layer has the same number of cubes.'), op2.echo || `Volume is <b>length × width × height</b>.`), D: note({ n: h, c, num: h > 1 ? 'l' : null }, ans || (ab + vt(V)), 1) });
      if (ds) S.push({ say: op2.lead || (h === 1 ? 'Look at the cubes. Count 1 row first.' : 'Look at the solid. Some cubes are hidden. Count 1 layer first.'), D: { S: [{ G, c: 'n' }] } });
      else S.push({ say: op2.lead || (bare ? `Make a box: ${y(l)} long, ${y(w)} wide and ${y(h)} tall.` : `Read the lengths: ${y(lt(l))}, ${y(lt(w))} and ${y(lt(h))}.`), D: D(tank ? { n: 0, L: Object.assign({}, L, { h: lt(op2.tall) }) } : { n: 0 }) });
      if (V === 1) return S.concat([last(`1 × 1 × 1 = ${a(1)}.`)]);
      if (w === 1 || (h === 1 && l === 1)) {                             // a row, a tower or a wall
        if (l === 1 || h === 1) { const n = V, D1 = z => note({ G, c: 'o', num: n < 13 ? 'c' : null, L: null, out: null }, vt(n), z); return [{ say: op2.lead || 'Touch each cube once. Say the numbers.', D: { S: [{ G, c: 'n' }] } }, { say: l === 1 ? `Start at the bottom. Count up: ${n < 11 ? Array.from({ length: n }, (_, i) => i + 1).slice(0, -1).join(', ') + ', ' : ''}${a(n)}.` + ` There are ${a(vt(n))}.` + E1('Each cube is counted once.', `The <b>last number</b> tells how many.`) : `Count: ${n < 11 ? Array.from({ length: n }, (_, i) => i + 1).slice(0, -1).join(', ') + ', ' : ''}${a(n)}. There are ${a(vt(n))}.` + E1('Each cube is counted once.', `The <b>last number</b> tells how many.`), D: D1(1) }]; }
      }
      if (h === 1) { S.push({ say: `1 row has ${o(wh(l, 'cube'))}.`, D: D({ n: 1, rows: 1, c }) }, { say: `There are ${g(wh(w, 'row'))}.`, D: D({ n: 1, c }) }, last(`${o(l)} × ${g(w)} = ${a(V)}.`)); return S; }
      S.push({ say: op2.layer || (w === 1 ? `1 layer has ${o(wh(l, 'cube'))}.` : `1 layer: ${l} × ${w} = ${o(wh(lw, 'cube'))}.`), D: D({ n: 1, c, cnt: null }) });
      S.push({ say: op2.layers || (ds ? `Count the layers: ${g(h)}. Each layer has ${wh(lw, 'cube')}.` : `The height is ${y(lt(h))}, so there are ${g(wh(h, 'layer'))}.`), D: D({ n: h, c, num: 'l' }) });
      S.push(last(op2.sum || `${o(lw)} × ${g(h)} = ${a(ab + fmt(V))}.`)); void big; return S;
    }
    const trip = t => { const m = [...String(t).matchAll(/(\d+) × (\d+) × (\d+)/g)].map(m => [+m[1], +m[2], +m[3]]); return m; };
    // the factors in the problem's own order, when it gives them
    let d = s.d; { const t = trip(Q)[0] || trip(A)[0], q = t && t.slice().sort((x, y) => x - y).join(); if (t && Math.max(...t) <= 10 && q === [l, w, h].sort((x, y) => x - y).join()) d = { l: t[0], w: t[1], h: t[2] }; }

    /* a composite solid */
    const lab = String(st.label || '');
    if (/prism a|bottom prism/i.test(lab)) {
      const u = lin || (vol === 'm³' ? 'm' : ''), T = trip(A), cubes = /count the cubes/.test(Q), N = [...Q.matchAll(/(\d+) c?m/g)].map(m => +m[1]); let b = st.b || null, words = /prism b is (\d+) c?m by (\d+) c?m by (\d+)/.exec(Q);
      const topH = Q.match(/whole solid is (\d+) c?m tall/);
      if (!b && words) b = { l: +words[1], w: +words[2], h: +words[3] };
      if (!b && cubes) { const m = A.match(/b: (\d+) cubes/); if (m && +m[1] % w === 0) b = { l: +m[1] / w, w, h: 1 }; }                    // the slides' second prism is 1 cube tall and as deep as A
      if (!b && N.length === 6 && N[0] === l && N[1] === h && N[2] === w) b = { l: N[3], w: N[5], h: N[4] };
      if (!b && T.length > 1) { const t = T.find((x, i) => i && !(x[0] === l && x[1] === w && x[2] === h) && x[0] * x[1] * x[2] !== 105); if (t) b = { l: t[0], w: t[1], h: t[2] }; }
      if (!b || ![b.l, b.w, b.h].every(v => v >= 1 && v <= 10)) return null; if (topH && h + b.h !== +topH[1]) return null;
      const Vb = b.l * b.w * b.h, sum = V + Vb; if (!hit(sum) || (I.exact && !hit([V, Vb]))) return null;
      const top = !(h > b.h) && !words, n1 = 'A', n2 = 'B', dz = Math.max(0, w - b.w), pos = k => top ? [0, h + k, dz] : [l + k + (words ? 0.9 : 0), 0, 0], GA = grid(l, w, h), GB = grid(b.l, b.w, b.h), ap = top ? 0.8 : 1;
      const LA = cubes ? null : { l: `${l} ${u}`, w: `${w} ${u}`, h: `${h} ${u}` }, hb = topH ? '?' : `${b.h} ${u}`, LB = z => cubes ? null : { l: `${b.l} ${u}`, w: `${b.w} ${u}`, h: z ? `${b.h} ${u}` : hb }, laA = top ? {} : { w: 'tl' }, laB = top ? { l: 't', w: 'tr' } : { h: 'r' };
      const fw = (top ? Math.max(l, b.l) : l + b.l + ap + (words ? 0.9 : 0)) + Math.max(w, b.w) * DX, fh = (top ? h + b.h + ap : Math.max(h, b.h)) + Math.max(w, b.w) * DY;
      const D = (k, x, z, bh) => ({ fw, fh, S: [Object.assign({ G: GA, at: [0, 0, 0], L: LA, La: laA, Lc: 'o', out: [l, w, h], tag: n1[0] }, cubes ? { c: 'o' } : { n: 0 }, x), Object.assign({ G: GB, at: pos(k), L: LB(bh), La: laB, Lc: 'g', out: [b.l, b.w, b.h], tag: n2[0] }, cubes ? { c: 'g' } : { n: 0 }, z)] }), fill = c => ({ n: undefined, c, anim: 1 }), sm = c => cubes ? { c } : { sm: 1, c };
      const vn = (v, z) => z(vt(v)), pr = (x, v, z) => cubes ? `${z(vt(v))}` : `${x.l} × ${x.w} × ${x.h} = ${z(vt(v))}`, om = /omar|says/.test(Q) && claim !== null || /is wrong/.test(Q), who = (I.text.match(/([A-Z][a-z]+) says/) || [])[1]; void vn;
      const S = [{ say: words ? `There are 2 prisms: ${o('A')} and ${g('B')}. Read the lengths.` : `This solid is not 1 prism. It has 2 prisms: ${o(n1)}${topH ? ' at the bottom' : ''} and ${g(n2)}${topH ? ' at the top' : ''}.`, D: D(0, sm('o'), sm('g')) }];
      if (!words) S.push({ say: topH ? `Split it. The whole solid is ${y(`${topH[1]} ${u}`)} tall. Prism B is ${topH[1]} − ${h} = ${g(`${b.h} ${u}`)} tall.` : 'Split the solid. No cube is in both parts.', D: D(ap, sm('o'), sm('g'), 1) });
      S.push({ say: `Prism A: ${pr({ l, w, h }, V, o)}.`, D: Object.assign(D(ap, fill('o'), sm('g'), 1), { note: `${n1} = ${vt(V)}` }) }, { say: `Prism B: ${pr(b, Vb, g)}.`, D: Object.assign(D(ap, fill('o'), fill('g'), 1), { note: `${n1} = ${vt(V)}, ${n2} = ${vt(Vb)}` }) });
      S.push({ say: `${words ? 'Add' : 'Put them together. Add'}: ${o(V)} + ${g(Vb)} = ${a(sum)}. The total is ${a(vt(sum))}.${om && who ? ` ${who} counted 1 big prism. Part of it is empty.` : ''}` + E1('The 2 prisms do not overlap.', `Split it. <b>Find each part.</b> Add.`), D: Object.assign(D(words ? ap : 0, fill('o'), fill('g'), 1), { note: `${fmt(V)} + ${fmt(Vb)} = ${vt(sum)}`, ans: 1 }) });
      return plan('two', dn => (dn ? G1(fmt(V)) + op('+') + G1(fmt(Vb)) : G1('A') + op('+') + G1('B')) + op('=') + A1(fmt(sum), dn), S);
    }

    /* two towers joined: laid down end to end */
    { const m = Q.match(/tower of (\d+) cubes.*tower of (\d+) cubes.*join/); if (m) { const p = +m[1], q = +m[2], sum = p + q, D = (k, x) => ({ fw: sum + 1.5, fh: 2.4, S: [{ G: grid(p, 1, 1), at: [0, 0, 0], c: 'o', cap: [] }, { G: grid(q, 1, 1), at: [p + k, 0, 0], c: 'g' }], ...x }); if (!hit(sum) || sum > 20) return null; const N = [...I.text.matchAll(/([A-Z][a-z]+) builds/g)].map(z => z[1]);
      return plan('two', dn => G1(p) + op('+') + G1(q) + op('=') + A1(sum, dn), [{ say: `Lay the towers down. ${N[0] || 'One'} has ${o(p + ' cubes')}. ${N[1] || 'One'} has ${g(q + ' cubes')}.`, D: D(1, { note: `${p} cubes and ${q} cubes` }) }, { say: 'Join the towers. No cube is lost and no cube is added.', D: D(0, { note: `${p} + ${q}` }) }, { say: `${o(p)} + ${g(q)} = ${a(sum)}. The volume is ${a(vt(sum))}.` + E1('Volume counts all the cubes.', `Join the solids. <b>Add the volumes.</b>`), D: D(0, { note: vt(sum), ans: 1 }) }]); } }

    /* 2 to 4 solids: the volume of each, then choose */
    const mk = x => x.stack ? { G: x.stack, V: total(x.stack), stack: 1 } : { G: grid(x.l, x.w, x.h), V: x.l * x.w * x.h, l: x.l, w: x.w, h: x.h };
    const dims = x => x.stack || x.w === 1 || x.h === 1 && x.w === 1 ? null : `${x.l} × ${x.w} × ${x.h}`;
    if (Array.isArray(st.vs)) {
      const X = st.vs.map(mk), nm = 'ABCD', want = (Q.match(/volume of (\d+) c/) || [])[1], n = X.length, V2 = X.map(x => x.V), mx = Math.max(...V2), eqA = V2.every(v => v === V2[0]); if (n < 2 || n > 4) return null;
      const lay = x => tallOf(x.G) > 1 ? x.G.length * x.G[0].length : 0; void lay;
      const D = (k, z, ring) => ({ S: X.map((x, i) => ({ G: x.G, name: nm[i], c: i < k ? 'ogpo'[i] : 'n', cap: [i < k ? vt(x.V) : ' '], capC: 'ogpo'[i], ring: ring && ring(i) })), ...z }), each = i => `${nm[i]}: ${dims(X[i]) ? dims(X[i]) + ' = ' : ''}${[o, g, x => `<b>${x}</b>`, o][i](vt(V2[i]))}`;
      let fin, note, rg; const cmp = /<, > or =|compare the volumes/.test(Q);
      if (cmp && n === 2) { const sg = V2[0] < V2[1] ? '<' : V2[0] > V2[1] ? '>' : '='; if (A && !A.includes(sg) && I.exact) return null; fin = `${V2[0]} is ${sg === '<' ? 'less than' : sg === '>' ? 'greater than' : 'equal to'} ${V2[1]}, so A ${a(sg)} B.`; note = `${V2[0]} ${sg} ${V2[1]}`; rg = () => false; }
      else if (want) { const W = V2.map((v, i) => v === +want ? i : -1).filter(i => i >= 0); if (!W.length || !W.every(i => new RegExp(`\\b${nm[i].toLowerCase()}\\b`).test(A))) return null; const L = W.map(i => nm[i]); fin = `${L.map(x => a(x)).join(', ').replace(/, ([^,]*)$/, ' and $1')} ${L.length > 1 ? 'have' : 'has'} a volume of ${vt(+want)}.`; note = L.join(', ').replace(/, ([^,]*)$/, ' and $1'); rg = i => W.includes(i); }
      else if (/greater volume/.test(Q)) { const k = V2.indexOf(mx); if (!new RegExp(`\\b${nm[k].toLowerCase()}\\b`).test(A)) return null; fin = `${mx} is greater than ${Math.min(...V2)}. ${a(nm[k])} has the greater volume.`; note = `${nm[k]} is greater`; rg = i => i === k; }
      else if (/what do you notice/.test(Q) && eqA) { if (!hit(V2[0])) return null; fin = `Each shape has ${a(vt(V2[0]))}. The shapes are different, but the ${a('volumes are the same')}.`; note = 'The same volume'; rg = () => true; } else return null;
      const S = [{ say: want ? `We look for ${y(vt(+want))}. Count the cubes in each shape.` : `${/cm/.test(vol) ? 'Each cube is 1 cm³. ' : ''}Count the cubes in each shape.`, D: D(0) }], two = n === 4 ? [[0, 1], [2, 3]] : X.map((_, i) => [i]); two.forEach(p => S.push({ say: p.map(each).join('. ') + '.', D: D(p[p.length - 1] + 1) }));
      S.push({ say: fin + E1('Volume is how many cubes fill it.', eqA ? `<b>Same cubes</b>, same volume.` : `<b>More cubes</b> means more volume.`), D: D(n, { note, ans: 1 }, rg) }); return plan('vs', dn => op('Volumes') + op('=') + A1(cmp ? note : note, dn), S);
    }

    /* a solid that is not a box: lift the layers apart */
    if (st.stack) {
      const G = st.stack, t = total(G), H = tallOf(G), N = Array.from({ length: H }, (_, k) => layN(G, k)), C3 = ['o', 'g', 'p'], sees = Q.match(/(?:sees (\d+) cubes)/); if (H > 4 || H < 2) return null; if (!hit(t) && !(I.exact && sees)) return null; const at = (x, z, k) => (G[z] || [])[x] > k, hid = G.some((r, z) => r.some((v, x) => Array.from({ length: v }, (_, k) => k).some(k => at(x, z, k + 1) && at(x + 1, z, k) && at(x, z - 1, k)))), f3 = [o, g, x => `<b>${x}</b>`, o], c = N.map((_, i) => C3[i % 3]), nm = H === 2 ? ['bottom', 'top'] : H === 3 ? ['bottom', 'middle', 'top'] : N.map((_, i) => 'layer ' + (i + 1));
      const lift = 0.75, D = (k, up, x) => ({ S: [{ G, c, lift: up ? lift : 0, cntW: 120, cnt: N.map((v, i) => i < k ? wh(v, 'cube') : '') }], ...x }), S = [{ say: sees ? `${(I.text.match(/([A-Z][a-z]+) sees/) || [])[1]} sees ${y(sees[1] + ' cubes')}. Some cubes may be hidden.` : 'Look at the solid. Count it layer by layer.', D: { S: [{ G, c: 'n', cntW: 120 }] } }, { say: 'Lift the layers apart. Now we see every cube.', D: D(0, 1) }];
      if (H === 4) S.push({ say: `The layers have ${N.map((v, i) => f3[i](v)).join(', ')} cubes.`, D: D(H, 1) }); else N.forEach((v, i) => S.push({ say: `Count the ${nm[i]} layer: ${f3[i](wh(v, 'cube'))}.`, D: D(i + 1, 1) }));
      const cl = sees || claim ? n1((sees || claim.say.match(/(\d+)/) || [])[1]) : null, no = cl != null && cl !== t; if (no && I.exact && !/^\W*no\b|^\W*false/.test(A)) return null;
      S.push({ say: `Add: ${N.map((v, i) => f3[i](v)).join(' + ')} = ${a(t)}. The volume is ${a(vt(t))}.` + (no ? ` ${a('No')}, it is not ${cl}. ${t - cl} cubes are hidden.` : '') + E1(hid ? 'Hidden cubes fill space too.' : 'Each cube is counted once.', `Count <b>every layer</b>. Then add.`), D: D(H, 0, { note: `${N.join(' + ')} = ${vt(t)}`, ans: 1 }) }); return plan('stack', dn => (dn ? N.map((v, i) => (i ? op('+') : '') + G1(v)).join('') : op('Volume')) + op('=') + A1(t, dn), S);
    }

    /* true or false for each one */
    if (/for each one/.test(Q) && /true false/.test(Q)) {
      const P = I.text.replace(/^.*?for each one\.?\s*/i, '').split(/\s*True False\s*/).filter(Boolean), T = (A.match(/true|false/g) || []), S = [], no = []; if (!P.length || P.length !== T.length || P.length > 4) return null;
      for (let i = 0; i < P.length; i++) {
        const t = SM.lower(P[i]), L = trip(t); let m, D, say, v;
        if ((m = t.match(/(\d+) long, (\d+) wide, (\d+) tall is (\d+)/))) { const V = m[1] * m[2] * m[3]; v = V === +m[4]; say = `${m[1]} × ${m[2]} × ${m[3]} = ${V} cubes.`; D = { S: [{ G: grid(+m[1], +m[2], +m[3]), c: LAY(+m[3]), L: { l: m[1], w: m[2], h: m[3] } }], note: V + ' cubes' }; }
        else if (/hidden cubes do not count/.test(t)) { v = false; const G = grid(3, 2, 2); say = 'Lift the top layer. The hidden cubes fill space too.'; D = { S: [{ G, c: ['o', 'g'], lift: 0.9 }], note: 'Hidden cubes count' }; }
        else if ((m = t.match(/(\d+) layers of (\d+) cubes is (\d+)/))) { v = m[1] * m[2] === +m[3]; say = `${m[1]} layers of ${m[2]}: ${m[2]} × ${m[1]} = ${m[1] * m[2]}.`; D = { S: [{ G: grid(+m[2], 1, +m[1]), c: LAY(+m[1]), num: 'l' }], note: `${m[1] * m[2]} cubes` }; }
        else if (L.length === 2 && /=/.test(t)) { const p = L.map(q => q[0] * q[1] * q[2]); v = p[0] === p[1]; say = `${L[0].join(' × ')} = ${p[0]}. ${L[1].join(' × ')} = ${p[1]}.`; D = { S: L.map((q, j) => ({ G: grid(...q), c: 'og'[j], cap: [q.join(' × '), '= ' + p[j]] })) }; }
        else if (/volume = length \+ width \+ height/.test(t)) { v = false; say = 'This box is 2 by 3 by 4. 2 + 3 + 4 = 9, but it has 24 cubes. We multiply.'; D = { S: [{ G: grid(2, 3, 4), c: LAY(4), L: { l: '2', w: '3', h: '4' } }], note: '2 × 3 × 4 = 24' }; }
        else if ((m = t.match(/cube (\d+) c?m on each edge is (\d+)/)) && +m[1] < 8) { const n = +m[1]; v = n * n * n === +m[2]; say = `${n} × ${n} × ${n} = ${n * n * n}.`; D = { S: [{ G: grid(n, n, n), c: LAY(n), L: { l: String(n), w: String(n), h: String(n) } }], note: `${n * n * n} ${/cm/.test(t) ? 'cm³' : 'm³'}` }; }
        else if (/volume in cm²/.test(t)) { v = false; say = 'A square covers area: cm². A cube fills space: cm³.'; D = { S: [{ sq: 1, c: 'g', cap: ['1 cm²', 'area'] }, { G: grid(1, 1, 1), c: 'o', cap: ['1 cm³', 'volume'] }] }; }
        else if ((m = t.match(/2 shapes made of (\d+) cubes have the same volume/)) && m[1] === '6') { v = true; say = 'Each shape has 6 cubes. The volume is the same.'; D = { S: [{ G: grid(3, 1, 2), c: 'o', cap: ['6 cubes'] }, { G: grid(3, 2, 1), c: 'g', cap: ['6 cubes'] }] }; }
        else return null;
        if (v !== (T[i] === 'true')) return null; no.push(v ? 'True' : 'False'); S.push({ say: `${say} ${a(no[i])}.`, D });
      }
      S[S.length - 1].say += E1('Volume is how many cubes fill a solid.', `Check <b>each one</b>. Then circle.`); return plan('true', dn => op(dn ? '' : 'True or false?') + A1(no.join(', '), dn), S);
    }

    /* cube numbers */
    const cub = [...I.text.matchAll(/(\d+)([²³⁴])/g)].map(m => [+m[1], '²³⁴'.indexOf(m[2]) + 2]).filter((c, i, L) => /[<>]/.test(Q) || L.findIndex(z => z.join() === c.join()) === i), P3 = n => n * n * n, sup = k => '⁰¹²³⁴'[k], SQ = (n, k, x) => ({ sq: n, c: k, L: null, cap: [`${n}² = ${n * n}`], ...x }), cubeD = (n, k, x) => ({ G: grid(n, n, n), c: k, ...x });
    if (/circle all the cube numbers/.test(Q)) {
      const N = I.opts.map(x => n1(x.t)), mx = Math.max(...N), K = []; for (let i = 1; P3(i) <= mx * 1.8 && i < 5; i++) K.push(i); const W = I.opts.filter((x, i) => K.some(k => P3(k) === N[i])); if (!W.length || W.length === N.length || !W.every(x => hit(n1(x.t))) || N.some(v => K.length && !K.some(k => P3(k) === v) && hit(v))) return null;
      const D = (j, z, ring) => ({ S: K.map((k, i) => cubeD(k, i < j ? 'o' : 'n', { cap: [`${k} × ${k} × ${k}`, i < j ? `= ${P3(k)}` : ' '], ring: ring && ring(P3(k)) })), ...z }), f = K.length >> 1 || 1;
      return plan('cubes', dn => op('Cube numbers') + op('=') + A1(W.map(x => x.t).join(', '), dn), [{ say: 'A cube number makes a big cube: the length, width and height are the same.', D: D(0) }, { say: K.slice(0, f).map(k => `${k} × ${k} × ${k} = ${o(P3(k))}`).join('. ') + '.', D: D(f) }, { say: K.slice(f).map(k => `${k} × ${k} × ${k} = ${o(P3(k))}`).join('. ') + '.', D: D(K.length) }, { say: `Circle ${W.map(x => a(x.t)).join(' and ')}. ${N.filter(v => !W.some(x => n1(x.t) === v)).join(' and ')} do not make a big cube.` + E1('The same number is used 3 times.', `A <b>cube number</b> is n × n × n.`), D: D(K.length, { note: W.map(x => x.t).join(' and '), ans: 1 }, v => N.includes(v)) }]);
    }
    if (l === w && w === h && /same as (\d+)³/.test(Q) && I.opts.length > 1) {
      const r = I.opts.find(x => x.t.replace(/\s/g, '') === `${l}×${l}×${l}`); if (!r || !new RegExp(`^\\W*${r.id}\\b`).test(A)) return null;
      return plan('cubes', dn => G1(`${l}³`) + op('=') + A1(r.t, dn), [{ say: `The small 3 in ${y(l + '³')} says: use ${l} as a factor 3 times.`, D: { S: [{ G: G0, n: 0, out: [l, l, l], L: { l: String(l), w: String(l), h: String(l) } }] } }, { say: `1 layer: ${o(`${l} × ${l}`)} = ${l * l}.`, D: { S: [{ G: G0, n: 1, c: LAY(l), out: [l, l, l], L: { l: String(l), w: String(l), h: String(l) } }] } }, { say: `${l} layers: ${o(`${l} × ${l}`)} × ${g(l)}. That is ${a(`${r.id}) ${r.t}`)}.` + E1('The exponent counts the factors.', `<b>${l} cubed</b> is ${r.t}.`), D: { S: [{ G: G0, c: LAY(l), num: 'l', out: [l, l, l], L: { l: String(l), w: String(l), h: String(l) } }], note: r.t, ans: 1 } }]);
    }
    if (/write <, > or =/.test(Q) && cub.length >= 2 && cub.length % 2 === 0) {
      const S = [], R = [], val = ([n, k]) => Math.pow(n, k), pic = ([n, k], j) => k === 2 ? [SQ(n, j)] : k === 3 ? [cubeD(n, j, { cap: [`${n}³ = ${P3(n)}`] })] : k === 4 && n === 2 ? [cubeD(2, j, { cap: ['2³ = 8'] }), cubeD(2, j, { cap: ['2³ = 8'] })] : null, how = ([n, k]) => `${n}${sup(k)} = ${Array(k).fill(n).join(' × ')} = `;
      for (let i = 0; i < cub.length; i += 2) { const [p, q] = [cub[i], cub[i + 1]], pa = pic(p, 'o'), pb = pic(q, 'g'); if (!pa || !pb) return null; const vp = val(p), vq = val(q), sg = vp < vq ? '<' : vp > vq ? '>' : '='; if (I.exact && !hit([vp, vq])) return null; R.push(sg); S.push({ say: how(p) + o(vp) + '.', D: { S: pa } }, { say: how(q) + g(vq) + '.' + (cub.length > 2 ? ` So ${vp} ${a(sg)} ${vq}.` : ''), D: { S: pa.concat(pb), ...(cub.length > 2 ? { note: `${vp} ${sg} ${vq}` } : {}) } }); if (cub.length === 2) S.push({ say: `${vp} is ${sg === '<' ? 'less than' : sg === '>' ? 'greater than' : 'equal to'} ${vq}, so ${p[0]}${sup(p[1])} ${a(sg)} ${q[0]}${sup(q[1])}.` + E1('We compare the values.', `Find each value. <b>Then compare.</b>`), D: { S: pa.concat(pb), note: `${vp} ${sg} ${vq}`, ans: 1 } }); }
      if (cub.length > 2) S[S.length - 1].say += E1('We compare the values.', `Find each value. <b>Then compare.</b>`); return plan('cubes', dn => op('Compare') + A1(R.join('  '), dn), S);
    }
    { const m = Q.match(/^(?:find the missing number\.?)?\s*_*\s*³ = ([\d,]+)/) || Q.match(/missing.*?³ = ([\d,]+)/); if (m) { const v = n1(m[1]), n = Math.round(Math.cbrt(v)); if (P3(n) !== v || n < 3 || n > 10 || !hit(n)) return null; const k = n - 5 > 0 ? 5 : n - 1, D = (j, x, z) => ({ S: [{ G: grid(j, j, j), c: LAY(j), out: [j, j, j], L: { l: String(j), w: String(j), h: String(j) }, anim: 1, ...x }], ...z });
      return plan('cubes', dn => A1(n, dn) + op('³') + op('=') + G1(fmt(v)), [{ say: `We need 1 number, used 3 times, that makes ${y(fmt(v))}. Try ${k}: ${k} × ${k} × ${k} = ${P3(k)}. Too small.`, D: D(k, {}, { note: `${k}³ = ${P3(k)}` }) }, { say: `Try ${n}. 1 layer: ${n} × ${n} = ${o(n * n)}.`, D: D(n, { n: 1 }, { note: `1 layer = ${n * n}` }) }, { say: `${n} layers: ${o(n * n)} × ${g(n)} = ${fmt(v)}. The missing number is ${a(n)}.` + E1('All 3 lengths of a cube are the same.', `<b>${n} cubed</b> is ${fmt(v)}.`), D: D(n, {}, { note: `${n}³ = ${fmt(v)}`, ans: 1 }) }]); } }
    if (/²/.test(I.text) && cub.length === 2 && cub[0][1] === 2 && cub[1][1] === 3) {
      const [[p], [q]] = cub, r = P3(q); if (q > 10 || !hit([p * p, r])) return null; const B = (x, z) => ({ S: [{ G: grid(q, q, q), c: LAY(q), out: [q, q, q], ...x }], ...z });
      return plan('cubes', dn => G1(`${p}²`) + op('and') + G1(`${q}³`) + op('=') + A1(`${p * p} and ${r}`, dn), [{ say: `${y(p + '²')} is a square: ${p} rows of ${p}.`, D: { S: [{ sq: p, c: 'o' }] } }, { say: `${p} × ${p} = ${a(p * p)}.`, D: { S: [{ sq: p, c: 'o' }], note: `${p}² = ${p * p}` } }, { say: `${y(q + '³')} is a cube. 1 layer: ${q} × ${q} = ${o(q * q)}.`, D: B({ n: 1, L: { l: String(q), w: String(q), h: String(q) } }) }, { say: `${q} layers: ${o(q * q)} × ${g(q)} = ${a(r)}.` + E1('A square has 2 equal lengths. A cube has 3.', `<b>Squared</b> is 2 times. <b>Cubed</b> is 3 times.`.replace('2 times', '2 factors').replace('3 times', '3 factors')), D: B({ num: 'l' }, { note: `${q}³ = ${r}`, ans: 1 }) }]);
    }
    const cube1 = l === w && w === h && (cub.some(c => c[0] === l && c[1] === 3) || /cubed/.test(Q));
    if (cube1) {
      if (I.exact && !hit(V)) return null; const c0 = claim || (/circle true or false/.test(Q) ? { who: '', say: I.text } : null), m = c0 && SM.lower(c0.say).match(new RegExp(`${l}³ (?:=|is) (?:${l} × 3 = )?(\\d+)`)), cl = m ? +m[1] : null; if (c0 && cl == null) return null; if (c0 && (I.tf != null && I.tf !== (cl === V))) return null;
      return plan('cubes', dn => G1(`${l}³`) + op('=') + A1(V, dn), box(d, { lead: `${y(l + '³')} means ${l} × ${l} × ${l}. The small 3 says: use ${l} as a factor 3 times.`, nv: 1, last: c0 ? (line => `${line} ${c0.who ? c0.who + ' says' : 'The problem says'} ${cl}. ${a(cl === V ? 'True' : 'False')}, ${l}³ is ${a(V)}.`) : (line => `${line} So ${l}³ = ${a(V)}.`), layers: `There are ${g(wh(l, 'layer'))}, because it is a cube.`, why: 'All 3 lengths of a cube are the same.', echo: `<b>${l} cubed</b> is ${l} × ${l} × ${l}.` }));
    }

    /* the height is missing */
    if (/height|how tall/.test(Q) && (s.unk.h || /find the (missing )?height/.test(Q))) {
      const v = num(st.volume, NaN) || V, lw = l * w, H = v / lw; if (!Number.isInteger(H) || H < 2 || H > 10 || H !== h || (I.answer && !hit(H))) return null; const D = (x, z) => ({ S: [{ G: G0, c: LAY(H), out: [l, w, H], L: { l: lt(l), w: lt(w), h: '?' }, ...x }], ...z });
      return plan('height', dn => G1(l) + op('×') + G1(w) + op('×') + A1(H, dn) + op('=') + G1(v), [{ say: `The volume is ${y(vt(v))}. The base is ${y(lt(l))} by ${y(lt(w))}. We need the height.`, D: D({ n: 0 }) }, { say: `1 layer: ${l} × ${w} = ${o(wh(lw, 'cube'))}.`, D: D({ n: 1 }) }, { say: `Add layers to reach ${y(v)}: ${Array.from({ length: H }, (_, i) => g(lw * (i + 1))).join(', ')}.`, D: D({ num: 'l' }, { note: `${v} cubes` }) }, { say: `${v} ÷ ${lw} = ${a(H)}. There are ${H} layers, so the height is ${a(lt(H))}.` + E1('Each layer is 1 unit tall.', `Volume <b>divided by 1 layer</b> is the height.`), D: D({ num: 'l', L: { l: lt(l), w: lt(w), h: lt(H) } }, { note: `Height = ${lt(H)}`, ans: 1 }) }]);
    }

    /* write 3 lengths: any that multiply to the volume */
    { const m = Q.match(/(?:has|with) (?:a volume of )?(\d+) (?:c|m)/), any = /write (?:one set of|3|2 different|a) (?:lengths|length|boxes)|write 3 lengths|one set of lengths/.test(Q) || /design a (?:gift )?box/.test(Q); if (m && any) {
      const v = +m[1], two = /2 different/.test(Q), T = [[l, w, h]].concat(two ? trip(A).slice(1, 2) : []); if (V !== v || T.some(t => t[0] * t[1] * t[2] !== v || Math.max(...t) > 10) || (two && T.length < 2)) return null; const lw = l * w, D = (x, z) => ({ S: [{ G: G0, c: LAY(h), ...x }], ...z });
      const S = [{ say: `We need 3 numbers that multiply to ${y(v)}. Choose a layer.`, D: D({ n: 0, out: [l, w, 1], L: { l: String(l), w: String(w) } }) }, { say: `Choose ${o(`${l} × ${w}`)}. 1 layer has ${o(wh(lw, 'cube'))}.`, D: D({ n: 1, out: [l, w, 1], L: { l: String(l), w: String(w) } }) }, { say: `How many layers make ${v}? ${v} ÷ ${lw} = ${g(h)}.`, D: D({ num: 'l', L: { l: String(l), w: String(w), h: String(h) } }) }];
      const nt = T.map(t => t.join(' × ')); if (two) S.push({ say: `Now a different box: ${nt[1]} = ${v} too.`, D: { S: T.map((t, i) => ({ G: grid(...t), c: 'og'[i], cap: [nt[i], '= ' + v] })) } });
      S.push({ say: `${two ? 'Two boxes' : 'One answer'}: ${nt.map(t => a(t)).join(' and ')}. Other answers are right too.` + E1(`Each product is ${v}.`, `The 3 lengths <b>multiply to ${v}</b>.`), D: two ? { S: T.map((t, i) => ({ G: grid(...t), c: 'og'[i], cap: [nt[i], '= ' + v] })), note: `Both are ${vt(v)}`, ans: 1 } : D({ num: 'l', L: { l: String(l), w: String(w), h: String(h) } }, { note: `${nt[0]} = ${v}`, ans: 1 }) }); return plan('any', dn => A1(two ? '2 boxes' : nt[0], dn) + op('=') + G1(v), S); } }
    { const m = Q.match(/draw a solid with a volume of (\d+)/); if (m) { const v = +m[1], f = v === 8 ? 4 : v > 10 ? 8 : 4, r = v - f, L = f / 2; if (r < 1 || r > f) return null; const G = grid(L, 2, 1); for (let k = 0; k < r; k++) G[k < L ? 0 : 1][k % L]++; if (total(G) !== v) return null; const D = (n, z) => ({ S: [{ G, n, c: ['o', 'g'], cntW: 120, cnt: [wh(f, 'cube'), n > 1 ? wh(r, 'cube') : ''], out: null }], ...z });
      return plan('any', dn => A1(`${f} + ${r}`, dn) + op('=') + G1(v), [{ say: `We need ${y(v + ' cubes')}. Start with 1 layer of ${o(f)}.`, D: D(1) }, { say: `${v} − ${f} = ${g(r)}. Put ${g(r + ' more')} on top.`, D: D(2) }, { say: `${o(f)} + ${g(r)} = ${a(v)}. This is one answer. Other shapes with ${a(v + ' cubes')} are right too.` + E1('Volume is the number of cubes, not the shape.', `<b>${v} cubes</b>, any shape.`), D: D(2, { note: wh(v, 'cube'), ans: 1 }) }]); } }

    /* circle all the boxes with this volume: "2 × 3 × 4 6 × 2 × 2 ..." */
    { const m = Q.match(/circle all the .*volume of (\d+)/); if (m) { const t = Q.slice(m.index).replace(/^.*?³\.?\s*/, '').split(/\s*×\s*/).map(x => x.trim()), n = (t.length - 1) / 2, L = []; if (!Number.isInteger(n) || n < 2 || n > 4) return null; for (let i = 0; i < n; i++) { const f = (j, k) => { const x = t[j]; return j === 0 || j === t.length - 1 ? +x : +x.replace(/\s/g, '')[k]; }; L.push([f(2 * i, 1), f(2 * i + 1, 0), f(2 * i + 2, 0)]); } L[0][1] = +t[1];
      const v = +m[1], VV = L.map(q => q[0] * q[1] * q[2]), W = L.filter((q, i) => VV[i] === v); if (L.some(q => q.some(z => !(z > 0))) || !W.length || !W.every(q => A.includes(q.join(' × ')))) return null; const D = (k, z, r) => ({ S: L.map((q, i) => ({ G: grid(...q), c: i < k ? 'ogpo'[i] : 'n', cap: [q.join(' × '), i < k ? '= ' + VV[i] : ' '], ring: r && VV[i] === v })), ...z }), f3 = [o, g, x => `<b>${x}</b>`, o], S = [{ say: `Which boxes have a volume of ${y(vt(v))}? Multiply the 3 lengths of each.`, D: D(0) }]; for (let i = 0; i < n; i += 2) S.push({ say: L.slice(i, i + 2).map((q, j) => `${q.join(' × ')} = ${f3[i + j](VV[i + j])}`).join('. ') + '.', D: D(Math.min(n, i + 2)) });
      S.push({ say: `Circle ${W.map(q => a(q.join(' × '))).join(', ')}.` + E1('Different boxes can have the same volume.', `They all make <b>${v}</b>.`), D: D(n, { note: `${W.length} boxes are ${vt(v)}`, ans: 1 }, 1) }); return plan('vs', dn => op(vt(v)) + op('=') + A1(`${W.length} boxes`, dn), S); } }

    /* one box */
    if (/compare|circle the (shape|solid)|circle all|greater|which|odd|draw|what do you notice/.test(Q)) return null;
    const base2 = Q.match(/^(\d+) × (\d+) =\s*$/); if (base2) { const [p, q] = [+base2[1], +base2[2]]; if (p * q !== V || !hit(p * q)) return null; const G = grid(p, 1, q), D = (x, z) => ({ S: [{ G, c: LAY(q), L: { l: String(p), h: String(q) }, ...x }], ...z }); return plan('box', eqP([p, q], p * q), [{ say: `1 row has ${o(wh(p, 'cube'))}.`, D: D({ n: 1 }) }, { say: `Make ${g(wh(q, 'row'))} of ${p}.`, D: D({ num: 'l' }) }, { say: `${p} × ${q} = ${a(p * q)}.` + E1('Every row has the same number.', `<b>${q} rows of ${p}</b> is ${p * q}.`), D: D({ num: 'l' }, { note: `${p} × ${q} = ${p * q}`, ans: 1 }) }]); }
    if (/see|hidden/.test(Q) && !hit(V)) return null; if (!hit(V) || (!I.exact && ends && +ends !== V && !/\d (c?m )?(×|by) \d/.test(Q))) return null; if (I.exact && I.opts.length > 1) { const r = I.opts.find(x => TK.numsIn(x.t)[0] === V); if (!r || !new RegExp(`^\\W*${r.id}\\b`).test(A)) return null; return plan('box', eqP([d.l, d.w, d.h], fmt(V)), box(d, { last: line => `${line} Circle ${a(`${r.id}) ${r.t}`)}.` })); }
    const say = Q.match(/(\d+) (?:cubes )?(?:in|per) (?:each|1) layer|1 layer has (\d+) cubes|(\d+) cubes in each layer/), nl = d.l * d.w, x = { }; let show = /count|each cube is|cubes make|hidden|how many cubes|says the volume/.test(Q) && !/\d+ × \d+ ×/.test(Q) && !/\d c?m (long|wide|tall)|layer has|holds|rows of/.test(Q);
    if (/lengths|\bcm\d|\d cm /.test(Q) && !/each cube/.test(Q)) show = false; if (say) { if (+(say[1] || say[2] || say[3]) !== nl) return null; show = false; const ab = /about/.test(Q); Object.assign(x, { about: ab && /estimate|about/.test(Q), lead: `1 layer has ${ab ? 'about ' : ''}${y(wh(nl, 'cube'))}. There are ${ab ? 'about ' : ''}${y(wh(d.h, 'layer'))}.`, layer: `Build 1 layer: ${o(wh(nl, 'cube'))}.`, layers: `Put ${g(wh(d.h, 'layer'))} one on top of the other.`, echo: `<b>Cubes in 1 layer</b> times the layers.`, nl: 1 }); }
    { const m = Q.match(/(\d+) rows of (\d+)/); if (m && +m[1] * +m[2] === nl) Object.assign(x, { lead: `1 layer has ${y(m[1] + ' rows')} of ${y(m[2] + (/small/.test(Q) ? ' small' : '') + ' cubes')}. There are ${y(wh(d.h, 'layer'))}.`, layer: `1 layer: ${m[1]} × ${m[2]} = ${o(wh(nl, 'cube'))}.`, layers: `Put ${g(wh(d.h, 'layer'))} one on top of the other.`, echo: `<b>Cubes in 1 layer</b> times the layers.`, nl: 1 }); }
    { const m = Q.match(/(\d+) c?m tall\. the water is (\d+) c?m deep/); if (m && +m[2] === d.h) Object.assign(x, { tall: +m[1], lead: `The tank is ${y(lt(+m[1]))} tall, but the water is only ${y(lt(d.h))} deep.`, layers: `The water is ${y(lt(d.h))} deep, so there are ${g(wh(d.h, 'layer'))}.`, layer: `1 layer of water: ${d.l} × ${d.w} = ${o(wh(nl, 'cube'))}.`, echo: `Use the <b>water</b> height, not the tank.`, why: 'The water does not fill the tank.' }); }
    if (show && d === s.d) x.show = 1; if (show && d !== s.d && !/lengths|\d c?m/.test(Q)) x.show = 1, d = s.d;
    if (claim || /circle yes or no|is .* right/.test(Q)) { const m = claim && SM.lower(claim.say).match(/(?:= |is )(\d+)|(\d+)\s*(?:cm|cubes)/), cl = m ? +(m[1] || m[2]) : null, who = claim && claim.who; if (cl == null) return null; const ok = cl === V, no = /^\W*(no|false)\b/.test(A), ys = /^\W*(yes|true)\b/.test(A); if (I.exact && (ok ? !ys : !no)) return null; x.last = line => `${line} ${who} says ${cl}. ${a(ok ? 'Yes' : 'No')}, the volume is ${a(vt(V))}.`; if (/\+/.test(claim.say)) x.echo = 'Volume: <b>multiply</b> the 3 lengths.'; }
    if (I.exact && /^\W*(no|yes|true|false)\b/.test(A) && !x.last) return null;
    if (x.show && d.w === 1 && d.l > 1 && d.h > 1) x.lead = 'Look at the shape. Count 1 layer first.'; else if (x.show && d.h > 1 && V > 1 && d.w > 1) x.lead = `${/each cube is/.test(Q) ? `Each cube is ${/inch/.test(Q) ? '1 cubic inch' : '1 ' + (vol === 'm³' ? 'm³' : 'cm³')}. ` : ''}Some cubes are hidden. Count 1 layer first.`;
    if (x.show) x.echo = `<b>Cubes in 1 layer</b> times the layers.`;
    return plan('box', d.h === 1 || d.w === 1 ? (dn => op(vol && vol !== 'cubes' ? 'Volume' : 'Cubes') + op('=') + A1(vt(V), dn)) : x.show ? (dn => (dn ? eqP([nl, d.h], fmt(V))(1) : op(vol && vol !== 'cubes' ? 'Volume' : 'Cubes') + op('=') + A1('', 0))) : x.nl ? eqP([nl, d.h], fmt(V)) : eqP([d.l, d.w, d.h], fmt(V)), box(d, x));
  }
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    let p = null; try { const st = JSON.parse(ctx.start); p = planV(st, st.src || {}, SM.info(P)); } catch (e) { p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map((x, i) => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(i ? p.steps[i - 1].D : null, x.D) })) });
  }
  // a solid that is not a box (cfg.stack): is there a cube at (i, j) of this turn's view, in layer y
  const inS = (s, i, j, y) => { const G = s.src && s.src.stack; if (!G) return true; const w = G.length, l = G[0].length, t = s.turn % 4, [r, c] = t === 0 ? [w - 1 - j, i] : t === 1 ? [i, j] : t === 2 ? [j, l - 1 - i] : [w - 1 - i, l - 1 - j]; return ((G[r] || [])[c] || 0) > y; };
  const layC = (s, y) => (s.src && s.src.stack ? s.src.stack.reduce((n, r) => n + r.filter(h => h > y).length, 0) : s.d.l * s.d.w), volC = (s, n) => { let v = 0; for (let y = 0; y < (n == null ? s.d.h : n); y++) v += layC(s, y); return v; };
  const def = {
    demo, _plan: (s, I) => planV(s, s.src || {}, I),
    key: 'volume', title: 'Volume', icon: '📦', place: 'split', kit: 'Shapes', headH: 0, fluid: 'both', winId: 'p-volume',
    winW: (ctx, AW) => Math.min(AW * 0.5, 720),
    init(cfg) {
      const empty = cfg.l == null && cfg.w == null && cfg.h == null, st = empty ? Object.assign({ l: 4, w: 3, h: 2, layers: true }, cfg) : cfg;
      const d = {}, unk = {}, nq = KEYS.filter(k => W4.isQ(st[k])).length, V = num(st.volume, NaN), known = KEYS.filter(k => !W4.isQ(st[k]) && Number.isFinite(num(st[k], NaN))).map(k => num(st[k]));
      let qi = 0;
      KEYS.forEach(k => {
        let v;
        if (W4.isQ(st[k])) { unk[k] = 1; v = Array.isArray(st.answers) ? num(st.answers[qi], NaN) : NaN; if (!Number.isFinite(v) && nq === 1 && st.answer != null) v = num(st.answer, NaN); if (!Number.isFinite(v) && nq === 1 && Number.isFinite(V) && known.length === 2) v = V / (known[0] * known[1]); qi++; }
        else v = num(st[k], NaN);
        d[k] = clamp(Math.round(Number.isFinite(v) && v > 0 ? v : DEF[k]), 1, 10);
      });
      const layers = !!st.layers, built = layers ? clamp(Math.round(num(st.built, 1)) || 1, 0, d.h) : d.h;
      const rev = { n: true }; KEYS.forEach(k => { if (!unk[k]) rev[k] = true; });
      const src = {}; ['label', 'stack', 'vs', 'b', 'volume'].forEach(k => { if (cfg[k] != null) src[k] = cfg[k]; });
      return { src, d, unk, built, layers, turn: 0, unit: st.unit == null || st.unit === '' ? 'cm³' : String(st.unit), rev };
    },
    // the edges are numbers on the picture and the layers a stepper: only the volume is a reading (a "?" to show)
    read(ctx) { const s = ctx.s; return [{ k: 'v', label: 'Volume', val: volTxt(s, volC(s)), big: true }]; },
    controls(ctx) {
      const s = ctx.s, full = s.built >= s.d.h;
      const dim = k => ({ t: 'step', k: 'd' + k, label: WORD[k][0].toUpperCase() + WORD[k].slice(1), val: s.d[k], html: ctx.shown(k) ? String(s.d[k]) : '?', min: 1, max: 10, opt: true,
        inc: () => this.setD(ctx, k, s.d[k] + 1), dec: () => this.setD(ctx, k, s.d[k] - 1) });
      return [
        // the layers built: a "?" while the height is hidden and every layer is built (it would give the height away)
        { t: 'step', k: 'y', label: 'Layers', val: s.built, html: !ctx.shown('h') && full ? '?' : String(s.built), min: 0, max: s.d.h, inc: () => this.build(ctx, 1), dec: () => this.build(ctx, -1) },
        { t: 'btn', k: 'turn', label: 'Turn it', ic: 'turn', run: () => { s.turn = (s.turn + 1) % 4; } },
        ...(s.src.stack ? [] : [dim('l'), dim('w'), dim('h')]),
        { t: 'seg', k: 'unit', label: 'Units', val: s.unit, opt: true, opts: [['cm³', 'cm³'], ['m³', 'm³'], ['cubes', 'cubes']], pick: v => { s.unit = v; } },
        { t: 'btn', k: 'all', label: 'Build it all', ic: 'fill', opt: true, dis: full, why: 'Every layer is built', run: () => { s.built = s.d.h; } },
      ];
    },
    // what the model shows (tools_touch_test): the edges on show, the layers built (when they do not give the height
    // away), the cubes in a layer and so far (the note), the volume (when shown)
    shows(ctx) {
      const s = ctx.s, out = [], V = volC(s);
      if (!s.src.stack) KEYS.forEach(k => { if (ctx.shown(k)) out.push(linTxt(s, s.d[k]), String(s.d[k])); });
      if (ctx.shown('h') || s.built < s.d.h) out.push(String(s.built));
      if (def.note(ctx)) out.push(String(layC(s, s.built - 1)), String(volC(s, s.built)));
      if (ctx.shown('v')) out.push(volTxt(s, V), String(V));
      return out;
    },
    // an edge that is the problem's answer becomes a "?" (worked out from the volume and the other two edges)
    hideAnswer(cfg, A) {
      // a tower of 5 cubes: the answer 5 is the volume, not the height
      const p = KEYS.reduce((t, x) => t * num(cfg[x], NaN), 1); if (cfg.vs || cfg.stack || cfg.label || A.hit(p)) return cfg;
      const k = KEYS.find(x => !W4.isQ(cfg[x]) && Number.isFinite(num(cfg[x], NaN)) && A.hit(num(cfg[x])));
      if (k && !KEYS.some(x => W4.isQ(cfg[x]))) { const v = num(cfg[k]); cfg[k] = '?'; if (cfg.answers == null) cfg.answer = v; }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one layer built and lit a step with the cubes so far ("Layer 2: 12 more. 12 + 12 = 24"); the
    // last layer gives the volume
    steps(ctx) {
      const s = ctx.s, { l, w, h } = s.d, lw = l * w, V = lw * h, out = []; if (s.src.stack) return Array.from({ length: h }, (_, y) => ({ say: `Layer ${y + 1}: ${W2.plural(layC(s, y), 'cube')}. ${W2.plural(volC(s, y + 1), 'cube')} so far${y === h - 1 ? `. Volume: ${volTxt(s, volC(s))}` : ''}`, run: S => { S.built = y + 1; if (y === h - 1) S.rev.v = true; }, hi: `[data-layer="${y}"]` }));
      for (let y = 1; y <= h; y++) {
        const yy = y, last = y === h;
        out.push({ say: y === 1 ? `Layer 1: ${l} × ${w} = ${lw} cubes${last ? `. Volume: ${volTxt(s, V)}` : ''}` : `Layer ${y}: ${lw} more. ${(y - 1) * lw} + ${lw} = ${y * lw} cubes${last ? `. ${h} layers of ${lw}: ${lw} × ${h} = ${volTxt(s, V)}` : ''}`,
          run: S => { S.rev.l = true; S.rev.w = true; S.built = yy; if (last) { S.rev.h = true; S.rev.v = true; } }, hi: `[data-layer="${y - 1}"]` });
      }
      return out;
    },
    setD(ctx, k, v) {
      const s = ctx.s; if (!(v >= 1 && v <= 10 && Number.isInteger(v))) return false;
      const full = s.built === s.d.h; s.d[k] = v; delete s.unk[k]; s.rev[k] = true; s.rev.v = false;
      if (k === 'h') s.built = full && !s.layers ? v : Math.min(s.built, v);
    },
    // the cubes so far, once the edges of a layer show (a layer's cubes would give a hidden edge away)
    note(ctx) { if (ctx.tr || ctx.s.dm && ctx.mode === 'show') return ''; const s = ctx.s, lw = s.d.l * s.d.w; if (s.src.stack) return s.built ? `<span>Layer ${s.built}: ${W2.plural(layC(s, s.built - 1), 'cube')}. ${W2.plural(volC(s, s.built), 'cube')} so far</span>` : ''; if (!s.built || !ctx.shown('l') || !ctx.shown('w') || (!ctx.shown('h') && s.built >= s.d.h)) return ''; return `<span>${W2.plural(s.built, 'layer')} of ${lw}: ${W2.plural(s.built * lw, 'cube')} so far</span>`; },
    summary: ctx => { const s = ctx.s; return { l: s.d.l, w: s.d.w, h: s.d.h, built: s.built, turn: s.turn, volume: volC(s), unit: s.unit, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, G = geo(s), { L, D, Hh, P } = G, sel = ctx.sel || {};
      const poly = (pts, fill) => `<polygon class="w4-cube" points="${P2(pts)}" style="fill:${fill}"/>`;
      const { W, H } = G;
      let g = `<rect class="w4-mat" data-bg="1" x="4" y="4" width="${W - 8}" height="${H - 8}" rx="22"/>`;
      if (s.built < Hh && !s.src.stack) {
        const e = [[[0, s.built, D], [0, Hh, D]], [[L, s.built, D], [L, Hh, D]], [[L, s.built, 0], [L, Hh, 0]], [[0, Hh, 0], [L, Hh, 0]], [[L, Hh, 0], [L, Hh, D]], [[L, Hh, D], [0, Hh, D]], [[0, Hh, D], [0, Hh, 0]]];
        if (!s.built) e.push([[0, 0, D], [L, 0, D]], [[L, 0, D], [L, 0, 0]]);
        e.forEach(q => { const a = P(...q[0]), b = P(...q[1]); g += `<line class="w4-dash" x1="${r1(a[0])}" y1="${r1(a[1])}" x2="${r1(b[0])}" y2="${r1(b[1])}"/>`; });
      }
      for (let y = 0; y < s.built; y++) {
        const col = s.col['y' + y] || (s.layers ? LAYER[y % LAYER.length] : LAYER[0]), cubes = [];
        for (let i = 0; i < L; i++) for (let j = 0; j < D; j++) if (inS(s, i, j, y)) cubes.push([i, j]);
        cubes.sort((a, b) => (a[0] + a[1]) - (b[0] + b[1]));
        g += `<g data-layer="${y}" class="${sel.layer === y ? 'w4-lsel' : ''}">`;
        cubes.forEach(([i, j]) => {
          if (y === s.built - 1 || !inS(s, i, j, y + 1)) g += poly([P(i, y + 1, j), P(i + 1, y + 1, j), P(i + 1, y + 1, j + 1), P(i, y + 1, j + 1)], tint(col, 1.12));
          if (i === L - 1 || !inS(s, i + 1, j, y)) g += poly([P(i + 1, y, j), P(i + 1, y + 1, j), P(i + 1, y + 1, j + 1), P(i + 1, y, j + 1)], tint(col, 0.78));
          if (j === D - 1 || !inS(s, i, j + 1, y)) g += poly([P(i, y, j + 1), P(i + 1, y, j + 1), P(i + 1, y + 1, j + 1), P(i, y + 1, j + 1)], tint(col, 0.93));
        });
        g += '</g>';
      }
      const lab = (k, x, y) => { const on = ctx.shown(k), t = on ? linTxt(s, s.d[k]) : '?';
        return `<g data-edge="${k}"><rect class="w2-hit" x="${x - 64}" y="${y - 30}" width="128" height="78" rx="12"/>${W2.qbox(x, y, Math.max(76, t.length * 18 + 28), 50, k, on, t, 30)}${W4.txt(x, y + 40, WORD[k], 22, 'w4-lab')}</g>`; };
      if (!s.src.stack) g += lab(G.kx, ...G.labs[0]) + lab(G.kz, ...G.labs[1]) + lab('h', ...G.labs[2]);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="A rectangular prism of cubes">${g}</svg>`;
      size(ctx, W, H);
    },
    build(ctx, d) { const s = ctx.s, b = s.built + d; if (b < 0) { ctx.toast('No layers to take off'); return false; } if (b > s.d.h) { ctx.toast('Every layer is built'); return false; } s.built = b; },
    parts: '[data-layer], [data-edge], [data-bg]',
    partLabel: (ctx, el) => el.dataset.layer != null ? 'Layer ' + (+el.dataset.layer + 1) : el.dataset.edge ? 'The ' + WORD[el.dataset.edge] : 'The rectangular prism',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-layer]'); return c ? 'y' + c.dataset.layer : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const y = +id.slice(1); if (id[0] !== 'y' || !(y >= 0 && y < 10)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): an edge's number shows (tap again: ? again); a layer is counted (said under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const l = el.closest && el.closest('[data-layer]'), e = el.closest && el.closest('[data-edge]');
      if (e) { const k = e.dataset.edge, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
      if (l) {
        const y = +l.dataset.layer; ctx.sel = { layer: y }; ctx.draw();
        if (!ctx.shown('l') || !ctx.shown('w')) return ctx.toast(`Layer ${y + 1}: count its cubes`);
        return ctx.toast(s.src.stack ? `Layer ${y + 1}: ${W2.plural(layC(s, y), 'cube')}` : `Layer ${y + 1}: ${s.d.l} × ${s.d.w} = ${s.d.l * s.d.w} cubes`);
      }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => el.closest && el.closest('[data-layer], [data-bg]') ? { p0: null } : null,
        over: (ref, p) => { if (!ref.p0) ref.p0 = p; const dx = p[0] - ref.p0[0], dy = p[1] - ref.p0[1]; return Math.abs(dx) > Math.abs(dy) ? { text: 'Turn it', go: Math.abs(dx) > 40 } : { text: dy < 0 ? 'Build a layer' : 'Take a layer off', go: Math.abs(dy) > 30 }; },
        drop: (ref, p) => { const p0 = ref.p0 || p, dx = p[0] - p0[0], dy = p[1] - p0[1];
          if (Math.abs(dx) > Math.abs(dy)) { if (Math.abs(dx) < 40) return ctx.draw(); return ctx.act(() => { ctx.s.turn = (ctx.s.turn + (dx > 0 ? 1 : 3)) % 4; }); }
          if (Math.abs(dy) < 30) return ctx.draw(); const n = Math.max(1, Math.round(Math.abs(dy) / Math.max(30, geo(ctx.s).k)));
          ctx.act(() => { const s = ctx.s, b = clamp(s.built + (dy < 0 ? n : -n), 0, s.d.h); if (b === s.built) { ctx.toast(dy < 0 ? 'Every layer is built' : 'No layers to take off'); return false; } s.built = b; }); },
        noRing: () => true,
      });
    },
    topC(ctx) { const s = ctx.s, G = geo(s), p = G.P(G.L / 2, Math.max(0.5, s.built - 0.5), G.D); return P2S(ctx, p[0], p[1]); },
    edgeC(ctx, k) { const el = ctx.v.box.querySelector(`[data-edge="${k}"] rect`); if (!el) return null; const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; },
    help: [
      { demo: 'drag', say: 'Drag up on the cubes to build a layer. Drag down to take one off.', show: ctx => { const p = def.topC(ctx); return { pts: [p, [p[0], p[1] - 90]] }; } },
      { demo: 'step', say: 'Or use Layers − and + under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="y"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Drag sideways to turn it.', show: ctx => { const p = def.topC(ctx); return { pts: [p, [p[0] + 140, p[1]]] }; } },
      { demo: 'tap', say: 'Tap a layer to count its cubes.', show: ctx => ({ tap: true, pts: [def.topC(ctx)] }) },
      { demo: 'field', say: 'Work out the volume. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="v"]')] }) },
    ],
    tips: ['Build layer by layer: "How many cubes in one layer? How many layers?" Volume = cubes in a layer × layers.',
      'Then connect it to length × width × height.',
      'Turn it: the volume does not change.',
      'A ? edge (from the problem) is found from the volume and the other two edges.',
      'Change the length, width and height in the gear.'],
    coach: [
      { at: ctx => { const p = def.topC(ctx); return p && { left: p[0] - 60, top: p[1] - 50, right: p[0] + 60, bottom: p[1] + 50, width: 120, height: 100 }; }, say: 'Drag up on the cubes to build a layer.', side: 'right' },
      { at: ctx => elC(ctx, '[data-cc="y"][data-cd="1"]') && ctx.root.querySelector('[data-cc="y"][data-cd="1"]').getBoundingClientRect(), say: 'Build a layer at a time.', side: 'right' },
      HELPBTN],
    geo,
  };
  // "circle all": the last question is the one that does not fit, or each letter by itself
  function handOf(p, X) {
    const q = p.steps[p.steps.length - 1], m = X.text(q.say).match(/^Circle (\d+ × \d+ × \d+(?:(?:,| and|, and) \d+ × \d+ × \d+)*)\./); if (!m) return; const T = p.steps.slice(1, -1).map(x => X.text(x.say)).join(' '), all = [...T.matchAll(/(\d+ × \d+ × \d+) = (\d+)/g)].map(z => [z[1], z[2]]), ok = m[1].match(/\d+ × \d+ × \d+/g), no = all.filter(z => !ok.includes(z[0])), v = (all.find(z => ok.includes(z[0])) || [])[1]; if (no.length !== 1 || all.length < 2 || !v) return;
    q.try = { ask: `Which box does not have a volume of ${v}? [[${all.map(z => z[0]).join('|')}:${no[0][0]}]]` };
  }
  if (window.AwsajTap) window.AwsajTap.wrap(def, handOf);      // Try it by hand (tk/shapes2d.js)
  TK.define(def);
})();
