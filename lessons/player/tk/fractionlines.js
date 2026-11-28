/* Kit tool: fractionlines (Compare fraction lines). Key and set-up keys as before: { k: 'fractionlines', dens: [3, 12] (one line
   each, up to 5), to: 1 (up to 3 wholes), marks: ['2/3', '4/12'] (or { at, show: '?' }), labels: false, align: false }.
   Each mark sits on the line with its own parts (or the first line where it falls on a tick).
   Gestures: drag a mark along its line (it snaps to the ticks); tap a tick -> bubble (line up the others here, hide / show its
   label, put a mark here); tap a line -> colour. Header: each mark's fraction (stacked; ? when it is the question) and the lines. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size, fracHTML, parseNum } = TK.util;
  const W = 920, X0 = 160, X1 = 880, L = X1 - X0, RH = 130;
  const DEN_WORD = ['', 'wholes', 'halves', 'thirds', 'fourths', 'fifths', 'sixths', 'sevenths', 'eighths', 'ninths', 'tenths', 'elevenths', 'twelfths'];
  const SETS = [[2, 4, 8], [3, 6, 12], [2, 3, 6], [2, 4], [3, 6], [4, 8], [3, 12], [5, 10], [2, 5, 10], [4, 6, 12], [2, 3, 4, 6, 12]];
  const fracOf = m => { if (m && typeof m === 'object' && m.at == null && m.num != null) return [Math.round(num(m.num)), Math.round(num(m.den)) || 1]; const t = m && typeof m === 'object' ? (m.at != null ? m.at : m.v) : m, s = String(t == null ? '' : t).trim(), x = s.match(/^(\d+)\s*\/\s*(\d+)$/); if (x) return [+x[1], +x[2]]; const y = s.match(/^(\d+)\s+(\d+)\s*\/\s*(\d+)$/); if (y) return [+y[1] * +y[3] + +y[2], +y[3]]; const v = parseNum(s); return Number.isFinite(v) ? [v, 1] : null; };
  const px = (s, v) => X0 + v / s.to * L;
  const val = (s, m) => m.k / s.dens[m.li];
  const def = {
    key: 'fractionlines', title: 'Compare fraction lines', icon: '📏', place: 'band', kit: 'Line', headH: 0, winId: 'p-fractionlines',
    winW: (ctx, AW) => Math.min(AW * 0.62, 940),
    init(cfg) {
      let dens = (Array.isArray(cfg.dens) ? cfg.dens : typeof cfg.dens === 'string' ? cfg.dens.split(/[\s,]+/) : [2, 4, 8]).map(x => clamp(Math.round(num(x)) || 2, 1, 24)).slice(0, 5);
      if (!dens.length) dens = [2];
      const to = clamp(Math.round(num(cfg.to)) || 1, 1, 3), rev = {};
      const marks = (Array.isArray(cfg.marks) ? cfg.marks : cfg.marks != null ? [cfg.marks] : []).map((m, i) => {
        const fr = fracOf(m); if (!fr || !fr[1]) return null; const v = fr[0] / fr[1]; if (v < 0 || v > to) return null;
        let li = dens.indexOf(fr[1]); if (li < 0) li = dens.findIndex(d => Math.abs(v * d - Math.round(v * d)) < 1e-9); if (li < 0) li = 0;
        if (!(m && typeof m === 'object' && String(m.show).trim() === '?')) rev['m' + i] = true;
        return { li, k: Math.round(v * dens[li]) };
      }).filter(Boolean);
      return { dens, to, marks, labels: cfg.labels !== false, align: cfg.align !== false, guide: null, hid: [], rev };
    },
    read(ctx) { const s = ctx.s; return s.marks.map((m, i) => ({ k: 'm' + i, label: 'Mark ' + String.fromCharCode(65 + i), val: m.k + ' over ' + s.dens[m.li], html: fracHTML(m.k, s.dens[m.li]) })); },
    settings: { dens: ctx => ({ title: 'The lines (parts in a whole)', value: ctx.s.dens.join(', '), choice: SETS.map(a => [a.join(', '), a.join(', ')]), ok: v => { const s = ctx.s, d = String(v).split(/,\s*/).map(Number); s.marks = s.marks.map(m => { const x = val(s, m), li = Math.max(0, d.findIndex(q => Math.abs(x * q - Math.round(x * q)) < 1e-9)); return { li, k: Math.round(x * d[li]) }; }); s.dens = d; s.hid = []; s.col = {}; } }) },
    extras: ctx => `<span class="wy-set small">Lines <button type="button" data-f="dens" aria-label="The lines">${ctx.s.dens.join(', ')}</button></span>` + W3.seg('Labels', [['on', 'Labels']], ctx.s.labels ? 'on' : '', 'data-lab'),
    headClick(ctx, b) { if (b.dataset.lab) ctx.act(() => { ctx.s.labels = !ctx.s.labels; }); },
    summary: ctx => { const s = ctx.s; return { dens: s.dens.slice(), to: s.to, marks: s.marks.map(m => m.k + '/' + s.dens[m.li]), values: s.marks.map(m => Math.round(val(s, m) * 1e6) / 1e6), guide: s.guide, hidden: s.hid.slice(), labels: s.labels, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    lineY: (s, li) => 70 + li * RH,
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, H = 70 + s.dens.length * RH - 10;
      let g = '';
      if (s.align) for (let w = 0; w <= s.to; w++) g += `<line class="fl-whole" x1="${px(s, w)}" y1="14" x2="${px(s, w)}" y2="${H - 8}"/>`;
      s.dens.forEach((d, li) => {
        const y = this.lineY(s, li), n = s.to * d, sp = L / n, c = s.col['l' + li], fs = clamp(sp * 0.36, 13, 20), every = sp >= 30 ? 1 : d;
        g += `<text class="w3-mut" x="${X0 - 18}" y="${y - 8}" font-size="20" text-anchor="end" dominant-baseline="middle">${DEN_WORD[d] || d + 'ths'}</text>`;
        g += `<g data-line="${li}">`;
        for (let k = 0; k < n; k++) g += `<rect class="fl-seg${k % 2 ? ' b' : ''}${sel.line === li ? ' hi' : ''}" x="${px(s, k / d)}" y="${y - 18}" width="${sp}" height="18"${c ? ` style="fill:${c}"` : ''}/>`;
        g += '</g>';
        for (let k = 0; k <= n; k++) {
          const x = px(s, k / d), id = li + '_' + k, whole = k % d === 0;
          g += `<g data-tick="${id}"><rect class="w3-hit${sel.tick === id ? ' sel' : ''}" x="${x - Math.max(14, Math.min(28, sp / 2))}" y="${y - 24}" width="${Math.max(28, Math.min(56, sp))}" height="${RH - 50}" rx="8"/><line class="fl-tick" x1="${x}" y1="${y - 24}" x2="${x}" y2="${y + 8}" stroke-width="${whole ? 4 : 2.4}"/>`;
          if (s.labels && k % every === 0) g += s.hid.includes(id) ? `<text class="fl-q" x="${x}" y="${y + 38}" font-size="${fs * 1.3}" text-anchor="middle" dominant-baseline="middle">?</text>` : whole ? `<text class="w3-ink" x="${x}" y="${y + 38}" font-size="${fs * 1.3}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${k / d}</text>` : W3.frac(x, y + 38, k, d, fs);
          g += '</g>';
        }
      });
      if (s.guide != null) g += `<line class="fl-guide" x1="${px(s, s.guide)}" y1="12" x2="${px(s, s.guide)}" y2="${H - 6}"/>`;
      s.marks.forEach((m, i) => {
        const x = px(s, val(s, m)), y = this.lineY(s, m.li) - 22, c = s.col['m' + i];
        g += `<g data-mark="${i}"><circle class="w3-hit" cx="${x}" cy="${y - 14}" r="28"/><path class="fl-mk${sel.mark === i ? ' hi' : ''}" d="M${x} ${y} l-13 -22 h26 z"${c ? ` style="fill:${c}"` : ''}/>` +
          `<text class="fl-ml" x="${x + 18}" y="${y - 22}" font-size="20" dominant-baseline="middle">${String.fromCharCode(65 + i)}</text></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Fraction lines">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-line], [data-mark]',
    partLabel: (ctx, el) => el.dataset.mark != null ? 'Mark ' + String.fromCharCode(65 + +el.dataset.mark) : 'The ' + (DEN_WORD[ctx.s.dens[+el.dataset.line]] || '') + ' line',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-line], .wyt [data-mark]'); return !g ? null : g.dataset.mark != null ? 'm' + g.dataset.mark : 'l' + g.dataset.line; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[lm]\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    others(s, v, li) { return s.dens.map((d, j) => j !== li && Math.abs(v * d - Math.round(v * d)) < 1e-9 ? Math.round(v * d) + ' over ' + d : null).filter(Boolean); },
    tickActs(ctx, id) {
      const s = ctx.s, [li, k] = id.split('_').map(Number), d = s.dens[li], v = k / d, hid = s.hid.includes(id); ctx.sel = { tick: id };
      return { title: k % d ? `${k} over ${d}` : String(k / d), acts: [
        { id: 'line', ic: 'tap', label: 'Line up the others here', hint: 'Which lines have a tick here too?', pri: true, run: () => { s.guide = s.guide === v ? null : v; const o = this.others(s, v, li); if (s.guide != null) ctx.toast(o.length ? 'The same as ' + o.join(' and ') : 'No other line has a tick here'); } },
        { id: 'hide', ic: hid ? 'eye' : 'eyeoff', label: hid ? 'Show its label' : 'Hide its label', hint: hid ? 'See the fraction' : 'It shows ? until shown', run: () => { if (hid) s.hid.splice(s.hid.indexOf(id), 1); else s.hid.push(id); } },
        { id: 'mark', ic: 'plus', label: 'Put a mark here', hint: 'Then drag it along the line', dis: s.marks.length >= 4, why: 'Up to 4 marks', run: () => { s.marks.push({ li, k }); s.rev['m' + (s.marks.length - 1)] = true; } }] };
    },
    markActs(ctx, i) {
      const s = ctx.s, m = s.marks[i], n = s.to * s.dens[m.li]; ctx.sel = { mark: i };
      return { title: 'Mark ' + String.fromCharCode(65 + i), acts: [
        { id: 'right', ic: 'next', label: 'One part right', hint: 'Or drag the mark along the line', pri: true, dis: m.k >= n, why: 'It is at the end', run: () => { m.k++; } },
        { id: 'left', ic: 'minus', label: 'One part left', hint: 'Or drag it back', dis: m.k <= 0, why: 'It is at 0', run: () => { m.k--; } },
        W3.colAct(() => s.col['m' + i] || null, c => this.setCol(ctx, 'm' + i, c), 'Colour this mark')] };
    },
    lineActs(ctx, li) {
      const s = ctx.s; ctx.sel = { line: li };
      return { title: 'The ' + (DEN_WORD[s.dens[li]] || '') + ' line', acts: [
        { id: 'hideall', ic: 'eyeoff', label: 'Hide its labels', hint: 'They show ? until shown', pri: true, run: () => { for (let k = 0; k <= s.to * s.dens[li]; k++) { const id = li + '_' + k; if (k % s.dens[li] && !s.hid.includes(id)) s.hid.push(id); } } },
        W3.colAct(() => s.col['l' + li] || null, c => this.setCol(ctx, 'l' + li, c), 'Colour this line')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = q => el.closest && el.closest(q), mk = c('[data-mark]'), tk = c('[data-tick]'), ln = c('[data-line]');
      if (mk) { const i = +mk.dataset.mark; ctx.sel = { mark: i }; ctx.draw(); return ctx.bubble(at, () => this.markActs(ctx, i)); }
      if (tk) { const id = tk.dataset.tick; ctx.sel = { tick: id }; ctx.draw(); return ctx.bubble(at, () => this.tickActs(ctx, id)); }
      if (ln) { const li = +ln.dataset.line; ctx.sel = { line: li }; ctx.draw(); return ctx.bubble(at, () => this.lineActs(ctx, li)); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const m = el.closest && el.closest('[data-mark]'); return m ? { i: +m.dataset.mark } : null; },
        move: (ref, p) => { const s = ctx.s, m = s.marks[ref.i], d = s.dens[m.li]; m.k = clamp(Math.round((p[0] - X0) / L * s.to * d), 0, s.to * d); ctx.sel = { mark: ref.i }; },
        end: () => { ctx.sel = null; },
      });
    },
    tickC(ctx, li, k) { const s = ctx.s; return P2S(ctx, px(s, k / s.dens[li]), this.lineY(s, li) - 8); },
    markC(ctx, i) { const s = ctx.s, m = s.marks[i]; return P2S(ctx, px(s, val(s, m)), this.lineY(s, m.li) - 36); },
    help: [
      { demo: 'tap', say: 'Tap a tick, then Line up the others here.', show: ctx => ({ tap: true, pts: [def.tickC(ctx, 0, 1)] }) },
      { demo: 'drag', say: 'Drag a mark along its line. It stops on the ticks.', show: ctx => ctx.s.marks.length ? { pts: [def.markC(ctx, 0), P2S(ctx, px(ctx.s, Math.min(ctx.s.to, val(ctx.s, ctx.s.marks[0]) + 0.3)), def.lineY(ctx.s, ctx.s.marks[0].li) - 36)] } : { pts: [def.tickC(ctx, 0, 0), def.tickC(ctx, 0, 1)] } },
      { demo: 'tap', say: 'Tap a line to hide its labels or colour it.', show: ctx => ({ tap: true, pts: [P2S(ctx, X0 + L * 0.3, def.lineY(ctx.s, ctx.s.dens.length - 1) - 9)] }) },
      { demo: 'field', say: 'Tap Lines at the top to pick other lines.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-f="dens"]')] }) },
    ],
    tips: ['Ask "Which fractions land on the same spot?" Line up the others at a tick to find equivalent fractions.',
      'Hide a line\'s labels (tap the line) and ask students to name the ticks.',
      'Compare 2 marks: the one further right is greater.'],
    coach: [{ at: ctx => { const p = def.tickC(ctx, 0, 1); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Tap a tick to line up the others.', side: 'below' }, HELPBTN],
  };
  TK.define(def);
})();
