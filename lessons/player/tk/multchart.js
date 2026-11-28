/* Kit tool: multchart (Multiplication chart). Key and set-up keys as before: { k: 'multchart', upTo, col, row, hit: [row, col] }.
   As the old chart (player.js): upTo 1-20 (default 12); hit [r, c] lights the column c down to row r, the row r up to column c
   and rings the fact; col and row together are a hit; col alone (or row alone) lights that column (row).
   Read DOWN the columns (Tim's rule): a lit column gets an arrow down its side and the note reads its multiples.
   Gestures: tap a number or a heading -> bubble; drag down a column / along a row = light it; drag from the × corner to a
   number = show that fact (row × column). A hidden number shows "?" until it is tapped. Recolour any number, a whole
   column or row (the multiples pattern). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, int, NS, P2S, R2S, elC, HELPBTN, pt, size, svgPt } = TK.util;
  if (!document.getElementById('tk-css-multchart')) {
    const st = document.createElement('style'); st.id = 'tk-css-multchart';
    st.textContent = `.wyt .mc-c { fill: var(--grid-empty); stroke: var(--grid-line); stroke-width: 1.5; cursor: pointer; }
.wyt .mc-h { fill: var(--colT); stroke: var(--grid-line); stroke-width: 1.5; cursor: pointer; }
.wyt .mc-x { fill: var(--colH); stroke: var(--grid-line); stroke-width: 1.5; cursor: pointer; }
.wyt .mc-c.lit, .wyt .mc-h.lit { fill: var(--accent-soft); }
.wyt .mc-c.hit { fill: var(--accent); }
.wyt .mc-c.sel, .wyt .mc-h.sel { stroke: var(--accent); stroke-width: 4; }
.wyt .mc-t { fill: var(--ink); pointer-events: none; }
.wyt .mc-t.h { fill: var(--pail-edge); }
.wyt .mc-t.hit { fill: var(--accent-ink); }
.wyt .mc-t.dk { fill: #1f2a37; } .wyt .mc-t.lt { fill: #ffffff; }
.wyt .mc-ring { fill: none; stroke: var(--q); stroke-width: 5; pointer-events: none; }
.wyt .mc-edge { fill: none; stroke: var(--grid-edge); stroke-width: 3; pointer-events: none; }
.wyt .mc-arrow { stroke: var(--accent); stroke-width: 3.5; stroke-linecap: round; fill: none; pointer-events: none; }
.wyt .mc-head { fill: var(--accent); pointer-events: none; }`;
    document.head.appendChild(st);
  }
  const Z = N => N > 12 ? 50 : 64;                           // cell size
  const geo = s => { const z = Z(s.N), n = s.N + 1; return { z, W: n * z, H: n * z, X: c => c * z, Y: r => r * z }; };
  const dark = c => { const m = /^#?([0-9a-f]{6})$/i.exec(c || ''); if (!m) return true; const v = parseInt(m[1], 16), r = v >> 16, g = (v >> 8) & 255, b = v & 255; return 0.299 * r + 0.587 * g + 0.114 * b > 150; };
  const fact = s => s.hit ? s.hit.slice() : null;
  function setFact(s, r, c) {
    r = clamp(int(r, 0), 0, s.N); c = clamp(int(c, 0), 0, s.N);
    if (r && c) { s.hit = [r, c]; s.hc = 0; s.hr = 0; } else if (c) { s.hc = c; s.hr = 0; s.hit = null; } else if (r) { s.hr = r; s.hc = 0; s.hit = null; }
  }
  const curCol = s => s.hit ? s.hit[1] : s.hc;
  const curRow = s => s.hit ? s.hit[0] : s.hr;
  const cid = (r, c) => r + '_' + c;
  function colourLine(s, a, k, x) {        // a whole column (a = 'c') or row ('r') in one colour
    for (let j = 1; j <= s.N; j++) { const id = a === 'c' ? cid(j, k) : cid(k, j); if (x) s.col[id] = x; else delete s.col[id]; }
  }
  const lineCol = (s, a, k) => { const cs = []; for (let j = 1; j <= s.N; j++) cs.push(s.col[a === 'c' ? cid(j, k) : cid(k, j)] || null); return cs.every(x => x && x === cs[0]) ? cs[0] : null; };

  const def = {
    key: 'multchart', title: 'Multiplication chart', short: 'Times chart', icon: '✖️', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-mult',
    winW: (ctx, AW) => Math.min(780, AW * 0.5),
    init(cfg) {
      const c = cfg && typeof cfg.k === 'string' ? cfg : (Object.keys(cfg || {}).length ? cfg : null);
      const s = { N: c ? clamp(int(c.upTo, 12), 1, 20) : 12, hc: 0, hr: 0, hit: null, hid: {}, rev: { r: true, c: true } };
      if (c) {
        const hit = [].concat(c.hit == null ? [] : c.hit).map(x => int(x, NaN)).filter(Number.isFinite);
        const col = int(c.col, 0), row = int(c.row, 0);
        // a set-up beyond the chart (16 × 10 on a 12 chart): the chart grows to show it (up to 20)
        const big = Math.max(hit[0] || 0, hit[1] || 0, col, row);
        if (big > s.N && big <= 20 && c.upTo == null) s.N = big;
        if (hit.length >= 2) setFact(s, hit[0], hit[1]);
        else if (col && row) setFact(s, row, col);
        else { if (col) s.hc = clamp(col, 1, s.N); if (row) s.hr = clamp(row, 1, s.N); }
      }
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hid = s.hid || {}; },
    read(ctx) {
      const s = ctx.s, r = curRow(s), c = curCol(s);
      return [{ k: 'r', label: 'Row', val: r ? String(r) : '–' }, { k: 'c', label: 'Column', val: c ? String(c) : '–' },
        { k: 'p', label: r && c ? `${r} × ${c}` : 'Product', val: r && c ? String(r * c) : '–', big: true }];
    },
    edit: {
      r: ctx => ({ title: `Which row? (1 to 20)`, value: curRow(ctx.s) || '', ok: v => { const s = ctx.s; if (!(v >= 1 && v <= 20) || !Number.isInteger(v)) return false; if (v > s.N) s.N = v; setFact(s, v, curCol(s)); } }),
      c: ctx => ({ title: `Which column? (1 to 20)`, value: curCol(ctx.s) || '', ok: v => { const s = ctx.s; if (!(v >= 1 && v <= 20) || !Number.isInteger(v)) return false; if (v > s.N) s.N = v; setFact(s, curRow(s), v); } }),
      p: ctx => ({ title: curCol(ctx.s) ? `Find a number in the ${curCol(ctx.s)} column` : 'Find a number on the chart', value: '', bad: 'That number is not in this column',
        ok: v => {
          const s = ctx.s, c = curCol(s), cs = c ? [c] : Array.from({ length: s.N }, (_, i) => i + 1);
          for (const k of cs) if (v > 0 && v % k === 0 && v / k <= s.N) { setFact(s, v / k, k); return; }
          return false;
        } }),
    },
    extras(ctx) {
      const s = ctx.s, opts = [10, 12].concat([10, 12].includes(s.N) ? [] : [s.N]).sort((a, b) => a - b);
      return `<div class="wy-seg" role="group" aria-label="Chart up to">` + opts.map(n => `<button type="button" data-up="${n}" aria-pressed="${s.N === n}" title="Up to ${n} × ${n}" aria-label="Up to ${n}"><span class="lg">Up to ${n}</span><span class="sh">${n}</span></button>`).join('') + '</div>';
    },
    headClick(ctx, b) {
      if (!b.dataset.up || +b.dataset.up === ctx.s.N) return;
      ctx.act(() => { const s = ctx.s, N = +b.dataset.up; s.N = N; if (s.hit && (s.hit[0] > N || s.hit[1] > N)) s.hit = null; if (s.hc > N) s.hc = 0; if (s.hr > N) s.hr = 0;
        Object.keys(s.col).concat(Object.keys(s.hid)).forEach(id => { const [r, c] = id.split('_').map(Number); if (r > N || c > N) { delete s.col[id]; delete s.hid[id]; } }); });
    },
    note(ctx) {
      const s = ctx.s, c = curCol(s); if (!c) return s.hr ? `Row ${s.hr}: ${Array.from({ length: Math.min(5, s.N) }, (_, i) => s.hr * (i + 1)).join(', ')} …` : 'Tap a top number to read down its column.';
      const r = s.hit ? s.hit[0] : Math.min(5, s.N), seq = Array.from({ length: r }, (_, i) => c * (i + 1));
      return `Read down the <b>${c}</b> column: ${seq.map((x, i) => (s.hit && i === r - 1 && !ctx.shown('p')) ? '?' : x).join(', ')}${s.hit ? '' : ' …'}`;
    },
    summary: ctx => { const s = ctx.s; return { upTo: s.N, column: curCol(s), row: curRow(s), hit: s.hit, hidden: Object.keys(s.hid).length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // numbers as big as a cell holds (3 digits too), growing with A− / A+; the kit keeps them readable (minFs)
      const { s, v } = ctx, G = geo(s), z = G.z, tz = ctx.z || 1, fs = Math.min(z * 0.6, z * 0.5 * tz), f3 = Math.min(z * 0.52, fs), sel = ctx.sel, f = fact(s);
      const lit = (r, c) => f ? ((c === f[1] && r <= f[0]) || (r === f[0] && c <= f[1])) : (s.hc && c === s.hc) || (s.hr && r === s.hr);
      let g = `<rect class="mc-x" data-r="0" data-c="0" x="0" y="0" width="${z}" height="${z}"/>` + `<text class="mc-t h" x="${z / 2}" y="${z / 2 + 1}" font-size="${fs + 4}" text-anchor="middle" dominant-baseline="central">×</text>`;
      for (let k = 1; k <= s.N; k++) {
        const hc = (f && f[1] === k) || s.hc === k, hr = (f && f[0] === k) || s.hr === k;
        g += `<rect class="mc-h${hc ? ' lit' : ''}${sel === cid(0, k) ? ' sel' : ''}" data-r="0" data-c="${k}" x="${G.X(k)}" y="0" width="${z}" height="${z}"/><text class="mc-t h" x="${G.X(k) + z / 2}" y="${z / 2 + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central">${k}</text>`;
        g += `<rect class="mc-h${hr ? ' lit' : ''}${sel === cid(k, 0) ? ' sel' : ''}" data-r="${k}" data-c="0" x="0" y="${G.Y(k)}" width="${z}" height="${z}"/><text class="mc-t h" x="${z / 2}" y="${G.Y(k) + z / 2 + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central">${k}</text>`;
      }
      for (let r = 1; r <= s.N; r++) for (let c = 1; c <= s.N; c++) {
        const id = cid(r, c), col = s.col[id], hit = f && f[0] === r && f[1] === c, hid = s.hid[id] && !s.all, x = G.X(c), y = G.Y(r);
        const cls = 'mc-c' + (hit ? ' hit' : lit(r, c) ? ' lit' : '') + (sel === id ? ' sel' : '');
        g += `<rect class="${cls}${hid ? ' qbox' : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${z}" height="${z}"${col && !hid ? ` style="fill:${esc(col)}"` : ''}/>`;
        const tc = hid ? 'qtxt' : col ? 'mc-t ' + (dark(col) ? 'dk' : 'lt') : hit ? 'mc-t hit' : 'mc-t';
        const txt = hid || (hit && !ctx.shown('p')) ? '?' : String(r * c);
        g += `<text class="${tc}" x="${x + z / 2}" y="${y + z / 2 + 1}" font-size="${String(r * c).length > 2 ? f3 : fs}" font-weight="${hit ? 700 : 400}" text-anchor="middle" dominant-baseline="central">${txt}</text>`;
      }
      g += `<rect class="mc-edge" x="0" y="0" width="${G.H}" height="${G.H}"/><line class="mc-edge" x1="${z}" y1="0" x2="${z}" y2="${G.H}"/><line class="mc-edge" x1="0" y1="${z}" x2="${G.H}" y2="${z}"/>`;
      if (f) g += `<rect class="mc-ring" x="${G.X(f[1]) + 3}" y="${G.Y(f[0]) + 3}" width="${z - 6}" height="${z - 6}" rx="8"/>`;
      // read down: an arrow beside the lit column, its tip exactly at the end of the line (pointing down)
      const c = curCol(s);
      if (c) {
        const ax = G.X(c) + z - 8, y1 = z + 8, y2 = f ? G.Y(f[0]) - 3 : G.H - 5, hh = 14, hw = 6.5;
        if (y2 - y1 > hh + 8)
        g += `<g class="mc-down" data-x="${ax}" data-y1="${y1}" data-y2="${y2}"><line class="mc-arrow" x1="${ax}" y1="${y1}" x2="${ax}" y2="${y2 - hh + 2}"/>` +
          `<path class="mc-head" d="M${ax - hw} ${y2 - hh} L${ax + hw} ${y2 - hh} L${ax} ${y2} Z"/></g>`;
      }
      v.box.innerHTML = `<svg viewBox="-6 -6 ${G.W + 12} ${G.H + 12}" xmlns="${NS}" role="img" aria-label="Multiplication chart up to ${s.N}">${g}</svg>`;
      ctx.minFs = s.N >= 10 ? f3 : fs; size(ctx, G.W + 12, G.H + 12);
    },
    parts: '[data-r]', partLabel: (ctx, el) => { const r = +el.dataset.r, c = +el.dataset.c; return !r && !c ? 'Times sign' : !r ? `Column ${c}` : !c ? `Row ${r}` : `${r} × ${c}`; },
    part: (ctx, el) => { const u = el.closest && el.closest('.wyt [data-r]'); return u && (+u.dataset.r || +u.dataset.c) ? 'm' + cid(+u.dataset.r, +u.dataset.c) : null; },
    getCol(ctx, id) { const [r, c] = id.slice(1).split('_').map(Number); return !r ? lineCol(ctx.s, 'c', c) : !c ? lineCol(ctx.s, 'r', r) : ctx.s.col[cid(r, c)] || null; },
    setCol(ctx, id, x) { const s = ctx.s, [r, c] = id.slice(1).split('_').map(Number); if (!r) colourLine(s, 'c', c, x); else if (!c) colourLine(s, 'r', r, x); else if (x) s.col[cid(r, c)] = x; else delete s.col[cid(r, c)]; },
    hideLine(s, a, k, on) { for (let j = 1; j <= s.N; j++) { const id = a === 'c' ? cid(j, k) : cid(k, j); if (on) s.hid[id] = 1; else delete s.hid[id]; } },
    lineHidden(s, a, k) { for (let j = 1; j <= s.N; j++) if (!s.hid[a === 'c' ? cid(j, k) : cid(k, j)]) return false; return true; },
    acts(ctx, r, c) {
      const s = ctx.s, id = cid(r, c); ctx.sel = id;
      if (!r && !c) return { title: 'The chart', acts: [
        { id: 'clr', ic: 'reset', label: 'Clear the highlights', hint: 'The colours stay', pri: true, close: true, dis: !s.hit && !s.hc && !s.hr, why: 'Nothing is lit up yet', run: () => { s.hit = null; s.hc = s.hr = 0; } },
        { id: 'fact', ic: 'tap', label: 'Show a fact', hint: 'Drag from × to a number', dis: true, why: 'Drag from × to a number to show its fact' }] };
      if (!r || !c) {
        const a = r ? 'r' : 'c', k = r || c, w = a === 'c' ? 'column' : 'row', hidden = this.lineHidden(s, a, k);
        return { title: `${w[0].toUpperCase() + w.slice(1)} ${k}`, acts: [
          { id: 'hl', ic: 'fill', label: `Highlight this ${w}`, hint: a === 'c' ? 'Or drag down the column' : 'Or drag along the row', pri: true, close: true, run: () => { s.hit = null; if (a === 'c') { s.hc = k; s.hr = 0; } else { s.hr = k; s.hc = 0; } } },
          { id: 'hide', ic: hidden ? 'eye' : 'eyeoff', label: hidden ? `Show the ${w}` : `Hide the ${w}`, hint: hidden ? 'Every ? shows its number' : 'Its numbers show ? until tapped', close: true, run: () => this.hideLine(s, a, k, !hidden) },
          { id: 'col', ic: 'palette', label: `Colour the ${w}`, hint: 'Shows the pattern of multiples', colour: { get: () => lineCol(s, a, k), set: x => colourLine(s, a, k, x) } }] };
      }
      const on = s.hit && s.hit[0] === r && s.hit[1] === c;
      return { title: `${r} × ${c}`, acts: [
        { id: 'fact', ic: 'tap', label: `Show the fact ${r} × ${c}`, hint: 'Or drag from × to this number', pri: true, close: true, dis: on, why: 'This fact is already shown', run: () => setFact(s, r, c) },
        { id: 'colm', ic: 'next', label: 'Show its column', hint: 'Or drag down the column', close: true, run: () => { s.hit = null; s.hc = c; s.hr = 0; } },
        { id: 'hide', ic: 'eyeoff', label: 'Hide this number', hint: 'It shows ? until someone taps it', close: true, run: () => { s.hid[id] = 1; } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour the multiples to see a pattern', colour: { get: () => s.col[id] || null, set: x => { if (x) s.col[id] = x; else delete s.col[id]; } } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const u = el.closest && el.closest('[data-r]'); if (!u) return;
      const r = +u.dataset.r, c = +u.dataset.c, s = ctx.s;
      if (r && c && s.hid[cid(r, c)] && !s.all) { ctx.act(() => { delete s.hid[cid(r, c)]; }); return ctx.toast(`${r} × ${c} = ${r * c}`); }
      ctx.sel = cid(r, c); ctx.draw(); ctx.bubble(at, () => this.acts(ctx, r, c));
    },
    cellAt(ctx, e) { const s = ctx.s, G = geo(s), p = svgPt(ctx.svg(), e), r = Math.floor(p[1] / G.z), c = Math.floor(p[0] / G.z); return r >= 0 && c >= 0 && r <= s.N && c <= s.N ? [r, c] : null; },
    mount(ctx) {
      const { v } = ctx; let g = null;
      v.box.addEventListener('pointerdown', e => { const u = e.target.closest('[data-r]'); if (!u || e.button || !ctx.svg()) return; g = { r: +u.dataset.r, c: +u.dataset.c, x: e.clientX, y: e.clientY, el: u, mode: null }; v.box.setPointerCapture(e.pointerId); });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const s = ctx.s;
        if (!g.mode) {
          const dx = e.clientX - g.x, dy = e.clientY - g.y; if (Math.hypot(dx, dy) < 14) return;
          TK.closePops(); ctx.save();
          g.mode = (!g.r && !g.c) ? 'fact' : Math.abs(dy) >= Math.abs(dx) ? 'col' : 'row';
        }
        const at = this.cellAt(ctx, e); if (!at) return;
        if (g.mode === 'fact') { if (at[0] && at[1]) setFact(s, at[0], at[1]); }
        else if (g.mode === 'col') { if (g.c) { s.hit = null; s.hc = g.c; s.hr = 0; } }
        else if (g.r) { s.hit = null; s.hr = g.r; s.hc = 0; }
        ctx.draw();
      });
      const end = e => { if (!g) return; const G0 = g; g = null; if (!G0.mode && e.type === 'pointerup') this.tap(ctx, G0.el, pt(e)); };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', () => { g = null; });
    },
    cellC(ctx, r, c) { const G = geo(ctx.s); return P2S(ctx, G.X(c) + G.z / 2, G.Y(r) + G.z / 2); },
    help: [
      { demo: 'tap', say: 'Tap a number. A bubble shows its fact and what you can do.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(3, ctx.s.N), Math.min(4, ctx.s.N))] }) },
      { demo: 'drag', say: 'Drag down a column to light it. Read down: 6, 12, 18 …', show: ctx => { const c = Math.min(6, ctx.s.N); return { pts: [def.cellC(ctx, 0, c), def.cellC(ctx, Math.ceil(ctx.s.N / 2), c), def.cellC(ctx, ctx.s.N, c)] }; } },
      { demo: 'drag', say: 'Drag from the × corner to a number to see row × column.', show: ctx => ({ pts: [def.cellC(ctx, 0, 0), def.cellC(ctx, 2, 3), def.cellC(ctx, Math.min(4, ctx.s.N), Math.min(6, ctx.s.N))] }) },
      { demo: 'colour', say: 'Tap a top number, then Colour the column to see the multiples.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 0, Math.min(5, ctx.s.N))] }) },
      { demo: 'field', say: 'Tap the ? to see the answer. Tap a value to type a new one.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="p"]')] }) },
    ],
    tips: ['Read down the columns: the top number is the table, the row number is how many times.',
      'Hide a column (tap its top number) and ask students to say the multiples before tapping each ?.',
      'Colour the multiples of 2 and of 4 in two colours: every multiple of 4 is also a multiple of 2.',
      'Drag from × to a number to show a fact as row × column; the header gives the product (? until shown).'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), c = Math.min(4, ctx.s.N); return R2S(ctx, G.X(c), G.Y(Math.min(3, ctx.s.N)), G.z, G.z); }, say: 'Tap a number to see its fact.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s), c = Math.min(6, ctx.s.N); return R2S(ctx, G.X(c), 0, G.z, G.H); }, say: 'Drag down a column to read its multiples.', side: 'right' },
      HELPBTN],
    geo, setFact,
  };
  TK.define(def);
})();
