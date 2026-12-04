/* Kit tool: rekenrek (Rekenrek). Key and set-up keys as before: { k: 'rekenrek', beads: 20 | 100 (2 or 10 rows of 10),
   show: 40 (beads on the left, filling rows from the top) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a bead = slide it and every bead before it to the left (or
   back to the right), the real rekenrek move; drag along a row = slide as many as you like; tap a row's number box (left
   end) = show or hide how many are on the left in that row. Under the picture: "Beads on the left" (a ? until shown) and
   Clear. Behind the gear: Beads 20 | 100, Slide 5 more. Show steps: each row (5 red and some white), then the total. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  // the rails are as long as 10 beads and a slide's room (no wide empty frame); the rows spread out to fill a taller room
  // (fluid: s._rh is the row height draw picks for the room's shape)
  const X0 = 66;
  const geo = s => {
    const big = s.rows.length > 2, r = big ? 19 : 33, D = 2 * r + 2, X1 = X0 + 10 * D + 10 + Math.round(1.6 * D), W = X1 + 36;
    const rh = s._rh || (big ? 46 : 88); return { r, D, rh, X1, W, H: 30 + s.rows.length * rh };
  };
  const bx = (G, j, c) => j < c ? X0 + G.r + j * G.D + (j >= 5 ? 10 : 0) : G.X1 - G.r - (9 - j) * G.D - (j < 5 ? 10 : 0);
  const fill = (nr, n) => Array.from({ length: nr }, (_, i) => clamp(n - i * 10, 0, 10));
  const total = s => s.rows.reduce((a, b) => a + b, 0);
  const def = {
    key: 'rekenrek', title: 'Rekenrek', icon: '🧮', place: 'band', kit: 'Counting', ctrlAt: 'under', headH: 0, winId: 'p-rekenrek', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) { const nr = num(cfg.beads) >= 100 ? 10 : 2; return { rows: fill(nr, clamp(Math.round(num(cfg.show)) || 0, 0, nr * 10)) }; },
    read: ctx => [{ k: 'n', label: 'Beads on the left', val: String(total(ctx.s)), big: true }],
    controls(ctx) {
      const s = ctx.s, n = total(s), big = s.rows.length > 2;
      return [
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'reset', dis: !n, why: 'Every bead is on the right', run: () => { s.rows = s.rows.map(() => 0); } },
        { t: 'seg', k: 'b', label: 'Beads', val: big ? 100 : 20, opt: true, opts: [[20, '20'], [100, '100']], pick: v => { const nr = +v === 100 ? 10 : 2; s.rows = fill(nr, Math.min(total(s), nr * 10)); s.col = {}; Object.keys(s.rev).forEach(k => { if (/^r\d/.test(k)) delete s.rev[k]; }); } },
        { t: 'btn', k: 'five', label: 'Slide 5 more', ic: 'next', opt: true, dis: n >= s.rows.length * 10, why: 'Every bead is on the left', run: () => { s.rows = fill(s.rows.length, Math.min(n + 5, s.rows.length * 10)); } },
      ];
    },
    // what the model shows (tools_touch_test): the beads (20 or 100), a row's count or the total once shown
    shows(ctx) { const s = ctx.s, out = [String(s.rows.length * 10)]; s.rows.forEach((c, i) => { if (ctx.shown('r' + i)) out.push(String(c)); }); if (ctx.shown('n')) out.push(String(total(s))); return out; },
    // Show steps: each row with beads on the left (5 red, then the white ones), then the total
    steps(ctx) {
      const s = ctx.s, n = total(s), out = [], used = s.rows.map((c, i) => [c, i]).filter(x => x[0]);
      if (!n) return [];
      if (used.length > 4) {
        const full = used.filter(x => x[0] === 10), tens = full.map((_, j) => (j + 1) * 10);
        if (full.length) out.push({ say: `Count the full rows in tens: ${tens.join(', ')}`, run: X => { full.forEach(([, i]) => { X.rev['r' + i] = true; }); } });
        used.filter(x => x[0] < 10).forEach(([c, i]) => out.push({ say: `Row ${i + 1}: ${c > 5 ? `5 red and ${c - 5} white make ${c}` : `${c} red`}`, run: X => { X.rev['r' + i] = true; } }));
      } else used.forEach(([c, i]) => out.push({ say: `Row ${i + 1}: ${c === 10 ? '5 red and 5 white make 10' : c > 5 ? `5 red and ${c - 5} white make ${c}` : `${c} red`}`, run: X => { X.rev['r' + i] = true; } }));
      out.push({ say: used.length > 1 ? `${used.map(x => x[0]).join(' + ')} = ${n} beads on the left` : `${n} beads on the left`, run: X => { X.rev.n = true; } });
      return out.slice(-10);
    },
    summary: ctx => ({ rows: ctx.s.rows.slice(), total: total(ctx.s), beads: ctx.s.rows.length * 10, coloured: Object.keys(ctx.s.col).length, ink: ctx.s.ink.length }),
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, rm = ctx.room(), big = s.rows.length > 2;
      Object.defineProperty(s, '_rh', { value: 0, writable: true, configurable: true, enumerable: false });
      const G0 = geo(s), Ht = rm.w > 40 && rm.h > 40 ? G0.W * rm.h / rm.w : 0;
      s._rh = Ht ? clamp(Math.floor((Ht - 30) / s.rows.length), Math.round(G0.r * (big ? 2.15 : 2.6)), Math.round(G0.r * (big ? 3 : 6))) : G0.rh;
      const G = geo(s), W = G.W, X1 = G.X1;
      let g = `<rect class="rk-frame" x="${X0 - 60}" y="6" width="${X1 - X0 + 90}" height="${G.H - 12}" rx="14"/>`;
      s.rows.forEach((c, i) => {
        const y = 15 + i * G.rh + G.rh / 2, col = s.col['r' + i], on = ctx.shown('r' + i);
        g += `<line class="rk-rail" x1="${X0 - 4}" y1="${y}" x2="${X1 + 20}" y2="${y}"/>`;
        g += `<g data-row="${i}"><rect class="w3-hit${sel.row === i ? ' sel' : ''}" x="${X0 - 58}" y="${y - G.rh / 2 + 2}" width="52" height="${G.rh - 4}" rx="10"/><text class="${on ? 'w3-mut' : 'qtxt'}" x="${X0 - 32}" y="${y + 1}" font-size="${Math.min(G.r * 1.2, G.rh * 0.56)}" text-anchor="middle" dominant-baseline="middle">${on ? c : '?'}</text></g>`;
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
    // a tap acts at once (no pop-up): a bead slides (with every bead before it); a row's number box shows or hides its count
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const b = el.closest && el.closest('[data-bead]'), r = el.closest && el.closest('[data-row]');
      if (b) { const [i, j] = b.dataset.bead.split(':').map(Number); return ctx.act(() => this.slide(ctx, i, j)); }
      if (r) { const i = +r.dataset.row, k = 'r' + i, on = ctx.shown(k); ctx.sel = { row: i }; return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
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
      { demo: 'tap', say: 'Tap the ? at the left of a row to see how many are on the left in that row.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-row="0"]')] }) },
      { demo: 'field', say: 'Tap the ? under Beads on the left to check how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Flash it: slide some beads, keep the total hidden, and ask "How many? How do you know?" (5 red and 2 white is 7).',
      'One push: slide 5 at once (tap the 5th bead) so students see 5 without counting.',
      '100 beads (the gear): each row is 10; slide whole rows to count in tens.'],
    total,
  };
  TK.define(def);
})();
