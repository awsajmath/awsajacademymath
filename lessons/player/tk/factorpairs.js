/* Kit tool: factor pairs. Key and set-up keys as before: { k: 'factorpairs', n: 12 }. The pairs are ? cards; the array under them
   shows n dots in rows. On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the array's corner up or down = try
   another number of rows (equal rows find a pair and show it); tap a ? card = show the pair and build it as an array; tap a
   shown card = build it (when it is built: hide it again, ? × ?); tap the array = turn it (equal rows) or 1 more row.
   Under the picture: Rows − / + and how many factor pairs (a "?" to show). Behind the gear: Number − / +, Turn it,
   Show every pair, Hide every pair. Show steps: each pair as an array (rows of columns), then how many pairs. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W4 = window.AwsajW4; if (!TK || !W1 || !W4) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const CWD = 196, CHT = 64, PER = 4, MAXN = 400, TOP = 12, PAD = 10;
  const pairs = n => { const out = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) out.push([a, n / a]); return out; };
  const cols = s => Math.ceil(s.n / s.rows);
  const maxR = s => Math.min(60, s.n);
  const sp = s => { const c = cols(s); return Math.min(76, 640 / Math.max(1, c), 440 / Math.max(1, s.rows)); };
  const showArr = s => s.rows > 0 && cols(s) <= 60 && s.rows <= 60;
  /* the layout: the cards (per in a row, cs times their size) over the array, or in a column beside it (side). The drawing
     is as wide as the cards or the array (and its corner handle), no wider; fit() picks the layout that draws the dots
     biggest in the room and then fills it most (fluid: 'both': bigger cards in a tall room) */
  function lay(s, f) {
    f = f || s._fit || {};
    const ps = pairs(s.n), cs = f.cs || 1, side = !!f.side, per = Math.max(1, Math.min(ps.length, f.per || PER)), rows = Math.ceil(ps.length / per);
    const CW = CWD * cs, CH = CHT * cs, gx = 14, gy = 14 * cs, cw = per * (CW + gx) - gx, ch = rows * (CH + gy) - gy;
    const arr = showArr(s), r = s.rows, c = cols(s), d = sp(s), aw = arr ? c * d + 20 + 52 : 0, ah = arr ? r * d + 20 + 36 : 0;
    let W, H, cx0, cy0, ox, oy;
    if (side && arr) {
      W = PAD + cw + 30 + aw + PAD; H = TOP + Math.max(ch, ah) + 8;
      cx0 = PAD + CW / 2; cy0 = TOP + Math.max(0, (ah - ch) / 2); ox = PAD + cw + 30 + 10; oy = TOP + 10 + Math.max(0, (ch - ah) / 2);
    } else {
      W = Math.max(cw, aw) + PAD * 2; cx0 = W / 2 - (per - 1) / 2 * (CW + gx); cy0 = TOP;
      ox = (W - 52 - c * d) / 2; oy = TOP + ch + 24 + 10; H = arr ? oy + r * d + 10 + 36 : TOP + ch + 20;
    }
    return { W, H, cs, CW, CH, d, r, c, ox, oy, arr, card: i => [cx0 + (i % per) * (CW + gx), cy0 + Math.floor(i / per) * (CH + gy)] };
  }
  // the layout for this room: the dots as big as they can be (within 3%), then the cards as big as the room allows
  function fit(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, set = f => Object.defineProperty(s, '_fit', { value: f, writable: true, configurable: true, enumerable: false });
    if (!(rm.w > 40 && rm.h > 40)) return set({});
    const opts = [], n = Math.min(pairs(s.n).length, PER);
    [false, true].forEach(side => { for (let per = 1; per <= n; per++) [1, 1.2, 1.4].forEach(cs => { const L = lay(s, { side, per, cs }), k = Math.min(rm.w / L.W, rm.h / L.H); opts.push({ f: { side, per, cs }, k, fill: (L.W * k) * (L.H * k) / (rm.w * rm.h), cpx: k * cs }); }); });
    const top = Math.max(...opts.map(o => o.k)), ok = opts.filter(o => o.k >= top * 0.97);
    // then the layout that fills the most of the room (the cards up to 1.4 times as big), the bigger cards first
    ok.sort((a, b) => b.fill - a.fill || b.cpx - a.cpx);
    set(ok[0].f);
  }
  /* ---------------- Show me (22 Dec; picture and moves: AwsajArr, array.js): all the factors in order (1, 2, 3 ... until the
     pairs meet), is it prime, the common factors of two numbers, is 6 a factor of 42, the prime in a list */
  const spn = (k, x) => `<span class="dm-${k}">${x}</span>`, bb = x => `<b>${x}</b>`;
  const facs = n => { const p = pairs(n); return [...new Set(p.map(x => x[0]).concat(p.map(x => x[1]).reverse()))]; };
  const small = h => `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:.72em">${h}</span>`;
  // Try it: share n into rows (a small pair), or only write the other number of the pair
  function findTry(ARR, n, g, no) {
    const [a, b] = g[g.length - 1], left = no.length ? `${no.length > 3 ? `${no[0]} to ${no[no.length - 1]}` : no.join(', ')}: some left over.<br>` : '', ask = g.map(p => `${p[0]} × [[${p[1]}]] = ${n}`).join(' and '), hint = `Share ${n} into ${a} equal rows. How many in each row?`;
    const d = a >= 2 && a <= 10 && b <= 12 && ARR.try.deal({ look: 'dots', R: a, C: b, col: 'row', rl: { t: `${a} rows`, k: 'y' } }, `Try ${a} rows. Share all ${n}.`, n); return d || { ask: left + ask + '.', hint };
  }
  function planAll(ARR, n, asPairs) {
    const ps = pairs(n), F = facs(n), E = TK.EQ, L = [], hue = ['o', 'g'], item = (p, i, k) => ({ t: `${p[0]} × ${p[1]}`, k: k || hue[i % 2] }), D = (m, x) => Object.assign({ look: 'pairs', n, list: ps.slice(0, m).map((p, i) => item(p, i)), slots: ps.length, R: ps[m - 1][0], C: ps[m - 1][1] }, x);
    if (n < 4 || n > 100 || ps.length < 2) return null;
    L.push({ say: `Start with 1. 1 row of ${n}: ${spn('o', `1 × ${n}`)}.`, D: D(1), mv: [['in', 'li0'], ['rows']], try: false });
    const rest = ps.slice(1), per = Math.ceil(rest.length / 3); let i = 1;
    while (i < ps.length) {
      const g = ps.slice(i, i + per), a = ps[i - 1][0] + 1, z = g[g.length - 1][0], no = []; for (let k = a; k < z; k++) if (n % k) no.push(k);
      i += g.length;
      L.push({ say: `${g.length > 1 || a < z ? `Try ${Array.from({ length: Math.min(4, z - a + 1) }, (_, j) => a + j).join(', ')}${z - a > 3 ? ` … ${z}` : ''}` : `Try ${z}`}. ${g.map((p, j) => spn(hue[(i - g.length + j) % 2], `${p[0]} × ${p[1]}`)).join(' and ')}.${no.length ? `<br>${no.length > 3 ? `${no[0]} to ${no[no.length - 1]}` : no.join(', ')}: some left over.` : ''}`, D: D(i), mv: [['in', g.map((_, j) => 'li' + (i - g.length + j)).join(',')], ['rows']], try: findTry(ARR, n, g, no) });
    }
    const q = ps[ps.length - 1], list = asPairs ? ps.map(p => `${p[0]} × ${p[1]}`).join(', ') : F.join(', ');
    L.push({ try: { ask: `Stop. The pairs meet in the middle.<br>How many factor pairs did we find? [[${ps.length}]]`, hint: 'Count the pairs in the list.' }, say: `Stop. The pairs meet in the middle (${q[0]} and ${q[1]}).<br>${asPairs ? `Factor pairs of ${n}` : `Factors of ${n}`}: ${spn('a', list)}.`.replace('class="dm-a"', 'class="dm-a" style="white-space:normal"') + E.end('Going in order means none is missed.', `${bb(n)} has ${bb(asPairs ? ps.length : F.length)} ${asPairs ? 'factor pair' : 'factor'}s.`), D: Object.assign(D(ps.length), { list: ps.map((p, j) => item(p, j, 'a')), R: q[0], C: q[1] }), mv: [['in', 'li']], try: (asPairs ? ps.length : F.length) <= 6 && !asPairs ? { ask: `All the factors of ${n}, in order:<br>${F.map(x => `[[${x}]]`).join(', ')}`, hint: 'Read the pairs. Start with 1.' } : null });
    return { kind: 'all', steps: ARR.steps(L), eq: d => small(`<b>${asPairs ? 'factor pairs' : 'factors'} of</b>${E.g(n)}${d ? (list.length < 15 ? E.a(list, true) : E.a(`${asPairs ? ps.length : F.length} in all`, true)) : E.a('', false)}`), hint: 'Tap a ? card to find a pair.' };
  }
  function planPrime(ARR, n, verdict, list) {
    const E = TK.EQ, L = [], ps = pairs(n), prime = ps.length === 1 && n > 1; if (n > 100) return null;
    const ask = d => list ? small(`<b>factors of</b>${E.g(n)}${E.a(`1, ${n}`, d)}`) : small(`<b>is</b>${E.g(n)}<b>prime?</b>${E.a(verdict || (prime ? 'Yes' : 'No'), d)}`), D = x => Object.assign({ look: 'pairs', n, slots: 3, list: [{ t: `1 × ${n}`, k: 'o' }], R: 1, C: n }, x);
    if (n === 1) { L.push({ say: 'A prime number has exactly 2 factors.', D: D({}), mv: [['in', 'li0']] }, { say: `1 × 1 = 1. The only factor of 1 is ${bb(1)}.`, D: D({}), mv: [['rows']] }, { say: `1 has only 1 factor. ${spn('a', 'No')}, 1 is not prime.` + E.end('A prime number needs 2 different factors.', `${bb(1)} is not prime.`), D: D({ list: [{ t: '1 factor', k: 'a' }] }), mv: [['in', 'li0']] }); return { kind: 'prime', eq: ask, steps: ARR.steps(L) }; }
    L.push({ say: `${list ? 'Start with 1.' : 'A prime number has only 2 factors: 1 and itself.'}<br>${spn('o', `1 × ${n}`)} always works.`, D: D({}), mv: [['in', 'li0'], ['rows']], try: false });
    if (prime) {
      const t = [2, 3, 5, 7].filter(k => k * k <= n), k = t[t.length - 1] || 2; if (n === 2) { L.push({ say: 'Look for another pair. 2 rows of 1 is the same pair, turned.', D: D({ R: 2, C: 1 }), mv: [['rows']] }); }
      else (t.length ? t : [2]).slice(0, 3).forEach(q => { const c = Math.floor(n / q); L.push({ say: `Try rows of ${q}: ${bb(n - c * q)} left over.${q === k && t.length > 0 ? ' No other pair.' : ''}`, D: D({ R: c, C: q, ex: n - c * q, exl: `${n - c * q} left over` }), mv: [['rows'], ['pop', 'ex'], ['in', 'exl']], try: ARR.try.rows({ look: 'dots', R: c, C: q, col: 'row', cl: { t: `${q} in each row`, k: 'y' } }, `Make rows of ${spn('y', q)} until you can't make 1 more. Tap +.`, { of: n }) || { ask: `Try rows of ${spn('y', q)}: [[${n - c * q}]] left over.`, hint: `Count in ${q}s. Stop before ${n}. How many more to ${n}?` } }); });
      L.push({ say: `The only factors are ${spn('a', 1)} and ${spn('a', n)}.<br>${n} is ${spn('a', 'prime')}.` + E.end('It has exactly 2 factors.', `${bb(n)} is prime: only 1 and ${bb(n)}.`), D: D({ list: [{ t: `1 × ${n}`, k: 'a' }] }), mv: [['in', 'li0']], try: { ask: `The only factors are [[1]] and [[${n}]].<br>${n} is [[prime|not prime:prime]].`, hint: 'A prime number has just 2 factors.' } });
    } else {
      const q = ps[1]; L.push({ say: `Look for another pair. Try rows: ${spn('g', `${q[0]} × ${q[1]}`)} works. None left over.`, D: D({ list: [{ t: `1 × ${n}`, k: 'o' }, { t: `${q[0]} × ${q[1]}`, k: 'g' }], R: q[0], C: q[1] }), mv: [['rows'], ['in', 'li1']], try: findTry(ARR, n, [q], []) });
      const F = facs(n); L.push({ say: `Factors: ${spn('a', F.join(', '))}.<br>More than 2 factors, so ${n} is ${spn('a', 'not prime')}.`.replace('class="dm-a"', 'class="dm-a" style="white-space:normal"') + E.end(`${q[0]} and ${q[1]} are factors too.`, `${bb(n)} is composite.`), D: D({ list: ps.slice(0, 5).map(p => ({ t: `${p[0]} × ${p[1]}`, k: 'a' })), slots: Math.min(5, ps.length), R: q[0], C: q[1] }), mv: [['in', 'li']], try: { ask: `Factors: ${F.join(', ')}.<br>${n} is [[prime|not prime:not prime]].`, hint: 'A prime number has just 2 factors.' } });
    }
    return { kind: 'prime', eq: ask, steps: ARR.steps(L) };
  }
  function planCommon(ARR, a, b, great) {
    const A = facs(a), Bf = facs(b), C = A.filter(x => Bf.includes(x)), g = C[C.length - 1], E = TK.EQ; if (A.length > 9 || Bf.length > 9 || a > 100 || b > 100 || a === b) return null;
    const row = (n, F, st) => ({ n, F: F.map(x => ({ t: String(x), k: st >= 4 && (great ? x === g : C.includes(x)) ? 'a' : st >= 3 && C.includes(x) ? 'g' : 'n' })) }), D = st => ({ look: 'two', rows: [row(a, A, st)].concat(st >= 2 ? [row(b, Bf, st)] : []) });
    const lst = (n, F, st) => { const q = F.slice(1, -1), bl = q.slice(0, 5); return bl.length ? ARR.try.box({ look: 'two', rows: st === 1 ? [{ n, F: [] }] : [row(a, A, 1), { n, F: [] }] }, `The factors of ${spn('y', n)}, in order:<br>1, ${q.map(x => bl.includes(x) ? `[[${x}]]` : x).join(', ')}, ${n}`, { hint: `Try 2, 3, 4 … Which ones go into ${n} with none left over?` }) : false; };
    const nw = h => h.replace('class="dm-a"', 'class="dm-a" style="white-space:normal"');
    return { kind: 'common', eq: d => small(great ? `<b>greatest in both</b>${E.g(a)}${E.g(b)}${E.a(g, d)}` : `<b>in both</b>${E.g(a)}${E.g(b)}${E.a(C.join(', '), d)}`), steps: ARR.steps([
      { say: `List the factors of ${spn('y', a)} in order.`, D: D(1), mv: [['pop', 'f0_', { gap: 280 }]], try: lst(a, A, 1) },
      { say: `List the factors of ${spn('y', b)} in order.`, D: D(2), mv: [['pop', 'f1_', { gap: 280 }]], try: lst(b, Bf, 2) },
      { say: 'Find the numbers that are in both lists.', D: D(3), mv: C.map(x => ['in', `f0_${A.indexOf(x)}.,f1_${Bf.indexOf(x)}.`]), try: C.length < 7 ? { ask: `Which numbers are in both lists?<br>${C.map(x => `[[${x}]]`).join(', ')}`, hint: 'Start with 1. Go along both lists, in order.' } : null },
      { say: nw(great ? `In both: ${C.join(', ')}.<br>The greatest is ${spn('a', g)}.` : `The common factors are ${spn('a', C.join(', '))}.`) + E.end(great ? `${g} goes into ${a} and into ${b}.` : 'Common means in both lists.', great ? `The greatest common factor is ${bb(g)}.` : `Common factors are in both lists.`), D: D(4), mv: [['in', C.map(x => `f0_${A.indexOf(x)}.,f1_${Bf.indexOf(x)}.`).join(',')]], try: great ? { ask: `In both: ${C.join(', ')}.<br>The greatest is [[${g}]].`, hint: 'Greatest means the biggest one.' } : false }]) };
  }
  function planWhich(ARR, xs) {
    const E = TK.EQ, pr = xs.filter(x => x > 1 && pairs(x).length === 1), no = xs.filter(x => !pr.includes(x)); if (pr.length !== 1 || xs.length < 2 || xs.length > 5 || xs.some(x => x > 100)) return null;
    const p = pr[0], pt = x => x === 1 ? 'only 1 factor' : pairs(x)[1].join(' × '), D = st => ({ look: 'two', rows: xs.map(x => ({ n: x, F: st >= 2 && x !== p ? [{ t: pt(x), k: 'g' }] : st >= 3 && x === p ? [{ t: `only 1 × ${p}`, k: 'a' }] : [] })) });
    return { kind: 'which', eq: d => small(`<b>prime number</b>${E.a(p, d)}`), steps: ARR.steps([
      { say: 'A prime number has only 2 factors: 1 and itself.', D: D(1), mv: [['pop', 'n']] },
      { say: `Look for another pair: ${no.map(x => `${x} = ${pt(x)}`).join(', ')}. Not prime.`, D: D(2), mv: xs.map((x, i) => ['in', `f${i}_`]) },
      { say: `${p} has no other pair. ${spn('a', p)} is prime.` + E.end(`Its only factors are 1 and ${p}.`, `${bb(p)} is prime.`), D: D(3), mv: [['in', `f${xs.indexOf(p)}_`]] }]) };
  }
  // 7 × 6 = 7 × 3 × 2: r rows of c, k times (split one number into its factor pair)
  function planSplit(ARR, a, b, r, c, k, end) {
    const E = TK.EQ, rc = r * c, T = rc * k, n = a * b === T ? (b === c * k && a === r ? b : a) : 0; if (!n || k > 10 || k < 2 || rc < 2) return null;
    const D = (st, x) => Object.assign({ look: 'box', xs: Array(k).fill(c), ys: [r], xl: Array(k).fill(0).map((_, j) => st === 1 || j === 0 ? { t: String(c), k: j % 2 ? 'g' : 'o' } : null), yl: [{ t: String(r), k: 'y' }], cells: [Array(k).fill(0).map((_, j) => ({ t: st >= 2 ? String(rc) : '', f: j % 2 ? 'g' : 'o', k: 't' }))] }, x);
    return { kind: 'split', eq: d => `${E.g(a)}${E.op('×')}${E.g(b)}${E.op('=')}${E.a(T, d)}`, steps: ARR.steps([
      { say: `Split ${bb(n)} into a factor pair: ${n === b ? `${c} × ${k}` : `${k} × ${r}`}.<br>Now there are ${bb(k)} equal parts.`, try: false, D: D(1, { cap: { t: `${a} × ${b}`, k: 'y' } }), mv: [['in', 'xl']] },
      { say: `Work out one part: ${r} × ${c} = ${bb(rc)}.`, D: D(2), mv: [['in', 'ct']] },
      { say: `${k} parts of ${rc}: ${rc} × ${k} = ${spn('a', T)}.` + E.end('The order you multiply in does not change the answer.', `Split into a factor pair. ${bb(`${a} × ${b} = ${T}`)}.`), D: D(2, { top: { t: String(T), k: 'a' } }), mv: [['in', 'top,tb']] }]) };
  }
  function splitOf(ARR, t, P) {
    const A = String(ARR.words(P).at || '').replace(/\s+/g, ' '), u = t.replace(/[\[\]]/g, ' ').replace(/\s+/g, ' '); if (/true|false|do not work/i.test(t)) return null;
    let m = A.match(/(?<![\d×] ?)(\d+) × (\d+) = (\d+) × (\d+) × (\d+)(?: = (\d+) × (\d+))?/) || u.match(/(?<![\d×] ?)(\d+) × (\d+) = (\d+) × (\d+) × (\d+)(?: = (\d+) × (\d+))?/);
    if (m) { const [, a, b, x, y, z, p, q] = m.map(Number); if (a * b !== x * y * z) return null; return (p ? p === x * y : a === x) ? planSplit(ARR, a, b, x, y, z) : (!q || q === y * z) ? planSplit(ARR, a, b, y, z, x) : null; }
    if ((m = u.match(/Find (\d+) × (\d+)\..{0,12}Split (?:the )?(\d+) into (\d+) × (\d+)/i))) { const [, a, b, n, x, y] = m.map(Number); return n === b ? planSplit(ARR, a, b, a, x, y) : planSplit(ARR, a, b, y, b, x); }
    if ((m = u.match(/Find (\d+) × (\d+)\. Use a factor pair of (\d+)/i))) { const [, a, b, n] = m.map(Number), p = pairs(n); if (p.length < 2) return null; const q = p[p.length - 1]; return n === a ? planSplit(ARR, a, b, q[0], b, q[1]) : planSplit(ARR, a, b, a, q[1], q[0]); }
    return null;
  }
  function isFactor(ARR, k, n) { const rem = n % k, q = Math.floor(n / k); return q < 1 || n > 100 ? null : ARR.plan({ kind: 'factor', a: k, b: q, R: q, C: k, T: q * k, N: n, rem, by: 'c', end: q, pre: [], post: [], verdict: rem ? 'No' : 'Yes' }, { look: 'dots' }); }
  function demoFP(ctx, P) { const p = demoFP0(ctx, P); return p || !window.AwsajArr ? p : window.AwsajArr.more(P, { look: 'dots' }); }
  function demoFP0(ctx, P) {
    const ARR = window.AwsajArr; if (!ARR || !ctx.start || !P || !P.text) return null; const n = JSON.parse(ctx.start).n, w = ARR.words(P), t = w.t.replace(/(\d)\.(?=\d+ ×)/g, '$1. '), V = ARR.vals(P), giv = TK.numsIn(t.replace(/\[[^\]]*\]/g, ' ')); let m;
    if (/factor tree|prime factors|0\.\d|half a factor/i.test(t)) return null;
    const sp = splitOf(ARR, t, P); if (sp) return sp;
    if ((m = t.match(/\bis (\d+) a factor of (\d+)\b/i)) && +m[2] === n && !(t.match(/true/i))) { const q = isFactor(ARR, +m[1], n); if (q) return q; }
    if ((m = t.match(/greatest number/i)) && /none left/i.test(t)) { const v = [...new Set(giv.filter(x => x > 5))]; if (v.length === 2) return planCommon(ARR, v[0], v[1], true); }
    if ((m = t.match(/common factors?\s*(?:of|for)?\s*(\d+)\s*(?:and|,)\s*(\d+)/i) || t.match(/factors of (\d+) and (\d+)/i))) { const F = facs(+m[1]).filter(x => +m[2] % x === 0), g = /greatest|highest/i.test(t); return V.length && !V.some(x => F.includes(x)) ? null : planCommon(ARR, +m[1], +m[2], g); }
    for (const p of pairs(n)) for (const [a, b] of [p, [p[1], p[0]]]) { let G = null; try { G = ARR.goal(P, a, b, n, { w }); } catch (e) { /* */ } if (G && !(G.kind === 'tell' || G.kind === 'mul' && G.fromAns)) { const q = ARR.plan(G, { look: 'dots' }); if (q) return q; } }
    if ((m = t.match(/\bis\s+(\d+)\s+(?:a\s+)?prime/i)) && +m[1] === n) return planPrime(ARR, n);
    if ((m = t.match(/\b(\d+) (?:has no|does not have any) factors/i)) && pairs(+m[1]).length === 1) return planPrime(ARR, +m[1], 0, true);
    if (/two factors|2 factors/i.test(t) && /find .{0,12}number/i.test(t) && V.length === 1 && V[0] === n) return null;
    if (/(?:circle|which|find) .{0,24}prime number/i.test(t) && giv.includes(n)) return planWhich(ARR, giv);
    if (/true|false|says|\bwhy\b|venn|product|even|odd|more factor|times/i.test(t)) return null;
    if ((m = t.match(/(?:factors?|factor pairs?|factor bug|rainbow)\s*(?:of|for)\s*(\d+)/i) || t.match(/\b(?:ab|[a-z] × [a-z]) = (\d+)/) || (/different ways/i.test(t) ? t.match(/(\d+) \w+ stand in equal rows/) : null)) && +m[1] === n && giv.filter(x => x !== n && n % x && !/circle/i.test(t)).length === 0) {
      const F = facs(n), pr = pairs(n).length; if (V.length && V.filter(x => F.includes(x) || x === pr || x === F.length).length < V.length * 0.6) return null;
      if (pairs(n).length === 1) return n > 1 ? planPrime(ARR, n, 0, !/prime/i.test(t)) : null;
      return planAll(ARR, n, /pairs?\b|\bab =|[a-z] × [a-z] =/i.test(t) && !/list the factors|find all the factors\b/i.test(t));
    }
    return null;
  }

  const def = {
    key: 'factorpairs', title: 'Factor pairs', icon: '✖', place: 'tab', kit: 'Table', fluid: 'both', headH: 0, winId: 'p-factorpairs',
    demo: demoFP,
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) { const n = clamp(int(cfg.n, 12), 1, MAXN); return { n, rows: 1, rev: { n: true, r: true } }; },
    // the number and the rows are the steppers under the picture: only how many pairs is a reading (a "?" to show)
    read(ctx) { return [{ k: 'k', label: 'Factor pairs', val: String(pairs(ctx.s.n).length), big: true }]; },
    controls(ctx) {
      const s = ctx.s, eq = s.n % s.rows === 0, ps = pairs(s.n);
      return [
        { t: 'step', k: 'n', label: 'Number', val: s.n, opt: true, min: 1, max: MAXN, inc: () => this.setN(ctx, s.n + 1), dec: () => this.setN(ctx, s.n - 1) },
        { t: 'step', k: 'r', label: 'Rows', val: s.rows, min: 1, max: maxR(s), inc: () => this.stepRows(ctx, 1), dec: () => this.stepRows(ctx, -1) },
        { t: 'btn', k: 'turn', label: 'Turn it', ic: 'turn', opt: true, dis: !eq || s.n / s.rows > 60 || s.rows * s.rows === s.n, why: !eq ? 'Only equal rows turn' : s.rows * s.rows === s.n ? 'A square looks the same' : 'Too many rows', run: () => { s.rows = s.n / s.rows; } },
        { t: 'btn', k: 'all', label: 'Show every pair', ic: 'eye', opt: true, dis: ps.every((_, i) => s.rev['p' + i]), why: 'Every pair shows', run: () => { ps.forEach((_, i) => { s.rev['p' + i] = true; }); } },
        { t: 'btn', k: 'none', label: 'Hide every pair', ic: 'eyeoff', opt: true, dis: !ps.some((_, i) => s.rev['p' + i]), why: 'Every pair is ? × ?', run: () => { ps.forEach((_, i) => { s.rev['p' + i] = false; }); s.all = false; } },
      ];
    },
    setN(ctx, v) {
      const s = ctx.s; if (v < 1 || v > MAXN) { ctx.toast(v < 1 ? 'The number is at least 1' : `The number is at most ${MAXN}`); return false; }
      s.n = v; s.rows = 1; s.rev = { n: true, r: true }; s.col = {}; s.all = false;
    },
    stepRows(ctx, d) {
      const s = ctx.s, r = s.rows + d;
      if (r < 1) { ctx.toast('One row is the least'); return false; }
      if (r > maxR(s)) { ctx.toast('Every dot has its own row'); return false; }
      this.setRows(ctx, r);
    },
    note(ctx) { if (ctx.s.D && ctx.mode === 'show') return ''; const s = ctx.s, c = cols(s); if (!showArr(s)) return ''; return s.n % s.rows === 0 ? `<span class="w2-big">${s.rows} ${s.rows === 1 ? 'row' : 'rows'} of ${c} = ${s.n}</span>` : `<span>${s.rows} rows: not equal rows (${s.n % s.rows} left over)</span>`; },
    // what the model shows (tools_touch_test): the number, the rows (and their columns when equal), the pairs on show, how many pairs (when shown)
    shows(ctx) {
      if (ctx.s.D && ctx.mode === 'show') return [String(ctx.s.n)].concat(window.AwsajArr.words1(ctx).flatMap(t => t.match(/\d+/g) || []));
      const s = ctx.s, out = [String(s.n), String(s.rows)];
      if (showArr(s) && s.n % s.rows === 0) out.push(String(s.n / s.rows));
      pairs(s.n).forEach((p, i) => { if (ctx.shown('p' + i)) out.push(`${p[0]} × ${p[1]}`, String(p[0]), String(p[1])); });
      if (ctx.shown('k')) out.push(String(pairs(s.n).length));
      return out;
    },
    // Show steps: each pair (its card lit) built as an array, with how many pairs so far (a few at a time when there are
    // many), then how many pairs
    steps(ctx) {
      const s = ctx.s, ps = pairs(s.n), per = Math.ceil(ps.length / 8), out = [], pl = k => `${k} ${k === 1 ? 'pair' : 'pairs'}`;
      for (let i = 0; i < ps.length; i += per) {
        const grp = ps.slice(i, i + per), last = grp[grp.length - 1], k = i + grp.length;
        out.push({ say: grp.map(p => `${p[0]} ${p[0] === 1 ? 'row' : 'rows'} of ${p[1]}: ${p[0]} × ${p[1]} = ${s.n}`).join('. ') + `. ${pl(k)} so far`,
          hi: grp.map((_, j) => `[data-pair="${i + j}"]`).concat(['[data-arr]']), run: S => { grp.forEach((p, j) => { S.rev['p' + (i + j)] = true; }); S.rows = last[0]; } });
      }
      out.push({ say: `${s.n} has ${ps.length} factor ${ps.length === 1 ? 'pair' : 'pairs'}`, hi: '[data-pair]', run: S => { S.rev.k = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s, ps = pairs(s.n); return { n: s.n, rows: s.rows, pairs: ps.map(p => p.join('x')), shown: ps.map((p, i) => ctx.shown('p' + i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    setRows(ctx, r) {
      const s = ctx.s; s.rows = clamp(Math.round(r), 1, maxR(s));
      if (s.n % s.rows === 0) { const a = Math.min(s.rows, s.n / s.rows), i = pairs(s.n).findIndex(p => p[0] === a); if (i >= 0) s.rev['p' + i] = true; }
    },
    draw(ctx) {
      if (window.AwsajArr && window.AwsajArr.draw(ctx, 'Factor pairs')) return;
      fit(ctx);
      const { s, v } = ctx, ps = pairs(s.n), sel = ctx.sel || {}, L = lay(s), { W, H, CW, CH } = L;
      let g = '';
      ps.forEach((p, i) => {
        const [x, y] = L.card(i), on = ctx.shown('p' + i), c = s.col['p' + i];
        g += `<g data-pair="${i}"><rect class="w4-card${on ? '' : ' q'}${sel.pair === i ? ' hi' : ''}" x="${x - CW / 2}" y="${y}" width="${CW}" height="${CH}" rx="${14 * L.cs}"${c ? ` style="fill:${c}"` : ''}/>` +
          W4.txt(x, y + CH / 2 + 1, on ? `${p[0]} × ${p[1]}` : '? × ?', 30 * L.cs, on ? 'w4-tok' : 'w4-tq') + '</g>';
      });
      if (L.arr) {
        const { r, c, d, ox, oy } = L, col = s.col.a, eq = s.n % r === 0;
        g += `<g data-arr="1"><rect class="w4-arr${sel.arr ? ' hi' : ''}${eq ? ' eq' : ''}" x="${ox - 10}" y="${oy - 10}" width="${c * d + 20}" height="${r * d + 20}" rx="12"/>`;
        for (let k = 0; k < s.n; k++) { const i = Math.floor(k / c), j = k % c; g += `<circle class="w4-dot" cx="${ox + j * d + d / 2}" cy="${oy + i * d + d / 2}" r="${d * 0.4}"${col ? ` style="fill:${col}"` : ''}/>`; }
        g += '</g>';
        const hx = ox + c * d + 10, hy = oy + r * d + 10;
        g += `<g data-handle="1"><circle class="w4-grip" cx="${hx}" cy="${hy}" r="22"/><path class="w4-gripm" d="M${hx - 8} ${hy - 3} L${hx} ${hy + 6} L${hx + 8} ${hy - 3}"/></g>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Factor pairs of ${s.n}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-pair], [data-arr], [data-handle]',
    partLabel: (ctx, el) => el.dataset.pair != null ? 'Pair ' + (+el.dataset.pair + 1) : el.dataset.arr ? 'The array' : 'The corner: drag for more rows',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-pair], .wyt [data-arr]'); return c ? (c.dataset.arr ? 'a' : 'p' + c.dataset.pair) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'a' && !(/^p\d+$/.test(id) && +id.slice(1) < pairs(ctx.s.n).length)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a ? card shows its pair and builds it; a shown card builds it (built: hides it);
    // the array turns (equal rows) or takes 1 more row
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const p = el.closest && el.closest('[data-pair]'), a = el.closest && el.closest('[data-arr], [data-handle]');
      if (p) {
        const i = +p.dataset.pair, pr = pairs(s.n)[i];
        if (!ctx.shown('p' + i)) return ctx.act(() => { s.rev['p' + i] = true; s.rows = pr[0]; });
        if (s.rows !== pr[0] && s.rows !== pr[1]) return ctx.act(() => { s.rows = pr[0]; });
        return ctx.act(() => { s.rev['p' + i] = false; s.all = false; });
      }
      if (a) {
        if (s.n % s.rows === 0 && s.rows * s.rows !== s.n && s.n / s.rows <= 60) { ctx.act(() => { s.rows = s.n / s.rows; }); return ctx.toast(`${s.rows} rows of ${s.n / s.rows}: turned, the same pair`); }
        if (s.rows >= maxR(s)) return ctx.toast('Every dot has its own row');
        return ctx.act(() => this.setRows(ctx, s.rows + 1));
      }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        // rows follow the finger in screen px from where the drag started (the picture grows while it moves)
        grab: el => { const h = el.closest && el.closest('[data-handle]'); if (!h) return null; const r = h.getBoundingClientRect(), a = ctx.toScreen(0, 0), b = ctx.toScreen(0, sp(ctx.s)); return { y0: r.top + r.height / 2, px: Math.max(8, b[1] - a[1]), r0: ctx.s.rows }; },
        over: (ref, p, e) => { const s = ctx.s; if (!ref.saved) { ctx.save(); ref.saved = true; } const r = clamp(ref.r0 + Math.round((e.clientY - ref.y0) / ref.px), 1, maxR(s)); if (r !== s.rows) { this.setRows(ctx, r); ctx.draw(); } return { text: s.n % s.rows === 0 ? `${s.rows} rows of ${s.n / s.rows}` : `${s.rows} rows: ${s.n % s.rows} left over`, go: s.n % s.rows === 0 }; },
        drop: (ref, p, e) => { const s = ctx.s; if (!ref.saved) ctx.save(); this.setRows(ctx, clamp(ref.r0 + Math.round((e.clientY - ref.y0) / ref.px), 1, maxR(s))); ctx.draw(); },
        noRing: () => true,
      });
    },
    pairC(ctx, i) { const s = ctx.s, ps = pairs(s.n), L = lay(s); i = Math.min(i, ps.length - 1); const [x, y] = L.card(i); return P2S(ctx, x, y + L.CH / 2); },
    gripC(ctx, dr = 0) { const L = lay(ctx.s); return P2S(ctx, L.ox + L.c * L.d + 10, L.oy + (L.r + dr) * L.d + 10); },
    help: [
      { demo: 'drag', say: 'Drag the corner down for more rows. Equal rows make a pair.', show: ctx => ({ pts: [def.gripC(ctx), def.gripC(ctx, 1)] }) },
      { demo: 'step', say: 'Use Rows − and + under the picture for 1 less or 1 more row.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap a ? card to show a pair and build it.', show: ctx => ({ tap: true, pts: [def.pairC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap the array to turn it: rows become columns.', show: ctx => { const L = lay(ctx.s); return { tap: true, pts: [P2S(ctx, L.ox + L.c * L.d / 2, L.oy + L.d / 2)] }; } },
      { demo: 'field', say: 'How many pairs? Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="k"]')] }) },
    ],
    tips: ['Start with 1 row and add rows one at a time: which numbers of rows are equal rows?',
      'A pair and its turn (3 × 4 and 4 × 3) are the same pair: the cards show each pair once.',
      'A square number has a pair with the same factor twice (5 × 5).',
      'Prime numbers have only one pair: 1 × the number.'],
    coach: [
      { at: ctx => { const p = def.gripC(ctx); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the corner down for more rows.', side: 'right' },
      { at: ctx => { const p = def.pairC(ctx, 0); return p && { left: p[0] - 98, top: p[1] - 32, right: p[0] + 98, bottom: p[1] + 32, width: 196, height: 64 }; }, say: 'Tap a ? card to show a pair.', side: 'below' },
      HELPBTN],
    pairs, R2S,
  };
  TK.define(def);
})();
