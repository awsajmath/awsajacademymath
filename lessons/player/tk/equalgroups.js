/* Kit tool: equalgroups (Equal groups). Key and set-up keys as before: { k: 'equalgroups', groups, each, total, item,
   answer, answers, remainder, label }. As the old tool: the unknowns are, in order, total ("?" or missing), groups, each;
   groups "?" = make groups of `each` from the total (the plates fill one group at a time); each "?" = share the total
   between `groups` plates; nothing unknown = the groups are full and any remainder is left over. answers[i] / answer give
   the "?" values; remainder is the left over.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Drag a counter onto a plate (share) or back to the
   counters to share; ring counters to make a group; tap the counters to share = share 1 to each plate (or make a group
   of `each`); tap a counter on a plate = put it back. Under the picture: Groups − / +, In each − / +, Share 1 to each (or
   Make a group); behind the gear: Do it all. Show steps: the sharing (or grouping) a round at a time.
   Colours belong to the counters (they keep them when they move) and to the plates. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, num, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size, svgPt, T } = TK.util;
  const fmt = n => TK.util.fmt ? TK.util.fmt(n) : String(n);
  if (!document.getElementById('tk-css-equalgroups')) {
    const st = document.createElement('style'); st.id = 'tk-css-equalgroups';
    st.textContent = `.wyt[data-tool="equalgroups"] .wy-pic { min-width: 100%; }
.wyt .eg-pile { fill: var(--win2); stroke: var(--line); stroke-width: 3; stroke-dasharray: 12 8; cursor: pointer; }
.wyt .eg-pile.hi { stroke: var(--accent); stroke-dasharray: none; }
.wyt .eg-plate { fill: var(--plate); stroke: var(--grid-line); stroke-width: 4; cursor: pointer; }
.wyt .eg-rim { fill: none; stroke: var(--line); stroke-width: 3; pointer-events: none; }
.wyt .eg-plate.hi, .wyt .eg-plate.sel { stroke: var(--accent); stroke-width: 7; }
.wyt .eg-it { cursor: grab; }
.wyt .eg-c { stroke: var(--grid-edge); stroke-width: 2; }
.wyt .eg-shine { fill: #ffffff; fill-opacity: .45; pointer-events: none; }
.wyt .eg-it.sel .eg-c { stroke: var(--accent); stroke-width: 5; }
.wyt .eg-n { fill: var(--muted); font-weight: 700; pointer-events: none; }
.wyt .eg-n.eg-na { fill: #1857b8; font-weight: 900; }
.wyt .eg-n.eg-nr { fill: var(--ink); font-weight: 800; }
.wyt .eg-plate.eg-out { stroke: #1857b8; stroke-width: 10; }
.wyt .eg-big { fill: var(--ink); font-weight: 800; pointer-events: none; }
/* every label at least 16 px at normal size, growing with A+ (tool audit: small text) */
.wyt[data-tool="equalgroups"] .wy-tb, html.aplus .wyt[data-tool="equalgroups"].narrow .wy-f, .wyt[data-tool="equalgroups"] .wy-f, .wyt[data-tool="equalgroups"] .wy-note, .wyt[data-tool="equalgroups"] .wy-c .wy-cl.wy-cl { font-size: max(16px, calc(18px * var(--z, 1))); }
.wyt[data-tool="equalgroups"] .wy-bar :is(.wy-b, .wy-eye) { font-size: max(16px, calc(19px * min(var(--z, 1), 1.2))); }`;
    document.head.appendChild(st);
  }
  const RED = '#e63946', W = 1200, PILE = { x: 30, y: 8, w: W - 60 }, IR = 15, ISP = 40, PER_ROW = 26;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fin = v => typeof v === 'number' && isFinite(v);
  const pileOf = s => s.items.filter(it => it.g < 0);
  const inG = (s, k) => s.items.filter(it => it.g === k);
  const counts = s => Array.from({ length: s.G }, (_, k) => inG(s, k).length);
  const eachOf = s => { const c = counts(s); return c.length && c.every(x => x === c[0]) ? c[0] : null; };
  const done = s => s.mode === 'group' ? pileOf(s).length < Math.max(1, s.E) : pileOf(s).length < Math.max(1, s.G);
  // the tool draws counters up to 20 plates, 40 on a plate, 40 left over; past that the set-up is "big": the plates carry
  // their number (no counters), and Load never cuts the problem's numbers (round 2 spec: 43 × 3 was loaded as 3 groups of 40)
  const MAXG = 20, MAXE = 40, MAXR = 40;
  // the Show me plans for groups of (multiply, count in 2s / 5s / 10s, missing factor) work up to 12 plates and 12 on a plate
  const LIM = 12;
  const young = () => /^(PK|K|G?1)$/.test(String((TK.util.grade && TK.util.grade()) || '').replace(/^GRADE\s*/, ''));
  const near = (a, b) => Math.abs(a - b) < 1e-9;
  const intOf = x => parseInt(String(x).replace(/,/g, ''), 10);
  const FW = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fourth: 4, fourths: 4 };
  const NW = { a: 1, one: 1, two: 2, three: 3, four: 4, five: 5 };
  // "half of 14", "a quarter of 20", "three quarters of 8", "1/4 of 20", "3/4 of 8": { n, d, N, nm } (nm: the problem's words)
  function fracOf(text) {
    const t = String(text || '');
    let m = t.match(/(?<![\d.])(\d+)\s*\/\s*(\d+)\s+of\s+(?:the\s+)?(\d[\d,]*)(?![\d\/]|[.,]\d)/i);
    if (m) return { n: +m[1], d: +m[2], N: intOf(m[3]), nm: `${m[1]}/${m[2]}` };
    m = t.match(/\b(?:(a|one|two|three|four|five)\s+)?(half|halves|thirds?|quarters?|fourths?)\s+of\s+(?:the\s+)?(\d[\d,]*)(?![\d\/]|[.,]\d)/i);
    if (!m) return null;
    const w = m[2].toLowerCase(), n = m[1] ? NW[m[1].toLowerCase()] : 1;
    return { n, d: FW[w], N: intOf(m[3]), nm: (m[1] ? m[1].toLowerCase() + ' ' : w === 'half' ? '' : 'a ') + w };
  }
  const cap = x => x.charAt(0).toUpperCase() + x.slice(1);
  // the problem asks for a ×: "3 × 4 =" (either order) or "4 groups of 3" / "3 rows of 4"; returns [first, second] as written
  function mulOf(P, G, E) {
    const ex = P.ex;
    if (ex && ex.op === '*' && ex.miss == null && Number.isInteger(ex.a) && Number.isInteger(ex.b)) {
      if (ex.r != null && !near(ex.r, G * E)) return null;
      if (ex.a === G && ex.b === E) return { a: ex.a, b: ex.b, x: true };
      if (ex.a === E && ex.b === G) return { a: ex.a, b: ex.b, x: true };
      return null;
    }
    if (ex) return null;
    const m = String(P.text || '').match(/(?<![\d.,])(\d+)\s+(?:equal\s+)?(?:groups?|rows?|lots?|sets?)\s+of\s+(\d+)(?![\d.,]\d)/i);
    return m && +m[1] === G && +m[2] === E ? { a: G, b: E, x: false } : null;
  }
  // "Count in 5s", "Count the fingers in 5s": the step size, when it is the plates' size
  function skipOf(P, E) {
    const t = String(P.text || ''); if (!/\bcount/i.test(t)) return false;
    return [...t.matchAll(/\bin\s+(\d+)s\b/gi)].some(m => +m[1] === E);
  }
  // "4 × ? = 24" or "? × 4 = 24": the known factor, the product, and where the box is
  function mfOf(P) {
    const ex = P.ex, xa = P.exA;
    if (ex && ex.op === '*' && ex.miss === 'b' && Number.isInteger(ex.a) && Number.isInteger(ex.r)) return { k: ex.a, r: ex.r, pos: 'b' };
    if (xa && xa.op === '*' && Number.isInteger(xa.b) && Number.isInteger(xa.r)) return { k: xa.b, r: xa.r, pos: 'a' };
    return null;
  }
  let LBL = 22;               // the pile label's size (drawing units): it grows in a small room and with A+
  let HT = 0;                 // the drawing's height that matches its room's shape (W wide), 0 until the room is known
  // the plates (and their counters) as big as the room's shape allows (Tim, 4 Dec: the picture fills the tool area): the
  // plates per row that draw them biggest, the plates as tall as the room's height lets them, the counters about 80% of their cell
  function lay(s) {
    const np = pileOf(s).length;
    // Share and group (tool audit redesign 4, Tim 11 Dec): the counters to share stand in a column at the right ("Left over"
    // once sharing stops), the plates fill the rest; a finished picture with nothing left over has no column
    // Show me (design review 12 Dec): the column only while it has counters to share or a remainder to show; with none
    // the plates take its room
    const side = (s.mode !== 'show' && !(s.dmNoPile && np === 0)) || np > 0;
    // Show me's groups-of plans and a big set-up have no counters to share: no "Left over" strip
    const noPile = !side && (s.dmNoPile || s.big);
    const pr = side ? clamp(Math.ceil(Math.sqrt(np / 1.6)), 4, 8) : PER_ROW, prow = Math.max(1, Math.ceil(np / pr));
    const pileH = side ? 30 + LBL + prow * ISP : noPile ? 0 : np ? 42 + LBL + Math.ceil(np / PER_ROW) * ISP : 24 + LBL;
    const pile = side ? { x: W - (pr * ISP + 40) - 10, y: 8, w: pr * ISP + 40, h: pileH } : { x: PILE.x, y: PILE.y, w: PILE.w, h: pileH };
    const AW = side ? pile.x - 24 : W;
    const mx = Math.max(s.E, ...counts(s), 1), cols = Math.ceil(Math.sqrt(mx)), rows = Math.ceil(mx / cols), n = Math.max(cols, rows);
    const y0 = side || noPile ? 14 : PILE.y + pileH + 30, G = Math.max(1, s.G);
    const GAP = s.dmNoPile ? 64 : 34;     // Show me's running numbers (2, 4, 6) sit under the plates: more room between rows
    const one = per => {
      const slot = AW / Math.max(per, 3), nR = Math.ceil(G / per);
      const isp0 = Math.min(ISP, (slot * 0.8) / (cols + 0.6)), R0 = clamp(n * isp0 * 0.62 + 26, 70, slot / 2 - 12);
      const hFit = HT ? ((HT - y0 - 6) / nR - GAP) / 2 : 0, R = Math.max(R0, Math.min(slot / 2 - 12, hFit, 260));
      const isp = Math.max(isp0, Math.min(slot * 0.9 / (cols + 0.2), (R - 14) / ((n - 1) * 0.707 + 0.55)));
      return { per, slot, nR, R, isp };
    };
    const base = s.G <= 6 ? G : Math.min(6, Math.ceil(G / Math.ceil(G / 6)));
    let best = one(base);
    if (HT) for (let nR = 1; nR <= Math.min(4, G); nR++) { const c = one(Math.ceil(G / nR)); if (c.per <= 10 && c.R > best.R * 1.03) best = c; }
    const { per, slot, nR, R, isp } = best, rowH = 2 * R + GAP;
    const plate = k => { const row = Math.floor(k / per), n = Math.min(per, s.G - row * per), col = k % per; return [AW / 2 + (col - (n - 1) / 2) * slot, y0 + R + row * rowH]; };
    return { pileH, per, R, isp, plate, H: Math.max(y0 + nR * rowH + 6, pile.y + pile.h + 8), cols, side, pile, pr, noPile };
  }
  function posOf(s, L) {      // every counter's place in drawing units
    const out = {}, p = pileOf(s), Q = L.pile, k0 = L.side ? L.pr : PER_ROW;
    p.forEach((it, i) => { out[it.id] = [Q.x + 20 + (i % k0) * ISP + ISP / 2, Q.y + 26 + LBL + Math.floor(i / k0) * ISP]; });
    for (let k = 0; k < s.G; k++) {
      const a = inG(s, k), n = a.length, cols = Math.max(1, Math.ceil(Math.sqrt(n))), rows = Math.ceil(n / cols), [cx, cy] = L.plate(k);
      a.forEach((it, i) => { out[it.id] = [cx + ((i % cols) - (cols - 1) / 2) * L.isp, cy + (Math.floor(i / cols) - (rows - 1) / 2) * L.isp]; });
    }
    return out;
  }
  function addItems(s, n, g) { for (let i = 0; i < n; i++) s.items.push({ id: s.nx++, g }); }
  function build(s, G, E, inGroups, pile) { s.items = []; s.nx = 0; s.G = G; s.E = E; for (let k = 0; k < G; k++) addItems(s, inGroups ? E : 0, k); addItems(s, pile, -1); }

  const def = {
    key: 'equalgroups', title: 'Share and group', icon: '🍽', place: 'band', kit: 'Counting', headH: 0, winId: 'p-equalgroups', fluid: 'both',
    winW: (ctx, AW) => Math.min(1200, AW * 0.85),
    swatches: [[RED, 'Red (the counters)']].concat(TK.util.COLORS),
    init(cfg) {
      const st = Object.assign({ groups: 3, each: 4 }, cfg);
      const tq = isQ(st.total) || st.total == null || st.total === '', gq = isQ(st.groups), eq = isQ(st.each);
      const nq = (tq ? 1 : 0) + (gq ? 1 : 0) + (eq ? 1 : 0), tn = num(st.total, NaN), gn = num(st.groups, NaN), en = num(st.each, NaN);
      let G = gn, E = en, rem = num(st.remainder, NaN);
      if (gq && fin(tn) && fin(en) && en > 0) { G = Math.floor(tn / en); if (!fin(rem)) rem = tn - G * en; }
      if (eq && fin(tn) && fin(gn) && gn > 0) { E = Math.floor(tn / gn); if (!fin(rem)) rem = tn - gn * E; }
      const pick = (i, v) => Array.isArray(st.answers) && st.answers[i] != null ? String(st.answers[i]) : st.answer != null && nq === 1 ? String(st.answer) : String(v);
      let i = tq ? 1 : 0;
      const gA = gq ? pick(i++, G) : null, eA = eq ? pick(i++, E) : null;
      if (!fin(G)) G = num(gA, 3); if (!fin(E)) E = num(eA, 4);
      G = Math.max(1, Math.round(G) || 3); E = Math.max(0, Math.round(E) || 0);
      if (!fin(rem)) rem = fin(tn) ? Math.max(0, tn - G * E) : 0;
      rem = Math.max(0, Math.round(rem));
      // too many to draw as counters: keep the problem's own numbers (never cut 43 to 40), the plates carry the number
      if (G > MAXG || E > MAXE || rem > MAXR) {
        const TB = G * E + rem, b = { big: true, item: st.item ? String(st.item) : '', mode: 'show', G, E, bigR: rem, bigT: TB, items: [], nx: 0,
          hasR: rem > 0 || st.remainder != null, rev: {}, unk: { g: gq, e: eq, t: tq, r: true } };
        b.ans = { g: gA != null ? gA : String(G), e: eA != null ? eA : String(E), t: tq ? pick(0, TB) : String(st.total != null ? st.total : TB), r: String(rem) };
        if (!gq) b.rev.g = true; if (!eq) b.rev.e = true; if (!tq) b.rev.t = true;
        return b;
      }
      const T0 = G * E + rem, s = { item: st.item ? String(st.item) : '', mode: gq ? 'group' : eq ? 'share' : 'show', hasR: rem > 0 || st.remainder != null, rev: {}, unk: { g: gq, e: eq, t: tq, r: true } };
      s.ans = { g: gA != null ? gA : String(G), e: eA != null ? eA : String(E), t: tq ? pick(0, T0) : String(st.total != null ? st.total : T0), r: String(rem) };
      if (s.mode === 'group') build(s, 0, E, false, T0); else if (s.mode === 'share') build(s, G, E, false, T0); else build(s, G, E, true, rem);
      if (s.mode === 'group') s.E = E;
      if (!gq) s.rev.g = true; if (!eq) s.rev.e = true; if (!tq) s.rev.t = true;
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.items = s.items || []; s.nx = s.nx || s.items.reduce((a, it) => Math.max(a, it.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, d = done(s), e = eachOf(s), w = s.item ? ` (${s.item})` : '';
      if (s.big) return [{ k: 'g', label: 'Groups', val: fmt(s.G) }, { k: 'e', label: 'In each' + w, val: fmt(s.E) }, { k: 't', label: 'Total', val: fmt(s.bigT), big: true }]
        .concat(s.hasR ? [{ k: 'r', label: 'Left over', val: fmt(s.bigR) }] : []);
      const v = (k, m) => !d && (s.unk || {})[k] ? s.ans[k] : m;   // a "?" of the problem shows its answer until the picture is finished
      const out = [{ k: 'g', label: 'Groups', val: v('g', String(s.G)) }, { k: 'e', label: 'In each' + w, val: v('e', e == null ? 'not equal' : String(e)) },
        { k: 't', label: 'Total', val: String(s.items.length), big: true }];
      if (s.hasR) out.push({ k: 'r', label: 'Left over', val: v('r', String(pileOf(s).length)) });
      return out;
    },
    controls(ctx) {
      const s = ctx.s, p = pileOf(s), e = eachOf(s);
      if (s.big) return [];      // the numbers are the problem's: no − / + that would change them
      return [
        { t: 'step', k: 'g', label: 'Groups', val: s.G, html: ctx.shown('g') ? String(s.G) : '?', min: 1, max: 20, inc: () => this.step(ctx, 'g', 1), dec: () => this.step(ctx, 'g', -1) },
        { t: 'step', k: 'e', label: 'In each', val: e == null ? 0 : e, html: e == null ? '…' : ctx.shown('e') ? String(e) : '?', min: 0, max: 40, inc: () => this.step(ctx, 'e', 1), dec: () => this.step(ctx, 'e', -1) },
        p.length && s.mode !== 'group' ? { t: 'btn', k: 'share', label: 'Share 1 to each', ic: 'next', pri: true, dis: !s.G || p.length < s.G, why: 'There are not enough to give every group one more', run: () => this.shareRound(s) } : null,
        p.length && s.mode === 'group' ? { t: 'btn', k: 'make', label: `Make a group of ${s.E}`, ic: 'make', pri: true, dis: !s.E || p.length < s.E || s.G >= 20, why: s.G >= 20 ? 'That is the most groups (20)' : `You need ${s.E} counters to make a group`, run: () => this.makeGroup(s, null) } : null,
        { t: 'btn', k: 'all', label: 'Do it all', ic: 'fill', opt: true, dis: done(s), why: 'There are not enough left to go on', run: () => this.finish(s) },
      ];
    },
    // what the model shows (tools_touch_test): the plates and the counters (how many), the readings on show
    // (the counters are there to count: their number is written only once the total is shown)
    shows(ctx) { const s = ctx.s; if (s.D && ctx.mode === 'show') return window.AwsajArr.words1(ctx).flatMap(t => (t.match(/\d[\d,]*/g) || []).map(x => x.replace(/,/g, ''))); if (s.big) return def.read(ctx).filter(it => ctx.shown(it.k)).map(it => it.val); const out = [String(s.G)], e = eachOf(s); if (s.mode === 'group') out.push(String(s.E)); if (e != null && done(s)) out.push(String(e)); def.read(ctx).forEach(it => { if (ctx.shown(it.k)) out.push(it.val); }); return out; },
    // a total that is the problem's answer (not one it gives) becomes a "?"
    hideAnswer(cfg, A) { if (!cfg.remainder && cfg.total != null && !isQ(cfg.total) && A.hit(num(cfg.total, NaN)) && cfg.groups != null && cfg.each != null && !isQ(cfg.groups) && !isQ(cfg.each)) cfg.total = '?'; return cfg; },
    // a ÷ problem whose set-up misses its numbers (26 ÷ 4 loaded as 6 groups of 4): share a between b plates (TOOLS_HANDOFF job 2)
    fromSum(c, ex) {
      if (ex.op !== '/' || !Number.isInteger(ex.a) || !Number.isInteger(ex.b) || ex.b < 1 || ex.a < 1 || ex.a > 120 || ex.b > 20) return null;
      const t = num(c.total, NaN), gq = isQ(c.groups), eq = isQ(c.each);
      if (t === ex.a && ((eq && num(c.groups, NaN) === ex.b) || (gq && num(c.each, NaN) === ex.b))) return null;
      return gq && num(c.each, NaN) === ex.b ? { total: ex.a, each: ex.b, groups: '?', item: c.item } : { total: ex.a, groups: ex.b, each: '?', item: c.item };
    },
    /* round 2 (spec 12 Dec, section 4): the problem's own words decide what Load sets up.
       "Half of 14", "1/4 of 20", "3/4 of 8": share the amount between the fraction's plates (the answer is not on the plates yet).
       "4 × ? = 24" / "? × 4 = 24": share 24 between 4 plates. "Share the dates" with groups and each given: share them.
       A × problem or a count in 2s / 5s / 10s whose total is the answer: the total becomes a "?". */
    fromProb(c, P) {
      const ARR = window.AwsajArr, r = def.fromWords(c, P), c1 = r || c; if (!ARR || !P || !P.text) return r;
      const T0 = num(c1.total, NaN), G0 = num(c1.groups, NaN), E0 = num(c1.each, NaN), it = c.item, gv = P.gives || [], inG2 = v => gv.some(x => near(x, v));
      const Gn = isQ(c1.groups) && T0 && E0 ? Math.floor(T0 / E0) : G0, En = isQ(c1.each) && T0 && G0 ? Math.floor(T0 / G0) : E0; if (!(Gn >= 1 && En >= 1)) return r;
      const fd = P.text.match(/(?<!\d)(\d+)\/(\d+)\s*÷\s*(\d+)(?!\d|\/)/); if (fd && +fd[1] % +fd[3] === 0 && +fd[1] <= 40) return G0 === +fd[3] && T0 === +fd[1] && isQ(c1.each) ? r : { groups: +fd[3], each: '?', total: +fd[1], answer: +fd[1] / +fd[3], item: it };
      const NN = isQ(c1.total) || !T0 ? null : T0, at = (x, y) => { try { return ARR.goal(P, x, y, x * y, { N: NN && NN >= x * y && NN < x * y + Math.max(x, y) ? NN : null }); } catch (e) { return null; } };
      let R = Gn, C = En, g = at(R, C), moved = false;
      // "Circle groups of 3. 18 ÷ 3 =": make groups of 3 (not 3 plates)
      if (g && g.kind === 'div' && R !== C && new RegExp(`groups? of ${g.b}(?!\\d)|in ${g.b}s\\b`, 'i').test(P.text) && near(g.b, R)) { const h = at(C, R); if (h && h.kind === 'div' && h.by === 'group') { [R, C] = [C, R]; g = h; } }
      if (!g && !(inG2(Gn) && inG2(En))) { const b = ARR.fitRC(P, Gn, En); if (b && (!gv.length || [b.rows, b.cols, b.rows * b.cols].some(inG2))) { R = b.rows; C = b.cols; g = at(R, C); moved = true; } }
      if (!g || R > 60) return r;
      const T1 = R * C + (g.rem || 0);
      if (g.kind === 'div' && g.by === 'share' || g.kind === 'frac' && g.by === 'r') return isQ(c1.each) && G0 === R && T0 === T1 ? r : { groups: R, each: '?', total: T1, answer: C, item: it };
      if (g.kind === 'div') return isQ(c1.groups) && E0 === C && T0 === T1 ? r : { groups: '?', each: C, total: T1, answer: R, item: it };
      return moved && g.kind !== 'miss' ? { groups: R, each: C, total: '?', answer: R * C, item: it } : r;
    },
    fromWords(c, P) {
      if (!P) return null;
      const t = String(P.text || ''), G = num(c.groups, NaN), E = num(c.each, NaN), T0 = num(c.total, NaN), it = c.item;
      const rel = (a, b) => G === a || T0 === b || (fin(G) && fin(E) && G * E === b);
      const f = fracOf(t);
      if (f) {
        if (f.d >= 2 && f.d <= MAXG && f.n >= 1 && f.n < f.d && f.N >= 1 && f.N % f.d === 0 && f.N / f.d <= MAXE && rel(f.d, f.N)) {
          if (isQ(c.each) && G === f.d && T0 === f.N) return null;
          return { groups: f.d, each: '?', total: f.N, answer: f.N / f.d, item: it };
        }
        return null;
      }
      const mf = mfOf(P);
      if (mf) {
        if (mf.k >= 1 && mf.k <= MAXG && mf.r >= 1 && mf.r % mf.k === 0 && mf.r / mf.k <= MAXE && (rel(mf.k, mf.r) || (G === mf.r / mf.k && E === mf.k))) {
          if (isQ(c.each) && G === mf.k && T0 === mf.r) return null;
          return { groups: mf.k, each: '?', total: mf.r, answer: mf.r / mf.k, item: it };
        }
        return null;
      }
      const show = fin(G) && fin(E) && !isQ(c.groups) && !isQ(c.each) && !(num(c.remainder, 0) > 0) && (!fin(T0) || T0 === G * E);
      if (!show || G < 1 || E < 1 || G > MAXG || E > MAXE) return null;
      // "What if there are 3 plates? Share the dates.": a share, when the plates' number is in the words
      if (/\bshar(e|es|ed|ing)\b/i.test(t) && !(P.ex && P.ex.op) && !/groups?\s+of\s+\d/i.test(t) && (t.match(/\d+/g) || []).some(x => +x === G)) {
        const ans = P.ans || []; if (ans.length && !ans.some(x => near(x, E))) return null;
        return { groups: G, each: '?', total: G * E, answer: E, item: it };
      }
      if (fin(T0) && T0 === G * E && (mulOf(P, G, E) || skipOf(P, E))) return Object.assign({}, c, { total: '?', answer: G * E });
      return null;
    },
    /* Show me (tool audit redesign 4, Tim 11 Dec): share one at a time ("put 1 on each plate"), or make groups of the size,
       until you cannot; what stays is left over; the last step lands on the answer (6 r 2), blue under the plates. */
    /* Every other kind (22 Dec: groups of, stories, a second sum after the first, the missing number, counting in 2s, is it a
       factor) comes from the shared reader and plans (AwsajArr, array.js), drawn on plates. The share with its pile of counters
       stays for a plain ÷ and a fraction of an amount. */
    demo(ctx, P) {
      if (!ctx.start) return null; P = P || {};
      // 2/7 of a number is 20: the 20 is shared into 2 parts, never into 7
      if (window.AwsajArr && /(?<![\d/])[2-9]\/\d+ of a number is/i.test(String(P.text || ''))) { const w = window.AwsajArr.more(P, { look: 'plates' }); if (w && w.kind === 'whole') return w; }
      const ARR = window.AwsajArr, S0 = JSON.parse(ctx.start), T0 = S0.big ? S0.bigT : S0.items.length;
      const R = S0.mode === 'group' ? Math.floor(T0 / S0.E) : S0.G, C = S0.mode === 'share' ? Math.floor(T0 / S0.G) : S0.E;
      let G = null; try { G = ARR && R >= 1 && C >= 1 ? ARR.goal(P, R, C, R * C, { N: T0 }) : null; } catch (e) { G = null; }
      const plain = !G || (!G.pre.length && !G.post.length && !G.verdict && (G.kind === 'div' ? (G.by === 'share') === (S0.mode === 'share') : G.kind === 'frac' ? !G.left && G.by === 'r' : G.kind === 'miss' && G.by === 'r'));
      const lab = String(P.text || ''), V = !G && ARR ? ARR.vals(P) : [], Q0 = S0.mode === 'group' ? R : C, f0 = fracOf(lab);
      const odd = /use this to find/i.test(lab) || !G && (/prime|factor|perimeter|average|mean\b|mode\b|%|ratio|\d : \d|fourths \(/i.test(lab) || (!f0 && ARR && ARR.known(P) && !/\d\s*÷\s*\d+ =/.test(lab)) || (!f0 && V.length && !V.some(x => near(x, Q0))));
      const old = plain && S0.mode !== 'show' && !S0.big && !odd && !(G && G.kind === 'frac' && !(f0 && f0.n === G.n && f0.d === G.d)) ? def.demoShare(ctx, P) : null;
      if (old) return def.moves(old, P);
      if (!G && S0.mode === 'show' && ARR && !S0.big) {
        const e = eachOf(S0), mu = e == null || pileOf(S0).length ? null : mulOf(P, S0.G, e), an = V;
        if (mu && !ARR.known(P) && !/True.*False|\bprime\b|which/i.test(lab) && (!an.length || an.some(x => near(x, S0.G * e)))) G = { kind: mu.x ? 'mul' : 'rows', word: 'groups', a: mu.a, b: mu.b, R: S0.G, C: e, T: S0.G * e, pre: [], post: [], rem: 0, u: 'r', end: S0.G * e };
      }
      return (G && ARR ? ARR.plan(G, { look: G.kind === 'area' || G.kind === 'square' ? 'tiles' : 'plates' }) : null) || (ARR ? ARR.more(P, { look: 'plates', G: S0.G, gs: S0.mode === 'show' && !S0.big && !pileOf(S0).length ? counts(S0) : null }) : null);
    },
    // the share's steps with their moves: the counters go from the pile to the plates
    moves(p, P) {
      const m = String(P.text || '').match(/(?<!\d)(\d+)\/(\d+)\s*÷\s*(\d+)/), U = { 2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 11: 'elevenths', 12: 'twelfths' };
      if (m) { if (!U[m[2]] || +m[1] % +m[3]) return null; const q = +m[1] / +m[3], fr = `${q}/${m[2]}`, E = TK.EQ;      // 4/5 ÷ 2: 4 fifths shared by 2 is 2 fifths
        p = { eq: d => `${E.g(m[1] + '/' + m[2])}${E.op('/')}${E.g(m[3])}<span class="eq-op">=</span>${E.a(fr, d)}`, steps: p.steps.map((x, i) => Object.assign({}, x, i === 0 ? { say: `<span class="dm-y">${m[1]} ${U[m[2]]}</span> to share. <span class="dm-y">${m[3]}</span> plates.<br>Each counter is 1/${m[2]}.` } : i === p.steps.length - 1 ? { say: `<span class="dm-a">${q} ${U[m[2]]}</span> on each plate.<br>${m[0]} = <span class="dm-a">${fr}</span>.` + E.end(`Every counter is 1/${m[2]}, before and after.`, `<b>${m[1]}</b> ${U[m[2]]} shared by <b>${m[3]}</b> is <b>${q}</b> ${U[m[2]]}.`) } : {})) }; }
      p.steps.forEach((x, i) => { x.anim = ctx => {
        const M = window.AwsajMotion, svg = ctx.svg(), a = (ctx._egAt || {})[i], b = (ctx._egAt || {})[i + 1]; if (!M || !svg) return null; const q = M.seq(svg);
        const mv = a && b ? ctx.s.items.filter(it => it.g >= 0 && a.g[it.id] != null && a.g[it.id] !== it.g) : [], nth = {}, L = [];
        // sharing: one for every plate, then the next one for every plate; grouping: one full group, then the next
        mv.forEach(it => { nth[it.g] = (nth[it.g] || 0) + 1; L.push([ctx.s.mode === 'group' ? it.g * 1000 + nth[it.g] : nth[it.g] * 1000 + it.g, it]); });
        L.sort((u, v) => u[0] - v[0]); const gap = Math.min(300, 6000 / Math.max(1, L.length));
        L.forEach(([, it], k) => { const el = svg.querySelector(`[data-i="${it.id}"]`), A = a.P[it.id], B = b.P[it.id], ms = k * gap + 560, off = { transform: `translate(${(A[0] - B[0]).toFixed(1)}px,${(A[1] - B[1]).toFixed(1)}px)` };
          q.to(el, [Object.assign({ offset: 0 }, off), Object.assign({ offset: k * gap / ms }, off), { transform: 'translate(0,0)', offset: 1 }], { ms, with: k > 0 }); });
        const n = [...svg.querySelectorAll('.eg-na, .eg-n')]; if (n.length) q.fade(n); const o = [...svg.querySelectorAll('.eg-out')]; if (o.length) q.draw(o);
        return q.play(); }; });
      return p;
    },
    demoShare(ctx, P) {
      if (!ctx.start) return null;
      const S0 = JSON.parse(ctx.start); if (S0.big) return null;     // too many to draw: no plan (never cut numbers)
      P = P || {};
      if (S0.mode !== 'share' && S0.mode !== 'group') return null;
      const N0 = S0.items.length, w = S0.item ? ' ' + S0.item : '';
      const SP = (k, x) => `<span class="dm-${k}">${x}</span>`, E = TK.EQ, eqOp = '<span class="eq-op">=</span>';
      const share = S0.mode === 'share', D = share ? S0.G : S0.E; if (!(D >= 1) || !N0) return null;
      const Q = Math.floor(N0 / D), R = N0 - Q * D, A = R ? `${Q} r ${R}` : String(Q);
      if (!Q || Q > 40 || (!share && Q > 20)) return null;
      const ans = P.ans || [];
      // dmNoPile: with nothing left over, the "Left over" column goes once every counter is shared (design review 12 Dec)
      const reset = X => { X.items.forEach(it => { it.g = -1; }); if (!share) X.G = 0; X.rev = {}; X.dmA = false; X.dmHide = true; X.dmOut = 0; X.dmNoPile = !R; };
      const one = X => share ? def.shareRound(X) : def.makeGroup(X, null);
      const all = X => { let n = 0; while (!done(X) && n++ < 999) one(X); };
      // fraction of an amount (round 2): the share with fraction words; the problem's fraction must be these plates
      const f = share ? fracOf(P.text) : null;
      if (f) return def.demoFrac(S0, P, f, { reset, all, one });
      // missing factor (round 2): "4 × ? = 24" is 24 shared between 4 plates; the last line is the × fact
      const mf = mfOf(P);
      if (mf && !(share && !R && mf.k === D && mf.r === N0 && D <= LIM && Q <= LIM)) return null;
      if (ans.length && !ans.some(x => Math.abs(x - Q) < 1e-9)) return null;
      const TY = (window.AwsajArr || {}).try || {}, PD = { look: 'plates', dc: '#e63946', nm: share ? 'plate' : 'group', R: share ? D : Q, C: share ? Q : D, head: share ? null : { t: `${D} in each group`, k: 'y' } }, no = () => false;
      const steps = [{ try: false, say: share ? `${SP('y', N0)} to share. ${SP('y', D)} plates.` : `${SP('y', N0)}${w}. Make groups of ${SP('y', D)}.`, run: reset }];
      steps.push({ say: share ? `Share. Put ${SP('o', 1)} on each plate.<br>Keep going until you cannot share.` : `Make a group of ${SP('o', D)}.<br>Keep going until you cannot.`, run: X => { reset(X); one(X); }, try: (share ? TY.deal && TY.deal(PD, `Put ${SP('o', 1)} on each plate.`, N0, { once: true }) : Q === 1 && TY.rows ? null : false) || no });
      if (Q > 1) steps.push({ say: share ? `Keep sharing: ${SP('o', 1)} more on each plate.` : `Keep making groups of ${SP('o', D)}.`, run: X => { reset(X); all(X); }, try: (share ? TY.deal && TY.deal(PD, R ? `Keep sharing until you can't fill every plate.` : `Keep sharing until all ${SP('y', N0)} are used.`, N0, { from: 1 }) : TY.rows && TY.rows(PD, `Keep making groups of ${SP('y', D)}. Tap + to add a group.`, { from: 1, of: N0 })) || no });
      if (R) steps.push({ say: share ? `${SP('g', R)} left. ${R} is less than ${D}.<br>We cannot share again.` : `${SP('g', R)} left. ${R} is less than ${D}.<br>Not enough for a group.`, run: X => { reset(X); all(X); }, try: { ask: `[[${R}]] left. That is less than ${D}.<br>${share ? 'We cannot share again.' : 'Not enough for a group.'}`, hint: 'Count what is left over.' } });
      const tail = R ? `<br>${SP('a', R)} left over.` : '', B = TK.EQ.b;
      const fin2 = X => { reset(X); all(X); X.dmHide = !share; X.dmA = true; Object.assign(X.rev, { g: true, e: true, t: true, r: true }); };
      if (mf) {
        const fact = mf.pos === 'b' ? `${D} × ${SP('a', Q)} = ${N0}` : `${SP('a', Q)} × ${D} = ${N0}`, factB = mf.pos === 'b' ? `${D} × ${B(Q)} = ${N0}` : `${B(Q)} × ${D} = ${N0}`;
        steps.push({ say: `${SP('a', Q)} on each plate.<br>${fact}.${E.end(`${D} groups of ${Q} make ${N0}.`, `${factB}.`)}`, run: fin2 });
        return { eq: d2 => mf.pos === 'b' ? `${E.g(D)}${E.op('*')}${E.a(Q, d2)}${eqOp}${E.g(N0)}` : `${E.a(Q, d2)}${E.op('*')}${E.g(D)}${eqOp}${E.g(N0)}`, steps };
      }
      // Pre-K to grade 1 have not met ÷ yet: the sum is in words ("8 shared by 2")
      const yg = young(), dv = yg ? (share ? ' shared by ' : ' in groups of ') : ' ÷ ';
      const youngWhy = share ? `Every plate has the same number: ${Q}.${R ? ` ${R} left ${R === 1 ? 'is' : 'are'} not enough to share.` : ''}` : `Every group has the same number: ${D}.${R ? ` ${R} left ${R === 1 ? 'is' : 'are'} not enough for a group.` : ''}`;
      const end = TK.EQ.end(yg ? youngWhy : share ? `Check: ${D} × ${Q} = ${D * Q}${R ? `, and ${D * Q} + ${R} = ${N0}` : ''}.` : `Check: ${Q} × ${D} = ${Q * D}${R ? `, and ${Q * D} + ${R} = ${N0}` : ''}.`,
        share ? `${N0} shared by ${D} is ${B(Q)} each${R ? `, ${B(R)} left` : ''}.` : `${B(Q)} groups of ${D} in ${N0}${R ? `, ${B(R)} left` : ''}.`,
        share ? '' : '');
      steps.push({ say: share ? `${SP('a', Q)} on each plate.${tail}<br>${N0}${dv}${D} = ${SP('a', A)}.${end}` : `${SP('a', Q)} groups of ${D}.${tail}<br>${N0}${dv}${D} = ${SP('a', A)}.${end}`, run: fin2 });
      if (steps.length < 2 || steps.length > 6) return null;
      return { eq: done2 => `${E.g(N0)}${yg ? `<span class="eq-w">${share ? 'shared by' : 'in groups of'}</span>` : E.op('/')}${E.g(D)}${eqOp}${E.a(A, done2)}`, steps };
    },
    /* Fraction of an amount (round 2 spec): "Half means 2 equal groups." / "Share 14. Put 1 on each plate. Keep going." /
       "7 on each plate. Half of 14 is 7."; a non-unit fraction (3/4 of 8) has one more step: its 3 plates outlined blue. */
    demoFrac(S0, P, f, h) {
      const N = S0.items.length, d = S0.G, SP = (k, x) => `<span class="dm-${k}">${x}</span>`, E = TK.EQ, B = E.b;
      if (f.d !== d || f.N !== N || N % d || f.n < 1 || f.n >= d) return null;
      const q = N / d, A = f.n * q, ans = P.ans || [];
      if (q > MAXE || (ans.length && !ans.some(x => near(x, A)))) return null;
      const nm = f.nm, Nm = cap(nm), unit = f.n === 1, frac = `${f.n}/${d}`;
      const rep = (k, x, s) => k <= 6 ? `${Array(k).fill(x).join(' + ')} = ${s}` : `${k} × ${x} = ${s}`;
      const steps = [
        { say: unit ? `${Nm} means ${SP('o', d)} equal groups.` : `For ${nm}, make ${SP('o', d)} equal groups.`, run: h.reset },
        { say: `Share ${SP('y', fmt(N))}. Put ${SP('o', 1)} on each plate.<br>Keep going.`, run: X => { h.reset(X); h.all(X); }, try: (window.AwsajArr && window.AwsajArr.try.deal({ look: 'plates', dc: '#e63946', nm: 'plate', R: d, C: q }, `Share all ${SP('y', fmt(N))} equally.`, N)) || (() => false) },
      ];
      if (unit) steps.push({ say: `${SP('a', q)} on each plate.<br>${Nm} of ${fmt(N)} is ${SP('a', q)}.${E.end(`${rep(d, q, fmt(N))}.`, `${Nm} of ${fmt(N)} is ${B(q)}.`)}`,
        run: X => { h.reset(X); h.all(X); X.dmHide = false; X.dmA = true; Object.assign(X.rev, { g: true, e: true, t: true, r: true }); } });
      else {
        steps.push({ say: `${SP('o', q)} on each plate.<br>1/${d} of ${fmt(N)} is ${SP('o', q)}.`, try: { ask: `Count 1 plate. There are [[${q}]] on each plate.<br>1/${d} of ${fmt(N)} is [[${q}]].` }, run: X => { h.reset(X); h.all(X); X.dmHide = false; } });
        steps.push({ say: `${SP('y', f.n)} plates: ${rep(f.n, q, SP('a', A))}.<br>${Nm} of ${fmt(N)} is ${SP('a', A)}.${E.end(`1/${d} of ${fmt(N)} is ${q}, so ${nm} is ${f.n} × ${q} = ${A}.`, `${Nm} of ${fmt(N)} is ${B(A)}.`)}`,
          run: X => { h.reset(X); h.all(X); X.dmHide = false; X.dmOut = f.n; Object.assign(X.rev, { g: true, e: true, t: true, r: true }); } });
      }
      return { eq: dn => `${E.g(frac)}<span class="eq-w">of</span>${E.g(fmt(N))}<span class="eq-op">=</span>${E.a(A, dn)}`, steps };
    },
    // a loaded problem with no Show me plan: no Show answer / Show steps of our own (as the place value chart)
    hasAnswer: ctx => !ctx.loaded || !!ctx.dplan,
    // Show steps: one group (or one sharing round) at a time, lit, with the running total; grouped when there are many;
    // the last step gives the answer
    steps(ctx) {
      if (ctx.s.big) return [];
      // a loaded problem with no Show me plan: no steps of our own (design review 12 Dec: "Group 3: 2. 4 + 2 = 6" on a
      // "Circle the pictures with equal groups" problem), as the ten frame
      if (ctx.loaded && !ctx.dplan) return [];
      const s = ctx.s, out = [], w = s.item ? ' ' + s.item : '', isIn = ks => ctx2 => ctx2.s.items.filter(it => ks.includes(it.g)).map(it => `[data-i="${it.id}"]`).concat(ks.map(k => `[data-g="${k}"]`));
      const left = s.hasR ? +s.ans.r || 0 : 0;
      if (s.mode === 'show') {
        const e = eachOf(s); if (e == null) return [];
        const per = Math.ceil(s.G / 9); let tot = 0;
        for (let k = 0; k < s.G; k += per) {
          const ks = []; for (let j = k; j < Math.min(s.G, k + per); j++) ks.push(j);
          const add = ks.length * e, prev = tot, last = k + per >= s.G; tot += add;
          const say = (ks.length === 1 ? `Group ${k + 1}: ${e}` : `Groups ${k + 1} to ${k + ks.length}: ${add}`) + (k ? `. ${prev} + ${add} = ${tot}` : '') + (last && !left ? `. ${s.G} groups of ${e} = ${tot}${w}` : '');
          out.push({ say, hi: isIn(ks), run: X => { if (last && !left) { X.rev.t = true; X.rev.g = true; X.rev.e = true; } } });
        }
        if (left) out.push({ say: `Left over: ${left}. ${tot} + ${left} = ${tot + left}${w}`, hi: ctx2 => ctx2.s.items.filter(it => it.g < 0).map(it => `[data-i="${it.id}"]`).concat(['[data-pile]']), run: X => { X.rev.t = true; X.rev.r = true; } });
        return out;
      }
      // share / group: play it on a copy, keeping which counters move in each round
      const S = JSON.parse(JSON.stringify(s)), rounds = [];
      while (!done(S) && rounds.length < 60) { const before = S.items.filter(it => it.g < 0).map(it => it.id), g0 = S.G; if (S.mode === 'group') this.makeGroup(S, null); else this.shareRound(S); rounds.push({ ids: before.filter(id => S.items.find(it => it.id === id).g >= 0), g: g0 }); }
      const n = rounds.length; if (!n) return [];
      const per = Math.ceil(n / 9), rem = pileOf(S).length;
      for (let k = 0; k < n; k += per) {
        const rs = rounds.slice(k, k + per), a = k, b = k + rs.length, last = b >= n, ids = [].concat(...rs.map(r => r.ids));
        let say;
        if (s.mode === 'group') {
          say = (rs.length === 1 ? `Group ${b}: ${s.E}` : `Groups ${a + 1} to ${b}: ${rs.length * s.E}`) + (a ? `. ${a * s.E} + ${rs.length * s.E} = ${b * s.E}` : '') + (last ? `. ${S.items.length} makes ${b} group${b === 1 ? '' : 's'} of ${s.E}${rem ? `, ${rem} left over` : ''}` : '');
        } else {
          say = (a ? `${rs.length} more on each plate: ${a} + ${rs.length} = ${b} in each` : `${rs.length} on each plate: ${b} in each`) + (last ? `. ${S.items.length} shared by ${s.G} is ${b} in each${rem ? `, ${rem} left over` : ''}` : '');
        }
        const hiF = s.mode === 'group' ? isIn(rs.map(r => r.g)) : ctx2 => ids.map(id => `[data-i="${id}"]`);
        out.push({ say, hi: hiF, run: X => { rs.forEach(() => { if (X.mode === 'group') this.makeGroup(X, null); else this.shareRound(X); }); if (last) Object.assign(X.rev, { g: true, e: true, t: true, r: true }); } });
      }
      return out;
    },
    setGroups(s, n) { while (s.G < n) { s.G++; } while (s.G > n) { s.G--; s.items.forEach(it => { if (it.g === s.G) it.g = -1; }); delete s.col['g' + s.G]; } },
    note(ctx) {
      if (ctx.mode === 'show' && ctx.dplan) return '';      // Show me: the step card says it
      const s = ctx.s, e = eachOf(s), q = k => ctx.shown(k) ? null : '?', w = s.item ? ' ' + s.item : '', left = pileOf(s).length;
      if (s.big) return esc(`${q('g') || fmt(s.G)} group${s.G === 1 ? '' : 's'} of ${q('e') || fmt(s.E)}${w} = ${q('t') || fmt(s.bigT)}` + (s.hasR ? ` (${q('r') || fmt(s.bigR)} left over)` : ''));
      const sent = `${q('g') || s.G} group${s.G === 1 ? '' : 's'} of ${q('e') || (e == null ? '…' : e)}${w} = ${q('t') || s.items.length}` + (s.hasR && done(s) ? ` (${q('r') || left} left over)` : '');
      return s.mode === 'group' && !done(s) ? `Make groups of <b>${s.E}</b>: draw a ring round ${s.E} counters. &nbsp; ${esc(sent)}` : s.mode === 'share' && !done(s) ? `Share the counters onto the ${s.G} plates. &nbsp; ${esc(sent)}` : esc(sent);
    },
    answer(ctx, on) {
      const s = ctx.s; if (s.big) return;
      if (on) { s.pre = JSON.stringify({ items: s.items, G: s.G, nx: s.nx }); this.finish(s); }
      else if (s.pre) { const o = JSON.parse(s.pre); s.items = o.items; s.G = o.G; s.nx = o.nx; delete s.pre; }
    },
    finish(s) { let n = 0; while (!done(s) && n++ < 999) { if (s.mode === 'group') this.makeGroup(s, null); else this.shareRound(s); } },
    shareRound(s) { const p = pileOf(s); if (p.length < s.G || !s.G) return false; for (let k = 0; k < s.G; k++) p[k].g = k; return true; },
    makeGroup(s, ids) {
      const p = pileOf(s), take = ids ? p.filter(it => ids.includes(it.id)) : p.slice(0, s.E); if (!take.length || s.G >= 20) return false;
      take.forEach(it => { it.g = s.G; }); s.G++; return true;
    },
    summary: ctx => { const s = ctx.s; if (s.big) return { groups: s.G, each: s.E, total: s.bigT, toShare: 0, mode: s.mode, big: true, coloured: Object.keys(s.col || {}).length, ink: (s.ink || []).length }; return { groups: s.G, each: eachOf(s), total: s.items.length, toShare: pileOf(s).length, mode: s.mode, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    step(ctx, a, d) {
      const s = ctx.s;
      if (a === 'g') {
        if (d > 0) { if (s.G >= 20) { ctx.toast('That is the most groups (20)'); return false; } const e = eachOf(s) || 0; addItems(s, e, s.G); s.G++; }
        else { if (s.G <= 1) { ctx.toast('There must be at least 1 group'); return false; } this.takeGroup(s, s.G - 1); }
      } else {
        if (d > 0) { if (Math.max(...counts(s)) >= 40) { ctx.toast('That is the most in a group (40)'); return false; } for (let k = 0; k < s.G; k++) addItems(s, 1, k); }
        else { if (!s.G || Math.min(...counts(s)) < 1) { ctx.toast('A group is empty: there is nothing to take'); return false; } for (let k = 0; k < s.G; k++) { const a2 = inG(s, k), it = a2[a2.length - 1]; s.items.splice(s.items.indexOf(it), 1); delete s.col['i' + it.id]; } }
      }
    },
    takeGroup(s, k) {
      s.items = s.items.filter(it => { if (it.g === k) { delete s.col['i' + it.id]; return false; } return true; });
      s.items.forEach(it => { if (it.g > k) it.g--; });
      for (let j = k; j < s.G; j++) { if (s.col['g' + (j + 1)]) s.col['g' + j] = s.col['g' + (j + 1)]; else delete s.col['g' + j]; }
      s.G--; delete s.col['g' + s.G];
    },
    draw(ctx) {
      if (window.AwsajArr && window.AwsajArr.draw(ctx, 'Equal groups on plates')) return;
      const { s, v } = ctx, sel = ctx.sel || {}, np = pileOf(s).length;
      // the labels are at least 17 px on screen (aimed at 18.5: the controls under the picture take some of the room) (times A+) however small the room draws the picture (tool audit D15, small text)
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, want = 18.5 * (ctx.z || 1), k0 = rm.w > 0 ? rm.w / W : 0;
      HT = rm.w > 40 && rm.h > 40 ? W * rm.h / rm.w : 0;
      LBL = 22; const H0 = lay(s).H, kPx = k0 > 0 ? Math.min(k0, rm.h > 40 ? rm.h / H0 : k0) : 0;
      LBL = kPx > 0 ? Math.round(clamp(want * 1.08 / kPx, 22, 60)) : 22;
      const L = lay(s), P = posOf(s, L), nfs = kPx > 0 ? clamp(want * 1.12 / kPx, 20, 64) : 20;
      if (s.dmA && !s.dmHide) L.H += nfs;      // the big answer under the last plates
      const Q = L.pile;
      if (s.big) return def.drawBig(ctx, lay(Object.assign({}, s, { E: 1 })), nfs);   // plates sized for the room, not for 43 counters
      let g = L.noPile ? '' : `<rect class="eg-pile${sel.pile ? ' hi' : ''}" data-pile="1" x="${Q.x}" y="${Q.y}" width="${Q.w}" height="${Q.h}" rx="22"/>`;
      if (!L.noPile) g += T(Q.x + (L.side ? Q.w / 2 : 24), Q.y + 6 + LBL * 0.55, done(s) && s.mode !== 'show' || s.mode === 'show' ? (L.side ? 'Left over' : np ? `Left over: ${ctx.shown('r') || !s.hasR ? np : '?'}` : 'Left over: none') : L.side ? 'To share' : `To share: ${np}`, LBL, 't-muted', L.side ? 'middle' : 'start', 700);
      let run = 0;
      for (let k = 0; k < s.G; k++) {
        const [cx, cy] = L.plate(k), c = s.col['g' + k], out = s.dmOut && k < s.dmOut;
        g += `<g data-g="${k}"><circle class="eg-plate${sel.g === k ? ' sel' : ''}${out ? ' eg-out' : ''}" cx="${cx}" cy="${cy}" r="${L.R}"${c ? ` style="fill:${esc(c)};fill-opacity:.35"` : ''}/><circle class="eg-rim" cx="${cx}" cy="${cy}" r="${L.R - 14}"/></g>`;
        run += inG(s, k).length;
        // Show me "Count in 2s: 2, 4, 6": each plate's running number under it, the last one (the answer) blue
        if (s.dmRun) { const last = k === s.G - 1 && s.dmA; g += T(cx, cy + L.R + 8 + nfs * 0.6, fmt(run), last ? nfs * 1.4 : nfs * 1.2, last ? 'eg-n eg-na' : 'eg-n eg-nr'); }
        else if (!s.dmHide) g += T(cx, cy + L.R + 8 + nfs * 0.5, String(inG(s, k).length), s.dmA ? nfs * 1.4 : nfs, s.dmA ? 'eg-n eg-na' : 'eg-n');   // the count grows with a small room (tool audit D15)
      }
      s.items.forEach(it => {
        const [x, y] = P[it.id], c = s.col['i' + it.id] || RED, r = it.g < 0 ? IR : L.isp * 0.4;
        g += `<g class="eg-it${sel.i === it.id ? ' sel' : ''}" data-i="${it.id}"><circle class="eg-c" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" style="fill:${esc(c)}"/>` +
          `<circle class="eg-shine" cx="${(x - r * 0.32).toFixed(1)}" cy="${(y - r * 0.32).toFixed(1)}" r="${(r * 0.3).toFixed(1)}"/></g>`;
      });
      if (ctx.stp && ctx.stp.demo) (ctx._egAt = ctx._egAt || {})[ctx.stp.i] = { P, g: s.items.reduce((o, it) => { o[it.id] = it.g; return o; }, {}) };      // where the counters are at this step: the next one moves them from there
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${L.H}" xmlns="${NS}" role="img" aria-label="Share and group: ${s.G} plates">${g}</svg>`;
      size(ctx, W, L.H);
    },
    // a big set-up (43 × 3, 102 groups of 18): the plates with their number on, or one line when there are too many plates
    drawBig(ctx, L, nfs) {
      const { s, v } = ctx; let g = '', H = L.H;
      const e = ctx.shown('e') ? fmt(s.E) : '?';
      if (s.G <= MAXG && ctx.shown('g')) {
        for (let k = 0; k < s.G; k++) {
          const [cx, cy] = L.plate(k);
          g += `<g data-g="${k}"><circle class="eg-plate" cx="${cx}" cy="${cy}" r="${L.R}"/><circle class="eg-rim" cx="${cx}" cy="${cy}" r="${L.R - 14}"/></g>`;
          g += T(cx, cy, e, clamp(L.R * (e.length > 2 ? 0.55 : 0.75), 22, 150), 'eg-big');
        }
        if (s.hasR) { g += T(W / 2, H + nfs, `${ctx.shown('r') ? fmt(s.bigR) : '?'} left over`, nfs * 1.2, 'eg-big'); H += nfs * 2; }
      } else {
        const line = s.unk && s.unk.g && !ctx.shown('g') ? `${fmt(s.bigT)} in groups of ${e}` : `${fmt(s.G)} groups of ${e}`;
        H = 160; g += T(W / 2, 90, line, 64, 'eg-big');
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Share and group: ${s.G} plates">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-i], [data-g]',
    partLabel: (ctx, el) => el.dataset.g != null ? `Group ${+el.dataset.g + 1}` : 'Counter',
    part: (ctx, el) => { const i = el.closest && el.closest('.wyt [data-i]'); if (i) return 'i' + i.dataset.i; const g = el.closest && el.closest('.wyt [data-g]'); return g ? 'g' + g.dataset.g : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the counters to share = share 1 to each (or make a group); a counter on a plate goes back
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s; if (s.big) return;
      const i = el.closest && el.closest('[data-i]'), pile = el.closest && el.closest('[data-pile]');
      if (i) { const it = s.items.find(x => x.id === +i.dataset.i); if (it && it.g >= 0) return ctx.act(() => { it.g = -1; }); }
      if (i || pile) {
        if (s.mode === 'group') { if (!(s.E && pileOf(s).length >= s.E && s.G < 20)) return ctx.toast(`You need ${s.E} counters to make a group`); return ctx.act(() => this.makeGroup(s, null)); }
        if (!s.G || pileOf(s).length < s.G) return ctx.toast('There are not enough to give every group one more');
        return ctx.act(() => this.shareRound(s));
      }
    },
    zoneAt(ctx, p) {
      const s = ctx.s, L = lay(s);
      if (L.side ? p[0] > L.pile.x - 12 : p[1] < PILE.y + L.pileH + 12) return -1;
      let best = null, bd = Infinity; for (let k = 0; k < s.G; k++) { const [cx, cy] = L.plate(k), d = Math.hypot(p[0] - cx, p[1] - cy); if (d < bd) { bd = d; best = k; } }
      return best != null && bd < L.R + 40 ? best : null;
    },
    mount(ctx) {
      const { v } = ctx;
      let g = null, ghost = null, lasso = null;
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg()) return; const it = e.target.closest('[data-i]');
        g = { x: e.clientX, y: e.clientY, p: svgPt(ctx.svg(), e), id: it ? +it.dataset.i : null, el: e.target, mode: null, ids: [] };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const s = ctx.s;
        if (!g.mode && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 12) {
          TK.closePops(); g.mode = g.id != null ? 'drag' : 'lasso';
          if (g.mode === 'drag') { ghost = document.createElement('div'); ghost.className = 'wy wy-ghost'; document.body.appendChild(ghost); const el = v.box.querySelector(`[data-i="${g.id}"]`); if (el) el.classList.add('sel'); }
          else { lasso = document.createElementNS(NS, 'rect'); lasso.setAttribute('class', 'wy-lasso'); lasso.setAttribute('rx', 16); ctx.svg().appendChild(lasso); }
        }
        if (!g.mode) return;
        const p = svgPt(ctx.svg(), e);
        if (g.mode === 'drag') {
          const z = this.zoneAt(ctx, p), it = s.items.find(x => x.id === g.id); g.z = z;
          ghost.style.left = e.clientX + 'px'; ghost.style.top = e.clientY + 'px';
          ghost.textContent = z == null ? '1 counter' : z < 0 ? 'Put it back' : `Into group ${z + 1}`; ghost.classList.toggle('go', z != null && (!it || z !== it.g));
          v.box.querySelectorAll('.eg-plate').forEach(c => c.classList.toggle('hi', +c.parentNode.dataset.g === z));
          const pl = v.box.querySelector('.eg-pile'); if (pl) pl.classList.toggle('hi', z === -1);
        } else {
          const x = Math.min(p[0], g.p[0]), y = Math.min(p[1], g.p[1]), w = Math.abs(p[0] - g.p[0]), h = Math.abs(p[1] - g.p[1]);
          Object.entries({ x, y, width: w, height: h }).forEach(([a, b]) => lasso.setAttribute(a, b));
          const P = posOf(s, lay(s)); g.ids = [];
          pileOf(s).forEach(it => { const [cx, cy] = P[it.id], inn = cx > x && cx < x + w && cy > y && cy < y + h; const el = v.box.querySelector(`[data-i="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) g.ids.push(it.id); });
          lasso.classList.toggle('ten', s.mode === 'group' && g.ids.length === s.E);
        }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null;
        if (ghost) { ghost.remove(); ghost = null; } if (lasso) { lasso.remove(); lasso = null; }
        if (!G0.mode) return e.type === 'pointerup' && this.tap(ctx, G0.el, pt(e));
        const s = ctx.s;
        if (G0.mode === 'drag') {
          const it = s.items.find(x => x.id === G0.id), z = G0.z;
          if (it && z != null && z !== it.g) return ctx.act(() => { it.g = z; s.items.splice(s.items.indexOf(it), 1); s.items.push(it); });
          return ctx.draw();
        }
        if (G0.ids.length) {
          if (s.G >= 20) { ctx.toast('That is the most groups (20)'); return ctx.draw(); }
          ctx.act(() => this.makeGroup(s, G0.ids));
          return ctx.toast(s.mode === 'group' && G0.ids.length !== s.E ? `A group of ${G0.ids.length}: the groups should have ${s.E}` : `A group of ${G0.ids.length}`);
        }
        ctx.draw();
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    itemC(ctx, id) { const s = ctx.s, P = posOf(s, lay(s)); return P[id] ? P2S(ctx, P[id][0], P[id][1]) : null; },
    plateC(ctx, k) { const L = lay(ctx.s), [x, y] = L.plate(Math.min(k, Math.max(0, ctx.s.G - 1))); return P2S(ctx, x, y); },
    firstPile: s => (pileOf(s)[0] || s.items[0] || {}).id,
    help: [
      { demo: 'drag', say: 'Drag a counter onto a plate to share it. Share them one by one.', show: ctx => { const s = ctx.s, a = def.itemC(ctx, def.firstPile(s)) || P2S(ctx, 80, 50); return { pts: [a, P2S(ctx, W / 2, 140), s.G ? def.plateC(ctx, 0) : P2S(ctx, W / 2, 260)] }; } },
      { demo: 'step', say: 'Use Groups and In each − and + to change the groups.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="e"][data-cd="1"]')] }) },
      { demo: 'circle', say: 'Draw a ring round some counters to make them a group.', show: ctx => { const Q = lay(ctx.s).pile; return { pts: ellipse(ctx, Q.x + Q.w / 2, Q.y + 52 + LBL, Math.min(Q.w / 2, 4 * ISP), 34) }; } },
      { demo: 'tap', say: 'Tap the counters to share 1 to each plate.', show: ctx => { const Q = lay(ctx.s).pile; return { tap: true, pts: [P2S(ctx, Q.x + Q.w / 2, Q.y + 30 + LBL)] }; } },
      { demo: 'field', say: 'Tap a ? to see the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Share one at a time ("one for you, one for you") before using Share 1 to each group or Do it all.',
      'For "how many groups?" problems make groups of the given size with a ring; the plates fill one by one.',
      'A remainder is what stays in "Left over" when there are not enough for every group to get one more.',
      'Color one plate and its counters to show one group; 👁 plays the sharing to the end.'],
    coach: [
      { at: ctx => { const Q = lay(ctx.s).pile; return R2S(ctx, Q.x, Q.y, Q.w, Q.h); }, say: 'Drag a counter from here onto a plate.', side: 'left' },
      { at: ctx => { const L = lay(ctx.s), [x, y] = L.plate(0); return R2S(ctx, x - L.R, y - L.R, 2 * L.R, 2 * L.R); }, say: 'Tap a counter on a plate to put it back.', side: 'right' },
      HELPBTN],
    lay, posOf, pileOf, counts,
  };
  TK.define(def);
})();
