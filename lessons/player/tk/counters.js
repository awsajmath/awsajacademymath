/* Kit tool: counters (Two-colour counters). Key and set-up keys as before: { k: 'counters', n, color: 'red' | 'yellow', rows, red, yellow }
   (+ n: "?" with answer: that many counters, "How many?" hidden until shown). n counters (1 to 100) in rows of `rows`
   (old default: n up to 5 in one row, up to 10 in rows of 5, more in rows of 10), all `color`; red / yellow (numbers) give
   two colours. The old tool put the counters on the slide as pieces; here they sit on a mat in a window (⚙ "New tools
   (beta)" off keeps the pieces). With no set-up: 10 red counters in rows of 5.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a counter = flip it red / yellow; tap the mat = add a
   counter; drag a counter to another place (off the mat = take it away); draw a ring around counters = flip them.
   Under the picture: Counters − / + (one colour), or Red − / + and Yellow − / + (two colours), and the "How many?" "?"
   when the total is hidden. Behind the gear: New counters Red | Yellow, In a row − / +, Flip them all, Put the colors
   together, Clear. Show steps: one counter (or row) lit a step with the count so far, the red first, then how many. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, size } = TK.util;
  // a narrow tab (the A+ deck): Red and Yellow − / + fit side by side (a slimmer number between the buttons)
  if (!document.getElementById('tk-css-counters')) {
    const st = document.createElement('style'); st.id = 'tk-css-counters';
    st.textContent = `.wyt.narrow[data-tool="counters"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="counters"] .wy-cv { min-width: 44px; padding: 0 2px; }
.wyt[data-tool="counters"] .wy-vals.wy-stack, .wyt[data-tool="counters"] .wy-vals.wy-stack > * { align-items: flex-start; }`;
    document.head.appendChild(st);
  }
  const B = 96, X0 = 20, Y0 = 18, RR = 38, MAX = 100;
  const NC = (s, c) => s.it.filter(x => x.c === c).length;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  // two colours: the set-up gave red / yellow, a counter was flipped, or both colours are on the mat
  const two = s => !!(s.two || (NC(s, 1) && NC(s, 2)));
  function geo(s) {
    const per = clamp(s.per, 1, 20), n = s.it.length, rows = Math.max(1, Math.ceil(Math.max(n, 1) / per));
    const W = per * B + 2 * X0, H = rows * B + 2 * Y0;
    const at = i => [X0 + (i % per) * B + B / 2, Y0 + Math.floor(i / per) * B + B / 2];
    return { per, rows, W: Math.max(W, 5 * B + 2 * X0), H, at };
  }
  function slotAt(s, G, x, y) {
    if (x < 0 || y < 0 || x > G.W || y > G.H) return -1;
    const c = clamp(Math.floor((x - X0) / B), 0, G.per - 1), r = clamp(Math.floor((y - Y0) / B), 0, G.rows - 1);
    return Math.min(r * G.per + c, s.it.length - 1);
  }
  const word = c => c === 2 ? 'yellow' : 'red';
  const DOT = c => `<i class="wy-sh" style="--sw:${c};border-radius:50%"></i>`;
  const def = {
    // a ÷ problem's counters open Share and group (tool audit merge, Tim 11 Dec): share the total between the plates
    redirect(c, P) {
      const ex = P && P.ex; if (!ex || ex.op !== '/' || !Object.keys(c).some(k => k !== 'k' && k !== 'label')) return null;
      if (!(Number.isInteger(ex.a) && Number.isInteger(ex.b) && ex.a >= 1 && ex.a <= 120 && ex.b >= 1 && ex.b <= 20)) return null;
      return { k: 'equalgroups', total: ex.a, groups: ex.b, each: '?' };
    },
    key: 'counters', title: 'Counters', icon: '🔴', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-counters',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(640, geo(ctx.s).W * 0.8 + 60)),
    swatches: [['#e53935', 'Red'], ['#fdd835', 'Yellow']].concat(TK.util.COLORS.filter(c => !/E53935|FDD835/i.test(c[0]))),
    init(cfg) {
      const red = num(cfg.red, NaN), yel = num(cfg.yellow, NaN), tw = Number.isFinite(red) || Number.isFinite(yel);
      const c0 = String(cfg.color || '').toLowerCase() === 'yellow' ? 2 : 1, nq = isQ(cfg.n);
      const n = tw ? clamp((int(red, 0) || 0) + (int(yel, 0) || 0), 0, MAX) : clamp(int(nq ? cfg.answer : cfg.n, 10), 0, MAX);
      const it = []; let id = 0;
      if (tw) { for (let i = 0; i < clamp(int(red, 0), 0, MAX); i++) it.push({ id: id++, c: 1 }); for (let i = 0; i < clamp(int(yel, 0), 0, MAX - it.length); i++) it.push({ id: id++, c: 2 }); }
      else for (let i = 0; i < n; i++) it.push({ id: id++, c: c0 });
      const per = clamp(int(cfg.rows, n <= 5 ? Math.max(n, 1) : n <= 10 ? 5 : 10), 1, 20);
      // hq: the total is the problem's "?" (n: "?", or hideAnswer), so the Counters stepper shows "?" until it is shown
      return { it, nid: id, per, paint: c0, two: tw, hq: !tw && (nq || !!cfg.hide), rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.it)) s.it = []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    // the counts are the steppers under the picture; the reading is "How many?" when it is a "?" (two colours: always)
    read(ctx) {
      const s = ctx.s;
      return two(s) || (s.hq && !ctx.shown('n')) ? [{ k: 'n', label: 'How many?', val: String(s.it.length), big: true }] : [];
    },
    controls(ctx) {
      const s = ctx.s, n = s.it.length;
      const vis = two(s) ? [
        { t: 'step', k: 'r', label: 'Red', val: NC(s, 1), min: 0, max: NC(s, 1) + (MAX - n), inc: () => this.add(ctx, 1), dec: () => this.takeC(ctx, 1) },
        { t: 'step', k: 'y', label: 'Yellow', val: NC(s, 2), min: 0, max: NC(s, 2) + (MAX - n), inc: () => this.add(ctx, 2), dec: () => this.takeC(ctx, 2) },
      ] : [{ t: 'step', k: 'n', label: 'Counters', val: n, html: s.hq && !ctx.shown('n') ? '?' : String(n), min: 0, max: MAX, inc: () => this.add(ctx), dec: () => this.takeLast(ctx) }];
      return vis.concat([
        { t: 'seg', k: 'paint', label: 'New counters', val: s.paint, opt: true, opts: [[1, DOT('#e53935') + ' Red'], [2, DOT('#fdd835') + ' Yellow']], pick: v => { s.paint = +v; } },
        { t: 'step', k: 'per', label: 'In a row', val: s.per, min: 1, max: 20, opt: true, inc: () => { s.per = Math.min(20, s.per + 1); }, dec: () => { s.per = Math.max(1, s.per - 1); } },
        { t: 'btn', k: 'flipall', label: 'Flip them all', ic: 'reset', opt: true, dis: !n, why: 'There are no counters', run: () => this.flip(ctx, s.it.map(x => x.id)) },
        { t: 'btn', k: 'sort', label: 'Put the colors together', ic: 'join', opt: true, dis: !n, why: 'There are no counters', run: () => { s.it.sort((a, b) => a.c - b.c); } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !n, why: 'There are no counters', run: () => { s.it = []; s.col = {}; } },
      ]);
    },
    // what the model shows (tools_touch_test): the counts on the steppers, how many in a row, the total once shown
    shows(ctx) {
      const s = ctx.s, n = s.it.length, out = [], hidN = (two(s) || s.hq) && !ctx.shown('n');
      if (two(s)) out.push(String(NC(s, 1)), String(NC(s, 2)));
      if (!hidN) out.push(String(n));
      if (!hidN || s.per !== n) out.push(String(s.per));
      return out;
    },
    // the number of counters is the problem's answer: the Counters stepper shows "?" (two colours: "How many?" is a "?" already)
    hideAnswer(cfg, A) {
      const n = num(cfg.n, NaN);
      if (!Number.isFinite(num(cfg.red, NaN)) && !Number.isFinite(num(cfg.yellow, NaN)) && Number.isFinite(n) && A.hit(n)) cfg.hide = true;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one counter lit a step with the count so far (two colors: the red first, then count on the
    // yellow: "5 + 2 = 7"); more than 10: a row (or a color's part of one) a step, at most 10 steps
    steps(ctx) {
      const s = ctx.s, n = s.it.length, r = NC(s, 1), y = NC(s, 2); if (!n) return [];
      const tw = two(s) && r && y, ord = tw ? s.it.slice().sort((a, b) => a.c - b.c) : s.it.slice();
      // the parts: one counter each (up to 10), else rows (split where the color changes), merged to 10 at most
      let units = n <= 10 ? ord.map(x => [x]) : [];
      if (!units.length) ord.forEach((x, i) => { const u = units[units.length - 1]; if (u && u.length < s.per && i % s.per && u[0].c === x.c) u.push(x); else units.push([x]); });
      if (units.length > 10) { const k = Math.ceil(units.length / 10), u2 = []; for (let i = 0; i < units.length; i += k) u2.push([].concat(...units.slice(i, i + k))); units = u2; }
      let a = 0;
      return units.map((u, i) => {
        const b = a, last = i === units.length - 1, c = u[0].c, cw = tw ? (u.every(x => x.c === c) ? word(c) + ' ' : '') : '';
        a += u.length;
        const head = u.length === 1 ? (tw ? `${word(c)[0].toUpperCase() + word(c).slice(1)}: ` : '') : `${u.length} ${cw}counters. `;
        const body = u.length === 1 ? (tw && c === 2 ? `${r} + ${a - r} = ${a}` : String(a)) : b ? `${b} + ${u.length} = ${a}` : String(a);
        const end = last ? (tw ? `. ${r} red and ${y} yellow make ${n}` : `. There ${n === 1 ? 'is 1 counter' : `are ${n} counters`}`) : '';
        return { say: head + body + end, run: S => { if (tw) S.it.sort((p, q) => p.c - q.c); if (last) S.rev.n = true; }, hi: u.map(x => `[data-ctr="${x.id}"] > circle`) };
      });
    },
    note(ctx) { const s = ctx.s, r = NC(s, 1), y = NC(s, 2); return (r && y && ctx.shown('n')) ? `<span class="w2-big">${r} red and ${y} yellow make ${r + y}</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, red: NC(s, 1), yellow: NC(s, 2), per: s.per, order: s.it.map(x => x.c).join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []);
      let g = `<rect class="w2-mat" data-mat="1" x="4" y="4" width="${G.W - 8}" height="${G.H - 8}" rx="18"/>`;
      for (let i = 0; i < G.per * G.rows; i++) { const [x, y] = G.at(i); g += `<circle class="ct-slot" data-mat="1" cx="${x}" cy="${y}" r="${RR}"/>`; }
      s.it.forEach((it, i) => {
        const [x, y] = G.at(i), cc = s.col[it.id];
        g += `<g class="ct-ctr${sel.has(it.id) ? ' sel' : ''}" data-ctr="${it.id}"><rect class="w2-hit" x="${x - B / 2 + 4}" y="${y - B / 2 + 4}" width="${B - 8}" height="${B - 8}" rx="14"/>` +
          `<circle cx="${x}" cy="${y}" r="${RR}" class="ct-c${it.c}"${cc ? ` style="fill:${cc}"` : ''}/><ellipse class="tf-shine" cx="${x - 12}" cy="${y - 14}" rx="13" ry="8" transform="rotate(-30 ${x - 12} ${y - 14})"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.it.length} counters">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    idx: (s, id) => s.it.findIndex(x => x.id === id),
    add(ctx, c) { const s = ctx.s; if (s.it.length >= MAX) { ctx.toast('Up to 100 counters'); return false; } s.it.push({ id: s.nid++, c: c || s.paint }); },
    takeLast(ctx) { const s = ctx.s; if (!s.it.length) { ctx.toast('There are no counters to take away'); return false; } delete s.col[s.it.pop().id]; },
    takeC(ctx, c) {
      const s = ctx.s; for (let i = s.it.length - 1; i >= 0; i--) if (s.it[i].c === c) { delete s.col[s.it[i].id]; s.it.splice(i, 1); return; }
      ctx.toast(`There are no ${word(c)} counters to take away`); return false;
    },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    flip(ctx, ids) { const s = ctx.s; s.it.forEach(x => { if (ids.includes(x.id)) { x.c = 3 - x.c; delete s.col[x.id]; } }); s.two = true; },
    move(ctx, id, j) { const s = ctx.s, i = this.idx(s, id); if (i < 0 || i === j) return false; const [x] = s.it.splice(i, 1); s.it.splice(j, 0, x); },
    parts: '[data-ctr]',
    partLabel: (ctx, el) => { const it = ctx.s.it.find(x => x.id === +el.dataset.ctr); return it ? (it.c === 2 ? 'Yellow counter' : 'Red counter') : 'Counter'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-ctr]'); return c ? 'c' + c.dataset.ctr : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): a counter flips red / yellow, the mat gets one more counter
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null;
      const c = el.closest && el.closest('[data-ctr]');
      if (c) { const id = +c.dataset.ctr; return ctx.act(() => this.flip(ctx, [id])); }
      if (el.closest && el.closest('[data-mat]')) return ctx.act(() => this.add(ctx));
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); return c ? { id: +c.dataset.ctr } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.id}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => { const s = ctx.s, j = slotAt(s, geo(s), p[0], p[1]); return j < 0 ? { text: 'Take it away' } : j === this.idx(s, ref.id) ? null : { text: 'Move here', go: true }; },
        drop: (ref, p) => { const s = ctx.s, j = slotAt(s, geo(s), p[0], p[1]); if (j < 0) return ctx.act(() => this.take(ctx, [ref.id])); if (j === this.idx(s, ref.id)) return ctx.draw(); ctx.act(() => this.move(ctx, ref.id, j)); },
        // a ring flips the counters in it (the one thing a ring does)
        ring: ids => { ctx.act(() => this.flip(ctx, ids)); ctx.toast(`${W2.plural(ids.length, 'counter')} flipped`); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.it.forEach((it, i) => { const [x, y] = G.at(i), inn = W1.inRect(r, x, y); const el = v.box.querySelector(`[data-ctr="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    ctrC(ctx, i) { const G = geo(ctx.s), [x, y] = G.at(clamp(i, 0, Math.max(0, ctx.s.it.length - 1))); return P2S(ctx, x, y); },
    help: [
      { demo: 'tap', say: 'Tap a counter to flip it red or yellow.', show: ctx => ({ tap: true, pts: [def.ctrC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap the mat to put one more counter on it.', show: ctx => { const G = geo(ctx.s), [x, y] = G.at(Math.min(ctx.s.it.length, G.per * G.rows - 1)); return { tap: true, pts: [P2S(ctx, x, y)] }; } },
      { demo: 'circle', say: 'Draw a ring around some counters to flip them all.', show: ctx => ({ pts: ellipse(ctx, X0 + B * 1.5, Y0 + B / 2, B * 1.7, B * 0.7) }) },
      { demo: 'drag', say: 'Drag a counter to move it. Drag it off the mat to take it away.', show: ctx => ({ pts: [def.ctrC(ctx, 0), def.ctrC(ctx, 1), def.ctrC(ctx, 2)] }) },
      { demo: 'step', say: 'Use − and + under the picture to add or take away 1 counter.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]') || elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many counters there are.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "How many? How do you know?" before showing the total: let students count, then tap the ?.',
      'Flip some counters to show a number in two parts: 5 is 3 red and 2 yellow.',
      'Line them up in rows of 5 or 10 (In a row, in the gear) so students see 5 and 10 without counting one by one.',
      'Ring a group to flip it in one move.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0); return R2S(ctx, x - B / 2, y - B / 2, B, B); }, say: 'Tap a counter to flip it red or yellow.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, X0, Y0, Math.min(G.per, 3) * B, B); }, say: 'Fast way: draw a ring around counters to flip them all.', side: 'below' },
      HELPBTN],
    geo, NC,
  };
  TK.define(def);
})();