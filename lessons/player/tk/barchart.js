/* Kit tool: bar graph and picture graph (keys barchart, bargraph, pictogram; the key picturegraph opens the Picture graph
   tool now, tk/picturegraph.js, tools audit 18 Dec). Set-up keys as before:
   { cats (or categories, labels), vals (or values; "?" = a bar to find), vals2 (or values2: double bars), series: [2 names],
   step, max, axis (the y-axis title), xlabel, title, showValues, mode: 'picture', key (each picture =), unit, icon, hideKey,
   answers: [values of the ? bars in order] }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a bar's top (a picture row's end) to its number; tap a
   ? bar to show it; tap a bar to pick it (its − / + under the picture; tap 2 bars to compare: "How many more?" a ?); tap
   the key's ? to show it; tap the graph to stop comparing. Under the picture: the picked bar − / +, Bars | Pictures.
   Behind the gear: Show the numbers, Scale step − / + (bars), Each picture − / + (pictures), All to 0, Stop comparing.
   Readings: Total and How many more? (a ? until shown). Show steps: read the scale, each ? bar, then the total. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, clamp, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 900, X0 = 130, X1 = 870;
  const COLS2 = ['#3b7dd8', '#f28c28'];
  const fin = Number.isFinite;
  const niceStep = m => [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].find(s => m / s <= 10) || 1000;
  const numOrQ = v => W4.isQ(v) ? '?' : (fin(num(v, NaN)) ? num(v) : 0);
  const val = (s, k, i) => { const a = k ? s.B : s.A; if (!a) return NaN; const v = a[i]; return v === '?' ? (k ? s.ans2 : s.ans)[i] : v; };
  const isQb = (s, k, i) => ((k ? s.B : s.A) || [])[i] === '?';
  const dual = s => Array.isArray(s.B);
  const total = s => s.cats.reduce((t, _, i) => t + (fin(val(s, 0, i)) ? val(s, 0, i) : 0) + (dual(s) && fin(val(s, 1, i)) ? val(s, 1, i) : 0), 0);
  const top = s => (s.title ? 1 : 0) + (dual(s) ? 1 : 0);
  const Y0 = s => 44 + 34 * top(s), Y1 = s => Y0(s) + 380;
  const yOf = (s, v) => Y1(s) - (v / s.max) * (Y1(s) - Y0(s));
  const snapB = s => s.step >= 10 ? s.step / 2 : 1;
  const sname = (s, k) => (s.series[k] || (k ? 'B' : 'A'));
  const bname = (s, k, i) => s.cats[i] + (dual(s) ? ' (' + sname(s, k) + ')' : '');
  const maxPics = s => Math.max(1, Math.ceil(s.max / s.key - 1e-9), ...s.cats.map((_, i) => fin(val(s, 0, i)) ? Math.ceil(val(s, 0, i) / s.key - 1e-9) : 0));
  const PX0s = s => clamp(40 + Math.max(...s.cats.map(c => String(c).length)) * 15, 120, 230);
  const PS = s => clamp(Math.floor((W - PX0s(s) - 70) / Math.max(5, maxPics(s)) - 6), 40, 64);
  const PW = s => Math.max(560, PX0s(s) + 8 + Math.max(5, maxPics(s)) * (PS(s) + 6) + 80);
  const picUnit = s => s.key % 4 === 0 && s.key >= 4 ? s.key / 4 : s.key % 2 === 0 ? s.key / 2 : s.key;
/*DM*/
  /* ---------------- AwsajDataQ (Tim, 22 Dec): the questions asked about data, worked out for the bar graph, picture graph,
     table and tally chart (their own Show me draws the same step in its own picture). plan(M, I) -> { kind, eq, L: [{ say, D }] }
     or null. M: { cats, A, B (second series or null), series, view: 'bar' | 'pic' | 'table' | 'tally', key, step, icon }.
     D (what the step shows; k_i = series_category): col { k_i: 'o' | 'g' | 'p' }, dim, lab { k_i: 1 } the value, guide [k_i] a line
     from the bar's top to the scale, runs [k_i] counted by the key (or in 5s), gap [p, q, text] both lined up and the
     difference, line N, ring [k_i], level m, set { k_i: value } (a bar being drawn), key, foot { t, c }. */
  const SM = window.AwsajSM;
  if (SM && !window.AwsajDataQ) window.AwsajDataQ = (() => {
    const { y, o, g, a } = SM, E = TK.EQ, cap = t => t.charAt(0).toUpperCase() + t.slice(1), r3 = v => +v.toFixed(3), nf = v => r3(v).toLocaleString('en-US'), op = t => `<span class="eq-op">${esc(t)}</span>`, hd = t => op(t) + op('=');
    const cols = ['o', 'g', 'p'], pc = { o, g, p: x => `<span class="dm-p">${esc(x)}</span>` };
    const rx = c => { const l = SM.lower(c), stem = l.length > 3 ? l.replace(/(es|s)$/, '') : l; return new RegExp('(^|[^a-z0-9])' + stem.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + (l.length < 3 || /\d$/.test(l) ? '(?![a-z0-9])' : l.length === 3 && /^[a-z]+$/.test(l) && /^(mon|tue|wed|thu|fri|sat|sun|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)$/.test(l) ? '' : '(?:s|es)?(?![a-z])')); };
    const listN = (v, by) => { const L = []; for (let k = by; k <= v + 1e-9; k = r3(k + by)) L.push(k); if (!L.length || r3(L[L.length - 1]) !== r3(v)) L.push(v); const S = L.map(nf); return S.length > 8 ? `${S.slice(0, 3).join(', ')} ... ${S[S.length - 1]}` : S.join(', '); };
    const five = n => { const L = []; for (let k = 5; k <= n; k += 5) L.push(k); for (let k = L.length * 5 + 1; k <= n; k++) L.push(k); return L.length > 9 ? `${L.slice(0, 3).join(', ')} ... ${n}` : L.join(', '); };
    const plan = (M, I) => planA(M, I) || planQ(M, I);
    function planA(M, I) {
      if (!I || !M.cats.length) return null;
      const C = M.cats, two = !!M.B, V = id => (+id[0] ? M.B : M.A)[+id.slice(2)], N = C.length, view = M.view, bar = view === 'bar', pic = view === 'pic', tab = view === 'table';
      const Q0 = I.text.replace(/^.{0,70}?★+\s*/, '').replace(/([?.]) Circle\.(?= |$)/, '$1'), cut = Math.max(Q0.lastIndexOf('?'), Q0.search(/\.(?=[^.]*$)/)), q = SM.lower(cut > 8 ? Q0.slice(0, cut + 1) : Q0), full = SM.lower(Q0), ANS = SM.lower(I.answer), near = I.exact ? ANS : SM.lower([I.answer].concat(I.how, I.tp).join(' ; '));
      const nums = TK.numsIn(near.replace(I.exact ? /^$/ : /(\d)\.(?=\d+ ?[a-z:])/g, '$1. ')), okN = v => nums.some(n => Math.abs(n - v) < 1e-6), okS = c => rx(c).test(near), clean = near.replace(/\(.*?\)/g, '');
      const nm = id => C[+id.slice(2)] + (two && M.series.length ? ` (${M.series[+id[0]]})` : ''), noun = (() => { const m = q.match(/how many (?!more|fewer|did|were|was|in\b|are|there)([a-z-]+)/); return m && /s$|children|people/.test(m[1]) ? ' ' + m[1] : ''; })(), un = v => nf(v) + (v === 1 ? '' : noun);
      const mention = t => { const L = []; C.forEach((c, i) => { const m = t.search(rx(c)); if (m >= 0) L.push([m, i]); }); return L.sort((p, z) => p[0] - z[0]).map(x => x[1]); }, serOf = t => { const L = two ? M.series.map((s, k) => [t.search(rx(s)), k]).filter(x => x[0] >= 0).sort((p, z) => p[0] - z[0]).map(x => x[1]) : [0]; return L; };
      const Dn = (...X) => Object.assign({}, ...X), K = pic ? { key: 1 } : {}, ic = M.icon || 'circle', ids = C.map((_, i) => '0_' + i);
      const between = v => { const s = M.step; if (!bar || !s || Math.abs(v / s - Math.round(v / s)) < 1e-6) return ''; const lo = Math.floor(v / s) * s, half = Math.abs(v - lo - s / 2) < 1e-6; return ` It is ${half ? 'halfway ' : ''}between ${nf(lo)} and ${nf(lo + s)}.`; };
      const tick = v => pic ? `count in ${nf(M.key)}s: ` + listN(v, M.key) : five(v);
      const show = (L, upto) => { const D = { col: {}, lab: {}, guide: [], runs: [] }; L.slice(0, upto).forEach((id, j) => { D.col[id] = cols[j % 3]; D.lab[id] = 1; D.guide.push(id); D.runs.push(id); }); return Object.assign(D, K); };
      // one amount read inside a longer question
      const rd = (id, j, L) => { const v = V(id), c = pc[cols[j % 3]]; return { say: bar ? `The ${nm(id)} bar goes up to ${c(nf(v))}.${between(v)}` : tab ? `Find ${nm(id)}: ${c(nf(v))}.` : v ? `${nm(id)}: ${tick(v)}. That is ${c(nf(v))}.` : `${nm(id)} has ${c('0')}.`, D: show(L, j + 1) }; };
      const keyStep = () => pic && M.key > 1 ? { say: `Look at the key. 1 ${ic} is ${y(nf(M.key))}.`, D: { key: 2 } } : null;
      const read = id => { const v = V(id), D1 = { col: { [id]: 'o' } }, F = { say: `${nm(id)}: ${a(un(v))}.` + SM.end(bar ? 'The top of the bar shows how many.' : pic ? `Each ${ic} is ${nf(M.key)}.` : tab ? 'The number in this row is how many.' : 'Each gate is 5. Each single mark is 1.', `${cap(nm(id))} is <b>${nf(v)}</b>.`), D: Dn(show([id], 1), K, { foot: { t: `${nm(id)}: ${nf(v)}`, c: 'a' } }) };
        return bar ? [{ say: `Find the ${o(nm(id))} bar.`, D: D1 }, { say: v ? `Start at the top of the bar. Go along to the scale.${between(v)}` : 'There is no bar. It stays at 0.', D: Dn(D1, { guide: [id] }) }, F]
          : pic ? [keyStep(), { say: `Find the ${o(nm(id))} row.`, D: Dn(D1, K) }, { say: v ? `${cap(tick(v))}.${v % M.key ? ` The part ${ic} is ${nf(v % M.key)}.` : ''}` : 'There are no pictures in this row.', D: Dn(D1, K, { runs: [id] }) }, F]
            : tab ? [{ say: `Find the row ${o(C[+id.slice(2)])}.`, D: { row: +id.slice(2) } }, two && { say: `Go along to the column ${g(M.series[+id[0]])}.`, D: { row: +id.slice(2), colh: +id[0] } }, F]
              : [{ say: `Find the row ${o(nm(id))}.`, D: D1 }, { say: v ? `${v < 5 ? 'Count the marks' : v % 5 ? 'Count in 5s, then in 1s' : 'Count in 5s'}: ${o(five(v))}.` : 'There are no marks.', D: Dn(D1, { runs: [id] }) }, F]; };
      const more = (p, z) => { if (V(p) < V(z)) [p, z] = [z, p]; const d = r3(V(p) - V(z)), D = show([p, z], 2), eqn = `${nf(V(p))} − ${nf(V(z))} = `; return { res: d, L: [keyStep(), rd(p, 0, [p, z]), rd(z, 1, [p, z]), { say: bar ? 'Line up the 2 tops. The gap is how many more.' : tab || M.view === 'tally' && V(z) % 5 && Math.floor(V(p) / 5) !== Math.floor(V(z) / 5) ? `How many more? Take the small number from the big number.` : 'Line up the 2 rows. The extra part is how many more.', D: Dn(D, { gap: [p, z, '?'] }) }, { say: `${eqn}${a(nf(d) + ' more')}.` + SM.end('The difference is what one has and the other does not.', `${cap(nm(p))} has <b>${nf(d)}</b> more.`), D: Dn(D, { gap: [p, z, nf(d)], foot: { t: eqn + nf(d), c: 'a' } }) }], eq: d1 => `${E.g(nf(V(p)))}${E.op('-')}${E.g(nf(V(z)))}${op('=')}${E.a(nf(d), d1)}` }; };
      const add = L => { const t = r3(L.reduce((s, id) => s + V(id), 0)), D = show(L, 99), ex = L.map(id => nf(V(id))).join(' + '), F = { say: `Add them: ${ex} = ${a(un(t))}.` + SM.end('In all means add every part.', `There are <b>${nf(t)}</b> in all.`), D: Dn(D, { foot: { t: L.length < 7 ? `${ex} = ${nf(t)}` : `Total: ${nf(t)}`, c: 'a' } }) };
        const R = L.length <= (pic && M.key > 1 ? 3 : 4) ? L.map((id, j) => rd(id, j, L)) : (() => { const h = Math.ceil(L.length / 2), S = (p, z) => L.slice(p, z).map(id => `${nm(id)} ${nf(V(id))}`).join(', '); return [{ say: `Read each one: ${o(S(0, h))}.`, D: show(L, h) }, { say: `Then: ${g(S(h, 99))}.`, D: D }]; })();
        return { res: t, L: [keyStep()].concat(R, F), eq: d => L.length < 6 ? L.map(id => E.g(nf(V(id)))).join(E.op('+')) + op('=') + E.a(nf(t), d) : `${hd('Total')}${E.a(nf(t), d)}` }; };
      const out = (kind, R) => { const L = R.L.filter(Boolean); return L.length < 2 || L.length > 6 ? null : { kind, eq: R.eq, L }; };
      if (C.some((_, i) => M.A[i] == null || !fin(M.A[i])) && !/draw|complete/.test(q)) { const m = mention(q); if (m.length !== 1 || !fin(M.A[m[0]])) return null; }

      /* the mean: all together, then shared equally */
      if (/\bmean\b/.test(full) && !(new Set(M.A).size < 2 && /\btotal\b/.test(full) && !/third|missing|\bgame \d/.test(full))) { if (two || !bar || C.some((_, i) => !fin(M.A[i])) || new Set(M.A).size < 2) return null; const t = r3(M.A.reduce((p, z) => p + z, 0)), m = r3(t / N); if (!okN(m)) return null; const lab = {}; ids.forEach(i => { lab[i] = 1; });
        return out('mean', { eq: d => `${hd('Mean')}${E.a(nf(m), d)}`, L: [{ say: `Show the ${N} numbers: ${y(M.A.map(nf).join(', '))}.`, D: { lab } }, { say: `Put them all together: ${M.A.map(nf).join(' + ')} = ${o(nf(t))}.`, D: { lab, all: 1, foot: { t: `Total: ${nf(t)}`, c: 'o' } } }, { say: `Share it equally into ${N} bars: ${nf(t)} ÷ ${N}.`, D: { level: m, set: Object.fromEntries(ids.map(i => [i, m])), foot: { t: `${nf(t)} ÷ ${N} = ?`, c: 'n' } } }, { say: `Each bar is ${a(nf(m))}.` + SM.end('The mean is the equal share.', `The mean is <b>${nf(m)}</b>.`), D: { level: m, set: Object.fromEntries(ids.map(i => [i, m])), lab, foot: { t: `${nf(t)} ÷ ${N} = ${nf(m)}`, c: 'a' } } }] }); }
      if (/median|\bkey is|which key|both grades|third number|what is missing|scale goes from 0|better|what is the scale|(?:timetable|schedule)/.test(q)) return null;

      /* draw the graph: each bar grows, each picture or mark is put in */
      const drawQ = /\b(draw|shade|complete|make a (?:tally|picture|bar)|show the data)\b/.test(q) && !/is \w+ right|true or false|how many more/.test(q), countQ = /count the (tally|animals|shapes|marks)/.test(q) && /write the total|complete the table|totals/.test(full) || /^read the (picture|bar|block)|^count the (circles|blocks)/.test(q) && !nums.length;
      // one bar or row to draw: the others are given
      if (drawQ && !two) { const m = mention(q), n = (q.replace(/scale .*? in \ds|1 (?:circle|square|star) = \d+/g, '').match(/\d+/g) || []).map(Number); if (m.length === 1 && n.length === 1 && N > 0 && (C.every((_, i) => i === m[0] || M.A[i] > 0) || N === 1) && (N > 1 || !/tally marks for/.test(q))) { const i = m[0], v = n[0], id = ids[i], S0 = { set: { [id]: 0 }, col: { [id]: 'o' } }, S1 = { set: { [id]: v }, col: { [id]: 'o' }, lab: { [id]: 1 }, runs: [id], guide: bar ? [id] : [] }, c = pic ? v / M.key : v; if (I.exact && !nums.length || !(okN(v) || okN(c) || between(v) && between(v).match(/\d+/g).every(z => okN(+z)))) return null;
        return out('draw', { eq: d => `${hd(C[i])}${E.a(nf(v), d)}`, L: [{ say: `${cap(C[i])} needs ${y(nf(v))}.${bar && M.step > 1 ? ` Each line on the scale is ${nf(M.step)}.` : ''}`, D: Dn(K, S0) }, bar ? { say: `Find ${nf(v)} on the scale.${between(v)}`, D: Dn(S0, { line: v }) } : { say: `Put them in one at a time. Stop at ${nf(v)}.`, D: Dn(K, S1) }, { say: bar ? `Draw the bar from 0 up to ${a(nf(v))}.` : `${pic && M.key > 1 ? `${nf(v)} ÷ ${nf(M.key)} = ${a(nf(c) + ' ' + ic + (c === 1 ? '' : 's'))}` : `${cap(C[i])} has ${a(nf(v))}`}.`, D: Dn(K, S1) }].map((x, j, L) => j < L.length - 1 ? x : { say: x.say + SM.end(bar ? 'The top of the bar must be level with the number.' : pic ? `Each ${ic} is ${nf(M.key)}.` : tab ? 'The table shows the number.' : 'We count every mark one time.', `The ${C[i]} ${bar ? 'bar' : 'row'} shows <b>${nf(v)}</b>.`), D: x.D }) }); } }
      if (pic && /what does 1|1 \w+ stand for\?/.test(q)) { const m = mention(q), n = (q.match(/\d+/g) || []).map(Number); const i = m[0]; if (m.length !== 1 || !n.includes(M.A[i]) || !okN(M.key)) return null; const c = M.A[i] / M.key, id = ids[i]; if (!Number.isInteger(c)) return null;
        return out('key', { eq: d => `${hd('1 ' + ic)}${E.a(nf(M.key), d)}`, L: [{ say: `${cap(C[i])} has ${y(nf(M.A[i]))}. Count its ${ic}s: ${o(c)}.`, D: { key: 3, col: { [id]: 'o' }, runs1: [id] } }, { say: `Share ${nf(M.A[i])} into ${c} ${ic}s: ${nf(M.A[i])} ÷ ${c}.`, D: { key: 3, col: { [id]: 'o' }, runs1: [id], foot: { t: `${nf(M.A[i])} ÷ ${c} = ?`, c: 'n' } } }, { say: `1 ${ic} stands for ${a(nf(M.key))}.` + SM.end(`${c} × ${nf(M.key)} = ${nf(M.A[i])}.`, `1 ${ic} is <b>${nf(M.key)}</b>.`), D: { key: 2, col: { [id]: 'o' }, runs: [id], foot: { t: `${nf(M.A[i])} ÷ ${c} = ${nf(M.key)}`, c: 'a' } } }] }); }
      if ((drawQ || countQ) && !two && N <= 8) { const src = full.slice(q.length - 40 > 0 ? 0 : 0), W = C.map((c, i) => { const e = SM.lower(c).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), ms = [...src.matchAll(new RegExp(e + '\\s*:?\\s*(\\d+)(?!\\d)', 'g'))]; let v = ms.length && !/\d/.test(c) ? +ms[0][1] : NaN; if (ms.length && I.exact && nums.length >= N && String(ms[0][1]).startsWith(String(nums[i])) && !pic) v = nums[i]; if (v > 9999 && I.exact) { const mm = near.match(new RegExp(e + 's?\\s*:?\\s*(\\d+)')); if (mm) v = +mm[1]; } return M.A[i] ? M.A[i] : fin(v) ? v : (() => { const m = near.match(new RegExp(e + 's?\\s*:?\\s*(\\d+)')); return m && (!pic || M.key === 1) ? +m[1] : M.A[i]; })(); });
        if (W.some(v => !fin(v)) || !W.some(v => v)) return null; const cnt = W.map(v => pic ? v / M.key : v), asN = v => { const w = Math.floor(v); return v === w ? nf(v) : w ? `${w} and a half` : 'half'; };
        if (pic && cnt.some(v => v % 0.5)) return null; const noA = countQ && !drawQ && !nums.length, halfOk = v => noA || okN(Math.floor(v)) || v < 1 && /half/.test(near); if (I.exact ? !cnt.every((v, i) => halfOk(v) || okN(W[i])) : !cnt.some(v => halfOk(v))) return null;
        const only = countQ && !drawQ, set = n => Object.fromEntries(ids.map((id, i) => [id, i < n ? W[i] : only ? W[i] : 0])), f = (n, last) => Dn({ set: set(n), col: n && n <= N ? { [ids[n - 1]]: 'o' } : {}, lab: Object.fromEntries(ids.slice(0, n).map(id => [id, 1])), runs: n ? [ids[n - 1]] : [], guide: bar && n ? [ids[n - 1]] : [] }, K, last ? { foot: null, col: {}, runs: [], guide: [] } : {}), pl = v => ` ${ic}${v === 1 || v === 0.5 ? '' : ic === 'box' ? 'es' : 's'}`;
        const s1 = (i, big) => bar ? `${C[i]}: ${only ? 'the bar goes' : 'draw the bar'} up to ${o(nf(W[i]))}.${big ? between(W[i]) : ''}` : pic ? `${C[i]}: ${M.key > 1 ? `${nf(W[i])} ÷ ${nf(M.key)} = ` : ''}${o(asN(cnt[i]) + pl(cnt[i]))}.` : tab ? `${C[i]}: ${o(nf(W[i]))}.` : !W[i] ? `${C[i]}: no marks. That is ${o('0')}.` : `${C[i]}: ${only ? 'count' : 'draw'} ${five(W[i])}. That is ${o(nf(W[i]))}.`;
        const g2 = N > 4 ? 2 : 1, st = [{ say: bar ? (M.step > 1 ? `Look at the scale. Each line is ${y(nf(M.step))} more.` : 'Look at the scale. Each line is 1 more.') : pic ? `Look at the key. 1 ${ic} is ${y(nf(M.key))}.` : tab ? 'Count each kind. Write the number in its row.' : 'Each gate is 5. Each single mark is 1.', D: Dn(f(0), pic ? { key: 2 } : {}) }];
        for (let i = 0; i < N; i += g2) st.push({ say: Array.from({ length: Math.min(g2, N - i) }, (_, j) => s1(i + j, g2 === 1)).join(' '), D: Dn(f(Math.min(N, i + g2)), g2 > 1 ? { col: Object.fromEntries(ids.slice(i, i + g2).map(x => [x, 'o'])), runs: ids.slice(i, i + g2), guide: bar ? ids.slice(i, i + g2) : [] } : {}) });
        const F = C.map((c, i) => `${c}${/^[\d ./]+$/.test(c) ? ':' : ''} ${pic ? asN(cnt[i]) : nf(W[i])}`).join(', '); st.push({ say: `${only ? 'The totals are' : 'It is done'}: ${a(F)}.` + SM.end(bar ? 'Each bar stops at its number.' : pic ? `Each ${ic} is ${nf(M.key)}.` : 'Each row shows its own number.', `Each ${bar ? 'bar' : 'row'} shows <b>how many</b>.`), D: f(N, 1) });
        return out('draw', { L: st, eq: d => `${op(only ? 'Totals:' : pic ? 'Draw' : bar ? 'Draw the bars' : 'Fill in')}${only ? E.a(W.map(nf).join(', '), d) : E.g(C.slice(0, 5).join(', '))}` }); }

      /* one question -> its steps */
      const ask = (t, strict) => { const m = mention(t), S = serOf(t), sk = S.length ? S[0] : null, id = (i, k) => `${k == null ? 0 : k}_${i}`, all = two ? (sk == null ? null : S.length > 1 ? null : C.map((_, i) => id(i, sk))) : ids, tot = L => r3(L.reduce((s, z) => s + V(z), 0));
        if (/how many (?:more|fewer)|how much (?:more|warmer|colder|longer|taller|less|shorter)|difference/.test(t)) { let P = null; if (m.length === 2 && (!two || S.length === 1)) P = [id(m[0], sk), id(m[1], sk)]; else if (two && m.length === 1 && S.length !== 1) P = [id(m[0], 0), id(m[0], 1)]; if (!P) { const hi = /most|biggest|greatest/.test(t) && /least|fewest|smallest/.test(t); if (hi && all) { const v = all.map(V); P = [all[v.indexOf(Math.max(...v))], all[v.indexOf(Math.min(...v))]]; } } if (!P) return null; const R = more(...P); return okN(R.res) ? { kind: 'more', R } : null; }
        if (m.length === 2 && !two && /more .* or |which .* more/.test(t)) { const X = m.map(i => id(i, 0)), h = V(X[0]) > V(X[1]) ? 0 : 1; if (V(X[0]) === V(X[1]) || !okS(C[m[h]])) return null; const D = show(X, 2); return { kind: 'most', R: { res: C[m[h]], eq: d => `${hd('More')}${E.a(C[m[h]], d)}`, L: [rd(X[0], 0, X), rd(X[1], 1, X), { say: `${nf(V(X[h]))} is more than ${nf(V(X[1 - h]))}. There are more ${a((t.match(new RegExp(SM.lower(C[m[h]]) + '(?:e?s)?')) || [C[m[h]]])[0])}.` + SM.end('We compare the two numbers.', `${nf(V(X[h]))} is <b>more</b> than ${nf(V(X[1 - h]))}.`), D: Dn(D, { ring: [X[h]], foot: { t: C[m[h]], c: 'a' } }) }] } }; }
        const pop = /\b(most|greatest|biggest|tallest|highest|longest|heaviest|warmest|hottest)\b|\b(least|fewest|smallest|shortest|lowest|lightest|coldest|fastest|faster|winner)\b/.exec(t);
        if (pop && !/how many (?!children|people)/.test(t.replace(/which .*/, '')) && all) { const hi = !!pop[1], vs = all.map(V); let k = vs.indexOf(hi ? Math.max(...vs) : Math.min(...vs)); if (vs.filter(v => v === vs[k]).length > 1) return null; const z = all[k]; if (!okS(C[k])) return null; const lab = Object.fromEntries(all.map(x => [x, 1]));
          return { kind: 'most', R: { res: C[k], eq: d => `${hd(hi ? 'The most' : 'The least')}${E.a(C[k], d)}`, L: [{ say: bar ? `Look at all the bars. ${hi ? 'The tallest bar has the most.' : 'The shortest bar has the least.'}` : pic ? `Look at all the rows. ${hi ? 'The longest row has the most.' : 'The shortest row has the least.'}` : `Look at all the numbers. Find the ${hi ? 'greatest' : 'smallest'} number.`, D: Dn(K, { lab }) }, { say: `${hi ? 'The greatest' : 'The smallest'} is ${o(nf(vs[k]))}.`, D: Dn(K, { lab, col: { [z]: 'o' }, guide: [z] }) }, { say: `It is ${a(C[k])}.` + SM.end(/fast|winner/.test(t) ? 'The fastest takes the least time.' : `${nf(vs[k])} is ${hi ? 'more' : 'less'} than all the others.`, `<b>${cap(C[k])}</b> has the ${hi ? 'most' : 'least'}.`), D: Dn(K, { lab, col: { [z]: 'o' }, ring: [z], guide: [z], foot: { t: C[k], c: 'a' } }) }] } }; }
        const cn = t.match(/^\W*(?:.*\. )?count the [a-z ]+ (?:that are|who write|with) (\d+)/); if (cn && all) { const n = +cn[1], H = all.filter(z => V(z) === n); if (!H.length || !okN(H.length)) return null; const lab = Object.fromEntries(all.map(x => [x, 1])), nam = H.map(z => C[+z.slice(2)]).join(', '); return { kind: 'which', R: { res: H.length, eq: d => `${hd('How many ' + n + 's')}${E.a(H.length, d)}`, L: [{ say: `Look for ${y(n)} in each row.`, D: Dn(K, { lab }) }, { say: `These have ${n}: ${o(nam)}.`, D: Dn(K, { lab, ring: H, col: Object.fromEntries(H.map(z => [z, 'o'])) }) }, { say: `Count them. There are ${a(H.length)}.` + SM.end('We count the rows, not the numbers.', `<b>${H.length}</b> of them are ${n}.`), D: Dn(K, { lab, ring: H, col: Object.fromEntries(H.map(z => [z, 'o'])), foot: { t: `${H.length}`, c: 'a' } }) }] } }; }
        const ov = t.match(/(?:more|fewer|less|greater) than (\d+)/); if (ov && all && !m.length) { const n = +ov[1], up = /more|greater/.test(ov[0]), H = all.filter(z => up ? V(z) > n : V(z) < n); if (!H.length || !all.every((z, i) => okS(C[i]) === H.includes(z) || !I.exact)) return null; const lab = Object.fromEntries(all.map(x => [x, 1])), nam = H.map(z => C[+z.slice(2)]).join(' and ');
          return { kind: 'over', R: { res: nam, eq: d => `${hd((up ? 'More than ' : 'Less than ') + n)}${E.a(nam, d)}`, L: [{ say: `Read each number.`, D: Dn(K, { lab }) }, { say: `Find the ones ${up ? 'above' : 'under'} ${y(n)}. ${n} itself does not count.`, D: Dn(K, { lab, line: n }) }, { say: `It is ${a(nam)}.` + SM.end(H.map(z => nf(V(z))).join(' and ') + (H.length > 1 ? ' are ' : ' is ') + `${up ? 'more' : 'less'} than ${n}.`, `<b>${nam}</b> ${H.length > 1 ? 'have' : 'has'} ${up ? 'more' : 'less'} than ${n}.`), D: Dn(K, { lab, line: n, ring: H, col: Object.fromEntries(H.map(z => [z, 'o'])) }) }] } }; }
        const eqv = t.match(/which .*?\b(\d+)\b/); if (eqv && all && !m.length) { const H = all.filter(z => V(z) === +eqv[1]); if (H.length === 1 && okS(nm(H[0]))) { const z = H[0], n = +eqv[1]; return { kind: 'which', R: { res: C[+z.slice(2)], eq: d => `${hd('Has ' + n)}${E.a(C[+z.slice(2)], d)}`, L: [{ say: `We look for ${y(n)}.`, D: Dn(K, { line: n }) }, { say: `Which one stops at ${n}? It is ${a(C[+z.slice(2)])}.` + SM.end(`${C[+z.slice(2)]} is ${n}.`, `<b>${cap(C[+z.slice(2)])}</b> has ${n}.`), D: Dn(K, { line: n, lab: { [z]: 1 }, col: { [z]: 'o' }, guide: [z], ring: [z] }) }] } }; } }
        if (two && !m.length && S.length === 2 && /more (\w+) than/.test(t)) { const p = S[0], z = S[1], H = C.map((_, i) => i).filter(i => V(id(i, p)) > V(id(i, z))); if (!H.length || !C.every((c, i) => okS(c) === H.includes(i))) return null; const lab = {}; C.forEach((_, i) => { lab[id(i, 0)] = lab[id(i, 1)] = 1; }); const nam = H.map(i => C[i]).join(' and '), sp = M.series[p], sz = M.series[z];
          return { kind: 'over', R: { res: nam, eq: d => `${hd(`More ${sp}`)}${E.a(nam, d)}`, L: [{ say: `Look at the 2 numbers for each one: ${o(sp)} and ${g(sz)}.`, D: { lab } }].concat(C.length <= 4 ? C.map((c, i) => ({ say: `${c}: ${o(nf(V(id(i, p))))} and ${g(nf(V(id(i, z))))}. ${H.includes(i) ? `More ${sp}.` : `Not more ${sp}.`}`, D: { lab, row: i, col: { [id(i, p)]: 'o', [id(i, z)]: 'g' } } })) : [], { say: `It is ${a(nam)}.` + SM.end(`We need the first number to be greater.`, `<b>${nam}</b>: more ${sp}.`), D: { lab, ring: H.map(i => id(i, p)), col: Object.fromEntries(H.map(i => [id(i, p), 'o'])), foot: { t: nam, c: 'a' } } }) } }; }
        if (two && /difference of (\d+)/.test(t) && !m.length) { const n = +t.match(/difference of (\d+)/)[1], H = C.map((_, i) => i).filter(i => Math.abs(V(id(i, 0)) - V(id(i, 1))) === n); if (H.length !== 1 || !okS(C[H[0]])) return null; const X = more(id(H[0], 0), id(H[0], 1)); void X; return null; }
        if (m.length >= 2 && (!two || S.length === 1) && /\b(and|or|together|in all|altogether)\b/.test(t)) { const L = m.map(i => id(i, sk)); if (okN(tot(L))) { const R = add(L); return { kind: 'add', R }; } }
        if (two && m.length === 1 && S.length !== 1 && /in all|total|altogether|together|how many (children|people|students)/.test(t)) { const L = [id(m[0], 0), id(m[0], 1)]; if (okN(tot(L))) return { kind: 'add', R: add(L) }; }
        if (m.length === 1 && /how many|find|how much|what|read|number|write/.test(t) && !/in all|total|altogether/.test(t) || m.length === 1 && strict === 0) { const z = id(m[0], sk); if (two && S.length !== 1) return null; if (!okN(V(z))) return null; return { kind: 'read', R: { res: V(z), L: read(z), eq: d => `${hd(nm(z))}${E.a(nf(V(z)), d)}` } }; }
        if (/in all|\btotal\b|altogether|voted|how many .* are there|how many .* are in the|all the/.test(t) && all && okN(tot(all)) && N > 1) return { kind: 'total', R: add(all) };
        if (N === 1 && !two && okN(M.A[0]) && /how many|count|find|read/.test(t)) return { kind: 'read', R: { res: M.A[0], L: read('0_0'), eq: d => `${hd(nm('0_0'))}${E.a(nf(M.A[0]), d)}` } };
        return null; };

      /* a claim: read it, then say True or False */
      const yn = (I.answer.match(/^\s*(?:circle )?(true|false|yes|no)\b/i) || (!I.exact && I.how.join(' ').match(/circle (true|false|yes|no)\b/i)) || [])[1], tfQ = /true or false|is \w+ right|circle (?:true|yes)|true false\b|yes no\b/.test(full) || I.claim && /wrong|right/.test(q);
      if (tfQ) { const c = I.claim ? SM.lower(I.claim.say) : (full.match(/\b[a-z]+ says (?:that )?([^.“"”]+)\./) || [])[1] ? full.match(/\b[a-z]+ says (?:that )?([^.“"”]+)\./)[1] : (full.match(/true or false\?\s*(.*?\.)/) || [])[1]; if (!c || !yn) return null; const m = mention(c), S = serOf(c), sk = S.length === 1 ? S[0] : two ? null : 0, n = (c.match(/\d+/g) || []).map(Number), is = /true|yes/i.test(yn); if (pic && /1 (circle|square|star|picture) (stands for|=|is)/.test(c)) { const k0 = +(c.match(/(?:stands for|=|is) (\d+)/) || [])[1]; if (!k0 || (k0 === M.key) !== is) return null; const W = cap(yn.toLowerCase()); return out('claim', { eq: d => `${op('Is it true?')}${E.a(W, d)}`, L: [{ say: `The claim: 1 ${ic} is ${y(k0)}. Look at the key.`, D: { key: 1 } }, { say: `The key says 1 ${ic} is ${o(nf(M.key))}.`, D: { key: 2 } }, { say: `${nf(M.key)} is ${is ? '' : 'not '}${k0}. ${a(W)}.` + SM.end('The key tells how much each picture is.', `1 ${ic} is <b>${nf(M.key)}</b>.`), D: { key: 2, foot: { t: W, c: 'a' } } }] }); }
        if (sk == null) return null; const id = i => `${sk}_${i}`; let t = null, L = null, why = '';
        if (/\bmost\b|most popular/.test(c) && m.length === 1) { const vs = M.A.map((_, i) => V(id(i))), k = vs.indexOf(Math.max(...vs)); t = k === m[0]; L = t ? [rd(id(k), 0, [id(k)])] : [rd(id(m[0]), 0, [id(m[0]), id(k)]), rd(id(k), 1, [id(m[0]), id(k)])]; why = `${C[k]} has the most: ${nf(vs[k])}.`; }
        else if (/more/.test(c) && m.length === 3 && /together|and/.test(c)) { const X = m.map(id), s2 = r3(V(X[0]) + V(X[1])); t = s2 > V(X[2]); L = X.map((z, j) => rd(z, j, X)); why = `${nf(V(X[0]))} + ${nf(V(X[1]))} = ${nf(s2)}. ${nf(s2)} is ${t ? 'more' : 'not more'} than ${nf(V(X[2]))}.`; }
        else if (/more/.test(c) && m.length === 2 && !n.length) { const X = m.map(id); t = V(X[0]) > V(X[1]); L = X.map((z, j) => rd(z, j, X)); why = `${nf(V(X[0]))} is ${t ? 'more' : 'not more'} than ${nf(V(X[1]))}.`; }
        else if (/more/.test(c) && m.length === 2 && n.length === 1) { const X = m.map(id), d = r3(V(X[0]) - V(X[1])); t = d === n[0]; const mr = more(X[0], X[1]); L = mr.L.filter(Boolean).slice(0, -1).filter(z => z.D.key !== 2); why = `${nf(V(X[0]))} − ${nf(V(X[1]))} = ${nf(d)}${t ? '' : ', not ' + n[0]}.`; }
        else if (m.length === 1 && n.length === 1) { const z = id(m[0]); t = V(z) === n[0]; L = read(z).filter(Boolean).slice(0, -1); why = `${nm(z)} is ${nf(V(z))}${t ? '' : ', not ' + nf(n[0])}.`; }
        if (t == null || t !== is) return null; const W = cap(yn.toLowerCase()), D0 = L[L.length - 1].D; return out('claim', { eq: d => `${op('Is it true?')}${E.a(W, d)}`, L: [m.length === 1 && n.length ? null : keyStep()].concat(L, { say: `${why} ${a(W)}.` + SM.end(t ? 'The graph shows the same.' : 'The graph shows something else.', why.replace(/(\d[\d,]*)/g, '<b>$1</b>')), D: Dn(D0, { lab: Object.fromEntries(Object.keys(D0.col || {}).map(z => [z, 1])), foot: { t: W, c: 'a' } }) }) }); }
      if (/who is right|explain why|find the mistake/.test(q)) return null;

      const parts = q.split(/(?:^|\s)\d\.\s+(?=[a-z])/).slice(1); if (parts.length === 2) { const R = parts.map(t => ask(t, 1)); if (R.every(Boolean)) { const P = R.map(x => { const L = x.R.L.filter(Boolean); return x.kind === 'total' || x.kind === 'add' || x.kind === 'more' ? [L[L.length - (x.kind === 'more' ? 2 : 2)], L[L.length - 1]] : L.slice(-2); }), J = P[0].concat(P[1]); J.forEach((x, i) => { if (i < J.length - 1) x.say = x.say.replace(/<span class="dm-whyl">.*$/, ''); });
        const k = keyStep(); return out('two', { L: [k].concat(J), eq: d => `${op('1.')}${E.a(R[0].R.res, d)}${op('2.')}${E.a(R[1].R.res, d)}` }); } return null; }
      const A = ask(q, 1); return A ? out(A.kind, A.R) : null;
    }
    /* the other questions on one graph (Tim, 22 Dec, second round): > < =, 2 that make a number, half of all, 0 of something,
       several sentences to check, a number worked out from another row, both series together. The same picture steps. */
    function planQ(M, I) {
      if (!I || !M.cats.length) return null;
      const C = M.cats, N = C.length, two = !!M.B, view = M.view, bar = view === 'bar', pic = view === 'pic', tab = view === 'table', tal = view === 'tally', K = pic ? { key: 1 } : {}, ic = M.icon || 'circle', V = (k, i) => (k ? M.B : M.A)[i], Q = SM.lower(I.text), near = SM.lower([I.answer].concat(I.how, I.tp).join(' ; ')), ANS = I.exact ? SM.lower(I.answer) : near, okN = v => TK.numsIn(ANS.replace(/(\d)\.(?=\d+ ?[a-z:])/g, '$1. ')).some(n => Math.abs(n - v) < 1e-6), okS = c => rx(c).test(ANS), full = M.A.every(fin) && (!two || M.B.every(fin)), yn = w => (ANS.match(/\b(true|false|yes|no)\b/) || [])[1] === w, and = L => L.length < 2 ? L.join('') : `${L.slice(0, -1).join(', ')} and ${L[L.length - 1]}`;
      const id = (i, k) => `${k || 0}_${i}`, Dn = (...X) => Object.assign({}, K, ...X), find = t => C.map((c, i) => [t.search(rx(c)), i]).filter(x => x[0] >= 0).sort((p, z) => p[0] - z[0]).map(x => x[1]), out = (kind, head, ans, L) => { L = L.filter(Boolean); return L.length < 2 || L.length > 6 ? null : { kind, L, eq: d => `${head ? /[?:]$/.test(head) ? op(head) : hd(head) : ''}${E.a(ans, d)}` }; }, foot = (t, c) => ({ foot: { t, c: c || 'n' } });
      const show = L => ({ col: Object.fromEntries(L.map((x, j) => [x, cols[j % 3]])), lab: Object.fromEntries(L.map(x => [x, 1])), guide: bar ? L : [], runs: L }), all = Object.fromEntries((two ? [0, 1] : [0]).flatMap(k => C.map((_, i) => [id(i, k), 1]))), nmS = k => M.series[k] || '', cnt = v => pic ? listN(v, M.key || 1) : five(v);
      const rd = (i, j, L) => ({ say: bar ? `The ${C[i]} bar goes up to ${pc[cols[j]](nf(V(0, i)))}.` : tab ? `Find ${C[i]}: ${pc[cols[j]](nf(V(0, i)))}.` : V(0, i) ? `${cap(C[i])}: count ${cnt(V(0, i))}. That is ${pc[cols[j]](nf(V(0, i)))}.` : `${cap(C[i])} has ${pc[cols[j]]('0')}.`, D: Dn(show(L.slice(0, j + 1).map(x => id(x)))) }), keyS = () => pic && M.key > 1 ? { say: `Look at the key. 1 ${ic} is ${y(nf(M.key))}.`, D: { key: 2 } } : null;

      // compare 2 amounts with > < =
      { const m = Q.match(/compare (.+?)\. circle/), L = m && /> ?< ?=/.test(Q) && !two ? find(m[1]) : []; if (L.length === 2 && full) { const [p, z] = L, a1 = V(0, p), b1 = V(0, z), sg = a1 > b1 ? '>' : a1 < b1 ? '<' : '=', w = { '>': 'greater than', '<': 'less than', '=': 'equal to' }[sg]; if (!I.answer.includes(sg)) return null; return { kind: 'compare', eq: d => `${E.g(nf(a1))}${E.a(sg, d)}${E.g(nf(b1))}`, L: [keyS(), rd(p, 0, L), rd(z, 1, L), { say: `${nf(a1)} is ${w} ${nf(b1)}. The sign is ${a(sg)}.` + SM.end('The open side of the sign is next to the greater number.', `${nf(a1)} is <b>${w}</b> ${nf(b1)}.`), D: Dn(show(L.map(x => id(x))), foot(`${nf(a1)} ${sg} ${nf(b1)}`, 'a')) }].filter(Boolean) }; } }
      // which 2 make a number
      { const m = Q.match(/which 2 .*?make (\d+)/); if (m && !two && full && I.opts.length > 1 && I.opts.length < 5) { const n = +m[1], L = I.opts.map(x => [x.id, find(SM.lower(x.t))]), t = x => V(0, x[1][0]) + V(0, x[1][1]), H = L.filter(x => x[1].length === 2 && t(x) === n); if (H.length !== 1 || !L.every(x => x[1].length === 2) || !ANS.startsWith(H[0][0] + ')')) return null; const h = H[0], ex = x => `${V(0, x[1][0])} + ${V(0, x[1][1])} = ${t(x)}`; return out('add', `Make ${n}:`, h[0] + ')', [{ say: `Read each number. We look for 2 that make ${y(n)}.`, D: Dn({ lab: all }) }].concat(L.map(x => ({ say: `Choice ${x[0]}: ${C[x[1][0]]} and ${C[x[1][1]]}. ${ex(x)}. ${t(x) === n ? 'Yes.' : 'No.'}`, D: Dn({ lab: all, col: { [id(x[1][0])]: 'o', [id(x[1][1])]: 'g' } }, foot(ex(x))) })), { say: `Circle ${a(`${h[0]}) ${C[h[1][0]]} and ${C[h[1][1]]}`)}.` + SM.end(`${ex(h)}.`, `${C[h[1][0]]} and ${C[h[1][1]]} make <b>${n}</b>.`), D: Dn({ lab: all, col: { [id(h[1][0])]: 'o', [id(h[1][1])]: 'g' }, ring: h[1].map(x => id(x)) }, foot(ex(h), 'a')) })); } }
      // more than half of them
      if (I.claim && /more than half/.test(SM.lower(I.claim.say)) && !two && full && N > 1) { const m = find(SM.lower(I.claim.say)), t = M.A.reduce((p, z) => p + z, 0), h = t / 2; if (m.length !== 1) return null; const v = V(0, m[0]), T = v > h; if (!yn(T ? 'true' : 'false')) return null; const ex = M.A.map(nf).join(' + '); return out('claim', 'Is it true?', T ? 'True' : 'False', [{ say: `Add all the children: ${ex} = ${o(nf(t))}.`, D: Dn({ lab: all }, foot(`${ex} = ${nf(t)}`, 'o')) }, { say: `Half of ${nf(t)} is ${g(nf(h))}.`, D: Dn({ lab: all }, foot(`${nf(t)} ÷ 2 = ${nf(h)}`, 'g')) }, { say: `${C[m[0]]} is ${o(nf(v))}. ${nf(v)} is ${T ? 'more' : 'less'} than ${nf(h)}. ${a(T ? 'True' : 'False')}.` + SM.end(T ? 'It is more than half.' : 'The most is not always more than half.', `Half is ${nf(h)}. <b>${C[m[0]]} is ${nf(v)}</b>.`), D: Dn({ lab: all, col: { [id(m[0])]: 'o' } }, foot(`${nf(v)} ${T ? '>' : '<'} ${nf(h)}`, 'a')) }]); }
      // the one that has 0
      if (/\b0 children chose/.test(Q) && !two && full) { const z = M.A.indexOf(0); if (z < 0 || M.A.lastIndexOf(0) !== z || !okS(C[z])) return null; return out('which', '0 children:', C[z], [{ say: `0 means nobody. Look for ${bar ? 'a name with no bar' : 'a row with nothing in it'}.`, D: Dn({ lab: Object.fromEntries(C.map((_, i) => i).filter(i => i !== z).map(i => [id(i), 1])) }) }, { say: `${cap(C[z])} has ${bar ? 'no bar' : 'no marks'}. It is ${a(C[z])}.` + SM.end(`No ${bar ? 'bar' : 'marks'} means 0.`, `0 children chose <b>${C[z]}</b>.`), D: Dn({ ring: [id(z)], lab: { [id(z)]: 1 } }, foot(`${C[z]}: 0`, 'a')) }]); }
      // several sentences: true or false for each
      if (/true or false for each/.test(Q) && !two && full) { const S = (Q.split(/for each one\.?/)[1] || '').split(/true ?false/).map(t => t.replace(/^.*?(?=[a-z]+ read)/, '').trim()).filter(t => /\w/.test(t)), A = (I.answer.match(/\b(true|false)\b/gi) || []).map(cap); if (S.length !== A.length || S.length < 2 || S.length > 4) return null; const L = S.map(t => { const m = find(t), n = +(t.match(/\d+/) || [])[0]; if (/most/.test(t) && m.length === 1) { const k = M.A.indexOf(Math.max(...M.A)); return { T: k === m[0], ids: k === m[0] ? [k] : [m[0], k], say: `${C[k]} has the most: ${nf(V(0, k))}.` }; } if (/more than/.test(t) && m.length === 2) { const d = V(0, m[0]) - V(0, m[1]); return { T: d === n, ids: m, say: `${nf(V(0, m[0]))} − ${nf(V(0, m[1]))} = ${nf(d)}${d === n ? '' : ', not ' + n}.` }; } if (m.length === 1 && fin(n)) return { T: V(0, m[0]) === n, ids: m, say: `${C[m[0]]} is ${nf(V(0, m[0]))}${V(0, m[0]) === n ? '' : ', not ' + n}.` }; return null; }); if (L.some((x, i) => !x || cap(String(x.T)) !== A[i])) return null; const got = []; return out('claim', 'In order:', A.join(', '), L.map((x, i) => { got.push(`${i + 1} ${A[i]}`); return { say: `Sentence ${i + 1}: ${x.say} ${a(A[i])}.` + (i < L.length - 1 ? '' : SM.end('Check each sentence with the graph.', `${A.join('. ')}.`)), D: Dn(show(x.ids.map(z => id(z))), foot(got.join(', '), 'a')) }; })); }
      // 1 fewer, twice as many, half as many: one row from another
      { const m = Q.match(/there are (\d+) (\w+?)s\. there (?:is|are) (\d+) (fewer|more) (\w+)/), L = m ? [find(m[2])[0], find(m[5].replace(/ies$/, 'y'))[0]] : []; if (m && !two && L.every(x => x >= 0) && L[0] !== L[1]) { const n = +m[1], d = +m[3], r = m[4] === 'fewer' ? n - d : n + d, [p, z] = L, S = k => ({ [id(p)]: n, [id(z)]: k }); if (!okN(r)) return null; const ex = `${n} ${m[4] === 'fewer' ? '−' : '+'} ${d} = `; return out('draw', cap(C[z]), r, [{ say: `${cap(C[p])}: ${o(n)}.`, D: Dn({ set: S(0) }, { col: { [id(p)]: 'o' }, lab: { [id(p)]: 1 } }) }, { say: `${d} ${m[4]} means ${m[4] === 'fewer' ? 'take away' : 'add'} ${d}: ${ex}${g(r)}.`, D: Dn({ set: S(0) }, { col: { [id(p)]: 'o' }, lab: { [id(p)]: 1 } }, foot(ex + r, 'g')) }, { say: `${bar ? `Draw the ${C[z]} bar up to` : tal ? 'Draw' : `Draw`} ${a(r + (bar ? '' : tal ? ' marks' : ` ${ic}${r > 1 ? 's' : ''}`))}.` + SM.end(`${r} is ${d} ${m[4]} than ${n}.`, `${cap(C[z])}: <b>${r}</b>.`), D: Dn({ set: S(r) }, { col: { [id(p)]: 'o', [id(z)]: 'g' }, lab: { [id(p)]: 1, [id(z)]: 1 } }, foot(ex + r, 'a')) }]); } }
      { const m = Q.match(/(\d+) people voted for (\w+)\. twice as many voted for (\w+)\. half as many voted for (\w+)/), L = m ? [2, 3, 4].map(k => find(m[k])[0]) : []; if (m && !two && L.every(x => x >= 0) && !tab) { const n = +m[1], W = [n, 2 * n, n / 2], c = W.map(v => pic ? v / M.key : v), S = k => ({ set: Object.fromEntries(L.map((i, j) => [id(i), j < k ? W[j] : 0])), col: k ? { [id(L[k - 1])]: 'o' } : {}, lab: Object.fromEntries(L.slice(0, k).map(i => [id(i), 1])), runs: k ? [id(L[k - 1])] : [] }), ww = ['', `2 × ${n} = `, `${n} ÷ 2 = `], tl = j => pic && M.key > 1 ? ` ${W[j]} ÷ ${M.key} = ${g(`${c[j]} ${ic}${c[j] === 1 ? '' : 's'}`)}.` : ''; if (!W.every(okN) || !c.every(Number.isInteger)) return null; return out('draw', 'Draw', L.map((i, j) => `${C[i]} ${c[j]}`).join(', '), [keyS()].concat(L.map((i, j) => ({ say: `${cap(C[i])}: ${ww[j]}${o(W[j])} people.${tl(j)}`, D: Dn(S(j + 1)) })), { say: `It is done: ${a(L.map((i, j) => `${C[i]} ${c[j]}`).join(', '))}.` + SM.end(`Twice is × 2. Half is ÷ 2.`, 'Twice as many. <b>Half as many</b>.'), D: Dn(S(3), { col: {}, runs: [] }) })); } }
      { const m = bar && Q.match(/building a is (\d+) m tall\. building b is half as tall as a\. building c is (\d+) m tall/); if (m && N === 3) { const W = [+m[1], m[1] / 2, +m[2]], O = [0, 1, 2].sort((p, z) => W[z] - W[p]), T = O.map(i => C[i]).join(', '), S = k => ({ set: { '0_1': k ? W[1] : 0 } }); if (!near.includes(SM.lower(T))) return null; return out('order', 'Tallest first:', T, [{ say: `Building A is ${o(W[0] + ' m')}. Building C is ${g(W[2] + ' m')}.`, D: Dn(S(0), { col: { '0_0': 'o', '0_2': 'g' }, lab: { '0_0': 1, '0_2': 1 } }) }, { say: `Building B is half of ${W[0]}: ${W[0]} ÷ 2 = ${y(W[1] + ' m')}.`, D: Dn(S(1), { col: { '0_0': 'o', '0_2': 'g', '0_1': 'p' }, lab: all }) }, { say: `Tallest first: ${O.map(i => W[i]).join(', ')}. That is ${a(T)}.` + SM.end('The tallest bar is the greatest number.', `Tallest first: <b>${T}</b>.`), D: Dn(S(1), { col: { '0_0': 'o', '0_2': 'g', '0_1': 'p' }, lab: all }, foot(T, 'a')) }]); } }
      // 2 numbers to read
      { const m = Q.match(/how many (?:cars are )?(\w+)(?:\?| and) how many (?:are )?(\w+)/) || /count each group/.test(Q) && N === 2 && [0, C[0], C[1]], L = m ? [find(SM.lower(m[1]))[0], find(SM.lower(m[2]))[0]] : []; if (m && !two && !tab && full && L.every(x => x >= 0) && L[0] !== L[1] && L.every(i => okN(V(0, i)))) return out('two', 'Count:', L.map(i => `${C[i]} ${nf(V(0, i))}`).join(', '), [keyS(), rd(L[0], 0, L), rd(L[1], 1, L), { say: `There are ${a(L.map(i => `${nf(V(0, i))} ${C[i]}`).join(' and '))}.` + SM.end(pic ? `Each ${ic} is ${nf(M.key)}.${L.some(i => V(0, i) % M.key) ? ' A part is less.' : ''}` : 'We count each group on its own.', L.map(i => `${nf(V(0, i))} <b>${C[i]}</b>`).join('. ') + '.'), D: Dn(show(L.map(x => id(x))), foot(L.map(i => `${C[i]} ${nf(V(0, i))}`).join(', '), 'a')) }]); }
      if (tal && /ratio of/.test(Q) && N === 2 && full) { const T = M.A.join(' : '); if (!I.answer.replace(/\s/g, '').includes(T.replace(/\s/g, ''))) return null; return out('ratio', C.join(' : '), T, [rd(0, 0, [0, 1]), rd(1, 1, [0, 1]), { say: `${cap(C[0])} first, then ${C[1]}: ${a(T)}.` + SM.end('The first number goes with the first word.', `${C.join(' to ')} is <b>${T}</b>.`), D: Dn(show(['0_0', '0_1']), foot(T, 'a')) }]); }
      // the rows are lengths: count one length, or all the longer ones
      if (!two && full && N > 1 && C.every(c => /^\d+(\/\d+)?( inch(es)?)?$/.test(c))) { const cv = c => { const [p, z] = c.split(' ')[0].split('/'); return z ? p / z : +p; }, m = Q.match(/longer than (\d+(?:\/\d+)?)/), e = Q.match(/count the \w+ (?:that are|who write) (\d+(?:\/\d+)?) inch|how many (\d+)s\?/); if (m) { const H = C.map((_, i) => i).filter(i => cv(C[i]) > cv(m[1]) + 1e-9), t = H.reduce((p, i) => p + V(0, i), 0), ex = H.map(i => V(0, i)).join(' + '); if (H.length < 2 || H.length > 3 || !okN(t)) return null; return out('over', `Longer than ${m[1]}:`, t, [{ say: `Longer than ${y(m[1])}: look at ${and(H.map(i => C[i]))}. ${m[1]} itself does not count.`, D: Dn({ col: Object.fromEntries(H.map((i, j) => [id(i), cols[j]])) }) }, { say: `Count each row: ${H.map((i, j) => pc[cols[j]](V(0, i))).join(', ')}.`, D: Dn(show(H.map(x => id(x)))) }, { say: `Add them: ${ex} = ${a(t)}.` + SM.end('Longer means a greater number of inches.', `There are <b>${t}</b> longer than ${m[1]}.`), D: Dn(show(H.map(x => id(x))), foot(`${ex} = ${t}`, 'a')) }]); }
        if (e) { const t0 = e[1] || e[2], i = C.findIndex(c => c.split(' ')[0] === t0); if (i < 0 || !okN(V(0, i))) return null; const v = V(0, i); return out('read', e[2] ? `How many ${e[2]}s:` : `${C[i].split(' ')[0]} inches:`, v, [{ say: `Find the row ${o(C[i])}.`, D: Dn({ col: { [id(i)]: 'o' } }) }, { say: `Count the marks: ${five(v)}. There are ${a(v)}.` + SM.end('Each single mark is 1.', `There are <b>${v}</b>.`), D: Dn(show([id(i)]), foot(`${C[i]}: ${v}`, 'a')) }]); } }
      // tally marks to pictures: 1 gate is 1 circle
      if (tal && /1 circle = 5/.test(Q) && full && N <= 4 && M.A.every(v => v % 5 === 0 && okN(v / 5))) return out('draw', 'Circles:', C.map((c, i) => `${c} ${V(0, i) / 5}`).join(', '), [{ say: `1 gate is ${y(5)}. 1 circle is ${y(5)}. So 1 gate is 1 circle.`, D: {} }].concat(C.map((c, i) => ({ say: `${cap(c)}: ${V(0, i) / 5} gate${V(0, i) > 5 ? 's' : ''}. Draw ${a(`${V(0, i) / 5} circle${V(0, i) > 5 ? 's' : ''}`)}.` + (i < N - 1 ? '' : SM.end('A gate and a circle are both 5.', 'Count the gates. <b>Draw the circles</b>.')), D: Dn({ col: { [id(i)]: 'o' }, runs: [id(i)] }, foot(`${V(0, i)} ÷ 5 = ${V(0, i) / 5}`, 'a')) }))));

      /* 2 series */
      if (two && full) { const sum = i => V(0, i) + V(1, i), ex = i => `${nf(V(0, i))} + ${nf(V(1, i))} = ${nf(sum(i))}`, pr = i => ({ [id(i, 0)]: 'o', [id(i, 1)]: 'g' });
        if (/add both|use both grades/.test(Q)) { const m = find(Q.split(/how many more/)[1] || ''); if (/how many more/.test(Q)) { if (m.length !== 2) return null; const [p, z] = m, d = sum(p) - sum(z), e2 = `${nf(sum(p))} − ${nf(sum(z))} = ${nf(d)}`; if (d <= 0 || !okN(d)) return null; const lb = L => ({ col: Object.assign({}, ...L.map(pr)), lab: Object.fromEntries(L.flatMap(i => [[id(i, 0), 1], [id(i, 1), 1]])) }); return out('more', `${C[p]}`, `${nf(d)} more`, [{ say: `${C[p]}, both grades: ${ex(p).replace(/\d+$/, '')}${o(nf(sum(p)))}.`, D: { ...lb([p]), ...foot(ex(p), 'o') } }, { say: `${C[z]}, both grades: ${ex(z).replace(/\d+$/, '')}${g(nf(sum(z)))}.`, D: { ...lb([p, z]), ...foot(ex(z), 'g') } }, { say: `How many more? ${e2.replace(/\d+$/, '')}${a(nf(d))}.` + SM.end('First add both grades. Then find the difference.', `${C[p]} has <b>${nf(d)}</b> more.`), D: { ...lb([p, z]), ...foot(e2, 'a') } }]); }
          if (/most popular/.test(Q) && N <= 4) { const T = C.map((_, i) => sum(i)), k = T.indexOf(Math.max(...T)); if (!okS(C[k])) return null; return out('most', 'The most', C[k], C.map((c, i) => ({ say: `${c}: ${ex(i).replace(/\d+$/, '')}${o(nf(sum(i)))}.`, D: { col: pr(i), lab: { [id(i, 0)]: 1, [id(i, 1)]: 1 }, ...foot(ex(i), 'o') } })).concat({ say: `The greatest is ${nf(T[k])}. It is ${a(C[k])}.` + SM.end(`${nf(T[k])} is more than ${and(T.filter((_, i) => i !== k).map(nf))}.`, `<b>${C[k]}</b> is the most popular.`), D: { col: pr(k), lab: { [id(k, 0)]: 1, [id(k, 1)]: 1 }, ring: [id(k, 0), id(k, 1)], ...foot(`${C[k]}: ${nf(T[k])}`, 'a') } })); } }
        { const m = Q.match(/difference of (\d+)/); if (m && N <= 5) { const n = +m[1], d = C.map((_, i) => Math.abs(V(0, i) - V(1, i))), H = d.map((_, i) => i).filter(i => d[i] === n), e3 = i => `${Math.max(V(0, i), V(1, i))} − ${Math.min(V(0, i), V(1, i))} = ${d[i]}`; if (H.length !== 1 || !okS(C[H[0]])) return null; const h = H[0]; return out('which', `Difference ${n}:`, C[h], C.map((c, i) => ({ say: `${c}: ${e3(i)}. ${d[i] === n ? 'Yes.' : 'No.'}`, D: { col: pr(i), lab: { [id(i, 0)]: 1, [id(i, 1)]: 1 }, ...foot(e3(i)) } })).concat({ say: `The difference is ${n} for ${a(C[h])}.` + SM.end('The difference is the gap between the 2 bars.', `<b>${C[h]}</b>: ${e3(h)}.`), D: { col: pr(h), lab: { [id(h, 0)]: 1, [id(h, 1)]: 1 }, ring: [id(h, 0), id(h, 1)], ...foot(`${C[h]}: ${e3(h)}`, 'a') } })); } }
        { const m = Q.match(/more (grade \d) students chose (\w+) than (grade \d)/), i = m ? find(m[2])[0] : -1, k = m ? M.series.findIndex(x => SM.lower(x) === m[1]) : -1; if (i >= 0 && k >= 0) { const w = V(k, i), x = V(1 - k, i); if (!(x > w) || !okN(w) || !okN(x)) return null; return out('claim', 'More:', nmS(1 - k), [{ say: `Find ${o(C[i])}. Look at its 2 bars.`, D: { col: pr(i) } }, { say: `${nmS(0)} goes up to ${o(nf(V(0, i)))}. ${nmS(1)} goes up to ${g(nf(V(1, i)))}.`, D: { col: pr(i), lab: { [id(i, 0)]: 1, [id(i, 1)]: 1 }, guide: [id(i, 0), id(i, 1)] } }, { say: `${nf(x)} is more than ${nf(w)}. So ${a(nmS(1 - k))} has more. ${I.claim ? I.claim.who + ' is wrong.' : ''}` + SM.end('The taller bar has more.', `<b>${nmS(1 - k)}</b> has more.`), D: { col: pr(i), lab: { [id(i, 0)]: 1, [id(i, 1)]: 1 }, ring: [id(i, 1 - k)], ...foot(`${nf(x)} > ${nf(w)}`, 'a') } }]); } }
        { const m = Q.match(/how many children like (\w+) altogether/), k = m ? M.series.findIndex(x => rx(x).test(m[1])) : -1, L = C.map((_, i) => i).filter(i => !/^total$/i.test(C[i])); if (k >= 0 && L.length === 2) { const v = L.map(i => V(k, i)), t = v[0] + v[1], e4 = `${v[0]} + ${v[1]} = ${t}`, sh = { col: { [id(L[0], k)]: 'o', [id(L[1], k)]: 'g' }, lab: { [id(L[0], k)]: 1, [id(L[1], k)]: 1 } }; if (!okN(t)) return null; return out('add', nmS(k), t, [{ say: `Look at the ${nmS(k)} bars only.`, D: { col: sh.col } }, { say: `${C[L[0]]}: ${o(v[0])}. ${C[L[1]]}: ${g(v[1])}.`, D: { ...sh, guide: Object.keys(sh.col) } }, { say: `Altogether: ${e4.replace(/\d+$/, '')}${a(t)}.` + SM.end('Altogether means add both grades.', `<b>${t}</b> children like ${m[1]}.`), D: { ...sh, ...foot(e4, 'a') } }]); } } }
      if (two && bar && /draw the (.+?) bars/.test(Q)) { const k = M.series.findIndex(x => SM.lower(x) === Q.match(/draw the (.+?) bars/)[1]), W = C.map(c => +(Q.match(new RegExp(SM.lower(c) + ' (\\d+)')) || [])[1]); if (k < 0 || N > 4 || !W.every(v => v > 0 && okN(v))) return null; const st = n => ({ set: Object.fromEntries(C.map((_, i) => [id(i, k), i < n ? W[i] : 0])), lab: Object.fromEntries(C.slice(0, n).map((_, i) => [id(i, k), 1])) }), bt = v => v % M.step ? ` It is halfway between ${v - M.step / 2} and ${v + M.step / 2}.` : ''; return out('draw', 'Bars to', W.join(', '), [{ say: `Look at the scale. Each line is ${y(nf(M.step))} more.`, D: st(0) }].concat(C.map((c, i) => ({ say: `${c}: draw the bar up to ${i < N - 1 ? o(W[i]) : a(W[i])}.${bt(W[i])}` + (i < N - 1 ? '' : SM.end('The top of the bar is level with its number.', 'One number, <b>one bar</b>.')), D: { ...st(i + 1), col: { [id(i, k)]: 'o' }, guide: [id(i, k)] } })))); }

      /* the graph itself: its scale, its key, its bars */
      if (bar && I.claim && /each line .* is worth 1\b/.test(SM.lower(I.claim.say)) && M.step > 1 && yn('false')) return out('claim', 'Is it true?', 'False', [{ say: 'Read the numbers on the scale.', D: {} }, { say: `They go ${o(`0, ${nf(M.step)}, ${nf(M.step * 2)}`)}. So a line with a number is worth ${g(nf(M.step))} more.`, D: { line: M.step } }, { say: `The lines do not go up by 1. ${a('False')}.` + SM.end('Read the scale before you read the bars.', 'Each number is <b>' + nf(M.step) + '</b> more.'), D: { line: M.step, ...foot(`${nf(M.step)} more each time, not 1`, 'a') } }]);
      { const m = bar && Q.match(/greatest total is (\d+)\. the scale goes from 0 to (\d+)/); if (m && +m[1] > +m[2] && yn('false')) return out('claim', 'Is it true?', 'False', [{ say: `The scale stops at ${o(m[2])}. The line shows ${m[2]}.`, D: { set: { '0_0': 0 }, line: +m[2] } }, { say: `The greatest total is ${g(m[1])}. The bar must go up to ${m[1]}.`, D: { set: { '0_0': +m[1] }, line: +m[2], lab: { '0_0': 1 }, col: { '0_0': 'g' } } }, { say: `${m[1]} is greater than ${m[2]}. The bar does not fit. ${a('False')}.` + SM.end('The scale must go up to the greatest number.', `The scale must reach <b>${m[1]}</b>.`), D: { set: { '0_0': +m[1] }, line: +m[2], lab: { '0_0': 1 }, col: { '0_0': 'g' }, ...foot(`${m[1]} > ${m[2]}`, 'a') } }]); }
      if (bar && /bars must be the same width/.test(Q) && yn('true') && full) return out('claim', 'Is it true?', 'True', [{ say: 'Look at the bars. They all have the same width.', D: { ring: C.map((_, i) => id(i)) } }, { say: `Only the height is different: ${C.map((c, i) => `${c} is ${o(nf(V(0, i)))}`).join(', ')}.`, D: { lab: all, guide: C.map((_, i) => id(i)) } }, { say: `A wide bar looks like more, but it is not. ${a('True')}.` + SM.end('Only the height shows the total.', 'Same width. <b>Read the height</b>.'), D: { lab: all, ...foot('Same width, different height', 'a') } }]);
      if (bar && /circle the wrong bar/.test(Q) && full && N <= 4) { const T = C.map(c => +(I.text.match(new RegExp(c + '(\\d)')) || [])[1]), H = C.map((_, i) => i).filter(i => T[i] !== V(0, i)); if (T.some(v => !fin(v)) || H.length !== 1 || !okS(C[H[0]])) return null; const h = H[0]; return out('which', 'Wrong bar:', C[h], C.map((c, i) => ({ say: `${c}: the table says ${g(T[i])}. The bar shows ${o(V(0, i))}. ${i === h ? 'Wrong.' : 'Right.'}`, D: { col: { [id(i)]: 'o' }, lab: { [id(i)]: 1 }, guide: [id(i)] } })).concat({ say: `The wrong bar is ${a(C[h])}.` + SM.end(`It shows ${V(0, h)}. It must show ${T[h]}.`, `The <b>${C[h]}</b> bar is wrong.`), D: { ring: [id(h)], lab: { [id(h)]: 1 }, ...foot(`${C[h]}: ${V(0, h)}, not ${T[h]}`, 'a') } })); }
      if ((pic || bar && 0) && /different key picture/.test(Q) && yn('false')) return out('claim', 'Is it true?', 'False', [{ say: 'Look at the key. It is there one time.', D: { key: 2 } }, { say: `Look at each row. Every row uses the same ${ic}.`, D: { key: 1, ring: C.map((_, i) => id(i)) } }, { say: `One key is for all the rows. ${a('False')}.` + SM.end('The key tells what 1 picture is, in every row.', 'One graph, <b>one key</b>.'), D: { key: 2, ...foot('One key for the whole graph', 'a') } }]);
      if (pic && /what is missing/.test(Q) && ANS.includes('a key') && M.noKey) return out('claim', 'Missing:', 'a key', [{ say: `The rows are here: ${C.join(', ')}.`, D: { key: 0, col: Object.fromEntries(C.map((_, i) => [id(i), 'o'])) } }, { say: `The symbols are here. But how many children is 1 symbol?`, D: { key: 0, ring: C.map((_, i) => id(i)) } }, { say: `Nothing tells us. ${a('A key')} is missing.` + SM.end('The key tells what 1 picture is.', 'Every picture graph needs <b>a key</b>.'), D: { key: 0, ...foot(`Missing: a key`, 'a') } }]);
      { const m = pic && I.claim && SM.lower(I.claim.say).match(/there are (\d+) .*?symbols?, so there are (\d+) (\w+)/); if (m && +m[1] === +m[2] && N === 1 && M.key > 1 && V(0, 0) === m[1] * M.key && yn('no')) return out('claim', `${m[1]} symbols`, `${nf(V(0, 0))} ${m[3]}`, [keyS(), { say: `There are ${o(m[1] + ' symbols')}. Count in ${nf(M.key)}s: ${listN(V(0, 0), M.key)}.`, D: Dn({ col: { '0_0': 'o' }, runs: ['0_0'] }) }, { say: `There are ${a(`${nf(V(0, 0))} ${m[3]}`)}, not ${m[2]}. ${a('No')}.` + SM.end(`1 symbol is ${nf(M.key)}, not 1.`, `${m[1]} symbols, <b>${nf(V(0, 0))} ${m[3]}</b>.`), D: Dn(show(['0_0']), foot(`${m[1]} × ${nf(M.key)} = ${nf(V(0, 0))}`, 'a')) }]); }
      { const m = pic && Q.match(/^(?:.*★+ ?)?(\d+) children chose (\w+)\. \w+ drew this\. is \w+ right/), w = m && near.match(/not (\d+)/); if (m && w && N === 1 && yn('no')) { const n = +m[1], k = +w[1]; if (n <= k || M.key !== 1) return null; return out('claim', cap(C[0]), `${n} ${ic}s`, [{ say: `1 ${ic} is 1 child. Count the ${ic}s: ${Array.from({ length: k }, (_, j) => j + 1).join(', ')}.`, D: { key: 2, set: { '0_0': k }, col: { '0_0': 'o' }, runs: ['0_0'] } }, { say: `There are ${o(k)}. But ${g(n + ' children')} chose ${C[0]}. That is not the same. ${a('No')}.`, D: { key: 1, set: { '0_0': k }, col: { '0_0': 'o' }, lab: { '0_0': 1 }, ...foot(`${k} is not ${n}`) } }, { say: `Draw ${n - k} more. It needs ${a(`${n} ${ic}s`)}.` + SM.end(`${n} children need ${n} ${ic}s.`, `<b>${n}</b> children, <b>${n}</b> ${ic}s.`), D: { key: 1, set: { '0_0': n }, col: { '0_0': 'o' }, runs: ['0_0'], lab: { '0_0': 1 }, ...foot(`${k} + ${n - k} = ${n}`, 'a') } }]); } }
      { const m = pic && Q.match(/^1 (\w+) = (\d+)\. (\d+) \w+ =$/); if (m && N === 1 && +m[2] === M.key && V(0, 0) === m[2] * m[3] && okN(V(0, 0))) return out('read', `${m[3]} ${m[1]}s`, V(0, 0), [keyS(), { say: `There are ${o(m[3])} ${m[1]}s. Count in ${M.key}s: ${listN(V(0, 0), M.key)}.`, D: Dn({ col: { '0_0': 'o' }, runs: ['0_0'] }) }, { say: `${m[3]} ${m[1]}s are ${a(V(0, 0))}.` + SM.end(`${m[3]} × ${M.key} = ${V(0, 0)}.`, `${m[3]} ${m[1]}s <b>are ${V(0, 0)}</b>.`), D: Dn(show(['0_0']), foot(`${m[3]} × ${M.key} = ${V(0, 0)}`, 'a')) }]); }
      if (pic && /which key is better/.test(Q) && N === 1 && M.key > 1 && ANS.includes(`= ${M.key} votes`)) { const v = V(0, 0), c = v / M.key; if (!Number.isInteger(c)) return null; return out('claim', 'Better key:', `1 ${ic} = ${M.key}`, [{ say: `Think about ${y(v + ' votes')}. If 1 ${ic} is 1 vote, we draw ${o(v)} ${ic}s. That is a lot.`, D: { key: 1, set: { '0_0': 0 }, ...foot(`${v} ${ic}s`, 'o') } }, { say: `If 1 ${ic} is ${M.key} votes, ${v} ÷ ${M.key} = ${g(c)}. We draw only ${g(c)}.`, D: { key: 2, set: { '0_0': v }, col: { '0_0': 'g' }, runs: ['0_0'], ...foot(`${v} ÷ ${M.key} = ${c}`, 'g') } }, { say: `${c} is fewer than ${v}. The better key is ${a(`1 ${ic} = ${M.key} votes`)}.` + SM.end('Big numbers need a big key.', `Fewer ${ic}s <b>to draw</b>.`), D: { key: 2, set: { '0_0': v }, col: { '0_0': 'g' }, runs: ['0_0'], ...foot(`1 ${ic} = ${M.key} votes`, 'a') } }]); }
      if (/^(\d+ [+] )+\d+ =$/.test(Q.trim()) && bar && full && TK.numsIn(Q).join() === M.A.join()) { const t = M.A.reduce((p, z) => p + z, 0), ex = M.A.join(' + '); if (N !== 3 || !okN(t)) return null; const s2 = V(0, 0) + V(0, 1); return out('add', ex, t, [{ say: `Start with ${o(V(0, 0))} and ${g(V(0, 1))}: ${V(0, 0)} + ${V(0, 1)} = ${s2}.`, D: { col: { '0_0': 'o', '0_1': 'g' }, lab: { '0_0': 1, '0_1': 1 }, ...foot(`${V(0, 0)} + ${V(0, 1)} = ${s2}`) } }, { say: `Then add ${V(0, 2)}: ${s2} + ${V(0, 2)} = ${a(t)}.` + SM.end(s2 === 10 ? 'Make 10 first. Then add the last number.' : 'Add 2 numbers. Then add the last one.', `${ex} is <b>${t}</b>.`), D: { col: { '0_0': 'o', '0_1': 'g', '0_2': 'p' }, lab: all, ...foot(`${ex} = ${t}`, 'a') } }]); }
      // a race: the winner takes the least time
      if (bar && /won the race/.test(Q) && full && yn('false')) { const n = M.A.indexOf(Math.min(...M.A)), x = M.A.indexOf(Math.max(...M.A)); if (!okS(C[n])) return null; return out('claim', 'The winner', C[n], [{ say: `${C[x]} has the tallest bar: ${o(nf(V(0, x)))} seconds. That is the most time, so the slowest.`, D: { col: { [id(x)]: 'o' }, lab: { [id(x)]: 1 } } }, { say: `The winner takes the least time. The shortest bar is ${g(nf(V(0, n)))}.`, D: { col: { [id(x)]: 'o', [id(n)]: 'g' }, lab: { [id(x)]: 1, [id(n)]: 1 }, guide: [id(n)] } }, { say: `The winner is ${a(C[n])}, not ${C[x]}. ${a('False')}.` + SM.end('Less time means faster.', `The winner is <b>${C[n]}</b>.`), D: { col: { [id(n)]: 'g' }, lab: { [id(n)]: 1 }, ring: [id(n)], ...foot(`${C[n]}: ${nf(V(0, n))} seconds`, 'a') } }]); }
      // the mean is known, one number is not
      if (bar && /\bmean\b/.test(Q) && /third number|game \d/.test(Q) && !two) { const L = M.A.map((v, i) => i).filter(i => !fin(M.A[i])), m = +(Q.match(/mean of (?:3 numbers is )?(\d+)/) || [])[1]; if (L.length !== 1 || !m) return null; const kn = M.A.filter(fin), s1 = kn.reduce((p, z) => p + z, 0), t = m * N, x = t - s1, u = L[0], lv = Object.fromEntries(C.map((_, i) => [id(i), m])); if (x < 0 || !okN(x) || !okN(t)) return null; const S = z => ({ set: Object.fromEntries(C.map((_, i) => [id(i), i === u ? z : M.A[i]])) }), ex = kn.join(' + '); return out('mean', /game/.test(Q) ? 'Game ' + (u + 1) : 'Third number', x, [{ say: `The mean is ${y(m)}. So the total is ${N} equal bars of ${m}: ${N} × ${m} = ${o(t)}.`, D: { level: m, set: lv, ...foot(`Total: ${N} × ${m} = ${t}`, 'o') } }, { say: `We know ${ex}. That is ${g(s1)}.`, D: { ...S(0), lab: Object.fromEntries(C.map((_, i) => i).filter(i => i !== u).map(i => [id(i), 1])), ...foot(`${ex} = ${s1}`, 'g') } }, { say: `Take it from the total: ${t} − ${s1} = ${a(x)}.` + SM.end('All the numbers together make the total.', `The missing number is <b>${x}</b>.`), D: { ...S(x), lab: all, col: { [id(u)]: 'o' }, ...foot(`${t} − ${s1} = ${x}`, 'a') } }]); }
      // no sentence to go by, only the guide: read the row it names, or compare the 2 rows
      if (!I.exact && !two && full && !tab) { const h = SM.lower(I.how.join(' ')); if (/compare the rows/.test(Q) && N === 2) { const p = V(0, 0) >= V(0, 1) ? 0 : 1, z = 1 - p, d = V(0, p) - V(0, z); if (d <= 0) return null; return out('more', `More ${C[p]}`, d, [rd(p, 0, [p, z]), rd(z, 1, [p, z]), tal && V(0, z) % 5 ? null : { say: 'Line them up. Look at the extra part.', D: Dn(show([id(p), id(z)]), { gap: [id(p), id(z), '?'] }) }, { say: `${nf(V(0, p))} − ${nf(V(0, z))} = ${a(d)}. The ${C[p]} row has ${a(`${d} more`)}.` + SM.end('The extra part is how many more.', `${C[p]} has <b>${d}</b> more.`), D: Dn(show([id(p), id(z)]), { gap: [id(p), id(z), nf(d)] }, foot(`${nf(V(0, p))} − ${nf(V(0, z))} = ${d}`, 'a')) }]); }
        const m = find(h + ' ' + (Q.match(/read the (\w+) row/) || ['', ''])[1]), r = /find the (\w+) row|read the \w+ row/.test(h + Q) ? m[0] : -1; if (r >= 0 && m.length === 1 && /read the/.test(Q)) return out('read', C[r], nf(V(0, r)), [{ say: `Find the ${o(C[r])} ${bar ? 'bar' : 'row'}.`, D: Dn({ col: { [id(r)]: 'o' } }) }, { say: bar ? `Go along to the scale. ${C[r]} is ${a(nf(V(0, r)))}.` + SM.end('The top of the bar shows how many.', `${C[r]} is <b>${nf(V(0, r))}</b>.`) : `Count: ${cnt(V(0, r))}. ${C[r]} is ${a(nf(V(0, r)))}.` + SM.end(tal ? 'We count every mark one time.' : `Each ${ic} is ${nf(M.key || 1)}.`, `${C[r]} is <b>${nf(V(0, r))}</b>.`), D: Dn(show([id(r)]), foot(`${C[r]}: ${nf(V(0, r))}`, 'a')) }]); }
      return null;
    }
    // the plan as the kit's demo; mo(D, was) builds the step's motion for the tool's own picture
    // a step whose own motion finds nothing new to move: compare it with the picture before, so every step still moves what changed
    const alive = (ctx, mo, say, was) => (q, svg, c) => { const r = mo(q, svg, c) || q; return { play: () => { const k = r.play(), w = was(); if (k && k.anims && !k.anims.length && w) { k.stop(); return window.AwsajMotion.play(ctx.v.box, w, { text: SM.strip(say) }); } return k; } }; };
    const demo = (ctx, p, mo) => { let was = null; return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.L.map((x, i) => ({ say: x.say.replace(/^((?:<[^>]+>)*)(?!(?:kg|g|mL|cm|m|km|x|y)\b|[a-z] = )([a-z])/, (m, t, c) => t + c.toUpperCase()), run: S => { const M = window.AwsajMotion, b = ctx.v && ctx.v.box; was = i && M && b && ctx._anim && !SM.RM() ? M.shot(b) : null; S.dm = x.D; }, mo: alive(ctx, mo(x.D, i ? p.L[i - 1].D : null), x.say, () => was) })) }); };
    // the picture's own pieces, the same in all 4 tools
    const PAL = { o: ['#ffb872', '#c8620f', '#ffe3c7'], g: ['#6cc792', '#1e8a4c', '#d3f1df'], p: ['#b79bf0', '#6a3fc0', '#e9defc'], n: ['#8db8ec', '#2f6fb8', '#fff'], a: ['#fff', '#1857b8', '#e6f0ff'], y: ['#fde68a', '#d4a514', '#fff6d6'] };
    const txt = (x, yy, t, fs, c, an, at) => `<text x="${(+x).toFixed(1)}" y="${(+yy).toFixed(1)}" font-size="${(+fs).toFixed(1)}" font-weight="800" fill="${c || '#1d2733'}" text-anchor="${an || 'middle'}" dominant-baseline="middle" ${at || ''}>${esc(t)}</text>`;
    const box = (x, yy, w, h, t, fs, c, at) => `<g ${at || ''}><rect x="${(x - w / 2).toFixed(1)}" y="${(yy - h / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h}" rx="10" fill="${c === 'a' || c === 'n' ? '#fff' : PAL[c][2]}" stroke="${c === 'n' ? '#1d2733' : PAL[c][1]}" stroke-width="3"/>${txt(x, yy + 1, t, fs, c === 'a' ? '#1857b8' : '')}</g>`;
    const foot = (D, W, H) => { if (!D.foot) return ''; const fs = Math.min(32, (W - 60) / Math.max(1, D.foot.t.length * 0.56)); return box(W / 2, H - 30, Math.min(W - 10, D.foot.t.length * fs * 0.56 + 44), 52, D.foot.t, fs, D.foot.c || 'n', 'data-foot="1"'); };
    // the lesson's title stands before the question in P.text: with no space left before it, SM.info takes it off
    const info = P => SM.info(Object.assign({}, P, { text: String(P && P.text || '').replace(/(KKnow it|I ?Do|We ?Do|You ?Do|Extra ?Practice)\s+/, '$1') }));
    // the shell draws a tool that fits its room (fluid) again when the step card changes height: the same picture stays, so its motion is not cut
    const put = (ctx, html, W, H) => { const b = ctx.v.box; if (ctx._dmPut !== html || !b._dmSvg || b._dmSvg !== b.querySelector('svg')) { b.innerHTML = html; ctx._dmPut = html; b._dmSvg = b.querySelector('svg'); } size(ctx, W, H); };
    return { info, plan, demo, put, PAL, txt, box, foot, nf, five, rx };
  })();
  const DQ = window.AwsajDataQ;
  function planOf(s, I) {
    const A = s.cats.map((_, i) => val(s, 0, i)), B = dual(s) ? s.cats.map((_, i) => val(s, 1, i)) : null;
    return DQ && DQ.plan({ cats: s.cats, A, B, series: s.series, view: s.mode, key: s.key, step: s.step, icon: /square|star|heart|triangle/.test(s.icon) ? s.icon.match(/square|star|heart|triangle/)[0] : 'circle', noKey: s.hideKey }, I);
  }
  const DW = 620;
  function drawDm(ctx, D) {
    const s = ctx.s, r = s.mode === 'pic' ? dmPic(s, D) : dmBar(s, D);
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${r.H}" xmlns="${NS}" role="img" aria-label="${s.mode === 'pic' ? 'Picture graph' : 'Bar graph'}">${r.g}</svg>`; ctx._cells = r.at; size(ctx, DW, r.H);
  }
  // a graph of colors (red, blue, green): each bar has the color it is named after
  const NAMED = s => { const S = window.AwsajSlide, w = c => String(c).toLowerCase().trim(); return S && S.PAINT && s.cats.length > 1 && s.cats.every(c => S.PAINT[w(c)] || /^(black|white|gray|grey)$/.test(w(c))) ? s.cats.map(c => { const h = S.PAINT[w(c)] || { black: '#4a4f57', white: '#ffffff' }[w(c)] || '#9aa4ae'; return h; }) : null; };
  const SLIDEC = s => { const S = window.AwsajSlide; try { return S && S.barCols ? S.barCols(s.cats) : null; } catch (e) { return null; } };      // the slide's own bars
  function dmBar(s, D) {
    const { PAL, txt, box, nf } = DQ, two = dual(s), n = s.cats.length, V = (k, i) => { const id = k + '_' + i; return D.set && D.set[id] != null ? D.set[id] : val(s, k, i); }, ft = D.foot ? 62 : 0, ly = two ? 34 : 0, y0 = 30 + ly, y1 = 292 - (ft ? 40 : 0) + ly, H = y1 + 38 + ft, tk = []; for (let v = 0; v <= s.max + 1e-9; v += s.step) tk.push(+v.toFixed(2));
    const x0 = 20 + Math.max(...tk.map(v => nf(v).length)) * 14, x1 = DW - 8, slot = (x1 - x0) / n, bw = Math.min(two ? 62 : 104, slot * (two ? 0.4 : 0.66)), Y = v => y1 - v / s.max * (y1 - y0), ev = Math.ceil(22 / Math.max(1, (y1 - y0) / (tk.length - 1))), pos = (k, i) => x0 + slot * (i + 0.5) + (two ? (k ? 0 : -bw) : -bw / 2);
    let g = ''; if (two) [0, 1].forEach(k => { const lx = x0 + 10 + k * 270; g += `<rect x="${lx}" y="6" width="26" height="24" fill="${k ? '#f4c04e' : PAL.n[0]}" stroke="#1d2733" stroke-width="2"/>` + txt(lx + 36, 19, sname(s, k), 22, '', 'start'); });
    tk.forEach((v, j) => { g += `<line x1="${x0}" y1="${Y(v).toFixed(1)}" x2="${x1}" y2="${Y(v).toFixed(1)}" stroke="${v ? '#cfd6df' : '#1d2733'}" stroke-width="${v ? 2 : 4}"/>`; if (j % ev === 0) g += txt(x0 - 8, Y(v), nf(v), 22, '', 'end'); }); g += `<line x1="${x0}" y1="${y0 - 8}" x2="${x0}" y2="${y1}" stroke="#1d2733" stroke-width="4"/>`;
    const NC = two ? null : SLIDEC(s) || NAMED(s); s.cats.forEach((c, i) => { (two ? [0, 1] : [0]).forEach(k => { const v = V(k, i), id = k + '_' + i, cc = D.col && D.col[id], x = pos(k, i); if (fin(v) && v > 0) g += `<rect data-bar="${id}" x="${x.toFixed(1)}" y="${Y(v).toFixed(1)}" width="${bw.toFixed(1)}" height="${(y1 - Y(v)).toFixed(1)}" fill="${NC ? NC[i] : cc ? PAL[cc][0] : k ? '#f4c04e' : PAL.n[0]}" stroke="${cc ? PAL[cc][1] : '#1d2733'}" stroke-width="${cc ? 4 : 2}"/>`; });
      const fs = Math.min(24, Math.max(12, (slot - 4) / Math.max(1, c.length * 0.56))); g += txt(x0 + slot * (i + 0.5), y1 + 20, c, fs); });
    (D.guide || []).forEach(id => { const k = +id[0], i = +id.slice(2), v = V(k, i), cc = PAL[(D.col && D.col[id]) || 'o'][1]; g += `<line data-guide="${id}" x1="${(pos(k, i) + bw / 2).toFixed(1)}" y1="${Y(v).toFixed(1)}" x2="${x0 + 6}" y2="${Y(v).toFixed(1)}" stroke="${cc}" stroke-width="5"/><path data-gh="${id}" d="M${x0 + 2} ${Y(v).toFixed(1)}l16 -9v18z" fill="${cc}"/>`; });
    if (D.line != null) g += `<line data-line="1" x1="${x0}" y1="${Y(D.line).toFixed(1)}" x2="${x1}" y2="${Y(D.line).toFixed(1)}" stroke="#d4a514" stroke-width="6"/>`;
    if (D.level != null) g += `<line data-line="1" x1="${x0}" y1="${Y(D.level).toFixed(1)}" x2="${x1}" y2="${Y(D.level).toFixed(1)}" stroke="#1857b8" stroke-width="6"/>`;
    Object.keys(D.lab || {}).forEach(id => { const k = +id[0], i = +id.slice(2), v = V(k, i); if (!fin(v)) return; const t = nf(v), w = Math.max(38, t.length * 15 + 16), cc = D.col && D.col[id]; g += box(pos(k, i) + bw / 2, Math.max(17, Y(v) - 21), Math.min(w, two ? slot / 2 : w), 32, t, Math.min(24, two ? slot / 2 / t.length / 0.62 : 24), cc || 'n', `data-lab="${id}"`); });
    if (D.gap) { const [p, q, t] = D.gap, a = V(+p[0], +p.slice(2)), b = V(+q[0], +q.slice(2)), x = pos(+q[0], +q.slice(2)) + bw / 2, wb = Math.max(46, t.length * 17 + 20), hh = Y(b) - Y(a); g += `<line data-gapl="1" x1="${(pos(+p[0], +p.slice(2)) + bw / 2).toFixed(1)}" y1="${Y(a).toFixed(1)}" x2="${x.toFixed(1)}" y2="${Y(a).toFixed(1)}" stroke="#c8620f" stroke-width="5" stroke-dasharray="10 7"/><rect data-gap="1" x="${(x - bw / 2).toFixed(1)}" y="${Y(a).toFixed(1)}" width="${bw.toFixed(1)}" height="${hh.toFixed(1)}" fill="#e6f0ff" stroke="#1857b8" stroke-width="4" stroke-dasharray="9 6"/>` + (hh > 40 ? box(x, (Y(a) + Y(b)) / 2, wb, 36, t, 26, 'a', 'data-gapt="1"') : box(Math.min(x1 - wb / 2, x + bw / 2 + wb / 2 + 4), (Y(a) + Y(b)) / 2, wb, 36, t, 26, 'a', 'data-gapt="1"')); }
    (D.ring || []).forEach(id => { const k = +id[0], i = +id.slice(2), v = V(k, i); g += `<rect data-ring="${id}" x="${(pos(k, i) - 9).toFixed(1)}" y="${(Y(v) - 42).toFixed(1)}" width="${(bw + 18).toFixed(1)}" height="${(y1 - Y(v) + 76).toFixed(1)}" rx="12" fill="none" stroke="#1857b8" stroke-width="5"/>`; });
    return { g: g + DQ.foot(D, DW, H), H, at: { bar: (k, i) => two ? [pos(k, i) - 2, y0 - 8, bw + 4, y1 - y0 + 10] : [x0 + slot * i + 3, y0 - 8, slot - 6, y1 - y0 + 44], cat: i => [x0 + slot * i + 3, y0 - 8, slot - 6, y1 - y0 + 44], tick: tk, level: (k, i, v) => [pos(k, i) - 8, Y(v) - (y1 - y0) / (tk.length - 1) / 2, bw + 16, (y1 - y0) / (tk.length - 1)], two } };
  }
  const shp = (ic, x, y, r, f, c) => /square/.test(ic) ? `<rect x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" rx="4" fill="${f}" stroke="${c}" stroke-width="3"/>` : /star/.test(ic) ? `<path d="M${Array.from({ length: 10 }, (_, k) => { const q = k % 2 ? r * 0.55 : r * 1.08, z = k * Math.PI / 5; return `${(x + Math.sin(z) * q).toFixed(1)} ${(y - Math.cos(z) * q).toFixed(1)}`; }).join('L')}Z" fill="${f}" stroke="${c}" stroke-width="3" stroke-linejoin="round"/>` : `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${c}" stroke-width="3"/>`;
  function dmPic(s, D) {
    let SC = ''; try { SC = (window.AwsajSlide && window.AwsajSlide.circles && (window.AwsajSlide.circles() || {}).c) || ''; } catch (e) { SC = ''; } const ds = SC ? window.AwsajSlide.dark(SC) : '';      // the slide's circles have one color
    const { PAL, txt, box, nf } = DQ, n = s.cats.length, V = i => { const id = '0_' + i; return D.set && D.set[id] != null ? D.set[id] : val(s, 0, i); }, ft = D.foot ? 60 : 0, kh = 50, top = 6, big = Math.max(3, ...s.cats.map((_, i) => Math.ceil(val(s, 0, i) / s.key || 0), i => 0).filter(fin), ...s.cats.map((_, i) => Math.ceil(V(i) / s.key - 1e-9) || 0)), nx = Math.min(200, Math.max(...s.cats.map(c => c.length)) * 15 + 20), rh = Math.min(66, (322 - kh - ft) / n), r = Math.min(rh / 2 - 5, (DW - nx - 86) / big / 2 - 3), H = top + kh + n * rh + 8 + ft;
    const u1 = s.key === 1 ? s.unit.replace(/^children$/, 'child').replace(/([^s])s$/, '$1') : s.key > 1 && /^(child|vote|car|day|pet)$/.test(s.unit) ? s.unit.replace(/^child$/, 'children').replace(/([^n])$/, '$1s') : s.unit, kt = `= ${D.key === 3 ? '?' : nf(s.key)}${u1 ? ' ' + u1 : ''}`, kw = 60 + kt.length * 14; let g = D.key === 0 ? '' : `<g data-key="1"><rect x="6" y="${top}" width="${kw}" height="42" rx="10" fill="${D.key === 2 ? PAL.y[2] : '#fff'}" stroke="${D.key === 2 ? PAL.y[1] : '#7b8896'}" stroke-width="3"/>${shp(s.icon, 30, top + 21, 14, SC || PAL.n[0], ds || PAL.n[1])}${txt(52, top + 22, kt, 24, '', 'start')}</g>`;
    s.cats.forEach((c, i) => { const id = '0_' + i, y = top + kh + i * rh, my = y + rh / 2, v = V(i), cc = D.col && D.col[id], P0 = PAL[cc || 'n'], P = SC ? [SC, cc ? P0[1] : ds, P0[2]] : P0, m = (v || 0) / s.key, w = Math.floor(m + 1e-9), run1 = (D.runs1 || []).includes(id), run = run1 || (D.runs || []).includes(id);
      if (cc) g += `<rect data-rowbg="${id}" x="2" y="${(y + 1).toFixed(1)}" width="${DW - 4}" height="${(rh - 2).toFixed(1)}" rx="8" fill="${P[2]}"/>`;
      g += `<line x1="0" y1="${(y + rh).toFixed(1)}" x2="${DW}" y2="${(y + rh).toFixed(1)}" stroke="#cfd6df" stroke-width="2"/>` + txt(nx - 10, my, c, Math.min(24, (nx - 14) / (c.length * 0.56)), '', 'end');
      for (let j = 0; j < Math.ceil(m - 1e-9); j++) { const x = nx + 6 + r + j * (2 * r + 6), fr = j < w ? 1 : m - w, cid = `dq${i}_${j}`; g += `<g data-pc="${id}">${fr < 1 ? `<clipPath id="${cid}"><rect x="${(x - r - 3).toFixed(1)}" y="${(my - r - 3).toFixed(1)}" width="${((2 * r) * fr + 3).toFixed(1)}" height="${(2 * r + 6).toFixed(1)}"/></clipPath><g clip-path="url(#${cid})">${shp(s.icon, x, my, r, P[0], P[1])}</g><line x1="${(x - r + 2 * r * fr).toFixed(1)}" y1="${(my - r).toFixed(1)}" x2="${(x - r + 2 * r * fr).toFixed(1)}" y2="${(my + r).toFixed(1)}" stroke="${P[1]}" stroke-width="3"/>` : shp(s.icon, x, my, r, P[0], P[1])}</g>`;
        if (run) { const t = run1 ? String(j + 1) : nf(Math.min(v, (j + 1) * s.key)); g += txt(fr < 1 ? x + 4 : x, my + 1, t, Math.min(24, 2 * r / (t.length * 0.62) - 1), SC && /red|blue|purple|brown|green/.test(window.AwsajSlide.name(SC)) ? '#fff' : '', 'middle', `data-run="${id}"`); } }
      if (D.lab && D.lab[id] && fin(v)) g += box(DW - 38, my, 66, Math.min(40, rh - 6), nf(v), 25, cc || 'n', `data-lab="${id}"`);
      if (D.ring && D.ring.includes(id)) g += `<rect data-ring="${id}" x="3" y="${(y + 2).toFixed(1)}" width="${DW - 6}" height="${(rh - 4).toFixed(1)}" rx="10" fill="none" stroke="#1857b8" stroke-width="5"/>`; });
    if (D.gap) { const [p, q, t] = D.gap, a = V(+p.slice(2)) / s.key, b = V(+q.slice(2)) / s.key, y = top + kh + +p.slice(2) * rh, X = v => nx + 3 + v * (2 * r + 6); g += `<rect data-gap="1" x="${X(b).toFixed(1)}" y="${(y + 1).toFixed(1)}" width="${(X(a) - X(b)).toFixed(1)}" height="${(rh - 2).toFixed(1)}" rx="8" fill="none" stroke="#1857b8" stroke-width="5"/>`; void t; }
    return { g: g + DQ.foot(D, DW, H), H, at: { bar: (k, i) => [2, top + kh + i * rh + 1, DW - 4, rh - 2], cat: i => [2, top + kh + i * rh + 1, DW - 4, rh - 2], key: [6, top, kw, 42] } };
  }
  // a step's moves: a new bar grows from 0, the line goes from the bar's top to the scale, pictures come in (or are counted) one at a time
  function moveDm(D, P0) {
    return (q, svg) => { const all = k => [...svg.querySelectorAll(`[data-${k}]`)], by = (k, id) => svg.querySelector(`[data-${k}="${id}"]`), P = P0 || {}, was = (o, id) => o && o[id], nw = (L, M) => (L || []).filter(x => !(M || []).includes(x));
      const sets = D.set ? Object.keys(D.set).filter(id => D.set[id] !== ((P.set || {})[id] != null ? P.set[id] : null)) : [];
      if (D.level != null && P.level == null) { const bs = all('bar'); q.grow(bs, { from: 'bottom', gap: 0, ms: 1200 }); q.draw(all('line')); }
      else if (sets.length && P0) { const bs = sets.map(id => by('bar', id)).filter(Boolean), ps = all('pc').filter(e => sets.includes(e.dataset.pc)); if (bs.length) q.grow(bs, { from: 'bottom', gap: 900, ms: 900 }); if (ps.length) q.appear(ps, { gap: Math.min(420, 3000 / ps.length) }); }
      else if (!P0 && all('bar').length) q.grow(all('bar'), { from: 'bottom', gap: 120 }); else if (!P0) q.appear(all('pc'), { gap: Math.min(120, 1800 / Math.max(1, all('pc').length)) });
      if (D.key === 2 && by('key', 1)) q.light(by('key', 1).firstElementChild);
      const nc = Object.keys(D.col || {}).filter(id => !was(P.col, id)); if (nc.length && !sets.length) { const L = nc.map(id => by('bar', id) || by('rowbg', id)).filter(Boolean); if (L.length) q.fade(L, { ms: 600 }); }
      nw(D.runs || D.runs1, P.runs || P.runs1).forEach(id => { const L = all('run').filter(e => e.dataset.run === id), S = all('pc').filter(e => e.dataset.pc === id); if (L.length) { const gap = Math.min(560, 3200 / L.length); if (!sets.length) q.ring(S.map(e => e.querySelector('circle,rect:not(clipPath rect),path') || e), { gap }); q.appear(L, { gap, with: !sets.length }); } });
      if (D.guide) { const L = nw(D.guide, P.guide); L.forEach(id => { q.draw(by('guide', id), { ms: 1100 }); q.fade(by('gh', id), { ms: 200 }); }); }
      if (D.line != null && P.line == null && D.level == null) q.draw(all('line'), { ms: 900 });
      const lb = Object.keys(D.lab || {}).filter(id => !was(P.lab, id)).map(id => by('lab', id)).filter(Boolean); if (lb.length) q.appear(lb, { gap: lb.length > 3 ? 180 : 300 });
      if (D.gap && !P.gap) { if (all('gapl').length) q.draw(all('gapl'), { ms: 800 }); q.grow(all('gap'), { from: s_mode(svg) ? 'left' : 'bottom', ms: 800 }); if (all('gapt').length) q.fade(all('gapt')); } else if (D.gap && P.gap && P.gap[2] !== D.gap[2] && all('gapt').length) q.fade(all('gapt'));
      const rg = nw(D.ring, P.ring).map(id => by('ring', id)).filter(Boolean); if (rg.length) q.draw(rg, { ms: 800 });
      if (D.foot && !(P.foot && P.foot.t === D.foot.t)) q.fade(by('foot', 1), { ms: 500 });
      return q; };
  }
  const s_mode = svg => !!svg.querySelector('[data-pc]');
