/* Kit tool: volume (a cuboid built from cubes, layer by layer). Key and set-up keys as before: { k: 'volume', l, w, h (1-10, "?" =
   find it), unit: 'cm³' | 'm³' | 'cubes', layers: true (build layer by layer: starts with 1 layer), built, volume, answer, answers }.
   Gestures: drag up on the cuboid = build a layer, drag down = take one off; drag sideways = turn it; tap a layer -> bubble
   (build up to here, take off the top layer, count this layer, colour); tap an edge's number -> bubble (1 more, 1 less, hide).
   Header: length · width · height · volume (? until shown) · cubes so far. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, num, NS, P2S, elC, HELPBTN, size, fmt } = TK.util;
  const W = 900, H = 470, KEYS = ['l', 'w', 'h'], WORD = { l: 'length', w: 'width', h: 'height' }, DEF = { l: 4, w: 3, h: 2 };
  const LAYER = ['#5b9be6', '#f2a541', '#58b368', '#e5677a', '#9b7fd4', '#4fb8c4', '#e8c547', '#c98b5a', '#7a8aa0', '#d07ad0'];
  const tint = (hex, k) => { const n = parseInt(hex.slice(1), 16), f = c => clamp(Math.round(c * k), 0, 255); return '#' + [f(n >> 16), f((n >> 8) & 255), f(n & 255)].map(x => x.toString(16).padStart(2, '0')).join(''); };
  const vu = s => /³$/.test(s.unit) ? { lin: s.unit.replace(/³$/, ''), vol: s.unit } : { lin: '', vol: s.unit };
  const volTxt = (s, n) => vu(s).vol === 'cubes' ? W2.plural(n, 'cube') : fmt(n) + ' ' + vu(s).vol;
  const linTxt = (s, n) => vu(s).lin ? n + ' ' + vu(s).lin : String(n);
  // the drawing's geometry for the current turn: P(x, y, z) -> screen
  function geo(s) {
    const tw = s.turn % 2, L = tw ? s.d.w : s.d.l, D = tw ? s.d.l : s.d.w, Hh = s.d.h, c30 = 0.866;
    const k = Math.min(52, (W - 190) / ((L + D) * c30), (H - 110) / (Hh + (L + D) * 0.5));
    const bw = (L + D) * c30 * k, bh = Hh * k + (L + D) * 0.5 * k, ox = (W - bw) / 2 + D * c30 * k + 10, oy = (H - bh) / 2 + Hh * k - 10;
    return { L, D, Hh, k, kx: tw ? 'w' : 'l', kz: tw ? 'l' : 'w', P: (x, y, z) => [ox + (x - z) * c30 * k, oy + (x + z) * 0.5 * k - y * k] };
  }
  const r1 = v => Math.round(v * 10) / 10;
  const P2 = pts => pts.map(p => r1(p[0]) + ',' + r1(p[1])).join(' ');
  const def = {
    key: 'volume', title: 'Volume', icon: '📦', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-volume',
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
    read(ctx) {
      const s = ctx.s, V = s.d.l * s.d.w * s.d.h;
      return KEYS.map(k => ({ k, label: WORD[k][0].toUpperCase() + WORD[k].slice(1), val: linTxt(s, s.d[k]) })).concat([{ k: 'v', label: 'Volume', val: volTxt(s, V), big: true }, { k: 'n', label: 'Cubes so far', val: String(s.d.l * s.d.w * s.built), small: true }]);
    },
    edit: Object.assign({}, ...KEYS.map(k => ({ [k]: ctx => ({ title: `The ${WORD[k]} (1 to 10)`, value: '', ok: v => def.setD(ctx, k, v) }) }))),
    setD(ctx, k, v) {
      const s = ctx.s; if (!(v >= 1 && v <= 10 && Number.isInteger(v))) return false;
      const full = s.built === s.d.h; s.d[k] = v; delete s.unk[k]; s.rev[k] = true; s.rev.v = false;
      if (k === 'h') s.built = full && !s.layers ? v : Math.min(s.built, v);
    },
    note(ctx) { const s = ctx.s, lw = s.d.l * s.d.w; return `<span>${s.built} of ${W2.plural(s.d.h, 'layer')} built · one layer: ${ctx.shown('v') ? lw + ' cubes' : '?'}</span>`; },
    summary: ctx => { const s = ctx.s; return { l: s.d.l, w: s.d.w, h: s.d.h, built: s.built, turn: s.turn, volume: s.d.l * s.d.w * s.d.h, unit: s.unit, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), { L, D, Hh, P } = G, sel = ctx.sel || {};
      const poly = (pts, fill) => `<polygon class="w4-cube" points="${P2(pts)}" style="fill:${fill}"/>`;
      let g = `<rect class="w4-mat" data-bg="1" x="6" y="6" width="${W - 12}" height="${H - 12}" rx="22"/>`;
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
        return `<g data-edge="${k}"><rect class="w2-hit" x="${x - 60}" y="${y - 30}" width="120" height="72" rx="12"/>${W2.qbox(x, y, Math.max(70, t.length * 16 + 26), 44, k, on, t, 26)}${W4.txt(x, y + 34, WORD[k], 18, 'w4-lab')}</g>`; };
      const a = P(0, 0, D), b = P(L, 0, D), c = P(L, 0, 0), t = P(0, Hh, D);
      g += lab(G.kx, (a[0] + b[0]) / 2 - 24, (a[1] + b[1]) / 2 + 38) + lab(G.kz, (b[0] + c[0]) / 2 + 42, (b[1] + c[1]) / 2 + 34) + lab('h', a[0] - 70, (a[1] + t[1]) / 2 - 10);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="A rectangular prism of cubes">${g}</svg>`;
      size(ctx, W, H);
    },
    build(ctx, d) { const s = ctx.s, b = s.built + d; if (b < 0) { ctx.toast('No layers to take off'); return false; } if (b > s.d.h) { ctx.toast('Every layer is built'); return false; } s.built = b; },
    parts: '[data-layer], [data-edge], [data-bg]',
    partLabel: (ctx, el) => el.dataset.layer != null ? 'Layer ' + (+el.dataset.layer + 1) : el.dataset.edge ? 'The ' + WORD[el.dataset.edge] : 'The rectangular prism',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-layer]'); return c ? 'y' + c.dataset.layer : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const y = +id.slice(1); if (id[0] !== 'y' || !(y >= 0 && y < 10)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    layerActs(ctx, y) {
      const s = ctx.s, lw = s.d.l * s.d.w; ctx.sel = { layer: y };
      return { title: `Layer ${y + 1} of ${s.d.h}`, acts: [
        { id: 'count', ic: 'check', label: 'Count this layer', hint: 'Length × width cubes', pri: true, run: () => { ctx.toast(`${s.d.l} × ${s.d.w} = ${lw} cubes in a layer`); return false; } },
        { id: 'top', ic: 'minus', label: 'Take off the top layer', hint: 'Or drag the prism down', dis: !s.built, why: 'No layers to take off', run: () => this.build(ctx, -1) },
        { id: 'add', ic: 'plus', label: 'Build a layer', hint: 'Or drag the prism up', dis: s.built >= s.d.h, why: 'Every layer is built', run: () => this.build(ctx, 1) },
        W2.colAct(() => s.col['y' + y] || null, c => this.setCol(ctx, 'y' + y, c), 'Color this layer')] };
    },
    edgeActs(ctx, k) {
      const s = ctx.s, on = ctx.shown(k);
      return { title: 'The ' + WORD[k] + (on ? ': ' + linTxt(s, s.d[k]) : ''), acts: [
        { id: 'more', ic: 'plus', label: '1 more', hint: 'A longer ' + WORD[k], pri: true, dis: s.d[k] >= 10, why: 'Up to 10', run: () => this.setD(ctx, k, s.d[k] + 1) },
        { id: 'less', ic: 'minus', label: '1 less', hint: 'A shorter ' + WORD[k], dis: s.d[k] <= 1, why: 'At least 1', run: () => this.setD(ctx, k, s.d[k] - 1) },
        { id: 'hide', ic: on ? 'eyeoff' : 'eye', label: on ? 'Hide it' : 'Show it', hint: 'It shows ? until shown', run: () => { s.rev[k] = !on; if (on) s.all = false; } }] };
    },
    bgActs(ctx) {
      const s = ctx.s;
      return { title: `${s.d.l} × ${s.d.w} × ${s.d.h}`, acts: [
        { id: 'turn', ic: 'reset', label: 'Turn it', hint: 'Or drag it sideways', pri: true, run: () => { s.turn = (s.turn + 1) % 4; } },
        { id: 'all', ic: 'fill', label: 'Build it all', hint: 'Every layer', dis: s.built >= s.d.h, why: 'Every layer is built', run: () => { s.built = s.d.h; } },
        { id: 'none', ic: 'trash', label: 'Take every layer off', hint: 'Start from the base', dis: !s.built, why: 'No layers to take off', run: () => { s.built = 0; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const l = el.closest && el.closest('[data-layer]'), e = el.closest && el.closest('[data-edge]'), b = el.closest && el.closest('[data-bg]');
      if (e) { const k = e.dataset.edge; if (!ctx.shown(k)) return ctx.act(() => { s.rev[k] = true; }); return ctx.bubble(at, () => this.edgeActs(ctx, k)); }
      if (l) { const y = +l.dataset.layer; ctx.sel = { layer: y }; ctx.draw(); return ctx.bubble(at, () => this.layerActs(ctx, y)); }
      if (b) return ctx.bubble(at, () => this.bgActs(ctx));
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
      { demo: 'drag', say: 'Drag sideways to turn it.', show: ctx => { const p = def.topC(ctx); return { pts: [p, [p[0] + 140, p[1]]] }; } },
      { demo: 'tap', say: 'Tap a layer to count it or color it.', show: ctx => ({ tap: true, pts: [def.topC(ctx)] }) },
      { demo: 'tap', say: 'Tap a number on an edge to make it longer or shorter.', show: ctx => ({ tap: true, pts: [def.edgeC(ctx, 'h')] }) },
      { demo: 'field', say: 'Work out the volume. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="v"]')] }) },
    ],
    tips: ['Build layer by layer: "How many cubes in one layer? How many layers?" Volume = cubes in a layer × layers.',
      'Then connect it to length × width × height.',
      'Turn it: the volume does not change.',
      'A ? edge (from the problem) is found from the volume and the other two edges.'],
    coach: [
      { at: ctx => { const p = def.topC(ctx); return p && { left: p[0] - 60, top: p[1] - 50, right: p[0] + 60, bottom: p[1] + 50, width: 120, height: 100 }; }, say: 'Drag up on the cubes to build a layer.', side: 'right' },
      { at: ctx => { const p = def.edgeC(ctx, 'h'); return p && { left: p[0] - 40, top: p[1] - 30, right: p[0] + 40, bottom: p[1] + 30, width: 80, height: 60 }; }, say: 'Tap a number to change the prism.', side: 'right' },
      HELPBTN],
    geo,
  };
  TK.define(def);
})();
