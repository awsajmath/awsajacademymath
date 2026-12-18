/* Kit tool: partmat (Part-whole mat with counters, planned tool batch B). Set-up keys:
     whole, parts ([a, b]; any can be "?": worked out from the others, or answer / answers), kind ("counter", a picture
     kind such as "apple", or "ten": tens rods and ones for partitioning; a whole over 30 uses tens and ones too),
     start ("whole": every counter in the whole, the default; "parts": already split a and b), side (where the whole sits:
     "top", the default, "left", "right", "bottom"), hide ("part": the second part sits under a cup; "whole": the whole's
     number starts as "?"), facts (true: the four facts show), answer, label.
   The lessons use { whole, parts, start }, { whole, parts, start, hide: "part" }, { whole, parts, hide } and
   { whole, parts, kind: "ten", start } (whole 1 to 28).
   The counters stay on the mat: they only land in a circle (a drop anywhere else puts them back), and the whole's count is
   fixed (move, never add). Tens rods and ones keep the base-ten colors (pm-rod, pm-rod one; Tim, 4 Dec, style A).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a counter into another circle; tap a counter = it moves
   (from the whole into the picked part, else the first part; from a part back to the whole); tap a circle = pick it; tap
   a "?" box = show it (again: hide it); tap the cup = lift it; tap a fact = light the circles. Under the picture: for a
   picked part its count − / + (moves counters from or back to the whole) and Cup / Lift the cup; else Make the parts and
   Slide back. Behind the gear: No facts | + − Facts. Show steps: the whole, then
   one part moved out, then the other part. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, fmt, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const FACTH = 100;
  // the mat fills its room (Tim, 4 Dec): with the whole on top (the lessons' default) the mat is wide, the whole's number
  // box beside its circle, so the circles are as big as the room allows
  const DIM = { top: [1100, 845], bottom: [1000, 910], left: [1000, 910], right: [1000, 910] };
  const GEO = {
    top: [[550, 205, 195], [250, 545, 200], [850, 545, 200]],
    bottom: [[500, 630, 180], [240, 200, 165], [760, 200, 165]],
    left: [[290, 440, 215], [760, 215, 160], [760, 650, 160]],
    right: [[710, 440, 215], [240, 215, 160], [240, 650, 160]],
  };
  const PNAME = { top: ['left part', 'right part'], bottom: ['left part', 'right part'], left: ['top part', 'bottom part'], right: ['top part', 'bottom part'] };
  const cname = (s, c) => c ? PNAME[s.side][c - 1] : 'whole';
  const sumAt = (s, c) => s.pc.filter(p => p.loc === c).reduce((a, p) => a + p.v, 0);
  /* the layout for the room (Tim, 4 Dec: the picture fills the tool area, large and centered): with the whole on top, the
     parts move out sideways or down to match the room's shape (the whole's box beside it, the parts' boxes under them or
     beside them, outside); then the mat is centered in its room. s._lay (kept off the saved state) is set in draw. */
  function layFor(s, ra) {
    const fh = s.facts ? FACTH : 0;
    if (s.side !== 'top' || !(ra > 0)) {
      const [W0, H0] = DIM[s.side], C = GEO[s.side].map(c => c.slice());
      const box = C.map(([cx, cy, R], c) => s.side === 'top' && !c ? [cx + R + 105, cy] : [cx, cy + R + 50]);
      return pad({ W: W0, BH: H0, C, box }, ra, fh);
    }
    const R = 200, D = 2 * R + 30, P = 8, BX = 190;
    let best = null;
    for (const under of [false, true]) for (let i = 0; i <= 16; i++) {
      const dy = R + 50 + (D - R - 50) * i / 16, dx = Math.sqrt(D * D - dy * dy);
      const W = (under ? Math.max(dx + R, R + BX) * 2 : (dx + R + BX) * 2) + 2 * P, BH = 2 * R + dy + 2 * P + (under ? 92 : 0);
      const k = Math.min(ra / W, 1 / (BH + fh));
      if (!best || k > best.k * 1.001) best = { k, under, dx, dy, W, BH };
    }
    const { under, dx, dy, W, BH } = best, cx = W / 2, cy = P + R;
    const C = [[cx, cy, R], [cx - dx, cy + dy, R], [cx + dx, cy + dy, R]];
    const box = [[cx + R + 105, cy], ...[1, 2].map(c => under ? [C[c][0], C[c][1] + R + 50] : [C[c][0] + (c === 1 ? -1 : 1) * (R + 20 + 85), C[c][1]])];
    return pad({ W, BH, C, box }, ra, fh);
  }
  // the room's shape: the mat centered in it (more width, or more height over and under it)
  function pad(L, ra, fh) {
    if (!(ra > 0)) return L;
    const H = L.BH + fh;
    if (L.W / H < ra) { const ox = (H * ra - L.W) / 2; L.W += 2 * ox; L.C.forEach(c => { c[0] += ox; }); L.box.forEach(b => { b[0] += ox; }); }
    else { const oy = (L.W / ra - H) / 2; L.BH += 2 * oy; L.C.forEach(c => { c[1] += oy; }); L.box.forEach(b => { b[1] += oy; }); }
    return L;
  }
  const LAY = s => s._lay || layFor(s, 0);
  const MW = s => LAY(s).W, BASEH = s => LAY(s).BH, H = s => BASEH(s) + (s.facts ? FACTH : 0);
  const CIRC = s => LAY(s).C;
  // the center of a circle's number box: under its circle (the whole on top: beside it; a wide room: the parts' too)
  const boxAt = (s, c) => LAY(s).box[c];
  const noun = (s, n) => s.kind === 'ten' ? (n === 1 ? 'piece' : 'pieces') : s.kind === 'counter' ? (n === 1 ? 'counter' : 'counters') : (n === 1 ? s.kind : s.kind + 's');
  // where each piece sits: tens rods first, then ones / counters in rows of five, centred in its circle
  function place(s) {
    const pos = {};
    [0, 1, 2].forEach(c => {
      const [cx, cy, R] = CIRC(s)[c], ps = s.pc.filter(p => p.loc === c).sort((a, b) => b.v - a.v || a.id - b.id);
      const tens = ps.filter(p => p.v === 10), ones = ps.filter(p => p.v === 1);
      if (s.kind === 'ten') {
        const rows = Math.ceil(ones.length / 5), bw = tens.length * 30 + (ones.length ? Math.min(5, ones.length) * 26 + (tens.length ? 16 : 0) : 0), bh = Math.max(tens.length ? 120 : 0, rows * 26);
        const k = Math.min(1.7, (R * 1.45) / Math.max(1, bw), (R * 1.3) / Math.max(1, bh)), x0 = cx - bw * k / 2, y0 = cy - bh * k / 2;
        tens.forEach((p, i) => { pos[p.id] = { x: x0 + (i * 30 + 13) * k, y: y0 + 60 * k, k, ten: true }; });
        ones.forEach((p, i) => { pos[p.id] = { x: x0 + (tens.length * 30 + (tens.length ? 16 : 0) + (i % 5) * 26 + 12) * k, y: y0 + (Math.floor(i / 5) * 26 + 12) * k, k }; });
      } else {
        const n = ones.length, cols = Math.min(5, Math.max(1, n)), rows = Math.ceil(n / 5) || 1, cell = Math.min(84, R * 1.0 / Math.hypot(cols / 2, rows / 2), R * 1.8 / Math.max(cols, rows));
        ones.forEach((p, i) => { pos[p.id] = { x: cx + ((i % 5) - (cols - 1) / 2) * cell, y: cy + (Math.floor(i / 5) - (rows - 1) / 2) * cell, z: cell * 0.86 }; });
      }
    });
    return pos;
  }
  const inCircle = (s, x, y) => { for (const c of [1, 2, 0]) { const [cx, cy, R] = CIRC(s)[c]; if ((x - cx) ** 2 + (y - cy) ** 2 <= (R + 10) ** 2) return c; } return -1; };
  const def = {
    key: 'partmat', title: 'Part-whole mat', icon: '⚪', place: 'split', kit: 'Counting', headH: 0, winId: 'p-partmat', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.5, 820),
    // the mat has room for two parts: 3 or 4 parts open the Part-whole model, which shows them all (18 Dec audit:
    // pk-bonds-to-10-3-parts lost its third part)
    redirect(c) {
      if (!Array.isArray(c.parts) || c.parts.length < 3 || !(window.AwsajTK.defs || {}).partwhole) return null;
      return { k: 'partwhole', whole: c.whole != null ? c.whole : '?', parts: c.parts.slice(0, 4), counters: true };
    },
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
    // the mat shows the whole and each part in its box (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    // the sentence frame ("5 is a part ...") is gone: the boxes on the mat show the same numbers, and the mat gets the room
    note: ctx => ctx.s.note ? `<span>${esc(ctx.s.note)}</span>` : '',
    pickC(ctx) { const c = ctx.sel && ctx.sel.c; return c === 1 || c === 2 ? c : null; },
    controls(ctx) {
      const s = ctx.s, c = this.pickC(ctx), inW = sumAt(s, 0), keep = () => { ctx.sel = { c }; };
      if (c) {
        const n = sumAt(s, c), k = c === 1 ? 'a' : 'b', nm = cname(s, c), Nm = nm[0].toUpperCase() + nm.slice(1);
        return [
          { t: 'step', k: 'n', label: Nm, val: n, html: s.cup === c ? '?' : fmt(n), min: 0, max: n + inW,
            inc: () => { keep(); if (!inW) { ctx.toast('The whole is empty: slide back first'); return false; } this.move(ctx, this.take(s, 0, 1), c); },
            dec: () => { keep(); if (!n) return false; this.move(ctx, this.take(s, c, 1), 0); } },
          s.cup === c ? { t: 'btn', k: 'cup', label: 'Lift the cup', ic: 'eye', pri: true, run: () => { keep(); s.cup = null; s.rev[k] = true; } }
            : { t: 'btn', k: 'cup', label: 'Hide it under a cup', html: 'Cup', ic: 'eyeoff', run: () => { keep(); s.cup = c; s.rev[k] = false; s.all = false; } },
          { t: 'seg', k: 'facts', label: 'Facts', val: s.facts ? 1 : 0, opt: true, opts: [[0, 'No facts'], [1, '+ − Facts']], pick: v => { s.facts = !!+v; } },
        ];
      }
      return [
        { t: 'btn', k: 'make', label: `Make the parts ${s.a} and ${s.b}`, html: 'Make the parts', ic: 'split', pri: !sumAt(s, 1) && !sumAt(s, 2),
          dis: s.pc.every(p => p.loc === p.t) && s.cup == null, why: 'The parts are made', run: () => { s.pc.forEach(p => { p.loc = p.t; }); } },
        { t: 'btn', k: 'slide', label: 'Slide back', ic: 'join', dis: !sumAt(s, 1) && !sumAt(s, 2), why: 'They are all in the whole', run: () => { s.pc.forEach(p => { p.loc = 0; }); s.cup = null; } },
        { t: 'seg', k: 'facts', label: 'Facts', val: s.facts ? 1 : 0, opt: true, opts: [[0, 'No facts'], [1, '+ − Facts']], pick: v => { s.facts = !!+v; } },
      ];
    },
    // what the model shows (tools_touch_test): the whole and the parts on show (not under the cup), the facts
    shows(ctx) {
      const s = ctx.s, out = [], on = (k, c) => ctx.shown(k) && s.cup !== c;
      if (on('w', 0)) out.push(fmt(s.w)); if (on('a', 1)) out.push(fmt(sumAt(s, 1))); if (on('b', 2)) out.push(fmt(sumAt(s, 2)));
      if (s.facts) { const a = on('a', 1) ? sumAt(s, 1) : '?', b = on('b', 2) ? sumAt(s, 2) : '?', w = on('w', 0) ? s.w : '?'; out.push(`${a} + ${b} = ${w}`, `${w} − ${a} = ${b}`); }
      return out;
    },
    // a number that is the problem's answer (not one it gives) becomes a "?": the whole (hide: whole) or a part
    hideAnswer(cfg, A) {
      const q = v => v != null && !W1.isQ(v) && A.hit(W1.num(v));
      if (q(cfg.whole)) cfg.hide = 'whole';
      else if (Array.isArray(cfg.parts)) { const i = cfg.parts.findIndex(q); if (i >= 0) { if (cfg.whole == null) cfg.whole = cfg.parts.reduce((t, x) => t + W1.num(x), 0); cfg.answer = cfg.parts[i]; cfg.parts = cfg.parts.map((x, j) => j === i ? '?' : x); } }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one circle a step, lit with its number box, its number and the running result (the whole,
    // a part moved out and what is left, the other part); a hidden whole is built from the parts instead
    steps(ctx) {
      const s = ctx.s, C = c => [`[data-c="${c}"]`, `[data-q="${c ? (c === 1 ? 'a' : 'b') : 'w'}"] rect`], A = fmt(s.a), B = fmt(s.b), Wh = fmt(s.w);
      const mv = (S, t) => { S.pc.forEach(p => { if (p.t === t) p.loc = t; }); };
      if (!s.rev.w) return [
        { say: `${A} in one part.`, hi: C(1), run: S => { S.cup = null; mv(S, 1); S.rev.a = true; } },
        { say: `${B} in the other part. ${A} + ${B} = ${Wh}.`, hi: C(2), run: S => { mv(S, 2); S.rev.b = true; } },
        { say: `The whole is ${Wh}.`, hi: C(0), run: S => { S.rev.w = true; } }];
      return [
        { say: `The whole is ${Wh}.`, hi: C(0), run: S => { S.rev.w = true; } },
        { say: `Move ${A} into one part. ${Wh} − ${A} = ${B} left.`, hi: C(1), run: S => { S.cup = null; mv(S, 1); S.rev.a = true; } },
        { say: `${B} ${s.b === 1 ? 'is' : 'are'} in the other part. ${A} + ${B} = ${Wh}.`, hi: C(2), run: S => { S.pc.forEach(p => { p.loc = p.t; }); S.rev.b = true; } },
      ];
    },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.ansB = JSON.stringify({ loc: s.pc.map(p => p.loc), cup: s.cup }); s.pc.forEach(p => { p.loc = p.t; }); s.cup = null; }
      else if (s.ansB) { const b = JSON.parse(s.ansB); s.pc.forEach((p, i) => { p.loc = b.loc[i]; }); s.cup = b.cup; delete s.ansB; }
    },
    summary: ctx => { const s = ctx.s; return { whole: s.w, a: sumAt(s, 1), b: sumAt(s, 2), inWhole: sumAt(s, 0), pieces: s.pc.length, kind: s.kind, side: s.side, cup: s.cup, facts: s.facts, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(s, '_lay', { value: layFor(s, rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0), writable: true, configurable: true, enumerable: false });
      const G = CIRC(s), pos = place(s), sel = ctx.sel || {}, hh = H(s), ids = new Set(sel.ids || []), W = MW(s), BH = BASEH(s);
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
      [['w', 0], ['a', 1], ['b', 2]].forEach(([k, c]) => { const [bx, by] = boxAt(s, c), v = c ? sumAt(s, c) : s.w; g += W2.qbox(bx, by, 170, 84, k, ctx.shown(k) && s.cup !== c, fmt(v), 60); });
      if (s.facts) {
        const sh = k => ctx.shown(k) && !(s.cup && (k === 'a' ? 1 : k === 'b' ? 2 : 0) === s.cup), a = sh('a') ? sumAt(s, 1) : '?', b = sh('b') ? sumAt(s, 2) : '?', w = sh('w') ? s.w : '?', F = [`${a} + ${b} = ${w}`, `${b} + ${a} = ${w}`, `${w} − ${a} = ${b}`, `${w} − ${b} = ${a}`];
        F.forEach((t, i) => { const x = W / 8 + i * W / 4; g += `<g data-fact="${i}"><rect class="w2-hit${sel.fact === i ? ' sel' : ''}" x="${x - 118}" y="${BH + 8}" width="236" height="76" rx="14"/><text class="pm-fact${sel.fact === i ? ' sel' : ''}" x="${x}" y="${BH + 48}" font-size="${W1.fitSize(t, 230, 40)}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text></g>`; });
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
    // a tap acts at once (no pop-up): a "?" box shows (again: hides); the cup lifts; a fact lights the circles; a counter in
    // the whole goes into the picked part (else the first part), a counter in a part goes back to the whole; a circle is
    // picked (a part's − / + and cup go under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = k => el.closest && el.closest(k);
      if (c('.w2-q')) { const k = c('.w2-q').dataset.q; return ctx.act(() => { if (ctx.shown(k)) { s.rev[k] = false; s.all = false; } else s.rev[k] = true; }); }
      if (c('[data-cup]')) return ctx.act(() => { const k = s.cup === 1 ? 'a' : 'b'; ctx.sel = { c: s.cup }; s.cup = null; s.rev[k] = true; });
      if (c('[data-fact]')) { const i = +c('[data-fact]').dataset.fact; ctx.sel = ctx.sel && ctx.sel.fact === i ? null : { fact: i }; return ctx.draw(); }
      if (c('[data-pc]')) {
        const i = +c('[data-pc]').dataset.pc, p = s.pc.find(x => x.id === i); if (!p) return;
        const to = p.loc ? 0 : (this.pickC(ctx) || 1);
        return ctx.act(() => { this.move(ctx, [i], to); ctx.sel = to ? { c: to } : p.loc === 0 && ctx.sel && ctx.sel.c ? ctx.sel : null; });
      }
      const ci = c('[data-c]'); if (ci) { const k = +ci.dataset.c; ctx.sel = ctx.sel && ctx.sel.c === k ? null : { c: k }; ctx.draw(); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const p = el.closest && el.closest('[data-pc]'); return p ? { id: +p.dataset.pc } : null; },
        lift: (ref, on) => { const e = ctx.v.box.querySelector(`[data-pc="${ref.id}"]`); if (e) e.classList.toggle('sel', on); },
        over: (ref, p) => { const c = inCircle(ctx.s, p[0], p[1]); ctx.v.box.querySelectorAll('.pm-c').forEach(e => e.classList.toggle('hi', +e.dataset.c === c)); return c < 0 ? { text: 'Put it in a circle' } : { text: 'Put it in the ' + cname(ctx.s, c), go: true }; },
        drop: (ref, p) => { const c = inCircle(ctx.s, p[0], p[1]), pc = ctx.s.pc.find(x => x.id === ref.id); if (c < 0 || !pc || pc.loc === c) { if (c < 0) ctx.toast('Counters stay in a circle'); return ctx.draw(); } ctx.act(() => { this.move(ctx, [ref.id], c); if (c) ctx.sel = { c }; }); },
        noRing: () => true,
      });
    },
    pcC(ctx, c) { const s = ctx.s, pos = place(s), p = s.pc.find(x => x.loc === c && s.cup !== c) || s.pc[0]; return p && pos[p.id] ? P2S(ctx, pos[p.id].x, pos[p.id].y) : null; },
    cC(ctx, c, dy = 0) { const [cx, cy, R] = CIRC(ctx.s)[c]; return P2S(ctx, cx + R * 0.6, cy + R * 0.6 + dy); },
    help: [
      { demo: 'drag', say: 'Drag a counter from the whole into a part. Or tap it.', show: ctx => ({ pts: [def.pcC(ctx, 0), def.cC(ctx, 1)] }) },
      { demo: 'tap', say: 'Tap a part, then use − and + under the mat, or hide it under a cup.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 2)] }) },
      { demo: 'tap', say: 'Make the parts or Slide back with the buttons under the mat.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="make"]') || def.cC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap a ? to see how many.', show: ctx => ({ tap: true, pts: [def.qC(ctx, 0)] }) },
      { demo: 'tap', say: 'The gear has + − Facts: the four facts from the mat.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    qC(ctx, c) { return P2S(ctx, ...boxAt(ctx.s, c)); },
    tips: ['"Here are 6 counters. This is the whole." Move some into each part: "5 is a part. 1 is a part. The whole is 6."',
      'Slide back and ask "Is it still 6?" Then make a different pair (4 and 2).',
      'Missing part: tap a part, then Cup. "There were 10. I see 7. How many are hiding?" Tap the cup to check.',
      '+ − Facts (in the gear) writes 5 + 1 = 6, 1 + 5 = 6, 6 − 1 = 5 and 6 − 5 = 1 from the mat; tap a fact to light the circles.'],
    coach: [
      { at: ctx => { const p = def.pcC(ctx, 0); return p ? { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 } : null; }, say: 'Tap or drag a counter into a part.', side: 'below' },
      { at: ctx => { const [cx, cy, R] = CIRC(ctx.s)[2]; return R2S(ctx, cx - R, cy - R, 2 * R, 2 * R); }, say: 'Tap a part: its − and + go under the mat.', side: 'left' },
      HELPBTN],
    place, sumAt,
  };
  TK.define(def);
})();
