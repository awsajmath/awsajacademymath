/* Kit tool: factor pairs. Key and set-up keys as before: { k: 'factorpairs', n: 12 }. The pairs are ? cards; the array under them
   shows n dots in rows. On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the array's corner up or down = try
   another number of rows (equal rows find a pair and show it); tap a ? card = show the pair and build it as an array; tap a
   shown card = build it (when it is built: hide it again, ? × ?); tap the array = turn it (equal rows) or 1 more row.
   Under the picture: Rows − / + and how many factor pairs (a "?" to show). Behind the gear: Number − / +, Turn it,
   Show every pair, Hide every pair. Show steps: each pair as an array (rows of columns), then how many pairs. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W4 = window.AwsajW4; if (!TK || !W1 || !W4) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const CWD = 196, CHT = 64, PER = 4, MAXN = 400, TOP = 12, PAD = 20;
  const pairs = n => { const out = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) out.push([a, n / a]); return out; };
  const cols = s => Math.ceil(s.n / s.rows);
  const maxR = s => Math.min(60, s.n);
  const AY = s => TOP + Math.ceil(pairs(s.n).length / PER) * 78 + 24;
  const sp = s => { const c = cols(s); return Math.min(76, 640 / Math.max(1, c), 440 / Math.max(1, s.rows)); };
  const showArr = s => s.rows > 0 && cols(s) <= 60 && s.rows <= 60;
  // the drawing is as wide as the cards or the array (and its corner handle), no wider: the picture fills the tool
  const Wd = s => { const per = Math.min(pairs(s.n).length, PER), cw = per * (CWD + 14) - 14, aw = showArr(s) ? cols(s) * sp(s) + 20 + 52 : 0; return Math.max(420, cw, aw) + PAD * 2; };
  const def = {
    key: 'factorpairs', title: 'Factor pairs', icon: '✖', place: 'tab', kit: 'Table', headH: 0, winId: 'p-factorpairs',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) { const n = clamp(int(cfg.n, 12), 1, MAXN); return { n, rows: 1, rev: { n: true, r: true } }; },
    // the number and the rows are the steppers under the picture: only how many pairs is a reading (a "?" to show)
    read(ctx) { return [{ k: 'k', label: 'Factor pairs', val: String(pairs(ctx.s.n).length), big: true }]; },
    controls(ctx) {
      const s = ctx.s, eq = s.n % s.rows === 0, ps = pairs(s.n);
      return [
        { t: 'step', k: 'n', label: 'Number', val: s.n, opt: true, min: 1, max: MAXN, inc: () => this.setN(ctx, s.n + 1), dec: () => this.setN(ctx, s.n - 1) },
        { t: 'step', k: 'r', label: 'Rows', val: s.rows, min: 1, max: maxR(s), inc: () => this.stepRows(ctx, 1), dec: () => this.stepRows(ctx, -1) },
        { t: 'btn', k: 'turn', label: 'Turn it', ic: 'turn', opt: true, dis: !eq || s.n / s.rows > 60 || s.rows * s.rows === s.n, why: !eq ? 'Only equal rows turn' : s.rows * s.rows === s.n ? 'A square looks the same' : 'Too many rows', run: () => { s.rows = s.n / s.rows; } },
        { t: 'btn', k: 'all', label: 'Show every pair', ic: 'eye', opt: true, dis: ps.every((_, i) => s.rev['p' + i]), why: 'Every pair shows', run: () => { ps.forEach((_, i) => { s.rev['p' + i] = true; }); } },
        { t: 'btn', k: 'none', label: 'Hide every pair', ic: 'eyeoff', opt: true, dis: !ps.some((_, i) => s.rev['p' + i]), why: 'Every pair is ? × ?', run: () => { ps.forEach((_, i) => { s.rev['p' + i] = false; }); s.all = false; } },
      ];
    },
    setN(ctx, v) {
      const s = ctx.s; if (v < 1 || v > MAXN) { ctx.toast(v < 1 ? 'The number is at least 1' : `The number is at most ${MAXN}`); return false; }
      s.n = v; s.rows = 1; s.rev = { n: true, r: true }; s.col = {}; s.all = false;
    },
    stepRows(ctx, d) {
      const s = ctx.s, r = s.rows + d;
      if (r < 1) { ctx.toast('One row is the least'); return false; }
      if (r > maxR(s)) { ctx.toast('Every dot has its own row'); return false; }
      this.setRows(ctx, r);
    },
    note(ctx) { const s = ctx.s, c = cols(s); if (!showArr(s)) return ''; return s.n % s.rows === 0 ? `<span class="w2-big">${s.rows} ${s.rows === 1 ? 'row' : 'rows'} of ${c} = ${s.n}</span>` : `<span>${s.rows} rows: not equal rows (${s.n % s.rows} left over)</span>`; },
    // what the model shows (tools_touch_test): the number, the rows (and their columns when equal), the pairs on show, how many pairs (when shown)
    shows(ctx) {
      const s = ctx.s, out = [String(s.n), String(s.rows)];
      if (showArr(s) && s.n % s.rows === 0) out.push(String(s.n / s.rows));
      pairs(s.n).forEach((p, i) => { if (ctx.shown('p' + i)) out.push(`${p[0]} × ${p[1]}`, String(p[0]), String(p[1])); });
      if (ctx.shown('k')) out.push(String(pairs(s.n).length));
      return out;
    },
    // Show steps: each pair built as an array (a few at a time when there are many), then how many pairs
    steps(ctx) {
      const s = ctx.s, ps = pairs(s.n), per = Math.ceil(ps.length / 8), out = [];
      for (let i = 0; i < ps.length; i += per) {
        const grp = ps.slice(i, i + per), last = grp[grp.length - 1];
        out.push({ say: grp.map(p => `${p[0]} ${p[0] === 1 ? 'row' : 'rows'} of ${p[1]}: ${p[0]} × ${p[1]} = ${s.n}`).join('. '), run: S => { grp.forEach((p, j) => { S.rev['p' + (i + j)] = true; }); S.rows = last[0]; } });
      }
      out.push({ say: `${s.n} has ${ps.length} factor ${ps.length === 1 ? 'pair' : 'pairs'}`, run: S => { S.rev.k = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s, ps = pairs(s.n); return { n: s.n, rows: s.rows, pairs: ps.map(p => p.join('x')), shown: ps.map((p, i) => ctx.shown('p' + i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    setRows(ctx, r) {
      const s = ctx.s; s.rows = clamp(Math.round(r), 1, maxR(s));
      if (s.n % s.rows === 0) { const a = Math.min(s.rows, s.n / s.rows), i = pairs(s.n).findIndex(p => p[0] === a); if (i >= 0) s.rev['p' + i] = true; }
    },
    cardX(s, i) { const per = Math.min(pairs(s.n).length, PER); return Wd(s) / 2 + ((i % per) - (per - 1) / 2) * (CWD + 14); },
    cardY: i => TOP + Math.floor(i / PER) * 78,
    draw(ctx) {
      const { s, v } = ctx, ps = pairs(s.n), sel = ctx.sel || {}, W = Wd(s);
      let g = '';
      ps.forEach((p, i) => {
        const x = this.cardX(s, i), y = this.cardY(i), on = ctx.shown('p' + i), c = s.col['p' + i];
        g += `<g data-pair="${i}"><rect class="w4-card${on ? '' : ' q'}${sel.pair === i ? ' hi' : ''}" x="${x - CWD / 2}" y="${y}" width="${CWD}" height="${CHT}" rx="14"${c ? ` style="fill:${c}"` : ''}/>` +
          W4.txt(x, y + CHT / 2 + 1, on ? `${p[0]} × ${p[1]}` : '? × ?', 30, on ? 'w4-tok' : 'w4-tq') + '</g>';
      });
      let H = AY(s) + 20;
      if (showArr(s)) {
        const r = s.rows, c = cols(s), d = sp(s), ox = (W - 52 - c * d) / 2, oy = AY(s), col = s.col.a, eq = s.n % r === 0;
        g += `<g data-arr="1"><rect class="w4-arr${sel.arr ? ' hi' : ''}${eq ? ' eq' : ''}" x="${ox - 10}" y="${oy - 10}" width="${c * d + 20}" height="${r * d + 20}" rx="12"/>`;
        for (let k = 0; k < s.n; k++) { const i = Math.floor(k / c), j = k % c; g += `<circle class="w4-dot" cx="${ox + j * d + d / 2}" cy="${oy + i * d + d / 2}" r="${d * 0.4}"${col ? ` style="fill:${col}"` : ''}/>`; }
        g += '</g>';
        const hx = ox + c * d + 10, hy = oy + r * d + 10;
        g += `<g data-handle="1"><circle class="w4-grip" cx="${hx}" cy="${hy}" r="22"/><path class="w4-gripm" d="M${hx - 8} ${hy - 3} L${hx} ${hy + 6} L${hx + 8} ${hy - 3}"/></g>`;
        H = hy + 36;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Factor pairs of ${s.n}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-pair], [data-arr], [data-handle]',
    partLabel: (ctx, el) => el.dataset.pair != null ? 'Pair ' + (+el.dataset.pair + 1) : el.dataset.arr ? 'The array' : 'The corner: drag for more rows',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-pair], .wyt [data-arr]'); return c ? (c.dataset.arr ? 'a' : 'p' + c.dataset.pair) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'a' && !(/^p\d+$/.test(id) && +id.slice(1) < pairs(ctx.s.n).length)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a ? card shows its pair and builds it; a shown card builds it (built: hides it);
    // the array turns (equal rows) or takes 1 more row
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const p = el.closest && el.closest('[data-pair]'), a = el.closest && el.closest('[data-arr], [data-handle]');
      if (p) {
        const i = +p.dataset.pair, pr = pairs(s.n)[i];
        if (!ctx.shown('p' + i)) return ctx.act(() => { s.rev['p' + i] = true; s.rows = pr[0]; });
        if (s.rows !== pr[0] && s.rows !== pr[1]) return ctx.act(() => { s.rows = pr[0]; });
        return ctx.act(() => { s.rev['p' + i] = false; s.all = false; });
      }
      if (a) {
        if (s.n % s.rows === 0 && s.rows * s.rows !== s.n && s.n / s.rows <= 60) { ctx.act(() => { s.rows = s.n / s.rows; }); return ctx.toast(`${s.rows} rows of ${s.n / s.rows}: turned, the same pair`); }
        if (s.rows >= maxR(s)) return ctx.toast('Every dot has its own row');
        return ctx.act(() => this.setRows(ctx, s.rows + 1));
      }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        // rows follow the finger in screen px from where the drag started (the picture grows while it moves)
        grab: el => { const h = el.closest && el.closest('[data-handle]'); if (!h) return null; const r = h.getBoundingClientRect(), a = ctx.toScreen(0, 0), b = ctx.toScreen(0, sp(ctx.s)); return { y0: r.top + r.height / 2, px: Math.max(8, b[1] - a[1]), r0: ctx.s.rows }; },
        over: (ref, p, e) => { const s = ctx.s; if (!ref.saved) { ctx.save(); ref.saved = true; } const r = clamp(ref.r0 + Math.round((e.clientY - ref.y0) / ref.px), 1, maxR(s)); if (r !== s.rows) { this.setRows(ctx, r); ctx.draw(); } return { text: s.n % s.rows === 0 ? `${s.rows} rows of ${s.n / s.rows}` : `${s.rows} rows: ${s.n % s.rows} left over`, go: s.n % s.rows === 0 }; },
        drop: (ref, p, e) => { const s = ctx.s; if (!ref.saved) ctx.save(); this.setRows(ctx, clamp(ref.r0 + Math.round((e.clientY - ref.y0) / ref.px), 1, maxR(s))); ctx.draw(); },
        noRing: () => true,
      });
    },
    pairC(ctx, i) { const s = ctx.s, ps = pairs(s.n); i = Math.min(i, ps.length - 1); return P2S(ctx, this.cardX(s, i), this.cardY(i) + CHT / 2); },
    gripC(ctx, dr = 0) { const s = ctx.s, d = sp(s), c = cols(s); return P2S(ctx, (Wd(s) - 52 - c * d) / 2 + c * d + 10, AY(s) + (s.rows + dr) * d + 10); },
    help: [
      { demo: 'drag', say: 'Drag the corner down for more rows. Equal rows make a pair.', show: ctx => ({ pts: [def.gripC(ctx), def.gripC(ctx, 1)] }) },
      { demo: 'step', say: 'Use Rows − and + under the picture for 1 less or 1 more row.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap a ? card to show a pair and build it.', show: ctx => ({ tap: true, pts: [def.pairC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap the array to turn it: rows become columns.', show: ctx => { const s = ctx.s, d = sp(s); return { tap: true, pts: [P2S(ctx, Wd(s) / 2 - 26, AY(s) + d / 2)] }; } },
      { demo: 'field', say: 'How many pairs? Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="k"]')] }) },
    ],
    tips: ['Start with 1 row and add rows one at a time: which numbers of rows are equal rows?',
      'A pair and its turn (3 × 4 and 4 × 3) are the same pair: the cards show each pair once.',
      'A square number has a pair with the same factor twice (5 × 5).',
      'Prime numbers have only one pair: 1 × the number.'],
    coach: [
      { at: ctx => { const p = def.gripC(ctx); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the corner down for more rows.', side: 'right' },
      { at: ctx => { const p = def.pairC(ctx, 0); return p && { left: p[0] - 98, top: p[1] - 32, right: p[0] + 98, bottom: p[1] + 32, width: 196, height: 64 }; }, say: 'Tap a ? card to show a pair.', side: 'below' },
      HELPBTN],
    pairs, R2S,
  };
  TK.define(def);
})();