/*DM*/
  const def = {
    key: 'barchart', aliases: ['bargraph', 'pictogram'], title: 'Bar graph', titleFor: k => /^pic/.test(k) ? 'Picture graph' : 'Bar graph',
    icon: '📊', place: 'tab', kit: 'Table', headH: 0, winId: 'p-barchart',
    winW: (ctx, AW) => Math.min(AW * 0.7, 820),
    init(cfg, ctx) {
      const st = Object.assign({}, cfg); if (st.categories) st.cats = st.categories; if (st.labels && !st.cats) st.cats = st.labels; if (st.values) st.vals = st.values; if (st.values2) st.vals2 = st.values2;
      const key = (ctx && ctx.key) || cfg.k;
      let cats = W4.list(st.cats || ['A', 'B', 'C', 'D']).slice(0, 10).map(String); if (!cats.length) cats = ['A', 'B', 'C'];
      const n = cats.length, arr = v => Array.from({ length: n }, (_, i) => numOrQ(W4.list(v)[i]));
      const A = arr(st.vals != null ? st.vals : (st.cats ? [] : [3, 5, 2, 4])), B = st.vals2 != null && W4.list(st.vals2).length ? arr(st.vals2) : null;
      const al = Array.isArray(st.answers) ? st.answers : []; let k = 0;
      const ans = A.map(v => v === '?' ? num(al[k++], NaN) : null), ans2 = B ? B.map(v => v === '?' ? num(al[k++], NaN) : null) : null;
      const s = { cats, A, B, ans, ans2, series: W4.list(st.series).map(String), title: st.title ? String(st.title) : '', axis: st.axis ? String(st.axis) : '', xlabel: st.xlabel ? String(st.xlabel) : '',
        unit: st.unit ? String(st.unit) : '', icon: st.icon ? String(st.icon).toLowerCase() : 'circle', hideKey: !!st.hideKey, showV: !!st.showValues, lab: {}, sel: [], rev: { step: true } };
      const tp = Math.max(1, ...A.map((v, i) => v === '?' ? ans[i] : v).filter(fin), ...(B || []).map((v, i) => v === '?' ? ans2[i] : v).filter(fin));
      s.step = fin(num(st.step, NaN)) && num(st.step) > 0 ? num(st.step) : niceStep(tp);
      s.max = fin(num(st.max, NaN)) ? num(st.max) : Math.max(s.step * 4, Math.ceil(tp / s.step) * s.step);
      if (s.max / s.step > 20) s.step = niceStep(s.max);
      s.key = fin(num(st.key, NaN)) && num(st.key) > 0 ? num(st.key) : 1;
      s.mode = /pic/.test(String(st.mode)) || /^pic/.test(String(key || '')) ? 'pic' : 'bar';
      if (!s.hideKey) s.rev.key = true;
      return s;
    },
    fix(ctx) { const s = ctx.s; s.sel = s.sel || []; s.lab = s.lab || {}; },
    // readings: the total and (2 bars picked) the difference, each a "?" to show; the scale and the key are on the picture
    read(ctx) {
      const s = ctx.s, f = [{ k: 'tot', label: 'Total', val: String(+total(s).toFixed(3)) }];
      if (s.sel.length === 2) { const [p, q] = s.sel, a = val(s, p[0], p[1]), b = val(s, q[0], q[1]); f.push({ k: 'diff', label: 'How many more?', val: fin(a) && fin(b) ? String(+Math.abs(a - b).toFixed(3)) : '?', big: true }); }
      return f;
    },
    // the bar the − / + change: the last one tapped, else the first bar that is not a "?"
    target(ctx) {
      const s = ctx.s, l = s.sel[s.sel.length - 1];
      if (l && !isQb(s, l[0], l[1]) && (!l[0] || dual(s)) && l[1] < s.cats.length) return l;
      const i = s.A.findIndex(x => x !== '?'); if (i >= 0) return [0, i];
      const j = dual(s) ? s.B.findIndex(x => x !== '?') : -1; return j >= 0 ? [1, j] : null;
    },
    controls(ctx) {
      const s = ctx.s, T = this.target(ctx), pic = s.mode === 'pic', u = pic ? picUnit(s) : snapB(s);
      const KEYS = [1, 2, 4, 5, 10, 20, 50, 100], STEPS = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000];
      const out = [];
      if (T) {
        const [k, i] = T, a = k ? s.B : s.A, v = fin(val(s, k, i)) ? val(s, k, i) : 0;
        out.push({ t: 'step', k: 'bar', label: bname(s, k, i), val: v, min: 0, max: s.max,
          inc: () => { if (v + u > s.max + 1e-9) { ctx.toast('The scale goes up to ' + s.max); return false; } a[i] = +(v + u).toFixed(3); s.sel = s.sel.filter(q => q[0] !== k || q[1] !== i).concat([[k, i]]).slice(-2); s.rev.tot = false; s.rev.diff = false; },
          dec: () => { if (v - u < -1e-9) return false; a[i] = +Math.max(0, v - u).toFixed(3); s.sel = s.sel.filter(q => q[0] !== k || q[1] !== i).concat([[k, i]]).slice(-2); s.rev.tot = false; s.rev.diff = false; } });
      }
      if (!dual(s)) out.push({ t: 'seg', k: 'mode', label: 'Show as', val: s.mode, opts: [['bar', 'Bars'], ['pic', 'Pictures']], pick: m => { if (s.mode === m) return false; s.mode = m; s.sel = []; } });
      out.push({ t: 'btn', k: 'nums', label: s.showV ? 'Hide the numbers' : 'Show the numbers', ic: s.showV ? 'eyeoff' : 'eye', opt: true, on: s.showV, run: () => { s.showV = !s.showV; } });
      if (!pic) out.push({ t: 'step', k: 'step', label: 'Scale step', val: s.step, min: 0, max: 1e5, opt: true,
        inc: () => { const n = STEPS.find(x => x > s.step); if (!n) return false; s.step = n; s.max = Math.max(n * 2, Math.ceil(s.max / n) * n); },
        dec: () => { const n = STEPS.filter(x => x < s.step).pop(); if (!n || Math.ceil(s.max / n) > 20) { ctx.toast('Too many lines for that scale'); return false; } s.step = n; s.max = Math.max(n * 2, Math.ceil(s.max / n) * n); } });
      else out.push({ t: 'step', k: 'key', label: 'Each picture is worth', val: s.key, min: 1, max: 100, opt: true,
        inc: () => { const n = KEYS.find(x => x > s.key); if (!n) return false; s.key = n; },
        dec: () => { const n = KEYS.filter(x => x < s.key).pop(); if (!n) return false; s.key = n; } });
      out.push({ t: 'btn', k: 'zero', label: 'All to 0', ic: 'reset', opt: true, run: () => { s.A = s.A.map(x => x === '?' ? x : 0); if (s.B) s.B = s.B.map(x => x === '?' ? x : 0); s.sel = []; s.rev.tot = false; } });
      out.push({ t: 'btn', k: 'stop', label: 'Stop comparing', ic: 'close', opt: true, dis: !s.sel.length, why: 'No bars are picked', run: () => { s.sel = []; } });
      return out;
    },
    // what the model shows (tools_touch_test): the scale (or the key once shown), the names, the bars that are not a "?",
    // the total and the difference once shown
    shows(ctx) {
      const s = ctx.s, out = s.cats.concat(s.series.slice(0, dual(s) ? 2 : 0));
      if (s.title) out.push(s.title); if (s.axis) out.push(s.axis); if (s.xlabel) out.push(s.xlabel);
      if (s.mode === 'bar') for (let v = 0; v <= s.max + 1e-9; v += s.step) out.push(String(+v.toFixed(2)));
      else if (ctx.shown('key')) out.push(String(s.key));
      s.cats.forEach((_, i) => (dual(s) ? [0, 1] : [0]).forEach(k => { const v = val(s, k, i); if (fin(v) && !this.hidden(ctx, k, i)) out.push(String(v)); }));
      this.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      return out;
    },
    // a bar whose value is the problem's answer (not a number it gives) becomes a "?" bar (answers keeps their order)
    hideAnswer(cfg, A) {
      const kA = cfg.vals != null ? 'vals' : cfg.values != null ? 'values' : null, kB = cfg.vals2 != null ? 'vals2' : cfg.values2 != null ? 'values2' : null;
      if (!kA) return cfg;
      const al = Array.isArray(cfg.answers) ? cfg.answers.slice() : [], ans = []; let j = 0, hit = false;
      const walk = list => W4.list(list).map(v => { if (W4.isQ(v)) { ans.push(al[j++]); return v; } const n = num(v, NaN); if (fin(n) && A.hit(n)) { hit = true; ans.push(n); return '?'; } return v; });
      const a2 = walk(cfg[kA]), b2 = kB ? walk(cfg[kB]) : null;
      if (!hit) return cfg;
      cfg[kA] = a2; if (kB) cfg[kB] = b2; cfg.answers = ans; return cfg;
    },
    // Show steps: read the scale, then each "?" bar (or the two picked bars), then the total
    // Show steps (Tim, 4 Dec): one bar (or picture row) a step, lit, with its value and the running total (the scale or
    // the key read with the first); a ? bar shows its value on its step; then the difference of 2 picked bars
    steps(ctx) {
      const s = ctx.s, out = [], pic = s.mode === 'pic', ser = dual(s) ? [0, 1] : [0];
      const bar = (k, i) => [`[data-b="${k}_${i}"] .w4-bar`, `[data-b="${k}_${i}"] .w4-qbar`, `[data-b="${k}_${i}"] .w4-prow`];
      const lead = pic ? `Each picture is ${s.key}${s.unit ? ' ' + s.unit : ''}. ` : `Each line on the scale is ${s.step}. `;
      const its = []; s.cats.forEach((_, i) => ser.forEach(k => { if (fin(val(s, k, i))) its.push([k, i]); }));
      const g = Math.max(1, Math.ceil(its.length / 8)), nice = v => +v.toFixed(3);
      let run = 0;
      for (let j = 0; j < its.length; j += g) {
        const grp = its.slice(j, j + g), add = grp.reduce((t, [k, i]) => t + val(s, k, i), 0), was = run; run = nice(run + add);
        const one = grp.map(([k, i]) => `${bname(s, k, i)}: ${val(s, k, i)}`).join(', ');
        out.push({ say: (j ? '' : lead) + `${one}. ` + (j ? `${nice(was)} + ${nice(add)} = ${run}.` : `So far: ${run}.`),
          run: S => { S.rev.key = true; grp.forEach(([k, i]) => { if (isQb(s, k, i)) S.rev[`v${k}_${i}`] = true; }); }, hi: grp.map(([k, i]) => bar(k, i)).flat() });
      }
      if (s.sel.length === 2) {
        const [p, q] = s.sel, a = val(s, p[0], p[1]), b = val(s, q[0], q[1]);
        if (fin(a) && fin(b)) out.push({ say: `${Math.max(a, b)} − ${Math.min(a, b)} = ${nice(Math.abs(a - b))}.`, run: S => { S.rev.diff = true; }, hi: bar(...p).concat(bar(...q)) });
      }
      if (out.length) { const L = out[out.length - 1], r0 = L.run; out[out.length - 1] = Object.assign({}, L, { say: L.say + (s.sel.length === 2 ? '' : ` The total is ${nice(total(s))}.`), run: S => { r0(S); S.rev.tot = true; } }); }
      return out;
    },
    note(ctx) {
      const s = ctx.s;
      if (s.sel.length === 2) { const [p, q] = s.sel, a = val(s, p[0], p[1]), b = val(s, q[0], q[1]), big = a >= b ? [p, a, q, b] : [q, b, p, a]; return `<span>${esc(bname(s, big[0][0], big[0][1]))} <b>${big[1]}</b>, ${esc(bname(s, big[2][0], big[2][1]))} <b>${big[3]}</b>: how many more?</span>`; }
      if (s.sel.length === 1) return `<span>Tap another ${s.mode === 'pic' ? 'row' : 'bar'} to compare.</span>`;
      return '';
    },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, cats: s.cats.slice(), A: s.cats.map((_, i) => val(s, 0, i)), B: dual(s) ? s.cats.map((_, i) => val(s, 1, i)) : null, step: s.step, max: s.max, key: s.key, sel: s.sel.slice(), total: total(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    hidden: (ctx, k, i) => isQb(ctx.s, k, i) && !ctx.shown(`v${k}_${i}`),
    labOn: (ctx, k, i) => { const s = ctx.s; return s.showV || !!s.lab[k + '_' + i] || s.sel.some(q => q[0] === k && q[1] === i) || (isQb(s, k, i) && ctx.shown(`v${k}_${i}`)); },
    bars(ctx) {
      const s = ctx.s, n = s.cats.length, slot = (X1 - X0) / n, y0 = Y0(s), y1 = Y1(s), sel = ctx.sel || {};
      let g = `<rect class="w4-plot${sel.bg ? ' hi' : ''}" data-bg="1" x="${X0}" y="${y0 - 14}" width="${X1 - X0}" height="${y1 - y0 + 14}"/>`;
      for (let v = 0; v <= s.max + 1e-9; v += s.step) { const y = yOf(s, v); g += `<line class="${v ? 'w4-gl' : 'w4-ax'}" x1="${X0}" y1="${y}" x2="${X1}" y2="${y}"/>` + W4.txt(X0 - 14, y, String(+v.toFixed(2)), 22, 'w4-t', 'end'); }
      if (s.step > 1) for (let v = s.step / 2; v < s.max; v += s.step) g += `<line class="w4-half" x1="${X0 - 8}" y1="${yOf(s, v)}" x2="${X0}" y2="${yOf(s, v)}"/>`;
      g += `<line class="w4-ax" x1="${X0}" y1="${y0 - 14}" x2="${X0}" y2="${y1}"/>`;
      if (s.axis) g += `<text class="w4-t" x="30" y="${(y0 + y1) / 2}" font-size="22" text-anchor="middle" dominant-baseline="middle" transform="rotate(-90 30 ${(y0 + y1) / 2})" pointer-events="none">${esc(s.axis)}</text>`;
      const ser = dual(s) ? [0, 1] : [0], bw = dual(s) ? slot * 0.34 : slot * 0.56;
      s.cats.forEach((c, i) => {
        const cx = X0 + slot * (i + 0.5);
        ser.forEach(k => {
          const v = val(s, k, i), x = dual(s) ? cx - bw + k * bw : cx - bw / 2, picked = s.sel.some(q => q[0] === k && q[1] === i), h = this.hidden(ctx, k, i), y = yOf(s, fin(v) ? v : 0), col = s.col[`b${k}_${i}`] || COLS2[k];
          g += `<g data-b="${k}_${i}"><rect class="w2-hit" x="${x - 4}" y="${y0 - 14}" width="${bw + 8}" height="${y1 - y0 + 14}"/>`;
          if (h) g += `<rect class="w4-qbar" x="${x}" y="${y0 + 10}" width="${bw}" height="${y1 - y0 - 10}"/>` + W4.txt(x + bw / 2, y1 - 34, '?', 36, 'w4-tq');
          else g += `<rect class="w4-bar${picked || sel.b === k + '_' + i ? ' hi' : ''}" x="${x}" y="${y}" width="${bw}" height="${Math.max(0, y1 - y)}" style="fill:${col}"/>` +
            `<rect class="w4-bartop" data-top="${k}_${i}" x="${x + 4}" y="${y - 8}" width="${bw - 8}" height="14" rx="7"/>` +
            (this.labOn(ctx, k, i) && fin(v) ? W4.txt(x + bw / 2, y - 26, String(v), 26, isQb(s, k, i) ? 'w4-tok' : 'w4-t') : '');
          g += '</g>';
        });
        g += W4.txt(cx, y1 + 30, c, W4.fitSize(c, slot, 24, 16));
      });
      if (s.xlabel) g += W4.txt((X0 + X1) / 2, y1 + 68, s.xlabel, 22);
      if (s.title) g += W4.txt((X0 + X1) / 2, 30, s.title, W4.fitSize(s.title, X1 - X0, 26), 'w4-t');
      if (dual(s)) [0, 1].forEach(k => { const lx = X1 - 340 + k * 170, ly = s.title ? 64 : 24; g += `<rect class="w4-key" x="${lx}" y="${ly - 12}" width="28" height="24" style="fill:${COLS2[k]}"/>` + W4.txt(lx + 38, ly, sname(s, k), W4.fitSize(sname(s, k), 130, 20), 'w4-t', 'start'); });
      return { g, H: y1 + (s.xlabel ? 92 : 58) };
    },
    pics(ctx) {
      const s = ctx.s, P = PS(s), PX0 = PX0s(s), WP = PW(s), sel = ctx.sel || {}, f = W4.T2().PIC ? (W4.T2().PIC(s.icon) || W4.T2().PIC('circle')) : null, RH = P + 18, y00 = s.title ? 50 : 14;
      ctx._uid = ctx._uid || Math.random().toString(36).slice(2, 7);
      let g = s.title ? W4.txt(WP / 2, 28, s.title, W4.fitSize(s.title, WP - 40, 26)) : '';
      g += `<rect class="w4-plot${sel.bg ? ' hi' : ''}" data-bg="1" x="0" y="${y00 - 6}" width="${WP}" height="${s.cats.length * RH + 4}"/>`;
      s.cats.forEach((c, i) => {
        const y = y00 + i * RH, v = val(s, 0, i), h = this.hidden(ctx, 0, i), picked = s.sel.some(q => q[1] === i), col = s.col[`b0_${i}`];
        g += `<g data-b="0_${i}"><rect class="w4-prow${i % 2 ? ' alt' : ''}${picked || sel.b === '0_' + i ? ' hi' : ''}" x="0" y="${y - 6}" width="${WP}" height="${RH - 4}"/>` + W4.txt(PX0 - 18, y + P / 2, c, W4.fitSize(c, PX0 - 30, 26, 16), 'w4-t', 'end') +
          `<line class="w4-ax" x1="${PX0 - 4}" y1="${y - 6}" x2="${PX0 - 4}" y2="${y + P + 6}"/>`;
        if (h) g += W4.txt(PX0 + 40, y + P / 2, '?', 36, 'w4-tq');
        else if (fin(v)) {
          const kk = v / s.key, whole = Math.floor(kk + 1e-9), part = kk - whole, cnt = whole + (part > 1e-6 ? 1 : 0);
          for (let j = 0; j < cnt; j++) {
            const fr = j < whole ? 1 : part, x = PX0 + 8 + j * (P + 6), id = `w4cp${ctx._uid}_${i}_${j}`;
            const pic = `<svg class="w2-pic w4-pic" x="${x}" y="${y}" width="${P}" height="${P}" viewBox="0 0 100 100">${f ? f(col || null) : ''}</svg>`;
            g += fr < 1 ? `<clipPath id="${id}"><rect x="${x}" y="${y - 2}" width="${P * fr}" height="${P + 4}"/></clipPath><g clip-path="url(#${id})">${pic}</g>` : pic;
          }
          g += `<rect class="w4-bartop" data-top="0_${i}" x="${PX0 + 8 + cnt * (P + 6) - 4}" y="${y + 6}" width="10" height="${P - 12}" rx="5"/>`;
          if (this.labOn(ctx, 0, i)) g += W4.txt(PX0 + 8 + cnt * (P + 6) + 34, y + P / 2, String(v), 26, isQb(s, 0, i) ? 'w4-tok' : 'w4-t');
        }
        g += '</g>';
      });
      const ky = y00 + s.cats.length * RH + 10, kt = `= ${ctx.shown('key') ? s.key : '?'} ${s.unit}`.trim();
      g += `<g data-keybox="1"><rect class="w4-keybox" x="${PX0 - 4}" y="${ky}" width="${Math.min(440, WP - PX0 - 10)}" height="${P + 16}" rx="12"/><svg class="w2-pic w4-pic" x="${PX0 + 12}" y="${ky + 8}" width="${P}" height="${P}" viewBox="0 0 100 100">${f ? f() : ''}</svg>` + W4.txt(PX0 + 26 + P, ky + P / 2 + 8, kt, 28, 'w4-t', 'start') + '</g>';
      return { g, H: ky + P + 30, W: WP };
    },
    demo(ctx, P) { if (!SM) return null; const s = JSON.parse(ctx.start || JSON.stringify(ctx.s)); return DQ.demo(ctx, planOf(s, DQ.info(P)), moveDm); },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, r = s.mode === 'pic' ? this.pics(ctx) : this.bars(ctx);
      const Wd = r.W || W;
      v.box.innerHTML = `<svg viewBox="0 0 ${Wd} ${r.H}" xmlns="${NS}" role="img" aria-label="${s.mode === 'pic' ? 'Picture graph' : 'Bar graph'}">${r.g}</svg>`;
      size(ctx, Wd, r.H);
    },
    pick(ctx, k, i) {
      const s = ctx.s, j = s.sel.findIndex(q => q[0] === k && q[1] === i);
      if (j >= 0) s.sel.splice(j, 1); else { s.sel.push([k, i]); if (s.sel.length > 2) s.sel.shift(); }
      s.rev.diff = false;
    },
    setV(ctx, k, i, p) {
      const s = ctx.s, a = k ? s.B : s.A; let v;
      if (s.mode === 'pic') { const u = picUnit(s), P = PS(s), PX0 = PX0s(s); v = clamp(Math.round(((p[0] - PX0 - 8) / (P + 6)) * s.key / u) * u, 0, s.max); }
      else { const u = snapB(s); v = clamp(Math.round(((Y1(s) - p[1]) / (Y1(s) - Y0(s))) * s.max / u) * u, 0, s.max); }
      v = +v.toFixed(3); if (a[i] === v) return false; a[i] = v; s.rev.tot = false; s.rev.diff = false;
    },
    parts: '[data-b], [data-bg], [data-keybox]',
    partLabel: (ctx, el) => el.dataset.b ? bname(ctx.s, +el.dataset.b[0], +el.dataset.b.slice(2)) : el.dataset.keybox ? 'The key' : 'The graph',
    part(ctx, el) { const b = el.closest && el.closest('.wyt [data-b]'); return b ? 'b' + b.dataset.b : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const m = id.match(/^b([01])_(\d+)$/); if (!m || +m[2] >= ctx.s.cats.length || (+m[1] && !dual(ctx.s))) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a ? bar shows; a bar is picked (its − / + under the picture; 2 picked = compare);
    // the key's ? shows; the graph stops comparing
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const b = el.closest && el.closest('[data-b]'), kb = el.closest && el.closest('[data-keybox]'), bg = el.closest && el.closest('[data-bg]');
      if (b) { const k = +b.dataset.b[0], i = +b.dataset.b.slice(2); if (this.hidden(ctx, k, i)) return ctx.act(() => { s.rev[`v${k}_${i}`] = true; }); return ctx.act(() => this.pick(ctx, k, i)); }
      if (kb) { if (!ctx.shown('key')) return ctx.act(() => { s.rev.key = true; }); return; }
      if (bg && s.sel.length) return ctx.act(() => { s.sel = []; });
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const b = el.closest && el.closest('[data-b]'); if (!b) return null; const k = +b.dataset.b[0], i = +b.dataset.b.slice(2); return this.hidden(ctx, k, i) || isQb(ctx.s, k, i) ? null : { k, i }; },
        over: (ref, p) => { if (!ref.saved) { ctx.save(); ref.saved = true; } this.setV(ctx, ref.k, ref.i, p); ctx.draw(); return { text: bname(ctx.s, ref.k, ref.i) + ': ' + val(ctx.s, ref.k, ref.i), go: true }; },
        drop: (ref, p) => { if (!ref.saved) ctx.save(); this.setV(ctx, ref.k, ref.i, p); ctx.draw(); },
        noRing: () => true,
      });
    },
    barC(ctx, k, i, v) {
      const s = ctx.s; i = Math.min(i, s.cats.length - 1); v = v == null ? (fin(val(s, k, i)) ? val(s, k, i) : 0) : v;
      if (s.mode === 'pic') { const P = PS(s), PX0 = PX0s(s), y = (s.title ? 50 : 14) + i * (P + 18); return P2S(ctx, PX0 + 8 + Math.max(0.5, v / s.key) * (P + 6) - 3, y + P / 2); }
      const n = s.cats.length, slot = (X1 - X0) / n, bw = dual(s) ? slot * 0.34 : slot * 0.56, cx = X0 + slot * (i + 0.5), x = dual(s) ? cx - bw + k * bw : cx - bw / 2;
      return P2S(ctx, x + bw / 2, yOf(s, v) + (v ? 0 : -1));
    },
    firstBar: s => Math.max(0, s.A.findIndex(x => x !== '?')),
    help: [
      { demo: 'drag', say: 'Drag the top of a bar to its number.', show: ctx => { const s = ctx.s, i = def.firstBar(s), v = fin(val(s, 0, i)) ? val(s, 0, i) : 0; return { pts: [def.barC(ctx, 0, i, v), def.barC(ctx, 0, i, Math.min(s.max, v + (s.mode === 'pic' ? 2 * s.key : 2 * s.step)))] }; } },
      { demo: 'tap', say: 'Tap a bar to pick it. Its − and + are under the graph.', show: ctx => ({ tap: true, pts: [def.barC(ctx, 0, def.firstBar(ctx.s), (fin(val(ctx.s, 0, def.firstBar(ctx.s))) ? val(ctx.s, 0, def.firstBar(ctx.s)) : 0) / 2)] }) },
      { demo: 'tap', say: 'Tap two bars to compare them. Tap the ? to see how many more.', show: ctx => ({ tap: true, pts: [def.barC(ctx, 0, Math.min(def.firstBar(ctx.s) + 1, ctx.s.cats.length - 1), 0)] }) },
      { demo: 'field', say: 'Work out the total. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="tot"]')] }) },
    ],
    tips: ['Read the scale first: "What does each line stand for?" Half-way marks help between the lines.',
      'Tap 2 bars to compare: "How many more?" stays ? until students answer.',
      'All to 0 (behind the gear), then students drag each bar to its number from the data.',
      'Pictures shows the same data as a picture graph; each picture is worth the key.'],
    coach: [
      { at: ctx => { const p = def.barC(ctx, 0, def.firstBar(ctx.s)); return p && { left: p[0] - 34, top: p[1] - 24, right: p[0] + 34, bottom: p[1] + 24, width: 68, height: 48 }; }, say: 'Drag the top of a bar to its number.', side: 'right' },
      { at: ctx => { const p = def.barC(ctx, 0, def.firstBar(ctx.s), 0); return p && { left: p[0] - 34, top: p[1] - 80, right: p[0] + 34, bottom: p[1] - 10, width: 68, height: 70 }; }, say: 'Tap two bars to compare them.', side: 'right' },
      { at: ctx => TK.util.elR(ctx, '[data-ck="bar"]'), say: 'Use − and + to change the picked bar.', side: 'above' },
      HELPBTN],
    val, total,
  };
  if (window.AwsajWork) window.AwsajWork.tool(def);   // the set-up field `work` (tk/cube.js)
