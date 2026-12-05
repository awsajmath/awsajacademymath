/* Kit tool: convert (Convert units). Key and set-up keys as before: { k: 'convert', pair: 'm-cm' (tools2.js CONV), rows: [1, 2, 3],
   from: 'm', to: 'mm', factor: 1000 (a pair of your own) }. With no pair the lesson's title picks one (as before).
   A two-column table: the big unit on the left, the small unit on the right; each right cell is ? until shown; "× factor"
   beside each row (a "?" too when the factor is the problem's answer).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a ? = show it (tap the answer again = hide it);
   tap a left number = pick its row (tap again to let go); drag a left number across to its ? (the × arrow) = show it.
   Under the picture: Rows − / + and, for the picked row, its number − / + (hold to go faster; a changed number hides its
   answer again). Behind the gear: Units (the pairs of tools2.js), Times − / + (your own factor), Hide every answer.
   Show steps: the factor (when it is the "?"), then each row times the factor. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  if (!document.getElementById('tk-css-convert')) {
    const st = document.createElement('style'); st.id = 'tk-css-convert';
    st.textContent = `.wyt[data-tool="convert"] .wy-gear .wy-c[data-ck="u"] .wy-seg { flex-wrap: wrap; }
.wyt[data-tool="convert"] .wy-gear .wy-c[data-ck="u"] .wy-seg button { white-space: nowrap; }`;
    document.head.appendChild(st);
  }
  const CONV = () => (window.AwsajTools2 && window.AwsajTools2.CONV) || [['m-cm', 'meters', 'centimeters', 100]];
  const X0 = 8, CW = 270, RH = 78, Y0 = 8, XW = 150, W = X0 + 2 * CW + XW;
  const out = (s, i) => Math.round(num(s.rows[i]) * s.f * 1000) / 1000;
  const one = w => String(w).replace(/s$/, '');
  const ROWS = 8;
  const def = {
    key: 'convert', title: 'Convert units', icon: '⇄', place: 'tab', kit: 'Table', headH: 0, winId: 'p-convert',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const title = String((window.LESSON || {}).title || '');
      const guess = /capacity|cup|quart|gallon/i.test(title) ? 'gal-qt' : /weight|pound|ounce/i.test(title) ? 'lb-oz' : /mass|gram/i.test(title) ? 'kg-g' : /time|minute|hour/i.test(title) ? 'h-min' : /metric|meter|centimet/i.test(title) ? 'm-cm' : 'ft-in';
      const pair = CONV().some(c => c[0] === cfg.pair) ? cfg.pair : guess, p = CONV().find(c => c[0] === pair) || CONV()[0];
      const rows = (Array.isArray(cfg.rows) ? cfg.rows : [1, 2, 3, 4]).map(x => num(x)).filter(Number.isFinite).slice(0, ROWS);
      return { pair: cfg.from || cfg.to || cfg.factor ? '' : pair, big: cfg.from || p[1], small: cfg.to || p[2], f: num(cfg.factor) || p[3], rows: rows.length ? rows : [1, 2, 3, 4], rev: cfg.hideF ? {} : { f: true } };
    },
    // the numbers are on the picture (the rows, the × factor, the answers on show): no readings under it
    read: () => [],
    shows(ctx) {
      const s = ctx.s, o = s.rows.map(r => W3.nice(num(r)));
      if (ctx.shown('f')) o.push(W3.nice(s.f));
      s.rows.forEach((r, i) => { if (ctx.shown('r' + i)) o.push(W3.nice(out(s, i))); });
      return o;
    },
    // the factor is the problem's answer ("1 yard = ? feet"): its "× 3" is a "?" until shown
    hideAnswer(cfg, A) {
      const p = CONV().find(c => c[0] === cfg.pair), f = num(cfg.factor) || (p ? p[3] : NaN);
      if (Number.isFinite(f) && A.hit(f)) cfg.hideF = true;
      return cfg;
    },
    controls(ctx) {
      const s = ctx.s, c = ctx.sel && ctx.sel.cell, i = c ? +c.slice(1) : -1, n = i >= 0 && i < s.rows.length ? num(s.rows[i]) : NaN;
      const keep = () => { if (c) ctx.sel = { cell: c }; };
      const setN = v => { keep(); if (v < 0 || v > 10000) return false; s.rows[i] = Math.round(v * 1000) / 1000; s.rev['r' + i] = false; s.all = false; };
      return [
        { t: 'step', k: 'rows', label: 'Rows', val: s.rows.length, min: 1, max: ROWS,
          inc: () => { keep(); s.rows.push(num(s.rows[s.rows.length - 1] || 0) + 1); },
          dec: () => { const j = s.rows.length - 1; s.rows.pop(); delete s.rev['r' + j]; delete s.col['l' + j]; delete s.col['r' + j]; if (i >= j) ctx.sel = null; else keep(); } },
        Number.isFinite(n) ? { t: 'step', k: 'n', label: `${s.big} in row ${i + 1}`, val: n, html: esc(W3.nice(n)), min: 0, max: 10000, inc: () => setN(n + 1), dec: () => setN(n - 1) } : null,
        { t: 'seg', k: 'u', label: 'Units', val: s.pair, opt: true, opts: CONV().map(x => [x[0], `${esc(x[1])} to ${esc(x[2])}`]),
          pick: v => { const p = CONV().find(x => x[0] === v); if (!p) return false; Object.assign(s, { pair: v, big: p[1], small: p[2], f: p[3] }); Object.keys(s.rev).forEach(k => { if (/^r/.test(k)) delete s.rev[k]; }); s.all = false; keep(); } },
        { t: 'step', k: 'f', label: `Times (1 ${one(s.big)} = ? ${s.small})`, html: s.rev.f || s.all ? esc(W3.nice(s.f)) : '?', val: s.f, min: 1, max: 100000, opt: true,
          inc: () => { s.f = Math.round(s.f) + 1; s.pair = ''; keep(); }, dec: () => { s.f = Math.max(1, Math.round(s.f) - 1); s.pair = ''; keep(); } },
        { t: 'btn', k: 'hide', label: 'Hide every answer', ic: 'eyeoff', opt: true, dis: !s.rows.some((r, j) => s.rev['r' + j]) && !s.all, why: 'Every answer is hidden',
          run: () => { Object.keys(s.rev).forEach(k => { if (/^r/.test(k)) delete s.rev[k]; }); s.all = false; keep(); } },
      ];
    },
    // Show steps (Tim, 4 Dec): the factor (when it is the "?"), then one row a step: the row lit, its number times the
    // factor, and how much more than the row before
    steps(ctx) {
      const s = ctx.s, L = [], u = (n, w) => n === 1 ? one(w) : w;
      if (!ctx.shown('f')) L.push({ say: `1 ${one(s.big)} = ${W3.nice(s.f)} ${s.small}. So times ${W3.nice(s.f)}.`, hi: '[data-q="f"]', run: S => { S.rev.f = true; } });
      s.rows.forEach((r, i) => {
        const n = num(r), o = out(s, i), pv = i ? out(s, i - 1) : null, d = pv != null ? Math.round((o - pv) * 1000) / 1000 : 0;
        L.push({ say: `${W3.nice(n)} ${u(n, s.big)}: ${W3.nice(n)} × ${W3.nice(s.f)} = ${W3.nice(o)} ${u(o, s.small)}.${pv != null && d > 0 ? ` ${W3.nice(d)} more than ${W3.nice(pv)}.` : ''}`,
          hi: [`[data-cell="l${i}"] rect`, `[data-cell="r${i}"] rect`], run: S => { S.rev['r' + i] = true; } });
      });
      return L.slice(0, 10);
    },
    summary: ctx => { const s = ctx.s; return { pair: s.pair, big: s.big, small: s.small, factor: s.f, rows: s.rows.slice(), shown: s.rows.map((x, i) => ctx.shown('r' + i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geoH: s => Y0 + (s.rows.length + 1) * RH + 8,
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, H = this.geoH(s), fOn = ctx.shown('f');
      const fs = t => t.length > 9 ? 30 : t.length > 7 ? 36 : 44;
      const cell = (id, x, y, txt, cls, q) => { const c = s.col[id]; return `<g data-cell="${id}"${q ? ` data-q="${q}"` : ''}><rect class="cv-c ${cls}${sel.cell === id ? ' hi' : ''}" x="${x}" y="${y}" width="${CW}" height="${RH}"${c ? ` style="fill:${c}"` : ''}/>` +
        `<text class="cv-t${cls === 'q' ? ' q' : ''}" x="${x + CW / 2}" y="${y + RH / 2 + 6}" font-size="${fs(txt)}" text-anchor="middle" dominant-baseline="middle">${esc(txt)}</text></g>`; };
      const hs = t => t.length > 12 ? 26 : 34;
      let g = `<rect class="cv-h" x="${X0}" y="${Y0}" width="${CW}" height="${RH}"/><text class="cv-ht" x="${X0 + CW / 2}" y="${Y0 + RH / 2 + 1}" font-size="${hs(s.big)}" text-anchor="middle" dominant-baseline="middle">${esc(s.big)}</text>` +
        `<rect class="cv-h b" x="${X0 + CW}" y="${Y0}" width="${CW}" height="${RH}"/><text class="cv-ht" x="${X0 + CW * 1.5}" y="${Y0 + RH / 2 + 1}" font-size="${hs(s.small)}" text-anchor="middle" dominant-baseline="middle">${esc(s.small)}</text>`;
      const ft = '× ' + W3.nice(s.f), fz = ft.length > 6 ? 26 : 32;
      s.rows.forEach((r, i) => {
        const y = Y0 + (i + 1) * RH, on = ctx.shown('r' + i);
        g += cell('l' + i, X0, y, W3.nice(num(r)), 'l') + cell('r' + i, X0 + CW, y, on ? W3.nice(out(s, i)) : '?', on ? 'on' : 'q', 'r' + i);
        g += W3.arrow(X0 + CW - 80, y + 16, X0 + CW + 80, y + 16, { bend: 14, head: 14, w: 3.5, cls: 'cv-xa', attrs: ` data-x="${i}"` });
        g += fOn ? `<text class="cv-xt" x="${X0 + 2 * CW + 14}" y="${y + RH / 2 + 2}" font-size="${fz}" dominant-baseline="middle">${esc(ft)}</text>`
          : `<g data-q="f"><text class="cv-xt" x="${X0 + 2 * CW + 14}" y="${y + RH / 2 + 2}" font-size="32" dominant-baseline="middle">×</text><rect class="qbox" x="${X0 + 2 * CW + 46}" y="${y + RH / 2 - 26}" width="64" height="52" rx="10"/><text class="qtxt" x="${X0 + 2 * CW + 78}" y="${y + RH / 2 + 2}" font-size="34" text-anchor="middle" dominant-baseline="middle">?</text></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Convert ${esc(s.big)} to ${esc(s.small)}">${g}</svg>`;
      ctx.minFs = 30 * (ctx.z || 1); size(ctx, W, H);
    },
    show(ctx, i, on) { ctx.s.rev['r' + i] = on; if (!on) ctx.s.all = false; },
    parts: '[data-cell], [data-q="f"]',
    partLabel: (ctx, el) => { if (el.dataset.q === 'f') return 'Times what?'; const id = el.dataset.cell, i = +id.slice(1); return id[0] === 'l' ? `${W3.nice(num(ctx.s.rows[i]))} ${ctx.s.big}` : `Row ${i + 1}: ${ctx.s.small}`; },
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-cell]'); return c ? c.dataset.cell : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[lr]\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows (an answer tapped again hides); a left number picks its row
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, q = el.closest && el.closest('[data-q]');
      if (q) {
        const k = q.dataset.q, on = ctx.shown(k), i = +k.slice(1);
        ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; });
        if (!on) ctx.toast(k === 'f' ? `1 ${one(s.big)} = ${W3.nice(s.f)} ${s.small}` : `${W3.nice(num(s.rows[i]))} ${num(s.rows[i]) === 1 ? one(s.big) : s.big} = ${W3.nice(out(s, i))} ${out(s, i) === 1 ? one(s.small) : s.small}`);
        return;
      }
      const c = el.closest && el.closest('[data-cell]'); if (!c) return;
      const id = c.dataset.cell; ctx.sel = sel(ctx) === id ? null : { cell: id }; ctx.draw();
    },
    mount(ctx) {
      window.AwsajW1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cell^="l"]'); return c ? { i: +c.dataset.cell.slice(1) } : null; },
        over: (ref, p) => p[0] > X0 + CW ? { text: '× ' + W3.nice(ctx.s.f), go: true } : null,
        drop: (ref, p) => { if (p[0] <= X0 + CW) return ctx.draw(); ctx.act(() => this.show(ctx, ref.i, true)); },
        noRing: () => true,
      });
    },
    cellC: (ctx, id) => { const i = +id.slice(1); return P2S(ctx, X0 + (id[0] === 'l' ? 0.5 : 1.5) * CW, Y0 + (i + 1.5) * RH); },
    help: [
      { demo: 'drag', say: 'Drag a number across to times it and fill the ?', show: ctx => ({ pts: [def.cellC(ctx, 'l0'), def.cellC(ctx, 'r0')] }) },
      { demo: 'tap', say: 'Tap a ? to see the answer. Tap it again to hide it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 'r0')] }) },
      { demo: 'step', say: 'Tap a number on the left, then change it with − and + under the table.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 'l1')] }) },
      { demo: 'tap', say: 'The gear has other units and Times − and +.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Say the rule first: "1 meter is 100 centimeters, so times 100." Then fill the ? one row at a time.',
      'Hide an answer again (tap it) and ask a student to say it before showing.',
      'Change a left number (tap it, then − or +) for a quick check: "5 meters is how many centimeters?"'],
    coach: [{ at: ctx => { const a = def.cellC(ctx, 'r0'); return a && { left: a[0] - 60, top: a[1] - 30, right: a[0] + 60, bottom: a[1] + 30, width: 120, height: 60 }; }, say: 'Tap the ? to see the answer.', side: 'right' },
      { at: ctx => { const a = def.cellC(ctx, 'l1'); return a && { left: a[0] - 60, top: a[1] - 30, right: a[0] + 60, bottom: a[1] + 30, width: 120, height: 60 }; }, say: 'Drag a number across to times it.', side: 'right' }, HELPBTN],
    out,
  };
  const sel = ctx => ctx.sel && ctx.sel.cell;
  TK.define(def);
})();
