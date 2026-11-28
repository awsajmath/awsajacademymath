/* Kit tool: mixedfrac (Mixed numbers; key fractioncircles = the same tool with circles and one reading). Set-up keys as before:
   { k: 'mixedfrac', whole, num, den (up to 12 parts in a whole; num may be "?"), shape: 'square' | 'circle', show: 'mixed'
   (the mixed number is given, the improper fraction is the question) | 'improper' (the other way) } and
   { k: 'fractioncircles', den, shaded } (circles; the shaded fraction is the reading; more than one whole: both readings).
   Gestures: drag across the parts to shade them (from a shaded part it unshades); tap a part -> bubble (shade / unshade it,
   fill or empty its whole, colour the whole). Header: the mixed number and the improper fraction (stacked, ? when they are the
   question), the shape, the parts in a whole and the wholes. Every part of a whole is exactly the same size. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size, fracHTML, parseNum } = TK.util;
  const W = 900, GAP = 24, Y0 = 20;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const gridOf = d => { if (d <= 5) return [d, 1]; for (const r of [2, 3]) if (d % r === 0 && d / r <= 6) return [d / r, r]; return [d, 1]; };
  const cnt = s => s.on.filter(Boolean).length;
  const mxH = (c, d) => { const w = Math.floor(c / d), r = c % d; return r ? (w ? w + ' ' : '') + fracHTML(r, d) : String(w); };
  const mxT = (c, d) => { const w = Math.floor(c / d), r = c % d; return r ? (w ? w + ' and ' : '') + r + ' over ' + d : String(w); };
  const def = {
    key: 'mixedfrac', aliases: ['fractioncircles'], title: 'Mixed numbers', icon: '◔', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-mixedfrac',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg, ctx) {
      const fc = ctx.key === 'fractioncircles';
      if (fc) { const has = Object.keys(cfg).filter(k => k !== 'k').length > 0; cfg = has ? Object.assign({ shape: 'circle', den: 4, num: cfg.shaded != null ? cfg.shaded : 1 }, cfg) : { shape: 'circle', den: 4, num: 1 }; }
      const d = clamp(Math.round(num(cfg.den)) || 4, 1, 12), wn = num(cfg.whole), nn = num(cfg.num);
      let c = cfg.whole != null && Number.isFinite(wn) && Number.isFinite(nn) ? wn * d + nn : Number.isFinite(nn) ? nn : NaN;
      if (!Number.isFinite(c)) { const a = parseNum(Array.isArray(cfg.answers) ? cfg.answers[0] : cfg.answer); c = Number.isFinite(a) ? a * d : (cfg.num == null && cfg.whole == null ? 11 : 0); }
      c = clamp(Math.round(c) || 0, 0, 8 * d);
      const nW = clamp(Math.ceil(c / d), 1, 8), reading = fc && c <= d ? 'fraction' : null;
      const wholeGiven = cfg.whole != null && !isQ(cfg.whole);
      const mixedQ = cfg.show === 'improper' || isQ(cfg.whole) || (isQ(cfg.num) && wholeGiven), impQ = cfg.show === 'mixed' || (isQ(cfg.num) && !wholeGiven && !isQ(cfg.whole));
      return { d, nW, on: Array.from({ length: nW * d }, (_, i) => i < c), shape: cfg.shape === 'circle' ? 'circle' : 'square', reading, rev: { mx: !mixedQ, im: !impQ, fr: !fc } };
    },
    read(ctx) {
      const s = ctx.s, c = cnt(s);
      if (s.reading) return [{ k: 'fr', label: 'Shaded', val: c + ' over ' + s.d, html: fracHTML(c, s.d), big: true }];
      return [{ k: 'mx', label: 'Mixed number', val: mxT(c, s.d), html: mxH(c, s.d) }, { k: 'im', label: 'Improper fraction', val: c + ' over ' + s.d, html: fracHTML(c, s.d), big: true }];
    },
    settings: {
      d: ctx => ({ title: 'Parts in a whole (1 to 12)', value: '', ok: v => v >= 1 && v <= 12 ? void def.reshape(ctx.s, Math.round(v), ctx.s.nW) : false }),
      w: ctx => ({ title: 'Wholes (1 to 8)', value: ctx.s.nW, digits: true, max: 8, ok: v => v >= 1 && v <= 8 ? void def.reshape(ctx.s, ctx.s.d, v) : false }),
    },
    reshape(s, d, nW) { const c = Math.min(cnt(s), nW * d); s.d = d; s.nW = nW; s.on = Array.from({ length: nW * d }, (_, i) => i < c); s.col = {}; },
    extras: ctx => W3.seg('Shape', [['square', 'Squares'], ['circle', 'Circles']], ctx.s.shape, 'data-sh') +
      `<span class="wy-set small">Parts <button type="button" data-f="d" aria-label="Parts in a whole">${ctx.s.d}</button> wholes <button type="button" data-f="w" aria-label="Wholes">${ctx.s.nW}</button></span>`,
    headClick(ctx, b) { if (b.dataset.sh && b.dataset.sh !== ctx.s.shape) ctx.act(() => { ctx.s.shape = b.dataset.sh; }); },
    summary: ctx => { const s = ctx.s, c = cnt(s); return { den: s.d, wholes: s.nW, shaded: c, whole: Math.floor(c / s.d), num: c % s.d, shape: s.shape, reading: s.reading, on: s.on.map(x => x ? 1 : 0).join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geo(s) { const per = Math.min(s.nW, 4), S = Math.min(170, (860 - (per - 1) * GAP) / per), rows = Math.ceil(s.nW / per); return { per, S, rows, x0: (W - (per * S + (per - 1) * GAP)) / 2, at: k => [(W - (per * S + (per - 1) * GAP)) / 2 + (k % per) * (S + GAP), Y0 + Math.floor(k / per) * (S + GAP)] }; },
    partPath(s, G, i) {
      const k = Math.floor(i / s.d), j = i % s.d, [x, y] = G.at(k), S = G.S;
      if (s.shape === 'square') { const [gc, gr] = gridOf(s.d), w = S / gc, h = S / gr; return { rect: [x + (j % gc) * w, y + Math.floor(j / gc) * h, w, h] }; }
      const cx = x + S / 2, cy = y + S / 2, r = S / 2 - 2;
      if (s.d === 1) return { circle: [cx, cy, r] };
      const a0 = 2 * Math.PI * j / s.d - Math.PI / 2, a1 = 2 * Math.PI * (j + 1) / s.d - Math.PI / 2, f = v => v.toFixed(2);
      return { d: `M${f(cx)} ${f(cy)} L${f(cx + r * Math.cos(a0))} ${f(cy + r * Math.sin(a0))} A${r} ${r} 0 ${s.d === 2 ? 1 : 0} 1 ${f(cx + r * Math.cos(a1))} ${f(cy + r * Math.sin(a1))} Z`, c: [cx + r * 0.55 * Math.cos((a0 + a1) / 2), cy + r * 0.55 * Math.sin((a0 + a1) / 2)] };
    },
    draw(ctx) {
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {}, H = Y0 + G.rows * (G.S + GAP) + 20;
      let g = '';
      for (let i = 0; i < s.on.length; i++) {
        const P = this.partPath(s, G, i), k = Math.floor(i / s.d), cls = `mf-p${s.on[i] ? ' on' : ''}${sel.part === i ? ' hi' : ''}`, st = s.on[i] && s.col['w' + k] ? ` style="fill:${s.col['w' + k]}"` : '';
        g += `<g data-part="${i}">` + (P.rect ? `<rect class="${cls}" x="${P.rect[0]}" y="${P.rect[1]}" width="${P.rect[2]}" height="${P.rect[3]}"${st}/>` : P.circle ? `<circle class="${cls}" cx="${P.circle[0]}" cy="${P.circle[1]}" r="${P.circle[2]}"${st}/>` : `<path class="${cls}" d="${P.d}"${st}/>`) + '</g>';
      }
      for (let k = 0; k < s.nW; k++) {
        const [x, y] = G.at(k), full = s.on.slice(k * s.d, k * s.d + s.d).every(Boolean);
        g += s.shape === 'square' ? `<rect class="mf-edge${full ? ' whole' : ''}" x="${x}" y="${y}" width="${G.S}" height="${G.S}"/>` : `<circle class="mf-edge${full ? ' whole' : ''}" cx="${x + G.S / 2}" cy="${y + G.S / 2}" r="${G.S / 2 - 2}"/>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Fraction pieces, ${cnt(s)} parts shaded">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-part]',
    partLabel: (ctx, el) => { const i = +el.dataset.part; return `Whole ${Math.floor(i / ctx.s.d) + 1}, part ${i % ctx.s.d + 1}${ctx.s.on[i] ? ', shaded' : ''}`; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-part]'); return g ? 'w' + Math.floor(+g.dataset.part / ctx.s.d) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^w\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    partActs(ctx, i) {
      const s = ctx.s, k = Math.floor(i / s.d), lo = k * s.d, hi = lo + s.d, full = s.on.slice(lo, hi).every(Boolean), none = !s.on.slice(lo, hi).some(Boolean); ctx.sel = { part: i };
      return { title: `Whole ${k + 1}: ${s.on.slice(lo, hi).filter(Boolean).length} of ${s.d} parts shaded`, acts: [
        { id: 'shade', ic: s.on[i] ? 'minus' : 'plus', label: s.on[i] ? 'Unshade this part' : 'Shade this part', hint: 'Or drag across the parts', pri: true, run: () => { s.on[i] = !s.on[i]; } },
        { id: 'fill', ic: 'plus', label: 'Fill this whole', hint: 'Every part of it shaded', dis: full, why: 'It is full', run: () => { for (let j = lo; j < hi; j++) s.on[j] = true; } },
        { id: 'empty', ic: 'minus', label: 'Empty this whole', hint: 'No part of it shaded', dis: none, why: 'It is empty', run: () => { for (let j = lo; j < hi; j++) s.on[j] = false; } },
        W3.colAct(() => s.col['w' + k] || null, c => this.setCol(ctx, 'w' + k, c), 'Colour this whole')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const g = el.closest && el.closest('[data-part]'); if (!g) return;
      const i = +g.dataset.part; ctx.sel = { part: i }; ctx.draw(); ctx.bubble(at, () => this.partActs(ctx, i));
    },
    mount(ctx) {
      W1.gestures(ctx, {
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-part]'); if (!u) return; const i = +u.dataset.part, s = ctx.s;
          if (!g.seen) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = !s.on[i]; }
          if (g.seen.has(i)) return; g.seen.add(i); s.on[i] = g.val; ctx.draw();
        },
        noRing: () => true,
      });
    },
    partC(ctx, i) { const s = ctx.s, G = this.geo(s), P = this.partPath(s, G, i); return P.rect ? P2S(ctx, P.rect[0] + P.rect[2] / 2, P.rect[1] + P.rect[3] / 2) : P.circle ? P2S(ctx, P.circle[0], P.circle[1]) : P2S(ctx, ...P.c); },
    help: [
      { demo: 'paint', say: 'Drag across the parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0), def.partC(ctx, Math.min(ctx.s.on.length - 1, ctx.s.d - 1))] }) },
      { demo: 'tap', say: 'Tap a part to shade it, or fill or empty its whole.', show: ctx => ({ tap: true, pts: [def.partC(ctx, ctx.s.on.length - 1)] }) },
      { demo: 'field', say: 'Tap the numbers at the top: the parts, the wholes, or a ?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Count the wholes first, then the parts left over: that is the mixed number.',
      'Count all the shaded parts for the improper fraction: the bottom number is the parts in one whole.',
      'Change Squares / Circles at the top: the fraction stays the same.'],
    coach: [{ at: ctx => { const p = def.partC(ctx, 0); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag across the parts to shade them.', side: 'right' }, HELPBTN],
    cnt,
  };
  TK.define(def);
})();
