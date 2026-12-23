/* Kit tool: uscoins (US coins and bills; Tim 23 Dec picked "Build all 4", mockup mw4k-in-player/8-new-tools-mockups.png).
   Why it was made: the Coins tool has dirhams and riyals only, and about 80 MW4K sheets use US money.
   Set-ups (all amounts in cents):
     { k: 'uscoins', coins: [25, 25, 10, 5, 1, 500] }   count the money: the most first, count on
     { k: 'uscoins', coins: [10] }                      one coin or bill: its name and its value
     { k: 'uscoins', make: 5815 }                       build $58.15: bills for the dollars, coins for the cents, then the words
     { k: 'uscoins', cmp: [319, 322] }                  compare: the dollars first, then the cents
     { k: 'uscoins', add: [3625, 2192] }                add: dollars, then cents, 100¢ makes $1
     { k: 'uscoins', change: [1000, 650] }              paid, cost: count up from the cost to the money paid
   Our own plain drawings (round coins in their real order of size, green bills), never pictures of real money.
   Free use (Try it): + a coin or bill from the row, tap one on the picture to take it away; the total counts on in blue. */
(function () {
  'use strict';
  const TK = window.AwsajTK, SM = window.AwsajSM; if (!TK || !SM) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#5b6675', GOLD = '#C98A00', OR = '#b85a14', GR = '#1f7a3d';
  const KIND = [10000, 5000, 2000, 1000, 500, 100, 50, 25, 10, 5, 1];
  const NAME = { 50: ['half dollar', 'half dollars'], 25: ['quarter', 'quarters'], 10: ['dime', 'dimes'], 5: ['nickel', 'nickels'], 1: ['penny', 'pennies'] };
  const LOOK = { 50: 'It is the biggest coin here. It is silver.', 25: 'It is big and silver.', 10: 'It is silver. It is the smallest coin.', 5: 'It is silver. It is bigger than a dime.', 1: 'It is brown, not silver.' };
  const R = { 50: 50, 25: 42, 10: 31, 5: 37, 1: 33 }, BW = 118, BH = 58; let W = 760;   // W: the picture's width, picked to fit the room (def.draw)
  const sum = L => L.reduce((a, b) => a + b, 0);
  const big = n => String(n).replace(/\B(?=(\d{3})+$)/g, ',');
  // 66¢, $5, $5.25 (cents: always with two decimals, for sums of dollars and cents)
  const M = (c, cents) => c < 100 && !cents ? c + '¢' : '$' + big(Math.floor(c / 100)) + (c % 100 || cents ? '.' + String(c % 100).padStart(2, '0') : '');
  const nm = (v, n) => v >= 100 ? `${M(v)} bill${n === 1 ? '' : 's'}` : NAME[v][n === 1 ? 0 : 1];
  const greedy = c => { const L = []; KIND.forEach(k => { while (c >= k) { L.push(k); c -= k; } }); return L; };
  const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' '), TENS = ' ten twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
  const word = n => n < 20 ? ONES[n] : n < 100 ? TENS[Math.floor(n / 10)] + (n % 10 ? '-' + ONES[n % 10] : '') : n < 1000 ? ONES[Math.floor(n / 100)] + ' hundred' + (n % 100 ? ' ' + word(n % 100) : '') : word(Math.floor(n / 1000)) + ' thousand' + (n % 1000 ? ' ' + word(n % 1000) : '');
  const words = c => { const d = Math.floor(c / 100), e = c % 100, w = [d || !e ? `${word(d)} dollar${d === 1 ? '' : 's'}` : '', e ? `${word(e)} cent${e === 1 ? '' : 's'}` : ''].filter(Boolean).join(' and '); return w[0].toUpperCase() + w.slice(1); };
  const ok = v => Array.isArray(v) && v.length && v.every(x => KIND.includes(Math.round(+x)));
  const c2 = v => Array.isArray(v) && v.length === 2 && v.every(x => +x >= 0 && isFinite(+x)) ? v.map(x => Math.round(+x)) : null;

  // n: how many of the items are counted; from: the first of this step's items; sh: which parts of a step show
  function parse(c) {
    c = c || {}; const o = { mode: 'free', items: [], n: 0, from: 0, sh: 0, all: false };
    if (ok(c.coins)) return Object.assign(o, { mode: c.coins.length === 1 ? 'one' : 'count', items: c.coins.map(x => Math.round(+x)).sort((a, b) => b - a) });
    if (+c.make > 0) return Object.assign(o, { mode: 'make', a: Math.round(+c.make), items: greedy(Math.round(+c.make)) });
    const p = c2(c.cmp), q = c2(c.add), r = c2(c.change);
    if (p) return Object.assign(o, { mode: 'cmp', a: p[0], b: p[1] });
    if (q) return Object.assign(o, { mode: 'add', a: q[0], b: q[1] });
    if (r && r[0] > r[1]) return Object.assign(o, { mode: 'change', a: r[0], b: r[1], items: upTo(r[1], r[0]) });
    return o;
  }
  // the money that goes from the cost up to the money paid: coins up to the next dollar, then bills, small ones first
  function upTo(cost, paid) { const d = paid - cost, up = Math.min(d, (100 - cost % 100) % 100); return greedy(up).reverse().concat(greedy(d - up).reverse()); }
  const runs = (L, at) => L.map(v => (at += v));
  const cents = s => s.a % 100 || s.b % 100;

  /* ---------------- Show me */
  const B = x => `<b>${esc(x)}</b>`, A = SM.a;
  const ring = (from, to) => (q, svg) => { const g = [...svg.querySelectorAll('.us-i')].slice(from, to), t = [...svg.querySelectorAll('.us-r')].slice(from, to); if (g.length) q.ring(g, { gap: Math.min(520, 2600 / g.length) }); if (t.length) q.appear(t, { gap: Math.min(420, 2000 / t.length), with: true }); q.fade([...svg.querySelectorAll('.us-new')]); };
  const come = (q, svg) => { const g = [...svg.querySelectorAll('.us-new')]; q.appear(g, { gap: Math.min(320, 1800 / Math.max(1, g.length)) }); };
  const join = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  // the items in 1 to 4 groups: one kind of money each, the smallest kinds together when there are more
  function groups(L) {
    const g = []; L.forEach((v, i) => { const e = g[g.length - 1]; if (e && e.v[0] === v) e.to = i + 1; else g.push({ v: [v], from: i, to: i + 1 }); });
    while (g.length > 4) { let k = 0, best = 1e9; for (let i = 0; i + 1 < g.length; i++) { const n = g[i + 1].to - g[i].from; if (n < best || (n === best && i)) { best = n; k = i; } } g[k].v = g[k].v.concat(g[k + 1].v); g[k].to = g[k + 1].to; g.splice(k + 1, 1); }
    return g;
  }
  const bx = t => esc(t).replace(/[\d,]+(\.\d+)?/, m => `[[${m}]]`);   // Try it: the number as a box, its $ or ¢ stays
  // Try it: put in money until it makes the amount (any coins or bills that make it are right)
  const build = (ask, want, kinds, at, f) => ({ move: true, ask, start: S => { S.tp = []; S.tk = kinds.filter(k => k <= want).slice(0, 5); S.ta = at; }, check: S => { const t = sum(S.tp); return t === want || (!t ? 'Tap the money to add it.' : `You are at ${f(at + t)}. ${t > want ? 'That is too much. Tap one to take it away.' : 'Add more.'}`); } });
  const COIN = [50, 25, 10, 5, 1], BILL = [10000, 5000, 2000, 1000, 500, 100];
  const bills = d => { const L = BILL.filter(k => k <= d); return L.length > 5 ? L.filter(k => k !== 5000) : L; };
  function plan(s) {
    const L = s.items, go = o => S => Object.assign(S, o);
    if (s.mode === 'one') { const v = L[0], n = nm(v, 1); return { kind: 'one', eq: d => `<span class="eq-op">This ${v >= 100 ? 'bill' : 'coin'} =</span>${SM.box(M(v), d)}`, hint: v >= 100 ? 'Read the number.' : 'Look at the size and the color.', steps: [
      { say: v >= 100 ? 'Look at the number on the bill.' : `Look at the coin. ${LOOK[v]}`, run: go({ sh: 1 }) },
      { say: v >= 100 ? `The number says ${B(String(v / 100))}. It is a ${B(n)}.` : `It is a ${B(n)}.`, run: go({ sh: 2 }), try: v >= 100 ? undefined : { ask: `This coin is a [[penny|nickel|dime|quarter${v === 50 ? '|half dollar' : ''}:${n}]].`, hint: 'Look at the size and the color.' } },
      { say: `A ${esc(n)} is worth ${A(M(v))}.` + SM.end(v >= 100 ? 'The number on a bill tells its value.' : 'A small coin can be worth more than a big one. Learn each value.', v >= 100 ? `The bill is ${M(v)}.` : `A ${n} is ${v} cent${v === 1 ? '' : 's'}.`), run: go({ sh: 3, n: 1 }) }] }; }
    if (s.mode === 'count') {
      const t = sum(L), r = runs(L, 0), G = groups(L), few = L.length <= 6, c = L.some(v => v >= 100) && L.some(v => v < 100);
      const steps = [{ say: G.length === 1 ? `These are all ${B(nm(L[0], 2))}. Each one is ${B(M(L[0]))}.` : 'Put the money in order. The most goes first.', run: go({ n: 0, from: 0, sh: 1 }), mo: come }];
      G.forEach((g, i) => { const seen = r.slice(g.from, g.to), last = i === G.length - 1, many = g.v.map(v => nm(v, L.filter(x => x === v).length)), sh = seen.map(x => M(x)), list = sh.length > 8 ? sh.slice(0, 3).concat('…', sh.slice(-2)) : sh;
        const head = `${i ? 'Count on' : 'Count'} the ${esc(join(many))}: `;
        steps.push({ say: last ? head + (list.length > 1 ? list.slice(0, -1).map(esc).join(', ') + ', ' : '') + A(M(t)) + '.' + SM.end(G.length > 1 ? 'Start with the most money. Then count on.' : `Every ${nm(L[0], 1)} is ${M(L[0])}, so count by ${M(L[0])}.`, `${G.length > 1 ? 'The most goes first. / ' : ''}Count on. / It is ${M(t)}.`) : head + list.map(B).join(', ') + '.', run: go({ n: g.to, from: g.from, sh: last ? 2 : 1 }), mo: ring(g.from, g.to), try: { ask: `${head}${list.slice(0, -1).map(esc).concat(bx(M(r[g.to - 1]))).join(', ')}.` } }); });
      if (steps.length > 6) return null;
      return { kind: 'count', eq: d => few && !c ? L.map(v => SM.y(M(v))).join('<span class="eq-op">+</span>') + `<span class="eq-op">=</span>${SM.box(M(t), d)}` : `<span class="eq-op">All the money =</span>${SM.box(M(t), d)}`, hint: 'What is worth the most?', steps };
    }
    if (s.mode === 'make') {
      const d = Math.floor(s.a / 100) * 100, e = s.a % 100, k = L.filter(v => v >= 100).length, line = (X, t) => X.length > 1 ? `${X.map(v => M(v)).join(' + ')} = ${t}` : t;
      return { kind: 'make', eq: () => `<span class="eq-op"><span style="color:${GR}">$${big(d / 100)}</span>.<span style="color:${OR}">${String(e).padStart(2, '0')}</span></span>`, hint: 'Which bill is the biggest that fits?', steps: [
        { say: `Read ${B(M(s.a, true))}. Dollars are left of the dot. Cents are right of it.`, run: go({ n: 0, from: 0, sh: 0 }) },
        d && { say: `Bills make the dollars. ${esc(line(L.slice(0, k), M(d)))}.`, run: go({ n: k, from: 0, sh: 1 }), mo: come, try: build(`Put in bills to make ${B(M(d))}.`, d, bills(d), 0, v => M(v)) },
        e && { say: `Coins make the cents. ${esc(line(L.slice(k), M(e)))}.`, run: go({ n: L.length, from: k, sh: 1 }), mo: come, try: build(`Put in coins to make ${B(M(e))}.`, e, COIN, 0, v => M(v)) },
        { say: `Say it: <b style="color:${BLUE}">${words(s.a)}</b>.` + SM.end(e && d ? 'Bills are for the dollars. Coins are for the cents.' : e ? 'Less than 1 dollar: use only coins.' : 'No cents, so use only bills.', words(s.a).split(' and ').join(' / and ') + '.'), run: go({ n: L.length, from: 0, sh: 2 }) }] };
    }
    if (s.mode === 'cmp') {
      const D = [s.a, s.b].map(v => Math.floor(v / 100)), C = [s.a % 100, s.b % 100], sg = s.a > s.b ? '>' : s.a < s.b ? '<' : '=', f = v => M(v, cents(s)), same = D[0] === D[1];
      const end = `${esc(f(s.a))} ${A(sg)} ${esc(f(s.b))}.` + SM.end(same && s.a !== s.b ? 'The dollars are the same, so the cents decide.' : same ? 'The dollars and the cents are the same.' : 'More dollars is more money. The cents do not change it.', sg === '=' ? 'They are the same.' : `${f(s.a)} is ${sg === '>' ? 'more' : 'less'} / than ${f(s.b)}.`);
      return { kind: 'cmp', eq: d => `${SM.y(f(s.a))}${SM.box(sg, d)}${SM.y(f(s.b))}`, hint: 'Compare the dollars first.', steps: [
        { say: 'Show both amounts with bills and coins.', run: go({ sh: 1 }), mo: come },
        { say: `Dollars first: ${B('$' + D[0])} and ${B('$' + D[1])}. ${same ? 'They are the same.' : `$${Math.max(...D)} is more.`}`, run: go({ sh: 2 }), try: { ask: `Dollars first: ${B('$' + D[0])} and ${B('$' + D[1])}. [[The same|Not the same:${same ? 'The same' : 'Not the same'}]]` } },
        same && { say: `Now the cents: ${B(C[0] + '¢')} and ${B(C[1] + '¢')}. ${C[0] === C[1] ? 'They are the same.' : `${Math.max(...C)}¢ is more.`}`, run: go({ sh: 3 }), try: C[0] === C[1] ? undefined : { ask: `Now the cents. Which is more? [[${C[0]}¢|${C[1]}¢:${Math.max(...C)}¢]]` } },
        { say: end, run: go({ sh: 4 }) }] };
    }
    if (s.mode === 'add') {
      const D = [s.a, s.b].map(v => Math.floor(v / 100)), C = [s.a % 100, s.b % 100], d = D[0] + D[1], c = C[0] + C[1], t = s.a + s.b, f = v => M(v, cents(s));
      return { kind: 'add', eq: x => `${SM.y(f(s.a))}<span class="eq-op">+</span>${SM.y(f(s.b))}<span class="eq-op">=</span>${SM.box(f(t), x)}`, hint: 'Add the dollars first.', steps: [
        { say: 'Show both amounts with bills and coins.', run: go({ sh: 1 }), mo: come },
        { say: `Add the dollars: $${big(D[0])} + $${big(D[1])} = ${B('$' + big(d))}.`, run: go({ sh: 2 }), try: { ask: `Add the dollars: $${big(D[0])} + $${big(D[1])} = $[[${big(d)}]].` } },
        !!c && { say: `Add the cents: ${C[0]}¢ + ${C[1]}¢ = ${B(c + '¢')}.${c >= 100 ? ` 100¢ is $1, so ${c}¢ = ${B(M(c, true))}.` : ''}`, run: go({ sh: 3 }), try: { ask: `Add the cents: ${C[0]}¢ + ${C[1]}¢ = [[${c}]]¢.` } },
        { say: `${c ? `$${big(d)} + ${M(c, c >= 100)} = ` : 'The total is '}${A(f(t))}.` + SM.end(c >= 100 ? '100 cents make 1 dollar.' : 'Dollars go with dollars. Cents go with cents.', `Add the dollars. / Add the cents. / It is ${f(t)}.`), run: go({ sh: 4 }) }].filter(Boolean) };
    }
    if (s.mode === 'change') {
      const t = s.a - s.b, cs = s.a % 100 || s.b % 100, f = v => s.a < 100 ? v + '¢' : M(v, cs), k = L.filter((v, i) => v < 100).length, r = runs(L, s.b), n = L.length, coin = sum(L.slice(0, k)), bill = sum(L.slice(k));
      return { kind: 'change', eq: x => `${SM.y(f(s.a))}<span class="eq-op">−</span>${SM.y(f(s.b))}<span class="eq-op">=</span>${SM.box(f(t), x)}`, hint: `Start at ${f(s.b)}. Count up.`, steps: [
        { say: `Start at ${B(f(s.b))}. Count up to ${B(f(s.a))}.`, run: go({ n: 0, from: 0, sh: 1 }) },
        !!k && { say: `${bill ? 'Coins first, to the next dollar' : 'Add coins'}: ${esc(r.slice(0, k).map(f).join(', '))}. That is ${B(M(coin))}.`, run: go({ n: k, from: 0, sh: 1 }), mo: ring(0, k), try: build(`Start at ${B(f(s.b))}. Add coins to get to ${B(f(s.b + coin))}.`, coin, COIN, s.b, f) },
        !!bill && { say: `${k ? 'Now bills' : 'Add bills'}: ${esc(r.slice(k).map(f).join(', '))}. That is ${B(M(bill))}.`, run: go({ n, from: k, sh: 1 }), mo: ring(k, n), try: build(`You are at ${B(f(s.b + coin))}. Add bills to get to ${B(f(s.a))}.`, bill, bills(bill), s.b + coin, f) },
        { say: `${coin && bill ? `${M(bill)} + ${M(coin)} = ` : 'The money we added is '}${A(f(t))}.` + SM.end(`${f(s.b)} and ${f(t)} make ${f(s.a)}.`, `Start at the small amount. / Count up. / It is ${f(t)}.`), run: go({ n, from: n, sh: 2 }) }].filter(Boolean) };
    }
    return null;
  }

  /* ---------------- drawing */
  const T = (x, y, t, s, f, o = '') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${s}" font-weight="800" fill="${f}" text-anchor="middle" dominant-baseline="central" pointer-events="none" ${o}>${esc(t)}</text>`;
  const wide = v => v >= 100 ? BW : R[v] * 2;
  // one coin or bill, its middle at x, y
  function money(v, x, y, k = 1, a = '', t = '') {
    if (v >= 100) { const w = BW * k, h = BH * k; return `<g ${a}><rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="6" fill="#cfe8d3" stroke="${INK}" stroke-width="3"/><rect x="${x - w / 2 + 7 * k}" y="${y - h / 2 + 7 * k}" width="${w - 14 * k}" height="${h - 14 * k}" rx="3" fill="none" stroke="#5d9c6c" stroke-width="2"/>${T(x, y + 1, M(v), 28 * k, '#12451f')}</g>`; }
    const r = R[v] * k, cop = v === 1; return `<g ${a}><circle cx="${x}" cy="${y}" r="${r}" fill="${cop ? '#e3a77c' : '#dfe4ea'}" stroke="${INK}" stroke-width="3"/><circle cx="${x}" cy="${y}" r="${r - 5.5 * k}" fill="none" stroke="${cop ? '#a8642f' : '#8d97a3'}" stroke-width="1.6"/>${T(x, y + 1, t || v + '¢', (v === 10 ? 22 : 25) * k, INK)}</g>`;
  }
  const plate = (x, y, w, t, f = BLUE, bg = '#eaf3fc') => `<g class="us-new"><rect x="${x - w / 2}" y="${y - 26}" width="${w}" height="52" rx="12" fill="${bg}" stroke="${f}" stroke-width="3"/>${T(x, y + 1, t, 28, f)}</g>`;
  // a row (or rows) of money with the running total under each; at: where the count starts
  function line(L, s, y0, o) {
    const rows = [[]]; let w = 0; const gap = L.length > 8 ? 12 : 20, room = W - 30;
    L.forEach((v, i) => { const x = Math.max(wide(v), 74) + gap; if (w + x > room && rows[rows.length - 1].length) { rows.push([]); w = 0; } rows[rows.length - 1].push([v, i, x]); w += x; });
    const run = runs(L, o.at || 0), named = !o.noNames, H = (named ? 34 : 8) + 104 + 44; let g = '';
    rows.forEach((row, j) => { let x = (W - row.reduce((a, r) => a + r[2], 0)) / 2; const y = y0 + j * H + (named ? 34 : 8) + 52; let k = 0;
      while (k < row.length) { const v = row[k][0]; let e = k, x2 = x; while (e < row.length && row[e][0] === v) x2 += row[e++][2]; if (named && v < 100 && !(o.hide && row[k][1] >= s.n)) g += T((x + x2) / 2, y - 68, nm(v, e - k), 20, GREY);
        for (; k < e; k++) { const [vv, i, ww] = row[k], cx = x + ww / 2, on = i < s.n, now = on && i >= s.from; x += ww;
          if (o.hide && !on) continue;
          g += money(vv, cx, y, 1, `class="us-i${o.hide ? (now ? ' us-new' : '') : s.n ? '' : ' us-new'}" data-pt="${i}"`);
          if (on && !o.noRun) g += `<g class="us-r"><path d="M${cx} ${y + 54}v12" stroke="${BLUE}" stroke-width="4"/>${T(cx, y + 84, o.f ? o.f(run[i]) : M(run[i]), run[i] >= 1000 ? 22 : 26, BLUE)}</g>`; } } });
    return { g, h: rows.length * H };
  }
  // an amount as kinds with "× n", in one short row: x0 the left side
  function pack(c, x0, y, k, on) {
    const L = c.length ? c : greedy(c), G = []; L.forEach(v => { const e = G[G.length - 1]; if (e && e[0] === v) e[1]++; else G.push([v, 1]); });
    const ws = G.map(([v, n]) => (v >= 100 ? 84 : 62) * k + (n > 1 ? 40 : 6) + 10), t = ws.reduce((a, b) => a + b, 0), z = Math.min(1, (W - x0 - 12) / Math.max(1, t)); let x = x0, g = '';
    G.forEach(([v, n], i) => { const kk = k * z, w = (v >= 100 ? 84 : 62) * kk, dim = on === 'd' ? v < 100 : on === 'c' ? v >= 100 : false; g += `<g class="us-new" ${dim ? 'opacity=".28"' : ''}>` + money(v, x + w / 2, y, kk * (v >= 100 ? 0.7 : 0.72)) + (n > 1 ? T(x + w + 20 * z, y, '×' + n, 25 * z, INK) : '') + '</g>'; x += ws[i] * z; });
    return g || T(x0 + 40, y, '0', 28, INK);
  }
  // Try it: the money put in so far, and the coins or bills to pick from (tap one to add it, tap it again above to take it away)
  function tray(s) {
    const L = s.tp, f = v => s.a < 100 ? v + '¢' : M(v, s.mode === 'change' && cents(s)), r = L.length ? line(L, { n: L.length, from: L.length }, 0, { at: s.ta, f, noNames: true }) : { g: T(W / 2, 60, 'Tap the money to add it', 26, GREY), h: 116 }, y = r.h + 66, w = Math.min(136, (W - 16) / s.tk.length), x0 = (W - w * s.tk.length) / 2;
    return { g: r.g.replace(/data-pt="/g, 'data-pt="p') + s.tk.map((v, i) => `<g data-pt="a${v}" style="cursor:pointer"><rect x="${x0 + i * w + 5}" y="${y - 54}" width="${w - 10}" height="108" rx="14" fill="#f3f8fe" stroke="${BLUE}" stroke-width="3" stroke-dasharray="9 6"/>${money(v, x0 + (i + .5) * w, y, v >= 100 ? Math.min(1, (w - 26) / BW) : Math.min(1, (w - 22) / (2 * R[v])))}</g>`).join(''), H: y + 60 };
  }
  function pic(s) {
    const m = s.mode; let g = '', H = 260; if (s.tp) return tray(s);
    if (m === 'one') { const v = s.items[0], sh = s.all ? 3 : s.sh; g = money(v, W / 2 - (W < 700 ? 40 : 0), 120, 1.7, '', v < 100 && sh < 3 ? '?' : ''); if (sh >= 2) g += `<g class="us-new">${T(W / 2, 250, 'A ' + nm(v, 1), 32, INK)}</g>`; if (sh >= 3) g += plate(W - 80, 120, 130, M(v)); return { g, H: 280 }; }
    if (m === 'count' || m === 'free') {
      const L = s.items; if (!L.length) return { g: T(W / 2, 110, 'Add coins and bills', 28, GREY), H: 220 };
      const S = s.all || m === 'free' ? { n: L.length, from: L.length } : s, r = line(L, S, 0, {}), t = sum(L), done = s.all || m === 'free' || s.sh === 2; g = r.g; H = r.h;
      if (done) { g += plate(W / 2, H + 36, t < 100 ? 280 : 210, t < 100 ? `${t}¢ = ${M(t, true)}` : M(t)); } H += 72; return { g, H };
    }
    if (m === 'make') { const S = s.all ? { n: s.items.length, from: s.items.length } : s, r = line(s.items, S, 0, { hide: true, noRun: true }); g = r.g; H = r.h - 30;
      if (s.sh === 2 || s.all) { const w = words(s.a); g += T(W / 2, H + 22, w, Math.min(30, W * 1.7 / w.length), BLUE, 'class="us-new"'); } return { g, H: H + 50 }; }
    if (m === 'cmp' || m === 'add') {
      const sh = s.all ? 4 : s.sh, on = sh === 2 ? 'd' : sh === 3 ? 'c' : '', f = v => M(v, cents(s)), slim = W < 700, x0 = slim ? 150 : 178, two = slim && [s.a, s.b].some(v => v >= 100) && cents(s), h = two ? 150 : 96, Y = 2 * (h + 12) + 34;
      [s.a, s.b].forEach((v, i) => { const lit = m === 'cmp' && sh === 4 && v === Math.max(s.a, s.b) && s.a !== s.b, y = 8 + i * (h + 12) + h / 2, t = greedy(v), d = t.filter(x => x >= 100), e = t.filter(x => x < 100); g += `<rect x="4" y="${y - h / 2}" width="${W - 8}" height="${h}" rx="12" fill="${lit ? '#eaf3fc' : '#fff'}" stroke="${lit ? BLUE : '#c9d2dc'}" stroke-width="${lit ? 4 : 2.5}"/>` + T(slim ? 76 : 88, y, f(v), f(v).length > 6 ? 26 : 34, INK) + (!sh ? '' : two ? (d.length ? pack(d, x0, y - 37, 1, on) : '') + (e.length ? pack(e, x0, y + 34, 1, on) : '') : pack(v, x0, y, 1, on)); });
      if (m === 'cmp' && sh === 4) g += plate(W / 2, Y, 330, `${f(s.a)} ${s.a > s.b ? '>' : s.a < s.b ? '<' : '='} ${f(s.b)}`);
      if (m === 'add') { const D = Math.floor(s.a / 100) + Math.floor(s.b / 100), c = s.a % 100 + s.b % 100, z = W / 760, put = (x, k, t, f0, bg) => plate(x * z, Y, k * z, t, f0, bg).replace(/font-size="28"/, `font-size="${Math.min(28, k * z / (t.length * .64))}"`);
        if (sh >= 2) g += c ? put(130, 170, '$' + big(D), GR, '#eaf6ec') : put(380, 220, '$' + big(D), GR, '#eaf6ec'); if (sh >= 3 && c) g += T(236 * z, Y, '+', 34, INK) + put(370, 220, c >= 100 ? `${c}¢ = ${M(c, true)}` : c + '¢', OR, '#fff1e4'); if (sh >= 4 && c) g += T(504 * z, Y, '=', 34, INK) + put(630, 210, f(s.a + s.b), BLUE, '#eaf3fc'); }
      return { g, H: Y + 32 };
    }
    if (m === 'change') {
      const S = s.all ? { n: s.items.length, from: s.items.length } : s, cs = s.a % 100 || s.b % 100, f = v => s.a < 100 ? v + '¢' : M(v, cs), r = line(s.items, S, 62, { hide: true, at: s.b, f });
      g = plate(112, 32, 200, 'Start ' + f(s.b), OR, '#fff1e4').replace('us-new', '') + `<path d="M222 32H${W - 246}" stroke="${GREY}" stroke-width="4" stroke-dasharray="9 7"/><path d="M${W - 246} 20l22 12l-22 12z" fill="${GREY}"/>` + plate(W - 112, 32, 200, 'Stop ' + f(s.a), INK, '#fff').replace('us-new', '') + r.g; H = 62 + r.h;
      if (s.sh === 2 || s.all) g += plate(W / 2, H + 32, 330, `${f(s.b)} + ${f(s.a - s.b)} = ${f(s.a)}`); return { g, H: H + 64 };
    }
    return { g, H };
  }

  /* ---------------- the tool */
  const ADD = [1, 5, 10, 25, 100, 500, 1000, 2000];
  const def = {
    key: 'uscoins', title: 'US coins and bills', icon: '¢', place: 'tab', kit: 'Count', headH: 0, winId: 'p-uscoins', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init: cfg => parse(cfg),
    fix(ctx) { const s = ctx.s; s.items = s.items || []; },
    hideAnswer: cfg => Object.assign({}, cfg),
    controls(ctx) {
      const s = ctx.s, can = s.mode === 'free' || s.mode === 'count' || s.mode === 'one';
      return (can ? ADD.map(v => ({ t: 'btn', k: 'a' + v, label: 'Add a ' + nm(v, 1), html: '+ ' + M(v), run: () => { if (s.items.length >= 24) return ctx.toast('That is a lot of money. Take some away first.'); s.items = s.items.concat(v).sort((a, b) => b - a); s.mode = 'free'; } })) : [])
        .concat([{ t: 'btn', k: 'clear', label: 'Clear the money', ic: 'trash-2', opt: true, run: () => { s.items = []; s.mode = 'free'; } },
          { t: 'btn', k: 'again', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const z = JSON.parse(ctx.start || 'null') || parse(ctx.cfg); Object.keys(z).forEach(k => { if (k !== 'ink') s[k] = z[k]; }); s.all = false; } }]);
    },
    shows(ctx) { const s = ctx.s; return [s.a != null ? M(s.a) : M(sum(s.items))]; },
    demo(ctx) { const s0 = JSON.parse(ctx.start || 'null'); return s0 && s0.mode !== 'free' ? SM.demo(ctx, plan(s0)) : null; },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    answer(ctx, on) { ctx.s.all = !!on; },
    draw(ctx) { let best = 0, w0 = 760; const h = ctx.v.host, a = h.clientWidth || 760, b = h.clientHeight || 400; [760, 660, 560, 470].forEach(w => { W = w; const k = Math.min(a / w, b / pic(ctx.s).H); const kk = k * (w === ctx._usW ? 1.3 : 1); if (kk > best * 1.04) { best = kk; w0 = w; } }); W = ctx._usW = w0; const p = pic(ctx.s); ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${Math.round(p.H)}" xmlns="${NS}" role="img" aria-label="US coins and bills">${p.g}</svg>`; size(ctx, W, Math.round(p.H)); },
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-pt]',
    partLabel: (ctx, el) => { const q = el.dataset.pt, t = ctx.s.tp, v = t ? (q[0] === 'a' ? +q.slice(1) : t[+q.slice(1)]) : ctx.s.items[+q]; return v ? (t ? (q[0] === 'a' ? 'Add a ' : 'Take away a ') : '') + nm(v, 1) : ''; },
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, e = el.closest && el.closest('[data-pt]'); if (e && s.tp) { const q = e.dataset.pt; if (q[0] === 'a' && s.tp.length >= 14) return ctx.toast('That is a lot of money. Take some away first.');
        return ctx.act(() => { if (q[0] === 'a') s.tp = s.tp.concat(+q.slice(1)); else s.tp = s.tp.filter((v, i) => i !== +q.slice(1)); }); }
      if (!e || s.all || !['free', 'count', 'one'].includes(s.mode)) return;
      return ctx.act(() => { s.items = s.items.filter((v, i) => i !== +e.dataset.pt); s.mode = 'free'; });
    },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, items: s.items, a: s.a, b: s.b, n: s.n }; },
    help: [{ demo: 'tap', say: 'Tap + to add a coin or bill. Tap one to take it away.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Ask "Which money is worth the most?" Start there.', 'Say each new total out loud as you count on.', 'For change: "Where do we start? Where do we stop?"'],
    coach: [HELPBTN],
    parse, plan, words, M, greedy,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { uscoins: ['¢ US coins and bills', c => TK.open('uscoins', c)] });
})();
