/* Kit tool: arrowcards (Place value arrow cards, planned tool batch B). Set-up keys:
     n (the number: 347, "5462", "1,000,000", "3.45"; "?" takes answer), split (true: start pulled apart), words (true: the
     words line shows), cols (places to offer: ["H","T","O"], also "Th", "TTh", "HTh", "M", "t", "h", "th" or the words),
     target (build mode: the cards start empty and the class makes this number), blocks (true: base-ten pictures over the
     pulled-apart cards, up to 999), ask (a place whose card shows "?": "T", "tens", 10 ...), answer, label.
   The lessons use { n, split: true } and { n } (up to 9,999,999). Up to 7 whole places and 3 decimal places; anything
   bigger opens with 347 and a note. One card per place: each card's length matches its place, whole cards line up by their
   arrow at the ones, decimal cards (plain, no arrow) at the decimal point, so stacked they read as the number. Pulled apart, a zero digit
   shows as an empty dashed slot ("0 tens").
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a card = pull it out of the stack (or push it back in);
   it is picked, so its place's − / + is under the picture; tap a "?" card = it shows (tap again: the ? comes back); tap
   an empty slot = put in 1 of that place; tap the expanded form or the words "?" = it shows (again: hides). Drag a card out
   of the stack or onto it. Under the picture: the picked place's digit − / + (Ones, Tens ...) and Pull apart / Push
   together; the Number "?" when the number is the problem's answer. Behind the gear: Places − / +, Decimal places − / +,
   Write it in words, Base-ten blocks, Clear. Build mode puts "Make 4,062" in the note. Show steps: pull apart, each
   card's value, then the expanded form and the number. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, fmt, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  // CW (a digit's column) is wider than a digit and a whole card starts only PADL left of its digit, so stacked cards never
  // cover the digit (or the comma) before them; CG is the comma's gap between the periods (audit 18 Dec: 2,046,143 read as
  // an unreadable strip)
  const CW = 64, FS = 66, CG = 34, DG = 22, PAD = 14, PADL = 6, TAB = 24, CH = 96, STY = 26, W0 = 1000;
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
    if (p >= 0) return { l: G.X[p] - CW / 2 - PADL, r: G.X[0] + CW / 2 + PAD, tabR: true };
    return { l: G.pt - DG / 2 - 2, r: G.X[p] + CW / 2 + PAD, tabR: false };
  }
  function cardSVG(s, G, p, dx, y, o = {}) {
    const d = D(s, p), b = cardBox(s, G, p), l = b.l + dx, r = b.r + dx, fill = s.col['c' + p] || FILL[p], ink = PB.inkOn(fill);
    const edge = s.keep && !o.copy ? '' : (s.win || []).includes(p) ? ';stroke:#1857b8;stroke-width:7' : (s.lit || []).includes(p) ? ';stroke:#e8820c;stroke-width:7' : '';
    const path = b.tabR ? `M${l} ${y}H${r}L${r + TAB} ${y + CH / 2}L${r} ${y + CH}H${l}Z` : `M${l} ${y}H${r}V${y + CH}H${l}Z`;
    let g = `<g class="pb-card${o.sel ? ' sel' : ''}" data-card="${p}"><path class="pb-cardb" d="${path}" style="fill:${fill}${edge}"/>`;
    const ask = (s.ask === p && !o.shown) || ((s.hide || []).includes(p) && !(s.keep && !o.copy));
    const boxes = ask && s.keep && (p > 0 || p < -1) && o.copy;      // the digit and an empty box for each 0 (ones and tenths have none: "?")
    if (boxes) {
      const glyph = (x, c) => `<text x="${x + dx}" y="${y + CH / 2 + 2}" font-size="${FS}" text-anchor="middle" dominant-baseline="middle" font-weight="700" fill="${ink}">${c}</text>`, box = q => `<rect class="pb-zero" x="${G.X[q] + dx - 23}" y="${y + 18}" width="46" height="${CH - 36}" rx="8"/>`;
      if (p > 0) { g += glyph(G.X[p], d); for (let q = p - 1; q >= 0; q--) g += box(q); G.commas.forEach((cx, i) => { if (3 * (G.commas.length - i) <= p) g += glyph(cx, ','); }); }
      else { g += glyph(G.pt, '.'); for (let q = -1; q > p; q--) g += box(q); g += glyph(G.X[p], d); }
    } else if (ask) g += `<text x="${(l + r) / 2}" y="${y + CH / 2 + 2}" font-size="${FS}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="pb-qt">?</text>`;
    else {
      const glyph = (x, c) => `<text x="${x + dx}" y="${y + CH / 2 + 2}" font-size="${FS}" text-anchor="middle" dominant-baseline="middle" font-weight="700" fill="${ink}">${c}</text>`;
      if (p >= 0) { for (let q = p; q >= 0; q--) g += glyph(G.X[q], q === p ? d : 0); G.commas.forEach((cx, i) => { const q = 3 * (G.commas.length - i); if (q <= p) g += glyph(cx, ','); }); }
      else { g += glyph(G.pt, '.'); for (let q = -1; q >= p; q--) g += glyph(G.X[q], q === p ? d : 0); }
    }
    return g + '</g>';
  }
  // pulled-apart layout: cards in place order, in rows, each row centred
  const cardW = (s, G, p) => { const b = cardBox(s, G, p); return b.r - b.l + (b.tabR ? TAB : 0); };
  // in Show me a zero place has no slot, except when the step is about it
  const slotLit = s => !!s.plain && (s.lit || []).some(p => !D(s, p) && places(s).includes(p));
  function apartLayout(s, G, W) {
    if (s.one) { const p = places(s).find(q => D(s, q) ? s.out[q] : (s.lit || []).includes(q)), y = STY + CH + 52; if (p == null) return { cards: [], bottom: y + CH + 56 }; const b = cardBox(s, G, p), sx = (W - G.w) / 2; return { cards: [{ p, dx: sx, x: sx + b.l, y, w: cardW(s, G, p) }], bottom: y + CH + 56 }; }
    const rowsA = [[]], rowH = CH + 56 + (blocksOn(s) ? 70 : 0); let x = 40;
    // all pushed together: no pulled-apart places (the stack draws as big as the room allows); one card out: every place
    // keeps its spot (so the cards do not jump about), a zero place as a "0 tens" slot
    const anyOut = places(s).some(p => D(s, p) && s.out[p]);
    (anyOut || slotLit(s) ? places(s).filter(p => !s.plain || D(s, p) || (s.lit || []).includes(p)) : []).forEach(p => { const w = cardW(s, G, p); if (x + w > W - 30 && x > 40) { rowsA.push([]); x = 40; } rowsA[rowsA.length - 1].push([p, w]); x += w + 34; });
    const out = []; let y = STY + CH + 52 + (blocksOn(s) ? 70 : 0);
    rowsA.forEach((r, i) => {
      const tot = r.reduce((a, c) => a + c[1], 0) + 34 * (r.length - 1); let xx = Math.max(40, (W - tot) / 2);
      if (i) y += rowH;
      r.forEach(([p, w]) => { const b = cardBox(s, G, p); out.push({ p, dx: xx - b.l, x: xx, y, w }); xx += w + 34; });
    });
    return { cards: out, bottom: (out.length ? out[out.length - 1].y : STY + CH + 52) + CH + 56 };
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
  const CAP = p => { const w = ONE[p] + 's'; return w[0].toUpperCase() + w.slice(1); };
  // the place the − / + is for: the picked card or slot, else the "?" card, else the ones (or the lowest place)
  const curP = (ctx) => { const s = ctx.s, sp = ctx.sel && ctx.sel.p; if (sp != null && sp <= s.hi && sp >= -s.dp) return sp; return s.ask != null ? s.ask : 0; };
  const askHid = (ctx, p) => (ctx.s.ask === p && !ctx.shown('a')) || (ctx.s.hide || []).includes(p);
  const PV = () => TK.defs.pvchart, topOf = s => { for (let p = s.hi; p > 0; p--) if (D(s, p)) return p; return 0; };
  /* ---------------- Show me (22 Dec): the value of a digit, the parts of a number, the parts put together, what number?,
     more and less, × and ÷ by 10, rounding, words: PV.placeRead, the same words as the place value chart and the blocks.
     One card a step comes out of the stack; the card that is the answer keeps its "?" until the last step, then it is
     outlined blue. s.keep (the value or the place of a digit, the parts of a number, and every "Tap it"): the number stays whole in the stack, the
     digit is outlined, and a copy of its card stands under it with a box for each 0 that is still to find. s.hide: cards with "?"; s.lit: outlined orange; s.win: outlined blue; s.plain: no expanded form box */
  const setNum = (S, v) => { const P = parse(v); S.di = P.di; S.hi = P.hi; S.dp = P.dp; S.ask = null; S.words = false; S.out = {}; S.hide = []; S.lit = []; S.win = []; S.plain = true; S.one = false; S.keep = false; S.big = null; S.flat = false; return P; };
  function demo(ctx, P) {
    if (!ctx.start || !PV()) return null;
    const S0 = JSON.parse(ctx.start); let pl = plan(S0, P || {}); if (!pl && !S0.note && S0.target == null) { const K = PV().placeMore(P, numStr(S0)); pl = K && !PV().placeRead(P, numStr(S0)) ? cardPlan(K.kind === 'places' ? Object.assign({}, K, { kind: 'parts' }) : K) : null; } if (!pl) return null;
    // no card ever comes out of the stack: the stack is the whole picture (big, in the middle), with no empty room under it
    try { const T = JSON.parse(ctx.start), seen = pl.steps.map(x => { x.run(T); return places(T).some(p => (D(T, p) && T.out[p]) || (!D(T, p) && slotLit(T) && T.lit.includes(p))) || T.one; }); if (!seen.some(Boolean)) pl.steps.forEach(x => { const f = x.run; x.run = S => { f(S); S.flat = true; }; }); } catch (e) { /* the usual picture */ }
    return cardHands({ eq: PV().fitRow(ctx, pl.eq), steps: pl.steps.map((st, i) => Object.assign(st, { anim: moveCards(i) })) }, S0);
  }
  /* Try it, one step at a time: tap the digit's card in the stack (it comes out), push the cards together (tap each card); the
     values and the places are boxes. At most 2 moves a problem. */
  const cln = x => JSON.parse(JSON.stringify(x));
  function cardHands(d, S0) {
    const HD = TK.hand; if (!d || !HD) return d; const L = []; let S = cln(S0);
    d.steps.forEach((x, k) => {
      const A = cln(S); try { x.run(S); } catch (e) { return; } const Z = cln(S), nz = s => places(s).filter(p => D(s, p)), out = s => nz(s).filter(p => s.out[p]), h = String(x.say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), w = HD.text(h.replace(/<br>/g, ' ')).replace(/\s+/g, ' ').trim(), lit = (Z.lit || []).filter(p => D(Z, p)); let m;
      if (/^Push the cards together/.test(w) && k && out(A).length > 1) L.push({ k, t: 'push', w: 4, Z: A, ps: out(A), ask: h.replace(/^Push the cards together\./, 'Push the cards together. Tap each card.').replace(/<span class="dm-a">([\d.,]+)<\/span>/, '[[$1]]') });
      else if (!k && (m = w.match(/^Show ([\d.,]+)(?=[: ])/)) && numStr(Z) === m[1] && nz(Z).length > 1 && nz(Z).length < 6 && !out(Z).length) L.push({ k, t: 'push', w: 2, Z: Object.assign(cln(Z), { flat: false, one: false, lit: [], win: [], hide: [], out: Object.fromEntries(nz(Z).map(p => [p, true])) }), ps: nz(Z), run: 1, ask: `Make <span class="dm-y">${m[1]}</span>.<br>Push the cards together. Tap each card.` });
      else if (lit.length === 1 && Z.out[lit[0]] && !/dm-a"/.test(h) && nz(Z).length > 1 && (!k || (!A.out[lit[0]] && D(A, lit[0]) === D(Z, lit[0]))) && /\bplace\b/.test(w)) { const p = lit[0], dg = D(Z, p), dup = nz(Z).filter(q => D(Z, q) === dg).length > 1;
        const B = cln(k ? A : Z); if (!k) { B.out = {}; B.lit = []; B.hide = []; B.win = []; } B.keep = true; L.push({ k, t: 'pick', w: 3, Z: B, p, hide: (Z.hide || []).includes(p), one: Z.one, ask: /^Find the \d/.test(w) && !dup ? `Find the <span class="dm-o">${dg}</span>. Tap it.` : `Which digit is in the ${ONE[p]}s place? Tap it.` }); }
    });
    let pk = 0; L.sort((a, b) => b.w - a.w || a.k - b.k).filter(m => m.t !== 'pick' || (!d.steps.some(x => /^Find the/.test(HD.text(x.say))) ? pk++ < 1 : true)).slice(0, 2).forEach(m => { d.steps[m.k].try = cardTry(m); });
    d.steps.forEach((x, k) => { if ('try' in x) return; const h = String(x.say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), a = HD.wordAsk(x.say) || valueAsk(h) || HD.ask(x.say); if (a && a.includes('[[')) x.try = { ask: a, open: k ? null : S => { x.run(S); S.hide = [...new Set([...(S.hide || []), ...(S.lit || [])])].filter(p => D(S, p)); } }; });
    return d;
  }
  // "5 tens is 50." / "4 tens: that is 40." / "50 is 5 tens. Put 5 in the tens place.": the value (or how many) is a box
  function valueAsk(h) {
    if (/dm-a"/.test(h) || /[+×÷=]/.test(TK.hand.text(h))) return null; const U = '(?:ones?|tens?|hundreds?|thousands?|ten thousands?|hundred thousands?|millions?|tenths?|hundredths?|thousandths?)', T = '(?:<[^>]+>)?', m = h.match(new RegExp(`^${T}[\\d.,]+${T} is ${T}(\\d)${T} (${U})\\. Put ${T}\\1`)); if (m) return h.replace(/ Put (?:<[^>]+>)?\d[\s\S]*$/, '').replace(new RegExp(` is (${T})(\\d)`), ' is $1[[$2]]');
    let n = 0; const r = h.replace(new RegExp(`(\\d${T} ${U}${T}(?: is|: that is) ${T})([\\d,]*\\d(?:\\.\\d+)?)(?=${T}(?:\\.(?!\\d)|$))`, 'g'), (z, a, b) => { n++; return `${a}[[${b}]]`; }); return n ? r : null;
  }
  function cardTry(m) {
    return { move: true, m, ask: m.ask, start: S => { Object.assign(S, cln(m.Z)); S.rev = {}; S.tm = { t: 'cards', at: null }; },
      next: c => c._hand.findIndex(x => x.q === (m.t === 'pick' ? m.p : x.q) && x.f),
      check: S => { if (m.t === 'pick') return S.tm.at === m.p ? true : S.tm.at == null ? 'Tap a digit. Its card comes out.' : `That is the ${D(S, S.tm.at)} in the ${ONE[S.tm.at]}s place. Look again.`;
        return m.ps.every(p => !S.out[p]) ? true : m.ps.every(p => S.out[p]) ? 'Tap a card. It goes into the stack.' : 'Some cards are still apart.'; } };
  }
  function cardPaint(ctx, g) {
    const HD = TK.hand; if (!HD || !HD.on(ctx)) return; const t = ctx.dplan.steps[ctx.tr.k].try, m = t && t.m; if (!m) return; const { s, G, sx, A } = g, T = [];
    if (m.t === 'push') A.cards.forEach(c => { if (D(s, c.p) && s.out[c.p]) T.push({ q: c.p, b: [c.x - 7, c.y - 7, c.w + 14, CH + 14], k: 'ring', l: 'Push this card in', f: () => { s.out[c.p] = false; } }); });
    else places(s).forEach(p => { if (!D(s, p)) return; const at = s.tm.at === p; if (at) { const c = A.cards.find(z => z.p === p), f = () => { s.tm.at = null; s.out[p] = false; s.hide = []; s.lit = []; s.one = false; }; if (c) T.push({ q: p, b: [c.x - 7, c.y - 7, c.w + 14, CH + 14], k: 'hit', l: 'Put it back', f }); T.push({ q: p, b: [sx + G.X[p] - CW / 2 + 2, STY - 6, CW - 4, CH + 12], k: 'hit', l: 'Put it back', f }); return; } if (s.out[p]) return;
      T.push({ q: p, b: [sx + G.X[p] - CW / 2 + 2, STY - 6, CW - 4, CH + 12], k: 'ring', quiet: s.tm.at != null, l: `The ${D(s, p)}`, f: () => { places(s).forEach(z => { s.out[z] = false; }); s.tm.at = p; s.out[p] = true; s.lit = [p]; s.hide = m.hide ? [p] : []; s.one = true; s.flat = false; } }); });
    HD.show(ctx, T);
  }
  function plan(S0, P) {
    if (S0.note || S0.target != null) return null;
    const n = numStr(S0), K = PV().placeRead(P, n); if (K) return ['ten', 'mul', 'pct'].includes(K.kind) ? null : cardPlan(K);
    const val = +n.replace(/,/g, ''), nz = places(S0).filter(p => D(S0, p)); if (P.ex || !nz.length || nz.length > 7 || !PV().canRead(P, val)) return null;
    // what number?: one card a step (5 or more: 2 or 3 cards a step), then push them together
    const E = TK.EQ, gs = nz.length <= 4 ? nz.map(p => [p]) : [nz.slice(0, Math.ceil(nz.length / 2)), nz.slice(Math.ceil(nz.length / 2))], z = places(S0).filter(p => !D(S0, p) && p < topOf(S0));
    const ways = nz.map(p => `${D(S0, p)} ${name(p, D(S0, p))}`), join = L => L.length < 3 ? L.join(' and ') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
    const steps = gs.map((g, i) => ({ say: g.map(p => `${SPY(D(S0, p))} ${name(p, D(S0, p))} is ${valStr(p, D(S0, p))}.`).join('<br>'), run: S => { setNum(S, n); const seen = gs.slice(0, i + 1).flat(); nz.forEach(p => { S.out[p] = true; }); S.hide = nz.filter(p => nz.length === 1 || !seen.includes(p)); S.lit = g; } }));
    // one card (6,000): its place first, its value is the answer
    if (nz.length === 1) steps[0].say = `${SPY(D(S0, nz[0]))} is in the ${ONE[nz[0]]}s place.`;
    steps.push({ say: `${nz.length > 1 ? 'Push the cards together.' : ''}${z.length ? ` ${nz.length > 1 ? 'The 0 holds the' : 'Write 0 for the'} ${join(z.map(p => ONE[p] + 's'))} place${z.length > 1 ? 's' : ''}.` : ''}<br>The number is ${SPA(n)}.` + E.end('Each digit tells how many are in its place.', `${join(ways)} is ${E.b(n)}.`), run: S => { setNum(S, n); S.win = nz; } });
    return { eq: done => nz.length === 1 ? `${E.g(D(S0, nz[0]))}<span class="eq-w">${name(nz[0], D(S0, nz[0]))}</span><span class="eq-op">=</span>${E.a(n, done)}` : nz.map(p => E.g(valStr(p, D(S0, p)))).join(E.op('+')) + `<span class="eq-op">=</span>${E.a(n, done)}`, steps };
  }
  const SPY = x => `<span class="dm-y">${x}</span>`, SPA = x => `<span class="dm-a">${x}</span>`;
  // one card out, the others in the stack: it stands under its own place
  const lay1 = S => { const o = places(S).filter(p => D(S, p) ? S.out[p] : S.lit.includes(p)); return o.length === 1 && places(S).filter(p => D(S, p)).length > 1; };
  // one placeRead plan in cards
  function cardPlan(K) {
    if (K.kind === 'where' && K.steps.length > 2 && K.steps[1].lit.length > 1) K = Object.assign({}, K, { steps: [K.steps[0], K.steps[K.steps.length - 1]] });      // the cards already show how big each place is
    let now = K.v; const N = K.steps.length;
    if (K.steps.some(d => d.v && (!parse(d.v) || parse(d.v).big)) || !parse(K.v) || parse(K.v).big) return null;
    const steps = K.steps.map((d, i) => {
      const was = parse(now), v = now = d.v || now, last = i === N - 1, all = K.kind;
      return { say: d.say, run: S => {
        const w = setNum(S, v); if (d.cells) Object.keys(d.cells).forEach(p => { if (d.cells[p] > 0 && d.cells[p] < 10) S.di[p] = d.cells[p]; }); const ps = places(S).filter(p => D(S, p)), lit = (d.lit || []).filter(p => p <= S.hi && p >= -S.dp), ch = ps.filter(p => w.di[p] !== (was.di[p] || 0));
        if (all === 'join') { ps.forEach(p => { S.out[p] = !last; }); S.lit = lit; S.win = last ? ps : []; }
        else if (all === 'parts' || all === 'value') { const miss = K.steps[N - 1].blue === 'all' ? ps : K.steps[N - 1].blue || []; if (all === 'parts') { const seen = K.steps.slice(0, i + 1).flatMap(x => x.lit || []); ps.forEach(p => { S.out[p] = last || seen.includes(p); }); } else [].concat(lit, miss.length > 1 && last ? miss : []).forEach(p => { S.out[p] = true; });
          S.lit = last ? [] : lit; S.hide = last ? [] : miss.filter(p => S.out[p]); if (last) { S.win = miss; if (all === 'value') miss.forEach(p => { S.out[p] = true; }); }
          if (all === 'value') { const tx = TK.hand.text(d.say.replace(/<br>/g, ' ')); S.keep = true; S.hide = S.hide.filter(p => !new RegExp(`(?<![\\d.,])${valStr(p, D(S, p)).replace(/\./g, '\\.')}(?!\\d|[.,]\\d)`).test(tx)); } }
        else if (all === 'count' || all === 'words') { const seen = last ? ps : K.steps.slice(0, i + 1).flatMap(x => x.lit || []); seen.forEach(p => { S.out[p] = !(last && all === 'words'); }); S.lit = last ? [] : lit; S.win = last && all === 'count' ? ps : []; }
        else if (all === 'many') { if (last) S.win = ps; else if (i) { lit.forEach(p => { S.out[p] = true; }); S.lit = lit; } }
        else if (all === 'round' && i === 1) S.lit = [];
        else if (last) S.win = all === 'times' || all === 'name' ? [] : (d.blue === 'all' ? ps : d.blue || []).filter(p => D(S, p));
        else if (d.hideNew) { S.lit = lit; (all === 'change' ? ch : ps).forEach(p => { S.out[p] = true; }); S.hide = all === 'change' && ch.length ? ch : ps; }
        else { lit.forEach(p => { S.out[p] = true; }); S.lit = lit; if (all === 'shift' || all === 'tens') ps.forEach(p => { S.out[p] = true; }); }
        if (/^(where|parts|count|words)$/.test(all)) S.keep = true;
        S.one = lay1(S);
      } };
    });
    return { eq: K.eq || (() => ''), steps };
  }
  /* what moved in a step (tk/motion.js on the end picture): a card slides from where it was (out of the stack, or back into
     it), a new card comes in, a card that stays and is asked about is ringed */
  function moveCards(i) {
    return ctx => {
      const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), st = ctx.stp; if (!Mo || !svg || !st) return null;
      const A = JSON.parse(st.base); A.out = A.out || {}; A.col = A.col || {}; for (let k = 0; k < i; k++) { const f = st.list[k].run; if (f) f(A); }
      const at = s => { const g = def.geo({ s, room: ctx.room ? () => ctx.room() : null, z: ctx.z }), o = {}; places(s).filter(p => D(s, p)).forEach(p => { const c = s.out[p] && g.A.cards.find(x => x.p === p); o[p] = c ? [c.dx, c.y] : [g.sx, STY]; }); return o; };
      const a = at(A), b = at(ctx.s), q = Mo.seq(svg), el = p => [...svg.querySelectorAll(`[data-card="${p}"]`)].pop(), B = ctx.s; let n = 0;
      const fresh = [], mv = []; Object.keys(b).sort((x, y) => y - x).forEach(p => { if (!el(p)) return; if (!i || a[p] == null || D(A, p) !== D(B, p)) fresh.push(p); else if (Math.abs(a[p][0] - b[p][0]) + Math.abs(a[p][1] - b[p][1]) > 3) mv.push(p); });
      if (!i && fresh.length) { q.fade(fresh.map(el)); const o = fresh.filter(p => B.out[p]); if (o.length < fresh.length) { q.wait(150); } }
      const down = mv.filter(p => Math.abs(a[p][1] - b[p][1]) > 3); mv.forEach(p => { q.move(el(p), { dx: a[p][0] - b[p][0], dy: a[p][1] - b[p][1], ms: 800, with: n++ > 0 }); });
      if (i && fresh.length) { q.appear(fresh.map(el), { gap: 260 }); n++; }
      const lit = (B.lit || []).map(p => [...svg.querySelectorAll(`[data-card="${p}"] .pb-cardb, [data-slot="${p}"] rect`)].pop()).filter(Boolean); if (lit.length && !down.length) q.ring(lit, { gap: 600, pad: 5, sw: 7 });
      const win = (B.win || []).map(p => [...svg.querySelectorAll(`[data-card="${p}"] .pb-cardb`)].pop()).filter(Boolean); if (win.length && !fresh.length) q.fade(win);
      return q.play();
    };
  }
  const def = {
    demo,
    // the set-up holds the answer of 9 × 40, 7,000 ÷ 10 or 10 more than 46: open with the number to start from
    fromProb(cfg, P) {
      if (!cfg || cfg.n == null || cfg.n === '?' || cfg.target != null || !PV()) return null;
      const w = parse(cfg.n); if (!w || w.big) return null;
      const n = numStr(Object.assign({}, w)), K = PV().placeRead(P, n); if (!K || !['shift', 'tens', 'change'].includes(K.kind) || K.v === n) return null;
      const o = Object.assign({}, cfg, { n: K.v }); delete o.ask; return o;
    },
    key: 'arrowcards', title: 'Place value arrow cards', icon: '🃏', place: 'tab', kit: 'Place value', headH: 0, fluid: 'both', winId: 'p-arrowcards',
    winW: (ctx, AW) => Math.min(AW * 0.6, 1000),
    init(cfg) {
      let v = cfg.n != null ? cfg.n : cfg.target != null ? 0 : 347, q = false, note = '';
      if (String(v).trim() === '?') { v = cfg.answer != null ? cfg.answer : 347; q = true; }
      let P = parse(v);
      if (!P || P.big) { if (P && P.big) note = 'Too big for this tool: ' + String(v); P = parse(347); }
      const s = { di: P.di, hi: P.hi, dp: P.dp, out: {}, words: !!cfg.words, blocks: !!cfg.blocks, note, ask: null, target: null, q };
      const want = cfg.target != null ? parse(cfg.target) : null;
      if (want && !want.big) { s.target = numStr(Object.assign({}, want, { col: {} })); s.di = {}; s.hi = Math.max(s.hi, want.hi); s.dp = Math.max(s.dp, want.dp); }
      (Array.isArray(cfg.cols) ? cfg.cols : []).forEach(c => { const p = placeOf(c); if (p == null) return; if (p >= 0) s.hi = Math.max(s.hi, Math.min(6, p)); else s.dp = Math.max(s.dp, Math.min(3, -p)); });
      if (cfg.ask != null) { const p = placeOf(cfg.ask); if (p != null && p <= s.hi && p >= -s.dp) s.ask = p; }
      // the number is the "?" and it is one card (40): that card is a "?" too
      const nz = places(s).filter(p => D(s, p)); if (q && s.ask == null && nz.length === 1) s.ask = nz[0];
      // the number is the "?": the cards start pulled apart (stacked, they would read as the number)
      if (cfg.split || q || s.target != null) places(s).forEach(p => { s.out[p] = true; });
      s.rev = {};
      return s;
    },
    fix(ctx) { const s = ctx.s; s.di = s.di || {}; s.out = s.out || {}; },
    // the cards and the steppers show the digits: the only reading is the Number when it is the problem's "?"
    read(ctx) { const s = ctx.s; return s.q && !(ctx.dplan && ctx.mode === 'show') && s.target == null ? [{ k: 'n', label: 'Number', val: numStr(s), big: true }] : []; },
    controls(ctx) {
      const s = ctx.s, p = curP(ctx), d = D(s, p), ps = places(s).filter(q => D(s, q)), apart = ps.length && ps.every(q => s.out[q]);
      return [
        { t: 'step', k: 'd', label: CAP(p), val: d, html: askHid(ctx, p) ? '?' : String(d), min: 0, max: 9,
          inc: () => { if (d >= 9) { ctx.toast('A place holds 9 at most'); return false; } this.setD(ctx, p, D(ctx.s, p) + 1); if (D(ctx.s, p) === 1) ctx.s.out[p] = true; made(ctx); },
          dec: () => { if (!D(ctx.s, p)) return false; this.setD(ctx, p, D(ctx.s, p) - 1); made(ctx); } },
        { t: 'btn', k: 'apart', label: apart ? 'Push together' : 'Pull apart', ic: apart ? 'join' : 'split', pri: true, dis: !ps.length, why: 'There are no cards: use + to put one in',
          run: () => { ps.forEach(q => { s.out[q] = !apart; }); if (apart) made(ctx); } },
        { t: 'step', k: 'pl', label: 'Places', val: s.hi + 1, min: 1, max: 7, opt: true,
          inc: () => { s.hi++; }, dec: () => { if (D(s, s.hi)) { ctx.toast(`Take the ${ONE[s.hi]}s out first`); return false; } if (s.ask === s.hi) s.ask = null; delete s.out[s.hi]; s.hi--; } },
        { t: 'step', k: 'dp', label: 'Decimal places', val: s.dp, min: 0, max: 3, opt: true,
          inc: () => { s.dp++; s.out[-s.dp] = true; }, dec: () => { if (D(s, -s.dp)) { ctx.toast(`Take the ${ONE[-s.dp]}s out first`); return false; } if (s.ask === -s.dp) s.ask = null; delete s.out[-s.dp]; s.dp--; } },
        { t: 'btn', k: 'words', label: 'Write it in words', ic: 'pencil', opt: true, on: !!s.words, run: () => { s.words = !s.words; } },
        { t: 'btn', k: 'blocks', label: 'Base-ten blocks', ic: 'make', opt: true, on: !!s.blocks, dis: !s.blocks && (s.hi > 2 || s.dp > 0), why: 'Blocks show numbers up to 999', run: () => { s.blocks = !s.blocks; } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !ps.length, why: 'There are no cards', run: () => { s.di = {}; s.col = {}; places(s).forEach(q => { s.out[q] = true; }); } },
      ];
    },
    // what the model shows (tools_touch_test): the stacked number, each pulled-out card's value and digit, the picked
    // place's digit, the expanded form and the Number once shown, the number to make
    shows(ctx) {
      const s = ctx.s, out = [], inS = places(s).filter(p => D(s, p) && !s.out[p]);
      if (inS.length && !inS.some(p => askHid(ctx, p))) out.push(numStr(Object.assign({}, s, { di: Object.fromEntries(inS.map(p => [p, D(s, p)])) })));
      places(s).filter(p => D(s, p) && s.out[p] && !askHid(ctx, p)).forEach(p => out.push(valStr(p, D(s, p)), String(D(s, p))));
      const p = curP(ctx); if (!askHid(ctx, p)) out.push(String(D(s, p)));
      if (ctx.shown('x')) out.push(expanded(s));
      if (s.q && ctx.shown('n')) out.push(numStr(s));
      if (s.target != null) out.push(s.target);
      return out;
    },
    // the number that is the problem's answer becomes the Number "?"; else a card whose value (or digit) is the answer
    // shows "?"
    hideAnswer(cfg, A) {
      if (cfg.n == null || String(cfg.n).trim() === '?' || cfg.target != null) return cfg;
      const P = parse(cfg.n); if (!P || P.big) return cfg;
      if (A.hit(String(cfg.n).replace(/,/g, ''))) { cfg.answer = cfg.n; cfg.n = '?'; return cfg; }
      if (cfg.ask != null) return cfg;
      const ps = Object.keys(P.di).map(Number).filter(p => P.di[p]);
      const p = ps.find(p => A.hit(valStr(p, P.di[p]))) ?? ps.find(p => A.hit(P.di[p]) && ps.filter(q => P.di[q] === P.di[p]).length === 1);
      if (p != null) cfg.ask = String(p >= 0 ? 10 ** p : valStr(p, 1));
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one card a step (pulled apart), lit, with its value and the running total; then the
    // expanded form and the number
    steps(ctx) {
      if (ctx.loaded && ctx.dplan) return ctx.dplan.steps;
      const s = ctx.s, out = [];
      const sofar = (di, ps) => numStr(Object.assign({}, s, { di: Object.fromEntries(ps.map(p => [p, di[p]])) }));
      const cardHi = g => g.map(p => `[data-card="${p}"] .pb-cardb`);
      if (s.target != null) {
        const w = parse(s.target); if (!w || w.big) return [];
        const ps = Object.keys(w.di).map(Number).filter(p => w.di[p]).sort((a, b) => b - a), gs = ps.length > 8 ? [ps] : ps.map(p => [p]);
        gs.forEach((g, i) => { const done = gs.slice(0, i + 1).flat(), was = gs.slice(0, i).flat();
          out.push({ say: g.map(p => `${valStr(p, w.di[p])}: ${w.di[p]} ${name(p, w.di[p])}`).join(', ') + '. ' + (i ? `${sofar(w.di, was)} + ${g.map(p => valStr(p, w.di[p])).join(' + ')} = ${sofar(w.di, done)}.` : `So far: ${sofar(w.di, done)}.`),
            run: S => { g.forEach(p => { S.di[p] = w.di[p]; S.out[p] = true; }); }, hi: cardHi(g) }); });
        out.push({ say: `Push them together: ${s.target}.`, run: S => { places(S).forEach(p => { S.out[p] = false; }); S.rev.x = true; }, hi: '[data-q="x"] rect' });
        return out;
      }
      const ps = places(s).filter(p => D(s, p));
      if (!ps.length) return [];
      const gs = ps.length > 8 ? [ps] : ps.map(p => [p]);
      gs.forEach((g, i) => { const done = gs.slice(0, i + 1).flat(), was = gs.slice(0, i).flat();
        out.push({ say: g.map(p => `The ${D(s, p)} is worth ${valStr(p, D(s, p))}: ${D(s, p)} ${name(p, D(s, p))}`).join('. ') + '. ' + (i ? `${sofar(s.di, was)} + ${g.map(p => valStr(p, D(s, p))).join(' + ')} = ${sofar(s.di, done)}.` : `So far: ${sofar(s.di, done)}.`),
          run: S => { ps.forEach(p => { S.out[p] = true; }); if (g.includes(S.ask)) S.rev.a = true; }, hi: cardHi(g) }); });
      out.push({ say: `${expanded(s)} = ${numStr(s)}.`, run: S => { S.rev.x = true; S.rev.n = true; S.rev.a = true; }, hi: '[data-q="x"] rect' });
      return out.slice(0, 10);
    },
    note: ctx => { const s = ctx.s; return s.note ? `<span>${esc(s.note)}</span>` : s.target != null ? `<span class="w2-big">Make ${esc(s.target)}</span>` : ''; },
    answer(ctx, on) {
      const s = ctx.s; if (s.plain) return;      // Show me: its last step is the end picture
      if (on) { s.ansB = JSON.stringify({ di: s.di, out: s.out }); if (s.target != null) { const w = parse(s.target); s.di = w.di; s.out = {}; } else places(s).forEach(p => { s.out[p] = true; }); }
      else if (s.ansB) { const b = JSON.parse(s.ansB); s.di = b.di; s.out = b.out; delete s.ansB; }
    },
    summary: ctx => { const s = ctx.s; return { n: numStr(s), digits: places(s).map(p => D(s, p)), out: places(s).filter(p => D(s, p) && s.out[p]), stacked: places(s).filter(p => D(s, p) && !s.out[p]), expanded: expanded(s), words: s.words ? wordsOf(s) : null, blocks: blocksOn(s), target: s.target, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the drawing's width: wide enough for the stack, and for the pulled-apart cards in one row when that draws them
    // bigger in the tool's room (else they wrap into rows)
    // In a wide room the expanded form stands beside the pulled-apart cards (not under them), so the cards draw bigger
    // (Tim, 4 Dec: the picture fills the tool area)
    geo(ctx) {
      const s = ctx.s, G = grid(s), ps = places(s), apW = ps.reduce((a, p) => a + cardW(s, G, p), 0) + 34 * (ps.length - 1) + 80;
      const lo = Math.max(560, G.w + 2 * PAD + 2 * TAB + 120), hi = Math.max(lo, Math.min(s.plain ? 1500 : W0, apW)), rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      const ex = expanded(s), exW = clamp(ex.length * 46 * 0.6 + 80, 260, 480);
      const lay = (W, exB) => { if (s.flat && s.plain) return { A: { cards: [], bottom: CH + 34 }, bottom: CH + 34 + 4 }; const A = apartLayout(s, G, exB ? W - exW : W), y0 = A.cards.length ? A.cards[0].y : STY + CH + 52;
        return { A, bottom: exB ? Math.max(A.bottom, y0 + CH / 2 + 14 + 38 + 20) : A.bottom + 4 + (s.plain ? 0 : 110) }; };
      const hOf = (W, exB) => lay(W, exB).bottom + (s.words ? 90 : 0) + 10;
      let W = hi, exB = false;
      if (rm.w > 60 && rm.h > 60) {
        let best = 0;
        const loB = Math.max(G.w + 2 * PAD + 2 * TAB + 60, Math.max(...ps.map(p => cardW(s, G, p))) + 80 + exW);
        (s.plain ? [false] : [false, true]).forEach(b => { for (let w = (b ? hi + exW : hi); w >= (b ? loB : lo); w -= 10) { const k = Math.min(rm.w / w, rm.h / hOf(w, b)); if (k > best * 1.02) { best = k; W = w; exB = b; } } });
      }
      const sx = (W - G.w) / 2, L = lay(W, exB);
      // the scale the picture draws at (room px per drawing unit), for labels 16 px on screen (audit: 14 px or more)
      const k = rm.w > 60 && rm.h > 60 ? Math.min(rm.w / W, rm.h / hOf(W, exB)) : 0.8;
      return { s, G, W, sx, A: L.A, exB, exW, bot: L.bottom, k };
    },
    draw(ctx) {
      { const r = ctx.tr, y = r && !r.done && !r.k && ctx.dplan && ctx.dplan.steps[0].try; if (y && y.open && !ctx.s.plain) y.open(ctx.s); }      // Try it: step 1 opens on its own picture, its card still a "?"
      const { s, G, W, sx, A, exB, exW, bot, k } = this.geo(ctx), sel = ctx.sel && ctx.sel.p != null ? ctx.sel.p : null;
      const LF = clamp(16 * Math.max(1, ctx.z || 1) / (k || 0.8), 22, 36);   // the part labels' size: 16 px on screen (at least 14)
      let y = A.bottom + 4;
      let g = `<rect class="pb-stackz" data-stack="1" x="10" y="10" width="${W - 20}" height="${CH + 32}" rx="18"/>`;
      const inS = places(s).filter(p => D(s, p) && (!s.out[p] || s.keep));
      if (!inS.length) g += `<text class="w2-lab" x="${W / 2}" y="${STY + CH / 2}" font-size="${Math.round(Math.max(26, LF))}" text-anchor="middle" dominant-baseline="middle">${s.plain ? '' : 'Drag cards here to stack them'}</text>`;
      inS.filter(p => p >= 0).forEach(p => { g += cardSVG(s, G, p, sx, STY, { sel: sel === p, shown: ctx.shown('a') }); });
      inS.filter(p => p < 0).sort((a, b) => a - b).forEach(p => { g += cardSVG(s, G, p, sx, STY, { sel: sel === p, shown: ctx.shown('a') }); });
      g += `<text class="w2-lab" x="${W - 26}" y="${CH + 64}" font-size="${Math.round(LF * 0.9)}" text-anchor="end">${inS.length && !s.plain ? 'Stacked' : ''}</text>`;
      // the number stays whole: the digit is outlined, and an arrow goes from it to its card
      if (s.keep) places(s).filter(p => D(s, p) && ((s.win || []).includes(p) || (s.lit || []).includes(p))).forEach(p => {
        const x = sx + G.X[p], c = (s.win || []).includes(p) ? '#1857b8' : '#e8820c';
        g += `<g pointer-events="none" style="fill:none;stroke:${c};stroke-width:7;stroke-linejoin:round;stroke-linecap:round"><rect x="${x - CW / 2 + 1}" y="${STY - 3}" width="${CW - 2}" height="${CH + 6}" rx="10"/>${s.one && s.out[p] ? `<path d="M${x} ${STY + CH + 10}V${STY + CH + 42}M${x - 11} ${STY + CH + 31}L${x} ${STY + CH + 42}L${x + 11} ${STY + CH + 31}"/>` : ''}</g>`;
      });
      A.cards.forEach(c => {
        const d = D(s, c.p);
        if (d && s.out[c.p]) {
          if (blocksOn(s)) g += `<g pointer-events="none">${blocksSVG(c.p, d, c.x + 6, c.y - 8)}</g>`;
          g += cardSVG(s, G, c.p, c.dx, c.y, { sel: sel === c.p, shown: ctx.shown('a'), copy: true });
          const lt = askHid(ctx, c.p) && !(s.hide || []).includes(c.p) ? '? ' + ONE[c.p] + 's' : (s.keep && s.one ? `The ${d} is ` : '') + d + ' ' + name(c.p, d), cx = c.x + c.w / 2, lw = s.keep && s.one ? 2 * Math.min(cx, W - cx) - 24 : c.w + 28;
          g += `<text class="w2-lab" x="${cx}" y="${c.y + CH + 10 + LF * 0.7}" font-size="${Math.round(Math.min(LF, W1.fitSize(lt, lw, LF)))}" text-anchor="middle">${lt}</text>`;
        } else if (!d) {
          g += `<g class="pb-slot${sel === c.p || (s.lit || []).includes(c.p) ? ' sel' : ''}" data-slot="${c.p}"><rect x="${c.x}" y="${c.y}" width="${c.w}" height="${CH}" rx="12"/>` +
            `<text x="${c.x + c.w / 2}" y="${c.y + CH / 2}" font-size="${Math.round(Math.min(Math.max(24, LF), W1.fitSize('0 ' + ONE[c.p] + 's', c.w - 16, Math.max(24, LF))))}" text-anchor="middle" dominant-baseline="middle" font-weight="700">0 ${ONE[c.p]}s</text></g>`;
        }
      });
      if (!A.cards.length && inS.length) g += `<text class="w2-lab" x="${exB ? (W - exW) / 2 : W / 2}" y="${STY + CH + 52 + CH / 2}" font-size="${Math.round(Math.max(26, LF))}" text-anchor="middle" dominant-baseline="middle">${s.plain ? '' : 'Tap a card to pull it out'}</text>`;
      // the expanded form and the words, written from the cards ("?" until tapped)
      const ex = expanded(s);
      if (s.plain) y = bot;
      else if (exB) {      // beside the cards: its label over it
        const cx = W - exW / 2, cy = (A.cards.length ? A.cards[0].y : STY + CH + 52) + CH / 2 + 14, exS = W1.fitSize(ex, exW - 50, 46);
        g += `<text class="w2-lab" x="${cx}" y="${cy - 50}" font-size="${Math.round(LF)}" text-anchor="middle">Expanded form</text>`;
        g += W2.qbox(cx, cy, Math.min(exW - 20, Math.max(140, ex.length * exS * 0.6 + 40)), 76, 'x', ctx.shown('x'), ex, exS);
        y = bot;
      } else {
        const exS = W1.fitSize(ex, W - 120, 46);
        g += `<text class="w2-lab" x="40" y="${y + 6}" font-size="${Math.round(LF)}">Expanded form</text>`;
        g += W2.qbox(W / 2, y + 56, Math.min(W - 60, Math.max(140, ex.length * exS * 0.6 + 40)), 76, 'x', ctx.shown('x'), ex, exS);
        y += 110;
      }
      if (s.words) { const w = wordsOf(s), wS = W1.fitSize(w, W - 120, 36); g += W2.qbox(W / 2, y + 40, Math.min(W - 60, Math.max(140, w.length * wS * 0.6 + 40)), 64, 'w', ctx.shown('w'), w, wS); y += 90; }
      const H = y + 10;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Arrow cards">${g}</svg>`;
      size(ctx, W, H); cardPaint(ctx, { s, G, sx, A });
    },
    parts: '[data-card], [data-slot], .w2-q',
    partLabel: (ctx, el) => { if (el.dataset.q) return el.dataset.q === 'x' ? 'Expanded form' : 'Words'; const p = +(el.dataset.card || el.dataset.slot); const d = D(ctx.s, p); return d ? (askHid(ctx, p) ? `The ${ONE[p]}s card` : `Card ${valStr(p, d)}`) : `Empty ${ONE[p]}s place`; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-card]'); return c ? 'c' + c.dataset.card : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    pull(ctx, p, out) { const s = ctx.s; s.out[p] = out; const d = D(s, p); if (out && d && !askHid(ctx, p)) ctx.toast(`The ${d} is worth ${valStr(p, d)}: ${d} ${name(p, d)}`); },
    setD(ctx, p, d) { const s = ctx.s; if (d) s.di[p] = d; else delete s.di[p]; },
    // a tap acts at once (no pop-up): a "?" shows (again: hides), a card is pulled out or pushed in (and picked: its
    // − / + is under the picture), an empty slot gets 1
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('.w2-q'), c = el.closest && el.closest('[data-card]'), sl = el.closest && el.closest('[data-slot]');
      if (q) { const k = q.dataset.q, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
      if (c) {
        const p = +c.dataset.card; ctx.sel = { p };
        if (s.ask === p && (!ctx.shown('a') || s.rev.a)) { const on = ctx.shown('a'); return ctx.act(() => { s.rev.a = !on; if (on) s.all = false; }); }
        return ctx.act(() => { this.pull(ctx, p, !s.out[p]); if (!s.out[p]) made(ctx); });
      }
      if (sl) { const p = +sl.dataset.slot; ctx.sel = { p }; return ctx.act(() => { this.setD(ctx, p, 1); s.out[p] = true; made(ctx); }); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const zone = p => p[1] < CH + 46 ? 'stack' : 'apart';
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-card]'); return c ? { p: +c.dataset.card } : null; },
        lift: (ref, on) => { ctx.v.box.querySelectorAll(`[data-card="${ref.p}"]`).forEach(e => e.classList.toggle('sel', on)); },
        over: (ref, p) => { const z = zone(p), out = !!ctx.s.out[ref.p]; ctx.v.box.querySelector('.pb-stackz').classList.toggle('hi', z === 'stack' && out);
          return z === 'stack' ? (out ? { text: 'Push it in', go: true } : null) : (!out ? { text: 'Pull it out', go: true } : null); },
        drop: (ref, p) => { const z = zone(p), out = !!ctx.s.out[ref.p]; ctx.sel = { p: ref.p };
          if (z === 'stack' && out) return ctx.act(() => { this.pull(ctx, ref.p, false); made(ctx); });
          if (z === 'apart' && !out) return ctx.act(() => { this.pull(ctx, ref.p, true); });
          ctx.draw(); },
        noRing: () => true,
      });
    },
    // screen points for help, coach and tests
    cardC(ctx, p) { const { s, G, sx, A } = this.geo(ctx); if (p == null) p = places(s).find(q => D(s, q)); if (p == null) return null; const b = cardBox(s, G, p);
      if (!s.out[p]) return P2S(ctx, sx + (p >= 0 ? G.X[p] : G.X[p]), STY + CH / 2); const c = A.cards.find(x => x.p === p); return P2S(ctx, c.dx + (b.l + b.r) / 2, c.y + CH / 2); },
    slotC(ctx, p) { const { A } = this.geo(ctx), c = A.cards.find(x => x.p === p); return c ? P2S(ctx, c.x + c.w / 2, c.y + CH / 2) : null; },
    stackC(ctx) { const { W } = this.geo(ctx); return P2S(ctx, W - 50, STY + 14); },
    apartC(ctx) { const { W, A } = this.geo(ctx); return P2S(ctx, W - 80, Math.max(STY + CH + 110, A.bottom - 40)); },
    help: [
      { demo: 'tap', say: 'Tap a card to pull it out of the stack. Tap it again to push it in.', show: ctx => ({ tap: true, pts: [def.cardC(ctx)] }) },
      { demo: 'drag', say: 'Drag a card out of the stack. See its zeros.', show: ctx => ({ pts: [def.cardC(ctx), def.apartC(ctx)] }) },
      { demo: 'drag', say: 'Drag the cards back onto the stack. The zeros hide.', show: ctx => ({ pts: [def.apartC(ctx), def.stackC(ctx)] }) },
      { demo: 'step', say: 'Use − and + under the picture to change the digit of the card you tapped.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="d"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Pull apart and Push together move every card at once.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="apart"]')] }) },
      { demo: 'field', say: 'Tap the ? to see the expanded form.', show: ctx => ({ tap: true, pts: [elC(ctx, '.w2-q[data-q="x"]')] }) },
    ],
    tips: ['Ask "What is the 4 worth?" A student taps the 4 card to pull it out: 40, 4 tens.',
      'Push the cards together and ask "Where did the zeros go?" They hide under the digits.',
      'With a zero digit (307) the empty slot shows "0 tens": the zero holds the place.',
      'The gear has more places, decimal places, the words and base-ten blocks (up to 999).'],
    coach: [
      { at: ctx => { const p = def.cardC(ctx); return p ? { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 } : null; }, say: 'Tap a card to pull it out or push it in.', side: 'below' },
      { at: ctx => R2S(ctx, 10, 10, 200, CH + 32), say: 'Drag cards in and out of the stack.', side: 'below' },
      HELPBTN],
    parse, numStr,
  };
  (TK.again || (d => { (TK.againQ = TK.againQ || []).push(d); }))(def);      // a problem no plan reads, read once more as the sum it asks for (pvchart.js)
  TK.define(def);
})();
