/* Kit tool: grid (Grid paper) and its preset areatiles (Area tiles). Keys and set-up keys as before:
   { k: 'grid', cols, rows, split, label }, { k: 'areatiles', cols, rows } (w, h are read as cols, rows; 6 × 4 when not given).
   split shades the first `split` columns (old). With no size, `grid` is still the whole-slide grid paper on / off (player.js).
   Gestures: paint (drag across squares shades them; from a shaded square it unshades); drag the round corner grip to make the
   grid bigger or smaller; tap a square -> bubble (shade / unshade, shade a rectangle to here, colour, clear). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const P = 16;
  const Q = s => clamp(Math.floor(Math.min(64, 1300 / s.C, 760 / s.R)), 24, 64);
  const key = (r, c) => r + '_' + c;
  const N = s => Object.keys(s.on).length;
  function geo(s) { const q = Q(s); return { q, W: s.C * q + 2 * P + 30, H: s.R * q + 2 * P + 30, at: (r, c) => [P + c * q, P + r * q] }; }
  const def = {
    key: 'grid', aliases: ['areatiles'], title: 'Grid paper', icon: '▦', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-grid',
    titleFor: k => k === 'areatiles' ? 'Area tiles' : 'Grid paper',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(600, geo(ctx.s).W * 0.9 + 60)),
    init(cfg) {
      const tiles = cfg.k === 'areatiles', C = clamp(int(cfg.cols != null ? cfg.cols : cfg.w, tiles ? 6 : 10), 1, 40), R = clamp(int(cfg.rows != null ? cfg.rows : cfg.h, tiles ? 4 : 10), 1, 30);
      const sp = clamp(int(cfg.split, 0), 0, C), on = {};
      if (sp && sp < C) for (let r = 0; r < R; r++) for (let c = 0; c < sp; c++) on[key(r, c)] = 1;
      return { C, R, on, style: 'sq', tiles, rev: { c: true, r: true, s: true } };
    },
    fix(ctx) { const s = ctx.s; s.on = s.on || {}; },
    read(ctx) {
      const s = ctx.s;
      return [{ k: 'c', label: 'Columns', val: String(s.C) }, { k: 'r', label: 'Rows', val: String(s.R) }, { k: 's', label: 'Shaded', val: String(N(s)), small: true },
        { k: 'a', label: s.tiles ? 'Area (squares)' : 'Squares', val: String(s.C * s.R), big: true }];
    },
    edit: {
      c: ctx => ({ title: 'How many columns? (1 to 40)', value: ctx.s.C, ok: v => Number.isInteger(v) && v >= 1 && v <= 40 ? def.resize(ctx.s, v, ctx.s.R) : false }),
      r: ctx => ({ title: 'How many rows? (1 to 30)', value: ctx.s.R, ok: v => Number.isInteger(v) && v >= 1 && v <= 30 ? def.resize(ctx.s, ctx.s.C, v) : false }),
    },
    resize(s, C, R) { s.C = C; s.R = R; [s.on, s.col].forEach(o => Object.keys(o).forEach(k => { const [r, c] = k.split('_').map(Number); if (r >= R || c >= C) delete o[k]; })); },
    extras(ctx) {
      return `<div class="wy-seg" role="group" aria-label="Paper">` + [['sq', 'Squares'], ['dots', 'Dots']].map(([m, l]) => `<button type="button" data-style="${m}" aria-pressed="${ctx.s.style === m}" title="${l}" aria-label="${l}">${l}</button>`).join('') + '</div>';
    },
    headClick(ctx, b) { if (b.dataset.style) ctx.act(() => { if (ctx.s.style === b.dataset.style) return false; ctx.s.style = b.dataset.style; }); },
    note(ctx) { const s = ctx.s, n = N(s); return n && ctx.shown('a') ? `<span class="w2-big">${n} of ${s.C * s.R} squares shaded</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { cols: s.C, rows: s.R, shaded: N(s), style: s.style, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), q = G.q, sel = ctx.sel || {}, dots = s.style === 'dots';
      let g = '';
      for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) {
        const [x, y] = G.at(r, c), k = key(r, c), cc = s.col[k];
        g += `<rect class="gp-c${s.on[k] ? ' on' : ''}${dots ? ' dots' : ''}${sel.k === k ? ' hi' : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"${cc ? ` style="fill:${cc}"` : ''}/>`;
      }
      if (dots) for (let r = 0; r <= s.R; r++) for (let c = 0; c <= s.C; c++) { const [x, y] = G.at(r, c); g += `<circle class="gp-dot" cx="${x}" cy="${y}" r="${Math.max(3, q * 0.08)}"/>`; }
      else g += `<rect class="gp-edge" x="${P}" y="${P}" width="${s.C * q}" height="${s.R * q}"/>`;
      const [gx, gy] = G.at(s.R, s.C);
      g += `<g data-grip="1"><circle class="gp-grip" cx="${gx}" cy="${gy}" r="16"/><rect class="w2-hit" x="${gx - 28}" y="${gy - 28}" width="56" height="56" rx="28"/></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Grid ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    setOn(s, k, val) { if (val) s.on[k] = 1; else { delete s.on[k]; delete s.col[k]; } },
    parts: '[data-r]',
    partLabel: (ctx, el) => `Row ${+el.dataset.r + 1}, column ${+el.dataset.c + 1}`,
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-r]'); return c ? 'q' + key(c.dataset.r, c.dataset.c) : null; },
    getCol: (ctx, id) => ctx.s.col[id.slice(1)] || null,
    setCol(ctx, id, c) { const k = id.slice(1), [r, cc] = k.split('_').map(Number); if (!(r < ctx.s.R && cc < ctx.s.C)) return; if (c) { ctx.s.col[k] = c; ctx.s.on[k] = 1; } else delete ctx.s.col[k]; },
    acts(ctx, r, c) {
      const s = ctx.s, k = key(r, c); ctx.sel = { k }; const on = !!s.on[k];
      return { title: `Row ${r + 1}, column ${c + 1}`, acts: [
        { id: 'tog', ic: on ? 'minus' : 'fill', label: on ? 'Unshade it' : 'Shade it', hint: on ? 'Or drag from a shaded square' : 'Or drag across squares', pri: true, run: () => this.setOn(s, k, !on) },
        { id: 'rect', ic: 'split', label: `Shade ${c + 1} × ${r + 1}`, hint: 'A rectangle from the top left to here', run: () => { for (let i = 0; i <= r; i++) for (let j = 0; j <= c; j++) this.setOn(s, key(i, j), 1); } },
        W2.colAct(() => s.col[k] || null, x => this.setCol(ctx, 'q' + k, x), 'Colour this square'),
        { id: 'clr', ic: 'trash', label: 'Clear the shading', hint: 'Takes the shading off every square', dis: !N(s), why: 'Nothing is shaded', close: true, run: () => { s.on = {}; s.col = {}; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const q = el.closest && el.closest('[data-r]');
      if (q) { const r = +q.dataset.r, c = +q.dataset.c; ctx.sel = { k: key(r, c) }; ctx.draw(); return ctx.bubble(at, () => this.acts(ctx, r, c)); }
      if (el.closest && el.closest('[data-grip]')) ctx.toast('Drag the round grip to make the grid bigger or smaller');
    },
    sizeAt(ctx, p) { const s = ctx.s, q = Q(s); return [clamp(Math.round((p[0] - P) / q), 1, 40), clamp(Math.round((p[1] - P) / q), 1, 30)]; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-grip]')) ? { grip: true } : null,
        over: (ref, p) => { const [c, r] = this.sizeAt(ctx, p); return { text: `${c} × ${r}`, go: true }; },
        drop: (ref, p) => { const [c, r] = this.sizeAt(ctx, p); if (c === ctx.s.C && r === ctx.s.R) return ctx.draw(); ctx.act(() => this.resize(ctx.s, c, r)); },
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-r]'); if (!u) return; const k = key(u.dataset.r, u.dataset.c), s = ctx.s;
          if (first) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = s.on[k] ? 0 : 1; }
          if (g.seen.has(k)) return; g.seen.add(k); this.setOn(s, k, g.val); ctx.draw();
        },
        noRing: () => true,
      });
    },
    cellC(ctx, r, c) { const G = geo(ctx.s), [x, y] = G.at(r, c); return P2S(ctx, x + G.q / 2, y + G.q / 2); },
    gripC(ctx) { const G = geo(ctx.s), [x, y] = G.at(ctx.s.R, ctx.s.C); return P2S(ctx, x, y); },
    help: [
      { demo: 'paint', say: 'Drag across the squares to shade them.', show: ctx => ({ pts: [def.cellC(ctx, 0, 0), def.cellC(ctx, 0, Math.min(3, ctx.s.C - 1))] }) },
      { demo: 'tap', say: 'Tap a square to shade it, shade a rectangle or colour it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(1, ctx.s.R - 1), Math.min(2, ctx.s.C - 1))] }) },
      { demo: 'drag', say: 'Drag the round grip to make the grid bigger or smaller.', show: ctx => { const a = def.gripC(ctx); return { pts: [a, a && [a[0] + 60, a[1] + 40]] }; } },
      { demo: 'field', say: 'Tap the ? to see how many squares.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="a"]')] }) },
    ],
    tips: ['Ask "How many squares? How did you count them?" before showing the area; rows of the same size lead to multiplication.',
      'Tap a square and "Shade 4 × 3" to build a rectangle at once, then colour one row to show the rows.',
      'Dots turns the squares into dot paper for drawing shapes with the pen (✎).',
      'Columns and Rows at the top change the size; so does the round grip.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0, 0); return R2S(ctx, x, y, G.q * Math.min(3, ctx.s.C), G.q); }, say: 'Drag across squares to shade them.', side: 'below' },
      { at: ctx => { const a = def.gripC(ctx); return a && { left: a[0] - 20, top: a[1] - 20, right: a[0] + 20, bottom: a[1] + 20, width: 40, height: 40 }; }, say: 'Drag the grip to change the size.', side: 'below' },
      HELPBTN],
    geo,
  };
  TK.define(def);
})();
