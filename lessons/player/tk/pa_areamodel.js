/* Kit tool: areamodel (Area model / grid method; planned tool, batch A). Set-up keys (every shape the lessons use):
     multiply: { k: 'areamodel', a, b, split: "place" | [[parts of a], [parts of b]], units: true | false, showParts, write, answer }
     divide:   { k: 'areamodel', mode: 'divide', area, b, a: "?", answer }      (b = the known side; a = the missing side)
     fraction: { k: 'areamodel', mode: 'fraction', a: "1/2", b: "1/3" }       (mixed numbers "1 1/2" too)
   Multiply: the side that splits into more parts runs across (a on a tie), so "7 rows of 12" has 12 across; "place" splits by
   place value (34 -> 30 + 4, 2.5 -> 2 + 0.5). Unit squares (units mode) when units is true or a × b <= 225 with both sides
   up to 15; else a sketch roughly to scale (every part at least a thumb wide, marked "not to scale" when the minimum changed it).
   Divide: the area is built up in chunks of the known side (partial quotients); the "?" side is the sum of the chunks.
   Fraction: a unit square (two when a side is over 1), a shaded across, b shaded down, the overlap hatched; the product is
   written stacked.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Taps act at once: tap a part = show its product (tap
   again = hide it); tap a side number = pick it (Split by place value / Split in two / One part under the picture); drag a
   red handle = move the split (the total stays the same: distributive property). Divide: tap the part that is left = take
   the biggest easy chunk; tap a chunk = show or hide its area. Fractions: tap the overlap = show or hide its size.
   Under the picture: multiply: Across − / +, Down − / + (and the picked side's split); divide: Chunk − / + and Take it;
   fractions: Across − / +, Down − / +. The total (or the missing side, or the overlap) is the "?" reading. Behind the gear:
   Model (Multiply, Divide, Fractions), Unit squares On | Off, Show every product, divide: Area − / +, Side − / +, Give
   the chunks back. Show steps: each part's product, then add the parts (divide: each chunk, then add the chunks). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, P2S, elC, HELPBTN, size } = TK.util;
  const { num, fin, round, nfmt, frac, fracStr, expr } = PA;
  const W = 1100, LX = 170, TY = 110, RW = 860, RHmax = 520;
  const sum = a => round(a.reduce((x, y) => x + y, 0), 6);
  // place-value parts: 7423 -> [7000, 400, 20, 3]; 2.5 -> [2, 0.5]
  function place(v) {
    const out = [], s = String(round(Math.abs(v), 6)), [ip, fp] = s.split('.');
    [...ip].forEach((d, i) => { if (+d) out.push(+d * 10 ** (ip.length - 1 - i)); });
    [...(fp || '')].forEach((d, i) => { if (+d) out.push(round(+d / 10 ** (i + 1), 6)); });
    return out.length ? out.slice(0, 5) : [v];
  }
  const okParts = (p, v) => Array.isArray(p) && p.length && p.every(x => fin(num(x)) && num(x) > 0) && Math.abs(sum(p.map(num)) - v) < 1e-6;
  function init(cfg) {
    const c = cfg || {}, mode = c.mode === 'divide' ? 'div' : c.mode === 'fraction' ? 'frac' : 'mul';
    if (mode === 'frac') {
      const fa = frac(c.a) || { n: 1, d: 2 }, fb = frac(c.b) || { n: 1, d: 3 };
      return { mode, fa, fb, rev: { fa: true, fb: true } };
    }
    if (mode === 'div') {
      let A = num(c.area), d = num(c.b);
      if (!(A > 0)) A = 91; if (!(d > 0) || !Number.isInteger(d)) d = 7;
      return { mode, A: Math.round(A), d, ch: [], ans: c.answer != null ? c.answer : null, rev: { A: true, d: true } };
    }
    let a = num(c.a), b = num(c.b); if (!(a > 0)) a = 23; if (!(b > 0)) b = 14;
    let pa = place(a), pb = place(b);
    if (Array.isArray(c.split)) { if (okParts(c.split[0], a)) pa = c.split[0].map(num); if (okParts(c.split[1], b)) pb = c.split[1].map(num); }
    const across = pb.length > pa.length ? 'b' : 'a';
    const s = { mode, a, b, across, xs: across === 'a' ? pa : pb, ys: across === 'a' ? pb : pa, units: false, write: !!c.write, ans: c.answer != null ? c.answer : null, rev: { a: true, b: true } };
    const X = sum(s.xs), Y = sum(s.ys), int = Number.isInteger(X) && Number.isInteger(Y);
    s.units = int && (c.units === true ? Math.max(X, Y) <= 30 : c.units === false ? false : X * Y <= 225 && Math.max(X, Y) <= 15);
    if (c.showParts) s.ys.forEach((y, i) => s.xs.forEach((x, j) => { s.rev['r' + i + '_' + j] = true; }));
    return s;
  }
  // multiply geometry: column widths, row heights (drawing units), cell size (units mode)
  // the rectangle's height is held to its room (fluid 'both': a short room draws a flatter sketch, so the picture is bigger)
  function geo(s) {
    const X = sum(s.xs), Y = sum(s.ys), HI = s._hi || RHmax;
    if (s.units) { const cell = Math.min(RW / X, HI / Y, 90); return { X, Y, cell, w: X * cell, h: Y * cell, ws: s.xs.map(x => x * cell), hs: s.ys.map(y => y * cell), ns: false }; }
    const w = RW, h = clamp(RW * Y / X, Math.min(200, HI), HI), ws = W1.fitW(s.xs, w, 118), hs = W1.fitW(s.ys, h, 96);
    const ns = ws.some((v, i) => Math.abs(v - s.xs[i] / X * w) > 3) || hs.some((v, i) => Math.abs(v - s.ys[i] / Y * h) > 3) || Math.abs(h - RW * Y / X) > 3;
    return { X, Y, cell: 0, w, h, ws, hs, ns };
  }
  const cum = a => a.reduce((o, v) => (o.push(o[o.length - 1] + v), o), [0]);
  const tone = v => v >= 100 ? 'r0' : v >= 10 ? 'r1' : 'r2';
  // divide: the chunks so far and what is left
  const divLeft = s => round(s.A - s.d * sum(s.ch), 6);
  const quo = s => { const q = Math.floor(s.A / s.d + 1e-9), r = round(s.A - q * s.d, 6); return { q, r }; };
  const divAns = s => s.ans != null ? String(s.ans) : (() => { const { q, r } = quo(s); return r ? `${q} r ${nfmt(r)}` : String(q); })();
  // fraction mode: the product in lowest terms (stacked on screen)
  const fprod = s => fracStr(s.fa.n * s.fb.n, s.fa.d * s.fb.d, true);
  const fstr = f => fracStr(f.n, f.d);
  // the fractions the Across / Down steppers go through (smallest first), with the one in use when it is not in the list
  const FL = (() => { const o = []; [2, 3, 4, 5, 6, 8, 10, 12].forEach(d => { for (let n = 1; n < d; n++) if (PA.gcd(n, d) === 1) o.push({ n, d }); });
    [[3, 2], [4, 3], [5, 4], [7, 4], [2, 1], [5, 2]].forEach(([n, d]) => o.push({ n, d })); return o.sort((a, b) => a.n / a.d - b.n / b.d); })();
  const fList = f => FL.some(x => x.n * f.d === f.n * x.d) ? FL : FL.concat([f]).sort((a, b) => a.n / a.d - b.n / b.d);
  const fIdx = (L, f) => L.findIndex(x => x.n * f.d === f.n * x.d);
  // a side's − / + step: 1, or its smallest place (2.5 -> 0.1)
  const stepOf = v => PA.places(v) ? 10 ** -PA.places(v) : 1;
  // a side split in two (one part to start with): 7 -> 5 + 2, 4 -> 2 + 2
  const halves = v => v > 5 ? [5, round(v - 5, 6)] : [Math.ceil(v / 2), Math.floor(v / 2)];

  /* ---------------- Show me (22 Dec; the picture, the reader and the moves are the shared AwsajArr, array.js):
       small sides      squares: count the rows, or split after 5
       2 to 4 digits    draw the box, split the sides by place value, multiply each part, add the parts
       tens, hundreds   5 × 60 is 5 × 6 tens
       divide           fill the box with easy chunks of the side you know, what is left each time, add the chunks (+ left over)
       fractions        the columns, the rows, the parts where they cross, out of all the parts */
  const N0 = x => String(x).replace(/^\d+/, w => w.replace(/\B(?=(\d{3})+(?!\d))/g, ',')), sp = (k, x) => `<span class="dm-${k}">${x}</span>`, bb = x => `<b>${x}</b>`, EO = '<span class="eq-op">=</span>', KEY = ['o', 'g', 'y'];
  const unitOf = v => v % 1000 === 0 ? [1000, 'thousand'] : v % 100 === 0 ? [100, 'hundred'] : v % 10 === 0 ? [10, 'ten'] : [1, 'one'];
  // the box with its parts filled up to row i, column j
  const upTo = (D, i, j) => Object.assign(D, { cells: D.cells.map((r, y) => r.map((c, x) => (y < i || (y === i && x <= j) ? c : null))) });
  const TEN = ['one', 'tenth', 'hundredth', 'thousandth', 'ten-thousandth'], decs = v => (String(round(v, 6)).split('.')[1] || '').length;
  function planMul(ARR, G, a, b, xs, ys) {
    const X = sum(xs), Yv = sum(ys), T0 = a * b, L = [], E = TK.EQ, post = G.post || [], pre = G.pre || [], add = (say, D, mv, tr) => L.push({ say, D, mv, try: tr });
    if (xs.length > 4 || ys.length > 2 || post.length > 1 || pre.length > 1) return null;
    const chainL = post[0], end = chainL ? chainL.r : T0, one = [[null]], lab = v => [{ t: N0(v), k: 'y' }];
    const box = o => Object.assign({ look: 'box', xs: [X], ys: [Yv], xl: lab(X), yl: lab(Yv), cells: one }, o);
    if (pre[0]) add(`First: ${N0(pre[0].a)} ${{ '*': '×', '/': '÷', '+': '+', '-': '−' }[pre[0].op]} ${N0(pre[0].b)} = ${bb(N0(pre[0].r))}.`, box({}), [['in', 'xl,yl']]);
    add(`Draw a box. The sides are ${sp('y', N0(a))} and ${sp('y', N0(b))}.`, box({}), [['in', 'c'], ['in', 'xl,yl']]);
    let why, echo = `${bb(N0(a))} times ${bb(N0(b))} is ${bb(N0(T0))}.`, last, lastD, lastMv;
    if (xs.length === 1 && ys.length === 1) {
      const [u, un] = unitOf(X), [w, wn] = unitOf(Yv), m = X / u * (Yv / w), z = u * w, zn = { 1: 'one', 10: 'ten', 100: 'hundred', 1000: 'thousand' }[z]; if (z === 1 || !zn) return null;
      const say = (v, k, n) => k === 1 ? N0(v) : `${N0(v / k)} ${n}${v / k === 1 ? '' : 's'}`, D = c => box({ xl: [{ t: say(X, u, un), k: 'o' }], yl: [{ t: say(Yv, w, wn), k: w > 1 ? 'g' : 'y' }], cells: [[c]] });
      add(`${N0(X)} is ${sp('o', say(X, u, un))}.${w > 1 ? ` ${N0(Yv)} is ${sp('g', say(Yv, w, wn))}.` : ''}`, D(null), [['in', 'xl,yl']]);
      add(`${N0(Yv / w)} × ${N0(X / u)} = ${N0(m)}, so it is ${sp('o', `${N0(m)} ${zn}${m === 1 ? '' : 's'}`)}.`, D({ f: 'o', t: `${N0(m)} ${zn}${m === 1 ? '' : 's'}` }), [['in', 'ct']]);
      why = `${w > 1 ? `Tens times ${un}s make ${zn}s` : `Multiply the ${un}s`}.`; last = d => `${N0(m)} ${zn}${m === 1 ? '' : 's'} = ${d ? sp('a', N0(T0)) : bb(N0(T0))}.`; lastD = d => box({ cells: [[{ f: 'a', t: N0(T0), k: d ? 'a' : 't' }]] }); lastMv = [['in', 'ct']];
    } else {
      const parts = (v, p) => p.length > 1 ? `${N0(v)} = ${p.map(N0).join(' + ')}` : null, spl = [parts(X, xs), parts(Yv, ys)].filter(Boolean), names = xs.concat(ys).some(v => v >= 100) ? 'by place value' : 'into tens and ones';
      const xl = xs.map((v, j) => ({ t: N0(v), k: xs.length > 1 ? 'n' : 'y' })), yl = ys.map((v, i) => ({ t: N0(v), k: ys.length > 1 ? KEY[i] : 'y' }));
      const D = (n, c) => ({ look: 'box', xs, ys, xl, yl, cells: ys.map((y, i) => xs.map((x, j) => i < n ? { t: N0(x * y), f: ys.length > 1 ? KEY[i] : KEY[j % 2] } : null)), cap: c || null });
      add(`Split the side${spl.length > 1 ? 's' : ''} ${xs.concat(ys).every(v => v < 100 && (v % 10 === 0 || v < 10)) ? names : 'into parts'}: ${spl.join(', and ')}.`, D(0), [['in', 'xl,yl'], ['in', 'c']], { ask: `Split the side${spl.length > 1 ? 's' : ''}: ${[[X, xs], [Yv, ys]].filter(q => q[1].length > 1).map(([v, p]) => `${N0(v)} = ${p.map(x => `[[${N0(x)}]]`).join(' + ')}`).join(', and ')}.`, hint: 'Look at each digit. What is it worth?' });
      const big = xs.length > 2 && ys.length > 1, rs = ys.map(y => y * X);
      // up to 4 parts: one part at a time, so the class works out each one
      if (xs.length * ys.length <= 4) ys.forEach((y, i) => xs.forEach((x, j) => add(`${N0(y)} × ${N0(x)} = ${sp(ys.length > 1 ? KEY[i] : KEY[j % 2], N0(x * y))}.`, upTo(D(ys.length), i, j), [['in', `ct${i}_${j}`]], { ask: `${N0(y)} × ${N0(x)} = [[${N0(x * y)}]].`, hint: 'Use the 2 sides of this part.' })));
      else ys.forEach((y, i) => add(`${xs.map((x, j) => `${N0(y)} × ${N0(x)} = ${sp(ys.length > 1 ? KEY[i] : KEY[j % 2], N0(x * y))}`).join('. ')}.${big ? `<br>Add: ${bb(N0(rs[i]))}.` : ''}`, D(i + 1, big ? { t: rs.slice(0, i + 1).map(N0).join(' and '), k: 'n' } : null), xs.map((x, j) => ['in', `ct${i}_${j}`]).concat(big ? [['in', 'cap']] : []), { ask: `${xs.map((x, j) => `${N0(y)} × ${N0(x)} = [[${N0(x * y)}]]`).join('. ')}.${big ? `<br>Add: [[${N0(rs[i])}]].` : ''}`, hint: 'Use the 2 sides of each part.' }));
      const terms = big ? rs : [].concat(...ys.map(y => xs.map(x => x * y)));
      why = `The parts fill the whole box, so together they are ${N0(a)} × ${N0(b)}.`; last = d => `Add the parts: ${terms.map(N0).join(' + ')} = ${d ? sp('a', N0(T0)) : bb(N0(T0))}.`; lastD = d => D(ys.length, { t: `${N0(T0)} in all`, k: d ? 'a' : 'n' }); lastMv = [['light', 'c'], ['in', 'cap']];
    }
    const U = G.unit ? ` square ${{ m: 'meters', cm: 'cm', in: 'inches', ft: 'feet' }[G.unit] || G.unit}` : '';
    const so = d => `<br>${U ? `Area = ${sp('a', N0(T0) + U)}` : `So ${N0(a)} × ${N0(b)} = ${d ? sp('a', N0(T0)) : bb(N0(T0))}`}.`, vd = G.verdict ? `<br>The answer is ${sp('a', G.verdict)}.` : '';
    add(last(!chainL) + (chainL ? '' : so(true) + vd + E.end(why, echo)), lastD(!chainL), lastMv);
    let eq = d => `${E.g(N0(a))}${E.op('*')}${E.g(N0(b))}${EO}${E.a(N0(T0), d)}`;
    if (chainL) {
      const q = chainL, ot = near(q.a, T0) ? q.b : q.a, S = { '*': '×', '/': '÷', '+': '+', '-': '−' }[q.op], sm = `${N0(q.a)} ${S} ${N0(q.b)}`;
      add(`${{ '+': 'Add', '-': near(q.a, T0) ? 'Take away' : 'Take it from', '*': 'Now multiply by', '/': 'Now divide by' }[q.op]} ${sp('y', N0(ot))}: ${sm} = ${sp('a', N0(q.r))}.${vd}${E.end('The box is only the first part of the problem.', `First ${bb(N0(T0))}, then ${bb(N0(q.r))}.`)}`, Object.assign(lastD(false), { cap: { t: `${sm} = ${N0(q.r)}`, k: 'a' } }), [['in', 'cap']]);
      const m = `${E.g(N0(a))}${E.op('*')}${E.g(N0(b))}`; eq = d => `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:.82em">${near(q.a, T0) ? `${m}${E.op(q.op)}${E.g(N0(q.b))}` : `${E.g(N0(q.a))}${E.op(q.op)}${q.op === '/' ? '(' : ''}${m}${q.op === '/' ? ')' : ''}`}${EO}${E.a(N0(q.r), d)}</span>`;
    }
    return { kind: 'mul', eq: ARR.oneLine(eq), steps: ARR.steps(L), end, hint: 'Tap a part to see its product.' };
  }
  // 0.3 × 0.4: a whole square cut into 10 columns and 10 rows, 100 small squares
  function tenths(ARR, a, b) {
    if (!(a > 0 && a < 1 && b > 0 && b < 1 && decs(a) === 1 && decs(b) === 1)) return null;
    const E = TK.EQ, L = [], m = Math.round(a * 10), n = Math.round(b * 10), T = N0(round(a * b, 6)), add = (say, D, mv, tr) => L.push({ say, try: tr, D: Object.assign({ look: 'frac', an: m, ad: 10, bn: n, bd: 10, names: [N0(a), N0(b)] }, D), mv }), ts = k => `${k} tenth${k === 1 ? '' : 's'}`;
    add(`This is 1 whole square. Cut it into 10 columns. Shade ${sp('o', N0(a))}: ${ts(m)}.`, { st: 1 }, [['in', 'fa'], ['in', 'la']], false);
    add(`Now cut it into 10 rows. ${sp('g', N0(b))} is ${n} of the rows.`, { st: 2 }, [['in', 'fb'], ['in', 'lb']], false);
    add(`All the parts in 1 whole: 10 × 10 = ${bb(100)}.`, { st: 2 }, null);
    add(`Look where the colors cross: ${m} × ${n} = ${bb(m * n)} part${m * n === 1 ? '' : 's'}.`, { st: 3 }, [['pop', 'fo', { gap: 60 }]]);
    add(`${m * n} of 100 parts is ${m * n} hundredth${m * n === 1 ? '' : 's'}.<br>So ${N0(a)} × ${N0(b)} = ${sp('a', T)}.` + E.end('Tenths times tenths make hundredths.', `${bb(N0(a))} times ${bb(N0(b))} is ${bb(T)}.`), { st: 4, cap: { t: `${m * n} of 100 parts`, k: 'a' } }, [['in', 'cap']]);
    return { kind: 'mul', eq: ARR.oneLine(d => `${E.g(N0(a))}${E.op('*')}${E.g(N0(b))}${EO}${E.a(T, d)}`), steps: ARR.steps(L), end: round(a * b, 6), hint: 'Tap a part to see its product.' };
  }
  // 3.4 × 0.5: the same box, the sides split into ones, tenths and hundredths
  function planDec(ARR, a, b, xs, ys) {
    if (xs.length > 4 || ys.length > 3) return null; const g = tenths(ARR, a, b); if (g) return g;
    const E = TK.EQ, L = [], M = (x, y) => N0(round(x * y, 6)), T = M(a, b), many = xs.length * ys.length > 1, add = (say, D, mv) => L.push({ say, D, mv });
    const [X, Y] = [round(sum(xs), 6), round(sum(ys), 6)], xl = xs.map(v => ({ t: N0(v), k: xs.length > 1 ? 'n' : 'y' })), yl = ys.map((v, i) => ({ t: N0(v), k: ys.length > 1 ? KEY[i] : 'y' }));
    const D = (n, c) => ({ look: 'box', xs, ys, xl, yl, cells: ys.map((y, i) => xs.map((x, j) => i < n ? { t: M(x, y), f: ys.length > 1 ? KEY[i] : KEY[j % 2] } : null)), cap: c || null });
    add(`Draw a box. The sides are ${sp('y', N0(a))} and ${sp('y', N0(b))}.`, { look: 'box', xs: [X], ys: [Y], xl: [{ t: N0(X), k: 'y' }], yl: [{ t: N0(Y), k: 'y' }], cells: [[null]] }, [['in', 'c'], ['in', 'xl,yl']]);
    if (many) add(`Split the side${xs.length > 1 && ys.length > 1 ? 's' : ''} by place value: ${[[X, xs], [Y, ys]].filter(q => q[1].length > 1).map(([v, p]) => `${N0(v)} = ${p.map(N0).join(' + ')}`).join(', and ')}.`, D(0), [['in', 'xl,yl'], ['in', 'c']]);
    // 0.5 × 0.4: 5 tenths × 4 tenths = 20 hundredths
    const pl = v => { const k = decs(v), m = Math.round(v * 10 ** k); return k ? `${m} ${TEN[k]}${m === 1 ? '' : 's'}` : N0(v); };
    const how = (x, y) => { const k = decs(x) + decs(y), m = Math.round(x * 10 ** decs(x)) * Math.round(y * 10 ** decs(y)); return k && k < 5 ? `${pl(y)} × ${pl(x)} = ${N0(m)} ${TEN[k]}${m === 1 ? '' : 's'}.<br>` : ''; };
    if (many) ys.forEach((y, i) => xs.forEach((x, j) => add(`${how(x, y)}${N0(y)} × ${N0(x)} = ${sp(ys.length > 1 ? KEY[i] : KEY[j % 2], M(x, y))}.`, upTo(D(ys.length), i, j), [['in', `ct${i}_${j}`]])));
    add(`${many ? `Add the parts: ${[].concat(...ys.map(y => xs.map(x => M(x, y)))).join(' + ')} = ${sp('a', T)}.<br>` : ''}${many ? '' : how(a, b)}So ${N0(a)} × ${N0(b)} = ${sp('a', T)}.` + E.end(many ? `The parts fill the whole box, so together they are ${N0(a)} × ${N0(b)}.` : `${TEN[decs(a)][0].toUpperCase() + TEN[decs(a)].slice(1)}s times ${TEN[decs(b)]}s make ${TEN[decs(a) + decs(b)]}s.`, `${bb(N0(a))} times ${bb(N0(b))} is ${bb(T)}.`), D(ys.length, { t: `${T} in all`, k: 'a' }), [['light', 'c'], ['in', 'cap']]);
    return { kind: 'mul', eq: ARR.oneLine(d => `${E.g(N0(a))}${E.op('*')}${E.g(N0(b))}${EO}${E.a(T, d)}`), steps: ARR.steps(L), end: round(a * b, 6), hint: 'Tap a part to see its product.' };
  }
  function planDiv(ARR, G, A, d) {
    const q = Math.floor(A / d), rem = A - q * d, E = TK.EQ, L = [], add = (say, D, mv, tr) => L.push({ say, D, mv, try: tr }); if (!q || (G.post || []).length || (G.pre || []).length) return null;
    const ch = q < 10 && q > 5 ? [5, q - 5] : place(q); if (ch.length > 4) return null;
    const miss = G.kind === 'miss', side = { t: N0(d), k: 'y' }, F = f => f % 2 ? 'g' : 'o';
    add(`${miss ? `${N0(d)} times what is ${sp('y', N0(A))}?` : `The box has ${sp('y', N0(A))} inside.`} One side is ${sp('y', N0(d))}. Find the other side.`, { look: 'box', xs: [q], ys: [d], xl: [{ t: '?', k: 'q' }], yl: [side], cells: [[{ t: N0(A), k: 'y' }]] }, [['in', 'c'], ['in', 'xl,yl']]);
    let left = A;
    ch.forEach((p, i) => {
      // the largest easy number that fits: 4 × 20 is too big, so 10
      const was = left, u = 10 ** (String(p).length - 1), up = q < 10 && q > 5 ? 0 : p + u, big = up && (up < 10 * u || i === 0) ? `${N0(d)} × ${N0(up)} = ${N0(up * d)} is more than ${N0(was)}. Take ${sp(F(i), N0(p))}.<br>` : '';
      left -= p * d; const done = ch.slice(0, i + 1), rest = left > 0 && i < ch.length - 1 ? [Math.max(left / d, q * 0.12)] : [];
      const pic = open => ({ look: 'box', xs: done.concat(rest), ys: [d], xl: done.map((v, j) => ({ t: N0(v), k: F(j) })).concat(rest.length ? [{ t: '?', k: 'q' }] : []), yl: [side], cells: [done.map((v, j) => ({ t: N0(v * d), f: F(j) })).concat(rest.length ? [open ? null : { t: `${N0(left)} left`, k: 'n' }] : [])], cap: rem && i === ch.length - 1 && !open ? { t: `${rem} left over`, k: 'n' } : null });
      add(`${big}${N0(d)} × ${sp(F(i), N0(p))} = ${N0(p * d)}.`, pic(true), [['in', `ct0_${i}`], ['in', `xl${i}`]], { ask: `${big}${N0(d)} × ${sp(F(i), N0(p))} = [[${N0(p * d)}]].`, hint: `Think of ${N0(p)} groups of ${N0(d)}.` });
      add(`Take it away: ${N0(was)} − ${N0(p * d)} = ${N0(left)}.${left ? '' : ' None left.'}`, pic(false), [['in', `ct0_${i + 1},cap`]], { ask: `Take it away: ${N0(was)} − ${N0(p * d)} = [[${N0(left)}]].`, hint: `What is left of ${N0(was)}?` });
    });
    const ans = `${N0(q)}${rem ? ` r ${rem}` : ''}`, vd = G.verdict ? `<br>The answer is ${sp('a', G.verdict)}.` : '';
    add(`${ch.length > 1 ? `Add the top: ${ch.map((v, i) => sp(F(i), N0(v))).join(' + ')} = ${sp('a', N0(q))}` : `The other side is ${sp('a', N0(q))}`}.<br>So ${miss ? (G.u === 'a' ? `${sp('a', N0(q))} × ${N0(d)} = ${N0(A)}` : `${N0(d)} × ${sp('a', N0(q))} = ${N0(A)}`) : `${N0(A)} ÷ ${N0(d)} = ${sp('a', ans)}`}.${vd}` + E.end(`Check: ${N0(d)} × ${N0(q)} = ${N0(q * d)}${rem ? `, and ${rem} more is ${N0(A)}` : ''}.`, miss ? `${bb(N0(d))} times ${bb(N0(q))} is ${bb(N0(A))}.` : `${bb(N0(A))} divided by ${bb(N0(d))} is ${bb(N0(q))}${rem ? `, ${bb(rem)} left` : ''}.`),
      { look: 'box', xs: ch, ys: [d], xl: ch.map((v, j) => ({ t: N0(v), k: F(j) })), yl: [side], top: { t: N0(q), k: 'a' }, cells: [ch.map((v, j) => ({ t: N0(v * d), f: F(j) }))], cap: rem ? { t: `${rem} left over`, k: 'a' } : null }, [['in', 'top,tb']]);
    const eq = miss ? (z => (G.u === 'a' ? `${E.a(N0(q), z)}${E.op('*')}${E.g(N0(d))}` : `${E.g(N0(d))}${E.op('*')}${E.a(N0(q), z)}`) + EO + E.g(N0(A))) : z => `${E.g(N0(A))}${E.op('/')}${E.g(N0(d))}${EO}${E.a(ans, z)}`;
    return { kind: 'div', eq: ARR.oneLine(eq), steps: ARR.steps(L), end: q, hint: 'Tap the part that is left to take a chunk.' };
  }
  const gcd = (x, y) => y ? gcd(y, x % y) : x;
  function planFrac(ARR, S0, P) {
    const f = S0.fa, g = S0.fb, E = TK.EQ, w = ARR.words(P), n = f.n * g.n, d = f.d * g.d, k = gcd(n, d), H = (a, b) => PA.fhtml(`${a}/${b}`), L = [], add = (say, D, mv, tr) => L.push({ say, D, mv, try: tr });
    if (f.d > 12 || g.d > 12 || f.n > 3 * f.d || g.n > g.d) return null;
    // the answer line holds this product (as it is or simplified)
    const fr = [...w.at.concat(' ', (w.t.match(/\[[^\]]*\]/g) || []).join(' ')).matchAll(/(\d+)\s*\/\s*(\d+)/g)].map(m => m[1] / m[2]);
    if (fr.length ? !fr.some(v => Math.abs(v - n / d) < 1e-9) : /True|False|missing|compare/i.test(w.t)) return null;
    if (/missing|same|\bA\b.*\bB\b/i.test(w.t)) return null;
    const FA = PA.fhtml(fstr(f)), FB = PA.fhtml(fstr(g)), D = o => Object.assign({ look: 'frac', an: f.n, ad: f.d, bn: g.n, bd: g.d }, o);
    add(`This is ${f.n > f.d ? 'more than 1' : '1'} whole square. Cut it into ${sp('o', f.d)} columns. Shade ${sp('o', FA)}.`, D({ st: 1 }), [['in', 'fa'], ['in', 'la']], false);
    add(`Now cut it into ${sp('g', g.d)} rows. ${sp('g', FB)} is ${g.n} of the rows.`, D({ st: 2 }), [['in', 'fb'], ['in', 'lb']], { ask: `Now shade ${sp('g', FB)}. Cut the square into [[${g.d}]] rows. Shade [[${g.n}]] of them.`, hint: 'The bottom number is how many rows. The top number is how many to shade.' });
    add(`All the parts in 1 whole: ${f.d} × ${g.d} = ${bb(d)}.`, D({ st: 2 }), null, { ask: `All the parts in 1 whole: ${f.d} × ${g.d} = [[${d}]].`, hint: 'Count the columns and the rows of 1 whole.' });
    add(`Look where the colors cross: ${f.n} × ${g.n} = ${bb(n)} part${n === 1 ? '' : 's'}.`, D({ st: 3 }), [['pop', 'fo', { gap: 180 }]], { ask: `Look where the colors cross: ${f.n} × ${g.n} = [[${n}]] part${n === 1 ? '' : 's'}.`, hint: 'Count the parts with both colors.' });
    const sm = k > 1 ? (d / k === 1 ? ` = ${n / k}` : ` = ${H(n / k, d / k)}`) : '';
    add(`${n} of ${d} parts are shaded twice.<br>So ${FA} × ${FB} = ${sp('a', H(n, d))}.${sm ? `<br>${H(n, d)}${sm}.` : ''}` + E.end(`The bottom numbers tell how many parts: ${f.d} × ${g.d}. The top numbers tell how many we take: ${f.n} × ${g.n}.`, `${FA} times ${FB} is ${bb(H(n, d))}.`), D({ st: 4, cap: { t: `${n} of ${d} parts`, k: 'a' } }), [['in', 'cap']]);
    return { kind: 'frac', eq: z => `<span style="font-size:.8em;display:inline-flex;align-items:center;gap:6px">${E.g('').replace('></span>', `>${FA}</span>`)}${E.op('*')}${E.g('').replace('></span>', `>${FB}</span>`)}${EO}${z ? E.a('', true).replace('></span>', `>${H(n, d)}</span>`) : E.a('', false)}</span>`, steps: ARR.steps(L), end: n / d };
  }
  const near = (x, y) => Math.abs(x - y) < 1e-6;
  function demoAM(ctx, P) { const A = window.AwsajArr, p = demoAM0(ctx, P); return p || !A || !P ? p : A.lshape(P) || A.more(P, { look: 'dots' }); }
  // a set-up read from the problem itself (tk/always.js: sure) may be one part of the problem: the last step says so
  const MORE = 'Now use it to finish the problem.', tailed = (p, t) => { if (p && t && p.steps && p.steps.length) { const l = p.steps[p.steps.length - 1], i = l.say.search(/<span class="dm-(?:why|echo)/); l.say = i > 0 ? `${l.say.slice(0, i)}<br>${t}${l.say.slice(i)}` : `${l.say}<br>${t}`; } return p; };
  function asAsked(p, c, z) {
    const o = c.of ? window.AwsajAlways.of(c, z) : {}; if (!p || !o.of) return p; const [x, y, v] = o.of.map(N0), E = TK.EQ, S = p.steps, l = S[S.length - 1], i = l.say.search(/<span class="dm-(?:why|echo)/);
    S[0].say = `${o.lead}<br>${S[0].say}`;
    // the easier sum first, then the problem's own answer as a step of its own
    if (o.tail) { l.say = i > 0 ? l.say.slice(0, i) : l.say; S.push(Object.assign({}, l, { say: `${o.tail}${E.end(o.why, `${bb(x)} divided by ${bb(y)} is ${bb(v)}.`)}`, anim: null, try: null })); }
    if (o.tail) p.eq = window.AwsajArr.oneLine(d => `${E.g(x)}${E.op('/')}${E.g(y)}${EO}${E.a(v, d)}`); return p;
  }
  function demoAM0(ctx, P) {
    const ARR = window.AwsajArr; if (!ARR || !ctx.start || !P) return null; const S = JSON.parse(ctx.start);
    if (S.mode === 'frac') return planFrac(ARR, S, P);
    const w = ARR.words(P), V = ARR.vals(P), inV = x => V.some(v => near(v, x)), given = TK.numsIn(w.t.replace(/\[[^\]]*\]/g, ' ')), inG = x => given.some(v => near(v, x));
    const at = (r, c) => { try { return ARR.goal(P, r, c, r * c, { w }); } catch (e) { return null; } };
    if (S.mode === 'div') {
      const q = Math.floor(S.A / S.d), rem = S.A - q * S.d; let G = at(S.d, q);
      if (G && !(G.kind === 'div' || G.kind === 'miss')) G = null;
      if (G && (G.a != null) && G.kind === 'div' && (G.b !== S.d || G.a !== S.A)) G = null;
      if (!G && !ARR.known(P) && inG(S.A) && inG(S.d) && (!V.length || inV(q)) && !/ratio|:|which|not possible/i.test(w.t)) G = { kind: 'div', pre: [], post: [], a: S.A, b: S.d, R: S.d, C: q, T: q * S.d, rem, by: 'share', u: 'r', end: q };
      const c = ctx.loaded || {}, own = !G && c.sure; if (own) G = { kind: 'div', pre: [], post: [], a: S.A, b: S.d, u: 'r', end: q, of: c.of ? '' : V.some(v => near(v, q)) ? '' : MORE };
      if (!G) return null; G.by = G.kind === 'div' ? 'share' : 'r'; G.R = S.d; G.C = q; G.T = q * S.d; G.rem = rem;
      return asAsked(tailed(q <= 5 && S.d <= 10 && !G.pre.length && !G.post.length ? ARR.plan(G, { look: 'tiles' }) : planDiv(ARR, G, S.A, S.d), G.of), c, { a: S.A, b: S.d, r: q });
    }
    if (!Number.isInteger(S.a) || !Number.isInteger(S.b)) return (ctx.loaded || {}).sure ? tailed(planDec(ARR, S.a, S.b, S.xs, S.ys), V.some(v => near(v, round(S.a * S.b, 6))) ? '' : MORE) : null;
    const X = sum(S.xs), Yv = sum(S.ys); let G = at(Yv, X);
    if (!G && !ARR.known(P) && !/perimeter|which|ratio|%/i.test(w.t) && (V.length ? inV(X * Yv) || inV(S.a * S.b) : false) && (!given.length || (inG(X) && inG(Yv)) || (/each|pack|box/i.test(w.t) && given.every(v => [X, Yv, X * Yv].some(z => near(v, z)))))) G = { kind: 'mul', a: S.a, b: S.b, R: Yv, C: X, T: X * Yv, pre: [], post: [], rem: 0, u: 'r', end: X * Yv };
    if (!G && (ctx.loaded || {}).sure) { G = { kind: 'mul', a: S.a, b: S.b, R: Yv, C: X, T: X * Yv, pre: [], post: [], rem: 0, u: 'r', end: X * Yv, of: V.some(v => near(v, X * Yv)) ? '' : MORE }; if (X <= 12 && Yv <= 12) return tailed(ARR.plan(G, { look: 'tiles', split: S.xs.length === 2 ? S.xs[0] : 0 }), G.of); }
    if (!G) return null;
    if (X <= 12 && Yv <= 12) return ARR.plan(G, { look: 'tiles', split: S.xs.length === 2 ? S.xs[0] : 0 });
    if (!/^(mul|area|rows|double|square|add)$/.test(G.kind)) return null;
    return tailed(planMul(ARR, G, G.kind === 'area' || G.kind === 'mul' || G.kind === 'rows' ? G.a : S.a, G.kind === 'area' || G.kind === 'mul' || G.kind === 'rows' ? G.b : S.b, S.xs, S.ys), G.of);
  }

  const def = {
    key: 'areamodel', title: 'Area model', icon: '▦', place: 'split', kit: 'Cells', headH: 0, winId: 'p-areamodel', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.62, 1100),
    init,
    demo: demoAM,
    // every factor of a number, or is it prime: the factor pairs are found in order there
    redirect(c, P) { const t = P && P.text || '', m = t.match(/\bis (\d+) (?:a )?prime/i) || t.match(/(?:list|find) all (?:the )?factors of (\d+)(?!\d| and)/i); return m && +m[1] <= 100 ? { k: 'factorpairs', n: +m[1] } : null; },
    // "158 ÷ 6" with the area set to 156: the box holds the problem's own number (the left over shows)
    fromProb(c, P) {
      const ARR = window.AwsajArr, A = num(c.area), b = num(c.b); if (c.mode !== 'divide' || !ARR || !P || !(A > 0 && b > 0)) return null;
      const e = ARR.sums(ARR.words(P).t).find(q => q.op === '/' && q.b === b && Number.isInteger(q.a) && q.a !== A && Math.floor(q.a / b) === Math.floor(A / b));
      return e ? Object.assign({}, c, { area: e.a, answer: Math.floor(e.a / b) }) : null;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (s.mode === 'div') s.ch = s.ch || []; },
    // the sides are the steppers under the picture: only the "?" is a reading (the total, the missing side, the overlap)
    read(ctx) {
      const s = ctx.s;
      if (s.mode === 'frac') return [{ k: 'p', label: 'Overlap', val: fprod(s), html: PA.fhtml(fprod(s)), big: true }];
      if (s.mode === 'div') return [{ k: 'q', label: 'Missing side', val: divAns(s), big: true }];
      return [{ k: 'p', label: `${nfmt(s.a)} × ${nfmt(s.b)}`, val: nfmt(num(def.total(s))), big: true }];
    },
    total: s => s.ans != null && Math.abs(num(s.ans) - s.a * s.b) < 1e-6 ? s.ans : round(s.a * s.b, 6),
    // what the model shows (tools_touch_test): the sides, the parts' sides, the products and the readings on show
    shows(ctx) {
      const s = ctx.s, out = []; if (s.D && ctx.mode === 'show') return window.AwsajArr.words1(ctx).flatMap(t => (t.match(/\d[\d,]*/g) || []).map(x => x.replace(/,/g, '')).concat(t));
      if (s.mode === 'frac') { out.push(fstr(s.fa), fstr(s.fb)); if (ctx.shown('p')) out.push(fprod(s)); return out; }
      if (s.mode === 'div') {
        const left = divLeft(s); out.push(nfmt(s.A), nfmt(s.d)); if (left > 1e-9) out.push(nfmt(left));
        s.ch.forEach((q, j) => { out.push(nfmt(q)); if (ctx.shown('ca' + j)) out.push(nfmt(q * s.d)); });
        if (s.ch.length > 1 && left < s.d - 1e-9) out.push(nfmt(sum(s.ch)));
        if (ctx.shown('q')) out.push(divAns(s));
        return out;
      }
      out.push(nfmt(s.a), nfmt(s.b)); s.xs.forEach(x => out.push(nfmt(x))); s.ys.forEach(y => out.push(nfmt(y)));
      s.ys.forEach((y, i) => s.xs.forEach((x, j) => { if (ctx.shown('r' + i + '_' + j)) out.push(nfmt(round(x * y, 6))); }));
      if (ctx.shown('p')) out.push(nfmt(num(def.total(s))));
      return out;
    },
    // a side that is the problem's answer: the model becomes divide (the area and the other side given, that side the "?")
    hideAnswer(cfg, A) {
      if (cfg.mode === 'divide' || cfg.mode === 'fraction') return cfg;
      const a = num(cfg.a), b = num(cfg.b); if (!(a > 0 && b > 0) || !Number.isInteger(a) || !Number.isInteger(b)) return cfg;
      if (A.vals.includes(a * b)) return cfg;      // the area is what the problem asks for
      if (A.hit(a) && b <= 99) return { k: cfg.k, mode: 'divide', area: a * b, b, a: '?', answer: a };
      if (A.hit(b) && a <= 99) return { k: cfg.k, mode: 'divide', area: a * b, b: a, a: '?', answer: b };
      return cfg;
    },
    // a side changed with − / +: split again by place value, the products hidden again
    setSide(ctx, k, v) {
      const s = ctx.s; v = round(v, 6); if (!(v > 0 && v < 1e4) || PA.places(v) > 2) return false;
      s[k] = v; const p = place(v); if (k === s.across) s.xs = p; else s.ys = p;
      const X = sum(s.xs), Y = sum(s.ys), int = Number.isInteger(X) && Number.isInteger(Y);
      s.units = int && (s.units ? Math.max(X, Y) <= 30 : X * Y <= 225 && Math.max(X, Y) <= 15);
      s.ans = null; s.rev = {}; s.all = false; s.col = {};
    },
    pickSide(ctx) { const k = ctx.sel && ctx.sel.k; return ctx.s.mode === 'mul' && /^s[xy]\d+$/.test(k || '') ? k.slice(1) : null; },
    setMode(ctx, v) { const s = ctx.s; if (v === s.mode) return false; const n = init(v === 'div' ? { mode: 'divide' } : v === 'frac' ? { mode: 'fraction' } : {}); Object.keys(s).forEach(x => { if (x !== 'ink') delete s[x]; }); Object.assign(s, n, { col: {}, all: false }); ctx.sel = null; },
    controls(ctx) {
      const s = ctx.s, model = { t: 'seg', k: 'mode', label: 'Model', val: s.mode, opt: true, opts: [['mul', 'Multiply'], ['div', 'Divide'], ['frac', 'Fractions']], pick: v => def.setMode(ctx, v) };
      if (s.mode === 'frac') {
        const fs = k => { const L = fList(s[k]), i = fIdx(L, s[k]);
          return { t: 'step', k, label: k === 'fa' ? 'Across' : 'Down', val: i, html: PA.fhtml(fstr(s[k])), min: 0, max: L.length - 1,
            inc: () => { s[k] = Object.assign({}, L[Math.min(L.length - 1, i + 1)]); s.rev.p = false; s.all = false; }, dec: () => { s[k] = Object.assign({}, L[Math.max(0, i - 1)]); s.rev.p = false; s.all = false; } }; };
        return [fs('fa'), fs('fb'), model];
      }
      if (s.mode === 'div') {
        const left = divLeft(s), mx = Math.floor(left / s.d + 1e-9), full = s.ch.length >= 6, nq = clamp(s.nq || def.bigChunk(s) || 1, 1, Math.max(1, mx));
        const why = mx < 1 ? `Less than ${nfmt(s.d)} is left: the remainder` : 'Up to 6 chunks';
        const reset = () => { s.ch = []; s.ans = null; s.nq = null; s.rev = {}; s.all = false; s.col = {}; };
        return [
          { t: 'step', k: 'nq', label: 'Chunk', val: nq, html: `${nfmt(nq)} × ${nfmt(s.d)}`, min: 1, max: Math.max(1, mx), dis: mx < 1 || full, inc: () => { s.nq = nq + 1; }, dec: () => { s.nq = nq - 1; } },
          { t: 'btn', k: 'take', label: `Take ${nfmt(nq)} × ${nfmt(s.d)}`, html: 'Take it', ic: 'plus', pri: true, dis: mx < 1 || full, why, run: () => { if (def.chunk(s, nq) === false) return false; s.nq = null; } },
          { t: 'step', k: 'A', label: 'Area', val: s.A, min: 1, max: 99999, opt: true, inc: () => { s.A++; reset(); }, dec: () => { s.A--; reset(); } },
          { t: 'step', k: 'd', label: 'Side', val: s.d, min: 1, max: 99, opt: true, inc: () => { s.d++; reset(); }, dec: () => { s.d--; reset(); } },
          { t: 'btn', k: 'back', label: 'Give the chunks back', ic: 'reset', opt: true, dis: !s.ch.length, why: 'There are no chunks yet', run: () => { s.ch = []; s.nq = null; s.col = {}; } },
          model];
      }
      const side = k => ({ t: 'step', k, label: k === s.across ? 'Across' : 'Down', val: s[k], html: nfmt(s[k]), min: stepOf(s[k]), max: 9999,
        inc: () => def.setSide(ctx, k, s[k] + stepOf(s[k])), dec: () => def.setSide(ctx, k, s[k] - stepOf(s[k])) });
      const out = [side(s.across), side(s.across === 'a' ? 'b' : 'a')];
      const ps = this.pickSide(ctx);
      if (ps) {
        const ax = ps[0] === 'x', arr = ax ? s.xs : s.ys, v = sum(arr), pv = place(v), keep = () => { ctx.sel = { k: 's' + ps[0] + '0' }; };
        const set = p => { if (ax) s.xs = p; else s.ys = p; s.rev = {}; s.all = false; keep(); };
        if (arr.length > 1) out.push({ t: 'btn', k: 'one', label: 'One part', ic: 'join', run: () => set([v]) });
        else if (pv.length > 1) out.push({ t: 'btn', k: 'pv', label: 'Split by place value', html: 'Split', ic: 'split', pri: true, run: () => set(pv) });
        else out.push({ t: 'btn', k: 'two', label: 'Split in two', ic: 'split', pri: true, dis: !Number.isInteger(v) || v < 2, why: 'Too small to split', run: () => set(halves(v)) });
      }
      const X = sum(s.xs), Y = sum(s.ys), canU = Number.isInteger(X) && Number.isInteger(Y) && Math.max(X, Y) <= 30, every = s.ys.every((_, a) => s.xs.every((_, b) => ctx.shown('r' + a + '_' + b)));
      out.push(model,
        { t: 'seg', k: 'units', label: 'Unit squares', val: s.units ? 1 : 0, opt: true, opts: [[1, 'On'], [0, 'Off']], pick: v => { if (+v && !canU) { ctx.toast('Unit squares need whole sides up to 30'); return false; } s.units = !!+v; } },
        every ? { t: 'btn', k: 'every', label: 'Hide every product', ic: 'eyeoff', opt: true, run: () => { s.ys.forEach((_, a) => s.xs.forEach((_, b) => { s.rev['r' + a + '_' + b] = false; })); s.all = false; } }
          : { t: 'btn', k: 'every', label: 'Show every product', ic: 'eye', opt: true, run: () => { s.ys.forEach((_, a) => s.xs.forEach((_, b) => { s.rev['r' + a + '_' + b] = true; })); } });
      return out;
    },
    // Show steps: each part's product (lit) with the total so far; divide: each easy chunk (lit) and what is left, then add
    // the chunks; fractions: shade across, down, the overlap
    steps(ctx) {
      const s = ctx.s, out = [];
      if (s.mode === 'frac') {
        const ov = s.fa.n * s.fb.n, all = s.fa.d * s.fb.d;
        return [{ say: `Shade ${fstr(s.fa)} across`, hi: '.pa-fa', run: S => { S.hl = 'fa'; } }, { say: `Shade ${fstr(s.fb)} down`, hi: '.pa-fb', run: S => { S.hl = 'fb'; } },
          { say: `The overlap is ${ov} of ${all} small parts: ${fstr(s.fa)} × ${fstr(s.fb)} = ${fprod(s)}`, hi: '.pa-fo', run: S => { S.hl = 'fo'; S.rev.p = true; } }];
      }
      if (s.mode === 'div') {
        let left = divLeft(s); const ch = s.ch.slice(), q = Math.floor(left / s.d + 1e-9);
        place(q || 0).filter(p => p >= 1).slice(0, Math.max(0, 6 - ch.length)).forEach(p => { left = round(left - p * s.d, 6); ch.push(p); const j = ch.length - 1, so = sum(ch);
          out.push({ say: `Take ${nfmt(p)} × ${nfmt(s.d)} = ${nfmt(p * s.d)}. ${nfmt(left)} left` + (j ? `. ${nfmt(round(so - p, 6))} + ${nfmt(p)} = ${nfmt(so)}` : ''), hi: `[data-chunk="${j}"] > .pa-reg`, run: S => { def.chunk(S, p); S.rev['ca' + (S.ch.length - 1)] = true; } }); });
        out.push({ say: `Add the chunks: ${ch.map(x => nfmt(x)).join(' + ')} = ${nfmt(sum(ch))}` + (left > 1e-9 ? `, remainder ${nfmt(left)}` : ''), hi: '[data-chunk] > .pa-reg', run: S => { S.rev.q = true; } });
        return out.slice(-10);
      }
      const ps = []; s.ys.forEach((y, i) => s.xs.forEach((x, j) => ps.push({ i, j, x, y, p: round(x * y, 6) })));
      const tot = nfmt(num(def.total(s))), reg = o => `[data-reg="${o.i}_${o.j}"] > .pa-reg`;
      if (ps.length === 1) return [{ say: `${nfmt(s.a)} × ${nfmt(s.b)} = ${tot}`, hi: reg(ps[0]), run: S => { S.rev.r0_0 = true; S.rev.p = true; } }];
      // up to 10 parts: one a step; more: one row a step
      const grp = ps.length <= 10 ? ps.map(o => [o]) : s.ys.map((_, i) => ps.filter(o => o.i === i));
      let at = 0;
      grp.forEach((G, k) => {
        const v = round(G.reduce((a, o) => a + o.p, 0), 6), t0 = at; at = round(at + v, 6);
        const what = G.length === 1 ? `${nfmt(G[0].y)} × ${nfmt(G[0].x)} = ${nfmt(v)}` : `${G.map(o => nfmt(o.p)).join(' + ')} = ${nfmt(v)}`;
        let say = what + (k ? `. ${nfmt(t0)} + ${nfmt(v)} = ${nfmt(at)}` : '');
        const last = k === grp.length - 1;
        if (last) say += `. ${nfmt(s.a)} × ${nfmt(s.b)} = ${tot}`;
        out.push({ say, hi: G.map(reg), run: S => { G.forEach(o => { S.rev['r' + o.i + '_' + o.j] = true; }); if (last) S.rev.p = true; } });
      });
      return out;
    },
    summary(ctx) {
      const s = ctx.s;
      if (s.mode === 'frac') return { mode: 'fraction', a: fstr(s.fa), b: fstr(s.fb), product: fprod(s), coloured: Object.keys(s.col).length, ink: s.ink.length };
      if (s.mode === 'div') return { mode: 'divide', area: s.A, side: s.d, chunks: s.ch.slice(), left: divLeft(s), answer: divAns(s), coloured: Object.keys(s.col).length, ink: s.ink.length };
      return { mode: 'multiply', a: s.a, b: s.b, across: s.xs.slice(), down: s.ys.slice(), units: s.units, parts: s.ys.map(y => s.xs.map(x => round(x * y, 6))), shown: Object.keys(s.rev).filter(k => /^r/.test(k) && s.rev[k]).length, total: round(s.a * s.b, 6), coloured: Object.keys(s.col).length, ink: s.ink.length };
    },
    draw(ctx) { if (window.AwsajArr && window.AwsajArr.draw(ctx, 'Area model')) return; const s = ctx.s; if (s.mode === 'frac') return def.drawFrac(ctx); if (s.mode === 'div') return def.drawDiv(ctx); return def.drawMul(ctx); },
    drawMul(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, rm = ctx.room(), sumRow = s.ys.length * s.xs.length > 1 && (ctx.s.all || s.rev.p || s.ys.every((_, i) => s.xs.every((_, j) => s.rev['r' + i + '_' + j])));
      Object.defineProperty(s, '_hi', { value: rm.w > 40 && rm.h > 40 ? clamp(W * rm.h / rm.w - TY - 84 - (sumRow ? 80 : 0), 200, RHmax) : RHmax, writable: true, configurable: true, enumerable: false });
      const G = geo(s), cx = cum(G.ws), cy = cum(G.hs);
      let g = '';
      s.ys.forEach((y, i) => s.xs.forEach((x, j) => {
        const id = 'r' + i + '_' + j, p = round(x * y, 6), on = ctx.shown(id), c = s.col[id], rx = LX + cx[j], ry = TY + cy[i], rw = G.ws[j], rh = G.hs[i];
        g += `<g data-reg="${i}_${j}"><rect class="pa-reg ${tone(p)}${on ? '' : ' blank'}${sel.k === id ? ' hi' : ''}" x="${rx}" y="${ry}" width="${rw}" height="${rh}"${c ? ` style="fill:${c}"` : ''}/>`;
        if (s.units) { for (let a = 1; a < x; a++) g += `<line class="pa-unitsq" x1="${rx + a * G.cell}" x2="${rx + a * G.cell}" y1="${ry}" y2="${ry + rh}"/>`; for (let b = 1; b < y; b++) g += `<line class="pa-unitsq" x1="${rx}" x2="${rx + rw}" y1="${ry + b * G.cell}" y2="${ry + b * G.cell}"/>`; }
        const lab = `${nfmt(y)} × ${nfmt(x)}`, big = Math.min(rh * 0.4, 58), fs = W1.fitSize(lab, rw - 8, Math.min(38, rh * 0.3));
        if (on) g += `<rect class="pa-pv" x="${rx + rw / 2 - Math.min(rw - 12, nfmt(p).length * big * 0.6 + 24) / 2}" y="${ry + rh / 2 - big * 0.62 + (rh > 110 ? 14 : 0)}" width="${Math.min(rw - 12, nfmt(p).length * big * 0.6 + 24)}" height="${big * 1.24}" rx="10" pointer-events="none"/>` + PA.label(rx + rw / 2, ry + rh / 2 + (rh > 110 ? 14 : 0), nfmt(p), W1.fitSize(nfmt(p), rw - 20, big), 'pa-pt');
        if (!on || rh > 110) g += PA.label(rx + rw / 2, on ? ry + Math.min(28, rh * 0.22) : ry + rh / 2, lab, Math.max(fs, 18), 'pa-side');
        g += '</g>';
      }));
      // split lines and their handles (drag to move a split)
      for (let j = 1; j < s.xs.length; j++) { const x = LX + cx[j]; g += `<line class="pa-split" x1="${x}" x2="${x}" y1="${TY - 6}" y2="${TY + G.h + 6}"/><g data-grip="x${j}"><circle class="pa-griphit" cx="${x}" cy="${TY + G.h + 30}" r="34"/><circle class="pa-grip" cx="${x}" cy="${TY + G.h + 30}" r="17"/></g>`; }
      for (let i = 1; i < s.ys.length; i++) { const y = TY + cy[i]; g += `<line class="pa-split" x1="${LX - 6}" x2="${LX + G.w + 6}" y1="${y}" y2="${y}"/><g data-grip="y${i}"><circle class="pa-griphit" cx="${LX + G.w + 32}" cy="${y}" r="34"/><circle class="pa-grip" cx="${LX + G.w + 32}" cy="${y}" r="17"/></g>`; }
      // side numbers outside the rectangle
      s.xs.forEach((x, j) => { g += `<g data-side="x${j}"><rect class="pa-hit${sel.k === 'sx' + j ? ' hi' : ''}" x="${LX + cx[j] + 2}" y="${TY - 82}" width="${G.ws[j] - 4}" height="74" rx="10"/>` + PA.label(LX + cx[j] + G.ws[j] / 2, TY - 42, nfmt(x), W1.fitSize(nfmt(x), G.ws[j] - 8, 50), 'pa-side') + '</g>'; });
      s.ys.forEach((y, i) => { g += `<g data-side="y${i}"><rect class="pa-hit${sel.k === 'sy' + i ? ' hi' : ''}" x="${LX - 160}" y="${TY + cy[i] + 2}" width="148" height="${G.hs[i] - 4}" rx="10"/>` + PA.label(LX - 82, TY + cy[i] + G.hs[i] / 2, nfmt(y), W1.fitSize(nfmt(y), 140, 50), 'pa-side') + '</g>'; });
      let y0 = TY + G.h + 74, Wd = LX + G.w + (s.ys.length > 1 ? 72 : 24);   // as wide as the drawing (no empty margin)
      if (G.ns) { g += `<text x="${LX + G.w}" y="${y0 - 8}" font-size="22" text-anchor="end" class="pa-ns">not to scale</text>`; }
      // "add the parts": once the total is shown or every part is
      const ps = []; s.ys.forEach((y, i) => s.xs.forEach((x, j) => ps.push([round(x * y, 6), ctx.shown('r' + i + '_' + j)])));
      if (ps.length > 1 && (ctx.shown('p') || ps.every(p => p[1]))) {
        const toks = []; ps.forEach((p, i) => { if (i) toks.push('+'); toks.push(p[1] ? nfmt(p[0]) : { t: '?', q: true }); });
        toks.push('='); toks.push(ctx.shown('p') ? nfmt(round(s.a * s.b, 6)) : { t: '?', q: true });
        const fz = ps.length > 6 ? 32 : 42, w0 = expr(0, 0, toks, fz).w, ex = Math.max(LX + G.w / 2, w0 / 2 + 10);
        Wd = Math.max(Wd, ex + w0 / 2 + 10);
        const e = expr(ex, y0 + 36, toks, fz); g += `<g data-sum="1" pointer-events="none">${e.svg}</g>`; y0 += 80;
      }
      const H = Math.max(y0 + 10, TY + G.h + 90);
      v.box.innerHTML = `<svg viewBox="0 0 ${Wd} ${H}" xmlns="${NS}" role="img" aria-label="Area model ${esc(nfmt(s.a))} times ${esc(nfmt(s.b))}">${g}</svg>`;
      size(ctx, Wd, H);
    },
    drawDiv(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, left = divLeft(s), h = 300;
      const vals = s.ch.slice(), restQ = left / s.d; if (left > 1e-9) vals.push(restQ);
      const ws = W1.fitW(vals.length ? vals : [1], RW, 150), cx = cum(ws);
      let g = '';
      s.ch.forEach((q, j) => {
        const id = 'c' + j, c = s.col[id], rx = LX + cx[j], on = ctx.shown('ca' + j) || s.all;
        g += `<g data-chunk="${j}"><rect class="pa-reg ${tone(q * s.d)}${sel.k === id ? ' hi' : ''}" x="${rx}" y="${TY}" width="${ws[j]}" height="${h}"${c ? ` style="fill:${c}"` : ''}/>` +
          PA.label(rx + ws[j] / 2, TY + h / 2 - 26, `${nfmt(s.d)} × ${nfmt(q)}`, W1.fitSize(`${s.d} × ${q}`, ws[j] - 10, 30), 'pa-side') +
          PA.label(rx + ws[j] / 2, TY + h / 2 + 26, on ? nfmt(q * s.d) : '?', W1.fitSize(nfmt(q * s.d), ws[j] - 12, 42), on ? 'pa-pt' : 'qtxt') + '</g>';
        g += `<g data-side="c${j}">` + PA.label(rx + ws[j] / 2, TY - 42, nfmt(q), W1.fitSize(nfmt(q), ws[j] - 8, 40), 'pa-side') + '</g>';
      });
      if (left > 1e-9) {
        const j = s.ch.length, rx = LX + cx[j], c = s.col.rest, more = left >= s.d;
        g += `<g data-rest="1"><rect class="pa-rem${sel.k === 'rest' ? ' hi' : ''}" x="${rx}" y="${TY}" width="${ws[j]}" height="${h}"${c ? ` style="fill:${c}"` : ''}/>` +
          PA.label(rx + ws[j] / 2, TY + h / 2 - 24, more ? 'left' : 'remainder', W1.fitSize('remainder', ws[j] - 12, 28), 't-muted') +
          PA.label(rx + ws[j] / 2, TY + h / 2 + 24, nfmt(left), W1.fitSize(nfmt(left), ws[j] - 12, 42), 'pa-pt') + '</g>';
        g += PA.label(rx + ws[j] / 2, TY - 42, more ? '?' : '', 40, 'qtxt');
      }
      g += `<g data-side="d">` + PA.label(LX - 82, TY + h / 2, nfmt(s.d), 44, 'pa-side') + '</g>';
      let y0 = TY + h + 30;
      if (s.ch.length) {
        const toks = [nfmt(s.A), '÷', nfmt(s.d), '='], qs = s.ch.map(x => nfmt(x));
        qs.forEach((q, i) => { if (i) toks.push('+'); toks.push(q); });
        const done = left < s.d - 1e-9;
        if (done && s.ch.length > 1) { toks.push('='); toks.push(nfmt(sum(s.ch))); }
        if (done && left > 1e-9) { toks.push('r'); toks.push(nfmt(left)); }
        g += `<g pointer-events="none">${expr(W / 2, y0 + 34, toks, 36).svg}</g>`; y0 += 74;
      } else g += `<text x="${W / 2}" y="${y0 + 30}" font-size="24" text-anchor="middle" class="pa-empty" pointer-events="none">Tap the part that is left to take a chunk of ${esc(nfmt(s.d))}s</text>`, y0 += 60;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${y0 + 10}" xmlns="${NS}" role="img" aria-label="Area model: ${esc(nfmt(s.A))} divided by ${esc(nfmt(s.d))}">${g}</svg>`;
      size(ctx, W, y0 + 10);
    },
    drawFrac(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, A = s.fa.n / s.fa.d, B = s.fb.n / s.fb.d, cols = Math.max(1, Math.ceil(A - 1e-9)), rows = Math.max(1, Math.ceil(B - 1e-9));
      const U = Math.min(RW / cols, 440 / rows), w = cols * U, h = rows * U, x0 = LX + (RW - w) / 2;
      let g = `<defs><pattern id="paHatch" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="18" height="18" class="pa-fb" style="fill-opacity:0"/><line class="pa-hatch" x1="0" y1="0" x2="0" y2="18"/></pattern></defs>`;
      g += `<rect class="pa-reg r3" x="${x0}" y="${TY}" width="${w}" height="${h}" pointer-events="none"/>`;
      const ca = s.col.fa, cb = s.col.fb, co = s.col.fo;
      g += `<g data-fp="fa"><rect class="pa-fa" x="${x0}" y="${TY}" width="${A * U}" height="${h}"${ca ? ` style="fill:${ca};fill-opacity:.45"` : ''}/><rect class="pa-hit${sel.k === 'fa' || s.hl === 'fa' ? ' hi' : ''}" x="${x0}" y="${TY - 90}" width="${A * U}" height="82"/></g>`;
      g += `<g data-fp="fb"><rect class="pa-fb" x="${x0}" y="${TY}" width="${w}" height="${B * U}"${cb ? ` style="fill:${cb};fill-opacity:.45"` : ''}/><rect class="pa-hit${sel.k === 'fb' || s.hl === 'fb' ? ' hi' : ''}" x="${x0 - 160}" y="${TY}" width="150" height="${B * U}"/></g>`;
      // the small parts' lines, then the unit squares' edges
      for (let c = 0; c < cols; c++) for (let i = 1; i < s.fa.d; i++) { const x = x0 + (c + i / s.fa.d) * U; g += `<line class="pa-unitsq" x1="${x}" x2="${x}" y1="${TY}" y2="${TY + h}"/>`; }
      for (let r = 0; r < rows; r++) for (let i = 1; i < s.fb.d; i++) { const y = TY + (r + i / s.fb.d) * U; g += `<line class="pa-unitsq" x1="${x0}" x2="${x0 + w}" y1="${y}" y2="${y}"/>`; }
      for (let c = 0; c <= cols; c++) g += `<line class="nl-line" pointer-events="none" x1="${x0 + c * U}" x2="${x0 + c * U}" y1="${TY}" y2="${TY + h}"/>`;
      for (let r = 0; r <= rows; r++) g += `<line class="nl-line" pointer-events="none" x1="${x0}" x2="${x0 + w}" y1="${TY + r * U}" y2="${TY + r * U}"/>`;
      g += `<g data-fp="fo"><rect class="pa-fo${sel.k === 'fo' || s.hl === 'fo' ? ' hi' : ''}" x="${x0}" y="${TY}" width="${A * U}" height="${B * U}"${co ? ` style="stroke:${co}"` : ''}/></g>`;
      // side lengths outside, stacked
      g += `<g pointer-events="none">${expr(x0 + A * U / 2, TY - 46, [fstr(s.fa)], 44).svg}${expr(x0 - 80, TY + B * U / 2, [fstr(s.fb)], 44).svg}</g>`;
      const toks = [fstr(s.fa), '×', fstr(s.fb), '=', ctx.shown('p') ? fprod(s) : { t: '?', q: true }];
      g += `<g pointer-events="none">${expr(W / 2, TY + h + 70, toks, 44).svg}</g>`;
      const H = TY + h + 130;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Area model for fractions">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-reg], [data-side], [data-grip], [data-chunk], [data-rest], [data-fp]',
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-reg], .wyt [data-chunk], .wyt [data-rest], .wyt [data-fp]'); if (!c) return null;
      return c.dataset.reg ? 'r' + c.dataset.reg : c.dataset.chunk ? 'c' + c.dataset.chunk : c.dataset.rest ? 'rest' : c.dataset.fp;
    },
    partLabel(ctx, el) {
      const s = ctx.s, d = el.dataset;
      if (d.reg) { const [i, j] = d.reg.split('_').map(Number); return `${nfmt(s.ys[i])} times ${nfmt(s.xs[j])}`; }
      if (d.side) return 'Side ' + (d.side === 'd' ? nfmt(s.d) : d.side[0] === 'x' ? nfmt(s.xs[+d.side.slice(1)]) : d.side[0] === 'y' ? nfmt(s.ys[+d.side.slice(1)]) : nfmt(s.ch[+d.side.slice(1)]));
      if (d.grip) return 'Split handle: drag it'; if (d.chunk) return 'Chunk ' + (+d.chunk + 1); if (d.rest) return 'The part that is left';
      return { fa: 'Across fraction', fb: 'Down fraction', fo: 'The overlap' }[d.fp] || 'Part';
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // divide: take a chunk of q lots of d (refused when it is more than is left)
    chunk(s, q) { const left = divLeft(s); if (!(q > 0) || !Number.isInteger(q) || q * s.d > left + 1e-9 || s.ch.length >= 6) return false; s.ch.push(q); },
    bigChunk(s) { const left = divLeft(s), q = Math.floor(left / s.d + 1e-9); if (q < 1) return 0; const p = 10 ** Math.floor(Math.log10(q)); return Math.floor(q / p) * p; },
    // a tap acts at once (no pop-up): a part shows (or hides) its product; a side number is picked (its split under the
    // picture); divide: the part that is left gives a chunk, a chunk shows its area; fractions: the overlap shows its size
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, d = el.closest && el.closest('[data-reg], [data-side], [data-chunk], [data-rest], [data-fp], [data-grip]'); if (!d) return;
      const ds = d.dataset, flip = k => { const on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); };
      if (ds.grip) return ctx.toast('Drag the red handle to move the split');
      if (ds.reg) { ctx.sel = { k: 'r' + ds.reg }; return flip('r' + ds.reg); }
      if (ds.side) {
        if (s.mode === 'div') { if (ds.side === 'd') return ctx.toast(`The side you know: ${nfmt(s.d)}`); const j = +ds.side.slice(1); ctx.sel = { k: 'c' + j }; return flip('ca' + j); }
        const k = 's' + ds.side; ctx.sel = ctx.sel && ctx.sel.k === k ? null : { k }; return ctx.draw();
      }
      if (ds.chunk) { const j = +ds.chunk; ctx.sel = { k: 'c' + j }; return flip('ca' + j); }
      if (ds.rest) {
        const big = def.bigChunk(s); if (!big) return ctx.toast(`Less than ${nfmt(s.d)} is left: the remainder`);
        if (s.ch.length >= 6) return ctx.toast('Up to 6 chunks');
        ctx.sel = null; ctx.act(() => { s.nq = null; return def.chunk(s, big); }); return ctx.toast(`${nfmt(s.d)} × ${nfmt(big)} = ${nfmt(big * s.d)}`);
      }
      if (ds.fp === 'fo') { ctx.sel = { k: 'fo' }; return flip('p'); }
      if (ds.fp) { ctx.sel = ctx.sel && ctx.sel.k === ds.fp ? null : { k: ds.fp }; ctx.draw(); }
    },
    answer(ctx, on) {
      const s = ctx.s; if (s.mode !== 'div') return;
      if (on) { s.eyeCh = s.ch.slice(); s.ch = []; const { q } = quo(s); place(q).forEach(p => def.chunk(s, p)); }
      else if (s.eyeCh) { s.ch = s.eyeCh; delete s.eyeCh; }
    },
    mount(ctx) {
      // drag a split handle: the two parts beside it change, the side (and the total area) stays the same
      PA.drag(ctx, '[data-grip]', {
        start: el => { const s = ctx.s; if (s.mode !== 'mul') return null; const ax = el.dataset.grip[0] === 'x', j = +el.dataset.grip.slice(1); return { ax, j, saved: false }; },
        move: (st, p) => {
          const s = ctx.s, G = geo(s), arr = st.ax ? s.xs : s.ys, tot = sum(arr), before = sum(arr.slice(0, st.j - 1)), pair = arr[st.j - 1] + arr[st.j];
          const frac0 = st.ax ? (p[0] - LX) / G.w : (p[1] - TY) / G.h, stepV = s.units ? 1 : Math.max(Number.isInteger(tot) ? 1 : 0.1, 10 ** (Math.floor(Math.log10(tot)) - 1));
          const at = round(clamp(Math.round((frac0 * tot - before) / stepV) * stepV, stepV, pair - stepV), 6); if (!(at > 0) || Math.abs(at - arr[st.j - 1]) < 1e-9) return;
          if (!st.saved) { ctx.save(); st.saved = true; }
          arr[st.j - 1] = at; arr[st.j] = round(pair - at, 6); ctx.draw();
          ctx.toast(`${nfmt(tot)} = ${arr.map(x => nfmt(x)).join(' + ')}`);
        },
        end: () => ctx.draw(),
      });
      W1.gestures(ctx, { noRing: () => true });
    },
    regC(ctx, i, j) { const s = ctx.s; if (s.mode !== 'mul') return null; const G = geo(s), cx = cum(G.ws), cy = cum(G.hs); i = clamp(i, 0, s.ys.length - 1); j = clamp(j, 0, s.xs.length - 1); return P2S(ctx, LX + cx[j] + G.ws[j] / 2, TY + cy[i] + G.hs[i] / 2); },
    gripC(ctx) { const g = (ctx.win || ctx.root).querySelector('[data-grip] .pa-grip'); if (!g) return null; const r = g.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; },
    mainC(ctx) { const s = ctx.s, el = (ctx.win || ctx.root).querySelector(s.mode === 'mul' ? '[data-reg]' : s.mode === 'div' ? '[data-rest], [data-chunk]' : '[data-fp="fo"]'); if (!el) return elC(ctx, '.wy-f button'); const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; },
    help: [
      { demo: 'tap', say: 'Tap a part of the rectangle to see its product. Tap it again to hide it.', show: ctx => ({ tap: true, pts: [def.mainC(ctx)] }) },
      { demo: 'drag', say: 'Drag a red handle to move a split. The whole area stays the same.', show: ctx => { const a = def.gripC(ctx) || def.mainC(ctx); return { pts: [a, [a[0] + 50, a[1]], [a[0] + 90, a[1]]] }; } },
      { demo: 'tap', say: 'Tap a side number, then Split or One part under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-side]') || def.mainC(ctx)] }) },
      { demo: 'step', say: 'Use Across and Down − and + to change the sides.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc][data-cd="1"]') || def.mainC(ctx)] }) },
      { demo: 'tap', say: 'The gear has Divide and Fractions, unit squares and Show every product.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Name the sides first: "This side is 34: 30 and 4." Then find one part at a time: 30 × 20 is 6 hundreds.',
      'All four parts: point at each box before adding, so no cross part (30 × 3, 4 × 20) is missed.',
      'Drag a split on a small array (7 × 12: 10 + 2, then 6 + 6): the total never changes. That is the distributive property.',
      'Divide: take a big easy chunk first (10 lots), then what is left. The chunks add up to the missing side.',
      'Fractions: the overlap is smaller than both shadings. Multiplying by a fraction less than 1 makes it smaller.'],
    coach: [
      { at: ctx => { const el = (ctx.win || ctx.root).querySelector('[data-reg] rect, [data-rest] rect, [data-chunk] rect, [data-fp="fo"] rect'); return el ? el.getBoundingClientRect() : null; }, say: 'Tap a part to see its product.', side: 'right' },
      { at: ctx => { const el = (ctx.win || ctx.root).querySelector('[data-grip] .pa-griphit, [data-side] rect'); return el ? el.getBoundingClientRect() : null; }, say: 'Drag a red handle to move the split, or tap a side number.', side: 'below' },
      HELPBTN],
    pvParts: place, init, geo,
  };
  TK.define(def);
})();
