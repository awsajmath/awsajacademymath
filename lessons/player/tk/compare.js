/* Kit tool: compare (Compare with <, > or =). Key and set-up keys as before: { k: 'compare', a, b, towers, answer }.
   a and b may be whole numbers (9, "7,050"), decimals (0.6, "2.47"), fractions ("3/8") and, rarely, "?" (pk: "more than 8").
   Rebuild (tools audit 18 Dec, Tim: "Build it as shown", 21-compare-rebuild-before-after.png, mockups/compare_mock.html #A-#F).
   The look is chosen from the numbers:
     A  whole numbers up to 20      two cube trains (a orange on top, b green under), matched one to one with thin lines; the
                                    bigger train's cubes with no partner ringed blue (dashed), "2 more"
     B  2-digit numbers (to 99)     Tens | Ones: tens rods and ones cubes in each number's colour; the column that decides
                                    boxed blue ("4 tens < 7 tens"), a column that is the same says "same"
     C  3 to 7 digits               a place-value chart (M HTh TTh Th H T O), the digits lined up by place, empty boxes in front
                                    of the shorter number (more digits = greater), the same columns grey ("same"), the column
                                    that decides boxed blue
     D  fractions                   two bars of the same whole, a/b shaded orange, the other green, lined up on the left, a
                                    mark at the end of each shading (same denominator: compare the tops; same numerator: fewer
                                    parts in the whole = bigger parts; else the longer shading)
     E  decimals                    the chart with the points lined up (O . tenths hundredths), a dashed grey zero fills the
                                    shorter one, then compare from the greatest place
   Anything else (a "?", a negative number, a fraction against a whole number) draws the plain look: the two numbers and the
   sign box, no Show me.
   Show me (def.demo, the shared frame's Show me | Try it): 2 or 3 steps on the look's own picture (s.dm), each step gliding in
   from the one before (Web Animations; nothing moves with reduced motion); the equation strip is a (yellow), the sign box
   (blue at the end), b (yellow); the last step has a Why line and a plain Class echo (TK.EQ.end). A plan is offered only when
   it agrees with the problem: the problem's answers (P.ans) are the two numbers (or, for cube trains, the difference) and a
   sign in the set-up's answer is the right one.
   Try it (mockup F), 2 steps on a step card in the picture: 1 tap the column that decides (cube trains: a cube with no
   partner; fractions: the bar that is greater), a wrong tap gets a gentle toast; 2 tap < > = under the picture: the right
   sign goes blue in the box and the sentence shows ("468 is less than 486"). Equal numbers start at step 2. towers: false
   keeps the cube trains off in Try it until the gear's "Show the cube trains" (Show me still uses them). Behind the gear:
   Left / Right − / + (whole numbers), Start Try it again. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { NS, elC, HELPBTN, size, parseNum, esc, clamp } = TK.util;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // Tim's colours: the two numbers orange and green, the answer only blue, a "?" dashed brown
  const C = { o: '#F6B26B', oe: '#C77A1E', g: '#93C47D', ge: '#4E8A35', bl: '#1565C0', bk: '#0D47A1', mut: '#6B6158', same: '#A79C8E', line: '#A99F90', box: '#D6CDBD', hl: '#E3EEFF', q: '#B4530A', ink: '#1A1614', wb: '#C9C2B4' };
  if (!document.getElementById('tk-css-compare')) {
    const st = document.createElement('style'); st.id = 'tk-css-compare';
    st.textContent = `.wyt[data-tool="compare"] [data-ck="sign"] .wy-seg button { font-size: calc(40px * var(--z)); font-weight: 700; min-width: 84px; justify-content: center; color: var(--ink); }
.wyt[data-tool="compare"] [data-ck="sign"] .wy-seg button[aria-pressed="true"] { color: ${C.bl}; }
.wyt .cp-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .cp-t { pointer-events: none; }
.wyt [data-hit] { cursor: pointer; }
.wyt .cp-card { fill: #EEF4FF; } .wyt .cp-cardbar { fill: ${C.bl}; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="compare"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="compare"] .wy-eqn { flex-basis: auto; min-width: 0; }
`;
    document.head.appendChild(st);
  }

  /* ---------------- numbers */
  const str = x => String(x == null ? '' : x).trim().replace(/[−–]/g, '-');
  const val = x => { const v = parseNum(typeof x === 'string' ? x.replace(/,/g, '').replace(/[−–]/g, '-') : x); return Number.isFinite(v) ? v : NaN; };
  const right = s => { const a = val(s.a), b = val(s.b); return !Number.isFinite(a) || !Number.isFinite(b) ? '' : Math.abs(a - b) < 1e-9 ? '=' : a < b ? '<' : '>'; };
  const WORD = { '<': 'is less than', '>': 'is greater than', '=': 'is equal to' };
  const INT = /^\d{1,3}(?:,\d{3})+$|^\d+$/, DEC = /^(?:\d{1,3}(?:,\d{3})+|\d+)\.\d+$/, FR = /^(\d{1,3})\s*\/\s*(\d{1,3})$/;
  const commas = d => d.replace(/^0+(?=\d)/, '').replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  // a number as the class writes it: commas in 4+ digits (3,405), decimals as given (0.58), fractions 3/8
  function show(x) {
    const t = str(x).replace(/\s*\/\s*/, '/');
    if (INT.test(t)) { const d = t.replace(/,/g, ''); return d.length >= 4 ? commas(d) : String(+d); }
    if (DEC.test(t)) { const [i, f] = t.replace(/,/g, '').split('.'); return (i.length >= 4 ? commas(i) : String(+i)) + '.' + f; }
    return t;
  }
  const small = x => { const t = str(x); return INT.test(t) && val(t) <= 20; };
  // which look the two numbers get (null: the plain look)
  function lookOf(a, b) {
    const A = str(a).replace(/\s*\/\s*/, '/'), B = str(b).replace(/\s*\/\s*/, '/');
    if (FR.test(A) && FR.test(B)) { const ok = t => { const m = t.match(FR); return +m[2] >= 1 && +m[2] <= 24 && +m[1] <= +m[2] * 2; }; return ok(A) && ok(B) ? 'D' : null; }
    if (INT.test(A) && INT.test(B)) {
      const x = val(A), y = val(B), n = Math.max(String(x).length, String(y).length);
      if (Math.max(x, y) <= 20) return 'A';
      if (Math.max(x, y) <= 99) return 'B';
      return n <= 7 ? 'C' : null;
    }
    if ((DEC.test(A) || INT.test(A)) && (DEC.test(B) || INT.test(B))) {
      const parts = t => t.replace(/,/g, '').split('.'), [ia, fa = ''] = parts(A), [ib, fb = ''] = parts(B);
      return Math.max(String(+ia).length, String(+ib).length) <= 4 && Math.max(fa.length, fb.length) <= 3 ? 'E' : null;
    }
    return null;
  }
  const IP = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M'];
  const IPW = ['Ones', 'Tens', 'Hundreds', 'Thousands', 'Ten thousands', 'Hundred thousands', 'Millions'];
  const DP = ['tenths', 'hundredths', 'thousandths'];
  // the chart's columns (C, E): from the greatest place; each { h, w (the place's word), a, b, ea / eb (empty: in front of a
  // shorter number), ga / gb (a ghost zero after the point) }; pt: the first column after the point (-1: no point)
  function chartOf(a, b) {
    const sp = t => { const [i, f = ''] = str(t).replace(/,/g, '').split('.'); return [String(+i), f]; };
    const [ia, fa] = sp(a), [ib, fb] = sp(b), ni = Math.max(ia.length, ib.length), nf = Math.max(fa.length, fb.length), cols = [];
    for (let k = ni - 1; k >= 0; k--) {
      const da = ia.length > k ? ia[ia.length - 1 - k] : '', db = ib.length > k ? ib[ib.length - 1 - k] : '';
      cols.push({ h: IP[k], w: IPW[k], a: da, b: db, ea: !da, eb: !db });
    }
    for (let k = 0; k < nf; k++) cols.push({ h: DP[k], w: DP[k], a: fa[k] || '0', b: fb[k] || '0', ga: k >= fa.length, gb: k >= fb.length });
    return { cols, pt: nf ? ni : -1 };
  }
  // the first column that differs (the ghost zeros count as 0, an empty box as nothing); -1: every column is the same
  const firstDiff = cols => cols.findIndex(c => c.a !== c.b);
  const gcd = (x, y) => y ? gcd(y, x % y) : x;
  const FN = Object.assign({}, TK.FJ.NAMES, { 11: ['eleventh', 'elevenths'], 14: ['fourteenth', 'fourteenths'], 15: ['fifteenth', 'fifteenths'], 16: ['sixteenth', 'sixteenths'], 18: ['eighteenth', 'eighteenths'], 20: ['twentieth', 'twentieths'], 24: ['twenty-fourth', 'twenty-fourths'] });
  const fname = (d, n) => { const w = FN[d] || [d + 'th', d + 'ths']; return n === 1 ? w[0] : w[1]; };
  const frOf = t => { const m = str(t).replace(/\s*\/\s*/, '/').match(FR); return m ? { n: +m[1], d: +m[2] } : null; };

  /* ---------------- the pictures. A picture V: { look, a, b, ... } (the step's flags), drawn DW wide and H high. Every
     part has a data-id (the glide from one step to the next); data-o orders the parts that fade in one after another. */
  // the picture's width in drawing units: 1000 in a wide room, less in a narrow side panel (so the words stay big); draw sets it
  let DW = 1000;
  const setDW = rm => { DW = rm && rm.w > 40 ? clamp(Math.round(rm.w * 1.55), 660, 1000) : 1000; };
  const T = (id, x, y, t, fs, fill, o = {}) => `<text${id ? ` data-id="${id}"` : ''}${o.o != null ? ` data-o="${o.o}"` : ''} class="cp-t" x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" text-anchor="${o.a || 'middle'}" dominant-baseline="middle" font-size="${Math.round(fs)}" font-weight="${o.w || 700}" fill="${fill}">${esc(t)}</text>`;
  const R = (id, x, y, w, h, fill, stroke, o = {}) => `<rect${id ? ` data-id="${id}"` : ''}${o.o != null ? ` data-o="${o.o}"` : ''}${o.hit ? ` ${o.hit}` : ''} x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" width="${Math.max(0, w).toFixed(1)}" height="${Math.max(0, h).toFixed(1)}" rx="${o.rx != null ? o.rx : 6}" fill="${fill}" stroke="${stroke}" stroke-width="${o.sw || 3}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}${o.op != null ? ` opacity="${o.op}"` : ''}${o.hit ? '' : ' pointer-events="none"'}/>`;
  const colr = c => c === 'b' ? C.bl : c === 'm' ? C.mut : c === 'o' ? C.oe : c === 'g' ? C.ge : C.ink;
  // a stacked fraction (D's labels)
  const fracT = (id, x, y, f, fs, fill) => `<g data-id="${id}" pointer-events="none">${T('', x, y - fs * 0.62, String(f.n), fs, fill)}<line x1="${x - fs * 0.62}" x2="${x + fs * 0.62}" y1="${y}" y2="${y}" stroke="${fill}" stroke-width="${Math.max(3, fs * 0.08)}" stroke-linecap="round"/>${T('', x, y + fs * 0.66, String(f.d), fs, fill)}</g>`;
  // the words under the picture, in one or two lines
  function noteT(n, cx, y, maxW, fs0) {
    if (!n || !n.t) return '';
    let fs = fs0; const per = t => t.length * fs * 0.54;
    if (per(n.t) <= maxW) return T('note', cx, y, n.t, fs, colr(n.c), { w: n.c === 'b' ? 700 : 500 });
    const ws = n.t.split(' '); let best = null;
    for (let i = 1; i < ws.length; i++) { const l1 = ws.slice(0, i).join(' '), l2 = ws.slice(i).join(' '), m = Math.max(l1.length, l2.length); if (!best || m < best[2]) best = [l1, l2, m]; }
    while (fs > 20 && best[2] * fs * 0.54 > maxW) fs -= 2;
    return `<g data-id="note">${T('', cx, y - fs * 0.62, best[0], fs, colr(n.c), { w: n.c === 'b' ? 700 : 500 })}${T('', cx, y + fs * 0.62, best[1], fs, colr(n.c), { w: n.c === 'b' ? 700 : 500 })}</g>`;
  }
  // A: two cube trains matched one to one
  function drawA(V, bx, hits) {
    const a = val(V.a), b = val(V.b), n = Math.max(a, b, 1), m = Math.min(a, b), LW = 112, labH = clamp(bx.h * 0.14, 32, 46);
    // one line of cubes (a gap after each 5), or past 10 in a narrow room two bands: the first ten of each train, then the rest
    const one = () => { const g5 = Math.floor((n - 1) / 5); return Math.min(84, (bx.w - LW - 30) / (n * 1.12 + g5 * 0.32), (bx.h - 2 * labH) / 3.45); };
    const two = () => Math.min(84, (bx.w - LW - 30) / (10 * 1.12 + 0.32), (bx.h - 2 * labH) / 7.6);
    const band = n > 10 && two() > one() * 1.25, per = band ? 10 : n, q = band ? two() : one(), st = q * 1.12, gp = q * 0.32;
    const g5 = Math.floor((per - 1) / 5), trainW = (per - 1) * st + g5 * gp + q, x0 = bx.x + LW + Math.max(0, (bx.w - LW - 30 - trainW) / 2);
    const gapL = Math.max(q * 1.45, 30), bandH = 2 * q + gapL, bgap = q * 0.9, nb = band ? 2 : 1;
    const blockH = labH + nb * bandH + (nb - 1) * bgap + labH, yb0 = bx.y + Math.max(0, (bx.h - blockH) / 2) + labH;
    const xs = i => x0 + (i % per) * st + Math.floor((i % per) / 5) * gp, yOf = (k, i) => yb0 + Math.floor(i / per) * (bandH + bgap) + (k === 'b' ? q + gapL : 0);
    let g = '';
    const big = a > b ? 'a' : b > a ? 'b' : '', lo = V.left && big;
    if (lo) {      // the cubes with no partner: a dashed blue ring (one a band), "2 more" over (a) or under (b) the last ring
      const d = n - m, rows = [];
      for (let i = m; i < n; i++) { const r = Math.floor(i / per); if (!rows[r]) rows[r] = [i, i]; rows[r][1] = i; }
      let last = null;
      rows.forEach((rg, r) => { if (!rg) return; const yy = yOf(big, rg[0]), xL = xs(rg[0]) - q * 0.16, xR = xs(rg[1]) + q * 1.16;
        g += R('lo' + r, xL, yy - q * 0.16, xR - xL, q * 1.32, '#E3EEFF', C.bl, { sw: 4.5, dash: '11 8', rx: q * 0.22 }); last = [xL, xR, yy]; });
      if (last) g += T('lot', (last[0] + last[1]) / 2, big === 'a' ? last[2] - q * 0.16 - labH * 0.48 : last[2] + q * 1.16 + labH * 0.48, `${d} more`, Math.min(40, Math.max(30, q * 0.5)), C.bl);
    }
    const lx = x0 - LW * 0.55, fs = Math.min(64, Math.max(40, q * 0.8));
    g += T('la', lx, yb0 + q / 2, show(V.a), fs, C.ink) + T('lb', lx, yb0 + q + gapL + q / 2, show(V.b), fs, C.ink);
    if (V.match) for (let i = 0; i < m; i++) g += `<line data-id="m${i}" data-o="${i}" x1="${(xs(i) + q / 2).toFixed(1)}" x2="${(xs(i) + q / 2).toFixed(1)}" y1="${(yOf('a', i) + q + 5).toFixed(1)}" y2="${(yOf('b', i) - 5).toFixed(1)}" stroke="${C.line}" stroke-width="3.5" stroke-linecap="round" pointer-events="none"/>`;
    const cube = (k, i, f, e) => R(`c${k}${i}`, xs(i), yOf(k, i), q, q, f, e, { rx: q * 0.14, sw: 3, o: i, hit: hits ? `data-hit="cube" data-k="${k}" data-i="${i}"` : '' });
    for (let i = 0; i < a; i++) g += cube('a', i, C.o, C.oe);
    for (let i = 0; i < b; i++) g += cube('b', i, C.g, C.ge);
    return { g };
  }
  // B: tens rods and ones cubes in two columns
  function drawB(V, bx, hits) {
    const a = val(V.a), b = val(V.b), R0 = [[Math.floor(a / 10), a % 10, C.o, C.oe], [Math.floor(b / 10), b % 10, C.g, C.ge]];
    const LW = 112, hd = clamp(bx.h * 0.15, 32, 46), un = clamp(bx.h * 0.15, 44, 60), maxT = Math.max(1, R0[0][0], R0[1][0]), maxO = Math.max(1, R0[0][1], R0[1][1]);
    // the ones in rows of 5 (a ten frame's rows), or of 3 when that lets everything draw bigger
    const wOf = (r, per) => { const rw = r * 0.2, rows = Math.ceil(maxO / per), oc = Math.min(r * 0.42, r / (rows * 1.18)); return { rw, oc, per, TW: Math.max(140, maxT * rw * 1.42 - rw * 0.42 + 44), OW: Math.max(140, Math.min(per, maxO) * oc * 1.18 - oc * 0.18 + 44) }; };
    const fitH = per => { let r = Math.min(170, (bx.h - hd - un - 30) / 2.25); while (r > 50 && LW + wOf(r, per).TW + 30 + wOf(r, per).OW > bx.w - 10) r -= 3; return r; };
    const r5 = fitH(5), r3 = fitH(3), rh = r3 > r5 * 1.12 ? r3 : r5;
    const { rw, oc, per, TW, OW } = wOf(rh, r3 > r5 * 1.12 ? 3 : 5), totW = LW + TW + 30 + OW, x0 = bx.x + (bx.w - totW) / 2;
    const tx = x0 + LW, ox = tx + TW + 30, rowH = rh + 28, blockH = hd + 2 * rowH + un, y0 = bx.y + Math.max(0, (bx.h - blockH) / 2);
    const ry = j => y0 + hd + j * rowH + 14;
    let g = '';
    const col = (k, x, w) => {
      const st = V.st && V.st[k];
      if (st === 'win') g += R('hi' + k, x, y0 - 4, w, hd + 2 * rowH + 8, C.hl, C.bl, { sw: 4.5, rx: 16 });
      g += T('h' + k, x + w / 2, y0 + hd / 2, k === 'T' ? 'Tens' : 'Ones', Math.min(26, Math.max(22, hd * 0.62)), st === 'same' ? C.same : C.mut);
      if (st === 'same') g += T('s' + k, x + w / 2, y0 + hd + 2 * rowH + un * 0.4, 'same', Math.min(24, Math.max(19, un * 0.5)), C.same, { w: 600 });
      if (st === 'win' && V.lab) { const fs = Math.min(32, Math.max(24, un * 0.62)); g += T('wl' + k, x + w / 2, y0 + hd + 2 * rowH + 8 + fs * 0.72, V.lab, fs, C.bl); }
      if (hits) g += `<rect data-hit="col" data-c="${k}" x="${x}" y="${y0 - 4}" width="${w}" height="${hd + 2 * rowH + 8}" rx="16" fill="transparent"/>`;
    };
    col('T', tx, TW); col('O', ox, OW);
    R0.forEach(([t, o, f, e], j) => {
      const y = ry(j), dim = k => V.st && V.st[k] === 'same' ? 0.5 : 1;
      g += T('l' + j, x0 + LW * 0.45, y + rh / 2, show(j ? V.b : V.a), Math.min(60, Math.max(44, rh * 0.45)), C.ink);
      const tw = t * rw * 1.42 - rw * 0.42, tx0 = tx + (TW - tw) / 2;
      for (let i = 0; i < t; i++) {
        const x = tx0 + i * rw * 1.42; let seg = '';
        for (let s2 = 1; s2 < 10; s2++) seg += `M${x.toFixed(1)} ${(y + rh * s2 / 10).toFixed(1)}h${rw.toFixed(1)}`;
        g += `<g data-id="t${j}${i}" data-o="${i}" opacity="${dim('T')}" pointer-events="none">${R('', x, y, rw, rh, f, e, { rx: 3, sw: 2.5 })}<path d="${seg}" stroke="${e}" stroke-width="1.5" opacity=".45"/></g>`;
      }
      const rows = Math.ceil(o / per), oy = y + (rh - rows * oc * 1.18 + oc * 0.18) / 2, ow = Math.min(o, per) * oc * 1.18 - oc * 0.18, ox0 = ox + (OW - ow) / 2;
      for (let i = 0; i < o; i++) g += `<g data-id="o${j}${i}" data-o="${t + i}" opacity="${dim('O')}" pointer-events="none">${R('', ox0 + (i % per) * oc * 1.18, oy + Math.floor(i / per) * oc * 1.18, oc, oc, f, e, { rx: oc * 0.14, sw: 2.5 })}</g>`;
    });
    return { g };
  }
  // C / E: the place-value chart (the point between the ones and the tenths)
  function drawC(V, bx, hits) {
    const { cols, pt } = V.ch, n = cols.length, la = show(V.a), lb = show(V.b);
    const LW = clamp(Math.max(la.length, lb.length) * 19 + 34, 104, n >= 6 ? 168 : 230), hd = clamp(bx.h * 0.15, 32, 48), un = clamp(bx.h * 0.13, 26, 50);
    const cw = Math.min(n <= 3 ? 170 : 150, (bx.w - LW - 24) / n), bh = Math.min(118, cw * 0.84, (bx.h - hd - un - 20) / 2.24), gap = bh * 0.24;
    const totW = LW + n * cw, x0 = bx.x + (bx.w - totW) / 2, cx = i => x0 + LW + i * cw, blockH = hd + 2 * bh + gap + un;
    const y0 = bx.y + Math.max(0, (bx.h - blockH) / 2), ry = j => y0 + hd + j * (bh + gap);
    let g = '';
    cols.forEach((c, i) => {
      const st = V.st && V.st[i], x = cx(i);
      if (st === 'win') g += R('w' + i, x + 3, y0 - 6, cw - 6, hd + 2 * bh + gap + 14, C.hl, C.bl, { sw: 4.5, rx: 16 });
      const hw = V.look === 'E' ? c.w : c.h, hfs = Math.min(26, Math.max(21, hd * 0.6), (cw - 10) / Math.max(2, hw.length * 0.56));
      g += T('h' + i, x + cw / 2, y0 + hd / 2 - 2, hw, hfs, st === 'same' ? C.same : st === 'win' ? C.bl : C.mut);
      if (st === 'same') g += T('s' + i, x + cw / 2, y0 + hd + 2 * bh + gap + un * 0.48, 'same', Math.min(22, Math.max(18, un * 0.6), (cw - 8) / 2.5), C.same, { w: 600, o: i });
      if (hits) g += `<rect data-hit="col" data-c="${i}" x="${x + 2}" y="${y0 - 6}" width="${cw - 4}" height="${hd + 2 * bh + gap + 14}" rx="16" fill="transparent"/>`;
    });
    [['a', la, C.oe], ['b', lb, C.ge]].forEach(([k, lab, lc], j) => {
      const y = ry(j);
      g += T('l' + k, x0 + LW - 22, y + bh / 2, lab, Math.min(34, (LW - 30) / Math.max(1, lab.length * 0.6)), lc, { a: 'end' });
      cols.forEach((c, i) => {
        const st = V.st && V.st[i], x = cx(i) + Math.min(12, cw * 0.09), w = cw - 2 * Math.min(12, cw * 0.09), d = c[k], em = c['e' + k], gh = c['g' + k];
        if (em) { g += R(`b${k}${i}`, x, y, w, bh, 'none', '#E2DACB', { sw: 2.5, dash: '7 6', rx: 10 }); return; }
        if (gh && !V.ghost) return;
        const stroke = gh ? C.same : st === 'win' ? C.bl : C.box, fill = gh ? '#FBF9F4' : '#fff', tc = gh || st === 'same' ? C.same : st === 'win' ? C.bk : C.ink;
        g += `<g data-id="b${k}${i}${gh ? 'g' : ''}" data-o="${i}" pointer-events="none">${R('', x, y, w, bh, fill, stroke, { sw: st === 'win' ? 4.5 : 3, dash: gh ? '8 6' : '', rx: 10 })}${T('', x + w / 2, y + bh / 2 + 2, d, bh * 0.62, tc)}</g>`;
      });
      if (pt > 0) g += `<circle data-id="p${k}" cx="${cx(pt).toFixed(1)}" cy="${(y + bh - 9).toFixed(1)}" r="${Math.max(6, bh * 0.07).toFixed(1)}" fill="${C.ink}" pointer-events="none"/>`;
    });
    return { g };
  }
  // D: two bars of the same whole, shaded from the left
  function drawD(V, bx, hits) {
    const fa = frOf(V.a), fb = frOf(V.b), LW = 120, x0 = bx.x + LW, W = bx.w - LW - 40, mk = 34;
    const bh = Math.min(118, (bx.h - mk - 20) / 2.7), gap = bh * 0.62, blockH = mk + 2 * bh + gap + mk, y0 = bx.y + Math.max(0, (bx.h - blockH) / 2) + mk;
    const ry = j => y0 + j * (bh + gap), end = f => x0 + W * Math.min(1, f.n / f.d);
    let g = '';
    [[fa, C.o, C.oe, 'a'], [fb, C.g, C.ge, 'b']].forEach(([f, c, e, k], j) => {
      const y = ry(j), w = W / f.d;
      g += fracT('l' + k, x0 - LW * 0.5, y + bh / 2, f, Math.min(46, bh * 0.42), C.ink);
      for (let i = 0; i < f.d; i++) g += R(`f${k}${i}`, x0 + i * w, y, w, bh, i < f.n ? c : '#fff', i < f.n ? e : C.wb, { rx: 4, o: i });
      if (V.hi === k) g += R('hi' + k, x0 - 5, y - 5, end(f) - x0 + 10, bh + 10, 'none', C.bl, { sw: 5, rx: 8 });
      if (hits) g += `<rect data-hit="bar" data-k="${k}" x="${x0 - 8}" y="${y - 10}" width="${W + 16}" height="${bh + 20}" rx="10" fill="transparent"/>`;
    });
    if (V.marks) {
      const ea = end(fa), eb = end(fb), same = Math.abs(ea - eb) < 0.5, bigK = V.big;
      const ln = (id, x, ya, yb, blue) => `<line data-id="${id}" x1="${x.toFixed(1)}" x2="${x.toFixed(1)}" y1="${ya.toFixed(1)}" y2="${yb.toFixed(1)}" stroke="${blue ? C.bl : C.mut}" stroke-width="${blue ? 5 : 3}"${blue ? '' : ' stroke-dasharray="8 7"'} stroke-linecap="round" pointer-events="none"/>`;
      const top = ry(0) - mk * 0.7, bot = ry(1) + bh + mk * 0.7;
      if (same) g += ln('ka', ea, top, bot, true);
      else { g += ln('ka', ea, top, bot, bigK === 'a'); g += ln('kb', eb, top, bot, bigK === 'b'); }
    }
    return { g };
  }
  // the plain look: the two numbers and the sign box between them
  function drawP(V, bx) {
    const fsOf = t => Math.min(110, (bx.w * 0.34) / Math.max(1, String(t).length * 0.6)), ta = show(V.a) || '?', tb = show(V.b) || '?';
    const fs = Math.min(fsOf(ta), fsOf(tb)), bw = t => Math.max(150, String(t).length * fs * 0.62 + 50), sb = Math.min(150, fs * 1.3), bh = Math.max(sb, fs * 1.5);
    const tot = bw(ta) + sb + bw(tb) + 60, x0 = bx.x + (bx.w - tot) / 2, cy = bx.y + bx.h / 2;
    let g = '';
    const nb = (id, x, t, ans) => {
      const q = t === '?' && !ans, tt = ans || t, w = bw(t);
      return R(id, x, cy - bh / 2, w, bh, '#fff', q ? C.q : ans ? C.bl : C.box, { sw: q ? 4 : 3.5, dash: q ? '10 7' : '', rx: 16 }) + T(id + 't', x + w / 2, cy + 3, tt, fs, q ? C.q : ans ? C.bk : C.ink);
    };
    g += nb('na', x0, ta, V.ansA) + nb('nb', x0 + bw(ta) + sb + 60, tb, V.ansB);
    const sx = x0 + bw(ta) + 30, sg = V.sign, gv = V.given;
    g += gv ? T('sbt', sx + sb / 2, cy + 4, sg, sb * 0.7, C.ink) : R('sb', sx, cy - sb / 2, sb, sb, '#fff', sg ? C.bl : C.q, { sw: 4, dash: sg ? '' : '10 7', rx: 16 }) + T('sbt', sx + sb / 2, cy + 4, sg || '?', sb * 0.66, sg ? C.bk : C.q);
    return { g };
  }
  const DRAW = { A: drawA, B: drawB, C: drawC, E: drawC, D: drawD, P: drawP, L: (V, bx) => drawL(V, bx) };
  function renderDemo(V, H) {
    // a short room (a side panel in Show me): no words under the picture (the step card says them)
    const nt = V.note && H >= 340 ? V.note : null, bot = nt ? 92 : 14, r = DRAW[V.look](V, { x: 20, y: 12, w: DW - 40, h: H - 12 - bot }, false);
    const g = `<rect class="cp-mat" x="6" y="4" width="${DW - 12}" height="${H - 8}" rx="18"/>` + r.g + noteT(nt, DW / 2, H - 52, DW - 80, 30);
    return { svg: `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="Compare ${esc(show(V.a))} and ${esc(show(V.b))}">${g}</svg>` };
  }
  // one move of the Show me, on the shared motion kit (tk/motion.js): it waits `delay`, then plays
  const mover = (q, base) => (el, kf, o) => { o = Object.assign({ delay: 0 }, base, o); const T = o.delay + o.duration, n = kf.length - 1;
    q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: o.easing }, k, { offset: (o.delay + o.duration * (k.offset != null ? k.offset : i / n)) / T }))), { ms: T, with: true }); };
  // one step to the next: a new part fades in (one after another in data-o order: the match lines left to right, the
  // columns from the greatest place), a part that changed (a column gone grey or boxed blue) fades in again; the blue ring,
  // marks and words come last
  function morph(ctx, V0, V1) {
    const svg = ctx.svg(), H = ctx._dmH; if (!svg || !H || !Element.prototype.animate || RMQ()) return null;
    // the last step's card is taller, so the picture is drawn again for its new room: the glide starts again on it
    const sig = {}; const tmp = document.createElement('div'); tmp.innerHTML = renderDemo(V0, H).svg;
    tmp.querySelectorAll('[data-id]').forEach(el => { sig[el.dataset.id] = el.outerHTML; });
    const mq = window.AwsajMotion.seq(svg), go = mover(mq, { duration: 450, easing: 'cubic-bezier(.3,.7,.25,1)' });
    const late = /^(lo|note|hi|w\d|wl|k[ab])/;
    const per = V1.look === 'A' ? 110 : 170; let last = -1;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (sig[id] === el.outerHTML || late.test(id)) return;
      const o = Math.min(12, +(el.dataset.o || 0)), was = sig[id] != null; last = Math.max(last, o);
      go(el, [{ opacity: was ? 0.35 : 0, transform: was ? 'none' : 'translate(0px,10px)' }, { opacity: el.getAttribute('opacity') || 1, transform: 'none' }], { delay: 120 + o * per, duration: 420 });
    });
    const after = last < 0 ? 100 : 120 + last * per + 420;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (sig[id] === el.outerHTML || !late.test(id)) return;
      go(el, [{ opacity: 0 }, { opacity: el.getAttribute('opacity') || 1 }], { delay: after + (/^(note|lot|wl)/.test(id) ? 250 : 0), duration: 450 });
    });
    return mq.play();
  }
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => morph(ctx, prev, x.D) : null };
  });

  /* ---------------- the plans (Show me) */
  const Oo = x => `<span class="dm-o">${esc(x)}</span>`, Gg = x => `<span class="dm-g">${esc(x)}</span>`, Aa = x => `<span class="dm-a">${esc(x)}</span>`, B = x => `<b>${esc(x)}</b>`;
  const cap = t => t[0].toUpperCase() + t.slice(1);
  const echoOf = (a, b, r) => `${B(show(a))} ${WORD[r]} ${B(show(b))}.`;
  const andL = L => L.length < 3 ? L.join(' and ') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  function planA(a, b) {
    const x = val(a), y = val(b), r = right({ a, b }), m = Math.min(x, y), d = Math.abs(x - y), big = x > y ? a : b, sm = x > y ? b : a;
    const V = { look: 'A', a, b, match: true, left: false, note: { t: 'Match the cubes one to one.', c: 'm' } }, st = [];
    st.push({ say: `Make ${Oo(show(a))} and ${Gg(show(b))} with cubes. Match them one to one.`, D: V });
    const V1 = Object.assign({}, V, { left: true, note: r === '=' ? { t: 'Every cube has a partner.', c: 'b' } : { t: `${show(big)} has ${d} more.`, c: 'b' } });
    st.push({ say: r === '=' ? 'Every cube has a partner. No cubes are left over.' : `${m ? `${m} ${m === 1 ? 'cube matches' : 'cubes match'}. ` : ''}${show(big)} has ${d === 1 ? '1 cube' : d + ' cubes'} left over. ${show(big)} has more.`, D: V1 });
    const V2 = Object.assign({}, V1, { note: { t: `${show(a)} ${WORD[r]} ${show(b)}.`, c: 'b' } });
    st.push({ say: `${show(a)} ${WORD[r]} ${show(b)}: ${show(a)} ${Aa(r)} ${show(b)}.` + TK.EQ.end(r === '=' ? 'Every cube has a partner, so they are equal.' : `Match one to one. ${show(big)} has cubes left over, so ${show(big)} is greater than ${show(sm)}.`, echoOf(a, b, r)), D: V2 });
    return st;
  }
  function planB(a, b) {
    const x = val(a), y = val(b), r = right({ a, b }), ta = Math.floor(x / 10), tb = Math.floor(y / 10), oa = x % 10, ob = y % 10, st = [];
    const pl = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`, rel = (p, q) => p < q ? 'is less than' : 'is greater than', sg = (p, q) => p < q ? '<' : '>';
    const V = { look: 'B', a, b, st: {}, note: { t: 'A rod is 1 ten. A cube is 1 one.', c: 'm' } };
    st.push({ say: `Make ${Oo(show(a))} and ${Gg(show(b))} with tens and ones.`, D: V });
    if (ta !== tb) {
      const V1 = Object.assign({}, V, { st: { T: 'win' }, lab: `${pl(ta, 'ten')} ${sg(ta, tb)} ${pl(tb, 'ten')}`, note: { t: `${show(a)} ${WORD[r]} ${show(b)}.`, c: 'b' } });
      st.push({ say: `Tens first: ${pl(ta, 'ten')} ${rel(ta, tb)} ${pl(tb, 'ten')}. So ${show(a)} ${Aa(r)} ${show(b)}.` + TK.EQ.end('Compare the tens first. More tens is greater.', echoOf(a, b, r)), D: V1 });
      return st;
    }
    const V1 = Object.assign({}, V, { st: { T: 'same' }, note: { t: 'Same tens: look at the ones.', c: 'm' } });
    st.push({ say: `Tens first: ${pl(ta, 'ten')} and ${pl(tb, 'ten')}. The tens are the same.`, D: V1 });
    if (r === '=') {
      const V2 = Object.assign({}, V, { st: { T: 'same', O: 'same' }, note: { t: `${show(a)} ${WORD[r]} ${show(b)}.`, c: 'b' } });
      st.push({ say: `Ones: ${oa} and ${ob}, the same too. So ${show(a)} ${Aa('=')} ${show(b)}.` + TK.EQ.end('Same tens and same ones, so they are equal.', echoOf(a, b, r)), D: V2 });
    } else {
      const V2 = Object.assign({}, V, { st: { T: 'same', O: 'win' }, lab: `${pl(oa, 'one')} ${sg(oa, ob)} ${pl(ob, 'one')}`, note: { t: `${show(a)} ${WORD[r]} ${show(b)}.`, c: 'b' } });
      st.push({ say: `Ones: ${oa} ${rel(oa, ob)} ${ob}. So ${show(a)} ${Aa(r)} ${show(b)}.` + TK.EQ.end('The tens are the same, so the ones decide.', echoOf(a, b, r)), D: V2 });
    }
    return st;
  }
  // C and E: line up, the same columns go grey, the column that decides is boxed blue
  function planC(a, b, look) {
    const ch = chartOf(a, b), cols = ch.cols, r = right({ a, b }), d = firstDiff(cols), st = [], E = look === 'E';
    const ghost = cols.some(c => c.ga || c.gb), word = i => E && i >= ch.pt && ch.pt >= 0 ? cap(cols[i].w) : cols[i].w;
    const V = { look, a, b, ch, st: {}, ghost: true, note: { t: E ? (ghost ? 'Line up the points. A zero fills the empty place.' : 'Line up the points.') : 'Line up the digits by place.', c: 'm' } };
    st.push({ say: E ? `Line up the points.${ghost ? ' A zero fills the empty place.' : ' Start at the greatest place.'}` : `Line up the digits. Start at the greatest place.`, D: V });
    const allSame = i => { const o = {}; for (let k = 0; k < i; k++) o[k] = 'same'; return o; };
    const wy = E ? (ghost ? `Line up the points. A zero at the end does not change a decimal: ${cols.some(c => c.ga) ? show(a) : show(b)} = ${(cols.some(c => c.ga) ? cols.map(c => c.a) : cols.map(c => c.b)).join('').replace(new RegExp(`^(.{${ch.pt}})`), '$1.').replace(/^0+(?=\d)/, '')}.` : 'Line up the points, then compare from the greatest place.') : 'Start at the greatest place. The first digit that is different decides.';
    if (d < 0) {
      const V1 = Object.assign({}, V, { st: allSame(cols.length), note: { t: 'Every digit is the same.', c: 'b' } });
      st.push({ say: `Every place is the same. So ${show(a)} ${Aa('=')} ${show(b)}.` + TK.EQ.end('Every digit is the same, so they are equal.', echoOf(a, b, r)), D: V1 });
      return st;
    }
    // more digits (an empty box in front of the other number): the longer number is greater
    if (cols[d].ea || cols[d].eb) {
      const lg = cols[d].ea ? b : a, sh = cols[d].ea ? a : b, nd = t => str(t).replace(/,/g, '').split('.')[0].replace(/^0+(?=\d)/, '').length;
      const V1 = Object.assign({}, V, { st: { [d]: 'win' }, note: { t: `${show(lg)} has more digits${E ? ' before the point' : ''}.`, c: 'b' } });
      st.push({ say: `${show(lg)} has ${nd(lg)} digits${E ? ' before the point' : ''}. ${show(sh)} has ${nd(sh)}. More digits means greater. So ${show(a)} ${Aa(r)} ${show(b)}.` + TK.EQ.end(E ? 'More digits before the point means a greater number.' : 'More digits means a greater number.', echoOf(a, b, r)), D: V1 });
      return st;
    }
    if (d > 0) {
      const same = cols.slice(0, d).map((c, i) => word(i));
      const sayS = d >= 3 ? `The first ${d} places are the same.` : d === 1 ? `${cap(same[0])}: ${cols[0].a} and ${cols[0].b}, the same.` : same.map(w => `${cap(w)} same.`).join(' ');
      st.push({ say: sayS + ' Look at the next place.', D: Object.assign({}, V, { st: allSame(d), note: { t: 'Same digits: look at the next place.', c: 'm' } }) });
    }
    const da = cols[d].a, db = cols[d].b;
    const V2 = Object.assign({}, V, { st: Object.assign(allSame(d), { [d]: 'win' }), note: { t: `${cap(word(d))}: ${da} ${+da < +db ? '<' : '>'} ${db}. The first digit that is different decides.`, c: 'b' } });
    st.push({ say: `${cap(word(d))}: ${da} ${+da < +db ? 'is less than' : 'is greater than'} ${db}. So ${show(a)} ${Aa(r)} ${show(b)}.` + TK.EQ.end(wy, echoOf(a, b, r)), D: V2 });
    return st;
  }
  function planD(a, b) {
    const fa = frOf(a), fb = frOf(b), r = right({ a, b }), st = [], big = r === '>' ? 'a' : r === '<' ? 'b' : '';
    const V = { look: 'D', a, b, marks: false, note: { t: 'Two bars the same size: the same whole.', c: 'm' } };
    st.push({ say: `Make ${Oo(show(a))} and ${Gg(show(b))} on two bars the same size.`, D: V });
    const bg = big === 'a' ? fa : fb, sm = big === 'a' ? fb : fa, bigT = show(big === 'a' ? a : b);
    let s2, why, note;
    if (!big) {
      s2 = fa.d === fb.d ? `Both have ${fa.n} ${fname(fa.d, fa.n)}. The shading ends at the same place.` : 'The shading ends at the same place.';
      why = 'The shading is the same length, so they are equal.'; note = 'The shading ends at the same place.';
    } else if (fa.d === fb.d) {
      s2 = `Both have ${fa.d} equal parts. ${bg.n} ${bg.n === 1 ? 'part is' : 'parts are'} more than ${sm.n}.`;
      why = 'The parts are the same size, so more parts is greater.'; note = `Same size parts: ${bg.n} parts is more.`;
    } else if (fa.n === fb.n) {
      const w = n => fname(n, 1), ar = x => (/^[aeiou]/.test(x) || /^eight|^eleven/.test(x) ? 'An ' : 'A ') + x;
      s2 = fa.n === 1 ? `Both have 1 part. ${ar(w(bg.d))} is bigger than ${ar(w(sm.d)).toLowerCase()}.` : `Both have ${fa.n} parts. ${cap(fname(bg.d, 2))} are bigger than ${fname(sm.d, 2)}.`;
      why = 'Fewer parts in the whole means bigger parts.'; note = `Same number of parts: ${fname(bg.d, 2)} are bigger.`;
    } else {
      s2 = `Look where the shading ends. The shading of ${bigT} is longer.`;
      why = 'Same whole: the longer shading is greater.'; note = `The shading of ${bigT} is longer.`;
    }
    const V1 = Object.assign({}, V, { marks: true, big, hi: big, note: { t: note, c: 'b' } });
    st.push({ say: s2, D: V1 });
    st.push({ say: `So ${show(a)} ${Aa(r)} ${show(b)}.` + TK.EQ.end(why, echoOf(a, b, r)), D: Object.assign({}, V1, { note: { t: `${show(a)} ${WORD[r]} ${show(b)}.`, c: 'b' } }) });
    return st;
  }
  // the plan agrees with the problem: its answers are the two numbers (the cube trains' difference, a fraction's parts, a
  // whole number's digits, a measure in the other unit: 3 for 3,000 g = 3 kg), or a problem with more parts lists a and b next
  // to each other ("47 ○ 91, 47 ○ 39"), or the answers are the two sides of a number sentence (7 + 22 > 4 + 22 on 29 and 26);
  // and a sign in the set-up's answer is the right one
  const eqv = (p, q) => Math.abs(p - q) < 1e-9;
  // a run of answers as one side: a number, x ± y, or x ± y = z
  const sideOf = L => L.length === 1 ? [L[0]] : L.length === 2 ? [L[0] + L[1], L[0] - L[1]] : L.length === 3 && (eqv(L[0] + L[1], L[2]) || eqv(L[0] - L[1], L[2])) ? [L[2]] : [];
  const sides = (ans, x, y) => { for (let k = 1; k < ans.length; k++) { const A = sideOf(ans.slice(0, k)), B = sideOf(ans.slice(k)); if ((A.some(v => eqv(v, x)) && B.some(v => eqv(v, y))) || (A.some(v => eqv(v, y)) && B.some(v => eqv(v, x)))) return true; } return false; };
  function agrees(S0, P, look) {
    const r = right(S0); if (!r) return false;
    const x = val(S0.a), y = val(S0.b), ok = [x, y];
    if (look === 'A') ok.push(Math.abs(x - y));
    if (look === 'D') { const fa = frOf(S0.a), fb = frOf(S0.b); ok.push(fa.n, fa.d, fb.n, fb.d); }
    if (look === 'A' || look === 'B' || look === 'C') [x, y].forEach(v => { String(v).split('').forEach(d => ok.push(+d)); [10, 100, 1000].forEach(k => { if (v % k === 0 && v >= k) ok.push(v / k); }); });
    const ans = ((P && P.ans) || []).map(Number).filter(Number.isFinite);
    if (ans.length && !ans.every(v => ok.some(o => eqv(o, v))) && !ans.some((v, i) => i < ans.length - 1 && eqv(v, x) && eqv(ans[i + 1], y)) && !(ans.length <= 6 && sides(ans, x, y))) return false;
    const A = S0.answer;
    if (A != null && A !== '') {
      const t = str(A);
      if (/^[<>=]$/.test(t)) return t === r;
      const v = val(t); if (Number.isFinite(v) && !ok.some(o => eqv(o, v))) return false;
    }
    return true;
  }
  /* ---------------- the list look (22 Dec): 2 to 5 rows in columns. Money (riyals | dirhams), calculations (start | add),
     two things needed; the column that decides boxed blue, a row that is out goes grey, a row's place in the order at its end */
  function drawL(V, bx) {
    const n = V.rows.length, nc = V.heads.length, hh = 58, rh = Math.min(118, (bx.h - hh - 10) / n), gap = Math.min(14, rh * 0.12), bh = rh - gap, ord = V.rows.some(r => r.o);
    const fs = Math.min(66, bh * 0.62, ...V.rows.flatMap(r => r.c.map(t => 330 / (String(t).length * 0.62)))), nl = Math.max(...V.rows.map(r => r.n.length)), nfs = Math.min(46, bh * 0.5), nw = Math.max(70, nl * nfs * 0.6 + 26);
    const cw = Math.min(330, (bx.w - nw - (ord ? 110 : 0)) / nc), W = nw + cw * nc + (ord ? 110 : 0), x0 = bx.x + (bx.w - W) / 2, y0 = bx.y + (bx.h - hh - rh * n) / 2, F = [['#FCE5CD', C.oe], ['#DDEFD2', C.ge]]; let g = '';
    V.heads.forEach((h, j) => { g += T('h' + j, x0 + nw + cw * (j + 0.5), y0 + hh / 2, h, Math.min(34, cw / (h.length * 0.6)), V.hc === j ? C.bk : C.mut); });
    V.rows.forEach((r, i) => {
      const y = y0 + hh + rh * i, out = r.st === 'out', win = r.st === 'win';
      g += T('n' + i, x0 + nw - 22, y + bh / 2 + 2, r.n, nfs, out ? C.same : win ? C.bk : C.ink, { a: 'end' });
      r.c.forEach((t, j) => { g += R(`c${i}_${j}`, x0 + nw + cw * j + 4, y, cw - 8, bh, out ? '#F1EDE5' : F[j % 2][0], out ? C.line : F[j % 2][1], { rx: 10, sw: 3, o: i }) + T(`t${i}_${j}`, x0 + nw + cw * (j + 0.5), y + bh / 2 + 3, t, fs, out ? C.same : C.ink, { o: i }); });
      if (r.o) g += T('o' + i, x0 + nw + cw * nc + 56, y + bh / 2 + 2, r.o, 40, C.bk);
      if (win) g += R('hi' + i, x0 + nw - 3, y - 5, cw * nc + 6, bh + 10, 'none', C.bl, { sw: 6, rx: 14 });
    });
    if (V.hc != null) g += R('hic', x0 + nw + cw * V.hc - 1, y0 + 4, cw + 2, hh + rh * n - gap + 6, 'none', C.bl, { sw: 4, rx: 12, dash: '12 8' });
    return { g };
  }
  const LV = (heads, rows, o) => Object.assign({ look: 'L', heads, rows: rows.map(r => Object.assign({}, r)) }, o || {}), tn = v => Number(v).toLocaleString('en-US', { maximumFractionDigits: 6 }), pick = (V, f, o) => LV(V.heads, V.rows.map((r, i) => Object.assign({}, r, f(r, i))), Object.assign({ note: V.note }, o));
  const rowsOK = L => L.length > 1 && L.length < 6;
  const amt = r => `QR ${tn(r.v[0])}${r.v[1] ? ` and ${r.v[1]} dh` : ''}`, plainEq = (q, a) => done => q + TK.EQ.a(done ? a : '', done), Wd = t => `<span class="eq-w">${esc(t)}</span>`;
  // the one amount that is the most (or the least)
  function mostOf(rows, most, who) {
    const V = LV(['riyals', 'dirhams'], rows), s = most ? 1 : -1, best = Math.max(...rows.map(r => r.v[0] * s)) * s, on = rows.filter(r => r.v[0] === best), w = rows.slice().sort((p, q) => s * ((q.v[0] - p.v[0]) || (q.v[1] - p.v[1])))[0]; if (rows.filter(r => r.v[0] === w.v[0] && r.v[1] === w.v[1]).length > 1) return null;
    const few = rows.length === 2, sup = most ? (few ? 'more' : 'the most') : (few ? 'less' : 'the least'), wi = rows.indexOf(w), fin = pick(V, (r, i) => ({ st: i === wi ? 'win' : 'out' }));
    const st = [{ say: `Write each amount: riyals first, then dirhams.`, D: V }];
    if (on.length > 1) { st.push({ say: `Riyals first. ${on.length} amounts have QR ${B(tn(best))}. ${on.length < rows.length ? 'The others are out.' : 'The riyals are the same.'}`, D: pick(V, r => on.includes(r) || r.v[0] === best ? {} : { st: 'out' }, { hc: 0 }) }); st.push({ say: `Now the dirhams: ${on.map(r => r.v[1]).join(' or ')}. ${w.v[1]} is ${on.length === 2 ? (most ? 'more' : 'less') : sup}.`, D: pick(V, r => r.v[0] === best ? {} : { st: 'out' }, { hc: 1 }) }); }
    else st.push({ say: `Riyals first: ${rows.map(r => r.v[0]).join(', ')}. ${B(tn(best))} is ${sup}.`, D: pick(V, () => ({}), { hc: 0 }) });
    const ans = who ? w.n : amt(w); st.push({ say: `${who ? `${Aa(w.n)} has ${sup}` : `${w.n}: ${Aa(amt(w))} is ${few ? (most ? 'greater' : 'less') : most ? 'the greatest' : 'the least'}`}.` + TK.EQ.end('A riyal is worth more than a dirham (QR 1 = 100 dh), so riyals decide first.', `Look at ${B('riyals')} first, then ${B('dirhams')}.`), D: fin });
    return { ans, w, st, eq: plainEq(Wd(who ? `Has ${few ? (most ? 'more' : 'less') : sup}:` : most ? 'Greatest:' : 'Least:'), ans) };
  }
  function orderOf(rows, up) {
    const s = up ? 1 : -1, L = rows.slice().sort((p, q) => s * ((p.v[0] - q.v[0]) || (p.v[1] - q.v[1]))), V = LV(['riyals', 'dirhams'], rows), R0 = [...new Set(L.map(r => r.v[0]))], ties = R0.filter(v => rows.filter(r => r.v[0] === v).length > 1), nth = ['1st', '2nd', '3rd', '4th', '5th'], at = r => L.findIndex(z => z.n === r.n);
    if (L.some((r, i) => i && r.v[0] === L[i - 1].v[0] && r.v[1] === L[i - 1].v[1])) return null; const w = up ? 'smallest' : 'greatest', cm = up ? 'less' : 'more';
    const st = [{ say: `Order from ${w}. Write each amount: riyals, then dirhams.`, D: V }, { say: `Riyals first, ${w} to ${up ? 'greatest' : 'smallest'}: ${R0.map(v => B(tn(v))).join(', ')}.`, D: pick(V, () => ({}), { hc: 0 }) }];
    if (ties.length && ties.length < 3) st.push({ say: `Same riyals? Use the dirhams. ${ties.map(v => { const t = L.filter(r => r.v[0] === v); return `QR ${tn(v)}: ${t.map(r => r.v[1]).join(', then ')}.`; }).join(' ')}`, D: pick(V, () => ({}), { hc: 1 }) });
    const A = L.map(r => r.n); st.push({ say: `In order: ${A.map(Aa).join(' ')}.` + TK.EQ.end(`Riyals are worth more, so they go first. The dirhams decide when the riyals are the same.`, `Same ${B('riyals')}? Look at the ${B('dirhams')}.`), D: pick(V, r => ({ o: nth[at(r)] })) }); void cm;
    return { ans: A.join(', '), L, st, eq: plainEq(Wd('Order:'), A.join(', ')) };
  }
  function calcRows(C) {
    const op = C[0].op, n = C.length; if (n < 2 || n > 4 || C.some(c => c.op !== op || (op === '-' && c.a < c.b))) return null; const pl = op === '+', val2 = c => pl ? c.a + c.b : c.a - c.b, v = C.map(val2), mx = Math.max(...v), wi = v.indexOf(mx), two = n === 2, tie = two && Math.abs(v[0] - v[1]) < 1e-9; if (!tie && v.filter(x => Math.abs(x - mx) < 1e-9).length > 1) return null;
    const rows = C.map((c, i) => ({ n: 'ABCD'[i], c: [tn(c.a), `${pl ? '+' : '−'} ${tn(c.b)}`] })), V = LV(['start', pl ? 'add' : 'take away'], rows), sA = C.every(c => c.a === C[0].a), sB = C.every(c => c.b === C[0].b), T2 = c => `${tn(c.a)} ${pl ? '+' : '−'} ${tn(c.b)}`, w = C[wi], fin = pick(V, (r, i) => tie ? {} : { st: i === wi ? 'win' : 'out', o: '' }); let mid, rl, ec, hc, xt = null;
    if (tie) { if (!(pl && C[0].a === C[1].b)) return null; mid = `Both add ${B(tn(C[0].a))} and ${B(tn(C[0].b))}. Only the order changed.`; rl = 'You can add in any order. The total is the same.'; ec = `${B('Add')} in any order: same total.`; }
    else if (sA) { hc = 1; mid = `${two ? 'Both' : 'All'} start with ${B(tn(w.a))}. ${'ABCD'[wi]} ${pl ? 'adds' : 'takes away'} ${pl ? (two ? 'more' : 'the most') : two ? 'less' : 'the least'}: ${B(tn(w.b))}.`; rl = pl ? 'The start is the same. Add more and the total is greater.' : 'The start is the same. Take away less and more is left.'; ec = pl ? `${B('Add more')}: a greater total.` : `${B('Take away less')}: more is left.`; }
    else if (sB) { hc = 0; mid = `${two ? 'Both' : 'All'} ${pl ? 'add' : 'take away'} ${B(tn(w.b))}. ${'ABCD'[wi]} starts with ${two ? 'more' : 'the most'}: ${B(tn(w.a))}.`; rl = `${pl ? 'We add' : 'We take away'} the same number, so the greater start gives the greater answer.`; ec = `${B('Start with more')}: a greater answer.`; }
    else { if (!pl || two || C[0].a !== Math.min(...C.map(c => c.a)) || C[0].b !== Math.min(...C.map(c => c.b))) return null; const d = C.slice(1).map((c, i) => [c.a - C[0].a, c.b - C[0].b, 'BCD'[i]]); if (d.some(x => x[0] && x[1])) return null; xt = ['', ...d.map(x => `+${tn(x[0] || x[1])}`)]; mid = `Compare with A. ${d.map(x => `${x[2]} ${x[0] ? 'starts with' : 'adds'} ${B(tn(x[0] || x[1]))} more.`).join(' ')}`; rl = 'The extra amount tells you which total is the greatest.'; ec = `${B('More extra')}: a greater total.`; }
    return { w, v, T2, tie, mk: sign => ({ st: [{ say: `Do not work them out. Write the ${two ? '2' : n} calculations in columns.`, D: V }, { say: mid, D: pick(V, (r, i) => xt ? { o: xt[i] } : {}, hc == null ? {} : { hc }) }, { say: (sign ? `So ${T2(C[0])} ${Aa(tie ? '=' : v[0] > v[1] ? '>' : '<')} ${T2(C[1])}.` : `So ${Aa(T2(w))} has the ${two ? 'greater' : 'greatest'} answer.`) + TK.EQ.end(rl, ec), D: fin }], eq: sign ? done => TK.EQ.g(T2(C[0])) + TK.EQ.a(tie ? '=' : v[0] > v[1] ? '>' : '<', done) + TK.EQ.g(T2(C[1])) : plainEq(Wd(two ? 'Greater:' : 'Greatest:'), T2(w)) }) };
  }
  function readP() { const el = TK.probEl && TK.probEl(); if (!el || !TK.FracShow) return null; const Q = TK.FracShow.read(el), z = t => String(t || '').replace(/★+/g, ' ').replace(/(\d),(?=\d{3}(?!\d))/g, '$1').replace(/[−–]/g, '-').replace(/\s+/g, ' ').trim(); return { q: z(Q.q), A: z(Q.A), pic: Q.pic.map(z) }; }
  const calcOf = t => { const m = String(t).replace(/^[a-d][):] ?/i, '').match(/^\s*(\d+(?:\.\d+)?) ([-+]) (\d+(?:\.\d+)?)\s*$/); return m ? { a: +m[1], op: m[2], b: +m[3] } : null; };
  // calculations with one number the same: the 2 numbers alone (800 - 250 and 800 - 350: "250 < 350") give the wrong sign
  function calcPlan(Z) {
    const { q, A } = Z; let m; const N = '(\\d+(?:\\.\\d+)? [-+] \\d+(?:\\.\\d+)?)';
    if ((m = q.match(new RegExp(`${N} \\[[^\\]]*\\] ${N}(?! ?[-+×÷])`))) && /<, > or =/.test(q)) { const r = calcRows([calcOf(m[1]), calcOf(m[2])]); if (!r) return null; const s = r.tie ? '=' : r.v[0] > r.v[1] ? '>' : '<'; return !A || A.trim()[0] === s ? r.mk(1) : null; }
    const O = [...q.matchAll(/\{([^}]*)\}/g)].map(x => calcOf(x[1].trim())); if (O.length > 1 && O.every(Boolean) && /(?:greater|greatest) answer|answer is greater/i.test(q)) { const r = calcRows(O); return r && !r.tie && (!A || A.includes(`${r.w.a} ${r.w.op} ${r.w.b}`)) ? r.mk(0) : null; }
    return null;
  }
  function listPlan(Z) {
    const { q, A } = Z; let m; const M = 'QR (\\d+)(?: and (\\d+) dh)?', am = t => { const x = String(t).match(new RegExp(M)); return x ? [+x[1], +(x[2] || 0)] : null; }, mk = (n, v) => ({ n, v, c: [`QR ${tn(v[0])}`, `${v[1]} dh`] }), opts = [...q.matchAll(/\{([^}]*)\}/g)].map(x => x[1].trim());
    if (/circle (?:the greatest|the least)|which amount is the (?:greatest|least)/i.test(q) && rowsOK(opts)) { const R0 = opts.map((t, i) => { const v = am(t); return v && mk('ABCDE'[i], v); }); if (R0.some(x => !x)) return null; const r = mostOf(R0, /greatest/i.test(q)); return r && (!A || new RegExp(`^${r.w.n}\\)`, 'i').test(A)) ? r : null; }
    if (/^order from|order from (?:smallest|greatest)/i.test(q)) { const t = Z.pic.join(' '), R0 = [...t.matchAll(/\b([A-E]) QR (\d+)(?: and (\d+) dh)?/g)].map(x => mk(x[1], [+x[2], +(x[3] || 0)])); if (!rowsOK(R0)) return null; const r = orderOf(R0, /from smallest/i.test(q)); return r && (!A || A.startsWith(r.ans)) ? r : null; }
    if ((m = q.match(new RegExp(`true or false\\? ${M} ([<>]) ${M}`, 'i')))) { const a = [+m[1], +(m[2] || 0)], b = [+m[4], +(m[5] || 0)], c = (a[0] - b[0]) || (a[1] - b[1]); if (!c) return null; const s = c > 0 ? '>' : '<', T = s === m[3], R0 = [mk('A', a), mk('B', b)], r = mostOf(R0, true); if (!r || (A && !new RegExp(T ? '^True' : '^False').test(A))) return null; const l = r.st[r.st.length - 1]; l.say = l.say.replace(/^.*?(?=<span class="dm-whyl")/, `${amt(R0[0])} ${Aa(s)} ${amt(R0[1])}. So it is ${Aa(T ? 'True' : 'False')}. `); if (l.say.indexOf(amt(R0[0])) !== 0) return null; r.eq = plainEq(Wd('True or false?'), T ? 'True' : 'False'); return r; }
    if (/which class saves more|who has more|who saves more/i.test(q) && opts.length === 2) { const R0 = opts.map(o => { const x = q.match(new RegExp(`\\b${o.replace(/[^\w ]/g, '')} (?:has|saves) ${M}`)); return x && mk(o, [+x[1], +(x[2] || 0)]); }); if (R0.some(x => !x)) return null; const r = mostOf(R0, true, 1); return r && (!A || A.startsWith(r.w.n)) ? r : null; }
    if ((m = q.match(new RegExp(`(\\w+) has ${M}\\. (\\w+) has ${M}\\. (\\w+) has more than \\1 but less than \\4\\.`))) && opts.length > 2 && opts.length < 5) {
      const lo = [+m[2], +(m[3] || 0)], hi = [+m[5], +(m[6] || 0)], O = opts.map(am); if (O.some(x => !x || x[0] !== lo[0]) || lo[0] !== hi[0] || !(lo[1] < hi[1])) return null; const R0 = O.map((v, i) => mk('ABCDE'[i], v)), V = LV(['riyals', 'dirhams'], R0), lw = O.filter(v => v[1] <= lo[1]), hg = O.filter(v => v[1] >= hi[1]), ok = R0.filter(r => r.v[1] > lo[1] && r.v[1] < hi[1]); if (!ok.length || !lw.length || !hg.length || (A && (!ok.every(r => A.includes(amt(r))) || R0.some(r => !ok.includes(r) && A.includes(amt(r)))))) return null;
      return { st: [{ say: `${m[7]} has more than QR ${lo[0]} and ${lo[1]} dh, less than QR ${hi[0]} and ${hi[1]} dh.`, D: V }, { say: `The riyals are the same. More than ${B(lo[1])} dh: ${lw.map(v => v[1]).join(', ')} is out.`, D: pick(V, r => r.v[1] <= lo[1] ? { st: 'out' } : {}, { hc: 1 }) }, { say: `Less than ${B(hi[1])} dh: ${hg.map(v => v[1]).join(', ')} is out.`, D: pick(V, r => ok.includes(r) || (r.v[1] > lo[1] && r.v[1] < hi[1]) ? {} : { st: 'out' }, { hc: 1 }) }, { say: `${m[7]} could have ${ok.map(r => `${Aa(r.n)} (${amt(r)})`).join(' or ')}.` + TK.EQ.end(`Between means more than ${lo[1]} dh and less than ${hi[1]} dh.`, `${B('Between')}: more than one, less than the other.`), D: pick(V, r => r.v[1] > lo[1] && r.v[1] < hi[1] ? { st: 'win' } : { st: 'out' }) }], eq: plainEq(Wd(`${m[7]} could have:`), ok.map(r => r.n).join(' and ')) };
    }
    if ((m = q.match(/(\w+) has (\d+) (\w+) and (\d+) ([\w ]+?)\. can \1 make (.+?)\?/i)) && /needs/.test(q)) { const nd = A.match(new RegExp(`needs (\\d+) ${m[3]} and (\\d+) ${m[5]}`)); if (!nd) return null; const h = [+m[2], +m[4]], n = [+nd[1], +nd[2]], ok = [h[0] >= n[0], h[1] >= n[1]], Y = ok[0] && ok[1]; if (!new RegExp(Y ? '^Yes' : '^No').test(A)) return null; const V = LV([m[3], m[5]], [{ n: 'has', c: h.map(String) }, { n: 'needs', c: n.map(String) }]), w = i => `${[m[3], m[5]][i][0].toUpperCase() + [m[3], m[5]][i].slice(1)}: ${h[i]} is ${h[i] > n[i] ? 'more than' : h[i] < n[i] ? 'less than' : 'equal to'} ${n[i]}. That is ${ok[i] ? 'enough' : 'not enough'}.`;
      return { st: [{ say: `It needs ${B(n[0])} ${m[3]} and ${B(n[1])} ${m[5]}. ${m[1]} has ${h[0]} and ${h[1]}.`, D: V }, { say: w(0), D: pick(V, () => ({}), { hc: 0 }) }, { say: w(1), D: pick(V, () => ({}), { hc: 1 }) }, { say: `${Aa(Y ? 'Yes' : 'No')}, ${m[1]} can${Y ? '' : 'not'} make it.` + TK.EQ.end(Y ? 'There is enough of both.' : 'There is not enough of one of them.', `Check ${B('both')} numbers.`), D: pick(V, r => r.n === 'has' ? { st: 'win' } : {}) }], eq: plainEq(Wd('Enough?'), Y ? 'Yes' : 'No') }; }
    if (/compare the wholes/i.test(q) && (m = A.match(/^(\d+) (\d+\/\d+) ([<>]) (\d+) (\d+\/\d+) and (\d+) (\d+\/\d+) ([<>]) (\d+) (\d+\/\d+)$/))) { const p = [[m[1], m[2], m[3], m[4], m[5]], [m[6], m[7], m[8], m[9], m[10]]]; if (p.some(x => (+x[0] > +x[3] ? '>' : '<') !== x[2] || x[0] === x[3])) return null; const V = p.map(x => LV(['wholes', 'parts'], [{ n: 'A', c: [x[0], x[1]] }, { n: 'B', c: [x[3], x[4]] }])), gt = x => `${x[0]} wholes is ${+x[0] > +x[3] ? 'more' : 'less'} than ${x[3]} wholes`, fn = (v, x) => pick(v, r => ({ st: (r.n === 'A') === (+x[0] > +x[3]) ? 'win' : 'out' }), { hc: 0 }), nb = (u, v) => `${u}\u00a0${v}`, se = (x, f) => `${nb(x[0], x[1])} ${f(x[2])} ${nb(x[3], x[4])}`;
      return { st: [{ say: `Compare ${nb(p[0][0], p[0][1])} and ${nb(p[0][3], p[0][4])}. Look at the wholes first.`, D: pick(V[0], () => ({}), { hc: 0 }) }, { say: `${gt(p[0])}. So ${se(p[0], B)}.`, D: fn(V[0], p[0]) }, { say: `Now ${nb(p[1][0], p[1][1])} and ${nb(p[1][3], p[1][4])}. Wholes first.`, D: pick(V[1], () => ({}), { hc: 0 }) }, { say: `${gt(p[1])}. So ${se(p[1], Aa)}.` + TK.EQ.end('The wholes are different, so they decide. The parts are less than 1 whole.', `Compare the ${B('wholes')} first.`), D: fn(V[1], p[1]) }], eq: done => TK.EQ.g(p[0][0]) + TK.EQ.a(p[0][2], done) + TK.EQ.g(p[0][3]) + Wd('and') + TK.EQ.g(p[1][0]) + TK.EQ.a(p[1][2], done) + TK.EQ.g(p[1][3]) }; }
    return null;
  }
  function demo(ctx, P) {
    if (!ctx.start) return null; let Z = null, r = null; const go = f => { try { return Z && f(Z); } catch (e) { if (window.__dbg) console.log(e.stack); return null; } }; try { Z = readP(); } catch (e) { Z = null; }
    r = go(calcPlan); if (!r) { const d = demo0(ctx, P); if (d) return d; r = go(listPlan); }
    if (!r || r.st.length < 3 || r.st.length > 6 || r.st.some(x => /NaN|undefined/.test(x.say))) return null; try { ctx._P = P; } catch (e) { /* tests */ }
    return { look: 'L', steps: frameSteps(r.st), eq: done => { const s = ctx.s || {}; if (ctx.mode !== 'try') return r.eq(done); return TK.EQ.g(show(s.a)) + TK.EQ.a(right(s), !!s.all || !!(s.tr || {}).done) + TK.EQ.g(show(s.b)); } };
  }
  function demo0(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    const look = lookOf(S0.a, S0.b); if (!look || !agrees(S0, P, look)) return null;
    const st = look === 'A' ? planA(S0.a, S0.b) : look === 'B' ? planB(S0.a, S0.b) : look === 'D' ? planD(S0.a, S0.b) : planC(S0.a, S0.b, look);
    if (!st || st.length < 2 || st.length > 6 || st.some(x => /NaN|undefined/.test(x.say))) return null;
    const r = right(S0), E = TK.EQ;
    return {
      look, steps: frameSteps(st),
      // Try it: the numbers on the tool now; the sign blue once it is found
      eq: done => {
        const s = ctx.s || S0, tr = s.tr || {}, tryM = ctx.mode === 'try';
        const a = tryM ? s.a : S0.a, b = tryM ? s.b : S0.b, rr = tryM ? right(s) : r;
        // long numbers (4,597,093 and 4,597,093): the strip's writing smaller, so it stays on one line in a side panel
        const len = show(a).length + show(b).length, k = len > 11 ? Math.max(0.62, 11 / len) : 1;
        const h = E.g(show(a)) + E.a(rr, done || (tryM && (!!s.all || !!tr.done))) + E.g(show(b));
        return k < 1 ? `<span style="font-size:${k.toFixed(2)}em;display:inline-flex;align-items:center;gap:8px;white-space:nowrap">${h}</span>` : h;
      },
    };
  }

  /* ---------------- Try it: 1 tap the column that decides (cube trains: a cube with no partner; fractions: the greater
     bar), 2 tap < > = under the picture */
  const freshTr = () => ({ st: 1, hit: false, done: false });
  // what Try it shows and wants: { V (the picture), want(el) (step 1's right tap), card: [step words, hint], why (a wrong tap) }
  function tryOf(s) {
    const look0 = lookOf(s.a, s.b), look = look0 === 'A' && !s.tw ? 'P' : look0 || 'P', r = right(s), tr = s.tr, a = s.a, b = s.b;
    const fin = !!s.all || tr.done, on2 = tr.st >= 2 || fin;
    const out = { look, r, eq: r === '=' };
    const word = r ? `${show(a)} ${WORD[r]} ${show(b)}.` : '';
    if (look === 'P') {
      const q = !r && val(a) >= 0 && (str(b) === '?' || str(a) === '?');
      const ans = s.ans != null && s.ans !== '' ? show(s.ans) : '';
      out.V = { look: 'P', a, b, sign: fin && r ? r : q && s.cmp ? s.cmp : '', given: q && !!s.cmp, ansA: fin && str(a) === '?' ? ans : '', ansB: fin && str(b) === '?' ? ans : '' };
      out.skip1 = true;
      out.card = fin ? (r ? ['Yes!', word] : q ? ['The answer', ans ? `${ans} is ${s.more ? 'more' : 'less'} than ${show(str(a) === '?' ? b : a)}.` : 'Talk about it together.'] : ['', ''])
        : q ? ['Talk about it.', `Which numbers are ${s.more === false ? 'less' : 'more'} than ${show(str(a) === '?' ? b : a)}?`] : ['Which number is greater?', 'Tap <, > or = under the picture.'];
      return out;
    }
    if (look === 'A') {
      const x = val(a), y = val(b), m = Math.min(x, y), big = x > y ? 'a' : 'b';
      out.V = { look: 'A', a, b, match: true, left: on2 };
      out.skip1 = r === '=';
      out.want = el => el.dataset.hit === 'cube' && el.dataset.k === big && +el.dataset.i >= m;
      out.why = 'That cube has a partner. Tap a cube with no partner.';
      out.card = fin ? ['Yes!', word] : out.skip1 ? ['Every cube has a partner?', 'Then tap <, > or = under the picture.']
        : !on2 ? ['Step 1 of 2: tap a cube with no partner.', 'Match the cubes one to one.'] : ['Step 2 of 2: tap <, > or = under the picture.', `${show(big === 'a' ? a : b)} has cubes left over.`];
      return out;
    }
    if (look === 'B') {
      const x = val(a), y = val(b), ta = Math.floor(x / 10), tb = Math.floor(y / 10), oa = x % 10, ob = y % 10, k = ta !== tb ? 'T' : 'O';
      out.skip1 = r === '=';
      const st = {}; if (k === 'O' || out.skip1) st.T = 'same'; if (out.skip1 && fin) st.O = 'same'; if (on2 && !out.skip1) st[k] = 'win';
      out.V = { look: 'B', a, b, st, lab: on2 && !out.skip1 ? (k === 'T' ? `${ta} tens and ${tb} tens` : `${oa} ones and ${ob} ones`) : '' };
      if (fin && !out.skip1) out.V.lab = k === 'T' ? `${ta} tens ${ta < tb ? '<' : '>'} ${tb} tens` : `${oa} ${oa < ob ? '<' : '>'} ${ob}`;
      out.want = el => el.dataset.hit === 'col' && el.dataset.c === k;
      out.why = k === 'T' ? 'Look again: start with the tens.' : 'Look again: the tens are the same.';
      out.card = fin ? ['Yes!', word] : out.skip1 ? ['Look at the tens and the ones.', 'Then tap <, > or = under the picture.']
        : !on2 ? ['Step 1 of 2: tap the column that decides.', k === 'T' ? 'Start with the tens.' : `The tens are the same (${ta} and ${tb}). Which column is different?`]
          : ['Step 2 of 2: tap <, > or = under the picture.', k === 'T' ? `Tens: ${ta} and ${tb}.` : `Ones: ${oa} and ${ob}.`];
      return out;
    }
    if (look === 'C' || look === 'E') {
      const ch = chartOf(a, b), d = firstDiff(ch.cols), st = {};
      out.skip1 = d < 0;
      for (let i = 0; i < (d < 0 ? (fin ? ch.cols.length : 0) : d); i++) st[i] = 'same';
      if (on2 && d >= 0) st[d] = 'win';
      out.V = { look, a, b, ch, st, ghost: true };
      out.want = el => el.dataset.hit === 'col' && +el.dataset.c === d;
      const nm = i => look === 'E' && ch.pt >= 0 && i >= ch.pt ? cap(ch.cols[i].w) : ch.cols[i].w;
      const more = d >= 0 && (ch.cols[d].ea || ch.cols[d].eb);
      const sameT = d > 0 ? (d === 1 ? `${nm(0)} are the same (${ch.cols[0].a} and ${ch.cols[0].b}).` : d <= 3 ? `${andL(ch.cols.slice(0, d).map((c, i) => i ? nm(i).toLowerCase() : nm(i)))} are the same.` : `The first ${d} places are the same.`) : '';
      out.why = el0 => +el0.dataset.c > d ? 'Look at a greater place first.' : 'Look again: those digits are the same.';
      out.card = fin ? ['Yes!', word] : out.skip1 ? ['Look at every column.', 'Then tap <, > or = under the picture.']
        : !on2 ? ['Step 1 of 2: tap the column that decides.', more ? 'Count the digits. Which number has more?' : d > 0 ? `${sameT} Which column is different?` : 'Start at the greatest place.']
          : ['Step 2 of 2: tap <, > or = under the picture.', more ? `${show(ch.cols[d].ea ? b : a)} has more digits.` : `${cap(nm(d))}: ${ch.cols[d].a} and ${ch.cols[d].b}.`];
      return out;
    }
    // D
    const fa = frOf(a), fb = frOf(b), big = r === '>' ? 'a' : 'b';
    out.skip1 = r === '=';
    out.V = { look: 'D', a, b, marks: on2, big: out.skip1 ? '' : big, hi: on2 && !out.skip1 ? big : '' };
    out.want = el => el.dataset.hit === 'bar' && el.dataset.k === big;
    out.why = 'Look again: which shading is longer?';
    const hint = fa.d === fb.d ? 'The parts are the same size. Which has more parts?' : fa.n === fb.n ? `Both have ${fa.n} ${fa.n === 1 ? 'part' : 'parts'}. Which parts are bigger?` : 'Which shading is longer?';
    out.card = fin ? ['Yes!', word] : out.skip1 ? ['Look where the shading ends.', 'Then tap <, > or = under the picture.']
      : !on2 ? ['Step 1 of 2: tap the fraction that is greater.', hint] : ['Step 2 of 2: tap <, > or = under the picture.', `The shading of ${show(big === 'a' ? a : b)} is longer.`];
    return out;
  }
  // the step card at the bottom of the picture (mockup F): a hand, the step's words and a hint
  function cardSVG(card, H, done) {
    if (!card || !(card[0] || card[1])) return { g: '', h: 0 };
    const x = 26, w = DW - 52, l1 = card[0] || '', l2 = card[1] || '', nr = DW < 800, f1 = nr ? 28 : 31, f2 = nr ? 25 : 28, tx = x + (nr ? 84 : 100);
    const wrap = (t, fs, max) => { const ws = t.split(' '), out = []; let cur = ''; ws.forEach(wd => { if ((cur + ' ' + wd).trim().length * fs * 0.52 > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = l1 ? wrap(l1, f1, x + w - tx - 16) : [], L2 = l2 ? wrap(l2, f2, x + w - tx - 16) : [], h = 26 + L1.length * f1 * 1.28 + L2.length * f2 * 1.3, y = H - h - 12;
    let g = `<rect class="cp-card" x="${x}" y="${y}" width="${w}" height="${h}" rx="14" pointer-events="none"/><rect class="cp-cardbar" x="${x}" y="${y}" width="8" height="${h}" rx="4" pointer-events="none"/>`;
    const cr = nr ? 22 : 26, cx = x + 18 + cr + (nr ? 2 : 10);
    g += `<circle cx="${cx}" cy="${y + h / 2}" r="${cr}" fill="${done ? C.bl : '#1F4E8C'}" pointer-events="none"/>` + T('', cx, y + h / 2 + 2, done ? '✓' : '✋', done ? cr * 1.15 : cr, '#fff');
    let yy = y + 13;
    L1.forEach(t => { g += T('', tx, yy + f1 * 0.64, t, f1, done ? C.bl : C.ink, { a: 'start' }); yy += f1 * 1.28; });
    L2.forEach(t => { g += T('', tx, yy + f2 * 0.65, t, f2, done ? C.bk : C.bl, { a: 'start', w: done ? 700 : 600 }); yy += f2 * 1.3; });
    return { g, h: h + 22 };
  }
  function drawTry(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, Y = tryOf(s), fin = !!s.all || s.tr.done; setDW(rm);
    if (Y.skip1 && s.tr.st < 2) s.tr.st = 2;
    const H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.62)), 380, 1100);
    const cd = cardSVG(Y.card, H, fin && !!Y.r), r = DRAW[Y.V.look](Y.V, { x: 20, y: 18, w: DW - 40, h: H - 18 - cd.h - 8 }, !fin && s.tr.st === 1 && !Y.skip1);
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="Compare ${esc(show(s.a))} and ${esc(show(s.b))}"><rect class="cp-mat" x="6" y="4" width="${DW - 12}" height="${H - 8}" rx="18"/>${r.g}${cd.g}</svg>`;
    ctx.minFs = 24; size(ctx, DW, H);
  }

  const def = {
    key: 'compare', title: 'Compare', icon: '⚖', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-compare', fluid: 'both',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    init(cfg) {
      const s = { a: cfg.a != null ? cfg.a : 7, b: cfg.b != null ? cfg.b : 5, sign: '', tw: cfg.towers !== false, rev: { s: false }, tr: freshTr(), col: {} };
      if (cfg.answer != null) { s.answer = cfg.answer; s.ans = cfg.answer; if (/^[<>=]$/.test(str(cfg.answer))) s.ans = null; }
      // "more than 8" (pk): the "?" is a number that is more (or less) than the other
      if (s.ans != null && (str(s.a) === '?') !== (str(s.b) === '?')) { const va = str(s.a) === '?' ? val(s.ans) : val(s.a), vb = str(s.b) === '?' ? val(s.ans) : val(s.b); s.cmp = va < vb ? '<' : va > vb ? '>' : '='; s.more = val(s.ans) > (str(s.a) === '?' ? vb : va); }
      return s;
    },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); if (!s.col) s.col = {}; if (!s.rev) s.rev = {}; },
    // the numbers are on the picture and the sign is in the strip (or the picture's box): no readings row
    read: () => [],
    hasAnswer: ctx => !!right(ctx.s) || ctx.s.ans != null,
    controls(ctx) {
      const s = ctx.s, int = k => INT.test(str(s[k]));
      const stp = (k, lab) => int(k) ? { t: 'step', k, label: lab, opt: true, val: val(s[k]), html: esc(show(s[k])), min: 0, max: 9999999,
        inc: () => def.setN(s, k, val(s[k]) + 1), dec: () => def.setN(s, k, val(s[k]) - 1) } : null;
      return [
        { t: 'seg', k: 'sign', label: 'Sign', val: s.tr.done || s.all ? right(s) : '', opts: [['<', '&lt;'], ['>', '&gt;'], ['=', '=']], pick: v => def.choose(ctx, v) },
        stp('a', 'Left'), stp('b', 'Right'),
        lookOf(s.a, s.b) === 'A' ? { t: 'btn', k: 'tw', label: s.tw ? 'Hide the cube trains' : 'Show the cube trains', ic: 'chart-column', opt: true, on: s.tw, run: () => { s.tw = !s.tw; } } : null,
        { t: 'btn', k: 'clr', label: 'Clear: start Try it again', ic: 'trash', opt: true, dis: s.tr.st === 1 && !s.tr.done && !s.sign, why: 'Nothing to clear yet', run: () => { s.tr = freshTr(); s.sign = ''; } },
      ];
    },
    setN(s, k, n) { if (n < 0 || n > 9999999) return false; s[k] = n; s.sign = ''; s.tr = freshTr(); },
    // what the model shows (tools_touch_test): both numbers, and the right sign once it is found or shown
    shows(ctx) { const s = ctx.s, out = [String(s.a), String(s.b)]; if (ctx.shown('s') || s.tr.done) out.push(right(s) || (s.ans != null ? String(s.ans) : '')); return out.filter(Boolean); },
    steps: () => [],
    summary: ctx => { const s = ctx.s, Y = tryOf(s); return { a: s.a, b: s.b, sign: s.sign, right: right(s), look: lookOf(s.a, s.b) || 'P', tryLook: Y.look, st: s.tr.st, done: s.tr.done, demo: !!s.dm, towers: !!s.tw, coloured: Object.keys(s.col || {}).length, ink: (s.ink || []).length }; },
    draw(ctx) {
      const s = ctx.s;
      // a tap in Show me leaves the steps: Try it starts at step 1
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm) {
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }; setDW(rm);
        const H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.5)), 230, 900);
        ctx._dmH = H; const out = renderDemo(s.dm, H);
        // the same picture is not drawn again (a glide in flight keeps going)
        if (ctx._dmSvg !== out.svg || !ctx.svg()) {
          ctx.v.box.innerHTML = out.svg; ctx._dmSvg = out.svg;
        }
        ctx.minFs = 24; size(ctx, DW, H); return;
      }
      ctx._dmSvg = null;
      drawTry(ctx);
    },
    choose(ctx, sg) {
      const s = ctx.s, r = right(s);
      if (!r) { ctx.toast('Talk about it: which numbers could it be?'); return false; }
      if (s.tr.done) return false;
      if (sg === r) { s.sign = sg; s.tr.done = true; s.tr.st = 2; s.tr.hit = true; ctx.toast(`Yes: ${show(s.a)} ${WORD[sg]} ${show(s.b)}`); return; }
      ctx.toast(s.tr.st === 1 && !tryOf(s).skip1 ? 'Look again: which one is greater? Find the place that decides.' : 'Look again: which one is greater?');
      return false;
    },
    parts: '[data-hit]',
    partLabel: (ctx, el) => { const d = el.dataset; return d.hit === 'cube' ? (d.k === 'a' ? 'A cube of ' : 'A cube of ') + show(ctx.s[d.k]) : d.hit === 'bar' ? 'The bar of ' + show(ctx.s[d.k]) : 'A column'; },
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // step 1: a tap on the part that decides; a wrong part gets a gentle toast
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s; if (s.dm || s.all || s.tr.done || s.tr.st !== 1) return;
      const d = el && el.closest && el.closest('[data-hit]'); if (!d) return;
      const Y = tryOf(s); if (!Y.want || Y.skip1) return;
      if (Y.want(d)) return ctx.act(() => { s.tr.st = 2; s.tr.hit = true; });
      ctx.toast(typeof Y.why === 'function' ? Y.why(d) : Y.why);
    },
    mount(ctx) { W1.gestures(ctx, { noRing: () => true, grab: () => null }); },
    // where the right tap of step 1 is (tests and help): an element of the picture
    tryTarget(ctx) {
      const Y = tryOf(ctx.s); if (!Y.want) return null;
      return [...ctx.v.box.querySelectorAll('[data-hit]')].find(el => Y.want(el)) || null;
    },
    signC(ctx) { return elC(ctx, '[data-ck="sign"] button'); },
    help: [
      { demo: 'tap', say: 'Step 1: tap the column that decides. For cube trains, tap a cube with no partner.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-hit]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Step 2: tap <, > or = under the picture. The right sign goes blue.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-ck="sign"] button') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Show me plays the steps: line up, find the place that decides, then the sign.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Ask "Which is greater? How do you know?" before anyone taps a sign.',
      'Say the whole sentence: "468 is less than 486." It shows on the card when the sign is right.',
      'Big numbers: start at the greatest place. The first digit that is different decides.',
      'Fractions: same size parts, compare the tops; same tops, fewer parts in the whole means bigger parts.'],
    coach: [HELPBTN],
    right, lookOf, chartOf, show, tryOf,
  };
  TK.define(def);
})();
