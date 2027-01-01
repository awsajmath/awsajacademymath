/* Kit tool: base10 (Base-ten blocks mat with regroup). TOOL_SPECS 3.1. Built on the Touch + Context kit (tk.js).
   Set-up keys (every shape the lessons use, scanned 28 Nov from lessons/_kit/defs):
     a, b       the numbers: whole numbers up to 4 digits (8113, 5879) or decimals ("2.5", 3.45, "2.381"); any may be "?"
     op         "show" (build a; with b: compare a and b), "+" or "-" (a in the top row, b in the row below)
     cols       ["T","O"], ["H","T","O"], ["Th","H","T","O"], ["O","t","h"], ["T","O","t","h"]: the places the mat shows at least
                (lower case t / h / th = tenths / hundredths / thousandths). A place a number (or the sum) needs is always added,
                so { a: 100, cols: ["T","O"] } still shows 1 hundred (the lessons use this).
     whole      "cube" (default: a small cube is 1) or "flat" (decimal mode: a flat is 1 whole, a rod a tenth, a cube a hundredth).
                Decimals with 3 places, or whole: "cube" with decimals ({ a: "2.381", whole: "cube" }), use the thousands cube as
                1 whole (a flat is a tenth, a rod a hundredth, a small cube a thousandth). Decimals with no `whole` pick flat = 1
                (cube = 1 for 3 places). whole: "flat" with whole numbers below Grade 4 keeps whole-number blocks (a note says so).
     answer     the answer (else worked out); steps (accepted: the steps are always there, Show steps); column (false: no
                written method); start ("empty": students build); words (true: the number in words); label.
   Picture: a mat with a column per place (ones on the right), the top row = a, the row below = b, a digit box under each
   column (? until tapped), and the written column method beside it that fills in as the blocks move (each exchange writes
   its small 1). On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a block or a column to pick that column;
   ring 10 blocks -> they make 1 of the next place; drag a block to the next place up -> exchange, down -> break it into 10,
   onto the other row -> put together (+) or take away (-), off the mat -> take it away. Under the picture, for the picked
   column: its blocks − / +, Exchange 10 for 1, Break 1 into 10, Put together / Take away (the bottom row); behind the gear:
   Say the number in words, Clear the mat. Show steps writes one step at a time (ones first); Show answer plays them all. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, P1 = window.AwsajP1; if (!TK || !W1 || !W2 || !P1) return;
  const { esc, clamp, fmt, T, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const PL = { 3: ['Thousands', 'thousand', 'thousands'], 2: ['Hundreds', 'hundred', 'hundreds'], 1: ['Tens', 'ten', 'tens'], 0: ['Ones', 'one', 'ones'],
    '-1': ['Tenths', 'tenth', 'tenths'], '-2': ['Hundredths', 'hundredth', 'hundredths'], '-3': ['Thousandths', 'thousandth', 'thousandths'] };
  const COLK = { Th: 3, TH: 3, H: 2, T: 1, O: 0, U: 0, t: -1, h: -2, th: -3, thousands: 3, hundreds: 2, tens: 1, ones: 0, tenths: -1, hundredths: -2, thousandths: -3 };
  const LIM = 19;                                      // a column holds at most 19 blocks (TOOL_SPECS 3.1)
  const SHAPE = ['small cube', 'rod', 'flat', 'big cube'];
  const pw = (s, e, n) => n === 1 ? PL[e][1] : PL[e][2];
  const plural = (s, e, n) => `${fmt(n)} ${pw(s, e, n)}`;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  // a number as digits by place: "2.381" -> { 0: 2, -1: 3, -2: 8, -3: 1 }, dp = 3 (exact: no floating point)
  function digitsOf(v) {
    if (v == null || v === '' || isQ(v)) return null;
    let str = typeof v === 'number' ? String(v) : String(v).replace(/[,\s]/g, '').replace(/[−–]/g, '-');
    if (!/^-?\d*\.?\d+$/.test(str)) return null;
    str = str.replace(/^-/, '');
    const [ip, fp = ''] = str.split('.'), d = {};
    const I = ip.replace(/^0+(?=\d)/, '') || '0';
    for (let i = 0; i < I.length; i++) d[I.length - 1 - i] = +I[i];
    for (let i = 0; i < fp.length; i++) d[-1 - i] = +fp[i];
    return { d, dp: fp.replace(/0+$/, '').length, hi: I === '0' ? 0 : I.length - 1 };
  }
  const exps = s => { const o = []; for (let e = s.hi; e >= s.lo; e--) o.push(e); return o; };
  const cell = (s, r, e) => (s.r[r] && s.r[r][e]) || [];
  const N = (s, r, e) => cell(s, r, e).length;
  // the moves in Try it (TK.hand in pvchart.js): a column's blocks as counts
  const BA = { keys: S => S.pm || S.hv || S.tl ? null : (S.bU != null || S.op !== 'show' ? [0, 1] : [0]).flatMap(r => exps(S).map(e => r + ':' + e)), n: (S, k) => N(S, +k[0], +k.slice(2)), row: k => +k[0], p: k => +k.slice(2), key: (r, e) => r + ':' + e,
    set: (S, k, v) => { const r = +k[0], e = +k.slice(2), c = (S.r[r][e] || []).slice(0, v); while (c.length < v) c.push(S.nid++); S.r[r][e] = c; } };
  const hand = ctx => TK.hand && TK.hand.on(ctx), NF = (s, r, e) => Math.max(N(s, r, e), (s.tm && s.tm.fit && s.tm.fit[r + ':' + e]) || 0);
  const rowU = (s, r) => exps(s).reduce((a, e) => a + N(s, r, e) * Math.pow(10, e - s.lo), 0);       // in units of 10^lo
  const unitsOf = (s, D) => D ? Object.keys(D.d).reduce((a, e) => a + D.d[e] * Math.pow(10, +e - s.lo), 0) : 0;
  function fmtU(s, u) {
    if (u == null || !Number.isFinite(u)) return '?';
    const dp = -s.lo, neg = u < 0; u = Math.abs(Math.round(u));
    if (!dp) return (neg ? '−' : '') + fmt(u);
    const str = String(u).padStart(dp + 1, '0');
    return (neg ? '−' : '') + fmt(+str.slice(0, -dp)) + '.' + str.slice(-dp);
  }
  const si = (s, e) => e + s.off;                        // the block for a place: 0 small cube, 1 rod, 2 flat, 3 big cube
  const blockName = (s, e, n) => n === 1 ? SHAPE[clamp(si(s, e), 0, 3)] : SHAPE[clamp(si(s, e), 0, 3)].replace(/(cube|rod|flat)$/, '$1s');
  const two = s => s.op !== 'show' || s.bU != null;
  const ansU = s => s.op === '+' ? s.aU + s.bU : s.op === '-' ? s.aU - s.bU : null;

  /* ---------------- build the mat from the set-up */
  function build(s, a, b) {
    s.r = [{}, {}]; s.log = []; s.carry = {}; s.wk = {}; s.pre = null;
    const fill = (r, D) => { if (!D) return; Object.keys(D.d).forEach(e => { let k = D.d[e], ee = clamp(+e, s.lo, s.hi); if (+e > s.hi) k *= Math.pow(10, +e - s.hi);
      if (+e < s.lo) return; s.r[r][ee] = (s.r[r][ee] || []); for (let i = 0; i < k && s.r[r][ee].length < 99; i++) s.r[r][ee].push(s.nid++); }); };
    if (!s.empty) { fill(0, a); if (two(s)) fill(1, b); }
  }
  function setup(cfg, G) {
    // ask: "halfway" (the Hundred flat problem, Tim 21 Dec): the numbers halfway between two hundreds (450, 850). Show me
    // draws each as flats and half a flat (renderHalf); Try it is an empty mat to build them on
    if (/^half/i.test(String(cfg.ask || ''))) {
      const L = [cfg.a, cfg.b].map(v => +String(v == null ? '' : v).replace(/,/g, '')).filter(v => Number.isInteger(v) && v > 0 && v < 1000 && v % 100 === 50);
      if (L.length) { const s = setup({ a: L[0], op: 'show', start: 'empty', cols: ['H', 'T', 'O'] }, G); s.half = L; return s; }
    }
    let op = String(cfg.op == null ? '' : cfg.op).trim();
    op = op === '+' || /^add|plus|sum/i.test(op) ? '+' : op === '-' || op === '−' || /^sub|minus|take/i.test(op) ? '-' : 'show';
    let A = digitsOf(cfg.a), B = digitsOf(cfg.b);
    const ansD = digitsOf(cfg.answer);
    // a "?" number comes from the answer (a + b = answer, a − b = answer)
    if (!A && isQ(cfg.a) && B && ansD) { const v = op === '+' ? (+cfg.answer) - (+String(cfg.b).replace(/,/g, '')) : op === '-' ? (+cfg.answer) + (+String(cfg.b).replace(/,/g, '')) : NaN; A = Number.isFinite(v) ? digitsOf(Math.round(v * 1000) / 1000) : null; }
    if (!B && isQ(cfg.b) && A && ansD) { const v = op === '+' ? (+cfg.answer) - (+String(cfg.a).replace(/,/g, '')) : op === '-' ? (+String(cfg.a).replace(/,/g, '')) - (+cfg.answer) : NaN; B = Number.isFinite(v) ? digitsOf(Math.round(v * 1000) / 1000) : null; }
    if (!A && cfg.a == null && cfg.b == null) A = digitsOf(op === 'show' ? 46 : 46), B = op === 'show' ? null : B || digitsOf(27);
    if (!A) A = digitsOf(0);
    const cols = (Array.isArray(cfg.cols) ? cfg.cols : typeof cfg.cols === 'string' ? cfg.cols.split(/[\s,|]+/) : []).map(c => COLK[String(c).trim()] != null ? COLK[String(c).trim()] : COLK[String(c).trim().toLowerCase()]).filter(e => e != null);
    let dp = Math.max(A.dp, B ? B.dp : 0, cols.length ? -Math.min(0, ...cols) : 0);
    let whole = String(cfg.whole || '').toLowerCase(), note = '';
    if (whole === 'flat' && dp === 0 && G < 4) { whole = ''; note = 'Decimal blocks (a flat is 1 whole) are for Grade 4 and up: these are whole-number blocks.'; }
    let off = 0;
    if (dp >= 3 || (whole === 'cube' && dp > 0)) off = 3; else if (whole === 'flat' || dp > 0) off = 2;
    if (dp > off) dp = off;
    const s = { op, off, lo: -dp, hi: 0, nid: 0, empty: String(cfg.start || '').toLowerCase() === 'empty', colm: cfg.column !== false && op !== 'show', words: cfg.words === true, note, hl: null };
    const hiOf = D => D ? D.hi : 0;
    let hi = Math.max(0, cols.length ? Math.max(...cols) : 0, hiOf(A), hiOf(B));
    s.aU = unitsOf(s, A); s.bU = B ? unitsOf(s, B) : null;
    if (op === '+' && B) { const sum = s.aU + s.bU; hi = Math.max(hi, String(Math.round(sum)).length - 1 + s.lo); }
    s.hi = clamp(hi, s.lo, 3 - off); s.lo = clamp(s.lo, -off, s.hi);
    s.ans = cfg.answer != null && !isQ(cfg.answer) ? cfg.answer : null;
    build(s, A, B);
    return s;
  }

  /* ---------------- moves (each returns false when it cannot happen, with ctx.toast saying why) */
  const why = {
    make: (s, r, e) => e >= 3 - s.off ? `This mat goes up to ${PL[e][2]}` : N(s, r, e) < 10 ? `You need 10 ${PL[e][2]} to make 1 ${PL[e + 1][1]}` : N(s, r, e + 1) >= LIM ? `The ${PL[e + 1][2]} column is full` : '',
    brk: (s, r, e) => e <= s.lo ? `${PL[e][0]} are the smallest blocks here` : !N(s, r, e) ? `There are no ${PL[e][2]} to break` : N(s, r, e - 1) + 10 > LIM ? `Too many ${PL[e - 1][2]} to break another ${PL[e][1]}` : '',
    add: (s, r, e) => N(s, r, e) >= LIM ? `A column holds up to ${LIM} blocks` : '',
    take: (s, r, e) => !N(s, r, e) ? `There are no ${PL[e][2]} to take away` : '',
  };
  function make(s, r, e, ids) {
    if (why.make(s, r, e)) return false;
    const c = cell(s, r, e), use = (ids && ids.length >= 10 ? ids.filter(i => c.includes(i)).slice(0, 10) : []);
    while (use.length < 10) { const nx = c.slice().reverse().find(i => !use.includes(i)); use.push(nx); }
    const cs = use.map(i => s.col[i] || ''), same = cs.every(x => x === cs[0]) ? cs[0] : '';
    s.r[r][e] = c.filter(i => !use.includes(i)); use.forEach(i => delete s.col[i]);
    if (e + 1 > s.hi) s.hi = e + 1;
    const id = s.nid++; (s.r[r][e + 1] = s.r[r][e + 1] || []).push(id); if (same) s.col[id] = same;
    s.fresh = [id]; return id;
  }
  function brk(s, r, e, id) {
    if (why.brk(s, r, e)) return false;
    const c = cell(s, r, e), i = id != null && c.includes(id) ? id : c[c.length - 1], cc = s.col[i];
    s.r[r][e] = c.filter(x => x !== i); delete s.col[i];
    const lo = s.r[r][e - 1] = s.r[r][e - 1] || []; s.fresh = [];
    for (let k = 0; k < 10; k++) { const n = s.nid++; lo.push(n); s.fresh.push(n); if (cc) s.col[n] = cc; }
  }
  function addB(s, r, e) { if (why.add(s, r, e)) return false; const n = s.nid++; (s.r[r][e] = s.r[r][e] || []).push(n); s.fresh = [n]; }
  function takeB(s, r, e, id) { const c = cell(s, r, e); if (!c.length) return false; const i = id != null && c.includes(id) ? id : c[c.length - 1]; s.r[r][e] = c.filter(x => x !== i); delete s.col[i]; }
  const where = (s, id) => { for (let r = 0; r < 2; r++) for (const e of exps(s)) if (cell(s, r, e).includes(id)) return { r, e }; return null; };

  /* ---------------- the steps (ones first): + put together, exchange; − take away, break a ten when there are not enough */
  function nextStep(s) {
    const E = exps(s).slice().reverse();
    if (s.op === '+') {
      for (const e of E) {
        if (N(s, 1, e)) { const a = N(s, 0, e), b = N(s, 1, e); return { e, txt: `${plural(s, e, a)} + ${plural(s, e, b)} = ${plural(s, e, a + b)}`, run: () => { s.r[0][e] = cell(s, 0, e).concat(cell(s, 1, e)); s.r[1][e] = []; s.fresh = []; } }; }
        if (N(s, 0, e) >= 10 && e < 3 - s.off) return { e, x: 1, txt: `${plural(s, e, N(s, 0, e))}: exchange 10 ${PL[e][2]} for 1 ${PL[e + 1][1]}`, run: () => { make(s, 0, e); s.carry[e + 1] = (s.carry[e + 1] || 0) + 1; } };
      }
      return null;
    }
    if (s.op === '-') {
      for (const e of E) {
        const b = N(s, 1, e); if (!b) continue;
        const a = N(s, 0, e);
        if (a >= b) return { e, txt: `${plural(s, e, a)} − ${plural(s, e, b)} = ${plural(s, e, a - b)}`, run: () => { s.r[0][e] = cell(s, 0, e).slice(0, a - b); s.r[1][e] = []; Object.keys(s.col).forEach(i => { if (!where(s, +i)) delete s.col[i]; }); s.fresh = []; } };
        const f = exps(s).slice().reverse().find(x => x > e && N(s, 0, x) > 0);
        if (f == null) return { txt: `Not enough ${PL[e][2]} to take away ${plural(s, e, b)}`, stuck: true };
        const g = f - 1;
        return { e: g, x: 1, txt: `Not enough ${PL[e][2]}: break 1 ${PL[f][1]} into 10 ${PL[g][2]}. Now ${plural(s, g, N(s, 0, g) + 10)}`, run: () => { brk(s, 0, f); s.wk[f] = N(s, 0, f); s.wk[g] = N(s, 0, g); } };
      }
    }
    return null;
  }
  function step(ctx) {
    const s = ctx.s, st = nextStep(s);
    if (!st) { ctx.toast(s.op === 'show' ? 'Move the blocks, or tap a block to break or exchange it' : 'Every step is done'); return false; }
    if (st.stuck) { ctx.toast(st.txt); return false; }
    st.run(); s.log.push(st.txt);
  }
  // a place is done when its blocks are all in the top row and (for +) fewer than 10: its answer digit is written
  function done(s) {
    const o = {}; let ok = true;
    exps(s).slice().reverse().forEach(e => { ok = ok && !N(s, 1, e) && (s.op !== '+' || N(s, 0, e) < 10 || e >= 3 - s.off); o[e] = ok; });
    return o;
  }

  /* ---------------- geometry (drawing units). The calm look (Tim, 21 Dec; mockup tools-audit-18dec/45-base-ten-family):
     true to scale, so a small cube is U, a rod 10 U long, a flat 10 x 10 U and a big cube's front face one flat; the blocks
     of a column are laid out in rows and grids (never piled on top of each other), so each one can be counted. In decimal
     mode the same blocks are re-valued (a flat is 1 whole, a rod a tenth, a cube a hundredth: one square of the flat). */
  const U = 24, GAP = 12, FG = 24, BD = 4 * U, SD = 0, PB = 12;  // cube, gap between cubes and rods, gap between flats / big cubes, big cube depth, small block depth (none: flat since 26 Dec), cell padding
  // GUT: the + / − beside a second row; FC / TC: flats / big cubes in a row (chosen for the room); TS: the text scale, so
  // headings, digit boxes and the written column stay readable when the blocks are drawn small
  let GUT = 64, FC = 2, TC = 1, TS = 1, HEAD = 52, DIG = 66, CW = 50; const PAD = 12;
  // a block's box takes its front face (flat blocks, Tim 26 Dec); a big cube also its depth
  const UD = U + SD, RH = 10 * U + SD, side = k => k === 3 ? 10 * U + BD : 10 * U + SD;
  function blockWH(k, n) {                                // the width and height the blocks of one cell need
    n = Math.max(n, 1);
    if (k <= 0) { const l = Math.ceil(n / 5), per = Math.min(n, 5); return [2 * PB + per * UD + (per - 1) * GAP, 2 * PB + l * UD + (l - 1) * GAP + Math.floor((l - 1) / 2) * GAP]; }
    if (k === 1) { const per = Math.min(n, 10), rows = Math.ceil(n / 10); return [2 * PB + per * UD + (per - 1) * GAP + (per > 5 ? GAP : 0), 2 * PB + rows * RH + (rows - 1) * 2 * GAP]; }
    const c = k === 2 ? FC : TC, sd = side(k), cols = Math.min(n, c), rows = Math.ceil(n / c);
    return [2 * PB + cols * sd + (cols - 1) * FG, 2 * PB + rows * sd + (rows - 1) * FG];
  }
  function blockAt(k, i, x, y) {                          // a block's box in its cell: ones 5 to a row (a gap after each 10), rods side by side
    if (k <= 0) { const l = Math.floor(i / 5); return [x + PB + (i % 5) * (UD + GAP), y + PB + l * (UD + GAP) + Math.floor(l / 2) * GAP, UD, UD]; }
    if (k === 1) { const j = i % 10; return [x + PB + j * (UD + GAP) + (j >= 5 ? GAP : 0), y + PB + Math.floor(i / 10) * (RH + 2 * GAP), UD, RH]; }
    const c = k === 2 ? FC : TC, sd = side(k);
    return [x + PB + (i % c) * (sd + FG), y + PB + Math.floor(i / c) * (sd + FG), sd, sd];
  }
  /* the mat fills its room (Tim, 4 Dec: the blocks big, no white margins): each cell is as wide and each row as tall as
     its blocks need (plus the digit box), the written column only when it does not make the blocks smaller (s._fit.wc),
     then the cells (or rows) stretch to the room's shape (s._fit.ra, its width / height), the blocks centred in them */
  function geo(s) {
    const E = exps(s), R = two(s) ? 2 : 1, cw = {}, x = {}, rh = [], bx = {}, F = s._fit || {};
    FC = F.fc || 2; TC = F.tc || 1; TS = F.ts || 1; HEAD = 52 * TS; DIG = 66 * TS; CW = 50 * TS;
    GUT = R > 1 ? 64 * TS : 12;
    const nAt = e => Math.max(NF(s, 0, e), R > 1 ? NF(s, 1, e) : 0, 1);
    // a decimal place keeps its full name (no short name): room for it at 0.8 of the heading size
    E.forEach(e => { cw[e] = Math.max(120, blockWH(si(s, e), nAt(e))[0] + 4, 84 * TS + 24, e < 0 ? PL[e][0].length * 26 * TS * 0.8 * 0.6 + 14 : 0); });
    for (let r = 0; r < R; r++) rh.push(Math.max(96, ...E.map(e => blockWH(si(s, e), NF(s, r, e))[1])) + DIG + (E.some(e => N(s, r, e) >= 10) ? 70 * TS : 0));
    const colW0 = s.colm && two(s) && s.op !== 'show' && F.wc !== false ? (E.length + 1) * CW + 40 * TS : 0;
    let matW = GUT + E.reduce((a, e) => a + cw[e], 0), matH = HEAD + rh.reduce((a, h) => a + h, 0) + (R - 1) * PAD;
    let W = matW + (colW0 ? colW0 + 40 : 0) + 16, H = matH + 16;
    if (F.ra > 0) {
      if (W / H < F.ra) { const add = (H * F.ra - W) / E.length; E.forEach(e => { cw[e] += add; }); matW += add * E.length; W = H * F.ra; }
      else { const add = (W / F.ra - H) / R; for (let r = 0; r < R; r++) rh[r] += add; matH += add * R; H = W / F.ra; }
    }
    let cx = GUT; E.forEach(e => { x[e] = cx; bx[e] = cx + 4 + Math.max(0, (cw[e] - 4 - blockWH(si(s, e), nAt(e))[0]) / 2); cx += cw[e]; });
    const ry = [HEAD]; for (let r = 1; r < R; r++) ry.push(ry[r - 1] + rh[r - 1] + PAD);
    return { E, R, cw, x, bx, rh, ry, matW, matH, colX: matW + 40, colW: colW0, W, H };
  }
  // the most flats (big cubes) any row of a column holds, and the ways to lay them out in rows
  const most = (s, k) => Math.max(1, ...exps(s).filter(e => si(s, e) === k).map(e => Math.max(NF(s, 0, e), two(s) ? NF(s, 1, e) : 0)));
  const ways = n => { const o = []; for (let c = 1; c <= Math.min(n, 5); c++) if (c === n || Math.ceil(n / c) < Math.ceil(n / (c - 1 || 1)) || c === 1) o.push(c); return o; };
  // choose the written column, the rows of flats and big cubes, and the text scale for this room (called by draw)
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    const set = f => Object.defineProperty(s, '_fit', { value: f, writable: true, configurable: true, enumerable: false });
    const n2 = most(s, 2), n3 = most(s, 3);
    if (!(rm.w > 40 && rm.h > 40)) return set({ fc: n2 <= 3 ? n2 : n2 <= 4 ? 2 : 3, tc: Math.min(n3, 3) });
    const k = f => { set(f); const G = geo(s); return Math.min(rm.w / G.W, rm.h / G.H); };
    // in a Guide-panel tab (or with the controls beside the mat) the written column goes in the empty space under the
    // buttons (Tim, 21 Dec: "put it on the left side where there is extra room"), so the mat keeps its big blocks
    const can = s.colm && two(s) && s.op !== 'show' && !sideW(ctx);
    let best = null;
    for (const wc of can ? [true, false] : [false]) for (const fc of ways(n2)) for (const tc of ways(n3)) {
      // the written column only when it does not make the blocks smaller at all (Tim, 21 Dec, 27 + 15: the big blocks
      // filling the mat, controls beside it, look best)
      const f = { wc, fc, tc }, v = k(f) * (wc ? 1 / 0.92 : 1);
      if (!best || v > best.v + 1e-9) best = { f, v };
    }
    const f = best.f;
    // the smallest text (the headings, 26 units) at least 20 px on screen, up to 2.2 times its size
    for (let i = 0; i < 3; i++) f.ts = clamp(20 / (26 * k(f)), 1, 2.2);
    set(Object.assign(f, { ra: rm.w / rm.h }));
  }
  const cellAt = (s, G, px, py) => {
    if (px < GUT || px > G.matW || py < HEAD - 40 || py > G.matH) return null;
    const e = G.E.find(e => px >= G.x[e] && px < G.x[e] + G.cw[e]); if (e == null) return null;
    let r = 0; for (let k = 0; k < G.R; k++) if (py >= G.ry[k] - PAD / 2) r = k;
    return { r, e };
  };

  /* ---------------- drawing: flat blocks (Tim, 26 Dec, base-ten-look/4-rod-styles, style 1: "the ones on the left look a bit
     better", the same as the slide's): strong fills, a thin grid in the block's dark edge colour (one square = one small cube),
     a dark outline. Only the big cube keeps its slanted top and side face, else it looks like a flat. u = the side of a small
     cube; lie: a rod lying down */
  function blockG(k, x, y, u, o = {}) {
    const f = v => Math.round(v * 100) / 100, st = o.c ? ` style="fill:${esc(o.c)}"` : '', d = k >= 3 ? u * BD / U : 0, w = (k >= 2 || (k === 1 && o.lie) ? 10 : 1) * u, h = (k >= 2 || (k === 1 && !o.lie) ? 10 : 1) * u, Y = y + d;
    const top = `M${f(x)} ${f(Y)}L${f(x + d)} ${f(y)}H${f(x + w + d)}L${f(x + w)} ${f(Y)}Z`, sd = `M${f(x + w)} ${f(Y)}L${f(x + w + d)} ${f(y)}V${f(y + h)}L${f(x + w)} ${f(Y + h)}Z`;
    let g = o.hit ? `<rect class="b10-hit" x="${x - 5}" y="${y - 5}" width="${w + d + 10}" height="${h + d + 10}"/>` : '';
    if (d) g += `<path class="b10-b top" d="${top}"${st}/><path class="b10-b side" d="${sd}"${st}/><path class="b10-shade t" d="${top}"/><path class="b10-shade s" d="${sd}"/>`;
    g += `<rect class="b10-b front" x="${f(x)}" y="${f(Y)}" width="${f(w)}" height="${f(h)}"${st}/>`;
    let p = ''; const up = d ? `l${f(d)} ${f(-d)}` : '';
    if (w > u) for (let j = 1; j < 10; j++) p += `M${f(x + j * u)} ${f(Y + h)}V${f(Y)}${up}`;
    if (h > u) for (let j = 1; j < 10; j++) p += `M${f(x)} ${f(Y + j * u)}h${f(w)}${up}`;
    if (d) for (let j = 1; j < 10; j++) { const q = d * j / 10; p += `M${f(x + q)} ${f(Y - q)}h${f(w)}v${f(h)}`; }   // the big cube's depth, ten layers on its top and side
    if (p) g += `<path class="b10-gl" d="${p}"/>`;
    return g + `<path class="b10-o" d="${d ? top + sd : ''}M${f(x)} ${f(Y)}h${f(w)}v${f(h)}h${f(-w)}Z"/>`;
  }
  const blockSVG = (s, k, b, id, cls) => `<g class="b10-p k${clamp(k, 0, 3)}${cls}" data-p="${id}">${blockG(clamp(k, 0, 3), b[0], b[1], U, { c: s.col[id], hit: 1 })}</g>`;
  // a flat block for the equal groups picture: k 0 small cube, 1 rod, 2 flat; u the side of a small cube
  function flatBlock(k, x, y, u, [w, h]) {
    let p = ''; if (k >= 1) for (let j = 1; j < 10; j++) p += `M${x} ${y + j * u}h${w * u}`; if (k >= 2) for (let j = 1; j < 10; j++) p += `M${x + j * u} ${y}v${h * u}`;
    return `<g class="b10-p k${k}">${k > 1 ? `<rect x="${x - 2}" y="${y - 1}" width="${w * u + 4}" height="${h * u + 2}" fill="none" stroke="#fff" stroke-width="7"/>` : ''}<rect class="b10-b front" x="${x}" y="${y}" width="${w * u}" height="${h * u}"/>${p ? `<path class="b10-gl" d="${p}"/>` : ''}<path class="b10-o" d="M${x} ${y}h${w * u}v${h * u}h${-w * u}Z"/></g>`;
  }
  const sideW = ctx => !!(ctx.root && (ctx.root.classList.contains('wy-side') || (ctx.root.closest && ctx.root.closest('.appane-tool'))));
  // the written column on its own, for the empty space under the buttons
  function sideWritten(s, G, sel) {
    const z = TS, cw = (G.E.length + 1) * CW + 40 * z, G2 = Object.assign({}, G, { colX: 0, colW: cw, matH: HEAD + 294 * z });
    return `<svg viewBox="0 ${HEAD - 28 * z} ${cw} ${324 * z}" xmlns="${NS}" preserveAspectRatio="xMidYMin meet" role="img" aria-label="Written">${written(s, G2, sel)}</svg>`;
  }
  function written(s, G, sel) {          // the column method beside the mat, filled in from the blocks
    const E = G.E, x0 = G.colX, z = TS, y0 = HEAD + 30 * z, cx = i => x0 + 20 * z + (i + 1) * CW + CW / 2, dn = done(s), dpAt = E.indexOf(0);
    const aD = digitsOf(fmtU(s, s.aU).replace(/,/g, '')), bD = digitsOf(fmtU(s, s.bU).replace(/,/g, ''));
    const dig = (D, e) => D && D.d[e] != null ? D.d[e] : (e > (D ? D.hi : 0) ? '' : 0);
    let g = `<rect class="b10-wc" x="${x0}" y="${HEAD - 26 * z}" width="${G.colW}" height="${Math.min(G.matH - HEAD + 26 * z, 420 * z)}" rx="18"/>` + T(x0 + G.colW / 2, HEAD - 4 * z, 'Written', 22 * z, 't-muted');
    const yC = y0 + 34 * z, yA = y0 + 90 * z, yB = y0 + 150 * z, yL = y0 + 186 * z, yR = y0 + 230 * z;
    let lead = true;
    const ans = exps(s).map(e => { const v = N(s, 0, e); if (lead && !v && e > 0) return ''; lead = false; return v; });
    E.forEach((e, i) => {
      const hi = sel === e ? ' hi' : '';
      g += `<g class="b10-wd${hi}" data-dig="${e}"><rect class="b10-hit" x="${cx(i) - CW / 2 + 2}" y="${y0}" width="${CW - 4}" height="${yR - y0 + 30 * z}"/>`;
      if (s.op === '+' && s.carry[e]) g += T(cx(i), yC, String(s.carry[e]), 26 * z, 'b10-carry');
      if (s.op === '-' && s.wk[e] != null) g += T(cx(i), yC, String(s.wk[e]), 24 * z, 'b10-carry') + `<path class="b10-x" d="M${cx(i) - 14 * z} ${yA + 14 * z}L${cx(i) + 14 * z} ${yA - 16 * z}"/>`;
      g += T(cx(i), yA, String(dig(aD, e)), 40 * z, 't-ink') + T(cx(i), yB, String(dig(bD, e)), 40 * z, 't-ink');
      if (dn[e]) g += T(cx(i), yR, String(ans[i]), 40 * z, 'b10-ans');
      g += '</g>';
    });
    if (dpAt >= 0 && dpAt < E.length - 1) [yA, yB, yR].forEach(y => { g += `<circle class="b10-dot" cx="${cx(dpAt) + CW / 2}" cy="${y + 16 * z}" r="${5 * z}"/>`; });
    g += T(x0 + 20 * z + CW / 2, yB, s.op === '+' ? '+' : '−', 40 * z, 't-ink') + `<path class="b10-rule" d="M${x0 + 24 * z} ${yL}H${x0 + G.colW - 14 * z}"/>`;
    return g;
  }
  // a column's heading: the full name when it fits big enough, else its short name (Th H T O); a short bar in its block's colour
  const SHORT = { 3: 'Th', 2: 'H', 1: 'T', 0: 'O' };
  function heading(s, G, e) {
    const nm = PL[e][0], w = G.cw[e] - 10, fs = 26 * TS, fit = W1.fitSize(nm, w, fs), k = clamp(si(s, e), 0, 3), cx = G.x[e] + G.cw[e] / 2;
    const full = fit >= fs * 0.8 || SHORT[e] == null, f = full ? fit : fs * 1.05, t = full ? nm : SHORT[e], pw = Math.min(G.cw[e] - 2, t.length * f * 0.6 + 16 * TS);
    return `<rect class="b10-hp k${k}" x="${cx - pw / 2}" y="${HEAD * 0.06}" width="${pw}" height="${HEAD * 0.76}" rx="${8 * TS}"/>` + T(cx, HEAD * 0.45, t, f, 'b10-ht');
  }
  function render(ctx) {
    const { s } = ctx;
    if (s.hv && s.half) return renderHalf(ctx);
    const G = geo(s), sel = ctx.sel || {}, fresh = new Set(s.fresh || []), selIds = new Set(sel.ids || []);
    let g = `<rect class="b10-mat" x="4" y="4" width="${G.matW - 4}" height="${G.matH - 4}" rx="20" data-mat="1"/>`;
    const lit = ctx.hl != null ? ctx.hl : sel.e;
    G.E.forEach(e => { g += heading(s, G, e); });
    for (let r = 0; r < G.R; r++) {
      const y = G.ry[r], h = G.rh[r];
      G.E.forEach(e => {
        const n = N(s, r, e), k = si(s, e), hd = hand(ctx), ten = !hd && n >= 10 && e < 3 - s.off && s.op !== '-', hi = lit === e || (s.lit || []).includes(e) || (sel.cell && sel.cell.r === r && sel.cell.e === e) || (s.cmpE === e && ctx.shown('cmp'));
        g += `<rect class="b10-cell c${clamp(k, 0, 3)}${ten ? ' ten' : ''}${hi ? ' hi' : ''}" data-cell="${r}:${e}" x="${G.x[e] + 4}" y="${y}" width="${G.cw[e] - 8}" height="${h}" rx="14"/>`;
        cell(s, r, e).forEach((id, i) => { g += blockSVG(s, k, blockAt(k, i, G.bx[e], y + 4), id, (fresh.has(id) ? ' new' : '') + (selIds.has(id) ? ' sel' : '')); });
        if (ten) {
          const z = TS, bx = G.x[e] + G.cw[e] / 2, by = y + h - DIG - 40 * z;
          g += `<g class="b10-xch" data-xch="${r}:${e}"><rect x="${bx - 100 * z}" y="${by - 30 * z}" width="${200 * z}" height="${62 * z}" rx="${31 * z}"/>` + T(bx, by - 9 * z, '10 or more', 17 * z, 'b10-xt') + T(bx, by + 14 * z, 'Exchange ▸', 21 * z, 'b10-xt') + '</g>';
        }
        if (!hd || (ctx.shown(`d${r}_${e}`) && !(s.tm.t === 'add' && s.tm.to[r + ':' + e] != null))) g += W2.qbox(G.x[e] + G.cw[e] / 2, y + h - DIG / 2 - 4, 84 * TS, 58 * TS, `d${r}_${e}`, ctx.shown(`d${r}_${e}`), String(n), 34 * TS, 'b10-dig');
      });
      if (r === 1) g += T(GUT / 2 + 2, y + G.rh[r] / 2, s.op === '+' ? '+' : s.op === '-' ? '−' : '', 52 * TS, 't-ink');
      if (G.R > 1 && r === 0) g += `<path class="b10-sep" d="M${GUT} ${y + h + PAD / 2}H${G.matW - 8}"/>`;
    }
    const i0 = G.E.indexOf(0);
    if (i0 >= 0 && i0 < G.E.length - 1) { const dx = G.x[-1]; g += `<circle class="b10-dot" cx="${dx}" cy="${HEAD * 0.42}" r="${8 * TS}"/>`; for (let r = 0; r < G.R; r++) g += `<circle class="b10-dot" cx="${dx}" cy="${G.ry[r] + G.rh[r] - DIG / 2 + 10}" r="${9 * TS}"/>`; }
    if (G.colW) g += written(s, G, lit);
    return { svg: `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" style="${lineW(ctx, G)}" aria-label="Base-ten blocks: ${esc(fmtU(s, rowU(s, 0)))}">${g}</svg>`, G };
  }
  // the outlines and grid lines keep their screen width (vector-effect), thinner when the blocks are drawn very small (a
  // small cube under 8 px), so a small rod still reads as yellow with lines, not as a dark bar
  function lineW(ctx, G) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, u = rm.w > 40 && rm.h > 40 ? U * Math.min(rm.w / G.W, rm.h / G.H) : 10;
    const f = x => Math.round(x * 100) / 100;
    return `--b10-ow:${f(clamp(u * 0.4, 1, 3))}px;--b10-cw:${f(clamp(u * 0.33, 0.8, 2.5))}px;--b10-gw:${f(clamp(u * 0.2, 0.5, 1.6))}px`;
  }
  /* the halfway picture (Show me for a number halfway between two hundreds, the Hundred flat problem: G2 Estimate on a
     number line to 1,000, arrows at 450 and 850; mockup tools-audit-18dec/45 panel 5): the hundreds as flats in a row, the
     next flat faint, the arrow over its middle; then 5 rods fill its left half; brackets "400" and "50"; 400 + 50 = 450.
     s.hv = { i: which number, st: 1 (the hundreds), 2 (the rods), 3 (the sum and the answer) } */
  function renderHalf(ctx) {
    const s = ctx.s, v = s.half[s.hv.i], st = s.hv.st, h = Math.floor(v / 100), t = Math.floor(v % 100 / 10);
    const n = Math.max(...s.half.map(x => Math.floor(x / 100))) + 1, F = 10 * U, gp = 30, Wd = Math.max(n * F + (n - 1) * gp, 1400) + 120;
    const x0 = (Wd - ((h + 1) * F + h * gp)) / 2, y0 = 300, fs = 110;
    const flat = (x, y) => blockSVG(s, 2, [x, y - SD, F + SD, F + SD], 'h' + x, '');
    let g = '';
    for (let i = 0; i < h; i++) g += flat(x0 + i * (F + gp), y0).replace(/data-p="[^"]*"/, '');
    const x5 = x0 + h * (F + gp); let d = ''; for (let j = 1; j < 10; j++) d += `M${x5 + j * U} ${y0}v${F}M${x5} ${y0 + j * U}h${F}`;
    g += `<rect class="b10-hf" x="${x5}" y="${y0}" width="${F}" height="${F}"/><path class="b10-hfg" d="${d}"/>`;
    if (st >= 2) for (let k = 0; k < t; k++) g += blockSVG(s, 1, [x5 + k * U, y0 - SD, UD, F + SD], 'r' + k, '').replace(/data-p="[^"]*"/, '');
    // the arrow (the problem's own arrow) over the halfway point
    const ax = x5 + F / 2;
    g += `<g class="b10-arr"><path class="l" d="M${ax} ${y0 - 260}V${y0 - 90}"/><path class="h" d="M${ax} ${y0 - 24}L${ax - 46} ${y0 - 104}H${ax + 46}Z"/></g>`;
    // brackets: the hundreds, then the tens
    const by = y0 + F + 30, br = (a, b) => `<path class="b10-br" d="M${a} ${by}V${by + 36}H${b}V${by}"/>`, xe = x5 - gp;
    g += br(x0, xe) + T((x0 + xe) / 2, by + 36 + fs * 0.75, fmt(h * 100), fs, 't-ink');
    if (st >= 2) g += br(x5, x5 + t * U) + T(x5 + t * U / 2, by + 36 + fs * 0.75, fmt(t * 10), fs, 't-ink');
    else g += T(x5 + F / 2, by + 36 + fs * 0.75, fmt((h + 1) * 100), fs, 't-muted');
    const H = by + 36 + fs * 1.6 + (st >= 3 ? fs * 1.9 : 0) + 40;
    if (st >= 3) {
      const ey = by + 36 + fs * 2.6, c = Wd / 2, A = fmt(h * 100), B = fmt(t * 10), R = fmt(v), bw = R.length * fs * 0.62 + 60;
      const wA = A.length * fs * 0.6, wB = B.length * fs * 0.6, tot = wA + fs * 0.9 + wB + fs * 0.9 + bw, sx = c - tot / 2;
      g += T(sx + wA / 2, ey, A, fs, 't-ink') + T(sx + wA + fs * 0.45, ey, '+', fs * 0.9, 't-muted') + T(sx + wA + fs * 0.9 + wB / 2, ey, B, fs, 't-ink') +
        T(sx + wA + fs * 0.9 + wB + fs * 0.45, ey, '=', fs * 0.9, 't-muted') +
        `<rect class="b10-ansb" x="${sx + tot - bw}" y="${ey - fs * 0.72}" width="${bw}" height="${fs * 1.44}" rx="22"/>` + T(sx + tot - bw / 2, ey, R, fs, 'b10-anst');
    }
    const G = { W: Wd, H, half: true };
    return { svg: `<svg viewBox="0 0 ${Wd} ${H}" xmlns="${NS}" role="img" style="${lineW(ctx, { W: Wd, H })}" aria-label="${esc(fmt(h * 100))} and ${esc(fmt(t * 10))}${st >= 3 ? ' make ' + esc(fmt(v)) : ''}">${g}</svg>`, G };
  }

  /* ---------------- the sum on 3 rows (Tim, 26 Dec, base-ten-look, layout A): both numbers stay on the picture and the
     answer has its own row under the line. + : each place's blocks are copied down, 10 of them exchange for 1 of the next
     place; − : the blocks taken away leave the top row for the dashed places of the second row, the ones left are copied down.
     The place a step works on is wide with big blocks, the others wait beside it; the last step shows it all.
     Only a picture of the state: the moves (nextStep, TK.hand) still work on s.r, and what each row shows is read back from it.
     Units are screen pixels. sumView -> { it: { id: item }, sig, at, piece }; sumDraw moves the items from the last picture
     to the new one (id by id), so every press of Next step moves by itself. */
  const sumOn = ctx => { const s = ctx.s, p = ctx.dplan; return !!(p && p.sum && !p.sheetOwn && s && s.op === p.sum && s.bU != null && ctx.stp && ctx.stp.demo && (ctx.mode === 'show' || ctx.tr)); };
  const digAt = (s, u, e) => Math.floor(u / Math.pow(10, e - s.lo) + 1e-6) % 10;
  // the step on show: k, its places (null: the whole sum), what is still asked
  function sumNow(ctx) {
    const st = ctx.stp, tr = ctx.tr, L = ctx.dplan.steps, k = clamp(tr ? tr.k : st.ask ? st.i : st.i - 1, 0, L.length - 1), x = L[k], open = tr ? !tr.done && !tr.read : !!st.ask;
    return { k, x, z: x.e == null ? null : x.x ? [x.e, x.e + 1] : [x.e], open, last: k === L.length - 1 };
  }
  // the ways to lay a place's blocks: how many in a line (lie: rods lying down)
  const LAY = [[{ p: 5 }, { p: 10 }], [{ p: 1, lie: 1 }, { p: 2, lie: 1 }, { p: 3, lie: 1 }, { p: 5 }, { p: 10 }], [1, 2, 3, 4, 5].map(p => ({ p })), [1, 2, 3, 4, 5].map(p => ({ p }))];
  const dimK = (k, o) => k === 0 ? [1, 1] : k === 1 ? (o.lie ? [10, 1] : [1, 10]) : k === 2 ? [10, 10] : [10 + BD / U, 10 + BD / U];
  const gapY = (k, u) => k === 0 ? Math.max(2, u * 0.24) : k === 1 ? Math.max(2, u * 0.28) : Math.max(4, u * 0.6);
  const gapX = (k, o, u) => k === 1 && o.lie ? Math.max(4, u * 0.55) : gapY(k, u);
  const wide = (k, o, n, u) => { const m = Math.min(o.p, Math.max(1, ...n)); return m * dimK(k, o)[0] * u + (m - 1) * gapX(k, o, u); };
  const tall = (k, o, n, u) => { const l = Math.ceil(n / o.p); return l ? l * dimK(k, o)[1] * u + (l - 1) * gapY(k, u) : 0; };
  // More than 9 cubes in a wide place: 10 in a row, so 12 reads as 1 ten and 2 ones.
  // the biggest small cube with which these places fit side by side (cols: [{ k, n: [3 counts] }])
  function laySum(cols, w, h, pad, dw, max, r0) {
    let best = null; const ch = [];
    const opts = cols.map(c => { const m = Math.max(1, ...c.n), L = c.k === 0 && m > 9 && cols.length === 1 && w > 330 ? [{ p: 10 }] : LAY[c.k], up = L.filter(o => !o.lie && o.p >= m)[0]; return L.filter(o => o.lie ? o.p <= Math.max(1, m) : o.p < m || o === up); });
    const room = u => { const cw = cols.map((c, i) => wide(c.k, ch[i], c.n, u) + 2 * pad + dw); if (cw.reduce((a, x) => a + x, 0) > w) return null; const rh = [0, 1, 2].map(r => Math.max(h * 0.17, r ? 0 : r0, ...cols.map((c, i) => tall(c.k, ch[i], c.n[r], u) + 2 * pad))); return rh[0] + rh[1] + rh[2] > h ? null : { cw, rh }; };
    (function pick(i) {
      if (i < cols.length) return opts[i].forEach(o => { ch[i] = o; pick(i + 1); });
      let a = best ? best.u * 1.02 : 0.2, b = max; if (!room(a)) return;
      if (room(b)) a = b; else for (let j = 0; j < 9; j++) { const m = (a + b) / 2; if (room(m)) a = m; else b = m; }
      best = Object.assign({ u: a, ch: ch.slice() }, room(a));
    })(0);
    return best;
  }
  function sumView(ctx) {
    const s = ctx.s, now = sumNow(ctx), add = s.op === '+', E = exps(s), rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, ok = rm.w > 40 && rm.h > 40;
    const W = ok ? rm.w : 639, H = ok ? rm.h : 253, z = clamp(Math.min(Math.max(W / 639, Math.min(0.66, W / 430)), H / 253), 0.42, 2), tm = s.tm && hand(ctx) ? s.tm : null, z0 = now.z ? Math.min(...now.z) : null;
    /* what each row shows, place by place from the ones */
    const P = {}; let cin = 0;
    exps(s).slice().reverse().forEach(e => {
      const a = digAt(s, s.aU, e), b = digAt(s, s.bU, e), n0 = N(s, 0, e), n1 = N(s, 1, e), putting = tm && tm.t === 'add';
      // no blocks in the second row: this place has no step, its blocks come down when the steps have passed it
      const passed = !b && !putting && (now.z ? e < z0 || (add && now.x.x && e === now.x.e) : now.last), did = !putting && ((b > 0 && !n1) || passed);
      const o = P[e] = { did, a: [], b: [], c: [], x: [], old: null, dig: ['', '', ''] };
      if (add) {
        const total = did ? a + b + cin : 0, off = did ? Math.max(0, total - n0) : 0, na = did ? a : putting ? n0 : Math.min(a, n0);
        for (let i = 0; i < na; i++) o.a.push({ id: `a${e}_${i}` });
        for (let i = 0; i < (did ? b : n1); i++) o.b.push({ id: `b${e}_${i}` });
        const src = i => i < cin ? null : i < cin + a ? `a${e}_${i - cin}` : `b${e}_${i - cin - a}`;
        for (let i = 0; i < (did ? total : cin); i++) (i < off ? o.x : o.c).push({ id: `c${e}_${i}`, src: did ? src(i) : null, to: i < off ? [`c${e + 1}_${Math.floor(i / 10)}`, i % 10] : null, nw: i < cin && now.x.x && !now.open && e === now.x.e + 1 });
        o.dig = [String(a), String(b), did ? String(total - off) : '']; cin = Math.floor(off / 10);
      } else {
        const n = did ? n0 + b : n0;
        for (let i = 0; i < n; i++) o.a.push({ id: `a${e}_${i}`, left: did && i >= n - b, nw: now.x.x && !now.open && e === now.x.e && i >= n - 10, up: i >= n - 10 ? [`a${e + 1}_`, i - n + 10] : null });
        for (let i = 0; i < b; i++) o.b.push(did ? { id: `b${e}_${i}`, src: `a${e}_${n - b + i}` } : { id: `g${e}_${i}`, out: 1 });
        if (did) for (let i = 0; i < n0; i++) o.c.push({ id: `c${e}_${i}`, src: `a${e}_${i}` });
        o.dig = [String(n), String(b), did ? String(n0) : '']; if (n !== a) o.old = String(a);
      }
      if (now.open && now.z && !now.x.x && now.z.includes(e)) o.dig[2] = '?';
      const lead = (D, u) => { if (e > 0 && u < Math.pow(10, e - s.lo)) return ''; return D; };      // no 0 in front of a number
      o.dig[1] = lead(o.dig[1], s.bU); if (o.dig[2] === '0' && !now.z) o.dig[2] = lead('0', ansU(s)); if (o.dig[0] === '0' && !o.old) o.dig[0] = lead('0', s.aU);
      if (putting) [0, 1].forEach(r => { if (r + ':' + e in tm.to) o.dig[r] = ''; });
      // room for the most blocks this step will hold, so nothing changes size between the question and the answer
      o.n = [o.a.length, o.b.length, Math.max(o.c.length, now.open && now.z && !now.x.x && now.z.includes(e) ? (add ? a + b + (o.c.length || 0) : n0 - b) : 0)];
      if (tm && tm.fit) [0, 1].forEach(r => { o.n[r] = Math.max(o.n[r], tm.fit[r + ':' + e] || 0); });
    });
    /* the room of each place and row */
    const lab = [fmtU(s, s.aU), fmtU(s, s.bU), now.last ? (now.open ? '?' : fmtU(s, ansU(s))) : ''], LF = 28 * z, wT = (t, f) => String(t).replace(/[.,]/g, '').length * f * 0.64 + (String(t).match(/[.,]/g) || []).length * f * 0.28;
    const LW = Math.min(W * 0.24, Math.max(...lab.concat(fmtU(s, ansU(s))).map(t => wT(t, LF))) + 34 * z), lf = Math.min(LF, LF * (LW - 32 * z) / Math.max(1, ...lab.map(t => wT(t, LF))));
    const act = now.z ? E.filter(e => now.z.includes(e)) : E, gc = 4 * z, gr = 7 * z, hd = 26 * z, sw = now.z ? Math.min((E.some(e => !act.includes(e) && PL[e][0].length > 8) ? 82 : 68) * z, W * 0.36 / Math.max(1, E.length - act.length)) : 0, pad = 7 * z, plus = tm && tm.t === 'add', dw = plus ? 60 * z : (Math.max(...act.map(e => Math.max(...P[e].dig.map(d => d.length), P[e].n[2] > 9 ? 2 : 1))) > 1 ? 1.35 : 1) * (now.z ? 40 : act.length > 2 ? 29 : 36) * z;
    const w = W - LW - 3 - gc * (E.length - 1) - sw * (E.length - act.length), h = H - hd - 2 * gr - 3, C = e => ({ k: clamp(si(s, e), 0, 3), n: P[e].n });
    const F = laySum(act.map(C), w, h, pad, dw, 34 * z, act.some(e => P[e].old) ? 54 * z : 0) || { u: 1, ch: act.map(e => LAY[C(e).k][0]), cw: act.map(() => w / act.length), rh: [h / 3, h / 3, h / 3] };
    const spareW = (w - F.cw.reduce((a, x) => a + x, 0)) / act.length, spareH = (h - F.rh[0] - F.rh[1] - F.rh[2]) / 3, rh = F.rh.map(x => x + spareH), y = [hd, hd + rh[0] + gr / 2, hd + rh[0] + rh[1] + gr * 1.7];
    const it = {}, at = {}, pos = {}; let x = LW;
    const text = (id, X, Y, f, t, cls, o = 1, old) => { if (t !== '') it['t' + id] = { q: 't', x: X, y: Y, f, t: String(t), cls, o, old }; };
    E.forEach(e => {
      const on = act.includes(e), i = act.indexOf(e), k = C(e).k, o = P[e], cw = on ? F.cw[i] + spareW : sw, dim = on ? 1 : 0.34;
      let u, lay; if (on) { u = F.u; lay = F.ch[i]; } else {
        const best = LAY[k].map(q => { let a = 9 * z; while (a > 0.3 && (wide(k, q, o.n, a) > sw - (o.dig.some(d => d.length > 1) ? 33 : 24) * z || o.n.some((n, r) => tall(k, q, n, a) > rh[r] - 8 * z))) a -= 0.1; return { a, q }; }).sort((p, q) => q.a - p.a)[0]; u = best.a; lay = best.q; }
      const hf0 = (on ? 18 : 14) * z, fitH = t => Math.min(hf0, (cw - 10 * z) / (t.length * 0.6)), nm = fitH(PL[e][0]) < Math.min(9, hf0) && SHORT[e] ? SHORT[e] : PL[e][0], hf = fitH(nm), hw = Math.min(cw, nm.length * hf * 0.6 + 14 * z);
      it['1h' + e] = { q: 'r', x: x + (cw - hw) / 2, y: 1, w: hw, h: hd - 5 * z, rx: 7 * z, cls: `b10-hp k${k}`, o: on ? 1 : 0.55 };
      text('h' + e, x + cw / 2, (hd - 5 * z) / 2 + 1, hf, nm, 'b10-ht', on ? 1 : 0.65);
      [o.a, o.b, o.c].forEach((L, r) => {
        it['0' + r + '_' + e] = { q: 'r', x, y: y[r], w: cw, h: rh[r], cls: `b10-sc${r === 2 ? ' ans' : ` k${k}${now.z && on ? ' z' : ''}`}`, z: now.z && on && r < 2 ? e : null, o: 1 }; at[r + ':' + e] = [x, y[r], cw, rh[r]];
        const [bw, bh] = dimK(k, lay), gx = gapX(k, lay, u), gy = gapY(k, u), X0 = x + pad + (on ? 2 * z : 0), Y0 = y[r] + (rh[r] - tall(k, lay, o.n[r], u)) / 2;
        const put = j => [X0 + (j % lay.p) * (bw * u + gx), Y0 + Math.floor(j / lay.p) * (bh * u + gy), bw * u, bh * u]; pos[r + ':' + e] = put;
        L.forEach((b, j) => { const q = put(j); it['b' + b.id] = Object.assign({ q: 'b', k, x: q[0], y: q[1], u, lie: lay.lie ? 1 : 0, o: dim }, b); });
        const f = (on ? (now.z ? 31 : 23) : 13) * z, D = o.dig[r], old = r === 0 && on && o.old, dx = x + cw - (on ? 8 : 5) * z - wT(D || '0', f) / 2, cy = y[r] + rh[r] / 2 + (old ? 8 * z : 0);
        text(`d${r}_${e}`, dx, cy, f, D, r === 2 ? 'b10-anst' : 't-ink', on ? 1 : 0.5);
        if (old) text(`o${e}`, dx, cy - f * 0.5 - 10 * z, 17 * z, o.old, 't-muted', 1, 1);
        if (e === 0 && s.lo < 0 && D !== '') it[`p${r}`] = { q: 'c', x: x + cw + gc / 2, y: cy + f * 0.3, w: (on ? 4.5 : 3) * z, o: 1 };
      });
      // 10 exchanged for 1: where each of the 10 goes (the first picture still has them)
      o.x.forEach(b => { it['b' + b.id] = { q: 'b', k, gone: 1, id: b.id, src: b.src, to: b.to, o: 0, x: 0, y: 0, u, lie: 0 }; });
      x += cw + gc;
    });
    lab.forEach((t, r) => text('n' + r, LW - 8 * z - wT(t, lf) / 2, y[r] + rh[r] / 2, lf, t, r === 2 ? 'b10-anst' : 't-ink'));
    text('sg', 11 * z, y[1] + rh[1] / 2, 28 * z, add ? '+' : '−', 't-ink');
    it['1ln'] = { q: 'l', x: 2, y: y[2] - gr * 0.6, w: W - 4, o: 1 };
    // the blocks of a place as TK.hand counts them (s.r, the top row): + after they are put together = the answer row, its first
    // ten the last ten counted
    const piece = (key, i) => { const r = +key[0], e = +key.slice(2), n = N(s, 0, e); if (add && r === 0 && P[e] && P[e].did) return pos['2:' + e](n >= 10 ? (i + 10) % n : i); return pos[key] ? pos[key](i) : null; };
    const sig = [s.op, s.aU, s.bU].join(), say = `${lab[0]} ${add ? '+' : '−'} ${lab[1]}` + (now.last && !now.open ? ` = ${lab[2]}` : '');
    return { it, at, piece, z, W, H, sum: sig, sig: [sig, now.k, now.open ? 1 : 0, JSON.stringify(s.r), tm ? JSON.stringify(tm.out) : ''].join('|'), say };
  }
  function sumItem(n) {
    const f = v => Math.round(v * 100) / 100, op = n.o < 0.99 ? ` opacity="${f(n.o)}"` : '';
    if (n.q === 'r') return `<rect class="${n.cls}"${n.z != null ? ` data-z="${n.z}"` : ''} x="${f(n.x)}" y="${f(n.y)}" width="${f(n.w)}" height="${f(n.h)}" rx="${f(n.rx || 10)}"${op}/>`;
    if (n.q === 'l') return `<path class="b10-line" d="M${f(n.x)} ${f(n.y)}h${f(n.w)}"/>`;
    if (n.q === 'c') return `<circle class="b10-dot" cx="${f(n.x)}" cy="${f(n.y)}" r="${f(n.w)}"/>`;
    if (n.q === 't') return `<g${op}>` + T(f(n.x), f(n.y), n.t, f(n.f), n.cls) + (n.old ? `<path class="b10-old" d="M${f(n.x - n.f * 0.5)} ${f(n.y + n.f * 0.35)}l${f(n.f)} ${f(-n.f * 0.7)}"/>` : '') + '</g>';
    return `<g class="b10-p k${n.k}${n.left ? ' left' : ''}${n.out ? ' out' : ''}${n.nw ? ' nw' : ''}" style="--b10-ow:${f(clamp(n.u * 0.13, 0.7, 2.4))}px;--b10-cw:${f(clamp(n.u * 0.13, 0.7, 2.4))}px;--b10-gw:${f(clamp(n.u * 0.07, 0.4, 1.3))}px"${op}>${blockG(n.k, n.x, n.y, n.u, { lie: n.lie })}</g>`;
  }
  // the picture t of the way from one view to the next: blocks move, a copied block starts on the one it is a copy of, 10
  // exchanged for 1 close up into it, 1 broken into 10 comes apart; a new number is written at the end
  function sumFrame(A, B, t) {
    const a = A || {}, b = B, k = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2, out = [], rank = i => i[0] === '0' ? 0 : i[0] === '1' ? 1 : i[0] === 'b' ? 2 : 3;
    // where cube i of the 10 in a bigger block is
    const inside = (m, i, sm) => sm === 0 ? [m.x + (m.lie ? i * m.u : 0), m.y + (m.lie ? 0 : i * m.u)] : sm === 1 ? [m.x, m.y + i * m.u] : [m.x, m.y];
    [...new Set(Object.keys(a).concat(Object.keys(b)))].sort((p, q) => rank(p) - rank(q)).forEach(id => {
      let p = a[id], q = b[id]; if (t >= 1) { if (q && q.o > 0.01 && !q.gone) out.push(q); return; }
      if (q && q.gone) {
        if (p && p.gone) return; p = p || a['b' + q.src]; const d = b['b' + q.to[0]]; if (!p || !d) return; const [x, y] = inside(d, q.to[1], q.k); q = Object.assign({}, p, { x, y, u: d.u, lie: q.k === 1 ? 1 : 0, left: 0, out: 0 });
      } else if (p && p.gone) { if (!q) return; p = null; }
      if (!p) {
        const src = q.src && a['b' + q.src], up = q.up && !src ? Object.keys(a).filter(i => i.startsWith('b' + q.up[0]) && !b[i] && !a[i].gone)[0] : null;
        if (q.q === 'b' && Object.keys(b).some(i => b[i].gone && b[i].to[0] === q.id) && !(a['b' + q.id])) return;      // the 1 that 10 make: there when they have closed up
        if (src) p = Object.assign({}, src, { o: q.o, left: 0 }); else if (up) { const m = a[up], [x, y] = inside(m, q.up[1], q.k); p = Object.assign({}, q, { x, y, u: m.u }); } else p = Object.assign({}, q, { o: 0 });
      } else if (!q) { if (Object.keys(b).some(i => b[i].up && !a[i] && id.startsWith('b' + b[i].up[0]))) return; q = Object.assign({}, p, { o: 0 }); }
      const n = Object.assign({}, q, { nw: 0 }); ['x', 'y', 'w', 'h', 'u', 'f', 'o'].forEach(m => { if (typeof q[m] === 'number' && typeof p[m] === 'number') n[m] = p[m] + (q[m] - p[m]) * k; });
      if (n.q === 't' && p.t !== q.t) { n.t = p.t; if (t > 0.88) n.t = q.t; }
      if (n.o > 0.01) out.push(n);
    });
    return out.map(sumItem).join('');
  }
  const still = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const layer = ctx => ctx.v.box.querySelector('.b10-sum');
  function endTween(ctx) { const w = ctx._tw; if (!w) return; ctx._tw = null; cancelAnimationFrame(w.raf); clearTimeout(w.tm); const g = layer(ctx); if (g && ctx._sv) g.innerHTML = sumFrame(null, ctx._sv.it, 1); w.ok(); }
  function sumDraw(ctx) {
    const V = sumView(ctx), was = ctx._sv, { v } = ctx; let w = ctx._tw;
    if (w && w.sig === V.sig) { w.b = V.it; w.stop = false; }      // the same step in another room (its card grew): the move goes on there
    else if (was && was.sig !== V.sig && was.sum === V.sum && !still()) {
      if (w) { ctx._tw = null; cancelAnimationFrame(w.raf); clearTimeout(w.tm); w.ok(); }
      const swap = Object.keys(V.it).some(i => V.it[i].gone && !(was.it[i] && was.it[i].gone)) || Object.keys(V.it).some(i => V.it[i].nw);
      w = ctx._tw = { sig: V.sig, a: was.it, b: V.it, t0: performance.now(), ms: hand(ctx) ? 350 : swap ? 1500 : 1000 }; w.done = new Promise(r => { w.ok = r; });
      const tick = () => { if (ctx._tw !== w) return; const t = (performance.now() - w.t0) / w.ms, g = layer(ctx); if (t >= 1 || w.stop || !g) return endTween(ctx); g.innerHTML = sumFrame(w.a, w.b, Math.max(0, t)); w.raf = requestAnimationFrame(tick); };
      w.raf = requestAnimationFrame(tick); w.tm = setTimeout(() => { if (ctx._tw === w) endTween(ctx); }, w.ms + 500);
    } else if (w) endTween(ctx);
    ctx._sv = V; w = ctx._tw;
    v.box.innerHTML = `<svg viewBox="0 0 ${V.W} ${V.H}" xmlns="${NS}" role="img" aria-label="Base-ten blocks: ${esc(V.say)}"><g class="b10-sum">${w ? sumFrame(w.a, w.b, Math.min(0.99, (performance.now() - w.t0) / w.ms)) : sumFrame(null, V.it, 1)}</g></svg>`;
    size(ctx, V.W, V.H); ctx.s.fresh = [];
    if (hand(ctx)) TK.hand.paint(ctx, BA, { piece: V.piece, plus: k => { const c = V.at[k], a = Math.min(50 * V.z, c[3] - 6); return [c[0] + c[2] - a - 5, c[1] + (c[3] - a) / 2, a, a]; } });
  }
  // the step's motion for the frame (Play steps waits for it): the move sumDraw has started
  const sumAnim = ctx => { const w = ctx._tw; return w ? { ms: w.ms, done: w.done, stop: () => { w.stop = true; } } : null; };

  /* ---------------- Show me (M18, Tim 11 Dec): the problem's own numbers, one move a step, ones first, the answer last.
     + : make the numbers, add each place, exchange 10 for 1 when there are 10 or more; − : make the number, exchange
     1 for 10 when there are not enough, take away each place; one number: count each place (or put its blocks in);
     two numbers to compare: the biggest place where they differ. The parts are colored on the mat the way the words
     color them (ones orange, tens green, hundreds purple). Anything else: no demo (null), the tool stays in Try it. */
  const DC = ['#e07a1f', '#1e8a4c', '#7b4fd1'], DK = ['o', 'g', 'p'];
  const SP = (c, x) => `<span class="dm-${c}">${esc(String(x))}</span>`;
  // a number as the problem writes it (4.7, not 4.70)
  const fmtD = (s, u) => fmtU(s, u).replace(/(\.\d*?)0+$/, '$1').replace(/\.$/, '');
  const valOf = (s, u) => +fmtU(s, u).replace(/,/g, '').replace('−', '-');
  const near = (x, y) => Math.abs(x - y) < 1e-9;
  const PV = () => TK.defs.pvchart;
  /* Show me (22 Dec: every place value kind, and every step moves): the sum (its missing part too), 2 numbers to compare,
     one question about one number (PV.placeRead: the same words as the place value chart and the arrow cards), what number? */
  function demo(ctx, P) {
    if (ctx.start && ctx.loaded && ctx.loaded._p) return toldDemo(ctx, ctx.loaded._p);
    if (!ctx.start || !PV() || /missing digits?/i.test(String((P && P.text) || ''))) return null;      // the set-up has the missing digits filled in
    const pl = plan(ctx, P || {}); if (!pl) return null;
    { const S0 = JSON.parse(ctx.start), sum = pl.sum; TK.hand.counts(pl.steps, S0, BA, { ones: 'blocks', two: pl.cmp ? 'cmp' : sum, given: sum || pl.cmp ? undefined : PV().givenOf(P || {}, pl.v == null ? valOf(S0, S0.aU) : +String(pl.v).replace(/,/g, '')) }); }
    return Object.assign(pl, { eq: pl.eq ? PV().fitRow(ctx, pl.eq) : null, steps: pl.steps.map((st, i) => Object.assign(st, { anim: st.pmAnim || (pl.sum ? sumAnim : moveBlocks(i)) })) });
  }
  function plan(ctx, P) {
    const S0 = JSON.parse(ctx.start); S0.col = S0.col || {}; S0.rev = S0.rev || {};
    if (S0.half) return halfDemo(S0, P);
    const E = exps(S0);
    if (E.length > 4 || E.some(e => N(S0, 0, e) > 9 || N(S0, 1, e) > 9)) return null;
    const cfg = ctx.loaded || {};
    const A = valOf(S0, S0.aU), B = S0.bU == null ? null : valOf(S0, S0.bU);
    if (!S0.empty && (rowU(S0, 0) !== S0.aU || (B != null && rowU(S0, 1) !== S0.bU))) return null;
    const ans = (P.ans || []).filter(Number.isFinite), gives = (P.gives || []).map(Number);
    const has = (L, v) => L.some(x => near(x, v));
    const txt = String(P.text || '').replace(/(\d),(?=\d{3})/g, '$1'), inText = v => has(gives, v) || new RegExp(`${String(v).replace('.', '\\.')}(?![\\d]|\\.\\d)`).test(txt);
    // the place colours of the words: ones orange, tens green, hundreds purple (decimals: from the smallest place)
    const pc = e => DK[e - S0.lo], sp = (e, x) => SP(`${pc(e) || 'p'} b10-w k${clamp(si(S0, e), 0, 3)}`, x), paint = () => {};
    if (S0.op === '+' || S0.op === '-') {
      if (B == null || S0.empty) return null;
      const R = +(S0.op === '+' ? A + B : A - B).toFixed(6); if (R < 0) return null;
      let z = PV().sumIn(A, P), col = TK.defs.column && TK.defs.column.sumOf;
      if (!(z && z.op === S0.op && near(z.a, A) && near(z.b, B))) { const c = col && col({ op: S0.op, a: cfg.a, b: cfg.b }, P); z = c && c.op === S0.op && near(c.a, A) && near(c.b, B) ? { a: A, b: B, op: S0.op, miss: c.line } : null; }
      const W = z && PV().sumWords(P, z); if (!W) { const K = PV().placeMore(P, A); return K ? placeDemo(S0, K) : null; }
      return sumDemo(S0, A, B, R, sp, paint, W);
    }
    if (B != null) {
      const L = [A, B], cn = PV().cmpNums(P.text, A), pt = PV().probWords(P);
      // the set-up has both numbers: they are in the words, and the words ask which is more
      const c = ((cn && cn.length === 2 && cn.some(x => near(x, B))) || (/[<>]|\b(greater|greatest|compare|smaller|less|more|bigger|heavier)\b/i.test(pt) && !/\d\s*[+−×÷-]\s*\d|how (much|many)/.test(pt) && inText(A) && txt.includes(String(B)))) && PV().cmpTwo(L, P); if (!c) { const K = PV().placeMore(P, A); return K ? placeDemo(S0, K) : null; }
      return { eq: c.eq, cmp: 1, steps: c.steps.map((st, i) => { const X = {}; c.steps.slice(0, i + 1).forEach(x => x.run(X)); const lit = [].concat(X.lit == null ? [] : X.lit);
        return { say: i ? st.say : `Make ${SP('y', PV().numTxt(A))} and ${SP('y', PV().numTxt(B))}.<br>${st.say}`, run: S => { S.lit = lit; exps(S).forEach(e => { S.rev['d0_' + e] = S.rev['d1_' + e] = true; }); }, hi: lit.flatMap(p => [`[data-cell="0:${p}"]`, `[data-cell="1:${p}"]`]) }; }) };
    }
    const K = PV().placeRead(P, A); if (K) { const p = placeDemo(S0, K); if (p) return p; }
    // equal groups (84 ÷ 4, 23 × 4): blocks shared the biggest first, or put together (sharePlan in pvchart.js); 5.2 × 4 = 20.8 has no
    // block for its tens there (it stopped with an error, 27 Dec): tk/more/base10.js has it
    const z = K && K.kind === 'mul' ? PV().shareOf(P, A) : PV().groupsFor(P, A), big = z && !Number.isInteger(z.a) && Math.max(z.a, z.q) >= 10, zp = z && !big && PV().sharePlan(z, 'blocks', 60); if (zp) { const an = zp.steps.map(x => x.anim); return { eq: zp.eq, steps: zp.steps.map((x, i) => Object.assign(x, { pmAnim: an[i] })) }; }
    const one = P.ex ? null : oneDemo(S0, A, ans, txt, inText, sp, P); if (one) return one;      // a sum in the problem, but the mat shows numbers
    const Km = PV().placeMore(P, A); return Km ? placeDemo(S0, Km) : null;
  }
  // one placeRead plan in blocks: the row holds the step's number, its places lit; a digit box fills in when it is said
  function placeDemo(S0, K) {
    const vs = [K.v].concat(K.steps.map(d => d.v).filter(Boolean)), D = vs.map(v => digitsOf(v)); if (D.some(d => !d)) return null;
    if (K.kind === 'pct' || K.steps.some(d => d.cnt && Object.keys(d.cnt).some(e => d.cnt[e] > 18))) return null;
    const dp = Math.max(...D.map(d => d.dp)), off = dp > 2 ? 3 : dp ? Math.max(2, S0.off) : S0.off, lits = [].concat(...K.steps.map(d => d.lit || []));
    const hi = Math.max(S0.off === off ? S0.hi : 0, ...D.map(d => d.hi), ...lits), lo = Math.min(-dp, S0.off === off ? S0.lo : 0, ...lits);
    if (hi > 3 - off || lo < -off || hi - lo > 3 || (off && !S0.off && hi > 1)) return null;
    let now = K.v;
    return { eq: K.eq, v: K.v, steps: K.steps.map((d, i) => {
      const was = now, v = now = d.v || now, d0 = digitsOf(was).d, w = digitsOf(v), last = i === K.steps.length - 1, lit = d.lit || [];
      const all = Object.keys(w.d).map(Number).filter(e => e <= w.hi);
      return { say: d.say, hi: lit.map(e => `[data-cell="0:${e}"]`), run: S => {
        if (!i || S.hi !== hi || S.lo !== lo || S.off !== off) { S.hi = hi; S.lo = lo; S.off = off; S.op = 'show'; S.bU = null; if (S0.off !== off || i === 0) { S.r = [{}, {}]; S.col = {}; } }
        S.lit = lit; S.aU = unitsOf(S, w);
        const fresh = K.kind === 'shift' && d.v && v !== was;
        for (let e = hi; e >= lo; e--) { const n = d.cells && d.cells[e] != null ? d.cells[e] : d.cnt ? d.cnt[e] || 0 : w.d[e] || 0, c = fresh ? [] : (S.r[0][e] || []).slice(0, n); while (c.length < n) c.push(S.nid++); S.r[0][e] = c; }
        if (d.brk != null) { S.r[0][d.brk] = (S.r[0][d.brk] || []).slice(1); const c = S.r[0][d.brk - 1] = []; while (c.length < 10) c.push(S.nid++); }
        const keep = d.add || K.kind === 'count' || K.kind === 'words' ? Object.assign({}, S.rev) : {}; S.rev = keep;
        const open = K.kind === 'ten' ? (last ? [d.brk - 1] : []) : d.hideNew ? all.filter(e => d0[e] === w.d[e]) : d.open === 'all' ? all : d.open || [];
        open.forEach(e => { if (!(d.cells && d.cells[e] != null)) S.rev['d0_' + e] = true; });
      } };
    }) };
  }
  /* what moved in a step, worked out from the picture before it (tk/motion.js on the end picture): a block that changed place
     slides there, new blocks come in one at a time, 10 exchanged for 1 (or 1 for 10) slide over from their old column, the
     blocks taken away fade out, a lit column with nothing new is ringed */
  function moveBlocks(i) {
    return ctx => {
      const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), st = ctx.stp; if (!Mo || !svg || !st) return null;
      const B = ctx.s; if (B.hv) return Mo.seq(svg).fade(svg.querySelectorAll('.b10-p, text')).play();
      const A = JSON.parse(st.base); A.rev = A.rev || {}; A.col = A.col || {}; for (let k = 0; k < i; k++) { const f = st.list[k].run; if (f) f(A); }
      const place = s => { Object.defineProperty(s, '_fit', { value: ctx.s._fit, writable: true, configurable: true, enumerable: false }); const G = geo(s), o = {}; for (let r = 0; r < G.R; r++) G.E.forEach(e => cell(s, r, e).forEach((id, j) => { o[id] = { r, e, b: blockAt(si(s, e), j, G.bx[e], G.ry[r] + 4) }; })); return { o, G }; };
      const a = place(A), b = place(B), q = Mo.seq(svg), el = id => svg.querySelector(`[data-p="${id}"]`), ids = Object.keys(b.o), same = A.off === B.off && A.hi === B.hi && A.lo === B.lo && a.G.R === b.G.R;
      const ko = same ? a.o : {}, gone = Object.keys(ko).filter(id => !b.o[id]), fresh = ids.filter(id => !ko[id]);
      const ghosts = []; let n = 0;
      if (i && gone.length) {
        const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'mo-x'); g.setAttribute('pointer-events', 'none');
        g.innerHTML = gone.map(id => blockSVG(A, si(A, ko[id].e), ko[id].b, 'x', '').replace(/ data-p="x"/, '')).join(''); svg.appendChild(g); ghosts.push(g); g.style.opacity = '0';
        q.to(g, [{ opacity: 1 }, { opacity: 1, offset: 0.5 }, { opacity: 0 }], { ms: 900 });
      }
      const mv = ids.filter(id => ko[id] && (ko[id].r !== b.o[id].r || ko[id].e !== b.o[id].e));
      mv.forEach((id, k) => { const x = ko[id].b, y = b.o[id].b; q.move(el(id), { dx: x[0] - y[0], dy: x[1] - y[1], ms: 700, with: k > 0 }); n++; });
      [...new Set(fresh.map(id => b.o[id].r + ':' + b.o[id].e))].sort((x, y) => y.split(':')[1] - x.split(':')[1]).forEach(c => {
        const L = fresh.filter(id => b.o[id].r + ':' + b.o[id].e === c), e = +c.split(':')[1], up = gone.filter(id => ko[id].e === e + 1), dn = gone.filter(id => ko[id].e === e - 1);
        const from = i && L.length >= 9 && up.length ? ko[up[0]].b : i && L.length === 1 && dn.length >= 9 ? ko[dn[0]].b : null;
        if (from) L.forEach((id, k) => { const y = b.o[id].b; q.move(el(id), { dx: from[0] - y[0], dy: from[1] - y[1], ms: 700, with: k > 0 }); }); else q.appear(L.map(el), { gap: Math.min(260, 1400 / L.length) }); n++;
      });
      const lit = [].concat(B.lit || []), cells = lit.flatMap(e => (b.G.R > 1 && B.op === 'show' ? [0, 1] : [0]).map(r => svg.querySelector(`[data-cell="${r}:${e}"]`))).filter(Boolean);
      if (!n && cells.length) q.ring(cells, { gap: 650, pad: -4, sw: 7 });
      const digs = b.G.E.flatMap(e => [0, 1].map(r => `d${r}_${e}`)).filter(k => ctx.shown(k) && !(i && (A.rev[k] || A.all))).map(k => svg.querySelector(`[data-t="${k}"] text, [data-q="${k}"] text`)).filter(Boolean); if (digs.length) q.appear(digs, { gap: 200 });
      const run = q.play(), stop = () => { run.stop(); ghosts.forEach(g => g.remove()); }; run.done.then(() => ghosts.forEach(g => g.remove()));
      return { ms: run.ms, stop, done: run.done };
    };
  }
  /* the halfway plan (the Hundred flat problem, Tim 21 Dec; sheets 44 and 45): the arrow is between two hundreds, 5 tens
     fill half of the next flat, hundreds + 50 is the number; a second number the same way. Only when the problem's answers
     have these numbers */
  function halfDemo(S0, P) {
    const L = S0.half, ans = (P.ans || []).map(Number);
    if (ans.length && !L.every(v => ans.some(x => near(x, v)))) return null;      // "Answer: 450 · 850 (halfway between 400 and 500 ...)"
    const steps = [];
    L.forEach((v, i) => {
      const h = Math.floor(v / 100), H = fmt(h * 100), N1 = fmt((h + 1) * 100), V = SP('a', fmt(v));
      if (!i) {
        steps.push({ say: `The arrow is between ${SP('y', H)} and ${SP('y', N1)}.<br>${h} flat${h === 1 ? '' : 's'} make${h === 1 ? 's' : ''} ${H}.`, run: S => { S.hv = { i, st: 1 }; } });
        steps.push({ say: `It is halfway to the next flat.<br>5 tens fill half of it: half of 100 is 50.`, run: S => { S.hv = { i, st: 2 }; } });
        steps.push({ say: `${H} + 50 = ${V}.<br>The missing number is ${V}.`, run: S => { S.hv = { i, st: 3 }; } });
      } else steps.push({ say: `Same way: ${h} hundreds and 5 tens.<br>${H} + 50 = ${V}.`, run: S => { S.hv = { i, st: 3 }; } });
    });
    steps[steps.length - 1].say += TK.EQ.end('Halfway is half of the next 100: 50.', L.map(v => `${fmt(v)} is halfway from ${fmt(v - 50)} to ${fmt(v + 50)}`).slice(-1)[0].replace(/^[\d,]+/, x => TK.EQ.b(x)) + '.');
    const eq = done => `<span class="eq-w">Missing number${L.length > 1 ? 's' : ''}:</span>` + L.map(v => TK.EQ.a(fmt(v), done)).join('');
    return { eq, steps, hint: 'Build the number at the arrow: flats for the hundreds, rods for the tens.' };
  }
  const parts = (S, r, sp) => { const L = exps(S).filter(e => N(S, r, e)).map(e => sp ? sp(e, plural(S, e, N(S, r, e))) : plural(S, e, N(S, r, e)));
    return !L.length ? '0' : L.length < 3 ? L.join(' and ') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1]; };
  function sumDemo(S0, A, B, R, sp, paint, W) {
    const add = S0.op === '+', F = v => fmtD(S0, v), steps = [];
    steps.push({ say: `Make ${SP('y', F(S0.aU))}: ${parts(S0, 0)}.<br>` + (add ? `Make ${SP('y', F(S0.bU))}: ${parts(S0, 1)}.` : `We take away ${SP('y', F(S0.bU))}: ${parts(S0, 1)}.`), run: () => {} });
    // play the tool's own steps on a copy, and word each one
    const X = JSON.parse(JSON.stringify(S0)), runOne = S => { const t = nextStep(S); if (t && !t.stuck) t.run(); };
    for (let i = 0; i < 20; i++) {
      const st = nextStep(X); if (!st) break; if (st.stuck) return null;
      let say;
      if (add && !st.x) {
        const e = st.e, a = N(X, 0, e), b = N(X, 1, e), c = X.carry[e] || 0, w = PL[e][2];
        say = `Add the ${w}: ${c ? `${a - c} + ${b} + ${c}` : `${a} + ${b}`} = ${sp(e, a + b)} ${pw(X, e, a + b)}.`;
      } else if (add) {
        const e = st.e, n = N(X, 0, e);
        say = `We have ${n} ${PL[e][2]}.<br>Exchange 10 ${PL[e][2]} for 1 ${PL[e + 1][1]}.`;
      } else if (!st.x) {
        const e = st.e, a = N(X, 0, e), b = N(X, 1, e);
        say = `Take away ${plural(X, e, b)}: ${a} − ${b} = ${sp(e, a - b)} ${pw(X, e, a - b)}.`;
      } else {
        const g = st.e, f = g + 1, need = exps(X).slice().reverse().find(x => N(X, 1, x) > N(X, 0, x));
        say = need === g ? `We can't take ${plural(X, g, N(X, 1, g))} from ${plural(X, g, N(X, 0, g))}.<br>Exchange 1 ${PL[f][1]} for 10 ${PL[g][2]}.`
          : `There are no ${PL[g][2]} to exchange.<br>Exchange 1 ${PL[f][1]} for 10 ${PL[g][2]}.`;
      }
      st.run();
      const e = st.e;
      steps.push({ say, hi: [`[data-z="${e}"]`].concat(st.x ? `[data-z="${e + 1}"]` : [], `[data-dig="${e}"]`), x: st.x, e, run: runOne });
    }
    if (!near(valOf(X, rowU(X, 0)), R) || steps.length < 2) return null;
    const wl = W.steps[W.steps.length - 1].say, last = `Now we have ${parts(X, 0, sp)}.<br>` + wl.slice(wl.indexOf('<br>') + 4), l0 = /^(.*?<br>)Make /.exec(W.steps[0].say); if (l0) steps[0].say = l0[1] + steps[0].say;
    // every exchange and the answer get their own step (one idea a step)
    steps.push({ say: last, run: () => {} });
    if (steps.length > 16) return null;
    const eq = W.eq;
    // each row's digits are written under its blocks; the last place worked out stays ? until the answer step
    const lastE = steps.length - 2;
    steps.forEach((st, i) => { const r0 = st.run; st.run = S => { r0(S); exps(S).forEach(e => { S.rev['d0_' + e] = S.rev['d1_' + e] = true; }); if (i === lastE && st.e != null) S.rev['d0_' + st.e] = false; }; });
    return { eq, steps, sum: S0.op };
  }
  // one number: count each place (what number is shown?), or put its blocks in (make 34: how many tens and ones?)
  function oneDemo(S0, A, ans, txt, inText, sp, P) {
    const paint = () => {}, E = TK.EQ;
    const F = v => fmtD(S0, v);
    const D = digitsOf(F(S0.aU).replace(/,/g, '')), cnt = e => (D && D.d[e]) || 0;
    const used = exps(S0).filter(e => cnt(e)), pv = e => fmtD(S0, cnt(e) * Math.pow(10, e - S0.lo));
    if (!used.length || used.length > 4) return null;
    // only a place-value question about this number: its answers are the number, its digits or its place values
    if (/\b(greater|less|smaller|bigger|larger|more|fewer|compare|circle|round|nearest|after|before|between|odd|even|money|QR|dh|cents?|pence|dollars?)\b|[$¢<>]/i.test(txt)) return null;
    if (!inText(A) && !has1(ans, A) && !(PV().asksNumber(P, A) && !ans.length)) return null;
    const span = exps(S0).filter(e => e <= Math.max(...used) && e >= Math.min(0, ...used));      // 508: 5 hundreds, 0 tens, 8 ones
    const isPart = x => span.some(e => near(x, cnt(e)) || near(x, +pv(e).replace(/,/g, '')));
    if (!ans.every(x => near(x, A) || isPart(x))) return null;
    const asks = /what (is the )?number|which number|the number is|write the (number|numeral)|numeral|count the|is shown/i;
    if (/number line|halfway|missing number|\bcommas?\b|\bestimate|\bcorrect\b|\btrue\b|exchange/i.test(txt)) return null;
    if (!ans.length && !(asks.test(txt) || PV().asksNumber(P, A) || new RegExp(`(=|\\()\\s*${F(S0.aU).replace(/[.,]/g, m => '\\' + m)}\\b`).test(txt))) return null;
    // "Make 34" (the number given, the answer its tens and ones) or "What number?" (the answer the number)
    const isCnt = S0.empty ? inText(A) : ans.length > 0 && !has1(ans, A) && inText(A), isNum = !isCnt;
    if (S0.empty && !isCnt) return null;
    const steps = [];
    if (isCnt) steps.push({ say: `Make ${SP('y', F(S0.aU))}.`, run: () => {} });
    used.forEach(e => {
      const n = cnt(e), w = pw(S0, e, n);
      if (S0.empty) steps.push({ say: `Put in ${sp(e, n + ' ' + w)}. That is ${pv(e)}.`, hi: `[data-cell="0:${e}"]`,
        run: S => { const c = S.r[0][e] = S.r[0][e] || []; for (let k = 0; k < n; k++) c.push(S.nid++); paint(S, 0, e); S.rev['d0_' + e] = true; } });
      else steps.push({ say: `Count the ${PL[e][2]}: ${sp(e, n + ' ' + w)} is ${pv(e)}.`, hi: `[data-cell="0:${e}"]`, run: S => { paint(S, 0, e); S.rev['d0_' + e] = true; } });
    });
    const sum = used.length > 1 ? `${used.map(pv).join(' + ')} = ${F(S0.aU)}.<br>` : '';
    const L = span.map(e => SP('a', cnt(e)) + ' ' + pw(S0, e, cnt(e)));
    const say = isNum ? `${sum}So the number is ${SP('a', F(S0.aU))}.`
      : `${sum}So ${F(S0.aU)} is ${L.length < 3 ? L.join(' and ') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1]}.`;
    const lst = used.map(e => plural(S0, e, cnt(e))), join = L => L.length < 3 ? L.join(' and ') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
    steps.push({ say: say + E.end('Each digit tells how many are in its place.', isNum ? `${join(lst)} is ${E.b(F(S0.aU))}.` : `${F(S0.aU)} is ${join(lst.map(x => x.replace(/^\d+/, d => E.b(d))))}.`), run: () => {} });
    if (steps.length > 6) return null;
    const chip = e => `<span class="eq-pv">${E.g(cnt(e))}<span class="eq-w">${pw(S0, e, cnt(e))}</span></span>`;
    return { eq: isNum ? done => `${used.map(chip).join('')}<span class="eq-op">=</span>${E.a(F(S0.aU), done)}` : done => `${E.g(F(S0.aU))}<span class="eq-op">=</span>${span.map(e => E.a(String(cnt(e)), done) + `<span class="eq-w">${pw(S0, e, cnt(e))}</span>`).join('')}`, steps };
  }
  const has1 = (L, v) => L.some(x => near(x, v));
  // Try it: the written column shows only when it has room to be read (never a scrap of it), the picked column's − / + stay
  // inside their column, the Counters button inside the tool (22 Dec)
  function roomStyle() {
    if (document.getElementById('b10-room')) return; const e = document.createElement('style'); e.id = 'b10-room';
    e.textContent = `.wyt.wy-side[data-tool="base10"] > .b10-wside{container-type:size}@container (max-height:110px){.wyt.wy-side > .b10-wside svg{display:none}}` +
      `@media (max-width:1599px){html.aplus .wyt.wy-side[data-tool="base10"] .wy-sb{width:54px;min-width:54px;height:54px}}.wyt[data-tool="base10"].wy-hasdm:not(.wy-dmon):not(.wy-side) .wy-eqn{min-width:44%}`;
    document.head.appendChild(e);
  }

  /* ---------------- steps told as a list (27 Dec; the set-ups of tk/more/base10.js): c._p is one of
       { K: a placeDemo plan }: one number on the mat, its steps' words in say
       { st: [{ s: words, T: trays }], end: { s, why, echo, T }, g: how many trays in each row, solo }: trays beside each other
     A tray: { t: its name, n: { place: how many blocks }, c: 'z' (amber: look here) or 'a' (blue: the answer), f: the words
     under its blocks, x: { place: how many of its last blocks are taken away (xf: 1, its first ones) }, w: its width (1) } or { op: a sign between two }.
     In the words {y:} {o:} {g:} {p:} are colored numbers, {a:} the answer, {b:} bold, {c: r: f: s:} a cube, rod, flat, big cube word */
  const tellTk = s => esc(s).replace(/\{([yogpabcrfs]):([^}]*)\}/g, (_, c, t) => c === 'b' ? `<b>${t}</b>` : 'crfs'.includes(c) ? `<span class="dm-p b10-w k${'crfs'.indexOf(c)}">${t}</span>` : `<span class="dm-${c}">${t}</span>`).replace(/\|/g, '<br>');
  function toldDemo(ctx, T) {
    const S0 = JSON.parse(ctx.start), E = TK.EQ, fin = o => tellTk(o.s) + E.end(tellTk(o.why), tellTk(o.echo)), eq = T.eq ? d => T.eq.map(([c, x]) => c === 'a' ? E.a(x, d) : c === 'g' ? E.g(x) : c === 'w' ? `<span class="eq-w">${esc(x)}</span>` : `<span class="eq-op">${esc(x)}</span>`).join('') : null;
    if (T.K) {
      const K = Object.assign({}, T.K, { eq, steps: T.K.steps.map(d => Object.assign({}, d, { say: d.why ? fin(d) : tellTk(d.s) })) }), pl = placeDemo(S0, K); if (!pl) return null;
      TK.hand.counts(pl.steps, S0, BA, { ones: 'blocks', given: T.make ? SP('y', T.make) : undefined }); return Object.assign(pl, { steps: pl.steps.map((st, i) => Object.assign(st, { anim: moveBlocks(i) })) });
    }
    // steps with the same trays keep the same places on the board; solo (all, or one step): laid out by itself
    const L = T.st.concat(T.end), sig = (o, i) => T.solo || o.solo ? 's' + i : o.T.map(t => t.op ? 'o' : 't').join(''), hd = L.some(o => o.T.some(t => t.t)) ? 1 : 0, ft = L.some(o => o.T.some(t => t.f)) ? 1 : 0;
    const lay = L.map((o, i) => { const G = L.filter((x, k) => sig(x, k) === sig(o, i)); return { mx: o.T.map((t, k) => t.op ? { op: 1 } : { w: t.w || 1, n: G.reduce((m, x) => { const n = x.T[k].n || {}; Object.keys(n).forEach(e => { m[e] = Math.max(m[e] || 0, n[e]); }); return m; }, {}) }), g: T.g && T.g.reduce((a, x) => a + x, 0) === o.T.length ? T.g : null, off: T.off || 0, hd, ft }; });
    return { eq, steps: L.map((o, i) => ({ say: o.why ? fin(o) : tellTk(o.s), hi: [], run: S => { S.tl = Object.assign({ T: o.T }, lay[i]); }, anim: tellAnim(i ? L[i - 1].T : null) })) };
  }
  // the blocks of one tray in a room of w by h: the biggest small cube (u), and how many of each block in a line
  const TG = (k, u) => k < 2 ? Math.max(1.5, u * 0.28) : Math.max(3, u * 0.55), TS2 = k => k === 0 ? [1, 1] : k === 1 ? [1, 10] : k === 2 ? [10, 10] : [10 + BD / U, 10 + BD / U];
  function trayLay(n, off, w, h, u) {
    const L = []; let W = 0;
    for (const e of Object.keys(n).map(Number).filter(e => n[e]).sort((a, b) => b - a)) {
      const k = clamp(e + off, 0, 3), m = n[e], [bw, bh] = TS2(k), gp = TG(k, u), P = k === 0 ? (m > 25 ? [10] : [5]) : k === 1 ? (m > 10 ? [10, 20] : m > 5 ? [5, 10] : [5]) : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]; let best = null;
      for (const p of P) { if (k > 1 && p > m) break; const c = Math.min(p, m), r = Math.ceil(m / p), ww = c * bw * u + (c - 1) * gp + (k < 2 ? Math.floor((c - 1) / 5) * gp : 0), hh = r * bh * u + (r - 1) * gp + (k === 0 ? Math.floor((r - 1) / 2) * gp : 0); if (hh <= h + 0.01 && (!best || ww < best.w)) best = { e, k, p, w: ww, h: hh, gp, bw, bh }; }
      if (!best) return null; L.push(best); W += best.w;
    }
    W += Math.max(0, L.length - 1) * Math.max(6, u * 1.1); return W <= w + 0.01 ? { L, W, sp: Math.max(6, u * 1.1) } : null;
  }
  const trayU = (n, off, w, h, top) => { let a = 0, b = top; if (trayLay(n, off, w, h, b)) return b; for (let i = 0; i < 16; i++) { const m = (a + b) / 2; if (trayLay(n, off, w, h, m)) a = m; else b = m; } return a; };
  function tellDraw(ctx) {
    const s = ctx.s, m = s.tl, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, ok = rm.w > 40 && rm.h > 40, W = ok ? rm.w : 639, H = ok ? rm.h : 300, z = clamp(Math.min(W / 639, H / 260), 0.45, 1.7), gap = 12 * z, pd = 9 * z, hd = m.hd ? 30 * z : 4 * z, ft = m.ft ? 30 * z : 4 * z, ow = 34 * z, N = m.mx.length;
    // the rows: given, or the ones with the biggest blocks
    const cut = R => { const o = [], per = Math.ceil(N / R); for (let i = 0; i < N; i += per) o.push(Math.min(per, N - i)); return o; }, tryG = m.g ? [m.g] : m.mx.some(x => x.op) ? [[N]] : [1, 2, 3].filter(r => r <= N).map(cut);
    let F = null;
    for (const G of tryG) for (const hr of G.length === 2 && m.g ? [0.28, 0.36, 0.43, 0.5, 0.57] : [0]) {
      const box = []; let i = 0, y = 2, u = 27 * z; const H0 = H - 4 - (G.length - 1) * gap;
      G.forEach((c, r) => { const R = m.mx.slice(i, i + c), h = hr ? H0 * (r ? 1 - hr : hr) : H0 / G.length, wt = R.reduce((a, x) => a + (x.op ? 0 : x.w), 0), full = W - 4 - (c - 1) * gap - R.filter(x => x.op).length * ow; let x = 2; const most = Math.min(full / wt, (G.length > 1 && G[0] !== G[1] && c > 1) ? 1e9 : 1e9); R.forEach(t => { const w = t.op ? ow : most * t.w; box.push([x, y, w, h]); if (!t.op) u = Math.min(u, trayU(t.n, m.off, w - 2 * pd, h - hd - ft - pd, u)); x += w + gap; }); y += h + gap; i += c; });
      if (!F || u > F.u * 1.02) F = { u, box };
    }
    const u = F.u; let g = '';
    const txt = (X, Y, t, w, f, c) => { t = String(t); f = Math.min(f, w / (Math.max(1, t.length) * 0.56)); return T(X, Y, t, f, c); };
    m.T.forEach((t, i) => {
      const [x, y, w, h] = F.box[i]; if (t.op) { g += T(x + w / 2, y + h / 2, t.op, 34 * z, t.c === 'a' ? 'b10-anst' : 't-ink'); return; }
      g += `<rect class="b10-sc${t.c === 'z' ? ' z' : t.c === 'a' ? ' ans' : ''}" data-tr="${i}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${10 * z}"/>`;
      if (t.t) g += txt(x + w / 2, y + hd / 2 + 2 * z, t.t, w - 10 * z, 21 * z, t.c === 'a' ? 'b10-anst' : 't-ink');
      if (t.f) g += txt(x + w / 2, y + h - ft / 2, t.f, w - 10 * z, 20 * z, t.c === 'a' ? 'b10-anst' : 't-ink');
      const y0 = y + hd, h0 = h - hd - ft, Q = trayLay(m.mx[i].n, m.off, 1e9, h0, u); if (!Q) return; let bx = x + (w - Q.W) / 2;
      // blocks far from the middle (the rest of the room is for another step): in the middle
      { let X = 0, a0 = null, a1 = 0; Q.L.forEach(q => { const n = Math.min((t.n || {})[q.e] || 0, q.p); if (n) { if (a0 == null) a0 = X; a1 = X + n * q.bw * u + (n - 1) * q.gp + (q.k < 2 ? Math.floor((n - 1) / 5) * q.gp : 0); } X += q.w + Q.sp; }); const d = Q.W / 2 - ((a0 || 0) + a1) / 2; if (a0 != null && Math.abs(d) > w * 0.07) bx += d; }
      Q.L.forEach(q => { const n = (t.n || {})[q.e] || 0, out = (t.x || {})[q.e] || 0;
        for (let j = 0; j < n; j++) { const c = j % q.p, r = Math.floor(j / q.p), px = bx + c * (q.bw * u + q.gp) + (q.k < 2 ? Math.floor(c / 5) * q.gp : 0), py = y0 + (h0 - q.h) / 2 + r * (q.bh * u + q.gp) + (q.k === 0 ? Math.floor(r / 2) * q.gp : 0); g += sumItem({ q: 'b', k: q.k, x: px, y: py, u, o: 1, left: t.xf ? j < out : j >= n - out }).replace('<g ', `<g data-tb="${i}_${q.e}_${j}" `); }
        bx += q.w + Q.sp; });
    });
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Base-ten blocks: ${esc(m.T.filter(t => t.t).map(t => t.t).join(', '))}"><g class="b10-sum">${g}</g></svg>`; size(ctx, W, H); s.fresh = [];
  }
  // what is new in this step comes in one at a time; nothing new: the tray to look at is ringed
  const tellAnim = was => ctx => {
    const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), m = ctx.s.tl; if (!Mo || !svg || !m) return null; const q = Mo.seq(svg), had = (i, e) => ((((was || [])[i] || {}).n) || {})[e] || 0;
    const nw = [...svg.querySelectorAll('[data-tb]')].filter(b => { const [i, e, j] = b.dataset.tb.split('_').map(Number); return j >= had(i, e); });
    if (nw.length) q.appear(nw, { gap: Math.min(200, 1400 / nw.length) }); else { const L = m.T.map((t, i) => t.c ? svg.querySelector(`[data-tr="${i}"]`) : null).filter(Boolean); if (L.length) q.ring(L, { gap: 450, pad: -3, sw: 6 }); }
    return q.play();
  };

  /* ---------------- the tool */
  const def = {
    key: 'base10', title: 'Base-ten blocks', icon: '🧱', place: 'split', kit: 'Place value', headH: 0, winId: 'p-base10', fluid: 'both', ctrlAt: 'side',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.72, Math.max(760, geo(ctx.s).W * 0.62 + 80)),
    swatches: [['#f2d39b', 'Wood']].concat(TK.util.COLORS),
    // 248 + 376 = with only 248 (or other numbers) loaded: both numbers, the sum's sign
    fromSum(c, ex) {
      if (c._p) return null;
      if (c.a != null && c.b != null && (c.op === '+' || c.op === '-')) return null;      // the set-up has its own sum ("2 + 5 = 7" is a line of the column work): fromProb decides
      if (ex.a == null || ex.b == null) return null;           // a missing number: fromProb finds it
      if ((ex.op !== '+' && ex.op !== '-') || !(ex.a >= 0 && ex.b >= 0) || ex.a >= 1e4 || ex.b >= 1e4 || (ex.op === '-' && ex.b > ex.a)) return null;
      const dp = v => (String(v).split('.')[1] || '').length; if (dp(ex.a) > 3 || dp(ex.b) > 3) return null;
      if (TK.util.num(c.a, NaN) === ex.a && TK.util.num(c.b, NaN) === ex.b && c.op === ex.op) return null;
      const o = Object.assign({}, c, { a: ex.a, b: ex.b, op: ex.op }); delete o.answer; delete o.start; return o;
    },
    // the problem's own numbers: a missing part (60 + ? = 100 is 100 − 60), 3/10 + 4/100 in blocks, both numbers of a comparison
    fromProb(c, P) {
      if (!c || c._p || !P || !PV() || c.start || c.ask || c.words || /missing digits?/i.test(String((P && P.text) || ''))) return null;
      const n = x => { const D = digitsOf(x); return D ? +String(x).replace(/[,\s]/g, '') : null; }, a = n(c.a), t = String(P.text || ''), two0 = c.op === '+' || c.op === '-';
      if (a == null && !isQ(c.a)) return null;
      const fits = L => { const D = L.map(x => digitsOf(String(x))); if (D.some(d => !d || d.dp > 3)) return false; const dp = Math.max(...D.map(d => d.dp)); return Math.max(...D.map(d => d.hi)) <= (dp > 2 ? 0 : dp ? 1 : 3); };
      const col = TK.defs.column && TK.defs.column.sumOf; let z = null;
      if (two0 && col) { const k = col({ op: c.op, a: c.a, b: c.b }, P); if (k && (k.op === '+' || k.op === '-')) z = k; if (k && !k.line && k.op === c.op && a != null && near(k.a, a) && near(k.b, n(c.b))) return null; }
      if (!z && a != null) z = PV().sumIn(a, P);
      if (z) { const r = +(z.op === '+' ? z.a + z.b : z.a - z.b).toFixed(6); if (r >= 0 && z.b && fits([z.a, z.b, r]) && !(two0 && near(a, z.a) && near(n(c.b), z.b) && c.op === z.op)) {
        const o = Object.assign({}, c, { a: z.a, b: z.b, op: z.op }); delete o.answer; delete o.cols; if (!/\./.test(String(z.a) + z.b)) delete o.whole; return o; } return null; }
      if (!two0 && c.b == null && a != null) { const L = PV().cmpNums(t, a); if (L && L.length === 2 && fits(L)) return Object.assign({}, c, { a: L[0], b: L[1], op: 'show' }); }
      // 844 ÷ 4 with only its answer (or a part) loaded: the number to share
      if (!two0 && c.b == null && a != null) { const g = PV().groupsFor(P, a); if (g && !near(g.a, a) && fits([g.a]) && PV().sharePlan(g, 'blocks', 60)) { const o = Object.assign({}, c, { a: g.a, op: 'show' }); delete o.answer; delete o.cols; return o; } }
      return null;
    },
    init(cfg, ctx) { const s = setup(cfg, ctx.grade ? W2.gradeNum(ctx.grade) : 99); s.rev = {}; return s; },
    onReset(ctx) { ctx.hl = null; },        // Start again: no digit's blocks stay lit (tool audit D16)
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.r)) s.r = [{}, {}]; s.log = s.log || []; s.carry = s.carry || {}; s.wk = s.wk || {}; },
    read(ctx) {
      const s = ctx.s;
      if (!two(s)) return [{ k: 'n', label: 'What number?', val: fmtU(s, rowU(s, 0)), big: true }];
      if (s.op === 'show') { const A = rowU(s, 0), B = rowU(s, 1), c = A > B ? '>' : A < B ? '<' : '=';
        return [{ k: 'a', label: 'Top number', val: fmtU(s, A) }, { k: 'b', label: 'Bottom number', val: fmtU(s, B) }, { k: 'cmp', label: 'Compare', val: `${fmtU(s, A)} ${c} ${fmtU(s, B)}`, big: true }]; }
      // + and −: no readings row (Tim, 4 Dec: the blocks much bigger). The two numbers are on the mat and in the written
      // column, and the written column fills in the answer as the steps go (Show answer plays them all)
      return [];
    },
    // what the model shows (tools_touch_test): each row's number (its blocks), and the readings on show
    shows(ctx) { const s = ctx.s, out = [fmtU(s, rowU(s, 0))]; if (two(s)) out.push(fmtU(s, rowU(s, 1))); def.read(ctx).forEach(it => { if (ctx.shown(it.k)) out.push(it.val); }); return out; },
    // the picked column (a tap on a block or a column): else the ones (the lowest place) of the top row
    pick(ctx) { const s = ctx.s, c = ctx.sel && ctx.sel.cell; return c && exps(s).includes(c.e) && (c.r === 0 || two(s)) ? c : { r: 0, e: exps(s).includes(0) ? 0 : s.lo }; },
    controls(ctx) {
      const s = ctx.s, { r, e } = this.pick(ctx), n = N(s, r, e), row = two(s) ? (r ? ' (bottom)' : ' (top)') : '', keep = () => { ctx.sel = { cell: { r, e }, e }; };
      return [
        { t: 'step', k: 'cnt', label: PL[e][0] + row, val: n, min: 0, max: LIM, inc: () => { keep(); return addB(s, r, e); }, dec: () => { keep(); return takeB(s, r, e); } },
        e < 3 - s.off ? { t: 'btn', k: 'make', label: `Exchange 10 for 1 ${PL[e + 1][1]}`, html: 'Exchange', ic: 'make', pri: n >= 10, dis: !!why.make(s, r, e), why: why.make(s, r, e), run: () => { keep(); make(s, r, e); ctx.toast(`10 ${PL[e][2]} make 1 ${PL[e + 1][1]}`); } } : null,
        e > s.lo ? { t: 'btn', k: 'brk', label: `Break 1 into 10 ${PL[e - 1][2]}`, html: 'Break', ic: 'brk', dis: !!why.brk(s, r, e), why: why.brk(s, r, e), run: () => { keep(); brk(s, r, e); } } : null,
        r === 1 && N(s, 1, e) && s.op !== 'show' ? { t: 'btn', k: 'join', label: s.op === '+' ? 'Put them together' : 'Take them away', ic: 'join', run: () => { keep(); return this.join(ctx, e); } } : null,
        { t: 'btn', k: 'words', label: s.words ? 'Hide the number in words' : 'Say the number in words', ic: 'mark', opt: true, on: !!s.words, dis: s.lo < 0 || two(s), why: 'Words are for one whole number', run: () => { s.words = !s.words; s.rev.n = true; } },
        { t: 'btn', k: 'empty', label: 'Clear the mat', ic: 'trash', opt: true, run: () => { s.r = [{}, {}]; s.log = []; s.carry = {}; s.wk = {}; s.col = {}; } },
      ];
    },
    // Show steps: the written steps, ones first (+ put together, exchange; − take away, break when there are not enough),
    // each lighting the column it works on (an exchange or a break lights the new blocks too); showing one number: each
    // column's blocks with the running total
    steps(ctx) {
      const s = ctx.s, S = JSON.parse(JSON.stringify(s)), out = [];
      if (s.op === 'show') {
        if (two(s)) return [];
        let tot = 0;
        return exps(s).filter(e => N(s, 0, e)).map(e => { const v = N(s, 0, e) * Math.pow(10, e - s.lo), t0 = tot; tot += v;
          return { say: `${plural(s, e, N(s, 0, e))} = ${fmtU(s, v)}.` + (t0 ? ` ${fmtU(s, t0)} + ${fmtU(s, v)} = ${fmtU(s, tot)}` : ''), run: X => { X.rev['d0_' + e] = true; }, hi: `[data-cell="0:${e}"]` }; });
      }
      for (let i = 0; i < 40; i++) {
        const st = nextStep(S); if (!st || st.stuck) break; st.run(); S.log.push(st.txt);
        const e = st.e, hi = st.x ? ['.b10-p.new', `[data-cell="0:${e}"]`] : [`[data-cell="0:${e}"]`, `[data-dig="${e}"]`];
        out.push({ say: st.txt, hi, run: X => { const t = nextStep(X); if (t && !t.stuck) { t.run(); X.log.push(t.txt); } } });
      }
      const A = ansU(s);
      if (out.length && A != null && s.bU != null) out[out.length - 1].say += `. ${fmtU(s, s.aU)} ${s.op === '+' ? '+' : '−'} ${fmtU(s, s.bU)} = ${fmtU(s, A)}`;
      return out;
    },
    note(ctx) {
      const s = ctx.s; if (ctx.dplan && ctx.mode === 'show') return '';      // Show me has its own words
      let h = s.note ? `<span class="warn">${esc(s.note)}</span> ` : '';
      if (s.op === 'show' && two(s) && ctx.shown('cmp')) {
        const e = exps(s).find(x => N(s, 0, x) !== N(s, 1, x));
        if (e != null) { const a = N(s, 0, e), b = N(s, 1, e); h += `<b>${plural(s, e, a)} and ${plural(s, e, b)}: ${plural(s, e, Math.max(a, b))} is more.</b>`; }
        else h += '<b>The same blocks: the numbers are equal.</b>';
      }
      if (s.words && ctx.shown('n') && !s.lo) h += `<b>${esc(P1.words(rowU(s, 0)))}</b>`;
      if (s.op !== 'show') {
        const L = s.log.length;
        if (L) h += `<span class="b10-log">Step ${L}: <b>${esc(s.log[L - 1])}</b></span>`;
      }
      return h;
    },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { if (s.op === 'show') return; s.pre = JSON.stringify({ r: s.r, log: s.log, carry: s.carry, wk: s.wk, hi: s.hi, col: s.col });
        for (let i = 0; i < 80; i++) { const st = nextStep(s); if (!st || st.stuck) break; st.run(); s.log.push(st.txt); } s.fresh = []; }
      else if (s.pre) { Object.assign(s, JSON.parse(s.pre)); s.pre = null; }
    },
    summary: ctx => { const s = ctx.s; return { op: s.op, off: s.off, places: exps(s), rows: [0, 1].map(r => Object.fromEntries(exps(s).map(e => [e, N(s, r, e)]))), value: [rowU(s, 0), two(s) ? rowU(s, 1) : null].map(u => u == null ? null : fmtU(s, u)), a: fmtU(s, s.aU), b: s.bU == null ? null : fmtU(s, s.bU), steps: s.log.length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      roomStyle(); const { s, v } = ctx; const wy = ctx.root.closest('.wyt') || ctx.root; [1, 2, 3].forEach(n => wy.classList.toggle('b10-d' + n, s.off === n));      // decimals: each place its own color (p1.css)
      if (s.pm && PV().shareDraw(ctx, flatBlock)) { const w0 = ctx.root.querySelector(':scope > .b10-wside'); if (w0) w0.remove(); return; }
      if (s.tl) { endTween(ctx); ctx._sv = null; tellDraw(ctx); const w0 = ctx.root.querySelector(':scope > .b10-wside'); if (w0) w0.remove(); return; }
       s.cmpE = s.op === 'show' && two(s) ? exps(s).find(x => N(s, 0, x) !== N(s, 1, x)) : null;
      if (sumOn(ctx)) { sumDraw(ctx); const w0 = ctx.root.querySelector(':scope > .b10-wside'); if (w0) w0.remove(); return; }
      endTween(ctx); ctx._sv = null; fitRoom(ctx);
      const R = render(ctx); v.box.innerHTML = R.svg; size(ctx, R.G.W, R.G.H); s.fresh = [];
      if (hand(ctx)) { const G = R.G; TK.hand.paint(ctx, BA, { plus: k => { const r = +k[0], e = +k.slice(2); return [G.x[e] + 12, G.ry[r] + G.rh[r] - DIG + 2, G.cw[e] - 24, DIG - 10]; }, piece: (k, i) => blockAt(si(s, +k.slice(2)), i, G.bx[+k.slice(2)], G.ry[+k[0]] + 4) }); }
      let wb = ctx.root.querySelector(':scope > .b10-wside');
      if (ctx.root.classList.contains('wy-side') && s.colm && two(s) && s.op !== 'show' && !(s.hv && s.half)) {
        if (!wb) {
          wb = document.createElement('div'); wb.className = 'b10-wside'; ctx.root.appendChild(wb);
          wb.addEventListener('click', e => { const d = e.target.closest && e.target.closest('[data-dig]'); if (d) { const k = +d.dataset.dig; ctx.hl = ctx.hl === k ? null : k; ctx.draw(); } });
        }
        wb.innerHTML = sideWritten(s, R.G, ctx.hl != null ? ctx.hl : (ctx.sel || {}).e);
      } else if (wb) wb.remove();
    },
    parts: '[data-p], [data-cell], [data-xch]',
    partLabel(ctx, el) {
      const s = ctx.s;
      if (el.dataset.p != null) { const w = where(s, +el.dataset.p); return w ? `1 ${PL[w.e][1]} (${blockName(s, w.e, 1)})` : 'Block'; }
      const [r, e] = (el.dataset.cell || el.dataset.xch).split(':').map(Number);
      return el.dataset.xch ? `Exchange 10 ${PL[e][2]}` : `${PL[e][0]} column, ${r ? 'bottom' : 'top'} row: ${N(s, r, e)}`;
    },
    part(ctx, el) { const p = el.closest && el.closest('.wyt [data-p]'); return p ? 'b' + p.dataset.p : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!where(ctx.s, i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    join(ctx, e) {                       // the bottom row's blocks of a column go up (+) or are taken from the top row (−)
      const s = ctx.s, a = N(s, 0, e), b = N(s, 1, e); if (!b) return false;
      if (s.op === '+') { s.r[0][e] = cell(s, 0, e).concat(cell(s, 1, e)); s.r[1][e] = []; s.log.push(`${plural(s, e, a)} + ${plural(s, e, b)} = ${plural(s, e, a + b)}`); return; }
      if (a < b) { ctx.toast(`Not enough ${PL[e][2]}.${e < s.hi ? ` Break a ${PL[e + 1][1]}.` : ''}`); return false; }
      cell(s, 0, e).slice(a - b).forEach(i => delete s.col[i]); cell(s, 1, e).forEach(i => delete s.col[i]);
      s.r[0][e] = cell(s, 0, e).slice(0, a - b); s.r[1][e] = []; s.log.push(`${plural(s, e, a)} − ${plural(s, e, b)} = ${plural(s, e, a - b)}`);
    },
    // the same number on the Place value chart (Tim, 21 Dec: he likes its counters too): one small Counters button in the
    // switch row (tk.js doSwap). The top row's number (in the halfway picture: the number at the arrow), its places
    swap(ctx) {
      const s = ctx.s, PVK = { 3: 'Th', 2: 'H', 1: 'T', 0: 'O', '-1': 't', '-2': 'h', '-3': 'th' };
      const v = s.hv && s.half ? fmt(s.half[s.hv.i]) : fmtU(s, rowU(s, 0)), cols = exps(s).map(e => PVK[e]).filter(Boolean);
      return { k: 'pvchart', label: 'Counters', ic: 'counters', title: 'Show this number with place value counters', cfg: { digits: v.replace(/,/g, '').replace('−', '-'), cols } };
    },
    // a tap acts at once (no pop-up): a "?" shows (or hides), a digit lights its blocks, Exchange ▸ exchanges, a block or a
    // column picks that column (its buttons under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q; return ctx.act(() => { s.rev[k] = !ctx.shown(k); if (s.all && !s.rev[k]) s.all = false; }); }
      const d = el.closest && el.closest('[data-dig]'); if (d) { const e = +d.dataset.dig; ctx.hl = ctx.hl === e ? null : e; ctx.draw(); return; }
      const x = el.closest && el.closest('[data-xch]'); if (x) { const [r, e] = x.dataset.xch.split(':').map(Number); const w = why.make(s, r, e); if (w) return ctx.toast(w); ctx.act(() => make(s, r, e)); return ctx.toast(`10 ${PL[e][2]} make 1 ${PL[e + 1][1]}`); }
      const p = el.closest && el.closest('[data-p]'), w = p ? where(s, +p.dataset.p) : null;
      if (w) { ctx.sel = { cell: w, e: w.e, ids: [+p.dataset.p] }; return ctx.draw(); }
      const c = el.closest && el.closest('[data-cell]');
      if (c) { const [r, e] = c.dataset.cell.split(':').map(Number); ctx.sel = { cell: { r, e }, e }; return ctx.draw(); }
      if (el.closest && el.closest('svg')) { ctx.hl = null; ctx.sel = null; ctx.draw(); }
    },
    // a drop: where it lands decides the move
    over(ctx, ref, p) {
      const s = ctx.s, G = geo(s), w = where(s, ref.id); if (!w) return null;
      const t = cellAt(s, G, p[0], p[1]);
      if (!t) return { text: 'Take it away', go: true, kind: 'take' };
      if (t.r === w.r && t.e === w.e) return null;
      if (t.r === w.r && t.e === w.e - 1) return { text: `Break it into 10 ${PL[t.e][2]}?`, kind: 'brk', t };
      if (t.r === w.r && t.e === w.e + 1) { const m = why.make(s, w.r, w.e); return m ? { text: m, kind: 'no' } : { text: `Make 1 ${PL[t.e][1]}`, go: true, kind: 'make', t }; }
      if (t.e === w.e && t.r !== w.r && s.op === '+') return { text: 'Put it together', go: true, kind: 'move', t };
      if (t.e === w.e && w.r === 1 && t.r === 0 && s.op === '-') return N(s, 0, w.e) ? { text: 'Take it away from the top row', go: true, kind: 'cancel', t } : { text: `Not enough ${PL[w.e][2]}. Break a ${PL[w.e + 1] ? PL[w.e + 1][1] : 'block'}.`, kind: 'no' };
      if (t.e === w.e && t.r !== w.r) return { text: 'Move it here', go: true, kind: 'move', t };
      return { text: 'Blocks go in their own column', kind: 'no' };
    },
    drop(ctx, ref, p, e) {
      const s = ctx.s, w = where(s, ref.id), o = this.over(ctx, ref, p); if (!w || !o) return ctx.draw();
      if (o.kind === 'take') return ctx.act(() => takeB(s, w.r, w.e, ref.id));
      if (o.kind === 'make') { ctx.act(() => make(s, w.r, w.e, [ref.id])); return ctx.toast(`10 ${PL[w.e][2]} make 1 ${PL[w.e + 1][1]}`); }
      if (o.kind === 'move') return ctx.act(() => { s.r[w.r][w.e] = cell(s, w.r, w.e).filter(i => i !== ref.id); (s.r[o.t.r][w.e] = s.r[o.t.r][w.e] || []).push(ref.id); });
      if (o.kind === 'cancel') return ctx.act(() => { takeB(s, 1, w.e, ref.id); takeB(s, 0, w.e); });
      if (o.kind === 'brk') {        // breaks it (no pop-up; Undo brings it back), and says so
        const m = why.brk(s, w.r, w.e); if (m) { ctx.toast(m); return ctx.draw(); }
        ctx.act(() => brk(s, w.r, w.e, ref.id)); return ctx.toast(`1 ${PL[w.e][1]} is 10 ${PL[w.e - 1][2]}`);
      }
      ctx.toast(o.text); ctx.draw();
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const p = el.closest && el.closest('[data-p]'); return p ? { id: +p.dataset.p } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-p="${ref.id}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => this.over(ctx, ref, p),
        drop: (ref, p, e) => this.drop(ctx, ref, p, e),
        ring: (ids, r, e) => {
          const s = ctx.s, by = {}; ids.forEach(i => { const w = where(s, i); if (w) (by[w.r + ':' + w.e] = by[w.r + ':' + w.e] || []).push(i); });
          const k = Object.keys(by).find(c => by[c].length >= 10);
          if (k) { const [r2, e2] = k.split(':').map(Number), m = why.make(s, r2, e2); if (!m) { ctx.act(() => make(s, r2, e2, by[k])); return ctx.toast(`10 ${PL[e2][2]} make 1 ${PL[e2 + 1][1]}`); } ctx.toast(m); }
          ctx.sel = { ids }; ctx.draw(); void e;
        },
        inside: rr => { if (sumOn(ctx)) return []; const s = ctx.s, G = geo(s), ids = [];
          for (let r = 0; r < G.R; r++) G.E.forEach(e => cell(s, r, e).forEach((id, i) => { const b = blockAt(si(s, e), i, G.bx[e], G.ry[r] + 4), inn = W1.inRect(rr, b[0] + b[2] / 2, b[1] + b[3] / 2);
            const el = v.box.querySelector(`[data-p="${id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(id); }));
          return ids; },
        good: ids => { const s = ctx.s, by = {}; ids.forEach(i => { const w = where(s, i); if (w) by[w.r + ':' + w.e] = (by[w.r + ':' + w.e] || 0) + 1; }); return Object.values(by).some(n => n >= 10); },
        noRing: el => !!(el.closest && el.closest('[data-q], [data-xch], [data-dig]')),
      });
    },
    // help: screen points of a block / a column
    blockC(ctx, r, e, i) { if (sumOn(ctx) && ctx._sv) { const c = ctx._sv.piece(r + ':' + e, i); return c ? P2S(ctx, c[0] + c[2] / 2, c[1] + c[3] / 2) : null; } const s = ctx.s, G = geo(s); if (!G.x[e] && G.x[e] !== 0) return null; const b = blockAt(si(s, e), i, G.bx[e], G.ry[r] + 4); return P2S(ctx, b[0] + b[2] / 2, b[1] + Math.min(b[3], 60) / 2); },
    cellC(ctx, r, e) { if (sumOn(ctx) && ctx._sv) { const c = ctx._sv.at[r + ':' + e]; return c ? P2S(ctx, c[0] + c[2] / 2, c[1] + c[3] / 2) : null; } const s = ctx.s, G = geo(s); return G.x[e] == null ? null : P2S(ctx, G.x[e] + G.cw[e] / 2, G.ry[r] + G.rh[r] - DIG - 20); },
    lowE: ctx => ctx.s.lo, topE: ctx => { const s = ctx.s; return exps(s).find(e => e > s.lo && N(s, 0, e)) != null ? exps(s).find(e => e > s.lo && N(s, 0, e)) : Math.min(s.hi, s.lo + 1); },
    help: [
      { demo: 'tap', say: 'Tap a ten (a rod), then Break 1 into 10 under the mat. Hundreds and thousands break the same way.', show: ctx => ({ tap: true, pts: [def.blockC(ctx, 0, def.topE(ctx), 0) || def.cellC(ctx, 0, def.topE(ctx))] }) },
      { demo: 'circle', say: 'Draw a ring around 10 ones to make 1 ten (10 tens make 1 hundred).', show: ctx => { const s = ctx.s, G = geo(s), e = s.lo; return { pts: ellipse(ctx, G.x[e] + G.cw[e] / 2, G.ry[0] + 60, G.cw[e] / 2, 60) }; } },
      { demo: 'drag', say: 'Drag a block to the next column up to exchange, or onto the other row to put them together. Drag it off the mat to take it away.', show: ctx => { const s = ctx.s, e = s.lo; return { pts: [def.blockC(ctx, 0, e, 0) || def.cellC(ctx, 0, e), def.cellC(ctx, 0, Math.min(s.hi, e + 1))] }; } },
      { demo: 'step', say: 'Tap Show steps: ones first. Each step is written beside the mat.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="steps"]') || def.cellC(ctx, 0, ctx.s.lo)] }) },
      { demo: 'field', say: 'Tap a ? to show a digit or the answer. Use − and + to change a column.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button') || def.cellC(ctx, 0, ctx.s.lo)] }) },
    ],
    tips: ['Build the number first: "How many tens? How many ones?" Tap each column\'s ? to check.',
      '"Can we have 13 in the ones?" Exchange: 10 ones make 1 ten. Point at the small 1 in the written column: "Where is this ten on the mat?"',
      'Subtraction: "Can I take 7 ones from 3 ones? No: break a ten." Tap the tens, then Break 1 into 10.',
      'Cover the written column with Hide (👁 off) and ask a student to write the next step from the blocks.'],
    coach: [
      { at: ctx => { const p = def.cellC(ctx, 0, ctx.s.lo); return p ? { left: p[0] - 60, top: p[1] - 60, right: p[0] + 60, bottom: p[1] + 60, width: 120, height: 120 } : null; }, say: 'Tap a column or a block, then use the buttons under the mat.', side: 'right' },
      { at: ctx => { const s = ctx.s, G = geo(s), e = s.lo; return R2S(ctx, G.x[e], G.ry[0], G.cw[e], 120); }, say: 'Fast way: ring 10 ones to make a ten.', side: 'below' },
      HELPBTN],
    geo, N, exps, rowU, fmtU, nextStep, digitsOf,
    look: { blockG, PL, exps, N, fmtU, plural },      // for tk/base10_move.js (Move blocks)
  };
  (TK.again || (d => { (TK.againQ = TK.againQ || []).push(d); }))(def);      // a problem no plan reads, read once more as the sum it asks for (pvchart.js)
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    base10: ['🧱 Base-ten blocks', c => TK.open('base10', c)],
  });
})();
