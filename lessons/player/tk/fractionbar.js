/* Kit tool: fractionbar (Fraction bars). Key and setup keys as before: { k: 'fractionbar', den, shaded, bars, labelParts, answer(s), label }.
   Each bar is one whole cut into den equal parts (1 to 100); shaded parts fill from the start (more than one whole adds bars,
   up to 8); bars sets how many; labelParts writes 1/den on each part; shaded "?" with an answer opens empty and 👁 shades the
   answer (as the old "Show answer"). A full bar is ringed "1 whole". Fractions are always stacked.
   Gestures: paint (drag across parts; from a shaded part it unshades), tap a part or a bar's "1" -> bubble. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, int, NS, P2S, R2S, elC, HELPBTN, size, fracHTML } = TK.util;
  const NAMES = { 1: ['whole', 'wholes'], 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['fourth', 'fourths'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 7: ['seventh', 'sevenths'], 8: ['eighth', 'eighths'], 9: ['ninth', 'ninths'], 10: ['tenth', 'tenths'], 12: ['twelfth', 'twelfths'], 100: ['hundredth', 'hundredths'] };
  const nameOf = (d, n) => { const w = NAMES[d] || [d + 'th', d + 'ths']; return n === 1 ? w[0] : w[1]; };
  const on = s => s.on.split('').map(Number);
  const cnt = s => s.on.split('').filter(x => x === '1').length;
  const X = 70, BW = 1000, BH = 104, RH = 150, Y0 = 34;
  const geo = s => ({ W: X + BW + 40, H: Y0 + s.nb * RH - 18, pw: BW / s.d, rect: i => { const k = Math.floor(i / s.d), j = i % s.d; return [X + j * BW / s.d, Y0 + k * RH, BW / s.d, BH]; } });

  const def = {
    key: 'fractionbar', title: 'Fraction bars', icon: '▤', place: 'band', kit: 'Cells', headH: 0, winId: 'p-fractionbar',
    winW: (ctx, AW) => Math.min(AW, 1300),
    init(cfg) {
      const d = clamp(Math.round(W1.num(cfg.den)) || 4, 1, 100), q = W1.isQ(cfg.shaded);
      const tgt = q ? Math.max(0, Math.round(W1.num(Array.isArray(cfg.answers) ? cfg.answers[0] : cfg.answer)) || 0) : null;
      const sh = Object.keys(cfg).length ? Math.max(0, Math.round(W1.num(cfg.shaded)) || 0) : 3, need = Math.max(sh, tgt || 0);
      const nb = clamp(Math.round(W1.num(cfg.bars)) || Math.max(1, Math.ceil(need / d)), 1, 8);
      const a = new Array(nb * d).fill(0); for (let i = 0; i < Math.min(sh, a.length); i++) a[i] = 1;
      return { d, nb, on: a.join(''), lab: cfg.labelParts === true, tgt, rev: {} };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (typeof s.on !== 'string') s.on = '0'.repeat(s.nb * s.d); },
    read(ctx) {
      const s = ctx.s, c = cnt(s), d = s.d, w = Math.floor(c / d), r = c % d;
      const html = fracHTML(c, d) + (c > d && d > 1 ? ` = ${w}${r ? ' ' + fracHTML(r, d) : ''}` : '');
      return [{ k: 'f', label: 'Shaded', val: `${c}/${d}`, html, big: true }, { k: 'w', label: 'In words', val: `${c} ${nameOf(d, c)}`, small: true }];
    },
    edit: {
      f: ctx => ({ title: `How many parts shaded? (0 to ${8 * ctx.s.d})`, value: cnt(ctx.s), ok: v => Number.isInteger(v) && v >= 0 && v <= 8 * ctx.s.d ? def.setN(ctx.s, v) : false }),
    },
    settings: {
      d: ctx => ({ title: 'Parts in each bar (1 to 100)', value: ctx.s.d, ok: v => Number.isInteger(v) && v >= 1 && v <= 100 ? def.recut(ctx, v) : false }),
      b: ctx => ({ title: 'How many bars? (1 to 8)', value: ctx.s.nb, ok: v => Number.isInteger(v) && v >= 1 && v <= 8 ? def.bars(ctx.s, v) : false }),
    },
    extras(ctx) {
      const s = ctx.s;
      return `<span class="wy-set">Each bar in <button type="button" data-f="d" title="Parts in each bar" aria-label="Parts in each bar: ${s.d}">${s.d}</button> parts · bars <button type="button" data-f="b" title="How many bars" aria-label="How many bars: ${s.nb}">${s.nb}</button></span>` +
        `<button type="button" class="wy-tb" data-lab="1" aria-pressed="${s.lab}" title="Write the fraction on each part"><span>${s.lab ? '½ on' : '½ off'}</span></button>`;
    },
    headClick(ctx, b) { if (b.dataset.lab) ctx.act(() => { ctx.s.lab = !ctx.s.lab; }); },
    setN(s, v) {
      if (v > s.nb * s.d) this.bars(s, Math.min(8, Math.ceil(v / s.d)));
      const a = on(s); let n = cnt(s);
      for (let i = 0; i < a.length && n < v; i++) if (!a[i]) { a[i] = 1; n++; }
      for (let i = a.length - 1; i >= 0 && n > v; i--) if (a[i]) { a[i] = 0; delete s.col[i]; n--; }
      s.on = a.join('');
    },
    bars(s, nb) {
      const a = on(s);
      s.on = (nb > s.nb ? a.concat(new Array((nb - s.nb) * s.d).fill(0)) : a.slice(0, nb * s.d)).join(''); s.nb = nb;
      Object.keys(s.col).forEach(i => { if (+i >= s.on.length) delete s.col[i]; });
    },
    // cut every bar into d2 parts: each old part maps onto the new ones (exact when d2 is a multiple; else rounded, and said)
    recut(ctx, d2) {
      const s = ctx.s, d = s.d; if (d2 === d) return;
      const a = on(s), out = [], oc = {}, c0 = cnt(s);
      for (let k = 0; k < s.nb; k++) for (let j = 0; j < d2; j++) {
        const c = (j + 0.5) / d2 * d, i = k * d + Math.floor(c), v = a[i] || 0; out.push(v);
        if (s.col[i]) oc[k * d2 + j] = s.col[i];
      }
      s.d = d2; s.on = out.join(''); s.col = oc;
      if (Math.abs(cnt(s) / d2 - c0 / d) > 1e-9) setTimeout(() => ctx.toast('Rounded: those parts do not line up exactly'), 0);
    },
    answer(ctx, show) {
      const s = ctx.s; if (s.tgt == null) return;
      if (show) { s.onBefore = s.on; s.nbBefore = s.nb; while (s.nb < 8 && s.nb * s.d < s.tgt) this.bars(s, s.nb + 1); s.on = on(s).map((x, i) => i < s.tgt ? 1 : 0).join(''); }
      else if (s.onBefore != null) { s.nb = s.nbBefore; s.on = s.onBefore; delete s.onBefore; delete s.nbBefore; }
    },
    summary: ctx => { const s = ctx.s; return { den: s.d, bars: s.nb, shaded: cnt(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), a = on(s), sel = ctx.sel || {};
      let g = '';
      for (let k = 0; k < s.nb; k++) {
        const y = Y0 + k * RH;
        g += `<g data-bar="${k}" class="fb-1"><rect class="fb-bar" x="0" y="${y}" width="${X - 10}" height="${BH}" rx="12"/><text x="${X / 2 - 4}" y="${y + BH / 2}" font-size="36" text-anchor="middle" dominant-baseline="middle" class="fb-one">1</text></g>`;
        for (let j = 0; j < s.d; j++) {
          const i = k * s.d + j, [x, yy, w] = G.rect(i), c = s.col[i];
          g += `<rect class="fb-part${a[i] ? ' on' : ''}${sel.i === i ? ' hi' : ''}" data-i="${i}" x="${x.toFixed(2)}" y="${yy}" width="${w.toFixed(2)}" height="${BH}" stroke-width="${s.d > 40 ? 1 : 2.5}"${c ? ` style="fill:${esc(c)}"` : ''}/>`;
          if (s.lab && w >= 34) g += W1.fracSVG(x + w / 2, yy + BH / 2, 1, s.d, clamp(w / 3, 14, 26));
        }
        g += `<rect class="fb-edge" x="${X}" y="${y}" width="${BW}" height="${BH}"/>`;
        if (sel.bar === k) g += `<rect x="${X - 6}" y="${y - 6}" width="${BW + 12}" height="${BH + 12}" rx="8" fill="none" stroke="var(--accent)" stroke-width="4" pointer-events="none"/>`;
        if (a.slice(k * s.d, k * s.d + s.d).every(Boolean)) {
          const cx = X + BW - 60, ty = y - 12;
          g += `<rect class="g-whole" x="${X - 12}" y="${y - 12}" width="${BW + 24}" height="${BH + 24}" rx="18"/><g class="g-wtag" pointer-events="none"><rect x="${cx - 52}" y="${ty - 14}" width="104" height="28" rx="14"/><text x="${cx}" y="${ty + 1}" font-size="18" font-weight="700" text-anchor="middle" dominant-baseline="central">1 whole</text></g>`;
        }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Fraction bars">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    paint(s, i, val) { const a = on(s); if (i >= a.length) return; a[i] = val; if (!val) delete s.col[i]; s.on = a.join(''); },
    parts: '[data-i], [data-bar]',
    partLabel: (ctx, el) => el.dataset.i != null ? `Part ${+el.dataset.i % ctx.s.d + 1} of bar ${Math.floor(+el.dataset.i / ctx.s.d) + 1}` : `Bar ${+el.dataset.bar + 1}`,
    part: (ctx, el) => { const u = el.closest && el.closest('.wyt [data-i]'); return u ? 'p' + u.dataset.i : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const s = ctx.s, i = +id.slice(1); if (i >= s.on.length) return; if (c) { s.col[i] = c; if (s.on[i] === '0') this.paint(s, i, 1); s.col[i] = c; } else delete s.col[i]; },
    acts(ctx, ref) {
      const s = ctx.s, i = ref.i; if (i >= s.on.length) return null; ctx.sel = { i };
      const k = Math.floor(i / s.d), lit = s.on[i] === '1';
      return { title: `This ${nameOf(s.d, 1)}`, acts: [
        { id: 'to', ic: 'fill', label: 'Shade up to here', hint: 'Or drag across the bar', pri: true, run: () => { for (let j = k * s.d; j <= i; j++) this.paint(s, j, 1); } },
        lit ? { id: 'off', ic: 'minus', label: 'Unshade this part', hint: 'Or drag from a shaded part', run: () => this.paint(s, i, 0) }
          : { id: 'on', ic: 'plus', label: 'Shade this part', hint: 'Or drag over it', run: () => this.paint(s, i, 1) },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Two colours show 2/5 + 1/5', colour: { get: () => s.col[ref.i] || null, set: x => this.setCol(ctx, 'p' + ref.i, x) } },
        { id: 'cut', ic: 'split', label: 'Cut each part in 2', hint: `${s.d} ${nameOf(s.d, 2)} become ${s.d * 2} ${nameOf(s.d * 2, 2)}`, dis: s.d * 2 > 100, why: 'Up to 100 parts in a bar', run: () => { this.recut(ctx, s.d * 2); ref.i = ref.i * 2 + 1; ctx.sel = { i: ref.i }; } }] };
    },
    barActs(ctx, ref) {
      const s = ctx.s; if (ref.k >= s.nb) return null; ctx.sel = { bar: ref.k };
      return { title: `Bar ${ref.k + 1} (1 whole)`, acts: [
        { id: 'addb', ic: 'plus', label: 'Add a bar', hint: 'Another whole cut the same way', pri: true, dis: s.nb >= 8, why: 'Up to 8 bars', run: () => this.bars(s, s.nb + 1) },
        { id: 'rmb', ic: 'minus', label: 'Take a bar away', hint: 'Takes the last bar away', dis: s.nb <= 1, why: 'There is only one bar', run: () => { this.bars(s, s.nb - 1); ref.k = Math.min(ref.k, s.nb - 1); } },
        { id: 'cutn', ic: 'split', label: 'Cut into …', hint: 'Pick how many equal parts', run: () => { setTimeout(() => def.cutMenu(ctx), 0); return false; }, close: true },
        { id: 'clr', ic: 'trash', label: 'Unshade this bar', hint: 'Takes the shading off this whole', dis: !s.on.slice(ref.k * s.d, ref.k * s.d + s.d).includes('1'), why: 'This bar has no shading', run: () => { for (let j = ref.k * s.d; j < ref.k * s.d + s.d; j++) this.paint(s, j, 0); } }] };
    },
    cutMenu(ctx) {
      const b = ctx.root.querySelector('[data-f="d"]'); if (b) b.click();
    },
    tap(ctx, el, at) {
      TK.closePops();
      const u = el.closest && el.closest('[data-i]'), b = el.closest && el.closest('[data-bar]');
      if (u) { const ref = { i: +u.dataset.i }; ctx.sel = { i: ref.i }; ctx.draw(); return ctx.bubble(at, () => this.acts(ctx, ref)); }
      if (b) { const ref = { k: +b.dataset.bar }; ctx.sel = { bar: ref.k }; ctx.draw(); return ctx.bubble(at, () => this.barActs(ctx, ref)); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-i]'); if (!u) return; const i = +u.dataset.i, s = ctx.s;
          if (first) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = s.on[i] === '1' ? 0 : 1; }
          if (g.seen.has(i)) return; g.seen.add(i); this.paint(s, i, g.val); ctx.draw();
        },
        noRing: () => true,
      });
    },
    partC(ctx, i) { const G = geo(ctx.s), [x, y, w, h] = G.rect(clamp(i, 0, ctx.s.on.length - 1)); return P2S(ctx, x + w / 2, y + h / 2); },
    help: [
      { demo: 'paint', say: 'Drag across a bar to shade its parts.', show: ctx => ({ pts: [def.partC(ctx, 0), def.partC(ctx, Math.floor(ctx.s.d / 2)), def.partC(ctx, ctx.s.d - 1)] }) },
      { demo: 'tap', say: 'Tap a part. A bubble shows what you can do with it.', show: ctx => ({ tap: true, pts: [def.partC(ctx, Math.min(ctx.s.d - 1, 1))] }) },
      { demo: 'split', say: 'Cut each part in 2: the same amount, twice as many parts.', show: ctx => ({ tap: true, pts: [def.partC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap a ? to see the fraction. Tap the fraction to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="f"]')] }) },
    ],
    tips: ['Shade 1/2, then Cut each part in 2: the shading stays, so 1/2 = 2/4 is seen.',
      'Tap the "1" left of a bar to add or take away bars (wholes) for improper fractions.',
      'Colour 2 parts one colour and 1 part another to show 2/5 + 1/5.',
      'With shaded "?" in the set-up the bars open empty; 👁 shades the answer.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.rect(0); return R2S(ctx, x, y, BW * 0.4, BH); }, say: 'Drag across the bar to shade it.', side: 'below' },
      { at: ctx => R2S(ctx, 0, Y0, X - 10, BH), say: 'Tap the 1 to add a bar or cut the bars again.', side: 'right' },
      HELPBTN],
    cnt, geo,
  };
  void int;
  TK.define(def);
})();
