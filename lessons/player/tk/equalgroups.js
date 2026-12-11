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
/* every label at least 16 px at normal size, growing with A+ (tool audit: small text) */
.wyt[data-tool="equalgroups"] .wy-tb, html.aplus .wyt[data-tool="equalgroups"].narrow .wy-f, .wyt[data-tool="equalgroups"] .wy-f { font-size: calc(16px * var(--z, 1)); }`;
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
  let LBL = 22;               // the pile label's size (drawing units): it grows in a small room and with A+
  let HT = 0;                 // the drawing's height that matches its room's shape (W wide), 0 until the room is known
  // the plates (and their counters) as big as the room's shape allows (Tim, 4 Dec: the picture fills the tool area): the
  // plates per row that draw them biggest, the plates as tall as the room's height lets them, the counters about 80% of their cell
  function lay(s) {
    const np = pileOf(s).length;
    // Share and group (tool audit redesign 4, Tim 11 Dec): the counters to share stand in a column at the right ("Left over"
    // once sharing stops), the plates fill the rest; a finished picture with nothing left over has no column
    const side = s.mode !== 'show' || np > 0;
    const pr = side ? clamp(Math.ceil(Math.sqrt(np / 1.6)), 4, 8) : PER_ROW, prow = Math.max(1, Math.ceil(np / pr));
    const pileH = side ? 30 + LBL + prow * ISP : np ? 42 + LBL + Math.ceil(np / PER_ROW) * ISP : 24 + LBL;
    const pile = side ? { x: W - (pr * ISP + 40) - 10, y: 8, w: pr * ISP + 40, h: pileH } : { x: PILE.x, y: PILE.y, w: PILE.w, h: pileH };
    const AW = side ? pile.x - 24 : W;
    const mx = Math.max(s.E, ...counts(s), 1), cols = Math.ceil(Math.sqrt(mx)), rows = Math.ceil(mx / cols), n = Math.max(cols, rows);
    const y0 = side ? 14 : PILE.y + pileH + 30, G = Math.max(1, s.G);
    const one = per => {
      const slot = AW / Math.max(per, 3), nR = Math.ceil(G / per);
      const isp0 = Math.min(ISP, (slot * 0.8) / (cols + 0.6)), R0 = clamp(n * isp0 * 0.62 + 26, 70, slot / 2 - 12);
      const hFit = HT ? ((HT - y0 - 6) / nR - 34) / 2 : 0, R = Math.max(R0, Math.min(slot / 2 - 12, hFit, 260));
      const isp = Math.max(isp0, Math.min(slot * 0.9 / (cols + 0.2), (R - 14) / ((n - 1) * 0.707 + 0.55)));
      return { per, slot, nR, R, isp };
    };
    const base = s.G <= 6 ? G : Math.min(6, Math.ceil(G / Math.ceil(G / 6)));
    let best = one(base);
    if (HT) for (let nR = 1; nR <= Math.min(4, G); nR++) { const c = one(Math.ceil(G / nR)); if (c.per <= 10 && c.R > best.R * 1.03) best = c; }
    const { per, slot, nR, R, isp } = best, rowH = 2 * R + 34;
    const plate = k => { const row = Math.floor(k / per), n = Math.min(per, s.G - row * per), col = k % per; return [AW / 2 + (col - (n - 1) / 2) * slot, y0 + R + row * rowH]; };
    return { pileH, per, R, isp, plate, H: Math.max(y0 + nR * rowH + 6, pile.y + pile.h + 8), cols, side, pile, pr };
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
      G = clamp(Math.round(G) || 3, 1, 20); E = clamp(Math.round(E) || 0, 0, 40);
      if (!fin(rem)) rem = fin(tn) ? Math.max(0, tn - G * E) : 0;
      rem = clamp(Math.round(rem), 0, 40);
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
      const v = (k, m) => !d && (s.unk || {})[k] ? s.ans[k] : m;   // a "?" of the problem shows its answer until the picture is finished
      const out = [{ k: 'g', label: 'Groups', val: v('g', String(s.G)) }, { k: 'e', label: 'In each' + w, val: v('e', e == null ? 'not equal' : String(e)) },
        { k: 't', label: 'Total', val: String(s.items.length), big: true }];
      if (s.hasR) out.push({ k: 'r', label: 'Left over', val: v('r', String(pileOf(s).length)) });
      return out;
    },
    controls(ctx) {
      const s = ctx.s, p = pileOf(s), e = eachOf(s);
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
    shows(ctx) { const s = ctx.s, out = [String(s.G)], e = eachOf(s); if (s.mode === 'group') out.push(String(s.E)); if (e != null && done(s)) out.push(String(e)); def.read(ctx).forEach(it => { if (ctx.shown(it.k)) out.push(it.val); }); return out; },
    // a total that is the problem's answer (not one it gives) becomes a "?"
    hideAnswer(cfg, A) { if (cfg.total != null && !isQ(cfg.total) && A.hit(num(cfg.total, NaN)) && cfg.groups != null && cfg.each != null && !isQ(cfg.groups) && !isQ(cfg.each)) cfg.total = '?'; return cfg; },
    // a ÷ problem whose set-up misses its numbers (26 ÷ 4 loaded as 6 groups of 4): share a between b plates (TOOLS_HANDOFF job 2)
    fromSum(c, ex) {
      if (ex.op !== '/' || !Number.isInteger(ex.a) || !Number.isInteger(ex.b) || ex.b < 1 || ex.a < 1 || ex.a > 120 || ex.b > 20) return null;
      const t = num(c.total, NaN), gq = isQ(c.groups), eq = isQ(c.each);
      if (t === ex.a && ((eq && num(c.groups, NaN) === ex.b) || (gq && num(c.each, NaN) === ex.b))) return null;
      return gq && num(c.each, NaN) === ex.b ? { total: ex.a, each: ex.b, groups: '?', item: c.item } : { total: ex.a, groups: ex.b, each: '?', item: c.item };
    },
    /* Show me (tool audit redesign 4, Tim 11 Dec): share one at a time ("put 1 on each plate"), or make groups of the size,
       until you cannot; what stays is left over; the last step lands on the answer (6 r 2), blue under the plates. */
    demo(ctx, P) {
      if (!ctx.start) return null;
      const S0 = JSON.parse(ctx.start); if (S0.mode !== 'share' && S0.mode !== 'group') return null;
      const N0 = S0.items.length, w = S0.item ? ' ' + S0.item : '';
      const SP = (k, x) => `<span class="dm-${k}">${x}</span>`, E = TK.EQ, eqOp = '<span class="eq-op">=</span>';
      const share = S0.mode === 'share', D = share ? S0.G : S0.E; if (!(D >= 1) || !N0) return null;
      const Q = Math.floor(N0 / D), R = N0 - Q * D, A = R ? `${Q} r ${R}` : String(Q);
      if (!Q || Q > 40 || (!share && Q > 20)) return null;
      const ans = (P && P.ans) || []; if (ans.length && !ans.some(x => Math.abs(x - Q) < 1e-9)) return null;
      const reset = X => { X.items.forEach(it => { it.g = -1; }); if (!share) X.G = 0; X.rev = {}; X.dmA = false; X.dmHide = true; };
      const one = X => share ? def.shareRound(X) : def.makeGroup(X, null);
      const all = X => { let n = 0; while (!done(X) && n++ < 999) one(X); };
      const steps = [{ say: share ? `${SP('y', N0)} to share. ${SP('y', D)} plates.` : `${SP('y', N0)}${w}. Make groups of ${SP('y', D)}.`, run: reset }];
      steps.push({ say: share ? `Share. Put ${SP('o', 1)} on each plate.<br>Keep going until you cannot share.` : `Make a group of ${SP('o', D)}.<br>Keep going until you cannot.`, run: X => { reset(X); one(X); } });
      if (Q > 1) steps.push({ say: share ? `Keep sharing: ${SP('o', 1)} more on each plate.` : `Keep making groups of ${SP('o', D)}.`, run: X => { reset(X); all(X); } });
      if (R) steps.push({ say: share ? `${SP('g', R)} left. ${R} is less than ${D}.<br>We cannot share again.` : `${SP('g', R)} left. ${R} is less than ${D}.<br>Not enough for a group.`, run: X => { reset(X); all(X); } });
      const tail = R ? `<br>${SP('a', R)} left over.` : '', B = TK.EQ.b;
      // Pre-K to grade 1 have not met ÷ yet: the sum is in words ("8 shared by 2")
      const young = /^(PK|K|G?1)$/.test(String(TK.util.grade() || '').replace(/^GRADE\s*/, '')), dv = young ? (share ? ' shared by ' : ' in groups of ') : ' ÷ ';
      const youngWhy = `Check: ${Q > 0 && (share ? D : Q) <= 6 ? Array(share ? D : Q).fill(share ? Q : D).join(' + ') : `${share ? D : Q} groups of ${share ? Q : D}`} = ${D * Q}${R ? `, and ${R} more make ${N0}` : ''}.`;
      const end = TK.EQ.end(young ? youngWhy : share ? `Check: ${D} × ${Q} = ${D * Q}${R ? `, and ${D * Q} + ${R} = ${N0}` : ''}.` : `Check: ${Q} × ${D} = ${Q * D}${R ? `, and ${Q * D} + ${R} = ${N0}` : ''}.`,
        share ? `${N0} shared by ${D} is ${B(Q)} each${R ? `, ${B(R)} left` : ''}.` : `${B(Q)} groups of ${D} in ${N0}${R ? `, ${B(R)} left` : ''}.`,
        share ? 'Fair share, the same everywhere!' : 'Group by group, count them up!');
      steps.push({ say: share ? `${SP('a', Q)} on each plate.${tail}<br>${N0}${dv}${D} = ${SP('a', A)}.${end}` : `${SP('a', Q)} groups of ${D}.${tail}<br>${N0}${dv}${D} = ${SP('a', A)}.${end}`,
        run: X => { reset(X); all(X); X.dmHide = !share; X.dmA = true; Object.assign(X.rev, { g: true, e: true, t: true, r: true }); } });
      if (steps.length < 2 || steps.length > 6) return null;
      const yg = /^(PK|K|G?1)$/.test(String(TK.util.grade() || '').replace(/^GRADE\s*/, ''));
      return { eq: done2 => `${E.g(N0)}${yg ? `<span class="eq-w">${share ? 'shared by' : 'in groups of'}</span>` : E.op('/')}${E.g(D)}${eqOp}${E.a(A, done2)}`, steps };
    },
    // Show steps: one group (or one sharing round) at a time, lit, with the running total; grouped when there are many;
    // the last step gives the answer
    steps(ctx) {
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
      const sent = `${q('g') || s.G} group${s.G === 1 ? '' : 's'} of ${q('e') || (e == null ? '…' : e)}${w} = ${q('t') || s.items.length}` + (s.hasR && done(s) ? ` (${q('r') || left} left over)` : '');
      return s.mode === 'group' && !done(s) ? `Make groups of <b>${s.E}</b>: draw a ring round ${s.E} counters. &nbsp; ${esc(sent)}` : s.mode === 'share' && !done(s) ? `Share the counters onto the ${s.G} plates. &nbsp; ${esc(sent)}` : esc(sent);
    },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.pre = JSON.stringify({ items: s.items, G: s.G, nx: s.nx }); this.finish(s); }
      else if (s.pre) { const o = JSON.parse(s.pre); s.items = o.items; s.G = o.G; s.nx = o.nx; delete s.pre; }
    },
    finish(s) { let n = 0; while (!done(s) && n++ < 999) { if (s.mode === 'group') this.makeGroup(s, null); else this.shareRound(s); } },
    shareRound(s) { const p = pileOf(s); if (p.length < s.G || !s.G) return false; for (let k = 0; k < s.G; k++) p[k].g = k; return true; },
    makeGroup(s, ids) {
      const p = pileOf(s), take = ids ? p.filter(it => ids.includes(it.id)) : p.slice(0, s.E); if (!take.length || s.G >= 20) return false;
      take.forEach(it => { it.g = s.G; }); s.G++; return true;
    },
    summary: ctx => { const s = ctx.s; return { groups: s.G, each: eachOf(s), total: s.items.length, toShare: pileOf(s).length, mode: s.mode, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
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
      const { s, v } = ctx, sel = ctx.sel || {}, np = pileOf(s).length;
      // the labels are at least 17 px on screen (aimed at 18.5: the controls under the picture take some of the room) (times A+) however small the room draws the picture (tool audit D15, small text)
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, want = 18.5 * (ctx.z || 1), k0 = rm.w > 0 ? rm.w / W : 0;
      HT = rm.w > 40 && rm.h > 40 ? W * rm.h / rm.w : 0;
      LBL = 22; const H0 = lay(s).H, kPx = k0 > 0 ? Math.min(k0, rm.h > 40 ? rm.h / H0 : k0) : 0;
      LBL = kPx > 0 ? Math.round(clamp(want * 1.08 / kPx, 22, 60)) : 22;
      const L = lay(s), P = posOf(s, L), nfs = kPx > 0 ? clamp(want / kPx, 20, 64) : 20;
      const Q = L.pile;
      let g = `<rect class="eg-pile${sel.pile ? ' hi' : ''}" data-pile="1" x="${Q.x}" y="${Q.y}" width="${Q.w}" height="${Q.h}" rx="22"/>`;
      g += T(Q.x + (L.side ? Q.w / 2 : 24), Q.y + 6 + LBL * 0.55, done(s) && s.mode !== 'show' || s.mode === 'show' ? (L.side ? 'Left over' : np ? `Left over: ${ctx.shown('r') || !s.hasR ? np : '?'}` : 'Left over: none') : L.side ? 'To share' : `To share: ${np}`, LBL, 't-muted', L.side ? 'middle' : 'start', 700);
      for (let k = 0; k < s.G; k++) {
        const [cx, cy] = L.plate(k), c = s.col['g' + k];
        g += `<g data-g="${k}"><circle class="eg-plate${sel.g === k ? ' sel' : ''}" cx="${cx}" cy="${cy}" r="${L.R}"${c ? ` style="fill:${esc(c)};fill-opacity:.35"` : ''}/><circle class="eg-rim" cx="${cx}" cy="${cy}" r="${L.R - 14}"/></g>`;
        if (!s.dmHide) g += T(cx, cy + L.R + 8 + nfs * 0.5, String(inG(s, k).length), s.dmA ? nfs * 1.4 : nfs, s.dmA ? 'eg-n eg-na' : 'eg-n');   // the count grows with a small room (tool audit D15)
      }
      s.items.forEach(it => {
        const [x, y] = P[it.id], c = s.col['i' + it.id] || RED, r = it.g < 0 ? IR : L.isp * 0.4;
        g += `<g class="eg-it${sel.i === it.id ? ' sel' : ''}" data-i="${it.id}"><circle class="eg-c" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" style="fill:${esc(c)}"/>` +
          `<circle class="eg-shine" cx="${(x - r * 0.32).toFixed(1)}" cy="${(y - r * 0.32).toFixed(1)}" r="${(r * 0.3).toFixed(1)}"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${L.H}" xmlns="${NS}" role="img" aria-label="Share and group: ${s.G} plates">${g}</svg>`;
      size(ctx, W, L.H);
    },
    parts: '[data-i], [data-g]',
    partLabel: (ctx, el) => el.dataset.g != null ? `Group ${+el.dataset.g + 1}` : 'Counter',
    part: (ctx, el) => { const i = el.closest && el.closest('.wyt [data-i]'); if (i) return 'i' + i.dataset.i; const g = el.closest && el.closest('.wyt [data-g]'); return g ? 'g' + g.dataset.g : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the counters to share = share 1 to each (or make a group); a counter on a plate goes back
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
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
