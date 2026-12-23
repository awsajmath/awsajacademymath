/* Kit tool: tally chart. Key and set-up keys as before: { k: 'tally', cats: [...], counts: [...] (or vals), n (one row of n marks),
   label (that row's name), head (the first column's heading), hide: true (the counts are ? until shown; or a list of rows),
   table: true }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a row's marks = add a mark (the tally move itself) and pick
   the row; drag a mark off its row = take one away; tap a row's name = pick the row; tap a ? count = show it (tap it again =
   hide it). Under the picture: the picked row's marks − / + (hold to go faster); the Total (a ? to show) when there are 2
   or more rows. Behind the gear: Tally marks | Numbers, Hide every count / Show every count, Take away every mark. Show
   steps: count each hidden row in 5s, then add the rows for the total. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const RH = 100, TOP = 62, CW = 130, MAX = 60;
  const fullW = n => Math.floor(n / 5) * 96 + (n % 5) * 18;
  // the columns as wide as the names and the longest row of marks need (room for a few more marks): no wide empty margin
  function geo(s) {
    const I = (window.AwsajTools2 || {}).ICON || {}, nw = c => (I[String(c).toLowerCase()] ? 104 : 40) + String(c).length * 17;
    const NW = Math.max(170, Math.min(260, Math.max(...s.cats.map(nw), (s.head || '').length * 14 + 30)));
    const AW = Math.max(330, Math.min(560, fullW(Math.max(...s.cnt, 0)) + 110));
    return { NW, AW, W: 8 + NW + AW + CW + 8 };
  }
  const fives = n => { const a = []; for (let k = 5; k <= n; k += 5) a.push(k); if (n % 5 || !n) a.push(n); return a.join(', '); };
  const tot = s => s.cnt.reduce((a, b) => a + b, 0);
/*DM*/
  /* ---------------- Show me (Tim, 22 Dec): the questions about the chart, worked by AwsajDataQ (tk/barchart.js): count a row in
     5s then 1s, how many more, in all, the most / the least, draw the marks. Each row's marks are ringed and counted in turn. */
  const SM = window.AwsajSM, dq = () => window.AwsajDataQ, DW = 620;
  function planOf(s, I) {
    const DQ = dq(); if (!DQ || !I) return null; const { a, o, y } = SM, E = TK.EQ, Q = I.low, n = s.cnt[0], one = s.cats.length === 1, id = '0_0', nums = I.ans, okN = v => nums.includes(v) || !I.exact && TK.numsIn(I.how.join(' ; ').replace(/(\d)\.(\d)/g, '$1. $2')).includes(v), hd = t => `<span class="eq-op">${TK.util.esc(t)}</span><span class="eq-op">=</span>`;
    // one row of marks: count them, or draw them
    if (one && n > 0 && !/true|false|is \w+ right|circle/.test(Q)) { const g5 = Math.floor(n / 5), r1 = n % 5, dr = Q.match(/draw (?:tally marks for |the tally marks for )?.*?(\d+)/);
      if (dr && +dr[1] === n && /tally/.test(Q)) return { kind: 'draw', eq: d => `${hd('Marks for ' + n)}${E.a(n, d)}`, L: [{ say: `We need ${y(n)} marks. 1 gate is 5.`, D: { set: { [id]: 0 } } }, g5 && { say: `Draw ${o(g5 + (g5 > 1 ? ' gates' : ' gate'))}: ${DQ.five(g5 * 5)}.`, D: { set: { [id]: g5 * 5 }, runs: [id], col: { [id]: 'o' } } }, { say: `${r1 ? `Draw ${r1} more. ` : ''}That is ${a(n)}.` + SM.end(`${g5 ? `${g5} × 5 ${r1 ? `+ ${r1} ` : ''}= ${n}.` : 'Each mark is 1.'}`, `<b>${n}</b> marks in all.`), D: { set: { [id]: n }, runs: [id], col: { [id]: 'o' }, lab: { [id]: 1 } } }].filter(Boolean) };
      if (/count|how many|tally marks/.test(Q) && okN(n)) return { kind: 'count', eq: d => `${hd(/^tally$/i.test(s.cats[0]) ? 'Total' : s.cats[0])}${E.a(n, d)}`, L: [{ say: g5 ? 'Look for the gates. 1 gate is 5 marks.' : 'Each mark is 1.', D: {} }, { say: `${g5 ? `Count the gates in 5s${r1 ? ', then the single marks in 1s' : ''}` : 'Count the marks'}: ${o(DQ.five(n))}.`, D: { runs: [id], col: { [id]: 'o' } } }, { say: `There are ${a(n)}.` + SM.end(`${g5 ? `${g5} × 5 ${r1 ? `+ ${r1} ` : ''}= ${n}.` : 'Each mark is 1.'}`, `There are <b>${n}</b>.`), D: { runs: [id], col: { [id]: 'o' }, lab: { [id]: 1 } } }] };
      if (!/find|how many|draw|complete/.test(Q) && !(/^count the tally marks\.?$/.test(Q.trim()) && TK.numsIn(I.tp || '').includes(n))) return null; }
    // marks to draw on an empty chart; the gate is 5; a count with no answer written on the slide
    { const m = Q.match(/show (\d+) with tally marks/), k = m && +m[1], mk = (v, S) => ({ set: { [id]: v }, col: { [id]: 'o' }, runs: v ? [id] : [], ...S }); if (one && k > 4 && k < 30) { const g5 = Math.floor(k / 5), r1 = k % 5; return { kind: 'draw', eq: d => `${hd('Marks for ' + k)}${E.a(`${g5} gate${g5 > 1 ? 's' : ''}${r1 ? ` and ${r1}` : ''}`, d)}`, L: [{ say: `We need ${y(k)} marks. 1 gate is 5.`, D: mk(0) }, { say: `Draw ${o(g5 + (g5 > 1 ? ' gates' : ' gate'))}: ${DQ.five(g5 * 5)}.`, D: mk(g5 * 5) }, { say: `${r1 ? `Draw ${r1} more: ${Array.from({ length: r1 }, (_, i) => g5 * 5 + i + 1).join(', ')}. ` : ''}That is ${a(k)}.` + SM.end(`${g5} × 5 ${r1 ? `+ ${r1} ` : ''}= ${k}.`, `${g5} gate${g5 > 1 ? 's' : ''}${r1 ? ` and <b>${r1} more</b>` : ''}.`), D: mk(k, { lab: { [id]: 1 } }) }] }; }
      if (one && n === 6 && /1 gate and 1 more mark is 5/.test(Q) && /^no\b/i.test(I.answer)) return { kind: 'claim', eq: d => `${E.g(5)}${E.op('+')}${E.g(1)}<span class="eq-op">=</span>${E.a(6, d)}`, L: [{ say: `1 gate is ${o('5 marks')}. Count them.`, D: mk(5) }, { say: `1 more mark: ${o(5)} + 1 = ${a(6)}.`, D: mk(6) }, { say: `It is ${a(6)}, not 5. ${I.claim ? I.claim.who + ' is not right. ' : ''}${a('No')}.` + SM.end('The gate is already 5.', '5 and 1 more is <b>6</b>.'), D: mk(6, { lab: { [id]: 1 }, foot: { t: '5 + 1 = 6', c: 'a' } }) }] };
      if (one && n > 0 && (/^(?:.*★ ?)?count the tally marks\.?$/.test(Q.trim()) && !I.exact || /circle all the 50 dh coins/.test(Q) && okN(n))) { const co = /coins/.test(Q); return { kind: 'count', eq: d => `${hd(co ? s.cats[0] : 'Total')}${E.a(n, d)}`, L: [{ say: co ? `Make 1 mark for each ${o(s.cats[0])} coin you circle.` : 'Look for the gates. 1 gate is 5 marks.', D: co ? mk(0) : {} }, { say: `${co ? 'Count' : 'Count in 5s, then in 1s'}: ${o(DQ.five(n))}.`, D: mk(n) }, { say: `There are ${a(n)}.` + SM.end(n < 5 ? 'Each mark is 1.' : `${Math.floor(n / 5)} × 5 + ${n % 5} = ${n}.`, `There are <b>${n}</b>${co ? ' coins' : ''}.`), D: mk(n, { lab: { [id]: 1 } }) }] }; } }
    return DQ.plan({ cats: s.cats, A: s.cnt, B: null, series: [], view: 'tally', key: 1, step: 0 }, I);
  }
  function drawDm(ctx, D) {
    const DQ = dq(), { PAL, txt, box, nf } = DQ, s = ctx.s, n = s.cats.length, V = i => { const id = '0_' + i; return D.set && D.set[id] != null ? D.set[id] : s.cnt[i]; }, ft = D.foot ? 60 : 0, solo = n === 1 && /^tally$/i.test(s.cats[0]), nx = solo ? 14 : Math.min(200, Math.max(...s.cats.map(c => c.length)) * 15 + 22), rh = Math.min(n === 1 ? 170 : 100, (316 - ft) / n), mx = Math.max(6, ...s.cnt, ...s.cats.map((_, i) => V(i))), gw = m => Math.floor(m / 5) * 5.6 + m % 5, u = Math.min(n === 1 ? 34 : 24, rh * 0.32, (DW - nx - 92) / gw(mx)), H = n * rh + 10 + ft;
    const xo = (i, k) => nx + 12 + (Math.floor((k - 1) / 5) * 5.6 + (k - 1) % 5) * u;      // the k-th mark of a row
    let g = '';
    s.cats.forEach((c, i) => { const id = '0_' + i, y = 4 + i * rh, hot = (D.runs || []).includes(id), v = V(i), cc = D.col && D.col[id], P = PAL[cc || 'n'], hh = rh * (hot ? 0.56 : 0.6), y1 = y + rh - 8, y0 = y1 - hh, sw = Math.max(4, u * 0.2);
      if (cc) g += `<rect data-rowbg="${id}" x="2" y="${(y + 1).toFixed(1)}" width="${DW - 4}" height="${(rh - 2).toFixed(1)}" rx="8" fill="${P[2]}"/>`;
      g += `<line x1="0" y1="${(y + rh).toFixed(1)}" x2="${DW}" y2="${(y + rh).toFixed(1)}" stroke="#cfd6df" stroke-width="2"/>`; if (!solo) g += txt(nx - 10, y + rh / 2, c, Math.min(26, (nx - 14) / (c.length * 0.56)), '', 'end');
      for (let k = 1; k <= v; k++) { const x = xo(i, k), gate = k % 5 === 0, a = xo(i, k - 4), last = Math.floor(v / 5) * 5; g += gate ? `<line data-mk="${id}" data-k="${k}" x1="${(a - u * 0.35).toFixed(1)}" y1="${(y1 - hh * 0.12).toFixed(1)}" x2="${(a + u * 3.35).toFixed(1)}" y2="${(y0 + hh * 0.12).toFixed(1)}" stroke="${cc ? P[1] : '#1d2733'}" stroke-width="${sw}" stroke-linecap="round"/>` : `<line data-mk="${id}" data-k="${k}" x1="${x.toFixed(1)}" y1="${y0.toFixed(1)}" x2="${x.toFixed(1)}" y2="${y1.toFixed(1)}" stroke="${cc ? P[1] : '#1d2733'}" stroke-width="${sw}" stroke-linecap="round"/>`;
        if (hot && (gate || k > last)) { const t = String(k), few = k > last && v - last > 1 && k > 9; g += txt(gate ? a + u * 1.5 : x, y0 - 12, t, few ? Math.min(22, u * 0.78) : Math.min(26, rh * 0.32), '', 'middle', `data-run="${id}"`); } }
      if (D.lab && D.lab[id]) g += box(DW - 42, y + rh / 2, 72, Math.min(48, rh - 8), nf(v), 28, cc || 'n', `data-lab="${id}"`);
      if (D.ring && D.ring.includes(id)) g += `<rect data-ring="${id}" x="3" y="${(y + 2).toFixed(1)}" width="${DW - 6}" height="${(rh - 4).toFixed(1)}" rx="10" fill="none" stroke="#1857b8" stroke-width="5"/>`;
      if (D.gap && D.gap[0] === id) { const b = V(+D.gap[1].slice(2)); if (v > b && (b % 5 === 0 || Math.floor(v / 5) === Math.floor(b / 5))) { const x0 = xo(i, b + 1) - u * 0.45 - (Math.floor(b / 5) * 5 !== b && Math.floor(v / 5) * 5 > b ? 0 : 0), x2 = Math.max(xo(i, v) + (v % 5 ? u * 0.45 : -u * 0.6), x0 + u); g += `<rect data-gap="1" x="${x0.toFixed(1)}" y="${(y0 - 3).toFixed(1)}" width="${(x2 - x0).toFixed(1)}" height="${(hh + 8).toFixed(1)}" rx="8" fill="none" stroke="#1857b8" stroke-width="5"/>`; } } });
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${(H).toFixed(1)}" xmlns="${NS}" role="img" aria-label="Tally chart">${g + DQ.foot(D, DW, H)}</svg>`; size(ctx, DW, H);
  }
  // a step's moves: new marks are drawn one by one, a row is counted (its numbers come in one at a time), then the total
  function moveDm(D, P0) {
    return (q, svg) => { const P = P0 || {}, all = k => [...svg.querySelectorAll(`[data-${k}]`)], by = (k, id) => svg.querySelector(`[data-${k}="${id}"]`), pv = id => P.set && P.set[id] != null ? P.set[id] : null;
      if (D.set && P0) Object.keys(D.set).forEach(id => { if (pv(id) !== D.set[id]) { const L = all('mk').filter(e => e.dataset.mk === id && +e.dataset.k > (pv(id) || 0)); if (L.length) q.draw(L, { gap: Math.min(300, 2600 / L.length), ms: 320 }); } }); else if (!P0) { const L = all('mk'); q.draw(L, { gap: Math.min(90, 1500 / Math.max(1, L.length)), ms: 300 }); }
      const bg = Object.keys(D.col || {}).filter(id => !(P.col && P.col[id])).map(id => by('rowbg', id)).filter(Boolean); if (bg.length) q.fade(bg, { ms: 400 });
      (D.runs || []).filter(id => !(P.runs || []).includes(id) || pv(id) !== null).forEach(id => { const L = all('run').filter(e => e.dataset.run === id); if (L.length) q.appear(L, { gap: Math.min(600, 3400 / L.length) }); });
      const lb = Object.keys(D.lab || {}).filter(id => !(P.lab && P.lab[id])).map(id => by('lab', id)).filter(Boolean); if (lb.length) q.appear(lb, { gap: 250 });
      if (D.gap && !P.gap && by('gap', 1)) q.draw(by('gap', 1), { ms: 900 });
      const rg = (D.ring || []).filter(id => !(P.ring || []).includes(id)).map(id => by('ring', id)).filter(Boolean); if (rg.length) q.draw(rg, { ms: 800 });
      if (D.foot && !(P.foot && P.foot.t === D.foot.t)) q.fade(by('foot', 1), { ms: 500 });
      return q; };
  }
