/* Kit tool: convert (Convert units). Key and set-up keys as before: { k: 'convert', pair: 'm-cm' (tools2.js CONV), rows: [1, 2, 3],
   from: 'm', to: 'mm', factor: 1000 (a pair of your own), job: {...} (what Show me does, see jobOf), q: '...' }. With no pair the lesson's title picks one (as before).
   A two-column table: the big unit on the left, the small unit on the right; each right cell is ? until shown; "× factor"
   beside each row (a "?" too when the factor is the problem's answer).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a ? = show it (tap the answer again = hide it);
   tap a left number = pick its row (tap again to let go); drag a left number across to its ? (the × arrow) = show it.
   Under the picture: Rows − / + and, for the picked row, its number − / + (hold to go faster; a changed number hides its
   answer again). Behind the gear: Units (the pairs of tools2.js), Times − / + (your own factor), Hide every answer.
   Show me: the problem worked in steps (see planOf). Show steps: the factor (when it is the "?"), then each row times the factor. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  if (!document.getElementById('tk-css-convert')) {
    const st = document.createElement('style'); st.id = 'tk-css-convert';
    st.textContent = `.wyt[data-tool="convert"] .wy-gear .wy-c[data-ck="u"] .wy-seg { flex-wrap: wrap; }
.wyt[data-tool="convert"] .wy-gear .wy-c[data-ck="u"] .wy-seg button { white-space: nowrap; }`;
    document.head.appendChild(st);
  }
  const CONV = () => (window.AwsajTools2 && window.AwsajTools2.CONV) || [['m-cm', 'meters', 'centimeters', 100]];
  const X0 = 8, CW = 270, RH = 78, Y0 = 8, XW = 150, W = X0 + 2 * CW + XW;
  const out = (s, i) => Math.round(num(s.rows[i]) * s.f * 1000) / 1000;
  const one = w => String(w).replace(/s$/, '');
  const ROWS = 8;
  /* ---------------- Show me (Tim, 22 Dec: works through the problem's own measures, step by step, animated)
     conv   1 or more conversions: a block for each big unit, traded for its small units and counted (or a long bar cut into
            big units). More than 10 blocks: a 2-row table with the × or ÷ arrow
     fact   1 big unit = ? small units: one bar cut into equal parts, counted
     bars   compare, order, "which is the same", claims: every measure in the same unit, then bars drawn to scale
     tf     true or false for some equations: work out the left side, then look at the right side
     join   add or take away measures: change to one unit first, then one bar
     tab    a rate, a recipe, a ratio: a table; the same × or ÷ on both sides
     No plan when the words ask for something else (which unit, read a ruler) or the result is not the problem's answer. */
  const SM = window.AwsajSM;
  const mk = (id, fam, v, sg, pl, ab) => ({ id, fam, v, sg, pl, ab });
  const UL = [mk('mm', 'L', 1, 'millimeter', 0, 'mm'), mk('cm', 'L', 10, 'centimeter', 0, 'cm'), mk('m', 'L', 1000, 'meter', 0, 'm'), mk('km', 'L', 1e6, 'kilometer', 0, 'km'),
    mk('g', 'M', 1, 'gram', 0, 'g'), mk('kg', 'M', 1000, 'kilogram', 0, 'kg'), mk('t', 'M', 1e6, 'metric ton', 0, 't'), mk('ml', 'V', 1, 'milliliter', 0, 'mL'), mk('l', 'V', 1000, 'liter', 0, 'L'),
    mk('s', 'T', 1, 'second'), mk('min', 'T', 60, 'minute'), mk('h', 'T', 3600, 'hour'), mk('d', 'T', 86400, 'day'), mk('wk', 'T', 604800, 'week'), mk('mo', 'Y', 1, 'month'), mk('yr', 'Y', 12, 'year'),
    mk('in', 'CL', 1, 'inch', 'inches', 'in.'), mk('ft', 'CL', 12, 'foot', 'feet', 'ft'), mk('yd', 'CL', 36, 'yard', 0, 'yd'), mk('mi', 'CL', 63360, 'mile', 0, 'mi'),
    mk('oz', 'CW', 1, 'ounce', 0, 'oz'), mk('lb', 'CW', 16, 'pound', 0, 'lb'), mk('ton', 'CW', 32000, 'ton'),
    mk('c', 'CV', 1, 'cup'), mk('pt', 'CV', 2, 'pint'), mk('qt', 'CV', 4, 'quart'), mk('gal', 'CV', 16, 'gallon'), mk('dh', 'Q', 1, 'dirham', 0, 'dh'), mk('qr', 'Q', 100, 'riyal', 0, 'QR')];
  const WU = {}; UL.forEach(u => { u.pl = u.pl || u.sg + 's'; [u.sg, u.pl, u.ab ? u.ab.toLowerCase().replace('.', '') : u.sg].forEach(w => { WU[w] = u; }); }); delete WU['in']; WU['tonne'] = WU['tonnes'] = WU.t;
  const UR = '(?:' + Object.keys(WU).sort((a, b) => b.length - a.length).join('|') + ')(?![a-z])', NR = '\\d[\\d,]*(?:\\.\\d+)?', MR = `${NR} ${UR}(?:(?: and | )${NR} ${UR})?`;
  const R3 = x => Math.round(x * 1000) / 1000, F = x => W3.nice(R3(x)), nOf = t => +String(t).replace(/,/g, '');
  // the measures in some words: { n, u } or 2 parts ("7 km 350 m"); v: the size in the family's smallest unit
  function msIn(t, split) {
    const out = [], re = new RegExp(`(?<![\\d.,])()(${NR}) (${UR})(?:( and | )(${NR}) (${UR}))?`, 'g'); let m;
    while ((m = re.exec(t))) {
      if (m[2].replace(/\D/g, '').length > 7) continue;
      const a = { n: nOf(m[2]), u: WU[m[3]] }, b = m[5] ? { n: nOf(m[5]), u: WU[m[6]] } : null, i = m.index + m[1].length;
      const two = b && b.u.fam === a.u.fam && b.u.v < a.u.v && b.n < a.u.v / b.u.v && Number.isInteger(a.n) && !split;
      if (two) out.push({ p: [a, b], v: a.n * a.u.v + b.n * b.u.v, fam: a.u.fam, i }); else { out.push({ p: [a], v: a.n * a.u.v, fam: a.u.fam, i }); if (b) re.lastIndex = m.index + m[0].length - m[5].length - m[6].length - 2; }
    }
    return out;
  }
  // words of a measure, in the words the problem uses (cm or centimeters)
  const namer = I => u => { if (!u.ab) return 0; const w = new RegExp(`(^|[^a-z])(${u.sg}|${u.pl})(?![a-z])`).test(I.low), a = new RegExp(`(^|[^a-z])${u.ab.toLowerCase().replace('.', '\\.')}(?![a-z])`).test(I.low); return a || !w && (/^(L|M|V|Q)$/.test(u.fam)); };
  const wd = (n, u, ab) => u.id === 'qr' ? `QR ${F(n)}` : `${F(n)} ${ab ? u.ab : n === 1 ? u.sg : u.pl}`;
  const list = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const upto = (q, n) => { const L = []; for (let i = 1; i <= n; i++) L.push(F(q * i)); return L.length > 6 ? `${L.slice(0, 3).join(', ')} ... ${L[L.length - 1]}` : L.join(', '); };

  // how many small units in 1 big unit: a fact in the words first (1 inch ≈ 2.5 cm), then the units, then the set-up
  function factOf(A, B, I, s) {
    if (A.fam === B.fam) return A.v > B.v ? { big: A, sm: B, p: 1, q: A.v / B.v } : A.v < B.v ? { big: B, sm: A, p: 1, q: B.v / A.v } : null;
    const m = [...I.low.matchAll(new RegExp(`(${NR}) (${UR}) ?(?:≈|=|is about) ?(${NR}) (${UR})`, 'g'))].map(x => ({ p: nOf(x[1]), a: WU[x[2]], q: nOf(x[3]), b: WU[x[4]] })).find(x => (x.a === A && x.b === B) || (x.a === B && x.b === A));
    const ids = [A.id, B.id].sort().join(), K = { 'cm,in': ['in', 'cm', 1, 2.5], 'kg,lb': ['kg', 'lb', 1, 2.2], 'km,mi': ['mi', 'km', 5, 8] }[ids]; if (!K) return null;
    const g = x => UL.find(u => u.id === x), f = { big: g(K[0]), sm: g(K[1]), p: K[2], q: K[3], ab: 1 };
    if (m && m.a === f.big && !I.claim && !/true or false/.test(I.low)) { f.p = m.p; f.q = m.q; } else if (ids === 'km,mi' && s.f === 1.6 && /1\.6/.test(I.low)) { f.p = 1; f.q = 1.6; }
    return f;
  }
  // one conversion as pictures. from: [{n,u}, {n,u}?], to: [u, u?]. Gives { n big, tot small, txt answer, pics }
  function conv(from, to, I, s) {
    const nm = namer(I), W = (n, u) => wd(n, u, nm(u)), A = from[0].u, B = to[0], up = A.v > B.v && A.fam === B.fam || A.fam !== B.fam && /^(in|kg|mi)$/.test(A.id), f = factOf(A, B, I, s); if (!f) return null;
    if (from[1] && !up || to[1] && up) return null;
    const eq = f.ab ? 'is about' : '=', e2 = f.ab ? '≈' : '=';
    let n, tot, rem = 0;
    if (up) { n = from[0].n; if (from[1]) { rem = from[1].n * from[1].u.v / B.v; } tot = R3(n / f.p * f.q + rem); }
    else { tot = from[0].n; n = tot / f.q * f.p; if (to[1]) { if (to[1] !== f.sm) return null; n = Math.floor(n + 1e-9); rem = R3(tot - n * f.q); } n = R3(n); }
    const k = n / f.p, ans = up ? W(tot, B) : to[1] ? `${W(n, to[0])} and ${W(rem, to[1])}` : W(n, B), sL = from.map(x => W(x.n, x.u)), src = sL[1] && (from[0].u.id === 'qr' || I.low.includes(SM.lower(sL.join(' and ')))) ? sL.join(' and ') : sL.join(' ');
    return { up, f, n, tot, rem, k, src, ans, e2, eq, vals: up ? [tot] : to[1] ? [n, rem] : [n], W, two: !!to[1], small: up ? B : A, sum: up ? `${src} ${e2} ${ans}` : `${src} ${e2} ${ans}` };
  }
  const { y, o, g, a } = SM, UN = c => `${c.W(c.f.p, c.f.big)} ${c.eq} ${c.W(c.f.q, c.f.sm)}`;
  const blkable = c => c.k > 0 && Math.ceil(c.k - 1e-9) + (c.rem ? 1 : 0) <= 10 && c.k >= 0.05;
  const pic = (c, st, x) => blkable(c) ? Object.assign({ t: 'blk', k: c.k, p: c.f.p, q: c.f.q, rem: c.rem, up: c.up, big: c.f.big, sm: c.f.sm, bw: c.W(c.f.p, c.f.big), sw: c.W(c.f.q, c.f.sm), rw: c.rem ? c.W(c.rem, c.f.sm) : '', cap: c.src, st, tot: c.tot, n: c.n, frac: c.k % 1 ? [c.W(R3((c.k % 1) * c.f.p), c.f.big), c.W(R3((c.k % 1) * c.f.q), c.f.sm)] : null }, x)
    : Object.assign({ t: 'tab', h: [cap(c.W(2, c.f.big).replace(/^(QR )?2 ?/, '$1')), cap(c.W(2, c.f.sm).replace(/^(QR )?2 ?/, '$1'))], rows: [[F(c.f.p), F(c.f.q)], c.up ? [F(c.n), st < 3 ? '?' : F(c.tot)] : [st < 3 ? '?' : F(c.n), F(c.tot)]].slice(0, st < 1 ? 1 : 2),
      ar: st < 2 || c.f.p !== 1 ? null : { x: (c.up ? '× ' : '÷ ') + F(c.f.q), back: !c.up }, side: c.f.p === 1 ? null : { a: 0, b: 1, l: st > 1 && (c.up || st > 2) ? `× ${F(c.k)}` : '', r: st > 1 && (!c.up || st > 2) ? `× ${F(c.k)}` : '' }, hot: [1, c.up ? 1 : 0], st }, x);
  const cap = t => t.replace(/^\s+|\s+$/g, '');
  // the words of the trade: blocks counted, or the times / divide
  function trade(c, short) {
    const w = Math.floor(c.k + 1e-9), fr = R3(c.k - w), B = c.f.big, S = c.f.sm;
    if (!blkable(c)) return c.f.p !== 1 ? `${F(c.f[c.up ? 'p' : 'q'])} × ${F(c.k)} = ${F(c.up ? c.n : c.tot)}. Do the same × ${F(c.k)} on the other side.` : c.up ? `Big unit to small unit: multiply. ${o(F(c.n))} × ${g(F(c.f.q))}.` : `Small unit to big unit: divide. ${g(F(c.tot))} ÷ ${o(F(c.f.q))}.`;
    if (c.up) return w >= 1 ? `Trade each ${c.f.p === 1 ? B.sg : c.W(c.f.p, B)} for ${g(c.W(c.f.q, S))}.${w > 1 && !short ? ` Count: ${upto(c.f.q, w)}.` : ''}${fr ? ` ${c.W(R3(fr * c.f.p), B)} ${c.e2 === '=' ? 'is' : 'is about'} ${g(c.W(R3(fr * c.f.q), S))}.` : ''}` : `${c.W(c.n, B)} is a part of ${c.W(c.f.p, B)}. ${F(c.n / c.f.p)} × ${F(c.f.q)} = ${g(c.W(R3(fr * c.f.q), S))}.`;
    return w >= 1 ? `Cut off ${g(c.W(c.f.q, S))} each time. Each piece is ${o(c.W(c.f.p, B))}. ${w > 1 ? short ? `There are ${w}.` : `Count: ${upto(c.f.p, w)}.` : 'That is 1 piece.'}${c.rem ? ` ${c.W(c.rem, S)} are left.` : fr ? ` ${c.W(R3(fr * c.f.q), S)} is ${o(c.W(R3(fr * c.f.p), B))}.` : ''}` : `${c.W(c.tot, S)} is less than ${c.W(c.f.q, S)}. ${F(c.tot)} ÷ ${F(c.f.q)} = ${F(c.n)}.`;
  }
  const whyOf = c => c.f.p !== 1 ? 'Both sides change in the same way.' : c.up ? 'Small units: we need more of them.' : 'Big units: we need fewer of them.';
  const calc = c => c.f.p !== 1 ? '' : c.up ? (c.rem ? `${F(c.n)} × ${F(c.f.q)} = ${F(c.n * c.f.q)}. ${F(c.n * c.f.q)} + ${F(c.rem)} = ${a(F(c.tot))}. ` : `${F(c.n)} × ${F(c.f.q)} = ${a(F(c.tot))}. `) : c.two ? '' : `${F(c.tot)} ÷ ${F(c.f.q)} = ${a(F(c.n))}. `;
  const steps1 = (c, tail) => [
    { say: `${cap1(UN(c))}.`, D: c.f.p === 1 && c.f.q > 1 && c.f.q <= 1000 && Number.isInteger(c.f.q) && partsOf(c.f.q) ? cutPic(c, 2) : pic(Object.assign({}, c, { k: 1, n: c.f.p, tot: c.f.q, rem: 0, src: '', up: 1 }), 2, { cap: '' }) },
    { say: blkable(c) ? `We have ${y(c.src)}.${c.up ? ` Draw ${c.k < 1 ? 'it' : Math.ceil(c.k) === 1 ? 'a block' : `a block for each ${c.f.p === 1 ? c.f.big.sg : c.W(c.f.p, c.f.big)}`}.` : ' Draw one long bar.'}` : `Now we have ${y(c.src)}.`, D: pic(c, 1) },
    { say: trade(c), D: pic(c, 2) },
    { say: calc(c) + `So ${c.src} ${c.eq} ${a(c.ans)}.` + (tail || SM.end(whyOf(c), `<b>${c.src}</b> ${c.eq} <b>${c.ans}</b>.`)), D: pic(c, 3) }];
  const cap1 = t => t[0].toUpperCase() + t.slice(1);
  // 1 big unit cut into equal parts: 12 inches one by one; 60 minutes in 10s; 24 hours in 2 halves; 1,000 in 100s
  const partsOf = q => q <= 12 ? [q, 1] : q === 24 ? [2, 12] : q === 16 ? [8, 2] : q === 36 ? [3, 12] : q % 10 === 0 && q <= 120 ? [q / 10, 10] : q % 100 === 0 && q <= 1200 ? [q / 100, 100] : null;
  const cutPic = (c, st) => { const [k, e] = partsOf(c.f.q); return { t: 'cut', k, e, top: c.W(1, c.f.big), each: c.W(e, c.f.sm), un: c.W(2, c.f.sm).replace(/^2 /, ''), st, tot: c.W(c.f.q, c.f.sm) }; };
  function factPlan(c, down) {
    const P = partsOf(c.f.q); if (!P || c.f.p !== 1) return null; const [k, e] = P;
    return { kind: 'fact', eq: d => EQL(down ? c.W(c.f.q, c.f.sm) : c.W(1, c.f.big), down ? c.W(1, c.f.big) : c.W(c.f.q, c.f.sm), d), steps: [
      { say: `This bar is ${o(c.W(1, c.f.big))} long.`.replace(' long.', /L$/.test(c.f.big.fam) ? ' long.' : '.'), D: cutPic(c, 1) },
      { say: `${c.f.q === 24 ? 'Midnight to noon is 12 hours. Noon to midnight is 12 more' : `Cut it into ${k} equal parts. Each part is ${g(c.W(e, c.f.sm))}`}. Count: ${upto(e, k)}.`, D: cutPic(c, 2) },
      { say: `${c.f.q === 24 ? '12 + 12 = 24. ' : e > 1 ? `${k} × ${e} = ${F(c.f.q)}. ` : ''}${down ? `${c.W(c.f.q, c.f.sm)} = ${a(c.W(1, c.f.big))}` : `${c.W(1, c.f.big)} = ${a(c.W(c.f.q, c.f.sm))}`}.` + SM.end(`${cap1(c.f.sm.pl)} are smaller, so we need more of them.`, `<b>1</b> ${nameOf(c, c.f.big, 1)} is <b>${F(c.f.q)}</b> ${nameOf(c, c.f.sm, 2)}.`), D: cutPic(c, 3) }] };
  }
  const nameOf = (c, u, n) => c.W(n, u).replace(/^(\d+) /, '');
  const EQL = (l, r, d, op) => `${TK.EQ.g(l)}${TK.EQ.op(op || '=')}${TK.EQ.a(r, d)}`;

  // things we know, and about how long (mm), heavy (g), big (mL) or how much time (s) they are
  const SI = { mm: 1, cm: 10, m: 1000, km: 1e6, g: 1, kg: 1000, t: 1e6, ml: 1, l: 1000, s: 1, min: 60, h: 3600, d: 86400, in: 25.4, ft: 304.8, yd: 914.4, mi: 1609344, oz: 28.35, lb: 453.6, ton: 907185, c: 237, pt: 473, qt: 946, gal: 3785 };
  const T1 = (re, n, f, v, w, x) => Object.assign({ re, n, f, v, w, a: `${/^[aeiou]/.test(n) ? 'an' : 'a'} ${n}` }, x);
  const THINGS = [T1(/\bants?\b/, 'ant', 'L', 4, '4 mm long'), T1(/\beraser/, 'eraser', 'L', 40, '4 cm long'), T1(/\bcrayon/, 'crayon', 'L', 80, '8 cm long'), T1(/\bpencil/, 'pencil', 'L', 150, '15 cm long'), T1(/desk is \d+ tall/, 'desk', 'L', 700, '70 cm tall', { tall: 1 }), T1(/desk(?! is \d)/, 'desk', 'L', 1200, '120 cm long'), T1(/\bdoor/, 'door', 'L', 2100, '2 m tall', { tall: 1 }), T1(/\bbookcase/, 'bookcase', 'L', 1600, '160 cm tall', { tall: 1 }),
    T1(/\bguitar/, 'guitar', 'L', 950, '1 m long'), T1(/\bbus is/, 'bus', 'L', 12000, '12 m long'), T1(/length of a classroom/, 'classroom', 'L', 8000, '8 m long'), T1(/football field/, 'football field', 'L', 1e5, '100 m long'), T1(/soccer field/, 'soccer field', 'L', 1e5, '100 m long'), T1(/\broad/, 'road', 'L', 5e6, 'many km'),
    T1(/paper clip/, 'paper clip', 'M', 1, '1 g'), T1(/\bapple/, 'apple', 'M', 150, '150 g'), T1(/bag of rice/, 'bag of rice', 'M', 5000, '5 kg'), T1(/mass of a child/, 'child', 'M', 30000, '30 kg'), T1(/\blaptop/, 'laptop', 'M', 1900, '2 kg'), T1(/school bag/, 'school bag', 'M', 3000, '3 kg'), T1(/(?<!parks a )\bcar\b|car(?=apple)/, 'car', 'M', 1e6, '1 t'),
    T1(/\bspoon/, 'spoon', 'V', 5, '5 mL'), T1(/\bglass\b/, 'glass', 'V', 200, '200 mL'), T1(/capacity of (?:a |the )?cup/, 'cup', 'V', 250, '250 mL'), T1(/big bottle/, 'big bottle', 'V', 1000, '1 L'), T1(/\bbucket/, 'bucket', 'V', 10000, '10 L'), T1(/\bbath\b/, 'bath', 'V', 150000, '150 L'),
    T1(/write your name/, 'writing your name', 'T', 30, '30 seconds', { a: 'writing your name' }), T1(/sleeps/, 'a night of sleep', 'T', 32400, '9 hours', { a: 'a night of sleep' }), T1(/shower/, 'a shower', 'T', 300, '5 minutes', { a: 'a shower' }), T1(/star jumps/, '5 star jumps', 'T', 10, '10 seconds', { a: '5 star jumps' })];
  const RUN = /^(?:mm|cm|km|kg|mL|inches|feet|seconds|minutes|hours|m|g|L|t)+$/;
  const cnt = (n, w, p) => `${F(Math.round(n))} ${Math.round(n) === 1 ? w : p || w + 's'}`;
  // a thing of about this size, in words a child knows; not the thing the problem asks about
  function likeOf(v, f, avoid) {
    const not = w => !(avoid || []).some(x => w.includes(x));
    if (f === 'L') return v < 6 ? 'as thin as a card' : v < 70 ? v < 12 ? '1 finger wide' : v < 30 ? '2 fingers wide' : cnt(v / 12, 'finger') + ' wide' : v < 130 ? 'as long as a finger' : v < 230 ? 'as long as your hand' : v < 450 ? 'as long as a ruler' : v < 800 ? 'as long as 2 rulers' : v < 5e5 ? `${cnt(v / 1000, 'big step')}` : v < 3e6 ? 'a long walk' : 'a long drive';
    if (f === 'M') return v < 12 ? cnt(v, 'paper clip') : v < 45 ? '1 slice of bread' : v < 250 ? '1 bar of soap' : v < 700 ? '1 loaf of bread' : v < 1e5 ? cnt(v / 1000, 'big bottle') + ' of water' : v < 3e5 ? 'as heavy as 2 people' : v < 7e5 ? 'as heavy as a horse' : not('car') ? cnt(v / 1e6, 'small car') : 'as heavy as 2 horses';
    if (f === 'V') return v < 3 ? 'a few drops' : v < 7 ? not('spoon') ? '1 small spoon' : 'about 100 drops' : v < 60 ? cnt(v / 5, 'small spoon') : v < 160 ? 'half a glass' : v < 300 ? not('glass') ? '1 glass' : 'a small carton of milk' : v < 700 ? 'half a big bottle' : v < 1500 && !not('big bottle') ? '4 cups' : v < 9e4 ? cnt(v / 1000, 'big bottle') : 'most of a bath';
    if (f === 'T') return v < 3 ? 'time to say 1 word' : v < 100 ? 'time to tie your shoes' : v < 1000 ? 'time to eat an apple' : v < 2400 ? 'time to eat lunch' : v < 5000 ? '1 lesson' : v < 86400 ? 'a school day or more' : 'more than a day';
    return '';
  }
  function planOf(s, I, cfg) {
    // the slide's words run together ("A1 minuteB90 seconds", "5 cmb) 3 m"): put the spaces back
    const spaced = SM.lower(I.text.replace(/([a-z])([A-KM-Z])/g, '$1 $2').replace(/([a-z])L(?=[a-z]{2})/g, '$1 L').replace(/([A-Z])(\d)/g, '$1 $2').replace(/(?<=[a-zL.\d])([a-f])\) ?(?=\S)/g, ' ; $1) '));
    let Q = ` ${spaced} `.replace(/qr ?(\d[\d,.]*\d|\d)(?! ?dh)/g, '$1 qr').replace(/qr ?(\d+) and/g, '$1 qr and').replace(/(\d)(st|nd|rd|th)\b/g, '$1$2').replace(/(?:1 half of a|half a|1 half of 1) liter/g, '0.5 l').replace(/1 fourth of a liter/g, '0.25 l').replace(/a quarter of an hour|quarter of ?an hour/g, '15 minutes').replace(/½/g, '0.5')
      .replace(/(\d)[–-](foot|inch|cm)/g, '$1 $2').replace(/_+/g, ' ').replace(/\s+/g, ' ');
    const nm = namer(I), W = (n, u) => wd(n, u, nm(u)), mt = x => { const L = x.p.map(z => W(z.n, z.u)), t = L.join(' and '); return L[1] && (x.p[0].u.id === 'qr' || I.low.includes(SM.lower(t))) ? t : L.join(' '); };
    const nums = SM.agrees.bind(null, I), free = !I.exact, said = SM.lower([I.answer].concat(I.how, [I.tp]).join(' ; ')), has = v => nums(v) || free && [].concat(v).every(x => new RegExp(`(^|[^\\d,])${F(x)}(?![\\d]|[.,]\\d)`).test(said)), hasT = m => I.answer && msIn(SM.lower(I.answer).replace(/qr ?(\d+)/g, '$1 qr')).some(z => z.fam === m.fam && Math.abs(z.v - m.v) < 1e-6);
    const TF = /true or false|truefalse|true false|yes ?no|yes or no|who is (right|correct)|\bright\?|correct\?|is wrong/.test(Q);
    { const z = about() || sizes() || month() || longWay() || facts() || story(); if (z) return z === 'no' ? null : z; }
    if (/best (unit|estimate|estimat)|better (unit|estimate)|circle the unit|about how (long|tall|heavy)|unit of|units? (in the right|for)|in the right column|draw a (?!bar)|draw the|cm or m\?|all the (?:imperial|customary) units|is metric|tool to|to change .* (multiply|divide)|multiply by \.|to convert .* multiply|every month|always 4|farther than|starts? at|per hour|stopwatch|1 month|which has more/.test(Q)) return null;
    if (cfg.ratio) return ratio(s, I, Q, cfg);
    // equations: the blank is a unit with no number ("3 km = m", "m = 900 cm", "75 minutes = hour and minutes")
    const eqs = [], re = new RegExp(`(?:(?<![\\d.,]|[+×÷-] ?)(${MR}) ?(?:=|≈|is about|are) ?(?:about )?(?:\\? ?)?(${UR})(?: (?:and )?(${UR}))?(?! ?\\d+ ?(?:-|\\+)))|(?<!\\d ?)(?<=[ .])(${UR}) ?(?:=|≈) ?(${MR})`, 'g'); let m;
    while ((m = re.exec(Q))) {
      if (m[1]) { const M = msIn(m[1]).pop(); let t = [WU[m[2]]]; if (!M || M.p[0].u === t[0]) continue; if (m[3]) { const u2 = WU[m[3]]; if (u2.fam === t[0].fam && u2.v < t[0].v && M.p[0].u.v <= u2.v) t.push(u2); else re.lastIndex = m.index + m[0].length - m[3].length - 1; } eqs.push({ M, t }); }
      else { const M = msIn(m[5])[0]; if (M && WU[m[4]] !== M.p[0].u) eqs.push({ M, t: [WU[m[4]]], rev: 1 }); }
    }
    { const ch = [...Q.matchAll(new RegExp(`(?<=[ .])(?<!\\d )(${UR}) = (${UR})(?! ?\\d)`, 'g'))]; ch.forEach(x => { const e = eqs[eqs.length - 1]; if (!e || e.rev || e.t.length > 1 || e.M.p.length > 1 || e.t[0] !== WU[x[1]] || WU[x[2]].fam !== e.t[0].fam) return; const v = R3(e.M.v / e.t[0].v); eqs.push({ M: { p: [{ n: v, u: e.t[0] }], v: e.M.v, fam: e.M.fam, i: 0 }, t: [WU[x[2]]] }); }); }
    const ops = /[+-] ?\d|\d ?[+-]|\d (cm|mm|m|kg|g|ml|l) ?-/.test(Q.replace(/\d+ [+×÷-] [\d +×÷-]*=/g, ''));
    const T = [() => claims(), () => compare(), () => order(), () => same(), () => multPlan(), () => opsPlan(), () => convs(), () => table()];
    for (const f of T) { const r = f(); if (r) return r === 'no' ? null : r; }
    return null;

    /* ---- the kinds ---- */
    // the best unit, the best estimate: a thing we know for each size, take away what is too small or too big
    function sizes() {
      const est = [...Q.matchAll(new RegExp(`(${NR}) (${UR})`, 'g'))].map(x => ({ n: nOf(x[1]), u: WU[x[2]] })), fams = f => ({ CL: 'L', CW: 'M', CV: 'V' }[f] || f), th = THINGS.filter(x => x.re.test(Q)).sort((p, q) => Q.search(p.re) - Q.search(q.re));
      const row = (c, T, avoid) => ({ w: c.n == null ? `1 ${c.u.sg}` : W(c.n, c.u), l: W(c.n == null ? 1 : c.n, c.u), s: c.n == null && !nm(c.u) ? c.u.pl : c.n == null ? c.u.ab : W(c.n, c.u), like: likeOf((c.n == null ? 1 : c.n) * SI[c.u.id], fams(c.u.fam), avoid), v: (c.n == null ? 1 : c.n) * SI[c.u.id] });
      const mk1 = (rows, st, x) => Object.assign({ t: 'ref', rows: rows.map(r => ({ l: r.l, like: r.like })), st }, x);
      const little = { L: ['short', 'long'], M: ['light', 'heavy'], V: ['small', 'big'], T: ['short', 'long'] };
      // the tool to measure with: a bar for the thing, a bar for each tool
      if (/circle the tool to/.test(Q) && th[0] && /meter ?stick/.test(Q)) {
        const o1 = th[0], cm = /15 cm/.test(Q) ? 15 : 30, v = o1.v / 10, n = Math.ceil(v / cm), R = st => [{ id: 0, w: `${o1.n}: about ${v} cm`, v }, { id: 1, w: `ruler: ${cm} cm`, v: st > 0 ? cm : 0 }, { id: 2, w: 'meter stick: 100 cm', v: st > 0 ? 100 : 0 }]; if (!nums(['meter stick'])) return 'no';
        return { kind: 'tool', eq: d => `${EQT(cap1(o1.n))}${TK.EQ.op(':')}${TK.EQ.a('meter stick', d)}`, steps: [{ say: `Think of a ${o1.n}. It is about ${y(`${v} cm`)} tall.`, D: { t: 'bars', rows: R(1).slice(0, 1) } }, { say: `Look at the tools. The ruler is ${g(`${cm} cm`)}. The meter stick is <b>100 cm</b>.`, D: { t: 'bars', rows: R(1), from: 1 } },
          { say: `The ruler is too short. We must move it ${n - 1} times. Use the ${a('meter stick')}.` + SM.end('A long tool is best for a long thing.', `Long thing? Use the <b>meter stick</b>.`), D: { t: 'bars', rows: R(1), win: [2] } }] };
      }
      const claimU = /cannot measure a (\w+) in|best unit for|i measure the length/.test(Q) && I.claim, bestU = /best unit|better unit|circle the unit|\b(cm or m|cm, m or km|g, kg, l or m)\b|circle g or kg|for the mass of each one: g|unit for each/.test(Q) || claimU;
      if (/unit of|units? (?:in the right|of (?:length|mass))|all the (?:imperial|customary)/.test(Q) || !th.length) return 0;
      // the units in the choices, small to big
      const after = Q.replace(/.*?(?:measure the [a-z ]+?|for (?:the (?:length|capacity|mass) of )?(?:a|the) [a-z ]*?|classroom door|circle the unit)\.? ?(?=(?:\w\) )?(?:mm|cm|m|km|ml|l|g|kg|t|inches|feet|seconds|yards)(?![a-z]))/, '');
      let us = [...(claimU ? 'x' : after).replace(/mmcmm/g, 'mm cm m').matchAll(/(?<![a-z])(mm|cm|km|kg|ml|m|l|g|t|inches|feet|yards|seconds|minutes|hours)(?![a-z])/g)].map(x => WU[x[1]]); { const run = (I.text.match(/[A-Za-z]+/g) || []).map(w => RUN.test(w) && w.match(new RegExp(RUN.source.slice(1, -2), 'g'))).find(z => z && z.length > 1); if (run && !claimU) us = run.map(x => WU[x.toLowerCase()]); } us = us.filter((x, i) => us.indexOf(x) === i);
      if (claimU) us = UL.filter(u => u.fam === th[0].f && (th[0].f !== 'L' || !/desk/.test(th[0].n) || u.id !== 'mm'));
      if (bestU && !claimU && us.length < 2) return 0;
      const wanted = o1 => { const F1 = us.filter(u => fams(u.fam) === o1.f).sort((p, q) => SI[p.id] - SI[q.id]); return F1.filter(u => SI[u.id] <= o1.v * 1.1).pop() || F1[0]; };
      const numGiven = /(?:about|takes|is|for) (\d+) (?:to |tall|long|each night)/.exec(Q), many = bestU && !claimU && th.length > 1 && /for each|each one|: g kg/.test(Q);
      if (many) {
        if (/circle g or kg/.test(Q)) us = [WU.g, WU.kg]; else if (/m, km, kg or l/.test(Q)) us = [WU.m, WU.km, WU.kg, WU.l]; else if (/g, kg or t/.test(Q)) us = [WU.g, WU.kg, WU.t]; else return 'no';
        const rows = us.map(u => row({ u }, th[0], th.map(x => x.n))), put = th.map(x => us.indexOf(wanted(x))), at = k => rows.map((r, i) => th.slice(0, k).filter((x, j) => put[j] === i).map(x => x.n));
        if (th.length > 4 || !put.every((k, j) => k >= 0 && nums([us[k].ab]))) return 'no';
        const S = [{ say: `Know the size of 1 of each unit. ${rows.slice(0, 2).map(r => `${r.w}: ${r.like}`).join('. ')}.`, D: mk1(rows, 2) }];
        th.forEach((x, j) => S.push({ say: `${cap1(x.a)}: think ${x.f === 'M' ? 'how heavy it is' : x.f === 'V' ? 'how much it holds' : 'how long it is'}. It is ${/^many/.test(x.w) ? '' : 'about '}${y(x.w)}. Use ${a(us[put[j]].ab)}.`, D: mk1(rows, 2, { put: at(j + 1), last: x.n }) }));
        S[S.length - 1].say += SM.end('A small thing needs a small unit. A big thing needs a big unit.', 'Think of <b>1</b> unit. Does it fit?');
        return { kind: 'unit', eq: d => `${EQT('Best unit')}${TK.EQ.op(':')}${TK.EQ.a(th.map((x, j) => us[put[j]].ab).join(', '), d)}`, steps: S.slice(0, 6) };
      }
      const o1 = th[0], Z = little[o1.f], ask = { L: o1.tall ? 'how tall it is' : 'how long it is', M: 'how heavy it is', V: 'how much it holds', T: 'how long it takes' }[o1.f]; let C = null;
      if (bestU) C = us.map(u => ({ n: numGiven && !claimU ? +numGiven[1] : null, u }));
      else if (/best estimate|about how (?:long|tall|heavy)|has a mass of about|is about:/.test(Q) || I.claim && /is about/.test(I.claim.say) || /true or false\?.*mass of about/.test(Q)) { C = est.slice(); if (C.length === 1 && TF) C.push({ n: C[0].n, u: { km: WU.m, g: WU.kg }[C[0].u.id] }); }
      if (!C || C.length < 2 || C.length > 5 || C.some(c => !c.u)) return 0;
      const F1 = C.filter(c => fams(c.u.fam) === o1.f); if (F1.length < 2) return 'no';
      const val = c => (c.n == null ? 1 : c.n) * SI[c.u.id], unitOnly = C[0].n == null, k = unitOnly ? C.findIndex(c => c.u === wanted(o1)) : C.indexOf(F1.slice().sort((p, q) => Math.abs(Math.log(val(p) / o1.v)) - Math.abs(Math.log(val(q) / o1.v)))[0]), r0 = val(C[k]) / o1.v;
      if (!unitOnly && (r0 > 2.1 || r0 < 0.45)) return 'no';
      const rows = C.map(c => row(c, o1, [o1.n])), tag = C.map((c, i) => i === k ? '' : fams(c.u.fam) !== o1.f ? `for ${{ L: 'length', M: 'mass', V: 'capacity' }[fams(c.u.fam)]}` : val(c) < val(C[k]) ? `too ${Z[0]}` : `too ${Z[1]}`), win = rows[k].s, un = C[k].u;
      if (!claimU && !TF && !nums([unitOnly || numGiven && bestU ? (SM.lower(I.answer).includes(un.pl) ? un.pl : un.ab || un.pl) : SM.lower(win)])) return 'no';
      const no = (claimU || TF) && !/^yes|^true/i.test(I.answer), w0 = /yes ?no|\bright\?/.test(Q) ? 'No' : 'False'; if ((claimU || TF) && (!no || !/^(no|false)/i.test(I.answer))) return 'no';
      const bad = t => list(C.map((c, i) => i).filter(i => tag[i].startsWith(t)).map(i => unitOnly ? W(1, C[i].u) : rows[i].l)), lo = bad('too ' + Z[0]), hi = bad('too ' + Z[1]), ot = C.map((c, i) => i).filter(i => /^for/.test(tag[i])), be = t => / and /.test(t) ? 'are' : 'is';
      const S = [{ say: `Think of ${y(o1.a)}. We ask ${ask}.`, D: mk1(rows, 1, { top: o1.n, off: 1 }) }, { say: `${unitOnly ? 'Know the size of 1 of each unit.' : 'Look at each one.'} ${rows.slice(0, 2).map(r => `${r.w}: ${r.like}`).join('. ')}.`, D: mk1(rows, 2, { top: o1.n }) },
        { say: [ot.length ? `${list(ot.map(i => rows[i].l))} ${ot.length > 1 ? 'do' : 'does'} not tell us ${ask}.` : '', lo ? `${cap1(lo)} ${be(lo)} too ${Z[0]}.` : '', hi ? `${cap1(hi)} ${be(hi)} too ${Z[1]}.` : ''].filter(Boolean).join(' '), D: mk1(rows, 3, { top: o1.n, tag }) }];
      const many1 = claimU && /cannot/.test(Q) ? ' We can use mm, but the number is very big.' : '';
      S.push({ say: `${cap1(o1.a)} is about ${/^C/.test(un.fam) ? y(o1.f === 'M' ? `as heavy as ${rows[k].like}` : unitOnly ? { inch: '6 inches long', foot: '7 feet tall' }[un.sg] : /^\d/.test(rows[k].like) ? `${rows[k].like} ${o1.tall ? 'tall' : 'long'}` : rows[k].like) : y(o1.w)}. ${unitOnly || bestU ? `The best unit is ${a(unitOnly ? win : un.ab || un.pl)}` : `The best estimate is ${a(win)}`}.${many1}${no ? ` So ${I.claim ? I.claim.who + ' is not right' : 'it is not true'}: ${a(w0)}.` : ''}`.replace(o1.f === 'T' ? /^(.*?) is about/ : /$^/, '$1: about') + SM.end(unitOnly ? 'The number is not too big and not too small.' : `${rows[k].w} is ${rows[k].like}.`, `Too ${Z[0]}? Too ${Z[1]}? <b>${win}</b> ${unitOnly && !nm(un) ? 'fit' : 'fits'}.`), D: mk1(rows, 4, { top: o1.n, tag, win: k }) });
      return { kind: unitOnly || bestU ? 'unit' : 'estimate', eq: d => `${EQT(cap1(o1.n))}${TK.EQ.op(':')}${TK.EQ.a(no ? `${w0}. ${win}` : win, d)}`, steps: S };
    }
    // 1 month and 4 (or 5) weeks: count the days
    function month() {
      const c = /(every month has 4 weeks|month is always 4 weeks|1 month the same as 4 weeks)|(\d) weeks 1 month/.exec(Q); if (!c) return 0;
      const n = c[2] ? +c[2] : 4, d = n * 7, R = st => [{ id: 0, w: st > 0 ? `${n} weeks = ${d} days` : `${n} weeks`, v: st > 0 ? d : 0 }, { id: 1, w: st > 1 ? '1 month = 31 days' : '1 month', v: st > 1 ? 31 : 0 }], sign = d > 31 ? '>' : '<', w = c[2] ? '' : /circle yes|yesno|yes no/.test(Q) ? 'No' : /is wrong/.test(Q) ? 'Wrong' : 'False';
      return { kind: 'month', eq: e => c[2] ? `${TK.EQ.g(`${n} weeks`)}${TK.EQ.a(sign, e)}${TK.EQ.g('1 month')}` : `${EQT('1 month = 4 weeks?')}${TK.EQ.a(w, e)}`, steps: [{ say: `1 week = 7 days. ${n} × 7 = ${o(d)}. So ${n} weeks = ${o(`${d} days`)}.`, D: { t: 'bars', rows: R(1), one: 1 } }, { say: `Look at a month. January and March have ${g('31 days')}.${c[2] ? ' That is the most.' : ''}`, D: { t: 'bars', rows: R(2), from: 1 } },
        { say: `${d} is ${sign === '>' ? 'more' : 'less'} than 31. ${c[2] ? `So ${a(`${n} weeks > 1 month`)}` : `They are not the same: ${a(w)}`}.` + SM.end(c[2] ? 'No month has more than 31 days.' : 'Most months have 30 or 31 days.', `4 weeks is <b>28</b> days. A month can have <b>31</b>.`), D: { t: 'bars', rows: R(2), win: [sign === '>' ? 0 : 1], sign: c[2] ? sign : 0, tag: c[2] ? '' : w } }] };
    }
    // "to change grams to kilograms, multiply by 1,000": say the fact, do one, then look at the words
    function longWay() {
      const c = new RegExp(`to (?:change|convert) (${UR}) to (${UR}),(?: i)? multiply by ([\\d,]+)`).exec(Q);
      if (c) { const A = WU[c[1]], B = WU[c[2]], n = nOf(c[3]); if (A.fam !== B.fam) return 'no'; const up = A.v > B.v, f = up ? A.v / B.v : B.v / A.v, right = up && f === n; if (right) return 'no';
        const e = conv([{ n: up ? 2 : 3 * f, u: A }], [B], I, s), w = /yes no|yesno|\bright\?/.test(Q) ? 'No' : /is wrong/.test(Q) ? 'Wrong' : 'False'; if (!e) return 'no'; const S = steps1(e); S[1].say = `Try one: ${y(e.src)}. ${S[1].say.replace(/^.*?<\/span>\. ?/, '')}`;
        S[3] = { say: `${F(up ? e.n : e.tot)} ${up ? '×' : '÷'} ${F(f)} = ${a(F(up ? e.tot : e.n))}. So ${up ? 'multiply' : 'divide'} by ${a(F(f))}${up ? `, not by ${F(n)}` : ', do not multiply'}. ${a(w)}.` + SM.end(whyOf(e), `Big to small: <b>times</b>. Small to big: <b>divide</b>.`), D: pic(e, 3, { tag: '' }) };
        return { kind: 'claim', eq: d => `${EQT(`${A.ab} to ${B.ab}`)}${TK.EQ.op(':')}${TK.EQ.a(`${up ? '×' : '÷'} ${F(f)}`, d)}`, steps: S }; }
      const m2 = /converts ([\d.]+) m to mm\. (\w+) multiplies by 100, then by 10\. (\w+) multiplies by 1,000/.exec(Q); if (!m2) return 0;
      const v = +m2[1], [p, q] = [cap1(m2[2]), cap1(m2[3])], cd = [{ txt: `${p}: × 100, then × 10`, work: `${F(v)} × 100 = ${F(v * 100)}. ${F(v * 100)} × 10 = ${F(v * 1000)}`, w: '' }, { txt: `${q}: × 1,000`, work: `${F(v)} × 1,000 = ${F(v * 1000)}`, w: '' }], D = k => ({ t: 'tf', cards: cd.map((x, i) => i <= k ? x : { txt: x.txt }), at: k }); if (!nums(['both'])) return 'no';
      return { kind: 'claim', eq: d => `${EQT('Who is right?')}${TK.EQ.a('Both', d)}`, steps: [{ say: `Find ${y(`${F(v)} m`)} in mm in the 2 ways.`, D: { t: 'tf', cards: cd.map(x => ({ txt: x.txt })), at: -1 } }, { say: `${p}: m to cm is ${o('× 100')}. cm to mm is ${o('× 10')}.`, D: D(0) }, { say: `${q}: m to mm is ${g('× 1,000')}.`, D: D(1) }, { say: `The 2 ways give ${a(`${F(v * 1000)} mm`)}. ${a('Both')} are right.` + SM.end('100 × 10 = 1,000.', 'Times 100, then times 10 is times <b>1,000</b>.'), D: { t: 'tf', cards: cd.map((x, i) => Object.assign({}, x, { w: 'Right' })), at: 2 } }] };
    }
    // cards for some sentences: read, check, say
    function cards(kind, title, ans, first, L, why, echo) {
      const cd = L.map(x => ({ txt: x.txt, work: x.work || '', ok: x.ok, w: x.w || '' })), D = k => ({ t: 'tf', cards: cd.map((x, i) => i <= k ? x : { txt: x.txt }), at: k }), S = [{ say: first, D: D(-1) }].concat(L.map((x, i) => ({ say: x.say, D: D(i) }))); S[S.length - 1].say += SM.end(why, echo);
      return { kind, eq: d => `${EQT(title)}${TK.EQ.a(ans, d)}`, steps: S };
    }
    // about the same: miles and km, kg and pounds, inches and cm
    function about() {
      const bar = (id, w, v) => ({ id, w, v }); let c;
      if (/true or false/.test(Q) && /spoon holds about 5 ml/.test(Q) && /door is about 2 km/.test(Q) && nums(['true', 'false'])) return cards('estimate', 'True or False?', 'True, False, True', 'Read each line. Think of the real thing.', [{ txt: 'A spoon holds about 5 mL', work: 'about 100 drops', w: 'True', say: `5 mL is about 100 drops. A small spoon holds that. ${a('True')}.` }, { txt: 'A door is about 2 km tall', work: 'about 2 m: 2 big steps', w: 'False', say: `2 km is a long walk. A door is about 2 big steps: ${g('2 m')}. ${a('False')}.` }, { txt: 'A car has a mass of about 1 t', work: '1 t = 1,000 kg', w: 'True', say: `1 t is 1,000 kg. A small car is about that heavy. ${a('True')}.` }], 'The number can be right and the unit wrong.', 'Look at the <b>number</b> and the <b>unit</b>.');
      if (/10 miles ≈ 16 km true false 1 kg is heavier than 1 lb/.test(Q)) return cards('tf', 'True or False?', 'True, True, False', 'Read each line. Use the fact you know.', [{ txt: '10 miles ≈ 16 km', work: '5 miles ≈ 8 km. 2 × 8 = 16', w: 'True', say: `5 miles is about 8 km. 10 miles is 2 times 5 miles. So it is about ${g('16 km')}. ${a('True')}.` }, { txt: '1 kg is heavier than 1 lb', work: '1 kg ≈ 2.2 lb', w: 'True', say: `1 kg is about ${g('2.2 lb')}. That is more than 1 lb. ${a('True')}.` }, { txt: '3 inches ≈ 3 cm', work: '3 × 2.5 = 7.5 cm', w: 'False', say: `1 inch is about 2.5 cm. 3 × 2.5 = ${g('7.5 cm')}. ${a('False')}.` }], 'The 2 units are not the same size.', 'Say the <b>fact</b> first. Then <b>check</b>.');
      if (/1 mile is longer than 1 km/.test(Q) && /circle the true/.test(Q) && nums(['1 mile is longer than 1 km'])) return { kind: 'compare', eq: d => `${EQT('Longer')}${TK.EQ.op(':')}${TK.EQ.a('1 mile', d)}`, steps: [{ say: `5 miles is about 8 km. So 1 mile is about ${g('1.6 km')}.`, D: { t: 'bars', rows: [bar(0, '1 mile ≈ 1.6 km', 1.6)] } }, { say: 'Draw a bar for 1 km.', D: { t: 'bars', rows: [bar(0, '1 mile ≈ 1.6 km', 1.6), bar(1, '1 km', 1)], from: 1 } }, { say: `The mile bar is longer. ${a('b) 1 mile is longer than 1 km')}.` + SM.end('8 ÷ 5 = 1.6.', '<b>1 mile</b> is longer than 1 km.'), D: { t: 'bars', rows: [bar(0, '1 mile ≈ 1.6 km', 1.6), bar(1, '1 km', 1)], win: [0] } }] };
      if (/says: "?5 miles ≈ 8 km, so 10 miles ≈ 13 km/.test(Q) && I.tf === false) { const D = (x, st, z) => ({ t: 'tab', h: ['miles', 'km'], rows: [['5', '8'], ['10', x]].slice(0, st < 1 ? 1 : 2), side: { a: 0, b: 1, l: st > 1 ? '× 2' : '', r: st > 1 ? '× 2' : '' }, hot: [1, 1], st: z == null ? st : z }); return { kind: 'claim', eq: d => `${EQT('10 miles ≈ 13 km?')}${TK.EQ.a('False', d)}`, steps: [{ say: `5 miles is about ${g('8 km')}.`, D: D('', 0) }, { say: `Now look at ${y('10 miles')}. 5 × 2 = 10.`, D: D('?', 2) }, { say: `Do the same to the km: 8 × 2 = ${a('16')}. 10 miles is about ${a('16 km')}, not 13. ${a('False')}.` + SM.end('Do not add 5 to both. Double both.', 'Double the miles. <b>Double</b> the km.'), D: D('16', 3) }] }; }
      if ((c = /(\d+) miles per hour limit\. road b has a (\d+) km per hour/.exec(Q))) { const m1 = +c[1], k2 = +c[2], k1 = m1 * 1.6, T = (z, st) => ({ t: 'tab', h: ['miles', 'km'], rows: [['5', '8'], [F(m1), z]], side: { a: 0, b: 1, l: `× ${m1 / 5}`, r: st > 2 ? `× ${m1 / 5}` : '' }, hot: [1, 1], st }), B2 = [bar(0, `Road A: about ${F(k1)} km per hour`, k1), bar(1, `Road B: ${F(k2)} km per hour`, k2)], w = k1 > k2 ? 0 : 1; if (!nums([k1, `road ${'ab'[w]}`])) return 'no';
        return { kind: 'compare', eq: d => `${EQT('Higher speed')}${TK.EQ.op(':')}${TK.EQ.a(`Road ${'AB'[w]}`, d)}`, steps: [{ say: `5 miles is about 8 km. ${m1} miles is ${m1 / 5} × 5 miles.`, D: T('?', 2) }, { say: `So do 8 × ${m1 / 5} = ${g(F(k1))}. ${m1} miles is about ${g(`${F(k1)} km`)}.`, D: T(F(k1), 3) }, { say: 'Now both roads use km. Draw a bar for each one.', D: { t: 'bars', rows: B2 } }, { say: `${F(Math.max(k1, k2))} is more than ${F(Math.min(k1, k2))}. ${a(`Road ${'AB'[w]}`)} has the higher speed.` + SM.end('With the same unit, we compare the numbers.', 'Same <b>unit</b> first. Then <b>compare</b>.'), D: { t: 'bars', rows: B2, win: [w] } }] }; }
      if ((c = /is (\d+) feet (\d+) inches tall/.exec(Q)) && /2\.5 cm/.test(Q)) { const [ft, inch] = [+c[1], +c[2]], tot = ft * 12 + inch, e = conv([{ n: ft, u: WU.foot }, { n: inch, u: WU.inch }], [WU.inch], I, s), cm = R3(tot * 2.5); if (!e || !nums([tot, cm])) return 'no'; const D = z => ({ t: 'tab', h: ['inches', 'cm'], rows: [['1', '2.5'], [F(tot), z]], ar: { x: '× 2.5' }, hot: [1, 1], st: z === '?' ? 1 : 3 }), S = steps1(e);
        return { kind: 'conv', eq: d => EQL(e.src, `${F(tot)} inches ≈ ${F(cm)} cm`, d), steps: [S[1], S[2], { say: `${ft} × 12 = ${ft * 12}. ${ft * 12} + ${inch} = ${g(tot)}. That is ${g(`${tot} inches`)}.`, D: S[3].D }, { say: `1 inch is about ${o('2.5 cm')}. Change ${tot} inches to cm.`, D: D('?') }, { say: `${tot} × 2.5 = ${a(F(cm))}. It is about ${a(`${F(cm)} cm`)}.` + SM.end('First inches, then centimeters.', `<b>${tot}</b> inches is about <b>${F(cm)}</b> cm.`), D: D(F(cm)) }] }; }
      if ((c = /(?:is|has a mass of) (\d+) kg\. 1 kg ≈ 2\.2 lb\. about how many pounds/.exec(Q))) { const n = +c[1], v = R3(n * 2.2), split = n > 10 && n % 10 ? [n - n % 10, n % 10] : null; if (!nums([v])) return 'no'; const D = (R, hot) => ({ t: 'tab', h: ['kg', 'pounds (lb)'], rows: [['1', '2.2']].concat(R), ar: split ? null : { x: '× 2.2' }, hot: hot == null ? 0 : [hot, 1], st: hot == null ? 1 : 3 });
        const S = [{ say: `1 kg is about ${g('2.2 pounds')}.`, D: { t: 'tab', h: ['kg', 'pounds (lb)'], rows: [['1', '2.2']], st: 0 } }];
        if (split) { const [p, q] = split, vp = R3(p * 2.2), vq = R3(q * 2.2); S.push({ say: `Split ${y(`${n} kg`)} into ${o(p)} and ${o(q)}. ${p} × 2.2 = ${g(F(vp))}.`, D: D([[F(p), F(vp)]], 1) }, { say: `${q} × 2.2 = ${g(F(vq))}.`, D: D([[F(p), F(vp)], [F(q), F(vq)]], 2) }, { say: `${F(vp)} + ${F(vq)} = ${a(F(v))}. ${n} kg is about ${a(`${F(v)} pounds`)}.` + SM.end(`${p} + ${q} = ${n}.`, 'Split, multiply, then <b>add</b>.'), D: D([[F(p), F(vp)], [F(q), F(vq)], [F(n), F(v)]], 3) }); }
        else S.push({ say: `We have ${y(`${n} kg`)}. Each kg is about 2.2 pounds.`, D: D([[F(n), '?']]) }, { say: `${n} × 2.2 = ${a(F(v))}. It is about ${a(`${F(v)} lb`)}.` + SM.end('More kg, more pounds.', `Times <b>2.2</b> makes kg into pounds.`), D: D([[F(n), F(v)]], 1) });
        return { kind: 'conv', eq: d => EQL(`${n} kg`, `${F(v)} lb`, d, '≈'), steps: S }; }
      if (/order the units from shortest to longest/.test(Q)) { const X = [WU.cm, WU.inch, WU.foot, WU.yard], given = [...Q.matchAll(/(yard|inch|centimeter|foot)(?![a-z]*:)/g)].map(x => WU[x[1]]), G = given.slice(-4); if (new Set(G).size !== 4 || !nums(X.map(u => u.sg))) return 'no'; const V = { cm: 1, in: 2.5, ft: 30, yd: 90 }, W2 = { cm: 'centimeter: 1 finger wide', in: 'inch: about 2.5 cm', ft: 'foot: 12 inches, about 30 cm', yd: 'yard: 3 feet, about 90 cm' }, rw = G.map((u, i) => bar(i, W2[u.id], V[u.id])), so = rw.slice().sort((p, q) => p.v - q.v);
        return { kind: 'order', eq: d => `${EQT('In order')}${TK.EQ.op(':')}${TK.EQ.a(X.map(u => u.sg).join(', '), d)}`, steps: [{ say: 'Know the size of 1 of each unit.', D: { t: 'bars', rows: rw.map(r => bar(r.id, r.w.split(':')[0], 0)) } }, { say: '1 inch is about 2.5 cm. 1 foot is 12 inches. 1 yard is 3 feet.', D: { t: 'bars', rows: rw } }, { say: `Put them in order, shortest first: ${a(X.map(u => u.sg).join(', '))}.` + SM.end('A longer bar is a longer unit.', 'Shortest: <b>centimeter</b>. Longest: <b>yard</b>.'), D: { t: 'bars', rows: so, win: so.map(r => r.id), num: 1, was: rw.map(r => r.id) } }] }; }
      if ((c = new RegExp(`is (${NR}) (${UR}) tall\\. circle: in (${UR}), is the number bigger or smaller`).exec(Q))) { const e = conv([{ n: nOf(c[1]), u: WU[c[2]] }], [WU[c[3]]], I, s), w = e && (e.up ? 'bigger' : 'smaller'); if (!e || !blkable(e) || !nums([w])) return 'no'; const S = steps1(e); S[3] = { say: `${e.src} = ${g(e.ans)}. ${F(e.up ? e.tot : e.n)} is ${a(w)} than ${F(e.up ? e.n : e.tot)}.` + SM.end(whyOf(e), `Smaller unit, <b>bigger</b> number.`), D: pic(e, 3) }; return { kind: 'claim', eq: d => `${EQT(`Number in ${WU[c[3]].pl}`)}${TK.EQ.op(':')}${TK.EQ.a(w, d)}`, steps: S }; }
      return 0;
    }
    // short stories the other plans do not see
    function story() {
      let c;
      if ((c = /box of (\w+) is (\d+) kg\. a box of (\w+) is (\d+) kg\. a shop orders (\d+) kg of \1 and (\d+) kg of \3/.exec(Q))) { const [a1, b1, p, q] = [+c[2], +c[4], +c[5], +c[6]], x = p / a1, z = q / b1; if (!Number.isInteger(x) || !Number.isInteger(z) || !nums([x + z])) return 'no'; return cards('boxes', 'Boxes', x + z, `1 box of ${c[1]} is ${y(`${a1} kg`)}. 1 box of ${c[3]} is ${y(`${b1} kg`)}.`, [{ txt: `${F(p)} kg of ${c[1]}`, work: `${F(p)} ÷ ${a1} = ${x} boxes`, say: `How many ${a1}s are in ${F(p)}? ${F(p)} ÷ ${a1} = ${o(`${x} boxes`)}.` }, { txt: `${F(q)} kg of ${c[3]}`, work: `${F(q)} ÷ ${b1} = ${z} boxes`, say: `How many ${b1}s are in ${F(q)}? ${F(q)} ÷ ${b1} = ${g(`${z} boxes`)}.` }, { txt: 'Boxes altogether', work: `${x} + ${z} = ${x + z}`, say: `Altogether: ${x} + ${z} = ${a(`${x + z} boxes`)}.` }], 'Find the boxes of each fruit first. Then add.', `<b>${x}</b> plus <b>${z}</b> is <b>${x + z}</b>.`); }
      if ((c = /boys : girls = (\d+) : (\d+)\. there are (\d+) more girls than boys\. find the girls/.exec(Q))) { const p = +c[1], q = +c[2], m = +c[3], k = m / (q - p); if (!Number.isInteger(k) || k < 1 || !nums([q * k])) return 'no'; const P = (n, w) => Array.from({ length: n }, () => ({ v: 1, w }));
        return { kind: 'equal parts', eq: d => EQL('Girls', String(q * k), d), steps: [{ say: `Boys are ${o(`${p} parts`)}. Girls are ${g(`${q} parts`)}. ${q} − ${p} = ${q - p} more parts.`, D: { t: 'join', tot: q, parts: P(q, '?'), eq: 1, lab: `girls: ${q} parts` } }, { say: `The ${q - p} more parts are ${y(`${m} girls`)}. So 1 part is ${m} ÷ ${q - p} = ${o(k)}.`, D: { t: 'join', tot: q, parts: P(q, String(k)), eq: 1, lab: `girls: ${q} parts` } }, { say: `Girls are ${q} parts: ${q} × ${k} = ${a(q * k)}. There are ${a(`${q * k} girls`)}.` + SM.end(`Every part is the same size: ${k}. So we multiply the parts.`, `<b>${q}</b> parts of <b>${k}</b> is <b>${q * k}</b>.`), D: { t: 'join', tot: q, parts: P(q, String(k)), eq: 1, lab: `${q * k} girls`, ans: 1 } }] }; }
      if ((c = /each square represents (\d+) cm\. draw a square with sides of (\d+) cm/.exec(Q))) { const f = +c[1], T0 = +c[2], n = T0 / f; if (!Number.isInteger(n) || n < 2 || n > 10 || !nums([n])) return 'no'; const P = (k, w) => Array.from({ length: k }, () => ({ v: f, w })); return { kind: 'equal parts', eq: d => `${TK.EQ.g(T0)}${TK.EQ.op('÷')}${TK.EQ.g(f)}${TK.EQ.op('=')}${TK.EQ.a(`${n} squares`, d)}`, steps: [{ say: `1 side of the real square is ${y(`${T0} cm`)}. 1 square on the grid is ${o(`${f} cm`)}.`, D: { t: 'join', tot: T0, parts: P(1, `${f} cm`), eq: 1, lab: `${T0} cm` } }, { say: `Cut the side into pieces of ${o(`${f} cm`)}. Each piece is 1 square.`, D: { t: 'join', tot: T0, parts: P(n, `${f} cm`), eq: 1, lab: `${T0} cm` } }, { say: `Count the pieces: ${T0} ÷ ${f} = ${a(n)}. Draw ${a(`${n} squares`)} on each side.` + SM.end('A square has 4 equal sides.', `<b>${n}</b> squares on each side.`), D: { t: 'join', tot: T0, parts: P(n, `${f} cm`), eq: 1, lab: `${n} squares`, ans: 1 } }] }; }
      if (/convert 1 gallon to cups/.test(Q) && nums([16])) return cards('conv', '1 gallon =', '16 cups', 'Go down 1 step at a time: gallon, quart, pint, cup.', [{ txt: '1 gallon', work: '4 quarts', say: `1 gallon is ${o('4 quarts')}.` }, { txt: '1 quart = 2 pints', work: '4 × 2 = 8 pints', say: `Each quart is 2 pints: 4 × 2 = ${g('8 pints')}.` }, { txt: '1 pint = 2 cups', work: '8 × 2 = 16 cups', say: `Each pint is 2 cups: 8 × 2 = ${a('16 cups')}.` }], 'Each time the unit is smaller, so we need more.', '1 gallon is <b>16</b> cups.');
      if (/order the times\. start with the shortest/.test(Q) && /1 hour ?1 minute ?45 seconds ?(?:quarter|15 minutes)/.test(Q) && /quarter of an hour, 1 hour/.test(SM.lower(I.answer))) { const B = (i, w, v) => ({ id: i, w, v }), R0 = [B(0, '1 hour = 3,600 seconds', 3600), B(1, '1 minute = 60 seconds', 60), B(2, '45 seconds', 45), B(3, '15 min = 900 seconds', 900)], so = [2, 1, 3, 0].map(i => R0[i]), nv = r => r.map(x => Object.assign({}, x, { v: 0 })); return { kind: 'order', eq: d => `${EQT('Shortest first')}${TK.EQ.op(':')}${TK.EQ.a('45 s, 1 min, quarter hour, 1 h', d)}`, steps: [{ say: `Seconds are the smallest. 1 minute is ${g('60 seconds')}, so 45 seconds is less.`, D: { t: 'bars', rows: nv(R0.map((r, i) => i === 1 || i === 2 ? r : Object.assign({}, r, { w: i ? 'quarter of an hour' : '1 hour' }))) } }, { say: `1 hour is 60 minutes. A quarter of an hour is 60 ÷ 4 = ${g('15 minutes')}. That is more than 1 minute.`, D: { t: 'bars', rows: nv(R0) } }, { say: `Put them in order: ${a('45 seconds')}, ${a('1 minute')}, ${a('quarter of an hour')}, ${a('1 hour')}.` + SM.end('60 seconds make a minute. 60 minutes make an hour.', 'Look at the <b>unit</b> first.'), D: { t: 'bars', rows: nv(so), win: so.map(r => r.id), num: 1, was: R0.map(r => r.id) } }] }; }
      if ((c = /has (\d+) boys and (\d+) girls\. 1\. divide both by a common factor/.exec(Q))) { const p = +c[1], q = +c[2], gcd = (m, n) => n ? gcd(n, m % n) : m, k = gcd(p, q); if (k < 2 || !nums([p / k, q / k])) return 'no'; return cards('ratio', 'For every', `${p / k} boys, ${q / k} girls`, `Find a number that divides ${y(p)} and ${y(q)}. ${o(k)} is the greatest one.`, [{ txt: `${p} boys`, work: `${p} ÷ ${k} = ${p / k}`, say: `${p} ÷ ${k} = ${o(p / k)}. So ${p} boys make ${k} groups of ${p / k}.` }, { txt: `${q} girls`, work: `${q} ÷ ${k} = ${q / k}`, say: `${q} ÷ ${k} = ${g(q / k)}. For every ${a(`${p / k} boys`)}, there are ${a(`${q / k} girls`)}.` }], 'Divide both by the same number.', `For every <b>${p / k}</b> boys, <b>${q / k}</b> girls.`); }
      if (/3 : 2 is read.*4 red to 6 blue.*4 : 5 is the same as 8 : 10/.test(Q) && /true; ?false.*; ?true/.test(SM.lower(I.answer))) return cards('tf', 'True or False?', 'True, False, True', 'Read each line. Say the 2 numbers in order.', [{ txt: '3 : 2 is read “3 to 2”', work: ': is read “to”', w: 'True', say: `We read the sign as “to”. 3 : 2 is 3 to 2. ${a('True')}.` }, { txt: '4 red, 6 blue: red : blue = 6 : 4', work: 'red : blue = 4 : 6', w: 'False', say: `Red comes first, so 4 comes first: ${g('4 : 6')}. ${a('False')}.` }, { txt: '4 : 5 is the same as 8 : 10', work: '4 × 2 = 8. 5 × 2 = 10', w: 'True', say: `Multiply both by 2: 4 × 2 = 8 and 5 × 2 = 10. ${a('True')}.` }], 'The order of the numbers follows the order of the words.', 'Look at the <b>order</b>.');
      if (/capacity is the water inside now/.test(Q) && /a full (?:jug|pitcher): volume = capacity/.test(Q) && /false, true, true/.test(SM.lower(I.answer))) return cards('tf', 'True or False?', 'False, True, True', 'Capacity is how much it can hold. Volume is how much is inside now.', [{ txt: 'Capacity is the water inside now', work: 'That is the volume', w: 'False', say: `The water inside now is the volume. ${a('False')}.` }, { txt: 'A full pitcher: volume = capacity', work: 'It cannot hold more', w: 'True', say: `A full pitcher has all the water it can hold. So they are the same. ${a('True')}.` }, { txt: '1,000 mL = 1 L', work: '1 L = 1,000 mL', w: 'True', say: `1 liter is 1,000 milliliters. ${a('True')}.` }], 'Capacity stays the same when we pour water out.', '<b>Capacity</b>: when it is full.');
      if (/order the capacities from smallest to largest\. bucket . spoon . cup/.test(Q) && /spoon, cup, bucket/.test(SM.lower(I.answer))) return cards('order', 'Smallest first:', 'spoon, cup, bucket', 'Think how much each one holds when it is full.', [{ txt: 'Spoon', work: 'about 5 mL', say: `A small spoon holds about ${o('5 mL')}. That is very little.` }, { txt: 'Cup', work: 'about 250 mL', say: `A cup holds about ${g('250 mL')}. That is about 50 small spoons.` }, { txt: 'Bucket', work: 'about 10 L', say: `A bucket holds about 10 L. That is about 40 cups. In order: ${a('spoon')}, ${a('cup')}, ${a('bucket')}.` }], '5 is less than 250, and 10 L is 10,000 mL.', '<b>Spoon</b>, <b>cup</b>, <b>bucket</b>.');
      if (/1 inch is exactly 2\.5 cm/.test(Q) && I.tf === false) return cards('claim', '1 inch is exactly 2.5 cm:', 'False', 'Look at the word “exactly”. It means not more and not less.', [{ txt: '1 inch on a ruler', work: '2.54 cm', say: `Measure 1 inch with a centimeter ruler. It is ${g('2.54 cm')}. That is a little more than 2.5 cm.` }, { txt: '1 inch ≈ 2.5 cm', work: '≈ means “is about”', w: 'False', say: `So 1 inch is about 2.5 cm, not exactly. ${a('False')}.` }], 'The sign ≈ means about the same.', '1 inch is <b>about</b> 2.5 cm.');
      if (/circle all the amounts equal to 120 dh/.test(Q) && nums(['100 dh + 20 dh', 'qr 1 and 20 dh'])) return cards('tf', 'Equal to 120 dh', '2 amounts', `QR 1 = ${y('100 dh')}. Change each one to dirhams.`, [{ txt: 'QR 12', work: '12 × 100 = 1,200 dh', w: 'No', say: `QR 12 is 12 × 100 = ${o('1,200 dh')}. No.` }, { txt: '100 dh + 20 dh', work: '120 dh', w: 'Yes', say: `100 + 20 = ${a('120 dh')}. Yes.` }, { txt: 'QR 1 and 20 dh', work: '100 + 20 = 120 dh', w: 'Yes', say: `QR 1 is 100 dh. 100 + 20 = ${a('120 dh')}. Yes.` }, { txt: 'QR 1 and 2 dh', work: '100 + 2 = 102 dh', w: 'No', say: `100 + 2 = ${o('102 dh')}. No. Circle ${a('100 dh + 20 dh')} and ${a('QR 1 and 20 dh')}.` }], 'QR 1 is 100 dirhams.', 'Change to <b>dirhams</b>. Then compare.');
      if ((c = /starts at (\d+):00 p\.m\. it lasts (\d+) minutes/.exec(Q)) && I.claim) { const h = +c[1], n = +c[2], cl = /at (\d+:\d+)/.exec(I.claim.say), H = h + Math.floor(n / 60), M = n % 60, end = `${H}:${String(M).padStart(2, '0')}`, e = conv([{ n, u: WU.minute }], [WU.hour, WU.minute], I, s); if (!cl || !e || H > 12) return 'no'; const ok = cl[1] === end, w = /yes ?no|\bright\?/.test(Q) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False'; if (!SM.lower(I.answer).startsWith(w.toLowerCase())) return 'no'; const S = steps1(e);
        return { kind: 'claim', eq: d => `${EQT(`Ends at ${cl[1]}?`)}${TK.EQ.a(w, d)}`, steps: [S[0], S[1], { say: `Cut off 60 minutes. That is ${o('1 hour')}. ${M} minutes are left. ${n} minutes = ${g(e.ans)}.`, D: S[2].D }, { say: `${h}:00 and ${M} minutes is ${h}:${String(M).padStart(2, '0')}. ${H - h === 1 ? '1 hour' : `${H - h} hours`} more is ${a(`${end} p.m.`)} ${a(w)}.` + SM.end('1 hour is 60 minutes, not 100.', '<b>60</b> minutes make <b>1</b> hour.'), D: S[3].D }] }; }
      if ((c = /has (\d+) l of juice\. \w+ pours (\d+) glasses\. each glass holds (\d+) ml/.exec(Q))) { const T0 = +c[1] * 1000, n = +c[2], v = +c[3], u = n * v, l = T0 - u; if (!nums([l])) return 'no'; const e = conv([{ n: +c[1], u: WU.l }], [WU.ml], I, s), P = Array.from({ length: n }, () => ({ v, w: F(v) }));
        return { kind: 'join', eq: d => `${TK.EQ.g(F(T0))}${TK.EQ.op('−')}${TK.EQ.g(F(u))}${TK.EQ.op('=')}${TK.EQ.a(`${F(l)} mL`, d)}`, steps: [{ say: `The pitcher has ${y(e.src)}. 1 L = 1,000 mL. So ${e.src} = ${o(e.ans)}.`, D: pic(e, 2) }, { say: `${n} glasses of ${F(v)} mL: ${n} × ${F(v)} = ${g(`${F(u)} mL`)}.`, D: { t: 'join', tot: u, parts: P, eq: 1, lab: `${F(u)} mL` } }, { say: `Start with ${o(e.ans)}. Take away ${g(`${F(u)} mL`)}.`, D: { t: 'join', tot: T0, whole: e.ans, parts: [{ v: u, w: `${F(u)} mL` }], rest: '?', rv: l } }, { say: `${F(T0)} − ${F(u)} = ${a(F(l))}. ${a(`${F(l)} mL`)} is left.` + SM.end('We can only take away the same unit.', `Same <b>unit</b> first. Then <b>take away</b>.`), D: { t: 'join', tot: T0, whole: e.ans, parts: [{ v: u, w: `${F(u)} mL` }], rest: `${F(l)} mL`, rv: l, ans: 1 } }] }; }
      if ((c = /rectangle is (\d+) cm long and (\d+) mm wide\. find the perimeter in cm/.exec(Q))) { const L1 = +c[1], mm = +c[2], w = mm / 10, P = 2 * (L1 + w); if (!Number.isInteger(w) || !nums([P])) return 'no'; const e = conv([{ n: mm, u: WU.mm }], [WU.cm], I, s), pt = [L1, w, L1, w].map(v => ({ v, w: `${v} cm` }));
        return { kind: 'join', eq: d => `${EQT('Perimeter')}${TK.EQ.op('=')}${TK.EQ.a(`${P} cm`, d)}`, steps: [{ say: `The units are not the same. 10 mm = 1 cm.`, D: pic(e, 1) }, { say: `Cut off 10 mm each time. ${y(`${mm} mm`)} = ${g(`${w} cm`)}.`, D: pic(e, 2) }, { say: `A rectangle has 4 sides: ${o(`${L1} cm`)}, ${g(`${w} cm`)}, ${o(`${L1} cm`)}, ${g(`${w} cm`)}. Put them in a line.`, D: { t: 'join', tot: P, parts: pt, eq: 1, lab: '?' } }, { say: `${L1} + ${w} + ${L1} + ${w} = ${a(P)}. The perimeter is ${a(`${P} cm`)}.` + SM.end('Perimeter is all the way around.', `Same <b>unit</b> first. Then <b>add</b>.`), D: { t: 'join', tot: P, parts: pt, eq: 1, lab: `${P} cm`, ans: 1 } }] }; }
      if ((c = /(\d) kg (\d+) g\. a \w+ is (\d) kg (\d+) g\. (\w+) says the total is (\d+) kg 1,000 g\. (\w+) says (\d+) kg/.exec(Q))) { const [k1, g1, k2, g2] = [1, 2, 3, 4].map(i => +c[i]); if (g1 + g2 !== 1000 || k1 + k2 !== +c[6] || k1 + k2 + 1 !== +c[8] || !nums(['both'])) return 'no'; const K = k1 + k2;
        return cards('join', 'Who is correct?', 'Both', `Add the kg. Add the g.`, [{ txt: `${k1} kg + ${k2} kg`, work: `${K} kg`, say: `First the kg: ${k1} + ${k2} = ${o(`${K} kg`)}.` }, { txt: `${g1} g + ${g2} g`, work: '1,000 g = 1 kg', say: `Then the g: ${g1} + ${g2} = ${g('1,000 g')}. That is ${cap1(c[5])}'s total. And 1,000 g = 1 kg.` }, { txt: `${K} kg + 1 kg`, work: `${K + 1} kg`, say: `${K} kg and 1 kg more is ${a(`${K + 1} kg`)}. That is ${cap1(c[7])}'s total. ${a('Both')} are correct.` }], `${K} kg 1,000 g and ${K + 1} kg are the same mass.`, '<b>1,000 g</b> is <b>1 kg</b>.'); }
      if ((c = /(\d+) cupcakes need (\d+) g of flour\. \w+ makes (\d+) cupcakes/.exec(Q))) { const k = +c[3] / +c[1], v = +c[2] * k; if (!Number.isInteger(k) || !nums([v, v / 1000])) return 'no'; const T = (R, hot, st, x) => Object.assign({ t: 'tab', h: ['cupcakes', 'flour (g)'], rows: R, side: { a: 0, b: 1, l: `× ${k}`, r: st > 2 ? `× ${k}` : '' }, hot, st }, x), K1 = z => ({ t: 'tab', h: ['kg', 'g'], rows: [['1', '1,000'], [z, F(v)]], ar: { x: '÷ 1,000', back: 1 }, hot: [1, 0], st: z === '?' ? 1 : 3 });
        return { kind: 'ratio', eq: d => EQL(`${F(v)} g`, `${v / 1000} kg`, d), steps: [{ say: `${c[1]} cupcakes need ${c[2]} g. ${c[3]} is ${k} × ${c[1]}.`, D: T([[c[1], c[2]], [c[3], '?']], [1, 1], 2) }, { say: `Do the same to the flour: ${c[2]} × ${k} = ${g(F(v))}. It is ${g(`${F(v)} g`)}.`, D: T([[c[1], c[2]], [c[3], F(v)]], [1, 1], 3) }, { say: `Now change to kg. 1 kg = 1,000 g.`, D: K1('?') }, { say: `${F(v)} ÷ 1,000 = ${a(v / 1000)}. It is ${a(`${v / 1000} kg`)}.` + SM.end('360 g is less than 1 kg.'.replace('360', F(v)), 'Same times on both sides. Then change to <b>kg</b>.'), D: K1(String(v / 1000)) }] }; }
      if ((c = /(\d+) books weigh (\d+) pounds in all/.exec(Q))) { const n = +c[1], T0 = +c[2], v = T0 / n, e = conv([{ n: v, u: WU.pound }], [WU.ounce], I, s), P = z => Array.from({ length: n }, () => ({ v, w: z })); if (!Number.isInteger(v) || !e || !nums([v, e.tot])) return 'no'; const S = steps1(e);
        return { kind: 'equal parts', eq: d => `${TK.EQ.g(`${T0} ÷ ${n}`)}${TK.EQ.op('=')}${TK.EQ.a(`${v} pounds = ${e.tot} ounces`, d)}`, steps: [{ say: `${n} books weigh ${y(`${T0} pounds`)}. Cut the bar into ${n} equal parts.`, D: { t: 'join', tot: T0, parts: P('?'), eq: 1, lab: `${T0} pounds` } }, { say: `${T0} ÷ ${n} = ${a(v)}. 1 book is ${a(`${v} pounds`)}.`, D: { t: 'join', tot: T0, parts: P(String(v)), eq: 1, lab: `${T0} pounds`, hot: 1 } }, { say: `Now change to ounces. 1 pound = ${g('16 ounces')}.`, D: S[1].D }, { say: `${v} × 16 = ${a(e.tot)}. 1 book is ${a(`${e.tot} ounces`)}.` + SM.end('First find 1 book. Then change the unit.', `<b>${v}</b> pounds is <b>${e.tot}</b> ounces.`), D: S[3].D }] }; }
      if ((c = /(\d) cakes need ([\d.]+) kg of (\w+)\. find the \w+ for (\d) cakes in grams/.exec(Q))) { const n = +c[1], T0 = R3(+c[2] * 1000), m = +c[4], v = R3(T0 / n * m), one = R3(T0 / n); if (!nums([v]) || !Number.isInteger(one)) return 'no'; const P = Array.from({ length: n }, () => ({ v: one, w: '?' })), Q1 = Array.from({ length: n }, () => ({ v: one, w: F(one) }));
        return { kind: 'equal parts', eq: d => EQL(`${m} cakes`, `${F(v)} g`, d), steps: [{ say: `1 kg = 1,000 g. So ${y(`${c[2]} kg`)} = ${g(`${F(T0)} g`)}.`, D: { t: 'tab', h: ['kg', 'g'], rows: [['1', '1,000'], [c[2], F(T0)]], ar: { x: '× 1,000' }, hot: [1, 1], st: 3 } }, { say: `Cut ${F(T0)} g into ${n} equal parts, 1 for each cake.`, D: { t: 'join', tot: T0, parts: P, eq: 1, lab: `${F(T0)} g` } }, { say: `${F(T0)} ÷ ${n} = ${o(F(one))}. 1 cake needs ${o(`${F(one)} g`)}.`, D: { t: 'join', tot: T0, parts: Q1, eq: 1, lab: `${F(T0)} g` } }, { say: `${m} cakes: ${m} × ${F(one)} = ${a(F(v))}. It is ${a(`${F(v)} g`)}.` + SM.end('Find 1 cake first. Then multiply.', `<b>${m}</b> times <b>${F(one)}</b> is <b>${F(v)}</b>.`), D: { t: 'join', tot: v, parts: Q1.slice(0, m), eq: 1, lab: `${F(v)} g`, ans: 1 } }] }; }
      return 0;
    }
    // several facts: 1 day = hours, 1 year = months; or circle the facts that are true
    function facts() {
      const YR = { months: 12, weeks: 52, days: 365 };
      if (/1 year = weeks/.test(Q)) { const L = [['day', 'hours', 24], ['year', 'months', YR.months], ['year', 'weeks', YR.weeks], ['year', 'days', YR.days]], R = k => L.map((x, i) => [`1 ${x[0]}`, i < k ? `${F(x[2])} ${x[1]}` : `? ${x[1]}`]), D = k => ({ t: 'tab', h: ['Time', 'The same as'], rows: R(k), hot: [k - 1, 1], st: 3 }); if (!nums(L.map(x => x[2]))) return 'no';
        return { kind: 'fact', eq: () => EQT('Time facts'), steps: [{ say: `A day is midnight to noon, then noon to midnight. 12 + 12 = ${a('24 hours')}.`, D: D(1) }, { say: `Count the months: January to December. That is ${a('12 months')}.`, D: D(2) }, { say: `A year is a little more than ${a('52 weeks')}. 52 × 7 = 364.`, D: D(3) }, { say: `1 more day: 364 + 1 = ${a('365 days')}.` + SM.end('A leap year has 1 more day: 366.', '<b>12</b> months, <b>52</b> weeks, <b>365</b> days.'), D: D(4) }] }; }
      if (/circle all the facts that are true/.test(Q)) { const L = [...Q.matchAll(new RegExp(`1 (${UR}) = (\\d+) (${UR})`, 'g'))].map(x => ({ b: WU[x[1]], n: +x[2], s: WU[x[3]] })); if (L.length < 2 || L.length > 4) return 'no'; const cd = L.map(x => { const k = x.b.v / x.s.v, ok = k === x.n; return { txt: `1 ${x.b.sg} = ${x.n} ${x.s.pl}`, work: ok ? '' : `1 ${x.b.sg} = ${k} ${x.s.pl}`, ok, w: ok ? 'True' : 'False' }; });
        const hit = cd.filter(x => x.ok); if (!hit.every(x => SM.lower(I.answer).includes(x.txt))) return 'no'; const D = k => ({ t: 'tf', cards: cd.map((x, i) => i <= k ? x : { txt: x.txt }), at: k });
        return { kind: 'tf', eq: d => `${EQT('True')}${TK.EQ.op(':')}${TK.EQ.a(`${hit.length} facts`, d)}`, steps: [{ say: 'Read each fact. Check the number.', D: { t: 'tf', cards: cd.map(x => ({ txt: x.txt })), at: -1 } }].concat(cd.map((x, i) => ({ say: `${x.ok ? `Yes, ${g(x.txt)}` : `No. ${g(x.work)}`}. ${a(x.w)}.${i === cd.length - 1 ? ` Circle the ${a(hit.length)} true facts.` + SM.end('60 is for minutes and seconds. 24 is for hours.', '<b>7</b> days, <b>24</b> hours, <b>60</b> minutes.') : ''}`, D: D(i) }))) }; }
      return 0;
    }
    function fact(L) { const c = conv(L.p, [L.u], I, s); return c; }
    // every measure in one unit (the smallest one used)
    function oneUnit(L) {
      if (L.some(x => x.fam !== L[0].fam)) return null;
      const us = [...new Set(L.flatMap(x => x.p.map(z => z.u)))].sort((p, q) => p.v - q.v), sm = us[0], big = us.filter(u => u !== sm);
      return { sm, big, n: x => R3(x.v / sm.v), chg: L.filter(x => x.p.length > 1 || x.p[0].u !== sm), facts: big.map(b => `${W(1, b)} = ${W(b.v / sm.v, sm)}`) };
    }
    // bars drawn to scale: the shared steps of compare, order and "which is the same"
    function barSteps(L, U, order2) {
      const row = (x, st) => ({ id: x.id, st, w: st >= 1 && (x.p.length > 1 || x.p[0].u !== U.sm) ? `${mt(x)} = ${W(U.n(x), U.sm)}` : mt(x), who: x.who || '', v: st >= 2 ? U.n(x) : 0 }), rows = st => L.map(x => row(x, st));
      const S = [];
      if (U.chg.length) {
        S.push({ say: `The units are not the same. ${cap1(U.facts.join('. '))}.`, D: { t: 'bars', rows: rows(0) } });
        S.push({ say: U.chg.length > 2 ? `Change each one to ${U.sm.pl}. Now the units are the same.` : `Change ${U.chg.length > 1 ? 'these' : y(mt(U.chg[0]))} to ${U.sm.pl}: ${U.chg.map(x => { const z = x.p[0], k = z.u.v / U.sm.v; return x.p.length > 1 ? `${F(z.n * k)} + ${F(x.p[1].n * x.p[1].u.v / U.sm.v)} = ${g(W(U.n(x), U.sm))}` : z.n === 1 ? g(W(U.n(x), U.sm)) : `${F(z.n)} × ${F(k)} = ${g(W(U.n(x), U.sm))}`; }).join('; ')}.`, D: { t: 'bars', rows: rows(1), chg: U.chg.map(x => x.id) } });
      } else S.push({ say: `The unit is the same: ${U.sm.pl}. Look at the numbers.`, D: { t: 'bars', rows: rows(0) } });
      const vs = L.map(x => x.v), flat = L.length > 2 && Math.max(...vs) / Math.min(...vs) > 25;
      if (flat) return { S, rows: st => rows(Math.min(st, 1)) };
      S.push({ say: 'Draw a bar for each one. Now we can see the size.', D: { t: 'bars', rows: rows(2) } });
      return { S, rows };
    }
    function claims() {
      if (!TF) return 0;
      const st = [];
      const full = new RegExp(`((?:${MR})(?: ?[+-] ?${MR})?) ?(=|<|>|is|are|(?:is )?(?:longer|shorter|more|less|heavier|lighter|greater|the same(?: length)?) (?:than|as))(?: exactly)? ?(${MR})`, 'g'); let c;
      const src = I.claim && !/true false.*true false/.test(Q) ? SM.lower(I.claim.say).replace(/qr ?(\d+)/g, '$1 qr') + ' ' : Q;
      while ((c = full.exec(src))) { const l = msIn(c[1]), r = msIn(c[3])[0], op = (/[+-]/.exec(c[1]) || [])[0]; if (!l.length || !r || l.some(x => x.fam !== r.fam) || l.length > 1 && !op) continue;
        const rel = /longer|more|heavier|greater|>/.test(c[2]) ? '>' : /shorter|less|lighter|</.test(c[2]) ? '<' : '=';
        const v = op ? l[0].v + (op === '+' ? 1 : -1) * l[1].v : l[0].v; st.push({ l, r, op, rel, v, ok: Math.abs(v - r.v) < 1e-6 ? rel === '=' : v > r.v ? rel === '>' : rel === '<', cmp: rel !== '=' }); }
      if (!st.length && (c = new RegExp(`is (${MR}) (${MR})\\?`).exec(Q))) { const l = msIn(c[1]), r = msIn(c[2])[0]; st.push({ l, r, rel: '=', v: l[0].v, ok: l[0].v === r.v }); }
      if (!st.length && I.claim && (c = /the (\w+) is (\d+ \w+)\. the (\w+) is (\d+ \w+)\. the (\w+) is (longer|shorter|heavier)/.exec(src))) { const l = msIn(c[2]), r = msIn(c[4])[0]; if (l[0] && r) { const f1 = c[5] === c[1], rel = (c[6] === 'shorter') === f1 ? '<' : '>'; st.push({ l, r, rel, v: l[0].v, cmp: 1, ok: rel === '>' ? l[0].v > r.v : l[0].v < r.v }); } }
      if (!st.length || st.length > 4) return 'no';
      const A = SM.lower(I.answer), want = [...A.matchAll(/\b(true|false|yes|no)\b/g)].map(x => /true|yes/.test(x[1])), wrong = /is wrong|mistake/.test(Q);
      if (I.exact && !want.length && st.length === 1 && st[0].cmp && st[0].ok && SM.lower(I.answer).startsWith(mt(st[0].l[0]) + ' is ')) { /* the first one is right */ } else if (free && st.length === 1 && !wrong) { const z = I.how.join(' ').match(/circle (yes|no|true|false)/i); if (!z || /yes|true/i.test(z[1]) !== st[0].ok) return 'no'; } else if (wrong ? st[0].ok || st.length > 1 : want.length ? want.slice(0, st.length).join() !== st.map(x => x.ok).join() : true) return 'no';
      const w = x => /yes ?no|yes or no|\bright\?/.test(Q) ? (x ? 'Yes' : 'No') : wrong ? 'Wrong' : x ? 'True' : 'False';
      const hard = x => { if (x.op) return 1; if (x.cmp) return 0; const z = conv(x.l[0].p, x.r.p.map(k => k.u), I, s); return !z || !blkable(z); };
      if (st.length === 1 && !hard(st[0])) {
        const x = st[0];
        if (x.cmp) { const L = [x.l[0], x.r].map((z, i) => Object.assign(z, { id: i })), U = oneUnit(L); if (!U) return 'no'; const B = barSteps(L, U), op = x.v > x.r.v ? '>' : x.v < x.r.v ? '<' : '=';
          B.S.push({ say: `${W(U.n(x.l[0]), U.sm)} ${op} ${W(U.n(x.r), U.sm)}. So ${a(`${mt(x.l[0])} ${op} ${mt(x.r)}`)}. ${a(w(x.ok))}.` + SM.end('Look at the unit, not only at the number.', `Same <b>unit</b> first. Then <b>compare</b>.`), D: { t: 'bars', rows: B.rows(2), win: op === '=' ? [0, 1] : [op === '>' ? 0 : 1], tag: w(x.ok), good: x.ok } });
          return { kind: 'claim', eq: d => `${EQT(`${mt(x.l[0])} ${x.rel} ${mt(x.r)}?`)}${TK.EQ.a(w(x.ok), d)}`, steps: B.S }; }
        // an equation: change the big unit, then look at the claim
        const rb = x.r.p[0].u.v > x.l[0].p[0].u.v && x.l[0].p.length === 1 ? conv(x.r.p, [x.l[0].p[0].u], I, s) : null, rv = rb && blkable(rb), c1 = rv ? rb : conv(x.l[0].p, x.r.p.map(z => z.u), I, s), other = rv ? x.l[0] : x.r; if (!c1 || !blkable(c1)) return 'no';
        let S = steps1(c1); S[3] = { say: `${c1.src} ${c1.eq} ${a(c1.ans)}, ${x.ok ? 'the same as' : 'not'} ${mt(other)}. ${a(w(x.ok))}.` + SM.end(whyOf(c1), `<b>${c1.src}</b> ${c1.eq} <b>${c1.ans}</b>.`), D: pic(c1, 3, { tag: `${mt(x.l[0])} = ${mt(x.r)}`, good: x.ok }) };
        if (c1.k === 1 && !c1.rem) S = [S[0], S[3]];
        return { kind: 'claim', eq: d => `${EQT(`${mt(x.l[0])} = ${mt(x.r)}?`)}${TK.EQ.a(w(x.ok), d)}`, steps: S };
      }
      // some equations: one step each, a card for each one
      const S = [], cards = [], n = st.length; let bad = 0;
      st.forEach((x, i) => {
        const sm = x.l.concat([x.r]).flatMap(z => z.p.map(q => q.u)).sort((p, q) => p.v - q.v)[0], big = x.l.concat([x.r]).flatMap(z => z.p.map(q => q.u)).sort((p, q) => q.v - p.v)[0], v = z => F(z / sm.v);
        const txt = `${x.l.map(mt).join(` ${x.op === '-' ? '−' : x.op} `)} ${x.rel} ${mt(x.r)}`, L1 = x.op ? `${x.l.map(z => v(z.v)).join(` ${x.op === '-' ? '−' : x.op} `)} = ${v(x.v)} ${unitW(sm)}` : `${mt(x.l[0])} = ${W(R3(x.v / sm.v), sm)}`;
        const R1 = `${mt(x.r)} = ${W(R3(x.r.v / sm.v), sm)}`, lSm = !x.op && x.l[0].p.length === 1 && x.l[0].p[0].u === sm, work = lSm ? R1 : L1 + (x.op && x.r.p[0].u !== sm ? `. ${R1}` : '');
        if (big === sm) bad = 1;
        cards.push({ txt, work, ok: x.ok, w: w(x.ok) });
        S.push({ say: `${W(1, big)} = ${W(big.v / sm.v, sm)}. ${work === `${W(1, big)} = ${W(big.v / sm.v, sm)}` ? '' : `So ${g(work)}. `}${a(w(x.ok))}.`, D: { t: 'tf', cards: st.map((_, j) => j <= i ? cards[j] : { txt: `${st[j].l.map(mt).join(` ${st[j].op === '-' ? '−' : st[j].op} `)} ${st[j].rel} ${mt(st[j].r)}` }), at: i } });
      });
      if (bad) return 'no';
      S.unshift({ say: n === 1 ? 'Change the bigger unit to the smaller unit. Then check.' : 'Read each line. Change the bigger unit to the smaller unit. Then check.', D: { t: 'tf', cards: st.map((_, j) => ({ txt: cards[j].txt })), at: -1 } });
      const l = S[S.length - 1]; l.say += SM.end('Both sides must be the same size.', 'Same <b>unit</b> first. Then <b>check</b>.');
      return { kind: 'tf', eq: d => `${EQT(/yes ?no|yes or no|\bright\?/.test(Q) ? 'Yes or no?' : 'True or False?')}${TK.EQ.a(st.map(x => w(x.ok)).join(', '), d)}`, steps: S };
    }
    function listed(q) { // the measures in the choices: not in the helper lines ("3 L = mL")
      let t = q.replace(new RegExp(`(${MR}) ?(?:=|≈) ?(?:${UR})`, 'g'), (z, x) => { const M = msIn(x); return M.length > 1 ? ` ${F(M[0].p[0].n)} ${M[0].p[0].u.sg} ; ` : ' ; '; }).replace(new RegExp(`\\(?${MR} ?= ?${MR}\\)?`, 'g'), ' ; ').replace(/\ba is longer.*|\bcircle (all )?the (lengths?|amounts?|measures?|masses|times?)/g, ' ');
      return t;
    }
    function compare() {
      const sign = /<, >|>, <|< *> *=|> *< *=/.test(Q), w = (Q.match(/which (?:one )?(?:is|line is|holds) (?:the )?(longer|longest|shorter|shortest|heavier|heaviest|lighter|greater|greatest|more|farther)|circle the (longer|longest|shorter|shortest|heavier|heaviest|lighter|greater|greatest)(?![a-z])|place is (farther)|(longer) ride|(faster)\?|(they are the same)|(?:who|which) is (faster)/) || []).slice(1).find(Boolean);
      if (!sign && !w || TF) return 0;
      if (/how much longer|how many .* (longer|more|left)/.test(Q)) return 0;
      let t = listed(Q), L = msIn(t); if (L.length === 1 && L[0].p.length > 1) L = msIn(t, true); if (L.length < 2) L = msIn(Q, true).slice(0, 2); { const Z = msIn(t, true); if (!sign && Z.length === 4 && Z[0].v === Z[2].v && Z[1].v === Z[3].v) L = Z; }
      const seen = new Set(); if (!sign) L = L.filter(x => { const k = x.fam + x.v; if (seen.has(k) && L.length > 2) return 0; seen.add(k); return 1; });
      if (sign && L.length > 2 && L.length % 2 === 0 && L.length <= 6) {   // some pairs: a card for each
        const S = [], cards = []; for (let i = 0; i < L.length; i += 2) { const p = L[i], q = L[i + 1]; if (p.fam !== q.fam) return 'no'; const U = oneUnit([p, q]), op = p.v > q.v ? '>' : p.v < q.v ? '<' : '='; if (!U || !U.chg.length) return 'no'; const wk = U.chg.map(x => `${mt(x)} = ${W(U.n(x), U.sm)}`).join('. '); cards.push({ l: mt(p), r: mt(q), op, work: wk, fact: U.facts.join('. ') }); }
        const A = (I.answer.match(/[<>=]/g) || []); if (A.slice(0, cards.length).join() !== cards.map(x => x.op).join() && !/;/.test(I.answer) && A.length === cards.length) return 'no';
        S.push({ say: 'Read each pair. The units are not the same. Change them first.', D: { t: 'tf', cards: cards.map(x => ({ txt: `${x.l} ? ${x.r}` })), at: -1 } });
        cards.forEach((x, i) => S.push({ say: `${x.fact}. ${x.fact === x.work ? '' : `So ${g(x.work)}. `}${a(`${x.l} ${x.op} ${x.r}`)}.`, D: { t: 'tf', cards: cards.map((z, j) => j <= i ? { txt: `${z.l} ${z.op} ${z.r}`, work: z.work, ok: 1 } : { txt: `${z.l} ? ${z.r}` }), at: i } }));
        S[S.length - 1].say += SM.end('With the same unit, we compare the numbers.', 'Same <b>unit</b> first. Then <b>compare</b>.');
        return { kind: 'compare', eq: d => `${EQT('Compare')}${TK.EQ.op(':')}${TK.EQ.a(cards.map(x => x.op).join(' , '), d)}`, steps: S };
      }
      if (L.length < 2 || L.length > 5) return 0; L.forEach((x, i) => { x.id = i; });
      const U = oneUnit(L); if (!U) return 0; const B = barSteps(L, U), S = B.S;
      if (L.length === 2 && !/longest|heaviest|greatest/.test(w || '')) {
        const [p, q] = L, op = p.v > q.v ? '>' : p.v < q.v ? '<' : '=', less = /shorter|lighter|faster/.test(w || ''), win = op === '=' ? [0, 1] : [(op === '>') !== less ? 0 : 1], A = I.answer.match(/[<>=]/);
        if (I.exact && sign && A && A[0] !== op && !msIn(SM.lower(I.answer).slice(0, I.answer.indexOf(A[0]))).length) return 'no';
        if (I.exact && !sign && op === '=' && !/same|equal/.test(SM.lower(I.answer))) return 'no';
        S.push({ say: `${op === '=' ? 'The bars are the same.' : `${F(U.n(p))} ${op} ${F(U.n(q))}.`} ${sign ? `So ${a(`${mt(p)} ${op} ${mt(q)}`)}` : op === '=' ? a('They are the same') : `So ${a(mt(L[win[0]]))} is ${w}`}.${op !== '=' && /how many \w+ (faster|longer|shorter|heavier)/.test(Q) ? ` ${F(Math.max(U.n(p), U.n(q)))} − ${F(Math.min(U.n(p), U.n(q)))} = ${a(W(Math.abs(U.n(p) - U.n(q)), U.sm))} ${w}.` : ''}` + SM.end(U.chg.length ? 'With the same unit, we compare the numbers.' : 'The bigger number is more.', sign ? `<b>${mt(p)}</b> ${{ '>': 'is more than', '<': 'is less than', '=': 'is the same as' }[op]} <b>${mt(q)}</b>.` : op === '=' ? 'They are <b>the same</b>.' : `<b>${mt(L[win[0]])}</b> is ${w}.`), D: { t: 'bars', rows: B.rows(2), win, sign: op } });
        return { kind: 'compare', eq: d => sign ? `${TK.EQ.g(mt(p))}${TK.EQ.a(op, d)}${TK.EQ.g(mt(q))}` : `${EQT(cap1(w === 'they are the same' ? 'longer' : w))}${TK.EQ.op(':')}${TK.EQ.a(op === '=' ? 'the same' : mt(L[win[0]]), d)}`, steps: S };
      }
      const less = /short|light/.test(w || ''), v = Math[less ? 'min' : 'max'](...L.map(x => x.v)), k = L.findIndex(x => x.v === v); if (!w || !hasT(L[k]) && !msIn(SM.lower(I.how.join(' '))).some(z => z.v === v)) return 'no';
      S.push({ say: `The ${less ? 'least' : 'most'} is ${W(U.n(L[k]), U.sm)}. So ${a(mt(L[k]))} is the ${w}.` + SM.end('With the same unit, we compare the numbers.', `<b>${mt(L[k])}</b> is the ${w}.`), D: { t: 'bars', rows: B.rows(2), win: [k] } });
      return { kind: 'compare', eq: d => `${EQT(cap1(w))}${TK.EQ.op(':')}${TK.EQ.a(mt(L[k]), d)}`, steps: S };
    }
    function order() {
      if (!/\border\b/.test(Q) || TF) return 0;
      const down = /greatest\. |start with the (greatest|longest|largest|heaviest)|longest to|greatest to|largest to/.test(Q); let L = msIn(listed(Q)); if (L.length < 3) L = msIn(listed(Q), true); if (L.length < 3 || L.length > 5) return 'no';
      L.forEach((x, i) => { x.id = i; const pre = I.text.slice(0, 1e4), t = mt(x); const m2 = new RegExp(`([A-Z][a-z]+|[A-D]) ?${t.replace('.', '\\.')}`).exec(pre); if (m2 && /^([A-D]|[A-Z][a-z]{2,})$/.test(m2[1]) && !/^(Start|Order|Shortest|Write|Letters)$/.test(m2[1])) x.who = m2[1]; });
      if (!L.every(x => x.who)) L.forEach(x => { x.who = ''; });
      const U = oneUnit(L); if (!U) return 'no'; const S = L.slice().sort((p, q) => down ? q.v - p.v : p.v - q.v), nm2 = x => x.who || mt(x);
      if (I.exact) { const A = SM.lower(I.answer); let at = -1; for (const x of S) { const j = A.indexOf(SM.lower(nm2(x)), at + 1); if (j < 0) return 'no'; at = j; } }
      const B = barSteps(L, U), rows = B.rows(2), res = S.map(nm2).join(', ');
      B.S.push({ say: `Put them in order, ${down ? 'greatest' : 'least'} first: ${a(res)}.` + SM.end('With the same unit, we order the numbers.', `First: <b>${nm2(S[0])}</b>. Last: <b>${nm2(S[S.length - 1])}</b>.`), D: { t: 'bars', rows: S.map(x => rows.find(r => r.id === x.id)), win: S.map(x => x.id), num: 1, was: L.map(x => x.id) } });
      return { kind: 'order', eq: d => `${EQT('In order')}${TK.EQ.op(':')}${TK.EQ.a(res, d)}`, steps: B.S };
    }
    function same() {
      let m2 = new RegExp(`(?:equal to|the same as|equals?|equal to all) (${MR})`).exec(Q); const th = new RegExp(`all the \\w+ (longer|shorter|heavier|more|less) than (${MR})`).exec(Q); if (!th && !m2 || TF || !/circle|which/.test(Q)) return 0; if (th) m2 = Object.assign([th[0], th[2]], { index: th.index });
      const T0 = msIn(m2[1])[0], rest = Q.slice(m2.index + m2[0].length).replace(/[a-d]\) /g, ' ; '), L = msIn(rest).filter(x => x.fam === T0.fam).slice(0, 4); if (L.length < 2 || /\d [a-z]+ \+ \d/.test(rest)) return 'no';
      [T0, ...L].forEach((x, i) => { x.id = i; }); const U = oneUnit([T0, ...L]); if (!U) return 'no'; const cmpT = th && (/longer|heavier|more/.test(th[1]) ? 1 : -1), hit = L.filter(x => th ? (x.v - T0.v) * cmpT > 0 : Math.abs(x.v - T0.v) < 1e-6); if (!hit.length || I.exact && !hit.every(x => hasT(x))) return 'no';
      const B = barSteps([T0, ...L], U);
      B.S.push({ say: `Find the one${hit.length > 1 ? 's' : ''} ${th ? `${th[1]} than` : 'the same as'} ${y(mt(T0))}: ${a(list(hit.map(mt)))}.` + (th ? SM.end('With the same unit, we compare the numbers.', `Same <b>unit</b> first. Then <b>compare</b>.`) : SM.end(`${hit.length > 1 ? 'They are' : 'It is'} ${W(U.n(T0), U.sm)} too.`, `<b>${mt(T0)}</b> is <b>${mt(hit[0])}</b>.`)), D: { t: 'bars', rows: B.rows(2), win: hit.map(x => x.id), base: 0 } });
      return { kind: 'same', eq: d => th ? `${EQT(`${cap1(th[1])} than ${mt(T0)}`)}${TK.EQ.op(':')}${TK.EQ.a(hit.map(mt).join(', '), d)}` : EQL(mt(T0), hit.map(mt).join(', '), d), steps: B.S };
    }
    function opsPlan() {
      // A + B or A − B with units, or a short story: the whole and the parts taken away / put together
      let L = null, op = '', askU = null; const q0 = listed(Q);
      const mE = new RegExp(`(${MR}) ?([+-]) ?(${MR})`).exec(Q);
      if (mE) { L = [msIn(mE[1]).pop(), msIn(mE[3])[0]]; op = mE[2] === '+' ? '+' : '−'; }
      else if (/\b(cut off|cuts? off|uses?|pours? out|left|how (many|much) .*(longer|more)|difference|more meters)\b/.test(Q) && !/equal pieces|glasses|each |(?:parcel|package)s|per |laps/.test(Q)) { L = msIn(q0.replace(/[a-d]\) .*/, '')); op = '−'; if (/how many more meters make 1 km/.test(Q)) L = [msIn('1 km')[0], L[0]]; L = L.filter((x, i) => x && L.findIndex(z => z && z.v === x.v) === i); if (/longer|difference/.test(Q)) L.sort((p, q) => q.v - p.v); }
      else if (/total|altogether|in all|\badd\b/.test(Q) && !/each |(?:parcel|package)s|per |days/.test(Q)) { L = msIn(q0.replace(/[a-d]\) .*/, '')); op = '+'; }
      if (L && L.length > 2 && L.length % 2 === 0 && L.slice(0, L.length / 2).every((x, i) => x && x.v === L[i + L.length / 2].v)) L = L.slice(0, L.length / 2);
      const toM = /m and cm|a\) \d+ m \d+/.test(Q);
      if (!L || L.length < 2 || L.length > 3 || L.some(x => !x || x.fam !== L[0].fam)) return ops && !new RegExp(` \\+ \\d+ = ${UR}`).test(Q) ? 'no' : 0;
      const U = oneUnit(L); if (!U || !U.chg.length && !eqs.length && !toM) return 'no';
      const tot = op === '+' ? L.reduce((t, x) => t + x.v, 0) : L[0].v - L.slice(1).reduce((t, x) => t + x.v, 0); if (tot <= 0) return 'no';
      // the unit of the work: the unit the answer is in
      const tail = Q.match(new RegExp(`(?:in|many|much in) (${UR})(?=[ ?.])`, 'g')), un = I.answer ? msIn(SM.lower(I.answer)) : [], cand = U.big.concat([U.sm]).filter(u => (tail || []).some(t => WU[t.split(' ').pop()] === u));
      let wu = cand[0] || U.sm; const blank = new RegExp(`[+-] ?${MR} ?= ?(${UR})`).exec(Q); if (blank) wu = WU[blank[1]];
      if (L.some(x => (x.v / wu.v) % 1 && wu !== U.sm) || (tot / wu.v) % 1 && !(wu.fam.length === 1)) wu = U.sm;
      const v = x => R3(x.v / wu.v), r = R3(tot / wu.v), big = U.big[0] || (U.sm.id === 'cm' ? WU.m : null); if (!has(r) && !(hasT({ fam: L[0].fam, v: tot }))) return 'no';
      const chg = L.filter(x => x.p.length > 1 || x.p[0].u !== wu), S = [], bt = v(L[0]) + (op === '+' ? L.slice(1).reduce((t, x) => t + v(x), 0) : 0), part = x => ({ v: v(x), w: W(v(x), wu) });
      const cs = chg.map(x => conv(x.p, [wu], I, s)); if (cs.some(c => !c)) return 'no';
      if (cs.length) { const c = cs[0]; S.push({ say: `The units are not the same. ${UN(c)}.`, D: pic(c, 1) }); S.push({ say: `${trade(c)} ${c.src} ${c.eq} ${g(c.ans)}.${cs[1] ? ` ${cs[1].src} = ${g(cs[1].ans)}.` : ''}`, D: pic(c, 2) }); }
      if (op === '+') S.push({ say: `Put the parts in one bar: ${L.map((x, i) => (i ? g : o)(W(v(x), wu))).join(' and ')}.`, D: { t: 'join', tot: bt, parts: L.map(part), lab: '?' } });
      else { S.push({ say: `Start with the whole bar: ${o(W(v(L[0]), wu))}.`, D: { t: 'join', tot: bt, whole: W(v(L[0]), wu), parts: [] } }); S.push({ say: `Take away ${L.slice(1).map(x => g(W(v(x), wu))).join(' and ')}. Find what is left.`, D: { t: 'join', tot: bt, whole: W(v(L[0]), wu), parts: L.slice(1).map(part), rest: '?', rv: r } }); }
      let mix = ''; if (wu === U.sm && op === '+' && big && r >= big.v / wu.v && r % (big.v / wu.v) && toM) { const k = big.v / wu.v; mix = `${W(Math.floor(r / k), big)} and ${W(r % k, wu)}`; }
      const sums = L.map(x => F(v(x))).join(` ${op} `); let extra = ''; const a0 = un[0]; if (a0 && a0.fam === L[0].fam && a0.p.length === 1 && Math.abs(a0.v - tot) < 1e-6 && a0.p[0].u !== wu && a0.p[0].u.v > wu.v && /circle/.test(Q)) extra = `${W(r, wu)} = ${mt(a0)}`; else if (!has(r) || !mix && hasT({ fam: L[0].fam, v: tot }) && I.exact && !new RegExp(`(^|[^\\d])${F(r)} `).test(I.answer)) { const u2 = U.big[0]; if (R3(tot / u2.v) && has(R3(tot / u2.v))) extra = `${W(r, wu)} = ${W(R3(tot / u2.v), u2)}`; }
      const fin = mix || (extra ? extra.split(' = ')[1] : W(r, wu));
      S.push({ say: `${sums} = ${a(F(r))}. ${mix || extra ? `${W(r, wu)} = ${a(fin)}.` : `${op === '+' ? 'The total' : /left|cut|use|pour|take/.test(Q) ? 'What is left' : 'The difference'} is ${a(fin)}.`}` + SM.end('We can only add or take away the same unit.', `${sums} is <b>${F(r)}</b>.`), D: op === '+' ? { t: 'join', tot: bt, parts: L.map(part), lab: fin, ans: 1 } : { t: 'join', tot: bt, whole: W(v(L[0]), wu), parts: L.slice(1).map(part), rest: fin, rv: r, ans: 1 } });
      return { kind: 'join', eq: d => `${L.map(x => TK.EQ.g(mt(x))).join(TK.EQ.op(op))}${TK.EQ.op('=')}${TK.EQ.a(fin, d)}`, steps: S };
    }
    // some equal parts: 4 parcels of 426 g, a track 3 times, 6 equal pieces, how many cups fill a jug
    function multPlan() {
      const q1 = Q.replace(new RegExp(`${MR} ?= ?${MR}`, 'g'), ' '), M = msIn(q1).filter(x => !(/\d days/.test(q1) && x.p[0].u.id === 'd')).filter((x, i, L2) => L2.findIndex(z => z.v === x.v) === i), tail = [...Q.matchAll(new RegExp(`(?:in|many) (${UR})(?=[ ?.]|$)`, 'g'))].map(x => WU[x[1]]);
      let N = (/(\d+) (?:laps|(?:parcel|package)s|times|(?:jug|pitcher)s|glasses|days|equal pieces|equal parts)/.exec(q1) || [])[1]; N = N ? +N : 0; if (/each side is/.test(Q) && I.ans.includes(12)) N = 4;
      const cups = M.length === 2 && /how many (cups|glasses|bottles|bags|(?:jug|pitcher)s) can/.exec(Q), u = tail[tail.length - 1];
      if (cups) { const [T0, p] = M.sort((x, z) => z.v - x.v); if (T0.fam !== p.fam || T0.p[0].u === p.p[0].u) return 0; const wu = p.p[0].u, c = conv(T0.p, [wu], I, s), k = R3(T0.v / p.v), wn = cups[1]; if (!c || !blkable(c) || !Number.isInteger(k) || k > 12 || !has(k)) return 0; const P = Array.from({ length: k }, () => ({ v: p.p[0].n, w: W(p.p[0].n, wu) }));
        return { kind: 'equal parts', eq: d => `${TK.EQ.g(mt(T0))}${TK.EQ.op('÷')}${TK.EQ.g(mt(p))}${TK.EQ.op('=')}${TK.EQ.a(`${k} ${wn}`, d)}`, steps: [{ say: `The units are not the same. ${UN(c)}.`, D: pic(c, 1) }, { say: `${trade(c)} ${c.src} = ${g(c.ans)}.`, D: pic(c, 2) }, { say: `How many ${g(mt(p))} are in ${F(c.tot)}? Fill 1 at a time and count.`, D: { t: 'join', tot: c.tot, parts: P, eq: 1, lab: c.ans } }, { say: `${F(c.tot)} ÷ ${F(p.p[0].n)} = ${a(F(k))}. We can fill ${a(`${k} ${wn}`)}.` + SM.end(`${k} × ${F(p.p[0].n)} = ${F(c.tot)}.`, `Same <b>unit</b> first. Then <b>divide</b>.`), D: { t: 'join', tot: c.tot, parts: P, eq: 1, ans: 1, lab: `${k} ${wn}` } }] }; }
      if (N < 2 || N > 12 || M.length !== 1 || M[0].p.length > 1) return 0; const A0 = M[0], u0 = A0.p[0].u, n0 = A0.p[0].n;
      if (/equal pieces|equal parts/.test(Q)) { if (!u || u === u0 || u.fam !== u0.fam) return 0; const c = conv(A0.p, [u], I, s), e = c && R3(c.tot / N); if (!c || !blkable(c) || !has(e)) return 0; const P = t => Array.from({ length: N }, () => ({ v: e, w: t }));
        return { kind: 'equal parts', eq: d => `${TK.EQ.g(mt(A0))}${TK.EQ.op('÷')}${TK.EQ.g(String(N))}${TK.EQ.op('=')}${TK.EQ.a(W(e, u), d)}`, steps: [{ say: `We want ${u.pl}. ${UN(c)}.`, D: pic(c, 1) }, { say: `${trade(c)} ${c.src} = ${g(c.ans)}.`, D: pic(c, 2) }, { say: `Cut it into ${N} equal parts.`, D: { t: 'join', tot: c.tot, parts: P('?'), eq: 1, lab: c.ans } }, { say: `${F(c.tot)} ÷ ${N} = ${a(F(e))}. Each part is ${a(W(e, u))}.` + SM.end(`${N} × ${F(e)} = ${F(c.tot)}.`, `Same <b>unit</b> first. Then <b>divide</b>.`), D: { t: 'join', tot: c.tot, parts: P(F(e)), eq: 1, lab: c.ans, hot: 1 } }] }; }
      if (/how much .* is left|then|cost|share/.test(Q)) return 0;
      const tot = R3(n0 * N), ch = u && u !== u0 && u.fam === u0.fam ? u : null; if (!has(tot) && !(ch && has(R3(tot * u0.v / ch.v)))) return 0;
      const P = Array.from({ length: N }, () => ({ v: n0, w: F(n0) })), c = ch && conv([{ n: tot, u: u0 }], [ch], I, s); if (ch && (!c || !has(c.vals))) return 0;
      const S = [{ say: `${N === 4 && /side/.test(Q) ? '4 equal sides' : `${N} equal parts`}. Each one is ${y(mt(A0))}.`, D: { t: 'join', tot, parts: P, eq: 1, lab: '?' } }, { say: `${N} × ${F(n0)} = ${ch ? g(W(tot, u0)) : a(W(tot, u0))}.` + (ch ? '' : SM.end(`${N} equal parts: multiply.`, `<b>${N}</b> times <b>${F(n0)}</b> is <b>${F(tot)}</b>.`)), D: { t: 'join', tot, parts: P, eq: 1, lab: W(tot, u0), ans: 1 } }];
      if (c) S.push({ say: `Now change to ${ch.pl}. ${UN(c)}.`, D: { t: 'tab', h: [c.f.big.pl, c.f.sm.pl], rows: [[F(1), F(c.f.q)], c.up ? [F(c.n), '?'] : ['?', F(c.tot)]], st: 1 } }, { say: `${F(tot)} ${c.up ? '×' : '÷'} ${F(c.f.q)} = ${a(F(c.vals[0]))}. So ${W(tot, u0)} = ${a(c.ans)}.` + SM.end(whyOf(c), `<b>${W(tot, u0)}</b> is <b>${c.ans}</b>.`), D: { t: 'tab', h: [c.f.big.pl, c.f.sm.pl], rows: [[F(1), F(c.f.q)], [F(c.n), F(c.tot)]], ar: { x: (c.up ? '× ' : '÷ ') + F(c.f.q), back: !c.up }, hot: [1, c.up ? 1 : 0], st: 3 } });
      return { kind: 'equal parts', eq: d => `${TK.EQ.g(String(N))}${TK.EQ.op('×')}${TK.EQ.g(mt(A0))}${TK.EQ.op('=')}${TK.EQ.a(c ? c.ans : W(tot, u0), d)}`, steps: S };
    }
    function convs() {
      let out = 0; for (const k of [0, 1, 2]) { if (k === 0 && !eqs.length) continue; const r = convs1(k); if (r && r !== 'no') return r; out = out || r; } return out;
    }
    function convs1(kind) {
      let L = kind ? [] : eqs.map(e => ({ from: e.M.p, to: e.t })), m3;
      const add = (f, t) => { const M = msIn(f)[0]; if (M && WU[t[0]] && M.p[0].u !== WU[t[0]]) L = [{ from: M.p, to: t.map(x => WU[x]) }]; };
      const q1 = Q.replace(/(?<![\d.,])1 [a-z]+ (?:=|≈) [\d,.]+ [a-z]+/g, ' ').replace(/[\d,.]+ [a-z]+ (?:=|≈) 1 [a-z]+/g, ' ');
      if (!L.length) {
        if (kind === 2) { const M = msIn(q1).find(x => x.p.length > 1), t = [...Q.matchAll(new RegExp(`(?:in|to|=) (${UR})(?=[ ?.]|$)`, 'g'))].map(x => WU[x[1]]).find(u => M && u.fam === M.fam && u.v <= M.p[1].u.v); if (M && t) L = [{ from: M.p, to: [t] }]; }
        else if ((m3 = new RegExp(`(?:convert|change) (${MR}) to (${UR})(?: and (${UR}))?`).exec(Q))) add(m3[1], [m3[2], m3[3]].filter(Boolean));
        else if ((m3 = new RegExp(`convert (${UR}) to (${UR})`).exec(Q))) { const u1 = WU[m3[1]], k = (Q.match(new RegExp(`1 (?:${u1.sg}|${u1.pl})(?![a-z])`, 'g')) || []).length, u2 = WU[m3[2]], k2 = (Q.match(new RegExp(`1 (?:${u2.sg}|${u2.pl})(?![a-z])`, 'g')) || []).length; const M = msIn(q1).filter(x => x.p[0].u === u1 && x.p[0].n > 1)[0]; if (M) L = [{ from: M.p, to: [u2] }]; else if (k > 0) L = [{ from: [{ n: k, u: u1 }], to: [u2] }]; void k2; }
        else if ((m3 = new RegExp(`(?:how many|find the|circle the|write the|write how many) (${UR})(?: are in| are| in| make| is) (?:a |an )?(${MR}|${UR})`).exec(Q))) add(/^\d/.test(m3[2]) ? m3[2] : '1 ' + m3[2], [m3[1]]);
        else if ((m3 = new RegExp(`(${MR}) (?:is|are) how many (${UR})`).exec(Q))) add(m3[1], [m3[2]]);
        else if ((m3 = new RegExp(`there are (${UR}) in (${MR}|1 ${UR})`).exec(Q))) add(m3[2], [m3[1]]);
        else if ((m3 = new RegExp(`(${MR}) (${UR}) ?$`).exec(Q))) add(m3[1], [m3[2]]);
        else if ((m3 = new RegExp(`(?:how many|how long is it in|in|about how many) (${UR})(?=[ ?.])`).exec(q1)) || (m3 = new RegExp(`\\? (${UR}) ?$`).exec(q1))) { const M = msIn(q1); if (M.length === 1) add(q1.slice(M[0].i).match(new RegExp(MR))[0], [m3[1]]); }
        else if ((m3 = new RegExp(`(${MR}) is the same as`).exec(Q))) { const M = msIn(Q)[0]; const t = I.answer && msIn(SM.lower(I.answer).replace(/^circle /, ''))[0] || msIn(SM.lower(I.how.join(' ; ')))[1]; const U0 = M && M.p[0].u; const cand = [...Q.matchAll(new RegExp(`\\d+ (${UR})`, 'g'))].map(x => WU[x[1]]).filter(u => u !== U0 && u.fam === U0.fam); if (cand.length) add(m3[1], [cand[0].v > U0.v && cand.find(u => u.v === U0.v * M.p[0].n) ? cand.find(u => u.v === U0.v * M.p[0].n).sg : cand[0].sg]); void t; }
      }
      if (!L.length || TF && !/how many/.test(Q) && !/^\d/.test(I.answer)) return 0;
      const seen = new Set(); L = L.filter(x => { const k = x.from.map(z => z.n + z.u.id).join() + x.to.map(z => z.id).join(); if (seen.has(k)) return 0; seen.add(k); return 1; });
      if (L.length > 4) return 'no';
      const C = L.map(x => { const F0 = x.from; if (F0[1] && F0[1].u !== x.to[0] && F0[0].u.v > x.to[0].v && F0[1].u.v < x.to[0].v) return null; return conv(F0, x.to, I, s); });
      if (C.some(c => !c) || !C.every(c => free && eqs.length || has(c.vals.filter(v => v)))) return 'no';
      // the problem goes on after the change (a story with more numbers): only when the last number of the answer is ours
      if (I.exact && I.ans.length && !new RegExp('table|number line').test(Q)) { const mul = v => C.some(c => { const z = v / c.f.q; return v < c.tot && Math.abs(z - Math.round(z)) < 1e-6; }), ours = C.flatMap(c => c.vals.concat([c.n, c.tot, c.f.q, c.f.p, c.rem, c.k, c.n * c.f.q])).concat(TK.numsIn(Q)); if (I.ans.some(v => !mul(v) && !ours.some(z => Math.abs(z - v) < 1e-6))) return 'no'; }
      if (C.length === 1) {
        const c = C[0]; if (c.k === 1 && !c.rem && c.f.p === 1) { const f1 = factPlan(c, !c.up); if (f1) return f1; if (c.f.q > 1200) return 'no'; }
        return { kind: 'conv', eq: d => EQL(c.src, c.ans, d, c.e2), steps: steps1(c) };
      }
      const S = [], sameF = C.every(c => c.f.big === C[0].f.big && c.f.sm === C[0].f.sm), done = [];
      if (C.length < 5) S.push({ say: sameF ? `${UN(C[0])}.` : `Say the fact first. ${C.slice(0, 2).map(UN).filter((t, i, L2) => L2.indexOf(t) === i).join('. ')}.`, D: C[0].f.q <= 1000 && C[0].f.p === 1 && partsOf(C[0].f.q) ? cutPic(C[0], 2) : pic(Object.assign({}, C[0], { k: 1, n: C[0].f.p, tot: C[0].f.q, rem: 0, up: 1, src: '' }), 2, { cap: '' }) });
      C.forEach((c, i) => { const one1 = c.k === 1 && !c.rem && c.f.p === 1; done.push(c.sum); S.push({ say: `${y(c.src)}: ${one1 ? '' : trade(c, 1) + ' '}${c.src} ${c.eq} ${a(c.ans)}.` + (i === C.length - 1 ? SM.end(whyOf(c), `<b>${c.src}</b> ${c.eq} <b>${c.ans}</b>.`) : ''), D: pic(c, blkable(c) ? 2 : 3, { done: done.slice() }) }); });
      return { kind: 'conv', eq: () => EQT(`Convert ${C.length} measures`), steps: S };
    }
    function table() {
      if (!/complete the table|double number line/.test(Q)) return 0;
      const A = [s.big, s.small].map(w => WU[SM.lower(w).replace('riyal', 'qr')]), n = s.rows.map(num).filter(x => x > 0); if (!A[0] || !A[1] || n.length < 2) return 0;
      const f = factOf(A[0], A[1], I, s); if (!f || f.p !== 1 || f.big !== A[0]) return 0; const ask = n.filter(x => x !== 1 && I.ans.includes(R3(x * f.q))); if (!ask.length || ask.length > 4) return 'no';
      const extra = I.ans.filter(v => !n.includes(v) && !n.some(x => R3(x * f.q) === v)); if (extra.length) return 'no';
      const hd = [f.big.pl, f.sm.pl], rows = st => [['1', F(f.q)], ...ask.map((x, i) => [F(x), i < st ? F(x * f.q) : '?'])], S = [{ say: `1 ${f.big.sg} = ${W(f.q, f.sm)}. So we multiply by ${o(F(f.q))}.`, D: { t: 'tab', h: hd, rows: rows(0).slice(0, 1), ar: { x: `× ${F(f.q)}` }, st: 0 } }, { say: `Now ${ask.length > 1 ? 'the other rows' : 'the other row'}. We need the ${f.sm.pl}.`, D: { t: 'tab', h: hd, rows: rows(0), st: 1 } }];
      ask.forEach((x, i) => S.push({ say: `${y(F(x))} × ${F(f.q)} = ${a(F(x * f.q))}. ${cap1(W(x, f.big))} = ${a(W(x * f.q, f.sm))}.` + (i === ask.length - 1 ? SM.end('Every row uses the same rule.', `Times <b>${F(f.q)}</b> each time.`) : ''), D: { t: 'tab', h: hd, rows: rows(i + 1), ar: { x: `× ${F(f.q)}`, at: i + 1 }, hot: [i + 1, 1], st: 3 } }));
      return { kind: 'table', eq: d => `${EQT(`1 ${f.big.sg}`)}${TK.EQ.op('=')}${TK.EQ.g(W(f.q, f.sm))}`, steps: S };
    }
    function unitW(u) { return nm(u) ? u.ab : u.pl; }
  }
  const EQT = t => `<span class="eq-op">${esc(t)}</span>`;
  // a rate, a recipe, a ratio (the set-up's own words): a table with the same × or ÷ on both sides
  function ratio(s, I, Q, cfg) {
    const NQ = TK.numsIn(I.text), f = cfg.factor, rs = cfg.rows, L = w => String(w), A = L(cfg.from), B = L(cfg.to), Al = A.toLowerCase(), Bl = B.toLowerCase();
    if (!f || /th$|ths$|thirds|quarters|halves|fifths|parts|original|first/.test(Al)) return null;
    const TF = /true or false|true false|truefalse/.test(Q); const one = w => ({ boxes: 'box', children: 'child', people: 'person' }[w] || w.replace(/s$/, ''));
    const wA = n => /^(kg|g|qr)$/i.test(A) ? (A === 'QR' ? `QR ${money(n)}` : `${F(n)} ${A}`) : `${F(n)} ${n === 1 ? one(A) : A}`, unitB = (B.match(/\((.*)\)/) || [])[1], nB = B.replace(/ ?\(.*\)/, '');
    const wB = n => B === 'QR' ? `QR ${money(n)}` : unitB ? `${F(n)} ${unitB} ${nB}` : /^(kg|g|cm|m|degrees)$/.test(B) ? `${F(n)} ${B}` : `${F(n)} ${n === 1 ? one(B) : B}`;
    if (A === 'makes') return ratioRun('people');
    return ratioRun(A);
    function money(n) { return Number.isInteger(R3(n)) ? F(n) : R3(n).toFixed(2); }
    function ratioRun(A0) {
      const wa = n => A0 === A ? wA(n) : `${F(n)} ${A0}`, inQ = x => NQ.some(z => Math.abs(z - x) < 1e-6);
      // how many groups: the length is cut into equal parts (squares on a plan, pizzas for the money)
      if (rs.some(x => typeof x !== 'number' || !Number.isFinite(x))) {
        if (f < 1) return null;
        const T = NQ.filter(x => x > f && Math.abs(x / f - Math.round(x / f)) < 1e-9).filter(x => SM.agrees(I, x / f))[0]; if (!T || T / f > 10) return null;
        if (I.exact && /altogether/.test(Q)) return null;
        const c = { up: 0, k: T / f, n: T / f, tot: T, rem: 0, f: { p: 1, q: f, big: { sg: one(A) }, sm: { sg: B } }, src: wB(T), e2: '=', W: (n, u) => u === c.f.big ? wA(n) : wB(n) };
        return { kind: 'groups', eq: d => `${TK.EQ.g(F(T))}${TK.EQ.op('÷')}${TK.EQ.g(F(f))}${TK.EQ.op('=')}${TK.EQ.a(F(T / f), d)}`, steps: [
          { say: `1 ${one(A)} is ${y(wB(f))}.`, D: pic(Object.assign({}, c, { k: 1, n: 1, tot: f, up: 1 }), 2, { cap: '' }) }, { say: `We have ${y(wB(T))}. Draw one long bar.`, D: pic(c, 1) },
          { say: `Cut off ${g(wB(f))} each time. Each piece is ${o('1 ' + one(A))}. Count: ${upto(1, T / f)}.`, D: pic(c, 2) }, { say: `${F(T)} ÷ ${F(f)} = ${a(F(T / f))}. So it is ${a(wA(T / f))}.` + SM.end(`${F(T / f)} groups of ${F(f)} make ${F(T)}.`, `<b>${F(T / f)}</b> groups of <b>${F(f)}</b>.`), D: pic(c, 3) }] };
      }
      let X = rs.slice(); const nB2 = x => R3(x * f);
      if (!(inQ(X[0]) && inQ(nB2(X[0])))) { const ok17 = I.exact && X.length > 1 && X.slice(1).every(x => x === 1 || inQ(nB2(x)) || I.ans.some(z => Math.abs(z - nB2(x)) < 1e-6)); const b = NQ.find(x => !X.includes(x) && inQ(nB2(x)) && x !== nB2(x)); if (b) X.unshift(b); else if (!ok17 && !(X[0] === 1 && inQ(nB2(1)))) return null; }
      if (X.length < 2 || X.length > 6) return null;
      if (/degrees/.test(B) && inQ(360)) { /* 36 children are 360 degrees */ }
      // the parts of a recipe: every amount named with the first number
      let cols = [{ h: cap1(A0), n: x => x, w: wa }, { h: cap1(B), n: nB2, w: wB }];
      const rc = [...I.low.matchAll(/(\d[\d,.]*) (?:(g|ml) )?(flour|eggs?|milk|butter|oats|water|rice|onions?|tea|chickpeas|sugar|tomatoes|carrots)/g)].map(m => ({ v: nOf(m[1]), u: m[2] === 'ml' ? 'mL' : m[2] || '', w: m[3] })), sn = new Set(), rec = rc.filter(z => { if (sn.has(z.w.replace(/s$/, ''))) return 0; sn.add(z.w.replace(/s$/, '')); return 1; });
      if (/people|cups|makes/.test(A) && rec.length > 1 && rec.length < 4 && !TF) cols = [cols[0]].concat(rec.map(z => ({ h: cap1(z.w) + (z.u ? ` (${z.u})` : ''), n: x => R3(x * z.v / X[0]), w: n => `${F(n)}${z.u ? ' ' + z.u : ''} ${n === 1 ? z.w.replace(/s$/, '') : z.w}` })));
      const ask = X.slice(1), step = [], known = X.map((x, i) => i ? inQ(x) : true); let flip = false;
      if (cols.length === 2 && !ask.every(inQ) && ask.every(x => inQ(nB2(x)))) flip = true;       // the second column is given: find the first
      const src = flip ? 1 : 0, dst = flip ? 0 : 1; void known;
      const last = X[X.length - 1], fin = cols.slice(1).map(c => c.n(last));
      if (TF ? I.tf == null : !SM.agrees(I, flip ? last : fin) && !SM.agrees(I, ask.map(nB2)) && !(I.ans.length && ask.some(x => I.ans.includes(nB2(x))) && !TF)) return null;
      const via = i => { for (let j = i - 1; j >= 0; j--) { const k = X[i] / X[j]; if (Math.abs(k - Math.round(k)) < 1e-9) return { j, op: '×', k: Math.round(k) }; if (Math.abs(1 / k - Math.round(1 / k)) < 1e-9) return { j, op: '÷', k: Math.round(1 / k) }; } return null; };
      const V = X.map((_, i) => i ? via(i) : null); if (V.slice(1).some(v => !v)) return null;
      const cell = (i, c, open) => { const n = cols[c].n(X[i]); return !open && i && (flip ? c === 0 : c > 0) ? '?' : /QR/.test(cols[c].h) ? money(n) : F(n); };
      const rows = (upTo, vis) => X.slice(0, vis).map((_, i) => cols.map((_2, c) => cell(i, c, i < upTo))), hd = cols.map(c => c.h);
      const kg = B === 'g' && inQ(R3(nB2(X[0]) / 1000)) && !inQ(nB2(X[0])) ? `${F(nB2(X[0]) / 1000)} kg = ${F(nB2(X[0]))} g. ` : '';
      const S = [{ say: `${kg}${cap1(cols[0].w(X[0]))} ${/degrees/.test(B) ? 'are' : X[0] === 1 || cols[0].w(X[0]).includes(' kg') ? 'goes with' : 'go with'} ${list(cols.slice(1).map(c => c.w(c.n(X[0]))))}.`, D: { t: 'tab', h: hd, rows: rows(1, 1), st: 0 } }];
      const many = X.length > 4;
      for (let i = 1; i < X.length; i++) {
        const v = V[i], u = `${v.op} ${v.k}`, P0 = cols[src].n(X[v.j]), P1 = cols[src].n(X[i]), D = (o2, st) => ({ t: 'tab', h: hd, rows: rows(o2, i + 1), side: { a: v.j, b: i, l: src === 0 || o2 > i ? u : '', r: src === 1 || o2 > i ? u : '' }, hot: st === 3 ? [i, flip ? 0 : -1] : null, st });
        if (many && i > 1) { if (i === 2) { const r = X.slice(2), c = r.length > 3 ? [r.slice(0, Math.ceil(r.length / 2)), r.slice(Math.ceil(r.length / 2))] : [r]; let to = 2; c.forEach((q, j) => { to += q.length; S.push({ say: `${j ? '' : `1 ${one(A)} is ${o(F(f))}, so multiply each one by ${o(F(f))}. `}${q.map(x => `${F(x)} × ${F(f)} = ${a(F(nB2(x)))}`).join('. ')}.`, D: { t: 'tab', h: hd, rows: rows(to, X.length), st: 3, hot: [to - 1, -2] } }); }); } continue; }
        if (X.length <= 3) S.push({ say: `Look at ${y(cols[src].w(P1))}. ${F(P0)} ${v.op} ${v.k} = ${F(P1)}.`, D: D(i, 1) });
        S.push({ say: `Do the same on the other side: ${flip ? `${F(X[v.j])} ${u} = ${a(cols[0].w(X[i]))}` : cols.slice(1).map(c => `${/QR/.test(c.h) ? money(c.n(X[v.j])) : F(c.n(X[v.j]))} ${u} = ${a(c.w(c.n(X[i])))}`).join('. ')}.`, D: D(i + 1, 3) });
      }
      if (S.length > 6) return null;
      const res = flip ? cols[0].w(last) : (ask.length > 1 && !many && ask.every(x => I.ans.includes(nB2(x))) && V.slice(1).every(v => v.j === 0) ? ask : [last]).map(x => cols.slice(1).map(c => c.w(c.n(x))).join(', ')).join('; ');
      let v = ''; if (TF) { const cl = I.claim ? TK.numsIn(I.claim.say) : []; const ok = cl.length === 2 && Math.abs(nB2(cl[0]) - cl[1]) < 1e-6; if (cl.length !== 2 || !X.includes(cl[0]) || ok !== I.tf) return null; v = ` ${I.claim.who} says ${wB(cl[1])}. ${a(ok ? 'True' : 'False')}.`; }
      S[S.length - 1].say += v + SM.end('Both sides change in the same way.', `Do the <b>same</b> to both sides.`);
      return { kind: 'ratio', eq: d => `${TK.EQ.g(flip ? cols[1].w(cols[1].n(last)) : cols[0].w(last))}<span class="eq-op">:</span>${TK.EQ.a(res, d)}`, steps: S };
    }
  }
  /* the step's picture. Orange = the big unit, green = the small unit, yellow = given, blue = the answer */
  const CO = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], y: ['#fde68a', '#d4a514'], b: ['#dbe8fb', '#1857b8'], w: ['#fff', '#7b8896'] }, INK = '#1d2733', DW = 600;
  const fit = (t, w, max) => Math.max(15, Math.min(max, w / (String(t).length * 0.56 + 0.4)));
  const tx = (t, x, yy, fs, o2) => { o2 = o2 || {}; return `<text x="${x.toFixed(1)}" y="${(yy + 1).toFixed(1)}" font-size="${fs.toFixed(1)}" font-weight="800" fill="${o2.c || INK}" text-anchor="${o2.a || 'middle'}" dominant-baseline="middle"${o2.d || ''}>${esc(t)}</text>`; };
  const bx = (x, yy, w, h, c, d, o2) => `<rect${d || ''} x="${x.toFixed(1)}" y="${yy.toFixed(1)}" width="${Math.max(2, w).toFixed(1)}" height="${h}" rx="${Math.min(8, w / 3).toFixed(1)}" fill="${CO[c][0]}" stroke="${CO[c][1]}" stroke-width="4"${o2 || ''}/>`;
  const pill = (t, cx, yy, c, d, max) => { const fs = fit(t, 540, max || 34), w = t.length * fs * 0.58 + 36; return `<g${d || ''}>${bx(cx - w / 2, yy - fs * 0.78, w, +(fs * 1.56).toFixed(1), c)}${tx(t, cx, yy, fs, { c: c === 'b' ? CO.b[1] : INK })}</g>`; };
  function drawDm(ctx, D) {
    let g = '', H = 300; if (D.t === 'ln') [g, H] = drawLn(D);
    if (D.t === 'cut') {
      const w = 560 / D.k, x0 = 20; g += `<g data-top="1">${bx(x0, 20, 560, 92, 'o')}${tx(D.top, 300, 66, 44)}</g>`;
      if (D.st >= 2) { for (let i = 0; i < D.k; i++) { const t = F((i + 1) * D.e); g += `<g data-part="${i}">${bx(x0 + i * w, 124, w, 92, 'g')}${tx(t, x0 + (i + 0.5) * w, 170, fit(t, w - 6, 40), { c: D.st === 3 && i === D.k - 1 ? CO.b[1] : INK })}</g>`; } g += D.st === 3 ? pill(`${D.top} = ${D.tot}`, 300, 268, 'b', ' data-ans="1"', 38) : tx(`Each part: ${D.each}`, 300, 262, 32); }
      H = D.st >= 2 ? 304 : 304;
    } else if (D.t === 'blk') {
      const whole = Math.floor(D.k + 1e-9), fr = D.k - whole, C = []; for (let i = 0; i < whole; i++) C.push({ f: 1, o: D.bw, g: D.sw, c: i + 1 });
      if (fr > 1e-6) C.push({ f: fr, o: D.frac[0], g: D.frac[1], c: D.k }); if (D.rem) C.push({ f: D.rem / D.q, g: D.rw, r: 1 });
      const per = C.length <= 5 ? C.length : Math.ceil(C.length / 2), R = []; for (let i = 0; i < C.length; i += per) R.push(C.slice(i, i + per));
      const vw = c => Math.max(0.52, c.f), units = Math.max(...R.map(r => r.reduce((t, c) => t + vw(c), 0)), whole ? 0 : 1), cw = Math.min(whole ? 210 : 440, 568 / units), h = R.length > 1 ? 50 : 72, tH = R.length > 1 ? 34 : 42; let yy = 8, i = 0;
      const cp = D.st >= 3 ? (D.src2 || '') : D.cap; void cp;
      if (D.cap) { g += pill(D.st === 3 && D.sum ? D.sum : D.cap, 300, yy + 28, D.st === 3 && D.sum ? 'b' : 'y', D.st === 3 ? ' data-ans="1"' : ' data-cap="1"'); yy += 66; }
      const showO = D.up || D.st >= 2, showG = !D.up || D.st >= 2;
      if (!whole && fr) g += `<rect x="${300 - cw / 2}" y="${yy}" width="${cw}" height="${2 * h}" rx="8" fill="none" stroke="#7b8896" stroke-width="3" stroke-dasharray="9 7"/>`;
      R.forEach(r => { let x = whole ? (R.length > 1 ? 300 - cw * per / 2 : 300 - r.reduce((t, c) => t + vw(c), 0) * cw / 2) : 300 - cw / 2;
        if (showG && !showO) { const w0 = r.reduce((t, c) => t + vw(c), 0) * cw; g += `<g data-bar="1">${bx(x, yy + h, w0, h, 'g')}${R.length === 1 && D.cap ? tx(D.cap, x + w0 / 2, yy + h * 1.5, fit(D.cap, w0 - 10, 40)) : ''}</g>`; }
        r.forEach(c => { const w = cw * vw(c), lab = (t, y0) => { const p = /^(QR )?([\d.,]+) (.+)$/.exec(t); if (w < 92 && p && t.length > 7) { const f1 = Math.min(h * 0.4, fit(p[2], w - 6, 26)); return tx(p[2], x + w / 2, y0 + h * 0.3, f1) + tx(p[3], x + w / 2, y0 + h * 0.72, fit(p[3], w - 4, h * 0.36)); } return tx(t, x + w / 2, y0 + h / 2, fit(t, w - 8, 32)); };
          const Q0 = D.trs, dn = Q0 && !D.up && i >= Q0, tr = !Q0 || (D.up ? D.trs.includes(String(i)) : i < Q0);      // Try it: only the blocks that were traded so far
          if (dn && i === Q0) g += `<g data-bar="1">${bx(x, yy + h, r.slice(r.indexOf(c)).reduce((z, k) => z + vw(k), 0) * cw, h, 'g')}</g>`;
          if (showO && c.o && !dn) g += `<g data-o="${i}">${bx(x, yy, w, h, 'o')}${lab(c.o, yy)}</g>`;
          if (tr && (showG && showO || showG && c.r && showO)) g += `<g data-g="${i}">${bx(x, yy + h, w, h, 'g')}${lab(c.g, yy + h)}</g>`;
          if (D.st >= 2 && tr) { const last = i === C.length - 1, t = Q0 && D.up ? F((D.trs.indexOf(String(i)) + 1) * D.q) : D.up ? F(c.r ? D.tot : c.c * D.q) : c.r ? '+ ' + F(D.rem) : F(c.c * D.p); if (D.st === 3 || !last || whole > 1 || c.f < 1 || C.length === 1) g += tx(t, x + w / 2, yy + 2 * h + tH / 2, Math.min(30, fit(t, w, 30)), { c: last && D.st === 3 ? CO.b[1] : INK, d: ` data-n="${i}"` }); }
          x += w; i++; }); yy += 2 * h + (D.st >= 2 || R.length > 1 ? tH : tH) + 6; });
      if (D.tag) { g += `<g data-tag="1">${bx(30, yy + 4, 540, 58, D.good ? 'b' : 'w')}${tx(D.tag, 50, yy + 33, 30, { a: 'start' })}${tx(D.good ? 'True' : 'False', 550, yy + 33, 32, { a: 'end', c: CO.b[1] })}</g>`; yy += 70; }
      if (D.done) { D.done.forEach((t, j) => { const L = j === D.done.length - 1, c2 = D.done.length > 1, x = c2 ? 152 + (j % 2) * 296 : 300, f = fit(t, 270, 27); g += `<g${L ? ' data-ans="1"' : ''}>${bx(x - 142, yy + 2 + Math.floor(j / 2) * 52, 284, 46, L ? 'b' : 'w')}${tx(t, x, yy + 25 + Math.floor(j / 2) * 52, f, { c: CO.b[1] })}</g>`; }); yy += Math.ceil(D.done.length / 2) * 52 + 4; }
      H = Math.max(yy, 250);
    } else if (D.t === 'tab') {
      const nc = D.h.length, sd = D.side ? 96 : 6, ax = nc === 2 && !D.side ? 150 : 0, cw = (DW - 2 * sd - ax) / nc, rh = D.rows.length > 4 ? 52 : 68, X = c => sd + c * (cw + ax), y0 = 8;
      const cl = c => c === 0 ? 'o' : c === 1 ? 'g' : 'p';
      D.h.forEach((t, c) => { g += `<g>${bx(X(c), y0, cw, rh - 6, cl(c))}${tx(t, X(c) + cw / 2, y0 + rh / 2 - 3, fit(t, cw - 10, 30))}</g>`; });
      D.rows.forEach((r, i) => { const yy = y0 + (i + 1) * rh; r.forEach((t, c) => { const q = t === '?', hot = D.st === 3 && D.hot && (D.hot[1] === -2 ? i >= D.hot[0] && c > 0 : D.hot[0] === i && (D.hot[1] === c || D.hot[1] === -1 && c > 0)); g += `<g data-r="${i}" data-c="${c}"${hot ? ' data-ans="1"' : ''}><rect x="${X(c)}" y="${yy}" width="${cw}" height="${rh - 6}" rx="8" fill="${hot ? CO.b[0] : '#fff'}" stroke="${hot ? CO.b[1] : q ? '#7b8896' : INK}" stroke-width="${hot ? 5 : 3}"${q ? ' stroke-dasharray="9 7"' : ''}/>${tx(t, X(c) + cw / 2, yy + rh / 2 - 3, fit(t, cw - 10, 40), { c: hot ? CO.b[1] : INK })}</g>`; }); });
      if (D.ar && D.ar.x) D.rows.forEach((r, i) => { if (D.ar.at != null ? i !== D.ar.at : i === 0 && D.rows.length > 1) return; const yy = y0 + (i + 1) * rh + rh / 2 + 10, x1 = X(0) + cw + 12, x2 = X(1) - 12; g += `<g data-ar="1">` + W3.arrow(D.ar.back ? x2 : x1, yy, D.ar.back ? x1 : x2, yy, { head: 16, w: 5, cls: 'cv-xa' }) + tx(D.ar.x, (x1 + x2) / 2, yy - 26, fit(D.ar.x, ax - 14, 30)) + '</g>'; });
      const S = D.side || (D.ar && D.ar.l ? null : null); if (S) { const ya = y0 + (S.a + 1) * rh + rh / 2 - 3, yb = y0 + (S.b + 1) * rh + rh / 2 - 3, arr = (x, dir, t, k) => t ? `<g data-side="${k}"><path d="M${x} ${ya} C${x + dir * 44} ${ya} ${x + dir * 44} ${yb} ${x + dir * 6} ${yb}" fill="none" stroke="#5b6b7c" stroke-width="5"/><path d="M${x + dir * 2} ${yb} l${dir * 16} -10 v20 z" fill="#5b6b7c"/><g><rect x="${x + dir * 50 - 40}" y="${(ya + yb) / 2 - 20}" width="80" height="40" rx="8" fill="#fff" stroke="#5b6b7c" stroke-width="3"/>${tx(t, x + dir * 50, (ya + yb) / 2, 27)}</g></g>` : ''; g += arr(sd - 2, -1, S.l, 'l') + arr(DW - sd + 2, 1, S.r, 'r'); }
      H = y0 + (D.rows.length + 1) * rh + 6; if (H < 220) { H = 220; }
    } else if (D.t === 'bars') {
      const n = D.rows.length, rh = n <= 2 ? 118 : n === 3 ? 96 : 76, bh = n <= 2 ? 52 : n === 3 ? 40 : 30, fs = n <= 3 ? 32 : 27, x0 = D.num ? 66 : 14, bw = DW - x0 - 16, mx = Math.max(...D.rows.map(r => r.v), 1), C3 = ['o', 'g', 'p', 'y', 'w'];
      D.rows.forEach((r, i) => { const yy = 6 + i * rh, win = D.win && D.win.includes(r.id), c = C3[r.id % 5], t = (r.who ? r.who + ': ' : '') + r.w;
        g += `<g data-row="${r.id}">`; if (D.num) g += `<circle cx="32" cy="${yy + rh / 2 - 4}" r="22" fill="${CO.b[0]}" stroke="${CO.b[1]}" stroke-width="4"/>${tx(String(i + 1), 32, yy + rh / 2 - 4, 28, { c: CO.b[1] })}`;
        if (r.v) g += tx(t, x0, yy + fs * 0.62, fit(t, bw, fs), { a: 'start', c: win && !D.num ? CO.b[1] : INK, d: ` data-lab="${r.id}"` });
        else { const f = fit(t, bw - 40, n <= 3 ? 42 : 34), ph = Math.min(rh - 12, 74), w = t.length * f * 0.56 + 44; g += bx(300 - w / 2, yy + 2, w, ph, win && !D.num ? 'b' : r.w.includes('=') ? 'g' : 'y') + tx(t, 300, yy + 2 + ph / 2, f, { d: ` data-lab="${r.id}"` }); }
        g += r.v ? `<rect data-vb="${r.id}" x="${x0}" y="${yy + fs * 1.25}" width="${Math.max(5, r.v / mx * bw).toFixed(1)}" height="${bh}" rx="4" fill="${CO[c][0]}" stroke="${win && !D.num ? CO.b[1] : CO[c][1]}" stroke-width="${win && !D.num ? 7 : 4}"/>` : ''; g += '</g>'; });
      H = 6 + n * rh; if (D.tag) { g += pill(D.tag, 300, H + 26, 'b', ' data-ans="1"'); H += 58; } else if (D.sign) { const L = D.rows.map(r => r.w.split(' = ')[0]).join(` ${D.sign} `); g += pill(L, 300, H + 26, 'b', ' data-ans="1"'); H += 58; }
    } else if (D.t === 'join') {
      const x0 = 14, bw = 572, k = bw / D.tot, C3 = ['o', 'g', 'p'], same = D.parts.length > 3 ? [...new Set(D.parts.map(p => p.w))] : null;   // many parts: the same size has the same color
      if (D.whole) {
        g += `<g data-whole="1">${bx(x0, 14, bw, 84, 'o')}${tx(D.whole, 300, 56, 40)}</g>`;
        if (D.parts.length) { let x = x0 + D.rv * k; g += `<g data-rest="1"><rect x="${x0}" y="126" width="${(D.rv * k).toFixed(1)}" height="84" rx="8" fill="${D.ans ? CO.b[0] : '#fff'}" stroke="${D.ans ? CO.b[1] : '#7b8896'}" stroke-width="5"${D.ans ? '' : ' stroke-dasharray="10 8"'}/>${tx(D.rest, x0 + D.rv * k / 2, 168, fit(D.rest, D.rv * k - 8, 38), { c: D.ans ? CO.b[1] : INK })}</g>`;
          D.parts.forEach((p, i) => { const w = p.v * k; g += `<g data-cut="${i}">${bx(x, 126, w, 84, i ? 'p' : 'g')}${w > 60 ? tx(p.w, x + w / 2, 168, fit(p.w, w - 8, 34)) : ''}${w > 60 ? '' : tx('− ' + p.w, Math.min(x + w / 2, 580 - p.w.length * 9), 238 + (i ? 30 : 0), 27)}</g>`; x += w; }); }
        H = D.parts.length > 1 ? 292 : 262;
      } else { let x = x0; D.parts.forEach((p, i) => { const w = p.v * k; g += `<g data-pt="${i}">${bx(x, 30, w, 96, D.hot ? 'b' : C3[D.eq ? i % 2 : same ? same.indexOf(p.w) % 3 : i])}${w > 66 || D.eq ? tx(D.eq && w < 100 ? p.w.replace(/ \D+$/, '') : p.w, x + w / 2, 78, fit(D.eq && w < 100 ? p.w.replace(/ \D+$/, '') : p.w, w - 8, 38)) : tx(p.w, Math.max(60, Math.min(540, x + w / 2)), 14, 26)}</g>`; x += w; });
        g += `<path data-br="1" d="M${x0} 142 v18 h${bw} v-18" fill="none" stroke="${INK}" stroke-width="5"/>` + pill(D.lab, 300, 200, D.ans ? 'b' : 'w', D.ans ? ' data-ans="1"' : '', 38); H = 240; }
    } else if (D.t === 'ref') {   // a row for each size: its name, a thing we know, does it fit; the thing we ask about slides to its row
      const n = D.rows.length, y0 = D.top ? 78 : 6, h = Math.min(92, (D.top ? 330 : 400) / n), lw = Math.min(210, Math.max(110, ...D.rows.map(r => r.l.length * 19 + 34)));
      if (D.top) { const w = D.top.length * 20 + 56; g += `<g data-thing="1">${bx(300 - w / 2, 6, w, 58, 'y')}${tx(D.top, 300, 35, 36)}</g>`; }
      D.rows.forEach((r, i) => { const yy = y0 + i * h, bad = D.tag && D.tag[i], win = D.win === i, ch = D.put && D.put[i], xr = lw + 24;
        g += `<g data-row="${i}"><rect x="6" y="${yy}" width="588" height="${h - 8}" rx="10" fill="${win ? CO.b[0] : '#fff'}" stroke="${win ? CO.b[1] : '#7b8896'}" stroke-width="${win ? 6 : 3}"/>${bx(6, yy, lw, h - 8, win ? 'b' : 'o')}${tx(r.l, 6 + lw / 2, yy + (h - 8) / 2, fit(r.l, lw - 14, 34))}</g>`;
        if (!D.off) { const rm = bad ? 150 : 0, w1 = 588 - xr - rm - (ch && ch.length ? 190 : 0); g += `<g data-like="${i}">${tx(r.like, xr, yy + (h - 8) / 2, fit(r.like, w1, 28), { a: 'start' })}</g>`; }
        if (bad) g += `<g data-tag="${i}">${tx(D.tag[i], 584, yy + (h - 8) / 2, fit(D.tag[i], 138, 27), { a: 'end', c: '#b3261e' })}<path d="M16 ${yy + (h - 8) / 2} h${lw - 20}" stroke="#b3261e" stroke-width="5"/></g>`;
        if (win) g += `<g data-ans="1"><path d="M544 ${yy + (h - 8) / 2} l12 13 l24 -28" fill="none" stroke="${CO.b[1]}" stroke-width="8"/></g>`;
        if (ch) ch.forEach((t, j) => { const cw = 180, hh = (h - 14) / ch.length, y1 = yy + 3 + j * hh; g += `<g data-put="${t}">${bx(410, y1, cw, hh - 2, t === D.last ? 'b' : 'y')}${tx(t, 410 + cw / 2, y1 + hh / 2 - 1, fit(t, cw - 12, Math.min(28, hh * 0.7)))}</g>`; }); });
      H = y0 + n * h;
    } else if (D.t === 'tf') {
      const n = D.cards.length, h = n > 3 ? 76 : 92; D.cards.forEach((c, i) => { const yy = 6 + i * (h + 8), now = i === D.at;
        g += `<g data-card="${i}"><rect x="6" y="${yy}" width="588" height="${h}" rx="10" fill="${now ? '#fffbea' : '#fff'}" stroke="${now ? CO.y[1] : '#7b8896'}" stroke-width="${now ? 6 : 3}"/>${tx(c.txt, 22, yy + (c.work ? h * 0.32 : h / 2), fit(c.txt, c.w ? 440 : 560, 34), { a: 'start' })}${c.work ? tx(c.work, 22, yy + h * 0.74, fit(c.work, c.w ? 440 : 560, 27), { a: 'start', c: '#176b3b', d: ` data-wk="${i}"` }) : ''}${c.w ? tx(c.w, 578, yy + h / 2, 36, { a: 'end', c: CO.b[1], d: ` data-tf="${i}"` }) : ''}</g>`; });
      H = 6 + n * (h + 8);
    }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${H.toFixed(0)}" xmlns="${NS}" role="img" aria-label="Convert units">${g}</svg>`; size(ctx, DW, H);
  }
  // what moves in a step: blocks come one by one, each is traded, bars grow, a row slides to its place
  function moveDm(D) {
    return (q, svg) => {
      const A = s => [...svg.querySelectorAll(s)], one = s => svg.querySelector(s);
      if (D.t === 'cut') { if (D.st === 1) q.grow(A('[data-top]')); else if (D.st === 2) q.appear(A('[data-part]'), { gap: Math.min(420, 3600 / D.k) }).fade(A('svg > text')); else q.light(A('[data-top] rect')).fade(A('[data-ans]')); }
      else if (D.t === 'blk') {
        const go = D.up ? A('[data-g]') : A('[data-o]');
        if (D.st === 1) D.up ? q.fade(A('[data-cap]')).appear(A('[data-o]'), { gap: 260 }) : q.fade(A('[data-cap]')).grow(A('[data-bar]'), { ms: 900 });
        else if (D.st === 2) { const ns = A('[data-n]'); if (D.cap) q.wait(150); go.forEach(e => { const i = e.dataset.g || e.dataset.o; q.grow(e, { from: D.up ? 'top' : 'bottom', ms: 420 }); const n = ns.find(z => z.dataset.n === i); if (n) q.fade(n, { ms: 220 }); }); if (!D.up && D.rem) q.light(A(`[data-g="${A('[data-g]').length - 1}"] rect`)); if (A('[data-ans]').length) q.fade(A('[data-ans]')); }
        else { q.light(A('[data-g] rect')); q.fade(A('[data-ans]')); if (D.tag) q.fade(A('[data-tag]')); }
      } else if (D.t === 'tab') {
        const last = D.rows.length - 1;
        if (D.st === 0) q.appear(A('[data-r]')); else if (D.st === 1) { q.appear(A(D.side || D.ar || D.rows.length < 3 ? `[data-r="${last}"]` : '[data-r]:not([data-r="0"])'), { gap: 250 }); if (D.side) q.fade(A('[data-side]')); }
        else if (D.st === 2) q.fade(A('[data-ar], [data-side]'), { ms: 600 }); else { if (D.side && D.hot && D.hot[1] !== -2) q.fade(A(`[data-side="${D.hot[1] === 0 ? 'l' : 'r'}"]`), { ms: 600 }); else if (D.ar) q.fade(A('[data-ar]')); const h = A('[data-ans]'); h.forEach(e => q.move(e, D.hot && D.hot[1] === 0 ? { dx: 120, ms: 600 } : { dx: -120, ms: 600 })); }
      } else if (D.t === 'bars') {
        if (D.was) { const n = D.rows.length, rh = n <= 2 ? 118 : n === 3 ? 96 : 76; D.rows.forEach((r, i) => q.to(one(`[data-row="${r.id}"]`), [{ transform: `translate(0px,${(D.was.indexOf(r.id) - i) * rh}px)` }, { transform: 'translate(0px,0px)' }], { ms: 1100, with: i > 0 })); }
        else if (D.win) { q.light(D.win.map(i => one(`[data-vb="${i}"]`) || one(`[data-row="${i}"] rect`))); if (D.base != null && one('[data-vb="0"]')) q.light(one('[data-vb="0"]'), { with: true }); q.fade(A('[data-ans]')); }
        else if (D.chg) D.chg.forEach(i => { const e = one(`[data-lab="${i}"]`); q.swap(e, e.textContent.split(' = ')[0]).wait(300); });
        else if (D.from) q.grow(A('[data-vb]').filter(e => +e.dataset.vb >= D.from), { gap: 450, ms: 800 });
        else if (D.rows.some(r => r.v)) q.grow(A('[data-vb]'), { gap: 450, ms: 800 }); else q.appear(A('[data-row]'), { gap: 300 });
      } else if (D.t === 'join') {
        if (D.ans || D.hot) q.light(A(D.whole ? '[data-rest] rect' : '[data-pt] rect')).fade(A('[data-ans]')); else if (D.whole) D.parts.length ? q.move(A('[data-cut]'), { dy: -112, gap: 500 }).fade(A('[data-rest]')) : q.grow(A('[data-whole]'), { ms: 800 });
        else { q.grow(A('[data-pt]'), { gap: D.eq ? 300 : 600 }).draw(A('[data-br]')); }
      } else if (D.t === 'ref') {
        if (D.put) q.move(one(`[data-put="${D.last}"]`), { dy: -120, ms: 900 }); else if (D.st === 1) q.move(A('[data-thing]'), { dy: -40, ms: 500 }).appear(A('[data-row]'), { gap: 250 });
        else if (D.st === 2) q.appear(A('[data-like]'), { gap: 550 }); else if (D.st === 3) A('[data-tag]').forEach(e => q.fade(e, { ms: 450 }).wait(150)); else { q.light(one(`[data-row="${D.win}"] rect`)).fade(A('[data-ans]')); }
      } else if (D.t === 'tf') { if (D.at < 0) q.appear(A('[data-card]')); else q.fade(one(`[data-wk="${D.at}"]`), { ms: 600 }).fade(one(`[data-tf="${D.at}"]`)); }
      return q;
    };
  }
  /* ---------------- job (Tim, 22 Dec: every removed table works its problem). A set-up may say what Convert does here:
     job: { t: 'measure', u: ['cm', 'mm'] | ['m', 'cm'] | ['min', 's'], v (in the small unit), from, want: 'both' | 'small' | 'big', th, tall, claim, draw, cut, L: [[name, v]...] }
          a length cut into big units, each worth 10, 100 or 60 small units, then the small units that are left
        | { t: 'frac', L: [[n, d] | [w, n, d]...], ask: 'cmp' | 'up' | 'down', who }   the same parts first (thirds to sixths), then compare
        | { t: 'kinds', L, ask: 'all' | 'L' | 'M' | 'metric' | 'imperial' }           units that change into each other are one kind
        | { t: 'bars', rows: [[words, value, change]...], say, win, res }              times or lengths in one unit, drawn to size
        | { t: 'parts' }, { t: 'cards' }, { t: 'scale' }                               see each one below
     q: the problem in plain words, for the plans above when the slide's words run together. */
  const ST = (n, d, w) => (w ? `${w} ` : "") + TK.util.fracHTML(n, d);
  function jobOf(j, I) {
    const [y, o, g, a] = [SM.y, SM.o, SM.g, SM.a].map(f => t => String(t).length > 12 && String(t).includes(', ') ? String(t).split(', ').map(f).join(', ') : f(t));   // a long list is one pill for each thing, so it can wrap
    const Q = SM.lower(I.text), A = SM.lower(I.answer), all = SM.lower([I.answer].concat(I.how, [I.tp]).join(' ; ')).replace(/(\d),(?=\d{3})/g, '$1'), EN = SM.end, has = v => !I.answer || (typeof v === 'number' ? TK.numsIn(all).some(z => Math.abs(z - v) < 1e-6) : all.replace(/(\d),(?=\d{3})/g, "$1").includes(SM.lower(v).replace(/(\d),(?=\d{3})/g, "$1")));
    const vd = ok => /yes ?no|yes or no/.test(Q) || /^\s*(yes|no)\b/.test(A) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False', okA = ok => { const m = /\b(true|false|yes|no)\b/.exec(all); return !m || /true|yes/.test(m[1]) === ok; }, op2 = (l, r) => d => `${EQT(l)}${TK.EQ.op(':')}${TK.EQ.a(r, d)}`;
    const W = { measure, frac, kinds, bars, parts, cards, scale }; return W[j.t] ? W[j.t]() : null;
    function measure() {
      const [B, S] = j.u || ['cm', 'mm'], K = B === 'cm' ? 10 : B === 'm' ? 100 : 60, sk = K === 10 ? 1 : 10, nB = n => B === 'min' ? `${n} minute${n === 1 ? '' : 's'}` : `${n} ${B}`, nS = n => S === 's' ? `${n} seconds` : `${n} ${S}`, th = j.th || 'line', hw = j.tall ? 'tall' : 'long', bn = { cm: 'centimeter', m: 'meter', min: 'minute' }[B];
      const base = x => Object.assign({ t: 'ln', K, sk, B, S }, x), both = v => { const w = Math.floor(v / K), r = v % K; return !r ? nB(w) : !w ? nS(r) : `${nB(w)} and ${nS(r)}`; };
      if (j.L) { const mx = Math.max(...j.L.map(z => z[1])), R = k => j.L.map((z, i) => ({ n: z[0], v: z[1], st: i < k ? 2 : 0 })), D = (k, x) => base(Object.assign({ mx, rows: R(k), one: B }, x)), wt = v => j.want === 'small' ? nS(v) : both(v); if (!j.L.every(z => has(j.want === 'small' ? z[1] : z[1] % K || z[1] / K))) return null;
        const S1 = [{ say: `1 ${B} = ${y(nS(K))}. ${j.draw ? 'Know how long each side is.' : 'Measure each one from its start.'}`, D: D(0, { mv: 'bar' }) }].concat(j.L.map((z, i) => { const w = Math.floor(z[1] / K), r = z[1] % K; return { say: `${z[0]}: ${w ? `cut off ${o(nB(w))}. ` : ''}${r ? (w ? `Then ${g(nS(r))} more. ` : `It is shorter than 1 ${B}. Count the ${S}. `) : ''}${j.want === 'small' && w && r ? `${w * K} + ${r} = ${a(nS(z[1]))}.` : `${z[0]} is ${a(wt(z[1]))}.`}`, D: D(i + 1, { at: i, mv: 'cut' }) }; }));
        S1[S1.length - 1].say += j.draw ? EN('Opposite sides of a rectangle are equal, so draw each length 2 times.', `<b>${wt(j.L[0][1])}</b> and <b>${wt(j.L[1][1])}</b>.`) : EN(`First the big unit. Then the small unit.`, j.L.map(z => `${z[0]}: <b>${wt(z[1])}</b>`).join('. ') + '.'); return { kind: 'measure', eq: () => EQT(j.L.map(z => z[0]).join(' and ')), steps: S1 }; }
      const v = j.v, w = Math.floor(v / K), r = v % K, f = j.from || 0, want = j.want || 'both', ans = want === 'small' ? nS(v) : want === 'big' ? nB(w) : both(v), D = (st, x) => base(Object.assign({ mx: v + f, from: f, rows: [{ n: '', v, st, th }], one: want === 'big' ? 1 : 0 }, x)); if (want === 'small' ? !has(v) && !(j.draw && has(v / K)) : !has(w) || want === 'both' && !has(r) && !has(v)) return null;
      let ver = ''; if (j.claim != null) { if (!okA(false)) return null; ver = /yes ?no|true ?false/.test(Q) || /^\s*(yes|no|true|false)\b/.test(A) ? ` It is not ${j.claimW || nS(j.claim)}. The answer is ${a(vd(false))}.` : ` It is not ${j.claimW || nS(j.claim)}.`; }
      const eq = d => j.draw ? `${EQT('Draw')}${TK.EQ.g(j.dw || ans)}` : /answer is/.test(ver) ? `${EQT(`${j.claimW || nS(j.claim)}?`)}${TK.EQ.a(vd(false), d)}` : `${EQT(cap1(th))}${TK.EQ.op('=')}${TK.EQ.a(ans, d)}`;
      if (j.cut) { const c = j.cut, n = v - c, w2 = Math.floor(n / K), r2 = n % K; if (!has(w2) || !has(r2)) return null; const D2 = (x) => base(Object.assign({ mx: v, from: 0, rows: [{ n: '', v: n, st: 2, th: j.th2, gone: c }], one: 0 }, x)); return { kind: 'measure', eq: d => `${EQT(cap1(j.th2))}${TK.EQ.op('=')}${TK.EQ.a(both(n), d)}`, steps: [{ say: `${cap1(th)} is ${y(both(v))}. 1 ${B} = ${nS(K)}.`, D: D(2, { mv: 'bar' }) }, { say: `${w} × ${K} = ${w * K}. ${w * K} + ${r} = ${o(nS(v))}.`, D: D(2, { ans: nS(v), mv: 'ans' }) }, { say: `Take off ${g(nS(c))}. ${v} − ${c} = ${g(nS(n))}.`, D: D2({ mv: 'gone' }) }, { say: `Cut ${n} into ${K}s: ${nB(w2)} and ${nS(r2)}. ${cap1(j.th2)} is ${a(both(n))}.` + EN('We changed to the same unit first.', `<b>${n} ${S}</b> is <b>${both(n)}</b>.`), D: D2({ ans: `${nS(n)} = ${both(n)}`, mv: 'ans' }) }] }; }
      const S1 = [];
      if (j.draw) S1.push({ say: `We want a line ${y(j.dw || ans)} long. 1 ${B} = ${nS(K)}.`, D: D(0, { ghost: 1, mv: 'bar' }) }); else S1.push({ say: f ? `The ${th} does not start at 0. It starts at ${y(j.fw || (want === 'big' ? String(f / K) : nS(f)))}. We cut only the ${th}.` : j.tall ? `This bar is as tall as the ${th}. 1 ${B} = ${y(nS(K))}.` : B === 'min' ? `This bar is the time. 1 minute = ${y('60 seconds')}.` : `Look at the ${th}. 1 ${B} = ${y(nS(K))}.`, D: D(0, { mv: 'bar' }) });
      if (w) S1.push({ say: want === 'small' ? `Cut it into ${B}. Each one is ${K} ${S}. Count: ${o(upto(K, w))}.` : B === 'min' ? `The first part is the minutes: ${o(nB(w))}.` : w === 1 ? `Cut off 1 ${bn}. ${o(nB(1))} fits.` : `Cut it into ${bn}s. Count: ${o(upto(1, w))}. ${nB(w)} fit.`, D: D(1, { ghost: j.draw, mv: 'big' }) });
      if (r) S1.push({ say: sk === 10 ? `Look at what is left. Count in 10s: ${g(upto(10, r / 10))}. That is ${g(nS(r))}.` : `Look at what is left. Count the small parts: ${g(nS(r))}.`, D: D(2, { ghost: j.draw, mv: 'small' }) });
      const why = f ? 'We count from the start to the end, not from 0.' : want === 'small' ? `Each ${B} is ${K} ${S}.` : r ? `The part that is left is less than 1 ${bn}.` : `No ${S} are left, so it is exact.`;
      S1.push({ say: `${j.draw ? `${want === 'small' && !r ? `${v} ${S} = ${nB(w)}. ` : ''}Draw a line as long as these parts. It is ${a(j.dw || ans)}.` : want === 'small' ? `${r && w ? `${w * K} + ${r} = ${a(String(v))}. ` : w > 1 ? `${w} × ${K} = ${a(String(v))}. ` : ''}The ${th} is ${a(ans)} ${hw}.` : `The ${th} is ${a(ans)}${B === 'min' ? '' : ' ' + hw}.${want === 'both' && r && w && B !== 'min' && !ver ? ` That is ${v} ${S}.` : ''}`}${ver}` + EN(why, `The ${th} is <b>${j.dw || ans}</b>.`), D: D(r ? 2 : 1, { ans: j.dw || ans, mv: j.draw ? 'draw' : 'ans' }) });
      return { kind: j.draw ? 'draw' : 'measure', eq, steps: S1 };
    }
    function frac() {
      const PN = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['fourth', 'fourths'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 7: ['seventh', 'sevenths'], 8: ['eighth', 'eighths'], 10: ['tenth', 'tenths'], 12: ['twelfth', 'twelfths'], 14: ['fourteenth', 'fourteenths'] }, X = j.L.map((z, i) => { const [w, n, d] = z.length > 2 ? z : [0, z[0], z[1]]; return { i, w, n, d, t: `${w ? w + ' ' : ''}${n}/${d}`, h: ST(n, d, w) }; }), sameW = X.length === 2 && X[0].w && X[0].w === X[1].w, M = Math.max(...X.map(x => x.d)); if (X.some(x => M % x.d)) return null;
      X.forEach(x => { x.k = M / x.d; x.m = (sameW ? x.n : x.w * x.d + x.n) * x.k; x.p = sameW ? `${x.n}/${x.d}` : x.t; }); const c = X.find(x => x.k > 1), nm = (n, d) => `${n} ${PN[d][n === 1 ? 0 : 1]}`, tab = (rows, st, side) => ({ t: 'tab', h: [cap1(PN[c.d][1]), cap1(PN[M][1])], rows, st, side, hot: st === 3 ? [1, 1] : null }), nc = (sameW ? 0 : c.w * c.d) + c.n, S = [];
      const row = (x, v) => ({ id: x.i, who: j.who ? j.who[x.i] : '', w: x.k > 1 || x.w && !sameW ? `${x.p} = ${x.m}/${M}` : x.p, v: v ? x.m : 0 }), op = (p, q) => p.m > q.m ? '>' : p.m < q.m ? '<' : '=';
      if (sameW) S.push({ say: `Both have ${y(`${X[0].w} wholes`)}. So we compare only the parts: ${X.map(x => ST(x.n, x.d)).join(' and ')}.`, D: { t: 'tf', cards: X.map(x => ({ txt: `${x.t}: ${x.w} wholes and ${x.n}/${x.d}` })), at: -1 } });
      S.push({ say: `The parts must be the same size. Cut 1 ${PN[c.d][0]} into ${M / c.d}. 1 ${PN[c.d][0]} = ${g(nm(c.k, M))}.`, D: tab([['1', String(c.k)]], 0) }, { say: `${c.w && !sameW ? `${c.h} is ${nm(nc, c.d)}. ` : ''}Do ${o(nm(nc, c.d))}: ${nc} × ${c.k} = ${g(String(c.m))}. So ${ST(nc, c.d)} = ${ST(c.m, M)}.`, D: tab([['1', String(c.k)], [String(nc), String(c.m)]], 3, { a: 0, b: 1, l: `× ${nc}`, r: `× ${nc}` }) });
      if (j.ask === 'cmp') { const [p, q] = X, z = op(p, q), sg = (I.answer.match(/[<>=]/g) || []); if (sg.length && z !== '=' && !sg.includes(z)) return null; S.push({ say: `Now both are ${PN[M][1]}. Compare ${p.m} and ${q.m}: ${p.m} ${z} ${q.m}. ${j.who ? `${a(`${j.who[z === '>' ? 0 : 1]}'s`)} is longer. They are not the same.` : `So ${`<span class="dm-a">${p.h} ${z} ${q.h}</span>`}.`}` + EN('The parts are the same size, so we compare how many.', j.who ? `${cap1(PN[p.d][1])} are bigger than ${PN[q.d][1]}.` : `<b>${p.m}</b> ${PN[M][1]} is ${z === '>' ? 'more' : z === '<' ? 'less' : 'the same'}${z === '=' ? ' as' : ' than'} <b>${q.m}</b> ${PN[M][1]}.`), D: { t: 'bars', rows: X.map(x => row(x, 1)), win: z === '=' ? [0, 1] : [z === '>' ? 0 : 1] } }); return { kind: 'fractions', eq: d => `${TK.EQ.g(p.t)}${TK.EQ.a(z, d)}${TK.EQ.g(q.t)}`, steps: S }; }
      if (j.ask === 'pair') { const P2 = j.L2.map(([n, d]) => ({ n, d })), m2 = Math.max(P2[0].d, P2[1].d), v = P2.map(x => x.n * m2 / x.d), z1 = op(X[0], X[1]), z2 = v[0] > v[1] ? '>' : v[0] < v[1] ? '<' : '=', C = [{ txt: `${X[0].t} ${z1} ${X[1].t}`, work: `${X[0].m}/${M} ${z1} ${X[1].m}/${M}` }, { txt: `${P2[0].n}/${P2[0].d} ${z2} ${P2[1].n}/${P2[1].d}`, work: `${v[0]}/${m2} ${z2} ${v[1]}/${m2}` }]; S.push({ say: `Compare: ${X[0].m} ${z1} ${X[1].m}. So <span class="dm-a">${X[0].h} ${z1} ${X[1].h}</span>.`, D: { t: 'tf', cards: [C[0], { txt: C[1].txt.replace(z2, '?') }], at: 0 } }, { say: `Do the same with ${PN[m2][1]}: ${ST(P2[1].n, P2[1].d)} = ${ST(v[1], m2)}. So <span class="dm-a">${ST(P2[0].n, P2[0].d)} ${z2} ${ST(P2[1].n, P2[1].d)}</span>.` + EN('The parts are the same size, so we compare how many.', 'Same <b>parts</b> first. Then <b>compare</b>.'), D: { t: 'tf', cards: C, at: 1 } }); return { kind: 'fractions', eq: d => `${EQT('Signs')}${TK.EQ.op(':')}${TK.EQ.a(`${z1} , ${z2}`, d)}`, steps: S }; }
      const dn = j.ask === 'down', R = X.slice().sort((p, q) => dn ? q.m - p.m : p.m - q.m); S.push({ say: `Change every one to ${PN[M][1]}: ${X.map(x => `${x.t} = ${x.m}/${M}`).join(', ')}.`, D: { t: 'bars', rows: X.map(x => row(x, 1)) } }, { say: `Now order the ${PN[M][1]}: ${R.map(x => x.m).join(', ')}. So ${a(R.map(x => x.t).join(', '))}.` + EN('The parts are the same size, so we compare how many.', `${dn ? 'Greatest' : 'Smallest'}: <b>${R[0].t}</b>. ${dn ? 'Smallest' : 'Greatest'}: <b>${R[3 < R.length ? 3 : R.length - 1].t}</b>.`), D: { t: 'bars', rows: R.map(x => row(x, 1)), win: R.map(x => x.i), num: 1, was: X.map(x => x.i) } });
      return { kind: 'fractions', eq: d => `${EQT('In order')}${TK.EQ.op(':')}${TK.EQ.a(R.map(x => x.t).join(', '), d)}`, steps: S };
    }
    function kinds() {
      const U = j.L.map(t => ({ t, u: WU[SM.lower(t)] })), imp = /^C/, L = [], add = (h, fs, facts, why) => { const M = U.filter(x => fs.includes(x.u.fam)); if (M.length) L.push({ txt: `${h}: ${M.map(x => x.t).join(', ')}`, work: facts, M, h, why }); };
      if (/metric|(?:imperial|customary)/.test(j.ask)) { const mt = U.filter(x => !imp.test(x.u.fam)).map(x => x.t), im = U.filter(x => imp.test(x.u.fam)).map(x => x.t); add('Metric', ['L', 'M', 'V'], mt.includes('centimeter') ? '1 meter = 100 centimeters' : '1 kilometer = 1,000 meters', 'They change by 10, 100 or 1,000.'); add('Customary', ['CL', 'CW', 'CV'], '1 foot = 12 inches. 1 pound = 16 ounces', 'They change by numbers like 12 and 16.'); const win = j.ask === 'metric' ? mt : im; if (!win.every(t => has(t)) || !mt.length || !im.length) return null; if (j.ask === 'metric') L.reverse(); }
      else { add('Length', ['L'], '1 km = 1,000 m. 1 m = 100 cm. 1 cm = 10 mm', 'They tell how long.'); add('Mass', ['M'], (U.some(x => x.t === 't') ? '1 t = 1,000 kg. ' : '') + '1 kg = 1,000 g', 'They tell how heavy.'); add('Capacity', ['V'], '1 L = 1,000 mL', 'They tell how much it holds.'); if (j.ask !== 'all') { const k = L.findIndex(x => x.M[0].u.fam === j.ask); if (k < 0 || !L[k].M.every(x => has(x.t))) return null; L.push(L.splice(k, 1)[0]); } }
      const D = k => ({ t: 'tf', cards: L.map((x, i) => i <= k ? { txt: x.txt, work: x.work } : { txt: `${x.h}: ?` }), at: k }), last = L[L.length - 1], res = j.ask === 'all' ? '' : last.M.map(x => x.t).join(', ');
      const S = [{ say: `Find units that change into each other. They are the same kind.`, D: D(-1) }].concat(L.map((x, i) => ({ say: `${[o, g, a][i % 3](x.M.map(z => z.t).join(', '))}: ${x.why}${i === L.length - 1 && res ? ` Circle ${a(res)}.` : ''}`, D: D(i) }))); S[S.length - 1].say += EN(/metric|(?:imperial|customary)/.test(j.ask) ? 'Metric units are based on 10s.' : 'We can change m to cm, but not m to kg.', res ? `<b>${last.h}</b>: ${res}.` : 'Length, mass and capacity: <b>3 kinds</b>.');
      return { kind: 'kinds', eq: d => res ? `${EQT(last.h)}${TK.EQ.op(':')}${TK.EQ.a(res, d)}` : EQT('Length, mass, capacity'), steps: S };
    }
    function bars() {
      const R = j.rows.map((r, i) => ({ id: i, w: r[0], v: r[1], c: r[2] || r[0] })), srt = j.ask === 'order' ? R.slice().sort((p, q) => p.v - q.v) : null, k = R.findIndex(r => r.v === Math.max(...R.map(z => z.v))), nm = r => r.w.split(':')[0], same = j.ask === 'same' && R.every(r => r.v === R[0].v), res = srt ? srt.map(nm).join(', ') : same ? 'the same' : nm(R[k]), v = (l, q) => l.map(r => ({ id: r.id, w: r.c, v: q ? r.v : 0 })); if (srt ? !srt.every(r => has(nm(r))) : !has(res)) return null;
      return { kind: srt ? 'order' : 'compare', eq: op2(j.eq || (srt ? 'In order' : 'Longer'), res), steps: [{ say: `Read each one: ${R.map((r, i) => [o, g, y][i % 3](r.w)).join(', ')}.`, D: { t: 'bars', rows: R.map(r => ({ id: r.id, w: r.w, v: 0 })) } }, { say: j.say, D: { t: 'bars', rows: v(R), chg: R.filter(r => r.c !== r.w).map(r => r.id) } }, { say: 'Draw a bar for each one, in the same unit.', D: { t: 'bars', rows: v(R, 1) } }, { say: `${srt ? `The shortest time is first: ${a(res)}` : same ? `The bars end at the same place. They are ${a('the same')}` : `${j.art || ''}${a(j.art ? res : cap1(res))} ${j.end || 'is longer'}`}.${j.after || ''}` + EN('With the same unit, we compare the numbers.', srt ? `First: <b>${nm(srt[0])}</b>.` : same ? `<b>${R[0].w}</b> = <b>${R[1].w}</b>.` : `${j.art || ''}<b>${j.art ? res : cap1(res)}</b> ${j.end || 'is longer'}.`), D: { t: 'bars', rows: v(srt || R, 1), win: srt ? srt.map(r => r.id) : same ? [0, 1] : [k], num: srt ? 1 : 0, was: srt ? R.map(r => r.id) : null } }] };
    }
    // the words of a set-up: [o|text] is orange, g green, y yellow, a blue
    function mk(s) { return s.replace(/\[([ogya])\|([^\]]*)\]/g, (m, c, x) => ({ o, g, y, a })[c](x)); }
    function parts() {   // one bar cut into its parts: job { t: 'parts', tot, u, p: [[value, words]...], whole, lab, say: [3 sentences], res, why, echo }
      const n = j.p.length, P = k => j.p.slice(0, k).map(z => ({ v: z[0], w: z[1] })), eq = new Set(j.p.map(z => z[0])).size === 1; if (Math.abs(j.p.reduce((q, z) => q + z[0], 0) - j.tot) > 1e-6 || !has(j.need || j.res)) return null;
      return { kind: 'parts', eq: op2(j.eq || j.whole, j.res), steps: [{ say: mk(j.say[0]), D: { t: 'join', tot: j.tot, whole: j.whole, parts: [] } }, { say: mk(j.say[1]), D: { t: 'join', tot: j.tot, parts: P(n), eq, lab: j.lab || j.whole } }, { say: mk(j.say[2]) + EN(j.why, j.echo), D: Object.assign({ t: 'join', tot: j.tot, parts: P(n), eq }, j.p.some(q => q[1] === j.res) ? { lab: j.lab || j.whole } : { lab: j.res, ans: 1 }) }] };   // the answer is 1 of the parts: the whole bar keeps its own name
    }
    function cards() {   // one card for each choice, worked one by one: job { t: 'cards', c: [[words, work, mark]...], say: [start, one for each card], res, why, echo }
      if (!has(j.need || j.res)) return null; const D = k => ({ t: 'tf', cards: j.c.map((c, i) => i <= k ? { txt: c[0], work: c[1], w: c[2] || '' } : { txt: c[0] }), at: k }), S = j.say.map((x, i) => ({ say: mk(x), D: D(i - 1) })); S[S.length - 1].say += EN(j.why, j.echo);
      return { kind: 'choices', eq: op2(j.eq, j.res), steps: S };
    }
    function scale() {   // two lists with one rule: job { t: 'scale', h: [A, B], rows: [[a, b, words]...], by: '× 2', given (rows we know, or 'all'), u, claim: [row, wrong value], ask: 'factor' }
      const [, op, k0] = /([×÷]) (\d+)/.exec(j.by), k = +k0, u = j.u ? ' ' + j.u : '', R = j.rows, f = v => op === '×' ? v * k : v / k, n = R.length, fa = j.ask === 'factor'; if (!R.every(r => f(r[0]) === r[1])) return null; const W = v => F(v) + (j.u ? u : ''), uw = r => r[3] ? ' ' + r[3] : u;
      const T = (kn, x) => Object.assign({ t: 'tab', h: j.h, rows: R.map((r, i) => [F(r[0]) + uw(r), fa || i < kn ? F(r[1]) + uw(r) : '?']), st: 1 }, x), S = [], G0 = j.given || 0, rv = op === '×' ? '÷' : '×'; if (fa ? !has(k) : !R.slice(G0).every(r => has(r[1]))) return null;
      if (fa) { S.push({ say: `Put the matching sides in one row. ${j.h[0]}: ${o(R.map(r => W(r[0])).join(' and '))}. ${j.h[1]}: ${g(R.map(r => W(r[1])).join(' and '))}.`, D: T(n) }, { say: `${F(R[0][0])} times what is ${F(R[0][1])}? ${F(R[0][1])} ÷ ${F(R[0][0])} = ${y(k0)}.`, D: T(n, { ar: { x: j.by, at: 0 }, st: 2 }) }, { say: `Check the other row: ${F(R[1][0])} × ${k} = ${F(R[1][1])}. Yes. The scale factor is ${a(k0)}.` + EN('Every side is multiplied by the same number.', `The scale factor is <b>${k}</b>.`), D: T(n, { ar: { x: j.by, at: 1 }, hot: null, st: 2 }) }); return { kind: 'scale', eq: op2('Scale factor', k0), steps: S }; }
      S.push({ say: G0 ? `Look at the row we know: ${o(F(R[0][0]) + uw(R[0]))} and ${g(F(R[0][1]) + uw(R[0]))}. ${F(R[0][0])} ${op} ${k} = ${F(R[0][1])}, so the rule is ${y(j.by)}.` : `Every side uses the same rule: ${y(j.by)}.`, D: T(G0, G0 ? { ar: { x: j.by, at: 0 }, st: 2 } : { st: 0 }) });
      R.forEach((r, i) => { if (i >= G0) S.push({ say: `${r[2] ? (r[2].length > 1 ? cap1(r[2]) : r[2]) + ': ' : ''}${F(r[0])} ${op} ${k} = ${a(F(r[1]) + uw(r))}.`, D: T(i + 1, { ar: { x: j.by, at: i }, hot: [i, 1], st: 3 }) }); }); let e = R.slice(G0).map(r => F(r[1]) + uw(r)).join(' and ');
      if (j.claim) { const [i, v, w] = j.claim; if (R[i][1] === v || !okA(false)) return null; e = 'False'; S.push({ say: `${mk(w)} So it is ${a('False')}.` + EN('Every amount must use the same rule.', `<b>${F(R[i][1])}${uw(R[i])}</b>, not ${F(v)}${uw(R[i])}.`), D: T(n, { hot: [i, 1], st: 3 }) }); } else S[S.length - 1].say += EN('Every one uses the same rule.', `The rule is <b>${j.by}</b>.`);
      return { kind: 'scale', eq: op2(j.eq || j.h[1], e), steps: S };
    }
  }
  // the picture of a measure: the thing on top, then its big units (each worth K), then the small units that are left
  function drawLn(Z) {
    const x0 = 16, p = 568 / Z.mx, n = Z.rows.length, X = v => x0 + v * p, rh = n > 1 ? 128 : 220; let g = '';
    Z.rows.forEach((r, i) => { const y0 = 6 + i * rh, big = n > 1 ? 24 : 58, f = Z.from || 0, w = Math.floor(r.v / Z.K), m = r.v % Z.K, yb = y0 + (n > 1 ? 58 : 84), h = n > 1 ? 50 : 72, at = n < 2 || Z.at === i;
      if (n > 1) g += tx(r.n, x0, y0 + 14, 26, { a: 'start' }); const yt = n > 1 ? y0 + 30 : y0 + 8;
      if (f) g += `<rect x="${x0}" y="${yt}" width="${f * p}" height="${big}" fill="none" stroke="#7b8896" stroke-width="3" stroke-dasharray="8 6"/>${f * p > 70 ? tx('empty', x0 + f * p / 2, yt + big / 2, fit('empty', f * p - 6, 24), { c: '#5b6b7c' }) : ''}`;
      if (!Z.ghost) { const ln = /line|arrow|^$/.test(r.th || ''); g += `<g data-th="${i}">` + (ln ? `<rect x="${X(f).toFixed(1)}" y="${yt + big / 2 - 8}" width="${(r.v * p).toFixed(1)}" height="16" rx="4" fill="${CO.b[1]}"/>` : `<rect x="${X(f).toFixed(1)}" y="${yt}" width="${(r.v * p).toFixed(1)}" height="${big}" rx="10" fill="#e8edf3" stroke="#5f6f80" stroke-width="4"/>${tx(cap1(r.th), X(f) + r.v * p / 2, yt + big / 2, fit(r.th, r.v * p - 14, 32))}`) + '</g>'; }
      if (r.gone) g += `<g data-gone="1"><rect x="${X(r.v).toFixed(1)}" y="${yt}" width="${(r.gone * p).toFixed(1)}" height="${big + 18 + h}" rx="4" fill="#fff" stroke="#b3261e" stroke-width="4" stroke-dasharray="8 6"/>${tx(`− ${r.gone}`, X(r.v) + r.gone * p / 2, yt + big / 2, fit(`− ${r.gone}`, r.gone * p - 6, 27), { c: '#b3261e' })}</g>`;
      if (r.st >= 1) for (let k = 0; k < w; k++) g += `<g data-bg="${at ? 1 : 0}">${bx(X(f + k * Z.K), yb, Z.K * p, h, 'o')}${tx(Z.one === 1 || Z.one === Z.B ? `${k + 1}` : F((k + 1) * Z.K), X(f + (k + 0.5) * Z.K), yb + h / 2, fit('100', Z.K * p - 6, 36))}</g>`;
      if (r.st >= 2 && m) { const x1 = X(f + w * Z.K), ww = m * p, t = `${m} ${Z.S}`; g += `<g data-sm="${at ? 1 : 0}">${bx(x1, yb, ww, h, 'g')}`; for (let q = Z.sk; q < m; q += Z.sk) g += `<line x1="${(x1 + q * p).toFixed(1)}" y1="${yb + h * 0.55}" x2="${(x1 + q * p).toFixed(1)}" y2="${yb + h}" stroke="${CO.g[1]}" stroke-width="2.5"/>`; const fw = t.length * 16; g += ww > fw ? tx(t, x1 + ww / 2, yb + h * 0.3, 26) : x1 + ww + fw + 8 < 596 ? tx(t, x1 + ww + 8, yb + h / 2, 27, { a: 'start', c: '#176b3b' }) : tx(t, Math.min(590, x1 + ww), yb + h + 20, 27, { a: 'end', c: '#176b3b' }); g += '</g>'; }
      if (n < 2 && r.st >= 1 && w) g += `<g data-cp="1">${tx(Z.one === 1 ? `each part is 1 ${Z.B}` : `each part is 1 ${Z.B} = ${Z.K} ${Z.S}`, x0, yb + h + 22, 25, { a: 'start', c: '#5b6b7c' })}</g>`; });
    let H = 6 + n * rh; if (n < 2) { if (Z.ans) g += pill(Z.ans, 300, 236, 'b', ' data-ans="1"', 36); H = 272; } return [g, H];
  }
  function moveLn(Z) { return (q, svg) => { const A = s => [...svg.querySelectorAll(s)]; if (Z.mv === 'bar') q.grow(A('[data-th]'), { ms: 1000, gap: 300 }).fade(A('[data-bg], [data-sm]')); else if (Z.mv === 'big') q.appear(A('[data-bg="1"]'), { gap: 420 }).fade(A('[data-cp]')); else if (Z.mv === 'small') q.grow(A('[data-sm="1"]'), { ms: 900 }); else if (Z.mv === 'cut') { q.appear(A('[data-bg="1"]'), { gap: 380 }); if (A('[data-sm="1"]').length) q.grow(A('[data-sm="1"]'), { ms: 700 }); } else if (Z.mv === 'gone') q.move(A('[data-gone]'), { dy: -46, ms: 800 }); else if (Z.mv === 'draw') q.grow(A('[data-th]'), { ms: 1400 }).fade(A('[data-ans]')); else q.light(A('[data-bg] rect, [data-sm] rect')).fade(A('[data-ans]')); return q; }; }
  /* Try it: tap each block to trade it (3 weeks: 7, 14, 21), cut the long bar, tap the bar or the unit that fits, tap the
     bars in order. A sign is picked; the other steps keep their boxes */
  function tryOf(p, Y) {
    const S = p.steps, bare = x => x.replace(/<[^>]+>/g, ''), first = x => bare(x).split(/(?<=[.:]) /)[0].replace(/:$/, '.');
    return S.map((x, i) => { const B = x.D, A = i && S[i - 1].D, say = window.AwsajCount.ends(x.say); if (!A) return undefined;
      if (B.t === 'blk' && B.st === 2 && A.t === 'blk' && A.st === 1 && !B.done && Number.isInteger(B.k) && B.k > 1 && B.k <= 10) {
        if (B.up) return Y.pick({ ask: `${first(x.say)} Tap each block.`, at: '[data-o]', want: Array.from({ length: B.k }, (_, k) => k), D: on => ({ ...B, st: 2, trs: on }), none: 'Tap a block to trade it.' });
        return Y.step({ ask: `${first(x.say)} Tap + to cut.`, D: v => ({ ...B, st: 2, trs: v }), want: B.k, max: B.k, low: 'There is more to cut.', plusL: 'Cut 1 more', minusL: 'Put it back' }); }
      // which size fits: tapped before the others are crossed out
      const Z = S[S.length - 1].D, ref = B.t === 'ref' && Z.t === 'ref' && Z.win != null && A.t === 'ref' && A.rows.length === B.rows.length && A.rows.length === Z.rows.length && !A.put;
      if (ref && !A.tag && !A.off && (B.tag || B.win != null)) return Y.pick({ ask: `Which one fits? Tap it.`, at: '[data-row]', want: [Z.win], D: A, hint: 'Think of the size of each one.' });
      if (ref && A.tag && B.win != null) return false;
      if (B.t === 'bars' && A.t === 'bars' && B.num && B.rows.length > 1 && A.rows.length === B.rows.length) return Y.pick({ ask: `${((bare(say).match(/(.*?first)/) || [])[1] || 'Put them in order').replace(/^Put them/, 'Tap them')}.`, at: '[data-row]', seq: 1, want: B.rows.map(r => r.id), D: A, hint: 'Look at the bars again.' });
      if (B.t === 'bars' && A.t === 'bars' && B.win && B.win.length && !B.sign && !B.tag && /^Find/.test(bare(say))) { const w = B.win.filter(z => z !== B.base); if (w.length) return Y.pick({ ask: `${bare(say).split(/[:.]/)[0]}. Tap ${w.length > 1 ? 'them' : 'it'}.`, at: '[data-row]', want: w, skip: [B.base], D: A, hint: 'Look for the same length.' }); }
      const sg = say.match(/^([^.<]*?\d[\d,.]*[^.<>=]*?) ([<>=]|&lt;|&gt;) (\d[\d,.]*(?: [A-Za-z]+)?)\. So /); const tf = (say.match(/class="dm-a">(True|False)</) || [])[1]; if (B.t === 'tf') { const w = Y.words({ steps: S.map((z, k) => k === i ? { ...z, say: z.say.replace(/^(Yes|No)[,.] /, '') } : z) }, i); if (w) return w; }
      if (sg && (B.sign || tf)) { const z = sg[2].replace('&lt;', '<').replace('&gt;', '>'); return { ask: `${sg[1]} [[<|=|>:${z}]] ${sg[3]}.${tf ? ` True or false? [[True|False:${tf}]]` : ''}`, hint: 'The open side goes to the bigger number.' }; }
      return undefined; });
  }
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    const s = JSON.parse(ctx.start), c = s.raw || {}, u = w => w === 'in' ? WU.inch : WU[SM.lower(w || '')], A = u(c.from), B = u(c.to); let p = null;
    if (c.from) c.ratio = !A || !B || A.fam !== B.fam && !{ 'CL,L': 1, 'CW,M': 1, 'L,CL': 1, 'M,CW': 1 }[A.fam + ',' + B.fam];
    try { const I0 = SM.info(P); if (s.q) Object.assign(I0, { text: s.q, low: SM.lower(s.q), claim: null, gives: TK.numsIn(s.q) }); p = s.job ? jobOf(s.job, I0) : planOf(s, I0, c); const m = /more than (\d+) days ?less than \1 days/.exec(I0.low), z = m && p && /= <[^>]*>[^<]*?(\d+) days/.exec(p.steps[p.steps.length - 1].say); if (z && +z[1] !== +m[1]) p.steps[p.steps.length - 1].say = p.steps[p.steps.length - 1].say.replace('<span class="dm-whyl"', ` ${z[1]} is ${SM.a(`${+z[1] > +m[1] ? 'more' : 'less'} than ${m[1]}`)}.<span class="dm-whyl"`); } catch (e) { p = null; if (window.__jobErr) window.__jobErr(e); }
    if (p) p.steps = p.steps.filter(Boolean);
    const pl = p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: x.D.t === 'ln' ? moveLn(x.D) : moveDm(x.D) })) }), Y = window.AwsajTry;
    return pl && Y ? Y.on(ctx, pl, p, tryOf(p, Y)) : pl;
  }
  const def = {
    demo,
    key: 'convert', title: 'Convert units', icon: '⇄', place: 'tab', kit: 'Table', headH: 0, winId: 'p-convert',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const title = String((window.LESSON || {}).title || '');
      const guess = /capacity|cup|quart|gallon/i.test(title) ? 'gal-qt' : /weight|pound|ounce/i.test(title) ? 'lb-oz' : /mass|gram/i.test(title) ? 'kg-g' : /time|minute|hour/i.test(title) ? 'h-min' : /metric|meter|centimet/i.test(title) ? 'm-cm' : 'ft-in';
      const pair = CONV().some(c => c[0] === cfg.pair) ? cfg.pair : guess, p = CONV().find(c => c[0] === pair) || CONV()[0];
      const rows = (Array.isArray(cfg.rows) ? cfg.rows : [1, 2, 3, 4]).map(x => num(x)).filter(Number.isFinite).slice(0, ROWS);
      return { pair: cfg.from || cfg.to || cfg.factor ? '' : pair, big: cfg.from || p[1], small: cfg.to || p[2], f: num(cfg.factor) || p[3], rows: rows.length ? rows : [1, 2, 3, 4], rev: cfg.hideF ? {} : { f: true }, raw: cfg.factor ? { from: cfg.from, to: cfg.to, factor: num(cfg.factor), rows: cfg.rows || [] } : undefined, job: cfg.job, q: cfg.q };
    },
    // the numbers are on the picture (the rows, the × factor, the answers on show): no readings under it
    read: () => [],
    shows(ctx) {
      const s = ctx.s, o = s.rows.map(r => W3.nice(num(r)));
      if (ctx.shown('f')) o.push(W3.nice(s.f));
      s.rows.forEach((r, i) => { if (ctx.shown('r' + i)) o.push(W3.nice(out(s, i))); });
      return o;
    },
    // the factor is the problem's answer ("1 yard = ? feet"): its "× 3" is a "?" until shown
    hideAnswer(cfg, A) {
      const p = CONV().find(c => c[0] === cfg.pair), f = num(cfg.factor) || (p ? p[3] : NaN);
      if (Number.isFinite(f) && A.hit(f)) cfg.hideF = true;
      return cfg;
    },
    controls(ctx) {
      const s = ctx.s, c = ctx.sel && ctx.sel.cell, i = c ? +c.slice(1) : -1, n = i >= 0 && i < s.rows.length ? num(s.rows[i]) : NaN;
      const keep = () => { if (c) ctx.sel = { cell: c }; };
      const setN = v => { keep(); if (v < 0 || v > 10000) return false; s.rows[i] = Math.round(v * 1000) / 1000; s.rev['r' + i] = false; s.all = false; };
      return [
        { t: 'step', k: 'rows', label: 'Rows', val: s.rows.length, min: 1, max: ROWS,
          inc: () => { keep(); s.rows.push(num(s.rows[s.rows.length - 1] || 0) + 1); },
          dec: () => { const j = s.rows.length - 1; s.rows.pop(); delete s.rev['r' + j]; delete s.col['l' + j]; delete s.col['r' + j]; if (i >= j) ctx.sel = null; else keep(); } },
        Number.isFinite(n) ? { t: 'step', k: 'n', label: `${s.big} in row ${i + 1}`, val: n, html: esc(W3.nice(n)), min: 0, max: 10000, inc: () => setN(n + 1), dec: () => setN(n - 1) } : null,
        { t: 'seg', k: 'u', label: 'Units', val: s.pair, opt: true, opts: CONV().map(x => [x[0], `${esc(x[1])} to ${esc(x[2])}`]),
          pick: v => { const p = CONV().find(x => x[0] === v); if (!p) return false; Object.assign(s, { pair: v, big: p[1], small: p[2], f: p[3] }); Object.keys(s.rev).forEach(k => { if (/^r/.test(k)) delete s.rev[k]; }); s.all = false; keep(); } },
        { t: 'step', k: 'f', label: `Times (1 ${one(s.big)} = ? ${s.small})`, html: s.rev.f || s.all ? esc(W3.nice(s.f)) : '?', val: s.f, min: 1, max: 100000, opt: true,
          inc: () => { s.f = Math.round(s.f) + 1; s.pair = ''; keep(); }, dec: () => { s.f = Math.max(1, Math.round(s.f) - 1); s.pair = ''; keep(); } },
        { t: 'btn', k: 'hide', label: 'Hide every answer', ic: 'eyeoff', opt: true, dis: !s.rows.some((r, j) => s.rev['r' + j]) && !s.all, why: 'Every answer is hidden',
          run: () => { Object.keys(s.rev).forEach(k => { if (/^r/.test(k)) delete s.rev[k]; }); s.all = false; keep(); } },
      ];
    },
    // Show steps (Tim, 4 Dec): the factor (when it is the "?"), then one row a step: the row lit, its number times the
    // factor, and how much more than the row before
    steps(ctx) {
      const s = ctx.s, L = [], u = (n, w) => n === 1 ? one(w) : w;
      if (!ctx.shown('f')) L.push({ say: `1 ${one(s.big)} = ${W3.nice(s.f)} ${s.small}. So times ${W3.nice(s.f)}.`, hi: '[data-q="f"]', run: S => { S.rev.f = true; } });
      s.rows.forEach((r, i) => {
        const n = num(r), o = out(s, i), pv = i ? out(s, i - 1) : null, d = pv != null ? Math.round((o - pv) * 1000) / 1000 : 0;
        L.push({ say: `${W3.nice(n)} ${u(n, s.big)}: ${W3.nice(n)} × ${W3.nice(s.f)} = ${W3.nice(o)} ${u(o, s.small)}.${pv != null && d > 0 ? ` ${W3.nice(d)} more than ${W3.nice(pv)}.` : ''}`,
          hi: [`[data-cell="l${i}"] rect`, `[data-cell="r${i}"] rect`], run: S => { S.rev['r' + i] = true; } });
      });
      return L.slice(0, 10);
    },
    summary: ctx => { const s = ctx.s; return { pair: s.pair, big: s.big, small: s.small, factor: s.f, rows: s.rows.slice(), shown: s.rows.map((x, i) => ctx.shown('r' + i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geoH: s => Y0 + (s.rows.length + 1) * RH + 8,
    draw(ctx) {
      if (window.AwsajTry && window.AwsajTry.draw(ctx, drawDm)) return;      // Try it: the student's turn
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, sel = ctx.sel || {}, H = this.geoH(s), fOn = ctx.shown('f');
      const fs = t => t.length > 9 ? 30 : t.length > 7 ? 36 : 44;
      const cell = (id, x, y, txt, cls, q) => { const c = s.col[id]; return `<g data-cell="${id}"${q ? ` data-q="${q}"` : ''}><rect class="cv-c ${cls}${sel.cell === id ? ' hi' : ''}" x="${x}" y="${y}" width="${CW}" height="${RH}"${c ? ` style="fill:${c}"` : ''}/>` +
        `<text class="cv-t${cls === 'q' ? ' q' : ''}" x="${x + CW / 2}" y="${y + RH / 2 + 6}" font-size="${fs(txt)}" text-anchor="middle" dominant-baseline="middle">${esc(txt)}</text></g>`; };
      const hs = t => t.length > 12 ? 26 : 34;
      let g = `<rect class="cv-h" x="${X0}" y="${Y0}" width="${CW}" height="${RH}"/><text class="cv-ht" x="${X0 + CW / 2}" y="${Y0 + RH / 2 + 1}" font-size="${hs(s.big)}" text-anchor="middle" dominant-baseline="middle">${esc(s.big)}</text>` +
        `<rect class="cv-h b" x="${X0 + CW}" y="${Y0}" width="${CW}" height="${RH}"/><text class="cv-ht" x="${X0 + CW * 1.5}" y="${Y0 + RH / 2 + 1}" font-size="${hs(s.small)}" text-anchor="middle" dominant-baseline="middle">${esc(s.small)}</text>`;
      const ft = '× ' + W3.nice(s.f), fz = ft.length > 6 ? 26 : 32;
      s.rows.forEach((r, i) => {
        const y = Y0 + (i + 1) * RH, on = ctx.shown('r' + i);
        g += cell('l' + i, X0, y, W3.nice(num(r)), 'l') + cell('r' + i, X0 + CW, y, on ? W3.nice(out(s, i)) : '?', on ? 'on' : 'q', 'r' + i);
        g += W3.arrow(X0 + CW - 80, y + 16, X0 + CW + 80, y + 16, { bend: 14, head: 14, w: 3.5, cls: 'cv-xa', attrs: ` data-x="${i}"` });
        g += fOn ? `<text class="cv-xt" x="${X0 + 2 * CW + 14}" y="${y + RH / 2 + 2}" font-size="${fz}" dominant-baseline="middle">${esc(ft)}</text>`
          : `<g data-q="f"><text class="cv-xt" x="${X0 + 2 * CW + 14}" y="${y + RH / 2 + 2}" font-size="32" dominant-baseline="middle">×</text><rect class="qbox" x="${X0 + 2 * CW + 46}" y="${y + RH / 2 - 26}" width="64" height="52" rx="10"/><text class="qtxt" x="${X0 + 2 * CW + 78}" y="${y + RH / 2 + 2}" font-size="34" text-anchor="middle" dominant-baseline="middle">?</text></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Convert ${esc(s.big)} to ${esc(s.small)}">${g}</svg>`;
      ctx.minFs = 30 * (ctx.z || 1); size(ctx, W, H);
    },
    show(ctx, i, on) { ctx.s.rev['r' + i] = on; if (!on) ctx.s.all = false; },
    parts: '[data-cell], [data-q="f"]',
    partLabel: (ctx, el) => { if (el.dataset.q === 'f') return 'Times what?'; const id = el.dataset.cell, i = +id.slice(1); return id[0] === 'l' ? `${W3.nice(num(ctx.s.rows[i]))} ${ctx.s.big}` : `Row ${i + 1}: ${ctx.s.small}`; },
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-cell]'); return c ? c.dataset.cell : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[lr]\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows (an answer tapped again hides); a left number picks its row
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, q = el.closest && el.closest('[data-q]');
      if (q) {
        const k = q.dataset.q, on = ctx.shown(k), i = +k.slice(1);
        ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; });
        if (!on) ctx.toast(k === 'f' ? `1 ${one(s.big)} = ${W3.nice(s.f)} ${s.small}` : `${W3.nice(num(s.rows[i]))} ${num(s.rows[i]) === 1 ? one(s.big) : s.big} = ${W3.nice(out(s, i))} ${out(s, i) === 1 ? one(s.small) : s.small}`);
        return;
      }
      const c = el.closest && el.closest('[data-cell]'); if (!c) return;
      const id = c.dataset.cell; ctx.sel = sel(ctx) === id ? null : { cell: id }; ctx.draw();
    },
    mount(ctx) {
      window.AwsajW1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cell^="l"]'); return c ? { i: +c.dataset.cell.slice(1) } : null; },
        over: (ref, p) => p[0] > X0 + CW ? { text: '× ' + W3.nice(ctx.s.f), go: true } : null,
        drop: (ref, p) => { if (p[0] <= X0 + CW) return ctx.draw(); ctx.act(() => this.show(ctx, ref.i, true)); },
        noRing: () => true,
      });
    },
    cellC: (ctx, id) => { const i = +id.slice(1); return P2S(ctx, X0 + (id[0] === 'l' ? 0.5 : 1.5) * CW, Y0 + (i + 1.5) * RH); },
    help: [
      { demo: 'drag', say: 'Drag a number across to times it and fill the ?', show: ctx => ({ pts: [def.cellC(ctx, 'l0'), def.cellC(ctx, 'r0')] }) },
      { demo: 'tap', say: 'Tap a ? to see the answer. Tap it again to hide it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 'r0')] }) },
      { demo: 'step', say: 'Tap a number on the left, then change it with − and + under the table.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 'l1')] }) },
      { demo: 'tap', say: 'The gear has other units and Times − and +.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Say the rule first: "1 meter is 100 centimeters, so times 100." Then fill the ? one row at a time.',
      'Hide an answer again (tap it) and ask a student to say it before showing.',
      'Change a left number (tap it, then − or +) for a quick check: "5 meters is how many centimeters?"'],
    coach: [{ at: ctx => { const a = def.cellC(ctx, 'r0'); return a && { left: a[0] - 60, top: a[1] - 30, right: a[0] + 60, bottom: a[1] + 30, width: 120, height: 60 }; }, say: 'Tap the ? to see the answer.', side: 'right' },
      { at: ctx => { const a = def.cellC(ctx, 'l1'); return a && { left: a[0] - 60, top: a[1] - 30, right: a[0] + 60, bottom: a[1] + 30, width: 120, height: 60 }; }, say: 'Drag a number across to times it.', side: 'right' }, HELPBTN],
    out,
  };
  const sel = ctx => ctx.sel && ctx.sel.cell;
  TK.define(def);
})();
