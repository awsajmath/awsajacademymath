/* Kit tool: arrowcards (Place value arrow cards, planned tool batch B). Set-up keys:
     n (the number: 347, "5462", "1,000,000", "3.45"; "?" takes answer), split (true: start pulled apart), words (true: the
     words line shows), cols (places to offer: ["H","T","O"], also "Th", "TTh", "HTh", "M", "t", "h", "th" or the words),
     target (build mode: the cards start empty and the class makes this number), blocks (true: base-ten pictures over the
     pulled-apart cards, up to 999), ask (a place whose card shows "?": "T", "tens", 10 ...), answer, label.
   The lessons use { n, split: true } and { n } (up to 9,999,999). Up to 7 whole places and 3 decimal places; anything
   bigger opens with 347 and a note. One card per place: each card's length matches its place, whole cards line up by their
   arrow at the ones, decimal cards (plain, no arrow) at the decimal point, so stacked they read as the number. Pulled apart, a zero digit
   shows as an empty dashed slot ("0 tens").
   Gestures: drag a card out of the stack (pull it out) or onto the stack (push it in); tap a card -> bubble (pull out /
   push in, one more, one less, colour); tap an empty slot -> put a card in; tap the stack -> pull apart, push together,
   words, blocks. The number is in the header (tap to change it on the keypad); the expanded form and the words are "?"
   until tapped. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, fmt, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const CW = 46, FS = 66, CG = 18, DG = 22, PAD = 14, TAB = 24, CH = 96, STY = 26, W0 = 1000;
  const ONE = { 6: 'million', 5: 'hundred thousand', 4: 'ten thousand', 3: 'thousand', 2: 'hundred', 1: 'ten', 0: 'one', '-1': 'tenth', '-2': 'hundredth', '-3': 'thousandth' };
  const name = (p, d) => d === 1 ? ONE[p] : ONE[p] + 's';
  const FILL = { 6: '#d9f3f5', 5: '#ffe2c2', 4: '#ead9ff', 3: '#d7f2d0', 2: '#ffd6d6', 1: '#cfe3ff', 0: '#fff3c4', '-1': '#f8d7ec', '-2': '#e2e8f0', '-3': '#fbe7c6' };
  const COLK = { m: 6, hth: 5, tth: 4, th: 3, h: 2, t: 1, o: 0, u: 0 };
  function placeOf(c) {
    if (typeof c === 'number') { if (c >= 1) return Math.round(Math.log10(c)); if (c > 0) return Math.round(Math.log10(c)); return null; }
    const s = String(c || '').trim(); if (!s) return null;
    if (/^\d+(\.\d+)?$/.test(s)) return placeOf(+s);
    const lo = s.toLowerCase().replace(/s$/, '');
    const W = { million: 6, 'hundred thousand': 5, 'ten thousand': 4, thousand: 3, hundred: 2, ten: 1, one: 0, tenth: -1, hundredth: -2, thousandth: -3 };
    if (W[lo] != null) return W[lo];
    if (s === 't') return -1; if (s === 'h') return -2; if (s === 'th') return -3;      // lower case: decimal places
    return COLK[lo] != null ? COLK[lo] : null;
  }
  // "347", 347, "1,000,000", "3.45" -> { di: {place: digit}, hi, dp }
  function parse(v) {
    const t = String(v == null ? '' : v).replace(/[,\s]/g, ''); const m = t.match(/^(\d*)(?:\.(\d+))?$/);
    if (!m || (!m[1] && !m[2])) return null;
    const ip = (m[1] || '0').replace(/^0+(?=\d)/, ''), dp = (m[2] || '').replace(/0+$/, '');
    if (ip.length > 7 || dp.length > 3) return { big: true };
    const di = {}; [...ip].forEach((c, i) => { di[ip.length - 1 - i] = +c; }); [...dp].forEach((c, i) => { di[-(i + 1)] = +c; });
    return { di, hi: ip.length - 1, dp: dp.length };
  }
  const D = (s, p) => s.di[p] || 0;
  const places = s => { const a = []; for (let p = s.hi; p >= -s.dp; p--) a.push(p); return a; };
  function numStr(s) {
    let ip = ''; for (let p = s.hi; p >= 0; p--) ip += D(s, p); ip = ip.replace(/^0+(?=\d)/, '') || '0';
    let dp = ''; for (let p = -1; p >= -s.dp; p--) dp += D(s, p);
    return fmt(+ip) + (dp ? '.' + dp : '');
  }
  const valStr = (p, d) => p >= 0 ? fmt(d * 10 ** p) : (d / 10 ** -p).toFixed(-p);
  const expanded = s => { const t = places(s).filter(p => D(s, p)).map(p => valStr(p, D(s, p))); return t.length ? t.join(' + ') : '0'; };
  const wordsOf = s => { let ip = 0; for (let p = s.hi; p >= 0; p--) ip = ip * 10 + D(s, p); let dp = ''; for (let p = -1; p >= -s.dp; p--) dp += D(s, p); dp = dp.replace(/0+$/, ''); return PB.words(ip, dp); };
  // the column grid: x of each place's digit (centre), the comma gaps and the decimal point
  function grid(s) {
    const X = {}, commas = []; let x = 0, pt = null;
    for (let p = s.hi; p >= -s.dp; p--) {
      X[p] = x + CW / 2; x += CW;
      if (p > 0 && p % 3 === 0) { commas.push(x + CG / 2); x += CG; }
      if (p === 0 && s.dp) { pt = x + DG / 2; x += DG; }
    }
    return { X, commas, pt, w: x };
  }
  // one card's shape and writing, with its left at x0 when ox is given (else on the stack's grid at ox = 0)
  function cardBox(s, G, p) {
    if (p >= 0) return { l: G.X[p] - CW / 2 - PAD, r: G.X[0] + CW / 2 + PAD, tabR: true };
    return { l: G.pt - DG / 2 - 2, r: G.X[p] + CW / 2 + PAD, tabR: false };
  }
  function cardSVG(s, G, p, dx, y, o = {}) {
    const d = D(s, p), b = cardBox(s, G, p), l = b.l + dx, r = b.r + dx, fill = s.col['c' + p] || FILL[p], ink = PB.inkOn(fill);
    const path = b.tabR ? `M${l} ${y}H${r}L${r + TAB} ${y + CH / 2}L${r} ${y + CH}H${l}Z` : `M${l} ${y}H${r}V${y + CH}H${l}Z`;
    let g = `<g class="pb-card${o.sel ? ' sel' : ''}" data-card="${p}"><path class="pb-cardb" d="${path}" style="fill:${fill}"/>`;
    const ask = s.ask === p && !o.shown;
    if (ask) g += `<text x="${(l + r) / 2}" y="${y + CH / 2 + 2}" font-size="${FS}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="pb-qt">?</text>`;
    else {
      const glyph = (x, c) => `<text x="${x + dx}" y="${y + CH / 2 + 2}" font-size="${FS}" text-anchor="middle" dominant-baseline="middle" font-weight="700" fill="${ink}">${c}</text>`;
      if (p >= 0) { for (let q = p; q >= 0; q--) g += glyph(G.X[q], q === p ? d : 0); G.commas.forEach((cx, i) => { const q = 3 * (G.commas.length - i); if (q <= p) g += glyph(cx, ','); }); }
      else { g += glyph(G.pt, '.'); for (let q = -1; q >= p; q--) g += glyph(G.X[q], q === p ? d : 0); }
    }
    return g + '</g>';
  }
  // pulled-apart layout: cards in place order, in rows
  function apartLayout(s, G, W) {
    const out = [], rowH = CH + 46 + (blocksOn(s) ? 70 : 0); let x = 40, y = STY + CH + 70 + (blocksOn(s) ? 70 : 0);
    places(s).forEach(p => {
      const b = cardBox(s, G, p), w = b.r - b.l + TAB;
      if (x + w > W - 30 && x > 40) { x = 40; y += rowH; }
      out.push({ p, dx: x - b.l, x, y, w: b.tabR ? w : w - TAB }); x += w + 34;
    });
    return { cards: out, bottom: (out.length ? out[out.length - 1].y : STY + CH + 70) + CH + 46 };
  }
  const blocksOn = s => !!s.blocks && s.hi <= 2 && !s.dp;
  function blocksSVG(p, d, x, y) {       // base-ten pictures over a card: hundreds, tens, ones (y = bottom)
    let g = '';
    for (let i = 0; i < d; i++) {
      if (p === 2) g += `<rect class="pb-blk" x="${x + i * 30}" y="${y - 54}" width="26" height="26"/>`;
      else if (p === 1) g += `<rect class="pb-blk" x="${x + i * 14}" y="${y - 60}" width="10" height="56"/>`;
      else g += `<rect class="pb-blk" x="${x + (i % 5) * 14}" y="${y - 30 + (i < 5 ? -16 : 0)}" width="10" height="10"/>`;
    }
    return g;
  }
  function made(ctx) {     // build mode feedback
    const s = ctx.s; if (s.target == null) return;
    const want = parse(s.target), now = numStr(s); if (!want || want.big) return;
    const inStack = places(s).every(p => !D(s, p) || !s.out[p]);
    if (now === numStr(Object.assign({}, s, { di: want.di }))) return ctx.toast('You made ' + now);
    if (!inStack) return;
    const bad = places(s).find(p => D(s, p) !== (want.di[p] || 0));
    if (bad != null) ctx.toast(`You made ${now}. Look at the ${ONE[bad]}s.`);
  }
  const def = {
    key: 'arrowcards', title: 'Place value arrow cards', icon: '🃏', place: 'tab', kit: 'Place value', headH: 0, winId: 'p-arrowcards',
    winW: (ctx, AW) => Math.min(AW * 0.6, 1000),
    init(cfg) {
      let v = cfg.n != null ? cfg.n : cfg.target != null ? 0 : 347, q = false, note = '';
      if (String(v).trim() === '?') { v = cfg.answer != null ? cfg.answer : 347; q = true; }
      let P = parse(v);
      if (!P || P.big) { if (P && P.big) note = 'Too big for this tool: ' + String(v); P = parse(347); }
      const s = { di: P.di, hi: P.hi, dp: P.dp, out: {}, words: !!cfg.words, blocks: !!cfg.blocks, note, ask: null, target: null };
      const want = cfg.target != null ? parse(cfg.target) : null;
      if (want && !want.big) { s.target = numStr(Object.assign({}, want, { col: {} })); s.di = {}; s.hi = Math.max(s.hi, want.hi); s.dp = Math.max(s.dp, want.dp); }
      (Array.isArray(cfg.cols) ? cfg.cols : []).forEach(c => { const p = placeOf(c); if (p == null) return; if (p >= 0) s.hi = Math.max(s.hi, Math.min(6, p)); else s.dp = Math.max(s.dp, Math.min(3, -p)); });
      if (cfg.ask != null) { const p = placeOf(cfg.ask); if (p != null && p <= s.hi && p >= -s.dp) s.ask = p; }
      if (cfg.split || s.target != null) places(s).forEach(p => { s.out[p] = true; });
      s.rev = { n: !q };
      return s;
    },
    fix(ctx) { const s = ctx.s; s.di = s.di || {}; s.out = s.out || {}; },
    read(ctx) {
      const s = ctx.s, out = [];
      if (s.target != null) out.push({ k: 't', label: 'Make', val: s.target });
      out.push({ k: 'n', label: s.target != null ? 'You made' : 'Number', val: numStr(s), big: s.target == null });
      out.push({ k: 'x', label: 'Expanded form', val: expanded(s), small: true });
      return out;
    },
    edit: {
      n: ctx => ({ title: 'Make a new number (up to 9,999,999)', value: numStr(ctx.s).replace(/,/g, ''), dot: W2.gradeNum(TK.util.grade()) >= 4 || ctx.s.dp > 0,
        ok: v => { const P = parse(String(v)); if (!P || P.big || v < 0) return false; const s = ctx.s, apart = places(s).every(p => !D(s, p) || s.out[p]);
          s.di = P.di; s.hi = Math.max(P.hi, 0); s.dp = P.dp; s.out = {}; if (apart) places(s).forEach(p => { s.out[p] = true; }); if (s.ask != null && (s.ask > s.hi || s.ask < -s.dp)) s.ask = null; },
        bad: 'Up to 7 digits, and 3 after the point' }),
    },
    note: ctx => ctx.s.note ? `<span>${esc(ctx.s.note)}</span>` : '',
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.ansB = JSON.stringify({ di: s.di, out: s.out }); if (s.target != null) { const w = parse(s.target); s.di = w.di; s.out = {}; } else places(s).forEach(p => { s.out[p] = true; }); }
      else if (s.ansB) { const b = JSON.parse(s.ansB); s.di = b.di; s.out = b.out; delete s.ansB; }
    },
    summary: ctx => { const s = ctx.s; return { n: numStr(s), digits: places(s).map(p => D(s, p)), out: places(s).filter(p => D(s, p) && s.out[p]), stacked: places(s).filter(p => D(s, p) && !s.out[p]), expanded: expanded(s), words: s.words ? wordsOf(s) : null, blocks: blocksOn(s), target: s.target, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geo(ctx) { const s = ctx.s, G = grid(s), W = Math.max(W0, G.w + 2 * PAD + 2 * TAB + 120), sx = (W - G.w) / 2, A = apartLayout(s, G, W); return { s, G, W, sx, A }; },
    draw(ctx) {
      const { s, G, W, sx, A } = this.geo(ctx), sel = ctx.sel && ctx.sel.p != null ? ctx.sel.p : null;
      let y = A.bottom + 20;
      let g = `<rect class="pb-stackz${ctx.sel && ctx.sel.stack ? ' hi' : ''}" data-stack="1" x="10" y="10" width="${W - 20}" height="${CH + 32}" rx="18"/>`;
      const inS = places(s).filter(p => D(s, p) && !s.out[p]);
      if (!inS.length) g += `<text class="w2-lab" x="${W / 2}" y="${STY + CH / 2}" font-size="26" text-anchor="middle" dominant-baseline="middle">Drag cards here to stack them</text>`;
      inS.filter(p => p >= 0).forEach(p => { g += cardSVG(s, G, p, sx, STY, { sel: sel === p, shown: ctx.shown('a') }); });
      inS.filter(p => p < 0).sort((a, b) => a - b).forEach(p => { g += cardSVG(s, G, p, sx, STY, { sel: sel === p, shown: ctx.shown('a') }); });
      g += `<text class="w2-lab" x="${W - 26}" y="${CH + 64}" font-size="20" text-anchor="end">${inS.length ? 'Stacked' : ''}</text>`;
      A.cards.forEach(c => {
        const d = D(s, c.p);
        if (d && s.out[c.p]) {
          if (blocksOn(s)) g += `<g pointer-events="none">${blocksSVG(c.p, d, c.x + 6, c.y - 8)}</g>`;
          g += cardSVG(s, G, c.p, c.dx, c.y, { sel: sel === c.p, shown: ctx.shown('a') });
          g += `<text class="w2-lab" x="${c.x + c.w / 2}" y="${c.y + CH + 24}" font-size="22" text-anchor="middle">${s.ask === c.p && !ctx.shown('a') ? '? ' + ONE[c.p] + 's' : d + ' ' + name(c.p, d)}</text>`;
        } else if (!d) {
          g += `<g class="pb-slot${sel === c.p ? ' sel' : ''}" data-slot="${c.p}"><rect x="${c.x}" y="${c.y}" width="${c.w}" height="${CH}" rx="12"/>` +
            `<text x="${c.x + c.w / 2}" y="${c.y + CH / 2}" font-size="24" text-anchor="middle" dominant-baseline="middle" font-weight="700">0 ${ONE[c.p]}s</text></g>`;
        }
      });
      // the expanded form and the words, written from the cards ("?" until tapped)
      const ex = expanded(s), exS = W1.fitSize(ex, W - 120, 46);
      g += `<text class="w2-lab" x="40" y="${y + 6}" font-size="22">Expanded form</text>`;
      g += W2.qbox(W / 2, y + 56, Math.min(W - 60, Math.max(140, ex.length * exS * 0.6 + 40)), 76, 'x', ctx.shown('x'), ex, exS);
      y += 110;
      if (s.words) { const w = wordsOf(s), wS = W1.fitSize(w, W - 120, 36); g += W2.qbox(W / 2, y + 40, Math.min(W - 60, Math.max(140, w.length * wS * 0.6 + 40)), 64, 'w', ctx.shown('w'), w, wS); y += 90; }
      const H = y + 10;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Arrow cards for ${esc(numStr(s))}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-card], [data-slot], [data-stack], .w2-q',
    partLabel: (ctx, el) => { if (el.dataset.stack) return 'The stack of cards'; if (el.dataset.q) return el.dataset.q === 'x' ? 'Expanded form' : 'Words'; const p = +(el.dataset.card || el.dataset.slot); const d = D(ctx.s, p); return d ? `Card ${valStr(p, d)}` : `Empty ${ONE[p]}s place`; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-card]'); return c ? 'c' + c.dataset.card : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    pull(ctx, p, out) { const s = ctx.s; s.out[p] = out; const d = D(s, p); if (out && d && s.ask !== p) ctx.toast(`The ${d} is worth ${valStr(p, d)}: ${d} ${name(p, d)}`); },
    setD(ctx, p, d) { const s = ctx.s; if (d) s.di[p] = d; else delete s.di[p]; },
    cardActs(ctx, p) {
      const s = ctx.s, d = D(s, p); if (!d) return this.slotActs(ctx, p);
      ctx.sel = { p };
      const out = !!s.out[p], v = valStr(p, d);
      return { title: `The card ${s.ask === p && !ctx.shown('a') ? '?' : v}`, acts: [
        out ? { id: 'push', ic: 'join', label: 'Push it in', hint: 'Or drag it onto the stack', pri: true, run: () => { this.pull(ctx, p, false); } }
          : { id: 'pull', ic: 'split', label: 'Pull it out', hint: 'Or drag it out of the stack', pri: true, run: () => { this.pull(ctx, p, true); } },
        { id: 'more', ic: 'plus', label: 'One more ' + ONE[p], hint: d < 9 ? 'Makes it ' + valStr(p, d + 1) : '9 is the most', dis: d >= 9, why: 'A place holds 9 at most', run: () => { this.setD(ctx, p, d + 1); } },
        { id: 'less', ic: 'minus', label: 'One less ' + ONE[p], hint: d > 1 ? 'Makes it ' + valStr(p, d - 1) : 'Leaves 0 ' + ONE[p] + 's', close: d === 1, run: () => { this.setD(ctx, p, d - 1); } },
        W2.colAct(() => s.col['c' + p] || null, c => this.setCol(ctx, 'c' + p, c), 'Colour this card')] };
    },
    slotActs(ctx, p) {
      const s = ctx.s; ctx.sel = { p };
      return { title: `0 ${ONE[p]}s`, acts: [
        { id: 'put', ic: 'plus', label: 'Put in 1 ' + ONE[p], hint: 'The place is empty: 0 ' + ONE[p] + 's', pri: true, close: true, run: () => { this.setD(ctx, p, 1); s.out[p] = true; } },
        { id: 'together', ic: 'join', label: 'Push them together', hint: 'Stack the cards into one number', run: () => { places(s).forEach(q => { s.out[q] = false; }); made(ctx); } }] };
    },
    stackActs(ctx) {
      const s = ctx.s, ps = places(s).filter(p => D(s, p)); ctx.sel = { stack: true };
      return { title: numStr(s), acts: [
        { id: 'apart', ic: 'split', label: 'Pull apart', hint: 'See the value of each digit', pri: true, dis: ps.every(p => s.out[p]), why: 'The cards are apart', run: () => { ps.forEach(p => { s.out[p] = true; }); } },
        { id: 'together', ic: 'join', label: 'Push together', hint: 'The zeros hide under the digits', dis: ps.every(p => !s.out[p]), why: 'The cards are stacked', run: () => { ps.forEach(p => { s.out[p] = false; }); made(ctx); } },
        { id: 'words', ic: 'pencil', label: s.words ? 'Hide the words' : 'Write it in words', hint: 'The number in words, under the cards', run: () => { s.words = !s.words; } },
        { id: 'blocks', ic: 'make', label: s.blocks ? 'Hide the blocks' : 'Show base-ten blocks', hint: 'Blocks over the cards, up to 999', dis: s.hi > 2 || s.dp > 0, why: 'Blocks show numbers up to 999', run: () => { s.blocks = !s.blocks; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const q = el.closest && el.closest('.w2-q'), c = el.closest && el.closest('[data-card]'), sl = el.closest && el.closest('[data-slot]');
      if (q) { const k = q.dataset.q; if (!ctx.shown(k)) return ctx.act(() => { ctx.s.rev[k] = true; }); return ctx.act(() => { ctx.s.rev[k] = false; ctx.s.all = false; }); }
      if (c) { const p = +c.dataset.card; if (ctx.s.ask === p && !ctx.shown('a')) return ctx.act(() => { ctx.s.rev.a = true; }); ctx.sel = { p }; ctx.draw(); return ctx.bubble(at, () => this.cardActs(ctx, p)); }
      if (sl) { const p = +sl.dataset.slot; ctx.sel = { p }; ctx.draw(); return ctx.bubble(at, () => this.slotActs(ctx, p)); }
      if (el.closest && el.closest('[data-stack], svg')) { ctx.sel = { stack: true }; ctx.draw(); return ctx.bubble(at, () => this.stackActs(ctx)); }
    },
    mount(ctx) {
      const zone = p => p[1] < CH + 46 ? 'stack' : 'apart';
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-card]'); return c ? { p: +c.dataset.card } : null; },
        lift: (ref, on) => { ctx.v.box.querySelectorAll(`[data-card="${ref.p}"]`).forEach(e => e.classList.toggle('sel', on)); },
        over: (ref, p) => { const z = zone(p), out = !!ctx.s.out[ref.p]; ctx.v.box.querySelector('.pb-stackz').classList.toggle('hi', z === 'stack' && out);
          return z === 'stack' ? (out ? { text: 'Push it in', go: true } : null) : (!out ? { text: 'Pull it out', go: true } : null); },
        drop: (ref, p) => { const z = zone(p), out = !!ctx.s.out[ref.p];
          if (z === 'stack' && out) return ctx.act(() => { this.pull(ctx, ref.p, false); made(ctx); });
          if (z === 'apart' && !out) return ctx.act(() => { this.pull(ctx, ref.p, true); });
          ctx.draw(); },
      });
    },
    // screen points for help, coach and tests
    cardC(ctx, p) { const { s, G, sx, A } = this.geo(ctx); if (p == null) p = places(s).find(q => D(s, q)); if (p == null) return null; const b = cardBox(s, G, p);
      if (!s.out[p]) return P2S(ctx, sx + (p >= 0 ? G.X[p] : G.X[p]), STY + CH / 2); const c = A.cards.find(x => x.p === p); return P2S(ctx, c.dx + (b.l + b.r) / 2, c.y + CH / 2); },
    slotC(ctx, p) { const { A } = this.geo(ctx), c = A.cards.find(x => x.p === p); return c ? P2S(ctx, c.x + c.w / 2, c.y + CH / 2) : null; },
    stackC(ctx) { const { W } = this.geo(ctx); return P2S(ctx, W - 50, STY + 14); },
    apartC(ctx) { const { W, A } = this.geo(ctx); return P2S(ctx, W - 80, Math.max(STY + CH + 110, A.bottom - 40)); },
    help: [
      { demo: 'tap', say: 'Tap a card. A bubble shows what you can do.', show: ctx => ({ tap: true, pts: [def.cardC(ctx)] }) },
      { demo: 'drag', say: 'Drag a card out of the stack. See its zeros.', show: ctx => ({ pts: [def.cardC(ctx), def.apartC(ctx)] }) },
      { demo: 'drag', say: 'Drag the cards back onto the stack. The zeros hide.', show: ctx => ({ pts: [def.apartC(ctx), def.stackC(ctx)] }) },
      { demo: 'tap', say: 'Tap the stack to pull apart or push together.', show: ctx => ({ tap: true, pts: [def.stackC(ctx)] }) },
      { demo: 'field', say: 'Tap the ? to see the expanded form.', show: ctx => ({ tap: true, pts: [elC(ctx, '.w2-q[data-q="x"]')] }) },
      { demo: 'field', say: 'Tap the number to make a new number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "What is the 4 worth?" A student taps the 4 and pulls its card out: 40, 4 tens.',
      'Push the cards together and ask "Where did the zeros go?" They hide under the digits.',
      'With a zero digit (307) the empty slot shows "0 tens": the zero holds the place.',
      'Tap the stack for the words or base-ten blocks (up to 999).'],
    coach: [
      { at: ctx => { const p = def.cardC(ctx); return p ? { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 } : null; }, say: 'Tap a card to see what you can do.', side: 'below' },
      { at: ctx => { const p = def.stackC(ctx); return p ? R2S(ctx, 10, 10, 200, CH + 32) : null; }, say: 'Drag cards in and out of the stack.', side: 'below' },
      HELPBTN],
    parse, numStr,
  };
  TK.define(def);
})();
