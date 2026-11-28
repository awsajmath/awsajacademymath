/* Kit tool: numcards (Number cards). Key and set-up keys as before: { k: 'numcards', from, to (up to 21 cards), hide: [values]
   (face down), order: 'shuffle' (mixed up), label }. Gestures: drag a card to a new place in the row (the others make room);
   tap a card -> bubble (turn over, swap with the next card, colour). Header: from · to · order (in order / mixed up) and
   "In order?" (? until shown). Mixed-up cards are dealt the same way every time for a problem (Start again gives them back). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900;
  const geo = n => { const per = Math.min(n, 10), w = Math.min(120, Math.floor(860 / per) - 12), h = Math.round(w * 1.35); return { per, w, h, x0: (W - per * (w + 12) + 12) / 2, rows: Math.ceil(n / per) }; };
  const pos = (G, i) => [G.x0 + (i % G.per) * (G.w + 12), 20 + Math.floor(i / G.per) * (G.h + 22)];
  function deal(a, z, mix, seed) {
    const v = []; for (let x = a; x <= z; x++) v.push(x);
    if (mix) { let r = seed || 7; const rnd = () => { r = (r * 9301 + 49297) % 233280; return r / 233280; }; for (let i = v.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [v[i], v[j]] = [v[j], v[i]]; } if (v.length > 1 && v.every((x, i) => i === 0 || x > v[i - 1])) [v[0], v[1]] = [v[1], v[0]]; }
    return v;
  }
  const inOrder = s => s.c.every((c, i) => i === 0 || c.v > s.c[i - 1].v);
  const def = {
    key: 'numcards', title: 'Number cards', icon: '🃏', place: 'band', kit: 'Cards', headH: 0, winId: 'p-numcards',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      let a = int(cfg.from, 1), z = int(cfg.to, 5); if (z < a) [a, z] = [z, a]; z = Math.min(z, a + 20);
      const hide = (Array.isArray(cfg.hide) ? cfg.hide : cfg.hide != null ? [cfg.hide] : []).map(x => int(x, NaN)), mix = cfg.order === 'shuffle';
      return { a, z, mix, c: deal(a, z, mix, a * 31 + z).map(v => ({ v, down: hide.includes(v) })), rev: { a: true, z: true, o: true } };
    },
    read(ctx) { const s = ctx.s; return [{ k: 'a', label: 'From', val: String(s.a) }, { k: 'z', label: 'To', val: String(s.z) }, { k: 'o', label: 'Cards', val: s.mix ? 'mixed up' : 'in order', small: true }, { k: 'ok', label: 'In order?', val: inOrder(s) ? 'Yes' : 'Not yet' }]; },
    edit: {
      a: ctx => ({ title: 'The first card (0 to 9999)', value: '', ok: v => v >= 0 && v <= 9999 ? void def.redeal(ctx.s, v, Math.max(v, Math.min(ctx.s.z, v + 20))) : false }),
      z: ctx => ({ title: `The last card (${ctx.s.a} to ${ctx.s.a + 20})`, value: '', ok: v => v >= ctx.s.a && v <= ctx.s.a + 20 ? void def.redeal(ctx.s, ctx.s.a, v) : false }),
      o: ctx => ({ title: 'Deal the cards', value: ctx.s.mix ? 'mix' : 'in', choice: [['in', 'in order'], ['mix', 'mixed up']], ok: v => { ctx.s.mix = v === 'mix'; def.redeal(ctx.s, ctx.s.a, ctx.s.z, (ctx.s.c.length * 13 + ctx.hist.length) | 0); } }),
    },
    redeal(s, a, z, seed) { const down = new Set(s.c.filter(c => c.down).map(c => c.v)); s.a = a; s.z = z; s.c = deal(a, z, s.mix, seed || a * 31 + z).map(v => ({ v, down: down.has(v) })); s.rev.ok = false; },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, mix: s.mix, order: s.c.map(c => c.v), down: s.c.filter(c => c.down).map(c => c.v), inOrder: inOrder(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s.c.length), sel = ctx.sel || {}, H = 40 + G.rows * (G.h + 22);
      let g = '';
      s.c.forEach((c, i) => {
        const [x, y] = pos(G, i), col = s.col['v' + c.v];
        g += `<g data-card="${i}"><rect class="nc-card${c.down ? ' down' : ''}${sel.card === i ? ' hi' : ''}" x="${x}" y="${y}" width="${G.w}" height="${G.h}" rx="12"${col && !c.down ? ` style="fill:${col}"` : ''}/>` +
          (c.down ? `<text class="nc-back" x="${x + G.w / 2}" y="${y + G.h / 2 + 2}" font-size="${G.w * 0.42}" text-anchor="middle" dominant-baseline="middle">?</text>` : `<text class="nc-t" x="${x + G.w / 2}" y="${y + G.h / 2 + 2}" font-size="${Math.min(G.w * 0.55, G.w * 1.5 / Math.max(2, String(c.v).length))}" text-anchor="middle" dominant-baseline="middle">${c.v}</text>`) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Number cards">${g}</svg>`;
      size(ctx, W, H);
    },
    slotAt(ctx, p) { const G = geo(ctx.s.c.length), r = clamp(Math.floor((p[1] - 20 + 11) / (G.h + 22)), 0, G.rows - 1), c = clamp(Math.round((p[0] - G.x0 - G.w / 2) / (G.w + 12)), 0, G.per - 1); return clamp(r * G.per + c, 0, ctx.s.c.length - 1); },
    move(ctx, from, to) { const s = ctx.s; if (from === to) return false; const [c] = s.c.splice(from, 1); s.c.splice(to, 0, c); s.rev.ok = false; },
    parts: '[data-card]',
    partLabel: (ctx, el) => { const c = ctx.s.c[+el.dataset.card]; return c.down ? 'A card, face down' : 'Card ' + c.v; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-card]'); return g ? 'v' + ctx.s.c[+g.dataset.card].v : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^v-?\d+$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    cardActs(ctx, i) {
      const s = ctx.s, c = s.c[i]; ctx.sel = { card: i };
      return { title: c.down ? 'A card, face down' : 'Card ' + c.v, acts: [
        { id: 'turn', ic: c.down ? 'eye' : 'eyeoff', label: 'Turn it over', hint: c.down ? 'See its number' : 'Hide its number', pri: c.down, run: () => { c.down = !c.down; } },
        { id: 'swap', ic: 'next', label: 'Swap with the next card', hint: 'Or drag it to a new place', dis: i >= s.c.length - 1, why: 'It is the last card', run: () => { [s.c[i], s.c[i + 1]] = [s.c[i + 1], s.c[i]]; s.rev.ok = false; ctx.sel = { card: i + 1 }; } },
        W3.colAct(() => s.col['v' + c.v] || null, col => this.setCol(ctx, 'v' + c.v, col), 'Colour this card')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const g = el.closest && el.closest('[data-card]'); if (!g) return;
      const i = +g.dataset.card; ctx.sel = { card: i }; ctx.draw(); ctx.bubble(at, () => this.cardActs(ctx, i));
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-card]'); return g ? { i: +g.dataset.card } : null; },
        over: (ref, p) => { const to = this.slotAt(ctx, p); return to === ref.i ? null : { text: 'Put it ' + (to + 1) + (to === 0 ? 'st' : to === 1 ? 'nd' : to === 2 ? 'rd' : 'th'), go: true }; },
        drop: (ref, p) => { const to = this.slotAt(ctx, p); if (to === ref.i) return ctx.draw(); ctx.act(() => this.move(ctx, ref.i, to)); },
        noRing: () => true,
      });
    },
    cardC(ctx, i) { const G = geo(ctx.s.c.length), [x, y] = pos(G, i); return P2S(ctx, x + G.w / 2, y + G.h / 2); },
    help: [
      { demo: 'drag', say: 'Drag a card to a new place. The others make room.', show: ctx => ({ pts: [def.cardC(ctx, 0), def.cardC(ctx, Math.min(2, ctx.s.c.length - 1))] }) },
      { demo: 'tap', say: 'Tap a card to turn it over or swap it.', show: ctx => ({ tap: true, pts: [def.cardC(ctx, ctx.s.c.length - 1)] }) },
      { demo: 'field', say: 'Tap the ? at the top: are the cards in order?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="ok"]')] }) },
    ],
    tips: ['Deal them mixed up (Cards at the top) and ask students to put them in order, smallest first.',
      'Turn a card face down (tap it) and ask "Which number is hiding? How do you know?"',
      'Change From and To for bigger numbers: 37 to 40, or count back.'],
    coach: [{ at: ctx => { const p = def.cardC(ctx, 0); return p && { left: p[0] - 34, top: p[1] - 44, right: p[0] + 34, bottom: p[1] + 44, width: 68, height: 88 }; }, say: 'Drag a card to put the cards in order.', side: 'below' }, HELPBTN],
    inOrder,
  };
  TK.define(def);
})();
