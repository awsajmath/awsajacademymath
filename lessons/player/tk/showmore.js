/* Show me steps for problems a tool opened with none (Tim, 27 Dec: "Yes, all grades and the other tools"). tk.js (moreOf) asks here last,
   after the tool's own plan, ownparts.js, probparts.js and keyparts.js, so nothing that already had steps changes.
   AwsajShowMore(Q) -> a set-up with its steps inside (_p, the number line's told plan), or parts, each with such a set-up, or null.
   Q = { g the grade, k the tool, c its set-up, W the problem's words, X the words with the picture's writing, K the answer key }.
   A rule reads one kind of problem, works the answer out itself, and gives up when the answer key says something else. Rules are tried
   in order. The rules of each tool stand in tk/more/<tool>.js and are put in with AwsajShowMore.add(tool, rules, { g: ['g4'], first: 1 }): g = only in
   these grades, first = before the ones that are there. AwsajShowMore.kit = the helpers below. A step: { s words, J jumps, n jumps on show, hi numbers to color, qt 1: only those numbers are written }. In the words
   {y:} {o:} {g:} are colored numbers and {a:} is the answer. Test: lessons/_kit/handoff/team/tests/showmore_test.js */
(function () {
  'use strict';
  const D = '(?:\\d{1,3}(?:,\\d{3})+(?!\\d)(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', NB = '(?<![\\d/.,])', SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹', NA = '(?![\\d/' + SUP + ']|[.,]\\d)', FR = '(?:\\d+ \\d+/\\d+|\\d+/\\d+)', V = '(?:' + FR + '|' + D + ')';
  const re = (s, f) => new RegExp(s, f || 'i'), all = (t, s) => [...String(t).matchAll(re(s, 'gi'))];
  const rnd = v => +(+v).toFixed(6), near = (a, b) => Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(a)), isI = v => near(v, Math.round(v));
  const num = t => { const s = String(t).replace(/,/g, '').replace('−', '-').trim(), m = s.match(/^(?:(\d+) )?(\d+)\/(\d+)$/); return m ? (+m[1] || 0) + m[2] / m[3] : parseFloat(s); };
  const nums = t => (String(t).match(re(NB + V, 'g')) || []).map(num), fn = v => (+rnd(v)).toLocaleString('en-US', { maximumFractionDigits: 6 }).replace('-', '−'), id = v => String(Math.round(v * 1e6));
  const Y = '#Y', A = '#A', times = (n, f) => Array.from({ length: n }, (_, i) => f(i)), list = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const gcd = (a, b) => b ? gcd(b, a % b) : a, lcm = (a, b) => a * b / gcd(a, b), pl = (n, w) => `${n} ${w}${+n === 1 ? '' : 's'}`;
  const UN = { 2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 12: 'twelfth', 100: 'hundredth' }, uns = d => d === 2 ? 'halves' : UN[d] ? UN[d] + 's' : `${d}ths`;
  const UD = { half: 2, halves: 2, third: 3, fourth: 4, quarter: 4, fifth: 5, sixth: 6, seventh: 7, eighth: 8, ninth: 9, tenth: 10, twelfth: 12, hundredth: 100, thousandth: 1000 }, UW = '(half|halves|thirds?|fourths?|quarters?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?|hundredths?|thousandths?)', ud = w => UD[w.toLowerCase()] || UD[w.toLowerCase().replace(/s$/, '')];
  // does the key say this number? (an empty key says nothing against it)
  const hit = (Q, v) => { const n = nums(Q.K); return !Q.K.trim() || !n.length || n.some(x => near(x, v)); };
  // a value as a fraction over d: 2 1/4
  const fr = (v, d) => { const n = Math.round(v * d), w = Math.floor(n / d), r = n % d; return !d || d === 1 ? fn(v) : r ? (w ? `${w} ` : '') + `${r}/${d}` : String(w); };
  const jump = (a, b, c, t) => ({ a: rnd(a), b: rnd(b), c: c || 0, t: t == null ? (b < a ? '−' : '+') + fn(Math.abs(b - a)) : t });
  // equal jumps of s from a; at the end they carry their count (1, 2, 3)
  const run = (a, s, n, c, t) => times(n, i => jump(a + i * s, a + (i + 1) * s, c, t)), counted = J => J.map((j, i) => Object.assign({}, j, { t: String(i + 1) }));
  const on = (vs, c) => Object.fromEntries(vs.map(v => [rnd(v), c]));
  // the number line with these steps. o: { q numbers that stay "?" to the end, names: { value: how it is written } }
  const line = (cfg, st, end, o) => { const N = o && o.names; return Object.assign({ k: 'numberline', _more: 1 }, cfg, o && o.q ? { hide: o.q } : null, { _p: { plan: 1, words: '', kind: 'told', st, end, q: o && o.q, names: N ? Object.fromEntries(Object.entries(N).map(([v, t]) => [id(+v), t])) : null } }); };
  // a line to z with about 10 spaces
  const nice = x => { const p = Math.pow(10, Math.floor(Math.log10(x))), r = x / p; return rnd((r <= 1.0001 ? 1 : r <= 2.0001 ? 2 : r <= 5.0001 ? 5 : 10) * p); };
  const span = (a, z, neg) => { const s = nice((z - a) / 12), lo = rnd(Math.floor(a / s + 1e-9) * s), hi = rnd(Math.ceil(z / s - 1e-9) * s); return { from: neg ? lo : Math.max(0, lo), to: hi, step: s, labels: 'ends' }; };
  const part = (x, a, cfg) => cfg && { x, t: '', n: [], v: [], a, lead: x, fin: '', set: [cfg], only: 1, own: 1 };
  const parts = L => L.length > 1 && L.length < 7 && L.every(Boolean) ? L : null;

  // ---- the places
  const PLN = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions', 'ten millions'], place = p => p >= 0 ? PLN[p] : ['tenths', 'hundredths', 'thousandths'][-p - 1];
  const PLW = '(ones|tens|hundreds|thousands|ten thousands|hundred thousands|millions|tenths|hundredths|thousandths)', plOf = w => { w = w.toLowerCase(); const i = PLN.indexOf(w); return i >= 0 ? i : -1 - ['tenths', 'hundredths', 'thousandths'].indexOf(w); };
  // where the digit stands in the number: its place, once only
  const digitAt = (d, t) => { const s = t.replace(/,/g, ''), dot = s.indexOf('.') < 0 ? s.length : s.indexOf('.'), at = [...s].map((c, i) => c === d ? (i < dot ? dot - 1 - i : dot - i) : null).filter(x => x != null); return at.length === 1 ? at[0] : null; };
  // the 4 in 2,741,906: 4 jumps of 10,000
  function worth(d, t, col) {
    const p = digitAt(d, t); if (p == null || !+d) return null;
    const u = rnd(Math.pow(10, p)), N = num(t), a = rnd(Math.floor(N / (u * 10) + 1e-9) * u * 10), v = rnd(+d * u), J = run(a, u, +d, 0, ''), P = place(p);
    return line({ from: a, to: rnd(a + 10 * u), step: u, labels: [a, rnd(a + 10 * u)] }, [
      { s: `Find the ${d} in {y:${t}}. It is in the {o:${P}} place.`, J, n: 0, hi: on([a], Y) },
      { s: `Each space is {o:${fn(u)}}.`, J: [jump(a, a + u, 0)], hi: on([a], Y) },
      +d > 1 ? { s: `The digit is ${d}, so make ${d} jumps of ${fn(u)}.`, J, hi: on([a], Y) } : null].filter(Boolean),
    { s: `${d} × ${fn(u)} = {a:${fn(v)}}. ${col ? `The ${d} is in the {a:${P}}. ` : ''}The ${d} is worth {a:${fn(v)}}.`, why: `The place tells us the size of each jump. In the ${P} place, each jump is ${fn(u)}.`, echo: `The ${d} is worth {b:${fn(v)}}.`, J: counted(J), lb: 1, hi: on([a], Y) });
  }
  // big is 10 times small: 10 jumps
  const ten = (big, small, lead) => { const J = run(0, small, 10, 0, ''); return line({ from: 0, to: big, step: small, labels: [0, small, big] }, [
    { s: `${lead} Start at 0.`, J, n: 0, hi: on([0, big], Y) }, { s: `Jump on {o:${fn(small)}}. That is 1 jump.`, J: [jump(0, small, 0)], hi: on([0, big], Y) }, { s: `Keep jumping ${fn(small)} until ${fn(big)}. How many jumps?`, J, hi: on([0, big], Y) }],
  { s: `{a:10} jumps of ${fn(small)} make ${fn(big)}. So ${fn(big)} is {a:10} times ${fn(small)}, and ${fn(small)} is {a:1/10} of ${fn(big)}.`, why: 'Each place is worth 10 times the place on its right.', echo: `${fn(big)} is {b:10 times} ${fn(small)}.`, J: counted(J), lb: 1, hi: on([0, big], Y) }); };
  // z shared into n equal jumps: each is q
  const share = (z, n, q, sum, d, w) => { const F = v => d ? fr(v, d) : fn(v), J = run(0, q, n, 0, ''), cfg = d ? { from: 0, to: Math.max(1, Math.ceil(z - 1e-9)), den: d, labels: 'ends' } : { from: 0, to: z, step: q, labels: [0, z] };
    return line(cfg, [{ s: `${sum}. The line goes from {y:0} to {y:${F(z)}}.`, J, n: 0, hi: on([0, z], Y), qt: 1 }, { s: `Make ${n} equal jumps to ${F(z)}. How long is 1 jump?`, J: J.map((j, i) => Object.assign({}, j, i ? {} : { t: '?', ans: F(q) })), hi: on([0, z], Y), qt: 1 }],
      { s: `Each jump is {a:${F(q)}}. So ${sum} = {a:${F(q)}}.${w || ''}`, why: `Check: ${n} jumps of ${F(q)} make ${F(z)}.`, echo: `${n} equal jumps. Each jump is {b:${F(q)}}.`, J: run(0, q, n, 0, F(q)).map((j, i) => i && n > 6 ? Object.assign(j, { t: '' }) : j), hi: on([0, z], Y), lb: 1 }); };
  // n jumps of s from 0 make z. ask 'n': how many jumps; else where we land
  const jumps = (n, s, ask, o) => { o = o || {}; const F = o.d ? v => fr(v, o.d) : o.F || fn, z = rnd(n * s), J = run(0, s, n, 0, n > 8 ? '' : '+' + F(s)), cfg = o.d ? { from: 0, to: Math.max(1, Math.ceil(z - 1e-9)), den: o.d, labels: 'ends' } : { from: 0, to: z, step: s, labels: [0, s, z] };
    const st = [{ s: o.lead || (ask === 'n' ? `How many jumps of {o:${F(s)}} make {y:${F(z)}}? Start at 0.` : `Make {o:${pl(n, 'jump')}} of {o:${F(s)}}. Start at {y:0}.`), J, n: 0, hi: on(ask === 'n' ? [0, z] : [0], Y) }, { s: `Jump on {o:${F(s)}}. That is 1 jump.`, J, n: 1, hi: on(ask === 'n' ? [0, z] : [0], Y) }];
    if (n > 1) st.push({ s: ask === 'n' ? `Keep jumping ${F(s)} until ${F(z)}.` : `Keep going. Make ${pl(n, 'jump')}.`, J, hi: on(ask === 'n' ? [0, z] : [0], Y) });
    return line(cfg, st, ask === 'n' ? { s: `Count the jumps: {a:${n}}. ${o.end || `So ${F(z)} ÷ ${F(s)} = {a:${n}}.`}`, why: o.why || `${pl(n, 'jump')} of ${F(s)} make ${F(z)}.`, echo: o.echo || `How many jumps of ${F(s)}? {b:${n}}.`, J: counted(J), lb: 1, hi: on([0, z], Y) }
      : { s: `We land on {a:${F(z)}}. ${o.end || `So ${n} × ${F(s)} = {a:${F(z)}}.`}`, why: o.why || `${pl(n, 'equal jump')} of ${F(s)} make ${F(z)}.`, echo: o.echo || `${pl(n, 'jump')} of ${F(s)}. Land on {b:${F(z)}}.`, J, hi: Object.assign(on([0], Y), on([z], A)) }, ask === 'n' ? null : { q: [z] }); };
  // jumps that go on or back one after the other: L = [[size with its sign, words for the step]]; a jump too small to see: null
  const chain = (a, L, end, o) => { o = o || {}; let x = a; const J = L.map(([d], i) => { const j = jump(x, x + d, [0, 1, 0][i % 3], o.d ? (d < 0 ? '−' : '+') + fr(Math.abs(d), o.d) : null); x = j.b; return j; }), at = J.flatMap(j => [j.a, j.b]), lo = Math.min(...at), hi = Math.max(...at), F = o.d ? v => fr(v, o.d) : fn;
    if (hi <= lo || lo < 0 && !o.neg || J.some(j => Math.abs(j.b - j.a) < (hi - lo) * 0.018)) return null;
    const cfg = o.cfg || (o.d ? { from: Math.max(0, Math.floor(lo)), to: Math.max(1, Math.ceil(hi - 1e-9)), den: o.d, labels: 'ends' } : { from: a === 0 || lo < (hi - lo) * 0.3 ? 0 : rnd(lo - (hi - lo) * 0.06), to: rnd(hi + (hi - lo) * 0.06), open: true });
    return line(cfg, [{ s: o.lead || `Start at {y:${F(a)}}.`, J, n: 0, hi: on([a], Y) }].concat(L.map(([d, w], i) => ({ s: w || `Jump ${d < 0 ? 'back' : 'on'} {${'ogo'[i % 3]}:${F(Math.abs(d))}}.`, J, n: i + 1, hi: on([a], Y) }))), Object.assign({ J, hi: Object.assign(on([a], Y), on([x], A)) }, end), { q: [x], names: o.d ? Object.fromEntries(at.map(v => [rnd(v), fr(v, o.d)])) : null }); };
  // a number cut at its places: 135 -> 100, 30, 5
  const cut = q => { const out = [], s = String(rnd(q)), dot = s.indexOf('.') < 0 ? s.length : s.indexOf('.'); [...s].forEach((c, i) => { if (+c) out.push(rnd(+c * Math.pow(10, i < dot ? dot - 1 - i : dot - i))); }); return out; };
  // N ÷ d in easy parts: 50 × 13 = 650, then 7 × 13 = 91
  function chunks(N, d, sum, w) {
    const q = Math.floor(N / d + 1e-9), left = rnd(N - q * d), exact = near(left, 0), Qx = exact ? q : N % 1 || isI(N / d * 1000) && N % 1 ? rnd(N / d) : q, C = cut(Qx), r = rnd(N - Qx * d); if (!C.length || C.length > 4 || C.length < 2) return null;
    const p = chain(0, C.map((c, i) => [rnd(c * d), `${i ? 'Then' : 'First'} {${'ogo'[i % 3]}:${fn(c)}} × ${fn(d)} = {${'ogo'[i % 3]}:${fn(c * d)}}. Jump on ${fn(c * d)}.`]), { s: '', why: '', echo: '' }, { lead: `${sum} asks: how many ${fn(d)}s make {y:${fn(N)}}? Start at 0.` }); if (!p) return null;
    const T = p._p; delete p.hide; T.q = null; T.end.hi = on([0, N], Y); T.end.s = `${r ? `We land on ${fn(Qx * d)}. ${fn(r)} is left. ` : `We land on ${fn(N)}. `}${C.map(fn).join(' + ')} = {a:${fn(Qx)}}. So ${sum} = {a:${fn(Qx)}${r ? ` r ${fn(r)}` : ''}}.${w || ''}`; T.end.why = `${fn(Qx)} × ${fn(d)} = ${fn(Qx * d)}.`; T.end.echo = `${C.map(fn).join(' and ')} make {b:${fn(Qx)}}.`;
    T.st.forEach(x => { x.hi = on([0, N], Y); }); if (r) p.to = Math.max(p.to, rnd(N * 1.03)); return p;
  }
  // a number rounded: between, halfway, the nearer one
  const WP = { ten: 10, tens: 10, hundred: 100, hundreds: 100, thousand: 1000, thousands: 1000, 'ten thousand': 1e4, 'hundred thousand': 1e5, million: 1e6, 'whole number': 1, whole: 1, riyal: 1, one: 1, tenth: 0.1, hundredth: 0.01 }, NP = '(' + D + '(?!\\d|,\\d)|ten thousand|hundred thousand|whole number|million|thousand|hundred|ten|riyal|one|tenth|hundredth)(?![a-z])', plv = w => /^\d/.test(w) ? num(w) : WP[w.toLowerCase()];
  function round(v, p) {
    const lo = rnd(Math.floor(v / p + 1e-9) * p), hi = rnd(lo + p), h = rnd(lo + p / 2), up = v >= h - 1e-9, r = up ? hi : lo, ex = near(v, h); if (near(v, lo)) return null;
    const J = [jump(v, r, 0, '')]; if (Math.abs(v - r) < p * 0.02) J.length = 0;
    return line({ from: lo, to: hi, step: rnd(p / 10), labels: [lo, h, hi], marks: [v] }, [
      { s: `Find {y:${fn(v)}} on the line. It is between {o:${fn(lo)}} and {o:${fn(hi)}}.`, J: [], hi: Object.assign(on([lo, hi], '#0'), on([v], Y)) }, { s: `Halfway is {g:${fn(h)}}.`, J: [], hi: Object.assign(on([lo, hi], '#0'), on([h], '#1'), on([v], Y)) }, { s: ex ? `${fn(v)} is exactly halfway. Halfway rounds up.` : `${fn(v)} is ${up ? 'after' : 'before'} halfway. Which is closer?`, J: [], hi: Object.assign(on([h], '#1'), on([v], Y)) }],
    { s: `${ex ? '' : `It is closer to ${fn(r)}. `}${fn(v)} rounds to {a:${fn(r)}}.`, why: ex ? 'It is the same distance to both. Halfway rounds up.' : `${fn(v)} is ${fn(Math.abs(v - r))} from ${fn(r)} and ${fn(Math.abs(v - (up ? lo : hi)))} from ${fn(up ? lo : hi)}.`, echo: ex ? `Halfway rounds up to {b:${fn(r)}}.` : `${up ? 'Past' : 'Before'} halfway. The nearest is {b:${fn(r)}}.`, J, hi: Object.assign(on([h], '#1'), on([v], Y), on([r], A)) });
  }
  // numbers put on one line: L = [{ v, t how it is written }]. The line is as long as the numbers need; two that touch: null
  function put(L, o) {
    const U = L.filter((x, i) => L.findIndex(y => near(y.v, x.v)) === i), S = U.map(x => x.v).sort((a, b) => a - b), lo = S[0], hi = S[S.length - 1], w = hi - lo; if (U.length < 2 || U.length > 6 || S.some((v, i) => i && v - S[i - 1] < w * 0.045)) return null;
    let from, to, st = nice(w / 2); from = rnd(Math.floor(lo / st - 0.001) * st); to = rnd(Math.ceil(hi / st + 0.001) * st); st = nice((to - from) / 12); if (lo >= 0 && from < 0 || from < w * 0.35 && from > 0) from = 0; if (hi <= 1 && lo >= 0 && w > 0.2) { from = 0; to = 1; st = 0.1; } while ((to - from) / st > 20) st = nice(st * 1.5);
    return Object.assign({ cfg: { from, to, step: st, labels: 'ends', marks: U.map(x => x.v) }, names: Object.fromEntries(U.map(x => [x.v, x.t])), S }, o);
  }

  // a sum that stands only in the picture is read too (Q.X), when no rule can read the words
  const pic = f => Object.assign(f, { pic: 1 });
  const RULES = {}, tryAll = (Q, R) => { for (const r of R) { let p = null; try { p = r(Q); } catch (e) { if (window.AWSAJ_MORE_LOG) console.log('MORE ' + e.stack); } if (p) { Q.rule = (RULES[Q.k] || []).findIndex(x => x.f === r); return p; } } return null; };
  window.AwsajShowMore = Q => {
    Q.X = Q.X.replace(/(\d+)\. (\d+)/g, (m, a, b) => Q.W.includes(`${a}.${b}`) ? `${a}.${b}` : m);      // "4. 7": the picture's 4.7
    const R = (RULES[Q.k] || []).filter(r => !r.g || r.g.includes(Q.g)).map(r => r.f), p = tryAll(Q, R) || (Q.X !== Q.W && tryAll(Object.assign(Q, { W: Q.X }), R.filter(r => r.pic))) || null;
    const w = p && !Array.isArray(p) && p._p && Q.K.match(/^(\w+ is (?:right|wrong|correct|not correct))\b/); if (w) p._p.end.s += ` So {a:${w[1]}}.`; return p;
  };
  window.AwsajShowMore.add = (k, L, o) => { const N = L.map(f => ({ f, g: o && o.g })); RULES[k] = o && o.first ? N.concat(RULES[k] || []) : (RULES[k] || []).concat(N); };
  window.AwsajShowMore.kit = { D, NB, NA, SUP, FR, V, re, all, rnd, near, isI, num, nums, fn, id, Y, A, times, list, gcd, lcm, pl, UN, uns, UD, UW, ud, hit, fr, jump, run, counted, on, line, nice, span, part, parts, PLN, place, PLW, plOf, digitAt, worth, ten, share, jumps, chain, cut, chunks, WP, NP, plv, round, put, pic };
})();
