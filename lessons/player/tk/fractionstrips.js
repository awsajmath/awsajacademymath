/* Kit tool: fractionstrips (Fraction wall / strips). TOOL_SPECS 3.2. Built on the Touch + Context kit (tk.js).
   Set-up keys (every shape the lessons use, scanned 28 Nov from lessons/_kit/defs):
     dens     the rows, e.g. [1, 4, 8] (any denominator 1 to 100; the lessons use up to 100, and 2 to 5 rows)
     shade    parts shaded per row, from the left, e.g. { "4": 3, "8": 6 } (a row that is not in dens is added)
     line     where the ruler line stands: "3/4", improper "7/4", mixed "2 3/4", "107/10". A line past 1 makes the wall that
              many wholes long (up to 12). When no row has a part end at the line ("1/3" with dens [1, 8]) the line's own
              row (its denominator, in lowest terms) is added, so the line always stands at part ends.
     pieces   pieces in the tray at the start: "3/8" = 3 pieces of 1 eighth (["9/12", "1/12"] = 10 twelfths)
     labels   "fraction" (default: stacked unit fractions), "word" ("quarter") or "none"; wholes (1 to 12);
     compare  two fractions, e.g. ["5/8", "5/7"]: shaded in their rows, "more" by the bigger; answer; label.
   Every fraction is drawn stacked (numerator over a bar over the denominator), never with a slash.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a part = shade it / clear it (and pick its strip); tap a
   strip's name = pick the strip (tap again = let go); tap a "?" = show it / hide it; tap the red handle = the line moves to
   the next part end (past the end: put away); tap a piece in the tray = take it out. Drag the red handle (it snaps to part
   ends: the strips that line up are ringed), drag a part into the tray (pieces snap end to end), drag a strip's name to
   move the strip, drag a piece out of the tray; draw a ring round parts = shade them (all shaded: clear them).
   Beside each strip (part of the picture, no readings row): a "?" box, tap to show: where the line stands on it (a ringed
   strip: 3/4 = 6/8 reads down the column), else its shaded amount; beside the tray, the pieces' sum.
   Under the picture: Line − / + (part end to part end; its place as a fraction), and Strips − / + (no strip picked) or
   Cut in 2 (a strip picked). Behind the gear: Strips − / + (a strip picked), the picked strip's Parts − / +, Join pairs,
   Shade / clear the strip, Take this strip away; Labels Fractions | Words | None, Clear all the shading, Empty the tray.
   The parts grow taller to fill a short wide room.
   Shapes (shared kit, TK.FS): Bars (the wall, the default), Circles, Squares, Triangles or Hexagons from the pill row or the
   gear (the set-up's shape: key first, then the teacher's pick). In a shape each strip is one shape per whole cut into exactly
   equal parts, the strips side by side (3/4 = 6/8 reads across); the ruler line is a red ray from each shape's centre and the
   strips it lands on are ringed; tap to shade, Line - / +, the "?" boxes and Show steps work the same. Dragging the handle,
   dragging parts into the tray and moving strips need the wall's straight line, so they stay with Bars (a tray with pieces
   still shows, as a bar, under the shapes). A wall longer than 3 wholes or a strip of more than 24 parts stays bars.
   Count as Mixed | Improper | Both (a wall past 1 whole): the "?" boxes and the tray's sum read 7/4, 1 3/4, or both.
   Show steps: each shaded strip's fraction, then where the line stands on the ringed strips (or the comparison), then the tray. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, P1 = window.AwsajP1; if (!TK || !W1 || !W2 || !P1) return;
  const { esc, clamp, int, T, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size, fracHTML, parseNum } = TK.util;
  const COL = { 1: '#9ec5f0', 2: '#f6a6a6', 3: '#ffd58a', 4: '#a8dba8', 5: '#c9b3f0', 6: '#f7c29e', 7: '#9fe0dc', 8: '#f3b0d6', 9: '#d7e39a', 10: '#b5c7f5', 11: '#e8c4a0', 12: '#f4a259' };
  const PAL = Object.values(COL);
  const colOf = d => COL[d] || PAL[d % PAL.length];
  const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
  const EPS = 1e-7;
  const X0 = 190, SL = 1080, RO = 150, GAP = 14, TOP = 84, GW = X0 + SL + RO + 20;
  // the parts' height: drawn taller (up to 160) when the room is short and wide, so the wall fills it (one per wall)
  const RHM = new WeakMap(), rhOf = s => RHM.get(s) || 88;
  // "3/4" -> { n: 3, d: 4 }; "2 3/4" -> 11/4; 0.5 -> 1/2 (d up to 100)
  function frac(v) {
    if (v == null || v === '') return null;
    const s = String(v).trim().replace(/[−–]/g, '-');
    let m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/); if (m && +m[3]) return { n: +m[1] * +m[3] + +m[2], d: +m[3] };
    m = s.match(/^(\d+)\/(\d+)$/); if (m && +m[2]) return { n: +m[1], d: +m[2] };
    const x = parseNum(s); if (!Number.isFinite(x) || x < 0) return null;
    for (let d = 1; d <= 100; d++) if (Math.abs(x * d - Math.round(x * d)) < 1e-6) return { n: Math.round(x * d), d };
    return null;
  }
  const fv = f => f ? f.n / f.d : 0;
  const shN = r => r.sh.length;
  const contig = r => r.sh.every((x, i) => r.sh.includes(i)) && r.sh.length && Math.max(...r.sh) === r.sh.length - 1;
  // the ruler line always stands at a part end of some row
  const ends = s => { const o = []; s.rows.forEach(r => { for (let i = 0; i <= r.d * s.W; i++) o.push(i / r.d); }); return o; };
  const snap = (s, v) => ends(s).reduce((b, x) => Math.abs(x - v) < Math.abs(b - v) ? x : b, 0);
  const aligned = (s, v) => v > EPS ? s.rows.filter(r => Math.abs(v * r.d - Math.round(v * r.d)) < 1e-6) : [];
  const trayLen = s => s.tray.reduce((a, p) => a + 1 / p.d, 0);
  const fr = (n, d) => d === 1 ? String(n) : fracHTML(n, d);
  const words = (n, d) => `${n} ${P1.partWord(d, n)}`;
  function sumOf(s) {               // the tray: a + b + ... = total (one denominator when the pieces share one)
    if (!s.tray.length) return null;
    const ds = [...new Set(s.tray.map(p => p.d))], L = ds.reduce((a, d) => a * d / gcd(a, d), 1);
    const runs = []; s.tray.forEach(p => { const r = runs[runs.length - 1]; if (r && r.d === p.d) r.n++; else runs.push({ n: 1, d: p.d }); });
    const tot = runs.reduce((a, r) => a + r.n * L / r.d, 0);
    return { runs, n: tot, d: L, html: runs.map(r => fr(r.n, r.d)).join(' + ') + ' = ' + fr(tot, L), txt: runs.map(r => words(r.n, r.d)).join(' + ') + ' = ' + words(tot, L) };
  }
  const wholesNeeded = s => Math.max(1, Math.ceil(Math.max(s.line || 0, ...s.rows.map(r => shN(r) / r.d)) - EPS));
  function geo(s) {
    const RH = rhOf(s), TW = Math.max(1, Math.ceil(trayLen(s) - EPS)), span = Math.max(s.W, TW), Lw = SL / span;
    const ry = s.rows.map((r, i) => TOP + i * (RH + GAP)), trayY = TOP + s.rows.length * (RH + GAP) + 26;
    return { RH, Lw, span, TW, ry, trayY, W: GW, H: trayY + RH + 20 };
  }
  // the part ends, sorted, once each
  const endList = s => ends(s).sort((a, b) => a - b).filter((x, i, a) => !i || x - a[i - 1] > 1e-9);
  function addRow(s, d) { const r = { id: s.nid++, d: clamp(d, 1, 100), sh: [] }; s.rows.push(r); return r; }
  const rowOf = (s, d) => s.rows.find(r => r.d === d);
  // shapes (TK.FS): the pick, the shape drawn (bars when the wall is long or its parts are thin), the Mixed | Improper view
  const FS = TK.FS, SHAPES = ['bar', 'circle', 'square', 'triangle', 'hexagon'];
  const shapeOf = ctx => FS.cur(ctx, ctx.s && ctx.s.shp0, 'bar');
  const drawnShape = ctx => { const s = ctx.s; return s.W > 3 || s.rows.some(r => r.d > 24) ? 'bar' : shapeOf(ctx); };
  const canView = s => s.W > 1 || trayLen(s) > 1 + EPS;
  const viewOf = ctx => (canView(ctx.s) ? ctx._fsView || null : null);
  const SGM = new WeakMap();   // the shapes' layout last drawn (taps, rings and the help find the parts in it)
  const mixT = (n, d) => (n % d ? (n >= d ? `${Math.floor(n / d)} ${n % d}/${d}` : `${n}/${d}`) : String(n / d));
  // a "?" box's reading in the view: improper (7/4), mixed (1 3/4) or both, one over the other
  function qRead(vw, n, d, cx, cy, h, F, w) {
    const fz = Math.min(26 * F, h * 0.42);
    if (d === 1 || n < d || !vw || vw === 'improper') return W1.fracSVG(cx, cy, n, d, fz);
    if (vw === 'mixed' || n % d === 0) return W1.textSVG(cx, cy, mixT(n, d), fz * 1.15);
    // both: 7/4 = 1 3/4 on one line in a wide box, else one over the other
    if (w >= 190) return W1.fracSVG(cx - w * 0.3, cy, n, d, fz * 0.9) + T(cx - w * 0.1, cy, '=', fz, 't-ink') + W1.textSVG(cx + w * 0.2, cy, mixT(n, d), fz * 1.05);
    return W1.fracSVG(cx, cy - h * 0.22, n, d, fz * 0.62) + W1.textSVG(cx, cy + h * 0.25, '= ' + mixT(n, d), fz * 0.72);
  }
  // the strips as shapes: per strips side by side in a line (as many as draw the shapes biggest in the room), one shape per whole
  function geoS(s, shp, rm) {
    const n = s.rows.length, W = s.W, g = 16, CG = 48, LAB = 62, QH = 104, UW = GW - 40, tray = s.tray.length > 0;
    let best = null;
    for (let per = 1; per <= n; per++) {
      const lines = Math.ceil(n / per), cs = Math.min(300, (UW - (per - 1) * CG - per * (W - 1) * g) / (per * W));
      if (cs < 70 && best) continue;
      const lineH = LAB + cs + QH, H = 24 + lines * lineH + (lines - 1) * 20 + (tray ? 140 : 0);
      const sc = rm.w > 0 && rm.h > 0 ? Math.min(rm.w / GW, rm.h / H) : Math.min(1, 700 / H), score = cs * sc;
      if (!best || score > best.score + 0.01) best = { per, lines, cs, lineH, H, score };
    }
    const { per, cs, lineH, H } = best, cellW = W * cs + (W - 1) * g, PC = {};
    const cell = ri => { const ln = Math.floor(ri / per), col = ri % per, inL = Math.min(per, n - ln * per), lw = inL * cellW + (inL - 1) * CG;
      return { x: (GW - lw) / 2 + col * (cellW + CG), y: 24 + ln * (lineH + 20), w: cellW }; };
    const partsOf = (ri, w) => { const k = ri + ':' + w; if (!PC[k]) { const c = cell(ri); PC[k] = FS.parts(shp, s.rows[ri].d, c.x + w * (cs + g), c.y + LAB, cs, cs); } return PC[k]; };
    const TW = Math.max(1, Math.ceil(trayLen(s) - EPS)), span = Math.max(s.W, TW);
    return { sh: true, shp, cs, LAB, QH, H, W: GW, cell, partsOf, RH: 88, Lw: SL / span, span, TW, trayY: H - 116, ry: s.rows.map((r, i) => cell(i).y) };
  }
  const def = {
    key: 'fractionstrips', title: 'Fraction wall', icon: '🟦', place: 'band', kit: 'Fractions', ctrlAt: 'under', headH: 0, winId: 'p-fractionstrips', fsTool: true, fitAt: 0.75,      // the whole wall shows on a small laptop: its text a little smaller, never a strip cut off
   
    winW: (ctx, AW) => Math.min(AW * 0.94, 1240),
    init(cfg, ctx) {
      if (ctx && cfg.show && ctx._fsView == null && FS.VIEWS.some(v => v[0] === cfg.show)) ctx._fsView = cfg.show;
      const s = { rows: [], nid: 0, tray: [], tid: 0, line: null, lf: null, lab: ['word', 'none'].includes(cfg.labels) ? cfg.labels : 'fraction', cmp: null, W: 1 };
      let dens = (Array.isArray(cfg.dens) ? cfg.dens : cfg.dens != null ? [cfg.dens] : cfg.den != null ? [1, cfg.den] : [1, 2, 3, 4, 6, 8]).map(d => int(d, 0)).filter(d => d >= 1);
      if (!dens.length) dens = [1];
      dens.slice(0, 8).forEach(d => addRow(s, d));
      const sh = cfg.shade && typeof cfg.shade === 'object' && !Array.isArray(cfg.shade) ? cfg.shade : {};
      Object.keys(sh).forEach(k => { const d = int(k, 0); if (d < 1 || d > 100) return; const r = rowOf(s, d) || (s.rows.length < 8 ? addRow(s, d) : null); if (r) r.sh = Array.from({ length: clamp(int(sh[k], 0), 0, d * 12) }, (_, i) => i); });
      // a problem that compares, adds or subtracts 2 or more fractions loads ALL of them (M18, the fraction bar's rule, Tim
      // 8 Dec): one strip per fraction, the same whole, lined up at the left, each shaded to its fraction (3/7 and 6/7 get
      // a strip each). A set-up's own compare list comes first, else the problem's own fractions
      const all = Array.isArray(cfg.compare) ? { fr: cfg.compare.map(frac).filter(Boolean), cmp: true } : Object.keys(cfg).some(k => k !== 'k') && !/^(missing|make-whole|took|shade)$/.test(((TK.FracShow && TK.FracShow.now(cfg, 'fractionstrips')) || {}).kind) ? def.allFracs() : null;
      if (all && all.fr.length >= 2) {
        const used = new Set();
        s.cmp = all.cmp ? [] : null;
        all.fr.slice(0, 6).forEach(f => {
          if (f.d > 100) return;
          // a row of that size the set-up shaded to this fraction (or left empty) is used once; else a new strip
          let r = s.rows.find(x => x.d === f.d && !used.has(x.id) && (!shN(x) || shN(x) === f.n));
          if (!r) { if (s.rows.length >= 8) return; r = addRow(s, f.d); }
          used.add(r.id); r.sh = Array.from({ length: Math.min(f.n, f.d * 12) }, (_, i) => i);
          if (s.cmp) s.cmp.push({ n: f.n, d: f.d, id: r.id });
        });
        // a strip the set-up shaded that is none of the problem's fractions is left empty (no stray amounts)
        s.rows.forEach(x => { if (!used.has(x.id) && x.d > 1) x.sh = []; });
        // the problem's fractions in its own order, top to bottom, under the 1 whole strip (Strip 1 is the first fraction)
        const ord = [...used], rest = s.rows.filter(x => !used.has(x.id)), byId = id => s.rows.find(x => x.id === id);
        s.rows = rest.filter(x => x.d === 1).concat(ord.map(byId), rest.filter(x => x.d > 1));
        if (s.cmp && s.cmp.length < 2) s.cmp = null;
        // an add problem (2/3 + 3/4): the fractions also go in the tray, end to end, so the sum can pass 1 whole and its
        // "?" beside the tray is the answer (tool audit 11 Dec: the wall stopped at 1 whole)
        if (all.add && !(Array.isArray(cfg.pieces) && cfg.pieces.length)) s.add = true;
        if (s.add) all.fr.slice(0, 6).forEach(f => { for (let i = 0; i < f.n && s.tray.length < 60; i++) s.tray.push({ id: s.tid++, d: f.d }); });
      }
      const L = frac(cfg.line);
      if (L) { s.line = fv(L); s.lf = { n: L.n, d: L.d }; }
      (Array.isArray(cfg.pieces) ? cfg.pieces : []).forEach(p => { const f = frac(p); if (!f || f.d > 100) return; for (let i = 0; i < Math.min(f.n, 60); i++) s.tray.push({ id: s.tid++, d: f.d }); });
      s.W = clamp(int(cfg.wholes, 0) || wholesNeeded(s), 1, 12);
      if (s.line != null) { s.line = Math.min(s.line, s.W); if (!aligned(s, s.line).length && L) { const g = gcd(L.n, L.d), d = L.d / g; if (d <= 100 && s.rows.length < 8) addRow(s, d); } }
      s.shp0 = FS.norm(cfg.shape);
      return s;
    },
    // Show me: the shared fraction steps (TK.FracShow, tk/fracplan.js). A wall without the problem's fractions, or with its
    // answer shaded, opens with the problem's own strips
    demo: ctx => (TK.FracShow ? TK.FracShow.demo(ctx) : null),
    fromProb(cfg) {
      const X = TK.FracShow; if (!X) return null; const c0 = X.src(cfg), p = X.now(cfg, 'fractionstrips'); if (!p || !p.tr || !p.tr.length) return null;
      const s = def.init(c0), G = p.tr.filter(t => !t.q), dens = s.rows.map(r => r.d), told = s.rows.some(r => shN(r) && X.tells(p, shN(r) / r.d));
      if (p.kind === 'shade') return s.rows.some(r => shN(r)) || !s.rows.some(r => r.d === G[0].d) ? { k: c0.k, dens: [1, G[0].d], shade: {}, _c0: c0 } : null;   // the children shade it
      const has = G.every(t => s.rows.some(r => r.d === t.d && (!t.n || !shN(r) || shN(r) === t.n)));
      if (has && !told) return null;
      const c = Object.assign({}, c0, { _c0: c0 }), ds = G.map(t => t.d), uni = ds.filter((d, i) => ds.indexOf(d) === i);
      if (ds.some(d => d > 100)) return null;
      delete c.compare; delete c.pieces; delete c.line;
      c.dens = [1].concat(uni.filter(d => d > 1)); if (has) c.dens = dens.filter((d, i) => dens.indexOf(d) === i); c.shade = {}; G.forEach(t => { if (t.n && !c.shade[t.d]) c.shade[t.d] = t.n; });
      return c;
    },
    fix(ctx) { const s = ctx.s; s.rows = s.rows || []; s.tray = s.tray || []; },
    // the problem's own fractions, when it compares (greater, less, order, <, >) or adds / subtracts 2 or more of them
    // (the same reading as the fraction bar's allFracs, PR 38)
    allFracs() {
      let t = ''; try { t = TK.textOf(TK.probEl()) || ''; } catch (e) { return null; }
      const seen = [], fr = [];
      String(t).replace(/(?:^|[^\d\/])(\d{1,3})\s*\/\s*(\d{1,3})(?![\d\/])/g, (m, n, d) => { const k = n + '/' + d; if (+d >= 1 && +d <= 100 && !seen.includes(k)) { seen.push(k); fr.push({ n: +n, d: +d }); } return m; });
      if (fr.length < 2) { const J = TK.FJ && TK.FJ.parse(); return J ? { fr: J.n.map(n => ({ n, d: J.d })), cmp: false, add: J.op === '+' } : null; }
      const cmp = /\b(greater|greatest|less|least|smaller|smallest|larger|largest|bigger|biggest|compare|order|more|fewer|same|equal)\b|[<>]/i.test(t);
      const op = /[+−–]|\badd\b|\bsubtract\b|\bsum\b|\bdifference\b|\btake away\b/i.test(t);
      if (!cmp && !op) return null;
      return { fr, cmp: cmp && !op, add: op && /\+|\badd\b|\bsum\b/i.test(t) && !/[−–]|\bsubtract\b|\btake away\b|\bdifference\b/i.test(t) };
    },
    hasAnswer: ctx => !!(ctx.s.cmp && ctx.s.cmp.length > 1),
    // the strips that end at the line (not the 1 whole strip, unless the line is at a whole)
    eqRows(s) { return s.line != null && s.line > EPS ? aligned(s, s.line).filter(r => r.d > 1) : []; },
    // every value is on the picture ("?" boxes beside the strips and the tray, the line's place on the Line stepper): no
    // readings row, so the wall keeps its room
    read: () => [],
    // the line's place as a fraction: as the problem gave it, else in lowest terms
    lineF(s) { if (s.line == null || s.line < EPS) return null; if (s.lf && Math.abs(fv(s.lf) - s.line) < EPS) return s.lf; return frac(String(s.line)) || { n: Math.round(s.line * 100), d: 100 }; },
    picked(ctx) { const id = ctx.sel && ctx.sel.row; return id != null ? ctx.s.rows.find(r => r.id === id) || null : null; },
    controls(ctx) {
      const s = ctx.s, r = this.picked(ctx), E = endList(s), cur = s.line || 0, lf = this.lineF(s);
      const nxt = E.find(x => x > cur + EPS), prv = [...E].reverse().find(x => x < cur - EPS);
      const nd = [2, 3, 4, 5, 6, 8, 10, 12].find(d => !rowOf(s, d)) || 12, all = r && shN(r) >= r.d * s.W;
      return [
        { t: 'step', k: 'line', label: 'Line', val: s.line == null ? 0 : Math.max(0, E.findIndex(x => Math.abs(x - s.line) < 1e-6)), html: lf ? fr(lf.n, lf.d) : '0', min: 0, max: E.length - 1,
          inc: () => { if (nxt == null) { ctx.toast('The line is at the end of the wall'); return false; } s.line = nxt; },
          dec: () => { if (s.line == null) return false; s.line = prv != null && prv > EPS ? prv : null; } },
        { t: 'step', k: 'rows', label: 'Strips', val: s.rows.length, min: 1, max: 8, opt: !!r,
          inc: () => { if (s.rows.length >= 8) { ctx.toast('Up to 8 strips'); return false; } addRow(s, nd); },
          dec: () => { if (s.rows.length < 2) { ctx.toast('The wall needs a strip'); return false; } const x = s.rows.pop(); if (ctx.sel && ctx.sel.row === x.id) ctx.sel = null; } },
        r ? { t: 'btn', k: 'cut', label: 'Cut every part in 2', html: 'Cut in 2', ic: 'split', pri: true, dis: r.d * 2 > 100, why: 'Up to 100 parts in a strip', run: () => this.split(ctx, r) } : null,
        r ? { t: 'step', k: 'd', label: 'Parts in the strip', html: String(r.d), val: r.d, min: 1, max: 100, opt: true, inc: () => this.setD(ctx, r, r.d + 1), dec: () => this.setD(ctx, r, r.d - 1) } : null,
        r ? { t: 'btn', k: 'join', label: 'Join the parts in pairs', ic: 'join', opt: true, dis: !!this.joinWhy(r), why: this.joinWhy(r), run: () => this.join(ctx, r) } : null,
        r ? { t: 'btn', k: 'all', label: all ? 'Clear the strip' : 'Shade the whole strip', ic: all ? 'none' : 'fill', opt: true, run: () => { r.sh = all ? [] : Array.from({ length: r.d * s.W }, (_, i) => i); } } : null,
        r ? { t: 'btn', k: 'del', label: 'Take this strip away', ic: 'trash', opt: true, dis: s.rows.length < 2, why: 'The wall needs a strip', run: () => { s.rows = s.rows.filter(x => x !== r); ctx.sel = null; } } : null,
        { t: 'seg', k: 'shp', label: 'Shape', val: shapeOf(ctx), opt: true, opts: FS.KINDS.filter(k => SHAPES.includes(k[0])), pick: v => { def.fsPick(ctx, v, true); } },
        canView(s) ? { t: 'seg', k: 'vw', label: 'Count as', val: viewOf(ctx) || 'none', opt: true, opts: [['none', 'Off']].concat(FS.VIEWS), pick: v => { ctx._fsView = v === 'none' ? null : v; } } : null,
        { t: 'seg', k: 'lab', label: 'Labels', val: s.lab, opt: true, opts: [['fraction', 'Fractions'], ['word', 'Words'], ['none', 'None']], pick: v => { s.lab = v; } },
        { t: 'btn', k: 'clear', label: 'Clear all the shading', ic: 'eraser', opt: true, dis: !s.rows.some(shN), why: 'Nothing is shaded', run: () => { s.rows.forEach(x => { x.sh = []; }); } },
        { t: 'btn', k: 'empty', label: 'Empty the tray', ic: 'trash', opt: true, dis: !s.tray.length, why: 'The tray is empty', run: () => { s.tray = []; Object.keys(s.col).forEach(k => { if (k[0] === 't') delete s.col[k]; }); } },
      ];
    },
    fsPick(ctx, v, inAct) { const k = FS.norm(v); if (!k) return; ctx._fsShp = k; FS.setPick(k, ctx); if (!inAct) ctx.draw(); },
    fsView(ctx, v) { ctx._fsView = ctx._fsView === v ? null : v; ctx.draw(); },
    setD(ctx, r, d) {
      const s = ctx.s; if (d < 1 || d > 100) { ctx.toast(d < 1 ? 'A strip needs at least 1 part' : 'Up to 100 parts in a strip'); return false; }
      r.d = d; r.sh = r.sh.filter(i => i < d * s.W); Object.keys(s.col).forEach(k => { if (k.startsWith('p' + r.id + '_')) delete s.col[k]; });
      if (s.line != null && !aligned(s, s.line).length) s.line = snap(s, s.line) || null;
    },
    // what the model shows (tools_touch_test): the strips' unit fractions, the line's place, the "?" values on show
    shows(ctx) {
      const s = ctx.s, out = [], lf = this.lineF(s), sm = sumOf(s);
      s.rows.forEach(r => { if (r.d === 1) out.push('1'); else if (s.lab === 'fraction') out.push(`1/${r.d}`); if (r.d > 1 && shN(r) && !this.eqRows(s).includes(r) && ctx.shown('r' + r.id)) out.push(`${shN(r)}/${r.d}`); });
      const pk = this.picked(ctx); if (pk) out.push(String(pk.d));
      if (lf) out.push(lf.d === 1 ? String(lf.n) : `${lf.n}/${lf.d}`);
      this.eqRows(s).forEach(r => { if (ctx.shown('e' + r.id)) out.push(`${Math.round(s.line * r.d)}/${r.d}`); });
      if (sm) { s.tray.forEach(p => out.push(`1/${p.d}`)); if (ctx.shown('sum')) out.push(sm.d === 1 ? String(sm.n) : `${sm.n}/${sm.d}`); }
      return [...new Set(out)];
    },
    // Tim 14 Dec (3/8 + 4/8): each part in its own color, then they join (the tray: the parts end to end, the sum's box);
    // take away: the first strip, the part to take away in orange, then what is left
    joinSteps(ctx, J) {
      const s = ctx.s, FJ = TK.FJ, out = [], rows = [], used = new Set();
      J.n.forEach(n => { const r = s.rows.find(x => x.d === J.d && !used.has(x.id) && shN(x) === n); if (r) used.add(r.id); rows.push(r || null); });
      const rid = rows.map(r => r && r.id), cs = (S, id, a, z, c) => { for (let j = a; j < z; j++) S.col['p' + id + '_' + j] = c; };
      if (J.op === '+') {
        if (!s.add || s.tray.length !== J.total || s.tray.some(p => p.d !== J.d)) return null;
        const tray0 = s.tray.slice(); let at = 0; const cut = J.n.map(n => (at += n));
        const show = (S, k) => { S.col = {}; S.tray = tray0.slice(0, cut[k]);
          J.n.forEach((n, i) => { const r = S.rows.find(x => x.id === rid[i]); if (!r) return; r.sh = i <= k ? Array.from({ length: n }, (_, j) => j) : []; if (i <= k) { cs(S, r.id, 0, n, FJ.fill[i]); S.rev['r' + r.id] = true; } });
          let a = 0; J.n.forEach((n, i) => { if (i <= k) tray0.slice(a, a + n).forEach(p => { S.col['t' + p.id] = FJ.fill[i]; }); a += n; }); };
        J.n.forEach((n, i) => { const a = i ? cut[i - 1] : 0; out.push({ html: true, say: FJ.say(J, i), run: S => show(S, i), hi: tray0.slice(a, cut[i]).map(p => `[data-tp="${p.id}"] rect`) }); });
        out.push({ html: true, say: FJ.say(J, J.n.length), run: S => { show(S, J.n.length - 1); S.rev.sum = true; }, hi: tray0.map(p => `[data-tp="${p.id}"] rect`) });
        return out;
      }
      const r0 = rows[0]; if (!r0) return null; const [a0, a1] = J.n, id = r0.id, ids = (a, z) => Array.from({ length: z - a }, (_, j) => `[data-part="${id}:${a + j}"]`);
      const base = S => { S.col = {}; rows.slice(1).forEach((x, i) => { if (x) cs(S, x.id, 0, J.n[i + 1], FJ.fill[i + 1]); }); return S.rows.find(x => x.id === id); };
      out.push({ html: true, say: FJ.say(J, 0), run: S => { const r = base(S); r.sh = Array.from({ length: a0 }, (_, j) => j); cs(S, id, 0, a0, FJ.fill[0]); }, hi: ids(0, a0) });
      out.push({ html: true, say: FJ.say(J, 1), run: S => { const r = base(S); r.sh = Array.from({ length: a0 }, (_, j) => j); cs(S, id, 0, a0 - a1, FJ.fill[0]); cs(S, id, a0 - a1, a0, FJ.fill[1]); }, hi: ids(a0 - a1, a0) });
      out.push({ html: true, say: FJ.say(J, 2), run: S => { const r = base(S); r.sh = Array.from({ length: J.total }, (_, j) => j); cs(S, id, 0, J.total, FJ.fill[0]); S.rev['r' + id] = true; }, hi: ids(0, J.total) });
      return out;
    },
    joinFirst: true,
    fromFJ: J => ({ den: J.d }),
    // Show steps (Tim, 4 Dec): one strip a step, its parts lit (the shaded parts, or the parts up to the line), its fraction
    // and what we know so far (the equal fractions, the comparison); the tray one piece (or run) a step with the running sum
    steps(ctx) {
      const s = ctx.s, out = [], al = this.eqRows(s), shd = s.rows.filter(r => r.d > 1 && shN(r) && !al.includes(r)), sm = sumOf(s);
      const on = r => `.fs-p.on[data-part^="${r.id}:"]`, upTo = (r, n) => Array.from({ length: n }, (_, i) => `[data-part="${r.id}:${i}"]`);
      // compare (M18): shade each fraction on its own strip, one strip a step, then point to the longer shaded part (green)
      const J = TK.FJ && !s.cmp ? TK.FJ.parse() : null, js = J && this.joinSteps(ctx, J); if (js) return js;
      const cm = (s.cmp || []).map(c => Object.assign({ r: s.rows.find(x => x.id === c.id) }, c)).filter(c => c.r);
      if (cm.length >= 2 && s.line == null) {
        const nm = c => `${c.n}/${c.d}`, val = cm.map(c => c.n / c.d), mx = Math.max(...val), mn = Math.min(...val);
        const show = (S, k) => cm.forEach((c, i) => { const r = S.rows.find(x => x.id === c.id); if (r) { r.sh = i <= k ? Array.from({ length: c.n }, (_, j) => j) : []; S.rev['r' + c.id] = i <= k; } });
        cm.forEach((c, i) => out.push({ say: `Strip ${i + 1}: ${c.d} equal parts. Shade ${c.n} of them: ${nm(c)}.`, run: S => show(S, i), hi: upTo(c.r, c.n) }));
        const top = cm.filter((c, i) => Math.abs(val[i] - mx) < EPS), two = cm.length === 2;
        const say = Math.abs(mx - mn) < EPS ? `The shaded parts are the same length, so ${cm.map(nm).join(' = ')}.`
          : top.length === 1 ? `The ${nm(top[0])} strip has the ${two ? 'longer' : 'longest'} shaded part, so ${nm(top[0])} is ${two ? 'greater' : 'the greatest'}.`
          : `The longest shaded parts: ${top.map(nm).join(' and ')}.`;
        out.push({ say, run: S => { show(S, cm.length - 1); top.forEach(c => { for (let j = 0; j < c.n; j++) S.col['p' + c.id + '_' + j] = '#66BB6A'; }); }, hi: top.map(c => upTo(c.r, c.n)).flat() });
        return out;
      }
      shd.slice(0, 6).forEach(r => out.push({ say: `The strip of ${P1.partWord(r.d, 2)}: ${shN(r)} parts are shaded. That is ${shN(r)}/${r.d}.`, run: S => { S.rev['r' + r.id] = true; }, hi: on(r) }));
      const at = r => `${Math.round(s.line * r.d)}/${r.d}`;
      const sh0 = al.find(r => Math.abs(shN(r) / r.d - s.line) < EPS), order = sh0 ? [sh0, ...al.filter(r => r !== sh0)] : al.slice();
      order.slice(0, 6).forEach((r, i) => { const n = Math.round(s.line * r.d), so = order.slice(0, i + 1).map(at);
        out.push({ say: i === 0 ? (sh0 === r ? `The strip of ${P1.partWord(r.d, 2)}: ${n} parts are shaded, ${at(r)}. The line stands at the end of them.` : `The strip of ${P1.partWord(r.d, 2)}: ${n} parts reach the line. That is ${at(r)}.`)
          : `The strip of ${P1.partWord(r.d, 2)}: ${n} parts reach the line, ${at(r)}. So ${so.join(' = ')}.`, run: S => { S.rev['e' + r.id] = true; }, hi: upTo(r, n) }); });
      if (s.line == null && shd.length >= 2) {
        const [a, b] = shd, va = shN(a) / a.d, vb = shN(b) / b.d, [x, y] = va >= vb ? [a, b] : [b, a];
        out.push({ say: Math.abs(va - vb) < EPS ? `The shading is the same length: ${shN(a)}/${a.d} = ${shN(b)}/${b.d}.` : `The longer shading is more: ${shN(x)}/${x.d} is more than ${shN(y)}/${y.d}.`, run: () => { }, hi: [on(a), on(b)] });
      }
      // an add problem loaded from its fractions (s.add): one step per fraction in the common size (2/3 = 8/12), then the
      // sum, past 1 whole as a mixed number (17/12 = 1 5/12), the sum's box lit
      if (sm && s.add && sm.runs.length >= 2) {
        const L = sm.d, mix = (n, d) => n >= d && n % d ? `${n}/${d} = ${Math.floor(n / d)} ${n % d}/${d}` : n % d ? `${n}/${d}` : `${n}/${d} = ${n / d}`;
        let k = 0; const parts = sm.runs.map(r => { const ids = s.tray.slice(k, k += r.n).map(p => `[data-tp="${p.id}"] rect`); return { r, ids, m: r.n * L / r.d }; });
        parts.forEach(({ r, ids, m }) => out.push({ say: r.d === L ? `${r.n}/${r.d} in the tray.` : `${r.n}/${r.d} is the same as ${m}/${L}.`, run: () => { }, hi: ids }));
        out.push({ say: `${parts.map(x => x.m + '/' + L).join(' + ')} = ${mix(sm.n, L)}.`, run: S => { S.rev.sum = true; }, hi: parts.flatMap(x => x.ids) });
        return out;
      }
      if (sm) {
        const L = sm.d, rs = sm.runs.length <= 4 && s.tray.length <= 6 ? s.tray.map(p => ({ n: 1, d: p.d, ids: [p.id] })) : (() => { let k = 0; return sm.runs.map(r => ({ n: r.n, d: r.d, ids: s.tray.slice(k, k += r.n).map(p => p.id) })); })();
        let tot = 0;
        rs.forEach((r, i) => { const was = tot; tot += r.n * L / r.d; const last = i === rs.length - 1;
          out.push({ say: `${r.n}/${r.d}. ` + (i ? `${was}/${L} + ${r.n * L / r.d}/${L} = ${tot}/${L}` : `So far: ${r.n}/${r.d}`) + (last ? `. The pieces end to end make ${sm.n}/${sm.d}.` : '.'), run: last ? S => { S.rev.sum = true; } : () => { },
            hi: r.ids.map(id => `[data-tp="${id}"] rect`) }); });
      }
      return out.length > 10 ? out.slice(0, 9).concat(out.slice(-1)) : out;
    },
    summary: ctx => { const s = ctx.s; return { W: s.W, rows: s.rows.map(r => [r.d, shN(r)]), line: s.line, aligned: s.line != null ? aligned(s, s.line).map(r => r.d) : [], tray: s.tray.map(p => p.d), lab: s.lab, coloured: Object.keys(s.col).length, ink: s.ink.length, shape: shapeOf(ctx), drawn: drawnShape(ctx), view: viewOf(ctx) }; },
    fluid: 'both',                 // drawn again when its room changes (the label size and the parts' height follow the room)
    draw(ctx) {
      if (TK.FracShow && TK.FracShow.draw(ctx, { kinds: SHAPES })) return;
      const { s, v } = ctx, sel = ctx.sel || {}, al = s.line != null ? aligned(s, s.line) : [], eqR = this.eqRows(s), shp = drawnShape(ctx), vw = viewOf(ctx);
      FS.head(ctx, { kinds: SHAPES, shape: shapeOf(ctx), view: canView(s) ? vw || '' : null, hide: v.host.clientHeight < 250 });
      ctx._fsDrawn = shp;
      if (shp !== 'bar') return this.drawShape(ctx, shp, vw);
      // the parts grow taller (88 to 160) when the room is short and wide, so the wall fills its room
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, nr = s.rows.length;
      RHM.set(s, rm.w > 0 && rm.h > 0 ? clamp(Math.floor((GW * rm.h / rm.w - TOP - nr * GAP - 46) / (nr + 1)), 64, 160) : 88);
      const G = geo(s), RH = G.RH;
      // readable in a narrow panel (tool audit D15): the labels grow (up to 3x) so they show at the readable size; each still fits its part
      const kx = rm.w > 0 ? Math.min(rm.w / G.W, rm.h > 0 ? rm.h / G.H : 9) : 0;
      const F = kx > 0 ? Math.max(1, Math.min(3, (ctx.txtPx ? ctx.txtPx() : 16) / (20 * kx))) : 1;
      let g = '';
      // equal shading without a line: rows shaded from the left to the same amount
      const eqSh = {}; s.rows.filter(r => contig(r)).forEach(r => { const k = (shN(r) / r.d).toFixed(6); (eqSh[k] = eqSh[k] || []).push(r.id); });
      s.rows.forEach((r, ri) => {
        const y = G.ry[ri], pw = G.Lw / r.d, n = r.d * s.W, on = new Set(r.sh), c = colOf(r.d);
        g += `<g class="fs-row" data-row="${r.id}"><rect class="fs-grip${sel.row === r.id ? ' sel' : ''}" data-rowg="${r.id}" x="8" y="${y}" width="${X0 - 24}" height="${RH}" rx="14"/>`;
        g += r.d === 1 ? T((X0 - 16) / 2 + 4, y + RH / 2, '1 whole', W1.fitSize('1 whole', X0 - 24, Math.min(24 * F, RH * 0.6)), 't-ink')
          : F > 1.4 ? W1.fracSVG((X0 - 16) / 2, y + RH / 2, 1, r.d, Math.min(24 * F, RH * 0.42)) : W1.fracSVG(46, y + RH / 2, 1, r.d, 24) + T(118, y + RH / 2, P1.partWord(r.d, 2), W1.fitSize(P1.partWord(r.d, 2), 96, 18), 't-muted');
        for (let i = 0; i < n; i++) {
          const x = X0 + i * pw, cc = s.col['p' + r.id + '_' + i], sl = sel.parts && sel.parts.includes(r.id + ':' + i);
          g += `<rect class="fs-p${on.has(i) ? ' on' : ''}${sl ? ' sel' : ''}" data-part="${r.id}:${i}" x="${x}" y="${y}" width="${pw}" height="${RH}" style="--fs:${cc || c}"/>`;
          if (s.lab !== 'none' && pw >= 54) {
            const tc = on.has(i) ? 'fs-t on' : 'fs-t';
            if (r.d === 1) g += T(x + pw / 2, y + RH / 2, '1 whole', W1.fitSize('1 whole', pw, Math.min(26 * F, RH * 0.6)), tc);
            else if (s.lab === 'word' && pw >= P1.ordinal(r.d).length * 12) g += T(x + pw / 2, y + RH / 2, P1.ordinal(r.d), W1.fitSize(P1.ordinal(r.d), pw, 22 * F), tc);
            else if (s.lab !== 'word') g += `<g class="${on.has(i) ? 'fs-on' : ''}">` + W1.fracSVG(x + pw / 2, y + RH / 2, 1, r.d, Math.min(26 * F, RH * 0.42, F > 1 ? pw / 1.5 : pw / 2.6), tc) + '</g>';
          }
        }
        if (r.d === 1) for (let w = 0; w < s.W; w++) g += `<rect class="fs-whole" x="${X0 + w * G.Lw + 3}" y="${y - 5}" width="${G.Lw - 6}" height="${RH + 10}" rx="18"/>`;
        if (al.includes(r) && s.line > EPS) g += `<rect class="fs-eq" x="${X0 - 4}" y="${y - 4}" width="${s.line * G.Lw + 8}" height="${RH + 8}" rx="10"/>`;
        const ek = contig(r) && r.d > 1 ? (shN(r) / r.d).toFixed(6) : null;
        if (ek && eqSh[ek] && eqSh[ek].length >= 2 && s.line == null) g += `<rect class="fs-eq" x="${X0 - 4}" y="${y - 4}" width="${shN(r) * pw + 8}" height="${RH + 8}" rx="10"/>` + T(X0 + shN(r) * pw + 40, y + 16, 'equal', Math.min(18 * F, 30), 'fs-eqt');
        // beside the strip (? until tapped): where the line stands on it (a ringed strip), else its shaded amount
        const rx = X0 + SL + 16, atL = eqR.includes(r), q = (atL ? 'e' : 'r') + r.id, shw = ctx.shown(q), bn = atL ? Math.round(s.line * r.d) : shN(r);
        if (r.d > 1 && (atL || shN(r))) {
          g += `<g class="w2-q${shw ? ' on' : ''}" data-q="${q}"><rect x="${rx}" y="${y + 4}" width="${RO - 22}" height="${RH - 8}" rx="12"/>` + (shw ? qRead(vw, bn, r.d, rx + (RO - 22) / 2, y + RH / 2, RH - 8, F, RO - 22) : T(rx + (RO - 22) / 2, y + RH / 2, '?', Math.min(30 * F, RH * 0.7), '')) + '</g>';
          const other = s.rows.filter(o => o !== r && o.d > 1 && shN(o));
          if (!atL && s.line == null && !s.cmp && !s.add && other.length === 1 && shw && ctx.shown('r' + other[0].id) && shN(r) / r.d > shN(other[0]) / other[0].d + EPS) g += T(rx + (RO - 22) / 2, y - 2, 'more', Math.min(18 * F, 30), 'fs-more');
        }
        g += '</g>';
      });
      g += this.trayG(ctx, G, F, sel, vw);
      // the ruler line and its handle (parked at 0 until dragged)
      const lv = s.line == null ? 0 : s.line, lx = X0 + lv * G.Lw;
      g += `<g class="fs-ruler" data-ruler="1"><path class="fs-rl${s.line == null ? ' park' : ''}" d="M${lx} ${TOP - 22}V${G.ry[G.ry.length - 1] + RH + 8}"/>` +
        `<g class="fs-h" data-rh="1"><circle cx="${lx}" cy="${TOP - 46}" r="34"/>${T(lx, TOP - 46, '⇔', 30, '')}</g></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Fraction wall with ${s.rows.length} strips">${g}</svg>`;
      ctx.minFs = 30;                // the kit keeps the labels readable: a band asks for the height they need (tool audit D15)
      size(ctx, G.W, G.H);
    },
    // the tray (pieces end to end, a bar in every shape) and its sum's "?"
    trayG(ctx, G, F, sel, vw) {
      const s = ctx.s, RH = G.RH; let g = '';
      const ty = G.trayY, sm = sumOf(s);
      g += `<rect class="fs-tray${sel.tray ? ' hi' : ''}" data-tray="1" x="${X0}" y="${ty}" width="${G.TW * G.Lw}" height="${RH}" rx="10"/>` + (F > 1.4 ? T(X0 / 2, ty + RH / 2, 'Tray', W1.fitSize('Tray', X0 - 24, Math.min(22 * F, RH * 0.5)), 't-ink') : T(X0 / 2, ty + RH / 2 - 12, 'Tray', 22, 't-ink') + T(X0 / 2, ty + RH / 2 + 16, 'drag parts here', W1.fitSize('drag parts here', X0 - 20, 18), 't-muted'));
      let tx = X0; s.tray.forEach(p => { const w = G.Lw / p.d, cc = s.col['t' + p.id];
        g += `<g class="fs-tpg" data-tp="${p.id}"><rect class="fs-tp${sel.tp === p.id ? ' sel' : ''}" x="${tx}" y="${ty + 6}" width="${w}" height="${RH - 12}" style="--fs:${cc || colOf(p.d)}"/>` + (w >= 54 && s.lab !== 'none' ? W1.fracSVG(tx + w / 2, ty + RH / 2, 1, p.d, Math.min(24 * F, RH * 0.42, F > 1 ? w / 1.5 : w / 2.6), 'fs-t on') : '') + '</g>'; tx += w; });
      for (let w = 0; w < G.TW; w++) if (trayLen(s) >= w + 1 - EPS) g += `<rect class="fs-whole" x="${X0 + w * G.Lw + 3}" y="${ty - 2}" width="${G.Lw - 6}" height="${RH + 4}" rx="16"/>`;
      if (sm) { const shw = ctx.shown('sum'), rx = X0 + SL + 16; g += `<g class="w2-q${shw ? ' on' : ''}" data-q="sum"><rect x="${rx}" y="${ty + 4}" width="${RO - 22}" height="${RH - 8}" rx="12"/>` + (shw ? qRead(vw, sm.n, sm.d, rx + (RO - 22) / 2, ty + RH / 2, RH - 8, F, RO - 22) : T(rx + (RO - 22) / 2, ty + RH / 2, '?', Math.min(30 * F, RH * 0.7), '')) + '</g>'; }
      return g;
    },
    // the strips as shapes (geoS): the name over each strip, one shape per whole, the line as a red ray, the "?" under it
    drawShape(ctx, shp, vw) {
      const { s, v } = ctx, sel = ctx.sel || {}, al = s.line != null ? aligned(s, s.line) : [], eqR = this.eqRows(s), rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      const G = geoS(s, shp, rm), cs = G.cs; SGM.set(s, G);
      const kx = rm.w > 0 ? Math.min(rm.w / G.W, rm.h > 0 ? rm.h / G.H : 9) : 0, F = kx > 0 ? Math.max(1, Math.min(2.4, (ctx.txtPx ? ctx.txtPx() : 16) / (20 * kx))) : 1;
      const eqSh = {}; s.rows.filter(r => contig(r)).forEach(r => { const k = (shN(r) / r.d).toFixed(6); (eqSh[k] = eqSh[k] || []).push(r.id); });
      let g = '';
      s.rows.forEach((r, ri) => {
        const c = G.cell(ri), on = new Set(r.sh), col = colOf(r.d), lc = c.x + c.w / 2;
        const lh = G.LAB - 6, ly = c.y + lh / 2;
        g += `<g class="fs-row" data-row="${r.id}"><rect class="fs-grip${sel.row === r.id ? ' sel' : ''}" data-rowg="${r.id}" x="${lc - 110}" y="${c.y}" width="220" height="${lh}" rx="14"/>`;
        g += r.d === 1 ? T(lc, ly, '1 whole', Math.min(26 * F, 36), 't-ink') : W1.fracSVG(lc - 56, ly, 1, r.d, Math.min(14 * F, 21)) + T(lc + 22, ly, P1.partWord(r.d, 2), W1.fitSize(P1.partWord(r.d, 2), 130, Math.min(22 * F, 30)), 't-ink');
        for (let w = 0; w < s.W; w++) {
          const P = G.partsOf(ri, w);
          P.parts.forEach((p, j) => {
            const i = w * r.d + j, cc = s.col['p' + r.id + '_' + i], sl = sel.parts && sel.parts.includes(r.id + ':' + i), ar = Math.sqrt(FS.area(p.poly));
            g += `<path class="fs-p${on.has(i) ? ' on' : ''}${sl ? ' sel' : ''}" data-part="${r.id}:${i}" d="${p.path}" stroke-linejoin="round" style="--fs:${cc || col}"/>`;
            if (s.lab !== 'none' && ar >= 44) {
              const tc = on.has(i) ? 'fs-t on' : 'fs-t';
              if (r.d === 1) { if (!(s.line > EPS)) g += T(p.c[0], p.c[1], '1 whole', Math.min(24 * F, cs * 0.16), tc); }
              else if (s.lab === 'word') { if (ar >= P1.ordinal(r.d).length * 11) g += T(p.c[0], p.c[1], P1.ordinal(r.d), W1.fitSize(P1.ordinal(r.d), ar * 0.9, 18 * F), tc); }
              else g += `<g class="${on.has(i) ? 'fs-on' : ''}">` + W1.fracSVG(p.c[0], p.c[1], 1, r.d, Math.min(20 * F, ar * 0.26), tc) + '</g>';
            }
          });
          g += `<path class="fs-whole" d="${P.edge}" stroke-linejoin="round" style="stroke:var(--w1-edge, #1f2a37);stroke-width:3.5"/>`;
        }
        // the line: a red ray in the whole it stands in (the strips it lands on a part end of are ringed)
        if (s.line != null && s.line > EPS) { const k = clamp(Math.ceil(s.line - EPS) - 1, 0, s.W - 1), t = s.line - k, P = G.partsOf(ri, k), [[x1, y1], [x2, y2]] = FS.ray(P, t >= 1 - EPS ? 0 : t);
          g += `<path class="fs-rl" d="M${x1.toFixed(1)} ${y1.toFixed(1)}L${x2.toFixed(1)} ${y2.toFixed(1)}" stroke-linecap="round" style="stroke-width:6"/>`; }
        const ek = contig(r) && r.d > 1 ? (shN(r) / r.d).toFixed(6) : null, ring = (al.includes(r) && s.line > EPS) || (ek && eqSh[ek] && eqSh[ek].length >= 2 && s.line == null);
        if (ring) g += `<rect class="fs-eq" x="${c.x - 10}" y="${c.y + G.LAB - 10}" width="${c.w + 20}" height="${cs + 20}" rx="18"/>`;
        // under the strip (? until tapped): where the line stands on it, else its shaded amount
        const atL = eqR.includes(r), q = (atL ? 'e' : 'r') + r.id, shw = ctx.shown(q), bn = atL ? Math.round(s.line * r.d) : shN(r), qy = c.y + G.LAB + cs + 12, qh = G.QH - 16;
        if (r.d > 1 && (atL || shN(r))) g += `<g class="w2-q${shw ? ' on' : ''}" data-q="${q}"><rect x="${lc - 110}" y="${qy}" width="220" height="${qh}" rx="12"/>` + (shw ? qRead(vw, bn, r.d, lc, qy + qh / 2, qh, Math.min(F, 1.6), 220) : T(lc, qy + qh / 2, '?', Math.min(30 * F, qh * 0.7), '')) + '</g>';
        else if (ek && eqSh[ek] && eqSh[ek].length >= 2 && s.line == null) g += T(lc, qy + qh / 2, 'equal', Math.min(18 * F, 30), 'fs-eqt');
        g += '</g>';
      });
      if (s.tray.length) g += this.trayG(ctx, G, F, sel, vw);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Fraction wall as ${shp}s, ${s.rows.length} strips">${g}</svg>`;
      ctx.minFs = 0; size(ctx, G.W, G.H);   // the shapes' layout already fits its room (its labels grow with F)
    },
    parts: '[data-part], [data-rowg], [data-tp], [data-rh]',
    partLabel(ctx, el) {
      const s = ctx.s;
      if (el.dataset.part) { const [id, i] = el.dataset.part.split(':').map(Number), r = s.rows.find(x => x.id === id); return r ? `1 ${P1.ordinal(r.d)}, part ${i + 1}` : 'Part'; }
      if (el.dataset.rowg) { const r = s.rows.find(x => x.id === +el.dataset.rowg); return r ? `Strip of ${P1.partWord(r.d, 2)}` : 'Strip'; }
      if (el.dataset.tp) return 'Piece in the tray';
      return 'Ruler line handle';
    },
    part(ctx, el) {
      const p = el.closest && el.closest('.wyt [data-part]'); if (p) { const [id, i] = p.dataset.part.split(':'); return 'p' + id + '_' + i; }
      const t = el.closest && el.closest('.wyt [data-tp]'); return t ? 't' + t.dataset.tp : null;
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // moves
    shade(s, r, idx, on) { const set = new Set(r.sh); idx.forEach(i => on ? set.add(i) : set.delete(i)); r.sh = [...set].sort((a, b) => a - b); },
    split(ctx, r) { const s = ctx.s; if (r.d * 2 > 100) { ctx.toast('Up to 100 parts in a strip'); return false; } r.sh = r.sh.flatMap(i => [2 * i, 2 * i + 1]); r.d *= 2; Object.keys(s.col).forEach(k => { if (k.startsWith('p' + r.id + '_')) delete s.col[k]; }); },
    joinWhy: r => r.d % 2 ? 'Join pairs needs an even number of parts' : r.sh.some(i => !r.sh.includes(i ^ 1)) ? 'The shading does not fit bigger parts' : '',
    join(ctx, r) { const s = ctx.s, w = this.joinWhy(r); if (w) { ctx.toast(w); return false; } r.sh = r.sh.filter(i => i % 2 === 0).map(i => i / 2); r.d /= 2; Object.keys(s.col).forEach(k => { if (k.startsWith('p' + r.id + '_')) delete s.col[k]; }); },
    toTray(ctx, d, k = 1) { const s = ctx.s; if (s.tray.length + k > 60 || trayLen(s) + k / d > 12 + EPS) { ctx.toast('The tray is full'); return false; } for (let i = 0; i < k; i++) s.tray.push({ id: s.tid++, d }); s.rev.sum = s.rev.sum || false; },
    fixW(s) { s.W = clamp(Math.max(s.W, wholesNeeded(s)), 1, 12); },
    // a tap acts at once (no pop-up): a part is shaded or cleared (its strip is picked), a strip's name picks it, a "?"
    // shows or hides, the red handle moves the line to the next part end, a piece in the tray comes out
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, at = sel => el.closest && el.closest(sel);
      const q = at('[data-q]'); if (q) { const k = q.dataset.q, on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      if (at('[data-rh]')) { const nx = endList(s).find(x => x > (s.line || 0) + EPS); return ctx.act(() => { s.line = nx == null ? null : nx; }); }
      const p = at('[data-part]');
      if (p) { const [id, i] = p.dataset.part.split(':').map(Number), r = s.rows.find(x => x.id === id); if (!r) return; ctx.sel = { row: id }; return ctx.act(() => this.shade(s, r, [i], !r.sh.includes(i))); }
      const rg = at('[data-rowg]');
      if (rg) { const id = +rg.dataset.rowg; ctx.sel = ctx.sel && ctx.sel.row === id ? null : { row: id }; return ctx.draw(); }
      const tp = at('[data-tp]');
      if (tp) { const id = +tp.dataset.tp; return ctx.act(() => { s.tray = s.tray.filter(x => x.id !== id); delete s.col['t' + id]; }); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    rowAtY(s, G, y) { let k = -1; G.ry.forEach((ry, i) => { if (y >= ry - GAP / 2 && y < ry + G.RH + GAP / 2) k = i; }); return k; },
    inTray: (s, G, p) => p[1] >= G.trayY - 30 && p[1] <= G.trayY + G.RH + 30 && p[0] >= X0 - 40,
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => {
          // shapes: no handle, no strip moves, no parts into the tray (they need the wall's straight line); a press that moves draws a ring
          if (ctx._fsDrawn && ctx._fsDrawn !== 'bar') { const tp = el.closest && el.closest('[data-tp]'); return tp ? { t: 'tp', id: +tp.dataset.tp } : null; }
          if (el.closest && el.closest('[data-rh]')) return { t: 'ruler' };
          const p = el.closest && el.closest('[data-part]'); if (p) { const [id, i] = p.dataset.part.split(':').map(Number); return { t: 'part', id, i }; }
          const r = el.closest && el.closest('[data-rowg]'); if (r) return { t: 'row', id: +r.dataset.rowg };
          const tp = el.closest && el.closest('[data-tp]'); return tp ? { t: 'tp', id: +tp.dataset.tp } : null;
        },
        lift: (ref, on) => { if (ref.t === 'row') { const el = v.box.querySelector(`[data-rowg="${ref.id}"]`); if (el) el.classList.toggle('sel', on); } },
        over: (ref, p) => {
          const s = ctx.s, G = ctx._fsDrawn && ctx._fsDrawn !== 'bar' ? SGM.get(s) || geo(s) : geo(s);
          if (ref.t === 'ruler') { const val = snap(s, clamp((p[0] - X0) / G.Lw, 0, s.W)); ref.v = val; const lx = X0 + val * G.Lw, g = v.box.querySelector('.fs-ruler'); if (g) { g.querySelector('.fs-rl').setAttribute('d', `M${lx} ${TOP - 22}V${G.ry[G.ry.length - 1] + G.RH + 8}`); g.querySelector('circle').setAttribute('cx', lx); g.querySelector('text').setAttribute('x', lx); } return null; }
          if (ref.t === 'part') return this.inTray(s, G, p) ? { text: 'Put it in the tray', go: true } : null;
          if (ref.t === 'row') { const k = this.rowAtY(s, G, p[1]); return k >= 0 && s.rows[k].id !== ref.id ? { text: 'Move the strip here', go: true } : null; }
          if (ref.t === 'tp') return this.inTray(s, G, p) ? null : { text: 'Take it out', go: true };
        },
        drop: (ref, p) => {
          const s = ctx.s, G = ctx._fsDrawn && ctx._fsDrawn !== 'bar' ? SGM.get(s) || geo(s) : geo(s);
          if (ref.t === 'ruler') return ctx.act(() => { s.line = ref.v != null ? ref.v : snap(s, clamp((p[0] - X0) / G.Lw, 0, s.W)); if (s.line < EPS) s.line = null; });
          if (ref.t === 'part') { const r = s.rows.find(x => x.id === ref.id); if (r && this.inTray(s, G, p)) return ctx.act(() => this.toTray(ctx, r.d)); return ctx.draw(); }
          if (ref.t === 'row') { const k = this.rowAtY(s, G, p[1]), i = s.rows.findIndex(x => x.id === ref.id); if (k < 0 || k === i) return ctx.draw(); return ctx.act(() => { const [r] = s.rows.splice(i, 1); s.rows.splice(k, 0, r); }); }
          if (ref.t === 'tp') { if (this.inTray(s, G, p)) return ctx.draw(); return ctx.act(() => { s.tray = s.tray.filter(x => x.id !== ref.id); delete s.col['t' + ref.id]; }); }
        },
        // a ring round parts shades them (all of them shaded already: clears them), the one thing a ring does
        ring: ids => {
          const s = ctx.s, items = ids.map(k => k.split(':').map(Number)).map(([id, i]) => ({ r: s.rows.find(x => x.id === id), i })).filter(x => x.r);
          if (!items.length) return ctx.draw();
          const on = !items.every(x => x.r.sh.includes(x.i));
          ctx.act(() => { [...new Set(items.map(x => x.r))].forEach(r => this.shade(s, r, items.filter(x => x.r === r).map(x => x.i), on)); });
          ctx.toast(`${W2.plural(items.length, 'part')} ${on ? 'shaded' : 'cleared'}`);
        },
        inside: rr => { const s = ctx.s, G = geo(s), out = [], SG = ctx._fsDrawn && ctx._fsDrawn !== 'bar' ? SGM.get(s) : null;
          if (SG) { s.rows.forEach((r, ri) => { for (let w = 0; w < s.W; w++) SG.partsOf(ri, w).parts.forEach((p, j) => { const i = w * r.d + j, inn = W1.inRect(rr, p.c[0], p.c[1]);
            const el = v.box.querySelector(`[data-part="${r.id}:${i}"]`); if (el) el.classList.toggle('sel', inn); if (inn) out.push(r.id + ':' + i); }); }); return out; }
          s.rows.forEach((r, ri) => { const pw = G.Lw / r.d; for (let i = 0; i < r.d * s.W; i++) { const cx = X0 + (i + 0.5) * pw, cy = G.ry[ri] + G.RH / 2, inn = W1.inRect(rr, cx, cy);
            const el = v.box.querySelector(`[data-part="${r.id}:${i}"]`); if (el) el.classList.toggle('sel', inn); if (inn) out.push(r.id + ':' + i); } });
          return out; },
        good: ids => ids.length > 0,
        noRing: el => !!(el.closest && el.closest('[data-q]')),
      });
    },
    partC(ctx, ri, i) { const s = ctx.s, G = geo(s), r = s.rows[ri]; if (!r) return null;
      const SG = ctx._fsDrawn && ctx._fsDrawn !== 'bar' ? SGM.get(s) : null; if (SG) { const p = SG.partsOf(ri, Math.floor(i / r.d)).parts[i % r.d]; return p ? P2S(ctx, p.c[0], p.c[1]) : null; } const pw = G.Lw / r.d; return P2S(ctx, X0 + (i + 0.5) * pw, G.ry[ri] + G.RH / 2); },
    help: [
      { demo: 'tap', say: 'Tap a part to shade it. Tap it again to clear it.', show: ctx => ({ tap: true, pts: [def.partC(ctx, Math.min(1, ctx.s.rows.length - 1), 0)] }) },
      { demo: 'jump', say: 'Drag the red handle across the wall. The strips that end at the line are ringed: those fractions are equal.', show: ctx => { const s = ctx.s, G = geo(s), a = P2S(ctx, X0 + (s.line || 0) * G.Lw, TOP - 46); return { pts: [a, P2S(ctx, X0 + G.Lw * 0.5 * s.W, TOP - 46)] }; } },
      { demo: 'step', say: 'Or use Line − and + to move the line from part end to part end.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="line"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Drag a part down into the tray. Pieces snap end to end, so you can add them and see past 1 whole.', show: ctx => { const s = ctx.s, G = geo(s); return { pts: [def.partC(ctx, Math.min(1, s.rows.length - 1), 0), P2S(ctx, X0 + 40, G.trayY + G.RH / 2)] }; } },
      { demo: 'circle', say: 'Draw a ring around parts to shade them all at once.', show: ctx => { const s = ctx.s, G = geo(s), ri = Math.min(1, s.rows.length - 1); return { pts: ellipse(ctx, X0 + G.Lw * 0.3, G.ry[ri] + G.RH / 2, G.Lw * 0.3, G.RH * 0.7) }; } },
      { demo: 'tap', say: 'Tap the name of a strip (at the left) to pick it: Parts − and + and Cut in 2 show under the picture. Drag the name to move the strip.', show: ctx => { const G = geo(ctx.s); return { tap: true, pts: [P2S(ctx, X0 / 2, G.ry[0] + G.RH / 2)] }; } },
      { demo: 'field', say: 'Tap a ? beside a strip to show its shaded fraction, or where the line stands on it.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q]') || def.partC(ctx, 0, 0)] }) },
    ],
    tips: ['Name the whole first: "This strip is 1 whole. How many fourths make 1 whole?"',
      '"Which is bigger, 1 third or 1 fourth?" Put one of each in the tray: more parts means smaller parts.',
      'Shade 3 fourths, then move the line to the end of the shading: "Which other strips end here?"',
      'Pick a strip and Cut in 2: the shading stays the same size, so 3/4 = 6/8.',
      'Adding: drag 3 eighths and 2 eighths into the tray. "The pieces are still eighths: the bottom number stays 8."',
      'The gear has Labels (fractions, words or none), Join pairs, Clear all the shading and Empty the tray.'],
    coach: [
      { at: ctx => { const p = def.partC(ctx, Math.min(1, ctx.s.rows.length - 1), 0); return p ? { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 } : null; }, say: 'Tap a part to shade it.', side: 'below' },
      { at: ctx => { const s = ctx.s, G = geo(s); return R2S(ctx, X0 + (s.line || 0) * G.Lw - 40, TOP - 86, 80, 80); }, say: 'Drag the red handle to find equal fractions.', side: 'below' },
      HELPBTN],
    geo, frac, aligned, sumOf,
  };
  // the wall grows to fit the shading, the line and the tray (Start again shrinks it back)
  const draw0 = def.draw; def.draw = function (ctx) { this.fixW(ctx.s); return draw0.call(this, ctx); };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    fractionstrips: ['🟦 Fraction wall', c => TK.open('fractionstrips', c)],
  });
})();
