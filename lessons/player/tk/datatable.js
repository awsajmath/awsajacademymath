/* Kit tool: datatable (Table). Key and set-up keys as before: { k: 'datatable', title, corner, cols: [...], rows: [...],
   data: [[...]] (numbers, words, "" or "?"), answers: [...] (the "?" cells in reading order), totals: 'rows' | 'cols' | 'both' |
   true, hideTotals: true (totals ? until shown), highlight: [[row, col]] }.
   Gestures: tap a ? to show it; tap a cell -> bubble (hide / show it, compare with another cell, colour the cell or its row).
   Header: How many more? after a compare (the answer), or the grand total; Totals on / off. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900, RH = 66, TOP = 10;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fin = Number.isFinite;
  const L = v => Array.isArray(v) ? v.map(String) : v == null ? [] : String(v).split(/\s*,\s*/);
  const valAt = (s, r, c) => { const v = s.d[r][c]; if (v === '?') { const a = s.ans[r + '_' + c]; return fin(num(a)) ? num(a) : NaN; } return typeof v === 'number' ? v : NaN; };
  const sumR = (s, r) => s.cols.reduce((t, _, c) => t + (fin(valAt(s, r, c)) ? valAt(s, r, c) : 0), 0);
  const sumC = (s, c) => s.rows.reduce((t, _, r) => t + (fin(valAt(s, r, c)) ? valAt(s, r, c) : 0), 0);
  const tr = s => s.tot === 'both' || s.tot === 'rows', tc = s => s.tot === 'both' || s.tot === 'cols';
  const name = (s, r, c) => (s.cols.length > 1 ? s.cols[c] + ', ' : '') + s.rows[r];
  function cmp(s) {
    if (!s.cmp) return null; const [p, q] = s.cmp, a = valAt(s, ...p), b = valAt(s, ...q); if (!fin(a) || !fin(b)) return null;
    const [hi, lo] = a >= b ? [p, q] : [q, p], H = Math.max(a, b), Lo = Math.min(a, b);
    return { hi, lo, H, Lo, d: Math.round((H - Lo) * 1000) / 1000 };
  }
  const def = {
    key: 'datatable', title: 'Table', icon: '▦', place: 'tab', kit: 'Table', headH: 0, winId: 'p-datatable',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init(cfg) {
      const cols = L(cfg.cols || ['A', 'B']).slice(0, 8), rows = L(cfg.rows || ['1', '2']).slice(0, 12), d0 = Array.isArray(cfg.data) ? cfg.data : [];
      const d = rows.map((_, r) => cols.map((_, c) => { const v = Array.isArray(d0[r]) ? d0[r][c] : (cols.length === 1 ? d0[r] : null); return v == null ? '' : isQ(v) ? '?' : fin(num(v)) && String(v).trim() !== '' ? num(v) : String(v); }));
      const ans = {}, A = cfg.answers; let k = 0;
      d.forEach((row, r) => row.forEach((v, c) => { if (v === '?') { if (A != null) ans[r + '_' + c] = Array.isArray(A) ? A[k] : A; k++; } }));
      const tot = cfg.totals === true || cfg.totals === 'both' ? 'both' : cfg.totals === 'rows' || cfg.totals === 'cols' ? cfg.totals : (cfg.twoWay ? 'both' : 'none');
      const hl = (window.AwsajTools2 && window.AwsajTools2.pairs ? window.AwsajTools2.pairs(cfg.highlight) : []).map(p => p[0] + '_' + p[1]);
      return { title: cfg.title ? String(cfg.title) : '', corner: cfg.corner != null ? String(cfg.corner) : '', cols, rows, d, ans, tot, hideTot: !!cfg.hideTotals, hl, hid: [], pick: null, cmp: null };
    },
    read(ctx) {
      const s = ctx.s, m = cmp(s);
      if (m) return [{ k: 'diff', label: 'How many more?', val: `${W3.nice(m.H)} − ${W3.nice(m.Lo)} = ${W3.nice(m.d)}`, big: true }];
      if (s.tot !== 'none') return [{ k: 'all', label: 'Total', val: W3.nice(s.rows.reduce((t, _, r) => t + sumR(s, r), 0)) }];
      return [];
    },
    extras: ctx => W3.seg('Totals', [['on', 'Totals']], ctx.s.tot !== 'none' ? 'on' : '', 'data-tot'),
    headClick(ctx, b) { if (b.dataset.tot) ctx.act(() => { ctx.s.tot = ctx.s.tot === 'none' ? (ctx.s.cols.length > 1 && ctx.s.rows.length > 1 ? 'both' : ctx.s.cols.length > 1 ? 'rows' : 'cols') : 'none'; }); },
    summary: ctx => { const s = ctx.s, m = cmp(s); return { cols: s.cols.slice(), rows: s.rows.slice(), data: s.d.map(r => r.slice()), totals: s.tot, hidden: s.hid.slice(), shownQ: Object.keys(s.rev).filter(k => s.rev[k]), compare: s.cmp, diff: m ? m.d : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geo(s) { const nc = s.cols.length + 1 + (tr(s) ? 1 : 0), cw = Math.min(220, Math.floor(860 / nc)), x0 = (W - nc * cw) / 2, y0 = TOP + (s.title ? 50 : 0); return { cw, x0, y0, nr: s.rows.length + 1 + (tc(s) ? 1 : 0) }; },
    draw(ctx) {
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {}, H = G.y0 + G.nr * RH + 14;
      const T = (x, y, t, cls, fs = 28) => `<text class="${cls}" x="${x}" y="${y + 1}" font-size="${Math.min(fs, (G.cw - 14) / Math.max(1, String(t).length) * 1.7)}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text>`;
      const box = (x, y, cls, extra = '') => `<rect class="dt-c ${cls}" x="${x}" y="${y}" width="${G.cw}" height="${RH}"${extra}/>`;
      let g = s.title ? `<text class="dt-title" x="${W / 2}" y="${TOP + 22}" font-size="28" text-anchor="middle" dominant-baseline="middle">${esc(s.title)}</text>` : '';
      const hx = c => G.x0 + (c + 1) * G.cw, hy = r => G.y0 + (r + 1) * RH;
      g += box(G.x0, G.y0, 'hd') + T(G.x0 + G.cw / 2, G.y0 + RH / 2, s.corner, 'dt-h', 24);
      s.cols.forEach((c, j) => { g += box(hx(j), G.y0, 'hd') + T(hx(j) + G.cw / 2, G.y0 + RH / 2, c, 'dt-h', 24); });
      if (tr(s)) g += box(hx(s.cols.length), G.y0, 'hd tot') + T(hx(s.cols.length) + G.cw / 2, G.y0 + RH / 2, 'Total', 'dt-h', 24);
      s.rows.forEach((rw, r) => {
        const c0 = s.col['r' + r];
        g += box(G.x0, hy(r), 'hd', c0 ? ` style="fill:${c0}"` : '') + T(G.x0 + G.cw / 2, hy(r) + RH / 2, rw, 'dt-h', 24);
        s.cols.forEach((_, c) => {
          const id = r + '_' + c, v0 = s.d[r][c], q = v0 === '?' || s.hid.includes(id), on = q ? ctx.shown('c' + id) : true, val = v0 === '?' ? (fin(valAt(s, r, c)) ? W3.nice(valAt(s, r, c)) : '?') : typeof v0 === 'number' ? W3.nice(v0) : v0;
          const fill = s.col['c' + id] || c0, cls = (q && !on ? 'q' : '') + (s.hl.includes(id) ? ' hl' : '') + ((s.cmp || []).some(p => p[0] === r && p[1] === c) || (s.pick && s.pick[0] === r && s.pick[1] === c) ? ' pk' : '') + (sel.cell === id ? ' hi' : '');
          g += `<g data-cell="${id}"${q && !on ? ` data-q="c${id}"` : ''}>${box(hx(c), hy(r), cls, fill && !(q && !on) ? ` style="fill:${fill}"` : '')}${T(hx(c) + G.cw / 2, hy(r) + RH / 2, q && !on ? '?' : val, q && !on ? 'dt-q' : q ? 'dt-a' : 'dt-v')}</g>`;
        });
        if (tr(s)) { const k = 'tr' + r, on = !s.hideTot || ctx.shown(k); g += `<g${on ? '' : ` data-q="${k}"`}>${box(hx(s.cols.length), hy(r), 'tot' + (on ? '' : ' q'))}${T(hx(s.cols.length) + G.cw / 2, hy(r) + RH / 2, on ? W3.nice(sumR(s, r)) : '?', on ? 'dt-v' : 'dt-q')}</g>`; }
      });
      if (tc(s)) {
        const y = hy(s.rows.length); g += box(G.x0, y, 'hd tot') + T(G.x0 + G.cw / 2, y + RH / 2, 'Total', 'dt-h', 24);
        s.cols.forEach((_, c) => { const k = 'tc' + c, on = !s.hideTot || ctx.shown(k); g += `<g${on ? '' : ` data-q="${k}"`}>${box(hx(c), y, 'tot' + (on ? '' : ' q'))}${T(hx(c) + G.cw / 2, y + RH / 2, on ? W3.nice(sumC(s, c)) : '?', on ? 'dt-v' : 'dt-q')}</g>`; });
        if (tr(s)) { const on = !s.hideTot || ctx.shown('all'); g += `<g${on ? '' : ' data-q="all"'}>${box(hx(s.cols.length), y, 'tot' + (on ? '' : ' q'))}${T(hx(s.cols.length) + G.cw / 2, y + RH / 2, on ? W3.nice(s.rows.reduce((t, _, r) => t + sumR(s, r), 0)) : '?', on ? 'dt-v' : 'dt-q')}</g>`; }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Table${s.title ? ': ' + esc(s.title) : ''}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-cell]',
    partLabel: (ctx, el) => { const [r, c] = el.dataset.cell.split('_').map(Number); return name(ctx.s, r, c); },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-cell]'); return g ? 'c' + g.dataset.cell : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(c\d+_\d+|r\d+)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    compareWith(ctx, r, c) {
      const s = ctx.s;
      if (!s.pick) { s.pick = [r, c]; s.cmp = null; ctx.toast('Now tap another cell to compare'); return; }
      if (s.pick[0] === r && s.pick[1] === c) { s.pick = null; return; }
      s.cmp = [s.pick, [r, c]]; s.pick = null; s.rev.diff = false;
      if (!cmp(s)) { s.cmp = null; ctx.toast('Compare 2 cells with numbers'); }
    },
    cellActs(ctx, id) {
      const s = ctx.s, [r, c] = id.split('_').map(Number), v0 = s.d[r][c], q = v0 === '?' || s.hid.includes(id), on = !q || ctx.shown('c' + id), num0 = fin(valAt(s, r, c)); ctx.sel = { cell: id };
      return { title: name(s, r, c) + (on ? ': ' + (v0 === '?' ? W3.nice(valAt(s, r, c)) : v0 === '' ? 'empty' : (typeof v0 === 'number' ? W3.nice(v0) : v0)) : ': ?'), acts: [
        on ? { id: 'hide', ic: 'eyeoff', label: 'Hide it', hint: 'It shows ? until tapped', dis: v0 === '', why: 'The cell is empty', run: () => { if (v0 !== '?' && !s.hid.includes(id)) s.hid.push(id); s.rev['c' + id] = false; s.all = false; } }
          : { id: 'show', ic: 'eye', label: 'Show it', hint: 'Or tap the ?', pri: true, run: () => { s.rev['c' + id] = true; } },
        { id: 'cmp', ic: 'tap', label: s.pick ? 'Compare with this one' : 'Compare with another cell', hint: 'How many more? shows at the top', pri: on && !!s.pick, dis: !num0, why: 'Pick a cell with a number', run: () => this.compareWith(ctx, r, c) },
        W3.colAct(() => s.col['c' + id] || null, col => this.setCol(ctx, 'c' + id, col), 'Colour this cell'),
        W3.colAct(() => s.col['r' + r] || null, col => this.setCol(ctx, 'r' + r, col), 'Colour the row: ' + s.rows[r], 'Colour the row')].map((a, i) => i === 3 ? Object.assign(a, { id: 'rowcol' }) : a) };
    },
    tap(ctx, el, at) {
      TK.closePops();
      if (W3.tapQ(ctx, el)) return;
      const g = el.closest && el.closest('[data-cell]'); if (!g) return;
      const id = g.dataset.cell; ctx.sel = { cell: id }; ctx.draw(); ctx.bubble(at, () => this.cellActs(ctx, id));
    },
    mount(ctx) { W3.live(ctx, { grab: () => null, move: () => { } }); },
    cellC(ctx, r, c) { const s = ctx.s, G = this.geo(s); return P2S(ctx, G.x0 + (c + 1.5) * G.cw, G.y0 + (r + 1.5) * RH); },
    help: [
      { demo: 'tap', say: 'Tap a ? in the table to show the number.', show: ctx => { const s = ctx.s; let p = null; s.d.forEach((row, r) => row.forEach((v, c) => { if (!p && v === '?') p = [r, c]; })); return { tap: true, pts: [def.cellC(ctx, ...(p || [0, 0]))] }; } },
      { demo: 'tap', say: 'Tap a cell, then Compare, then tap another cell.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 0, 0), def.cellC(ctx, Math.min(1, ctx.s.rows.length - 1), 0)] }) },
      { demo: 'tap', say: 'Tap Totals at the top to add up the rows and columns.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-tot]')] }) },
    ],
    tips: ['Ask a question first ("How many more girls than boys swim?"), then compare the 2 cells: the answer is at the top.',
      'Hide a number (tap the cell) to turn the table into a missing-number problem.',
      'Colour a row or a cell to point at it while you talk.'],
    coach: [{ at: ctx => { const p = def.cellC(ctx, 0, 0); return p && { left: p[0] - 50, top: p[1] - 30, right: p[0] + 50, bottom: p[1] + 30, width: 100, height: 60 }; }, say: 'Tap a cell to see what you can do.', side: 'right' }, HELPBTN],
    cmp,
  };
  TK.define(def);
})();
