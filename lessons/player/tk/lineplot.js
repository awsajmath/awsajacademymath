/* Kit tool: line plot. Key and set-up keys as before: { k: 'lineplot', from, to, den (parts in each whole: 1, 2, 4, 8), data: [values,
   "1 1/2", "3/4"], title }. Fractions are drawn stacked.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap above a number = add an X there (the line plot move); tap an
   X or a number = pick that number (its X marks − / + under the picture); tap a count "?" to show or hide it; drag an X off
   the plot = take it away. Under the picture: X marks at the picked number − / + and Show / Hide its count; readings
   "X marks" (how many in all) and "The most" (the most common value), each a "?" until shown. Behind the gear: From − / +,
   To − / +, Parts in 1 (1, 2, 4, 8), Show / Hide every count, Take away every X. Show steps: count the X marks above each
   number, then the total and the most. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size, grade, fracHTML } = TK.util;
  const W = 900, X0 = 66, LW = 768, MAXC = 12;
  const n = s => Math.round((s.z - s.a) * s.D);
  const gap = s => LW / Math.max(1, n(s));
  const xOf = (s, k) => X0 + k * gap(s);
  // the X size: at most 0.6 of its column (so columns never touch), and (fluid) as big as the room's height allows (s._xs, set in draw)
  const xs = s => Math.min(gap(s) * 0.6, s._xs || 46);
  // its height: up to 1.15 times its width when the room is tall (still reads as an X, not a diamond lattice)
  const xv = s => s._xv || xs(s);
  // stacked X marks are one X height plus a clear gap (30% of an X's height) apart, so each X can be counted (audit 18 Dec)
  const XGAP = 0.3, stepY = s => xv(s) * (1 + XGAP);
  const per = () => MAXC;
  // the line's height: room for the tallest column and a little more (at least 3 X marks)
  const rowsOf = s => Math.max(3, Math.max(0, ...Object.values(s.cnt)) + 0.15);
  const base = s => 10 + rowsOf(s) * stepY(s) + 22;
  const LAB = 64;
  // the title / unit line under the numbers: the set-up's title (or label), with its unit added when the title does not name it
  const titleOf = cfg => {
    let t = String(cfg.title || cfg.label || '').trim(); const u = String(cfg.unit || cfg.units || '').trim();
    if (u && t.toLowerCase().indexOf(u.toLowerCase()) < 0) t = t ? `${t} (${u})` : `Length (${u})`;
    return t;
  };
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  // the value at tick k as text: whole, a/b or w a/b (simplest form)
  function valTxt(s, k) {
    const t = Math.round(s.a * s.D) + k, w = Math.floor(t / s.D), r = t - w * s.D;
    if (!r) return String(w); const g = s.raw ? 1 : gcd(r, s.D), f = `${r / g}/${s.D / g}`; return w ? `${w} ${f}` : f;
  }
  const valHTML = t => { const m = String(t).match(/^(?:(\d+) )?(\d+)\/(\d+)$/); return m ? (m[1] ? esc(m[1]) + ' ' : '') + fracHTML(m[2], m[3]) : esc(t); };
  const total = s => Object.values(s.cnt).reduce((a, b) => a + b, 0);
  const modes = s => { const m = Math.max(0, ...Object.values(s.cnt)); return m ? Object.keys(s.cnt).filter(k => s.cnt[k] === m).map(Number).sort((a, b) => a - b) : []; };
/*DM*/
  /* ---------------- Show me (Tim, 22 Dec): draw an X for each number, count the X marks above a number (or past it), the most
     common, the difference on the line, how many more, the total. A step's picture D: cnt { tick: X marks }, col { tick: 'o' |
     'g' | 'p' }, num { tick: 1 } its X marks numbered (from[tick] first number), lab { tick: 1 } its count, gap [k1, k2, text]
     along the line, foot { t, c }; every D has the line itself (a, z, den, raw: fractions as the problem writes them). */
  const SM = window.AwsajSM, dq = () => window.AwsajDataQ, DW = 620, DC = ['o', 'g', 'p'];
  const fr = (t, D, raw) => { const w = Math.floor(t / D + 1e-9), r = Math.round(t - w * D); if (!r) return String(w); const g = raw ? 1 : gcd(r, D), f = `${r / g}/${D / g}`; return w ? `${w} ${f}` : f; };
  function planOf(s, I, P) {
    if (!I) return null; const { y, o, g, a } = SM, E = TK.EQ, Q = I.low, fix = t => String(t).replace(/(\d+) (eighth|fourth|quarter|hal(?:f|ve))s?\b/gi, (m, x, u) => `${x}/${/eig/i.test(u) ? 8 : /hal/i.test(u) ? 2 : 4}`).replace(/ and (\d+\/\d)/g, ' $1'), near = fix(I.exact ? I.answer : [I.answer].concat(I.how, I.tp).join(' ; ')).replace(/(\d)\.(\d)/g, I.exact ? '$1.$2' : '$1. $2'), nums = TK.numsIn(near), okN = v => nums.some(x => Math.abs(x - v) < 1e-6), hd = t => `<span class="eq-op">${esc(t)}</span><span class="eq-op">=</span>`, op = t => `<span class="eq-op">${t}</span>`, F = '(\\d+ \\d+\\/\\d+|\\d+\\/\\d+|\\d+)', V = t => TK.numsIn(t)[0];
    let A = s.a, Z = s.z, Dn = s.D, cnt = Object.assign({}, s.cnt); const drawQ = /\bdraw an x\b|show the data/.test(Q), raw = !!s.raw || /28384|01424|14243|24344/.test(I.text.replace(/\D/g, '')), unit = (Q.match(/\b(inch|inches|liters?|kg|feet|laps|cm)\b/) || [''])[0], uOf = v => { const w = unit.replace(/inches/, 'inch').replace(/^(liter|lap)s$/, '$1'); return !w ? '' : ' ' + (v > 1 + 1e-9 ? (w === 'inch' ? 'inches' : /^(liter|lap)$/.test(w) ? w + 's' : w) : w); };
    if (drawQ) { const m = [...near.matchAll(/(\d+ \d+\/\d+|\d+\/\d+|\d+)\s*(?::|has)\s*(\d+) ?xs?\b/gi)].map(x => [V(x[1]), +x[2]]).filter((x, i, L) => L.findIndex(z => z[0] === x[0]) === i), m2 = m.length ? m : [...near.matchAll(/(\d+ \d+\/\d+|\d+\/\d+|\d+) \((\d+)\)/g)].map(x => [V(x[1]), +x[2]]); if (!m2.length) return null; const vs = m2.map(x => x[0]); if (Object.keys(P || {}).length === 0 || !s.set) { A = Math.floor(Math.min(...vs)); Z = Math.ceil(Math.max(...vs)); if (A > 0 && Z - A < 2 && A >= 1 && Math.min(...vs) === A && Z === A) Z++; if (Z === A) Z++; Dn = vs.every(x => x === Math.round(x)) ? 1 : vs.every(x => Math.abs(x * 2 - Math.round(x * 2)) < 1e-6) ? 2 : vs.every(x => Math.abs(x * 4 - Math.round(x * 4)) < 1e-6) ? 4 : 8; } const k0 = v => (v - A) * Dn; if (m2.some(([v]) => Math.abs(k0(v) - Math.round(k0(v))) > 1e-6 || k0(v) < 0 || v > Z)) return null; const had = Object.values(s.cnt).reduce((p, z) => p + z, 0), tot0 = m2.reduce((p, z) => p + z[1], 0); if (had && had !== tot0) return null; cnt = {}; m2.forEach(([v, c]) => { cnt[Math.round(k0(v))] = c; }); }
    const base0 = { a: A, z: Z, den: Dn, raw, title: s.title }, N = Math.round((Z - A) * Dn), T = k => fr(A * Dn + k, Dn, raw), Tv = t => fr(t, Dn, raw), val = k => A + k / Dn, ks = Object.keys(cnt).map(Number).filter(k => cnt[k]).sort((p, z) => p - z), tot = ks.reduce((p, k) => p + cnt[k], 0), S = (...X) => Object.assign({ cnt }, base0, ...X), at = v => { const k = (v - A) * Dn; return Math.abs(k - Math.round(k)) < 1e-6 && k >= 0 && k <= N ? Math.round(k) : null; }, C1 = L => Object.fromEntries(L.map(k => [k, 'o'])), one1 = L => Object.fromEntries(L.map(k => [k, 1])), Xs = c => `${c} ${c === 1 ? 'X' : 'Xs'}`, len = L => L.map(T).join(', '), nm = /heav|light/.test(Q) ? ['heaviest', 'lightest'] : /tall/.test(Q) ? ['tallest', 'shortest'] : ['longest', 'shortest'];
    const out = (kind, L, eq) => { L = L.filter(Boolean); return L.length < 2 || L.length > 6 ? null : { kind, eq, L }; }; if (!tot || N > 40) return null; const count = n => n < 10 ? Array.from({ length: n }, (_, i) => i + 1).join(', ') : `1, 2, 3 ... ${n}`;
    if (drawQ) { const G = Math.ceil(ks.length / 4), L = [{ say: `The numbers go from ${y(T(0))} to ${y(T(N))}. Each X is 1 thing.`, D: S({ cnt: {} }) }]; for (let i = 0; i < ks.length; i += G) { const h = ks.slice(i, i + G), c = {}; ks.slice(0, i + G).forEach(k => { c[k] = cnt[k]; }); L.push({ say: h.map(k => `${T(k)} comes ${cnt[k] === 1 ? 'one time' : cnt[k] + ' times'}. Draw ${o(Xs(cnt[k]))}.`).join(' '), D: S({ cnt: c, col: C1(h), num: one1(h) }) }); } L.push({ say: `Now every number has its X. There are ${a(Xs(tot))}.` + SM.end(`${ks.map(k => cnt[k]).join(' + ')} = ${tot}. We drew one X for each.`, `There are <b>${tot}</b> Xs in all.`), D: S({ lab: one1(ks) }) }); return out('draw', L, d => `${hd('Xs in all')}${E.a(tot, d)}`); }
    // two questions in one: how many in all and the most common; the longest and how much longer
    const top = Math.max(...ks.map(k => cnt[k])), md = ks.filter(k => cnt[k] === top), allC = L => ({ num: one1(L), col: C1(L), from: (() => { let t = 0; const F0 = {}; L.forEach(k => { F0[k] = t; t += cnt[k]; }); return F0; })() });
    const lo = ks[0], hi = ks[ks.length - 1], diff = (p, z, w1, w2, yes) => { const d = p - z, dv = d / Dn, ex = `${T(p)} − ${T(z)} = `, R = [{ say: `The ${w1} is ${o(T(p))}.`, D: S({ col: { [p]: 'o' } }) }, { say: `${w2} is ${g(T(z))}.`, D: S({ col: { [p]: 'o', [z]: 'g' } }) }, { say: 'The difference is the space between them on the line.', D: S({ col: { [p]: 'o', [z]: 'g' }, gap: [z, p, '?'], foot: { t: ex + '?', c: 'n' } }) }], u = uOf(dv); R.push(yes ? { say: `${ex}${Tv(d)}, ${yes[1] ? 'the same' : 'not ' + yes[2]}. ${a(yes[0])}.` + SM.end('The difference is the bigger number take away the smaller number.', `The difference is <b>${Tv(d)}</b>.`), D: S({ col: { [p]: 'o', [z]: 'g' }, gap: [z, p, Tv(d)], foot: { t: ex + Tv(d), c: 'a' } }) } : { say: `${ex}${a(Tv(d) + u)}.` + SM.end('The difference is the bigger number take away the smaller number.', `The difference is <b>${Tv(d)}${u}</b>.`), D: S({ col: { [p]: 'o', [z]: 'g' }, gap: [z, p, Tv(d)], foot: { t: ex + Tv(d), c: 'a' } }) }); return R; };
    const claim = Q.match(new RegExp('is \\w+ right')), yn = (I.answer.match(/^\s*(yes|no|true|false)\b/i) || [])[1];
    if (/how many .* in all/.test(Q) && /most common/.test(Q)) { if (md.length !== 1 || !okN(tot) || !okN(val(md[0]))) return null; return out('two', [{ say: `1. Count every X: ${o(count(tot))}.`, D: S(allC(ks)) }, { say: `There are ${a(tot)} in all.`, D: S(allC(ks), { foot: { t: `1.  ${tot}`, c: 'a' } }) }, { say: '2. Look for the tallest stack of Xs.', D: S({ col: { [md[0]]: 'g' }, lab: { [md[0]]: 1 } }) }, { say: `It is above ${a(T(md[0]) + (unit ? ' ' + unit : ''))}.` + SM.end('The most common number has the most Xs.', `The most common is <b>${T(md[0])}</b>.`), D: S({ col: { [md[0]]: 'g' }, lab: { [md[0]]: 1 }, foot: { t: `1.  ${tot}     2.  ${T(md[0])}`, c: 'a' } }) }], d => `${op('1.')}${E.a(tot, d)}${op('2.')}${E.a(T(md[0]), d)}`); }
    { const m = Q.match(new RegExp('how much (?:longer|taller|heavier) it is than ' + F)); if (m) { const z = at(V(m[1])); if (z == null || !okN((hi - z) / Dn) || !okN(val(hi))) return null; const R = diff(hi, z, nm[0], 'The other number'); R[0].say = `1. The ${nm[0]} is the last X: ${a(T(hi))}.`; R[1].say = `2. Now find ${g(T(z))}.`; return out('two', R, d => `${op('1.')}${E.a(T(hi), d)}${op('2.')}${E.a(Tv(hi - z), d)}`); } }
    if (/difference between/.test(Q)) { const d = (hi - lo) / Dn, cl = claim && Q.match(new RegExp('is ' + F)); if (claim) { if (!cl || !yn || !okN(d)) return null; const is = Math.abs(V(cl[1]) - d) < 1e-6; if (is !== /yes|true/i.test(yn)) return null; const W = is ? 'Yes' : 'No'; return out('claim', diff(hi, lo, nm[0], `The ${nm[1]}`, [W, is, cl[1]]), d1 => `${op('Is it right?')}${E.a(W, d1)}`); } if (!okN(d)) return null; return out('diff', diff(hi, lo, nm[0], `The ${nm[1]}`), d1 => `${E.g(T(hi))}${E.op('-')}${E.g(T(lo))}${op('=')}${E.a(Tv(hi - lo), d1)}`); }
    if (/\btotal\b/.test(Q)) { const m = Q.match(new RegExp('in the ' + F + ' ?-?(?:liter|kg)')), DN = { 1: 'ones', 2: 'halves', 4: 'fourths', 8: 'eighths' }[Dn], u = uOf(m ? (cnt[at(V(m[1]))] || 0) * V(m[1]) : tot && ks.reduce((p, k) => p + cnt[k] * val(k), 0)); if (m) { const k = at(V(m[1])), c = cnt[k], t = c * (A * Dn + k); if (k == null || !c || !okN(t / Dn)) return null; const ex = `${c} × ${T(k)} = `; return out('total', [{ say: `Find ${o(T(k))} on the line.`, D: S({ col: { [k]: 'o' } }) }, { say: `Count its Xs: ${o(count(c))}. Each X is ${T(k)}.`, D: S({ col: { [k]: 'o' }, num: { [k]: 1 }, lab: { [k]: 1 } }) }, { say: `${c} Xs of ${T(k)} is ${c} × ${T(k)}.`, D: S({ col: { [k]: 'o' }, num: { [k]: 1 }, foot: { t: ex + '?', c: 'n' } }) }, { say: `${ex}${a(fr(t, Dn, 0) + u)}.` + SM.end('Every X in this stack is the same size.', `The total is <b>${fr(t, Dn, 0)}${u}</b>.`), D: S({ col: { [k]: 'o' }, num: { [k]: 1 }, foot: { t: ex + fr(t, Dn, 0), c: 'a' } }) }], d => `${E.g(c)}${E.op('x')}${E.g(T(k))}${op('=')}${E.a(fr(t, Dn, 0), d)}`); }
      const L = ks.flatMap(k => Array(cnt[k]).fill(A * Dn + k)), t = L.reduce((p, z) => p + z, 0), tv = t / Dn, share = /share it equally/.test(Q); if (Dn === 1 || L.length > 10 || !okN(tv) && !share) return null; const T0 = fr(t, Dn, raw), ex = L.join(' + '), D1 = { col: C1(ks) }; if (share && !okN(tv / tot)) return null; const each = fr(t / tot * 8, 8 * Dn, 0), sv = tv / tot, ST = Number.isInteger(sv) ? String(sv) : (() => { for (const q of [2, 3, 4, 8, 16]) if (Math.abs(sv * q - Math.round(sv * q)) < 1e-9) return fr(Math.round(sv * q), q, 0); return null; })(); void each; if (share && !ST) return null;
      const R = [{ say: `Each X is one amount. There are ${o(Xs(tot))}.`, D: S(D1, { num: one1(ks), from: allC(ks).from }) }, { say: `Count each amount in ${y(DN)}.`, D: S(D1, { foot: { t: L.map(x => `${x}/${Dn}`).join(' + '), c: 'n' } }) }, { say: `${ex} = ${o(t)}. That is ${t} ${DN}.`, D: S(D1, { foot: { t: `${ex} = ${t}`, c: 'o' } }) }, { say: `${t}/${Dn} = ${a(T0 + u)}.` + (share ? '' : SM.end(`${Dn} ${DN} make 1.`, `The total is <b>${T0}${u}</b>.`)), D: S(D1, { foot: { t: `${t}/${Dn} = ${T0}`, c: 'a' } }) }]; if (share) R.push({ say: `Share it into ${tot} equal parts: ${T0} ÷ ${tot} = ${a(ST + ' ' + unit.replace(/s$/, ''))}.` + SM.end('Equal means every one has the same.', `Each one has <b>${ST}</b>.`), D: S(D1, { foot: { t: `${T0} ÷ ${tot} = ${ST}`, c: 'a' } }) }); return out('total', R, d => share ? `${op('1.')}${E.a(T0, d)}${op('2.')}${E.a(ST, d)}` : `${hd('Total')}${E.a(T0, d)}`); }
    { const m = Q.match(new RegExp('how many more .*? (?:are|is) ' + F + ' ?(?:inch|inches|cm)? than ' + F)); if (m) { const p = at(V(m[1])), z = at(V(m[2])); if (p == null || z == null) return null; const x = cnt[p] || 0, w = cnt[z] || 0, d = Math.abs(x - w); if (!okN(d)) return null; const cl = { [p]: 'o', [z]: 'g' }, ex = `${Math.max(x, w)} − ${Math.min(x, w)} = `; return out('more', [{ say: `Count the Xs above ${T(p)}: ${o(x)}.`, D: S({ col: { [p]: 'o' }, num: { [p]: 1 }, lab: { [p]: 1 } }) }, { say: `Count the Xs above ${T(z)}: ${g(w)}.`, D: S({ col: cl, num: { [p]: 1, [z]: 1 }, lab: { [p]: 1, [z]: 1 } }) }, { say: `${ex}${a(d + ' more')}.` + SM.end('The difference is how many more.', `There are <b>${d}</b> more.`), D: S({ col: cl, lab: { [p]: 1, [z]: 1 }, foot: { t: ex + d, c: 'a' } }) }], d1 => `${E.g(Math.max(x, w))}${E.op('-')}${E.g(Math.min(x, w))}${op('=')}${E.a(d, d1)}`); } }
    if (/most common|the most xs/.test(Q)) { if (md.length !== 1 || !okN(val(md[0]))) return null; const k = md[0], u = unit ? ' ' + unit : ''; return out('most', [{ say: 'Count the Xs above each number.', D: S({ lab: one1(ks) }) }, { say: `The tallest stack has ${o(Xs(top))}.`, D: S({ lab: one1(ks), col: { [k]: 'o' } }) }, { say: `It is above ${a(T(k) + u)}.` + SM.end(`${top} is more than all the other counts.`, `The most common is <b>${T(k)}${u}</b>.`), D: S({ lab: one1(ks), col: { [k]: 'o' }, hot: k, foot: { t: T(k) + u, c: 'a' } }) }], d => `${hd('The most')}${E.a(T(k), d)}`); }
    { const m = Q.match(new RegExp('(longer|taller|heavier|shorter|lighter) than ' + F)); if (m) { const v = V(m[2]), up = /long|tall|heav/.test(m[1]), k = at(v), L = ks.filter(z => up ? val(z) > v + 1e-9 : val(z) < v - 1e-9), c = L.reduce((p, z) => p + cnt[z], 0); if (k == null || !okN(c) || !c) return null; return out('past', [{ say: `Find ${y(T(k))} on the line. ${T(k)} itself does not count.`, D: S({ cut: k }) }, { say: `Look at the Xs ${up ? 'after' : 'before'} ${T(k)}: above ${o(len(L))}.`, D: S({ cut: k, col: C1(L) }) }, { say: `Count them: ${o(count(c))}.`, D: S({ cut: k }, allC(L)) }, { say: `There are ${a(c)}.` + SM.end(`${up ? 'Longer' : 'Shorter'} numbers are ${up ? 'after' : 'before'} it on the line.`, `<b>${c}</b> are ${m[1]} than ${T(k)}.`), D: S({ cut: k }, allC(L), { foot: { t: String(c), c: 'a' } }) }], d => `${hd(`${m[1].replace(/^./, x => x.toUpperCase())} than ${T(k)}`)}${E.a(c, d)}`); } }
    if (/count all the|count all|how many .* in all/.test(Q)) { if (!okN(tot)) return null; return out('all', [{ say: 'Each X is 1. Count every X.', D: S() }, { say: `Count: ${o(count(tot))}.`, D: S(allC(ks)) }, { say: `There are ${a(tot)}.` + SM.end(`${ks.map(k => cnt[k]).join(' + ')} = ${tot}.`, `There are <b>${tot}</b> in all.`), D: S(allC(ks), { foot: { t: `${tot} in all`, c: 'a' } }) }], d => `${hd('In all')}${E.a(tot, d)}`); }
    { const cl = claim && Q.match(new RegExp('says (\\d+) .*? are ' + F)), m = cl ? [0, cl[2]] : Q.match(new RegExp('(?:above|that are|(?:shells|crayons|sticks|leaves|pencils|straws) are) ' + F)) || Q.match(/how many (\d+)s\?/); if (!m || claim && !cl) return null; const k = at(V(m[1])), c = cnt[k] || 0; if (k == null || !c || !okN(c)) return null; const is = cl && +cl[1] === c, W = is ? 'Yes' : 'No'; if (cl && (!yn || is !== /yes|true/i.test(yn))) return null;
      return out(cl ? 'claim' : 'count', [{ say: `Find ${o(T(k))} on the line.`, D: S({ col: { [k]: 'o' }, hot: k }) }, { say: `Count the Xs above it: ${o(count(c))}.`, D: S({ col: { [k]: 'o' }, hot: k, num: { [k]: 1 } }) }, { say: cl ? `There are ${c}${is ? '' : `, not ${cl[1]}`}. ${a(W)}.` + SM.end('Each X is 1.', `There are <b>${c}</b> at ${T(k)}.`) : `There are ${a(c)}.` + SM.end('Each X is 1.', `There are <b>${c}</b> at ${T(k)}.`), D: S({ col: { [k]: 'o' }, hot: k, num: { [k]: 1 }, lab: { [k]: 1 }, foot: { t: cl ? W : String(c), c: 'a' } }) }], d => cl ? `${op('Is it right?')}${E.a(W, d)}` : `${hd('Xs at ' + T(k))}${E.a(c, d)}`); }
  }
  function drawDm(ctx, D) {
    const { PAL, txt, box, foot } = dq(), N = Math.round((D.z - D.a) * D.den), G = (DW - 80) / Math.max(1, N), X = k => 40 + k * G, mx = Math.max(3, ...Object.values(D.cnt), ...Object.values(ctx.s.cnt)), ft = D.foot ? 58 : 0, gp = D.gap ? 40 : 0, tt = D.title ? 30 : 0, st = Math.min(46, (316 - 78 - tt - ft - gp) / (mx + 0.9)), xh = Math.min(st * 0.36, G * 0.3), B = mx * st + st * 0.8 + 6, H = B + gp + 66 + tt + ft, fs = Math.min(26, G * 0.62), rr = D.raw;
    let g = ''; if (D.cut != null) g += `<line data-cut="1" x1="${X(D.cut).toFixed(1)}" y1="6" x2="${X(D.cut).toFixed(1)}" y2="${B.toFixed(1)}" stroke="#d4a514" stroke-width="4" stroke-dasharray="10 7"/>`;
    for (let k = 0; k <= N; k++) { const c = D.cnt[k] || 0, cl = D.col && D.col[k], P = cl && PAL[cl], f0 = D.from && D.from[k] || 0, num = D.num && D.num[k]; if (cl && c) g += `<rect data-bg="${k}" x="${(X(k) - Math.min(G * 0.46, 40)).toFixed(1)}" y="${(B - 8 - c * st).toFixed(1)}" width="${Math.min(G * 0.92, 80).toFixed(1)}" height="${(c * st + 4).toFixed(1)}" rx="8" fill="${P[2]}"/>`;
      for (let j = 0; j < c; j++) { const y = B - 8 - (j + 0.5) * st, h = xh, x = X(k) - (num ? Math.min(G * 0.17, 14) : 0), hh = num ? Math.min(h, G * 0.2) : h; g += `<g data-xm="${k}_${j}"><path d="M${(x - hh).toFixed(1)} ${(y - hh).toFixed(1)} L${(x + hh).toFixed(1)} ${(y + hh).toFixed(1)} M${(x + hh).toFixed(1)} ${(y - hh).toFixed(1)} L${(x - hh).toFixed(1)} ${(y + hh).toFixed(1)}" fill="none" stroke="${P ? P[1] : '#1d2733'}" stroke-width="${Math.max(3.5, hh * 0.32).toFixed(1)}" stroke-linecap="round"/></g>`; if (num) g += txt(X(k) + Math.min(G * 0.25, 20), y + 1, String(f0 + j + 1), Math.min(22, st * 0.62, G * 0.4), P ? P[1] : '', 'middle', `data-nm="${k}_${j}"`); }
      if (D.lab && D.lab[k]) { const w = Math.min(46, G * 0.9), hB = Math.min(32, st * 0.8); g += box(X(k), Math.max(hB / 2 + 2, B - 8 - c * st - hB / 2 - 1), w, hB, String(c), Math.min(24, w * 0.62, hB * 0.78), cl || 'n', `data-lb="${k}"`); } }
    g += `<line x1="8" y1="${B}" x2="${DW - 8}" y2="${B}" stroke="#1d2733" stroke-width="4"/><path d="M20 ${B - 8} L8 ${B} L20 ${B + 8} M${DW - 20} ${B - 8} L${DW - 8} ${B} L${DW - 20} ${B + 8}" fill="none" stroke="#1d2733" stroke-width="4"/>`; const Y1 = B + gp;
    if (D.gap) { const [p, z, t] = D.gap, y = B + 22, x0 = X(p), x1 = X(z), w = Math.max(54, t.length * 13 + 16); g += `<path data-gp="1" d="M${x0.toFixed(1)} ${B + 6} V${y} H${x1.toFixed(1)} V${B + 6}" fill="none" stroke="#1857b8" stroke-width="5"/>${box((x0 + x1) / 2, y, w, 34, t, 23, 'a', 'data-gt="1"')}`; }
    for (let k = 0; k <= N; k++) { const t = fr(D.a * D.den + k, D.den, rr), m = t.match(/^(?:(\d+) )?(\d+)\/(\d+)$/), hot = D.hot === k, x = X(k), y = Y1 + 34, c = hot || D.col && D.col[k] && D.cnt[k] ? '#c8620f' : ''; g += `<line x1="${x.toFixed(1)}" y1="${B - 8}" x2="${x.toFixed(1)}" y2="${B + 8}" stroke="#1d2733" stroke-width="3"/>`; if (N > 24 && m && k % 2) continue; const cc = D.col && D.col[k] === 'g' ? '#1e8a4c' : c; if (hot) g += `<rect data-hot="1" x="${(x - Math.min(G * 0.46, 34)).toFixed(1)}" y="${Y1 + 10}" width="${Math.min(G * 0.92, 68).toFixed(1)}" height="50" rx="8" fill="#ffe3c7" stroke="#c8620f" stroke-width="3"/>`;
      if (!m) g += txt(x, y, t, fs + 2, cc); else { const f2 = Math.min(22, m[1] ? G * 0.36 : G * 0.46), wx = m[1] ? f2 * 0.42 : 0; if (m[1]) g += txt(x - f2 * 0.5, y, m[1], f2 * 1.15, cc); g += txt(x + wx, y - 12, m[2], f2, cc) + txt(x + wx, y + 13, m[3], f2, cc) + `<line x1="${(x + wx - f2 * 0.42).toFixed(1)}" y1="${y}" x2="${(x + wx + f2 * 0.42).toFixed(1)}" y2="${y}" stroke="${cc || '#1d2733'}" stroke-width="2.5"/>`; } }
    if (D.title) g += txt(DW / 2, Y1 + 74, D.title, Math.min(22, (DW - 40) / (D.title.length * 0.56)));
    ctx._cells = { num: k => N > 24 && k % 2 && D.den > 1 ? null : [X(k) - G / 2, Y1 + 8, G, 56], stack: (k, m) => { const h = Math.max(m || 0, D.cnt[k] || 0) * st + 8, w = Math.min(G * 0.96, 84); return [X(k) - w / 2, B - 10 - h, w, h + 6]; } };
    dq().put(ctx, `<svg viewBox="0 0 ${DW} ${H.toFixed(1)}" xmlns="${NS}" role="img" aria-label="Line plot">${g}${foot(D, DW, H)}</svg>`, DW, H);
  }
  // a step's moves: new X marks drop onto their number, counting numbers come in one at a time, the gap is drawn along the line
  function moveDm(D, P0) {
    return (q, svg) => { const P = P0 || {}, all = k => [...svg.querySelectorAll(`[data-${k}]`)], one = (k, i) => svg.querySelector(`[data-${k}="${i}"]`), pc = P.cnt || {}, nx = all('xm').filter(e => { const [k, j] = e.dataset.xm.split('_'); return !(+j < (pc[k] || 0)); });
      if (nx.length) q.move(nx, { dx: 0, dy: -60, ms: 500, gap: Math.min(350, 2400 / nx.length) });
      if (D.cut != null && P.cut == null) q.draw(one('cut', 1), { ms: 700 }); if (D.hot != null && P.hot == null) q.fade(one('hot', 1), { ms: 500 });
      const bg = Object.keys(D.col || {}).filter(k => (P.col || {})[k] !== D.col[k]).map(k => one('bg', k)).filter(Boolean); if (bg.length) q.fade(bg, { gap: 200, ms: 400 });
      const nm = Object.keys(D.num || {}).filter(k => !(P.num && P.num[k])).flatMap(k => all('nm').filter(e => e.dataset.nm.split('_')[0] === k)).sort((x, z) => +x.textContent - +z.textContent); if (nm.length) q.appear(nm, { gap: Math.min(600, 3600 / nm.length) });
      const lb = Object.keys(D.lab || {}).filter(k => !(P.lab && P.lab[k])).map(k => one('lb', k)).filter(Boolean); if (lb.length) q.appear(lb, { gap: 260 });
      if (D.gap && !P.gap) { q.draw(one('gp', 1), { ms: 1100 }); q.appear(one('gt', 1)); } else if (D.gap && P.gap[2] !== D.gap[2]) q.appear(one('gt', 1));
      if (D.foot && !(P.foot && P.foot.t === D.foot.t)) q.fade(one('foot', 1), { ms: 500 });
      return q; };
  }
