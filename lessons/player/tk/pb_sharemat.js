/* Kit tool: sharemat (Share and group: deal one by one, planned tool batch B). One tool for PK-3. Set-up keys:
     total (alias n; "?" = find the whole: the pile is a bag, deal from it and count), groups (plates, share and fair
     modes), each (alias size; group mode), mode ("share", the default; "group" or "groups"; "fair"), pairs (true: each
     share in one row, so the rows can be matched in pairs), start ([6, 4]: an uneven share to make fair), item (alias kind:
     "counter", the default; "sweet" is a counter; a picture kind such as "apple"), plate ("plate", "child", "box", "hoop"),
     answer, label.
   The lessons use { total, groups, mode: "share" } (+ answer, pairs, item, plate), { total, each, mode: "group" },
   { total, mode: "fair", pairs } (2 plates) and { mode: "fair", start, total, groups, item }; total 0 to 60 or "?",
   groups 1 to 37. Up to 100 objects and 40 plates.
   Share: tap the pile -> deal one (in turn, so the shares stay equal), one to each, or all; a remainder too small for one
   each is flagged "left over". Group: tap the pile -> make a group of `each` into a new hoop (or ring them). Fair: move
   objects between plates until every plate has the same. Gestures: drag an object to a plate, a hoop, or back to the
   pile; ring objects -> bubble; tap an object, a plate or the pile -> bubble. The header holds the numbers ("?" until
   tapped); the words under it build "12 shared between 4 is 3 each". */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, int, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const W = 1100, MAXT = 100, MAXG = 40;
  const PLN = { plate: ['plate', 'plates', 'Plates'], child: ['child', 'children', 'Children'], box: ['box', 'boxes', 'Boxes'], hoop: ['hoop', 'hoops', 'Hoops'] };
  const at = (s, c) => s.it.filter(x => x.loc === c);
  const pileN = s => at(s, -1).length;
  const nC = s => s.mode === 'group' ? s.hoops : s.G;
  const counts = s => Array.from({ length: nC(s) }, (_, i) => at(s, i).length);
  const onPlates = s => s.it.filter(x => x.loc >= 0).length;
  const gNum = () => W2.gradeNum(TK.util.grade());
  function geo(s) {
    const pn = s.mode === 'build' ? 0 : pileN(s), pz = pn <= 20 ? 52 : pn <= 50 ? 40 : 30, pcols = Math.floor((W - 60) / (pz + 8)), prow = Math.max(1, Math.ceil(pn / pcols));
    const pileH = s.mode === 'build' ? 170 : !pn && s.mode === 'fair' ? 90 : Math.max(150, prow * (pz + 8) + 56);
    const n = nC(s) + (s.mode === 'group' ? 1 : 0), rowsMode = s.pairs || s.mode === 'fair' && s.G <= 4;
    const cols = rowsMode ? 1 : n <= 4 ? Math.max(1, n) : n <= 6 ? 3 : n <= 12 ? 4 : n <= 24 ? 6 : 8, rows = Math.ceil(n / cols);
    const m = Math.max(1, ...counts(s), s.mode === 'group' ? s.E : Math.ceil((s.mode === 'build' ? 5 * s.G : s.T) / Math.max(1, s.G)));
    const pw = (W - 40) / cols - 20;
    let z, per, ph;
    if (rowsMode) { per = Math.max(1, m); z = clamp((pw - 150) / per - 6, 18, 64); ph = z + 40; }
    else { per = Math.min(5, m); const r = Math.ceil(m / per); z = clamp(Math.min((pw - 30) / per - 6, 56), 16, 56); ph = Math.max(r * (z + 6) + 40, 70); }
    const lab = 44, cells = []; let y = pileH + 24;
    for (let i = 0; i < n; i++) { const c = i % cols, r = Math.floor(i / cols); cells.push({ x: 20 + c * (pw + 20) + 10, y: y + r * (ph + lab + 16), w: pw, h: ph }); }
    const H = y + rows * (ph + lab + 16) + 10;
    return { pz, pcols, pileH, cells, z, per, rowsMode, H };
  }
  function posOf(s, Gm) {
    const pos = {};
    at(s, -1).forEach((x, i) => { pos[x.id] = { x: 30 + (i % Gm.pcols) * (Gm.pz + 8) + Gm.pz / 2, y: 50 + Math.floor(i / Gm.pcols) * (Gm.pz + 8) + Gm.pz / 2, z: Gm.pz }; });
    for (let c = 0; c < nC(s); c++) {
      const cell = Gm.cells[c], xs = at(s, c), x0 = cell.x + (Gm.rowsMode ? 120 : (cell.w - Math.min(Gm.per, Math.max(xs.length, 1)) * (Gm.z + 6)) / 2) + Gm.z / 2 + 3;
      xs.forEach((x, i) => { const col = Gm.rowsMode ? i : i % Gm.per, row = Gm.rowsMode ? 0 : Math.floor(i / Gm.per); pos[x.id] = { x: x0 + col * (Gm.z + 6), y: cell.y + 20 + Gm.z / 2 + row * (Gm.z + 6), z: Gm.z }; });
    }
    return pos;
  }
  const def = {
    key: 'sharemat', title: 'Share and group', icon: '🍽️', place: 'split', kit: 'Counting', headH: 0, winId: 'p-sharemat',
    winW: (ctx, AW) => Math.min(AW * 0.58, 1000),
    init(cfg) {
      let mode = String(cfg.mode || 'share').toLowerCase(); if (mode === 'groups') mode = 'group'; if (!['share', 'group', 'fair'].includes(mode)) mode = 'share';
      const tv = cfg.total != null ? cfg.total : cfg.n, start = Array.isArray(cfg.start) ? cfg.start.map(x => clamp(int(x, 0), 0, MAXT)) : null;
      let T = tv == null ? (start ? start.reduce((a, b) => a + b, 0) : 8) : int(tv, NaN), note = '';
      const q = String(tv).trim() === '?';
      if (q) mode = mode === 'share' ? 'build' : mode;
      if (!q && (!Number.isFinite(T) || T < 0)) T = 8;
      if (T > MAXT) { note = 'Too big for this tool: ' + T; T = 12; }
      let G = clamp(int(cfg.groups, start ? start.length : 2), 1, MAXG); if (int(cfg.groups, 0) > MAXG) note = `${cfg.groups} plates: showing ${MAXG}`;
      const E = clamp(int(cfg.each != null ? cfg.each : cfg.size, 2), 1, MAXT);
      const plate = PLN[cfg.plate] ? cfg.plate : mode === 'group' ? 'hoop' : 'plate';
      const s = { mode, T: q ? 0 : T, G, E, hoops: 0, kind: PB.kindOf(cfg.item || cfg.kind), plate, pairs: !!cfg.pairs, turn: 0, note, it: [], nid: 0,
        ans: cfg.answer != null && Number.isFinite(+cfg.answer) ? +cfg.answer : null, rev: {} };
      if (mode === 'fair') {
        const st = start && start.length ? start.slice(0, MAXG) : [Math.ceil(T * 0.7), T - Math.ceil(T * 0.7)];
        s.G = Math.max(st.length, cfg.groups ? G : st.length);
        st.forEach((n, c) => { for (let i = 0; i < n && s.it.length < MAXT; i++) s.it.push({ id: s.nid++, loc: c }); });
        while (s.it.length < T) s.it.push({ id: s.nid++, loc: -1 });
        s.T = s.it.length;
      } else if (mode !== 'build') for (let i = 0; i < s.T; i++) s.it.push({ id: s.nid++, loc: -1 });
      s.rev = { T: !q, G: true, E: true };
      return s;
    },
    fix(ctx) { const s = ctx.s; s.it = s.it || []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, P = PLN[s.plate], out = [], T = s.mode === 'build' ? onPlates(s) : s.T;
      if (s.mode === 'group') {
        out.push({ k: 'T', label: 'Total', val: String(T) }, { k: 'E', label: 'In each group', val: String(s.E) });
        out.push({ k: 'n', label: 'Groups', val: String(s.ans != null ? s.ans : Math.floor(T / s.E)), big: true });
        if (T % s.E) out.push({ k: 'r', label: 'Left over', val: String(T % s.E), small: true });
        return out;
      }
      if (s.mode === 'build') { const c = counts(s); out.push({ k: 'G', label: P[2], val: String(s.G) }, { k: 'e', label: 'Each', val: String(s.ans != null ? s.ans : Math.min(...c)) }, { k: 'T', label: 'Total', val: String(T), big: true }); return out; }
      out.push({ k: 'T', label: 'Total', val: String(T) }, { k: 'G', label: P[2], val: String(s.G) }, { k: 'e', label: 'Each', val: String(s.ans != null ? s.ans : Math.floor(T / s.G)), big: true });
      if (T % s.G) out.push({ k: 'r', label: 'Left over', val: String(T % s.G), small: true });
      return out;
    },
    edit: {
      T: ctx => ctx.s.mode === 'build' ? null : ({ title: `How many in all? (0 to ${MAXT})`, value: ctx.s.T, ok: v => Number.isInteger(v) && v >= 0 && v <= MAXT ? def.setT(ctx, v) : false }),
      G: ctx => ({ title: `How many ${PLN[ctx.s.plate][1]}? (1 to ${MAXG})`, value: ctx.s.G, ok: v => Number.isInteger(v) && v >= 1 && v <= MAXG ? def.setG(ctx, v) : false }),
      E: ctx => ({ title: `How many in each group? (1 to ${MAXT})`, value: ctx.s.E, ok: v => Number.isInteger(v) && v >= 1 && v <= MAXT ? def.setE(ctx, v) : false }),
    },
    setT(ctx, v) { const s = ctx.s; s.it = []; s.nid = 0; s.T = v; for (let i = 0; i < v; i++) s.it.push({ id: s.nid++, loc: -1 }); s.hoops = 0; s.turn = 0; s.ans = null; s.col = {}; },
    setG(ctx, v) { const s = ctx.s; s.G = v; s.it.forEach(x => { if (x.loc >= v) x.loc = -1; }); s.turn = 0; s.ans = null; },
    setE(ctx, v) { const s = ctx.s; s.E = v; s.it.forEach(x => { x.loc = -1; }); s.hoops = 0; s.ans = null; },
    note(ctx) {
      const s = ctx.s, c = counts(s), T = s.mode === 'build' ? onPlates(s) : s.T, left = pileN(s), P = PLN[s.plate], eq = c.length && c.every(x => x === c[0]);
      let t; const v = (k, x) => ctx.shown(k) ? x : '?';     // the answer in the words only once its header field shows
      if (s.mode === 'group') t = left >= s.E || (!s.hoops) ? `${s.hoops} ${s.hoops === 1 ? 'group' : 'groups'} of ${s.E} so far. ${left} left.` : `${T} makes <b>${v('n', s.hoops)}</b> groups of ${s.E}` + (left ? `, ${left} left over.` : '.') + (gNum() >= 3 ? ` ${T} ÷ ${s.E} = ${v('n', s.hoops)}` : '');
      else if (s.mode === 'fair') t = eq ? `Fair: <b>${v('e', c[0])}</b> each` + (left ? `, ${left} left over.` : '.') : `Not fair yet: ${c.join(' and ')}.`;
      else if (s.mode === 'build') t = `${s.G} ${P[1]}, <b>${eq ? c[0] : '?'}</b> each. Count them all: how many?`;
      else if (left < s.G && eq) t = `${T} shared between ${s.G} is <b>${v('e', c[0])}</b> each` + (left ? `, <b>${left}</b> left over.` : '.') + (gNum() >= 3 && !left ? ` ${T} ÷ ${s.G} = ${v('e', c[0])}` : '');
      else t = `Dealt ${onPlates(s)}. ${left} left in the pile.`;
      return (s.note ? `<span>${esc(s.note)}</span> ` : '') + `<span class="pb-words">${t}</span>`;
    },
    // moves
    dealOne(ctx) {
      const s = ctx.s;
      if (s.mode === 'build') { if (s.it.length >= MAXT) return false; s.it.push({ id: s.nid++, loc: s.turn }); s.turn = (s.turn + 1) % s.G; return true; }
      const p = at(s, -1); if (!p.length) return false;
      if (s.turn === 0 && p.length < s.G && s.mode === 'share') return false;
      const x = p[p.length - 1]; s.it.splice(s.it.indexOf(x), 1); x.loc = s.turn; s.it.push(x); s.turn = (s.turn + 1) % s.G; return true;
    },
    makeGroup(ctx) { const s = ctx.s, p = at(s, -1); if (p.length < s.E) return false; const h = s.hoops++; p.slice(-s.E).forEach(x => { s.it.splice(s.it.indexOf(x), 1); x.loc = h; s.it.push(x); }); return true; },
    moveTo(ctx, ids, c) {
      const s = ctx.s; if (s.mode === 'group' && c === s.hoops) s.hoops++;
      ids.forEach(i => { const x = s.it.find(o => o.id === i); if (!x) return; s.it.splice(s.it.indexOf(x), 1); x.loc = c; s.it.push(x); });
      if (s.mode === 'build') s.it = s.it.filter(x => x.loc >= 0);
      if (s.mode === 'group') this.tidy(s);
    },
    tidy(s) { const used = [...new Set(s.it.filter(x => x.loc >= 0).map(x => x.loc))].sort((a, b) => a - b); const map = {}; used.forEach((h, i) => { map[h] = i; }); s.it.forEach(x => { if (x.loc >= 0) x.loc = map[x.loc]; }); s.hoops = used.length; },
    fairMsg(ctx) { const c = counts(ctx.s); return c.every(x => x === c[0]) ? `Yes, it is fair: ${c[0]} each` : `Not fair: ${c.join(', ')}`; },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) {
        s.ansB = JSON.stringify({ it: s.it, hoops: s.hoops, turn: s.turn, nid: s.nid });
        if (s.mode === 'group') { s.it.forEach(x => { x.loc = -1; }); s.hoops = 0; while (this.makeGroup(ctx)); }
        else if (s.mode === 'fair') { const each = Math.floor(s.it.length / s.G); s.it.forEach((x, i) => { x.loc = i < each * s.G ? i % s.G : -1; }); }
        else if (s.mode === 'build') { if (s.ans != null && !onPlates(s)) for (let i = 0; i < s.ans * s.G; i++) this.dealOne(ctx); }
        else { s.it.forEach(x => { x.loc = -1; }); s.turn = 0; while (this.dealOne(ctx)); }
      } else if (s.ansB) { const b = JSON.parse(s.ansB); s.it = b.it; s.hoops = b.hoops; s.turn = b.turn; s.nid = b.nid; delete s.ansB; }
    },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, total: s.mode === 'build' ? onPlates(s) : s.T, pile: s.mode === 'build' ? null : pileN(s), plates: counts(s), G: s.G, E: s.E, hoops: s.hoops, plate: s.plate, kind: s.kind, pairs: s.pairs, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const s = ctx.s, Gm = geo(s), pos = posOf(s, Gm), sel = ctx.sel || {}, ids = new Set(sel.ids || []), P = PLN[s.plate];
      let g = `<rect class="w2-hit" x="0" y="0" width="${W}" height="${Gm.H}"/>`;
      g += `<rect class="pb-pile${sel.pile ? ' hi' : ''}" data-pile="1" x="10" y="10" width="${W - 20}" height="${Gm.pileH - 10}" rx="18"/>`;
      if (s.mode === 'build') g += `<g pointer-events="none"><path class="pm-cup" d="M${W / 2 - 80} 140Q${W / 2 - 110} 60 ${W / 2 - 40} 50L${W / 2 + 40} 50Q${W / 2 + 110} 60 ${W / 2 + 80} 140Z"/><text class="pm-cup-t" x="${W / 2}" y="104" font-size="28" text-anchor="middle">Bag</text></g>` +
        `<text class="w2-lab" x="30" y="40" font-size="22">Tap the bag to deal</text>`;
      else g += `<text class="w2-lab" x="${W - 30}" y="36" font-size="22" text-anchor="end">${pileN(s) ? 'Pile: ' + pileN(s) : 'The pile is empty'}</text>`;
      for (let c = 0; c < nC(s) + (s.mode === 'group' ? 1 : 0); c++) {
        const cell = Gm.cells[c], neu = s.mode === 'group' && c === s.hoops, cx = cell.x + cell.w / 2, fill = s.col['g' + c];
        const shape = s.plate === 'box' || Gm.rowsMode ? `<rect class="pb-plate box${s.plate === 'hoop' ? ' hoop' : ''}${neu ? ' hoopz' : ''}${sel.plate === c ? ' hi' : ''}" data-plate="${c}" x="${cell.x}" y="${cell.y}" width="${cell.w}" height="${cell.h}" rx="${Gm.rowsMode ? 24 : 10}"${fill ? ` style="${s.plate === 'hoop' ? 'stroke' : 'fill'}:${esc(fill)}"` : ''}/>`
          : `<ellipse class="pb-plate${s.plate === 'hoop' ? ' hoop' : ''}${neu ? ' hoopz' : ''}${sel.plate === c ? ' hi' : ''}" data-plate="${c}" cx="${cx}" cy="${cell.y + cell.h / 2}" rx="${cell.w / 2}" ry="${cell.h / 2 + 4}"${fill ? ` style="${s.plate === 'hoop' ? 'stroke' : 'fill'}:${esc(fill)}"` : ''}/>`;
        g += shape;
        if (s.plate === 'child' && !neu) g += Gm.rowsMode ? `<circle class="pb-head" cx="${cell.x + 80}" cy="${cell.y + cell.h / 2}" r="20"/>` : `<circle class="pb-head" cx="${cx}" cy="${cell.y - 2}" r="16"/>`;
        if (neu) g += `<text class="w2-lab" x="${cx}" y="${cell.y + cell.h / 2}" font-size="24" text-anchor="middle" dominant-baseline="middle">+ New group</text>`;
        else g += `<text class="pb-cnt" x="${Gm.rowsMode ? cell.x + 36 : cx}" y="${Gm.rowsMode ? cell.y + cell.h / 2 : cell.y + cell.h + 28}" font-size="34" text-anchor="middle" dominant-baseline="middle">${at(s, c).length}</text>`;
      }
      s.it.forEach(x => { const q = pos[x.id]; if (!q) return; g += `<g class="pb-it${ids.has(x.id) ? ' sel' : ''}" data-it="${x.id}"><rect class="w2-hit" x="${q.x - q.z / 2 - 3}" y="${q.y - q.z / 2 - 3}" width="${q.z + 6}" height="${q.z + 6}" rx="8"/>${PB.item(s.kind, q.x, q.y, q.z, s.col['o' + x.id])}</g>`; });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${Gm.H}" xmlns="${NS}" role="img" aria-label="Share and group: ${s.T} on ${nC(s)} ${esc(P[1])}">${g}</svg>`;
      size(ctx, W, Gm.H);
    },
    parts: '[data-it], [data-plate], [data-pile]',
    partLabel: (ctx, el) => el.dataset.pile ? 'The pile' : el.dataset.plate != null ? PLN[ctx.s.plate][0] + ' ' + (+el.dataset.plate + 1) : 'An object',
    part(ctx, el) { const o = el.closest && el.closest('.wyt [data-it]'); if (o) return 'o' + o.dataset.it; const p = el.closest && el.closest('.wyt [data-plate]'); return p ? 'g' + p.dataset.plate : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    pileActs(ctx) {
      const s = ctx.s, n = pileN(s); ctx.sel = { pile: true };
      if (s.mode === 'group') return { title: `Pile: ${n}`, acts: [
        { id: 'group', ic: 'join', label: `Make a group of ${s.E}`, hint: 'Into a new hoop. Or ring them', pri: true, dis: n < s.E, why: n ? `Only ${n} left: not enough for a group` : 'The pile is empty', run: () => { this.makeGroup(ctx); } },
        { id: 'all', ic: 'fwd', label: 'Make all the groups', hint: 'Until the pile is used up', dis: n < s.E, why: 'Not enough for a group', run: () => { while (this.makeGroup(ctx)); } },
        { id: 'back', ic: 'reset', label: 'Put them all back', hint: 'Every group back in the pile', dis: !s.hoops, why: 'No groups yet', run: () => { s.it.forEach(x => { x.loc = -1; }); s.hoops = 0; } }] };
      if (s.mode === 'fair') return { title: n ? `Pile: ${n}` : 'Is it fair?', acts: [
        { id: 'fair', ic: 'check', label: 'Is it fair?', hint: 'Does every plate have the same?', pri: true, run: () => { ctx.toast(this.fairMsg(ctx)); return false; } },
        { id: 'even', ic: 'split', label: 'Even them out', hint: 'Move one at a time to check', run: () => { const each = Math.floor(s.it.length / s.G); s.it.forEach((x, i) => { x.loc = i < each * s.G ? i % s.G : -1; }); } }] };
      const build = s.mode === 'build', stuck = !build && s.turn === 0 && n < s.G;
      return { title: build ? 'The bag' : `Pile: ${n}`, acts: [
        { id: 'one', ic: 'plus', label: 'Deal one', hint: `To the next ${PLN[s.plate][0]}. Or drag one`, pri: true, dis: !build && (!n || stuck), why: !n ? 'The pile is empty' : `Not enough for one each: ${n} left over`, run: () => { this.dealOne(ctx); } },
        { id: 'round', ic: 'fwd', label: 'One to each', hint: `${s.G} at once, one each`, dis: !build && (n < s.G - s.turn || stuck), why: 'Not enough for one each', run: () => { const k = s.G - s.turn; for (let i = 0; i < k; i++) this.dealOne(ctx); } },
        build ? { id: 'empty', ic: 'reset', label: 'Empty the plates', hint: 'Start the count again', dis: !onPlates(s), why: 'The plates are empty', run: () => { s.it = []; s.turn = 0; } }
          : { id: 'all', ic: 'jump', label: 'Deal them all', hint: 'One by one, until none are left', dis: !n || stuck, why: 'Nothing more to deal', run: () => { while (this.dealOne(ctx)); } },
        { id: 'fair', ic: 'check', label: 'Is it fair?', hint: 'Does every plate have the same?', run: () => { ctx.toast(this.fairMsg(ctx)); return false; } }] };
    },
    plateActs(ctx, c) {
      const s = ctx.s, P = PLN[s.plate]; ctx.sel = { plate: c };
      if (s.mode === 'group' && c === s.hoops) return { title: 'A new group', acts: [
        { id: 'group', ic: 'join', label: `Make a group of ${s.E}`, hint: 'From the pile. Or drag them here', pri: true, dis: pileN(s) < s.E, why: 'Not enough in the pile', close: true, run: () => { this.makeGroup(ctx); } },
        { id: 'one', ic: 'plus', label: 'Put one here', hint: 'Start a group one by one', dis: !pileN(s), why: 'The pile is empty', close: true, run: () => { this.moveTo(ctx, [at(s, -1).pop().id], c); } }] };
      const here = at(s, c), more = s.mode === 'build' || pileN(s) > 0;
      return { title: `${s.mode === 'group' ? 'Group' : P[0][0].toUpperCase() + P[0].slice(1)} ${c + 1}: ${here.length}`, acts: [
        { id: 'one', ic: 'plus', label: 'Put one here', hint: 'From the ' + (s.mode === 'build' ? 'bag' : 'pile') + '. Or drag one', pri: true, dis: !more, why: 'The pile is empty', run: () => { if (s.mode === 'build') s.it.push({ id: s.nid++, loc: c }); else this.moveTo(ctx, [at(s, -1).pop().id], c); } },
        { id: 'back', ic: 'minus', label: 'Take one back', hint: s.mode === 'build' ? 'Back into the bag' : 'Back to the pile', dis: !here.length, why: 'It is empty', run: () => { this.moveTo(ctx, [here[here.length - 1].id], -1); } },
        { id: 'give', ic: 'split', label: 'Give one away', hint: 'To the smallest share', dis: !here.length || nC(s) < 2, why: here.length ? 'Only one ' + P[0] : 'It is empty', run: () => { const cs = counts(s); let m = -1; cs.forEach((n, i) => { if (i !== c && (m < 0 || n < cs[m])) m = i; }); this.moveTo(ctx, [here[here.length - 1].id], m); } },
        W2.colAct(() => s.col['g' + c] || null, col => this.setCol(ctx, 'g' + c, col), 'Colour this ' + (s.mode === 'group' ? 'hoop' : P[0]))] };
    },
    itActs(ctx, i) {
      const s = ctx.s, x = s.it.find(o => o.id === i); if (!x) return null; ctx.sel = { ids: [i] };
      const nm = s.kind === 'counter' ? 'A counter' : 'A ' + s.kind;
      const acts = x.loc < 0 ? [{ id: 'deal', ic: 'fwd', label: 'Deal it', hint: 'To the next ' + (s.mode === 'group' ? 'group' : PLN[s.plate][0]) + '. Or drag it', pri: true, close: true, run: () => { this.moveTo(ctx, [i], s.mode === 'group' ? Math.max(0, s.hoops - 1) : s.turn); if (s.mode !== 'group') s.turn = (s.turn + 1) % s.G; } }]
        : [{ id: 'back', ic: 'minus', label: s.mode === 'build' ? 'Put it back in the bag' : 'Put it back in the pile', hint: 'Or drag it to the pile', pri: true, close: true, run: () => { this.moveTo(ctx, [i], -1); } },
          { id: 'next', ic: 'fwd', label: 'Move it to the next one', hint: 'Or drag it to another ' + (s.mode === 'group' ? 'hoop' : PLN[s.plate][0]), close: true, dis: nC(s) < 2, why: 'There is only one', run: () => { this.moveTo(ctx, [i], (x.loc + 1) % nC(s)); } }];
      acts.push(W2.colAct(() => s.col['o' + i] || null, c => this.setCol(ctx, 'o' + i, c), 'Colour this one'));
      return { title: nm, acts };
    },
    ringActs(ctx, ref) {
      const s = ctx.s; ref.ids = ref.ids.filter(i => s.it.some(x => x.id === i)); if (!ref.ids.length) return null; ctx.sel = { ids: ref.ids };
      const acts = [];
      if (s.mode === 'group') acts.push({ id: 'group', ic: 'join', label: 'Make them a group', hint: `A new hoop. Groups of ${s.E}?`, pri: true, close: true, run: () => { this.moveTo(ctx, ref.ids, s.hoops); } });
      acts.push({ id: 'back', ic: 'minus', label: s.mode === 'build' ? 'Put them back in the bag' : 'Put them back in the pile', hint: 'All the circled ones', pri: s.mode !== 'group', close: true, run: () => { this.moveTo(ctx, ref.ids, -1); } });
      acts.push(W2.colAct(() => s.col['o' + ref.ids[0]] || null, c => ref.ids.forEach(i => this.setCol(ctx, 'o' + i, c)), 'Show them in one colour', 'Colour them'));
      return { title: `${ref.ids.length} circled`, acts };
    },
    tap(ctx, el, at2) {
      TK.closePops();
      const c = k => el.closest && el.closest(k);
      if (c('[data-it]')) { const i = +c('[data-it]').dataset.it; ctx.sel = { ids: [i] }; ctx.draw(); return ctx.bubble(at2, () => this.itActs(ctx, i)); }
      if (c('[data-plate]')) { const i = +c('[data-plate]').dataset.plate; ctx.sel = { plate: i }; ctx.draw(); return ctx.bubble(at2, () => this.plateActs(ctx, i)); }
      if (c('[data-pile]')) { ctx.sel = { pile: true }; ctx.draw(); return ctx.bubble(at2, () => this.pileActs(ctx)); }
    },
    mount(ctx) {
      const where = p => { const s = ctx.s, Gm = geo(s); if (p[1] < Gm.pileH) return -1; for (let c = 0; c < Gm.cells.length; c++) { const q = Gm.cells[c]; if (p[0] >= q.x - 10 && p[0] <= q.x + q.w + 10 && p[1] >= q.y - 20 && p[1] <= q.y + q.h + 40) return c; } return null; };
      W1.gestures(ctx, {
        grab: el => { const o = el.closest && el.closest('[data-it]'); return o ? { id: +o.dataset.it } : null; },
        lift: (ref, on) => { const e = ctx.v.box.querySelector(`[data-it="${ref.id}"]`); if (e) e.classList.toggle('sel', on); },
        over: (ref, p) => { const w = where(p), s = ctx.s; ctx.v.box.querySelectorAll('.pb-plate').forEach(e => e.classList.toggle('hi', +e.dataset.plate === w)); ctx.v.box.querySelector('.pb-pile').classList.toggle('hi', w === -1);
          return w == null ? null : w === -1 ? { text: s.mode === 'build' ? 'Back in the bag' : 'Back to the pile', go: true } : { text: s.mode === 'group' && w === s.hoops ? 'Start a new group' : 'Put it here', go: true }; },
        drop: (ref, p) => { const w = where(p), x = ctx.s.it.find(o => o.id === ref.id); if (w == null || !x || x.loc === w) return ctx.draw(); ctx.act(() => { this.moveTo(ctx, [ref.id], w); }); },
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.ringActs(ctx, ref)); },
        inside: r => { const s = ctx.s, pos = posOf(s, geo(s)), ids = []; s.it.forEach(x => { const q = pos[x.id], inn = q && W1.inRect(r, q.x, q.y), el = ctx.v.box.querySelector(`[data-it="${x.id}"]`); if (el) el.classList.toggle('sel', !!inn); if (inn) ids.push(x.id); }); return ids; },
        good: ids => ctx.s.mode !== 'group' || ids.length === ctx.s.E,
      });
    },
    itC(ctx, loc) { const s = ctx.s, pos = posOf(s, geo(s)), x = s.it.find(o => o.loc === loc) || s.it[0]; return x ? P2S(ctx, pos[x.id].x, pos[x.id].y) : null; },
    plateC(ctx, c) { const q = geo(ctx.s).cells[c] || geo(ctx.s).cells[0]; return q ? P2S(ctx, q.x + q.w - 30, q.y + q.h / 2) : null; },
    pileC(ctx) { return P2S(ctx, W - 60, 60); },
    help: [
      { demo: 'tap', say: 'Tap the pile. Deal one at a time, one for each.', show: ctx => ({ tap: true, pts: [def.pileC(ctx)] }) },
      { demo: 'drag', say: 'Drag one onto a plate, or back to the pile.', show: ctx => ({ pts: [def.itC(ctx, -1) || def.pileC(ctx), def.plateC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a plate to put one here, take one back or give one away.', show: ctx => ({ tap: true, pts: [def.plateC(ctx, 0)] }) },
      { demo: 'circle', say: 'Draw a ring around some to group or colour them.', show: ctx => ({ pts: ellipse(ctx, 200, 80, 180, 50) }) },
      { demo: 'field', say: 'Tap a ? at the top to see the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button.q') || elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Deal one by one: "one for you, one for you". The shares are always equal; a remainder too small for one each is left over.',
      'Ask "Is it fair?" (tap the pile). Then count one plate: "12 shared between 4 is 3 each."',
      'Group: tap the pile to make a group of the number in each, until none are left; count the groups.',
      'Fair: move one at a time from the biggest share to the smallest until every plate has the same.'],
    coach: [
      { at: ctx => R2S(ctx, 10, 10, 300, 120), say: 'Tap the pile to deal one at a time.', side: 'below' },
      { at: ctx => { const p = def.plateC(ctx, 0); return p ? { left: p[0] - 60, top: p[1] - 40, right: p[0] + 20, bottom: p[1] + 40, width: 80, height: 80 } : null; }, say: 'Drag one onto a plate, or tap a plate.', side: 'below' },
      HELPBTN],
    geo, counts,
  };
  TK.define(def);
})();
