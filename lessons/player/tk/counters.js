/* Kit tool: counters (Two-colour counters). Key and set-up keys as before: { k: 'counters', n, color: 'red' | 'yellow', rows, red, yellow }.
   n counters (1 to 100) in rows of `rows` (old default: n up to 5 in one row, up to 10 in rows of 5, more in rows of 10), all
   `color`; red / yellow (numbers) give two colours. The old tool put the counters on the slide as pieces; here they sit on a
   mat in a window (⚙ "New tools (beta)" off keeps the pieces). With no set-up: 10 red counters in rows of 5.
   Gestures: tap a counter -> bubble (flip, colour, take away); drag a counter to another place (out of the mat = take it away);
   ring counters -> group bubble (flip / colour / take them away); tap the mat -> bubble (add, flip all, line up); + / − at the top. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const B = 96, X0 = 20, Y0 = 18, RR = 38;
  const NC = (s, c) => s.it.filter(x => x.c === c).length;
  function geo(s) {
    const per = clamp(s.per, 1, 20), n = s.it.length, rows = Math.max(1, Math.ceil(Math.max(n, 1) / per)) + (n && n % per === 0 && n < 100 ? 0 : 0);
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
  const def = {
    key: 'counters', title: 'Counters', icon: '🔴', place: 'tab', kit: 'Counting', headH: 70, winId: 'p-counters',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(640, geo(ctx.s).W * 0.8 + 60)),
    swatches: [['#e53935', 'Red'], ['#fdd835', 'Yellow']].concat(TK.util.COLORS.filter(c => !/E53935|FDD835/i.test(c[0]))),
    init(cfg) {
      const red = num(cfg.red, NaN), yel = num(cfg.yellow, NaN), two = Number.isFinite(red) || Number.isFinite(yel);
      const c0 = String(cfg.color || '').toLowerCase() === 'yellow' ? 2 : 1;
      const n = two ? clamp((int(red, 0) || 0) + (int(yel, 0) || 0), 0, 100) : clamp(int(cfg.n, Object.keys(cfg).length ? 10 : 10), 0, 100);
      const it = []; let id = 0;
      if (two) { for (let i = 0; i < clamp(int(red, 0), 0, 100); i++) it.push({ id: id++, c: 1 }); for (let i = 0; i < clamp(int(yel, 0), 0, 100 - it.length); i++) it.push({ id: id++, c: 2 }); }
      else for (let i = 0; i < n; i++) it.push({ id: id++, c: c0 });
      const per = clamp(int(cfg.rows, n <= 5 ? Math.max(n, 1) : n <= 10 ? 5 : 10), 1, 20);
      return { it, nid: id, per, paint: c0, two, rev: { r: true, y: true } };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.it)) s.it = []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, out = [];
      if (s.two || NC(s, 2)) out.push({ k: 'r', label: 'Red', val: String(NC(s, 1)), small: true }, { k: 'y', label: 'Yellow', val: String(NC(s, 2)), small: true });
      out.push({ k: 'n', label: 'How many?', val: String(s.it.length), big: true });
      return out;
    },
    edit: {
      n: ctx => ({ title: 'How many counters? (0 to 100)', value: ctx.s.it.length, ok: v => Number.isInteger(v) && v >= 0 && v <= 100 ? def.setN(ctx.s, v) : false }),
      r: ctx => ({ title: 'How many red? (0 to 100)', value: NC(ctx.s, 1), ok: v => Number.isInteger(v) && v >= 0 && v + NC(ctx.s, 2) <= 100 ? def.setC(ctx.s, 1, v) : false, bad: 'Up to 100 counters' }),
      y: ctx => ({ title: 'How many yellow? (0 to 100)', value: NC(ctx.s, 2), ok: v => Number.isInteger(v) && v >= 0 && v + NC(ctx.s, 1) <= 100 ? def.setC(ctx.s, 2, v) : false, bad: 'Up to 100 counters' }),
    },
    settings: { per: ctx => ({ title: 'How many in a row? (1 to 20)', value: ctx.s.per, ok: v => Number.isInteger(v) && v >= 1 && v <= 20 ? void (ctx.s.per = v) : false }) },
    setN(s, v) { while (s.it.length < v) s.it.push({ id: s.nid++, c: s.paint }); while (s.it.length > v) { const x = s.it.pop(); delete s.col[x.id]; } },
    setC(s, c, v) {
      let k = NC(s, c);
      while (k < v) { s.it.push({ id: s.nid++, c }); k++; }
      for (let i = s.it.length - 1; i >= 0 && k > v; i--) if (s.it[i].c === c) { delete s.col[s.it[i].id]; s.it.splice(i, 1); k--; }
      s.two = true;
    },
    extras(ctx) {
      const s = ctx.s;
      return `<div class="wy-seg" role="group" aria-label="New counters are">` + [[1, '#e53935', 'Red'], [2, '#fdd835', 'Yellow']].map(([p, c, l]) => `<button type="button" data-paint="${p}" aria-pressed="${s.paint === p}" title="New counters are ${l.toLowerCase()}" aria-label="New counters are ${l.toLowerCase()}"><i class="wy-sh" style="--sw:${c};border-radius:50%"></i></button>`).join('') + '</div>' +
        `<span class="wy-set small">In a row <button type="button" data-f="per" title="How many in a row" aria-label="How many in a row: ${s.per}">${s.per}</button></span>`;
    },
    headClick(ctx, b) { if (b.dataset.paint) { ctx.s.paint = +b.dataset.paint; ctx.draw(); } },
    note(ctx) { const s = ctx.s, r = NC(s, 1), y = NC(s, 2); return (r && y && ctx.shown('n')) ? `<span class="w2-big">${r} red and ${y} yellow make ${r + y}</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, red: NC(s, 1), yellow: NC(s, 2), per: s.per, order: s.it.map(x => x.c).join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []);
      let g = `<rect class="w2-mat${ctx.sel && ctx.sel.mat ? ' hi' : ''}" data-mat="1" x="4" y="4" width="${G.W - 8}" height="${G.H - 8}" rx="18"/>`;
      for (let i = 0; i < G.per * G.rows; i++) { const [x, y] = G.at(i); g += `<circle class="ct-slot" cx="${x}" cy="${y}" r="${RR}"/>`; }
      s.it.forEach((it, i) => {
        const [x, y] = G.at(i), cc = s.col[it.id];
        g += `<g class="ct-ctr${sel.has(it.id) ? ' sel' : ''}" data-ctr="${it.id}"><rect class="w2-hit" x="${x - B / 2 + 4}" y="${y - B / 2 + 4}" width="${B - 8}" height="${B - 8}" rx="14"/>` +
          `<circle cx="${x}" cy="${y}" r="${RR}" class="ct-c${it.c}"${cc ? ` style="fill:${cc}"` : ''}/><ellipse class="tf-shine" cx="${x - 12}" cy="${y - 14}" rx="13" ry="8" transform="rotate(-30 ${x - 12} ${y - 14})"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.it.length} counters">${g}</svg>`;
      size(ctx, G.W, G.H);
      W2.stepHead(ctx, 'Counters', 'Take away 1 counter', 'Add 1 counter');
    },
    idx: (s, id) => s.it.findIndex(x => x.id === id),
    add(ctx) { const s = ctx.s; if (s.it.length >= 100) { ctx.toast('Up to 100 counters'); return false; } s.it.push({ id: s.nid++, c: s.paint }); },
    takeLast(ctx) { const s = ctx.s; if (!s.it.length) { ctx.toast('There are no counters to take away'); return false; } delete s.col[s.it.pop().id]; },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    flip(ctx, ids) { const s = ctx.s; s.it.forEach(x => { if (ids.includes(x.id)) { x.c = 3 - x.c; delete s.col[x.id]; } }); s.two = true; },
    move(ctx, id, j) { const s = ctx.s, i = this.idx(s, id); if (i < 0 || i === j) return false; const [x] = s.it.splice(i, 1); s.it.splice(j, 0, x); },
    parts: '[data-ctr]',
    partLabel: (ctx, el) => { const it = ctx.s.it.find(x => x.id === +el.dataset.ctr); return it ? (it.c === 2 ? 'Yellow counter' : 'Red counter') : 'Counter'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-ctr]'); return c ? 'c' + c.dataset.ctr : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    ctrActs(ctx, ref) {
      const s = ctx.s, it = s.it.find(x => x.id === ref.id); if (!it) return null; ctx.sel = { ids: [it.id] };
      return { title: it.c === 2 ? 'Yellow counter' : 'Red counter', acts: [
        { id: 'flip', ic: 'reset', label: `Flip to ${word(3 - it.c)}`, hint: 'Two colours show two numbers', pri: true, run: () => this.flip(ctx, [it.id]) },
        W2.colAct(() => s.col[it.id] || null, x => this.setCol(ctx, 'c' + it.id, x), 'Pick any colour for this counter'),
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or drag it off the mat', close: true, run: () => this.take(ctx, [it.id]) }] };
    },
    matActs(ctx) {
      const s = ctx.s; ctx.sel = { mat: true };
      return { title: W2.plural(s.it.length, 'counter'), acts: [
        { id: 'add', ic: 'plus', label: 'Add 1 counter', hint: 'Or tap + at the top', pri: true, dis: s.it.length >= 100, why: 'Up to 100 counters', run: () => this.add(ctx) },
        { id: 'flipall', ic: 'reset', label: 'Flip them all', hint: 'Red ones turn yellow, yellow ones red', dis: !s.it.length, why: 'There are no counters', run: () => this.flip(ctx, s.it.map(x => x.id)) },
        { id: 'line', ic: 'split', label: s.per === 5 ? 'Line up in rows of 10' : 'Line up in rows of 5', hint: 'Or change "In a row" at the top', run: () => { s.per = s.per === 5 ? 10 : 5; } },
        { id: 'sort', ic: 'join', label: 'Put the colours together', hint: 'Red ones first, then yellow', dis: !s.it.length, why: 'There are no counters', run: () => { s.it.sort((a, b) => a.c - b.c); } }] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; if (ref.gone) return null; ref.ids = ref.ids.filter(i => s.it.some(x => x.id === i)); if (!ref.ids.length) return null;
      ctx.sel = { ids: ref.ids };
      return { title: `${W2.plural(ref.ids.length, 'counter')} circled`, acts: [
        { id: 'flip', ic: 'reset', label: 'Flip them', hint: 'Red ones turn yellow, yellow ones red', pri: true, run: () => this.flip(ctx, ref.ids) },
        W2.colAct(() => s.col[ref.ids[0]] || null, x => ref.ids.forEach(i => this.setCol(ctx, 'c' + i, x)), 'Show this group in one colour', 'Colour them'),
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled counters', close: true, run: () => { this.take(ctx, ref.ids); ref.gone = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]');
      if (c) { const ref = { id: +c.dataset.ctr }; ctx.sel = { ids: [ref.id] }; ctx.draw(); return ctx.bubble(at, () => this.ctrActs(ctx, ref)); }
      if (el.closest && el.closest('svg')) { ctx.sel = { mat: true }; ctx.draw(); return ctx.bubble(at, () => this.matActs(ctx)); }
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (b) ctx.act(() => +b.dataset.d > 0 ? this.add(ctx) : this.takeLast(ctx)); });
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); return c ? { id: +c.dataset.ctr } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.id}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => { const s = ctx.s, j = slotAt(s, geo(s), p[0], p[1]); return j < 0 ? { text: 'Take it away' } : j === this.idx(s, ref.id) ? null : { text: 'Move here', go: true }; },
        drop: (ref, p) => { const s = ctx.s, j = slotAt(s, geo(s), p[0], p[1]); if (j < 0) return ctx.act(() => this.take(ctx, [ref.id])); ctx.act(() => this.move(ctx, ref.id, j)); },
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.it.forEach((it, i) => { const [x, y] = G.at(i), inn = W1.inRect(r, x, y); const el = v.box.querySelector(`[data-ctr="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    ctrC(ctx, i) { const G = geo(ctx.s), [x, y] = G.at(clamp(i, 0, Math.max(0, ctx.s.it.length - 1))); return P2S(ctx, x, y); },
    help: [
      { demo: 'tap', say: 'Tap a counter to flip it red or yellow.', show: ctx => ({ tap: true, pts: [def.ctrC(ctx, 0)] }) },
      { demo: 'circle', say: 'Draw a ring around some counters to flip or colour them all.', show: ctx => { const G = geo(ctx.s); return { pts: ellipse(ctx, X0 + B * 1.5, Y0 + B / 2, B * 1.7, B * 0.7) }; } },
      { demo: 'drag', say: 'Drag a counter to move it. Drag it off the mat to take it away.', show: ctx => ({ pts: [def.ctrC(ctx, 0), def.ctrC(ctx, 1), def.ctrC(ctx, 2)] }) },
      { demo: 'step', say: 'Tap + or − at the top to add or take away 1 counter.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-head .wy-step[data-d="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many counters there are.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "How many? How do you know?" before showing the total: let students count, then tap the ?.',
      'Flip some counters to show a number in two parts: 5 is 3 red and 2 yellow.',
      'Line them up in rows of 5 or 10 (tap the mat) so students see 5 and 10 without counting one by one.',
      'Ring a group to flip or colour it in one move.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0); return R2S(ctx, x - B / 2, y - B / 2, B, B); }, say: 'Tap a counter to see what you can do.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, X0, Y0, Math.min(G.per, 3) * B, B); }, say: 'Fast way: draw a ring around counters to flip them all.', side: 'below' },
      HELPBTN],
    geo, NC,
  };
  TK.define(def);
})();
