/* AwsajChart, part 2 (22 Dec): more kinds of problem for the Show me of the Multiplication chart and the 1 to 100 chart.
   tk/chartplan.js asks here when none of its own plans fits. The same rules hold: the plan works with the problem's own numbers,
   and when they do not agree with the problem's answer there is no plan.

   times:   facts several facts in one problem   claims True / False lists   rule divisibility (digit sum, ones digit)
            comfac common factors   factors all the factors of 24   compare 7 × 5 ? 5 × 8   table the rule of an In / Out table
            ratio 3 red for every 4 yellow   part 75 ÷ 5 (50 and 25)   split 14 × 3 from 12 × 3   family the facts of an array
            listed multiples with no answer line   venn sort the multiples   pattern the ones digits of a column
   hundred: claims   make100   subset "all multiples of 10 are multiples of 5"   ahead counts on from 57   say Will Saad say 26?
            wrong the number that does not belong   venn   groups 4 × 10, 6 fives   money   order   compare   fill the 120 chart */
(function () {
  'use strict';
  const API = window.AwsajChart; if (!API) return;
  const K = API.K, { E, Y, O, PU, A, EQL, isI, uniq, sorted, list, read, mults, isPrime, gcd, prob, mo, readCol, readRows, find, land, TS, C, hopsH, chipsIn, fact, chain, inCol, addSub, isMult, seqPlan, wordNum, two } = K;
  const op = x => `<span class="eq-op">${x}</span>`, fm = n => n.toLocaleString('en-US'), range = (a, b) => Array.from({ length: Math.max(0, b - a + 1) }, (_, i) => a + i), numsOf = s => (String(s).match(/\d+/g) || []).map(Number);
  const lcm = (a, b) => a * b / gcd(a, b), factorsOf = n => range(1, n).filter(k => n % k === 0), last = l => l[l.length - 1], S_ = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const okAns = (P, v) => !P.ans.length || P.ans.includes(v), sameL = (a, b) => sorted(uniq(a)).join() === sorted(uniq(b)).join();
  // the answer in words, or the end of the text when the slide has no answer line
  const said = P => P.at || P.t;

  /* ---------------- numbers the slide's boxes run together ("9151721" is 9, 15, 17, 21) */
  function splits(str, pred, max) {
    const out = [], go = (i, L) => { if (out.length > (max || 40)) return; if (i === str.length) { out.push(L); return; } for (let n = 1; n <= 3 && i + n <= str.length; n++) { const x = str.slice(i, i + n); if (x[0] === '0' && n > 1) break; if (!pred || pred(+x, L)) go(i + n, L.concat(+x)); } };
    go(0, []); return out;
  }
  // "50464238" is 50, 46, 42, 38: three numbers or more with the same step
  function apRun(run, min) {
    for (let a = 1; a <= 3; a++) for (let b = 1; b <= 3; b++) {
      const x = +run.slice(0, a), y = +run.slice(a, a + b), d = y - x; if (run.length < a + b || String(x).length !== a || String(y).length !== b || !d || Math.abs(d) > 50) continue;
      let v = x, s = '', L = []; while (s.length < run.length && v >= 0) { s += v; L.push(v); v += d; }
      if (s === run && L.length >= (min || 3)) return { d, L };
    }
    return null;
  }
  const runsOf = t => (t.match(/\d{3,}/g) || []).sort((a, b) => b.length - a.length);
  // the numbers a problem lists: "24, 30, 34", or a run of boxes that holds every number of the answer
  function listed(P, want) {
    const op2 = [...P.t.matchAll(/[a-f]\) ?(\d{1,3})(?!\d)/g)].map(x => +x[1]); if (op2.length > 2) return uniq(op2);
    const m = /\d{1,3}(?:\s*,\s*(?:and )?\d{1,3})+/.exec(P.t); if (m) return uniq(numsOf(m[0]));
    const sp = P.t.match(/(?:\b\d{1,3} ){2,}\d{1,3}\b/); if (sp) return uniq(numsOf(sp[0]));
    for (const r of runsOf(P.t)) { const S = splits(r).filter(L => want.every(w => L.includes(w)) && uniq(L).length === L.length); if (S.length === 1) return S[0]; }
    return null;
  }

  /* ================ statements, each True or False */
  function claimsOf(P) {
    const t = P.t, out = [], add = (i, o) => out.push(Object.assign({ i }, o)); let m, re;
    re = /(?<![\d×÷] ?)(\d+) × (\d+) ?= ?(\d+) × (\d+)(?! ?[×÷\d])/g; while ((m = re.exec(t))) { const v = m.slice(1).map(Number); add(m.index, { k: 'swap', v, ok: v[0] * v[1] === v[2] * v[3], w: `${v[0]} × ${v[1]} = ${v[2]} × ${v[3]}` }); }
    re = /(?<![\d×÷,] ?)(\d+) × (\d+) ?= ?(\d[\d,]*)(?! ?[×÷\d])/g; while ((m = re.exec(t))) { const v = m.slice(1).map(x => +x.replace(/,/g, '')); add(m.index, { k: 'fact', v, ok: v[0] * v[1] === v[2], w: `${v[0]} × ${v[1]} = ${fm(v[2])}` }); }
    re = /(?<![\d×÷] ?)(\d+) ÷ (\d+) ?= ?(\d+)(?! ?[×÷\d])/g; while ((m = re.exec(t))) { const v = m.slice(1).map(Number); if (v[0] % v[1] === 0) add(m.index, { k: 'div', v, ok: v[0] / v[1] === v[2], w: m[0] }); }
    re = /\b(\d+) (?:is|are) an? (common )?(multiple|factor)s? of (\d+)(?: and (\d+))?/g; while ((m = re.exec(t))) { const n = +m[1], ks = [+m[4]].concat(m[5] ? [+m[5]] : []), f = m[3] === 'factor'; add(m.index, { k: f ? 'fac' : 'mult', n, ks, ok: ks.every(k => f ? k % n === 0 : n % k === 0), w: m[0].replace(/ common/, ' common') }); }
    re = /\b(\d+) is in the (\d+) times[- ]table/g; while ((m = re.exec(t))) add(m.index, { k: 'mult', n: +m[1], ks: [+m[2]], ok: +m[1] % +m[2] === 0, w: m[0] });
    re = /(?<!\d )\b(\d+): Yes No/g; const c = /count(?:s|ing)? in (\d+)s from 0/i.exec(t); if (c) while ((m = re.exec(t))) add(m.index, { k: 'mult', n: +m[1], ks: [+c[1]], ok: +m[1] % +c[1] === 0, w: `${m[1]} is in the ${c[1]}s count`, yn: true });
    re = /(?<!\d )\b(\d{2}) \+ (\d{2})(?= Yes No)/g; if (/make 100/i.test(t)) while ((m = re.exec(t))) add(m.index, { k: 'sum', v: [+m[1], +m[2]], ok: +m[1] + +m[2] === 100, w: `${m[1]} + ${m[2]}`, yn: true });
    out.sort((a, b) => a.i - b.i);
    const an = (P.at.match(/\b(true|false|yes|no)\b/gi) || []).map(x => /true|yes/i.test(x));
    const pairs = (t.match(/true ?false|yes ?no/gi) || []).length; if (pairs < out.length || out.length < 2 || out.length > 5 || an.length && (an.length < out.length || !out.every((c2, i) => an[i] === c2.ok))) return null;
    return out;
  }
  const verdict = c => A(c.yn ? (c.ok ? 'Yes' : 'No') : c.ok ? 'True' : 'False');

  /* ================ the multiplication chart */
  const div1 = (S, id) => { S.mk[id] = 'a'; };
  function claimsT(P, N, ok) {
    const L = claimsOf(P); if (!L || !L.every(c => c.k === 'swap' ? ok(...c.v) : c.k === 'fact' ? ok(c.v[0], c.v[1]) : c.k === 'div' ? ok(c.v[1], c.v[0] / c.v[1]) : c.k === 'mult' ? c.ks.every(k => ok(k) && c.n / k <= N) : c.k === 'fac' ? ok(c.n) && c.ks.every(k => k / c.n <= N) : false)) return null;
    const steps = L.map(c => {
      if (c.k === 'swap') { const [a, b, x, y] = c.v; return { say: `${a} × ${b} is ${O(a * b)}. ${x} × ${y} is ${PU(x * y)}. ${c.ok ? 'The same' : 'Not the same'}: ${verdict(c)}.`, run: TS(S => { S.seg = [{ c: b, to: a }, { c: y, to: x }]; S.mk = { [`${a}_${b}`]: 'a', [`${x}_${y}`]: 'a' }; }), anim: land([a, b], [x, y]) }; }
      if (c.k === 'fact') { const [a, b, r] = c.v; return { say: `Row ${a} and column ${b} meet at ${A(a * b)}. ${c.ok ? c.w : `It is not ${fm(r)}, so ${c.w}`} is ${verdict(c)}.`, run: TS(S => { S.hit = [a, b]; S.rev.p = true; }), anim: readCol(b, 1, a) }; }
      if (c.k === 'div') { const [a, b] = c.v, q = a / b; return { say: `Read down the ${b}s column to ${O(a)}. It is row ${A(q)}. ${c.w} is ${verdict(c)}.`, run: TS(S => { S.seg = [{ c: b, to: q }, { r: q, to: b }]; S.mk = { [`${q}_${b}`]: 't', [`${q}_0`]: 'a' }; }), anim: readCol(b, 1, q) }; }
      const ks = c.k === 'fac' ? [c.n] : c.ks, ns = c.k === 'fac' ? c.ks : [c.n], bad = c.k === 'fac' ? ns.find(n => n % c.n) : ks.find(k => c.n % k);
      return { say: `${c.w[0].toUpperCase() + c.w.slice(1)}? ${c.k === 'fac' ? `Read down the ${c.n}s column. ${c.ok ? `${list(ns)} ${ns.length > 1 ? 'are' : 'is'} there` : `${bad} is not there`}` : c.ok ? `${c.n} is in the ${list(ks.map(k => k + 's'))} column${ks.length > 1 ? 's' : ''}` : `${c.n} is not in the ${bad}s column`}: ${verdict(c)}.`,
        run: TS(S => { S.seg = ks.map(k => ({ c: k, to: Math.min(N, Math.ceil(Math.max(...ns) / k)) })); ks.forEach(k => ns.forEach(n => { if (n % k === 0) div1(S, `${n / k}_${k}`); })); }), anim: readCol(last(ks), 1, Math.min(N, Math.ceil(Math.max(...ns) / last(ks)))) };
    });
    const c = L[0]; last(steps).say += E.end('Read down the columns to check each one.', c.k === 'fact' ? `${E.b(c.v[0])} times ${E.b(c.v[1])} is ${E.b(c.v[0] * c.v[1])}.` : c.k === 'swap' ? `Turn it around. The answer stays the same.` : c.k === 'fac' ? `Factors divide with ${E.b('0')} left.` : `A multiple is in the column.`);
    return { kind: 'claims', eq: () => op('True or false?'), steps };
  }
  // 2 or more facts on one slide: "36 ÷ 6 = 63 ÷ 9 ="
  function factsOf(P, ok) {
    if (/ of \d|true|false|\//i.test(P.t) || /[+]|\d ?- ?\d/.test(P.t)) return null;
    const L = []; let m; const re = /(?<![\d×÷] ?)(\d+) ?([×÷]) ?(\d+) ?= ?(?=\d+ ?[×÷]|$|\?|[a-z,;.]|\d+[;,·]|\d+ \d+ ?[×÷])/gi;
    while ((m = re.exec(P.t))) { const a = +m[1], b = +m[3], r = m[2] === '×' ? a * b : a / b; if (!isI(r) || !(m[2] === '×' ? ok(a, b) : ok(b, r))) return null; if (!L.some(x => x.a === a && x.b === b && x.op === m[2])) L.push({ a, b, op: m[2], r }); }
    const all = (P.t.match(/[×÷]/g) || []).length; return L.length < 2 || L.length > 5 || all > L.length + (P.at ? 0 : 1) || P.ans.length && !L.every(x => P.ans.includes(x.r)) ? null : L;
  }
  const factsEq = L => done => L.length > 3 ? op(`${L.length} facts`) : L.map(x => `${E.g(x.a)}${E.op(x.op === '×' ? '*' : '/')}${E.g(x.b)}${EQL}${E.a(x.r, done)}`).join(op(' , '));
  const factsEnd = z => E.end(z.op === '×' ? `${S_(z.a, 'group')} of ${z.b} ${z.a === 1 ? 'is' : 'are'} ${z.r}.` : `${z.r} × ${z.b} = ${z.a}.`, `${E.b(z.a)} ${z.op === '×' ? 'times' : 'divided by'} ${E.b(z.b)} is ${E.b(z.r)}.`);
  function factsT(P, N, ok) {
    const L = factsOf(P, ok); if (!L) return null;
    const steps = L.map(x => { const row = x.op === '×' ? x.a : x.r, col = x.b, T = row * col; return x.op === '×'
      ? { say: `Read down the ${Y(col)}s column ${Y(row)} ${row === 1 ? 'row' : 'rows'}. ${x.a} × ${x.b} = ${A(x.r)}.`, run: TS(S => { S.hit = [row, col]; S.rev.p = true; }), anim: readCol(col, 1, row) }
      : { say: `Read down the ${Y(col)}s column to ${Y(T)}. It is row ${A(row)}. ${x.a} ÷ ${x.b} = ${A(x.r)}.`, run: TS(S => { S.seg = [{ c: col, to: row }, { r: row, to: col }]; S.mk = { [`${row}_${col}`]: 't', [`${row}_0`]: 'a' }; }), anim: readCol(col, 1, row) }; });
    last(steps).say += factsEnd(last(L));
    return { kind: 'facts', eq: factsEq(L), steps };
  }
  // divisibility rules: the digit sum (3, 9), the ones digit (2, 5, 10), both (6); the chart shows where the digit sum lands
  function ruleOf(P) {
    const t = P.t, m = /check (\d[\d,]*) for ([\d, and]+?)(?=\.|,? for|\?|$| use| explain)/i.exec(t.replace(/,? (?:and )?for (?=\d)/g, ', ').replace(/check (\d[\d,]*), /i, 'check $1 for ')) || /\bis (\d[\d,]*) divisible by (\d+(?:(?:, | and |, and )\d+)*)/i.exec(t) || /\b(\d{2,}) books are packed in boxes of ([\d, or]+)/i.exec(t); if (!m) return null;
    const n = +m[1].replace(/,/g, ''), ks = uniq(numsOf(m[2])); if (!ks.length || ks.length > 5 || !ks.every(k => [2, 3, 5, 6, 9, 10].includes(k))) return null;
    const ds = String(n).split('').map(Number), sum = ds.reduce((a, b) => a + b, 0), res = ks.map(k => ({ k, yes: n % k === 0 })); if (sum < 1) return null;
    const w = /^\W*(yes|no)\b/i.exec(P.at); if (w && ks.length === 1 && /yes/i.test(w[1]) !== res[0].yes) return null;
    return { n, ds, sum, res };
  }
  const ruleSay = (R, x) => { const o = R.n % 10, yn = A(x.yes ? 'Yes' : 'No'); return x.k === 6 ? `6 needs 2 and 3. Ones digit ${O(o)}: ${o % 2 ? 'odd' : 'even'}. Digit sum ${PU(R.sum)}: ${R.sum % 3 ? 'not ' : ''}in the 3s. ${yn}.` : x.k === 3 || x.k === 9 ? `${PU(R.sum)} is ${x.yes ? '' : 'not '}in the ${x.k}s. Divisible by ${x.k}? ${yn}.` : `The ones digit is ${O(o)}. Divisible by ${x.k}? ${yn}.`; };
  function rulePlan(P, stepFor, sumStep) {
    const R = ruleOf(P); if (!R) return null; const need = R.res.some(x => x.k % 3 === 0), steps = [];
    const res = R.res.length > 4 ? R.res.slice() : R.res; if (need) steps.push(sumStep(R)); 
    for (let i = 0; i < res.length; i += res.length > 4 ? 2 : 1) { const g = res.slice(i, i + (res.length > 4 ? 2 : 1)); steps.push(stepFor(R, last(g), g.map(x => ruleSay(R, x)).join('<br>'))); }
    if (steps.length < 2 || steps.some(s => !s)) return null; const z = last(res), k3 = z.k % 3 === 0;
    last(steps).say += E.end(k3 ? `For 3 and 9, the digit sum tells you.` : 'For 2, 5 and 10, the ones digit tells you.', k3 ? `Add the digits. Then check the ${E.b(z.k === 6 ? 3 : z.k)}s.` : `Look at the ones digit: ${E.b(R.n % 10)}.`);
    return { kind: 'rule', eq: done => `${E.g(fm(R.n))}${op('divisible by')}${R.res.map(x => E.g(x.k)).join(op(','))}${op('?')}`, steps };
  }
  const digitSay = R => `Add the digits: ${R.ds.join(' + ')} = ${PU(R.sum)}.`;
  function ruleT(P, N) {
    return rulePlan(P, (R, x, say) => { const k = x.k === 6 ? 3 : x.k; if (k % 3) return { say, run: TS(S => { S.hc = k; }), anim: readCol(k, 1, N) };
      const f = R.sum / k, to = Math.ceil(f); if (to > N) return null; return { say, run: TS(S => { S.seg = [{ c: k, to }]; if (isI(f)) S.mk = { [`${f}_${k}`]: 'a' }; }), anim: readCol(k, 1, to) }; },
      R => ({ say: digitSay(R) + ' Now look for it on the chart.', run: TS(() => { }), anim: find([0, R.res.map(x => x.k).find(k => k % 3 === 0) === 9 ? 9 : 3]) }));
  }
  // a number past the end of its column: 57 = 30 + 27, both in the 3s column. The quotient in parts: 135 ÷ 3 is 120 and 15
  function partT(P, N, ok) {
    const t = P.t; let m = /(?<![\d×÷+] ?)(\d[\d,]*) ÷ (\d+)(?!\d)/.exec(t), v = null, claim = null;
    if (!m) m = /(\d+) into \d+ and \d+ to divide by (\d+)/i.exec(t);
    if (!m) { m = /\bis (\d+) (?:a multiple of|divisible by) (\d+)/i.exec(t); if (m) claim = 'is'; }
    { const z = /\bis (\d+) prime/i.exec(t) || /(\d+) is prime because/i.exec(t); if (z) { m = z; const n = +m[1], k = range(2, 12).find(x => n % x === 0); if (!k || n / k <= N || isPrime(n)) return null; m = [0, m[1], String(k)]; claim = 'prime'; } }
    if (!m) return null;
    const n = +m[1].replace(/,/g, ''), k = +m[2]; if (!ok(k) || k < 2) return null; const q = Math.floor(n / k), r = n - q * k; if (q <= N || q > 999 || claim && r) return null; v = q;
    if (!claim && !/into \d+ and/.test(t) && P.ans.length && !(P.ans.includes(q) || P.ans.includes(q * k))) return null; if (!claim && r && !/ r |remainder|left/i.test(P.t + P.at)) return null;
    const parts = String(q).split('').map((d, i, a) => [+d, Math.pow(10, a.length - 1 - i)]).filter(x => x[0]); if (parts.length > 4) return null;
    const TW = { 1: '', 10: 'tens', 100: 'hundreds' }, qs = parts.map(([d, u]) => d * u);
    const steps = parts.map(([d, u], i) => ({ say: `Row ${d} and column ${k} meet at ${Y(d * k)}.` + (u > 1 ? ` ${d * k} ${TW[u]} is ${fm(d * k * u)}.` : '') + ` So ${fm(d * k * u)} ÷ ${k} = ${O(d * u)}.`, run: TS(S => { S.seg = [{ c: k, to: d }, { r: d, to: k }]; S.mk = { [`${d}_${k}`]: 't' }; }), anim: readCol(k, 1, d) }));
    const ps = parts.map(([d, u]) => fm(d * u * k)), sum = `${qs.join(' + ')}${qs.length > 1 ? ` = ${A(q)}` : ''}`;
    steps.unshift({ say: `${fm(n)} is past the ${k}s column. Break it up: ${ps.map(x => Y(x)).join(' + ')}${r ? ` and ${r} left` : ''}.`, run: TS(S => { S.hc = k; }), anim: find([0, k]) });
    steps.push({ say: (claim === 'prime' ? `${sum}. So ${n} = ${k} × ${A(q)}. ${A(`${n} is not prime`)}.` : claim ? `${sum}. So ${n} = ${q} × ${k}. ${A('Yes')}.` : `Add the parts: ${sum}.${r ? ` ${r} is left.` : ''}<br>So ${fm(n)} ÷ ${k} = ${A(r ? `${q} r ${r}` : q)}.`) + E.end(claim === 'prime' ? `${k} is a factor, so it has more than 2 factors.` : `Easy parts, then add. ${q} × ${k} = ${fm(q * k)}.`, claim === 'prime' ? `${E.b(n)} is in the ${E.b(k)}s. Not prime.` : `${E.b(fm(q * k))} divided by ${E.b(k)} is ${E.b(q)}.`),
      run: TS(S => { S.seg = [{ c: k, to: Math.max(...parts.map(x => x[0])) }]; S.mk = Object.fromEntries(parts.map(([d]) => [`${d}_${k}`, 't'])); }), anim: land(...parts.map(([d]) => [d, k])) });
    return steps.length <= 6 ? { kind: 'part', eq: done => claim === 'prime' ? `${op('Is')}${E.g(n)}${op('prime?')}${E.a('No', done)}` : claim ? `${op('Is')}${E.g(n)}${op('in the')}${E.g(k + 's')}${op('?')}${E.a('Yes', done)}` : `${E.g(fm(n))}${E.op('/')}${E.g(k)}${EQL}${E.a(r ? `${q} r ${r}` : q, done)}`, steps } : null;
  }
  // 14 × 3 from 12 × 3 and 2 × 3; 18 × 10 from 10 × 10 and 8 × 10
  function splitT(P, N, ok) {
    const m = /to find (\d+) × (\d+)/i.exec(P.t) || /(\d+) × (\d+)\. use the ten frames/i.exec(P.t) || /^(\d+) × (\d+)(?= ?=)/.exec(P.t); if (!m) return null;
    const a = +m[1], b = +m[2], v = a * b, p = has12(P.t, b) ? 12 : 10, L = []; if (!ok(b) || a <= N || a > 29 || !okAns(P, v)) return null; for (let r = a; r > 0; r -= p) L.push(Math.min(p, r)); if (L.length > 3) return null; const col = [O, PU, Y];
    return { kind: 'split', eq: done => `${E.g(a)}${E.op('*')}${E.g(b)}${EQL}${E.a(v, done)}`, steps: [{ say: `${a} rows is past the chart. ${a} is ${L.map((x, i) => col[i](x)).join(' and ')}.`, run: TS(S => { S.hc = b; }), anim: find([0, b]) }]
      .concat(L.map((x, i) => ({ say: `Row ${col[i](x)} and column ${b} meet at ${col[i](x * b)}. ${x} × ${b} = ${col[i](x * b)}.`, run: TS(S => { S.seg = [{ c: b, to: x }]; S.mk = { [`${x}_${b}`]: 't' }; }), anim: readCol(b, 1, x) })))
      .concat([{ say: `Add: ${L.map((x, i) => col[i](x * b)).join(' + ')} = ${A(v)}.<br>So ${a} × ${b} = ${A(v)}.` + E.end(`${list(L)} groups make ${a} groups.`, `${E.b(a)} groups of ${E.b(b)} is ${E.b(v)}.`), run: TS(S => { S.seg = [{ c: b, to: p }]; L.forEach(x => { S.mk[`${x}_${b}`] = 't'; }); }), anim: land(...uniq(L).map(x => [x, b])) }]) };
  }
  const has12 = (t, b) => new RegExp(`\\b12 × ${b}\\b`).test(t);
  const pairStr = n => { const o = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) o.push([a, n / a]); return o; };
  // all the factors of n: every place n stands on the chart gives a pair
  function factorsT(P, N) {
    const t = P.t; if (/common|venn|prime factor/i.test(t)) return null; let one = 0, claim = '';
    let m = /factor (?:pairs?|bug|rainbow)[^.?!\d]*?(?:of|for)\s+(\d+)|\bfactors? of (\d+)|(\d+) (?:does not have any factors|counters|squares|cubes|chairs|stickers)\b[^.]*\.? ?[^.]*equal rows/i.exec(t), n = m && +(m[1] || m[2] || m[3]);
    if (!n) { m = /\bis (\d+) prime/i.exec(t); if (m) { n = +m[1]; claim = 'prime'; } } if (!n) { m = /number (\d+) does not have any factors/i.exec(t); if (m) n = +m[1]; }
    if (!n || n < 2 || n > N * N || /\bnot a factor/i.test(t)) return null;
    const pr = pairStr(n), fs = factorsOf(n), on = pr.filter(p => p[1] <= N), off = pr.filter(p => p[1] > N), f2 = new RegExp(`factors of ${n}(?: are|:)\\s*((?:\\d+(?:, | and |, and )?)+)`, 'i').exec(P.at), an = f2 ? numsOf(f2[1]) : P.ans;
    if (/give a factor pair/i.test(t)) one = 1; const pick = /which is a factor pair/i.test(t), wh = /which is a factor of/i.test(t);
    if (!claim && an.length && (!an.every(v => v === n || fs.includes(v)) && !/pairs|row/i.test(t) || /pairs of \d+/i.test(t) && (t.match(/pairs of \d+/gi) || []).length > 1)) return null;
    if (claim && P.at && /^\W*no\b/i.test(P.at) === isPrime(n)) return null; if (!on.length || on.length > 4 || /more factor|which number|exactly|two numbers/i.test(t)) return null;
    const mk = k => Object.fromEntries(on.slice(0, k).map(([a, b]) => [`${a}_${b}`, 'a'])), steps = [], W = p => A(`${p[0]} × ${p[1]}`);
    steps.push(off.length ? { say: `Look for ${Y(n)}. Start with 1: ${off.map(W).join(' ')}. ${off.length > 1 ? 'These are' : 'It is'} past the edge of the chart.`, run: TS(() => { }), anim: find([1, 0]) } : { say: `Look for ${Y(n)} on the chart. Each place gives two factors.`, run: TS(() => { }), anim: find([1, 0], [0, 1]) });
    on.forEach(([a, b], i) => steps.push({ say: `Row ${a} and column ${b} meet at ${n}: ${W([a, b])}.`, run: TS(S => { S.seg = [{ c: b, to: a }, { r: a, to: b }]; S.mk = mk(i + 1); }), anim: land([a, b]) }));
    const f0 = last(steps); f0.say += `<br>` + (claim ? `${n} has ${S_(fs.length, 'factor')}: ${fs.map(x => A(x)).join(' ')}. ${A(isPrime(n) ? 'Prime' : 'Not prime')}.` : pick ? `So ${W(last(on))} is a factor pair of ${n}.` : one ? `Any one of these pairs is right.` : wh ? `The factors of ${n}: ${fs.join(', ')}.` : `Factors of ${n}: ${fs.map(x => A(x)).join(' ')}.`) + E.end(claim ? 'A prime number has exactly 2 factors.' : `Each pair multiplies to ${n}.`, `${E.b(last(pr)[0])} times ${E.b(last(pr)[1])} is ${E.b(n)}.`);
    const r0 = f0.run; f0.run = S => { r0(S); S.seg = []; S.mk = mk(on.length); }; f0.anim = land(...on);
    return steps.length <= 6 ? { kind: 'factors', eq: done => claim ? `${op('Is')}${E.g(n)}${op('prime?')}${E.a(isPrime(n) ? 'Yes' : 'No', done)}` : `${op('Factors of')}${E.g(n)}`, steps } : null;
  }
  // common factors: a column with both numbers in it
  function comfacT(P, N) {
    const t = P.t, a0 = said(P), m = !P.at && /factors of/i.test(t) && /(\d) only: [\d, ]+\. both: .*?(\d+) only:/i.exec(t.replace(/factors of (?=\d{3})(\d+?)(\d+ only)/i, '$2')) || /common factors? (?:of|for) (?:\w+ )?(\d+) and (\d+)/i.exec(t) || /factors of (\d+).{0,40}?factors of (\d+)/i.exec(t) || /common factors? of (\d+) and (\d+)/i.exec(a0); if (!m || !/common factor|factors of .*factors of/i.test(t + a0) || /not a common|every pair/i.test(t) || /\bnot a common|true|multiple/i.test(t)) return null;
    const [a, b] = [+m[1], +m[2]].slice(), g = gcd(a, b), cf = factorsOf(g), big = /greatest|biggest|highest|most/i.test(t); if (a === b || a > 144 || b > 144 || Math.max(a, b) < 4) return null;
    const cs = cf.filter(k => k > 1); const off = cs.filter(k => !(k <= N && a / k <= N && b / k <= N)); if (cs.length > 6 || off.includes(g) || a % g || !cs.length && Math.max(a, b) > 60) return null; off.forEach(k => cs.splice(cs.indexOf(k), 1));
    if (/a\) ?\d+ ?b\)/.test(t) && P.ans.length && !cf.some(v => P.ans.includes(v))) return null; if (big && P.ans.length && !P.ans.includes(g)) return null; const cw = /(?:common factors?|both)(?: are|:)?:?\s*((?:\d+(?:, | and |, and )?)+)/i.exec(P.at), an = cw ? numsOf(cw[1]) : []; if (an.length > 1 && !an.every(v => cf.includes(v))) return null; if (!cw && !big && P.ans.length && !cf.some(v => P.ans.includes(v))) return null;
    const cell = (n, col, w) => S => cs.forEach(k => { S.mk[`${n / k}_${k}`] = w; }), seg = cs.map(k => ({ c: k, to: Math.max(a, b) / k })), venn = /venn/i.test(t), only = n => factorsOf(n).filter(x => !cf.includes(x));
    const steps = [{ say: `1 is a factor of every number. Look for ${Y(a)} and ${Y(b)} in the other columns.`, run: TS(() => { }), anim: find([0, 1]) }];
    if (cs.length) steps.push({ say: `${cs.length > 1 ? 'These columns have' : `The ${O(cs[0] + 's')} column has`} both ${a} and ${b}${cs.length > 1 ? `: ${cs.map(k => O(k + 's')).join(' ')}` : ''}.${off.length ? ` ${list(off)} ${off.length > 1 ? 'are factors' : 'is a factor'} of ${g}, so ${off.length > 1 ? 'they work' : 'it works'} too.` : ''}`, run: TS(S => { S.seg = seg; cell(a, 0, 't')(S); cell(b, 0, 't')(S); }), anim: land(...cs.reduce((o, k) => o.concat([[a / k, k], [b / k, k]]), [])) });
    else steps.push({ say: `No other column has both ${a} and ${b}.`, run: TS(() => { }), anim: find(...range(2, 6).map(k => [0, k])) });
    steps.push({ say: (big ? `Common factors: ${cf.join(', ')}. The greatest is ${A(g)}.` : `Common factors of ${a} and ${b}: ${cf.map(x => A(x)).join(' ')}.`) + (venn && only(a).length + only(b).length ? `<br>Only ${a}: ${only(a).join(', ') || 'none'}. Only ${b}: ${only(b).join(', ') || 'none'}.` : '') + E.end(`${g} × ${a / g} = ${a} and ${g} × ${b / g} = ${b}.`, `${E.b(g)} is a factor of both.`),
      run: TS(S => { if (!cs.length) S.mk['0_1'] = 'a'; S.seg = big && g > 1 ? seg.filter(x => x.c === g) : seg; cs.forEach(k => { if (!big || k === g) { S.mk[`0_${k}`] = 'a'; S.mk[`${a / k}_${k}`] = 't'; S.mk[`${b / k}_${k}`] = 't'; } }); }), anim: cs.length ? find(...(big && g > 1 ? [g] : cs).map(k => [0, k])) : find([0, 1]) });
    return { kind: 'comfac', eq: done => `${E.g(a)}${op('and')}${E.g(b)}${op(big ? 'greatest common factor:' : 'common factors:')}${E.a(big ? g : cf.join(', '), done)}`, steps };
  }
  // 7 × 5 ? 5 × 8
  function compareT(P, N, ok) {
    const m = /(\d+) × (\d+) \?? ?(\d+) × (\d+) ?(?:[<>=]|&lt;)*/.exec(P.t); if (!m || !/compare|<|>/i.test(P.t)) return null; const [a, b, c, d] = m.slice(1).map(Number), x = a * b, y = c * d; if (!ok(a, b, c, d)) return null;
    const w = x < y ? '<' : x > y ? '>' : '=', an = /^\W*?([<>=])/.exec(P.at); if (an && an[1] !== w) return null; const sg = w === '<' ? '&lt;' : w === '>' ? '&gt;' : '=';
    return { kind: 'compare', eq: done => `${E.g(a)}${E.op('*')}${E.g(b)}${E.a(w, done)}${E.g(c)}${E.op('*')}${E.g(d)}`, steps: [
      { say: `Row ${a} and column ${b} meet at ${O(x)}. So ${a} × ${b} = ${O(x)}.`, run: TS(S => { S.seg = [{ c: b, to: a }]; S.mk = { [`${a}_${b}`]: 't' }; }), anim: readCol(b, 1, a) },
      { say: `Row ${c} and column ${d} meet at ${PU(y)}. So ${c} × ${d} = ${PU(y)}.`, run: TS(S => { S.seg = [{ c: d, to: c }]; S.mk = { [`${c}_${d}`]: 't' }; }), anim: readCol(d, 1, c) },
      { say: `${O(x)} is ${w === '=' ? 'the same as' : w === '<' ? 'less than' : 'more than'} ${PU(y)}.<br>So ${a} × ${b} ${A(sg)} ${c} × ${d}.` + E.end(w === '=' ? 'Both facts have the same answer.' : b === d ? `The groups are the same size. ${Math.max(a, c)} groups is more.` : a === c ? `The same number of groups. Groups of ${Math.max(b, d)} are bigger.` : 'Work out both sides, then compare.', `${E.b(x)} is ${w === '=' ? 'equal to' : w === '<' ? 'less than' : 'more than'} ${E.b(y)}.`), run: TS(S => { S.seg = [{ c: b, to: a }, { c: d, to: c }]; S.mk = { [`${a}_${b}`]: 't', [`${c}_${d}`]: 't' }; }), anim: land([a, b], [c, d]) }] };
  }
  // "= 9 × 5   40 = 5 ×": the answer stands first
  function turned(P, N, ok) {
    const L = []; let m; const seen = {}, re = /(?:(\d+) ?)?= ?(?:(\d+) ?)?× ?(\d+)?(?! ?[×÷\d])/g; if (/[+/÷]|\d × ?\d* ?=|× ?=/.test(P.t.replace(/= ?\d+ × ?\d*/g, ' ; '))) return null;
    while ((m = re.exec(P.t))) { const r = m[1] ? +m[1] : null, a = m[2] ? +m[2] : null, b = m[3] ? +m[3] : null; if ([r, a, b].filter(x => x == null).length !== 1) continue;
      const v = r == null ? a * b : a == null ? r / b : r / a; if (!isI(v) || !ok(a == null ? v : a, b == null ? v : b) || !okAns(P, v) || seen[m.index]) continue; L.push({ r: r == null ? v : r, a: a == null ? v : a, b: b == null ? v : b, miss: r == null ? 'r' : a == null ? 'a' : 'b' }); }
    if (!L.length || L.length > 4) return null; const eq = done => { const x = L[0]; return `${x.miss === 'r' ? E.a(x.r, done) : E.g(x.r)}${EQL}${x.miss === 'a' ? E.a(x.a, done) : E.g(x.a)}${E.op('*')}${x.miss === 'b' ? E.a(x.b, done) : E.g(x.b)}`; };
    const steps = L.map(x => { const k = x.miss === 'a' ? x.b : x.miss === 'b' ? x.a : x.b, q = x.r / k, f = `${x.miss === 'r' ? A(x.r) : x.r} = ${x.miss === 'a' ? A(x.a) : x.a} × ${x.miss === 'b' ? A(x.b) : x.b}`;
      return { say: (x.miss === 'r' ? `Row ${Y(q)} and column ${Y(k)} meet at ${A(x.r)}.` : `Read down the ${Y(k)}s column to ${Y(x.r)}. It is row ${A(q)}.`) + `<br>So ${f}.`, run: TS(S => { if (x.miss === 'r') { S.hit = [q, k]; S.rev.p = true; } else { S.seg = [{ c: k, to: q }, { r: q, to: k }]; S.mk = { [`${q}_${k}`]: 't', [`${q}_0`]: 'a' }; } }), anim: readCol(k, 1, q) }; });
    steps.unshift({ say: `The = sign can come first. Both sides are the same amount.`, run: TS(S => { S.hc = L[0].miss === 'a' || L[0].miss === 'r' ? L[0].b : L[0].a; }), anim: find([0, L[0].miss === 'b' ? L[0].a : L[0].b]) });
    const z = last(L); last(steps).say += E.end(`${S_(z.a, 'group')} of ${z.b} ${z.a === 1 ? 'is' : 'are'} ${z.r}.`, `${E.b(z.r)} is ${E.b(z.a)} times ${E.b(z.b)}.`);
    return { kind: 'turned', eq, steps };
  }
  // In 1 2 3 4, Out 5 10 15 20: the Out numbers stand in one column
  function tableT(P, N, ok) {
    if (!/\bin\b.*\bout\b|rule/i.test(P.t) || /start (?:at|with)/i.test(P.t)) { if (!/1 (\w+) (?:costs?|has) (?:QR )?\d+/i.test(P.t)) return null; }
    const all = P.at + ' ' + P.t, by = /(multiply|divide) by (\d+)/i.exec(all), one = /\b1 (\w+) (?:costs?|has) (?:QR )?(\d+)/i.exec(P.t); let k = by ? +by[2] : one ? +one[2] : 0, div = by && /divide/i.test(by[1]), ins = null;
    const m = /In ?(\d+) ?Out ?(\d+)/.exec(P.t) || /[A-Z][a-z]+ ?(\d{3,}) ?[A-Z][a-z]+ ?((?:QR )?\d[\d QR]*)/.exec(P.t);
    if (m) { const out = m[2].replace(/\D/g, ''), test = (kk, dv) => splits(m[1], (x, L) => x <= (dv ? N * kk : N) && (!L.length || x > last(L)), 60).find(L => { if (L.length < 3) return false; const o = L.map(x => dv ? x / kk : x * kk); if (!o.every(isI)) return false; for (let miss = 0; miss < (1 << L.length); miss++) { if (o.filter((_, i) => miss >> i & 1).length > 2) continue; if (o.filter((_, i) => !(miss >> i & 1)).join('') === out) return true; } return false; });
      if (k) ins = test(k, div); else for (const dv of [false, true]) for (let kk = 2; kk <= 12 && !ins; kk++) { const L = test(kk, dv); if (L) { ins = L; k = kk; div = dv; } } }
    if (!k || k > N || k < 2) return null; if (!ins) { if (!one) return null; ins = [1, 2, 3, 4]; }
    const rows = div ? ins.map(x => x / k) : ins; if (rows.length > 6 || !ok(...rows)) return null; const pr = ins.map(x => [x, div ? x / k : x * k]), top = Math.max(...rows), segs = [{ c: k, to: top }];
    const mk = w => Object.fromEntries(rows.map(r => [`${r}_${k}`, w]).concat(div ? rows.map(r => [`${r}_0`, 'a']) : []));
    return { kind: 'table', eq: done => `${op('Rule:')}${E.a(`${div ? 'divide' : 'multiply'} by ${k}`, done)}`, steps: [
      { say: one && !div ? `1 ${one[1]} is ${Y(k)}. Find ${k} at the top: the ${k}s column.` : `Check a pair: ${pr[1][0]} goes to ${pr[1][1]}. ${div ? `${pr[1][0]} ÷ ${k} = ${pr[1][1]}` : `${pr[1][0]} × ${k} = ${pr[1][1]}`}. Find ${Y(k)} at the top.`, run: TS(S => { S.hc = k; }), anim: find([0, k]) },
      { say: div ? `In is a number in the column. Out is its row: ${pr.map(p => `${p[0]} → ${O(p[1])}`).join(', ')}.` : `In is the row. Out is the number in the column: ${pr.map(p => `${p[0]} → ${O(p[1])}`).join(', ')}.`, run: TS(S => { S.seg = segs; S.mk = Object.fromEntries(rows.map(r => [`${r}_${k}`, 't'])); }), anim: readCol(k, 1, top) },
      { say: `Every pair fits. The rule is ${A(`${div ? 'divide' : 'multiply'} by ${k}`)}.` + E.end('A rule has to work for every pair.', `${E.b(last(pr)[0])} ${div ? 'divided by' : 'times'} ${E.b(k)} is ${E.b(last(pr)[1])}.`), run: TS(S => { S.seg = segs; S.mk = mk(div ? 't' : 'a'); }), anim: land(...rows.map(r => [r, k])) }] };
  }
  // for every 3 red cubes there are 4 yellow cubes: rows 3 and 4, the same column
  function ratioT(P, N, ok) {
    const t = P.t; if (!/for every/i.test(t) || /true false/i.test(t)) return null; const w = '([a-z]+ of [a-z]+|[a-z]+(?: (?!for|there)[a-z]+)?)';
    let m = new RegExp(`for every (\\d+) ${w},? there (?:is|are) (\\d+) ${w}`, 'i').exec(t), A1, B1; if (m) { A1 = [+m[1], m[2]]; B1 = [+m[3], m[4]]; } else { m = new RegExp(`uses (\\d+) ${w} for every (\\d+) ${w}`, 'i').exec(t); if (!m) return null; A1 = [+m[1], m[2]]; B1 = [+m[3], m[4]]; }
    const rest = t.slice(m.index + m[0].length), nn = s => last(s.trim().split(' ')).toLowerCase().replace(/s$/, ''), q = /(?:for|there (?:are|is)) (\d+) ([a-z ]+?)(?=[.?]|$)/i.exec(rest); if (!q || !ok(A1[0], B1[0]) || A1[0] === B1[0]) return null;
    const c = +q[1], u = nn(q[2]), known = u === nn(A1[1]) ? A1 : u === nn(B1[1]) ? B1 : null; if (!known) return null; const other = known === A1 ? B1 : A1, k = c / known[0], v = k * other[0]; if (!ok(k) || !okAns(P, v)) return null;
    const seg = to => [{ r: known[0], to }, { r: other[0], to }], wd = x => x[1].trim() + (/s$| of /.test(x[1]) ? '' : 's');
    return { kind: 'ratio', eq: done => `${E.g(A1[0])}${op(':')}${E.g(B1[0])}${EQL}${known === A1 ? E.g(c) : E.a(v, done)}${op(':')}${known === A1 ? E.a(v, done) : E.g(c)}`, steps: [
      { say: `Row ${Y(known[0])} is the ${wd(known)}. Row ${Y(other[0])} is the ${wd(other)}.`, run: TS(S => { S.seg = seg(1); }), anim: find([known[0], 0], [other[0], 0]) },
      { say: `Go along row ${known[0]} to ${Y(c)}. That is column ${O(k)}, so × ${k}.`, run: TS(S => { S.seg = seg(k); S.mk = { [`${known[0]}_${k}`]: 't', [`${other[0]}_${k}`]: 'q' }; }), anim: readRows([known[0]], k) },
      { say: `Column ${k}, row ${other[0]}: ${A(v)}.<br>So ${c} ${wd(known)} go with ${A(v)} ${wd(other)}.` + E.end('Multiply both by the same number.', `Times ${E.b(k)} for both.`), run: TS(S => { S.seg = seg(k); S.mk = { [`${known[0]}_${k}`]: 't', [`${other[0]}_${k}`]: 'a' }; }), anim: land([known[0], k], [other[0], k]) }] };
  }
  // rows and columns, areas, choices, cuboids, unknown sides
  function shapeT(P, N, ok, S0) {
    const t = P.t, a0 = said(P), F = (a, b, o, v) => fact({ a, b, op: o || '×', miss: 'r', v: v == null ? a * b : v, r: v == null ? a * b : v }, P, N, ok); let m;
    if ((m = /(\d+) cm (?:by|×) (\d+) cm (?:by|×) (\d+) cm/i.exec(t)) && /volume/i.test(t)) { const d = m.slice(1).map(Number), pair = [[0, 1, 2], [1, 2, 0], [0, 2, 1]].find(([i, j, l]) => ok(d[i], d[j], d[l]) && d[i] * d[j] <= N); if (!pair || !okAns(P, d[0] * d[1] * d[2])) return null; const p = pair.map(i => d[i]); return chain({ t: `${p[0]} × ${p[1]} × ${p[2]}`, ans: [], at: '' }, N, ok); }
    if ((m = /(?<![\d×] ?)(\d+) × (\d+) × (\d+)(?! ?[×\d])/.exec(t) || /product of 3|(?:cuboid|rectangular prism) with all/i.test(t) && /(\d+) × (\d+) × (\d+)/.exec(P.at))) { const d = m.slice(1).map(Number), V = d[0] * d[1] * d[2], pr = [[0, 1, 2], [1, 2, 0], [0, 2, 1]].find(([i, j, l]) => ok(d[i], d[j], d[l]) && d[i] * d[j] <= N); if (pr && (okAns(P, V) || P.nums.includes(V))) { const q = pr.map(i => d[i]); return chain({ t: `${q[0]} × ${q[1]} × ${q[2]}`, ans: [], at: '' }, N, ok); } }
    if (/(?:partition|break (?:it |them )?apart)|fraction/i.test(t)) return null;
    if ((m = /(?<![\d×] ?)(\d+) × (\d+) × 10(?!\d| ×)/.exec(t)) && ok(+m[1], +m[2]) && m[1] * m[2] > N) { const [x, y] = [+m[1], +m[2]], p = x * y; if (!okAns(P, p * 10)) return null; return { kind: 'chain', eq: done => `${E.g(x)}${E.op('*')}${E.g(y)}${E.op('*')}${E.g(10)}${EQL}${E.a(p * 10, done)}`, steps: [
      { say: `Do ${O(`${x} × ${y}`)} first. Read down the ${y}s column ${x} rows.`, run: TS(S => { S.hit = [x, y]; }), anim: readCol(y, 1, x) }, { say: `Row ${x} and column ${y} meet at ${O(p)}.`, run: TS(S => { S.hit = [x, y]; S.rev.p = true; }), anim: land([x, y]) },
      { say: `Now ${O(p)} × 10. That is ${p} tens: ${A(p * 10)}.` + E.end('You can multiply in any order. Times 10 is easy to do last.', `${E.b(p)} tens is ${E.b(p * 10)}.`), run: TS(S => { S.hit = [x, y]; S.rev.p = true; }), anim: find([0, 10]) }] }; }
    if ((m = /area (?:of (?:the|a) \w+ )?is (\d+) (?:square )?c?m²?.*?(?:is|=) (\d+) c?m/i.exec(t)) && ok(+m[2]) && isI(m[1] / m[2])) return okAns(P, m[1] / m[2]) ? fact({ a: +m[2], b: m[1] / m[2], op: '×', miss: 'b', v: m[1] / m[2], r: +m[1] }, P, N, ok) : null;
    if ((m = /(\d+) (?:cubes )?in each layer.*?(\d+) layers/i.exec(t + ' ' + P.at)) && ok(+m[1], +m[2])) return okAns(P, m[1] * m[2]) ? F(+m[2], +m[1]) : null;
    if ((m = /(\d+) in (?:a|each) row, (\d+) rows/i.exec(t)) && okAns(P, m[1] * m[2])) return F(+m[2], +m[1]);
    if (/area|rectangle/i.test(t) && (m = /(\d+)(?: cm| m)? by (\d+)(?: cm| m)?/i.exec(t)) && okAns(P, m[1] * m[2]) && ok(+m[1], +m[2])) return F(+m[1], +m[2]);
    // an array and its facts: 4 rows of 7
    const hit = S0.hit || [], w = [...a0.matchAll(/(\d+) × (\d+) = (\d+)/g)].find(x => x[1] * x[2] === +x[3]) || [], rows = /(\d+) rows of (\d+)/i.exec(t), ar = rows ? [+rows[1], +rows[2]] : hit.length === 2 ? hit : w[1] ? [+w[1], +w[2]] : null;
    if (/\bfacts\b|÷ fact/i.test(t) && /[×÷]/.test(t) && /array|write/i.test(t) && !/I know|more facts/i.test(t) && ar && ok(...ar) && (!w[1] || w[1] * w[2] === ar[0] * ar[1])) return family(ar[0], ar[1]);
    // how many outfits: 3 cones, 6 flavors
    if ((m = /(\d+) [a-z]+(?:,|\.| and) (?:and )?(\d+) [a-z]+\b.*?how many (?!more|fewer|left)/i.exec(t)) && ok(+m[1], +m[2]) && /×|combination|different|meals|sandwiches|ice creams|outfits/i.test(t) && !/share|equal|each|÷/i.test(t) && (P.ans.includes(m[1] * m[2]) || !P.at && (!w[1] || w[1] * w[2] === m[1] * m[2]))) return F(+m[1], +m[2]);
    if ((m = /there are (\d+) combinations\. there are (\d+) /i.exec(t)) && ok(+m[2]) && isI(m[1] / m[2])) return fact({ a: +m[2], b: m[1] / m[2], op: '×', miss: 'b', v: m[1] / m[2], r: +m[1] }, P, N, ok);
    // a picture of groups with only its size in the text: the set-up knows how many
    if ((m = /how many groups of (\d+)/i.exec(t)) && hit.length === 2 && hit.includes(+m[1])) { const k = +m[1], q = hit[0] === k ? hit[1] : hit[0]; return ok(k, q) && okAns(P, q) ? F(k * q, k, '÷', q) : null; }
    if (w[1] && ok(+w[1], +w[2]) && w[1] * w[2] === +w[3] && (/how many|count/i.test(t) && /× ?(?:\d+ ?)?=|groups|array|cookies|counters/i.test(t) || hit.length === 2 && hit.map(Number).sort().join() === [+w[1], +w[2]].sort().join())) return F(+w[1], +w[2]);
    return null;
  }
  function family(a, b) {
    const v = a * b; return { kind: 'family', eq: done => `${E.g(a)}${E.op('*')}${E.g(b)}${EQL}${E.a(v, done)}`, steps: [
      { say: `${Y(a)} rows of ${Y(b)}. Row ${a} and column ${b} meet at ${A(v)}: ${A(`${a} × ${b} = ${v}`)}.`, run: TS(S => { S.hit = [a, b]; S.rev.p = true; }), anim: readCol(b, 1, a) },
      a === b ? null : { say: `Turn it around. Row ${b} and column ${a}: ${A(`${b} × ${a} = ${v}`)}.`, run: TS(S => { S.hit = [b, a]; S.rev.p = true; }), anim: readCol(a, 1, b) },
      { say: `Now go back from ${v}. In the ${b}s column it is row ${a}: ${A(`${v} ÷ ${b} = ${a}`)}.${a === b ? '' : ` In the ${a}s column it is row ${b}: ${A(`${v} ÷ ${a} = ${b}`)}.`}` + E.end('The same 3 numbers make every fact.', `${E.b(a)}, ${E.b(b)} and ${E.b(v)}: one family.`), run: TS(S => { S.seg = [{ c: b, to: a }].concat(a === b ? [] : [{ c: a, to: b }]); S.mk = { [`${a}_${b}`]: 't', [`${b}_${a}`]: 't', [`${a}_0`]: 'a', [`${b}_0`]: 'a' }; }), anim: find([a, 0], [b, 0]) }].filter(Boolean) };
  }
  // multiples the text asks for with no answer line; tracks; sorting into "multiple" and "not a multiple"
  function multiplesOf(P) {
    const t = P.t.replace(/^(.*?)multiples of 5 and 10 (?=[A-Z])/i, '$1'), m = /multiples? of (\d+)(?!\s*(?:and|or|,)\s*\d)/i.exec(t) || /in the (\d+) times[- ]table/i.exec(t) || /(?:color|shade) the (\d+)s/i.exec(t) || /count(?:s|ing)? in (\d+)s/i.exec(t) || /divisible by (\d+)/i.exec(t) && /circle all the numbers/i.test(t) && /divisible by (\d+)/i.exec(t) || /multiples? of (\d+)/i.exec(P.at), k = m && +m[1]; if (!k || k < 2 || /common|venn|always|true|divide by/i.test(t) || (t.match(/multiples? of \d+/gi) || []).some(x => +/\d+/.exec(x)[0] !== k)) return null;
    const f = /first (\d+|three|four|five|ten) multiples/i.exec(t); if (f) { const n = { three: 3, four: 4, five: 5, ten: 10 }[f[1]] || +f[1], L = mults(k, k * n); return !P.lead.length || P.at && L.every(v => P.lead.includes(v)) || !P.at ? { k, yes: L, no: [] } : null; }
    // the whole chart is on the slide: "Shade the multiples of 2. 1234567…30"
    const g = runsOf(t).find(r => r.startsWith('123456789101112')); if (g) { let s = '', n = 0; while (s.length < g.length) s += ++n; const L = mults(k, n); return s === g && L.length <= 25 && P.lead.every(v => v % k === 0) ? { k, yes: L, no: [], whole: true } : null; }
    const nt = /not(?: a multiple)?:\s*((?:\d+(?:, )?)+)/i.exec(P.at), is = new RegExp(`multiples? of ${k}:\\s*((?:\\d+(?:, )?)+)`, 'i').exec(P.at); if (nt && is) return { k, yes: numsOf(is[1]), no: numsOf(nt[1]) };
    const odd1 = P.ans.length ? P.ans : /\bnot a multiple/i.test(t) && /^\s*\d+\s*\.?\s*$/.test(P.at) ? numsOf(P.at) : [];
    if (/not a multiple/i.test(t) && odd1.length) { const x = odd1[0]; if (x % k === 0) return null; const sp = /(?:\b\d{1,3} ){2,}\d{1,3}\b/.exec(t.replace(/^.*?multiple of \d+\W*/i, '')), l1 = sp ? uniq(numsOf(sp[0])) : [];
      if (l1.includes(x) && l1.every(v => v === x || v % k === 0)) return { k, yes: l1.filter(v => v !== x), no: [x], odd: true }; for (const r of runsOf(t)) { const S = splits(r, v => v % k === 0 && v > 0 || v === x).filter(L => L.includes(x) && L.length > 2); if (S.length) return { k, yes: S.sort((a, b) => a.length - b.length)[0].filter(v => v !== x), no: [x], odd: true }; } return null; }
    if (!/circle|which|sort|write|find|(?:tick|check(?: off)?)|shade|color/i.test(t)) return null;
    const want = P.at ? (P.lead.length ? P.lead : P.ans).filter(v => v % k === 0) : P.lead.length > 1 && !/: \d+, \d+/.test(t) ? P.lead.filter(v => v % k === 0) : [], L = listed(P, want); if (!L || !L.length) return want.length > 1 ? { k, yes: want, no: [] } : null;
    const yes = L.filter(v => v && v % k === 0), no = L.filter(v => v % k); if (P.at && !sameL(yes, want)) return want.length ? { k, yes: want, no: [] } : null; return { k, yes, no };
  }
  function listT(P, N) {
    let Q = multiplesOf(P), t = P.t, m; if (/common/i.test(t)) return null;
    if (!Q && (m = /(\d+)s? column/i.exec(t)) && /missing/i.test(t)) Q = { k: +m[1], yes: mults(+m[1], +m[1] * Math.min(N, 10)), no: [], whole: true };
    if (!Q && P.at && (m = /count in (\d+)s/i.exec(t)) && /track/i.test(t) && P.lead.filter(Boolean).every(v => v % m[1] === 0)) Q = { k: +m[1], yes: P.lead.filter(Boolean), no: [] };
    // a track: 9, 18, ?, 36 ... in the numbers of one column
    if (!Q && P.lead.length > 2 && /track|missing|next|count/i.test(t)) { const L = P.lead.filter(Boolean), d = L[1] - L[0]; if (d > 1 && L.every((v, i) => v % d === 0 && (!i || v - L[i - 1] === d))) Q = { k: d, yes: L, no: [] }; }
    if (!Q && (m = /(?<!\d)(\d{1,3}(?:, \d{1,3})+),/.exec(t))) { const L = numsOf(m[1]), d = L[1] - L[0], n = last(L) + d; const nx = /, , (\d+)/.exec(t); if (d > 1 && L[0] % d === 0 && (L.length > 2 || nx && +nx[1] === n + d) && L.every((v, i) => !i || v - L[i - 1] === d) && okAns(P, n)) Q = { k: d, yes: [n], no: [], show: L }; }
    if (!Q) return null; const { k, yes, no } = Q, all = yes.concat(no); if (k > N || k < 2 || !yes.length || !yes.every(v => v / k <= N) || yes.length > 12) return null;
    if (no.some(v => v > N * k + k)) return null; const top = Math.min(N, Math.ceil(Math.max(...all) / k)), mk = w => Object.fromEntries(yes.map(v => [`${v / k}_${k}`, w])), one = yes.length === 1;
    return { kind: 'listed', eq: () => `${op(one && Q.show ? 'Count in' : 'Multiples of')}${E.g(one && Q.show ? k + 's' : k)}`, steps: [
      { say: Q.show ? `${Q.show.join(', ')}: each number is ${O(k)} more. Find the ${Y(k)}s column.` : `Find ${Y(k)} at the top. This is the ${k}s column.`, run: TS(S => { S.hc = k; }), anim: find([0, k]) },
      { say: no.length ? `Read down to ${mults(k, top * k).pop()}. Look for each number from the problem.` : `Read down. Every number is ${O(k)} more than the one above it.`, run: TS(S => { S.seg = [{ c: k, to: top }]; if (!no.length) S.mk = mk('q'); }), anim: readCol(k, 1, top) },
      { say: (no.length ? `In the column: ${sorted(yes).map(x => Q.odd ? x : A(x)).join(Q.odd ? ', ' : ' ')}.<br>Not in the column: ${sorted(no).map(x => Q.odd ? A(x) : x).join(Q.odd ? ' ' : ', ')}.` : `${one ? 'The number is' : 'The numbers are'} ${sorted(yes).map(x => A(x)).join(' ')}.`) + E.end(`${Math.max(...yes) / k} × ${k} = ${Math.max(...yes)}, so ${Math.max(...yes)} is a multiple of ${k}.`, `Count in ${E.b(k)}s: ${mults(k, 3 * k).map(x => E.b(x)).join(', ')}.`), run: TS(S => { S.seg = [{ c: k, to: top }]; S.mk = mk(Q.odd ? 't' : 'a'); }), anim: land(...sorted(yes).map(v => [v / k, k])) }] };
  }
  // the two counts a problem compares when it is not written "common multiples of 4 and 6"
  function twoCounts(P) {
    const t = P.t + ' ', m = /every (\d+) (?:days|minutes|hours|seconds)?.*?every (\d+) (?:days|minutes|hours|seconds)?/i.exec(t) || /one of (\d+) cm bricks, one of (\d+) cm bricks/i.exec(t) || /packs of (\d+)\..*?packs of (\d+)/i.exec(t) || /common multiples? of (\d+) and (\d+)/i.exec(t + P.at) || /count in (\d+)s.*count in (\d+)s.*both/i.exec(t) || /\bthe (\d+) and (?:the )?(\d+) times[- ]table/i.exec(t) || /multiples of (\d+)[^\d]*multiples of (\d+)/i.exec(t) || /(\d+) cm bricks.*?(\d+) cm bricks/i.exec(t) || /\b(\d)s(?: ?\d+)? ?(\d+)s/.exec(t); if (!m) return null; const a = +m[1], b = +m[2]; return a !== b && a > 1 && b > 1 ? [a, b] : null;
  }
  const vennOf = P0 => { const P = Object.assign({}, P0, { t: P0.t.replace(/(\d+)5s, not 10s ?5s and 10s/i, '$1. 5s and 10s') }), ab = /\. 5s and 10s/.test(P.t) ? [5, 10] : twoCounts(P); if (!ab || !/venn|(?:tick|check(?: off)?) the right box|sort the numbers/i.test(P.t)) return null; const m = /(\d{1,3}(?:, \d{1,3}){3,})/.exec(P.t); let L = m ? uniq(numsOf(m[1])) : null; if (!L) { const w = uniq(numsOf(P.at.replace(/\d+s\b/g, '').replace(/No number.*/, ''))); L = w.length > 2 ? w : null; } if (!L || L.length > 10) return null; const [a, b] = ab; return { a, b, L, A1: L.filter(v => v % a === 0 && v % b), B1: L.filter(v => v % b === 0 && v % a), both: sorted(L.filter(v => v % a === 0 && v % b === 0)), none: L.filter(v => v % a && v % b) }; };
  const vennEnd = V => `Both: ${V.both.map(x => A(x)).join(' ') || 'none'}.<br>Only ${V.a}s: ${V.A1.join(', ') || 'none'}. Only ${V.b}s: ${V.B1.join(', ') || 'none'}.${V.none.length ? ` In neither: ${V.none.join(', ')}.` : ''}` + E.end(V.both.length ? `${V.both[0]} is ${V.both[0] / V.a} × ${V.a} and ${V.both[0] / V.b} × ${V.b}.` : 'No number is in both.', V.both.length ? `${E.b(V.both[0])} goes in the middle.` : `No number goes in the middle.`);
  function commonWant(P, L) {
    const m = /common multiples?(?: are|:)?:?\s*((?:\d+(?:, | and |, and )?)+)/i.exec(P.at), n = /first (two|three|four|five|\d) common/i.exec(P.t), W = { two: 2, three: 3, four: 4, five: 5 }; let an = n ? mults(L, L * (W[n[1].toLowerCase()] || +n[1])) : m ? numsOf(m[1]) : /both: \d/i.test(P.at) ? numsOf(/both: ([\d, ]+)/i.exec(P.at)[1]) : P.lead.length && P.at && P.lead.every(v => v % L === 0) ? P.lead : P.ans.includes(L) || !P.at ? [L] : P.ans.filter(v => v % L === 0);
    const rg = /between (\d+) and (\d+)|taller than (\d+) cm and shorter than (\d+)/i.exec(P.t); if (rg) { const x = +(rg[1] || rg[3]), y = +(rg[2] || rg[4]); an = mults(L, y - 1).filter(v => v > x); }
    const ci = /circle ((?:\d+, )+\d+)/i.exec(P.at); if (ci) an = numsOf(ci[1]);
    an = sorted(uniq(an)); return an.length && an.length <= 6 && an.every(v => v % L === 0) && (!P.ans.length || an.some(v => P.ans.includes(v))) ? an : null;
  }
  function commonT(P, N, ok) {
    const V = vennOf(P); if (V) { const { a, b } = V; if (!ok(a, b)) return null; if (V.L.some(v => v % a === 0 && v / a > N || v % b === 0 && v / b > N)) return null; const seg = k => ({ c: k, to: Math.min(N, Math.ceil(Math.max(...V.L) / k)) }), cells = k => V.L.filter(v => v % k === 0).map(v => [v / k, k]), mk = (ks, w) => Object.fromEntries([].concat(...ks.map(cells)).map(c => [c.join('_'), w]));
      return { kind: 'venn', eq: () => `${op('Sort: multiples of')}${E.g(a)}${op('and')}${E.g(b)}`, steps: [
        { say: `Read down the ${Y(a)}s column. From the problem: ${V.L.filter(v => v % a === 0).map(x => O(x)).join(' ')}.`, run: TS(S => { S.seg = [seg(a)]; S.mk = mk([a], 't'); }), anim: readCol(a, 1, seg(a).to) },
        { say: `Read down the ${Y(b)}s column. From the problem: ${V.L.filter(v => v % b === 0).map(x => PU(x)).join(' ')}.`, run: TS(S => { S.seg = [seg(a), seg(b)]; S.mk = mk([a, b], 't'); }), anim: readCol(b, 1, seg(b).to) },
        { say: vennEnd(V), run: TS(S => { S.seg = [seg(a), seg(b)]; S.mk = Object.assign(mk([a, b], 't'), Object.fromEntries([].concat(...V.both.map(v => [[`${v / a}_${a}`, 'a'], [`${v / b}_${b}`, 'a']])))); }), anim: V.both.length ? land(...[].concat(...V.both.map(v => [[v / a, a], [v / b, b]]))) : null }] }; }
    const cl = /\bis (\d+) a common multiple of (\d+) and (\d+)/i.exec(P.t); let ab, an, yes = null;
    if (cl) { ab = [+cl[2], +cl[3]]; yes = ab.every(k => +cl[1] % k === 0); if (!yes) return null; an = [+cl[1]]; } else { ab = twoCounts(P); if (!ab) return null; an = commonWant(P, lcm(...ab)); }
    if (!an || !ok(...ab)) return null; if (!an.every(v => v / ab[0] <= N && v / ab[1] <= N)) return bigCol(ab, an, N, yes); const [a, b] = ab, top = Math.max(...an), sg = [{ c: a, to: Math.floor(top / a) }, { c: b, to: Math.floor(top / b) }];
    return { kind: 'common', eq: done => `${E.g(a)}${op('and')}${E.g(b)}${op(':')}${E.a(yes ? 'Yes' : an.join(', '), done)}`, steps: [
      { say: `Read down the ${Y(a)}s column: ${read(mults(a, top))}.`, run: TS(S => { S.seg = [sg[0]]; }), anim: readCol(a, 1, sg[0].to) },
      { say: `Read down the ${Y(b)}s column: ${read(mults(b, top))}.`, run: TS(S => { S.seg = sg; }), anim: readCol(b, 1, sg[1].to) },
      { say: `${an.map(x => A(x)).join(' ')} ${an.length > 1 ? 'are' : 'is'} in both columns.${yes ? ` ${A('Yes')}.` : ''}` + E.end(`${an[0]} is ${an[0] / a} × ${a} and ${an[0] / b} × ${b}.`, `${E.b(an[0])} is in both lists.`), run: TS(S => { S.seg = sg; an.forEach(v => { S.mk[`${v / a}_${a}`] = 'a'; S.mk[`${v / b}_${b}`] = 'a'; }); }), anim: land(...an.reduce((o, v) => o.concat([[v / a, a], [v / b, b]]), [])) }] };
  }
  // 72 is past the 3s column but it is in the 8s column: read down the bigger count, then check each number for the other
  function bigCol(ab, an, N, yes) {
    const b = Math.max(...ab), a = Math.min(...ab), top = Math.max(...an) / b; if (top > N || an.length > 6) return null; const L = mults(b, top * b), mk = (l, w) => Object.fromEntries(l.map(v => [`${v / b}_${b}`, w]));
    return { kind: 'common', eq: done => `${E.g(ab[0])}${op('and')}${E.g(ab[1])}${op(':')}${E.a(yes ? 'Yes' : an.join(', '), done)}`, steps: [
      { say: `Use the bigger number. Find ${Y(b)} at the top.`, run: TS(S => { S.hc = b; }), anim: find([0, b]) },
      { say: `Read down the ${b}s column: ${read(L)}. All of these are multiples of ${b}.`, run: TS(S => { S.seg = [{ c: b, to: top }]; }), anim: readCol(b, 1, top) },
      { say: `Which are multiples of ${Y(a)} too? ${an.slice(0, 3).map(v => `${v} = ${a} × ${v / a}`).join(', ')}${an.length > 3 ? ' …' : '.'}`, run: TS(S => { S.seg = [{ c: b, to: top }]; S.mk = mk(an, 't'); }), anim: land(...an.map(v => [v / b, b])) },
      { say: `Common multiples of ${ab[0]} and ${ab[1]}: ${an.map(x => A(x)).join(' ')}.` + E.end(`${an[0]} is ${an[0] / a} × ${a} and ${an[0] / b} × ${b}.`, `${E.b(an[0])} is in both counts.`), run: TS(S => { S.seg = [{ c: b, to: top }]; S.mk = mk(an, 'a'); }), anim: land(...an.map(v => [v / b, b])) }] };
  }
  // two numbers, their factors side by side; every 12 on the chart
  function bothT(P, N) {
    const t = P.t; let m = /factors of (\d+) and of (\d+)/i.exec(t) || /pairs of (\d+):? .*?pairs of (\d+)/i.exec(t) || /is (\d) prime\? is (\d) prime/i.exec(t);
    if (m) { const ns = [+m[1], +m[2]], pr = /prime/i.test(t); if (ns.some(n => n > N || n < 1)) return null; const steps = []; ns.forEach((n, i) => { const L = pairStr(n), f = factorsOf(n); steps.push({ say: `Look for ${Y(n)}: ${L.map(([a, b]) => A(`${a} × ${b}`)).join(' ')}. ${pr ? `${n} has ${S_(f.length, 'factor')}: ${f.join(', ')}. ${A(isPrime(n) ? 'Prime' : 'Not prime')}.` : `${n} has ${A(L.length)} factor ${L.length === 1 ? 'pair' : 'pairs'}.`}` + (i ? E.end(pr ? 'A prime number has exactly 2 factors.' : 'A bigger number does not always have more factor pairs.', `${E.b(ns[1])} has ${E.b(f.length)} ${f.length === 1 ? 'factor' : 'factors'}.`) : ''), run: TS(S => { L.forEach(([a, b]) => { S.mk[`${a}_${b}`] = 'a'; }); }), anim: land(...L) }); }); return { kind: 'factors', eq: () => `${op('Factors of')}${E.g(ns[0])}${op('and')}${E.g(ns[1])}`, steps }; }
    if ((m = /circle every (\d+) on the chart/i.exec(t))) { const n = +m[1], L = [...P.at.matchAll(/(\d+) × (\d+)/g)].map(x => [+x[1], +x[2]]); if (L.length < 2 || L.length > 5 || !L.every(([a, b]) => a * b === n && a <= N && b <= N)) return null; return { kind: 'factors', eq: done => `${op('Every')}${E.g(n)}${op('on the chart:')}${E.a(L.length, done)}`, steps: L.map(([a, b], i) => ({ say: `Row ${a} and column ${b} meet at ${n}: ${A(`${a} × ${b}`)}.` + (i === L.length - 1 ? `<br>There are ${A(L.length)} on the problem's chart.` + E.end('Different facts can have the same product.', `${E.b(a)} times ${E.b(b)} is ${E.b(n)}.`) : ''), run: TS(S => { S.seg = [{ c: b, to: a }, { r: a, to: b }]; L.slice(0, i + 1).forEach(p => { S.mk[p.join('_')] = 'a'; }); }), anim: land([a, b]) })) }; }
    return null;
  }
  // 3/4 of 20: one part first, then 3 parts.   3 × (4 + 5) is 3 × 4 and 3 × 5
  function stepsT(P, N, ok) {
    const t = P.t; let m = /(\d+)\/(\d+) of (\d+)/.exec(t);
    if (m) { const [a, b, n] = m.slice(1).map(Number), q = n / b, v = a * q; if (!ok(b, q, a) || !okAns(P, v) || a >= b) return null; return { kind: 'fraction', eq: done => `${E.g(`${a}/${b}`)}${op('of')}${E.g(n)}${EQL}${E.a(v, done)}`, steps: [
      { say: `Share ${Y(n)} into ${Y(b)} equal parts. Read down the ${b}s column to ${n}.`, run: TS(S => { S.seg = [{ c: b, to: q }]; S.mk = { [`${q}_${b}`]: 't' }; }), anim: readCol(b, 1, q) }, { say: `${n} is in row ${O(q)}. So 1 part is ${O(q)}.`, run: TS(S => { S.seg = [{ c: b, to: q }, { r: q, to: b }]; S.mk = { [`${q}_${b}`]: 't' }; }), anim: find([q, 0]) },
      { say: `Now take ${a} parts of ${O(q)}. Row ${a} and column ${q} meet at ${A(v)}.<br>So ${a}/${b} of ${n} = ${A(v)}.` + E.end(`Divide by ${b} to find 1 part. Times ${a} for ${a} parts.`, `${E.b(a)} parts of ${E.b(q)} is ${E.b(v)}.`), run: TS(S => { S.hit = [a, q]; S.rev.p = true; }), anim: readCol(q, 1, a) }] }; }
    m = /(\d+) × \((\d+) \+ (\d+)\)/.exec(t); if (m) { const [a, b, c] = m.slice(1).map(Number), v = a * (b + c); if (!ok(a, b, c, b + c) || !okAns(P, v)) return null; return { kind: 'split', eq: done => `${E.g(a)}${E.op('*')}${op('(')}${E.g(b)}${E.op('+')}${E.g(c)}${op(')')}${EQL}${E.a(v, done)}`, steps: [
      { say: `Row ${a} and column ${b} meet at ${O(a * b)}. ${a} × ${b} = ${O(a * b)}.`, run: TS(S => { S.hit = [a, b]; S.rev.p = true; }), anim: readRows([a], b) }, { say: `Row ${a} and column ${c} meet at ${PU(a * c)}. ${a} × ${c} = ${PU(a * c)}.`, run: TS(S => { S.hit = [a, c]; S.rev.p = true; }), anim: readRows([a], c) },
      { say: `Add: ${O(a * b)} + ${PU(a * c)} = ${A(v)}. Row ${a} and column ${b + c} is ${A(v)} too.` + E.end(`${b} and ${c} is ${b + c}, so it is the same rows of ${a}.`, `${E.b(a * b)} and ${E.b(a * c)} is ${E.b(v)}.`), run: TS(S => { S.hit = [a, b + c]; S.rev.p = true; }), anim: land([a, b], [a, c], [a, b + c]) }] }; }
    if ((m = /find (\d+) × (\d+)\. /i.exec(t)) && !/(?:partition|break (?:it |them )?apart)|factor|array/i.test(t)) { const a = +m[1], b = +m[2]; if (okAns(P, a * b)) return fact({ a, b, op: '×', miss: 'r', v: a * b, r: a * b }, P, N, ok); }
    if (!P.at && (m = /(?<![\d×] ?)(\d+) × = (\d+)$/.exec(t))) { for (let i = 1; i < m[2].length; i++) { const r = +m[2].slice(0, i), q = +m[2].slice(i); if (q * m[1] === r && ok(q, +m[1])) return fact({ a: +m[1], b: q, op: '×', miss: 'b', v: q, r }, P, N, ok); } }
    return null;
  }
  // "Every number divisible by 5 is divisible by 10." Read the column, look for one that does not fit
  function subsetT(P, N) {
    const L = subsetsOf(P, 40); if (!L || L.some(x => x.a > N || x.b > N || x.end)) return null; const steps = [];
    L.forEach(x => { const to = Math.min(N, 10), nm = /even/i.test(x.w) ? 'Even numbers are the 2s' : `Multiples of ${x.a}`, M = mults(x.a, x.a * to), bad = M.find(v => v % x.b); steps.push({ say: `${nm}. Read down the ${Y(x.a)}s column: ${read(M)}.`, run: TS(S => { S.seg = [{ c: x.a, to }]; }), anim: readCol(x.a, 1, to) });
      steps.push({ say: `Now the ${Y(x.b)}s column. ${x.ok ? `Every ${x.a} is there. ${A('True')}.` : `${A(bad)} is not there, so it is ${A('False')}.`}`, run: TS(S => { S.seg = [{ c: x.a, to }, { c: x.b, to: Math.min(N, Math.ceil(x.a * to / x.b)) }]; if (!x.ok) S.mk = { [`${bad / x.a}_${x.a}`]: 'a' }; }), anim: readCol(x.b, 1, Math.min(N, Math.ceil(x.a * to / x.b))) }); });
    const z = last(L); last(steps).say += E.end(z.ok ? `${z.a} is ${z.a / z.b} × ${z.b}.` : 'One number that does not fit is enough.', z.ok ? `Every ${E.b(z.a)} is in the ${E.b(z.b)}s.` : `One does not fit. It is false.`); return { kind: 'subset', eq: () => op('True or false?'), steps };
  }
  // what the numbers in a column (or the odd products) have in common
  function patternT(P, N) {
    const t = P.t, odd = /odd × odd/i.test(t);
    if (odd) { const O1 = [], cells = []; for (let r = 1; r <= N; r += 2) for (let c = 1; c <= N; c += 2) { cells.push([r, c]); } if (O1.length) return null; const col = (S, x) => cells.forEach(([r, c]) => { S.mk[`${r}_${c}`] = x; });
      return { kind: 'pattern', eq: () => op('Odd and even products'), steps: [
        { say: `Look at ${Y('odd')} rows and ${Y('odd')} columns: 1, 3, 5, 7 …`, run: TS(() => { }), anim: find([1, 0], [3, 0], [5, 0], [0, 1], [0, 3], [0, 5]) },
        { say: `Every odd product is where an odd row meets an odd column. 3 × 5 = ${O(15)}. So odd × odd = ${A('odd')}.`, run: TS(S => col(S, 't')), anim: land([1, 1], [3, 5], [5, 7], [7, 9]) },
        { say: `An even row has only even products. 4 × 5 = ${PU(20)}. So even × odd = ${A('even')}.` + E.end('An even number makes pairs. More groups of pairs are still even.', `One even factor, an even answer.`), run: TS(S => { S.seg = [{ r: 4 }]; }), anim: readRows([4], N) }] }; }
    const m = /(?:look (?:at|down) the|in the) (\d+) column/i.exec(t); if (!m || !/ends? in|last digit|pattern/i.test(t)) return null; const k = +m[1]; if (k > N) return null; const L = mults(k, k * 10), ev = /is even/i.test(t), pick = ev ? L.filter(v => v % 2 === 0) : L, ds = sorted(uniq(pick.map(v => v % 10))); if (P.ans.length && !ds.every(d => P.ans.includes(d))) return null; const mk = w => Object.fromEntries(pick.map(v => [`${v / k}_${k}`, w]));
    return { kind: 'pattern', eq: () => `${op('The')}${E.g(k)}${op('column')}`, steps: [
      { say: `Read down the ${Y(k)}s column: ${L.slice(0, 6).join(', ')} … Each number is ${O(k)} more.`, run: TS(S => { S.seg = [{ c: k, to: 10 }]; }), anim: readCol(k, 1, 10) },
      { say: ev ? `Find the even ones: ${pick.map(x => Y(x)).join(' ')}.` : `Look at the last digit of each one: ${L.slice(0, 6).map(v => Y(v % 10)).join(' ')} …`, run: TS(S => { S.seg = [{ c: k, to: 10 }]; S.mk = mk('t'); }), anim: land(...pick.slice(0, 10).map(v => [v / k, k])) },
      { say: `${ev ? 'They end' : 'Every number ends'} in ${ds.map(x => A(x)).join(' or ')}.` + E.end(`Adding ${k} each time makes the pattern.`, `The ${E.b(k)}s end in ${ds.map(x => E.b(x)).join(' or ')}.`), run: TS(S => { S.seg = [{ c: k, to: 10 }]; S.mk = mk('t'); }), anim: land(...pick.slice(0, 10).map(v => [v / k, k])) }] };
  }
  // 16 × 3 = 8 × 2 × 3 = 8 × 6 = 48
  function pairT(P, N, ok) {
    const m = /(\d+) × (\d+) = (\d+) × (\d+) × (\d+) = (\d+) × (\d+) = (\d+)/.exec(P.at); if (!m) return null; const [a, b, x, y, z, p, q, v] = m.slice(1).map(Number); if (x * y !== a || z !== b || p !== x || q !== y * z || p * q !== v || !ok(y, z, p, q)) return null;
    return { kind: 'pairs', eq: done => `${E.g(a)}${E.op('*')}${E.g(b)}${EQL}${E.a(v, done)}`, steps: [
      { say: `${a} rows is past the chart. ${a} is ${O(`${x} × ${y}`)}. So do ${x} × ${y} × ${b}.`, run: TS(() => { }), anim: find([x, 0], [y, 0], [0, b]) },
      { say: `First ${y} × ${b}. Row ${y} and column ${b} meet at ${O(q)}.`, run: TS(S => { S.hit = [y, z]; S.rev.p = true; }), anim: readCol(z, 1, y) },
      { say: `Then ${x} × ${q}. Row ${x} and column ${q} meet at ${A(v)}.<br>So ${a} × ${b} = ${A(v)}.` + E.end(`${x} × ${y} is still ${a}. Only the order changed.`, `${E.b(x)} times ${E.b(q)} is ${E.b(v)}.`), run: TS(S => { S.hit = [p, q]; S.rev.p = true; }), anim: readCol(q, 1, p) }] };
  }
  const T1 = f => (S0, P0) => { const P = prob(P0), N = S0.N || 12, ok = (...v) => v.every(x => isI(x) && x >= 1 && x <= N); return f(P, N, ok, S0); };
  API.more.timesFirst = T1((P, N, ok) => claimsT(P, N, ok) || compareT(P, N, ok) || factsT(P, N, ok));
  API.more.times = T1((P, N, ok, S0) => { for (const f of [ruleT, comfacT, commonT, factorsT, bothT, stepsT, subsetT, turned, tableT, ratioT, pairT, partT, splitT, shapeT, patternT, listT]) { const p = f(P, N, ok, S0); if (p) return p; } return null; });

  /* ================ the 1 to 100 chart */
  const clean0 = (X, S) => { X.base(S); S.hid = []; }, up1 = s => s[0].toUpperCase() + s.slice(1);
  function claimsH(X) {
    const L = claimsOf(X.P); if (!L || !L.every(c => c.k === 'swap' || c.k === 'fac' || c.k === 'div' ? false : c.k === 'fact' ? X.on(c.v[0] * c.v[1]) && Math.max(c.v[0], c.v[1]) <= 12 : c.k === 'sum' ? X.on(c.v[0]) : X.on(c.n) && c.ks.every(k => k <= 25))) return null;
    const top = Math.max(...L.map(c => c.k === 'sum' ? 100 : c.k === 'fact' ? c.v[0] * c.v[1] : c.n)), fit = X.crop([1, top]);
    const steps = L.map(c => {
      if (c.k === 'sum') { const [a, b] = c.v, t = Math.floor(b / 10), o = b % 10, m = a + 10 * t, r = a + b, big = Math.max(...L.map(x => x.v[0] + x.v[1])) > 100 && X.lo === 1, onB = v => v <= (big ? 120 : X.hi), seq = range(1, t).map(i => a + 10 * i).filter(onB); return { say: `${a} + ${b}: go down ${S_(t, 'row')} to ${O(m)}, then on ${PU(o)}. We get ${r}. Make 100? ${verdict(c)}.`, run: S => { clean0(X, S); if (big) { S.rows = 12; S.r0 = Math.max(0, Math.floor((Math.min(...L.map(x => x.v[0])) - 1) / 10) - 1); S.r1 = 11; } S.sh[a] = C.y; seq.forEach(v => { S.sh[v] = C.o; X.jump(S, v - 10, v); }); if (onB(r)) S.sh[r] = c.ok ? C.a : C.p; }, anim: hopsH(seq.map((_, i) => i), seq) }; }
      if (c.k === 'fact') { const [a, b, r] = c.v, v = a * b, k = b; return { say: `${a} × ${b}: count ${S_(a, 'group')} of ${b}: ${read(mults(k, v))}. ${c.w} is ${verdict(c)}${c.ok ? '.' : `, it is ${v}.`}`, run: S => { clean0(X, S); fit(S); mults(k, v).forEach(x => { S.sh[x] = C.m; }); S.sh[v] = C.a; }, anim: chipsIn(mults(k, v)) }; }
      const k = c.ks.find(x => c.n % x) || c.ks[0], to = Math.ceil(c.n / k) * k, M = mults(k, Math.min(to, X.hi));
      return { say: `${up1(c.w)}? ${c.ks.length > 1 && c.ok ? `Count in ${c.ks[0]}s and in ${c.ks[1]}s. Both land on ${c.n}` : `Count in ${k}s: ${read(M)}. We ${c.n % k ? 'jump over' : 'land on'} ${c.n}`}. ${verdict(c)}.`, run: S => { clean0(X, S); fit(S); (c.ok ? c.ks : [k]).forEach((x, i) => mults(x, Math.min(to, X.hi)).forEach(v => { S.sh[v] = i ? C.p : C.m; })); S.sh[c.n] = c.ok ? C.a : C.y; }, anim: chipsIn(uniq(M.concat(c.n))) }; });
    last(steps).say += E.end(L[0].k === 'sum' ? 'The ones make 10. Then the tens make 9 tens.' : 'If the count lands on it, it is a multiple.', L[0].k === 'sum' ? `Two numbers can make ${E.b(100)}.` : `Count and check each one.`);
    return { kind: 'claims', eq: () => op(L[0].yn ? 'Yes or no?' : 'True or false?'), steps };
  }
  // the pairs that make 100, the number that is missing to 100
  function to100(X) {
    const { P } = X; if (!/100/.test(P.t)) return null; const m = /complement of (\d+)/i.exec(P.t), w = /(?:^|· )(\d+) \+ (\d+) = 100/.exec(P.at), a = m ? +m[1] : w && /more|need/i.test(P.t) ? +w[1] : 0;
    if (a) return a < 100 ? addSub(X, { a, b: 100 - a, op: '+', r: 100, miss: 'b', v: 100 - a }) : null;
    const L = [...P.at.matchAll(/(\d+) \+ (\d+) = 100/g)].map(x => [+x[1], +x[2]]).filter(x => x[0] + x[1] === 100); if (L.length < 2 || L.length > 3) return null;
    return { kind: 'make100', eq: done => L.map(x => `${E.a(`${x[0]} + ${x[1]}`, done)}`).join(op(' , ')) + EQL + E.g(100), steps: L.map(([a1, b], i) => { const t = Math.floor(b / 10), o = b % 10, seq = range(1, t).map(j => a1 + 10 * j), ones = range(1, o).map(j => a1 + 10 * t + j); return { say: `Start at ${Y(a1)}. Down ${S_(t, 'row')} is ${O(t * 10)}. On ${PU(o)} more is 100. So ${A(`${a1} + ${b}`)} = 100.` + (i === L.length - 1 ? E.end('The ones make 10. The tens make 9 more tens.', `${E.b(a1)} and ${E.b(b)} make ${E.b(100)}.`) : ''), run: S => { clean0(X, S); S.sh[a1] = C.y; seq.forEach(v => { S.sh[v] = C.o; X.jump(S, v - 10, v); }); ones.forEach(v => { S.sh[v] = C.p; }); S.sh[100] = C.a; }, anim: hopsH(seq.map((_, j) => j), seq) }; }) };
  }
  // "All multiples of 10 are multiples of 5." Look for one that does not fit
  function subsetsOf(P, hi) {
    const t = P.t, L = []; let m; const re = /(?:all multiples of|every (?:number (?:divisible by|ending in)|multiple of)) (\d+) (?:are multiples of|is (?:a multiple of|divisible by)) (\d+)|every (even) number is divisible by (\d+)/gi;
    while ((m = re.exec(t))) L.push({ a: m[3] ? 2 : +m[1], b: +(m[2] || m[4]), end: /ending in/i.test(m[0]), w: m[0] }); if (!L.length || L.length > 2 || L.some(x => x.a > 20 || x.b > 20)) return null;
    const an = (P.at.match(/\b(true|false|yes|no)\b/gi) || []).map(x => /true|yes/i.test(x)); L.forEach(x => { x.S = x.end ? range(1, hi).filter(v => v % 10 === x.a) : mults(x.a, hi); x.bad = x.S.find(v => v % x.b); x.ok = x.bad == null; });
    return an.length && !L.every((x, i) => an[i] === x.ok) ? null : L;
  }
  function subsetH(X) {
    const hi = Math.min(X.hi, 50), L = subsetsOf(X.P, hi); if (!L) return null; const fit = X.crop([1, hi]), steps = [];
    L.forEach(x => { const nm = x.end ? `numbers that end in ${x.a}` : x.w.match(/even/i) ? 'even numbers' : `multiples of ${x.a}`;
      steps.push({ say: `Mark the ${nm}: ${read(x.S)}.`, run: S => { clean0(X, S); fit(S); x.S.forEach(v => { S.sh[v] = C.o; }); }, anim: chipsIn(x.S) });
      steps.push({ say: `Are they all in the ${Y(x.b)}s? ${x.ok ? `Yes. ${A('True')}.` : `No. ${A(x.bad)} is not in the ${x.b}s, so it is ${A('False')}.`}`, run: S => { x.S.forEach(v => { S.sh[v] = v % x.b ? C.x : C.m; }); if (!x.ok) S.sh[x.bad] = C.a; }, anim: chipsIn(x.ok ? x.S : [x.bad]) }); });
    const z = last(L); last(steps).say += E.end(z.ok ? `${z.a} is ${z.a / z.b} × ${z.b}, so every ${z.a} is in the ${z.b}s.` : 'One number that does not fit is enough.', z.ok ? `Every ${E.b(z.a)} is in the ${E.b(z.b)}s.` : `${E.b(z.bad)} does not fit. It is false.`);
    return { kind: 'subset', eq: () => op('True or false?'), steps };
  }
  function ruleH(X) {
    return rulePlan(X.P, (R, x, say) => { const k = x.k === 6 ? 3 : x.k, top = k % 3 ? 50 : Math.ceil(R.sum / k) * k, L = k % 3 ? mults(k, 50) : mults(k, top); if (!L.every(X.on)) return null; return { say, run: S => { clean0(X, S); X.crop([1, top])(S); L.forEach(v => { S.sh[v] = C.m; }); if (k % 3 === 0) S.sh[R.sum] = R.sum % k ? C.y : C.a; }, anim: chipsIn(uniq(L.concat(k % 3 ? [] : [R.sum]))) }; },
      R => X.on(R.sum) ? { say: digitSay(R) + ` Find ${R.sum} on the chart.`, run: S => { clean0(X, S); X.crop([1, R.sum])(S); S.sh[R.sum] = C.y; }, anim: chipsIn([R.sum]) } : null);
  }
  // counting on from 57, greater than 45, between 32 and 35: a stretch of the chart, and the numbers that are in it
  function aheadH(X) {
    const { P, t, on, hi, lo } = X; let m, a = null, b = null, w = '', ref = null, s1 = '';
    if ((m = /count(?:s|ing)? (?:up|forwards?|on) from (\d+)(?: to (\d+))?/i.exec(t)) && /circle the numbers|does|say/i.test(t)) { a = +m[1]; b = m[2] ? +m[2] : Math.min(100, hi); w = `Counting on from ${a}${m[2] ? ` to ${b}` : ''}`; }
    else if ((m = /greater than (\d+) and less than (\d+)|between (\d+) and (\d+)/i.exec(t)) && /write|circle|numbers? (?:i could|could)/i.test(t) && !/arrow|line|prime|factor|multiple|digit|common/i.test(t)) { a = +(m[1] || m[3]) + 1; b = +(m[2] || m[4]) - 1; w = `Between ${a - 1} and ${b + 1}`; ref = [a - 1, b + 1]; s1 = 'We need the numbers between them.'; }
    else if ((m = /numbers (?:that are )?(greater|less) than (\d+)/i.exec(t)) || (m = /circle all the numbers that make it true\. (\d+) ([<>])/i.exec(t))) { const g = m[1] === 'greater' || m[2] === '<', v = +(isNaN(m[2]) ? m[1] : m[2]); a = g ? v + 1 : lo; b = g ? 100 : v - 1; w = `${g ? 'Greater' : 'Less'} than ${v}`; ref = [v]; s1 = g ? 'Bigger numbers come after it.' : 'Smaller numbers come before it.'; }
    if (a == null || !on(a) || !on(b) || b < a) return null; const both = /both say (\d+)/i.exec(t), an = both ? [+both[1]] : sorted(uniq(P.lead.length ? P.lead : P.ans)); if (!an.length || an.length > 10 || !an.every(v => v >= a && v <= b)) return null;
    const L = range(a, b), short = L.length <= 14 ? L : range(a, b - Math.max(...an) <= 5 ? b : Math.max(...an)), fit = X.crop([a, Math.max(...an)].concat((ref || []).filter(on))), run = (S, c) => short.forEach(v => { S.sh[v] = c; }), line = L.length <= 6 ? L.join(', ') : `${a}, ${a + 1}, ${a + 2} … ${b}`;
    return { kind: 'ahead', eq: () => op(w), steps: [
      { say: ref ? `Find ${list(ref.map(x => Y(x)))}. ${s1}` : `Find ${Y(a)}. The count starts here.`, run: S => { clean0(X, S); fit(S); (ref || [a]).filter(on).forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn(ref || [a]) },
      { say: `${w}: ${O(line)}. The numbers get bigger as you go on.`, run: S => run(S, C.m), anim: chipsIn(short) },
      { say: `In the count: ${an.map(x => A(x)).join(' ')}.${both ? ` ${A('Yes')}. Counting back passes ${an[0]} too.` : ''}`.replace('In the count', /^Count/.test(w) ? 'They say' : 'These fit').replace(/They say: (.*?)\. (.*)Yes/, 'The count has $1. $2Yes') + E.end(/^Less/.test(w) ? 'Smaller numbers come before it.' : 'Bigger numbers come after it on the chart.', `${E.b(an[0])} is ${/^Less/.test(w) ? 'less than' : an[0] === a ? 'the first one:' : 'more than'} ${E.b(/^Less/.test(w) ? b + 1 : a)}.`), run: S => { an.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(an) }] };
  }
  // Before 31:   After 47:   After 39:
  function besideH(X) {
    const L = [...X.t.matchAll(/\b(before|after) (\d+):/gi)].map(m => ({ w: m[1].toLowerCase(), n: +m[2], v: +m[2] + (/after/i.test(m[1]) ? 1 : -1) })); if (L.length < 2 || L.length > 5 || !L.every(x => X.on(x.n) && X.on(x.v) && okAns(X.P, x.v))) return null; const vs = L.map(x => x.v);
    return { kind: 'next', eq: done => L.map(x => `${op(up1(x.w))}${E.g(x.n)}${op(':')}${E.a(x.v, done)}`).join(' '), steps: L.map((x, i) => ({ say: `Find ${Y(x.n)}. ${x.w === 'after' ? '1 square on' : '1 square back'} is ${A(x.v)}. ${A(x.v)} comes just ${x.w} ${x.n}.` + (i === L.length - 1 ? E.end('After is 1 more. Before is 1 less.', `${E.b(x.v)} is just ${x.w} ${E.b(x.n)}.`) : ''), run: S => { X.base(S); X.crop(L.map(y => y.n))(S); S.hid = vs.slice(i + 1); S.sh[x.n] = C.y; S.sh[x.v] = C.a; if (Math.floor((x.n - X.lo) / 10) === Math.floor((x.v - X.lo) / 10)) X.jump(S, x.n, x.v); }, anim: Math.floor((x.n - X.lo) / 10) === Math.floor((x.v - X.lo) / 10) ? hopsH([0], [x.v]) : chipsIn([x.n, x.v]) })) };
  }
  // Saad starts at 6 and counts in 10s. Will Saad say 26?   A pattern starts at 7, add 4: will 30 be in it?
  function sayH(X) {
    const t = X.t; let m = /starts? at (\d+)[^.]*?counts? in (\d+)s\..*?say (\d+)/i.exec(t), a, d, n; if (m) { a = +m[1]; d = +m[2]; n = +m[3]; }
    else if ((m = /starts? at (\d+)\. (?:the rule is )?add (\d+)\. will (\d+) be/i.exec(t))) { a = +m[1]; d = +m[2]; n = +m[3]; } else if ((m = /counts? in (\d+)s from 0\. does \w+ say (\d+)/i.exec(t))) { d = +m[1]; a = d; n = +m[2]; } else return null;
    const yes = n >= a && (n - a) % d === 0, w = /(?:^|yes no ?)\W*(yes|no)\b(?! no)/i.exec(X.P.at || t.slice(t.search(/yes no/i))); if (w && /yes/i.test(w[1]) !== yes) return null; const to = a + Math.ceil((n - a) / d) * d, L = range(0, (to - a) / d).map(i => a + d * i); if (n < a || !L.every(X.on) || L.length > 15) return null; const fit = X.crop([a, to]);
    return { kind: 'say', eq: done => `${op(`Count in ${d}s from ${a === d && /from 0/.test(t) ? 0 : a}:`)}${E.g(n)}${op('?')}${E.a(yes ? 'Yes' : 'No', done)}`, steps: [
      { say: `Start at ${Y(a)}. Each number is ${O(d)} more.`, run: S => { clean0(X, S); fit(S); S.sh[a] = C.y; }, anim: chipsIn([a]) },
      { say: `Count: ${read(L)}.`, run: S => { L.slice(1).forEach((v, i) => { S.sh[v] = C.m; X.jump(S, L[i], v); }); }, anim: hopsH(L.slice(1).map((_, i) => i), L.slice(1)) },
      { say: (yes ? `The count lands on ${A(n)}. ${A('Yes')}.` : `The count goes from ${L[L.length - 2]} to ${to}. It jumps over ${n}. ${A('No')}.`) + E.end(d === 10 ? `The ones digit stays ${a % 10}.` : `Every jump is ${d}.`, yes ? `${E.b(n)} is in the count.` : `${E.b(n)} is not in the count.`), run: S => { S.sh[n] = yes ? C.a : C.x; }, anim: chipsIn([n]) }] };
  }
  // one number in a count is wrong, or does not belong
  function wrongH(X) {
    const { P, t } = X; if (!/does not belong|wrong|mistake|jassim is right|is .* right/i.test(t) || !/count/i.test(t)) return null; const ks = [...t.matchAll(/in (\d+)s:? ?/gi)].map(m => +m[1]), L = [];
    const tryRun = (r, k) => { for (let l = 1; l <= 3; l++) { const a = +r.slice(0, l); if (String(a).length !== l) continue; for (const x of P.ans) { let v = a, s = '', i = 0, at = -1, T = []; while (s.length < r.length && i < 12) { if (at < 0 && r.slice(s.length).startsWith(String(x)) && x !== v) { at = i; s += x; } else s += v; T.push(v); v += k; i++; } if (s === r && at > 0) return { k, T, x, i: at, v: T[at] }; } } return null; };
    const lst = /in (\d+)s: (\d+(?:, \d+)+)\. /i.exec(t); if (lst) { const g = numsOf(lst[2]), k = +lst[1], i = g.findIndex((v, j) => v !== g[0] + k * j); if (i > 0 && g.every((v, j) => j === i || v === g[0] + k * j)) L.push({ k, T: g.map((_, j) => g[0] + k * j), x: g[i], i, v: g[0] + k * i }); }
    else { const rs = t.match(/\d{4,}/g) || []; rs.forEach((r, i) => { const h = tryRun(r, ks[Math.min(i, ks.length - 1)]); if (h) L.push(h); }); if (L.length !== rs.length) return null; }
    if (!L.length || L.length > 2 || !L.every(h => h.T.every(X.on) && X.on(h.x))) return null; const steps = [];
    L.forEach(h => { steps.push({ say: `Count in ${Y(h.k)}s: ${h.T.join(', ')}.`, run: S => { clean0(X, S); X.crop(h.T.concat(h.x))(S); h.T.forEach(v => { S.sh[v] = C.m; }); }, anim: chipsIn(h.T) });
      steps.push({ say: `${A(h.x)} is not in the count. After ${h.T[h.i - 1]} comes ${O(h.v)}.`, run: S => { S.sh[h.x] = C.a; S.sh[h.v] = C.o; X.jump(S, h.T[h.i - 1], h.v); }, anim: chipsIn([h.x, h.v]) }); });
    const z = last(L); last(steps).say += E.end(`Every jump must be ${z.k}.`, `${E.b(z.T[z.i - 1])} and ${E.b(z.k)} more is ${E.b(z.v)}.`);
    return { kind: 'wrong', eq: done => `${op('Does not belong:')}${E.a(L.map(h => h.x).join(' and '), done)}`, steps };
  }
  function commonH(X) {
    const { P, on } = X, V = vennOf(P); let a, b, an, L1;
    if (V) { ({ a, b } = V); if (!V.L.every(on) || a > 25 || b > 25) return null; const top = Math.max(...V.L), M = k => V.L.filter(v => v % k === 0), fit = X.crop([1, top]);
      return { kind: 'venn', eq: () => `${op('Sort: multiples of')}${E.g(a)}${op('and')}${E.g(b)}`, steps: [
        { say: `Find the numbers from the problem.`, run: S => { clean0(X, S); fit(S); V.L.forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn(sorted(V.L)) },
        { say: `Which are in the ${a}s? ${sorted(M(a)).map(x => O(x)).join(' ') || 'None'}. ${a === 5 || a === 10 ? `Look at the ones digit.` : `Count in ${a}s to check.`}`, run: S => { M(a).forEach(v => { S.sh[v] = C.o; }); }, anim: chipsIn(M(a)) },
        { say: `Which are in the ${b}s? ${sorted(M(b)).map(x => PU(x)).join(' ') || 'None'}. ${b === 5 || b === 10 ? `Look at the ones digit.` : `Count in ${b}s to check.`}`, run: S => { M(b).forEach(v => { S.sh[v] = C.p; }); }, anim: chipsIn(M(b)) },
        { say: vennEnd(V), run: S => { V.none.forEach(v => { S.sh[v] = C.x; }); V.A1.forEach(v => { S.sh[v] = C.o; }); V.B1.forEach(v => { S.sh[v] = C.p; }); V.both.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(V.both) }] }; }
    const cl = /\bis (\d+) a common multiple of (\d+) and (\d+)/i.exec(X.t); if (cl) { if (cl[1] % cl[2] || cl[1] % cl[3]) return null; [a, b] = [+cl[2], +cl[3]]; an = [+cl[1]]; } else { const ab = twoCounts(P); if (!ab) return null; [a, b] = ab; an = commonWant(P, lcm(a, b)); if (!an && /both:/i.test(P.at)) an = numsOf(P.at.split(/both:/i)[1]); }
    if (!an || !an.every(v => on(v) && v % lcm(a, b) === 0) || a > 25 || b > 25) return null; const top = Math.max(...an), A1 = mults(a, top), B1 = mults(b, top), fit = X.crop([1, top]); L1 = A1.filter(v => B1.includes(v));
    return { kind: 'common', eq: done => `${E.g(a)}${op('and')}${E.g(b)}${op(':')}${E.a(cl ? 'Yes' : an.join(', '), done)}`, steps: [
      { say: `Count in ${O(a)}s: ${read(A1)}.`, run: S => { clean0(X, S); fit(S); A1.forEach(v => { S.sh[v] = C.o; }); }, anim: chipsIn(A1) },
      { say: `Count in ${PU(b)}s: ${read(B1)}.`, run: S => { B1.forEach(v => { S.sh[v] = L1.includes(v) ? C.y : C.p; }); }, anim: chipsIn(B1) },
      { say: `In both counts: ${an.map(x => A(x)).join(' ')}.` + E.end(`${an[0]} is ${an[0] / a} × ${a} and ${an[0] / b} × ${b}.`, `${E.b(an[0])} is in both counts.`), run: S => { an.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(an) }] };
  }
  // n groups of k: one number for each group
  function groupsH(X, n, k, div, w) {
    const v = n * k; if (!X.on(v) || k < 2 || k > 50 || n > 12 || n < 1) return null; const L = mults(k, v), fit = X.crop([1, v]), g = w || 'group';
    return { kind: 'groups', eq: done => div ? `${E.g(v)}${E.op('/')}${E.g(k)}${EQL}${E.a(n, done)}` : `${E.g(n)}${E.op('*')}${E.g(k)}${EQL}${E.a(v, done)}`, steps: [
      { say: `Each ${g} is ${Y(k)}. The first ${g} lands on ${Y(k)}.`, run: S => { clean0(X, S); fit(S); S.sh[k] = C.y; }, anim: chipsIn([k]) },
      n > 1 ? { say: div ? `Count in ${k}s until you get to ${v}: ${read(L)}.` : `Count one number for each ${g}: ${read(L)}.`, run: S => { L.slice(1).forEach((x, i) => { S.sh[x] = C.o; X.jump(S, L[i], x); }); }, anim: hopsH(L.slice(1).map((_, i) => i), L.slice(1)) } : null,
      { say: (div ? `We said ${A(n)} numbers. So ${v} ÷ ${k} = ${A(n)}.` : `${S_(n, g)} of ${k} ${n === 1 ? 'is' : 'are'} ${A(v)}.<br>So ${n} × ${k} = ${A(v)}.`) + E.end(`Every ${g} adds ${k} more.`, `${E.b(n)} ${k}s ${n === 1 ? 'is' : 'are'} ${E.b(v)}.`), run: S => { S.sh[v] = C.a; }, anim: chipsIn([v]) }].filter(Boolean) };
  }
  function countH(X) {
    const { P, t, on } = X; let m;
    const F = factsOf(P, (...v) => v.every(x => isI(x) && x >= 1 && x <= 12)); if (F && F.every(x => on(x.op === '×' ? x.r : x.a))) { const fit = X.crop([1, Math.max(...F.map(x => x.op === '×' ? x.r : x.a))]); const steps = F.map(x => { const v = x.op === '×' ? x.r : x.a, M = mults(x.b, v); return { say: x.op === '×' ? `${x.a} × ${x.b}: count ${S_(x.a, 'group')} of ${x.b}: ${read(M)}. So ${x.a} × ${x.b} = ${A(x.r)}.` : `${x.a} ÷ ${x.b}: count in ${x.b}s to ${x.a}: ${read(M)}. That is ${A(x.r)} ${x.r === 1 ? 'number' : 'numbers'}.`, run: S => { clean0(X, S); fit(S); M.forEach((y, i) => { S.sh[y] = C.o; if (i && [1, 5, 10].includes(x.b)) X.jump(S, M[i - 1], y); }); S.sh[v] = x.op === '×' ? C.a : C.y; }, anim: M.length > 1 && [1, 5, 10].includes(x.b) ? hopsH(M.slice(1).map((_, i) => i), M.slice(1)) : chipsIn(M) }; }); last(steps).say += factsEnd(last(F)); return { kind: 'facts', eq: factsEq(F), steps }; }
    const s = API.asked(P, '×x*÷'); if (s && [s.a, s.b, s.r].every(isI) && !/true|false|mistake/i.test(t)) { if (s.op === '÷' && s.miss === 'r') return groupsH(X, s.r, s.b, true); if (s.op === '×' && s.miss === 'r') { const sw = s.b < s.a && [2, 5, 10].includes(s.a) && ![2, 5, 10].includes(s.b); return sw ? groupsH(X, s.b, s.a) : groupsH(X, s.a, s.b); } }
    if ((m = /^(?:★ ?)*(\d+)((?: \+ \1){2,}) = (\d+)/.exec(t.replace(/^[^\d]*/, '')))) { const k = +m[1], n = m[2].split('+').length; return n * k === +m[3] ? groupsH(X, n, k) : null; }
    // coins and notes: 25dh 10dh 5dh 5dh
    const coins = (t.match(/\d+ ?dh/gi) || []).map(x => parseInt(x, 10)); if (coins.length > 2 && /count the money|how much/i.test(t) && !/each|less|more/i.test(t)) { let c = coins; if (/, \d+ dh/.test(t) && c.length % 2 === 0 && c.slice(0, c.length / 2).join() === c.slice(c.length / 2).join()) c = c.slice(c.length / 2); return moneyH(X, c); }
    const v = P.ans.length ? P.ans[0] : (m = /in all ?(\d+)$/i.exec(t)) ? +m[1] : null, k = (m = /count [^.]*?in (\d+)s/i.exec(t)) ? +m[1] : /(?:each \w+ (?:has|scores) |bags of |10{1}(?=10101))10/i.test(t) || /101010/.test(t) ? 10 : 0;
    const vv = k && /enough/i.test(t) ? P.ans.filter(x => x % k === 0).pop() : v;
    if (k && vv && (P.ans.length <= 2 || vv !== v) && vv % k === 0 && vv / k >= 2 && /in all|how many|enough|score/i.test(t)) return on(vv) ? groupsH(X, vv / k, k, false, (m = /(bag|dart|hand)s?\b/i.exec(t)) ? m[1].toLowerCase() : 'group') : null;
    if ((m = /count the tens: (\d+) rods of 10/i.exec(t))) return groupsH(X, +m[1], 10, false, 'rod');
    if (/how many apples\?/i.test(t) && P.ans.length === 1 && v % 10 === 0) return groupsH(X, v / 10, 10);
    if (!P.at && (m = /(\d+) groups of 10 and (\d) more\. (\d+)/i.exec(t))) return K.place(Object.assign({}, X, { P: Object.assign({}, P, { at: m[0] }), t: 'count the straws' }));
    return null;
  }
  function moneyH(X, c) {
    c = c.slice().sort((a, b) => b - a); const tot = c.reduce((a, b) => a + b, 0); if (!X.on(tot) || c.length > 12 || !okAns(X.P, tot)) return null; const vals = uniq(c), steps = [], fit = X.crop([1, tot]); let at = 0;
    vals.forEach((k, gi) => { const n = c.filter(x => x === k).length, L = range(1, n).map(i => at + k * i), a0 = at, js = L.filter((v, i) => i || a0); at = last(L);
      steps.push({ say: `${n === 1 ? `One ${k} dh` : `${n} × ${k} dh. Count in ${k}s`}${a0 ? ` from ${a0}` : ''}: ${(gi % 2 ? PU : O)(read(L))}.`, run: S => { if (!gi) { clean0(X, S); fit(S); } S.jumps = []; L.forEach((v, i) => { S.sh[v] = gi % 2 ? C.p : C.o; if (i || a0) X.jump(S, v - k, v); }); }, anim: js.length ? hopsH(js.map((_, i) => i), js) : chipsIn(L) }); });
    last(steps).say += `<br>We land on ${A(tot)} dh.` + E.end('Start with the biggest. Then count on.', `The money is ${E.b(tot)} dirhams.`); const f = last(steps).run; last(steps).run = S => { f(S); S.sh[tot] = C.a; };
    return steps.length >= 2 && steps.length <= 6 ? { kind: 'money', eq: done => `${c.length <= 5 ? c.map(x => E.g(x)).join(E.op('+')) : op('The money')}${EQL}${E.a(tot, done)}`, steps } : null;
  }
  // what the problem asks about a pattern: odd or even, the ones digits
  const noteOf = (t, L, d) => /odd|even|O or E/i.test(t) ? (d % 2 ? `Odd and even ${A('take turns')}.` : `All the numbers are ${A(L[0] % 2 ? 'odd' : 'even')}.`) + (/(\d+)th number/i.test(t) ? ` The ${/(\d+)th/i.exec(t)[0]} number is ${last(L)}: ${A(last(L) % 2 ? 'odd' : 'even')}.` : '') : /units digit|ones digit/i.test(t) ? `The ones digits are ${L.map(v => A(v % 10)).join(' ')}.` : '';
  // more counts: a rule with no answer, a run of boxes, two tracks, counting both ways
  function countsH(X) {
    const { P, t, on } = X; let m; const Q = (L, d, from) => seqPlan(X, { d, L, from: from || L.map(v => v - d) }); if (/mistake|is (?:right|correct)/i.test(t)) return null;
    // Start at 9. Add 6 each time.
    if ((m = /start (?:at|with|from) (\d+)[.,;]?\s*(?:and )?(add|subtract|take away)\s+(\d+)/i.exec(t)) || (m = /step 1 has (\d+) squares\. (each step) adds (\d+)/i.exec(t))) { const a = +m[1], d = (/add|each/i.test(m[2]) ? 1 : -1) * +m[3], ps = (t.match(new RegExp(`[+-] ${m[3]}(?!\\d)`, 'g')) || []).length, st = /step (\d+)[^\d]*(?:has|\?)/i.exec(t.slice(m[0].length + m.index)), th = /(\d+)th number/i.exec(t), end = [...(t + ' ' + P.at).matchAll(/\d+(?:, \d+)+/g)].map(x => (last(numsOf(x[0])) - a) / d).filter(i => isI(i) && i > 0 && i < 9).reduce((x, y) => Math.max(x, y), 0), n = Math.min(8, st ? +st[1] - 1 : th ? +th[1] - 1 : Math.max(ps, end) || 4), L = range(1, n).map(i => a + d * i); if (t.match(/start at/gi) && t.match(/start at/gi).length > 1) return null;
      if (P.ans.length && !P.ans.some(v => L.includes(v)) && !/units digit|O or E|even number/i.test(t)) return null; if (!P.at && (m = /\((\d+), (\d+)/.exec(t)) && +m[2] !== a + d) return null; return seqPlan(X, { d, L, from: L.map(v => v - d), note: noteOf(t, [a].concat(L), d) }); }
    // the whole pattern in the answer: 5 squares each time (3, 5, 7, 9, 11)
    if (/pattern|table|step/i.test(t) && (m = /\((\d+(?:, \d+){3,})\)/.exec(said(P)))) { const L = numsOf(m[1]), d = L[1] - L[0]; if (d && L.every((v, i) => !i || v - L[i - 1] === d)) return Q(L.slice(1), d); }
    // 86, 87, ?    10, 20, 30: 31 or 40?   Count back in 10s from 82
    const k = (m = /count (?:back |on |up )?(?:down )?in (\d+)s/i.exec(t)) ? +m[1] : 0, back = /count(?:ing)? (?:back|down)/i.test(t);
    if (/forwards? and backwards?/i.test(t) && k && (m = /from (\d+)/.exec(t))) { const a = +m[1], g = P.at.split('·').map(numsOf); if (g.length !== 2) return null; const up = Q(g[0], k), dn = Q(g[1], -k); if (!up || !dn || !g[0].every((v, i) => v === a + k * (i + 1)) || !g[1].every((v, i) => v === a - k * (i + 1))) return null;
      return two2(X, [[g[0], k], [g[1], -k]], k); }
    if (!/chart|square/i.test(t) && P.at.includes('·') || /^\d+s: /.test(P.at)) { const g = P.at.replace(/\. .*$/, '').split('·').map(s => numsOf(s.replace(/\d+s:/, ''))).filter(l => l.length), T = tracks(X, g); if (T) return T; }
    if (k && back && !P.at && (m = /from (\d+)/.exec(t))) { const a = +m[1], n = Math.max(1, Math.min(5, (t.match(/,/g) || []).length)); return Q(range(1, n).map(i => a - k * i).filter(v => v >= 0), -k); }
    if ((m = /counts? back in (\d+)s from (\d+)/i.exec(t)) && P.ans.includes(+m[2] - m[1])) return Q(range(1, Math.min(8, Math.floor(m[2] / m[1]))).map(i => m[2] - m[1] * i), -m[1]);
    if ((m = /count back from (\d+)/i.exec(t)) && P.lead.length > 2 && P.lead.every((v, i) => v === m[1] - i)) return Q(P.lead.slice(1), -1);
    if ((m = /(?<!\d)(\d+), , (\d+)(?!\d)/.exec(t)) && (m[2] - m[1]) % 2 === 0 && okAns(P, (+m[1] + +m[2]) / 2)) { const d = (m[2] - m[1]) / 2; if ([1, 2, 3, 4, 5, 10].includes(Math.abs(d))) return Q([+m[1] + d], d); }
    if (P.ans.length && /missing number|comes next/i.test(t) && P.at && P.lead.length <= 1 && !/\bin \d+s/.test(t)) { const v = P.ans[0]; if (on(v) && t.includes(String(v - 1)) && /^\d+/.test(P.at)) return Q([v], 1); }
    // a track with gaps and no answer line: 50 40 ? ? 10
    if (!P.at && /track|missing numbers|fill/i.test(t) && !/column|line/i.test(t)) { const r = runsOf(t)[0], sg = back ? -1 : 1, kk = k || 5; const S = r && r.length < 12 ? splits(r).filter(L => L.length > 2 && L.every((v, i) => !i || (v - L[i - 1]) * sg > 0 && (v - L[i - 1]) % kk === 0 && Math.abs(v - L[i - 1]) <= 3 * kk)) : []; if (S.length === 1) { const G = S[0], miss = range(0, Math.abs(last(G) - G[0]) / kk).map(i => G[0] + sg * kk * i).filter(v => !G.includes(v)); if (miss.length) return Q(miss, sg * kk); } }
    if ((m = /count on from (\d+)/i.exec(t)) && !P.at) return Q(range(1, 4).map(i => +m[1] + i), 1);
    if ((m = /(?<!\d)(\d{1,3}(?:, \d{1,3})+)(?: ?,| ?:| ?\.\.\.)/.exec(t))) { const g = numsOf(m[1]), d = g[1] - g[0], nx = last(g) + d, rest = t.slice(m.index + m[0].length); if (d && Math.abs(d) <= 10 && g.every((v, i) => !i || v - g[i - 1] === d) && okAns(P, nx) && (g.length > 2 || [1, 2, 5, 10].includes(Math.abs(d))) && !/multiple|circle the numbers|factor|common/i.test(t) && (!/\bor\b/.test(rest) || new RegExp(`\\b${nx}\\b`).test(rest))) return Q([nx], d); }
    // 171819?2010: the boxes run together, then the choices
    if (/comes next|missing|next number|find the rule|extend/i.test(t)) { for (const r of t.match(/\d{4,}/g) || []) { let q = apRun(r); if (!q && !P.at) { for (let c = r.length - 1; c > 3 && !q; c--) { const z = apRun(r.slice(0, c)); if (z && r.slice(c) === String(last(z.L) + z.d)) q = z; } } if (q && Math.abs(q.d) <= 25) { const nx = last(q.L) + q.d, tail = (P.at || t).match(/\. ?(\d+(?:, \d+)*)$/), LL = P.at && P.lead.length > 1 && P.lead[0] === nx ? P.lead : tail && numsOf(tail[1])[0] === nx ? numsOf(tail[1]) : [nx]; if (LL.every((v, i) => v === last(q.L) + q.d * (i + 1)) && (!P.ans.length || LL.some(v => P.ans.includes(v)) || /subtract|add/i.test(P.at))) return seqPlan(X, { d: q.d, L: LL, from: LL.map(v => v - q.d), given: q.L.length <= 8 ? q.L : null, note: /rule/i.test(t) ? `The rule is ${A(`${q.d > 0 ? 'add' : 'subtract'} ${Math.abs(q.d)}`)}.` : '' }); } } }
    // the answer is a stretch of the count the problem names
    const L = P.lead; if (k && !/which number|in all/i.test(t) && L.length && L.length <= 11 && L.every((v, i) => !i || Math.abs(v - L[i - 1]) === k && v - L[i - 1] === L[1] - L[0]) && !/both|common|does|circle a|true/i.test(t)) { const d = L.length > 1 ? L[1] - L[0] : back ? -k : k; return (d < 0) === back ? Q(L, d) : null; }
    // a number line with some of its tens written: 0 ? ? 30 ? ? 60
    if (/number line|track/i.test(t) && L.length > 2 && L.length <= 9) { const all = []; for (const kk of [10, 5, 2, 1]) if (L.every(v => v % kk === 0)) { const a = L[0] - kk; const r = (t.match(/\d{3,}/) || [''])[0]; let v = a, s = '', g = 0; while (s.length < r.length && g++ < 30) { if (!L.includes(v)) s += v; all.push(v); v += kk; } if (s === r) return Q(L, kk); } }
    return null;
  }
  // two counts, one after the other
  function two2(X, G, k) {
    const g0 = G.map(([L, d]) => ({ L, d, f: L[0] - d })), all = [].concat(...g0.map(g => g.L.concat(g.f))).filter(v => X.on(v)); if (![].concat(...g0.map(g => g.L.concat(g.f))).every(v => X.on(v) || v === 0) || G.length > 4) return null; const fit = X.crop(all), ans = [].concat(...G.map(g => g[0]));
    const steps = g0.map((g, i) => { const n = Math.abs(g.d), w = g.d > 0 ? 'more' : 'less', js = g.L.map((v, j) => [j ? g.L[j - 1] : g.f, v]).filter(p => X.on(p[0]) && X.on(p[1])); return { say: `${g.f === 0 ? 'Start at 0' : `Start at ${Y(g.f)}`}. Count ${g.d < 0 ? 'back ' : ''}in ${n}s: ${g.L.map(x => A(x)).join(' ')}.` + (i === G.length - 1 ? E.end(n === 10 ? 'Only the tens change. The ones stay the same.' : 'Every jump is the same size.', `${E.b(n)} ${w} than ${E.b(g.f)} is ${E.b(g.L[0])}.`) : ''), run: S => { X.base(S); fit(S); S.hid = [].concat(...g0.slice(i + 1).map(y => y.L)).filter(v => X.on(v) && !g.L.includes(v) && v !== g.f); if (X.on(g.f)) S.sh[g.f] = C.y; js.forEach(p => X.jump(S, p[0], p[1])); g.L.filter(X.on).forEach(v => { S.sh[v] = C.a; }); }, anim: js.length ? hopsH(js.map((_, j) => j), js.map(p => p[1])) : chipsIn(g.L) }; });
    return steps.length >= 2 ? { kind: 'tracks', eq: () => G.every(g => g[0].length === 1) && uniq(G.map(g => g[1])).length === 1 ? `${E.g(Math.abs(G[0][1]))}${op(G[0][1] < 0 ? 'less' : 'more')}` : `${op('Count in')}${E.g(uniq(G.map(g => Math.abs(g[1]))).join('s and ') + 's')}`, steps } : null;
  }
  function tracks(X, g) {
    const t = X.t, m = [...t.matchAll(/(\d+) (?:dh )?(more|less)\b/gi)].pop(), ks = [...t.matchAll(/(\d+)s/g)].map(x => +x[1]);
    if (g.length < 2 || g.length > 4) return null; const T = g.map(L => { if (L.length > 1) { const d = L[1] - L[0]; return Math.abs(d) <= 25 && L.every((v, i) => !i || v - L[i - 1] === d) && (ks.includes(Math.abs(d)) || m && Math.abs(d) === +m[1] || Math.abs(d) === 1 || !ks.length) ? [L, d] : null; } if (m && /each/i.test(t)) { const d = /less/i.test(m[2]) ? -m[1] : +m[1]; return X.P.nums.includes(L[0] - d) ? [L, d] : null; } return null; });
    if (!T.every(Boolean)) return null; T.forEach((x, i) => { const L = x[0], d = x[1], has = v => t.replace(/\d+ (?:more|less)/gi, '').includes(String(v)); if (L.length > 2 && !has(L[0] - d)) { if (has(L[0])) T[i] = [L.slice(1), d]; else if (has(last(L))) T[i] = [L.slice(0, -1).reverse(), -d]; } });
    const d1 = T.map(x => Math.abs(x[1])); return d1.every(d => d === 1) ? null : two2(X, T);
  }
  // missing numbers here and there on the chart: each from the number before it
  function fillH(X) {
    const { P, t, on } = X; if (/arrow|about|estimate/i.test(t) || !/\b1\d0 chart|hundred square|number line|track/i.test(t) || !P.at) return null; const L = uniq(numsOf(P.at)); if (L.length < 2 || L.length > 8 || !L.every(v => on(v) && on(v - 1)) || L.some(v => new RegExp(`\\b${v}\\b`).test(t.replace(/(?:to )?1[02]0( chart)?/gi, ''))) || !L.every(v => t.includes(String(v - 1)) || t.includes(String(v + 1)) || L.includes(v - 1))) return null; if (L.every(v => v % 10 === 0)) return null;
    const size = Math.ceil(L.length / 4), G = []; for (let i = 0; i < L.length; i += size) G.push(L.slice(i, i + size)); const fit = X.crop(L);
    const steps = [{ say: 'Find the empty squares. Look at the number just before each one.', run: S => { X.base(S); fit(S); S.hid = L.slice(); L.forEach(v => { if (!L.includes(v - 1)) S.sh[v - 1] = C.y; }); }, anim: chipsIn(L.map(v => v - 1)) }];
    G.forEach((g, i) => steps.push({ say: g.map(v => `After ${v - 1} comes ${A(v)}.`).join(' ') + (i === G.length - 1 ? E.end('Each square is 1 more than the one before it.', `${E.b(1)} more than ${E.b(last(g) - 1)} is ${E.b(last(g))}.`) : ''), run: S => { S.hid = S.hid.filter(v => !g.includes(v)); g.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(g) }));
    return { kind: 'fill', eq: () => op('The missing numbers'), steps };
  }
  function multiplesH(X) {
    const Q = multiplesOf(X.P); if (!Q || Q.k > 25) return null; const { k, no } = Q, yes = uniq(Q.yes), all = yes.concat(no).filter(v => v), rg = /between (\d+) and (\d+)/i.exec(X.t), ms = /misses/i.test(X.t) && X.P.ans.length === 1 ? X.P.ans[0] : 0; if (rg) return stretchH(X, k, +rg[1], +rg[2]); if (!yes.length || yes.length > 30 || !all.every(X.on) || all.length > 30) return null; const top = Math.max(...all), M = mults(k, top), fit = X.crop([1, top]), w = Q.odd;
    return { kind: 'multiples', eq: () => `${op('Multiples of')}${E.g(k)}`, steps: [
      { say: `Start at ${Y(k)}. Each multiple of ${k} is ${O(k)} more.`, run: S => { clean0(X, S); fit(S); S.sh[k] = C.y; }, anim: chipsIn([k]) },
      { say: `Count in ${k}s: ${ms ? M.join(', ') : read(M)}.`, run: S => { M.forEach(v => { S.sh[v] = C.m; }); no.forEach(v => { S.sh[v] = C.x; }); }, anim: chipsIn(M) },
      ms ? { say: `The count has ${A(ms)}. It is the number that is missed.` + E.end(`Every jump must be ${k}. ${ms - k} and ${k} more is ${ms}.`, `${E.b(ms - k)}, ${E.b(ms)}, ${E.b(ms + k)}: say them all.`), run: S => { S.sh[ms] = C.a; }, anim: chipsIn([ms]) } : { say: (yes.length > 12 ? `The multiples of ${k} are ${A(read(yes))}.` : `Multiples of ${k}: ${sorted(yes).map(x => w ? x : A(x)).join(w ? ', ' : ' ')}.`) + (no.length ? `<br>Not in the count: ${sorted(no).map(x => w ? A(x) : x).join(w ? ' ' : ', ')}.` : '') + (Q.whole && [2, 5, 10].includes(k) ? ` They end in ${k === 2 ? '0, 2, 4, 6 or 8' : k === 5 ? '0 or 5' : '0'}.` : '') + E.end(`${last(sorted(yes))} is ${last(sorted(yes)) / k} groups of ${k}.`, `Count in ${E.b(k)}s: ${mults(k, 3 * k).map(x => E.b(x)).join(', ')}.`), run: S => { (w ? no : yes).forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(sorted(w ? no : yes)) }] };
  }
  function stretchH(X, k, a, b) {
    const M = mults(k, b - 1).filter(v => v > a); if (!M.length || M.length > 25 || !X.on(a) || !X.on(b)) return null; const fit = X.crop([a, b]);
    return { kind: 'multiples', eq: () => `${op('Multiples of')}${E.g(k)}${op(`between ${a} and ${b}`)}`, steps: [
      { say: `Find ${Y(a)} and ${Y(b)}. Look between them.`, run: S => { clean0(X, S); fit(S); S.sh[a] = S.sh[b] = C.y; }, anim: chipsIn([a, b]) },
      { say: `Count in ${k}s: ${read(M)}.`, run: S => { M.forEach(v => { S.sh[v] = C.m; }); }, anim: chipsIn(M) },
      { say: `Any of these ${M.length} numbers is right: ${M.slice(0, 3).map(x => A(x)).join(' ')} …` + E.end(k === 2 ? 'Multiples of 2 are even.' : `Each one is in the ${k}s.`, `Count in ${E.b(k)}s: ${M.slice(0, 3).map(x => E.b(x)).join(', ')}.`), run: S => { M.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(M) }] };
  }
  // smallest to greatest; 41 ? 19
  function orderH(X) {
    const { P, t, on } = X; let m;
    if (/smallest to greatest|least to greatest/i.test(t) && !/cards|always/i.test(t)) { const w = /greatest[:.] ?((?:\d+(?:, )?)+)/i.exec(t), L = sorted(uniq(w ? numsOf(w[1]) : P.lead)); if (L.length < 3 || L.length > 6 || !L.every(on) || P.lead.length > 2 && P.at && P.lead.join() !== L.join()) return null; const fit = X.crop(L);
      return { kind: 'order', eq: done => `${op('In order:')}${E.a(L.join(', '), done)}`, steps: [
        { say: `Find each number: ${L.map(x => Y(x)).join(' ')}.`, run: S => { clean0(X, S); fit(S); L.forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn(L) },
        { say: Math.floor(L[0] / 10) === Math.floor(last(L) / 10) ? `The tens are the same. Look at the ones: ${L.map(v => O(v % 10)).join(' ')}.` : `Look at the tens. A lower row has more tens: ${L.map(v => `${v} has ${O(Math.floor(v / 10))}`).join(', ')}.`, run: () => { }, anim: chipsIn(L) },
        { say: `${Math.floor(L[0] / 10) === Math.floor(last(L) / 10) ? 'Read along the row' : 'Read down the chart'}: ${L.map(x => A(x)).join(' ')}.` + E.end('Numbers get bigger as you read along the chart.', `${E.b(L[0])} is the smallest. ${E.b(last(L))} is the greatest.`), run: S => { L.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(L) }] }; }
    if ((m = /^(?:★ ?)*(\d\d) (?:\? )?(\d\d) (?:= )?[<>]/.exec(t) || /^(?:★ ?)*write <, > or =\.? (\d\d) (?:[?_]+ )?(\d\d)\b(?! \d)/i.exec(t))) { const [a, b] = [+m[1], +m[2]], hi = Math.max(a, b), lo = Math.min(a, b); if (a === b) return null; const T = x => Math.floor(x / 10), sg = a > b ? '&gt;' : '&lt;';
      return { kind: 'order', eq: done => `${E.g(a)}${E.a(a > b ? '>' : '<', done)}${E.g(b)}`, steps: [
        { say: `Find ${Y(a)} and ${Y(b)}.`, run: S => { clean0(X, S); X.crop([a, b])(S); S.sh[a] = S.sh[b] = C.y; }, anim: chipsIn([a, b]) },
        { say: T(a) === T(b) ? `Same tens. Look at the ones: ${O(a % 10)} and ${O(b % 10)}.` : `Look at the tens: ${O(T(a))} and ${O(T(b))}.`, run: () => { }, anim: chipsIn([lo, hi]) },
        { say: `${hi} comes later, so it is more.<br>So ${a} ${A(sg)} ${b}.` + E.end('Numbers get bigger as you go on.', `${E.b(a)} is ${a > b ? 'more' : 'less'} than ${E.b(b)}.`), run: S => { S.sh[hi] = C.a; }, anim: chipsIn([hi]) }] }; }
    return null;
  }
  // prime or not; the primes in a list
  function primeH(X) {
    const { P, t, on } = X; let m;
    if ((m = /\bis (\d+) prime|\b(\d+) is prime because/i.exec(t))) { const n = +(m[1] || m[2]), k = range(2, n - 1).find(x => n % x === 0); if (!k || !on(n)) return null; const p = isMult(Object.assign({}, X, { P: Object.assign({}, P, { at: '' }) }), n, k); if (!p) return null; const z = last(p.steps); z.say = `We land on ${n}, so ${n} = ${k} × ${A(n / k)}. ${n} is ${A('not prime')}.` + E.end(`${k} is a factor, so it has more than 2 factors.`, `${E.b(n)} is in the ${E.b(k)}s. Not prime.`); p.eq = done => `${op('Is')}${E.g(n)}${op('prime?')}${E.a('No', done)}`; return p; }
    if (!/prime|2 factors|two factors/i.test(t) || /composite|always|true/i.test(t) && !/not prime/i.test(t)) return null; const an = sorted(uniq(P.lead.concat(P.ans, P.lead.length || P.ans.length ? [] : [+(/(\d+)$/.exec(t) || [0, 0])[1]]).filter(v => on(v) && isPrime(v) && v > 2))); if (!an.length || an.length > 12) return null;
    let from = 0, to = 0; if ((m = /between (\d+) and (\d+)/i.exec(t))) { from = +m[1]; to = +m[2]; } else { const S = [].concat(...runsOf(t).map(r => splits(r, v => on(v)).filter(L => an.every(a => L.includes(a)) && L.every((v, i) => !i || v > L[i - 1])))); if (S.length) { from = S[S.length - 1][0]; const l = S.sort((a, b) => a.length - b.length)[0]; from = l[0]; to = last(l); } } if (!to || !an.every(v => v >= from && v <= to)) return null;
    const run = !m && runsOf(t).map(r => splits(r, v => on(v)).filter(L => an.every(a => L.includes(a)) && L.every((v, i) => !i || v > L[i - 1])))[0], C0 = m ? range(from, to) : run && run.length ? run.sort((a, b) => a.length - b.length)[0] : null; if (!C0 || C0.length > 25) return null; const pr = C0.filter(isPrime); if (!an.every(v => pr.includes(v)) || pr.length !== an.length) return null; const no = C0.filter(v => !isPrime(v)), e2 = no.filter(v => v % 2 === 0), o2 = no.filter(v => v % 2), fit = X.crop(C0), why = o2.map(v => { const k = range(2, v).find(x => v % x === 0); return `${v} = ${k} × ${v / k}`; });
    const steps = [{ say: `Look at ${C0.length > 7 ? `${C0[0]} to ${last(C0)}` : list(C0)}.`, run: S => { clean0(X, S); fit(S); C0.forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn(C0) }];
    if (e2.length) steps.push({ say: `Cross off the even numbers: ${read(e2)}. They have 2 as a factor.`, run: S => { e2.forEach(v => { S.sh[v] = C.x; }); }, anim: chipsIn(e2) }); if (o2.length) steps.push({ say: `Cross off the ${e2.length ? 'others' : 'numbers'} with a factor: ${why.join(', ')}.`, run: S => { o2.forEach(v => { S.sh[v] = C.x; }); }, anim: chipsIn(o2) });
    steps.push({ say: `Left: ${an.map(x => A(x)).join(' ')}. ${an.length > 1 ? 'They are' : 'It is'} prime.` + E.end('A prime number has exactly 2 factors: 1 and itself.', `Prime: exactly ${E.b(2)} factors.`), run: S => { an.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(an) });
    return { kind: 'primes', eq: () => op('Prime numbers'), steps };
  }
  // one of the numbers, or the ones digit alone: odd or even
  function parityH(X) {
    const m = /ends in (\d)\. is it odd or even|\?(\d) odd even|is (\d+) odd or even/i.exec(X.t); if (!m) return null; const n = +(m[1] || m[2] || m[3]), d = n % 10, ev = d % 2 === 0, w = ev ? 'even' : 'odd', o = /\b(odd|even)\b(?! (?:or )?(?:odd|even))/i.exec(X.P.at || X.t.slice(X.t.search(/odd even/i) + 8)); if (o && o[1].toLowerCase() !== w) return null; const L = range(X.lo, Math.min(X.hi, 100)).filter(v => v % 10 === d);
    return { kind: 'oddeven', eq: done => `${op('Ends in')}${E.g(d)}${op(':')}${E.a(w, done)}`, steps: [
      { say: `The ones digit is ${Y(d)}. Find the numbers that end in ${d}: they are in one column.`, run: S => { clean0(X, S); L.forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn(L) },
      { say: `${read(L)}: all of them are ${A(w)}.` + E.end(`${up1(w)} numbers end in ${ev ? '0, 2, 4, 6 or 8' : '1, 3, 5, 7 or 9'}.`, `It ends in ${E.b(d)}. It is ${w}.`), run: S => { L.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(L) }] };
  }
  // 4 more than 12; start at 89, count on 7; add 10
  function moreH(X) {
    const { P, t } = X, F = (a, b) => { const r = a + b; if (!okAns(P, r) || !X.on(r)) return null; const p = addSub(X, { a, b: Math.abs(b), op: b > 0 ? '+' : '-', r, miss: 'r', v: r }); return p; }; let m;
    if ((m = /\b(\d+) (more|less) than (\d+)/i.exec(t))) return F(+m[3], (/more/i.test(m[2]) ? 1 : -1) * m[1]); if ((m = /start at (\d+)\. count (on|back) (\d+)\b(?!s)/i.exec(t))) return F(+m[1], (/on/i.test(m[2]) ? 1 : -1) * m[3]);
    if ((m = /^add (\d+)\. (\d+)$/i.exec(P.at))) return F(m[2] - m[1], +m[1]); if ((m = /counts?: .*?(\d+), (\d+), (\d+)\.? write the number after (\d+)/i.exec(t.replace(/[“”"]/g, '')))) return K.moreLess(X, +m[4], 1, 'after'); return null;
  }
  // which split of 54 works for ÷ 3: both parts have to be in the 3s
  function splitH(X) {
    const q = /split (\d+) into (\d+) and (\d+) to divide by (\d+)/i.exec(X.t), m = q || /(?:(?:partition|break (?:it |them )?apart)|find) .*?(\d+) ÷ (\d+)|(?:partition|break (?:it |them )?apart) (\d+) for ÷ (\d+)/i.exec(X.t), w = q ? [0, q[2], q[3]] : /(\d+) and (\d+)/.exec(X.P.at || ''); if (!m || !w) return null; const T = q ? +q[1] : +(m[1] || m[3]), k = q ? +q[4] : +(m[2] || m[4]), a = +w[1], b = +w[2]; if (a + b !== T || a % k || b % k || !X.on(a)) return null; const M = mults(k, Math.max(a, b)), fit = X.crop([1, a]);
    return { kind: 'is', eq: done => `${E.g(T)}${EQL}${E.a(`${a} + ${b}`, done)}`, steps: [
      { say: `Both parts must be in the ${Y(k)}s. Count in ${k}s: ${read(M)}.`, run: S => { clean0(X, S); fit(S); M.forEach(v => { S.sh[v] = C.m; }); }, anim: chipsIn(M) },
      { say: `${A(a)} is in the count: ${a} ÷ ${k} = ${a / k}. ${A(b)} is in the count: ${b} ÷ ${k} = ${b / k}.`, run: S => { S.sh[a] = S.sh[b] = C.a; }, anim: chipsIn([b, a]) },
      { say: `${a} + ${b} = ${T}, and both share by ${k}. So ${A(`${a} and ${b}`)} work.` + E.end(`${a / k} + ${b / k} = ${T / k}, so ${T} ÷ ${k} = ${T / k}.`, `Both parts are in the ${E.b(k)}s.`), run: () => { }, anim: chipsIn([b, a]) }] };
  }
  // the squares the set-up hides are the missing numbers of a track or a line (20, 40, 60, 80 in 10s)
  function hiddenH(X0) {
    // 70, 90, 110: past 100 it is the 120 chart
    const far = numsOf(X0.P.at || '').some(v => v > 100 && v <= 120) && X0.S0.start === 1 && X0.S0.rows < 12, X = far ? K.ctxH(Object.assign({}, X0.S0, { rows: 12 }), { text: X0.P.t, answer: X0.P.at, ans: X0.P.ans }) : X0;
    const { P, t, on, S0 } = X; if (/arrow|paint|estimate/i.test(t) || !/line|track|missing|complete|fill/i.test(t)) return null; const mult = S0.mult || 0, w = /each: ((?:\d+, )*\d+)/.exec(P.at), said = w ? numsOf(w[1]) : numsOf(P.at || '');
    if (said.some(v => v && !on(v)) || /tracks/i.test(t)) return null;
    let L = sorted((S0.hid || []).filter(on)); if (L.length && P.at && !L.every(v => said.includes(v))) L = [];
    if (P.lead.length > L.length && L.length && L.every(v => P.lead.includes(v))) L = sorted(P.lead); // the set-up can stop at 100
    if (!L.length && w) L = said; else if (!L.length && P.lead.length > 1) L = P.lead.filter(on); if (!L.length || L.length > 10 || !L.every(on)) return null;
    const cnt = /count (?:back )?in (\d+)s/i.exec(t), back = /count back/i.test(t), gap = L.length > 1 ? Math.min(...L.slice(1).map((v, i) => v - L[i])) : 0, k = cnt ? +cnt[1] : mult > 1 ? mult : L.every(v => v % 10 === 0) ? 10 : gap > 1 && /each interval|column/i.test(t) ? gap : 1; if (gap < 0 || (cnt || mult > 1) && !L.every(v => v % k === 0) || L.length > 2 && L.some((v, i) => i && (v - L[i - 1]) % k)) return null;
    if (back) L = L.slice().reverse(); const pl = K.seqPlan(X, { d: back ? -k : k, L, from: L.map(v => back ? v + k : v - k) });
    if (pl && far) { const r0 = pl.steps[0].run; pl.steps[0].run = S => { S.rows = 12; r0(S); }; } return pl;
  }
  // before or after the middle of a 0 to 100 line: is it less or more than 50?
  function middleH(X) {
    const { t, P } = X, m = /(\d+) is to the (left|right) of (?:the midpoint|50)/i.exec(t) || /is (\d+) before or after the middle/i.exec(t); if (!m || !X.on(+m[1]) || +m[1] === 50) return null; const n = +m[1], less = n < 50, yes = m[2] ? (m[2].toLowerCase() === 'left') === less : null, an = m[2] ? (yes ? 'Yes' : 'No') : less ? 'Before' : 'After'; if (P.at && !new RegExp('^' + an, 'i').test(P.at)) return null;
    return { kind: 'bigger', eq: done => `${E.g(n)}${op('and')}${E.g(50)}${op(':')}${E.a(an, done)}`, steps: [
      { say: `The middle of 0 to 100 is ${Y(50)}. Find ${Y(n)} and ${Y(50)}.`, run: S => { clean0(X, S); X.crop([n, 50])(S); S.sh[n] = S.sh[50] = C.y; }, anim: chipsIn([50, n]) },
      { say: `${n} comes ${less ? 'before' : 'after'} 50, so ${n} is ${less ? 'less' : 'more'} than 50.`, run: S => { S.sh[n] = C.o; }, anim: chipsIn([n]) },
      { say: `On a line, ${less ? 'less is to the left' : 'more is to the right'}. ${A(an)}${m[2] ? '.' : ` the middle.`}` + E.end('Numbers get bigger as you go on.', `${E.b(n)} is ${less ? 'less' : 'more'} than ${E.b(50)}.`), run: S => { S.sh[n] = C.a; }, anim: chipsIn([n]) }] };
  }
  /* The same question in plain words: a slide can say it in many ways ("Count the straws." with 61 on the set-up). Each rule gives
     [text, answer] and the plans above read that; it is used only when nothing above fits, and the numbers still have to agree. */
  // [slide words, the same question, its answer, one more line]: the slide runs its numbers together, so the plain question is written out
  const isP = n => [`Is ${n} prime?`, 'Yes'], cf = (a, b, note) => [`Find the common factors of ${a} and ${b}.`, range(1, Math.min(a, b)).filter(v => a % v === 0 && b % v === 0).join(', '), note], fp = n => [`Find all the factor pairs of ${n}.`, pairStr(n).map(x => x.join(' × ')).join(', ')], isM = (n, k, note) => [`Is ${n} a multiple of ${k}?`, n % k ? 'No' : 'Yes', note], x2 = (a, b, note) => [`${a} × ${b} =`, '' + a * b, note], cir = (k, L, note) => [`Circle the multiples of ${k}: ${L.join(', ')}`, L.filter(v => v % k === 0).join(', '), note];
  const BOTH = [
    [/divisible by 9\? 6\+3=5\+7=/i, () => isM(63, 9, `6 + 3 = 9, so 63 fits. 5 + 7 = 12, so 57 does not.`)],
    [/half even\? check 92 and 74/i, () => isM(92, 4, `Half of 92 is 46, even. Half of 74 is 37, not even.`)],
    [/÷ 12\?\s?3693/, () => isM(36, 12, `36 is in the 3s, the 4s and the 12s. 93 is only in the 3s.`)],
    [/÷ 12\?\s?84156448/, () => isM(84, 12, `84 and 156 are in the 3s, the 4s and the 12s. 448 is only in the 4s.`)],
    [/divisible by 2\.\s?4673108251990/i, () => isM(46, 2, `46, 108 and 990 end in 6, 8 and 0. They all fit.`)],
    [/divisible by 6\.\s?7894111126/i, () => isM(78, 6, `78 and 126 are even, and in the 3s. They both fit.`)],
    [/every number ending in 4 is divisible by 4/i, () => isM(14, 4, `14 ends in 4, so the claim is ${A('False')}.`)],
    [/all prime numbers are odd/i, () => [`Write the prime numbers to 20.`, range(2, 20).filter(isPrime).join(', '), `2 is prime and even, so it is ${A('False')}.`]],
    [/circle the prime number\.\s?9151721/i, () => ['Which of these numbers are prime? Circle the prime number: 9, 15, 17, 21', '17']],
    [/between 20 and 25\. it has only two factors/i, () => isP(23)],
    [/two prime numbers add to 30/i, () => [`Write the prime numbers to 30.`, range(2, 30).filter(isPrime).join(', '), `Pairs that make 30: ${A('7 + 23')} ${A('11 + 19')} ${A('13 + 17')}.`]],
    [/greatest common factor of (\d+) and (\d+)/i, m => cf(+m[1], +m[2], `The greatest is ${A(gcd(+m[1], +m[2]))}.`)],
    [/not a common factor of 20 and 60/i, () => cf(20, 60, `${A(6)} is not in the list.`)],
    [/only one common factor\? circle them\. 9 and 10/i, () => cf(9, 10, `9 and 10 share only 1. So do 7 and 11.`)],
    [/is 1 a common factor of every pair/i, () => cf(9, 10, `${A('Yes')}. 1 × any number is that number.`)],
    [/simplest form\.\s?912/i, () => cf(9, 12, `9 ÷ 3 = 3 and 12 ÷ 3 = 4, so 9/12 = ${A('3/4')}.`)],
    [/^2\/5 = 20|7\/20 \+ 2\/5/, m => x2(4, 5, /7\/20/.test(m.input) ? `Both parts × 4: 2/5 = 8/20. 7/20 + 8/20 = ${A('15/20')}.` : `Both parts × 4: 2/5 = ${A('8/20')}.`)],
    [/then compare\.\s?25=1525715/i, () => x2(3, 5, `Both parts × 3: 2/5 = 6/15. 6/15 is ${A('less than')} 7/15.`)],
    [/^× 10 = 230|missing numbers\.\s?× 10 = 230/i, () => x2(23, 10, `10 × ${A(58)} = 580 works the same way.`)],
    [/ 24 × 10 = 24 tens/, () => x2(24, 10)],
    [/42 × 10 = 10 × 35/, () => x2(42, 10)],
    [/= 11 × 5 35 = × 5/, () => x2(11, 5)],
    [/use 12 × 3 = 36 to work these out/i, () => x2(13, 3, `13 rows is 1 more 3 than 12 rows: 36 + 3 = 39.`)],
    [/6 column is double the 3 column/i, () => [`4 × 3 = 4 × 6 =`, '12, 24', `24 is double 12.`]],
    [/match each calculation to its answer\. 8 × 403,200/i, () => x2(8, 40, `The others work the same way: 4 × 8 = 32, so 4 × 800 = 3,200.`)],
    [/35 is in the 10 times-table/i, () => isM(35, 10, `The first two facts are True. This one is ${A('False')}.`)],
    [/circle the factors of 30\.\s?51525330421260/i, () => fp(30)], [/complete the factor pairs of 12/i, () => fp(12)],
    [/common factors of the two numbers are 1, 3, 5 and 15/i, () => [`Circle the multiples of 15: 26, 30, 35, 45`, '30, 45', `30 is Wafa's. Tamim's number is ${A(45)}.`]],
    [/multiples of 11\.\s?a\) 22b\) 45c\) 88d\) 121/i, () => cir(11, [22, 45, 88], `121 is 11 more than 110, so it fits too.`)],
    [/look at the 10 column\. write the last digit|a multiple of 10 has a in the ones place/i, () => cir(10, range(1, 10).map(v => v * 10), `The ones digit is always 0.`)],
    [/look down the 5 column/i, () => cir(5, range(1, 10).map(v => v * 5), `The numbers go up by 5. They end in 5 or 0.`)],
    [/product in the 5 column is even/i, () => cir(5, range(1, 10).map(v => v * 5), `They end in 5 or 0. The even ones end in ${A(0)}.`)],
    [/missing numbers in the 9 column/i, () => cir(9, range(1, 10).map(v => v * 9), `The ones digit goes down by 1 each time.`)],
    [/missing numbers in the 4 column/i, () => cir(4, range(1, 10).map(v => v * 4))],
    [/5 groups of 10 and 3 more is 53/i, () => [`5 tens and 3 ones. How many?`, '53', `The first one is ${A('True')}. 8 groups of 10 is 80, so the next is ${A('False')}.`]],
    [/2s: 246910/, () => cir(2, [2, 4, 6, 9, 10], `${A(9)} does not belong in the 2s. In the 5s, it is ${A(26)}.`)],
    [/multiples of 2 ?multiples of 9$/i, () => [`Find the common multiples of 2 and 9 to 45.`, '18, 36', `These two go in the middle.`]],
    [/multiples of 4 ?multiples of 7/i, () => [`Find the common multiples of 4 and 7 to 60.`, '28, 56', `These two go in the middle.`]],
    [/multiples of 5 ?multiples of 4$/i, () => [`Find the common multiples of 4 and 5 to 60.`, '20, 40, 60', `These go in the middle.`]],
  ];
  // these go before every other plan: read word by word, the slide's boxes would give another count
  const FIRST = [
    [/2s: 246910/, BOTH.find(x => x[0].test('2s: 246910'))[1]],
    [/find the missing numbers\.\s?48453933/i, () => ['Find the missing numbers.48453933Rule: subtract 3. 42 and 36', '']],
    [/plus pattern\. complete the table\. step12345squares5913/i, () => ['Extend growing shape patterns Use the plus pattern. Complete the table. Step12345Squares5913', '17, 21']],
    [/which number is wrong\? 222528303437/i, (m, P) => ['Rami counts in 3s. Which number is wrong? 222528303437 It should be .', P.at]],
    [/fill in the tracks\. 5s 303540 ?10s 304050/i, () => ['Count in 5s and in 10s. Fill in the tracks. 5s30354010s304050', '5s: 45, 50, 55, 60, 65 · 10s: 60, 70, 80, 90, 100']],
    [/factors of 7 and of 8\. prime or/i, () => ['Find all the factors of 7 and of 8. Prime or composite?', '7: 1, 7 (prime). 8: 1, 2, 4, 8 (composite).']],
    [/under the line\. to1510\+/i, () => ['15 + 10 =', '25', `The same way, 72 − 10 = ${A(62)}: 1 row up.`]],
    [/complete the tracks\. circle the numbers in both tracks\. 51015/i, () => ['Which numbers are in both counts? Count in 5s from 5 to 30. Count in 10s from 10 to 60.', '10, 20, 30']],
    [/is 1 prime\? is 2 prime/i, () => ['Is 2 prime?', 'Yes', `1 has only 1 factor, so 1 is not prime.`]],
    [/here is an array\. write 4 facts/i, (m, P) => { const f = /(\d+) × (\d+) = \d+/.exec(P.at); return f && [`Here is an array: ${f[1]} rows of ${f[2]}. Write a × fact and a ÷ fact. × = ÷ =`, '', '', { hit: null }]; }],
    [/for the arrays\. (\d) × (\d)[\d ×]* \1 × \2 = × (\d) =/i, m => [`Work out ${m[1]} × ${m[2]} × ${m[3]}.`, `${m[1]} × ${m[2]} × ${m[3]} = ${m[1] * m[2] * m[3]}`]],
  ];
  BOTH.push(
    [/count the fingers in 5s/i, () => ['Count in 5s Count the fingers in 5s. 5', '10, 15']],
    [/count the (?:cubes|counters|apples|stars) in (\d+)s/i, (m, P) => { const L = numsOf(P.at); return L.length > 1 && L.every((v, i) => !i || v - L[i - 1] === +m[1]) ? [`Count in ${m[1]}s: ${range(1, Math.min(3, L[0] / m[1])).map(v => v * m[1]).join(', ')}`, L.join(', '), '', { hid: [] }] : null; }],
    [/number5s only10s onlyboth358065/i, () => ['The 5 and 10 times-tables Check off the right box for each number. Number5s only10s onlyBoth358065', '35: 5s only · 80: both · 65: 5s only. No number is in the 10s only.']],
    [/35, 60, 82, 100, 45, 17 5s, not 10s/i, () => ['★Sort the numbers: 35, 60, 82, 100, 45, 175s, not 10s5s and 10sneither35, 45 · 60, 100 · 82, 17', '']],
    [/not complements to 100\? circle them\. 86 \+ 16/i, () => ['47 + 43 =', '90', `90 is not 100, so 47 + 43 is not a pair. 86 + 16 and 55 + 55 go past 100.`]],
    [/dalal misses one number/i, () => ['Count in 3s Dalal colors the numbers in the 3s count. Dalal misses one number. Which number does Dalal miss? 123456789101112131415161718192021222324252627282930 Dalal misses .', '18']],
    [/^41 19$/, () => ['41 19 >', '']],
    [/facts that equal 96\./i, () => x2(8, 12, `12 × 8 is 96 too. 9 × 12 = 108 and 10 × 12 = 120.`)],
    [/which fact is double 6 × 3/i, () => [`6 × 3 = 6 × 6 =`, '18, 36', `36 is double 18.`]],
    [/÷ 7 = 10 ÷ 9 = 5/, () => x2(10, 7, `So ${A(70)} ÷ 7 = 10. The same way, 5 × 9 = 45 and ${A(45)} ÷ 9 = 5.`)],
    [/most factor pairs: 14, 16 or 21/i, () => fp(16).concat(`${A(16)} has the most: 3 pairs. 14 and 21 have 2 pairs.`)],
    [/(?:partition|break (?:it |them )?apart) 64 for ÷ 4\./i, () => ['64 ÷ 4 =', '16', `40 and 24 work: 10 + 6 = 16. So do 32 and 32: 8 + 8 = 16.`]],
    [/volume of 12 cm³\. ?abc/i, () => ['Work out 3 × 2 × 2.', '3 × 2 × 2 = 12', `That is shape ${A('A')}.`]],
    [/find the volume\. × = c/i, (m, P) => { const f = /(\d+) × (\d+) = \d+/.exec(P.at); return f && x2(+f[1], +f[2]); }]);
  // slides space their numbers in different ways ("9 15 17" or "91517"), so the words are matched with no spaces at all
  const tight = x => x.replace(/\s/g, ''), tightRe = re => new RegExp(re.source.replace(/(?: |\\s)\??/g, ''), re.flags);
  [BOTH, FIRST].forEach(L => L.forEach(x => { x[0] = tightRe(x[0]); }));
  const pickOf = (L, P) => { const t = tight(P.t).replace(/^★+/, ''); for (const [re, f] of L) { const m = re.exec(t); if (m) return f(m, P) || null; } return null; };
  const wordy = P => pickOf(BOTH, P);
  function sameH(X) {
    const { P, t, S0 } = X, w = wordy(P); if (w) return w; const at = P.at, sh = Object.keys(S0.sh || {}).map(Number), one = sh.length === 1 ? sh[0] : 0; let m;
    if ((m = /(\d+) is a factor \/ multiple of (\d+)/i.exec(t))) return [`Is ${m[1]} a multiple of ${m[2]}?`, 'Yes'];
    if ((m = /(\d+) bundles of 10|(\d+) groups of 10 is 100/i.exec(t + ' ' + at)) && +(m[1] || m[2]) === 10) return ['There are 10 bundles. Each bundle has 10 straws. How many straws in all? Count in 10s.', '100'];
    if (one > 10 && one < 100 && /count the (?:straws|stars)|how many (?:cubes|tens)|groups of 10 and|there are \d+ straws|= tens ones|tens and ones/i.test(t) && !/true false/i.test(t) && (!at || K.has(at, one))) return [`${Math.floor(one / 10)} tens and ${one % 10} ones. How many?`, '' + one];
    if ((m = /circle the number that is less\. (\d+), (\d+), (\d+)/i.exec(t.replace(/[a-c]\) ?(\d\d)/g, '$1, ').replace(/, +/g, ', '))) || (m = /order|cards/i.test(t) && /smallest to greatest/i.test(t) && /(\d\d), (\d\d), (\d\d)/.exec(at))) { const L = sorted(m.slice(1, 4).map(Number)); return [`Write the numbers from smallest to greatest. ${L.join(', ')}`, L.join(', ')]; }
    if ((m = /has QR (\d+)\. he saves QR \1 more each week\. will he have exactly QR (\d+)/i.exec(t))) return [`Is ${m[2]} a multiple of ${m[1]}?`, m[2] % m[1] ? 'No' : 'Yes'];
    if (/between 30 and 40\. it has exactly 2 factors/i.test(t)) return primesTo(40, 30); if (/write 5 prime numbers/i.test(t)) return primesTo(30); if (/cross out the numbers that are not prime\. 3132/i.test(t)) return primesTo(50, 31);
    if ((m = /not a multiple of (\d+)\. (\d+)$/i.exec(t.replace(/(\d) (?=\d)/g, '$1'))) && m[2] === '856616' || /notamultipleof8\.856616/i.test(tight(t))) return ['Circle the multiples of 8: 6, 8, 16, 56', '8, 16, 56'];
    if (/you might miss some/i.test(t) && (m = /(\d+) × (\d+) = \d+/.exec(t))) return [`Find the common multiples of ${m[1]} and ${m[2]} to 40.`, '12, 24, 36'];
    if ((m = /(?:partition|break (?:it |them )?apart) \d+ into (\d+) and (\d+) to divide by (\d+)/i.exec(t))) return [`Split ${+m[1] + +m[2]} into ${m[1]} and ${m[2]} to divide by ${m[3]}.`, `${m[1]} and ${m[2]}`];
    if (/interval/i.test(t) === false && (m = /multiples of (\d+)|numbers in the (\d+) times-table/i.exec(t)) && /circle/i.test(t)) { const k = +(m[1] || m[2]), L = uniq((P.lead.length ? P.lead : numsOf(at.split(/they|\(/i)[0])).filter(v => v % k === 0 && X.on(v))); const all = uniq((P.lead.length ? P.lead : numsOf(at.split(/they|\(/i)[0])).filter(v => v % k === 0)), far = all.filter(v => !X.on(v)); if (L.length && (!far.length || k === 10 || k === 5)) return [`Circle the multiples of ${k}: ${L.join(', ')}`, L.join(', '), far.length ? `${far.map(v => A(v)).join(' ')} ${far.length > 1 ? 'are' : 'is'} past the chart. The ones digit is ${k === 10 ? '0' : '0 or 5'}, so ${far.length > 1 ? 'they fit' : 'it fits'}.` : '']; }
    return null;
  }
  const primesTo = (n, a) => { const L = range(2, n).filter(isPrime); return [`Write the prime numbers to ${n}.`, L.join(', '), a ? `From ${a} to ${n}: ${L.filter(v => v >= a).map(v => A(v)).join(' ')}.` : '']; };
  function sameT(P) {
    const t = P.t, at = P.at, w = wordy(P); let m; if (w) return w;
    if ((m = /(\d+) is a factor \/ multiple of (\d+)/i.exec(t))) return [`Is ${m[1]} a multiple of ${m[2]}?`, 'Yes'];
    if ((m = /find (\d+) × (\d+)\.\s?\d/i.exec(t)) && t.includes(fm(m[1] * m[2]))) return [`${m[1]} × ${m[2]} =`, '' + m[1] * m[2]];
    if ((m = /not more than (\d+): (\d+) × (\d+) = (\d+) or/i.exec(t))) return [`${m[2]} × ${m[3]} =`, m[4], `${m[4]} is not more than ${m[1]}, so it fits.`];
    if ((m = /use the cards (\d+), (\d+) and (\d+)/i.exec(t))) return [`Work out ${m[1]} × ${m[2]} × ${m[3]}.`, `${m[1]} × ${m[2]} × ${m[3]} = ${m[1] * m[2] * m[3]}`];
    if ((m = /^(\d+) = (\d+) ×(?: \d+)?$/.exec(t)) && m[1] % m[2] === 0) return [`${m[2]} × ? = ${m[1]}`, '' + m[1] / m[2]];
    if ((m = /i know (\d+) × (\d+) = (\d+)\. write 4 more facts/i.exec(t))) return [`Here is an array: ${m[1]} rows of ${m[2]}. Write a × fact and a ÷ fact. × = ÷ =`, '', '', { hit: null }];
    if ((m = /(\d+) children stand in equal rows\. find 3 different ways/i.exec(t)) || (m = /has the most factor pairs: .*?write the number\.\s?(\d+)/i.exec(t))) { const n = +m[1]; return [`Find all the factor pairs of ${n}.`, pairStr(n).map(p => p.join(' × ')).join(', '), /most factor pairs/i.test(t) ? `${n} has the most: ${A(pairStr(n).length)} pairs.` : '']; }
    if (/you might miss some/i.test(t) && (m = /(\d+) × (\d+) = \d+/.exec(t))) return [`Find the common multiples of ${m[1]} and ${m[2]} to 40.`, '12, 24, 36'];
    if (/not a multiple of 8\.856616/i.test(tight(t).replace(/notamultipleof8/i, 'not a multiple of 8'))) return ['Circle the multiples of 8: 6, 8, 16, 56', '8, 16, 56'];
    if (/circlethemultiplesof5\.12254053/i.test(tight(t))) return ['Circle the multiples of 5: 12, 25, 40, 53', '25, 40'];
    return null;
  }
  // two counts of one jump each: 10 more than 27 and 10 less than 27
  function bothWaysH(X) {
    let m = /has QR (\d+)\. .*?QR 10 more .*?QR 10 less/i.exec(X.t); if (m) return two2(X, [[[+m[1] + 10], 10], [[m[1] - 10], -10]], 10);
    m = /count in 10s from (\d+), forwards? and backwards?/i.exec(X.t); if (m) { const n = +m[1]; return two2(X, [[[n + 10, n + 20, n + 30], 10], [[n - 10, n - 20, n - 30], -10]], 10); } return null;
  }
  const again = (q, S0, f) => { if (!q) return null; const pl = f(Object.assign({}, S0, q[3]), { text: q[0], answer: q[1], ans: numsOf(q[1]), gives: [] }); if (pl && q[2]) last(pl.steps).say = last(pl.steps).say.replace('<span class="dm-whyl">', '<br>' + q[2].replace(/\$/g, '$$$$') + '$&'); return pl; };
  const lead1 = (f, S0, P0) => P0.again ? null : again(pickOf(FIRST, prob(P0)), S0, (s, q) => f(s, Object.assign(q, { again: 1 })));
  const TF = API.times, HF = API.hundred; API.times = (S0, P0) => lead1(TF, S0, P0) || TF(S0, P0); API.hundred = (S0, P0) => lead1(HF, S0, P0) || HF(S0, P0);
  const T0 = API.more.times; API.more.times = (S0, P0) => T0(S0, P0) || (P0.again ? null : again(sameT(prob(P0)), S0, (s, q) => API.times(s, Object.assign(q, { again: 1 }))));
  API.more.hundred = (S0, P0) => { const X = K.ctxH(S0, P0); for (const f of [claimsH, to100, subsetH, ruleH, besideH, sayH, wrongH, aheadH, commonH, splitH, moreH, countsH, countH, multiplesH, orderH, primeH, parityH, fillH, bothWaysH, middleH, hiddenH]) { const p = f(X); if (p) return p; }
    return P0.again ? null : again(sameH(X), S0, (s, q) => API.hundred(s, Object.assign(q, { again: 1 }))); };
})();