/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js), the same for the bar graph, picture graph and tally chart: find the
     bar or the row, the tallest one, every one that fits; put the pictures or the marks in; tap how high the bar goes. */
  const AT = window.AwsajDataTap;
  DQ.tryIt = (c, view) => {
    const { D, P, say, s, i, n, k: kind } = c, cats = s.cats, F = AT.fresh, bar = view === 'bar', pic = view === 'pic', one = bar ? 'bar' : 'row', ids = L => L.map(String), S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), last = i === n - 1, dual2 = bar && !!(s.names && s.v2 || (s.B && s.B.length) || Object.keys(Object.assign({}, D.col, D.lab)).some(z => z[0] === '1')), ic = s.icon || 'circle', key = s.key || 1, nf = DQ.nf;
    const G = () => c.ctx._cells, cat = () => cats.map((_, j) => ({ id: '0_' + j, r: bar ? G().cat(j) : pic ? G().cat(j) : G()[j] })), bars = () => cats.flatMap((_, j) => [0, 1].map(q => ({ id: q + '_' + j, r: G().bar(q, j) }))), cand = dual2 ? bars : cat, nc = F(D.col, P.col), ring = F(D.ring, P.ring), v = id => D.set && D.set[id] != null ? D.set[id] : view === 'tally' ? s.cnt[+id.slice(2)] : DQ.valOf(s, +id[0], +id.slice(2));
    const Cap = t => { t = String(t); return AT.esc(t.charAt(0).toUpperCase() + t.slice(1)); }, pl = (m, w) => `${m} ${w}${m === 1 ? '' : w === 'box' ? 'es' : 's'}`, low = t => String(t).toLowerCase();
    if (/^Find the /.test(say) && nc.length === 1 && cats.length > 1 && !String(cats[+nc[0].slice(2)] || '').trim()) return false;
    if (/^Find the /.test(say) && nc.length === 1 && cats.length > 1) return { ask: `${S[0]} Tap it.`, cand, ans: nc, hint: `Read the names ${bar ? 'under the bars' : 'at the start of the rows'}.` };
    if (kind === 'most' && !i && cats.length > 1) { const w = (c.Ds[n - 1].ring || [])[0], m = say.match(/The (tallest|shortest|longest) (bar|row) has/), g = say.match(/Find the (greatest|smallest)/); if (w && (m || g)) return { ask: m ? `Which ${m[2]} is the ${m[1]}? Tap it.` : `Which ${one} has the ${g[1] === 'greatest' ? 'most' : 'least'}? Tap it.`, cand, ans: [w], hint: bar ? 'Look at the tops of the bars.' : 'Look at each row.' }; }
    if (kind === 'most' && i === 1 && n === 3) { const m = say.match(/^(The (?:greatest|smallest) is) ([\d,.]+)\.$/); if (m) return { ask: `${m[1]} [[${m[2]}]].`, hint: bar ? 'Go from the top of the bar to the scale.' : 'Look at that row again.' }; }
    const W = [...AT.el(c.html).querySelectorAll('.dm-a')].map(x => x.textContent.trim());
    { const m = say.match(/^These have ([\d,]+):/); if (m && ring.length) return { ask: `Which ones have ${m[1]}? Tap them.`, cand, ans: ring, hint: `We look for ${m[1]}.` }; }
    if (last && ring.length && W.length && !W.some(x => /^[\d,.]+$/.test(x)) && !ring.some(z => P.col && P.col[z]) && cats.length > ring.length && W.join(' ').split(/, | and /).every(x => cats.some(z => low(z) === low(x)))) { const p = c.all[i - 1] || '', q = p.match(/(above|under) (\d[\d,.]*)/); return { ask: q ? `Which ones are ${q[1] === 'above' ? 'more' : 'less'} than ${q[2]}? Tap them.` : `${AT.blank(c.html).t} Tap it.`, cand, ans: ring, hint: q ? `${q[2]} itself does not count.` : 'Look at each one.' }; }
    /* draw: put in the pictures or the marks; how high the bar goes */
    const drawn = kind === 'draw' && D.set && P.set ? Object.keys(D.set).filter(z => D.set[z] !== P.set[z]) : [], draws = kind === 'draw' && c.Ds[0].set && Object.keys(c.Ds[0].set).every(z => !c.Ds[0].set[z] || c.Ds[0].set[z] === c.Ds[n - 1].set[z]);
    if (kind === 'draw' && last && /^It is done/.test(say)) return false;
    if (drawn.length === 1 && draws && !P.set[drawn[0]]) {
      const z = drawn[0], j = +z.slice(2), X = D.set[z], base = JSON.parse(JSON.stringify(P)); delete base.foot; base.col = {}; base.runs = []; base.guide = []; const row = () => [bar || pic ? G().cat(j) : G()[j]][0], nm = Cap(cats[j]);
      if (pic && Number.isInteger(X / key) && X / key < 13) { const ask = key > 1 ? `${nm} is ${nf(X)}. 1 ${ic} is ${nf(key)}. Tap the row to put in the ${ic}s.` : `${nm} is ${nf(X)}. Tap the row to put in ${pl(X, ic)}.`, go = { ask, dm: base, add: { to: X / key, max: X / key + 2, set: (E, m) => { E.set[z] = m * key; }, at: row }, hint: null }; if (key > 1) go.alt = null; return go; }
      if (view === 'tally' && X && X < 16) return { ask: `${nm} is ${X}. Tap the row to draw ${pl(X, 'mark')}.`, dm: base, add: { to: X, max: X + 2, set: (E, m) => { E.set[z] = m; }, at: row }, alt: X % 5 ? null : `${nm} is ${X}. 1 gate is 5. We draw [[${X / 5}]] gate${X > 5 ? 's' : ''}.` };
      if (view === 'tally' && X && X % 5 === 0) return { ask: `${nm} is ${X}. 1 gate is 5. We draw [[${X / 5}]] gates.`, hint: 'Count in 5s, 1 for each gate.' };
    }
    if (bar && kind === 'draw' && nc.length === 1 && Object.keys(D.set || {}).length && drawn.length === 1 && !P.set[drawn[0]]) { const z = drawn[0], j = +z.slice(2), X = D.set[z], step = s.step || 1; if (Math.abs(X / step - Math.round(X / step)) < 1e-6 && X > 0) return { ask: `${Cap(cats[j])} is ${nf(X)}. How high does the bar go? Tap the place.`, cand: () => G().tick.filter(t => t > 0).map(t => ({ id: t, r: G().level(0, j, t) })), ans: [X], hint: 'Go up from the name. Read the scale.' }; }
    /* tally marks: the gates first, then all of them */
    if (view === 'tally') {
      if (kind === 'count' && /^Look for the gates/.test(say) && s.cats.length === 1) { const N = v('0_0'), g = Math.floor(N / 5), r = N % 5, ctx = c.ctx; if (g && (g > 1 || r)) return { ask: '1 gate is 5 marks. Tap every gate.', cand: () => Array.from({ length: g + (r ? 1 : 0) }, (_, q) => { const [x, y0, u, h] = ctx._mark(0, q * 5 + 1), m = q < g ? 5 : r; return { id: 'g' + q, r: [x - u * .6, y0 - 6, u * (m === 5 ? 4.3 : m - 1 + 1.2), h + 12] }; }), ans: Array.from({ length: g }, (_, q) => 'g' + q), hint: 'A gate has a line across it.' }; }
      if (/^Count (the gates )?in 5s/.test(say) && W.length === 0) { const z = (D.runs || [])[0], N = z && v(z), g = N ? Math.floor(N / 5) : 0; const r = N % 5; if (g) return { ask: `${g > 1 ? `Count the gates in 5s. They are [[${g * 5}]] marks.` : 'The gate is 5 marks.'}${r ? ` ${r > 1 ? 'The single marks are' : 'The single mark is'} [[${r}]].` : ''}`, hint: 'Count the gates first. Then count the single marks.' }; return false; }
    }
    if (pic && /^Count in \d+s?:/.test(say) && !W.length) { const z = (D.runs || [])[0], N = z && v(z), w = Math.floor(N / key + 1e-9); if (N) return { ask: `Count the ${N % key ? 'whole ' : ''}${ic}s in this row. There ${w === 1 ? 'is' : 'are'} [[${w}]].`, hint: 'Touch each one as you count.' }; }
    { const m = say.match(/^(.*?): (?:count |draw )?(?:count in ([\d,]+)s: )?[\d,]+(?:, [\d,]+)*(?: \.\.\. [\d,]+)?\. That is ([\d,]+)\.$/); if (m && !(kind === 'draw' && draws)) return { ask: `${Cap(m[1])}: ${pic ? `count in ${m[2] || nf(key)}s` : 'count in 5s, then in 1s'}. That is [[${m[3]}]].` }; }
    const q = AT.boxes(c.html, (w, a) => a && cats.some(x => low(x) === low(w)) && cats.length > 1 ? AT.rnd([w].concat(cats.filter(x => low(x) !== low(w)).slice(0, 3))) : null); return q ? { ask: q.replace(/^\s*:\s*/, 'It is ') } : null;
  };
  DQ.valOf = (s, k, i) => val(s, k, i);
  // the set-up field `work`, kind bars: find the bar, the bars that are the answer
  function tryBars(c) {
    const w = c.s.work, B = w.bars, i = c.i, say = w.say[i].split(' // ')[0], low = x => String(x).toLowerCase().trim(), wk = Math.max(0, i - 1), nm = B.map(b => low(b[0])), cand = B.map((b, j) => ({ id: j, q: `[data-wk^="p${j}_"], [data-wk="n${j}"]` })), A = [...say.matchAll(/\[(.*?)\]/g)].flatMap(m => m[1].split(/, | and /)), H = A.map(x => nm.indexOf(low(x))), S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), up = B.every(b => b[1].every(p => (p[2] || 0) <= wk));
    if (B.length > 1 && new Set(nm).size === nm.length) {
      if (i === c.n - 1 && A.length && H.every(x => x >= 0) && H.length < B.length && up && !A.every(x => /^\d+$/.test(x))) return { ask: `${AT.blank(c.html).t} Tap ${H.length > 1 ? 'the bars' : 'the bar'}.`, cand, ans: H, hint: 'Look at the tops of the bars.', dm: { wk } };
      const f = S.map(AT.plain).find(t => /^(Find|Go to|Look at) /.test(t)), h = f ? nm.map((x, j) => AT.reN(x).test(f) ? j : -1).filter(j => j >= 0) : []; if (h.length === 1 && !A.length && up) return { ask: `${f} Tap the bar.`, cand, ans: h, hint: 'Read the names under the bars.', dm: { wk } };
    }
    const q = AT.boxes(c.html, (x, a) => a && nm.includes(low(x)) ? AT.rnd([x].concat(B.map(b => String(b[0])).filter(z => low(z) !== low(x)).slice(0, 3))) : null); return q ? { ask: q } : null;
  }
  if (AT) AT.tool(def, c => c.s.work ? c.s.work.do === 'bars' ? tryBars(c) : null : DQ.tryIt(c, c.s.mode === 'pic' ? 'pic' : 'bar'));
/*END TRY*/
  TK.define(def);
})();
