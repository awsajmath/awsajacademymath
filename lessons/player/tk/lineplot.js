/* Kit tool: line plot. Key and set-up keys as before: { k: 'lineplot', from, to, den (parts in each whole: 1, 2, 4, 8), data: [values,
   "1 1/2", "3/4"], title }. Gestures: tap above a mark = add an X there (the line plot move itself); drag an X off the plot = take
   it away; tap an X (or a number under the line) -> bubble (take 1, add 1, show the count, colour the column). Header: from · to ·
   parts · X marks · the most common value (? until shown). Fractions are drawn stacked. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size, grade, fracHTML } = TK.util;
  const W = 900, X0 = 90, LW = 720, BASE = 340;
  const n = s => Math.round((s.z - s.a) * s.D);
  const gap = s => LW / Math.max(1, n(s));
  const xOf = (s, k) => X0 + k * gap(s);
  const xs = s => Math.min(gap(s) * 0.8, 34);
  const per = s => Math.max(1, Math.floor((BASE - 50) / (xs(s) + 4)));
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
    key: 'lineplot', title: 'Line plot', icon: '✕', place: 'band', kit: 'Line', headH: 0, winId: 'p-lineplot',
    winW: (ctx, AW) => Math.min(AW * 0.62, 900),
    init(cfg) {
      const g45 = /^G[45]/.test(grade()), s = { a: num(cfg.from, 0), z: num(cfg.to, NaN), D: clamp(int(cfg.den, g45 ? 8 : 2), 1, 16), cnt: {}, cn: {}, title: cfg.title ? String(cfg.title) : '', rev: { a: true, z: true, D: true, tot: true } };
      if (cfg.to == null) s.z = g45 ? 1 : 3;
      if (!Number.isFinite(s.z) || s.z <= s.a) s.z = s.a + 3;
      if ((s.z - s.a) * s.D > 40) s.D = Math.max(1, Math.floor(40 / (s.z - s.a)));
      W4.list(cfg.data).forEach(x => { const v = num(x, NaN); if (!Number.isFinite(v)) return; const k = Math.round((v - s.a) * s.D); if (k >= 0 && k <= n(s)) s.cnt[k] = (s.cnt[k] || 0) + 1; });
      return s;
    },
    fix(ctx) { const s = ctx.s; s.cnt = s.cnt || {}; s.cn = s.cn || {}; },
    read(ctx) {
      const s = ctx.s, m = modes(s), mt = m.map(k => valTxt(s, k));
      return [{ k: 'a', label: 'From', val: String(s.a), small: true }, { k: 'z', label: 'To', val: String(s.z), small: true }, { k: 'D', label: 'Parts in 1', val: String(s.D), small: true },
        { k: 'tot', label: 'X marks', val: String(total(s)) }, { k: 'mode', label: 'The most', val: mt.join(' and ') || 'none', html: m.length ? mt.map(valHTML).join(' and ') : 'none', big: true }];
    },
    edit: {
      a: ctx => ({ title: 'Start at (0 to 99)', value: '', ok: v => def.range(ctx, v, ctx.s.z, ctx.s.D) }),
      z: ctx => ({ title: 'End at', value: '', ok: v => def.range(ctx, ctx.s.a, v, ctx.s.D) }),
      D: ctx => ({ title: 'Parts in each whole', value: String(ctx.s.D), choice: [1, 2, 3, 4, 5, 6, 8, 10, 12].map(d => [String(d), String(d)]), ok: v => def.range(ctx, ctx.s.a, ctx.s.z, +v) }),
    },
    range(ctx, a, z, D) {
      const s = ctx.s; if (!(z > a) || a < 0 || (z - a) * D > 40) { ctx.toast('Up to 40 marks on the line'); return false; }
      const vals = []; Object.keys(s.cnt).forEach(k => { for (let j = 0; j < s.cnt[k]; j++) vals.push(s.a + k / s.D); });
      s.a = a; s.z = z; s.D = D; s.cnt = {}; s.col = {}; s.cn = {};
      vals.forEach(v => { const k = Math.round((v - a) * D); if (k >= 0 && k <= n(s) && Math.abs(a + k / D - v) < 1e-9) s.cnt[k] = (s.cnt[k] || 0) + 1; });
    },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, den: s.D, cnt: Object.assign({}, s.cnt), total: total(s), mode: modes(s).map(k => valTxt(s, k)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    Hh: s => s.title ? 470 : 430,
    draw(ctx) {
      const { s, v } = ctx, N = n(s), G = gap(s), sel = ctx.sel || {}, x1 = xs(s), crowded = N > 24;
      let g = '';
      for (let k = 0; k <= N; k++) {
        const x = xOf(s, k), c = s.cnt[k] || 0, col = s.col['c' + k];
        g += `<g data-col="${k}"><rect class="w4-colhit${sel.col === k ? ' hi' : ''}" x="${x - G / 2}" y="14" width="${G}" height="${BASE - 18}"/>`;
        for (let j = 0; j < c; j++) { const y = BASE - 30 - j * (x1 + 4), h = x1 / 2; g += `<g class="w4-x" data-x="${k}"${col ? ` style="stroke:${col}"` : ''}><line x1="${x - h}" y1="${y - h}" x2="${x + h}" y2="${y + h}"/><line x1="${x - h}" y1="${y + h}" x2="${x + h}" y2="${y - h}"/></g>`; }
        if (s.cn[k] && c) g += W2.qbox(x, BASE - 30 - c * (x1 + 4) - 14, 52, 40, 'c' + k, true, String(c), 24);
        g += '</g>';
      }
      g += W2.arrow(X0 + LW / 2, BASE, X0 + LW + 46, BASE, { w: 4, head: 20, cls: 'w4-axis' }) + W2.arrow(X0 + LW / 2, BASE, X0 - 46, BASE, { w: 4, head: 20, cls: 'w4-axis' });
      for (let k = 0; k <= N; k++) {
        const x = xOf(s, k), t = valTxt(s, k), whole = !/\//.test(t), fs = G < 36 ? 18 : 24;
        g += `<line class="w4-tick" x1="${x}" y1="${BASE - (whole ? 16 : 10)}" x2="${x}" y2="${BASE + (whole ? 16 : 10)}" stroke-width="${whole ? 4 : 3}"/>`;
        if (!crowded || whole || (s.D <= 4 && k % 2 === 0)) g += `<g data-lab="${k}"><rect class="w2-hit" x="${x - G / 2}" y="${BASE + 20}" width="${G}" height="64"/>${W1.textSVG(x, BASE + 50, t, whole ? fs + 4 : fs, 'w4-t')}</g>`;
      }
      if (s.title) g += W4.txt(W / 2, 444, s.title, W4.fitSize(s.title, W - 40, 24), 'w4-t');
      const H = this.Hh(s);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Line plot">${g}</svg>`;
      ctx.minFs = G < 36 ? 18 : 24;  // the number labels stay readable: the band asks for the height they need (tool audit D15)
      size(ctx, W, H);
    },
    add(ctx, k, d) {
      const s = ctx.s, c = (s.cnt[k] || 0) + d;
      if (c < 0) { ctx.toast('No X marks here'); return false; }
      if (c > per(s)) { ctx.toast(`Up to ${per(s)} X marks here`); return false; }
      if (c) s.cnt[k] = c; else delete s.cnt[k]; s.rev.mode = false;
    },
    parts: '[data-col], [data-lab]',
    partLabel: (ctx, el) => valTxt(ctx.s, +(el.dataset.col || el.dataset.lab)) + ': ' + ((ctx.s.cnt[+(el.dataset.col || el.dataset.lab)]) || 0) + ' X marks',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-col], .wyt [data-lab]'); return c ? 'c' + (c.dataset.col || c.dataset.lab) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const k = +id.slice(1); if (!(k >= 0 && k <= n(ctx.s))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    colActs(ctx, k) {
      const s = ctx.s, c = s.cnt[k] || 0; ctx.sel = { col: k };
      return { title: `${valTxt(s, k)}: ${W2.plural(c, 'X mark')}`, acts: [
        { id: 'sub', ic: 'minus', label: 'Take 1 away', hint: 'Or drag an X off the plot', pri: c > 0, dis: !c, why: 'No X marks here', run: () => this.add(ctx, k, -1) },
        { id: 'add', ic: 'plus', label: 'Add an X', hint: 'Or tap above the number', pri: !c, dis: c >= per(s), why: `Up to ${per(s)} X marks here`, run: () => this.add(ctx, k, 1) },
        { id: 'cnt', ic: s.cn[k] ? 'eyeoff' : 'eye', label: s.cn[k] ? 'Hide the count' : 'Show the count', hint: 'The number of X marks above', dis: !c, why: 'No X marks here', run: () => { if (s.cn[k]) delete s.cn[k]; else s.cn[k] = 1; } },
        W2.colAct(() => s.col['c' + k] || null, cc => this.setCol(ctx, 'c' + k, cc), 'Color these X marks')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const x = el.closest && el.closest('[data-x]'), c = el.closest && el.closest('[data-col]'), l = el.closest && el.closest('[data-lab]');
      if (x || l) { const k = +(x ? x.dataset.x : l.dataset.lab); ctx.sel = { col: k }; ctx.draw(); return ctx.bubble(at, () => this.colActs(ctx, k)); }
      if (c) { const k = +c.dataset.col; return ctx.act(() => this.add(ctx, k, 1)); }      // the line plot move: tap above a number adds an X
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const x = el.closest && el.closest('[data-x]'); return x ? { k: +x.dataset.x } : null; },
        over: (ref, p) => p[1] > BASE + 10 || p[1] < 0 ? { text: 'Take it away', go: true } : { text: 'Drag it off the plot' },
        drop: (ref, p) => { if (!(p[1] > BASE + 10 || p[1] < 0)) return ctx.draw(); ctx.act(() => this.add(ctx, ref.k, -1)); },
        noRing: () => true,
      });
    },
    colC(ctx, k, y = BASE - 60) { return P2S(ctx, xOf(ctx.s, clamp(k, 0, n(ctx.s))), y); },
    firstX: s => { const k = Object.keys(s.cnt).map(Number).sort((a, b) => a - b)[0]; return k == null ? 0 : k; },
    help: [
      { demo: 'tap', say: 'Tap above a number to add an X.', show: ctx => ({ tap: true, pts: [def.colC(ctx, 1)] }) },
      { demo: 'drag', say: 'Drag an X down off the plot to take it away.', show: ctx => { const k = def.firstX(ctx.s); return { pts: [def.colC(ctx, k, BASE - 30), def.colC(ctx, k, BASE + 80)] }; } },
      { demo: 'tap', say: 'Tap an X or a number to take 1, count or color.', show: ctx => ({ tap: true, pts: [def.colC(ctx, def.firstX(ctx.s), BASE + 50)] }) },
      { demo: 'field', say: 'Which number has the most X marks? Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="mode"]')] }) },
    ],
    tips: ['Each X is one piece of data: read a value from the list, tap above it on the line.',
      'Ask "Which value is the most common? How many more X marks are at 1/2 than at 1/4?"',
      'Change From, To and Parts in 1 at the top for halves, quarters or eighths; the X marks stay where they fit.',
      'Color a column to compare it with another.'],
    coach: [
      { at: ctx => { const x = xOf(ctx.s, 1), G = gap(ctx.s); return R2S(ctx, x - G / 2, 40, G, BASE - 50); }, say: 'Tap above a number to add an X.', side: 'right' },
      { at: ctx => R2S(ctx, X0 - 20, BASE + 20, 100, 64), say: 'Tap a number to see what you can do.', side: 'below' },
      HELPBTN],
    valTxt, modes,
  };
  TK.define(def);
})();
