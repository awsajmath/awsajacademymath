/* Kit tool: partition (Partition shapes into equal parts). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'partition', shape, parts, shade, ways, unequal, cut, free, label }.
   shape: rectangle (default), square, circle, triangle, pentagon, hexagon, octagon. parts: 2 to 12 (2 when not given).
   ways: that many copies side by side, each cut a different way (all equal). unequal: true puts a non-example (unequal parts,
   same cut) first, beside the equal one. cut: "line" (straight cut first) or "triangle" (corner to corner first) for squares and
   rectangles. With no shape and no parts (only a label): halves, an unequal one beside an equal one. free: true lines never snap.
   Equal parts are exact: strips, grids, corner-to-corner cuts, sectors, and fans from the centre of a regular shape (or the
   inside centre of a triangle) at equal steps round the edge all give parts of exactly the same area.
   Gestures: drag a cut line (it snaps to equal parts unless free cut is on); drag across parts to shade; tap a part -> bubble
   (shade, colour, cut it another way, make the parts equal); tap a cut line -> bubble; tap "Equal?" under a shape to check it. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, R2S, HELPBTN, size, fracHTML, esc } = TK.util;
  const BW = 460, CY = 200, BY = 410, MAXN = 12, SNAP = 0.03;
  const PAT = [0.55, 1.45, 0.8, 1.2, 0.65, 1.35, 0.9, 1.1, 0.7, 1.3, 0.95, 1.05];
  const REG = { pentagon: 5, hexagon: 6, octagon: 8 };
  const shapeOf = v => { const t = String(v || '').toLowerCase(); return /circ|pizza|cake|round/.test(t) ? 'circle' : /squ/.test(t) ? 'square' : /tri/.test(t) ? 'triangle' : /pent/.test(t) ? 'pentagon' : /hex/.test(t) ? 'hexagon' : /oct/.test(t) ? 'octagon' : 'rectangle'; };
  const lerp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
  // the outline of a shape centred at (cx, CY), clockwise from the top (screen coordinates)
  function outline(sh, cx) {
    if (sh === 'rectangle') return [[cx - 200, CY - 110], [cx + 200, CY - 110], [cx + 200, CY + 110], [cx - 200, CY + 110]];
    if (sh === 'square') return [[cx - 145, CY - 145], [cx + 145, CY - 145], [cx + 145, CY + 145], [cx - 145, CY + 145]];
    if (sh === 'triangle') return [[cx, CY - 150], [cx + 175, CY + 140], [cx - 175, CY + 140]];
    const n = sh === 'circle' ? 144 : REG[sh] || 6, r = sh === 'circle' ? 160 : 170;
    return Array.from({ length: n }, (_, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + r * Math.cos(a), CY + r * Math.sin(a)]; });
  }
  function geo(sh, cx) {
    const pts = outline(sh, cx), seg = pts.map((p, i) => Math.hypot(pts[(i + 1) % pts.length][0] - p[0], pts[(i + 1) % pts.length][1] - p[1])), per = seg.reduce((a, b) => a + b, 0);
    const cum = [0]; seg.forEach(l => cum.push(cum[cum.length - 1] + l / per));
    const at = t => { t = ((t % 1) + 1) % 1; let i = 0; while (i < pts.length - 1 && cum[i + 1] <= t) i++; return lerp(pts[i], pts[(i + 1) % pts.length], (t - cum[i]) / (cum[i + 1] - cum[i] || 1)); };
    let c = [cx, CY];
    if (sh === 'triangle') { const [A, B, C] = pts, a = Math.hypot(B[0] - C[0], B[1] - C[1]), b = Math.hypot(A[0] - C[0], A[1] - C[1]), cc = Math.hypot(A[0] - B[0], A[1] - B[1]); c = [(a * A[0] + b * B[0] + cc * C[0]) / (a + b + cc), (a * A[1] + b * B[1] + cc * C[1]) / (a + b + cc)]; }
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
    return { sh, pts, cum, at, c, x0: Math.min(...xs), y0: Math.min(...ys), w: Math.max(...xs) - Math.min(...xs), h: Math.max(...ys) - Math.min(...ys) };
  }
  // the ways to cut a shape into n equal parts
  function ways(sh, n, cut) {
    if (sh === 'rectangle' || sh === 'square') {
      const W = [{ t: 'v' }, { t: 'h' }];
      for (let a = Math.round(Math.sqrt(n)); a >= 2; a--) if (n % a === 0 && n / a >= 2) { W.push({ t: 'g', a: Math.max(a, n / a), b: Math.min(a, n / a) }); break; }
      if (n === 2 || n === 4) { const d = { t: 'f', d: true }; if (cut === 'triangle' || cut === 'diagonal') W.unshift(d); else W.push(d); }
      return W;
    }
    if (sh === 'circle') return [{ t: 'f', off: 0 }, { t: 'f', off: 0.5 / n }];
    if (sh === 'triangle') return [{ t: 'a' }, { t: 'f', off: 0 }];
    const k = REG[sh] || 6; return [{ t: 'f', off: 0 }, { t: 'f', off: 0.5 / k }];
  }
  const steps = (n, uq) => { if (!uq) return Array.from({ length: n - 1 }, (_, i) => (i + 1) / n); const w = Array.from({ length: n }, (_, i) => PAT[i % PAT.length]), S = w.reduce((a, b) => a + b, 0); let c = 0; return w.slice(0, -1).map(x => (c += x) / S); };
  function cutsFor(g, way, n, uq) {
    if (way.t === 'v' || way.t === 'h' || way.t === 'a') return steps(n, uq);
    if (way.t === 'g') return [steps(way.a, uq), steps(way.b, false)];
    if (way.d) { const c = g.cum; return n === 2 ? [c[0], c[2]] : [c[0], c[1], c[2], c[3]]; }
    const off = way.off || 0; return [0].concat(steps(n, uq)).map(t => off + t);
  }
  const eqCuts = (g, way, n) => cutsFor(g, way, n, false);
  // the parts as polygons
  function partsOf(g, way, c, n) {
    const { x0, y0, w, h } = g;
    if (way.t === 'v') { const e = [0].concat(c, [1]); return e.slice(0, -1).map((a, i) => [[x0 + a * w, y0], [x0 + e[i + 1] * w, y0], [x0 + e[i + 1] * w, y0 + h], [x0 + a * w, y0 + h]]); }
    if (way.t === 'h') { const e = [0].concat(c, [1]); return e.slice(0, -1).map((a, i) => [[x0, y0 + a * h], [x0 + w, y0 + a * h], [x0 + w, y0 + e[i + 1] * h], [x0, y0 + e[i + 1] * h]]); }
    if (way.t === 'g') { const ex = [0].concat(c[0], [1]), ey = [0].concat(c[1], [1]), out = [];
      for (let j = 0; j < ey.length - 1; j++) for (let i = 0; i < ex.length - 1; i++) out.push([[x0 + ex[i] * w, y0 + ey[j] * h], [x0 + ex[i + 1] * w, y0 + ey[j] * h], [x0 + ex[i + 1] * w, y0 + ey[j + 1] * h], [x0 + ex[i] * w, y0 + ey[j + 1] * h]]);
      return out; }
    if (way.t === 'a') { const A = g.pts[0], L = g.pts[2], R = g.pts[1], e = [0].concat(c, [1]); return e.slice(0, -1).map((u, i) => [A, lerp(L, R, u), lerp(L, R, e[i + 1])]); }
    const ts = c.slice().sort((a, b) => a - b), ctr = way.d ? [g.x0 + g.w / 2, g.y0 + g.h / 2] : g.c, M = g.pts.length;
    return ts.map((ta, i) => { let tb = i + 1 < ts.length ? ts[i + 1] : ts[0] + 1; if (tb <= ta) tb += 1; const poly = [ctr, g.at(ta)];
      for (let k = 0; k < 2 * M; k++) { const tv = g.cum[k % M] + Math.floor(k / M); if (tv > ta + 1e-9 && tv < tb - 1e-9) poly.push(g.pts[k % M]); }
      poly.push(g.at(tb)); return poly; });
  }
  function cutLines(g, way, c) {
    const { x0, y0, w, h } = g;
    if (way.t === 'v') return c.map((x, i) => ({ i, a: [x0 + x * w, y0], b: [x0 + x * w, y0 + h] }));
    if (way.t === 'h') return c.map((y, i) => ({ i, a: [x0, y0 + y * h], b: [x0 + w, y0 + y * h] }));
    if (way.t === 'g') return c[0].map((x, i) => ({ i, ax: 0, a: [x0 + x * w, y0], b: [x0 + x * w, y0 + h] })).concat(c[1].map((y, i) => ({ i, ax: 1, a: [x0, y0 + y * h], b: [x0 + w, y0 + y * h] })));
    if (way.t === 'a') return c.map((u, i) => ({ i, a: g.pts[0], b: lerp(g.pts[2], g.pts[1], u) }));
    const ctr = way.d ? [g.x0 + g.w / 2, g.y0 + g.h / 2] : g.c; return c.map((t, i) => ({ i, a: ctr, b: g.at(t) }));
  }
  const areas = polys => polys.map(p => Math.abs(PC.area(p)));
  const isEq = A => { const m = A.reduce((a, b) => a + b, 0) / A.length; return A.every(a => Math.abs(a - m) / m < 0.01); };
  const def = {
    key: 'partition', title: 'Equal parts', icon: '✂', place: 'split', kit: 'Fractions', headH: 0, winId: 'p-partition',
    winW: (ctx, AW) => Math.min(AW * 0.62, Math.max(720, 140 + ctx.s.P.length * 400)),
    init(cfg) {
      const bare = cfg.shape == null && cfg.parts == null && cfg.ways == null;
      const sh = shapeOf(cfg.shape), n = clamp(int(cfg.parts, 2), 2, MAXN), cut = String(cfg.cut || '').toLowerCase();
      const W = ways(sh, n, cut), nw = clamp(int(cfg.ways, 1), 1, Math.min(3, W.length)), uq = cfg.unequal === true || bare, sh0 = clamp(int(cfg.shade, 0), 0, n);
      const P = [];
      if (uq) P.push({ w: W[0].t === 'f' && W[0].d ? 1 : 0, uq: true });
      for (let i = 0; i < nw && P.length < 3; i++) P.push({ w: i, uq: false });
      const s = { sh, n, cut, P, free: cfg.free === true, lab: false, cur: 0, rev: {} };
      P.forEach((p, i) => { const g = geo(sh, this.cx(s, i)); p.c = cutsFor(g, W[p.w], n, p.uq); p.on = '1'.repeat(sh0) + '0'.repeat(this.nParts(s, p) - sh0); });
      return s;
    },
    fix(ctx) { const s = ctx.s; s.P.forEach(p => { const k = this.nParts(s, p); if (typeof p.on !== 'string' || p.on.length !== k) p.on = '0'.repeat(k); }); },
    cx: (s, i) => 20 + i * BW + BW / 2,
    way(s, p) { const W = ways(s.sh, s.n, s.cut); return W[p.w % W.length]; },
    nParts(s, p) { const w = this.way(s, p); return w.t === 'g' ? w.a * w.b : s.n; },
    info(s, i) { const p = s.P[i], g = geo(s.sh, this.cx(s, i)), way = this.way(s, p), polys = partsOf(g, way, p.c, s.n), A = areas(polys); return { p, g, way, polys, A, eq: isEq(A) }; },
    read(ctx) {
      const s = ctx.s, I = this.info(s, clamp(s.cur, 0, s.P.length - 1)), k = [...I.p.on].filter(x => x === '1').length, n = I.polys.length;
      return [{ k: 'f', label: 'Shaded', val: I.eq ? PC.fracWords(k, n) : `${k} of ${n} parts`, html: I.eq ? fracHTML(k, n) : `${k} of ${n} parts`, big: true },
        { k: 'n', label: 'Parts', val: String(s.n) }, { k: 'w', label: 'In words', val: I.eq ? PC.fracWords(k, n) : 'not equal parts', small: true }];
    },
    edit: { n: ctx => ({ title: `Cut into how many parts? (2 to ${MAXN})`, value: ctx.s.n, ok: v => Number.isInteger(v) && v >= 2 && v <= MAXN ? def.setN(ctx, v) : false }) },
    setN(ctx, v) { const s = ctx.s; s.n = v; s.P.forEach((p, i) => { const W = ways(s.sh, v, s.cut); p.w = p.w % W.length; if (p.uq && W[p.w].d) p.w = (p.w + 1) % W.length; p.c = cutsFor(geo(s.sh, this.cx(s, i)), W[p.w], v, p.uq); p.on = '0'.repeat(this.nParts(s, p)); Object.keys(s.col).forEach(id => { if (id.startsWith('p' + i + '_')) delete s.col[id]; }); }); },
    extras(ctx) { return `<div class="wy-seg" role="group" aria-label="Free cut"><button type="button" data-free="1" aria-pressed="${!!ctx.s.free}" title="Free cut: the lines do not snap to equal parts" aria-label="Free cut">${TK.util.icon('scissors')}Free cut</button></div>`; },
    headClick(ctx, b) { if (b.dataset.free) ctx.act(() => { ctx.s.free = !ctx.s.free; }); },
    note(ctx) {
      const s = ctx.s, I = this.info(s, clamp(s.cur, 0, s.P.length - 1));
      if (!ctx.shown('q' + s.cur)) return s.P.length > 1 ? 'Which shape has equal parts? Tap Equal? to check.' : 'Are the parts equal? Tap Equal? to check.';
      return I.eq ? `Each part is ${fracHTML(1, I.polys.length)}. ${fracHTML(I.polys.length, I.polys.length)} = 1 whole.` : `These parts are not equal: they are not ${esc(PC.denWord(I.polys.length, true))}.`;
    },
    summary(ctx) { const s = ctx.s; return { shape: s.sh, n: s.n, free: s.free, pieces: s.P.map((p, i) => { const I = this.info(s, i); return { way: I.way.t + (I.way.d ? 'd' : ''), parts: I.polys.length, equal: I.eq, unequal: !!p.uq, on: p.on, areas: I.A.map(a => Math.round(a)) }; }), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, W = 40 + s.P.length * BW - 20, H = 540, sel = ctx.sel || {};
      let g = '';
      s.P.forEach((p, i) => {
        const I = this.info(s, i), cx = this.cx(s, i), on = [...p.on], shown = ctx.shown('q' + i);
        g += `<g class="pt-piece${s.P.length > 1 && s.cur === i ? ' cur' : ''}">`;
        if (s.sh === 'circle') g += `<circle class="pt-shape" cx="${cx}" cy="${CY}" r="160"/>`; else g += `<polygon class="pt-shape" points="${PC.pstr(I.g.pts)}"/>`;
        I.polys.forEach((poly, j) => { const id = `p${i}_${j}`, c = s.col[id] || (on[j] === '1' ? '#f6c17a' : null), hi = sel.part === id;
          g += `<polygon class="pt-part${on[j] === '1' || s.col[id] ? ' on' : ''}${hi ? ' sel' : ''}" data-part="${id}" points="${PC.pstr(poly)}"${c ? ` style="fill:${c}"` : ''}/>`; });
        if (s.sh === 'circle') g += `<circle class="pt-edge" cx="${cx}" cy="${CY}" r="160"/>`; else g += `<polygon class="pt-edge" points="${PC.pstr(I.g.pts)}"/>`;
        cutLines(I.g, I.way, I.way.t === 'g' ? p.c : p.c).forEach(l => { const id = `${i}:${l.ax || 0}:${l.i}`;
          g += `<g data-cut="${id}"${sel.cut === id ? ' class="sel"' : ''}><line class="pt-hit" x1="${l.a[0]}" y1="${l.a[1]}" x2="${l.b[0]}" y2="${l.b[1]}"/><line class="pt-cut" x1="${l.a[0]}" y1="${l.a[1]}" x2="${l.b[0]}" y2="${l.b[1]}"/></g>`; });
        if ((s.lab || s.all) && I.eq) I.polys.forEach((poly, j) => { const m = poly.reduce((a, q) => [a[0] + q[0] / poly.length, a[1] + q[1] / poly.length], [0, 0]), A = Math.abs(PC.area(poly)); if (A > 2600) g += `<g${on[j] === '1' || s.col[`p${i}_${j}`] ? ' class="pc-onsh"' : ''}>${PC.fracSVG(m[0], m[1], 1, I.polys.length, A > 9000 ? 30 : 24)}</g>`; });
        // the check under the shape: Equal? (tap to show) and, once shown, the parts' areas as one bar
        g += W2.qbox(cx, BY, 290, 64, 'q' + i, shown, I.eq ? 'Equal parts ✓' : 'Not equal ✗', 30, shown ? (I.eq ? 'pt-yes' : 'pt-no') : '').replace('>?</text>', '>Equal?</text>');
        if (shown) { const tot = I.A.reduce((a, b) => a + b, 0); let x = cx - 180;
          I.A.forEach((a, j) => { const w = 360 * a / tot; g += `<rect class="pt-bar" x="${x}" y="${BY + 50}" width="${w}" height="36" style="fill:${s.col[`p${i}_${j}`] || (on[j] === '1' ? '#f6c17a' : '')}"/>`; x += w; }); }
        g += '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${esc(s.sh)} cut into ${s.n} parts">${g}</svg>`;
      size(ctx, W, H);
    },
    // ------------------------------------------------------------- moves
    shade(ctx, i, j, to) { const p = ctx.s.P[i], a = [...p.on]; a[j] = to == null ? (a[j] === '1' ? '0' : '1') : to ? '1' : '0'; if (a[j] === '0') delete ctx.s.col[`p${i}_${j}`]; p.on = a.join(''); },
    makeEqual(ctx, i) { const s = ctx.s, p = s.P[i]; p.c = eqCuts(geo(s.sh, this.cx(s, i)), this.way(s, p), s.n); p.uq = false; },
    another(ctx, i) { const s = ctx.s, p = s.P[i], W = ways(s.sh, s.n, s.cut); p.w = (p.w + 1) % W.length; p.c = eqCuts(geo(s.sh, this.cx(s, i)), W[p.w], s.n); p.uq = false; p.on = '0'.repeat(this.nParts(s, p)); Object.keys(s.col).forEach(id => { if (id.startsWith('p' + i + '_')) delete s.col[id]; }); },
    // move cut `ci` of piece i towards drawing point q (snaps to the equal place unless free cut is on)
    moveCut(ctx, ref, q) {
      const s = ctx.s, p = s.P[ref.i], g = geo(s.sh, this.cx(s, ref.i)), way = this.way(s, p), eq = eqCuts(g, way, s.n);
      let t, list = way.t === 'g' ? p.c[ref.ax] : p.c, eql = way.t === 'g' ? eq[ref.ax] : eq;
      if (way.t === 'v' || (way.t === 'g' && ref.ax === 0)) t = (q[0] - g.x0) / g.w;
      else if (way.t === 'h' || way.t === 'g') t = (q[1] - g.y0) / g.h;
      else if (way.t === 'a') { const L = g.pts[2], R = g.pts[1]; t = (q[0] - L[0]) / (R[0] - L[0]); }
      else {                         // a fan: the point on the edge in the direction of q from the centre
        const ctr = way.d ? [g.x0 + g.w / 2, g.y0 + g.h / 2] : g.c, ang = Math.atan2(q[1] - ctr[1], q[0] - ctr[0]); let best = 0, bd = 9;
        for (let k = 0; k < 720; k++) { const tt = k / 720, pp = g.at(tt), d = Math.abs(((Math.atan2(pp[1] - ctr[1], pp[0] - ctr[0]) - ang + 3 * Math.PI) % (2 * Math.PI)) - Math.PI); if (d < bd) { bd = d; best = tt; } }
        t = best; const prev = list[(ref.ci + list.length - 1) % list.length], next = list[(ref.ci + 1) % list.length], base = list[ref.ci];
        let tt = t; while (tt < base - 0.5) tt += 1; while (tt > base + 0.5) tt -= 1;
        let lo = prev, hi = next; while (lo > base) lo -= 1; while (hi < base) hi += 1; if (list.length === 1) { lo = base - 1; hi = base + 1; }
        if (!s.free) { const near = eql.map(e => { let x = e; while (x < tt - 0.5) x += 1; while (x > tt + 0.5) x -= 1; return x; }).find(x => Math.abs(x - tt) < SNAP); if (near != null) tt = near; }
        if (tt <= lo + 0.01 || tt >= hi - 0.01) return false;
        list[ref.ci] = tt; return;
      }
      const lo = ref.ci ? list[ref.ci - 1] : 0, hi = ref.ci < list.length - 1 ? list[ref.ci + 1] : 1;
      if (!s.free) { const near = eql.find(e => Math.abs(e - t) < SNAP); if (near != null) t = near; }
      t = clamp(t, lo + 0.02, hi - 0.02); list[ref.ci] = t;
    },
    // ------------------------------------------------------------- parts, bubbles
    parts: '[data-part], [data-cut], [data-q]',
    partLabel(ctx, el) { if (el.dataset.cut) return 'A cut line'; if (el.dataset.q) return 'Equal? Tap to check'; const [i, j] = el.dataset.part.slice(1).split('_'); return `Shape ${+i + 1}, part ${+j + 1}`; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-part]'); return c ? c.dataset.part : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const m = /^p(\d+)_(\d+)$/.exec(id); if (!m || !ctx.s.P[+m[1]] || +m[2] >= ctx.s.P[+m[1]].on.length) return; if (c) { ctx.s.col[id] = c; this.shade(ctx, +m[1], +m[2], true); ctx.s.col[id] = c; } else { delete ctx.s.col[id]; this.shade(ctx, +m[1], +m[2], false); } },
    partActs(ctx, id) {
      const s = ctx.s, [i, j] = id.slice(1).split('_').map(Number), I = this.info(s, i); if (!I.p || j >= I.polys.length) return null; ctx.sel = { part: id };
      const on = I.p.on[j] === '1', W = ways(s.sh, s.n, s.cut);
      return { title: I.eq ? `1 ${PC.denWord(I.polys.length)}` : `Part ${j + 1} of ${I.polys.length}`, acts: [
        { id: 'shade', ic: 'tap', label: on ? 'Rub out this part' : 'Shade this part', hint: 'Or drag across parts to shade them', pri: true, run: () => this.shade(ctx, i, j) },
        W2.colAct(() => s.col[id] || null, c => this.setCol(ctx, id, c), 'Shade it in a color'),
        { id: 'way', ic: 'split', label: 'Cut it another way', hint: `Still ${s.n} equal parts`, dis: W.length < 2, why: 'This shape cuts only one way here', run: () => this.another(ctx, i) },
        { id: 'equal', ic: 'check', label: 'Make the parts equal', hint: 'Moves the cut lines to equal places', dis: I.eq, why: 'The parts are already equal', run: () => this.makeEqual(ctx, i) }] };
    },
    cutActs(ctx, ref) {
      const s = ctx.s, I = this.info(s, ref.i); ctx.sel = { cut: ref.id };
      return { title: 'A cut line', acts: [
        { id: 'equal', ic: 'check', label: 'Make the parts equal', hint: 'Or drag the line until it snaps', pri: true, dis: I.eq, why: 'The parts are already equal', run: () => this.makeEqual(ctx, ref.i) },
        { id: 'more', ic: 'plus', label: 'One more part', hint: `Cut every shape into ${s.n + 1}`, dis: s.n >= MAXN, why: `Up to ${MAXN} parts`, close: true, run: () => this.setN(ctx, s.n + 1) },
        { id: 'fewer', ic: 'minus', label: 'One part fewer', hint: `Cut every shape into ${s.n - 1}`, dis: s.n <= 2, why: 'At least 2 parts', close: true, run: () => this.setN(ctx, s.n - 1) },
        { id: 'free', ic: 'split', label: s.free ? 'Snap to equal parts' : 'Free cut', hint: s.free ? 'Lines snap to equal places' : 'Lines stop where you let go', run: () => { s.free = !s.free; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, q = el.closest && el.closest('[data-q]'), c = el.closest && el.closest('[data-cut]'), p = el.closest && el.closest('[data-part]');
      if (q) { const i = +q.dataset.q.slice(1); return ctx.act(() => { s.cur = i; if (ctx.shown(q.dataset.q)) return false; s.rev[q.dataset.q] = true; }); }
      if (c) { const [i, ax, ci] = c.dataset.cut.split(':').map(Number), ref = { id: c.dataset.cut, i, ax, ci }; s.cur = i; ctx.sel = { cut: ref.id }; ctx.draw(); return ctx.bubble(at, () => this.cutActs(ctx, ref)); }
      if (p) { const id = p.dataset.part; s.cur = +id.slice(1).split('_')[0]; ctx.sel = { part: id }; ctx.draw(); return ctx.bubble(at, () => this.partActs(ctx, id)); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cut]'); if (!c) return null; const [i, ax, ci] = c.dataset.cut.split(':').map(Number); return { i, ax, ci }; },
        over: (ref, p) => { if (!ref.saved) { ctx.save(); ref.saved = true; ctx.s.cur = ref.i; } this.moveCut(ctx, ref, p); ctx.draw(); const I = this.info(ctx.s, ref.i); return I.eq ? { text: 'Equal parts', go: true } : { text: 'Not equal' }; },
        drop: (ref, p) => { if (!ref.saved) ctx.save(); this.moveCut(ctx, ref, p); ctx.draw(); },
        paint: (g, el, first) => { const pp = el.closest && el.closest('[data-part]'); if (!pp) return; const [i, j] = pp.dataset.part.slice(1).split('_').map(Number);
          if (first) { ctx.save(); g.to = ctx.s.P[i].on[j] !== '1'; g.seen = {}; } if (g.seen[pp.dataset.part]) return; g.seen[pp.dataset.part] = 1; this.shade(ctx, i, j, g.to); ctx.draw(); },
        paintEnd: () => ctx.draw(),
      });
    },
    cutC(ctx, i, k) { const I = this.info(ctx.s, i || 0), l = cutLines(I.g, I.way, I.p.c)[k || 0]; return l ? P2S(ctx, (l.a[0] + l.b[0]) / 2 + (l.a[0] === l.b[0] ? 0 : 0), (l.a[1] + l.b[1]) / 2) : null; },
    partC(ctx, i, j) { const I = this.info(ctx.s, i || 0), poly = I.polys[clamp(j || 0, 0, I.polys.length - 1)], m = poly.reduce((a, q) => [a[0] + q[0] / poly.length, a[1] + q[1] / poly.length], [0, 0]); return P2S(ctx, m[0], m[1]); },
    help: [
      { demo: 'drag', say: 'Drag a cut line. Watch the parts change.', show: ctx => { const a = def.cutC(ctx, 0, 0); return { pts: [a, [a[0] + 40, a[1]]] }; } },
      { demo: 'tap', say: 'Tap Equal? under a shape to check the parts.', show: ctx => ({ tap: true, pts: [P2S(ctx, def.cx(ctx.s, 0), BY)] }) },
      { demo: 'paint', say: 'Drag across parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0, 0), def.partC(ctx, 0, 1)] }) },
      { demo: 'tap', say: 'Tap a part to shade it or cut the shape another way.', show: ctx => ({ tap: true, pts: [def.partC(ctx, 0, 0)] }) },
      { demo: 'field', say: 'Tap the number of parts to cut it again.', show: ctx => ({ tap: true, pts: [TK.util.elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['"Are these parts equal? Are they quarters?" Any 4 pieces are not quarters: they must be the same size.',
      'Drag a cut line: the parts stop being equal. It snaps back to equal near the right place (Free cut turns this off).',
      'Cut it another way: a diagonal cut still makes halves. The parts look different but are the same size.',
      'The bar under a checked shape shows the size of each part.'],
    coach: [
      { at: ctx => { const p = def.cutC(ctx, 0, 0); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Drag a cut line to move it.', side: 'below' },
      { at: ctx => R2S(ctx, def.cx(ctx.s, 0) - 145, BY - 32, 290, 64), say: 'Tap Equal? to check the parts.', side: 'right' },
      HELPBTN],
    geo, ways, partsOf, isEq,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    partition: ['✂ Equal parts', c => TK.open('partition', c)],
  });
})();
