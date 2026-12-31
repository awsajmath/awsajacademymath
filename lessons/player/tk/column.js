/* Kit tool: column (Column method + − × ÷). Key and setup keys as before: { k: 'column', op: '+' | '-' | '−' | 'x' | '×' | '÷',
   a, b (or nums: [47, 38, 26], 3 to 6 numbers to add), mode: 'steps' | 'manual', layout: 'long' | 'short' (÷), carry: 'below' | 'above' (+), label }.
   The worked model (rows, steps, captions, squares) is the old tool's (toolscol.js build(): the school's words, DMSB, regroup /
   exchange, the placeholder 0); this file draws it in the kit: one digit per square, place headers, the step band, carries.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Steps mode: Next step / Back under the picture (or
   swipe the picture left / right), Show steps plays them; tap a digit = hide it (?) or show it; tap a heading = say what the
   place means. Manual mode ("Write it myself"): tap a square, then a digit on the big pad under the picture, Check.
   Behind the gear: Step by step | Write it myself, the sign, First / Second number − / +, Long | Short (÷), Regroup
   Below | Above (+). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size, icon } = TK.util;
  const C = 64, PAD = 6;
  const PV = { 7: ['TM', 'ten millions'], 6: ['M', 'millions'], 5: ['HTh', 'hundred thousands'], 4: ['TTh', 'ten thousands'], 3: ['Th', 'thousands'], 2: ['H', 'hundreds'], 1: ['T', 'tens'], 0: ['O', 'ones'], '-1': ['Tth', 'tenths'], '-2': ['Hth', 'hundredths'], '-3': ['Thth', 'thousandths'] };
  const GIVEN = new Set(['given', 'sign', 'ph', 'rlbl']);
  const SYM = { '+': '+', '-': '−', x: '×', '÷': '÷' };
  const r1 = v => Math.round(v * 10) / 10;
  const keyOf = (r, c, pre) => r + ',' + c + ',' + (pre ? 1 : 0);
  function normOp(o) {
    const s = String(o == null ? '+' : o).trim().toLowerCase();
    return ['-', '−', '–', 'minus', 'subtract'].includes(s) ? '-' : ['x', '×', '*', 'times', 'multiply'].includes(s) ? 'x' : ['÷', '/', 'divide'].includes(s) ? '÷' : '+';
  }
  // the worked model, cached per problem
  function model(ctx) {
    const s = ctx.s, sig = JSON.stringify([s.op, s.a, s.b, s.more, s.mode, s.layout, s.carry]);
    if (ctx._sig === sig) return ctx._m;
    ctx._sig = sig; ctx._m = null; ctx._err = '';
    const B = window.AwsajToolsCol && window.AwsajToolsCol.build;
    if (!B) { ctx._err = 'The column method is still loading.'; return null; }
    try { ctx._m = B({ op: s.op, a: s.a, b: s.b, more: s.more, mode: s.mode, layout: s.layout, carry: s.carry }); }
    catch (e) { ctx._err = /\?/.test(String(s.a) + String(s.b)) ? 'This problem has a missing digit (?). Tap the numbers at the top to type them.' : (e.user ? e.message : 'This problem cannot be shown.'); }
    return ctx._m;
  }
  // m._rh: the rows grow taller (up to 1.5 times) in a tall room, the digits with them (Tim, 4 Dec: the picture fills the area)
  function geom(m) {
    let y = PAD; const Y = [], H = [], k = m._rh || 1;
    m.rows.forEach(r => { const h = (r.h === 'head' ? C * 0.72 : r.h === 'small' ? C * 0.56 : C) * k; Y.push(y); H.push(h); y += (r.h === 'head' ? h + 6 : h); });
    return { Y, H, W: PAD * 2 + (m.left + m.ncol) * C, Ht: y + PAD, X: c => PAD + (c + m.left) * C, small: r => m.rows[r].h === 'small' };
  }
  const boxOf = (it, g) => { const x = g.X(it.c), y = g.Y[it.r], h = g.H[it.r]; return it.pre ? [x + 2, y + 2, C * 0.34, h * 0.46] : [x + 3, y + 3, C - 6, h - 6]; };
  function textOf(it, g, preAt) {
    const x = g.X(it.c), y = g.Y[it.r], h = g.H[it.r], small = g.small(it.r), f = Math.min(1.3, h / C);
    if (it.pre) return [x + C * 0.19, y + h * 0.26, small ? h * 0.42 : C * 0.3 * f];
    const shift = preAt[it.r + ',' + it.c] ? C * 0.09 : 0;
    return [x + C / 2 + shift, y + h / 2 + (small ? 0 : 1), small ? Math.min(h * 0.72, C * 0.5) : C * 0.62 * f];
  }
  const T = (x, y, s, sz, cls) => `<text x="${r1(x)}" y="${r1(y)}" font-size="${r1(sz)}" font-weight="700" text-anchor="middle" dominant-baseline="central" class="${cls}" pointer-events="none">${esc(s)}</text>`;
  const cross = (t, it, i) => { const w = t[2] * 0.36 * Math.max(1, String(it.t).length), hh = t[2] * 0.42; return `<line class="cm-x"${i != null ? ` data-x="${i}"` : ''} x1="${r1(t[0] - w)}" y1="${r1(t[1] + hh)}" x2="${r1(t[0] + w)}" y2="${r1(t[1] - hh)}" stroke-width="${t[2] > 30 ? 4 : 2.5}"/>`; };

  /* ---------------- Show me (22 Dec): the written method worked through with the problem's own numbers, one move a step.
     The picture is the worked model at step k (S.k); only the words are written here.
       +  line up · each place, ones first, the small 1 when 10 are exchanged · the answer
       −  line up · exchange (through 0s too) · each place · the answer
       ×  line up · each digit · the 0 for the tens · add the rows · the answer
       ÷  Divide, Multiply, Subtract, Bring down, one move a step (or short division) · the answer
     A missing number (60 + ? = 100) is found with the opposite sum (100 − 60). No plan when the set-up is not the problem's. */
  const E0 = () => TK.EQ, OPQ = { '+': '+', '-': '-', '*': 'x', '/': '÷' }, WORD = { '+': 'plus', '-': 'take away', x: 'times', '÷': 'divided by' };
  const eqN = (x, y) => Math.abs(x - y) < 1e-6, numV = v => +String(v).replace(/,/g, '');
  const AN = x => `<span class="dm-a">${x}</span>`, GV = x => `<span class="dm-y">${x}</span>`;
  const sh = v => { const [i, f] = String(v).replace(/,/g, '').split('.'); return i.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (f ? '.' + f : ''); };
  const calc = (op, a, b) => op === '+' ? a + b : op === '-' ? a - b : op === 'x' ? a * b : Math.floor(a / b);
  const clean = v => String(+(+v).toFixed(6));
  const mk = (op, a, b, o) => { a = numV(a); b = numV(b); const f = v => (String(v).split('.')[1] || '').length, I = v => String(Math.floor(v)).length;
    if (![a, b].every(v => Number.isFinite(v) && v >= 0)) return null;
    if (op === 'x' && (f(a) || f(b))) { if (f(b)) [a, b] = [b, a]; if (f(b) || b > 9 || f(a) > 3 || I(a) > 3) return null; }      // 2.83 × 3
    else if (op === '÷' && f(a)) { const v = r => +(+r).toFixed(6); if (f(b) || b < 2 || b > 9 || f(a) > 3 || I(a) > 3 || f(v(a / b)) > 3 || !(a > 0)) return null; return Object.assign({ op, a, b, r: v(a / b) }, o || {}); }      // 8.46 ÷ 2
    else if (op === 'x' || op === '÷') { if (f(a) || f(b)) return null; if (op === 'x' && I(b) > I(a)) [a, b] = [b, a]; if (op === 'x' && (I(a) > 5 || I(b) > 3)) return null; if (op === '÷' && (!b || I(b) > 2 || I(a) > 6 || a < b)) return null; }
    else if (f(a) > 3 || f(b) > 3 || I(a) > 7 || I(b) > 7 || (op === '-' && b > a)) return null;
    return Object.assign({ op, a, b, r: +calc(op, a, b).toFixed(6) }, o || {}); };
  // the sum of this problem: the set-up's own when the problem has its numbers, else the sum in the words
  function sumOf0(c, P) {
    const op = normOp(c.op), T = String(P.text || '').replace(/(\d),(?=\d{3})/g, '$1'), ex = P.ex, xa = P.exA, ans = (P.ans || []).filter(Number.isFinite); let own = null;
    const inT = v => new RegExp(String(+v).replace('.', '\\.') + '(?!\\d|\\.\\d)').test(T) || (P.gives || []).some(x => eqN(x, v)) || (own && (T.includes(String(own.a) + String(own.b)) || T.includes(run(c.a) + run(c.b))));      // "HTO10045−": the columns run together
    const run = v => String(v).replace(/[.,]/g, ''), same = (x, y) => numV(x) === numV(y);
    // the answer is the first or the last number of the answer line ("35 + 65 = 100, so 65"); r: the remainder stays out of it
    // the multiplication in the words that an adjust sum works out (5,100 − 51 for 51 × 99)
    const T2 = z => { const q = (z.op === '-' || z.op === '+') && [...T.matchAll(/(\d+) × (\d+)/g)].find(q => q[1] * q[2] === z.r && [z.a, z.b].includes(+q[1])); return q ? [q[1], q[2]] : null; };
    const okA = z => !ans.length || ans.some(x => eqN(x, z.find != null ? z.find : z.r)) ? z : null;
    if (c.a == null || c.b == null || /\?/.test(String(c.a) + c.b)) return missing() || null;
    own = mk(op, c.a, c.b); if (own && op !== 'x') { own.a = numV(c.a); own.b = numV(c.b); }
    const m = missing(); if (m) return m;
    // "5 × 3 = 15. Use it to work out 0.5 × 3 and 0.05 × 3": the first one asked
    if (op === 'x') { const u = T.match(/use (?:it|this|that)[^?]*?(\d*\.\d+) × (\d)(?!\d|\.)/i), z = u && mk('x', u[1], u[2]); if (z) return z; }
    if (own && !ans.length && T2(own)) return Object.assign(own, { adj: T2(own) });
    if (ex && ex.a != null && ex.b != null) {
      const o2 = OPQ[ex.op], hit = own && o2 === op && (same(c.a, ex.a) && same(c.b, ex.b) || (op !== '-' && op !== '÷' && same(c.a, ex.b) && same(c.b, ex.a)));
      if (hit) return okA(own) || (ex.r != null && !eqN(ex.r, own.r) ? own : null);           // "65 − 29 = 44. What mistake?" is worked out: 36
      if (own && ans.length && okA(own) && [own.a, own.b].every(v => inT(v) || ans.some(x => eqN(x, v)))) return Object.assign(own, { adj: T2(own) });      // "37 × 99 = 3,700 − 37 = 3,663"
      const e2 = mk(o2, ex.a, ex.b); if (e2 && ex.r == null && (T.match(/=/g) || []).length <= 1 && okA(e2)) return e2;
      if (!own || !(inT(own.a) && inT(own.b))) return null;
    }
    if (!own) return null;
    if (ans.length) {
      if (okA(own) && [own.a, own.b].every(v => inT(v) || ans.some(x => eqN(x, v)))) return own;
      if (okA(own) && /estimat|round|about|nearest/i.test(T)) return own;
      // the answer is one of the two numbers (28 dh, pays 100 dh: + 28 72): the missing part, the total take away the other
      if (op === '+' && !inT(own.b) && inT(own.a) && ans.some(x => eqN(x, own.b))) return mk('-', own.r, own.a);
      if (op === '+' && !inT(own.a) && inT(own.b) && ans.some(x => eqN(x, own.a))) return mk('-', own.r, own.b);
      return null;
    }
    // no answer in the page's data: only when both numbers are in the words
    return inT(own.a) && inT(own.b) && (own.a !== own.b || T.split(String(own.a)).length > 2) ? own : null;
    function missing() {
      const go = (o, a, b, line) => { const z = mk(o, a, b, { line }); if (!z || (o === '÷' && z.a % z.b)) return null; z.find = z.r; return !ans.length || ans.some(x => eqN(x, z.r)) ? z : null; };
      if (ex && ex.miss === 'b' && ex.r != null) return ex.op === '+' ? go('-', ex.r, ex.a, [ex.a, '+', null, ex.r]) : ex.op === '-' ? go('-', ex.a, ex.r, [ex.a, '-', null, ex.r]) : ex.op === '*' ? go('÷', ex.r, ex.a, [ex.a, '*', null, ex.r]) : go('÷', ex.a, ex.r, [ex.a, '/', null, ex.r]);
      if (!ex && xa && xa.r != null) return xa.op === '+' ? go('-', xa.r, xa.b, [null, '+', xa.b, xa.r]) : xa.op === '-' ? go('+', xa.r, xa.b, [null, '-', xa.b, xa.r]) : xa.op === '*' ? go('÷', xa.r, xa.b, [null, '*', xa.b, xa.r]) : go('x', xa.r, xa.b, [null, '/', xa.b, xa.r]);
      return null;
    }
  }
  const DG = (v, p) => { const [i, f = ''] = String(v).split('.'); return p >= 0 ? (p < i.length ? +i[i.length - 1 - p] : null) : (-p - 1 < f.length ? +f[-p - 1] : null); };
  const plN = (n, p) => `${n} ${n === 1 ? PV[p][1].replace(/s$/, '') : PV[p][1]}`, one1 = p => PV[p][1].replace(/s$/, '');
  const andL = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const q1 = x => x === 1 ? 'a small 1' : `a small ${x}`;
  // the words and the model step of each move: [{ k, say, look }]; look(item): the digits this move reads (ringed first)
  // the exchange on its own click (Tim, 23 Dec): the sum first, with nothing written yet; then the digit and the small number
  const exLine = (t, nc, p) => `${t} ${PV[p][1]} make ${plN(nc, p + 1)} and ${plN(t % 10, p)}.<br>Write ${t % 10}. Exchange ${nc * 10} ${PV[p][1]} for ${plN(nc, p + 1)}: ${q1(nc)}.`;
  const splitEx = L => L && L.flatMap((x, i) => x.two && i ? [Object.assign({}, x, { k: L[i - 1].k, say: x.two[0], two: null, half: true }), Object.assign({}, x, { say: x.two[1], two: null, look: null, hl: x.hl || x.look })] : [x]);
  // what a step works with, lit on the picture from the moment it asks: band = the whole column (+ and −), hl = its own digits (× and ÷)
  const LIT = st => ({ hk: st.k, half: !!st.half, band: st.band, hl: st.hl || st.look });
  const underOf = p => 'Write ones under ones' + (p > 1 ? ', tens under tens, and so on.' : p > 0 ? ', tens under tens.' : '.');
  function moves(z, m, s0) {
    if (z.nums) return movesN(z, m);
    const L = [], { op } = z, A = String(s0.a).replace(/,/g, ''), B = String(s0.b).replace(/,/g, ''), F = Math.max(...[A, B].map(v => (v.split('.')[1] || '').length));
    const col = p => m.pv.indexOf(p), IA = A.split('.')[0].length, IB = B.split('.')[0].length;
    let k = 0; const inCol = c => it => it.c === c && ['given', 'ph', 'work'].includes(it.k);
    if (op === '+' || op === '-') {
      const pmax = Math.max(IA, IB) - 1, d = (v, p) => DG(v, p) != null ? DG(v, p) : p < 0 ? 0 : null;
      const under = underOf(pmax);
      L.push({ k: 0, say: F ? `${under}<br>Line up the decimal points.` : under });
      if ((A.split('.')[1] || '').length !== (B.split('.')[1] || '').length) { k++; L.push({ k, say: `Write 0 in ${Math.abs((A.split('.')[1] || '').length - (B.split('.')[1] || '').length) > 1 ? 'each' : 'the'} empty decimal place.<br>It does not change the number.` }); }
      if (op === '+') {
        let c = 0;
        for (let p = -F; p <= pmax; p++) {
          k++; const ds = [d(A, p), d(B, p)].filter(x => x != null), ps = c ? ds.concat(c) : ds, t = ps.reduce((x, y) => x + y, 0), nc = Math.floor(t / 10), end = p === pmax;
          let say = ps.length > 1 ? `Add the ${PV[p][1]}: ${ps.join(' + ')} = ${t}.` : `${cap(PV[p][1])}: there is only ${t}.`;
          const two = nc && !end && [say, `${t} ${PV[p][1]} make 1 ${one1(p + 1)} and ${plN(t % 10, p)}.<br>Write ${t % 10}. Exchange 10 ${PV[p][1]} for 1 ${one1(p + 1)}: ${q1(1)}.`];
          if (two) say += '<br>' + two[1];
          else if (nc) { k++; say += `<br>Write ${t}.`; } else say += `<br>Write ${t}.`;
          L.push({ k, say, two, look: inCol(col(p)), band: col(p) }); c = nc;
        }
      } else {
        const val = {}; for (let p = -F; p <= pmax; p++) val[p] = d(A, p) || 0;
        const Rn = Math.round(z.r * Math.pow(10, F)), topNZ = String(Rn).length - 1 - F;
        for (let p = -F; p <= pmax; p++) {
          const bd = d(B, p);
          if (bd != null && val[p] < bd) {
            k++; let q = p + 1; while (q <= pmax && val[q] === 0) q++; if (q > pmax) return null;
            for (let g = q; g > p; g--) {
              k++; val[g] -= 1; val[g - 1] += 10; const first = g === q;
              let say = '';
              if (first) say = `${cap(PV[p][1])}: we can't take ${bd} from ${val[p] - (g - 1 === p ? 10 : 0)}.` + (q > p + 1 ? ` There are no ${PV[p + 1][1]}.` : '') + '<br>';
              say += `Exchange 1 ${one1(g)} for 10 ${PV[g - 1][1]}. Now ${plN(val[g - 1], g - 1)}.`;
              L.push({ k, say, look: first ? inCol(col(p)) : null });
            }
          }
          const r = val[p] - (bd || 0), lead = r === 0 && p > Math.max(topNZ, 0); k++;
          if (bd == null && lead) continue;                 // 0 left in front (100 − 45): nothing is written
          L.push({ k, look: inCol(col(p)), band: col(p), say: bd == null ? `${cap(PV[p][1])}: nothing to take away.<br>Write ${r}.` : `Subtract the ${PV[p][1]}: ${val[p]} − ${bd} = ${r}.<br>` + (lead ? 'We do not write 0 at the front.' : `Write ${r}.`) });
        }
      }
    } else if (op === 'x' && F) {
      // a decimal times one digit: each place in turn (hundredths, tenths, ones), then the point straight down
      if (/\./.test(B) || IB > 1) return null; const D = A.replace('.', ''), bj = +B; let c = 0;
      L.push({ k: 0, say: `Write ${sh(A)}. Write ${B} under the last digit.` });
      for (let i = 0; i < D.length; i++) {
        k++; const ad = +D[D.length - 1 - i], p = i - F, t = ad * bj + c, nc = Math.floor(t / 10), end = i === D.length - 1, cc = c;
        const s1 = `Multiply the ${PV[p][1]}: ${ad} × ${bj} = ${ad * bj}.` + (c ? ` Add the small ${c}: ${t}.` : ''), two = !end && nc && [s1, exLine(t, nc, p)], say = s1 + '<br>' + (two ? two[1] : `Write ${t}.`);
        L.push({ k, say, two, look: it => (it.r === 1 && it.c === m.ncol - 1 - i) || (it.r === 2 && it.k === 'given') || (cc && it.r === 3 && it.c === m.ncol - 1 - i) }); c = nc;
      }
      k++; L.push({ k, say: `Put the decimal point in the answer.<br>It goes straight down.` });
    } else if (op === 'x') {
      const big = IB > 1; L.push({ k: 0, say: big ? underOf(IB - 1) : 'Write ones under ones.' });
      const rowB = it => it.r === 2 && it.k === 'given';
      for (let j = 0; j < IB; j++) {
        const bj = DG(B, j); let c = 0;
        if (j) { k++; L.push({ k, say: `Now multiply by the ${bj} in the ${PV[j][1]}: ${sh(bj * Math.pow(10, j))}.<br>Write 0 in the ${andL([...Array(j)].map((_, g) => PV[g][1]))} place${j > 1 ? 's' : ''} first.`, look: it => rowB(it) && it.c === col(j) }); }
        for (let i = 0; i < IA; i++) {
          k++; const ad = DG(A, i), t = ad * bj + c, nc = Math.floor(t / 10), end = i === IA - 1, at = i + j;
          let say = j ? `${plN(ad, i)} × ${plN(bj, j)} = ${plN(ad * bj, at)}.` : i ? `Multiply the ${PV[i][1]}: ${ad} × ${bj} = ${ad * bj}.` : `Multiply the ones: ${ad} × ${bj} = ${t}.`;
          if (c) say += ` Add the small ${c}: ${j ? plN(t, at) : t}.`;
          const two = !end && nc && [say, exLine(t, nc, at)]; say += '<br>' + (two ? two[1] : `Write ${t}.`);
          if (end && big) { k++; say += ` So ${sh(A)} × ${sh(bj * Math.pow(10, j))} = ${sh(+A * bj * Math.pow(10, j))}.`; }
          const cc = c, rC = 3 + 2 * j; L.push({ k, say, two, look: it => (it.r === 1 && it.c === col(i)) || (rowB(it) && it.c === col(j)) || (cc && it.r === rC && it.c === col(at)) });
          c = nc;
        }
      }
      // the rows are added place by place, ones first, as any other sum
      if (big) {
        const parts = [...Array(IB)].map((_, j) => String(+A * DG(B, j) * Math.pow(10, j))), top = Math.max(...parts.map(x => x.length)) - 1, L1 = []; let kk = k + 1, c = 0;
        for (let p = 0; p <= top; p++) {
          kk++; const ds = parts.map(x => DG(x, p)).filter(x => x != null), ps = c ? ds.concat(c) : ds, t = ps.reduce((x, y) => x + y, 0), nc = Math.floor(t / 10), end = p === top;
          let say = (p ? '' : 'Now add the rows.<br>') + (ps.length > 1 ? `Add the ${PV[p][1]}: ${ps.join(' + ')} = ${t}.` : `${cap(PV[p][1])}: there is only ${t}.`); const two = nc && !end && [say, exLine(t, nc, p)];
          if (two) say += '<br>' + two[1]; else { if (nc) kk++; say += `<br>Write ${t}.`; }
          const on = it => it.c === col(p) && it.r > 3 && (it.r <= 2 + 2 * IB ? it.r % 2 === 0 : it.r === 4 + 2 * IB || it.k === 'ans'); L1.push({ k: kk, say, two, hl: on }); c = nc;
        }
        if (kk === m.steps.length - 2 && L.length + L1.length <= 22) { L.push(...L1); k = kk; }
        else { k = m.steps.length - 2; L.push({ k, say: `Add the rows, ones first.<br>${parts.map(sh).join(' + ')} = ${sh(z.r)}.`, slow: true }); }
      }
    } else {
      const d = z.b, D = m.DD || A, n = D.length, rD = m.bracket.r, dv = it => it.r === rD && it.c < 0;
      if (m.DD) {
        // a decimal shared by one digit: each place in turn, the point straight up, what is left is exchanged for the next place
        const pt = A.split('.')[0].length, F0 = A.split('.')[1].length; L.push({ k: 0, say: `Write ${sh(A)} inside and ${d} outside.` }); k++; L.push({ k, say: 'Put the decimal point on top first.<br>It goes straight up.' });
        let rem = 0, st = false; for (let i = 0; i < n; i++) {
          k++; const p = pt - 1 - i, cur = rem * 10 + +D[i], q = Math.floor(cur / d), r = cur % d, more = i < n - 1, w0 = !q && !st && p > 0;
          let say = ''; if (q) st = true;
          const s0q = say; say += q ? `${cap(plN(cur, p))} ÷ ${d} = ${plN(q, p)}${r ? `, ${r} left` : ''}.<br>Write ${q} on top.` : `${cap(PV[p][1])}: ${d} does not go into ${cur}.${w0 ? '' : '<br>Write 0 on top.'}`;
          const pad = r && more && p - 1 < -F0;
          const ex = r && more ? `${pad ? `Write a 0 in the ${PV[p - 1][1]}: ${sh(A)} does not change. ` : ''}Exchange ${plN(r, p)} for ${r * 10} ${PV[p - 1][1]}${+D[i + 1] ? `: ${r * 10 + +D[i + 1]} ${PV[p - 1][1]}` : ''}.` : '', two = ex && q && [s0q + `${cap(plN(cur, p))} ÷ ${d} = ${plN(q, p)}, ${r} left.`, `Write ${q} on top.<br>${ex}`]; if (ex) say += ' ' + ex;
          L.push({ k, say, two, look: it => dv(it) || (it.r === rD && it.c === i) }); rem = r;
        }
      } else if (s0.layout === 'short') {
        L.push({ k: 0, say: `Write ${sh(A)} inside and ${d} outside.<br>Divide one digit at a time, from the left.` });
        let rem = 0, st = false;
        for (let i = 0; i < n; i++) {
          k++; const cur = rem * 10 + +D[i], q = Math.floor(cur / d), r = cur % d, more = i < n - 1;
          let say, two; if (!q && !st && more) say = `${d} does not go into ${cur}.<br>Write a small ${r} by the ${D[i + 1]}. Now read ${r}${D[i + 1]}.`;
          else { st = true; say = `How many ${d}s in ${cur}? ${q}${r ? `, and ${r} left` : ''}.<br>Write ${q} on top.` + (more && r ? ` Write a small ${r} by the ${D[i + 1]}: ${r}${D[i + 1]}.` : ''); if (more && r) two = [`How many ${d}s in ${cur}? ${q}, and ${r} left.`, `Write ${q} on top.<br>${r} left: write a small ${r} by the ${D[i + 1]}. Now read ${r}${D[i + 1]}.`]; }
          L.push({ k, say, two, look: it => dv(it) || (it.r === rD && it.c === i) }); rem = r;
        }
      } else {
        L.push({ k: 0, say: `Write ${sh(A)} inside and ${d} outside.<br>We divide, multiply, subtract, bring down.` });
        let e = 0, cur = +D[0], row = rD, c0 = 0; while (cur < d && e < n - 1) { e++; cur = cur * 10 + +D[e]; }
        const W = x => `<b>${x}</b>`, now = (r0, a, b) => it => dv(it) || (it.r === r0 && it.c >= a && it.c <= b && it.k !== 'sign');
        if (e) { k++; L.push({ k, say: `${d} does not go into ${D.slice(0, e)}.<br>Look at the first ${e + 1} digits: ${cur}.`, look: now(rD, 0, e) }); }
        for (;;) {
          const q = Math.floor(cur / d), more = e < n - 1; k++;
          L.push({ k, say: `${W('Divide:')} how many ${d}s in ${cur}? ${q}.<br>Write ${q} on top, in the ${PV[n - 1 - e][1]}.`, look: now(row, c0, e) });
          if (!q) { if (!more) break; k++; { const r0 = row, a = c0, b = e + 1; L.push({ k, say: `${W('Bring down')} the ${D[e + 1]}.<br>Now we have ${cur * 10 + +D[e + 1]}.`, hl: it => it.k !== 'sign' && (it.r === rD && it.c === b || it.r === r0 && it.c >= a && it.c <= b) }); } cur = cur * 10 + +D[e + 1]; e++; continue; }
          const pr = q * d, df = cur - pr, qe = e; k++;
          L.push({ k, say: `${W('Multiply:')} ${q} × ${d} = ${pr}.<br>Write ${pr} under ${cur}.`, look: it => dv(it) || (it.r === 1 && it.c === qe) });
          k++; const rM = m.items.find(it => it.s === k - 1 && it.k === 'work').r;
          const r0 = row, a = c0, b = e; L.push({ k, say: `${W('Subtract:')} ${cur} − ${pr} = ${df}.`, hl: it => it.k !== 'sign' && it.c >= a && it.c <= b && (it.r === r0 || it.r === rM) });
          if (!more) break;
          k++; L.push({ k, say: `${W('Bring down')} the ${D[e + 1]}.<br>Now we have ${df * 10 + +D[e + 1]}.`, hl: it => it.c >= 0 && (it.r === rD && it.c === b + 1 || it.r === rM + 1 && it.c <= b + 1) });
          row = rM + 1; c0 = e - String(df).length + 1; cur = df * 10 + +D[e + 1]; e++;
        }
      }
      k++;                                                    // the remainder's own model step is part of the answer step
    }
    k++; if (op === 'x' && IB > 1) k = m.steps.length - 1;
    return k === m.steps.length - 1 ? L : null;
  }
  /* 3 to 6 numbers in one sum (23 Dec): 47 + 38 + 26. Every place is added in one go, ones first; the tens made are written small
     and added with the next place. z.nums keeps the numbers as the problem writes them (4.50 keeps its 0). */
  const numsOf = s => [s.a, s.b].concat(s.more || []), dgt = v => String(v).replace(/,/g, '');
  function sumN(c, P) {
    const L = (Array.isArray(c.nums) ? c.nums : []).map(dgt); if (L.length < 3 || L.length > 6 || L.some(v => !/^\d+(\.\d+)?$/.test(v))) return null;
    const T = String((P && P.text) || '').replace(/(\d),(?=\d{3})/g, '$1'), w = T.match(/\d+(?:\.\d+)?(?:\s*\+\s*\d+(?:\.\d+)?){2,5}(?![\d.]*\d)/), W = w && w[0].split('+').map(x => x.trim());
    const all = T.match(/\d+(?:\.\d+)?/g) || [], left = all.map(Number), has = v => { const i = left.findIndex(x => eqN(x, +v)); if (i < 0) return false; left.splice(i, 1); return true; };
    const nums = W || (L.every(has) ? L : null); if (!nums || nums.some(v => (v.split('.')[1] || '').length > 3 || v.split('.')[0].length > 7)) return null;
    return { op: '+', nums, r: +nums.reduce((t, v) => t + +v, 0).toFixed(6) };
  }
  function movesN(z, m) {
    const N = z.nums, F = Math.max(...N.map(v => (v.split('.')[1] || '').length)), pmax = Math.max(...N.map(v => v.split('.')[0].length)) - 1, L = [], col = p => m.pv.indexOf(p);
    let k = 0, c = 0; const under = underOf(pmax);
    L.push({ k: 0, say: F ? `${under}<br>Line up the decimal points.` : under });
    if (N.some(v => (v.split('.')[1] || '').length !== F)) { k++; L.push({ k, say: 'Write 0 in each empty decimal place.<br>It does not change the number.' }); }
    for (let p = -F; p <= pmax; p++) {
      k++; const ds = N.map(v => DG(v, p) != null ? DG(v, p) : p < 0 ? 0 : null).filter(x => x != null), t = ds.reduce((x, y) => x + y, 0) + c, nc = Math.floor(t / 10), end = p === pmax, w = PV[p][1];
      let say = c ? `Add the ${w}: ${ds.concat(c).join(' + ')} = <b>${t}</b>.` : ds.length > 1 ? `Add the ${w}: ${ds.join(' + ')} = <b>${t}</b>.` : `${cap(w)}: there is only ${t}.`;
      const two = nc && !end && [say, exLine(t, nc, p)]; if (two) say += '<br>' + two[1];
      else { if (nc) k++; say += `<br>Write ${t}.`; }
      L.push({ k, say, two, band: col(p), look: it => it.c === col(p) && ['given', 'ph', 'work'].includes(it.k) }); c = nc;
    }
    return k + 1 === m.steps.length - 1 ? L : null;
  }
  const cap = t => t[0].toUpperCase() + t.slice(1);
  function whyOf(z, s0) {
    const { op, a, b, r } = z, f = x => sh(clean(x));
    { const w = (op === '+' || op === '-') && E0().placeWhy(op, [f(a), f(b)]); if (w) return w; }
    if (op === '+') return `Check: ${f(r)} − ${f(b)} = ${f(a)}.`;
    if (op === '-') return `Check: ${f(r)} + ${f(b)} = ${f(a)}.`;
    if (op === '÷') { const re = /\./.test(String(a)) || z.lead ? 0 : a % b; if (re) return `${b} equal groups of ${f(r)} make ${f(a - re)}. The ${re} left ${re > 1 ? 'are' : 'is'} too few to share.`; return `Check: ${b} × ${f(r)}${re ? ` + ${re}` : ''} = ${f(a)}.`; }
    if (/\./.test(String(a))) { const F = String(a).split('.')[1].length, p = PV[-F][1]; return `${f(a)} is ${f(Math.round(a * Math.pow(10, F)))} ${p}. `+ `${f(Math.round(a * Math.pow(10, F)))} ${p} × ${b} = ${f(Math.round(r * Math.pow(10, F)))} ${p}.`; }
    const n = +s0.a, k = +s0.b, big = String(k).length > 1 ? k : n, sm = big === k && String(k).length > 1 ? n : k, P = [...String(big)].map((d, i, A) => +d * Math.pow(10, A.length - 1 - i)).filter(Boolean);
    return P.length > 1 ? `${andL(P.map(x => `${f(x)} × ${f(sm)}`))}: ${P.map(x => f(x * sm)).join(' + ')} = ${f(r)}.` : `${f(a)} × ${f(b)} means ${f(a)} equal groups of ${f(b)}.`;
  }
  // the page's own reading: the words with [answers] and {choices}, the answer line, the picture's words
  function readP() { const el = TK.probEl && TK.probEl(); if (!el || !TK.FracShow) return null; const Q = TK.FracShow.read(el), t = x => String(x || '').replace(/★+/g, ' ').replace(/(\d),(?=\d{3}(?!\d))/g, '$1').replace(/[−–]/g, '-').replace(/\s+/g, ' ').trim(); return { q: t(Q.q), A: t(Q.A), pic: Q.pic.map(t) }; }
  const sum2 = (op, a, b) => ({ op, a: clean(a), b: clean(b), r: +calc(op, a, b).toFixed(6) });
  /* sums the first reading cannot place (22 Dec): a known fact used for 2.4 ÷ 2 or 1,515 ÷ 5, more than 2 numbers added (the
     first sum is worked first), a whole take away 2 parts, missing angles (180 take away), the sides of a regular shape,
     a unit changed before two amounts are compared. z.pre: sums shown worked first; z.lead / z.tail: words before / after */
  function sumMore(c, P) {
    const Z = readP(); if (!Z) return null; const { q, A } = Z, op = normOp(c.op), all = q + ' ' + A; let m; const own = c.a != null && c.b != null ? mk(op, c.a, c.b) : null;
    if ((m = q.match(/^(\d+) ÷ (\d) = (\d+)\. (?:use|what)/i)) && m[1] / m[2] === +m[3]) {
      const L = [...q.matchAll(/(\d+(?:\.\d+)?) ÷ (\d) = \[(\d+(?:\.\d+)?)\]/g)].filter(x => x[2] === m[2]); if (!L.length || L.some(x => !eqN(x[1] / x[2], +x[3]))) return null;
      const dec = L.some(x => /\./.test(x[1])), w = dec ? L[0] : L[L.length - 1], z = mk('÷', w[1], w[2]), rest = L.filter(x => x !== w); if (!z) return null;
      z.short = 1; z.lead = `We know ${m[1]} ÷ ${m[2]} = ${m[3]}. Work out ${sh(w[1])} ÷ ${m[2]}.`; z.tail = rest.map(x => `${sh(x[1])} ÷ ${x[2]} = ${AN(sh(x[3]))}`).join('. ') + (rest.length ? '.' : ''); z.why = `Each one uses the fact ${m[1]} ÷ ${m[2]} = ${m[3]}. The digits move places.`; return z;
    }
    if ((m = q.match(/(\d+(?:\.\d+)?(?: \+ \d+(?:\.\d+)?){2,4}) =(?: \[(\d+(?:\.\d+)?)\])?/))) {
      const n = m[1].split(' + ').map(Number), t = +n.reduce((x, y) => x + y, 0).toFixed(6), a = m[2] || (A.match(/^(\d+(?:\.\d+)?)/) || [])[1]; if (a == null || !eqN(+a, t)) return null;
      const pre = []; let s = n[0]; for (let i = 1; i < n.length - 1; i++) { const x = sum2('+', s, n[i]); pre.push(Object.assign(x, { say: `${i === 1 ? 'Add 2 numbers first' : 'Add the next number'}: ${sh(x.a)} + ${sh(x.b)} = <b>${sh(clean(x.r))}</b>.` })); s = x.r; }
      const z = mk('+', s, n[n.length - 1]); return z && Object.assign(z, { pre, lead: `Now add ${sh(clean(n[n.length - 1]))}.`, tail: `${n.map(x => sh(clean(x))).join(' + ')} = ${AN(sh(clean(t)))}.` });
    }
    if (!own) return null; const nums = Z.pic.join(' ').match(/\d+(?:\.\d+)?/g) || [], G = nums.map(Number);
    if (op === '-' && /missing part/i.test(q) && G.length === 3 && G[0] === own.a && G[1] + G[2] === own.b && A.startsWith(String(own.r))) return Object.assign(own, { pre: [Object.assign(sum2('+', G[1], G[2]), { say: `Add the 2 parts we know: ${sh(G[1])} + ${sh(G[2])} = <b>${sh(own.b)}</b>.` })], lead: `Take them away from the whole, ${sh(own.a)}.` });
    // money in, then money out ("get QR 43.75 and QR 28.50, spend QR 35.50"): add first, then subtract
    if (op === '-' && (m = String((P && P.text) || '').replace(/(\d),(?=\d{3})/g, '$1').match(/get QR (\d+(?:\.\d+)?) and QR (\d+(?:\.\d+)?), spend QR (\d+(?:\.\d+)?)/i)) && eqN(+m[1] + +m[2], own.a) && eqN(+m[3], own.b)) return Object.assign(own, { pre: [Object.assign(sum2('+', +m[1], +m[2]), { say: `Get means add: ${sh(m[1])} + ${sh(m[2])} = <b>${sh(numV(c.a).toFixed(2))}</b>.` })], lead: `Spend means subtract. Take away ${sh(m[3])}.` });
    if (op === '÷' && (m = q.match(/regular (triangle|square|pentagon|hexagon|octagon)\b.*perimeter of (\d+)/i))) { const s = { triangle: 3, square: 4, pentagon: 5, hexagon: 6, octagon: 8 }[m[1].toLowerCase()]; return s === own.b && +m[2] === own.a && own.a % own.b === 0 && all.includes(String(own.r)) ? Object.assign(own, { lead: `A regular ${m[1].toLowerCase()} has ${s} equal sides. Share ${own.a} into ${s}.`, tail: `1 side is ${AN(own.r)}.` }) : null; }
    if (op === '÷' && (m = q.match(/(\d+(?:\.\d+)?) ÷ (\d*\.\d+)(?! \{)/)) && !/true or false/i.test(q)) { const k = own.b / +m[2]; return [10, 100, 1000].some(x => eqN(x, k)) && eqN(m[1] * k, own.a) && own.a % own.b === 0 && new RegExp(`(?<![\\d.])${own.r}(?![\\d.])`).test(all) ? Object.assign(own, { lead: `Make both numbers ${sh(clean(k))} times as large: ${m[1]} ÷ ${m[2]} is the same as ${sh(own.a)} ÷ ${own.b}.`, tail: `${m[1]} ÷ ${m[2]} = ${AN(sh(own.r))}.`, why: 'Both numbers grow the same number of times, so the answer stays the same.' }) : null; }
    if (op === '÷' && (m = q.match(/\b(?:(twice|double)|(\d) times) as (\w+) as\b/i)) && (m[1] ? 2 : +m[2]) === own.b && (Z.A + q).includes(String(own.r)) && q.includes(String(own.a))) return Object.assign(own, { lead: `${sh(own.a)} is ${own.b} equal parts. Find 1 part: ${sh(own.a)} ÷ ${own.b}.` });
    if (op === 'x' && (m = q.match(/(\d+) (\w+) \[[^\]]*\] (\d+) (\w+)/)) && /<, > or =/.test(q) && +m[1] === own.a) { const d = own.r - m[3], s = d > 0 ? '>' : d < 0 ? '<' : '=', one = m[2].replace(/s$/, ''); return A.trim()[0] === s && A.includes(`${own.a} ${m[2]} = ${own.r} ${m[4]}`) ? Object.assign(own, { lead: `1 ${one} is ${own.b} ${m[4]}. Change ${m[1]} ${m[2]} to ${m[4]}.`, tail: `${sh(own.r)} ${d ? `is ${d > 0 ? 'more' : 'less'} than` : 'equals'} ${sh(m[3])}: ${m[1]} ${m[2]} ${AN(s)} ${m[3]} ${m[4]}.` }) : null; }
    /* angles: 180° on a straight line and in a triangle; opposite angles are equal */
    if (op === '-' && own.a === 180 && /°/.test(all + Z.pic.join(' ')) && (/\bfind [a-z]\b/i.test(q) || /find the missing angle/i.test(q))) {
      const given = (Z.pic.join(' ') + ' ' + q.replace(/\[[^\]]*\]/g, '')).match(/\d+(?=°)/g) || [], gv = [...new Set(given.map(Number))], V = [...q.matchAll(/\b([a-z]) = \[(\d+)\]/g)].map(x => x[1]), val = {}; [...A.replace(/180 - [\d -]+ = /g, '').matchAll(/\b([a-z]) = (\d+)°/g)].forEach(x => { val[x[1]] = +x[2]; });
      const vars = V.length ? V : [(q.match(/find ([a-z])\b/i) || [])[1] || '?']; if (vars.length === 1 && val[vars[0]] == null) val[vars[0]] = +(q.match(/\[(\d+)\]/) || A.match(/(\d+)°/) || [])[1]; if (vars.some(v => !Number.isFinite(val[v]))) return null;
      const seq = [], known = gv.slice(), pre = []; let last = null;
      for (const v of vars) {
        const x = val[v], tr = (() => { const cand = known.concat(/°.*\b90\b|90/.test(A) || vars.length === 2 ? [90] : []); for (let i = 0; i < cand.length; i++) for (let j = i + 1; j < cand.length; j++) if (cand[i] + cand[j] + x === 180) return [cand[i], cand[j]]; return null; })();
        if (known.includes(x)) seq.push({ v, x, why: `${v} is opposite ${x}°. Opposite angles are equal: ${v} = ${x}°.` });
        else if (tr && (/triangle/.test(all) || own.b === tr[0] + tr[1])) { seq.push({ v, x, tr }); }
        else if (known.some(k => k + x === 180)) seq.push({ v, x, line: known.find(k => k + x === 180) }); else return null; known.push(x);
      }
      last = [...seq].reverse().find(s => (s.tr && s.tr[0] + s.tr[1] === own.b) || s.line === own.b); if (!last || last.x !== own.r) return null;
      const li = seq.indexOf(last); let lead = '', tail = '';
      seq.slice(0, li).forEach(s => { if (s.why) lead += s.why + ' '; else { const b = s.line || s.tr[0] + s.tr[1]; pre.push(Object.assign(sum2('-', 180, b), { say: `${s.v} and ${s.line}° make a straight line, 180°. ${s.v} = 180 − ${b} = <b>${s.x}°</b>.` })); } });
      if (seq.slice(0, li).some(s => s.tr)) return null;
      if (last.tr) { pre.push(Object.assign(sum2('+', last.tr[0], last.tr[1]), { say: `${lead}Add the 2 angles we know${last.tr.includes(90) && !gv.includes(90) ? ' (a square corner is 90°)' : ''}: ${last.tr[0]} + ${last.tr[1]} = <b>${own.b}°</b>.` })); lead = 'The angles in a triangle add to 180°.'; }
      else lead += `${last.v} and ${last.line}° make a straight line, 180°.`;
      tail = seq.map((s, i) => i > li && s.why ? s.why.replace(/= (\d+°)\.$/, (w, d) => `= ${AN(d)}.`) : `${s.v} = ${AN(s.x + '°')}.`).join(' '); return Object.assign(own, { pre, lead, tail, why: last.tr ? 'The 3 angles in a triangle make 180°.' : 'Angles on a straight line make 180°.' });
    }
    return null;
  }
  function sumOf(c, P) { const T = String((P && P.text) || '').replace(/^[^\dA-Za-z]+/, ''), z = /^\d+ ÷ \d = \d+\. (?:use|what)/i.test(T) ? null : sumOf0(c, P); if (z) return z; try { return sumMore(c, P); } catch (e) { return null; } }
  /* more than one sum to work out, then sorted or judged: each sum worked in columns, one a step; the answer in the last step */
  function multi(S0, P) {
    const Z = readP(); if (!Z) return null; const { q, A } = Z, C1 = t => { const m = String(t).match(/^\s*(\d+(?:\.\d+)?) ([-+×÷]) (\d+(?:\.\d+)?)\s*$/); return m ? sum2({ '-': '-', '+': '+', '×': 'x', '÷': '÷' }[m[2]], +m[1], +m[3]) : null; }, T1 = s => `${sh(s.a)} ${SYM[s.op]} ${sh(s.b)}`, opts = [...q.matchAll(/\{([^}]*)\}/g)].map(x => x[1].trim()); let m; void P;
    const W = (t, a) => done => `<span class="eq-w">${t}</span>${E0().a(done ? a : '', done)}`;
    if (/sort the calculations by the exchanges/i.test(q)) {
      const L = Z.pic.map(C1).filter(Boolean); if (L.length < 2 || L.length > 5 || L.some(s => s.op !== '-')) return null; const K = ['No exchange', 'Exchange a 10', 'Exchange a 100', 'Both'];
      const S = L.map(s => { const a = s.a.padStart(3, '0'), b = s.b.padStart(3, '0'); if (a.length !== 3) return null; const o = +a[2] < +b[2], t = +a[1] - (o ? 1 : 0) < +b[1]; return Object.assign(s, { kd: (o ? 1 : 0) + (t ? 2 : 0), say: `${T1(s)}. Ones: ${a[2]} − ${b[2]}, ${o ? 'exchange a 10' : 'enough'}. Tens: ${+a[1] - (o ? 1 : 0)} − ${b[1]}, ${t ? 'exchange a 100' : 'enough'}.` }); });
      if (S.some(s => !s) || S.some(s => !A.includes(`${K[s.kd]}: ${s.a} - ${s.b}`))) return null; const f = [...S].sort((x, y) => x.kd - y.kd);
      return { L: S, fin: f.map(s => `${K[s.kd]}: ${AN(T1(s))}`).join('<br>'), why: 'Exchange when the top digit is less than the digit under it.', echo: `Top digit ${E0().b('less')}? ${E0().b('Exchange')}.`, eq: W('Both exchanges:', f.filter(s => s.kd === 3).map(T1).join(', ') || 'none') };
    }
    if ((m = q.match(/circle all the (?:subtractions|additions|calculations|multiplications) that are equal to (\d+(?:\.\d+)?)/i)) && opts.length > 1 && opts.length < 6) {
      const S = opts.map(C1); if (S.some(s => !s)) return null; const g = S.filter(s => eqN(s.r, +m[1])); if (!g.length || S.some(s => A.includes(`${s.a} ${s.op === 'x' ? '×' : s.op} ${s.b}`) !== g.includes(s))) return null;
      S.forEach(s => { s.say = `${T1(s)} = <b>${sh(clean(s.r))}</b>. ${eqN(s.r, +m[1]) ? `It is ${sh(m[1])}.` : `It is not ${sh(m[1])}.`}`; });
      return { L: S, fin: `Equal to ${sh(m[1])}: ${g.map(s => AN(T1(s))).join(' and ')}.`, why: 'Work out every one. Different numbers can have the same answer.', echo: `${E0().b('Work out')} each one, then ${E0().b('check')}.`, eq: W(`= ${sh(m[1])}:`, g.length > 1 ? `${g.length} of them` : T1(g[0])) };
    }
    const TF = [...q.matchAll(/([\d.]+ [-+×÷] [\d.]+) = ([\d.]+(?: [-+×÷] [\d.]+)?) (?:; )?\{True\} \{False\}/g)];
    // a ÷ b with its true value; 5.6 ÷ 0.7 is worked as 56 ÷ 7
    const V1 = t => { const s = C1(t); if (!s || s.op !== '÷') return s; const a = +s.a, b = +s.b; let k = 1; while (!eqN(b * k, Math.round(b * k)) && k < 1000) k *= 10; return Object.assign(s, { a: clean(a * k), b: clean(b * k), r: +(a / b).toFixed(6), was: k > 1 ? T1(s) : '' }); };
    if (TF.length && TF.length < 5 && /true or false/i.test(q)) {
      const S = TF.map(x => { const a = V1(x[1]), one = /^[\d.]+$/.test(x[2]), b = one ? { r: +x[2] } : V1(x[2]); if (!a || !b) return null; const ok = eqN(a.r, b.r); if (one) return Object.assign({}, a, { ok, say: `${a.was ? `${a.was} is the same as ${T1(a)}. ` : ''}${a.was || T1(a)} = <b>${sh(clean(a.r))}</b>${ok ? '. True.' : `, not ${sh(x[2])}. False.`}` }); const s = [a, b].find(z => z.op !== '÷' && !(z.op === 'x' && z.a.length < z.b.length)) || (a.op === 'x' ? sum2('x', +a.b, +a.a) : null); return s && Object.assign({}, s, { ok, say: `${T1(a)} = <b>${sh(clean(a.r))}</b>. ${T1(b)} = <b>${sh(clean(b.r))}</b>. ${ok ? 'The same.' : 'Not the same.'}` }); });
      if (S.some(s => !s)) return null; const w = S.map(s => s.ok ? 'True' : 'False'); if ((A.match(/\b(?:True|False)\b/g) || []).join() !== w.join()) return null;
      return { L: S, fin: `In order: ${w.map(AN).join(', ')}.`, why: TF.every(x => /^[\d.]+$/.test(x[2])) ? 'Work out each one, then look at the answer given.' : 'Equal means both sides have the same value.', echo: `${E0().b('Same value')} on both sides: true.`, eq: W('In order:', w.join(', ')) };
    }
    return null;
  }
  // "Jaber's tens line is 2,541 × 4": only the 2 lines of the multiplication, then what is wrong
  function tensLine(S0) {
    const Z = readP(), m = Z && Z.q.match(/tens line is (\d+) × (\d) = (\d+)\. circle true or false/i); if (!m) return null; const a = +m[1], b = +numV(S0.b), t = Math.floor(b / 10) % 10; if (S0.op !== 'x' || numV(S0.a) !== a || b < 11 || b > 99 || t !== +m[2] || !/^False/.test(Z.A)) return null;
    const z = mk('x', a, b), md = model({ s: Object.assign({}, S0, { mode: 'steps' }) }), L = md && moves(z, md, S0); if (!L) return null; const n = String(a).length, o = b % 10;
    return [{ k: 0, say: `${sh(a)} × ${b}: the ${t} is ${t} tens, ${t * 10}.` }, { k: L[n].k, say: `The ones line: ${sh(a)} × ${o} = ${sh(a * o)}.` }, { k: L[n + 1].k, say: `The tens line: multiply by ${t * 10}, not ${t}.<br>Write 0 in the ones place first.` },
      { k: L[2 * n + 1].k, fin: 1, say: `${sh(a)} × ${t * 10} = ${AN(sh(a * t * 10))}, not ${sh(m[3])}. So it is ${AN('False')}.` + E0().end(`The ${t} is in the tens place, so it is worth ${t * 10}.`, `Times ${E0().b('tens')}: write the ${E0().b('0')} first.`) }];
  }
  /* "Find the missing digits" (23 Dec): the sum in the problem's own chart with some digits left out. One place a step, ones
     first; every box is a small sum of its own place, with the exchange said. The digits left out are read from the chart
     (its headings and rows), the whole sum from the answer line. S.md: which digits are the found ones (blue). */
  function readMiss() {
    const el = TK.probEl && TK.probEl(); if (!el || !/missing digits?/i.test(el.textContent)) return null;
    const an = el.querySelector('.answer'), K = String(an ? an.textContent : '').replace(/(\d),(?=\d{3})/g, '$1').replace(/[−–]/g, '-').replace(/\s+/g, ' ');
    for (const svg of el.querySelectorAll('svg')) {
      const T0 = [...svg.querySelectorAll('text')].map(t => ({ t: t.textContent.trim(), x: +t.getAttribute('x'), y: +t.getAttribute('y') })), hd = T0.filter(t => /^(Th|H|T|O|Tens|Ones)$/.test(t.t));
      const xs = hd.map(t => t.x).sort((a, b) => b - a), dg = T0.filter(t => /^\d$/.test(t.t)); if (xs.length < 2 || xs.length > 4 || !dg.length || dg.length !== T0.filter(t => /\d/.test(t.t)).length) continue;
      const ys = []; dg.forEach(t => { if (!ys.some(y => Math.abs(y - t.y) < 12)) ys.push(t.y); }); ys.sort((a, b) => a - b); if (ys.length !== 3) continue;
      const G = dg.map(t => ({ d: +t.t, r: ys.findIndex(y => Math.abs(y - t.y) < 12), p: xs.findIndex(x => Math.abs(x - t.x) < 14) })); if (G.some(g => g.p < 0)) continue;
      for (const m of K.matchAll(/(?<!\d)(\d+) ([-+]) (\d+) = (\d+)(?!\d)/g)) {
        const V = [m[1], m[3], m[4]], op = m[2]; if (calc(op, +V[0], +V[1]) !== +V[2] || V.some(v => v.length > xs.length)) continue;
        if (!G.every(g => DG(V[g.r], g.p) === g.d) || G.length !== new Set(G.map(g => g.r + ',' + g.p)).size) continue;
        const miss = []; V.forEach((v, r) => { for (let p = 0; p < v.length; p++) if (!G.some(g => g.r === r && g.p === p)) miss.push({ r, p }); });
        if (miss.length && miss.length < 5 && new Set(miss.map(x => x.p)).size === miss.length) return { op, a: V[0], b: V[1], r: V[2], miss };
      }
    }
    return null;
  }
  function demoMiss() {
    const z = readMiss(); if (!z) return null; const S1 = { op: z.op, a: z.a, b: z.b, more: [], mode: 'steps', layout: 'long', carry: 'below' }, m = model({ s: S1 }); if (!m || m.answer.replace(/,/g, '') !== z.r) return null;
    const E = E0(), n = Math.max(z.a.length, z.b.length, z.r.length), Q = '□', add = z.op === '+', big = m.items.map((it, i) => ({ it, i })).filter(x => !x.it.pre && m.rows[x.it.r].h === 'big' && x.it.c >= 0 && ['given', 'ans'].includes(x.it.k));
    const gr = [...new Set(big.filter(x => x.it.k === 'given').map(x => x.it.r))].sort((x, y) => x - y), rA = Math.max(...big.filter(x => x.it.k === 'ans').map(x => x.it.r)), at = (r, p) => { const f = big.find(x => x.it.c === m.pv.indexOf(p) && x.it.r === (r === 2 ? rA : gr[r])); return f ? f.i : -1; };
    const mi = z.miss.map(x => ({ p: x.p, i: at(x.r, x.p) })); if (mi.some(x => x.i < 0)) return null;
    const L = [], pn = p => PV[p][1], md = {}; mi.forEach(x => { md[x.i] = 1; }); let c = 0, k0 = 0;
    for (let p = 0; p < n; p++) {
      const a = DG(z.a, p), b = DG(z.b, p), r = DG(z.r, p), x = z.miss.find(q => q.p === p), w = x ? x.r : -1, ri = at(2, p); let say, d = null, nc = 0;
      const N = cap(pn(p)), one = pn(p + 1 > 3 ? 3 : p + 1) && one1(p + 1);
      if (add) {
        if (a == null && b == null) continue;                                       // the 1 of a new place is written with the place before
        const ds = [a, b].filter(v => v != null), t = ds.reduce((u, v) => u + v, 0) + c, last = p === Math.max(z.a.length, z.b.length) - 1, ex = `Exchange 10 ${pn(p)} for 1 ${one}: ${q1(1)}.`; nc = t > 9 ? 1 : 0; const cc = c ? ' + 1' : '';
        if (w === 0 || w === 1) { d = w ? b : a; const o = w ? a : b; if (o == null) { say = `${N}: ${c ? `${Q} + 1` : Q} = ${r}. The missing digit is ${AN(d)}.`; } else say = nc ? `${N}: ${o}${cc} + ${Q} ends in ${r}. It makes ${t}, because ${r} is less than ${o + c}.<br>${o}${cc} + ${AN(d)} = ${t}.` : `${N}: ${o}${cc} + ${Q} = ${r}.<br>${o}${cc} + ${AN(d)} = ${r}.`; if (nc && r >= o + c) return null; }
        else if (w === 2) { d = r; say = `${N}: ${ds.join(' + ')}${cc} = ${t}.<br>Write ${AN(d)}.`; }
        else say = `${N}: ${ds.join(' + ')}${cc} = ${t}. No box here.`;
        if (nc && !last) say += ` ${ex}`; else if (nc && z.miss.some(q => q.p > p)) return null;
      } else {
        if (a == null) continue; const top = a - c, bd = b || 0; if (top < 0) return null; const need = top < bd, T1 = need ? top + 10 : top; nc = need ? 1 : 0; const from = c ? `${a} − 1 = ${top}. ` : '';
        if (w === 1) { d = b; say = `${N}: ${from}${need ? `${top} − ${Q} = ${r} does not work. ${top} is less than ${r}. Exchange 1 ${one}: ${T1}.` : `${top} − ${Q} = ${r}.`}<br>${T1} − ${AN(d)} = ${r}.`; if (need && top >= r) return null; }
        else if (w === 0) { d = a; const u = r + bd; say = `${N}: ${Q}${c ? ' − 1' : ''}${b == null ? '' : ` − ${b}`} = ${r}. Add back: ${[r].concat(b == null ? [] : b, c ? 1 : []).join(' + ')} = ${u + c}.<br>` + (need ? `Write ${AN(d)}. The other 10 ${pn(p)} came from 1 ${one}.` : `Write ${AN(d)}.`); }
        else if (w === 2) { d = r; say = `${N}: ${from}${need ? `We can't take ${bd} from ${top}. Exchange 1 ${one}: ${T1}.` : ''}<br>${T1} − ${bd} = ${r}. Write ${AN(d)}.`; }
        else say = `${N}: ${from}${need ? `We can't take ${bd} from ${top}. Exchange 1 ${one}: ${T1}.<br>` : ''}${b == null ? `Nothing to take away: ${r}.` : `${T1} − ${bd} = ${r}.`} No box here.`;
      }
      const k = ri >= 0 ? m.items[ri].s : k0; k0 = Math.max(k0, k); L.push({ p, k: k0, say, d, w, i: x ? at(x.r, p) : -1, r, a, b }); c = nc;
    }
    const hidAt = j => { const h = {}; L.forEach((s, q) => { if (q >= j && s.i >= 0) h[s.i] = true; }); return h; }, f = sh, line = `${f(z.a)} ${SYM[z.op]} ${f(z.b)} = ${f(z.r)}`;
    const set = (S, k, j) => { S.more = []; S.op = z.op; S.a = z.a; S.b = z.b; S.layout = 'long'; S.carry = 'below'; S.mode = 'steps'; S.vals = {}; S.sel = null; S.k = k; S.md = md; S.hid = hidAt(j); };
    if (new Set(L.filter(s => s.i >= 0).map(s => s.i)).size !== z.miss.length) return null;
    const steps = L.map((s, j) => ({ say: s.say, run: S => set(S, s.k, j + 1), try: s.d == null ? false : { ask: `${cap(pn(s.p))}: find the missing digit. [[${s.d}]]`, hint: 'Use the 2 digits in this place, and any small 1.' }, anim: ctx => {
      const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'); if (!Mo || !svg) return null; const q = Mo.seq(svg), from = j ? L[j - 1].k : 0, el = i => svg.querySelector(`[data-it="${i}"] text`), cc = m.pv.indexOf(s.p);
      const R = big.filter(x => x.it.c === cc && x.i !== s.i).map(x => svg.querySelector(`[data-it="${x.i}"] .hit`)).filter(Boolean); if (R.length) q.ring(R, { gap: 380, pad: -2 });
      const X = m.items.map((it, i) => it.x != null && it.x > from && it.x <= s.k ? svg.querySelector(`[data-x="${i}"]`) : null).filter(Boolean); if (X.length) q.draw(X);
      const sm = m.items.map((it, i) => it.s > from && it.s <= s.k && (it.pre || m.rows[it.r].h === 'small') ? el(i) : null).filter(Boolean); if (sm.length) q.appear(sm, { gap: 260 });
      if (s.i >= 0 && el(s.i)) q.appear([el(s.i)]); return q.play(); } }));
    if (!steps.length) return null;
    steps.unshift({ say: `${z.miss.length > 1 ? `${z.miss.length} digits are` : 'One digit is'} missing. Read each place, top to bottom.<br>Start with the ones.`, run: S => set(S, 0, 0), try: false, anim: ctx => { const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), R = svg && mi.map(x => svg.querySelector(`[data-it="${x.i}"] .hit`)).filter(Boolean); return Mo && R && R.length ? Mo.seq(svg).ring(R, { gap: 380, pad: -2 }).play() : null; } });
    const e = E.end('Each place is its own small sum. The digits above and below tell us the missing one.', `Start with the ones. ${E.b('One place')} at a time.`);
    steps[steps.length - 1].say += `<br>So ${line}.` + e;
    const M = (v, r) => [...v].map((d, i) => (v.length === 4 && i === 1 ? ',' : '') + (z.miss.some(q => q.r === r && q.p === v.length - 1 - i) ? Q : d)).join('');
    return { guide: 1, eq: done => { const F = done ? f : M; return `${E.g(F(z.a, 0))}${E.op(SYM[z.op])}${E.g(F(z.b, 1))}<span class="eq-op">=</span>${E.g(F(z.r, 2))}`; }, steps };
  }
  const setTo = (S, s) => { delete S.md; S.more = []; S.op = s.op; S.a = String(s.a); S.b = String(s.b); S.mode = 'steps'; S.vals = {}; S.sel = null; S.hid = {}; delete S.hold; if (s.op === '÷') S.layout = 'short'; };
  const endOf = (S0, s) => { const m = model({ s: Object.assign({}, S0, { op: s.op, a: String(s.a), b: String(s.b), mode: 'steps' }, s.op === '÷' ? { layout: 'short' } : {}) }); return m ? m.steps.length - 2 : null; };
  function demo(ctx, P) {
    try { const z = demoMiss(); if (z) return z; } catch (e) { }
    const d = demo0(ctx, P); if (d || !ctx.start) return d;
    try {
      if (/missing digits?/i.test(String((P && P.text) || ''))) return null; const S0 = JSON.parse(ctx.start), t = tensLine(S0), base = s => ({ op: s.op, a: s.a, b: s.b });
      if (t) return { eq: done => E0().g(`${sh(S0.a)} × ${numV(S0.b) - numV(S0.b) % 10}`) + '<span class="eq-op">=</span>' + E0().a(sh(numV(S0.a) * (numV(S0.b) - numV(S0.b) % 10)), done), steps: t.map((x, i) => ({ say: x.say, run: S => { setTo(S, S0); S.k = x.k; if (x.fin) S.hold = 1; }, anim: c => animate(c, i ? t[i - 1].k : -1, { k: x.k }) })) };
      const M = multi(S0, P); if (!M) return null; const K = M.L.map(s => endOf(S0, s)); if (K.some(k => k == null)) return null; const n = M.L.length;
      const steps = M.L.map((s, i) => ({ say: s.say, run: S => { setTo(S, base(s)); S.k = K[i]; }, anim: c => animate(c, -1, { k: K[i] }) }));
      steps.push({ say: M.fin + E0().end(M.why, M.echo), run: S => { setTo(S, base(M.L[n - 1])); S.k = K[n - 1] + 1; }, anim: c => animate(c, K[n - 1], { k: K[n - 1] + 1, fin: true }) });
      return { eq: M.eq, steps };
    } catch (e) { return null; }
  }
  /* a set-up that was read from the problem itself (tk/always.js: sure): its sum is worked through even when it is only a part of the
     problem (6 × 47 of 6 × 47 + 55; 20 + 9 of 20 + 9 = 25 + ?). of: the sum it stands for (1.2 ÷ 0.4 worked as 12 ÷ 4) */
  function sureOf(c, S0, P) {
    if (!c || !c.sure) return null; let z = mk(S0.op, S0.a, S0.b);
    // 3 ÷ 4 worked as 3.0 ÷ 4
    if (S0.op === '÷' && /\.0+$/.test(String(S0.a)) && +S0.b > 1) { const a = numV(S0.a), b = numV(S0.b); z = { op: '÷', a, b, r: +(a / b).toFixed(6), lead: `${sh(clean(a))} is the same as ${S0.a}.<br>Write ${S0.a} inside and ${b} outside.` }; }
    if (!z) return null; if (z.op !== 'x') { z.a = numV(S0.a); z.b = numV(S0.b); }
    if (c.of) return Object.assign(z, window.AwsajAlways.of(c, z));
    const ans = ((P && P.ans) || []).filter(Number.isFinite); if (ans.length && !ans.some(x => eqN(x, z.r))) z.tail = 'Now use it to finish the problem.'; return z;
  }
  function demoN(ctx, P, S0) {
    const N = numsOf(S0), c = ctx.loaded || {}, z = sumN({ nums: N }, P) || (c.sure ? { op: '+', nums: N.map(dgt), r: +N.reduce((t, v) => t + numV(v), 0).toFixed(6) } : null); if (!z || z.nums.length !== N.length || z.nums.some((v, i) => !eqN(+v, numV(N[i])))) return null; z.nums = N.map(dgt);
    const m = model({ s: Object.assign({}, S0, { mode: 'steps' }) }), L = splitEx(m && movesN(z, m)); if (!L || numV(m.answer) !== z.r) return null;
    const E = E0(), R = sh(clean(z.r)), n = N.map(sh), last = m.steps.length - 1, dec = m.pv[m.pv.length - 1] < 0;
    const steps = L.map((st, i) => ({ say: st.say, lit: LIT(st), run: S => { S.mode = 'steps'; S.k = st.k; S.vals = {}; S.sel = null; S.hid = {}; }, anim: c => animate(c, i ? L[i - 1].k : -1, st) }));
    steps.push({ say: (m.answer !== R ? `${m.answer} is the same as ${R}.<br>` : '') + `So ${n.join(' + ')} = ${AN(R)}.` + E.end(E.placeWhy('+', n) || 'Same places go together: ones with ones, tens with tens.', `${dec ? 'Start with the smallest place' : 'Start with the ones'}. The total is ${E.b(R)}.`),
      run: S => { S.k = last; }, anim: c => animate(c, L[L.length - 1].k, { k: last, fin: true }) });
    // a long sum stands in the columns: the line at the top only asks for the total
    if (n.join(' + ').length > 17) return { eq: done => '<span class="eq-w">Total</span><span class="eq-op">=</span>' + E.a(R, done), steps };
    return { eq: done => n.map(x => E.g(x)).join(E.op('+')) + '<span class="eq-op">=</span>' + E.a(R, done), steps };
  }
  function demo0(ctx, P) {
    if (!ctx.start || /missing digits?/i.test(String((P && P.text) || ''))) return null;      // missing digits: the set-up has them filled in, so there is nothing to show
    const S0 = JSON.parse(ctx.start); if (S0.more && S0.more.length) return demoN(ctx, P, S0);
    const fits = z => z && !(S0.op !== z.op || numV(S0.a) !== z.a && !(z.op === 'x' && numV(S0.a) === z.b) || (z.op !== 'x' && numV(S0.b) !== z.b));
    let z = (ctx.loaded || {}).of ? null : sumOf(ctx.loaded || S0, P || {}); if (!fits(z)) z = sureOf(ctx.loaded, S0, P); if (!fits(z)) return null;
    const c1 = { s: Object.assign({}, S0, { mode: 'steps' }) }, m = model(c1); if (!m) return null;
    const L0 = moves(z, m, S0); if (!L0 || !L0.length || L0.length > 22) return null; const L = splitEx(L0);
    const last = m.steps.length - 1, E = E0(), re = z.op === '÷' && !m.DD ? z.a % z.b : 0, R = sh(clean(z.r)) + (re ? ` r ${re}` : ''), a = sh(String(S0.a).replace(z.lead && !z.of ? /\.0+$/ : /^$/, '')), b = sh(S0.b), sg = SYM[z.op];
    if (String(m.answer).replace(/,/g, '') !== R.replace(/,/g, '') && numV(String(m.answer).split(' ')[0]) !== +z.r) return null;
    if (z.line) L[0].say = `The missing number is ${a} ${sg} ${b}.<br>` + L[0].say.split('<br>')[0];
    if (z.lead) L[0].say = z.lead + (L.length > 1 ? '' : '<br>' + L[0].say);
    // a decimal × one digit: the second sum with the same digits (0.6 × 7 and 0.06 × 7), and a claim about this product
    if (!z.tail && z.op === 'x' && m.dec !== false && /\./.test(a)) {
      const T = String((P && P.text) || '').replace(/(\d),(?=\d{3})/g, '$1'), dg = x => String(x).replace('.', '').replace(/^0+/, ''), B = numV(S0.b), o = [...T.matchAll(/(?<![\d.])(\d+\.\d+) × (\d+)(?![\d.])/g)].find(x => +x[2] === B && +x[1] !== numV(S0.a) && dg(x[1]) === dg(clean(numV(S0.a)))),
        w = T.match(/(?<![\d.])(\d+\.\d+) × (\d+) = (\d+(?:\.\d+)?)\.?["”]?\s*Is \w+ (correct|right)\?/);
      if (o) z.tail = `The same way: ${sh(o[1])} × ${b} = ${AN(sh(clean(+o[1] * B)))}.`;
      else if (w && +w[1] === numV(S0.a) && +w[2] === B) z.tail = +w[3] === +clean(z.r) ? `The answer is ${AN(w[4])}.` : `So ${sh(w[3])} is ${AN(`not ${w[4]}`)}.`;
    }
    const ln = z.line && z.line.map(x => typeof x === 'number' ? sh(clean(x)) : x);
    const fin = (re ? `${re} is left over: the remainder is ${re}.<br>` : '') + (m.dec && /0$/.test(m.answer) ? `${m.answer} is the same as ${R}.<br>` : '') + (ln ? `The missing number is ${AN(R)}.` : `So ${a} ${sg} ${b} = ${z.of ? `<b>${R}</b>` : AN(R)}.` + (z.adj ? `<br>${sh(z.adj[0])} × ${sh(z.adj[1])} = ${AN(R)}.` : '') + (z.tail ? `<br>${z.tail}` : '')) +
      E.end(z.why || whyOf(z, S0), z.of ? `${z.of[0]} ${WORD[z.op]} ${z.of[1]} is ${E.b(z.of[2])}.` : `${a} ${WORD[z.op]} ${b} is ${E.b(re ? `${sh(clean(z.r))}, remainder ${re}` : R)}.`);
    const steps = L.map((st, i) => ({ say: st.say, lit: LIT(st), run: S => { if (z.pre) setTo(S, S0); S.mode = 'steps'; S.k = st.k; S.vals = {}; S.sel = null; S.hid = {}; }, anim: c => animate(c, i ? L[i - 1].k : -1, st) }));
    steps.push({ say: fin, run: S => { S.k = last; }, anim: c => animate(c, L[L.length - 1].k, { k: last, fin: true }) });
    if (z.pre) { const Q = z.pre.map(s => endOf(S0, s)); if (Q.some(k => k == null)) return null; steps.unshift(...z.pre.map((s, i) => ({ say: s.say, run: S => { setTo(S, s); S.k = Q[i]; }, anim: c => animate(c, -1, { k: Q[i] }) }))); steps[z.pre.length].anim = c => animate(c, -1, L[0]); }
    const eq = done => ln ? `${ln[0] == null ? E.a(R, done) : E.g(ln[0])}${E.op(ln[1])}${ln[2] == null && ln[0] != null ? E.a(R, done) : E.g(ln[2])}<span class="eq-op">=</span>${E.g(ln[3])}`
      : z.of ? `${E.g(z.of[0])}${E.op(sg)}${E.g(z.of[1])}<span class="eq-op">=</span>${E.a(z.of[2], done)}` : `${E.g(a)}${E.op(sg)}${E.g(b)}<span class="eq-op">=</span>${E.a(R, done)}`;
    return { eq, steps, tail: z.tail };
  }
  // what moved in a step, on its end picture: the digits it reads are ringed, a crossed-out digit, the new digit, then the
  // small exchanged digit goes to its place
  function animate(ctx, from, st) {
    const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), m = ctx._m; if (!Mo || !svg || !m) return null;
    const q = Mo.seq(svg), el = i => svg.querySelector(`[data-it="${i}"] text`), isNew = it => it.s > from && it.s <= st.k, big = [], small = [], xs = [];
    if (st.fin) return q.draw(svg.querySelectorAll('.cm-ansbox'), { ms: 900 }).play();
    if (from < 0) return q.fade([...svg.querySelectorAll('.cm-line')]).appear(m.items.map((it, i) => isNew(it) ? el(i) : null).filter(Boolean), { gap: 160 }).play();
    if (st.look) { const R = m.items.map((it, i) => (it.s <= from && !(it.x != null && it.x <= from) && st.look(it)) ? svg.querySelector(`[data-it="${i}"] .hit`) : null).filter(Boolean); if (R.length) q.ring(R, { gap: 480, pad: -2 }); }
    m.items.forEach((it, i) => { if (isNew(it)) (it.pre || m.rows[it.r].h === 'small' ? small : big).push([it, el(i)]); if (it.x != null && it.x > from && it.x <= st.k) xs.push(svg.querySelector(`[data-x="${i}"]`)); });
    if (xs.length) q.draw(xs.filter(Boolean));
    const ln = [...svg.querySelectorAll('[data-ls]')].filter(l => +l.dataset.ls > from && +l.dataset.ls <= st.k); if (ln.length) q.draw(ln);
    const ar = svg.querySelectorAll('.cm-arrow.cur');
    if (ar.length) { q.fade(ar); const a = m.arrows.find(x => x.s === st.k), src = a && m.items.findIndex(it => it.r === a.r0 && it.c === a.c && it.k === 'given'); big.forEach(([, e]) => e && (src >= 0 && el(src) ? q.move(e, { from: el(src), size: false }) : q.appear(e))); }
    else {
      const sg = big.filter(([it]) => it.k === 'sign').map(x => x[1]), dg = big.filter(([it]) => it.k !== 'sign').sort((x, y) => x[0].s - y[0].s || y[0].c - x[0].c);
      if (sg.length) q.fade(sg); if (dg.length) q.appear(dg.map(x => x[1]), { gap: st.slow ? 420 : 260 });
      const host = dg.length ? dg[dg.length - 1][1] : null, cr = !host && xs.length ? m.items.findIndex(it => it.x === st.k) : -1;
      small.forEach(([it, e]) => { if (!e) return; const f = it.pre ? (cr >= 0 ? el(cr) : host) : cr >= 0 ? null : host; if (f) q.move(e, { from: f, size: false }); else q.appear(e); });
    }
    if (st.k > from && !big.length && !small.length && !xs.length && !ar.length) { const pt = [...svg.querySelectorAll('.cm-pt')].pop(); if (pt) q.fade([pt]); }      // the decimal point goes in
    return q.play();
  }

  // the step on show in Show me: { l: what it lights, wait: its answer is not written yet (it asks, or its exchange comes next) }
  function litOf(ctx, K) {
    const p = ctx.dplan, sp = ctx.stp, S = p && p.steps; if (!S || !S.some(x => x.lit)) return null;
    if (sp && sp.demo) { const ask = !!sp.ask || !!(ctx.tr && !ctx.tr.done && !ctx.tr.read), x = S[ask ? sp.i : sp.i - 1], b = S[sp.i - 1]; if (ask && x && (!b || !b.lit || b.lit.hk === K)) return { l: x.lit || null, wait: true }; if (x && x.lit && x.lit.hk === K) return { l: x.lit, wait: x.lit.half }; }
    const y = S.filter(x => x.lit && x.lit.hk === K && !x.lit.half).pop(); return y ? { l: y.lit, wait: false } : null;
  }
  const dmsb = st => '<span class="cm-dmsb">' + [['D', 'Divide'], ['M', 'Multiply'], ['S', 'Subtract'], ['B', 'Bring down']].map(x => `<span class="${st.tag === x[0] ? 'on' : ''}"><b>${x[0]}</b> ${x[1]}</span>`).join('') + '</span>';
  let styled = false;
  function padStyle() {
    if (styled) return; styled = true; const e = document.createElement('style');
    e.textContent = `.wyt .cm-pad.cm-one { flex-wrap: nowrap; gap: 5px; padding: 4px 10px 8px; }
.wyt .cm-pad.cm-one button { flex: 1 1 0; min-width: 0; padding: 0; } .wyt .cm-pad.cm-one button.wide { flex: 0 0 auto; padding: 0 10px; }
.wyt .cm-pad.cm-one button.go { background: var(--accent); color: var(--accent-ink); }
.wyt.wy-side .cm-pad.cm-one { grid-column: 1; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); align-self: start; }
.wyt.wy-side .cm-pad.cm-one button { min-height: 52px; } .wyt.wy-side .cm-pad.cm-one button.wide { grid-column: span 2; }
.wyt.wy-side .cm-pad.cm-tight button.wide { grid-column: span 1; padding: 0; font-size: 12px; } .wyt.wy-side .cm-pad.cm-tight button[data-pd="cross"] { grid-column: span 4; }
.wyt.wy-side .cm-pad.cm-low button { min-height: 40px; }`;
    document.head.appendChild(e);
  }
  const def = {
    sumOf,
    dmBeside: ctx => { const s = ctx.s; return !!(s.more && s.more.length) || (s.op === '÷' && s.layout !== 'short') || (s.op === 'x' && String(s.b).replace(/\D/g, '').length > 1); },
    key: 'column', ownTry: true, title: 'Column method', icon: '▦', place: 'split', kit: 'Column', headH: 0, winId: 'p-column', fluid: 'both', ctrlAt: 'side',
    titleFor: (key, cfg) => { if (Array.isArray(cfg.nums) && cfg.nums.length > 2) return 'Column method: ' + cfg.nums.join(' + '); if (cfg.a == null || cfg.b == null) return 'Column method'; return 'Column method: ' + String(cfg.a) + ' ' + SYM[normOp(cfg.op)] + ' ' + String(cfg.b); },
    winW: (ctx, AW) => Math.min(AW * 0.5, 820),
    // the rows as tall as the room's shape allows (s fluid: drawn again when the room changes)
    fitRows(ctx, m) {
      m._rh = 1; const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }; if (!(rm.w > 40 && rm.h > 40)) return;
      const g = geom(m), ra = rm.w / rm.h, sum = g.H.reduce((a, h) => a + h, 0);
      if (g.W / g.Ht > ra) m._rh = Math.min(1.5, 1 + (g.W / ra - g.Ht) / sum);
    },
    init(cfg) {
      const has = Object.keys(cfg).length > 0, N = Array.isArray(cfg.nums) ? cfg.nums.slice(0, 6).map(String) : null, more = N && normOp(cfg.op) === '+' ? N.slice(2) : [];
      if (N) cfg = Object.assign({}, cfg, { a: N[0], b: N[1] });
      const s = { op: normOp(cfg.op), a: cfg.a != null ? String(cfg.a) : has ? '' : '345', b: cfg.b != null ? String(cfg.b) : has ? '' : '278',
        mode: cfg.mode === 'manual' || (cfg.sure && cfg.mode !== 'steps') ? 'manual' : 'steps', layout: cfg.layout === 'short' ? 'short' : 'long', carry: cfg.carry === 'above' || (more.length && cfg.carry !== 'below') ? 'above' : 'below', more,
        k: 0, vals: {}, marks: null, crossed: {}, showAns: false, sel: null, hdr: null, typed: 0, note: '', hid: {} };
      s.rev = { a: true, b: true, o: true };
      return s;
    },
    demo,
    // the problem's own numbers, when the set-up has others (or a missing number); with a plan, Try it is "Write it myself"
    fromProb(c, P) {
      if (Array.isArray(c.nums) && c.nums.length > 2) { const z = sumN(c, P); return z ? Object.assign({}, c, { op: '+', nums: z.nums }, !c.mode || c.mode === 'steps' ? { mode: 'manual' } : {}) : null; }
      if (/missing digits?/i.test(String((P && P.text) || ''))) return null; const z = sumOf(c, P); if (!z) return null;
      const o = Object.assign({}, c, { op: z.op }), keep = normOp(c.op) === z.op && (numV(c.a) === z.a && numV(c.b) === z.b || (z.op === 'x' && numV(c.a) === z.b && numV(c.b) === z.a));
      if (!keep) { o.a = clean(z.a); o.b = clean(z.b); delete o.layout; if (z.short) o.layout = 'short'; }
      if (z.op === 'x' && String(numV(o.b)).length > String(numV(o.a)).length) [o.a, o.b] = [o.b, o.a];
      if (!c.mode || c.mode === 'steps') o.mode = 'manual';
      return o;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.more = s.more || []; s.vals = s.vals || {}; s.crossed = s.crossed || {}; s.hid = s.hid || {}; },
    read(ctx) {
      const s = ctx.s, m = model(ctx);
      // the two numbers and the sign are in the columns: only the answer is a reading (the picture keeps its room)
      if (ctx.dplan) return [];                    // the answer box is in the equation: the picture keeps its room
      return [{ k: 'r', label: 'Answer', val: m ? m.answer : '?', big: true }];
    },
    rebuild(s) { delete s.md; Object.assign(s, { k: 0, vals: {}, marks: null, crossed: {}, showAns: false, sel: null, hdr: null, typed: 0, note: '', hid: {} }); },
    controls(ctx) {
      const s = ctx.s, m = model(ctx), N = m ? m.steps.length : 0, int = v => Math.round(+v || 0);
      const nb = k => ({ t: 'step', k, label: k === 'a' ? 'First number' : 'Second number', val: int(s[k]), html: esc(s[k] || '?'), min: 0, max: 99999, opt: true,
        dis: /\./.test(s[k]), inc: () => { s[k] = String(int(s[k]) + 1); def.rebuild(s); }, dec: () => { if (int(s[k]) <= 0) return false; s[k] = String(int(s[k]) - 1); def.rebuild(s); } });
      const nt = i => ({ t: 'step', k: 'n' + (i + 3), label: ['Third', 'Fourth', 'Fifth', 'Sixth'][i] + ' number', val: int(s.more[i]), html: esc(s.more[i]), min: 0, max: 99999, opt: true, dis: /\./.test(s.more[i]),
        inc: () => { s.more[i] = String(int(s.more[i]) + 1); def.rebuild(s); }, dec: () => { if (int(s.more[i]) <= 0) return false; s.more[i] = String(int(s.more[i]) - 1); def.rebuild(s); } });
      return [
        m && s.mode === 'steps' ? { t: 'btn', k: 'back', label: 'Back', ic: 'back', dis: s.k === 0, why: 'This is the first step', run: () => { s.k--; } } : null,
        m && s.mode === 'steps' ? { t: 'btn', k: 'next', label: 'Next step', ic: 'next', pri: true, dis: s.k >= N - 1, why: 'This is the last step', run: () => { s.k++; } } : null,
        m && s.mode === 'manual' && !ctx.dplan ? { t: 'btn', k: 'check', label: 'Check', ic: 'check', pri: true, run: () => { const r = def.check(ctx); ctx.toast(r.say); } } : null,
        { t: 'seg', k: 'mode', label: 'How to work', val: s.mode, opt: true, opts: [['steps', 'Step by step'], ['manual', 'Write it myself']], pick: v => { s.mode = v; def.rebuild(s); } },
        s.more.length ? null : { t: 'seg', k: 'op', label: 'Sign', val: s.op, opt: true, opts: [['+', '+'], ['-', '−'], ['x', '×'], ['÷', '÷']], pick: v => { s.op = normOp(v); def.rebuild(s); } },
        nb('a'), nb('b'), ...s.more.map((x, i) => nt(i)),
        s.op === '+' ? { t: 'step', k: 'howmany', label: 'How many numbers', val: s.more.length + 2, min: 2, max: 6, opt: true, inc: () => { if (s.more.length > 3) return false; s.more.push('10'); def.rebuild(s); }, dec: () => { if (!s.more.length) return false; s.more.pop(); def.rebuild(s); } } : null,
        s.op === '÷' ? { t: 'seg', k: 'lay', label: 'Division', val: s.layout, opt: true, opts: [['long', 'Long'], ['short', 'Short']], pick: v => { s.layout = v; def.rebuild(s); } } : null,
        s.op === '+' ? { t: 'seg', k: 'cy', label: 'Exchange', val: s.carry, opt: true, opts: [['below', 'Below the line'], ['above', 'Above the numbers']], pick: v => { s.carry = v; def.rebuild(s); } } : null,
      ];
    },
    // what the model shows (tools_touch_test): the two numbers (in the columns) and, at the last step, the answer
    shows(ctx) { const s = ctx.s, m = model(ctx), out = [s.a, s.b].concat(s.more || []).filter(Boolean); if (m && ((s.mode === 'steps' && s.k >= m.steps.length - 1) || ctx.shown('r'))) out.push(String(m.answer)); return out; },
    // Show steps: the method's own steps, in the school's words
    // (Tim, 4 Dec) each step lights its column (or the new digits), and for + and − says the answer so far
    steps(ctx) {
      const s = ctx.s, m = model(ctx); if (!m || s.mode !== 'steps') return [];
      const run = (s.op === '+' || s.op === '-') && !/\./.test([s.a, s.b].concat(s.more || []).join(' ')), last = m.steps.length - 1;
      const sofar = k => { const a = m.items.filter(it => it.k === 'ans' && !it.pre && it.s <= k); if (!a.length) return ''; const r = Math.max(...a.map(it => it.r)); return a.filter(it => it.r === r).sort((x, y) => x.c - y.c).map(it => it.t).join(''); };
      const hi = ctx2 => ctx2.v.box.querySelector('.cm-band') ? '.cm-band' : '.cm-new';
      return m.steps.slice(1).map((st, i) => { const k = i + 1, f = run && k < last ? sofar(k) : '';
        return { say: st.cap + (f ? ` So far: ${f}.` : ''), run: S => { S.k = k; }, hi }; });
    },
    note(ctx) {
      const s = ctx.s, m = model(ctx); if (!m) return `<span class="cm-err">${esc(ctx._err)}</span>`;
      let o = '';
      if (ctx.mode === 'show' && ctx.dplan) { const lt = m.legend && litOf(ctx, s.k); return m.legend ? dmsb(lt && lt.l && m.steps[lt.l.hk] || m.steps[s.k]) : ''; }        // Show me has the words in its step card
      if (s.hdr != null && PV[m.pv[s.hdr]]) o += `<b>${esc(PV[m.pv[s.hdr]][0])}</b> means <b>${esc(PV[m.pv[s.hdr]][1])}</b>. `;
      if (s.mode === 'steps') {
        const st = m.steps[s.k];
        if (m.legend) o += dmsb(st) + '<br>';
        o += `${st.tag ? `<span class="cm-tag">${st.tag}</span>` : ''}<span class="cm-cap">${esc(st.cap)}</span><span class="cm-n">Step ${s.k + 1} of ${m.steps.length}</span>`;
      } else if (!ctx.dplan || s.note || s.hdr != null) o += `<span class="cm-cap">${esc(s.note || (ctx.dplan ? '' : 0) || (m.cross ? 'Tap a square, then a digit. Tap a top digit and Cross out to exchange.' : 'Tap a square, then a digit. Small squares are for exchanging.'))}</span>`;
      return o;
    },
    answer(ctx, on) {
      const s = ctx.s, m = model(ctx); if (!m) return;
      if (s.mode === 'steps') { if (on && s.hold) return; if (on) { s.kBefore = s.k; s.k = m.steps.length - 1; } else if (s.kBefore != null) { s.k = s.kBefore; delete s.kBefore; } }
      else s.showAns = on;
    },
    summary: ctx => { const s = ctx.s, m = model(ctx); return { op: s.op, a: s.a, b: s.b, mode: s.mode, step: s.k + 1, steps: m ? m.steps.length : 0, answer: m ? m.answer : null, typed: Object.keys(s.vals).length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    check(ctx) {
      const s = ctx.s, m = model(ctx); s.marks = {}; let ok = 0, bad = 0, todo = 0;
      m.slots.forEach(sl => {
        const v = s.vals[sl.key] || '', e = m.exp[sl.key] || '';
        if (!v && !e) return; if (sl.small && !v) return;
        if (!v) { todo++; return; }       // not written yet is not wrong
        let good = v === e;
        if (!good && !e && v === '0' && m.zeroOK && m.zeroOK.includes(sl.key)) good = true;
        if (!good && !e && v === '0' && !sl.small) { const left = m.slots.filter(x => x.r === sl.r && !x.pre && x.c < sl.c).every(x => !m.exp[x.key]), right = m.slots.some(x => x.r === sl.r && !x.pre && x.c > sl.c && m.exp[x.key]); if (left && (right || m.rows[sl.r].q)) good = true; }
        s.marks[sl.key] = good; if (good) ok++; else bad++;
      });
      s.right = !bad && !todo; const el = document.createElement('div'); el.innerHTML = s.right && ctx.dplan && ctx.dplan.tail || '';
      const last = el.textContent.split(/\. (?=So )/).pop();       // 0.9 × 0.6 worked as 9 × 6: the problem's own answer
      s.note = bad ? `${ok} right. ${bad} to fix (red).` : todo ? (ok ? `${ok} right. Keep going.` : 'Write a digit first.') : 'All right! Well done.';
      return { ok, bad, todo, say: bad ? `${ok} right, ${bad} to fix (red)` : s.right && last ? `All right! ${last}` : s.note };
    },
    type(ctx, d) {
      const s = ctx.s, m = model(ctx); if (!s.sel || s.sel[0] === 'g') return false;
      const sl = m.slots.find(x => x.key === s.sel); if (!sl) return false;
      const v = s.vals[sl.key] || ''; s.vals[sl.key] = sl.small && s.typed > 0 && v.length === 1 ? v + d : d; s.typed++;
      if (s.marks) delete s.marks[sl.key]; s.right = false;
      if (sl.small) return;
      // the next square is the next digit the method writes: up from the ones; in long division 1 on top, then the 4 under it
      const L = m.items.filter(it => (it.k === 'ans' || it.k === 'work') && !it.pre && m.rows[it.r].h === 'big').sort((x, y) => x.s - y.s || x.r - y.r || (m.rows[x.r].dir === 'R' ? x.c - y.c : y.c - x.c)).map(it => keyOf(it.r, it.c, false)), i = L.indexOf(sl.key);
      const dir = m.rows[sl.r].dir === 'R' ? 1 : -1, nx = i >= 0 ? L.slice(i + 1).find(k => !s.vals[k]) : (m.slots.find(x => x.r === sl.r && !x.pre && x.c === sl.c + dir) || {}).key; if (nx) { s.sel = nx; s.typed = 0; }
    },
    draw(ctx) {
      const { s, v } = ctx, m = model(ctx);
      if (!m) { v.box.innerHTML = `<svg viewBox="0 0 600 160" xmlns="${NS}" role="img" aria-label="Column method"><text x="300" y="80" font-size="30" text-anchor="middle" class="t-muted">Type two numbers at the top</text></svg>`; size(ctx, 600, 160); this.pad(ctx); return; }
      this.fitRows(ctx, m);
      const g = geom(m), { Y, H, X } = g, last = m.steps.length - 1, manual = s.mode === 'manual', K = manual ? (s.showAns || s.all ? last : -1) : clamp(s.k, 0, last);
      if (!manual && s.k > last) s.k = last;
      const vis = it => manual ? (GIVEN.has(it.k) || s.showAns || s.all) : it.s <= K || (s.md && it.k === 'ans');
      // Show me: the digits written so far in black, the small exchanged digits orange, the answer blue (boxed) at the end
      const dm = ctx.mode === 'show' && !!ctx.dplan, end = dm && K === last, dmC = (it, i) => !dm ? null : s.md ? (s.md[i] ? 'var(--dm-blue)' : it.k === 'work' && (it.pre || m.rows[it.r].h === 'small') ? '#c25400' : 'var(--ink)') : it.k === 'ans' || it.k === 'rlbl' ? (end ? 'var(--dm-blue)' : 'var(--ink)') : it.k === 'work' ? (it.pre || m.rows[it.r].h === 'small' ? '#c25400' : 'var(--ink)') : null;
      if (manual && !s.sel && !s.showAns && !Object.keys(s.vals).length) { const f = m.items.filter(it => ['ans', 'work'].includes(it.k) && !it.pre && m.rows[it.r].h === 'big').sort((x, y) => x.s - y.s)[0]; if (f) s.sel = keyOf(f.r, f.c, false); }       // the first square to write in is picked
      let o = '';
      const sp = !manual && m.steps[K], bodyTop = Y[1], bodyBot = Y[Y.length - 1] + H[H.length - 1];
      // Show me writes the last place and its tens in one step ("Write 11"): both places are lit
      const two = dm && sp && sp.out, lit = dm && litOf(ctx, K), wait = !!lit && lit.wait, L0 = lit && lit.l;
      if (L0 && L0.hl && L0.band == null) { m.items.forEach(it => { if (!vis(it) || !L0.hl(it)) return; const b = boxOf(it, g); o += `<rect class="cm-band cm-lit" x="${r1(b[0] + 2)}" y="${r1(b[1] + 2)}" width="${r1(b[2] - 4)}" height="${r1(b[3] - 4)}" rx="6"/>`; }); if (!wait && sp && sp.hr != null) o += `<rect class="cm-band" x="${r1(X(0))}" y="${r1(Y[sp.hr])}" width="${C * m.ncol}" height="${r1(H[sp.hr])}"/>`; }
      else if (wait) { if (L0 && L0.band != null) o += `<rect class="cm-band" x="${r1(X(L0.band))}" y="${r1(bodyTop)}" width="${C}" height="${r1(bodyBot - bodyTop)}"/>`; }
      else if (sp && K > 0) { (two ? sp.hc.concat(sp.hc[0] + 1) : sp.hc || []).forEach(c => { if (c >= 0 && c < m.ncol) o += `<rect class="cm-band" x="${r1(X(c))}" y="${r1(bodyTop)}" width="${C}" height="${r1(bodyBot - bodyTop)}"/>`; }); if (sp.hr != null) o += `<rect class="cm-band" x="${r1(X(0))}" y="${r1(Y[sp.hr])}" width="${C * m.ncol}" height="${r1(H[sp.hr])}"/>`; }
      Object.keys(s.col).forEach(id => { const mm = id.match(/^c(-?\d+)$/); if (mm && +mm[1] < m.ncol) o += `<rect x="${r1(X(+mm[1]))}" y="${r1(bodyTop)}" width="${C}" height="${r1(bodyBot - bodyTop)}" style="fill:${s.col[id]};fill-opacity:.18" pointer-events="none"/>`; });
      if (!m.dec || m.DD) m.pv.forEach((p, c) => { if (p == null || !PV[p]) return; const on = s.hdr === c; o += `<g data-h="${c}"><rect class="cm-h${on ? ' on' : ''}" x="${r1(X(c) + 3)}" y="${r1(Y[0])}" width="${C - 6}" height="${r1(H[0])}" rx="8"/>${T(X(c) + C / 2, Y[0] + H[0] / 2, PV[p][0], PV[p][0].length > 3 ? C * 0.3 : C * 0.36, 'cm-ht')}</g>`; });
      m.rows.forEach((row, r) => { if (row.h !== 'big') return; const [c0, c1] = row.g || [0, m.ncol - 1]; for (let c = c0; c <= c1; c++) o += `<rect class="cm-sq" x="${r1(X(c))}" y="${r1(Y[r])}" width="${C}" height="${r1(H[r])}"/>`; });
      if (m.bracket) for (let c = -m.left; c < 0; c++) o += `<rect class="cm-sq" x="${r1(X(c))}" y="${r1(Y[m.bracket.r])}" width="${C}" height="${r1(H[m.bracket.r])}"/>`;
      if (sp && K > 0 && !wait) m.items.forEach(it => { if (it.s !== K && it.x !== K && !(two && it.s === K - 1 && it.k === 'ans')) return; const b = boxOf(it, g); o += `<rect class="cm-new" x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="6"/>`; });
      m.lines.forEach(l => { if (manual || l.s <= K) o += `<line class="cm-line" data-ls="${l.s}" x1="${r1(X(l.c0 - (l.c0 > 0 ? 0.15 : (m.op === '÷' ? 0.15 : 1))))}" x2="${r1(X(l.c1 + 1) + 4)}" y1="${r1(Y[l.r] + H[l.r])}" y2="${r1(Y[l.r] + H[l.r])}"/>`; });
      if (m.bracket) { const yt = Y[m.bracket.r], yb = yt + H[m.bracket.r], x0 = X(0); o += `<path class="cm-line" stroke-width="4.5" stroke-linejoin="round" d="M ${r1(x0 - 8)} ${r1(yb + 2)} Q ${r1(x0 + 8)} ${r1((yt + yb) / 2)} ${r1(x0 - 2)} ${r1(yt)} L ${r1(X(m.bracket.c1) + 4)} ${r1(yt)}"/>`; }
      m.dots.forEach(d => { if (manual || d.s <= K) o += `<circle class="cm-pt" cx="${r1(X(d.c + 1))}" cy="${r1(Y[d.r] + H[d.r] * 0.82)}" r="${r1(C * 0.075)}"/>`; });
      const preAt = {};
      if (manual) m.slots.forEach(sl => { if (sl.pre) preAt[sl.r + ',' + sl.c] = 1; });
      m.items.forEach(it => { if (it.pre && vis(it)) preAt[it.r + ',' + it.c] = 1; });
      const selI = ctx.sel && ctx.sel.i;
      m.items.forEach((it, i) => {
        if (!vis(it)) return;
        const t = textOf(it, g, preAt), b = boxOf(it, g), hid = s.hid[i] && !s.all, c = s.col['i' + i] || dmC(it, i);
        o += `<g class="cm-d${selI === i ? ' sel' : ''}" data-it="${i}"><rect class="hit" x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="6"/>` +
          (hid ? `<rect class="qbox" x="${r1(b[0] + 4)}" y="${r1(b[1] + 4)}" width="${r1(b[2] - 8)}" height="${r1(b[3] - 8)}" rx="6"/>` + T(t[0], t[1], '?', t[2] * 0.8, 'qtxt')
            : T(t[0], t[1], it.t, t[2], 'cm-' + (['given', 'sign', 'ph', 'work', 'ans', 'rlbl'].includes(it.k) ? it.k : 'given')).replace('class="cm-', c ? `style="fill:${esc(c)}" class="cm-` : 'class="cm-')) + '</g>';
        const crossed = manual ? (s.showAns ? it.x != null : s.crossed[keyOf(it.r, it.c, it.pre)]) : (it.x != null && it.x <= K);
        if (crossed && !hid) o += cross(t, it, i);
      });
      if (manual && !s.showAns && !s.all) {
        m.slots.forEach(sl => {
          const b = boxOf(sl, g), val = s.vals[sl.key] || '', mk = s.marks && s.marks[sl.key], sel = s.sel === sl.key;
          const rb = m.rows[sl.r].q && m.bracket && sl.c > m.bracket.c1 && sl.c <= m.bracket.c1 + String(s.b).length;       // the remainder's box is seen
          o += `<rect class="cm-slot${sl.small || rb ? ' small' : ''}${sel ? ' sel' : ''}${mk === true ? ' ok' : mk === false ? ' bad' : ''}" data-slot="${sl.key}" x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="5"/>`;
          if (val) { const t = textOf(sl, g, preAt); o += T(t[0], t[1], val, t[2], mk === false ? 'cm-xt' : 't-ink'); if (s.crossed[sl.key]) o += cross(t, { t: val }); }
        });
        if (m.cross) m.items.forEach(it => { if (it.k === 'given' && it.c >= 0) { const b = boxOf(it, g), kk = 'g' + keyOf(it.r, it.c, false); if (s.sel === kk) o += `<rect x="${r1(b[0] + 2)}" y="${r1(b[1] + 2)}" width="${r1(b[2] - 4)}" height="${r1(b[3] - 4)}" rx="5" fill="none" stroke="var(--q)" stroke-width="3" pointer-events="none"/>`; o += `<rect class="cm-slot" data-slot="${kk}" x="${r1(b[0] + C * 0.4)}" y="${r1(b[1])}" width="${r1(b[2] - C * 0.4)}" height="${r1(b[3])}"/>`; } });
      }
      if (end && !s.md) { const an = m.items.filter(it => it.k === 'ans' || it.k === 'rlbl'); if (an.length) { const r = an[0].r, c0 = Math.min(...an.map(it => it.c)), c1 = Math.max(...an.map(it => it.c)); o += `<rect class="cm-ansbox" x="${r1(X(c0) + 1)}" y="${r1(Y[r] + 3)}" width="${r1((c1 - c0 + 1) * C - 2)}" height="${r1(H[r] - 6)}" rx="10" fill="none" stroke="var(--dm-blue)" stroke-width="4.5" pointer-events="none"/>`; } }
      // bring-down arrows: the head's tip is the line's end, along the line (straight down)
      m.arrows.forEach(a => {
        if (!(manual ? (s.showAns || s.all) : a.s <= K)) return;
        const x = X(a.c) + C * 0.86, y0 = Y[a.r0] + H[a.r0] * 0.92, y1 = Y[a.r1] + H[a.r1] * 0.12, cur = !manual && a.s === K, w = cur ? 3.5 : 2.5;
        // the dashes stop short of the head and a solid piece runs into its tip, so the head never floats in a gap
        o += `<g class="cm-arrow${cur ? ' cur' : ''}" stroke-width="${w}" data-tip="${r1(x)},${r1(y1)}" data-dir="0,1"><line x1="${r1(x)}" x2="${r1(x)}" y1="${r1(y0)}" y2="${r1(y1 - 16)}" stroke-dasharray="7 5"/>` +
          `<line class="cm-shaft" x1="${r1(x)}" x2="${r1(x)}" y1="${r1(y1 - 16)}" y2="${r1(y1 - 1.5)}"/><path class="cm-head" d="M ${r1(x - 7)} ${r1(y1 - 12)} L ${r1(x)} ${r1(y1)} L ${r1(x + 7)} ${r1(y1 - 12)}"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${r1(g.W)} ${r1(g.Ht)}" xmlns="${NS}" role="img" aria-label="Column method: ${esc(m.title)}">${o}</svg>`;
      size(ctx, g.W, g.Ht);
      this.pad(ctx);
    },
    pad(ctx) {       // manual mode: the digit pad under the picture
      const s = ctx.s, m = ctx._m; let p = ctx.root.querySelector('.cm-pad');
      if (s.mode !== 'manual' || !m) { if (p) p.remove(); return; }
      if (!p) { p = document.createElement('div'); p.className = 'cm-pad'; ctx.v.note.after(p); p.addEventListener('click', e => { const b = e.target.closest('[data-pd]'); if (b) this.padKey(ctx, b.dataset.pd); }); if (window.ResizeObserver) new ResizeObserver(() => { if (p.isConnected) this.padRoom(ctx, p); }).observe(p); }   // the side column is set after the pad is made
     
      // with Show me: one row under the picture (4 columns in the side column), Check at its end, so the picture stays big
      const row = !!ctx.dplan; p.classList.toggle('cm-one', row); padStyle();
      p.innerHTML = '0123456789'.split('').map(d => `<button type="button" data-pd="${d}" aria-label="${d}">${d}</button>`).join('') +
        `<button type="button" class="wide" data-pd="erase">Erase</button>` + (m.cross ? `<button type="button" class="wide" data-pd="cross">Cross out</button>` : '') + (row ? `<button type="button" class="wide go" data-pd="check">Check</button>` : '');
      this.padRoom(ctx, p);
    },
    // in the side column, a sum of 3 or more numbers can leave the keys too little room, and they would cover Show me | Try it:
    // then Erase and Check go beside 8 and 9, and if that is not enough the keys get lower
    padRoom(ctx, p) {
      p.classList.remove('cm-tight', 'cm-low'); const sw = ctx.root.querySelector('.wy-mode'); if (!sw || !ctx.root.classList.contains('wy-side')) return;
      const over = () => p.getBoundingClientRect().top < sw.getBoundingClientRect().bottom - 1;
      if (over()) p.classList.add('cm-tight'); if (over()) p.classList.add('cm-low');
    },
    padKey(ctx, k) {
      const s = ctx.s;
      if (k === 'check') { ctx.act(() => { const r = def.check(ctx); ctx.toast(r.say); }); return; }
      if (/^\d$/.test(k)) { if (!s.sel || s.sel[0] === 'g') return ctx.toast('Tap a square first'); return ctx.act(() => this.type(ctx, k)); }
      if (!s.sel) return ctx.toast('Tap a square first');
      if (k === 'erase') ctx.act(() => { delete s.vals[s.sel]; delete s.crossed[s.sel]; delete s.crossed[s.sel.replace(/^g/, '')]; if (s.marks) delete s.marks[s.sel]; s.typed = 0; s.right = false; });
      if (k === 'cross') ctx.act(() => { const kk = s.sel.replace(/^g/, ''); s.crossed[kk] = !s.crossed[kk]; });
    },
    parts: '[data-it], [data-h], [data-slot]',
    partLabel: (ctx, el) => { const m = ctx._m; if (el.dataset.it != null && m) return 'Digit ' + m.items[+el.dataset.it].t; if (el.dataset.h != null && m) return PV[m.pv[+el.dataset.h]][1] + ' column'; return 'Square'; },
    part(ctx, el) { const d = el.closest && el.closest('.wyt [data-it], .wyt [data-h]'); return d ? (d.dataset.it != null ? 'i' + d.dataset.it : 'c' + d.dataset.h) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, d = el.closest && el.closest('[data-it]'), h = el.closest && el.closest('[data-h]'), sl = el.closest && el.closest('[data-slot]');
      if (sl && s.mode === 'manual') { s.sel = sl.dataset.slot; s.typed = 0; ctx.draw(); return; }       // a square: select it (nothing changes)
      // a tap acts at once (no pop-up): a digit hides (?) or shows; a heading says what the place means
      if (d) { const i = +d.dataset.it; return ctx.act(() => { if (s.hid[i]) delete s.hid[i]; else { s.hid[i] = true; s.all = false; } }); }
      if (h) { const c = +h.dataset.h; return ctx.act(() => { s.hdr = s.hdr === c ? null : c; }); }
      void at;
    },
    mount(ctx) {
      const { v } = ctx;
      // swipe the picture left / right = Next step / Back (steps mode)
      let sw = null;
      v.box.addEventListener('pointerdown', e => { if (e.button) return; sw = { x: e.clientX, y: e.clientY, el: e.target }; v.box.setPointerCapture(e.pointerId); });
      v.box.addEventListener('pointerup', e => {
        if (!sw) return; const g = sw; sw = null; const dx = e.clientX - g.x, dy = e.clientY - g.y, s = ctx.s, m = model(ctx);
        if (Math.hypot(dx, dy) < 12) return this.tap(ctx, g.el, TK.util.pt(e));
        if (s.mode === 'steps' && m && Math.abs(dx) > 70 && Math.abs(dx) > Math.abs(dy) * 1.5) {
          if (dx < 0) ctx.act(() => { if (s.k >= m.steps.length - 1) { ctx.toast('This is the last step'); return false; } s.k++; });
          else ctx.act(() => { if (s.k <= 0) { ctx.toast('This is the first step'); return false; } s.k--; });
        }
      });
      v.box.addEventListener('pointercancel', () => { sw = null; });
      ctx.root.addEventListener('keydown', e => {
        if (e.target.closest && e.target.closest('.wy-pop')) return;
        const s = ctx.s, m = model(ctx); if (!m) return;
        if (s.mode === 'steps' && (e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !e.target.closest('.wy-svg [tabindex]')) { e.preventDefault(); ctx.act(() => { const k = s.k + (e.key === 'ArrowRight' ? 1 : -1); if (k < 0 || k >= m.steps.length) return false; s.k = k; }); }
        else if (s.mode === 'manual' && /^\d$/.test(e.key) && s.sel) { e.preventDefault(); this.padKey(ctx, e.key); }
      });
    },
    itC(ctx, pred) { const m = model(ctx); if (!m) return null; const g = geom(m), i = m.items.findIndex(pred); if (i < 0) return null; const b = boxOf(m.items[i], g); return P2S(ctx, b[0] + b[2] / 2, b[1] + b[3] / 2); },
    help: [
      { demo: 'tap', say: 'Tap Next step to see the next move and what it means.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="next"]')] }) },
      { demo: 'drag', say: 'Or swipe the picture left for the next step, right to go back.', show: ctx => { const r = TK.util.elR(ctx, '.wy-svg svg'); return { pts: r ? [[r.right - 40, r.top + r.height / 2], [r.left + r.width / 2, r.top + r.height / 2], [r.left + 40, r.top + r.height / 2]] : [null] }; } },
      { demo: 'tap', say: 'Tap a digit to hide it (?). Tap it again to show it.', show: ctx => ({ tap: true, pts: [def.itC(ctx, it => it.k === 'given') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Tap a heading (H, T, O) to hear what the place means.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-h]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Write it myself (in the gear): tap a square, then a digit. Check marks your work.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Step by step reads the school words (exchange, DMSB); pause on a step and ask what comes next.',
      'Hide a digit (tap it) to make a "what goes here?" question from any step.',
      'Write it myself turns the same problem into practice with Check (red squares to fix).',
      'Color a place column with the pen\'s Color parts to link it to bundles or the place value chart.'],
    coach: [
      { at: ctx => TK.util.elR(ctx, '[data-cc="next"]'), say: 'Tap Next step to work the problem one step at a time.', side: 'below' },
      { at: ctx => { const r = TK.util.elR(ctx, '.wy-svg svg'); return r && r.width ? r : null; }, say: 'Tap a digit to hide it, or a heading to hear what the place means.', side: 'right' },
      HELPBTN],
    model, normOp,
  };
  void R2S;
  TK.define(def);
})();
