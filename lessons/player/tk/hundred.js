/* Kit tool: hundred (100 square, 0-99 chart, 120 chart). Key and set-up keys as before:
   { k: 'hundred', start: 0 | 1, end: 100 | 120, shade: [n], hide: [n], multiples: n, window: [first, last] (only those rows) }.
   Gestures: paint (drag across numbers shades them; from a shaded number it unshades); tap a number -> bubble (shade, jump +10
   with an arrow, hide, colour); tap a hidden ? -> it shows; tap a jump arrow -> bubble (turn it around = − 10, colour, take it
   away); tap the chart's title -> bubble (clear the shading, show every row, take away the jumps). Multiples of n are shaded blue. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const Q = 72, P = 12, TT = 54;
  const RANGES = [['1', '1 to 100'], ['0', '0 to 99'], ['120', '1 to 120']];
  const name = s => s.rows === 12 ? '120 chart' : s.start === 0 ? '0 to 99 chart' : '100 square';
  function geo(s) { const n = s.r1 - s.r0 + 1; return { W: 10 * Q + 2 * P, H: TT + n * Q + 2 * P, at: v => { const k = v - s.start, r = Math.floor(k / 10) - s.r0, c = k % 10; return [P + c * Q, TT + P + r * Q]; } }; }
  const onChart = (s, v) => v >= s.start + s.r0 * 10 && v < s.start + (s.r1 + 1) * 10;
  const def = {
    key: 'hundred', title: '100 square', icon: '💯', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-hundred',
    titleFor: (k, cfg) => name({ rows: int(cfg.end, 100) >= 120 ? 12 : 10, start: int(cfg.start, 1) === 0 ? 0 : 1 }),
    winW: (ctx, AW) => Math.min(AW * 0.5, 720),
    init(cfg) {
      const start = int(cfg.start, 1) === 0 ? 0 : 1, rows = int(cfg.end, 100) >= 120 ? 12 : 10, s = { start, rows, r0: 0, r1: rows - 1 };
      const w = W2.list(cfg.window).map(x => int(x, NaN)).filter(Number.isFinite);
      if (w.length >= 2) { const rowOf = v => clamp(Math.floor((v - start) / 10), 0, rows - 1); s.r0 = rowOf(Math.min(w[0], w[1])); s.r1 = rowOf(Math.max(w[0], w[1])); }
      s.sh = {}; W2.list(cfg.shade).map(x => int(x, NaN)).filter(Number.isFinite).forEach(v => { s.sh[v] = 1; });
      s.hid = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      s.mult = clamp(int(cfg.multiples, 0), 0, 50); s.jumps = [];
      s.rev = { s: true, m: true, h: true };
      return s;
    },
    fix(ctx) { const s = ctx.s; s.sh = s.sh || {}; s.hid = s.hid || []; s.jumps = s.jumps || []; },
    read(ctx) {
      const s = ctx.s, out = [{ k: 's', label: 'Shaded', val: String(Object.keys(s.sh).length), small: true }, { k: 'm', label: 'Multiples of', val: s.mult ? String(s.mult) : 'none' }];
      if (s.hid.length) out.push({ k: 'h', label: 'Hidden', val: String(s.hid.filter(v => !ctx.shown('q' + v)).length), small: true });
      return out;
    },
    edit: { m: ctx => ({ title: 'Shade the multiples of (0 for none, up to 50)', value: ctx.s.mult, ok: v => Number.isInteger(v) && v >= 0 && v <= 50 ? void (ctx.s.mult = v) : false }) },
    settings: { rng: ctx => ({ title: 'Which chart?', value: ctx.s.rows === 12 ? '120' : String(ctx.s.start), choice: RANGES, ok: v => { const s = ctx.s; s.start = v === '0' ? 0 : 1; s.rows = v === '120' ? 12 : 10; s.r0 = 0; s.r1 = s.rows - 1; } }) },
    extras(ctx) { const s = ctx.s, l = RANGES.find(r => r[0] === (s.rows === 12 ? '120' : String(s.start))); return `<span class="wy-set">Chart <button type="button" data-f="rng" aria-label="Chart: ${l[1]}">${l[1]}</button></span>`; },
    summary: ctx => { const s = ctx.s; return { start: s.start, rows: s.rows, window: [s.r0, s.r1], shaded: Object.keys(s.sh).map(Number).sort((a, b) => a - b), mult: s.mult, hidden: s.hid.filter(v => !ctx.shown('q' + v)), jumps: s.jumps.map(j => j.slice(0, 2)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // every number the same size (100 too), growing with A− / A+ up to what a cell holds; the title is a readable caption
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, tz = ctx.z || 1, NF = Math.min(40, 36 * tz), TF = Math.min(36, 29 * tz);
      let g = `<g data-title="1"><rect class="w2-tray${sel.title ? ' hi' : ''}" x="${P}" y="6" width="${10 * Q}" height="${TT - 12}" rx="12"/><text class="w2-ink" x="${P + 5 * Q}" y="${TT / 2 + 1}" font-size="${TF}" text-anchor="middle" dominant-baseline="middle">${name(s)}${s.r0 > 0 || s.r1 < s.rows - 1 ? ` · rows ${s.start + s.r0 * 10} to ${s.start + s.r1 * 10 + 9}` : ''}</text></g>`;
      for (let r = s.r0; r <= s.r1; r++) for (let c = 0; c < 10; c++) {
        const val = s.start + r * 10 + c, [x, y] = G.at(val), hid = s.hid.includes(val) && !ctx.shown('q' + val), sh = s.sh[val], mult = s.mult > 0 && val > 0 && val % s.mult === 0;
        const cls = 'hs-c' + (hid ? ' hid' : sh === 1 ? ' on' : mult && !sh ? ' mult' : '') + (sel.v === val ? ' hi' : '');
        g += `<g data-v="${val}"><rect class="${cls}" x="${x}" y="${y}" width="${Q}" height="${Q}"${!hid && sh && sh !== 1 ? ` style="fill:${sh}"` : ''}/>` +
          `<text class="${hid ? 'hs-q' : sh || mult ? 'hs-n' : 'hs-n dk'}" x="${x + Q / 2}" y="${y + Q / 2 + 1}" font-size="${NF}" text-anchor="middle" dominant-baseline="middle">${hid ? '?' : val}</text></g>`;
      }
      s.jumps.forEach((j, i) => {
        const [a, b] = j; if (!onChart(s, a) || !onChart(s, b)) return;
        const [ax, ay] = G.at(a), [bx, by] = G.at(b), down = b > a, vert = ax === bx, c = s.col['j' + i];
        let x1, y1, x2, y2, bend;
        if (vert) { x1 = x2 = ax + Q * 0.84; y1 = ay + Q / 2 + (down ? Q * 0.18 : -Q * 0.18); y2 = by + Q / 2 + (down ? -Q * 0.18 : Q * 0.18); bend = down ? -Q * 0.42 : Q * 0.42; }
        else { x1 = ax + Q / 2; y1 = ay + Q * 0.2; x2 = bx + Q / 2; y2 = by + Q * 0.2; bend = (x2 > x1 ? 1 : -1) * -Q * 0.5; }
        const [mx, my] = W2.arrowMid(x1, y1, x2, y2, bend), qx = 2 * mx - (x1 + x2) / 2, qy = 2 * my - (y1 + y2) / 2;
        g += `<g class="hs-j${sel.j === i ? ' sel' : ''}" data-j="${i}"><path class="w2-hit" d="M${x1} ${y1} Q${qx} ${qy} ${x2} ${y2}"/>` +
          W2.arrow(x1, y1, x2, y2, { bend, head: 16, w: sel.j === i ? 7 : 5, c, cls: b < a ? 'neg' : '' }) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${name(s)}">${g}</svg>`;
      ctx.minFs = NF; size(ctx, G.W, G.H);      // the numbers; the title (a caption) is 0.8 of them
    },
    shade(s, v, on) { if (on) s.sh[v] = s.sh[v] || 1; else { delete s.sh[v]; } },
    parts: '[data-v], [data-j]',
    partLabel: (ctx, el) => el.dataset.j ? 'Jump ' + (+el.dataset.j + 1) : (ctx.s.hid.includes(+el.dataset.v) && !ctx.shown('q' + el.dataset.v) ? 'A hidden number' : 'Number ' + el.dataset.v),
    part(ctx, el) { const j = el.closest && el.closest('.wyt [data-j]'); if (j) return 'j' + j.dataset.j; const c = el.closest && el.closest('.wyt [data-v]'); return c ? 'v' + c.dataset.v : null; },
    getCol(ctx, id) { const s = ctx.s; return id[0] === 'j' ? s.col[id] || null : (s.sh[+id.slice(1)] !== 1 && s.sh[+id.slice(1)]) || null; },
    setCol(ctx, id, c) {
      const s = ctx.s;
      if (id[0] === 'j') { if (!s.jumps[+id.slice(1)]) return; if (c) s.col[id] = c; else delete s.col[id]; return; }
      const v = +id.slice(1); if (!onChart(s, v)) return; if (c) s.sh[v] = c; else delete s.sh[v];
    },
    numActs(ctx, v) {
      const s = ctx.s; ctx.sel = { v }; const on = !!s.sh[v], up = v + 10;
      return { title: 'Number ' + v, acts: [
        { id: 'sh', ic: on ? 'minus' : 'fill', label: on ? 'Unshade it' : 'Shade it', hint: on ? 'Or drag from a shaded number' : 'Or drag across numbers', pri: true, run: () => this.shade(s, v, !on) },
        { id: 'jump', ic: 'jump', label: `Jump +10 to ${up}`, hint: 'An arrow to the number below. Tap it to turn it', dis: !onChart(s, up) || s.jumps.some(j => j[0] === v && j[1] === up), why: !onChart(s, up) ? 'There is no number 10 more on this chart' : 'That jump is already there', run: () => { s.jumps.push([v, up]); } },
        { id: 'hide', ic: 'eyeoff', label: 'Hide it', hint: 'It turns into ? to find', run: () => { if (!s.hid.includes(v)) s.hid.push(v); s.rev['q' + v] = false; s.all = false; } },
        W2.colAct(() => this.getCol(ctx, 'v' + v), c => this.setCol(ctx, 'v' + v, c), 'Shade it in any colour')] };
    },
    jumpActs(ctx, i) {
      const s = ctx.s, j = s.jumps[i]; if (!j) return null; ctx.sel = { j: i };
      return { title: `Jump ${j[1] > j[0] ? '+' : '−'}${Math.abs(j[1] - j[0])}: ${j[0]} to ${j[1]}`, acts: [
        { id: 'turn', ic: 'reset', label: 'Turn it around', hint: `${j[1]} to ${j[0]}: ${j[1] > j[0] ? '10 less' : '10 more'}`, pri: true, run: () => { s.jumps[i] = [j[1], j[0]]; } },
        W2.colAct(() => s.col['j' + i] || null, c => this.setCol(ctx, 'j' + i, c), 'Colour this jump'),
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Takes away this arrow', close: true, run: () => { s.jumps.splice(i, 1); const c = {}; Object.keys(s.col).forEach(k => { const n = +k.slice(1); if (n < i) c[k] = s.col[k]; else if (n > i) c['j' + (n - 1)] = s.col[k]; }); s.col = c; } }] };
    },
    titleActs(ctx) {
      const s = ctx.s; ctx.sel = { title: true };
      return { title: name(s), acts: [
        { id: 'clr', ic: 'trash', label: 'Clear the shading', hint: 'Every number back to white', pri: true, dis: !Object.keys(s.sh).length, why: 'Nothing is shaded', run: () => { s.sh = {}; } },
        { id: 'rows', ic: 'split', label: 'Show every row', hint: `The whole ${name(s)}`, dis: s.r0 === 0 && s.r1 === s.rows - 1, why: 'Every row is showing', run: () => { s.r0 = 0; s.r1 = s.rows - 1; } },
        { id: 'jumps', ic: 'minus', label: 'Take away the jumps', hint: 'Takes away every arrow', dis: !s.jumps.length, why: 'There are no jumps', run: () => { s.jumps = []; Object.keys(s.col).forEach(k => { if (k[0] === 'j') delete s.col[k]; }); } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const j = el.closest && el.closest('[data-j]'), q = el.closest && el.closest('[data-v]'), t = el.closest && el.closest('[data-title]');
      if (j) { const i = +j.dataset.j; ctx.sel = { j: i }; ctx.draw(); return ctx.bubble(at, () => this.jumpActs(ctx, i)); }
      if (q) {
        const v = +q.dataset.v;
        if (s.hid.includes(v) && !ctx.shown('q' + v)) { ctx.act(() => { s.rev['q' + v] = true; }); return ctx.toast('It is ' + v); }
        ctx.sel = { v }; ctx.draw(); return ctx.bubble(at, () => this.numActs(ctx, v));
      }
      if (t) { ctx.sel = { title: true }; ctx.draw(); return ctx.bubble(at, () => this.titleActs(ctx)); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-v]'); if (!u) return; const v = +u.dataset.v, s = ctx.s;
          if (s.hid.includes(v) && !ctx.shown('q' + v)) return;
          if (first) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = !s.sh[v]; }
          if (g.seen.has(v)) return; g.seen.add(v); this.shade(s, v, g.val); ctx.draw();
        },
        noRing: () => true,
      });
    },
    numC(ctx, v) { const G = geo(ctx.s), [x, y] = G.at(v); return P2S(ctx, x + Q / 2, y + Q / 2); },
    first: s => s.start + s.r0 * 10,
    help: [
      { demo: 'paint', say: 'Drag across numbers to shade them.', show: ctx => { const a = def.first(ctx.s); return { pts: [def.numC(ctx, a + 1), def.numC(ctx, a + 5)] }; } },
      { demo: 'tap', say: 'Tap a number to shade it, jump 10 more, hide it or colour it.', show: ctx => ({ tap: true, pts: [def.numC(ctx, def.first(ctx.s) + 3)] }) },
      { demo: 'jump', say: 'Jump +10 draws an arrow to the number below. Tap the arrow to turn it.', show: ctx => { const a = def.first(ctx.s) + 3; return { pts: [def.numC(ctx, a), def.numC(ctx, a + (ctx.s.r1 > ctx.s.r0 ? 10 : 1))] }; } },
      { demo: 'field', say: 'Tap a ? on the chart to see the number.', show: ctx => { const h = ctx.s.hid.find(v => onChart(ctx.s, v)); return { tap: true, pts: [h != null ? def.numC(ctx, h) : elC(ctx, '.wy-f [data-k="m"]')] }; } },
    ],
    tips: ['Ask "What is 10 more? 10 less?" and use Jump +10: the arrow goes straight down one row.',
      'Shade a pattern (count in 2s, 5s, 10s) by dragging, or type a number in "Multiples of".',
      'Hide numbers (tap one) for a missing-number puzzle; 👁 shows them all.',
      'Tap the title for Clear, Show every row and Take away the jumps.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(def.first(ctx.s) + 1); return R2S(ctx, x, y, Q * 4, Q); }, say: 'Drag across numbers to shade them.', side: 'below' },
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(def.first(ctx.s) + 3); return R2S(ctx, x, y, Q, Q); }, say: 'Tap a number to see what you can do.', side: 'right' },
      HELPBTN],
    geo, onChart,
  };
  TK.define(def);
})();