/*DM*/
  const def = {
    key: 'tally', title: 'Tally chart', icon: '𝍸', place: 'tab', kit: 'Table', headH: 0, winId: 'p-tally',
    winW: (ctx, AWd) => Math.min(AWd * 0.7, 820),
    init(cfg) {
      let cats, cnt;
      if (cfg.n != null && cfg.cats == null) { cats = [String(cfg.label || 'Tally')]; cnt = [clamp(int(cfg.n, 0), 0, MAX)]; }
      else { cats = W4.list(cfg.cats || ['Red', 'Blue', 'Green']).slice(0, 8).map(String); const c = W4.list(cfg.counts != null ? cfg.counts : cfg.vals); cnt = cats.map((_, i) => clamp(int(c[i], 0), 0, MAX)); }
      const hs = Array.isArray(cfg.hide) ? cfg.hide.map(Number) : null, hide = cfg.hide === true, rev = {};
      cats.forEach((_, i) => { if (!hide && !(hs && hs.includes(i))) rev['n' + i] = true; });
      return { cats, cnt, hide: hide || !!(hs && hs.length), table: !!cfg.table, last: cats.length === 1 ? 0 : null, head: cfg.head ? String(cfg.head) : '', rev };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.cnt)) s.cnt = s.cats.map(() => 0); },
    // the counts are on the picture (the Total column): the only reading is the Total of 2 or more rows (a ? to show)
    read(ctx) { const s = ctx.s; return s.cats.length > 1 ? [{ k: 'tot', label: 'Total', val: String(tot(s)), big: true }] : []; },
    row(ctx) { const s = ctx.s, r = ctx.sel && ctx.sel.row; return r != null && r < s.cats.length ? r : s.last != null && s.last < s.cats.length ? s.last : 0; },
    controls(ctx) {
      const s = ctx.s, i = this.row(ctx), on = ctx.shown('n' + i), keep = () => { ctx.sel = { row: i }; };
      const allOn = s.cats.every((_, j) => ctx.shown('n' + j));
      return [
        { t: 'step', k: 'n', label: s.cats.length > 1 ? s.cats[i] : 'Marks', html: on ? String(s.cnt[i]) : '?', val: s.cnt[i], min: 0, max: MAX,
          inc: () => { keep(); return this.add(ctx, i, 1); }, dec: () => { keep(); return this.add(ctx, i, -1); } },
        { t: 'seg', k: 'tb', label: 'Show', val: s.table ? 1 : 0, opt: true, opts: [[0, 'Tally marks'], [1, 'Numbers']], pick: v => { s.table = !!+v; } },
        { t: 'btn', k: 'hide', label: allOn ? 'Hide every count' : 'Show every count', ic: allOn ? 'eyeoff' : 'eye', opt: true,
          run: () => { s.cats.forEach((_, j) => { s.rev['n' + j] = !allOn; }); if (allOn) { s.all = false; s.hide = true; } } },
        { t: 'btn', k: 'clear', label: 'Take away every mark', ic: 'trash', opt: true, dis: !tot(s), why: 'There are no marks', run: () => { s.cnt = s.cnt.map(() => 0); if (s.cats.length > 1) s.rev.tot = false; } },
      ];
    },
    // what the model shows (tools_touch_test): the heading, the row names, the counts on show, the total on show
    shows(ctx) {
      const s = ctx.s, out = []; if (s.head) out.push(s.head);
      s.cats.forEach((c, i) => { out.push(c); if (ctx.shown('n' + i)) out.push(String(s.cnt[i])); });
      if (s.cats.length > 1 && ctx.shown('tot')) out.push(String(tot(s)));
      return out;
    },
    // a count that is the problem's answer (not a number it gives) becomes a "?" (the marks stay to be counted)
    hideAnswer(cfg, A) {
      if (cfg.n != null && cfg.cats == null) { if (A.hit(num(cfg.n))) cfg.hide = true; return cfg; }
      if (cfg.hide === true) return cfg;
      const rows = []; W4.list(cfg.counts != null ? cfg.counts : cfg.vals).forEach((v, i) => { if (A.hit(num(v))) rows.push(i); });
      if (rows.length) cfg.hide = [...new Set((Array.isArray(cfg.hide) ? cfg.hide : []).concat(rows))];
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one row a step, its marks lit, counted in 5s, with the running total; the last row gives the total
    steps(ctx) {
      const s = ctx.s, out = [], n = s.cats.length, g = Math.max(1, Math.ceil(n / 9)), multi = n > 1;
      let run = 0;
      for (let j = 0; j < n; j += g) {
        const rs = Array.from({ length: Math.min(g, n - j) }, (_, k) => j + k), add = rs.reduce((t, i) => t + s.cnt[i], 0), was = run; run += add;
        const last = j + g >= n;
        out.push({ say: rs.map(i => `${s.cats[i]}: count in 5s: ${fives(s.cnt[i])}`).join('. ') + '.' + (multi ? (j ? ` ${was} + ${add} = ${run}.` : ` So far: ${run}.`) : '') + (last && multi ? ` The total is ${tot(s)}.` : ''),
          run: S => { rs.forEach(i => { S.rev['n' + i] = true; }); S.last = rs[rs.length - 1]; if (last && multi) S.rev.tot = true; }, hi: rs.map(i => `[data-add="${i}"] .w4-cell`) });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { cats: s.cats.slice(), cnt: s.cnt.slice(), total: tot(s), table: s.table, hide: s.hide, last: s.last, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    H: s => TOP + s.cats.length * RH + 14,
    marks(n, x, y, c, AW) {
      // gates of 5: 4 strokes and a slanted 5th; the marks shrink to fit the row
      const groups = Math.floor(n / 5), rest = n % 5, full = fullW(n), k = Math.min(1, (AW - 30) / Math.max(1, full)), sp = 18 * k, gw = 96 * k;
      let g = '', xx = x + 16;
      const st = c ? ` style="stroke:${c}"` : '';
      for (let q = 0; q < groups; q++) {
        for (let j = 0; j < 4; j++) g += `<line class="w4-mk" x1="${xx + j * sp}" y1="${y + 18}" x2="${xx + j * sp}" y2="${y + RH - 26}"${st}/>`;
        g += `<line class="w4-gate" x1="${xx - 9 * k}" y1="${y + RH - 32}" x2="${xx + 3 * sp + 9 * k}" y2="${y + 24}"/>`;
        xx += gw;
      }
      for (let j = 0; j < rest; j++) g += `<line class="w4-mk" x1="${xx + j * sp}" y1="${y + 18}" x2="${xx + j * sp}" y2="${y + RH - 26}"${st}/>`;
      return g;
    },
    demo(ctx, P) { if (!SM || !dq()) return null; return dq().demo(ctx, planOf(JSON.parse(ctx.start || JSON.stringify(ctx.s)), dq().info(P)), moveDm); },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, Hh = this.H(s), sel = ctx.sel || {}, I = (window.AwsajTools2 || {}).ICON || {}, { NW, AW, W } = geo(s);
      let g = `<rect class="w4-th" x="8" y="8" width="${W - 16}" height="${TOP - 14}" rx="10"/>` + W4.txt(8 + NW / 2, TOP / 2 + 1, s.head || (s.cats.length > 1 ? 'Kind' : ''), 24) +
        W4.txt(8 + NW + AW / 2, TOP / 2 + 1, s.table ? 'Number' : 'Tally', 24) + W4.txt(W - 8 - CW / 2, TOP / 2 + 1, 'Total', 24);
      s.cats.forEach((c, i) => {
        const y = TOP + i * RH, col = s.col['r' + i], hi = sel.row === i, pic = I[String(c).toLowerCase()];
        g += `<g data-row="${i}"><rect class="w4-row${i % 2 ? ' alt' : ''}${hi || (s.cats.length > 1 && def.row(ctx) === i) ? ' hi' : ''}" x="8" y="${y}" width="${NW}" height="${RH}"/>`;
        if (pic) g += W2.pic(String(c).toLowerCase(), W2.COLN[W2.KIND_COL[String(c).toLowerCase()] || 'red'], 14, y + RH / 2 - 40, 80);
        g += W4.txt(pic ? 102 : 8 + NW / 2, y + RH / 2 + 1, c, W4.fitSize(c, pic ? NW - 104 : NW, 28, 18), 'w4-t', pic ? 'start' : 'middle') + '</g>';
        g += `<g data-add="${i}"><rect class="w4-cell${i % 2 ? ' alt' : ''}" x="${8 + NW}" y="${y}" width="${AW}" height="${RH}"/>`;
        g += s.table ? W4.txt(8 + NW + AW / 2, y + RH / 2 + 1, ctx.shown('n' + i) ? s.cnt[i] : '?', 36) : this.marks(s.cnt[i], 8 + NW, y, col, AW);
        g += '</g>';
        g += `<g data-n="${i}"><rect class="w4-cell${i % 2 ? ' alt' : ''}" x="${W - 8 - CW}" y="${y}" width="${CW}" height="${RH}"/>${W2.qbox(W - 8 - CW / 2, y + RH / 2, CW - 24, RH - 24, 'n' + i, ctx.shown('n' + i), String(s.cnt[i]), 36)}</g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${Hh}" xmlns="${NS}" role="img" aria-label="Tally chart">${g}</svg>`;
      size(ctx, W, Hh);
    },
    add(ctx, i, d) {
      const s = ctx.s, n = s.cnt[i] + d;
      if (n < 0) { ctx.toast('This row has no marks'); return false; }
      if (n > MAX) { ctx.toast(`Up to ${MAX} marks in a row`); return false; }
      s.cnt[i] = n; s.last = i; if (s.cats.length > 1) s.rev.tot = false;
    },
    parts: '[data-row], [data-add], [data-n]',
    partLabel: (ctx, el) => { const i = +(el.dataset.row || el.dataset.add || el.dataset.n); return (ctx.s.cats[i] || 'Row') + (el.dataset.add != null ? ': tally marks' : el.dataset.n != null ? ': total' : ''); },
    part(ctx, el) { const r = el.closest && el.closest('.wyt [data-row], .wyt [data-add], .wyt [data-n]'); return r ? 'r' + (r.dataset.row || r.dataset.add || r.dataset.n) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!(i >= 0 && i < ctx.s.cats.length)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the marks get one more; a name picks its row; a ? count shows (tap it again: it hides)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const a = el.closest && el.closest('[data-add]'), r = el.closest && el.closest('[data-row]'), n = el.closest && el.closest('[data-n]');
      if (a) { const i = +a.dataset.add; return ctx.act(() => { ctx.sel = { row: i }; return this.add(ctx, i, 1); }); }
      if (n) { const i = +n.dataset.n, on = ctx.shown('n' + i); return ctx.act(() => { s.rev['n' + i] = !on; if (on) s.all = false; s.last = i; ctx.sel = { row: i }; }); }
      if (r) { const i = +r.dataset.row; ctx.sel = ctx.sel && ctx.sel.row === i ? null : { row: i }; return ctx.draw(); }
    },
    rowAt(ctx, p) { const { NW, AW } = geo(ctx.s), i = Math.floor((p[1] - TOP) / RH); return p[0] > 8 + NW && p[0] < 8 + NW + AW && i >= 0 && i < ctx.s.cats.length ? i : -1; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const a = el.closest && el.closest('[data-add]'); return a && ctx.s.cnt[+a.dataset.add] ? { i: +a.dataset.add } : null; },
        over: (ref, p) => this.rowAt(ctx, p) === ref.i ? { text: 'Drag off the row to take 1 away' } : { text: 'Take 1 away', go: true },
        drop: (ref, p) => { if (this.rowAt(ctx, p) === ref.i) return ctx.draw(); ctx.act(() => this.add(ctx, ref.i, -1)); },
        noRing: () => true,
      });
    },
    rowC(ctx, i, part) { const { NW, AW, W } = geo(ctx.s), y = TOP + Math.min(i, ctx.s.cats.length - 1) * RH + RH / 2; return P2S(ctx, part === 'add' ? 8 + NW + AW * 0.75 : part === 'n' ? W - 8 - CW / 2 : 8 + NW / 2, y); },
    help: [
      { demo: 'tap', say: 'Tap a row to add a tally mark.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'add')] }) },
      { demo: 'drag', say: 'Drag a mark off the row to take it away.', show: ctx => { const p = def.rowC(ctx, 0, 'add'); return { pts: [p, [p[0], p[1] + 160]] }; } },
      { demo: 'tap', say: 'Tap a name to pick its row, then use − and + under the chart.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'row'), elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Count in 5s. Tap a ? count to check it.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'n')] }) },
    ],
    tips: ['Each gate of 5 is 4 marks and a slanted 5th: count the gates in 5s, then the ones.',
      'Hide the counts (start with hide, or Hide every count in the gear) so students count the marks first; tap ? to check.',
      'Collect class data live: tap a row for every vote.',
      'Numbers (in the gear) switches the marks to a table, to compare the two ways of showing data.'],
    coach: [
      { at: ctx => { const { NW, AW } = geo(ctx.s); return R2S(ctx, 8 + NW, TOP, AW, RH); }, say: 'Tap the row to add a tally mark.', side: 'below' },
      { at: ctx => R2S(ctx, 8, TOP, geo(ctx.s).NW, RH), say: 'Tap a name to pick its row.', side: 'right' },
      HELPBTN],
    fives,
  };
  if (window.AwsajWork) window.AwsajWork.tool(def);   // the set-up field `work` (tk/cube.js)
  TK.define(def);
})();
