/* Kit tool: piegraph (Pie graph; Tim 23 Dec picked "Build all 4", mockup mw4k-in-player/8-new-tools-mockups.png).
   Why it was made: Fraction circles have no names, no different sizes and no total; 14 MW4K sheets read or draw a pie graph.
   Set-up: { k: 'piegraph', cats: ['Soccer', ...], vals: [10, ...], u, total, unit, from, ask }
     vals   numbers, or fractions as strings ("1/4")     u  'n' how many, '%' percent, 'f' fractions, '' sizes only (no numbers on the graph)
     total  how many in all, when the graph shows percents or fractions     unit  '$' or a word    from  where slice 1 starts (degrees, 0 = top)
     ask    ['most'] ['least'] ['total'] ['frac', i] ['pct', i(, j)] ['val', i(, j)] ['not', i] ['cmp', i, j] ['diff', i, j]
            ['same'] ['is', v] ['pair', v] ['times', i, k] ['whose', n] ['deg', i]          (i, j: slice numbers from 0)
            ['than', i, '1/4'] more or less than this fraction     ['whole', i, n] slice i is n: how many in all
            ['each', d, 'deg' | 'n'] the circle in d equal parts: 1 part first, then the degrees of every slice, or how many (total)
     fills  the slide's own colors, one for each slice: 'orange' 'blue' 'green' 'yellow' 'purple' 'pink' 'white'
     fin    { say: 'words with [answer]', why, echo, eq: [label, answer] }   the last step in the problem's own words
   answer(cfg) gives the answer as text (also used by lessons/_kit/build_mw4k_p1.js to check every problem).
   Free use (Try it): tap a slice to light it up; the right side shows its fraction, percent and number. */
