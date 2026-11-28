/* Kit tool: rekenrek (Rekenrek). Key and set-up keys as before: { k: 'rekenrek', beads: 20 | 100 (2 or 10 rows of 10),
   show: 40 (beads on the left, filling rows from the top) }.
   Gestures: tap a bead = slide it and every bead before it to the left (or back to the right) - the real rekenrek move;
   drag along a row = slide as many as you like; tap the row's handle (left end) -> bubble (slide 5, clear the row, colour).
   Header: how many on the left (the answer, ? until shown); 20 | 100 beads. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 960, X0 = 110, X1 = 900;
  const geo = s => { const big = s.rows.length > 2, r = big ? 18 : 30, D = 2 * r + 2, rh = big ? 46 : 84; return { r, D, rh, H: 30 + s.rows.length * rh }; };
  const bx = (G, j, c) => j < c ? X0 + G.r + j * G.D + (j >= 5 ? 10 : 0) : X1 - G.r - (9 - j) * G.D - (j < 5 ? 10 : 0);
  const fill = (nr, n) => Array.from({ length: nr }, (_, i) => clamp(n - i * 10, 0, 10));
  const total = s => s.rows.reduce((a, b) => a + b, 0);
  const def = {
    key: 'rekenrek', title: 'Rekenrek', icon: '🧮', place: 'band', kit: 'Counting', headH: 0, winId: 'p-rekenrek',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) { const nr = num(cfg.beads) >= 100 ? 10 : 2; return { rows: fill(nr, clamp(Math.round(num(cfg.show)) || 0, 0, nr * 10)) }; },
    read: ctx => [{ k: 'n', label: 'Beads on the left', val: String(total(ctx.s)), big: true }],
    edit: { n: ctx => ({ title: `How many on the left? (0 to ${ctx.s.rows.length * 10})`, value: '', ok: v => v >= 0 && v <= ctx.s.rows.length * 10 ? void (ctx.s.rows = fill(ctx.s.rows.length, Math.round(v))) : false }) },
    extras: ctx => W3.seg('Beads', [['20', '20'], ['100', '100']], ctx.s.rows.length > 2 ? '100' : '20', 'data-b'),
    headClick(ctx, b) { const n = b.dataset.b; if (n && (n === '100') !== (ctx.s.rows.length > 2)) ctx.act(() => { ctx.s.rows = fill(n === '100' ? 10 : 2, Math.min(total(ctx.s), n === '100' ? 100 : 20)); ctx.s.col = {}; }); },
    summary: ctx => ({ rows: ctx.s.rows.slice(), total: total(ctx.s), beads: ctx.s.rows.length * 10, coloured: Object.keys(ctx.s.col).length, ink: ctx.s.ink.length }),
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {};
      let g = `<rect class="rk-frame" x="${X0 - 60}" y="6" width="${X1 - X0 + 90}" height="${G.H - 12}" rx="14"/>`;
      s.rows.forEach((c, i) => {
        const y = 15 + i * G.rh + G.rh / 2, col = s.col['r' + i];
        g += `<line class="rk-rail" x1="${X0 - 40}" y1="${y}" x2="${X1 + 20}" y2="${y}"/>`;
        g += `<g data-row="${i}"><rect class="w3-hit${sel.row === i ? ' sel' : ''}" x="${X0 - 58}" y="${y - G.rh / 2 + 2}" width="52" height="${G.rh - 4}" rx="10"/><text class="w3-mut" x="${X0 - 32}" y="${y + 1}" font-size="${Math.min(24, G.rh * 0.5)}" text-anchor="middle" dominant-baseline="middle">${c}</text></g>`;
        for (let j = 0; j < 10; j++) g += `<circle class="rk-b ${j < 5 ? 'r' : 'w'}" data-bead="${i}:${j}" cx="${bx(G, j, c)}" cy="${y}" r="${G.r}"${j < 5 && col ? ` style="fill:${col}"` : ''}/>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rekenrek, ${total(s)} on the left">${g}</svg>`;
      size(ctx, W, G.H);
    },
    parts: '[data-row]',
    partLabel: (ctx, el) => el.dataset.row != null ? `Row ${+el.dataset.row + 1}: ${ctx.s.rows[+el.dataset.row]} on the left` : 'Bead ' + (+el.dataset.bead.split(':')[1] + 1),
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-row], .wyt [data-bead]'); if (!g) return null; return 'r' + (g.dataset.row != null ? g.dataset.row : g.dataset.bead.split(':')[0]); },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^r\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    slide(ctx, i, j) { const s = ctx.s; s.rows[i] = j >= s.rows[i] ? j + 1 : j; },
    rowActs(ctx, i) {
      const s = ctx.s, c = s.rows[i]; ctx.sel = { row: i };
      return { title: `Row ${i + 1}: ${c} on the left`, acts: [
        { id: 'five', ic: 'next', label: c === 5 ? 'Slide all 10' : 'Slide 5', hint: 'The red beads together. Or tap the 5th bead', pri: true, run: () => { s.rows[i] = c === 5 ? 10 : 5; } },
        { id: 'clear', ic: 'minus', label: 'Clear the row', hint: 'All the beads go back to the right', dis: !c, why: 'The row is clear', run: () => { s.rows[i] = 0; } },
        W3.colAct(() => s.col['r' + i] || null, col => this.setCol(ctx, 'r' + i, col), 'Colour the first 5 beads')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const b = el.closest && el.closest('[data-bead]'), r = el.closest && el.closest('[data-row]');
      if (b) { const [i, j] = b.dataset.bead.split(':').map(Number); ctx.act(() => this.slide(ctx, i, j)); return; }   // tapActs: the bead slides (nothing lost: tap again)
      if (r) { const i = +r.dataset.row; ctx.sel = { row: i }; ctx.draw(); ctx.bubble(at, () => this.rowActs(ctx, i)); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const b = el.closest && el.closest('[data-bead]'); return b ? { i: +b.dataset.bead.split(':')[0] } : null; },
        move: (ref, p) => { const G = geo(ctx.s); let n = 0; for (let j = 0; j < 10; j++) if (p[0] > X0 + G.r + j * G.D + (j >= 5 ? 10 : 0) - G.r * 0.2) n = j + 1; ctx.s.rows[ref.i] = clamp(n, 0, 10); },
      });
    },
    beadC(ctx, i, j) { const s = ctx.s, G = geo(s); return P2S(ctx, bx(G, j, s.rows[i]), 15 + i * G.rh + G.rh / 2); },
    help: [
      { demo: 'tap', say: 'Tap a bead. It slides left with every bead before it.', show: ctx => ({ tap: true, pts: [def.beadC(ctx, 0, 4)] }) },
      { demo: 'drag', say: 'Drag along a row to slide as many beads as you like.', show: ctx => { const a = def.beadC(ctx, 0, 0), G = geo(ctx.s); return { pts: [a, P2S(ctx, X0 + 7 * G.D, 15 + G.rh / 2)] }; } },
      { demo: 'tap', say: 'Tap the number at the left of a row to slide 5 or clear it.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-row="0"]')] }) },
      { demo: 'field', say: 'Tap the ? at the top to check how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Flash it: slide some beads, hide the total, and ask "How many? How do you know?" (5 red and 2 white is 7).',
      'One push: slide 5 at once (tap the 5th bead) so students see 5 without counting.',
      '100 beads: each row is 10; slide whole rows to count in tens.'],
    coach: [{ at: ctx => { const p = def.beadC(ctx, 0, 4); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Tap a bead to slide it and the beads before it.', side: 'below' }, HELPBTN],
    total,
  };
  TK.define(def);
})();