/*DM*/
  const def = {
    key: 'lineplot', title: 'Line plot', icon: '✕', place: 'band', kit: 'Line', headH: 0, winId: 'p-lineplot', ctrlAt: 'under', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.62, 900),
    init(cfg) {
      const g45 = /^G[45]/.test(grade()), s = { a: num(cfg.from, 0), z: num(cfg.to, NaN), D: clamp(int(cfg.den, g45 ? 8 : 2), 1, 16), cnt: {}, cn: {}, title: titleOf(cfg), rev: {}, raw: W4.list(cfg.data).some(x => { const m = /(\d+)\/(\d+)\s*$/.exec(String(x)); return m && gcd(+m[1], +m[2]) > 1; }) ? 1 : 0, set: cfg.from != null || cfg.to != null || cfg.data != null ? 1 : 0 };
      if (cfg.to == null) s.z = g45 ? 1 : 3;
      if (!Number.isFinite(s.z) || s.z <= s.a) s.z = s.a + 3;
      if ((s.z - s.a) * s.D > 40) s.D = Math.max(1, Math.floor(40 / (s.z - s.a)));
      W4.list(cfg.data).forEach(x => { const v = num(x, NaN); if (!Number.isFinite(v)) return; const k = Math.round((v - s.a) * s.D); if (k >= 0 && k <= n(s) && (s.cnt[k] || 0) < MAXC) s.cnt[k] = (s.cnt[k] || 0) + 1; });
      return s;
    },
    fix(ctx) { const s = ctx.s; s.cnt = s.cnt || {}; s.cn = s.cn || {}; },
    // From, To and the parts are on the line: the readings are the two "?" to find
    read(ctx) {
      const s = ctx.s, m = modes(s), mt = m.map(k => valTxt(s, k));
      if (!total(s)) return [];
      return [{ k: 'tot', label: 'X marks', val: String(total(s)) }, { k: 'mode', label: 'The most', val: mt.join(' and '), html: mt.map(valHTML).join(' and ') }];
    },
    controls(ctx) {
      const s = ctx.s, sel = ctx.sel || {}, k = sel.col != null && sel.col <= n(s) ? sel.col : null, c = k == null ? 0 : s.cnt[k] || 0, keep = () => { ctx.sel = { col: k }; };
      const allOn = Object.keys(s.cnt).length > 0 && Object.keys(s.cnt).every(x => s.cn[x]);
      const rg = (a, z, D) => () => def.range(ctx, a, z, D);
      return [
        k == null ? null : { t: 'step', k: 'cx', label: 'X marks at ' + valTxt(s, k), html: String(c), val: c, min: 0, max: MAXC, inc: () => { keep(); return this.add(ctx, k, 1); }, dec: () => { keep(); return this.add(ctx, k, -1); } },
        k == null ? null : { t: 'btn', k: 'cnt', label: s.cn[k] ? 'Hide the count' : 'Show the count', html: s.cn[k] ? 'Hide (?)' : 'Count', ic: s.cn[k] ? 'eyeoff' : 'eye', dis: !c, why: 'No X marks here', run: () => { keep(); if (s.cn[k]) delete s.cn[k]; else s.cn[k] = 1; } },
        { t: 'step', k: 'a', label: 'From', val: s.a, min: 0, max: 99, opt: true, inc: rg(s.a + 1, s.z, s.D), dec: rg(s.a - 1, s.z, s.D) },
        { t: 'step', k: 'z', label: 'To', val: s.z, min: 1, max: 100, opt: true, inc: rg(s.a, s.z + 1, s.D), dec: rg(s.a, s.z - 1, s.D) },
        { t: 'seg', k: 'D', label: 'Parts in 1', val: s.D, opt: true, opts: [1, 2, 4, 8].map(d => [d, String(d)]), pick: v => def.range(ctx, s.a, s.z, +v) },
        { t: 'btn', k: 'cnts', label: allOn ? 'Hide every count' : 'Show every count', ic: allOn ? 'eyeoff' : 'eye', opt: true, dis: !total(s), why: 'There are no X marks', run: () => { if (allOn) s.cn = {}; else Object.keys(s.cnt).forEach(x => { s.cn[x] = 1; }); } },
        { t: 'btn', k: 'clr', label: 'Take away every X', ic: 'trash', opt: true, dis: !total(s), why: 'There are no X marks', run: () => { s.cnt = {}; s.cn = {}; s.col = {}; s.rev.mode = false; s.rev.tot = false; } },
      ];
    },
    range(ctx, a, z, D) {
      const s = ctx.s; if (!(z > a) || a < 0 || (z - a) * D > 40) { ctx.toast(z > a && a >= 0 ? 'Up to 40 marks on the line' : 'The end must be after the start'); return false; }
      const vals = []; Object.keys(s.cnt).forEach(k => { for (let j = 0; j < s.cnt[k]; j++) vals.push(s.a + k / s.D); });
      s.a = a; s.z = z; s.D = D; s.cnt = {}; s.col = {}; s.cn = {}; ctx.sel = null;
      vals.forEach(v => { const k = Math.round((v - a) * D); if (k >= 0 && k <= n(s) && Math.abs(a + k / D - v) < 1e-9) s.cnt[k] = (s.cnt[k] || 0) + 1; });
    },
    labOn: (s, k) => { const t = valTxt(s, k); return n(s) <= 24 || !/\//.test(t) || (s.D <= 4 && k % 2 === 0); },
    // what the model shows (tools_touch_test): the numbers under the line, the title, the counts on show, the readings on show
    shows(ctx) {
      const s = ctx.s, out = [];
      for (let k = 0; k <= n(s); k++) if (this.labOn(s, k)) out.push(valTxt(s, k));
      if (s.title) out.push(s.title);
      Object.keys(s.cn).forEach(k => { if (s.cnt[k]) out.push(String(s.cnt[k])); });
      this.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      return out;
    },
    // Show steps: the X marks above each number (a number a step, lit) with how many so far, then the most (lit)
    steps(ctx) {
      const s = ctx.s, ks = Object.keys(s.cnt).map(Number).filter(k => s.cnt[k]).sort((a, b) => a - b); if (!ks.length) return [];
      const out = [], md = modes(s), m = md.map(k => valTxt(s, k)), per = Math.max(1, Math.ceil(ks.length / 8)), X = k => `.w4-x[data-x="${k}"]`;
      let at = 0;
      for (let i = 0; i < ks.length; i += per) {
        const g = ks.slice(i, i + per), c = g.reduce((a, k) => a + s.cnt[k], 0), t0 = at; at += c;
        const what = g.length === 1 ? `At ${valTxt(s, g[0])}: ${W2.plural(c, 'X mark')}` : `At ${valTxt(s, g[0])} to ${valTxt(s, g[g.length - 1])}: ${W2.plural(c, 'X mark')}`;
        out.push({ say: what + (t0 ? `. ${t0} + ${c} = ${at}` : ''), hi: g.map(X), run: S => { g.forEach(k => { S.cn[k] = 1; }); } });
      }
      if (out.length > 1) out[out.length - 1].say += ' X marks in all';
      const r0 = out[out.length - 1].run; out[out.length - 1].run = S => { r0(S); S.rev.tot = true; };
      out.push({ say: `The most X marks: ${m.join(' and ')}. ${at} X marks in all`, hi: md.map(X), run: S => { S.rev.mode = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, den: s.D, cnt: Object.assign({}, s.cnt), total: total(s), mode: modes(s).map(k => valTxt(s, k)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    Hh: s => base(s) + (s.title ? LAB + 38 : LAB),
    demo(ctx, P) { if (!SM || !dq()) return null; return dq().demo(ctx, planOf(JSON.parse(ctx.start || JSON.stringify(ctx.s)), dq().info(P), P), moveDm); },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, N = n(s), G = gap(s), sel = ctx.sel || {}, rm = ctx.room();
      const Ht = rm.w > 40 && rm.h > 40 ? W * rm.h / rm.w : 0;
      const fitV = Ht ? (Ht - 32 - (s.title ? LAB + 38 : LAB)) / rowsOf(s) / (1 + XGAP) : 46;
      Object.defineProperty(s, '_xs', { value: clamp(fitV, 46, 90), writable: true, configurable: true, enumerable: false });
      Object.defineProperty(s, '_xv', { value: 0, writable: true, configurable: true, enumerable: false });
      s._xv = clamp(fitV, xs(s), xs(s) * 1.15);
      const x1 = xs(s), x2 = xv(s), B = base(s);
      let g = '';
      for (let k = 0; k <= N; k++) {
        const x = xOf(s, k), c = s.cnt[k] || 0, col = s.col['c' + k];
        g += `<g data-col="${k}"><rect class="w4-colhit${sel.col === k ? ' hi' : ''}" x="${x - G / 2}" y="4" width="${G}" height="${B - 8}"/>`;
        for (let j = 0; j < c; j++) { const y = B - 14 - x2 / 2 - j * stepY(s), h = x1 / 2, hv = x2 / 2; g += `<g class="w4-x" data-x="${k}"${col ? ` style="stroke:${col}"` : ''}><line x1="${x - h}" y1="${y - hv}" x2="${x + h}" y2="${y + hv}"/><line x1="${x - h}" y1="${y + hv}" x2="${x + h}" y2="${y - hv}"/></g>`; }
        if (s.cn[k] && c) g += W2.qbox(x, B - 14 - (c - 1) * stepY(s) - x2 - 26, Math.min(64, G - 4), 44, 'c' + k, true, String(c), 30);
        g += '</g>';
      }
      g += W2.arrow(X0 + LW / 2, B, X0 + LW + 46, B, { w: 4, head: 20, cls: 'w4-axis' }) + W2.arrow(X0 + LW / 2, B, X0 - 46, B, { w: 4, head: 20, cls: 'w4-axis' });
      for (let k = 0; k <= N; k++) {
        const x = xOf(s, k), t = valTxt(s, k), whole = !/\//.test(t), fs = G < 36 ? 18 : G < 60 ? 26 : 30;
        g += `<line class="w4-tick" x1="${x}" y1="${B - (whole ? 16 : 10)}" x2="${x}" y2="${B + (whole ? 16 : 10)}" stroke-width="${whole ? 4 : 3}"/>`;
        if (this.labOn(s, k)) g += `<g data-lab="${k}"><rect class="w2-hit" x="${x - G / 2}" y="${B + 20}" width="${G}" height="${LAB - 8}"/>${W1.textSVG(x, B + 42, t, whole ? fs + 4 : fs, 'w4-t')}</g>`;
      }
      if (s.title) g += W4.txt(W / 2, B + LAB + 18, s.title, W4.fitSize(s.title, W - 40, 26), 'w4-t');
      const H = this.Hh(s);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Line plot">${g}</svg>`;
      ctx.minFs = G < 36 ? 18 : G < 60 ? 26 : 30;  // the number labels stay readable: the band asks for the height they need (tool audit D15)
      size(ctx, W, H);
    },
    add(ctx, k, d) {
      const s = ctx.s, c = (s.cnt[k] || 0) + d;
      if (c < 0) { ctx.toast('No X marks here'); return false; }
      if (c > per(s)) { ctx.toast(`Up to ${per(s)} X marks here`); return false; }
      if (c) s.cnt[k] = c; else { delete s.cnt[k]; delete s.cn[k]; } s.rev.mode = false; s.rev.tot = false;
    },
    parts: '[data-col], [data-lab]',
    partLabel: (ctx, el) => valTxt(ctx.s, +(el.dataset.col || el.dataset.lab)) + ': ' + ((ctx.s.cnt[+(el.dataset.col || el.dataset.lab)]) || 0) + ' X marks',
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-col], .wyt [data-lab]'); return c ? 'c' + (c.dataset.col || c.dataset.lab) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const k = +id.slice(1); if (!(k >= 0 && k <= n(ctx.s))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a count hides; an X or a number is picked; above a number, an X is added
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'), x = el.closest && el.closest('[data-x]'), c = el.closest && el.closest('[data-col]'), l = el.closest && el.closest('[data-lab]');
      if (q) { const k = +q.dataset.q.slice(1); return ctx.act(() => { delete s.cn[k]; ctx.sel = { col: k }; }); }
      if (x || l) { ctx.sel = { col: +(x ? x.dataset.x : l.dataset.lab) }; return ctx.draw(); }
      if (c) { const k = +c.dataset.col; return ctx.act(() => { ctx.sel = { col: k }; return this.add(ctx, k, 1); }); }      // the line plot move: tap above a number adds an X
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const x = el.closest && el.closest('[data-x]'); return x ? { k: +x.dataset.x } : null; },
        over: (ref, p) => p[1] > base(ctx.s) + 10 || p[1] < 0 ? { text: 'Take it away', go: true } : { text: 'Drag it off the plot' },
        drop: (ref, p) => { if (!(p[1] > base(ctx.s) + 10 || p[1] < 0)) return ctx.draw(); ctx.act(() => this.add(ctx, ref.k, -1)); },
        noRing: () => true,
      });
    },
    colC(ctx, k, dy = -60) { return P2S(ctx, xOf(ctx.s, clamp(k, 0, n(ctx.s))), base(ctx.s) + dy); },
    firstX: s => { const k = Object.keys(s.cnt).map(Number).sort((a, b) => a - b)[0]; return k == null ? 0 : k; },
    help: [
      { demo: 'tap', say: 'Tap above a number to add an X.', show: ctx => ({ tap: true, pts: [def.colC(ctx, 1)] }) },
      { demo: 'drag', say: 'Drag an X down off the plot to take it away.', show: ctx => { const k = def.firstX(ctx.s); return { pts: [def.colC(ctx, k, -30), def.colC(ctx, k, 80)] }; } },
      { demo: 'tap', say: 'Tap an X or a number. Its X marks − and + are under the picture.', show: ctx => ({ tap: true, pts: [def.colC(ctx, def.firstX(ctx.s), 50)] }) },
      { demo: 'field', say: 'Which number has the most X marks? Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="mode"]')] }) },
    ],
    tips: ['Each X is one piece of data: read a value from the list, tap above it on the line.',
      'Ask "Which value is the most common? How many more X marks are at 1/2 than at 1/4?"',
      'The gear has From, To and Parts in 1 for halves, quarters or eighths; the X marks stay where they fit.',
      'Tap a number, then Count, to show how many X marks it has.'],
    coach: [
      { at: ctx => { const x = xOf(ctx.s, 1), G = gap(ctx.s); return R2S(ctx, x - G / 2, 20, G, base(ctx.s) - 30); }, say: 'Tap above a number to add an X.', side: 'right' },
      { at: ctx => R2S(ctx, X0 - 20, base(ctx.s) + 20, 100, 64), say: 'Tap a number to pick it.', side: 'below' },
      HELPBTN],
    valTxt, modes,
  };