(function (root) {
  'use strict';
  const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
  const big = v => { const [i, d] = String(+(+v).toFixed(4)).split('.'); return i.replace(/\B(?=(\d{3})+$)/g, ',') + (d ? '.' + d : ''); };
  // an exact fraction [n, d] of a number, a decimal or "a/b"
  const fr = v => { const m = String(v).match(/^(\d+)\/(\d+)$/); let n = m ? +m[1] : +v, d = m ? +m[2] : 1; while (Math.abs(n - Math.round(n)) > 1e-9 && d < 1e6) { n *= 10; d *= 10; } n = Math.round(n); const g = gcd(n, d) || 1; return [n / g, d / g]; };
  const lcm = (a, b) => a / gcd(a, b) * b;
  const add = (a, b) => { const g0 = lcm(a[1], b[1]), n = a[0] * g0 / a[1] + b[0] * g0 / b[1], g = gcd(n, g0) || 1; return [n / g, g0 / g]; };
  const F = f => f[1] === 1 ? String(f[0]) : f[0] + '/' + f[1];
  // everything a question needs: the slices, their share of the whole, the words
  function read(c) {
    const V = c.vals.map(fr), u = c.u == null ? 'n' : c.u, sum = V.reduce(add, [0, 1]), S = V.map(v => { const n = v[0] * sum[1], d = v[1] * sum[0], g = gcd(n, d); return [n / g, d / g]; });
    const m = c.unit === '$' ? v => '$' + big(v) : v => big(v), label = v => u === '%' ? big(v[0] / v[1]) + '%' : u === 'f' ? F(v) : u === 'n' ? m(v[0] / v[1]) : '';
    return { V, S, u, sum, m, label, N: v => v[0] / v[1], total: u === 'n' ? sum[0] / sum[1] : +c.total || 0, pct: f => big(f[0] / f[1] * 100) + '%' };
  }
  function answer(c) {
    const R = read(c), [w, i, j] = c.ask || [], nm = k => c.cats[k], v = R.S.map(R.N), val = k => R.N(R.V[k]), both = j == null || !['pct', 'val', 'frac'].includes(w) ? null : add(R.S[i], R.S[j]);
    const find = t => R.V.map((x, k) => Math.abs(R.N(x) - t) < 1e-9 ? k : -1).filter(k => k >= 0);
    if (w === 'most') return nm(v.indexOf(Math.max(...v))); if (w === 'least') return nm(v.indexOf(Math.min(...v)));
    if (w === 'total') return R.m(R.N(R.sum)); if (w === 'frac') return F(both || R.S[i]);
    if (w === 'pct') return R.pct(both || R.S[i]);
    if (w === 'val') return R.u === 'n' || !R.total ? (j == null ? R.label(R.V[i]) : R.label(add(R.V[i], R.V[j]))) : R.m(R.N(both || R.S[i]) * R.total);
    if (w === 'not') return R.u === 'n' ? R.m(R.total - val(i)) : R.total ? R.m((1 - v[i]) * R.total) : big(100 - val(i)) + '%';
    if (w === 'cmp') return v[i] > v[j] ? nm(i) : v[i] < v[j] ? nm(j) : 'the same';
    if (w === 'diff') { const d = Math.abs(v[i] - v[j]) * 100; return big(d) + '%'; }
    if (w === 'same') { for (let a = 0; a < v.length; a++) for (let b = a + 1; b < v.length; b++) if (Math.abs(v[a] - v[b]) < 1e-9) return nm(a) + ' and ' + nm(b); return ''; }
    if (w === 'is') return find(R.N(fr(i))).map(nm).join(' and ');
    if (w === 'pair') { for (let a = 0; a < v.length; a++) for (let b = a + 1; b < v.length; b++) if (Math.abs(val(a) + val(b) - R.N(fr(i))) < 1e-9) return nm(a) + ' and ' + nm(b); return ''; }
    if (w === 'times') { const k = fr(j); return find(val(i) * k[0] / k[1]).map(nm).join(' and '); }
    if (w === 'whose') { const k = v.findIndex(x => Math.abs(x * R.total - i) < 1e-6); return k < 0 ? '' : nm(k); }
    if (w === 'deg') return big(v[i] * 360) + '°';
    if (w === 'than') { const d = v[i] - R.N(fr(j)); return Math.abs(d) < 1e-9 ? 'the same' : d < 0 ? 'less' : 'more'; }
    if (w === 'whole') return big(j / v[i]);
    if (w === 'each') return v.map((x, k) => `${nm(k)} ${j === 'deg' ? big(x * 360) + '°' : R.m(x * R.total)}`).join(', ');
    return '';
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { read, answer }; return; }
  root.AwsajPie = { read, answer };

  const TK = root.AwsajTK, SM = root.AwsajSM; if (!TK || !SM) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#5b6675', W = 760, H = 390, CX = 200, CY = 196, RR = 180;
  const FILL = ['#ffd8b5', '#bbd7f5', '#cdeedb', '#fff0b8', '#dccff3', '#f9cfdc', '#cfe9ee', '#e4dccb'];
  const HUE = { orange: 0, blue: 1, green: 2, yellow: 3, purple: 4, pink: 5 };
  function parse(c) {
    c = c || {}; const ok = Array.isArray(c.vals) && c.vals.length > 1 && c.vals.every(v => fr(v)[0] > 0), o = { cats: ok ? c.cats || c.vals.map((v, i) => 'ABCDEFGH'[i]) : ['A', 'B', 'C'], vals: ok ? c.vals.slice(0, 8) : ['1/2', '1/4', '1/4'], u: c.u == null ? 'n' : c.u, total: +c.total || 0, unit: c.unit || '', from: +c.from || 0, ask: ok && Array.isArray(c.ask) ? c.ask : null, fin: c.fin || null, fills: Array.isArray(c.fills) ? c.fills : null, ref: null };
    if (!ok) o.u = ''; return Object.assign(o, { hi: [], side: [], cut: 0, draw: o.ask && (o.ask[0] === 'deg' || o.ask[0] === 'each' && o.ask[2] === 'deg') ? 0 : -1, bar: null, all: false, pick: -1 });
  }

  /* ---------------- Show me: hi = the lit slices, side = the lines at the right, cut = the circle in equal parts, bar = the whole as a bar */
  const B = x => `<b>${esc(x)}</b>`, A = SM.a, FR = t => { const m = String(t).match(/^(\d+)\/(\d+)$/); return m ? `<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05;font-size:.8em;margin:0 .15em"><span>${m[1]}</span><span style="border-top:.12em solid currentColor;padding:0 .2em">${m[2]}</span></span>` : esc(t); };
  const AF = t => `<span class="dm-a"${/\//.test(t) ? ' style="display:inline-block;padding:.12em .4em .22em"' : ''}>${FR(t)}</span>`, BF = t => `<b>${FR(t)}</b>`;
  const mo = (q, svg) => { const c = [...svg.querySelectorAll('.pg-c')], h = [...svg.querySelectorAll('.pg-h')], n = [...svg.querySelectorAll('.pg-n')]; if (h.length) q.light(h); if (c.length) q.draw(c, { gap: Math.min(200, 1400 / c.length) }); if (n.length) q.appear(n, { gap: 380 }); };
  const boxed = t => esc(t).replace(/[\d.,]*\d/, m => `[[${m}]]`);   // Try it: the number as a box, its $ or % stays
  // the last step in the problem's own words (True, "Circle b)")
  function plan(s) {
    const p = plan0(s), f = s.fin; if (!p || !f) return p; const mk = t => esc(t).replace(/\[(.*?)\]/g, (m, x) => A(x)), L = p.steps[p.steps.length - 1];
    L.say = mk(f.say) + SM.end(f.why, f.echo); if (f.eq) p.eq = d => `<span class="eq-op">${esc(f.eq[0])}</span>${SM.box(f.eq[1], d)}`; L.try = false; return p;
  }
  function plan0(s) {
    if (!s.ask) return null; const R = read(s), [w, i, j] = s.ask, nm = k => s.cats[k], ans = answer(s); if (!ans) return null;
    const go = o => S => Object.assign(S, { hi: [], side: [], cut: 0, bar: null, ref: null }, o), two = j != null && ['pct', 'val', 'frac'].includes(w), hs = two ? [i, j] : [i], who = two ? `${nm(i)} and ${nm(j)}` : nm(i), v = R.S.map(R.N), L = k => R.label(R.V[k]), sh = two ? add(R.S[i], R.S[j]) : R.S[i];
    const all = s.vals.map((x, k) => k), names = ans.split(' and '), idx = names.map(n => s.cats.indexOf(n)).filter(k => k >= 0), step = (say, o, t) => ({ say, run: go(o), mo, try: t }), tot = R.m(R.total);
    const box = ans, eq = (l, t = box) => d => `<span class="eq-op">${l} =</span>${SM.box(t, d)}`.replace(/>(\d+)\/(\d+)</, (m, a, b) => '>' + FR(a + '/' + b) + '<');
    const P = (hint, e, steps) => ({ kind: w, hint, eq: e, steps });
    // Try it: the student taps the right slices (S.tp); the words name nothing the student has to find
    const tapIt = (ask, want, hint) => ({ move: true, ask, start: S => { S.tp = []; }, check: S => !S.tp.length ? 'Tap a slice.' : S.tp.length === want.length && want.every(k => S.tp.includes(k)) || (S.tp.length < want.length ? `Tap ${want.length} slices.` : hint) });
    const find = tapIt(two ? `Tap ${B(nm(i))} and ${B(nm(j))}.` : i == null ? '' : `Tap the slice with the name ${B(who)}.`, hs, 'Read the names again.');
    if (w === 'most' || w === 'least' || w === 'cmp') {
      const most = w !== 'least', by = R.u ? ` It shows ${R.u === 'f' ? FR(L(idx[0])) : esc(L(idx[0]))}.` : '', cand = w === 'cmp' ? [i, j] : all, find2 = tapIt(`Tap ${B(nm(i))} and ${B(nm(j))}.`, [i, j], 'Read the names again.');
      return P(most ? 'Look for the biggest slice.' : 'Look for the smallest slice.', eq(w === 'cmp' ? 'More' : most ? 'The most' : 'The least'), [
        step(w === 'cmp' ? `Find ${B(nm(i))} and ${B(nm(j))}.` : 'Each slice is one group. A bigger slice means more.', { hi: w === 'cmp' ? cand : [] }, w === 'cmp' ? find2 : undefined),
        step(`${w === 'cmp' ? 'Which slice is bigger?' : `Find the ${most ? 'biggest' : 'smallest'} slice.`}${by}`, { hi: idx, side: R.u ? cand.map(k => [nm(k), L(k)]) : [] }, tapIt(w === 'cmp' ? 'Which of the two slices is bigger? Tap it.' : `Tap the ${most ? 'biggest' : 'smallest'} slice.`, idx, w === 'cmp' ? 'Look at the two slices.' : `Look for a ${most ? 'bigger' : 'smaller'} slice.`)),
        step(`The ${w === 'cmp' ? 'bigger' : most ? 'biggest' : 'smallest'} slice is ${A(ans)}.` + SM.end(most ? 'The biggest slice is the biggest part of the whole.' : 'The smallest slice is the smallest part of the whole.', `${most ? 'Big' : 'Small'} slice, ${most ? 'more' : 'less'}. / It is ${ans}.`), { hi: idx, side: [['', ans, 1]] }, false)]);
    }
    if (w === 'total') { const t = all.map(k => L(k)).join(' + '); return P('Add every slice.', eq('In all'), [step('The whole circle is everyone together.', {}), step('Write the number from every slice.', { hi: all, side: all.map(k => [nm(k), L(k)]) }), step(`Add them all: ${esc(t)} = ${A(ans)}.` + SM.end('All the slices make the whole.', `Add every slice. / It is ${ans}.`), { hi: all, side: all.map(k => [nm(k), L(k)]).concat([['In all', ans, 1]]) })]); }
    if (w === 'val' && (R.u === 'n' || !R.total)) return P('Find the name, then read the number.', eq(esc(who)), [step(`Find the slice with the name ${B(who)}.`, { hi: hs }, find), step(`Read the number in it: ${two ? `${B(L(i))} and ${B(L(j))}, so ` : ''}${AF(ans)}.` + SM.end('The number tells how big the slice is.', 'Find the name. / Read the number.'), { hi: hs, side: [[who, ans, 1]] })]);
    if (w === 'frac' || (w === 'pct' && R.u !== '%')) {
      const f = F(sh), last = pre => w === 'frac' ? null : step(`${pre}Percent means out of 100. ${FR(f)} = ${A(ans)}.` + SM.end(`${sh[0]} ÷ ${sh[1]} × 100 = ${ans.replace('%', '')}.`, `Fraction first. / Then out of 100. / It is ${ans}.`), { hi: hs, side: [[who, f], ['', ans, 1]] }), fin = w === 'frac', q = fin ? 'What part of the circle is it?' : 'Write the fraction first.';
      if (R.u === 'f' && !two) return P('Read the fraction.', eq(esc(who)), [step(`Find the slice with the name ${B(who)}.`, { hi: hs }, find), step(`Read the fraction in it: ${AF(f)}.` + SM.end('The fraction tells what part of the circle it is.', 'Find the name. / Read the fraction.'), { hi: hs, side: [[who, f, 1]] })]);
      if (R.u === 'f') { const d = lcm(R.S[i][1], R.S[j][1]), t = k => R.S[k][0] * d / R.S[k][1]; return P('Make the bottom numbers the same.', eq(esc(who)), [step(`Find ${B(nm(i))} and ${B(nm(j))}.`, { hi: hs }, find), step(`Cut the circle into ${B(d)} equal parts. ${esc(nm(i))} is ${BF(t(i) + '/' + d)}. ${esc(nm(j))} is ${BF(t(j) + '/' + d)}.`, { hi: hs, cut: d, side: hs.map(k => [nm(k), t(k) + '/' + d]) }), step(`Add the parts: ${t(i)} + ${t(j)} = ${t(i) + t(j)}. Together it is ${AF(f)}.` + SM.end('Same size parts, so add how many parts.', 'Same size parts. / Add the parts.'), { hi: hs, cut: d, side: [['Together', f, 1]] })]); }
      if (!R.u) return P(q, eq(esc(who)), [step(`Find the slice with the name ${B(who)}.`, { hi: hs }, find), step(`Cut the circle into ${B(sh[1])} equal parts.`, { hi: hs, cut: sh[1] }), step(`${esc(who)} is ${B(sh[0])} of the ${sh[1]} equal parts: ${fin ? AF(f) : BF(f)}.` + (fin ? SM.end('Every part is the same size.', `${sh[0]} of ${sh[1]} equal parts.`) : ''), { hi: hs, cut: sh[1], side: [[who, f, fin]] }), last('')].filter(Boolean));
      const n = hs.reduce((a, k) => a + R.N(R.V[k]), 0), raw = `${n}/${R.total}`, less = n !== sh[0];
      return P(q, eq(esc(who)), [step(`Find the whole. Add every slice: ${B(tot)}.`, { side: all.map(k => [nm(k), L(k)]).concat([['In all', tot]]) }, { ask: `Find the whole. Add every slice: ${boxed(tot)}.` }), step(`${esc(who)} is ${B(R.m(n))} of ${esc(tot)}: ${less ? BF(raw) : fin ? AF(f) : BF(f)}.` + (fin && !less ? SM.end('It is a part of the whole.', 'Part on top. / Whole under it.') : ''), { hi: hs, side: [[who, raw, fin && !less]] }, less || !fin ? { ask: `${esc(who)} is ${boxed(R.m(n))} of ${esc(tot)}.` } : undefined), less && step(`Make it simpler. Divide both by ${B(n / sh[0])}: ${fin ? AF(f) : BF(f)}.` + (fin ? SM.end('It is a part of the whole.', 'Part on top. / Whole under it.') : ''), { hi: hs, side: [[who, raw], ['Simpler', f, fin]] }), last('')].filter(Boolean));
    }
    if (w === 'pct') return P('Add the percents.', eq(esc(who)), [step(`Find ${B(who)}.`, { hi: hs }, find), step(`${two ? `Add: ${L(i)} + ${L(j)} = ` : 'Read it: '}${A(ans)}.` + SM.end('The whole circle is 100%.', 'Find it. / Read it.'), { hi: hs, side: hs.map(k => [nm(k), L(k)]).concat(two ? [['Together', ans, 1]] : []) })]);
    if (w === 'val' || (w === 'not' && R.total && R.u !== 'n')) {
      const no = w === 'not', part = no ? add([1, 1], [-R.S[i][0], R.S[i][1]]) : sh, g = no ? all.filter(k => k !== i) : hs, name = no ? 'Not ' + nm(i) : who, small = R.u === 'f' || part[1] <= 12;
      const den = small ? part[1] : 100, num = part[0] * den / part[1], one = R.total / den, lb = R.u === '%' ? big(R.N(part) * 100) + '%' : F(part);
      return P('Find the part first. Then share the total.', eq(esc(name)), [
        step(no ? `Everyone but ${B(nm(i))}: ${R.u === '%' ? `100% − ${L(i)} = ${B(lb)}` : `1 − ${FR(L(i))} = ${BF(lb)}`}.` : `Find ${B(who)}. ${two ? `${L(i)} + ${L(j)} = ${B(lb)}.` : `It is ${BF(lb)} of the circle.`}`, { hi: g, side: [[name, lb]] }, no ? undefined : find),
        step(small ? `The whole is ${B(tot)}. Cut it into ${B(den)} equal parts: ${esc(tot)} ÷ ${den} = ${B(R.m(one))}.` : `The whole is ${B(tot)}. That is 100%. So 1% is ${esc(tot)} ÷ 100 = ${B(R.m(one))}.`, { hi: g, side: [[name, lb], ['The whole', tot], small ? ['1 part', R.m(one)] : ['1%', R.m(one)]], bar: small ? { den, num: 0, one: R.m(one) } : null }),
        step(`${small ? `Take ${num} part${num === 1 ? '' : 's'}: ` : `Take ${lb}: `}${big(num)} × ${R.m(one)} = ${A(ans)}.` + SM.end(small ? 'A slice is some equal parts of the whole.' : '1% first. Then multiply.', small ? `Cut the whole into ${den}. / Take ${num}.` : 'Find 1 percent. / Then multiply.'), { hi: g, side: [[name, lb], ['The whole', tot], [name, ans, 1]], bar: small ? { den, num, one: R.m(one) } : null })]);
    }
    if (w === 'not') { const top = R.u === 'n' ? tot : '100%'; return P('Take this slice away from the whole.', eq('Not ' + esc(nm(i))), [step(`The whole circle is ${B(top)}.${R.u === 'n' ? ' Add every slice to check.' : ''}`, { side: [['The whole', top]] }), step(`Take ${B(nm(i))} away. It is ${B(L(i))}.`, { hi: [i], side: [['The whole', top], [nm(i), '− ' + L(i)]] }), step(`${esc(top)} − ${esc(L(i))} = ${A(ans)}.` + SM.end('The other slices are the whole without this slice.', `Whole take away the slice. / It is ${ans}.`), { hi: all.filter(k => k !== i), side: [['The whole', top], [nm(i), '− ' + L(i)], ['The rest', ans, 1]] })]); }
    if (w === 'diff') { const a = v[i] >= v[j] ? i : j, b = a === i ? j : i, p = k => R.pct(R.S[k]); return P('Find both percents. Then subtract.', eq('How much more'), [step(`Find ${B(nm(i))} and ${B(nm(j))}.`, { hi: [i, j] }, tapIt(`Tap ${B(nm(i))} and ${B(nm(j))}.`, [i, j], 'Read the names again.')), R.u === 'n' ? step(`Write each as a percent of ${esc(tot)}: ${B(p(a))} and ${B(p(b))}.`, { hi: [i, j], side: [a, b].map(k => [nm(k), p(k)]) }, { ask: `Write each as a percent of ${esc(tot)}. ${esc(nm(a))}: ${boxed(p(a))}. ${esc(nm(b))}: ${boxed(p(b))}.` }) : step(`Read the percents: ${B(p(a))} and ${B(p(b))}.`, { hi: [i, j], side: [a, b].map(k => [nm(k), p(k)]) }), step(`Subtract: ${p(a)} − ${p(b)} = ${A(ans)}.` + SM.end('Take the smaller one from the bigger one.', `Subtract to find how much more. / It is ${ans}.`), { hi: [i, j], side: [a, b].map(k => [nm(k), p(k)]).concat([['More', ans, 1]]) })]); }
    if (w === 'same' || w === 'is' || w === 'pair' || w === 'times' || w === 'whose') {
      const f = x => R.label(fr(x)), k = w === 'times' ? fr(j) : null, tv = w === 'times' ? (() => { const a = R.V[i]; const n = a[0] * k[0], d = a[1] * k[1], g = gcd(n, d); return R.label([n / g, d / g]); })() : '';
      const first = { same: () => 'Look for two slices with the same number.', is: () => `Look for the slice that says ${BF(f(i))}.`, pair: () => `Look for two slices that make ${B(f(i))}.`, times: () => `${esc(nm(i))} is ${BF(L(i))}. ${j === '1/2' ? 'Half of it is' : j === '1/3' ? 'One third of it is' : `${j} times that is`} ${BF(tv)}.`, whose: () => `${B(R.m(i))} of ${B(tot)} is what part? ${esc(String(i))} ÷ ${esc(String(R.total))} = ${BF(F(((a, b) => { const g = gcd(a, b); return [a / g, b / g]; })(i, R.total)))}.` }[w]();
      const why = { same: 'The same number means the same size slice.', is: 'Every number on the graph belongs to one slice.', pair: 'Try the slices two at a time.', times: 'Find the first number. Then look for the new one.', whose: 'Write the part over the whole. Then find that slice.' }[w];
      return P('Read the number in every slice.', eq('It is'), [step(first, { hi: w === 'times' ? [i] : [], side: w === 'times' ? [[nm(i), L(i)], ['Look for', tv]] : [] }), step('Read the number in every slice.', { hi: idx, side: idx.map(q => [nm(q), L(q)]) }, tapIt({ same: 'Tap two slices with the same number.', pair: `Tap two slices that make ${B(f(i))}.`, is: `Tap ${idx.length > 1 ? `${idx.length} slices that say` : 'the slice that says'} ${BF(f(i))}.` }[w] || (idx.length > 1 ? `Tap ${idx.length} slices with that number.` : 'Tap the slice with that number.'), idx, 'Read the number in every slice.')), step(`${w === 'pair' ? `${idx.map(L).join(' + ')} = ${f(i)}. ` : ''}It is ${A(ans)}.` + SM.end(why, 'Read every slice. / Find the match.'), { hi: idx, side: idx.map(q => [nm(q), L(q)]).concat([['', ans, 1]]) }, false)]);
    }
    const cap = t => t[0].toUpperCase() + t.slice(1), Nm = k => esc(cap(nm(k))), Who = who ? esc(cap(who)) : '', cnt = n => `${n} part${n === 1 ? '' : 's'}`;
    if (w === 'than') {
      const f = fr(j), d = lcm(R.S[i][1], f[1]), n = R.S[i][0] * d / R.S[i][1], m = f[0] * d / f[1], sign = ans === 'the same' ? 'the same as' : ans + ' than';
      return P(`Find ${j} of the circle first.`, d => `<span class="eq-op">${Who} is</span>${SM.box(`${ans} than ${j}`, d)}`, [step(`Find ${B(who)}. The circle has ${B(d)} equal parts.`, { hi: hs, cut: d }, find),
        step(`${FR(j)} of ${d} parts is ${B(cnt(m))}.`, { hi: [], cut: d, ref: [i, m / d], side: [[j, cnt(m)]] }, { ask: `${FR(j)} of ${d} parts is [[${m}]] part${m === 1 ? '' : 's'}.` }),
        step(`${Who} is ${B(cnt(n))}. ${n} is ${sign} ${m}, so it is ${A(ans)} ${ans === 'the same' ? 'as' : 'than'} ${FR(j)}.` + SM.end('Count equal parts. Then compare.', `${{ '1/2': 'Half', '1/3': '1 third', '1/4': '1 fourth' }[j] || j} is ${cnt(m)}. / ${n} is ${sign} ${m}.`), { hi: hs, cut: d, ref: [i, m / d], side: [[j, cnt(m)], [who, cnt(n)], ['', `${ans} ${ans === 'the same' ? '' : 'than ' + j}`.trim(), 1]] }, { ask: `${Who} is ${cnt(n)}. ${n} is [[less|more:${ans}]] than ${m}.` })]);
    }
    if (w === 'whole') {
      const n = R.S[i][0], d = R.S[i][1], one = big(j / n), u = s.unit && s.unit !== '$' ? ' ' + s.unit : '';
      return P('Find 1 part first.', eq('In all'), [step(`Find ${B(who)}. It is ${B(j + u)}.`, { hi: hs, side: [[who, String(j)]] }, find),
        step(`Cut the circle into ${B(d)} equal parts. ${Who} is ${cnt(n)}, so 1 part is ${B(one)}.`, { hi: hs, cut: d, side: [[who, String(j)], ['1 part', one]], bar: { den: d, num: n, one } }, { ask: `The circle has ${d} equal parts. ${Who} is ${cnt(n)}, so 1 part is [[${one}]].` }),
        step(`All ${d} parts: ${d} × ${one} = ${A(ans)}${esc(u)}.` + SM.end('Every equal part has the same number.', `1 part is ${one}. / ${d} parts are ${ans}.`), { hi: all, cut: d, side: [[who, String(j)], ['1 part', one], ['In all', ans, 1]], bar: { den: d, num: d, one } })]);
    }
    if (w === 'each') {
      const d = i, deg = j === 'deg', top = deg ? 360 : R.total, m = x => deg ? big(x) + '°' : R.m(x), one = top / d, k = R.S.map(f => f[0] * d / f[1]), val = q => m(k[q] * one), rest = all.slice(1), D = q => deg ? { draw: q } : {}; if (k.some(x => x % 1)) return null;
      const ln = q => [nm(q), val(q)], how = q => `${Nm(q)}: ${k[q] === 1 ? '1 part' : `${k[q]} × ${m(one)}`} = ${B(val(q))}`;
      return P('Find 1 part first.', eq('1 part', m(one)), [step(`The whole is ${B(m(top))}. It has ${B(d)} equal parts. ${big(top)} ÷ ${d} = ${B(m(one))}, so 1 part is ${m(one)}.`, { cut: d, side: [['The whole', m(top)], ['1 part', m(one)]], ...D(0) }, { ask: `The whole is ${m(top)}. It has ${d} equal parts. ${big(top)} ÷ ${d} = ${boxed(m(one))}.` }),
        step(`${Nm(0)} is ${cnt(k[0])}: ${k[0]} × ${m(one)} = ${B(val(0))}.`, { hi: [0], cut: d, side: [['1 part', m(one)], ln(0)], ...D(1) }, { ask: `${Nm(0)} is ${cnt(k[0])}: ${k[0]} × ${m(one)} = ${boxed(val(0))}.` }),
        step(rest.map(how).join('. ') + '.', { hi: rest, cut: d, side: all.map(ln), ...D(all.length) }, false),
        step(all.map(q => `${q ? esc(nm(q)) : Nm(q)} ${A(val(q))}`).join(', ') + '.' + SM.end(`${all.map(val).join(' + ')} = ${m(top)}. That is the whole.`, 'Find 1 part first. / Then count the parts.'), { cut: d, side: all.map(q => [...ln(q), 1]), ...D(all.length) }, false)]);
    }
    if (w === 'deg') { const f = F(R.S[i]); return P('The whole circle is 360°.', eq(esc(nm(i))), [step(`Find the whole: ${all.map(L).join(' + ')} = ${B(tot)}. The whole circle is ${B('360°')}.`, { draw: i, side: [['The whole', tot], ['Circle', '360°']] }), step(`${esc(nm(i))} is ${esc(L(i))} of ${esc(tot)}. That is ${BF(f)} of the circle.`, { draw: i, side: [[nm(i), f], ['Circle', '360°']] }, { ask: `${esc(nm(i))} is ${boxed(L(i))} of ${esc(tot)}.` }), step(`${FR(f)} of 360° = ${A(ans)}. Measure ${ans} and draw the slice.` + SM.end(`360 ÷ ${R.S[i][1]}${R.S[i][0] > 1 ? ' × ' + R.S[i][0] : ''} = ${ans.replace('°', '')}.`, `The circle is 360 degrees. / This slice is ${ans.replace('°', '')}.`), { draw: i + 1, hi: [i], side: [[nm(i), f], ['Angle', ans, 1]] })]); }
    return null;
  }

  /* ---------------- drawing */
  const T = (x, y, t, s, f, o = '') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${s}" font-weight="800" fill="${f}" text-anchor="middle" dominant-baseline="central" pointer-events="none" ${o}>${esc(t)}</text>`;
  const V = (x, y, t, s, f, o) => { const m = String(t).match(/^(\d+)\/(\d+)$/); return m ? `<g ${o || ''}>${T(x, y - s * .56, m[1], s, f)}<path d="M${x - s * .62} ${y}h${s * 1.24}" stroke="${f}" stroke-width="${Math.max(2, s / 11)}"/>${T(x, y + s * .62, m[2], s, f)}</g>` : T(x, y, t, s, f, o); };
  const at = (a, r) => [CX + r * Math.sin(a * Math.PI / 180), CY - r * Math.cos(a * Math.PI / 180)];
  function pic(s) {
    const fin0 = (s.side || []).some(e => e[2]), R = read(s), deg = R.S.map(f => R.N(f) * 360), n = s.draw >= 0 && !(s.all && !fin0) ? s.draw : deg.length; let a = s.from, g = '', top = '', lit = '', hi = s.tp ? s.tp : s.pick >= 0 ? [s.pick] : s.hi || [];
    if (n < deg.length) g += `<circle cx="${CX}" cy="${CY}" r="${RR}" fill="#fff" stroke="${INK}" stroke-width="4"/><circle cx="${CX}" cy="${CY}" r="5" fill="${INK}"/><path d="M${CX} ${CY}V${CY - RR}" stroke="${INK}" stroke-width="4"/>`;
    deg.forEach((d, i) => {
      if (i >= n) { a += d; return; } const [x, y] = at(a, RR), [u, v] = at(a + d, RR), on = hi.includes(i), p = `M${CX} ${CY}L${x.toFixed(1)} ${y.toFixed(1)}A${RR} ${RR} 0 ${d > 180 ? 1 : 0} 1 ${u.toFixed(1)} ${v.toFixed(1)}Z`, mid = a + d / 2;
      g += `<path data-pt="${i}" ${on ? 'class="pg-h"' : ''} d="${p}" fill="${s.fills ? s.fills[i] === 'white' ? '#fff' : FILL[HUE[s.fills[i]] || 0] : FILL[i % 8]}" stroke="${INK}" stroke-width="3" stroke-linejoin="round" ${hi.length && !on ? 'fill-opacity=".45"' : ''}/>`; if (on) lit += `<path d="${p}" fill="none" stroke="${INK}" stroke-width="8" stroke-linejoin="round" pointer-events="none"/>`;
      const lab = s.draw >= 0 ? (d < 40 ? '' : Math.round(d * 100) / 100 + '°') : R.label(R.V[i]), rr = d < 30 ? RR * .76 : d < 60 ? RR * .68 : RR * .6, [lx, ly] = at(mid, rr), w = s.cats[i], half = Math.min(d >= 180 ? 160 : 2 * rr * Math.sin(Math.min(90, d / 2) * Math.PI / 180) * (Math.abs(Math.cos(mid * Math.PI / 180)) > .7 || d > 90 ? 1 : 1.3) + 10, 170), words = w.length > 9 && w.includes(' ') ? w.split(' ') : [w], long = Math.max(...words.map(z => z.length)), fs = Math.max(13, Math.min(21, half / (long * .62))), tall = /\//.test(lab), lh = fs * 1.08, h = words.length * lh + (lab ? (tall ? 40 : 24) : 0); let ty = ly - h / 2 + lh / 2;
      const rim = d < 22; if (rim) { const [ox, oy] = at(mid, RR * .62); top += V(ox, oy, lab || '', tall ? 14 : 16, INK) ; top += T(...at(mid, RR * .84), words.join(' ').slice(0, 9), 13, INK); }
      else { words.forEach(z => { top += T(lx, ty, z, fs, INK, s.cut ? 'paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round"' : ''); ty += lh; }); if (lab) top += V(lx, ty + (tall ? 9 : 2), lab, tall ? 17 : 21, INK); }
      a += d;
    });
    g += lit; if (s.ref) { const b = s.from + deg.slice(0, s.ref[0]).reduce((x, y) => x + y, 0), e = s.ref[1] * 360, [x, y] = at(b, RR), [u, v] = at(b + e, RR); g += `<path class="pg-n" d="M${CX} ${CY}L${x.toFixed(1)} ${y.toFixed(1)}A${RR} ${RR} 0 ${e > 180 ? 1 : 0} 1 ${u.toFixed(1)} ${v.toFixed(1)}Z" fill="none" stroke="#c2600f" stroke-width="9" stroke-dasharray="16 9" pointer-events="none"/>`; } if (s.cut) for (let i = 0; i < s.cut; i++) { const [x, y] = at(s.from + i * 360 / s.cut, RR); g += `<path class="pg-c" d="M${CX} ${CY}L${x.toFixed(1)} ${y.toFixed(1)}" stroke="${BLUE}" stroke-width="3.5" fill="none" pointer-events="none"/>`; }
    g += top;
    let S = s.side || []; if (s.pick >= 0) { const i = s.pick, f = R.S[i]; S = [[s.cats[i], R.u ? R.label(R.V[i]) : F(f)], ['Fraction', F(f)], ['Percent', (R.N(f) * 100 % 1 ? '≈ ' : '') + +(R.N(f) * 100).toFixed(1) + '%']].concat(R.total && R.u !== 'n' ? [['How many', R.m(+(R.N(f) * R.total).toFixed(2))]] : []); }
    if (s.all && s.ask && !fin0) S = [['Answer', answer(s), 1]];
    const bar = s.bar && (!s.all || fin0) ? s.bar : null, hgt = Math.min(62, (bar ? 210 : 350) / Math.max(1, S.length)), y0 = bar ? 44 : Math.max(36, CY - (S.length - 1) * hgt / 2);
    S.forEach(([l, v, fin], i) => { const y = y0 + i * hgt, c = fin ? BLUE : INK, fs = Math.min(fin ? 32 : 27, hgt * .62), z = String(v), vf = /\//.test(z) ? Math.min(23, hgt * .42) : Math.min(fs, l ? 200 / (z.length * .6) : 320 / (z.length * .6)); g += `<g class="${i === S.length - 1 ? 'pg-n' : ''}">` + (fin ? `<rect x="${l ? 418 : 430}" y="${y - hgt * .46}" width="${l ? 330 : 310}" height="${hgt * .92}" rx="10" fill="#eaf3fc" stroke="${BLUE}" stroke-width="3"/>` : '') + (l ? T(515, y, l, Math.min(fs, 24, 180 / (l.length * .58)), fin ? BLUE : GREY) : '') + V(l ? 670 : 585, y, z, vf, c) + '</g>'; });
    if (bar) { const x0 = 420, w = 326 / bar.den, y = 270; for (let i = 0; i < bar.den; i++) g += `<rect class="${bar.num ? '' : 'pg-n'}" x="${x0 + i * w}" y="${y}" width="${w}" height="58" fill="${i < bar.num ? '#ffd8b5' : '#fff'}" stroke="${INK}" stroke-width="3"/>` + (w > bar.one.length * 9 ? T(x0 + (i + .5) * w, y + 30, bar.one, Math.min(26, w / (bar.one.length * .62)), i < bar.num ? '#b85a14' : INK) : i ? '' : T(x0 + 163, y + 82, `1 part = ${bar.one}`, 22, INK)); }
    return { g, w: S.length || bar ? W : 2 * CX };
  }

  /* ---------------- the tool */
  const def = {
    key: 'piegraph', title: 'Pie graph', icon: '◔', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-piegraph', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init: cfg => parse(cfg),
    fix(ctx) { ctx.s.hi = ctx.s.hi || []; if (ctx.s.pick == null) ctx.s.pick = -1; },
    hideAnswer: cfg => Object.assign({}, cfg),
    controls(ctx) { const s = ctx.s; return [{ t: 'btn', k: 'again', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const z = JSON.parse(ctx.start || 'null') || parse(ctx.cfg); Object.keys(z).forEach(k => { if (k !== 'ink') s[k] = z[k]; }); s.all = false; } }]; },
    shows(ctx) { return ctx.s.vals.map(String); },
    demo(ctx) { const s0 = JSON.parse(ctx.start || 'null'); return s0 && s0.ask ? SM.demo(ctx, plan(s0)) : null; },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    answer(ctx, on) { ctx.s.all = !!on; if (on) ctx.s.pick = -1; },
    draw(ctx) { const p = pic(ctx.s); ctx.v.box.innerHTML = `<svg viewBox="0 0 ${p.w} ${H}" xmlns="${NS}" role="img" aria-label="Pie graph">${p.g}</svg>`; size(ctx, p.w, H); },
    mount(ctx) { if (root.AwsajW1 && root.AwsajW1.gestures) root.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-pt]',
    partLabel: (ctx, el) => ctx.s.cats[+el.dataset.pt] || '',
    tap(ctx, el) { TK.closePops(); const s = ctx.s, e = el.closest && el.closest('[data-pt]'); if (!e || s.all) return; const i = +e.dataset.pt; if (s.tp) return ctx.act(() => { s.tp = s.tp.includes(i) ? s.tp.filter(k => k !== i) : s.tp.concat(i); });
      return ctx.act(() => { s.pick = s.pick === i ? -1 : i; if (s.draw >= 0) s.draw = Math.max(s.draw, i + 1); }); },
    summary: ctx => { const s = ctx.s; return { cats: s.cats, vals: s.vals, ask: s.ask, answer: s.ask ? answer(s) : '', pick: s.pick }; },
    help: [{ demo: 'tap', say: 'Tap a slice to see its fraction and percent.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Ask "What does the whole circle show?"', 'Bigger slice, more. Smaller slice, less.', 'The whole is 1, or 100%, or 360°.'],
    coach: [HELPBTN],
    parse, plan, answerOf: answer,
  };
  TK.define(def);
  root.LESSON_TOOLS_EXTRA = Object.assign(root.LESSON_TOOLS_EXTRA || {}, { piegraph: ['◔ Pie graph', c => TK.open('piegraph', c)] });
})(typeof window !== 'undefined' ? window : globalThis);
