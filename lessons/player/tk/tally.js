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
    draw(ctx) {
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
  TK.define(def);
})();