/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js): tap the number on the line, tap the tallest stack, put the Xs in by tapping */
  const AT = window.AwsajDataTap;
  if (AT) AT.tool(def, c => {
    const { D, P, say, i, n, k: kind } = c, S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), g = () => c.ctx._cells, N = Math.round((D.z - D.a) * D.den), all = Array.from({ length: N + 1 }, (_, k) => k), nc = AT.fresh(D.col, P.col), ks = all.filter(k => D.cnt[k]);
    const nums = () => all.filter(k => g().num(k)).map(k => ({ id: k, r: g().num(k) })), stacks = () => ks.map(k => ({ id: k, r: g().stack(k) }));
    if (/^(\d\. )?(Now )?Find .* on the line/i.test(say) || /^2\. Now find/.test(say)) { const k = D.hot != null ? D.hot : D.cut != null ? D.cut : nc.length === 1 ? +nc[0] : null; if (k != null) return { ask: `${S.slice(0, /^\d\.$/.test(AT.plain(S[0])) ? 2 : 1).join(' ')} Tap it.`, cand: nums, ans: [k], hint: 'Read the numbers under the line.' }; }
    if (kind === 'draw' && i && i < n - 1) { const h = Object.keys(D.cnt).filter(k => !(P.cnt || {})[k]), k = h[0], X = D.cnt[k]; if (!k || c.m > 1 || X > 8) return false; const b = JSON.parse(JSON.stringify(P)); delete b.num; delete b.col; return { ask: `${S[0]} Tap above it to draw ${X === 1 ? '1 X' : X + ' Xs'}.`, dm: b, add: { to: X, max: X + 2, set: (E, m) => { E.cnt = Object.assign({}, E.cnt); if (m) E.cnt[k] = m; else delete E.cnt[k]; }, at: () => g().stack(+k, Math.max(3, X)) } }; }
    { const m = say.match(/^(\d\. )?Count(?: (.*?))?: ([\d, .]*?)(\d+)\.(.*)$/); if (m && +m[4] && /1, 2|^$/.test(m[3])) { const w = m[2] || 'every X'; return { ask: `${m[1] || ''}Count ${w}. ${/2/.test(m[4]) || +m[4] !== 1 ? 'There are' : 'There is'} [[${m[4]}]].${S.length > 1 && m[5].trim() ? ' ' + S[S.length - 1] : ''}`, hint: 'Touch each X as you count.' }; } }
    if (/^There (are|is) \d+( in all)?\.$/.test(say) && i && /^(\d\. )?Count/.test(c.all[i - 1])) return false;
    if (/^The tallest stack has|^(\d\. )?Look for the tallest stack/.test(say) && Object.keys(D.col || {}).length === 1) return { ask: `${/^\d\. /.test(say) ? say.slice(0, 3) : ''}Which stack is the tallest? Tap it.`, cand: stacks, ans: Object.keys(D.col), dm: Object.assign({}, P, { col: {}, num: {} }), hint: 'Look for the most Xs.' };
    { const m = say.match(/^(\d\. )?The (longest|tallest|heaviest|shortest|lightest|greatest|smallest)\b/); if (m && nc.length === 1 && kind !== 'most') { const up = /long|tall|heav|great/.test(m[2]); return { ask: `${m[1] || ''}Which ${/great|small/.test(m[2]) ? 'number' : 'one'} is the ${m[2]}? Tap its number.`, cand: () => ks.map(k => ({ id: k, r: g().num(k) })), ans: nc, hint: `Look at the ${up ? 'last' : 'first'} X on the line.` }; } }
    const q = AT.boxes(c.html, (w, a) => a && /^(yes|no|true|false)$/i.test(w) ? /yes|no/i.test(w) ? ['Yes', 'No'] : ['True', 'False'] : null); return q ? { ask: q } : null;
  });
/*END TRY*/
  TK.define(def);
})();
