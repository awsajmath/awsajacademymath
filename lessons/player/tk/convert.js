/* Kit tool: convert (Convert units). Key and set-up keys as before: { k: 'convert', pair: 'm-cm' (tools2.js CONV), rows: [1, 2, 3],
   from: 'm', to: 'mm', factor: 1000 (a pair of your own) }. With no pair the lesson's title picks one (as before).
   A two-column table: the big unit on the left, the small unit on the right; each right cell is ? until shown.
   Gestures: drag from a left number across to its ? (the × arrow) = show it; tap a cell -> bubble (show / hide, change the
   number, colour); tap the ? on a right cell shows it. Header: the units (a choice list) · × factor. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const CONV = () => (window.AwsajTools2 && window.AwsajTools2.CONV) || [['m-cm', 'meters', 'centimeters', 100]];
  const W = 900, X0 = 150, CW = 230, RH = 74, Y0 = 20;
  const out = (s, i) => Math.round(num(s.rows[i]) * s.f * 1000) / 1000;
  const def = {
    key: 'convert', title: 'Convert units', icon: '⇄', place: 'tab', kit: 'Table', headH: 0, winId: 'p-convert',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const title = String((window.LESSON || {}).title || '');
      const guess = /capacity|cup|quart|gallon/i.test(title) ? 'gal-qt' : /weight|pound|ounce/i.test(title) ? 'lb-oz' : /mass|gram/i.test(title) ? 'kg-g' : /time|minute|hour/i.test(title) ? 'h-min' : /metric|meter|centimet/i.test(title) ? 'm-cm' : 'ft-in';
      const pair = CONV().some(c => c[0] === cfg.pair) ? cfg.pair : guess, p = CONV().find(c => c[0] === pair) || CONV()[0];
      const rows = (Array.isArray(cfg.rows) ? cfg.rows : [1, 2, 3, 4]).map(x => num(x)).filter(Number.isFinite).slice(0, 8);
      return { pair: cfg.from || cfg.to || cfg.factor ? '' : pair, big: cfg.from || p[1], small: cfg.to || p[2], f: num(cfg.factor) || p[3], rows: rows.length ? rows : [1, 2, 3, 4], rev: { u: true, f: true } };
    },
    read(ctx) { const s = ctx.s; return [{ k: 'u', label: 'Units', val: `${s.big} to ${s.small}` }, { k: 'f', label: `1 ${s.big.replace(/s$/, '')} =`, val: `${W3.nice(s.f)} ${s.small}` }]; },
    edit: {
      u: ctx => ({ title: 'Which units?', value: ctx.s.pair, choice: CONV().map(c => [c[0], `${c[1]} to ${c[2]}`]), ok: v => { const p = CONV().find(c => c[0] === v); if (!p) return false; Object.assign(ctx.s, { pair: v, big: p[1], small: p[2], f: p[3] }); Object.keys(ctx.s.rev).forEach(k => { if (/^r/.test(k)) delete ctx.s.rev[k]; }); } }),
      f: ctx => ({ title: `Times what? (1 ${ctx.s.big.replace(/s$/, '')} = ? ${ctx.s.small})`, value: '', dot: true, ok: v => v > 0 && v <= 100000 ? void (ctx.s.f = v, ctx.s.pair = '') : false, bad: 'Type a number from 1 to 100000' }),
    },
    summary: ctx => { const s = ctx.s; return { pair: s.pair, big: s.big, small: s.small, factor: s.f, rows: s.rows.slice(), shown: s.rows.map((x, i) => ctx.shown('r' + i)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geoH: s => Y0 + (s.rows.length + 1) * RH + 20,
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, H = this.geoH(s);
      const cell = (id, x, y, txt, cls, q) => { const c = s.col[id]; return `<g data-cell="${id}"${q ? ` data-q="${q}"` : ''}><rect class="cv-c ${cls}${sel.cell === id ? ' hi' : ''}" x="${x}" y="${y}" width="${CW}" height="${RH}"${c ? ` style="fill:${c}"` : ''}/>` +
        `<text class="cv-t${cls === 'q' ? ' q' : ''}" x="${x + CW / 2}" y="${y + RH / 2 + 1}" font-size="${txt.length > 9 ? 24 : 32}" text-anchor="middle" dominant-baseline="middle">${esc(txt)}</text></g>`; };
      let g = `<rect class="cv-h" x="${X0}" y="${Y0}" width="${CW}" height="${RH}"/><text class="cv-ht" x="${X0 + CW / 2}" y="${Y0 + RH / 2 + 1}" font-size="${s.big.length > 11 ? 22 : 28}" text-anchor="middle" dominant-baseline="middle">${esc(s.big)}</text>` +
        `<rect class="cv-h b" x="${X0 + CW}" y="${Y0}" width="${CW}" height="${RH}"/><text class="cv-ht" x="${X0 + CW * 1.5}" y="${Y0 + RH / 2 + 1}" font-size="${s.small.length > 11 ? 22 : 28}" text-anchor="middle" dominant-baseline="middle">${esc(s.small)}</text>`;
      s.rows.forEach((r, i) => {
        const y = Y0 + (i + 1) * RH, on = ctx.shown('r' + i);
        g += cell('l' + i, X0, y, W3.nice(num(r)), 'l') + cell('r' + i, X0 + CW, y, on ? W3.nice(out(s, i)) : '?', on ? 'on' : 'q', 'r' + i);
        g += W3.arrow(X0 + CW - 74, y + 22, X0 + CW + 74, y + 22, { bend: 14, head: 14, w: 3.5, cls: 'cv-xa', attrs: ` data-x="${i}"` }) +
          `<text class="cv-xt" x="${X0 + 2 * CW + 18}" y="${y + RH / 2 + 1}" font-size="24" dominant-baseline="middle">× ${esc(W3.nice(s.f))}</text>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Convert ${esc(s.big)} to ${esc(s.small)}">${g}</svg>`;
      size(ctx, W, H);
    },
    show(ctx, i, on) { ctx.s.rev['r' + i] = on; if (!on) ctx.s.all = false; },
    parts: '[data-cell]',
    partLabel: (ctx, el) => { const id = el.dataset.cell, i = +id.slice(1); return id[0] === 'l' ? `${W3.nice(num(ctx.s.rows[i]))} ${ctx.s.big}` : `Row ${i + 1}: ${ctx.s.small}`; },
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-cell]'); return c ? c.dataset.cell : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[lr]\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    cellActs(ctx, id) {
      const s = ctx.s, i = +id.slice(1), on = ctx.shown('r' + i); ctx.sel = { cell: id };
      const acts = [on ? { id: 'hide', ic: 'eyeoff', label: 'Hide the answer', hint: 'Work it out again', run: () => this.show(ctx, i, false) }
        : { id: 'show', ic: 'eye', label: 'Show the answer', hint: 'Or drag the left number across', pri: true, run: () => this.show(ctx, i, true) }];
      if (id[0] === 'l') acts.push({ id: 'num', ic: 'pencil', label: 'Change the number', hint: `How many ${s.big}?`, close: true, run: () => { setTimeout(() => this.numEd(ctx, i), 0); return false; } });
      acts.push({ id: 'add', ic: 'plus', label: 'Add a row', hint: 'The next number', dis: s.rows.length >= 8, why: 'Up to 8 rows', run: () => { s.rows.push(num(s.rows[s.rows.length - 1] || 0) + 1); } });
      acts.push(W3.colAct(() => s.col[id] || null, c => this.setCol(ctx, id, c), 'Colour this cell'));
      return { title: id[0] === 'l' ? `${W3.nice(num(s.rows[i]))} ${s.big}` : on ? `${W3.nice(out(s, i))} ${s.small}` : `? ${s.small}`, acts };
    },
    numEd(ctx, i) {
      const b = ctx.v.box.querySelector(`[data-cell="l${i}"]`); if (!b) return;
      ctx.ask(b, { title: 'The number (0 to 10000)', value: '', dot: true, ok: v => v >= 0 && v <= 10000 ? void (ctx.s.rows[i] = v, ctx.s.rev['r' + i] = false) : false });
    },
    tap(ctx, el, at) {
      TK.closePops();
      if (W3.tapQ(ctx, el, q => `${W3.nice(num(ctx.s.rows[+q.slice(1)]))} ${ctx.s.big} = ${W3.nice(out(ctx.s, +q.slice(1)))} ${ctx.s.small}`)) return;
      const c = el.closest && el.closest('[data-cell]'); if (!c) return;
      ctx.sel = { cell: c.dataset.cell }; ctx.draw(); ctx.bubble(at, () => this.cellActs(ctx, c.dataset.cell));
    },
    mount(ctx) {
      window.AwsajW1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cell^="l"]'); return c ? { i: +c.dataset.cell.slice(1) } : null; },
        over: (ref, p) => p[0] > X0 + CW ? { text: '× ' + W3.nice(ctx.s.f), go: true } : null,
        drop: (ref, p) => { if (p[0] <= X0 + CW) return ctx.draw(); ctx.act(() => this.show(ctx, ref.i, true)); },
        noRing: () => true,
      });
    },
    cellC: (ctx, id) => { const i = +id.slice(1); return P2S(ctx, X0 + (id[0] === 'l' ? 0.5 : 1.5) * CW, Y0 + (i + 1.5) * RH); },
    help: [
      { demo: 'drag', say: 'Drag a number across to times it and fill the ?', show: ctx => ({ pts: [def.cellC(ctx, 'l0'), def.cellC(ctx, 'r0')] }) },
      { demo: 'tap', say: 'Tap a cell to show, hide or change it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, 'l1')] }) },
      { demo: 'field', say: 'Tap the units at the top to pick other units.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="u"]')] }) },
    ],
    tips: ['Say the rule first: "1 meter is 100 centimeters, so times 100." Then fill the ? one row at a time.',
      'Hide an answer again (tap it) and ask a student to say it before showing.',
      'Change the left number (tap it) for a quick check: "5 meters is how many centimeters?"'],
    coach: [{ at: ctx => { const a = def.cellC(ctx, 'r0'); return a && { left: a[0] - 60, top: a[1] - 30, right: a[0] + 60, bottom: a[1] + 30, width: 120, height: 60 }; }, say: 'Tap the ? to see the answer.', side: 'right' },
      { at: ctx => { const a = def.cellC(ctx, 'l1'); return a && { left: a[0] - 60, top: a[1] - 30, right: a[0] + 60, bottom: a[1] + 30, width: 120, height: 60 }; }, say: 'Drag a number across to times it.', side: 'right' }, HELPBTN],
    out,
  };
  TK.define(def);
})();
