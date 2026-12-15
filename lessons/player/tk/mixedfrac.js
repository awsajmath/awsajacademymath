/* Kit tool: mixedfrac (Mixed numbers; key fractioncircles = the same tool with circles and one reading). Set-up keys as before:
   { k: 'mixedfrac', whole, num, den (up to 12 parts in a whole; num may be "?"), shape: 'square' | 'circle', show: 'mixed'
   (the mixed number is given, the improper fraction is the question) | 'improper' (the other way) } and
   { k: 'fractioncircles', den, shaded } (circles; the shaded fraction is the reading; more than one whole: both readings).
   Every part of a whole is exactly the same size.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a part = shade it (tap a shaded part = unshade it); drag
   across the parts to shade them (from a shaded part it unshades). Under the picture: the mixed number and the improper
   fraction (a "?" when it is the question: tap it to show it), Parts in a whole − / +, Wholes − / + (hold to go faster).
   Behind the gear: Squares | Circles, Fill every whole, Clear. The wholes sit in as many rows as draw them biggest in the
   room (fluid). Show steps: one whole lit a step with the parts so far, then the parts left over and the answer. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size, fracHTML, parseNum } = TK.util;
  const S0 = 200, GAP = 24, PAD = 8;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const gridOf = d => { if (d <= 5) return [d, 1]; for (const r of [2, 3]) if (d % r === 0 && d / r <= 6) return [d / r, r]; return [d, 1]; };
  const cnt = s => s.on.filter(Boolean).length;
  const mxH = (c, d) => { const w = Math.floor(c / d), r = c % d; return r ? (w ? w + ' ' : '') + fracHTML(r, d) : String(w); };
  const mxT = (c, d) => { const w = Math.floor(c / d), r = c % d; return r ? (w ? w + ' ' : '') + r + '/' + d : String(w); };
  const pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const def = {
    key: 'mixedfrac', aliases: ['fractioncircles'], title: 'Mixed numbers', icon: '◔', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-mixedfrac', fluid: 'both',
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
      const fj = !!cfg.fj;   // loaded from the problem's own fractions (FJ): both readings are the "?" until the join step
      return { d, nW, on: Array.from({ length: nW * d }, (_, i) => i < c), pc: {}, shape: cfg.shape === 'circle' ? 'circle' : 'square', reading: fj ? null : reading, rev: fj ? { mx: false, im: false, fr: false } : { mx: !mixedQ, im: !impQ, fr: !fc } };
    },
    // the readings are the numbers the problem is about: a "?" until shown (the picture shows only the shading)
    read(ctx) {
      const s = ctx.s, c = cnt(s);
      if (s.reading) return [{ k: 'fr', label: 'Shaded', val: c + '/' + s.d, html: fracHTML(c, s.d), big: true }];
      return [{ k: 'mx', label: 'Mixed number', val: mxT(c, s.d), html: mxH(c, s.d) }, { k: 'im', label: 'Improper fraction', val: c + '/' + s.d, html: fracHTML(c, s.d), big: true }];
    },
    controls(ctx) {
      const s = ctx.s, c = cnt(s);
      return [
        { t: 'step', k: 'd', label: 'Parts in a whole', val: s.d, min: 1, max: 12, inc: () => def.reshape(s, s.d + 1, s.nW), dec: () => def.reshape(s, s.d - 1, s.nW) },
        { t: 'step', k: 'w', label: 'Wholes', val: s.nW, min: 1, max: 8, inc: () => def.reshape(s, s.d, s.nW + 1), dec: () => def.reshape(s, s.d, s.nW - 1) },
        { t: 'seg', k: 'sh', label: 'Shape', val: s.shape, opt: true, opts: [['square', 'Squares'], ['circle', 'Circles']], pick: v => { s.shape = v; } },
        { t: 'btn', k: 'fill', label: 'Fill every whole', ic: 'fill', opt: true, dis: c === s.on.length, why: 'Every whole is full', run: () => { s.on = s.on.map(() => true); s.pc = {}; } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !c, why: 'Nothing is shaded', run: () => { s.on = s.on.map(() => false); s.col = {}; s.pc = {}; } },
      ];
    },
    // what the model shows (tools_touch_test): the readings on show, the parts in a whole and the wholes
    shows(ctx) {
      const s = ctx.s, out = [String(s.d), String(s.nW)];
      def.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      return out;
    },
    // the problem's answer is the mixed number or the improper fraction (or its top number): that reading becomes the "?"
    hideAnswer(cfg, A) {
      if (cfg.show || isQ(cfg.whole) || isQ(cfg.num) || cfg.k === 'fractioncircles') return cfg;
      const d = num(cfg.den), w = cfg.whole != null ? num(cfg.whole) : 0, n = num(cfg.num);
      if (![d, w, n].every(Number.isFinite) || !d) return cfg;
      const c = w * d + n;
      if (A.hit(c / d) || A.hit(c)) cfg.show = cfg.whole != null ? 'mixed' : 'improper';
      else if (cfg.whole == null && n > d && A.hit(Math.floor(n / d))) cfg.show = 'improper';
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one whole lit a step with the parts (or wholes) so far ("4 + 4 = 8 parts"), then the parts left
    // over, with the answer. Circles with one reading: each shaded part lit in turn (1/4, 2/4, 3/4)
    steps(ctx) {
      const J0 = TK.FJ && !ctx.s.reading ? TK.FJ.parse() : null, js = J0 && this.joinSteps(ctx, J0); if (js) return js;
      const s = ctx.s, c = cnt(s), d = s.d, w = Math.floor(c / d), r = c % d;
      const parts = (a, b) => { const l = []; for (let i = a; i < b; i++) l.push(`[data-part="${i}"] > *`); return l; };
      if (s.reading) {
        const on = s.on.map((x, i) => x ? i : -1).filter(i => i >= 0), k = Math.max(1, Math.ceil(on.length / 9)), out = [];
        for (let i = 0; i < on.length; i += k) { const n = Math.min(on.length, i + k), last = n === on.length;
          out.push({ say: `${n - i === 1 ? '1 part' : `${n - i} parts`}: ${n}/${d}${last ? `. ${c} of ${d} parts are shaded` : ''}`, run: S => { if (last) S.rev.fr = true; }, hi: on.slice(i, n).map(j => `[data-part="${j}"] > *`) }); }
        return out.length ? out : [{ say: `0 of ${d} parts are shaded: 0/${d}`, run: S => { S.rev.fr = true; } }];
      }
      const toMx = !ctx.shown('mx') && ctx.shown('im'), fin = toMx ? `${c}/${d} = ${mxT(c, d)}` : `${mxT(c, d)} = ${c}/${d}`, out = [];
      const rev = S => { S.rev.mx = true; S.rev.im = true; };
      for (let k = 0; k < w; k++) {
        const last = k === w - 1 && !r;
        out.push({ say: `Whole ${k + 1}: ${pl(d, 'part')}${toMx ? `. ${pl(k + 1, 'whole')}` : k ? `. ${k * d} + ${d} = ${(k + 1) * d} parts` : ''}${last ? `. ${fin}` : ''}`,
          run: S => { if (last) rev(S); }, hi: `.mf-edge[data-whole="${k}"]` });
      }
      if (r) out.push({ say: `${pl(r, 'part')} left over. ${toMx ? `${pl(w, 'whole')} and ${r}/${d}` : w ? `${w * d} + ${r} = ${c} parts` : pl(r, 'part')}. ${fin}`, run: rev, hi: parts(w * d, c) });
      return out.length ? out : [{ say: fin, run: rev }];
    },
    // 3/8 + 4/8 (Tim 14 Dec): each part shaded in its own color (part 1 blue, part 2 orange), then put together with the
    // total; take away: the whole amount, the part to take away marked, then only what is left
    joinSteps(ctx, J) {
      const s = ctx.s, c = cnt(s), F = TK.FJ.fill, big = Math.max(J.total, J.n[0]);
      if (s.reading || J.d !== s.d || big > s.on.length || (c !== J.total && !(J.op === '-' && c === J.n[0]))) return null;
      const ids = (a, b) => { const l = []; for (let i = a; i < b; i++) l.push(`[data-part="${i}"] > *`); return l; };
      const set = (S, n, cols) => { S.on = S.on.map((_, i) => i < n); S.pc = {}; cols.forEach(([a, b, f]) => { for (let i = a; i < b; i++) S.pc[i] = f; }); };
      const rev = S => { S.rev.mx = true; S.rev.im = true; }, out = [];
      if (J.op === '+') {
        let at = 0; const rg = J.n.map((n, i) => { const r = [at, at + n, F[i % 4]]; at += n; return r; });
        rg.forEach((r, k) => out.push({ say: TK.FJ.say(J, k), html: true, hi: ids(r[0], r[1]), run: S => set(S, r[1], rg.slice(0, k + 1)) }));
        out.push({ say: TK.FJ.say(J, J.n.length), html: true, hi: ids(0, J.total), run: S => { set(S, J.total, rg); rev(S); } });
      } else {
        const a = J.n[0], b = J.n[1];
        out.push({ say: TK.FJ.say(J, 0), html: true, hi: ids(0, a), run: S => set(S, a, [[0, a, F[0]]]) });
        out.push({ say: TK.FJ.say(J, 1), html: true, hi: ids(a - b, a), run: S => set(S, a, [[0, a - b, F[0]], [a - b, a, F[1]]]) });
        out.push({ say: TK.FJ.say(J, 2), html: true, hi: ids(0, J.total), run: S => { set(S, J.total, [[0, J.total, F[0]]]); rev(S); } });
      }
      return out;
    },
    joinFirst: true,
    fromFJ: J => J.d <= 12 ? { den: J.d, num: J.op === '-' ? J.n[0] : J.total, fj: true } : null,
    reshape(s, d, nW) { const c = Math.min(cnt(s), nW * d); s.d = d; s.nW = nW; s.on = Array.from({ length: nW * d }, (_, i) => i < c); s.col = {}; s.pc = {}; },
    summary: ctx => { const s = ctx.s, c = cnt(s); return { den: s.d, wholes: s.nW, shaded: c, whole: Math.floor(c / s.d), num: c % s.d, shape: s.shape, reading: s.reading, on: s.on.map(x => x ? 1 : 0).join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the wholes in as many to a row as draw them biggest in the room
    perFor(ctx) {
      const n = ctx.s.nW, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      if (!(rm.w > 0 && rm.h > 40)) return Math.min(n, 4);
      let best = 1, bk = 0;
      for (let p = 1; p <= n; p++) { const L = this.dims(n, p), k = Math.min(rm.w / L.W, rm.h / L.H); if (k > bk * 1.001) { bk = k; best = p; } }
      return best;
    },
    dims: (n, per) => { const rows = Math.ceil(n / per); return { W: 2 * PAD + per * S0 + (per - 1) * GAP, H: 2 * PAD + rows * S0 + (rows - 1) * GAP, rows }; },
    geo(s, per) { per = clamp(per || Math.min(s.nW, 4), 1, s.nW); const L = this.dims(s.nW, per); return { per, S: S0, rows: L.rows, W: L.W, H: L.H, at: k => [PAD + (k % per) * (S0 + GAP), PAD + Math.floor(k / per) * (S0 + GAP)] }; },
    partPath(s, G, i) {
      const k = Math.floor(i / s.d), j = i % s.d, [x, y] = G.at(k), S = G.S;
      if (s.shape === 'square') { const [gc, gr] = gridOf(s.d), w = S / gc, h = S / gr; return { rect: [x + (j % gc) * w, y + Math.floor(j / gc) * h, w, h] }; }
      const cx = x + S / 2, cy = y + S / 2, r = S / 2 - 2;
      if (s.d === 1) return { circle: [cx, cy, r] };
      const a0 = 2 * Math.PI * j / s.d - Math.PI / 2, a1 = 2 * Math.PI * (j + 1) / s.d - Math.PI / 2, f = v => v.toFixed(2);
      return { d: `M${f(cx)} ${f(cy)} L${f(cx + r * Math.cos(a0))} ${f(cy + r * Math.sin(a0))} A${r} ${r} 0 ${s.d === 2 ? 1 : 0} 1 ${f(cx + r * Math.cos(a1))} ${f(cy + r * Math.sin(a1))} Z`, c: [cx + r * 0.55 * Math.cos((a0 + a1) / 2), cy + r * 0.55 * Math.sin((a0 + a1) / 2)] };
    },
    draw(ctx) {
      const { s, v } = ctx; ctx._per = this.perFor(ctx);
      const G = this.geo(s, ctx._per), sel = ctx.sel || {};
      let g = '';
      for (let i = 0; i < s.on.length; i++) {
        const P = this.partPath(s, G, i), k = Math.floor(i / s.d), cls = `mf-p${s.on[i] ? ' on' : ''}${sel.part === i ? ' hi' : ''}`, pf = s.on[i] && ((s.pc || {})[i] || s.col['w' + k]), st = pf ? ` style="fill:${pf}"` : '';
        g += `<g data-part="${i}">` + (P.rect ? `<rect class="${cls}" x="${P.rect[0]}" y="${P.rect[1]}" width="${P.rect[2]}" height="${P.rect[3]}"${st}/>` : P.circle ? `<circle class="${cls}" cx="${P.circle[0]}" cy="${P.circle[1]}" r="${P.circle[2]}"${st}/>` : `<path class="${cls}" d="${P.d}"${st}/>`) + '</g>';
      }
      for (let k = 0; k < s.nW; k++) {
        const [x, y] = G.at(k), full = s.on.slice(k * s.d, k * s.d + s.d).every(Boolean);
        g += s.shape === 'square' ? `<rect class="mf-edge${full ? ' whole' : ''}" data-whole="${k}" x="${x}" y="${y}" width="${G.S}" height="${G.S}"/>` : `<circle class="mf-edge${full ? ' whole' : ''}" data-whole="${k}" cx="${x + G.S / 2}" cy="${y + G.S / 2}" r="${G.S / 2 - 2}"/>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Fraction pieces, ${cnt(s)} parts shaded">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-part]',
    partLabel: (ctx, el) => { const i = +el.dataset.part; return `Whole ${Math.floor(i / ctx.s.d) + 1}, part ${i % ctx.s.d + 1}${ctx.s.on[i] ? ', shaded' : ''}`; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-part]'); return g ? 'w' + Math.floor(+g.dataset.part / ctx.s.d) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^w\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the part is shaded, or unshaded
    tap(ctx, el) {
      TK.closePops();
      const g = el.closest && el.closest('[data-part]'); if (!g) return;
      const i = +g.dataset.part; ctx.sel = null; ctx.act(() => { ctx.s.on[i] = !ctx.s.on[i]; });
    },
    mount(ctx) {
      W1.gestures(ctx, {
        paint: (g, el) => {
          const u = el.closest && el.closest('[data-part]'); if (!u) return; const i = +u.dataset.part, s = ctx.s;
          if (!g.seen) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = !s.on[i]; }
          if (g.seen.has(i)) return; g.seen.add(i); s.on[i] = g.val; ctx.draw();
        },
        noRing: () => true,
      });
    },
    partC(ctx, i) { const s = ctx.s, G = this.geo(s, ctx._per), P = this.partPath(s, G, i); return P.rect ? P2S(ctx, P.rect[0] + P.rect[2] / 2, P.rect[1] + P.rect[3] / 2) : P.circle ? P2S(ctx, P.circle[0], P.circle[1]) : P2S(ctx, ...P.c); },
    help: [
      { demo: 'tap', say: 'Tap a part to shade it. Tap it again to unshade it.', show: ctx => ({ tap: true, pts: [def.partC(ctx, ctx.s.on.length - 1)] }) },
      { demo: 'paint', say: 'Drag across the parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0), def.partC(ctx, Math.min(ctx.s.on.length - 1, ctx.s.d - 1))] }) },
      { demo: 'step', say: 'Use − and + under the picture for the parts in a whole and the wholes.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="d"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap a ? to see the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Count the wholes first, then the parts left over: that is the mixed number.',
      'Count all the shaded parts for the improper fraction: the bottom number is the parts in one whole.',
      'The gear has Squares | Circles: the fraction stays the same.'],
    coach: [{ at: ctx => { const p = def.partC(ctx, 0); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Tap or drag across the parts to shade them.', side: 'right' }, HELPBTN],
    cnt,
  };
  void W3;
  TK.define(def);
})();
