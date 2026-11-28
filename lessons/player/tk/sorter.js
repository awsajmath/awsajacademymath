/* Kit tool: sorter. Key and set-up keys as before: { k: 'sorter', items: [numbers or words], groups: [box names], sort: 'ones' | 'even',
   answers: [box per item] }. Gestures: drag a card into a box (or back to the pile); tap a card -> bubble (move it to a box, back to
   the pile, colour); tap a box's name -> bubble (count them, empty it, colour). Header: sorted (x of y) · right (? until shown:
   showing it marks each card right or not); 👁 sorts them all (hide puts them back). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 900, CH = 64, PAD = 14, NAMEH = 58;
  const RULES = { ones: [['Ones digit 0', 'Ones digit 5', 'Other ones digit'], v => { const d = Math.abs(Math.round(num(v, 0))) % 10; return d === 0 ? 0 : d === 5 ? 1 : 2; }],
    even: [['Even', 'Odd'], v => Math.abs(Math.round(num(v, 0))) % 2] };
  const cw = t => Math.max(96, Math.min(250, String(t).length * 16 + 44));
  const right = (s, i) => Array.isArray(s.answers) && s.answers[i] != null ? Math.round(num(s.answers[i], -1)) : s.rule ? RULES[s.rule][1](s.items[i]) : -1;
  const can = s => !!s.rule || Array.isArray(s.answers);
  // flow cards into a width: [{i, x, y}], height
  function flow(s, list, x0, y0, w) {
    let x = x0, y = y0; const out = [];
    list.forEach(i => { const c = cw(s.items[i]); if (x + c > x0 + w && x > x0) { x = x0; y += CH + 10; } out.push({ i, x, y, w: c }); x += c + 10; });
    return { out, h: list.length ? y + CH - y0 : 0 };
  }
  function geo(s) {
    const pool = s.items.map((_, i) => i).filter(i => s.where[i] === -1), pf = flow(s, pool, PAD + 12, PAD + 12, W - 2 * PAD - 24);
    const ph = Math.max(CH + 24, pf.h + 24), by = PAD + ph + 18, ng = s.groups.length, bw = (W - 2 * PAD - (ng - 1) * 14) / ng;
    const boxes = s.groups.map((_, k) => { const x = PAD + k * (bw + 14), list = s.items.map((_, i) => i).filter(i => s.where[i] === k); const f = flow(s, list, x + 10, by + NAMEH + 8, bw - 20); return { x, w: bw, f }; });
    const bh = Math.max(220, ...boxes.map(b => NAMEH + 16 + b.f.h + 14));
    return { pf, ph, by, bw, bh, boxes, H: by + bh + PAD };
  }
  const def = {
    key: 'sorter', title: 'Sorter', icon: '🗂', place: 'split', kit: 'Cards', headH: 0, winId: 'p-sorter',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const rule = RULES[cfg.sort] ? cfg.sort : (!Array.isArray(cfg.groups) || !cfg.groups.length ? 'ones' : null);
      const groups = Array.isArray(cfg.groups) && cfg.groups.length ? cfg.groups.slice(0, 4).map(String) : RULES[rule][0].slice();
      const items = (Array.isArray(cfg.items) && cfg.items.length ? cfg.items : [15, 20, 35, 40, 52, 65, 70, 83]).slice(0, 16).map(x => String(x).replace(/\bcuboid\b/gi, 'rectangular prism'));
      return { items, groups, rule, answers: Array.isArray(cfg.answers) ? cfg.answers : null, where: items.map(() => -1), rev: { n: true } };
    },
    read(ctx) {
      const s = ctx.s, done = s.where.filter(x => x >= 0).length, ok = s.where.filter((x, i) => x >= 0 && right(s, i) === x).length;
      const f = [{ k: 'n', label: 'Sorted', val: `${done} of ${s.items.length}` }];
      if (can(s)) f.push({ k: 'ok', label: 'Sorted the right way', val: `${ok} of ${done}`, big: true });
      return f;
    },
    answer(ctx, on) { const s = ctx.s; if (!can(s)) return; if (on) { s.whereBefore = s.where.slice(); s.where = s.items.map((_, i) => right(s, i)); } else if (s.whereBefore) { s.where = s.whereBefore; delete s.whereBefore; } },
    summary: ctx => { const s = ctx.s; return { items: s.items.slice(), groups: s.groups.slice(), where: s.where.slice(), right: s.items.map((_, i) => right(s, i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, chk = can(s) && ctx.shown('ok');
      const card = c => { const i = c.i, col = s.col['i' + i], st = chk && s.where[i] >= 0 && right(s, i) >= 0 ? (right(s, i) === s.where[i] ? ' ok' : ' no') : '';
        return `<g data-card="${i}"><rect class="w4-scard${sel.card === i ? ' hi' : ''}${st}" x="${c.x}" y="${c.y}" width="${c.w}" height="${CH}" rx="12"${col ? ` style="fill:${col}"` : ''}/>` +
          W4.txt(c.x + c.w / 2, c.y + CH / 2 + 1, s.items[i], W4.fitSize(s.items[i], c.w, 28, 18)) + (st ? `<text class="w4-mark${st}" x="${c.x + c.w - 14}" y="${c.y + 16}" font-size="20" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${st === ' ok' ? '✓' : '✗'}</text>` : '') + '</g>'; };
      let g = `<g data-box="-1"><rect class="w2-tray${sel.box === -1 ? ' hi' : ''}" x="${PAD}" y="${PAD}" width="${W - 2 * PAD}" height="${G.ph}" rx="16"/></g>`;
      if (!G.pf.out.length) g += W4.txt(W / 2, PAD + G.ph / 2, 'Every card is sorted', 24, 'w4-lab');
      s.groups.forEach((name, k) => { const b = G.boxes[k], col = s.col['b' + k];
        g += `<g data-box="${k}"><rect class="w4-sbox${sel.box === k ? ' hi' : ''}" x="${b.x}" y="${G.by}" width="${b.w}" height="${G.bh}" rx="16"${col ? ` style="stroke:${col}"` : ''}/>` +
          `<g data-bname="${k}"><rect class="w4-sname" x="${b.x + 6}" y="${G.by + 6}" width="${b.w - 12}" height="${NAMEH - 6}" rx="12"${col ? ` style="fill:${col}"` : ''}/>${W4.txt(b.x + b.w / 2, G.by + NAMEH / 2 + 3, name, W4.fitSize(name, b.w - 16, 26, 16))}</g></g>`; });
      G.pf.out.forEach(c => { g += card(c); }); G.boxes.forEach(b => b.f.out.forEach(c => { g += card(c); }));
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${G.H}" xmlns="${NS}" role="img" aria-label="Sorter">${g}</svg>`;
      size(ctx, W, G.H);
    },
    move(ctx, i, k) { const s = ctx.s; if (s.where[i] === k) return false; s.where[i] = k; s.rev.ok = false; if (s.all) { s.all = false; delete s.whereBefore; } },
    boxAt(ctx, p) { const s = ctx.s, G = geo(s); if (p[1] < G.by - 6) return -1; const k = G.boxes.findIndex(b => p[0] >= b.x - 7 && p[0] <= b.x + b.w + 7); return k < 0 ? null : k; },
    parts: '[data-card], [data-bname]',
    partLabel: (ctx, el) => el.dataset.card != null ? 'Card ' + ctx.s.items[+el.dataset.card] : 'Box ' + ctx.s.groups[+el.dataset.bname],
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-card], .wyt [data-box]'); return !c ? null : c.dataset.card != null ? 'i' + c.dataset.card : c.dataset.box !== '-1' ? 'b' + c.dataset.box : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const n = +id.slice(1); if (!((id[0] === 'i' && n < ctx.s.items.length) || (id[0] === 'b' && n < ctx.s.groups.length))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    cardActs(ctx, i) {
      const s = ctx.s, w = s.where[i]; ctx.sel = { card: i };
      const dests = s.groups.map((g, k) => k).filter(k => k !== w).map(k => ({ id: 'to' + k, ic: 'next', label: 'Move to ' + s.groups[k], hint: 'Or drag the card into the box', close: true, run: () => this.move(ctx, i, k) }));
      if (w >= 0) dests.unshift({ id: 'pile', ic: 'back', label: 'Back to the pile', hint: 'Or drag it to the top', close: true, run: () => this.move(ctx, i, -1) });
      const acts = dests.slice(0, 3); if (acts[0]) acts[0].pri = true;
      return { title: 'Card: ' + s.items[i], acts: acts.concat([W2.colAct(() => s.col['i' + i] || null, c => this.setCol(ctx, 'i' + i, c), 'Color this card')]) };
    },
    boxActs(ctx, k) {
      const s = ctx.s, n = s.where.filter(x => x === k).length; ctx.sel = { box: k };
      return { title: s.groups[k] + ': ' + W2.plural(n, 'card'), acts: [
        { id: 'count', ic: 'check', label: 'Count them', hint: 'How many cards in this box', pri: true, run: () => { ctx.toast(`${s.groups[k]}: ${W2.plural(n, 'card')}`); return false; } },
        { id: 'empty', ic: 'back', label: 'Empty it', hint: 'Its cards go back to the pile', dis: !n, why: 'This box is empty', run: () => { s.where = s.where.map(x => x === k ? -1 : x); s.rev.ok = false; } },
        W2.colAct(() => s.col['b' + k] || null, c => this.setCol(ctx, 'b' + k, c), 'Color this box')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = el.closest && el.closest('[data-card]'), b = el.closest && el.closest('[data-bname]');
      if (c) { const i = +c.dataset.card; ctx.sel = { card: i }; ctx.draw(); return ctx.bubble(at, () => this.cardActs(ctx, i)); }
      if (b) { const k = +b.dataset.bname; ctx.sel = { box: k }; ctx.draw(); return ctx.bubble(at, () => this.boxActs(ctx, k)); }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-card]'); return c ? { i: +c.dataset.card } : null; },
        lift: (ref, on) => { const c = v.box.querySelector(`[data-card="${ref.i}"]`); if (c) c.classList.toggle('w4-lift', on); },
        over: (ref, p) => { const k = this.boxAt(ctx, p); v.box.querySelectorAll('.w4-sbox, .w2-tray').forEach(r => r.classList.toggle('hi', +r.parentNode.dataset.box === k)); return k == null ? null : { text: k < 0 ? 'Back to the pile' : 'Into ' + ctx.s.groups[k], go: true }; },
        drop: (ref, p) => { const k = this.boxAt(ctx, p); if (k == null) return ctx.draw(); if (ctx.act(() => this.move(ctx, ref.i, k)) === false) ctx.draw(); },
        noRing: () => true,
      });
    },
    cardC(ctx, i) { const s = ctx.s, G = geo(s), all = G.pf.out.concat(...G.boxes.map(b => b.f.out)), c = all.find(q => q.i === i) || all[0]; return c ? P2S(ctx, c.x + c.w / 2, c.y + CH / 2) : P2S(ctx, W / 2, 40); },
    boxC(ctx, k) { const G = geo(ctx.s), b = G.boxes[Math.min(k, G.boxes.length - 1)]; return P2S(ctx, b.x + b.w / 2, G.by + NAMEH / 2); },
    firstPile: s => Math.max(0, s.where.indexOf(-1)),
    help: [
      { demo: 'drag', say: 'Drag a card into a box.', show: ctx => ({ pts: [def.cardC(ctx, def.firstPile(ctx.s)), def.boxC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a card to move it to a box or back to the pile.', show: ctx => ({ tap: true, pts: [def.cardC(ctx, def.firstPile(ctx.s))] }) },
      { demo: 'tap', say: 'Tap a box name to count or empty it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap the ? to check which cards are right.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button:last-of-type') || elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Ask "Why does it go there?" before each card goes in a box: the sorting rule in words.',
      'Show the ? at the top to mark each card right or not (when the problem has a rule).',
      'Show answer sorts every card; hide it to put them back.',
      'Color a box and its cards to talk about one group.'],
    coach: [
      { at: ctx => { const p = def.cardC(ctx, 0); return p && { left: p[0] - 48, top: p[1] - 32, right: p[0] + 48, bottom: p[1] + 32, width: 96, height: 64 }; }, say: 'Drag a card into a box.', side: 'below' },
      { at: ctx => { const p = def.boxC(ctx, 0); return p && { left: p[0] - 60, top: p[1] - 28, right: p[0] + 60, bottom: p[1] + 28, width: 120, height: 56 }; }, say: 'Tap a box name to see what you can do.', side: 'right' },
      HELPBTN],
    right, geo,
  };
  TK.define(def);
})();
