/* Kit tool: datatable (Table). Key and set-up keys as before: { k: 'datatable', title, corner, cols: [...], rows: [...],
   data: [[...]] (numbers, words, "" or "?"), answers: [...] (the "?" cells in reading order), totals: 'rows' | 'cols' | 'both' |
   true, hideTotals: true (totals ? until shown), highlight: [[row, col]] }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a "?" = show it (tap it again = hide it); tap a cell = pick
   it; with Compare on, tap 2 cells with numbers = compare them (How many more? goes under the picture, a "?" to show).
   Under the picture: for the picked cell Hide (?) / Show; Compare (on / off). Behind the gear: Totals Off | On, Stop
   comparing. Show steps: find each "?" cell (its row and column), then the difference when 2 cells are compared. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const RH = 76, TOP = 4;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fin = Number.isFinite;
  const L = v => Array.isArray(v) ? v.map(String) : v == null ? [] : String(v).split(/\s*,\s*/);
  const valAt = (s, r, c) => { const v = s.d[r][c]; if (v === '?') { const a = s.ans[r + '_' + c]; return fin(num(a)) ? num(a) : NaN; } return typeof v === 'number' ? v : NaN; };
  const sumR = (s, r) => s.cols.reduce((t, _, c) => t + (fin(valAt(s, r, c)) ? valAt(s, r, c) : 0), 0);
  const sumC = (s, c) => s.rows.reduce((t, _, r) => t + (fin(valAt(s, r, c)) ? valAt(s, r, c) : 0), 0);
  const sumAll = s => s.rows.reduce((t, _, r) => t + sumR(s, r), 0);
  const tr = s => s.tot === 'both' || s.tot === 'rows', tc = s => s.tot === 'both' || s.tot === 'cols';
  const name = (s, r, c) => (s.cols.length > 1 ? s.cols[c] + ', ' : '') + s.rows[r];
  // the text a cell holds (a "?" cell: its answer when known)
  const txtAt = (s, r, c) => { const v0 = s.d[r][c]; return v0 === '?' ? (fin(valAt(s, r, c)) ? W3.nice(valAt(s, r, c)) : (s.ans[r + '_' + c] != null ? String(s.ans[r + '_' + c]) : '?')) : typeof v0 === 'number' ? W3.nice(v0) : String(v0); };
  const isQc = (s, id) => { const [r, c] = id.split('_').map(Number); return s.d[r][c] === '?' || s.hid.includes(id); };
  function cmp(s) {
    if (!s.cmp) return null; const [p, q] = s.cmp, a = valAt(s, ...p), b = valAt(s, ...q); if (!fin(a) || !fin(b)) return null;
    const [hi, lo] = a >= b ? [p, q] : [q, p], H = Math.max(a, b), Lo = Math.min(a, b);
    return { hi, lo, H, Lo, d: Math.round((H - Lo) * 1000) / 1000 };
  }
  const def = {
    key: 'datatable', title: 'Table', icon: '▦', place: 'tab', kit: 'Table', headH: 0, winId: 'p-datatable', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init(cfg) {
      const cols = L(cfg.cols || ['A', 'B']).slice(0, 8), rows = L(cfg.rows || ['1', '2']).slice(0, 12), d0 = Array.isArray(cfg.data) ? cfg.data : [];
      const d = rows.map((_, r) => cols.map((_, c) => { const v = Array.isArray(d0[r]) ? d0[r][c] : (cols.length === 1 ? d0[r] : null); return v == null ? '' : isQ(v) ? '?' : fin(num(v)) && String(v).trim() !== '' ? num(v) : String(v); }));
      const ans = {}, A = cfg.answers != null ? cfg.answers : cfg.answer; let k = 0;
      d.forEach((row, r) => row.forEach((v, c) => { if (v === '?') { if (A != null) ans[r + '_' + c] = Array.isArray(A) ? A[k] : A; k++; } }));
      const tot = cfg.totals === true || cfg.totals === 'both' ? 'both' : cfg.totals === 'rows' || cfg.totals === 'cols' ? cfg.totals : (cfg.twoWay ? 'both' : 'none');
      const hl = (window.AwsajTools2 && window.AwsajTools2.pairs ? window.AwsajTools2.pairs(cfg.highlight) : []).map(p => p[0] + '_' + p[1]);
      return { title: cfg.title ? String(cfg.title) : '', corner: cfg.corner != null ? String(cfg.corner) : '', cols, rows, d, ans, tot, hideTot: !!cfg.hideTotals, hl, hid: [], pick: null, cmp: null, cmpOn: false };
    },
    fix(ctx) { const s = ctx.s; s.hid = s.hid || []; s.hl = s.hl || []; },
    // the table shows every value (a "?" until shown): only the difference of 2 compared cells is a reading
    read(ctx) {
      const m = cmp(ctx.s);
      return m ? [{ k: 'diff', label: 'How many more?', val: `${W3.nice(m.H)} − ${W3.nice(m.Lo)} = ${W3.nice(m.d)}`, big: true }] : [];
    },
    pickId(ctx) { const id = ctx.sel && ctx.sel.cell; if (!id) return null; const [r, c] = id.split('_').map(Number); return ctx.s.d[r] && c < ctx.s.cols.length ? id : null; },
    controls(ctx) {
      const s = ctx.s, id = this.pickId(ctx), keep = () => { ctx.sel = { cell: id }; };
      let cellBtn = null;
      if (id) {
        const [r, c] = id.split('_').map(Number), v0 = s.d[r][c], hid = isQc(s, id) && !ctx.shown('c' + id);
        cellBtn = hid ? { t: 'btn', k: 'show', label: 'Show ' + name(s, r, c), html: 'Show', ic: 'eye', pri: true, run: () => { keep(); s.rev['c' + id] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide (?)', ic: 'eyeoff', dis: v0 === '', why: 'The cell is empty', run: () => { keep(); if (v0 !== '?' && !s.hid.includes(id)) s.hid.push(id); s.rev['c' + id] = false; s.all = false; } };
      }
      return [
        cellBtn,
        { t: 'btn', k: 'cmp', label: s.cmpOn ? 'Comparing: tap 2 cells' : 'Compare 2 cells', html: s.cmpOn ? 'Comparing' : 'Compare', ic: 'tap', on: !!s.cmpOn,
          run: () => { s.cmpOn = !s.cmpOn; s.pick = null; if (s.cmpOn) ctx.toast('Tap 2 cells with numbers'); } },
        { t: 'seg', k: 'tot', label: 'Totals', val: s.tot === 'none' ? 0 : 1, opt: true, opts: [[0, 'No totals'], [1, 'Totals']],
          pick: v => { s.tot = !+v ? 'none' : (s.cols.length > 1 && s.rows.length > 1 ? 'both' : s.cols.length > 1 ? 'rows' : 'cols'); } },
        { t: 'btn', k: 'nocmp', label: 'Stop comparing', ic: 'trash', opt: true, dis: !s.cmp && !s.pick, why: 'No cells are compared', run: () => { s.cmp = null; s.pick = null; s.cmpOn = false; } },
      ];
    },
    // what the model shows (tools_touch_test): the headers, every cell on show, the totals on show, the difference on show
    shows(ctx) {
      const s = ctx.s, out = []; if (s.title) out.push(s.title);
      s.cols.forEach(x => out.push(x)); s.rows.forEach(x => out.push(x));
      s.rows.forEach((_, r) => s.cols.forEach((_, c) => { const id = r + '_' + c; if (!isQc(s, id) || ctx.shown('c' + id)) { const t = txtAt(s, r, c); if (t !== '') out.push(t); } }));
      const on = k => !s.hideTot || ctx.shown(k);
      if (tr(s)) s.rows.forEach((_, r) => { if (on('tr' + r)) out.push(W3.nice(sumR(s, r))); });
      if (tc(s)) s.cols.forEach((_, c) => { if (on('tc' + c)) out.push(W3.nice(sumC(s, c))); });
      if (tr(s) && tc(s) && on('all')) out.push(W3.nice(sumAll(s)));
      if (cmp(s) && ctx.shown('diff')) out.push(this.read(ctx)[0].val);
      return out;
    },
    // a cell that is the problem's answer (not a number it gives) becomes a "?" (its answer kept, in reading order)
    hideAnswer(cfg, A) {
      if (!Array.isArray(cfg.data)) return cfg;
      // a table that already asks with "?" keeps every number it gives (18 Dec audit: a given clue was hidden)
      if (cfg.data.some(row => Array.isArray(row) && row.some(isQ))) return cfg;
      const old = cfg.answers != null ? [].concat(cfg.answers) : cfg.answer != null ? [cfg.answer] : []; let k = 0, hit = false; const ans = [];
      cfg.data = cfg.data.map(row => !Array.isArray(row) ? row : row.map(v => {
        if (isQ(v)) { ans.push(old[k++]); return v; }
        if (v != null && String(v).trim() !== '' && fin(num(v)) && A.hit(num(v)) && !hit) { hit = true; ans.push(v); return '?'; }
        return v;
      }));
      if (hit) { cfg.answers = ans; delete cfg.answer; }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): for each "?" cell, its row and column lit, then the cell where they meet with its value;
    // compared cells one at a time, then the difference; hidden totals one row at a time with the running grand total
    steps(ctx) {
      const s = ctx.s, out = [], cell = (r, c) => `[data-cell="${r}_${c}"] rect`, two = s.cols.length > 1;
      const qs = []; s.rows.forEach((rw, r) => s.cols.forEach((cl, c) => { const id = r + '_' + c; if (isQc(s, id) && !ctx.shown('c' + id)) qs.push([r, c]); }));
      const pair = qs.length <= 4;
      qs.slice(0, 9).forEach(([r, c]) => { const id = r + '_' + c, v = txtAt(s, r, c);
        if (pair) out.push({ say: `Find the row ${s.rows[r]}${two ? ` and the column ${s.cols[c]}` : ''}.`, run: () => { }, hi: [`[data-hr="${r}"]`].concat(two ? [`[data-hc="${c}"]`] : []) });
        out.push({ say: pair ? `Where they meet: ${v}.` : `${s.rows[r]}${two ? `, ${s.cols[c]}` : ''}: ${v}.`, run: S => { S.rev['c' + id] = true; }, hi: cell(r, c) }); });
      const m = cmp(s);
      if (m) {
        out.push({ say: `${name(s, ...m.hi)}: ${W3.nice(m.H)}.`, run: () => { }, hi: cell(...m.hi) });
        out.push({ say: `${name(s, ...m.lo)}: ${W3.nice(m.Lo)}. ${W3.nice(m.H)} − ${W3.nice(m.Lo)} = ${W3.nice(m.d)}.`, run: S => { S.rev.diff = true; }, hi: cell(...m.lo) });
      }
      if (!out.length && s.tot !== 'none' && s.hideTot) {
        let run = 0;
        if (tr(s) && s.rows.length <= 8) s.rows.forEach((rw, r) => { const t = sumR(s, r), was = run; run += t; const k = 'tr' + r;
          out.push({ say: `${rw}: ${s.cols.map((_, c) => txtAt(s, r, c)).join(' + ')} = ${W3.nice(t)}.` + (r ? ` Total so far: ${W3.nice(was)} + ${W3.nice(t)} = ${W3.nice(run)}.` : ''), run: S => { S.rev[k] = true; }, hi: [`[data-hr="${r}"]`].concat(s.cols.map((_, c) => cell(r, c))) }); });
        out.push({ say: tr(s) && s.rows.length <= 8 ? `All together: ${W3.nice(sumAll(s))}.` : 'Add up each row and column.', run: S => { S.all = true; }, hi: '[data-tot]' });
      }
      return out.length > 10 ? out.slice(0, 9).concat(out.slice(-1)) : out;
    },
    summary: ctx => { const s = ctx.s, m = cmp(s); return { cols: s.cols.slice(), rows: s.rows.slice(), data: s.d.map(r => r.slice()), totals: s.tot, hidden: s.hid.slice(), shownQ: Object.keys(s.rev).filter(k => s.rev[k]), compare: s.cmp, diff: m ? m.d : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the cells as wide as their longest word allows (the table fills its room; no wide empty margins)
    // then (s._ra, the room's shape, set in draw) the cells widen, or the rows grow taller, to the room's shape (Tim, 4 Dec)
    geo(s) {
      const nc = s.cols.length + 1 + (tr(s) ? 1 : 0), long = Math.max(3, ...s.cols.map(x => x.length), ...s.rows.map(x => x.length), ...s.d.flat().map(x => String(x).length));
      const nr = s.rows.length + 1 + (tc(s) ? 1 : 0), y0 = TOP + (s.title ? 50 : 0), ra = s._ra || 0;
      let cw = clamp(Math.round(long * 17 + 40), 150, Math.min(260, Math.floor(1100 / nc))), rh = RH;
      const H = () => y0 + nr * rh + 6, W = () => nc * cw + 8;
      if (ra > 0 && W() / H() < ra) cw = Math.min(cw * 1.8, (H() * ra - 8) / nc);
      else if (ra > 0) rh = Math.min(RH * 1.5, (W() / ra - y0 - 6) / nr);
      const ox = ra > 0 ? Math.max(0, (H() * ra - W()) / 2) : 0;
      return { cw, rh, x0: 4 + ox, y0, nc, nr, W: W() + 2 * ox, H: H() };
    },
    draw(ctx) {
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {}, H = G.H, W = G.W, tz = ctx.z || 1, RH = G.rh;
      const T = (x, y, t, cls, fs = 40) => `<text class="${cls}" x="${x}" y="${y + 1}" font-size="${Math.min(fs * Math.min(tz, 1.3) * RH / 76, RH * 0.62, (G.cw - 14) / Math.max(1, String(t).length) * 1.7)}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text>`;
      const box = (x, y, cls, extra = '') => `<rect class="dt-c ${cls}" x="${x}" y="${y}" width="${G.cw}" height="${RH}"${extra}/>`;
      let g = s.title ? `<text class="dt-title" x="${W / 2}" y="${TOP + 24}" font-size="${Math.min(36 * tz, 44)}" text-anchor="middle" dominant-baseline="middle">${esc(s.title)}</text>` : '';
      const hx = c => G.x0 + (c + 1) * G.cw, hy = r => G.y0 + (r + 1) * RH;
      g += box(G.x0, G.y0, 'hd') + T(G.x0 + G.cw / 2, G.y0 + RH / 2, s.corner, 'dt-h', 35);
      s.cols.forEach((c, j) => { g += box(hx(j), G.y0, 'hd', ` data-hc="${j}"`) + T(hx(j) + G.cw / 2, G.y0 + RH / 2, c, 'dt-h', 35); });
      if (tr(s)) g += box(hx(s.cols.length), G.y0, 'hd tot') + T(hx(s.cols.length) + G.cw / 2, G.y0 + RH / 2, 'Total', 'dt-h', 35);
      s.rows.forEach((rw, r) => {
        const c0 = s.col['r' + r];
        g += box(G.x0, hy(r), 'hd', (c0 ? ` style="fill:${c0}"` : '') + ` data-hr="${r}"`) + T(G.x0 + G.cw / 2, hy(r) + RH / 2, rw, 'dt-h', 35);
        s.cols.forEach((_, c) => {
          const id = r + '_' + c, q = isQc(s, id), on = q ? ctx.shown('c' + id) : true, val = txtAt(s, r, c);
          const fill = s.col['c' + id] || c0, cls = (q && !on ? 'q' : '') + (s.hl.includes(id) ? ' hl' : '') + ((s.cmp || []).some(p => p[0] === r && p[1] === c) || (s.pick && s.pick[0] === r && s.pick[1] === c) ? ' pk' : '') + (sel.cell === id ? ' hi' : '');
          g += `<g data-cell="${id}"${q && !on ? ` data-q="c${id}"` : ''}>${box(hx(c), hy(r), cls, fill && !(q && !on) ? ` style="fill:${fill}"` : '')}${T(hx(c) + G.cw / 2, hy(r) + RH / 2, q && !on ? '?' : val, q && !on ? 'dt-q' : q ? 'dt-a' : 'dt-v')}</g>`;
        });
        if (tr(s)) { const k = 'tr' + r, on = !s.hideTot || ctx.shown(k); g += `<g${on ? '' : ` data-q="${k}"`}>${box(hx(s.cols.length), hy(r), 'tot' + (on ? '' : ' q'), ` data-tot="${k}"`)}${T(hx(s.cols.length) + G.cw / 2, hy(r) + RH / 2, on ? W3.nice(sumR(s, r)) : '?', on ? 'dt-v' : 'dt-q')}</g>`; }
      });
      if (tc(s)) {
        const y = hy(s.rows.length); g += box(G.x0, y, 'hd tot') + T(G.x0 + G.cw / 2, y + RH / 2, 'Total', 'dt-h', 35);
        s.cols.forEach((_, c) => { const k = 'tc' + c, on = !s.hideTot || ctx.shown(k); g += `<g${on ? '' : ` data-q="${k}"`}>${box(hx(c), y, 'tot' + (on ? '' : ' q'), ` data-tot="${k}"`)}${T(hx(c) + G.cw / 2, y + RH / 2, on ? W3.nice(sumC(s, c)) : '?', on ? 'dt-v' : 'dt-q')}</g>`; });
        if (tr(s)) { const on = !s.hideTot || ctx.shown('all'); g += `<g${on ? '' : ' data-q="all"'}>${box(hx(s.cols.length), y, 'tot' + (on ? '' : ' q'), ' data-tot="all"')}${T(hx(s.cols.length) + G.cw / 2, y + RH / 2, on ? W3.nice(sumAll(s)) : '?', on ? 'dt-v' : 'dt-q')}</g>`; }
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Table${s.title ? ': ' + esc(s.title) : ''}">${g}</svg>`;
      ctx.minFs = Math.min(30, 30 * tz); size(ctx, W, H);
    },
    parts: '[data-cell], [data-q]',
    partLabel: (ctx, el) => { if (!el.dataset.cell) return 'A total: tap to show it'; const [r, c] = el.dataset.cell.split('_').map(Number); return name(ctx.s, r, c); },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-cell]'); return g ? 'c' + g.dataset.cell : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(c\d+_\d+|r\d+)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    compareWith(ctx, r, c) {
      const s = ctx.s;
      if (!fin(valAt(s, r, c))) { ctx.toast('Compare 2 cells with numbers'); return false; }
      if (!s.pick) { s.pick = [r, c]; s.cmp = null; ctx.toast('Now tap another cell to compare'); return; }
      if (s.pick[0] === r && s.pick[1] === c) { s.pick = null; return; }
      s.cmp = [s.pick, [r, c]]; s.pick = null; s.cmpOn = false; s.rev.diff = false;
      if (!cmp(s)) { s.cmp = null; ctx.toast('Compare 2 cells with numbers'); }
    },
    // a tap acts at once (no pop-up): a "?" shows (again: hides); with Compare on, a cell is compared; else it is picked
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'), g = el.closest && el.closest('[data-cell]');
      if (q && (!s.cmpOn || !g)) { const k = q.dataset.q; return ctx.act(() => { s.rev[k] = true; if (g) ctx.sel = { cell: g.dataset.cell }; }); }
      if (!g) return;
      const id = g.dataset.cell, [r, c] = id.split('_').map(Number);
      if (s.cmpOn) return ctx.act(() => this.compareWith(ctx, r, c));
      if (isQc(s, id) && ctx.shown('c' + id) && ctx.sel && ctx.sel.cell === id) return ctx.act(() => { s.rev['c' + id] = false; s.all = false; ctx.sel = { cell: id }; });
      ctx.sel = ctx.sel && ctx.sel.cell === id ? null : { cell: id }; ctx.draw();
    },
    mount(ctx) { W3.live(ctx, { grab: () => null, move: () => { } }); },
    cellC(ctx, r, c) { const s = ctx.s, G = this.geo(s); return P2S(ctx, G.x0 + (c + 1.5) * G.cw, G.y0 + (r + 1.5) * G.rh); },
    help: [
      { demo: 'tap', say: 'Tap a ? in the table to show the number.', show: ctx => { const s = ctx.s; let p = null; s.d.forEach((row, r) => row.forEach((v, c) => { if (!p && v === '?') p = [r, c]; })); return { tap: true, pts: [def.cellC(ctx, ...(p || [0, 0]))] }; } },
      { demo: 'tap', say: 'Tap a cell, then Hide (?) under the table to make it a missing number.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 0, 0)] }) },
      { demo: 'tap', say: 'Tap Compare, then tap 2 cells: How many more? goes under the table.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="cmp"]'), def.cellC(ctx, 0, 0), def.cellC(ctx, Math.min(1, ctx.s.rows.length - 1), 0)] }) },
      { demo: 'tap', say: 'The gear has Totals to add up the rows and columns.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Ask a question first ("How many more girls than boys swim?"), then compare the 2 cells: the answer goes under the table.',
      'Hide a number (tap the cell, then Hide) to turn the table into a missing-number problem.',
      'Totals (in the gear) add up each row and column.'],
    coach: [{ at: ctx => { const p = def.cellC(ctx, 0, 0); return p && { left: p[0] - 50, top: p[1] - 30, right: p[0] + 50, bottom: p[1] + 30, width: 100, height: 60 }; }, say: 'Tap a cell to pick it. Tap a ? to show it.', side: 'right' }, HELPBTN],
    cmp,
  };
  TK.define(def);
})();
