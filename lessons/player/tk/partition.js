/* Kit tool: partition (Partition shapes into equal parts). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'partition', shape, parts, shade, ways, unequal, cut, free, label }.
   shape: rectangle (default), square, circle, triangle, pentagon, hexagon, octagon. parts: 2 to 12 (2 when not given).
   ways: that many copies side by side, each cut a different way (all equal). unequal: true puts a non-example (unequal parts,
   same cut) first, beside the equal one. cut: "line" (straight cut first) or "triangle" (corner to corner first) for squares and
   rectangles. With no shape and no parts (only a label): halves, an unequal one beside an equal one. free: true lines never snap.
   Equal parts are exact: strips, grids, corner-to-corner cuts, sectors, and fans from the centre of a regular shape (or the
   inside centre of a triangle) at equal steps round the edge all give parts of exactly the same area.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a part = shade it (again: rub it out); tap Equal? under a
   shape = check it (again: hide the check); tap a cut line = pick its shape; drag a cut line (it snaps to equal parts unless
   free cut is on); drag across parts to shade them. Under the picture: Shaded (a "?" to show), Parts − / +, Make the
   parts equal (the picked shape, when they are not). Behind the gear: Cut it another way, Snap | Free cut, Fraction
   labels Off | On, Rub out the shading. Show steps: count the parts, check each shape, then the shaded fraction. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, R2S, HELPBTN, size, fracHTML, esc } = TK.util;
  const FS = TK.FS;
  // the shared shape pick (TK.FS: bar, circle, square, triangle, hexagon) in this tool's names: a bar is a rectangle
  const SHP = [['rectangle', 'Rectangle'], ['square', 'Square'], ['circle', 'Circle'], ['triangle', 'Triangle'], ['hexagon', 'Hexagon']];
  const toKit = sh => (sh === 'rectangle' ? 'bar' : FS.norm(sh));
  const CY = 186, MAXN = 12, SNAP = 0.03;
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
  // the outline walked by its edge length (the shared shape kit, TK.FS.geo): at(t), and the fan's centre (a triangle's inside centre)
  function geo(sh, cx) {
    const pts = outline(sh, cx), G = FS.geo(pts, sh === 'triangle'), xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
    return { sh, pts, cum: G.cum, at: G.at, c: sh === 'triangle' ? G.c : [cx, CY], x0: Math.min(...xs), y0: Math.min(...ys), w: Math.max(...xs) - Math.min(...xs), h: Math.max(...ys) - Math.min(...ys) };
  }
  /* each shape's box: as wide as the shape (or its Equal? check), the check close under it, the view tight round them (no
     wide empty margins: the shape draws as big as the room allows) */
  function box(s) {
    const g = geo(s.sh, 0), bw = Math.max(g.w, 290) + 10, by = g.y0 + g.h + 48;
    return { bw, by, bar: Math.min(360, g.w), y0: g.y0 - 6, H: by + 86 + 4 - (g.y0 - 6) };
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
    return FS.fan(g, c, way.d ? [g.x0 + g.w / 2, g.y0 + g.h / 2] : g.c);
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
    key: 'partition', fluid: 'both', title: 'Equal parts', icon: '✂', place: 'split', kit: 'Fractions', headH: 0, winId: 'p-partition',
    winW: (ctx, AW) => Math.min(AW * 0.62, Math.max(720, 140 + ctx.s.P.length * 400)),
    init(cfg) {
      const bare = cfg.shape == null && cfg.parts == null && cfg.ways == null;
      // no shape in the set-up: the teacher's shape pick (shared by the fraction tools), else a rectangle
      const pk = cfg.shape == null && FS ? FS.pick(null) : null;
      const sh = cfg.shape == null && pk ? (pk === 'bar' ? 'rectangle' : pk) : shapeOf(cfg.shape), n = clamp(int(cfg.parts, 2), 2, MAXN), cut = String(cfg.cut || '').toLowerCase();
      const W = ways(sh, n, cut), nw = clamp(int(cfg.ways, 1), 1, Math.min(3, W.length)), uq = cfg.unequal === true || bare, sh0 = clamp(int(cfg.shade, 0), 0, n);
      const P = [];
      if (uq) P.push({ w: W[0].t === 'f' && W[0].d ? 1 : 0, uq: true });
      for (let i = 0; i < nw && P.length < 3; i++) P.push({ w: i, uq: false });
      const s = { sh, n, cut, P, free: cfg.free === true, lab: false, cur: 0, rev: cfg.hideParts ? {} : { n: true } };
      P.forEach((p, i) => { const g = geo(sh, this.cx(s, i)); p.c = cutsFor(g, W[p.w], n, p.uq); p.on = '1'.repeat(sh0) + '0'.repeat(this.nParts(s, p) - sh0); });
      return s;
    },
    // Show me: the shared fraction steps (TK.FracShow, tk/fracplan.js) on the shape on screen
    demo: ctx => (TK.FracShow ? TK.FracShow.demo(ctx) : null),
    fracShape: ctx => toKit(ctx.s.sh) || 'bar',
    fromProb(cfg) {
      const X = TK.FracShow; if (!X) return null; const c0 = X.src(cfg), p = X.now(cfg, 'partition'), t = p && p.tr && p.tr[0]; if (!t || t.d < 2 || t.d > MAXN || c0.unequal) return null;
      if (p.kind === 'shade') return +c0.shade ? Object.assign({}, c0, { parts: t.d, shade: 0, _c0: c0 }) : null;   // the children shade it
      return t.d === int(c0.parts, 2) ? null : Object.assign({}, c0, { parts: t.d, shade: t.n && t.n <= t.d ? t.n : 0, _c0: c0 });
    },
    fix(ctx) { const s = ctx.s; s.P.forEach(p => { const k = this.nParts(s, p); if (typeof p.on !== 'string' || p.on.length !== k) p.on = '0'.repeat(k); }); },
    cx: (s, i) => 4 + (i + 0.5) * box(s).bw,
    way(s, p) { const W = ways(s.sh, s.n, s.cut); return W[p.w % W.length]; },
    nParts(s, p) { const w = this.way(s, p); return w.t === 'g' ? w.a * w.b : s.n; },
    info(s, i) { const p = s.P[i], g = geo(s.sh, this.cx(s, i)), way = this.way(s, p), polys = partsOf(g, way, p.c, s.n), A = areas(polys); return { p, g, way, polys, A, eq: isEq(A) }; },
    // the parts are the stepper under the picture; the shaded fraction is the one reading (a "?" to show)
    read(ctx) {
      const s = ctx.s, I = this.info(s, clamp(s.cur, 0, s.P.length - 1)), k = [...I.p.on].filter(x => x === '1').length, n = I.polys.length;
      return [{ k: 'f', label: 'Shaded', val: I.eq ? `${k}/${n}` : `${k} of ${n} parts`, html: I.eq ? fracHTML(k, n) : `${k} of ${n} parts`, big: true }];
    },
    setN(ctx, v) { const s = ctx.s; s.n = v; s.P.forEach((p, i) => { const W = ways(s.sh, v, s.cut); p.w = p.w % W.length; if (p.uq && W[p.w].d) p.w = (p.w + 1) % W.length; p.c = cutsFor(geo(s.sh, this.cx(s, i)), W[p.w], v, p.uq); p.on = '0'.repeat(this.nParts(s, p)); Object.keys(s.col).forEach(id => { if (id.startsWith('p' + i + '_')) delete s.col[id]; }); }); },
    controls(ctx) {
      const s = ctx.s, i = clamp(s.cur, 0, s.P.length - 1), I = this.info(s, i), W = ways(s.sh, s.n, s.cut), nm = s.P.length > 1 ? ` (shape ${i + 1})` : '';
      return [
        { t: 'step', k: 'n', label: 'Parts', val: s.n, html: ctx.shown('n') ? String(s.n) : '?', min: 2, max: MAXN,
          inc: () => { if (s.n >= MAXN) return false; this.setN(ctx, s.n + 1); }, dec: () => { if (s.n <= 2) return false; this.setN(ctx, s.n - 1); } },
        { t: 'seg', k: 'shp', label: 'Shape', val: s.sh, opt: true, opts: SHP.concat(SHP.some(x => x[0] === s.sh) ? [] : [[s.sh, s.sh[0].toUpperCase() + s.sh.slice(1)]]), pick: v => { this.reshape(ctx, v); } },
        { t: 'btn', k: 'way', label: 'Cut it another way' + nm, html: 'Another way', ic: 'split', opt: true, dis: W.length < 2, why: 'This shape cuts only one way here', run: () => this.another(ctx, i) },
        { t: 'btn', k: 'equal', label: 'Make the parts equal' + nm, html: 'Make equal', ic: 'check', pri: !I.eq, opt: I.eq, dis: I.eq, why: 'The parts are already equal', run: () => this.makeEqual(ctx, i) },
        { t: 'seg', k: 'free', label: 'Cut lines', val: s.free ? 1 : 0, opt: true, opts: [[0, 'Snap to equal'], [1, 'Free cut']], pick: v => { s.free = !!+v; } },
        { t: 'seg', k: 'lab', label: 'Fraction labels', val: s.lab ? 1 : 0, opt: true, opts: [[0, 'Off'], [1, 'On']], pick: v => { s.lab = !!+v; } },
        { t: 'btn', k: 'rub', label: 'Rub out the shading', ic: 'eraser', opt: true, dis: s.P.every(p => !/1/.test(p.on)), why: 'Nothing is shaded', run: () => { s.P.forEach((p, j) => { p.on = p.on.replace(/1/g, '0'); Object.keys(s.col).forEach(id => { if (id.startsWith('p' + j + '_')) delete s.col[id]; }); }); } },
      ];
    },
    // what the model shows (tools_touch_test): the parts on show, each check on show, the shaded fraction on show
    shows(ctx) {
      const s = ctx.s, out = []; if (ctx.shown('n')) out.push(String(s.n));
      s.P.forEach((p, i) => { if (ctx.shown('q' + i)) out.push(this.info(s, i).eq ? 'Equal parts' : 'Not equal'); });
      if (ctx.shown('f')) { const r = this.read(ctx)[0]; out.push(r.val); }
      if (s.lab || s.all) s.P.forEach((p, i) => { const I = this.info(s, i); if (I.eq) out.push('1/' + I.polys.length); });
      return out;
    },
    // the number of parts, when it is the problem's answer (not a number it gives), is a "?" until shown
    hideAnswer(cfg, A) { if (cfg.parts != null && A.hit(Number(cfg.parts))) cfg.hideParts = true; return cfg; },
    // Show steps: count the parts (lit), check each shape (its Equal? lit), then the shaded parts one a step (lit) with the
    // fraction so far
    steps(ctx) {
      const s = ctx.s, i = clamp(s.cur, 0, s.P.length - 1), I0 = this.info(s, i);
      const out = [{ say: `Count the parts: ${s.n}`, hi: I0.polys.map((_, j) => `[data-part="p${i}_${j}"]`), run: S => { S.rev.n = true; } }];
      s.P.forEach((p, k) => { const I = this.info(s, k); out.push({ say: `${s.P.length > 1 ? `Shape ${k + 1}: ` : ''}${I.eq ? `the parts are the same size. Each part is 1/${I.polys.length}` : 'the parts are not the same size'}`, hi: `[data-q="q${k}"] > rect`, run: S => { S.cur = k; S.rev['q' + k] = true; } }); });
      const d = I0.polys.length, on = [...I0.p.on].map((x, j) => x === '1' ? j : -1).filter(j => j >= 0), c = on.length;
      if (c && I0.eq) {
        const per = Math.max(1, Math.ceil(c / Math.max(1, 10 - out.length)));
        for (let a = 0; a < c; a += per) {
          const b = Math.min(c, a + per), m = b - a, last = b === c;
          let say = a ? `${m}/${d}. ${a}/${d} + ${m}/${d} = ${b}/${d}` : `${m}/${d}`;
          if (last) say += `. ${c} of ${d} equal parts are shaded: ${c}/${d}`;
          out.push({ say, hi: on.slice(a, b).map(j => `[data-part="p${i}_${j}"]`), run: last ? S => { S.cur = i; S.rev.f = true; } : S => { S.cur = i; } });
        }
      }
      return out;
    },
    summary(ctx) { const s = ctx.s; return { shape: s.sh, n: s.n, free: s.free, pieces: s.P.map((p, i) => { const I = this.info(s, i); return { way: I.way.t + (I.way.d ? 'd' : ''), parts: I.polys.length, equal: I.eq, unequal: !!p.uq, on: p.on, areas: I.A.map(a => Math.round(a)) }; }), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (TK.FracShow && TK.FracShow.draw(ctx)) return;
      const { s, v } = ctx, B = box(s), BY = B.by, W = s.P.length * B.bw + 8, H = B.H, sel = ctx.sel || {};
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
        if (shown) { const tot = I.A.reduce((a, b) => a + b, 0); let x = cx - B.bar / 2;
          I.A.forEach((a, j) => { const w = B.bar * a / tot; g += `<rect class="pt-bar" x="${x}" y="${BY + 50}" width="${w}" height="36" style="fill:${s.col[`p${i}_${j}`] || (on[j] === '1' ? '#f6c17a' : '')}"/>`; x += w; }); }
        g += '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 ${B.y0} ${W} ${H}" xmlns="${NS}" role="img" aria-label="${esc(s.sh)} cut into ${s.n} parts">${g}</svg>`;
      size(ctx, W, H);
    },
    // ------------------------------------------------------------- moves
    shade(ctx, i, j, to) { const p = ctx.s.P[i], a = [...p.on]; a[j] = to == null ? (a[j] === '1' ? '0' : '1') : to ? '1' : '0'; if (a[j] === '0') delete ctx.s.col[`p${i}_${j}`]; p.on = a.join(''); },
    // a new shape from the gear: every copy cut again (equal, the first way), the shading rubbed out; the pick is kept for the other fraction tools
    reshape(ctx, sh) {
      const s = ctx.s; if (!sh || sh === s.sh) return false; s.sh = sh;
      s.P.forEach((p, i) => { const W = ways(sh, s.n, s.cut); p.w = p.w % W.length; if (p.uq && W[p.w].d) p.w = (p.w + 1) % W.length; p.c = cutsFor(geo(sh, this.cx(s, i)), W[p.w], s.n, p.uq); p.on = '0'.repeat(this.nParts(s, p)); });
      s.col = {}; const k = toKit(sh); if (k) FS.setPick(k, ctx);
    },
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
    // ------------------------------------------------------------- parts, taps
    parts: '[data-part], [data-cut], [data-q]',
    partLabel(ctx, el) { if (el.dataset.cut) return 'A cut line'; if (el.dataset.q) return 'Equal? Tap to check'; const [i, j] = el.dataset.part.slice(1).split('_'); return `Shape ${+i + 1}, part ${+j + 1}`; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-part]'); return c ? c.dataset.part : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const m = /^p(\d+)_(\d+)$/.exec(id); if (!m || !ctx.s.P[+m[1]] || +m[2] >= ctx.s.P[+m[1]].on.length) return; if (c) { ctx.s.col[id] = c; this.shade(ctx, +m[1], +m[2], true); ctx.s.col[id] = c; } else { delete ctx.s.col[id]; this.shade(ctx, +m[1], +m[2], false); } },
    // a tap acts at once (no pop-up): Equal? checks the shape (again: hides the check); a part is shaded (again: rubbed
    // out); a cut line picks its shape (its buttons under the picture)
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, q = el.closest && el.closest('[data-q]'), c = el.closest && el.closest('[data-cut]'), p = el.closest && el.closest('[data-part]');
      if (q) { const i = +q.dataset.q.slice(1), on = ctx.shown(q.dataset.q); return ctx.act(() => { s.cur = i; s.rev[q.dataset.q] = !on; if (on) s.all = false; }); }
      if (c) { const id = c.dataset.cut; s.cur = +id.split(':')[0]; ctx.sel = ctx.sel && ctx.sel.cut === id ? null : { cut: id }; return ctx.draw(); }
      if (p) { const [i, j] = p.dataset.part.slice(1).split('_').map(Number); return ctx.act(() => { s.cur = i; this.shade(ctx, i, j); ctx.sel = null; }); }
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
      { demo: 'tap', say: 'Tap Equal? under a shape to check the parts.', show: ctx => ({ tap: true, pts: [P2S(ctx, def.cx(ctx.s, 0), box(ctx.s).by)] }) },
      { demo: 'paint', say: 'Drag across parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0, 0), def.partC(ctx, 0, 1)] }) },
      { demo: 'tap', say: 'Tap a part to shade it. Tap it again to rub it out.', show: ctx => ({ tap: true, pts: [def.partC(ctx, 0, 0)] }) },
      { demo: 'step', say: 'Use Parts − and + under the picture to cut it into more or fewer parts.', show: ctx => ({ tap: true, pts: [TK.util.elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'The gear has Cut it another way: still equal parts.', show: ctx => ({ tap: true, pts: [TK.util.elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['"Are these parts equal? Are they quarters?" Any 4 pieces are not quarters: they must be the same size.',
      'Drag a cut line: the parts stop being equal. It snaps back to equal near the right place (Free cut, in the gear, turns this off).',
      'Cut it another way (in the gear): a diagonal cut still makes halves. The parts look different but are the same size.',
      'The bar under a checked shape shows the size of each part.'],
    coach: [
      { at: ctx => { const p = def.cutC(ctx, 0, 0); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Drag a cut line to move it.', side: 'below' },
      { at: ctx => R2S(ctx, def.cx(ctx.s, 0) - 145, box(ctx.s).by - 32, 290, 64), say: 'Tap Equal? to check the parts.', side: 'right' },
      HELPBTN],
    geo, ways, partsOf, isEq,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    partition: ['✂ Equal parts', c => TK.open('partition', c)],
  });
})();
