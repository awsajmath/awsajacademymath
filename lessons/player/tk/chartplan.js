/* AwsajChart: the Show me plans of the two number charts (22 Dec): the Multiplication chart (tk/multchart.js) and the
   1 to 100 chart (tk/hundred.js). A plan reads the problem on screen, works it on the chart with the problem's own numbers,
   and is checked against the problem's answer: when the numbers do not agree there is NO plan (the chart opens in Try it),
   so Show me never teaches a wrong or a different sum.

   times(S0, P) and hundred(S0, P) -> { kind, eq(done), steps: [{ say, run(S), anim(ctx) }] } or null
     S0  the tool's loaded state   P  { text, ans: [numbers], answer: 'the answer in words' }

   times:   mul 6 × 7   div 42 ÷ 7   miss 6 × ? = 42   tens 6 × 70   rem 26 ÷ 4 (remainder)   list the first multiples of 6
            common multiples of 4 and 6   pairs the factor pairs of 24   equiv 2/3 = ?/12   square 7 × 7
   hundred: add / sub 24 + 23   more 10 more than 34   next the number after 29   seq the missing numbers of a count
            multiples (circle, sort)   is Is 45 a multiple of 6?   common multiples   primes
   Moves: tk/motion.js (a gold ring goes round each number read, the ball hops along each jump, chips come in one by one).
   Every step's move ends inside the time Play steps gives it (TK.timing.demoHopMs). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const E = TK.EQ, SP = (k, x) => `<span class="dm-${k}">${x}</span>`, Y = x => SP('y', x), O = x => SP('o', x), PU = x => SP('p', x), A = x => SP('a', x);
  const EQL = '<span class="eq-op">=</span>', MS = 2900, isI = Number.isInteger;
  const uniq = l => [...new Set(l)], sorted = l => l.slice().sort((a, b) => a - b), list = l => l.length < 2 ? l.join('') : `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}`;
  // a count read aloud: all of it when short, else its start and its end
  const read = l => l.length <= 6 ? l.join(', ') : `${l.slice(0, 3).join(', ')} … ${l[l.length - 1]}`;
  const mults = (k, to) => Array.from({ length: Math.floor(to / k) }, (_, i) => k * (i + 1));
  const isPrime = n => { if (n < 2) return false; for (let k = 2; k * k <= n; k++) if (n % k === 0) return false; return true; };
  const gcd = (a, b) => b ? gcd(b, a % b) : a;

  /* ---------------- reading the problem */
  const clean = t => String(t || '').replace(/[’‘]/g, "'").replace(/[□_]+/g, ' ? ').replace(/−|–/g, '-').replace(/-{2,}/g, ' ; ').replace(/([a-z)])\.(?=\d)/gi, '$1. ').replace(/\s+/g, ' ').trim();
  function answerText(P) {
    if (typeof P.answer === 'string') return clean(P.answer);
    try { const el = TK.probEl(), a = el && el.querySelector('.answer'); return a ? clean(a.textContent).replace(/^Answer:\s*/i, '') : ''; } catch (e) { return ''; }
  }
  // every one-step sum in the text: a op b = r with one number missing (null). A chain (2 × 4 × 5, 5 × 8 + 32) is no sum here
  function sums(text, ops) {
    const out = [], N = '(\\d[\\d,]*|\\?)', re = new RegExp(`(?<![\\d./,])(?<![+×÷x*-]\\s?)${N}\\s*([${ops}])\\s*(?:${N}\\s*)?(?:=\\s*${N}?)?(?!\\s*[+×÷*/.]?\\d?[/])`, 'g');
    let m; const v = x => x == null || x === '?' ? null : +x.replace(/,/g, '');
    while ((m = re.exec(text))) {
      const end = text.slice(re.lastIndex), before = text.slice(0, m.index);
      // "10 × 4 = 10 × 8 =": two sums side by side, their boxes are not in the text. The number after = belongs to the next sum
      if (/^\s*[+×÷*-]/.test(end) && m[3] != null && m[4] != null) { out.push({ a: v(m[1]), op: m[2], b: v(m[3]), r: null }); re.lastIndex -= m[4].length; continue; }
      if (m[3] == null && /^\s*[+×÷*-]\s*\d+\s*=/.test(end)) { out.push({ a: v(m[1]), op: m[2], b: null, r: v(m[4]) }); re.lastIndex -= (m[4] || '').length; continue; }
      if (m[3] == null && m[4] != null && /^\s*[×÷]\s*(?:=|\?|$)/.test(end)) { re.lastIndex -= m[4].length; continue; }
      if (/^\s*[+×÷*/-]\s*[\d?]/.test(end) || /^\.\d/.test(end) || /[+×÷*/-]\s*$/.test(before) || /(?<![a-z]\s*)=\s*$/i.test(before)) continue;
      const hasEq = m[0].includes('='); if (m[3] == null && !(hasEq && v(m[4]) != null)) continue;
      const s = { a: v(m[1]), op: m[2], b: v(m[3]), r: v(m[4]) }, n = [s.a, s.b, s.r].filter(x => x == null).length;
      if (n <= 1) out.push(s);
    }
    // "× 10 = 80": the empty box before the sign is not in the text
    const r2 = new RegExp(`(?<![\\d?)]\\s*)([${ops.replace('x', '').replace('*', '')}])\\s*(\\d+)\\s*=\\s*(\\d[\\d,]*)(?!\\s*[+×÷*/.-]\\s*[\\d?])`, 'g');
    while ((m = r2.exec(text))) out.push({ a: null, op: m[1], b: +m[2], r: v(m[3]) });
    return out;
  }
  const calc = (a, op, b) => op === '+' ? a + b : op === '-' ? a - b : op === '÷' ? a / b : a * b;
  const undo = { '+': (k, r) => r - k, '-': (k, r) => k - r, '×': (k, r) => r / k, '÷': (k, r) => k / r };
  // the sum the problem asks, with its missing number worked out: { a, op, b, r, miss: 'a' | 'b' | 'r', v }. The value has to
  // be in the answer when the problem has one; a sum that is already whole is the question only when it is the only sum
  function asked(P, ops) {
    const L = sums(P.t, ops).map(s => {
      const o = Object.assign({}, s);
      if (o.op === 'x' || o.op === '*') o.op = '×';
      if (o.a == null) { o.miss = 'a'; o.v = o.op === '+' ? o.r - o.b : o.op === '-' ? o.r + o.b : o.op === '×' ? o.r / o.b : o.r * o.b; o.a = o.v; }
      else if (o.b == null) { o.miss = 'b'; o.v = undo[o.op](o.a, o.r); o.b = o.v; }
      else { o.miss = 'r'; o.v = calc(o.a, o.op, o.b); o.open = o.r == null; o.wrong = o.r != null && o.r !== o.v; o.r = o.v; }
      return o;
    }).filter(o => Number.isFinite(o.v));
    if (!L.length) return null;
    const hit = o => P.ans.includes(o.v), open = o => o.miss !== 'r' || o.open;
    if (P.ans.length) return L.find(o => open(o) && hit(o)) || L.find(o => o.wrong && hit(o)) || (L.length === 1 && hit(L[0]) ? L[0] : null) || L.find(o => open(o) && o.op === '÷' && P.ans.includes(Math.floor(o.v))) || null;
    return L.find(o => open(o)) || (L.length === 1 && !L[0].wrong ? L[0] : null);
  }
  // lead: the numbers an answer starts with ("15, 20, 25. Each is 5 more" -> 15, 20, 25), for a problem that asks for a list
  const prob = P => { const t = clean(P && P.text).replace(/[MSWK]?(?:Make|See|Write|Know) it ?›?/g, ' '), at = answerText(P || {}).replace(/(^|[\s,])[a-f]\)\s*/g, '$1'), ans = (P && P.ans || []).filter(Number.isFinite);
    let ld = /^(\d+(?:\s*(?:,|;|·|and|,\s*and)\s*\d+)*)(?=\s*(?:$|[.:(·])|\s+(?:The|It|Each|All|Every)\b)/.exec(at);
    // no answer line: the answer can stand at the very end of the text ("Circle the multiples of 6. 12162433 12 and 24")
    if (!at && !ans.length) { ld = /(\d+(?:(?:,\s*|\s+and\s+)\d{1,3})+)$/.exec(t);
      // the first answer can be stuck to the row of numbers before it ("12254053708525, 40"): take the part that fits the order
      const g = ld && /^\d+/.exec(ld[1])[0]; if (g && g.length > 3) { const nx = +/^\d+\D+(\d+)/.exec(ld[1])[1]; let w = ''; for (let k = 1; k <= 3; k++) { const x = g.slice(-k); if (x[0] !== '0' && +x < nx) w = x; } ld = w ? [0, w + ld[1].slice(g.length)] : null; } }
    return { t, ans, at, lead: ld ? ld[1].match(/\d+/g).map(Number) : [], nums: (t.match(/\d[\d,]*/g) || []).map(x => +x.replace(/,/g, '')) }; };
  const has = (t, n) => new RegExp(`(?<![\\d.])${n}(?![\\d]|\\.\\d)`).test(t);

  /* ---------------- moves */
  // a step whose words change the room's height draws the chart again a moment later (def.fluid): the motion starts again there
  const mo = (ctx, f) => {
    let ctl = null, off = false, n = 0;
    const go = () => { const M = window.AwsajMotion, svg = ctx.svg && ctx.svg(); if (!M || !svg) return null; const q = M.seq(svg); try { f(q, id => svg.querySelector(`[data-id="${id}"]`), s => [...svg.querySelectorAll(s)]); } catch (e) { return null; } ctl = q.play(); svg.querySelectorAll('rect.mo-x').forEach(x => { x.setAttribute('stroke', '#ffd21f'); svg.appendChild(x); }); return svg; };
    let svg = go(); if (!svg) return null;
    const look = () => { if (off || n++ > 5) return; const now = ctx.svg && ctx.svg(); if (now && now !== svg) { ctl.stop(); svg = go() || svg; } requestAnimationFrame(look); };
    requestAnimationFrame(look);
    return { ms: ctl.ms, done: ctl.done, stop: () => { off = true; ctl.stop(); } };
  };
  const gapOf = (n, max) => Math.min(max || 520, MS / Math.max(1, n));
  const cellR = (get, r, c) => { const g = get(`c${r}_${c}`); return g && g.querySelector('rect'); };
  const headR = (get, r, c) => { const g = get(`h${r}_${c}`); return g && g.querySelector('rect'); };
  // the multiplication chart: the count reads down column c to row `to` (or across row r). A square is white until the count
  // gets there, turns yellow, then takes its color
  const count = (q, els) => { const ms = gapOf(els.length); els.forEach(e => { const f = getComputedStyle(e).fill; q.to([e], [{ fill: '#ffffff' }, { fill: '#ffd21f', offset: 0.25 }, { fill: '#ffd21f', offset: 0.75 }, { fill: f }], { ms }); }); };
  const readCol = (c, from, to) => ctx => mo(ctx, (q, get) => { const els = []; for (let r = from; r <= to; r++) els.push(cellR(get, r, c)); count(q, els.filter(Boolean)); });
  const readRows = (rs, to) => ctx => mo(ctx, (q, get) => { const els = []; rs.forEach(r => { for (let c = 1; c <= to; c++) els.push(cellR(get, r, c)); }); count(q, els.filter(Boolean)); });
  const find = (...hs) => ctx => mo(ctx, (q, get) => { q.ring(hs.map(([r, c]) => headR(get, r, c)).filter(Boolean), { gap: 750, pad: 4, sw: 14 }); });
  const land = (...cs) => ctx => mo(ctx, (q, get) => { const g = cs.map(([r, c]) => get(`c${r}_${c}`)).filter(Boolean); q.ring(g.map(x => x.querySelector('rect')), { gap: gapOf(g.length, 750), pad: 4, sw: 14 }); });

  /* ================ the multiplication chart */
  const clearT = S => { S.hit = null; S.hc = S.hr = 0; S.seg = []; S.mk = {}; S.rev = S.rev || {}; S.rev.p = false; };
  const TS = f => S => { clearT(S); f(S); };
  function times(S0, P0) {
    const P = prob(P0), N = S0.N || 12, t = P.t, ok = (...v) => v.every(x => isI(x) && x >= 1 && x <= N);
    // equal fractions: a/b = ?/d or c/? (rows a and b, the same column)
    const fr = equiv(P, N); if (fr) return fr;
    if (/common multiples?/i.test(t)) return commonT(P, N);
    if (/factor pairs?|\bfactors? of\b/i.test(t) && !/common|prime/i.test(t)) { const p = pairs(P, N); if (p) return p; }
    if (/squared|square numbers?|\d²/i.test(t)) { const p = square(P, N); if (p) return p; }
    const it = /\bis (\d+) in the (\d+)(?:s| times[- ]table)/i.exec(t); if (it) return inCol(P, N, +it[2], +it[1], false);
    const im = /\b(\d+) is a (factor|multiple) of (\d+)|\bis (\d+) (?:a )?(factor of|multiple of|divisible by) (\d+)/i.exec(t);
    if (im) { const x = +(im[1] || im[4]), y = +(im[3] || im[6]), f = /factor/i.test(im[2] || im[5]); return inCol(P, N, f ? x : y, f ? y : x, f); }
    const ch = chain(P, N, ok); if (ch) return ch;
    const s = asked(P, '×x*÷') || written(P);
    if (s) { const p = fact(s, P, N, ok); if (p) return p; }
    if (/multiples? of|count(?:ing)? (?:up |on )?in \d+s|times[- ]table|the \d+s? column|divisible by|rule/i.test(t)) { const p = listT(P, N); if (p) return p; }
    const go = /\b(\d+) (?:equal )?(?:groups|rows|bags|boxes|packs|plates|towers|stacks) of (\d+)\b/i.exec(t);
    if (!s && go && ok(+go[1], +go[2]) && (S0.hit || []).join() === go[1] + ',' + go[2] && (!P.ans.length || P.ans.includes(go[1] * go[2]))) return fact({ a: +go[1], b: +go[2], op: '×', v: go[1] * go[2], r: go[1] * go[2], miss: 'r' }, P, N, ok);
    // a story: two of its numbers make the answer, and the set-up is about one of them
    if (!s && P.ans.length === 1) {
      const v = P.ans[0], T = uniq(P.nums.filter(n => n !== v || P.nums.filter(x => x === n).length > 1)), near = [S0.hc, S0.hr].concat(S0.hit || []).filter(Boolean), out = [];
      T.forEach((a, i) => T.forEach((b, j) => { if (i < j && ok(a, b) && a * b === v) out.push({ a, b, op: '×', v, miss: 'r', r: v }); if (i !== j && b && ok(b, v) && a === b * v) out.push({ a, b, op: '÷', v, miss: 'r', r: v }); }));
      const good = out.filter(o => o.a > 1 && o.b > 1 && (o.op === '×' ? near.includes(o.a) || near.includes(o.b) : near.includes(o.b) || near.includes(o.v)));
      if (good.length === 1) { const o = good[0]; if (o.op === '×' && near[0] === o.a && !near.includes(o.b)) { const x = o.a; o.a = o.b; o.b = x; } return fact(o, P, N, ok); }
    }
    return null;
  }
  // the text only has blanks ("5 shirts. 2 shorts. ? × ? =") and the answer writes the sum
  function written(P) {
    const m = /(?:^|\. )(\d+) (×|÷) (\d+) = (\d+)/.exec(P.at); if (!m || !/[×÷]\s*(?:\?\s*)?=/.test(P.t)) return null;
    const a = +m[1], b = +m[3], r = +m[4], op = m[2]; if (calc(a, op, b) !== r || P.nums.includes(r) && op === '×') return null;
    return has(P.t, a) && has(P.t, b) || /array|counters|dots|squares|cubes/i.test(P.t) ? { a, op, b, r, miss: 'r', v: r } : null;
  }
  // 2 × 9 × 5: two facts, the second starts from the first answer. The answer says which pair goes first
  function chain(P, N, ok) {
    const three = /(?<![\d×÷] ?)(\d+) × (\d+) × (\d+)(?!\d| ?[×÷])/.exec(P.t), m = /(\d+) × (\d+) = (\d+)[.,;]? (?:so )?(\d+) × (\d+) = (\d+)/i.exec(P.at); let f, g;
    if (m) { const v = m.slice(1).map(Number); f = [v[0], v[1]]; g = [v[3], v[4]]; if (v[0] * v[1] !== v[2] || v[3] * v[4] !== v[5] || v[3] !== v[2] || !(three || /three numbers|boxes|layers|correspondence/i.test(P.t))) return null; if (three && three.slice(1).map(Number).sort().join() !== f.concat(v[4]).sort().join()) return null; }
    else if (three) { const [a, b, c] = three.slice(1).map(Number), v = a * b * c; if (P.ans.length && !P.ans.includes(v) || !P.ans.length && P.at) return null;
      // an easy pair is one that makes 10, else the first two
      f = b * c === 10 ? [b, c] : a * c === 10 ? [a, c] : [a, b]; g = [f[0] * f[1], b * c === 10 ? a : a * c === 10 ? b : c]; }
    if (!f) return null;
    const p = f[0] * f[1], k = g[1], v = p * k, sw = !ok(p) || !ok(k) || p > 12; if (!ok(f[0], f[1]) || !ok(p, k) || sw) return null;
    const all = three ? three.slice(1) : [f[0], f[1], k];
    return { kind: 'chain', eq: done => `${E.g(all[0])}${E.op('*')}${E.g(all[1])}${E.op('*')}${E.g(all[2])}${EQL}${E.a(v, done)}`, steps: [
      { say: `Do one pair first: ${O(`${f[0]} × ${f[1]}`)}. Read down the ${f[1]}s column ${f[0]} ${f[0] === 1 ? 'row' : 'rows'}.`, run: TS(S => { S.hit = [f[0], f[1]]; }), anim: readCol(f[1], 1, f[0]) },
      { say: `Row ${f[0]} and column ${f[1]} meet at ${O(p)}. So ${f[0]} × ${f[1]} = ${O(p)}.`, run: TS(S => { S.hit = [f[0], f[1]]; S.rev.p = true; }), anim: land([f[0], f[1]]) },
      { say: `Now do ${O(p)} × ${Y(k)}. Read down the ${k}s column ${p} ${p === 1 ? 'row' : 'rows'}.`, run: TS(S => { S.hit = [p, k]; }), anim: readCol(k, 1, p) },
      { say: `Row ${p} and column ${k} meet at ${A(v)}.<br>So ${all.join(' × ')} = ${A(v)}.` + E.end('You can multiply in any order. The answer is the same.', `${E.b(p)} times ${E.b(k)} is ${E.b(v)}.`), run: TS(S => { S.hit = [p, k]; S.rev.p = true; }), anim: land([p, k]) }] };
  }
  // 6 × 7, 6 × ? = 42, 42 ÷ 7, 6 × 70, 26 ÷ 4
  function fact(s, P, N, ok) {
    const eq = s.op === '×' ? done => `${s.miss === 'a' ? E.a(s.a, done) : E.g(s.a)}${E.op('*')}${s.miss === 'b' ? E.a(s.b, done) : E.g(s.b)}${EQL}${s.miss === 'r' ? E.a(s.r, done) : E.g(s.r)}`
      : done => `${s.miss === 'a' ? E.a(s.a, done) : E.g(s.a)}${E.op('/')}${s.miss === 'b' ? E.a(s.b, done) : E.g(s.b)}${EQL}${s.miss === 'r' ? E.a(s.r, done) : E.g(s.r)}`;
    // which times table, how many rows: a × b is a rows of b; an unknown factor or a division reads down the known one
    if (s.op === '×' && s.miss === 'r' && ok(s.a, s.b) || s.op === '÷' && s.miss === 'a' && ok(s.b, s.r)) {
      const row = s.op === '×' ? s.a : s.r, col = s.b, r = row * col, seq = mults(col, r);
      const so = s.op === '×' ? `${row} × ${col} = ${A(r)}` : `${A(r)} ÷ ${col} = ${row}`;
      return { kind: 'mul', eq, steps: [
        { say: `Find ${Y(col)} at the top. This is the ${col}s column.`, run: TS(S => { S.hc = col; }), anim: find([0, col]) },
        { say: `Read down ${Y(row)} ${row === 1 ? 'row' : 'rows'}. Count in ${col}s: ${row === 1 ? '' : read(seq.slice(0, -1)) + ', '}…`, run: TS(S => { S.hit = [row, col]; }), anim: readCol(col, 1, row) },
        { say: `Row ${row} and column ${col} meet at ${A(r)}.<br>So ${so}.` + E.end(`${row} ${row === 1 ? 'group' : 'groups'} of ${col} ${row === 1 ? 'is' : 'are'} ${r}.`, `${E.b(row)} times ${E.b(col)} is ${E.b(r)}.`), run: TS(S => { S.hit = [row, col]; S.rev.p = true; }), anim: land([row, col]) }] };
    }
    const T = s.op === '×' ? s.r : s.a, k = s.op === '×' ? (s.miss === 'a' ? s.b : s.a) : s.miss === 'b' ? s.r : s.b, q = s.v;   // T in ks: how many
    if ((s.op === '×' && s.miss !== 'r' || s.op === '÷' && s.miss !== 'a') && ok(k) && isI(T)) {
      if (ok(q)) {
        const so = s.op === '×' ? (s.miss === 'a' ? `${A(q)} × ${k} = ${T}` : `${k} × ${A(q)} = ${T}`) : s.miss === 'b' ? `${T} ÷ ${A(q)} = ${k}` : `${T} ÷ ${k} = ${A(q)}`;
        return { kind: s.op === '×' ? 'miss' : 'div', eq, steps: [
          { say: `Find ${Y(k)} at the top. This is the ${k}s column.`, run: TS(S => { S.hc = k; }), anim: find([0, k]) },
          { say: `Read down to ${Y(T)}. Count in ${k}s: ${read(mults(k, T))}.`, run: TS(S => { S.seg = [{ c: k, to: q }]; }), anim: readCol(k, 1, q) },
          { say: `${T} is in row ${A(q)}.<br>So ${so}.` + E.end(`${q} ${q === 1 ? 'group' : 'groups'} of ${k} ${q === 1 ? 'is' : 'are'} ${T}.`, `${E.b(T)} divided by ${E.b(k)} is ${E.b(q)}.`), run: TS(S => { S.seg = [{ c: k, to: q }, { r: q, to: k }]; S.mk = { [`${q}_${k}`]: 't', [`${q}_0`]: 'a' }; }), anim: find([q, 0]) }] };
      }
      // a remainder: the last number in the column that is not past T
      const w = Math.floor(T / k), rest = T - w * k;
      if (s.op === '÷' && s.miss === 'r' && ok(w) && rest > 0 && (!P.ans.length || P.ans.includes(w) && P.ans.includes(rest))) return { kind: 'rem',
        eq: done => `${E.g(T)}${E.op('/')}${E.g(k)}${EQL}${E.a(`${w} r ${rest}`, done)}`, steps: [
          { say: `Find ${Y(k)} at the top. This is the ${k}s column.`, run: TS(S => { S.hc = k; }), anim: find([0, k]) },
          { say: `Read down. Stop before you pass ${Y(T)}: ${read(mults(k, w * k))}.`, run: TS(S => { S.seg = [{ c: k, to: w }]; }), anim: readCol(k, 1, w) },
          { say: `${w * k} is in row ${A(w)}. So ${w} ${w === 1 ? 'group' : 'groups'} of ${k}.`, run: TS(S => { S.seg = [{ c: k, to: w }, { r: w, to: k }]; S.mk = { [`${w}_${k}`]: 't', [`${w}_0`]: 'a' }; }), anim: find([w, 0]) },
          { say: `${T} − ${w * k} = ${A(rest)}. That is the remainder.<br>So ${T} ÷ ${k} = ${A(`${w} r ${rest}`)}.` + E.end(`${rest} is less than ${k}, so no more groups fit.`, `${E.b(w)} groups, remainder ${E.b(rest)}.`), run: TS(S => { S.seg = [{ c: k, to: w }, { r: w, to: k }]; S.mk = { [`${w}_${k}`]: 't', [`${w}_0`]: 'a' }; }), anim: land([w, k]) }] };
    }
    // 5,600 ÷ 80: the fact is 56 ÷ 8
    if (s.op === '÷' && s.miss === 'r' && isI(s.v) && isI(s.b) && s.a % 10 === 0 && !ok(s.v, s.b)) {
      let b = s.b, q = s.v; while (b % 10 === 0 && !ok(b)) b /= 10; while (q % 10 === 0 && !ok(q)) q /= 10;
      const fm = n => n.toLocaleString('en-US'), p = b * q;
      if (ok(b, q) && b > 1) return { kind: 'dtens', eq: done => `${E.g(fm(s.a))}${E.op('/')}${E.g(fm(s.b))}${EQL}${E.a(fm(s.v), done)}`, steps: [
        { say: `Use a fact you know: ${Y(p)} ÷ ${Y(b)}. Find ${b} at the top.`, run: TS(S => { S.hc = b; }), anim: find([0, b]) },
        { say: `Read down to ${Y(p)}. It is in row ${O(q)}. So ${p} ÷ ${b} = ${q}.`, run: TS(S => { S.seg = [{ c: b, to: q }, { r: q, to: b }]; S.mk = { [`${q}_${b}`]: 't' }; }), anim: readCol(b, 1, q) },
        { say: `So ${fm(s.a)} ÷ ${fm(s.b)} = ${A(fm(s.v))}.` + E.end(`${q} × ${b} = ${p}, so ${fm(s.v)} × ${fm(s.b)} = ${fm(s.a)}.`, `Use ${E.b(p)} divided by ${E.b(b)}.`), run: TS(S => { S.seg = [{ c: b, to: q }, { r: q, to: b }]; S.mk = { [`${q}_${b}`]: 't' }; }), anim: find([q, 0]) }] };
    }
    // tens and hundreds: 6 × 70 is 6 × 7 tens
    const z = n => { let e = 0; while (n && n % 10 === 0 && !ok(n)) { n /= 10; e++; } return [n, e]; };
    if (s.op === '×' && s.miss === 'r' && isI(s.a) && isI(s.b) && s.a && s.b) {
      const [a, ea] = z(s.a), [b, eb] = z(s.b), e = ea + eb, u = Math.pow(10, e), UN = { 1: 'tens', 2: 'hundreds', 3: 'thousands' }[e];
      if (UN && ok(a, b) && a * b * u === s.r) return { kind: 'tens', eq, steps: [
        { say: `Use a fact you know: ${Y(a)} × ${Y(b)}.`, run: TS(S => { S.hc = b; }), anim: find([a, 0], [0, b]) },
        { say: `Row ${a} and column ${b} meet at ${O(a * b)}.`, run: TS(S => { S.hit = [a, b]; S.rev.p = true; }), anim: readCol(b, 1, a) },
        { say: `${s.a} × ${s.b} is ${a * b} ${UN}. ${a * b} × ${u.toLocaleString('en-US')} = ${A(s.r.toLocaleString('en-US'))}.` + E.end(`The fact is the same. The answer is ${u.toLocaleString('en-US')} times as big.`, `${E.b(a * b)} ${UN} is ${E.b(s.r.toLocaleString('en-US'))}.`), run: TS(S => { S.hit = [a, b]; S.rev.p = true; }), anim: land([a, b]) }] };
    }
    return null;
  }
  // the first multiples of 6, multiples of 7 up to ..., the missing ones of a count
  function listT(P, N) {
    const m = /multiples? of (\d+)/i.exec(P.t) || /count(?:ing)? (?:up |on )?in (\d+)s/i.exec(P.t) || /\bthe (\d+)s? column/i.exec(P.t) || /\bdivisible by (\d+)/i.exec(P.t) || /\b(\d+)\s*times[- ]table/i.exec(P.t) || /\brule is multiply by (\d+)/i.exec(P.at), k = m && +m[1];
    if (!k || k > N || !P.lead.length || /\bnot\b|\bodd\b|true or false/i.test(P.t + ' ' + P.at)) return null;
    const a = uniq(P.lead); if (!a.every(v => v % k === 0 && v / k >= 1 && v / k <= N) || a.length > 12) return null;
    if (a.length === 1 && a[0] === k) return null;
    const top = Math.max(...a) / k, mk = {}; a.forEach(v => { mk[`${v / k}_${k}`] = 'a'; }); const qk = {}; a.forEach(v => { qk[`${v / k}_${k}`] = 'q'; });
    return { kind: 'list', eq: done => `<span class="eq-op">Multiples of</span>${E.g(k)}`, steps: [
      { say: `Find ${Y(k)} at the top. This is the ${k}s column.`, run: TS(S => { S.hc = k; }), anim: find([0, k]) },
      { say: `Read down. Every number is ${O(k)} more than the one above it.`, run: TS(S => { S.seg = [{ c: k, to: top }]; S.mk = qk; }), anim: readCol(k, 1, top) },
      { say: `${a.length === 1 ? 'The number is' : 'The numbers are'} ${sorted(a).map(A).join(' ')}.` + E.end(`${top} × ${k} = ${top * k}, so ${top * k} is a multiple of ${k}.`, `Count in ${E.b(k)}s: ${mults(k, 3 * k).map(E.b).join(', ')}.`), run: TS(S => { S.seg = [{ c: k, to: top }]; S.mk = mk; }), anim: land(...sorted(a).map(v => [v / k, k])) }] };
  }
  // "3 is a factor of 27", "Is 45 a multiple of 6?": is n in the ks column?
  function inCol(P, N, k, n, fac) {
    if (k < 2 || k > N || n < k) return null;
    const yes = n % k === 0, f = Math.floor(n / k), to = yes ? f : f + 1; if (to > N) return null;
    const w = /^\W*(yes|true|no|false)\b/i.exec(P.at || (/(?:\?|or no\.?)\s*(yes|no)\b(?!\s*no\b)/i.exec(P.t) || [])[1]); if (w && /yes|true/i.test(w[1]) !== yes) return null;
    const what = fac ? `${k} is ${yes ? '' : 'not '}a factor of ${n}` : `${n} is ${yes ? '' : 'not '}a multiple of ${k}`;
    return { kind: 'is', eq: done => `${E.g(fac ? k : n)}<span class="eq-op">a ${fac ? 'factor' : 'multiple'} of</span>${E.g(fac ? n : k)}<span class="eq-op">?</span>${E.a(yes ? 'Yes' : 'No', done)}`, steps: [
      { say: `Find ${Y(k)} at the top. This is the ${k}s column.`, run: TS(S => { S.hc = k; }), anim: find([0, k]) },
      { say: `Read down and look for ${Y(n)}: ${read(mults(k, to * k))}.`, run: TS(S => { S.seg = [{ c: k, to }]; }), anim: readCol(k, 1, to) },
      { say: (yes ? `${n} is in the column. ${A('Yes')}, ${what}.` : `${f * k}, then ${f * k + k}. ${n} is not there. ${A('No')}, ${what}.`) + E.end(yes ? `${f} × ${k} = ${n}, with none left.` : `${n} is ${f * k} and ${n - f * k} more.`, `${E.b(n)} ${yes ? 'is' : 'is not'} in the ${E.b(k)}s.`), run: TS(S => { S.seg = [{ c: k, to }]; if (yes) S.mk = { [`${f}_${k}`]: 'a' }; else S.mk = { [`${f}_${k}`]: 't', [`${f + 1}_${k}`]: 't' }; }), anim: yes ? land([f, k]) : land([f, k], [f + 1, k]) }] };
  }
  const two = t => { const m = /common multiples?[^.?!\d]*?(?:of|for)\s+(\d+)\s*(?:and|,|&)\s*(\d+)(?!\s*(?:,|and)\s*\d)/i.exec(t); return m && +m[1] !== +m[2] ? [+m[1], +m[2]] : null; };
  // the ones the answer gives; "the first common multiple", "the first 3 common multiples" can be worked out without it
  const NW = { two: 2, three: 3, four: 4, five: 5 };
  function comOf(P, w, L) {
    const an = sorted(uniq(P.lead).filter(v => !w.includes(v) || v === L)); if (an.length) return an;
    if (P.at) return [];
    const m = /\b(first|lowest|least|smallest)(?: (\d|two|three|four|five))? common multiple/i.exec(P.t); return m ? mults(L, L * (m[2] ? NW[m[2].toLowerCase()] || +m[2] : 1)) : [];
  }
  function commonT(P, N) {
    const w = two(P.t); if (!w || w.some(k => k < 2 || k > N)) return null;
    const [a, b] = w, L = a * b / gcd(a, b), com = mults(L, Math.min(a, b) * N), an = comOf(P, w, L);
    if (!an.length || !an.every(v => com.includes(v))) return null;
    const top = Math.max(...an), mk = {}; an.forEach(v => { mk[`${v / a}_${a}`] = 'a'; mk[`${v / b}_${b}`] = 'a'; });
    const s2 = [{ c: a, to: Math.floor(top / a) }, { c: b, to: Math.floor(top / b) }], one = an.length === 1;
    return { kind: 'common', eq: done => `${E.g(a)}<span class="eq-op">and</span>${E.g(b)}<span class="eq-op">:</span>${E.a(sorted(an).join(', '), done)}`, steps: [
      { say: `Read down the ${Y(a)}s column: ${read(mults(a, top))}.`, run: TS(S => { S.seg = [s2[0]]; }), anim: readCol(a, 1, s2[0].to) },
      { say: `Read down the ${Y(b)}s column: ${read(mults(b, top))}.`, run: TS(S => { S.seg = s2; }), anim: readCol(b, 1, s2[1].to) },
      { say: `Find ${one ? 'the number' : 'the numbers'} in both columns: ${sorted(an).map(A).join(' ')}.` + E.end(`${sorted(an)[0]} is ${sorted(an)[0] / a} × ${a} and ${sorted(an)[0] / b} × ${b}.`, `${E.b(sorted(an)[0])} is in both lists.`), run: TS(S => { S.seg = s2; S.mk = mk; }), anim: land(...sorted(an).reduce((o, v) => o.concat([[v / a, a], [v / b, b]]), [])) }] };
  }
  function pairs(P, N) {
    const m = /factor pairs?[^.?!\d]*?(?:of|for)\s+(\d+)|factors? of (\d+)/i.exec(P.t), n = m && +(m[1] || m[2]); if (!n || n < 4 || n > N * N) return null;
    const pr = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) pr.push([a, n / a]);
    const fs = uniq([].concat(...pr)); if (!P.ans.length || !P.ans.every(v => v === n || fs.includes(v)) || !fs.every(f => P.ans.includes(f) || has(P.t, f))) return null;
    const on = pr.filter(p => p[1] <= N), off = pr.filter(p => p[1] > N); if (!on.length || on.length > 4) return null;
    const one = k => { const mk = {}; on.slice(0, k).forEach(([a, b]) => { mk[`${a}_${b}`] = 'a'; }); return mk; }, segs = k => on.slice(0, k).reduce((o, [a, b]) => o.concat([{ c: b, to: a }, { r: a, to: b }]), []);
    const steps = [];
    if (off.length) steps.push({ say: `Start with 1: ${off.map(([a, b]) => A(`${a} × ${b}`)).join(' ')}. ${off.some(p => p[0] > 1) ? 'These are' : 'It is'} past the edge of the chart.`, run: TS(() => { }), anim: ctx => readRows([off[off.length - 1][0]], N)(ctx) });
    else steps.push({ say: `Look for ${Y(n)} on the chart.`, run: TS(() => { }), anim: find([1, 0], [0, 1]) });
    on.forEach(([a, b], i) => steps.push({ say: `Row ${a} and column ${b} meet at ${n}: ${A(`${a} × ${b}`)}.`, run: TS(S => { S.seg = segs(i + 1).slice(-2); S.mk = one(i + 1); }), anim: land([a, b]) }));
    const last = steps[steps.length - 1];
    last.say += `<br>${pr.length === 1 ? 'The pair is' : 'All the pairs:'} ${pr.map(([a, b]) => A(`${a} × ${b}`)).join(' ')}.` + E.end(`Each pair multiplies to ${n}.`, `${E.b(pr[pr.length - 1][0])} times ${E.b(pr[pr.length - 1][1])} is ${E.b(n)}.`);
    const f0 = last.run; last.run = S => { f0(S); S.mk = one(on.length); S.seg = []; };
    last.anim = land(...on);
    return steps.length >= 2 && steps.length <= 6 ? { kind: 'pairs', eq: done => `<span class="eq-op">Factor pairs of</span>${E.g(n)}`, steps } : null;
  }
  function square(P, N) {
    const m = /(?<!\d)(\d{1,2})\s*(?:²|squared)/i.exec(P.t), n = m && +m[1]; if (!n || n > N || P.ans.length && !P.ans.includes(n * n) || (P.t.match(/²|squared/g) || []).length > 1) return null;
    return { kind: 'square', eq: done => `${E.g(n + '²')}${EQL}${E.a(n * n, done)}`, steps: [
      { say: `${n}² means ${Y(n)} × ${Y(n)}: ${n} rows of ${n}.`, run: TS(S => { S.seg = [{ c: n, to: n }]; }), anim: find([n, 0], [0, n]) },
      { say: `Row ${n} and column ${n} meet at ${A(n * n)}.<br>So ${n}² = ${A(n * n)}.` + E.end(`${n} rows of ${n} make a square.`, `${E.b(n)} squared is ${E.b(n * n)}.`), run: TS(S => { S.hit = [n, n]; S.rev.p = true; }), anim: readCol(n, 1, n) }] };
  }
  // equal fractions: the text has a/b and one of ?/d or c/? (the slide's stacked fractions come as "2/3 = ?/12" or "2/3 = /12")
  function equiv(P, N) {
    const m = /(?<![\d/ ]\s?)(\d{1,2})\/(\d{1,2})\s*=\s*(\?|\d{1,3})?\s*\/\s*(\?|\d{1,3})?(?!\s*[=+×÷-])/.exec(P.t); if (!m) return null;
    const a = +m[1], b = +m[2], c = m[3] && m[3] !== '?' ? +m[3] : null, d = m[4] && m[4] !== '?' ? +m[4] : null;
    if ((c == null) === (d == null) || a > N || b > N || a === b || !a) return null;
    const k = d != null ? d / b : c / a; if (!isI(k) || k < 2 || k > N) return null;
    const v = d != null ? a * k : b * k; if (P.ans.length && !P.ans.includes(v)) return null;
    const lo = Math.min(a, b), hi = Math.max(a, b), F = (x, y) => `${x}/${y}`, known = d != null ? [b, d] : [a, c], other = d != null ? a : b;
    const seg = to => [{ r: lo, to }, { r: hi, to }];
    return { kind: 'equiv', eq: done => `${E.g(F(a, b))}${EQL}${E.a(F(a * k, b * k), done)}`, steps: [
      { say: `Find row ${Y(a)} and row ${Y(b)}: the two numbers in ${F(a, b)}.`, run: TS(S => { S.seg = seg(1); }), anim: find([a, 0], [b, 0]) },
      { say: `Go along row ${known[0]} to ${Y(known[1])}. That is column ${O(k)}: ${known[0]} × ${k} = ${known[1]}.`, run: TS(S => { S.seg = seg(k); S.mk = { [`${other}_${k}`]: 'q' }; }), anim: readRows([known[0]], k) },
      { say: `Column ${k}, row ${other}: ${A(v)}.<br>So ${F(a, b)} = ${A(F(a * k, b * k))}.` + E.end(`Both numbers are multiplied by ${k}, so the fraction is equal.`, `Times ${E.b(k)} on top and bottom.`), run: TS(S => { S.seg = seg(k); S.mk = { [`${other}_${k}`]: 'a' }; }), anim: land([a, k], [b, k]) }] };
  }

  /* ================ the 1 to 100 chart */
  const C = { y: '#ffd21f', o: '#ffa64d', p: '#c9a5f7', a: '#1857b8', m: '#9ed0ff', x: '#c4c9d1' };
  const hopsH = (js, chips) => ctx => mo(ctx, (q, get, all) => {
    const P = js.map(j => ctx.svg().querySelector(`[data-j="${j}"] .w2-al`)), hd = js.map(j => ctx.svg().querySelector(`[data-j="${j}"] .w2-ah`)), n = P.length;
    const ch = (chips || []).map(v => ctx.svg().querySelector(`[data-chip="${v}"]`));
    q.hop(P.filter(Boolean), { speed: Math.min(1, MS / (n * 1620)), r: 9, fill: '#e07a1f', show: P.map((_, i) => [hd[i], ch[i]].filter(Boolean)) });
  });
  const chipsIn = (vals, ring) => ctx => mo(ctx, (q, get, all) => { const els = vals.map(v => ctx.svg().querySelector(`[data-chip="${v}"]`)).filter(Boolean), gap = gapOf(els.length + 1, ring ? 600 : 420); q.appear(els, { gap }); });
  // a gold ring round squares with no chip on them yet (the numbers to look at)
  const cellsIn = vals => ctx => mo(ctx, (q, get, all) => { const els = vals.map(v => ctx.svg().querySelector(`[data-v="${v}"] rect`)).filter(Boolean); q.ring(els, { gap: gapOf(els.length, 600), pad: 2, sw: 5 }); });
  function ctxH(S0, P0) {
    const P = prob(P0), t = P.t, lo = S0.start, hi = S0.start + S0.rows * 10 - 1, on = v => isI(v) && v >= lo && v <= hi, rowOf = v => Math.floor((v - lo) / 10);
    const base = S => { S.jumps = []; S.sh = {}; S.mult = 0; };
    // the rows the step needs, big, and one row more on each side
    const crop = vals => S => { const a = Math.max(0, rowOf(Math.min(...vals)) - 1), b = Math.min(S0.rows - 1, rowOf(Math.max(...vals)) + 1); S.r0 = a; S.r1 = b; };
    const jump = (S, a, b) => { S.jumps.push([a, b]); S.col['j' + (S.jumps.length - 1)] = '#c2410c'; };
    return { P, t, on, lo, hi, rowOf, base, crop, jump, S0 };
  }
  function hundred(S0, P0) {
    const X = ctxH(S0, P0), { P, t } = X;
    if (/common multiples?/i.test(t)) return commonH(X);
    if (/\bprimes?\b/i.test(t)) return primes(X);
    const isM = /\bis (\d+) (?:a multiple of|divisible by) (\d+)|\bis (\d+) in the (\d+)(?:s| times[- ]table)/i.exec(t); if (isM) return isMult(X, +(isM[1] || isM[3]), +(isM[2] || isM[4]));
    const s = asked(P, '+-'); if (s) { const p = addSub(X, s); if (p) return p; }
    const mr = /\b(\d+) (more|less) than (\d+)/i.exec(t); if (mr) { const p = moreLess(X, +mr[3], (/more/i.test(mr[2]) ? 1 : -1) * +mr[1]); if (p) return p; }
    const nx = /\b(?:comes? |is |number )?(?:just |right )?(after|before) (\d+)\b/i.exec(t); if (nx && !/between/i.test(t) && (!P.ans.length || P.ans.length === 1)) { const p = moreLess(X, +nx[2], (/after/i.test(nx[1]) ? 1 : -1) * stepOf(t), nx[1].toLowerCase()); if (p) return p; }
    const ns = /you say the next number\D*(\d+)/i.exec(t); if (ns) { const p = moreLess(X, +ns[1], 1, 'after'); if (p) return p; }
    const cp = bigger(X) || place(X); if (cp) return cp;
    const oe = oddEven(X); if (oe) return oe;
    const mp = multiplesH(X); if (mp) return mp;
    return seqH(X);
  }
  // 24 + 23, 54 − 30, 28 + ? = 48: the tens go down (up) the column, the ones along the row
  function addSub(X, s) {
    if (s.miss === 'a') return null;
    const { on, lo, crop, base, jump } = X, a = s.a, b = s.b, r = s.r, up = s.op === '-', miss = s.miss === 'b';
    if (![a, b, r].every(isI) || b <= 0 || b > 99 || !on(a) || !on(r)) return null;
    const T = Math.floor(b / 10), o = b % 10, d = up ? -1 : 1, mid = a + d * 10 * T, sg = up ? '−' : '+', fit = crop([a, r, mid]);
    const downs = Array.from({ length: T }, (_, i) => a + d * 10 * (i + 1)), ones = Array.from({ length: o }, (_, i) => mid + d * (i + 1));
    if (!downs.every(on) || !ones.every(on)) return null;
    const s1 = S => { base(S); S.hid = []; fit(S); S.sh[a] = C.y; if (!miss) { S.hid = (S.hid || []).filter(v => v !== r).concat([r]); S.rev['q' + r] = false; } }, s2 = S => { downs.forEach((v, i) => { jump(S, v - d * 10, v); if (v !== r) S.sh[v] = C.o; }); }, s3 = S => { ones.forEach(v => { if (v !== r) S.sh[v] = C.p; }); };
    const steps = [{ say: `Start at ${Y(a)}.`, run: s1, anim: chipsIn([a]) }];
    if (T) steps.push({ say: `${up ? 'Take away' : 'Add'} ${O(T * 10)}. Go ${up ? 'up' : 'down'} ${T} ${T === 1 ? 'row' : 'rows'}${mid === r && !miss ? '.' : `: ${read(downs)}.`}`, run: s2, anim: hopsH(downs.map((_, i) => i), downs) });
    if (o) steps.push({ say: `${up ? 'Take away' : 'Add'} ${PU(o)}. Count ${up ? 'back' : 'on'} ${o}${miss ? `: ${read(ones)}` : ones.length > 1 ? `: ${ones.slice(0, -1).join(', ')}, …` : '.'}`.replace(/(\d)$/, '$1.'), run: s3, anim: chipsIn(ones) });
    steps.push({ say: (miss ? `${T && o ? `${O(T * 10)} and ${PU(o)} make ${A(b)}` : T ? `${T} ${T === 1 ? 'row' : 'rows'} of 10 is ${A(b)}` : `We counted ${A(b)}`}.<br>So ${a} ${sg} ${A(b)} = ${r}.` : `We land on ${A(r)}.<br>So ${a} ${sg} ${b} = ${A(r)}.`) +
      E.end(T && o ? `${b} is ${T * 10} and ${o}. A row is 10. A square is 1.` : T ? `One row ${up ? 'up is 10 less' : 'down is 10 more'}.` : `One square ${up ? 'back is 1 less' : 'on is 1 more'}.`, `${E.b(a)} ${up ? 'take away' : 'add'} ${E.b(b)} is ${E.b(r)}.`),
      run: S => { S.sh[r] = C.a; S.rev['q' + r] = true; }, anim: chipsIn([r]) });
    const eq = done => `${E.g(a)}${E.op(s.op)}${miss ? E.a(b, done) : E.g(b)}${EQL}${miss ? E.g(r) : E.a(r, done)}`;
    return { kind: up ? 'sub' : 'add', eq, steps };
  }
  // 10 more than 34, 1 less than 50, the number after 29
  // Count in 5s. What comes after 20? the step is the count's own step, not 1
  const stepOf = t => { const m = /\bcount(?:ing)?(?: on| up| back)? in (\d+)s\b|\bmultiples? of (\d+)\b/i.exec(t); return m ? +(m[1] || m[2]) : 1; };
  function moreLess(X, a, d, w) {
    const { P, on, base, crop, jump } = X, r = a + d, n = Math.abs(d); if (!on(a) || !on(r) || (![1, 10].includes(n) && !(w && n > 1 && n < 10)) || P.ans.length && !P.ans.includes(r)) return null;
    const by = n > 1 && n < 10 && Array.from({ length: n }, (_, i) => a + (i + 1) * Math.sign(d));
    if (by) { const fit = crop([a, r]), far = Math.floor((a - X.lo) / 10) !== Math.floor((r - X.lo) / 10); return { kind: 'next', eq: done => `<span class="eq-op">In ${n}s, just ${w}</span>${E.g(a)}<span class="eq-op">:</span>${E.a(r, done)}`, steps: [
      { say: `Find ${Y(a)}. We count in ${n}s.`, run: S => { base(S); fit(S); S.sh[a] = C.y; S.hid = (S.hid || []).filter(v => v !== r).concat([r]); S.rev['q' + r] = false; }, anim: chipsIn([a]) },
      { say: `Count ${n} squares ${d > 0 ? 'on' : 'back'}: ${O(n > 2 ? by.slice(0, -1).join(', ') + ', …' : by[0] + ', …')}`, run: S => { if (!far) jump(S, a, r); }, anim: far ? chipsIn([a]) : hopsH([0]) },
      { say: `We land on ${A(r)}.<br>So ${A(r)} comes ${w} ${a} when we count in ${n}s.` + E.end(`Each number is ${n} ${d > 0 ? 'more' : 'less'}.`, `${E.b(n)} ${d > 0 ? 'more' : 'less'} than ${E.b(a)} is ${E.b(r)}.`), run: S => { S.sh[r] = C.a; S.rev['q' + r] = true; }, anim: chipsIn([r]) }] }; }
    const mw = `${n} ${d > 0 ? 'more' : 'less'}`, fit = crop([a, r]), edge = n === 1 && Math.floor((a - X.lo) / 10) !== Math.floor((r - X.lo) / 10);
    return { kind: w ? 'next' : 'more', eq: done => `${w ? `<span class="eq-op">Just ${w}</span>` : `<span class="eq-op">${mw} than</span>`}${E.g(a)}<span class="eq-op">:</span>${E.a(r, done)}`, steps: [
      { say: `Find ${Y(a)}.`, run: S => { base(S); fit(S); S.sh[a] = C.y; S.hid = (S.hid || []).filter(v => v !== r).concat([r]); S.rev['q' + r] = false; }, anim: chipsIn([a]) },
      { say: `${mw} is ${n === 10 ? `1 row ${d > 0 ? 'down' : 'up'}` : edge ? `the ${d > 0 ? 'first square of the next row' : 'last square of the row above'}` : `1 square ${d > 0 ? 'on' : 'back'}`}.`, run: S => { if (!edge) jump(S, a, r); }, anim: edge ? chipsIn([a]) : hopsH([0]) },
      { say: `We land on ${A(r)}.<br>So ${w ? `${A(r)} comes ${w} ${a}` : `${mw} than ${a} is ${A(r)}`}.` + E.end(n === 10 ? `The tens change by 1. The ones stay ${a % 10}.` : `Each square is 1 ${d > 0 ? 'more' : 'less'}.`, `${E.b(n)} ${d > 0 ? 'more' : 'less'} than ${E.b(a)} is ${E.b(r)}.`), run: S => { S.sh[r] = C.a; S.rev['q' + r] = true; }, anim: chipsIn([r]) }] };
  }
  // Circle the bigger number. 36 63: the one further along the chart
  function bigger(X) {
    const { P, t, on, base, crop } = X, m = /circle the (bigger|greater|larger|smaller) number\.?\s*(\d{4}|\d\d (?:or |and |, )?\d\d)(?:\D+(\d\d))?$/i.exec(t); if (!m) return null;
    const d = m[2].match(/\d\d/g).map(Number), up = !/smaller/i.test(m[1]), v = up ? Math.max(...d) : Math.min(...d), [lo, hi] = sorted(d), T = x => Math.floor(x / 10), same = T(lo) === T(hi);
    if (lo === hi || !d.every(on) || P.ans.length && !P.ans.includes(v) || m[3] && +m[3] !== v) return null;
    const fit = crop(d), w = m[1].toLowerCase();
    return { kind: 'bigger', eq: done => `<span class="eq-op">The ${w} number:</span>${E.a(v, done)}`, steps: [
      { say: `Find ${Y(d[0])} and ${Y(d[1])}.`, run: S => { base(S); S.hid = []; fit(S); d.forEach(x => { S.sh[x] = C.y; }); }, anim: chipsIn(d) },
      { say: same ? `Same row, so the same tens: ${T(lo)}. Look at the ones: ${O(lo % 10)} and ${O(hi % 10)}.` : `Look at the tens: ${O(T(lo))} tens and ${O(T(hi))} tens.`, run: () => { }, anim: chipsIn([lo, hi]) },
      { say: `${same ? hi % 10 : T(hi) + ' tens'} is more than ${same ? lo % 10 : T(lo) + ' tens'}.<br>So ${A(v)} is the ${w} number.` + E.end('Numbers get bigger as you read on and go down.', `${E.b(hi)} is more than ${E.b(lo)}.`), run: S => { S.sh[v] = C.a; }, anim: chipsIn([v]) }] };
  }
  // 2 tens and 6 ones, 36 straws in bundles, "fifty": count the tens down the last column, then the ones along the next row
  const WORD = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'], TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  const wordNum = w => { let m = w.toLowerCase().replace(/ and /, ' ').trim(), v = 0; if (/^one hundred/.test(m)) { v = 100; m = m.slice(11).trim(); } if (!m) return v; const [a, b] = m.split(/[- ]/), i = TENS.indexOf(a), j = WORD.indexOf(b || a); if (i > 1) return !b ? v + i * 10 : j > 0 && j < 10 ? v + i * 10 + j : null; return !b && j > 0 ? v + j : null; };
  function place(X) {
    const { P, t, on, base, crop, jump } = X; let n = null, m;
    if ((m = /(?:which number is|circle) ["“]?([a-z]+(?:[- ][a-z]+){0,3}?)["”]?[?.]/i.exec(t))) n = wordNum(m[1]);
    else if ((m = /^(\d+) = (?:\d* ?)tens and/i.exec(t))) n = +m[1];
    else if ((m = /(?<!\d)(\d+) tens(?: and (\d) ones?)?(?=\. how many| =)/i.exec(t))) n = +m[1] * 10 + +(m[2] || 0);
    else if (/groups of 10|by making 10s|tens and (?:ones|\d)|count the (?:straws|cubes|rods)/i.test(t) && P.at && !/compare|more than|less than|\bin \d+s\b|[<>]/i.test(t)) {
      m = /(\d+) (?:groups? of 10|tens?)(?: and (\d) (?:more|ones?))?[^\d]*?(?<!\d)(\d+)\b/i.exec(P.at); if (m && +m[1] * 10 + +(m[2] || 0) === +m[3]) n = +m[3];
      else if ((m = /^(\d+)(?: (?:straws|cubes|counters))?\W*$/i.exec(P.at)) && !/missing|complete|fill|=/.test(t)) n = +m[1]; }
    if (!n || n < 11 && n !== 10 || !on(n) || !on(10) || P.ans.length && !P.ans.includes(n) && !P.ans.includes(Math.floor(n / 10))) return null;
    const T = Math.floor(n / 10), o = n % 10, tens = mults(10, T * 10), ones = Array.from({ length: o }, (_, i) => T * 10 + i + 1), fit = crop([1, n]);
    return { kind: 'place', eq: done => `<span class="eq-op">${T} ${T === 1 ? 'ten' : 'tens'}${o ? ` and ${o} ${o === 1 ? 'one' : 'ones'}` : ''}</span>${EQL}${E.a(n, done)}`, steps: [
      { say: `Count the tens. Read down the last column: ${read(tens)}. That is ${O(T)} ${T === 1 ? 'ten' : 'tens'}.`, run: S => { base(S); S.hid = []; fit(S); tens.forEach(v => { S.sh[v] = C.o; }); }, anim: chipsIn(tens) },
      o ? { say: `Count on the ones: ${read(ones)}. That is ${PU(o)} ${o === 1 ? 'one' : 'ones'}.`, run: S => { ones.forEach(v => { S.sh[v] = C.p; }); }, anim: chipsIn(ones) } : null,
      { say: `We land on ${A(n)}.<br>${T} ${T === 1 ? 'ten' : 'tens'}${o ? ` and ${o} ${o === 1 ? 'one' : 'ones'}` : ''} is ${A(n)}.` + E.end(`Each full row is 1 ten.`, `${E.b(T)} ${T === 1 ? 'ten' : 'tens'}${o ? ` and ${E.b(o)} ${o === 1 ? 'one' : 'ones'}` : ''} is ${E.b(n)}.`), run: S => { S.sh[n] = C.a; }, anim: chipsIn([n]) }].filter(Boolean) };
  }
  // odd or even: the ones digit tells, and the ones digit is the column
  function oddEven(X) {
    const { P, t, on, rowOf, base, crop, S0 } = X, m = /\bis (\d+) (?:an )?(?:odd or (?:an )?even|even or (?:an )?odd)/i.exec(t), all = /\b(?:circle|find|which|color|colour|shade|(?:tick|check(?: off)?)|write)\b[^.?!]*\b(odd|even)\b numbers?/i.exec(t);
    const L = m ? [+m[1]] : all && !/not|true or false|sum|add|between|less|greater/i.test(t) ? P.lead : []; if (!L.length || L.length > 10 || !L.every(on)) return null;
    const ev = L[0] % 2 === 0, w = ev ? 'even' : 'odd'; if (!L.every(v => (v % 2 === 0) === ev) || all && !m && all[1].toLowerCase() !== w) return null;
    if (m && P.at && !new RegExp('^\\W*' + w, 'i').test(P.at)) return null;
    const ds = ev ? '0, 2, 4, 6 or 8' : '1, 3, 5, 7 or 9', one = sorted(uniq(L.map(v => v % 10))), fit = crop(L), cols = Array.from({ length: S0.rows * 10 }, (_, i) => X.lo + i).filter(v => (v % 2 === 0) === ev && !L.includes(v)), shown = cols.filter(v => rowOf(v) <= rowOf(Math.max(...L)) + 1 && rowOf(v) >= rowOf(Math.min(...L)) - 1);
    return { kind: 'oddeven', eq: done => m ? `${E.g(L[0])}<span class="eq-op">is</span>${E.a(w, done)}` : `<span class="eq-op">${ev ? 'Even' : 'Odd'} numbers</span>`, steps: [
      { say: m ? `Find ${Y(L[0])}. Look at the ones digit: ${Y(one[0])}.` : `Look at the ones digit of each number.`, run: S => { base(S); S.hid = []; fit(S); if (m) S.sh[L[0]] = C.y; }, anim: m ? chipsIn(L) : cellsIn(L) },
      { say: `${ev ? 'Even' : 'Odd'} numbers end in ${ds}. They fill these columns.`, run: S => { shown.forEach(v => { S.sh[v] = C.m; }); }, anim: chipsIn(shown) },
      { say: (m ? `${L[0]} is ${A(w)}.` : `${ev ? 'Even' : 'Odd'}: ${sorted(L).map(A).join(' ')}.`) + E.end(ev ? 'Even numbers make pairs with none left over.' : 'Odd numbers make pairs with 1 left over.', `${E.b(L[0])} ends in ${E.b(L[0] % 10)}. It is ${w}.`), run: S => { L.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(sorted(L)) }] };
  }
  // circle / sort / write the multiples of 6
  function multiplesH(X) {
    const { P, t, on, base, crop, S0, hi } = X, m = /multiples? of (\d+)(?!\s*(?:and|or|,)\s*\d)|numbers you say when you count in (\d+)s|(?:shade|circle|color) the (\d+) times[- ]table|numbers divisible by (\d+)/i.exec(t), k = m && +(m[1] || m[2] || m[3] || m[4]);
    if (!k || k < 2 || k > 25 || (t.match(/multiples? of \d+/gi) || []).length > 1 || !/circle|which|sort|write|find|(?:tick|check(?: off)?)|choose|color|colour|shade|cross/i.test(t) || /true or false|always|\bodd\b|less than|greater than|between|\bnot a\b|\bnot multiples?/i.test(t)) return null;
    // the numbers to look at: the ones listed after "multiples of 3:", else the ones in the answer
    const lm = /multiples? of \d+\s*[:.]\s*(\d{1,3}(?:\s*,\s*(?:and |or )?\d{1,3})+)/i.exec(t), L0 = lm ? uniq(lm[1].match(/\d+/g).map(Number)) : P.lead;
    if (!L0.length || !L0.every(on)) return null;
    const yes = L0.filter(v => v && v % k === 0), no = L0.filter(v => v % k); if (!yes.length || yes.length > 12 || no.length && !lm) return null;
    if (P.lead.length && !P.lead.every(v => v % k === 0)) return null;
    if (yes.length === 1 && yes[0] === k) return null;
    const top = Math.min(hi, Math.max(...yes, ...no)), L = mults(k, top), whole = !no.length && yes.length === L.length, fit = crop([Math.min(k, X.lo || 1), top]);
    return { kind: 'multiples', eq: () => `<span class="eq-op">Multiples of</span>${E.g(k)}`, steps: [
      { say: `Count in ${Y(k)}s: ${read(mults(k, 5 * k).filter(v => v <= top))}${L.length > 5 ? ' …' : ''}`, run: S => { base(S); S.hid = []; fit(S); L.forEach(v => { S.sh[v] = C.m; }); }, anim: chipsIn(L) },
      whole ? null : { say: `Find the numbers from the problem. Yellow: in the ${k}s.${no.length ? ' Gray: not.' : ''}`, run: S => { no.forEach(v => { S.sh[v] = C.x; }); yes.forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn(sorted(yes.concat(no))) },
      { say: `Multiples of ${k}: ${sorted(yes).map(A).join(' ')}.` + (no.length ? `<br>Not multiples: ${sorted(no).join(', ')}.` : '') + E.end(`${yes[yes.length - 1]} is ${yes[yes.length - 1] / k} groups of ${k}, with none left.`, `Count in ${E.b(k)}s: ${mults(k, 3 * k).map(E.b).join(', ')}.`), run: S => { yes.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(sorted(yes)) }].filter(Boolean) };
  }
  function isMult(X, n, k) {
    const { P, on, base, crop } = X; if (!on(n) || k < 2 || k > 25) return null;
    const yes = n % k === 0, f = Math.floor(n / k) * k; if (/\byes\b/i.test(P.at) && !yes || /^\W*no\b/i.test(P.at) && yes || !yes && (f < k || !on(f + k))) return null;
    const L = mults(k, yes ? n : f + k), fit = crop([Math.min(k, X.lo || 1), Math.max(...L, n)]);
    return { kind: 'is', eq: done => `<span class="eq-op">Is</span>${E.g(n)}<span class="eq-op">in the ${k}s?</span>${E.a(yes ? 'Yes' : 'No', done)}`, steps: [
      { say: `Find ${Y(n)}.`, run: S => { base(S); S.hid = []; fit(S); S.sh[n] = C.y; }, anim: chipsIn([n]) },
      { say: `Count in ${k}s: ${read(L)}.`, run: S => { L.forEach(v => { if (v !== n) S.sh[v] = C.m; }); }, anim: chipsIn(L.filter(v => v !== n)) },
      { say: (yes ? `We land on ${n}. ${A('Yes')}, ${n} is a multiple of ${k}.` : `${f}, then ${f + k}. We jump over ${n}. ${A('No')}, ${n} is not a multiple of ${k}.`) + E.end(yes ? `${n / k} × ${k} = ${n}.` : `${n} is ${f} and ${n - f} more.`, yes ? `${E.b(n)} is in the ${E.b(k)}s.` : `${E.b(n)} is not in the ${E.b(k)}s.`), run: S => { if (yes) S.sh[n] = C.a; }, anim: chipsIn(yes ? [n] : [f, f + k]) }] };
  }
  function commonH(X) {
    const { P, t, on, base, crop } = X, w = two(t); if (!w || w.some(k => k < 2 || k > 25) ) return null;
    const [a, b] = w, L = a * b / gcd(a, b), an = comOf(P, w, L); if (!an.length || !an.every(v => on(v) && v % L === 0)) return null;
    const top = an[an.length - 1], A1 = mults(a, top), B1 = mults(b, top), both = A1.filter(v => B1.includes(v)), fit = crop([1, top]);
    return { kind: 'common', eq: done => `${E.g(a)}<span class="eq-op">and</span>${E.g(b)}<span class="eq-op">:</span>${E.a(an.join(', '), done)}`, steps: [
      { say: `Count in ${O(a)}s: ${read(A1)}.`, run: S => { base(S); S.hid = []; fit(S); A1.forEach(v => { S.sh[v] = C.o; }); }, anim: chipsIn(A1) },
      { say: `Count in ${PU(b)}s: ${read(B1)}.`, run: S => { B1.forEach(v => { S.sh[v] = both.includes(v) ? C.y : C.p; }); }, anim: chipsIn(B1) },
      { say: `In both counts: ${an.map(A).join(' ')}.` + E.end(`${an[0]} is ${an[0] / a} × ${a} and ${an[0] / b} × ${b}.`, `${E.b(an[0])} is in both counts.`), run: S => { both.forEach(v => { S.sh[v] = an.includes(v) ? C.a : C.y; }); }, anim: chipsIn(an) }] };
  }
  // the primes: cross off the 2s, the 3s, the 5s and the 7s (not 2, 3, 5 and 7 themselves); what is left has 2 factors
  function primes(X) {
    const { P, t, on, base, crop } = X, an = sorted(uniq(P.lead)); if (!an.length || !an.every(v => on(v) && isPrime(v)) || /factor|composite|product/i.test(t) || !/which|circle|find|write|list|shade|color|colour|(?:tick|check(?: off)?)/i.test(t)) return null;
    // crossed off up to the next ten; "to 30" is said only when every prime up to there is in the answer
    const lim = Math.min(X.hi, Math.ceil(an[an.length - 1] / 10) * 10), all = mults(1, lim).filter(isPrime), ks = [2, 3, 5, 7].filter(k => k * k <= lim), done = {}, f2 = crop([1, lim]), steps = [];
    const full = all.length === an.length; if (!full && !P.nums.length) return null;
    ks.forEach((k, i) => { const L = mults(k, lim).filter(v => v > k && !done[v]); L.forEach(v => { done[v] = 1; });
      steps.push({ say: `${i ? 'Next, c' : on(1) ? '1 is not prime. C' : 'C'}ross off the ${k}s after ${Y(k)}: ${read(L)}. They have ${k} as a factor.`, run: S => { if (!i) { base(S); S.hid = []; f2(S); if (on(1)) S.sh[1] = C.x; } L.forEach(v => { S.sh[v] = C.x; }); }, anim: chipsIn(L) }); });
    steps.push({ say: `${full ? `The prime numbers to ${lim} are` : an.length === 1 ? 'The prime number in the problem is' : 'The prime numbers in the problem are'} ${an.map(A).join(' ')}.` + E.end('A prime number has exactly 2 factors: 1 and itself.', `Prime: exactly ${E.b(2)} factors.`), run: S => { an.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(an) });
    return steps.length >= 2 && steps.length <= 6 ? { kind: 'primes', eq: () => '<span class="eq-op">Prime numbers</span>', steps } : null;
  }
  // the missing numbers of a count (in 1s, 2s, 5s, 10s ...; on or back): each from the number before it. The count has to
  // fit every number the problem shows, exactly: "605436" with the answers 48, 42, 30 is 60, 54, ?, ?, 36, ? in 6s, back
  function countOf(X) {
    const { P, t, S0, on } = X, m = [...t.matchAll(/count(?:ing)? (?:on |up |back |down |forwards? |backwards? )?(?:in|by) (\d+)s/gi)].pop(), sh = sorted(Object.keys(S0.sh || {}).map(Number)), df = sh.length > 2 && sh.every((v, i) => !i || v - sh[i - 1] === sh[1] - sh[0]) ? sh[1] - sh[0] : 0;
    // a rule: Start at 71. Subtract 4 each time.
    const ru = /start (?:at|with|from) (\d+)[.,;]?\s*(?:and )?(add|subtract|take away)\s+(\d+)/i.exec(t);
    if (ru) { const a = +ru[1], d = (/add/i.test(ru[2]) ? 1 : -1) * +ru[3], L = P.lead[0] === a ? P.lead.slice(1) : P.lead.slice(); if (!L.length || !d) return null;
      const i0 = (L[0] - a) / d; if (!isI(i0) || i0 < 1 || i0 > 6 || !L.every((v, i) => v === L[0] + d * i)) return null;
      const all = Array.from({ length: i0 - 1 }, (_, i) => a + d * (i + 1)).concat(L); return { d, L: all, from: all.map(v => v - d), rule: true }; }
    // a list with its gaps in the text: "Count in 5s: 5, 10, 15, ," (an answer may be written after the gap)
    const tl = /(?<![\d.])(\d{1,3}(?:\s*,\s*\d{1,3})+)\s*((?:,\s*)+|\.\.\.|…)([\s\S]*)$/.exec(t);
    if (tl) { const g = tl[1].split(',').map(Number), d = g[1] - g[0]; let rest = tl[3].trim();
      // the slide's own track shows the same numbers again, run together ("57, 58, 59, 575859 60")
      const tr = g.join(''); if (rest.replace(/ /g, '').startsWith(tr)) { let i = 0, k = 0; while (k < tr.length) { if (rest[i] !== ' ') k++; i++; } rest = rest.slice(i); }
      rest = rest.replace(/[+-]\s*\d+/g, ' ').replace(/^(?:what |circle |which |number |comes |is |next|[?.\s])+/i, '').trim();
      const n = Math.max(1, (tl[2].match(/,/g) || []).length - (rest ? 1 : 0)), nx = /\d+/.exec(rest);
      if (d && Math.abs(d) <= 50 && (!m || Math.abs(d) === +m[1]) && (g.length > 2 || m || nx) && g.every((v, i) => v === g[0] + d * i)) {
        const L = Array.from({ length: n }, (_, i) => g[g.length - 1] + d * (i + 1));
        if (!/[a-z]{3}/i.test(rest) && (!nx || +nx[0] === L[0] || +nx[0] === L[n - 1] + d) && (!P.lead.length || !P.at || P.lead.every((v, i) => v === L[i]))) return { d, L, from: L.map(v => v - d) }; } }
    const an = P.lead; if (!an.length || an.length > 11 || !/count|missing|next|track|pattern|sequence|continue|complete|fill|number line/i.test(t)) return null;
    const back = /count(?:ing)? (?:back|down)|backwards?/i.test(t), cand = uniq([m ? +m[1] : 0].concat(m ? [] : [S0.mult || 0, df, 1, 2, 5, 10]).filter(k => k > 0 && k <= 50));
    // the shown numbers, run together as the slide's boxes are
    const runs = t.match(/\d[\d ,]*\d/g) || [], run = (runs.sort((a, b) => b.length - a.length)[0] || '').replace(/[ ,]/g, '').replace(P.at ? /$^/ : new RegExp(an.join('') + '$'), ''); if (run.length < 3) return null;
    for (const k of cand) for (const sg of back ? [-1] : [1, -1]) for (let len = 1; len <= 3; len++) {
      const s0 = +run.slice(0, len), d = sg * k; if (String(s0).length !== len || !on(s0)) continue;
      for (const first of [s0].concat(an.includes(s0 - d) ? [an[0]] : [])) {
        let v = first, str = '', all = [], guard = 0; while (on(v) && guard++ < 40 && (str.length < run.length || an.includes(v))) { all.push(v); if (!an.includes(v)) str += v; v += d; }
        if (str === run && an.every(x => all.includes(x))) { const L = all.filter(x => an.includes(x) && all.indexOf(x) > 0); if (L.length === an.length - (an.includes(all[0]) ? 1 : 0)) return { d, L, from: L.map(x => x - d) }; }
      }
    }
    // the answer is the whole count, its first number shown
    const d = an[1] - an[0]; if (an.length > 3 && cand.includes(Math.abs(d)) && an.every((v, i) => v === an[0] + d * i) && run.startsWith(String(an[0]))) return { d, L: an.slice(1), from: an.slice(0, -1) };
    return null;
  }
  function seqH(X) {
    const { t } = X; if (/true or false|how many|is (?:right|correct)\b|mistake|\bwill\b/i.test(t)) return null;
    const Q = countOf(X); return Q ? seqPlan(X, Q) : null;
  }
  // the steps of a count: d each time, the numbers to find L, each from the number before it. 0 is just before the chart
  function seqPlan(X, Q) {
    const { on, base, crop, jump } = X, zero = v => v === 0 && !on(0);
    if (!Q.L.length || Q.L.length > 12 || ![...Q.L, ...Q.from].every(v => on(v) || zero(v)) || !Q.L.some(on)) return null;
    const back = Q.d < 0, seen = new Set(Q.from.filter(v => !Q.L.includes(v)));
    const { d, L, from } = Q, k = Math.abs(d), fit = crop(L.concat(from, Q.given || []).filter(on)), groups = []; const size = Math.ceil(L.length / 4);
    for (let i = 0; i < L.length; i += size) groups.push([i, L.slice(i, i + size)]);
    const mw = d > 0 ? 'more' : 'less', ext = k === 10 ? ` Go 1 row ${d > 0 ? 'down' : 'up'}.` : k === 1 ? ` Go 1 square ${d > 0 ? 'on' : 'back'}.` : '';
    const steps = [{ say: Q.given ? `${Q.given.map(v => Y(v)).join(' ')}: each number is ${O(k)} ${mw}.${ext}` : `Count ${back ? 'back ' : ''}in ${k}s. Start at ${Y(from[0])}${zero(from[0]) ? ', just before the chart' : ''}. Each number is ${O(k)} ${mw}.${ext}`, run: S => { base(S); fit(S); (Q.given || [from[0]]).filter(on).forEach(v => { S.sh[v] = C.y; }); S.hid = uniq((S.hid || []).filter(v => seen.has(v) ? false : true).concat(L.filter(on))); L.forEach(v => { S.rev['q' + v] = false; }); }, anim: Q.given || !zero(from[0]) ? chipsIn(Q.given || [from[0]]) : cellsIn([X.lo]) }];
    groups.forEach(([i0, g], gi) => { const last = gi === groups.length - 1;
      steps.push({ say: g.map((v, i) => `${from[i0 + i]} and ${k} ${mw} is ${A(v)}.`).join('<br>') + (last && Q.note ? '<br>' + Q.note : '') + (last ? E.end(`Every jump is the same: ${k} ${mw}.`, `${E.b(k)} ${mw} than ${E.b(from[from.length - 1])} is ${E.b(L[L.length - 1])}.`) : ''),
        run: S => { g.forEach((v, i) => { const f = from[i0 + i]; if (on(f) && !S.sh[f]) S.sh[f] = C.y; if (on(f) && on(v)) jump(S, f, v); if (on(v)) { S.sh[v] = C.a; S.rev['q' + v] = true; } }); },
        anim: L.concat(from).every(on) ? hopsH(g.map((_, i) => i0 + i), g) : chipsIn(g.filter(on)) }); });
    return { kind: 'seq', eq: done => `<span class="eq-op">Count ${back ? 'back ' : ''}in</span>${E.g(k + 's')}`, steps };
  }

  // the kinds added on 22 Dec live in tk/chartplan2.js: it is asked when no plan here fits the problem. K: what it builds with
  // 7 × 5 ? 5 × 8 <>=: one side worked out is not the answer, so only the compare plan (chartplan2.js) may answer it
  const twoSides = P => /\d+ × \d+ \?? ?\d+ × \d+ ?[<>=]{2,3}\s*$/.test(clean(P.text || ''));
  const K = { ctxH, E, Y, O, PU, A, EQL, MS, isI, uniq, sorted, list, read, mults, isPrime, gcd, clean, has, prob, sums, asked, calc, mo, count, cellR, readCol, readRows, find, land, TS, clearT, C, hopsH, chipsIn, fact, chain, pairs, inCol, moreLess, addSub, isMult, place, bigger, seqPlan, wordNum, two };
  const API = window.AwsajChart = { K, more: {}, sums, asked, prob,
    times: (S0, P) => (API.more.timesFirst ? API.more.timesFirst(S0, P) : null) || (twoSides(P) ? null : times(S0, P)) || (API.more.times ? API.more.times(S0, P) : null),
    hundred: (S0, P) => hundred(S0, P) || (API.more.hundred ? API.more.hundred(S0, P) : null) };
})();
