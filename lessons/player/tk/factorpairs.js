/* Kit tool: factor pairs. Key and set-up keys as before: { k: 'factorpairs', n: 12 }. The pairs are ? cards; the array under them
   shows n dots in rows. Gestures: drag the array's corner up or down = try another number of rows (equal rows find a pair and
   show it); tap a ? card to show the pair (and build it); tap a shown card -> bubble (build as an array, turn it, hide it, colour);
   tap the array -> bubble (1 more row, 1 less row, turn it, colour). Header: the number · how many pairs (? until shown) · rows. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 900, CWD = 196, CHT = 64, PER = 4, MAXN = 400;
  const pairs = n => { const out = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) out.push([a, n / a]); return out; };
  const cols = s => Math.ceil(s.n / s.rows);
  const AY = s => 70 + Math.ceil(pairs(s.n).length / PER) * 78 + 10;
  const sp = s => { const c = cols(s); return Math.min(44, 820 / Math.max(1, c), 330 / Math.max(1, s.rows)); };
  const showArr = s => s.rows > 0 && cols(s) <= 60 && s.rows <= 60;
  const def = {
    key: 'factorpairs', title: 'Factor pairs', icon: '✖', place: 'tab', kit: 'Table', headH: 0, winId: 'p-factorpairs',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) { const n = clamp(int(cfg.n, 12), 1, MAXN); return { n, rows: 1, rev: { n: true, r: true } }; },
    read(ctx) { const s = ctx.s; return [{ k: 'n', label: 'Number', val: String(s.n) }, { k: 'r', label: 'Rows', val: String(s.rows), small: true }, { k: 'k', label: 'Factor pairs', val: String(pairs(s.n).length), big: true }]; },
    edit: {
      n: ctx => ({ title: `The number (1 to ${MAXN})`, value: '', ok: v => { if (!(v >= 1 && v <= MAXN && Number.isInteger(v))) return false; const s = ctx.s; s.n = v; s.rows = 1; s.rev = { n: true, r: true }; s.col = {}; } }),
      r: ctx => ({ title: `How many rows? (1 to ${Math.min(60, ctx.s.n)})`, value: '', ok: v => { if (!(v >= 1 && v <= Math.min(60, ctx.s.n) && Number.isInteger(v))) return false; def.setRows(ctx, v); } }),
    },
    note(ctx) { const s = ctx.s, c = cols(s); if (!showArr(s)) return ''; return s.n % s.rows === 0 ? `<span class="w2-big">${s.rows} ${s.rows === 1 ? 'row' : 'rows'} of ${c} = ${s.n}</span>` : `<span>${s.rows} rows: not equal rows (${s.n % s.rows} left over)</span>`; },
    summary: ctx => { const s = ctx.s, ps = pairs(s.n); return { n: s.n, rows: s.rows, pairs: ps.map(p => p.join('x')), shown: ps.map((p, i) => ctx.shown('p' + i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    setRows(ctx, r) {
      const s = ctx.s; s.rows = clamp(Math.round(r), 1, Math.min(60, s.n));
      if (s.n % s.rows === 0) { const a = Math.min(s.rows, s.n / s.rows), i = pairs(s.n).findIndex(p => p[0] === a); if (i >= 0) s.rev['p' + i] = true; }
    },
    draw(ctx) {
      const { s, v } = ctx, ps = pairs(s.n), sel = ctx.sel || {}, per = Math.min(ps.length, PER);
      let g = W4.txt(W / 2, 32, 'Factor pairs of ' + s.n, 32);
      ps.forEach((p, i) => {
        const x = W / 2 + ((i % per) - (per - 1) / 2) * (CWD + 14), y = 70 + Math.floor(i / per) * 78, on = ctx.shown('p' + i), c = s.col['p' + i];
        g += `<g data-pair="${i}"><rect class="w4-card${on ? '' : ' q'}${sel.pair === i ? ' hi' : ''}" x="${x - CWD / 2}" y="${y}" width="${CWD}" height="${CHT}" rx="14"${c ? ` style="fill:${c}"` : ''}/>` +
          W4.txt(x, y + CHT / 2 + 1, on ? `${p[0]} × ${p[1]}` : '? × ?', 30, on ? 'w4-tok' : 'w4-tq') + '</g>';
      });
      let H = AY(s) + 20;
      if (showArr(s)) {
        const r = s.rows, c = cols(s), d = sp(s), ox = (W - c * d) / 2, oy = AY(s), col = s.col.a, eq = s.n % r === 0;
        g += `<g data-arr="1"><rect class="w4-arr${sel.arr ? ' hi' : ''}${eq ? ' eq' : ''}" x="${ox - 10}" y="${oy - 10}" width="${c * d + 20}" height="${r * d + 20}" rx="12"/>`;
        for (let k = 0; k < s.n; k++) { const i = Math.floor(k / c), j = k % c; g += `<circle class="w4-dot" cx="${ox + j * d + d / 2}" cy="${oy + i * d + d / 2}" r="${d * 0.36}"${col ? ` style="fill:${col}"` : ''}/>`; }
        g += '</g>';
        const hx = ox + c * d + 10, hy = oy + r * d + 10;
        g += `<g data-handle="1"><circle class="w4-grip" cx="${hx}" cy="${hy}" r="20"/><path class="w4-gripm" d="M${hx - 8} ${hy - 3} L${hx} ${hy + 6} L${hx + 8} ${hy - 3}"/></g>`;
        H = hy + 40;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Factor pairs of ${s.n}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-pair], [data-arr], [data-handle]',
    partLabel: (ctx, el) => el.dataset.pair != null ? 'Pair ' + (+el.dataset.pair + 1) : el.dataset.arr ? 'The array' : 'The corner: drag for more rows',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-pair], .wyt [data-arr]'); return c ? (c.dataset.arr ? 'a' : 'p' + c.dataset.pair) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'a' && !(/^p\d+$/.test(id) && +id.slice(1) < pairs(ctx.s.n).length)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    pairActs(ctx, i) {
      const s = ctx.s, p = pairs(s.n)[i]; ctx.sel = { pair: i };
      return { title: `${p[0]} × ${p[1]} = ${s.n}`, acts: [
        { id: 'build', ic: 'split', label: 'Build as an array', hint: `${p[0]} rows of ${p[1]}`, pri: true, dis: s.rows === p[0], why: 'The array shows it now', run: () => { s.rows = p[0]; } },
        { id: 'turn', ic: 'reset', label: 'Turn it', hint: `${p[1]} rows of ${p[0]}`, dis: p[0] === p[1] || p[1] > 60, why: p[0] === p[1] ? 'A square looks the same' : 'Too many rows', run: () => { s.rows = s.rows === p[1] ? p[0] : p[1]; } },
        { id: 'hide', ic: 'eyeoff', label: 'Hide it', hint: 'It shows ? × ? again', run: () => { s.rev['p' + i] = false; s.all = false; } },
        W2.colAct(() => s.col['p' + i] || null, c => this.setCol(ctx, 'p' + i, c), 'Colour this pair')] };
    },
    arrActs(ctx) {
      const s = ctx.s; ctx.sel = { arr: true };
      return { title: `${s.rows} ${s.rows === 1 ? 'row' : 'rows'}`, acts: [
        { id: 'more', ic: 'plus', label: '1 more row', hint: 'Or drag the corner down', pri: true, dis: s.rows >= Math.min(60, s.n), why: 'Every dot has its own row', run: () => this.setRows(ctx, s.rows + 1) },
        { id: 'less', ic: 'minus', label: '1 less row', hint: 'Or drag the corner up', dis: s.rows <= 1, why: 'One row is the least', run: () => this.setRows(ctx, s.rows - 1) },
        { id: 'turn', ic: 'reset', label: 'Turn it', hint: 'Rows become columns', dis: s.n % s.rows !== 0 || s.n / s.rows > 60, why: 'Only equal rows turn', run: () => { s.rows = s.n / s.rows; } },
        W2.colAct(() => s.col.a || null, c => this.setCol(ctx, 'a', c), 'Colour the array')] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const p = el.closest && el.closest('[data-pair]'), a = el.closest && el.closest('[data-arr], [data-handle]');
      if (p) { const i = +p.dataset.pair; if (!ctx.shown('p' + i)) return ctx.act(() => { s.rev['p' + i] = true; s.rows = pairs(s.n)[i][0]; }); ctx.sel = { pair: i }; ctx.draw(); return ctx.bubble(at, () => this.pairActs(ctx, i)); }
      if (a) { ctx.sel = { arr: true }; ctx.draw(); return ctx.bubble(at, () => this.arrActs(ctx)); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        // rows follow the finger in screen px from where the drag started (the picture grows while it moves)
        grab: el => { const h = el.closest && el.closest('[data-handle]'); if (!h) return null; const r = h.getBoundingClientRect(), a = ctx.toScreen(0, 0), b = ctx.toScreen(0, sp(ctx.s)); return { y0: r.top + r.height / 2, px: Math.max(8, b[1] - a[1]), r0: ctx.s.rows }; },
        over: (ref, p, e) => { const s = ctx.s; if (!ref.saved) { ctx.save(); ref.saved = true; } const r = clamp(ref.r0 + Math.round((e.clientY - ref.y0) / ref.px), 1, Math.min(60, s.n)); if (r !== s.rows) { this.setRows(ctx, r); ctx.draw(); } return { text: s.n % s.rows === 0 ? `${s.rows} rows of ${s.n / s.rows}` : `${s.rows} rows: ${s.n % s.rows} left over`, go: s.n % s.rows === 0 }; },
        drop: (ref, p, e) => { const s = ctx.s; if (!ref.saved) ctx.save(); this.setRows(ctx, clamp(ref.r0 + Math.round((e.clientY - ref.y0) / ref.px), 1, Math.min(60, s.n))); ctx.draw(); },
        noRing: () => true,
      });
    },
    pairC(ctx, i) { const ps = pairs(ctx.s.n), per = Math.min(ps.length, PER); i = Math.min(i, ps.length - 1); return P2S(ctx, W / 2 + ((i % per) - (per - 1) / 2) * (CWD + 14), 70 + Math.floor(i / per) * 78 + CHT / 2); },
    gripC(ctx, dr = 0) { const s = ctx.s, d = sp(s), c = cols(s); return P2S(ctx, (W - c * d) / 2 + c * d + 10, AY(s) + (s.rows + dr) * d + 10); },
    help: [
      { demo: 'drag', say: 'Drag the corner down for more rows. Equal rows make a pair.', show: ctx => ({ pts: [def.gripC(ctx), def.gripC(ctx, 1)] }) },
      { demo: 'tap', say: 'Tap a ? card to show a pair and build it.', show: ctx => ({ tap: true, pts: [def.pairC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap the array for 1 more row, 1 less row or turn it.', show: ctx => { const s = ctx.s, d = sp(s); return { tap: true, pts: [P2S(ctx, W / 2, AY(s) + d / 2)] }; } },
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
    pairs,
  };
  TK.define(def);
})();
