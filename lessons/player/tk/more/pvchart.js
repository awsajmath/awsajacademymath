/* Show me steps for the place value chart, for problems that had none (see tk/showmore.js). First the plans (a told plan: the rows of the
   chart step by step, drawn by toldPlan in tk/pvchart.js), then the rules that read a problem and pick one. */
(function () {
  'use strict';
  const { D, NB, NA, FR, re, all, rnd, near, isI, num, nums, fn, times, list, pl, UD, ud, hit, part, parts, pic } = window.AwsajShowMore.kit;
  const ONE = { 6: 'million', 5: 'hundred thousand', 4: 'ten thousand', 3: 'thousand', 2: 'hundred', 1: 'ten', 0: 'one', '-1': 'tenth', '-2': 'hundredth', '-3': 'thousandth' };
  const many = p => ONE[p] + 's', nm = (p, n) => `${fn(n)} ${n === 1 ? ONE[p] : many(p)}`, u = p => rnd(Math.pow(10, p));
  const N = '(' + D + ')', PW = '(hundred thousand|ten thousand|thousandth|hundredth|tenth|million|thousand|hundred|ten|one)s?', pOf = w => +Object.keys(ONE).find(k => ONE[k] === w.toLowerCase().replace(/s$/, ''));
  // a number as written -> its digits by place ("0.50": 0 ones, 5 tenths, 0 hundredths)
  const digs = t => { const s = typeof t === 'number' ? String(rnd(t)) : String(t).replace(/,/g, ''), [i, f = ''] = s.split('.'), d = {}; [...i].forEach((c, k) => { d[i.length - 1 - k] = +c; }); [...f].forEach((c, k) => { d[-k - 1] = +c; }); return d; };
  const keys = d => Object.keys(d).map(Number).sort((a, b) => b - a), dg = (v, p) => Math.floor(Math.abs(v) * Math.pow(10, -p) + 1e-6) % 10, wr = t => typeof t === 'number' ? fn(t) : String(t);
  const row = (t, o) => Object.assign({ d: digs(t) }, t != null ? { l: wr(t) } : null, o), cell = (r, L) => [].concat(L).map(p => r + '_' + p);
  // only these places of a number are on show, the others are empty boxes
  const some = (t, ps, o) => { const d = digs(t), k = keys(d); return Object.assign({ d: Object.fromEntries(k.filter(p => ps.includes(p)).map(p => [p, d[p]])), gap: k.filter(p => !ps.includes(p)), l: '' }, o); };
  const up = (L, k) => rnd(L.reduce((a, b) => a + b, 0)), cap = s => s[0].toUpperCase() + s.slice(1), wo = ps => `the ${list(ps.map(many))} place${ps.length > 1 ? 's' : ''}`;
  // the set-up: T = { st, end, eq, tr }. The chart runs from the highest to the lowest place in any step
  function plan(T) {
    const S = T.st.filter(Boolean).concat(T.end), ks = S.flatMap(s => s.N ? Object.keys(s.N) : s.R.flatMap(r => Object.keys(r.d).concat(r.gap || []))).map(Number).concat(T.cols || []), hi = Math.max(...ks, T.min || 0), lo = Math.min(...ks, 0);
    if (hi > 6 || lo < -3 || hi - lo > 7 || S.length > 8 || S.some(s => s.R && s.R.length > 4)) return null;
    return { k: 'pvchart', _more: 1, _p: { cols: [hi, lo], st: S.slice(0, -1), end: T.end, eq: T.eq, tr: S.some(s => s.tag) ? 1 : 0 } };
  }
  const eqn = s => s.split(/\s+(?=[+−×÷=<>])|(?<=[+−×÷=<>])\s+/).map(x => /^[+−×÷=<>]$/.test(x) ? ['o', x] : /^\[/.test(x) ? ['a', x.slice(1, -1)] : ['g', x]);

  // ---- × and ÷ by 10, 100, 1,000: the digits move. o: { lead, end, why, echo, undo }
  const K10 = { 10: 1, 100: 2, 1000: 3 }, KT = k => fn(u(k));
  function shift(a, op, k, o) {
    o = o || {}; const b = rnd(op === '×' ? a * u(k) : a / u(k)), A = digs(a), B = digs(b), s = op === '×' ? k : -k, mv = {}; if (!(b > 0) || b >= 1e7 || !isI(b * 1000) || !isI(a * 1000)) return null;
    keys(A).forEach(p => { if (!(p === 0 && !A[0]) || a >= 1 && a < 10) mv[p + s] = A[p]; }); const zs = keys(B).filter(p => mv[p] == null), at = Object.fromEntries(keys(mv).filter(p => B[p] != null).map(p => [p, mv[p]])), side = s > 0 ? 'left' : 'right', w = pl(k, 'place');
    const t = `${fn(a)} ${op} ${KT(k)}`;
    return plan({ eq: o.eq || eqn(`${fn(a)} ${op} ${KT(k)} = [${fn(b)}]`), cols: keys(A), st: [o.lead ? { s: o.lead, R: [row(a)] } : null, { s: `Write {y:${fn(a)}} in the chart.`, R: [row(a)] }, { s: `${op} ${KT(k)}: every digit moves ${w} to the ${side}.`, R: [{ d: at, gap: zs, l: '' }], sl: -s }].concat(o.lead ? [] : [{ s: zs.length ? `The empty places need a 0: ${wo(zs)}.` : `Read the new number. The first digit is now in the ${many(keys(B)[0])}.`, R: [{ d: at, gap: zs, l: '' }], lit: zs.length ? zs : [keys(B)[0]] }]),
      end: { s: (o.end || (x => `So ${t} = {a:${x}}.`))(fn(b)), why: o.why || `${op} ${KT(k)} makes each digit worth ${s > 0 ? `${KT(k)} times as much` : `1/${KT(k)} as much`}.`, echo: o.echo ? o.echo(fn(b)) : `${op} ${KT(k)}: move ${w} ${side}. {b:${fn(b)}}.`, R: [row(b)], blue: cell(0, keys(B)) } });
  }
  // ---- numbers in order, or the greater of two. L = [{ t as written, v, id }]
  function order(L, desc, o) {
    o = o || {}; const T = L.map(x => digs(x.t)), ks = T.flatMap(keys), hi = Math.max(...ks), lo = Math.min(...ks), R = L.map(x => row(x.t, { l: x.l || (x.id ? `${x.id}: ${x.t}` : x.t) })), g = (i, p) => T[i][p] || 0, word = desc ? 'greatest' : 'smallest', n = L.length, name = i => L[i].say || L[i].t; if (n < 2 || n > 4) return null;
    const st = [{ s: `Line up the numbers. Look at the biggest place first: the ${many(hi)}.`, R, lit: [hi] }], rank = {}, no = (p, d) => d ? nm(p, d) : `no ${many(p)}`; let k = 0, eqs = false;
    const go = (I, p0) => {
      let q = p0; while (q >= lo && I.every(i => g(i, q) === g(I[0], q))) q--; if (q < lo) { eqs = true; return; } const all1 = I.length === n, out = all1 ? [] : times(n, i => i).filter(i => !I.includes(i));
      if (q < p0) st.push({ s: `${all1 ? 'All the numbers' : list(I.map(name))} have the same ${list(times(p0 - q, i => many(p0 - i)))}. Look at the ${many(q)}.`, R, lit: [q], rank: Object.assign({}, rank), out });
      const ds = [...new Set(I.map(i => g(i, q)))].sort((a, b) => desc ? b - a : a - b), G = ds.map(d => I.filter(i => g(i, q) === d)); let j = 0;
      while (j < G.length) {
        if (G[j].length > 1) { const d = ds[j]; st.push({ s: `${list(G[j].map(name))} ${G[j].length === 2 ? 'both' : 'all'} have ${no(q, d)}.${j ? '' : ` That is the ${desc ? 'most' : 'fewest'}.`} Compare the next places of these ${G[j].length}.`, R, lit: [q], rank: Object.assign({}, rank), out: times(n, i => i).filter(i => !G[j].includes(i)) }); go(G[j], q - 1); j++; continue; }
        const run = []; while (j < G.length && G[j].length === 1) run.push([G[j][0], ds[j++]]); st.push({ s: run.map(([i, d], z) => { rank[i] = ++k; return `${name(i)} has ${no(q, d)}${z === 0 && k === rank[i] && G.length > 1 && ds[0] === d ? `, the ${desc ? 'most' : 'fewest'}` : ''}: number ${k}.`; }).join('\n'), R, lit: [q], rank: Object.assign({}, rank), blue: run.map(([i]) => i + '_' + q) });
      }
    };
    go(times(n, i => i), hi); if (eqs) return null; const O = times(n, i => i).sort((a, b) => rank[a] - rank[b]), s = O.map(i => `{a:${name(i)}}`).join(desc ? ' > ' : ' < ');
    if (st.length > 7) return null; return plan({ st, end: { s: `${desc ? 'Greatest' : 'Smallest'} first: ${s}.${o.end ? ' ' + o.end(O) : ''}`, why: 'The biggest place that is different tells which number is greater.', echo: o.echo || `Biggest place first. {b:${name(O[0])}} is the ${o.adj || word}.`, R, rank } });
  }
  // two numbers: which is greater, or the sign between them
  function two(a, b, o) {
    o = o || {}; a = wr(a); b = wr(b); const A = digs(a), B = digs(b), hi = Math.max(...keys(A), ...keys(B)), lo = Math.min(...keys(A), ...keys(B)); let q = hi; while (q >= lo && (A[q] || 0) === (B[q] || 0)) q--;
    const R = [row(a), row(b)], x = num(a), y = num(b), sg = near(x, y) ? '=' : x > y ? '>' : '<', w = x > y ? 0 : 1, z = Math.max(...R.map(r => Math.max(...keys(r.d)))), eq = [['g', a], ['a', sg], ['g', b]];
    const st = (o.st || []).concat({ s: `Line up {y:${a}} and {y:${b}}. Start at the biggest place: the ${many(z)}.`, R, lit: [z] });
    if (sg === '=') { const ex = keys(A).length > keys(B).length ? A : B, last = keys(ex).filter(p => (A === ex ? B : A)[p] == null); st.push({ s: 'Look at each place. The digits are the same.', R, lit: keys(A).filter(p => B[p] != null) }, last.length ? { s: `Only the extra ${last.length > 1 ? '0s are' : '0 is'} different: 0 ${many(last[last.length - 1])}. That adds nothing.`, R, lit: last } : null);
      return plan({ eq, st, end: { s: `So ${a} {a:=} ${b}.${o.end ? ' ' + o.end : ''}`, why: 'A 0 at the end of a decimal does not change its value.', echo: `${a} and ${b} are {b:equal}.`, R, win: [0, 1] } }); }
    if (q < hi) st.push({ s: `The ${list(times(hi - q, i => many(hi - i)))} are the same. Go to the next place: the ${many(q)}.`, R, lit: [q] }); st.push({ s: `${a} has ${nm(q, A[q] || 0)}. ${b} has ${nm(q, B[q] || 0)}. Which is more?`, R, lit: [q] });
    return plan({ eq, st, end: { s: `${nm(q, dg(Math.max(x, y), q))} is more than ${nm(q, (w ? A : B)[q] || 0)}. So ${a} {a:${sg}} ${b}.${o.end ? ' ' + o.end : ''}`, why: 'The biggest place that is different tells which number is greater.', echo: `${w ? b : a} is {b:greater}.`, R, win: [w] } });
  }
  // ---- + and −, place by place from the right. L = the numbers
  function add(L, o) {
    o = o || {}; const T = L.map(wr), z = rnd(L.reduce((a, b) => a + num(wr(b)), 0)), lo = Math.min(...T.flatMap(t => keys(digs(t)))), hi = Math.max(...T.flatMap(t => keys(digs(t)))), Z = digs(z); for (let p = -1; p >= lo; p--) if (Z[p] == null) Z[p] = 0; if (L.length > 3) return null;
    const R0 = T.map(t => row(t)), zk = keys(Z), R = done => R0.concat({ d: Object.fromEntries(done.map(p => [p, Z[p]])), gap: zk.filter(p => !done.includes(p)), l: '' }), st = [{ s: `${o.lead || ''}Line up the places. Start at the ${many(lo)}.`, R: R([]), lit: [lo] }], done = []; let c = 0;
    for (let p = lo; p <= hi; p++) { const ds = T.map(t => digs(t)[p]).filter(x => x != null), s = ds.reduce((a, b) => a + b, 0) + c, w = ds.concat(c ? [c] : []); done.push(p); if (p === hi && s > 9) done.push(p + 1);
      st.push({ s: `${cap(many(p))}: ${w.length > 1 ? `${w.join(' + ')} = ${s}.` : `${s}.`}${s > 9 ? ` ${nm(p, s)} is ${nm(p + 1, Math.floor(s / 10))}${s % 10 ? ` and ${nm(p, s % 10)}` : ''}.` : ''}`, R: R(done.slice()), lit: [p], blue: cell(T.length, p) }); c = Math.floor(s / 10); }
    // two easy places in one step, when there are many
    while (st.length > 6) { const i = st.findIndex((x, k) => k && st[k + 1] && !/ is \d+ .* and| is \d+ \w+\.$/.test(x.s) && !/ is \d+ .* and| is \d+ \w+\.$/.test(st[k + 1].s)); if (i < 0) break; st.splice(i, 2, Object.assign({}, st[i + 1], { s: st[i].s + '\n' + st[i + 1].s, lit: st[i].lit.concat(st[i + 1].lit), blue: st[i].blue.concat(st[i + 1].blue) })); }
    const zt = o.d2 ? z.toFixed(2) : fn(z), t = T.join(' + ');
    return plan({ eq: eqn(`${t} = [${zt}]`), st, end: { s: `${o.sum || `${t} = {a:${zt}}.`}${o.end ? ' ' + o.end(zt) : ''}`, why: o.why || 'We add the same places. 10 of one place make 1 of the next place.', echo: o.echo ? o.echo(zt) : `The total is {b:${zt}}.`, R: R0.concat({ d: Z, l: zt }), blue: cell(T.length, zk) } });
  }
  function sub(a, b, o) {
    o = o || {}; const A = wr(a), B = wr(b), x = num(A), y = num(B), z = rnd(x - y), lo = Math.min(...keys(digs(A)), ...keys(digs(B)), 0), hi = Math.max(...keys(digs(A))), dB = digs(B); if (z < 0) return null; const top = digs(A); for (let p = -1; p >= lo; p--) if (top[p] == null) top[p] = 0;
    const Z = digs(z); for (let p = -1; p >= lo; p--) if (Z[p] == null) Z[p] = 0; const zk = keys(Z), R = done => [{ d: Object.assign({}, top), l: A }, row(B), { d: Object.fromEntries(done.filter(p => Z[p] != null).map(p => [p, Z[p]])), gap: zk.filter(p => !done.includes(p)), l: '' }], done = [], st = [{ s: `${o.lead || ''}Line up the places. Start at the ${many(lo)}.`, R: R([]), lit: [lo] }];
    for (let p = lo; p <= hi; p++) { const d = dB[p] || 0; let w = ''; if (p > 0 && !top[p] && !d && p > zk[0]) continue; if (top[p] < d) { let q = p + 1; while (!top[q]) q++; const c0 = q - p; top[q]--; for (let r = q - 1; r > p; r--) top[r] = 9; top[p] += 10; w = `${top[p] - 10} is less than ${d}. Exchange 1 ${ONE[q]}${c0 > 1 ? `, place by place,` : ''} to get 10 more ${many(p)}. `; }
      done.push(p); st.push({ s: `${cap(many(p))}: ${w}${top[p]} − ${d} = ${top[p] - d}.`, R: R(done.slice()), lit: [p], blue: Z[p] != null ? cell(2, p) : [] }); }
    while (st.length > 6) { const i = st.findIndex((s, k) => k && st[k + 1] && !/Exchange/.test(s.s + st[k + 1].s)); if (i < 0) break; st.splice(i, 2, Object.assign({}, st[i + 1], { s: st[i].s + '\n' + st[i + 1].s, lit: st[i].lit.concat(st[i + 1].lit), blue: st[i].blue.concat(st[i + 1].blue) })); }
    const zt = o.d2 ? z.toFixed(2) : fn(z);
    return plan({ eq: o.eq || eqn(`${A} − ${B} = [${zt}]`), st, end: { s: `${A} − ${B} = {a:${zt}}.${o.end ? ' ' + o.end(zt) : ''}`, why: o.why || 'An exchange does not change the number. It only gives more of the smaller place.', echo: o.echo ? o.echo(zt) : `${A} take away ${B} is {b:${zt}}.`, R: [row(A), row(B), { d: Z, l: zt }], blue: cell(2, zk) } });
  }
  // ---- ÷: share each place, exchange what is left. The top row holds what there is to share, the row under it the answer
  function div(a, d, o) {
    o = o || {}; const A = digs(a), F = o.dec ? 3 : 0, st = [], q = {}, now = Object.assign({}, A); let r = 0, k = 0; if (d < 2 || !isI(d)) return null; const hi = keys(A)[0]; let low = Math.min(...keys(A));
    let first = hi; { let v = 0; for (let p = hi; p >= low; p--) { v = v * 10 + A[p]; first = p; if (v >= d) break; } } const R = l => [{ d: Object.assign({}, now), l: l || '' }, { d: Object.assign({}, q), gap: [], l: '' }];
    st.push({ s: `${o.lead || `${fn(a)} ÷ ${d}: share {y:${fn(a)}} into ${d} equal parts. `}Start at the biggest place.`, R: [row(a, { l: '' })] , lit: [hi] });
    for (let p = hi; p >= (low < 0 || F ? Math.min(low, -F) : low); p--) { if (now[p] == null) { if (!r) break; now[p] = 0; low = p; } const v = r * 10 + (A[p] || 0); now[p] = v; if (p < hi) delete now[p + 1];
      if (p > first) { r = v; continue; } const g = Math.floor(v / d + 1e-9), r1 = v - g * d; q[p] = g; const was = hi > first && p === first ? `${hi - first > 1 ? 'The first digits are' : `${nm(hi, A[hi])} is`} too few to share. Exchange: ${nm(p, v)}. ` : r ? `Exchange the ${nm(p + 1, r)}: now ${nm(p, v)}. ` : '';
      const Rw = R(); st.push({ s: `${was}${was ? '' : `Share the ${nm(p, v)}. `}${v} ÷ ${d} = ${g}${r1 ? `, and ${r1} left${d > 9 ? ` (${g} × ${d} = ${g * d})` : ''}` : ''}.`, R: Rw, lit: [p], blue: cell(1, p) }); r = r1; k = p; }
    while (st.length > 7) { const i = st.findIndex((s, j) => j && st[j + 1] && !/left/.test(s.s) && !/Exchange/.test(st[j + 1].s)); if (i < 0) break; st.splice(i, 2, Object.assign({}, st[i + 1], { s: st[i].s + '\n' + st[i + 1].s, lit: st[i].lit.concat(st[i + 1].lit), blue: st[i].blue.concat(st[i + 1].blue) })); }
    if (F && r) return null; const Q = rnd(Math.floor((r ? a - r * u(k) : a) / d * 1000 + 1e-6) / 1000), qt = o.d2 ? Q.toFixed(2) : fn(Q), T = `${qt}${r ? ` r ${r}` : ''}`; if (st.length > 7 || !isI(Q * 1000)) return null;
    keys(q).forEach(p => { if (p > 0 && q[p] === 0 && !keys(q).some(z => z > p && q[z])) delete q[p]; });
    return plan({ eq: o.eq || eqn(`${fn(a)} ÷ ${d} = [${T}]`), st, end: { s: `${fn(a)} ÷ ${d} = {a:${T}}.${o.end ? ' ' + o.end(Q, r) : ''}`, why: o.why || (r ? `${r} is less than ${d}, so we cannot share it again. ${qt} × ${d} + ${r} = ${fn(a)}.` : `Multiply to check: ${qt} × ${d} = ${fn(a)}.`), echo: o.echo ? o.echo(Q, r) : `Share, then exchange what is left. {b:${T}}.`, R: [row(a), { d: q, l: T }], blue: cell(1, keys(q)) } });
  }
  // ---- × 1 digit: multiply each place, exchange 10 for 1
  function mul(a, m, o) {
    o = o || {}; const A = digs(a), z = rnd(a * m), Z = digs(z), ks = keys(A).reverse(), st = [{ s: `${o.lead || ''}${fn(a)} × ${m}: multiply each place of {y:${fn(a)}} by ${m}. Start at the ${many(ks[0])}.`, R: [row(a, { l: '' })], lit: [ks[0]] }]; for (let p = -1; p >= ks[0]; p--) if (Z[p] == null) Z[p] = 0; let c = 0; const done = [], zk = keys(Z);
    ks.forEach((p, i) => { const s = A[p] * m + c; done.push(p); if (i === ks.length - 1) for (let r = p + 1; Z[r] != null; r++) done.push(r); st.push({ s: `${cap(many(p))}: ${m} × ${A[p]} = ${A[p] * m}.${c ? ` Add the ${c} from before: ${s}.` : ''}${s > 9 ? ` ${nm(p, s)} is ${nm(p + 1, Math.floor(s / 10))}${s % 10 ? ` and ${nm(p, s % 10)}` : ''}.` : ''}`, R: [row(a, { l: '' }), { d: Object.fromEntries(done.filter(q => Z[q] != null).map(q => [q, Z[q]])), gap: zk.filter(q => !done.includes(q)), l: '' }], lit: [p], blue: cell(1, p) }); c = Math.floor(s / 10); });
    const zt = o.d2 ? z.toFixed(2) : fn(z); return plan({ eq: o.eq || eqn(`${fn(a)} × ${m} = [${zt}]`), st, end: { s: `${o.sum || `${fn(a)} × ${m}`} = {a:${zt}}.${o.end ? ' ' + o.end(zt) : ''}`, why: `${m} groups of every place make ${m} groups of ${fn(a)}.`, echo: o.echo ? o.echo(zt) : `Multiply every place. The product is {b:${zt}}.`, R: [row(a), { d: Z, l: zt }], blue: cell(1, zk) } });
  }
  // ---- × 2 digits: the ones row, the tens row, the total
  function mul2(a, b, o) {
    o = o || {}; const n = b % 10, t = b - n, x = a * n, y = a * t, z = a * b; if (!n || !t || b > 99 || z >= 1e7) return null; const R = L => L.map(v => row(v));
    return plan({ eq: o.eq || eqn(`${fn(a)} × ${b} = [${fn(z)}]`), cols: keys(digs(z)), st: [{ s: `${o.lead || ''}Split {y:${b}}: ${b} = {o:${t}} + {g:${n}}. Multiply ${fn(a)} by each part.`, R: R([a]) }, { s: `Ones: ${fn(a)} × {g:${n}} = {g:${fn(x)}}.`, R: R([x]) }, { s: `Tens: ${fn(a)} × ${t / 10} = ${fn(y / 10)}. Then × 10 moves the digits 1 place left: {o:${fn(y)}}.`, R: R([x, y]), blue: cell(1, 0) }, { s: `Add the two rows, place by place. How much is ${fn(x)} + ${fn(y)}?`, R: R([x, y]) }],
      end: { s: `${fn(x)} + ${fn(y)} = ${fn(z)}. So ${fn(a)} × ${b} = {a:${fn(z)}}.${o.end ? ' ' + o.end : ''}`, why: `${b} groups are ${t} groups and ${n} groups.`, echo: `Ones row, tens row, then add. {b:${fn(z)}}.`, R: R([x, y, z]), blue: cell(2, keys(digs(z))) } });
  }
  // ---- round to a place
  const NR = p => p === 0 ? 'whole number' : p > 0 ? fn(u(p)) : ONE[p];
  function round(v, p, o) {
    o = o || {}; const q = u(p), lo = rnd(Math.floor(v / q + 1e-9) * q), hi = rnd(lo + q), h = rnd(lo + q / 2), up = v >= h - 1e-9, r = up ? hi : lo, F = x => p < 0 ? x.toFixed(-p) : fn(x), d = dg(v, p - 1), R = [row(o.t || v)]; if (near(v, lo) || p - 1 < -3) return null;
    if (p > Math.max(...keys(R[0].d))) R[0].d[p] = 0;
    return plan({ eq: null, st: [o.lead ? { s: o.lead, R } : null, { s: `Round {y:${fn(v)}} to the nearest ${NR(p)}. Look at the ${many(p)}: ${dg(v, p)}.`, R, lit: [p] }, { s: `${fn(v)} is between {o:${F(lo)}} and {o:${F(hi)}}. Which one is closer?`, R, lit: [p] }, { s: `Look at the next place: ${nm(p - 1, d)}. ${d >= 5 ? '5 or more: go up.' : 'Less than 5: stay.'}`, R, lit: [p - 1] }],
      end: { s: `${fn(v)} rounds to {a:${F(r)}}.${o.end ? ' ' + o.end : ''}`, why: near(v, h) ? `${fn(v)} is halfway. Halfway rounds up.` : `Halfway is ${fn(h)}. ${fn(v)} is ${up ? 'more' : 'less'} than halfway.`, echo: `${fn(v)} rounds to {b:${F(r)}}.`, R: [row(F(r))], blue: cell(0, keys(digs(F(r)))) } });
  }
  // ---- n of one place, exchanged: 52 hundreds = 5 thousands and 2 hundreds; 45 hundredths = 4 tenths and 5 hundredths
  function units(n, p, o) {
    o = o || {}; const v = rnd(n * u(p)), V = digs(p < 0 ? v.toFixed(-p) : v), t = Math.floor(n / 10), ks = keys(V).filter(q => q >= p), said = ks.filter(q => V[q]), hi = Math.max(p + 1, ks[0]), vt = o.vt || (p < 0 && !o.short ? v.toFixed(-p) : fn(v)); if (n < 10) return null;
    const st = (o.st || []).concat({ s: `${o.lead || ''}Put {y:${nm(p, n)}} in the chart.`, R: [{ d: { [p]: n }, l: '' }], lit: [p] }, { s: `10 ${many(p)} make 1 ${ONE[p + 1]}.${t > 1 ? ` So ${fn(t * 10)} ${many(p)} make ${nm(p + 1, t)}.` : ''}`, R: [{ d: Object.assign({ [p + 1]: t }, { [p]: n % 10 }), l: '' }], lit: [p + 1, p] }); if (t > 9) st.push({ s: `10 ${many(p + 1)} make 1 ${ONE[p + 2]}.${t > 19 ? ` So ${fn(Math.floor(t / 10) * 10)} ${many(p + 1)} make ${nm(p + 2, Math.floor(t / 10))}.` : ''}`, R: [{ d: Object.fromEntries(ks.map(q => [q, V[q]])), l: '' }], lit: ks.slice(0, 2) });
    const D1 = Object.assign({}, V); if (p >= 0) for (let q = p - 1; q >= 0; q--) D1[q] = 0; void hi;
    return plan({ eq: o.eq, st, end: { s: (o.end || (x => `${nm(p, n)} = {a:${x}}.`))(vt, said.map(q => nm(q, V[q]))), why: o.why || `10 of one place make 1 of the next place on the left.`, echo: o.echo || `${nm(p, n)} is {b:${vt}}.`, R: [{ d: D1, l: '' }], blue: cell(0, keys(D1)) } });
  }
  // ---- how many tens, hundreds, tenths in a number: 3,500 is 35 hundreds
  function inside(v, p, o) {
    o = o || {}; const V = digs(v), n = Math.floor(v / u(p) + 1e-9), hi = keys(V)[0], low = rnd(v - n * u(p)), H = keys(V).filter(q => q > p && V[q]); if (hi <= p || n < 10 && p === hi) return null; const rest = Object.fromEntries(keys(V).filter(q => q < p).map(q => [q, V[q]]));
    return plan({ eq: o.eq, st: [{ s: `${o.lead || ''}Write {y:${wr(v)}} in the chart. Find the ${many(p)}.`, R: [row(v)], lit: [p] }].concat(H.map(q => ({ s: `${nm(q, V[q])}: exchange ${V[q] > 1 ? 'them' : 'it'} for ${many(p)}. 1 ${ONE[q]} is ${fn(u(q - p))} ${many(p)}, so ${nm(q, V[q])} ${V[q] > 1 ? 'are' : 'is'} ${fn(V[q] * u(q - p))} ${many(p)}.`, R: [row(v)], lit: [q] })), { s: `Put all the ${many(p)} together. ${H.map(q => fn(V[q] * u(q - p))).concat(V[p] ? [V[p]] : []).join(' + ')}${H.length + (V[p] ? 1 : 0) > 1 ? ' = ?' : ` and no more ${many(p)}.`}`, R: [row(v)], lit: H.concat(p) }),
      end: { s: (o.end || (x => `There are {a:${fn(n)}} ${many(p)} in ${wr(v)}.`))(n, low), why: o.why || `1 ${ONE[p + 1]} is the same as 10 ${many(p)}.`, echo: o.echo || `${wr(v)} has {b:${fn(n)}} ${many(p)}.`, R: [{ d: Object.assign({ [p]: n }, rest), l: '' }], blue: cell(0, p) } });
  }
  // ---- the chart read or filled in, one place at a time. o: { lead, end, tell(p, d) }
  function build(v, o) {
    o = o || {}; const t = wr(v), V = digs(t), ks = keys(V), use = o.all ? ks : ks.filter(p => V[p]), st = o.lead ? [{ s: o.lead, R: [some(t, [])] }] : [], seen = [];
    let L = use.map(p => [p]); if (L.length > 5) L = [use.slice(0, 2), use.slice(2, 4), use.slice(4)].filter(x => x.length); L.forEach(ps => { seen.push(...ps); const low = Math.min(...ps); st.push({ s: ps.map(p => o.tell ? o.tell(p, V[p]) : `${nm(p, V[p])}: write ${V[p]} in the ${many(p)} place.`).join('\n'), R: [some(t, ks.filter(q => q >= low && (seen.includes(q) || q > low && !V[q])))], lit: ps }); });
    const z = ks.filter(p => !V[p] && (p < ks[0])), miss = z.filter(p => p < Math.min(...use) || !L.some(l => Math.min(...l) < p)); if (z.length && !o.all && !o.noz) st.push({ s: `There are no ${list(z.map(many))}. Write 0 there.`, R: [row(t, { l: '' })], lit: z, blue: cell(0, z) }); void miss;
    return plan({ eq: o.eq, st, end: { s: o.end || `The number is {a:${t}}.`, why: o.why || (z.length ? 'The 0 keeps the place, so each digit stays in its own place.' : 'Each digit tells how many are in its place.'), echo: o.echo || `The number is {b:${t}}.`, R: [row(t)], blue: o.blue ? cell(0, o.blue) : cell(0, ks) } });
  }
  // ---- a number taken apart: 4,285 = 4,000 + 200 + 80 + 5. o.F(p, d): how a part is written
  const W10 = p => p >= 0 ? fn(u(p)) : `1/${fn(u(-p)).replace(',', '')}`;
  function apart(v, o) {
    o = o || {}; const t = wr(v), V = digs(t), ks = keys(V), use = ks.filter(p => V[p]), F = o.F || (p => fn(V[p] * u(p))), L = use.map(p => [p]), G = L.length > 5 ? [use.slice(0, 2), use.slice(2, 4), use.slice(4)] : L, seen = []; if (!use.length) return null;
    return plan({ eq: o.eq, st: [{ s: `${o.lead || ''}Write {y:${t}} in the chart. Read one place at a time.`, R: [row(t)] }].concat(G.map(ps => { seen.push(...ps); return { s: ps.map(p => `${nm(p, V[p])} is ${F(p, V[p])}.`).join('\n'), R: [row(t)], lit: ps, tag: seen.map(p => ({ p, t: F(p, V[p]) })) }; })), end: { s: o.end || `So ${t} = ${use.map(p => `{a:${F(p, V[p])}}`).join(' + ')}.`, why: o.why || 'The values of the digits make the number.', echo: o.echo || `Each digit has its own value.`, R: [row(t)], blue: cell(0, use), tag: use.map(p => ({ p, t: F(p, V[p]) })) } });
  }
  // ---- the part that is missing: 9,572 = 9,000 + 300 + ? + 2
  function missing(v, G, o) {
    o = o || {}; const V = wr(v), k = rnd(G.reduce((a, b) => a + b, 0)), z = rnd(num(V) - k); if (z < 0) return null; const s = sub(V, k, { eq: o.eq, lead: `The parts we know: ${G.length > 1 ? `${G.map(fn).join(' + ')} = ${fn(k)}` : fn(k)}.\n`, why: o.why || `${G.length > 1 ? 'All the parts' : 'The 2 parts'} make the whole, ${V}.`, echo: () => `Whole take away the known parts. {b:${fn(z)}}.`, end: () => o.end || `The missing part is {a:${fn(z)}}.` }); return s;
  }
  // ---- what a digit is worth
  function worth(d, t, o) {
    o = o || {}; const V = digs(t), L = keys(V).filter(p => V[p] === d), p = o.p != null ? o.p : L[0]; if (p == null || o.p == null && L.length !== 1) return null; const val = fn(d * u(p)), R = [row(t)];
    return plan({ st: [{ s: `${o.lead || ''}Write {y:${t}} in the chart. Find the ${d}.`, R, lit: [p] }, { s: `The ${d} is in the {o:${many(p)}} place. 1 ${ONE[p]} is ${fn(u(p))}.`, R, lit: [p] }], end: { s: o.end || `${nm(p, d)} is {a:${val}}. The ${d} is worth {a:${val}}.`, why: o.why || 'The place tells what the digit is worth.', echo: o.echo || `The ${d} is worth {b:${val}}.`, R, blue: cell(0, p), tag: [{ p, t: val }] } });
  }
  // ---- a fraction as a decimal: 17/20 = 85/100 = 0.85
  const den = d => d === 10 ? -1 : d === 100 ? -2 : d === 1000 ? -3 : null;
  function frac(a, b, o) {
    o = o || {}; let n = a, d = b, w = ''; if (den(d) == null) { const D1 = [10, 100, 1000].find(x => x % d === 0); if (!D1) return null; n = a * D1 / d; w = `Make the bottom number ${fn(D1)}. ${d} × ${D1 / d} = ${fn(D1)}, so ${a} × ${D1 / d} = ${fn(n)}: ${a}/${b} = ${n}/${D1}.`; d = D1; } const p = den(d), v = rnd(n / d), f = `${a}/${b}`, st = w ? [{ s: w, R: [{ d: { 0: 0 }, gap: times(-p, i => -i - 1), l: '' }] }] : []; if (w && n >= d) return null;
    const e = x => `So ${f} = {a:${x}}.${o.end ? ' ' + o.end : ''}`, eq = o.eq || eqn(`${f} = [${o.vt || fn(v)}]`), vt = o.vt || (w ? fn(v) : v.toFixed(-p));
    if (n >= 10 && n < d) return units(n, p, { st, eq, lead: `${n}/${d} is ${nm(p, n)}. `, vt, end: e, echo: `${f} is {b:${vt}}.`, why: o.why });
    if (n >= d) return null; return plan({ eq, st: st.concat({ s: `${n}/${d} is {y:${nm(p, n)}}. Find the ${many(p)} place.`, R: [{ d: {}, gap: [0].concat(times(-p, i => -i - 1)), l: '' }], lit: [p] }, { s: `Write ${n} in the ${many(p)} place.`, R: [some(v.toFixed(-p), [p])], lit: [p] }, p < -1 ? { s: `There are no ones and no ${list(times(-p - 1, i => many(-i - 1)))}. Write 0 there.`, R: [row(v.toFixed(-p), { l: '' })], lit: times(-p, i => -i) } : { s: 'There are no ones. Write 0 there.', R: [row(v.toFixed(-p), { l: '' })], lit: [0] }), end: { s: e(vt), why: o.why || `The ${many(p)} are the ${['first', 'second', 'third'][-p - 1]} place after the point.`, echo: `${f} is {b:${vt}}.`, R: [row(v.toFixed(-p))], blue: cell(0, p) } });
  }
  // ---- a number that goes up or down by the same step
  function step1(v, s, o) {
    o = o || {}; const up1 = s > 0, z = rnd(v + s), a = Math.abs(s), dcs = o.dp || 0, F = x => dcs ? x.toFixed(dcs) : fn(x), ps = keys(digs(a)).filter(p => digs(a)[p]); if (z < 0) return null; const p = ps[ps.length - 1], V = F(v), Z = F(z), chg = keys(digs(Z)).filter(q => (digs(V)[q] || 0) !== digs(Z)[q]);
    return plan({ eq: o.eq, st: (o.st || []).concat({ s: `${o.lead || ''}Write {y:${V}}. Look at the ${list(ps.map(many))}.`, R: [row(V)], lit: ps }, { s: `${up1 ? 'Add' : 'Take away'} {o:${F(a)}}: ${list(ps.map(q => nm(q, digs(a)[q])))}.${chg.length > ps.length ? up1 ? ` The ${many(p)} go past 9, so exchange 10 for 1.` : ` There are not enough ${many(p)}, so exchange 1 for 10.` : ''}`, R: [row(V)], lit: ps }), end: { s: `${V} ${up1 ? '+' : '−'} ${F(a)} = {a:${Z}}.${o.end ? ' ' + o.end : ''}`, why: o.why || (chg.length > ps.length ? 'An exchange changes the next place too.' : `Only the ${list(ps.map(many))} change. The other digits stay the same.`), echo: o.echo || `The next number is {b:${Z}}.`, R: [row(V), row(Z)], blue: cell(1, chg) } });
  }
  // ---- "270 is between 200 and ?"
  function between(v, p, o) {
    o = o || {}; const q = u(p), lo = Math.floor(v / q + 1e-9) * q, hi = lo + q, n = lo / q, w = p === 3 && n < 10 ? `${nm(p, n)}` : nm(p, n);
    return plan({ cols: keys(digs(hi)), st: [{ s: `Write {y:${fn(v)}} in the chart. Look at the ${many(p)}.`, R: [row(v)], lit: [p] }, { s: `${fn(v)} has ${w} and some more. So it is after {o:${fn(lo)}}.`, R: [row(lo), row(v)], lit: [p] }, { s: `The next ${ONE[p]} is 1 more ${ONE[p]}: ${n} + 1 = ${n + 1}.`, R: [row(lo), row(v)], lit: [p] }], end: { s: `${fn(v)} is between ${o.both ? `{a:${fn(lo)}}` : fn(lo)} and {a:${fn(hi)}}.`, why: `${fn(v)} is more than ${nm(p, n)} and less than ${nm(p, n + 1)}.`, echo: `Between ${fn(lo)} and {b:${fn(hi)}}.`, R: [row(lo), row(v), row(hi)], blue: cell(2, p) } });
  }
  // ---- which of these numbers round to T? From halfway below up to halfway above
  function whichRound(T, p, C, o) {
    o = o || {}; const h = u(p) / 2, a = rnd(T - h), b = rnd(T + h), F = fn, yes = C.filter(t => num(t) >= a - 1e-9 && num(t) < b - 1e-9), no = C.filter(t => !yes.includes(t)); if (!yes.length) return null; const low = no.filter(t => num(t) < a), hi = no.filter(t => num(t) >= b), R = [row(a), row(T), row(b)];
    return plan({ st: [{ s: `The number must round to {y:${F(T)}}. Look at the numbers around it.`, R: [row(T)] }, { s: `${F(a)} is halfway below ${F(T)}. Halfway rounds up, so ${F(a)} is the first number that works.`, R: [row(a), row(T)], lit: [p - 1] }, { s: `${F(b)} is halfway above. It rounds up to ${F(T + u(p))}. So the numbers must be less than ${F(b)}.`, R, lit: [p - 1] }, no.length ? { s: `${low.length ? `Too small: ${list(low)}.` : ''}${low.length && hi.length ? '\n' : ''}${hi.length ? `Too big: ${list(hi)}.` : ''}`, R } : null],
      end: { s: `${list(yes.map(t => `{a:${t}}`))} ${yes.length > 1 ? 'round' : 'rounds'} to ${F(T)}.${o.end ? ' ' + o.end : ''}`, why: `Numbers from ${F(a)} up to ${F(b)}, but not ${F(b)}, are closest to ${F(T)}.`, echo: `From ${F(a)}, but less than ${F(b)}.`, R, win: [1] } });
  }
  // ---- k more and k less than v
  function moreless(v, k) {
    const p = Math.round(Math.log10(k)), a = v + k, b = v - k, d = dg(v, p); if (d === 9 || d === 0) return null;
    return plan({ st: [{ s: `Write {y:${fn(v)}} in the chart. Look at the ${many(p)}: ${d}.`, R: [row(v)], lit: [p] }, { s: `${fn(k)} more is 1 more ${ONE[p]}. ${d} + 1 = ${d + 1}.`, R: [row(v), some(a, keys(digs(a)).filter(q => q !== p))], lit: [p] }, { s: `${fn(k)} less is 1 less ${ONE[p]}. ${d} − 1 = ${d - 1}.`, R: [row(v), row(a), some(b, keys(digs(b)).filter(q => q !== p))], lit: [p] }], end: { s: `${fn(k)} more is {a:${fn(a)}}. ${fn(k)} less is {a:${fn(b)}}.`, why: `Only the ${many(p)} digit changes. The other digits stay the same.`, echo: `Only the ${many(p)} change.`, R: [row(v), row(a), row(b)], blue: [cell(1, p)[0], cell(2, p)[0]] } });
  }
  // ---- 3,500 m = 3 km 500 m; 273 dh = QR 2 and 73 dh: the digits from place p on are the big unit
  function pairOut(v, p, big, small, o) {
    o = o || {}; const B = Math.floor(v / u(p)), S = rnd(v - B * u(p)), J = big === 'QR' ? `QR ${B} and ${S} dh` : `${B} ${big} ${S} ${small}`, ks = keys(digs(v)); if (!B || !S) return null;
    return plan({ st: [{ s: `${big === 'QR' ? 'QR 1' : `1 ${big}`} is ${fn(u(p))} ${small}. Write {y:${fn(v)}} in the chart.`, R: [row(v)] }, { s: `Look at the ${many(p)}. ${nm(p, B)} ${B > 1 ? 'are' : 'is'} ${fn(B * u(p))} ${small}. That is {o:${big === 'QR' ? `QR ${B}` : `${B} ${big}`}}.`, R: [row(v)], lit: ks.filter(q => q >= p) }, { s: `The rest is {g:${fn(S)} ${small}}.`, R: [row(v)], lit: ks.filter(q => q < p) }], end: { s: `${fn(v)} ${small} = {a:${J}}.${o.end || ''}`, why: `${fn(B * u(p))} + ${fn(S)} = ${fn(v)}.`, echo: `${fn(v)} ${small} is {b:${J}}.`, R: [row(v)], blue: cell(0, ks) } });
  }
  // the other way: QR 5 and 1 dh = 501 dh
  function pairIn(B, S, p, big, small, o) {
    o = o || {}; const v = rnd(B * u(p) + S), J = big === 'QR' ? `QR ${B} and ${S} dh` : `${B} ${big} ${S} ${small}`, ks = keys(digs(v)), z = ks.filter(q => q < p && !digs(v)[q]);
    return plan({ st: [{ s: `${big === 'QR' ? 'QR 1' : `1 ${big}`} is ${fn(u(p))} ${small}. So {o:${big === 'QR' ? `QR ${B}` : `${B} ${big}`}} is ${nm(p, B)}: ${fn(B * u(p))} ${small}.`, R: [some(v, ks.filter(q => q >= p))], lit: ks.filter(q => q >= p) }, { s: `Now put in the {g:${S} ${small}}.${z.length ? ` There are no ${list(z.map(many))}: write 0.` : ''}`, R: [row(v, { l: '' })], lit: ks.filter(q => q < p) }], end: { s: `${J} = {a:${fn(v)}} ${small}.${o.end ? ' ' + o.end : ''}`, why: `${fn(B * u(p))} + ${fn(S)} = ${fn(v)}.`, echo: `${J} is {b:${fn(v)}} ${small}.`, R: [row(v)], blue: cell(0, ks) } });
  }
  // ---- ÷ by a decimal: both numbers × 10 (or × 100), then divide
  function divDec(a, b, o) {
    o = o || {}; const k = isI(b * 10) ? 1 : 2, A = rnd(a * u(k)), B = rnd(b * u(k)), z = rnd(A / B); if (!isI(A) || !isI(z)) return null; const w = `${pl(k, 'place')} left`;
    return plan({ eq: eqn(`${fn(a)} ÷ ${fn(b)} = [${fn(z)}]`), st: [{ s: `Write {y:${fn(a)}} and {y:${fn(b)}}. Make ${fn(b)} a whole number.`, R: [row(a), row(b)] }, { s: `× ${KT(k)}: the digits of both numbers move ${w}. ${fn(a)} becomes {o:${fn(A)}} and ${fn(b)} becomes {o:${fn(B)}}.`, R: [row(A), row(B)] }, { s: `${KT(k)} times as much shared by ${KT(k)} times as much: the answer stays the same. What is ${fn(A)} ÷ ${fn(B)}?`, R: [row(A), row(B)] }], end: { s: `${fn(A)} ÷ ${fn(B)} = {a:${fn(z)}}. So ${fn(a)} ÷ ${fn(b)} = {a:${fn(z)}}.${o.end ? ' ' + o.end : ''}`, why: `${fn(z)} × ${fn(b)} = ${fn(a)}.`, echo: `Make both numbers ${KT(k)} times as big. {b:${fn(z)}}.`, R: [row(A), row(B), row(z)], blue: cell(2, keys(digs(z))) } });
  }
  // ---- × or ÷ by 20, 200: by the digit, then by the power of 10
  function tens2(a, op, t, o) {
    o = o || {}; const k = String(t).length - 1, d = t / u(k), f = (x, y) => rnd(op === '×' ? x * y : x / y), m = f(a, d), z = f(m, u(k)), s = pl(k, 'place') + (op === '×' ? ' left' : ' right'); if (!isI(m * 1000) || !isI(z * 1000) || z >= 1e7 || d === 1 || !isI(d)) return null;
    return plan({ eq: eqn(`${fn(a)} ${op} ${fn(t)} = [${fn(z)}]`), cols: keys(digs(z)), st: [{ s: `Split {y:${fn(t)}}: ${fn(t)} = ${d} × ${KT(k)}. Work in 2 steps.`, R: [row(a)] }, { s: `First ${op} ${d}: ${fn(a)} ${op} ${d} = {o:${fn(m)}}.`, R: [row(a), row(m)], blue: cell(1, keys(digs(m))) }, { s: `Then ${op} ${KT(k)}: every digit of ${fn(m)} moves ${s}. What number is it now?`, R: [row(a), row(m)] }], end: { s: `${fn(m)} ${op} ${KT(k)} = {a:${fn(z)}}. So ${fn(a)} ${op} ${fn(t)} = {a:${fn(z)}}.${o.end ? ' ' + o.end : ''}`, why: o.why || `${op} ${d}, then ${op} ${KT(k)} is the same as ${op} ${fn(t)}.`, echo: `${op} ${d}, then ${op} ${KT(k)}. {b:${fn(z)}}.`, R: [row(a), row(m), row(z)], blue: cell(2, keys(digs(z))) } });
  }
  // ---- how far did the digits move? 63 × ? = 6,300. ask: 'x' the number, 'e' the exponent, 't' how many times
  function places(a, b, o) {
    o = o || {}; const up1 = b > a, k = Math.round(Math.abs(Math.log10(b / a))), A = digs(a), B = digs(b), f = keys(A).find(p => A[p]), g = keys(B).find(p => B[p]), op = up1 ? '×' : '÷', c = A[f]; if (!k || k > 3 || !near(up1 ? a * u(k) : a / u(k), b)) return null; const K = KT(k), E = `10${'¹²³'[k - 1]}`, x = o.exp ? E : K;
    return plan({ eq: o.noeq ? null : eqn(`${fn(a)} ${op} [${x}] = ${fn(b)}`), st: [{ s: `Write {y:${fn(a)}} and {y:${fn(b)}} in the chart. They have the same digits.`, R: [row(a), row(b)] }, { s: `Follow the ${c}. It is in the {o:${many(f)}} in ${fn(a)}, and in the {g:${many(g)}} in ${fn(b)}.`, R: [row(a), row(b)], blue: ['0_' + f, '1_' + g], lit: [f, g] }, { s: `Count the places from ${many(f)} to ${many(g)}. Which way did the ${c} move?`, R: [row(a), row(b)], lit: [f, g] }],
      end: { s: o.end ? o.end(K, k, up1) : `It moved ${pl(k, 'place')} ${up1 ? 'left' : 'right'}. So ${fn(a)} ${op} {a:${x}} = ${fn(b)}.${o.exp ? ` The exponent is {a:${k}}.` : ''}`, why: `Each place to the ${up1 ? 'left' : 'right'} is ${op} 10.${k > 1 ? ` ${pl(k, 'place')}: ${times(k, () => `${op} 10`).join(' ')} is ${op} ${K}.` : ''}`, echo: `${pl(k, 'place')} ${up1 ? 'left' : 'right'} is ${op} {b:${K}}.`, R: [row(a), row(b)], blue: ['0_' + f, '1_' + g] } });
  }
  // ---- counters in the columns: draw 340. w: { place: what to draw }
  function counters(v, w, o) {
    o = o || {}; const V = digs(wr(v)), ks = keys(V).filter(p => !(p === 0 && !V[0] && v < 1)), full = keys(V), N0 = Object.fromEntries(full.map(p => [p, 0])), st = [{ s: `Read {y:${wr(v)}} one place at a time. Start at the ${many(ks[0])}.`, N: Object.assign({}, N0), sh: [], lit: [ks[0]] }], n = Object.assign({}, N0), seen = []; if (full.length > 4) return null;
    ks.forEach(p => { n[p] = V[p]; seen.push(p); const y = w && w[p]; st.push({ s: V[p] ? `${nm(p, V[p])}: draw ${V[p]} ${y ? (V[p] === 1 ? y : y + 's') : `counter${V[p] === 1 ? '' : 's'} of ${fn(u(p))}`}.` : `0 ${many(p)}: draw nothing here.`, N: Object.assign({}, n), sh: seen.slice(), lit: [p] }); });
    return plan({ st, end: { s: o.end || `Draw ${list(ks.map(p => w ? `{a:${V[p]} ${V[p] === 1 ? w[p] : w[p] + 's'}}` : `{a:${V[p]}} counter${V[p] === 1 ? '' : 's'} of ${fn(u(p))}`))}. That is ${wr(v)}: ${list(ks.map(p => nm(p, V[p])))}.`, why: 'Each digit tells how many to draw in its place.', echo: `${wr(v)} is ${list(ks.map(p => `{b:${V[p]}} ${V[p] === 1 ? ONE[p] : many(p)}`))}.`, N: n } });
  }
  // ---- the digits added: divisible by 3 and 9
  function digsum(v, o) {
    o = o || {}; const V = digs(v), ks = keys(V), s = ks.reduce((a, p) => a + V[p], 0), R = [row(v)]; if (ks.length > 5) return null;
    return plan({ eq: eqn(ks.map(p => V[p]).join(' + ') + ` = [${s}]`), st: [{ s: `Write {y:${fn(v)}} in the chart. Read each digit: ${ks.map(p => V[p]).join(', ')}.`, R }].concat(o.st ? o.st(R, V) : []).concat({ s: `Add the digits: ${ks.map(p => V[p]).join(' + ')}. What is the sum?`, R, lit: ks }), end: { s: `The digit sum is {a:${s}}.${o.end ? ' ' + o.end : ''}`, why: o.why || 'A 0 adds nothing to the sum.', echo: o.echo || `The digit sum is {b:${s}}.`, R, blue: cell(0, ks) } });
  }
  // ---- even or odd: the ones digit. Up to 3 numbers
  function parity(L) {
    const e = L.filter(x => x % 2 === 0), d = L.filter(x => x % 2), R = L.map(x => row(x)), say = (I, w) => I.length ? `${list(I.map(x => `{a:${fn(x)}}`))} ${I.length > 1 ? 'are' : 'is'} ${w}.` : ''; if (L.length > 4 || L.some(x => !isI(x))) return null;
    return plan({ st: [{ s: `Write the numbers in the chart. Look only at the {o:ones}.`, R, lit: [0] }, { s: 'Even numbers have 0, 2, 4, 6 or 8 ones. Odd numbers have 1, 3, 5, 7 or 9 ones.', R, lit: [0] }, { s: L.map(x => `${fn(x)} ends in ${x % 10}.`).join('\n'), R, lit: [0], blue: L.map((x, i) => i + '_0') }], end: { s: [say(e, 'even'), say(d, 'odd')].filter(Boolean).join(' '), why: 'Every ten can be shared in 2 equal groups. So only the ones matter.', echo: 'Look at the ones digit.', R, blue: L.map((x, i) => i + '_0') } });
  }
  // ---- numbers that go up or down by the same amount. L: as written; n: how many more to find; o.rule: say the rule
  function seq(L, n, o) {
    o = o || {}; const V = L.map(num), d = rnd(V[1] - V[0]), dp = Math.max(...L.map(t => (t.split('.')[1] || '').length)), F = x => x.toFixed(dp), a = Math.abs(d), up1 = d > 0, last = V[V.length - 1], op = up1 ? '+' : '−'; if (!d || V.some((v, i) => i && !near(v - V[i - 1], d)) || L.length < 2) return null; const W = x => dp ? F(x) : fn(x);
    const next = times(n, i => W(rnd(last + d * (i + 1)))), ps = keys(digs(a)).filter(p => digs(a)[p]), R = L.slice(-2).map(t => row(W(num(t)))), p = ps[ps.length - 1], chg = n && dg(last, p) + (up1 ? 1 : -1) * dg(a, p), lead = `Look at {y:${W(V[V.length - 2])}} and {y:${W(last)}}. ${list(ps.map(q => cap(many(q))))}: what changes?`;
    return plan({ st: [{ s: lead, R, lit: ps }, { s: `From ${W(V[V.length - 2])} to ${W(last)} is ${up1 ? 'up' : 'down'} ${list(ps.map(q => nm(q, digs(a)[q])))}: {o:${op} ${fn(a)}}.${n ? ` Do the same to ${W(last)}.` : ' Check the other numbers.'}`, R, lit: ps }, n && chg > 9 ? { s: `There are ${chg} ${many(p)} now. Exchange 10 ${many(p)} for 1 ${ONE[p + 1]}.`, R, lit: [p + 1, p] } : n && chg < 0 ? { s: `There are not enough ${many(p)}. Exchange 1 ${ONE[p + 1]} for 10 ${many(p)}.`, R, lit: [p + 1, p] } : null, !n ? { s: `${V.slice(0, -1).map((v, i) => `${W(v)} ${op} ${fn(a)} = ${W(V[i + 1])}`).join('\n')}`, R } : null],
      end: { s: `${o.rule || !n ? `The rule is {a:${up1 ? 'add' : 'subtract'} ${fn(a)}}. ` : ''}${n ? `${[last].concat(next.map(num)).slice(0, -1).map((v, i) => `${W(v)} ${op} ${fn(a)} = {a:${next[i]}}`).join(', then ')}.` : ''}`, why: `Each number is ${fn(a)} ${up1 ? 'more' : 'less'} than the one before.`, echo: n ? `${up1 ? 'Add' : 'Subtract'} ${fn(a)} each time. {b:${next[next.length - 1]}}.` : `The rule is {b:${up1 ? 'add' : 'subtract'} ${fn(a)}}.`, R: n ? [row(W(last))].concat(next.map(t => row(t))) : R, blue: n ? next.flatMap((t, i) => cell(i + 1, keys(digs(t)))) : [] } });
  }
  // ---- a decimal as a fraction: 0.06 = 6/100
  function toFrac(t, o) {
    o = o || {}; const p = Math.min(...keys(digs(t))), n = Math.round(num(t) * u(-p)), D1 = u(-p); if (p > -1 || n >= D1) return null;
    return plan({ eq: eqn(`${t} = [${n}/${D1}]`), st: [{ s: `Write {y:${t}} in the chart. The last digit is in the {o:${many(p)}} place.`, R: [row(t)], lit: [p] }, { s: `Count everything in ${many(p)}. How many ${many(p)} is ${t}?`, R: [{ d: { [p]: n }, l: '' }], lit: [p] }], end: { s: `${t} is ${nm(p, n)}. So ${t} = {a:${n}/${D1}}.${o.end ? ' ' + o.end : ''}`, why: `${cap(many(p))} are parts out of ${D1}.`, echo: `${t} is {b:${n}} ${n === 1 ? ONE[p] : many(p)}.`, R: [row(t)], blue: cell(0, p) } });
  }
  // ---- a fraction or decimal as a percent: hundredths
  function toPct(t, o) {
    o = o || {}; const m = String(t).match(/^(\d+)\/(\d+)$/), h = Math.round((m ? m[1] / m[2] : num(t)) * 100), st = []; if (m && 100 % m[2]) return null; const dc = (h / 100).toFixed(2);
    if (m && +m[2] !== 100) st.push({ s: `Percent means out of 100. ${m[2]} × ${100 / m[2]} = 100, so ${m[1]} × ${100 / m[2]} = ${h}: ${t} = ${h}/100.`, R: [{ d: { 0: 0 }, gap: [-1, -2], l: '' }] }); else st.push({ s: `Percent means out of 100. Write {y:${t}} in the chart.`, R: [row(m ? dc : t)] });
    if (!m && !/\.\d\d/.test(t)) st.push({ s: `${t} is the same as ${dc}. Now we see the hundredths.`, R: [row(dc)], lit: [-2] });
    return plan({ eq: eqn(`${t} = [${h}%]`), st: st.concat({ s: `Count everything in hundredths. How many hundredths?`, R: [{ d: { [-2]: h }, l: '' }], lit: [-2] }), end: { s: `${h} hundredths is ${h} out of 100. So ${t} = {a:${h}%}.${o.end ? ' ' + o.end : ''}`, why: 'Percent means hundredths.', echo: `${h} hundredths is {b:${h}%}.`, R: [row(dc)], blue: cell(0, [-1, -2]) } });
  }
  // a percent as a decimal
  const fromPct = (n, o) => { o = o || {}; const t = (n / 100).toFixed(2); return n > 9 ? units(n, -2, { lead: `${n}% means ${n} hundredths. `, vt: o.short ? fn(n / 100) : t, end: x => `${n}% = {a:${x}}.${o.end ? ' ' + o.end : ''}`, echo: `${n}% is {b:${o.short ? fn(n / 100) : t}}.`, why: 'Percent means hundredths. 10 hundredths make 1 tenth.' }) : build(t, { lead: `${n}% means {y:${n} hundredths}.`, end: `${n}% = {a:${t}}.${o.end ? ' ' + o.end : ''}`, why: 'Percent means hundredths. The 0 in the tenths keeps the place.', echo: `${n}% is {b:${t}}.` }); };
  // ---- which digits fit in the box? T: the number with "_" in it, o: the other number, sg: T sg other
  function digit(T, other, sg, o) {
    o = o || {}; const at = v => T.replace('_', v), ok = times(10, i => i).filter(i => !(T[0] === '_' && !i)).filter(i => { const a = num(at(i)), b = num(other); return (sg === '<' ? a < b : a > b) && !(o.also && !(o.also[0] === '<' ? a < num(o.also[1]) : a > num(o.also[1]))); }); if (!ok.length) return null;
    const p = keys(digs(at(0))).find(q => digs(at(0))[q] !== digs(at(1))[q]), hole = Object.assign(row(at(0)), { l: T.replace('_', '□'), gap: [p] }); delete hole.d[p]; const c = digs(other)[p] || 0, e = sg === '<' ? num(at(c)) < num(other) : num(at(c)) > num(other), R = [hole, row(other)], w = sg === '<' ? 'less' : 'more', hi = keys(digs(other))[0], same = times(hi - p, i => hi - i);
    return plan({ st: [{ s: `Line up the two numbers. The box is in the {o:${many(p)}} place.`, R, lit: [p] }, same.length ? { s: `The ${list(same.map(many))} are the same. So the ${many(p)} decide.`, R, lit: same } : null, { s: `${other} has ${nm(p, c)}. The digit can be ${sg === '<' ? (c ? `less than ${c}` : 'nothing less than 0') : c < 9 ? `more than ${c}` : 'nothing more than 9'}. Can it be ${c} too?`, R, lit: [p] }, { s: `Try ${c}: ${at(c)} is ${e ? w : `not ${w}`} than ${other}. So ${c} ${e ? 'works' : 'does not work'}.`, R: [row(at(c)), row(other)], lit: [p] }],
      end: { s: `The digit can be ${list(ok.map(i => `{a:${i}}`)).replace(/ and ([^ ]+)$/, ' or $1')}.${o.end ? ' ' + o.end : ''}`, why: 'The first place that is different decides which number is greater.', echo: `The ${many(p)} decide. {b:${ok.length > 1 ? `${ok[0]} to ${ok[ok.length - 1]}` : ok[0]}}.`, R } });
  }
  // ---- a number between two others: write both with one more place
  function mid(a, b, e, all1, o) {
    o = o || {}; const dp = (e.split('.')[1] || '').length, F = t => num(t).toFixed(dp), n = Math.round((num(b) - num(a)) * Math.pow(10, dp)) - 1, p = -dp, A = F(a), B = F(b), more = A !== a || B !== b; if (n < 1) return null;
    return plan({ st: [{ s: `Line up {y:${a}} and {y:${b}}. We need a number between them.`, R: [row(a), row(b)] }, { s: more ? `Write both with ${pl(dp, 'decimal place')}: ${A} and ${B}. The value is the same.` : `Both have ${pl(dp, 'decimal place')}. Count on in ${many(p)}.`, R: [row(A), row(B)], lit: [p] }, { s: `The next number after ${A} is ${(num(a) + u(p)).toFixed(dp)}. The number before ${B} is ${(num(b) - u(p)).toFixed(dp)}.`, R: [row(A), row(B)] }], end: { s: `${all1} fits. One answer is {a:${e}}: ${a} < {a:${e}} < ${b}.`, why: `${e} is more than ${A} and less than ${B}.`, echo: `{b:${e}} is between ${a} and ${b}.`, R: [row(A), row(e), row(B)], blue: cell(1, keys(digs(e))) } });
  }
  // ================= the rules
  // the words without the talk box, a decimal in a picture ("0. 34") put together
  const T1 = s => String(s).split(/Who is right\? Why\?/)[0].replace(/(\d)\. (?=\d)/g, '$1.').replace(/\s+/g, ' ').trim(), ok = (Q, ...v) => !Q.K.trim() || v.every(x => hit(Q, x)), Fr = '(\\d+)/([\\d,]+)', S0 = '(?: ?□)?';
  const val = t => /%/.test(t) ? num(t.replace('%', '')) / 100 : num(t), P1 = '(\\d[\\d,]*(?:\\.\\d+)?%|\\d+/\\d+|' + D + ')';
  const verdict = Q => { const m = Q.K.match(/^\W*(true|false|yes|no)\b/i); return m ? m[1][0].toUpperCase() + m[1].slice(1).toLowerCase() : ''; };
  // two amounts, each a decimal, a percent or a fraction: percents and fractions become hundredths first
  function cmp(a, b, o) {
    if (!/[%/]/.test(a + b)) return two(a, b, o); const K = 100, d = Math.abs(val(a) * 100 - Math.round(val(a) * 100)) > 1e-6 || Math.abs(val(b) * 100 - Math.round(val(b) * 100)) > 1e-6 ? 3 : 2, h = t => val(t).toFixed(d); void K; const how = t => /%/.test(t) ? `${t} is ${num(t.replace('%', ''))} hundredths: ${h(t)}.` : /\//.test(t) ? `${t} is ${/00$/.test(t) ? '' : `${fn(Math.round(val(t) * u(d)))}/${u(d)}: `}${h(t)}.` : t !== h(t) ? `${t} is ${h(t)}.` : '';
    const p = two(h(a), h(b), Object.assign({}, o, { st: [{ s: `Write both as decimals.\n${[how(a), how(b)].filter(Boolean).join('\n')}`, R: [row(h(a)), row(h(b))] }] })); if (!p) return null; const E = p._p.end, sg = near(val(a), val(b)) ? '=' : val(a) > val(b) ? '>' : '<'; p._p.st.splice(1, 1); const q = p._p.st; if (!q.length) return null; E.s = E.s.replace(/So .*? \{a:(.)\} [\d.]+\./, `So ${a} {a:$1} ${b}.`); E.why = sg === '=' ? 'Both have the same number of hundredths.' : E.why; E.echo = sg === '=' ? `${a} and ${b} are {b:equal}.` : `${sg === '>' ? a : b} is {b:greater}.`; p._p.eq = [['g', a], ['a', sg], ['g', b]]; return p;
  }
  const ORDW = /\border\b|ascending|descending/i, DESC = /greatest to smallest|descending|tallest to|most to least|start with the greatest/i;
  const WORD = [
    // several pairs: write <, > or = ("0.34 87% 0.24 42%"), and the claims of a True or False problem ("0.09 > 0.1 True False")
    Q => {
      const X = T1(Q.X), tf = [...X.matchAll(re(`${P1} ([<>=]) ${P1}(?= ?True ?False)`, 'g'))]; if (tf.length > 1 && !/[+−×÷]/.test(X)) return parts(tf.map(m => { const a = val(m[1]), b = val(m[3]), t = m[2] === '<' ? a < b && !near(a, b) : m[2] === '>' ? a > b && !near(a, b) : near(a, b), s = near(a, b) ? '=' : a > b ? '>' : '<'; return part(`${m[1]} ${m[2]} ${m[3]}`, t ? 'True' : 'False', cmp(m[1], m[3], { end: `${m[1]} ${m[2]} ${m[3]} is {a:${t ? 'true' : 'false'}}.` }), s); }));
      if (!/<, ?>|>, ?<|< or >|compare|circle the sign|sign in the circle/i.test(X) && !re(`^${P1} ${P1}$`).test(X)) return null; if (/[+−×÷]|order/i.test(X)) return null; const t = X.replace(/^.*?(?:in each box|or =|< or >|the sign|in the circle)[.:]?/i, ''), L = all(t.replace(/[○□_]/g, ' '), P1).map(m => m[1]); if (!L.length || L.length % 2 || L.length > 12) return null;
      const C = times(L.length / 2, i => [L[2 * i], L[2 * i + 1]]), sg = ([a, b]) => near(val(a), val(b)) ? '=' : val(a) > val(b) ? '>' : '<'; const k = (Q.K.match(/[<>=]/g) || []); if (Q.K.trim() && k.length && !C.every(c => k.includes(sg(c)))) return null;
      return C.length === 1 ? cmp(...C[0]) : parts(C.map(c => part(`${c[0]} ○ ${c[1]}`, `${c[0]} ${sg(c)} ${c[1]}`, cmp(...c))));
    },
    // numbers in order; letters, percents and fractions too
    Q => {
      const X = T1(Q.X); if (!ORDW.test(X) && !/start with the/i.test(X) || /find \d|find one|use (?:all|each)|says|which decimal could|complete the|mona|cards/i.test(X) || /[+×÷]/.test(X)) return null; const desc = DESC.test(X); let L = [], end = null, o = {};
      const K = Q.K.replace(/\([^)]*\)/g, ' '), id = all(X, `\\b([A-D])(?: =)? (${D})(?: ?[a-z]+)?(?= |,|\\.|$)`).map(m => ({ id: m[1], t: m[2] }));
      if (id.length > 2) { L = id; o.end = O => `The letters are {a:${O.map(i => id[i].id).join(', ')}}.`; if (Q.K.trim() && /^[A-D](?:, [A-D])+/.test(Q.K) === false) o.end = null; }
      else { const A = X.replace(/^.*?(?:percent first|to (?:greatest|smallest|shortest|least)|the (?:smallest|shortest|greatest)|ascending order|descending order|ascending|descending)[.:]?/i, ' ').replace(re(`^.*?${P1} ${P1}.*?=`, 'i'), m => m); let n = all(A, P1).map(m => m[1]); const k = all(K.replace(/^\W*[<>=]\.? ?/, '').replace(re(`${P1} [<>=] ${P1}\\.`), ' '), P1).map(m => m[1]);
        if (!n.length) n = all(X, NB + '(' + D + ')' + NA).map(m => m[1]); const same = (a, b) => a.length === b.length && a.every(x => b.some(y => near(val(x), val(y))));
        if (k.length > 2 && !same(n, k)) { const z = X.replace(/[ .,]/g, ''), at = t => z.indexOf(t.replace(/[.,]/g, '')); n = k.slice(); const S = n.map(at); if (S.every(i => i >= 0) && new Set(S).size === n.length) n.sort((a, b) => at(a) - at(b)); else n = n.length === 3 ? [n[1], n[2], n[0]] : [n[2], n[0], n[3], n[1]]; }
        if (k.length > 2 && !k.every((x, i) => !i || (desc ? val(x) < val(k[i - 1]) : val(x) > val(k[i - 1])))) return null; if (n.some(t => /[%/]/.test(t))) { L = n.map(t => ({ t: val(t).toFixed(2), l: `${t} = ${val(t).toFixed(2)}`, say: t })); o.lead = 1; } else L = n.map(t => ({ t })); }
      if (L.length < 3 || L.length > 4) return null; const p = order(L, desc, o); if (p && /start with the (?:short|small)/i.test(X)) void 0; if (p && o.lead) p._p.st.unshift({ s: 'Percent means hundredths. Write every number in hundredths.', R: p._p.st[0].R }); const pre = X.match(re(`or =\\. Then .*? ${N} ${N} ,`)); if (p && pre && near(num(pre[1]), num(pre[2]))) { const q = two(pre[1], pre[2]); return parts([part(`${pre[1]} ○ ${pre[2]}`, '=', q), part('Write the numbers in order.', Q.K.replace(/^.*?=[^,]*?\. ?/, ''), p)]); } return p;
    },
    // which number is greater?
    Q => {
      const X = T1(Q.X); if (!/which (?:number |one )?is greater|which car costs more/i.test(X)) return null; const L = all(X.replace(/\b[a-d]\)/g, ' '), P1).map(m => m[1]).filter(t => /[%/.,]/.test(t) || t.length > 2), n = L.filter((x, i) => L.indexOf(x) === i); if (n.length !== 2) { return null; } const g = val(n[0]) > val(n[1]) ? 0 : 1, lab = X.match(/\bA: .*\bB: /) ? `So the answer is {a:${'AB'[g]}: ${n[g]}}.` : /Car A/.test(X) ? `So {a:Car ${'AB'[g]}} costs more.` : `So {a:${n[g]}} is greater.`; return cmp(n[0], n[1], { end: lab });
    },
    // which digit can be in the box?
    Q => {
      const X = T1(Q.X); if (!/digit|make it true/i.test(X)) return null; let m; const F = (T, o, s, x) => { const p = digit(T, o, s, x); if (!p) return null; const g = p._p.end.s.match(/\{a:(\d)\}/g).map(z => +z[3]); return !Q.K.trim() || g.every(d => hit(Q, d) || /to \d/.test(Q.K)) ? p : null; };
      if ((m = X.match(/0\.34 < 0\.3.*2\.42 > 2\.4/))) return parts([part('0.34 < 0.3□', '5, 6, 7, 8 or 9', digit('0.3_', '0.34', '>')), part('2.42 > 2.4□', '0 or 1', digit('2.4_', '2.42', '<'))]);
      if ((m = X.match(re(`${N} < ${N} < ${N}\\W*$`))) && /digits/.test(X)) { const a = num(m[1]), b = num(m[3]); void a; void b; return null; }
      if ((m = X.match(/(\d[\d,]*,\d{3}) > (\d+) ,(\d{3})\b/))) return F(`${m[2]}_,${m[3]}`, m[1], '<'); if ((m = X.match(/(\d), (\d\d,\d{3}) > (\d,\d{3},\d{3})/))) return F(`${m[1]},_${m[2]}`, m[3], '>'); if ((m = X.match(/(\d,\d{3}) < (\d), (\d\d)\b/))) return F(`${m[2]},_${m[3]}`, m[1], '>'); return null;
    },
    // a number between two decimals
    Q => {
      const X = T1(Q.X); let m = X.match(re(`${N} < < ${N}\\W*$`)) || X.match(/ascending order.*? (\d\.\d+), , (\d\.\d+), \d/); if (!m || /find (?:\d|all)|digit/i.test(X)) return null; const e = Q.K.match(/(?:e\.g\.|example) (\d+\.\d+)/), a = m[1], b = m[2]; if (!/\./.test(a + b)) return null; const fr = Q.K.match(/from (\d+\.\d+) to (\d+\.\d+)/); let z = e ? e[1] : fr ? null : (Q.K.match(/(\d+\.\d+)/) || [])[1]; if (!z) return null; const dp = Math.max(fr ? fr[1].split('.')[1].length : 0, (a.split('.')[1] || '').length, (b.split('.')[1] || '').length, z.split('.')[1].length); const p = mid(a, b, num(z).toFixed(dp), fr ? `Any number from ${fr[1]} to ${fr[2]}` : `Any of ${Q.K.replace(/ or /, ' or ').replace(/\.$/, '')}`); if (p) { p._p.end.s = p._p.end.s.split(num(z).toFixed(dp)).join(z); } return p;
    },
    // is 2.5 the same as 2.50?
    Q => { const X = T1(Q.X), m = X.match(re(`${N} (?:is (?:not )?the same as|=) ${N}\\b`)); if (!m || !/^is |do you agree/i.test(X) && !/^\S* ?is/i.test(X) || !near(num(m[1]), num(m[2])) || m[1] === m[2] || /[×÷+]/.test(X)) return null; return two(m[1], m[2], { end: /not the same/.test(X) ? '{a:Disagree}: they are the same number.' : '{a:Yes}, they are the same.' }); },
    // circle all that are equal to 4.3
    Q => {
      const X = T1(Q.X), m = X.match(re(`equal to ${P1}(?= ?\\.? )`)); if (!m || !/circle all/i.test(X) || /[+×÷]|dh|QR|hundreds/.test(X)) return null; const C = all(X.slice(m.index + m[0].length).replace(/\b[a-e]\)/g, ' ').replace(/2 and 5 tenths/, ' '), P1).map(x => x[1]); if (C.length < 3 || C.length > 5) return null; const t = val(m[1]), y = C.filter(c => near(val(c), t)), F = c => { const v = val(c); return isI(v * 100) ? v.toFixed(2) : isI(v * 1000) ? v.toFixed(3) : null; }; if (!y.length || C.some(c => !F(c)) || Q.K.trim() && !/[a-e]\)/.test(Q.K) && !y.every(c => hit(Q, val(c)))) return null; const no = C.filter(c => !y.includes(c)), xt = /2 and 5 tenths/.test(X) ? '{a:2 and 5 tenths}' : '';
      const D0 = c => /[%/]/.test(c) ? `${c} = ${F(c)}` : c, L = c => row(/[%/]/.test(c) ? F(c) : c, { l: D0(c) }), t0 = /[%/]/.test(m[1]) ? t.toFixed(2) : m[1];
      return plan({ st: [{ s: `Write {y:${m[1]}} in the chart${t0 !== m[1] ? ` as a decimal: ${t0}` : ''}.`, R: [L(m[1])] }, { s: `These have the same digits in the same places: ${list(y.map(D0))}.${/\d0$/.test(y.join(' ') + ' ') || y.some(c => /\.\d*0$/.test(c)) ? '\nA 0 at the end adds nothing.' : ''}`, R: [L(m[1])].concat(y.slice(0, 3).map(L)) }, { s: `Now look at ${list(no.map(D0))}. Are the digits in the same places?`, R: [L(m[1])].concat(no.slice(0, 3).map(L)) }],
        end: { s: `No, those are different. Equal to ${m[1]}: ${list(y.map(c => `{a:${c}}`).concat(xt || []))}.`, why: 'Numbers are equal when every place has the same value.', echo: 'Same digits, same places: {b:equal}.', R: [L(m[1])].concat(y.slice(0, 3).map(L)), win: times(Math.min(3, y.length) + 1, i => i) } });
    },
  ];
  const CALC = [
    // ÷, one sum in the words: "Divide 578 ÷ 34", "7,085 ÷ 5", and with its number missing: "594 ÷ ? = 22"
    Q => {
      const X = T1(Q.W); if (/find \d ways|find all \d|find the 2 digits|make your own|says|by dividing|which division|equal \d+\.|same answer|same as|who is right|true false.*true false|estimate|table seats|jassim|yes no|one can/i.test(X) || /\b\d ways/.test(X)) return null; let m = X.match(re(`${NB}${N} ÷${S0} = ${N}`)) ; if (m && !/÷ ?\d/.test(X.slice(m.index)) && /missing/i.test(X)) { const a = num(m[1]), q = num(m[2]), z = a / q; if (![10, 100, 1000].includes(q) && isI(z) && ok(Q, z)) return div(a, q, { lead: `${fn(a)} ÷ □ = ${fn(q)}. Find the box: divide ${fn(a)} by ${fn(q)}. `, end: () => `So ${fn(a)} ÷ {a:${fn(z)}} = ${fn(q)}.`, why: `${fn(z)} × ${fn(q)} = ${fn(a)}. So both divisions are true.` }); return null; }
      const E = all(X, `${NB}${N} ([+−×÷]) (${D})(?![\\d/]|\\.\\d)`); if (E.length !== 1 || E[0][2] !== '÷' || /= ?\d|\) ÷|÷ \(|\/\d/.test(X.replace(/1\/4 of 84/g, ''))) return null; const a = num(E[0][1]), d = num(E[0][3]); if ([10, 100, 1000, 1].includes(d)) return null;
      if (!isI(d)) { const z = rnd(a / d); return ok(Q, z) || ok(Q, z) ? divDec(a, d) : null; } const q = Math.floor(a / d + 1e-9), r = a - q * d; if (!ok(Q, isI(a) ? q : rnd(a / d))) { return null; } if (d >= 20 && d < 100 && d % 10 === 0 && !isI(a)) return tens2(a, '÷', d); if (r && !isI(a) && !isI(a / d * 1000)) return null; return div(a, d, { dec: !isI(a), end: /1\/4 of 84/.test(X) ? () => `1/4 of 84 = {a:21}.` : null });
    },
    // a claim about ÷: "835 ÷ 17 = 48 r 19", "832 ÷ 16 = 52"
    Q => { const X = T1(Q.X), m = X.match(re(`says:? ?[“"]?${N} ÷ ${N} = ${N}(?: r (\\d+))?`)); if (!m) return null; const a = num(m[1]), d = num(m[2]), q = Math.floor(a / d), r = a - q * d, t = q === num(m[3]) && r === +(m[4] || 0); if ([10, 100, 1000].includes(d) || !isI(d)) return null; return div(a, d, { end: () => t ? 'The claim is {a:right}.' : m[4] && +m[4] >= d ? `A remainder of ${m[4]} is not less than ${d}. The claim is {a:not right}.` : 'The claim is {a:not right}.' }); },
    // a story with ÷: the sum stands in the key. More than the quotient: one more is needed
    Q => {
      const X = T1(Q.W); if (/÷ ?\d/.test(X)) return null; const m = Q.K.match(re(`${NB}${N} ÷ ${N}(?! ?[×÷])`)); if (!m || (Q.K.match(/÷/g) || []).length > 1) return null; const a = num(m[1]), d = num(m[2]), I = nums(X); if (![a, d].every(v => I.some(x => near(x, v))) || [10, 100, 1000].includes(d) || !isI(d) || !isI(a) || /1\/|box holds 10\b|circle all/i.test(X)) return null;
      const q = Math.floor(a / d), r = a - q * d, k = Q.K.replace(m[0], ' '), up1 = r && nums(k).some(x => x === q + 1); if (r && !up1 && !nums(k).includes(q)) return null; if (!r && !hit(Q, q)) return null; const w = (Q.K.match(/\d[\d,]* (?:full )?([a-z]+s)\b/) || [])[1] || '';
      return div(a, d, { end: () => up1 ? `${r} ${r === 1 ? 'is' : 'are'} left over. So 1 more is needed: {a:${fn(q + 1)}}${w ? ' ' + w : ''}.` : r ? `The ${r} left over ${r === 1 ? 'does' : 'do'} not make a full one. The answer is {a:${fn(q)}}.` : `The answer is {a:${/QR/.test(X) ? 'QR ' : ''}${fn(q)}}.`, echo: up1 ? () => `Some are left. Round up: {b:${fn(q + 1)}}.` : r ? () => `Only full ones count: {b:${fn(q)}}.` : null });
    },
    // ×, one sum: "56 × 24 =", "1,430 × 6", "5 × 32"
    Q => {
      const X = T1(Q.W); if (/ways|find all|says|same as|make |true|estimate|explain|which|own|times table|grid|yes no|fact|use it|by 2, then|say /i.test(X)) return null; const Y = X.replace(/Then .*$/, ''), E = all(Y, `${NB}${N} ([+−×÷]) (${D})(?![\\d/]|\\.\\d)`); if (!E.length || E[0][2] !== '×' || E.some(e => e[2] !== '×' || !near(num(e[1]) * num(e[3]), num(E[0][1]) * num(E[0][3]))) || /[()]|= ?\d/.test(X)) return null; let a = num(E[0][1]), b = num(E[0][3]); if (a < b && isI(a)) [a, b] = [b, a]; const z = rnd(a * b); if (!ok(Q, z) || [10, 100, 1000].includes(b) || !isI(b) || b < 2) return null;
      if (b < 10) return a < 10 && isI(a) ? null : mul(a, b); if (b < 100 && b % 10 && isI(a)) return mul2(a, b); return b % 10 === 0 ? tens2(a, '×', b) : null;
    },
    // + or −, one sum, two or three numbers
    Q => {
      const X = T1(Q.W); if (/ways|find all|says|true|estimate|explain|which|own|i know|best|digit|dh|then by|you must|make |change|grid|part|≈|machine|halfway|percent|QR \+|rule/i.test(X)) return null; const m = X.match(re(`${NB}(${D}(?: [+−] ${D})+) ?=${S0} ?(?:[a-z]+)?$`)); if (!m || /[×÷()]|\/\d/.test(X)) return null; const L = nums(m[1]), op = m[1].match(/[+−]/g); if (new Set(op).size > 1) return null; if (op[0] === '−') { if (L.length > 2) return null; const z = rnd(L[0] - L[1]); return ok(Q, z) ? sub(...m[1].split(' − ')) : null; } const z = rnd(L.reduce((a, b) => a + b, 0)); return ok(Q, z) ? add(m[1].split(' + ')) : null;
    },
    // × and ÷ by 10, 100, 1,000 with the start, the end or the power missing. Each clause is one part
    Q => {
      const X = T1(Q.X).replace(/[□_]/g, ' ').replace(/\s+/g, ' '); if (/ways|says|true|pattern|same as|explain|find all|own|each time/i.test(X) || !/[×÷]/.test(X) || /weeks|table/i.test(X)) return null; const C = [...X.matchAll(re(`(?:${NB}${N} )?([×÷]) (?:(10|100|1,000|1000) )?= ?(${D})(?![\\d/]|\\.\\d)`, 'g'))]; const P = C.map(m => { const op = m[2], r = num(m[4]), k = m[3] ? K10[num(m[3])] : 0, a = m[1] ? num(m[1]) : null;
        if (a == null && k) { const inv = op === '×' ? '÷' : '×', z = rnd(op === '×' ? r / u(k) : r * u(k)); return ok(Q, z) ? part(`□ ${op} ${KT(k)} = ${fn(r)}`, fn(z), shift(r, inv, k, { lead: `□ ${op} ${KT(k)} = {y:${fn(r)}}. Go back: undo ${op} ${KT(k)} with ${inv} ${KT(k)}.`, end: x => `So {a:${x}} ${op} ${KT(k)} = ${fn(r)}.`, eq: [['a', fn(z)], ['o', op], ['g', KT(k)], ['o', '='], ['g', fn(r)]], echo: x => `The start number is {b:${x}}.` })) : null; }
        if (a != null && !k) { const z = op === '×' ? r / a : a / r; return K10[z] && ok(Q, z) ? part(`${fn(a)} ${op} □ = ${fn(r)}`, fn(z), places(a, r)) : null; } return null; }); if (!P.length || P.some(p => !p || !p.set)) return null; return P.length === 1 ? P[0].set[0] : parts(P);
    },
    // "2.5 × 10 □ = 2,500": the exponent
    Q => { const X = T1(Q.X); if (!/exponent/i.test(X)) return null; const C = [...X.matchAll(re(`${NB}${N} ([×÷]) 10 ?□? = ${N}`, 'g'))]; if (C.length < 2) return null; return parts(C.map(m => part(`${m[1]} ${m[2]} 10 to a power = ${m[3]}`, '', places(num(m[1]), num(m[3]), { exp: 1 })))); },
    // units: "24,500 mm = ? m", "2.5 L = ? mL"
    Q => {
      const X = T1(Q.W), U = { mm: ['m', '÷', 3], m: ['cm', '×', 2], L: ['mL', '×', 3], kg: ['g', '×', 3], km: ['m', '×', 3], cm: ['m', '÷', 2], g: ['kg', '÷', 3], mL: ['L', '÷', 3] }; if (/between|ways|find \d|longer/i.test(X)) return null; const C = [...X.matchAll(re(`${NB}${N} (mm|cm|km|kg|mL|m|L|g) =${S0} ?(mm|cm|km|kg|mL|m|L|g)\\b(?!.{0,3}(?:mm|cm|m|g|mL)\\b)`, 'g'))]; if (!C.length) return null; const P = C.map(m => { const w = U[m[2]]; if (!w || w[0] !== m[3]) return null; const a = num(m[1]), z = rnd(w[1] === '×' ? a * u(w[2]) : a / u(w[2])); if (!ok(Q, z)) return null; const K = KT(w[2]), one = w[1] === '×' ? `1 ${m[2]} is ${K} ${m[3]}` : `${K} ${m[2]} make 1 ${m[3]}`; return part(`${m[1]} ${m[2]} in ${m[3]}`, `${fn(z)} ${m[3]}`, shift(a, w[1], w[2], { lead: `${one}. So {y:${m[2]}} to {y:${m[3]}} is ${w[1]} ${K}.`, end: x => `So ${m[1]} ${m[2]} = {a:${x} ${m[3]}}.`, echo: x => `${m[1]} ${m[2]} is {b:${x} ${m[3]}}.` })); }); if (P.some(p => !p || !p.set)) return null; return P.length > 1 ? parts(P) : P[0].set[0];
    },
    // km and m, riyals and dirhams
    Q => {
      const X = T1(Q.W).replace(/\s?□\s?/g, ' '), L = []; if (/between|ways|circle|find \d|find all|choose/i.test(X)) return null; let m; const push = (x, a, p) => L.push(part(x, a, p));
      for (m of X.matchAll(/(?:QR (\d+) and (\d+) dh = dh)|(?:(?<!\d)(\d+) dh = QR and dh)|(?:(\d+) km (\d+) m = m)|(?:([\d,]+) m = km m)/g)) { if (m[1]) push(`QR ${m[1]} and ${m[2]} dh`, '', pairIn(+m[1], +m[2], 2, 'QR', 'dh', { end: /true or false/i.test(X) ? `The claim is {a:false}.` : '' })); else if (m[3]) push(`${m[3]} dh`, '', pairOut(+m[3], 2, 'QR', 'dh')); else if (m[4]) push(`${m[4]} km ${m[5]} m`, '', pairIn(+m[4], +m[5], 3, 'km', 'm')); else push(`${m[6]} m`, '', pairOut(num(m[6]), 3, 'km', 'm')); }
      if (!L.length || L.some(p => !p.set) || /says/.test(X) && !/true or false/i.test(X)) return null; return L.length > 1 ? parts(L) : L[0].set[0];
    },
  ];
  const ROUNDW = [
    // round one number, to one or more places
    Q => {
      const X = T1(Q.W); if (/ways|find \d|find the missing|how many numbers|estimate|circle all|which number|greatest|circle the/i.test(X)) return null; if (/True.*False.*True.*False/.test(X)) { const C = [...X.matchAll(/([\d,]+) rounds to ([\d,]+) \(nearest ([\d,]+)\)/g)]; return parts(C.map(m => { const v = num(m[1]), p = Math.round(Math.log10(num(m[3]))), r = Math.floor(v / u(p) + 0.5) * u(p), t = r === num(m[2]); return part(`${m[1]} rounds to ${m[2]} (nearest ${m[3]})`, t ? 'True' : 'False', round(v, p, { end: `So this one is {a:${t ? 'true' : 'false'}}.` })); })); }
      const PL = t => { t = t.replace(/,/g, '').toLowerCase(); return { 'whole number': 0, tenth: -1, hundredth: -2, ten: 1, hundred: 2, thousand: 3 }[t] != null ? { 'whole number': 0, tenth: -1, hundredth: -2, ten: 1, hundred: 2, thousand: 3 }[t] : /^10+$/.test(t) ? t.length - 1 : null; }, NE = 'nearest (whole number|tenth|hundredth|ten|hundred|thousand|1,000,000|100,000|10,000|1,000|100|10)(?![\\d,]*\\d)';
      const cl = X.match(re(`${N} (?:rounded to the ${NE} is|rounds to) ${N}(?: \\(${NE}\\))?`)), r = (v, p) => rnd(Math.floor(v / u(p) + 0.5 + 1e-9) * u(p));
      if (cl && /true/i.test(X)) { const v = num(cl[1]), p = PL(cl[2] || cl[4] || ''); if (p == null) return null; const z = r(v, p), t = near(z, num(cl[3])); return round(v, p, { end: `${fn(v)} does ${t ? '' : 'not '}round to ${cl[3]}. The claim is {a:${t ? 'true' : 'false'}}.` }); }
      const m = X.match(re(`round ${N}(?![\\d%])`)) || X.match(re(`^this is ${N}\\. look at the hundreds\\. round`)); const P = all(X, NE).map(x => PL(x[1])).filter((x, i, l) => x != null && l.indexOf(x) === i); if (/to the nearest whole number\./i.test(X) && !m) { const C = [...X.matchAll(re(`${NB}${N}:`, 'g'))].map(x => num(x[1])); return C.length > 1 && C.every(v => ok(Q, r(v, 0))) ? parts(C.map(v => part(`Round ${fn(v)}`, fn(r(v, 0)), round(v, 0)))) : null; }
      if (!m || !P.length) return null; const v = num(m[1]); if (!P.every((p, i) => hit(Q, r(v, p)) || !Q.K.trim())) return null; return P.length === 1 ? round(v, P[0]) : parts(P.map(p => part(`Round ${fn(v)} to the nearest ${NR(p)}`, fn(r(v, p)), round(v, p))));
    },
    // "270 is between 200 and ?"
    Q => { const X = T1(Q.W).replace(/□/g, ' ').replace(/\s+/g, ' '), m = X.match(re(`^${N} is between ${N} and ?\\.?$`)), b = X.match(re(`^${N} is between and ?\\.?$`)); if (m) { const v = num(m[1]), lo = num(m[2]), p = String(lo).length - 1; return Math.floor(v / u(p)) * u(p) === lo && v < 1e4 ? between(v, p) : null; } return b ? between(num(b[1]), String(num(b[1])).length - 1, { both: 1 }) : null; },
    // which numbers round to 650?
    Q => { const X = T1(Q.W); let m = X.match(re(`numbers? that rounds? to ${N}(?: \\(nearest ([\\d,]+)\\))?\\.`)) || X.match(re(`which number rounds to ${N} \\(nearest ([\\d,]+)\\)`)); if (!m || /find|what could/i.test(X)) return null; const T = num(m[1]), p = m[2] ? Math.round(Math.log10(num(m[2]))) : T % 100 ? 1 : 2, C = all(X.slice(m.index + m[0].length).replace(/\b[a-d]\)/g, ' '), NB + '(' + D + ')' + NA).map(x => x[1]); if (C.length < 3) return null; const w = whichRound(T, p, C); return w && (!Q.K.trim() || C.filter(t => Math.floor(num(t) / u(p) + 0.5) * u(p) === T).every(t => hit(Q, num(t)))) ? w : null; },
  ];
  const REST = [
  ];
  if (window.AWSAJ_MORE_LOG) window.AwsajPvMore = {  row, some, cell, plan, eqn, shift, order, two, add, sub, div, mul, mul2, round, units, inside, build, apart, missing, worth, frac, step1, digs, keys, dg, wr, nm, many, ONE, u, W10, den , between, whichRound, moreless, pairOut, pairIn, divDec, tens2, places, counters, digsum, parity, seq, toFrac, toPct, fromPct, digit, mid  };
  window.AwsajShowMore.add('pvchart', WORD.concat(CALC, ROUNDW, REST), { g: ['k', 'g1', 'g2', 'g3', 'g4', 'g5'] });
})();
