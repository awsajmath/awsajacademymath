/* Kit tool: position (on, under, next to, in front of, behind, above, far from). Key and set-up keys as before:
   { k: 'position', obj: 'teddy' | 'ball' | 'cat' | 'car' | 'apple' | 'cup' ..., hide: true (the position word is ? until shown), color,
   spot: 'on' | 'under' | 'next' | 'front' | 'behind' | 'above' | 'far' (or the words: 'next to', 'in front of', ...: where it starts) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the picture to a place (it settles on the nearest place);
   tap a dashed circle = put it there; tap the table = put it on the table; tap the picture = show the word (tap again: ?).
   Under the picture: the position word (a "?" to show when hidden) and Say it. Behind the gear: Picture (which thing),
   Hide the word after each move / Show the word. Show steps: find the table, look at the thing, then the word. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { esc, NS, P2S, elC, HELPBTN, size } = TK.util;
  const W = 900, H = 600, TB = { x0: 300, x1: 640, top: 270, floor: 480 };
  // the places: where the object sits (x, y = its feet), its scale and whether it is drawn behind the table
  const SPOTS = {
    on: { x: 470, y: TB.top, s: 1, w: 'on' }, under: { x: 410, y: TB.floor, s: 0.9, w: 'under' }, next: { x: 760, y: TB.floor, s: 1, w: 'next to' },
    front: { x: 540, y: 570, s: 1.15, w: 'in front of' }, behind: { x: 560, y: 420, s: 0.75, back: true, w: 'behind' }, above: { x: 470, y: 150, s: 1, w: 'above' },
    far: { x: 110, y: TB.floor, s: 0.85, w: 'far from' },
  };
  const ORDER = ['on', 'under', 'next', 'front', 'behind', 'above', 'far'];
  const OBJS = ['teddy', 'ball', 'cat', 'car', 'apple', 'cup', 'fish', 'flower', 'star'];
  const nm = o => o === 'teddy' ? 'teddy' : String(o);
  const def = {
    key: 'position', title: 'Position', icon: '🧸', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-position',
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    // Tim, 13 Dec: one tool. Position opens Position scene (tk/placescene.js) with the same thing and place
    redirect(c) {
      if (!(window.AwsajTK.defs || {}).placescene) return null;
      // the word: spot / at, else the first position word in the label ("Position word: in front of"); with no word at all the
      // thing starts next to the table with no answer asked (18 Dec audit: every set-up without a spot opened as "next to")
      let w = String(c.spot || c.at || '').toLowerCase().trim();
      if (!w && c.label) { const m = String(c.label).toLowerCase().replace(/^[^:]*:/, '').match(/\b(in front of|next to|behind|under|below|above|on|in)\b/); if (m) w = m[0]; }
      if (w === 'below') w = 'under';
      if (w === 'in') return { k: 'placescene', scene: 'table', items: [[String(c.obj || 'teddy'), 'in', 'box']], ask: 'in', hide: c.hide !== false };
      const k = SPOTS[w] ? w : ORDER.find(x => SPOTS[x].w === w) || null, word = k ? SPOTS[k].w : 'next to';
      return { k: 'placescene', scene: 'table', items: [[String(c.obj || 'teddy'), word, 'table']], ask: k ? word : '', hide: c.hide !== false };
    },
    init(cfg) {
      const I = (window.AwsajTools2 || {}).ICON || {}, obj = I[String(cfg.obj || 'teddy').toLowerCase()] ? String(cfg.obj || 'teddy').toLowerCase() : 'teddy';
      const w = String(cfg.spot || cfg.at || '').toLowerCase().trim(), spot = SPOTS[w] ? w : ORDER.find(k => SPOTS[k].w === w) || 'next';
      return { obj, spot, hide: !!cfg.hide, colr: W2.colHex(cfg.color) || null, rev: cfg.hide ? {} : { w: true } };
    },
    read(ctx) { const s = ctx.s; return [{ k: 'w', label: `The ${nm(s.obj)} is … the table`, val: SPOTS[s.spot].w, big: true }]; },
    controls(ctx) {
      const s = ctx.s, I = (window.AwsajTools2 || {}).ICON || {};
      return [
        { t: 'btn', k: 'say', label: 'Say it: hear where it is', html: 'Say it', ic: 'speak', noUndo: true, run: () => this.say(ctx) },
        { t: 'seg', k: 'obj', label: 'Picture', val: s.obj, opt: true, opts: OBJS.filter(o => I[o]).map(o => [o, o]), pick: v => { s.obj = v; } },
        { t: 'seg', k: 'hide', label: 'The word', val: s.hide ? 1 : 0, opt: true, opts: [[0, 'Shows'], [1, '? after each move']], pick: v => { s.hide = !!+v; s.rev.w = !s.hide; if (s.hide) s.all = false; } },
      ];
    },
    say(ctx) { const s = ctx.s; ctx.toast(s.hide && !ctx.shown('w') ? `Where is the ${nm(s.obj)}? Say it, then tap the ? to check.` : `The ${nm(s.obj)} is ${SPOTS[s.spot].w} the table.`); },
    // what the model shows (tools_touch_test): the position word when it shows (no numbers)
    shows(ctx) { return ctx.shown('w') ? [SPOTS[ctx.s.spot].w] : []; },
    // Show steps: find the table (lit), look at the thing (lit), then the word (both lit)
    steps(ctx) {
      const s = ctx.s, p = SPOTS[s.spot], T = '[data-table] > rect', O = '[data-obj] > rect';
      return [{ say: 'Find the table.', hi: T, run: S => { S.rev.w = false; } },
        { say: `Now look at the ${nm(s.obj)}.`, hi: O, run: S => { S.rev.w = false; } },
        { say: `The ${nm(s.obj)} is ${p.w} the table.`, hi: [O, T], run: S => { S.rev.w = true; } }];
    },
    summary: ctx => { const s = ctx.s; return { obj: s.obj, spot: s.spot, word: SPOTS[s.spot].w, hide: s.hide, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    objSVG(ctx, x, y, sc) {
      const s = ctx.s, I = (window.AwsajTools2 || {}).ICON || {}, f = I[s.obj] || I.teddy, size0 = 170 * sc;
      const fill = s.col.o || s.colr || W2.COLN[W2.KIND_COL[s.obj] || 'brown'] || '#9c6b3f';
      return `<g data-obj="1" class="w4-pos${(ctx.sel || {}).obj ? ' sel' : ''}"><rect class="w2-hit" x="${x - size0 / 2 - 8}" y="${y - size0 - 8}" width="${size0 + 16}" height="${size0 + 16}" rx="18"/>` +
        `<svg class="w2-pic" x="${x - size0 / 2}" y="${y - size0}" width="${size0}" height="${size0}" viewBox="0 0 100 100" overflow="visible">${f ? f(fill) : ''}</svg></g>`;
    },
    table(ctx) {
      const c = ctx.s.col.t, st = c ? ` style="fill:${c}"` : '', hi = (ctx.sel || {}).table ? ' hi' : '';
      return `<g data-table="1"><rect class="w4-top${hi}" x="${TB.x0}" y="${TB.top}" width="${TB.x1 - TB.x0}" height="26" rx="6"${st}/>` +
        `<rect class="w4-leg" x="${TB.x0 + 14}" y="${TB.top + 26}" width="24" height="${TB.floor - TB.top - 26}"${st}/><rect class="w4-leg" x="${TB.x1 - 38}" y="${TB.top + 26}" width="24" height="${TB.floor - TB.top - 26}"${st}/></g>`;
    },
    draw(ctx) {
      const { s, v } = ctx, sp = SPOTS[s.spot], sel = ctx.sel || {};
      let g = `<rect class="w4-sky" x="0" y="0" width="${W}" height="${TB.floor}"/><rect class="w4-floor" x="0" y="${TB.floor}" width="${W}" height="${H - TB.floor}"/>`;
      ORDER.forEach(k => { if (k === s.spot) return; const p = SPOTS[k], r = 34 * p.s + 6;
        g += `<g data-spot="${k}"><circle class="w4-spot${sel.spot === k ? ' hi' : ''}" cx="${p.x}" cy="${p.y - 70 * p.s}" r="${Math.max(r, 32)}"/></g>`; });
      const o = this.objSVG(ctx, sp.x, sp.y, sp.s), t = this.table(ctx);
      g += sp.back ? o + t : t + o;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="A ${esc(nm(s.obj))} and a table">${g}</svg>`;
      size(ctx, W, H);
    },
    put(ctx, k) { const s = ctx.s; if (s.spot === k) return false; s.spot = k; if (s.hide) s.rev.w = false; },
    nearest(p) { let best = null, bd = 1e9; ORDER.forEach(k => { const q = SPOTS[k], d = Math.hypot(p[0] - q.x, p[1] - (q.y - 70 * q.s)); if (d < bd) { bd = d; best = k; } }); return best; },
    parts: '[data-obj], [data-spot], [data-table]',
    partLabel: (ctx, el) => el.dataset.obj ? 'The ' + nm(ctx.s.obj) : el.dataset.spot ? 'A place' : 'The table',
    part(ctx, el) { const o = el.closest && el.closest('.wyt [data-obj], .wyt [data-table]'); return o ? (o.dataset.obj ? 'o' : 't') : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'o' && id !== 't') return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a dashed circle puts the picture there, the table puts it on the table, the
    // picture shows its word (tap again: the word is ? again)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const o = el.closest && el.closest('[data-obj]'), sp = el.closest && el.closest('[data-spot]'), t = el.closest && el.closest('[data-table]');
      if (sp) return ctx.act(() => this.put(ctx, sp.dataset.spot));
      if (t) { if (s.spot === 'on') return this.say(ctx); return ctx.act(() => this.put(ctx, 'on')); }
      if (o) { const on = ctx.shown('w'); ctx.act(() => { s.rev.w = !on; if (on) s.all = false; }); if (!on) this.say(ctx); }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => el.closest && el.closest('[data-obj]') ? { o: 1 } : null,
        over: (ref, p) => { const k = this.nearest(p); v.box.querySelectorAll('.w4-spot').forEach(c => c.classList.toggle('hi', c.parentNode.dataset.spot === k)); return { text: ctx.s.hide && !ctx.shown('w') ? 'Put it here' : SPOTS[k].w + ' the table', go: true }; },
        drop: (ref, p) => { const k = this.nearest(p); if (!ctx.act(() => this.put(ctx, k))) ctx.draw(); },
        noRing: () => true,
      });
    },
    spotC(ctx, k) { const p = SPOTS[k]; return P2S(ctx, p.x, p.y - 70 * p.s); },
    help: [
      { demo: 'drag', say: 'Drag the picture to a new place.', show: ctx => ({ pts: [def.spotC(ctx, ctx.s.spot), def.spotC(ctx, ctx.s.spot === 'on' ? 'next' : 'on')] }) },
      { demo: 'tap', say: 'Tap a dashed circle to put the picture there.', show: ctx => ({ tap: true, pts: [def.spotC(ctx, ctx.s.spot === 'above' ? 'far' : 'above')] }) },
      { demo: 'tap', say: 'Tap the table to put the picture on it.', show: ctx => ({ tap: true, pts: [P2S(ctx, (TB.x0 + TB.x1) / 2, TB.top + 12)] }) },
      { demo: 'field', say: 'Say where it is. Tap the ? to check the word.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="w"]')] }) },
    ],
    tips: ['Move the picture and ask "Where is the teddy?" Students answer in a full sentence.',
      'In the gear, set the word to ? after each move, so students say it first; tap the ? to check.',
      'In front of and behind: the picture grows or hides behind the table, like real life.',
      'Ask a student to give directions: "Put the ball under the table."'],
    coach: [
      { at: ctx => { const p = def.spotC(ctx, ctx.s.spot); return p && { left: p[0] - 50, top: p[1] - 60, right: p[0] + 50, bottom: p[1] + 60, width: 100, height: 120 }; }, say: 'Drag the picture to a new place.', side: 'left' },
      { at: ctx => { const p = def.spotC(ctx, 'above'); return p && { left: p[0] - 36, top: p[1] - 36, right: p[0] + 36, bottom: p[1] + 36, width: 72, height: 72 }; }, say: 'Tap a dashed circle to put it there.', side: 'right' },
      HELPBTN],
    SPOTS,
  };
  TK.define(def);
})();
