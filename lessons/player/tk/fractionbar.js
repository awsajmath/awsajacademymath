/* Kit tool: fractionbar (Fraction bars), on the shared touch frame (TOOLS_PLAN, 4 Dec).
   Set-up keys as before: { k: 'fractionbar', den, shaded, bars, labelParts, answer(s), label }, plus:
     models: [{ den, shaded, bars, name, answer }, ...] with align: 'stack': two or more bars, EACH WITH ITS OWN
       denominator, one above the other, the same whole width (a ½ bar above a tenths bar shows 1/2 = 5/10);
     caption: a line over the bars ("0.5 = ?/10 = ?/2").
   Each bar is one whole cut into den equal parts (1 to 100); shaded parts fill from the start (more than one whole adds
   wholes to that bar, up to 8). shaded "?" with an answer: that bar opens empty and its fraction shows "?" until Show answer.
   Touch: tap a part to shade it or unshade it, drag across parts to shade them, tap a bar's fraction to pick that bar (or show
   its "?"), drag a bar's fraction off the tool to take the bar away. Under the picture: Parts − / +, Shaded − / + (one
   row); behind the gear: which bar, Add a bar, Cut each part in 2, the fraction on each part, Take this bar away.
   Shapes (shared kit, TK.FS): Bars (the default), Circles, Squares, Triangles or Hexagons, from the pill row over the
   picture or the gear; the set-up's shape: key comes first, then the teacher's pick (kept for every fraction tool). Each whole
   is one shape cut into exactly equal parts; taps, steps and answers are the same in every shape (a bar of more than 50
   parts stays a bar: a hundredths circle cannot be read). Count as Mixed | Improper | Both (when a bar goes past 1 whole):
   Improper numbers every shaded part 1, 2, 3 ...; Mixed labels each full whole "1 whole", then the part; Both shows both
   with the two sentences.
   Steps (Show steps): the problem data's steps ({ say, bar, cut } cuts a bar into more parts keeping its shading;
   { say, bar, shade } shades that many parts), else one part at a time up to the answer. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, HELPBTN, size } = TK.util;
  const FS = TK.FS, SHAPES = ['bar', 'circle', 'square', 'triangle', 'hexagon'], BLUE = '#0D47A1';
  const NAMES = { 1: ['whole', 'wholes'], 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['fourth', 'fourths'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 7: ['seventh', 'sevenths'], 8: ['eighth', 'eighths'], 9: ['ninth', 'ninths'], 10: ['tenth', 'tenths'], 12: ['twelfth', 'twelfths'], 100: ['hundredth', 'hundredths'] };
  const nameOf = (d, n) => { const w = NAMES[d] || [d + 'th', d + 'ths']; return n === 1 ? w[0] : w[1]; };
  const MAXB = 6, MAXW = 8;
  const arr = m => m.on.split('').map(Number);
  const cnt = m => m.on.split('').filter(x => x === '1').length;
  // the bars grow taller to fill a tall room (fluid): BH is each bar's height, laid out in draw for the room's shape
  const X = 150, BW = 1000, GAP = 36, Y0 = 12, BH0 = 104;
  // shp: the shape (bar or a shape from the kit); vw: the Mixed | Improper | Both view (labels at the right of a bar's
  // wholes or under a shape's; Both adds 2 lines of words at the bottom)
  function geo(s, shp, vw) {
    const BH = s._bh || BH0, RH = BH + Math.round(BH * 0.16), sh = !!shp && shp !== 'bar';
    const capH = s.cap ? 74 : 0, tops = [], labH = sh && vw && vw !== 'improper' ? 60 : 0, RL = !sh && vw && vw !== 'improper' ? 190 : 0;
    const wordsH = vw === 'both' ? 116 : 0, CG = 28;
    let y = Y0 + capH;
    // a shape row: the bar's wholes side by side, each a square cell (as big as the row's height allows)
    const cs = s.m.map(m => sh ? Math.min(BH, (BW - (m.nb - 1) * CG) / m.nb) : 0);
    s.m.forEach((m, b) => { tops.push(y); y += sh ? cs[b] + labH + GAP : m.nb * RH - (RH - BH) + GAP; });
    const H = y - GAP + 12 + wordsH, PC = {};
    const cell = (b, k) => { const m = s.m[b], used = m.nb * cs[b] + (m.nb - 1) * CG, x0 = X + Math.max(0, (BW - used) / 2); return [x0 + k * (cs[b] + CG), tops[b], cs[b], cs[b]]; };
    const partsOf = (b, k) => { const key = b + ':' + k; if (!PC[key]) { const [x, y1, w, h] = cell(b, k); PC[key] = FS.parts(shp, s.m[b].d, x + 4, y1 + 4, w - 8, h - 8); } return PC[key]; };
    const rect = (b, i) => { const m = s.m[b], k = Math.floor(i / m.d), j = i % m.d;
      if (!sh) return [X + j * BW / m.d, tops[b] + k * RH, BW / m.d, BH];
      const p = partsOf(b, k).parts[j], [cx, cy] = p.c, r = Math.max(12, Math.sqrt(FS.area(p.poly)) * 0.45); return [cx - r, cy - r, 2 * r, 2 * r]; };
    return { W: X + BW + 12 + RL, H, tops, rect, capH, BH, RH, sh, cs, cell, partsOf, labH, wordsH, rowH: b => sh ? cs[b] : s.m[b].nb * RH - (RH - BH) };
  }
  // one bar (model) from a set-up
  function bar(c) {
    const d = clamp(Math.round(W1.num(c.den)) || 4, 1, 100), q = W1.isQ(c.shaded);
    const tgt = q ? Math.max(0, Math.round(W1.num(Array.isArray(c.answers) ? c.answers[0] : c.answer)) || 0) : null;
    const sh = q ? 0 : Math.max(0, Math.round(W1.num(c.shaded)) || 0), need = Math.max(sh, tgt || 0);
    const nb = clamp(Math.round(W1.num(c.bars)) || Math.max(1, Math.ceil(need / d)), 1, MAXW);
    const a = new Array(nb * d).fill(0); for (let i = 0; i < Math.min(sh, a.length); i++) a[i] = 1;
    return { d, nb, on: a.join(''), tgt, name: c.name != null ? String(c.name) : c.label != null ? String(c.label) : null, ask: c.ask === true };
  }
  // the shape picked (this window, the set-up, the teacher's pick, else bars) and the shape drawn (a bar of more than 50 parts stays a bar)
  const shapeOf = ctx => FS.cur(ctx, ctx.s && ctx.s.shp0, 'bar');
  const drawnShape = ctx => (ctx.s.m.some(m => m.d > 50) ? 'bar' : shapeOf(ctx));
  // Mixed | Improper | Both: only where a bar can go past 1 whole
  const canView = s => s.m.some(m => m.nb > 1 || cnt(m) > m.d);
  const viewOf = ctx => (canView(ctx.s) ? ctx._fsView || null : null);
  const isHid = (ctx, b) => (ctx.s.m[b].tgt != null || ctx.s.m[b].ask) && !ctx.shown('f' + b);

  const SH = TK.FracShow;   // the shared fraction Show me (tk/fracplan.js)
  const def = {
    key: 'fractionbar', title: 'Fraction bars', icon: '▤', place: 'band', kit: 'Cells', ctrlAt: 'under', headH: 0, winId: 'p-fractionbar', models: true, fluid: 'both', fsTool: true,
    winW: (ctx, AW) => Math.min(AW, 1300),
    init(cfg, ctx) {
      const has = Object.keys(cfg).some(k => k !== 'k');
      if (ctx && cfg.show && ctx._fsView == null && FS.VIEWS.some(v => v[0] === cfg.show)) ctx._fsView = cfg.show;
      const S0 = def.init0(cfg, has); S0.shp0 = FS.norm(cfg.shape); return S0;
    },
    init0(cfg, has) {
      // a problem that compares, adds or subtracts 2 or more fractions loads ALL of them (M18, Tim 8 Dec): stacked bars of
      // the same whole, lined up at the left, each with its own label and Parts / Shaded
      const all = has && !Array.isArray(cfg.models) ? def.allFracs(cfg) : null;
      if (all) { const M2 = all.models.slice(0, MAXB).map(bar); return { m: M2, b: 0, lab: cfg.labelParts === true, cap: cfg.caption ? String(cfg.caption) : '', rev: {}, cmp: all.cmp }; }
      const M = TK.models(has ? cfg : { den: 4, shaded: 3 });
      const m = M.list.slice(0, MAXB).map(bar);
      // the old one-bar set-up: its answer / answers belong to its only bar
      if (!Array.isArray(cfg.models) && m[0].tgt == null && W1.isQ(cfg.shaded)) m[0] = bar(cfg);
      return { m, b: 0, lab: cfg.labelParts === true, cap: cfg.caption ? String(cfg.caption) : '', rev: {} };
    },
    // the problem's own fractions, when it compares (greater, less, order, <, >) or adds / subtracts 2 or more of them
    allFracs(cfg) {
      let t = ''; try { t = TK.textOf(TK.probEl()) || ''; } catch (e) { return null; }
      const seen = [], fr = [];
      String(t).replace(/(?:^|[^\d\/])(\d{1,3})\s*\/\s*(\d{1,3})(?![\d\/])/g, (m, n, d) => { const k = n + '/' + d; if (+d >= 1 && +d <= 100 && !seen.includes(k)) { seen.push(k); fr.push([+n, +d]); } return m; });
      if (fr.length < 2) { const J = TK.FJ && TK.FJ.parse(); if (!J) return null; const models = J.n.map(n => ({ den: J.d, shaded: n, name: n + '/' + J.d })); if (W1.isQ(cfg.shaded)) models.push(Object.assign({}, cfg, { name: '?' })); return { models, cmp: false }; }
      const cmp = /\b(greater|greatest|less|least|smaller|smallest|larger|largest|bigger|biggest|compare|order|more|fewer|same|equal)\b|[<>]/i.test(t);
      const op = /[+−–]|\badd\b|\bsubtract\b|\bsum\b|\bdifference\b|\btake away\b/i.test(t);
      if (!cmp && !op) return null;
      const models = fr.map(([n, d]) => ({ den: d, shaded: n, name: n + '/' + d }));
      // the old set-up's answer bar (shaded "?") stays, under the problem's fractions
      if (W1.isQ(cfg.shaded) && !cmp) models.push(Object.assign({}, cfg, { name: '?' }));
      return { models, cmp: cmp && !op };
    },
    joinFirst: true,
    fromFJ: J => ({ den: J.d, shaded: '?', answer: J.total }),
    // Show me: the shared steps (TK.FracShow); a set-up that misses the problem's numbers, or shows its answer, opens with
    // the problem's own bars
    demo: ctx => SH.demo(ctx),
    fromProb(cfg) {
      const c0 = SH.src(cfg), D = def.init0(c0, true).m.map(m => ({ d: m.d, on: cnt(m), tgt: m.tgt })), M = SH.fit(c0, 'fractionbar', D);
      return M ? Object.assign({}, c0, { models: M, _c0: c0 }) : null;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.m) || !s.m.length) s.m = [bar({ den: 4, shaded: 0 })]; s.b = clamp(s.b || 0, 0, s.m.length - 1); },
    // the numbers on show (tools_touch_test: Load reproduces every given number; the answer stays hidden)
    shows(ctx) {
      const s = ctx.s, out = []; if (s.cap) out.push(s.cap);
      s.m.forEach((m, b) => { out.push(nameOf(m.d, 2), '1/' + m.d); if (m.name) out.push(m.name); if (!isHid(ctx, b)) out.push(cnt(m) + '/' + m.d); });
      return out;
    },
    hasAnswer: ctx => !!ctx.s.cmp || ctx.s.m.some(m => m.tgt != null || m.ask),
    read: () => [],
    controls(ctx) {
      // one row under the picture (Parts, Shaded) for the bar picked (tap a bar's fraction to pick it; it is outlined)
      const s = ctx.s, m = s.m[s.b], c = cnt(m), one = s.m.length > 1, nm = one ? ` ${s.b + 1}` : '';
      return [
        one ? { t: 'seg', k: 'bar', label: 'Bar', val: s.b, opt: true, opts: s.m.map((x, i) => [i, String(i + 1)]), pick: v => { s.b = +v; } } : null,
        { t: 'step', k: 'den', label: one ? 'Bar' + nm + ' parts' : 'Parts', val: m.d, min: 1, max: 100, inc: () => def.recut(ctx, s.b, m.d + 1), dec: () => def.recut(ctx, s.b, m.d - 1) },
        { t: 'step', k: 'sh', label: 'Shaded', val: c, html: isHid(ctx, s.b) && !c ? '?' : String(c), min: 0, max: MAXW * m.d, inc: () => def.setN(ctx, s.b, cnt(s.m[s.b]) + 1), dec: () => def.setN(ctx, s.b, cnt(s.m[s.b]) - 1) },
        { t: 'btn', k: 'add', label: 'Add a bar', ic: 'plus', opt: true, dis: s.m.length >= MAXB, why: 'Up to 6 bars', run: () => { s.m.push(bar({ den: m.d, shaded: 0 })); s.b = s.m.length - 1; } },
        { t: 'btn', k: 'cut', label: 'Cut each part in 2', ic: 'split', opt: true, dis: m.d * 2 > 100, why: 'Up to 100 parts in a bar', run: () => def.recut(ctx, s.b, m.d * 2) },
        { t: 'btn', k: 'lab', label: 'Fraction on each part', ic: 'eye', opt: true, on: s.lab, run: () => { s.lab = !s.lab; } },
        { t: 'seg', k: 'shp', label: 'Shape', val: shapeOf(ctx), opt: true, opts: FS.KINDS.filter(k => SHAPES.includes(k[0])), pick: v => { def.fsPick(ctx, v, true); } },
        canView(s) ? { t: 'seg', k: 'vw', label: 'Count as', val: viewOf(ctx) || 'none', opt: true, opts: [['none', 'Off']].concat(FS.VIEWS), pick: v => { ctx._fsView = v === 'none' ? null : v; } } : null,
        { t: 'btn', k: 'rm', label: 'Take this bar away', ic: 'trash', opt: true, dis: s.m.length <= 1, why: 'There is only one bar', run: () => def.drop(s, s.b) },
      ];
    },
    fsPick(ctx, v, inAct) { const k = FS.norm(v); if (!k) return; ctx._fsShp = k; FS.setPick(k, ctx); if (!inAct) ctx.draw(); },
    fsView(ctx, v) { ctx._fsView = ctx._fsView === v ? null : v; ctx.draw(); },
    drop(s, b) { if (s.m.length <= 1) return false; s.m.splice(b, 1); s.col = {}; s.rev = {}; s.b = clamp(s.b, 0, s.m.length - 1); },
    setN(ctx, b, v) {
      const s = ctx.s, m = s.m[b]; if (v < 0) return false;
      if (v > m.nb * m.d) { if (Math.ceil(v / m.d) > MAXW) return false; this.wholes(m, Math.ceil(v / m.d)); }
      const a = arr(m); let n = cnt(m);
      for (let i = 0; i < a.length && n < v; i++) if (!a[i]) { a[i] = 1; n++; }
      for (let i = a.length - 1; i >= 0 && n > v; i--) if (a[i]) { a[i] = 0; delete s.col[b + ':' + i]; n--; }
      m.on = a.join('');
    },
    wholes(m, nb) { const a = arr(m); m.on = (nb > m.nb ? a.concat(new Array((nb - m.nb) * m.d).fill(0)) : a.slice(0, nb * m.d)).join(''); m.nb = nb; },
    // cut bar b into d2 parts: each old part maps onto the new ones (exact when d2 is a multiple; else rounded, and said)
    recut(ctx, b, d2) {
      const s = ctx.s, m = s.m[b], d = m.d; if (d2 === d || d2 < 1 || d2 > 100) return false;
      const a = arr(m), out = [], oc = {}, c0 = cnt(m);
      for (let k = 0; k < m.nb; k++) for (let j = 0; j < d2; j++) {
        const c = (j + 0.5) / d2 * d, i = k * d + Math.floor(c); out.push(a[i] || 0);
        if (s.col[b + ':' + i]) oc[b + ':' + (k * d2 + j)] = s.col[b + ':' + i];
      }
      Object.keys(s.col).forEach(id => { if (!id.startsWith(b + ':')) oc[id] = s.col[id]; });
      if (m.tgt != null) m.tgt = Math.round(m.tgt * d2 / d);
      m.d = d2; m.on = out.join(''); s.col = oc; m.name = null;   // its name ("1/2") becomes what it shows now ("5/10")
      if (c0 && Math.abs(cnt(m) / d2 - c0 / d) > 1e-9) setTimeout(() => ctx.toast('Rounded: those parts do not line up exactly'), 0);
    },
    answer(ctx, show) {
      const s = ctx.s;
      s.m.forEach(m => { if (m.tgt == null) return;
        if (show) { m.onBefore = m.on; m.nbBefore = m.nb; if (m.tgt > m.nb * m.d) this.wholes(m, Math.min(MAXW, Math.ceil(m.tgt / m.d))); m.on = arr(m).map((x, i) => i < m.tgt ? 1 : 0).join(''); }
        else if (m.onBefore != null) { m.nb = m.nbBefore; m.on = m.onBefore; delete m.onBefore; delete m.nbBefore; } });
    },
    // the answer becomes a "?" on load (a bar shaded to the answer: its shaded count, or its value, is the answer)
    hideAnswer(cfg, A) {
      const one = c => { if (W1.isQ(c.shaded) || c.shaded == null) return c; const n = W1.num(c.shaded), d = W1.num(c.den) || 4;
        if (A.hit(n) || A.hit(n / d) || A.hit(`${n}/${d}`)) { c.answer = n; c.shaded = '?'; } return c; };
      if (Array.isArray(cfg.models)) { cfg.models = cfg.models.map(m => one(Object.assign({}, m))); return cfg; }
      return one(cfg);
    },
    // the problem data's steps
    step(ctx, s, st) {
      const b = clamp(st.bar != null ? +st.bar : s.b, 0, s.m.length - 1), m = s.m[b]; s.b = b;
      if (st.cut) this.recut({ s, toast: () => { } }, b, clamp(+st.cut, 1, 100));
      if (st.shade != null) { this.setN({ s }, b, +st.shade); s.col = Object.assign({}, s.col); arr(m).forEach((x, i) => { if (x) s.col[b + ':' + i] = '#FB8C00'; }); s.rev['f' + b] = true; }
      if (st.show) s.rev['f' + b] = true;
    },
    // its own steps: shade the answer bar one part at a time (up to 10 steps), each part lit, with the running total
    steps(ctx) {
      const s = ctx.s;
      // compare: shade each fraction on its own bar, one bar per step, then point to the longer shaded part
      if (s.cmp && s.m.length > 1) {
        const want = s.m.map(m => cnt(m)), val = s.m.map((m, i) => want[i] / m.d), out = [];
        const upTo = (S, k) => S.m.forEach((m, i) => this.setN({ s: S }, i, i <= k ? want[i] : 0));
        s.m.forEach((m, i) => { const ids = []; for (let j = 0; j < want[i]; j++) ids.push(`[data-i="${i}:${j}"]`);
          out.push({ say: `Bar ${i + 1}: ${m.d} equal parts. Shade ${want[i]} of them: ${want[i]}/${m.d}.`, run: S => upTo(S, i), hi: ids }); });
        const mx = Math.max(...val), mn = Math.min(...val), top = val.map((v, i) => Math.abs(v - mx) < 1e-9 ? i : -1).filter(i => i >= 0);
        const nm = i => `${want[i]}/${s.m[i].d}`, ids = [];
        top.forEach(i => { for (let j = 0; j < want[i]; j++) ids.push(`[data-i="${i}:${j}"]`); });
        const say = Math.abs(mx - mn) < 1e-9 ? `The shaded parts are the same length, so ${s.m.map((_, i) => nm(i)).join(' = ')}.`
          : top.length === 1 ? `The ${nm(top[0])} bar has the longest shaded part, so ${nm(top[0])} is the greatest.`.replace('longest', s.m.length === 2 ? 'longer' : 'longest').replace('the greatest', s.m.length === 2 ? 'greater' : 'the greatest')
          : `The longest shaded parts: ${top.map(nm).join(' and ')}.`;
        out.push({ say, run: S => { upTo(S, S.m.length - 1); S.col = {}; top.forEach(i => { for (let j = 0; j < want[i]; j++) S.col[i + ':' + j] = '#2E7D32'; }); }, hi: ids });
        return out;
      }
      const b = s.m.findIndex(m => m.tgt != null); if (b < 0) return [];
      const J = TK.FJ && TK.FJ.parse(); // (a take-away set-up whose answer is the starting amount, 11/8 − 2/8 "answer 11": the answer is the amount left)
      if (J && s.m[b].d === J.d && (s.m[b].tgt === J.total || (J.op === '-' && s.m[b].tgt === J.n[0]))) { s.m[b].tgt = J.total; return this.joinSteps(ctx, b, J); }
      const m = s.m[b], n = m.tgt, d = m.d, per = Math.max(1, Math.ceil(n / 10)), out = [];
      for (let p = 0; p < n; p += per) {
        const v = Math.min(n, p + per), add = v - p, ids = [];
        for (let i = p; i < v; i++) ids.push(`[data-i="${b}:${i}"]`);
        const part = add === 1 ? `Part ${v}` : `Parts ${p + 1} to ${v}`;
        let say = p ? `${part}: ${add}/${d}. ${p}/${d} + ${add}/${d} = ${v}/${d}` : `${part}: ${v}/${d}`;
        if (v === n) say += `. ${v}/${d} is shaded.`;
        out.push({ say, run: S => { this.setN({ s: S }, b, v); }, hi: ids });
      }
      return out;
    },
    // Tim 14 Dec (3/8 + 4/8): each part in its own color on the answer bar, then they join (or the second is taken away);
    // the problem's own bars (one per fraction) wear the same colors
    joinSteps(ctx, b, J) {
      const s = ctx.s, FJ = TK.FJ, out = [], ids = (a, z) => { const r = []; for (let i = a; i < z; i++) r.push(`[data-i="${b}:${i}"]`); return r; };
      const own = [], used = new Set(); J.n.forEach(n => { const k = s.m.findIndex((m, x) => x !== b && !used.has(x) && m.d === J.d && cnt(m) === n); if (k >= 0) used.add(k); own.push(k); });
      const paintOwn = S => own.forEach((k, i) => { if (k < 0 || !S.m[k]) return; arr(S.m[k]).forEach((x, j) => { if (x) S.col[k + ':' + j] = FJ.fill[i]; }); });
      // shade the answer bar: ranges [from, to) in colors
      const paint = (S, ranges, shaded) => { S.m[b].tgt = J.total; this.setN({ s: S }, b, shaded); S.col = {}; paintOwn(S); ranges.forEach(([a, z, c]) => { for (let i = a; i < z; i++) S.col[b + ':' + i] = c; }); S.b = b; };
      if (J.op === '+') {
        let at = 0; const R = [];
        J.n.forEach((n, i) => { const a = at, z = at + n; R.push([a, z, FJ.fill[i]]); at = z; const RR = R.slice();
          out.push({ html: true, say: FJ.say(J, i), run: S => paint(S, RR, z), hi: ids(a, z) }); });
        out.push({ html: true, say: FJ.say(J, J.n.length), run: S => { paint(S, R, J.total); S.rev['f' + b] = true; }, hi: ids(0, J.total) });
      } else {
        const [a0, a1] = J.n;
        out.push({ html: true, say: FJ.say(J, 0), run: S => paint(S, [[0, a0, FJ.fill[0]]], a0), hi: ids(0, a0) });
        out.push({ html: true, say: FJ.say(J, 1), run: S => paint(S, [[0, a0 - a1, FJ.fill[0]], [a0 - a1, a0, FJ.fill[1]]], a0), hi: ids(a0 - a1, a0) });
        out.push({ html: true, say: FJ.say(J, 2), run: S => { paint(S, [[0, J.total, FJ.fill[0]]], J.total); S.rev['f' + b] = true; }, hi: ids(0, J.total) });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { bars: s.m.map(m => ({ den: m.d, wholes: m.nb, shaded: cnt(m) })), den: s.m[0].d, shaded: cnt(s.m[0]), coloured: Object.keys(s.col).length, ink: s.ink.length, shape: shapeOf(ctx), drawn: drawnShape(ctx), view: viewOf(ctx) }; },
    draw(ctx) {
      if (SH.draw(ctx, { kinds: SHAPES })) return;
      const { s, v } = ctx, tz = ctx.z || 1, shp = drawnShape(ctx), vw = viewOf(ctx);
      // the pill row (shapes; Mixed | Improper | Both once a bar goes past 1 whole); a short room keeps it behind the gear
      FS.head(ctx, { kinds: SHAPES, shape: shapeOf(ctx), view: canView(s) ? vw || '' : null, hide: v.host.clientHeight < 250 });
      const rm = ctx.room(), sh = shp !== 'bar';
      // the bars' height for the room's shape: one bar is one tall bar, two bars are two big bars (Tim: no thin bar in white)
      const rows = sh ? s.m.length : s.m.reduce((n, m) => n + m.nb, 0), extra = sh ? 0 : s.m.reduce((n, m) => n + (m.nb - 1) * 0.16, 0);
      const labH = sh && vw && vw !== 'improper' ? 60 : 0, wordsH = vw === 'both' ? 116 : 0, RL = !sh && vw && vw !== 'improper' ? 190 : 0;
      const Ht = rm.w > 40 && rm.h > 40 ? (X + BW + 12 + RL) * rm.h / rm.w : 0;
      const bh = Ht ? clamp(Math.floor((Ht - Y0 - 12 - (s.cap ? 74 : 0) - (s.m.length - 1) * GAP - s.m.length * labH - wordsH) / (rows + extra)), sh ? 150 : BH0, sh ? 460 : 720) : (sh ? 240 : BH0);
      Object.defineProperty(s, '_bh', { value: bh, writable: true, configurable: true, enumerable: false });
      const G = geo(s, shp, vw), BH = G.BH, RH = G.RH, ls = clamp((sh ? Math.min(BH, 150) : BH) * 0.4, 40, 64) * Math.min(tz, 1.2);
      let g = '';
      // the caption's "?"s are the bars' fractions in order, each one shown once its bar is shown
      if (s.cap) { let q = 0; const cap = s.cap.replace(/\?/g, () => { const b = q++, m = s.m[b]; return m && m.tgt != null && !isHid(ctx, b) ? String(cnt(m)) : '?'; });
        g += W1.textSVG((X + BW) / 2 + X / 2, Y0 + 26, cap, 40 * tz, 't-ink'); }
      const num = (x, y, n, fs) => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${fs.toFixed(1)}" text-anchor="middle" dominant-baseline="central" fill="${BLUE}" font-weight="700" pointer-events="none" font-family="Lexend, sans-serif">${n}</text>`;
      const lab1 = (x, y, n, d, a) => n === d ? `<text x="${x}" y="${y}" font-size="36" text-anchor="${a}" dominant-baseline="central" fill="${BLUE}" font-weight="700" pointer-events="none" font-family="Lexend, sans-serif">1 whole</text>` : n ? W1.fracSVG(a === 'start' ? x + 26 : x, y, n, d, 32) : '';
      s.m.forEach((m, b) => {
        const a = arr(m), y0 = G.tops[b], hid = isHid(ctx, b), c = cnt(m), cur = s.b === b && s.m.length > 1;
        // the bar's fraction at its left: its name ("1/2"), or what is shaded now; a "?" while it is the question
        const lab = hid ? `?/${m.d}` : (m.name || `${c}/${m.d}`), fy = y0 + (sh ? G.cs[b] : BH) / 2;
        const lh = Math.min((sh ? Math.max(G.cs[b], 110) : BH) - 8, ls * 3.2), ly = fy - lh / 2;
        g += `<g class="fb-l" data-bl="${b}"><rect class="${hid ? 'qbox' : 'fb-lab' + (cur ? ' on' : '')}" x="4" y="${ly}" width="${X - 20}" height="${lh}" rx="16"/>` +
          (hid && m.ask ? `<text x="${(X - 12) / 2}" y="${fy}" font-size="${ls * 1.2}" text-anchor="middle" dominant-baseline="central" class="qtxt">?</text>` : hid ? `<text x="${(X - 12) / 2}" y="${fy - ls * 0.55}" font-size="${ls * 0.9}" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text><line x1="30" x2="${X - 42}" y1="${fy + 2}" y2="${fy + 2}" class="w1-fbar"/><text x="${(X - 12) / 2}" y="${fy + ls * 0.7}" font-size="${ls * 0.8}" text-anchor="middle" dominant-baseline="middle" class="t-ink" font-weight="700">${m.d}</text>`
            : W1.textSVG((X - 12) / 2, fy, lab, /\d\s*\/|^.{1,3}$/.test(lab) ? ls : Math.min(ls, 205 / lab.length), 't-ink')) + '</g>';
        let run = 0;
        for (let k = 0; k < m.nb; k++) {
          const P = sh ? G.partsOf(b, k) : null, inW = a.slice(k * m.d, (k + 1) * m.d).filter(Boolean).length;
          for (let j = 0; j < m.d; j++) {
            const i = k * m.d + j, cc = s.col[b + ':' + i], st = cc ? ` style="fill:${esc(cc)}"` : '', sw = m.d > 40 ? 1 : 2.5;
            if (sh) {
              const p = P.parts[j], ar = Math.sqrt(FS.area(p.poly));
              g += `<path class="fb-part${a[i] ? ' on' : ''}" data-i="${b}:${i}" d="${p.path}" stroke-width="${m.d > 24 ? 1.5 : 2.5}" stroke-linejoin="round"${st}/>`;
              const nums = vw && vw !== 'mixed';
              if (a[i]) run++;
              if (a[i] && nums && ar >= 26) g += num(p.c[0], p.c[1], run, clamp(ar * 0.42, 14, 40));
              else if (s.lab && ar >= 40 && !nums) g += W1.fracSVG(p.c[0], p.c[1], 1, m.d, clamp(ar * 0.22, 12, 30));
            } else {
              const [x, yy, w] = G.rect(b, i);
              g += `<rect class="fb-part${a[i] ? ' on' : ''}" data-i="${b}:${i}" x="${x.toFixed(2)}" y="${yy}" width="${w.toFixed(2)}" height="${BH}" stroke-width="${sw}"${st}/>`;
              const nums = vw && vw !== 'mixed';
              if (a[i]) run++;
              if (a[i] && nums && w >= 26) g += num(x + w / 2, yy + BH / 2, run, clamp(Math.min(w * 0.5, BH * 0.42), 14, 44));
              else if (s.lab && w >= 34 && !nums) g += W1.fracSVG(x + w / 2, yy + BH / 2, 1, m.d, clamp(Math.min(w / 3, BH / 4), 14, 40));
            }
          }
          if (sh) {
            const [cx0, cy0, cw] = G.cell(b, k);
            g += `<path class="fb-edge" d="${P.edge}" stroke-linejoin="round"/>`;
            if (vw && vw !== 'improper') g += lab1(cx0 + cw / 2, cy0 + cw + (inW === m.d ? 28 : 32), inW, m.d, 'middle');
          } else {
            const y = y0 + k * RH;
            g += `<rect class="fb-edge" x="${X}" y="${y}" width="${BW}" height="${BH}"/>`;
            if (cur) g += `<rect x="${X - 6}" y="${y - 6}" width="${BW + 12}" height="${BH + 12}" rx="8" fill="none" stroke="var(--accent)" stroke-width="4" pointer-events="none"/>`;
            if (vw && vw !== 'improper') g += lab1(X + BW + 22, y + BH / 2, inW, m.d, 'start');
          }
        }
        if (sh && cur) { const [x1] = G.cell(b, 0), [x2, , w2] = G.cell(b, m.nb - 1); g += `<rect x="${x1 - 10}" y="${y0 - 8}" width="${x2 + w2 - x1 + 20}" height="${G.cs[b] + 16 + G.labH}" rx="12" fill="none" stroke="var(--accent)" stroke-width="4" pointer-events="none"/>`; }
      });
      // Both: the two ways to count, for the bar picked (or the first bar past 1 whole)
      if (vw === 'both') {
        const b = s.m[s.b] && cnt(s.m[s.b]) ? s.b : Math.max(0, s.m.findIndex(m => cnt(m) > m.d)), m = s.m[b], W0 = FS.words(cnt(m), m.d), yW = G.H - 12 - G.wordsH + 10;
        if (cnt(m) && !isHid(ctx, b)) g += `<text x="${(X + BW) / 2 + X / 2}" y="${yW + 34}" font-size="32" text-anchor="middle" fill="${BLUE}" font-weight="700" pointer-events="none" font-family="Lexend, sans-serif">${esc(W0.mixed)}</text>` +
          `<text x="${(X + BW) / 2 + X / 2}" y="${yW + 84}" font-size="32" text-anchor="middle" class="t-ink" font-weight="700" pointer-events="none" font-family="Lexend, sans-serif">${esc(W0.improper)}</text>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Fraction bars${sh ? ' as ' + shp + 's' : ''}">${g}</svg>`;
      ctx.minFs = 30; size(ctx, G.W, G.H);
    },
    paint(s, b, i, val) { const m = s.m[b]; if (!m) return; const a = arr(m); if (i >= a.length) return; a[i] = val; if (!val) delete s.col[b + ':' + i]; m.on = a.join(''); },
    parts: '[data-i], [data-bl]',
    partLabel: (ctx, el) => { if (el.dataset.bl != null) return 'Bar ' + (+el.dataset.bl + 1); const [b, i] = el.dataset.i.split(':').map(Number); return `Part ${i % ctx.s.m[b].d + 1} of bar ${b + 1}`; },
    part: (ctx, el) => { const u = el.closest && el.closest('.wyt [data-i]'); return u ? 'p' + u.dataset.i : null; },
    getCol: (ctx, id) => ctx.s.col[id.slice(1)] || null,
    setCol(ctx, id, c) { const s = ctx.s, [b, i] = id.slice(1).split(':').map(Number); if (!s.m[b]) return; if (c) { s.col[b + ':' + i] = c; if (s.m[b].on[i] === '0') this.paint(s, b, i, 1); s.col[b + ':' + i] = c; } else delete s.col[b + ':' + i]; },
    // a keyboard press on a part or a bar's fraction does what a tap does
    tap(ctx, el) { this.tapAt(ctx, el); },
    tapAt(ctx, el) {
      const u = el.closest && el.closest('[data-i]'), l = el.closest && el.closest('[data-bl]'), s = ctx.s;
      if (u) { const [b, i] = u.dataset.i.split(':').map(Number); return ctx.act(() => { s.b = b; this.paint(s, b, i, s.m[b].on[i] === '1' ? 0 : 1); }); }
      if (l) { const b = +l.dataset.bl; return ctx.act(() => { s.b = b; if (isHid(ctx, b)) s.rev['f' + b] = true; }); }
    },
    mount(ctx) {
      TK.touch(ctx, {
        grab: el => { const l = el.closest && el.closest('[data-bl]'); return l && ctx.s.m.length > 1 ? { b: +l.dataset.bl } : null; },
        over: () => ({ text: 'Drag off the tool to take this bar away' }),
        remove: ref => def.drop(ctx.s, ref.b),
        tap: el => def.tapAt(ctx, el),
        paint: (g, el, first) => {
          const u = el.closest && el.closest('[data-i]'); if (!u) return; const [b, i] = u.dataset.i.split(':').map(Number), s = ctx.s;
          if (first) { TK.closePops(); ctx.act(() => { }); ctx.hist.length && ctx.hist.pop(); ctx.save(); g.seen = new Set(); g.val = s.m[b].on[i] === '1' ? 0 : 1; s.b = b; }
          const id = b + ':' + i; if (g.seen.has(id)) return; g.seen.add(id); this.paint(s, b, i, g.val); ctx.draw();
        },
      });
    },
    partC(ctx, b, i) { const G = geo(ctx.s, drawnShape(ctx), viewOf(ctx)), m = ctx.s.m[b] || ctx.s.m[0], [x, y, w, h] = G.rect(Math.min(b, ctx.s.m.length - 1), clamp(i, 0, m.on.length - 1)); return P2S(ctx, x + w / 2, y + h / 2); },
    help: [
      { demo: 'paint', say: 'Tap a part to shade it. Drag across a bar to shade many parts.', show: ctx => ({ pts: [def.partC(ctx, 0, 0), def.partC(ctx, 0, Math.floor(ctx.s.m[0].d / 2)), def.partC(ctx, 0, ctx.s.m[0].d - 1)] }) },
      { demo: 'step', say: 'Use Parts − and + to cut the bar into more or fewer equal parts.', show: ctx => ({ tap: true, pts: [TK.util.elC(ctx, '[data-cc="den"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Add a bar (in the gear) to compare: each bar can have its own parts.', show: ctx => ({ tap: true, pts: [TK.util.elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap a ? to see the fraction, or tap Show answer.', show: ctx => ({ tap: true, pts: [TK.util.elC(ctx, '.qbox') || def.partC(ctx, 0, 0)] }) },
    ],
    tips: ['Load this problem puts every bar of the problem one above the other: a ½ bar above a tenths bar shows ½ = 5/10.',
      'Show steps plays how the answer is found on the bars; after the answer it repeats by itself (Pause stops it).',
      'Cut each part in 2 (in the gear): the shading stays, so 1/2 = 2/4 is seen.',
      'Color 2 parts one color and 1 part another with the pen\'s Color parts to show 2/5 + 1/5.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s, drawnShape(ctx), viewOf(ctx)), [x, y, w, h] = G.rect(0, 0); return R2S(ctx, x, y, G.sh ? w : BW * 0.4, G.sh ? h : G.BH); }, say: 'Tap a part to shade it, or drag across the bar.', side: 'below' },
      HELPBTN],
    cnt, geo,
  };
  TK.define(def);
})();
