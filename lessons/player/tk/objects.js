/* Kit tool: objects (Picture counters). Key and set-up keys as before: { k: 'objects', kind, n, color, size: 'small' } or
   { k: 'objects', items: [{ kind, n, color, size }] } (kinds: apple, ball, car, teddy, star, flower, fish, cup, spoon, cube, sock, leaf).
   With no set-up: a small mixed set. The 26-button wall is gone: the tray (top) holds only the problem's pictures.
   Gestures: drag a picture from the tray onto the mat = a new one; drag a picture on the mat to move it (into a sorting hoop),
   back to the tray or off the mat to take it away; ring pictures -> group bubble (count, colour, line up, take away); tap a
   picture -> bubble (copy, colour, bigger / smaller, take away); tap the mat -> bubble (line up, sorting hoops, take all away). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const W = 1000, TRAY = 132, BIG = 92, SMALL = 62, MAX = 60;
  const KW = { apple: 'apple', ball: 'ball', car: 'car', teddy: 'teddy', star: 'star', flower: 'flower', fish: 'fish', cup: 'cup', spoon: 'spoon', cube: 'cube', sock: 'sock', leaf: 'leaf' };
  const kindOf = k => KW[String(k || '').toLowerCase()] || 'ball';
  const colOf = (k, c) => W2.colHex(c) || W2.COLN[W2.KIND_COL[k] || 'red'];
  const pl = (n, k) => W2.plural(n, k === 'teddy' ? 'teddy' : k, k === 'teddy' ? 'teddies' : k === 'fish' ? 'fish' : k + 's');
  const HOOPS = [[260, 1], [740, 2]], HRX = 220;
  const H = s => Math.max(TRAY + 380, ...s.it.map(it => it.y + it.z / 2 + 20));
  const inHoop = (s, it) => { if (!s.hoops) return 0; const hy = TRAY + 30 + 160; for (const [hx, h] of HOOPS) if (((it.x - hx) / HRX) ** 2 + ((it.y - hy) / 150) ** 2 <= 1) return h; return 0; };
  function layout(s) { let x = 20, y = TRAY + 24, rowH = 0; s.it.forEach(it => { if (x + it.z > W - 20) { x = 20; y += rowH + 12; rowH = 0; } it.x = x + it.z / 2; it.y = y + it.z / 2; x += it.z + 12; rowH = Math.max(rowH, it.z); }); }
  const def = {
    key: 'objects', title: 'Picture counters', icon: '🍎', place: 'split', kit: 'Counting', headH: 0, winId: 'p-objects',
    winW: (ctx, AW) => Math.min(AW * 0.58, 960),
    init(cfg) {
      const items = Array.isArray(cfg.items) ? cfg.items : cfg.n != null ? [{ kind: cfg.kind, n: cfg.n, color: cfg.color, size: cfg.size }] : cfg.kind ? [{ kind: cfg.kind, n: 5, color: cfg.color }] :
        [{ kind: 'apple', n: 2 }, { kind: 'ball', n: 2, color: 'blue' }, { kind: 'teddy', n: 1 }, { kind: 'ball', n: 1, color: 'yellow', size: 'small' }, { kind: 'apple', n: 1, size: 'small' }];
      const it = [], tray = []; let id = 0;
      items.forEach(o => { if (!o || typeof o !== 'object') return; const k = kindOf(o.kind), c = colOf(k, o.color), z = o.size === 'small' ? SMALL : BIG;
        if (!tray.some(t => t.k === k && t.c === c)) tray.push({ k, c });
        for (let i = 0; i < clamp(int(o.n, 1), 0, MAX - it.length); i++) it.push({ id: id++, k, c, z }); });
      if (!tray.length) tray.push({ k: 'apple', c: colOf('apple') });
      const s = { it, nid: id, tray: tray.slice(0, 8), hoops: !!cfg.hoops }; layout(s); return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.tray = s.tray || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, out = [], kinds = [...new Set(s.it.map(x => x.k))];
      if (kinds.length > 1 && kinds.length <= 3) kinds.forEach(k => out.push({ k: 'k_' + k, label: k[0].toUpperCase() + k.slice(1) + (k === 'fish' ? '' : k === 'teddy' ? '' : 's'), val: String(s.it.filter(x => x.k === k).length), small: true }));
      if (s.hoops) [1, 2].forEach(h => out.push({ k: 'h' + h, label: h === 1 ? 'Red hoop' : 'Blue hoop', val: String(s.it.filter(x => inHoop(s, x) === h).length), small: true }));
      out.push({ k: 'n', label: 'How many?', val: String(s.it.length), big: true });
      return out;
    },
    edit: { n: ctx => ({ title: `How many? (0 to ${MAX})`, value: ctx.s.it.length, ok: v => Number.isInteger(v) && v >= 0 && v <= MAX ? def.setN(ctx, v) : false }) },
    setN(ctx, v) { const s = ctx.s, t = s.it.length ? s.it[s.it.length - 1] : { k: s.tray[0].k, c: s.tray[0].c, z: BIG }; while (s.it.length > v) delete s.col[s.it.pop().id]; while (s.it.length < v) this.add(ctx, t.k, t.c, t.z); },
    extras(ctx) { return `<div class="wy-seg" role="group" aria-label="Sorting hoops"><button type="button" data-hoops="1" aria-pressed="${!!ctx.s.hoops}" title="Sorting hoops" aria-label="Sorting hoops">${TK.util.icon('hoops')}<span>Hoops</span></button></div>`; },
    headClick(ctx, b) { if (b.dataset.hoops) ctx.act(() => { ctx.s.hoops = !ctx.s.hoops; }); },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, kinds: s.it.map(x => x.k), hoops: s.hoops, inHoops: s.it.map(x => inHoop(s, x)), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = new Set(ctx.sel && ctx.sel.ids || []), hh = H(s);
      let g = `<rect class="w2-tray${ctx.sel && ctx.sel.tray != null ? ' hi' : ''}" x="6" y="6" width="${W - 12}" height="${TRAY - 12}" rx="18"/>` +
        `<rect class="w2-mat${ctx.sel && ctx.sel.mat ? ' hi' : ''}" data-mat="1" x="6" y="${TRAY + 6}" width="${W - 12}" height="${hh - TRAY - 12}" rx="18"/>`;
      s.tray.forEach((t, i) => { const x = 24 + i * 118; g += `<g data-tray="${i}"><rect class="w2-hit" x="${x - 6}" y="14" width="${BIG + 12}" height="${BIG + 12}" rx="14"/>${W2.pic(t.k, t.c, x, 20, BIG)}</g>`; });
      if (s.tray.length < 7) { const x = 24 + s.tray.length * 118; g += `<g data-trayadd="1" class="ob-add"><rect class="w2-hit" x="${x - 6}" y="14" width="${BIG + 12}" height="${BIG + 12}" rx="14"/>` +
        `<rect x="${x}" y="20" width="${BIG}" height="${BIG}" rx="14" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="8 6" opacity=".6"/>` +
        `<path d="M${x + BIG / 2} ${20 + 24}v${BIG - 48}M${x + 24} ${20 + BIG / 2}h${BIG - 48}" stroke="currentColor" stroke-width="7" stroke-linecap="round"/></g>`; }
      if (s.tray.length < 7) g += `<text class="w2-lab w2-tag" x="${W - 24}" y="40" font-size="30" text-anchor="end">Tray</text>`;
      if (s.hoops) HOOPS.forEach(([hx, h]) => { g += `<ellipse class="ob-hoop h${h}" cx="${hx}" cy="${TRAY + 190}" rx="${HRX}" ry="150"/>`; });
      s.it.forEach(it => {
        g += `<g class="ob-it${sel.has(it.id) ? ' sel' : ''}" data-it="${it.id}"><rect class="w2-hit" x="${it.x - it.z / 2 - 4}" y="${it.y - it.z / 2 - 4}" width="${it.z + 8}" height="${it.z + 8}" rx="14"/>${W2.pic(it.k, s.col[it.id] || it.c, it.x - it.z / 2, it.y - it.z / 2, it.z)}</g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="${s.it.length} pictures">${g}</svg>`;
      size(ctx, W, hh);
    },
    add(ctx, k, c, z, x, y) {
      const s = ctx.s; if (s.it.length >= MAX) { ctx.toast(`Up to ${MAX} pictures`); return false; }
      const it = { id: s.nid++, k, c, z: z || BIG, x, y }; s.it.push(it);
      if (x == null) { const last = s.it.length - 1; let px = 20, py = TRAY + 24; for (let tries = 0; tries < 400; tries++) { const cx = px + it.z / 2, cy = py + it.z / 2; if (!s.it.some(o => o !== it && Math.abs(o.x - cx) < (o.z + it.z) / 2 + 6 && Math.abs(o.y - cy) < (o.z + it.z) / 2 + 6)) { it.x = cx; it.y = cy; break; } px += 40; if (px + it.z > W - 20) { px = 20; py += 40; } } void last; }
      return it;
    },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    parts: '[data-it], [data-tray], [data-trayadd]',
    partLabel: (ctx, el) => { if (el.dataset.trayadd) return 'Add a picture to the tray'; if (el.dataset.tray) { const t = ctx.s.tray[+el.dataset.tray]; return 'Tray: ' + (t ? t.k : 'picture'); } const it = ctx.s.it.find(x => x.id === +el.dataset.it); return it ? 'A ' + it.k : 'A picture'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-it]'); return c ? 'o' + c.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    itActs(ctx, ref) {
      const s = ctx.s, it = s.it.find(x => x.id === ref.id); if (!it) return null; ctx.sel = { ids: [it.id] };
      return { title: 'A ' + it.k, acts: [
        { id: 'copy', ic: 'plus', label: 'Add one more', hint: 'Or drag one from the tray', pri: true, run: () => this.add(ctx, it.k, s.col[it.id] || it.c, it.z) },
        W2.colAct(() => s.col[it.id] || null, c => this.setCol(ctx, 'o' + it.id, c), 'Colour this picture'),
        { id: 'size', ic: 'split', label: it.z > SMALL ? 'Make it small' : 'Make it big', hint: 'Sort by size: big and small', run: () => { it.z = it.z > SMALL ? SMALL : BIG; } },
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or drag it back to the tray', close: true, run: () => this.take(ctx, [it.id]) }] };
    },
    // picture chooser: every picture kind, tap one to add it to the tray (up to 7)
    chooser(ctx, at) {
      const s = ctx.s, kinds = W2.KINDS();
      const el = TK.popup(`<div class="wy-bt">Add a picture to the tray</div><div class="ob-pick">` +
        kinds.map(k => `<button type="button" data-k="${k}" aria-label="${k}" title="${k}"${s.tray.some(t => t.k === k) ? ' aria-pressed="true"' : ''}>` +
          `<svg viewBox="0 0 100 100" width="56" height="56" xmlns="${NS}">${W2.pic(k, colOf(k), 0, 0, 100)}</svg><span>${k}</span></button>`).join('') + `</div>`,
        at.getBoundingClientRect ? at.getBoundingClientRect() : at, 'wy-bub', 'below');
      el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Add a picture to the tray');
      el.addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (!b) return; const k = b.dataset.k;
        TK.closePops(); if (s.tray.some(t => t.k === k)) return ctx.toast('That picture is already in the tray');
        ctx.act(() => { if (s.tray.length >= 7) return false; s.tray.push({ k, c: colOf(k) }); }); });
    },
    trayActs(ctx, i) {
      const s = ctx.s, t = s.tray[i]; if (!t) return null; ctx.sel = { tray: i };
      return { title: 'A ' + t.k, acts: [
        { id: 'trayout', ic: 'minus', label: 'Take it out of the tray', hint: 'Pictures on the mat stay', dis: s.tray.length < 2, why: 'The tray needs one picture', close: true, run: () => { s.tray.splice(i, 1); } },
        { id: 'add', ic: 'plus', label: 'Put one on the mat', hint: 'Or drag it onto the mat', pri: true, run: () => this.add(ctx, t.k, t.c, BIG) },
        { id: 'add5', ic: 'plus', label: 'Put 5 on the mat', hint: 'Five at once', run: () => { for (let k = 0; k < 5; k++) if (this.add(ctx, t.k, t.c, BIG) === false) break; } }] };
    },
    matActs(ctx) {
      const s = ctx.s; ctx.sel = { mat: true };
      return { title: pl(s.it.length, 'picture'), acts: [
        { id: 'line', ic: 'split', label: 'Line them up', hint: 'In rows, easy to count', pri: true, dis: !s.it.length, why: 'The mat is empty', run: () => { s.it.sort((a, b) => (a.k > b.k) - (a.k < b.k) || b.z - a.z); layout(s); } },
        { id: 'hoops', ic: 'join', label: s.hoops ? 'Take the hoops away' : 'Sorting hoops', hint: 'Drag pictures into a hoop to sort them', run: () => { s.hoops = !s.hoops; } },
        { id: 'clear', ic: 'trash', label: 'Take them all away', hint: 'Empties the mat', dis: !s.it.length, why: 'The mat is empty', close: true, run: () => { s.it = []; s.col = {}; } }] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; if (ref.gone) return null; ref.ids = ref.ids.filter(i => s.it.some(x => x.id === i)); if (!ref.ids.length) return null; ctx.sel = { ids: ref.ids };
      return { title: `${pl(ref.ids.length, 'picture')} circled`, acts: [
        { id: 'line', ic: 'split', label: 'Line them up', hint: 'Puts them in a row to count', pri: true, run: () => { const g = s.it.filter(x => ref.ids.includes(x.id)), y0 = Math.min(...g.map(x => x.y)); let x = Math.max(20, Math.min(...g.map(x => x.x - x.z / 2))); g.forEach(o => { if (x + o.z > W - 20) x = 20; o.x = x + o.z / 2; o.y = y0; x += o.z + 10; }); } },
        W2.colAct(() => s.col[ref.ids[0]] || null, c => ref.ids.forEach(i => this.setCol(ctx, 'o' + i, c)), 'Show this group in one colour', 'Colour them'),
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled pictures', close: true, run: () => { this.take(ctx, ref.ids); ref.gone = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const it = el.closest && el.closest('[data-it]'), tr = el.closest && el.closest('[data-tray]');
      if (it) { const ref = { id: +it.dataset.it }; ctx.sel = { ids: [ref.id] }; ctx.draw(); return ctx.bubble(at, () => this.itActs(ctx, ref)); }
      if (el.closest && el.closest('[data-trayadd]')) return this.chooser(ctx, at);
      if (tr) { const i = +tr.dataset.tray; ctx.sel = { tray: i }; ctx.draw(); return ctx.bubble(at, () => this.trayActs(ctx, i)); }
      if (el.closest && el.closest('[data-mat]')) { ctx.sel = { mat: true }; ctx.draw(); return ctx.bubble(at, () => this.matActs(ctx)); }
    },
    mount(ctx) {
      const { v } = ctx;
      const where = p => p[0] < 0 || p[0] > W || p[1] < 0 || p[1] > H(ctx.s) ? 'off' : p[1] < TRAY ? 'tray' : 'mat';
      const fitX = (x, z) => clamp(x, 14 + z / 2, W - 14 - z / 2), fitY = (y, z) => Math.max(y, TRAY + 14 + z / 2);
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
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: r => { const s = ctx.s, ids = []; s.it.forEach(it => { const inn = W1.inRect(r, it.x, it.y); const el = v.box.querySelector(`[data-it="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    itC(ctx, i) { const it = ctx.s.it[clamp(i, 0, ctx.s.it.length - 1)]; return it ? P2S(ctx, it.x, it.y) : null; },
    trayC(ctx, i) { return P2S(ctx, 24 + i * 118 + BIG / 2, 20 + BIG / 2); },
    help: [
      { demo: 'drag', say: 'Drag a picture from the tray onto the mat.', show: ctx => ({ pts: [def.trayC(ctx, 0), P2S(ctx, 600, TRAY + 220)] }) },
      { demo: 'tap', say: 'Tap a picture to copy it, colour it or take it away.', show: ctx => ({ tap: true, pts: [def.itC(ctx, 0) || def.trayC(ctx, 0)] }) },
      { demo: 'circle', say: 'Draw a ring around pictures to count or colour them.', show: ctx => ({ pts: ellipse(ctx, 220, TRAY + 70, 210, 60) }) },
      { demo: 'drag', say: 'Tap the mat for sorting hoops. Drag pictures into a hoop.', show: ctx => ({ pts: [def.itC(ctx, 0), P2S(ctx, 740, TRAY + 190)] }) },
      { demo: 'field', say: 'Tap the ? to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask students to count by touching each picture once; "Line them up" (tap the mat) makes it easier.',
      'Ring a group to colour it, then ask "How many red? How many green? How many in all?"',
      'Sorting hoops: drag pictures into the red or blue hoop; the header counts each hoop.',
      'Make some pictures small (tap one) to sort by size.'],
    coach: [
      { at: ctx => R2S(ctx, 18, 14, BIG + 12, BIG + 12), say: 'Drag a picture from the tray onto the mat.', side: 'below' },
      { at: ctx => { const it = ctx.s.it[0]; return it ? R2S(ctx, it.x - it.z / 2, it.y - it.z / 2, it.z, it.z) : null; }, say: 'Tap a picture to see what you can do.', side: 'below' },
      HELPBTN],
    inHoop,
  };
  TK.define(def);
})();
