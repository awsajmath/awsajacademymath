/* Kit tool: pvchart (Place value chart). Key and setup keys as before: { k: 'pvchart', cols: ['Th','H','T','O','t','h'], digits | n | value, show: 'hidden' | 'number' | 'digits' }.
   Columns millions to thousandths with place value counters (or digit cards), exchange 10 for 1 and break 1 into 10.
   As the old tool: the number's digits load as counters; the columns run from the highest to the lowest place the
   number needs (never losing a digit); with no cols the chart has at least H T O; show 'number' shows the number at once,
   'hidden' has no number field, 'digits' opens with digit cards. pv100 / pv10 / pv1 (the old one-counter pieces) add one
   counter to Hundreds / Tens / Ones (opening the chart in Counters mode).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. + / − over each column; tap a column (or a counter) to pick
   it; drag a counter one column left = exchange 10 for 1 (right = break 1 into 10); ring 10 counters = exchange; drag a
   counter off the chart = take it away; tap a digit's ? to show it (tap it again to hide it). Under the picture, for the
   picked column: Exchange 10 for 1, Break 1 into 10; behind the gear: Counters | Digits, Bigger places − / +, Smaller
   places − / +. Show steps: each column, biggest first (2 hundreds = 200). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, fmt, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  // [power, heading, name, counter label, colour, one]
  const PV = [[6, 'M', 'Millions', '1,000,000', '#16a085', 'million'], [5, 'HTh', 'Hundred thousands', '100,000', '#d35400', 'hundred thousand'], [4, 'TTh', 'Ten thousands', '10,000', '#8e44ad', 'ten thousand'],
    [3, 'Th', 'Thousands', '1,000', '#2f6fbd', 'thousand'], [2, 'H', 'Hundreds', '100', '#3f9b3a', 'hundred'], [1, 'T', 'Tens', '10', '#f2b705', 'ten'], [0, 'O', 'Ones', '1', '#e04a3a', 'one'],
    [-1, 't', 'Tenths', '0.1', '#e86fa6', 'tenth'], [-2, 'h', 'Hundredths', '0.01', '#7d5ba6', 'hundredth'], [-3, 'th', 'Thousandths', '0.001', '#2e9fb0', 'thousandth']];
  const INFO = p => PV.find(c => c[0] === p);
  const MAX = 20;
  const pvCol = x => { const s = String(x).trim(), lo = s.toLowerCase(); const e = PV.find(c => c[1] === s) || PV.find(c => c[2].toLowerCase() === lo || c[2].toLowerCase().replace(/s$/, '') === lo); return e ? e[0] : null; };
  function pvParse(v) {     // "3,045.27" -> {3: 3, 2: 0, 1: 4, 0: 5, -1: 2, -2: 7}
    const s = typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toFixed(3).replace(/0+$/, '')) : String(v == null ? '' : v).replace(/[,\s$¢]/g, '');
    const m = s.match(/^(\d*)(?:\.(\d*))?$/); if (!m || s === '') return null;
    const I = (m[1] || '').replace(/^0+(?=\d)/, ''), F = (m[2] || '').slice(0, 3), out = {};
    for (let k = 0; k < I.length; k++) { const p = I.length - 1 - k; if (p <= 6) out[p] = +I[k]; }
    for (let k = 0; k < F.length; k++) out[-(k + 1)] = +F[k];
    return out;
  }
  const one = (p, n) => n === 1 ? INFO(p)[5] : INFO(p)[5] + 's';
  const cnt = (s, p) => s.n[p] || 0;
  // the value in thousandths (whole numbers, so no rounding errors)
  const milli = s => s.cols.reduce((a, p) => a + cnt(s, p) * Math.pow(10, p + 3), 0);
  function valueTxt(s) {
    const tot = milli(s), dec = Math.max(0, -Math.min(...s.cols)), I = Math.floor(tot / 1000), F = Math.round(tot % 1000);
    return fmt(I) + (dec ? '.' + String(F).padStart(3, '0').slice(0, dec) : '');
  }
  const range = (hi, lo) => { const o = []; for (let p = hi; p >= lo; p--) o.push(p); return o; };
  // the chart laid out for its room (Tim, 4 Dec: the picture fills the tool area): counters per row (counters) or the
  // column width (digits) chosen so the chart draws biggest in the room's shape; kept on s._fit (not saved)
  const HB = 92;           // the heading boxes (the place letter, with the − / + steppers beside it, and its name)
  function geo(s, f) {
    f = f || s._fit || {};
    const n = s.cols.length, hasPt = s.cols.includes(0) && s.cols.includes(-1), PT = hasPt ? 36 : 0, r = 23, sp = 2 * r + 6;
    if (s.mode === 'rows') {
      // one row of digit cards per number (compare), or one row whose digits move (× ÷ 10) or light (value of a digit)
      // the rows grow taller (f.rh) when the room is taller than the chart's shape (design review 12 Dec: the chart fills
      // the picture area); the digit cards are cw - 20 wide and RH - 18 tall, the digits as big as the card allows
      const R = s.rows || [], nr = Math.max(1, R.length), RH = Math.max(146, f.rh || 0), cw = Math.max(108, f.cw || 0), by = HB + 12;
      const ch = Math.max(0, ...R.map(w => rowTxt(w).length)), LW = nr > 1 ? 64 + ch * 23 : 0;
      const bodyH = nr * RH + 12 + (s.tagRow ? 74 : 0), H = by + bodyH + 6, W = n * cw + PT + 8 + LW;
      const X = p => 4 + s.cols.indexOf(p) * cw + (p < 0 && hasPt ? PT : 0);
      return { n, hasPt, PT, cw, per: 1, r, sp, by, bodyH, dy: by + bodyH, W, H, X, RH, LW, lx: n * cw + PT + 8, at: (p, k) => [X(p) + cw / 2, by + 12 + k * RH] };
    }
    const per = f.per || 3, cw = Math.max(n > 7 ? 136 : 150, f.cw || 0, per * sp + 14);
    const maxN = Math.max(9, ...s.cols.map(p => cnt(s, p))), rows = Math.ceil(maxN / per);
    const by = HB + 12, bodyH = s.mode === 'digits' ? 170 : rows * sp + 22, dy = by + bodyH + 10;
    const W = n * cw + PT + 8, H = s.mode === 'digits' ? by + bodyH + 4 : dy + 80;
    const X = p => 4 + s.cols.indexOf(p) * cw + (p < 0 && hasPt ? PT : 0);
    const at = (p, k) => [X(p) + cw / 2 + ((k % per) - (per - 1) / 2) * sp, by + 12 + r + Math.floor(k / per) * sp];
    return { n, hasPt, PT, cw, per, r, sp, by, bodyH, dy, W, H, X, at };
  }
  // the − / + steppers fit beside a heading's letter (k: screen px per drawing unit)
  const stepsFit = (G, k) => G.cw * k >= 124 + 40 * k && k >= 0.72;
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    let best = {}, bk = 0;
    if (rm.w > 40 && rm.h > 40) {
      const tries = [];
      if (s.mode === 'rows') {
        // the rows chart: the column width and row height that fill the room most (cards at most 1.8 times as tall as wide;
        // of two about as full, the shorter cards)
        let bf = 0;
        [108, 120, 140, 160, 180, 210, 240].forEach(cw => [146, 160, 175, 190, 210, 235, 260, 290, 320].forEach(rh => {
          if ((rh - 18) / (cw - 20) > 1.8 && rh > 146) return;
          const G = geo(s, { cw, rh }), k = Math.min(rm.w / G.W, rm.h / G.H), fl = G.W * G.H * k * k;
          if (fl > bf * 1.01) { bf = fl; best = { cw, rh }; }
        }));
        Object.defineProperty(s, '_fit', { value: best, writable: true, configurable: true, enumerable: false });
        return;
      }
      else if (s.mode === 'digits') [150, 180, 210, 240, 280, 330].forEach(cw => tries.push({ cw }));
      else [3, 4, 5, 6, 7, 8, 10].forEach(per => [0, 20, 40, 60, 80].forEach(d => tries.push({ per, cw: per * 52 + 14 + d })));
      // a layout with room for the − / + steppers on its headings first (so they stay put as the room changes), then the biggest
      // (and of two about as big, the one that fills more of the room)
      let bs = false, bf = 0;
      tries.forEach(f => { const G = geo(s, f), k = Math.min(rm.w / G.W, rm.h / G.H), st = s.mode !== 'rows' && stepsFit(G, k), fl = G.W * G.H * k * k;
        if ((st && !bs) || (st === bs && (k > bk * 1.03 || (k > bk * 0.97 && fl > bf)))) { bk = Math.max(k, st === bs ? bk : 0); best = f; bs = st; bf = fl; } });
    }
    Object.defineProperty(s, '_fit', { value: best, writable: true, configurable: true, enumerable: false });
  }
  // the column under a drawing point (or null outside the chart)
  function colAt(s, G, x, y) {
    if (y < 0 || y > G.H + 30) return null;
    for (const p of s.cols) { const x0 = G.X(p); if (x >= x0 - (p === -1 && G.hasPt ? G.PT / 2 : 0) && x < x0 + G.cw + (p === 0 && G.hasPt ? G.PT / 2 : 0)) return p; }
    return null;
  }

  /* ---------------- Show me plans (round 2 spec, 12 Dec: Fable designs, Opus builds) ---------------- */
  const SP = (k, x) => `<span class="dm-${k}">${x}</span>`, EQOP = '<span class="eq-op">=</span>';
  const near = (a, b) => Math.abs(a - b) < 1e-9 * Math.max(1, Math.abs(a));
  const plural = p => INFO(p)[5] + 's', nmN = (p, n) => n === 1 ? INFO(p)[5] : plural(p);
  const andList = L => L.length <= 1 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const P10 = { 10: 1, 100: 2, 1000: 3 }, KTXT = { 1: '10', 2: '100', 3: '1,000' };
  // a row of digit cards: { d: { place: digit } } (only the places the number has), gap: places drawn empty (dashed)
  function mkRow(x) {
    const d = pvParse(typeof x === 'number' ? x : String(x)); if (!d) return null;
    const ks = Object.keys(d).map(Number); if (!ks.length || Math.max(...ks) > 6) return null;
    return { d };
  }
  const rowVal = w => Object.keys(w.d).reduce((a, p) => a + w.d[p] * Math.pow(10, +p + 3), 0) / 1000;
  function rowTxt(w) {
    if (!w || !w.d) return '';
    const ks = Object.keys(w.d).map(Number), dec = Math.max(0, -Math.min(...ks)), v = rowVal(w);
    return dec ? fmt(Math.floor(v)) + '.' + ks.filter(p => p < 0).sort((a, b) => b - a).map(p => w.d[p]).join('') : fmt(v);
  }
  const numTxt = v => rowTxt(mkRow(v)) || fmt(v);
  // the numbers in a problem's words, in order; numbers with no space between them ("0.50.450.54") are split
  function wordNums(t) {
    const out = [];
    String(t || '').replace(/\d[\d,]*(?:\.\d+)*/g, (tok, at, all) => {
      tok = tok.replace(/,+$/, '');
      if (/^\s+(numbers|digits|places)\b/i.test(all.slice(at + tok.length))) return tok;      // "Order these 3 numbers"
      let parts;
      if ((tok.match(/\./g) || []).length > 1) parts = /^0\./.test(tok) ? tok.split(/(?=0\.)/) : [];
      else if (/^\d{1,3}(,\d{3})+(\.\d+)?$|^\d+(\.\d+)?$/.test(tok)) parts = [tok];
      else parts = tok.split(',').filter(Boolean);
      parts.forEach(x => { const n = +x.replace(/,/g, ''); if (Number.isFinite(n)) out.push({ s: x.replace(/,/g, ''), n }); });
      return tok;
    });
    return out;
  }
  const startVal = cfg => { const w = mkRow(cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value); return w ? rowVal(w) : null; };
  // Compare (spec 1, "Compare 2 numbers"): the numbers to compare, read from the problem's words; the set-up's number is one of them
  const CMPW = /\b(greater|greatest|smaller|smallest|larger|largest|bigger|biggest|less|least|lowest|highest|compare|order|fewer|fewest|most)\b|[<>]/i;
  function cmpNums(t, v) {
    t = String(t || '');
    if (!CMPW.test(t) || /\d\s*[+\-−–×÷*]\s*\d|\d\s+(more|less|fewer) than|\bround/i.test(t) || v == null) return null;
    let L = wordNums(t);
    if (!L.some(x => near(x.n, v)) && Number.isInteger(v)) {
      // "25402600": two numbers of the same length run together (the problem's cards have no space between them)
      const sv = String(v);
      L = [].concat(...L.map(x => { const s = x.s; if (s.length > sv.length && !s.includes('.') && s.length % sv.length === 0) {
        const ch = s.match(new RegExp(`.{${sv.length}}`, 'g')); if (ch.includes(sv) && ch.every(c => !/^0\d/.test(c))) return ch.map(c => ({ s: c, n: +c })); } return [x]; }));
    }
    const out = []; L.forEach(x => { if (!out.some(y => near(y, x.n))) out.push(x.n); });
    if (out.length < 2 || out.length > 4 || !out.some(x => near(x, v)) || out.some(x => !(x >= 0 && x < 1e7) || !mkRow(x))) return null;
    return out;
  }
  function cmpPlan(S0, P) {
    const t = String(P.text || ''), R = S0.rows, N = R.length, vals = R.map(rowVal), txt = R.map(rowTxt);
    if (N < 2 || N > 4) return null;
    const ord = /\border\b|\b(smallest|least|lowest) to\b|\b(greatest|largest|biggest|highest) to\b|ascending|descending/i.test(t);
    if (ord) return orderPlan(S0, P);
    const tgt = /\b(smaller|smallest|less|least|lowest|fewer|fewest)\b/i.test(t) && !/\b(greater|greatest|larger|largest|bigger|biggest|more|most)\b/i.test(t) ? 'min' : 'max';
    if (new Set(vals.map(v => v.toFixed(3))).size < N) return null;            // two the same: nothing to decide
    const ks = [].concat(...R.map(w => Object.keys(w.d).map(Number))), TOP = Math.max(...ks), LOW = Math.min(...ks);
    const dg = (i, p) => R[i].d[p] || 0, best = ds => tgt === 'min' ? Math.min(...ds) : Math.max(...ds);
    const hi = p => [`.pv-col[data-col="${p}"]`];
    const steps = [{ say: `Look at the biggest place first: the ${plural(TOP)}.`, run: S => { S.lit = TOP; S.blue = []; S.out = []; S.win = []; S.rank = null; }, hi: hi(TOP) }];
    let cand = R.map((_, i) => i), same = [];
    for (let p = TOP; p >= LOW && cand.length > 1; p--) {
      const ds = cand.map(i => dg(i, p)), b = best(ds);
      if (ds.every(x => x === ds[0])) { same.push(p); continue; }
      if (same.length) { const nx = p; steps.push({ say: `Same ${andList(same.map(plural))}. Look at the next place: the ${plural(nx)}.`, run: S => { S.lit = nx; }, hi: hi(nx) }); }
      same = [];
      const win = cand.filter(i => dg(i, p) === b), lose = cand.filter(i => dg(i, p) !== b), pp = p;
      const say = cand.length === 2 ? `${ds[0]} ${nmN(p, ds[0])} and ${ds[1]} ${nmN(p, ds[1])}. ${b} ${nmN(p, b)} is ${tgt === 'min' ? 'less' : 'more'}.`
        : `${andList(ds.map(String))} ${plural(p)}. ${b} ${nmN(p, b)} is the ${tgt === 'min' ? 'least' : 'most'}.`;
      steps.push({ say, run: S => { S.lit = pp; S.blue = (S.blue || []).concat(win.map(i => i + '_' + pp)); if (N > 2) S.out = (S.out || []).concat(lose); }, hi: hi(p) });
      cand = win;
    }
    if (cand.length !== 1) return null;
    const ans = (P.ans || []).filter(Number.isFinite);
    if (ans.length && !ans.some(x => near(x, vals[cand[0]]))) return null;     // the problem's answer is another number
    const w = cand[0], E = TK.EQ, B = E.b, why = 'We compare the biggest place first.';
    let fin, eq;
    if (N === 2) {
      const o = 1 - w, sym = vals[0] < vals[1] ? '<' : '>', big = vals[w] > vals[o];
      fin = { say: `So ${SP('a', txt[w])} is ${tgt === 'min' ? 'smaller' : 'greater'}. ${txt[0]} ${SP('a', sym === '<' ? '&lt;' : '&gt;')} ${txt[1]}.` +
        E.end(why, `${B(txt[w])} is ${big ? 'greater' : 'less'} than ${txt[o]}.`), run: S => { S.lit = null; S.win = [w]; } };
      eq = done => `${E.g(txt[0])}${E.a(sym, done)}${E.g(txt[1])}`;
    } else {
      fin = { say: `So ${SP('a', txt[w])} is the ${tgt === 'min' ? 'smallest' : 'greatest'}.` + E.end(why, `${B(txt[w])} is the ${tgt === 'min' ? 'smallest' : 'greatest'}.`), run: S => { S.lit = null; S.win = [w]; } };
      eq = done => fitEq(`${txt.map(x => E.g(x)).join('<span class="eq-w"></span>')}<span class="eq-w">${tgt === 'min' ? 'smallest' : 'greatest'}:</span>${E.a(txt[w], done)}`, txt.join('').length + 9 + txt[w].length, N + 2);
    }
    steps.push(fin);
    if (steps.length < 3 || steps.length > 5) return null;
    return { eq, steps };
  }

  // the equation row keeps one line beside Show me | Try it and the buttons (design review 12 Dec: 3 numbers pushed the
  // gear under the switch): a long equation (n chars, k chips) is drawn smaller, down to 60% of its size
  const fitEq = (h, n, k) => { const est = n * 23 + k * 42; return est <= 540 ? h : `<span class="pv-eqfit" style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:${Math.max(0.6, 540 / est).toFixed(2)}em">${h}</span>`; };
  /* Order 3 or 4 numbers (design review 12 Dec): one decision a step, in the direction the problem asks (smallest first for
     "smallest to greatest"): "Look at the biggest place first: the ten thousands." "5,550 has no ten thousands. It is the
     smallest." (its row numbered 1 and dimmed) "50,500 and 55,000: same ten thousands. Look at the thousands: 0 and 5."
     "0 thousands is less. So 5,550 < 50,500 < 55,000." More than 5 steps: no plan. */
  function orderPlan(S0, P) {
    const t = String(P.text || ''), R = S0.rows, N = R.length, vals = R.map(rowVal), txt = R.map(rowTxt);
    if (N < 2 || N > 4 || new Set(vals.map(v => v.toFixed(3))).size < N) return null;
    const desc = /\b(greatest|largest|biggest|highest) to\b|descending/i.test(t);
    const ks = [].concat(...R.map(w => Object.keys(w.d).map(Number))), TOP = Math.max(...ks), LOW = Math.min(...ks);
    const dg = (i, p) => R[i].d[p] || 0, has = (i, p) => R[i].d[p] != null, hi = p => [`.pv-col[data-col="${p}"]`];
    const ext = desc ? 'greatest' : 'smallest', cmpW = desc ? 'more' : 'less', byOrd = (a, b) => desc ? b - a : a - b;
    const dTxt = (p, d) => d ? `${d} ${nmN(p, d)}` : `no ${plural(p)}`;
    const steps = [{ say: `Look at the biggest place first: the ${plural(TOP)}.`, run: S => { S.lit = TOP; S.blue = []; S.out = []; S.win = []; S.rank = {}; }, hi: hi(TOP) }];
    let next = 1;
    // a step that ranks rows: they get their number (blue circle), their deciding digit blue, and dim
    const rankStep = (say, p, rk, extra) => { const st = { say, rk, p, hi: hi(p), run: S => { S.lit = p; S.rank = Object.assign({}, S.rank || {}); st.rk.forEach(([i, n]) => { S.rank[i] = n; if (has(i, p)) S.blue = (S.blue || []).concat([i + '_' + p]); }); S.out = (S.out || []).concat(st.rk.map(x => x[0])); if (extra) extra(S); } }; steps.push(st); return st; };
    const queue = [{ rows: R.map((_, i) => i), from: TOP }];
    let guard = 0;
    while (queue.length && guard++ < 20) {
      const g = queue.shift();
      if (g.rows.length === 1) { const st = steps[steps.length - 1]; if (!st.rk) return null; st.rk.push([g.rows[0], next++]); continue; }
      let p = g.from; while (p >= LOW && g.rows.every(i => dg(i, p) === dg(g.rows[0], p))) p--;
      if (p < LOW) return null;
      const subs = [...new Set(g.rows.map(i => dg(i, p)))].sort(byOrd).map(d => g.rows.filter(i => dg(i, p) === d));
      const sameP = []; for (let q = g.from; q > p; q--) sameP.push(q);
      const pp = p;
      if (g.rows.length === 2) {
        const [i, j] = g.rows, a = dg(i, p), b = dg(j, p), first = subs[0][0], d0 = dg(first, p);
        let say = `${d0} ${nmN(p, d0)} is ${cmpW}.`;
        if (sameP.length) steps.push({ say: `${txt[i]} and ${txt[j]}: same ${andList(sameP.map(plural))}. Look at the ${plural(p)}: ${a} and ${b}.`, hi: hi(p), run: S => { S.lit = pp; } });
        else say = `${txt[i]} and ${txt[j]}: ${a} and ${b} ${plural(p)}. ` + say;
        rankStep(say, p, [[first, next++], [subs[1][0], next++]]);
        continue;
      }
      if (sameP.length) steps.push({ say: `Same ${andList(sameP.map(plural))}. Look at the next place: the ${plural(p)}.`, hi: hi(p), run: S => { S.lit = pp; } });
      const rest = [].concat(...subs.slice(1)), d0 = dg(subs[0][0], p);
      if (subs[0].length === 1) {
        const x = subs[0][0];
        rankStep(`${txt[x]} has ${d0 ? `${dTxt(p, d0)}: the ${desc ? 'most' : 'fewest'}` : dTxt(p, d0)}. It is the ${ext}.`, p, [[x, next++]]);
        queue.unshift({ rows: rest, from: p });
      } else {
        // a tie at the end the problem starts from: those rows come first, the rest after them
        steps.push({ say: `${andList(subs[0].map(i => txt[i]))} have ${dTxt(p, d0)}: the ${desc ? 'most' : 'fewest'}.`, hi: hi(p), rk: [], run: S => { S.lit = pp; S.blue = (S.blue || []).concat(subs[0].filter(i => has(i, pp)).map(i => i + '_' + pp)); } });
        queue.unshift({ rows: subs[0], from: p }, { rows: rest, from: p });
      }
    }
    if (queue.length || next !== N + 1) return null;
    const up = R.map((_, i) => i).sort((a, b) => vals[a] - vals[b]), L = desc ? up.slice().reverse() : up, rel = desc ? ' &gt; ' : ' &lt; ', chain = L.map(i => txt[i]).join(rel);
    const E = TK.EQ, B = E.b, last = steps[steps.length - 1];
    if (!last.rk || steps.length < 2 || steps.length > 5) return null;
    last.say += ` So ${SP('a', chain)}.` + E.end('We compare the biggest place first.', `${B(txt[up[0]])} is the smallest. ${B(txt[up[up.length - 1]])} is the greatest.`);
    const run0 = last.run;
    last.run = S => { run0(S); S.lit = null; S.out = []; S.win = []; S.rank = {}; L.forEach((i, k) => { S.rank[i] = k + 1; }); };
    const n = txt.join('').length;
    const eq = done => fitEq(done ? L.map(i => `<span class="eq-a">${esc(txt[i])}</span>`).join(`<span class="eq-op">${rel.trim()}</span>`)
      : `${txt.map(x => E.g(x)).join('<span class="eq-w"></span>')}<span class="eq-op">→</span>${E.a('', false)}`, n + 4, N + 1);
    return { eq, steps: steps.map(st => ({ say: st.say, run: st.run, hi: st.hi })) };
  }
  /* Read or write 1 number (spec 1, the default plan for one number): one place a step, biggest first ("1 ten. Write 1
     in the tens place."), empty places on the left skipped, a 0 inside the number its own step ("No hundreds. Write 0. It
     holds the place."); 5 or more places: one step per period ("2 millions.", "83 thousands.", "12 ones."). */
  function readPlan(S0, P) {
    if (!S0 || !Array.isArray(S0.cols) || (S0.mode !== 'counters' && S0.mode !== 'digits')) return null;
    const cols = S0.cols.slice(), c = p => (S0.n && S0.n[p]) || 0;
    if (cols.some(p => c(p) > 9) || !cols.some(p => c(p))) return null;
    const val = milli({ cols, n: S0.n }) / 1000, ans = (P.ans || []).filter(Number.isFinite), t = String(P.text || '');
    if (ans.length) { if (!ans.some(x => near(x, val))) return null; }
    else {
      // no answer to check (or one that is not a number, "the rod"): only when the words ask to write, read or count a
      // number (design review 12 Dec: "Circle the ten: the rod or the cube?" ended "The number is 10."), the number is in
      // the words or asked for, and they have no sum in them
      const W = wordNums(t);
      if (!/\b(write|read|say)\b|\bcount\b|\bhow many\b|\b(what|which) (is )?(the |this )?number\b|\bthe number is\b|\bas a (decimal|number)\b|\bin (digits|numerals|words)\b/i.test(t)) return null;
      if (/\d\s*[+\-−–×÷=]|[+\-−–×÷=]\s*[\d(]/.test(t)) return null;
      if (W.length && !W.some(x => near(x.n, val)) && !/\b(write|what|which) (the |this )?number\b|as a (decimal|number)|\bhow many\b/i.test(t)) return null;
    }
    const E = TK.EQ, B = E.b, place = p => INFO(p)[5];
    const top = cols.find(p => c(p)), use = cols.filter(p => p <= top && (p >= 0 || c(p) || cols.some(q => q < p && c(q))) || p === 0);
    const txt = valueTxt({ cols, n: S0.n }), lead = cols.filter(p => p > top);
    // the picture: the digits stay "?" until their step; the empty places on the left stay empty
    const base = S => { S.rev = {}; S.blank = {}; lead.forEach(q => { S.blank[q] = true; }); };
    const end = lst => E.end('Each digit tells how many are in its place.', `${lst.length <= 2 ? lst.join(' and ') : lst.join(', ')} is ${B(txt)}.`);
    let steps, gl;
    if (use.length <= 4) {
      steps = use.map((p, k) => ({ say: c(p) ? `${SP('y', c(p))} ${nmN(p, c(p))}.<br>Write ${c(p)} in the ${place(p)}s place.` : `No ${plural(p)}.<br>Write 0. It holds the place.`,
        hi: [`.pv-col[data-col="${p}"]`, `[data-dg="${p}"] rect`], run: S => { if (!k) base(S); S.rev['d' + p] = true; } }));
      const lst = use.filter(p => c(p)).map(p => `${c(p)} ${nmN(p, c(p))}`);
      steps.push({ say: `${lst.join(', ')}.<br>The number is ${SP('a', txt)}.${end(lst)}`, run: S => { use.forEach(p => { S.rev['d' + p] = true; }); S.rev.n = true; S.dmA = 'n'; } });
      gl = cols.filter(p => c(p)).map(p => `<span class="eq-pv">${E.g(c(p))}<span class="eq-w">${nmN(p, c(p))}</span></span>`);
    } else {
      if (use.some(p => p < 0)) return null;                // a long number with decimals: more than 5 steps
      const PER = [[6, 'million'], [3, 'thousand'], [0, 'one']], pers = PER.map(([lo, nm]) => ({ lo, nm, ps: use.filter(p => p >= lo && p < lo + 3) })).filter(x => x.ps.length);
      const pv = x => x.ps.reduce((a, p) => a + c(p) * Math.pow(10, p - x.lo), 0), pn = (x, v) => v === 1 ? x.nm : x.nm + 's';
      steps = pers.map((x, k) => { const v = pv(x);
        return { say: v ? `${SP('y', fmt(v))} ${pn(x, v)}.` : `No ${x.nm}s.<br>Write 0 in each place. The 0s hold the places.`,
          hi: x.ps.map(p => `.pv-col[data-col="${p}"]`), run: S => { if (!k) base(S); x.ps.forEach(p => { S.rev['d' + p] = true; }); } }; });
      const lst = pers.filter(x => pv(x)).map(x => `${fmt(pv(x))} ${pn(x, pv(x))}`);
      steps.push({ say: `${lst.join(', ')}.<br>The number is ${SP('a', txt)}.${end(lst)}`, run: S => { use.forEach(p => { S.rev['d' + p] = true; }); S.rev.n = true; S.dmA = 'n'; } });
      gl = pers.filter(x => pv(x)).map(x => `<span class="eq-pv">${E.g(fmt(pv(x)))}<span class="eq-w">${pn(x, pv(x))}</span></span>`);
    }
    if (steps.length < 2 || steps.length > 5) return null;
    const giv = gl.length > 2 ? gl.join('') : gl.join('<span class="eq-w">and</span>');
    return { eq: done => `${giv}${EQOP}${E.a(txt, done)}`, steps };
  }

  /* Value of a digit (spec 1): "What is the value of the 6 in 682?" -> "Find the 6. It is in the hundreds place." then
     "6 hundreds is 600."; "The ones digit of 5,462 is" -> "Find the ones place." then "The ones digit is 2." */
  const PLACEW = '(millions?|hundred thousands?|ten thousands?|thousands?|hundreds?|tens?|ones?|tenths?|hundredths?|thousandths?)';
  function valueOf(t) {
    t = String(t || ''); const N = '(\\d[\\d,]*(?:\\.\\d+)?)';
    let m = t.match(new RegExp(`value of (?:the )?(?:digit )?(\\d)\\s+in\\s+(?:the number )?${N}`, 'i')) || t.match(new RegExp(`\\bthe (\\d) in (?:the number )?${N}\\b[^.?]*\\b(worth|stand for|represent|mean)`, 'i'));
    if (m) return { d: +m[1], n: m[2].replace(/,/g, '').replace(/\.$/, '') };
    m = t.match(new RegExp(`\\bthe ${PLACEW} digit (?:of|in) (?:the number )?${N}`, 'i')) || t.match(new RegExp(`\\bwhat digit is in the ${PLACEW} place (?:of|in) (?:the number )?${N}`, 'i'));
    if (m) { const p = pvCol(m[1].replace(/^(\w)/, x => x.toUpperCase()).replace(/s?$/, 's')); return p == null ? null : { p, n: m[2].replace(/,/g, '').replace(/\.$/, '') }; }
    return null;
  }
  function valuePlan(S0, P, q) {
    const w = mkRow(q.n); if (!w) return null;
    const ks = Object.keys(w.d).map(Number), E = TK.EQ, B = E.b, ans = (P.ans || []).filter(Number.isFinite), ntx = rowTxt(w);
    const cols = range(Math.max(...ks, 0), Math.min(...ks, 0));
    if (cols.length > 8) return null;
    const put = S => { S.mode = 'rows'; S.cols = cols.slice(); S.n = {}; cols.forEach(p => { S.n[p] = 0; }); S.rows = [{ d: Object.assign({}, w.d) }]; S.tagRow = true; S.lit = null; S.blue = []; S.out = []; S.win = []; S.tag = null; S.rev = {}; };
    const why = 'The place tells what the digit is worth.';
    if (q.p == null) {
      const at = ks.filter(p => w.d[p] === q.d); if (at.length !== 1 || !q.d) return null;    // the digit twice (or a 0): which one?
      const p = at[0], v = q.d * Math.pow(10, p), vt = numTxt(+v.toFixed(3));
      if (ans.length && !ans.some(x => near(x, v))) return null;
      return { eq: done => `<span class="eq-w">the</span>${E.g(q.d)}<span class="eq-w">in</span>${E.g(ntx)}${EQOP}${E.a(vt, done)}`, steps: [
        { say: `Find the ${SP('y', q.d)}. It is in the ${INFO(p)[5]}s place.`, run: S => { put(S); S.lit = p; }, hi: [`.pv-col[data-col="${p}"]`] },
        { say: `${q.d} ${nmN(p, q.d)} is ${SP('a', vt)}.` + E.end(why, `The ${q.d} is worth ${B(vt)}.`), run: S => { S.lit = null; S.blue = ['0_' + p]; S.tag = { p, t: vt }; } }] };
    }
    const p = q.p; if (w.d[p] == null) return null;
    const dv = w.d[p]; if (ans.length && !ans.some(x => near(x, dv))) return null;
    return { eq: done => `<span class="eq-w">${INFO(p)[5]}s digit of</span>${E.g(ntx)}${EQOP}${E.a(String(dv), done)}`, steps: [
      { say: `Find the ${INFO(p)[5]}s place.`, run: S => { put(S); S.lit = p; }, hi: [`.pv-col[data-col="${p}"]`] },
      { say: `The ${INFO(p)[5]}s digit is ${SP('a', dv)}.` + E.end('Each place holds one digit.', `The ${INFO(p)[5]}s digit of ${ntx} is ${B(dv)}.`), run: S => { S.lit = null; S.blue = ['0_' + p]; } }] };
  }

  /* × and ÷ by 10, 100, 1,000 (spec 1): "Put 47 in the chart." "Times 10: every digit moves 1 place to the left." (the
     digits slide) "Write 0 in the ones place. 47 × 10 = 470." A missing start ("? ÷ 10 = 36") puts 36 in and undoes ÷ 10. */
  function shiftOf(P) {
    const t = String(P.text || ''), N = '(\\d[\\d,]*(?:\\.\\d+)?)', K = '(10|100|1,000|1000)(?![\\d,.]\\d|\\d)';
    const ex = P.ex;
    if (ex && (ex.op === '*' || ex.op === '/') && ex.miss !== 'b' && ex.b != null) {
      if (P10[ex.b] != null && ex.a != null) return { a: ex.a, op: ex.op, k: P10[ex.b] };
      if (ex.op === '*' && P10[ex.a] != null && ex.b != null) return { a: ex.b, op: '*', k: P10[ex.a] };
      return null;
    }
    const xa = P.exA;
    if (xa && (xa.op === '*' || xa.op === '/') && P10[xa.b] != null && xa.r != null) return { r: xa.r, op: xa.op, k: P10[xa.b], miss: true };
    let m = t.match(new RegExp(`(?<![\\d.,])${N}\\s*([×÷])\\s*${K}`));
    if (m) return { a: +m[1].replace(/,/g, ''), op: m[2] === '×' ? '*' : '/', k: P10[+m[3].replace(/,/g, '')] };
    m = t.match(new RegExp(`(?<!\\d[.,]?\\s*)([×÷])\\s*${K}\\s*=\\s*${N}`));
    if (m) return { r: +m[3].replace(/,/g, ''), op: m[1] === '×' ? '*' : '/', k: P10[+m[2].replace(/,/g, '')], miss: true };
    return null;
  }
  function shiftPlan(S0, P, q) {
    const E = TK.EQ, B = E.b, K = KTXT[q.k], f = Math.pow(10, q.k), ans = (P.ans || []).filter(Number.isFinite);
    // the chart runs a (start) -> b (end); the problem's answer is b, or the missing start
    const fwd = q.miss ? (q.op === '*' ? '/' : '*') : q.op;
    const a = q.miss ? q.r : q.a, b = +(fwd === '*' ? a * f : a / f).toFixed(6);
    const want = b, A = mkRow(a), Bw = mkRow(b);
    if (!A || !Bw || !(b < 1e7) || Math.abs(b * 1000 - Math.round(b * 1000)) > 1e-6 || Math.abs(a * 1000 - Math.round(a * 1000)) > 1e-6) return null;
    if (ans.length && !ans.some(x => near(x, want))) return null;
    const ka = Object.keys(A.d).map(Number), kb = Object.keys(Bw.d).map(Number), sh = fwd === '*' ? q.k : -q.k;
    // the cards that move: a's digits without a leading 0 ("0.48"); the ones they leave empty get a 0 written (× : the
    // places right of the digits, down to the ones; ÷ : a "0." in front)
    const mv = {}; ka.forEach(p => { if (!(p === 0 && A.d[0] === 0 && ka.length > 1)) mv[p + sh] = A.d[p]; });
    const zs = kb.filter(p => mv[p] == null);
    if (kb.some(p => mv[p] != null && mv[p] !== Bw.d[p])) return null;
    const cols = range(Math.max(...ka, ...kb, 0), Math.min(...ka, ...kb, 0));
    if (cols.length > 8) return null;
    const at = mv0 => { const o = {}; Object.keys(mv0).forEach(p => { if (+p <= 6 && +p >= -3) o[p] = mv0[p]; }); return o; };
    const put = S => { S.mode = 'rows'; S.cols = cols.slice(); S.n = {}; cols.forEach(p => { S.n[p] = 0; }); S.rows = [{ d: Object.assign({}, A.d) }]; S.tagRow = false; S.lit = null; S.blue = []; S.out = []; S.win = []; S.rev = {}; };
    const at2 = at(mv); Object.keys(at2).forEach(p => { if (Bw.d[p] == null) delete at2[p]; });     // a 0 that moves past the chart's last place goes
    const opW = fwd === '*' ? `Times ${K}` : `Divide by ${K}`, side = fwd === '*' ? 'left' : 'right', pl = q.k > 1 ? 'places' : 'place';
    zs.sort((x, y) => y - x); const zw = zs.map(plural), zTxt = zs.length ? `Write 0 in the ${andList(zw)} place${zs.length > 1 ? 's' : ''}.` : 'Read the chart.';
    const at3 = Object.assign({}, Bw.d), ta = numTxt(a), tb = numTxt(b), sym = o => o === '*' ? '×' : '÷';
    const line = q.miss ? `${ta} ${sym(fwd)} ${K} = ${tb}, so ${SP('a', tb)} ${sym(q.op)} ${K} = ${ta}.` : `${ta} ${sym(q.op)} ${K} = ${SP('a', tb)}.`;
    const echo = q.miss ? `${B(tb)} ${q.op === '*' ? 'times' : 'divided by'} ${K} is ${ta}.` : `${ta} ${q.op === '*' ? 'times' : 'divided by'} ${K} is ${B(tb)}.`;
    const steps = [
      { say: `Put ${SP('y', ta)} in the chart.`, run: S => put(S) },
      { say: `${q.miss ? `Undo ${sym(q.op)} ${K}: ${fwd === '*' ? 'times' : 'divide by'} ${K}.<br>` : `${opW}: `}${q.miss ? 'Every' : 'every'} digit moves ${q.k} ${pl} to the ${side}.`,
        run: S => { S.rows = [{ d: at2, gap: zs.slice() }]; S.slide = -sh; }, anim: ctx => slideAnim(ctx) },
      { say: `${zTxt}<br>${line}` + E.end('Each place is 10 times the place on its right.', echo),
        run: S => { S.rows = [{ d: at3 }]; S.slide = 0; S.blue = zs.length ? zs.map(p => '0_' + p) : Object.keys(at3).map(p => '0_' + p); } }];
    const eq = q.miss ? done => `${E.a(tb, done)}${E.op(q.op)}${E.g(K)}${EQOP}${E.g(ta)}` : done => `${E.g(ta)}${E.op(q.op)}${E.g(K)}${EQOP}${E.a(tb, done)}`;
    return { eq, steps };
  }
  // the digits slide from where they were (s.slide places; a CSS move, so nothing to undo)
  function slideAnim(ctx) {
    const s = ctx.s, G = geo(s), k = s.slide || 0; if (!k || !ctx.v || !ctx.v.box) return null;
    const els = [...ctx.v.box.querySelectorAll('.pv-rc:not(.gap)')];
    els.forEach(el => { el.style.transition = 'none'; el.style.transform = `translate(${-k * G.cw}px,0)`; });
    void ctx.v.box.getBoundingClientRect();
    const t = setTimeout(() => els.forEach(el => { el.style.transition = 'transform .9s ease-in-out'; el.style.transform = 'translate(0,0)'; }), 30);
    return { stop: () => { clearTimeout(t); els.forEach(el => { el.style.transition = ''; el.style.transform = ''; }); } };
  }

  /* + and − (M18, the Part A demo look): a + b or a − b in counters, the problem's own numbers (whole numbers). Round 2:
     the sum may also come from the words ("A is 2,000,000. B is 5,500,000. ... B − A =") or a column sum's own cards. */
  function pmOf(S0, P) {
    const t = String(P.text || ''), ex = P.ex, v = milli({ cols: S0.cols, n: S0.n || {} }) / 1000;
    if (ex && (ex.op === '+' || ex.op === '-') && ex.miss !== 'b' && ex.b != null && ex.a != null) {
      const r = ex.op === '+' ? ex.a + ex.b : ex.a - ex.b;
      // a sum read from the problem's worked lines ("4 − 1 = 3" under a column subtraction) is not the problem's sum
      if ([ex.a, ex.b, r].some(x => near(x, v)) || (t.match(/=/g) || []).length <= 1) return { a: ex.a, op: ex.op, b: ex.b };
    }
    const L = {}; t.replace(/\b([A-Z]) is (\d[\d,]*)(?![\d,]*\.\d)/g, (m, k, x) => { L[k] = +x.replace(/,/g, ''); return m; });
    const m = t.match(/\b([A-Z])\s*([+−\-–])\s*([A-Z])\s*=/);
    if (m && L[m[1]] != null && L[m[3]] != null) return { a: L[m[1]], op: m[2] === '+' ? '+' : '-', b: L[m[3]] };
    if (/\bcolumn (addition|subtraction|method)\b/i.test(t) && Number.isInteger(v) && v > 0) {
      const s = String(v), m2 = t.match(/(\d{3,})\s*([+−\-])/);
      if (m2 && m2[1].length > s.length && m2[1].startsWith(s) && m2[1].length - s.length <= s.length) return { a: v, op: m2[2] === '+' ? '+' : '-', b: +m2[1].slice(s.length) };
    }
    return null;
  }
  function pmPlan(S0, P, ex) {
    let { a, b, r } = ex; void r;
    r = ex.op === '+' ? a + b : a - b;
    if (![a, b, r].every(v => Number.isInteger(v) && v >= 0 && v < 1e7) || !b) return null;
    const ans = (P.ans || []).filter(Number.isFinite); if (ans.length && !ans.some(x => near(x, r))) return null;
    const hi = Math.max(String(Math.max(a, r, b)).length - 1, 0), cols = range(Math.max(hi, ...S0.cols), Math.min(0, ...S0.cols));
    const dig = (v, q) => Math.floor(v / Math.pow(10, q)) % 10, E = TK.EQ;
    const nm = (q, k) => k === 1 ? INFO(q)[5] : INFO(q)[2].toLowerCase(), list = v => cols.filter(q => q >= 0 && dig(v, q)).map(q => `${dig(v, q)} ${nm(q, dig(v, q))}`);
    const ways = v => { const L = list(v); return L.length ? L.join(', ') : '0'; };
    const setN = (S, v) => { S.cols = cols.slice(); S.n = {}; cols.forEach(q => { S.n[q] = q >= 0 ? dig(v, q) : 0; }); S.rev = {}; };
    const steps = [{ say: `Make ${SP('y', fmt(a))}: ${ways(a)}.`, run: S => setN(S, a) }];
    const n = {}; cols.forEach(q => { n[q] = q >= 0 ? dig(a, q) : 0; });
    const ex1 = [];          // the exchanges, ones first
    if (ex.op === '+') {
      steps.push({ say: `Put in ${SP('y', fmt(b))}: ${ways(b)}.`, run: S => { cols.forEach(q => { if (q >= 0) S.n[q] += dig(b, q); }); } });
      cols.forEach(q => { if (q >= 0) n[q] += dig(b, q); });
      for (let q = 0; q < hi; q++) if (n[q] >= 10) { n[q] -= 10; n[q + 1] += 1; ex1.push(q); }
      const ch = ex1.map(q => `10 ${nm(q, 10)} make 1 ${nm(q + 1, 1)}`);
      if (ex1.length) steps.push({ say: `${ch.length > 2 ? ch.slice(0, 2).join('. ') + ' …' : ch.join('. ')}. Exchange.`,
        run: S => { ex1.forEach(q => { S.n[q] -= 10; S.n[q + 1] += 1; }); } });
    } else {
      // break first, then take away (column by column, ones first)
      const br = []; let why = '';
      for (let q = 0; q <= hi; q++) { const want = dig(b, q); if (n[q] >= want) continue;
        if (!why) why = `Only ${n[q]} ${nm(q, n[q])}: not enough to take away ${want}.`;
        let k = q + 1; while (k <= hi && !n[k]) k++; if (k > hi) return null;
        for (let j = k; j > q; j--) { n[j] -= 1; n[j - 1] += 10; br.push(j); } }
      const ch = br.map(j => `break 1 ${nm(j, 1)} into 10 ${nm(j - 1, 10)}`);
      if (br.length) steps.push({ say: `${why} ${(ch.length > 2 ? ch.slice(0, 2).join(', ') + ' …' : ch.join(', ')).replace(/^b/, 'B')}.`,
        run: S => { br.forEach(j => { S.n[j] -= 1; S.n[j - 1] += 10; }); } });
      steps.push({ say: `Take away ${SP('o', fmt(b))}: ${ways(b)}.`, run: S => { cols.forEach(q => { if (q >= 0) S.n[q] -= dig(b, q); }); } });
    }
    if (cols.some(q => n[q] > MAX)) return null;
    const pl = ex.op === '+', B = E.b;
    const end = E.end(pl ? `Check: ${fmt(r)} − ${fmt(b)} = ${fmt(a)}.` : `Check: ${fmt(r)} + ${fmt(b)} = ${fmt(a)}.`,
      pl ? `${fmt(a)} plus ${fmt(b)} is ${B(fmt(r))}.` : `${fmt(a)} take away ${fmt(b)} is ${B(fmt(r))}.`);
    steps.push({ say: `Read the chart: ${ways(r)}.<br>So ${fmt(a)} ${pl ? '+' : '−'} ${fmt(b)} = ${SP('a', fmt(r))}.${end}`, run: S => { S.n = {}; cols.forEach(q => { S.n[q] = q >= 0 ? dig(r, q) : 0; }); S.rev.n = true; cols.forEach(q => { S.rev['d' + q] = true; }); } });
    if (steps.length < 2 || steps.length > 6) return null;
    return { eq: done => `${E.g(fmt(a))}${E.op(ex.op)}${E.g(fmt(b))}${EQOP}${E.a(fmt(r), done)}`, steps };
  }
  // the rows chart (compare, × ÷ 10, value of a digit): a digit card per place a number has; s.lit lights a column,
  // s.blue ('row_place') turns digits blue, s.out dims rows, s.win rings rows, s.rank numbers them, s.tag shows a value
  const BLUE = '#1857b8', BLUE_SOFT = '#e3edfb';
  function rowCells(s, G, p) {
    let o = ''; const R = s.rows || [], cx = G.X(p) + G.cw / 2, h = G.RH - 18, w = Math.min(G.cw - 20, Math.max(100, h * 0.78)), fs = Math.round(Math.min(h * 0.69, w));
    R.forEach((row, r) => {
      const y0 = G.by + 8 + r * G.RH, y = y0 + 6, d = row.d[p], bl = (s.blue || []).includes(r + '_' + p), out = (s.out || []).includes(r);
      if (d != null) {
        o += `<g class="pv-rc" data-rc="${r}_${p}"${out ? ' opacity=".3"' : ''}><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card"${bl ? ` style="fill:${BLUE_SOFT};stroke:${BLUE};stroke-width:5"` : ''}/>` +
          `<text x="${cx}" y="${y + h / 2 + 4}" font-size="${fs}" font-weight="${bl ? 900 : 700}" text-anchor="middle" dominant-baseline="middle" class="t-ink"${bl ? ` style="fill:${BLUE}"` : ''}>${d}</text></g>`;
      } else if ((row.gap || []).includes(p)) {
        o += `<g class="pv-rc gap"><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card" style="stroke-dasharray:10 8;opacity:.8"/></g>`;
      } else if (s.lit === p && R.length > 1) {
        // a place this number does not have counts as 0 (shown faint while its column is lit)
        o += `<g class="pv-rc ph"${out ? ' opacity=".3"' : ''}><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card" style="stroke-dasharray:10 8;opacity:.6"/>` +
          `<text x="${cx}" y="${y + h / 2 + 4}" font-size="${Math.round(fs * 0.9)}" font-weight="700" text-anchor="middle" dominant-baseline="middle" style="fill:#98a2ad">0</text></g>`;
      }
    });
    return o;
  }
  function rowsExtra(s, G) {
    let o = ''; const R = s.rows || [];
    R.forEach((row, r) => {
      const y0 = G.by + 8 + r * G.RH, cy = y0 + (G.RH - 6) / 2, out = (s.out || []).includes(r), win = (s.win || []).includes(r), rk = s.rank && s.rank[r];
      if (G.hasPt && Object.keys(row.d).some(p => +p < 0)) o += `<circle cx="${G.X(-1) - G.PT / 2}" cy="${y0 + G.RH - 28}" r="9" class="pv-pt"${out ? ' opacity=".3"' : ''}/>`;
      if (win) o += `<rect x="1" y="${y0 + 1}" width="${G.W - 2}" height="${G.RH - 8}" rx="18" fill="none" stroke="${BLUE}" stroke-width="6"/>`;
      if (R.length > 1) {
        const x = G.lx + 14;
        if (rk) o += `<circle cx="${x + 20}" cy="${cy}" r="20" fill="${BLUE}"/><text x="${x + 20}" y="${cy + 1}" font-size="24" font-weight="800" text-anchor="middle" dominant-baseline="middle" fill="#fff">${rk}</text>`;
        o += `<text x="${x + 48}" y="${cy + 2}" font-size="38" font-weight="${win || rk ? 900 : 700}" dominant-baseline="middle" class="t-ink"${win ? ` style="fill:${BLUE}"` : ''}${out ? ' opacity=".35"' : ''}>${esc(rowTxt(row))}</text>`;
      }
    });
    if (s.tag && s.cols.includes(s.tag.p)) {
      const t = String(s.tag.t), w = Math.max(110, t.length * 27 + 34), cx = Math.min(Math.max(G.X(s.tag.p) + G.cw / 2, w / 2 + 4), G.W - w / 2 - 4), y = G.by + 8 + R.length * G.RH + 2;
      o += `<rect x="${cx - w / 2}" y="${y}" width="${w}" height="60" rx="30" style="fill:${BLUE_SOFT};stroke:${BLUE};stroke-width:4"/>` +
        `<text x="${cx}" y="${y + 32}" font-size="40" font-weight="900" text-anchor="middle" dominant-baseline="middle" style="fill:${BLUE}">${esc(t)}</text>`;
    }
    return o;
  }
  const def = {
    key: 'pvchart', aliases: ['pv100', 'pv10', 'pv1'], title: 'Place value chart', icon: '▥', place: 'band', kit: 'Counting', headH: 0, winId: 'p-pvchart', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW, 1400, ctx.s.cols.length * 170 + 120),
    init(cfg, ctx) {
      const key = ctx.key, piece = { pv100: 2, pv10: 1, pv1: 0 }[key] != null ? { pv100: 2, pv10: 1, pv1: 0 }[key] : (cfg.k && { pv100: 2, pv10: 1, pv1: 0 }[cfg.k]);
      // rows: [46, 64]: one row of digit cards per number, places lined up (compare)
      if (Array.isArray(cfg.rows) && cfg.rows.length >= 2 && cfg.rows.length <= 4) {
        const R = cfg.rows.map(mkRow);
        if (R.every(Boolean)) {
          const ks = [].concat(...R.map(w => Object.keys(w.d).map(Number))), cols = range(Math.max(...ks, 0), Math.min(...ks, 0)), n = {};
          cols.forEach(p => { n[p] = 0; });
          ctx.def.place = cols.length >= 6 ? 'band' : 'tab';
          return { cols, n, mode: 'rows', show: 'hidden', rows: R, rev: {} };
        }
      }
      const has = Object.keys(cfg).length > 0;
      let dg = cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value;
      if (!has && dg == null && piece == null) dg = 245;
      const d = pvParse(dg) || {};
      let want = (Array.isArray(cfg.cols) ? cfg.cols : typeof cfg.cols === 'string' ? cfg.cols.split(/[\s,]+/) : []).map(pvCol).filter(p => p != null);
      if (!want.length) want = [2, 1, 0];
      if (cfg.cols == null) want.push(2, 1, 0);
      Object.keys(d).forEach(k => { if (d[k] || +k < 0) want.push(+k); });       // never lose a digit
      const cols = range(Math.max(...want), Math.min(...want)), n = {};
      cols.forEach(p => { n[p] = d[p] || 0; });
      if (piece != null) { if (!cols.includes(piece)) cols.push(piece); n[piece] = (n[piece] || 0) + 1; }
      // where it goes (TOOL_AUDIT): a wide chart (6+ columns) is a band across the stage, a smaller one a tab beside the problem
      ctx.def.place = cols.length >= 6 ? 'band' : 'tab';
      const show = cfg.show === 'hidden' || cfg.show === 'number' ? cfg.show : 'tap';
      const s = { cols, n, mode: cfg.show === 'digits' ? 'digits' : 'counters', show };
      s.rev = show === 'number' ? { n: true } : {};
      if (s.mode === 'digits') cols.forEach(p => { s.rev['d' + p] = true; });
      return s;
    },
    col0: () => ({ c: {}, d: {}, k: {} }),
    fix(ctx) { const s = ctx.s; ['c', 'd', 'k'].forEach(x => { if (!s.col[x] || typeof s.col[x] !== 'object') s.col[x] = {}; }); s.n = s.n || {}; },
    sync(s) { s.cols.forEach(p => { const a = s.col.c[p] = s.col.c[p] || [], c = cnt(s, p); if (a.length > c) a.length = c; while (a.length < c) a.push(null); }); },
    read(ctx) { const s = ctx.s; return s.show === 'hidden' || s.mode === 'rows' || (ctx.loaded && !ctx.dplan) ? [] : [{ k: 'n', label: 'Number', val: valueTxt(s), big: true }]; },
    // what the model shows (tools_touch_test): the counters' number (in Counters mode), the digits on show, the number field
    shows(ctx) { const s = ctx.s; if (s.mode === 'rows') return (s.rows || []).map(rowTxt); const out = s.mode === 'counters' ? [valueTxt(s)] : []; s.cols.forEach(p => { if (ctx.shown('d' + p)) out.push(String(cnt(s, p))); }); if (s.show !== 'hidden' && ctx.shown('n')) out.push(valueTxt(s)); return out; },
    // the number is the answer: its field and its digits stay "?" (show: 'number' would show it at once)
    // the same number as base-ten blocks (Tim, 21 Dec): whole numbers up to 9,999, decimals to hundredths (under 100, a flat
    // is 1 whole); one small Blocks button in the switch row (tk.js doSwap)
    swap(ctx) {
      const s = ctx.s; if (s.mode === 'rows') return null;
      const tot = milli(s), I = Math.floor(tot / 1000), lo = Math.min(...s.cols), dec = lo < 0;
      if (lo < -2 || tot % 10 || I > (dec ? 99 : 9999)) return null;
      const PVK = { 3: 'Th', 2: 'H', 1: 'T', 0: 'O', '-1': 't', '-2': 'h' }, cols = s.cols.filter(p => p <= (dec ? 1 : 3)).map(p => PVK[p]).filter(Boolean);
      const cfg = { a: valueTxt(s).replace(/,/g, ''), op: 'show', cols };
      if (dec) cfg.whole = 'flat';
      return { k: 'base10', label: 'Blocks', ic: 'blocks', title: 'Show this number with base-ten blocks', cfg };
    },
    hideAnswer(cfg, A) { const v = W1.num(cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value); if (cfg.show === 'number' && A.hit(v)) cfg.show = 'tap'; return cfg; },
    // the picked column (a tap on it, or on one of its counters): the ones, else the lowest
    pick: ctx => { const s = ctx.s, p = ctx.sel && ctx.sel.col; return s.cols.includes(p) ? p : s.cols.includes(0) ? 0 : s.cols[s.cols.length - 1]; },
    controls(ctx) {
      if (ctx.s.mode === 'rows') return [];          // the rows chart is for looking: tap a column to light it
      const s = ctx.s, p = this.pick(ctx), hi = s.cols[0], lo = s.cols[s.cols.length - 1], nm = INFO(p)[2];
      const keep = () => { ctx.sel = { col: p }; };
      return [
        { t: 'btn', k: 'up', label: `${nm}: exchange 10 for 1`, html: 'Exchange', ic: 'make', pri: cnt(s, p) >= 10, dis: !this.canUp(s, p), why: this.why(s, 'up', p), run: () => { keep(); return this.up(ctx, p); } },
        { t: 'btn', k: 'down', label: `${nm}: break 1 into 10`, html: 'Break', ic: 'brk', dis: !this.canDown(s, p), why: this.why(s, 'down', p), run: () => { keep(); return this.down(ctx, p); } },
        s.mode === 'counters' && !ctx._heads ? { t: 'step', k: 'cn', label: nm, val: cnt(s, p), min: 0, max: MAX, inc: () => { keep(); return this.step(ctx, p, 1); }, dec: () => { keep(); return this.step(ctx, p, -1); } } : null,
        { t: 'seg', k: 'mode', label: 'Show the places with', val: s.mode, opt: true, opts: [['counters', 'Counters'], ['digits', 'Digits']], pick: v => { s.mode = v; if (v === 'digits') s.cols.forEach(q => { s.rev['d' + q] = true; }); } },
        { t: 'step', k: 'hi', label: 'Bigger places', val: hi, html: INFO(hi)[1], min: lo, max: 6, opt: true, inc: () => this.cut(ctx, hi + 1, lo), dec: () => { if (this.cut(ctx, hi - 1, lo) === false) { ctx.toast(`Take the ${INFO(hi)[2].toLowerCase()} away first`); return false; } } },
        { t: 'step', k: 'lo', label: 'Smaller places', val: -lo, html: INFO(lo)[1], min: -hi, max: 3, opt: true, inc: () => this.cut(ctx, hi, lo - 1), dec: () => { if (this.cut(ctx, hi, lo + 1) === false) { ctx.toast(`Take the ${INFO(lo)[2].toLowerCase()} away first`); return false; } } },
      ];
    },
    // Show me (round 2 spec): which plan fits the problem; none (no Show me, no Steps) for rounding and other × and ÷
    demo(ctx, P) {
      if (!ctx.start) return null;
      P = P || {};
      const S0 = JSON.parse(ctx.start), t = String(P.text || '');
      if (S0.mode === 'rows') return Array.isArray(S0.rows) && S0.rows.length > 1 ? cmpPlan(S0, P) : null;
      if (/\bround(ed|ing|s)?\b|\bnearest\b|\bestimate/i.test(t)) return null;       // the number line teaches rounding
      const sh = shiftOf(P);
      if (sh) return shiftPlan(S0, P, sh);
      if ((P.ex && (P.ex.op === '*' || P.ex.op === '/')) || /[\d)]\s*[×÷]\s*[\d(]/.test(t)) return null;
      const dv = valueOf(t);
      if (dv) return valuePlan(S0, P, dv);
      const pm = pmOf(S0, P);
      if (pm) return pmPlan(S0, P, pm);
      if (P.ex) return null;
      return readPlan(S0, P);
    },
    // a problem that compares numbers ("Which is greater? 46, 64") loads them all, one row each (spec 1)
    fromProb(c, P) {
      if (!c || c.rows) return null;
      const L = cmpNums(P && P.text, startVal(c)); if (!L) return null;
      return { k: c.k || 'pvchart', rows: L };
    },
    // no plan, no Steps: the old steps read the loaded number, which is not the answer of a rounding problem (spec 1)
    hasAnswer: ctx => !ctx.loaded || !!ctx.dplan,
    steps(ctx) {
      // a loaded problem with no Show me plan: no steps of our own (they read the loaded number, which may not be the answer)
      if (ctx.loaded && !ctx.dplan) return [];
      if (ctx.s.mode === 'rows') return [];
      const s = ctx.s, ps = s.cols.filter(p => cnt(s, p) || p >= 0), dec = Math.max(0, -Math.min(...s.cols));
      const f = m => { const I = Math.floor(m / 1000), F = Math.round(m % 1000); return fmt(I) + (dec && F ? '.' + String(F).padStart(3, '0').slice(0, dec).replace(/0+$/, '') : ''); };
      let tot = 0;
      return ps.map((p, i) => { const c = cnt(s, p), m = c * Math.pow(10, p + 3), was = tot; tot += m;
        const say = `${c} ${one(p, c)} = ${f(m)}. ` + (i ? `${f(was)} + ${f(m)} = ${f(tot)}` : `So far: ${f(tot)}`) + (i === ps.length - 1 ? `. The number is ${valueTxt(s)}.` : '');
        return { say, run: S => { S.rev['d' + p] = true; }, hi: [`.pv-col[data-col="${p}"]`, `[data-dg="${p}"] rect`] }; });
    },
    setNum(s, v) {
      if (!(v >= 0) || v >= 1e7) return false;
      const d = pvParse(String(+v.toFixed(3))); if (!d) return false;
      const ks = Object.keys(d).map(Number).filter(k => d[k] || k < 0), hi = Math.max(...s.cols, ...ks), lo = Math.min(...s.cols, ...ks);
      s.cols = range(hi, lo); s.cols.forEach(p => { s.n[p] = d[p] || 0; }); s.col.c = {};
    },
    cut(ctx, hi, lo) {
      if (hi > 6 || lo < -3 || hi < lo) return false;
      const s = ctx.s, cols = range(hi, lo);
      if (s.cols.some(p => !cols.includes(p) && cnt(s, p))) return false;
      s.cols = cols; cols.forEach(p => { if (s.n[p] == null) s.n[p] = 0; }); Object.keys(s.n).forEach(p => { if (!cols.includes(+p)) delete s.n[p]; });
    },
    answer(ctx, on) { void on; },
    summary: ctx => { const s = ctx.s; return { cols: s.cols.map(p => INFO(p)[1]), counts: s.cols.map(p => cnt(s, p)), number: valueTxt(s), mode: s.mode, coloured: Object.values(s.col.c).reduce((a, x) => a + x.filter(Boolean).length, 0) + Object.keys(s.col.d).length + Object.keys(s.col.k).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx; this.sync(s); ctx._inDraw = true; fitRoom(ctx);
      const G = geo(s), sel = ctx.sel || {}, selIds = new Set(sel.ids || []);
      // a loaded problem with no plan: its ? digits do not offer Show answer or Show steps (the loaded number is not the
      // answer of a rounding problem); ctx.shown would count them as a hidden answer
      const shown = k => ctx.loaded && !ctx.dplan ? !!(s.all || s.rev[k]) : ctx.shown(k);
      let g = '';
      // the counters in a column
      const counters = p => {
        const [, , , lab, col] = INFO(p), c = cnt(s, p); let o = '';
        for (let k = 0; k < c; k++) {
          const [cx, cy] = G.at(p, k), cc = s.col.c[p][k], fs = Math.min(18, (2 * G.r - 8) / (lab.length * 0.58));
          o += `<g class="pv-ctr${selIds.has(p + '_' + k) ? ' sel' : ''}" data-ctr="${p}_${k}"><circle class="pv-ring" cx="${cx}" cy="${cy}" r="${G.r + 4}"/><circle cx="${cx}" cy="${cy}" r="${G.r}" class="pv-disc" style="fill:${cc || col}"/>` +
            `<circle cx="${cx}" cy="${cy}" r="${G.r - 4}" class="pv-in"/><text x="${cx}" y="${cy + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${(cc || col) === '#f2b705' || cc === '#FDD835' ? 'pv-lab dk' : 'pv-lab'}" pointer-events="none">${lab}</text></g>`;
        }
        return o;
      };
      s.cols.forEach(p => {
        const [, sh, name, , col] = INFO(p), x = G.X(p), c = cnt(s, p), kc = s.col.k[p];
        g += `<g class="pv-head" pointer-events="none"><rect class="pv-hbg" x="${x + 3}" y="2" width="${G.cw - 6}" height="${HB}" rx="14" style="fill:${kc || col}"/>` +
          `<text x="${x + G.cw / 2}" y="36" font-size="38" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="t-ink">${sh}</text>` +
          `<text x="${x + G.cw / 2}" y="76" font-size="${Math.min(19, (G.cw - 12) / (name.length * 0.52))}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${name}</text></g>`;
        g += `<rect class="pv-col${sel.col === p || (s.mode === 'rows' && s.lit === p) ? ' hi' : ''}" data-col="${p}" x="${x + 3}" y="${G.by}" width="${G.cw - 6}" height="${G.bodyH}" rx="14"${kc ? ` style="fill:${kc};fill-opacity:.18"` : ''}/>`;
        if (s.mode === 'rows') g += rowCells(s, G, p);
        else if (s.blank && s.blank[p]) g += s.mode === 'digits' ? '' : `<rect x="${x + G.cw / 2 - 40}" y="${G.dy}" width="80" height="76" rx="12" class="pv-card" style="opacity:.35;stroke-dasharray:8 7"/>` + counters(p);
        else if (s.mode === 'digits') {
          const on = shown('d' + p), dc = s.col.d[p];
          g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${x + G.cw / 2 - 48}" y="${G.by + G.bodyH / 2 - 60}" width="96" height="120" rx="14" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:6"` : ''}/>` +
            `<text x="${x + G.cw / 2}" y="${G.by + G.bodyH / 2 + 4}" font-size="${c > 9 ? 64 : 86}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        } else {
          g += counters(p);
          const on = shown('d' + p), dc = s.col.d[p], cx = x + G.cw / 2;
          g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${cx - 40}" y="${G.dy}" width="80" height="76" rx="12" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:5"` : ''}/>` +
            `<text x="${cx}" y="${G.dy + 40}" font-size="${c > 9 ? 40 : 50}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        }
      });
      if (s.mode === 'rows') g += rowsExtra(s, G);
      else if (G.hasPt) { const x = G.X(-1) - G.PT / 2; g += `<circle cx="${x}" cy="${G.by + G.bodyH - 18}" r="9" class="pv-pt"/>` + (s.mode === 'counters' ? `<circle cx="${x}" cy="${G.dy + 62}" r="7" class="pv-pt"/>` : ''); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Place value chart">${g}</svg>`;
      size(ctx, G.W, G.H);
      this.heads(ctx, G); ctx._inDraw = false;
    },
    // − / + on each heading, beside its letter (the heading band lies over the chart's heading boxes, so it takes no
    // height of its own); hidden when a column is too small for them (the bar then has the column's stepper)
    heads(ctx, G) {
      const { v, s } = ctx; G = G || geo(s);
      const k = (v.pic.clientWidth || 800) / G.W, steps = s.mode !== 'rows' && stepsFit(G, k), key = s.cols.join(',') + ':' + steps + ':' + G.W + 'x' + G.H;
      if (ctx._heads !== steps) { const was = ctx._heads; ctx._heads = steps; if (was != null && !ctx._inDraw) setTimeout(() => { if (ctx.root.isConnected) ctx.draw(); }, 0); }
      if (v.head.dataset.cols === key) return; v.head.dataset.cols = key;
      v.head.innerHTML = steps ? s.cols.map(p => {
        const x = G.X(p);
        return `<div class="wy-colh w1-colh" style="left:${(x + 3) / G.W * 100}%;width:${(G.cw - 6) / G.W * 100}%;top:${2 / G.H * 100}%;height:${72 / G.H * 100}%"><button type="button" class="wy-step" data-c="${p}" data-d="-1" title="Take away 1 ${one(p, 1)}" aria-label="Take away 1 ${one(p, 1)}">${icon('minus')}</button>` +
          `<button type="button" class="wy-step" data-c="${p}" data-d="1" title="Add 1 ${one(p, 1)}" aria-label="Add 1 ${one(p, 1)}">${icon('plus')}</button></div>`;
      }).join('') : '';
    },
    step(ctx, p, d) {
      const s = ctx.s, c = cnt(s, p) + d;
      if (c < 0) { ctx.toast(`There are no ${one(p, 2)} to take away`); return false; }
      if (c > MAX) { ctx.toast(`That column is full (${MAX})`); return false; }
      s.n[p] = c; if (d > 0) s.col.c[p].push(null); else s.col.c[p].pop();
    },
    why(s, op, p) {
      if (op === 'up') return p + 1 > 6 ? 'There is no bigger place' : cnt(s, p) < 10 ? `You need 10 ${one(p, 2)} to exchange` : `The ${INFO(p + 1)[2]} column is full`;
      return p - 1 < -3 ? 'There is no smaller place' : !cnt(s, p) ? `There are no ${one(p, 2)} to break` : `The ${INFO(p - 1)[2]} column is too full`;
    },
    canUp: (s, p) => p + 1 <= 6 && cnt(s, p) >= 10 && cnt(s, p + 1) < MAX,
    canDown: (s, p) => p - 1 >= -3 && cnt(s, p) >= 1 && cnt(s, p - 1) <= MAX - 10,
    addCol(s, p) { if (s.cols.includes(p)) return; if (p > s.cols[0]) s.cols.unshift(p); else s.cols.push(p); s.n[p] = 0; s.col.c[p] = []; },
    // 10 counters (these first) -> 1 counter one place left; its colour is theirs when all 10 match
    up(ctx, p, want) {
      const s = ctx.s; if (!this.canUp(s, p)) { ctx.toast(this.why(s, 'up', p)); return false; }
      this.addCol(s, p + 1); this.sync(s);
      const a = s.col.c[p], ids = (want || []).filter(i => i < a.length).slice(0, 10);
      for (let i = a.length - 1; ids.length < 10 && i >= 0; i--) if (!ids.includes(i)) ids.push(i);
      const cs = ids.map(i => a[i]), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      ids.sort((x, y) => y - x).forEach(i => a.splice(i, 1));
      s.n[p] -= 10; s.n[p + 1] = cnt(s, p + 1) + 1; s.col.c[p + 1].push(same);
      ctx.toast(`10 ${one(p, 2)} make 1 ${one(p + 1, 1)}`);
    },
    down(ctx, p, k) {
      const s = ctx.s; if (!this.canDown(s, p)) { ctx.toast(this.why(s, 'down', p)); return false; }
      this.addCol(s, p - 1); this.sync(s);
      const a = s.col.c[p], [c] = a.splice(clamp(k == null ? a.length - 1 : k, 0, a.length - 1), 1);
      s.n[p]--; s.n[p - 1] = cnt(s, p - 1) + 10; for (let i = 0; i < 10; i++) s.col.c[p - 1].push(c || null);
      ctx.toast(`1 ${one(p, 1)} makes 10 ${one(p - 1, 2)}`);
    },
    take(ctx, p, ids) { const s = ctx.s; ids.slice().sort((x, y) => y - x).forEach(i => { if (i < cnt(s, p)) { s.n[p]--; s.col.c[p].splice(i, 1); } }); },
    parts: '[data-ctr], [data-dg], [data-col]',
    partLabel: (ctx, el) => el.dataset.ctr ? `1 ${one(+el.dataset.ctr.split('_')[0], 1)} counter` : el.dataset.dg != null ? `${INFO(+el.dataset.dg)[2]} digit` : `${INFO(+el.dataset.col)[2]} column`,
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-ctr], .wyt [data-dg], .wyt [data-col]'); if (!c) return null;
      return c.dataset.ctr ? 'c' + c.dataset.ctr : c.dataset.dg != null ? 'd' + c.dataset.dg : 'k' + c.dataset.col;
    },
    getCol(ctx, id) { const s = ctx.s, t = id[0], r = id.slice(1); if (t === 'c') { const [p, k] = r.split('_'); return (s.col.c[p] || [])[+k] || null; } return s.col[t][r] || null; },
    setCol(ctx, id, c) {
      const s = ctx.s, t = id[0], r = id.slice(1);
      if (t === 'c') { const [p, k] = r.split('_'), a = s.col.c[p]; if (a && +k < a.length) a[+k] = c; return; }
      if (c) s.col[t][r] = c; else delete s.col[t][r];
    },
    // a tap acts at once (no pop-up): a counter or a column picks that column; a digit's ? shows it, a shown digit hides
    tap(ctx, el) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]'), d = el.closest && el.closest('[data-dg]'), k = el.closest && el.closest('[data-col]'), s = ctx.s;
      if (d) { const p = +d.dataset.dg; ctx.sel = { col: p }; return ctx.act(() => { const on = ctx.shown('d' + p); s.rev['d' + p] = !on; if (on) s.all = false; }); }
      const p = c ? +c.dataset.ctr.split('_')[0] : k ? +k.dataset.col : null;
      if (p != null) { ctx.sel = { col: p }; ctx.draw(); }
    },
    // pv100 / pv10 / pv1: one more counter in that place (opens the chart if it is not open)
    piece(key) {
      const p = { pv100: 2, pv10: 1, pv1: 0 }[key];
      const live = TK.live().find(c => c.def === def && c.win);
      if (!live) return TK.open(key, { k: key });
      live.act(() => { live.s.mode = 'counters'; this.addCol(live.s, p); this.sync(live.s); return this.step(live, p, 1); });
      live.toast(`1 ${one(p, 1)} added`);
      return live;
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) ctx.act(() => this.step(ctx, +b.dataset.c, +b.dataset.d)); });
      if (window.ResizeObserver) { const ro = new ResizeObserver(() => this.heads(ctx)); ro.observe(v.pic); }
      const G = () => geo(ctx.s);
      const lift = (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.p}_${ref.k}"]`); if (el) el.classList.toggle('sel', on); };
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); if (!c || ctx.s.mode !== 'counters') return null; const [p, k] = c.dataset.ctr.split('_').map(Number); return { p, k }; },
        lift,
        over: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]), out = pnt[1] > g.H + 10 || pnt[1] < -10 || t == null && (pnt[0] < 0 || pnt[0] > g.W);
          v.box.querySelectorAll('.pv-col').forEach(r => r.classList.toggle('hi', t != null && t !== ref.p && +r.dataset.col === t));
          if (out) return { text: 'Take it away' };
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return this.canUp(s, ref.p) ? { text: `Exchange 10 for 1 ${one(ref.p + 1, 1)}`, go: true } : { text: this.why(s, 'up', ref.p) };
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return this.canDown(s, ref.p) ? { text: `Break into 10 ${one(ref.p - 1, 2)}`, go: true } : { text: this.why(s, 'down', ref.p) };
          return { text: `1 ${one(ref.p, 1)}` };
        },
        drop: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]);
          if (pnt[1] > g.H + 10 || pnt[1] < -10 || (t == null && (pnt[0] < -20 || pnt[0] > g.W + 20))) return ctx.act(() => this.take(ctx, ref.p, [ref.k]));
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return ctx.act(() => this.up(ctx, ref.p, [ref.k]));
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return ctx.act(() => this.down(ctx, ref.p, ref.k));
          ctx.draw();
        },
        ring: (ids, rect, e) => {
          const s = ctx.s, p = this._ringP; if (p == null) return ctx.draw();
          if (ids.length >= 10 && this.canUp(s, p)) return ctx.act(() => this.up(ctx, p, ids));
          ctx.sel = { col: p }; ctx.draw(); void e;
        },
        inside: r => {
          const s = ctx.s, g = G(); if (s.mode !== 'counters') return [];
          const p = colAt(s, g, r[0] + Math.min(r[2], 30), r[1] + 4); this._ringP = p; if (p == null) return [];
          const ids = [];
          for (let k = 0; k < cnt(s, p); k++) { const [cx, cy] = g.at(p, k), inn = W1.inRect(r, cx, cy); const el = v.box.querySelector(`[data-ctr="${p}_${k}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(k); }
          return ids;
        },
        good: ids => ids.length >= 10,
      });
    },
    ctrC(ctx, p, k) { const g = geo(ctx.s), [x, y] = g.at(p, k); return P2S(ctx, x, y); },
    help: [
      { demo: 'step', say: 'Tap + or − above a column to add or take away a counter.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-step[data-d="1"]') || def.ctrC(ctx, ctx.s.cols[ctx.s.cols.length - 1], 0)] }) },
      { demo: 'drag', say: 'Drag a counter one column left to exchange 10 for 1. Right breaks it into 10.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[s.cols.length - 1], g = geo(s); return { pts: [def.ctrC(ctx, p, 0), P2S(ctx, g.X(p) - g.cw * 0.2, g.by + 40), P2S(ctx, g.X(p) - g.cw * 0.5, g.by + 60)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 counters. They make 1 of the next place.', show: ctx => { const s = ctx.s, p = s.cols[s.cols.length - 1], g = geo(s); return { pts: ellipse(ctx, g.X(p) + g.cw / 2, g.by + 110, g.cw * 0.5, 110) }; } },
      { demo: 'tap', say: 'Tap a column, then Exchange 10 for 1 or Break 1 into 10.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[0], g = geo(s); return { tap: true, pts: [cnt(s, p) && s.mode === 'counters' ? def.ctrC(ctx, p, 0) : P2S(ctx, g.X(p) + g.cw / 2, g.by + 30)] }; } },
      { demo: 'field', say: 'Tap a ? to see the digit or the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || elC(ctx, '[data-dg]')] }) },
    ],
    tips: ['Ask "How many tens make 1 hundred?" before a student drags 10 tens to the Hundreds, then let them check.',
      'Counters mode is the concrete step; switch to Digits to read the same number as digit cards.',
      'Keep the digits hidden (?) and ask students to count each column first; 👁 shows them all.',
      'Ringing 10 counters is the same move as exchanging 10 real counters for 1.',
      'The gear adds thousands (Bigger places) or decimal places (Smaller places); counters are never lost.'],
    coach: [
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[s.cols.length - 1]; return R2S(ctx, g.X(p), g.by, g.cw, Math.min(g.bodyH, 160)); }, say: 'Tap a column, then use the buttons under the chart.', side: 'above' },
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[Math.max(0, s.cols.length - 2)]; return R2S(ctx, g.X(p), g.by, g.cw * 2, 120); }, say: 'Drag a counter one column left to exchange 10 for 1.', side: 'above' },
      HELPBTN],
    geo, valueTxt, cnt, pvParse,
  };
  TK.define(def);
})();
