/* Kit tool: dice. Key and set-up keys as before: { k: 'dice', n: 1 | 2, value, values: [a, b], doubles: true, sides: 6 | 9 | 10 | 12,
   numerals: true }. Gestures: drag (flick) a dice = roll it; tap a dice -> bubble (roll it, one more, dots / numbers, colour);
   tap the mat -> bubble (roll all, doubles, add / take a dice). Header: the dice values (2 dice) and the total (? until shown);
   1 dice: how many dots (? until shown). Tap a shown value to set it. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size, grade } = TK.util;
  const W = 840, H = 300, S = 220, GAP = 90, Y = 40;
  const lo = s => s.sides === 10 ? 0 : 1, hi = s => s.sides === 10 ? 9 : s.sides;
  const rnd = s => lo(s) + Math.floor(Math.random() * (hi(s) - lo(s) + 1));
  const x0 = s => (W - (s.n * S + (s.n - 1) * GAP)) / 2;
  const total = s => s.n === 2 ? s.v[0] + s.v[1] : s.v[0];
  const PIPS = () => (W4.T2().PIPS || {});
  const def = {
    key: 'dice', title: 'Dice', icon: '🎲', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-dice',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) {
      const sides = [6, 9, 10, 12].includes(int(cfg.sides, 6)) ? int(cfg.sides, 6) : 6;
      const n = clamp(int(cfg.n, /^(PK|K)/.test(grade()) ? 1 : 2), 1, 2), s = { n, sides, dbl: !!cfg.doubles, numer: !!cfg.numerals, rolls: 0, rev: { d0: n === 2, d1: true } };
      const vs = W4.list(cfg.values).map(x => int(x, NaN));
      s.v = [0, 1].map(i => Number.isFinite(vs[i]) ? vs[i] : i === 0 && cfg.value != null && Number.isFinite(int(cfg.value, NaN)) ? int(cfg.value, 1) : rnd(s)).map(x => clamp(x, lo(s), hi(s)));
      if (s.dbl) { s.n = 2; s.v[1] = s.v[0]; s.rev.d0 = true; }
      return s;
    },
    read(ctx) {
      const s = ctx.s;
      if (s.n === 1) return [{ k: 'd0', label: 'How many dots?', val: String(s.v[0]), big: true }];
      return [{ k: 'd0', label: 'First die', val: String(s.v[0]), small: true }, { k: 'd1', label: 'Second die', val: String(s.v[1]), small: true }, { k: 't', label: 'Total', val: String(total(s)), big: true }];
    },
    edit: {
      d0: ctx => def.valEd(ctx, 0), d1: ctx => def.valEd(ctx, 1),
    },
    valEd(ctx, i) {
      const s = ctx.s, opts = []; for (let v = lo(s); v <= hi(s); v++) opts.push([String(v), String(v)]);
      return { title: `Set the ${s.n === 1 ? 'die' : i ? 'second die' : 'first die'} (${lo(s)} to ${hi(s)})`, value: String(s.v[i]), choice: opts, ok: v => { s.v[i] = +v; if (s.dbl) s.v[1 - i] = +v; } };
    },
    settings: { sides: ctx => ({ title: 'Which dice?', value: String(ctx.s.sides), choice: [['6', '1 to 6'], ['9', '1 to 9'], ['10', '0 to 9'], ['12', '1 to 12']], ok: v => { const s = ctx.s; s.sides = +v; s.v = s.v.map(x => clamp(x, lo(s), hi(s))); s.rev.t = false; if (s.n === 1) s.rev.d0 = false; } }) },
    extras(ctx) {
      const s = ctx.s;
      return `<div class="wy-seg" role="group" aria-label="How many dice">` + [1, 2].map(n => `<button type="button" data-n="${n}" aria-pressed="${s.n === n}" title="${n === 1 ? '1 die' : n + ' dice'}" aria-label="${n === 1 ? '1 die' : n + ' dice'}">${n === 1 ? '1 die' : n + ' dice'}</button>`).join('') + '</div>' +
        `<span class="wy-set small">Sides <button type="button" data-f="sides" aria-label="Sides: ${s.sides}">${s.sides === 10 ? '0-9' : '1-' + s.sides}</button></span>`;
    },
    headClick(ctx, b) { if (b.dataset.n) ctx.act(() => { const n = +b.dataset.n; if (ctx.s.n === n) return false; ctx.s.n = n; if (n === 1) ctx.s.dbl = false; ctx.s.rev.t = false; ctx.s.rev.d0 = n === 2; }); },
    note(ctx) { const s = ctx.s; return s.n === 2 && s.v[0] === s.v[1] && ctx.shown('t') ? '<span class="w2-big">Double!</span>' : ''; },
    summary: ctx => { const s = ctx.s; return { n: s.n, sides: s.sides, v: s.v.slice(0, s.n), total: total(s), dbl: s.dbl, numer: s.numer, rolls: s.rolls, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, P = PIPS(), roll = ctx._roll || [];
      let g = `<rect class="w4-mat${sel.bg ? ' hi' : ''}" data-bg="1" x="6" y="6" width="${W - 12}" height="${H - 12}" rx="22"/>`;
      for (let i = 0; i < s.n; i++) {
        const x = x0(s) + i * (S + GAP), val = s.v[i], c = s.col['d' + i], cx = x + S / 2, cy = Y + S / 2;
        g += `<g data-die="${i}" class="w4-dieg${roll.includes(i) ? ' w4-roll' : ''}" style="transform-origin:${cx}px ${cy}px"><rect class="w4-die${sel.die === i ? ' hi' : ''}" x="${x}" y="${Y}" width="${S}" height="${S}" rx="${S * 0.16}"${c ? ` style="fill:${c}"` : ''}/>`;
        if (s.numer || !P[val]) g += `<text class="w4-pipn" x="${cx}" y="${cy + 4}" font-size="${S * 0.55}" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${val}</text>`;
        else P[val].forEach(([cc, rr]) => { g += `<circle class="w4-pip" cx="${x + S * (0.24 + cc * 0.26)}" cy="${Y + S * (0.24 + rr * 0.26)}" r="${S * 0.095}"/>`; });
        g += '</g>';
      }
      if (s.n === 2) g += `<text class="w4-t" x="${W / 2}" y="${Y + S / 2 + 4}" font-size="64" text-anchor="middle" dominant-baseline="middle" pointer-events="none">+</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.n === 1 ? '1 die' : s.n + ' dice'}">${g}</svg>`;
      size(ctx, W, H);
    },
    roll(ctx, which) {
      const s = ctx.s; which.forEach(i => { s.v[i] = rnd(s); }); if (s.dbl) s.v[1] = s.v[0];
      s.rolls++; s.rev.t = false; if (s.n === 1) s.rev.d0 = false; ctx._roll = which.slice(); clearTimeout(ctx._rollT); ctx._rollT = setTimeout(() => { ctx._roll = []; }, 700);
    },
    parts: '[data-die], [data-bg]',
    partLabel: (ctx, el) => el.dataset.die != null ? (ctx.s.n === 1 ? 'The die' : el.dataset.die === '0' ? 'The first die' : 'The second die') : 'The mat',
    part(ctx, el) { const d = el.closest && el.closest('.wyt [data-die]'); return d ? 'd' + d.dataset.die : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^d[01]$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    dieActs(ctx, i) {
      const s = ctx.s; ctx.sel = { die: i };
      return { title: (s.n === 1 ? 'The die' : i ? 'Second die' : 'First die') + ': ' + s.v[i], acts: [
        { id: 'roll', ic: 'reset', label: 'Roll it', hint: 'Or flick the die', pri: true, run: () => this.roll(ctx, s.dbl ? [0] : [i]) },
        { id: 'more', ic: 'plus', label: 'One more', hint: s.v[i] >= hi(s) ? `Back to ${lo(s)}` : `Make it ${s.v[i] + 1}`, run: () => { s.v[i] = s.v[i] >= hi(s) ? lo(s) : s.v[i] + 1; if (s.dbl) s.v[1 - i] = s.v[i]; s.rev.t = false; } },
        { id: 'num', ic: 'mark', label: s.numer ? 'Show dots' : 'Show numbers', hint: s.sides > 6 ? 'Dice above 6 show numbers' : 'Dots or a number', dis: s.sides > 6, why: 'Dice above 6 show numbers', run: () => { s.numer = !s.numer; } },
        W2.colAct(() => s.col['d' + i] || null, c => this.setCol(ctx, 'd' + i, c), 'Color this die')] };
    },
    matActs(ctx) {
      const s = ctx.s; ctx.sel = { bg: true };
      return { title: s.n === 1 ? '1 die' : '2 dice', acts: [
        { id: 'all', ic: 'reset', label: s.n === 1 ? 'Roll' : 'Roll both', hint: 'New numbers to count', pri: true, run: () => this.roll(ctx, s.n === 1 ? [0] : [0, 1]) },
        { id: 'dbl', ic: 'split', label: s.dbl ? 'Doubles off' : 'Doubles on', hint: 'Both dice show the same', run: () => { s.dbl = !s.dbl; if (s.dbl) { s.n = 2; s.v[1] = s.v[0]; s.rev.d0 = true; } s.rev.t = false; } },
        { id: 'n', ic: s.n === 1 ? 'plus' : 'minus', label: s.n === 1 ? 'Add a die' : 'Take away a die', hint: 'Or tap 1 die / 2 dice at the top', run: () => { s.n = 3 - s.n; if (s.n === 1) s.dbl = false; s.rev.t = false; s.rev.d0 = s.n === 2; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const d = el.closest && el.closest('[data-die]');
      if (d) { const i = +d.dataset.die; ctx.sel = { die: i }; ctx.draw(); return ctx.bubble(at, () => this.dieActs(ctx, i)); }
      if (el.closest && el.closest('[data-bg]')) { ctx.sel = { bg: true }; ctx.draw(); return ctx.bubble(at, () => this.matActs(ctx)); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const d = el.closest && el.closest('[data-die]'); return d ? { i: +d.dataset.die } : null; },
        over: () => ({ text: 'Let go to roll', go: true }),
        drop: ref => ctx.act(() => this.roll(ctx, ctx.s.dbl ? [0] : [ref.i])),
        noRing: () => true,
      });
    },
    dieC(ctx, i) { const s = ctx.s; return P2S(ctx, x0(s) + Math.min(i, s.n - 1) * (S + GAP) + S / 2, Y + S / 2); },
    help: [
      { demo: 'drag', say: 'Flick a die to roll it.', show: ctx => { const p = def.dieC(ctx, 0); return { pts: [p, [p[0] + 70, p[1] - 40]] }; } },
      { demo: 'tap', say: 'Tap a die to roll it, add one more or show numbers.', show: ctx => ({ tap: true, pts: [def.dieC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap the mat to roll both or turn doubles on.', show: ctx => ({ tap: true, pts: [P2S(ctx, 30, H - 30)] }) },
      { demo: 'field', say: 'Count the dots. Then tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, ctx.s.n === 1 ? '.wy-f [data-k="d0"]' : '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Roll and ask "How many? How do you know without counting?" (subitizing the dice patterns).',
      'With 2 dice, ask for the total before showing it: count on from the bigger number.',
      'Doubles on: both dice match, for doubles facts (4 + 4).',
      'Sides 1-9, 0-9 or 1-12 show numbers for bigger facts.'],
    coach: [
      { at: ctx => { const p = def.dieC(ctx, 0); return p && { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 }; }, say: 'Tap a die to see what you can do.', side: 'right' },
      { at: ctx => { const s = ctx.s, a = P2S(ctx, x0(s), Y), b = P2S(ctx, x0(s) + S, Y + S); return { left: a[0], top: a[1], right: b[0], bottom: b[1], width: b[0] - a[0], height: b[1] - a[1] }; }, say: 'Flick a die to roll it.', side: 'right' },
      HELPBTN],
    total, R2S,
  };
  TK.define(def);
})();
