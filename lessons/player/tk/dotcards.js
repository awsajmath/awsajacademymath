/* Kit tool: dotcards (Dot cards) and the dot-card use of dots. Keys and set-up keys as before:
   { k: 'dotcards', n: 0-10, layout: 'dice' | 'domino' | 'frame' | 'line' | 'scatter', parts: [3, 2] (two colours), flash: seconds },
   { k: 'dots', n } (dot cards when n is given or in a PK lesson; with no n `dots` is still the dot paper background on / off).
   Gestures: tap the card -> bubble (flash, two colours, mix up, next card); tap a dot -> bubble (switch its colour, colour, take
   it away); ring dots -> group bubble (make them red / blue, colour them); − / + at the top; tap the cover to see the dots again. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const CW = 600, CH = 360, RD = 32;
  const LAYS = [['dice', 'Dice'], ['domino', 'Domino'], ['frame', 'Ten frame'], ['line', 'Line'], ['scatter', 'Scattered']];
  const pos = s => { const f = window.AwsajTools2 && window.AwsajTools2.dotPos; return f ? f(s.n, s.lay === 'domino' && s.n > 12 ? 'dice' : s.lay, s.seed) : Array.from({ length: s.n }, (_, i) => [100 + (i % 5) * 100, 120 + Math.floor(i / 5) * 120]); };
  const parts = s => { const b = s.p.slice(0, s.n).filter(Boolean).length; return [s.n - b, b]; };
  const def = {
    key: 'dotcards', title: 'Dot cards', icon: '⚄', place: 'tab', kit: 'Counting', headH: 70, winId: 'p-dotcards',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) {
      const n = clamp(int(cfg.n, 3), 0, 10), lay = LAYS.some(l => l[0] === cfg.layout) ? cfg.layout : 'dice';
      const pa = Array.isArray(cfg.parts) ? cfg.parts.map(x => int(x, 0)) : [], a = pa.length >= 2 ? clamp(pa[0], 0, n) : n;
      return { n, lay, seed: 7, two: pa.length >= 2, p: Array.from({ length: 10 }, (_, i) => i >= a ? 1 : 0), flash: clamp(num(cfg.flash, 1.5), 0.3, 10) };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.p)) s.p = new Array(10).fill(0); while (s.p.length < 10) s.p.push(0); },
    read(ctx) {
      const s = ctx.s, out = [];
      if (s.two) { const [a, b] = parts(s); out.push({ k: 'p', label: 'Red and blue', val: `${a} and ${b}`, small: true }); }
      out.push({ k: 'n', label: 'How many dots?', val: String(s.n), big: true });
      return out;
    },
    edit: { n: ctx => ({ title: 'How many dots? (0 to 10)', value: ctx.s.n, ok: v => Number.isInteger(v) && v >= 0 && v <= 10 ? def.setN(ctx.s, v) : false }) },
    setN(s, v) { if (v > s.n) for (let i = s.n; i < v; i++) s.p[i] = s.two ? s.p[i] : 0; for (let i = v; i < 10; i++) delete s.col[i]; s.n = v; },
    settings: { lay: ctx => ({ title: 'How the dots are laid out', value: ctx.s.lay, choice: LAYS, ok: v => { ctx.s.lay = v; } }) },
    extras(ctx) { const l = LAYS.find(x => x[0] === ctx.s.lay); return `<span class="wy-set">Layout <button type="button" data-f="lay" aria-label="Layout: ${l[1]}">${l[1]}</button></span>`; },
    summary: ctx => { const s = ctx.s; return { n: s.n, layout: s.lay, two: s.two, parts: parts(s), covered: !!ctx.cov, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, P = pos(s), sel = new Set(ctx.sel && ctx.sel.ids || []);
      let g = `<rect class="dc-card${ctx.sel && ctx.sel.card ? ' hi' : ''}" data-card="1" x="6" y="6" width="${CW - 12}" height="${CH - 12}" rx="26"${ctx.sel && ctx.sel.card ? ' style="stroke:var(--accent);stroke-width:6"' : ''}/>`;
      if (s.lay === 'frame') { const rows = s.n > 5 ? 2 : 1, y0 = rows === 2 ? 88 : 134; for (let r = 0; r < rows; r++) for (let c = 0; c < 5; c++) g += `<rect class="dc-box" x="${300 - 2.5 * 92 + c * 92}" y="${y0 + r * 92}" width="92" height="92"/>`; }
      if (s.lay === 'domino' || (s.lay === 'dice' && s.n > 6)) g += `<line class="dc-box" x1="300" y1="40" x2="300" y2="320"/>`;
      P.forEach((q, i) => {
        const cc = s.col[i], two = s.two && s.p[i];
        g += `<g class="dc-dot${sel.has(i) ? ' sel' : ''}" data-dot="${i}"><circle class="w2-hit" cx="${q[0]}" cy="${q[1]}" r="${RD + 10}"/><circle class="dc-d ${two ? 'dc-d2' : 'dc-d1'}" cx="${q[0]}" cy="${q[1]}" r="${RD}"${cc ? ` style="fill:${cc}"` : ''}/></g>`;
      });
      if (ctx.cov) g += `<g data-cover="1"><rect class="w2-cover" x="6" y="6" width="${CW - 12}" height="${CH - 12}" rx="26"/><text class="w2-cover-t" x="300" y="170" font-size="50" text-anchor="middle" dominant-baseline="middle">How many?</text><text class="w2-cover-t" x="300" y="236" font-size="24" text-anchor="middle" dominant-baseline="middle">Tap to see the dots again</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${CW} ${CH}" xmlns="${NS}" role="img" aria-label="Dot card">${g}</svg>`;
      size(ctx, CW, CH);
      W2.stepHead(ctx, 'Dots', 'Take away 1 dot', 'Add 1 dot');
    },
    flash(ctx) {
      clearTimeout(ctx._fl); ctx.cov = false; ctx.draw();
      ctx._fl = setTimeout(() => { if (!ctx.root.isConnected) return; ctx.cov = true; ctx.draw(); }, ctx.s.flash * 1000);
      ctx.toast(`Look! The dots hide in ${ctx.s.flash} seconds`);
    },
    parts: '[data-dot], [data-card]',
    partLabel: (ctx, el) => el.dataset.dot ? 'Dot ' + (+el.dataset.dot + 1) : 'The dot card',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-dot]'); return c ? 'd' + c.dataset.dot : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (i >= ctx.s.n) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    cardActs(ctx) {
      const s = ctx.s; ctx.sel = { card: true };
      return { title: 'The dot card', acts: [
        { id: 'flash', ic: 'eye', label: 'Flash', hint: `Shows the dots for ${s.flash} seconds`, pri: true, close: true, run: () => { setTimeout(() => this.flash(ctx), 0); return false; } },
        { id: 'two', ic: 'split', label: s.two ? 'One colour' : 'Two colours', hint: s.two ? 'All the dots red' : 'See the number in 2 parts', run: () => { s.two = !s.two; if (s.two && !s.p.slice(0, s.n).some(Boolean)) for (let i = Math.ceil(s.n / 2); i < s.n; i++) s.p[i] = 1; } },
        { id: 'mix', ic: 'reset', label: 'Mix up', hint: 'The same dots, scattered a new way', run: () => { s.seed++; s.lay = 'scatter'; } },
        { id: 'next', ic: 'next', label: 'Next card', hint: 'One more dot (after 10, back to 1)', run: () => { this.setN(s, s.n >= 10 ? 1 : s.n + 1); s.rev.n = false; s.all = false; } }] };
    },
    dotActs(ctx, i) {
      const s = ctx.s; if (i >= s.n) return null; ctx.sel = { ids: [i] };
      return { title: 'Dot ' + (i + 1), acts: [
        { id: 'sw', ic: 'reset', label: s.two && s.p[i] ? 'Make it red' : 'Make it blue', hint: 'Two colours show two parts', pri: true, run: () => { if (!s.two) { s.two = true; s.p = s.p.map(() => 0); } s.p[i] = s.p[i] ? 0 : 1; delete s.col[i]; } },
        W2.colAct(() => s.col[i] || null, c => this.setCol(ctx, 'd' + i, c), 'Pick any colour for this dot'),
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or tap − at the top', close: true, run: () => { s.p.splice(i, 1); s.p.push(0); const c = {}; Object.keys(s.col).forEach(k => { if (+k < i) c[k] = s.col[k]; else if (+k > i) c[+k - 1] = s.col[k]; }); s.col = c; s.n--; } }] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; ref.ids = ref.ids.filter(i => i < s.n); if (!ref.ids.length) return null; ctx.sel = { ids: ref.ids };
      return { title: `${W2.plural(ref.ids.length, 'dot')} circled`, acts: [
        { id: 'blue', ic: 'split', label: 'Make them blue', hint: 'The other part of the number', pri: true, run: () => { if (!s.two) { s.two = true; s.p = s.p.map(() => 0); } ref.ids.forEach(i => { s.p[i] = 1; delete s.col[i]; }); } },
        { id: 'red', ic: 'split', label: 'Make them red', hint: 'The first part of the number', run: () => { ref.ids.forEach(i => { s.p[i] = 0; delete s.col[i]; }); } },
        W2.colAct(() => s.col[ref.ids[0]] || null, c => ref.ids.forEach(i => this.setCol(ctx, 'd' + i, c)), 'Show this group in one colour', 'Colour them')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      if (ctx.cov) { ctx.cov = false; clearTimeout(ctx._fl); return ctx.draw(); }
      const d = el.closest && el.closest('[data-dot]');
      if (d) { const i = +d.dataset.dot; ctx.sel = { ids: [i] }; ctx.draw(); return ctx.bubble(at, () => this.dotActs(ctx, i)); }
      if (el.closest && el.closest('svg')) { ctx.sel = { card: true }; ctx.draw(); return ctx.bubble(at, () => this.cardActs(ctx)); }
    },
    onReset(ctx) { ctx.cov = false; clearTimeout(ctx._fl); },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (!b) return; ctx.act(() => { const s = ctx.s, n = s.n + +b.dataset.d; if (n < 0 || n > 10) { ctx.toast(n < 0 ? 'There are no dots to take away' : 'Up to 10 dots'); return false; } this.setN(s, n); }); });
      W1.gestures(ctx, {
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: r => { const s = ctx.s, ids = []; pos(s).forEach((q, i) => { const inn = W1.inRect(r, q[0], q[1]); const el = v.box.querySelector(`[data-dot="${i}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(i); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    dotC(ctx, i) { const q = pos(ctx.s)[i]; return q ? P2S(ctx, q[0], q[1]) : P2S(ctx, 300, 180); },
    help: [
      { demo: 'tap', say: 'Tap the card to flash it: look fast, then say how many.', show: ctx => ({ tap: true, pts: [P2S(ctx, 40, 40)] }) },
      { demo: 'tap', say: 'Tap a dot to make it blue. Two colours show two parts.', show: ctx => ({ tap: true, pts: [def.dotC(ctx, 0)] }) },
      { demo: 'circle', say: 'Draw a ring around some dots to make them all blue.', show: ctx => ({ pts: ellipse(ctx, 300, 180, 150, 90) }) },
      { demo: 'step', say: 'Tap + or − at the top for 1 more or 1 less dot.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-head .wy-step[data-d="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many dots.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Flash the card (tap it) and ask "How many? How did you see them?" before showing the number.',
      'Two colours show the parts: "I see 3 and 2." Tap dots or ring them to change the parts.',
      'Change the layout at the top: dice and ten-frame patterns help students see without counting.',
      'Mix up scatters the same dots: is it still 5?'],
    coach: [
      { at: ctx => R2S(ctx, 6, 6, CW - 12, CH - 12), say: 'Tap the card to flash it.', side: 'right' },
      { at: ctx => { const q = pos(ctx.s)[0]; return q ? R2S(ctx, q[0] - RD, q[1] - RD, 2 * RD, 2 * RD) : null; }, say: 'Tap a dot to change its colour.', side: 'right' },
      HELPBTN],
    LAYS, partsOf: parts,
  };
  TK.define(def);
  // dots: dot cards when the problem gives a number (or in a PK lesson); with no number the old dot paper toggle stays
  const X = window.LESSON_TOOLS_EXTRA;
  if (X && X.dots && !X.dots._wy) {
    const old = X.dots[1];
    X.dots[1] = function (c) {
      const has = c && typeof c === 'object' && typeof c.k === 'string' && c.n != null;
      return TK.wants('dotcards') && (has || /^PK/.test(TK.util.grade())) ? TK.open('dotcards', has ? c : {}) : old.apply(this, arguments);
    };
    X.dots._wy = true; X.dots._old = old;
  }
})();
