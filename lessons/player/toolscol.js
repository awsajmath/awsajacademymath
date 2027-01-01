/* Awsaj lesson player: column method tool (add, subtract, multiply, divide), key "column".
   Lines the problem up on squared paper, one digit per square, with place value headers (tap or hover for the full word).
   Two modes: "steps" (Next step / Back, one action and one caption a step) and "manual" (tap a square, write with the digit pad, Check).
   Adds to window.LESSON_TOOLS_EXTRA = { key: [buttonLabel, fn(cfg)] } (loaded before player.js, before or after tools.js).
   cfg: {op: "+"|"-"|"x"|"÷", a, b, mode: "steps"|"manual", layout: "long"|"short" (÷), carry: "below"|"above" (+), label}.
   Words follow the school rules: DMSB long division, "regroup" and "exchange", the placeholder 0 "because we multiply by tens". */
(function () {
  'use strict';
  const C = 64, PAD = 14;
  const INK = '#1d2a3a', GREEN = '#1E7B34', ORANGE = '#E07B00', BLUE = '#2f6fbd', RED = '#d62839', GRAY = '#8a94a3';
  const GRID = '#bcd0ea', HL = '#ffe1ad', BAND = '#fff5cf', HEADBG = '#eaf2fb';
  const FONT = 'font-family="Andika, sans-serif"';
  const PV = {
    7: ['TM', 'ten millions', 'ten million'], 6: ['M', 'millions', 'million'], 5: ['HTh', 'hundred thousands', 'hundred thousand'],
    4: ['TTh', 'ten thousands', 'ten thousand'], 3: ['Th', 'thousands', 'thousand'], 2: ['H', 'hundreds', 'hundred'], 1: ['T', 'tens', 'ten'],
    0: ['O', 'ones', 'one'], '-1': ['Tth', 'tenths', 'tenth'], '-2': ['Hth', 'hundredths', 'hundredth'], '-3': ['Thth', 'thousandths', 'thousandth'],
  };
  const GIVEN = new Set(['given', 'sign', 'ph', 'rlbl']);
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const r1 = v => Math.round(v * 10) / 10;
  const cap1 = s => s.charAt(0).toUpperCase() + s.slice(1);
  const nm = p => cap1(PV[p][1]);
  const pl = (n, p) => n + ' ' + (n === 1 ? PV[p][2] : PV[p][1]);
  const commas = s => s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const fmt = n => commas(String(n));
  const MINUS = '−', TIMES = '×', DIV = '÷';
  const uerr = msg => { const e = new Error(msg); e.user = true; return e; };

  /* ---------- numbers ---------- */
  function parseDec(v, whole) {
    let s = String(v == null ? '' : v).trim().replace(/[,\s]/g, '').replace(/[−–]/g, '-');
    if (/^\.\d+$/.test(s)) s = '0' + s;
    if (!/^\d+(\.\d+)?$/.test(s)) throw uerr(s === '' ? 'Type two numbers.' : '"' + v + '" is not a number we can use. Use digits, for example 345 or 12.5.');
    let [i, f = ''] = s.split('.');
    i = i.replace(/^0+(?=\d)/, '');
    if (whole && f) throw uerr('Use whole numbers for ' + whole + '.');
    return { int: i, frac: f };
  }
  const dig = (N, p) => p >= 0 ? (p < N.int.length ? +N.int[N.int.length - 1 - p] : null) : (-p - 1 < N.frac.length ? +N.frac[-p - 1] : null);
  const show = N => commas(N.int) + (N.frac ? '.' + N.frac : '');
  const scaled = (N, F) => Number(N.int + N.frac.padEnd(F, '0'));
  function normOp(o) {
    const s = String(o == null ? '+' : o).trim().toLowerCase();
    if (['+', 'plus', 'add', 'addition'].includes(s)) return '+';
    if (['-', '−', '–', 'minus', 'subtract', 'subtraction'].includes(s)) return '-';
    if (['x', '×', '*', 'times', 'multiply', 'multiplication'].includes(s)) return 'x';
    if (['÷', '/', 'divide', 'division'].includes(s)) return '÷';
    throw uerr('The sign must be +, −, × or ÷.');
  }
  const SYM = { '+': '+', '-': MINUS, x: TIMES, '÷': DIV };

  /* ---------- the model: rows, columns, items that appear at a step ---------- */
  function Model() {
    const m = { rows: [], items: [], lines: [], dots: [], arrows: [], steps: [], pv: [], left: 1, ncol: 0, bracket: null, legend: false };
    m.row = (h, o) => { m.rows.push(Object.assign({ h }, o || {})); return m.rows.length - 1; };
    m.it = (r, c, t, k, s, o) => { const x = Object.assign({ r, c, t: String(t), k, s }, o || {}); m.items.push(x); return x; };
    m.step = (cap, o) => { m.steps.push(Object.assign({ cap, hc: [] }, o || {})); return m.steps.length - 1; };
    return m;
  }
  function placeCols(m, top, bottom) {
    m.pv = []; for (let p = top; p >= bottom; p--) m.pv.push(p);
    m.ncol = m.pv.length;
    return p => top - p;
  }

  // add columns of digits from the lowest place up; terms are functions p -> digit or null
  function addCols(m, terms, rS, rC, pmin, pmax, col, plainTop) {
    let c = 0; const out = {};
    for (let p = pmin; p <= pmax; p++) {
      const ds = terms.map(t => t(p)).filter(d => d != null);
      const s = ds.reduce((x, y) => x + y, 0) + c, parts = ds.slice();
      if (c) parts.push(c);
      let cap;
      if (parts.length === 0) cap = nm(p) + ': nothing to add. Write 0.';
      else if (parts.length === 1) cap = ds.length ? nm(p) + ': only ' + parts[0] + '. Write ' + s % 10 + '.' : nm(p) + ': the exchanged ' + c + '. Write ' + c + '.';
      else cap = nm(p) + ': ' + parts.join(' + ') + ' = ' + s + '. Write ' + s % 10 + '.';
      const nc = Math.floor(s / 10);
      if (nc) cap += ' Exchange ' + pl(nc * 10, p) + ' for ' + pl(nc, p + 1) + '.';
      const k = m.step(cap, { hc: [col(p)] });
      m.it(rS, col(p), s % 10, 'ans', k);
      if (nc && !(plainTop && p === pmax)) m.it(rC, col(p + 1), nc, 'work', k);      // plainTop: the last place's tens go straight into the answer
      out[p] = s % 10; c = nc;
    }
    if (c) { const p = pmax + 1, k = m.step(nm(p) + ': the exchanged ' + c + '. Write ' + c + '.', { hc: [col(p)], out: true }); m.it(rS, col(p), c, 'ans', k); out[p] = c; }
    return out;
  }

  /* ---------- addition (o.more: the third number and the ones after it, one row each) ---------- */
  function bAdd(A, B, o) {
    const L = [A, B].concat(o.more || []), m = Model(), F = Math.max(...L.map(N => N.frac.length)), I = Math.max(...L.map(N => N.int.length));
    if (I > 7) throw uerr('Use numbers up to 7 digits before the decimal point.');
    if (F > 3) throw uerr('Use up to 3 decimal places.');
    const pmin = -F, pmax = I - 1;
    let c = 0; for (let p = pmin; p <= pmax; p++) c = Math.floor((L.reduce((t, N) => t + (dig(N, p) || 0), 0) + c) / 10);
    const top = (c || o.manual) ? pmax + 1 : pmax, col = placeCols(m, top, pmin), last = m.ncol - 1, above = o.carry === 'above';
    m.row('head');
    const rCa = above ? m.row('small', { ed: [0, last] }) : -1;
    const rN = L.map(() => m.row('big')), rB = rN[rN.length - 1], rS = m.row('big', { ed: [0, last], dir: 'L' });
    const rC = above ? rCa : m.row('small', { ed: [0, last] });
    m.lines.push({ r: rB, c0: 0, c1: last, s: 0 }, { r: above ? rS : rC, c0: 0, c1: last, s: 0 });
    m.step('Line up the numbers: ones under ones, tens under tens.' + (F ? ' Line up the decimal points.' : ''));
    m.it(rB, -1, '+', 'sign', 0);
    for (let p = pmin; p <= pmax; p++) L.forEach((N, n) => { if (dig(N, p) != null) m.it(rN[n], col(p), dig(N, p), 'given', 0); });
    if (F) rN.concat(rS).forEach(r => m.dots.push({ r, c: col(0), s: 0 }));
    const ph = [];
    for (let p = pmin; p < 0; p++) L.forEach((N, n) => { if (dig(N, p) == null) ph.push([rN[n], col(p)]); });
    if (ph.length) { const k = m.step('Write 0 in the empty decimal places, so ' + (L.length > 2 ? 'all the' : 'both') + ' numbers have the same number of decimal places.'); ph.forEach(([r, cc]) => m.it(r, cc, 0, 'ph', k)); }
    addCols(m, L.map(N => p => dig(N, p) != null ? dig(N, p) : (p < 0 && p >= pmin ? 0 : null)), rS, rC, pmin, pmax, col, L.length > 2 && !o.manual);
    m.answer = fromScaled(L.reduce((t, N) => t + scaled(N, F), 0), F);
    m.step('Answer: ' + L.map(show).join(' + ') + ' = ' + m.answer + '.', { hr: rS });
    return m;
  }
  function fromScaled(R, F) {
    const s = String(R).padStart(F + 1, '0');
    return F ? commas(s.slice(0, -F)) + '.' + s.slice(-F) : commas(s);
  }

  /* ---------- subtraction ---------- */
  function bSub(A, B, o) {
    const m = Model(), F = Math.max(A.frac.length, B.frac.length), I = Math.max(A.int.length, B.int.length);
    if (I > 7) throw uerr('Use numbers up to 7 digits before the decimal point.');
    if (F > 3) throw uerr('Use up to 3 decimal places.');
    if (scaled(A, F) < scaled(B, F)) throw uerr('The first number must be the bigger one: ' + show(A) + ' is less than ' + show(B) + '.');
    const pmin = -F, pmax = I - 1, col = placeCols(m, pmax, pmin), last = m.ncol - 1;
    m.row('head');
    const rU = m.row('small', { ed: [0, last], pe: [1, last] }), rA = m.row('big', { pe: [1, last] }), rB = m.row('big'), rS = m.row('big', { ed: [0, last], dir: 'L' });
    m.lines.push({ r: rB, c0: 0, c1: last, s: 0 }, { r: rS, c0: 0, c1: last, s: 0 });
    m.cross = true;
    m.step('Line up the numbers: ones under ones, tens under tens.' + (F ? ' Line up the decimal points.' : '') + ' The bigger number goes on top.');
    m.it(rB, -1, MINUS, 'sign', 0);
    const val = {}, cur = {}, pre = {};
    for (let p = pmin; p <= pmax; p++) {
      if (dig(A, p) != null) { val[p] = dig(A, p); cur[p] = m.it(rA, col(p), dig(A, p), 'given', 0); } else val[p] = 0;
      if (dig(B, p) != null) m.it(rB, col(p), dig(B, p), 'given', 0);
    }
    if (F) [rA, rB, rS].forEach(r => m.dots.push({ r, c: col(0), s: 0 }));
    const ph = [];
    for (let p = pmin; p < 0; p++) [[A, rA], [B, rB]].forEach(([N, r]) => { if (dig(N, p) == null) ph.push([r, col(p), N === A ? p : null]); });
    if (ph.length) {
      const k = m.step('Write 0 in the empty decimal places, so both numbers have the same number of decimal places.');
      ph.forEach(([r, cc, p]) => { const x = m.it(r, cc, 0, 'ph', k); if (p != null) cur[p] = x; });
    }
    const bOf = p => dig(B, p) != null ? dig(B, p) : (p < 0 && p >= pmin ? 0 : null);
    const R = scaled(A, F) - scaled(B, F), Rs = String(R);
    const topNZ = Rs.length - 1 - F;   // place of the first digit of the answer
    for (let p = pmin; p <= pmax; p++) {
      const bd = bOf(p);
      if (bd != null && val[p] < bd) {
        let q = p + 1; while (val[q] === 0) q++;
        let cap = nm(p) + ': ' + val[p] + ' ' + MINUS + ' ' + bd + '. We cannot take ' + bd + ' from ' + val[p] + ', so we exchange.';
        if (q > p + 1) { const z = []; for (let g = p + 1; g < q; g++) z.push('0 ' + PV[g][1]); cap += ' There are ' + z.join(' and ') + ', so we exchange from the ' + PV[q][1] + '.'; }
        m.step(cap, { hc: [col(p)] });
        for (let g = q; g > p; g--) {
          const k = m.step('Exchange 1 ' + PV[g][2] + ' for 10 ' + PV[g - 1][1] + '. Cross out ' + val[g] + ', write ' + (val[g] - 1) + '. Write a small 1 in front of the ' + val[g - 1] + '.', { hc: [col(g), col(g - 1)] });
          cur[g].x = k; if (pre[g]) pre[g].x = k;
          cur[g] = m.it(rU, col(g), val[g] - 1, 'work', k); pre[g] = null; val[g] -= 1;
          const host = cur[g - 1];
          pre[g - 1] = m.it(host ? host.r : rA, col(g - 1), 1, 'work', k, { pre: true }); val[g - 1] += 10;
        }
      }
      const d = val[p] - (bd || 0);
      const lead = d === 0 && p > Math.max(topNZ, 0);
      let cap = bd == null ? nm(p) + ': ' + val[p] + '. Nothing to take away.' : nm(p) + ': ' + val[p] + ' ' + MINUS + ' ' + bd + ' = ' + d + '.';
      cap += lead ? ' We do not write 0 at the front.' : ' Write ' + d + '.';
      const k = m.step(cap, { hc: [col(p)] });
      if (!lead) m.it(rS, col(p), d, 'ans', k);
    }
    m.answer = fromScaled(R, F);
    m.step('Answer: ' + show(A) + ' ' + MINUS + ' ' + show(B) + ' = ' + m.answer + '.', { hr: rS });
    return m;
  }

  /* ---------- multiplication ---------- */
  function bMul(A, B, o) {
    const m = Model(), a = Number(A.int), b = Number(B.int), la = A.int.length, lb = B.int.length;
    if (la > 5) throw uerr('For ' + TIMES + ', use a first number up to 5 digits.');
    if (lb > 3) throw uerr('For ' + TIMES + ', use a second number up to 3 digits (usually 1 or 2).');
    const P = a * b, parts = [];
    for (let j = 0; j < lb; j++) parts.push(a * dig(B, j) * Math.pow(10, j));
    const top = o.manual ? la + lb - 1 : Math.max(String(P).length - 1, ...parts.map((x, j) => Math.max(String(x).length - 1, j)), la - 1);
    const col = placeCols(m, top, 0), last = m.ncol - 1;
    m.row('head');
    const rA = m.row('big'), rB = m.row('big');
    m.lines.push({ r: rB, c0: 0, c1: last, s: 0 });
    m.step('Write the numbers in columns: ones under ones, tens under tens.');
    m.it(rB, -1, TIMES, 'sign', 0);
    for (let p = 0; p < la; p++) m.it(rA, col(p), dig(A, p), 'given', 0);
    for (let p = 0; p < lb; p++) m.it(rB, col(p), dig(B, p), 'given', 0);
    const pRows = [];
    for (let j = 0; j < lb; j++) {
      const bj = dig(B, j), rCj = m.row('small', { ed: [0, last] }), rPj = m.row('big', { ed: [0, last], dir: 'L' });
      pRows.push(rPj);
      if (j > 0) {
        const z = []; for (let g = 0; g < j; g++) z.push(PV[g][1]);
        const k = m.step('Now multiply by the ' + bj + ' in the ' + PV[j][1] + ' column (' + fmt(bj * Math.pow(10, j)) + '). Write 0 in the ' + z.join(' and ') + ' column' + (j > 1 ? 's' : '') + ', 0 because we multiply by ' + PV[j][1] + '.', { hc: z.map((x, g) => col(g)) });
        m.it(rPj, -1, '+', 'sign', k);
        for (let g = 0; g < j; g++) m.it(rPj, col(g), 0, lb > 1 ? 'work' : 'ans', k);
      }
      let c = 0;
      for (let i = 0; i < la; i++) {
        const ad = dig(A, i), pr = ad * bj, s = pr + c, at = i + j, isLast = i === la - 1, kind = lb > 1 ? 'work' : 'ans';
        let cap = (j === 0 ? nm(i) + ': ' : '') + ad + ' ' + TIMES + ' ' + bj + ' = ' + pr + (c ? ', ' + pr + ' + ' + c + ' = ' + s : '') + '.';
        if (isLast && s >= 10) cap += ' Write ' + s % 10 + ' in the ' + PV[at][1] + ' and ' + Math.floor(s / 10) + ' in the ' + PV[at + 1][1] + '.';
        else if (isLast) cap += ' Write ' + s + (j > 0 ? ' in the ' + PV[at][1] + ' column' : '') + '.';
        else { cap += ' Write ' + s % 10 + (j > 0 ? ' in the ' + PV[at][1] + ' column' : '') + '.'; if (s >= 10) cap += ' Exchange ' + pl(Math.floor(s / 10) * 10, at) + ' for ' + pl(Math.floor(s / 10), at + 1) + '.'; }
        const hc = [col(at)]; if (isLast && s >= 10) hc.push(col(at + 1));
        const k = m.step(cap, { hc });
        m.it(rPj, col(at), s % 10, kind, k);
        if (isLast && s >= 10) m.it(rPj, col(at + 1), Math.floor(s / 10), kind, k);
        else if (!isLast && s >= 10) m.it(rCj, col(at + 1), Math.floor(s / 10), 'work', k);
        c = isLast ? 0 : Math.floor(s / 10);
      }
      if (lb > 1) m.step('So ' + fmt(a) + ' ' + TIMES + ' ' + fmt(bj * Math.pow(10, j)) + ' = ' + fmt(parts[j]) + '.', { hr: rPj });
    }
    let rAns = pRows[0];
    if (lb > 1) {
      const rS = m.row('big', { ed: [0, last], dir: 'L' }), rC = m.row('small', { ed: [0, last] });
      m.lines.push({ r: pRows[lb - 1], c0: 0, c1: last, s: 0 }, { r: rC, c0: 0, c1: last, s: 0 });
      m.step('Now add the rows.');
      const terms = parts.map(x => { const s = String(x); return p => p < s.length ? +s[s.length - 1 - p] : null; });
      addCols(m, terms, rS, rC, 0, Math.max(...parts.map(x => String(x).length)) - 1, col);
      rAns = rS;
    } else m.lines.push({ r: pRows[0], c0: 0, c1: last, s: 0 });
    m.answer = fmt(P);
    m.step('Answer: ' + fmt(a) + ' ' + TIMES + ' ' + fmt(b) + ' = ' + m.answer + '.', { hr: rAns });
    return m;
  }

  /* ---------- division ---------- */
  function bDiv(A, B, o) {
    const m = Model(), D = A.int, d = Number(B.int), n = D.length, ld = B.int.length;
    if (d === 0) throw uerr('We cannot divide by 0.');
    if (ld > 2) throw uerr('For ' + DIV + ', use a divisor with 1 or 2 digits.');
    if (n > 6) throw uerr('For ' + DIV + ', use a number up to 6 digits.');
    const Q = Math.floor(Number(D) / d), REM = Number(D) % d, rs = String(REM);
    m.left = Math.max(ld, 1) + 0;
    m.ncol = n + (o.manual && !o.pt ? 3 : REM ? 1 + rs.length : 0);
    m.pv = []; for (let c = 0; c < m.ncol; c++) m.pv.push(c < n ? (o.pt || n) - 1 - c : null);
    m.row('head');
    const rQ = m.row('big', { ed: [0, o.manual && !o.pt ? n + 2 : n - 1], dir: 'R', g: [0, n - 1], q: true }), rD = m.row('big', { g: [0, n - 1] });
    m.bracket = { r: rD, c1: n };
    for (let i = 0; i < ld; i++) m.it(rD, i - ld, B.int[i], 'given', 0);
    for (let i = 0; i < n; i++) m.it(rD, i, D[i], 'given', 0);
    const short = o.layout === 'short';
    const finish = remStep => {
      if (REM || (o.manual && !o.pt)) m.it(rQ, n, 'r', 'rlbl', remStep);
      if (!REM && o.manual && !o.pt) m.zeroOK = [key(rQ, n + 1, false)];
      if (REM) for (let i = 0; i < rs.length; i++) m.it(rQ, n + 1 + i, rs[i], 'ans', remStep);
      m.answer = fmt(Q) + (REM ? ' r ' + REM : '');
      m.step('Answer: ' + fmt(D) + ' ' + DIV + ' ' + d + ' = ' + m.answer + '.', { hr: rQ });
    };
    if (short) {
      m.rows[rD].pe = [1, n - 1]; m.short = true;
      m.step('Write ' + fmt(D) + ' under the bar and ' + d + ' outside. Divide one digit at a time, from the left.');
      if (o.pt) { const k = m.step('Put the decimal point on top, straight above.', { hr: rQ }); m.dots.push({ r: rD, c: o.pt - 1, s: 0 }, { r: rQ, c: o.pt - 1, s: k }); }
      let rem = 0, started = false;
      for (let i = 0; i < n; i++) {
        const cur = rem * 10 + +D[i], q = Math.floor(cur / d), r = cur % d, more = i < n - 1;
        let cap, k;
        if (q === 0 && !started && more && !(o.pt && i >= o.pt - 1)) {
          cap = cur + ' ' + DIV + ' ' + d + ': ' + d + ' does not go into ' + cur + '. Write the small ' + cur + ' in front of the ' + D[i + 1] + '.';
          k = m.step(cap, { hc: [i, i + 1] });
        } else {
          started = true;
          cap = cur + ' ' + DIV + ' ' + d + ' = ' + q + (r ? ' r ' + r : '') + '. Write ' + q + ' on top.' + (more && r ? ' Write the small ' + r + ' in front of the ' + D[i + 1] + '.' : '');
          k = m.step(cap, { hc: more && r ? [i, i + 1] : [i] });
          m.it(rQ, i, q, 'ans', k);
        }
        if (more && r) m.it(rD, i + 1, r, 'work', k, { pre: true });
        rem = r;
      }
      const ks = REM ? m.step(REM + ' is left over. The remainder is ' + REM + '. Write r ' + REM + '.', { hc: [] }) : m.step('Nothing is left over. The remainder is 0.');
      finish(ks);
      return m;
    }
    // long division, DMSB
    m.legend = true;
    m.step('Write ' + fmt(D) + ' under the bar and ' + d + ' outside. We use DMSB: Divide, Multiply, Subtract, Bring down.');
    let e = 0, cur = +D[0];
    while (cur < d && e < n - 1) e++, cur = cur * 10 + +D[e];
    if (e > 0) m.step(d + ' does not go into ' + D[0] + (e > 1 ? D.slice(1, e) : '') + '. Look at the first ' + (e + 1) + ' digits: ' + cur + '.', { tag: 'D', hc: range(0, e) });
    let curRow = rD, curStart = 0;
    for (;;) {
      const q = Math.floor(cur / d), more = e < n - 1;
      if (q === 0) {
        const k = m.step('Divide: how many ' + d + 's are in ' + cur + '? 0. Write 0 on top. (0 ' + TIMES + ' ' + d + ' = 0, so there is nothing to take away.)', { tag: 'D', hc: [e] });
        m.it(rQ, e, 0, 'ans', k);
        if (!more) break;
        const kb = m.step('Bring down the ' + D[e + 1] + '. Now we have ' + (cur * 10 + +D[e + 1]) + '.', { tag: 'B', hc: [e + 1] });
        m.it(curRow, e + 1, D[e + 1], 'work', kb); m.arrows.push({ c: e + 1, r0: rD, r1: curRow, s: kb });
        cur = cur * 10 + +D[e + 1]; e++;
        continue;
      }
      const kD = m.step('Divide: how many ' + d + 's are in ' + cur + '? ' + q + '. Write ' + q + ' on top.', { tag: 'D', hc: [e] });
      m.it(rQ, e, q, 'ans', kD);
      const pr = q * d, ps = String(pr), rM = m.row('big', { ed: [0, n - 1], dir: 'R', g: [0, n - 1] });
      const kM = m.step('Multiply: ' + q + ' ' + TIMES + ' ' + d + ' = ' + pr + '. Write ' + pr + ' under ' + cur + '.', { tag: 'M', hc: range(e - ps.length + 1, e) });
      for (let i = 0; i < ps.length; i++) m.it(rM, e - ps.length + 1 + i, ps[i], 'work', kM);
      const c0 = Math.min(curStart, e - ps.length + 1);
      m.it(rM, c0 - 1, MINUS, 'sign', kM);
      const diff = cur - pr, ds = String(diff), rS = m.row('big', { ed: [0, n - 1], dir: 'R', g: [0, n - 1] });
      const kS = m.step('Subtract: ' + cur + ' ' + MINUS + ' ' + pr + ' = ' + diff + '.', { tag: 'S', hc: range(c0, e) });
      m.lines.push({ r: rM, c0, c1: e, s: kS });
      for (let i = 0; i < ds.length; i++) m.it(rS, e - ds.length + 1 + i, ds[i], 'work', kS);
      if (!more) break;
      const nx = diff * 10 + +D[e + 1];
      const kB = m.step('Bring down the ' + D[e + 1] + '. Now we have ' + nx + '.', { tag: 'B', hc: [e + 1] });
      m.it(rS, e + 1, D[e + 1], 'work', kB); m.arrows.push({ c: e + 1, r0: rD, r1: rS, s: kB });
      curRow = rS; curStart = e - ds.length + 1; cur = nx; e++;
    }
    const kr = REM ? m.step('There are no more digits to bring down. ' + REM + ' is left over, so the remainder is ' + REM + '. Write r ' + REM + '.')
      : m.step('There are no more digits to bring down. The remainder is 0.');
    finish(kr);
    return m;
  }
  const range = (a, b) => { const o = []; for (let i = a; i <= b; i++) o.push(i); return o; };

  function build(st) {
    const op = normOp(st.op), whole = op === 'x' ? 'multiplication' : op === '÷' ? 'division' : null;
    const dx = op === 'x' && /\.\d/.test(String(st.a)) && !/\./.test(String(st.b)) ? parseDec(st.a) : null;      // 2.83 × 3: the digits are multiplied, then the point goes in
    const dq = op === '÷' && /\.\d/.test(String(st.a)) && !/\./.test(String(st.b)) ? parseDec(st.a) : null;      // 8.46 ÷ 2: each place in turn, the point straight up
    let DD = ''; if (dq) { const d = Number(parseDec(st.b, whole).int); DD = dq.int + dq.frac; while (d && Number(DD) % d && DD.length - dq.int.length < 3) DD += '0'; if (!d || d > 9 || Number(DD) % d) throw uerr('For ' + DIV + ' with a decimal, use a one-digit number that leaves no remainder.'); }
    const A = dq ? { int: DD, frac: '' } : dx ? { int: dx.int + dx.frac, frac: '' } : parseDec(st.a, whole), B = parseDec(st.b, whole), o = { manual: st.mode === 'manual', layout: st.layout === 'short' ? 'short' : 'long', carry: st.carry, more: op === '+' ? (st.more || []).map(v => parseDec(v)) : [] }; if (dq) { o.pt = dq.int.length; o.layout = 'short'; }
    const m = op === '+' ? bAdd(A, B, o) : op === '-' ? bSub(A, B, o) : op === 'x' ? bMul(A, B, o) : bDiv(A, B, o);
    if (dq) { const F = DD.length - dq.int.length, P = m.answer.replace(/,/g, '').padStart(F + 1, '0'), end = m.steps.pop(); m.answer = commas(P.slice(0, -F)) + '.' + P.slice(-F); m.dec = F; m.DD = DD; A.int = dq.int; A.frac = dq.frac;
      // the zeros after the last digit are written when the sharing gets there: 1.5 ÷ 4
      m.items.forEach(it => { if (it.k === 'given' && it.r === m.bracket.r && it.c >= dq.int.length + dq.frac.length) it.s = 1 + it.c; });
      m.step('Answer: ' + show(A) + ' ' + DIV + ' ' + show(B) + ' = ' + m.answer + '.', { hr: end.hr }); }
    if (dx) { const F = dx.frac.length, P = m.answer.replace(/,/g, '').padStart(F + 1, '0'), c = m.ncol - 1 - F, rP = m.items.filter(it => it.k === 'ans').pop().r, end = m.steps.pop();
      const k = m.step('Put the decimal point in the answer, under the decimal point above.', { hr: rP });
      m.dots.push({ r: 1, c, s: 0 }, { r: rP, c, s: k }); m.answer = commas(P.slice(0, -F)) + '.' + P.slice(-F); m.dec = F; A.int = dx.int; A.frac = dx.frac;
      m.step('Answer: ' + show(A) + ' ' + TIMES + ' ' + show(B) + ' = ' + m.answer + '.', { hr: end.hr }); }
    m.op = op; m.A = A; m.B = B; m.title = [A, B].concat(o.more).map(show).join(' ' + SYM[op] + ' ');
    // manual squares: every editable square, and the value each should hold
    m.exp = {}; m.slots = [];
    const has = {};
    m.items.forEach(it => { const kk = key(it.r, it.c, it.pre); if (GIVEN.has(it.k)) { if (!it.pre) has[key(it.r, it.c, false)] = 'g'; } else m.exp[kk] = it.t; });
    const add = (r, c, pre) => { const kk = key(r, c, pre); if (!pre && has[kk] === 'g') return; if (m.slots.some(s => s.key === kk)) return; m.slots.push({ key: kk, r, c, pre: !!pre, small: !!pre || m.rows[r].h === 'small' }); };
    m.rows.forEach((row, r) => {
      if (row.ed) for (let c = row.ed[0]; c <= row.ed[1]; c++) add(r, c, false);
      if (row.pe) for (let c = row.pe[0]; c <= row.pe[1]; c++) add(r, c, true);
    });
    Object.keys(m.exp).forEach(kk => { const [r, c, p] = kk.split(','); add(+r, +c, p === '1'); });
    return m;
  }
  const key = (r, c, pre) => r + ',' + c + ',' + (pre ? 1 : 0);

  /* ---------- drawing ---------- */
  const T = (x, y, s, size, fill, w = 700, anchor = 'middle') =>
    `<text x="${r1(x)}" y="${r1(y)}" font-size="${r1(size)}" font-weight="${w}" fill="${fill}" text-anchor="${anchor}" dominant-baseline="central" pointer-events="none" ${FONT}>${esc(s)}</text>`;
  const COL = { given: INK, sign: INK, ph: GRAY, work: BLUE, ans: GREEN, rlbl: GREEN };
  function geom(m) {
    let y = PAD; const Y = [], H = [];
    m.rows.forEach(r => { const h = r.h === 'head' ? C * 0.72 : r.h === 'small' ? C * 0.56 : C; Y.push(y); H.push(h); y += (r.h === 'head' ? h + 6 : h); });
    return { Y, H, W: PAD * 2 + (m.left + m.ncol) * C + (m.op === '÷' ? 0 : 0), Ht: y + PAD, X: c => PAD + (c + m.left) * C };
  }
  function svg(m, st) {
    const g = geom(m), { Y, H, X } = g, last = m.steps.length - 1;
    const manual = st.mode === 'manual', K = manual ? (st.showAns ? last : -1) : st.k;
    const vis = it => manual ? (GIVEN.has(it.k) || st.showAns) : it.s <= K;
    let o = `<svg class="tc-svg" viewBox="0 0 ${r1(g.W)} ${r1(g.Ht)}" width="${r1(g.W)}" height="${r1(g.Ht)}" xmlns="http://www.w3.org/2000/svg">`;
    o += `<rect x="0" y="0" width="${r1(g.W)}" height="${r1(g.Ht)}" fill="#fff"/>`;
    const sp = !manual && m.steps[K];
    const bodyTop = Y[1], bodyBot = Y[Y.length - 1] + H[H.length - 1];
    if (sp && K > 0) {
      (sp.hc || []).forEach(c => { if (c >= 0 && c < m.ncol) o += `<rect x="${r1(X(c))}" y="${r1(bodyTop)}" width="${C}" height="${r1(bodyBot - bodyTop)}" fill="${BAND}"/>`; });
      if (sp.hr != null) o += `<rect x="${r1(X(0))}" y="${r1(Y[sp.hr])}" width="${C * m.ncol}" height="${r1(H[sp.hr])}" fill="${BAND}"/>`;
    }
    // headers
    m.pv.forEach((p, c) => {
      if (p == null || !PV[p]) return;
      const on = st.hdr === c;
      o += `<g data-h="${c}" class="tc-h"><title>${esc(PV[p][1])}</title><rect x="${r1(X(c) + 3)}" y="${r1(Y[0])}" width="${C - 6}" height="${r1(H[0])}" rx="8" fill="${on ? HL : HEADBG}" stroke="${on ? ORANGE : GRID}" stroke-width="2"/>${T(X(c) + C / 2, Y[0] + H[0] / 2, PV[p][0], PV[p][0].length > 3 ? C * 0.3 : C * 0.36, on ? ORANGE : BLUE)}</g>`;
    });
    // squared paper: big rows
    m.rows.forEach((row, r) => {
      if (row.h !== 'big') return;
      const [c0, c1] = row.g || [0, m.ncol - 1];
      for (let c = c0; c <= c1; c++) o += `<rect x="${r1(X(c))}" y="${r1(Y[r])}" width="${C}" height="${C}" fill="none" stroke="${GRID}" stroke-width="1.5"/>`;
    });
    if (m.bracket) for (let c = -m.left; c < 0; c++) o += `<rect x="${r1(X(c))}" y="${r1(Y[m.bracket.r])}" width="${C}" height="${C}" fill="none" stroke="${GRID}" stroke-width="1.5"/>`;
    // the current step's new items, lit up
    if (sp && K > 0) m.items.forEach(it => {
      if (it.s !== K && it.x !== K) return;
      const b = box(it, X, Y, H);
      o += `<rect x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="6" fill="${HL}"/>`;
    });
    // lines and the division bar
    m.lines.forEach(l => { if (manual || l.s <= K) o += `<line x1="${r1(X(l.c0 - (l.c0 > 0 ? 0.15 : (m.op === '÷' ? 0.15 : 1))))}" x2="${r1(X(l.c1 + 1) + 4)}" y1="${r1(Y[l.r] + H[l.r])}" y2="${r1(Y[l.r] + H[l.r])}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`; });
    if (m.bracket) {
      const yt = Y[m.bracket.r], yb = yt + C, x0 = X(0);
      o += `<path d="M ${r1(x0 - 8)} ${r1(yb + 2)} Q ${r1(x0 + 8)} ${r1((yt + yb) / 2)} ${r1(x0 - 2)} ${r1(yt)} L ${r1(X(m.bracket.c1) + 4)} ${r1(yt)}" fill="none" stroke="${INK}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>`;
    }
    m.dots.forEach(d => { if (manual || d.s <= K) o += `<circle cx="${r1(X(d.c + 1))}" cy="${r1(Y[d.r] + C * 0.82)}" r="${r1(C * 0.075)}" fill="${INK}"/>`; });
    // items
    const preAt = {};
    if (manual) m.slots.forEach(s => { if (s.pre) preAt[s.r + ',' + s.c] = 1; });
    m.items.forEach(it => { if (it.pre && vis(it)) preAt[it.r + ',' + it.c] = 1; });
    m.items.forEach(it => {
      if (!vis(it)) return;
      const t = textOf(it, X, Y, H, preAt), col = COL[it.k] || INK;
      o += T(t[0], t[1], it.t, t[2], col);
      const crossed = manual ? (st.showAns ? it.x != null : st.crossed[key(it.r, it.c, it.pre)]) : (it.x != null && it.x <= K);
      if (crossed) o += crossLine(t, it);
    });
    // manual squares
    if (manual) {
      if (!st.showAns) m.slots.forEach(s => {
        const b = box(s, X, Y, H), v = st.vals[s.key] || '', mk = st.marks && st.marks[s.key], sel = st.sel === s.key;
        const stroke = sel ? ORANGE : mk === true ? GREEN : mk === false ? RED : (s.small ? '#9fb7d6' : 'none');
        const fill = sel ? '#fff3dd' : mk === false ? '#fde2e4' : mk === true ? '#e3f4e6' : '#ffffff';
        o += `<rect data-slot="${s.key}" x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="5" fill="${fill}" fill-opacity="${st.showAns && !sel ? 0.01 : (fill === '#ffffff' ? 0.01 : 0.9)}" stroke="${stroke}" stroke-width="${sel ? 3 : 1.5}" ${s.small && !sel && !mk ? 'stroke-dasharray="4 3"' : ''} style="cursor:pointer"/>`;
        if (v && !st.showAns) {
          const t = textOf(s, X, Y, H, preAt);
          o += T(t[0], t[1], v, t[2], mk === false ? RED : INK);
          if (st.crossed[s.key]) o += crossLine(t, { t: v });
        }
      });
      if (m.cross) m.items.forEach(it => { if (it.k === 'given' && it.c >= 0) { const b = box(it, X, Y, H); if (st.sel === 'g' + key(it.r, it.c, false)) o += `<rect x="${r1(b[0] + 2)}" y="${r1(b[1] + 2)}" width="${r1(b[2] - 4)}" height="${r1(b[3] - 4)}" rx="5" fill="none" stroke="${ORANGE}" stroke-width="3"/>`; o += `<rect data-slot="g${key(it.r, it.c, false)}" x="${r1(b[0] + C * 0.4)}" y="${r1(b[1])}" width="${r1(b[2] - C * 0.4)}" height="${r1(b[3])}" fill="#fff" fill-opacity="0.01" style="cursor:pointer"/>`; } });
    }
    // bring-down arrows
    m.arrows.forEach(a => {
      if (!(manual ? st.showAns : a.s <= K)) return;
      const x = X(a.c) + C * 0.86, y0 = Y[a.r0] + C * 0.92, y1 = Y[a.r1] + C * 0.12, cur = !manual && a.s === K, col = cur ? ORANGE : '#7a8aa0';
      o += `<line x1="${r1(x)}" x2="${r1(x)}" y1="${r1(y0)}" y2="${r1(y1 - 6)}" stroke="${col}" stroke-width="${cur ? 3.5 : 2.5}" stroke-dasharray="7 5"/><path d="M ${r1(x - 7)} ${r1(y1 - 12)} L ${r1(x)} ${r1(y1)} L ${r1(x + 7)} ${r1(y1 - 12)}" fill="none" stroke="${col}" stroke-width="${cur ? 3.5 : 2.5}" stroke-linecap="round" stroke-linejoin="round"/>`;
    });
    return o + '</svg>';
  }
  // the box a square or item takes: [x, y, w, h]
  function box(it, X, Y, H) {
    const x = X(it.c), y = Y[it.r], h = H[it.r];
    if (it.pre) return [x + 2, y + 2, C * 0.34, h * 0.46];
    return [x + 3, y + 3, C - 6, h - 6];
  }
  function textOf(it, X, Y, H, preAt) {
    const x = X(it.c), y = Y[it.r], h = H[it.r], small = h < C;
    if (it.pre) return [x + C * 0.19, y + h * 0.26, small ? h * 0.42 : C * 0.3];
    const shift = preAt[it.r + ',' + it.c] ? C * 0.09 : 0;
    return [x + C / 2 + shift, y + h / 2 + (small ? 0 : 1), small ? h * 0.72 : C * 0.62];
  }
  function crossLine(t, it) {
    const w = t[2] * 0.36 * Math.max(1, String(it.t).length), hh = t[2] * 0.42;
    return `<line x1="${r1(t[0] - w)}" y1="${r1(t[1] + hh)}" x2="${r1(t[0] + w)}" y2="${r1(t[1] - hh)}" stroke="${RED}" stroke-width="${t[2] > 30 ? 4 : 2.5}" stroke-linecap="round"/>`;
  }

  /* ---------- the panel ---------- */
  function norm(cfg) {
    if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg) || typeof cfg.preventDefault === 'function' || cfg.nodeType) return {};
    try { return JSON.parse(JSON.stringify(cfg)); } catch (e) { return {}; }
  }
  function open(id, title, cfg, buildFn, x, y) {
    const AP = window.AwsajPlayer; if (!AP || !AP.panel) return;
    const given = norm(cfg), has = Object.keys(given).length > 0, old = document.getElementById(id);
    let pos = null;
    if (old) { if (!has) { old.remove(); return; } pos = [old.style.left, old.style.top]; old.remove(); }
    const t = given.label ? String(given.label) : title;
    AP.panel(id, esc(t), b => buildFn(b, given, !has), x, y);
    const p = document.getElementById(id);
    if (p && pos) { p.style.left = pos[0]; p.style.top = pos[1]; }
  }
  function titleFor(cfg) {
    const c = norm(cfg);
    try { if (c.a != null && c.b != null) return 'Column method: ' + show(parseDec(c.a)) + ' ' + SYM[normOp(c.op)] + ' ' + show(parseDec(c.b)); } catch (e) { /* fall back */ }
    return 'Column method';
  }

  function column(b, cfg, fresh) {
    b.classList.add('tc');
    b.innerHTML = '<div class="tc-view"></div><div class="tc-out"></div><div class="tc-btns"></div><div class="tc-pad"></div>' +
      '<details class="tc-set"><summary>Change the problem</summary><div class="tc-row"></div></details>';
    const q = s => b.querySelector(s), view = q('.tc-view'), out = q('.tc-out'), btns = q('.tc-btns'), pad = q('.tc-pad'), row = q('.tc-row');
    b.tabIndex = 0;
    const st = {
      op: cfg.op != null ? cfg.op : '+', a: cfg.a != null ? cfg.a : (fresh ? 345 : ''), b: cfg.b != null ? cfg.b : (fresh ? 278 : ''),
      mode: cfg.mode === 'manual' ? 'manual' : 'steps', layout: cfg.layout === 'short' ? 'short' : 'long', carry: cfg.carry === 'above' ? 'above' : 'below',
    };
    let m = null, err = '';
    function rebuild() {
      try { m = build(st); err = ''; } catch (e) { m = null; err = e.user ? e.message : 'This problem cannot be shown.'; if (!e.user && window.console) console.error(e); }
      Object.assign(st, { k: 0, vals: {}, marks: null, crossed: {}, showAns: false, sel: null, hdr: null, typed: 0, note: '' });
    }
    function draw() {
      if (!m) { view.innerHTML = ''; out.innerHTML = `<div class="tc-err">${esc(err)}</div>`; btns.innerHTML = ''; pad.innerHTML = ''; return; }
      view.innerHTML = svg(m, st);
      const N = m.steps.length, manual = st.mode === 'manual';
      let o = '';
      if (st.hdr != null && PV[m.pv[st.hdr]]) { const p = PV[m.pv[st.hdr]]; o += `<div class="tc-pv"><b>${esc(p[0])}</b> means <b>${esc(p[1])}</b></div>`; }
      if (!manual) {
        const s = m.steps[st.k];
        if (m.legend) o += '<div class="tc-dmsb">' + [['D', 'Divide'], ['M', 'Multiply'], ['S', 'Subtract'], ['B', 'Bring down']].map(x => `<span class="${s.tag === x[0] ? 'on' : ''}"><b>${x[0]}</b> ${x[1]}</span>`).join('') + '</div>';
        o += `<div class="tc-cap">${s.tag ? `<span class="tc-tag">${s.tag}</span>` : ''}<span>${esc(s.cap)}</span></div><div class="tc-n">Step ${st.k + 1} of ${N}</div>`;
      } else {
        o += `<div class="tc-cap tc-hint"><span>${esc(st.note || (m.cross ? 'Tap a square, then tap a digit. Tap a top digit and press Cross out to exchange.' : 'Tap a square, then tap a digit. Small squares are for exchanging.'))}</span></div>`;
      }
      out.innerHTML = o;
      const B = (act, label, cls) => `<button type="button" data-act="${act}"${cls ? ` class="${cls}"` : ''}>${esc(label)}</button>`;
      if (!manual) {
        btns.innerHTML = B('back', '◀ Back') + B('next', 'Next step ▶', 'tc-main') + B('all', 'Show all') + B('restart', 'Start again') + B('mode', 'Write it myself');
        btns.querySelector('[data-act="back"]').disabled = st.k === 0;
        btns.querySelector('[data-act="next"]').disabled = st.k >= N - 1;
        pad.innerHTML = '';
      } else {
        btns.innerHTML = B('check', 'Check', 'tc-main') + B('show', st.showAns ? 'Hide answer' : 'Show answer') + B('clear', 'Clear') + B('mode', 'Step by step');
        pad.innerHTML = '0123456789'.split('').map(dd => B('d' + dd, dd, 'tc-dig')).join('') + B('erase', 'Erase') + (m.cross ? B('cross', 'Cross out') : '');
      }
    }
    function slotOf(kk) { return m.slots.find(s => s.key === kk); }
    function typeDigit(dd) {
      if (!st.sel || st.sel[0] === 'g') return;
      const s = slotOf(st.sel); if (!s) return;
      const v = st.vals[s.key] || '';
      st.vals[s.key] = s.small && st.typed > 0 && v.length === 1 ? v + dd : dd;
      st.typed++;
      if (st.marks) delete st.marks[s.key];
      if (!s.small) {
        const dir = m.rows[s.r].dir === 'R' ? 1 : -1, nx = m.slots.find(x => x.r === s.r && !x.pre && x.c === s.c + dir);
        if (nx) { st.sel = nx.key; st.typed = 0; }
      }
    }
    function check() {
      st.marks = {}; let ok = 0, bad = 0;
      m.slots.forEach(s => {
        const v = st.vals[s.key] || '', e = m.exp[s.key] || '';
        if (!v && !e) return;
        if (s.small && !v) return;                                  // a missing small regroup digit is not marked
        let good = v === e;
        if (!good && !e && v === '0' && m.zeroOK && m.zeroOK.includes(s.key)) good = true;
        if (!good && !e && v === '0' && !s.small) {                   // a 0 at the front is fine
          const left = m.slots.filter(x => x.r === s.r && !x.pre && x.c < s.c).every(x => !m.exp[x.key]);
          const right = m.slots.some(x => x.r === s.r && !x.pre && x.c > s.c && m.exp[x.key]);
          if (left && (right || m.rows[s.r].q)) good = true;
        }
        st.marks[s.key] = good; if (good) ok++; else bad++;
      });
      st.note = bad ? ok + ' right. ' + bad + ' to fix (red).' : 'All right! Well done.';
      return { ok, bad };
    }
    b.addEventListener('click', e => {
      const t = e.target, act = t.closest && t.closest('[data-act]');
      if (act && b.contains(act)) {
        const a = act.getAttribute('data-act'), N = m ? m.steps.length : 0;
        if (a === 'next') st.k = Math.min(N - 1, st.k + 1);
        else if (a === 'back') st.k = Math.max(0, st.k - 1);
        else if (a === 'all') st.k = N - 1;
        else if (a === 'restart') st.k = 0;
        else if (a === 'mode') { st.mode = st.mode === 'manual' ? 'steps' : 'manual'; rebuild(); syncFields(); }
        else if (a === 'check') check();
        else if (a === 'show') { st.showAns = !st.showAns; st.sel = null; }
        else if (a === 'clear') { st.vals = {}; st.marks = null; st.crossed = {}; st.note = ''; st.showAns = false; }
        else if (a === 'erase') { if (st.sel) { delete st.vals[st.sel]; delete st.crossed[st.sel]; delete st.crossed[st.sel.replace(/^g/, '')]; if (st.marks) delete st.marks[st.sel]; st.typed = 0; } }
        else if (a === 'cross') { if (st.sel) { const kk = st.sel.replace(/^g/, ''); st.crossed[kk] = !st.crossed[kk]; } }
        else if (a[0] === 'd' && /^d\d$/.test(a)) typeDigit(a[1]);
        draw(); return;
      }
      const h = t.closest && t.closest('[data-h]');
      if (h && view.contains(h)) { const c = +h.getAttribute('data-h'); st.hdr = st.hdr === c ? null : c; draw(); return; }
      const s = t.closest && t.closest('[data-slot]');
      if (s && view.contains(s) && st.mode === 'manual' && !st.showAns) { st.sel = s.getAttribute('data-slot'); st.typed = 0; draw(); }
    });
    b.addEventListener('keydown', e => {
      if (!m || (e.target && /INPUT|SELECT|TEXTAREA/.test(e.target.tagName))) return;
      let used = true;
      if (st.mode === 'steps') {
        if (e.key === 'ArrowRight' || e.key === ' ') st.k = Math.min(m.steps.length - 1, st.k + 1);
        else if (e.key === 'ArrowLeft') st.k = Math.max(0, st.k - 1);
        else used = false;
      } else if (/^\d$/.test(e.key)) typeDigit(e.key);
      else if ((e.key === 'Backspace' || e.key === 'Delete') && st.sel) delete st.vals[st.sel];
      else used = false;
      if (used) { e.preventDefault(); e.stopPropagation(); draw(); }
    });
    // settings
    let syncFields = () => {};
    function fields() {
      row.innerHTML = '';
      const list = [
        { l: 'Sign', t: 'sel', o: [['+', '+ add'], ['-', '− subtract'], ['x', '× multiply'], ['÷', '÷ divide']], get: () => { try { return normOp(st.op); } catch (e) { return '+'; } }, set: v => { st.op = v; } },
        { l: 'First number', t: 'text', get: () => st.a, set: v => { st.a = v; } },
        { l: 'Second number', t: 'text', get: () => st.b, set: v => { st.b = v; } },
        { l: 'Mode', t: 'sel', o: [['steps', 'Step by step'], ['manual', 'Write and solve']], get: () => st.mode, set: v => { st.mode = v; } },
        { l: 'Division', t: 'sel', o: [['long', 'Long (DMSB)'], ['short', 'Short']], get: () => st.layout, set: v => { st.layout = v; } },
        { l: 'Addition exchange', t: 'sel', o: [['below', 'Below the answer line'], ['above', 'Above the numbers']], get: () => st.carry, set: v => { st.carry = v; } },
      ];
      const inputs = [];
      list.forEach(f => {
        const lab = document.createElement('label'); lab.appendChild(document.createTextNode(f.l + ' '));
        let inp;
        if (f.t === 'sel') { inp = document.createElement('select'); f.o.forEach(x => { const op = document.createElement('option'); op.value = x[0]; op.textContent = x[1]; inp.appendChild(op); }); }
        else { inp = document.createElement('input'); inp.type = 'text'; inp.size = 10; }
        inp.value = f.get();
        inp.addEventListener('change', () => { f.set(inp.value); rebuild(); draw(); });
        lab.appendChild(inp); row.appendChild(lab); inputs.push([inp, f]);
      });
      syncFields = () => inputs.forEach(([inp, f]) => { inp.value = f.get(); });
    }
    fields(); rebuild(); draw();
    if (fresh) q('.tc-set').open = true;
  }

  const X = window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    // the kit column method (tk/column.js) unless ⚙ "New tools (beta)" is off
    column: ['▦ Column method', c => (window.AwsajTK && window.AwsajTK.wants('column')) ? window.AwsajTK.open('column', c) : open('p-column', titleFor(c), c, column, 80, 60)],
  });
  // for testing: the worked model behind the tool
  window.AwsajToolsCol = { build, keys: ['column'], extra: X };
})();
