/* Kit tool: sorter. Key and set-up keys as before: { k: 'sorter', items: [numbers or words], groups: [box names], sort: 'ones' | 'even',
   answers: [box per item] }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a card into a box (or back to the pile); tap a card to pick
   it, then tap a box (or the pile) to put it there; tap the picked card again to let it go. Under the picture: Back to the
   pile (the picked card), Next card (picks the next card in the pile). Each box shows how many cards are in it. Behind the gear: Put every card back. Reading:
   Sorted the right way (a ? until shown: showing it marks each card right or not). Show answer sorts them all; Show steps
   fills one box at a time. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { num, NS, P2S, elC, HELPBTN, size } = TK.util;
  const W = 900, CH0 = 64, PAD = 14, NAMEH = 58;
  // laid out for the room's shape (Tim, 4 Dec: the picture fills the tool area): the cards K times bigger while they fit
  // the height the room has over the 900-wide drawing (HT), the boxes as tall as that height (set in draw)
  let K = 1, CH = CH0, HT = 0;
  const RULES = { ones: [['Ones digit 0', 'Ones digit 5', 'Other ones digit'], v => { const d = Math.abs(Math.round(num(v, 0))) % 10; return d === 0 ? 0 : d === 5 ? 1 : 2; }],
    even: [['Even', 'Odd'], v => Math.abs(Math.round(num(v, 0))) % 2] };
  const cw = t => Math.round(K * Math.max(96, Math.min(250, String(t).length * 16 + 44)));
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
    const need = Math.max(220, ...boxes.map(b => NAMEH + 16 + b.f.h + 52)), bh = Math.max(need, HT - by - PAD);
    return { pf, ph, by, bw, bh, boxes, H: by + bh + PAD, need: by + need + PAD };
  }
  const def = {
    key: 'sorter', title: 'Sorter', icon: '🗂', place: 'split', kit: 'Cards', headH: 0, winId: 'p-sorter', fluid: 'both',
    // the cards as big as the room's height allows: the biggest K (1 to 1.6) whose cards (all in the pile, sorted the
    // right way, or as sorted now) still fit; HT is that height
    fitRoom(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, set = k => { K = k; CH = Math.round(CH0 * k); };
      HT = 0; set(1); if (!(rm.w > 40 && rm.h > 40)) return;
      const ht = W * rm.h / rm.w, all = { where: s.items.map(() => -1) }, ok = can(s) ? { where: s.items.map((_, i) => right(s, i)) } : all, fits = k => { set(k); return geo(Object.assign({}, s, all)).need <= ht && geo(Object.assign({}, s, ok)).need <= ht && geo(s).need <= ht; };
      set([1.6, 1.5, 1.4, 1.3, 1.2, 1.1].find(fits) || 1); HT = ht;
    },
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const rule = RULES[cfg.sort] ? cfg.sort : (!Array.isArray(cfg.groups) || !cfg.groups.length ? 'ones' : null);
      const groups = Array.isArray(cfg.groups) && cfg.groups.length ? cfg.groups.slice(0, 4).map(String) : RULES[rule][0].slice();
      const items = (Array.isArray(cfg.items) && cfg.items.length ? cfg.items : [15, 20, 35, 40, 52, 65, 70, 83]).slice(0, 16).map(x => String(x).replace(/\bcuboid\b/gi, 'rectangular prism'));
      return { items, groups, rule, answers: Array.isArray(cfg.answers) ? cfg.answers : null, where: items.map(() => -1), rev: { n: true } };
    },
    // the reading: how many are sorted the right way (a "?" to show; it marks each card); how many are sorted is on the picture
    read(ctx) {
      const s = ctx.s, done = s.where.filter(x => x >= 0).length, ok = s.where.filter((x, i) => x >= 0 && right(s, i) === x).length;
      return can(s) ? [{ k: 'ok', label: 'Sorted the right way', val: `${ok} of ${done}`, big: true }] : [];
    },
    picked(ctx) { const c = ctx.sel && ctx.sel.card; return Number.isInteger(c) && c < ctx.s.items.length ? c : -1; },
    controls(ctx) {
      const s = ctx.s, i = this.picked(ctx), inBox = i >= 0 && s.where[i] >= 0, pile = s.where.map((w, j) => w < 0 ? j : -1).filter(j => j >= 0);
      return [
        { t: 'btn', k: 'pile', label: 'Back to the pile', ic: 'back', dis: !inBox, why: 'Tap a card in a box first', run: () => { ctx.sel = null; return this.move(ctx, i, -1); } },
        { t: 'btn', k: 'next', label: 'Pick the next card', html: 'Next card', ic: 'next', dis: !pile.length, why: 'Every card is sorted', noUndo: true, run: () => { const n = pile.find(j => j > i); ctx.sel = { card: n != null ? n : pile[0] }; } },
        { t: 'btn', k: 'clear', label: 'Put every card back', ic: 'reset', opt: true, dis: !s.where.some(x => x >= 0), why: 'Every card is in the pile', run: () => { s.where = s.where.map(() => -1); s.rev.ok = false; ctx.sel = null; } },
      ];
    },
    // what the model shows (tools_touch_test): every card, the box names, how many in each box, the check once shown
    shows(ctx) {
      const s = ctx.s, out = s.items.concat(s.groups);
      s.groups.forEach((_, k) => out.push(String(s.where.filter(x => x === k).length)));
      if (can(s) && ctx.shown('ok')) out.push(this.read(ctx)[0].val);
      return out;
    },
    // Show steps: up to 9 cards, one card at a time (lit, into its box, how many are in that box now); more, one box at a
    // time; then how many are in each box
    steps(ctx) {
      const s = ctx.s; if (!can(s)) return [];
      const ids = s.items.map((_, i) => i).filter(i => right(s, i) >= 0 && right(s, i) < s.groups.length), out = [], cnt = s.groups.map(() => 0);
      if (ids.length <= 9) ids.forEach(i => { const k = right(s, i); cnt[k]++; const c = cnt[k];
        out.push({ say: `${s.items[i]} goes in ${s.groups[k]}: ${c} in ${s.groups[k]}`, hi: `[data-card="${i}"]`, run: S => { S.where[i] = k; } }); });
      else { let tot = 0; s.groups.forEach((g, k) => { const box = ids.filter(i => right(s, i) === k); if (!box.length) return; const prev = tot; tot += box.length; cnt[k] = box.length;
        out.push({ say: `${g}: ${box.map(i => s.items[i]).join(', ')}. ${prev ? `${prev} + ${box.length} = ${tot}` : box.length} sorted`, hi: [`[data-box="${k}"] .w4-sbox`].concat(box.map(i => `[data-card="${i}"]`)), run: S => { box.forEach(i => { S.where[i] = k; }); } }); }); }
      return out.slice(0, 9).concat([{ say: s.groups.map((g, k) => `${g}: ${cnt[k]}`).join('. '), hi: s.groups.map((_, k) => `[data-box="${k}"] .w4-sbox`), run: S => { S.rev.ok = true; } }]);
    },
    answer(ctx, on) { const s = ctx.s; if (!can(s)) return; if (on) { s.whereBefore = s.where.slice(); s.where = s.items.map((_, i) => right(s, i)); } else if (s.whereBefore) { s.where = s.whereBefore; delete s.whereBefore; } },
    summary: ctx => { const s = ctx.s; return { items: s.items.slice(), groups: s.groups.slice(), where: s.where.slice(), right: s.items.map((_, i) => right(s, i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      this.fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, chk = can(s) && ctx.shown('ok');
      const card = c => { const i = c.i, col = s.col['i' + i], st = chk && s.where[i] >= 0 && right(s, i) >= 0 ? (right(s, i) === s.where[i] ? ' ok' : ' no') : '';
        return `<g data-card="${i}"><rect class="w4-scard${sel.card === i ? ' hi' : ''}${st}" x="${c.x}" y="${c.y}" width="${c.w}" height="${CH}" rx="12"${col ? ` style="fill:${col}"` : ''}/>` +
          W4.txt(c.x + c.w / 2, c.y + CH / 2 + 1, s.items[i], W4.fitSize(s.items[i], c.w, Math.round(28 * K), 18)) + (st ? `<text class="w4-mark${st}" x="${c.x + c.w - 14}" y="${c.y + 16}" font-size="20" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${st === ' ok' ? '✓' : '✗'}</text>` : '') + '</g>'; };
      let g = `<g data-box="-1"><rect class="w2-tray${sel.box === -1 ? ' hi' : ''}" x="${PAD}" y="${PAD}" width="${W - 2 * PAD}" height="${G.ph}" rx="16"/></g>`;
      if (!G.pf.out.length) g += W4.txt(W / 2, PAD + G.ph / 2, 'Every card is sorted', 24, 'w4-lab');
      s.groups.forEach((name, k) => { const b = G.boxes[k], col = s.col['b' + k];
        g += `<g data-box="${k}"><rect class="w4-sbox${sel.box === k ? ' hi' : ''}" x="${b.x}" y="${G.by}" width="${b.w}" height="${G.bh}" rx="16"${col ? ` style="stroke:${col}"` : ''}/>` +
          `<g data-bname="${k}"><rect class="w4-sname" x="${b.x + 6}" y="${G.by + 6}" width="${b.w - 12}" height="${NAMEH - 6}" rx="12"${col ? ` style="fill:${col}"` : ''}/>${W4.txt(b.x + b.w / 2, G.by + NAMEH / 2 + 3, name, W4.fitSize(name, b.w - 16, Math.round(26 * Math.min(K, 1.3)), 16))}</g>` +
          W4.txt(b.x + b.w - 18, G.by + G.bh - 22, String(s.where.filter(x => x === k).length), Math.round(30 * K), 'w4-t', 'end') + '</g>'; });
      G.pf.out.forEach(c => { g += card(c); }); G.boxes.forEach(b => b.f.out.forEach(c => { g += card(c); }));
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${G.H}" xmlns="${NS}" role="img" aria-label="Sorter">${g}</svg>`;
      size(ctx, W, G.H);
    },
    move(ctx, i, k) { const s = ctx.s; if (s.where[i] === k) return false; s.where[i] = k; s.rev.ok = false; if (s.all) { s.all = false; delete s.whereBefore; } },
    boxAt(ctx, p) { const s = ctx.s, G = geo(s); if (p[1] < G.by - 6) return -1; const k = G.boxes.findIndex(b => p[0] >= b.x - 7 && p[0] <= b.x + b.w + 7); return k < 0 ? null : k; },
    parts: '[data-card], [data-box]',
    partLabel: (ctx, el) => el.dataset.card != null ? 'Card ' + ctx.s.items[+el.dataset.card] : +el.dataset.box < 0 ? 'The pile' : 'Box ' + ctx.s.groups[+el.dataset.box],
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-card], .wyt [data-box]'); return !c ? null : c.dataset.card != null ? 'i' + c.dataset.card : c.dataset.box !== '-1' ? 'b' + c.dataset.box : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const n = +id.slice(1); if (!((id[0] === 'i' && n < ctx.s.items.length) || (id[0] === 'b' && n < ctx.s.groups.length))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a card is picked (tap it again to let it go); a box or the pile takes the picked card
    tap(ctx, el) {
      TK.closePops();
      const c = el.closest && el.closest('[data-card]'), b = el.closest && el.closest('[data-box]');
      if (c) { const i = +c.dataset.card; ctx.sel = this.picked(ctx) === i ? null : { card: i }; return ctx.draw(); }
      if (b) {
        const i = this.picked(ctx), k = +b.dataset.box; if (i < 0) { if (k >= 0) ctx.toast('Tap a card first, then its box'); return; }
        ctx.sel = null; if (ctx.act(() => this.move(ctx, i, k)) === false) ctx.draw();
      }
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
      { demo: 'tap', say: 'Or tap a card, then tap its box.', show: ctx => ({ tap: true, pts: [def.cardC(ctx, def.firstPile(ctx.s)), def.boxC(ctx, 0)] }) },
      { demo: 'tap', say: 'Back to the pile puts the picked card back.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="pile"]')] }) },
      { demo: 'field', say: 'Tap the ? to check which cards are right.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Ask "Why does it go there?" before each card goes in a box: the sorting rule in words.',
      'Show the ? to mark each card right or not (when the problem has a rule).',
      'Show answer sorts every card; Start again puts them back.',
      'Color a box and its cards to talk about one group.'],
    coach: [
      { at: ctx => { const p = def.cardC(ctx, 0); return p && { left: p[0] - 48, top: p[1] - 32, right: p[0] + 48, bottom: p[1] + 32, width: 96, height: 64 }; }, say: 'Drag a card into a box, or tap it and then its box.', side: 'below' },
      { at: ctx => TK.util.elR(ctx, '[data-cc="next"]'), say: 'Next card picks the next card in the pile.', side: 'above' },
      HELPBTN],
    right, geo,
  };
  TK.define(def);
})();
