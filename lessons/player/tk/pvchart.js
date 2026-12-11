/* Kit tool: pvchart (Place value chart). Key and setup keys as before: { k: 'pvchart', cols: ['Th','H','T','O','t','h'], digits | n | value, show: 'hidden' | 'number' | 'digits' }.
   Columns millions to thousandths with place value counters (or digit cards), exchange 10 for 1 and break 1 into 10.
   As the old tool: the number's digits load as counters; the columns run from the highest to the lowest place the
   number needs (never losing a digit); with no cols the chart has at least H T O; show 'number' shows the number at once,
   'hidden' has no number field, 'digits' opens with digit cards. pv100 / pv10 / pv1 (the old one-counter pieces) add one
   counter to Hundreds / Tens / Ones (opening the chart in Counters mode).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. + / − over each column; tap a column (or a counter) to pick
   it; drag a counter one column left = exchange 10 for 1 (right = break 1 into 10); ring 10 counters = exchange; drag a
   counter off the chart = take it away; tap a digit's ? to show it (tap it again to hide it). Under the picture, for the
   picked column: Exchange 10 for 1, Break 1 into 10; behind the gear: Counters | Digits, Bigger places − / +, Smaller
   places − / +. Show steps: each column, biggest first (2 hundreds = 200). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, fmt, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  // [power, heading, name, counter label, colour, one]
  const PV = [[6, 'M', 'Millions', '1,000,000', '#16a085', 'million'], [5, 'HTh', 'Hundred thousands', '100,000', '#d35400', 'hundred thousand'], [4, 'TTh', 'Ten thousands', '10,000', '#8e44ad', 'ten thousand'],
    [3, 'Th', 'Thousands', '1,000', '#2f6fbd', 'thousand'], [2, 'H', 'Hundreds', '100', '#3f9b3a', 'hundred'], [1, 'T', 'Tens', '10', '#f2b705', 'ten'], [0, 'O', 'Ones', '1', '#e04a3a', 'one'],
    [-1, 't', 'Tenths', '0.1', '#e86fa6', 'tenth'], [-2, 'h', 'Hundredths', '0.01', '#7d5ba6', 'hundredth'], [-3, 'th', 'Thousandths', '0.001', '#2e9fb0', 'thousandth']];
  const INFO = p => PV.find(c => c[0] === p);
  const MAX = 20;
  const pvCol = x => { const s = String(x).trim(), lo = s.toLowerCase(); const e = PV.find(c => c[1] === s) || PV.find(c => c[2].toLowerCase() === lo || c[2].toLowerCase().replace(/s$/, '') === lo); return e ? e[0] : null; };
  function pvParse(v) {     // "3,045.27" -> {3: 3, 2: 0, 1: 4, 0: 5, -1: 2, -2: 7}
    const s = typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toFixed(3).replace(/0+$/, '')) : String(v == null ? '' : v).replace(/[,\s$¢]/g, '');
    const m = s.match(/^(\d*)(?:\.(\d*))?$/); if (!m || s === '') return null;
    const I = (m[1] || '').replace(/^0+(?=\d)/, ''), F = (m[2] || '').slice(0, 3), out = {};
    for (let k = 0; k < I.length; k++) { const p = I.length - 1 - k; if (p <= 6) out[p] = +I[k]; }
    for (let k = 0; k < F.length; k++) out[-(k + 1)] = +F[k];
    return out;
  }
  const one = (p, n) => n === 1 ? INFO(p)[5] : INFO(p)[5] + 's';
  const cnt = (s, p) => s.n[p] || 0;
  // the value in thousandths (whole numbers, so no rounding errors)
  const milli = s => s.cols.reduce((a, p) => a + cnt(s, p) * Math.pow(10, p + 3), 0);
  function valueTxt(s) {
    const tot = milli(s), dec = Math.max(0, -Math.min(...s.cols)), I = Math.floor(tot / 1000), F = Math.round(tot % 1000);
    return fmt(I) + (dec ? '.' + String(F).padStart(3, '0').slice(0, dec) : '');
  }
  const range = (hi, lo) => { const o = []; for (let p = hi; p >= lo; p--) o.push(p); return o; };
  // the chart laid out for its room (Tim, 4 Dec: the picture fills the tool area): counters per row (counters) or the
  // column width (digits) chosen so the chart draws biggest in the room's shape; kept on s._fit (not saved)
  const HB = 92;           // the heading boxes (the place letter, with the − / + steppers beside it, and its name)
  function geo(s, f) {
    f = f || s._fit || {};
    const n = s.cols.length, hasPt = s.cols.includes(0) && s.cols.includes(-1), PT = hasPt ? 36 : 0, r = 23, sp = 2 * r + 6;
    const per = f.per || 3, cw = Math.max(n > 7 ? 136 : 150, f.cw || 0, per * sp + 14);
    const maxN = Math.max(9, ...s.cols.map(p => cnt(s, p))), rows = Math.ceil(maxN / per);
    const by = HB + 12, bodyH = s.mode === 'digits' ? 170 : rows * sp + 22, dy = by + bodyH + 10;
    const W = n * cw + PT + 8, H = s.mode === 'digits' ? by + bodyH + 4 : dy + 80;
    const X = p => 4 + s.cols.indexOf(p) * cw + (p < 0 && hasPt ? PT : 0);
    const at = (p, k) => [X(p) + cw / 2 + ((k % per) - (per - 1) / 2) * sp, by + 12 + r + Math.floor(k / per) * sp];
    return { n, hasPt, PT, cw, per, r, sp, by, bodyH, dy, W, H, X, at };
  }
  // the − / + steppers fit beside a heading's letter (k: screen px per drawing unit)
  const stepsFit = (G, k) => G.cw * k >= 124 + 40 * k && k >= 0.72;
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    let best = {}, bk = 0;
    if (rm.w > 40 && rm.h > 40) {
      const tries = [];
      if (s.mode === 'digits') [150, 180, 210, 240, 280, 330].forEach(cw => tries.push({ cw }));
      else [3, 4, 5, 6, 7, 8, 10].forEach(per => [0, 20, 40, 60, 80].forEach(d => tries.push({ per, cw: per * 52 + 14 + d })));
      // a layout with room for the − / + steppers on its headings first (so they stay put as the room changes), then the biggest
      // (and of two about as big, the one that fills more of the room)
      let bs = false, bf = 0;
      tries.forEach(f => { const G = geo(s, f), k = Math.min(rm.w / G.W, rm.h / G.H), st = stepsFit(G, k), fl = G.W * G.H * k * k;
        if ((st && !bs) || (st === bs && (k > bk * 1.03 || (k > bk * 0.97 && fl > bf)))) { bk = Math.max(k, st === bs ? bk : 0); best = f; bs = st; bf = fl; } });
    }
    Object.defineProperty(s, '_fit', { value: best, writable: true, configurable: true, enumerable: false });
  }
  // the column under a drawing point (or null outside the chart)
  function colAt(s, G, x, y) {
    if (y < 0 || y > G.H + 30) return null;
    for (const p of s.cols) { const x0 = G.X(p); if (x >= x0 - (p === -1 && G.hasPt ? G.PT / 2 : 0) && x < x0 + G.cw + (p === 0 && G.hasPt ? G.PT / 2 : 0)) return p; }
    return null;
  }

  /* Show me, "what number is this?" (tool audit redesign 3, Tim 11 Dec): the problem's counters on the chart; one place a step,
     biggest first: "3 tenths. Write 3 in the tenths place." (its digit box shows, blue); the last step reads the number. */
  function readPlan(ctx, P) {
    const S0 = JSON.parse(ctx.start); if (!S0 || S0.mode !== 'counters' || !Array.isArray(S0.cols)) return null;
    const cols = S0.cols.slice(), c = p => (S0.n && S0.n[p]) || 0;
    if (cols.length > 5 || cols.some(p => c(p) > 9) || !cols.some(p => c(p))) return null;
    const val = milli({ cols, n: S0.n }) / 1000, ans = (P && P.ans) || [];
    if (ans.length ? !ans.some(x => Math.abs(x - val) < 1e-9) : !/\b(write|what|which) (the |this )?number\b|as a (decimal|number)/i.test(String(P.text || ''))) return null;
    const SP = (k, x) => `<span class="dm-${k}">${x}</span>`, E = TK.EQ, eqOp = '<span class="eq-op">=</span>';
    const nm = (p, n) => n === 1 ? INFO(p)[5] : INFO(p)[2].toLowerCase(), place = p => INFO(p)[5];
    // the places to say: from the biggest with counters down to the smallest column (a 0 between them is said too)
    const top = cols.find(p => c(p)), use = cols.filter(p => p <= top && (p >= 0 || c(p) || cols.some(q => q < p && c(q))) || p === 0);
    const txt = valueTxt({ cols, n: S0.n }), dimLead = cols.filter(p => p > top);
    const steps = use.map(p => ({ say: `${SP('y', c(p))} ${nm(p, c(p))}.<br>Write ${c(p)} in the ${place(p)}s place.`,
      hi: [`.pv-col[data-col="${p}"]`, `[data-dg="${p}"] rect`], run: S => { S.rev['d' + p] = true; dimLead.forEach(q => { S.rev['d' + q] = true; }); } }));
    const lst = use.filter(p => c(p)).map(p => `${c(p)} ${nm(p, c(p))}`), B = TK.EQ.b;
    const end = TK.EQ.end('Each digit tells how many are in its place.', `${lst.length <= 2 ? lst.join(' and ') : lst.join(', ')} is ${B(txt)}.`, 'Place by place, each digit in its space!');
    steps.push({ say: `${use.map(p => `${c(p)} ${nm(p, c(p))}`).join(', ')}.<br>The number is ${SP('a', txt)}.${end}`, run: S => { cols.forEach(p => { S.rev['d' + p] = true; }); S.rev.n = true; S.dmA = 'n'; } });
    if (steps.length < 2 || steps.length > 6) return null;
    const gl = cols.filter(p => c(p)).map(p => `<span class="eq-pv">${E.g(c(p))}<span class="eq-w">${nm(p, c(p))}</span></span>`);
    const giv = gl.length > 2 ? gl.join('') : gl.join('<span class="eq-w">and</span>');
    return { eq: done => `${giv}${eqOp}${E.a(txt, done)}`, steps };
  }
  const def = {
    key: 'pvchart', aliases: ['pv100', 'pv10', 'pv1'], title: 'Place value chart', icon: '▥', place: 'band', kit: 'Counting', headH: 0, winId: 'p-pvchart', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW, 1400, ctx.s.cols.length * 170 + 120),
    init(cfg, ctx) {
      const key = ctx.key, piece = { pv100: 2, pv10: 1, pv1: 0 }[key] != null ? { pv100: 2, pv10: 1, pv1: 0 }[key] : (cfg.k && { pv100: 2, pv10: 1, pv1: 0 }[cfg.k]);
      const has = Object.keys(cfg).length > 0;
      let dg = cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value;
      if (!has && dg == null && piece == null) dg = 245;
      const d = pvParse(dg) || {};
      let want = (Array.isArray(cfg.cols) ? cfg.cols : typeof cfg.cols === 'string' ? cfg.cols.split(/[\s,]+/) : []).map(pvCol).filter(p => p != null);
      if (!want.length) want = [2, 1, 0];
      if (cfg.cols == null) want.push(2, 1, 0);
      Object.keys(d).forEach(k => { if (d[k] || +k < 0) want.push(+k); });       // never lose a digit
      const cols = range(Math.max(...want), Math.min(...want)), n = {};
      cols.forEach(p => { n[p] = d[p] || 0; });
      if (piece != null) { if (!cols.includes(piece)) cols.push(piece); n[piece] = (n[piece] || 0) + 1; }
      // where it goes (TOOL_AUDIT): a wide chart (6+ columns) is a band across the stage, a smaller one a tab beside the problem
      ctx.def.place = cols.length >= 6 ? 'band' : 'tab';
      const show = cfg.show === 'hidden' || cfg.show === 'number' ? cfg.show : 'tap';
      const s = { cols, n, mode: cfg.show === 'digits' ? 'digits' : 'counters', show };
      s.rev = show === 'number' ? { n: true } : {};
      if (s.mode === 'digits') cols.forEach(p => { s.rev['d' + p] = true; });
      return s;
    },
    col0: () => ({ c: {}, d: {}, k: {} }),
    fix(ctx) { const s = ctx.s; ['c', 'd', 'k'].forEach(x => { if (!s.col[x] || typeof s.col[x] !== 'object') s.col[x] = {}; }); s.n = s.n || {}; },
    sync(s) { s.cols.forEach(p => { const a = s.col.c[p] = s.col.c[p] || [], c = cnt(s, p); if (a.length > c) a.length = c; while (a.length < c) a.push(null); }); },
    read(ctx) { const s = ctx.s; return s.show === 'hidden' ? [] : [{ k: 'n', label: 'Number', val: valueTxt(s), big: true }]; },
    // what the model shows (tools_touch_test): the counters' number (in Counters mode), the digits on show, the number field
    shows(ctx) { const s = ctx.s, out = s.mode === 'counters' ? [valueTxt(s)] : []; s.cols.forEach(p => { if (ctx.shown('d' + p)) out.push(String(cnt(s, p))); }); if (s.show !== 'hidden' && ctx.shown('n')) out.push(valueTxt(s)); return out; },
    // the number is the answer: its field and its digits stay "?" (show: 'number' would show it at once)
    hideAnswer(cfg, A) { const v = W1.num(cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value); if (cfg.show === 'number' && A.hit(v)) cfg.show = 'tap'; return cfg; },
    // the picked column (a tap on it, or on one of its counters): the ones, else the lowest
    pick: ctx => { const s = ctx.s, p = ctx.sel && ctx.sel.col; return s.cols.includes(p) ? p : s.cols.includes(0) ? 0 : s.cols[s.cols.length - 1]; },
    controls(ctx) {
      const s = ctx.s, p = this.pick(ctx), hi = s.cols[0], lo = s.cols[s.cols.length - 1], nm = INFO(p)[2];
      const keep = () => { ctx.sel = { col: p }; };
      return [
        { t: 'btn', k: 'up', label: `${nm}: exchange 10 for 1`, html: 'Exchange', ic: 'make', pri: cnt(s, p) >= 10, dis: !this.canUp(s, p), why: this.why(s, 'up', p), run: () => { keep(); return this.up(ctx, p); } },
        { t: 'btn', k: 'down', label: `${nm}: break 1 into 10`, html: 'Break', ic: 'brk', dis: !this.canDown(s, p), why: this.why(s, 'down', p), run: () => { keep(); return this.down(ctx, p); } },
        s.mode === 'counters' && !ctx._heads ? { t: 'step', k: 'cn', label: nm, val: cnt(s, p), min: 0, max: MAX, inc: () => { keep(); return this.step(ctx, p, 1); }, dec: () => { keep(); return this.step(ctx, p, -1); } } : null,
        { t: 'seg', k: 'mode', label: 'Show the places with', val: s.mode, opt: true, opts: [['counters', 'Counters'], ['digits', 'Digits']], pick: v => { s.mode = v; if (v === 'digits') s.cols.forEach(q => { s.rev['d' + q] = true; }); } },
        { t: 'step', k: 'hi', label: 'Bigger places', val: hi, html: INFO(hi)[1], min: lo, max: 6, opt: true, inc: () => this.cut(ctx, hi + 1, lo), dec: () => { if (this.cut(ctx, hi - 1, lo) === false) { ctx.toast(`Take the ${INFO(hi)[2].toLowerCase()} away first`); return false; } } },
        { t: 'step', k: 'lo', label: 'Smaller places', val: -lo, html: INFO(lo)[1], min: -hi, max: 3, opt: true, inc: () => this.cut(ctx, hi, lo - 1), dec: () => { if (this.cut(ctx, hi, lo + 1) === false) { ctx.toast(`Take the ${INFO(lo)[2].toLowerCase()} away first`); return false; } } },
      ];
    },
    // Show steps: each column, biggest first, lit (its column and digit), with its value and the running total
    // Show me (M18, the Part A demo look): a + b or a − b in counters, the problem's own numbers (whole numbers). Make a,
    // put in b (or break a bigger counter when a column has too few), exchange 10 for 1, take b away, read the answer (blue)
    demo(ctx, P) {
      const ex = P && P.ex; if (!ctx.start) return null;
      if (!ex) return readPlan(ctx, P);
      if (ex.op !== '+' && ex.op !== '-') return null;
      let { a, b, r } = ex; if (ex.miss === 'b' || b == null) return null;
      r = ex.op === '+' ? a + b : a - b;
      if (![a, b, r].every(v => Number.isInteger(v) && v >= 0 && v < 1e7) || !b) return null;
      const S0 = JSON.parse(ctx.start), hi = Math.max(String(Math.max(a, r, b)).length - 1, 0), cols = range(Math.max(hi, ...S0.cols), Math.min(0, ...S0.cols));
      const dig = (v, q) => Math.floor(v / Math.pow(10, q)) % 10, SP = (k, x) => `<span class="dm-${k}">${x}</span>`, E = TK.EQ, eqOp = '<span class="eq-op">=</span>';
      const nm = (q, k) => k === 1 ? INFO(q)[5] : INFO(q)[2].toLowerCase(), list = (v, k) => cols.filter(q => q >= 0 && dig(v, q)).map(q => `${dig(v, q)} ${nm(q, dig(v, q))}`);
      const ways = v => { const L = list(v); return L.length ? L.join(', ') : '0'; };
      const setN = (S, v) => { S.cols = cols.slice(); S.n = {}; cols.forEach(q => { S.n[q] = q >= 0 ? dig(v, q) : 0; }); S.rev = {}; };
      const steps = [{ say: `Make ${SP('y', fmt(a))}: ${ways(a)}.`, run: S => setN(S, a) }];
      const n = {}; cols.forEach(q => { n[q] = q >= 0 ? dig(a, q) : 0; });
      const ex1 = [];          // the exchanges, ones first
      if (ex.op === '+') {
        steps.push({ say: `Put in ${SP('y', fmt(b))}: ${ways(b)}.`, run: S => { cols.forEach(q => { if (q >= 0) S.n[q] += dig(b, q); }); } });
        cols.forEach(q => { if (q >= 0) n[q] += dig(b, q); });
        for (let q = 0; q < hi; q++) if (n[q] >= 10) { n[q] -= 10; n[q + 1] += 1; ex1.push(q); }
        const ch = ex1.map(q => `10 ${nm(q, 10)} make 1 ${nm(q + 1, 1)}`);
        if (ex1.length) steps.push({ say: `${ch.length > 2 ? ch.slice(0, 2).join('. ') + ' …' : ch.join('. ')}. Exchange.`,
          run: S => { ex1.forEach(q => { S.n[q] -= 10; S.n[q + 1] += 1; }); } });
      } else {
        // break first, then take away (column by column, ones first)
        const br = []; let why = '';
        for (let q = 0; q <= hi; q++) { const want = dig(b, q); if (n[q] >= want) continue;
          if (!why) why = `Only ${n[q]} ${nm(q, n[q])}: not enough to take away ${want}.`;
          let k = q + 1; while (k <= hi && !n[k]) k++; if (k > hi) return null;
          for (let j = k; j > q; j--) { n[j] -= 1; n[j - 1] += 10; br.push(j); } }
        const ch = br.map(j => `break 1 ${nm(j, 1)} into 10 ${nm(j - 1, 10)}`);
        if (br.length) steps.push({ say: `${why} ${(ch.length > 2 ? ch.slice(0, 2).join(', ') + ' …' : ch.join(', ')).replace(/^b/, 'B')}.`,
          run: S => { br.forEach(j => { S.n[j] -= 1; S.n[j - 1] += 10; }); } });
        steps.push({ say: `Take away ${SP('o', fmt(b))}: ${ways(b)}.`, run: S => { cols.forEach(q => { if (q >= 0) S.n[q] -= dig(b, q); }); } });
      }
      const pl = ex.op === '+', B = TK.EQ.b, moved = pl ? ex1.length > 0 : steps.length > 2;
      const end = TK.EQ.end(pl ? `Check: ${fmt(r)} − ${fmt(b)} = ${fmt(a)}.` : `Check: ${fmt(r)} + ${fmt(b)} = ${fmt(a)}.`,
        pl ? `${fmt(a)} plus ${fmt(b)} is ${B(fmt(r))}.` : `${fmt(a)} take away ${fmt(b)} is ${B(fmt(r))}.`,
        pl ? (moved ? 'Ten in a place? Swap it up a space!' : 'Add place by place, every space!') : (steps.length > 2 ? 'Not enough? Break one up!' : 'Take place by place, every space!'));
      steps.push({ say: `Read the chart: ${ways(r)}.<br>So ${fmt(a)} ${ex.op === '+' ? '+' : '−'} ${fmt(b)} = ${SP('a', fmt(r))}.${end}`, run: S => { S.n = {}; cols.forEach(q => { S.n[q] = q >= 0 ? dig(r, q) : 0; }); S.rev.n = true; cols.forEach(q => { S.rev['d' + q] = true; }); } });
      if (steps.length < 2 || steps.length > 6) return null;
      return { eq: done => `${E.g(fmt(a))}${E.op(ex.op)}${E.g(fmt(b))}${eqOp}${E.a(fmt(r), done)}`, steps };
    },
    steps(ctx) {
      const s = ctx.s, ps = s.cols.filter(p => cnt(s, p) || p >= 0), dec = Math.max(0, -Math.min(...s.cols));
      const f = m => { const I = Math.floor(m / 1000), F = Math.round(m % 1000); return fmt(I) + (dec && F ? '.' + String(F).padStart(3, '0').slice(0, dec).replace(/0+$/, '') : ''); };
      let tot = 0;
      return ps.map((p, i) => { const c = cnt(s, p), m = c * Math.pow(10, p + 3), was = tot; tot += m;
        const say = `${c} ${one(p, c)} = ${f(m)}. ` + (i ? `${f(was)} + ${f(m)} = ${f(tot)}` : `So far: ${f(tot)}`) + (i === ps.length - 1 ? `. The number is ${valueTxt(s)}.` : '');
        return { say, run: S => { S.rev['d' + p] = true; }, hi: [`.pv-col[data-col="${p}"]`, `[data-dg="${p}"] rect`] }; });
    },
    setNum(s, v) {
      if (!(v >= 0) || v >= 1e7) return false;
      const d = pvParse(String(+v.toFixed(3))); if (!d) return false;
      const ks = Object.keys(d).map(Number).filter(k => d[k] || k < 0), hi = Math.max(...s.cols, ...ks), lo = Math.min(...s.cols, ...ks);
      s.cols = range(hi, lo); s.cols.forEach(p => { s.n[p] = d[p] || 0; }); s.col.c = {};
    },
    cut(ctx, hi, lo) {
      if (hi > 6 || lo < -3 || hi < lo) return false;
      const s = ctx.s, cols = range(hi, lo);
      if (s.cols.some(p => !cols.includes(p) && cnt(s, p))) return false;
      s.cols = cols; cols.forEach(p => { if (s.n[p] == null) s.n[p] = 0; }); Object.keys(s.n).forEach(p => { if (!cols.includes(+p)) delete s.n[p]; });
    },
    answer(ctx, on) { void on; },
    summary: ctx => { const s = ctx.s; return { cols: s.cols.map(p => INFO(p)[1]), counts: s.cols.map(p => cnt(s, p)), number: valueTxt(s), mode: s.mode, coloured: Object.values(s.col.c).reduce((a, x) => a + x.filter(Boolean).length, 0) + Object.keys(s.col.d).length + Object.keys(s.col.k).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx; this.sync(s); ctx._inDraw = true; fitRoom(ctx);
      const G = geo(s), sel = ctx.sel || {}, selIds = new Set(sel.ids || []);
      let g = '';
      s.cols.forEach(p => {
        const [, sh, name, lab, col] = INFO(p), x = G.X(p), c = cnt(s, p), kc = s.col.k[p];
        g += `<g class="pv-head" pointer-events="none"><rect class="pv-hbg" x="${x + 3}" y="2" width="${G.cw - 6}" height="${HB}" rx="14" style="fill:${kc || col}"/>` +
          `<text x="${x + G.cw / 2}" y="36" font-size="38" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="t-ink">${sh}</text>` +
          `<text x="${x + G.cw / 2}" y="76" font-size="${Math.min(19, (G.cw - 12) / (name.length * 0.52))}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${name}</text></g>`;
        g += `<rect class="pv-col${sel.col === p ? ' hi' : ''}" data-col="${p}" x="${x + 3}" y="${G.by}" width="${G.cw - 6}" height="${G.bodyH}" rx="14"${kc ? ` style="fill:${kc};fill-opacity:.18"` : ''}/>`;
        if (s.mode === 'digits') {
          const on = ctx.shown('d' + p), dc = s.col.d[p];
          g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${x + G.cw / 2 - 48}" y="${G.by + G.bodyH / 2 - 60}" width="96" height="120" rx="14" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:6"` : ''}/>` +
            `<text x="${x + G.cw / 2}" y="${G.by + G.bodyH / 2 + 4}" font-size="${c > 9 ? 64 : 86}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        } else {
          for (let k = 0; k < c; k++) {
            const [cx, cy] = G.at(p, k), cc = s.col.c[p][k], fs = Math.min(18, (2 * G.r - 8) / (lab.length * 0.58));
            g += `<g class="pv-ctr${selIds.has(p + '_' + k) ? ' sel' : ''}" data-ctr="${p}_${k}"><circle class="pv-ring" cx="${cx}" cy="${cy}" r="${G.r + 4}"/><circle cx="${cx}" cy="${cy}" r="${G.r}" class="pv-disc" style="fill:${cc || col}"/>` +
              `<circle cx="${cx}" cy="${cy}" r="${G.r - 4}" class="pv-in"/><text x="${cx}" y="${cy + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${(cc || col) === '#f2b705' || cc === '#FDD835' ? 'pv-lab dk' : 'pv-lab'}" pointer-events="none">${lab}</text></g>`;
          }
          const on = ctx.shown('d' + p), dc = s.col.d[p], cx = x + G.cw / 2;
          g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${cx - 40}" y="${G.dy}" width="80" height="76" rx="12" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:5"` : ''}/>` +
            `<text x="${cx}" y="${G.dy + 40}" font-size="${c > 9 ? 40 : 50}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        }
      });
      if (G.hasPt) { const x = G.X(-1) - G.PT / 2; g += `<circle cx="${x}" cy="${G.by + G.bodyH - 18}" r="9" class="pv-pt"/>` + (s.mode === 'counters' ? `<circle cx="${x}" cy="${G.dy + 62}" r="7" class="pv-pt"/>` : ''); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Place value chart">${g}</svg>`;
      size(ctx, G.W, G.H);
      this.heads(ctx, G); ctx._inDraw = false;
    },
    // − / + on each heading, beside its letter (the heading band lies over the chart's heading boxes, so it takes no
    // height of its own); hidden when a column is too small for them (the bar then has the column's stepper)
    heads(ctx, G) {
      const { v, s } = ctx; G = G || geo(s);
      const k = (v.pic.clientWidth || 800) / G.W, steps = stepsFit(G, k), key = s.cols.join(',') + ':' + steps + ':' + G.W + 'x' + G.H;
      if (ctx._heads !== steps) { const was = ctx._heads; ctx._heads = steps; if (was != null && !ctx._inDraw) setTimeout(() => { if (ctx.root.isConnected) ctx.draw(); }, 0); }
      if (v.head.dataset.cols === key) return; v.head.dataset.cols = key;
      v.head.innerHTML = steps ? s.cols.map(p => {
        const x = G.X(p);
        return `<div class="wy-colh w1-colh" style="left:${(x + 3) / G.W * 100}%;width:${(G.cw - 6) / G.W * 100}%;top:${2 / G.H * 100}%;height:${72 / G.H * 100}%"><button type="button" class="wy-step" data-c="${p}" data-d="-1" title="Take away 1 ${one(p, 1)}" aria-label="Take away 1 ${one(p, 1)}">${icon('minus')}</button>` +
          `<button type="button" class="wy-step" data-c="${p}" data-d="1" title="Add 1 ${one(p, 1)}" aria-label="Add 1 ${one(p, 1)}">${icon('plus')}</button></div>`;
      }).join('') : '';
    },
    step(ctx, p, d) {
      const s = ctx.s, c = cnt(s, p) + d;
      if (c < 0) { ctx.toast(`There are no ${one(p, 2)} to take away`); return false; }
      if (c > MAX) { ctx.toast(`That column is full (${MAX})`); return false; }
      s.n[p] = c; if (d > 0) s.col.c[p].push(null); else s.col.c[p].pop();
    },
    why(s, op, p) {
      if (op === 'up') return p + 1 > 6 ? 'There is no bigger place' : cnt(s, p) < 10 ? `You need 10 ${one(p, 2)} to exchange` : `The ${INFO(p + 1)[2]} column is full`;
      return p - 1 < -3 ? 'There is no smaller place' : !cnt(s, p) ? `There are no ${one(p, 2)} to break` : `The ${INFO(p - 1)[2]} column is too full`;
    },
    canUp: (s, p) => p + 1 <= 6 && cnt(s, p) >= 10 && cnt(s, p + 1) < MAX,
    canDown: (s, p) => p - 1 >= -3 && cnt(s, p) >= 1 && cnt(s, p - 1) <= MAX - 10,
    addCol(s, p) { if (s.cols.includes(p)) return; if (p > s.cols[0]) s.cols.unshift(p); else s.cols.push(p); s.n[p] = 0; s.col.c[p] = []; },
    // 10 counters (these first) -> 1 counter one place left; its colour is theirs when all 10 match
    up(ctx, p, want) {
      const s = ctx.s; if (!this.canUp(s, p)) { ctx.toast(this.why(s, 'up', p)); return false; }
      this.addCol(s, p + 1); this.sync(s);
      const a = s.col.c[p], ids = (want || []).filter(i => i < a.length).slice(0, 10);
      for (let i = a.length - 1; ids.length < 10 && i >= 0; i--) if (!ids.includes(i)) ids.push(i);
      const cs = ids.map(i => a[i]), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      ids.sort((x, y) => y - x).forEach(i => a.splice(i, 1));
      s.n[p] -= 10; s.n[p + 1] = cnt(s, p + 1) + 1; s.col.c[p + 1].push(same);
      ctx.toast(`10 ${one(p, 2)} make 1 ${one(p + 1, 1)}`);
    },
    down(ctx, p, k) {
      const s = ctx.s; if (!this.canDown(s, p)) { ctx.toast(this.why(s, 'down', p)); return false; }
      this.addCol(s, p - 1); this.sync(s);
      const a = s.col.c[p], [c] = a.splice(clamp(k == null ? a.length - 1 : k, 0, a.length - 1), 1);
      s.n[p]--; s.n[p - 1] = cnt(s, p - 1) + 10; for (let i = 0; i < 10; i++) s.col.c[p - 1].push(c || null);
      ctx.toast(`1 ${one(p, 1)} makes 10 ${one(p - 1, 2)}`);
    },
    take(ctx, p, ids) { const s = ctx.s; ids.slice().sort((x, y) => y - x).forEach(i => { if (i < cnt(s, p)) { s.n[p]--; s.col.c[p].splice(i, 1); } }); },
    parts: '[data-ctr], [data-dg], [data-col]',
    partLabel: (ctx, el) => el.dataset.ctr ? `1 ${one(+el.dataset.ctr.split('_')[0], 1)} counter` : el.dataset.dg != null ? `${INFO(+el.dataset.dg)[2]} digit` : `${INFO(+el.dataset.col)[2]} column`,
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-ctr], .wyt [data-dg], .wyt [data-col]'); if (!c) return null;
      return c.dataset.ctr ? 'c' + c.dataset.ctr : c.dataset.dg != null ? 'd' + c.dataset.dg : 'k' + c.dataset.col;
    },
    getCol(ctx, id) { const s = ctx.s, t = id[0], r = id.slice(1); if (t === 'c') { const [p, k] = r.split('_'); return (s.col.c[p] || [])[+k] || null; } return s.col[t][r] || null; },
    setCol(ctx, id, c) {
      const s = ctx.s, t = id[0], r = id.slice(1);
      if (t === 'c') { const [p, k] = r.split('_'), a = s.col.c[p]; if (a && +k < a.length) a[+k] = c; return; }
      if (c) s.col[t][r] = c; else delete s.col[t][r];
    },
    // a tap acts at once (no pop-up): a counter or a column picks that column; a digit's ? shows it, a shown digit hides
    tap(ctx, el) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]'), d = el.closest && el.closest('[data-dg]'), k = el.closest && el.closest('[data-col]'), s = ctx.s;
      if (d) { const p = +d.dataset.dg; ctx.sel = { col: p }; return ctx.act(() => { const on = ctx.shown('d' + p); s.rev['d' + p] = !on; if (on) s.all = false; }); }
      const p = c ? +c.dataset.ctr.split('_')[0] : k ? +k.dataset.col : null;
      if (p != null) { ctx.sel = { col: p }; ctx.draw(); }
    },
    // pv100 / pv10 / pv1: one more counter in that place (opens the chart if it is not open)
    piece(key) {
      const p = { pv100: 2, pv10: 1, pv1: 0 }[key];
      const live = TK.live().find(c => c.def === def && c.win);
      if (!live) return TK.open(key, { k: key });
      live.act(() => { live.s.mode = 'counters'; this.addCol(live.s, p); this.sync(live.s); return this.step(live, p, 1); });
      live.toast(`1 ${one(p, 1)} added`);
      return live;
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) ctx.act(() => this.step(ctx, +b.dataset.c, +b.dataset.d)); });
      if (window.ResizeObserver) { const ro = new ResizeObserver(() => this.heads(ctx)); ro.observe(v.pic); }
      const G = () => geo(ctx.s);
      const lift = (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.p}_${ref.k}"]`); if (el) el.classList.toggle('sel', on); };
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); if (!c || ctx.s.mode !== 'counters') return null; const [p, k] = c.dataset.ctr.split('_').map(Number); return { p, k }; },
        lift,
        over: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]), out = pnt[1] > g.H + 10 || pnt[1] < -10 || t == null && (pnt[0] < 0 || pnt[0] > g.W);
          v.box.querySelectorAll('.pv-col').forEach(r => r.classList.toggle('hi', t != null && t !== ref.p && +r.dataset.col === t));
          if (out) return { text: 'Take it away' };
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return this.canUp(s, ref.p) ? { text: `Exchange 10 for 1 ${one(ref.p + 1, 1)}`, go: true } : { text: this.why(s, 'up', ref.p) };
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return this.canDown(s, ref.p) ? { text: `Break into 10 ${one(ref.p - 1, 2)}`, go: true } : { text: this.why(s, 'down', ref.p) };
          return { text: `1 ${one(ref.p, 1)}` };
        },
        drop: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]);
          if (pnt[1] > g.H + 10 || pnt[1] < -10 || (t == null && (pnt[0] < -20 || pnt[0] > g.W + 20))) return ctx.act(() => this.take(ctx, ref.p, [ref.k]));
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return ctx.act(() => this.up(ctx, ref.p, [ref.k]));
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return ctx.act(() => this.down(ctx, ref.p, ref.k));
          ctx.draw();
        },
        ring: (ids, rect, e) => {
          const s = ctx.s, p = this._ringP; if (p == null) return ctx.draw();
          if (ids.length >= 10 && this.canUp(s, p)) return ctx.act(() => this.up(ctx, p, ids));
          ctx.sel = { col: p }; ctx.draw(); void e;
        },
        inside: r => {
          const s = ctx.s, g = G(); if (s.mode !== 'counters') return [];
          const p = colAt(s, g, r[0] + Math.min(r[2], 30), r[1] + 4); this._ringP = p; if (p == null) return [];
          const ids = [];
          for (let k = 0; k < cnt(s, p); k++) { const [cx, cy] = g.at(p, k), inn = W1.inRect(r, cx, cy); const el = v.box.querySelector(`[data-ctr="${p}_${k}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(k); }
          return ids;
        },
        good: ids => ids.length >= 10,
      });
    },
    ctrC(ctx, p, k) { const g = geo(ctx.s), [x, y] = g.at(p, k); return P2S(ctx, x, y); },
    help: [
      { demo: 'step', say: 'Tap + or − above a column to add or take away a counter.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-step[data-d="1"]') || def.ctrC(ctx, ctx.s.cols[ctx.s.cols.length - 1], 0)] }) },
      { demo: 'drag', say: 'Drag a counter one column left to exchange 10 for 1. Right breaks it into 10.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[s.cols.length - 1], g = geo(s); return { pts: [def.ctrC(ctx, p, 0), P2S(ctx, g.X(p) - g.cw * 0.2, g.by + 40), P2S(ctx, g.X(p) - g.cw * 0.5, g.by + 60)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 counters. They make 1 of the next place.', show: ctx => { const s = ctx.s, p = s.cols[s.cols.length - 1], g = geo(s); return { pts: ellipse(ctx, g.X(p) + g.cw / 2, g.by + 110, g.cw * 0.5, 110) }; } },
      { demo: 'tap', say: 'Tap a column, then Exchange 10 for 1 or Break 1 into 10.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[0], g = geo(s); return { tap: true, pts: [cnt(s, p) && s.mode === 'counters' ? def.ctrC(ctx, p, 0) : P2S(ctx, g.X(p) + g.cw / 2, g.by + 30)] }; } },
      { demo: 'field', say: 'Tap a ? to see the digit or the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || elC(ctx, '[data-dg]')] }) },
    ],
    tips: ['Ask "How many tens make 1 hundred?" before a student drags 10 tens to the Hundreds, then let them check.',
      'Counters mode is the concrete step; switch to Digits to read the same number as digit cards.',
      'Keep the digits hidden (?) and ask students to count each column first; 👁 shows them all.',
      'Ringing 10 counters is the same move as exchanging 10 real counters for 1.',
      'The gear adds thousands (Bigger places) or decimal places (Smaller places); counters are never lost.'],
    coach: [
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[s.cols.length - 1]; return R2S(ctx, g.X(p), g.by, g.cw, Math.min(g.bodyH, 160)); }, say: 'Tap a column, then use the buttons under the chart.', side: 'above' },
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[Math.max(0, s.cols.length - 2)]; return R2S(ctx, g.X(p), g.by, g.cw * 2, 120); }, say: 'Drag a counter one column left to exchange 10 for 1.', side: 'above' },
      HELPBTN],
    geo, valueTxt, cnt, pvParse,
  };
  void esc;
  TK.define(def);
})();
