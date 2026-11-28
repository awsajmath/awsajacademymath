/* Kit tool: numberline (Number line). Key and setup keys as before (player.js numberLine):
     from, to, step (a number, or "1/4" = fraction ticks as den 4), den (each whole in den parts: fraction labels, stacked),
     decimals (fixed places), open (no ticks: only the jumps' ends, the marks and the labels asked for),
     labels ("all" | "ends" | "none" | [values]), marks ([values] or [{at, show: "?", label, answer}]) and mark (one mark),
     jumps ([[from, to, "label", answer?]]; label "?" = the size is the question; shown one at a time), answer, answers,
     label (the window title), and hide ([values] shown as "?" to work out; new, optional).
   Gestures: drag from one number to another = a jump (a ghost arc while dragging); tap the faint next jump (or above the
   line) = show it; tap a "?" = show it; tap a number or a jump = its bubble. Parity: every gesture is a bubble action.
   Header: Start · Jumps · = Land on (jumps), or the "?" marks; the line range (from, to, by / parts) and the numbers shown. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, num, int, parseNum, NS, P2S, R2S, elC, HELPBTN, svgPt, pt, size, grade } = TK.util;
  const W0 = 1100;      // the default drawing width; a line in a box is laid out for that box (readable numbers, tool_read)
  // a quadratic arc that stops `cut` units before its end (de Casteljau), so the arrowhead (tip at the true end) covers the join
  const arcTo = (x0, y0, cx, cy, x2, y2, cut) => {
    const t = Math.max(0.5, 1 - cut / (2 * Math.hypot(x2 - cx, y2 - cy) || 1)), q = (a, b) => a + (b - a) * t;
    const ax = q(x0, cx), ay = q(y0, cy), bx = q(cx, x2), by = q(cy, y2), ex = q(ax, bx), ey = q(ay, by);
    return `M${x0} ${y0} Q${ax.toFixed(2)} ${ay.toFixed(2)} ${ex.toFixed(2)} ${ey.toFixed(2)}`;
  };
  const key = v => String(Math.round(v * 1e6));
  const mod = (x, m) => ((x % m) + m) % m;
  const nice = x => { const p = Math.pow(10, Math.floor(Math.log10(x))), r = x / p; return (r <= 1 ? 1 : r <= 2 ? 2 : r <= 5 ? 5 : 10) * p; };
  const dpl = x => { const s = String(+x); if (/e-/.test(s)) return 6; const i = s.indexOf('.'); return i < 0 ? 0 : s.length - i - 1; };
  const nums = l => (Array.isArray(l) ? l : l == null ? [] : [l]).map(parseNum).filter(x => Number.isFinite(x));

  // the line's numbers as text: fixed places, or a fraction ("1 3/4") on a fraction line
  function fmtV(s, v) {
    if (s.D) { const N = Math.round(Math.abs(v) * s.D), w = Math.floor(N / s.D), r = N % s.D, sg = v < -1e-9 ? '−' : ''; return sg + (w ? (r ? `${w} ${r}/${s.D}` : String(w)) : r ? `${r}/${s.D}` : '0'); }
    const st = stepOf(s), places = s.fixed != null ? s.fixed : Math.min(6, Math.max(dpl(st), dpl(s.a)));
    if (Math.abs(v) < 1e-9) v = 0;
    return v.toLocaleString('en-US', { minimumFractionDigits: s.fixed != null ? places : 0, maximumFractionDigits: places }).replace('-', '−');
  }
  const stepOf = s => s.D ? 1 / s.D : s.step;
  const diffTxt = (s, d) => (d >= 0 ? '+' : '−') + fmtV(s, Math.abs(d)).replace('−', '');
  const ansTxt = (s, j) => j.t === '?' ? (j.ans != null ? String(j.ans) : diffTxt(s, j.b - j.a)) : (j.t || diffTxt(s, j.b - j.a));

  function geom(s, W = W0) {
    const a = s.a, z = s.z, st = stepOf(s), frac = !!s.D, open = !!s.open;
    const n = clamp(Math.round((z - a) / st), 1, 400);
    const N0 = frac ? Math.round(a * s.D) : 0, aligned = !frac && Math.abs(a / st - Math.round(a / st)) < 1e-6;
    const gIdx = i => frac ? N0 + i : aligned ? Math.round(a / st) + i : i;
    const val = i => frac ? (N0 + i) / s.D : a + i * st;
    const fs = open ? 30 : n <= 10 ? 34 : n <= 16 ? 30 : n <= 24 ? 26 : n <= 40 ? 22 : 20;
    const f2 = Math.round(fs * 0.78), LH = frac ? 2 * f2 + 14 : fs + 10;
    const inR = v => v >= a - 1e-9 && v <= z + 1e-9;
    const labW = v => { if (!frac) return fmtV(s, v).length * fs * 0.58; const N = Math.round(v * s.D), A = Math.abs(N), w = Math.floor(A / s.D), r = A % s.D;
      if (!r) return String(w).length * fs * 0.7; return (w ? String(w).length * fs * 0.6 + 5 : 0) + Math.max(String(r).length, String(s.D).length) * f2 * 0.62 + 10; };
    let pts;
    if (open) {
      const m = new Map(), add = v => { if (inR(v)) m.set(key(v), v); };
      s.jumps.forEach(j => { add(j.a); add(j.b); }); s.marks.forEach(k => add(k.v)); (s.setVals || []).forEach(add);
      if (s.marker != null) add(s.marker);
      if (s.lmode === 'ends' || !m.size) { add(a); add(z); }
      pts = [...m.values()].sort((p, r) => p - r).map((v, i) => ({ i, v }));
    } else { pts = []; for (let i = 0; i <= n; i++) pts.push({ i, v: val(i) }); }
    pts.forEach(p => { p.w = labW(p.v); p.key = key(p.v); });
    const lw = Math.max(20, ...pts.map(p => p.w));
    const PX = clamp(lw / 2 + 14, 44, 100), X = v => PX + (v - a) / (z - a) * (W - 2 * PX), u = (W - 2 * PX) / n;
    pts.forEach(p => { p.x = X(p.v); });
    let thin = () => true;
    if (!open) {
      const cand = frac ? [...Array(s.D).keys()].map(x => x + 1).filter(x => s.D % x === 0).concat([2, 5, 10, 20, 50].map(x => x * s.D)) : [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];
      const k = cand.find(x => x * u >= lw + 12) || cand[cand.length - 1];
      const on = p => mod(gIdx(p.i), k) === 0, gap = Math.ceil((lw + 12) / u);
      let firstOn = -1, lastOn = -1; pts.forEach(p => { if (on(p)) { if (firstOn < 0) firstOn = p.i; lastOn = p.i; } });
      thin = p => on(p) || (p.i === 0 && (firstOn < 0 || firstOn >= gap)) || (p.i === n && (lastOn < 0 || n - lastOn >= gap));
    }
    const arcs = s.jumps.map((j, idx) => ({ j, idx, xa: X(j.a), xb: X(j.b) })).filter(r => inR(r.j.a) && inR(r.j.b));
    arcs.forEach(r => { r.h = clamp(Math.abs(r.xb - r.xa) * 0.5, 36, 130); });
    const jfs = Math.max(30, fs), top = arcs.length ? Math.max(...arcs.map(r => r.h)) + jfs + 34 : s.marks.some(m => m.t != null && m.t !== '') ? 52 : 40;
    const lineY = top + 24, y0 = lineY + 30, H = y0 + LH + 26;
    return { n, pts, X, u, lineY, y0, H, LH, fs, f2, gIdx, thin, arcs, jfs, inR, frac, open, PX, W };
  }
  // a number's label: plain, or stacked fraction (whole number bigger), in a text class
  function label(s, G, v, x, y, cls = 't-ink') {
    if (!G.frac) return `<text x="${x}" y="${y + G.fs * 0.9}" font-size="${G.fs}" text-anchor="middle" class="${cls}">${esc(fmtV(s, v))}</text>`;
    const D = s.D, N = Math.round(v * D), sg = N < 0 ? '−' : '', A = Math.abs(N), w = Math.floor(A / D), r = A % D, fs = G.fs, f2 = G.f2, LH = G.LH;
    if (!r) { const F = Math.round(fs * 1.15); return `<text x="${x}" y="${y + LH / 2 + F * 0.35}" font-size="${F}" font-weight="700" text-anchor="middle" class="${cls}">${sg + w}</text>`; }
    const wt = w ? sg + w : sg, ww = wt ? wt.length * fs * 0.6 + 5 : 0, fw = Math.max(String(r).length, String(D).length) * f2 * 0.62 + 10, x0 = x - (ww + fw) / 2, fx = x0 + ww + fw / 2;
    return (wt ? `<text x="${x0}" y="${y + LH / 2 + fs * 0.35}" font-size="${fs}" font-weight="700" class="${cls}">${wt}</text>` : '') +
      `<text x="${fx}" y="${y + f2 * 0.95}" font-size="${f2}" text-anchor="middle" class="${cls}">${r}</text>` +
      `<line x1="${fx - fw / 2 + 3}" y1="${y + f2 + 4}" x2="${fx + fw / 2 - 3}" y2="${y + f2 + 4}" stroke-width="2.5" class="nl-tick"/>` +
      `<text x="${fx}" y="${y + 2 * f2 + 7}" font-size="${f2}" text-anchor="middle" class="${cls}">${D}</text>`;
  }
  // an answer drawn in a box: a fraction answer stacked
  function ansSVG(cx, cy, h, ans) {
    const m = String(ans).trim().match(/^([+−-]?)\s*(?:(\d+)\s+)?(\d+)\/(\d+)$/);
    if (!m) return `<text x="${cx}" y="${cy + 1}" font-size="30" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="atxt">${esc(ans)}</text>`;
    const pre = m[1] + (m[2] || ''), F = Math.min(20, (h - 8) / 2.3), fw = Math.max(m[3].length, m[4].length) * F * 0.62 + 8, pw = pre ? pre.length * 17 + 4 : 0, x0 = cx - (pw + fw) / 2, fx = x0 + pw + fw / 2;
    return (pre ? `<text x="${x0}" y="${cy + 10}" font-size="28" font-weight="700" class="atxt">${esc(pre)}</text>` : '') +
      `<text x="${fx}" y="${cy - 4}" font-size="${F}" font-weight="700" text-anchor="middle" class="atxt">${m[3]}</text><line x1="${fx - fw / 2 + 2}" y1="${cy}" x2="${fx + fw / 2 - 2}" y2="${cy}" stroke="var(--good)" stroke-width="2.5"/>` +
      `<text x="${fx}" y="${cy + F + 1}" font-size="${F}" font-weight="700" text-anchor="middle" class="atxt">${m[4]}</text>`;
  }
  const land = s => s.shown ? s.jumps[s.shown - 1].b : s.marker != null ? s.marker : s.jumps.length ? s.jumps[0].a : s.a;
  const isHid = (ctx, k) => ctx.s.hide[k] && !ctx.shown('v' + k);
  function dropJ(s, from) {
    Object.keys(s.col).forEach(k => { if (k[0] === 'j' && +k.slice(1) >= from) delete s.col[k]; });
    Object.keys(s.jhide).forEach(k => { if (+k >= from) delete s.jhide[k]; });
    Object.keys(s.rev).forEach(k => { if (k[0] === 'j' && +k.slice(1) >= from) delete s.rev[k]; });
  }
  function addJump(s, a, b) { dropJ(s, s.shown); s.jumps = s.jumps.slice(0, s.shown); s.jumps.push({ a, b, t: '', user: true }); s.shown = s.jumps.length; s.marker = b; }

  const def = {
    key: 'numberline', title: 'Number line', icon: '📏', place: 'band', kit: 'Line', headH: 0, winId: 'p-nl',
    winW: (ctx, AW) => Math.min(1500, AW), fluid: 'both',
    init(raw) {
      const has = Object.keys(raw).length > 0;
      let C = has ? raw : {};
      if (C.marks == null && C.mark != null) C = Object.assign({}, C, { marks: [C.mark] });
      const sf = typeof C.step === 'string' && C.step.trim().match(/^1\s*\/\s*(\d+)$/);
      if (sf && C.den == null) C = Object.assign({}, C, { den: +sf[1] });
      const D = int(C.den, 0) >= 2 ? clamp(int(C.den, 0), 2, 60) : 0;
      const jumps = (Array.isArray(C.jumps) ? C.jumps : []).filter(j => Array.isArray(j))
        .map(j => ({ a: parseNum(j[0]), b: parseNum(j[1]), t: j[2] == null ? '' : String(j[2]), ans: j[3] == null ? null : j[3] }))
        .filter(j => Number.isFinite(j.a) && Number.isFinite(j.b));
      const marks = (Array.isArray(C.marks) ? C.marks : C.marks == null ? [] : [C.marks])
        .map(m => m && typeof m === 'object' ? { v: parseNum(m.at), q: m.show === '?', t: m.label == null ? null : String(m.label), ans: m.answer == null ? null : m.answer } : { v: parseNum(m), q: false, t: null, ans: null })
        .filter(m => Number.isFinite(m.v));
      // answers [..] go to the "?" marks in order; answer goes to the only "?" mark
      const qm = marks.filter(m => m.q);
      qm.forEach((m, i) => { if (m.ans == null && Array.isArray(C.answers) && C.answers[i] != null) m.ans = C.answers[i]; });
      if (qm.length === 1 && qm[0].ans == null && C.answer != null && !jumps.some(j => j.t === '?')) qm[0].ans = C.answer;
      const qj = jumps.filter(j => j.t === '?');
      if (qj.length === 1 && qj[0].ans == null && C.answer != null && !qm.length) qj[0].ans = C.answer;
      const setVals = Array.isArray(C.labels) ? nums(C.labels) : null;
      const vs = jumps.reduce((l, j) => l.concat([j.a, j.b]), []).concat(marks.map(m => m.v), setVals || []);
      let a = has ? num(C.from, NaN) : 0, z = has ? num(C.to, NaN) : 50;
      if (!Number.isFinite(a)) a = vs.length ? Math.min(...vs) : 0;
      if (!Number.isFinite(z)) z = vs.length ? Math.max(...vs) : a + 10;
      if (z < a) { const t = a; a = z; z = t; } if (z === a) z = a + 10;
      let step = has ? num(C.step, 1) : 5; if (!(step > 0) || sf) step = sf ? 1 / D : 1;
      if (!D && (z - a) / step > 400) step = nice((z - a) / 100);
      const fixed = C.decimals != null && Number.isFinite(parseNum(C.decimals)) ? clamp(int(C.decimals, 0), 0, 6) : null;
      const hide = {}; nums(C.hide).forEach(v => { hide[key(v)] = true; });
      return { a, z, step, D, open: !!C.open, fixed, setVals, lmode: setVals ? 'set' : ['all', 'ends', 'none'].includes(C.labels) ? C.labels : 'all',
        marks, jumps, shown: 0, marker: null, hide, flip: {}, jhide: {} };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hide = s.hide || {}; s.flip = s.flip || {}; s.jhide = s.jhide || {}; s.jumps = s.jumps || []; s.marks = s.marks || []; },
    read(ctx) {
      const s = ctx.s, out = [];
      if (s.jumps.length) {
        out.push({ k: 'S', label: 'Start', val: fmtV(s, s.jumps[0].a) },
          { k: 'J', label: s.jumps.length === 1 ? 'Jump' : 'Jumps', val: s.jumps.map(j => ansTxt(s, j)).join('  '), small: s.jumps.length > 2 },
          { k: 'L', label: 'Land on', val: fmtV(s, s.jumps[s.jumps.length - 1].b), big: true });
      }
      s.marks.forEach((m, i) => {
        if (!m.q || out.length >= 5) return;
        const v = m.ans != null ? String(m.ans) : fmtV(s, m.v);
        out.push({ k: 'm' + i, label: m.t || (s.marks.filter(x => x.q).length > 1 ? 'Mark ' + (i + 1) : 'The mark'), val: v, html: TK.util.fracText(v), big: !s.jumps.length && i === s.marks.findIndex(x => x.q) });
      });
      return out;
    },
    edit: {},
    settings: {
      a: ctx => ({ title: 'Start the line at', value: ctx.s.a, dot: true, neg: true, ok: v => def.range(ctx.s, { a: v }), bad: 'That line does not fit (up to 400 steps)' }),
      z: ctx => ({ title: 'End the line at', value: ctx.s.z, dot: true, neg: true, ok: v => def.range(ctx.s, { z: v }), bad: 'That line does not fit (up to 400 steps)' }),
      st: ctx => ({ title: 'Count by', value: ctx.s.step, dot: true, ok: v => def.range(ctx.s, { step: v }), bad: 'Use a step that makes 1 to 400 equal parts' }),
      d: ctx => ({ title: 'Each whole in how many parts? (2 to 60)', value: ctx.s.D, ok: v => Number.isInteger(v) && v >= 2 && v <= 60 ? def.range(ctx.s, { D: v }) : false }),
      lab: ctx => ({ title: 'Numbers on the line', value: ctx.s.lmode, choice: (ctx.s.setVals ? [['set', 'Some (the problem\'s)']] : []).concat([['all', 'All'], ['ends', 'Just the ends'], ['none', 'None']]),
        ok: v => { ctx.s.lmode = v; ctx.s.flip = {}; } }),
    },
    range(s, o) {
      const a = o.a != null ? o.a : s.a, z = o.z != null ? o.z : s.z, st = o.step != null ? o.step : s.step, D = o.D != null ? o.D : s.D;
      if (!(z > a)) return false;
      if (D) { if ((z - a) * D > 400) return false; } else if (!(st > 0) || (z - a) / st > 400 || (z - a) / st < 1 - 1e-9) return false;
      Object.assign(s, { a, z, step: st, D }); return true;
    },
    extras(ctx) {
      const s = ctx.s, B = (f, t, v) => `<button type="button" data-f="${f}" title="${t}" aria-label="${t}: ${esc(v)}">${esc(v)}</button>`;
      const labName = { set: 'some', all: 'all', ends: 'ends', none: 'none' }[s.lmode];
      return (s.shown < s.jumps.length ? `<button type="button" class="wy-tb" data-nextj="1" title="Show the next jump">${TK.util.icon('next')}<span>Next jump ${s.shown}/${s.jumps.length}</span></button>` : '') +
        `<span class="wy-set">Line ${B('a', 'Start the line at', fmtV(s, s.a))} to ${B('z', 'End the line at', fmtV(s, s.z))} ` +
        (s.D ? `wholes in ${B('d', 'Parts in each whole', String(s.D))} parts` : s.open ? '' : `by ${B('st', 'Count by', fmtV(s, s.step))}`) +
        ` · numbers ${B('lab', 'Numbers on the line', labName)}</span>`;
    },
    headClick(ctx, b) { if (b.dataset.nextj) ctx.act(() => { if (ctx.s.shown >= ctx.s.jumps.length) return false; ctx.s.shown++; }); },
    answer(ctx, on) { const s = ctx.s; if (on) { s.eyeShown = s.shown; s.shown = s.jumps.length; } else if (s.eyeShown != null) { s.shown = Math.min(s.eyeShown, s.jumps.length); delete s.eyeShown; } },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, step: s.D ? '1/' + s.D : s.step, jumps: s.jumps.map(j => [j.a, j.b]), shown: s.shown, marks: s.marks.length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // laid out for its room: the numbers show at the kit's readable size (ctx.txtPx: 14-18 px, times A− / A+)
      const { s, v } = ctx, G0 = geom(s), rm = ctx.room(), ref = G0.frac ? G0.f2 : G0.fs;
      const T0 = ctx.txtPx(), G1 = rm.w > 60 ? geom(s, clamp(rm.w * ref / T0, 420, 4000)) : G0;
      // bigger numbers (up to 1.5 x) when its panel is taller than the line needs
      const G = rm.w > 60 && rm.h > G1.H * T0 / ref * 1.1 ? geom(s, clamp(rm.w * ref / clamp(rm.h * ref / G1.H, T0, T0 * 1.5), 420, 4000)) : G1, X = G.X, W = G.W, sel = ctx.sel || {};
      ctx.G = G;
      let g = '';
      if (s.shown < s.jumps.length) g += `<rect data-nj="1" class="nl-next" x="0" y="0" width="${W}" height="${G.lineY - 24}" fill="transparent"/>`;
      // the line with an arrowhead at each end: each head's tip is the line's end, pointing along the line (Tim, 27 Nov)
      { const L0 = X(s.a) - 30, L1 = X(s.z) + 30, y = G.lineY;
        g += `<line class="nl-line" x1="${L0 + 3}" y1="${y}" x2="${L1 - 3}" y2="${y}"/>` +
          `<polygon class="nl-end" data-tip="${L0},${y}" data-dir="-1,0" points="${L0},${y} ${L0 + 20},${y - 11} ${L0 + 20},${y + 11}"/>` +
          `<polygon class="nl-end" data-tip="${L1},${y}" data-dir="1,0" points="${L1},${y} ${L1 - 20},${y - 11} ${L1 - 20},${y + 11}"/>`; }
      const qAt = new Set(s.marks.filter(m => m.q).map(m => key(m.v)));
      const markKeys = new Set(s.marks.filter(m => !m.q).map(m => key(m.v)));
      const firstA = s.jumps.length ? key(s.jumps[0].a) : null, ends = new Set();
      s.jumps.slice(0, s.shown).forEach(j => { ends.add(key(j.a)); ends.add(key(j.b)); });
      if (s.marker != null) ends.add(key(s.marker));
      const base = p => s.lmode === 'none' ? false : s.lmode === 'ends' ? (Math.abs(p.v - s.a) < 1e-9 || Math.abs(p.v - s.z) < 1e-9)
        : s.lmode === 'set' ? (s.setVals || []).some(x => Math.abs(x - p.v) < 1e-6)
        : G.open ? (!s.jumps.length || p.key === firstA || ends.has(p.key) || markKeys.has(p.key)) : G.thin(p);
      const hw = G.open ? 60 : Math.max(28, G.u);
      G.pts.forEach(p => {
        const gi = G.gIdx(p.i), D = s.D, n = G.n;
        const t = G.open ? 14 : D ? (mod(gi, D) === 0 ? 22 : D % 2 === 0 && mod(gi, D / 2) === 0 ? 16 : 12) : n <= 10 ? 16 : mod(gi, 10) === 0 ? 22 : mod(gi, 5) === 0 ? 16 : 12;
        const hi = (ctx.hiT != null ? ctx.hiT : sel.t) === p.key;
        g += `<g class="nl-num" data-tick="${p.key}" data-v="${p.v}"><rect class="nl-hit${hi ? ' hi' : ''}" x="${p.x - hw / 2}" y="${G.lineY - 30}" width="${hw}" height="${G.H - G.lineY + 30}" rx="10"/>` +
          `<line class="nl-tick" x1="${p.x}" y1="${G.lineY - t}" x2="${p.x}" y2="${G.lineY + t}" stroke-width="${t >= 22 ? 4 : 3}" pointer-events="none"/>`;
        if (isHid(ctx, p.key) && !qAt.has(p.key)) g += `<rect class="qbox" data-q="v${p.key}" x="${p.x - 34}" y="${G.y0 - 4}" width="68" height="${G.LH + 8}" rx="10"/><text x="${p.x}" y="${G.y0 + G.LH / 2 + 2}" font-size="32" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`;
        else if (!qAt.has(p.key) && (base(p) !== !!s.flip[p.key] || (s.hide[p.key] && ctx.shown('v' + p.key)))) g += `<g pointer-events="none" class="nl-lab">${label(s, G, p.v, p.x, G.y0)}</g>`;
        g += '</g>';
      });
      s.marks.forEach((m, mi) => {
        if (!G.inR(m.v)) return; const x = X(m.v);
        g += `<g class="nl-mk" data-mark="${mi}"><circle class="nl-mark" cx="${x}" cy="${G.lineY}" r="11"/>`;
        if (m.t != null && m.t !== '') g += `<text x="${x}" y="${G.lineY - 26}" font-size="${G.fs}" text-anchor="middle" class="nl-mt" pointer-events="none">${esc(m.t)}</text>`;
        if (m.q) {
          const k = 'm' + mi, on = ctx.shown(k), ans = m.ans != null ? String(m.ans) : null, w = Math.max(68, (ans ? ans.length * 18 : fmtV(s, m.v).length * 18) + 26), h = G.LH + 10, y = G.y0 - 6;
          g += `<g data-q="${k}" class="nl-q"><rect class="${on ? 'abox' : 'qbox'}" x="${x - w / 2}" y="${y}" width="${w}" height="${h}" rx="10"/>` +
            (on ? (ans != null ? ansSVG(x, y + h / 2, h, ans) : label(s, G, m.v, x, y + 4, 'atxt')) : `<text x="${x}" y="${y + h / 2 + 2}" font-size="34" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`) + '</g>';
        }
        g += '</g>';
      });
      G.arcs.slice().sort((p, q) => Math.abs(q.xb - q.xa) - Math.abs(p.xb - p.xa)).forEach(r => {
        const y1 = G.lineY - 4, xm = (r.xa + r.xb) / 2, cy = y1 - 2 * r.h, i = r.idx;
        if (i >= s.shown) {
          if (i === s.shown) g += `<g class="nl-next" data-nj="1"><path class="nl-arc ghost" d="M${r.xa} ${y1} Q${xm} ${cy} ${r.xb} ${y1}" opacity=".55"/>` +
            `<text x="${xm}" y="${y1 - r.h - 14}" font-size="${Math.round(G.fs * 0.95)}" text-anchor="middle" class="t-muted" font-weight="400">tap: next jump</text>` +
            `<rect x="${Math.min(r.xa, r.xb)}" y="${y1 - r.h - 40}" width="${Math.max(40, Math.abs(r.xb - r.xa))}" height="${r.h + 40}" fill="transparent"/></g>`;
          return;
        }
        let dx = r.xb - xm, dy = y1 - cy; const dl = Math.hypot(dx, dy) || 1; dx /= dl; dy /= dl;
        const bx = r.xb - dx * 16, by = y1 - dy * 16, j = r.j;
        g += `<g class="nl-jump${sel.j === i ? ' sel' : ''}" data-jump="${i}"><rect class="hit" x="${Math.min(r.xa, r.xb)}" y="${y1 - r.h - G.jfs - 26}" width="${Math.max(40, Math.abs(r.xb - r.xa))}" height="${r.h + G.jfs + 22}" rx="14"/>` +
          `<path class="nl-arc" d="${arcTo(r.xa, y1, xm, cy, r.xb, y1, 10)}"/><polygon class="nl-head" data-tip="${r.xb},${y1}" data-dir="${dx.toFixed(4)},${dy.toFixed(4)}" points="${r.xb},${y1} ${bx - dy * 8},${by + dx * 8} ${bx + dy * 8},${by - dx * 8}"/>`;
        const hid = (j.t === '?' || s.jhide[i]) && !ctx.shown('j' + i), lab = ansTxt(s, j);
        if (hid) g += `<g data-q="j${i}"><rect class="qbox" x="${xm - 40}" y="${y1 - r.h - G.jfs - 22}" width="80" height="${G.jfs + 16}" rx="10"/><text x="${xm}" y="${y1 - r.h - 14 - G.jfs / 2 + 2}" font-size="30" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text></g>`;
        else if (j.t === '?' || s.jhide[i]) { const w = Math.max(70, lab.length * 18 + 24); g += `<g data-q="j${i}"><rect class="abox" x="${xm - w / 2}" y="${y1 - r.h - G.jfs - 22}" width="${w}" height="${G.jfs + 16}" rx="10"/>${ansSVG(xm, y1 - r.h - 14 - G.jfs / 2, G.jfs + 16, lab)}</g>`; }
        else if (j.t || j.user) g += `<text x="${xm}" y="${y1 - r.h - 12}" font-size="${G.jfs}" text-anchor="middle" class="nl-jl" pointer-events="none">${esc(lab)}</text>`;
        g += '</g>';
      });
      if (ctx.preview) { const xa = X(ctx.preview.a), xb = ctx.preview.x, hh = clamp(Math.abs(xb - xa) * 0.5, 36, 130); g += `<path class="nl-arc ghost" d="M${xa} ${G.lineY - 4} Q${(xa + xb) / 2} ${G.lineY - 4 - 2 * hh} ${xb} ${G.lineY - 4}" pointer-events="none"/>`; }
      if (s.marker != null && G.inR(s.marker) && !s.shown) { const x = X(s.marker); g += `<path class="nl-marker" d="M${x} ${G.lineY - 12} l-14 -24 h28 z" pointer-events="none"/>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${G.H}" xmlns="${NS}" role="img" aria-label="Number line from ${esc(fmtV(s, s.a))} to ${esc(fmtV(s, s.z))}">${g}</svg>`;
      ctx.minFs = ref; size(ctx, W, G.H);
      // colours by stable part id: numbers v<key> (badge + tick), jumps j<i>, marks m<i>
      Object.entries(s.col).forEach(([id, c]) => {
        if (id[0] === 'j') {
          const el = v.box.querySelector(`.nl-jump[data-jump="${id.slice(1)}"]`); if (!el) return;
          el.querySelectorAll('.nl-arc').forEach(a => { a.style.stroke = c; }); el.querySelectorAll('.nl-head').forEach(a => { a.style.fill = c; });
        } else if (id[0] === 'm') {
          const el = v.box.querySelector(`.nl-mk[data-mark="${id.slice(1)}"] .nl-mark`); if (el) { el.style.fill = c; el.setAttribute('r', 14); }
        } else {
          const el = v.box.querySelector(`.nl-num[data-tick="${id.slice(1)}"]`); if (!el) return;
          const tick = el.querySelector('.nl-tick'), x = +tick.getAttribute('x1'); tick.style.stroke = c; tick.style.strokeWidth = 7;
          const r = document.createElementNS(NS, 'rect');
          Object.entries({ x: x - 40, y: G.y0 - 6, width: 80, height: G.LH + 12, rx: 12, class: 'wy-cf' }).forEach(([a, b]) => r.setAttribute(a, b));
          r.style.fill = c; r.style.fillOpacity = '.35'; r.style.stroke = c; r.style.strokeWidth = 3; el.insertBefore(r, el.children[1]);
        }
      });
    },
    parts: '.nl-num, .nl-jump, .nl-mk',
    partLabel: (ctx, el) => el.dataset.tick != null ? 'Number ' + fmtV(ctx.s, +el.dataset.v) : el.dataset.jump != null ? 'Jump ' + (+el.dataset.jump + 1) : 'Mark ' + (+el.dataset.mark + 1),
    part(ctx, el) { if (!el.closest) return null; const j = el.closest('.wyt [data-jump]'), m = el.closest('.wyt .nl-mk'), t = el.closest('.wyt [data-tick]'); return j ? 'j' + j.dataset.jump : m ? 'm' + m.dataset.mark : t ? 'v' + t.dataset.tick : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    vOf(ctx, k) { const p = (ctx.G || geom(ctx.s)).pts.find(q => q.key === k); return p ? p.v : null; },
    tickActs(ctx, k) {
      const s = ctx.s, t = this.vOf(ctx, k); if (t == null) return null; const L = land(s); ctx.sel = { t: k };
      const hid = isHid(ctx, k), G = ctx.G, p = G.pts.find(q => q.key === k);
      const shownLab = !hid && p && (s.flip[k] ? !this.baseVis(ctx, p) : this.baseVis(ctx, p));
      return { title: hid ? 'This number' : fmtV(s, t), acts: [
        { id: 'jump', ic: 'jump', label: `Jump here from ${fmtV(s, L)}`, hint: 'Or drag from one number to another', pri: true, dis: Math.abs(L - t) < 1e-9, why: 'You are already there', run: () => { addJump(s, L, t); ctx.toast(`Jump ${diffTxt(s, t - L)}`); } },
        { id: 'start', ic: 'mark', label: 'Start here', hint: 'Takes away the jumps', run: () => { dropJ(s, 0); s.jumps = []; s.shown = 0; s.marker = t; } },
        hid ? { id: 'show', ic: 'eye', label: 'Show this number', hint: 'Or tap its ?', run: () => { s.rev['v' + k] = true; } }
          : shownLab ? { id: 'hide', ic: 'eyeoff', label: 'Hide this number', hint: 'It shows a ? to work out', run: () => { s.hide[k] = true; s.rev['v' + k] = false; s.all = false; } }
            : { id: 'label', ic: 'eye', label: 'Show this number', hint: 'Writes it under the line', run: () => { s.flip[k] = !s.flip[k]; } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour this number', colour: { get: () => s.col['v' + k] || null, set: x => this.setCol(ctx, 'v' + k, x) } }] };
    },
    baseVis(ctx, p) {
      const s = ctx.s, G = ctx.G;
      if (s.lmode === 'none') return false; if (s.lmode === 'ends') return Math.abs(p.v - s.a) < 1e-9 || Math.abs(p.v - s.z) < 1e-9;
      if (s.lmode === 'set') return (s.setVals || []).some(x => Math.abs(x - p.v) < 1e-6);
      return G.open ? true : G.thin(p);
    },
    jumpActs(ctx, i) {
      const s = ctx.s; if (i >= s.shown) return null; ctx.sel = { j: i };
      const j = s.jumps[i], q = j.t === '?' || s.jhide[i], hid = q && !ctx.shown('j' + i);
      return { title: hid ? 'This jump' : `Jump ${ansTxt(s, j)}`, acts: [
        hid ? { id: 'show', ic: 'eye', label: 'Show the size', hint: 'Or tap its ?', pri: true, run: () => { s.rev['j' + i] = true; } }
          : { id: 'hide', ic: 'eyeoff', label: 'Hide the size', hint: 'It shows a ? to work out', pri: true, run: () => { s.jhide[i] = true; s.rev['j' + i] = false; s.all = false; } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour jumps to compare them', colour: { get: () => s.col['j' + i] || null, set: x => this.setCol(ctx, 'j' + i, x) } },
        { id: 'del', ic: 'close', label: 'Take this jump away', hint: 'And the jumps after it', close: true, run: () => { dropJ(s, i); s.jumps = s.jumps.slice(0, i); s.shown = Math.min(s.shown, i); s.marker = s.shown ? s.jumps[s.shown - 1].b : null; } }] };
    },
    markActs(ctx, i) {
      const s = ctx.s, m = s.marks[i]; if (!m) return null; ctx.sel = {};
      const acts = [];
      if (m.q) acts.push(ctx.shown('m' + i) ? { id: 'hide', ic: 'eyeoff', label: 'Hide the answer', hint: 'Shows the ? again', pri: true, run: () => { s.rev['m' + i] = false; s.all = false; } }
        : { id: 'show', ic: 'eye', label: 'Show the answer', hint: 'Or tap its ?', pri: true, run: () => { s.rev['m' + i] = true; } });
      acts.push({ id: 'jump', ic: 'jump', label: `Jump here from ${fmtV(s, land(s))}`, hint: 'Or drag from one number to another', dis: Math.abs(land(s) - m.v) < 1e-9, why: 'You are already there', run: () => { addJump(s, land(s), m.v); } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour this mark', colour: { get: () => s.col['m' + i] || null, set: x => this.setCol(ctx, 'm' + i, x) } });
      return { title: m.q ? 'This mark' : 'Mark ' + fmtV(s, m.v), acts };
    },
    nearest(ctx, x, tol) {
      const G = ctx.G; let best = null, bd = Infinity;
      G.pts.forEach(p => { const d = Math.abs(p.x - x); if (d < bd) { bd = d; best = p; } });
      return best && (tol == null || bd <= tol) ? best : null;
    },
    tap(ctx, el, at) {
      TK.closePops(); if (!el.closest) return;
      const jp = el.closest('[data-jump]'), mk = el.closest('.nl-mk'), tk = el.closest('[data-tick]');
      if (jp) { const i = +jp.dataset.jump; ctx.sel = { j: i }; ctx.draw(); return ctx.bubble(at, () => this.jumpActs(ctx, i)); }
      if (mk) { const i = +mk.dataset.mark; ctx.draw(); return ctx.bubble(at, () => this.markActs(ctx, i)); }
      if (tk) { const k = tk.dataset.tick; ctx.sel = { t: k }; ctx.draw(); return ctx.bubble(at, () => this.tickActs(ctx, k)); }
    },
    mount(ctx) {
      const { v } = ctx; let g = null;
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg()) return;
        const s = ctx.s, qb = e.target.closest('[data-q]'), nj = e.target.closest('[data-nj]'), tk = e.target.closest('[data-tick]'), mk = e.target.closest('.nl-mk');
        if (qb && !ctx.shown(qb.dataset.q)) { TK.closePops(); e.preventDefault(); return ctx.act(() => { s.rev[qb.dataset.q] = true; }); }
        if (nj && !tk) { TK.closePops(); e.preventDefault(); return ctx.act(() => { if (s.shown >= s.jumps.length) return false; s.shown++; }); }
        const p = svgPt(ctx.svg(), e), near = this.nearest(ctx, p[0], Math.max(30, ctx.G.u / 2 + 4));
        const startV = mk ? s.marks[+mk.dataset.mark].v : tk ? +tk.dataset.v : null;
        g = { x: e.clientX, y: e.clientY, a: startV != null ? startV : (near && Math.abs(p[1] - ctx.G.lineY) < 90 ? near.v : null), el: e.target, moved: false };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g || g.a == null) return;
        if (!g.moved && Math.hypot(e.clientX - g.x, e.clientY - g.y) < 12) return;
        if (!g.moved) TK.closePops(); g.moved = true;
        const x = svgPt(ctx.svg(), e)[0], nb = this.nearest(ctx, x); ctx.preview = { a: g.a, x }; ctx.hiT = nb ? nb.key : null; ctx.draw();
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null; ctx.preview = null; ctx.hiT = null;
        if (G0.moved && e.type === 'pointerup') {
          const nb = this.nearest(ctx, svgPt(ctx.svg(), e)[0]);
          if (nb && Math.abs(nb.v - G0.a) > 1e-9) return ctx.act(() => { addJump(ctx.s, G0.a, nb.v); ctx.toast(`Jump ${diffTxt(ctx.s, nb.v - G0.a)}`); });
          return ctx.draw();
        }
        if (!G0.moved && e.type === 'pointerup') {
          let el = G0.el;
          if (!(el.closest && el.closest('[data-tick], [data-jump], .nl-mk'))) {   // a tap near the line: the nearest number
            const p = svgPt(ctx.svg(), e), nb = this.nearest(ctx, p[0], Math.max(30, ctx.G.u / 2 + 4));
            if (nb && Math.abs(p[1] - ctx.G.lineY) < 90) el = v.box.querySelector(`[data-tick="${nb.key}"]`) || el;
          }
          return this.tap(ctx, el, pt(e));
        }
        ctx.draw();
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    // help and coach targets: a number near the middle, the next jump, the step field
    tx(ctx, frac) { const G = ctx.G || geom(ctx.s), p = G.pts[clamp(Math.round((G.pts.length - 1) * frac), 0, G.pts.length - 1)]; return p; },
    help: [
      { demo: 'jump', say: 'Drag from one number to another to make a jump.', show: ctx => { const a = def.tx(ctx, 0.3), b = def.tx(ctx, 0.6), Y = ctx.G.lineY; return { pts: [P2S(ctx, a.x, Y), P2S(ctx, (a.x + b.x) / 2, Y - 70), P2S(ctx, b.x, Y)] }; } },
      { demo: 'tap', say: 'Tap the faint jump to show the next one.', show: ctx => { const s = ctx.s, G = ctx.G, r = G.arcs.find(q => q.idx === s.shown) || G.arcs[0]; return { tap: true, pts: [r ? P2S(ctx, (r.xa + r.xb) / 2, G.lineY - r.h) : P2S(ctx, def.tx(ctx, 0.5).x, G.lineY - 40)] }; } },
      { demo: 'tap', say: 'Tap a number to jump there, start there or hide it.', show: ctx => ({ tap: true, pts: [P2S(ctx, def.tx(ctx, 0.8).x, ctx.G.lineY + 20)] }) },
      { demo: 'colour', say: 'Tap a jump or a number to colour it or hide it.', show: ctx => { const G = ctx.G, r = G.arcs.find(q => q.idx < ctx.s.shown); return { tap: true, pts: [r ? P2S(ctx, (r.xa + r.xb) / 2, G.lineY - r.h) : P2S(ctx, def.tx(ctx, 0.5).x, G.lineY + 20)] }; } },
      { demo: 'field', say: 'Tap the numbers at the top to change the line.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-f="z"]')] }) },
    ],
    tips: ['Show one jump at a time: the faint jump is the next step of the model; students say it before you tap.',
      'Hide a number or a jump size (?) to make the missing number the question.',
      'Colour the jumps of one strategy green and another strategy orange to compare them.',
      'The line range (from, to, by) is in the header; it opens from the problem\'s own numbers.'],
    coach: [
      { at: ctx => { const p = def.tx(ctx, 0.3); return R2S(ctx, p.x - 40, ctx.G.lineY - 60, 80, ctx.G.H - ctx.G.lineY + 50); }, say: 'Drag from this number to another one to make a jump.', side: 'right' },
      { at: ctx => { const p = def.tx(ctx, 0.8); return R2S(ctx, p.x - 40, ctx.G.lineY - 60, 80, ctx.G.H - ctx.G.lineY + 50); }, say: 'Tap a number to see what you can do.', side: 'right' },
      HELPBTN],
    geom, fmtV, land,
  };
  void grade;
  TK.define(def);
})();
