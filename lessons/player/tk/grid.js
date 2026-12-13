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
  // Show me "walk the edge" (round 2, Fable spec 12 Dec): room round the rectangle for a chip on each side, and under it
  // for the perimeter in blue
  const PM = { l: 120, t: 86, b: 86, a: 96 };
  const chipW = (n, u) => Math.max(64, String(u ? `${n} ${u}` : n).length * 19 + 30);
  function geoPm(s) {
    const q = Q(s), f = clamp(Math.max(s.R, s.C * 0.6) * q / 300, 1, 1.7), w = s.C * q, h = s.R * q;
    const side = Math.max(PM.l, chipW(s.R, s.unit) + 36), x0 = side * f, y0 = PM.t * f;
    const W = x0 + w + side * f, H = y0 + h + (PM.b + PM.a) * f;
    return { q, f, x0, y0, w, h, pm: true, side: false, gw: W, gh: H, W, H, at: (r, c) => [x0 + c * q, y0 + r * q] };
  }
  // the words' rectangle: "6 cm by 4 cm", "9 × 3", "3 rows of 5" (rows: true), or the problem's sum a × b
  const UN = '(cm|mm|km|m|in|ft|yd|units?)';
  function wordsRect(t, P) {
    // "3 rows of 5 dots. 3 × 5 =": the rows first (3 rows, not 3 columns)
    let m = t.match(/(?<![\d.])(\d{1,2})\s*rows?\s+of\s+(\d{1,2})(?!\d|\.\d)/i);
    if (m) return { R: +m[1], C: +m[2], u: '', rows: true };
    if ((m = t.match(new RegExp('(?<![\\d.])(\\d{1,2})\\s*' + UN + '?\\s*(?:by|×)\\s*(\\d{1,2})(?!\\d|\\.\\d)\\s*' + UN + '?', 'i')))) return { C: +m[1], R: +m[3], u: (m[2] || m[4] || '').toLowerCase().replace(/^unit$/, 'units') };
    if (P && P.ex && P.ex.op === '*' && P.ex.a > 0 && P.ex.b > 0) return { R: P.ex.a, C: P.ex.b, u: '' };
    return null;
  }
  // a shape that is not a rectangle: no area plan (tool audit round 2: a parallelogram was taught as 6 rows of 9)
  const NONRECT = /parallelogram|triangle|trapez|rhomb|kite|rectilinear|compound|l-shape|hexagon|pentagon|octagon|polygon|irregular/i;
  // a perimeter question on one rectangle or square: its sides from the words (C the long side on top), or null.
  // Not when the perimeter is given (a side is the answer), when the area is asked too, or for any other shape.
  function perOf(t, P) {
    t = String(t || '');
    if (!/perimeter/i.test(t) || /\barea\b/i.test(t)) return null;
    if (/perimeter\s*(?:of|is|=)\s*\d|perimeter of [^.?]*?\b(?:is|=)\s*\d|has a perimeter/i.test(t)) return null;
    if (NONRECT.test(t) || /scale|enlarg|joined|represents|\bsquares\b|tiny|draw|different|explain|true or false|\bx\b|\b\d\.\s|\d\s*\/\s*\d|\d\.\d/i.test(t)) return null;
    const U = '\\s*' + UN + '\\b', lens = [...t.matchAll(new RegExp('(?<![\\d.])(\\d{1,2})' + U, 'gi'))], us = new Set(lens.map(x => x[2].toLowerCase().replace(/^unit$/, 'units')));
    if (us.size > 1) return null;                                                     // cm and mm: no plan
    const u = us.size ? [...us][0] : '', nums = [...new Set(lens.map(x => +x[1]))];
    let C, R, sq = false, m;
    if (/rectangle/i.test(t)) {
      const pairs = [...t.matchAll(new RegExp('(?<![\\d.])(\\d{1,2})(?:' + U + ')?\\s*(?:by|×|long and)\\s*(\\d{1,2})(?!\\d|\\.\\d)(?:' + U + ')?(?:\\s*wide)?', 'gi'))];
      const keys = new Set(pairs.map(p => [+p[1], +p[3]].sort((a, b) => b - a).join('_')));
      if (keys.size !== 1) return null;
      C = +pairs[0][1]; R = +pairs[0][3];
    } else if (/\bsquare\b(?!\s*(?:cm|mm|km|m|in|ft|yd|units?)\b)/i.test(t)) {
      if ((m = t.match(new RegExp('(?<![\\d.])(\\d{1,2})' + U + '\\s*square\\b', 'i')))) C = R = +m[1];
      else if (nums.length === 1) C = R = nums[0];
      else return null;
      sq = true;
    } else {
      // "Find the perimeter. 8 cm 3 cm" (the 2 side labels of a drawn rectangle): only when the answer says so
      const ans = (P && P.ans || []).map(Number);
      if (nums.length !== 2 || /\bsquare|side/i.test(t) || !ans.includes(2 * (nums[0] + nums[1]))) return null;
      [C, R] = nums;
    }
    if (C === R) sq = true;
    if (R > C) [C, R] = [R, C];
    if (!(C >= 1 && R >= 1 && C <= 20 && R <= 12)) return null;
    return { C, R, u, sq };
  }
  function geo(s) {
    if (s.dm === 2) return geoPm(s);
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
      const per = cfg.per === 'sq' || cfg.per === 'rect' ? cfg.per : '';
      return { C, R, on, style: 'sq', tap: 'one', tiles, rev, unit, per };
    },
    // a set-up with no size ("Area of a 5 cm by 3 cm rectangle", "3 rows of 5", "9 × 3 =" on Area tiles): the problem's
    // own rectangle (tool audit grid_0 loaded a 6 by 4 grid and gave 24 for 15). Not for perimeter.
    // Round 2 (Fable spec 12 Dec): a perimeter question on one rectangle or square loads that rectangle from its words
    // (per: 'rect' | 'sq'), whatever size the set-up gives (grid_perimeter_0 loaded 9 by 9 for a 7 cm square).
    fromProb(c, P) {
      const t = String(P && P.text || '');
      if (/perimeter/i.test(t)) {
        const pr = perOf(t, P); if (!pr) return null;
        ['area', 'total', 'split', 'w', 'h'].forEach(x => { delete c[x]; });
        return Object.assign(c, { cols: pr.C, rows: pr.R, unit: pr.u, per: pr.sq ? 'sq' : 'rect' });
      }
      if (c.k !== 'areatiles' && !/\barea\b|rows? of/i.test(t)) return null;
      if (NONRECT.test(t)) return null;
      const w = wordsRect(t, P); if (!w) return null;
      const C = w.C, R = w.R, u = w.u;
      if (!(C >= 1 && R >= 1 && C <= 20 && R <= 12)) return null;
      // a side that is the answer ("?") stays as the set-up has it
      if (isQ(c.cols) || isQ(c.rows) || isQ(c.w) || isQ(c.h)) return null;
      const c0 = int(c.cols != null ? c.cols : c.w, NaN), r0 = int(c.rows != null ? c.rows : c.h, NaN);
      if (Number.isFinite(c0) || Number.isFinite(r0)) {
        // the set-up's own rectangle when it is the words' one (turned round is fine, except "3 rows of 5": 3 rows);
        // the text only adds the unit
        if ((c0 === C && r0 === R) || (!w.rows && c0 === R && r0 === C)) return u && c.unit == null ? Object.assign(c, { unit: u }) : null;
        // a set-up that is not the words' rectangle (grid_area_0: 8 by 6 for "6 cm by 4 cm", area 24): the words win,
        // unless the answer says otherwise
        const ans = (P.ans || []).map(Number).filter(Number.isFinite);
        if (ans.length && !ans.includes(C * R)) return null;
        ['area', 'total', 'split', 'w', 'h'].forEach(x => { delete c[x]; });
      }
      return Object.assign(c, { cols: C, rows: R, unit: u });
    },
    demo(ctx, P) {
      if (!ctx.start) return null;
      const S0 = JSON.parse(ctx.start), C = S0.C, R = S0.R, A = C * R, t = String(P && P.text || '');
      const ans = (P.ans || []).map(Number).filter(Number.isFinite);
      if (!S0.rev || !S0.rev.c || !S0.rev.r) return null;                            // a side is the answer: Try it only
      // perimeter words: the walk the edge plan, on the words' own rectangle, or no plan (round 2 area guard)
      if (/perimeter/i.test(t)) return this.perPlan(S0, P, ans);
      // the area plan only when the words ask for the area (or "rows of"), the shape is a rectangle, and rows × columns
      // is the answer: the words' rectangle, or the answer when the words give no size
      if (!/\barea\b|rows? of/i.test(t) || NONRECT.test(t) || C > 20 || R > 12) return null;
      const w = wordsRect(t, P);
      if (w ? !((w.C === C && w.R === R) || (!w.rows && w.C === R && w.R === C)) : !ans.length) return null;
      if (ans.length && !ans.includes(A)) return null;                               // never teach a number that is not the answer
      // "3 rows of 4. How many dots?": the same row count in the words' own words, no "area" and no "squares" unless
      // the problem says them
      const rw = /rows? of/i.test(t) && !/\barea\b/i.test(t), nm = rw ? ((t.match(/\b(squares|dots|counters)\b/i) || [])[1] || '').toLowerCase() : '';
      const u = S0.unit || '', side = n => u ? `${n} ${u}` : String(n), sq = u ? `square ${u}` : 'squares', E = TK.EQ, B = E.b;
      const SP = (c, x) => `<span class="dm-${c}">${x}</span>`, col = r => r % 2 ? 'g' : 'o', st = [], each = rw ? (nm ? ' ' + nm : '') : ' squares';
      st.push({ say: rw ? `There ${R > 1 ? 'are' : 'is'} ${SP('y', R)} row${R > 1 ? 's' : ''}.<br>Each row has ${SP('y', C)}${each}.`
        : u ? `The rectangle is ${SP('y', side(C))} long and ${SP('y', side(R))} wide.<br>Each small square is 1 square ${u}.`
        : `The rectangle is ${SP('y', C)} squares long and ${SP('y', R)} squares wide.`, run: S => { S.dm = 1; S.on = {}; S.col = {}; S.lit = 0; S.rev.a = false; S.ball = nm === 'dots' || nm === 'counters' ? 1 : 0; } });
      const row = r => ({ say: r === 0 ? `Count the first row: ${SP('o', C)}${each}.` : `${r * C}, then ${SP(col(r), C)} more: ${(r + 1) * C}.`, run: S => { S.lit = r + 1; }, hi: `[data-r="${r}"]` });
      if (R <= 5) for (let r = 0; r < R - 1; r++) st.push(row(r));
      else {
        st.push(row(0), row(1));
        const on = []; for (let r = 1; r < R; r++) on.push(r * C);
        st.push({ say: `Every row has ${C}. Count on in ${C}s:<br>${on.join(', ')}.`, run: S => { S.lit = R - 1; } });
      }
      const rows = `${R} row${R > 1 ? 's' : ''} of ${C}`;
      st.push({ say: (rw ? (R > 1 ? `${R} × ${C} = ${SP('a', A)}.<br>` : '') + `${rows} is ${SP('a', A)}.`
        : (R > 1 ? `${rows}.<br>${R} × ${C} = ${SP('a', A)}.<br>` : `1 row of ${C}.<br>`) + `The area is ${SP('a', A)} ${sq}.`) +
        E.end(R > 1 && R <= 6 ? `Check: ${Array(R).fill(C).join(' + ')} = ${A}.` : R > 1 ? `Check: ${C} rows of ${R} is ${A} too.` : `Check: count them, 1 to ${C}.`,
          rw ? `${rows} is ${B(A)}.` : `${rows} is ${B(A)} ${sq}.`, ''),
        run: S => { S.lit = R; S.rev.a = true; }, hi: `[data-r="${R - 1}"]` });
      const eq = rw ? done => `${E.g(R)}<span class="eq-w">row${R > 1 ? 's' : ''} of</span>${E.g(C)}<span class="eq-op">=</span>${E.a(A, done)}`
        : done => `<span class="eq-w">Area of</span>${E.g(side(C))}<span class="eq-w">by</span>${E.g(side(R))}<span class="eq-op">=</span>${E.a(A, done)}<span class="eq-w">${sq}</span>`;
      return { eq, steps: st, hint: 'Drag the round corner to make the rectangle. Tap squares to shade them.' };
    },
    // the walk the edge plan (round 2, Fable spec 12 Dec): the rectangle with its sides in yellow, a blue dot walks the
    // top and the side (orange, green), then the other 2 sides; the perimeter in blue at the end
    perPlan(S0, P, ans) {
      const t = String(P && P.text || ''), pr = perOf(t, P), C = S0.C, R = S0.R, Pm = 2 * (C + R);
      if (!S0.per || !pr || pr.C !== C || pr.R !== R) return null;                  // the picture is not the words' shape
      if (ans.length && !ans.includes(Pm)) return null;
      const sq = S0.per === 'sq', u = S0.unit || '', E = TK.EQ, B = E.b, SP = (c, x) => `<span class="dm-${c}">${x}</span>`, un = u ? ' ' + u : '';
      const st = [
        { say: 'Perimeter is the way around the shape.', run: S => { S.dm = 2; S.on = {}; S.col = {}; S.walk = 0; S.go = 0; S.rev.p = false; } },
        { say: `Walk the top: ${SP('o', C)}. Walk the side: ${SP('g', R)}.`, run: S => { S.walk = 2; S.go = 1; } },
        { say: sq ? `All 4 sides are the same: ${SP('y', C)}.` : `The other 2 sides are the same: ${SP('o', C)} and ${SP('g', R)}.`, run: S => { S.walk = 4; S.go = 1; } },
        { say: (sq ? `4 × ${C} = ${SP('a', Pm)}.` : `${C} + ${R} + ${C} + ${R} = ${SP('a', Pm)}.`) + ` The perimeter is ${SP('a', Pm + un)}.` +
            E.end(sq ? 'A square has 4 sides the same.' : 'A rectangle has 2 long sides and 2 short sides.', `The way around is ${B(Pm)}${un}.`, ''),
          run: S => { S.walk = 4; S.go = 0; S.rev.p = true; } },
      ];
      const eq = done => (sq ? `<span class="eq-w">4</span><span class="eq-op">×</span>${E.g(C)}`
        : [C, R, C, R].map(E.g).join('<span class="eq-op">+</span>')) + `<span class="eq-op">=</span>${E.a(Pm, done)}${u ? `<span class="eq-w">${u}</span>` : ''}`;
      return { eq, steps: st, hint: 'Tap squares to shade them. Count the edges around the outside.' };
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
      // round 2: nor on a shape that is not a rectangle (grid_area_2 counted 54 for a parallelogram), nor on a problem
      // whose words do not ask for squares, an area or rows (a factor question counted "24 squares" for 8)
      try { const t = String(probNow().text || '').trim(); if (/perimeter/i.test(t) || NONRECT.test(t) || (t && !/\barea\b|rows? of|squares?\b/i.test(t))) return [];
        // sides in the words ("6 cm 5 cm 7 cm") that are not this grid's columns and rows: not this picture's area
        const L = [...t.matchAll(new RegExp('(?<![\\d.])(\\d{1,2})\\s*' + UN + '\\b', 'gi'))].map(x => +x[1]);
        if (L.length && !(L.includes(ctx.s.C) && L.includes(ctx.s.R))) return []; } catch (e) { /* */ }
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
      if (ctx.s.dm === 2) return this.drawPm(ctx);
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
        // "3 rows of 4 dots" / "counters": a round counter in each place (round 2), not a square
        if (s.ball) { const k = r < lit ? (r % 2 ? 'g' : 'o') : '';
          g += `<circle class="gp-c" data-r="${r}" data-c="${c}" cx="${x + q / 2}" cy="${y + q / 2}" r="${q * 0.36}" style="fill:${k ? `var(--dm-${k})` : '#fff'};stroke:${k ? `var(--dm-${k}b)` : '#8a96a3'};stroke-width:2.5"/>`; }
        else g += `<rect class="gp-c${r < lit ? (r % 2 ? ' rg' : ' ro') : ''}" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"/>`;
      }
      const f = G.f, DXf = G.dx;
      if (!s.ball) g += `<rect class="gp-edge" x="${DXf}" y="${P}" width="${s.C * q}" height="${s.R * q}"/>`;
      const chip = (cx, cy, txt) => { const w = Math.max(64, String(txt).length * 19 + 30) * f, h = 50 * f; return `<rect class="gp-chip" x="${cx - w / 2}" y="${cy - h / 2}" width="${w}" height="${h}" rx="${10 * f}"/>` + T(cx, cy + 2, txt, 30 * f, 'gp-chipt', 'middle', 800); };
      g += chip(DXf / 2 - 4, P + s.R * q / 2, lab(s.R)) + chip(DXf + s.C * q / 2, P + s.R * q + 44 * f, lab(s.C));
      const nx = DXf + s.C * q + 34;
      for (let r = 0; r < lit; r++) g += T(nx, P + r * q + q / 2 + 2, String(s.C), Math.min(34 * f, q * 0.7), 'gp-n ' + (r % 2 ? 'g' : 'o'), 'start', 800);
      if (s.rev.a && s.R > 1) { const y = P + s.R * q + 10, val = String(s.C * s.R), bw = (val.length * 22 + 30) * f;
        g += `<line class="gp-sum" x1="${nx - 6}" y1="${y}" x2="${nx - 8 + bw}" y2="${y}"/><rect class="abox" x="${nx - 8}" y="${y + 8}" width="${bw}" height="${50 * f}" rx="10"/>` + T(nx - 8 + bw / 2, y + 8 + 25 * f + 2, val, 32 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    // walk the edge: light unit squares inside, the 4 edges (walked: thick orange top and bottom, green sides), a yellow
    // chip by each side (the far 2 once walked), the blue dot, and the perimeter in a blue box under it at the end
    drawPm(ctx) {
      const { s, v } = ctx, G = geo(s), q = G.q, f = G.f, u = s.unit, lab = n => u ? `${n} ${u}` : String(n), walk = s.walk || 0;
      const { x0, y0, w, h } = G, x1 = x0 + w, y1 = y0 + h, cn = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
      let g = '';
      for (let r = 0; r < s.R; r++) for (let c = 0; c < s.C; c++) { const [x, y] = G.at(r, c); g += `<rect class="gp-c" data-r="${r}" data-c="${c}" x="${x}" y="${y}" width="${q}" height="${q}"/>`; }
      for (let e = 0; e < 4; e++) {
        const [a, b] = [cn[e], cn[(e + 1) % 4]], on = e < walk, k = e % 2 ? 'g' : 'o';
        g += `<line data-e="${e}" x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" style="stroke:${on ? `var(--dm-${k}b)` : '#1d2733'};stroke-width:${on ? 9 * f : 4};stroke-linecap:round"/>`;
      }
      const chip = (cx, cy, txt) => { const cw = Math.max(64, String(txt).length * 19 + 30) * f, ch = 50 * f; return `<rect class="gp-chip" x="${cx - cw / 2}" y="${cy - ch / 2}" width="${cw}" height="${ch}" rx="${10 * f}"/>` + T(cx, cy + 2, txt, 30 * f, 'gp-chipt', 'middle', 800); };
      const sx = (chipW(s.R, u) / 2 + 20) * f;
      g += chip(x0 + w / 2, y0 - 42 * f, lab(s.C)) + chip(x1 + sx, y0 + h / 2, lab(s.R));
      if (walk >= 4) g += chip(x0 + w / 2, y1 + 42 * f, lab(s.C)) + chip(x0 - sx, y0 + h / 2, lab(s.R));
      // the dot: from the top left corner, round the walked edges (still, with reduce motion)
      const rm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, at = cn[walk % 4], rd = 13 * f;
      const from = walk === 2 ? 0 : 2, path = [0, 1, 2].map(k => cn[(from + k) % 4]);
      const mv = s.go && !rm && walk ? `<animateMotion dur="1.6s" fill="freeze" path="M${path.map(p => `${p[0] - at[0]},${p[1] - at[1]}`).join(' L')}"/>` : '';
      g += `<circle cx="${at[0]}" cy="${at[1]}" r="${rd}" style="fill:var(--dm-blue);stroke:#fff;stroke-width:3">${mv}</circle>`;
      if (s.rev.p) { const val = lab(2 * (s.C + s.R)), bw = (val.length * 22 + 36) * f, by = y1 + 84 * f;
        g += `<rect class="abox" x="${x0 + w / 2 - bw / 2}" y="${by}" width="${bw}" height="${56 * f}" rx="12" style="stroke:var(--dm-blue);stroke-width:3;fill:#fff"/>` + T(x0 + w / 2, by + 28 * f + 2, val, 34 * f, 'gp-ans', 'middle', 800); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rectangle ${s.C} by ${s.R}: the way around">${g}</svg>`;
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
