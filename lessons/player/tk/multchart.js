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
.wyt .mc-head { fill: var(--accent); pointer-events: none; }
.wyt .mc-t.h.on { fill: #fff; }
.wyt .mc-sq { fill: none; stroke: #2a8a3e; stroke-width: 4; pointer-events: none; }`;
    document.head.appendChild(st);
  }
  const Z = N => N > 12 ? 50 : 64;                           // cell size
  // the cells take the room's shape (Tim, 4 Dec: the picture fills the tool area): z tall and zw wide, zw from the room's
  // width over its height (s._ar, kept out of the state's JSON; 1 until the room is known)
  const geo = s => { const z = Z(s.N), n = s.N + 1, zw = Math.round(z * (s._ar || 1)); return { z, zh: z, zw, W: n * zw, H: n * z, X: c => c * zw, Y: r => r * z }; };
  const dark = c => { const m = /^#?([0-9a-f]{6})$/i.exec(c || ''); if (!m) return true; const v = parseInt(m[1], 16), r = v >> 16, g = (v >> 8) & 255, b = v & 255; return 0.299 * r + 0.587 * g + 0.114 * b > 150; };
  const fact = s => s.hit ? s.hit.slice() : null;
  function setFact(s, r, c) {
    r = clamp(int(r, 0), 0, s.N); c = clamp(int(c, 0), 0, s.N);
    if (r && c) { s.hit = [r, c]; s.hc = 0; s.hr = 0; } else if (c) { s.hc = c; s.hr = 0; s.hit = null; } else if (r) { s.hr = r; s.hc = 0; s.hit = null; }
  }
  const curCol = s => s.hit ? s.hit[1] : s.hc;
  // the chart in colour (Tim, 12 Dec, mockup C): each row its own hue (light in the cells, strong on its number), the lit
  // column's multiples a stronger shade of their row's hue everywhere on the chart, and the square numbers ringed green
  const HUE = [0, 28, 48, 90, 140, 175, 200, 220, 255, 280, 310, 335];
  const hue = k => HUE[(k - 1) % 12];
  const rowFill = (r, strong) => `hsl(${hue(r)} ${strong ? '75% 78%' : '80% 93%'})`;
  const headFill = k => `hsl(${hue(k)} 62% 50%)`;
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
    // Show me (M18, the Part A demo look): a × b, r ÷ b or a × ? = r with the problem's own numbers. Find the column, read
    // down it (counting in b), stop at the row, and the row and column meet at the answer (blue)
    demo(ctx, P) {
      const ex = P && P.ex; if (!ex || !ctx.start) return null;
      const S0 = JSON.parse(ctx.start), N = S0.N || 12, SP = (k, x) => `<span class="dm-${k}">${x}</span>`, E = TK.EQ, eqOp = '<span class="eq-op">=</span>';
      let rows, col, kind;
      if (ex.op === '*' && ex.miss !== 'b' && ex.b != null) { rows = ex.a; col = ex.b; kind = 'x'; }
      else if (ex.op === '*' && Number.isInteger(ex.r) && ex.a) { col = ex.a; rows = ex.r / ex.a; kind = 'm'; }
      else if (ex.op === '/' && ex.b && Number.isInteger(ex.a)) { col = ex.b; rows = ex.a / ex.b; kind = 'd'; }
      else return null;
      if (![rows, col].every(v => Number.isInteger(v) && v >= 1 && v <= N)) return null;
      const prod = rows * col, seq = Array.from({ length: rows }, (_, i) => col * (i + 1));
      const read = rows <= 6 ? seq.join(', ') : `${seq.slice(0, 3).join(', ')} … ${seq[rows - 1]}`;
      const steps = [{ say: `Find ${SP('y', col)} at the top. That is the ${col} column.`, run: S => { S.hit = null; S.hr = 0; S.hc = col; S.rev.p = false; } }];
      if (kind === 'x') {
        steps.push({ say: `Read down the column, ${SP('y', rows)} rows: ${read}.`, run: S => { S.hc = 0; S.hit = [rows, col]; S.rev.p = false; } });
        steps.push({ say: `Row ${rows} and column ${col} meet at ${SP('a', prod)}.<br>So ${rows} × ${col} = ${SP('a', prod)}.`, run: S => { S.rev.p = true; } });
        return { eq: done => `${E.g(ex.a)}${E.op('*')}${E.g(ex.b)}${eqOp}${E.a(prod, done)}`, steps };
      }
      steps.push({ say: `Read down the column to ${SP('y', prod)}: ${read}.`, run: S => { S.hc = 0; S.hit = [rows, col]; S.rev.p = true; } });
      steps.push({ say: `${prod} is in row ${SP('a', rows)}: ${rows} × ${col} = ${prod}.<br>So ${kind === 'd' ? `${prod} ÷ ${col} = ${SP('a', rows)}` : `${col} × ${SP('a', rows)} = ${prod}`}.`, run: S => { S.hr = 0; } });
      const eq = kind === 'd' ? done => `${E.g(ex.a)}${E.op('/')}${E.g(ex.b)}${eqOp}${E.a(rows, done)}` : done => `${E.g(ex.a)}${E.op('*')}${E.a(rows, done)}${eqOp}${E.g(ex.r)}`;
      return { eq, steps };
    },
    // the chart is big enough for the sum's numbers (7 × 11 on a 10 chart: up to 12)
    fromSum(c, ex) {
      const big = ex.op === '*' ? Math.max(ex.a || 0, ex.b || 0) : ex.op === '/' ? Math.max(ex.b || 0, (ex.a && ex.b) ? ex.a / ex.b : 0) : 0;
      if (!Number.isInteger(big) || big <= int(c.upTo, 12) || big > 20) return null;
      return Object.assign({}, c, { upTo: big <= 12 ? 12 : big });
    },
    note(ctx) {
      const s = ctx.s, c = curCol(s); if (!c) return s.hr ? `Row ${s.hr}: ${Array.from({ length: Math.min(5, s.N) }, (_, i) => s.hr * (i + 1)).join(', ')} …` : 'Tap a top number to read down its column.';
      const r = s.hit ? s.hit[0] : Math.min(5, s.N), seq = Array.from({ length: r }, (_, i) => c * (i + 1));
      return `Read down the <b>${c}</b> column: ${seq.map((x, i) => (s.hit && i === r - 1 && !ctx.shown('p')) ? '?' : x).join(', ')}${s.hit ? '' : ' …'}`;
    },
    summary: ctx => { const s = ctx.s; return { upTo: s.N, column: curCol(s), row: curRow(s), hit: s.hit, hidden: Object.keys(s.hid).length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const s0 = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, n0 = s0.N + 1, z0 = Z(s0.N);
      Object.defineProperty(s0, '_ar', { value: rm.w > 40 && rm.h > 40 ? clamp(((rm.w / rm.h) * (n0 * z0 + 12) - 12) / (n0 * z0), 0.8, 2.2) : 1, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, G = geo(s), z = G.z, zw = G.zw, sel = ctx.sel, f = fact(s);
      // the numbers fill more of each cell (half of it, 3 digits as wide as fits) and grow with A+: the chart always fits its
      // room (no scroll at A+ x2, item 18), so the cells stay the same and the writing in them grows (tool audit, small text)
      const zm = Math.min(z, zw), fs = Math.round(Math.min(zm * 0.6, zm * 0.54 * Math.max(1, ctx.z || 1))), fs3 = Math.round(Math.min(fs, (zw - 6) / 1.65));
      const lit = (r, c) => f ? ((c === f[1] && r <= f[0]) || (r === f[0] && c <= f[1])) : (s.hc && c === s.hc) || (s.hr && r === s.hr);
      let g = `<rect class="mc-x" data-r="0" data-c="0" x="0" y="0" width="${zw}" height="${z}"/>` + `<text class="mc-t h" x="${zw / 2}" y="${z / 2 + 1}" font-size="${fs + 4}" text-anchor="middle" dominant-baseline="central">×</text>`;
      for (let k = 1; k <= s.N; k++) {
        const hc = (f && f[1] === k) || s.hc === k, hr = (f && f[0] === k) || s.hr === k, cl = s.plain ? '' : ' on';
        g += `<rect class="mc-h${hc ? ' lit' : ''}${sel === cid(0, k) ? ' sel' : ''}" data-r="0" data-c="${k}" x="${G.X(k)}" y="0" width="${zw}" height="${z}"${!s.plain && !hc ? ` style="fill:${headFill(k)}"` : ''}/><text class="mc-t h${hc ? '' : cl}" x="${G.X(k) + zw / 2}" y="${z / 2 + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central">${k}</text>`;
        g += `<rect class="mc-h${hr ? ' lit' : ''}${sel === cid(k, 0) ? ' sel' : ''}" data-r="${k}" data-c="0" x="0" y="${G.Y(k)}" width="${zw}" height="${z}"${!s.plain && !hr ? ` style="fill:${headFill(k)}"` : ''}/><text class="mc-t h${hr ? '' : cl}" x="${zw / 2}" y="${G.Y(k) + z / 2 + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central">${k}</text>`;
      }
      for (let r = 1; r <= s.N; r++) for (let c = 1; c <= s.N; c++) {
        const id = cid(r, c), col = s.col[id], hit = f && f[0] === r && f[1] === c, hid = s.hid[id] && !s.all, x = G.X(c), y = G.Y(r);
        const cls = 'mc-c' + (hit ? ' hit' : lit(r, c) ? ' lit' : '') + (sel === id ? ' sel' : '');
        const mc = curCol(s), tint = !s.plain && !hit && !lit(r, c) && !col && !hid ? rowFill(r, mc && (r * c) % mc === 0) : null;
        g += `<rect class="${cls}${hid ? ' qbox' : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${zw}" height="${z}"${col && !hid ? ` style="fill:${esc(col)}"` : tint ? ` style="fill:${tint}"` : ''}/>`;
        if (!s.plain && r === c && !hit) g += `<rect class="mc-sq" x="${x + 2}" y="${y + 2}" width="${zw - 4}" height="${z - 4}" rx="4"/>`;
        const tc = hid ? 'qtxt' : col ? 'mc-t ' + (dark(col) ? 'dk' : 'lt') : hit ? 'mc-t hit' : 'mc-t';
        const txt = hid || (hit && !ctx.shown('p')) ? '?' : String(r * c);
        g += `<text class="${tc}" x="${x + zw / 2}" y="${y + z / 2 + 1}" font-size="${String(r * c).length > 2 ? fs3 : fs}" font-weight="${hit ? 700 : 400}" text-anchor="middle" dominant-baseline="central">${txt}</text>`;
      }
      g += `<rect class="mc-edge" x="0" y="0" width="${G.W}" height="${G.H}"/><line class="mc-edge" x1="${zw}" y1="0" x2="${zw}" y2="${G.H}"/><line class="mc-edge" x1="0" y1="${z}" x2="${G.W}" y2="${z}"/>`;
      if (f) g += `<rect class="mc-ring" x="${G.X(f[1]) + 3}" y="${G.Y(f[0]) + 3}" width="${zw - 6}" height="${z - 6}" rx="8"/>`;
      // read down: an arrow beside the lit column, its tip exactly at the end of the line (pointing down)
      const c = curCol(s);
      if (c) {
        const ax = G.X(c) + zw - 8, y1 = z + 8, y2 = f ? G.Y(f[0]) - 3 : G.H - 5, hh = 14, hw = 6.5;
        if (y2 - y1 > hh + 8)
        g += `<g class="mc-down" data-x="${ax}" data-y1="${y1}" data-y2="${y2}"><line class="mc-arrow" x1="${ax}" y1="${y1}" x2="${ax}" y2="${y2 - hh + 2}"/>` +
          `<path class="mc-head" d="M${ax - hw} ${y2 - hh} L${ax + hw} ${y2 - hh} L${ax} ${y2} Z"/></g>`;
      }
      v.box.innerHTML = `<svg viewBox="-6 -6 ${G.W + 12} ${G.H + 12}" xmlns="${NS}" role="img" aria-label="Multiplication chart up to ${s.N}">${g}</svg>`;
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
    cellAt(ctx, e) { const s = ctx.s, G = geo(s), p = svgPt(ctx.svg(), e), r = Math.floor(p[1] / G.z), c = Math.floor(p[0] / G.zw); return r >= 0 && c >= 0 && r <= s.N && c <= s.N ? [r, c] : null; },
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
