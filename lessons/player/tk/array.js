/* Kit tool: array (rows × columns of dots). Key and set-up keys as before: { k: 'array', rows, cols, split, showTotal, label }
   (+ total, answers / answer as the old tool's "?" values). rows or cols "?" are worked out from total and hidden until tapped;
   split: S splits after column S (5 × 7 = 5 × 5 + 5 × 2), the parts drawn red and yellow as before; showTotal: false leaves
   the total out of the header. On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a dot = split the array after
   its column (tap a dot by the split again = join); drag the split handle along the top; drag down across rows = color
   them; tap a "?" to show it. Under the picture: Rows − / +, Columns − / +; behind the gear: Split after − / +, Turn
   around. Show steps: each part's fact, then the total. Colours belong to the dots (they turn with Turn around). */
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
  const SP = 72, OX = 84, OY = 112;
  /* the drawing's box (the coordinates stay put: a dot is at OX + j * SP, OY + i * SP): the split handle and the columns
     label share one band over the array when the label fits beside the handle (else the handle goes over the label), the
     view starts at the top of that band (y0). A split's facts go under the array (braces), or beside it in a wide room
     (fr: each fact by a dot of its part's color), whichever draws the dots bigger (fluid: 'both') */
  // a split can stand at any column, 0 to the last (M18, Tim 8 Dec: 3 × 4 = 3 × 0 + 3 × 4): s.cut says there is one
  const on = s => !!s.cut;
  const facts = s => on(s) ? [[s.split, 's1'], [s.c - s.split, 's2']].map(([n, k]) => { const txt = `${s.r} × ${n} =`, val = String(s.r * n); return { n, k, txt, val, tw: txt.length * 15 + 8, bw: Math.max(52, val.length * 18 + 24) }; }) : [];
  function geo(s, fr) {
    fr = !!(on(s) && (fr != null ? fr : s._fr));
    const aw = s.c * SP, sx = OX + (on(s) ? s.split : s.c) * SP, lw = (String(s.c).length + 8) * 16;
    const lx = [OX + aw / 2, OX + lw / 2 + 4, OX + aw - lw / 2 - 4].find(x => x - lw / 2 >= OX - 22 && (x + lw / 2 < sx - 40 || x - lw / 2 > sx + 40));
    // under the array: each fact under its own brace when they fit side by side, else one fact a line (a dot of its
    // part's color first), so "3 × 1 = ?" and "3 × 3 = ?" never run into each other (M18, Tim's 4th example)
    const F = facts(s), cx = [OX + sx, sx + OX + aw].map(m => m / 2), half = f => (f.tw + f.bw) / 2;
    const side = F.length === 2 && cx[0] - half(F[0]) >= OX - 30 && cx[0] + half(F[0]) + 24 <= cx[1] - half(F[1]) && cx[1] + half(F[1]) <= OX + aw + 30;
    const one = lx != null, y0 = one ? OY - 66 : OY - 114, H = OY + s.r * SP + (on(s) && !fr ? (side ? 98 : 150) : 26), fx = OX + aw + 44;
    const sw = Math.max(0, ...F.map(f => 34 + f.tw + f.bw)), Wu = Math.max(OX + aw + 28, side ? 0 : OX + aw / 2 + sw / 2 + 20);
    const fw = Math.max(0, ...facts(s).map(f => 34 + f.tw + f.bw));
    return { W: fr ? fx + fw + 12 : Wu, side, y0, H: H - y0, fr, fx, lx: one ? lx : OX + aw / 2, ly: OY - (one ? 42 : 40), gy: OY - (one ? 42 : 88),
      x: j => OX + j * SP + SP / 2, y: i => OY + i * SP + SP / 2 };
  }
  // the facts' place for this room: beside the array when that draws it bigger
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, k = fr => { const G = geo(s, fr); return Math.min(rm.w / G.W, rm.h / (G.H + 8)); };
    Object.defineProperty(s, '_fr', { value: !!(on(s) && rm.w > 40 && rm.h > 40 && k(true) > k(false) * 1.03), writable: true, configurable: true, enumerable: false });
  }
  const fill = (s, i, j) => s.col[did(i, j)] || (on(s) && j >= s.split ? YEL : RED);
  function sync(s) { Object.keys(s.col).forEach(id => { const [i, j] = id.split('_').map(Number); if (i >= s.r || j >= s.c) delete s.col[id]; }); if (s.split > s.c) s.split = s.c; }

  /* ---------------- Show me (M18, Tim 11 Dec; tk.js "Show me | Try it"): the problem's own array, 2 to 4 steps, one move a
     step. The total to find: "3 rows of 4.", then count the rows in 4s (few rows), the columns (few columns), or split the
     columns (5 + 2, 10 + 4, or the set-up's own split): "3 × 5 = 15 and 3 × 2 = 6.", "15 + 6 = 21.", "So 3 × 7 = 21."
     A row or column "?" (division): "12 shared into 3 rows. Each row has 4." / "12 in rows of 4. Count in 4s ...".
     null when the array is not the problem's sum (its numbers, its answer). */
  const DM_O = '#e07a1f', DM_G = '#1e8a4c';
  const dmS = (c, x) => `<span class="dm-${c}">${esc(String(x))}</span>`;
  function arrDemo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start), R = S0.r, C = S0.c, T = R * C, rv = S0.rev || {};
    if (!(R >= 1 && C >= 1)) return null;
    const U0 = !rv.r && !rv.c ? null : !rv.r ? 'r' : !rv.c ? 'c' : 't'; if (!U0) return null;
    const eqv = (x, y) => Number.isFinite(x) && Math.abs(x - y) < 1e-9, ans = P.ans || [], gv = P.gives || [];
    const H0 = U0 === 'r' ? R : U0 === 'c' ? C : T, K0 = U0 === 'r' ? C : R, last = ans.length ? ans[ans.length - 1] : NaN;
    // what to find: the total, or the row / column "?"; the problem's sum (when it has one) must be this array's
    // the problem's sum, when it is this array's (a sum read wrong from the words, or another part's, is left out)
    const x0 = P.ex && (P.ex.op === '*' || P.ex.op === '/') ? P.ex : null, f0 = x0 ? [x0.a, x0.b].filter(Number.isFinite) : [];
    const ex = !x0 ? null : x0.op === '*' ? ((f0.length === 2 ? (eqv(f0[0], R) && eqv(f0[1], C)) || (eqv(f0[0], C) && eqv(f0[1], R)) : f0.length === 1 && (eqv(f0[0], R) || eqv(f0[0], C))) && (x0.r == null || eqv(x0.r, T)) ? x0 : null)
      : eqv(x0.a, T) && (eqv(x0.b, R) || eqv(x0.b, C)) && (x0.r == null || eqv(x0.r, T / x0.b)) ? x0 : null;
    const full = !!ex && ex.op === '*' && !ex.miss && Number.isFinite(ex.b) && Number.isFinite(ex.r);
    let U = U0;
    if (ex && ex.op === '*') {
      if (ex.miss === 'b') { if (U0 === 't' || !eqv(ex.a, K0)) return null; }
      else if (ex.r == null || !ans.length || eqv(last, T)) U = 't';
      else if (U0 === 't' || !eqv(last, H0)) return null;
    } else if (ex) {
      if (U0 === 't' || !eqv(ex.b, K0) || (ans.length && !ans.some(v => eqv(v, H0)))) return null;
    } else {
      // no sum: the last answer listed; none listed: the last number in its words (a warm-up's answer), its sides in the words too
      const inG = v => gv.some(x => eqv(x, v));
      if (ans.length) { if (eqv(last, T)) U = 't'; else if (U0 === 't' || !eqv(last, H0)) return null; }
      else {
        const tg = gv.length ? gv[gv.length - 1] : NaN;
        if (eqv(tg, T)) U = 't'; else if (U0 === 't' || !eqv(tg, H0)) return null;
        if (U === 't' ? !(inG(R) && inG(C)) : !(inG(K0) && inG(T))) return null;
        if (R === 1 || C === 1) return null;
      }
    }
    if (U !== 't' && (R === 1 || C === 1)) return null;
    const H = U === 'r' ? R : U === 'c' ? C : T, K = U === 'r' ? C : R;       // the number to find, the known side
    const cols = (S, f) => { S.col = Object.assign({}, S.col); for (let i = 0; i < R; i++) for (let j = 0; j < C; j++) S.col[did(i, j)] = f(i, j); };
    const byRow = S => cols(S, i => i % 2 ? DM_G : DM_O), byCol = S => cols(S, (i, j) => j % 2 ? DM_G : DM_O);
    const rowsOf = (r, c) => `${r} row${r === 1 ? '' : 's'} of ${c}`;
    const count = (n, k, last) => Array.from({ length: n }, (_, x) => (x + 1) * k).map((v, x) => x === n - 1 && last ? dmS('a', v) : String(v)).join(', ');
    const steps = [];
    let eq, so;
    if (U === 't') {
      // the problem's order: its sum, or its words ("Find 13 × 24." on 24 rows of 13)
      const tx = P.text || '', has = (x, y) => new RegExp(`(^|[^\\d.,])${x}\\s*[×x]\\s*${y}(?![\\d,]|\\.\\d)`).test(tx);
      const [a, b] = ex && ex.op === '*' && Number.isFinite(ex.a) && Number.isFinite(ex.b) ? [ex.a, ex.b] : R !== C && has(C, R) && !has(R, C) ? [C, R] : [R, C];
      so = `So ${a} × ${b} = ${dmS('a', T)}.`;
      eq = done => `${TK.EQ.g(a)}${TK.EQ.op('*')}${TK.EQ.g(b)}<span class="eq-op">=</span>${TK.EQ.a(T, done)}`;
      steps.push({ say: `${dmS('y', R)} ${R === 1 ? 'row' : 'rows'} of ${dmS('y', C)}.`, run: S => { S.rev.r = true; S.rev.c = true; } });
      let sp = S0.split > 0 && S0.split < C ? S0.split : 0;
      const tens = C % 10 === 0 && C <= 30;
      if (R === 1) steps.push({ say: `1 row of ${C} is ${T}.<br>${so}`, run: S => { byRow(S); } });
      else if (!sp && ((R <= 6 && (C <= 12 || tens)) || (C === 10 && R <= 10))) {
        steps.push({ say: `Count the rows in ${C}s: ${count(R, C, true)}.`, run: S => { byRow(S); } });
        steps.push({ say: `${rowsOf(R, C)} make ${T}.<br>${so}`, run: S => { S.rev.t = true; } });
      } else if (!sp && C <= 5 && R <= 10) {
        steps.push({ say: `Count the columns in ${R}s: ${count(C, R, true)}.`, run: S => { byCol(S); } });
        steps.push({ say: `${C} column${C === 1 ? '' : 's'} of ${R} make ${T}.<br>${so}`, run: S => { S.rev.t = true; } });
      } else {
        if (!sp) sp = C < 6 ? 0 : C <= 10 ? (C === 10 ? 0 : 5) : C < 20 ? 10 : C % 10 ? C - C % 10 : 10;
        if (!sp || sp >= C) return null;
        const B = C - sp, x = R * sp, y = R * B;
        steps.push({ say: `Split the ${C} columns into ${dmS('o', sp)} and ${dmS('g', B)}.`, run: S => { S.split = sp; cols(S, (i, j) => j < sp ? DM_O : DM_G); } });
        steps.push({ say: `${R} × ${dmS('o', sp)} = ${dmS('o', x)} and ${R} × ${dmS('g', B)} = ${dmS('g', y)}.`, run: S => { S.rev.s1 = true; S.rev.s2 = true; } });
        steps.push({ say: `${dmS('o', x)} + ${dmS('g', y)} = ${T}.<br>${so}`, run: S => { S.rev.t = true; } });
      }
    } else {
      const div = ex ? ex.op === '/' || (full && /divi/i.test(P.text || '')) : /÷|divi|share/i.test(P.text || '');
      // a × ? = T keeps the problem's order; else the division T ÷ K = H
      if (div) { so = `So ${T} ÷ ${K} = ${dmS('a', H)}.`; eq = done => `${TK.EQ.g(T)}${TK.EQ.op('/')}${TK.EQ.g(K)}<span class="eq-op">=</span>${TK.EQ.a(H, done)}`; }
      else {
        // rows × columns (or the problem's order, a × ? = T), the hidden factor blue
        const hf = ex && ex.op === '*' ? !eqv(ex.a, H) || eqv(ex.b, H) : U === 'c', f = done => hf ? [TK.EQ.g(K), TK.EQ.a(H, done)] : [TK.EQ.a(H, done), TK.EQ.g(K)];
        so = hf ? `So ${K} × ${dmS('a', H)} = ${T}.` : `So ${dmS('a', H)} × ${K} = ${T}.`;
        eq = done => `${f(done)[0]}${TK.EQ.op('*')}${f(done)[1]}<span class="eq-op">=</span>${TK.EQ.g(T)}`;
      }
      if (U === 'c') {
        steps.push({ say: `${dmS('y', T)} ${div ? 'shared into' : 'in'} ${dmS('y', R)} ${R === 1 ? 'row' : 'rows'}.`, run: S => { S.rev.t = true; byRow(S); } });
        steps.push({ say: `Each row has ${dmS('a', C)}.`, run: S => { S.rev.c = true; } });
        steps.push({ say: (R <= 6 && C <= 12 && R > 1 ? `Check: count the rows in ${C}s: ${count(R, C, false)}.` : `${rowsOf(R, C)} make ${T}.`) + `<br>${so}`, run: () => {} });
      } else {
        if (R > 12) return null;
        steps.push({ say: `${dmS('y', T)} in rows of ${dmS('y', C)}.`, run: S => { S.rev.t = true; } });
        steps.push({ say: `Count in ${C}s to ${T}: ${count(R, C, false)}.`, run: S => { byRow(S); } });
        steps.push({ say: `That is ${dmS('a', R)} ${R === 1 ? 'row' : 'rows'}.<br>${so}`, run: S => { S.rev.r = true; } });
      }
    }
    return { eq, steps };
  }

  const def = {
    key: 'array', title: 'Array', icon: '⠿', place: 'tab', kit: 'Cells', headH: 0, fluid: 'both',
    // the controls always under the picture (M18, Tim's 4th example: the side column of buttons was messy and squeezed
    // the array): one row of Rows and Columns steppers, the array above it as big as the room lets it be
    ctrlAt: 'under',
    winId: 'p-array',
    demo: arrDemo,
    // 6 × 7 = with another array loaded: 6 rows of 7; 42 ÷ 7 = : 42 in rows of 7, the rows to find (small facts only)
    fromSum(c, ex) {
      const ok = v => Number.isInteger(v) && v >= 1 && v <= 12, r0 = num(c.rows, NaN), c0 = num(c.cols, NaN);
      if (ex.op === '*') { if (!ok(ex.a) || !ok(ex.b) || r0 * c0 === ex.a * ex.b) return null; return { rows: ex.a, cols: ex.b, showTotal: true }; }
      if (ex.op === '/') { const q = ex.a / ex.b; if (!ok(ex.b) || !ok(q) || (ex.r != null && ex.r !== q) || (c0 === ex.b && (r0 === q || isQ(c.rows)))) return null; return { rows: '?', cols: ex.b, total: ex.a, answer: q, showTotal: true }; }
      return null;
    },
    winW: (ctx, AW) => Math.min(860, AW * 0.5),
    init(cfg) {
      const st = Object.assign({ rows: 3, cols: 4 }, cfg), rq = isQ(st.rows), cq = isQ(st.cols), tn = num(st.total, NaN);
      let r = num(st.rows, NaN), c = num(st.cols, NaN);
      if (rq && Number.isFinite(tn) && c) r = tn / c; if (cq && Number.isFinite(tn) && r) c = tn / r;
      r = clamp(Math.round(r) || 3, 1, MAX); c = clamp(Math.round(c) || 4, 1, MAX);
      const sp = Math.round(num(st.split, 0)), s = { r, c, split: sp > 0 && sp < c ? sp : 0, cut: sp > 0 && sp < c, tot: st.showTotal !== false, rev: {} };
      if (!rq) s.rev.r = true; if (!cq) s.rev.c = true;
      // the old tool's "?" values, in order (rows, columns, total): answers[i], or answer when it is the only unknown
      const q = [rq && 'r', cq && 'c', 't'].filter(Boolean), A = Array.isArray(st.answers) ? st.answers : null;
      s.ans = {}; q.forEach((k, i) => { if (A && A[i] != null) s.ans[k] = String(A[i]); else if (st.answer != null && q.length === 1) s.ans[k] = String(st.answer); });
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.ans = s.ans || {}; if (s.cut == null) s.cut = s.split > 0; },
    read(ctx) {
      const s = ctx.s, a = s.ans, sp = s.split;
      // the rows and columns are the steppers under the picture (and its labels): only the total is a reading
      return s.tot ? [{ k: 't', label: `${s.r} × ${s.c}`, val: a.t && ctx.s.r * ctx.s.c === this.startT(ctx) ? a.t : String(s.r * s.c), big: true }] : [];
    },
    startT(ctx) { try { const o = JSON.parse(ctx.start); return o.r * o.c; } catch (e) { return -1; } },
    turn(s) { const col = {}; Object.keys(s.col).forEach(id => { const [i, j] = id.split('_'); col[did(j, i)] = s.col[id]; }); [s.r, s.c] = [s.c, s.r]; s.col = col; s.split = 0; s.cut = false;
      const rv = s.rev.r; s.rev.r = s.rev.c; s.rev.c = rv; },
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'step', k: 'r', label: 'Rows', val: s.r, html: ctx.shown('r') ? String(s.r) : '?', min: 1, max: MAX, inc: () => this.step(ctx, 'r', 1), dec: () => this.step(ctx, 'r', -1) },
        { t: 'step', k: 'c', label: 'Columns', val: s.c, html: ctx.shown('c') ? String(s.c) : '?', min: 1, max: MAX, inc: () => this.step(ctx, 'c', 1), dec: () => this.step(ctx, 'c', -1) },
        { t: 'step', k: 'sp', label: 'Split after column', val: on(s) ? s.split + 1 : 0, html: on(s) ? String(s.split) : 'none', min: 0, max: s.c + 1, opt: true,
          inc: () => { if (!on(s)) { s.cut = true; s.split = 0; } else if (s.split < s.c) s.split++; else return false; },
          dec: () => { if (!on(s)) return false; if (s.split > 0) s.split--; else s.cut = false; } },
        { t: 'btn', k: 'turn', label: 'Turn around', ic: 'turn', opt: true, run: () => { this.turn(s); ctx.toast(`${s.c} × ${s.r} is the same as ${s.r} × ${s.c}`); } },
      ];
    },
    // what the model shows (tools_touch_test): the rows, columns and total on show, each part's fact on show
    shows(ctx) {
      const s = ctx.s, out = [];
      if (ctx.shown('r')) out.push(String(s.r)); if (ctx.shown('c')) out.push(String(s.c));
      if (s.tot && ctx.shown('t')) out.push(def.read(ctx)[0].val);
      if (on(s)) { if (ctx.shown('s1')) out.push(String(s.r * s.split)); if (ctx.shown('s2')) out.push(String(s.r * (s.c - s.split))); out.push(String(s.split), String(s.c - s.split)); }
      return out;
    },
    // rows or columns that are the problem's answer become a "?" (worked out from the total)
    hideAnswer(cfg, A) {
      const r = num(cfg.rows, NaN), c = num(cfg.cols, NaN);
      if (Number.isFinite(r) && Number.isFinite(c) && cfg.total == null) cfg.total = r * c;
      if (Number.isFinite(r) && A.hit(r)) cfg.rows = '?'; else if (Number.isFinite(c) && A.hit(c)) cfg.cols = '?';
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one part lit a step with its fact and the running total. A split: the left part, then the
    // right part (15 + 6 = 21). Else row by row ("7 + 7 = 14"; more than 9 rows: rows together)
    steps(ctx) {
      const s = ctx.s, T = s.r * s.c, dots = f => c => [...c.v.box.querySelectorAll('[data-d] .ar-dot')].filter(e => { const [i, j] = e.parentNode.dataset.d.split('_').map(Number); return f(i, j); });
      if (on(s)) {
        const a = s.r * s.split, b = s.r * (s.c - s.split);
        return [{ say: `${s.r} × ${s.split} = ${a}`, run: S => { S.rev.s1 = true; }, hi: dots((i, j) => j < s.split) },
          { say: `${s.r} × ${s.c - s.split} = ${b}. ${a} + ${b} = ${T}`, run: S => { S.rev.s2 = true; S.rev.r = true; S.rev.c = true; S.rev.t = true; }, hi: dots((i, j) => j >= s.split) }];
      }
      const k = Math.ceil(s.r / 9), out = [];
      for (let i0 = 0; i0 < s.r; i0 += k) {
        const i1 = Math.min(s.r, i0 + k), n = (i1 - i0) * s.c, b = i0 * s.c, last = i1 === s.r;
        out.push({ say: `${i1 - i0 === 1 ? `Row ${i0 + 1}` : `Rows ${i0 + 1} to ${i1}`}: ${n}. ${b ? `${b} + ${n} = ${b + n}` : n}${last ? `. ${s.r} × ${s.c} = ${T}` : ''}`,
          run: S => { if (last) { S.rev.r = true; S.rev.c = true; S.rev.t = true; } }, hi: dots(i => i >= i0 && i < i1) });
      }
      return out;
    },
    note(ctx) { const s = ctx.s; return on(s) ? `${s.r} × ${s.c} = ${s.r} × ${s.split} + ${s.r} × ${s.c - s.split}` : ''; },
    summary: ctx => { const s = ctx.s; return { rows: s.r, cols: s.c, split: s.split, total: s.r * s.c, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    step(ctx, a, d) {
      const s = ctx.s, v = s[a] + d;
      if (v < 1 || v > MAX) { ctx.toast(v < 1 ? `An array needs at least 1 ${a === 'r' ? 'row' : 'column'}` : `That is the most ${a === 'r' ? 'rows' : 'columns'} (${MAX})`); return false; }
      s[a] = v; sync(s);
    },
    draw(ctx) {
      fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || '';
      let g = `<rect class="ar-bg" data-bg="1" x="${OX - 22}" y="${OY - 22}" width="${s.c * SP + 44}" height="${s.r * SP + 44}" rx="22"/>`;
      // labels: columns along the top, rows down the side ("?" until shown)
      const lab = (k, x, y, txt, anchor) => ctx.shown(k) ? T(x, y, txt, 30, 't-muted', anchor, 700) :
        `<g data-q="${k}"><rect class="qbox" x="${x - (anchor === 'end' ? 56 : 28)}" y="${y - 20}" width="56" height="40" rx="10"/>${T(x - (anchor === 'end' ? 28 : 0), y + 1, '?', 26, 'qtxt')}</g>`;
      g += lab('c', G.lx, G.ly, `${s.c} column${s.c === 1 ? '' : 's'}`, 'middle');
      g += lab('r', OX - 26, OY + s.r * SP / 2, String(s.r), 'end');
      for (let i = 0; i < s.r; i++) for (let j = 0; j < s.c; j++) {
        const id = did(i, j);
        g += `<g data-d="${id}"><rect class="ar-hit" x="${OX + j * SP}" y="${OY + i * SP}" width="${SP}" height="${SP}"/><circle class="ar-dot${sel === id ? ' sel' : ''}" cx="${G.x(j)}" cy="${G.y(i)}" r="${SP * 0.42}" style="fill:${esc(fill(s, i, j))}"/></g>`;
      }
      // the split: a dashed line between two columns, braces with each part's fact under the array
      const sx = OX + (on(s) ? s.split : s.c) * SP;
      if (on(s)) {
        g += `<line class="ar-split" x1="${sx}" y1="${OY - 18}" x2="${sx}" y2="${OY + s.r * SP + 18}"/>`;
        const by = OY + s.r * SP + 28, F = facts(s);
        if (G.fr) F.forEach((f, i) => {
          const y = OY + s.r * SP / 2 + (i ? 28 : -28), sh = ctx.shown(f.k), x0 = G.fx + 34;
          g += `<circle cx="${G.fx + 12}" cy="${y}" r="12" style="fill:${i ? YEL : RED}" stroke="var(--grid-edge)" stroke-width="2"/>` +
            T(x0 + f.tw / 2, y + 1, f.txt, 28, 't-ink') + `<g data-q="${f.k}"><rect class="${sh ? 'abox' : 'qbox'}" x="${x0 + f.tw}" y="${y - 20}" width="${f.bw}" height="40" rx="10"/>${T(x0 + f.tw + f.bw / 2, y + 2, sh ? f.val : '?', 28, sh ? 'atxt' : 'qtxt')}</g>`;
        });
        else [[OX + 6, sx - 6, F[0]], [sx + 6, OX + s.c * SP - 6, F[1]]].forEach(([a, b, f], i) => {
          const m = (a + b) / 2, sh = ctx.shown(f.k), { txt, val, tw, bw } = f;
          // a part with no columns (split at 0 or at the end) has no brace, only its fact
          if (b - a > 30) g += `<path class="ar-brace" d="M${a} ${by} Q${a} ${by + 12} ${a + 12} ${by + 12} L${m - 10} ${by + 12} L${m} ${by + 22} L${m + 10} ${by + 12} L${b - 12} ${by + 12} Q${b} ${by + 12} ${b} ${by}"/>`;
          // side by side under the braces, else one line each, centered under the array, a dot of the part's color first
          const x0 = G.side ? m - (tw + bw) / 2 : OX + s.c * SP / 2 - (34 + tw + bw) / 2 + 34, y = G.side ? by + 46 : by + 50 + i * 52;
          if (!G.side) g += `<circle cx="${x0 - 22}" cy="${y}" r="12" style="fill:${i ? YEL : RED}" stroke="var(--grid-edge)" stroke-width="2"/>`;
          g += T(x0 + tw / 2, y, txt, 28, 't-ink') + `<g data-q="${f.k}"><rect class="${sh ? 'abox' : 'qbox'}" x="${x0 + tw}" y="${y - 20}" width="${bw}" height="40" rx="10"/>${T(x0 + tw + bw / 2, y + 1, sh ? val : '?', 28, sh ? 'atxt' : 'qtxt')}</g>`;
        });
      } else g += `<line class="ar-gripline" x1="${sx}" y1="${OY - 4}" x2="${sx}" y2="${OY + s.r * SP}"/>`;
      g += `<g data-grip="1"><rect class="ar-grip" x="${sx - 34}" y="${G.gy - 22}" width="68" height="44" rx="22"/>` +
        `<path class="ar-grip-t" d="M${sx - 20} ${G.gy} l10 -8 v16 z M${sx + 20} ${G.gy} l-10 -8 v16 z"/></g>`;
      v.box.innerHTML = `<svg viewBox="0 ${G.y0 - 4} ${G.W} ${G.H + 8}" xmlns="${NS}" role="img" aria-label="Array: ${s.r} rows of ${s.c}">${g}</svg>`;
      size(ctx, G.W, G.H + 8);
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
    // a tap acts at once (no pop-up): a "?" shows (or hides); a dot splits the array after its column (by the split: joins)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q, on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      const d = el.closest && el.closest('[data-d]'); if (!d) return;
      const j = +d.dataset.d.split('_')[1];
      if (on(s) && s.split === j + 1) return ctx.act(() => { s.split = 0; s.cut = false; });
      if (j + 1 >= s.c) return ctx.toast('A split needs a column on each side: tap a dot further left, or drag the handle');
      ctx.act(() => { s.split = j + 1; s.cut = true; }); ctx.toast(`${s.r} × ${s.c} = ${s.r} × ${s.split} + ${s.r} × ${s.c - s.split}`);
    },
    mount(ctx) {
      const { v } = ctx;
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
        if (g.mode === 'split') { const k = clamp(Math.round((p[0] - OX) / SP), 0, s.c), off = p[0] > OX + s.c * SP + SP * 0.75; s.cut = !off; s.split = off ? 0 : k; ctx.draw(); }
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
        if (G0.mode === 'split' && on(ctx.s)) ctx.toast(`${ctx.s.r} × ${ctx.s.c} = ${ctx.s.r} × ${ctx.s.split} + ${ctx.s.r} × ${ctx.s.c - ctx.s.split}`);
        if (G0.mode === 'paint' && G0.rows.size) ctx.toast(`${G0.rows.size} row${G0.rows.size === 1 ? '' : 's'} of ${ctx.s.c}`);
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', () => { g = null; });
    },
    dotC: (ctx, i, j) => { const G = geo(ctx.s); return P2S(ctx, G.x(Math.min(j, ctx.s.c - 1)), G.y(Math.min(i, ctx.s.r - 1))); },
    gripC: ctx => P2S(ctx, OX + (on(ctx.s) ? ctx.s.split : ctx.s.c) * SP, geo(ctx.s).gy),
    help: [
      { demo: 'step', say: 'Use Rows and Columns − and + to change the array.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Drag the handle along the top to split the array: 5 × 7 = 5 × 5 + 5 × 2.', show: ctx => { const a = def.gripC(ctx), s = ctx.s; return { pts: [a, P2S(ctx, OX + Math.max(1, Math.ceil(s.c / 2)) * SP + SP * 0.4, geo(s).gy), P2S(ctx, OX + Math.max(1, Math.ceil(s.c / 2)) * SP, geo(s).gy)] }; } },
      { demo: 'paint', say: 'Drag down across the rows to color them. Count the rows.', show: ctx => ({ pts: [def.dotC(ctx, 0, 0), def.dotC(ctx, 1, 0), def.dotC(ctx, ctx.s.r - 1, 0)] }) },
      { demo: 'tap', say: 'Tap a dot to split the array after its column. Tap it again to join.', show: ctx => ({ tap: true, pts: [def.dotC(ctx, 1, 1)] }) },
      { demo: 'field', say: 'Tap a ? to see it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]') || elC(ctx, '.wy-f [data-k="r"]')] }) },
    ],
    tips: ['Split after 5 (or 10): 6 × 7 = 6 × 5 + 6 × 2 is the distributive law, seen.',
      'Turn around (in the gear) swaps rows and columns: 3 × 4 and 4 × 3 have the same total.',
      'Color every other row to count in steps of the row length (4, 8, 12 …).',
      'Keep the total "?" hidden and ask for the fact first; 👁 shows every value at once.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.x(0) - SP / 2, G.y(0) - SP / 2, SP, SP); }, say: 'Tap a dot to split the array there.', side: 'right' },
      { at: ctx => { const x = OX + (on(ctx.s) ? ctx.s.split : ctx.s.c) * SP; return R2S(ctx, x - 34, geo(ctx.s).gy - 22, 68, 44); }, say: 'Drag this handle to split the array in two.', side: 'below' },
      HELPBTN],
    geo, SP, OX, OY,
  };
  void int;
  TK.define(def);
})();
