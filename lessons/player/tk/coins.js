/* Kit tool: coins (Money: Qatari dirham coins and riyal notes) and its alias money. Keys and set-up keys as before:
   { k: 'coins', coins: [50, 25, 10, 5, 1] (dh; "25 dh", 0.25, old p n d q h), bills | notes: [1, 5, 10, ...] (QR), price ("45 dh",
   "QR 4.50"; a plain number is dirhams unless only notes are shown), total: true (the total shows at once when it is given: with a price; else it is the answer, a "?" shown in blue), grade }.
   Money words by grade (TOOL_SPECS 1.5, as tools.js): up to Grade 2 in dirhams, Grade 3 "QR 1 and 25 dh", Grade 4+ "QR 1.25";
   the coins themselves always say their dirhams ("50 dh") at every grade.
   Generic plain coins (circles with the amount) and notes (rectangles): never the real designs.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a coin or note in the bank (top) = put one on the mat; tap
   one on the mat = swap it for smaller ones (10 dh = 5 dh + 5 dh); drag from the bank onto the mat = a new one there; drag
   one on the mat to move it, back to the bank (or off) to take it away; draw a ring around coins = swap them for 1 coin or
   note (when one is worth the same). Readings: the Price (when there is one), the Total "?" and the Change / Still to pay
   "?". Under the picture: Line them up (biggest first). Behind the gear: Price − / + (5 dh a tap) and Take them all away.
   Show steps: line them up, then each coin lit in turn with its amount and the running total, then the change. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, NS, P2S, R2S, elC, ellipse, HELPBTN, size } = TK.util;
  const W = 1000, TRAY = 236, CR = { 1: 42, 5: 46, 10: 51, 25: 56, 50: 62 }, NW = 150, NH = 74;
  const BREAK = { 5: [1, 1, 1, 1, 1], 10: [5, 5], 25: [10, 10, 5], 50: [25, 25], 100: [50, 50], 500: [100, 100, 100, 100, 100], 1000: [500, 500], 5000: [1000, 1000, 1000, 1000, 1000],
    10000: [5000, 5000], 20000: [10000, 10000], 50000: [20000, 20000, 10000] };
  const isNote = v => v >= 100;
  const dim = v => isNote(v) ? [NW, NH] : [CR[v] * 2 || 80, CR[v] * 2 || 80];
  const G = ctx => W2.gradeNum(ctx.s.grade != null ? ctx.s.grade : (window.LESSON || {}).grade);
  const total = s => s.it.reduce((a, x) => a + x.v, 0);
  const bank = g => W2.DH_COINS.map(v => v).concat((g >= 3 ? W2.QR_NOTES : W2.QR_NOTES.slice(0, 4)).map(v => v * 100));
  function priceDh(s) {
    const p = s.price; if (p == null || p === '') return null;
    const t = String(p).toLowerCase(), n = parseFloat(t.replace(/qr|riyals?|dirhams?|dh|¢|\$|,/g, '')); if (!Number.isFinite(n)) return null;
    if (/dh|dirham|¢/.test(t)) return Math.round(n);
    if (/qr|riyal|\$/.test(t)) return Math.round(n * 100);
    return s.it.length && s.it.every(x => isNote(x.v)) ? Math.round(n * 100) : Math.round(n);
  }
  function layout(s, from) {        // flow the coins on the mat in rows (notes first, then coins, biggest first)
    let x = 20, y = TRAY + 24, rowH = 0;
    s.it.slice(from || 0).forEach(it => {
      const [w, h] = dim(it.v);
      if (x + w > W - 20) { x = 20; y += rowH + 16; rowH = 0; }
      it.x = x + w / 2; it.y = y + h / 2; x += w + 16; rowH = Math.max(rowH, h);
    });
  }
  const H = s => Math.max(TRAY + 240, ...s.it.map(it => it.y + dim(it.v)[1] / 2 + 24));
  // Qatar's own money colors (Tim, 18 Dec: "match actual denominations"): fifth-series notes QR 1 green, 5 brown, 10 blue,
  // 50 red, 100 teal, 200 orange, 500 violet; 1 / 5 / 10 dh coins copper, 25 / 50 dh silver. [fill, edge]; a Magic color wins.
  const REAL = { 1: ['#E3A67C', '#9C5A2E'], 5: ['#E3A67C', '#9C5A2E'], 10: ['#E3A67C', '#9C5A2E'], 25: ['#DADEE3', '#7D858F'], 50: ['#DADEE3', '#7D858F'],
    100: ['#CDE8C4', '#3E8E41'], 500: ['#E8D2B8', '#8B5A2B'], 1000: ['#C8DAF2', '#2F5FA8'], 5000: ['#F4C7C2', '#B83A32'],
    10000: ['#BFE5E3', '#1F8A86'], 20000: ['#F9D3AC', '#D2691E'], 50000: ['#DDCCEE', '#6E4A9E'] };
  const paint = (v, cc) => { const c = REAL[v]; return cc ? ` style="fill:${cc}"` : c ? ` style="fill:${c[0]};stroke:${c[1]}"` : ''; };
  const edge = (v, cc) => { const c = REAL[v]; return !cc && c ? ` style="stroke:${c[1]}"` : ''; };
  const ink = (v, cc) => !cc && REAL[v] ? ' style="fill:#1A1614"' : '';
  function coinSVG(ctx, v, x, y, attrs, cc) {
    const g = G(ctx);
    if (isNote(v)) return `<g class="mo-note" ${attrs}><rect class="n" x="${x - NW / 2}" y="${y - NH / 2}" width="${NW}" height="${NH}" rx="8"${paint(v, cc)}/>` +
      `<rect class="r" x="${x - NW / 2 + 7}" y="${y - NH / 2 + 7}" width="${NW - 14}" height="${NH - 14}" rx="5"${edge(v, cc)}/>` +
      `<text class="mo-t"${ink(v, cc)} x="${x}" y="${y + 1}" font-size="${String(v / 100).length > 2 ? 28 : 32}" text-anchor="middle" dominant-baseline="middle">QR ${(v / 100).toLocaleString('en-US')}</text></g>`;
    // every grade: a coin says its dirhams, "50" over "dh" (tool audit 18 Dec: Grade 4+ coins said 0.50 / 0.25 while
    // others said 50 dh; Qatar's coins are dirhams). The totals still follow the grade's money words.
    void g; const r = CR[v] || 40, t = String(v), fs = r * (t.length > 1 ? 0.78 : 0.9);
    return `<g class="mo-coin" ${attrs}><circle class="c" cx="${x}" cy="${y}" r="${r}"${paint(v, cc)}/><circle class="r" cx="${x}" cy="${y}" r="${r - 6}"${edge(v, cc)}/>` +
      `<text class="mo-t"${ink(v, cc)} x="${x}" y="${y - r * 0.12}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${t}</text><text class="mo-t"${ink(v, cc)} x="${x}" y="${y + r * 0.5}" font-size="${r * 0.46}" text-anchor="middle" dominant-baseline="middle">dh</text>` + '</g>';
  }
  function bankPos(g) {        // coins in the top row, then 2 notes; the other notes in the second row
    const B = bank(g), out = {};
    let x = 24; B.filter(v => !isNote(v)).forEach(v => { const r = CR[v]; out[v] = [x + r, 74]; x += 2 * r + 22; });
    B.filter(isNote).forEach((v, i) => { out[v] = i < 2 ? [x - 4 + NW / 2 + i * (NW + 14), 74] : [24 + NW / 2 + (i - 2) * (NW + 16), 180]; });
    return out;
  }
  const BL = x => `<span style="color:var(--dm-blue)">${TK.util.esc(x)}</span>`;          // an answer: blue
  const word = (v, ctx) => { void ctx; return isNote(v) ? 'QR ' + (v / 100).toLocaleString('en-US') + ' note' : v + ' dh coin'; };
  const def = {
    key: 'coins', aliases: ['money'], title: 'Money', icon: '🪙', place: 'split', kit: 'Counting', headH: 0, winId: 'p-coins',
    winW: (ctx, AW) => Math.min(AW * 0.58, 980),
    init(cfg, ctx) {
      const st = Object.assign({}, cfg); if (st.notes != null && st.bills == null) st.bills = st.notes;
      const g = W2.gradeNum(st.grade != null ? st.grade : (window.LESSON || {}).grade);
      if (st.coins == null && st.bills == null && st.price == null) st.coins = g >= 3 ? [50, 25, 10, 5, 1] : [10, 10, 5, 1, 1];
      let cs = st.coins; if (typeof cs === 'string') cs = /\d/.test(cs) ? cs.split(/[\s,]+/) : cs.replace(/[\s,]/g, '').split('');
      if (!Array.isArray(cs)) cs = cs != null ? [cs] : [];
      const it = []; let id = 0;
      W2.list(st.bills).forEach(v => { const n = Math.round(parseFloat(String(v).replace(/qr|\$|,/ig, ''))); if (n > 0) it.push({ id: id++, v: n * 100 }); });
      cs.forEach(c => { const o = W2.coinOf(c); if (o) it.push({ id: id++, v: o.v }); });
      // total: true shows the total at once only when it is given (a price, or the problem gives it); with no price the
      // total is the answer: a "?", blue once shown (tool audit 18 Dec: "QR 6 and 50 dh" showed at once)
      const tOn = st.total === true && (st.price != null || !!st.totalGiven);
      const s = { it, nid: id, price: st.price != null ? st.price : null, grade: st.grade != null ? st.grade : null, tq: !tOn, rev: Object.assign({ p: true }, tOn ? { t: true } : {}) };
      layout(s); return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, g = G(ctx), t = total(s), p = priceDh(s), out = [];
      if (p != null) out.push({ k: 'p', label: 'Price', val: W2.money(p, g) });
      out.push({ k: 't', label: 'Total', val: W2.money(t, g), html: s.tq !== false ? BL(W2.money(t, g)) : undefined, big: p == null });
      if (p != null && t !== p) out.push({ k: 'd', label: t > p ? 'Change' : 'Still to pay', val: W2.money(Math.abs(t - p), g), html: BL(W2.money(Math.abs(t - p), g)), small: true });
      return out;
    },
    controls(ctx) {
      const s = ctx.s, g = G(ctx), p = priceDh(s);
      return [
        { t: 'btn', k: 'line', label: 'Line them up, biggest first', html: 'Line them up', ic: 'split', dis: !s.it.length, why: 'The mat is empty', run: () => { s.it.sort((a, b) => b.v - a.v); layout(s); } },
        { t: 'step', k: 'pr', label: 'Price', val: p || 0, html: p ? W2.money(p, g) : 'none', min: 0, max: 100000, opt: true, inc: () => this.setPrice(ctx, (p || 0) + 5), dec: () => this.setPrice(ctx, (p || 0) - 5) },
        { t: 'btn', k: 'clear', label: 'Take them all away', ic: 'trash', opt: true, dis: !s.it.length, why: 'The mat is empty', run: () => { s.it = []; s.col = {}; } },
      ];
    },
    setPrice(ctx, v) { const s = ctx.s; v = Math.max(0, Math.round(v)); s.price = v ? v + ' dh' : null; s.rev.p = true; },
    // what the model shows (tools_touch_test): the money on the mat (as written on it), the price, the total and change once shown
    shows(ctx) {
      const s = ctx.s, g = G(ctx), out = [], p = priceDh(s);
      [...new Set(s.it.map(x => x.v))].forEach(v => out.push(isNote(v) ? String(v / 100) : String(v)));
      this.read(ctx).forEach(it => { if (ctx.shown(it.k)) out.push(it.val); });
      void p; return out;
    },
    // the total that is the problem's answer stays a "?" (total: true would show it at once)
    hideAnswer(cfg, A) {
      if (cfg.total === true) { try { const s = def.init(Object.assign({}, cfg, { total: false }), {}), T = total(s); if (A.hit(T) || A.hit(T / 100)) cfg.total = false;
        else if ((A.gives || []).some(x => Math.abs(x - T) < 1e-9 || Math.abs(x - T / 100) < 1e-9)) cfg.totalGiven = true; } catch (e) { /* an odd set-up */ } }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): line them up biggest first, then light each coin (or note) in turn with its amount and the
    // running total ("25 dh. 50 + 25 = 75 dh"); more than 9: the same coins together in one step; then the change
    steps(ctx) {
      const s = ctx.s, g = G(ctx), t = total(s), p = priceDh(s); if (!s.it.length) return [];
      const M = v => W2.money(v, g), ord = s.it.slice().sort((x, y) => y.v - x.v);
      // one coin a step, or (more than 9) the coins of one value together
      let units = ord.map(x => [x]);
      if (units.length > 9) { units = []; ord.forEach(x => { const u = units[units.length - 1]; if (u && u[0].v === x.v) u.push(x); else units.push([x]); }); }
      if (units.length > 9) { const k = Math.ceil(units.length / 9), u2 = []; for (let i = 0; i < units.length; i += k) u2.push([].concat(...units.slice(i, i + k))); units = u2; }
      const line = S => { S.it.sort((x, y) => y.v - x.v); layout(S); };
      let a = 0;
      const out = units.map((u, i) => {
        const v = u.reduce((q, x) => q + x.v, 0), b = a, last = i === units.length - 1;
        const what = u.length === 1 ? M(v) : u.every(x => x.v === u[0].v) ? `${u.length} × ${M(u[0].v)} = ${M(v)}` : M(v);
        a += v;
        return { say: `${what}. ${b ? `${M(b)} + ${M(v)} = ${M(a)}` : `${M(a)}`}${last ? `. The total is ${M(t)}` : ''}`,
          run: S => { line(S); if (last) S.rev.t = true; }, hi: u.map(x => `[data-it="${x.id}"] .mo-coin > .c, [data-it="${x.id}"] .mo-note > .n`) };
      });
      if (p != null && p !== t) out.push({ say: t > p ? `${M(t)} − ${M(p)}: the change is ${M(t - p)}` : `${M(p)} − ${M(t)}: ${M(p - t)} still to pay`,
        run: S => { line(S); S.rev.t = true; S.rev.d = true; }, hi: ord.map(x => `[data-it="${x.id}"] .mo-coin > .c, [data-it="${x.id}"] .mo-note > .n`) });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, total: total(s), price: priceDh(s), values: s.it.map(x => x.v), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    note(ctx) { const s = ctx.s; return s.it.length ? '' : '<span>Tap a coin or note in the bank to put it on the mat.</span>'; },
    draw(ctx) {
      const { s, v } = ctx, g = G(ctx), BP = bankPos(g), sel = new Set(ctx.sel && ctx.sel.ids || []), hh = H(s);
      let o = `<rect class="w2-tray${ctx.sel && ctx.sel.tray ? ' hi' : ''}" data-tray="1" x="6" y="6" width="${W - 12}" height="${TRAY - 12}" rx="18"/>` +
        `<text class="w2-lab" x="${W - 24}" y="${TRAY - 24}" font-size="20" text-anchor="end">Bank</text>` +
        `<rect class="w2-mat${ctx.sel && ctx.sel.mat ? ' hi' : ''}" data-mat="1" x="6" y="${TRAY + 6}" width="${W - 12}" height="${hh - TRAY - 12}" rx="18"/>`;
      Object.entries(BP).forEach(([vv, [x, y]]) => { o += coinSVG(ctx, +vv, x, y, `data-bank="${vv}"`, null); });
      s.it.forEach(it => {
        const [w, h] = dim(it.v);
        o += `<g class="mo-it${sel.has(it.id) ? ' sel' : ''}" data-it="${it.id}"><rect class="w2-hit" x="${it.x - w / 2 - 5}" y="${it.y - h / 2 - 5}" width="${w + 10}" height="${h + 10}" rx="${isNote(it.v) ? 10 : w / 2 + 5}"/>` +
          coinSVG(ctx, it.v, it.x, it.y, '', s.col[it.id]) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="Money: ${s.it.length} coins and notes">${o}</svg>`;
      size(ctx, W, hh);
    },
    add(ctx, val, x, y) { const s = ctx.s; if (s.it.length >= 60) { ctx.toast('Up to 60 coins and notes'); return false; } const it = { id: s.nid++, v: val, x, y }; s.it.push(it); if (x == null) this.spot(s, it); return it; },
    spot(s, it) {       // a new coin goes in the first free spot on the mat
      const [w, h] = dim(it.v);
      for (let y = TRAY + 24 + h / 2; y < TRAY + 2000; y += 30) for (let x = 20 + w / 2; x < W - 20 - w / 2; x += 30) {
        if (!s.it.some(o => o !== it && Math.abs(o.x - x) < (dim(o.v)[0] + w) / 2 + 8 && Math.abs(o.y - y) < (dim(o.v)[1] + h) / 2 + 8)) { it.x = x; it.y = y; return; }
      }
    },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    brk(ctx, id) {
      const s = ctx.s, i = s.it.findIndex(x => x.id === id), it = s.it[i]; if (!it || !BREAK[it.v]) return false;
      const c = s.col[id]; this.take(ctx, [id]);
      BREAK[it.v].forEach((v, k) => { const n = { id: s.nid++, v }; s.it.push(n); if (c) s.col[n.id] = c; this.spot(s, n); });
      ctx.toast(`${word(it.v, ctx).replace(/ (coin|note)$/, '')} = ${BREAK[it.v].map(v => word(v, ctx).replace(/ (coin|note)$/, '')).join(' + ')}`);
    },
    make(ctx, ids) {
      const s = ctx.s, sum = s.it.filter(x => ids.includes(x.id)).reduce((a, x) => a + x.v, 0); if (!this.canMake(s, ids)) return false;
      const keep = s.it.find(x => ids.includes(x.id)), cs = new Set(ids.map(i => s.col[i] || '')), c = cs.size === 1 ? [...cs][0] : '';
      this.take(ctx, ids); const n = { id: s.nid++, v: sum, x: keep.x, y: keep.y }; s.it.push(n); if (c) s.col[n.id] = c; this.spot(s, n);
      ctx.toast(`They make 1 ${word(sum, ctx)}`);
    },
    canMake(s, ids) { const sum = s.it.filter(x => ids.includes(x.id)).reduce((a, x) => a + x.v, 0); return ids.length > 1 && (W2.DH_COINS.includes(sum) || W2.QR_NOTES.includes(sum / 100)); },
    parts: '[data-it], [data-bank]',
    partLabel: (ctx, el) => el.dataset.bank ? 'Bank: ' + word(+el.dataset.bank, ctx) : (it => it ? word(it.v, ctx) : 'Coin')(ctx.s.it.find(x => x.id === +el.dataset.it)),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? 'm' + c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): the bank puts one on the mat, a coin or note on the mat swaps for smaller ones
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null;
      const it = el.closest && el.closest('[data-it]'), bk = el.closest && el.closest('[data-bank]');
      if (bk) return ctx.act(() => this.add(ctx, +bk.dataset.bank));
      if (it) {
        const m = ctx.s.it.find(x => x.id === +it.dataset.it); if (!m) return;
        if (!BREAK[m.v]) return ctx.toast('1 dirham is the smallest coin. Drag it to the bank to take it away.');
        return ctx.act(() => this.brk(ctx, m.id));
      }
    },
    mount(ctx) {
      const { v } = ctx;
      const where = p => p[0] < 0 || p[0] > W || p[1] < 0 || p[1] > H(ctx.s) ? 'off' : p[1] < TRAY ? 'tray' : 'mat';
      W1.gestures(ctx, {
        grab: el => { const it = el.closest && el.closest('[data-it]'), bk = el.closest && el.closest('[data-bank]'); return it ? { id: +it.dataset.it } : bk ? { bank: +bk.dataset.bank } : null; },
        lift: (ref, on) => { if (ref.id != null) { const el = v.box.querySelector(`[data-it="${ref.id}"]`); if (el) el.classList.toggle('sel', on); } },
        over: (ref, p) => { const w = where(p); v.box.querySelector('.w2-mat').classList.toggle('hi', w === 'mat'); v.box.querySelector('.w2-tray').classList.toggle('hi', w !== 'mat' && ref.id != null);
          return ref.bank ? (w === 'mat' ? { text: 'Put it on the mat', go: true } : null) : w === 'mat' ? { text: 'Move it', go: true } : { text: 'Take it away' }; },
        drop: (ref, p) => {
          const w = where(p), s = ctx.s;
          if (ref.bank) { if (w !== 'mat') return ctx.draw(); return ctx.act(() => { const [ww, hh] = dim(ref.bank); this.add(ctx, ref.bank, clamp(p[0], 20 + ww / 2, W - 20 - ww / 2), Math.max(p[1], TRAY + 20 + hh / 2)); }); }
          if (w !== 'mat') return ctx.act(() => this.take(ctx, [ref.id]));
          ctx.act(() => { const it = s.it.find(x => x.id === ref.id); if (!it) return false; const [ww, hh] = dim(it.v); it.x = clamp(p[0], 20 + ww / 2, W - 20 - ww / 2); it.y = Math.max(p[1], TRAY + 20 + hh / 2); s.it.splice(s.it.indexOf(it), 1); s.it.push(it); });
        },
        // a ring swaps the coins in it for 1 coin or note worth the same (the one thing a ring does)
        ring: ids => { const s = ctx.s; if (this.canMake(s, ids)) return ctx.act(() => this.make(ctx, ids));
          ctx.draw(); ctx.toast(ids.length < 2 ? 'Draw a ring around 2 or more coins' : `${W2.money(s.it.filter(x => ids.includes(x.id)).reduce((a, x) => a + x.v, 0), G(ctx))}: no one coin or note is worth that`); },
        inside: r => { const s = ctx.s, ids = []; s.it.forEach(it => { const inn = W1.inRect(r, it.x, it.y); const el = v.box.querySelector(`[data-it="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => this.canMake(ctx.s, ids),
      });
    },
    itC(ctx, i) { const it = ctx.s.it[clamp(i, 0, ctx.s.it.length - 1)]; return it ? P2S(ctx, it.x, it.y) : null; },
    bankC(ctx, val) { const p = bankPos(G(ctx))[val]; return p ? P2S(ctx, p[0], p[1]) : null; },
    help: [
      { demo: 'tap', say: 'Tap a coin or a note in the bank to put one on the mat.', show: ctx => ({ tap: true, pts: [def.bankC(ctx, 10)] }) },
      { demo: 'drag', say: 'Or drag it from the bank onto the mat. Drag it back to take it away.', show: ctx => ({ pts: [def.bankC(ctx, 10), P2S(ctx, 500, TRAY + 200)] }) },
      { demo: 'tap', say: 'Tap a coin on the mat to swap it for smaller ones.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 0) || def.bankC(ctx, 10)] }) },
      { demo: 'circle', say: 'Draw a ring around coins to swap them for 1 coin.', show: ctx => ({ pts: ellipse(ctx, 200, TRAY + 70, 190, 60) }) },
      { demo: 'field', say: 'Tap the ? to see the total.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Ask "How much money is there? Which coin will you count first?" Line them up (under the picture) puts the biggest first.',
      'Tap a 10 dh coin to swap it for two 5 dh coins: money can be made in different ways.',
      'Ring 5 one-dirham coins to swap them for one 5 dh coin: same money, fewer coins.',
      'With a price (Price − / + in the gear), the change (or how much is still to pay) is a ? until students work it out.'],
    coach: [
      { at: ctx => { const p = bankPos(G(ctx))[10]; return R2S(ctx, p[0] - 50, p[1] - 50, 100, 100); }, say: 'Tap a coin in the bank to put it on the mat.', side: 'below' },
      { at: ctx => { const it = ctx.s.it[0]; return it ? R2S(ctx, it.x - 50, it.y - 50, 100, 100) : null; }, say: 'Tap a coin on the mat to swap it for smaller ones.', side: 'below' },
      HELPBTN],
    BREAK, total, priceDh,
  };
  TK.define(def);
})();
