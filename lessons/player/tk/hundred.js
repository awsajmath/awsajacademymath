/* Kit tool: hundred (100 square, 0-99 chart, 120 chart). Key and set-up keys as before:
   { k: 'hundred', start: 0 | 1, end: 100 | 120, shade: [n], hide: [n], multiples: n, window: [first, last] (only those rows) }.
   Multiples of n are shaded blue; hidden numbers are a "?" to find.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. A tap acts at once, as "A tap" under the picture says:
   Shade = shade / unshade the number, +10 = an arrow to the number 10 more (the row below), Hide = the number turns into a
   "?". Tap a "?" = it shows (tap it again = a "?" again). Tap a jump arrow = turn it around (10 less); tap a turned arrow =
   take it away. Drag across numbers = paint the shading (from a shaded number it unshades).
   Under the picture: Multiples of − / +, A tap Shade | +10 | Hide. Behind the gear: Chart 1 to 100 | 0 to 99 | 1 to 120,
   Show every row, Clear the shading, Take away the jumps. Show steps: find each hidden number from the one before it. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  // when the controls stack (labels over them), "A tap" goes over its buttons too, so both controls share one row
  if (!document.getElementById('tk-css-hundred')) {
    const st = document.createElement('style'); st.id = 'tk-css-hundred';
    st.textContent = `.wyt[data-tool="hundred"] .wy-vals.wy-stack .wy-c[data-ck="tap"] { flex-direction: column; align-items: center; gap: 2px; }
.wyt[data-tool="hundred"] .wy-vals.wy-stack .wy-c[data-ck="tap"] .wy-cl { font-size: calc(16px * var(--z, 1)); line-height: 1.1; }`;
    document.head.appendChild(st);
  }
  const Q = 72, P = 12;
  const RANGES = [['1', '1 to 100'], ['0', '0 to 99'], ['120', '1 to 120']];
  const name = s => s.rows === 12 ? '120 chart' : s.start === 0 ? '0 to 99 chart' : '100 square';
  function geo(s) { const n = s.r1 - s.r0 + 1; return { W: 10 * Q + 2 * P, H: n * Q + 2 * P, at: v => { const k = v - s.start, r = Math.floor(k / 10) - s.r0, c = k % 10; return [P + c * Q, P + r * Q]; } }; }
  const onChart = (s, v) => v >= s.start + s.r0 * 10 && v < s.start + (s.r1 + 1) * 10;
  const inRange = (s, v) => v >= s.start && v < s.start + s.rows * 10;
  // the chart a set-up asks for (start, rows, the window's rows)
  function chartOf(cfg) {
    const start = int(cfg.start, 1) === 0 ? 0 : 1, rows = int(cfg.end, 100) >= 120 ? 12 : 10, s = { start, rows, r0: 0, r1: rows - 1 };
    const w = W2.list(cfg.window).map(x => int(x, NaN)).filter(Number.isFinite);
    if (w.length >= 2) { const rowOf = v => clamp(Math.floor((v - start) / 10), 0, rows - 1); s.r0 = rowOf(Math.min(w[0], w[1])); s.r1 = rowOf(Math.max(w[0], w[1])); }
    return s;
  }
  const isHid = (ctx, v) => ctx.s.hid.includes(v) && !ctx.shown('q' + v);
  const def = {
    key: 'hundred', title: '100 square', icon: '💯', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-hundred',
    titleFor: (k, cfg) => name({ rows: int(cfg.end, 100) >= 120 ? 12 : 10, start: int(cfg.start, 1) === 0 ? 0 : 1 }),
    winW: (ctx, AW) => Math.min(AW * 0.5, 720),
    init(cfg) {
      const s = chartOf(cfg);
      s.sh = {}; W2.list(cfg.shade).map(x => int(x, NaN)).filter(Number.isFinite).forEach(v => { s.sh[v] = 1; });
      s.hid = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      s.mult = clamp(int(cfg.multiples, 0), 0, 50); s.jumps = []; s.tap = 'sh';
      s.rev = {};
      return s;
    },
    fix(ctx) { const s = ctx.s; s.sh = s.sh || {}; s.hid = s.hid || []; s.jumps = s.jumps || []; s.tap = s.tap || 'sh'; },
    // no readings: the hidden numbers are the "?" on the chart, Multiples of is the stepper under it
    read: () => [],
    controls(ctx) {
      const s = ctx.s, rg = s.rows === 12 ? '120' : String(s.start);
      return [
        { t: 'step', k: 'm', label: 'Multiples of', val: s.mult, html: s.mult ? String(s.mult) : '–', min: 0, max: 50, inc: () => { s.mult++; }, dec: () => { s.mult--; } },
        { t: 'seg', k: 'tap', label: 'A tap', val: s.tap, opts: [['sh', 'Shade'], ['j', '+10'], ['h', 'Hide']], pick: v => { s.tap = v; } },
        { t: 'seg', k: 'rng', label: 'Chart', val: rg, opt: true, opts: RANGES, pick: v => { s.start = v === '0' ? 0 : 1; s.rows = v === '120' ? 12 : 10; s.r0 = 0; s.r1 = s.rows - 1; } },
        { t: 'btn', k: 'rows', label: 'Show every row', ic: 'split', opt: true, dis: s.r0 === 0 && s.r1 === s.rows - 1, why: 'Every row is showing', run: () => { s.r0 = 0; s.r1 = s.rows - 1; } },
        { t: 'btn', k: 'clr', label: 'Clear the shading', ic: 'trash', opt: true, dis: !Object.keys(s.sh).length, why: 'Nothing is shaded', run: () => { s.sh = {}; } },
        { t: 'btn', k: 'jumps', label: 'Take away the jumps', ic: 'minus', opt: true, dis: !s.jumps.length, why: 'There are no jumps', run: () => { s.jumps = []; Object.keys(s.col).forEach(k => { if (k[0] === 'j') delete s.col[k]; }); } },
      ];
    },
    // what the model shows (tools_touch_test): every number on the chart that is not a "?", and the multiples
    shows(ctx) {
      const s = ctx.s, out = [];
      for (let v = s.start + s.r0 * 10; v < s.start + (s.r1 + 1) * 10; v++) if (!isHid(ctx, v)) out.push(String(v));
      if (s.mult) out.push(String(s.mult));
      return out;
    },
    // a number on the chart that is the problem's answer becomes a "?" to find
    hideAnswer(cfg, A) {
      const s = chartOf(cfg), hid = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      A.vals.forEach(v => { if (Number.isInteger(v) && A.hit(v) && onChart(s, v) && !hid.includes(v)) hid.push(v); });
      if (hid.length) cfg.hide = hid;
      return cfg;
    },
    // Show steps: each hidden number found from a number we can see (the one before it, or the one above it): a few
    // hidden numbers light that number first, then the hidden one (19 + 1 = 20); many: one step each
    steps(ctx) {
      const s = ctx.s, hs = s.hid.filter(v => onChart(s, v)).sort((a, b) => a - b).slice(0, 10), two = hs.length <= 4, out = [];
      hs.forEach(v => {
        const before = v - 1, above = v - 10, cell = x => `[data-v="${x}"]`;
        const from = onChart(s, before) && !s.hid.includes(before) && (v - s.start) % 10 ? [before, 1] : onChart(s, above) && !s.hid.includes(above) ? [above, 10] : null;
        const show = S => { S.rev['q' + v] = true; };
        if (!from) { out.push({ say: `Count on to ${v}`, hi: cell(v), run: show }); return; }
        const [a, d] = from, say = `${a} + ${d} = ${v}. ${d === 1 ? '1 more' : '10 more'} than ${a} is ${v}`;
        if (two) out.push({ say: d === 1 ? `Start at ${a}, the number before the ?` : `Start at ${a}, the number above the ?`, hi: cell(a), run: () => { } }, { say, hi: cell(v), run: show });
        else out.push({ say, hi: [cell(a), cell(v)], run: show });
      });
      return out;
    },
    // Show me (M18, the Part A demo look): a + b or a − b on the chart, the problem's own numbers. Start on a (yellow), jump
    // the tens a row at a time (orange arrows), count on or back the ones (green), land on the answer (blue) and say why
    demo(ctx, P) {
      const ex = P && P.ex; if (!ex || (ex.op !== '+' && ex.op !== '-') || !ctx.start) return null;
      const S0 = JSON.parse(ctx.start), lo = S0.start, hi = S0.start + S0.rows * 10 - 1;
      let { a, b, r } = ex; const miss = ex.miss === 'b' || b == null;
      if (miss) { if (!Number.isInteger(r) || !Number.isInteger(a)) return null; b = ex.op === '+' ? r - a : a - r; }
      else r = ex.op === '+' ? a + b : a - b;
      if (![a, b, r].every(Number.isInteger) || b <= 0 || b > 99 || a < lo || r < lo || a > hi || r > hi) return null;
      const up = ex.op === '-', t = Math.floor(b / 10), o = b % 10, sg = up ? '−' : '+', E = TK.EQ, SP = (c, x) => `<span class="dm-${c}">${x}</span>`;
      const C = { y: '#fde68a', o: '#ffd8b5', g: '#cdeedb', a: '#9fc0f2' }, mid = a + (up ? -10 : 10) * t;
      const rowOf = v => Math.floor((v - lo) / 10);
      const fit = S => { S.r0 = Math.max(0, Math.min(S.r0, rowOf(Math.min(a, r)))); S.r1 = Math.min(S.rows - 1, Math.max(S.r1, rowOf(Math.max(a, r)))); };
      const steps = [{ say: `Start at ${SP('y', a)}.`, run: S => { fit(S); S.jumps = []; S.sh = {}; S.sh[a] = C.y; } }];
      if (t) steps.push({ say: `${up ? 'Jump up' : 'Jump down'} ${t} row${t === 1 ? '' : 's'}: ${up ? 'take away' : 'add'} ${SP('o', t * 10)}.` +
        (t <= 4 ? ` ${Array.from({ length: t }, (_, i) => a + (up ? -10 : 10) * (i + 1)).join(', ')}.` : ` ${a} ${sg} ${t * 10} = ${mid}.`),
        run: S => { for (let i = 0; i < t; i++) { const f = a + (up ? -10 : 10) * i, g = f + (up ? -10 : 10); S.jumps.push([f, g]); S.col['j' + (S.jumps.length - 1)] = '#e07a1f'; S.sh[g] = C.o; } S.sh[mid] = C.o; } });
      if (o) steps.push({ say: `Count ${up ? 'back' : 'on'} ${SP('g', o)}: ${Array.from({ length: o }, (_, i) => mid + (up ? -1 : 1) * (i + 1)).join(', ')}.`,
        run: S => { for (let i = 1; i <= o; i++) S.sh[mid + (up ? -i : i)] = C.g; } });
      const so = miss ? `So ${a} ${sg} ${SP('a', b)} = ${r}.` : `So ${a} ${sg} ${b} = ${SP('a', r)}.`;
      steps.push({ say: (miss ? `${SP('o', t * 10)} and ${SP('g', o)} make ${SP('a', b)}.` : `We land on ${SP('a', r)}.`) + `<br>${so}`,
        run: S => { S.sh[r] = C.a; S.rev['q' + r] = true; } });
      const eq = miss ? done => `${E.g(a)}${E.op(ex.op)}${E.a(b, done)}<span class="eq-op">=</span>${E.g(r)}` : done => `${E.g(a)}${E.op(ex.op)}${E.g(b)}<span class="eq-op">=</span>${E.a(r, done)}`;
      return steps.length >= 2 && steps.length <= 6 ? { eq, steps } : null;
    },
    // the chart reaches the sum's numbers (a 1 to 100 square for 95 + 12 becomes the 120 chart; a window shows their rows)
    fromSum(c, ex) {
      if (ex.op !== '+' && ex.op !== '-') return null;
      const r = ex.miss === 'b' ? ex.r : ex.op === '+' ? ex.a + ex.b : ex.a - ex.b, big = Math.max(ex.a || 0, r || 0);
      if (!Number.isInteger(big) || big <= 100 || big > 120 || int(c.end, 100) >= 120) return null;
      return Object.assign({}, c, { end: 120 });
    },
    summary: ctx => { const s = ctx.s; return { start: s.start, rows: s.rows, window: [s.r0, s.r1], shaded: Object.keys(s.sh).map(Number).sort((a, b) => a - b), mult: s.mult, hidden: s.hid.filter(v => !ctx.shown('q' + v)), jumps: s.jumps.map(j => j.slice(0, 2)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s);
      let g = '';
      for (let r = s.r0; r <= s.r1; r++) for (let c = 0; c < 10; c++) {
        const val = s.start + r * 10 + c, [x, y] = G.at(val), hid = isHid(ctx, val), sh = s.sh[val], mult = s.mult > 0 && val > 0 && val % s.mult === 0;
        const cls = 'hs-c' + (hid ? ' hid' : sh === 1 ? ' on' : mult && !sh ? ' mult' : '');
        g += `<g data-v="${val}"><rect class="${cls}" x="${x}" y="${y}" width="${Q}" height="${Q}"${!hid && sh && sh !== 1 ? ` style="fill:${sh}"` : ''}/>` +
          `<text class="${hid ? 'hs-q' : sh || mult ? 'hs-n' : 'hs-n dk'}" x="${x + Q / 2}" y="${y + Q / 2 + 1}" font-size="${String(val).length > 2 ? 28 : 32}" text-anchor="middle" dominant-baseline="middle">${hid ? '?' : val}</text></g>`;
      }
      s.jumps.forEach((j, i) => {
        const [a, b] = j; if (!onChart(s, a) || !onChart(s, b)) return;
        const [ax, ay] = G.at(a), [bx, by] = G.at(b), down = b > a, vert = ax === bx, c = s.col['j' + i];
        let x1, y1, x2, y2, bend;
        if (vert) { x1 = x2 = ax + Q * 0.84; y1 = ay + Q / 2 + (down ? Q * 0.18 : -Q * 0.18); y2 = by + Q / 2 + (down ? -Q * 0.18 : Q * 0.18); bend = down ? -Q * 0.42 : Q * 0.42; }
        else { x1 = ax + Q / 2; y1 = ay + Q * 0.2; x2 = bx + Q / 2; y2 = by + Q * 0.2; bend = (x2 > x1 ? 1 : -1) * -Q * 0.5; }
        const [mx, my] = W2.arrowMid(x1, y1, x2, y2, bend), qx = 2 * mx - (x1 + x2) / 2, qy = 2 * my - (y1 + y2) / 2;
        g += `<g class="hs-j" data-j="${i}"><path class="w2-hit" d="M${x1} ${y1} Q${qx} ${qy} ${x2} ${y2}"/>` +
          W2.arrow(x1, y1, x2, y2, { bend, head: 16, w: 5, c, cls: b < a ? 'neg' : '' }) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${name(s)}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    shade(s, v, on) { if (on) s.sh[v] = s.sh[v] || 1; else { delete s.sh[v]; } },
    parts: '[data-v], [data-j]',
    partLabel: (ctx, el) => el.dataset.j ? 'Jump ' + (+el.dataset.j + 1) : (isHid(ctx, +el.dataset.v) ? 'A hidden number' : 'Number ' + el.dataset.v),
    part(ctx, el) { const j = el.closest && el.closest('.wyt [data-j]'); if (j) return 'j' + j.dataset.j; const c = el.closest && el.closest('.wyt [data-v]'); return c ? 'v' + c.dataset.v : null; },
    getCol(ctx, id) { const s = ctx.s; return id[0] === 'j' ? s.col[id] || null : (s.sh[+id.slice(1)] !== 1 && s.sh[+id.slice(1)]) || null; },
    setCol(ctx, id, c) {
      const s = ctx.s;
      if (id[0] === 'j') { if (!s.jumps[+id.slice(1)]) return; if (c) s.col[id] = c; else delete s.col[id]; return; }
      const v = +id.slice(1); if (!onChart(s, v)) return; if (c) s.sh[v] = c; else delete s.sh[v];
    },
    takeJump(s, i) { s.jumps.splice(i, 1); const c = {}; Object.keys(s.col).forEach(k => { if (k[0] !== 'j') { c[k] = s.col[k]; return; } const n = +k.slice(1); if (n < i) c[k] = s.col[k]; else if (n > i) c['j' + (n - 1)] = s.col[k]; }); s.col = c; },
    // a tap acts at once (no pop-up)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const j = el.closest && el.closest('[data-j]'), q = el.closest && el.closest('[data-v]');
      if (j) {
        const i = +j.dataset.j, jj = s.jumps[i]; if (!jj) return;
        if (jj[1] > jj[0]) { ctx.act(() => { s.jumps[i] = [jj[1], jj[0]]; }); return ctx.toast(`${jj[1]} to ${jj[0]}: 10 less`); }
        ctx.act(() => this.takeJump(s, i)); return ctx.toast('Jump taken away');
      }
      if (!q) return;
      const v = +q.dataset.v;
      if (s.hid.includes(v)) {         // a "?": tap shows it, tap again hides it
        if (!ctx.shown('q' + v)) { ctx.act(() => { s.rev['q' + v] = true; }); return ctx.toast('It is ' + v); }
        return ctx.act(() => { s.rev['q' + v] = false; s.all = false; });
      }
      if (s.tap === 'j') {
        const up = v + 10;
        if (!inRange(s, up)) return ctx.toast('There is no number 10 more on this chart');
        if (s.jumps.some(x => x[0] === v && x[1] === up)) return ctx.toast('That jump is already there');
        return ctx.act(() => { s.jumps.push([v, up]); if (!onChart(s, up)) s.r1 = Math.min(s.rows - 1, s.r1 + 1); });
      }
      if (s.tap === 'h') return ctx.act(() => { if (!s.hid.includes(v)) s.hid.push(v); s.rev['q' + v] = false; s.all = false; });
      ctx.act(() => this.shade(s, v, !s.sh[v]));
    },
    mount(ctx) {
      W1.gestures(ctx, {
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-v]'); if (!u) return; const v = +u.dataset.v, s = ctx.s;
          if (isHid(ctx, v)) return;
          if (first) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = !s.sh[v]; }
          if (!g.seen) return;
          if (g.seen.has(v)) return; g.seen.add(v); this.shade(s, v, g.val); ctx.draw();
        },
        noRing: () => true,
      });
    },
    numC(ctx, v) { const G = geo(ctx.s), [x, y] = G.at(v); return P2S(ctx, x + Q / 2, y + Q / 2); },
    first: s => s.start + s.r0 * 10,
    help: [
      { demo: 'paint', say: 'Drag across numbers to shade them.', show: ctx => { const a = def.first(ctx.s); return { pts: [def.numC(ctx, a + 1), def.numC(ctx, a + 5)] }; } },
      { demo: 'tap', say: 'Tap a number to shade it. Tap it again to unshade it.', show: ctx => ({ tap: true, pts: [def.numC(ctx, def.first(ctx.s) + 3)] }) },
      { demo: 'jump', say: 'Pick A tap: +10, then tap a number: an arrow goes to 10 more. Tap the arrow to turn it.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="tap"][data-cv="j"]')] }) },
      { demo: 'step', say: 'Use Multiples of − and + to shade a counting pattern.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="m"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap a ? on the chart to see the number.', show: ctx => { const h = ctx.s.hid.find(v => onChart(ctx.s, v)); return { tap: true, pts: [h != null ? def.numC(ctx, h) : elC(ctx, '[data-cc="tap"][data-cv="h"]')] }; } },
    ],
    tips: ['Ask "What is 10 more? 10 less?" and use A tap: +10. The arrow goes straight down one row; tap it to turn it around.',
      'Shade a pattern (count in 2s, 5s, 10s) by dragging, or with Multiples of − and +.',
      'Pick A tap: Hide, then tap numbers for a missing-number puzzle; Show answer shows them all.',
      'The gear has the 0 to 99 and 120 charts, Show every row, Clear the shading and Take away the jumps.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(def.first(ctx.s) + 1); return R2S(ctx, x, y, Q * 4, Q); }, say: 'Drag across numbers to shade them.', side: 'below' },
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(def.first(ctx.s) + 3); return R2S(ctx, x, y, Q, Q); }, say: 'Tap a number to do what A tap says.', side: 'right' },
      HELPBTN],
    geo, onChart,
  };
  TK.define(def);
})();
