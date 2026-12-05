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

  /* ---------------- geometry (drawing units) */
  // tight, so the blocks fill the tool (Tim, 4 Dec): GUT (the + / − beside a second row) only with two rows
  let GUT = 64, DD = 0, RW = 24; const HEAD = 52, DIG = 66, PAD = 12, CW = 50;
  function blockWH(k, n) {                                // the width and height the blocks of one cell need
    n = Math.max(n, 1);
    if (k <= 0) { const lines = Math.ceil(n / 5), c = RW + 12; return [24 + 5 * (c + DD), 24 + lines * (c + DD) + Math.floor((lines - 1) / 2) * 12]; }
    if (k === 1) { const per = Math.min(n, 10); return [24 + per * (RW + 10 + DD) + (per > 5 ? 14 : 0), 24 + Math.ceil(n / 10) * (252 + DD) - 12]; }
    const piles = Math.ceil(n / 10), q = Math.min(n, 10) - 1;
    if (k === 2) return [24 + piles * (240 + q * 14) + (piles - 1) * 20, 24 + 240 + q * 14];
    return [24 + piles * (300 + q * 24) + (piles - 1) * 20, 24 + 300 + q * 8];
  }
  function blockAt(k, i, x, y) {                          // a block's box in its cell
    if (k <= 0) { const l = Math.floor(i / 5), c = RW + 12; return [x + 12 + (i % 5) * (c + DD), y + 12 + l * (c + DD) + Math.floor(l / 2) * 12, RW + 2 + DD, RW + 2 + DD]; }
    if (k === 1) { const j = i % 10; return [x + 12 + j * (RW + 10 + DD) + (j >= 5 ? 14 : 0), y + 12 + Math.floor(i / 10) * (252 + DD), RW + DD, 240 + DD]; }
    const p = Math.floor(i / 10), q = i % 10;
    if (k === 2) return [x + 12 + p * (240 + 9 * 14 + 20) + q * 14, y + 12 + q * 14, 240, 240];
    return [x + 12 + p * (300 + 9 * 24 + 20) + q * 24, y + 12 + q * 8, 300, 300];
  }
  /* the mat fills its room (Tim, 4 Dec: the blocks big, no white margins): each cell is as wide and each row as tall as
     its blocks need (plus the digit box), the written column only when it does not make the blocks smaller (s._fit.wc),
     then the cells (or rows) stretch to the room's shape (s._fit.ra, its width / height), the blocks centred in them */
  function geo(s) {
    const E = exps(s), R = two(s) ? 2 : 1, cw = {}, x = {}, rh = [], bx = {}, F = s._fit || {};
    GUT = R > 1 ? 64 : 12; DD = F.dd || 0; RW = F.rw || 24;
    E.forEach(e => { const n = Math.max(N(s, 0, e), R > 1 ? N(s, 1, e) : 0, 1); cw[e] = Math.max(si(s, e) <= 0 ? 204 : 120, blockWH(si(s, e), n)[0] + 4, 100); });
    for (let r = 0; r < R; r++) rh.push(Math.max(96, ...E.map(e => blockWH(si(s, e), N(s, r, e))[1])) + DIG + (E.some(e => N(s, r, e) >= 10) ? 70 : 0));
    const colW0 = s.colm && two(s) && s.op !== 'show' && F.wc !== false ? (E.length + 1) * CW + 40 : 0;
    let matW = GUT + E.reduce((a, e) => a + cw[e], 0), matH = HEAD + rh.reduce((a, h) => a + h, 0) + (R - 1) * PAD;
    let W = matW + (colW0 ? colW0 + 40 : 0) + 16, H = matH + 16;
    if (F.ra > 0) {
      if (W / H < F.ra) { const add = (H * F.ra - W) / E.length; E.forEach(e => { cw[e] += add; }); matW += add * E.length; W = H * F.ra; }
      else { const add = (W / F.ra - H) / R; for (let r = 0; r < R; r++) rh[r] += add; matH += add * R; H = W / F.ra; }
    }
    let cx = GUT; E.forEach(e => { x[e] = cx; bx[e] = cx + 4 + Math.max(0, (cw[e] - 4 - blockWH(si(s, e), Math.max(N(s, 0, e), R > 1 ? N(s, 1, e) : 0, 1))[0]) / 2); cx += cw[e]; });
    const ry = [HEAD]; for (let r = 1; r < R; r++) ry.push(ry[r - 1] + rh[r - 1] + PAD);
    return { E, R, cw, x, bx, rh, ry, matW, matH, colX: matW + 40, colW: colW0, W, H };
  }
  // choose the written column and the room's shape for this room (called by draw)
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    const set = f => Object.defineProperty(s, '_fit', { value: f, writable: true, configurable: true, enumerable: false });
    if (!(rm.w > 40 && rm.h > 40)) return set({});
    const k = f => { set(f); const G = geo(s); return Math.min(rm.w / G.W, rm.h / G.H); };
    const wc = !(s.colm && two(s) && s.op !== 'show') || k({ wc: true }) >= k({ wc: false }) * 0.92;
    // rods and cubes as chunky as the spare width allows (Tim, 4 Dec: upright, wider, fill the space): a 3D depth face
    const k0 = k({ wc }), dd = [14, 10, 6].find(d => k({ wc, dd: d }) >= k0 * 0.97) || 0;
    // and the tens rods (and ones) wider, up to 1.75 units, while that does not make the mat smaller (Tim, 4 Dec)
    const rw = [42, 38, 34, 30, 27].find(w => k({ wc, dd, rw: w }) >= k0 * 0.97) || 24;
    set({ wc, dd, rw, ra: rm.w / rm.h });
  }
  const cellAt = (s, G, px, py) => {
    if (px < GUT || px > G.matW || py < HEAD - 40 || py > G.matH) return null;
    const e = G.E.find(e => px >= G.x[e] && px < G.x[e] + G.cw[e]); if (e == null) return null;
    let r = 0; for (let k = 0; k < G.R; k++) if (py >= G.ry[k] - PAD / 2) r = k;
    return { r, e };
  };

  /* ---------------- drawing */
  function blockSVG(s, k, b, id, cls) {
    const [x, y, w, h] = b, c = s.col[id], st = c ? ` style="fill:${esc(c)}"` : '';
    let g = '';
    if (k <= 1) {                                    // a one or a ten: the front face, and a top and side face DD deep
      const fw = w - DD, fh = h - DD, fy = y + DD, d = DD;
      g = `<rect class="b10-hit" x="${x - 5}" y="${y - 5}" width="${w + 10}" height="${h + 10}"/>`;
      if (d) g += `<path class="b10-b top" d="M${x} ${fy}l${d} ${-d}h${fw}l${-d} ${d}z"${st}/><path class="b10-b side" d="M${x + fw} ${fy}l${d} ${-d}v${fh}l${-d} ${d}z"${st}/>` +
        `<path class="b10-shade t" d="M${x} ${fy}l${d} ${-d}h${fw}l${-d} ${d}z"/><path class="b10-shade s" d="M${x + fw} ${fy}l${d} ${-d}v${fh}l${-d} ${d}z"/>`;
      g += `<rect class="b10-b front" x="${x}" y="${fy}" width="${fw}" height="${fh}" rx="${d ? 1 : 3}"${st}/>`;
      if (k === 1) { let p = ''; for (let j = 1; j < 10; j++) p += `M${x} ${fy + j * 24}h${fw}` + (d ? `l${d} ${-d}` : ''); g += `<path class="b10-gl" d="${p}"/>`; }
    }
    else if (k === 2) { g = `<rect class="b10-b" x="${x}" y="${y}" width="${w}" height="${h}" rx="3"${st}/>`; let d = ''; for (let j = 1; j < 10; j++) d += `M${x + j * 24} ${y}v${h}M${x} ${y + j * 24}h${w}`; g += `<path class="b10-gl" d="${d}"/>`; }
    else {
      const f = 240, dd = 60, fx = x, fy = y + dd;
      g = `<path class="b10-b top" d="M${fx} ${fy}L${fx + dd} ${y}h${f}L${fx + f} ${fy}z"${st}/><path class="b10-b side" d="M${fx + f} ${fy}L${fx + f + dd} ${y}v${f}L${fx + f} ${fy + f}z"${st}/>` +
        `<path class="b10-shade t" d="M${fx} ${fy}L${fx + dd} ${y}h${f}L${fx + f} ${fy}z"/><path class="b10-shade s" d="M${fx + f} ${fy}L${fx + f + dd} ${y}v${f}L${fx + f} ${fy + f}z"/>` +
        `<rect class="b10-b" x="${fx}" y="${fy}" width="${f}" height="${f}"${st}/>`;
      let d = ''; for (let j = 1; j < 10; j++) d += `M${fx + j * 24} ${fy}v${f}M${fx} ${fy + j * 24}h${f}M${fx + j * 24} ${fy}l${dd} ${-dd}M${fx + f} ${fy + j * 24}l${dd} ${-dd}`;
      g += `<path class="b10-gl" d="${d}"/>`;
    }
    return `<g class="b10-p k${clamp(k, 0, 3)}${cls}" data-p="${id}">${g}</g>`;
  }
  function written(s, G, sel) {          // the column method beside the mat, filled in from the blocks
    const E = G.E, x0 = G.colX, y0 = HEAD + 30, cx = i => x0 + 20 + (i + 1) * CW + CW / 2, dn = done(s), dpAt = E.indexOf(0);
    const aD = digitsOf(fmtU(s, s.aU).replace(/,/g, '')), bD = digitsOf(fmtU(s, s.bU).replace(/,/g, ''));
    const dig = (D, e) => D && D.d[e] != null ? D.d[e] : (e > (D ? D.hi : 0) ? '' : 0);
    let g = `<rect class="b10-wc" x="${x0}" y="${HEAD - 26}" width="${G.colW}" height="${Math.min(G.matH - HEAD + 26, 420)}" rx="18"/>` + T(x0 + G.colW / 2, HEAD - 4, 'Written', 22, 't-muted');
    const yC = y0 + 34, yA = y0 + 90, yB = y0 + 150, yL = y0 + 186, yR = y0 + 230;
    let lead = true;
    const ans = exps(s).map(e => { const v = N(s, 0, e); if (lead && !v && e > 0) return ''; lead = false; return v; });
    E.forEach((e, i) => {
      const hi = sel === e ? ' hi' : '';
      g += `<g class="b10-wd${hi}" data-dig="${e}"><rect class="b10-hit" x="${cx(i) - CW / 2 + 2}" y="${y0}" width="${CW - 4}" height="${yR - y0 + 30}"/>`;
      if (s.op === '+' && s.carry[e]) g += T(cx(i), yC, String(s.carry[e]), 26, 'b10-carry');
      if (s.op === '-' && s.wk[e] != null) g += T(cx(i), yC, String(s.wk[e]), 24, 'b10-carry') + `<path class="b10-x" d="M${cx(i) - 14} ${yA + 14}L${cx(i) + 14} ${yA - 16}"/>`;
      g += T(cx(i), yA, String(dig(aD, e)), 40, 't-ink') + T(cx(i), yB, String(dig(bD, e)), 40, 't-ink');
      if (dn[e]) g += T(cx(i), yR, String(ans[i]), 40, 'b10-ans');
      g += '</g>';
    });
    if (dpAt >= 0 && dpAt < E.length - 1) [yA, yB, yR].forEach(y => { g += `<circle class="b10-dot" cx="${cx(dpAt) + CW / 2}" cy="${y + 16}" r="5"/>`; });
    g += T(x0 + 20 + CW / 2, yB, s.op === '+' ? '+' : '−', 40, 't-ink') + `<path class="b10-rule" d="M${x0 + 24} ${yL}H${x0 + G.colW - 14}"/>`;
    return g;
  }
  function render(ctx) {
    const { s } = ctx, G = geo(s), sel = ctx.sel || {}, fresh = new Set(s.fresh || []), selIds = new Set(sel.ids || []);
    let g = `<rect class="b10-mat" x="4" y="4" width="${G.matW - 4}" height="${G.matH - 4}" rx="20" data-mat="1"/>`;
    const lit = ctx.hl != null ? ctx.hl : sel.e;
    G.E.forEach(e => {
      const nm = PL[e][0];
      g += T(G.x[e] + G.cw[e] / 2, HEAD / 2 + 2, nm, W1.fitSize(nm, G.cw[e] - 10, 26), 't-ink');
    });
    for (let r = 0; r < G.R; r++) {
      const y = G.ry[r], h = G.rh[r];
      G.E.forEach(e => {
        const n = N(s, r, e), k = si(s, e), ten = n >= 10 && e < 3 - s.off, hi = lit === e || (sel.cell && sel.cell.r === r && sel.cell.e === e) || (s.cmpE === e && ctx.shown('cmp'));
        g += `<rect class="b10-cell c${clamp(k, 0, 3)}${ten ? ' ten' : ''}${hi ? ' hi' : ''}" data-cell="${r}:${e}" x="${G.x[e] + 4}" y="${y}" width="${G.cw[e] - 8}" height="${h}" rx="14"/>`;
        cell(s, r, e).forEach((id, i) => { g += blockSVG(s, k, blockAt(k, i, G.bx[e], y + 4), id, (fresh.has(id) ? ' new' : '') + (selIds.has(id) ? ' sel' : '')); });
        if (ten) {
          const bx = G.x[e] + G.cw[e] / 2, by = y + h - DIG - 40;
          g += `<g class="b10-xch" data-xch="${r}:${e}"><rect x="${bx - 100}" y="${by - 30}" width="200" height="62" rx="31"/>` + T(bx, by - 9, '10 or more', 17, 'b10-xt') + T(bx, by + 14, 'Exchange ▸', 21, 'b10-xt') + '</g>';
        }
        g += W2.qbox(G.x[e] + G.cw[e] / 2, y + h - DIG / 2 - 4, 84, 58, `d${r}_${e}`, ctx.shown(`d${r}_${e}`), String(n), 34, 'b10-dig');
      });
      if (r === 1) g += T(GUT / 2 + 2, y + G.rh[r] / 2, s.op === '+' ? '+' : s.op === '-' ? '−' : '', 52, 't-ink');
      if (G.R > 1 && r === 0) g += `<path class="b10-sep" d="M${GUT} ${y + h + PAD / 2}H${G.matW - 8}"/>`;
    }
    const i0 = G.E.indexOf(0);
    if (i0 >= 0 && i0 < G.E.length - 1) { const dx = G.x[-1]; g += `<circle class="b10-dot" cx="${dx}" cy="${HEAD / 2 + 2}" r="8"/>`; for (let r = 0; r < G.R; r++) g += `<circle class="b10-dot" cx="${dx}" cy="${G.ry[r] + G.rh[r] - DIG / 2 + 10}" r="9"/>`; }
    if (G.colW) g += written(s, G, lit);
    return { svg: `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Base-ten blocks: ${esc(fmtU(s, rowU(s, 0)))}">${g}</svg>`, G };
  }

  /* ---------------- the tool */
  const def = {
    key: 'base10', title: 'Base-ten blocks', icon: '🧱', place: 'split', kit: 'Place value', headH: 0, winId: 'p-base10', fluid: 'both', ctrlAt: 'side',
    winW: (ctx, AW) => Math.min(AW * 0.72, Math.max(760, geo(ctx.s).W * 0.62 + 80)),
    swatches: [['#f2d39b', 'Wood']].concat(TK.util.COLORS),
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
      const s = ctx.s;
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
      const { s, v } = ctx; s.cmpE = s.op === 'show' && two(s) ? exps(s).find(x => N(s, 0, x) !== N(s, 1, x)) : null;
      fitRoom(ctx);
      const R = render(ctx); v.box.innerHTML = R.svg; size(ctx, R.G.W, R.G.H); s.fresh = [];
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
        inside: rr => { const s = ctx.s, G = geo(s), ids = [];
          for (let r = 0; r < G.R; r++) G.E.forEach(e => cell(s, r, e).forEach((id, i) => { const b = blockAt(si(s, e), i, G.bx[e], G.ry[r] + 4), inn = W1.inRect(rr, b[0] + b[2] / 2, b[1] + b[3] / 2);
            const el = v.box.querySelector(`[data-p="${id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(id); }));
          return ids; },
        good: ids => { const s = ctx.s, by = {}; ids.forEach(i => { const w = where(s, i); if (w) by[w.r + ':' + w.e] = (by[w.r + ':' + w.e] || 0) + 1; }); return Object.values(by).some(n => n >= 10); },
        noRing: el => !!(el.closest && el.closest('[data-q], [data-xch], [data-dig]')),
      });
    },
    // help: screen points of a block / a column
    blockC(ctx, r, e, i) { const s = ctx.s, G = geo(s); if (!G.x[e] && G.x[e] !== 0) return null; const b = blockAt(si(s, e), i, G.bx[e], G.ry[r] + 4); return P2S(ctx, b[0] + b[2] / 2, b[1] + Math.min(b[3], 60) / 2); },
    cellC(ctx, r, e) { const s = ctx.s, G = geo(s); return G.x[e] == null ? null : P2S(ctx, G.x[e] + G.cw[e] / 2, G.ry[r] + G.rh[r] - DIG - 20); },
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
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    base10: ['🧱 Base-ten blocks', c => TK.open('base10', c)],
  });
})();
