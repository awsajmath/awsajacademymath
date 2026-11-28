/* Kit tool: patternblocks (Pattern blocks; key tangram = the same tool with the 7 tangram pieces). Set-up keys as before:
   { k: 'patternblocks', pieces: ['triangle', 'square'] (or { k, rot }), set: 'blocks' | 'tangram', outline: 'hexagon' |
   'triangle' | 'square' | 'rectangle' (a shape to fill), big: true (a bigger outline) }.
   Gestures: drag a block from the tray onto the mat; drag a block to move it (a corner snaps to a near corner); drag the white
   circle above the picked block to turn it; tap a block -> bubble (turn, flip or copy, colour, take away); tap a block in the
   tray -> bubble (add one, take them all away). Header: how many blocks; the outline to fill. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900, H = 600, PAL = 150, S60 = 64, h3 = Math.sqrt(3) / 2;
  const T2 = () => window.AwsajTools2 || {};
  const lib = s => (s.set === 'tangram' ? T2().TANGRAM : T2().BLOCKS) || {};
  const regPoly = (n, sd) => { const R0 = sd / (2 * Math.sin(Math.PI / n)); return Array.from({ length: n }, (_, i) => [R0 * Math.cos(i * 2 * Math.PI / n), R0 * Math.sin(i * 2 * Math.PI / n)]); };
  const cent = p => { const n = p.length, mx = p.reduce((a, q) => a + q[0], 0) / n, my = p.reduce((a, q) => a + q[1], 0) / n; return p.map(q => [q[0] - mx, q[1] - my]); };
  const ptsOf = (s, p) => { const a = p.rot * Math.PI / 180, c = Math.cos(a), sn = Math.sin(a); return (lib(s)[p.k] || { pts: [] }).pts.map(([x, y]) => { x = p.flip ? -x : x; return [p.x + x * c - y * sn, p.y + x * sn + y * c]; }); };
  const P = pts => pts.map(q => q[0].toFixed(1) + ',' + q[1].toFixed(1)).join(' ');
  const inside = (pt, pts) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if ((yi > pt[1]) !== (yj > pt[1]) && pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi) + xi) c = !c; } return c; };
  const nameOf = k => k.replace(/ 2$/, '');
  const def = {
    key: 'patternblocks', aliases: ['tangram'], title: 'Pattern blocks', icon: '⬢', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-patternblocks',
    winW: (ctx, AW) => Math.min(AW * 0.6, 880),
    init(cfg, ctx) {
      const s = { set: cfg.set === 'tangram' || (ctx.key === 'tangram' && cfg.set !== 'blocks') ? 'tangram' : 'blocks', outline: ['hexagon', 'triangle', 'square', 'rectangle'].includes(cfg.outline) ? cfg.outline : '', big: !!cfg.big, pc: [], nid: 0, rev: { n: true } };
      const L = lib(s), tg = s.set === 'tangram', TP = [[130, 120], [400, 120], [590, 150], [90, 420], [240, 420], [390, 420], [590, 430]];
      (Array.isArray(cfg.pieces) ? cfg.pieces : tg ? Object.keys(L) : []).forEach((p, i) => { const k = typeof p === 'string' ? p : p && p.k; if (!L[k]) return; s.pc.push({ id: s.nid++, k, x: tg ? PAL + (TP[i] || [200, 300])[0] : PAL + 120 + (i % 5) * 140, y: tg ? (TP[i] || [200, 300])[1] : 140 + Math.floor(i / 5) * 150, rot: (p && p.rot) || 0, flip: false }); });
      return s;
    },
    read: ctx => [{ k: 'n', label: ctx.s.set === 'tangram' ? 'Pieces' : 'Blocks used', val: String(ctx.s.pc.length) }],
    settings: { out: ctx => ({ title: 'A shape to fill', value: ctx.s.outline, choice: [['', 'none'], ['hexagon', 'hexagon'], ['triangle', 'big triangle'], ['square', 'square'], ['rectangle', 'rectangle']], ok: v => { ctx.s.outline = v; } }) },
    extras: ctx => W3.seg('Set', [['blocks', 'Blocks'], ['tangram', 'Tangram']], ctx.s.set, 'data-set') + `<span class="wy-set small">Fill <button type="button" data-f="out" aria-label="A shape to fill">${esc(ctx.s.outline || 'none')}</button></span>`,
    headClick(ctx, b) { const v = b.dataset.set; if (v && v !== ctx.s.set) ctx.act(() => { Object.assign(ctx.s, this.init({ set: v, outline: ctx.s.outline }, ctx)); ctx.s.col = {}; }); },
    summary: ctx => { const s = ctx.s, n = {}; s.pc.forEach(p => { n[nameOf(p.k)] = (n[nameOf(p.k)] || 0) + 1; }); return { set: s.set, outline: s.outline, count: s.pc.length, kinds: n, pieces: s.pc.map(p => ({ k: p.k, x: Math.round(p.x), y: Math.round(p.y), rot: p.rot, flip: p.flip })), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    outlinePts(s) {
      const o = s.outline; if (!o) return null; const cx = PAL + (W - PAL) / 2, cy = H / 2, k = s.big ? 2 : 1;
      if (o === 'hexagon') return regPoly(6, S60 * k).map(([x, y]) => [cx + x, cy + y]);
      if (o === 'triangle') return cent([[0, 0], [2 * k * S60, 0], [k * S60, -2 * k * h3 * S60]]).map(([x, y]) => [cx + x, cy + y]);
      if (o === 'square') { const q = s.set === 'tangram' ? 260 : 2 * S60; return [[cx - q / 2, cy - q / 2], [cx + q / 2, cy - q / 2], [cx + q / 2, cy + q / 2], [cx - q / 2, cy + q / 2]]; }
      return [[cx - 2 * S60, cy - S60 / 2], [cx + 2 * S60, cy - S60 / 2], [cx + 2 * S60, cy + S60 / 2], [cx - 2 * S60, cy + S60 / 2]];
    },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, L = lib(s), keys = Object.keys(L), sc = s.set === 'tangram' ? 0.34 : 0.62, dy = (H - 20) / keys.length;
      let g = `<rect class="pb-tray" x="0" y="0" width="${PAL}" height="${H}"/>`;
      keys.forEach((k, i) => { const pts = L[k].pts.map(([x, y]) => [PAL / 2 + x * sc, 10 + dy * (i + 0.5) + y * sc]); g += `<g data-tray="${esc(k)}"><rect class="w3-hit${sel.tray === k ? ' sel' : ''}" x="4" y="${10 + dy * i}" width="${PAL - 8}" height="${dy}" rx="10"/><polygon class="pb-b" points="${P(pts)}" style="fill:${s.col['t' + k] || L[k].fill}"/></g>`; });
      const op = this.outlinePts(s); if (op) g += `<polygon class="pb-out" points="${P(op)}"/>`;
      s.pc.forEach((p, i) => { g += `<g data-pc="${i}"><polygon class="pb-b${sel.pc === i ? ' hi' : ''}" points="${P(ptsOf(s, p))}" style="fill:${s.col['b' + p.id] || s.col['t' + p.k] || (L[p.k] || {}).fill}"/></g>`; });
      if (sel.pc != null && s.pc[sel.pc]) { const p = s.pc[sel.pc], top = Math.min(...ptsOf(s, p).map(q => q[1])); g += `<g data-turn="${sel.pc}"><line class="pb-tl" x1="${p.x}" y1="${p.y}" x2="${p.x}" y2="${Math.max(24, top - 34)}"/><circle class="w3-hit" cx="${p.x}" cy="${Math.max(24, top - 34)}" r="30"/><circle class="w3-grip" cx="${p.x}" cy="${Math.max(24, top - 34)}" r="16"/></g>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.set === 'tangram' ? 'Tangram' : 'Pattern blocks'}">${g}</svg>`;
      size(ctx, W, H);
    },
    snap(s, i) {
      const p = s.pc[i], mine = ptsOf(s, p), others = [].concat(...s.pc.map((q, j) => j === i ? [] : ptsOf(s, q)), this.outlinePts(s) || []);
      let best = null, bd = 18; mine.forEach(a => others.forEach(o => { const d = Math.hypot(a[0] - o[0], a[1] - o[1]); if (d < bd) { bd = d; best = [o[0] - a[0], o[1] - a[1]]; } }));
      if (best) { p.x += best[0]; p.y += best[1]; }
    },
    turn(s, i, d) { const p = s.pc[i]; p.rot = ((p.rot + d) % 360 + 360) % 360; this.snap(s, i); },
    add(ctx, k) { const s = ctx.s; if (s.pc.length >= 40) { ctx.toast('Up to 40 blocks'); return false; } s.pc.push({ id: s.nid++, k, x: PAL + 160 + (s.pc.length % 4) * 150, y: 120 + (Math.floor(s.pc.length / 4) % 3) * 160, rot: 0, flip: false }); this.snap(s, s.pc.length - 1); return s.pc.length - 1; },
    parts: '[data-pc], [data-tray]',
    partLabel: (ctx, el) => el.dataset.pc != null ? 'A ' + nameOf(ctx.s.pc[+el.dataset.pc].k) : 'A ' + nameOf(el.dataset.tray) + ' in the tray',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-pc]'); if (g && ctx.s.pc[+g.dataset.pc]) return 'b' + ctx.s.pc[+g.dataset.pc].id; const t = el.closest && el.closest('.wyt [data-tray]'); return t ? 't' + t.dataset.tray : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(b\d+|t[a-z 2]+)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    pcActs(ctx, i) {
      const s = ctx.s, p = s.pc[i], st = s.set === 'tangram' ? 45 : 30, id = 'b' + p.id; ctx.sel = { pc: i };
      return { title: 'A ' + nameOf(p.k), acts: [
        { id: 'turn', ic: 'fwd', label: `Turn it ${st}°`, hint: 'Or drag the white circle above it', pri: true, run: () => this.turn(s, i, st) },
        s.set === 'tangram' ? { id: 'flip', ic: 'next', label: 'Flip it over', hint: 'A mirror image', run: () => { p.flip = !p.flip; this.snap(s, i); } }
          : { id: 'copy', ic: 'plus', label: 'Copy it', hint: 'Another one just like it', dis: s.pc.length >= 40, why: 'Up to 40 blocks', run: () => { s.pc.push(Object.assign({}, p, { id: s.nid++, x: p.x + 40, y: p.y + 40 })); if (s.col[id]) s.col['b' + (s.nid - 1)] = s.col[id]; ctx.sel = { pc: s.pc.length - 1 }; } },
        W3.colAct(() => s.col[id] || null, c => this.setCol(ctx, id, c), 'Colour this block'),
        { id: 'take', ic: 'trash', label: 'Take it away', hint: 'Or drag it back to the tray', close: true, run: () => { s.pc.splice(i, 1); delete s.col[id]; ctx.sel = null; } }] };
    },
    trayActs(ctx, k) {
      const s = ctx.s, n = s.pc.filter(p => p.k === k).length; ctx.sel = { tray: k };
      return { title: 'A ' + nameOf(k), acts: [
        { id: 'add', ic: 'plus', label: 'Add one', hint: 'Or drag it onto the mat', pri: true, dis: s.set === 'tangram' && n > 0, why: 'A tangram has one of each', run: () => this.add(ctx, k) },
        { id: 'none', ic: 'trash', label: 'Take them all away', hint: 'Every ' + nameOf(k) + ' on the mat', dis: !n, why: 'There are none on the mat', run: () => { s.pc = s.pc.filter(p => p.k !== k); } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const pc = el.closest && el.closest('[data-pc]'), tr = el.closest && el.closest('[data-tray]');
      if (pc) { const i = +pc.dataset.pc; ctx.sel = { pc: i }; ctx.draw(); return ctx.bubble(at, () => this.pcActs(ctx, i)); }
      if (tr) { const k = tr.dataset.tray; ctx.sel = { tray: k }; ctx.draw(); return ctx.bubble(at, () => this.trayActs(ctx, k)); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => {
          const s = ctx.s, t = el.closest && el.closest('[data-turn]'); if (t) return { turn: +t.dataset.turn };
          const tr = el.closest && el.closest('[data-tray]'); if (tr) return { k: tr.dataset.tray };
          const g = el.closest && el.closest('[data-pc]'); if (g) { const i = +g.dataset.pc; return { i, dx: p[0] - s.pc[i].x, dy: p[1] - s.pc[i].y }; }
          return null;
        },
        move: (ref, p) => {
          const s = ctx.s;
          if (ref.turn != null) { const q = s.pc[ref.turn], st = s.set === 'tangram' ? 45 : 30, a = Math.atan2(p[0] - q.x, q.y - p[1]) * 180 / Math.PI; q.rot = ((Math.round(a / st) * st) % 360 + 360) % 360; ctx.sel = { pc: ref.turn }; return; }
          if (ref.k != null && ref.i == null) { if (s.set === 'tangram' && s.pc.some(q => q.k === ref.k)) { ref.i = s.pc.findIndex(q => q.k === ref.k); } else { ref.i = this.add(ctx, ref.k); if (ref.i === false) { ref.i = null; return; } } ref.dx = 0; ref.dy = 0; }
          if (ref.i == null) return;
          const q = s.pc[ref.i]; q.x = clamp(p[0] - ref.dx, 10, W - 10); q.y = clamp(p[1] - ref.dy, 10, H - 10); ctx.sel = { pc: ref.i };
        },
        end: (ref, p) => {
          const s = ctx.s;
          if (ref.turn != null) { this.snap(s, ref.turn); return; }
          if (ref.i == null) return;
          if (p[0] < PAL) { const [q] = s.pc.splice(ref.i, 1); delete s.col['b' + q.id]; ctx.sel = null; return; }
          this.snap(s, ref.i); ctx.sel = { pc: ref.i };
        },
      });
    },
    trayC(ctx, k) { const s = ctx.s, keys = Object.keys(lib(s)), i = Math.max(0, keys.indexOf(k)), dy = (H - 20) / keys.length; return P2S(ctx, PAL / 2, 10 + dy * (i + 0.5)); },
    pcC(ctx, i) { const p = ctx.s.pc[i]; return p ? P2S(ctx, p.x, p.y) : P2S(ctx, 500, 300); },
    help: [
      { demo: 'drag', say: 'Drag a block from the tray onto the mat.', show: ctx => ({ pts: [def.trayC(ctx, Object.keys(lib(ctx.s))[0]), P2S(ctx, 450, 300)] }) },
      { demo: 'drag', say: 'Drag a block to move it. Corners snap together.', show: ctx => ({ pts: [def.pcC(ctx, 0), P2S(ctx, 600, 260)] }) },
      { demo: 'tap', say: 'Tap a block to turn, copy, colour or take it away.', show: ctx => ({ tap: true, pts: [def.pcC(ctx, ctx.s.pc.length - 1)] }) },
      { demo: 'tap', say: 'Tap Fill at the top to get a shape to fill.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-f="out"]')] }) },
    ],
    tips: ['Fill the hexagon in different ways: 2 trapezoids, 3 rhombuses, 6 triangles. "How many triangles make a hexagon?"',
      'Tangram: make the square, then a picture; turn and flip pieces from their bubble.',
      'Drag a block back onto the tray to take it away.'],
    coach: [{ at: ctx => { const p = def.trayC(ctx, Object.keys(lib(ctx.s))[0]); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Drag a block onto the mat.', side: 'right' }, HELPBTN],
  };
  TK.define(def);
})();
