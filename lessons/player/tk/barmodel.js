/* Kit tool: barmodel (Bar model, tape diagram) and bar (its part-whole preset). Keys and setup keys as before:
   { k: 'barmodel', mode: 'partwhole' | 'compare' | 'equal' | 'share' | 'group', whole, parts, labels, bars: [{ label, value }],
     a, b (compare), diff, total, groups, each, unit, answer, answers, label }, { k: 'bar', parts: [41, 19], whole? }.
   Any value may be "?" (worked out from the others, or answers[i] / answer, in the old order). Units: words ("pencils"),
   lengths and masses ("1 kg 100 g" shows as written), money in QR / dh. No mode = part-whole (as the old tool).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a part to pick it (tap a "?" to show it); drag
   a part's (or a bar's) right end = resize (whole numbers). Under the picture, for the picked part: its value − / + (hold
   to go faster), Hide it (?) / Show it; behind the gear: Model (Part-whole | Compare | Equal groups | Share | Group), Split
   this part in 2 / in 3, Add a part. Show steps: how each "?" is worked out (6 + 4 = 10, 10 − 6 = 4). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { isQ, num, fin, sum, fmtU, pick } = W1;
  const DEF = {
    partwhole: { whole: 10, parts: [6, '?'] },
    compare: { bars: [{ label: 'A', value: 12 }, { label: 'B', value: 7 }], diff: '?' },
    equal: { groups: 3, each: 4, total: '?' }, share: { total: 12, groups: 3, each: '?' }, group: { total: 12, each: 4, groups: '?' },
  };
  const MODES = [['partwhole', 'Part-whole'], ['compare', 'Compare'], ['equal', 'Equal groups'], ['share', 'Share'], ['group', 'Group']];
  // the bars grow taller to fill a tall room (fluid): s._bh is the bar height draw picks for the room's shape
  const X = 24, BW = 1000, W = 1048, LW = 180, T = 12, BH0 = 92;
  const clone = o => JSON.parse(JSON.stringify(o));

  // every value of the model: { k, label, v (shown), q (a "?"), set(n) }
  function solve(s) {
    const m = s.m, st = s.st, out = [];
    if (s.mode === 'partwhole') {
      const S = W1.solvePW(m.whole, m.parts, st);
      out.push({ k: 'w', label: 'Whole', v: S.whole.v, q: S.whole.q, set: n => { m.whole = n; } });
      S.parts.forEach((p, i) => out.push({ k: 'p' + i, label: m.labels && m.labels[i] != null ? String(m.labels[i]) : 'Part ' + (i + 1), v: p.v, q: p.q, set: n => { m.parts[i] = n; } }));
    } else if (s.mode === 'compare') {
      const bars = m.bars, bq = bars.map(x => isQ(x.value)), dq = isQ(m.diff), hasD = m.diff !== undefined && m.diff !== null && bars.length >= 2;
      const nq = bq.filter(Boolean).length + (dq && hasD ? 1 : 0), vals = bars.map(x => num(x.value)), dn = num(m.diff);
      let i = 0;
      const sv = bars.map((x, j) => { if (!bq[j]) return x.value; let c = NaN; if (bars.length >= 2 && j < 2 && fin(dn) && fin(vals[1 - j])) c = j === 0 ? vals[1] + dn : vals[0] - dn; return pick(st, i++, c, nq); });
      const L = sv.map(num);
      bars.forEach((x, j) => out.push({ k: 'b' + j, label: x.label != null ? String(x.label) : 'Bar ' + (j + 1), v: sv[j], q: bq[j], set: n => { x.value = n; } }));
      if (hasD) out.push({ k: 'd', label: 'Difference', v: dq ? pick(st, i++, fin(L[0]) && fin(L[1]) ? Math.abs(L[0] - L[1]) : NaN, nq) : m.diff, q: dq, set: n => { m.diff = n; } });
    } else {
      const tq = isQ(m.total), gq = isQ(m.groups), eq = isQ(m.each), nq = (tq ? 1 : 0) + (gq ? 1 : 0) + (eq ? 1 : 0), tn = num(m.total), gn = num(m.groups), en = num(m.each);
      let i = 0;
      const T0 = tq ? pick(st, i++, fin(gn) && fin(en) ? gn * en : NaN, nq) : m.total;
      const G0 = gq ? pick(st, i++, fin(tn) && fin(en) && en ? tn / en : NaN, nq) : m.groups;
      const E0 = eq ? pick(st, i++, fin(tn) && fin(gn) && gn ? tn / gn : NaN, nq) : m.each;
      out.push({ k: 't', label: 'Total', v: T0, q: tq, set: n => { m.total = n; } }, { k: 'g', label: s.mode === 'group' ? 'Groups' : s.mode === 'share' ? 'Shared by' : 'Groups', v: G0, q: gq, set: n => { m.groups = n; } },
        { k: 'e', label: s.mode === 'share' ? 'Each gets' : 'In each', v: E0, q: eq, set: n => { m.each = n; } });
    }
    return out;
  }
  const item = (s, k) => solve(s).find(x => x.k === k);
  // a bar's label is a name ("Huda", "Bar A"), not its number ("13"): only a name is written on the left (design review 12 Dec)
  const isName = l => { l = String(l == null ? '' : l).trim(); return !!l && !/^[\d.,\s]+$/.test(l); };
  const txt = (s, v) => typeof v === 'number' ? fmtU(v, s.unit) : String(v == null ? '' : v);
  const len = v => { const n = num(v); if (fin(n)) return n; const m = String(v || '').match(/(\d+(?:\.\d+)?)\s*kg(?:\s+(\d+)\s*g)?|(\d+(?:\.\d+)?)\s*g\b/); return m ? (m[1] ? +m[1] * 1000 + (+m[2] || 0) : +m[3]) : NaN; };

  // the drawing: rects for every part, by key, in drawing units
  function layout(s) {
    const it = solve(s), R = {}, extra = {}, bh = s._bh || BH0, gp = Math.round(bh * 0.18), y2 = T + bh + gp;
    let H = 0;
    if (s.mode === 'partwhole') {
      const ps = it.filter(x => x.k[0] === 'p'), kn = ps.filter(p => fin(len(p.v)) && len(p.v) > 0).map(p => len(p.v));
      const wv = len(it[0].v), fill = kn.length ? sum(kn) / kn.length : 1;
      const ws = W1.fitW(ps.map(p => fin(len(p.v)) && len(p.v) > 0 ? len(p.v) : fill), BW, 80);
      R.w = [X, T, BW, bh];
      let x = X; ps.forEach((p, i) => { R[p.k] = [x, y2, ws[i], bh]; x += ws[i]; });
      extra.unitPx = fin(wv) && wv > 0 ? BW / wv : (kn.length ? BW / sum(ps.map((p, i) => ws[i] / BW * 1)) : 0);
      extra.scale = sum(ps.map(p => fin(len(p.v)) ? len(p.v) : 0)) || 1;
      extra.ly = y2 + bh + 30; H = y2 + bh + (s.m.labels ? 58 : 4);
    } else if (s.mode === 'compare') {
      // Show me's two-step story keeps room on the right for the total's brace (s.cmpRoom, s.m.tot)
      // the names column only when a bar has a name (a bar named by its number shows the number once, in the bar)
      const bs = it.filter(x => x.k[0] === 'b'), lw = bs.some(b => isName(b.label)) ? LW : X, L = bs.map(b => len(b.v)), known = L.filter(fin), mx = Math.max(1, ...known), AW = W - lw - (s.cmpRoom || s.m.tot != null ? 250 : 40);
      const st = bh + Math.round(bh * 0.28);
      bs.forEach((b, j) => { const l = fin(L[j]) && L[j] > 0 ? L[j] : mx * 0.6; R[b.k] = [lw, T + j * st, Math.max(70, l / mx * AW), bh]; });
      extra.mx = mx; extra.AW = AW; extra.lw = lw;
      const d = it.find(x => x.k === 'd');
      if (d && R.b0 && R.b1) {
        const a = R.b0, b = R.b1, short = a[2] < b[2] ? a : b, long = a[2] < b[2] ? b : a;
        if (long[2] - short[2] > 4) R.d = [lw + short[2], short[1], long[2] - short[2], bh];
        extra.long = long;
      }
      H = T + bs.length * st - Math.round(bh * 0.28) + 4;
    } else {
      const g = it.find(x => x.k === 'g'), e = it.find(x => x.k === 'e');
      let n = Math.round(num(g.v)); if (!fin(n) || n < 1) n = 4; n = Math.min(n, 60);
      R.t = [X, T, BW, bh]; extra.n = n;
      if (g.q && !(s.rev.g || s.all || s.gsh)) { R.e0 = [X, y2, BW / n, bh]; R.rest = [X + BW / n, y2, BW - BW / n, bh]; }
      else for (let k = 0; k < n; k++) R['e' + k] = [X + k * BW / n, y2, BW / n, bh];
      extra.e = e; extra.by = y2 + bh + 12; H = extra.by + 88;
    }
    if (W1.unitWord(s.unit) && !it.some(x => typeof x.v === 'string' && /[a-z]/i.test(x.v))) H += 40;
    return { it, R, H: H + 8, extra };
  }

  /* Show me (M18, Tim 11 Dec): the problem worked on the bar, one move a step, with the problem's own numbers. Part-whole
     (one "?": add the parts, or find the missing part), compare (two bars: the difference, or the "?" bar from the
     difference), equal groups (the total), share (one group), group (how many groups). Anything else: null (Try it). */
  const DM = { y: '#fde68a', o: '#ffd8b5', g: '#cdeedb', p: '#e6d9fb', a: '#dbe7fb' };
  const DMS = { '#fde68a': '#d4a514', '#ffd8b5': '#e07a1f', '#cdeedb': '#1e8a4c', '#e6d9fb': '#7b4fd1', '#dbe7fb': '#1857b8' };
  const PCS = ['o', 'g', 'p'];
  const near = (a, b) => fin(a) && fin(b) && Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(b));
  const rnd = v => Math.round(v * 1e6) / 1e6;
  // a whole number as a plural word for the Class echo ("4 twelves"); null when it has none (then "4 groups of 125")
  const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const TENS = { 20: 'twenty', 30: 'thirty', 40: 'forty', 50: 'fifty', 60: 'sixty', 70: 'seventy', 80: 'eighty', 90: 'ninety', 100: 'hundred', 1000: 'thousand' };
  function plWord(n) {
    if (!Number.isInteger(n) || n < 1) return null;
    const w = n < 20 ? ONES[n] : TENS[n]; if (!w) return null;
    return w === 'six' ? 'sixes' : /y$/.test(w) ? w.slice(0, -1) + 'ies' : w === 'twelve' ? 'twelves' : w + 's';
  }
  // every number a text writes ("1,353", "0.5"); a header's "4-digit" and a unit fraction's 1 ("1/3 of") are not numbers it gives
  const numsOf = t => { const out = []; String(t || '').replace(/\d+-digit/gi, ' ').replace(/(?<![\d.,])1\s*\/\s*(?=\d)/g, ' ').replace(/\d+(?:,\d{3})*(?:\.\d+)?/g, m => { const v = +m.replace(/,/g, ''); if (isFinite(v)) out.push(v); return m; }); return out; };
  // a whole number written in steps: commas over 999, no units
  const B_ = x => `<b>${x}</b>`;
  // "Count in 12s: 12, 24, 36." (more than 6: "9, 18, ... 72"); the last number is the answer (blue)
  const countLine = (n, e, F, last) => { const xs = []; for (let k = 1; k <= n; k++) xs.push(rnd(k * e)); const L = last ? last(xs[n - 1]) : F(xs[n - 1]); return n <= 6 ? xs.slice(0, -1).map(F).concat([L]).join(', ') : `${F(xs[0])}, ${F(xs[1])}, ... ${L}`; };
  // the equal parts fill one by one (the step is drawn with them all filled; this replays the filling)
  const fillAnim = ctx => {
    const els = [...ctx.v.box.querySelectorAll('[data-p] > rect')].filter(r => /^e\d+$/.test(r.parentNode.getAttribute('data-p')));
    if (!els.length) return null;
    const keep = els.map(r => r.style.fill), gap = Math.min(420, 2400 / els.length);
    els.forEach(r => { r.style.fill = '#ffffff'; });
    const ts = els.map((r, i) => setTimeout(() => { r.style.fill = keep[i]; }, 250 + i * gap));
    return { stop: () => { ts.forEach(clearTimeout); els.forEach((r, i) => { r.style.fill = keep[i]; }); } };
  };
  // the group plan's count (design review 12 Dec): only the parts counted so far are drawn; they appear one by one
  const growAnim = ctx => {
    const els = [...ctx.v.box.querySelectorAll('[data-p]')].filter(g => /^e\d+$/.test(g.getAttribute('data-p')));
    if (!els.length) return null;
    const gap = Math.min(420, 2400 / els.length);
    els.forEach(g => { g.style.visibility = 'hidden'; });
    const ts = els.map((g, i) => setTimeout(() => { g.style.visibility = ''; }, 250 + i * gap));
    return { stop: () => { ts.forEach(clearTimeout); els.forEach(g => { g.style.visibility = ''; }); } };
  };
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start); S0.rev = S0.rev || {}; S0.hid = S0.hid || {}; S0.st = S0.st || {};
    const it = solve(S0), T = v => txt(S0, v);
    // the words say the unit (27 cm, 8 candies, 75°); the sums do not
    const uw = W1.unitWord(S0.unit), U = v => { const t = typeof v === 'number' ? T(v) : String(v); return !uw || /[a-z°]/i.test(t) || num(v) === 1 ? t : uw === '°' ? t + '°' : t + ' ' + uw; };
    const SP = (c, v, u) => `<span class="dm-${c}">${esc(u ? U(v) : typeof v === 'number' ? T(v) : String(v))}</span>`;
    // the answer must be the problem's (when it says one), and not one step of a longer problem (526 + 3, then − 2)
    const ansOk = v => {
      const A = P.ans || []; if (!A.length) return true;
      if (!A.some(a => near(a, v))) return false;
      const z = A[A.length - 1], gv = it.filter(x => !x.q).map(x => num(x.v));
      return z < 10 || near(z, v) || gv.some(g => near(g, z)) || [10, 100, 1000].some(k => near(z * k, v));
    };
    const col = (S, m) => { S.col = Object.assign({}, S.col, m); };
    const hi = k => `[data-p="${k}"] > rect`;
    const text = String(P.text || ''), ang = S0.unit === '°' || /angle|°/i.test(text);
    const G = { T, SP, U_: v => esc(U(v)), ansOk, col, hi, it, S0, N: v => fmtU(num(v), ''), P, text };
    // algebra pairs ("3a + b = 12, find every pair"): many answers, no plan
    if (/\bpairs?\b/i.test(text) && (/\b\d*[a-z]\s*[+−-]\s*\d*[a-z]\b/i.test(text) || /\b(every|all|possible|find)\s+(the\s+)?pairs?\b/i.test(text))) return null;
    // a step of a longer problem (the set-up says "Step 1"), or "3 fourths of 12" (one share is not the answer): no demo
    if (ctx.loaded && /\bstep\b/i.test(String(ctx.loaded.label || ''))) return null;
    if (S0.mode === 'share' && /(?<![\d.])([2-9]|[1-9]\d+)\s*(\/\s*\d+|halves|thirds|fourths|quarters|fifths|sixths|eighths|tenths)\b/i.test(text)) return null;
    let r = null;
    // a two-step compare story (Ben 24, Sam 13 more, how many in all): one bar is worked out from the story first
    if (S0.mode === 'compare') r = storyDemo(G);
    if (!r) {
      // every number the demo starts from is one the problem shows (a straight line's 180 and a turn's 360 are known,
      // and 1 kg = 1,000 g)
      const WN = { 2: /\b(half|halves|double|twice)\b/i, 3: /\bthirds?\b/i, 4: /\b(fourths?|quarters?)\b/i, 5: /\bfifths?\b/i, 10: /\btenths?\b/i };
      const CONV = { g: [1000, /\bkg\b/i], ml: [1000, /\b(l|litres?|liters?)\b/i], m: [1000, /\bkm\b/i], cm: [100, /\bm\b/], mm: [10, /\bcm\b/] };
      const inProb = x => {
        if (x.q) return true;
        const v = num(x.v); if (!fin(v)) return false;
        if (ang && (v === 180 || v === 360)) return true;
        if (WN[v] && WN[v].test(text)) return true;
        const cv = CONV[S0.unit]; if (cv && v === cv[0] && cv[1].test(text)) return true;
        const forms = [String(x.v).replace(/^[^\d]+|[^\d]+$/g, ''), String(v), fmtU(v, ''), Number.isInteger(v) ? '' : v.toFixed(2)].filter(f => f && /\d/.test(f));
        return forms.some(f => new RegExp(f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!\\d|[.,]\\d)').test(text));
      };
      if (!it.every(inProb)) return null;
      if (S0.mode === 'partwhole') r = pwDemo(G);
      else if (S0.mode === 'compare') r = cmpDemo(G);
      else r = grpDemo(G);
    }
    if (!r || r.steps.length < 2 || r.steps.length > 6) return null;
    // never a number that is not a number: a NaN anywhere is no plan
    if (r.steps.some(s => /NaN|undefined/.test(s.say))) return null;
    // no answer to check against: every number the problem writes must be one the plan uses (6 cookies use 60 g, 240 g:
    // the greatest number of cookies is not 240 ÷ 60), else no plan
    if (!(P.ans || []).length) {
      const used = it.map(x => num(x.v)).filter(fin).concat(numsOf(r.steps.map(s => s.say.replace(/<[^>]+>/g, ' ')).join(' ')));
      // a picture's labels run together in the words ("425" and "238" read as 425238): those are numbers the plan uses
      const us = [...new Set(used.filter(u => Number.isInteger(u) && u >= 0).map(String))];
      const glued = (t, d) => t === '' || (d < 6 && us.some(u => t.startsWith(u) && glued(t.slice(u.length), d + 1)));
      if (numsOf(text).some(n => n !== 1 && !used.some(u => near(u, n)) && !(Number.isInteger(n) && glued(String(n), 0)))) return null;
    }
    return r;
  }
  const andL = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  const EQS = (parts, op, ans) => done => parts.map(x => TK.EQ.g(x)).join(TK.EQ.op(op)) + '<span class="eq-op">=</span>' + TK.EQ.a(ans, done);
  // the last step: the answer shown blue on the bar
  const ansRun = (k, pre) => S => { if (pre) pre(S); S.col = Object.assign({}, S.col, { [k === 'e' ? 'e*' : k]: DM.a }); S.dmA = k; S.rev[k] = true; };
  function pwDemo(G) {
    const { T, SP, U_, ansOk, col, hi, it } = G, w = it[0], ps = it.slice(1), qp = ps.filter(p => p.q);
    if (ps.some(p => !p.q && !fin(num(p.v)))) return null;
    // values written with their money ("QR 0.50"): the answer is written the same way, else no demo
    const strs = ps.concat([w]).filter(x => !x.q && typeof x.v === 'string' && /[a-z]/i.test(x.v));
    const qr = strs.length && strs.every(x => /^QR \d/.test(x.v)), Ta = v => qr ? fmtU(v, 'QR') : T(v);
    if (strs.length && !qr) return null;
    if (w.q) {
      // the whole is the "?": add the parts
      if (qp.length || ps.length < 2 || ps.length > 6) return null;
      const vals = ps.map(p => num(p.v)), W = rnd(sum(vals));
      if (!near(num(w.v), W) || !ansOk(W)) return null;
      const steps = [], c = i => PCS[i % 3], cm = {};
      if (ps.length <= 3) {
        const lead = ['One part is', ps.length === 2 ? 'The other part is' : 'Another part is', 'The last part is'];
        ps.forEach((p, i) => { cm[p.k] = DM[c(i)]; const m = Object.assign({}, cm); steps.push({ say: `${lead[i]} ${SP(c(i), p.v, 1)}.`, hi: hi(p.k), run: S => col(S, m) }); });
      } else {
        // many parts: the same number, the same color (3 sticks of 9 orange, 2 of 12 green)
        const dv = [...new Set(vals)], cv = i => c(dv.indexOf(vals[i]));
        ps.forEach((p, i) => { cm[p.k] = DM[cv(i)]; });
        const same = vals.every(v => v === vals[0]);
        steps.push({ say: same ? `There are ${ps.length} parts of ${SP('o', ps[0].v, 1)}.` : `The parts are ${andL(ps.map((p, i) => SP(cv(i), p.v)))}.`, hi: ps.map(p => hi(p.k)), run: S => { if (same) ps.forEach(p => { cm[p.k] = DM.o; }); col(S, cm); } });
      }
      const sumT = ps.map(p => T(p.v)).join(' + ');
      steps.push({ say: `Add the parts: ${sumT}.`, hi: hi('w'), run: S => col(S, cm) });
      const wU = qr ? esc(Ta(W)) : U_(W);
      steps.push({ say: `The whole is ${qr ? SP('a', Ta(W)) : SP('a', W, 1)}.${TK.EQ.end(`The parts make the whole: ${sumT} = ${Ta(W)}.`, `${andL(ps.map(p => B_(T(p.v))))} make ${B_(wU)}.`)}`, hi: hi('w'), run: ansRun('w', S => col(S, cm)) });
      return { eq: EQS(ps.map(p => T(p.v)), '+', Ta(W)), steps };
    }
    // one part is the "?": the whole take away the other parts
    if (qp.length !== 1 || !fin(num(w.v)) || ps.length > 4 || qr) return null;
    const kn = ps.filter(p => !p.q), q = qp[0], X = rnd(num(w.v) - sum(kn.map(p => num(p.v))));
    if (!(X > 0) || !near(num(q.v), X) || !ansOk(X)) return null;
    const steps = [], cm = { w: DM.y };
    steps.push({ say: `The whole is ${SP('y', w.v, 1)}.`, hi: hi('w'), run: S => col(S, { w: DM.y }) });
    kn.forEach((p, i) => { cm[p.k] = DM[PCS[i]]; const m = Object.assign({}, cm); steps.push({ say: `${i ? 'Another part is' : 'One part is'} ${SP(PCS[i], p.v, 1)}.`, hi: hi(p.k), run: S => col(S, m) }); });
    const subT = [T(w.v)].concat(kn.map(p => T(p.v))).join(' − ');
    steps.push({ say: `Find the missing part: ${subT}.`, hi: hi(q.k), run: S => col(S, cm) });
    const ord = ps.map(p => p.q ? T(X) : T(p.v)).join(' + ');
    steps.push({ say: `So ${subT} = ${SP('a', X)}.${TK.EQ.end(`The parts make the whole: ${ord} = ${T(w.v)}.`, `${andL(ps.map(p => B_(p.q ? T(X) : T(p.v))))} make ${B_(U_(w.v))}.`)}`, hi: hi(q.k), run: ansRun(q.k, S => col(S, cm)) });
    return { eq: EQS([T(w.v)].concat(kn.map(p => T(p.v))), '-', T(X)), steps };
  }
  // a bar's name for the words ("Huda"); none when the bar is named by its number ("40")
  const barName = b => { const l = String(b.label || '').trim(); return l && !/^[\d.,\s]+$/.test(l) && !/^Bar \d+$/.test(l) ? l[0].toUpperCase() + l.slice(1) : null; };
  function cmpDemo(G) {
    const { T, SP, U_, ansOk, col, hi, it, P, text } = G, bs = it.filter(x => x.k[0] === 'b'), d = it.find(x => x.k === 'd');
    if (bs.length !== 2 || !d) return null;
    const L0 = barName(bs[0]), L1 = barName(bs[1]);
    if (!bs[0].q && !bs[1].q) {
      const a = num(bs[0].v), b = num(bs[1].v); if (!fin(a) || !fin(b) || a === b || !(a > 0) || !(b > 0)) return null;
      const bi = a > b ? 0 : 1, big = bs[bi], sm = bs[1 - bi], Lb = bi ? L1 : L0, Ls = bi ? L0 : L1;
      const cm = { [big.k]: DM.o, [sm.k]: DM.g };
      const first = Lb && Ls ? `${Lb} is ${SP('o', big.v, 1)}. ${Ls} is ${SP('g', sm.v, 1)}.` : `The long bar is ${SP('o', big.v, 1)}. The short bar is ${SP('g', sm.v, 1)}.`;
      // "Which is longer / shorter?": the bar is the answer (2 steps, that bar outlined blue)
      const wm = text.match(/\bwhich\b[^?.]*?\b(longer|shorter|taller|heavier|lighter|greater|smaller|bigger|more|fewer|less)\b/i);
      if (wm && !/\bhow (many|much)\b/i.test(text)) {
        if (!Lb || !Ls) return null;
        const wd = wm[1].toLowerCase(), low = /^(shorter|lighter|smaller|fewer|less)$/.test(wd), ab = low ? sm : big, ob = low ? big : sm, La = low ? Ls : Lb, Lo = low ? Lb : Ls;
        const has = /^(more|fewer|less)$/.test(wd), line = `${La} ${has ? 'has' : 'is'} ${wd}`;
        return { eq: () => '', steps: [
          { say: first, hi: [hi(big.k), hi(sm.k)], run: S => { S.noGap = true; col(S, cm); } },
          { say: `<span class="dm-a">${esc(line)}</span>.${TK.EQ.end(`${T(big.v)} is more than ${T(sm.v)}.`, `${B_(esc(La))} ${has ? 'has' : 'is'} ${wd} than ${B_(esc(Lo))}.`)}`, hi: hi(ab.k), run: S => { S.noGap = true; col(S, Object.assign({}, cm, { [ab.k]: DM.a })); S.dmA = ab.k; } },
        ] };
      }
      // the gap: the longer bar take away the shorter (spec: "Line them up. The gap is the difference.")
      if (!d.q) return null;
      const D = rnd(Math.abs(a - b));
      if (!near(num(d.v), D) || !ansOk(D)) return null;
      const steps = [
        { say: first, hi: [hi(big.k), hi(sm.k)], run: S => { S.noGap = true; col(S, cm); } },
        { say: 'Line them up. The gap is the difference.', hi: null, run: S => { S.noGap = false; col(S, Object.assign({}, cm, { d: DM.a })); } },
        { say: `${T(big.v)} − ${T(sm.v)} = ${SP('a', D)}. The gap is ${SP('a', D, 1)}.${TK.EQ.end(`${T(sm.v)} + ${T(D)} = ${T(big.v)}.`, `${B_(U_(big.v))} is ${B_(U_(D))} more than ${B_(U_(sm.v))}.`)}`, hi: null, run: ansRun('d', S => col(S, cm)) },
      ];
      return { eq: EQS([T(big.v), T(sm.v)], '-', T(D)), steps };
    }
    if (!d.q && bs.filter(b => b.q).length === 1) {
      // a bar is the "?": the other bar and the difference (more or fewer: the problem's answer says which)
      if (!L0 || !L1) return null;
      const j = bs[0].q ? 0 : 1, kb = bs[1 - j], qb = bs[j], k = num(kb.v), dn = num(d.v);
      if (!fin(k) || !fin(dn) || !(dn > 0) || !(P.ans || []).length) return null;
      const hits = [rnd(k + dn), rnd(k - dn)].filter(v => v > 0 && P.ans.some(a => near(a, v)));
      if (hits.length !== 1) return null;
      const X = hits[0], plus = X > k, Lq = j ? L1 : L0, Lk = j ? L0 : L1, cq = 'b' + (1 - j);
      // the "?" bar drawn at its true length (hidden until the end)
      const fixQ = S => { S.m.bars[j].value = X; S.hid = Object.assign({}, S.hid, { [qb.k]: true }); S.rev[qb.k] = false; };
      const cm = { [cq]: DM.o, d: DM.g };
      const op = plus ? '+' : '−';
      const steps = [
        { say: `${Lk}: ${SP('o', kb.v, 1)}.`, hi: hi(cq), run: S => { fixQ(S); col(S, { [cq]: DM.o }); } },
        { say: `${Lq} has ${SP('g', d.v, 1)} ${plus ? 'more' : 'less'}.`, hi: hi('d'), run: S => { fixQ(S); col(S, cm); } },
        { say: `Find ${Lq}: ${T(k)} ${op} ${T(dn)}.`, hi: hi(qb.k), run: S => { fixQ(S); col(S, cm); } },
        { say: `So ${T(k)} ${op} ${T(dn)} = ${SP('a', X)}.${TK.EQ.end(plus ? `${Lq} is the longer bar: ${T(k)} and ${T(dn)} more.` : `${Lq} is the shorter bar: ${T(dn)} less than ${T(k)}.`, `${B_(U_(X))} is ${B_(U_(dn))} ${plus ? 'more' : 'less'} than ${B_(U_(k))}.`)}`, hi: hi(qb.k), run: ansRun(qb.k, S => { fixQ(S); col(S, cm); S.hid[qb.k] = false; }) },
      ];
      return { eq: EQS([T(k), T(dn)], plus ? '+' : '-', T(X)), steps };
    }
    return null;
  }
  /* the two-step story (spec 3, compare): "Huda scores 1,353. Ali scores 230 fewer than Huda. How many altogether?" The bar
     whose number the story gives comes first; the other is that number and the difference (more or fewer); then, when
     the story asks for both together, the two bars are added. Everything is read from the words and checked against the
     set-up's bars; anything that does not fit is no plan. */
  function storyDemo(G) {
    const { T, SP, U_, ansOk, col, hi, it } = G, bs = it.filter(x => x.k[0] === 'b');
    if (bs.length !== 2) return null;
    // the story up to its question: words after it (a worked answer, a picture's labels) are not the story
    const qi = G.text.indexOf('?'), text = qi > 0 ? G.text.slice(0, qi + 1) : G.text;
    const dm = text.match(/(?<![\d.,])(\d+(?:,\d{3})*(?:\.\d+)?)\s+(?:[a-z]+\s+){0,2}?(more|fewer|less)\b/i); if (!dm) return null;
    const dn = +dm[1].replace(/,/g, ''), more = /more/i.test(dm[2]);
    const L = bs.map(barName); if (!L[0] || !L[1] || !(dn > 0)) return null;
    const ns = numsOf(text), inT = b => !b.q && fin(num(b.v)) && ns.some(n => near(n, num(b.v)));
    const kj = [0, 1].filter(j => inT(bs[j]));
    if (kj.length !== 1) return null;
    const j = kj[0], o = 1 - j, kb = bs[j], ob = bs[o], k = num(kb.v);
    if (bs.some(b => near(num(b.v), dn))) return null;
    const X = rnd(more ? k + dn : k - dn); if (!(X > 0)) return null;
    // the set-up's other bar (when it has a number) must be the one the story makes
    if (!ob.q && !near(num(ob.v), X)) return null;
    const total = /\b(altogether|in all|in total|total|together|both|combined)\b/i.test(text);
    const TOT = rnd(k + X), A = total ? TOT : X;
    if (!ansOk(A)) return null;
    const Lk = L[j], Lo = L[o], ko = 'b' + j, oo = 'b' + o, word = more ? 'more' : 'fewer', op = more ? '+' : '−';
    const room = S => { S.cmpRoom = total; S.m.bars[o].value = X; S.m.diff = dn; };
    const c1 = { [ko]: DM.o }, c2 = { [ko]: DM.o, [oo]: DM.g, d: DM.y };
    const s1 = { say: `${Lk} has ${SP('o', kb.v, 1)}.`, hi: hi(ko), run: S => { room(S); S.dmOff = { [oo]: true }; S.noGap = true; col(S, c1); } };
    if (total) {
      const steps = [s1,
        { say: `${Lo} has ${SP('y', dn)} ${word}: ${T(k)} ${op} ${T(dn)} = ${SP('g', X)}.`, hi: [hi(oo), '[data-p="d"] > rect'], run: S => { room(S); S.dmOff = {}; S.noGap = false; S.rev[oo] = true; S.rev.d = true; col(S, c2); } },
        { say: `In all: ${T(k)} + ${T(X)} = ${SP('a', TOT)}.${TK.EQ.end(`The two bars together: ${Lk} ${T(k)} and ${Lo} ${T(X)}.`, `${B_(esc(Lk))} and ${B_(esc(Lo))} have ${B_(U_(TOT))} in all.`)}`, hi: [hi(ko), hi(oo)], run: S => { room(S); S.rev[oo] = true; S.rev.d = true; col(S, c2); S.m.tot = TOT; S.rev.t = true; S.dmA = 't'; } },
      ];
      // the story in three chips, not "1,353 + (1,353 − 230) =" (design review 12 Dec: too hard to read for the grade)
      const dot = '<span class="eq-op">·</span>';
      return { eq: done => `${TK.EQ.g(`${Lk} ${T(k)}`)}${dot}${TK.EQ.g(`${Lo} ${T(dn)} ${word}`)}${dot}<span class="eq-w">In all</span>${TK.EQ.a(T(TOT), done)}`, steps };
    }
    const steps = [s1,
      { say: `${Lo} has ${SP('y', dn)} ${word}.`, hi: '[data-p="d"] > rect', run: S => { room(S); S.dmOff = {}; S.noGap = false; S.hid = Object.assign({}, S.hid, { [oo]: true }); S.rev[oo] = false; S.rev.d = true; col(S, { [ko]: DM.o, d: DM.y }); } },
      { say: `${T(k)} ${op} ${T(dn)} = ${SP('a', X)}. ${Lo} has ${SP('a', X, 1)}.${TK.EQ.end(more ? `${Lo} is ${T(k)} and ${T(dn)} more.` : `${T(X)} + ${T(dn)} = ${T(k)}.`, `${B_(U_(X))} is ${B_(U_(dn))} ${word} than ${B_(U_(k))}.`)}`, hi: hi(oo), run: ansRun(oo, S => { room(S); S.hid = Object.assign({}, S.hid, { [oo]: false }); S.rev.d = true; col(S, { [ko]: DM.o, d: DM.y }); }) },
    ];
    return { eq: EQS([T(k), T(dn)], more ? '+' : '-', T(X)), steps };
  }
  function grpDemo(G) {
    const { T, SP, ansOk, col, hi, it, S0, N, U_, P } = G, t = it.find(x => x.k === 't'), g = it.find(x => x.k === 'g'), e = it.find(x => x.k === 'e');
    const nq = [t, g, e].filter(x => x.q).length; if (nq !== 1) return null;
    const tn = num(t.v), gn = num(g.v), en = num(e.v);
    if (![tn, gn, en].every(fin) || !Number.isInteger(gn) || gn < 1 || gn > 60 || !(en > 0)) return null;
    if (!near(gn * en, tn)) return null;
    // the words the picture writes under the brace: shares (Share) or groups
    const un = S0.mode === 'share' ? 'share' : 'group';
    const all = { 'e*': DM.o };
    // the Class echo line (Tim, 11 Dec: "There are 4 twelves in 48"): short, the numbers bold blue
    const pw = plWord(en), unitless = U_(e.v) === T(e.v) && U_(t.v) === T(t.v);
    const many = pw && unitless ? `${B_(N(gn))} ${pw}` : `${B_(N(gn))} groups of ${B_(U_(e.v))}`;
    const echoIn = `There are ${many} in ${B_(U_(t.v))}.`;
    const end = (w, e) => TK.EQ.end(w, e);
    const why = gn <= 5 ? `${Array(gn).fill(T(e.v)).join(' + ')} = ${T(tn)}.` : `${N(gn)} groups of ${T(e.v)} make ${T(tn)}.`;
    if (t.q) {
      // the total (spec 3, equal groups): 3 equal parts, count in 12s, 3 × 12 = 36
      if (!ansOk(tn)) return null;
      // the problem's own order for the sum (30 × 4 =), else parts × each
      const ex = P.ex, ord = ex && ex.op === '*' && near(ex.a, en) && near(ex.b, gn) && !near(en, gn) ? [T(e.v), N(gn)] : [N(gn), T(e.v)];
      const steps = [
        { say: `${SP('y', N(gn))} equal parts. Each part is ${SP('o', e.v, 1)}.`, hi: '[data-p^="e"] > rect', run: S => col(S, {}) },
        { say: `Count in ${T(e.v)}s: ${countLine(gn, en, T, v => SP('a', v))}.`, hi: '[data-p^="e"] > rect', run: S => col(S, all), anim: fillAnim },
        { say: `${ord[0]} × ${ord[1]} = ${SP('a', tn)}.${end(why, `${many.charAt(0).toUpperCase() + many.slice(1)} are ${B_(U_(t.v))}.`)}`, hi: hi('t'), run: ansRun('t', S => col(S, all)) },
      ];
      return { eq: EQS(ord, '*', T(tn)), steps };
    }
    if (e.q) {
      // one share (a group's or an equal part's "?": 80 ÷ 4 as groups, 3x = 21 as 3 equal parts)
      if (!ansOk(en)) return null;
      const steps = [
        { say: `The whole is ${SP('y', t.v, 1)}.`, hi: hi('t'), run: S => col(S, { t: DM.y }) },
        { say: `Cut the bar into ${SP('y', N(gn))} equal ${un}s.<br>Each ${un} is the same.`, hi: '[data-p^="e"] > rect', run: S => col(S, Object.assign({ t: DM.y }, all)) },
        { say: `Find one ${un}: ${T(t.v)} ÷ ${N(gn)}.`, hi: hi('e0'), run: S => col(S, Object.assign({ t: DM.y }, all)) },
        { say: `So ${T(t.v)} ÷ ${N(gn)} = ${SP('a', en)}.${end(`${N(gn)} equal ${un}s of ${T(en)} make the whole: ${N(gn)} × ${T(en)} = ${T(tn)}.`, echoIn)}`, hi: '[data-p^="e"] > rect', run: ansRun('e', S => col(S, { t: DM.y })) },
      ];
      return { eq: EQS([T(t.v), N(gn)], '/', T(en)), steps };
    }
    // how many parts (spec 3, group): the whole is 27, each part is 9, count parts of 9 until we reach 27
    if (!ansOk(gn)) return null;
    const steps = [
      { say: `The whole is ${SP('y', t.v, 1)}. Each part is ${SP('o', e.v, 1)}.`, hi: [hi('t'), hi('e0')], run: S => col(S, { t: DM.y, e0: DM.o }) },
      { say: `Count parts of ${T(e.v)} until we reach ${T(t.v)}: ${countLine(gn, en, T)}.`, hi: '[data-p^="e"] > rect', run: S => { S.gsh = true; col(S, Object.assign({ t: DM.y }, all)); }, anim: growAnim },
      { say: `${SP('a', N(gn))} parts. ${T(t.v)} ÷ ${T(e.v)} = ${SP('a', N(gn))}.${end(`${N(gn)} × ${T(e.v)} = ${T(tn)}.`, echoIn)}`, hi: null, run: ansRun('g', S => { S.gsh = true; col(S, Object.assign({ t: DM.y }, all)); }) },
    ];
    return { eq: EQS([T(t.v), T(e.v)], '/', N(gn)), steps };
  }

  const def = {
    key: 'barmodel', aliases: ['bar'], title: 'Bar model', icon: '▭', place: 'band', kit: 'Bar', ctrlAt: 'under', headH: 0, winId: 'p-barmodel', fluid: 'both',
    demo,
    /* a set-up with no "?" and no answer (spec 3: "Part-whole and share with no stored answer"): the value the problem's
       words do not give is the one to find, so it becomes the "?" (worked out from the others). Only when exactly one
       value is missing from the words; otherwise the set-up stays as it is (and Show me has no plan). */
    fromProb(cfg, P) {
      const c = Object.assign({}, cfg); if (c.answer != null || c.answers != null) return null;
      const text = String((P && P.text) || ''), ns = numsOf(text);
      const WN = { 2: /\b(half|halves|double|twice)\b/i, 3: /\bthirds?\b/i, 4: /\b(fourths?|quarters?)\b/i, 5: /\bfifths?\b/i, 10: /\btenths?\b/i };
      const seen = v => { const n = num(v); return fin(n) && (ns.some(x => near(x, n)) || (WN[n] && WN[n].test(text))); };
      const isN = v => typeof v === 'number' && fin(v);
      const mode = c.mode || 'partwhole';
      if (mode === 'partwhole') {
        let parts = Array.isArray(c.parts) ? c.parts.slice() : null; if (!parts || !parts.length || !parts.every(isN)) return null;
        if (c.whole == null && c.k === 'bar') c.whole = sum(parts);
        if (!isN(c.whole)) return null;
        const vals = [c.whole].concat(parts), miss = vals.map((v, i) => seen(v) ? -1 : i).filter(i => i >= 0);
        if (miss.length !== 1) return null;
        if (miss[0] === 0) c.whole = '?'; else { parts[miss[0] - 1] = '?'; c.parts = parts; }
        if (!c.mode) c.mode = 'partwhole';
        return c;
      }
      if (mode === 'share' || mode === 'group' || mode === 'equal') {
        const ks = ['total', 'groups', 'each']; if (!ks.every(k => isN(c[k]))) return null;
        const miss = ks.filter(k => !seen(c[k])); if (miss.length !== 1) return null;
        c[miss[0]] = '?'; return c;
      }
      if (mode === 'compare') {
        const bars = Array.isArray(c.bars) ? c.bars : null; if (!bars || bars.length !== 2 || !bars.every(b => b && isN(b.value)) || !isN(c.diff)) return null;
        if (seen(c.diff) || !bars.every(b => seen(b.value))) return null;
        c.diff = '?'; return c;
      }
      return null;
    },
    winW: (ctx, AW) => Math.min(AW, 1300),
    init(cfg, ctx) {
      let c = Object.assign({}, cfg);
      if (ctx.key === 'bar' || c.k === 'bar') {            // bar: the whole is the parts' total unless whole is given
        const ps = Array.isArray(c.parts) ? c.parts : [], ok = ps.length && ps.every(p => fin(num(p)));
        if (Object.keys(c).filter(k => k !== 'k').length) c = Object.assign({ mode: 'partwhole', whole: ok ? sum(ps.map(num)) : '?' }, c);
      }
      const mode = DEF[c.mode] ? c.mode : 'partwhole';
      if (mode === 'compare' && !Array.isArray(c.bars) && (c.a != null || c.b != null)) { c.bars = [{ value: c.a != null ? c.a : '?' }, { value: c.b != null ? c.b : '?' }]; if (c.diff === undefined) c.diff = '?'; }
      const m = Object.assign(clone(DEF[mode]), {});
      Object.keys(c).forEach(k => { if (['whole', 'parts', 'labels', 'bars', 'diff', 'total', 'groups', 'each'].includes(k)) m[k] = clone(c[k]); });
      if (mode === 'partwhole' && (!Array.isArray(m.parts) || !m.parts.length)) m.parts = [6, '?'];
      if (mode === 'compare') m.bars = (Array.isArray(m.bars) && m.bars.length ? m.bars : clone(DEF.compare.bars)).map(x => (x && typeof x === 'object') ? x : { value: x });
      const s = { mode, m, unit: c.unit || '', st: { answers: c.answers, answer: c.answer }, hid: {} };
      s.rev = {}; solve(s).forEach(x => { if (!x.q) s.rev[x.k] = true; });
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hid = s.hid || {}; s.st = s.st || {}; },
    hidden(ctx, k) { if (/^e\d+$/.test(k)) k = 'e'; const x = item(ctx.s, k); return !!x && (x.q || ctx.s.hid[k]) && !ctx.shown(k); },
    read(ctx) {
      const s = ctx.s, it = solve(s), firstQ = (it.find(x => x.q) || {}).k;
      return it.map(x => ({ k: x.k, label: x.label.length > 14 ? x.label.slice(0, 13) + '…' : x.label, val: txt(s, x.v), html: TK.util.fracText(txt(s, x.v)), big: x.k === firstQ, small: it.length > 4 && x.k !== firstQ && x.k !== 'w' }));
    },
    // what the model shows (tools_touch_test): every value not hidden, the bars' names, the parts' labels
    shows(ctx) {
      const s = ctx.s, out = [];
      solve(s).forEach(x => { if (!this.hidden(ctx, x.k)) out.push(txt(s, x.v)); if (s.mode === 'compare' && x.k[0] === 'b') out.push(x.label); });
      if (Array.isArray(s.m.labels)) s.m.labels.forEach(l => { if (l != null) out.push(String(l)); });
      return out;
    },
    // a value that is the problem's answer (and not one it gives) becomes a "?" (worked out from the others)
    hideAnswer(cfg, A) {
      const q = v => v != null && !isQ(v) && A.hit(num(v));
      ['whole', 'diff', 'total', 'groups', 'each'].forEach(k => { if (q(cfg[k])) cfg[k] = '?'; });
      if (Array.isArray(cfg.parts)) cfg.parts = cfg.parts.map(v => q(v) ? '?' : v);
      if (Array.isArray(cfg.bars)) cfg.bars = cfg.bars.map(b => b && typeof b === 'object' && q(b.value) ? Object.assign({}, b, { value: '?' }) : b);
      return cfg;
    },
    // the picked part: a tap on it; else the first value that is a number on show
    pick(ctx) {
      const s = ctx.s, it = solve(s), k = ctx.sel && ctx.sel.k, kk = k && /^e\d+$/.test(k) ? 'e' : k;
      return kk && it.some(x => x.k === kk) ? kk : null;
    },
    controls(ctx) {
      // nothing picked: only the readings (the picture keeps its room); a tap on a part brings its − / + and Hide
      const s = ctx.s, k = this.pick(ctx), x = k ? item(s, k) : null, hid = !!x && this.hidden(ctx, k), n = x ? num(x.v) : NaN, lab = !x ? '' : x.label.length > 16 ? x.label.slice(0, 15) + '…' : x.label;
      const keep = () => { ctx.sel = { k }; }, low = k === 'g' ? 1 : 0, hi = k === 'g' ? 60 : 1e7;
      const pi = /^p\d+$/.test(k) ? +k.slice(1) : -1, en = pi >= 0 && fin(n);
      return [
        !hid && fin(n) ? { t: 'step', k: 'val', label: lab, val: n, html: TK.util.fracText(txt(s, x.v)), min: low, max: hi,
          inc: () => { keep(); this.resize(s, k, Math.round((n + 1) * 1000) / 1000); }, dec: () => { keep(); if (n - 1 < low) return false; this.resize(s, k, Math.round((n - 1) * 1000) / 1000); } } : null,
        !x ? null : hid ? { t: 'btn', k: 'show', label: `Show ${lab}`, ic: 'eye', pri: true, run: () => { keep(); s.rev[k] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.hid[k] = true; s.rev[k] = false; s.all = false; } },
        { t: 'seg', k: 'mode', label: 'Model', val: s.mode, opt: true, opts: MODES, pick: v => { s.mode = v; s.m = clone(DEF[v]); s.st = {}; s.hid = {}; s.rev = {}; solve(s).forEach(y => { if (!y.q) s.rev[y.k] = true; }); s.all = false; ctx.sel = null; } },
        s.mode === 'partwhole' ? { t: 'btn', k: 'sp2', label: 'Split this part in 2', ic: 'split', opt: true, dis: !en || s.m.parts.length >= 12, why: en ? 'Up to 12 parts' : 'Pick a part with a number first', run: () => this.split(s, pi, 2) } : null,
        s.mode === 'partwhole' ? { t: 'btn', k: 'sp3', label: 'Split this part in 3', ic: 'split', opt: true, dis: !en || s.m.parts.length >= 11, why: en ? 'Up to 12 parts' : 'Pick a part with a number first', run: () => this.split(s, pi, 3) } : null,
        s.mode === 'partwhole' ? { t: 'btn', k: 'addp', label: 'Add a part', ic: 'plus', opt: true, dis: s.m.parts.length >= 12, why: 'Up to 12 parts', run: () => { s.m.parts.push(1); const w = num(s.m.whole); if (!isQ(s.m.whole) && fin(w) && !solve(s).slice(1).some(y => y.q)) s.m.whole = w + 1; s.rev['p' + (s.m.parts.length - 1)] = true; } } : null,
      ];
    },
    // Show steps (Tim, 4 Dec): one part a step, lit, with its value and the running result; the last step is the answer
    steps(ctx) {
      const s = ctx.s, it = solve(s), I = k => it.find(x => x.k === k) || {}, T = v => txt(s, v), N = k => len(I(k).v), out = [];
      const P = k => k === 'g' ? '[data-p="g"]' : `[data-p="${k}"] > rect`, rv = k => S => { S.rev[k] = true; }, all = S => { it.forEach(x => { S.rev[x.k] = true; }); };
      // a run of parts, added one at a time (at most 8 steps: the later ones go together)
      const adds = ps => {
        let tot = 0; const per = Math.max(1, Math.ceil(ps.length / 8));
        for (let i = 0; i < ps.length; i += per) {
          const grp = ps.slice(i, i + per), add = sum(grp.map(p => N(p.k))), was = tot; tot += add;
          const val = grp.length > 1 ? `${grp.length} parts: ${T(add)}` : (grp[0].label && !/^Part \d/.test(grp[0].label) ? `${grp[0].label}: ${T(add)}` : T(add));
          out.push({ say: i === 0 ? `${val}.` : `${val}. ${T(was)} + ${T(add)} = ${T(tot)}.`, hi: grp.map(p => P(p.k)), run: S => grp.forEach(p => { S.rev[p.k] = true; }) });
        }
        return tot;
      };
      if (s.mode === 'partwhole') {
        const ps = it.slice(1), w = it[0];
        if (w.q) {
          const tot = adds(ps);
          out.push({ say: `The whole is ${T(tot)}.`, hi: P('w'), run: all });
        } else {
          out.push({ say: `The whole is ${T(w.v)}.`, hi: P('w'), run: rv('w') });
          let left = N('w');
          ps.filter(p => !p.q).forEach(p => { const was = left; left -= N(p.k); out.push({ say: `${T(p.v)}. ${T(was)} − ${T(p.v)} = ${T(left)} left.`, hi: P(p.k), run: rv(p.k) }); });
          const qs = ps.filter(p => p.q);
          out.push({ say: qs.length === 1 ? `The missing part is ${T(qs[0].v)}.` : `The missing parts are ${qs.map(p => T(p.v)).join(' and ')}.`, hi: qs.map(p => P(p.k)), run: all });
        }
      } else if (s.mode === 'compare') {
        const bs = it.filter(x => x.k[0] === 'b'), d = I('d');
        bs.filter(b => !b.q).forEach(b => out.push({ say: `${b.label}: ${T(b.v)}.`, hi: P(b.k), run: rv(b.k) }));
        if (d.k && !d.q) out.push({ say: `The difference is ${T(d.v)}.`, hi: P('d'), run: rv('d') });
        if (d.k && d.q && bs.length >= 2) { const a = N('b0'), b = N('b1'); out.push({ say: `${T(Math.max(a, b))} − ${T(Math.min(a, b))} = ${T(d.v)}. The difference is ${T(d.v)}.`, hi: P('d'), run: all }); }
        else {
          const qb = bs.filter(b => b.q);
          qb.forEach((b, j) => {
            const on = N(b.k === 'b0' ? 'b1' : 'b0'), dn = len(d.v);
            const say = d.k && fin(on) && fin(dn) ? `${T(on)} ${b.k === 'b0' ? '+' : '−'} ${T(dn)} = ${T(b.v)}. ${b.label} is ${T(b.v)}.` : `${b.label} is ${T(b.v)}.`;
            out.push({ say, hi: P(b.k), run: j === qb.length - 1 ? all : rv(b.k) });
          });
          if (!qb.length && !out.length) out.push({ say: 'The bars, all shown.', hi: bs.map(b => P(b.k)), run: all });
        }
      } else {
        const t = I('t'), g = I('g'), e = I('e'), n = Math.round(num(g.v)), en = num(e.v), tn = num(t.v);
        // groups that do not make the total (7 groups of 4 is not 30): no steps that count to a wrong total
        if (fin(n) && fin(en) && fin(tn) && !near(n * en, tn)) return [];
        const unit = s.mode === 'share' ? 'share' : 'group', pl = k => k === 1 ? unit : unit + 's';
        const boxes = () => { const per = Math.max(1, Math.ceil(n / 8)); const r = []; for (let i = 0; i < n; i += per) r.push([...Array(Math.min(per, n - i)).keys()].map(j => i + j)); return r; };
        if (t.q) {
          let tot = 0;
          if (!e.q) out.push({ say: `${T(e.v)} in each ${unit}.`, hi: P('e0'), run: S => { S.rev.e = true; } });
          if (fin(n) && n > 0 && n <= 60) boxes().forEach(grp => { const was = tot; tot += grp.length * en; out.push({ say: grp.length > 1 ? `${grp.length} more ${pl(2)}. ${T(was)} + ${T(grp.length * en)} = ${T(tot)}.` : grp[0] === 0 ? `${unit[0].toUpperCase() + unit.slice(1)} 1: ${T(en)}.` : `${unit[0].toUpperCase() + unit.slice(1)} ${grp[0] + 1}: ${T(was)} + ${T(en)} = ${T(tot)}.`, hi: grp.map(j => P('e' + j)), run: S => { S.rev.e = true; S.rev.g = true; } }); });
          out.push({ say: `${T(g.v)} × ${T(e.v)} = ${T(t.v)}. The total is ${T(t.v)}.`, hi: P('t'), run: all });
        } else if (e.q) {
          out.push({ say: `${T(t.v)} in all.`, hi: P('t'), run: rv('t') });
          out.push({ say: `${T(g.v)} ${pl(n)}.`, hi: P('g'), run: rv('g') });
          out.push({ say: `${T(t.v)} ÷ ${T(g.v)} = ${T(e.v)}. ${T(e.v)} in each ${unit}.`, hi: '[data-p^="e"] > rect', run: all });
        } else {
          out.push({ say: `${T(t.v)} in all.`, hi: P('t'), run: rv('t') });
          let tot = 0;
          if (fin(n) && n > 0 && n <= 60 && fin(en)) boxes().forEach(grp => { const was = tot; tot += grp.length * en; out.push({ say: grp.length > 1 ? `${grp.length} more ${pl(2)} of ${T(en)}. ${T(was)} + ${T(grp.length * en)} = ${T(tot)}.` : grp[0] === 0 ? `${unit[0].toUpperCase() + unit.slice(1)} 1: ${T(en)}.` : `${unit[0].toUpperCase() + unit.slice(1)} ${grp[0] + 1}: ${T(was)} + ${T(en)} = ${T(tot)}.`, hi: grp.map(j => P('e' + j)), run: S => { S.rev.e = true; S.gsh = true; } }); });
          out.push({ say: `${T(t.v)} ÷ ${T(e.v)} = ${T(g.v)}. ${T(g.v)} ${pl(n)}.`, hi: P('g'), run: all });
        }
      }
      // never a step that says NaN (a value the set-up leaves out and nothing works out)
      return out.filter(x => !/NaN/.test(x.say));
    },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, values: solve(s).map(x => [x.k, x.v]), unit: s.unit, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // text grows with A− / A+ (tz); the kit keeps the numbers readable (minFs: the bar numbers' own size)
      const { s, v } = ctx, sel = ctx.sel || {}, tz = ctx.z || 1, rm = ctx.room();
      // the bar height for the room's shape (the drawing's height is linear in it): taller bars in a taller room
      const setBh = b => Object.defineProperty(s, '_bh', { value: b, writable: true, configurable: true, enumerable: false });
      setBh(BH0); const h0 = layout(s).H; setBh(BH0 + 100); const h1 = layout(s).H;
      const Ht = rm.w > 40 && rm.h > 40 ? W * rm.h / rm.w : 0;
      setBh(Ht && h1 > h0 ? clamp(Math.floor(BH0 + (Ht - h0) * 100 / (h1 - h0)), BH0, 260) : BH0);
      const L = layout(s), bh = s._bh, kz = clamp(bh / BH0, 1, 1.9);
      let g = '', grips = '';
      const cell = (k, r, cls, val, showT) => {
        const hid = this.hidden(ctx, k), t = hid ? '?' : txt(s, val), c = s.col[k] || s.col[k.replace(/\d+$/, '') + '*'];
        // Show me's colors: a tint with its own edge; the answer's number blue
        const ans = !hid && s.dmA && (s.dmA === k || (s.dmA === 'e' && /^e\d+$/.test(k)));
        return `<g data-p="${k}"><rect class="bm-p ${hid ? 'q' : cls}${sel.k === k ? ' hi' : ''}" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"${c && !hid ? ` style="fill:${c}${DMS[c] ? ';stroke:' + DMS[c] : ''}"` : ''}/>` +
          (showT === false ? '' : W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2 + 2, t, hid ? 40 * tz * kz : W1.fitSize(t, r[2], Math.min(r[3] * 0.62, 36 * tz * kz)), hid ? 'qtxt' : ans ? 'atxt' : 'bm-lab')) + '</g>';
      };
      const grip = (k, r) => `<rect class="bm-end" data-end="${k}" x="${r[0] + r[2] - 16}" y="${r[1] - 6}" width="32" height="${r[3] + 12}" rx="8"/><line class="bm-grip" x1="${r[0] + r[2] - 4}" x2="${r[0] + r[2] - 4}" y1="${r[1] + 26}" y2="${r[1] + r[3] - 26}"/><line class="bm-grip" x1="${r[0] + r[2] + 4}" x2="${r[0] + r[2] + 4}" y1="${r[1] + 26}" y2="${r[1] + r[3] - 26}"/>`;
      if (s.mode === 'partwhole') {
        g += cell('w', L.R.w, 'w', L.it[0].v);
        L.it.slice(1).forEach((p, i) => { g += cell(p.k, L.R[p.k], 'c' + (i % 4), p.v); });
        L.it.slice(1).forEach(p => { if (!p.q) grips += grip(p.k, L.R[p.k]); });
        if (Array.isArray(s.m.labels)) L.it.slice(1).forEach((p, i) => { if (s.m.labels[i] != null) { const r = L.R[p.k]; g += W1.textSVG(r[0] + r[2] / 2, L.extra.ly, String(s.m.labels[i]), W1.fitSize(s.m.labels[i], r[2], 30 * tz), 't-muted'); } });
      } else if (s.mode === 'compare') {
        const bs = L.it.filter(x => x.k[0] === 'b');
        // Show me: a bar not in the story yet (s.dmOff) is not drawn, nor the gap (s.noGap)
        const off = s.dmOff || {}, anyOff = bs.some(b => off[b.k]);
        bs.forEach((b, j) => { if (off[b.k]) return; const r = L.R[b.k]; if (isName(b.label)) g += W1.textSVG(LW / 2, r[1] + r[3] / 2, b.label, W1.fitSize(b.label, LW - 24, 32 * tz * kz), 'bm-lab'); g += cell(b.k, r, 'c' + (j % 4), b.v); if (!b.q) grips += grip(b.k, r); });
        if (s.m.tot != null && L.R.b0 && L.R.b1) {
          // the two bars together: a brace on the right and the total ("?" until its step, then blue)
          const x0 = L.extra.AW + L.extra.lw + 26, y0 = L.R.b0[1], y1 = L.R.b1[1] + L.R.b1[3], ym = (y0 + y1) / 2, sh = !!s.rev.t, tt = sh ? txt(s, s.m.tot) : '?', cx = x0 + 128;
          g += `<path class="bm-br" d="M${x0} ${y0} q16 0 16 16 V${ym - 16} q0 16 16 16 q-16 0 -16 16 V${y1 - 16} q0 16 -16 16"/>`;
          g += `<g data-p="t">` + (sh ? W1.textSVG(cx, ym, tt, W1.fitSize(tt, 180, 40 * tz * kz), s.dmA === 't' ? 'atxt' : 'bm-lab') : `<rect class="qbox" x="${cx - 44}" y="${ym - 28}" width="88" height="56" rx="10"/>` + W1.textSVG(cx, ym, '?', 36 * tz, 'qtxt')) + '</g>';
        }
        if (L.R.d && !s.noGap && !anyOff) {
          const r = L.R.d, d = L.it.find(x => x.k === 'd'), hid = this.hidden(ctx, 'd'), t = hid ? '?' : txt(s, d.v), lg = L.extra.long;
          g += `<line class="bm-dash" x1="${lg[0] + lg[2]}" x2="${lg[0] + lg[2]}" y1="16" y2="${L.H - 12}"/>`;
          g += `<g data-p="d"><rect class="bm-gap${hid ? ' q' : ''}${sel.k === 'd' ? ' hi' : ''}" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"${s.col.d ? ` style="fill:${s.col.d};fill-opacity:.5${DMS[s.col.d] ? ';stroke:' + DMS[s.col.d] : ''}"` : ''}/>` + W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2 + 2, t, hid ? 40 * tz * kz : W1.fitSize(t, r[2], 34 * tz * kz), hid ? 'qtxt' : ctx.mode === 'show' && !d.q ? 'bm-lab' : 'atxt') + '</g>';
        }
      } else {
        const t = L.it.find(x => x.k === 't'), gi = L.it.find(x => x.k === 'g'), e = L.it.find(x => x.k === 'e');
        g += cell('t', L.R.t, 'w', t.v);
        Object.keys(L.R).filter(k => /^e\d+$/.test(k)).forEach(k => { g += cell(k, L.R[k], 'c0', e.v, L.R[k][2] >= 30); });
        if (L.R.rest) { const r = L.R.rest; g += `<g data-p="g"><rect class="bm-p q" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"/>` + W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2, '. . .', 36 * kz, 'qtxt') + '</g>'; }
        // the brace under the equal parts, and "n groups"
        const by = L.extra.by, bq = by + 20, ty = by + 64;
        g += `<path class="bm-br" d="M${X} ${by} v12 Q${X} ${bq} ${X + 10} ${bq} H${X + BW / 2 - 12} Q${X + BW / 2} ${bq} ${X + BW / 2} ${by + 32} Q${X + BW / 2} ${bq} ${X + BW / 2 + 12} ${bq} H${X + BW - 10} Q${X + BW} ${bq} ${X + BW} ${by + 12} v-12"/>`;
        const hid = this.hidden(ctx, 'g'), n = num(gi.v), wd = s.mode === 'share' ? (n === 1 ? 'share' : 'shares') : (n === 1 ? 'group' : 'groups');
        g += `<g data-p="g">` + (hid ? `<rect class="qbox" x="${W / 2 - 140}" y="${ty - 22}" width="80" height="44" rx="10"/>` + W1.textSVG(W / 2 - 100, ty, '?', 32 * tz, 'qtxt') : W1.textSVG(W / 2 - 100, ty, txt(s, gi.v), 32 * tz, s.dmA === 'g' ? 'atxt' : 'bm-lab')) +
          `<text x="${W / 2 - 50 + 8 * (tz - 1)}" y="${ty + 1}" font-size="${30 * tz}" dominant-baseline="middle" class="t-muted" pointer-events="none">${wd}</text></g>`;
      }
      g += grips;      // the resize handles on top (the compare gap starts where a bar ends)
      const uw = W1.unitWord(s.unit) && !L.it.some(x => typeof x.v === 'string' && /[a-z]/i.test(x.v)) ? W1.unitWord(s.unit) : ''; if (uw) g += `<text x="${W / 2}" y="${L.H - 22}" font-size="${30 * tz}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${esc(uw)}</text>`;
      // the player's own .atxt rule (36px) would win over the drawing's size: keep each answer number at its size
      g = g.replace(/font-size="([\d.]+)"([^>]*?)class="atxt"/g, (m, f, mid) => `font-size="${f}"${mid}class="atxt" style="font-size:${f}px"`);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${L.H}" xmlns="${NS}" role="img" aria-label="Bar model">${g}</svg>`;
      ctx.minFs = 32 * tz; size(ctx, W, L.H);
    },
    parts: '[data-p]',
    partLabel: (ctx, el) => { const k = el.dataset.p, x = item(ctx.s, k.replace(/^e\d+$/, 'e')); return x ? x.label : 'Part'; },
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-p]'); return c ? c.dataset.p : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // split part i of the part-whole bar into k equal parts (the values become value / k)
    split(s, i, k) {
      const it = solve(s).find(x => x.k === 'p' + i), v = num(it.v); if (!fin(v)) return false;
      const each = Math.round(v / k * 1000) / 1000, ps = s.m.parts.slice();
      ps.splice(i, 1, ...new Array(k).fill(each)); s.m.parts = ps;
      const c = s.col['p' + i]; const col = {}; Object.keys(s.col).forEach(id => { const m = id.match(/^p(\d+)$/); if (!m) { col[id] = s.col[id]; return; } const j = +m[1]; if (j < i) col[id] = s.col[id]; else if (j > i) col['p' + (j + k - 1)] = s.col[id]; });
      if (c) for (let j = 0; j < k; j++) col['p' + (i + j)] = c; s.col = col;
      if (Array.isArray(s.m.labels)) s.m.labels.splice(i, 1, ...new Array(k).fill(s.m.labels[i]));
    },
    // a tap acts at once (no pop-up): a "?" shows; a part is picked (its − / + and Hide under the picture)
    tap(ctx, el) {
      TK.closePops();
      const p = el.closest && el.closest('[data-p]'); if (!p) return;
      const k = p.dataset.p, kk = /^e\d+$/.test(k) ? 'e' : k;
      if (this.hidden(ctx, kk)) return ctx.act(() => { ctx.s.rev[kk] = true; ctx.sel = { k }; });
      ctx.sel = { k }; ctx.draw();
    },
    isQ(ctx, k) { const x = item(ctx.s, k); return !!x && x.q; },
    mount(ctx) {
      const { v } = ctx;
      // drag a part's right end: its value in whole numbers (the units per pixel come from the drawing)
      let g = null;
      v.box.addEventListener('pointerdown', e => {
        const h = e.target.closest && e.target.closest('[data-end]'); if (!h || e.button) return;
        e.stopPropagation(); const k = h.dataset.end, L = layout(ctx.s), r = L.R[k], x = item(ctx.s, k), n = num(x.v); if (!fin(n) || n <= 0) return;
        g = { k, r, n, per: r[2] / n, p0: TK.util.svgPt(ctx.svg(), e)[0], moved: false }; v.box.setPointerCapture(e.pointerId); h.classList.add('on');
      }, true);
      v.box.addEventListener('pointermove', e => {
        if (!g) return; e.stopPropagation(); const dx = TK.util.svgPt(ctx.svg(), e)[0] - g.p0;
        const n = Math.max(1, Math.round((g.r[2] + dx) / g.per)); if (n === g.cur) return;
        if (!g.moved) { TK.closePops(); ctx.save(); g.moved = true; }
        g.cur = n; this.resize(ctx.s, g.k, n); ctx.draw(); ctx.toast(`${item(ctx.s, g.k).label}: ${txt(ctx.s, n)}`);
      }, true);
      const end = e => { if (!g) return; e.stopPropagation(); const G0 = g; g = null; if (!G0.moved && e.type === 'pointerup') { const el = v.box.querySelector(`[data-p="${G0.k}"]`); if (el) this.tap(ctx, el, TK.util.pt(e)); } else ctx.draw(); };
      v.box.addEventListener('pointerup', end, true); v.box.addEventListener('pointercancel', end, true);
      W1.gestures(ctx, { noRing: () => true });
    },
    resize(s, k, n) {
      const x = item(s, k); x.set(n);
      if (s.mode === 'partwhole') { const it = solve(s); if (!it.slice(1).some(p => p.q) && !isQ(s.m.whole) && fin(num(s.m.whole))) s.m.whole = sum(it.slice(1).map(p => num(p.v))); }
      if (s.mode === 'compare' && s.m.diff != null && !isQ(s.m.diff) && s.m.bars.length >= 2) { const a = num(item(s, 'b0').v), b = num(item(s, 'b1').v); if (fin(a) && fin(b)) s.m.diff = Math.abs(a - b); }
    },
    pC(ctx, k) { const L = layout(ctx.s), r = L.R[k] || L.R.w || L.R.t || L.R.b0; return P2S(ctx, r[0] + r[2] / 2, r[1] + r[3] / 2); },
    endC(ctx) { const L = layout(ctx.s), k = Object.keys(L.R).find(k => /^(p|b)\d/.test(k) && !item(ctx.s, k).q); if (!k) return null; const r = L.R[k]; return [P2S(ctx, r[0] + r[2], r[1] + r[3] / 2), P2S(ctx, r[0] + r[2] + 60, r[1] + r[3] / 2), P2S(ctx, r[0] + r[2] + 110, r[1] + r[3] / 2)]; },
    help: [
      { demo: 'tap', say: 'Tap a part of the bar, then change it with − and +.', show: ctx => ({ tap: true, pts: [def.pC(ctx, ctx.s.mode === 'compare' ? 'b0' : ctx.s.mode === 'partwhole' ? 'p0' : 'e0')] }) },
      { demo: 'drag', say: 'Drag the right end of a part to make it bigger or smaller.', show: ctx => ({ pts: def.endC(ctx) || [def.pC(ctx, 'w'), def.pC(ctx, 't')] }) },
      { demo: 'split', say: 'Tap a part, then Split this part (in the gear).', show: ctx => ({ tap: true, pts: [def.pC(ctx, ctx.s.mode === 'partwhole' ? 'p0' : 'w')] }) },
      { demo: 'tap', say: 'The gear changes the Model: compare two bars or make equal groups.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap a ? to see the value.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Cover the answer: keep the "?" and ask what the bar shows before revealing it (👁 shows every value).',
      'Drag a part\'s end to explore: the whole changes with it, or the "?" part takes up the rest.',
      'Split a part into equal parts to move from addition to multiplication (3 parts of 4).',
      'Compare bars line up at the left; the dashed box is the difference.'],
    coach: [
      { at: ctx => { const L = layout(ctx.s), k = Object.keys(L.R).find(k => k !== 'w' && k !== 't') || 'w', r = L.R[k]; return R2S(ctx, r[0], r[1], r[2], r[3]); }, say: 'Tap a part, then use − and + under the bar.', side: 'below' },
      { at: ctx => { const L = layout(ctx.s), k = Object.keys(L.R).find(k => /^(p|b)\d/.test(k) && !item(ctx.s, k).q); if (!k) return null; const r = L.R[k]; return R2S(ctx, r[0] + r[2] - 20, r[1], 40, r[3]); }, say: 'Drag the end of a part to change its size.', side: 'below' },
      HELPBTN],
    solve, layout,
  };
  TK.define(def);
})();
