/* Kit tool: decimalgrid (Decimal grid). Key and setup keys as before: { k: 'decimalgrid', grid: 10 | 100 | 1000, shaded, shaded2, show: 'hidden' }.
   Keeps the hlfix behaviour of the old tool (tools2.js): with no grid in the set-up it reads the problem (0.7 or "tenths" ->
   tenths, 0.07 or "hundredths" -> hundredths, G4-G5 0.007 or "thousandths" -> thousandths) and converts the hundredths
   counts; switching keeps the shading (3 tenths -> 30 hundredths; a coarser grid rounds and says so); more than one whole
   draws up to 3 grids; a full whole is ringed "1 whole"; shaded is the lessons' blue (#9ecbe8), shaded2 their orange
   (#f6c17a); the last grid and shading are remembered for this lesson and problem (the kit's saved state, and the old
   awsajDecGrid: key so the old tool agrees). Colors (the pen's Color parts) follow a cut / join.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a part = shade / unshade it (or, as the gear
   says, shade up to it); drag across the grid = paint (from a shaded part it unshades). Under the picture: the Decimal
   (a "?" to tap when the set-up hides it), the count of parts − / + (Tenths, Hundredths or Thousandths; a "?" too while
   the decimal is hidden) and Tenths | Hundredths (| Thousandths) to cut or join the parts. Two colors: the note reads
   0.3 + 0.4 = 0.7. Behind the gear: Shade with Blue | Orange, A tap shades One part | Up to it, Clear the shading.
   Show steps: count the shaded parts, then the decimal. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, int, num, NS, P2S, R2S, elC, HELPBTN, pt, size, grade, COLORS, LS, fracHTML } = TK.util;
  // in the column beside the grid (wy-side, 260px): the count's label goes over its − / +, and Tenths | Hundredths |
  // Thousandths wraps to two rows, so nothing is cut off (tool audit 18 Dec: '+' and 'Thousandths' clipped)
  if (!document.getElementById('tk-css-decimalgrid')) {
    const st = document.createElement('style'); st.id = 'tk-css-decimalgrid';
    st.textContent = `.wyt[data-tool="decimalgrid"].wy-side .wy-c[data-ck="n"] { flex-direction: column; align-items: flex-start; gap: 2px; }
.wyt[data-tool="decimalgrid"].wy-side .wy-c[data-ck="g"], .wyt[data-tool="decimalgrid"].wy-side .wy-c[data-ck="g"] .wy-seg { max-width: 100%; min-width: 0; }
.wyt[data-tool="decimalgrid"].wy-side .wy-c[data-ck="g"] .wy-seg { flex-wrap: wrap; }
.wyt[data-tool="decimalgrid"].wy-side .wy-c[data-ck="g"] .wy-seg button { flex: 1 1 auto; justify-content: center; }`;
    document.head.appendChild(st);
  }
  const DG_KEY = 'awsajDecGrid:', A = '#9ecbe8', B = '#f6c17a';
  const has = (o, k) => o && o[k] != null && o[k] !== '';
  const big = () => /^G[45]/.test(grade());
  const UNIT = { 10: 'tenth', 100: 'hundredth', 1000: 'thousandth' }, MODE = { 10: 'Tenths', 100: 'Hundredths', 1000: 'Thousandths' };
  function problem() { try { const P = window.AwsajPlayer; return P && P.currentProblem ? P.currentProblem() : null; } catch (e) { return null; } }
  // the same reading of the problem as the old tool (tools2.js dgInfer)
  function infer(cfg) {
    const pr = problem(), gp = pr && pr.key && ((window.LESSON || {}).guideProblems || {})[pr.key];
    const t = [JSON.stringify(cfg || {}), pr && pr.text, pr && pr.label, gp && gp.intro, gp && gp.html && String(gp.html).replace(/<[^>]+>/g, ' ')].filter(Boolean).join(' ');
    if (big() && (/thousandths?/i.test(t) || /\d?\.\d{3}(?!\d)/.test(t))) return 1000;
    if (/hundredths?/i.test(t) || /(^|[^\d.])\d*\.\d{2}(?!\d)/.test(t) || /\/\s*100\b/.test(t)) return 100;
    if (/tenths?/i.test(t) || /(^|[^\d.])\d*\.\d(?!\d)/.test(t) || /\/\s*10\b/.test(t)) return 10;
    return 0;
  }
  const memKey = cfg => { const pr = problem(), L = window.LESSON || {}; return DG_KEY + (L.id || location.pathname) + ':' + ((pr && pr.key) || (cfg && Object.keys(cfg).length ? 'set-up' : 'menu')); };
  const cells = s => s.c.split('').map(Number);
  const setCells = (s, a) => { s.c = a.join(''); };
  const count = (s, v) => s.c.split('').filter(x => v == null ? x !== '0' : x === String(v)).length;
  const dp = n => n === 10 ? 1 : n === 100 ? 2 : 3;
  const dec = (k, n) => { const v = k / n; return Number.isInteger(v) ? String(v) : v.toFixed(dp(n)); };
  const words = (k, n) => `${k} ${UNIT[n]}${k === 1 ? '' : 's'}`;
  // one grid per whole (up to 3), side by side; the drawing is just as wide as its grids (Tim, 4 Dec: the picture fills
  // the tool area), with a margin for the "1 whole" ring and its tag
  const MX = 14, MT = 28;
  // in a room taller than the grids (controls beside them), each whole grows taller, up to 1.25 times its width (s._a)
  function layout(s) {
    const G = s.G, S = 460, SY = Math.round(S * (s._a || 1));
    return { S, SY, x0: gi => gi * (S + 40), y0: 0, W: G * S + (G - 1) * 40, H: SY };
  }
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, L = layout(Object.assign({}, s, { _a: 1 }));
    const a = rm.w > 40 && rm.h > 40 ? clamp(((L.W + 2 * MX) * rm.h / rm.w - MT - MX) / L.S, 1, 1.25) : 1;
    Object.defineProperty(s, '_a', { value: Math.round(a * 50) / 50, writable: true, configurable: true, enumerable: false });
  }
  function cellRect(s, L, i) {
    const n = s.n, gi = Math.floor(i / n), j = i % n, x0 = L.x0(gi), y0 = L.y0, S = L.SY, w = L.S / 10;
    if (n === 10) return [x0 + j * w, y0, w, S];
    if (n === 100) return [x0 + Math.floor(j / 10) * w, y0 + (j % 10) * S / 10, w, S / 10];
    return [x0 + Math.floor(j / 100) * w + (j % 10) * w / 10, y0 + (Math.floor(j / 10) % 10) * S / 10, w / 10, S / 10];
  }
  // a different grid: each cell maps to k finer cells (its colour too); a coarser grid shades a group when most of it is
  function regrid(s, g) {
    const n0 = s.n; if (g === n0) return;
    const a = cells(s), col = s.col, out = [], oc = {};
    if (g > n0) {
      const k = g / n0;
      a.forEach((v, i) => { for (let m = 0; m < k; m++) { out.push(v); if (col[i]) oc[i * k + m] = col[i]; } });
      s.rounded = false;
    } else {
      const k = n0 / g; let rounded = false;
      for (let i = 0; i < a.length / k; i++) {
        const grp = a.slice(i * k, i * k + k), on = grp.filter(Boolean).length, nb = grp.filter(x => x === 2).length;
        if (on && on < k) rounded = true;
        out.push(on * 2 >= k ? (nb * 2 > on ? 2 : 1) : 0);
        const cs = grp.map((_, m) => col[i * k + m] || null);
        if (cs.every(x => x && x === cs[0])) oc[i] = cs[0];
      }
      s.rounded = rounded;
    }
    s.n = g; s.c = out.join(''); s.col = oc;
  }
  function setTotal(s, k) {   // shade k cells from the start (keeping the orange cells first in their place), grow / shrink the wholes
    const n = s.n; k = clamp(Math.round(k), 0, 3 * n);
    const G = clamp(Math.ceil(k / n) || 1, 1, 3);
    let a = cells(s); if (a.length < G * n) a = a.concat(new Array(G * n - a.length).fill(0)); else a = a.slice(0, Math.max(G * n, a.length));
    const on = a.filter(Boolean).length;
    if (k > on) { for (let i = 0, d = k - on; i < a.length && d; i++) if (!a[i]) { a[i] = s.paint; d--; } }
    else if (k < on) { for (let i = a.length - 1, d = on - k; i >= 0 && d; i--) if (a[i]) { a[i] = 0; d--; delete s.col[i]; } }
    s.G = G; a = a.slice(0, G * n); setCells(s, a);
    Object.keys(s.col).forEach(i => { if (+i >= a.length) delete s.col[i]; });
  }
  // a third whole only when the shading needs it: grow when the last grid is full, shrink trailing empty grids
  function wholes(s) {
    const n = s.n; let a = cells(s), G = Math.max(1, Math.ceil(a.length / n));
    while (G > 1 && a.slice((G - 1) * n, G * n).every(x => !x)) G--;
    a = a.slice(0, G * n); while (a.length < G * n) a.push(0);
    s.G = G; setCells(s, a);
  }


  /* more Show me on the grid (22 Dec), only when the shared fraction steps have no plan: a percent of an amount (the whole grid
     is the amount), dirhams as hundredths of QR 1, halves and quarters as decimals, "6 hundreds" that are hundredths, the
     number the grid shows. s.gl: labels on the grid ({ t, x0, x1 in columns, c }) */
  const GC = { o: '#c45f12', g: '#1e7a45', a: '#1857b8', k: '#1d2733' };
  function gridMore(ctx, P) {
    const PV = TK.defs.pvchart; if (!ctx.start || !P || !PV) return null; const S0 = JSON.parse(ctx.start), E = TK.EQ, B = E.b, SP = (c, x) => `<span class="dm-${c}">${x}</span>`, bl = x => SP('a', x), EO = '<span class="eq-op">=</span>', W = x => `<span class="eq-w">${x}</span>`;
    const nc = x => String(x || '').replace(/(\d),(?=\d{3}(?!\d))/g, '$1').replace(/\s+/g, ' '), t = nc(P.text), wk = nc(P.work), ans = (P.ans || []).filter(Number.isFinite), near = (x, y) => Math.abs(x - y) < 1e-9, okR = x => !ans.length || ans.some(y => near(x, y)), F = x => PV.numTxt(+(+x).toFixed(3)); let m;
    const st = [], n0 = count(S0);
    // a step: parts(n): [[from, to, 1 blue | 2 orange], ...] in squares, labels
    let quad = 0; const qi = j => { const q = Math.floor(j / 25), k = j % 25; return ((q >> 1) * 5 + Math.floor(k / 5)) * 10 + (q & 1) * 5 + k % 5; };
    const go = (say, n, parts, gl, last) => { const Q = quad; st.push({ say, run: S => { const a = new Array(n).fill(0); S.col = {}; (parts || []).forEach(([x, y, v]) => { const gr = v === 3 || (v === 1 && !last); for (let j = x; j < y; j++) { const i = Q ? qi(j) : j; a[i] = v === 3 ? 1 : v; if (gr) S.col[i] = '#8fd0a4'; else delete S.col[i]; } }); S.n = n; S.G = 1; S.c = a.join(''); S.rounded = false; S.gl = gl || []; S.dgm = 1; S.rev.d = !!last && !S.pc; }, anim: st.length ? gridAnim : null }); };
    const done = (eq, hint) => st.length > 1 && st.length < 8 ? { eq: eq ? PV.fitRow(ctx, eq) : null, steps: st, hint: hint || 'Now you try. Shade the grid.' } : null;
    /* percent of an amount */
    { const PC = { 50: 2, 25: 4, 10: 10, 1: 100, 20: 5, 5: 20 }, L = [], okP = p => PC[p] || p === 75 || p === 99 || (p > 0 && p < 100 && p % 5 === 0); [...t.matchAll(/(?<![\d.])(\d+)% (?:of (?:QR )?(\d+)(?!\d| ?[%.]\d|%)|(?:and|or) (\d+)% of (?:QR )?(\d+))/g)].forEach(x => { if (x[2]) L.push([+x[1], +x[2]]); else L.push([+x[1], +x[4]], [+x[3], +x[4]]); });
      if (L.length && (m = t.match(/then find (\d+)%/i))) L.push([+m[1], L[0][1]]); const am = [...new Set(L.map(x => x[1]))], tf = /true.*false/i.test(t), lf = /\bleft\b/i.test(t);
      if ((m = t.match(/(?:costs?|tablet for) QR (\d+)/i)) && !L.length) [...t.matchAll(/(?<![\d.])(\d+)% = QR/g)].forEach(x => L.push([+x[1], +m[1]])); if (!am.length && L.length) am.push(L[0][1]);
      if (am.length === 1) [...t.matchAll(/(?<![\d.])(\d+)% = (?!\d)/g)].forEach(x => { if (/show how|complete|find/i.test(t)) L.push([+x[1], am[0]]); });
      let U = L.filter((x, i) => okP(x[0]) && L.findIndex(y => y[0] === x[0] && y[1] === x[1]) === i); if (U.length > 1 && am.length === 1 && !tf && !lf) U.sort((x, y) => x[0] - y[0]);
      const R = x => +(x[0] * x[1] / 100).toFixed(4), P1 = x => `${x[0]}% of ${F(x[1])}`, cols = p => p / 10, bands = (p, d) => Array.from({ length: d }, (_, i) => [i * p, (i + 1) * p, (p === 25 ? i === 1 || i === 2 : i % 2) ? 2 : 1]);
      const one = ([p, a]) => { const T = F(a / 10), k = Math.floor(p / 10); return p === 5 ? `10% is ${T}.<br>5% is half of that: ${T} ÷ 2` : PC[p] && p !== 20 ? `${p}% is ${F(a)} ÷ ${PC[p]}` : p === 75 ? `25% is ${F(a)} ÷ 4 = ${F(a / 4)}.<br>75% is 3 × ${F(a / 4)}` : p === 99 ? `1% is ${F(a)} ÷ 100 = ${F(a / 100)}.<br>99% is ${F(a)} − ${F(a / 100)}` : p % 10 ? `10% is ${T}. 5% is ${F(a / 20)}.<br>${p}% is ${k > 1 ? k + ' × ' : ''}${T} + ${F(a / 20)}` : `10% is ${F(a)} ÷ 10 = ${T}.<br>${p}% is ${k} × ${T}`; };
      const eqc = t.match(/(\d+)% of (\d+) = (\d+)% of (\d+)/), whole = a => go(`The whole grid is 100%.<br>Here 100% is ${SP('y', F(a))}.`, 100, [], [{ t: F(a), x0: 0, x1: 10, c: 'k' }]);
      if (eqc && tf) { const X = [+eqc[1], +eqc[2]], Y = [+eqc[3], +eqc[4]]; if (okP(X[0]) && okP(Y[0]) && okR(R(X))) { const e = near(R(X), R(Y)); go('The whole grid is 100%.<br>First it is ' + F(X[1]) + '.', 100, [], [{ t: F(X[1]), x0: 0, x1: 10, c: 'k' }]); go(`${one(X)} = ${SP('o', F(R(X)))}.`, 100, [[0, X[0], 2]], X[0] >= 10 ? [{ t: F(R(X)), x0: 0, x1: Math.max(1, cols(X[0])), c: 'o' }] : []); go(`Now 100% is ${F(Y[1])}.`, 100, [], [{ t: F(Y[1]), x0: 0, x1: 10, c: 'k' }]); go(`${one(Y)} = ${SP('g', F(R(Y)))}.`, 100, [[0, Y[0], 1]], Y[0] >= 10 ? [{ t: F(R(Y)), x0: 0, x1: Math.max(1, cols(Y[0])), c: 'g' }] : []); go(`${F(R(X))} and ${F(R(Y))} are ${e ? 'the same' : 'not the same'}.<br>The claim is ${bl(e ? 'true' : 'false')}.` + E.end(`${X[0]} × ${X[1]} and ${Y[0]} × ${Y[1]} are ${e ? 'equal' : 'not equal'}.`, e ? `Both are ${B(F(R(X)))}.` : `It is ${B('false')}.`), 100, [[0, Y[0], 1]], [], 1); return done(null); } return null; }
      if (L.length && U.length === new Set(L.map(String)).size && U.length < 4 && U.every(x => near(R(x), +R(x).toFixed(3))) && (tf || U.some(x => okR(R(x))) || (/which finds|equal/i.test(t) && U.length === 1))) {
        if (U.length === 1) { const [p, a] = U[0], r = R(U[0]), d = PC[p], k = Math.floor(p / 10), T = a / 10, tl = { t: F(T), x0: 0, x1: 1, c: 'o' }; let how = d ? `${F(a)} ÷ ${d}` : '', why = `${d} parts of ${p}% make 100%.`; whole(a); if (p === 25 || p === 75) quad = 1;
          if (p === 1 || p === 99) { go('Each small square is 1%.<br>There are 100 squares.', 100, [[0, 1, 1]], []); go(`So 1% is ${F(a)} ÷ 100${p === 99 ? ` = ${SP('g', F(a / 100))}` : ''}.<br>Every digit moves 2 places right.`, 100, [[0, 1, 1]], []); if (p === 99) { go('99% is all but 1 square.<br>So take 1% away from 100%.', 100, [[0, 99, 1], [99, 100, 2]], []); how = `${F(a)} − ${F(a / 100)}`; why = '99% is 100% − 1%.'; } }
          else if (d && p !== 20 && p !== 5) { go(`${p}% goes into 100% ${d} times.<br>Make ${SP('g', d)} equal parts.`, 100, bands(p, d), []); go(`${p}% is 1 of the ${d} parts.<br>So divide ${F(a)} by ${d}.`, 100, [[0, p, 1]], []); }
          else if (p === 75) { go(`25% is 1 of 4 equal parts.<br>${F(a)} ÷ 4 = ${SP('o', F(a / 4))}.`, 100, [[0, 25, 2]], [{ t: F(a / 4), x0: 0, x1: 5, y: 0.25, c: 'o' }]); go('75% is 3 of these parts.', 100, [[0, 25, 2], [25, 50, 1], [50, 75, 2]], []); how = `3 × ${F(a / 4)}`; why = '3 lots of 25% make 75%.'; }
          else { go(`1 column is 10%.<br>${F(a)} ÷ 10 = ${SP('o', F(T))}.`, 100, [[0, 10, 2]], [tl]);
            if (p % 10) go(`Half a column is 5%.<br>Half of ${F(T)} is ${SP('g', F(T / 2))}.`, 100, k ? [[0, 10, 2], [10, 15, 1]] : [[0, 5, 1]], k ? [tl] : []);
            if (k > 1 || (k && p % 10 === 0)) go(p % 10 ? `${p}% is ${k} columns and a half.` : `${p}% is ${k} columns.`, 100, [[0, k * 10, 2]].concat(p % 10 ? [[k * 10, p, 1]] : []), k < 6 ? Array.from({ length: k }, (_, i) => ({ t: F(T), x0: i, x1: i + 1, c: 'o' })) : []);
            how = p === 5 ? `Half of ${F(T)}` : p % 10 ? `${k > 1 ? k + ' × ' : ''}${F(T)} + ${F(T / 2)}` : `${k} × ${F(T)}`; why = p === 5 ? '2 lots of 5% make 10%.' : p % 10 ? `${p}% is ${k * 10}% and 5%.` : `${p}% is ${k} lots of 10%.`; }
          const cm = t.match(/=\s*(\d+(?:\.\d+)?)\s+true/i) || t.match(new RegExp(`(?<!\\d)${p}% of ${a} is (\\d+(?:\\.\\d+)?)`)); go(`${how} = ${bl(F(r))}.<br>So ${P1(U[0])} is ${bl(F(r))}.${cm && tf ? `<br>The claim is ${bl(near(+cm[1], r) ? 'true' : 'false')}.` : ''}` + E.end(why, `${p} percent of ${F(a)} is ${B(F(r))}.`), 100, [[0, p, 1]], p >= 10 ? [{ t: F(r), x0: 0, x1: quad ? 5 : Math.max(1, Math.floor(cols(p))), y: p === 25 ? 0.25 : 0.5, c: 'a' }] : [], 1);
          return done(d1 => `${W(P1(U[0]))}${EO}${E.a(F(r), d1)}`); }
        const left = lf && am.length === 1 && U.length === 2 ? +(U[0][1] - R(U[0]) - R(U[1])).toFixed(3) : null, cl = [...t.matchAll(/(\d+)% of (\d+) = (\d+(?:\.\d+)?)(?!\d|%)/g)].map(x => [+x[1], +x[2], +x[3]]);
        if (tf && cl.length !== U.length) return null;
        if (am.length === 1) whole(am[0]); else go('The whole grid is 100%.<br>It stands for the whole amount.', 100, [], []);
        U.forEach((x, i) => { const k = i % 2 ? 'g' : 'o'; quad = x[0] === 25 || x[0] === 75 ? 1 : 0; go(`${one(x)} = ${SP(k, F(R(x)))}.`, 100, [[0, x[0], i % 2 ? 1 : 2]], x[0] >= 10 ? [{ t: F(R(x)), x0: 0, x1: quad ? 5 : Math.max(1, Math.floor(cols(x[0]))), y: x[0] === 25 ? 0.25 : 0.5, c: k }] : []); });
        go((tf ? U.map((x, i) => `${P1(x)} = ${F(cl[i][2])} is ${bl(near(cl[i][2], R(x)) ? 'true' : 'false')}.`).join('<br>') : U.map(x => `${P1(x)} = ${bl(F(R(x)))}.`).join('<br>')) + (left != null && okR(left) ? `<br>${F(am[0])} − ${F(R(U[0]))} − ${F(R(U[1]))} = ${bl(F(left))} left.` : '') + E.end('Think how many equal parts make 100%.', [...new Set(U.map(x => x[0]))].filter(p => PC[p]).sort((x, y) => y - x).slice(0, 2).map(p => `${p} percent: divide by ${PC[p]}.`).join(' ') || 'Find 10 percent first.'), 100, left != null ? [[0, U[0][0], 2], [U[0][0], U[0][0] + U[1][0], 3]] : [[0, U[U.length - 1][0], 1]], [], 1);
        return done(null); }
      // the whole from a percent of it: 25% of a number is 45
      const wh = [...t.matchAll(/(?<![\d.])(\d+)% of (?:a number |□ )?(?:is|=) (\d+)(?!\d|%)/g)]; if (wh.length === 1) { const p = +wh[0][1], v = +wh[0][2], T = v * 100 / p, d = PC[p], k = p / 10, sh = [[0, p, 2]], lb = p >= 10 ? [{ t: F(v), x0: 0, x1: Math.max(1, Math.floor(p / 10)), c: 'o' }] : []; if (p < 100 && near(T, +T.toFixed(2)) && okR(T)) { let how = ''; if (p === 25) { quad = 1; lb.splice(0, 1, { t: F(v), x0: 0, x1: 5, y: 0.25, c: 'o' }); }
        go(`${p}% of the grid is ${SP('o', F(v))}.<br>The whole grid is the number.`, 100, sh, lb);
        if (d) { go(`${p}% goes into 100% ${d} times.<br>Make ${SP('g', d)} equal parts.`, 100, p >= 10 ? bands(p, d) : sh, []); go(`Every part is ${F(v)}.<br>So multiply ${F(v)} by ${d}.`, 100, p >= 10 ? bands(p, d) : sh, p >= 20 ? Array.from({ length: d }, (_, i) => p === 25 ? { t: F(v), x0: (i >> 1) * 5, x1: (i >> 1) * 5 + 5, y: i & 1 ? 0.75 : 0.25, c: i === 1 || i === 2 ? 'o' : 'g' } : { t: F(v), x0: i * k, x1: (i + 1) * k, c: i % 2 ? 'o' : 'g' }) : []); how = `${d} × ${F(v)}`; }
        else if (p % 10 === 0) { go(`${p}% is ${k} columns.<br>1 column is ${F(v)} ÷ ${k} = ${SP('g', F(v / k))}.`, 100, [[0, 10, 1], [10, p, 2]], [{ t: F(v / k), x0: 0, x1: 1, c: 'g' }]); go('The whole grid is 10 columns.', 100, bands(10, 10), []); how = `10 × ${F(v / k)}`; }
        else { go(`${p}% is ${p} squares.<br>1 square is ${F(v)} ÷ ${p} = ${SP('g', F(v / p))}.`, 100, [[0, 1, 1], [1, p, 2]], []); go('The whole grid is 100 squares.', 100, bands(10, 10), []); how = `100 × ${F(v / p)}`; }
        const cm = tf && t.match(/number is (\d+)/i); go(`${how} = ${bl(F(T))}.<br>The number is ${bl(F(T))}.${cm ? `<br>The claim is ${bl(near(+cm[1], T) ? 'true' : 'false')}.` : ''}` + E.end('100% is the whole number.', `${p} percent of ${B(F(T))} is ${F(v)}.`), 100, [[0, 100, 1]], [{ t: F(T), x0: 0, x1: 10, c: 'a' }], 1); return done(d1 => `${W(p + '% of')}${E.a(F(T), d1)}${EO}${E.g(F(v))}`); } }
      // "To find 50%, I divide by 50."
      if ((m = t.match(/to find (\d+)%,? I divide by (\d+)/i)) && PC[+m[1]] && +m[1] !== 20 && +m[1] !== 5 && okR(PC[+m[1]])) { const p = +m[1], d = PC[p], band = []; if (p >= 10) for (let i = 0; i < d; i++) band.push([i * p, (i + 1) * p, i % 2 ? 2 : 1]); go('The whole grid is 100%.', 100, [], [{ t: '100%', x0: 0, x1: 10, c: 'k' }]); go(`${p}% is ${p} of the 100 squares.`, 100, [[0, p, 1]], p >= 20 ? [{ t: p + '%', x0: 0, x1: p / 10, c: 'g' }] : []); go(`Count the equal parts: ${SP('g', d)}.`, 100, band.length ? band : [[0, p, 1]], []); go(`So to find ${p}%, divide by ${bl(d)}.<br>The claim is ${bl(+m[2] === d ? 'true' : 'false')}.` + E.end(`${d} parts of ${p}% make 100%.`, `${p} percent: divide by ${B(d)}.`), 100, [[0, p, 1]], [], 1); return done(null); }
      if ((m = t.match(/(\d+)% as a fraction/i)) && +m[1] < 100) { const p = +m[1], g = (a, b) => b ? g(b, a % b) : a, k = g(p, 100); go('Percent means out of 100.<br>The grid has 100 squares.', 100, [], []); go(`${p}% is ${SP('g', p)} squares.`, 100, [[0, p, 1]], []); go(`${p}% = ${bl(p + '/100')}${k > 1 ? ` = ${bl(p / k + '/' + 100 / k)}` : ''}.` + E.end('Percent means out of 100.', `${p} percent is ${B(p)} hundredths.`), 100, [[0, p, 1]], [], 1); return done(d1 => `${E.g(p + '%')}${EO}${E.a(k > 1 ? `${p / k}/${100 / k}` : p + '/100', d1)}`); } }
    /* dirhams: hundredths of QR 1 */
    { const M = [...t.matchAll(/QR (\d+) and (\d+) dh/g)], dh = M.length === 1 ? +M[0][2] : null, q = M.length === 1 ? +M[0][1] : null, v = dh == null ? null : +(q + dh / 100).toFixed(2), tx = v == null ? '' : `${q}.${String(dh).padStart(2, '0')}`;
      if (dh > 0 && dh < 100 && /decimal|which shows|true.*false|= QR/i.test(t) && okR(v)) { const cl = (t.match(/dh = QR (\d+(?:\.\d+)?)(?!\d)[.”"]/) || [])[1], c = Math.floor(dh / 10), o = dh % 10;
        go('The whole grid is QR 1.<br>QR 1 is 100 dirhams.', 100, [], [{ t: 'QR 1', x0: 0, x1: 10, c: 'k' }]); go(`1 small square is 1 dirham.<br>It is 1 hundredth of QR 1: 0.01.`, 100, [[0, 1, 1]], []); go(`${dh} dh is ${c ? `${c} column${c > 1 ? 's' : ''}` : ''}${c && o ? ' and ' : ''}${o ? `${o} square${o > 1 ? 's' : ''}` : ''}.<br>That is ${SP('g', dh)} hundredth${dh > 1 ? 's' : ''}: 0.${String(dh).padStart(2, '0')}.`, 100, [[0, dh, 1]], []);
        go(`${q} whole riyal${q > 1 ? 's' : ''} go${q > 1 ? '' : 'es'} before the point.<br>QR ${q} and ${dh} dh = ${bl('QR ' + tx)}.${cl && +cl !== v ? `<br>So “QR ${cl}” is ${bl('false')}.` : ''}` + E.end('Dirhams need 2 places after the point.', `${dh} dirhams is ${B('0.' + String(dh).padStart(2, '0'))}.`), 100, [[0, dh, 1]], [], 1); return done(d1 => `<span class="eq-g">QR ${q} and ${dh} dh</span>${EO}${E.a('QR ' + tx, d1)}`); }
      if ((m = t.match(/circle all that show (\d+) dirhams/i)) && +m[1] < 100) { const d = +m[1], T = '0.' + String(d).padStart(2, '0'), O = [...t.matchAll(/([a-h])\) (.*?)(?= [a-h]\)|$)/g)], yes = O.filter(x => { const y = x[2].trim(); return y === 'QR ' + T || y === `${d} hundredths of QR 1` || y === `${d} dh`; }).map(x => x[1] + ')'); if (yes.length) { go('The whole grid is QR 1.<br>QR 1 is 100 dirhams.', 100, [], [{ t: 'QR 1', x0: 0, x1: 10, c: 'k' }]); go(`Shade ${d} dirhams.<br>That is ${SP('g', d)} hundredths of QR 1.`, 100, [[0, d, 1]], []); go(`${d} hundredths is ${T}.<br>The order of the digits matters.`, 100, [[0, d, 1]], []); go(`${yes.map(bl).join(' and ')} show ${d} dirhams.` + E.end(`QR ${d} is ${d} whole riyals. That is too much.`, `${d} dirhams is QR ${B(T)}.`), 100, [[0, d, 1]], [], 1); return done(null); } }
      if (/QR 0 to QR 1/i.test(t) && n0 && okR(n0 / S0.n) && S0.n === 100) { const T = '0.' + String(n0).padStart(2, '0'); go('The whole is QR 1: 100 dirhams.', 100, [], [{ t: 'QR 1', x0: 0, x1: 10, c: 'k' }]); go(`1 column is 1 tenth: 10 dirhams.`, 100, [[0, 10, 1]], []); go(`The arrow is at ${n0 / 10} tenths.<br>That is ${n0} dirhams.`, 100, [[0, n0, 1]], []); go(`The amount is ${bl('QR ' + T)}.` + E.end('Dirhams need 2 places after the point.', `${n0} dirhams is QR ${B(T)}.`), 100, [[0, n0, 1]], [], 1); return n0 % 10 ? null : done(null); } }
    /* "I can see 6 hundreds": hundredths */
    if ((m = t.match(/["“].*?(\d) hundreds\b/)) && /correct|right/i.test(t) && n0 === +m[1]) { const d = +m[1]; go(`${d} hundreds is ${d}00.<br>That is ${d}00 whole grids. We have 1.`, 100, [], [{ t: '1', x0: 0, x1: 10, c: 'k' }]); go('The grid has 100 squares.<br>1 square is 1 hundredth.', 100, [[0, 1, 1]], []); go(`There are ${SP('g', d)} squares: ${d} hundredths.`, 100, [[0, d, 1]], []); go(`${bl('No')}. It is ${d} hundredths: ${bl('0.0' + d)}.` + E.end('Hundreds are big. Hundredths are parts of 1.', `Say hundred${B('ths')}. It is 0.0${d}.`), 100, [[0, d, 1]], [], 1); return done(null); }
    /* the digit in the next place: 0.4 is 10 times 0.04 */
    { const g = t.match(/two (\d)s in 0\.(\d)(\d)(?!\d)/i) || t.match(/value of each (\d)\b.*0\.(\d) is/i), x = t.match(/10 × 0\.0([1-9])(?!\d) =/), y = t.match(/1\/10 of 0\.([1-9])(?!\d) =/), d = g ? +g[1] : x ? +x[1] : y ? +y[1] : 0, big = '0.' + d, sm = '0.0' + d;
      if (d && (g ? ans.includes(10) : okR(x ? d / 10 : d / 100))) { const G = [[0, d, 1]], O = [[0, d * 10, 2]];
        if (y) { go(`${SP('o', big)} is ${d} column${d > 1 ? 's' : ''}.<br>1 column is 1 tenth.`, 100, O); go('Cut each column into 10 squares.<br>1 square is 1 hundredth.', 100, O.concat([[0, 1, 1]])); const T = []; for (let i = 0; i < d; i++) T.push([i * 10, i * 10 + 1, 1]); go(`Take 1/10 of each column.<br>That is 1 square from each.`, 100, O.concat(T)); go(`${d} square${d > 1 ? 's' : ''} is ${bl(sm)}.<br>So 1/10 of ${big} is ${bl(sm)}.` + E.end('A tenth of a tenth is a hundredth.', `1 tenth of ${big} is ${B(sm)}.`), 100, G, [], 1); return done(d1 => `${W('1/10 of')}${E.g(big)}${EO}${E.a(sm, d1)}`); }
        go(`${SP('g', sm)} is ${d} square${d > 1 ? 's' : ''}.<br>1 square is 1 hundredth.`, 100, G); go(`Take 10 squares for each one.<br>That makes ${d} column${d > 1 ? 's' : ''}.`, 100, O.concat(G)); go(`1 column is 1 tenth.<br>So ${d} column${d > 1 ? 's are' : ' is'} ${d} tenth${d > 1 ? 's' : ''}.`, 100, O);
        go(`10 × ${sm} = ${bl(big)}.` + (g ? `<br>${big} is ${bl('10 times')} ${sm}.` : '') + E.end('10 hundredths make 1 tenth.', `10 times ${sm} is ${B(big)}.`), 100, O.map(z => [z[0], z[1], 1]), [], 1); return done(d1 => `${E.g(sm)}${E.op('*')}${g ? E.a(10, d1) : E.g(10)}${EO}${g ? E.g(big) : E.a(big, d1)}`); } }
    /* tenths × tenths: 0.3 × 0.4 is 3 columns, then 4 squares of every 10 in them (as the lesson pages draw it) */
    { const g = [...t.matchAll(/(?<![\d.])0\.([1-9]) × 0\.([1-9])(?!\d)/g)].map(x => [+x[1], +x[2]]).filter((x, i, L) => L.findIndex(y => y[0] === x[0] && y[1] === x[1]) === i);
      if (g.length === 1 && okR(g[0][0] * g[0][1] / 100)) { const [a, d] = g[0], A = `0.${a}`, D = `0.${d}`, n = a * d, T = F(n / 100), C = [[0, a * 10, 2]], X = Array.from({ length: a }, (_, i) => [i * 10, i * 10 + d, 3]), cm = t.match(/× 0\.[1-9] = (\d+(?:\.\d+)?)(?!\d)/), q = /Yes|correct|right|True/i.test(t) && cm && +cm[1] !== n / 100, tn = k => `${k} tenth${k > 1 ? 's' : ''}`;
        go(`The whole square is 1.<br>Shade ${SP('o', A)}: ${a} column${a > 1 ? 's' : ''}.`, 100, C); go(`Now take ${SP('g', D)} of each column.<br>That is ${SP('g', d)} of its 10 squares.`, 100, C.concat(X)); go(`Count the green squares: ${a} × ${d} = ${SP('g', n)}.<br>Each square is 1 hundredth.`, 100, C.concat(X));
        go(`${n} hundredth${n > 1 ? 's' : ''} is ${bl(T)}.<br>So ${A} × ${D} = ${bl(T)}.${q ? ` It is ${bl('not')} ${cm[1]}.` : ''}` + E.end('Tenths times tenths make hundredths.', `${B(tn(a))} times ${B(tn(d))} is ${B(n + ' hundredth' + (n > 1 ? 's' : ''))}.`), 100, X, [], 1); return done(d1 => `${E.g(A)}${E.op('*')}${E.g(D)}${EO}${E.a(T, d1)}`); } }
    /* halves and quarters */
    { const H = { '1/2': 50, '1/4': 25, '3/4': 75 }, L = [...t.matchAll(/(?<!\d)([13]\/[24])(?!\d) =/g)].map(x => x[1]).filter(x => H[x]); if (L.length && /as decimals?/i.test(t)) { go('Make 1 whole into 100 squares.', 100, [], [{ t: '1', x0: 0, x1: 10, c: 'k' }]); L.forEach(f => go(`${f} of 100 squares is ${SP('g', H[f])} squares.<br>That is ${H[f]} hundredths.`, 100, [[0, H[f], 1]], [])); go(L.map(f => `${f} = ${bl(F(H[f] / 100))}`).join('. &nbsp;') + '.' + E.end('Hundredths are easy to write as decimals.', `One half is ${B('0.5')}.`), 100, [[0, H[L[L.length - 1]], 1]], [], 1); return done(null); }
      if ((m = t.match(/write (0\.\d\d?) as a fraction/i))) { const v = +m[1], k = Math.round(v * 100), g = (a, b) => b ? g(b, a % b) : a, z = g(k, 100); go(`Shade ${SP('g', m[1])}. That is ${k} squares.`, 100, [[0, k, 1]], []); go('The whole has 100 squares.', 100, [[0, k, 1], [k, 100, 2]], []); go(`${m[1]} = ${bl(k + '/100')}${z > 1 ? ` = ${bl(k / z + '/' + 100 / z)}` : ''}.` + E.end('Each square is 1 hundredth.', `${m[1]} is ${B(k)} hundredths.`), 100, [[0, k, 1]], [], 1); return done(d1 => `${E.g(m[1])}${EO}${E.a(z > 1 ? `${k / z}/${100 / z}` : k + '/100', d1)}`); } }
    if (/10 hundredths = 1/i.test(t)) { go('1 square is 1 hundredth.', 100, [[0, 1, 1]], []); go(`Count 10 squares: ${SP('g', '10 hundredths')}.`, 100, [[0, 10, 1]], []); go(`They fill 1 column.<br>10 columns make the whole.`, 100, [[0, 10, 1]], []); go(`10 hundredths = 1 ${bl('tenth')}.` + E.end('1 of 10 equal columns is 1 tenth.', `10 hundredths make 1 ${B('tenth')}.`), 100, [[0, 10, 1]], [], 1); return done(null); }
    // the number that is shown
    if (/what number is (?:shown|on the (?:chart|grid))/i.test(t) && n0 && n0 < 100 && S0.n === 100 && okR(n0 / 100) && /0\.1/.test(t)) { const c = Math.floor(n0 / 10), o = n0 % 10, T = F(n0 / 100); go(`Count the 0.1 counters: ${SP('o', c)}.<br>Each is 1 column.`, 100, [[0, c * 10, 2]], []); if (o) go(`Count the 0.01 counters: ${SP('g', o)}.<br>Each is 1 square.`, 100, [[0, c * 10, 2], [c * 10, n0, 1]], []); go(`${c} tenths${o ? ` and ${o} hundredths` : ''} is ${bl(T)}.` + E.end('Tenths first. Then hundredths.', `The number is ${B(T)}.`), 100, [[0, n0, 1]], [], 1); return done(null); }
    void wk; return null;
  }
  // the squares that are new come in, a column at a time
  function gridAnim(ctx) {
    const M = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), st = ctx.stp; if (!M || !svg || !st) return null; const A0 = JSON.parse(st.base); for (let k = 0; k < st.i; k++) { const f = st.list[k] && st.list[k].run; if (f) { A0.rev = A0.rev || {}; f(A0); } }
    const a = String(A0.c || ''), b = ctx.s.c, q = M.seq(svg), G = {}; for (let i = 0; i < b.length; i++) if (b[i] !== '0' && a[i] !== b[i]) (G[Math.floor(i / 10)] = G[Math.floor(i / 10)] || []).push(svg.querySelector(`[data-u="${i}"]`));
    const L = Object.values(G); L.forEach(g => q.appear(g, { gap: g.length > 1 && L.length < 3 ? 60 : 0 })); const lb = [...svg.querySelectorAll('.dg-gl')]; if (lb.length) q.fade(lb); return q.play();
  }


  /* Try it, one step at a time: the student shades the grid. The cells to shade come from the picture before and after a step (the
     shared fraction steps draw s.dm.rows, gridMore draws s.c). Touch the grid: it shades up to that place; + and - for 1 part.
     Crossing out (take away) goes the same way from the end. At most 2 a problem. */
  const cl = x => JSON.parse(JSON.stringify(x));
  function shadeHands(d, S0, P) {
    const HD = TK.hand; if (!d || !HD) return d; const L = [], ans = ((P && P.ans) || []).slice(), txt = String(P && P.text || ''); let S = cl(S0); S.rev = S.rev || {}; S.col = S.col || {};
    d.steps.forEach(x => { const e = document.createElement('div'); e.innerHTML = x.say; e.querySelectorAll('.dm-a').forEach(a => { if (!a.closest('.dm-whyl, .dm-echo')) (a.textContent.match(/^\d+(\.\d+)?/) || []).slice(0, 1).forEach(v => ans.push(+v)); }); });
    d.steps.forEach((x, k) => {
      const A = cl(S); try { x.run && x.run(S); } catch (e) { return; } const Z = cl(S), h = String(x.say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), w = HD.text(h.replace(/<br>/g, ' ')).replace(/\s+/g, ' ').trim(); if ('try' in x) return;
      const R = Z.dm && Array.isArray(Z.dm.rows) ? rowRuns(A, Z, k) : Z.dgm ? cellRuns(Z) : null; let ask = null;
      if (R && R.length && R.length < 3 && !/dm-a"/.test(h) && !/^Count\b/.test(w)) {
        if (Z.dgm) { let m; if ((m = w.match(/^(\d+)% is (?:1 of the \d+ parts|3 of these parts|\d+ columns)/)) && R[0].n === +m[1]) ask = `${/columns/.test(w) ? '1 column is 10%.<br>' : ''}Shade <span class="dm-g">${m[1]}%</span>.`; else if ((m = w.match(/^(?:Shade )?(\d+) (?:dh|dirhams)\b/)) && R[0].n === +m[1]) ask = `${k && /1 small square is 1/.test(d.steps[k - 1].say) ? '' : '1 small square is 1 dirham.<br>'}Shade <span class="dm-g">${m[1]}</span> dirhams.`; }
        else if (/\b(Show|Shade|shade|Add|Fill|cross out)\b/.test(w)) {
          const shown = (w.match(/^Show (?:QR )?(\d+(?:\.\d+)?)/) || [])[1], news = v => !new RegExp(`(?<![\\d.])${String(v).replace('.', '\\.')}(?![\\d]|\\.\\d)`).test(txt);
          ask = h.replace(/ That is [\s\S]*$/, '').trim();
          if (/^Show/.test(w) && R.some(r => r.n > 1 && ans.some(a => Math.abs(a - r.n) < 1e-9) && news(r.n))) { ask = shown && news(shown) ? null : shown ? ask.replace(/\s*:[\s\S]*$/, '.') : null; }
          else if (shown && ans.some(a => Math.abs(a - +shown) < 1e-9) && news(shown)) ask = null;
          if (!ask && shown && news(shown) && !k) x._say = `How much is shaded? [[${shown}]]`;
        }
      }
      if (ask) L.push({ k, R, Z, ask: ask + (R.length > 1 ? ' Tap the grids.' : ' Tap the grid.'), w: /Add|Fill|cross/.test(w) ? 3 : 2, dgm: !!Z.dgm, x: /cross out/.test(w) });
    });
    L.slice().sort((a, b) => b.w - a.w || a.k - b.k).slice(0, 2).forEach(m => { d.steps[m.k].try = shadeTry(m); });
    d.steps.forEach(x => { if ('try' in x) return; const h = String(x.say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), t = HD.text(h); if (x._say) { x.try = { ask: x._say }; return; } const a = boxes(h) || (/dm-a"/.test(h) || /^(Show|Fill|Add|Shade)\b| is 0\./.test(t) ? null : HD.ask(x.say)); if (a && a.includes('[[')) x.try = { ask: a, open: x === d.steps[0] && /^1 whole is cut into/.test(t) ? x.run : null }; else if (/^(Show|Fill|Add|Shade)\b/.test(t) && !/dm-a"/.test(h)) x.try = false; });
    return d;
  }
  // questions for the steps that say what to count: the count is a box
  function boxes(h) {
    const sp = '(?:<[^>]+>)?', ab = z => { const d = document.createElement('div'); d.innerHTML = z; let ok = true; const go = n => [...n.childNodes].forEach(c => { if (c.nodeType === 3) c.textContent = c.textContent.replace(/\d+(?:\.\d+)?/g, '[[$&]]'); else go(c); });
      d.querySelectorAll('.dm-a').forEach(a => { const w = a.textContent.trim(); a.className = ''; if (/^(true|false)$/i.test(w)) a.textContent = `[[True|False:${w[0].toUpperCase() + w.slice(1).toLowerCase()}]]`; else if (/^(yes|no)$/i.test(w)) a.textContent = `[[Yes|No:${w[0].toUpperCase() + w.slice(1).toLowerCase()}]]`; else if (/\d/.test(w)) go(a); else ok = false; }); return ok ? d.innerHTML : null; }; let m;
    if (/^Count the green parts:/.test(h) && (m = h.match(new RegExp(`^Count the green parts: ${sp}(\\d+) ([a-z]+)${'(?:</[^>]+>)?'}`)))) return ab(h.replace(m[0], `Count the green parts: [[${m[1]}]] ${m[2]}`));
    if ((m = h.match(/^Count all the [a-z]+: [\d +]+ = (\d+)\./))) { const r = ab(h.slice(m[0].length)); return r == null ? null : m[0].replace(/= (\d+)\.$/, '= [[$1]].') + r; }
    if ((m = h.match(/Each part is 1 (tenth|hundredth|thousandth)(?=[.:])/)) && !/dm-a/.test(h)) return h.replace(m[0], `Each part is 1 [[tenth|hundredth|thousandth:${m[1]}]]`).replace(/(\]\]): [\d.]+%\./, '$1.');
    if ((m = h.match(/^The rest is (<[^>]+>)?(\d+) ([a-z]+)(<\/[^>]+>)?\./))) { const r = ab(h.slice(m[0].length)); return r == null ? null : `The rest is [[${m[2]}]] ${m[3]}.` + r; }
    if (/^Each full/.test(h) && !/dm-a/.test(h) && (m = h.match(/There (?:is|are)\s*(?:<[^>]+>)?(\d+)/))) { const i = h.indexOf('There '); return h.slice(0, i) + h.slice(i).replace(new RegExp(`(?<![\\d.])${m[1]}(?![\\d.])`, 'g'), `[[${m[1]}]]`); }
    if ((m = h.match(/The (smallest|greatest|biggest) is (<[^>]+>)?(\d+(?:\.\d+)?)(<\/[^>]+>)?\.$/))) return h.slice(0, m.index) + `The ${m[1]} is [[${m[3]}]].`;
    if ((m = h.match(new RegExp(`^Count the equal parts from 0 to 1: ${sp}10`)))) return 'Count the equal parts from 0 to 1: [[10]].';
    return null;
  }
  // the parts a step shades: one run in a row; r.a: where it starts, r.n: how many, r.c: the color, r.x: crossed out from the end
  function rowRuns(A, Z, k) {
    const a = !k || !A.dm || !Array.isArray(A.dm.rows) ? [] : A.dm.rows, out = [];
    for (let ri = 0; ri < Z.dm.rows.length; ri++) {
      const z = Z.dm.rows[ri]; let b = a[ri] && a[ri].d === z.d && a[ri].c.length === z.c.length ? a[ri].c : 'w'.repeat(z.c.length); const ch = []; for (let i = 0; i < z.c.length; i++) if (z.c[i] !== b[i]) ch.push(i);
      if (!ch.length) continue; if (z.c[ch[0]] !== 'x' && ch[0] && b.slice(0, ch[0]) === z.c[ch[0]].repeat(ch[0])) { for (let i = ch[0] - 1; i >= 0; i--) ch.unshift(i); b = 'w'.repeat(z.c.length); }      // the 1 part of the step before is the same shading
      const c = z.c[ch[0]], a0 = ch[0], n = ch.length; if (!/^(1|2|4|5|8|10|100|1000)$/.test(z.d) || z.uq || ch[n - 1] - a0 !== n - 1 || ch.some(i => z.c[i] !== c || (c === 'x' ? !/[a-v]/.test(b[i]) : b[i] !== 'w')) || (c === 'x' ? /[^w]/.test(z.c.slice(a0 + n)) : /w/.test(z.c.slice(0, a0)))) return null;
      const by = z.d === 1000 ? (n % 100 || a0 % 100 ? 10 : 100) : z.d === 100 && n % 10 === 0 && a0 % 10 === 0 ? 10 : 1; if (z.d === 1000 && (n % 10 || a0 % 10)) return null;
      out.push({ ri, a: a0, n, c, d: z.d, by, x: c === 'x', from: b, max: c === 'x' ? a0 + n : z.c.length });
    }
    return out;
  }
  function cellRuns(Z) {
    const c = Z.c, on = []; for (let i = 0; i < c.length; i++) if (c[i] !== '0') on.push(i); if (!on.length || Z.n !== 100) return null; const v = c[on[0]], col = Z.col[on[0]] || null; if (on.some(i => c[i] !== v)) return null;
    const q = !on.includes(5) && on.includes(10), ord = q ? Array.from({ length: 100 }, (_, j) => { const u = Math.floor(j / 25), k = j % 25; return ((u >> 1) * 5 + Math.floor(k / 5)) * 10 + (u & 1) * 5 + k % 5; }) : Array.from({ length: 100 }, (_, j) => j);
    if (ord.slice(0, on.length).some(i => c[i] === '0')) return null; return [{ ri: 0, a: 0, n: on.length, c: v, col, d: 100, by: q ? 25 : on.length % 10 ? 1 : 10, max: 100, ord }];
  }
  function shadeTry(m) {
    const paint = S => m.R.forEach(r => { const v = S.tm.on[r.ri]; if (m.dgm) { const a = new Array(100).fill('0'); S.col = {}; for (let j = 0; j < v; j++) { a[r.ord[j]] = r.c; if (r.col) S.col[r.ord[j]] = r.col; } S.c = a.join(''); return; }
      const f = r.from.split(''); for (let j = 0; j < v; j++) f[r.x ? r.max - 1 - j : r.a + j] = r.c; S.dm.rows[r.ri].c = f.join(''); });
    const words1 = (r, v) => /%<\/span>/.test(m.ask) ? `${v}%` : r.by === 25 ? `${v / 25} part${v === 25 ? '' : 's'}` : r.d === 100 && v > 9 ? `${Math.floor(v / 10)} full column${v < 20 ? '' : 's'}${v % 10 ? ` and ${v % 10} more` : ''}` : UNIT[r.d] ? words(v, r.d) : `${v} part${v === 1 ? '' : 's'}`;
    return { move: true, m, ask: m.x ? m.ask.replace(/ Tap the grid\.$/, ' Tap them.') : m.ask, paint,
      start: S => { const B = S.dm; Object.assign(S, cl(m.Z)); S.rev = {}; S.gl = []; S.tm = { t: 'shade', on: {} }; m.R.forEach(r => { S.tm.on[r.ri] = 0; });
        if (S.dm) S.dm.rows.forEach((r, i) => { const b = B && B.rows && B.rows[i]; ['val', 'over', 'under', 'pt', 'ring', 'end'].forEach(q => { if (!b || !b[q]) delete r[q]; }); if (r.lab && !(b && b.lab) && !/^\d+(\.\d+)?%?$/.test(r.lab)) delete r.lab; }); if (S.dm) delete S.dm.note; paint(S); },
      check: S => { const r = m.R.find(q => S.tm.on[q.ri] !== q.n); if (!r) return true; const v = S.tm.on[r.ri]; if (!v) return m.x ? 'Tap the shaded parts to cross them out.' : m.R.length > 1 ? 'One grid is still empty.' : 'Tap the grid to shade it.';
        if (r.a && r.a + r.n === r.d && v < r.n) return 'Some parts are still empty.'; return `You ${m.x ? 'crossed out' : 'shaded'} ${words1(r, v)}. Count again.`; } };
  }
  function shadeDraw(ctx) {
    const HD = TK.hand; if (!HD || !HD.on(ctx)) return; const s = ctx.s, t = ctx.dplan.steps[ctx.tr.k].try; if (!t || !t.m) return; const svg = ctx.svg(), M = svg.getScreenCTM(), k = M ? M.a : 1, vb = svg.viewBox.baseVal, T = [], C = {};
    t.m.R.forEach(r => { const B = [], q = i => svg.querySelector(t.m.dgm ? `[data-u="${r.ord[i]}"]` : `[data-id="p${r.ri}_${i}"]`); for (let i = 0; i < r.max; i++) { const e = q(i); if (e) { const b = e.getBBox(); B.push([b.x, b.y, b.width, b.height, i]); } } C[r.ri] = B; if (!B.length) return;
      const x0 = Math.min(...B.map(b => b[0])), y0 = Math.min(...B.map(b => b[1])), x1 = Math.max(...B.map(b => b[0] + b[2])), y1 = Math.max(...B.map(b => b[1] + b[3])); T.push({ q: r.ri, b: [x0 - 7 / k, y0 - 7 / k, x1 - x0 + 14 / k, y1 - y0 + 14 / k], k: 'ring', l: 'The grid', f: null });
      r._set = v => { v = clamp(v, 0, r.x ? r.max : r.max - r.a); if (v === s.tm.on[r.ri]) return false; s.tm.at = r.ri; s.tm.on[r.ri] = v; t.paint(s); }; });
    // + and -: 1 part more or less, in the row touched last; beside the picture, or under it
    { const L = t.m.R, r = L.find(z => z.ri === s.tm.at) || L[0], E = [...svg.querySelectorAll(t.m.dgm ? '.g-edge' : '[data-id^="e"]')].map(e => e.getBBox()), z = 54 / k, g = 16 / k; if (E.length) {
      const x0 = Math.min(...E.map(b => b.x)), y0 = Math.min(...E.map(b => b.y)), x1 = Math.max(...E.map(b => b.x + b.width)), y1 = Math.max(...E.map(b => b.y + b.height)), rt = vb.x + vb.width - x1 >= z + g, lf = x0 - vb.x >= z + g, un = vb.y + vb.height - y1 >= z + g / 2, ab = y0 - vb.y >= z + g / 2, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
      const P2 = rt || lf ? [[rt ? x1 + g : x0 - g - z, cy - z - 6 / k], [rt ? x1 + g : x0 - g - z, cy + 6 / k]] : un || ab ? [[cx + 6 / k, un ? y1 + g / 2 : y0 - g / 2 - z], [cx - z - 6 / k, un ? y1 + g / 2 : y0 - g / 2 - z]] : null;
      if (P2) T.push({ q: r.ri, up: 1, b: [...P2[0], z, z], k: 'plus', l: r.by > 1 ? 'Shade 1 more column' : 'Shade 1 more part', f: () => r._set(s.tm.on[r.ri] + r.by) }, { q: r.ri, b: [...P2[1], z, z], k: 'minus', l: 'Shade 1 less', f: () => r._set(s.tm.on[r.ri] - r.by) }); } }
    const hit = (p, ri) => { let best = null, d = 1e9; t.m.R.forEach(r => { if (ri != null && r.ri !== ri) return; (C[r.ri] || []).forEach(b => { const dx = Math.max(b[0] - p[0], 0, p[0] - b[0] - b[2]), dy = Math.max(b[1] - p[1], 0, p[1] - b[1] - b[3]), e = dx * dx + dy * dy; if (e < d) { d = e; best = [r, b[4], Math.sqrt(e) * k]; } }); }); return best; };
    const val = (r, i) => Math.ceil((r.x ? r.max - i : i - r.a + 1) / r.by) * r.by, go = (r, v) => { if (v === s.tm.on[r.ri] || v < 0) return; ctx.act(() => { r._set(v); }); }; let D = ctx._shD;
    HD.show(ctx, T, {
      down: (p, e) => { const h = e.target.closest && e.target.closest('[data-hd]'); if (h && ctx._hand[+h.dataset.hd] && ctx._hand[+h.dataset.hd].f) return false; const b = hit(p); if (!b || b[2] > 30) return false; const v = val(b[0], b[1]); D = ctx._shD = { ri: b[0].ri }; go(b[0], v === s.tm.on[b[0].ri] ? v - b[0].by : v); },
      move: p => { const G = ctx._shD; if (!G) return; const b = hit(p, G.ri); if (!b) return; if (G.at == null) { G.at = b[1]; return; } if (b[1] === G.at) return; G.at = b[1]; go(b[0], Math.max(0, val(b[0], b[1]))); },
      up: () => { ctx._shD = null; } });
  }

  const def = {
    key: 'decimalgrid', fluid: 'both', title: 'Decimal grid', icon: '▦', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-decimalgrid',
    winW: (ctx, AW) => Math.min(ctx.s.G > 1 ? 1000 : 760, AW * 0.55),
    swatches: [[A, 'Light blue (the lesson\'s shading)'], [B, 'Light orange (the second number)']].concat(COLORS),
    init(cfg, ctx) {
      const st = Object.assign({ grid: 100 }, cfg);
      // no grid in the set-up: its counts are hundredths (the old default), converted to the grid the problem uses
      if (!has(cfg, 'grid')) {
        const g = infer(cfg), ks = ['shaded', 'shaded2'].filter(k => has(st, k) && Number.isFinite(num(st[k], NaN)));
        if (g === 10 && ks.every(k => num(st[k]) % 10 === 0)) { st.grid = 10; ks.forEach(k => { st[k] = num(st[k]) / 10; }); }
        else if (g === 1000) { st.grid = 1000; ks.forEach(k => { st[k] = num(st[k]) * 10; }); }
      }
      let n = int(st.grid, 100); n = n === 10 ? 10 : n === 1000 ? 1000 : 100;
      const a0 = Math.max(0, int(st.shaded, 0)), c0 = Math.max(0, int(st.shaded2, 0)), G = clamp(Math.ceil((a0 + c0) / n) || 1, 1, 3);
      const a = new Array(n * G).fill(0), sa = clamp(a0, 0, n * G), sc = clamp(c0, 0, n * G - sa);
      for (let i = 0; i < sa; i++) a[i] = 1; for (let i = sa; i < sa + sc; i++) a[i] = 2;
      const s = { n, G, c: a.join(''), paint: 1, tap: 'one', rounded: false, thou: big() || n === 1000 };
      // the decimal shows unless the set-up hides it (show: "hidden"): then it is a "?" to tap
      s.rev = st.show !== 'hidden' ? { d: true } : {};
      void ctx; return s;
    },
    load(ctx) {      // first time on this problem with the new tool: the old tool's memory of the grid and shading
      const m = LS.get(memKey(ctx.cfg), null), s = ctx.s, same = m && (m.cfg != null ? m.cfg === JSON.stringify(ctx.cfg) : !Object.keys(ctx.cfg).length);
      if (same && [10, 100, 1000].includes(m.grid) && (m.grid !== 1000 || s.thou)) {
        if (m.grid !== s.n) regrid(s, m.grid);
        if (typeof m.cells === 'string' && /^[012]+$/.test(m.cells) && m.cells.length % m.grid === 0 && m.cells.length <= 3 * m.grid) { s.c = m.cells; s.G = m.cells.length / m.grid; s.col = {}; }
      }
    },
    col0: () => ({}),
    // Show me: the shared fraction steps (TK.FracShow, tk/fracplan.js). The amount shown stays a "?" when it is the answer;
    // a set-up that shows none of the problem's numbers opens with the problem's first one
    demo(ctx, P) { const d = this.demo0(ctx, P); return d && ctx.start ? shadeHands(d, JSON.parse(ctx.start), P) : d; },
    // "300 people chose a color. Red is 20%. How many chose red?" is 20% of 300
    demo0(ctx, P) { const am = P && (String(P.text || '').match(/%/g) || []).length === 1 && String(P.text).match(/^\W*(\d+) (?:people|children|students|pupils)\b\D*(\d+)%.*\bhow many\b/i); if (am) P = Object.assign({}, P, { text: `${am[2]}% of ${am[1]} = ` });
      if (P && /\d% (?:of|= QR|(?:and|or) \d+% of)/.test(P.text || '')) { try { const g = gridMore(ctx, P); if (g) return g; } catch (e) { /* the shared steps below */ } }
      const d = TK.FracShow ? TK.FracShow.demo(ctx) : null; if (d && d.steps && d.steps.length) return d; try { return gridMore(ctx, P); } catch (e) { return d; } },
    fromProb(cfg) {
      const X = TK.FracShow; if (!X) return null; const c0 = X.src(cfg), p = X.now(cfg, X.keyOf(cfg, 'decimalgrid')); if (!p) return null;
      const s = def.init(c0), v = count(s) / s.n, t0 = (p.tr || [])[0], given = X.says(p), c = Object.assign({}, c0, { _c0: c0 });
      if (count(s, 2) && t0 && t0.n && ['compare', 'claim', 'most', 'order', 'pick', 'equiv'].includes(p.kind) && [10, 100, 1000].includes(t0.d) && !/[+]/.test(p.eq(false))) return Object.assign(c, { grid: t0.d, shaded: t0.n, shaded2: 0 });
      if (p.kind === 'shade' || (p.kind === 'decimal' && p.src === 'shade-dec')) return Object.assign(c, { shaded: 0, shaded2: 0 });   // the children shade it
      // the same amount written another way: the grid shows it, the number stays a "?"
      if (v && c0.show !== 'hidden' && ['decimal', 'convert', 'equiv', 'name', 'arrow', 'split'].includes(p.kind) && [].concat(p.ans).some(x => X.near(x, v))) return Object.assign(c, { show: 'hidden' });
      if (p.kind === 'convert' && typeof p.ans === 'number' && p.ans <= 1 && !X.near(p.ans, v)) return Object.assign(c, { grid: 100, shaded: Math.round(p.ans * 100), shaded2: 0, show: 'hidden' });
      if (v && X.tells(p, v)) return Object.assign(c, { show: 'hidden' });
      if (!given.some(x => X.near(x, v)) && !count(s, 2) && t0 && [10, 100, 1000].includes(t0.d) && t0.n && given.length) return Object.assign(c, { grid: t0.d, shaded: t0.n, shaded2: 0 });
      return null;
    },
    fix(ctx) { const s = ctx.s; if (typeof s.c !== 'string') s.c = '0'.repeat(s.n || 100); s.G = Math.max(1, Math.ceil(s.c.length / s.n)); s.tap = s.tap || 'one'; },
    remember(ctx) { LS.set(memKey(ctx.cfg), { grid: ctx.s.n, cells: ctx.s.c, cfg: JSON.stringify(ctx.cfg) }); },
    // one reading: the decimal (a "?" when the set-up hides it); the count of parts is the stepper under the picture
    read(ctx) { const s = ctx.s; return [{ k: 'd', label: 'Decimal', val: dec(count(s), s.n), big: true }]; },
    controls(ctx) {
      const s = ctx.s, n = s.n, t = count(s), opts = [10, 100].concat(s.thou ? [1000] : []);
      const set = k => { if (k < 0) { ctx.toast('Nothing is shaded'); return false; } if (k > 3 * n) { ctx.toast(`That is the most: 3 wholes`); return false; } s.rounded = false; setTotal(s, k); };
      return [
        { t: 'step', k: 'n', label: MODE[n], val: t, html: ctx.shown('d') ? String(t) : '?', min: 0, max: 3 * n, inc: () => set(t + 1), dec: () => set(t - 1) },
        { t: 'seg', k: 'g', label: '', val: n, opts: opts.map(m => [m, MODE[m]]), pick: v => { regrid(s, +v); ctx.sel = null; if (s.rounded) ctx.toast('Rounded: this grid cannot show that amount exactly'); } },
        { t: 'seg', k: 'paint', label: 'Shade with', val: s.paint, opt: true, opts: [[1, `<i class="wy-sh" style="--sw:${A}"></i> Blue`], [2, `<i class="wy-sh" style="--sw:${B}"></i> Orange`]], pick: v => { s.paint = +v; } },
        { t: 'seg', k: 'tap', label: 'A tap shades', val: s.tap, opt: true, opts: [['one', 'One part'], ['to', 'Up to it']], pick: v => { s.tap = v; } },
        { t: 'btn', k: 'clr', label: 'Clear the shading', ic: 'trash', opt: true, dis: !t, why: 'Nothing is shaded', run: () => { s.rounded = false; setTotal(s, 0); s.col = {}; } },
      ];
    },
    // what the model shows (tools_touch_test): the two colors' decimals, and the decimal and its count once shown
    shows(ctx) {
      const s = ctx.s, n = s.n, t = count(s), a = count(s, 1), b = count(s, 2), out = [];
      if (a && b) out.push(dec(a, n), dec(b, n));
      if (ctx.shown('d')) out.push(dec(t, n), String(t), `${t}/${n}`);
      return out;
    },
    // the decimal (or the count of parts) that is the problem's answer becomes a "?"
    hideAnswer(cfg, A) {
      const t = Math.max(0, int(cfg.shaded, 0)) + Math.max(0, int(cfg.shaded2, 0)), ns = has(cfg, 'grid') ? [int(cfg.grid, 100)] : [10, 100, 1000];
      if (t && ns.some(n => A.hit(t / n) || A.hit(t))) cfg.show = 'hidden';
      return cfg;
    },
    // Show steps: the shaded parts a column at a time (a tenths grid: a strip at a time; many wholes: a whole at a time),
    // each lit, with the decimal so far; the last step is the decimal
    steps(ctx) {
      const s = ctx.s, n = s.n, t = count(s); if (!t) return [];
      const a = cells(s), on = a.map((x, i) => x ? i : -1).filter(i => i >= 0);
      let c = n / 10; if (new Set(on.map(i => Math.floor(i / c))).size > 10) c = n;
      const grp = []; on.forEach(i => { const k = Math.floor(i / c), L = grp[grp.length - 1]; if (L && L.k === k) L.ids.push(i); else grp.push({ k, ids: [i] }); });
      let at = 0;
      const out = grp.map((g, j) => {
        const m = g.ids.length, t0 = at; at += m;
        let say = `${words(m, n)} = ${dec(m, n)}` + (t0 ? `. ${dec(t0, n)} + ${dec(m, n)} = ${dec(at, n)}` : '');
        if (j === grp.length - 1) say += `. ${t}/${n} = ${dec(t, n)}`;
        return { say, hi: g.ids.map(i => `[data-u="${i}"]`), run: j === grp.length - 1 ? S => { S.rev.d = true; } : null };
      });
      return out;
    },
    note(ctx) {
      if (ctx.s.dm || (ctx.s.dgm && ctx.mode === 'show')) return '';   // Show me has its own words
      const s = ctx.s, n = s.n, t = count(s), a = count(s, 1), b = count(s, 2), on = ctx.shown('d'), bits = [];
      if (a && b) bits.push(`${dec(a, n)} + ${dec(b, n)} = ${on ? dec(t, n) : '?'}`);
      else if (on && !ctx.dplan && n >= 100 && t && t % (n / 10) === 0) bits.push(`${fracHTML(t / (n / 10), 10)} = ${fracHTML(t, n)}`);
      if (s.rounded) bits.push('<span class="warn">Rounded: this grid cannot show that amount exactly</span>');
      return bits.join(' &nbsp; ');
    },
    summary: ctx => { const s = ctx.s; return { grid: s.n, wholes: s.G, shaded: count(s, 1), shaded2: count(s, 2), decimal: dec(count(s), s.n), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      { const r = ctx.tr, y = r && !r.done && !r.k && ctx.dplan && ctx.dplan.steps[0].try; if (y && y.open && !ctx.s.dm) y.open(ctx.s); }      // Try it opens on the empty grid of step 1, not on the shaded one
      if (TK.FracShow && TK.FracShow.draw(ctx)) { shadeDraw(ctx); return; }
      fitRoom(ctx); ctx._ra = ctx.s._a;
      const { s, v } = ctx, L = layout(s), a = cells(s), n = s.n;
      let g = '';
      a.forEach((x, i) => {
        const [cx, cy, cw, ch] = cellRect(s, L, i), fill = s.col[i] || (x === 1 ? A : x === 2 ? B : null);
        g += `<rect class="g-u" data-u="${i}" x="${cx.toFixed(2)}" y="${cy.toFixed(2)}" width="${cw.toFixed(2)}" height="${ch.toFixed(2)}" stroke-width="${n === 1000 ? 0.5 : 1.5}"${fill ? ` style="fill:${esc(fill)}"` : ''}/>`;
      });
      for (let gi = 0; gi < s.G; gi++) {
        const x0 = L.x0(gi), y0 = L.y0, S = L.S, SY = L.SY;
        if (n === 1000) for (let k = 1; k < 10; k++) g += `<line class="g-line" x1="${x0}" y1="${y0 + k * SY / 10}" x2="${x0 + S}" y2="${y0 + k * SY / 10}" stroke-width="1.5"/>`;
        for (let k = 1; k < 10; k++) g += `<line class="g-line" x1="${x0 + k * S / 10}" y1="${y0}" x2="${x0 + k * S / 10}" y2="${y0 + SY}" stroke-width="${n === 10 ? 3 : 2.5}"/>`;
        g += `<rect class="g-edge" x="${x0}" y="${y0}" width="${S}" height="${SY}"/>`;
        if (a.slice(gi * n, gi * n + n).every(Boolean)) {
          const cx = x0 + S / 2, ty = y0 - 12;
          g += `<rect class="g-whole" x="${x0 - 12}" y="${y0 - 12}" width="${S + 24}" height="${SY + 24}" rx="18"/><g class="g-wtag" pointer-events="none"><rect x="${cx - 52}" y="${ty - 14}" width="104" height="28" rx="14"/>` +
            `<text x="${cx}" y="${ty + 1}" font-size="18" font-weight="700" text-anchor="middle" dominant-baseline="central">1 whole</text></g>`;
        }
      }
      if (s.gl && s.gl.length && ctx.mode === 'show') s.gl.forEach(l => { const w = (l.x1 - l.x0) * L.S / 10, up = l.x1 - l.x0 < 2 && String(l.t).length > 1, f = up ? Math.min(w * 0.72, L.SY * 0.8 / String(l.t).length / 0.6) : Math.min(l.x1 - l.x0 < 2 ? 70 : 150, w * 0.86 / Math.max(1, String(l.t).length * 0.6)), X = l.x0 * L.S / 10 + w / 2, Y = L.SY * (l.y || 0.5); g += `<text class="dg-gl" x="${X}" y="${Y}"${up ? ` transform="rotate(-90 ${X} ${Y})"` : ''} font-size="${f}" font-weight="800" fill="${GC[l.c]}" stroke="#fff" stroke-width="${f / 7}" paint-order="stroke" stroke-linejoin="round" text-anchor="middle" dominant-baseline="central" pointer-events="none">${esc(String(l.t))}</text>`; });
      v.box.innerHTML = `<svg viewBox="${-MX} ${-MT} ${L.W + 2 * MX} ${L.H + MT + MX}" xmlns="${NS}" role="img" aria-label="Decimal grid">${g}</svg>`;
      size(ctx, L.W + 2 * MX, L.H + MT + MX); shadeDraw(ctx);
      this.remember(ctx);
    },
    parts: '[data-u]', partLabel: (ctx, el) => `${UNIT[ctx.s.n][0].toUpperCase() + UNIT[ctx.s.n].slice(1)} ${+el.dataset.u % ctx.s.n + 1}${ctx.s.G > 1 ? ' of whole ' + (Math.floor(+el.dataset.u / ctx.s.n) + 1) : ''}`,
    part: (ctx, el) => { const u = el.closest && el.closest('.wyt [data-u]'); return u ? 'c' + u.dataset.u : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const s = ctx.s, i = +id.slice(1), a = cells(s); if (i >= a.length) return; if (c) { s.col[i] = c; if (!a[i]) { a[i] = c === B ? 2 : 1; setCells(s, a); } } else delete s.col[i]; },
    paint(s, i, v) { const a = cells(s); if (i >= a.length) return; a[i] = v; if (!v) delete s.col[i]; setCells(s, a); },
    // a tap acts at once (no pop-up): shade / unshade the part; with "Up to it" (the gear) a part not shaded shades every
    // part up to it, a shaded part unshades it and every part after it
    tap(ctx, el) {
      TK.closePops(); const u = el.closest && el.closest('[data-u]'); if (!u) return;
      const s = ctx.s, i = +u.dataset.u, a = cells(s); if (i >= a.length) return;
      ctx.act(() => {
        s.rounded = false;
        if (s.tap !== 'to') return this.paint(s, i, a[i] ? 0 : s.paint);
        if (a[i]) { for (let j = i; j < a.length; j++) { a[j] = 0; delete s.col[j]; } }
        else for (let j = 0; j <= i; j++) if (!a[j]) a[j] = s.paint;
        setCells(s, a);
      });
    },
    mount(ctx) {
      const { v } = ctx; let g = null;
      // the room changes shape (the controls go beside the grid, or back under it): the grid is drawn again for it
      if (window.ResizeObserver) new ResizeObserver(() => { if (!ctx.root.isConnected || !ctx.s) return; const a = ctx.s._a; fitRoom(ctx); const b = ctx.s._a; ctx.s._a = a; if (b !== ctx._ra && !ctx._raq) ctx._raq = requestAnimationFrame(() => { ctx._raq = 0; if (ctx.root.isConnected) ctx.draw(); }); }).observe(v.host);
      v.box.addEventListener('pointerdown', e => { const u = e.target.closest('[data-u]'); if (!u || e.button) return; g = { i: +u.dataset.u, moved: false, el: u, seen: new Set([+u.dataset.u]) }; v.box.setPointerCapture(e.pointerId); });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const u = TK.util.hitAt(e.clientX, e.clientY, '.wyt [data-u]'); if (!u || !v.box.contains(u)) return;
        const i = +u.dataset.u; if (g.seen.has(i) && g.moved) return;
        if (i === g.i && !g.moved) return;
        const s = ctx.s;
        if (!g.moved) { TK.closePops(); ctx.save(); g.moved = true; g.val = cells(s)[g.i] ? 0 : s.paint; this.paint(s, g.i, g.val); }
        g.seen.add(i); this.paint(s, i, g.val); s.rounded = false; ctx.draw();
      });
      const end = e => { if (!g) return; const G0 = g; g = null; if (G0.moved) { wholes(ctx.s); ctx.draw(); } else if (e.type === 'pointerup') this.tap(ctx, G0.el, pt(e)); };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', () => { g = null; });
    },
    cellC(ctx, i) { const s = ctx.s, L = layout(s), [x, y, w, h] = cellRect(s, L, Math.min(i, s.c.length - 1)); return P2S(ctx, x + w / 2, y + h / 2); },
    help: [
      { demo: 'paint', say: 'Drag across the grid to shade it.', show: ctx => { const L = layout(ctx.s); return { pts: [P2S(ctx, L.x0(0) + 20, L.y0 + L.SY / 2), P2S(ctx, L.x0(0) + L.S * 0.35, L.y0 + L.SY / 2), P2S(ctx, L.x0(0) + L.S * 0.65, L.y0 + L.SY / 2)] }; } },
      { demo: 'tap', say: 'Tap a part to shade it. Tap it again to unshade it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.floor(ctx.s.n * 0.35))] }) },
      { demo: 'step', say: 'Use − and + under the grid to shade one more or one less.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'step', say: 'Switch to Hundredths: the shading stays, so 0.7 is the same as 0.70.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="g"][data-cv="100"]')] }) },
      { demo: 'field', say: 'Tap the ? to see the decimal.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="d"]')] }) },
    ],
    tips: ['Shade 7 tenths, then switch to Hundredths: the shading stays, so 0.7 = 0.70 is seen, not told.',
      'Use the two colors for addition: in the gear, Shade with Orange. 3 tenths blue + 4 tenths orange: the note reads 0.3 + 0.4 = 0.7.',
      'The gear has A tap shades: Up to it, so one tap on the 7th strip shows 0.7.',
      'Hide the decimal (tap it, or set show: "hidden") and ask students to read the shading first.'],
    coach: [
      { at: ctx => { const L = layout(ctx.s); return R2S(ctx, L.x0(0), L.y0, L.S * 0.3, L.SY); }, say: 'Tap or drag across the grid to shade it.', side: 'right' },
      { at: ctx => { const b = ctx.root.querySelector('[data-ck="g"]'); return b && b.getBoundingClientRect(); }, say: 'Cut the whole into tenths or hundredths. The shading stays.', side: 'above' },
      HELPBTN],
    regrid, setTotal, count,
  };
  TK.define(def);
})();
