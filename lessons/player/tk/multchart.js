/* Kit tool: multchart (Multiplication chart). Key and set-up keys as before: { k: 'multchart', upTo, col, row, hit: [row, col] }.
   As the old chart (player.js): upTo 1-20 (default 12); hit [r, c] lights the column c down to row r, the row r up to column c
   and rings the fact; col and row together are a hit; col alone (or row alone) lights that column (row).
   Read DOWN the columns (Tim's rule): a lit column gets an arrow down its side and the note reads its multiples.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a number = show its fact (row × column; the
   product is a "?" until tapped again); tap a top number = light its column, a side number = its row; tap × = clear; drag
   down a column / along a row = light it; drag from × to a number = that fact. The chart keeps the room: behind the gear,
   Row − / +, Column − / +, Up to 10 | 12, Hide this column, Clear. Show steps: read down the column to the fact. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, int, NS, P2S, R2S, elC, HELPBTN, pt, size, svgPt } = TK.util;
  if (!document.getElementById('tk-css-multchart')) {
    const st = document.createElement('style'); st.id = 'tk-css-multchart';
    st.textContent = `.wyt .mc-c, .wyt .mc-h { stroke: #1f2a37; stroke-width: 2.5; cursor: pointer; }
.wyt .mc-c { fill: #ffffff; } .wyt .mc-h { fill: #1f2a37; }
.wyt .mc-x { fill: #ffffff; stroke: #1f2a37; stroke-width: 2.5; cursor: pointer; }
.wyt .mc-c.hit { fill: #1857b8; }
.wyt .mc-c.ask { fill: #ffffff; } .wyt .mc-t.dk { fill: #111827; }
.wyt .mc-c.sel, .wyt .mc-h.sel { stroke: var(--accent); stroke-width: 5; }
.wyt .mc-t { fill: #111827; font-weight: 700; pointer-events: none; }
.wyt .mc-t.dim { fill: #4b5563; }
.wyt .mc-t.h, .wyt .mc-t.hit, .wyt .mc-t.lt { fill: #ffffff; }
.wyt .mc-t.x { fill: #1f2a37; }
.wyt .mc-t.ask { fill: #1857b8; }
.wyt .mc-line { fill: none; stroke: #111827; stroke-width: 7; pointer-events: none; }
.wyt .mc-ring { fill: none; stroke: #1857b8; stroke-width: 7; pointer-events: none; }
.wyt .mc-edge { fill: none; stroke: #111827; stroke-width: 4; pointer-events: none; }`;
    document.head.appendChild(st);
  }
  const Z = N => N > 12 ? 50 : 64;                           // cell size
  // the cells take the room's shape (Tim, 4 Dec: the picture fills the tool area): z tall and zw wide, zw from the room's
  // width over its height (s._ar, kept out of the state's JSON; 1 until the room is known)
  // GAP: the white strip between the factors (top and side) and the products (Tim's picture, 22 Dec)
  const GAP = 10;
  const geo = s => { const z = Z(s.N), n = s.N + 1, zw = Math.round(z * (s._ar || 1)); return { z, zh: z, zw, W: n * zw + GAP, H: n * z + GAP, X: c => c * zw + (c ? GAP : 0), Y: r => r * z + (r ? GAP : 0) }; };
  const dark = c => { const m = /^#?([0-9a-f]{6})$/i.exec(c || ''); if (!m) return true; const v = parseInt(m[1], 16), r = v >> 16, g = (v >> 8) & 255, b = v & 255; return 0.299 * r + 0.587 * g + 0.114 * b > 150; };
  const fact = s => s.hit ? s.hit.slice() : null;
  function setFact(s, r, c) {
    r = clamp(int(r, 0), 0, s.N); c = clamp(int(c, 0), 0, s.N);
    if (r && c) { s.hit = [r, c]; s.hc = 0; s.hr = 0; } else if (c) { s.hc = c; s.hr = 0; s.hit = null; } else if (r) { s.hr = r; s.hc = 0; s.hit = null; }
  }
  const curCol = s => s.hit ? s.hit[1] : s.hc;
  // Tim's picture (22 Dec): a solid colour for each times table. A product takes the colour of its LARGER factor, so table k is
  // an L: along row k to k × k, then up column k. The factors on top and side carry the same colour, dark, with white numbers.
  // Every cell colour is at least 6.5:1 with the dark numbers and every factor colour at least 5:1 with white.
  const CELL = ['#8f9cf0', '#b79be6', '#ff86bd', '#e07fc4', '#ffd3a0', '#ffa25c', '#86cf57', '#22b35f', '#45cbc2', '#22bdf7', '#ff8433', '#f5c630'];
  const HEAD = ['#3f3aa0', '#6a2f98', '#cf1470', '#b81d55', '#8a5f1f', '#b84a00', '#3f7d1f', '#04381b', '#007a6e', '#0067a8', '#c73200', '#9a6200'];
  const tableFill = k => CELL[(k - 1) % 12], headFill = k => HEAD[(k - 1) % 12];
  // while a row or column is lit the rest of the chart goes pale, so the lit cells stand out in their own strong colour
  const pale = h => { const v = parseInt(h.slice(1), 16), m = x => Math.round(x + (255 - x) * 0.74); return `rgb(${m(v >> 16)},${m((v >> 8) & 255)},${m(v & 255)})`; };
  const curRow = s => s.hit ? s.hit[0] : s.hr;
  const cid = (r, c) => r + '_' + c;
  function colourLine(s, a, k, x) {        // a whole column (a = 'c') or row ('r') in one colour
    for (let j = 1; j <= s.N; j++) { const id = a === 'c' ? cid(j, k) : cid(k, j); if (x) s.col[id] = x; else delete s.col[id]; }
  }
  const lineCol = (s, a, k) => { const cs = []; for (let j = 1; j <= s.N; j++) cs.push(s.col[a === 'c' ? cid(j, k) : cid(k, j)] || null); return cs.every(x => x && x === cs[0]) ? cs[0] : null; };

  const def = {
    key: 'multchart', title: 'Multiplication chart', icon: '✖️', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-mult', fluid: 'both',
    winW: (ctx, AW) => Math.min(780, AW * 0.5),
    init(cfg) {
      const c = cfg && typeof cfg.k === 'string' ? cfg : (Object.keys(cfg || {}).length ? cfg : null);
      const s = { N: c ? clamp(int(c.upTo, 12), 1, 20) : 12, hc: 0, hr: 0, hit: null, hid: {}, rev: { r: true, c: true } };   // p (the fact's product) is a "?" until tapped
      if (c) {
        const hit = [].concat(c.hit == null ? [] : c.hit).map(x => int(x, NaN)).filter(Number.isFinite);
        const col = int(c.col, 0), row = int(c.row, 0);
        if (hit.length >= 2) setFact(s, hit[0], hit[1]);
        else if (col && row) setFact(s, row, col);
        else { if (col) s.hc = clamp(col, 1, s.N); if (row) s.hr = clamp(row, 1, s.N); }
      }
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hid = s.hid || {}; },
    // no readings row (the chart keeps its height): the fact's product is the ringed "?" on the chart, and the note reads it
    read: () => [],
    upTo(s, N) { s.N = N; if (s.hit && (s.hit[0] > N || s.hit[1] > N)) s.hit = null; if (s.hc > N) s.hc = 0; if (s.hr > N) s.hr = 0;
      Object.keys(s.col).concat(Object.keys(s.hid)).forEach(id => { const [r, c] = id.split('_').map(Number); if (r > N || c > N) { delete s.col[id]; delete s.hid[id]; } }); },
    controls(ctx) {
      const s = ctx.s, r = curRow(s), c = curCol(s), opts = [10, 12].concat([10, 12].includes(s.N) ? [] : [s.N]).sort((a, b) => a - b);
      const mv = (rr, cc) => { setFact(s, clamp(rr, 0, s.N), clamp(cc, 0, s.N)); };
      return [
        { t: 'step', k: 'r', label: 'Row', val: r, html: r ? String(r) : '–', min: 0, max: s.N, opt: true, inc: () => mv(r + 1, c), dec: () => { if (r <= 1) { s.hit = null; s.hr = 0; if (c) s.hc = c; return; } mv(r - 1, c); } },
        { t: 'step', k: 'c', label: 'Column', val: c, html: c ? String(c) : '–', min: 0, max: s.N, opt: true, inc: () => mv(r, c + 1), dec: () => { if (c <= 1) { s.hit = null; s.hc = 0; if (r) s.hr = r; return; } mv(r, c - 1); } },
        { t: 'seg', k: 'up', label: 'Chart up to', val: s.N, opt: true, opts: opts.map(n => [n, 'Up to ' + n]), pick: v => this.upTo(s, +v) },
        { t: 'btn', k: 'hide', label: c && this.lineHidden(s, 'c', c) ? `Show the ${c} column` : c ? `Hide the ${c} column` : 'Hide a column', ic: 'eyeoff', opt: true, dis: !c, why: 'Light a column first (tap its top number)', run: () => this.hideLine(s, 'c', c, !this.lineHidden(s, 'c', c)) },
        { t: 'btn', k: 'plain', label: s.plain ? 'Colors on' : 'Plain chart (no colors)', ic: 'palette', opt: true, run: () => { s.plain = !s.plain; } },
        { t: 'btn', k: 'clr', label: 'Clear the highlights', ic: 'reset', opt: true, dis: !s.hit && !s.hc && !s.hr, why: 'Nothing is lit up yet', run: () => { s.hit = null; s.hc = s.hr = 0; } },
      ];
    },
    // what the model shows (tools_touch_test): the fact's row and column, and its product once shown
    shows(ctx) { const s = ctx.s, r = curRow(s), c = curCol(s), out = []; if (r) out.push(String(r)); if (c) out.push(String(c)); if (r && c && ctx.shown('p')) out.push(String(r * c)); return out; },
    // Show steps: read down the column to the fact, one number at a time (lit), with the count so far
    steps(ctx) {
      const s = ctx.s; if (!s.hit) return [];
      const [r, c] = s.hit, per = Math.max(1, Math.ceil(r / 10)), out = [];
      for (let p = 0; p < r; p += per) {
        const v = Math.min(r, p + per), hi = [];
        for (let k = p + 1; k <= v; k++) hi.push(`.mc-c[data-r="${k}"][data-c="${c}"]`);
        let say = p ? `${p * c} + ${(v - p) * c} = ${v * c}` : v === 1 ? `1 × ${c} = ${c}` : `${v} × ${c} = ${v * c}`;
        if (v === r) say += `. ${r} × ${c} = ${r * c}`;
        if (!p && v === r) say = `${r} × ${c} = ${r * c}`;
        out.push({ say, hi, run: v === r ? X => { X.rev.p = true; } : null });
      }
      return out;
    },
    // Show me: the plan is worked out in tk/chartplan.js (facts, missing factors, division, remainders, tens, multiples, common
    // multiples, factor pairs, squares, equal fractions), checked against the problem's answer
    demo: (ctx, P) => ctx.start && window.AwsajChart ? window.AwsajChart.times(JSON.parse(ctx.start), P) : null,
    // the chart is big enough for the sum's numbers (7 × 11 on a 10 chart: up to 12)
    fromSum(c, ex) {
      const big = ex.op === '*' ? Math.max(ex.a || 0, ex.b || 0) : ex.op === '/' ? Math.max(ex.b || 0, (ex.a && ex.b) ? ex.a / ex.b : 0) : 0;
      if (!Number.isInteger(big) || big <= int(c.upTo, 12) || big > 20) return null;
      return Object.assign({}, c, { upTo: big <= 12 ? 12 : big });
    },
    note(ctx) {
      const s = ctx.s, c = curCol(s); if (ctx.mode === 'show') return '';   // the step card says it
      if (!c) return s.hr ? `Row ${s.hr}: ${Array.from({ length: Math.min(5, s.N) }, (_, i) => s.hr * (i + 1)).join(', ')} …` : 'Tap a top number to read down its column.';
      const r = s.hit ? s.hit[0] : Math.min(5, s.N), seq = Array.from({ length: r }, (_, i) => c * (i + 1));
      return `Read down the <b>${c}</b> column: ${seq.map((x, i) => (s.hit && i === r - 1 && !ctx.shown('p')) ? '?' : x).join(', ')}${s.hit ? '' : ' …'}`;
    },
    summary: ctx => { const s = ctx.s; return { upTo: s.N, column: curCol(s), row: curRow(s), hit: s.hit, hidden: Object.keys(s.hid).length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const s0 = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, n0 = s0.N + 1, z0 = Z(s0.N), E0 = GAP + 12;
      Object.defineProperty(s0, '_ar', { value: rm.w > 40 && rm.h > 40 ? clamp(((rm.w / rm.h) * (n0 * z0 + E0) - E0) / (n0 * z0), 0.8, 1.7) : 1, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, G = geo(s), z = G.z, zw = G.zw, sel = ctx.sel, f = fact(s), N = s.N;
      // the numbers fill more of each cell (half of it, 3 digits as wide as fits) and grow with A+: the chart always fits its
      // room (no scroll at A+ x2, item 18), so the cells stay the same and the writing in them grows (tool audit, small text)
      const zm = Math.min(z, zw), fs = Math.round(Math.min(zm * 0.6, zm * 0.54 * Math.max(1, ctx.z || 1))), fs3 = Math.round(Math.min(fs, (zw - 8) / 1.75));
      const segs = s.seg || [], mk = s.mk || {}, any = !!(f || s.hc || s.hr || segs.length || Object.keys(mk).length);
      const lit = (r, c) => (f ? (c === f[1] && r <= f[0]) || (r === f[0] && c <= f[1]) : (s.hc && c === s.hc) || (s.hr && r === s.hr)) ||
        segs.some(g => g.c ? c === g.c && r <= (g.to || N) : r === g.r && c <= (g.to || N));
      const litH = (r, c) => c ? (f && f[1] === c) || s.hc === c || segs.some(g => g.c === c) : (f && f[0] === r) || s.hr === r || segs.some(g => g.r === r);
      const txt = (x, y, size, cls, t) => `<text class="mc-t ${cls}" x="${x}" y="${y}" font-size="${size}" text-anchor="middle" dominant-baseline="central">${t}</text>`;
      let g = `<g data-id="x"><rect class="mc-x" data-r="0" data-c="0" x="0" y="0" width="${zw}" height="${z}"/>${txt(zw / 2, z / 2 + 1, fs + 6, 'x', '×')}</g>`;
      const head = (r, c) => { const k = r || c, x = G.X(c), y = G.Y(r), on = !any || litH(r, c), m = mk[cid(r, c)], base = m === 'a' ? '#1857b8' : s.plain ? '#1f2a37' : headFill(k);
        g += `<g data-id="h${cid(r, c)}"><rect class="mc-h${any && litH(r, c) ? ' lit' : ''}${sel === cid(r, c) ? ' sel' : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${zw}" height="${z}" style="fill:${base}${on ? '' : ';fill-opacity:.72'}"/>${txt(x + zw / 2, y + z / 2 + 1, fs, 'h', k)}</g>`; };
      for (let k = 1; k <= N; k++) { head(0, k); head(k, 0); }
      for (let r = 1; r <= N; r++) for (let c = 1; c <= N; c++) {
        const id = cid(r, c), col = s.col[id], hit = f && f[0] === r && f[1] === c, hid = s.hid[id] && !s.all, x = G.X(c), y = G.Y(r), L = lit(r, c), m = mk[id];
        const ask = !hid && ((hit && !ctx.shown('p')) || m === 'q'), ans = !hid && !ask && (hit || m === 'a');
        const base = s.plain ? '#ffffff' : tableFill(Math.max(r, c));
        const fill = hid || ask || ans ? null : m === 't' ? '#ffe45c' : col ? esc(col) : !any ? base : L ? (s.plain ? '#cfe2fb' : base) : s.plain ? base : pale(base);
        g += `<g data-id="c${id}"><rect class="mc-c${ans ? ' hit' : ask ? ' ask' : L ? ' lit' : ''}${sel === id ? ' sel' : ''}${hid ? ' qbox' : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${zw}" height="${z}"${fill ? ` style="fill:${fill}"` : ''}/>`;
        const tc = hid ? 'qtxt' : ask ? 'ask' : ans ? 'hit' : col ? (dark(col) ? 'dk' : 'lt') : any && !L ? 'dim' : '';
        g += txt(x + zw / 2, y + z / 2 + 1, String(r * c).length > 2 ? fs3 : fs, tc, hid || ask ? '?' : r * c) + '</g>';
      }
      g += `<rect class="mc-edge" x="${G.X(1)}" y="${G.Y(1)}" width="${N * zw}" height="${N * z}"/>`;
      // a strong frame round each lit column (from its top number down) and row (from its side number across)
      const box = (id, x, y, w, h) => `<rect class="mc-line" data-id="${id}" x="${x}" y="${y}" width="${w}" height="${h}" rx="5"/>`;
      const cols = [], rows = [];
      if (f) { cols.push([f[1], f[0]]); rows.push([f[0], f[1]]); } else { if (s.hc) cols.push([s.hc, N]); if (s.hr) rows.push([s.hr, N]); }
      segs.forEach(q => { if (q.c) cols.push([q.c, q.to || N]); else rows.push([q.r, q.to || N]); });
      cols.forEach(([c, to]) => { g += box('lc' + c, G.X(c), 0, zw, G.Y(to) + z); });
      rows.forEach(([r, to]) => { g += box('lr' + r, 0, G.Y(r), G.X(to) + zw, z); });
      if (f) g += `<rect class="mc-ring" data-id="ring" x="${G.X(f[1])}" y="${G.Y(f[0])}" width="${zw}" height="${z}" rx="5"/>`;
      v.box.innerHTML = `<svg viewBox="-6 -6 ${G.W + 12} ${G.H + 12}" xmlns="${NS}" role="img" aria-label="Multiplication chart up to ${N}">${g}</svg>`;
      size(ctx, G.W + 12, G.H + 12);
    },
    parts: '[data-r]', partLabel: (ctx, el) => { const r = +el.dataset.r, c = +el.dataset.c; return !r && !c ? 'Times sign' : !r ? `Column ${c}` : !c ? `Row ${r}` : `${r} × ${c}`; },
    part: (ctx, el) => { const u = el.closest && el.closest('.wyt [data-r]'); return u && (+u.dataset.r || +u.dataset.c) ? 'm' + cid(+u.dataset.r, +u.dataset.c) : null; },
    getCol(ctx, id) { const [r, c] = id.slice(1).split('_').map(Number); return !r ? lineCol(ctx.s, 'c', c) : !c ? lineCol(ctx.s, 'r', r) : ctx.s.col[cid(r, c)] || null; },
    setCol(ctx, id, x) { const s = ctx.s, [r, c] = id.slice(1).split('_').map(Number); if (!r) colourLine(s, 'c', c, x); else if (!c) colourLine(s, 'r', r, x); else if (x) s.col[cid(r, c)] = x; else delete s.col[cid(r, c)]; },
    hideLine(s, a, k, on) { for (let j = 1; j <= s.N; j++) { const id = a === 'c' ? cid(j, k) : cid(k, j); if (on) s.hid[id] = 1; else delete s.hid[id]; } },
    lineHidden(s, a, k) { for (let j = 1; j <= s.N; j++) if (!s.hid[a === 'c' ? cid(j, k) : cid(k, j)]) return false; return true; },
    // a tap acts at once (no pop-up)
    tap(ctx, el) {
      TK.closePops(); const u = el.closest && el.closest('[data-r]'); if (!u) return;
      const r = +u.dataset.r, c = +u.dataset.c, s = ctx.s;
      if (r && c && s.hid[cid(r, c)] && !s.all) { ctx.act(() => { delete s.hid[cid(r, c)]; }); return ctx.toast(`${r} × ${c} = ${r * c}`); }
      if (!r && !c) return ctx.act(() => { if (!s.hit && !s.hc && !s.hr) return false; s.hit = null; s.hc = s.hr = 0; });
      if (!r) return ctx.act(() => { s.hit = null; s.hc = c; s.hr = 0; });
      if (!c) return ctx.act(() => { s.hit = null; s.hr = r; s.hc = 0; });
      if (s.hit && s.hit[0] === r && s.hit[1] === c) return ctx.act(() => { const on = ctx.shown('p'); s.rev.p = !on; if (on) s.all = false; });
      ctx.act(() => { setFact(s, r, c); s.rev.p = false; });
    },
    cellAt(ctx, e) { const s = ctx.s, G = geo(s), p = svgPt(ctx.svg(), e), at = (q, z) => q < z ? Math.floor(q / z) : Math.max(1, Math.floor((q - GAP) / z)), r = at(p[1], G.z), c = at(p[0], G.zw); return r >= 0 && c >= 0 && r <= s.N && c <= s.N ? [r, c] : null; },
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
    cellC(ctx, r, c) { const G = geo(ctx.s); return P2S(ctx, G.X(c) + G.zw / 2, G.Y(r) + G.z / 2); },
    help: [
      { demo: 'tap', say: 'Tap a number to see its fact: row × column. Tap it again to see the product.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(3, ctx.s.N), Math.min(4, ctx.s.N))] }) },
      { demo: 'drag', say: 'Drag down a column to light it. Read down: 6, 12, 18 …', show: ctx => { const c = Math.min(6, ctx.s.N); return { pts: [def.cellC(ctx, 0, c), def.cellC(ctx, Math.ceil(ctx.s.N / 2), c), def.cellC(ctx, ctx.s.N, c)] }; } },
      { demo: 'drag', say: 'Drag from the × corner to a number to see row × column.', show: ctx => ({ pts: [def.cellC(ctx, 0, 0), def.cellC(ctx, 2, 3), def.cellC(ctx, Math.min(4, ctx.s.N), Math.min(6, ctx.s.N))] }) },
      { demo: 'colour', say: 'Tap a top number to light its column, then color it with the pen\'s Color parts.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 0, Math.min(5, ctx.s.N))] }) },
      { demo: 'field', say: 'The gear has Row and Column − and +, and Up to 10 or 12.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Read down the columns: the top number is the table, the row number is how many times.',
      'Hide a column (tap its top number, then Hide in the gear) and ask for the multiples before tapping each ?.',
      'Color the multiples of 2 and of 4 in two colors: every multiple of 4 is also a multiple of 2.',
      'Drag from × to a number to show a fact as row × column; the ringed ? is the product until tapped.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), c = Math.min(4, ctx.s.N); return R2S(ctx, G.X(c), G.Y(Math.min(3, ctx.s.N)), G.zw, G.z); }, say: 'Tap a number to see its fact.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s), c = Math.min(6, ctx.s.N); return R2S(ctx, G.X(c), 0, G.zw, G.H); }, say: 'Drag down a column to read its multiples.', side: 'right' },
      HELPBTN],
    geo, setFact,
  };
  TK.define(def);
})();
