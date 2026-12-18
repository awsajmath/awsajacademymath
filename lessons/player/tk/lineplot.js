/* Kit tool: line plot. Key and set-up keys as before: { k: 'lineplot', from, to, den (parts in each whole: 1, 2, 4, 8), data: [values,
   "1 1/2", "3/4"], title }. Fractions are drawn stacked.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap above a number = add an X there (the line plot move); tap an
   X or a number = pick that number (its X marks − / + under the picture); tap a count "?" to show or hide it; drag an X off
   the plot = take it away. Under the picture: X marks at the picked number − / + and Show / Hide its count; readings
   "X marks" (how many in all) and "The most" (the most common value), each a "?" until shown. Behind the gear: From − / +,
   To − / +, Parts in 1 (1, 2, 4, 8), Show / Hide every count, Take away every X. Show steps: count the X marks above each
   number, then the total and the most. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size, grade, fracHTML } = TK.util;
  const W = 900, X0 = 66, LW = 768, MAXC = 12;
  const n = s => Math.round((s.z - s.a) * s.D);
  const gap = s => LW / Math.max(1, n(s));
  const xOf = (s, k) => X0 + k * gap(s);
  // the X size: at most 0.6 of its column (so columns never touch), and (fluid) as big as the room's height allows (s._xs, set in draw)
  const xs = s => Math.min(gap(s) * 0.6, s._xs || 46);
  // its height: up to 1.15 times its width when the room is tall (still reads as an X, not a diamond lattice)
  const xv = s => s._xv || xs(s);
  // stacked X marks are one X height plus a clear gap (30% of an X's height) apart, so each X can be counted (audit 18 Dec)
  const XGAP = 0.3, stepY = s => xv(s) * (1 + XGAP);
  const per = () => MAXC;
  // the line's height: room for the tallest column and a little more (at least 3 X marks)
  const rowsOf = s => Math.max(3, Math.max(0, ...Object.values(s.cnt)) + 0.15);
  const base = s => 10 + rowsOf(s) * stepY(s) + 22;
  const LAB = 64;
  // the title / unit line under the numbers: the set-up's title (or label), with its unit added when the title does not name it
  const titleOf = cfg => {
    let t = String(cfg.title || cfg.label || '').trim(); const u = String(cfg.unit || cfg.units || '').trim();
    if (u && t.toLowerCase().indexOf(u.toLowerCase()) < 0) t = t ? `${t} (${u})` : `Length (${u})`;
    return t;
  };
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  // the value at tick k as text: whole, a/b or w a/b (simplest form)
  function valTxt(s, k) {
    const t = Math.round(s.a * s.D) + k, w = Math.floor(t / s.D), r = t - w * s.D;
    if (!r) return String(w); const g = gcd(r, s.D), f = `${r / g}/${s.D / g}`; return w ? `${w} ${f}` : f;
  }
  const valHTML = t => { const m = String(t).match(/^(?:(\d+) )?(\d+)\/(\d+)$/); return m ? (m[1] ? esc(m[1]) + ' ' : '') + fracHTML(m[2], m[3]) : esc(t); };
  const total = s => Object.values(s.cnt).reduce((a, b) => a + b, 0);
  const modes = s => { const m = Math.max(0, ...Object.values(s.cnt)); return m ? Object.keys(s.cnt).filter(k => s.cnt[k] === m).map(Number).sort((a, b) => a - b) : []; };
  const def = {
    key: 'lineplot', title: 'Line plot', icon: '✕', place: 'band', kit: 'Line', headH: 0, winId: 'p-lineplot', ctrlAt: 'under', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.62, 900),
    init(cfg) {
      const g45 = /^G[45]/.test(grade()), s = { a: num(cfg.from, 0), z: num(cfg.to, NaN), D: clamp(int(cfg.den, g45 ? 8 : 2), 1, 16), cnt: {}, cn: {}, title: titleOf(cfg), rev: {} };
      if (cfg.to == null) s.z = g45 ? 1 : 3;
      if (!Number.isFinite(s.z) || s.z <= s.a) s.z = s.a + 3;
      if ((s.z - s.a) * s.D > 40) s.D = Math.max(1, Math.floor(40 / (s.z - s.a)));
      W4.list(cfg.data).forEach(x => { const v = num(x, NaN); if (!Number.isFinite(v)) return; const k = Math.round((v - s.a) * s.D); if (k >= 0 && k <= n(s) && (s.cnt[k] || 0) < MAXC) s.cnt[k] = (s.cnt[k] || 0) + 1; });
      return s;
    },
    fix(ctx) { const s = ctx.s; s.cnt = s.cnt || {}; s.cn = s.cn || {}; },
    // From, To and the parts are on the line: the readings are the two "?" to find
    read(ctx) {
      const s = ctx.s, m = modes(s), mt = m.map(k => valTxt(s, k));
      if (!total(s)) return [];
      return [{ k: 'tot', label: 'X marks', val: String(total(s)) }, { k: 'mode', label: 'The most', val: mt.join(' and '), html: mt.map(valHTML).join(' and ') }];
    },
    controls(ctx) {
      const s = ctx.s, sel = ctx.sel || {}, k = sel.col != null && sel.col <= n(s) ? sel.col : null, c = k == null ? 0 : s.cnt[k] || 0, keep = () => { ctx.sel = { col: k }; };
      const allOn = Object.keys(s.cnt).length > 0 && Object.keys(s.cnt).every(x => s.cn[x]);
      const rg = (a, z, D) => () => def.range(ctx, a, z, D);
      return [
        k == null ? null : { t: 'step', k: 'cx', label: 'X marks at ' + valTxt(s, k), html: String(c), val: c, min: 0, max: MAXC, inc: () => { keep(); return this.add(ctx, k, 1); }, dec: () => { keep(); return this.add(ctx, k, -1); } },
        k == null ? null : { t: 'btn', k: 'cnt', label: s.cn[k] ? 'Hide the count' : 'Show the count', html: s.cn[k] ? 'Hide (?)' : 'Count', ic: s.cn[k] ? 'eyeoff' : 'eye', dis: !c, why: 'No X marks here', run: () => { keep(); if (s.cn[k]) delete s.cn[k]; else s.cn[k] = 1; } },
        { t: 'step', k: 'a', label: 'From', val: s.a, min: 0, max: 99, opt: true, inc: rg(s.a + 1, s.z, s.D), dec: rg(s.a - 1, s.z, s.D) },
        { t: 'step', k: 'z', label: 'To', val: s.z, min: 1, max: 100, opt: true, inc: rg(s.a, s.z + 1, s.D), dec: rg(s.a, s.z - 1, s.D) },
        { t: 'seg', k: 'D', label: 'Parts in 1', val: s.D, opt: true, opts: [1, 2, 4, 8].map(d => [d, String(d)]), pick: v => def.range(ctx, s.a, s.z, +v) },
        { t: 'btn', k: 'cnts', label: allOn ? 'Hide every count' : 'Show every count', ic: allOn ? 'eyeoff' : 'eye', opt: true, dis: !total(s), why: 'There are no X marks', run: () => { if (allOn) s.cn = {}; else Object.keys(s.cnt).forEach(x => { s.cn[x] = 1; }); } },
        { t: 'btn', k: 'clr', label: 'Take away every X', ic: 'trash', opt: true, dis: !total(s), why: 'There are no X marks', run: () => { s.cnt = {}; s.cn = {}; s.col = {}; s.rev.mode = false; s.rev.tot = false; } },
      ];
    },
    range(ctx, a, z, D) {
      const s = ctx.s; if (!(z > a) || a < 0 || (z - a) * D > 40) { ctx.toast(z > a && a >= 0 ? 'Up to 40 marks on the line' : 'The end must be after the start'); return false; }
      const vals = []; Object.keys(s.cnt).forEach(k => { for (let j = 0; j < s.cnt[k]; j++) vals.push(s.a + k / s.D); });
      s.a = a; s.z = z; s.D = D; s.cnt = {}; s.col = {}; s.cn = {}; ctx.sel = null;
      vals.forEach(v => { const k = Math.round((v - a) * D); if (k >= 0 && k <= n(s) && Math.abs(a + k / D - v) < 1e-9) s.cnt[k] = (s.cnt[k] || 0) + 1; });
    },
    labOn: (s, k) => { const t = valTxt(s, k); return n(s) <= 24 || !/\//.test(t) || (s.D <= 4 && k % 2 === 0); },
    // what the model shows (tools_touch_test): the numbers under the line, the title, the counts on show, the readings on show
    shows(ctx) {
      const s = ctx.s, out = [];
      for (let k = 0; k <= n(s); k++) if (this.labOn(s, k)) out.push(valTxt(s, k));
      if (s.title) out.push(s.title);
      Object.keys(s.cn).forEach(k => { if (s.cnt[k]) out.push(String(s.cnt[k])); });
      this.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      return out;
    },
    // Show steps: the X marks above each number (a number a step, lit) with how many so far, then the most (lit)
    steps(ctx) {
      const s = ctx.s, ks = Object.keys(s.cnt).map(Number).filter(k => s.cnt[k]).sort((a, b) => a - b); if (!ks.length) return [];
      const out = [], md = modes(s), m = md.map(k => valTxt(s, k)), per = Math.max(1, Math.ceil(ks.length / 8)), X = k => `.w4-x[data-x="${k}"]`;
      let at = 0;
      for (let i = 0; i < ks.length; i += per) {
        const g = ks.slice(i, i + per), c = g.reduce((a, k) => a + s.cnt[k], 0), t0 = at; at += c;
        const what = g.length === 1 ? `At ${valTxt(s, g[0])}: ${W2.plural(c, 'X mark')}` : `At ${valTxt(s, g[0])} to ${valTxt(s, g[g.length - 1])}: ${W2.plural(c, 'X mark')}`;
        out.push({ say: what + (t0 ? `. ${t0} + ${c} = ${at}` : ''), hi: g.map(X), run: S => { g.forEach(k => { S.cn[k] = 1; }); } });
      }
      if (out.length > 1) out[out.length - 1].say += ' X marks in all';
      const r0 = out[out.length - 1].run; out[out.length - 1].run = S => { r0(S); S.rev.tot = true; };
      out.push({ say: `The most X marks: ${m.join(' and ')}. ${at} X marks in all`, hi: md.map(X), run: S => { S.rev.mode = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, den: s.D, cnt: Object.assign({}, s.cnt), total: total(s), mode: modes(s).map(k => valTxt(s, k)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    Hh: s => base(s) + (s.title ? LAB + 38 : LAB),
    draw(ctx) {
      const { s, v } = ctx, N = n(s), G = gap(s), sel = ctx.sel || {}, rm = ctx.room();
      const Ht = rm.w > 40 && rm.h > 40 ? W * rm.h / rm.w : 0;
      const fitV = Ht ? (Ht - 32 - (s.title ? LAB + 38 : LAB)) / rowsOf(s) / (1 + XGAP) : 46;
      Object.defineProperty(s, '_xs', { value: clamp(fitV, 46, 90), writable: true, configurable: true, enumerable: false });
      Object.defineProperty(s, '_xv', { value: 0, writable: true, configurable: true, enumerable: false });
      s._xv = clamp(fitV, xs(s), xs(s) * 1.15);
      const x1 = xs(s), x2 = xv(s), B = base(s);
      let g = '';
      for (let k = 0; k <= N; k++) {
        const x = xOf(s, k), c = s.cnt[k] || 0, col = s.col['c' + k];
        g += `<g data-col="${k}"><rect class="w4-colhit${sel.col === k ? ' hi' : ''}" x="${x - G / 2}" y="4" width="${G}" height="${B - 8}"/>`;
        for (let j = 0; j < c; j++) { const y = B - 14 - x2 / 2 - j * stepY(s), h = x1 / 2, hv = x2 / 2; g += `<g class="w4-x" data-x="${k}"${col ? ` style="stroke:${col}"` : ''}><line x1="${x - h}" y1="${y - hv}" x2="${x + h}" y2="${y + hv}"/><line x1="${x - h}" y1="${y + hv}" x2="${x + h}" y2="${y - hv}"/></g>`; }
        if (s.cn[k] && c) g += W2.qbox(x, B - 14 - (c - 1) * stepY(s) - x2 - 26, Math.min(64, G - 4), 44, 'c' + k, true, String(c), 30);
        g += '</g>';
      }
      g += W2.arrow(X0 + LW / 2, B, X0 + LW + 46, B, { w: 4, head: 20, cls: 'w4-axis' }) + W2.arrow(X0 + LW / 2, B, X0 - 46, B, { w: 4, head: 20, cls: 'w4-axis' });
      for (let k = 0; k <= N; k++) {
        const x = xOf(s, k), t = valTxt(s, k), whole = !/\//.test(t), fs = G < 36 ? 18 : G < 60 ? 26 : 30;
        g += `<line class="w4-tick" x1="${x}" y1="${B - (whole ? 16 : 10)}" x2="${x}" y2="${B + (whole ? 16 : 10)}" stroke-width="${whole ? 4 : 3}"/>`;
        if (this.labOn(s, k)) g += `<g data-lab="${k}"><rect class="w2-hit" x="${x - G / 2}" y="${B + 20}" width="${G}" height="${LAB - 8}"/>${W1.textSVG(x, B + 42, t, whole ? fs + 4 : fs, 'w4-t')}</g>`;
      }
      if (s.title) g += W4.txt(W / 2, B + LAB + 18, s.title, W4.fitSize(s.title, W - 40, 26), 'w4-t');
      const H = this.Hh(s);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Line plot">${g}</svg>`;
      ctx.minFs = G < 36 ? 18 : G < 60 ? 26 : 30;  // the number labels stay readable: the band asks for the height they need (tool audit D15)
      size(ctx, W, H);
    },
    add(ctx, k, d) {
      const s = ctx.s, c = (s.cnt[k] || 0) + d;
      if (c < 0) { ctx.toast('No X marks here'); return false; }
      if (c > per(s)) { ctx.toast(`Up to ${per(s)} X marks here`); return false; }
      if (c) s.cnt[k] = c; else { delete s.cnt[k]; delete s.cn[k]; } s.rev.mode = false; s.rev.tot = false;
    },
    parts: '[data-col], [data-lab]',
    partLabel: (ctx, el) => valTxt(ctx.s, +(el.dataset.col || el.dataset.lab)) + ': ' + ((ctx.s.cnt[+(el.dataset.col || el.dataset.lab)]) || 0) + ' X marks',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-col], .wyt [data-lab]'); return c ? 'c' + (c.dataset.col || c.dataset.lab) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const k = +id.slice(1); if (!(k >= 0 && k <= n(ctx.s))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a count hides; an X or a number is picked; above a number, an X is added
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'), x = el.closest && el.closest('[data-x]'), c = el.closest && el.closest('[data-col]'), l = el.closest && el.closest('[data-lab]');
      if (q) { const k = +q.dataset.q.slice(1); return ctx.act(() => { delete s.cn[k]; ctx.sel = { col: k }; }); }
      if (x || l) { ctx.sel = { col: +(x ? x.dataset.x : l.dataset.lab) }; return ctx.draw(); }
      if (c) { const k = +c.dataset.col; return ctx.act(() => { ctx.sel = { col: k }; return this.add(ctx, k, 1); }); }      // the line plot move: tap above a number adds an X
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const x = el.closest && el.closest('[data-x]'); return x ? { k: +x.dataset.x } : null; },
        over: (ref, p) => p[1] > base(ctx.s) + 10 || p[1] < 0 ? { text: 'Take it away', go: true } : { text: 'Drag it off the plot' },
        drop: (ref, p) => { if (!(p[1] > base(ctx.s) + 10 || p[1] < 0)) return ctx.draw(); ctx.act(() => this.add(ctx, ref.k, -1)); },
        noRing: () => true,
      });
    },
    colC(ctx, k, dy = -60) { return P2S(ctx, xOf(ctx.s, clamp(k, 0, n(ctx.s))), base(ctx.s) + dy); },
    firstX: s => { const k = Object.keys(s.cnt).map(Number).sort((a, b) => a - b)[0]; return k == null ? 0 : k; },
    help: [
      { demo: 'tap', say: 'Tap above a number to add an X.', show: ctx => ({ tap: true, pts: [def.colC(ctx, 1)] }) },
      { demo: 'drag', say: 'Drag an X down off the plot to take it away.', show: ctx => { const k = def.firstX(ctx.s); return { pts: [def.colC(ctx, k, -30), def.colC(ctx, k, 80)] }; } },
      { demo: 'tap', say: 'Tap an X or a number. Its X marks − and + are under the picture.', show: ctx => ({ tap: true, pts: [def.colC(ctx, def.firstX(ctx.s), 50)] }) },
      { demo: 'field', say: 'Which number has the most X marks? Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="mode"]')] }) },
    ],
    tips: ['Each X is one piece of data: read a value from the list, tap above it on the line.',
      'Ask "Which value is the most common? How many more X marks are at 1/2 than at 1/4?"',
      'The gear has From, To and Parts in 1 for halves, quarters or eighths; the X marks stay where they fit.',
      'Tap a number, then Count, to show how many X marks it has.'],
    coach: [
      { at: ctx => { const x = xOf(ctx.s, 1), G = gap(ctx.s); return R2S(ctx, x - G / 2, 20, G, base(ctx.s) - 30); }, say: 'Tap above a number to add an X.', side: 'right' },
      { at: ctx => R2S(ctx, X0 - 20, base(ctx.s) + 20, 100, 64), say: 'Tap a number to pick it.', side: 'below' },
      HELPBTN],
    valTxt, modes,
  };
  TK.define(def);
})();
