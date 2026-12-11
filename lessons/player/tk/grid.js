/* Kit tool: grid (Grid paper) and its preset areatiles (Area tiles). Keys and set-up keys as before:
   { k: 'grid', cols, rows, split, label }, { k: 'areatiles', cols, rows } (w, h are read as cols, rows; 6 × 4 when not given).
   split shades the first `split` columns (old). cols or rows "?" with area (or total) is worked out and hidden until tapped.
   With no size, `grid` is still the whole-slide grid paper on / off (player.js).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a square = shade / unshade it (or, as the gear says, shade
   the rectangle from the top left to it); drag across squares = paint (from a shaded square it unshades); drag the round
   corner grip = bigger or smaller. The area (Squares) is a "?" beside the grid: tap it to show it.
   Under the picture: Columns − / +, Rows − / +. Behind the gear:
   A tap shades One square | A rectangle to it, Paper Squares | Dots, Shade every square, Clear the shading.
   Show steps: count the rows, then the area. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, T, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const P = 16;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const Q = s => clamp(Math.floor(Math.min(64, 1300 / s.C, 760 / s.R)), 24, 64);
  const key = (r, c) => r + '_' + c;
  const N = s => Object.keys(s.on).length;
  // the area "?" stands beside the grid (or under a wide one), where the room has space
  const LW = 190, LH = 96;
  const probNow = () => { const t = TK.textOf(TK.probEl()); return { text: t, ex: TK.probExpr(t) }; };
  // Show me (Area tiles redesign, Tim 11 Dec, mockup 5): the side lengths as yellow chips at the left and under the
  // rectangle, the rows lit one at a time (orange, green) with each row's count at the right, the area in blue at the end
  const DX = 130, DR = 120, DB = 86;
  function geo(s) {
    if (s.dm) { const q = Q(s), f = clamp(Math.max(s.R, s.C * 0.6) * q / 300, 1, 1.7), dx = DX * f, gw = dx + s.C * q + DR * f, gh = P + s.R * q + DB * f;
      return { q, f, dx, dm: true, side: false, gw, gh, W: gw, H: gh, at: (r, c) => [dx + c * q, P + r * q] }; }
    const q = Q(s), gw = s.C * q + 2 * P + 30, gh = s.R * q + 2 * P + 30, side = s.C * q <= 2.2 * s.R * q;
    return { q, side, gw, gh, W: gw + (side ? LW : 0), H: gh + (side ? 0 : LH), at: (r, c) => [P + c * q, P + r * q] };
  }
  const def = {
    key: 'grid', aliases: ['areatiles'], title: 'Grid paper', icon: '▦', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-grid',
    titleFor: k => k === 'areatiles' ? 'Area tiles' : 'Grid paper',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(600, geo(ctx.s).W * 0.9 + 60)),
    init(cfg) {
      // a bare Area tiles chip (player.js gives 6 × 4 and _dflt): the problem's own rectangle when it has one
      if (cfg._dflt) { try { const r = TK.resolve('grid'), rc = r && r.cfg;
        const c2 = rc && (rc.cols != null || rc.w != null) ? Object.assign({}, rc, { k: cfg.k }) : { k: cfg.k }, c3 = this.fromProb(c2, probNow());
        if (c3 || c2.cols != null || c2.w != null) cfg = c3 || c2; } catch (e) { /* keep 6 by 4 */ } }
      const tiles = cfg.k === 'areatiles', c0 = cfg.cols != null ? cfg.cols : cfg.w, r0 = cfg.rows != null ? cfg.rows : cfg.h;
      const cq = isQ(c0), rq = isQ(r0), ar = num(cfg.area != null ? cfg.area : cfg.total, NaN);
      let C = int(c0, NaN), R = int(r0, NaN);
      // cols or rows "?" are worked out from the area (and hidden until tapped)
      if (cq && Number.isFinite(ar) && R > 0) C = Math.round(ar / R); if (rq && Number.isFinite(ar) && C > 0) R = Math.round(ar / C);
      C = clamp(Number.isFinite(C) ? C : tiles ? 6 : 10, 1, 40); R = clamp(Number.isFinite(R) ? R : tiles ? 4 : 10, 1, 30);
      const sp = clamp(int(cfg.split, 0), 0, C), on = {};
      if (sp && sp < C) for (let r = 0; r < R; r++) for (let c = 0; c < sp; c++) on[key(r, c)] = 1;
      const rev = {}; if (!cq) rev.c = true; if (!rq) rev.r = true; if ((cq || rq) && Number.isFinite(ar)) rev.a = true;
      const unit = typeof cfg.unit === 'string' && /^(cm|mm|km|m|in|ft|yd|units)$/.test(cfg.unit) ? cfg.unit : '';
      return { C, R, on, style: 'sq', tap: 'one', tiles, rev, unit };
    },
    // a set-up with no size ("Area of a 5 cm by 3 cm rectangle", "3 rows of 5", "9 × 3 =" on Area tiles): the problem's
    // own rectangle (tool audit grid_0 loaded a 6 by 4 grid and gave 24 for 15). Not for perimeter.
    fromProb(c, P) {
      const t = String(P && P.text || ''), U = '(cm|mm|km|m|in|ft|yd|units?)';
      if ((c.k !== 'areatiles' && !/\barea\b/i.test(t)) || /perimeter/i.test(t)) return null;
      let m = t.match(new RegExp('(?<![\\d.])(\\d{1,2})\\s*' + U + '?\\s*(?:by|×)\\s*(\\d{1,2})(?![\\d.])\\s*' + U + '?', 'i')), C, R, u = '';
      if (m) { C = +m[1]; R = +m[3]; u = (m[2] || m[4] || '').toLowerCase(); }
      else if ((m = t.match(/(?<![\d.])(\d{1,2})\s*rows?\s+of\s+(\d{1,2})(?![\d.])/i))) { R = +m[1]; C = +m[2]; }
      else if (P.ex && P.ex.op === '*' && P.ex.a > 0 && P.ex.b > 0) { R = P.ex.a; C = P.ex.b; }
      if (!(C >= 1 && R >= 1 && C <= 20 && R <= 12)) return null;
      if (u === 'unit') u = 'units';
      // a set-up with a size keeps it; the text only adds the unit when it names the same rectangle
      const c0 = int(c.cols != null ? c.cols : c.w, NaN), r0 = int(c.rows != null ? c.rows : c.h, NaN);
      if (Number.isFinite(c0) || Number.isFinite(r0)) return u && c.unit == null && ((c0 === C && r0 === R) || (c0 === R && r0 === C)) ? Object.assign(c, { unit: u }) : null;
      return Object.assign(c, { cols: C, rows: R, unit: u });
    },
    demo(ctx, P) {
      if (!ctx.start) return null;
      const S0 = JSON.parse(ctx.start), C = S0.C, R = S0.R, A = C * R, t = String(P && P.text || '');
      if (!(S0.tiles || /\barea\b|rows? of/i.test(t)) || /perimeter/i.test(t)) return null;
      if (!S0.rev || !S0.rev.c || !S0.rev.r || C > 20 || R > 12) return null;       // a side is the answer: Try it only
      const ans = (P.ans || []).map(Number).filter(Number.isFinite);
      if (ans.length && !ans.includes(A)) return null;                               // never teach a number that is not the answer
      const u = S0.unit || '', side = n => u ? `${n} ${u}` : String(n), sq = u ? `square ${u}` : 'squares', E = TK.EQ, B = E.b;
      const SP = (c, x) => `<span class="dm-${c}">${x}</span>`, col = r => r % 2 ? 'g' : 'o', st = [];
      st.push({ say: u ? `The rectangle is ${SP('y', side(C))} long and ${SP('y', side(R))} wide.<br>Each small square is 1 square ${u}.`
        : `The rectangle is ${SP('y', C)} squares long and ${SP('y', R)} squares wide.`, run: S => { S.dm = 1; S.on = {}; S.col = {}; S.lit = 0; S.rev.a = false; } });
      const row = r => ({ say: r === 0 ? `Count the first row: ${SP('o', C)} squares.` : `${r * C}, then ${SP(col(r), C)} more: ${(r + 1) * C}.`, run: S => { S.lit = r + 1; }, hi: `[data-r="${r}"]` });
      if (R <= 5) for (let r = 0; r < R - 1; r++) st.push(row(r));
      else {
        st.push(row(0), row(1));
        const on = []; for (let r = 1; r < R; r++) on.push(r * C);
        st.push({ say: `Every row has ${C}. Count on in ${C}s:<br>${on.join(', ')}.`, run: S => { S.lit = R - 1; } });
      }
      st.push({ say: (R > 1 ? `${R} rows of ${C}.<br>${R} × ${C} = ${SP('a', A)}.<br>` : `1 row of ${C}.<br>`) + `The area is ${SP('a', A)} ${sq}.` +
        E.end(R > 1 && R <= 6 ? `Check: ${Array(R).fill(C).join(' + ')} = ${A}.` : R > 1 ? `Check: ${C} rows of ${R} is ${A} too.` : `Check: count them, 1 to ${C}.`,
          `${R} row${R > 1 ? 's' : ''} of ${C} is ${B(A)} ${sq}.`, 'Row by row, watch it grow!'),
        run: S => { S.lit = R; S.rev.a = true; }, hi: `[data-r="${R - 1}"]` });
      const eq = done => `<span class="eq-w">Area of</span>${E.g(side(C))}<span class="eq-w">by</span>${E.g(side(R))}<span class="eq-op">=</span>${E.a(A, done)}<span class="eq-w">${sq}</span>`;
      return { eq, steps: st, hint: 'Drag the round corner to make the rectangle. Tap squares to shade them.' };
    },
    fix(ctx) { const s = ctx.s; s.on = s.on || {}; s.tap = s.tap || 'one'; },
    // no readings: columns and rows are the steppers under the picture, the area is a "?" on the picture
    read: () => [],
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'step', k: 'c', label: 'Columns', val: s.C, html: ctx.shown('c') ? String(s.C) : '?', min: 1, max: 40, inc: () => this.size(ctx, s.C + 1, s.R), dec: () => this.size(ctx, s.C - 1, s.R) },
        { t: 'step', k: 'r', label: 'Rows', val: s.R, html: ctx.shown('r') ? String(s.R) : '?', min: 1, max: 30, inc: () => this.size(ctx, s.C, s.R + 1), dec: () => this.size(ctx, s.C, s.R - 1) },
        { t: 'seg', k: 'tap', label: 'A tap shades', val: s.tap, opt: true, opts: [['one', 'One square'], ['rect', 'A rectangle to it']], pick: v => { s.tap = v; } },
        { t: 'seg', k: 'style', label: 'Paper', val: s.style, opt: true, opts: [['sq', 'Squares'], ['dots', 'Dots']], pick: v => { s.style = v; } },
        { t: 'btn', k: 'all', label: 'Shade every square', ic: 'fill', opt: true, dis: N(s) === s.C * s.R, why: 'Every square is shaded', run: () => { for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) s.on[key(r, c)] = 1; } },
        { t: 'btn', k: 'clr', label: 'Clear the shading', ic: 'trash', opt: true, dis: !N(s), why: 'Nothing is shaded', run: () => { s.on = {}; s.col = {}; } },
      ];
    },
    size(ctx, C, R) {
      if (C < 1 || R < 1) { ctx.toast(C < 1 ? 'The grid needs at least 1 column' : 'The grid needs at least 1 row'); return false; }
      if (C > 40 || R > 30) { ctx.toast(C > 40 ? 'That is the most columns (40)' : 'That is the most rows (30)'); return false; }
      this.resize(ctx.s, C, R);
    },
    // what the model shows (tools_touch_test): the columns and rows on show, the area and the shaded squares once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      if (ctx.shown('c')) out.push(String(s.C)); if (ctx.shown('r')) out.push(String(s.R));
      if (ctx.shown('a')) { out.push(String(s.C * s.R)); if (N(s)) out.push(String(N(s))); }
      return out;
    },
    // columns or rows that are the problem's answer become a "?" (worked out from the area); the area is a "?" already
    hideAnswer(cfg, A) {
      const c = num(cfg.cols != null ? cfg.cols : cfg.w, NaN), r = num(cfg.rows != null ? cfg.rows : cfg.h, NaN);
      if (!Number.isFinite(c) || !Number.isFinite(r) || A.hit(c * r)) return cfg;
      if (A.hit(c)) { cfg.cols = '?'; cfg.area = c * r; } else if (A.hit(r)) { cfg.rows = '?'; cfg.area = c * r; }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one row a step (a few rows a step in a tall grid), its squares lit, with the running count;
    // the last row gives the area
    steps(ctx) {
      // a perimeter problem: no area steps (tool audit grid_3 counted 50 squares for a perimeter of 30 cm)
      try { if (/perimeter/i.test(probNow().text)) return []; } catch (e) { /* */ }
      const s = ctx.s, out = [], g = Math.max(1, Math.ceil(s.R / 9)), C = s.C, A = C * s.R;
      for (let r0 = 0; r0 < s.R; r0 += g) {
        const rs = Array.from({ length: Math.min(g, s.R - r0) }, (_, k) => r0 + k), was = r0 * C, now = was + rs.length * C, last = r0 + g >= s.R;
        const nm = rs.length === 1 ? `Row ${r0 + 1}: ${C}` : `Rows ${r0 + 1} to ${r0 + rs.length}: ${rs.length} × ${C} = ${rs.length * C}`;
        out.push({ say: `${nm}. ` + (r0 ? `${was} + ${rs.length * C} = ${now}.` : `So far: ${now}.`) + (last ? ` ${s.R} rows of ${C} = ${A} squares.` : ''),
          run: S => { S.rev.c = true; S.rev.r = true; if (last) S.rev.a = true; }, hi: rs.map(r => `[data-r="${r}"]`) });
      }
      return out;
    },
    resize(s, C, R) { s.C = C; s.R = R; [s.on, s.col].forEach(o => Object.keys(o).forEach(k => { const [r, c] = k.split('_').map(Number); if (r >= R || c >= C) delete o[k]; })); },
    note(ctx) { if (ctx.s.dm && ctx.mode === 'show') return ''; const s = ctx.s, n = N(s); return n && ctx.shown('a') ? `<span class="w2-big">${n} of ${s.C * s.R} squares shaded</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { cols: s.C, rows: s.R, shaded: N(s), style: s.style, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (ctx.s.dm && !(ctx.mode === 'show' && ctx.dplan)) { ctx.s.dm = 0; ctx.s.lit = 0; }      // Try it: the plain grid
      if (ctx.s.dm) return this.drawDm(ctx);
      const { s, v } = ctx, G = geo(s), q = G.q, sel = ctx.sel || {}, dots = s.style === 'dots';
      let g = '';
      for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) {
        const [x, y] = G.at(r, c), k = key(r, c), cc = s.col[k];
        g += `<rect class="gp-c${s.on[k] ? ' on' : ''}${dots ? ' dots' : ''}${sel.k === k ? ' hi' : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"${cc ? ` style="fill:${cc}"` : ''}/>`;
      }
      if (dots) for (let r = 0; r <= s.R; r++) for (let c = 0; c <= s.C; c++) { const [x, y] = G.at(r, c); g += `<circle class="gp-dot" cx="${x}" cy="${y}" r="${Math.max(3, q * 0.08)}"/>`; }
      else g += `<rect class="gp-edge" x="${P}" y="${P}" width="${s.C * q}" height="${s.R * q}"/>`;
      const [gx, gy] = G.at(s.R, s.C);
      g += `<g data-grip="1"><circle class="gp-grip" cx="${gx}" cy="${gy}" r="16"/><rect class="w2-hit" x="${gx - 28}" y="${gy - 28}" width="56" height="56" rx="28"/></g>`;
      // the area: a "?" to tap until shown
      const on = ctx.shown('a'), lab = s.tiles ? 'Area' : 'Squares', val = String(s.C * s.R), bw = Math.max(110, val.length * 26 + 40);
      const [lx, ly] = G.side ? [G.gw + LW / 2 - 10, P + s.R * q / 2 - 50] : [G.gw / 2 - bw / 2 - 20, G.gh + 10];
      const box = (x, y) => `<g data-q="a"><rect class="${on ? 'abox' : 'qbox'}" x="${x}" y="${y}" width="${bw}" height="66" rx="12"/>${T(x + bw / 2, y + 35, on ? val : '?', 38, on ? 'atxt' : 'qtxt')}</g>`;
      g += G.side ? T(lx, ly + 16, lab, 32, 't-muted', 'middle', 700) + box(lx - bw / 2, ly + 40)
        : T(lx - 10, ly + 35, lab + ' =', 32, 't-muted', 'end', 700) + box(lx, ly + 2);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Grid ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    drawDm(ctx) {
      const { s, v } = ctx, G = geo(s), q = G.q, lit = s.lit || 0, u = s.unit, lab = n => u ? `${n} ${u}` : String(n);
      let g = '';
      for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) {
        const [x, y] = G.at(r, c);
        g += `<rect class="gp-c${r < lit ? (r % 2 ? ' rg' : ' ro') : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"/>`;
      }
      const f = G.f, DXf = G.dx;
      g += `<rect class="gp-edge" x="${DXf}" y="${P}" width="${s.C * q}" height="${s.R * q}"/>`;
      const chip = (cx, cy, txt) => { const w = Math.max(64, String(txt).length * 19 + 30) * f, h = 50 * f; return `<rect class="gp-chip" x="${cx - w / 2}" y="${cy - h / 2}" width="${w}" height="${h}" rx="${10 * f}"/>` + T(cx, cy + 2, txt, 30 * f, 'gp-chipt', 'middle', 800); };
      g += chip(DXf / 2 - 4, P + s.R * q / 2, lab(s.R)) + chip(DXf + s.C * q / 2, P + s.R * q + 44 * f, lab(s.C));
      const nx = DXf + s.C * q + 34;
      for (let r = 0; r < lit; r++) g += T(nx, P + r * q + q / 2 + 2, String(s.C), Math.min(34 * f, q * 0.7), 'gp-n ' + (r % 2 ? 'g' : 'o'), 'start', 800);
      if (s.rev.a && s.R > 1) { const y = P + s.R * q + 10, val = String(s.C * s.R), bw = (val.length * 22 + 30) * f;
        g += `<line class="gp-sum" x1="${nx - 6}" y1="${y}" x2="${nx - 8 + bw}" y2="${y}"/><rect class="abox" x="${nx - 8}" y="${y + 8}" width="${bw}" height="${50 * f}" rx="10"/>` + T(nx - 8 + bw / 2, y + 8 + 25 * f + 2, val, 32 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    setOn(s, k, val) { if (val) s.on[k] = 1; else { delete s.on[k]; delete s.col[k]; } },
    parts: '[data-r], [data-q]',
    partLabel: (ctx, el) => el.dataset.q ? (ctx.s.tiles ? 'The area' : 'How many squares') : `Row ${+el.dataset.r + 1}, column ${+el.dataset.c + 1}`,
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-r]'); return c ? 'q' + key(c.dataset.r, c.dataset.c) : null; },
    getCol: (ctx, id) => ctx.s.col[id.slice(1)] || null,
    setCol(ctx, id, c) { const k = id.slice(1), [r, cc] = k.split('_').map(Number); if (!(r < ctx.s.R && cc < ctx.s.C)) return; if (c) { ctx.s.col[k] = c; ctx.s.on[k] = 1; } else delete ctx.s.col[k]; },
    // a tap acts at once (no pop-up): shade or unshade the square (or a rectangle from the top left to it, as the gear says)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const a = el.closest && el.closest('[data-q]');
      if (a) { if (ctx.shown('a')) { s.all = false; s.rev.a = false; } else s.rev.a = true; return ctx.draw(); }
      const q = el.closest && el.closest('[data-r]');
      if (q) {
        const r = +q.dataset.r, c = +q.dataset.c, k = key(r, c);
        if (s.tap === 'rect') return ctx.act(() => { for (let i = 0; i < s.R; i++) for (let j = 0; j < s.C; j++) this.setOn(s, key(i, j), i <= r && j <= c ? 1 : 0); ctx.toast(`${c + 1} × ${r + 1} = ${(c + 1) * (r + 1)}`); });
        return ctx.act(() => this.setOn(s, k, !s.on[k]));
      }
      if (el.closest && el.closest('[data-grip]')) ctx.toast('Drag the round grip to make the grid bigger or smaller');
    },
    sizeAt(ctx, p) { const s = ctx.s, q = Q(s); return [clamp(Math.round((p[0] - P) / q), 1, 40), clamp(Math.round((p[1] - P) / q), 1, 30)]; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-grip]')) ? { grip: true } : null,
        over: (ref, p) => { const [c, r] = this.sizeAt(ctx, p); return { text: `${c} × ${r}`, go: true }; },
        drop: (ref, p) => { const [c, r] = this.sizeAt(ctx, p); if (c === ctx.s.C && r === ctx.s.R) return ctx.draw(); ctx.act(() => this.resize(ctx.s, c, r)); },
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-r]'); if (!u) return; const k = key(u.dataset.r, u.dataset.c), s = ctx.s;
          if (first) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = s.on[k] ? 0 : 1; }
          if (g.seen.has(k)) return; g.seen.add(k); this.setOn(s, k, g.val); ctx.draw();
        },
        noRing: () => true,
      });
    },
    cellC(ctx, r, c) { const G = geo(ctx.s), [x, y] = G.at(r, c); return P2S(ctx, x + G.q / 2, y + G.q / 2); },
    gripC(ctx) { const G = geo(ctx.s), [x, y] = G.at(ctx.s.R, ctx.s.C); return P2S(ctx, x, y); },
    help: [
      { demo: 'paint', say: 'Drag across the squares to shade them.', show: ctx => ({ pts: [def.cellC(ctx, 0, 0), def.cellC(ctx, 0, Math.min(3, ctx.s.C - 1))] }) },
      { demo: 'tap', say: 'Tap a square to shade it. Tap it again to unshade it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(1, ctx.s.R - 1), Math.min(2, ctx.s.C - 1))] }) },
      { demo: 'step', say: 'Use Columns and Rows − and + to change the size.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="c"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Or drag the round grip to make the grid bigger or smaller.', show: ctx => { const a = def.gripC(ctx); return { pts: [a, a && [a[0] + 60, a[1] + 40]] }; } },
      { demo: 'field', say: 'Tap the ? to see how many squares.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q="a"]')] }) },
    ],
    tips: ['Ask "How many squares? How did you count them?" before showing the area; rows of the same size lead to multiplication.',
      'In the gear, "A tap shades: A rectangle to it" builds a rectangle with one tap (tap the square in row 3, column 4 for 4 × 3).',
      'The gear has Dots paper for drawing shapes with the pen, Shade every square and Clear the shading.',
      'Columns and Rows under the picture change the size; so does the round grip.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0, 0); return R2S(ctx, x, y, G.q * Math.min(3, ctx.s.C), G.q); }, say: 'Tap or drag across squares to shade them.', side: 'below' },
      { at: ctx => { const a = def.gripC(ctx); return a && { left: a[0] - 20, top: a[1] - 20, right: a[0] + 20, bottom: a[1] + 20, width: 40, height: 40 }; }, say: 'Drag the grip to change the size.', side: 'below' },
      HELPBTN],
    geo,
  };
  TK.define(def);
})();
