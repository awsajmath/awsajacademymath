/* Kit tool: array (rows × columns of dots). Key and set-up keys as before: { k: 'array', rows, cols, split, showTotal, label }
   (+ total, answers / answer as the old tool's "?" values). rows or cols "?" are worked out from total and hidden until tapped;
   split: S splits after column S (5 × 7 = 5 × 5 + 5 × 2), the parts drawn red and yellow as before; showTotal: false leaves
   the total out of the header. Gestures: drag the split handle along the top; drag down across rows = colour them;
   + / − by Rows and Columns. Tap a dot (Split here, Colour this row / part, Show its fact) or the space round the array
   (add / take a row or column). Colours belong to the dots (they turn with Turn around). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, num, int, icon, NS, P2S, R2S, elC, HELPBTN, pt, size, svgPt, T } = TK.util;
  if (!document.getElementById('tk-css-array')) {
    const st = document.createElement('style'); st.id = 'tk-css-array';
    st.textContent = `.wyt .ar-dot { stroke: var(--grid-edge); stroke-width: 2; cursor: pointer; }
.wyt .ar-dot.sel { stroke: var(--accent); stroke-width: 5; }
.wyt .ar-hit { fill: transparent; cursor: pointer; }
.wyt .ar-bg { fill: var(--win2); stroke: var(--line); stroke-width: 2; cursor: pointer; }
.wyt .ar-split { stroke: var(--grid-edge); stroke-width: 4; stroke-dasharray: 12 8; pointer-events: none; }
.wyt .ar-grip { fill: var(--accent); cursor: ew-resize; }
.wyt .ar-grip-t { fill: var(--accent-ink); pointer-events: none; }
.wyt .ar-gripline { stroke: var(--accent); stroke-width: 3; stroke-dasharray: 6 6; pointer-events: none; }
.wyt[data-tool="array"] .wy-pic { min-width: 100%; }
.wyt .ar-brace { fill: none; stroke: var(--muted); stroke-width: 3; stroke-linecap: round; pointer-events: none; }`;
    document.head.appendChild(st);
  }
  const RED = '#e63946', YEL = '#ffd23f', PAINT = '#1E88E5', MAX = 30;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const did = (i, j) => i + '_' + j;
  const SP = 72, OX = 92, OY = 112;
  const geo = s => ({ W: OX + s.c * SP + 40, H: OY + s.r * SP + (s.split ? 106 : 30), x: j => OX + j * SP + SP / 2, y: i => OY + i * SP + SP / 2 });
  const fill = (s, i, j) => s.col[did(i, j)] || (s.split && j >= s.split ? YEL : RED);
  function sync(s) { Object.keys(s.col).forEach(id => { const [i, j] = id.split('_').map(Number); if (i >= s.r || j >= s.c) delete s.col[id]; }); if (s.split >= s.c) s.split = 0; }

  const def = {
    key: 'array', title: 'Array', icon: '⠿', place: 'tab', kit: 'Cells', headH: 76, winId: 'p-array',
    winW: (ctx, AW) => Math.min(860, AW * 0.5),
    init(cfg) {
      const st = Object.assign({ rows: 3, cols: 4 }, cfg), rq = isQ(st.rows), cq = isQ(st.cols), tn = num(st.total, NaN);
      let r = num(st.rows, NaN), c = num(st.cols, NaN);
      if (rq && Number.isFinite(tn) && c) r = tn / c; if (cq && Number.isFinite(tn) && r) c = tn / r;
      r = clamp(Math.round(r) || 3, 1, MAX); c = clamp(Math.round(c) || 4, 1, MAX);
      const sp = Math.round(num(st.split, 0)), s = { r, c, split: sp > 0 && sp < c ? sp : 0, tot: st.showTotal !== false, rev: {} };
      if (!rq) s.rev.r = true; if (!cq) s.rev.c = true;
      // the old tool's "?" values, in order (rows, columns, total): answers[i], or answer when it is the only unknown
      const q = [rq && 'r', cq && 'c', 't'].filter(Boolean), A = Array.isArray(st.answers) ? st.answers : null;
      s.ans = {}; q.forEach((k, i) => { if (A && A[i] != null) s.ans[k] = String(A[i]); else if (st.answer != null && q.length === 1) s.ans[k] = String(st.answer); });
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.ans = s.ans || {}; },
    read(ctx) {
      const s = ctx.s, a = s.ans, sp = s.split;
      const out = [{ k: 'r', label: 'Rows', val: String(s.r) }, { k: 'c', label: 'Columns', val: String(s.c) }];
      if (s.tot) out.push({ k: 't', label: `${s.r} × ${s.c}`, val: a.t && ctx.s.r * ctx.s.c === this.startT(ctx) ? a.t : String(s.r * s.c), big: true });
      return out;
    },
    startT(ctx) { try { const o = JSON.parse(ctx.start); return o.r * o.c; } catch (e) { return -1; } },
    edit: {
      r: ctx => ({ title: `How many rows? (1 to ${MAX})`, value: ctx.s.r, ok: v => { if (!(v >= 1 && v <= MAX) || !Number.isInteger(v)) return false; ctx.s.r = v; sync(ctx.s); } }),
      c: ctx => ({ title: `How many columns? (1 to ${MAX})`, value: ctx.s.c, ok: v => { if (!(v >= 1 && v <= MAX) || !Number.isInteger(v)) return false; ctx.s.c = v; sync(ctx.s); } }),
      t: ctx => ({ title: `Make a total with ${ctx.s.c} columns`, value: ctx.s.r * ctx.s.c, bad: `That total does not make full rows of ${ctx.s.c}`,
        ok: v => { const s = ctx.s; if (!(v > 0) || v % s.c || v / s.c > MAX) return false; s.r = v / s.c; sync(s); } }),
    },
    settings: {
      split: ctx => ({ title: `Split after which column? (0 to ${ctx.s.c - 1}, 0 = no split)`, value: ctx.s.split, ok: v => { const s = ctx.s; if (!(v >= 0 && v < s.c) || !Number.isInteger(v)) return false; s.split = v; } }),
    },
    extras(ctx) {
      return `<button type="button" class="wy-tb" data-f="split" title="Split the array after a column" aria-label="Split after column ${ctx.s.split || 'none'}">${icon('split')}<span>Split ${ctx.s.split || '–'}</span></button>` +
        `<button type="button" class="wy-tb" data-turn="1" title="Turn around: swap rows and columns" aria-label="Turn around"><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h13l-3-3M20 16H7l3 3"/></svg><span>Turn around</span></button>`;
    },
    headClick(ctx, b) {
      if (!b.dataset.turn) return;
      ctx.act(() => { const s = ctx.s, col = {}; Object.keys(s.col).forEach(id => { const [i, j] = id.split('_'); col[did(j, i)] = s.col[id]; }); [s.r, s.c] = [s.c, s.r]; s.col = col; s.split = 0;
        const rv = s.rev.r; s.rev.r = s.rev.c; s.rev.c = rv; });
      ctx.toast(`${ctx.s.c} × ${ctx.s.r} is the same as ${ctx.s.r} × ${ctx.s.c}`);
    },
    note(ctx) { const s = ctx.s; return s.split ? `${s.r} × ${s.c} = ${s.r} × ${s.split} + ${s.r} × ${s.c - s.split}` : ''; },
    summary: ctx => { const s = ctx.s; return { rows: s.r, cols: s.c, split: s.split, total: s.r * s.c, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    step(ctx, a, d) {
      const s = ctx.s, v = s[a] + d;
      if (v < 1 || v > MAX) { ctx.toast(v < 1 ? `An array needs at least 1 ${a === 'r' ? 'row' : 'column'}` : `That is the most ${a === 'r' ? 'rows' : 'columns'} (${MAX})`); return false; }
      s[a] = v; sync(s);
    },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || '';
      let g = `<rect class="ar-bg" data-bg="1" x="${OX - 22}" y="${OY - 22}" width="${s.c * SP + 44}" height="${s.r * SP + 44}" rx="22"/>`;
      // labels: columns along the top, rows down the side ("?" until shown)
      const lab = (k, x, y, txt, anchor) => ctx.shown(k) ? T(x, y, txt, 30, 't-muted', anchor, 700) :
        `<g data-q="${k}"><rect class="qbox" x="${x - (anchor === 'end' ? 56 : 28)}" y="${y - 20}" width="56" height="40" rx="10"/>${T(x - (anchor === 'end' ? 28 : 0), y + 1, '?', 26, 'qtxt')}</g>`;
      g += lab('c', OX + s.c * SP / 2, OY - 40, `${s.c} column${s.c === 1 ? '' : 's'}`, 'middle');
      g += lab('r', OX - 30, OY + s.r * SP / 2, String(s.r), 'end');
      for (let i = 0; i < s.r; i++) for (let j = 0; j < s.c; j++) {
        const id = did(i, j);
        g += `<g data-d="${id}"><rect class="ar-hit" x="${OX + j * SP}" y="${OY + i * SP}" width="${SP}" height="${SP}"/><circle class="ar-dot${sel === id ? ' sel' : ''}" cx="${G.x(j)}" cy="${G.y(i)}" r="${SP * 0.34}" style="fill:${esc(fill(s, i, j))}"/></g>`;
      }
      // the split: a dashed line between two columns, braces with each part's fact under the array
      const sx = OX + (s.split || s.c) * SP;
      if (s.split) {
        g += `<line class="ar-split" x1="${sx}" y1="${OY - 18}" x2="${sx}" y2="${OY + s.r * SP + 18}"/>`;
        const by = OY + s.r * SP + 30;
        [[OX + 6, sx - 6, s.split, 's1'], [sx + 6, OX + s.c * SP - 6, s.c - s.split, 's2']].forEach(([a, b, n, k]) => {
          const m = (a + b) / 2, on = ctx.shown(k), val = String(s.r * n), txt = `${s.r} × ${n} =`, tw = txt.length * 15 + 8, bw = Math.max(52, val.length * 18 + 24), x0 = m - (tw + bw) / 2;
          g += `<path class="ar-brace" d="M${a} ${by} Q${a} ${by + 12} ${a + 12} ${by + 12} L${m - 10} ${by + 12} L${m} ${by + 22} L${m + 10} ${by + 12} L${b - 12} ${by + 12} Q${b} ${by + 12} ${b} ${by}"/>` +
            T(x0 + tw / 2, by + 50, txt, 28, 't-ink') + `<g data-q="${k}"><rect class="${on ? 'abox' : 'qbox'}" x="${x0 + tw}" y="${by + 30}" width="${bw}" height="40" rx="10"/>${T(x0 + tw + bw / 2, by + 51, on ? val : '?', 28, on ? 'atxt' : 'qtxt')}</g>`;
        });
      } else g += `<line class="ar-gripline" x1="${sx}" y1="${OY - 4}" x2="${sx}" y2="${OY + s.r * SP}"/>`;
      g += `<g data-grip="1"><rect class="ar-grip" x="${sx - 34}" y="${OY - 110}" width="68" height="44" rx="22"/>` +
        `<path class="ar-grip-t" d="M${sx - 20} ${OY - 88} l10 -8 v16 z M${sx + 20} ${OY - 88} l-10 -8 v16 z"/></g>`;
      v.box.innerHTML = `<svg viewBox="0 -4 ${G.W} ${G.H + 8}" xmlns="${NS}" role="img" aria-label="Array: ${s.r} rows of ${s.c}">${g}</svg>`;
      size(ctx, G.W, G.H + 8);
      this.heads(ctx);
    },
    heads(ctx) {
      const { v, s } = ctx, key = 'rc';
      const grp = (a, lab, l) => `<div class="wy-colh" style="left:${l}%;width:50%"><button type="button" class="wy-step" data-a="${a}" data-d="-1" title="Take away 1 ${lab}" aria-label="Take away 1 ${lab}">${icon('minus')}</button>` +
        `<span>${lab === 'row' ? 'Rows' : 'Columns'}</span><button type="button" class="wy-step" data-a="${a}" data-d="1" title="Add 1 ${lab}" aria-label="Add 1 ${lab}">${icon('plus')}</button></div>`;
      if (v.head.dataset.cols === key) return; v.head.dataset.cols = key; void s;
      v.head.innerHTML = grp('r', 'row', 0) + grp('c', 'column', 50);
    },
    parts: '[data-d]', partLabel: (ctx, el) => { const [i, j] = el.dataset.d.split('_').map(Number); return `Dot in row ${i + 1}, column ${j + 1}`; },
    part: (ctx, el) => { const d = el.closest && el.closest('.wyt [data-d]'); return d ? 'd' + d.dataset.d : null; },
    getCol: (ctx, id) => ctx.s.col[id.slice(1)] || null,
    setCol: (ctx, id, c) => { const s = ctx.s, [i, j] = id.slice(1).split('_').map(Number); if (i >= s.r || j >= s.c) return; if (c) s.col[did(i, j)] = c; else delete s.col[did(i, j)]; },
    colourSet(s, ids, x) { ids.forEach(id => { if (x) s.col[id] = x; else delete s.col[id]; }); },
    rowIds: (s, i) => Array.from({ length: s.c }, (_, j) => did(i, j)),
    partIds(s, right) { const out = []; for (let i = 0; i < s.r; i++) for (let j = right ? s.split : 0; j < (right ? s.c : s.split); j++) out.push(did(i, j)); return out; },
    colIds: (s, j) => Array.from({ length: s.r }, (_, i) => did(i, j)),
    same(s, ids) { const cs = ids.map(id => s.col[id] || null); return cs.every(x => x && x === cs[0]) ? cs[0] : null; },
    dotActs(ctx, i, j) {
      const s = ctx.s; if (i >= s.r || j >= s.c) return null; ctx.sel = did(i, j);
      const here = s.split === j + 1, right = s.split && j >= s.split, acts = [];
      acts.push(here ? { id: 'split', ic: 'join', label: 'Join the parts', hint: 'Or drag the split handle to the end', pri: true, run: () => { s.split = 0; } }
        : { id: 'split', ic: 'split', label: `Split after column ${j + 1}`, hint: 'Or drag the split handle along the top', pri: true, dis: j + 1 >= s.c, why: 'A split needs a column on each side: pick a dot further left', run: () => { s.split = j + 1; } });
      acts.push({ id: 'row', ic: 'palette', label: 'Colour this row', hint: 'Or drag down across the rows', colour: { get: () => this.same(s, this.rowIds(s, i)), set: x => this.colourSet(s, this.rowIds(s, i), x) } });
      if (s.split) acts.push({ id: 'part', ic: 'palette', label: 'Colour this part', hint: `The ${s.r} × ${right ? s.c - s.split : s.split} part`, colour: { get: () => this.same(s, this.partIds(s, right)), set: x => this.colourSet(s, this.partIds(s, right), x) } });
      else acts.push({ id: 'colm', ic: 'palette', label: 'Colour this column', hint: `${s.r} dots in each column`, colour: { get: () => this.same(s, this.colIds(s, j)), set: x => this.colourSet(s, this.colIds(s, j), x) } });
      if (s.split) { const k = right ? 's2' : 's1', on = ctx.shown(k); acts.push({ id: 'fact', ic: on ? 'eyeoff' : 'eye', label: on ? 'Hide its fact' : 'Show its fact', hint: `${s.r} × ${right ? s.c - s.split : s.split} under the array`, run: () => { s.rev[k] = !on; if (on) s.all = false; } }); }
      else if (s.tot) { const on = ctx.shown('t'); acts.push({ id: 'fact', ic: on ? 'eyeoff' : 'eye', label: on ? 'Hide the total' : 'Show the total', hint: 'The total shows in the header', run: () => { s.rev.t = !on; if (on) s.all = false; } }); }
      return { title: `Row ${i + 1}, column ${j + 1}`, acts };
    },
    bgActs(ctx) {
      const s = ctx.s; ctx.sel = null;
      return { title: `${s.r} rows of ${s.c}`, acts: [
        { id: 'r+', ic: 'plus', label: 'Add a row', hint: 'Or tap + by Rows', pri: true, dis: s.r >= MAX, why: `That is the most rows (${MAX})`, run: () => this.step(ctx, 'r', 1) },
        { id: 'r-', ic: 'minus', label: 'Take a row', hint: 'Or tap − by Rows', dis: s.r <= 1, why: 'An array needs at least 1 row', run: () => this.step(ctx, 'r', -1) },
        { id: 'c+', ic: 'plus', label: 'Add a column', hint: 'Or tap + by Columns', dis: s.c >= MAX, why: `That is the most columns (${MAX})`, run: () => this.step(ctx, 'c', 1) },
        { id: 'c-', ic: 'minus', label: 'Take a column', hint: 'Or tap − by Columns', dis: s.c <= 1, why: 'An array needs at least 1 column', run: () => this.step(ctx, 'c', -1) }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q, on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      const d = el.closest && el.closest('[data-d]');
      if (d) { const [i, j] = d.dataset.d.split('_').map(Number); ctx.sel = did(i, j); ctx.draw(); return ctx.bubble(at, () => this.dotActs(ctx, i, j)); }
      if (el.closest && el.closest('[data-bg], [data-grip]')) ctx.bubble(at, () => this.bgActs(ctx));
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (b) ctx.act(() => this.step(ctx, b.dataset.a, +b.dataset.d)); });
      let g = null;
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg()) return; const d = e.target.closest('[data-d]'), grip = e.target.closest('[data-grip]');
        g = { x: e.clientX, y: e.clientY, el: e.target, mode: null, grip: !!grip, d: d ? d.dataset.d.split('_').map(Number) : null, rows: new Set() };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const s = ctx.s;
        if (!g.mode) {
          if (Math.hypot(e.clientX - g.x, e.clientY - g.y) < 12) return;
          if (g.grip) g.mode = 'split'; else if (g.d) { g.mode = 'paint'; g.val = s.col[did(g.d[0], 0)] === PAINT && this.same(s, this.rowIds(s, g.d[0])) === PAINT ? null : PAINT; } else { g.mode = 'none'; return; }
          TK.closePops(); ctx.save();
        }
        const p = svgPt(ctx.svg(), e);
        if (g.mode === 'split') { const k = clamp(Math.round((p[0] - OX) / SP), 0, s.c); s.split = k >= s.c ? 0 : k; ctx.draw(); }
        else if (g.mode === 'paint') {
          const i = clamp(Math.floor((p[1] - OY) / SP), 0, s.r - 1);
          const lo = Math.min(i, g.d[0]), hi = Math.max(i, g.d[0]);
          for (let k = lo; k <= hi; k++) if (!g.rows.has(k)) { g.rows.add(k); this.colourSet(s, this.rowIds(s, k), g.val); }
          ctx.draw();
        }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null;
        if (!G0.mode && e.type === 'pointerup') return this.tap(ctx, G0.el, pt(e));
        if (G0.mode === 'split' && ctx.s.split) ctx.toast(`${ctx.s.r} × ${ctx.s.c} = ${ctx.s.r} × ${ctx.s.split} + ${ctx.s.r} × ${ctx.s.c - ctx.s.split}`);
        if (G0.mode === 'paint' && G0.rows.size) ctx.toast(`${G0.rows.size} row${G0.rows.size === 1 ? '' : 's'} of ${ctx.s.c}`);
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', () => { g = null; });
    },
    dotC: (ctx, i, j) => { const G = geo(ctx.s); return P2S(ctx, G.x(Math.min(j, ctx.s.c - 1)), G.y(Math.min(i, ctx.s.r - 1))); },
    gripC: ctx => P2S(ctx, OX + (ctx.s.split || ctx.s.c) * SP, OY - 88),
    help: [
      { demo: 'step', say: 'Tap + or − by Rows or Columns to change the array.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-step[data-a="r"][data-d="1"]')] }) },
      { demo: 'drag', say: 'Drag the handle along the top to split the array: 5 × 7 = 5 × 5 + 5 × 2.', show: ctx => { const a = def.gripC(ctx), s = ctx.s; return { pts: [a, P2S(ctx, OX + Math.max(1, Math.ceil(s.c / 2)) * SP + SP * 0.4, OY - 88), P2S(ctx, OX + Math.max(1, Math.ceil(s.c / 2)) * SP, OY - 88)] }; } },
      { demo: 'paint', say: 'Drag down across the rows to colour them. Count the rows.', show: ctx => ({ pts: [def.dotC(ctx, 0, 0), def.dotC(ctx, 1, 0), def.dotC(ctx, ctx.s.r - 1, 0)] }) },
      { demo: 'tap', say: 'Tap a dot to split here, colour a row or a part, or show a fact.', show: ctx => ({ tap: true, pts: [def.dotC(ctx, 1, 1)] }) },
      { demo: 'field', say: 'Tap a ? in the header to see it. Tap a number to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]') || elC(ctx, '.wy-f [data-k="r"]')] }) },
    ],
    tips: ['Split after 5 (or 10): 6 × 7 = 6 × 5 + 6 × 2 is the distributive law, seen.',
      'Turn around swaps rows and columns: 3 × 4 and 4 × 3 have the same total.',
      'Colour every other row to count in steps of the row length (4, 8, 12 …).',
      'Keep the total "?" hidden and ask for the fact first; 👁 shows every value at once.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.x(0) - SP / 2, G.y(0) - SP / 2, SP, SP); }, say: 'Tap a dot to see what you can do.', side: 'right' },
      { at: ctx => { const x = OX + (ctx.s.split || ctx.s.c) * SP; return R2S(ctx, x - 34, OY - 110, 68, 44); }, say: 'Drag this handle to split the array in two.', side: 'below' },
      HELPBTN],
    geo, SP, OX, OY,
  };
  void int;
  TK.define(def);
})();
