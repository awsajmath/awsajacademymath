/* Extra plans, part 2 (27 Dec): Show me steps for the tools on button 4 and up whose own plans do not read the problem. Asked last, after every
   plan a tool has of its own (def.demo gives null), and only for a whole problem, not for one of its parts.
     AwsajExtra.add('cubes cube', (cfg, X) => work)     cfg: the tool's set-up; X: { t words, at answer, ans [numbers], grade }
   A rule gives the steps' things as a `work` set-up of the kinds below (AwsajWork, tk/cube.js: a list of drawn things for each step, the motion
   comes by itself) or null. Rules are tried in order. The last words must hold the problem's whole answer.
     lots   { n, k, style, ask, one, L, miss, echo }   n equal groups of k, counted in ks. style: tower, plate, card (a number on it), coin
            ask: v how many in all, n how many groups, miss the missing numbers of the count, back count back, times "3 times as many", pick a number of the count
     xrows  { rows: [[name, n, color or thing]], ask: more | fewer | same | diff, fin }   lined up 1 to 1, the extra ones ringed */
(function () {
  'use strict';
  const TK = window.AwsajTK, K = window.AwsajWork, SM = window.AwsajSM, CH = window.AwsajChart; if (!TK || !K || !SM || !CH || window.AwsajExtra) return;
  const { add, INK, BLUE, GREEN, RED, GREY, y, o, g, a, end, range, W, E, ands, cap, pl, T, cube, box, line, ring, thing } = K, last = l => l[l.length - 1], numsOf = s => (String(s).match(/\d+/g) || []).map(Number), sum = L => L.reduce((p, q) => p + q, 0);
  // which problem of the lesson this is. Steps written by hand (extra_a to extra_e) name their problem by the place it had on 27 Dec 2026; a problem
  // that has moved since is found by its words and answer (tk/extra_keys.js), so it keeps its steps
  const mark = t => { let h = 5381; for (let i = 0; i < t.length; i++) h = ((h * 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); };
  let KEYS = null;
  function key() {
    let q = ''; try { q = (window.AwsajPlayer.currentProblem() || {}).key || ''; } catch (e) { return ''; }
    const s = (/\/lessons\/([^/]+)/.exec(location.pathname) || [])[1] || ''; if (!KEYS) { KEYS = {}; ((window.AwsajExtraKeys || {})[s] || '').split(' ').forEach(x => { const [h, k] = x.split(':'); if (k) KEYS[h] = k; }); }
    try { const el = TK.slideEl(), h = el && mark((TK.textOf(el, false, true) + '|' + [...el.querySelectorAll('.answer, .ylist .a, .wansv')].map(x => TK.textOf(x, true)).join(' ').replace(/^\s*Answer\s*:?/i, '').trim()).replace(/★/g, '').replace(/\s+/g, ' ').trim()); return KEYS[h] || q; } catch (e) { return q; }
  }
  const rules = {}, API = window.AwsajExtra = { key, add: (keys, f) => String(keys).split(' ').forEach(k => { (rules[k] = rules[k] || []).push(f); }), rules, util: { numsOf, last, sum } };

  /* ---- n equal groups of k */
  add('lots', w => {
    const { n, k } = w, v = n * k, st = w.style || 'tower', one = w.one || (st === 'coin' ? 'coin' : st === 'tower' ? 'tower' : 'group'), L = range(n, i => (i + 1) * k), ask = w.ask || 'v', many = n === 1 ? one : one + 's', B = x => `<b>${x}</b>`;
    if (n < 1 || n > 14 || k < 1) return null; const seq = L.map(x => (w.miss || []).includes(x) ? a(x) : o(x)).join(', '), S = [], back = ask === 'back';
    S.push({ say: ask === 'times' ? `This is ${y(k)}. It is 1 ${one}.` : ask === 'n' ? `Each ${one} is ${y(k)}. How many make ${y(v)}?` : back ? `Start at ${y(v)}. That is ${n} ${many} of ${k}.` : `1 ${one} is ${y(k)}.`, d: { n: back ? n : 1 } });
    if (back) S.push({ say: `Take away 1 ${one} each time: ${(w.L || L.slice().reverse()).map(x => (w.miss || []).includes(x) ? a(x) : o(x)).join(', ')}.` + end(`Each number is ${k} less.`, w.echo || `Count back in ${B(k)}s: ${(w.L || L.slice().reverse()).slice(0, 4).join(', ')}.`), d: { n, c: 1, ok: 1 } });
    else {
      S.push({ say: ask === 'times' ? `${n === 2 ? 'Twice' : `${n} times`} as many is ${n} ${many} of ${k}. Count in ${k}s: ${seq}.` : ask === 'n' ? `Count in ${k}s to ${v}: ${seq}.` : `Count in ${k}s: ${seq}.`, d: { n, c: 1 } });
      const F = { v: `${n} ${many} of ${k} ${n === 1 ? 'is' : 'make'} ${a(v)}. ${n} × ${k} = ${a(v)}.`, n: `That is ${a(n)} ${many}. ${v} ÷ ${k} = ${a(n)}.`, miss: `The missing number${(w.miss || []).length === 1 ? ' is' : 's are'} ${a(ands((w.miss || []).map(String)))}.`, times: `${n} × ${k} = ${a(v)}.`, pick: `We say ${a(w.pick != null ? w.pick : v)} when we count in ${k}s.` }[ask];
      S.push({ say: (w.fin || F) + end(w.why || `Every ${one} is ${k} more.`, w.echo || (ask === 'n' ? `${B(n)} ${k}s are ${B(v)}.` : ask === 'miss' ? `Count in ${B(k)}s: ${L.slice(0, 4).join(', ')}.` : `${B(n)} ${k}s are ${B(v)}.`)), d: { n, c: 1, ok: 1 } });
    }
    return { ans: w.ans !== undefined ? w.ans : null, eq: d => ask === 'n' ? `${E.g(v)}${E.op('÷')}${E.g(k)}${W('=')}${E.a(n, d)}` : w.plain || ask === 'miss' || ask === 'back' || ask === 'pick' ? `${W(`Count${back ? ' back' : ''} in`)}${E.g(k + 's')}` : `${E.g(n)}${E.op('×')}${E.g(k)}${W('=')}${E.a(v, d)}`, steps: S, pic(d, X, H) {
      const out = [], cols = n > 7 && st !== 'tower' ? Math.ceil(n / 2) : n, rs = Math.ceil(n / cols), cw = Math.min(230, 960 / cols), rh = (H - 40) / rs, x = i => 500 + (i % cols - (cols - 1) / 2) * cw, y0 = i => 20 + rh * Math.floor(i / cols), lab = 62;
      const big = k > 12 || st === 'card' || st === 'coin';
      range(d.n, i => {
        const cx = x(i), top = y0(i), ih = rh - lab, cy = top + ih / 2; let yl = top + rh - lab / 2;
        if (big) { const r = Math.min(cw * .44, ih * .44, 86); if (st === 'coin') out.push({ id: 'g' + i, x: cx, y: cy, g: `<circle r="${r}" fill="#f5c518" stroke="${INK}" stroke-width="5"/><circle r="${r * .8}" fill="none" stroke="#a87f00" stroke-width="3"/>`, in: 'drop' }); else out.push(box('g' + i, cx, cy, r * 2, r * 1.5, { f: '#e3effb', c: '#3b7dd8', w: 5, rx: 14 }, { in: 'drop' })); out.push(T('k' + i, cx, cy, String(k), r * .8)); yl = Math.min(yl, cy + r + 40); }
        else if (st === 'tower') { const q = Math.min(cw * .8, ih / Math.max(k, 4), 84), yb = top + ih; range(k, j => out.push(cube(`c${i}_${j}`, cx, yb - (j + .5) * q, q * .97, 'brgopk'[i % 6]))); }
        else { const c2 = k > 6 ? 3 : 2, r2 = Math.ceil(k / c2), q = Math.min(cw * .8 / c2, ih * .8 / r2, 60); out.push(box('p' + i, cx, cy, cw * .92, Math.min(ih * .96, r2 * q + 40), { f: '#fff', c: '#3b7dd8', w: 4, rx: 26 }, { in: 'pop' })); range(k, j => out.push({ id: `c${i}_${j}`, x: cx + (j % c2 - ((j >= k - k % c2 && k % c2 ? k % c2 : c2) - 1) / 2) * q, y: cy + (Math.floor(j / c2) - (r2 - 1) / 2) * q, g: `<circle r="${q * .42}" fill="#e5484d" stroke="${INK}" stroke-width="3"/>`, in: 'drop' })); yl = Math.min(yl, cy + Math.min(ih * .96, r2 * q + 40) / 2 + 34); }
        if (d.c) { const u = (i + 1) * k, hot = d.ok && (ask === 'miss' || back ? (w.miss || []).includes(u) : ask === 'pick' ? u === w.pick : i === n - 1); out.push(T('t' + i, cx, yl, String(u), Math.min(52, cw * .5), hot ? BLUE : INK)); if (hot) out.push(ring('r' + i, cx, yl, Math.min(cw * .94, 118), 60)); }
      });
      return out; } };
  });

  /* ---- two or three amounts lined up 1 to 1 */
  add('xrows', w => {
    const R = w.rows, m = R.length, mx = Math.max(...R.map(r => r[1])), mn = Math.min(...R.map(r => r[1])), hi = R.findIndex(r => r[1] === mx), lo = R.findIndex(r => r[1] === mn), dif = mx - mn, ask = w.ask || 'more', nm = i => R[i][0]; if (m < 2 || m > 3 || mx > 20) return null;
    const S = [{ say: `Line them up, 1 to 1: ${ands(R.map(r => `${r[0]} ${y(r[1])}`))}.`, d: {} }, { say: dif ? `Match them. ${cap(nm(hi))} ${/s$/.test(nm(hi)) ? 'have' : 'has'} ${o(dif)} with no partner.` : 'Match them. Every one has a partner.', d: { l: 1 } }];
    const F = !dif ? `They are the ${a('same')}: ${mx} and ${mx}.` : ask === 'fewer' ? `${mn} is fewer than ${mx}. ${a(cap(nm(lo)))}: ${a('fewer')}.` : ask === 'diff' ? `${mx} − ${mn} = ${a(dif)}. The difference is ${a(dif)}.` : `${mx} is more than ${mn}. ${a(cap(nm(hi)))}: ${a('more')}.`;
    S.push({ say: (w.fin || F) + end(dif ? 'The one with some left over has more.' : 'Every one has a partner, so they are equal.', w.echo || (dif ? `<b>${mx}</b> is more than <b>${mn}</b>.` : `<b>${mx}</b> and <b>${mx}</b> are the same.`)), d: { l: 1, ok: 1 } });
    return { ans: w.ans !== undefined ? w.ans : null, eq: d => !dif ? `${E.g(mx)}${W('=')}${E.g(mx)}` : `${E.g(R[0][1])}${E.a(R[0][1] > R[1][1] ? '>' : R[0][1] < R[1][1] ? '<' : '=', d)}${E.g(R[1][1])}`, steps: S, pic(d, X, H) {
      const out = [], q = Math.min(760 / Math.max(mx, 5), (H - 60) / m * .7, 100), rh = (H - 40) / m, x0 = 200 + q / 2, Y = i => 20 + rh * (i + .5), C = ['r', 'y', 'b'];
      if (d.l) range(mn, j => out.push(line('m' + j, x0 + j * q, Y(0) + q * .5, x0 + j * q, Y(m - 1) - q * .5, '#9fb0c0', 4, 1)));
      R.forEach((r, i) => { out.push(T('n' + i, 100, Y(i), r[0], Math.min(40, 190 / Math.max(3, r[0].length) / .58)), T('v' + i, x0 + r[1] * q + 14, Y(i), String(r[1]), 52, d.ok && (ask === 'fewer' ? i === lo : i === hi) ? BLUE : INK)); range(r[1], j => out.push(r[3] ? thing(`c${i}_${j}`, x0 + j * q, Y(i), q * .9, r[3]) : { id: `c${i}_${j}`, x: x0 + j * q, y: Y(i), g: `<circle r="${q * .42}" fill="${K.HEX[r[2] || C[i]]}" stroke="${INK}" stroke-width="4"/>`, in: 'drop' })); });
      if (d.l && dif && m === 2) out.push(ring('x', x0 + (mn + dif / 2 - .5) * q, Y(hi), dif * q, q * 1.12, GREEN)); return out; } };
  });

  /* ---- which steps */
  // the numbers of a count the page leaves out, from the answer
  const inCount = (L, k) => L.length && L.every(v => v > 0 && v % k === 0);
  function lots(c, X, n, k, st) {
    const { t, at, ans } = X, v = n * k, has = x => !at || numsOf(at).includes(x), base = { do: 'lots', n, k, style: st, plain: /^p?k$/.test(X.grade) ? 1 : 0 }; let m; if (n > 14 || n < 1) return null; const nums = uniqN(numsOf(at.replace(/\([^)]*\)/g, ' ')));
    if (/times as many|twice|times as long|double/i.test(t)) return has(v) ? Object.assign(base, { ask: 'times' }) : nums[0] === n ? Object.assign(base, { ask: 'times', fin: `${v} is ${n} ${st === 'tower' ? 'towers' : 'groups'} of ${k}: ${a(n)} times as many.` }) : null;
    if (/count back/i.test(t)) { const top = Math.max(v, ...nums), N = top / k; if (!inCount(nums, k) || N > 14) return null; const L = range(Math.min(N, 9), i => top - i * k); return nums.every(x => L.includes(x)) ? Object.assign(base, { n: N, ask: 'back', miss: nums, L }) : null; }
    if (/missing|complete the number|, ,|keep counting|multiples?\b/i.test(t) && !/is \d+ a multiple/i.test(t) || !at && /, \s*,|, $/.test(t)) { if (!at || !inCount(nums, k)) return null; const N = Math.max(...nums) / k; return N <= 14 ? Object.assign(base, { n: Math.max(N, n <= 14 && nums.length > 1 ? N : n), ask: 'miss', miss: nums }) : null; }
    if (/which number do we say/i.test(t)) return inCount(nums.slice(-1), k) ? Object.assign(base, { n: last(nums) / k, ask: 'pick', pick: last(nums) }) : null;
    if (/counts in \d+s/i.test(t)) { m = /after (\d+) comes (\d+)/i.exec(at); return m && m[2] % k === 0 ? Object.assign(base, { n: m[2] / k, ask: 'miss', miss: [+m[2]], fin: `After ${m[1]} comes ${a(m[2])}.` }) : null; }
    if (/how many (?:groups|teams|bags|boxes|coins)|find (?:her|his|the) number/i.test(t) && nums.includes(n)) return Object.assign(base, { ask: 'n' });
    return has(v) ? Object.assign(base, { ask: 'v' }) : null;
  }
  const uniqN = L => [...new Set(L)];
  API.lots = lots;
  // cubes: equal towers
  API.add('cubes cube', (c, X) => { const L = c.towers; if (!Array.isArray(L) || L.length < 2 || !L.every(v => v === L[0]) || L[0] < 2 || L[0] > 10) return null; return lots(c, X, L.length, L[0], 'tower'); });
  // equal groups
  API.add('equalgroups', (c, X) => { const q = x => typeof x === 'number'; let n = c.groups, k = c.each; if (!q(k)) return null; if (!q(n)) n = q(c.answer) ? c.answer : q(c.total) ? c.total / k : null; if (!Number.isInteger(n) || c.remainder) return null; return lots(c, X, n, k, k > 12 ? 'card' : 'plate'); });
  // counters in 2 rows to compare
  API.add('counters', (c, X) => { const m = /(\d+) (?:[a-z]+ )?is (more|fewer) than (\d+)/i.exec(X.at); return m && +m[1] <= 20 && +m[3] <= 20 ? { do: 'xrows', ask: m[2].toLowerCase(), rows: [['one', +m[1]], ['other', +m[3]]], fin: `${a(m[1])} is ${a(m[2])} than ${m[3]}.` } : null; });

  /* ---- asked after the tool's own plan */
  const infoOf = P => { const p = CH.prob(P), m = /\/lessons\/(pk|k|g[1-5])-/.exec(location.pathname); return { t: p.t, at: p.at, ans: p.ans, grade: m ? m[1] : '', P }; };
  function plan(ctx, P) {
    const R = rules[ctx.def.key] || []; if (!R.length || ctx.part || !P || P.again) return null; const c = ctx.loaded || {}, X = infoOf(P);
    for (const f of R) {
      let w = null; try { w = f(c, X, ctx); } catch (e) { console.warn('extra steps', e); } if (!w) continue; const p = K.make(w); if (!p) continue;
      return SM.demo(ctx, { kind: 'x-' + w.do, eq: p.eq, steps: p.steps.map((x, i) => ({ say: x.say, run: S => { S.work = w; S.dm = { wk: i }; }, mo: K.move(p, i) })) });
    }
    return null;
  }
  // One of the first three tools stays as it was when the new steps do not say every number, yes, no, true or false of the answer, or when the answer is not on the page (no steps are better than half the steps).
  // Called once, by the last of these files
  const own = new Map(Object.values(TK.defs).map(d => [d, d.demo])), digits = t => String(t).replace(/<[^>]*>/g, ' ').replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:\.\d+)?/g) || [];
  // (a sharing tool opens as equal groups, _noRedirect: it is the same button)
  const inRow = c => { try {
    const el = document.querySelector('#guideBody > .gbest-top[data-best], #guide > .gbest-top[data-best]'), me = JSON.stringify(c); if ([...el.querySelectorAll('.g3xt')].some(b => JSON.stringify(b._cfg) === me)) return false;
    return JSON.parse(el.dataset.best).slice(0, 3).some(b => b.k === c.k || c._noRedirect && (b.total === c.total || b.each === c.each)); } catch (e) { return false; } };
  API.guard = () => Object.values(TK.defs).forEach(def => { const now = def.demo, was = own.get(def); if (!now || now === was) return; def.demo = function (ctx, P) {
    const r = now.call(this, ctx, P); if (!r || ctx.part || !P || P.again || !inRow(ctx.loaded)) return r;
    try {
      const all = r.steps.map(x => x.say).join(' ') + ' ' + (typeof r.eq === 'function' ? r.eq(true) : ''), said = digits(all), at = infoOf(P).at.replace(/\([^)]*\)/g, ' ');
      if (at.trim() && digits(at).every(n => said.includes(n)) && (at.toLowerCase().match(/\b(?:yes|no|true|false|always|sometimes|never)\b/g) || []).every(w => new RegExp('\\b' + w + '\\b').test(all.toLowerCase()))) return r;
    } catch (e) { return r; }
    return was ? was.call(this, ctx, P) : null; }; });
  const seen = new Set();
  function wrap() { Object.values(TK.defs).forEach(def => { if (seen.has(def) || !rules[def.key]) return; seen.add(def); if (!def._wk) { K.tool(def); def._wk = 1; } const d0 = def.demo; def.demo = function (ctx, P) { return (d0 ? d0.call(this, ctx, P) : null) || plan(ctx, P); }; }); }
  wrap(); API.wrap = wrap;
})();
