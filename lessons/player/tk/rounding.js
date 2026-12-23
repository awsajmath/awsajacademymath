/* Kit tool: rounding (Rounding). Tim, 22 Dec: "a specific rounding tool, like the Show me where it has the mountain plus
   the circling of the number and the underline of the neighbor", with his rule "5 or more, up the score. 4 or less, let it
   rest", the part of the rule that fits this number lit up, a table of any number rounded to every place ("all the numbers
   to the right of the number rounded become 0"), and estimating: round each number, then add (− × ÷ too).
   He picked mockup A, one big picture at a time (/mnt/project-files/rounding-tool). What a problem asks is read in
   rounding_read.js (AwsajRoundRead); the motion is the shared kit, motion.js.
   Set-up keys: { k: 'rounding', n: "6,482", to: 100 | 0.1 | 'tenth', table: true, est: "34 + 44" }; with none of them the
   tool reads the problem on screen, else it opens on 6,482 to the nearest 100 and any number can be typed.
   Show me   one number, 6 steps: circle the place, underline its neighbor, read the rule (the mountain), the circled digit
             goes up or stays (place value chart), the digits on its right become 0, check on the number line.
             several numbers: one row a step.  several places: the table, one row a step.  an estimate: a row for each
             number, then the easy sum.
   Try it    tap the place, tap its neighbor, choose "Let it rest" or "Up the score"; an estimate ends with its total. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, RR = window.AwsajRoundRead; if (!TK || !W1 || !RR) return;
  const { NS, HELPBTN, elC, size, esc, clamp, icon } = TK.util;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // blue = the place and the answer, orange = the neighbor and "up", green = what changed; the kit's plain colours
  const INK = '#1A1614', SOFT = '#6B6158', BL = '#1857b8', OR = '#C25E00', GR = '#1E7A3C', BLF = '#E3EDFB', ORF = '#FFE3C7', GRF = '#D9F2E1', OFF = '#8b837a', LN = '#8d857b', HD = '#F1EEE8';
  const UP = 'up the score', REST = 'let it rest', OPW = { '+': 'add', '−': 'subtract', '×': 'multiply', '÷': 'divide' };
  const SHORT = { 7: 'TM', 6: 'M', 5: 'HTh', 4: 'TTh', 3: 'Th', 2: 'H', 1: 'T', 0: 'O', '-1': 't', '-2': 'h', '-3': 'th', '-4': 'tth' };
  if (!document.getElementById('tk-css-rounding')) {
    const st = document.createElement('style'); st.id = 'tk-css-rounding';
    // the strip over the picture keeps to one row of buttons, so the picture gets the room
    st.textContent = `.wyt[data-tool="rounding"] .wy-mrow { flex-wrap: nowrap; }
.wyt[data-tool="rounding"] .wy-mrow .wy-eqn { flex: 1 1 auto; min-width: 0; font-size: calc(24px * var(--z, 1)); }
.wyt[data-tool="rounding"].dmstack .wy-mrow .wy-eqn { font-size: calc(23px * var(--z, 1)); }
.wyt[data-tool="rounding"].narrow .wy-mrow { flex-wrap: wrap; } .wyt[data-tool="rounding"].narrow .wy-mrow .wy-eqn { flex-basis: 100%; }
.wyt[data-tool="rounding"].narrow .wy-mode button { padding: 6px 10px; }
.wyt[data-tool="rounding"] .rd-t { font-family: Lexend, Andika, var(--ui, sans-serif); pointer-events: none; }
.wyt[data-tool="rounding"] [data-hit] { cursor: pointer; }
.wyt[data-tool="rounding"] .dm-opt { display: none; }
.wyt[data-tool="rounding"] .rd-eq { display: inline-flex; align-items: center; flex-wrap: wrap; gap: 5px 14px; line-height: 1.2; font-weight: 700; font-size: calc(var(--k, 1) * 1em); }
.wyt[data-tool="rounding"] .dm-dots { gap: 3px; } .wyt[data-tool="rounding"] .dm-nav { gap: 6px; } .wyt[data-tool="rounding"] .dm-dots i { width: 7px; height: 7px; }
.wyt[data-tool="rounding"] .rd-tabs { display: inline-flex; border: 2px solid ${BL}; border-radius: 10px; overflow: hidden; }
.wyt[data-tool="rounding"] .rd-tabs button { border: 0; background: #fff; color: ${BL}; font: 700 calc(17px * var(--z, 1))/1 Lexend, Andika, sans-serif; padding: 0 14px; min-height: 36px; cursor: pointer; }
.wyt[data-tool="rounding"] .rd-tabs button[aria-pressed="true"] { background: ${BL}; color: #fff; }
.wyt[data-tool="rounding"] .rd-any { display: inline-flex; align-items: center; gap: 8px; }
.wyt[data-tool="rounding"] .rd-any input { width: 7.2em; min-height: 44px; box-sizing: border-box; border: 3px solid ${BL}; border-radius: 10px; padding: 2px 10px; font: 800 calc(24px * var(--z, 1))/1.1 Lexend, Andika, sans-serif; color: ${BL}; background: #fff; }
.wyt[data-tool="rounding"] .dm-card .rd-w { color: ${GR}; font-weight: 800; } .wyt[data-tool="rounding"] .dm-card .rd-o { color: ${OR}; font-weight: 800; } .wyt[data-tool="rounding"] .dm-card .rd-b { color: ${BL}; font-weight: 800; }`;
    document.head.appendChild(st);
  }

  /* ---------------------------------------------------------------- drawing */
  const f1 = v => +(+v).toFixed(1);
  const tw = (t, fs) => [...String(t)].reduce((a, c) => a + (/[,.]/.test(c) ? 0.3 : c === ' ' ? 0.3 : /[ilI]/.test(c) ? 0.32 : /[mwMW]/.test(c) ? 0.92 : 0.63), 0) * fs;
  const T = (x, y, t, o = {}) => `<text class="rd-t"${o.id ? ` data-id="${o.id}"` : ''} x="${f1(x)}" y="${f1(y)}" text-anchor="${o.a || 'middle'}" font-size="${f1(o.s || 28)}" font-weight="${o.w || 700}" fill="${o.c || INK}">${esc(t)}</text>`;
  const R = (x, y, w, h, o = {}) => `<rect${o.id ? ` data-id="${o.id}"` : ''} x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" rx="${o.r == null ? 10 : o.r}" fill="${o.f || '#fff'}" stroke="${o.c || 'none'}" stroke-width="${o.sw || 0}"${o.x || ''}/>`;
  // the digits of a number as cells: its places from the left, with the comma and the point
  function cells(it, d) {
    d = d || it.dig; const es = Object.keys(d).map(Number).sort((a, b) => b - a), out = [];
    es.forEach((e, i) => { if (e === -1 && i) out.push({ sep: '.' }); out.push({ e, d: d[e] }); if (e > 0 && e % 3 === 0 && i < es.length - 1) out.push({ sep: ',' }); });
    return out;
  }
  const cellW = (c, e) => c.sep ? 0.32 : c.e === e || c.e === e - 1 ? 0.98 : 0.72;
  const numW = (it, fs, d) => (it.pre ? tw(it.pre, 0.6) + 0.1 : 0) * fs + cells(it, d).reduce((a, c) => a + cellW(c, it.e), 0) * fs;
  /* the big number. o: circle, under, zeros (the digits on the right are 0 now), done, dim, id; returns {g, P, W} */
  function number(it, x0, y, fs, o = {}) {
    const d = o.zeros ? it.rd : it.dig, C = cells(it, d), e = it.e, P = {}, id = o.id || 'n'; let x = x0, g = '';
    if (it.pre) { g += T(x, y, it.pre.trim(), { a: 'start', s: fs * 0.6, w: 800, c: SOFT }); x += (tw(it.pre, 0.6) + 0.1) * fs; }
    let dg = '';
    C.forEach(c => {
      const w = cellW(c, e) * fs, m = x + w / 2; x += w; if (c.sep) { P[c.sep] = m; dg += T(m, y, c.sep, { s: fs, w: 800, c: o.zeros && c.sep === '.' && e >= 0 ? OFF : INK }); return; }
      P[c.e] = m; const z = o.zeros && c.e < e, ghost = it.pad && c.e === e && !o.zeros;
      const col = o.zeros ? (c.e >= e && d[c.e] !== it.dig[c.e] ? GR : z ? GR : c.e === e ? GR : INK) : o.tap ? INK : ghost ? OFF : c.e === e && o.circle ? BL : c.e === e - 1 && o.under ? OR : INK;
      if (z) dg += R(m - fs * 0.33, y - fs * 0.83, fs * 0.66, fs * 0.97, { f: GRF, c: GR, sw: 3.5, r: 9, id: `${id}-zb${c.e}` });
      dg += T(m, y, c.d, { s: fs, w: 800, c: col, id: `${id}-d${c.e}` });
    });
    g += dg;
    // a circle drawn from the top, so it draws itself like a pen would
    if (o.circle) { const r = fs * 0.53, cx = P[e], cy = y - fs * 0.36; g += `<path data-id="${id}-c" d="M${f1(cx)},${f1(cy - r)} A${f1(r)},${f1(r)} 0 1 0 ${f1(cx + 0.1)},${f1(cy - r)}" fill="none" stroke="${o.zeros ? GR : BL}" stroke-width="${f1(clamp(fs * 0.065, 4, 6))}" stroke-linecap="round"/>`; }
    if (o.under) g += `<path data-id="${id}-u" d="M${f1(P[e - 1] - fs * 0.32)},${f1(y + fs * 0.17)} H${f1(P[e - 1] + fs * 0.32)}" fill="none" stroke="${OR}" stroke-width="${f1(clamp(fs * 0.09, 5, 8))}" stroke-linecap="round"/>`;
    if (o.tap) Object.keys(d).forEach(k => { g += `<rect data-hit="d" data-e="${k}" x="${f1(P[k] - fs * (+k === e || +k === e - 1 ? 0.49 : 0.36))}" y="${f1(y - fs * 0.95)}" width="${f1(fs * (+k === e || +k === e - 1 ? 0.98 : 0.72))}" height="${f1(fs * 1.25)}" rx="10" fill="transparent" aria-label="${d[k]} ${RR.name(+k, 2)}"/>`; });
    return { g, P, W: x - x0 };
  }
  // the names under the circle and the underline; a long place name puts "neighbor" on its own line
  function labels(it, P, y, o) {
    const s = 24, nm = RR.name(it.e, 2), w = tw(nm, s), nw = tw('neighbor', s), a = Math.max(P[it.e], w / 2 + 6); let g = T(a, y, nm, { s, c: BL, id: 'lp' });
    if (o.under) { const n = P[it.e - 1], clash = a + w / 2 + 10 > n - nw / 2, nx = clash && a + w / 2 + 12 + nw < o.W ? a + w / 2 + 12 + nw / 2 : n; g += T(nx, clash && nx === n ? y + 27 : y, 'neighbor', { s, c: OR, id: 'ln' }); }
    return g;
  }
  // the rule in Tim's words; lit = 'up' | 'rest' | null: only the part that fits this number is coloured in
  function rule(x, y, w, lit, o = {}) {
    const h = o.h || 60, side = o.side, bw = side ? (w - 12) / 2 : w, fit = tw('5 or more, up the score', 1) + 0.4, s = Math.min(o.s || 26, (bw - 26) / fit);
    const row = (xx, yy, id, a, b, c, f) => { const on = lit === id, off = lit && !on;
      return R(xx, yy, bw, h, { f: on ? f : '#fff', c: on ? c : '#D6CDBD', sw: on ? 5 : 2.5, r: 12, id: 'r-' + id }) +
        `<text class="rd-t" x="${f1(xx + 15)}" y="${f1(yy + h / 2 + s * 0.36)}" font-size="${f1(s)}" font-weight="${on ? 800 : 700}" fill="${off ? OFF : INK}"><tspan fill="${off ? OFF : c}" font-weight="800">${a}</tspan> ${b}</text>`; };
    return row(x, y, 'up', '5 or more,', UP, OR, ORF) + (side ? row(x + bw + 12, y, 'rest', '4 or less,', REST, BL, BLF) : row(x, y + h + 10, 'rest', '4 or less,', REST, BL, BLF));
  }
  // an arrowhead that points straight down: its tip at (x, y); the curve that ends in it stops at (x, y - len + 3)
  const headDown = (x, y, w, len, c, id) => `<path data-id="${id}" d="M${f1(x)},${f1(y)} L${f1(x - w / 2)},${f1(y - len)} H${f1(x + w / 2)}Z" fill="${c}" stroke="${c}" stroke-width="2.5" stroke-linejoin="round"/>`;
  // a hop from (a, y) up and over to b: it lands straight down on the line, h high, the head no wider than the hop allows
  function hopTo(a, b, y0, y1, h, sw, id) {
    const w = clamp(Math.abs(b - a) * 0.6, 10, sw * 3.8), len = w * 0.86, e = y1 - len + 3, k = Math.min(y0, e) - h * 1.15;
    return `<path data-id="${id}-hop" d="M${f1(a)},${f1(y0)} C${f1(a)},${f1(k)} ${f1(b)},${f1(k)} ${f1(b)},${f1(e)}" fill="none" stroke="${GR}" stroke-width="${sw}" stroke-linecap="round"/>` + headDown(b, y1, w, len, GR, id + '-tip');
  }
  // the arrow down a side of the mountain, from the ball to the foot: the lowest curve that stays clear of every digit it passes
  function overDigits(x, y, foot, by, s, room, boxes) {
    let best = null;
    for (let o = 26; o <= room; o += 6) for (let lift = 0; lift <= 40; lift += 5) for (const q of [0.7, 0.85, 1, 1.15]) {
      const ex = foot + s * o, c1 = [x + (ex - x) * 0.55, y - lift], c2 = [ex, by - (by - y) * q], e = [ex, by - 24]; let gap = 99;
      for (let i = 0; i <= 40; i++) { const t = i / 40, u = 1 - t, m = j => u * u * u * [x, y][j] + 3 * u * u * t * c1[j] + 3 * u * t * t * c2[j] + t * t * t * e[j], px = m(0), py = m(1);
        boxes.forEach(b => { gap = Math.min(gap, Math.hypot(Math.max(b.x0 - px, 0, px - b.x1), Math.max(b.y0 - py, 0, py - b.y1))); }); }
      const cost = Math.max(0, 11 - gap) * 100 + lift + (o - 26) + Math.abs(q - 0.85) * 20;
      if (!best || cost < best.cost) best = { cost, ex, d: `M${f1(x)},${f1(y)} C${f1(c1[0])},${f1(c1[1])} ${f1(c2[0])},${f1(c2[1])} ${f1(e[0])},${f1(e[1])}` };
    }
    return best;
  }
  // the mountain: 0 to 4 on the side that rests, 5 to 9 on the side that goes up; d = the neighbor sits on its spot
  function hill(x0, x1, pk, by, d, room) {
    const mx = (x0 + x1) / 2, RX = (x1 - x0) / 2, ay = x => by - (by - pk) * (1 - ((x - mx) / RX) ** 2), at = i => x0 + (x1 - x0) * (i + 0.75) / 10.5, lit = d != null, up = d >= 5, fs = clamp((x1 - x0) / 19, 24, 30);
    const half = (a, b) => { let p = `M${f1(a)},${by}`; for (let i = 0; i <= 30; i++) { const x = a + (b - a) * i / 30; p += ` L${f1(x)},${f1(ay(x))}`; } return p + ` L${f1(b)},${by}Z`; };
    const curve = (a, b) => { let p = ''; for (let i = 0; i <= 40; i++) { const x = a + (b - a) * i / 40; p += (i ? ' L' : 'M') + f1(x) + ',' + f1(ay(x)); } return p; };
    let g = `<path data-id="h-rest" d="${half(x0, mx)}" fill="${lit && !up ? BLF : '#F6F3EC'}"/><path data-id="h-up" d="${half(mx, x1)}" fill="${lit && up ? ORF : '#F6F3EC'}"/>` +
      `<path d="${curve(x0, x1)}" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/><path d="M${f1(x0 - 12)},${by}H${f1(x1 + 12)}" stroke="${INK}" stroke-width="5" stroke-linecap="round"/><path d="M${f1(mx)},${pk}V${by}" stroke="#9AA3AE" stroke-width="3.5" stroke-dasharray="9 7"/>`;
    const boxes = [];
    for (let i = 0; i < 10; i++) { const x = at(i), y = ay(x), s = i < 5 ? -1 : 1, off = lit && (i >= 5) !== up, tx = x + s * Math.min(16, Math.abs(x - mx) / RX * 30);
      if (lit && !off && i !== d) boxes.push({ x0: tx - fs * 0.32, x1: tx + fs * 0.32, y0: y - 14 - fs * 0.74, y1: y - 14 });
      if (i !== d) g += T(tx, y - 14, i, { s: fs, c: off ? OFF : i < 5 ? BL : OR }); }
    const ls = clamp((x1 - x0) / 24, 20, 25);
    g += T(x0 + RX * 0.54, by - 13, REST, { s: ls, w: 800, c: lit && up ? OFF : BL }) + T(mx + RX * 0.46, by - 13, UP, { s: ls, w: 800, c: lit && !up ? OFF : OR });
    if (lit) {
      const x = at(d), y = ay(x), c = up ? OR : BL, sd = up ? 1 : -1, r = fs * 0.86;
      // the way down its own side (the ball rolls along this one), and the arrow that shows it
      g += `<path data-id="h-roll" d="${(() => { let p = ''; const a = x, b = up ? x1 : x0; for (let i = 0; i <= 24; i++) { const q = a + (b - a) * i / 24; p += (i ? ' L' : 'M') + f1(q) + ',' + f1(ay(q) - 12); } return p; })()}" fill="none" stroke="none"/>`;
      const o = overDigits(x + sd * r * 0.5, y - 6 - r - 7, up ? x1 : x0, by, sd, room || 44, boxes);
      g += `<path data-id="h-arr" d="${o.d}" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round"/>` + headDown(o.ex, by - 6, 25, 21, c, 'h-tip');
      g += `<circle data-id="h-ball" cx="${f1(x)}" cy="${f1(y - 6)}" r="${f1(fs * 0.86)}" fill="${c}" stroke="#fff" stroke-width="4"/>` + T(x, y - 6 + fs * 0.38, d, { s: fs + 3, w: 800, c: '#fff', id: 'h-d' });
    }
    return g;
  }
  // place value chart: the number, and the rounded number under it (st 4: the places from the circle up; 5: the zeros too)
  function chart(it, x0, y0, W, st, rowH) {
    const top = it.up && it.carry ? Math.max(it.top, ...Object.keys(it.rd).map(Number)) : it.top, es = []; for (let e = top; e >= it.bot; e--) es.push(e);
    const lab = 118, pt = it.bot < 0 ? 20 : 0, cw = Math.min(132, (W - lab - pt) / es.length), full = es.every(e => tw(RR.name(e, 2), 20) < cw - 8), tot = cw * es.length + pt, x1 = x0 + Math.max(lab, (W - tot) / 2), hh = 38, fs = Math.min(46, rowH * 0.7, cw * 0.95);
    let g = '', x = x1; const y1 = y0 + hh, y2 = y1 + rowH;
    es.forEach(e => {
      if (e === -1) { g += T(x + pt / 2, y1 + rowH / 2 + fs * 0.36, '.', { s: fs, w: 800 }) + (st >= 4 && (it.e < 0 || st >= 5) ? T(x + pt / 2, y2 + rowH / 2 + fs * 0.36, '.', { s: fs, w: 800, c: it.e >= 0 ? OFF : INK }) : ''); x += pt; }
      const z = e < it.e, a = it.dig[e], b = it.rd[e] || 0, on = z ? st >= 5 : st >= 4;
      g += R(x, y0, cw, hh, { f: HD, c: LN, sw: 2.5, r: 0 }) + R(x, y1, cw, rowH, { c: LN, sw: 2.5, r: 0 }) + R(x, y2, cw, rowH, { f: z && on ? GRF : '#fff', c: LN, sw: 2.5, r: 0, id: 'c-b' + e }) + T(x + cw / 2, y0 + 27, full ? RR.name(e, 2).replace(/^./, c => c.toUpperCase()) : SHORT[e], { s: full ? 20 : Math.min(23, cw / 2.05) });
      if (a != null) g += T(x + cw / 2, y1 + rowH / 2 + fs * 0.36, a, { s: fs, w: 800, c: e === it.e ? (it.pad ? OFF : BL) : e === it.e - 1 ? OR : INK, id: 'c-a' + e });
      if (on && !(e > it.e && b === 0 && a == null)) g += T(x + cw / 2, y2 + rowH / 2 + fs * 0.36, b, { s: fs, w: 800, c: z || b !== a || e === it.e ? GR : INK, id: 'c-r' + e });
      x += cw;
    });
    return g + T(x1 - 12, y1 + rowH / 2 + 8, 'start', { s: 22, a: 'end', c: SOFT }) + T(x1 - 12, y2 + rowH / 2 + 8, 'round', { s: 22, a: 'end', c: GR }) + (st >= 5 ? upDown(x1 - 100, y2 + rowH / 2, 36, it, 'ud') : '');
  }
  // the number line from the place below to the place above, halfway marked, the hop to the nearer end
  function line(it, x0, x1, y) {
    const up = it.up, lo = it.lo, hi = it.hi, nx = x0 + (x1 - x0) * it.f, ax = up ? x1 : x0; let g = `<path d="M${x0 - 22},${y}H${x1 + 22}" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`;
    for (let i = 0; i <= 10; i++) { const x = x0 + (x1 - x0) * i / 10, b = i % 5 === 0, land = !it.exact && i === (up ? 10 : 0); g += `<path d="M${f1(x)},${land ? y : y - (b ? 20 : 11)}V${y + (b ? 20 : 11)}" stroke="${INK}" stroke-width="${b ? 5 : 3}"/>`; }
    const s = Math.min(30, (x1 - x0) * 0.36 / tw(hi, 1)), end = (x, t, on) => { const w = tw(t, s) + 26; return (on ? R(x - w / 2, y + 28, w, 48, { c: BL, sw: 4, id: 'l-box' }) : '') + T(x, y + 52 + s * 0.36, t, { s, w: 800, c: on ? BL : INK, id: on ? 'l-ans' : '' }); };
    g += end(x0, lo, !up) + end(x1, hi, up) + T((x0 + x1) / 2, y + 48, it.mid, { s: Math.min(26, s), c: SOFT }) + T((x0 + x1) / 2, y + 76, 'halfway', { s: 22, c: SOFT });
    if (!it.exact) g += hopTo(nx, ax, y - 14, y - 4, clamp(Math.abs(ax - nx) * 0.4, 30, 70), 6, 'l');
    const ls = Math.min(30, s + 2), lw = tw(it.raw, ls), lx = it.exact ? nx : up ? Math.max(nx - lw / 2 - 12, x0 - 30 + lw / 2) : Math.min(nx + lw / 2 + 12, x1 + 30 - lw / 2);
    return g + `<circle data-id="l-dot" cx="${f1(nx)}" cy="${y}" r="15" fill="${OR}" stroke="#fff" stroke-width="3"/>` + T(lx, y - 32, it.raw, { s: ls, w: 800, c: OR, id: 'l-n' });
  }
  const chip = (x, y, w, h, it, s, short) => { const up = it.up, t = it.same ? (short ? 'keep' : 'keep it') : short ? (up ? 'up' : 'rest') : up ? UP : REST; return R(x, y, w, h, { f: it.same ? HD : up ? ORF : BLF, c: it.same ? '#B9AFA2' : up ? OR : BL, sw: 4, r: 13, id: 'chip' }) + T(x + w / 2, y + h / 2 + s * 0.36, t, { s, w: 800, c: it.same ? SOFT : up ? OR : BL }); };
  const arrow = (x, y, c) => `<path d="M${f1(x)},${y}h20" stroke="${c || SOFT}" stroke-width="4.5" stroke-linecap="round"/><path d="M${f1(x + 18)},${y - 9}l13,9l-13,9z" fill="${c || SOFT}"/>`;

  // did the number go up or down when it was rounded (Tim, 23 Dec): a thick arrow beside the rounded number, up in orange,
  // down in blue; none for a number that stays as it is. x, y = its middle, h = its height
  const moved = it => !it.same && !it.exact;
  const upDown = (x, y, h, it, id) => { if (!moved(it)) return ''; const d = it.up ? 1 : -1, a = h / 2, w = h * 0.36, n = h * 0.13, k = y - d * (a - h * 0.42);
    return `<path data-ud="${it.up ? 'up' : 'down'}"${id ? ` data-id="${id}"` : ''} d="M${f1(x)},${f1(y - d * a)} L${f1(x + w)},${f1(k)} H${f1(x + n)} V${f1(y + d * a)} H${f1(x - n)} V${f1(k)} H${f1(x - w)}Z" fill="${it.up ? OR : BL}" stroke="${it.up ? OR : BL}" stroke-width="2" stroke-linejoin="round"/>`; };
  const goes = it => !moved(it) ? 'rounds to' : it.up ? 'rounds up to' : 'rounds down to';

  /* ---------------- the pictures. V = { kind, st, ... } -> { g, W, h }. Three shapes, the one that shows biggest in the
     room wins (render): 'w' wide (772: the number and the rule over the picture), 'n' narrow (520: stacked), 's' short (772:
     the number and the rule on the left, the picture on the right) */
  let DW = 772, LAY = 'w';
  const N = () => LAY === 'n', S = () => LAY === 's';
  // the number with the rule: side by side, or (a narrow room, a long number) the rule under it. Returns the height used
  function head(it, st) {
    const W = S() ? 372 : DW, fsMax = N() ? 100 : 92, w1 = Math.max(numW(it, 1), numW(it, 1, it.rd)), beside = LAY === 'w' && w1 * 74 <= 392, fs = Math.min(fsMax, (beside ? 392 : W - 40) / w1), up = it.up ? 'up' : 'rest';
    const y = fs * 0.98 + 14, x0 = beside ? 16 : (W - w1 * fs) / 2, q = number(it, x0, y, fs, { circle: st >= 1, under: st >= 2 && st < 5, zeros: st >= 5 });
    const ly = y + fs * 0.17 + 34; let g = q.g;
    if (st >= 5) { const zs = Object.keys(it.rd).map(Number).filter(e => e < it.e), a = q.P[Math.max(...zs)], b = q.P[Math.min(...zs)], t = zs.length > 1 ? 'all become 0' : 'becomes 0'; g += T(clamp((a + b) / 2, tw(t, 24) / 2 + 6, (beside ? 400 : W) - tw(t, 24) / 2), ly, t, { s: 24, c: GR, id: 'lz' }); }
    else if (st >= 1) g += labels(it, q.P, ly, { under: st >= 2, W: beside ? 404 : W });
    const lit = st >= 3 ? up : null, long = st >= 2 && st < 5 && tw(RR.name(it.e, 2), 24) > fs * 1.2;
    if (beside) { g += rule(418, Math.max(10, y - fs * 0.36 - 66), W - 418 - 12, lit); return { g, h: ly + (long ? 34 : 10) }; }
    const ry = ly + (long ? 40 : 16);
    if (N() || S()) { const m = S() ? 10 : 24; g += rule(m, ry, W - m * 2, lit, { h: 56, s: 30 }); return { g, h: ry + 56 * 2 + 10 + 10 }; }
    g += rule(12, ry, W - 24, lit, { side: true, h: 56 }); return { g, h: ry + 56 + 8 };
  }
  function picOne(it, st) {
    const W = DW;
    if (st >= 6) {
      // the check: the number, "rounds to", the answer, and the number line under it
      const gs = 27, mid = tw(goes(it), gs) + 34, room = W - 60 - mid, fs = Math.min(76, (N() ? W - 40 : room * 0.54) / numW(it, 1)), as = Math.min(80, (N() ? W - 120 : room * 0.46) / tw(it.ansS, 1)), aw = tw(it.ansS, as) + 36;
      let g, y0; const q0 = numW(it, fs), y = fs + 18;
      if (N()) { const q = number(it, (W - q0) / 2, y, fs, { circle: true, under: true }); g = q.g + T(W / 2, y + 62, goes(it), { s: 28, c: SOFT }) + upDown((W - aw) / 2 - 34, y + 82 + as * 0.62, 56, it, 'ud') + R((W - aw) / 2, y + 82, aw, as * 1.24, { c: BL, sw: 5, r: 16, id: 'a-box' }) + T(W / 2, y + 82 + as * 0.98, it.ansS, { s: as, w: 800, c: BL, id: 'a' }); y0 = y + 82 + as * 1.24 + 128; }
      else { const x = (W - q0 - mid - aw) / 2, q = number(it, x, y, fs, { circle: true, under: true }), ax = x + q0 + mid; g = q.g + upDown(x + q0 + mid / 2, y - fs * 0.36 - 22, 50, it, 'ud') + T(x + q0 + mid / 2, y - fs * 0.36 + (moved(it) ? 32 : 9), goes(it), { s: gs, c: SOFT }) + R(ax, y - fs * 0.36 - as * 0.62, aw, as * 1.24, { c: BL, sw: 5, r: 16, id: 'a-box' }) + T(ax + aw / 2, y - fs * 0.36 + as * 0.36, it.ansS, { s: as, w: 800, c: BL, id: 'a' }); y0 = y + 146; }
      if (S()) { const lw = 344, f2 = Math.min(80, (lw - 30) / numW(it, 1)), a2 = Math.min(72, (lw - 130) / tw(it.ansS, 1)), w2 = tw(it.ansS, a2) + 34, y2 = f2 + 16, q = number(it, (lw - numW(it, f2)) / 2, y2, f2, { circle: true, under: true }), m2 = Math.min(76, tw(it.hi, 26) / 2 + 22);
        return { g: q.g + T(lw / 2, y2 + 56, goes(it), { s: 26, c: SOFT }) + upDown((lw - w2) / 2 - 26, y2 + 74 + a2 * 0.62, 50, it, 'ud') + R((lw - w2) / 2, y2 + 74, w2, a2 * 1.24, { c: BL, sw: 5, r: 16, id: 'a-box' }) + T(lw / 2, y2 + 74 + a2 * 0.98, it.ansS, { s: a2, w: 800, c: BL, id: 'a' }) + line(it, lw + m2 - 6, W - m2 + 8, 138), W, h: Math.max(240, y2 + 78 + a2 * 1.24) }; }
      const m = Math.max(74, tw(it.hi, 30) / 2 + 24); return { g: g + line(it, m, W - m, y0), W, h: y0 + 92 };
    }
    const hd = head(it, st), hh = N() ? 190 : 172;
    if (S()) { const h = Math.max(hd.h, 250), x0 = 392, w = W - x0; return { g: hd.g + (st <= 3 ? hill(x0 + 34, W - 40, h / 2 - 62, h / 2 + 92, st >= 3 ? it.nb : null, 26) : chart(it, x0, h / 2 - 96, w - 6, st, 74)), W, h }; }
    if (st <= 3) { const x0 = N() ? 58 : 110; return { g: hd.g + hill(x0, W - x0, hd.h + 60, hd.h + 60 + hh - 38, st >= 3 ? it.nb : null), W, h: hd.h + 60 + hh - 34 }; }
    return { g: hd.g + chart(it, 6, hd.h + 8, W - 12, st, 66), W, h: hd.h + 8 + 38 + 132 + 6 };
  }
  // several numbers, one row each; on = how many rows are open; target: the ones that land on it are ticked at the end
  function picRows(V) {
    const W = DW, its = V.items, n = its.length, nar = N(), rh = S() ? clamp((V.op ? 150 : 300) / n, 58, 86) : clamp(V.kind === 'est' ? 124 : 440 / n, 76, 124), chW = nar ? 84 : 186, ox = V.op ? 46 : 0, wmax = Math.max(...its.map(it => it.same ? tw(it.raw, 1) : numW(it, 1)));
    // the numbers and what they round to are one size; the answer column takes what it needs
    const aw = Math.max(...its.map(it => tw(it.ansS, 1))), fs = Math.min(rh * 0.62, 72, (W - 14 - ox - chW - (nar ? 88 : 108) - 28) / (wmax + aw)), as = fs, colR = clamp(aw * as + 28, nar ? 120 : 170, 330); let g = '', y = 6;
    its.forEach((it, i) => {
      const cy = y + rh / 2, by = cy + fs * 0.33, on = i < V.on, half = V.half && i === V.on - 1, cur = i === V.on - 1 && !V.end && !V.ask, id = 'n' + i;
      if (cur) g += R(4, y + 2, W - 8, rh - 4, { f: '#FFF9E6', r: 14, id: 'row' });
      if (V.op && i) g += T(28, cy + 17, V.op, { s: 50, w: 800 });
      const x0 = 14 + ox;
      if (it.same) g += T(x0, by, it.raw, { a: 'start', s: fs, w: 800, id: id + '-k' }); else g += number(it, x0, by, fs, { circle: on, under: on, id, tap: V.tap && i === V.tapRow ? true : false }).g;
      const cx = W - colR - 40 - chW - 8, chH = Math.min(60, rh - 10), ty = cy - chH / 2;
      if (on && !half) { g += `<g data-id="${id}-chip">${arrow(cx - 40, cy)}${chip(cx, ty, chW, chH, it, nar ? 26 : 25, nar)}</g><g data-id="${id}-arr">${moved(it) ? upDown(cx + chW + 24, cy, Math.min(50, rh * 0.62), it) : arrow(cx + chW + 6, cy)}</g>`;
        const hit = V.end && V.target != null && it.ansS === V.target; if (hit) g += R(W - colR + 2, y + 6, colR - 8, rh - 12, { c: BL, sw: 5, r: 14, id: 'hit' + i });
        g += T(W - colR / 2, cy + as * 0.36, it.ansS, { s: as, w: 800, c: V.op || (V.target != null && !hit) || (V.steps && !V.end) ? GR : BL, id: id + '-a' }); }
      y += rh; if (!V.op && i < n - 1) g += `<path d="M14,${f1(y)}H${W - 14}" stroke="#E5DED1" stroke-width="2.5"/>`;
    });
    if (V.op) {
      g += `<path d="M20,${y + 4}H${W - 20}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`; y += 12;
      const ex = its.map(it => it.ansS).join(` ${V.op} `), done = V.on > n, s = Math.min(66, (W - 40) / tw(`${ex} = ${V.ansS}`, 1.03));
      if (done) { const sp = 0.3 * s, parts = []; its.forEach((it, i) => { if (i) parts.push([V.op, INK]); parts.push([it.ansS, GR]); }); parts.push(['=', INK]); const tot = parts.reduce((a, p) => a + tw(p[0], s) + sp, 0), aw2 = tw(V.ansS, s) + 28; let x = (W - tot - aw2) / 2; parts.forEach((p, i) => { const w = tw(p[0], s); g += T(x + w / 2, y + 66, p[0], { s, w: 800, c: p[1], id: 's' + i }); x += w + sp; }); const ac = V.steps && !V.end ? GR : BL; g += R(x, y + 66 - s * 0.95, aw2, s * 1.24, { c: ac, sw: 5, r: 14, id: 'a-box' }) + T(x + aw2 / 2, y + 66, V.ansS, { s, w: 800, c: ac, id: 'a' }); y += 96;
        if (V.note) { g += T(W / 2, y + 30, V.note, { s: Math.min(36, (W - 40) / tw(V.note, 1)), w: 700, id: 'note' }); y += 46; } }
      else if (!V.tap) { g += rule(12, y + 6, W - 24, V.on && !V.half && !its[V.on - 1].same ? (its[V.on - 1].up ? 'up' : 'rest') : null, nar ? { h: 50, s: 30 } : { side: true, h: 56 }); y += nar ? 126 : 74; if (V.note) { g += T(W / 2, y + 30, V.note, { s: Math.min(36, (W - 40) / tw(V.note, 1)), w: 700, id: 'note' }); y += 46; } }
      else { if (V.ask) { g += T(W / 2, y + 62, `${ex} = ?`, { s, w: 800 }); y += 88; } else y += 8; }
    } else if (V.rule) { const c = its[V.on - 1]; g += rule(12, y + 12, W - 24, c && !V.half && !V.end ? (c.up ? 'up' : 'rest') : null, nar ? { h: 50, s: 30 } : { side: true, h: 56 }); y += nar ? 130 : 78; }
    return { g, W, h: y + 4 };
  }
  // the check of several numbers: a number line each, the place below at the left end, the place above at the right end, the
  // number on it and the hop to its nearer end (green box); a table names the place of each line
  function picLines(V) {
    const W = DW, its = V.items.filter(it => !it.same), n = its.length, tab = V.of === 'table', rh = clamp(430 / n, 62, 128), lab = its.map(it => RR.placeLabel(it.e, it.pre)), need = (tab ? Math.max(...lab.map(t => tw(t, 1))) : 0) + 2 * Math.max(...its.map(it => Math.max(tw(it.lo, 1), tw(it.hi, 1)))), s = Math.min(clamp(rh * 0.36, 24, 34), (W * 0.62 - 150) / need), ud = 42, half = it => it.pre && /\.\d$/.test(it.mid) ? it.mid + '0' : it.mid, lw = tab ? Math.max(...lab.map(t => tw(t, s))) + 22 : 0;
    const ew = Math.max(...its.map(it => Math.max(tw(it.lo, s), tw(it.hi, s)))) + 24, x0 = 10 + lw + ud + ew + 20, x1 = W - 10 - ew - 20 - ud; let g = '', y = 6;
    its.forEach((it, i) => {
      const cy = y + rh * 0.6, nx = x0 + (x1 - x0) * it.f, ax = it.up ? x1 : x0, tk = clamp(rh * 0.12, 8, 14), id = 'v' + i, bh = s * 1.45;
      if (tab) g += T(10, cy + s * 0.36, lab[i], { a: 'start', s, w: 800, c: BL });
      g += `<path d="M${f1(x0)},${f1(cy)}H${f1(x1)}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`;
      for (let k = 0; k <= 10; k++) { const x = x0 + (x1 - x0) * k / 10, b = k % 5 === 0, land = !it.exact && k === (it.up ? 10 : 0); g += `<path d="M${f1(x)},${f1(land ? cy : cy - (b ? tk : tk * 0.55))}V${f1(cy + (b ? tk : tk * 0.55))}" stroke="${INK}" stroke-width="${b ? 4 : 2.5}"/>`; }
      [[it.lo, x0 - 20 - ew / 2, !it.up], [it.hi, x1 + 20 + ew / 2, it.up]].forEach(([t, x, on]) => { g += (on ? R(x - ew / 2 + 2, cy - bh / 2, ew - 4, bh, { f: GRF, c: GR, sw: 4, r: 10, id: id + '-box' }) : '') + T(x, cy + s * 0.36, t, { s, w: 800, c: on ? GR : INK, id: on ? id + '-a' : '' }); });
      g += upDown(it.up ? W - 22 : lw + 26, cy, Math.min(46, rh * 0.6), it, id + '-ud');
      g += T((x0 + x1) / 2, cy + tk + s * 0.72, n > 4 ? half(it) : `halfway ${half(it)}`, { s: s * 0.76, c: SOFT });
      const dr = clamp(rh * 0.11, 8, 12), w = tw(it.raw, s);
      if (!it.exact) g += hopTo(nx, ax, cy - dr, cy - 3, clamp(Math.abs(ax - nx) * 0.4, rh * 0.16, rh * 0.34), 5, id);
      const lx = it.exact ? nx : it.up ? Math.max(nx - w / 2 - 9, x0 + w / 2 - 14) : Math.min(nx + w / 2 + 9, x1 - w / 2 + 14);
      g += `<circle data-id="${id}-dot" cx="${f1(nx)}" cy="${f1(cy)}" r="${f1(clamp(rh * 0.11, 8, 12))}" fill="${OR}" stroke="#fff" stroke-width="2.5"/>` + T(lx, cy - tk - 4, it.raw, { s, w: 800, c: OR, id: id + '-n' });
      y += rh; if (i < n - 1) g += `<path d="M14,${f1(y)}H${W - 14}" stroke="#E5DED1" stroke-width="2.5"/>`;
    });
    return { g, W, h: y + 4 };
  }
  // several estimates: a, b, c, d: one sum a row
  function picEsts(V) {
    const W = DW, n = V.rows.length, nar = N(), rh = S() ? 66 : clamp((nar ? 520 : 400) / n, 92, 140); let g = '', y = 6;
    V.rows.forEach((r, i) => { const on = i < V.on, q = r.items.map(it => it.raw).join(` ${r.op} `), a = r.items.map(it => it.ansS).join(` ${r.op} `), cy = y + rh / 2, qs = Math.min(44, (nar ? W - 40 : 270) / tw(q, 1)), s = Math.min(46, (nar ? W - 90 : 390) / (tw(`${a} = ${r.ansS}`, 1.08) + 0.62 * r.items.filter(moved).length));
      if (i === V.on - 1) g += R(4, y + 2, W - 8, rh - 4, { f: '#FFF9E6', r: 14, id: 'row' });
      g += nar ? T(20, cy - 10, q, { a: 'start', s: qs, w: 800 }) : T(18, cy + qs * 0.36, q, { a: 'start', s: qs, w: 800 });
      if (on) { const x = nar ? 62 : 350, by = nar ? cy + 40 : cy + s * 0.36, w = tw(a + ' = ', s) + 0.62 * s * r.items.filter(moved).length; let xx = x, m = ''; r.items.forEach((it, j) => { if (j) { m += T(xx + s * 0.6, by, r.op, { s, w: 800, c: GR }); xx += s * 1.2; } if (moved(it)) { m += upDown(xx + s * 0.24, by - s * 0.34, s * 0.8, it); xx += s * 0.62; } m += T(xx, by, it.ansS, { a: 'start', s, w: 800, c: GR }); xx += tw(it.ansS, s); }); m += T(xx + s * 0.6, by, '=', { s, w: 800, c: GR }); g += `<g data-id="n${i}-arr">${arrow(x - 42, by - s * 0.34)}</g>` + `<g data-id="n${i}-m">${m}</g>` + T(x + w + tw(r.ansS, s) / 2 + 12, by, r.ansS, { s, w: 800, c: BL, id: `n${i}-a` }); }
      y += rh; if (i < n - 1) g += `<path d="M14,${f1(y)}H${W - 14}" stroke="#E5DED1" stroke-width="2.5"/>`; });
    return { g, W, h: y + 4 };
  }
  // the table: one number rounded to each place, a row a place; every digit to the right of the circle is a green 0
  function picTable(V) {
    const W = DW - 12, x0 = 6, its = V.items, dec = its[0].bot < 0, nar = N(), top = Math.max(...its.map(i => i.top), ...its.map(i => Math.max(...Object.keys(i.rd).map(Number)))), es = []; for (let e = top; e >= its[0].bot; e--) es.push(e);
    const lab = its.map(i => RR.placeLabel(i.e, i.pre)), ls = dec ? (nar ? 19 : 22) : 27, lw = Math.max(nar ? 112 : 130, ...lab.map(t => tw(t, ls) + 22)), pt = dec ? 14 : 0, wl = Math.max(...its.map(i => tw(i.ansS, 1)), tw(its[0].raw, 0.85)), ww = clamp(wl * 32 + 54, nar ? 136 : 160, W * 0.3), cw = Math.min(112, (W - lw - ww - pt) / es.length), rh = S() ? clamp(250 / (its.length + 1), 42, 60) : clamp((nar ? 470 : 340) / (its.length + 1), 46, 82), fs = Math.min(40, rh * 0.68, cw * 0.86), hh = 38, tot = lw + ww + pt + cw * es.length, X = x0 + (W - tot) / 2;
    const full = es.every(e => tw(RR.name(e, 2), 19) < cw - 6), px = []; let x = X + lw; es.forEach(e => { if (e === -1) { px['.'] = x + pt / 2; x += pt; } px[e] = x + cw / 2; x += cw; }); const xe = x, rid = V.on, ws = Math.min(32, (ww - 50) / wl);
    let y = 6, g = R(X, y, tot, hh, { f: HD, r: 0 }) + T(X + 10, y + 27, 'Round to', { s: 20, a: 'start' }) + T(xe + ww / 2, y + 27, 'We write', { s: 20 }); es.forEach(e => { g += T(px[e], y + 27, full ? RR.name(e, 2).replace(/^./, c => c.toUpperCase()) : SHORT[e], { s: full ? 19 : Math.min(22, cw / 2.4) }); }); y += hh;
    const base = y, mid = () => y + rh / 2;
    g += R(X, y, tot, rh, { r: 0 }) + T(X + 10, mid() + 7, lw < 146 ? 'number' : 'the number', { s: 20, a: 'start', c: SOFT }) + T(xe + 34 + (ww - 34) / 2, mid() + ws * 0.32, its[0].raw, { s: ws * 0.85 }); es.forEach(e => { if (its[0].dig[e] != null && !(its[0].pad && e === its[0].e)) g += T(px[e], mid() + fs * 0.36, its[0].dig[e], { s: fs, w: 800 }); }); if (dec) g += T(px['.'], mid() + fs * 0.36, '.', { s: fs, w: 800 }); y += rh;
    its.forEach((it, i) => { const on = i < V.on, cur = i === rid - 1; g += R(X, y, tot, rh, { f: cur ? '#FFF9E6' : '#fff', r: 0 }) + T(X + 10, mid() + ls * 0.36, lab[i], { s: ls, a: 'start', w: 800, c: on ? BL : OFF });
      if (on && cur && V.half) { es.forEach(e => { const d = it.dig[e]; if (d == null) return; if (e === it.e) { const r = Math.min(rh * 0.44, cw * 0.48); g += `<path data-id="t${i}-c" d="M${f1(px[e])},${f1(mid() - r)} A${f1(r)},${f1(r)} 0 1 0 ${f1(px[e] + 0.1)},${f1(mid() - r)}" fill="#fff" stroke="${BL}" stroke-width="4"/>`; }
        if (e === it.e - 1) g += `<path data-id="t${i}-u" d="M${f1(px[e] - fs * 0.36)},${f1(mid() + fs * 0.48)}h${f1(fs * 0.72)}" stroke="${OR}" stroke-width="5" stroke-linecap="round"/>`; g += T(px[e], mid() + fs * 0.36, d, { s: fs, w: 800, c: e === it.e ? BL : e === it.e - 1 ? OR : INK, id: `t${i}-d${e}` }); }); if (dec) g += T(px['.'], mid() + fs * 0.36, '.', { s: fs, w: 800 }); }
      else if (on) { es.forEach(e => { const z = e < it.e, d = it.rd[e]; if (d == null) return; if (z) g += R(px[e] - cw / 2 + 4, y + 5, cw - 8, rh - 10, { f: GRF, r: 7, id: `t${i}-z${e}` });
        if (e === it.e) { const r = Math.min(rh * 0.44, cw * 0.48); g += `<path data-id="t${i}-c" d="M${f1(px[e])},${f1(mid() - r)} A${f1(r)},${f1(r)} 0 1 0 ${f1(px[e] + 0.1)},${f1(mid() - r)}" fill="#fff" stroke="${BL}" stroke-width="4"/>`; }
        g += T(px[e], mid() + fs * 0.36, d, { s: fs, w: 800, c: z ? GR : e === it.e ? BL : INK, id: `t${i}-d${e}` }); });
      if (dec) g += T(px['.'], mid() + fs * 0.36, '.', { s: fs, w: 800, c: it.e >= 0 ? OFF : INK }); g += upDown(xe + 20, mid(), Math.min(40, rh * 0.62), it, `t${i}-ud`) + T(xe + 34 + (ww - 34) / 2, mid() + ws * 0.36, it.ansS, { s: ws, w: 800, c: V.steps && !V.end ? GR : BL, id: `t${i}-a` }); }
      if (V.tap && !on) g += `<rect data-hit="row" data-i="${i}" x="${f1(X)}" y="${f1(y)}" width="${f1(tot)}" height="${f1(rh)}" fill="transparent" aria-label="Round to ${lab[i]}"/>` + (i === V.on ? T(X + lw + (xe - X - lw) / 2, mid() + 9, 'Tap to round', { s: 25, c: OR }) : '');
      y += rh; });
    for (let k = 0; k <= its.length; k++) g += `<path d="M${f1(X)},${f1(base + k * rh)}H${f1(xe + ww)}" stroke="#c9c0b2" stroke-width="2"/>`;
    [X + lw, xe].forEach(q => { g += `<path d="M${f1(q)},6V${f1(y)}" stroke="${LN}" stroke-width="3"/>`; });
    return { g: g + `<rect x="${f1(X)}" y="6" width="${f1(tot)}" height="${f1(y - 6)}" fill="none" stroke="${LN}" stroke-width="3"/>`, W: DW, h: y + 6 };
  }
  // Try it, one number: tap the place, tap the neighbor, choose
  function picTry(it, st, o) {
    const W = DW, w1 = numW(it, 1), fs = Math.min(N() ? 120 : 130, (W - 40) / w1), y = fs + 22, q = number(it, (W - w1 * fs) / 2, y, fs, { circle: st >= 2, under: st >= 3, tap: st < 3 });
    let g = q.g + (st >= 2 ? labels(it, q.P, y + fs * 0.17 + 34, { under: st >= 3, W }) : ''); const yb = y + fs * 0.17 + (st >= 3 && tw(RR.name(it.e, 2), 24) > fs * 1.2 ? 80 : 58), bw = (W - 72) / 2;
    if (st === 3) { const b = (x, k, t, s, c, f) => R(x, yb, bw, 122, { f, c, sw: 5, r: 20 }) + T(x + bw / 2, yb + 56, t, { s: Math.min(36, (bw - 30) / tw(t, 1)), w: 800, c }) + T(x + bw / 2, yb + 98, s, { s: 27 }) + `<rect data-hit="pick" data-v="${k}" x="${x}" y="${yb}" width="${bw}" height="122" rx="20" fill="transparent" aria-label="${t}, ${s}"/>`;
      g += b(24, 'rest', 'Let it rest', '4 or less', BL, BLF) + b(48 + bw, 'up', 'Up the score', '5 or more', OR, ORF); }
    else g += T(W / 2, yb + 46, st === 1 ? `Tap the ${RR.name(it.e, 2)} digit.` : 'Tap its neighbor on the right.', { s: Math.min(32, (W - 40) / tw('Tap its neighbor on the right.', 1)), c: st === 1 ? BL : OR });
    return { g, W, h: yb + 128 };
  }
  function draw1(V) {
    return V.kind === 'one' ? picOne(V.it, V.st) : V.kind === 'table' ? picTable(V) : V.kind === 'ests' ? picEsts(V) : V.kind === 'lines' ? picLines(V) : V.kind === 'try' ? picTry(V.it, V.st, V) : picRows(V);
  }
  const ariaOf = V => V.kind === 'one' || V.kind === 'try' ? `${V.it.raw}, rounding to the nearest ${RR.placeLabel(V.it.e, V.it.pre)}` : V.kind === 'table' ? `${V.items[0].raw} rounded to each place` : V.kind === 'lines' ? 'Each number on a number line, going to its nearer end' : 'Rounding, one number at a time';
  // the shape that shows biggest, drawn in the middle of its room
  function render(V, rm) {
    const room = rm.w > 40 && rm.h > 40, lays = room && V.kind !== 'lines' ? ['w', 'n', 's'] : ['w']; let p = null, best = -1;
    // one number: steps 1 to 5 keep one shape (judged on the tallest of them), so nothing jumps between the steps
    const judge = V.kind === 'one' && V.st < 6 ? [2, 3, 5].map(st => Object.assign({}, V, { st })) : [V], pick = l => { LAY = l; DW = l === 'n' ? 520 : 772; };
    let at = 'w'; if (room) lays.forEach(l => { pick(l); const z = Math.min(...judge.map(v => { const q = draw1(v); return Math.min(rm.w / q.W, rm.h / (q.h + 8)); })) * (l === 's' ? 0.96 : 1); if (z > best + 0.005) { best = z; at = l; } });
    pick(at); p = draw1(V);
    const H0 = p.h + 8, H = Math.max(H0, room ? Math.min(p.W * rm.h / rm.w, H0 * 1.5) : H0), dy = (H - H0) / 2 + 4;
    return { W: p.W, H, svg: `<svg viewBox="0 0 ${p.W} ${f1(H)}" xmlns="${NS}" role="img" aria-label="${esc(ariaOf(V))}"><g transform="translate(0 ${f1(dy)})">${p.g}</g></svg>` };
  }

  /* ---------------- the moves of each step (motion.js): the picture is already the end picture */
  function animate(ctx, V, prev) {
    const svg = ctx.svg && ctx.svg(), M = window.AwsajMotion; if (!svg || !M || RMQ()) return null;
    const $ = id => svg.querySelector(`[data-id="${id}"]`), $$ = ids => ids.map($).filter(Boolean), q = M.seq(svg);
    if (V.kind === 'one') { const it = V.it, zs = Object.keys(it.rd).map(Number).filter(e => e < it.e).sort((a, b) => b - a), side = it.up ? 'up' : 'rest';
      if (V.st === 1) q.draw($('n-c'), { ms: 800 }).fade($('lp'));
      if (V.st === 2) q.draw($('n-u'), { ms: 550 }).fade($('ln'));
      if (V.st === 3) q.light($$(['r-' + side])).appear($$(['h-ball', 'h-d']), { gap: 0 }).light($('h-' + side), { with: true }).roll($('h-roll'), { r: 13, fill: it.up ? OR : BL, ms: 1000 }).draw($('h-arr')).fade($('h-tip'));
      if (V.st === 4) { const hi = Object.keys(it.rd).map(Number).filter(e => e > it.e).sort((a, b) => b - a), t = $('c-r' + it.e); q.fade($$(hi.filter(e => it.rd[e] === it.dig[e]).map(e => 'c-r' + e))); if (t) { if (it.up) q.swap(t, String(it.dig[it.e])); else q.light($('c-b' + it.e)); } q.appear($$(hi.filter(e => it.rd[e] !== it.dig[e]).reverse().map(e => 'c-r' + e))); }
      if (V.st === 5) { zs.forEach(e => { const t = $('n-d' + e); if (t) { q.fade($('n-zb' + e), { ms: 200 }); q.swap(t, String(it.dig[e] == null ? 0 : it.dig[e]), { with: true }); } if ($('c-r' + e)) q.appear($$(['c-r' + e]), { with: true }); }); q.fade($$(['lz', 'ud'])); }
      if (V.st === 6) { q.fade($$(['l-dot', 'l-n'])); if ($('l-hop')) q.hop($$(['l-hop']), { show: [$$(['l-tip', 'l-box'])], fill: OR }); q.fade($$(['ud', 'a-box', 'a'])); }
    } else if (V.kind === 'table') { const from = prev ? prev.on : 0; for (let i = from; i < V.on; i++) { const it = V.items[i], zs = Object.keys(it.rd).map(Number).filter(e => e < it.e).sort((a, b) => b - a); q.draw($(`t${i}-c`), { ms: 500 }); zs.forEach(e => q.appear($$([`t${i}-z${e}`, `t${i}-d${e}`]), { gap: 0, ms: 240 })); q.fade($$([`t${i}-ud`, `t${i}-a`])); } }
    else if (V.kind === 'ests') { const i = V.on - 1; q.fade($(`n${i}-arr`)).fade($(`n${i}-m`)).appear($(`n${i}-a`)); }
    else { const n = V.items.length, i = V.on - 1;
      if (V.op && V.on > n) { const s = []; for (let k = 0; k <= n * 2; k++) s.push('s' + k); q.appear($$(s), { gap: 180 }).fade($$(['a-box', 'a'])); }
      else if (i >= 0) { const id = 'n' + i, it = V.items[i]; if (!it.same) q.draw($(id + '-c'), { ms: 650 }).draw($(id + '-u'), { ms: 400 }); if (V.op && !it.same) q.light($('r-' + (it.up ? 'up' : 'rest'))); q.fade($(id + '-chip')).fade($(id + '-arr'), { ms: 200 }).appear($(id + '-a')); if (V.target != null && V.end) q.draw($$(V.items.map((x, k) => 'hit' + k))); } }
    const run = q.play(); return { stop: () => run.stop() };
  }

  /* ---------------- the words */
  const B = t => `<span class="rd-b">${esc(t)}</span>`, O = t => `<span class="rd-o">${esc(t)}</span>`, G = t => `<span class="rd-w">${esc(t)}</span>`, A = t => `<span class="eq-a">${esc(t)}</span>`;
  const cap = s => s.replace(/^./, c => c.toUpperCase());
  const ruleOf = it => it.up ? '5 or more' : '4 or less', doOf = it => it.up ? cap(UP) : cap(REST);
  const say1 = it => it.same ? `${esc(it.raw)} is already easy. Keep ${G(it.ansS)}` : `Neighbor ${O(it.nb)}: ${ruleOf(it)}. ${doOf(it)}. ${G(it.ansS)}`;
  const claimSay = (it, c) => { if (c == null) return ''; const same = RR.val(c) === it.val && (it.e >= 0 || String(c).replace(/^\D+/, '') === it.ansS.replace(it.pre, '')); return same ? ` Yes: ${esc(c)} is right.` : ` So ${esc(c)} is not right.`; };
  function stepsOne(it, claim) {
    const nm = e => RR.name(e, 2), z = Object.keys(it.rd).map(Number).filter(e => e < it.e), dec = it.bot < 0, drop = dec && it.full !== it.ansS, V = st => ({ kind: 'one', it, st });
    const s4 = !it.up ? `Let it rest: ${B(it.digit)} ${nm(it.e)} ${it.digit === 1 ? 'stays' : 'stay'} ${G(it.digit)}.`
      : it.carry ? `${B(9)} ${nm(it.e)} go up to 10 ${nm(it.e)}. That is ${G('1 ' + RR.name(it.e + 1, 1))}.` : `${B(it.digit)} ${RR.name(it.e, it.digit)} ${it.digit === 1 ? 'goes' : 'go'} up to ${G(it.digit + 1)} ${RR.name(it.e, it.digit + 1)}.`;
    const why = it.exact ? `${it.raw} is already a multiple. It does not change.` : it.half ? `${it.raw} is exactly halfway. 5 goes up.` : it.up ? `${it.raw} is past halfway. It is nearer ${it.hi} than ${it.lo}.` : `${it.raw} is before halfway. It is nearer ${it.lo} than ${it.hi}.`;
    return [
      { say: it.pad ? `There are no ${nm(it.e)}. Write ${B(0)} and circle it.` : `Circle the ${B(nm(it.e))} digit: ${B(it.digit)}.`, V: V(1) },
      { say: `Underline its neighbor: ${O(it.nb)}. The neighbor decides.`, V: V(2) },
      { say: `${O(it.nb)} is ${it.up ? O('5 or more') : B('4 or less')}. ${doOf(it)}${it.up ? '!' : '.'}`, V: V(3) },
      { say: s4, V: V(4) },
      { say: `${z.length > 1 ? 'Every digit' : 'The digit'} to the ${G('right')} of the ${nm(it.e)} becomes ${G(0)}.${drop ? ` We write ${esc(it.ansS)}.` : ''}`, V: V(5) },
      { say: `${esc(it.raw)} rounds to ${A(it.ansS)}.${claimSay(it, claim)}` + TK.EQ.end(esc(why.replace(/\.$/, '')) + '.', `<b>${it.nb}</b> is ${ruleOf(it)}. ${doOf(it)}. <b>${esc(it.ansS)}</b>.`), V: V(6) }];
  }
  const andList = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  function plan(rd) {
    if (rd.kind === 'one') return stepsOne(rd.items[0], rd.claim);
    if (rd.kind === 'table') {
      // up to 6 taps: a very long number opens its first rows together
      const n = rd.items.length, first = Math.max(1, n - 5), out = []; for (let on = first; on <= n; on++) { const it = rd.items[on - 1], z = Object.keys(it.rd).filter(e => +e < it.e).length, last = on === n;
        out.push({ V: { kind: 'table', items: rd.items, on }, say: `Nearest ${B(RR.placeLabel(it.e, it.pre))}: neighbor ${O(it.nb)}, ${it.up ? UP : REST}. ${last ? `${A(it.ansS)}.` : `${G(it.ansS)}.`}` + (last ? TK.EQ.end(`Every digit to the right of the circle becomes 0.${it.bot < 0 ? ' After the decimal point, we leave those zeros off.' : ''}`, 'To the <b>right</b>, all <b>zeros</b>.') : z > 1 && on === 2 ? ' More zeros on the right.' : '') }); }
      return out;
    }
    if (rd.kind === 'ests') return rd.rows.map((r, i) => ({ V: { kind: 'ests', rows: rd.rows, on: i + 1 }, say: `${esc(r.items.map(x => x.raw).join(` ${r.op} `))} is about ${A(r.ansS)}.` + (i === rd.rows.length - 1 ? TK.EQ.end('Easy numbers give a close answer, fast.', `Round first. Then <b>${OPW[r.op]}</b>.`) : '') }));
    const n = rd.items.length, out = rd.items.map((it, i) => ({ V: { kind: rd.kind, items: rd.items, op: rd.op, ansS: rd.ansS, target: rd.target, on: i + 1 }, say: say1(it) + (it.claim != null ? '.' + claimSay(it, it.claim) : '.') }));
    if (rd.kind === 'est') {
      const q = rd.items.map(x => x.raw).join(` ${rd.op} `), a = rd.items.map(x => x.ansS).join(` ${rd.op} `), ch = rd.items.filter(x => !x.same && !x.exact), ups = ch.filter(x => x.up).length, nums = ch.length > 1 ? 'The rounded numbers are' : 'The rounded number is';
      const why = (rd.op === '+' || rd.op === '×') && ch.length && ups === ch.length ? `${nums} bigger, so the exact answer is less than ${rd.ansS}.` : (rd.op === '+' || rd.op === '×') && ch.length && !ups ? `${nums} smaller, so the exact answer is more than ${rd.ansS}.` : `${andList(rd.items.map(x => x.ansS))} are close to ${andList(rd.items.map(x => x.raw))}.`;
      out.push({ V: { kind: 'est', items: rd.items, op: rd.op, ansS: rd.ansS, on: n + 1, end: true }, say: `Now ${OPW[rd.op]}: ${esc(a)} = ${A(rd.ansS)}.` + (rd.claim != null ? ` Is ${esc(rd.claim)} close to ${esc(rd.ansS)}?` : ` ${esc(q)} is about ${esc(rd.ansS)}.`) + TK.EQ.end(esc(why), `Round first. Then ${OPW[rd.op]}. About <b>${esc(rd.ansS)}</b>.`) });
    } else { const l = out[out.length - 1], hit = rd.target != null ? rd.items.filter(x => x.ansS === rd.target).map(x => x.raw) : [], last = rd.items[n - 1]; l.V.end = rd.target != null;
      l.say = (rd.target != null ? `${say1(last)}. ${A(andList(hit))} ${hit.length > 1 ? 'round' : 'rounds'} to ${esc(rd.target)}.` : l.say) + TK.EQ.end('The neighbor on the right decides, every time.', '<b>5</b> or more, up. <b>4</b> or less, rest.'); }
    return out;
  }
  /* ---------------- the Steps' Write it (Tim, 23 Dec: "for the rounding I also want it to use the rounding tool"): the same
     pictures and rule, one move a step, the question before its answer. steps(rd) -> [{ text, V }]; " || " = the pause between
     the question and the answer. cpa_types.js draws the V whose text is the step's; steps-write holds these words */
  function written(rd) {
    if (!rd) return null; const nm = (e, n) => RR.name(e, n || 2), out = [], check = t => { const w = rd.items.filter(x => !x.same); if (w.length) add(`Check on the number line. ${t}${w.some(x => x.half) ? ' Halfway goes up.' : ''}`, { kind: 'lines', of: rd.kind, items: rd.items }); }, add = (text, V) => out.push({ text, V }), val = it => `${it.up ? 'Up the score' : 'Let it rest'}`;
    const look = it => `${it.nb} is ${it.up ? '5 or more' : '4 or less'}. ${val(it)}`;
    if (rd.kind === 'one') {
      const it = rd.items[0], V = st => ({ kind: 'one', it, st }), zs = Object.keys(it.rd).filter(e => +e < it.e).length, d = it.digit, drop = it.bot < 0 && it.full !== it.ansS;
      add(it.pad ? `There are no ${nm(it.e)}. Write 0 there and circle it.` : `Circle the ${nm(it.e)} digit: ${d}.`, V(1));
      add(`Underline its neighbor: ${it.nb}. The neighbor decides.`, V(2));
      add(`Look at ${it.nb}. Is it 4 or less, or 5 or more? || ${look(it)}.`, V(3));
      add(!it.up ? `The ${nm(it.e)} digit stays the same: ${d}.` : it.carry ? `9 ${nm(it.e)} and 1 more is how many? || 10 ${nm(it.e)}. That is 1 ${nm(it.e + 1, 1)}.` : `${d} ${nm(it.e, d)} and 1 more is how many? || ${d + 1} ${nm(it.e, d + 1)}.`, V(4));
      add(`${zs > 1 ? 'Every digit' : 'The digit'} to the right of the ${nm(it.e)} becomes 0${!drop ? '.' : it.e > 0 ? '. We leave off the zeros after the decimal point.' : zs > 1 ? '. We leave them off.' : ', so we leave it off.'}`, V(5));
      return { steps: out, start: V(0), end: V(6) };
    }
    if (rd.kind === 'table') { const n = rd.items.length, V = (on, half) => ({ kind: 'table', items: rd.items, on, half, steps: true });
      rd.items.forEach((it, i) => { add(it.pad ? `Nearest ${RR.placeLabel(it.e, it.pre)}: there are no ${nm(it.e)}, so circle 0. Its neighbor is ${it.nb}.` : `Nearest ${RR.placeLabel(it.e, it.pre)}: circle the ${nm(it.e)} digit, ${it.digit}. Its neighbor is ${it.nb}.`, V(i + 1, true));
        add(`${look(it)}. The ${Object.keys(it.rd).filter(e => +e < it.e).length > 1 ? 'digits to the right become' : 'digit to the right becomes'} 0: ${it.ansS}.`, V(i + 1)); });
      check(`${rd.items[0].raw} goes to the nearer end each time.`);
      return { steps: out, start: V(0), end: Object.assign(V(n), { end: true }) }; }
    if (rd.kind === 'ests') return null;
    const n = rd.items.length, V = (on, half) => ({ kind: rd.kind, items: rd.items, op: rd.op, ansS: rd.ansS, target: rd.target, on, half, rule: !rd.op, steps: true });
    if (rd.target != null) { rd.items.forEach((it, i) => add(`${it.raw}: look at the digit next to the ${nm(it.e)}. Up the score, or let it rest? || ${look(it)}: ${it.ansS}.`, V(i + 1))); check('Each number goes to its nearer end.'); return { steps: out, start: V(0), end: Object.assign(V(n), { end: true }) }; }
    rd.items.forEach((it, i) => { if (it.same) { add(`${it.raw} is easy to use. Keep it.`, V(i + 1)); return; }
      add(it.pad ? `${it.raw}: there are no ${nm(it.e)}, so circle 0. Its neighbor is ${it.nb}.` : `${it.raw}: circle the ${nm(it.e)} digit, ${it.digit}. Its neighbor is ${it.nb}.`, V(i + 1, true)); add(`${look(it)}. ${it.raw} rounds to ${it.ansS}.`, V(i + 1)); });
    check(rd.items.filter(x => !x.same).length > 1 ? 'Each number goes to its nearer end.' : 'The number goes to its nearer end.');
    if (rd.op) add(`${rd.items.map(x => x.ansS).join(` ${rd.op} `)} = ${rd.ansS}.`, V(n + 1));
    return { steps: out, start: V(0), end: Object.assign(V(rd.op ? n + 1 : n), { end: true }) };
  }
  // a picture of the Steps: the shape that suits the room, the kit's font with it (no tool panel around it)
  // a reading written out by hand (steps-write "rnd" pictures): { kind, it: [[number, place]], target, op }
  function make(r) { const it = r.it.map(([n, e]) => e == null ? RR.keep(n) : RR.item(n, e)); if (it.some(x => !x)) return null;
    if (r.kind !== 'est') return { kind: r.kind, items: it, target: r.target }; return { kind: 'est', op: r.op, items: it, ansS: it[0].pre + RR.show(RR.calc(r.op, it.map(x => x.val))) }; }
  const stepsPic = (V, rm) => render(V, rm || { w: 760, h: 440 }).svg.replace('<svg ', '<svg font-family="Lexend, Andika, sans-serif" ');
  const askOf = rd => { const it = rd.items && rd.items[0]; if (rd.kind === 'one') return `Round ${it.raw} to the nearest ${RR.placeLabel(it.e, it.pre)}`; if (rd.kind === 'table') return `Round ${it.raw} to each place`; if (rd.kind === 'ests') return 'Estimate each one';
    return rd.target != null ? `Which round to ${rd.target}?` : rd.items.every(x => x.e === it.e) ? `Round each to the nearest ${RR.placeLabel(it.e, it.pre)}` : 'Round each number'; };

  /* ---------------- what to round: the class's own number, else the problem's words, else the set-up */
  const estOf = s => { const r = RR.read('Estimate ' + s, ''); return r && r.kind === 'est' ? r : null; };
  const placeOf = v => { if (v == null) return null; const s = String(v).replace(/,/g, ''); const w = { 'whole number': 0, one: 0, ten: 1, hundred: 2, thousand: 3, tenth: -1, hundredth: -2, thousandth: -3 }[s.toLowerCase()]; if (w != null) return w; const l = Math.round(Math.log10(+s) * 1e6) / 1e6; return Number.isInteger(l) ? l : null; };
  function tableOf(raw) { const p = RR.places(raw); return p.length ? { kind: 'table', items: p.map(e => RR.item(raw, e)).filter(Boolean) } : null; }
  function readCfg(s) {
    if (s.est) { const e = estOf(s.est); if (e) return e; }
    if (s.n == null) return null; if (s.e == null) return tableOf(s.n);
    const it = RR.item(s.n, s.e); return it ? { kind: 'one', items: [it] } : null;
  }
  // the problem in this part of the slide. A slide of several problems with none picked is not one problem: its first one
  // that can be rounded is used, never all their numbers together
  const CELLS = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  function readEl(el, want) {
    const one = x => { const w = RR.words(x); return RR.read(w.text, w.answer, w.boxes); };
    // the title and the lesson path slides talk about rounding, they are not a problem
    if (/^(Title|Where|Last|Learn)/i.test(((el.closest && el.closest('section')) || el).dataset.sec || '')) return null;
    const cs = el.tagName === 'SECTION' ? [...el.querySelectorAll(CELLS)] : [];
    if (cs.length < 2) return one(el);
    // (want: the set-up the tool was opened with, from the row of one of these problems)
    const rs = cs.map(one).filter(Boolean), same = r => { const c = cfgOf(r); return want.est ? c.est === want.est : c.n === want.n && !!c.table === (want.e == null); };
    return (want && rs.find(same)) || rs[0] || null;
  }
  function readP(P, S) {
    if (!P) return null;
    try { const el = TK.probEl && TK.probEl(); return el && P.text === TK.textOf(el) ? readEl(el, S) : RR.read(P.text, P.answer || ''); } catch (e) { return null; }
  }
  // a reading as a set-up to open the tool with
  function cfgOf(r) { if (!r) return null;
      if (r.kind === 'est') return { est: r.items.map(x => x.raw).join(` ${r.op} `) }; const it = r.kind === 'ests' ? r.rows[0].items[0] : r.items[0]; if (r.kind === 'ests') return { est: r.rows[0].items.map(x => x.raw).join(` ${r.rows[0].op} `) };
      return r.kind === 'table' ? { n: it.raw, table: true } : { n: it.raw, to: it.e >= 0 ? 10 ** it.e : RR.name(it.e, 1) }; }
  // the set-up for one Best tools row of the guide: the row on top is the problem on screen; the rows under the headings
  // ("Warm-up 1", "Warm-up 2" ...) are the problems of the slide, in order
  function forRow(row) {
    const el = TK.probEl && TK.probEl(); if (!el || !row) return null;
    if (row.classList.contains('gbest-top')) return cfgOf(readEl(el));
    const body = row.closest('#guideBody, #guide'), sec = el.closest('section') || el, cs = [...sec.querySelectorAll(CELLS)], rows = body ? [...body.querySelectorAll('.gbest:not(.gbest-top)')] : [row];
    if (cs.length < 2) return cfgOf(readEl(sec));
    return rows.length === cs.length ? cfgOf(readEl(cs[rows.indexOf(row)])) : null;
  }
  // what is on show for this state: { rd, own }
  function current(ctx) { const s = ctx.s, set = readCfg(s); let rd = s.own ? set : ctx._rdP || set; if (!rd) rd = readCfg({ n: '6,482', e: 2 }); return s.view === 'table' && rd.kind === 'one' ? tableOf(rd.items[0].raw) || rd : rd; }
  const freshTr = () => ({ i: 0, st: 1, done: false, on: 0 });
  const tabs = (v, dm) => `<span class="rd-tabs" role="group" aria-label="Steps or Table"><button type="button" ${dm} data-rv="steps" aria-pressed="${v !== 'table'}">Steps</button><button type="button" ${dm} data-rv="table" aria-pressed="${v === 'table'}">Table</button></span>`;
  const anyBox = n => `<label class="rd-any"><span>Any number:</span><input type="text" inputmode="decimal" autocomplete="off" maxlength="12" aria-label="Any number" value="${esc(n)}"></label>`;

  function demo(ctx, P) {
    const S0 = ctx.start ? JSON.parse(ctx.start) : ctx.s; if (!S0) return null;
    const rdP = readP(P, S0); try { ctx._rdP = rdP; } catch (e) { /* tests */ }
    const view = ctx._rview || 'steps', own = ctx._own; let rd = own ? readCfg({ n: own.n, e: own.e }) : rdP || readCfg(S0); if (!rd) return null;
    const base = rd.kind === 'one' ? rd : null, tb = base ? tableOf(base.items[0].raw) : null, tab = tb && tb.items.length > 1; if (tab && view === 'table') rd = tb;
    const st = plan(rd); if (!st.length || st.some(x => /NaN|undefined/.test(x.say))) return null;
    return {
      kind: rd.kind, rd, steps: st.map((x, i) => ({ say: x.say, run: S => { S.dm = i; }, anim: c => { c._rdRe = { until: performance.now() + 900, i, prev: i ? st[i - 1].V : null }; return animate(c, x.V, i ? st[i - 1].V : null); } })), pics: st.map(x => x.V),
      opt: { on: view === 'table', label: 'Table', set: () => { if (ctx._rnext) { ctx._rview = ctx._rnext; ctx._rnext = null; } } },
      eq: done => { const show = ctx.mode === 'show', fin = done || (!show && !!(ctx.s && ctx.s.tr && ctx.s.tr.done)), v = show ? view : (ctx.s && ctx.s.view) || 'steps', cur = show ? rd : current(ctx);
        const q = cur.kind === 'est' ? cur.items.map(x => x.raw).join(` ${cur.op} `) : '', h = cur.kind === 'est' ? `<span>${q.length > 18 ? '' : 'Estimate: '}${TK.EQ.g(cur.items.map(x => x.raw).join(` ${cur.op} `))} ≈ ${TK.EQ.a(cur.ansS, fin)}</span>` : cur.kind === 'table' && (v === 'table' || !show) && (base || !show) ? anyBox(cur.items[0].raw.replace(/^\D+/, '')) : `<span>${esc(askOf(cur))}</span>`;
        const len = h.replace(/<[^>]+>/g, '').length; return `<span class="rd-eq" style="--k:${(cur.kind === 'est' ? clamp(21 / Math.max(21, len), 0.58, 1) : clamp(24 / Math.max(24, len), 0.8, 1)).toFixed(2)}">${h}${tab ? tabs(v, show ? 'data-dm="opt"' : 'data-try="1"') : ''}</span>`; },
    };
  }

  /* ---------------- Try it */
  function tryPic(ctx) {
    const s = ctx.s, rd = current(ctx), t = s.tr, all = !!s.all;
    if (rd.kind === 'one') return t.done || all ? { kind: 'one', it: rd.items[0], st: 6 } : { kind: 'try', it: rd.items[0], st: t.st };
    if (rd.kind === 'table') return { kind: 'table', items: rd.items, on: all ? rd.items.length : t.on, tap: true };
    if (rd.kind === 'ests') return { kind: 'ests', rows: rd.rows, on: all ? rd.rows.length : t.on };
    // rows: the number being worked on is drawn big, then it joins the list
    const n = rd.items.length; let i = t.i; if (!all && !t.done && i < n) return { kind: 'try', it: rd.items[i], st: t.st, i };
    return { kind: rd.kind, items: rd.items, op: rd.op, ansS: rd.ansS, target: rd.target, on: all || t.done ? n + 1 : n, end: all || t.done || !rd.op, ask: !!rd.op && !all && !t.done, tap: true };
  }
  const skipKept = (rd, t) => { while (rd.items && t.i < rd.items.length && rd.items[t.i].same) t.i++; };
  // three totals to pick from: the answer, and two close wrong ones (a place too big, the next one up)
  function choices(rd) { const a = rd.ans, u = Math.pow(10, Math.max(0, String(a).replace(/0+$/, '').length ? String(a).length - String(a).replace(/0+$/, '').length : 0)), c = [a, a + u, a > u ? a - u : a + 2 * u]; const k = Math.round(a) % 3; return [c[1], c[2]].slice(0, k).concat(a, [c[1], c[2]].slice(k)).filter((v, i, z) => z.indexOf(v) === i); }
  function put(ctx, V, prevAnim) {
    const r = render(V, ctx.room ? ctx.room() : { w: 0, h: 0 });
    if (ctx._rsvg !== r.svg || !ctx.svg()) { ctx.v.box.innerHTML = r.svg; ctx._rsvg = r.svg; if (prevAnim) prevAnim(); }
    ctx.minFs = 0; size(ctx, r.W, r.H);
  }

  const def = {
    key: 'rounding', title: 'Rounding', icon: '⛰️', place: 'tab', kit: 'Number', headH: 0, winId: 'p-rounding', fluid: 'both', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 772),
    demo,
    init(cfg) {
      const own = cfg.n != null && RR.parse(cfg.n) ? RR.parse(cfg.n) : null, n = own ? own.pre + RR.comma(own.w) + (own.d ? '.' + own.d : '') : null, e = cfg.table ? null : placeOf(cfg.to != null ? cfg.to : cfg.place);
      return { n, e: n && e != null && RR.item(n, e) ? e : null, est: typeof cfg.est === 'string' ? cfg.est : null, view: 'steps', own: false, tr: freshTr(), col: {}, rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); if (!s.col) s.col = {}; if (!s.rev) s.rev = {}; },
    read: () => [],
    hasAnswer: () => true,
    controls(ctx) {
      const s = ctx.s, rd = current(ctx), t = s.tr, est = rd.kind === 'est', wait = est && !s.all && (t.i >= rd.items.length || t.done), one = (s.own || !ctx._rdP) && rd.kind === 'one', pl = one ? RR.places(rd.items[0].raw) : [];
      return [
        wait ? { t: 'seg', k: 'pick', label: `${cap(OPW[rd.op])}`, val: t.done ? String(rd.ans) : '', opts: choices(rd).map(v => [String(v), esc(rd.items[0].pre + RR.show(v))]), pick: v => def.choose(ctx, v) } : null,
        one && pl.length > 1 ? { t: 'seg', k: 'to', label: 'Round to', val: String(rd.items[0].e), opts: pl.map(e => [String(e), esc(RR.placeLabel(e, rd.items[0].pre).replace('whole number', 'whole'))]), pick: v => { const raw = rd.items[0].raw; s.own = true; s.n = raw; s.e = +v; s.est = null; s.tr = freshTr(); } } : null,
        { t: 'btn', k: 'clr', label: 'Clear: start Try it again', ic: 'trash', opt: true, dis: t.st === 1 && !t.i && !t.on && !t.done, why: 'Nothing to clear yet', run: () => { s.tr = freshTr(); } }].filter(Boolean);
    },
    choose(ctx, v) { const s = ctx.s, rd = current(ctx); if (rd.kind !== 'est' || s.tr.done) return false; if (+v === rd.ans) { s.tr.done = true; ctx.toast(`Yes: about ${rd.ansS}`); return; } ctx.toast(`Look again: ${rd.items.map(x => x.ansS).join(` ${rd.op} `)}`); return false; },
    shows(ctx) { const rd = current(ctx); if (rd.kind === 'ests') return rd.rows.flatMap(r => [r.ansS]); const out = rd.items.map(x => x.raw); if (ctx.s.all || ctx.s.tr.done) out.push(...rd.items.map(x => x.ansS), ...(rd.ansS ? [rd.ansS] : [])); return out; },
    steps: () => [],
    summary: ctx => { const rd = current(ctx), t = ctx.s.tr; return { kind: rd.kind, q: (rd.items || []).map(x => [x.raw, x.e, x.ansS]), ans: rd.ansS || null, i: t.i, st: t.st, on: t.on, done: t.done, view: ctx.s.view, demo: ctx.s.dm != null, ink: (ctx.s.ink || []).length }; },
    draw(ctx) {
      const s = ctx.s; if (s.dm != null && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm != null && ctx.dplan && ctx.dplan.pics) { const V = ctx.dplan.pics[s.dm]; if (V) {
        // the room changed while the step was moving (a taller card): the moves start again on the new picture
        return put(ctx, V, () => { const re = ctx._rdRe; if (re && re.i === s.dm && performance.now() < re.until && ctx.hop && !ctx._anim && !RMQ()) { try { ctx.hop.stop(); } catch (e) { /* */ } ctx.hop = null; ctx._anim = () => { ctx.hop = animate(ctx, V, re.prev); }; } });
      } }
      const rd = current(ctx); if (rd.items) skipKept(rd, s.tr);
      put(ctx, tryPic(ctx));
    },
    parts: '[data-hit]',
    partLabel: (ctx, el) => el.getAttribute('aria-label') || 'Part',
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, h = el && el.closest && el.closest('[data-hit]'); if (!h || s.dm != null || s.all) return;
      const rd = current(ctx), t = s.tr, k = h.dataset.hit, V = tryPic(ctx); if (t.done && rd.kind !== 'table') return;
      const go = f => { ctx.act(f); const v2 = tryPic(ctx); if (!RMQ() && v2.kind !== 'try') { stop(ctx); ctx._rrun = animate(ctx, v2, V.kind === v2.kind ? V : null); } };
      if (k === 'row') { const i = +h.dataset.i; if (i !== t.on) return ctx.toast('Open the next row first.'); return go(() => { t.on = i + 1; }); }
      const it = V.it; if (!it) return;
      if (k === 'd') { const e = +h.dataset.e;
        if (t.st === 1) return e === it.e ? pen(ctx, () => { t.st = 2; }, 'n-c', 'lp') : ctx.toast(`Look again: find the ${RR.name(it.e, 2)} digit.`);
        if (t.st === 2) return e === it.e - 1 ? pen(ctx, () => { t.st = 3; }, 'n-u', 'ln') : ctx.toast('Look again: the neighbor is just on its right.'); return; }
      if (k === 'pick') { if ((h.dataset.v === 'up') !== it.up) return ctx.toast(`Look again: ${it.nb} is ${ruleOf(it)}.`);
        ctx.toast(`Yes: ${it.nb} is ${ruleOf(it)}. ${it.ansS}`);
        return go(() => { if (rd.kind === 'one') { t.done = true; return; } t.i++; t.st = 1; skipKept(rd, t); if (t.i >= rd.items.length && !rd.op) t.done = true; }); }
    },
    // the set-up for the problem on screen; the words are read again when it loads, so a list or a table keeps all its numbers
    fromScreen() { const el = TK.probEl && TK.probEl(); return el ? cfgOf(readEl(el)) : null; },
    mount(ctx) {
      W1.gestures(ctx, { noRing: () => true, grab: () => null });
      // Steps | Table, and "Any number": in the strip over the picture
      ctx.v.mrow.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-rv]'); if (!b) return; if (b.dataset.dm) { ctx._rnext = b.dataset.rv; return; } if ((ctx.s.view || 'steps') !== b.dataset.rv) ctx.act(() => { ctx.s.view = b.dataset.rv; ctx.s.tr = freshTr(); }); }, true);
      ctx.v.mrow.addEventListener('keydown', e => { if (!e.target.matches || !e.target.matches('.rd-any input')) return; e.stopPropagation(); if (e.key === 'Enter') { e.preventDefault(); e.target.blur(); } });
      ctx.v.mrow.addEventListener('change', e => { if (!e.target.matches || !e.target.matches('.rd-any input')) return; own(ctx, e.target.value); });
    },
    // where the right tap is (tests and help)
    tryTarget(ctx) { const V = tryPic(ctx), $ = q => ctx.v.box.querySelector(q); if (V.kind === 'table') return $(`[data-hit="row"][data-i="${V.on}"]`); if (V.kind !== 'try') return null; return V.st === 3 ? $(`[data-hit="pick"][data-v="${V.it.up ? 'up' : 'rest'}"]`) : $(`[data-hit="d"][data-e="${V.st === 1 ? V.it.e : V.it.e - 1}"]`); },
    help: [
      { demo: 'tap', say: 'Step 1: tap the digit in the place you round to. It gets a circle.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-hit]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Step 2: tap its neighbor on the right. It gets a line under it.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-hit]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Step 3: choose. 5 or more, up the score. 4 or less, let it rest.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-hit]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Table shows any number rounded to every place.', show: ctx => ({ tap: true, pts: [elC(ctx, '.rd-tabs') || elC(ctx, '.wy-svg svg')] }) }],
    tips: ['Ask "Which place do we round to?" before anyone looks at the neighbor.', 'Only the neighbor decides. Look at one digit, not all of them.', 'The circled digit goes up by 1 or stays. It never goes down.', 'Every digit to the right of the circle becomes 0.', 'Estimating: round each number first, then add, subtract, multiply or divide.'],
    coach: [HELPBTN],
    readProblem: readP, plan, current, render, tableOf,
  };
  function stop(ctx) { if (ctx._rrun) { try { ctx._rrun.stop(); } catch (e) { /* */ } ctx._rrun = null; } }
  // a right tap draws its circle or its line
  function pen(ctx, f, id, lab) { ctx.act(f); const svg = ctx.svg(), M = window.AwsajMotion; if (!svg || !M || RMQ()) return; const $ = q => svg.querySelector(`[data-id="${q}"]`); stop(ctx); ctx._rrun = M.seq(svg).draw($(id), { ms: 450 }).fade($(lab)).play(); }
  function own(ctx, v) {
    const p = RR.parse(String(v).trim()); if (!p || p.w.length > 7 || p.d.length > 4 || !RR.places(v).length) { ctx.toast('Type a number up to 9,999,999, like 6,482 or 3.75.'); return ctx.draw(); }
    const n = p.pre + RR.comma(p.w) + (p.d ? '.' + p.d : ''), pl = RR.places(n), e = pl[Math.floor(pl.length / 2)];
    if (ctx.mode === 'show' && ctx.stp) { ctx._own = { n, e }; const b = ctx.v.mrow.querySelector('[data-dm="opt"][data-rv="table"]'); if (b) b.click(); return; }
    ctx.act(() => { const s = ctx.s; s.own = true; s.n = n; s.e = e; s.est = null; s.tr = freshTr(); s.view = 'table'; });
  }
  TK.define(def);
  /* the problem on screen is a rounding or an estimating one that this tool can work through (it read the numbers, and its
     answer is the lesson's answer): the player then offers it as the first best tool (player.js bestParse), with this set-up */
  window.AwsajRounding = { setup: row => { try { const c = row ? forRow(row) : def.fromScreen(); return c ? Object.assign({ k: 'rounding' }, c) : null; } catch (e) { return null; } } };
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    rounding: ['⛰️ Rounding', c => TK.open('rounding', c)],
  });
  window.AwsajRounding = Object.assign(window.AwsajRounding || {}, { read: el => readEl(el), make, written, pic: stepsPic });
})();
