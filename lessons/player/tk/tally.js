/* Kit tool: tally chart. Key and set-up keys as before: { k: 'tally', cats: [...], counts: [...] (or vals), n (one row of n marks),
   label (that row's name), head (the first column's heading), hide: true (the counts are ? until shown), table: true }.
   Gestures: tap a row's marks = add a mark (the tally move itself); drag a mark off its row = take one away; tap a row's name
   -> bubble (add, take 1, hide the count, colour); tap a ? count to show it. Header: the total (one row: how many). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 900, RH = 100, TOP = 62, NW = 250, AW = 500, CW = 130, MAX = 60;
  const fives = n => { const a = []; for (let k = 5; k <= n; k += 5) a.push(k); if (n % 5 || !n) a.push(n); return a.join(', '); };
  const tot = s => s.cnt.reduce((a, b) => a + b, 0);
  const def = {
    key: 'tally', title: 'Tally chart', icon: '𝍸', place: 'tab', kit: 'Table', headH: 0, winId: 'p-tally',
    winW: (ctx, AWd) => Math.min(AWd * 0.7, 820),
    init(cfg) {
      let cats, cnt;
      if (cfg.n != null && cfg.cats == null) { cats = [String(cfg.label || 'Tally')]; cnt = [clamp(int(cfg.n, 0), 0, MAX)]; }
      else { cats = W4.list(cfg.cats || ['Red', 'Blue', 'Green']).slice(0, 8).map(String); const c = W4.list(cfg.counts != null ? cfg.counts : cfg.vals); cnt = cats.map((_, i) => clamp(int(c[i], 0), 0, MAX)); }
      const hide = !!cfg.hide, rev = {}; if (!hide) cats.forEach((_, i) => { rev['n' + i] = true; });
      return { cats, cnt, hide, table: !!cfg.table, last: cats.length === 1 ? 0 : null, head: cfg.head ? String(cfg.head) : '', rev };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.cnt)) s.cnt = s.cats.map(() => 0); },
    read(ctx) {
      const s = ctx.s;
      if (s.cats.length === 1) return [{ k: 'n0', label: 'How many?', val: String(s.cnt[0]), big: true }];
      return [{ k: 'tot', label: 'Total', val: String(tot(s)), big: true }];
    },
    edit: { n0: ctx => ({ title: `How many marks? (0 to ${MAX})`, value: '', ok: v => { if (!(v >= 0 && v <= MAX)) return false; ctx.s.cnt[0] = Math.round(v); } }) },
    extras(ctx) { return `<div class="wy-seg" role="group" aria-label="Show">` + [[0, 'Tally marks'], [1, 'Numbers']].map(([t, l]) => `<button type="button" data-tb="${t}" aria-pressed="${!!ctx.s.table === !!t}" title="${l}" aria-label="${l}">${l}</button>`).join('') + '</div>'; },
    headClick(ctx, b) { if (b.dataset.tb != null) ctx.act(() => { const t = b.dataset.tb === '1'; if (ctx.s.table === t) return false; ctx.s.table = t; }); },
    note(ctx) { const s = ctx.s, i = s.last; if (i == null || !s.cats[i]) return ''; return `<span>${esc(s.cats[i])}: count in 5s: <b>${ctx.shown('n' + i) ? esc(fives(s.cnt[i])) : '?'}</b></span>`; },
    summary: ctx => { const s = ctx.s; return { cats: s.cats.slice(), cnt: s.cnt.slice(), total: tot(s), table: s.table, hide: s.hide, last: s.last, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    H: s => TOP + s.cats.length * RH + 14,
    marks(n, x, y, c) {
      // gates of 5: 4 strokes and a slanted 5th; the marks shrink to fit the row
      const groups = Math.floor(n / 5), rest = n % 5, full = groups * 96 + rest * 18, k = Math.min(1, (AW - 30) / Math.max(1, full)), sp = 18 * k, gw = 96 * k;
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
      const { s, v } = ctx, Hh = this.H(s), sel = ctx.sel || {}, I = (window.AwsajTools2 || {}).ICON || {};
      let g = `<rect class="w4-th" x="8" y="8" width="${W - 16}" height="${TOP - 14}" rx="10"/>` + W4.txt(8 + NW / 2, TOP / 2 + 1, s.head || (s.cats.length > 1 ? 'Kind' : ''), 24) +
        W4.txt(8 + NW + AW / 2, TOP / 2 + 1, s.table ? 'Number' : 'Tally', 24) + W4.txt(W - 8 - CW / 2, TOP / 2 + 1, 'Total', 24);
      s.cats.forEach((c, i) => {
        const y = TOP + i * RH, col = s.col['r' + i], hi = sel.row === i, pic = I[String(c).toLowerCase()];
        g += `<g data-row="${i}"><rect class="w4-row${i % 2 ? ' alt' : ''}${hi || s.last === i ? ' hi' : ''}" x="8" y="${y}" width="${NW}" height="${RH}"/>`;
        if (pic) g += W2.pic(String(c).toLowerCase(), W2.COLN[W2.KIND_COL[String(c).toLowerCase()] || 'red'], 14, y + RH / 2 - 40, 80);
        g += W4.txt(pic ? 102 : 8 + NW / 2, y + RH / 2 + 1, c, W4.fitSize(c, pic ? NW - 104 : NW, 28, 18), 'w4-t', pic ? 'start' : 'middle') + '</g>';
        g += `<g data-add="${i}"><rect class="w4-cell${i % 2 ? ' alt' : ''}" x="${8 + NW}" y="${y}" width="${AW}" height="${RH}"/>`;
        g += s.table ? W4.txt(8 + NW + AW / 2, y + RH / 2 + 1, ctx.shown('n' + i) ? s.cnt[i] : '?', 36) : this.marks(s.cnt[i], 8 + NW, y, col);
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
    rowActs(ctx, i) {
      const s = ctx.s, on = ctx.shown('n' + i); ctx.sel = { row: i };
      return { title: s.cats[i] + (on ? ': ' + s.cnt[i] : ''), acts: [
        { id: 'add', ic: 'plus', label: 'Add a mark', hint: 'Or tap the row', pri: true, dis: s.cnt[i] >= MAX, why: `Up to ${MAX} marks in a row`, run: () => this.add(ctx, i, 1) },
        { id: 'sub', ic: 'minus', label: 'Take 1 away', hint: 'Or drag a mark off the row', dis: !s.cnt[i], why: 'This row has no marks', run: () => this.add(ctx, i, -1) },
        { id: 'hide', ic: on ? 'eyeoff' : 'eye', label: on ? 'Hide the count' : 'Show the count', hint: 'The total box shows ?', run: () => { s.rev['n' + i] = !on; if (on) s.all = false; } },
        W2.colAct(() => s.col['r' + i] || null, c => this.setCol(ctx, 'r' + i, c), 'Colour the marks')] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const a = el.closest && el.closest('[data-add]'), r = el.closest && el.closest('[data-row]'), n = el.closest && el.closest('[data-n]');
      if (a) { const i = +a.dataset.add; return ctx.act(() => this.add(ctx, i, 1)); }       // the tally move: a tap adds a mark
      if (n) { const i = +n.dataset.n; if (!ctx.shown('n' + i)) return ctx.act(() => { s.rev['n' + i] = true; s.last = i; }); ctx.sel = { row: i }; ctx.draw(); return ctx.bubble(at, () => this.rowActs(ctx, i)); }
      if (r) { const i = +r.dataset.row; ctx.sel = { row: i }; ctx.draw(); return ctx.bubble(at, () => this.rowActs(ctx, i)); }
    },
    rowAt(ctx, p) { const i = Math.floor((p[1] - TOP) / RH); return p[0] > 8 + NW && p[0] < 8 + NW + AW && i >= 0 && i < ctx.s.cats.length ? i : -1; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const a = el.closest && el.closest('[data-add]'); return a && ctx.s.cnt[+a.dataset.add] ? { i: +a.dataset.add } : null; },
        over: (ref, p) => this.rowAt(ctx, p) === ref.i ? { text: 'Drag off the row to take 1 away' } : { text: 'Take 1 away', go: true },
        drop: (ref, p) => { if (this.rowAt(ctx, p) === ref.i) return ctx.draw(); ctx.act(() => this.add(ctx, ref.i, -1)); },
        noRing: () => true,
      });
    },
    rowC(ctx, i, part) { const y = TOP + Math.min(i, ctx.s.cats.length - 1) * RH + RH / 2; return P2S(ctx, part === 'add' ? 8 + NW + AW * 0.75 : part === 'n' ? W - 8 - CW / 2 : 8 + NW / 2, y); },
    help: [
      { demo: 'tap', say: 'Tap a row to add a tally mark.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'add')] }) },
      { demo: 'drag', say: 'Drag a mark off the row to take it away.', show: ctx => { const p = def.rowC(ctx, 0, 'add'); return { pts: [p, [p[0], p[1] + 160]] }; } },
      { demo: 'tap', say: 'Tap a name to add, take away, hide the count or colour.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'row')] }) },
      { demo: 'field', say: 'Count in 5s. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Each gate of 5 is 4 marks and a slanted 5th: count the gates in 5s, then the ones.',
      'Hide the counts (start with hide) so students count the marks first; tap ? to check.',
      'Collect class data live: tap a row for every vote.',
      'Numbers switches the marks to a table, to compare the two ways of showing data.'],
    coach: [
      { at: ctx => { const y = TOP; return R2S(ctx, 8 + NW, y, AW, RH); }, say: 'Tap the row to add a tally mark.', side: 'below' },
      { at: ctx => R2S(ctx, 8, TOP, NW, RH), say: 'Tap a name to see what you can do.', side: 'right' },
      HELPBTN],
    fives,
  };
  TK.define(def);
})();
