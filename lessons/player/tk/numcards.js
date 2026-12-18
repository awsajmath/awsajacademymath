/* Kit tool: numcards (Number cards). Key and set-up keys as before: { k: 'numcards', from, to (up to 21 cards), hide: [values]
   (face down), order: 'shuffle' (mixed up), label }. Mixed-up cards are dealt the same way every time for a problem (Start
   again gives them back).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a card = turn it over (a face-down card shows its number;
   tap again turns it face down); drag a card to a new place in the row (the others make room). Under the picture: "In order?"
   (a ? until shown) and Mix them up. Behind the gear: From − / +, To − / +, Put them in order, Turn them all face up.
   Show steps: put the cards in order, then count on to each face-down card. A set-up that counts back (order: "desc", from
   bigger than to, hide listed biggest first, or a "count back" problem) lays the cards biggest first and counts back. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  // the row of cards fits its width (no wide empty margins): fewer cards draw bigger
  // in a room (ra: its width / height) the cards widen a little (from 1.35 down to 1.1 times as tall as wide) to its shape
  // and the rows are centered in it (Tim, 4 Dec: the picture fills the tool area, large and centered)
  const geo = (n, fp, ra) => {
    const per = Math.max(1, Math.min(n, fp || 10)), rows = Math.ceil(n / per), w0 = Math.min(150, Math.floor(860 / per) - 12), h = Math.round(w0 * 1.35);
    const Hh = rows * (h + 16) - 16 + 16, Wof = w => per * (w + 12) - 12 + 16;
    let w = w0; if (ra > 0) w = clamp(((Hh * ra) - 16 + 12) / per - 12, w0, h / 1.1);
    let W = Wof(w), H = Hh; if (ra > 0) { W = Math.max(W, H * ra); H = Math.max(H, W / ra); }
    return { per, w, h, rows, x0: (W - Wof(w)) / 2 + 8, y0: (H - Hh) / 2 + 8, W, H };
  };
  const pos = (G, i) => [G.x0 + (i % G.per) * (G.w + 12), G.y0 + Math.floor(i / G.per) * (G.h + 16)];
  function deal(a, z, mix, seed) {
    const v = []; for (let x = a; x <= z; x++) v.push(x);
    if (mix) { let r = seed || 7; const rnd = () => { r = (r * 9301 + 49297) % 233280; return r / 233280; }; for (let i = v.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [v[i], v[j]] = [v[j], v[i]]; } if (v.length > 1 && v.every((x, i) => i === 0 || x > v[i - 1])) [v[0], v[1]] = [v[1], v[0]]; }
    return v;
  }
  // counting back (tool audit 18 Dec: "count back from 5" put 5 last): the cards are laid biggest first, left to right, top
  // to bottom (5, 4, 3, 2, 1, 0), and "in order" means that order. The set-up counts back when it says so (order: 'desc' |
  // 'back' | 'down' | 'reverse', back / desc: true), when from is bigger than to, when its face-down cards are listed
  // biggest first (hide: [4, 3, 2, 1, 0]), or when the problem says "count back" / "backwards"
  function countsBack(cfg) {
    const c = cfg || {}, o = String(c.order || '').toLowerCase();
    if (/^(desc|descending|back|backwards?|down|reverse)$/.test(o) || c.back === true || c.desc === true || c.reverse === true) return true;
    if (o === 'shuffle' || o === 'asc' || o === 'up') return false;
    if (c.from != null && c.to != null && int(c.from, 0) > int(c.to, 0)) return true;
    const h = Array.isArray(c.hide) ? c.hide.map(x => int(x, NaN)).filter(Number.isFinite) : [];
    if (h.length >= 2 && h.every((x, i) => i === 0 || x < h[i - 1])) return true;
    try { const P = window.AwsajPlayer, pr = P && P.currentProblem ? P.currentProblem() : null; return !!(pr && /\bcount(s|ing)?\s+(back|down)\b|\bbackwards?\b/i.test([pr.text, pr.label].filter(Boolean).join(' '))); } catch (e) { return false; }
  }
  const inOrder = s => s.c.every((c, i) => i === 0 || (s.desc ? c.v < s.c[i - 1].v : c.v > s.c[i - 1].v));
  const bySize = s => (x, y) => s.desc ? y.v - x.v : x.v - y.v;
  const def = {
    key: 'numcards', title: 'Number cards', icon: '🃏', place: 'band', kit: 'Cards', ctrlAt: 'under', headH: 0, winId: 'p-numcards', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      let a = int(cfg.from, 1), z = int(cfg.to, 5); if (z < a) [a, z] = [z, a]; z = Math.min(z, a + 20);
      const hide = (Array.isArray(cfg.hide) ? cfg.hide : cfg.hide != null ? [cfg.hide] : []).map(x => int(x, NaN)), mix = cfg.order === 'shuffle';
      const desc = !mix && countsBack(cfg), v0 = deal(a, z, mix, a * 31 + z);
      return { a, z, mix, desc, c: (desc ? v0.reverse() : v0).map(v => ({ v, down: hide.includes(v) })), rev: { a: true, z: true, o: true } };
    },
    // the cards show From and To: the one reading is "In order?" (a ? until shown)
    read: ctx => [{ k: 'ok', label: 'In order?', val: inOrder(ctx.s) ? 'Yes' : 'Not yet' }],
    controls(ctx) {
      const s = ctx.s, n = s.c.length;
      return [
        { t: 'btn', k: 'mix', label: 'Mix them up', ic: 'split', dis: n < 2, why: 'Mix needs 2 or more cards', run: () => { s.mix = true; def.redeal(s, s.a, s.z, (n * 13 + ctx.hist.length * 7 + (s.seed = (s.seed || 1) + 1)) | 0); } },
        { t: 'step', k: 'a', label: 'From', val: s.a, min: 0, max: 9999, opt: true, inc: () => { if (s.a >= s.z) { ctx.toast('From is the last card'); return false; } def.redeal(s, s.a + 1, s.z); }, dec: () => { if (s.z - (s.a - 1) > 20) { ctx.toast('Up to 21 cards'); return false; } def.redeal(s, s.a - 1, s.z); } },
        { t: 'step', k: 'z', label: 'To', val: s.z, min: 0, max: 10019, opt: true, inc: () => { if (s.z + 1 - s.a > 20) { ctx.toast('Up to 21 cards'); return false; } def.redeal(s, s.a, s.z + 1); }, dec: () => { if (s.z <= s.a) { ctx.toast('To is the first card'); return false; } def.redeal(s, s.a, s.z - 1); } },
        { t: 'btn', k: 'sort', label: 'Put them in order', ic: 'next', opt: true, dis: inOrder(s), why: 'They are in order', run: () => { s.c.sort(bySize(s)); s.mix = false; } },
        { t: 'btn', k: 'up', label: 'Turn them all face up', ic: 'eye', opt: true, dis: !s.c.some(c => c.down), why: 'Every card is face up', run: () => { s.c.forEach(c => { if (c.down) s.rev['v' + c.v] = true; }); } },
      ];
    },
    hidden: (ctx, c) => c.down && !ctx.shown('v' + c.v),
    // what the model shows (tools_touch_test): every face-up card
    shows(ctx) { return ctx.s.c.filter(c => !this.hidden(ctx, c)).map(c => String(c.v)); },
    // a card that is the problem's answer (not a number it gives) is dealt face down
    hideAnswer(cfg, A) {
      let a = int(cfg.from, 1), z = int(cfg.to, 5); if (z < a) [a, z] = [z, a]; z = Math.min(z, a + 20);
      const hide = (Array.isArray(cfg.hide) ? cfg.hide : cfg.hide != null ? [cfg.hide] : []).slice();
      for (let x = a; x <= z; x++) if (A.hit(x) && !hide.map(Number).includes(x)) hide.push(x);
      cfg.hide = hide; return cfg;
    },
    // Show steps: mixed-up cards go in order (all lit), then count on along the row, a card a step (a few when there are
    // many), each lit, up to the last face-down card, which each turns over as it is reached
    steps(ctx) {
      const s = ctx.s, out = [], all = s.c.map(c => c.v).sort((x, y) => s.desc ? y - x : x - y), down = new Set(s.c.filter(c => c.down).map(c => c.v));
      const on = s.desc ? 'Count back' : 'Count on';
      if (!inOrder(s)) out.push({ say: `Put them in order, ${s.desc ? 'biggest' : 'smallest'} first: ${all.map(v => down.has(v) ? '?' : v).join(', ')}`, hi: '[data-card]', run: X => { X.c.sort(bySize(X)); } });
      const lastDown = Math.max(-1, ...all.map((v, i) => down.has(v) ? i : -1)), end = lastDown >= 0 ? lastDown + 1 : all.length;
      const per = Math.max(1, Math.ceil(end / (10 - out.length)));
      for (let k = 0; k < end; k += per) {
        const e = Math.min(end, k + per), vs = all.slice(k, e), dn = vs.filter(v => down.has(v)), prev = k > 0 ? all[k - 1] : null;
        let say = dn.length ? (vs.length === 1 && prev != null ? (s.desc ? `1 less than ${prev} is ${vs[0]}` : `After ${prev} comes ${vs[0]}`) : vs.length === 1 && all[1] != null ? (s.desc ? `${vs[0]} is 1 more than ${all[1]}` : `${vs[0]} comes just before ${all[1]}`) : `${on}: ${vs.join(', ')}`)
          : k ? `${vs.join(', ')}. ${on}: ${all.slice(Math.max(0, e - 5), e).join(', ')}` : `Start at ${vs[0]}` + (vs.length > 1 ? `: ${vs.join(', ')}` : '');
        if (dn.length) say += `. The card is ${dn.join(' and ')}`;
        const hi = []; for (let i = k; i < e; i++) hi.push(`[data-card="${i}"]`);
        out.push({ say, hi, run: dn.length ? X => { dn.forEach(v => { X.rev['v' + v] = true; }); } : null });
      }
      if (!out.length) return [{ say: 'The cards are in order', hi: '[data-card]', run: X => { X.rev.ok = true; } }];
      const L = out[out.length - 1], r0 = L.run; L.run = X => { if (r0) r0(X); X.rev.ok = true; };
      if (!down.size) L.say += '. The cards are in order';
      return out;
    },
    redeal(s, a, z, seed) { const down = new Set(s.c.filter(c => c.down).map(c => c.v)), v0 = deal(a, z, s.mix, seed || a * 31 + z); s.a = a; s.z = z; s.c = (s.desc && !s.mix ? v0.reverse() : v0).map(v => ({ v, down: down.has(v) })); s.rev.ok = false; },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, mix: s.mix, back: !!s.desc, order: s.c.map(c => c.v), down: s.c.filter(c => c.down).map(c => c.v), inOrder: inOrder(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the cards take as many rows as draw them biggest in the tool's room (fluid); kept off the saved state
    fit(ctx) {
      const s = ctx.s, rm = ctx.room(), n = s.c.length, set = p => Object.defineProperty(s, '_per', { value: p, writable: true, configurable: true, enumerable: false });
      let best = Math.max(1, Math.min(n, 10)); set(best);
      if (!(rm.w > 0 && rm.h > 0) || n < 4) return;
      const k = p => { const G = geo(n, p, s._ra); return Math.min(rm.w / G.W, rm.h / G.H); }; let kb = k(best);
      [Math.ceil(n / 2), Math.ceil(n / 3)].filter(p => p >= 2 && p < best).forEach(p => { const kp = k(p); if (kp > kb * 1.03) { best = p; kb = kp; } });
      set(best);
    },
    draw(ctx) {
      const rm = ctx.room(); Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      this.fit(ctx);
      const { s, v } = ctx, G = geo(s.c.length, s._per, s._ra), sel = ctx.sel || {}, H = G.H, W = G.W;
      let g = '';
      s.c.forEach((c, i) => {
        const [x, y] = pos(G, i), col = s.col['v' + c.v], dn = this.hidden(ctx, c);
        g += `<g data-card="${i}"><rect class="nc-card${dn ? ' down' : ''}${sel.card === i ? ' hi' : ''}" x="${x}" y="${y}" width="${G.w}" height="${G.h}" rx="12"${col && !dn ? ` style="fill:${col}"` : ''}/>` +
          (dn ? `<text class="nc-back" x="${x + G.w / 2}" y="${y + G.h / 2 + 2}" font-size="${G.w * 0.42}" text-anchor="middle" dominant-baseline="middle">?</text>` : `<text class="nc-t" x="${x + G.w / 2}" y="${y + G.h / 2 + 2}" font-size="${Math.min(G.w * 0.55, G.w * 1.5 / Math.max(2, String(c.v).length))}" text-anchor="middle" dominant-baseline="middle">${c.v}</text>`) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Number cards">${g}</svg>`;
      size(ctx, W, H);
    },
    slotAt(ctx, p) { const G = geo(ctx.s.c.length, ctx.s._per, ctx.s._ra), r = clamp(Math.floor((p[1] - G.y0 + 8) / (G.h + 16)), 0, G.rows - 1), c = clamp(Math.round((p[0] - G.x0 - G.w / 2) / (G.w + 12)), 0, G.per - 1); return clamp(r * G.per + c, 0, ctx.s.c.length - 1); },
    move(ctx, from, to) { const s = ctx.s; if (from === to) return false; const [c] = s.c.splice(from, 1); s.c.splice(to, 0, c); s.rev.ok = false; },
    parts: '[data-card]',
    partLabel: (ctx, el) => { const c = ctx.s.c[+el.dataset.card]; return def.hidden(ctx, c) ? 'A card, face down' : 'Card ' + c.v; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-card]'); return g ? 'v' + ctx.s.c[+g.dataset.card].v : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^v-?\d+$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the card turns over (a face-down card shows its number; tap again: face down)
    tap(ctx, el) {
      TK.closePops();
      const g = el.closest && el.closest('[data-card]'); if (!g) return;
      const s = ctx.s, c = s.c[+g.dataset.card]; if (!c) return; const k = 'v' + c.v;
      ctx.sel = { card: +g.dataset.card };
      if (this.hidden(ctx, c)) return ctx.act(() => { s.rev[k] = true; });
      return ctx.act(() => { c.down = true; s.rev[k] = false; s.all = false; });
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-card]'); return g ? { i: +g.dataset.card } : null; },
        over: (ref, p) => { const to = this.slotAt(ctx, p); return to === ref.i ? null : { text: 'Put it ' + (to + 1) + (to === 0 ? 'st' : to === 1 ? 'nd' : to === 2 ? 'rd' : 'th'), go: true }; },
        drop: (ref, p) => { const to = this.slotAt(ctx, p); if (to === ref.i) return ctx.draw(); ctx.act(() => this.move(ctx, ref.i, to)); },
        noRing: () => true,
      });
    },
    cardC(ctx, i) { const G = geo(ctx.s.c.length, ctx.s._per, ctx.s._ra), [x, y] = pos(G, i); return P2S(ctx, x + G.w / 2, y + G.h / 2); },
    help: [
      { demo: 'drag', say: 'Drag a card to a new place. The others make room.', show: ctx => ({ pts: [def.cardC(ctx, 0), def.cardC(ctx, Math.min(2, ctx.s.c.length - 1))] }) },
      { demo: 'tap', say: 'Tap a card to turn it over.', show: ctx => ({ tap: true, pts: [def.cardC(ctx, ctx.s.c.length - 1)] }) },
      { demo: 'field', say: 'Tap the ? under In order? to check: are the cards in order?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="ok"]')] }) },
      { demo: 'tap', say: 'The gear has From and To, Put them in order and Turn them all face up.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Mix them up and ask students to put them in order, smallest first.',
      'Turn a card face down (tap it) and ask "Which number is hiding? How do you know?"',
      'Change From and To (the gear) for bigger numbers: 37 to 40, or count back.'],
    coach: [{ at: ctx => { const p = def.cardC(ctx, 0); return p && { left: p[0] - 34, top: p[1] - 44, right: p[0] + 34, bottom: p[1] + 44, width: 68, height: 88 }; }, say: 'Drag a card to put the cards in order. Tap a card to turn it over.', side: 'below' }, HELPBTN],
    inOrder,
  };
  TK.define(def);
})();
