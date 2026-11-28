/* Kit tool: coins (Money: Qatari dirham coins and riyal notes) and its alias money. Keys and set-up keys as before:
   { k: 'coins', coins: [50, 25, 10, 5, 1] (dh; "25 dh", 0.25, old p n d q h), bills | notes: [1, 5, 10, ...] (QR), price ("45 dh",
   "QR 4.50"; a plain number is dirhams unless only notes are shown), total: true (the total shows at once), grade }.
   Money words by grade (TOOL_SPECS 1.5, as tools.js): up to Grade 2 in dirhams, Grade 3 "QR 1 and 25 dh", Grade 4+ "QR 1.25".
   Generic plain coins (circles with the amount) and notes (rectangles): never the real designs.
   Gestures: drag from the bank (top) onto the mat = a new coin; drag a coin on the mat to move it, back to the bank (or off) to
   take it away; ring coins on the mat -> group bubble (make one coin / note, colour, take away); tap a coin -> bubble (break into
   smaller coins, copy, colour, take away); tap the bank -> add one; tap the mat -> line them up / take all away. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size, esc } = TK.util;
  const W = 1000, TRAY = 228, CR = { 1: 38, 5: 42, 10: 47, 25: 52, 50: 57 }, NW = 150, NH = 72;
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
  const H = s => Math.max(TRAY + 320, ...s.it.map(it => it.y + dim(it.v)[1] / 2 + 24));
  function coinSVG(ctx, v, x, y, attrs, cc) {
    const g = G(ctx);
    if (isNote(v)) return `<g class="mo-note" ${attrs}><rect class="n" x="${x - NW / 2}" y="${y - NH / 2}" width="${NW}" height="${NH}" rx="8"${cc ? ` style="fill:${cc}"` : ''}/>` +
      `<rect class="r" x="${x - NW / 2 + 7}" y="${y - NH / 2 + 7}" width="${NW - 14}" height="${NH - 14}" rx="5"/>` +
      `<text class="mo-t" x="${x}" y="${y + 1}" font-size="${String(v / 100).length > 2 ? 28 : 32}" text-anchor="middle" dominant-baseline="middle">QR ${(v / 100).toLocaleString('en-US')}</text></g>`;
    const r = CR[v] || 40, t = W2.coinTxt(v, g), fs = g >= 4 ? r * 0.62 : r * (String(v).length > 1 ? 0.78 : 0.9);
    return `<g class="mo-coin" ${attrs}><circle class="c" cx="${x}" cy="${y}" r="${r}"${cc ? ` style="fill:${cc}"` : ''}/><circle class="r" cx="${x}" cy="${y}" r="${r - 6}"/>` +
      (g >= 4 ? `<text class="mo-t" x="${x}" y="${y + 1}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${t}</text>`
        : `<text class="mo-t" x="${x}" y="${y - r * 0.12}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${t}</text><text class="mo-t" x="${x}" y="${y + r * 0.5}" font-size="${r * 0.46}" text-anchor="middle" dominant-baseline="middle">dh</text>`) + '</g>';
  }
  function bankPos(g) {        // coins in the top row, then 2 notes; the other notes in the second row
    const B = bank(g), out = {};
    let x = 30; B.filter(v => !isNote(v)).forEach(v => { const r = CR[v]; out[v] = [x + r, 62]; x += 2 * r + 34; });
    B.filter(isNote).forEach((v, i) => { out[v] = i < 2 ? [x - 10 + NW / 2 + i * (NW + 14), 62] : [30 + NW / 2 + (i - 2) * (NW + 16), 166]; });
    return out;
  }
  const word = (v, ctx) => isNote(v) ? 'QR ' + (v / 100).toLocaleString('en-US') + ' note' : (G(ctx) >= 4 ? 'QR ' + (v / 100).toFixed(2) : v + ' dh') + ' coin';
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
      const s = { it, nid: id, price: st.price != null ? st.price : null, grade: st.grade != null ? st.grade : null, rev: Object.assign({ p: true }, st.total === true ? { t: true } : {}) };
      layout(s); return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, g = G(ctx), t = total(s), p = priceDh(s), out = [];
      if (p != null) out.push({ k: 'p', label: 'Price', val: W2.money(p, g) });
      out.push({ k: 't', label: 'Total', val: W2.money(t, g), big: p == null });
      if (p != null && t !== p) out.push({ k: 'd', label: t > p ? 'Change' : 'Still to pay', val: W2.money(Math.abs(t - p), g), small: true });
      return out;
    },
    edit: {
      p: ctx => { const g = G(ctx); return { title: g >= 4 ? 'The price in QR (like 4.50)' : 'The price in dirhams', value: '', dot: g >= 4, ok: v => v >= 0 && v <= 100000 ? void (ctx.s.price = g >= 4 ? 'QR ' + v : v + ' dh', ctx.s.rev.p = true) : false }; },
    },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, total: total(s), price: priceDh(s), values: s.it.map(x => x.v), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    note(ctx) { const s = ctx.s; return s.it.length ? '' : '<span>Drag coins and notes from the bank onto the mat.</span>'; },
    draw(ctx) {
      const { s, v } = ctx, g = G(ctx), BP = bankPos(g), sel = new Set(ctx.sel && ctx.sel.ids || []), hh = H(s);
      let o = `<rect class="w2-tray${ctx.sel && ctx.sel.tray ? ' hi' : ''}" data-tray="1" x="6" y="6" width="${W - 12}" height="${TRAY - 12}" rx="18"/>` +
        `<text class="w2-lab w2-tag" x="${W - 24}" y="${TRAY - 20}" font-size="30" text-anchor="end">Bank</text>` +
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
    itActs(ctx, ref) {
      const s = ctx.s, it = s.it.find(x => x.id === ref.id); if (!it) return null; ctx.sel = { ids: [it.id] };
      return { title: word(it.v, ctx), acts: [
        { id: 'brk', ic: 'brk', label: 'Swap for smaller ones', hint: BREAK[it.v] ? `${BREAK[it.v].length} ${isNote(BREAK[it.v][0]) ? 'notes' : 'coins'} that make the same` : '', pri: true, dis: !BREAK[it.v], why: '1 dirham is the smallest coin', close: true, run: () => this.brk(ctx, it.id) },
        { id: 'copy', ic: 'plus', label: 'Add one more', hint: 'Or drag one from the bank', run: () => this.add(ctx, it.v) },
        W2.colAct(() => s.col[it.id] || null, c => this.setCol(ctx, 'm' + it.id, c), 'Mark this one with a colour'),
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or drag it back to the bank', close: true, run: () => this.take(ctx, [it.id]) }] };
    },
    bankActs(ctx, val) {
      ctx.sel = { tray: true };
      return { title: word(val, ctx), acts: [
        { id: 'add', ic: 'plus', label: 'Put one on the mat', hint: 'Or drag it onto the mat', pri: true, run: () => this.add(ctx, val) },
        { id: 'add5', ic: 'plus', label: 'Put 5 on the mat', hint: 'Count them in fives', run: () => { for (let i = 0; i < 5; i++) if (this.add(ctx, val) === false) break; } }] };
    },
    matActs(ctx) {
      const s = ctx.s; ctx.sel = { mat: true };
      return { title: 'The mat', acts: [
        { id: 'line', ic: 'split', label: 'Line them up', hint: 'Biggest first: easier to count', pri: true, dis: !s.it.length, why: 'The mat is empty', run: () => { s.it.sort((a, b) => b.v - a.v); layout(s); } },
        { id: 'clear', ic: 'trash', label: 'Take them all away', hint: 'Empties the mat', dis: !s.it.length, why: 'The mat is empty', close: true, run: () => { s.it = []; s.col = {}; } }] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; if (ref.gone) return null; ref.ids = ref.ids.filter(i => s.it.some(x => x.id === i)); if (!ref.ids.length) return null;
      ctx.sel = { ids: ref.ids }; const sum = s.it.filter(x => ref.ids.includes(x.id)).reduce((a, x) => a + x.v, 0), ok = this.canMake(s, ref.ids);
      return { title: `${W2.plural(ref.ids.length, 'piece')} circled: ${W2.money(sum, G(ctx))}`, acts: [
        { id: 'make', ic: 'make', label: ok ? `Swap for 1 ${word(sum, ctx)}` : 'Swap for 1 coin or note', hint: 'Same money, fewer pieces', pri: true, dis: !ok, why: ref.ids.length < 2 ? 'Circle 2 or more coins' : 'No one coin or note is worth that', close: true, run: () => { this.make(ctx, ref.ids); ref.gone = true; } },
        W2.colAct(() => s.col[ref.ids[0]] || null, c => ref.ids.forEach(i => this.setCol(ctx, 'm' + i, c)), 'Show this group in one colour', 'Colour them'),
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes the circled money off the mat', close: true, run: () => { this.take(ctx, ref.ids); ref.gone = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const it = el.closest && el.closest('[data-it]'), bk = el.closest && el.closest('[data-bank]');
      if (it) { const ref = { id: +it.dataset.it }; ctx.sel = { ids: [ref.id] }; ctx.draw(); return ctx.bubble(at, () => this.itActs(ctx, ref)); }
      if (bk) { const val = +bk.dataset.bank; ctx.sel = { tray: true }; ctx.draw(); return ctx.bubble(at, () => this.bankActs(ctx, val)); }
      if (el.closest && el.closest('[data-mat]')) { ctx.sel = { mat: true }; ctx.draw(); return ctx.bubble(at, () => this.matActs(ctx)); }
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
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: r => { const s = ctx.s, ids = []; s.it.forEach(it => { const inn = W1.inRect(r, it.x, it.y); const el = v.box.querySelector(`[data-it="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => this.canMake(ctx.s, ids),
      });
    },
    itC(ctx, i) { const it = ctx.s.it[clamp(i, 0, ctx.s.it.length - 1)]; return it ? P2S(ctx, it.x, it.y) : null; },
    bankC(ctx, val) { const p = bankPos(G(ctx))[val]; return p ? P2S(ctx, p[0], p[1]) : null; },
    help: [
      { demo: 'drag', say: 'Drag a coin or a note from the bank onto the mat.', show: ctx => ({ pts: [def.bankC(ctx, 10), P2S(ctx, 500, TRAY + 200)] }) },
      { demo: 'tap', say: 'Tap a coin to swap it for smaller ones, or take it away.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 0) || def.bankC(ctx, 10)] }) },
      { demo: 'circle', say: 'Draw a ring around coins to swap them for 1 coin.', show: ctx => ({ pts: ellipse(ctx, 200, TRAY + 70, 190, 60) }) },
      { demo: 'field', say: 'Tap the ? to see the total.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Ask "How much money is there? Which coin will you count first?" Lining them up biggest first helps.',
      'Swap a 10 dh coin for two 5 dh coins (tap it) to show that money can be made in different ways.',
      'Ring 5 one-dirham coins and swap them for one 5 dh coin: same money, fewer coins.',
      'With a price, the header shows the change (or how much is still to pay); keep it ? until students work it out.'],
    coach: [
      { at: ctx => { const p = bankPos(G(ctx))[10]; return R2S(ctx, p[0] - 40, p[1] - 40, 80, 80); }, say: 'Drag a coin from the bank onto the mat.', side: 'below' },
      { at: ctx => { const it = ctx.s.it[0]; return it ? R2S(ctx, it.x - 45, it.y - 45, 90, 90) : null; }, say: 'Tap a coin to see what you can do.', side: 'below' },
      HELPBTN],
    BREAK, total, priceDh,
  };
  TK.define(def);
})();
