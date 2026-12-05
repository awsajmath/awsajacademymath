/* Kit tool: dotcards (Dot cards) and the dot-card use of dots. Keys and set-up keys as before:
   { k: 'dotcards', n: 0-10, layout: 'dice' | 'domino' | 'frame' | 'line' | 'scatter', parts: [3, 2] (two colours), flash: seconds },
   { k: 'dots', n } (dot cards when n is given or in a PK lesson; with no n `dots` is still the dot paper background on / off).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a dot = flip it red / blue (two colours show two parts);
   tap the card = flash it (the dots show for a moment, then hide); tap the cover = see the dots again; tap a "?" = show
   it / hide it; draw a ring round dots = make them blue (all blue already: red). Beside the card, or under it in a narrow
   room (part of the picture, no readings row): How many? and, with two colours, the red and blue parts, "?" boxes.
   Under the picture: Dots − / + (its number a "?" until How many? is shown) and Flash. Behind the gear: Layout Dice |
   Domino | Ten frame | Line | Scattered, Two colors on / off, Mix up, Flash for − / + seconds.
   Show steps: count the red, count on the blue (or count the dots), then how many. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, size } = TK.util;
  const CW = 600, CH = 360, RD = 32, QX = CW + 14, QW = 150, SW = QX + QW + 6, BH = CH + 124;
  const T = TK.util.T;
  const LAYS = [['dice', 'Dice'], ['domino', 'Domino'], ['frame', 'Ten frame'], ['line', 'Line'], ['scatter', 'Scattered']];
  const pos = s => { const f = window.AwsajTools2 && window.AwsajTools2.dotPos; return f ? f(s.n, s.lay === 'domino' && s.n > 12 ? 'dice' : s.lay, s.seed) : Array.from({ length: s.n }, (_, i) => [100 + (i % 5) * 100, 120 + Math.floor(i / 5) * 120]); };
  const parts = s => { const b = s.p.slice(0, s.n).filter(Boolean).length; return [s.n - b, b]; };
  const def = {
    key: 'dotcards', title: 'Dot cards', icon: '⚄', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-dotcards',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    fluid: 'both',                 // the "?" boxes go beside the card or under it, whichever draws the picture bigger in its room
    init(cfg) {
      const n = clamp(int(cfg.n, 3), 0, 10), lay = LAYS.some(l => l[0] === cfg.layout) ? cfg.layout : 'dice';
      const pa = Array.isArray(cfg.parts) ? cfg.parts.map(x => int(x, 0)) : [], a = pa.length >= 2 ? clamp(pa[0], 0, n) : n;
      // "How many dots?" is a "?" (subitizing), unless a loaded problem gives the number (hideAnswer: hide false);
      // the two parts show, unless one of them is the problem's answer
      return { n, lay, seed: 7, two: pa.length >= 2, p: Array.from({ length: 10 }, (_, i) => i >= a ? 1 : 0), flash: clamp(num(cfg.flash, 1.5), 0.3, 10),
        rev: { n: cfg.hide === false, p: !cfg.hideP } };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.p)) s.p = new Array(10).fill(0); while (s.p.length < 10) s.p.push(0); },
    // "How many?" and the two parts are "?" boxes beside the card (tap to show): no readings row, so the card keeps its room
    read: () => [],
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'step', k: 'n', label: 'Dots', val: s.n, html: ctx.shown('n') ? String(s.n) : '?', min: 0, max: 10,
          inc: () => { if (s.n >= 10) { ctx.toast('Up to 10 dots'); return false; } this.setN(s, s.n + 1); },
          dec: () => { if (s.n <= 0) { ctx.toast('There are no dots to take away'); return false; } this.setN(s, s.n - 1); } },
        { t: 'btn', k: 'flash', label: 'Flash the card', html: 'Flash', ic: 'eye', pri: true, noUndo: true, dis: !s.n, why: 'There are no dots to flash', run: () => this.flash(ctx) },
        { t: 'seg', k: 'lay', label: 'Layout', val: s.lay, opt: true, opts: LAYS, pick: v => { s.lay = v; } },
        { t: 'btn', k: 'two', label: s.two ? 'Two colors: on' : 'Two colors: off', ic: 'split', on: !!s.two, opt: true,
          run: () => { s.two = !s.two; if (s.two && !s.p.slice(0, s.n).some(Boolean)) for (let i = Math.ceil(s.n / 2); i < s.n; i++) s.p[i] = 1; } },
        { t: 'btn', k: 'mix', label: 'Mix up the dots', ic: 'reset', opt: true, dis: s.n < 2, why: 'Mix up needs 2 or more dots', run: () => { s.seed++; s.lay = 'scatter'; } },
        { t: 'step', k: 'fl', label: 'Flash for (seconds)', val: s.flash, min: 0.5, max: 10, opt: true,
          inc: () => { s.flash = Math.min(10, Math.round((s.flash + 0.5) * 2) / 2); }, dec: () => { s.flash = Math.max(0.5, Math.round((s.flash - 0.5) * 2) / 2); } },
      ];
    },
    setN(s, v) { if (v > s.n) for (let i = s.n; i < v; i++) s.p[i] = s.two ? s.p[i] : 0; for (let i = v; i < 10; i++) delete s.col[i]; s.n = v; },
    // what the model shows (tools_touch_test): how many once shown, the two parts once shown
    shows(ctx) { const s = ctx.s, out = []; if (ctx.shown('n')) out.push(String(s.n)); if (s.two && ctx.shown('p')) out.push(...parts(s).map(String)); return out; },
    // the number of dots shows when the problem gives it (its answer is something else); a part that is the answer is "?"
    hideAnswer(cfg, A) {
      const n = num(cfg.n, NaN); if (Number.isFinite(n)) cfg.hide = A.hit(n);
      const pa = Array.isArray(cfg.parts) ? cfg.parts.map(x => num(x, NaN)) : [];
      if (pa.some(x => Number.isFinite(x) && A.hit(x))) cfg.hideP = true;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one dot a step (2 a step when there are many), lit, with the count so far; two colors count
    // the red, then count on the blue; the last step lights How many? with the answer
    steps(ctx) {
      const s = ctx.s, n = s.n, [a, b] = parts(s); if (!n) return [];
      const two = s.two && a && b, red = [], blue = [], out = [], D = is => is.map(i => `[data-dot="${i}"] .dc-d`);
      for (let i = 0; i < n; i++) (two && s.p[i] ? blue : red).push(i);
      const per = n + 1 > 10 ? 2 : 1;
      let c = 0;
      for (let j = 0; j < red.length; j += per) { const g = red.slice(j, j + per); c += g.length; out.push({ say: two ? `${c} red.` : `${c}.`, hi: D(g), run: null }); }
      for (let j = 0; j < blue.length; j += per) { const g = blue.slice(j, j + per); c += g.length; out.push({ say: `${c - a} blue. ${a} + ${c - a} = ${c}.`, hi: D(g), run: S => { if (c === n) S.rev.p = true; } }); }
      out.push({ say: two ? `${a} and ${b} make ${n}.` : `There ${n === 1 ? 'is 1 dot' : `are ${n} dots`}.`, hi: '[data-q="n"] rect', run: S => { S.rev.n = true; S.rev.p = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { n: s.n, layout: s.lay, two: s.two, parts: parts(s), covered: !!ctx.cov, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, P = pos(s), sel = new Set(ctx.sel && ctx.sel.ids || []);
      let g = `<rect class="dc-card" data-card="1" x="6" y="6" width="${CW - 12}" height="${CH - 12}" rx="26"/>`;
      if (s.lay === 'frame') { const rows = s.n > 5 ? 2 : 1, y0 = rows === 2 ? 88 : 134; for (let r = 0; r < rows; r++) for (let c = 0; c < 5; c++) g += `<rect class="dc-box" x="${300 - 2.5 * 92 + c * 92}" y="${y0 + r * 92}" width="92" height="92"/>`; }
      if (s.lay === 'domino' || (s.lay === 'dice' && s.n > 6)) g += `<line class="dc-box" x1="300" y1="40" x2="300" y2="320"/>`;
      P.forEach((q, i) => {
        const cc = s.col[i], two = s.two && s.p[i];
        g += `<g class="dc-dot${sel.has(i) ? ' sel' : ''}" data-dot="${i}"><circle class="w2-hit" cx="${q[0]}" cy="${q[1]}" r="${RD + 10}"/><circle class="dc-d ${two ? 'dc-d2' : 'dc-d1'}" cx="${q[0]}" cy="${q[1]}" r="${RD}"${cc ? ` style="fill:${cc}"` : ''}/></g>`;
      });
      if (ctx.cov) g += `<g data-cover="1"><rect class="w2-cover" x="6" y="6" width="${CW - 12}" height="${CH - 12}" rx="26"/><text class="w2-cover-t" x="300" y="170" font-size="50" text-anchor="middle" dominant-baseline="middle">How many?</text><text class="w2-cover-t" x="300" y="236" font-size="24" text-anchor="middle" dominant-baseline="middle">Tap to see the dots again</text></g>`;
      // How many? and, with two colours, the red and blue parts ("?" until tapped): beside the card, or under it when
      // that draws the picture bigger in its room (a narrow tab)
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, below = rm.w > 0 && rm.h > 0 && Math.min(rm.w / CW, rm.h / BH) > Math.min(rm.w / SW, rm.h / CH);
      const W = below ? CW : SW, H = below ? BH : CH, on = ctx.shown('n'), [a, b] = parts(s), po = ctx.shown('p');
      const red = (x, y, t, z) => T(x, y, t, z, '', 'middle', 700).replace('<text', '<text style="fill:var(--w1-red)"'), blue = (x, y, t, z) => T(x, y, t, z, '', 'middle', 700).replace('<text', '<text style="fill:var(--w2-cube)"');
      if (below) {
        const y0 = CH + 12;
        g += T(118, y0 + 50, 'How many?', W1.fitSize('How many?', 220, 34), 't-ink');
        g += `<g class="w2-q${on ? ' on' : ''}" data-q="n"><rect x="236" y="${y0}" width="120" height="100" rx="16"/>` + T(296, y0 + 52, on ? String(s.n) : '?', 64, '', 'middle', 700) + '</g>';
        if (s.two) g += `<g class="w2-q${po ? ' on' : ''}" data-q="p"><rect x="380" y="${y0}" width="214" height="100" rx="16"/>` +
          (po ? red(432, y0 + 52, String(a), 56) + T(487, y0 + 54, 'and', 26, '') + blue(542, y0 + 52, String(b), 56) : T(487, y0 + 52, '?', 64, '', 'middle', 700)) + '</g>';
      } else {
        const qc = QX + QW / 2;
        g += T(qc, 30, 'How many?', W1.fitSize('How many?', QW, 30), 't-ink');
        g += `<g class="w2-q${on ? ' on' : ''}" data-q="n"><rect x="${QX}" y="56" width="${QW}" height="120" rx="16"/>` + T(qc, 118, on ? String(s.n) : '?', 72, '', 'middle', 700) + '</g>';
        if (s.two) g += `<g class="w2-q${po ? ' on' : ''}" data-q="p"><rect x="${QX}" y="196" width="${QW}" height="158" rx="16"/>` +
          (po ? red(qc, 238, String(a), 54) + `<line x1="${QX + 30}" x2="${QX + QW - 30}" y1="275" y2="275" stroke="var(--line)" stroke-width="3"/>` + blue(qc, 314, String(b), 54) : T(qc, 275, '?', 64, '', 'middle', 700)) + '</g>';
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Dot card">${g}</svg>`;
      size(ctx, W, H);
    },
    flash(ctx) {
      clearTimeout(ctx._fl); ctx.cov = false; ctx.draw();
      ctx._fl = setTimeout(() => { if (!ctx.root.isConnected) return; ctx.cov = true; ctx.draw(); }, ctx.s.flash * 1000);
      ctx.toast(`Look! The dots hide in ${ctx.s.flash} seconds`);
    },
    parts: '[data-dot], [data-card], [data-q]',
    partLabel: (ctx, el) => el.dataset.dot ? 'Dot ' + (+el.dataset.dot + 1) : el.dataset.q === 'n' ? 'How many dots?' : el.dataset.q ? 'Red and blue' : 'The dot card',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-dot]'); return c ? 'd' + c.dataset.dot : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (i >= ctx.s.n) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // dots made blue (on) or red: two colours turn on
    paint(s, ids, on) { if (!s.two) { s.two = true; s.p = s.p.map(() => 0); } ids.forEach(i => { s.p[i] = on ? 1 : 0; delete s.col[i]; }); },
    // a tap acts at once (no pop-up): a dot flips red / blue, the card flashes, the cover goes
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s; ctx.sel = null;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
      if (ctx.cov) { ctx.cov = false; clearTimeout(ctx._fl); return ctx.draw(); }
      const d = el.closest && el.closest('[data-dot]');
      if (d) { const i = +d.dataset.dot; if (i >= s.n) return; return ctx.act(() => this.paint(s, [i], !(s.two && s.p[i]))); }
      if (el.closest && el.closest('[data-card]') && s.n) return this.flash(ctx);
    },
    onReset(ctx) { ctx.cov = false; clearTimeout(ctx._fl); },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        // a ring makes the dots in it blue (all blue already: red), the one thing a ring does
        ring: ids => { const s = ctx.s; ids = ids.filter(i => i < s.n); if (!ids.length) return ctx.draw(); const on = !(s.two && ids.every(i => s.p[i]));
          ctx.act(() => this.paint(s, ids, on)); ctx.toast(`${W2.plural(ids.length, 'dot')} made ${on ? 'blue' : 'red'}`); },
        inside: r => { const s = ctx.s, ids = []; pos(s).forEach((q, i) => { const inn = W1.inRect(r, q[0], q[1]); const el = v.box.querySelector(`[data-dot="${i}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(i); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    dotC(ctx, i) { const q = pos(ctx.s)[i]; return q ? P2S(ctx, q[0], q[1]) : P2S(ctx, 300, 180); },
    help: [
      { demo: 'tap', say: 'Tap the card (or Flash) to flash it: look fast, then say how many.', show: ctx => ({ tap: true, pts: [P2S(ctx, 40, 40)] }) },
      { demo: 'tap', say: 'Tap a dot to make it blue. Two colors show two parts.', show: ctx => ({ tap: true, pts: [def.dotC(ctx, 0)] }) },
      { demo: 'circle', say: 'Draw a ring around some dots to make them all blue.', show: ctx => ({ pts: ellipse(ctx, 300, 180, 150, 90) }) },
      { demo: 'step', say: 'Use Dots − and + for 1 less or 1 more dot.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many dots.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q="n"]')] }) },
    ],
    tips: ['Flash the card and ask "How many? How did you see them?" before showing the number.',
      'Two colors show the parts: "I see 3 and 2." Tap dots or ring them to change the parts.',
      'Change the layout in the gear: dice and ten-frame patterns help students see without counting.',
      'Mix up (in the gear) scatters the same dots: is it still 5?'],
    coach: [
      { at: ctx => R2S(ctx, 6, 6, CW - 12, CH - 12), say: 'Tap the card to flash it.', side: 'right' },
      { at: ctx => { const q = pos(ctx.s)[0]; return q ? R2S(ctx, q[0] - RD, q[1] - RD, 2 * RD, 2 * RD) : null; }, say: 'Tap a dot to change its color.', side: 'right' },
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
