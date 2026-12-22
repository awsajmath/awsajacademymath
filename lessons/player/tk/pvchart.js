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
  const stepsFit = (G, k, s) => G.cw * k >= 146 + Math.max(...s.cols.map(p => INFO(p)[1].length)) * 27 * k && k >= 0.72;      // 2 buttons of up to 60 px, 8 px of room, the longest letters (HTh)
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
      tries.forEach(f => { const G = geo(s, f), k = Math.min(rm.w / G.W, rm.h / G.H), st = s.mode !== 'rows' && stepsFit(G, k, s), fl = G.W * G.H * k * k;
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
  const CMPW = /\b(greater|greatest|smaller|smallest|larger|largest|bigger|biggest|less|least|lowest|highest|compare|order|fewer|fewest|most|heavier|heaviest|lighter|lightest|taller|tallest|shorter|shortest|longer|longest|older|younger)\b|[<>]/i;
  // the lesson's name can stand in the problem's words ("Compare and order numbers to 100,000"): its numbers and words are not the problem's
  const noTitle = t => { const ti = String((window.LESSON || {}).title || '').trim(); return ti.length > 7 ? String(t || '').split(ti).join(' ') : String(t || ''); };
  function cmpNums(t, v) {
    t = noTitle(t).replace(/\bbecause \d+ (?:is (?:greater|more|less) than|[<>]) \d+(?![\d,.]*\d)/gi, ' ');      // the reason's digits ("because 7 > 4") are not numbers to compare
    t = t.replace(/\(\d+ (?:tenths|hundredths)[^)]*\)/g, ' ');
    if (/\d-digit|\bis\s*_*\s*times\b/i.test(t)) return null;
    if (/\d\s*(?:kg|km|L|m)(?![A-Za-z]).*\d\s*(?:g|mL|cm|mm|m)(?![A-Za-z])|\d\s*(?:g|mL|cm|mm|m)(?=\s|\d).*\d\s*(?:kg|km|L|m)(?![A-Za-z])/.test(t) && new Set([...t.matchAll(/\d\s*(kg|km|L|mL|cm|mm|g|m)(?![A-Za-z])/g)].map(x => x[1])).size > 1) return null;      // "800 g, 1 kg"
    // "4,597,0934,597,093": two numbers with commas run together; "8,849 mB6,190 m": a unit and the next letter
    t = String(t || '').replace(/(\d,\d{3})(?=\d{1,3},\d{3})/g, '$1 ').replace(/(?<=\d) ?(?:km|cm|mm|kg|mL|m|g|L)(?=[A-Z])/g, ' ');
    const two = t.trim().match(new RegExp(`^(?:★|\\s)*${NUM}\\s+${NUM}$`)); if (two && v != null && [two[1], two[2]].some(x => near(nv(x), v))) return [nv(two[1]), nv(two[2])];
    // no compare: a digit to fill in ("12 ,345 < 127,345"), equal numbers to find, a number said in tenths or hundredths, two units, "=" already there
    if (/\d ,\d{3}|\d,\s?[_□]|[_□]\s?,?\d/.test(t) || /\bequal to\b|=\s*(tenths|hundredths)|missing digit/i.test(t)) return null;
    if (!CMPW.test(t) || /\d\s*[+\-−–×÷*]\s*\d|\d\s+(more|less|fewer) than|\bround/i.test(t) || v == null) return null;
    let L = wordNums(t);
    if ((!L.some(x => near(x.n, v)) || L.some(x => x.n >= 1e7)) && Number.isInteger(v)) {
      // "25402600": two numbers of the same length run together (the problem's cards have no space between them)
      const sv = String(v);
      L = [].concat(...L.map(x => { const s = x.s; if (s.length > sv.length && !s.includes('.') && s.length % sv.length === 0) {
        const ch = s.match(new RegExp(`.{${sv.length}}`, 'g')); if (ch.includes(sv) && ch.every(c => !/^0\d/.test(c))) return ch.map(c => ({ s: c, n: +c })); } return [x]; }));
    }
    const last2 = /[<>]/.test(t) && t.match(new RegExp(`(?<![\\d.,])${NUM}\\s+(?:_+\\s*)?${NUM}\\s*\\.?\\s*$`));
    if (last2 && [nv(last2[1]), nv(last2[2])].some(x => near(x, v))) L = [1, 2].map(i => ({ s: last2[i], n: nv(last2[i]) }));
    // "538,204 538,402  87,650 87,560": two comparisons; the first one, or the one with the set-up's number
    if (/Write\s*[<>]/i.test(t) && L.length === 4) { const i = near(L[0].n, v) || near(L[1].n, v) ? 0 : 2; L = L.slice(i, i + 2); }
    // "247612247162 247,612 247,162": the digits in the picture's chart run together before the numbers themselves
    L = L.filter(x => x.n < 1e7 || L.length < 3);
    const out = []; L.forEach(x => { if (!out.some(y => near(y, x.n))) out.push(x.n); });
    if (out.length > 2) { const S2 = out.map(x => numTxt(x).replace(/,/g, '')), j = S2.findIndex((x, i) => x === S2.filter((_, k) => k !== i).join('')); if (j >= 0) out.splice(j, 1); }      // "14 and 20 ... 1420"
    if (out.length === 1 && L.length === 2 && /</.test(t) && near(out[0], v)) return [v, v];
    if (out.length < 2 || out.length > 4 || !out.some(x => near(x, v)) || out.some(x => !(x >= 0 && x < 1e7) || !mkRow(x))) return null;
    return out;
  }
  function cmpPlan(S0, P) {
    const t = noTitle(P.text), R = S0.rows, N = R.length, vals = R.map(rowVal), txt = R.map(rowTxt);
    if (N < 2 || N > 4) return null;
    const ord = /\border\b|\b(smallest|least|lowest) to\b|\b(greatest|largest|biggest|highest) to\b|ascending|descending/i.test(t);
    if (ord) return orderPlan(S0, P);
    const tgt = /\b(smaller|smallest|less|least|lowest|fewer|fewest|lighter|lightest|shorter|shortest|younger)\b/i.test(t) && !/\b(greater|greatest|larger|largest|bigger|biggest|more|most|heavier|taller|longer|older)\b/i.test(t) ? 'min' : 'max';
    if (N === 2 && near(vals[0], vals[1])) return /[<>]/.test(t) ? samePlan(R) : null;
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
    // the problem's answer is another number (an answer of single digits, "2 < 4", is the place that decides)
    if (ans.length && !ans.some(x => near(x, vals[cand[0]])) && ans.some(x => x >= 10 || x % 1 || vals.some(y => near(x, y)))) return null;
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

  // Write <, > or =: two numbers with the same digit in every place
  function samePlan(R) {
    const T = rowTxt(R[0]), ks = Object.keys(R[0].d).map(Number).sort((x, y) => y - x), E = TK.EQ, h = Math.ceil(ks.length / 2), A = ks.slice(0, h), C = ks.slice(h); if (!C.length) return null;
    const st = (L, w) => ({ hi: L.map(p => `.pv-col[data-col="${p}"]`), say: `${w} ${andList(L.map(plural))}.<br>The digits are the same.`, run: S => { S.lit = L; S.blue = []; S.out = []; S.win = []; } });
    return { eq: done => `${E.g(T)}${E.a('=', done)}${E.g(T)}`, steps: [st(A, 'Look at the'), st(C, 'Look at the'), { say: `Every place is the same.<br>${T} ${SP('a', '=')} ${T}.` + E.end('Same digits in the same places: same number.', `The numbers are ${E.b('equal')}.`), run: S => { S.lit = null; S.win = []; S.blue = ks.flatMap(p => ['0_' + p, '1_' + p]); } }] };
  }

  // the equation row keeps one line beside Show me | Try it and the buttons (design review 12 Dec: 3 numbers pushed the
  // gear under the switch): a long equation (n chars, k chips) is drawn smaller, down to 60% of its size
  const fitEq = (h, n, k) => { const est = n * 23 + k * 42; return est <= 540 ? h : `<span class="pv-eqfit" style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:${Math.max(0.6, 540 / est).toFixed(2)}em">${h}</span>`; };
  // the same, measured (22 Dec): the whole row, answer and all, in the width the equation has, on one line; never under 55%
  function fitRow(ctx, eq) {
    // chips that shrink with their letters; a row that would go under 58% keeps 72% and takes 2 lines
    const chip = x => x.replace(/<span class="eq-(g|a|w|op)"(?! style)/g, (m, c) => `<span class="eq-${c}" style="padding:${c === 'g' || c === 'a' ? '0 .22em' : '0'};margin:0${c === 'w' ? ' .12em' : ''}"`).replace(/<span class="eq-box"(?! style)/g, '<span class="eq-box" style="margin:0"');
    const bare = x => { const m = /^<span class="pv-eqfit"[^>]*>([\s\S]*)<\/span>$/.exec(x); return chip(m ? m[1] : x); };
    let k = null, wAt = 0;
    return done => {
      const h = eq(done), full = eq(true) || '', box = ctx.root && ctx.root.querySelector('.wy-eqn'), W = box ? box.clientWidth : 0; if (!h) return h;
      if (W > 60 && W !== wAt) {
        const m = document.createElement('span'); m.style.cssText = 'position:absolute;left:0;top:0;visibility:hidden;display:inline-flex;align-items:center;gap:.18em;white-space:nowrap;width:max-content'; box.appendChild(m);
        const wide = () => { m.innerHTML = bare(full); const a = m.offsetWidth; m.innerHTML = bare(h); return Math.max(a, m.offsetWidth); };
        k = 1; for (let i = 0; i < 4; i++) { m.style.fontSize = k + 'em'; const b = wide(); if (b <= W - 6) break; k = k * (W - 6) / b - 0.005; }
        m.remove(); wAt = W;
      }
      if (k == null) { const n = full.replace(/<[^>]+>/g, '').length, c = (full.match(/eq-(g|a|op)/g) || []).length, e = n * 19 + c * 22; k = e > 360 ? 360 / e : 1; }
      const two = k < 0.58;
      return `<span class="pv-eqfit" style="display:inline-flex;align-items:center;justify-content:center;gap:.18em;${two ? 'flex-wrap:wrap' : 'white-space:nowrap'};font-size:${(two ? 0.72 : k).toFixed(3)}em">${bare(h)}</span>`;
    };
  }
  /* which number has a 5 in the tenths? (22 Dec): the numbers in rows, the place lit, then the row with that digit */
  const pickOf = t => t.match(new RegExp(`\\b(?:has|with|have) an? (\\d) in the ${PW} (?:place|column)?`, 'i')) || t.match(new RegExp(`\\b(?:has|with|have) (\\d) in the ${PW}`, 'i')) || t.match(new RegExp(`\\b(?:has|with|have) (\\d) ${PW}\\b`, 'i'));
  function pickNums(P, v) {
    const t = probWords(P), m = pickOf(t); if (!m || !/which|circle|find/i.test(t)) return null;
    const L = []; [...t.slice(m.index + m[0].length).replace(/[a-h]\)/g, ' ').matchAll(new RegExp(NUM, 'g'))].forEach(x => { const n = nv(x[1]); if (!L.some(y => near(y, n))) L.push(n); });
    if (L.length < 2 || L.length > 4 || !L.some(x => near(x, v)) || L.some(x => !mkRow(x))) return null;
    return L.filter(x => dAt(x, pOf(m[2])) === +m[1]).length === 1 ? L : null;
  }
  function pickPlan(S0, P) {
    const m = pickOf(probWords(P)); if (!m) return null;
    const p = pOf(m[2]), d = +m[1], R = S0.rows, vals = R.map(rowVal), w = vals.findIndex(v => dAt(v, p) === d), ans = (P.ans || []).filter(Number.isFinite), T = R.map(rowTxt), E = TK.EQ;
    if (w < 0 || (ans.length && !ans.some(x => near(x, vals[w])))) return null;
    return { eq: done => `<span class="eq-w">${d} in the ${INFO(p)[5]}s place:</span>${E.a(T[w], done)}`, steps: [
      { hi: [`.pv-col[data-col="${p}"]`], say: `Look only at the ${plural(p)} place.`, run: S => { S.lit = p; S.blue = []; S.out = []; S.win = []; } },
      { say: `The digits are ${andList(vals.map(v => String(dAt(v, p))))}.<br>Find the ${SP('y', d)}.`, run: S => { S.lit = p; S.out = vals.map((_, i) => i).filter(i => i !== w); } },
      { say: `${SP('a', T[w])} has ${d} ${nmN(p, d)}.` + E.end('The place tells what the digit is worth.', `${E.b(T[w])} has ${d} ${nmN(p, d)}.`), run: S => { S.lit = null; S.blue = [w + '_' + p]; S.out = []; S.win = [w]; } }] };
  }
  /* Order 3 or 4 numbers (design review 12 Dec): one decision a step, in the direction the problem asks (smallest first for
     "smallest to greatest"): "Look at the biggest place first: the ten thousands." "5,550 has no ten thousands. It is the
     smallest." (its row numbered 1 and dimmed) "50,500 and 55,000: same ten thousands. Look at the thousands: 0 and 5."
     "0 thousands is less. So 5,550 < 50,500 < 55,000." More than 5 steps: no plan. */
  function orderPlan(S0, P) {
    const t = noTitle(P.text), R = S0.rows, N = R.length, vals = R.map(rowVal), txt = R.map(rowTxt);
    if (N < 2 || N > 4 || new Set(vals.map(v => v.toFixed(3))).size < N) return null;
    const an = (P.ans || []).filter(Number.isFinite); if (an.length > 2 && !vals.every(v => an.some(x => near(x, v)))) return null;      // the order in the answer has other numbers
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
  // the number in the set-up is not what the problem is about: a number line, an order, a comma, a mistake to find
  const otherJob = t => /\bhalfway|number line|missing numbers|\border\b|\bcompare\b|greater|smaller|smallest|largest|greatest|how far|commas?\b|\bexchange\b|\bcorrect\b|\btrue\b|\bestimate|\bmatch\b|\bwhich (sum|addition)|\bin the table\b/i.test(t);
  function asksNumber(P, val) {
    const t = probWords(P), W = wordNums(t);
    if (!/\b(write|read|say)\b|\bcount\b|\bhow many\b|\b(what|which) (is )?(the |this )?number\b|\bthe number (is|the arrow)\b|\bas a (decimal|number|numeral)\b|\bin (digits|numerals|words)\b|(ones?|tens?|hundreds?|tenths?|hundredths?)\s*(=|is)\s*(\?|_|\.|$)/i.test(t)) return false;
    if (/\d\s*[+\-−–×÷=]|[+\-−–×÷=]\s*[\d(]/.test(t) || otherJob(t)) return false;
    return !(W.length && !W.some(x => near(x.n, val)) && !/\b(write|what|which) (is )?(the |this )?number\b|as a (decimal|number)|\bhow many\b|\bthe number is\b|(ones?|tens?|hundreds?|thousands?|tenths?|hundredths?)\s*(=|is)/i.test(t));
  }
  const NOREAD = /Write <|[<>] or =|\bwhich number has\b|\btakes? away\b|\b(?:how many|there are) [_ ]*(?:ones|tens|hundreds|thousands|ten thousands|tenths|hundredths) (?:are|make|in|equal)\b|\d has [_ ]*(?:ones|tens|hundreds|thousands)\b/i;
  // the problem asks for this number (to read, write or count it)
  function canRead(P, val) {
    const ans = (P.ans || []).filter(Number.isFinite);
    // the problem is about another job with this number (compare it, how many tens are in it, take some away)
    if (NOREAD.test(P.text || '')) return false;
    // no answer to check (or one that is not a number, "the rod"): only when the words ask to write, read or count a
    // number (design review 12 Dec: "Circle the ten: the rod or the cube?" ended "The number is 10.")
    if (!ans.length) return asksNumber(P, val);
    // the answer is this number, and the words do not give it (a sum with 17 in it is not "write 17")
    const tx = probWords(P), sum = /\d\s*[+\-−–×÷]\s*(\d|_|=)|[+\-−–×÷]\s*=/.test(tx);
    return ans.some(x => near(x, val)) && !otherJob(tx) && !((sum || ans.length > 2) && wordNums(tx).some(x => near(x.n, val)));
  }
  function readPlan(S0, P) {
    if (!S0 || !Array.isArray(S0.cols) || (S0.mode !== 'counters' && S0.mode !== 'digits')) return null;
    const cols = S0.cols.slice(), c = p => (S0.n && S0.n[p]) || 0;
    if (cols.some(p => c(p) > 9) || !cols.some(p => c(p))) return null;
    const val = milli({ cols, n: S0.n }) / 1000, ans = (P.ans || []).filter(Number.isFinite);
    if (!canRead(P, val)) return null;
    const E = TK.EQ, B = E.b, place = p => INFO(p)[5];
    const top = cols.find(p => c(p)), use = cols.filter(p => p <= top && (p >= 0 || c(p) || cols.some(q => q < p && c(q))) || p === 0);
    const vt0 = valueTxt({ cols, n: S0.n }), txt = /\.\d*0$/.test(vt0) && !probWords(P).includes(vt0) ? numTxt(val) : vt0, lead = cols.filter(p => p > top);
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
    let m = t.match(new RegExp(`value of (?:the )?(?:digit )?(\\d)\\s+in\\s+(?:the number )?${N}`, 'i')) || t.match(new RegExp(`\\bthe (\\d) in (?:the number )?${N}\\b[^.?]*\\b(worth|stand for|represent|mean)`, 'i'))
      || t.match(new RegExp(`what is the (\\d) worth in ${N}`, 'i')) || t.match(new RegExp(`value of the (\\d)\\.\\s+${N}(?!\\s*[:\\d])`, 'i'));
    if (!m) { const k = t.match(new RegExp(`\\bin ${N},? (?:what is |how much is )?(?:the )(\\d) (?:is )?(?:worth|stand|represent)`, 'i')); if (k) m = [0, k[2], k[1]]; }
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
    const t = probWords(P), N = '(\\d[\\d,]*(?:\\.\\d+)?)', K = '(10|100|1,000|1000)(?![\\d,.]\\d|\\d)';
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
    m = t.match(new RegExp(`(10|100|1,000) times (?:the (?:size|value) of|as (?:much|many|big) as|bigger than|greater than) ${N}`, 'i')); if (m && !/\bvalue of the\b/i.test(t)) return { a: +m[2].replace(/,/g, ''), op: '*', k: P10[+m[1].replace(/,/g, '')] };
    m = t.match(new RegExp(`one[- ](tenth|hundredth) (?:of|the size of|as much as) ${N}`, 'i')); if (m) return { a: +m[2].replace(/,/g, ''), op: '/', k: /tenth/i.test(m[1]) ? 1 : 2 };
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

  /* ================================================================ one number, one question (22 Dec): the place value
     problems that the chart, the base-ten blocks and the arrow cards share, read from the problem's words and worked
     through in the same words in all three. placeRead(P, v) -> null, or
       { kind, v: the number to show first, steps: [{ say, lit: [places], open: [places], v: the number now, blue: [places],
         tag: { p, t }, brk: a place whose 1 is broken into 10 }], eq }
     A step only says what changes; each tool draws it its own way. The answer is blue in the last step only, which ends
     with Why and Class echo. The kinds: round · times (the 5 in 500 is 10 times the 5 in 50) · value (of a digit) · words
     (76 -> seventy-six) · count (how many tens, how many ones) · parts (346 = 300 + ? + 6) · change (10 more, 3 counters
     more, the next number) · shift (× ÷ 10, 100, 1,000) · tens (70 × 4 = 28 tens) · ten (10 tens make 1 hundred) */
  const PNAME = { million: 6, 'hundred thousand': 5, 'ten thousand': 4, thousand: 3, hundred: 2, ten: 1, one: 0, tenth: -1, hundredth: -2, thousandth: -3 };
  const PW = '(hundred thousandth|ten thousandth|hundred thousand|ten thousand|thousandth|hundredth|tenth|million|thousand|hundred|ten|one)s?';
  const pOf = w => PNAME[String(w).toLowerCase().replace(/s$/, '')];
  const E3 = v => Math.round(v * 1000), fromE3 = m => numTxt(m / 1000), dAt = (v, p) => Math.floor(E3(v) / Math.pow(10, p + 3) + 1e-9) % 10;
  const topP = v => Math.max(0, String(Math.floor(v)).length - 1);
  const ORD = '(?:I Do|We Do|You Do|Extra Practice|Warm-?up|Exit(?: ticket)?|Check)';
  // the problem's own words: no lesson title, section name, stars or the Steps buttons (they have numbers and "round" in them)
  function probWords(P) {
    let t = String(P.text || '').replace(/MMake it\s*›?\s*/g, ' ').replace(/SSee it\s*›?\s*/g, ' ').replace(/WWrite it\s*›?\s*/g, ' ').replace(/KKnow it/g, ' ').replace(/★/g, ' ').replace(/\s+/g, ' ').trim();
    t = t.replace(new RegExp('^' + ORD, 'i'), '').trim();
    const ti = String((window.LESSON || {}).title || '').trim(); if (ti && t.startsWith(ti)) t = t.slice(ti.length).trim();
    // the answer printed after the problem runs into it: "Find 24 ÷ 10.24 ÷ 10 = 2.4", "37 = 30 + 3730"
    t = t.replace(/(\d[\d,.]*) ?([×÷+−]) ?(\d[\d,]*)\.\1 ?\2 ?\3(?= ?=)/g, '$1 $2 $3. $1 $2 $3').replace(/(?<![\d.])(\d+) = (\d+) \+ \1\2(?!\d)/g, '$1 = $2 + ?');
    t = t.replace(/([A-Za-z]{2}[.:])(?=\d)/g, '$1 ');
    return t.replace(/\bQR\s*(?=\d)|(?<=\d)\s*(?:dh|cm|km|kg|mL|dirhams?|riyals?)\b|\$(?=\d)/g, ' ').replace(/\s+/g, ' ').trim();
  }
  const NUM = '(\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', nv = x => +String(x).replace(/,/g, '');
  const wordsOfN = n => { const W = window.AwsajP1 && window.AwsajP1.words; if (!W) return null;
    // American style, as in the lessons: "two hundred nineteen thousand, five hundred sixty-three" (no "and")
    const u = x => W(x).replace(/ and /g, ' '), th = Math.floor(n / 1000), r = n % 1000; return n < 1000 ? u(n) : u(th) + ' thousand' + (r ? ', ' + u(r) : ''); };
  const A1 = x => SP('a', x), Y1 = x => SP('y', x), EE = () => TK.EQ;
  function placeRead(P, v0) {
    const t = probWords(P), ans = (P.ans || []).filter(Number.isFinite), v = nv(v0), E = EE(), B = E.b, has = x => ans.some(y => near(y, x)), okR = x => !ans.length || has(x);
    if (!Number.isFinite(v) || !mkRow(v)) return null;
    const inT = x => { const s = String(x).replace('.', '\\.'); return new RegExp(`(?<![\\d.])${s}(?!\\d|\\.\\d)`).test(t.replace(/(\d),(?=\d{3})/g, '$1')); };
    const N = numTxt(v), pl = p => plural(p), n1 = p => INFO(p)[5];
    let m;

    /* ---- round to a place: the digit in that place, the next digit, stay or go up */
    if (/\bround|nearest|estimate/i.test(t)) {
      const TG = [...t.matchAll(new RegExp(`nearest\\s+(?:${PW}\\b|(whole number|riyal|dollar|1,000,000|100,000|10,000|1,000|1000|100|10)\\b)`, 'gi'))].map(x => x[1] ? pOf(x[1]) : /whole|riyal|dollar/i.test(x[2]) ? 0 : String(nv(x[2])).length - 1);
      const dp = t.match(/to (\d|one|two) decimal places?/i); if (dp) TG.push(-({ one: 1, two: 2 }[dp[1].toLowerCase()] || +dp[1]));
      const title = String((window.LESSON || {}).title || '').match(/nearest ([\d,]+)/i); if (!TG.length && title && /\brounds to\b/i.test(t)) TG.push(String(nv(title[1])).length - 1);
      const more = t.match(/nearest 10, 100 and 1,000/i); if (more) TG.push(1, 2, 3);
      const set = [...new Set(TG)]; if (set.length > 1) return roundAll(v, set, t, ans); if (set.length !== 1 || set[0] == null || !inT(v)) return null;
      const arrow = new RegExp(`(?<![\\d.,])${N.replace(/\./g, '\\.')} ?→`).test(t), claim = new RegExp(`${N.replace(/\./g, '\\.')} rounds to\\s*_*\\.?$`).test(t);
      if ((!arrow && /→/.test(t)) || /\bcircle all\b|true|false|smallest|greatest whole|numbers? that rounds?|which number/i.test(t)) return null;
      const plainRound = new RegExp(`\\bround\\s+\\$?${numTxt(v).replace(/[.]/g, '\\.')}(?![\\d])`, 'i').test(t) && (t.match(/\bround\b/gi) || []).length === 1;
      const others = plainRound ? [] : wordNums(t.replace(/to \d decimal places?/i, ' ').replace(/\b[a-h]\)/g, ' ')).map(x => x.n);
      const p = set[0], u = Math.pow(10, p + 3), M = E3(v); if (!(p > -3) || M % u === 0) return null;
      const lo = Math.floor(M / u) * u, hi = lo + u, d = dAt(v, p), nx = dAt(v, p - 1), up = nx >= 5, R = (up ? hi : lo) / 1000;
      if (!okR(R) || (!arrow && !claim && ans.length > 1 && ans.some(x => !near(x, R) && !inT(x))) || p > topP(v) + 1) return null;
      if (!arrow && !ans.length && others.filter(x => !near(x, v) && !near(x, Math.pow(10, p)) && Math.abs(E3(x) - M) > u * 1.01).length) return null;
      const f = x => { const s = numTxt(x / 1000); if (p >= 0) return s; const [i, k = ''] = s.split('.'); return i + '.' + k.padEnd(-p, '0'); }, near1 = p > 0 ? fmt(Math.pow(10, p)) : p === 0 ? 'whole number' : n1(p), half = f(lo / 1) && fromE3(lo + u / 2);
      return { kind: 'round', v: N, eq: done => `<span class="eq-w">Round</span>${E.g(N)}<span class="eq-op">→</span>${E.a(f(up ? hi : lo), done)}`, steps: [
        { say: `Round to the nearest ${near1}.<br>Find the ${pl(p)}: ${Y1(d)}.`, lit: [p], open: 'all' },
        { say: `${N} is between ${f(lo)} and ${f(hi)}.<br>Halfway is ${half}.`, lit: [p], open: 'all' },
        { say: `Look at the next place: ${nx} ${nmN(p - 1, nx)}.<br>${nx >= 5 ? (M === lo + u / 2 ? 'It is halfway. Halfway rounds up.' : `5 or more: ${N} is closer to ${f(hi)}.`) : `Less than 5: ${N} is closer to ${f(lo)}.`}`, lit: [p - 1], open: 'all' },
        { say: `${N} rounds to ${A1(f(up ? hi : lo))}.` + E.end(M === lo + u / 2 ? 'Halfway rounds up.' : `${N} is ${up ? 'more' : 'less'} than halfway (${half}).`, `${N} rounds to ${B(f(up ? hi : lo))}.`), v: numTxt(R), lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- the 5 in 500 and the 5 in 50: 10 times */
    m = t.match(new RegExp(`the (\\d) in ${NUM} and the \\1 in ${NUM}`, 'i'));
    let a = 0, b = 0;
    if (m) { a = nv(m[2]); b = nv(m[3].replace(new RegExp(`\\.${String(nv(m[2])).replace('.', '\\.')}$`), '')); if (!(b < a)) { const s = String(m[3]).split('.')[0]; b = nv(s); } }
    else { m = t.match(new RegExp(`the (\\d) in the ${PW} place and the \\1 in the ${PW} place`, 'i')); if (m) { a = +m[1] * Math.pow(10, pOf(m[2])); b = +m[1] * Math.pow(10, pOf(m[3])); } }
    let dvd = null;
    if (!m) { m = t.match(new RegExp(`compare the two (\\d)s in ${NUM}`, 'i')); const ps = m && near(nv(m[2]), v) ? topDown(v).filter(p => dAt(v, p) === +m[1]) : []; if (ps.length === 2) [a, b] = ps.map(p => +(m[1] * Math.pow(10, p)).toFixed(3)); else m = null; }
    if (!m) { m = t.match(new RegExp(`(?<![\\d.])${NUM} is (?:_+ )?times ${NUM}`, 'i')) || (dvd = t.match(new RegExp(`(?<![\\d.,])${NUM} ÷ ${NUM}(?![\\d,]*\\d)(?!\\s*=\\s*\\d+\\.?$)`))); const x = m && nv(m[1]), y = m && nv(m[2]), one = z => topDown(z).filter(p => dAt(z, p)), px = m && mkRow(x) && mkRow(y) ? one(x) : [], py = px.length ? one(y) : [];
      if (px.length === 1 && py.length === 1 && dAt(x, px[0]) === dAt(y, py[0]) && y >= (dvd ? 10 : 0) && (near(v, x) || near(v, y)) && !/how many|share|each/i.test(t)) { m = [0, dAt(x, px[0])]; a = x; b = y; } else { m = null; dvd = null; } }
    if (m && (dvd || /times/i.test(t)) && a > b && b > 0) {
      const d = +m[1], pa = Math.round(Math.log10(a / d)), pb = Math.round(Math.log10(b / d)), k = pa - pb, K = Math.pow(10, k);
      if (near(d * Math.pow(10, pa), a) && near(d * Math.pow(10, pb), b) && k > 0 && k < 4 && okR(K)) return { kind: 'times', v: numTxt(b), hold: pa, eq: dvd ? done => `${E.g(numTxt(a))}${E.op('/')}${E.g(numTxt(b))}${EQOP}${E.a(fmt(K), done)}` : done => `${E.g(numTxt(a))}${EQOP}${E.a(fmt(K), done)}${E.op('*')}${E.g(numTxt(b))}`, steps: [
        { say: `${numTxt(b)} is ${d} ${nmN(pb, d)}.`, lit: [pb], open: 'all', v: numTxt(b) },
        { say: `${numTxt(a)} is ${d} ${nmN(pa, d)}.<br>The ${d} moves ${k} place${k > 1 ? 's' : ''} to the left.`, lit: [pa], open: 'all', v: numTxt(a) },
        { say: `${k > 1 ? Array(k).fill('10').join(' × ') + ` = ${fmt(K)}. ` : ''}So ${numTxt(a)} is ${dvd ? fmt(K) : A1(fmt(K))} times ${numTxt(b)}.${dvd ? `<br>${numTxt(a)} ÷ ${numTxt(b)} = ${A1(fmt(K))}.` : ''}` + E.end('One place to the left is 10 times as much.', dvd ? `${numTxt(a)} divided by ${numTxt(b)} is ${B(fmt(K))}.` : `${numTxt(a)} is ${B(fmt(K))} times ${numTxt(b)}.`), v: numTxt(a), lit: [], open: 'all', blue: [pa] }] };
    }

    /* ---- the value of a digit (also "each 6 in 6,600", "the 8 is worth, the 7 is worth") */
    const q = valueOf(t);
    if (q && near(nv(q.n), v)) {
      const r = valuePlan(null, P, q); if (!r) return null;
      const p = q.p != null ? q.p : Object.keys(mkRow(v).d).map(Number).find(x => mkRow(v).d[x] === q.d), d = dAt(v, p), vt = numTxt(d * Math.pow(10, p));
      return { kind: 'value', v: N, eq: r.eq, steps: [Object.assign({}, r.steps[0], { lit: [p], open: 'all', run: null }), Object.assign({}, r.steps[1], { lit: [p], open: 'all', blue: [p], tag: q.p == null ? { p, t: vt } : null, run: null })] };
    }
    m = t.match(new RegExp(`(?:value of|write the value of) each (\\d) in ${NUM}`, 'i'));
    let D2 = m && near(nv(m[2]), v) ? topDown(v).filter(p => dAt(v, p) === +m[1]) : null;
    if (!D2) { m = t.match(/\bthe (\d) has a (greater|smaller|bigger) value than the (\d)/i); if (m && inT(v)) { const f = d => topDown(v).filter(p => dAt(v, p) === d); if (f(+m[1]).length === 1 && f(+m[3]).length === 1) D2 = [f(+m[1])[0], f(+m[3])[0]]; } }
    if (D2 && D2.length === 2) {
      const val = p => numTxt(dAt(v, p) * Math.pow(10, p)), [p1, p2] = D2;
      if (!ans.length || (has(nv(val(p1))) && has(nv(val(p2))))) return { kind: 'value', v: N, eq: null, steps: [
        { say: `Find the ${Y1(dAt(v, p1))} in the ${n1(p1)}s place.<br>${dAt(v, p1)} ${nmN(p1, dAt(v, p1))} is ${val(p1)}.`, lit: [p1], open: 'all' },
        { say: `Find the ${Y1(dAt(v, p2))} in the ${n1(p2)}s place.<br>${dAt(v, p2)} ${nmN(p2, dAt(v, p2))} is ${val(p2)}.`, lit: [p2], open: 'all' },
        { say: `The values are ${A1(val(p1))} and ${A1(val(p2))}.` + E.end('The place tells what the digit is worth.', `${B(val(p1))} and ${B(val(p2))}.`), lit: [], open: 'all', blue: [p1, p2] }] };
    }

    /* ---- which place is the 7 in? */
    m = t.match(new RegExp(`\\bin ${NUM},? (?:which|what) (?:column|place) is the (\\d)`, 'i')); if (!m) { const k = t.match(new RegExp(`${NUM}: (?:which place is the (\\d)|the (\\d) is in (?:which|what) place)`, 'i')); if (k) m = [0, k[1], k[2] || k[3]]; }
    if (m && near(nv(m[1]), v)) {
      const at = topDown(v).filter(p => dAt(v, p) === +m[2]), p = at[0]; if (at.length !== 1) return null;
      const rt = []; for (let q = Math.min(0, ...topDown(v)); q < p; q++) rt.push(q);
      return { kind: 'where', v: N, eq: done => `<span class="eq-w">the</span>${E.g(m[2])}<span class="eq-w">in</span>${E.g(N)}${EQOP}${E.a(pl(p), done)}`, steps: [
        { say: `Find the ${Y1(m[2])} in ${N}.`, lit: [p], open: 'all' },
        ...(rt.length && p > 0 && v % 1 === 0 ? [{ say: `Count the places from the right:<br>${rt.concat(p).slice(0, rt.length > 3 ? 3 : 9).map(q => INFO(q)[5] + 's').join(', ')}${rt.length > 3 ? ' ...' : ''}`, lit: rt, open: 'all' }] : []),
        { say: `The ${m[2]} is in the ${A1(pl(p))} place.` + E.end('Each place has its own name.', `The ${m[2]} is in the ${B(pl(p))} place.`), lit: [], open: 'all', blue: [p] }] };
    }
    /* ---- 832 has ? tens: the digit in that place */
    m = t.match(new RegExp(`(?<![\\d.,])${NUM} has (?:_+ )?${PW}(?=[ .]|$)`, 'i'));
    if (m && near(nv(m[1]), v) && has(dAt(v, pOf(m[2]))) && topP(v) > pOf(m[2]) && !/true|says|right/i.test(t)) {
      const p = pOf(m[2]), d = dAt(v, p);
      return { kind: 'where', v: N, eq: done => `${E.g(N)}<span class="eq-w">has</span>${E.a(d, done)}<span class="eq-w">${nmN(p, d)}</span>`, steps: [
        { say: `Look at ${Y1(N)}.<br>Find the ${n1(p)}s place.`, lit: [], open: 'all' }, { say: `Read the digit in the ${n1(p)}s place.`, lit: [p], open: 'all' },
        { say: `${N} has ${A1(d)} ${nmN(p, d)}.` + E.end('Each digit tells how many are in its place.', `${N} has ${B(d)} ${nmN(p, d)}.`), lit: [], open: 'all', blue: [p] }] };
    }

    /* ---- write it in words */
    const wide = /\bexpanded form\b/i.test(t);      // both: the parts first, then the words
    if (/\bin words\b|\bthe word\b/i.test(t) && !wide && inT(v) && Number.isInteger(v) && v < 1e6 && !has(v) && !/circle all|spell/i.test(t)) {
      const W = wordsOfN(v), C = chunks(v); if (!W || !C) return null;
      const st = v < 20 ? [{ say: v < 10 ? `${v} ${nmN(0, v)}.` : v === 10 ? '1 ten and 0 ones.' : `1 ten and ${v - 10} ${nmN(0, v - 10)}.<br>We have one word for this number.`, lit: v < 10 ? [0] : [1, 0], open: v < 10 ? [0] : [1, 0] }]
        : C.map(c => ({ say: `${c.n} ${c.name}.<br>We say: ${wordsOfN(c.val)}.`, lit: c.ps, open: c.ps }));
      if (st.length > 1 && v % 100 > 9 && v % 100 < 20) { st.splice(st.length - 2, 2, { say: `1 ten and ${v % 10} ${nmN(0, v % 10)}.<br>We say: ${wordsOfN(v % 100)}.`, lit: [1, 0], open: [1, 0] }); }
      return { kind: 'words', v: N, eq: done => `${E.g(N)}${EQOP}${E.a(W, done)}`, steps: [...st, { say: `${N} in words is ${A1(W)}.` + E.end('Say each place, biggest first.', `${N} is ${B(W)}.`), lit: [], open: 'all' }] };
    }

    /* ---- 346 = 300 + ? + 6 ; expanded form ; partition */
    const plain = t.replace(/(\d),(?=\d{3}(?!\d))/g, '$1');
    m = new RegExp(`(?<![\\d.])${String(v).replace('.', '\\.')}\\s*=\\s*([\\d.?\\s+]*\\+[\\d.?\\s+]*)`).exec(plain);
    // the answer printed after the blanks: "2156 = 2000 + + + 100, 50, 6"
    if (m && /^\s*[,;]/.test(plain.slice(m.index + m[0].length)) && /\+\s*[\d.]+\s*$/.test(m[1])) m = [m[0], m[1].replace(/[\d.]+\s*$/, '')];
    if (!m && wide && !/circle|which|match/i.test(t)) m = ['', ''];
    if (m && inT(v)) {
      const all = topDown(v).filter(p => dAt(v, p)), val = p => +(dAt(v, p) * Math.pow(10, p)).toFixed(3), gv = m[1].split('+').map(x => x.trim()).filter(x => /^\d/.test(x)).map(x => +x.split(/\s/)[0]), given = gv.length === all.length && /^\s*\+\s*\+/.test(m[1]) ? [] : gv;      // only blanks, the answer printed after them
      const miss = all.filter(p => !given.some(x => near(x, val(p)))), bad = given.some(x => !all.some(p => near(val(p), x)));
      if (!bad && miss.length && all.length > 1 && all.length < 8 && miss.every(p => okR(val(p)))) {
        const T = p => numTxt(val(p)), lst = all.map(T);
        const st = miss.length === 1 ? all.filter(p => !miss.includes(p)).slice(0, 0) : [];
        void st;
        const steps = all.length <= 4 ? all.map(p => ({ say: `The ${dAt(v, p)} is in the ${n1(p)}s place.<br>${dAt(v, p)} ${nmN(p, dAt(v, p))}${miss.includes(p) ? '.' : ` is ${T(p)}.`}`, lit: [p], open: 'all', out: [p] }))
          : miss.length > 3 ? [all.slice(0, Math.ceil(all.length / 2)), all.slice(Math.ceil(all.length / 2))].map(L => ({ say: L.map(p => `${dAt(v, p)} ${nmN(p, dAt(v, p))}`).join('<br>') + '.', lit: L, open: 'all', out: L }))
          : [{ say: `Look at each digit of ${Y1(N)}.<br>Each digit has its own value.`, lit: all, open: 'all' }, { say: `We have ${andList(all.filter(p => !miss.includes(p)).map(T)) || 'no parts yet'}.<br>Find the ${andList(miss.map(p => pl(p)))}.`, lit: miss, open: 'all', out: miss }];
        const wd = wide && /\bin words\b/i.test(t) && wordsOfN(v);
        steps.push({ say: `${N} = ${all.map(p => miss.includes(p) ? A1(T(p)) : T(p)).join(' + ')}.${wd ? `<br>In words: ${A1(wd)}.` : ''}` + E.end('The values of the digits make the number.', `${N} is ${lst.length < 5 ? lst.map((x, i) => miss.includes(all[i]) ? B(x) : x).join(' plus ') : lst.map((x, i) => miss.includes(all[i]) ? B(x) : x).join(', ')}.`), lit: [], open: 'all', blue: miss, out: all });
        return { kind: 'parts', v: N, eq: done => fitEq(`${E.g(N)}${EQOP}` + all.map(p => miss.includes(p) ? E.a(T(p), done) : E.g(T(p))).join(E.op('+')), N.length + lst.join('').length, all.length + 1), steps };
      }
    }

    /* ---- 300 + 40 + 6 = ? : one part for each place */
    m = new RegExp(`((?:\\d+(?:\\.\\d+)?\\s*\\+\\s*)+\\d+(?:\\.\\d+)?)\\s*=\\s*(?:\\?|_+)?\\s*\\.?$`).exec(plain);
    if (m) {
      const L = m[1].split('+').map(x => +x), ps = L.map(x => { const d = topDown(x).filter(p => dAt(x, p)); return d.length === 1 ? d[0] : null; }), R = +L.reduce((x, y) => x + y, 0).toFixed(3);
      if (!ps.includes(null) && new Set(ps).size === ps.length && okR(R) && mkRow(R) && L.length < 6 && (L.length > 2 || Math.abs(ps[0] - ps[1]) > 0)) {
        const O = ps.map((p, i) => [p, L[i]]).sort((x, y) => y[0] - x[0]);
        const C = O.length < 5 ? O.map(([p, x]) => ({ say: `${numTxt(x)} is ${dAt(x, p)} ${nmN(p, dAt(x, p))}.<br>Put ${dAt(x, p)} in the ${n1(p)}s place.`, ps: [p] })) : [{ say: `Each part goes in its own place.<br>${andList(O.slice(0, 3).map(([p, x]) => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.`, ps: O.slice(0, 3).map(x => x[0]) }, { say: `Then ${andList(O.slice(3).map(([p, x]) => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.`, ps: O.slice(3).map(x => x[0]) }];
        const z = topDown(R).filter(p => !dAt(R, p) && p < O[0][0]);
        let sum = 0; const st = C.map(c => { c.ps.forEach(p => { sum += O.find(x => x[0] === p)[1]; }); return { say: c.say, lit: c.ps, v: numTxt(+sum.toFixed(3)), open: c.ps, add: true }; });
        return { kind: 'join', v: numTxt(R), eq: done => fitEq(L.map(x => E.g(numTxt(x))).join(E.op('+')) + EQOP + E.a(numTxt(R), done), m[1].length + 4, L.length + 1), steps: [...st, { say: (z.length ? `Write 0 for ${andList(z.map(p => pl(p)))}.<br>` : '') + `The number is ${A1(numTxt(R))}.` + E.end('Each digit tells how many are in its place.', L.length < 4 ? `${L.map(numTxt).join(' plus ')} is ${B(numTxt(R))}.` : `The number is ${B(numTxt(R))}.`), v: numTxt(R), lit: [], open: 'all', blue: 'all' }] };
      }
    }

    /* ---- more and less: 10 more than 46; add 3 counters to the ten thousands; 300,000, 400,000, ? */
    let ch = null;
    m = t.match(new RegExp(`\\b(add|put in|take away|take|remove) (\\d) (?:more )?counters? (?:to|in|from) the ${PW}\\b`, 'i')); if (m) ch = { v, p: pOf(m[3]), n: /add|put/i.test(m[1]) ? +m[2] : -m[2] };
    if (!ch) { m = t.match(new RegExp(`(?<![\\d.,])(1,000,000|100,000|10,000|1,000|1000|100|10|1|0\\.1|0\\.01|0\\.001) (more|less) than ${NUM}`, 'i')); if (m) ch = { v: nv(m[3]), p: Math.round(Math.log10(nv(m[1]))), n: /more/i.test(m[2]) ? 1 : -1, by: m[1] }; }
    if (!ch) { m = t.match(new RegExp(`(?<![\\d.,])([2-9])(0*) (more|less) than ${NUM}`, 'i')); if (m) ch = { v: nv(m[4]), p: m[2].length, n: (/more/i.test(m[3]) ? 1 : -1) * m[1], by: m[1] + m[2] }; }
    if (!ch) { m = (t + ' ').match(new RegExp(`^(?:[A-Za-z ,.?:]|in \\d+0s)*((?:${NUM},\\s+){2,})\\s*(?:_+|\\?|□)?\\s*,?\\s*\\.?$`)); if (m) { const L = [...m[1].matchAll(new RegExp(NUM + ',\\s+', 'g'))].map(x => nv(x[1])), df = E3(L[1]) - E3(L[0]), p = Math.round(Math.log10(Math.abs(df))) - 3; if (df && L.every((x, i) => !i || E3(x) - E3(L[i - 1]) === df) && Math.pow(10, p + 3) === Math.abs(df)) ch = { v: L[L.length - 1], p, n: Math.sign(df), seq: true, near: true }; } }
    if (ch && ch.p != null && (inT(ch.v) || ch.near || near(ch.v, v))) {
      const { p, n } = ch, R = (E3(ch.v) + n * Math.pow(10, p + 3)) / 1000, d = dAt(ch.v, p), k = Math.abs(n), V = numTxt(ch.v), Rt = numTxt(R), nd = d + n;
      if (R < 0 || !okR(R) || !mkRow(R)) return null;
      const cross = nd > 9 || nd < 0, amt = `${k} ${nmN(p, k)}`;
      const mid = cross ? (nd > 9 ? `${d} ${nmN(p, d)} and ${amt} is ${nd} ${pl(p)}.<br>10 ${pl(p)} make 1 ${n1(p + 1)}.` : `There ${d === 1 ? 'is' : 'are'} ${d || 'no'} ${nmN(p, d)}: not enough.<br>Exchange 1 ${n1(nextUp(ch.v, p))} for 10 ${pl(nextUp(ch.v, p) - 1)}.`) : `${n > 0 ? 'Add' : 'Take away'} ${amt}: ${d} ${n > 0 ? '+' : '−'} ${k} = ${nd}.<br>The other digits stay the same.`;
      return { kind: 'change', v: V, eq: done => `${E.g(V)}${E.op(n > 0 ? '+' : '-')}${E.g(numTxt(k * Math.pow(10, p)))}${EQOP}${E.a(Rt, done)}`, steps: [
        { say: ch.seq ? `The numbers go ${n > 0 ? 'up' : 'down'} by ${numTxt(Math.pow(10, p))}.<br>Start at ${Y1(V)}. Look at the ${pl(p)}: ${d}.` : `Show ${Y1(V)}.<br>Look at the ${pl(p)}: ${d}.`, lit: [p], open: 'all' },
        { say: mid, lit: cross ? [p + 1, p].filter(x => x <= 6) : [p], v: Rt, open: cross ? 'all' : 'all', hideNew: true },
        { say: `${k > 1 || ch.by == null ? '' : ''}${ch.seq ? 'The next number is' : 'The number is now'} ${A1(Rt)}.` + E.end(`${V} ${n > 0 ? '+' : '−'} ${numTxt(k * Math.pow(10, p))} = ${Rt}.`, `${numTxt(k * Math.pow(10, p))} ${n > 0 ? 'more' : 'less'} than ${V} is ${B(Rt)}.`), v: Rt, lit: [], open: 'all', blue: cross ? 'all' : [p] }] };
    }

    /* ---- × and ÷ by 10, 100, 1,000 */
    const s = shiftOf(P);
    if (s && s.k) {
      const f = Math.pow(10, s.k), fwd = s.miss ? (s.op === '*' ? '/' : '*') : s.op, x = s.miss ? s.r : s.a, R = +(fwd === '*' ? x * f : x / f).toFixed(6), K = KTXT[s.k];
      if (!okR(R) || !mkRow(R) || !mkRow(x) || Math.abs(R * 1000 - Math.round(R * 1000)) > 1e-6 || x === 0) return null;
      const X = numTxt(x), Rt = numTxt(R), ps = topDown(x).filter(p => dAt(x, p)), k = fwd === '*' ? s.k : -s.k; if (ps.length > 4) return null;
      const w = fwd === '*' ? '×' : '÷', o = s.op === '*' ? '×' : '÷';
      return { kind: 'shift', v: X, eq: s.miss ? done => `${E.a(Rt, done)}${E.op(s.op)}${E.g(K)}${EQOP}${E.g(X)}` : done => `${E.g(X)}${E.op(s.op)}${E.g(K)}${EQOP}${E.a(Rt, done)}`, steps: [
        { say: s.miss ? `Undo ${o} ${K}: start at ${Y1(X)} and ${fwd === '*' ? 'multiply' : 'divide'} by ${K}.` : `Show ${Y1(X)}: ${andList(ps.map(p => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.`, lit: [], open: 'all' },
        { say: ps.slice(0, 3).map(p => `${dAt(x, p)} ${nmN(p, dAt(x, p))} ${w} ${K} = ${dAt(x, p)} ${nmN(p + k, dAt(x, p))}.`).join('<br>'), lit: ps.map(p => p + k), v: Rt, open: 'all', hideNew: true },
        { say: (s.miss ? `The missing number is ${A1(Rt)}.` : `${X} ${w} ${K} = ${A1(Rt)}.`) + E.end(fwd === '*' ? `Each place is 10 times the place on its right.` : `Each place is one tenth of the place on its left.`, s.miss ? `${B(Rt)} ${s.op === '*' ? 'times' : 'divided by'} ${K} is ${X}.` : `${X} ${w === '×' ? 'times' : 'divided by'} ${K} is ${B(Rt)}.`), v: Rt, lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- 70 × 4 = 28 tens; 280 ÷ 7 = 4 tens */
    const ex = P.ex;
    if (ex && ex.r == null && ex.a != null && ex.b != null && (ex.op === '*' || ex.op === '/') && (t.match(/=/g) || []).length <= 1) {
      let { a: x, b: y } = ex; if (ex.op === '*' && String(y).length > String(x).length) [x, y] = [y, x];
      const z = Number.isInteger(x) ? (String(x).match(/0+$/) || [''])[0].length : 0, dv = ex.op === '/';
      let k = Math.min(z, 3); if (dv) while (k > 0 && (x / Math.pow(10, k)) % y) k--;
      const u = x / Math.pow(10, k), r = dv ? u / y : u * y, R = r * Math.pow(10, k);
      if (k > 0 && y < 10 && y > 1 && u < 100 && Number.isInteger(r) && okR(R) && R < 1e7) return { kind: 'tens', v: numTxt(x), eq: done => `${E.g(fmt(ex.a))}${E.op(ex.op)}${E.g(fmt(ex.b))}${EQOP}${E.a(fmt(R), done)}`, steps: [
        { say: `${Y1(fmt(x))} is ${u} ${nmN(k, u)}.`, lit: [k], open: 'all' },
        { say: `${u} ${nmN(k, u)} ${dv ? '÷' : '×'} ${y} = ${r} ${nmN(k, r)}.`, lit: [k], v: fmt(R), open: 'all', hideNew: true },
        { say: `${r} ${nmN(k, r)} is ${A1(fmt(R))}.` + E.end(`${u} ${dv ? '÷' : '×'} ${y} = ${r}, so ${fmt(x)} ${dv ? '÷' : '×'} ${y} = ${fmt(R)}.`, `${fmt(ex.a)} ${dv ? 'divided by' : 'times'} ${fmt(ex.b)} is ${B(fmt(R))}.`), v: fmt(R), lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- 2.4 × 3: each place 3 times, then 10 for 1 */
    const mu = [...t.matchAll(new RegExp(`(?<![\\d.,×÷+−])(?<![×÷+−] )${NUM} × ([2-9])(?![\\d,.]*\\d)(?! ?[×÷+−])`, 'g'))].map(x => [nv(x[1]), +x[2]]).filter(([x, k]) => near(x, v) || near(+(x * k).toFixed(3), v)), m1 = mu.filter((x, i) => mu.findIndex(y => near(y[0], x[0]) && y[1] === x[1]) === i);
    if (m1.length === 1) {
      const [x, k] = m1[0], R = +(x * k).toFixed(3), w = mkRow(x), rr = mkRow(R); if (!w || !rr || !okR(R) || (x < 10 && x % 1 === 0) || topP(R) > 6) return null;
      const all = Object.keys(w.d).map(Number).sort((p, q) => q - p), ps = all.filter(p => dAt(x, p)), raw = {}, X = numTxt(x), Rt = numTxt(R), top = Math.max(topP(x), topP(R)); if (ps.length > 4 || Rt.replace(/\D/g, '').length > 6) return null;
      all.filter(p => p <= topP(x)).forEach(p => { raw[p] = dAt(x, p) * k; });
      const ln = [], xp = {}; let c = 0; for (let p = Math.min(...all); p <= top; p++) { const n = (raw[p] || 0) + c; if (raw[p] != null || c) xp[p] = n > 9 ? `${n}−${n - n % 10}` : c ? `${raw[p] || 0}+${c}` : raw[p]; if (n > 9) { const u = Math.floor(n / 10), r = n % 10; ln.push(`${c ? `${raw[p] || 0} + ${c} = ` : ''}${n} ${pl(p)} = ${u} ${nmN(p + 1, u)}${r ? ` and ${r} ${nmN(p, r)}` : ''}.`); c = u; } else c = 0; }
      const ex10 = ln.length > 0, mult = ps.map(p => ps.length > 3 ? `${dAt(x, p)} × ${k} = ${raw[p]} ${pl(p)}.` : `${dAt(x, p)} ${nmN(p, dAt(x, p))} × ${k} = ${raw[p]} ${nmN(p, raw[p])}.`), full = Object.keys(rr.d).map(Number), gap = full.filter(p => raw[p] !== rr.d[p] || !ex10);
      return { kind: 'mul', v: X, eq: done => `${E.g(X)}${E.op('*')}${E.g(k)}${EQOP}${E.a(Rt, done)}`, steps: [
        { say: `Show ${Y1(X)}: ${andList(ps.map(p => `${dAt(x, p)} ${nmN(p, dAt(x, p))}`))}.<br>We want ${k} groups of ${X}.`, lit: [], open: 'all' },
        { say: ps.length > 3 ? mult.slice(0, 2).join(' ') + '<br>' + mult.slice(2).join(' ') : mult.join('<br>'), lit: ps, cnt: raw, as: ex10 ? { d: raw } : { d: {}, gap: all.filter(p => raw[p] != null) }, open: [] },
        ...(ex10 ? [{ say: (ln.length > 2 ? '' : 'Exchange 10 for 1.<br>') + (ln.length > 3 ? ln.slice(0, 2).join('<br>') + '<br>Then ' + ln.slice(2).join(' ') : ln.join('<br>')), lit: gap, v: Rt, as: { d: xp }, open: [] }] : []),
        { say: `${X} × ${k} = ${A1(Rt)}.` + E.end(ex10 ? 'Multiply each place. Exchange 10 for 1.' : 'Multiply each place.', `${X} times ${k} is ${B(Rt)}.`), v: Rt, lit: [], open: 'all', blue: 'all' }] };
    }

    /* ---- 0.67 = ? % ; 41% as a fraction or a decimal */
    if (/%|\bpercent/i.test(t) && v > 0 && v < 1 && E3(v) % 10 === 0) {
      const h = E3(v) / 10, d1 = dAt(v, -1), d2 = dAt(v, -2), toP = new RegExp(`(?<![\\d.])(?:${String(+v).replace('.', '\\.')}0?|${h} out of 100|${d2 ? 'xx' : d1 + ' tenths?'})\\s*(?:=\\s*(?:_+\\s*)?(?:hundredths\\s*=\\s*)?(?:_+\\s*)?%|as a percent)`, 'i').test(t), fr = !toP && new RegExp(`write ${h}% as a fraction`, 'i').test(t), dc = !toP && !fr && new RegExp(`as a decimal\\b[^%]*?\\b${h}%`, 'i').test(t) || new RegExp(`write ${h}% as a decimal`, 'i').test(t);
      const V = numTxt(+v), parts = [d1 && `${d1} ${nmN(-1, d1)}`, d2 && `${d2} ${nmN(-2, d2)}`].filter(Boolean), H = `${h} ${nmN(-2, h)}`, fx = `<sup>${h}</sup>/<sub>100</sub>`;
      if (toP && okR(h)) return { kind: 'pct', v: V, eq: done => `${E.g(V)}${EQOP}${E.a(h + '%', done)}`, steps: [
        { say: `${Y1(V)} is ${andList(parts)}.`, lit: [d1 && -1, d2 && -2].filter(Boolean), open: 'all' }, { say: d1 ? `1 tenth is 10 hundredths.<br>${d1} ${nmN(-1, d1)} is ${d1 * 10} hundredths.${d2 ? ` ${d1 * 10} + ${d2} = ${h}.` : ''}` : `That is ${H}.`, lit: [-1, -2], as: { d: { '-2': h }, gap: [0, -1] }, open: 'all' },
        { say: `${H} is ${h} out of 100.<br>${V} = ${A1(h + '%')}.` + E.end('Percent means out of 100.', `${V} is ${B(h + ' percent')}.`), lit: [], open: 'all', blue: 'all' }] };
      if ((fr || dc) && (!ans.length || has(h) || has(v))) return { kind: 'pct', v: V, eq: done => `${E.g(h + '%')}${EQOP}${E.a(fr ? `${h}/100` : V, done)}`, steps: [
        { say: `Percent means out of 100.<br>${Y1(h + '%')} is ${h} out of 100.`, lit: [], as: { d: {}, gap: [0, -1, -2] }, open: 'all' }, { say: `${h} out of 100 is ${H}.${dc && d1 && d2 ? `<br>That is ${andList(parts)}.` : ''}`, lit: [-2], as: { d: { '-2': h }, gap: [0, -1] }, open: 'all' },
        { say: `${h}% = ${A1(fr ? `${h}/100` : V)}.` + E.end('Percent means out of 100.', fr ? `${h} percent is ${B(h + ' out of 100')}.` : `${h} percent is ${B(V)}.`), lit: [], open: 'all', as: fr ? { d: { '-2': h }, blue: -2 } : null, blue: 'all' }] };
    }

    /* ---- how many tens are in 2,000? (each bigger place is changed into tens) */
    m = t.match(new RegExp(`(?:how many ${PW} (?:are there in|are in|are|make|equal|in)|there are [_ ]*${PW} in) (${NUM.replace(/^\(|\)$/g, '')})(?![\\d,.]*\\d)`, 'i'));
    if (m && inT(v)) {
      const u = pOf(m[1] || m[2]), X = nv(m[3]), top = topP(X), q0 = +(X / Math.pow(10, u)).toFixed(3), ps = topDown(X).filter(p => dAt(X, p)), up = ps.filter(p => p > u);
      if (near(X, v) && u != null && Number.isInteger(q0) && ps.length < 4 && up.length < 3 && ans.every(x => near(x, q0)) && !(ps.length === 1 && dAt(X, top) === 1 && top - u === 1)) {
        const part = p => fmt(dAt(X, p) * Math.pow(10, p - u)), Q = fmt(q0), last = `${A1(Q)} ${nmN(u, q0)}`, lits = [];
        for (let p = top; p >= u; p--) lits.push(p);
        return { kind: 'many', v: N, eq: done => `${E.g(N)}${EQOP}${E.a(Q, done)}<span class="eq-w">${nmN(u, q0)}</span>`, steps: [
          { say: up.length ? `${Y1(N)} is ${andList(ps.map(p => `${dAt(X, p)} ${nmN(p, dAt(X, p))}`))}.` : `Look at ${Y1(N)}.<br>Find the ${n1(u)}s place.`, lit: ps, open: 'all' },
          ...up.map(p => ({ say: `1 ${n1(p)} is ${fmt(Math.pow(10, p - u))} ${pl(u)}.${dAt(X, p) > 1 && ps.length > 1 ? `<br>${dAt(X, p)} ${nmN(p, dAt(X, p))} is ${part(p)} ${pl(u)}.` : ''}`, lit: [p], open: 'all' })),
          { say: (ps.length > 1 ? `${ps.map(part).join(' + ')} = ${Q}.<br>` : '') + `${N} is ${last}.` + E.end(up.length ? 'One place to the left is 10 times as much.' : 'Each digit tells how many are in its place.', `${N} is ${B(Q)} ${nmN(u, q0)}.`), lit: [], open: 'all', blue: lits }] };
      }
    }

    /* ---- 10 tens make 1 hundred */
    m = t.match(new RegExp(`how many ${PW} (?:make|are in|equal|are there in|in) (?:1|one|a) ${PW}\\b`, 'i')); let hv = null;
    if (m) hv = [pOf(m[2]), pOf(m[1])];
    else if ((m = t.match(new RegExp(`how many ${PW} (?:make|are in|equal|are there in|in) (10{1,3}|1,000)(?![\\d,.]*\\d)`, 'i')))) hv = [Math.round(Math.log10(nv(m[2]))), pOf(m[1])];
    else if ((m = t.match(new RegExp(`^(?:Complete\\.?\\s*)?10 ${PW} = (?:1 |_+ |\\? )?${PW}\\.?$`, 'i')))) hv = [pOf(m[2]), pOf(m[1]), 1];
    if (hv && hv[0] - hv[1] === 1 && (!ans.length || has(hv[2] ? 1 : 10))) {
      const [p, w] = hv, V = numTxt(Math.pow(10, p));
      return { kind: 'ten', v: V, eq: done => hv[2] ? `${E.g('10')}<span class="eq-w">${pl(w)}</span>${EQOP}${E.a('1', done)}<span class="eq-w">${n1(p)}</span>` : `${E.g('1')}<span class="eq-w">${n1(p)}</span>${EQOP}${E.a('10', done)}<span class="eq-w">${pl(w)}</span>`, steps: [
        { say: `This is 1 ${n1(p)}.`, lit: [p], open: 'all' },
        { say: `Exchange 1 ${n1(p)} for ${pl(w)}.<br>Count them: 10.`, lit: [w], open: 'all', brk: p },
        { say: (hv[2] ? `10 ${pl(w)} make ${A1('1')} ${n1(p)}.` : `${A1('10')} ${pl(w)} make 1 ${n1(p)}.`) + E.end('One place to the left is 10 times as much.', hv[2] ? `10 ${pl(w)} make ${B(1)} ${n1(p)}.` : `${B(10)} ${pl(w)} make 1 ${n1(p)}.`), lit: [w], open: 'all', brk: p }] };
    }

    /* ---- 0.6 = ? hundredths, 3 hundreds = ? tens: one place smaller, 10 for each 1 */
    m = new RegExp(`(?<![\\d.])(?:${NUM}|(\\d) ${PW})\\s*(?:=|is|equals)\\s*(?:\\?|_+|how many)?\\s*${PW}[.?]?$`, 'i').exec(t);
    if (!m) { const k = t.match(new RegExp(`write (\\d) ${PW} as ${PW}`, 'i')); if (k) m = [0, null, k[1], k[2], k[3]]; }
    if (m) {
      const x = m[1] ? nv(m[1]) : m[2] * Math.pow(10, pOf(m[3])), w = pOf(m[4]), ds = topDown(x).filter(p => dAt(x, p)), p = ds[0], k = p - w, d = dAt(x, p), f = Math.pow(10, k), T = d * f;
      if (ds.length === 1 && k >= 0 && k <= 2 && okR(T) && near(x, v)) return { kind: 'name', v: numTxt(x), eq: done => `${E.g(m[1] ? numTxt(x) : `${d} ${nmN(p, d)}`)}${EQOP}${E.a(fmt(T), done)}<span class="eq-w">${pl(w)}</span>`, steps: [
        { say: k === 0 ? `Look at ${Y1(numTxt(x))}.` : `${m[1] ? `${Y1(numTxt(x))} is ` : 'Show '}${d} ${nmN(p, d)}.`, lit: [p], open: 'all' },
        k === 0 ? { say: `Read the ${n1(p)}s place: ${Y1(d)}.`, lit: [p], open: 'all' } : { say: `1 ${n1(p)} is ${k === 1 ? '10' : '10 × 10 = 100'} ${pl(w)}.<br>So we have ${d} times ${f} ${pl(w)}.`, lit: [w], as: { d: { [w]: `${d} × ${f}` }, gap: [p] }, open: 'all' },
        k === 0 ? { say: `${numTxt(x)} is ${A1(d)} ${nmN(p, d)}.` + E.end('The place tells what the digit is worth.', `${numTxt(x)} is ${B(d)} ${nmN(p, d)}.`), lit: [], open: 'all', blue: [p] } :
        { say: `${d} × ${f} = ${T}.<br>${d} ${nmN(p, d)} is ${A1(fmt(T))} ${pl(w)}.` + E.end(`Each place is 10 times the place on its right.`, `${d} ${nmN(p, d)} is ${B(fmt(T))} ${pl(w)}.`), lit: [], as: { d: { [w]: T }, gap: [p], blue: w }, open: 'all', blue: [p] }] };
    }

    /* ---- one number split into its places in a part-whole model */
    if (/part.whole model/i.test(t) && inT(v)) {
      const all2 = topDown(v).filter(p => dAt(v, p)), val = p => +(dAt(v, p) * Math.pow(10, p)).toFixed(3), T = p => numTxt(val(p));
      if (all2.length > 1 && all2.length < 5 && ans.length && ans.every(x => all2.some(p => near(val(p), x)) || near(x, v) || x === 0)) { const mi = all2.filter(p => has(val(p))), mis = mi.length ? mi : all2;
        return { kind: 'parts', v: N, eq: done => fitEq(`${E.g(N)}${EQOP}` + all2.map(p => mis.includes(p) ? E.a(T(p), done) : E.g(T(p))).join(E.op('+')), N.length + all2.map(T).join('').length, all2.length + 1), steps: [...all2.map(p => ({ say: `The ${dAt(v, p)} is in the ${n1(p)}s place.<br>${dAt(v, p)} ${nmN(p, dAt(v, p))}${mis.includes(p) ? '.' : ` is ${T(p)}.`}`, lit: [p], open: 'all', out: [p] })),
          { say: `The parts of ${N} are ${andList(all2.map(p => mis.includes(p) ? A1(T(p)) : T(p)))}.` + E.end('The values of the digits make the number.', `${N} is ${all2.length < 4 ? all2.map(p => mis.includes(p) ? B(T(p)) : T(p)).join(' plus ') : all2.map(p => mis.includes(p) ? B(T(p)) : T(p)).join(', ')}.`), lit: [], open: 'all', blue: mis, out: all2 }] }; }
    }

    /* ---- how many of each place: "How many tens? How many ones?", "Write 690,018 in the chart", "0.83 = ? tenths and ? hundredths" */
    const all = topDown(v), nz = all.filter(p => dAt(v, p)), dg = all.map(p => dAt(v, p));
    const hm = /how many (tens|ones|hundreds|thousands|tenths|hundredths)\b.*how many (tens|ones|hundreds|thousands|tenths|hundredths)/i.test(t) || (/\b(in|on) the (place value )?chart\b|\bcounters to (show|make)\b/i.test(t) && inT(v) && !/number is|what number|add|how many/i.test(t))
      || (new RegExp(`(?<![\\d.])${String(v).replace('.', '\\.')}\\s*(?:=|is equal to|in|has)\\s*(\\d (?=\\w+, ))?(\\?|_+)?\\s*${PW}\\s*(and|,|(?:_+\\s*|\\?\\s*)?${PW})`, 'i').test(plain));
    if (hm && nz.length && all.length <= 7 && (!ans.length || ans.every(x => dg.some(d => near(d, x)) || near(x, v)))) {
      const C = all.length <= 4 ? all.filter(p => p <= topP(v) || p >= 0).map(p => ({ ps: [p], say: `${dAt(v, p)} in the ${n1(p)}s place.<br>That is ${dAt(v, p) || 'no'} ${nmN(p, dAt(v, p))}.` })) : chunks(v).map(c => ({ ps: c.ps, say: `${c.n} ${c.name}: write ${c.ps.map(p => dAt(v, p)).join(', ')}.` }));
      const L = all.map(p => `${A1(dAt(v, p))} ${nmN(p, dAt(v, p))}`);
      return { kind: 'count', v: N, eq: null, steps: [...C.map(c => ({ say: c.say, lit: c.ps, open: c.ps })), { say: `${N} is ${andList(L)}.` + E.end('Each digit tells how many are in its place.', nz.length < 4 ? `${N} is ${andList(nz.map(p => `${B(dAt(v, p))} ${nmN(p, dAt(v, p))}`))}.` : `Each place holds one digit.`), lit: [], open: 'all', blue: 'all' }] };
    }
    return null;
  }
  // "Nearest hundred: Nearest thousand:": one step for each place, the answers in the last
  function roundAll(v, set, t, ans) {
    const E = EE(), B = E.b, N = numTxt(v); if (set.includes(null) || set.length > 4 || !Number.isInteger(v) || set.some(p => p < 1 || p > topP(v)) || !t.replace(/,/g, '').includes(String(v)) || /circle|true|→|smallest/i.test(t)) return null;
    const L = set.slice().sort((a, b) => a - b).map(p => { const u = Math.pow(10, p), lo = Math.floor(v / u) * u, nx = dAt(v, p - 1), R = nx >= 5 ? lo + u : lo; return { p, u, lo, nx, R }; });
    if (ans.length && L.some(x => !ans.some(y => near(y, x.R)))) return null;
    return { kind: 'round', multi: true, v: N, eq: done => `<span class="eq-w">Round</span>${E.g(N)}<span class="eq-op">→</span>${L.map(x => E.a(fmt(x.R), done)).join(' ')}`, steps: [...L.map(x => ({ say: `Nearest ${fmt(x.u)}: ${fmt(x.lo)} or ${fmt(x.lo + x.u)}?<br>Look at the ${plural(x.p - 1)}: ${SP('y', x.nx)}. ${x.nx >= 5 ? '5 or more: go up.' : 'Less than 5: stay.'}`, lit: [x.p - 1], open: 'all' })),
      { say: 'Nearest ' + L.map((x, i) => `${fmt(x.u)}: ${A1(fmt(x.R))}${i === L.length - 1 ? '' : i % 2 ? '<br>' : ' &nbsp; '}`).join('') + E.end('The next digit tells: go up or stay.', 'Look at the next digit. Go up or stay.'), lit: [], open: 'all' }] };
  }
  const topDown = v => { const d = Object.keys(mkRow(v).d).map(Number).sort((x, y) => y - x); return d.length > 1 && v < 1 && v > 0 ? d : d; };
  const nextUp = (v, p) => { let q = p + 1; while (q < 7 && !dAt(v, q)) q++; return q; };
  // a number in the parts we say: its places, or its thousands and its ones when it has 5 or more digits
  function chunks(v) {
    if (!Number.isInteger(v)) return null;
    if (v < 1e4) return topDown(v).filter(p => dAt(v, p)).map(p => ({ ps: [p], n: dAt(v, p), name: nmN(p, dAt(v, p)), val: dAt(v, p) * Math.pow(10, p) }));
    return [[6, 'million'], [3, 'thousand'], [0, 'one']].map(([lo, nm]) => { const n = Math.floor(v / Math.pow(10, lo)) % 1000; return n ? { ps: [lo + 2, lo + 1, lo].filter(p => p <= topP(v)), n, name: n === 1 ? nm : nm + 's', val: n * Math.pow(10, lo) } : null; }).filter(Boolean);
  }

  // the chart draws one placeRead step: a row of digit cards (value, round, words, parts, shift ...) or counters (more and
  // less, 10 for 1)
  function drawPlace(K) {
    const cnts = K.kind === 'change' || K.kind === 'ten' || K.kind === 'count' || K.kind === 'join', vs = [K.v].concat(K.steps.map(d => d.v).filter(Boolean)), ks = [].concat(...vs.map(x => Object.keys(mkRow(x).d).map(Number)), ...K.steps.map(d => [].concat(d.lit || []))).filter(p => p <= 6 && p >= -3);
    const cols = range(Math.max(...ks, 0), Math.min(...ks, 0)), tagRow = K.kind === 'parts' || K.steps.some(d => d.tag); if (cols.length > 8) return null;
    let now = K.v;
    const steps = K.steps.map((d, i) => {
      const was = now, v = now = d.v || now, w = mkRow(v), all = Object.keys(w.d).map(Number), blue = d.blue === 'all' ? all : d.blue || [], lit = d.lit || [], last = i === K.steps.length - 1, tags = d.tag || (K.kind === 'parts' && last ? all.filter(p => w.d[p]).map(p => ({ p, t: numTxt(w.d[p] * Math.pow(10, p)) })) : null);
      return { say: d.say, hi: lit.map(p => `.pv-col[data-col="${p}"]`), run: S => {
        S.cols = cols.slice(); S.lit = lit.length === 1 && !cnts ? lit[0] : lit; S.blank = {}; S.mode = cnts ? 'counters' : 'rows'; S.tagRow = tagRow; S.out = []; S.win = []; S.tag = tags; S.n = {}; S.rev = {}; S.col = { c: {}, d: {}, k: {} };
        cols.forEach(p => { S.n[p] = cnts ? w.d[p] || 0 : 0; });
        if (cnts) {
          if (d.brk != null) { S.n[d.brk] -= 1; S.n[d.brk - 1] = 10; }
          const op = K.kind === 'ten' ? (last ? [d.brk - 1] : []) : d.hideNew ? cols.filter(p => mkRow(was).d[p] === w.d[p] && p <= topP(nv(v))) : d.open === 'all' ? cols.filter(p => p <= topP(nv(v))) : d.open || [];
          op.forEach(p => { S.rev['d' + p] = true; }); if (d.add || K.kind === 'count') K.steps.slice(0, i).forEach(x => (x.open === 'all' ? [] : x.open || []).forEach(p => { S.rev['d' + p] = true; }));
          cols.filter(p => p > Math.max(...vs.map(x => topP(nv(x))))).forEach(p => { S.blank[p] = true; });
        } else {
          const old = mkRow(was).d, ch = d.hideNew ? all.filter(p => old[p] !== w.d[p]) : [];
          S.rows = [{ d: Object.fromEntries(all.filter(p => !ch.includes(p)).map(p => [p, w.d[p]])), gap: ch }]; S.blue = blue.map(p => '0_' + p);
          if (d.as) { S.rows = [{ d: d.as.d, gap: d.as.gap || [] }]; S.blue = d.as.blue ? ['0_' + d.as.blue] : []; }
        }
      } };
    });
    return { eq: K.eq ? K.eq : () => '', steps };
  }
  /* what moved in a step (tk/motion.js, on the end picture): counters come in one at a time; 10 exchanged slide over from
     the next column; cards that changed drop in; the lit digit is ringed */
  function stepAnim(i) {
    return ctx => {
      const Mo = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), st = ctx.stp; if (!Mo || !svg || !st) return null;
      const A = JSON.parse(st.base); for (let k = 0; k < i; k++) { const f = st.list[k].run; if (f) f(A); }
      const B = ctx.s, q = Mo.seq(svg), G = geo(B), $ = x => [...svg.querySelectorAll(x)];
      if (B.mode === 'counters') {
        if (A.mode !== 'counters') A.n = {};
        const ups = B.cols.map(p => [p, (B.n[p] || 0) - ((A.n || {})[p] || 0)]).filter(x => x[1]), gone = p => (ups.find(x => x[0] === p) || [0, 0])[1] < 0;
        ups.filter(x => x[1] > 0).forEach(([p, n]) => { const els = []; for (let k = B.n[p] - n; k < B.n[p]; k++) els.push(...$(`[data-ctr="${p}_${k}"]`));
          if (i && n >= 9 && gone(p + 1)) q.move(els, { dx: -G.cw, gap: 90, ms: 700 }); else if (i && n === 1 && gone(p - 1)) q.move(els, { dx: G.cw, ms: 900 }); else q.appear(els, { gap: Math.min(260, 1500 / els.length) }); });
        q.appear(B.cols.filter(p => ctx.shown('d' + p) && !(i && A.mode === 'counters' && A.rev && A.rev['d' + p])).map(p => $(`[data-dg="${p}"] text`)[0]), { gap: 220 });
        return q.play();
      }
      const key = (S, r, p) => { const w = S.mode === 'rows' && S.rows && S.rows[r]; return w ? w.d[p] : null; }, fresh = [], lit = [].concat(B.lit == null ? [] : B.lit);
      (B.rows || []).forEach((w, r) => Object.keys(w.d).sort((x, y) => y - x).forEach(p => { if (!i || key(A, r, p) !== w.d[p]) fresh.push(...$(`[data-rc="${r}_${p}"]`)); }));
      if (fresh.length) q.appear(fresh, { gap: Math.min(220, 1400 / fresh.length) });
      if (lit.length) q.ring((B.rows || []).flatMap((w, r) => lit.flatMap(p => $(`[data-rc="${r}_${p}"] rect`))), { gap: 550, pad: 3, sw: 6 });
      if (B.tag) q.appear($('.pv-tag'), { gap: 260 });
      const newB = (B.blue || []).filter(x => !(A.blue || []).includes(x)).flatMap(x => $(`[data-rc="${x}"] rect`)); if (newB.length && !lit.length) q.draw(newB, { gap: 200 });
      return q.play();
    };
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
    // "Work out 201 − 37. There are no tens!", "35 + 24 = 59. Use it. 350 + 240 =": the sum that starts from the set-up's number, or whose total it is
    const tx = probWords(P), an = (P.ans || []).filter(Number.isFinite), SM = [...tx.matchAll(new RegExp(`(?<![\\d.,])(?<![+×÷−–-]\\s?)${NUM}\\s*([+−–-])\\s*${NUM}(?!\\s*[+×÷−–/-]|\\d|/)`, 'g'))].map(x => ({ a: nv(x[1]), op: x[2] === '+' ? '+' : '-', b: nv(x[3]) })).filter(z => { const r = z.op === '+' ? z.a + z.b : z.a - z.b; return r >= 0 && (near(z.a, v) || near(z.b, v) || near(r, v)) && (an.length ? an.some(x => near(x, r)) : true); });
    const uq = SM.filter((z, i) => SM.findIndex(y => near(y.a, z.a) && near(y.b, z.b) && y.op === z.op) === i);
    if (uq.length === 1 && !otherJob(tx.replace(/exchange/gi, ''))) return uq[0];
    const L = {}; t.replace(/\b([A-Z]) is (\d[\d,]*)(?![\d,]*\.\d)/g, (m, k, x) => { L[k] = +x.replace(/,/g, ''); return m; });
    const m = t.match(/\b([A-Z])\s*([+−\-–])\s*([A-Z])\s*=/);
    if (m && L[m[1]] != null && L[m[3]] != null) return { a: L[m[1]], op: m[2] === '+' ? '+' : '-', b: L[m[3]] };
    if (/\bcolumn (addition|subtraction|method)\b|\bH?TO\d/i.test(t) && Number.isInteger(v) && v > 0) {
      const s = String(v), m2 = t.match(/(\d{2,})\s*([+−\-])/);
      if (m2 && m2[1].length > s.length && m2[1].startsWith(s) && m2[1].length - s.length <= s.length) return { a: v, op: m2[2] === '+' ? '+' : '-', b: +m2[1].slice(s.length) };
    }
    return null;
  }
  // "Find 2/100 + 6/10": tenths and hundredths as counters
  function fracOf(P) {
    const m = [...probWords(P).matchAll(/(\d+)\/(10|100)\s*([+−-])\s*(\d+)\/(10|100)(?!\d)/g)][0]; if (!m) return null;
    const z = { a: m[1] / m[2], b: m[4] / m[5], op: m[3] === '+' ? '+' : '-', fr: [[+m[1], +m[2]], [+m[4], +m[5]]] };
    return z.a < 1 && z.b < 1 ? z : null;
  }
  // "7 tens + 6 tens = ? tens"
  function unitOf(P) {
    const m = probWords(P).match(new RegExp(`(?<![\\d.])(\\d{1,2}) ${PW}\\s*([+−-])\\s*(\\d{1,2}) ${PW}\\s*=\\s*(?:_+|\\?)?\\s*${PW}`, 'i')); if (!m) return null;
    const p = pOf(m[2]), f = Math.pow(10, p); if (pOf(m[5]) !== p || pOf(m[6]) !== p) return null;
    return { a: +(m[1] * f).toFixed(3), op: m[3] === '+' ? '+' : '-', b: +(m[4] * f).toFixed(3), unit: p };
  }
  // the missing part of a sum ("0.236 + ? = 1"): the whole take away the part we know
  function missOf(P) {
    const x = P.ex, y = P.exA, t = probWords(P); if ((t.match(/=/g) || []).length > 1) return null;
    if (x && x.miss === 'b' && x.r != null && x.a != null && /^[+-]$/.test(x.op)) return x.op === '+' ? { a: x.r, op: '-', b: x.a, miss: [x.a, '+', null, x.r] } : { a: x.a, op: '-', b: x.r, miss: [x.a, '-', null, x.r] };
    if (!x) { const k = t.match(new RegExp(`(?:^|find the missing number\\.\\s*)${NUM}\\s*=\\s*${NUM}\\s*\\+\\s*(?:_+|\\?)?\\s*$`, 'i')); if (k && nv(k[1]) > nv(k[2]) && !topDown(nv(k[1])).some(p => near(dAt(nv(k[1]), p) * Math.pow(10, p), nv(k[2])))) return { a: nv(k[1]), op: '-', b: nv(k[2]), miss: [nv(k[2]), '+', null, nv(k[1])] }; }
    if (!x && y && y.r != null && y.b != null && /^[+-]$/.test(y.op)) return y.op === '+' ? { a: y.r, op: '-', b: y.b, miss: [null, '+', y.b, y.r] } : { a: y.r, op: '+', b: y.b, miss: [null, '-', y.b, y.r] };
    return null;
  }
  function sumFor(S0, P) {
    const n0 = milli({ cols: S0.cols, n: S0.n || {} }) / 1000, mz = missOf(P);
    return fracOf(P) || unitOf(P) || (mz && [mz.a, mz.b, mz.op === '+' ? mz.a + mz.b : mz.a - mz.b].some(x => near(x, n0)) ? mz : null) || pmOf(S0, P);
  }
  // for the blocks and the cards: a number as the chart holds it, the sum of the problem, its last words and equation, the
  // plan that compares 2 numbers
  const chartOf = v => { const w = mkRow(v); if (!w) return null; const ks = Object.keys(w.d).map(Number), cols = range(Math.max(0, ...ks), Math.min(0, ...ks)), n = {}; cols.forEach(p => { n[p] = w.d[p] || 0; }); return { cols, n, mode: 'counters', rev: {} }; };
  const sumIn = (v, P) => { const c = chartOf(v); return c ? sumFor(c, P) : null; };
  const sumWords = (P, z) => pmPlan(chartOf(z.a), P, z);
  const cmpTwo = (L, P) => cmpPlan({ rows: L.map(mkRow) }, P);
  function pmPlan(S0, P, ex) {
    const { a, b } = ex, r = (ex.op === '+' ? E3(a) + E3(b) : E3(a) - E3(b)) / 1000;
    if (![a, b, r].every(v => v >= 0 && v < 1e7 && Math.abs(v * 1000 - Math.round(v * 1000)) < 1e-6) || !b) return null;
    const ans = (P.ans || []).filter(Number.isFinite); if (ans.length && !ans.some(x => near(x, r)) && !((ex.fr || ex.unit != null) && ans.some(x => near(x, r * 100) || near(x, r * 10)))) return null;
    const lowOf = v => Math.min(0, ...Object.keys(mkRow(v).d).map(Number)), low = Math.min(lowOf(a), lowOf(b), lowOf(r));
    const hi = Math.max(topP(a), topP(r), topP(b)), cols = range(Math.max(hi, ...S0.cols), Math.min(low, ...S0.cols)); if (cols.length > 8) return null;
    const dig = (v, q) => dAt(v, q), E = TK.EQ, tx = numTxt, places = range(hi, low), ups = places.slice().reverse();
    const nm = (q, k) => nmN(q, k), list = v => places.filter(q => dig(v, q)).map(q => `${dig(v, q)} ${nm(q, dig(v, q))}`);
    const ways = v => { const L = list(v); return L.length ? L.join(', ') : '0'; };
    const setN = (S, v) => { S.cols = cols.slice(); S.mode = 'counters'; S.n = {}; cols.forEach(q => { S.n[q] = dig(v, q); }); S.rev = {}; };
    const U = ex.unit, un = x => { const k = Math.round(x / Math.pow(10, U)); return `${k} ${nmN(U, k)}`; }, F = U != null ? [un(a), un(b)] : ex.fr && ex.fr.map(([n, d]) => `${n}/${d}`), At = F ? F[0] : tx(a), Bt = F ? F[1] : tx(b), H = F && Math.round(U != null ? r / Math.pow(10, U) : r * 100), Rt = U != null ? un(r) : F ? `${H}/100` : tx(r), pl = ex.op === '+';
    const fr = x => F ? String(x).replace(/(\d+)\/(\d+)/g, '<span class="fr"><span>$1</span><span>$2</span></span>') : x;
    const lead = ex.miss ? (pl ? 'Undo the take away: add the 2 parts.<br>' : 'Whole take away the part we know.<br>') : '';
    const steps = [{ say: `${lead}Make ${SP('y', fr(At))}: ${ways(a)}.`, run: S => setN(S, a) }];
    const n = {}; cols.forEach(q => { n[q] = dig(a, q); });
    const ex1 = [];          // the exchanges, the smallest place first
    if (pl) {
      steps.push({ say: `Put in ${SP('y', fr(Bt))}: ${ways(b)}.`, run: S => { places.forEach(q => { S.n[q] += dig(b, q); }); } });
      places.forEach(q => { n[q] += dig(b, q); });
      ups.forEach(q => { if (q < hi && n[q] >= 10) { n[q] -= 10; n[q + 1] += 1; ex1.push(q); } });
      const ch = ex1.map(q => `10 ${nm(q, 10)} make 1 ${nm(q + 1, 1)}`);
      if (ex1.length) steps.push({ say: `${ch.length > 2 ? 'Exchange every 10 for 1 in the next place' : ch.join('.<br>')}.${ch.length > 2 ? '<br>Start with the smallest place.' : '<br>Exchange.'}`,
        run: S => { ex1.forEach(q => { S.n[q] -= 10; S.n[q + 1] += 1; }); } });
    } else {
      // break first, then take away (column by column, the smallest place first)
      const br = []; let why = '';
      for (const q of ups) { const want = dig(b, q); if (n[q] >= want) continue;
        if (!why) why = `${n[q] ? `Only ${n[q]}` : 'No'} ${nm(q, n[q])}: not enough to take away ${want}.`;
        let k = q + 1; while (k <= hi && !n[k]) k++; if (k > hi) return null;
        for (let j = k; j > q; j--) { n[j] -= 1; n[j - 1] += 10; br.push(j); } }
      const ch = br.map(j => `break 1 ${nm(j, 1)} into 10 ${nm(j - 1, 10)}`);
      if (br.length) steps.push({ say: `${why}<br>${(ch.length > 2 ? 'break 1 into 10 in the next place, again and again' : ch.join(', then ')).replace(/^b/, 'B')}.`,
        run: S => { br.forEach(j => { S.n[j] -= 1; S.n[j - 1] += 10; }); } });
      steps.push({ say: `Take away ${SP('o', fr(Bt))}: ${ways(b)}.`, run: S => { places.forEach(q => { S.n[q] -= dig(b, q); }); } });
    }
    if (cols.some(q => n[q] > MAX)) return null;
    const B = E.b, sum = `${fr(At)} ${pl ? '+' : '−'} ${fr(Bt)} = ${ex.miss ? fr(Rt) : SP('a', fr(Rt))}`, M = ex.miss, mt = M && M.map((x, i) => i === 1 ? (x === '+' ? '+' : '−') : x == null ? SP('a', Rt) : tx(x));
    const end = E.end(pl ? `Check: ${fr(Rt)} − ${fr(Bt)} = ${fr(At)}.` : `Check: ${fr(Rt)} + ${fr(Bt)} = ${fr(At)}.`,
      U != null ? `${At} ${pl ? 'and' : 'take away'} ${Bt} is ${B(Rt)}.` : F ? `${ways(r)} is ${B(H + ' hundredths')}.` : pl ? `${At} plus ${Bt} is ${B(Rt)}.` : `${At} take away ${Bt} is ${B(Rt)}.`);
    steps.push({ say: `Read the chart: ${ways(r)}.<br>${U != null ? `That is ${un(r)}. ` : F ? `That is ${H} hundredths. ` : ''}${M ? `So ${mt[0]} ${mt[1]} ${mt[2]} = ${mt[3]}` : `So ${sum}`}.${end}`, run: S => { S.n = {}; cols.forEach(q => { S.n[q] = dig(r, q); }); S.rev.n = true; S.blank = {}; cols.forEach(q => { if (q > Math.max(0, topP(r))) S.blank[q] = true; else S.rev['d' + q] = true; }); } });
    if (steps.length < 2 || steps.length > 6) return null;
    const g = x => F ? `<span class="eq-g">${fr(x)}</span>` : E.g(x), eqM = M && (done => `${M[0] == null ? E.a(Rt, done) : E.g(tx(M[0]))}${E.op(M[1])}${M[2] == null ? E.a(Rt, done) : E.g(tx(M[2]))}${EQOP}${E.g(tx(M[3]))}`);
    const eqU = U != null && (done => `${E.g(Math.round(a / Math.pow(10, U)))}<span class="eq-w">${plural(U)}</span>${E.op(ex.op)}${E.g(Math.round(b / Math.pow(10, U)))}<span class="eq-w">${plural(U)}</span>${EQOP}${E.a(String(H), done)}<span class="eq-w">${plural(U)}</span>`);
    return { eq: eqM || eqU || (done => `${g(At)}${E.op(ex.op)}${g(Bt)}${EQOP}${F && done ? `<span class="eq-a">${fr(Rt)}</span>` : E.a(Rt, done)}`), steps };
  }
  // the rows chart (compare, × ÷ 10, value of a digit): a digit card per place a number has; s.lit lights a column,
  // s.blue ('row_place') turns digits blue, s.out dims rows, s.win rings rows, s.rank numbers them, s.tag shows a value
  const BLUE = '#1857b8', BLUE_SOFT = '#e3edfb';
  function rowCells(s, G, p) {
    let o = ''; const R = s.rows || [], cx = G.X(p) + G.cw / 2, h = G.RH - 18, w = Math.min(G.cw - 20, Math.max(100, h * 0.78)), fs0 = Math.round(Math.min(h * 0.69, w));
    R.forEach((row, r) => {
      const y0 = G.by + 8 + r * G.RH, y = y0 + 6, d = row.d[p], fs = d != null && String(d).length > 1 ? Math.round(Math.min(fs0, w / (String(d).length * 0.72))) : fs0, bl = (s.blue || []).includes(r + '_' + p), out = (s.out || []).includes(r);
      if (d != null) {
        o += `<g class="pv-rc" data-rc="${r}_${p}"${out ? ' opacity=".3"' : ''}><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card"${bl ? ` style="fill:${BLUE_SOFT};stroke:${BLUE};stroke-width:5"` : ''}/>` +
          `<text x="${cx}" y="${y + h / 2 + 4}" font-size="${fs}" font-weight="${bl ? 900 : 700}" text-anchor="middle" dominant-baseline="middle" class="t-ink"${bl ? ` style="fill:${BLUE}"` : ''}>${d}</text></g>`;
      } else if ((row.gap || []).includes(p)) {
        o += `<g class="pv-rc gap"><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="14" class="pv-card" style="stroke-dasharray:10 8;opacity:.8"/></g>`;
      } else if ([].concat(s.lit).includes(p) && R.length > 1) {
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
    [].concat(s.tag || []).filter(g => s.cols.includes(g.p)).forEach((g, i, L) => {
      const t = String(g.t), many = L.length > 1, fs = many ? Math.min(40, (G.cw - 30) / (t.length * 0.58)) : 40, w = many ? G.cw - 8 : Math.max(110, t.length * 27 + 34), cx = many ? G.X(g.p) + G.cw / 2 : Math.min(Math.max(G.X(g.p) + G.cw / 2, w / 2 + 4), G.W - w / 2 - 4), y = G.by + 8 + R.length * G.RH + 2;
      o += `<g class="pv-tag"><rect x="${cx - w / 2}" y="${y}" width="${w}" height="60" rx="30" style="fill:${BLUE_SOFT};stroke:${BLUE};stroke-width:4"/>` +
        `<text x="${cx}" y="${y + 32}" font-size="${fs}" font-weight="900" text-anchor="middle" dominant-baseline="middle" style="fill:${BLUE}">${esc(t)}</text></g>`;
    });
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
          return { cols, n, mode: 'rows', show: 'hidden', rows: R, rev: {}, pick: !!cfg.pick };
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
    // Show me: the plan that fits the problem (compare, × ÷ 10, + and −, read a number: round 2, 12 Dec; one number, one
    // question: placeRead, 22 Dec); none when the set-up cannot work it out. Every step moves (stepAnim)
    demo(ctx, P) {
      if (/missing digits?/i.test(String((P && P.text) || ''))) return null;      // the set-up has the missing digits filled in
      const pl = this.plan(ctx, P || {}); if (!pl) return null;
      return Object.assign(pl, { eq: fitRow(ctx, pl.eq), steps: pl.steps.map((st, i) => Object.assign(st, { anim: st.anim || stepAnim(i) })) });
    },
    plan(ctx, P) {
      if (!ctx.start) return null;
      const S0 = JSON.parse(ctx.start), t = String(P.text || '');
      if (S0.mode === 'rows') return Array.isArray(S0.rows) && S0.rows.length > 1 ? S0.pick ? pickPlan(S0, P) : cmpPlan(S0, P) : null;
      const n0 = milli(S0) / 1000, one1 = () => { const K = placeRead(P, n0); return K ? drawPlace(K) : null; };
      if (/\bround(ed|ing|s)?\b|\bnearest\b|\bestimate/i.test(probWords(P))) return one1();
      const sh = shiftOf(P);
      if (sh) { const pl = shiftPlan(S0, P, sh); if (pl) return pl; }
      const dv = valueOf(probWords(P)); if (dv) { const pl = valuePlan(S0, P, dv); if (pl) return pl; }
      const pm = sumFor(S0, P); if (pm) { const pl = pmPlan(S0, P, pm); if (pl) return pl; }
      const K = one1(); if (K) return K;
      if (P.ex || /[\d)]\s*[×÷]\s*[\d(]/.test(t)) return null;
      return readPlan(S0, P);
    },
    // a problem that compares numbers ("Which is greater? 46, 64") loads them all, one row each (spec 1)
    fromProb(c, P) {
      if (!c || c.rows || /missing digits?/i.test(String((P && P.text) || ''))) return null;
      const L = /%/.test((P && P.text) || '') ? null : cmpNums(P && P.text, startVal(c)); if (L) return { k: c.k || 'pvchart', rows: L };
      const K = P && pickNums(P, startVal(c)); if (K) return { k: c.k || 'pvchart', rows: K, pick: true };
      const v = P && startVal(c), M = v != null && Number.isFinite(+v) && /×/.test(P.text || '') ? placeRead(P, v) : null; return M && M.kind === 'mul' && nv(M.v) !== +v ? Object.assign({}, c, { digits: M.v }) : null;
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
    fitRow, canRead, placeRead, sumIn, sumWords, cmpTwo, cmpNums, pickNums, probWords, asksNumber, numTxt, nmN, dAt, topDown, nv,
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
        g += `<rect class="pv-col${sel.col === p || (s.lit != null && [].concat(s.lit).includes(p)) ? ' hi' : ''}" data-col="${p}" x="${x + 3}" y="${G.by}" width="${G.cw - 6}" height="${G.bodyH}" rx="14"${kc ? ` style="fill:${kc};fill-opacity:.18"` : ''}/>`;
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
      const k = (v.pic.clientWidth || 800) / G.W, steps = s.mode !== 'rows' && !(ctx.dplan && ctx.mode === 'show') && stepsFit(G, k, s), key = s.cols.join(',') + ':' + steps + ':' + G.W + 'x' + G.H;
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
