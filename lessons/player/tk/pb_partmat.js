/* Kit tool: partmat (Part-whole mat with counters, planned tool batch B). Set-up keys:
     whole, parts ([a, b]; any can be "?": worked out from the others, or answer / answers), kind ("counter", a picture
     kind such as "apple", or "ten": tens rods and ones for partitioning; a whole over 30 uses tens and ones too),
     start ("whole": every counter in the whole, the default; "parts": already split a and b), side (where the whole sits:
     "top", the default, "left", "right", "bottom"), hide ("part": the second part sits under a cup; "whole": the whole's
     number starts as "?"), facts (true: the four facts show), answer, label.
   The lessons use { whole, parts, start }, { whole, parts, start, hide: "part" }, { whole, parts, hide } and
   { whole, parts, kind: "ten", start } (whole 1 to 28).
   The counters stay on the mat: they only land in a circle (a drop anywhere else puts them back), and the whole's count is
   fixed (move, never add). Gestures: drag a counter into another circle; ring counters -> move them together; tap a counter
   -> bubble (move to a part / back, colour); tap a part -> bubble (move one or 5 here, back to the whole, cup); tap the whole
   -> bubble (make the problem's parts, slide back, colour). The header holds the parts and the whole ("?" until tapped);
   the sentence frame under it fills in. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, fmt, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const W = 1000, BASEH = 900, FACTH = 100;
  const GEO = {
    top: [[500, 215, 200], [240, 640, 165], [760, 640, 165]],
    bottom: [[500, 630, 180], [240, 200, 165], [760, 200, 165]],
    left: [[290, 440, 215], [760, 215, 160], [760, 650, 160]],
    right: [[710, 440, 215], [240, 215, 160], [240, 650, 160]],
  };
  const PNAME = { top: ['left part', 'right part'], bottom: ['left part', 'right part'], left: ['top part', 'bottom part'], right: ['top part', 'bottom part'] };
  const cname = (s, c) => c ? PNAME[s.side][c - 1] : 'whole';
  const sumAt = (s, c) => s.pc.filter(p => p.loc === c).reduce((a, p) => a + p.v, 0);
  const H = s => BASEH + (s.facts ? FACTH : 0);
  const noun = (s, n) => s.kind === 'ten' ? (n === 1 ? 'piece' : 'pieces') : s.kind === 'counter' ? (n === 1 ? 'counter' : 'counters') : (n === 1 ? s.kind : s.kind + 's');
  // where each piece sits: tens rods first, then ones / counters in rows of five, centred in its circle
  function place(s) {
    const pos = {};
    [0, 1, 2].forEach(c => {
      const [cx, cy, R] = GEO[s.side][c], ps = s.pc.filter(p => p.loc === c).sort((a, b) => b.v - a.v || a.id - b.id);
      const tens = ps.filter(p => p.v === 10), ones = ps.filter(p => p.v === 1);
      if (s.kind === 'ten') {
        const rows = Math.ceil(ones.length / 5), bw = tens.length * 30 + (ones.length ? Math.min(5, ones.length) * 26 + (tens.length ? 16 : 0) : 0), bh = Math.max(tens.length ? 120 : 0, rows * 26);
        const k = Math.min(1.7, (R * 1.45) / Math.max(1, bw), (R * 1.3) / Math.max(1, bh)), x0 = cx - bw * k / 2, y0 = cy - bh * k / 2;
        tens.forEach((p, i) => { pos[p.id] = { x: x0 + (i * 30 + 13) * k, y: y0 + 60 * k, k, ten: true }; });
        ones.forEach((p, i) => { pos[p.id] = { x: x0 + (tens.length * 30 + (tens.length ? 16 : 0) + (i % 5) * 26 + 12) * k, y: y0 + (Math.floor(i / 5) * 26 + 12) * k, k }; });
      } else {
        const n = ones.length, cols = Math.min(5, Math.max(1, n)), rows = Math.ceil(n / 5) || 1, cell = Math.min(72, R * 0.94 / Math.hypot(cols / 2, rows / 2), R * 1.6 / Math.max(cols, rows));
        ones.forEach((p, i) => { pos[p.id] = { x: cx + ((i % 5) - (cols - 1) / 2) * cell, y: cy + (Math.floor(i / 5) - (rows - 1) / 2) * cell, z: cell * 0.86 }; });
      }
    });
    return pos;
  }
  const inCircle = (s, x, y) => { for (const c of [1, 2, 0]) { const [cx, cy, R] = GEO[s.side][c]; if ((x - cx) ** 2 + (y - cy) ** 2 <= (R + 10) ** 2) return c; } return -1; };
  const def = {
    key: 'partmat', title: 'Part-whole mat', icon: '⚪', place: 'split', kit: 'Counting', headH: 0, winId: 'p-partmat',
    winW: (ctx, AW) => Math.min(AW * 0.5, 820),
    init(cfg) {
      const parts = Array.isArray(cfg.parts) && cfg.parts.length >= 2 ? cfg.parts.slice(0, 2) : cfg.whole != null ? [cfg.whole, 0] : [5, 1];
      const P = W1.solvePW(cfg.whole != null ? cfg.whole : '?', parts, cfg);
      let a = Math.max(0, Math.round(W1.num(P.parts[0].v))), b = Math.max(0, Math.round(W1.num(P.parts[1].v))), w = Math.round(W1.num(P.whole.v));
      if (!Number.isFinite(a)) a = 0; if (!Number.isFinite(b)) b = 0;
      if (!Number.isFinite(w) || w < 0) w = a + b;
      if (a + b !== w) { if (w >= a) b = w - a; else w = a + b; }
      let note = ''; if (w > 99) { note = 'Too big for this tool: ' + fmt(w); w = 6; a = 5; b = 1; }
      const kind = cfg.kind === 'ten' || w > 30 ? 'ten' : PB.kindOf(cfg.kind || 'counter');
      const pc = []; let id = 0;
      [[a, 1], [b, 2]].forEach(([n, t]) => {
        if (kind === 'ten') { for (let i = 0; i < Math.floor(n / 10); i++) pc.push({ id: id++, v: 10, t }); for (let i = 0; i < n % 10; i++) pc.push({ id: id++, v: 1, t }); }
        else for (let i = 0; i < n; i++) pc.push({ id: id++, v: 1, t });
      });
      const parted = cfg.start === 'parts';
      pc.forEach(p => { p.loc = parted ? p.t : 0; });
      const side = GEO[cfg.side] ? cfg.side : 'top';
      const s = { w, a, b, pc, kind, side, cup: cfg.hide === 'part' ? 2 : null, facts: !!cfg.facts, note,
        rev: { w: !P.whole.q && cfg.hide !== 'whole', a: !P.parts[0].q, b: !P.parts[1].q && cfg.hide !== 'part' } };
      return s;
    },
    fix(ctx) { const s = ctx.s; s.pc = s.pc || []; },
    read(ctx) {
      const s = ctx.s, P = PNAME[s.side];
      return [{ k: 'a', label: 'Part', val: fmt(sumAt(s, 1)) }, { k: 'b', label: 'Part', val: fmt(sumAt(s, 2)) }, { k: 'w', label: 'Whole', val: fmt(s.w), big: true }].map((f, i) => i < 2 ? Object.assign(f, { label: 'Part (' + P[i].replace(' part', '') + ')' }) : f);
    },
    note(ctx) {
      const s = ctx.s, v = k => ctx.shown(k) ? `<b>${fmt(k === 'w' ? s.w : sumAt(s, k === 'a' ? 1 : 2))}</b>` : '<b>?</b>';
      return (s.note ? `<span>${esc(s.note)}</span> ` : '') + `<span class="pb-words">${v('a')} is a part. ${v('b')} is a part. The whole is ${v('w')}.</span>`;
    },
    extras(ctx) { return `<div class="wy-seg" role="group" aria-label="Facts"><button type="button" data-facts="1" aria-pressed="${!!ctx.s.facts}" title="Write the facts" aria-label="Write the facts">+ − Facts</button></div>`; },
    headClick(ctx, b) { if (b.dataset.facts) ctx.act(() => { ctx.s.facts = !ctx.s.facts; }); },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.ansB = JSON.stringify({ loc: s.pc.map(p => p.loc), cup: s.cup }); s.pc.forEach(p => { p.loc = p.t; }); s.cup = null; }
      else if (s.ansB) { const b = JSON.parse(s.ansB); s.pc.forEach((p, i) => { p.loc = b.loc[i]; }); s.cup = b.cup; delete s.ansB; }
    },
    summary: ctx => { const s = ctx.s; return { whole: s.w, a: sumAt(s, 1), b: sumAt(s, 2), inWhole: sumAt(s, 0), pieces: s.pc.length, kind: s.kind, side: s.side, cup: s.cup, facts: s.facts, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const s = ctx.s, G = GEO[s.side], pos = place(s), sel = ctx.sel || {}, hh = H(s), ids = new Set(sel.ids || []);
      const lit = sel.fact != null ? [0, 1, 2] : sel.c != null ? [sel.c] : [];
      let g = `<rect class="w2-hit" x="0" y="0" width="${W}" height="${hh}"/>`;
      [1, 2].forEach(c => { g += `<line class="pm-ln" x1="${G[0][0]}" y1="${G[0][1]}" x2="${G[c][0]}" y2="${G[c][1]}"/>`; });
      G.forEach(([cx, cy, R], c) => { g += `<circle class="pm-c${lit.includes(c) ? ' sel' : ''}" data-c="${c}" cx="${cx}" cy="${cy}" r="${R}"${s.col['c' + c] ? ` style="fill:${esc(s.col['c' + c])}"` : ''}/>`; });
      g += `<text class="w2-lab" x="${G[0][0]}" y="${G[0][1] - G[0][2] + 30}" font-size="24" text-anchor="middle">Whole</text>`;
      s.pc.forEach(p => {
        const q = pos[p.id]; if (!q) return; const fill = s.col['p' + p.id];
        if (p.v === 10) { const k = q.k, x = q.x - 11 * k, y = q.y - 55 * k; let r = `<rect class="pm-rod" x="${x}" y="${y}" width="${22 * k}" height="${110 * k}" rx="3"${fill ? ` style="fill:${esc(fill)}"` : ''}/>`; for (let i = 1; i < 10; i++) r += `<line x1="${x}" x2="${x + 22 * k}" y1="${y + i * 11 * k}" y2="${y + i * 11 * k}" style="stroke:var(--b10-ten-edge)" stroke-width="1.5"/>`;
          g += `<g class="pb-it${ids.has(p.id) ? ' sel' : ''}" data-pc="${p.id}"><rect class="w2-hit" x="${x - 4}" y="${y - 4}" width="${22 * k + 8}" height="${110 * k + 8}" rx="6"/>${r}</g>`; }
        else if (s.kind === 'ten') { const k = q.k, z = 22 * k; g += `<g class="pb-it${ids.has(p.id) ? ' sel' : ''}" data-pc="${p.id}"><rect class="w2-hit" x="${q.x - z / 2 - 3}" y="${q.y - z / 2 - 3}" width="${z + 6}" height="${z + 6}" rx="5"/><rect class="pm-rod one" x="${q.x - z / 2}" y="${q.y - z / 2}" width="${z}" height="${z}" rx="3"${fill ? ` style="fill:${esc(fill)}"` : ''}/></g>`; }
        else g += `<g class="pb-it${ids.has(p.id) ? ' sel' : ''}" data-pc="${p.id}"><rect class="w2-hit" x="${q.x - q.z / 2 - 3}" y="${q.y - q.z / 2 - 3}" width="${q.z + 6}" height="${q.z + 6}" rx="10"/>${PB.item(s.kind, q.x, q.y, q.z, fill)}</g>`;
      });
      if (s.cup) { const [cx, cy, R] = G[s.cup]; g += `<g data-cup="1"><path class="pm-cup" d="M${cx - R * 0.95} ${cy + R * 0.55}Q${cx - R * 0.9} ${cy - R * 0.95} ${cx} ${cy - R * 0.98}Q${cx + R * 0.9} ${cy - R * 0.95} ${cx + R * 0.95} ${cy + R * 0.55}Z"/>` +
        `<text class="pm-cup-t" x="${cx}" y="${cy - R * 0.2}" font-size="60" text-anchor="middle" dominant-baseline="middle">?</text><text class="pm-cup-t" x="${cx}" y="${cy + R * 0.3}" font-size="24" text-anchor="middle">Tap to lift</text></g>`; }
      [['w', 0], ['a', 1], ['b', 2]].forEach(([k, c]) => { const [cx, cy, R] = G[c], v = c ? sumAt(s, c) : s.w; g += W2.qbox(cx, cy + R + 44, 150, 70, k, ctx.shown(k) && s.cup !== c, fmt(v), 48); });
      if (s.facts) {
        const sh = k => ctx.shown(k) && !(s.cup && (k === 'a' ? 1 : k === 'b' ? 2 : 0) === s.cup), a = sh('a') ? sumAt(s, 1) : '?', b = sh('b') ? sumAt(s, 2) : '?', w = sh('w') ? s.w : '?', F = [`${a} + ${b} = ${w}`, `${b} + ${a} = ${w}`, `${w} − ${a} = ${b}`, `${w} − ${b} = ${a}`];
        F.forEach((t, i) => { const x = 125 + i * 250; g += `<g data-fact="${i}"><rect class="w2-hit${sel.fact === i ? ' sel' : ''}" x="${x - 118}" y="${BASEH + 8}" width="236" height="76" rx="14"/><text class="pm-fact${sel.fact === i ? ' sel' : ''}" x="${x}" y="${BASEH + 48}" font-size="${W1.fitSize(t, 230, 40)}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text></g>`; });
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="Part-whole mat: the whole is ${s.w}">${g}</svg>`;
      size(ctx, W, hh);
    },
    move(ctx, ids, c) { const s = ctx.s; ids.forEach(i => { const p = s.pc.find(x => x.id === i); if (p) p.loc = c; }); if (c === s.cup) ctx.toast('It goes under the cup'); },
    take(s, from, n) {       // n counters' worth of pieces from a circle (ones first)
      const ps = s.pc.filter(p => p.loc === from).sort((a, b) => a.v - b.v || b.id - a.id); const out = []; let left = n;
      for (const p of ps) { if (left <= 0) break; if (p.v <= left) { out.push(p.id); left -= p.v; } }
      if (!out.length && ps.length) out.push(ps[0].id);
      return out;
    },
    parts: '[data-pc], [data-c], [data-cup], .w2-q, [data-fact]',
    partLabel: (ctx, el) => { if (el.dataset.cup) return 'The cup'; if (el.dataset.fact) return 'Fact ' + (+el.dataset.fact + 1); if (el.dataset.q) return 'Number box'; if (el.dataset.c != null) return 'The ' + cname(ctx.s, +el.dataset.c); const p = ctx.s.pc.find(x => x.id === +el.dataset.pc); return p && p.v === 10 ? 'A ten' : 'A counter'; },
    part(ctx, el) { const p = el.closest && el.closest('.wyt [data-pc]'); if (p) return 'p' + p.dataset.pc; const c = el.closest && el.closest('.wyt [data-c]'); return c ? 'c' + c.dataset.c : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    pcActs(ctx, i) {
      const s = ctx.s, p = s.pc.find(x => x.id === i); if (!p) return null; ctx.sel = { ids: [i] };
      const nm = p.v === 10 ? 'A ten' : s.kind === 'counter' || s.kind === 'ten' ? (p.v === 1 && s.kind === 'ten' ? 'A one' : 'A counter') : 'A ' + s.kind;
      const to = c => ({ id: 'to' + c, ic: c ? 'split' : 'join', label: c ? 'Move it to the ' + cname(s, c) : 'Move it back to the whole', hint: 'Or drag it there', run: () => { this.move(ctx, [i], c); } });
      const acts = p.loc === 0 ? [Object.assign(to(1), { pri: true }), to(2)] : [Object.assign(to(0), { pri: true }), to(3 - p.loc)];
      acts.push(W2.colAct(() => s.col['p' + i] || null, c => this.setCol(ctx, 'p' + i, c), 'Color this one'));
      return { title: nm, acts };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; ref.ids = ref.ids.filter(i => s.pc.some(p => p.id === i)); if (!ref.ids.length) return null; ctx.sel = { ids: ref.ids };
      const n = ref.ids.reduce((a, i) => a + s.pc.find(p => p.id === i).v, 0);
      return { title: `${n} circled`, acts: [
        { id: 'to1', ic: 'split', label: 'Move them to the ' + cname(s, 1), hint: 'All the circled ones', pri: true, run: () => { this.move(ctx, ref.ids, 1); } },
        { id: 'to2', ic: 'split', label: 'Move them to the ' + cname(s, 2), hint: 'All the circled ones', run: () => { this.move(ctx, ref.ids, 2); } },
        { id: 'to0', ic: 'join', label: 'Move them back to the whole', hint: 'The whole does not change', run: () => { this.move(ctx, ref.ids, 0); } },
        W2.colAct(() => s.col['p' + ref.ids[0]] || null, c => ref.ids.forEach(i => this.setCol(ctx, 'p' + i, c)), 'Show them in one color', 'Color them')] };
    },
    partActs(ctx, c) {
      const s = ctx.s; ctx.sel = { c };
      const inW = sumAt(s, 0);
      return { title: 'The ' + cname(s, c) + ': ' + (s.cup === c ? '?' : fmt(sumAt(s, c))), acts: [
        { id: 'one', ic: 'plus', label: 'Move one here', hint: 'From the whole. Or drag one', pri: true, dis: !inW, why: 'The whole is empty: slide back first', run: () => { this.move(ctx, this.take(s, 0, 1), c); } },
        { id: 'five', ic: 'plus', label: 'Move 5 here', hint: 'Five at once, from the whole', dis: inW < 5, why: 'The whole has fewer than 5', run: () => { this.move(ctx, this.take(s, 0, 5), c); } },
        { id: 'back', ic: 'join', label: 'Move them back', hint: 'Back to the whole', dis: !sumAt(s, c), why: 'This part is empty', run: () => { this.move(ctx, s.pc.filter(p => p.loc === c).map(p => p.id), 0); } },
        s.cup === c ? { id: 'cup', ic: 'eye', label: 'Lift the cup', hint: 'Or tap the cup', close: true, run: () => { s.cup = null; s.rev[c === 1 ? 'a' : 'b'] = true; } }
          : { id: 'cup', ic: 'eyeoff', label: 'Hide it under a cup', hint: 'How many are hiding?', close: true, run: () => { s.cup = c; s.rev[c === 1 ? 'a' : 'b'] = false; s.all = false; } }] };
    },
    wholeActs(ctx) {
      const s = ctx.s; ctx.sel = { c: 0 };
      return { title: 'The whole: ' + (ctx.shown('w') ? fmt(s.w) : '?'), acts: [
        { id: 'make', ic: 'split', label: `Make the parts ${s.a} and ${s.b}`, hint: 'Split it like the problem', pri: true, run: () => { s.pc.forEach(p => { p.loc = p.t; }); } },
        { id: 'slide', ic: 'join', label: 'Slide back', hint: 'Is the whole still the same?', dis: !sumAt(s, 1) && !sumAt(s, 2), why: 'They are all in the whole', run: () => { s.pc.forEach(p => { p.loc = 0; }); } },
        W2.colAct(() => s.col.c0 || null, c => this.setCol(ctx, 'c0', c), 'Color the whole circle')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = k => el.closest && el.closest(k);
      if (c('.w2-q')) { const k = c('.w2-q').dataset.q; return ctx.act(() => { if (ctx.shown(k)) { ctx.s.rev[k] = false; ctx.s.all = false; } else ctx.s.rev[k] = true; }); }
      if (c('[data-cup]')) return ctx.act(() => { const k = ctx.s.cup === 1 ? 'a' : 'b'; ctx.s.cup = null; ctx.s.rev[k] = true; });
      if (c('[data-fact]')) { const i = +c('[data-fact]').dataset.fact; ctx.sel = ctx.sel && ctx.sel.fact === i ? null : { fact: i }; return ctx.draw(); }
      if (c('[data-pc]')) { const i = +c('[data-pc]').dataset.pc; ctx.sel = { ids: [i] }; ctx.draw(); return ctx.bubble(at, () => this.pcActs(ctx, i)); }
      const ci = c('[data-c]'); if (ci) { const k = +ci.dataset.c; ctx.sel = { c: k }; ctx.draw(); return ctx.bubble(at, () => k ? this.partActs(ctx, k) : this.wholeActs(ctx)); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const p = el.closest && el.closest('[data-pc]'); return p ? { id: +p.dataset.pc } : null; },
        lift: (ref, on) => { const e = ctx.v.box.querySelector(`[data-pc="${ref.id}"]`); if (e) e.classList.toggle('sel', on); },
        over: (ref, p) => { const c = inCircle(ctx.s, p[0], p[1]); ctx.v.box.querySelectorAll('.pm-c').forEach(e => e.classList.toggle('hi', +e.dataset.c === c)); return c < 0 ? { text: 'Put it in a circle' } : { text: 'Put it in the ' + cname(ctx.s, c), go: true }; },
        drop: (ref, p) => { const c = inCircle(ctx.s, p[0], p[1]), pc = ctx.s.pc.find(x => x.id === ref.id); if (c < 0 || !pc || pc.loc === c) { if (c < 0) ctx.toast('Counters stay in a circle'); return ctx.draw(); } ctx.act(() => { this.move(ctx, [ref.id], c); }); },
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: r => { const s = ctx.s, pos = place(s), ids = []; s.pc.forEach(p => { const q = pos[p.id]; const inn = q && W1.inRect(r, q.x, q.y) && s.cup !== p.loc; const el = ctx.v.box.querySelector(`[data-pc="${p.id}"]`); if (el) el.classList.toggle('sel', !!inn); if (inn) ids.push(p.id); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    pcC(ctx, c) { const s = ctx.s, pos = place(s), p = s.pc.find(x => x.loc === c && s.cup !== c) || s.pc[0]; return p && pos[p.id] ? P2S(ctx, pos[p.id].x, pos[p.id].y) : null; },
    cC(ctx, c, dy = 0) { const [cx, cy, R] = GEO[ctx.s.side][c]; return P2S(ctx, cx + R * 0.6, cy + R * 0.6 + dy); },
    help: [
      { demo: 'drag', say: 'Drag a counter from the whole into a part.', show: ctx => ({ pts: [def.pcC(ctx, 0), def.cC(ctx, 1)] }) },
      { demo: 'tap', say: 'Tap a part. Move one or 5 here, or hide it under a cup.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 2)] }) },
      { demo: 'tap', say: 'Tap the whole to make the parts or slide back.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 0)] }) },
      { demo: 'circle', say: 'Draw a ring around counters to move them together.', show: ctx => { const [cx, cy, R] = GEO[ctx.s.side][0]; return { pts: ellipse(ctx, cx, cy, R * 0.8, R * 0.6) }; } },
      { demo: 'field', say: 'Tap a ? to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="w"]')] }) },
    ],
    tips: ['"Here are 6 counters. This is the whole." Move some into each part: "5 is a part. 1 is a part. The whole is 6."',
      'Slide back and ask "Is it still 6?" Then make a different pair (4 and 2).',
      'Missing part: tap a part and hide it under a cup. "There were 10. I see 7. How many are hiding?" Tap the cup to check.',
      'Facts (top right) writes 5 + 1 = 6, 1 + 5 = 6, 6 − 1 = 5 and 6 − 5 = 1 from the mat; tap a fact to light the circles.'],
    coach: [
      { at: ctx => { const p = def.pcC(ctx, 0); return p ? { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 } : null; }, say: 'Drag a counter into a part.', side: 'below' },
      { at: ctx => { const [cx, cy, R] = GEO[ctx.s.side][2]; return R2S(ctx, cx - R, cy - R, 2 * R, 2 * R); }, say: 'Tap a part to see what you can do.', side: 'left' },
      HELPBTN],
    place, sumAt,
  };
  TK.define(def);
})();
