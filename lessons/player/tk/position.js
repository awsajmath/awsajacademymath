/* Kit tool: position (on, under, next to, in front of, behind, above, far from). Key and set-up keys as before:
   { k: 'position', obj: 'teddy' | 'ball' | 'cat' | 'car' | 'apple' | 'cup' ..., hide: true (the position word is ? until shown), color }.
   Gestures: drag the object to a place (it settles on the nearest place); tap the object -> bubble (on, under, next to, colour);
   tap a place (the dashed rings) -> bubble (put it here, say it, ...); tap the table -> its colour. Header: the position word. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { esc, NS, P2S, elC, HELPBTN, size } = TK.util;
  const W = 900, H = 600, TB = { x0: 300, x1: 640, top: 270, floor: 480 };
  // the places: where the object sits (x, y = its feet), its scale and whether it is drawn behind the table
  const SPOTS = {
    on: { x: 470, y: TB.top, s: 1, w: 'on' }, under: { x: 470, y: TB.floor, s: 0.9, w: 'under' }, next: { x: 760, y: TB.floor, s: 1, w: 'next to' },
    front: { x: 470, y: 570, s: 1.15, w: 'in front of' }, behind: { x: 470, y: 420, s: 0.75, back: true, w: 'behind' }, above: { x: 470, y: 150, s: 1, w: 'above' },
    far: { x: 110, y: TB.floor, s: 0.85, w: 'far from' },
  };
  const ORDER = ['on', 'under', 'next', 'front', 'behind', 'above', 'far'];
  const OBJS = ['teddy', 'ball', 'cat', 'car', 'apple', 'cup', 'fish', 'flower', 'star'];
  const nm = o => o === 'teddy' ? 'teddy' : String(o);
  const def = {
    key: 'position', title: 'Position', icon: '🧸', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-position',
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    init(cfg) {
      const I = (window.AwsajTools2 || {}).ICON || {}, obj = I[String(cfg.obj || 'teddy').toLowerCase()] ? String(cfg.obj).toLowerCase() : 'teddy';
      return { obj, spot: 'next', hide: !!cfg.hide, colr: W2.colHex(cfg.color) || null, rev: cfg.hide ? {} : { w: true } };
    },
    read(ctx) { const s = ctx.s; return [{ k: 'w', label: `The ${nm(s.obj)} is … the table`, val: SPOTS[s.spot].w, big: true }]; },
    edit: { w: ctx => ({ title: 'Where is it?', value: ctx.s.spot, choice: ORDER.map(k => [k, SPOTS[k].w]), ok: v => { ctx.s.spot = v; } }) },
    settings: { obj: ctx => ({ title: 'Which picture?', value: ctx.s.obj, choice: OBJS.filter(o => ((window.AwsajTools2 || {}).ICON || {})[o]).map(o => [o, o]), ok: v => { ctx.s.obj = v; } }) },
    extras(ctx) { return `<span class="wy-set small">Picture <button type="button" data-f="obj" aria-label="Picture: ${esc(ctx.s.obj)}">${esc(ctx.s.obj)}</button></span>`; },
    note(ctx) { return ctx.shown('w') ? `<span class="w2-big">The ${esc(nm(ctx.s.obj))} is ${esc(SPOTS[ctx.s.spot].w)} the table.</span>` : ''; },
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
    objActs(ctx) {
      const s = ctx.s; ctx.sel = { obj: true };
      const go = (id, k, hint) => ({ id, ic: 'next', label: 'Put it ' + SPOTS[k].w + ' the table', hint, dis: s.spot === k, why: 'It is there now', run: () => this.put(ctx, k) });
      return { title: 'The ' + nm(s.obj), acts: [go('on', 'on', 'Or drag it onto the table'), go('under', 'under', 'Or drag it under the table'), go('next', 'next', 'Or drag it beside the table'),
        W2.colAct(() => s.col.o || null, c => this.setCol(ctx, 'o', c), 'Colour the ' + nm(s.obj))].map((a, i) => i === 0 && s.spot !== 'on' ? Object.assign(a, { pri: true }) : a) };
    },
    spotActs(ctx, k) {
      const s = ctx.s, p = SPOTS[k]; ctx.sel = { spot: k };
      return { title: s.hide && !ctx.shown('w') ? 'This place' : `${p.w} the table`, acts: [
        { id: 'put', ic: 'next', label: 'Put it here', hint: 'Or drag the ' + nm(s.obj) + ' here', pri: true, close: true, run: () => this.put(ctx, k) },
        { id: 'say', ic: 'chat', label: 'Say it', hint: 'Hear the position word', run: () => { ctx.toast(`The ${nm(s.obj)} is ${p.w} the table.`); return false; } },
        { id: 'hide', ic: s.hide ? 'eye' : 'eyeoff', label: s.hide ? 'Show the word' : 'Hide the word', hint: 'The word at the top is ? until shown', run: () => { s.hide = !s.hide; s.rev.w = !s.hide; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const o = el.closest && el.closest('[data-obj]'), sp = el.closest && el.closest('[data-spot]'), t = el.closest && el.closest('[data-table]');
      if (o) { ctx.sel = { obj: true }; ctx.draw(); return ctx.bubble(at, () => this.objActs(ctx)); }
      if (sp) { const k = sp.dataset.spot; ctx.sel = { spot: k }; ctx.draw(); return ctx.bubble(at, () => this.spotActs(ctx, k)); }
      if (t) { ctx.sel = { table: true }; ctx.draw(); return ctx.bubble(at, () => ({ title: 'The table', acts: [
        { id: 'on', ic: 'next', label: 'Put it on the table', hint: 'Or drag it onto the table', pri: true, dis: ctx.s.spot === 'on', why: 'It is there now', run: () => this.put(ctx, 'on') },
        { id: 'under', ic: 'next', label: 'Put it under the table', hint: 'Or drag it under', dis: ctx.s.spot === 'under', why: 'It is there now', run: () => this.put(ctx, 'under') },
        W2.colAct(() => ctx.s.col.t || null, c => this.setCol(ctx, 't', c), 'Colour the table')] })); }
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
      { demo: 'tap', say: 'Tap a dashed circle, then Put it here.', show: ctx => ({ tap: true, pts: [def.spotC(ctx, ctx.s.spot === 'above' ? 'far' : 'above')] }) },
      { demo: 'tap', say: 'Tap the picture to put it on, under or next to the table.', show: ctx => ({ tap: true, pts: [def.spotC(ctx, ctx.s.spot)] }) },
      { demo: 'field', say: 'Say where it is. Tap the ? to check the word.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="w"]')] }) },
    ],
    tips: ['Move the picture and ask "Where is the teddy?" Students answer in a full sentence.',
      'Keep the word ? (hide) so students say it first; tap ? to check.',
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
