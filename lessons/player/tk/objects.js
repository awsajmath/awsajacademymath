/* Kit tool: objects (Picture counters). Key and set-up keys as before: { k: 'objects', kind, n, color, size: 'small' } or
   { k: 'objects', items: [{ kind, n, color, size }] } (kinds: apple, ball, car, teddy, star, flower, fish, cup, spoon, cube, sock, leaf).
   With no set-up: a small mixed set. The tray (top) holds only the problem's pictures.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a picture in the tray = put one on the mat; tap the dashed
   + in the tray = a new kind of picture in the tray; tap a picture on the mat = pick it (tap it again: unpick); drag a
   picture from the tray onto the mat = a new one there; drag a picture on the mat to move it (into a sorting hoop), drag it
   back to the tray or off the mat to take it away. Under the picture: the readings ("How many?", and each kind, or each
   hoop when the hoops are on: "?" until tapped), the picked kind's − / + (the last one added when nothing is picked), Line them up, and for a picked
   picture Make it small / Make it big (Small / Big). Behind the gear: Sorting hoops, Take them all away. Show steps: count each kind,
   then all of them. The mat is as tall as the tool's room allows. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 800, TRAY = 116, TB = 92, TP = 106, BIG = 140, SMALL = 92, MAX = 60;
  const KW = { apple: 'apple', ball: 'ball', car: 'car', teddy: 'teddy', star: 'star', flower: 'flower', fish: 'fish', cup: 'cup', spoon: 'spoon', cube: 'cube', sock: 'sock', leaf: 'leaf' };
  const kindOf = k => KW[String(k || '').toLowerCase()] || 'ball';
  const colOf = (k, c) => W2.colHex(c) || W2.COLN[W2.KIND_COL[k] || 'red'];
  const HOOPS = [[208, 1], [592, 2]], HRX = 186, HRY = 150, HY = TRAY + 166;
  const nameP = k => k === 'teddy' ? 'Teddies' : k === 'fish' ? 'Fish' : k[0].toUpperCase() + k.slice(1) + 's';
  // the drawing's height: the pictures, the hoops, and the room's shape (the mat fills the tool: fluid 'both'); with no
  // hoops the mat is as short as one row of big pictures needs, so the pictures draw big (Tim, 4 Dec)
  const need = s => Math.max(TRAY + (s.hoops ? 340 : BIG + 52), ...s.it.map(it => it.y + it.z / 2 + 16));
  const H = (s, rm) => { const n = need(s); return rm && rm.w > 60 && rm.h > 60 ? Math.round(Math.max(n, Math.min(TRAY + 640, W * rm.h / rm.w))) : n; };
  const inHoop = (s, it) => { if (!s.hoops) return 0; for (const [hx, h] of HOOPS) if (((it.x - hx) / HRX) ** 2 + ((it.y - HY) / HRY) ** 2 <= 1) return h; return 0; };
  function layout(s) { let x = 20, y = TRAY + 20, rowH = 0; s.it.forEach(it => { if (x + it.z > W - 20) { x = 20; y += rowH + 12; rowH = 0; } it.x = x + it.z / 2; it.y = y + it.z / 2; x += it.z + 12; rowH = Math.max(rowH, it.z); }); }
  const def = {
    key: 'objects', title: 'Picture counters', icon: '🍎', place: 'split', kit: 'Counting', headH: 0, winId: 'p-objects', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.58, 900),
    init(cfg) {
      const items = Array.isArray(cfg.items) ? cfg.items : cfg.n != null ? [{ kind: cfg.kind, n: cfg.n, color: cfg.color, size: cfg.size }] : cfg.kind ? [{ kind: cfg.kind, n: 5, color: cfg.color }] :
        [{ kind: 'apple', n: 2 }, { kind: 'ball', n: 2, color: 'blue' }, { kind: 'teddy', n: 1 }, { kind: 'ball', n: 1, color: 'yellow', size: 'small' }, { kind: 'apple', n: 1, size: 'small' }];
      const it = [], tray = []; let id = 0;
      items.forEach(o => { if (!o || typeof o !== 'object') return; const k = kindOf(o.kind), c = colOf(k, o.color), z = o.size === 'small' ? SMALL : BIG;
        if (!tray.some(t => t.k === k && t.c === c)) tray.push({ k, c });
        for (let i = 0; i < clamp(int(o.n, 1), 0, MAX - it.length); i++) it.push({ id: id++, k, c, z }); });
      if (!tray.length) tray.push({ k: 'apple', c: colOf('apple') });
      const s = { it, nid: id, tray: tray.slice(0, 7), hoops: !!cfg.hoops }; layout(s); return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.tray = s.tray || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, out = [], kinds = [...new Set(s.it.map(x => x.k))];
      if (!s.hoops && kinds.length > 1 && kinds.length <= 3) kinds.forEach(k => out.push({ k: 'k_' + k, label: nameP(k), val: String(s.it.filter(x => x.k === k).length), small: true }));
      if (s.hoops) [1, 2].forEach(h => out.push({ k: 'h' + h, label: h === 1 ? 'Red hoop' : 'Blue hoop', val: String(s.it.filter(x => inHoop(s, x) === h).length), small: true }));
      out.push({ k: 'n', label: 'How many?', val: String(s.it.length), big: true });
      return out;
    },
    // what the model shows (tools_touch_test): the counts on show (the pictures are counted, never written)
    shows(ctx) { return def.read(ctx).filter(r => ctx.shown(r.k)).map(r => r.val); },
    // Show steps: count the pictures one at a time (a few at a time when there are many), kind by kind, each lit, with the
    // count so far; the last step is how many in all
    steps(ctx) {
      const s = ctx.s, n = s.it.length; if (!n) return [];
      const kinds = [...new Set(s.it.map(x => x.k))], each = !s.hoops && kinds.length > 1 && kinds.length <= 3 ? kinds : [];
      const one = k => k === 'teddy' ? 'teddy' : k, per = Math.max(1, Math.ceil(n / 10)), out = [];
      let at = 0;
      kinds.forEach(k => {
        const its = s.it.filter(x => x.k === k);
        for (let i = 0; i < its.length; i += per) {
          const e = Math.min(its.length, i + per), m = e - i, last = e === its.length, t0 = at; at += m;
          let say = `${m} ${m === 1 ? one(k) : nameP(k).toLowerCase()}: ${t0 ? `${t0} + ${m} = ${at}` : m}`;
          if (last && each.length) say += `. ${its.length} ${its.length === 1 ? one(k) : nameP(k).toLowerCase()}`;
          out.push({ say, hi: its.slice(i, e).map(x => `[data-it="${x.id}"]`), run: last && each.includes(k) ? S => { S.rev['k_' + k] = true; } : null });
        }
      });
      const L = out[out.length - 1], r0 = L.run;
      L.say += each.length ? `. ${each.map(k => s.it.filter(x => x.k === k).length).join(' + ')} = ${n} in all` : `. ${n} in all`;
      L.run = S => { if (r0) r0(S); S.rev.n = true; };
      return out;
    },
    // the picked picture's kind (the last one added when nothing is picked)
    cur(ctx) {
      const s = ctx.s, id = ctx.sel && ctx.sel.ids && ctx.sel.ids[0], it = s.it.find(x => x.id === id);
      if (it) return { k: it.k, c: it.c, z: it.z, it };
      const l = s.it[s.it.length - 1] || s.tray[0] || { k: 'apple', c: colOf('apple') }; return { k: l.k, c: l.c, z: l.z || BIG };
    },
    controls(ctx) {
      const s = ctx.s, C = this.cur(ctx), same = x => x.k === C.k && x.c === C.c, m = s.it.filter(same).length, keep = () => { if (C.it) ctx.sel = { ids: [C.it.id] }; };
      const ic = `<svg viewBox="0 0 100 100" width="44" height="44" xmlns="${NS}" aria-hidden="true">${W2.pic(C.k, C.c, 2, 2, 96)}</svg>`;
      return [
        { t: 'step', k: 'kind', label: nameP(C.k), val: m, html: ic, min: 0, max: MAX - (s.it.length - m),
          inc: () => { keep(); return this.add(ctx, C.k, C.c, C.z) ? undefined : false; },
          dec: () => { const l = [...s.it].reverse().find(x => same(x) && !(C.it && x.id === C.it.id)) || [...s.it].reverse().find(same); if (!l) return false; if (C.it && l.id === C.it.id) ctx.sel = null; else keep(); this.take(ctx, [l.id]); } },
        { t: 'btn', k: 'line', label: 'Line them up', html: 'Line up', ic: 'split', dis: !s.it.length, why: 'The mat is empty', run: () => { keep(); s.it.sort((a, b) => (a.k > b.k) - (a.k < b.k) || (a.c > b.c) - (a.c < b.c) || b.z - a.z); layout(s); } },
        C.it ? { t: 'btn', k: 'size', label: C.it.z > SMALL ? 'Make it small' : 'Make it big', html: C.it.z > SMALL ? 'Small' : 'Big', ic: C.it.z > SMALL ? 'minus' : 'plus', run: () => { keep(); C.it.z = C.it.z > SMALL ? SMALL : BIG; } } : null,
        { t: 'btn', k: 'hoops', label: 'Sorting hoops', ic: 'join', opt: true, on: !!s.hoops, run: () => { s.hoops = !s.hoops; } },
        { t: 'btn', k: 'clear', label: 'Take them all away', ic: 'trash', opt: true, dis: !s.it.length, why: 'The mat is empty', run: () => { s.it = []; s.col = {}; ctx.sel = null; } },
      ];
    },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, kinds: s.it.map(x => x.k), hoops: s.hoops, inHoops: s.it.map(x => inHoop(s, x)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = new Set(ctx.sel && ctx.sel.ids || []), hh = ctx._hh = H(s, ctx.room ? ctx.room() : null);
      let g = `<rect class="w2-tray" x="6" y="6" width="${W - 12}" height="${TRAY - 12}" rx="18"/>` +
        `<rect class="w2-mat" data-mat="1" x="6" y="${TRAY + 6}" width="${W - 12}" height="${hh - TRAY - 12}" rx="18"/>`;
      const ty = (TRAY - TB) / 2;
      s.tray.forEach((t, i) => { const x = 18 + i * TP; g += `<g data-tray="${i}"><rect class="w2-hit" x="${x - 6}" y="${ty - 6}" width="${TB + 12}" height="${TB + 12}" rx="14"/>${W2.pic(t.k, t.c, x, ty, TB)}</g>`; });
      if (s.tray.length < 7) { const x = 18 + s.tray.length * TP; g += `<g data-trayadd="1" class="ob-add"><rect class="w2-hit" x="${x - 6}" y="${ty - 6}" width="${TB + 12}" height="${TB + 12}" rx="14"/>` +
        `<rect x="${x}" y="${ty}" width="${TB}" height="${TB}" rx="14" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="8 6" opacity=".6"/>` +
        `<path d="M${x + TB / 2} ${ty + 24}v${TB - 48}M${x + 24} ${ty + TB / 2}h${TB - 48}" stroke="currentColor" stroke-width="7" stroke-linecap="round"/></g>`; }
      if (s.hoops) HOOPS.forEach(([hx, h]) => { g += `<ellipse class="ob-hoop h${h}" cx="${hx}" cy="${HY}" rx="${HRX}" ry="${HRY}"/>`; });
      s.it.forEach(it => {
        g += `<g class="ob-it${sel.has(it.id) ? ' sel' : ''}" data-it="${it.id}"><rect class="w2-hit${sel.has(it.id) ? ' hi' : ''}" x="${it.x - it.z / 2 - 4}" y="${it.y - it.z / 2 - 4}" width="${it.z + 8}" height="${it.z + 8}" rx="14"/>${W2.pic(it.k, s.col[it.id] || it.c, it.x - it.z / 2, it.y - it.z / 2, it.z)}</g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="${s.it.length} pictures">${g}</svg>`;
      size(ctx, W, hh);
    },
    add(ctx, k, c, z, x, y) {
      const s = ctx.s; if (s.it.length >= MAX) { ctx.toast(`Up to ${MAX} pictures`); return false; }
      const it = { id: s.nid++, k, c, z: z || BIG, x, y }; s.it.push(it);
      if (x == null) { const last = s.it.length - 1; let px = 20, py = TRAY + 20; for (let tries = 0; tries < 400; tries++) { const cx = px + it.z / 2, cy = py + it.z / 2; if (!s.it.some(o => o !== it && Math.abs(o.x - cx) < (o.z + it.z) / 2 + 6 && Math.abs(o.y - cy) < (o.z + it.z) / 2 + 6)) { it.x = cx; it.y = cy; break; } px += 40; if (px + it.z > W - 20) { px = 20; py += 40; } } void last; }
      return it;
    },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    parts: '[data-it], [data-tray], [data-trayadd]',
    partLabel: (ctx, el) => { if (el.dataset.trayadd) return 'Add a picture to the tray'; if (el.dataset.tray) { const t = ctx.s.tray[+el.dataset.tray]; return 'Tray: ' + (t ? t.k : 'picture'); } const it = ctx.s.it.find(x => x.id === +el.dataset.it); return it ? 'A ' + it.k : 'A picture'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? 'o' + c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // the next picture kind that is not in the tray yet
    nextKind(s) { return W2.KINDS().map(kindOf).find(k => !s.tray.some(t => t.k === k)); },
    // a tap acts at once (no pop-up): a tray picture puts one on the mat, the dashed + adds a kind to the tray, a picture
    // on the mat is picked (its − / + and size under the picture), the mat unpicks
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, it = el.closest && el.closest('[data-it]'), tr = el.closest && el.closest('[data-tray]');
      if (it) { const id = +it.dataset.it; ctx.sel = ctx.sel && ctx.sel.ids && ctx.sel.ids[0] === id ? null : { ids: [id] }; return ctx.draw(); }
      if (el.closest && el.closest('[data-trayadd]')) { const k = this.nextKind(s); if (!k || s.tray.length >= 7) return ctx.toast('The tray is full'); return ctx.act(() => { s.tray.push({ k, c: colOf(k) }); }); }
      if (tr) { const t = s.tray[+tr.dataset.tray]; if (!t) return; return ctx.act(() => { const o = this.add(ctx, t.k, t.c, BIG); if (!o) return false; ctx.sel = { ids: [o.id] }; }); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const { v } = ctx;
      const where = p => p[0] < 0 || p[0] > W || p[1] < 0 || p[1] > (ctx._hh || H(ctx.s)) ? 'off' : p[1] < TRAY ? 'tray' : 'mat';
      const fitX = (x, z) => clamp(x, 14 + z / 2, W - 14 - z / 2), fitY = (y, z) => clamp(y, TRAY + 14 + z / 2, (ctx._hh || H(ctx.s)) - 10 - z / 2);
      W1.gestures(ctx, {
        grab: el => { const it = el.closest && el.closest('[data-it]'), tr = el.closest && el.closest('[data-tray]'); return it ? { id: +it.dataset.it } : tr ? { tray: +tr.dataset.tray } : null; },
        lift: (ref, on) => { if (ref.id != null) { const el = v.box.querySelector(`[data-it="${ref.id}"]`); if (el) el.classList.toggle('sel', on); } },
        over: (ref, p) => { const w = where(p), s = ctx.s; v.box.querySelectorAll('.ob-hoop').forEach((e, i) => e.classList.toggle('hi', w === 'mat' && inHoop(s, { x: p[0], y: p[1] }) === i + 1));
          return ref.tray != null ? (w === 'mat' ? { text: 'Put it on the mat', go: true } : null) : w === 'mat' ? { text: s.hoops && inHoop(s, { x: p[0], y: p[1] }) ? 'Put it in the hoop' : 'Move it', go: true } : { text: 'Take it away' }; },
        drop: (ref, p) => {
          const w = where(p), s = ctx.s;
          if (ref.tray != null) { if (w !== 'mat') return ctx.draw(); const t = s.tray[ref.tray]; return ctx.act(() => this.add(ctx, t.k, t.c, BIG, fitX(p[0], BIG), fitY(p[1], BIG))); }
          if (w !== 'mat') return ctx.act(() => this.take(ctx, [ref.id]));
          ctx.act(() => { const it = s.it.find(x => x.id === ref.id); if (!it) return false; it.x = fitX(p[0], it.z); it.y = fitY(p[1], it.z); s.it.splice(s.it.indexOf(it), 1); s.it.push(it); });
        },
        noRing: () => true,
      });
    },
    itC(ctx, i) { const it = ctx.s.it[clamp(i, 0, ctx.s.it.length - 1)]; return it ? P2S(ctx, it.x, it.y) : null; },
    trayC(ctx, i) { return P2S(ctx, 18 + i * TP + TB / 2, TRAY / 2); },
    help: [
      { demo: 'tap', say: 'Tap a picture in the tray to put one on the mat.', show: ctx => ({ tap: true, pts: [def.trayC(ctx, 0)] }) },
      { demo: 'drag', say: 'Or drag a picture from the tray onto the mat.', show: ctx => ({ pts: [def.trayC(ctx, 0), P2S(ctx, 400, TRAY + 200)] }) },
      { demo: 'tap', say: 'Tap a picture on the mat, then use − and + under the picture.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 0) || def.trayC(ctx, 0)] }) },
      { demo: 'drag', say: 'Drag a picture back to the tray to take it away.', show: ctx => ({ pts: [def.itC(ctx, 0) || P2S(ctx, 400, TRAY + 200), def.trayC(ctx, 0)] }) },
      { demo: 'tap', say: 'The gear has sorting hoops. Drag pictures into a hoop.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask students to count by touching each picture once; Line them up makes it easier.',
      'Ask "How many apples? How many balls? How many in all?" before tapping each ?.',
      'Sorting hoops (the gear): drag pictures into the red or blue hoop; the readings count each hoop.',
      'Make some pictures small (tap one, then Make it small) to sort by size.'],
    coach: [
      { at: ctx => R2S(ctx, 12, (TRAY - TB) / 2 - 6, TB + 12, TB + 12), say: 'Tap or drag a picture from the tray onto the mat.', side: 'below' },
      { at: ctx => { const it = ctx.s.it[0]; return it ? R2S(ctx, it.x - it.z / 2, it.y - it.z / 2, it.z, it.z) : null; }, say: 'Tap a picture, then use − and + under the picture.', side: 'below' },
      HELPBTN],
    inHoop,
  };
  TK.define(def);
})();
