/* Kit tool: volume (a rectangular prism built from cubes, layer by layer). Key and set-up keys as before: { k: 'volume', l, w, h
   (1-10, "?" = find it), unit: 'cm³' | 'm³' | 'cubes', layers: true (build layer by layer: starts with 1 layer), built, volume,
   answer, answers }. On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag up on the cubes = build a layer, drag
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
  const def = {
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
      return { d, unk, built, layers, turn: 0, unit: st.unit == null || st.unit === '' ? 'cm³' : String(st.unit), rev };
    },
    // the edges are numbers on the picture and the layers a stepper: only the volume is a reading (a "?" to show)
    read(ctx) { const s = ctx.s; return [{ k: 'v', label: 'Volume', val: volTxt(s, s.d.l * s.d.w * s.d.h), big: true }]; },
    controls(ctx) {
      const s = ctx.s, full = s.built >= s.d.h;
      const dim = k => ({ t: 'step', k: 'd' + k, label: WORD[k][0].toUpperCase() + WORD[k].slice(1), val: s.d[k], html: ctx.shown(k) ? String(s.d[k]) : '?', min: 1, max: 10, opt: true,
        inc: () => this.setD(ctx, k, s.d[k] + 1), dec: () => this.setD(ctx, k, s.d[k] - 1) });
      return [
        // the layers built: a "?" while the height is hidden and every layer is built (it would give the height away)
        { t: 'step', k: 'y', label: 'Layers', val: s.built, html: !ctx.shown('h') && full ? '?' : String(s.built), min: 0, max: s.d.h, inc: () => this.build(ctx, 1), dec: () => this.build(ctx, -1) },
        { t: 'btn', k: 'turn', label: 'Turn it', ic: 'turn', run: () => { s.turn = (s.turn + 1) % 4; } },
        dim('l'), dim('w'), dim('h'),
        { t: 'seg', k: 'unit', label: 'Units', val: s.unit, opt: true, opts: [['cm³', 'cm³'], ['m³', 'm³'], ['cubes', 'cubes']], pick: v => { s.unit = v; } },
        { t: 'btn', k: 'all', label: 'Build it all', ic: 'fill', opt: true, dis: full, why: 'Every layer is built', run: () => { s.built = s.d.h; } },
      ];
    },
    // what the model shows (tools_touch_test): the edges on show, the layers built (when they do not give the height
    // away), the cubes in a layer and so far (the note), the volume (when shown)
    shows(ctx) {
      const s = ctx.s, out = [], V = s.d.l * s.d.w * s.d.h;
      KEYS.forEach(k => { if (ctx.shown(k)) out.push(linTxt(s, s.d[k]), String(s.d[k])); });
      if (ctx.shown('h') || s.built < s.d.h) out.push(String(s.built));
      if (def.note(ctx)) out.push(String(s.d.l * s.d.w), String(s.built * s.d.l * s.d.w));
      if (ctx.shown('v')) out.push(volTxt(s, V), String(V));
      return out;
    },
    // an edge that is the problem's answer becomes a "?" (worked out from the volume and the other two edges)
    hideAnswer(cfg, A) {
      const k = KEYS.find(x => !W4.isQ(cfg[x]) && Number.isFinite(num(cfg[x], NaN)) && A.hit(num(cfg[x])));
      if (k && !KEYS.some(x => W4.isQ(cfg[x]))) { const v = num(cfg[k]); cfg[k] = '?'; if (cfg.answers == null) cfg.answer = v; }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one layer built and lit a step with the cubes so far ("Layer 2: 12 more. 12 + 12 = 24"); the
    // last layer gives the volume
    steps(ctx) {
      const s = ctx.s, { l, w, h } = s.d, lw = l * w, V = lw * h, out = [];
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
    note(ctx) { const s = ctx.s, lw = s.d.l * s.d.w; if (!s.built || !ctx.shown('l') || !ctx.shown('w') || (!ctx.shown('h') && s.built >= s.d.h)) return ''; return `<span>${W2.plural(s.built, 'layer')} of ${lw}: ${W2.plural(s.built * lw, 'cube')} so far</span>`; },
    summary: ctx => { const s = ctx.s; return { l: s.d.l, w: s.d.w, h: s.d.h, built: s.built, turn: s.turn, volume: s.d.l * s.d.w * s.d.h, unit: s.unit, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, G = geo(s), { L, D, Hh, P } = G, sel = ctx.sel || {};
      const poly = (pts, fill) => `<polygon class="w4-cube" points="${P2(pts)}" style="fill:${fill}"/>`;
      const { W, H } = G;
      let g = `<rect class="w4-mat" data-bg="1" x="4" y="4" width="${W - 8}" height="${H - 8}" rx="22"/>`;
      if (s.built < Hh) {
        const e = [[[0, s.built, D], [0, Hh, D]], [[L, s.built, D], [L, Hh, D]], [[L, s.built, 0], [L, Hh, 0]], [[0, Hh, 0], [L, Hh, 0]], [[L, Hh, 0], [L, Hh, D]], [[L, Hh, D], [0, Hh, D]], [[0, Hh, D], [0, Hh, 0]]];
        if (!s.built) e.push([[0, 0, D], [L, 0, D]], [[L, 0, D], [L, 0, 0]]);
        e.forEach(q => { const a = P(...q[0]), b = P(...q[1]); g += `<line class="w4-dash" x1="${r1(a[0])}" y1="${r1(a[1])}" x2="${r1(b[0])}" y2="${r1(b[1])}"/>`; });
      }
      for (let y = 0; y < s.built; y++) {
        const col = s.col['y' + y] || (s.layers ? LAYER[y % LAYER.length] : LAYER[0]), cubes = [];
        for (let i = 0; i < L; i++) for (let j = 0; j < D; j++) cubes.push([i, j]);
        cubes.sort((a, b) => (a[0] + a[1]) - (b[0] + b[1]));
        g += `<g data-layer="${y}" class="${sel.layer === y ? 'w4-lsel' : ''}">`;
        cubes.forEach(([i, j]) => {
          if (y === s.built - 1) g += poly([P(i, y + 1, j), P(i + 1, y + 1, j), P(i + 1, y + 1, j + 1), P(i, y + 1, j + 1)], tint(col, 1.12));
          if (i === L - 1) g += poly([P(i + 1, y, j), P(i + 1, y + 1, j), P(i + 1, y + 1, j + 1), P(i + 1, y, j + 1)], tint(col, 0.78));
          if (j === D - 1) g += poly([P(i, y, j + 1), P(i + 1, y, j + 1), P(i + 1, y + 1, j + 1), P(i, y + 1, j + 1)], tint(col, 0.93));
        });
        g += '</g>';
      }
      const lab = (k, x, y) => { const on = ctx.shown(k), t = on ? linTxt(s, s.d[k]) : '?';
        return `<g data-edge="${k}"><rect class="w2-hit" x="${x - 64}" y="${y - 30}" width="128" height="78" rx="12"/>${W2.qbox(x, y, Math.max(76, t.length * 18 + 28), 50, k, on, t, 30)}${W4.txt(x, y + 40, WORD[k], 22, 'w4-lab')}</g>`; };
      g += lab(G.kx, ...G.labs[0]) + lab(G.kz, ...G.labs[1]) + lab('h', ...G.labs[2]);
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
        return ctx.toast(`Layer ${y + 1}: ${s.d.l} × ${s.d.w} = ${s.d.l * s.d.w} cubes`);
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
  TK.define(def);
})();
