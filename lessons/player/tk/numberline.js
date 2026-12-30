/* Kit tool: numberline (Number line). Key and setup keys as before (player.js numberLine):
     from, to, step (a number, or "1/4" = fraction ticks as den 4), den (each whole in den parts: fraction labels, stacked),
     decimals (fixed places), open (no ticks: only the jumps' ends, the marks and the labels asked for),
     labels ("all" | "ends" | "none" | [values]), marks ([values] or [{at, show: "?", label, answer}]) and mark (one mark),
     jumps ([[from, to, "label", answer?]]; label "?" = the size is the question; shown one at a time), answer, answers,
     label (the window title), and hide ([values] shown as "?" to work out; new, optional).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag from one number to another = a jump; tap a number =
   jump there from where you are (the first tap with no jumps: start there); tap a jump = hide or show its size; tap a "?"
   = show it; tap the faint next jump = show it. Under the picture: Next jump, Back a jump; behind the gear: Start − / +,
   End − / +, Count by − / + (or Parts in each whole), Numbers on the line All | Ends | None.
   The problem's jumps are its steps (Show steps, Next jump); Load shows the line, its marks and the start, and an answer
   that is a number on the line shows as "?" until Show answer. */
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
  const NICE = [0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.25, 0.5, 1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000, 10000];
  const nums = l => (Array.isArray(l) ? l : l == null ? [] : [l]).map(parseNum).filter(x => Number.isFinite(x));

  // the line's numbers as text: fixed places, or a fraction ("1 3/4") on a fraction line
  // a line in two units (22 Dec): its values are the small unit (1,300 g), written as 1 kg 300 g
  const UN2 = { kg: [1000, 'kg', 'g'], L: [1000, 'L', 'mL'], m: [100, 'm', 'cm'], cm: [10, 'cm', 'mm'], QR: [100, 'QR', 'dh'] };
  function fmtU(u, v) { const [k, B, b] = UN2[u], x = Math.round(v), w = Math.floor(x / k), r = x % k, W = w.toLocaleString('en-US'); if (!x) return u === 'QR' ? 'QR 0' : `0 ${B}`; return u === 'QR' ? (w ? `QR ${W}` + (r ? ` and ${r} dh` : '') : `${r} dh`) : [w ? `${W} ${B}` : '', r ? `${r} ${b}` : ''].filter(Boolean).join(' '); }
  function fmtV(s, v) {
    if (s.names && s.names[key(v)]) return s.names[key(v)]; // a name of its own: 3A: QR 24 and 17 dh
    if (s.un && UN2[s.un]) return v < 0 ? '−' + fmtU(s.un, -v) : fmtU(s.un, v);
    if (s.D) { const N = Math.round(Math.abs(v) * s.D), w = Math.floor(N / s.D), r = N % s.D, sg = v < -1e-9 ? '−' : ''; return sg + (w ? (r ? `${w} ${r}/${s.D}` : String(w)) : r ? `${r}/${s.D}` : '0'); }
    const st = stepOf(s), places = s.fixed != null ? Math.max(s.fixed, Math.min(3, dpl(+(+v).toFixed(6)))) : Math.min(6, Math.max(dpl(st), dpl(s.a), Math.min(3, dpl(+(+v).toFixed(6)))));
    if (Math.abs(v) < 1e-9) v = 0;
    return v.toLocaleString('en-US', { minimumFractionDigits: s.fixed != null ? places : 0, maximumFractionDigits: places }).replace('-', '−');
  }
  const stepOf = s => s.D ? 1 / s.D : s.step;
  const diffTxt = (s, d) => (d >= 0 ? '+' : '−') + fmtV(s, Math.abs(d)).replace('−', '');
  const ansTxt = (s, j) => j.t === '?' ? (j.ans != null ? String(j.ans) : diffTxt(s, j.b - j.a)) : (j.t || diffTxt(s, j.b - j.a));

  const tw = (t, fs) => [...String(t)].reduce((n, c) => n + (/[.,\s]/.test(c) ? .34 : .66), 0) * fs; // how wide a text is
  function geom(s, W = W0, ak = 1) {
    const a = s.a, st = stepOf(s), frac = !!s.D, open = !!s.open;
    // an end between two ticks (0 to 55 by tens): the line goes on to the next tick
    const z = open ? s.z : Math.max(s.z, +(a + Math.min(400, Math.round((s.z - a) / st)) * st).toFixed(9));
    const n = clamp(Math.round((z - a) / st), 1, 400);
    const N0 = frac ? Math.round(a * s.D) : 0, aligned = !frac && Math.abs(a / st - Math.round(a / st)) < 1e-6;
    const gIdx = i => frac ? N0 + i : aligned ? Math.round(a / st) + i : i;
    const val = i => frac ? (N0 + i) / s.D : a + i * st;
    const fs = open ? 30 : n <= 10 ? 34 : n <= 16 ? 30 : n <= 24 ? 26 : n <= 40 ? 22 : 20;
    const f2 = Math.round(fs * 0.78), LH = frac ? 2 * f2 + 14 : fs + 10;
    const inR = v => v >= a - 1e-9 && v <= z + 1e-9;
    const labW = v => { if (!frac) return tw(fmtV(s, v), fs); const N = Math.round(v * s.D), A = Math.abs(N), w = Math.floor(A / s.D), r = A % s.D;
      if (!r) return String(w).length * fs * 0.7; return (w ? String(w).length * fs * 0.6 + 5 : 0) + Math.max(String(r).length, String(s.D).length) * f2 * 0.62 + 10; };
    let pts;
    if (open) {
      const m = new Map(), add = v => { if (inR(v)) m.set(key(v), v); };
      s.jumps.forEach(j => { add(j.a); add(j.b); }); s.marks.forEach(k => add(k.v)); (s.setVals || []).forEach(add);
      if (s.marker != null) add(s.marker);
      if (s.lmode === 'ends' || !m.size) { add(a); add(z); }
      pts = [...m.values()].sort((p, r) => p - r).map((v, i) => ({ i, v }));
    } else { pts = []; for (let i = 0; i <= n; i++) pts.push({ i, v: val(i) });
      // a jump that starts or lands between two ticks (and a "?" there): its own small tick and number (22 Dec)
      if (!halfOn(s)) { const m = new Set(pts.map(p => key(p.v))); s.jumps.reduce((l, j) => l.concat([j.a, j.b]), []).concat(s.marks.filter(q => q.q || s.names).map(q => q.v)).forEach(v => { if (inR(v) && !m.has(key(v))) { m.add(key(v)); pts.push({ i: (v - a) / st, v, x2: true }); } }); }
    }
    pts.forEach(p => { p.w = labW(p.v); p.key = key(p.v); });
    const lw = Math.max(20, ...pts.map(p => p.w));
    const PX = clamp(lw / 2 + 14, 44, 100), X = v => PX + (v - a) / (z - a) * (W - 2 * PX), u = (W - 2 * PX) / n;
    pts.forEach(p => { p.x = X(p.v); });
    let thin = () => true;
    if (!open) {
      const cand = frac ? [...Array(s.D).keys()].map(x => x + 1).filter(x => s.D % x === 0).concat([2, 5, 10, 20, 50].map(x => x * s.D)) : [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];
      const k = cand.find(x => x * u >= lw + 12) || cand[cand.length - 1];
      const on = p => mod(gIdx(p.i), k) === 0, gap = Math.ceil((lw + 12) / u);
      let firstOn = -1, lastOn = -1; pts.forEach(p => { if (!p.x2 && on(p)) { if (firstOn < 0) firstOn = p.i; lastOn = p.i; } });
      thin = p => p.x2 || on(p) || (p.i === 0 && (firstOn < 0 || firstOn >= gap)) || (p.i === n && (lastOn < 0 || n - lastOn >= gap));
    }
    const arcs = s.jumps.map((j, idx) => ({ j, idx, xa: X(j.a), xb: X(j.b) })).filter(r => inR(r.j.a) && inR(r.j.b));
    arcs.forEach(r => { r.h = clamp(Math.abs(r.xb - r.xa) * 0.5, 36, 130) * ak; });
    // the jumps about as tall as the tallest (each at most 0.9 times as tall as it is wide): the next jump fills the room kept for them
    const mh0 = arcs.length ? Math.max(...arcs.map(r => r.h)) : 0;
    arcs.forEach(r => { r.h = Math.max(r.h, Math.min(mh0, Math.abs(r.xb - r.xa) * 0.9)); });
    // the room over the line is for every jump the model has (shown or not): revealing one draws it in place, the line never moves
    // the numbers over plain marks: one that would sit on the one before goes a row higher
    const mr = {}; let mrows = 0; if (!halfOn(s)) { const ends = [-1e9, -1e9, -1e9]; s.marks.map((m, i) => ({ m, i, x: X(m.v) })).filter(o => !o.m.q && inR(o.m.v)).sort((p, q) => p.x - q.x).forEach(o => { const w = tw(o.m.t || fmtV(s, o.m.v), fs) + 12; let r = ends.findIndex(e => o.x - w / 2 > e); if (r < 0) r = 2; ends[r] = o.x + w / 2; mr[o.i] = r; mrows = Math.max(mrows, r + 1); }); }
    const jfs = Math.max(30, fs), top0 = arcs.length ? Math.max(...arcs.map(r => r.h)) + jfs + 34 : s.marks.some(m => m.t != null && m.t !== '') ? 52 : 40, top = s.dot ? Math.max(top0, 190) : arcs.length ? top0 : Math.max(top0, mrows ? 12 + mrows * (fs + 6) : 0);
    const lineY = top + 24, y0 = lineY + 30, H = y0 + LH + 14 + (halfOn(s) ? Math.round(fs * 0.8) + 16 : 0);
    const G = { n, pts, X, u, lineY, y0, H, LH, fs, f2, gIdx, thin, arcs, jfs, inR, frac, open, PX, W, mr, z };
    layLabels(s, G); return G;
  }
  /* which numbers are written, and where (22 Dec): never one on top of another. First the "?" and the marks, then the
     numbers the steps use (s.ess, the jumps' ends), then the rest where there is room. A number the steps need that has no
     room goes to a second row under the line. p.on: written; p.dy: how far down. The same in every step (the line never moves) */
  function layLabels(s, G) {
    G.qw = 68; G.pts.forEach(p => { p.on = true; p.dy = 0; }); if (halfOn(s)) return;
    const E = {}, up = (k, n) => { E[k] = Math.max(E[k] || 0, n); }, few = s.jumps.length <= 5;
    s.jumps.forEach((j, i) => { up(key(j.a), few || !i ? 2 : 1); up(key(j.b), few || i === s.jumps.length - 1 ? 2 : 1); });
    (s.ess || []).forEach(v => up(key(v), 2)); (s.setVals || []).forEach(v => up(key(v), 1.5)); if (s.marker != null) up(key(s.marker), 2);
    Object.keys(s.hide || {}).forEach(k => up(k, 3)); s.marks.forEach(m => { if (m.q) up(key(m.v), 3); else if (s.names) up(key(m.v), 2); });
    Object.keys(s.flip || {}).forEach(k => { if (s.flip[k]) up(k, 2); });
    const qw = k => { const m = s.marks.find(x => x.q && key(x.v) === k), a = m && m.ans != null ? String(m.ans) : ''; return m ? Math.max(68, (a ? a.length * 18 : fmtV(s, m.v).length * 18) + 26) : 0; };
    const rows = s.names ? [[], [], [], []] : [[], []], free = (r, a, b) => rows[r].every(q => b < q[0] || a > q[1]), base = q => s.lmode === 'none' || s.lmode === 'ends' && q.v !== s.a && q.v !== s.z || s.lmode === 'set' && !(s.setVals || []).some(x => Math.abs(x - q.v) < 1e-6);
    // hidden numbers close together: smaller "?" boxes, so every other one fits in a row
    const need = G.pts.filter(p => (E[p.key] || 0) >= 2).sort((a, b) => a.x - b.x); G.qw = Math.max(44, Math.min(68, ...need.slice(2).map((p, i) => p.x - need[i].x - 4)));
    G.pts.map(p => ({ p, pr: E[p.key] || (p.i === 0 || p.i === G.n ? .5 : 0) })).filter(o => o.pr >= 1 || (!base(o.p) && (G.open || s.lmode === 'ends' || s.lmode === 'set' || G.thin(o.p)))).sort((a, b) => b.pr - a.pr || a.p.x - b.p.x).forEach(({ p, pr }) => {
      const w = Math.max(p.w + (pr >= 2 ? 8 : 3), pr >= 3 ? qw(p.key) || G.qw : 0) + 2, a = p.x - w / 2, b = p.x + w / 2, r = free(0, a, b) ? 0 : pr >= 1.5 ? rows.findIndex((_, i) => i && free(i, a, b)) : -1;
      if (r < 0) { p.on = false; return; } rows[r].push([a, b]); p.dy = r * (G.LH + 18); });
    G.H += rows.slice(1).filter(l => l.length).length * (G.LH + 18);
    // the sizes over the jumps: the same size again is not written twice on top of itself, a different one goes higher
    const put = [], step = G.jfs + 8; let last = null, lift = 0; G.arcs.slice().sort((a, b) => a.xa + a.xb - b.xa - b.xb).forEach(r => { const t = r.j.t === '?' ? '?' : r.j.t || (r.j.user ? diffTxt(s, r.j.b - r.j.a) : ''); r.up = 0; r.noT = false; if (!t) return;
      const w = Math.max(t === '?' ? 84 : 0, tw(t, G.jfs) + 10), x = (r.xa + r.xb) / 2, a = x - w / 2, b = x + w / 2, hit = u => put.some(q => a < q.b && b > q.a && Math.abs(q.h - r.h - u) < G.jfs);
      if (last && a < last.b && Math.abs(last.h - r.h) < G.jfs && t === last.t && G.arcs.length > 2) { r.noT = true; return; }
      while (r.up < 3 * step && hit(r.up)) r.up += step; if (r.up) lift = Math.max(lift, r.h + r.up); put.push({ a, b, h: r.h + r.up }); last = { b, t, h: r.h }; });
    const d = Math.max(0, lift - Math.max(0, ...G.arcs.map(r => r.h)));
    if (d) { G.lineY += d; G.y0 += d; G.H += d; }
  }
  // a number's label: plain, or stacked fraction (whole number bigger), in a text class
  function label(s, G, v, x, y, cls = 't-ink') {
    if (!G.frac) return `<text x="${x}" y="${y + G.fs * 0.9}" font-size="${G.fs}" style="font-size:${G.fs}px" text-anchor="middle" class="${cls}">${esc(fmtV(s, v))}</text>`;
    const D = s.D, N = Math.round(v * D), sg = N < 0 ? '−' : '', A = Math.abs(N), w = Math.floor(A / D), r = A % D, fs = G.fs, f2 = G.f2, LH = G.LH;
    if (!r) { const F = Math.round(fs * 1.15); return `<text x="${x}" y="${y + LH / 2 + F * 0.35}" font-size="${F}" style="font-size:${F}px" font-weight="700" text-anchor="middle" class="${cls}">${sg + w}</text>`; }
    const wt = w ? sg + w : sg, ww = wt ? wt.length * fs * 0.6 + 5 : 0, fw = Math.max(String(r).length, String(D).length) * f2 * 0.62 + 10, x0 = x - (ww + fw) / 2, fx = x0 + ww + fw / 2;
    return (wt ? `<text x="${x0}" y="${y + LH / 2 + fs * 0.35}" font-size="${fs}" style="font-size:${fs}px" font-weight="700" class="${cls}">${wt}</text>` : '') +
      `<text x="${fx}" y="${y + f2 * 0.95}" font-size="${f2}" style="font-size:${f2}px" text-anchor="middle" class="${cls}">${r}</text>` +
      `<line x1="${fx - fw / 2 + 3}" y1="${y + f2 + 4}" x2="${fx + fw / 2 - 3}" y2="${y + f2 + 4}" stroke-width="2.5" class="nl-tick"/>` +
      `<text x="${fx}" y="${y + 2 * f2 + 7}" font-size="${f2}" style="font-size:${f2}px" text-anchor="middle" class="${cls}">${D}</text>`;
  }
  // an answer drawn in a box: a fraction answer stacked
  function ansSVG(cx, cy, h, ans) {
    const m = String(ans).trim().match(/^([+−-]?)\s*(?:(\d+)\s+)?(\d+)\/(\d+)$/);
    if (!m) return `<text x="${cx}" y="${cy + 1}" font-size="30" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="atxt">${esc(ans)}</text>`;
    const pre = m[1] + (m[2] || ''), F = Math.min(24, (h - 8) / 2.3), fw = Math.max(m[3].length, m[4].length) * F * 0.62 + 8, pw = pre ? pre.length * 17 + 4 : 0, x0 = cx - (pw + fw) / 2, fx = x0 + pw + fw / 2;
    return (pre ? `<text x="${x0}" y="${cy + 10}" font-size="28" style="font-size:28px" font-weight="700" class="atxt">${esc(pre)}</text>` : '') +
      `<text x="${fx}" y="${cy - 4}" font-size="${F}" style="font-size:${F}px" font-weight="700" text-anchor="middle" class="atxt">${m[3]}</text><line x1="${fx - fw / 2 + 2}" y1="${cy}" x2="${fx + fw / 2 - 2}" y2="${cy}" stroke="var(--good)" stroke-width="2.5"/>` +
      `<text x="${fx}" y="${cy + F + 1}" font-size="${F}" style="font-size:${F}px" font-weight="700" text-anchor="middle" class="atxt">${m[4]}</text>`;
  }
  /* the halfway mark of a rounding line (tool audit 18 Dec: round 270 to the nearest 100 had no halfway mark): a line from
     one multiple of 10 (100, 1,000, 0.1 ...) to the next, its numbers the two ends and the middle (labels [200, 250, 300]),
     a number marked between them; or a problem that says "round ... to the nearest 100" on a line from 200 to 300. The
     halfway number gets a tall green tick and the word "halfway" under it (green, as Show me's "Halfway is 250"). */
  const p10 = x => x > 0 && Math.abs(Math.log10(x) - Math.round(Math.log10(x))) < 1e-9;
  function halfOf(C, a, z, setVals, marks) {
    const h = +((a + z) / 2).toFixed(9), eq = (x, y) => Math.abs(x - y) < 1e-9;
    if (!p10(z - a) || !(Math.abs(a / (z - a) - Math.round(a / (z - a))) < 1e-6)) return null;
    const inside = marks.some(m => !m.q && m.v > a + 1e-9 && m.v < z - 1e-9 && !eq(m.v, h));
    if (setVals && setVals.length === 3 && [a, h, z].every(x => setVals.some(y => eq(x, y))) && inside) return h;
    try {
      const P = window.AwsajPlayer, pr = P && P.currentProblem ? P.currentProblem() : null, t = pr ? String(pr.text || '') : '';
      const m = /\bround/i.test(t) && t.match(/nearest\s+(\d[\d,]*(?:\.\d+)?|ten thousand|hundred thousand|whole number|[a-z]+)/i);
      const pl = m ? (/^\d/.test(m[1]) ? parseNum(m[1]) : PLACE[m[1].toLowerCase()]) : null;
      if (pl > 0 && eq(pl, z - a) && marks.length) return h;
    } catch (e) { /* no problem open */ }
    return null;
  }
  const halfOn = s => s.half != null && !s.open && s.half > s.a && s.half < s.z;
  const land = s => s.shown ? s.jumps[s.shown - 1].b : s.marker != null ? s.marker : s.jumps.length ? s.jumps[0].a : s.a;
  const isHid = (ctx, k) => ctx.s.hide[k] && !ctx.shown('v' + k);
  function dropJ(s, from) {
    Object.keys(s.col).forEach(k => { if (k[0] === 'j' && +k.slice(1) >= from) delete s.col[k]; });
    Object.keys(s.jhide).forEach(k => { if (+k >= from) delete s.jhide[k]; });
    Object.keys(s.rev).forEach(k => { if (k[0] === 'j' && +k.slice(1) >= from) delete s.rev[k]; });
  }
  function addJump(s, a, b) { dropJ(s, s.shown); s.jumps = s.jumps.slice(0, s.shown); s.jumps.push({ a, b, t: '', user: true }); s.shown = s.jumps.length; s.marker = b; }

  /* ---------------- the jump animation (M18, Tim 11 Dec): every jump that appears hops (tk/hop.js) */
  function hopJ(ctx, idxs) {
    const H = window.AwsajHop, svg = ctx.svg(); if (!H || !svg) return null;
    const items = idxs.map(i => {
      const g = ctx.v.box.querySelector(`.nl-jump[data-jump="${i}"]`); if (!g) return null;
      const path = g.querySelector('.nl-arc'); if (!path) return null;
      return { path, head: [...g.querySelectorAll('.nl-head')], show: [...g.querySelectorAll('text, [data-q]')], color: getComputedStyle(path).stroke };
    }).filter(Boolean);
    return items.length ? H.play(svg, items, { ms: idxs.length > 2 ? 560 : 850, bounce: idxs.length > 2 ? 420 : 650 }) : null;
  }
  const hopNext = (ctx, i) => { ctx._anim = () => { if (ctx.hop && ctx.hop.stop) ctx.hop.stop(); ctx.hop = hopJ(ctx, [i]); }; };

  /* ---------------- reading the problem (22 Dec): its words, its answer, its sums and its number patterns, from the slide
     (the same words in slide view and PDF view). Shared with the number track and the double number line (window.AwsajNL). */
  const near = (a, b) => Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(a), Math.abs(b));
  const has = (l, v) => l.some(x => near(x, v));
  const rnd = v => +(+v).toFixed(9);
  const UNITS = { half: 2, halves: 2, third: 3, fourth: 4, quarter: 4, fifth: 5, sixth: 6, seventh: 7, eighth: 8, ninth: 9, tenth: 10, eleventh: 11, twelfth: 12, fifteenth: 15, twentieth: 20, hundredth: 100, thousandth: 1000 };
  const VULG = { '½': '1/2', '¼': '1/4', '¾': '3/4', '⅓': '1/3', '⅔': '2/3', '⅕': '1/5', '⅖': '2/5', '⅗': '3/5', '⅘': '4/5', '⅙': '1/6', '⅚': '5/6', '⅛': '1/8', '⅜': '3/8', '⅝': '5/8', '⅞': '7/8' };
  const plainT = t => String(t || '').replace(/[½¼¾⅓⅔⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞]/g, c => ' ' + VULG[c]).replace(/[–-](?=\s*\d)/g, '−').replace(/(\d+)\s+and\s+(\d+)\s*\/\s*(\d+)/g, '$1 $2/$3').replace(/\s+/g, ' ').trim();
  const UW = 'halves|half|(?:third|fourth|quarter|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|fifteenth|twentieth|hundredth|thousandth)s?';
  const wordsFr = t => t.replace(new RegExp('(\\d+)\\s+and\\s+(\\d+)\\s+(' + UW + ')\\b', 'gi'), (m, w, n, u) => `${w} ${n}/${UNITS[u.toLowerCase().replace(/(th|rd|er)s$/, '$1')]}`)
    .replace(new RegExp('(\\d+)\\s+(' + UW + ')\\b', 'gi'), (m, n, u) => `${n}/${UNITS[u.toLowerCase().replace(/(th|rd|er)s$/, '$1')]}`);
  const NT = '(?:(?<![\\d□a-z)]\\s?)−)?(?:\\d+ \\d+\\/\\d+|\\d+\\/\\d+|(?:\\d{1,3}(?:,\\d{3})+(?!\\d)|\\d+)(?:\\.\\d+)?)';
  const pn = s => { s = String(s).trim(); const n = /^−/.test(s); if (n) s = s.slice(1); const v = parseNum(s.replace(/,(?!\d{3})/g, '')); return n ? -v : v; };
  // every number in a text (3/4, 1 3/4, −4, 6,200, "1 and 3 fourths", QR 3 and 45 dh = 345 too)
  function numsOf(t) {
    t = wordsFr(plainT(t)).replace(/([a-z:]) −(?=\d)/gi, '$1 | −'); const out = [];      // "floor −2" is a number below 0
    (t.match(new RegExp(NT, 'gi')) || []).forEach(x => { const v = pn(x); if (Number.isFinite(v)) out.push(rnd(v)); });
    for (const m of t.matchAll(/QR\s*(\d+)\s+and\s+(\d+)\s*dh/g)) out.push(+m[1] * 100 + +m[2]); return out;
  }
  // the problem on screen: { words (□ = a box to fill), ans (its answer as text), A (the answer's numbers) }
  function problem() {
    const P = window.AwsajPlayer, L = window.LESSON || {}; let key = '';
    try { const q = P && P.currentProblem ? P.currentProblem() : null; key = q ? q.key || '' : ''; } catch (e) { key = ''; }
    if (L.best && L.best[key || 'none']) return null;                  // the data gives its own numbers
    let el = TK.partEl ? TK.partEl() : null;                          // one part of a problem with several parts: read that part only
    if (el) key = '';
    else try { const N = window.AwsajNav, T = typeof N.toc === 'function' ? N.toc() : N.toc, it = key && T.flatMap(t => t.items).find(i => i.key === key);
      if (it && it.slide != null) { const s = document.querySelectorAll('#stage section')[it.slide]; if (s) el = it.pick == null ? s : s.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell')[it.pick] || null; } } catch (e) { el = null; }
    el = el || TK.probEl(); if (!el) return null;
    const an = el.querySelector('.answer, .a'), txt = h => { const d = document.createElement('textarea'); d.innerHTML = h; return d.value; };
    let ans = an ? TK.textOf(an, true).replace(/^\s*Answer\s*:?/i, '').trim() : '';
    const jb = [...el.querySelectorAll('.jbox[data-an]')].map(x => x.dataset.an);
    if (!ans && jb.length) ans = jb.join(' ; ');
    if (!ans) { const m = /^warm-(\d+)$/.exec(key), w = m && Array.isArray(L.warm4) && L.warm4[+m[1]]; if (w && w.a) ans = txt(w.a); }
    if (!ans) { const h = String(((L.guideProblems || {})[key] || {}).html || ''); let m = h.match(/data-np="([^"]*)"/);
      if (m) { try { const a = JSON.parse(txt(m[1])).answer; if (a != null && a !== '') ans = String(a); } catch (e) { /* */ } }
      if (!ans) { m = h.match(/Students say: ([\s\S]*?)<\/p>/i); if (m) ans = [...new Set([...m[1].split('|').pop().matchAll(/\[([^\]]+)\]/g)].map(x => txt(x[1])))].join(' ; '); } }   // the answer line only, each once: a blank can repeat
    const c = el.cloneNode(true);
    c.querySelectorAll('.answer, .a, .aval, .bar, .badge, .st, small, .ms-n, .ms-ck, .ms-key, .wk').forEach(x => x.remove());
    c.querySelectorAll('.jbox, .sbox').forEach(x => { x.textContent = ' □ '; });
    const words = plainT(TK.textOf(c, false, true).replace(/_{2,}/g, ' □ ').replace(/[★]+/g, ' ').replace(/([1-9])\.(?=0\.\d)/g, '$1. '));
    if (!words && !ans) return null;
    const An = numsOf(ans); if (/QR/.test(words) && /dh/.test(words) && An.length === 2 && An.every(v => Number.isInteger(v) && v >= 0) && An[1] < 100) An.push(An[0] * 100 + An[1]);
    return { words, ans: plainT(ans), A: An, key, el };
  }
  // the sums in a text: { v: [values, null = a box], s: [as written], op, r: given result, res: worked out, miss: index or -1, val: the unknown }
  function sums(text) {
    const t = plainT(text).replace(/\bQR\s*(?=[\d□])/g, '').replace(/([\d□])\s*(?:dh|dirhams|riyals|cm|mm|km|m|kg|g|mL|L|°C?|inches|minutes|min|hours|tens|ones|children|cubes)\b(?=\s*[+−×÷=])/gi, '$1').replace(/\?/g, '□');
    const T = '(?:' + NT + '|□)', out = [], RE = new RegExp(`(?<![\\d/]|\\d\\.)(${T}(?:\\s*[+−×÷]\\s*${T})+)(?:\\s*=\\s*(${T}))?(?:(?=\\s*([+−×÷=]))|)`, 'gi');
    for (const m of t.matchAll(RE)) {
      const parts = m[1].match(new RegExp(`${T}|[+−×÷]`, 'gi')) || [], v = [], s = [], op = []; let ok = true, want = true;
      parts.forEach(x => { if (want) { if (/^[+×÷]$/.test(x)) ok = false; v.push(x === '□' ? null : pn(x)); s.push(x); want = false; } else { if (!/^[+−×÷]$/.test(x)) { if (/^−/.test(x)) { op.push('−'); v.push(pn(x.slice(1))); s.push(x.slice(1)); return; } ok = false; } op.push(x); want = true; } });
      if (!ok || want || v.length !== op.length + 1 || v.some(x => x != null && !Number.isFinite(x))) continue;
      const bx = v.filter(x => x == null).length, r = m[2] && m[2] !== '□' && !(m[3] && m[3] !== '=') ? pn(m[2]) : null;
      const pm = op.every(o => /[+−]/.test(o)), one = op.length === 1; if (!pm && !one && !(op.every(o => o === '×'))) continue;
      if (v[0] > 0 && /−\s*$/.test(t.slice(0, m.index))) { v[0] = -v[0]; s[0] = '−' + s[0]; }      // −2 + 6: the sign belongs to the first number
      const calc = w => { let x = w[0]; op.forEach((o, i) => { const y = w[i + 1]; x = o === '+' ? x + y : o === '−' ? x - y : o === '×' ? x * y : x / y; }); return rnd(x); };
      const E = { v, s, op, r, miss: -1, res: null, val: null, txt: m[0].trim() };
      if (!bx) { E.res = calc(v); E.val = E.res; E.bad = r != null && !near(r, E.res); }
      else if (bx === 1 && one && r != null) { const i = v[0] == null ? 0 : 1, k = v[1 - i], o = op[0]; E.miss = i;
        E.val = rnd(o === '+' ? r - k : o === '−' ? (i ? k - r : r + k) : o === '×' ? r / k : (i ? k / r : r * k)); E.v = v.slice(); E.v[i] = E.val; E.res = r; }
      else continue;
      if (Number.isFinite(E.val)) out.push(E);
    }
    return out;
  }
  // number patterns ("45, 50, 55, □"): { L: [values, null = to find], st }
  function patterns(text) {
    const t = plainT(text), T = '(?:' + NT + '|□)', out = [];
    for (const m of t.matchAll(new RegExp(`${T}(?:\\s*,\\s*(?:${T})?)+`, 'gi'))) {
      const L = m[0].split(/,(?!\d{3}(?!\d))/).map(x => x.trim()).map(x => !x || x === '□' ? null : pn(x)); if (/^\s*□/.test(t.slice(m.index + m[0].length)) && L[L.length - 1] != null) L.push(null);
      const K = L.map((v, i) => [v, i]).filter(x => x[0] != null); if (K.length < 2 || L.length < 3 && L[L.length - 1] != null) continue;
      const st = rnd((K[1][0] - K[0][0]) / (K[1][1] - K[0][1])); if (!st || K.some(([v, i]) => !near(v, K[0][0] + (i - K[0][1]) * st))) continue;
      out.push({ L: L.map((v, i) => v == null ? { v: rnd(K[0][0] + (i - K[0][1]) * st), q: true } : { v }), st });
    }
    return out;
  }
  /* the problem's own picture: { lines: [{ a, b, st, n, D, labels, arrows: [{ v, name }], boxes: [v], xs: [v] (line plot), un }], rows: [{ hd, c: [number or null] }], clock: 'h:mm' }.
     Read from the drawing itself (its ticks, numbers, blank boxes and arrows), so the tool opens with the problem's own line or track. */
  function picOf(el) {
    const out = { lines: [], rows: [], clocks: [] }; if (!el) return out;
    const f = (e, k) => parseFloat(e.getAttribute(k)), num1 = t => { const m = /^(?:QR ?)?(−?\d{1,3}(?:,\d{3})+|−?\d+(?:\.\d+)?) ?(kg|g|L|mL|m|cm|km|dh|)$/.exec(String(t).trim()); return m ? { v: pn(m[1]), u: m[2] || (/^QR/.test(t) ? 'QR' : '') } : null; };
    [...el.querySelectorAll('svg')].forEach(g => {
      if (g.closest('.answer, .a, .aval, .tk-svg, button')) return; const own = q => [...g.querySelectorAll(q)].filter(e => e.closest('svg') === g);
      const al = /clock showing (\d{1,2}):(\d\d)/.exec(g.getAttribute('aria-label') || ''); if (al) { out.clocks.push({ h: +al[1], m: +al[2] }); return; }
      const L = own('line').map(e => ({ x1: f(e, 'x1'), y1: f(e, 'y1'), x2: f(e, 'x2'), y2: f(e, 'y2'), c: e.getAttribute('stroke') })), T = own('text').map(e => ({ x: f(e, 'x') || 0, y: f(e, 'y') || 0, t: e.textContent.trim(), a: e.getAttribute('text-anchor') })), B = own('rect').map(e => ({ x: f(e, 'x') || 0, y: f(e, 'y') || 0, w: f(e, 'width'), h: f(e, 'height') }));
      const vb = (g.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number), VW = vb[2] || f(g, 'width') || 0;
      /* tracks and tables: boxes side by side */
      const used = new Set(); B.forEach((b, i) => { if (used.has(i) || !(b.w > 18 && b.h > 18)) return; const row = [b]; used.add(i); for (;;) { const e = row[row.length - 1], j = B.findIndex((q, k) => !used.has(k) && Math.abs(q.y - b.y) < 1 && Math.abs(q.h - b.h) < 1 && Math.abs(q.x - (e.x + e.w)) < 3); if (j < 0) break; used.add(j); row.push(B[j]); }
        if (row.length < 3) return; const c = row.map(q => T.filter(t => t.x > q.x && t.x < q.x + q.w && t.y > q.y && t.y < q.y + q.h + 4).map(t => t.t)); let hd = ''; if (c[0].length === 1 && !num1(c[0][0]) && !/^\?$/.test(c[0][0])) { hd = c[0][0]; c.shift(); }
        const v = c.map(x => !x.length || x[0] === '?' ? null : x.length === 1 && num1(x[0]) ? num1(x[0]).v : NaN); if (v.length >= 2 && !v.some(Number.isNaN) && v.some(x => x != null)) out.rows.push({ hd, c: v }); });
      /* a number line: one long flat line with marks across it */
      const base = L.filter(l => Math.abs(l.y1 - l.y2) < 1 && Math.abs(l.x2 - l.x1) > Math.max(150, VW * .5)); if (base.length !== 1) return; const y0 = base[0].y1, bc = base[0].c;
      const up = L.filter(l => Math.abs(l.x1 - l.x2) < .6), xs = []; up.filter(l => Math.min(l.y1, l.y2) < y0 - 2 && Math.max(l.y1, l.y2) > y0 + 2).forEach(l => { if (!xs.some(x => Math.abs(x - l.x1) < 1.5)) xs.push(l.x1); }); xs.sort((p, q) => p - q);
      const n = xs.length - 1; if (n < 1 || n > 40) return; const gap = (xs[n] - xs[0]) / n; if (xs.some((x, i) => Math.abs(x - xs[0] - i * gap) > 1.6)) return;
      const under = T.filter(t => t.y > y0 + 6 && t.y < y0 + 90), lab = []; under.forEach(t => { const i = xs.findIndex(x => Math.abs(x - t.x) < 3), z = num1(t.t); if (i < 0 || !z || under.some(o => o !== t && Math.abs(o.x - t.x) < 15 && Math.abs(o.y - t.y) < 30)) return; lab.push({ i, v: z.v, u: z.u }); });
      if (lab.length < 2) return; const p = lab[0], q = lab.find(z => z.i !== p.i); if (!q || q.v === p.v) return; const st = (q.v - p.v) / (q.i - p.i), at = x => p.v + (x - xs[p.i]) / gap * st; if (st <= 0 || lab.some(z => Math.abs(at(xs[z.i]) - z.v) > 1e-6 * Math.max(1, Math.abs(z.v)))) return;
      const u = lab.map(z => z.u).filter(Boolean), names = T.filter(t => t.y < y0 - 6 && /^[A-F]$/.test(t.t));
      const arrows = up.filter(l => Math.max(l.y1, l.y2) < y0 + 1 && l.c !== bc && Math.abs(l.y2 - l.y1) > 14).map(l => { const nm = names.filter(t => Math.abs(t.x - l.x1) < 26).sort((a, b) => Math.abs(a.x - l.x1) - Math.abs(b.x - l.x1))[0]; return { v: rnd(at(l.x1)), name: nm ? nm.t : '' }; });
      const boxes = B.filter(b => b.y > y0 && b.w > 18 && b.w < 130 && !T.some(t => t.t !== '?' && t.x > b.x && t.x < b.x + b.w && t.y > b.y && t.y < b.y + b.h)).map(b => xs.findIndex(x => Math.abs(x - b.x - b.w / 2) < 4)).filter(i => i >= 0).map(i => rnd(at(xs[i])));
      under.forEach(t => { const i = t.t === '?' ? xs.findIndex(x => Math.abs(x - t.x) < 3) : -1; if (i >= 0 && !has(boxes, at(xs[i]))) boxes.push(rnd(at(xs[i]))); });
      const X = T.filter(t => t.y < y0 && /^[X×✕]$/.test(t.t)).map(t => rnd(at(t.x)));
      out.lines.push({ a: rnd(at(xs[0])), b: rnd(at(xs[n])), st: rnd(st), n, labels: lab.map(z => z.v).sort((c, d) => c - d), arrows, boxes: boxes.sort((c, d) => c - d), xs: X.sort((c, d) => c - d), un: u.length ? u[0] : '' });
    });
    return out;
  }
  // number words: "sixty-one and sixty-eight" → "61 and 68"
  const N1 = 'one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' '), N10 = 'twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
  const wordNums = t => String(t || '').replace(new RegExp(`\\b(${N10.join('|')})(?:[- ](${N1.slice(0, 9).join('|')}))?\\b`, 'gi'), (m, a, b) => String((N10.indexOf(a.toLowerCase()) + 2) * 10 + (b ? N1.indexOf(b.toLowerCase()) + 1 : 0))).replace(new RegExp(`\\b(${N1.slice(1).join('|')})\\b`, 'gi'), (m, a) => String(N1.indexOf(a.toLowerCase()) + 1));
  window.AwsajNL = { problem, sums, patterns, numsOf, near, has, rnd, pic: picOf, wordNums, raw: rawOf };
  /* ---------------- Show me (M18, Tim 11 Dec; all kinds 22 Dec): the line works through the problem on screen. think() finds
     what the line has to do (its kind, the jumps) from the problem's own words and numbers, and gives a plan only when it
     lands on the problem's answer; no plan is better than a wrong one. Kinds:
       add, sub (through the next ten, or ones, tens, then hundreds)   up (a difference: count up)   gap (a missing part)
       total (3 or more parts)   times, divide, share (equal jumps)    count (a number pattern)      more (N more or less than)
       read (the number at the arrow, missing numbers)   place (where a number goes)   half (halfway between 2 numbers)
       order (compare or order numbers)   space (what 1 space is worth)   parts (a mixed number and its parts)
       land, far, many (the set-up's own jumps answer the question).  Rounding: roundDemo (its set-ups stay as they are).
     think(cfg, P) -> { kind, cfg (the line to open with), ... } ; steps are made by TELL[kind]. */
  const C_Y = '#f5c84c', C_P = ['#e07a1f', '#1e8a4c', '#7b4fd1'], C_A = '#1857b8';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const PC = ['o', 'g', 'p'];
  const isI = v => Number.isInteger(rnd(v));
  const YOUNG = g => /^(PK|K|G1|G2)$/.test(g || '');
  const isRound = t => /\bround(?!ed)|closer to|nearest (ten|hundred|thousand|whole|\d)/i.test(t || '');
  // how far to jump: [sizes] that add up to b (all +), from a in direction d
  function splitOf(a, b, d, grade, D) {
    if (D) { const up = d > 0 ? Math.ceil(a + 1e-9) : Math.floor(a - 1e-9), f = Math.abs(up - a); if (b >= 1 && !near(b, Math.floor(b + 1e-9))) return [Math.floor(b + 1e-9), rnd(b - Math.floor(b + 1e-9))]; return b < 1 && f < b - 1e-9 && !near(f, 0) && f > 1e-9 && !isI(a) ? [rnd(f), rnd(b - f)] : [b]; }
    if (!isI(a) || !isI(b)) { const k = Math.pow(10, Math.max(dpl(rnd(a)), dpl(rnd(b)))); const A = Math.round(a * k), B = Math.round(b * k);
      if (B > k && B % k) { const w = Math.floor(b), p = rnd(b - w); return TK.util.bigFirst() ? [w, p] : [p, w]; }
      const t = d > 0 ? Math.ceil(A / k) * k : Math.floor(A / k) * k, f = Math.abs(t - A); return f > 0 && f < B && B < k ? [rnd(f / k), rnd((B - f) / k)] : [b]; }
    if (b < 10) { const f = d > 0 ? (10 - a % 10) % 10 : a % 10; return f > 0 && f < b ? [f, b - f] : [b]; }
    const p = [], S = String(b); for (let i = 0; i < S.length; i++) if (+S[i]) p.push(+S[i] * Math.pow(10, S.length - 1 - i));
    if (p.length === 1 && b % 10 === 0 && b < 100 && a >= 100) { const f = d > 0 ? (100 - a % 100) % 100 : a % 100; if (f > 0 && f < b && f % 10 === 0) return [f, b - f]; }
    return p.length <= 3 ? TK.util.onesFirst(p) : [b];
  }
  // the places the jumps go through, in their order: [7, 50] -> ": ones, then tens"; jumps of one place: " part by part"
  function placesOf(l) {
    const n = l.map(v => /^\d0*$/.test(String(v)) ? ['ones', 'tens', 'hundreds', 'thousands'][String(v).length - 1] || 'the rest' : 'the rest');
    return new Set(n).size < n.length ? ' part by part' : ': ' + (n.length === 2 ? n.join(', then ') : n.join(', '));
  }
  // count up: to the next ten, the next hundred, then by hundreds, tens and ones (252 to 500: 8, 40, 200)
  function upBy(a, b) { const out = []; let x = a; const go = t => { if (t > x + 1e-9 && t <= b + 1e-9) { out.push(rnd(t - x)); x = t; } };
    [10, 100, 1000].forEach(p => { if (Math.ceil(x / p) * p <= b) go(Math.ceil(x / p) * p); }); [1000, 100, 10, 1].forEach(p => go(Math.floor(b / p) * p));
    while (out.length > 4) { const i = out.indexOf(Math.min(...out)), k = i + 1 < out.length ? i : i - 1; out.splice(k, 2, rnd(out[k] + out[k + 1])); } return out; }
  // one jump of 17 says nothing: it is worked out in easy parts instead
  const lazy = J => J.length === 1 && (() => { const d = rnd(Math.abs(J[0].b - J[0].a)); return isI(J[0].a) && isI(d) && d > 10 && !/^\d0*$/.test(String(d)) || isI(J[0].a) && isI(d) && d >= 10 && J[0].a % 10 && true; })();
  // a set-up's own jumps for one sum (234 + 57: + 50, then + 7) go smallest place first: + 7, then + 50. Counting coins stays
  // biggest first, and so do the lessons that jump the tens first (TK.util.bigFirst)
  const COINS = [1, 5, 10, 25, 50, 100, 500, 1000, 2000];
  function smallFirst(J) {
    const d = J.map(j => rnd(j.b - j.a)); if (J.length < 2 || !J[0].a || J.some((j, i) => (i && !near(j.a, J[i - 1].b)) || !/^([+−-] ?[\d,.]+)?$/.test(j.t) || j.ans != null || d[i] * d[0] <= 0)) return;
    if (d[0] > 0 && COINS.includes(J[0].a) && d.every(x => COINS.includes(x))) return;
    const l = TK.util.onesFirst(d); if (l === d) return; const t = d.map((x, i) => [x, J[i].t]); let x = J[0].a;
    J.forEach((j, i) => { const k = t.findIndex(z => z[0] === l[i]); j.t = t.splice(k, 1)[0][1]; j.a = x; x = j.b = rnd(x + l[i]); });
  }
  const chain = (a, l, d) => { let x = a; return l.map(z => { const j = { a: rnd(x), b: rnd(x + d * z) }; x = j.b; return j; }); };
  // the line for these numbers: the set-up's own when they are on it (and a jump is wide enough to see), else an open line
  function lineFor(C, S, pts, J) {
    const lo = Math.min(...pts), hi = Math.max(...pts), W = S.z - S.a, st = stepOf(S), on = v => Math.abs((v - S.a) / st - Math.round((v - S.a) / st)) < 1e-6 || Math.abs(v / st - Math.round(v / st)) < 1e-6;
    const tight = !!(J && J.some(j => Math.abs(j.b - j.a) / W < 0.045));
    const even = S.open || S.D || Math.abs(S.a / st - Math.round(S.a / st)) < 1e-6 && Math.abs((S.z - S.a) / st - Math.round((S.z - S.a) / st)) < 1e-6;
    if (even && lo >= S.a - 1e-9 && hi <= S.z + 1e-9 && !tight && (!S.D || pts.every(on))) return Object.assign({}, C);
    const o = { k: C.k || 'numberline' }; if (C.label) o.label = C.label;
    if (pts.every(isI) && hi - lo <= 20) { const a = Math.max(lo < 0 ? lo : 0, hi <= 20 && lo >= 0 ? 0 : Math.floor(lo / 10) * 10); return Object.assign(o, { from: hi - a > 24 ? lo : a, to: hi <= 10 && a === 0 ? 10 : hi <= 20 && a === 0 ? 20 : Math.max(hi, Math.ceil(hi / 10) * 10 - a <= 24 ? Math.ceil(hi / 10) * 10 : hi), step: 1, labels: 'all' }); }
    if (S.D) return null;
    const pad = (hi - lo) * 0.06; return Object.assign(o, { from: rnd(lo - (isI(lo) && isI(hi) ? Math.round(pad) : pad)), to: rnd(hi + (isI(lo) && isI(hi) ? Math.round(pad) : pad)), open: true });
  }
  const jcfg = J => J.map(j => [j.a, j.b, j.t == null ? '' : j.t].concat(j.ans != null ? [j.ans] : []));
  // one "?" between two ticks (3.08 on a line from 3 to 4 by 0.1): the line from 3 to 3.1 by 0.01, so the spaces can be counted
  function finer(C, Q) {
    const S = def.init(Object.assign({}, C)); if (S.D || S.open || S.jumps.length || S.marks.length !== 1 || !S.marks[0].q || !has(Q.A, rnd(S.marks[0].v)) || isI(S.marks[0].v)) return C;
    const v = S.marks[0].v, st = Math.pow(10, -dpl(rnd(v))), r = (v - S.a) / S.step; if (Math.abs(r - Math.round(r)) < 1e-6) return C;
    const a = rnd(Math.floor(v / (10 * st) + 1e-9) * 10 * st); return Object.assign({}, C, { from: a, to: rnd(a + 10 * st), step: st, decimals: dpl(rnd(v)), labels: 'ends' });
  }
  // does the plan end on what the problem asks (the same form: 3/6 is not 1/2, a decimal is not a fraction)? If not: no plan
  const DEN = { half: 2, halves: 2, third: 3, fourth: 4, quarter: 4, fifth: 5, sixth: 6, seventh: 7, eighth: 8, ninth: 9, tenth: 10, twelfth: 12, hundredth: 100, thousandth: 1000 };
  // 0.3 + □ = 1 on a line set to two places: 0.3 and 0.7, as the problem writes them (not 0.30)
  function plain(c) {
    const p = c._p, d = +c.decimals; if (!(d > 0) || /\$|QR|\d\.\d*0(?!\d)/.test(p.words || '')) return c;
    const A = [c.from, c.to].concat((c.marks || []).map(m => m && typeof m === 'object' ? m.at : m), Array.isArray(c.labels) ? c.labels : c.step || [], p.V || [], p.st || [], (p.L || []).map(x => x.v)); (p.jumps || []).forEach(j => A.push(j.a, j.b, rnd(j.b - j.a)));
    if ((c.marks || []).some(m => m && /\.\d*0$/.test(String(m.answer || '')))) return c;
    const L = A.map(x => +(+x).toFixed(6)); if (L.some(x => !Number.isFinite(x))) return c; const n = Math.max(...L.map(dpl)); return n < d ? Object.assign({}, c, { decimals: n }) : c;
  }
  function answers(c) {
    const p = c._p, Q = problem(); if (!Q) return true; const W = Q.words, An = Q.ans, E = p.E;
    if (p.kind === 'times' && /use (it|these facts|this fact)/i.test(W)) return false;
    if (p.kind === 'part' && p.jumps && Math.abs(p.jumps[0].a) > 1e-9) return false;
    if (p.kind === 'part' && p.jumps && (l => { const w = Math.abs(l[l.length - 1].b - l[0].a); return ![180, 360, 90].includes(w) && !has(numsOf(W), w) && !/QR 1\b|full turn|straight|right angle|right turn|whole|circle|quadrilateral|triangle/i.test(W); })(p.jumps)) return false;
    if (/^(far|land)$/.test(p.kind) && /with an answer|(?:which|greatest) (?:answer|calculation)|calculation with/i.test(W)) return false;
    if ((p.jumps || []).some(j => /^[a-z]$/.test(j.t || ''))) return false;
    if (E && E.op && E.op[0] === '÷' && E.miss > 0 && p.rem) return false; if (E && E.rem && E.miss > 0) return false;
    if (/(longer|taller|heavier|shorter) than/i.test(W) && /\d ?cm/.test(W) && /\d ?m\b/.test(W)) return false;
    if ((p.jumps || []).some(j => Math.min(j.a, j.b) < (parseNum(c.from) || 0) - 1e-6 || c.to != null && Math.max(j.a, j.b) > parseNum(c.to) + 1e-6)) return false; // a jump off the end of the line
    if (['part', 'read', 'total', 'land'].includes(p.kind) && !E && /which is (greater|less|smaller|bigger)|greater fraction|write (<|>)|compare\. |most common|simplify/i.test(W)) return false;
    if (p.kind !== 'read') return true;
    if (/difference|same amount|split each|equivalent|circle the improper/i.test(W)) return false;
    const st = p.st, frac = (c.den > 1 || /\//.test(String(c.step || ''))) , dens = [...An.matchAll(/\d\s*\/\s*(\d+)/g)].map(m => +m[1]).concat([...An.matchAll(/\b(half|halves|third|fourth|quarter|fifth|sixth|seventh|eighth|ninth|tenth|twelfth|hundredth|thousandth)s?\b/gi)].map(m => DEN[m[1].toLowerCase()])), dec = /\d\.\d/.test(An);
    if (frac) { const d = Math.round(1 / (st || 1)); return dens.length ? dens.includes(d) : !dec; }
    return !(st < 1 && dens.length && !dec);
  }
  function think(C, P) {
    const Q = problem(); if (!Q) return null;
    C = finer(C, Q);
    // "Count back in 2s. Write the missing numbers.": a count to fill in, never one jump to its last number
    const CNT = /count (?:back|on|up|forwards?|backwards?)\b|find the step/i.test(Q.words) && /missing numbers/i.test(Q.words) && (C.marks || []).filter(m => m && m.show === '?').length > 1;
    if (CNT && C.jumps) { C = Object.assign({}, C); delete C.jumps; }
    const S = def.init(Object.assign({}, C)), D = S.D; if (!S.jumps.length && isRound(Q.words + ' ' + (P.text || ''))) return null;
    const g = P.grade, st = stepOf(S), W = Q.words, A = Q.A, lc = W.toLowerCase();
    const T = { plan: 1, words: W.slice(0, 200) };
    const mk = (kind, o) => { const hide = o.hide || []; const c = Object.assign({}, o.cfg); delete c.mark; delete c.hide; delete c.answer; delete c.answers;
      if (o.jumps) c.jumps = jcfg(o.jumps); else delete c.jumps; c.marks = o.marks || []; if (hide.length) c.hide = hide; if (!c.marks.length) delete c.marks;
      const x = Object.assign({}, T, { kind }, o); delete x.cfg; delete x.marks; delete x.hide; return Object.assign({}, c, { _p: x }); };
    const J0 = S.jumps.map(j => ({ a: rnd(j.a), b: rnd(j.b), t: j.t })), n0 = J0.length, ch = n0 > 0 && J0.every((j, i) => !i || near(j.a, J0[i - 1].b));
    const a0 = n0 ? J0[0].a : null, z0 = n0 ? J0[n0 - 1].b : null, sz = J0.map(j => rnd(Math.abs(j.b - j.a))), dir = n0 ? Math.sign(J0[0].b - J0[0].a) : 0, one = J0.every(j => Math.sign(j.b - j.a) === dir), eqz = n0 > 0 && ch && one && sz.every(x => near(x, sz[0]));
    const hit = v => v != null && has(A, v), first = A[0], lastA = A[A.length - 1];
    const yes = /^\W*(yes|true|correct)/i.test(Q.ans), no = /^\W*(no|false)\b/i.test(Q.ans);
    /* ---- sums */
    const num1 = E => D && E.miss < 0 && !E.bad && E.r == null && A.length >= 1 && near(E.val * D, A[0]) && A.every(x => near(x, A[0]) || near(x, D)) && !isI(E.val);      // 2/6 + 1/6 = □/6: the answer is its top number
    const cnt = CNT && !n0;
    const vs = cnt || /^\s*[<>]/.test(Q.ans);
    const list = /\border\b|coldest|warmest|smallest|greatest/i.test(W) && /(?:^|\s)−\d/.test(plainT(W)) && !/=/.test(W);      // −2 3 −7 0 −4: numbers to order, not 3 − 7
    const cand = (vs || list ? [] : sums(W)).filter(E => hit(E.val) || num1(E) || (E.bad && no) || (!E.bad && E.r != null && E.miss < 0 && (yes || !A.length))).concat(cnt || list ? [] : sums(Q.ans).filter(E => !E.bad && E.miss < 0 && (near(E.res, lastA) || A.length < 4 && near(E.res, first)) && E.v.every(v => has(numsOf(W), v) || n0)));
    // "10 more than 45", "3 less than 20", "double 6"
    for (const m of plainT(W).replace(/\bQR\s*/g, '').matchAll(/(−?[\d,.]*\d(?:\/\d+)?)\s*(?:cm|dh|°C|kg|g|m|mL)?\s*(more|less|fewer) than\s+(−?\d[\d,]*(?:\.\d+)?(?:\/\d+)?)(?!\d|\s*(?:= ?\d|is \d))/gi)) { const n = pn(m[1]), b = pn(m[3]), up = /more/i.test(m[2]), v = rnd(up ? b + n : b - n); if (Number.isFinite(v) && hit(v)) cand.unshift({ v: [b, n], s: [m[3], m[1]], op: [up ? '+' : '−'], res: v, val: v, miss: -1, more: up ? 'more' : 'less' }); }
    for (const m of W.matchAll(/(\d[\d,]*)\s*(more|less) than\s*(?:□|what number)?\s*(?:is|=)\s*(\d[\d,]*)/gi)) { const n = pn(m[1]), r = pn(m[3]), up = /more/i.test(m[2]), v = up ? r - n : r + n; if (hit(v)) cand.push({ v: [r, n], s: [m[3], m[1]], op: [up ? '−' : '+'], res: v, val: v, miss: -1, inv: `${m[1]} ${m[2]} than □ is ${m[3]}`, more: up ? 'more' : 'less' }); }
    { const m = /\bdouble (\d+)/i.exec(W); if (m && hit(2 * +m[1])) cand.push({ v: [+m[1], +m[1]], s: [m[1], m[1]], op: ['+'], res: 2 * +m[1], val: 2 * +m[1], miss: -1 }); }
    { const m = /\bstart(?:s)? at (\d[\d,]*)\b.{0,12}\b(count on|jump on|add|count back|jump back|subtract) (\d+)\b/i.exec(W); if (m) { const a = pn(m[1]), b = +m[3], up = /on|add/i.test(m[2]), v = up ? a + b : a - b; if (near(v, lastA) && A.length < 3) cand.push({ v: [a, b], s: [m[1], m[3]], op: [up ? '+' : '−'], res: v, val: v, miss: -1 }); } }
    { const m = /\bon floor (−?\d+)\b.*?\bgoes (up|down) (\d+) floors?\b/i.exec(plainT(W)); if (m) { const a = pn(m[1]), b = +m[3], up = /up/i.test(m[2]), v = up ? a + b : a - b; if (hit(v) && A.length < 3) cand.unshift({ v: [a, b], s: [m[1], m[3]], op: [up ? '+' : '−'], res: v, val: v, miss: -1 }); } }
    // the answer works in two sums, the second from the first one's result: −4 + 9 = 5, then 5 − 6 = −1
    // (not 14 − 6 worked as 14 − 4, then − 2: that is one sum, with a stop at the ten)
    { const l = sums(Q.ans); if (l.length === 2 && l.every(E => E.op.length === 1 && /[+−]/.test(E.op[0]) && E.miss < 0 && !E.bad) && near(l[1].v[0], l[0].res) && l[0].v.concat(l[1].v[1]).every(v => has(numsOf(W), v)) && !cand.some(E => E.v.length > 2 || (near(E.v[0], l[0].v[0]) && near(E.val, l[1].res))) && !new RegExp('(?<![\\d,.])' + l[0].s[0] + '\\s*' + (l[0].op[0] === '+' ? '\\+' : '−') + '\\s*' + rnd(Math.abs(l[1].res - l[0].v[0])) + '(?![\\d,.]*\\d)').test(W)) cand.unshift({ v: l[0].v.concat(l[1].v[1]), s: l[0].s.concat(l[1].s[1]), op: [l[0].op[0], l[1].op[0]], res: l[1].res, val: l[1].res, miss: -1 }); }
    // riyals and dirhams: QR 6 and 30 dh + QR 1 and 41 dh, worked in dirhams on an open line
    { const M1 = 'QR\\s*(\\d+)(?:\\s+and\\s+(\\d+)\\s*dh)?', m = new RegExp(M1 + '\\s*([+−])\\s*' + M1, 'i').exec(W);
      if (m && /dh/.test(W) && (m[2] || m[5])) { const a = +m[1] * 100 + +(m[2] || 0), b = +m[4] * 100 + +(m[5] || 0), up = m[3] === '+', v = up ? a + b : a - b;
        if (hit(v) && v > 0) { const c0 = { k: C.k, from: 0, to: 100, open: true }, sg = up ? 1 : -1, h = Math.floor(b / 100) * 100, l = [b - h, h].filter(Boolean), J = chain(a, l, sg), lo = Math.min(a, v), hi = Math.max(a, v), pad = Math.max(10, Math.round((hi - lo) * .08));
          return mk('money', { cfg: Object.assign(c0, { from: lo - pad, to: hi + pad, label: 'dirhams' }), a, b, v, up, jumps: J, hide: [v] }); } } }
    for (const E of cand) { const x = sumPlan(E); if (x) return x; }
    function fits(l) { return !D || l.every(v => Math.abs(v * D - Math.round(v * D)) < 1e-6); }
    function sumPlan(E) {
      const o = E.op[0], v = E.v, all = o === '+' ? E.res : null; if (v.some(x => !Number.isFinite(x)) || !Number.isFinite(E.res)) return null;
      const Ex = { v, s: E.s, op: E.op, res: E.res, miss: E.miss, val: E.val, bad: E.bad ? E.r : null, inv: E.inv || null, more: E.more || null };
      const line = (pts, J) => fits(pts) ? lineFor(C, S, pts, J) : null;
      if (E.op.every(x => x === '+' || x === '−')) {
        if (v.length > 2) { const J = []; let x = v[0]; if (v.length > 6) return null; const l = v.slice(1).map((y, i) => E.op[i] === '+' ? y : -y); l.forEach(y => { if (y) J.push({ a: rnd(x), b: rnd(x + y) }); x += y; });
          if (n0 && ch && near(z0, E.res) && n0 <= 5) return mk('total', { cfg: C, E: Ex, jumps: J0, hide: [E.res] });
          if (!J.length) return null; const c = line([v[0]].concat(J.map(j => j.b)), J); return c && mk('total', { cfg: c, E: Ex, jumps: J, hide: [E.res] }); }
        const [a, b] = v; if (!b && !E.more) return null;
        // a missing part, or a set-up that counts up from the smaller number: how far is it?
        const big = o === '+' ? E.res : a, small = o === '+' ? (E.miss === 0 ? b : a) : b, d = rnd(Math.abs(big - small));
        const upSet = n0 && ch && one && near(a0, small) && near(z0, big), backSet = n0 && ch && one && near(a0, big) && near(z0, small);
        if (o === '+' && E.miss >= 0 || (o === '−' && E.miss === 1) || (o === '−' && E.miss < 0 && upSet && !near(small, 0)) ) {
          if (o === '−' && E.miss === 1) { const r = E.res, J = n0 && ch && one && near(a0, a) && near(z0, r) ? J0 : chain(a, splitOf(a, rnd(a - r), -1, g, D), -1), c = line([a, r], J); return c && J.length <= 4 && mk('gap', { cfg: c, E: Ex, jumps: J, d: rnd(a - r) }); }
          if (d <= 0) return null; let J = upSet && !lazy(J0) ? J0 : null; if (!J) { const sp = isI(small) && isI(big) && d >= 10 ? upBy(small, big) : splitOf(small, d, 1, g, D); J = chain(small, sp, 1); }
          if (J.length > 5) return null; const c = line([small, big], J); return c && mk(o === '−' ? 'up' : 'gap', { cfg: c, E: Ex, jumps: J, d }); }
        const start = o === '+' && n0 && ch && near(a0, b) && near(z0, E.res) ? b : a, by = near(start, b) && start !== a ? a : b;
        let s0 = start, by0 = by; if (!n0 && o === '+' && !E.more && /^(PK|K|G1)$/.test(g || '') && b > a && a < 10) { s0 = b; by0 = a; }
        const sg = o === '+' ? 1 : -1; if (s0 < 0 && !n0 && by0 > 20) return null;
        const own = n0 && ch && one && near(a0, s0) && near(z0, E.res) && n0 <= 6 && !(n0 === 1 && sz[0] >= 10 && !isI(sz[0] / Math.pow(10, Math.floor(Math.log10(sz[0]))))), zeroUp = n0 && ch && near(a0, 0) && near(z0, E.res) && o === '+' && n0 <= 4;
        if (zeroUp && !own) return mk('total', { cfg: C, E: Ex, jumps: J0, hide: [E.res] });
        const adj = n0 === 2 && ch && !one && near(a0, s0) && near(z0, E.res);         // + 100, then − 1
        const J = own || adj ? J0 : chain(s0, near(by0, 0) ? [] : splitOf(s0, by0, sg, g, D), sg); if (!J.length) return null;
        const c = line([s0].concat(J.map(j => j.b)), J); if (!c) return null;
        return mk(o === '+' ? 'add' : 'sub', { cfg: c, E: Ex, s0, by: by0, jumps: J, adj, hide: [E.res], bigFirst: s0 !== a && b > a });
      }
      if (o === '×') {
        if (v.length > 2 || E.res <= 0 || v.some(x => x <= 0)) return null; let [a, b] = v;
        if (E.miss >= 0) { const k = v[1 - E.miss], q = E.val; if (!isI(q) || q > 12 || q < 1) return null; return eqJ('divide', k, q, E.res, Ex); }
        let n = a, s = b; if (n0 && eqz && near(a0, 0) && near(z0, E.res)) { n = n0; s = sz[0]; } else if (!isI(n) || n > 12 || (n === 1 && b <= 12 && isI(b))) { n = b; s = a; }
        if (n0 && ch && one && near(a0, 0) && near(z0, E.res) && !eqz && n0 <= 5) return mk('total', { cfg: C, E: Ex, jumps: J0, hide: [E.res] });
        if (!isI(n) || n < 1 || n > 12 || !near(n * s, E.res)) return null; return eqJ('times', s, n, E.res, Ex);
      }
      if (o === '÷') { if (v[1] <= 0 || v[0] <= 0 || E.miss === 0) return null; const a = v[0], b = v[1], q = Math.floor(a / b + 1e-9), rem = rnd(a - q * b);
        if (E.miss < 0 && !near(q, E.res) && !(rem > 0 && hit(q) && hit(rem) && !/\//.test(Q.ans))) return null;
        if (E.miss < 0 && n0 && eqz && n0 === b && near(sz[0], q) && b !== q && !rem) return eqJ('share', q, b, a, Ex);
        if (q >= 1 && q <= 12) return eqJ('divide', b, q, rnd(q * b), Object.assign(Ex, { rem, all: a }));
        if (isI(b) && b >= 2 && b <= 10 && isI(q) && !rem && q <= 30) return eqJ('share', q, b, a, Ex); return null; }
      return null;
    }
    function eqJ(kind, s, n, end, E) { const J = chain(0, Array(n).fill(s), 1), top = E && E.all ? E.all : end; if (n > 12) return null;
      const st1 = lineOK(J, top) ? C : isI(s) && isI(top) ? (top <= 20 ? { k: C.k, from: 0, to: top <= 10 ? 10 : 20, step: 1, labels: 'all' } : { k: C.k, from: 0, to: top % s ? Math.ceil(top / s) * s : top, step: s, labels: 'all' }) : null;
      if (!st1) return null; if (E && E.rem) { const s2 = def.init(st1); if (top > s2.z) st1.to = top; }
      return mk(kind, { cfg: st1, E, s, n, end, jumps: J, hide: kind === 'times' ? [end] : [] }); }
    function lineOK(J, top) { if (S.a > 1e-9 || S.z < top - 1e-9) return false; const l = J.map(j => j.b); return S.D ? fits(l) : l.every(v => Math.abs(v / st - Math.round(v / st)) < 1e-6) && J[0].b / (S.z - S.a) > 0.04; }
    /* ---- number patterns: 45, 50, □ ; "count in 5s" with the set-up's equal jumps */
    for (const p of patterns(W)) { const q = p.L.filter(x => x.q); if (!q.length || !q.some(x => hit(x.v)) || p.L.length > 12) continue; const l = p.L.map(x => x.v);
      const J = l.slice(1).map((b, i) => ({ a: l[i], b })), c = lineFor(C, S, l, J) || {}; if (!c.k) continue; if (D && !fits(l)) continue; return mk('count', { cfg: c, L: p.L, st: p.st, jumps: J, hide: q.map(x => x.v) }); }
    if (/\bcount\b|\bpattern|\brule\b|\btrack|\bnext\b|\bkeep/i.test(W) && !n0) { const m = /(?:in|by) (\d+)s?\b/i.exec(W), k = m ? +m[1] : /each time|1 (more|less)|forwards?|back|next/i.test(W) ? 1 : 0, l = A.slice(); void l; void k; }
    /* ---- the set-up's own jumps */
    if (n0 && ch) {
      const total = rnd(Math.abs(z0 - a0)), words = J0.map(j => j.t || ''), named = words.some(x => /[a-z]/i.test(x));
      const seqA = A.length > 1 && eqz && A.filter(x => J0.some(j => near(j.b, x))).length >= Math.max(2, A.length - 1) && /count|track|pattern|rule|next|missing|complete/i.test(W);
      if (seqA && n0 <= 20) { const L = [a0].concat(J0.map(j => j.b)).map(x => has(A, x) ? { v: x, q: true } : { v: x }); return mk('count', { cfg: C, L, st: rnd(J0[0].b - J0[0].a), jumps: J0, hide: L.filter(x => x.q).map(x => x.v) }); }
      const landQ = near(z0, first) || near(z0, lastA), farQ = near(total, first) || near(total, lastA), manyQ = eqz && (near(n0, first) || near(n0, lastA)), manyW = /how many (jumps|groups|circles|boxes|bags|equal|\w+ (make|are there in|do you need))|\bcircles\b|1 circle =|\bgroups? of\b|÷|\bhow many \d+s\b|\bhow many tens\b/i.test(W);
      if (!/true|false|agree|correct|\bis \w+ right|right\?|mistake|\bwho\b/i.test(W) || (no || yes) && A.length === 1) {
        const jk = sz.map((x, i) => i).filter(i => near(sz[i], lastA) && !near(z0, lastA)); if (jk.length && n0 >= 2 && n0 <= 3 && one && !named && !eqz && A.length <= 3 && (near(z0, first) || near(total, 180) || near(total, 360))) return mk('part', { cfg: C, jumps: J0, q: jk[jk.length - 1], d: lastA });
        if (manyQ && (manyW || !(landQ || farQ)) && near(a0, 0) && !named && n0 <= 20) { const top = numsOf(W).find(x => x > z0 + 1e-9 && x < z0 + sz[0] - 1e-9 && hit(rnd(x - z0)) && x <= S.z + 1e-9); return mk('many', { cfg: C, s: sz[0], n: n0, end: z0, jumps: J0, top }); }
        if (eqz && n0 > 1 && near(sz[0], first) && near(a0, 0) && !landQ && !manyQ && has(numsOf(W), z0) && n0 <= 10 && A.length < 3 && /\beach|share|equal|÷|plates|split|half/i.test(W)) return mk('share', { cfg: C, s: sz[0], n: n0, end: z0, jumps: J0 });
        if (landQ && n0 <= 12 && !(farQ && !near(a0, 0) && /how (much|many) (more|longer|taller|older|further|less|fewer|heavier)|difference/i.test(lc))) { if (n0 > 1 && near(a0, 0) && one && !eqz) return mk('total', { cfg: C, jumps: J0, hide: [z0] }); return mk('land', { cfg: C, jumps: J0, eq: eqz, hide: [z0] }); }
        if (farQ && one && n0 <= 5 && !near(total, z0)) { let J = J0, c = C; if (lazy(J0) && !named && z0 > a0) { J = chain(a0, upBy(a0, z0), 1); c = lineFor(C, S, [a0, z0], J); if (!c) { J = J0; c = C; } } return mk('far', { cfg: c, jumps: J, d: total }); }
        if (/QR/.test(W) && /dh/.test(W) && near(a0, 0) && one && z0 < 100 && A.length === 3 && near(A[1], z0) && near(A[2], A[0] * 100 + A[1])) return mk('land', { cfg: C, jumps: J0, hide: [z0], qr: A[0] });
        const k = J0.findIndex((j, i) => near(sz[i], first)); if (k >= 0 && n0 >= 2 && n0 <= 3 && one && !eqz && A.length <= 3) return mk('part', { cfg: C, jumps: J0, q: k, d: sz[k] });
      }
    }
    /* ---- order and compare */
    const M = S.marks.filter(m => m.v != null).map(m => rnd(m.v)), wn = numsOf(W);
    const cmp = /greater|smaller|less than|smallest|greatest|biggest|bigger|order|ascending|descending|compare|longest|shortest|longer|shorter|taller|heavier|coldest|warmest|hottest|colder|warmer|lightest|heaviest|cheapest|tallest|[<>]/i.test(W) || /^\s*(?:[\d,.]+\s*)?[<>=]\s*(?:[\d,.]+\s*)?$/.test(Q.ans) || /^(greater|less) than/i.test(Q.ans);
    if (cmp && !n0 && !S.marks.some(m => m.q) && !/\bdigit|worth|true|false|agree|correct|between|□\s*[+−×÷]|[+−×÷]\s*□/i.test(W)) {
      const uniq = l => l.filter((x, i) => l.findIndex(y => near(x, y)) === i), V = uniq(wn.length >= 2 && wn.length <= 6 && wn.every(v => fits([v])) && M.every(m => has(wn, m)) ? wn : M);
      const span = V.length > 1 ? Math.max(...V) - Math.min(...V) : 0;
      const wide = c0 => { const s2 = def.init(c0), w = s2.z - s2.a, o = V.slice().sort((x, y) => x - y); return Math.min(...V) >= s2.a - 1e-9 && Math.max(...V) <= s2.z + 1e-9 && o.every((x, i) => !i || (x - o[i - 1]) / w > 0.018); };
      if (V.length >= 2 && V.length <= 6 && span > 0) { const c = wide(C) ? C : D ? null : { k: C.k, from: rnd(Math.min(...V) - span * 0.15), to: rnd(Math.max(...V) + span * 0.15), open: true, decimals: C.decimals };
        const up = V.slice().sort((x, y) => x - y), AV = uniq(A.filter(v => has(V, v))); let ask = null;
        const seq = l => AV.length === V.length && l.every((x, i) => near(x, AV[i]));
        if (seq(up) && V.length > 2) ask = 'up'; else if (seq(up.slice().reverse()) && V.length > 2) ask = 'down';
        else if (V.length === 2) { const sy = (Q.ans.match(/[<>]/) || [])[0] || (/^\W*greater than/i.test(Q.ans) ? '>' : /^\W*less than/i.test(Q.ans) ? '<' : null), sw = V[0] < V[1] ? '<' : '>';
          if (sy ? sy === sw : AV.length && (near(AV[0], up[1]) && /greater|bigger|longer|taller|heavier|most|more/i.test(W) || near(AV[0], up[0]) && /less|smaller|shorter|lighter|fewer/i.test(W))) ask = sy ? sw : near(AV[0], up[1]) ? 'max' : 'min'; }
        else if (AV.length === 1 && near(AV[0], up[up.length - 1]) && /greatest|biggest|longest|largest|most|tallest|warmest|hottest|heaviest/i.test(W)) ask = 'max'; else if (AV.length === 1 && near(AV[0], up[0]) && /smallest|least|shortest|fewest|coldest|lightest|cheapest/i.test(W)) ask = 'min';
        if (ask && c && (!D || c === C)) { const c2 = Object.assign({}, c); if (c.decimals == null) delete c2.decimals; if (C.decimals != null && V.some(v => dpl(v) > +C.decimals)) delete c2.decimals; return mk('order', { cfg: c2, V, ask, marks: V.slice() }); } }
    }
    // circle all the numbers greater than N
    { const m = /\b(greater|longer|more|bigger|heavier|taller|less|shorter|smaller|lighter|fewer) than (?:QR )?(\d[\d,.]*\d|\d)/i.exec(W), N = m && pn(m[2]);
      if (m && Number.isFinite(N) && !n0 && !D && M.length >= 2 && M.length <= 6 && /circle|which|colou?r|(?:tick|check(?: off)?)|find/i.test(W) && !/true|false|right\?|how many|how much|=|round/i.test(W)) { const up = /greater|longer|more|bigger|heavier|taller/i.test(m[1]), V = (has(M, N) ? M : M.concat(N)).slice(), ok = V.filter(v => up ? v > N + 1e-9 : v < N - 1e-9), AV = A.filter(v => has(V, v));
        const so = V.slice().sort((x, y) => x - y), w = S.z - S.a; if (ok.length && ok.length < V.length && AV.length === ok.length && ok.every(v => has(A, v)) && so[0] >= S.a - 1e-9 && so[so.length - 1] <= S.z + 1e-9 && so.every((x, i) => !i || (x - so[i - 1]) / w > 0.018)) return mk('order', { cfg: C, V, ask: up ? 'over' : 'under', N, ok: ok.sort((x, y) => x - y), marks: V.slice() }); } }
    /* ---- what 1 space is worth; halfway */
    const nS = Math.round((S.z - S.a) / st), bare = !/share|each (child|student|bag|box|person|pack)|cost|bought|buys|left over|times as|\bdigit|equivalent|true or false|\bworth\b.*\bdigit/i.test(W);
    if (!n0 && !S.open && nS >= 2 && nS <= 20 && /interval|each (space|part|jump|step|mark)|what is 1 space|goes? up in/i.test(W) && hit(D ? rnd(1 / D) : st) && !S.marks.some(m => m.q) && !M.length && (near(first, D ? rnd(1 / D) : st) || near(lastA, D ? rnd(1 / D) : st)) && A.every(v => near(v, D ? rnd(1 / D) : st) || near(v, nS) || near(v, D) || near(v, 1))) return mk('space', { cfg: Object.assign({}, C, { labels: C.labels && C.labels !== 'all' ? C.labels : 'ends' }), n: nS });
    if (/halfway|midpoint|in the middle/i.test(W) && !n0) { const l = wn.length >= 2 ? [wn[0], wn[1]].sort((x, y) => x - y) : [S.a, S.z], h = rnd((l[0] + l[1]) / 2); if (hit(h) && l[0] >= S.a - 1e-9 && l[1] <= S.z + 1e-9 && (near(first, h) || A.length < 3) && !D && !/draw|estimate/i.test(W)) return mk('half', { cfg: Object.assign({}, C, { labels: [l[0], h, l[1]] }), l, h, jumps: [{ a: l[0], b: h }, { a: h, b: l[1] }], hide: [h] }); }
    /* ---- a mixed number and its parts (13/6 = 2 1/6; 3 wholes = 12 fourths) */
    if (D && D <= 12 && !n0 && !sums(W).some(E => E.v.every(x => x != null))) { const fr = [...(W + ' | ' + Q.ans).matchAll(/(\d+ \d+\/\d+|\d+\/\d+)/g)].map(m => m[1]), v = M.length === 1 ? M[0] : null; void fr;
      const N = v != null ? Math.round(v * D) : null, w = v != null ? Math.floor(v + 1e-9) : 0; const imp = N != null && N > D ? `${N}/${D}` : null, both = W + ' ' + Q.ans;
      if (imp && w <= 4 && new RegExp('(^|\\D)' + N + '(/' + D + '| )').test(wordsFr(both) + ' ') && (N % D === 0 || both.includes(`${w} ${N % D}/${D}`) || wordsFr(both).includes(`${w} ${N % D}/${D}`)) && /mixed|improper|convert|whole|write|=/i.test(W) && !/×|(?:partition|break (?:it |them )?apart)|multiply each/i.test(W)) { const J = chain(0, Array(w).fill(1).concat(N % D ? [rnd((N % D) / D)] : []), 1); return mk('parts', { cfg: C, N, w, r: N % D, jumps: J, ask: new RegExp('(^|\\D)' + N + '/' + D).test(wordsFr(W)) ? 'mixed' : 'imp' }); }
      const m = /(\d+|one)\s*(?:wholes?)?\s*(?:=|make|is)?\s*(?:how many)?/i.exec(W); void m;
      if (v != null && isI(v) && v >= 1 && v <= 2 && hit(N) && /how many|=/i.test(W) && N <= 12) return mk('parts', { cfg: C, N, w: v, r: 0, jumps: chain(0, Array(N).fill(1 / D), 1), ask: 'count' }); }
    /* ---- read the arrow, missing numbers, or put a number on the line */
    const no2 = /\bsays\b.*\bbecause\b.*\bright\b|vertices of a square|\bshare|\bcost|\bbuys?\b|\bbought|\bleft\b(?! of| vertex| corner)|\btimes\b(?! does| is)|compare|true or false|\bequal to|order|digit|\bagree\b|\bin all\b|altogether|total|perimeter|area\b|percent|%|\bfit\b|(?:partition|break (?:it |them )?apart)|parts?\b.*\+|equivalent|how many more|÷|×|\bvalue\b|\bworth\b.*\?|standard form|\bchange\b/i.test(W) && !/arrow|number line/i.test(W);
    const qv = S.marks.filter(m => m.q).map(m => rnd(m.v)).concat(Object.keys(S.hide).map(k => rnd(+k / 1e6))).filter(v => !cnt || !A.length || hit(v)), pv = S.marks.filter(m => !m.q).map(m => rnd(m.v));
    const land1 = v => { const r = (v - S.a) / st; return Math.abs(r - Math.round(r)) < 1e-6 ? 1 : Math.abs(r * 2 - Math.round(r * 2)) < 1e-6 && nS <= 12 ? .5 : 0; };
    const draws = /draw|mark|show|plot|put|find|where|estimate|place/i.test(W);
    if (!n0 && !S.open && (cnt || !sums(W).length && !no2) && bare) {
      const Ao = numsOf(Q.ans.replace(/\([^)]*\)/g, ' ')), A0 = Ao.length ? Ao : A, any = /\bany\b/i.test(Q.ans), onL = v => v >= S.a - 1e-9 && v <= S.z + 1e-9 && land1(v), A2 = A0.length > 1 && near(A0[0], st) && !near(st, 1) ? A0.slice(1) : A0, A1 = any && A2.some(onL) ? A2.filter(onL) : A2, odd = /mistake|circle all|\bwho\b|\bplot\b|graph|\bjoin\b/i.test(W);
      let rv = qv.length ? qv : pv.length && pv.length <= 4 && pv.every(hit) && !pv.every(v => has(wn, v)) ? pv : [];
      if (!rv.length && (!pv.length || A1.length < A0.length && pv.every(hit)) && A1.length && A1.length <= 10 && A1.every(v => v >= S.a - 1e-9 && v <= S.z + 1e-9 && land1(v)) && !A1.every(v => has(wn, v)) && /arrow|missing|number line|complete|fill|track|count|how many|read|write/i.test(W) && !/arrows? to\b|draw/i.test(W)) rv = A1.slice();
      if (odd || /\bdraw\b|\bestimate \d/i.test(W)) rv = [];
      // a note in brackets is not the answer: "7 (halfway between 6 and 8)" is 7, "B (24 °C is warmer than 18 °C)" is a letter to circle
      if (/\([^)]*\d/.test(Q.ans)) { const own = rv.filter(v => has(Ao, v)); if (Ao.length ? own.length < rv.length : /^\s*[A-D]\b/.test(Q.ans)) rv = own; }
      if (any && rv.some(onL)) rv = rv.filter(onL);
      const abt = [...Q.ans.matchAll(/\babout (\d[\d,]*)/gi)].map(m => pn(m[1])), ev = rv.slice().sort((x, y) => x - y).every((v, i, l) => i < 2 || near(v - l[i - 1], l[1] - l[0])); if (abt.length && rv.some(v => has(abt, v))) rv = rv.filter(v => has(abt, v));
      // "No. It starts at 1, not 0. It is 5 cm long.": the reason's numbers are no list to fill in
      if (/^\s*(?:yes|no)\b/i.test(Q.ans) && rv.length > 1 && (!ev || /\bnot \d/i.test(Q.ans)) || st < 1 && /^k|^pk/i.test(String(g)) || /inside out|\bvertices\b|what time/i.test(W) && rv.length > 1 || /best unit|\btally|how many wholes|\bstarts at\b.*\blength\b/i.test(W)) rv = [];
      rv = rv.filter((v, i) => rv.findIndex(x => near(x, v)) === i).sort((x, y) => x - y);
      if (rv.length && rv.length <= 10 && rv.every(v => hit(v) && land1(v) && v >= S.a - 1e-9 && v <= S.z + 1e-9) && (!qv.length || A.length) && (qv.length !== 1 || A0.length < 3 || near(A0[A0.length - 1], qv[0]))) { const R = readFrom(rv); if (R) return mk('read', Object.assign({ cfg: R.cfg, V: rv, any: any && rv.length > 1, say: rv.slice().sort((x, y) => { const i = v => { const k = A.findIndex(q => near(q, v)); return k < 0 ? 99 : k; }; return i(x) - i(y); }), marks: rv.map(v => ({ at: v, show: '?', answer: labA(v) })) }, R.o)); }
      const dw = [...W.matchAll(/(?:estimate|arrows? (?:to|for|at)|(?:show|mark|find|put|place)(?: the number)?) (?=\d)([\d,.]*\d)((?:, \d[\d,.]*)*)(?: and (\d[\d,.]*\d|\d))?/gi)].flatMap(m => [m[1], ...(m[2] || '').split(/, /), m[3]].filter(Boolean).map(pn)).filter(Number.isFinite);
      const dv = (dw.length ? dw : pv.length ? pv : wn).filter((v, i, l) => l.findIndex(x => near(x, v)) === i);
      if (!qv.length && draws && dv.length && dv.length <= 3 && dv.every(v => has(wn, v) && land1(v) === 1 && v > S.a + 1e-9 && v < S.z - 1e-9)) { const R = readFrom(dv); if (R) { const od = [...Q.ans.matchAll(/(\d+)(?:st|nd|rd|th) mark/g)].map(m => +m[1]); if (!od.length || near(S.a + od[0] * st, dv[0])) if ((!A.length || dv.every(hit) || od.length || /halfway|between|just|closer|line/i.test(Q.ans)) && !/[abc]\) |right\?|correct|true|false|how many|bars?\b/i.test(W)) return mk('place', Object.assign({ cfg: R.cfg, V: dv.slice().sort((x, y) => x - y) }, R.o)); } }
    }
    return null;
    function labA(v) { const m = S.marks.find(x => near(x.v, v)); return m && m.ans != null && !/\d.*(?:,\s|\bor\b|\bto\b)/.test(String(m.ans)) ? m.ans : m && m.t && !m.q ? m.t : undefined; }
    // where to count from: a number the line writes, at most 10 spaces before the first
    function readFrom(V) {
      const back = !S.D && /count back|backwards?|less each/i.test(W), dn = back ? -1 : 1, v0 = back ? V[V.length - 1] : V[0], v1 = back ? V[0] : V[V.length - 1], q = has(V, S.a) || has(V, S.z);
      const wrote = v => !has(V, v) && (S.lmode === 'set' ? has(S.setVals, v) : S.lmode === 'ends' ? near(v, S.a) || near(v, S.z) : S.lmode === 'all');
      const big = [10, 5, 1].map(k => k * st), cands = []; for (let v = back ? S.z : S.a, k = 0; k <= nS; k++, v = rnd(v + dn * st)) { if (dn * (v0 - v) <= 1e-9) break; if (wrote(v)) cands.push(v); }
      let from = null; if (cands.length) { const r = cands.filter(v => Math.abs(v1 - v) / st <= 10.01); if (S.D) { from = r.find(isI) != null ? r.filter(isI).pop() : cands.filter(isI).length ? cands.filter(isI).pop() : null; if (from == null) return null; } else from = r.length ? (r.filter(v => Math.abs(v / big[0] - Math.round(v / big[0])) < 1e-6).pop() != null ? r.filter(v => Math.abs(v / big[0] - Math.round(v / big[0])) < 1e-6).pop() : r[0]) : cands[cands.length - 1]; }
      if (from == null && !q && !has(V, S.a)) from = S.a; if (from == null) { const kn = []; for (let k = 0; k <= nS; k++) { const v = rnd(S.a + k * st); if (wrote(v)) kn.push(v); } if (!kn.length) return null; from = kn[0]; if (dn * (v0 - from) >= 0 && back) return null; }
      const lo = Math.min(from, ...V), hi = Math.max(from, ...V), n = Math.round((hi - lo) / st); if (n > 14 || n < 1) return null;
      const mid = V.some(v => land1(v) === .5); if (mid && V.length > 2) return null;
      const lb = C.labels === 'all' || C.labels == null || typeof C.labels === 'string' ? { labels: S.lmode === 'none' ? 'ends' : C.labels } : { labels: C.labels }; if (lb.labels == null) delete lb.labels;
      return { cfg: Object.assign({}, C, lb), o: { from, dn: from > v0 + 1e-9 && !back ? 0 : dn, st, nS } }; }
  }
  /* ---- more kinds (22 Dec, evening): read from the problem's own picture (picOf) and its words, only when think() has no plan:
       read, place, space (the drawn line: arrows, blank boxes, "says the arrow is on 45")   count (a drawn track with gaps, a counting mistake)
       order (amounts with units, letters, true or false)   cmpsum (which sum is greater)   next (after, before)   part (change from QR 1, 26 = 20 + □)
       match (28 is at C)   up, total (a line plot: the difference, the total). Each is checked with the problem's answer when it has one. */
  const FAC = { mm: ['len', 1], cm: ['len', 10], m: ['len', 1000], km: ['len', 1e6], g: ['mass', 1], kg: ['mass', 1000], mL: ['cap', 1], L: ['cap', 1000], second: ['time', 1], minute: ['time', 60], hour: ['time', 3600], day: ['time', 86400], dh: ['qr', 1], QR: ['qr', 100] };
  const UR = 'mm|cm|km|kg|mL|m|g|L|seconds?|minutes?|hours?|days?|dh';
  // every word and number on the problem, the picture's too, one space between them
  function rawOf(el, sep) {
    if (!el) return ''; const c = el.cloneNode(true); c.querySelectorAll('style, script, .answer, .a, .aval, .bar, .badge, .st, small, .jbox, .sbox, .wtag, .ps-btn, .psb, .pm, .np-strip, button, .ms-n, .ms-ck, .ms-key, .wk').forEach(x => x.remove());
    const w = document.createTreeWalker(c, 4), o = []; while (w.nextNode()) { const t = w.currentNode.nodeValue.trim(); if (t) o.push(t); } return plainT(o.join(typeof sep === 'string' ? sep : ' ').replace(/[★]+/g, ' '));
  }
  function amts(t) {
    const out = [], P = x => parseFloat(String(x).replace(/,/g, '')), RE = new RegExp(`(?:\\b([A-F]) ?\\)? )?(?:QR ?(\\d[\\d,]*)(?: ?and (\\d+) dh)?(?!\\d|\\.\\d)|(?<![\\d.,/])(\\d[\\d,]*(?:\\.\\d+)?) ?(${UR})\\b(?:(?: and)? (\\d+) (${UR})\\b)?)`, 'g'); let m;
    while ((m = RE.exec(t))) { if (m[2] != null) { out.push({ L: m[1] || '', g: 'qr', v: P(m[2]) * 100 + (+m[3] || 0), tx: `QR ${m[2]}` + (m[3] != null ? ` and ${m[3]} dh` : ''), us: m[3] != null ? ['QR', 'dh'] : ['QR'] }); continue; }
      const u = m[5].replace(/s$/, ''), u2 = m[7] ? m[7].replace(/s$/, '') : null, F1 = FAC[u] || FAC[m[5]], F2 = u2 && (FAC[u2] || FAC[m[7]]); if (!F1) continue; const two = F2 && F2[0] === F1[0] && F2[1] < F1[1]; if (u2 && !two) RE.lastIndex = m.index + m[0].length - (` ${m[6]} ${m[7]}`).length;
      out.push({ L: m[1] || '', g: F1[0], v: P(m[4]) * F1[1] + (two ? +m[6] * F2[1] : 0), tx: `${m[4]} ${m[5]}` + (two ? ` ${/ and /.test(m[0]) ? 'and ' : ''}${m[6]} ${m[7]}` : ''), us: two ? [u, u2] : [u] }); }
    return out;
  }
  function mkT(C, kind, o, W) {
    const c = Object.assign({}, o.cfg); ['mark', 'hide', 'answer', 'answers', 'jumps', 'marks'].forEach(k => { delete c[k]; }); c.k = c.k || C.k || 'numberline';
    if (o.jumps) c.jumps = jcfg(o.jumps); if (o.marks && o.marks.length) c.marks = o.marks; if (o.hide && o.hide.length) c.hide = o.hide;
    const x = Object.assign({ plan: 1, words: W.slice(0, 200), kind }, o); delete x.cfg; delete x.marks; delete x.hide; c._p = x; return c;
  }
  /* ---- plans told as a list (22 Dec): each step is { s: words, J: jumps, n: jumps on show, hi: numbers to color }; in the words
     {y:..} {o:..} {g:..} are colored chips, {a:..} the answer, {b:..} the bold part of the class echo. A missing number stays "?" until the end */
  function told(C, Q, W, P) {
    const An = Q.ans, A = Q.A, hit = v => !A.length || has(A, v), fn = v => v.toLocaleString('en-US'), Y = '#Y', AN = '#A', T = (cfg, st, end, o) => mkT(C, 'told', Object.assign({ cfg: Object.assign({ k: C.k }, cfg), st, end, hide: o && o.q }, o || {}), W);
    const line = (lo, hi, st) => { const a = Math.max(0, Math.floor(lo / st - 1e-9) * st), z = Math.ceil(hi / st + 1e-9) * st; return { from: a, to: z, step: st }; }, all = (l, c) => Object.fromEntries(l.map(v => [v, c])), arc = (a, b, c) => ({ a, b, t: `${b > a ? '+' : '−'}${fn(rnd(Math.abs(b - a)))}`, c: c || 0 });
    let m;
    /* a rule table: the rule is add 5 / find the rule, with the In and Out numbers read from the table */
    if (/\brule\b/i.test(W) && /missing (?:output|input)/i.test(W)) {
      const R = picOf(Q.el).rows, I = R.find(r => /^in/i.test(r.hd)), O = R.find(r => /^out/i.test(r.hd)); if (!I || !O || I.c.length !== O.c.length) return null;
      const pr = I.c.map((x, i) => [x, O.c[i]]), kn = pr.filter(p => p[0] != null && p[1] != null), ms = pr.filter(p => (p[0] == null) !== (p[1] == null)); if (kn.length < 2 || !ms.length || ms.length > 2 || kn.length + ms.length !== pr.length) return null;
      const d = rnd(kn[0][1] - kn[0][0]), say = /rule is (add|subtract) (\d+)/i.exec(W); if (!d || !kn.every(p => near(p[1] - p[0], d)) || say && !near(d, (/add/i.test(say[1]) ? 1 : -1) * +say[2])) return null;
      const inp = ms[0][0] == null; if (ms.some(p => (p[0] == null) !== inp)) return null;
      const J = ms.map((p, i) => inp ? arc(p[1], rnd(p[1] - d), i) : arc(p[0], rnd(p[0] + d), i)), v = J.map(j => j.b), k = fn(Math.abs(d)), w = d > 0 ? `add ${k}` : `subtract ${k}`, go = b => b ? 'back' : 'on', dir = go(inp ? d > 0 : d < 0), what = inp ? 'input' : 'output'; if (!v.every(hit)) return null;
      const st = say ? [{ s: `The rule is {o:${w}}. ${inp ? `To find an input, jump ${dir} {o:${k}}.` : `Jump ${dir} {o:${k}} each time.`}`, J, n: 0, hi: { [J[0].a]: Y } }]
        : [{ s: `Look at ${kn[0][0]} and ${kn[0][1]}. Jump ${go(d < 0)} {o:${k}}.`, J: [arc(...kn[0])], hi: { [kn[0][0]]: Y, [kn[0][1]]: Y } }, { s: `Check ${kn[1][0]} and ${kn[1][1]}. Jump ${go(d < 0)} {o:${k}} again. The rule is {o:${w}}.`, J: [arc(...kn[1])], hi: { [kn[1][0]]: Y, [kn[1][1]]: Y } }];
      J.forEach((j, i) => st.push({ s: `The ${inp ? 'output' : 'input'} is ${j.a}. Start at {y:${j.a}}. Jump ${dir} {${i ? 'g' : 'o'}:${k}}.`, J: J.slice(0, i + 1), hi: { [j.a]: Y } }));
      return T(line(Math.min(...pr.flat().concat(v).filter(x => x != null)), Math.max(...pr.flat().concat(v).filter(x => x != null)), 1), st, { s: `${say ? '' : `The rule is {a:${w}}. `}${v.length > 1 ? `The missing ${what}s are {a:${v[0]}} and {a:${v[1]}}.` : `The missing ${what} is {a:${v[0]}}.`}`, why: inp ? `We undo the rule. The opposite of ${w} is ${d > 0 ? 'subtract' : 'add'} ${k}.` : `The same rule works for every pair.`, echo: `The rule is ${w}. ${J.map(j => `${j.a} ${j.b > j.a ? '+' : '−'} ${k} = {b:${j.b}}.`).slice(0, 1).join(' ')}`, J, hi: all(v, AN) }, { q: v });
    }
    /* start at 4, add 6: count on, then look at the numbers */
    if ((m = /start at (\d+)[.,] add (\d+)/i.exec(W)) && !/multiply/i.test(W)) {
      const a = +m[1], k = +m[2], nth = /the (\d+)(?:st|nd|rd|th) number will be (even|odd)/i.exec(W), inP = /will (\d+) be in/i.exec(W), ev = /ever get an (even|odd) number/i.exec(W), circ = /circle all the numbers in the pattern/i.test(W), dig = /units digits|ones digits/i.test(W), oe = /odd\W.*even/i.test(W) && !nth;
      const wants = ((An.replace(/^[^U]*Units:? /, '').match(/^\D*(\d(?:, \d)+)(?!\d)/) || [])[1] || '').split(',').length, n = nth ? +nth[1] : circ ? 0 : dig ? clamp(wants, 6, 8) : 6, lst = circ ? numsOf(W.slice(W.search(/in the pattern/i))) : [], top = circ ? Math.max(...lst) : 0, t = []; for (let v = a; circ ? v <= top : t.length < n; v += k) t.push(v); if (t.length < 4 || t.length > 9) return null;
      const J = t.slice(1).map((b, i) => arc(t[i], b)), od = v => v % 2 ? 'odd' : 'even', un = /units/i.test(W) ? 'units' : 'ones', D = t.map(v => v % 10), ad = (An.replace(/^[^U]*Units:? /, '').match(/^\D*(\d(?:, \d)+)(?!\d)/) || [])[1];
      const st = [{ s: `Start at {y:${a}}.`, J, n: 0, hi: { [a]: Y } }, { s: `Jump on {o:${k}} each time: ${t.slice(1).join(', ')}.`, J, hi: { [a]: Y } }]; let e = null, more = null;
      if (nth) { const ok = od(t[n - 1]) === nth[2].toLowerCase(), w = /^\W*(yes|no)/i.exec(An); if (!w || (w[1].toLowerCase() === 'yes') !== ok || !hit(t[n - 1])) return null; more = `Count the numbers. ${a} is the 1st number.`; e = { s: `The ${nth[1]}th number is {a:${t[n - 1]}}. It is ${od(t[n - 1])}. The answer is {a:${ok ? 'Yes' : 'No'}}.`, why: k % 2 ? 'Adding an odd number changes odd to even, and even to odd.' : 'Adding an even number keeps odd odd, and even even.', echo: `The ${nth[1]}th number is {b:${t[n - 1]}}.`, hi: { [t[n - 1]]: AN } }; }
      else if (inP || ev) { if (k % 2) return null; const ok = inP ? +inP[1] >= a && (+inP[1] - a) % k === 0 : od(a) === ev[1].toLowerCase(), w = /^\W*(yes|no)/i.exec(An); if (!w || (w[1].toLowerCase() === 'yes') !== ok || ok || inP && od(+inP[1]) === od(a)) return null; more = `Look at the numbers. They are all ${od(a)}.`; e = { s: `${inP ? `${inP[1]} is ${od(+inP[1])}, so it is not in the pattern` : `We never get an ${ev[1]} number`}. The answer is {a:No}.`, why: `${a} is ${od(a)}. Adding ${k} keeps it ${od(a)}.`, echo: `Every number is {b:${od(a)}}.`, hi: all(t, Y) }; }
      else if (circ) { const v = lst.filter(x => has(t, x)); if (!v.length || !v.every(hit) || lst.some(x => !has(t, x) && has(numsOf(An.split('(')[0]), x))) return null; more = `Look for ${andL(lst.map(String))} where we land.`; e = { s: `We land on ${v.map(x => `{a:${x}}`).join(', ')}.`, why: `Each number is ${k} more than the one before.`, echo: `${v.map(x => `{b:${x}}`).join(', ')} are in the pattern.`, hi: all(v, AN) }; }
      else if (oe) { const s = t.map(v => od(v)[0].toUpperCase()); if (!An.replace(/[^OE]/g, '').startsWith(s.join('').slice(0, 5))) return null; more = `Is each number odd or even? Look at the ones digit.`; e = { s: t.map((v, i) => `${v}: {a:${s[i]}}`).join(', ') + '.', why: k % 2 ? 'Adding an odd number changes odd to even, and even to odd.' : 'Adding an even number keeps it the same.', echo: k % 2 ? '{b:Odd, even, odd, even.}' : `All the numbers are {b:${od(a)}}.`, hi: all(t, AN) }; }
      else if (dig) { if (!ad) return null; const x = ad.replace(/\D/g, ''), y = D.join(''); if (!x.startsWith(y) && !y.startsWith(x)) return null; const L = D.slice(0, Math.max(4, Math.min(x.length, D.length))); more = `Look at the ${un} digit of each number.`; e = { s: `The ${un} digits are ${L.map(v => `{a:${v}}`).join(', ')}.`, why: `Each number is ${k} more than the one before.`, echo: `The ${un} digits: ${L.slice(0, 4).map(v => `{b:${v}}`).join(', ')}.`, hi: all(t.slice(0, L.length), AN) }; }
      if (!e) return null; st.push({ s: more, J, hi: all(t, Y) }); const pad = Math.max(1, Math.round((t[t.length - 1] - a) * .04)); return T({ from: Math.max(0, a - pad), to: t[t.length - 1] + pad, open: true }, st, Object.assign({ J }, e));
    }
    /* a bar on a scale, or circles in a picture graph: count in the scale to the number */
    { const s = /the scale counts in (\d+)s/i.exec(W), b = s && /\bbar for (\w+): (\d+)/i.exec(W), c = /1 circle stands for (\d+) (\w+)/i.exec(W), x = c && (/: (\d+) \w+ = □ circles/i.exec(W) || /circles for (\d+) \w+/i.exec(W)), k = b ? +s[1] : x ? +c[1] : 0, v = b ? +b[2] : x ? +x[1] : 0, n = v / k;
      if (k && isI(n) && n >= 2 && n <= 12 && hit(b ? v : n)) { const J = [...Array(n)].map((_, i) => arc(i * k, (i + 1) * k)), L = J.map(j => j.b); return T({ from: 0, to: Math.max(v + k, S0to(C)), step: k }, [{ s: b ? `The scale counts in {o:${k}s}. Start at {y:0}.` : `1 circle is {o:${k}} ${c[2]}. Start at {y:0}.`, J, n: 0, hi: { 0: Y } }, { s: `Count in ${k}s to ${v}: ${L.join(', ')}.`, J, hi: { 0: Y } }],
        b ? { s: `Stop at {a:${v}}. The bar is ${n} spaces tall.`, why: `${n} jumps of ${k} make ${v}.`, echo: `Count in ${k}s. Stop at {b:${v}}.`, J, hi: { [v]: AN } } : { s: `Count the jumps: {a:${n}}. We need {a:${n}} circles.`, why: `Every jump is the same size, so we count by ${k}s.`, echo: `${v} ÷ ${k} = {b:${n}}.`, J: J.map((j, i) => Object.assign({}, j, { t: String(i + 1) })), hi: { [v]: Y }, lb: 1 }); } }
    /* 25 minutes after 3:40 ; from 1:20 to 2:45 (minutes past the hour on the line) */
    if ((m = /(\d+) minutes after (\d+):(\d\d)/i.exec(W))) {
      const d = +m[1], h = +m[2], a = +m[3], b = a + d, h2 = h === 12 ? 1 : h + 1, two = x => String(x).padStart(2, '0'), v = b >= 60 ? `${h2}:${two(b - 60)}` : `${h}:${two(b)}`; if (b > 90 || d % 5 || a % 5 || !An.includes(v)) return null; const J = a < 60 && b > 60 ? [arc(a, 60, 0), arc(60, b, 1)] : [arc(a, b, 0)], c = J.length > 1;
      return T({ from: b > 60 ? Math.max(0, a - 5) : 0, to: Math.max(60, b + (b > 60 ? 5 : 0)), step: 5 }, [{ s: `${m[2]}:${m[3]} is {y:${a}} minutes after ${h}:00.`, J, n: 0, hi: { [a]: Y } }].concat(c ? [{ s: `Jump on {o:${60 - a}} minutes to 60. That is ${h2}:00.`, J, n: 1, hi: { [a]: Y } }, { s: `Jump on the last {g:${b - 60}} minutes.`, J, hi: { [a]: Y } }] : [{ s: `Jump on {o:${d}} minutes.`, J, hi: { [a]: Y } }]),
        { s: `We land ${c ? `${b - 60} minutes after ${h2}:00` : `on ${b}`}. The time is {a:${v}}.`, why: c ? `${60 - a} minutes and ${b - 60} minutes make ${d} minutes.` : b === 60 ? '60 minutes make 1 hour.' : `${a} + ${d} = ${b}.`, echo: `${d} minutes later is {b:${v}}.`, J, hi: { [b]: AN } }); }
    if ((m = /from (\d+):(\d\d) to (\d+):(\d\d)/i.exec(W)) && /how long|duration|how many minutes/i.test(W)) {
      const h = +m[3] - +m[1], a = +m[2], b = +m[4], d = b - a; if (h < 0 || h > 1 || d <= 0 || a % 5 || b % 5 || !hit(d) || h && !/hour/i.test(W)) return null; const J = [arc(a, b, 0)], h1 = `${+m[1] + 1}:${m[2]}`;
      return T({ from: 0, to: 60, step: 5 }, (h ? [{ s: `From ${m[1]}:${m[2]} to ${h1} is 1 hour. Now start at ${h1}.`, J, n: 0, hi: { [a]: Y } }] : []).concat([{ s: `Find {y:${a}} minutes and {y:${b}} minutes on the line.`, J, n: 0, hi: { [a]: Y, [b]: Y } }, { s: `Jump on from ${a} to ${b}. How long is it?`, J: [Object.assign({}, J[0], { t: '?' })], hi: { [a]: Y, [b]: Y } }]),
        { s: `${b} − ${a} = ${d}. It is ${h ? '{a:1 hour} and ' : ''}{a:${d} minutes}.`, why: 'The jump shows how much time goes by.', echo: `From ${a} to ${b} is {b:${d}} minutes.`, J, hi: { [a]: Y, [b]: Y } }); }
    /* 650 g + □ g = 1 kg */
    if ((m = /(\d+) (g|mL|cm) \+ □ \2 = 1 (kg|L|m)\b/.exec(W))) {
      const z = m[3] === 'm' ? 100 : 1000, a = +m[1], d = z - a, h = z / 10, mid = Math.ceil(a / h) * h, s = z / 20; if (d <= 0 || !hit(d) || a % s) return null; const J = mid > a && mid < z ? [arc(a, mid, 0), arc(mid, z, 1)] : [arc(a, z, 0)], lo = Math.max(0, Math.floor(a / h - 1) * h);
      return T({ from: lo, to: z, step: s }, [{ s: `1 ${m[3]} is {y:${fn(z)}} ${m[2]}. Start at {y:${a}} ${m[2]}.`, J, n: 0, hi: { [a]: Y, [z]: Y } }].concat(J.map((j, i) => ({ s: `${i ? 'Then jump' : 'Jump'} on {${i ? 'g' : 'o'}:${j.b - j.a}} to ${fn(j.b)}.`, J, n: i + 1, hi: { [a]: Y, [z]: Y } }))),
        { s: `${J.length > 1 ? `${J[0].b - a} + ${z - mid} = {a:${d}}. ` : ''}We need {a:${d} ${m[2]}} more.`, why: `${a} + ${d} = ${fn(z)}, and ${fn(z)} ${m[2]} is 1 ${m[3]}.`, echo: `${a} and {b:${d}} make ${fn(z)}.`, J, hi: { [a]: Y, [z]: Y } }); }
    if ((m = /how many more is (\d+) than (\d+)/i.exec(W))) { const z = +m[1], a = +m[2], d = z - a; if (d <= 0 || z > 30 || !hit(d)) return null; const J = [arc(a, z, 0)]; return T({ from: 0, to: Math.ceil((z + 1) / 5) * 5, step: 1 }, [{ s: `Find {y:${a}} and {y:${z}}.`, J, n: 0, hi: { [a]: Y, [z]: Y } }, { s: `Jump on from ${a} to ${z}. How long is it?`, J: [Object.assign({}, J[0], { t: '?' })], hi: { [a]: Y, [z]: Y } }], { s: `${z} − ${a} = {a:${d}}. ${z} is {a:${d}} more than ${a}.`, why: 'The jump shows the difference.', echo: `${z} is {b:${d}} more than ${a}.`, J, hi: { [a]: Y, [z]: Y } }); }
    /* 59 is to the left of 50 */
    if ((m = /(\d+) is (?:to the )?(left|right) of (\d+)/i.exec(W)) && /yes no|true false|right\?/i.test(W)) { const x = +m[1], y = +m[3], ok = (x < y) === /left/i.test(m[2]), w = /^\W*(yes|no|true|false)/i.exec(An); if (x === y || !w || /yes|true/i.test(w[1]) !== ok) return null; const J = [arc(y, x, 0)], lo = Math.floor(Math.min(x, y) / 10) * 10, hi = Math.ceil((Math.max(x, y) + 1) / 10) * 10, r = x > y ? 'right' : 'left'; if (hi - lo > 40) return null;
      return T({ from: lo, to: hi, step: 1 }, [{ s: `Find {y:${y}}.`, J, n: 0, hi: { [y]: Y } }, { s: `Find {y:${x}}. Jump ${x > y ? 'on' : 'back'} from ${y} to ${x}.`, J, hi: { [y]: Y, [x]: Y } }], { s: `${x} is to the ${r} of ${y}. The answer is {a:${w[1][0].toUpperCase() + w[1].slice(1).toLowerCase()}}.`, why: `${x} is ${x > y ? 'greater' : 'less'} than ${y}.`, echo: `${x} is to the {b:${r}}.`, J, hi: { [y]: Y, [x]: AN } }); }
    return null;
  }
  const S0to = C => Number.isFinite(+C.to) ? +C.to : 0;
  function more(C, P) {
    const Q = problem(); if (!Q) return null; const W = wordNums(Q.words), An = Q.ans, A = Q.A, S = def.init(Object.assign({}, C)), g = P.grade, pc = picOf(Q.el), wn = numsOf(W), hit = v => !A.length || has(A, v), mk = (k, o) => mkT(C, k, o, W);
    if (isRound(W) || /\b\d+ (?:more|less|fewer) than \d/i.test(W) && !/true or false/i.test(W)) return null;
    { const x = told(C, Q, W, P); if (x) return x; }
    const yn = /true or false|circle true|true false|\btrue\b.*\bfalse\b|yes no|yes or no|\bis \w+ (?:right|correct)|find the mistake|\bagree\b/i.test(W);
    // the word that answers a claim (null: it does not fit the lesson's answer)
    const word = ok => { const m = /^\W*(true|false|yes|no|agree|disagree)\b/i.exec(An); if (m) return /^(true|yes|agree)$/i.test(m[1]) === ok ? m[1][0].toUpperCase() + m[1].slice(1).toLowerCase() : null; return /mistake/i.test(W) ? '' : /agree/i.test(W) ? (ok ? 'Agree' : 'Disagree') : /\btrue\b/i.test(W) ? (ok ? 'True' : 'False') : ok ? 'Yes' : 'No'; };
    const quote = (/[“"]([^”"]+)[”"]/.exec(W) || [])[1] || W;
    const L = pc.lines.length === 1 ? pc.lines[0] : null;
    /* ---- the drawn number line */
    if (L) {
      const un = /^(kg|L|m)$/.test(L.un) ? L.un : '', m = un ? UN2[un][0] : 1, D = !un && L.st < 1 && !/\d\.\d/.test(An + W) && !/QR/.test(W) && Math.abs(1 / L.st - Math.round(1 / L.st)) < 1e-6 ? Math.round(1 / L.st) : 0, st = D ? 1 / D : rnd(L.st * m), X = v => rnd(v * m), a = X(L.a), b = X(L.b);
      const cfg = { k: C.k, from: a, to: b, labels: L.labels.map(X) }; if (D) cfg.den = D; else cfg.step = st; if (un) cfg.un = un; if (/\d\.\d0\b/.test(An) && !D && st < 1) cfg.decimals = 2;
      const snap = v => { const r = (v - a) / st, h = Math.round(r * 2) / 2; return Math.abs(r - h) < .07 ? rnd(a + h * st) : null; }, tick = v => { const r = (v - a) / st; return Math.abs(r - Math.round(r)) < 1e-6; };
      const uv = t => { const l = amts(t).filter(x => un && x.g === FAC[un][0]).map(x => x.v / FAC[un][1] * m); return l; }, Au = un ? uv(An) : [], okV = v => un ? !An || has(Au, v) || Au.length === 0 && (has(A, v) || /□ (?:kg|L|m) □ (?:g|mL|cm)/.test(W) && has(A, Math.floor(v / m)) && has(A, rnd(v % m))) : hit(v);
      const from = V => { const lo = Math.min(...V), k = cfg.labels.filter(v => v <= lo + 1e-9 && !has(V, v) && (!D || isI(v))); return k.length ? k[k.length - 1] : a; }, o1 = V => ({ from: from(V), dn: 1, st, nS: L.n }), far = (V, f) => (Math.max(...V) - f) / st;
      const claim = (/(?:says|says:).{0,60}?\b(?:on|to|at|is|shows) (\d[\d,.]*\d|\d)/i.exec(W) || [])[1], cl = claim ? pn(claim) * 1 : null;
      if (L.arrows.length && L.arrows.length <= 4) {
        const names = L.arrows.every(x => x.name), V = L.arrows.map(x => snap(X(x.v)));
        if (names && /match|write the letter|which letter/i.test(W)) {       // 28 is at C
          const am = un || !/QR/.test(W) ? null : amts(W).filter(x => x.g === 'qr').map(x => ({ v: x.v / 100, tx: x.tx })), it = am && am.length ? am : wn.filter((v, i) => wn.indexOf(v) === i && v >= a && v <= b).map(v => ({ v, tx: null })), al = L.arrows.map(x => ({ v: X(x.v), n: x.name })), pr = it.map(q => { const z = al.filter(x => Math.abs(x.v - q.v) <= Math.max(st * .3, (b - a) * .012)); return z.length === 1 ? { v: q.v, tx: q.tx, n: z[0].n } : null; });
          if (pr.length >= 2 && pr.length <= 4 && pr.every(Boolean) && new Set(pr.map(x => x.n)).size === pr.length && pr.every(x => !An || new RegExp(`\\b${x.n}\\b`).test(An))) { cfg.decimals = am && am.length ? undefined : cfg.decimals; if (cfg.decimals == null) delete cfg.decimals; return mk('match', { cfg, pr, st, marks: pr.map(x => ({ at: x.v, label: x.n })) }); }
          return null; }
        if (!names || L.arrows.length === 1) {
          if (V.some(v => v == null) || !/draw/i.test(W) === false) return null; const V2 = V.filter((v, i) => V.indexOf(v) === i).sort((x, y) => x - y), O = o1(V2); if (far(V2, O.from) > 14 || far(V2, O.from) <= 0 || V2.some(v => !tick(v)) && V2.length > 2) return null;
          if (/midpoint/i.test(W) && V2.length === 1 && near(V2[0], (a + b) / 2) && okV(V2[0]) && !yn && !D) return mk('half', { cfg: Object.assign({}, cfg, { labels: [a, V2[0], b] }), l: [a, b], h: V2[0], jumps: [{ a, b: V2[0] }, { a: V2[0], b }], hide: [V2[0]] });
          let tf = null; if (yn && V2.length === 1 && cl != null && !/interval/i.test(quote)) { const w = word(near(cl, V2[0])); if (w == null) return null; if (!near(cl, V2[0]) && An && !okV(V2[0])) return null; tf = { w, c: cl, ok: near(cl, V2[0]) }; } else if (yn) return null; else if (!V2.every(okV)) return null;
          return mk('read', Object.assign({ cfg, V: V2, say: V2.slice(), tf, arrow: 1, marks: V2.map(v => ({ at: v, show: '?' })) }, O)); }
        if (names && V.every(v => v != null && tick(v)) && !yn) { const V2 = V.slice().sort((x, y) => x - y), O = o1(V2); if (far(V2, O.from) > 14 || !V2.every(okV)) return null; return mk('read', Object.assign({ cfg, V: V2, say: V.slice(), arrow: 1, marks: V2.map(v => ({ at: v, show: '?' })) }, O)); }
        return null;
      }
      if (L.boxes.length && !/draw/i.test(W) && !yn && !L.xs.length) { const V = L.boxes.map(X).filter((v, i, l) => l.findIndex(z => near(z, v)) === i), O = o1(V); if (V.length <= 12 && far(V, O.from) <= 14 && far(V, O.from) > 0 && (V.every(okV) || V.length > 5 && okV(V[0]) && okV(V[V.length - 1]))) return mk('read', Object.assign({ cfg, V, say: V.slice(), box: 1, marks: V.map(v => ({ at: v, show: '?' })) }, O)); }
      if (L.xs.length) {                                         // a line plot
        const xs = L.xs.map(v => { const r = Math.round((v - a) / st); return rnd(a + r * st); }), u = (/\((inches|feet|kg|liters|cm|m|g|days)\)/.exec(rawOf(Q.el)) || [])[1] || ''; if (!D && !tick(1)) return null;
        const dd = rnd(xs[xs.length - 1] - xs[0]), bare = Object.assign({}, cfg); delete bare.labels;
        if (/difference between the (longest|heaviest|tallest|greatest)/i.test(W) && dd > 0 && hit(dd)) return mk('up', { cfg: bare, jumps: chain(xs[0], splitOf(xs[0], dd, 1, g, D), 1), d: dd, plot: [xs[0], xs[xs.length - 1]], u });
        let l = null; const fr = /in the (\d+\/\d+|\d+)[ -]/.exec(W); if (/find the total/i.test(W) && !/share|each/i.test(W)) l = fr ? xs.filter(v => near(v, pn(fr[1]))) : /all|total/i.test(W) ? xs : null;
        if (l && l.length >= 2 && l.length <= 8) { const T = rnd(l.reduce((p, q) => p + q, 0)); if (T <= 8 && hit(T)) return mk('total', { cfg: { k: C.k, from: 0, to: Math.ceil(T - 1e-9), den: D || 1 }, jumps: chain(0, l, 1), hide: [T], plotN: l.length, u }); }
        return null; }
      if (/each (?:interval|line|space|mark|jump)|intervals/i.test(W) && !/draw/i.test(W)) {
        const m1 = /each (?:interval|line|space|mark) is (?:worth )?(\d[\d,.]*)/i.exec(W), c1 = m1 ? pn(m1[1]) : null; if (yn && c1 != null && L.n <= 20) { const w = word(near(c1, st)); if (w != null) return mk('space', { cfg, n: L.n, tf: { w, c: c1, ok: near(c1, st) } }); return null; }
        const ci = /count the intervals from (\d+) to (\d+)/i.exec(W); if (ci && near(+ci[1], a) && near(+ci[2], b) && hit(L.n) && L.n <= 20) return mk('space', { cfg, n: L.n, cnt: 1 }); }
      if (/draw|show|mark|put|place/i.test(W) && !yn) {
        const t = W.replace(/each interval is.*$/i, ' '), all = un ? uv(t) : numsOf(t), V = all.filter((v, i) => all.findIndex(z => near(z, v)) === i && v >= a - 1e-9 && v <= b + 1e-9).sort((x, y) => x - y);
        const halfs = V.every(v => { const r = (v - a) / st * 2; return Math.abs(r - Math.round(r)) < 1e-6; }); if (V.length && V.length <= 3 && V.length === new Set(all).size && halfs && (V.every(tick) || V.every(v => !tick(v))) && V.some(v => v > a) && L.n <= 14) { const od = [...An.matchAll(/(\d+)(?:st|nd|rd|th) mark/g)].map(z => +z[1]); if (!od.length || V.length > 1 || near(a + od[0] * st, V[0])) return mk('place', Object.assign({ cfg, V }, { from: a, dn: 1, st, nS: L.n, box: 1 })); }
        return null; }
    }
    if (pc.clocks.length === 1 && S.a === 0 && S.z === 60 && near(st0(), 5) && !/draw|later|after|before|start|finish|minutes (?:from|until)/i.test(W)) { const k = pc.clocks[0], m = k.m, h = k.h, nh = h % 12 + 1, mm = String(m).padStart(2, '0'); if (m && m % 5 === 0 && (!An || new RegExp(`(?<!\\d)${h}:${mm}(?!\\d)|\\b${m} minutes past ${h}\\b|\\b${60 - m} minutes to ${nh}\\b`).test(An))) return mk('read', { cfg: { k: C.k, from: 0, to: 60, step: 5, labels: 'all' }, V: [m], say: [m], clk: { t: `${h}:${mm}`, to: / to /.test(An) || /minutes to/.test(W) ? `${60 - m} minutes to ${nh}` : '' }, marks: [{ at: m, show: '?' }], from: 0, dn: 1, st: 5, nS: 12 }); }
    function st0() { return stepOf(S); }
    /* ---- a drawn track with gaps, or a count with a mistake */
    { const ql = [...(quote + ' ').matchAll(/(\d[\d,]*(?:, ?\d[\d,]*){2,})/g)].map(m => m[1].split(/, /).map(pn)), says = yn && ql.length ? ql[0] : null, by = /count(?:s|ing)?(?: back)? in (\d+)s/i.exec(W);
      if (says && says.length >= 3 && says.length <= 9) { const d = rnd(by ? +by[1] * Math.sign(says[1] - says[0]) : says[1] - says[0]), i = says.findIndex((v, k) => k && !near(v - says[k - 1], d)); const w = d ? word(i < 0) : null; if (w != null && i !== 0 && d && Math.abs(d) <= 1000 && i > 1) { const v = says.slice(0, i), e = rnd(v[i - 1] + d); if (A.length && !has(A, e)) return null; const l = v.concat(e), J = chain(v[0], Array(i).fill(Math.abs(d)), Math.sign(d)), c = lineFor(C, S, l, J); if (c && !S.D) return mk('count', { cfg: c, L: v.map(x => ({ v: x })).concat({ v: e, q: true }), st: d, jumps: J, hide: [e], tf: { w, c: says[i] } }); } }
      if (pc.rows.length === 1 && !pc.rows[0].hd && !yn && !S.D) { const c = pc.rows[0].c, K = c.map((v, i) => [v, i]).filter(x => x[0] != null); if (c.length <= 12 && K.length >= 2 && K.length < c.length) { const d = rnd((K[1][0] - K[0][0]) / (K[1][1] - K[0][1])), v = c.map((x, i) => rnd(K[0][0] + (i - K[0][1]) * d)); if (d && K.every(([x, i]) => near(x, v[i])) && (v.every((x, i) => c[i] != null || hit(x)) || A.length && A.every(x => v.some((z, i) => c[i] == null && near(z, x)))) && (!by || near(+by[1], Math.abs(d))) && Math.min(...v) >= 0) { const J = chain(v[0], Array(v.length - 1).fill(Math.abs(d)), Math.sign(d)), cf = lineFor(C, S, v, J); if (cf) return mk('count', { cfg: cf, L: v.map((x, i) => c[i] == null ? { v: x, q: true } : { v: x }), st: d, jumps: J, hide: v.filter((x, i) => c[i] == null), dig: /(units|ones) digit/i.test(W) ? 1 : 0 }); } } } }
    /* ---- after, before */
    { const m = /(?:what|which) (?:number )?comes (?:just |right |next )?(after|before) (\d+)(?!\d|, )/i.exec(W); if (m && !/\b\d+, \d+/.test(W) && +m[2] <= 1000) { const n = +m[2], by = /count in (\d+)s/i.exec(W), k = by ? +by[1] : 1, v = /after/i.test(m[1]) ? n + k : n - k; if (hit(v) && v >= 0 && A.length < 3) { const c = lineFor(C, S.D ? def.init({ from: 0, to: 10, step: 1 }) : S, [n, v], [{ a: n, b: v }]); if (c) return mk('next', { cfg: c, n, v, k, w: m[1].toLowerCase(), jumps: [{ a: n, b: v }], hide: [v] }); } } }
    /* ---- change from QR 1 (or QR 2 to QR 10 in dirhams) */
    if (/change/i.test(W) && /\bpays?\b|\bgives?\b/i.test(W)) { const say0 = /[“"]/.exec(W), cut = say0 ? W.replace(/[“"][^”"]*[”"]/g, ' ') : W, q = amts(cut).filter(x => x.g === 'qr'), pay = q.filter(x => x.us[0] === 'QR' && x.v % 100 === 0), cost = q.filter(x => x.us[0] === 'dh'); const c2 = cost.filter((x, i) => cost.findIndex(z => z.v === x.v) === i);
      if (pay.length === 1 && c2.length >= 1 && c2.length <= 2 && pay[0].v <= 200) { const T = pay[0].v, l = c2.map(x => x.v), r = T - l.reduce((p, z) => p + z, 0); if (r > 0 && hit(r)) { const cm = say0 && amts(quote).filter(x => x.g === 'qr')[0]; let tf = null; if (yn) { if (!cm) return null; const w = word(cm.v === r); if (w == null) return null; tf = { w, c: cm.v, ok: cm.v === r }; } const J = chain(0, l.concat(r), 1); return mk('part', { cfg: { k: C.k, from: 0, to: T, step: 10, labels: 'all' }, jumps: J, q: l.length, d: r, chg: 1, tf }); } } }
    /* ---- 26 = 20 + □ */
    { const ms = [...W.matchAll(/(?<![\d+−×÷] ?)(\d[\d,.]*) = ((?:\d[\d,.]*|□)(?: ?\+ ?(?:\d[\d,.]*|□))+)(?! ?[×÷−+/])/g)], m = ms.length === 1 && ms[0]; if (m && !yn && !S.D) { const N = pn(m[1]), p = m[2].split('+').map(x => x.trim()), i = p.indexOf('□'); if (p.length <= 3 && i >= 0 && p.lastIndexOf('□') === i) { const k = p.map(x => x === '□' ? 0 : pn(x)), r = rnd(N - k.reduce((x, y) => x + y, 0)); k[i] = r; if (r > 0 && hit(r) && (A.length < 2 || p.length < 3) && k.every(x => x / N > .06)) { const c = lineFor(C, S, [0, N], chain(0, k, 1)); if (c) return mk('part', { cfg: c, jumps: chain(0, k, 1), q: i, d: r, eqn: 1 }); } } } }
    /* ---- two sums with the same start, or the same jump: which is greater? */
    { const N = '(\\d{1,3}(?:,\\d{3})+|\\d+(?:\\.\\d+)?)', O = ' ?([+−]) ?', m = [...W.matchAll(new RegExp(`(?<![\\d.,])(?<![×÷+−] ?)${N}${O}${N}(?!\\d|,\\d| ?[+−×÷])`, 'g'))].map(z => ({ a: pn(z[1]), o: z[2], b: pn(z[3]), t: `${z[1]} ${z[2]} ${z[3]}` }));
      if (m.length === 2 && /greater|<|>|less|compare/i.test(W) && m[0].o === m[1].o && !S.D) { const [p, q] = m, up = p.o === '+', r = z => rnd(up ? z.a + z.b : z.a - z.b), rp = r(p), rq = r(q), sa = near(p.a, q.a), sb = near(p.b, q.b), sy = rp > rq ? '>' : '<', sm = (An.match(/[<>=]/) || [])[0] || (/^\W*greater\b(?!.*\d)/i.test(An) ? '>' : /^\W*less\b(?!.*\d)/i.test(An) ? '<' : null), win = /less|smaller/i.test(W) && !/greater/i.test(W) ? (rp < rq ? p : q) : rp > rq ? p : q; let tf = null; const cl2 = new RegExp(`${m[0].t.replace(/[+]/g, '\\+')} (?:is|=) ?(greater|less|more)?`).exec(W);
        if ((sa || sb) && !near(rp, rq) && rp >= 0 && rq >= 0) { if (yn) { const c = cl2 && cl2[1] ? (/less/i.test(cl2[1]) ? '<' : '>') : null; if (!c) return null; const w = word(c === sy); if (w == null) return null; tf = { w }; } else if (sm ? sm !== sy : An && !plainT(An).includes(win.t)) return null;
          const lo = Math.min(p.a, q.a, rp, rq), hi = Math.max(p.a, q.a, rp, rq), pad = (hi - lo) * .06, e = rnd(Math.abs(rp - rq));
          // two landings side by side (651 − 286 and 651 − 283): only that part of the line, with the few more to jump
          if (sa && e < (hi - lo) * .12 && isI(rp) && isI(rq)) { const s0 = p.b < q.b ? p : q, l0 = p.b < q.b ? rp : rq, l1 = p.b < q.b ? rq : rp, st = e <= 5 ? 1 : 0, g = st ? 3 : Math.max(1, Math.round(e / 2)); return mk('cmpsum', { cfg: Object.assign({ k: C.k, from: Math.max(0, Math.min(rp, rq) - g), to: Math.max(rp, rq) + g }, st ? { step: 1 } : { open: true }), p, q, rp, rq, sa, sy, tf, e, s0, l0, l1, win: /greater\?|greater answer|which|circle/i.test(W) && !sm && !tf ? win.t : '', jumps: [{ a: l0, b: l1, t: `${p.o}${e}` }] }); }
          return mk('cmpsum', { cfg: { k: C.k, from: Math.max(0, Math.floor(lo - pad)), to: Math.ceil(hi + pad), open: true }, p, q, rp, rq, sa, sy, tf, win: /greater\?|greater answer|which|circle/i.test(W) && !sm && !tf ? win.t : '', jumps: [{ a: p.a, b: rp, t: `${p.o}${p.b.toLocaleString('en-US')}` }, { a: q.a, b: rq, t: `${q.o}${q.b.toLocaleString('en-US')}` }] }); } } }
    /* ---- order and compare: amounts with units, letters, true or false */
    { const R = rawOf(Q.el), cmp = /order|<|>|compare|warmer|warmest|colder|coldest|greatest|greater|longest|longer|shortest|shorter|heavi|lighte|smallest|least|more than|less than|\bmore\b|\bwins\b|faster/i.test(W) || /^\W*[\d,./ ]+ ?[<>] ?[\d,./ ]+/.test(An); if (!cmp || /how (?:much|many)|difference|altogether|in all|[+−×÷]|%|\bdigit|worth|estimate|about/i.test(W)) return null;
      let it = amts(R), num = false; if (it.length < 2) { const N2 = numsOf(W); num = true; it = [...wordsFr(plainT(W)).matchAll(new RegExp(NT, 'g'))].map(m => ({ L: '', g: 'n', v: rnd(pn(m[0])), tx: m[0], us: ['n'] })); void N2; }
      if (new Set(it.map(x => x.g)).size !== 1 || it.some(x => !Number.isFinite(x.v))) return null;
      { let p0 = 0; it.forEach(x => { const i = R.indexOf(x.tx, p0); if (i < 0) return; const b = R.slice(p0, i), m = /((?:Class )?[A-Z0-9][A-Za-z0-9]*) (?:has|had|saves|saved|is|walks|jumps|runs|runs it|runs a race|swims)(?: in| for)? ?$/.exec(b); if (m) x.who = m[1].replace(/^Class /, ''); p0 = i + x.tx.length; }); }
      const who = it.length === 2 && it.every(x => x.who) && it[0].who !== it[1].who; if (who) it.forEach(x => { x.L = ''; });
      const let1 = it.every(x => x.L), un1 = [...new Set(it.flatMap(x => x.us))], big = un1.sort((x, y) => (FAC[y] || [0, 1])[1] - (FAC[x] || [0, 1])[1])[0], sml = un1[un1.length - 1], F0 = num ? 1 : FAC[sml] ? FAC[sml][1] : 1;
      const uniq = it.filter((x, i) => it.findIndex(z => near(z.v, x.v) && z.L === x.L && z.tx === x.tx) === i); it = uniq; if (it.length < 2 || it.length > 5 || new Set(it.map(x => x.v)).size !== it.length) return null;
      const V = it.map(x => rnd(x.v / F0)), up = V.slice().sort((x, y) => x - y), span = up[up.length - 1] - up[0], fr = it.map(x => (/\/(\d+)/.exec(x.tx) || [])[1]).filter(Boolean), D = num && fr.length ? +fr[0] : 0; if (D && (D > 12 || fr.some(x => +x !== D) || span > 6)) return null;
      const nmA = num ? numsOf(An) : amts(An).map(x => rnd(x.v / F0)), seqA = let1 ? (An.match(/(?<![A-Za-z])[A-F](?![A-Za-z])/g) || []) : nmA, same = l => l.every((x, i) => let1 ? it[V.indexOf(x)].L === seqA[i] : near(x, seqA[i])) && seqA.length >= l.length;
      let ask = null, N = null, ok = null, tf = null, whoW = null; const w0 = (/(?:start with the|from) (\w+)|\b(ascending|descending)\b/i.exec(W) || []).slice(1).find(Boolean) || '';
      if (yn && it.length === 2) { const t = plainT(quote), ig = /([<>])/.exec(t), wd = /\b(longer|greater|more|heavier|bigger|taller|shorter|less|lighter|smaller|fewer)\b/i.exec(t); if (!ig && !wd) return null; const c = ig ? ig[1] : /longer|greater|more|heavier|bigger|taller/i.test(wd[1]) ? '>' : '<', sy = V[0] < V[1] ? '<' : '>', w = word(c === sy); if (w == null) return null; ask = sy; tf = { w }; }
      else if (yn) return null;
      else if (/order/i.test(W)) { const u = /shortest|smallest|least|lightest|lowest|ascending|fastest/i.test(w0), d = /longest|greatest|largest|heaviest|highest|biggest|descending/i.test(w0); if (!u && !d) return null; const l = u ? up : up.slice().reverse(), bareA = !num && !let1 && !amts(An).length ? numsOf(An) : null; /* boxes with the unit printed after them: 8, 7, 60 */ if (An && !(bareA ? bareA.length === l.length && l.every((x, i) => near(numsOf(it[V.indexOf(x)].tx)[0], bareA[i])) : same(l))) return null; ask = u ? 'up' : 'down'; }
      else if (it.length === 2 && (/<|>/.test(W) || /^\W*[<>]/.test(An) || /compare/i.test(W) && /[<>]/.test(An) || /[\d] ?[<>]/.test(An))) { const sy = V[0] < V[1] ? '<' : '>', sm = (An.match(/[<>=]/) || [])[0]; if (sm && sm !== sy || !sm && An) return null; ask = sy; }
      else { const m = /(longer|greater|more|heavier|bigger|taller|shorter|less|lighter|smaller) than/i.exec(W); if (m && it.length >= 3 && /circle|which|colou?r/i.test(W) && !/half/i.test(W)) { const am = num ? numsOf(W.slice(m.index)) : amts(W.slice(m.index)).map(x => rnd(x.v / F0)); N = am[0]; const gr = /longer|greater|more|heavier|bigger|taller/i.test(m[1]); if (N == null || !has(V, N)) return null; ok = V.filter(v => gr ? v > N + 1e-9 : v < N - 1e-9); if (!ok.length || ok.length === V.length - 0 || An && !(let1 ? 0 : ok.every(v => has(nmA, v)) && nmA.every(v => has(ok, v)))) return null; ask = gr ? 'over' : 'under'; }
        else { const gr = /greatest|longest|heaviest|most|greater|longer|warmer|warmest|\bmore\b/i.test(W), le = /smallest|colder|coldest|shortest|lightest|least|fewest|shorter|\bless\b|faster|wins/i.test(W); if (gr === le || /both|same/i.test(An) || m) return null; const v = gr ? up[up.length - 1] : up[0], x = it[V.indexOf(v)]; if (An && !(let1 ? seqA[0] === x.L : plainT(An).replace(/^[a-d]\) /, '').startsWith(x.tx) || nmA.length === 1 && near(nmA[0], v) || who && new RegExp(`^(?:Class )?${x.who}\\b`).test(An) || who && new RegExp(`${x.who} (?:has more|is|wins)`).test(An))) return null; ask = gr ? 'max' : 'min'; whoW = who ? { n: x.who, w: /wins/i.test(W) ? 'wins' : ((/\b(faster|older|younger|taller|longer|shorter|heavier|lighter|more|less)\b/i.exec(W) || [])[1] || 'more').toLowerCase() } : null; } }
      const un = !num && (big === 'QR' || sml === 'dh') ? 'QR' : null, mixed = !num && un1.length > 1 && !un, whole = un && it.every(x => Math.floor(x.v / 100) === Math.floor(it[0].v / 100)) ? Math.floor(it[0].v / 100) : null; let cfg;
      if (D) cfg = { k: C.k, from: Math.floor(up[0] + 1e-9), to: Math.ceil(up[up.length - 1] - 1e-9), den: D }; else if (whole != null) cfg = { k: C.k, from: whole * 100, to: (whole + 1) * 100, step: 10, labels: 'ends', un }; else { const own = num && !S.D && !S.open && up[0] >= S.a - 1e-9 && up[up.length - 1] <= S.z + 1e-9 && up.every((x, i) => !i || (x - up[i - 1]) / (S.z - S.a) > .018); cfg = own ? Object.assign({}, C) : { k: C.k, from: Math.max(0, rnd(up[0] - span * .15)), to: rnd(up[up.length - 1] + span * .15), open: true }; if (!own && un) cfg.un = un; }
      if (up.some((x, i) => i && (x - up[i - 1]) / (cfg.to - cfg.from || 1) < .012)) return null;
      const lab = i => it[i].tx, note = mixed ? `Use ${({ second: 'seconds', minute: 'minutes', hour: 'hours', day: 'days' })[sml] || sml} for all: ${it.filter(x => x.us[0] !== sml).map(x => `${x.tx} = ${rnd(x.v / F0).toLocaleString('en-US')} ${({ second: 'seconds', minute: 'minutes', hour: 'hours', day: 'days' })[sml] || sml}`).join(', ')}.` : whole != null && it.length === 2 ? `Both have QR ${whole}. Look at the dirhams: ${it.map(x => `${x.v % 100} dh`).join(' and ')}.` : un && it.length > 1 && it.some(x => x.us.length > 1) ? 'Look at the riyals first. Then look at the dirhams.' : '';
      return mk('order', { cfg, V, ask, N, whoW, ok: ok && ok.sort((x, y) => x - y), tf, tx: num && !D ? null : it.map((x, i) => lab(i)), nm: let1 ? it.map(x => x.L) : null, note, names: num && !D && !who && !let1 || D && !who && !let1 ? null : Object.fromEntries(it.map((x, i) => [key(V[i]), who ? `${x.who}: ${x.tx}` : let1 ? `${x.L}: ${x.tx}` : x.tx])), marks: V.slice() }); }
  }
  // rounding (46,382 to the nearest 1,000): find it, the two numbers it is between, halfway, then hop to the nearer one
  const PLACE = { ten: 10, tens: 10, hundred: 100, hundreds: 100, thousand: 1000, thousands: 1000, 'ten thousand': 1e4, 'hundred thousand': 1e5, whole: 1, 'whole number': 1, one: 1, ones: 1, tenth: 0.1, tenths: 0.1, hundredth: 0.01, hundredths: 0.01 };
  function roundDemo(S0, P, F) {
    const t = P.text.replace(/\s+/g, ' '), m = t.match(/nearest\s+(\d[\d,]*(?:\.\d+)?|ten thousand|hundred thousand|whole number|[a-z]+)/i);
    if (!m && S0.half == null) return null;
    // "Round 270." on a rounding line (its halfway marked): the place is the line's span
    const pl = !m ? S0.z - S0.a : /^\d/.test(m[1]) ? parseNum(m[1]) : PLACE[m[1].toLowerCase()];
    if (!(pl > 0)) return null;
    const near = v => Math.abs(v / pl - Math.round(v / pl)) < 1e-6, fx = v => +v.toFixed(6);
    // the number to round: a mark that is not a multiple of the place or its half (46,500 is the halfway dot)
    const mk = (S0.marks || []).map((x, i) => Object.assign({ i }, x)).filter(x => !x.q && !near(x.v) && !near(x.v * 2));
    // "Round 8.5": the number is the halfway point itself
    if (!mk.length) { const n = /\bround (\d[\d,]*(?:\.\d+)?)/i.exec(t), i = n ? (S0.marks || []).findIndex(x => near(x.v * 2) && !near(x.v) && Math.abs(x.v - parseNum(n[1])) < 1e-6) : -1; if (i >= 0) mk.push(Object.assign({ i }, S0.marks[i])); }
    if (mk.length !== 1) return null;
    const tf = /true or false|true false/i.test(t) && /^\W*(true|false)\b/i.exec((problem() || {}).ans || '');
    const v = mk[0].v, lo = fx(Math.floor(v / pl + 1e-9) * pl), hi = fx(lo + pl), half = fx(lo + pl / 2), up = v >= half - 1e-9, r = up ? hi : lo;
    if (lo < S0.a - 1e-9 || hi > S0.z + 1e-9) return null;
    F = x => +(+x).toFixed(6) === 0 ? '0' : (+x).toLocaleString('en-US', { maximumFractionDigits: 6 }).replace('-', '−');   // every number in full: 6.97 rounds to 7, not "7.0 rounds to 7.0"
    const exact = Math.abs(v - half) < 1e-9;
    const hm = (S0.marks || []).findIndex(x => Math.abs(x.v - half) < 1e-9);
    const steps = [
      { say: `Find ${SP('y', F(v))} on the line.`, run: S => { S.col = Object.assign({}, S.col, { ['m' + mk[0].i]: C_Y }); S.names = Object.assign({}, S.names, { [key(lo)]: F(lo), [key(hi)]: F(hi) }); } },
      { say: `It is between ${SP('o', F(lo))} and ${SP('o', F(hi))}.`, run: S => { S.col['v' + key(lo)] = C_P[0]; S.col['v' + key(hi)] = C_P[0]; S.flip = Object.assign({}, S.flip); [lo, hi].forEach(x => { if (S.hide) delete S.hide[key(x)]; }); } },
      { say: `Halfway is ${SP('g', F(half))}.`, run: S => { S.col['v' + key(half)] = C_P[1]; if (hm >= 0) S.col['m' + hm] = C_P[1]; S.marker = half; } },
      { say: exact ? `${F(v)} is exactly halfway. We round up to ${SP('a', F(r))}.` : `${F(v)} is ${up ? 'after' : 'before'} halfway. It is closer to ${SP('a', F(r))}.`,
        run: S => { S.jumps = [{ a: v, b: r, t: '' }]; S.shown = 1; S.col['j0'] = C_A; S.col['v' + key(r)] = C_A; }, anim: c => hopJ(c, [0]) },
      { say: `So ${F(v)} rounds to ${SP('a', F(r))}.${tf ? ` The answer is ${SP('a', tf[1][0].toUpperCase() + tf[1].slice(1).toLowerCase())}.` : ''}` + TK.EQ.end(exact ? 'It is the same distance to both. Halfway rounds up.' : `${F(v)} is nearer to ${F(r)} than to ${F(up ? lo : hi)}.`, exact ? `Halfway rounds up. The answer is <b>${F(r)}</b>.` : `${up ? 'Past' : 'Before'} halfway: the nearest is <b>${F(r)}</b>.`), run: S => { S.col['v' + key(r)] = C_A; } },
    ];
    return { eq: null, steps };
  }
  /* a number and halfway (Tim's gap list, 23 Dec: "Is 38 closer to 30 or 40?", "Where does 43 go? left or right of 45", "Which
     arrow shows 18?"): the ends, halfway, which side the number is on, then where it goes. place: { v, m: 'near' | 'side' | 'put' | 'arrow' } */
  // numbers below zero on the line: put them all on it, then read it (order, the smallest, < or >, how far apart)
  function belowDemo(S0) {
    const { m, vs } = S0.place, F = v => String(v).replace('-', '−'), L = vs.slice().sort((x, y) => x - y), lo = L[0], hi = L[L.length - 1], n = L.length; if (n < 2 || lo >= 0 && m !== 'diff' || hi - lo > 24 || L.some(v => v < S0.a || v > S0.z)) return null;
    const on = (S, C) => { S.hide = {}; S.marks = []; S.jumps = []; S.shown = 0; S.marker = null; S.col = { ['v' + key(0)]: C_P[1] }; L.forEach(v => { S.col['v' + key(v)] = C[v] || C_Y; }); }, all = {}, neg = L.filter(v => v < 0), dn = m === 'down', R = dn ? L.slice().reverse() : L, W = R.map(F), T = [];
    const j = (a, b, t) => ({ a, b, t });
    T.push({ say: `Find ${SP('g', '0')} first. Numbers below 0 are on the left of 0.`, run: S => { S.hide = {}; S.marks = []; S.col = { ['v' + key(0)]: C_P[1] }; S.marker = 0; } });
    T.push({ say: `Find each number: ${vs.map(v => SP('y', F(v))).join(', ')}.`, run: S => on(S, all) });
    if (m === 'diff') { const J = lo < 0 && hi > 0 ? [j(lo, 0, F(-lo)), j(0, hi, F(hi))] : [j(lo, hi, F(hi - lo))], d = hi - lo;
      T.push({ say: J.length > 1 ? `Jump from ${F(lo)} to 0: ${SP('o', F(-lo))}. Jump from 0 to ${F(hi)}: ${SP('g', F(hi))}. ${F(-lo)} + ${F(hi)} = ${SP('a', F(d))}. The difference is ${SP('a', F(d))}.` : `Jump from ${F(lo)} to ${F(hi)}. The difference is ${SP('a', F(d))}.`, run: S => { on(S, all); S.jumps = J; S.shown = J.length; J.forEach((x, i) => { S.col['j' + i] = C_P[i]; }); }, anim: c => hopJ(c, J.map((x, i) => i)), why: 'The difference is how far apart the numbers are.', ec: `From <b>${F(lo)}</b> to <b>${F(hi)}</b> is <b>${F(d)}</b> jumps.` }); }
    else if (m === 'high') T.push({ say: `Look for the number furthest to the right. The greatest is ${SP('a', F(hi))}.`, run: S => { on(S, { [hi]: C_A }); S.marker = hi; }, why: `Numbers get greater as we go right.`, ec: `Furthest right is greatest: <b>${F(hi)}</b>.` });
    else if (m === 'low') T.push({ say: `Look for the number furthest to the left. The smallest is ${SP('a', F(lo))}.`, run: S => { on(S, { [lo]: C_A }); S.marker = lo; }, why: `Numbers get smaller as we go left.`, ec: `Furthest left is smallest: <b>${F(lo)}</b>.` });
    else if (m === 'cmp') { const [a, b] = vs; T.push({ say: `${F(hi)} is further to the right, so it is greater. ${F(a)} ${SP('a', a < b ? '&lt;' : '&gt;')} ${F(b)}. ${SP('a', F(hi))} is greater.`, run: S => { on(S, { [hi]: C_A }); S.marker = hi; }, why: 'Numbers get greater as we go right.', ec: `<b>${F(hi)}</b> is greater than <b>${F(lo)}</b>.` }); }
    else T.push({ say: `Read the numbers from ${dn ? 'right to left' : 'left to right'}: ${W.map(x => SP('a', x)).join(', ')}.`, run: S => { const C = {}; L.forEach(v => { C[v] = C_A; }); on(S, C); S.marker = R[0]; }, why: dn ? 'Numbers get smaller as we go left.' : 'Numbers get greater as we go right.', ec: dn ? 'The greatest is furthest right.' : 'The smallest is furthest left.' });
    const z = T[T.length - 1]; z.say += TK.EQ.end(z.why, z.ec); void neg;
    return { eq: null, steps: T };
  }
  // one jump that starts, ends or passes below zero: −7 + 3, 0 − 1, −2 + 6. place: { hop: [start, change], m: 'hop' }
  function hopDemo(S0) {
    const [a, d] = S0.place.hop, z = a + d, F = v => String(v).replace('-', '−'), on = d > 0; if (![a, z].every(v => v >= S0.a && v <= S0.z) || !d || Math.abs(d) > 20) return null;
    const base = S => { S.hide = {}; S.marks = []; S.jumps = []; S.shown = 0; S.col = { ['v' + key(a)]: C_Y }; S.marker = a; }, n = Math.abs(d), ones = n === 1 ? '1 space' : `${n} spaces`;
    const steps = [
      { say: `Start at ${SP('y', F(a))}.`, run: base },
      { say: `${on ? 'Add' : 'Take away'} ${SP('o', n)}. Go ${on ? 'right' : 'left'} ${ones}.`, run: S => { base(S); S.jumps = [{ a, b: z, t: `${on ? '+' : '−'}${n}` }]; S.shown = 1; S.col.j0 = C_P[0]; S.marker = null; }, anim: c => hopJ(c, [0]) },
      { say: `We land on ${SP('a', F(z))}. So ${F(a)} ${on ? '+' : '−'} ${n} = ${SP('a', F(z))}.` + TK.EQ.end(on ? 'Numbers get greater as we go right.' : 'Numbers get smaller as we go left.', `Start at <b>${F(a)}</b>. Go ${on ? 'right' : 'left'} <b>${n}</b>. Land on <b>${F(z)}</b>.`),
        run: S => { base(S); S.jumps = [{ a, b: z, t: `${on ? '+' : '−'}${n}` }]; S.shown = 1; S.col.j0 = C_P[0]; S.col['v' + key(z)] = C_A; S.marker = z; } },
    ];
    return { eq: null, steps };
  }
  function placeDemo(S0) {
    if (S0.place.hop) return hopDemo(S0);
    if (S0.place.vs) return belowDemo(S0);
    const { v, m } = S0.place, a = S0.a, z = S0.z, h = +((a + z) / 2).toFixed(6), lo = v < h - 1e-9, eq = Math.abs(v - h) < 1e-9, F = x => (+(+x).toFixed(6)).toLocaleString('en-US', { maximumFractionDigits: 6 }).replace('-', '−');
    if (!(v >= a && v <= z)) return null;
    const near = lo ? a : z, d = +Math.abs(v - (m === 'near' ? near : h)).toFixed(6), nm = (S, x) => { S.names = Object.assign({}, S.names, { [key(x)]: F(x) }); if (S.hide) delete S.hide[key(x)]; };
    const quarter = Math.abs(v - near) < (z - a) / 8 ? `very close to ${F(near)}` : Math.abs(v - h) < (z - a) / 8 ? `just ${lo ? 'before' : 'after'} halfway` : `${lo ? 'before' : 'after'} halfway, between ${F(Math.min(h, near))} and ${F(Math.max(h, near))}`;
    if (m === 'near' && !d) return null;      // the number stands on a mark: nothing is closer
    const steps = [
      { say: `The line goes from ${SP('o', F(a))} to ${SP('o', F(z))}.`, run: S => { S.marks = []; [a, z].forEach(x => { nm(S, x); S.col['v' + key(x)] = C_P[0]; }); } },
      { say: `Halfway is ${SP('g', F(h))}.`, run: S => { nm(S, h); S.col['v' + key(h)] = C_P[1]; S.marker = h; } },
      { say: eq ? `${SP('y', F(v))} is halfway.` : m === 'arrow' ? `The arrow is ${SP('g', (lo ? 'before' : 'after') + ' halfway')}.` : `${SP('y', F(v))} is ${lo ? 'less' : 'greater'} than ${F(h)}. It is ${SP('g', (lo ? 'left' : 'right') + ' of halfway')}.`,
        run: S => { if (m !== 'arrow' && !eq) { nm(S, v); S.col['v' + key(v)] = C_Y; } S.marker = v; } },
    ];
    const say = m === 'near' ? (eq ? 'It is the same distance to both ends.' : `${F(v)} is only ${F(d)} from ${F(near)}. It is closer to ${SP('a', F(near))}.`)
      : m === 'side' ? `So ${F(v)} goes to the ${SP('a', lo ? 'left' : 'right')} of ${F(h)}.`
      : m === 'arrow' ? `It is ${quarter}. The number is about ${SP('a', F(v))}.` : eq ? `So ${SP('a', F(v))} goes in the middle.` : `It is ${F(d)} ${lo ? 'before' : 'after'} halfway. So ${SP('a', F(v))} goes here: ${quarter}.`;
    steps.push({ say: say + TK.EQ.end(m === 'near' ? 'The shorter jump shows the closer number.' : 'Halfway helps us find the place.', m === 'near' ? (eq ? `<b>${F(v)}</b> is halfway.` : `<b>${F(v)}</b> is closer to <b>${F(near)}</b>.`) : `Find halfway. Then find <b>${F(v)}</b>.`),
      run: S => { nm(S, v); S.marker = v; S.col['v' + key(v)] = C_A; if (!eq) { S.jumps = [{ a: m === 'near' ? v : h, b: m === 'near' ? near : v, t: F(d) }]; S.shown = 1; S.col.j0 = C_A; } }, anim: eq ? null : c => hopJ(c, [0]) });
    return { eq: null, steps };
  }
  /* ---- the steps. Each step is a whole picture: { J: [{ a, b, t, c }], n: jumps on show, at: the marker, hi: { value: color },
     w: numbers shown that start as "?" } ; what is new since the step before moves (the ball hops along each new jump). */
  const Yy = x => SP('y', x), Aa = x => SP('a', x), Bb = x => `<b>${esc(x)}</b>`;
  const andL = l => l.length < 3 ? l.join(' and ') : l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1];
  const sgn = o => o === '-' ? '−' : o;
  function put(S, V) {
    if (V.J) { S.jumps = V.J.map(j => ({ a: j.a, b: j.b, t: j.t == null ? '' : j.t, ans: j.ans == null ? null : j.ans })); S.shown = V.n == null ? V.J.length : V.n; }
    S.marker = V.at == null ? null : V.at; S.col = {}; S.rev = {}; S.quiet = !!V.quiet;
    (V.J || []).forEach((j, i) => { if (j.c && i < S.shown) S.col['j' + i] = j.c; });
    Object.entries(V.hi || {}).forEach(([v, c]) => { S.col['v' + key(+v)] = c; }); Object.entries(V.mc || {}).forEach(([i, c]) => { S.col['m' + i] = c; });
    (V.w || []).forEach(v => { S.rev['v' + key(v)] = true; S.marks.forEach((m, i) => { if (m.q && near(m.v, v)) S.rev['m' + i] = true; }); });
  }
  // the new part of a step moves: labels and colored numbers come in, the ball hops along each new jump, the answer last
  function go(ctx, V, was, last) {
    const M = window.AwsajMotion, svg = ctx.svg(), box = ctx.v.box; if (!M || !svg) return null;
    const q = M.seq(svg), N = V.J ? (V.n == null ? V.J.length : V.n) : 0, same = was && was.J && V.J && V.J.slice(0, was.J.length).every((j, i) => was.J[i] && near(j.a, was.J[i].a) && near(j.b, was.J[i].b)), n0 = same ? Math.min(N, was.n == null ? was.J.length : was.n) : 0;
    const num = v => box.querySelector(`.nl-num[data-tick="${key(+v)}"]`), late = [];
    Object.entries(V.hi || {}).forEach(([v, c]) => { if (was && was.hi && was.hi[v] === c) return; const e = num(v), r = e && e.querySelector('.wy-cf'); if (r) (c === C_A ? late : late.first = late.first || []).push(r); });
    if (last) { box.querySelectorAll('.nl-lab').forEach(e => { if (/blue/.test(e.getAttribute('style') || '')) late.push(e); }); box.querySelectorAll('.abox, .atxt').forEach(e => { if (!e.closest('.nl-lab')) late.push(e); }); }
    if (late.first) q.fade(late.first);
    if (V.mk0) q.appear([...box.querySelectorAll('.nl-mk')], { gap: 500 });
    { const mk = V.mk0 || N > n0 ? [] : Object.keys(V.mc || {}).filter(k => !(was && was.mc && was.mc[k] === V.mc[k])).map(k => box.querySelector(`.nl-mk[data-mark="${k}"]`)).filter(Boolean); if (mk.length) q.appear(mk, { gap: 250 }); }
    let i = n0; while (i < N) { const c = V.J[i].c, g = []; while (i < N && V.J[i].c === c) g.push(i++); const E = g.map(k => box.querySelector(`.nl-jump[data-jump="${k}"]`)).filter(Boolean);
      q.hop(E.map(e => e.querySelector('.nl-arc')), { fill: c, r: 11, show: E.map(e => [...e.querySelectorAll('.nl-head, text, [data-q]')]) }); }
    if (last && n0 === N && V.lb) q.appear([...box.querySelectorAll('.nl-jl')], { gap: 420 });
    if (late.length) q.fade(late, { ms: 450 });
    return q.play();
  }
  function tell(ctx, P) {
    const C = ctx.loaded, T = C && C._p; if (!T || !ctx.start) return null;
    const S0 = JSON.parse(ctx.start), F = v => fmtV(S0, v), E = T.E, out = [], J0 = (T.jumps || []).map(j => Object.assign({}, j)), rows = [];
    const fw = v => S0.D && v < 1 && v > 0 ? `${Math.round(v * S0.D)}/${S0.D}` : F(v), pl = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
    const add = (say, V) => { rows.push({ say, V }); };
    const fin = (say, why, echo, V, x) => { rows.push({ say: say + TK.EQ.end(why, echo), V: Object.assign(V, x || {}) }); };
    const val = (i) => E.s && E.miss !== i ? E.s[i] : F(E.v[i]);
    const eqn = (ans, k) => E.v.map((x, i) => (i ? ` ${sgn(E.op[i - 1])} ` : '') + (E.miss === i ? ans : esc(val(i)))).join('') + ' = ' + (E.miss >= 0 ? esc(k || F(E.res)) : ans);
    const strip = v => done => E.v.map((x, i) => (i ? TK.EQ.op(E.op[i - 1]) : '') + (E.miss === i ? TK.EQ.a(v, done) : TK.EQ.g(val(i)))).join('') + '<span class="eq-op">=</span>' + (E.miss >= 0 ? TK.EQ.g(F(E.res)) : TK.EQ.a(v, done));
    let eq = E && !E.inv ? strip(F(E.val)) : null, hint = '';
    const sizes = J0.map(j => rnd(Math.abs(j.b - j.a)));
    // the jumps in groups of the same size (10, 10, 1, 1): one color and one step a group
    const G = []; J0.forEach((j, i) => { const l = G[G.length - 1], s = rnd(j.b - j.a), ten = J0.length === 2 && !/^10*$/.test(String(Math.abs(s))) && isI(J0[0].a) && J0[0].b % 10 === 0 && !T.eq; if (l && near(l.s, s) && !ten && !(T.kind === 'total' && sizes.length <= 3)) { l.i.push(i); } else G.push({ s, i: [i], t: j.t }); });
    G.forEach((g, k) => { g.c = k % 3; g.i.forEach(i => { J0[i].c = C_P[g.c]; if (J0[i].t == null || J0[i].t === '') J0[i].t = sizes[i] === 1 && G.length === 1 && J0.length > 1 ? '' : diffTxt(S0, J0[i].b - J0[i].a); }); });
    const gs = g => SP(PC[g.c], g.i.length > 1 ? F(rnd(Math.abs(g.s) * g.i.length)) : fw(Math.abs(g.s))), ends = g => J0[g.i[g.i.length - 1]].b, begin = J0.length ? J0[0].a : null, end = J0.length ? J0[J0.length - 1].b : null;
    const wordy = t => /[a-z×]/i.test(t || ''), gt = g => wordy(g.t) ? SP(PC[g.c], g.t.replace(/^[+−-]\s*/, '')) : gs(g);
    const jumpSay = (g, k, dst) => { const d = g.s < 0 ? 'back' : 'on', n = g.i.length; const one = Math.abs(g.s) === 1;
      return n > 1 ? (one ? `Jump ${d} ${gs(g)} by ones.` : `Jump ${d} ${SP(PC[g.c], fw(Math.abs(g.s)))}, ${n} times${dst ? `: ${g.i.map(i => F(J0[i].b)).join(', ')}` : ''}.`) : `Jump ${d} ${gt(g)}${dst ? ` to ${F(ends(g))}` : ''}.`; };
    const V = (n, x) => Object.assign({ J: J0, n, at: n ? null : begin, hi: { [begin]: C_Y } }, x || {});
    // the group steps (all but the landing); at most 3 of them
    const walk = (lead, dstLast) => { const L = G.length > 3 ? [G[0], { rest: G.slice(1) }] : G; let n = 0;
      L.forEach((g, k) => { if (g.rest) { n = J0.length; add(`Keep jumping: ${g.rest.map(x => gt(x)).join(', ')}.`, V(n)); return; }
        n += g.i.length; const lst = k === L.length - 1; add((k === 0 && lead ? lead + ' ' : '') + jumpSay(g, k, !lst || dstLast).replace(/^Jump/, k ? 'Then jump' : 'Jump'), V(n)); }); };
    const fr = S0.D, unit = fr ? (UN[fr] || `1/${fr}s`) : '';
    if (T.kind === 'add' || T.kind === 'sub') {
      const on = T.kind === 'add' ? 'on' : 'back', by = T.by, op = sgn(E.op[0]), wB = E.s[near(E.v[1], by) ? 1 : 0], wA = E.s[near(E.v[0], T.s0) ? 0 : 1];
      const same = fr ? [[wA, F(T.s0)], [wB, fw(by) === '0' ? F(by) : F(by)]].filter(x => x[0].replace(/\s+/g, ' ') !== x[1]).map(x => `${x[0]} = ${x[1]}`) : [];
      if (E.more) add(`${Yy(E.s[1])} ${E.more}${E.inv ? '' : ' than'} ${E.inv ? '' : Yy(E.s[0])}`.trim() + (E.inv ? `: ${E.inv}. Go the other way. Start at ${Yy(E.s[0])}.` : `: start at ${E.s[0]}.`), V(0));
      else add(same.length ? `Use ${unit}: ${same.join(' and ')}. Start at ${Yy(F(T.s0))}.` : T.bigFirst ? `Start at the greater number: ${Yy(F(T.s0))}.` : `Start at ${Yy(F(T.s0))}.`, V(0));
      const cross10 = !fr && G.length === 2 && isI(by) && by < 10, crossT = !fr && G.length === 2 && isI(by) && by >= 10 && Math.abs(G[0].s) < Math.abs(G[1].s) && near(ends(G[0]) % 100, 0), wh = G.length === 2 && isI(J0[G[0].i.length - 1].b) && (fr || !isI(T.s0));
      if (T.adj) { add(`Jump ${G[0].s > 0 ? 'on' : 'back'} ${gs(G[0])}. It is an easy number.`, V(1)); add(`${F(Math.abs(G[0].s))} is ${F(Math.abs(G[1].s))} too many. Jump ${G[1].s > 0 ? 'on' : 'back'} ${gs(G[1])}.`, V(2)); }
      else walk(G.length > 1 && G.length <= 3 ? `${Yy(fr ? F(by) : E.s[near(E.v[1], by) ? 1 : 0])} is ${andL(G.map(gs))}.` : E.more ? `${E.more === 'more' && !E.inv || E.inv && op === '+' ? 'More' : 'Less'} means go ${on}.`.replace(/^(More|Less) means go (on|back)\.$/, (m, a, b) => E.inv ? '' : `${a} means jump ${b}.`) : '');
      const bad = E.bad != null ? `, not ${esc(F(E.bad))}` : '', a1 = `${esc(E.s[0])} ${op} ${esc(E.s[1])}`, r = F(E.res);
      const why = T.adj ? `${E.s[1]} is ${F(Math.abs(G[1].s))} less than ${F(Math.abs(G[0].s))}, so we fix it at the end.` : cross10 || crossT || wh ? `${andL(G.map(g => fw(rnd(Math.abs(g.s) * g.i.length))))} make ${fr ? F(by) : E.s[near(E.v[1], by) ? 1 : 0]}. We stopped at ${F(ends(G[0]))} because it is easy to jump from.` : G.length > 1 ? `${andL(G.map(g => F(rnd(Math.abs(g.s) * g.i.length))))} make ${F(by)}.` : fr ? `All the parts are ${unit}, so we can count them.` : T.kind === 'add' ? 'Adding makes more, so we jump on.' : 'Subtracting makes less, so we jump back.';
      const ec = T.adj ? 'Jump too far. Then fix it.' : cross10 ? `Jump to ${near(ends(G[0]), 0) ? '0' : 'the ten'}. Then jump ${on === 'on' ? 'on' : 'back'} more.` : crossT ? 'Jump to the hundred. Then jump more.' : wh ? 'Jump to the whole. Then jump more.' : G.length > 1 && (fr || !isI(by)) ? (isI(G[0].s) ? 'Jump the wholes. Then jump the parts.' : G.length === 2 && isI(G[1].s) && Math.abs(G[1].s) >= 1 ? 'Jump the part. Then jump the wholes.' : `Jump ${on} part by part.`) : G.length > 1 ? `Jump ${on}${placesOf(G.map(g => rnd(Math.abs(g.s) * g.i.length)))}.` : `${T.kind === 'add' ? 'Add' : 'Subtract'}: jump ${on}.`;
      fin(`We land on ${Aa(r)}.` + (E.inv ? '' : E.more ? ` ${esc(E.s[1])} ${E.more} than ${esc(E.s[0])} is ${Aa(r)}.` : ` So ${a1} = ${Aa(r)}${bad}.`), why, E.more && !E.inv ? `${E.s[1]} ${E.more}: jump ${on}. ${Bb(r)}.` : E.inv ? `Go the other way. ${Bb(r)}.` : `${ec} ${a1} = ${Bb(r)}.`, V(J0.length, { hi: { [begin]: C_Y, [E.res]: C_A }, w: [E.res] }));
      if (E.more) eq = null;
      hint = `Drag from ${F(T.s0)} to jump ${on}.`;
    } else if (/^(gap|up|far)$/.test(T.kind)) {
      const back = end < begin, d = T.d, ones = !fr && near(stepOf(S0), 1) && isI(d) && d <= 10 && isI(begin) && G.length === 1, JJ = ones ? chain(begin, Array(d).fill(1), back ? -1 : 1).map(j => Object.assign(j, { t: '', c: C_P[0] })) : J0;
      const hi0 = { [begin]: C_Y, [end]: C_Y }, X = (n, x) => Object.assign({ J: JJ, n, at: n ? null : begin, hi: hi0 }, x || {});
      add(T.kind === 'gap' ? `Start at ${Yy(F(begin))}. ${back ? 'Go back' : 'Go on'} to ${Yy(F(end))}.` : `How far is it from ${Yy(F(begin))} to ${Yy(F(end))}?`, X(0));
      const fD = wordy(J0[0].t) && G.length === 1 && J0.length === 1 ? J0[0].t.replace(/^[+−-]\s*/, '') : fw(d); let lastX;
      if (ones) { add(`Jump ${back ? 'back' : 'on'} by ones. Stop at ${F(end)}.`, X(JJ.length)); lastX = X(JJ.length, { J: JJ.map((j, i) => Object.assign({}, j, { t: String(i + 1) })), lb: 1 }); }
      else if (J0.length === 1) { const q = [Object.assign({}, J0[0], { t: '?', ans: fD })]; add(`Make one jump from ${F(begin)} to ${F(end)}. How long is it?`, X(1, { J: q })); lastX = X(1, { J: q }); }
      else { let n = 0; G.slice(0, 4).forEach((g, k) => { n = k === 3 ? J0.length : n + g.i.length; add(`${k ? 'Then j' : 'J'}ump ${back ? 'back' : 'on'} ${G.length === 1 && g.i.length > 1 ? `${SP(PC[g.c], fw(Math.abs(g.s)))}, ${g.i.length} times,` : gt(g)} to ${F(k === 3 ? end : ends(g))}.`, X(n)); }); lastX = X(J0.length); }
      const how = ones ? `Count the jumps: ${Aa(F(d))}.` : J0.length > 1 ? `${sizes.map((s, i) => `<span class="dm-${PC[C_P.indexOf(J0[i].c)]}">${esc(fw(s))}</span>`).join(' + ')} = ${Aa(fw(d))}.` : `The jump is ${Aa(fD)}.`;
      const mny = /QR/.test(T.words) && /dh/.test(T.words) && d >= 100 && isI(d) ? ` ${F(d)} dh is QR ${Math.floor(d / 100)}${d % 100 ? ` and ${d % 100} dh` : ''}.` : '';
      if (T.plot) rows[0].say = `The least is ${Yy(F(T.plot[0]))}. The greatest is ${Yy(F(T.plot[1]))}. How far is it?`;
      fin(how + mny + (E ? ` So ${eqn(Aa(F(E.val)))}.` : ''), T.kind === 'gap' ? (back ? `${F(begin)} take away ${fw(d)} is ${F(end)}.` : `${F(begin)} and ${fw(d)} more is ${F(end)}.`) : back ? `From ${F(begin)} back to ${F(end)} is ${fD}.` : `The jump from ${F(begin)} to ${F(end)} is the difference.`,
        T.kind === 'gap' ? `Start at ${F(begin)}. Jump to ${F(end)}. The jump is ${Bb(fw(d))}.` : `${back ? 'Count the jumps back.' : 'Count up to find the difference.'} ${Bb(fD)}.`, lastX);
      hint = `Drag from ${F(begin)} to ${F(end)}.`;
    } else if (T.kind === 'total' || T.kind === 'land') {
      add(`Start at ${Yy(F(begin))}.`, V(0)); walk('');
      const more = J0.every(j => j.b > j.a), qr = /QR/.test(T.words) && /dh/.test(T.words) && end >= 100 && isI(end) ? ` ${F(end)} dh is QR ${Math.floor(end / 100)}${end % 100 ? ` and ${end % 100} dh` : ''}.` : '';
      const zero = near(begin, 0), parts = J0.map(j => wordy(j.t) ? F(Math.abs(j.b - j.a)) : fw(Math.abs(j.b - j.a)));
      fin(`We land on ${Aa(F(end))}.${T.qr != null ? ` That is ${F(end)} dh. The total is QR ${T.qr} and ${F(end)} dh.` : qr}` + (E ? ` So ${eqn(Aa(F(E.val)))}.` : ''), zero && more && J0.length > 1 && J0.length <= 5 ? `${parts.join(' + ')} = ${F(end)}.` : `${F(begin)}, then ${G.map(g => `${g.s < 0 ? 'back' : 'on'} ${F(rnd(Math.abs(g.s) * g.i.length))}`).join(', then ')}, is ${F(end)}.`,
        zero && more && J0.length > 1 ? `Jump on each part. The total is ${Bb(F(end))}.` : `Start at ${F(begin)}. ${G.length > 1 ? 'Make each jump.' : `Jump ${G[0].s < 0 ? 'back' : 'on'} ${F(rnd(Math.abs(G[0].s) * G[0].i.length))}.`} Land on ${Bb(F(end))}.`, V(J0.length, { hi: { [begin]: C_Y, [end]: C_A }, w: [end] }));
      hint = 'Tap the line to make each jump.';
    } else if (/^(times|divide|many|share)$/.test(T.kind)) {
      const s = fw(T.s), n = T.n, L = J0.map(j => F(j.b)), all = E && E.all ? E.all : T.top || T.end, rem = E && E.rem ? E.rem : T.top ? rnd(T.top - T.end) : 0; J0.forEach(j => { j.c = C_P[0]; j.t = '+' + s; });
      if (T.kind === 'times') {
        add(`${esc(E.s[0])} × ${esc(E.s[1])} is ${SP('o', pl(n, 'jump'))} of ${SP('o', s)}. Start at ${Yy('0')}.`, V(0));
        if (n > 1) add(`Jump on ${SP('o', s)}. That is 1 jump.`, V(1));
        add(n > 1 ? `Make ${n} jumps${n > 2 ? `: ${L.slice(0, Math.min(5, n - 1)).join(', ')} ...` : '.'}` : `Make 1 jump of ${s}.`, V(n));
        fin(`We land on ${Aa(L[n - 1])}. So ${eqn(Aa(L[n - 1]))}${E.bad != null ? `, not ${F(E.bad)}` : ''}.`, `${pl(n, 'equal jump')} of ${s} make ${L[n - 1]}.`, `${pl(n, 'jump')} of ${s}. ${esc(E.s[0])} × ${esc(E.s[1])} = ${Bb(L[n - 1])}.`, V(n, { hi: { 0: C_Y, [T.end]: C_A }, w: [T.end] }));
      } else if (T.kind === 'share') {
        const none = J0.map(j => Object.assign({}, j, { t: '' })); add(`Go from 0 to ${Yy(F(T.end))} in ${Yy(n)} equal jumps.`, V(0, { quiet: 1, hi: { 0: C_Y, [T.end]: C_Y } }));
        add('Make each jump the same size.', V(n, { quiet: 1, J: none, hi: { 0: C_Y, [T.end]: C_Y } }));
        fin(`Each jump is ${Aa(s)}.` + (E ? ` So ${eqn(Aa(F(E.val)))}.` : ''), `All ${n} jumps are the same size and land on ${F(T.end)}.`, `${n} equal jumps make ${F(T.end)}. Each jump is ${Bb(s)}.`, V(n, { J: J0.map(j => Object.assign({}, j, { t: s, c: C_A })), hi: { 0: C_Y, [T.end]: C_Y }, lb: 1 }));
      } else {
        add(`How many jumps of ${SP('o', s)} make ${Yy(F(all))}? Start at 0.`, V(0, { hi: { 0: C_Y, [all]: C_Y } }));
        if (n > 1) add(`Jump on ${SP('o', s)}.`, V(1, { hi: { 0: C_Y, [all]: C_Y } }));
        add(rem ? `Keep jumping. Stop at ${F(T.end)}. One more jump goes past ${F(all)}.` : `Keep jumping ${s} until ${F(all)}.`, V(n, { hi: { 0: C_Y, [all]: C_Y } }));
        const lastV = V(n, { J: J0.map((j, i) => Object.assign({}, j, { t: String(i + 1) })), hi: { 0: C_Y, [all]: C_Y }, lb: 1 });
        if (rem) { if (E) eq = done => `${TK.EQ.g(E.s[0])}${TK.EQ.op('÷')}${TK.EQ.g(E.s[1])}<span class="eq-op">=</span>${TK.EQ.a(`${n} R ${F(rem)}`, done)}`; fin(`Count the jumps: ${Aa(n)}. There are ${Aa(F(rem))} left.`, `${n} jumps of ${s} make ${F(T.end)}. ${F(T.end)} and ${F(rem)} more is ${F(all)}.`, `${Bb(n)} jumps of ${s}. ${Bb(F(rem))} left.`, lastV); }
        else fin(`Count the jumps: ${Aa(n)}.` + (E ? ` So ${eqn(Aa(F(E.val)))}.` : ''), `${pl(n, 'jump')} of ${s} make ${F(all)}.`, `How many jumps of ${s}? ${Bb(n)}.`, lastV);
      }
      hint = `Drag from 0 to ${L[0]} for the first jump.`;
    } else if (T.kind === 'count') {
      const L = T.L, st = T.st, on = st > 0 ? 'on' : 'back', q = L.filter(x => x.q).map(x => x.v), k = L.filter(x => !x.q).map(x => x.v), sz = fw(Math.abs(st)); J0.forEach(j => { j.c = C_P[0]; j.t = diffTxt(S0, j.b - j.a); });
      const hi = {}; k.forEach(v => { hi[v] = C_Y; }); const fq = L.findIndex((x, i) => i && x.q), kn = Math.max(1, fq < 0 ? L.length - 1 : fq - 1);
      const lead = L[0].q ? 0 : 1; void lead;
      add(`Find the numbers we know: ${k.slice(0, 4).map(v => Yy(F(v))).join(', ')}.`, { J: J0, n: 0, hi });
      const allOf = V(J0.length, { hi, at: null });
      if (kn < J0.length && !L[0].q && !L[1].q) { add(`${F(L[0].v)} to ${F(L[1].v)} is ${SP('o', J0[0].t)}. Each jump is ${SP('o', sz)}.`, V(kn, { hi, at: null })); add(`Jump ${on} ${SP('o', sz)} again${J0.length - kn > 1 ? ' and again' : ''}.`, allOf); }
      else add(`Each jump is ${SP('o', sz)}. Jump ${on} by ${sz} each time.`, allOf);
      const hz = Object.assign({}, hi); q.forEach(v => { hz[v] = C_A; }); const pv = L[L.findIndex(x => x.q) - 1], nx = q[0];
      const tail = L.map(x => x.q ? Bb(F(x.v)) : F(x.v)); const i1 = Math.max(0, Math.min(L.findIndex(x => x.q) - 2, L.length - 4));
      if (T.tf) fin(`After ${F(pv.v)} comes ${Aa(F(nx))}${T.tf.c != null ? `, not ${F(T.tf.c)}` : ''}.${T.tf.w ? ` The answer is ${Aa(T.tf.w)}.` : ''}`, `Each number is ${sz} ${st > 0 ? 'more' : 'less'} than the one before.`, `Count ${on} by ${sz}: ${tail.slice(i1, i1 + 4).join(', ')}.`, V(J0.length, { hi: hz, at: null, w: q }));
      else fin((q.length === 1 ? (pv ? `${F(pv.v)} and ${sz} ${st > 0 ? 'more' : 'less'} is ${Aa(F(nx))}.` : `The missing number is ${Aa(F(nx))}.`).replace(/and (\S+(?: \S+)?) less is/, 'take away $1 is') : `The missing numbers are ${q.map(v => Aa(F(v))).join(', ')}.`) + (T.dig ? ` The ones digits are ${L.map(x => Aa(String(Math.abs(x.v) % 10))).join(', ')}.` : ''), `Each number is ${sz} ${st > 0 ? 'more' : 'less'} than the one before.`, `Count ${on} by ${sz}: ${tail.slice(i1, i1 + 4).join(', ')}.`, V(J0.length, { hi: hz, at: null, w: q }));
      hint = `Drag from ${F(L[0].v)} to make the next jump.`;
    } else if (T.kind === 'read' || T.kind === 'place') {
      const st = T.st, sW = fr ? `1/${fr}` : F(st), Vv = T.V, half = Vv.some(v => { const r = (v - S0.a) / st; return Math.abs(r - Math.round(r)) > 1e-6; }), lo = Vv[0], hiV = Vv[Vv.length - 1], from = T.from;
      let J = []; const hop = (a, b) => { const n = Math.round(Math.abs(b - a) / st), d = Math.sign(b - a); for (let i = 0; i < n; i++) J.push({ a: rnd(a + d * i * st), b: rnd(a + d * (i + 1) * st), t: '', c: C_P[0] }); };
      if (half) Vv.forEach(v => { const b = Math.floor((v - S0.a) / st + 1e-9) * st + S0.a; if (Math.abs(b - v) < 1e-6) hop(rnd(b - st), rnd(b)); else J.push({ a: rnd(b), b: v, t: '+' + F(st / 2), c: C_P[0] }); });
      else { if (hiV > from + 1e-9) hop(from, hiV); if (lo < from - 1e-9) hop(from, lo); }
      const place = T.kind === 'place', lab = v => { const m = S0.marks.find(x => near(x.v, v)); return m && m.ans != null ? String(m.ans) : F(v); };
      const ey = { [S0.a]: C_Y, [S0.z]: C_Y }; Vv.forEach(v => { if (!place) Object.keys(ey).forEach(k => { if (near(+k, v)) delete ey[k]; }); });
      const wo = S0.setVals && S0.lmode === 'set' ? S0.setVals.filter(v => !has(Vv, v)) : null, two = wo && wo.length >= 2 && !ey[S0.a] ? [wo[0], wo[1]] : [S0.a, S0.z]; if (two[0] !== S0.a) { Object.keys(ey).forEach(k => delete ey[k]); two.forEach(v => { ey[v] = C_Y; }); }
      const kn = two.filter(v => place || !has(Vv, v)); const nsp = Math.round((two[1] - two[0]) / st);
      add(kn.length === 2 ? `The line goes from ${Yy(F(two[0]))} to ${Yy(F(two[1]))}.` : `We know ${Yy(F(kn[0] != null ? kn[0] : from))}.`, { J: [], n: 0, hi: kn.length ? ey : { [from]: C_Y } });
      const f1 = Math.max(0, 0); void f1; const first = J.length ? Object.assign({}, half ? { a: rnd(Math.floor((Vv[0] - S0.a) / st) * st + S0.a), b: rnd(Math.floor((Vv[0] - S0.a) / st) * st + S0.a + st) } : { a: Math.min(from, rnd(from + (hiV > from ? st : -st))), b: Math.max(from, rnd(from + (hiV > from ? st : -st))) }, { t: '+' + sW, c: C_P[1] }) : null;
      const u2 = S0.un ? UN2[S0.un] : null, sR = v => u2 ? String(Math.round(v) % u2[0] || F(v)) : F(v), sp1 = T.box && !fr && !u2 && nsp > 1 && nsp <= 20 && !near(st, 1) && kn.length === 2 ? `There are ${nsp} equal spaces. ${F(rnd(two[1] - two[0]))} ÷ ${nsp} = ${SP('g', sW)}. Each space is ${SP('g', sW)}.` : fr ? `Each whole has ${fr} equal parts. Each part is ${SP('g', sW)}.` : near(st, 1) || nsp > 20 || kn.length < 2 ? `Each space is ${SP('g', sW)}.` : `There are ${nsp} equal spaces. Each space is ${SP('g', sW)}.`;
      add(sp1, { J: [first], n: 1, hi: ey });
      const run = J.map(j => F(j.b)), back = !half && hiV <= from + 1e-9, hiF = Object.assign({}, ey, half ? {} : { [from]: C_Y });
      const upTo = run.slice(0, -1), n = J.length;
      const cnt = half ? `Half a space is ${SP('o', F(st / 2))}.` : place ? `Start at ${F(from)}. Count ${back ? 'back' : 'on'} ${pl(n, 'space')}${n > 1 && n <= 6 ? `: ${run.map(x => x).join(', ')}` : ''}.`.replace(/: .*$/, u2 && n > 1 ? `: ${J.map(j => sR(j.b)).join(', ')} ${u2[2]}.` : '$&') : n === 1 ? `Start at ${F(from)}. Jump ${back ? 'back' : 'on'} 1 space.` : Vv.length > 1 ? `Start at ${F(from)}. Count ${back ? 'back' : 'on'} by ${sW}.` : `Start at ${F(from)}. Count ${back ? 'back' : 'on'} ${n} spaces: ${u2 ? J.slice(0, -1).slice(0, 9).map(j => sR(j.b)).join(', ') + ' ' + u2[2] : upTo.slice(0, 9).join(', ')} ...`;
      add(cnt, { J, hi: hiF });
      const hf = Object.assign({}, hiF); if (place) Vv.forEach(v => { hf[v] = C_A; });
      const Sv = T.say || Vv, names = Sv.map(v => Aa(lab(v))), arrow = /arrow/i.test(T.words);
      const tfS = T.tf ? `${T.tf.ok ? '' : `, not ${esc(F(T.tf.c))}`}.${T.tf.w ? ` The answer is ${Aa(T.tf.w)}.` : ''}` : '.';
      if (half && place) fin(`Mark ${andL(names)} in the middle of ${Vv.length > 1 ? 'the spaces' : 'the space'}.`, Vv.map(v => { const b = Math.floor((v - S0.a) / st + 1e-9) * st + S0.a; return `${lab(v)} is halfway between ${F(rnd(b))} and ${F(rnd(b + st))}`; }).join('. ') + '.', `Half of ${F(st)} is ${F(st / 2)}. ${Bb(lab(Vv[0]))} is in the middle.`, { J, hi: hf });
      else if (half) { const v = Vv[0], b = J.find(j => near(j.b, v)); fin(Vv.length > 1 ? `The numbers are ${andL(names)}.` : `${F(b.a)} and ${F(st / 2)} more is ${names[0]}.`, Vv.length > 1 ? 'Each number is in the middle of a space.' : `${lab(v)} is halfway between ${F(b.a)} and ${F(rnd(b.a + st))}.`, `Halfway between ${F(b.a)} and ${F(rnd(b.a + st))} is ${Bb(lab(v))}.`, { J, hi: hf, w: Vv }); }
      else if (place) fin(Vv.length > 1 ? `Stop at ${andL(names)}. Mark them there.` : `Stop at ${names[0]}. Mark it there.`, Vv.length > 1 ? `Each space is ${sW}, so we can count to each number.` : `${lab(Vv[0])} is ${pl(Math.round(Math.abs(Vv[0] - from) / st), 'space')} ${back ? 'before' : 'after'} ${F(from)}.`, `Each space is ${sW}. Count to ${Bb(lab(Vv[Vv.length - 1]))}.`, { J, hi: hf });
      else fin(T.clk ? `The long hand is at ${names[0]} minutes. ${T.clk.to ? `That is ${Aa(T.clk.to)}` : `The time is ${Aa(T.clk.t)}`}.` : T.any ? `These numbers work: ${names.join(', ')}.` : Vv.length > 1 ? `The ${arrow || T.arrow || !Sv.every((v, i) => !i || v > Sv[i - 1]) && !back && !/missing|\bback\b/i.test(T.words) ? '' : 'missing '}numbers are ${names.join(', ')}.` : arrow || T.arrow ? `The arrow points to ${names[0]}${tfS}` : `The number is ${names[0]}.`, Vv.length > 1 ? (Sv.every((v, i) => !i || near(v - Sv[i - 1], st)) || Sv.every((v, i) => !i || near(Sv[i - 1] - v, st)) && (back || /\bback\b/i.test(T.words)) ? `Each number is ${sW} ${Sv[1] < Sv[0] ? 'less' : 'more'} than the one before.` : `Each space is ${sW}, so we can count to each number.`) : `${lab(Vv[0])} is ${pl(n, 'space')} ${back ? 'before' : 'after'} ${F(from)}.`, `Each space is ${sW}. ${Vv.length > 1 ? `The numbers are ${Sv.slice(0, 4).map(v => Bb(lab(v))).join(', ')}.` : `The number is ${Bb(lab(Vv[0]))}.`}`, { J, hi: hf, w: Vv });
      hint = place ? 'Drag from the start and count the spaces.' : 'Count the spaces. Then tap the ?.';
    } else if (T.kind === 'half') {
      const [a, b] = T.l, h = T.h, d = rnd(b - a); J0.forEach((j, i) => { j.c = C_P[i]; j.t = '+' + F(d / 2); }); const hi = { [a]: C_Y, [b]: C_Y };
      add(`Find ${Yy(F(a))} and ${Yy(F(b))}.`, { J: J0, n: 0, hi }); add(`From ${F(a)} to ${F(b)} is ${SP('o', F(d))}.`, { J: [{ a, b, t: '+' + F(d), c: C_P[0] }], hi });
      add(`Half of ${F(d)} is ${SP('o', F(d / 2))}. Make 2 equal jumps.`, { J: J0, hi }); fin(`${F(a)} and ${F(d / 2)} more is ${Aa(F(h))}.`, `${F(h)} is the same distance from ${F(a)} and ${F(b)}.`, `Halfway is in the middle. ${Bb(F(h))}.`, { J: J0, hi: Object.assign({ [h]: C_A }, hi), w: [h] });
      hint = `Drag from ${F(a)} to the middle.`;
    } else if (T.kind === 'space') {
      const n = T.n, d = rnd(S0.z - S0.a), st = fr ? `1/${fr}` : F(stepOf(S0)), hi = { [S0.a]: C_Y, [S0.z]: C_Y }, J = chain(S0.a, Array(n).fill(stepOf(S0)), 1).map(j => Object.assign(j, { t: '', c: C_P[0] })), N = J.map((j, i) => Object.assign({}, j, { t: String(i + 1) }));
      add(`The line goes from ${Yy(F(S0.a))} to ${Yy(F(S0.z))}. That is ${SP('g', F(d))} in all.`, { J: [], hi, quiet: 1 }); add(`Count the spaces: ${SP('o', n)}.`, { J: N, hi, quiet: 1 });
      if (T.cnt) fin(`There are ${Aa(n)} spaces from ${F(S0.a)} to ${F(S0.z)}.`, `Count the spaces, not the marks.`, `Count the spaces: ${Bb(n)}.`, { J: N, hi, quiet: 1 });
      else if (T.tf) fin(`${F(d)} ÷ ${n} = ${Aa(st)}. Each space is ${Aa(st)}${T.tf.ok ? '' : `, not ${F(T.tf.c)}`}.${T.tf.w ? ` The answer is ${Aa(T.tf.w)}.` : ''}`, `${n} spaces of ${st} make ${F(d)}.`, `${n} equal spaces. Each space is ${Bb(st)}.`, { J: J.map((j, i) => Object.assign({}, j, { t: i ? '' : '+' + st, c: i ? C_P[0] : C_A })), hi });
      else fin(fr ? `${n} equal parts make ${F(d)}. Each space is ${Aa(st)}.` : `${F(d)} ÷ ${n} = ${Aa(st)}. Each space is ${Aa(st)}.`, `All the spaces are equal. ${n} spaces of ${st} make ${F(d)}.`, `${n} equal spaces. Each space is ${Bb(st)}.`, { J: J.map((j, i) => Object.assign({}, j, { t: i ? '' : '+' + st, c: i ? C_P[0] : C_A })), hi }); eq = null;
      hint = 'Drag along each space and count.';
    } else if (T.kind === 'order') {
      const up = T.V.slice().sort((a, b) => a - b), dn = up.slice().reverse(), lo = up[0], hiV = dn[0], two = up.length === 2, tight = up.length > 2 && T.names && up.some((v, i) => i && v - up[i - 1] < (hiV - lo) * .08), J = tight ? [{ a: lo, b: hiV, t: '', c: C_P[0] }] : up.slice(1).map((b, i) => ({ a: up[i], b, t: '', c: C_P[0] })), Fv = v => { const D = S0.fixed == null && S0.open ? Math.max(0, ...up.map(dpl)) : null; void D; return T.tx ? T.tx[T.V.findIndex(x => near(x, v))] || F(v) : F(v); }, Ln = v => T.nm ? T.nm[T.V.findIndex(x => near(x, v))] : Fv(v);
      if (T.note) add(T.note, { J: [], mk0: 1 });
      add(T.N != null ? `Find ${Yy(Fv(T.N))} on the line.` : `Find ${T.V.length > 3 ? 'each number' : andL(T.V.map(v => Yy(Fv(v))))} on the line.`, T.note ? { J: [], hi: T.names ? Object.fromEntries(T.V.map(v => [v, C_Y])) : {} } : { J: [], mk0: 1, hi: T.names ? Object.fromEntries(T.V.map(v => [v, C_Y])) : {} });
      add(T.N != null ? `Go ${T.ask === 'over' ? 'right' : 'left'} from ${Fv(T.N)}. Numbers get ${T.ask === 'over' ? 'greater' : 'less'}.` : two ? `Go right from ${Fv(lo)} to ${Fv(hiV)}. Numbers get greater.` : 'Go right along the line. Numbers get greater.', { J, mc: {} });
      const mc = {}; T.V.forEach((v, i) => { mc[i] = C_A; }); const at = v => ({ [T.V.findIndex(x => near(x, v))]: C_A }), say = { up: `Read from left to right: ${up.map(v => Aa(Ln(v))).join(', ')}.`, down: `Read from right to left: ${dn.map(v => Aa(Ln(v))).join(', ')}.`, max: `${Aa(Ln(hiV))} is farthest right. It is the greatest.`, min: `${Aa(Ln(lo))} is farthest left. It is the least.`, over: `${andL((T.ok || []).map(v => Aa(Fv(v))))} ${(T.ok || []).length > 1 ? 'are' : 'is'} right of ${Fv(T.N || 0)}.`, under: `${andL((T.ok || []).map(v => Aa(Fv(v))))} ${(T.ok || []).length > 1 ? 'are' : 'is'} left of ${Fv(T.N || 0)}.`, '<': `${Fv(T.V[1])} is farther right. So ${Fv(T.V[0])} ${Aa('<')} ${Fv(T.V[1])}.`, '>': `${Fv(T.V[0])} is farther right. So ${Fv(T.V[0])} ${Aa('>')} ${Fv(T.V[1])}.` }[T.ask];
      fin((two ? say.replace('farthest', 'farther').replace('the greatest', 'greater').replace('the least', 'less') : say) + (T.whoW ? ` So ${Aa(T.whoW.n)} ${T.whoW.w === 'wins' ? 'wins' : /more|less/.test(T.whoW.w) ? 'has ' + T.whoW.w : 'is ' + T.whoW.w}.` : '') + (T.tf && T.tf.w ? ` The answer is ${Aa(T.tf.w)}.` : ''), T.ask === 'down' ? 'Greatest is on the right, so start there.' : /min|under/.test(T.ask) ? 'Numbers on the left are less.' : 'Numbers on the right are greater.', /over|under/.test(T.ask) ? `${T.ask === 'over' ? 'Right is greater' : 'Left is less'}. Look ${T.ask === 'over' ? 'right' : 'left'} of ${Fv(T.N)}.` : T.ask === 'up' ? 'Left is less. Right is greater.' : T.ask === 'down' ? 'Start at the right: the greatest.' : T.ask === 'min' ? `Left is less. ${Bb(Fv(lo))} is less.`.replace(/is less\.$/, two ? 'is less.' : 'is the least.') : T.ask === 'max' ? `Right is greater. ${Bb(Fv(hiV))} is ${two ? 'greater' : 'the greatest'}.` : `Right is greater. ${Fv(T.V[0])} is ${Bb(T.ask === '<' ? 'less than' : 'greater than')} ${Fv(T.V[1])}.`, { J, hi: T.names && /max|min/.test(T.ask) ? { [T.ask === 'max' ? hiV : lo]: C_A } : {}, mc: /^(up|down)$/.test(T.ask) ? mc : T.ok ? Object.assign({}, ...T.ok.map(at)) : T.ask === 'min' ? at(lo) : T.ask === 'max' ? at(hiV) : {} });
      hint = 'Find each number. Which is farther right?';
    } else if (T.kind === 'parts') {
      const D = fr, w = T.w, r = T.r, N = T.N, mx = w ? (r ? `${w} ${r}/${D}` : String(w)) : `${r}/${D}`, imp = `${N}/${D}`;
      if (T.ask === 'count') { J0.forEach((j, i) => { j.c = C_P[0]; j.t = ''; }); add(`Start at 0. ${w === 1 ? 'Go to 1 whole' : `Go to ${w} wholes`}.`, V(0, { hi: { 0: C_Y, [w]: C_Y } })); add(`Jump one ${UN1[D] || '1/' + D} at a time.`, V(N, { hi: { 0: C_Y, [w]: C_Y } }));
        fin(`Count the jumps: ${Aa(N)}. ${pl(w, 'whole')} = ${Aa(N)} ${unit}.`, `Each whole has ${D} equal parts.`, `${pl(w, 'whole')} is ${Bb(N)} ${unit}.`, V(N, { J: J0.map((j, i) => Object.assign({}, j, { t: String(i + 1) })), hi: { 0: C_Y, [w]: C_Y }, lb: 1 })); }
      else { J0.forEach((j, i) => { j.c = i < w ? C_P[0] : C_P[1]; j.t = i < w ? (T.ask === 'imp' ? `${D}/${D}` : '1 whole') : `${r}/${D}`; });
        add(`Start at 0. Each whole has ${SP('o', `${D} ${unit}`)}.`, V(0, { hi: { 0: C_Y } })); add(`Jump ${pl(w, 'whole')}. That is ${w > 1 ? `${w} × ${D} = ` : ''}${SP('o', `${w * D} ${unit}`)}.`, V(w, { hi: { 0: C_Y } }));
        if (r) add(`Jump ${SP('g', `${r}/${D}`)} more.`, V(w + 1, { hi: { 0: C_Y } }));
        const ansV = w + r / D; fin(T.ask === 'imp' ? `${w * D}${r ? ` + ${r}` : ''} = ${N}. So ${mx} = ${Aa(imp)}.` : `So ${imp} = ${Aa(mx)}.`, r ? `${w * D} ${unit} and ${r} more make ${N} ${unit}.` : `${N} ${unit} make ${pl(w, 'whole')}.`, `${pl(w, 'whole')}${r ? ` and ${r} ${r === 1 ? UN1[D] : unit}` : ''} is ${T.ask === 'imp' ? Bb(`${N} ${unit}`) : `${N} ${unit}`}.`, V(J0.length, { hi: { 0: C_Y, [ansV]: C_A } })); }
      hint = 'Drag from 0 to 1 for the first whole.';
    } else if (T.kind === 'money') {
      const q = v => `QR ${Math.floor(v / 100)}${v % 100 ? ` and ${v % 100} dh` : ''}`, d = T.up ? 'on' : 'back', o = T.up ? '+' : '−'; G.forEach((g, k) => { const v = Math.abs(g.s) * g.i.length; g.i.forEach(i => { J0[i].t = `${o} ${q(Math.abs(g.s)).replace('QR 0 and ', '')}`; }); void v; void k; });
      const nm = g => SP(PC[g.c], q(Math.abs(g.s)).replace('QR 0 and ', '')); eq = done => TK.EQ.g(q(T.a)) + TK.EQ.op(o) + TK.EQ.g(q(T.b)) + '<span class="eq-op">=</span>' + TK.EQ.a(q(T.v), done);
      add(`${q(T.a)} is ${Yy(F(T.a))} dh. Start there.`, V(0)); G.forEach((g, k) => { const last = g.i[g.i.length - 1]; add(`${k ? 'Then jump' : 'Jump'} ${d} ${nm(g)}${k < G.length - 1 ? ` to ${F(J0[last].b)}` : ''}.`, V(last + 1)); });
      fin(`We land on ${Aa(F(T.v))} dh. That is ${Aa(q(T.v))}.`, 'QR 1 is 100 dh, so we can work in dirhams.', `Jump ${d} the dirhams. Then the riyals. ${Bb(q(T.v))}.`, V(J0.length, { hi: { [begin]: C_Y, [end]: C_A }, w: [end] })); hint = `Drag from ${F(T.a)} to jump ${d}.`;
    } else if (T.kind === 'part') {
      const q = T.q, JJ = J0.map((j, i) => Object.assign({}, j, i === q ? { t: '?', ans: fw(T.d) } : {})), hi = { [begin]: C_Y, [end]: C_Y }, first = q === 0 && near(begin, 0), X = n => ({ J: JJ, n, at: n ? null : begin, hi, quiet: first && n < JJ.length + 1 });
      add(`The whole is ${Yy(F(rnd(Math.abs(end - begin))))}. Start at ${F(begin)}.`, X(0)); JJ.forEach((j, i) => add(i === q ? first ? 'Jump for the first part. How long is it?' : `Jump to ${F(j.b)}. How long is this part?` : `Jump ${SP(PC[C_P.indexOf(j.c)], fw(sizes[i]))} for ${i ? 'the next' : 'the first'} part.`, X(i + 1)));
      const oth = JJ.map((j, i) => i).filter(i => i !== q).map(i => fw(sizes[i])); fin(`${F(rnd(Math.abs(end - begin)))} − ${oth.join(' − ')} = ${Aa(fw(T.d))}.${T.chg ? ` The change is ${Aa(fw(T.d) + ' dh')}${T.tf && !T.tf.ok ? `, not ${T.tf.c} dh` : ''}.` : ''}${T.tf && T.tf.w ? ` The answer is ${Aa(T.tf.w)}.` : ''}`, `The parts make the whole: ${sizes.map(fw).join(' + ')} = ${F(rnd(Math.abs(end - begin)))}.`, `Whole take away part is the other part. ${Bb(fw(T.d))}.`.replace('Whole take away part is the other part', 'Take the part from the whole'), Object.assign(X(JJ.length), { quiet: 0 })); hint = 'Drag from the end of one jump to make the next.';
    } else if (T.kind === 'told') {
      const col = x => x === '#Y' ? C_Y : x === '#A' ? C_A : /^#\d$/.test(x) ? C_P[+x[1]] : x, tk = s => esc(s).replace(/\{([yogab]):([^}]*)\}/g, (_, c, t) => { if (c === 'b') return `<b>${t}</b>`; t = t.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'); return c === 'y' ? Yy(t) : c === 'a' ? Aa(t) : SP(c, t); }), VV = o => { const J = (o.J || []).map(j => ({ a: j.a, b: j.b, t: j.t, c: C_P[j.c || 0], ans: j.ans })); return { J, n: o.n == null ? J.length : o.n, at: o.n === 0 && J.length ? J[0].a : null, hi: Object.fromEntries(Object.entries(o.hi || {}).map(([k, c]) => [k, col(c)])), lb: o.lb, quiet: o.qt }; };
      T.st.forEach(o => add(tk(o.s), VV(o))); fin(tk(T.end.s), tk(T.end.why), tk(T.end.echo), VV(T.end), T.q ? { w: T.q } : {}); hint = 'Drag to make each jump.';
    } else if (T.kind === 'next') {
      const on = T.w === 'after' ? 'on' : 'back'; J0[0].c = C_P[0]; J0[0].t = (on === 'on' ? '+' : '−') + (T.k || 1);
      add(`Start at ${Yy(F(T.n))}.`, V(0)); add(`${T.w === 'after' ? 'After' : 'Before'} means jump ${on} ${T.k || 1}.`, V(1)); fin(`We land on ${Aa(F(T.v))}. ${Aa(F(T.v))} comes ${T.w} ${F(T.n)}.`, `Each number is ${T.k || 1} ${on === 'on' ? 'more' : 'less'}.`, `${Bb(F(T.v))} comes ${T.w} ${F(T.n)}.`, V(1, { hi: { [T.n]: C_Y, [T.v]: C_A }, w: [T.v] })); hint = `Drag from ${F(T.n)} to jump ${on} ${T.k || 1}.`;
    } else if (T.kind === 'cmpsum') {
      const { p, q, rp, rq, sa } = T, up = p.o === '+', on = up ? 'on' : 'back', fn = x => x.toLocaleString('en-US'), J = J0.map((j, i) => Object.assign(j, { c: C_P[i], t: (up ? '+' : '−') + fn(i ? q.b : p.b) })), far = rp > rq ? p : q, y = sa ? { [p.a]: C_Y } : { [p.a]: C_P[0], [q.a]: C_P[1] };
      if (T.e) { const b1 = T.s0 === p ? q : p; J.forEach(j => { j.c = C_P[0]; j.t = `${p.o === '+' ? '+' : '−'}${fn(T.e)}`; }); y[p.a] = undefined; delete y[p.a]; y[T.l0] = C_Y;
        add(`Both start at ${fn(p.a)}. Both jump ${on} ${fn(T.s0.b)}. Stop at ${Yy(fn(T.l0))}.`, { J, n: 0, hi: y }); add(`${fn(b1.b)} is ${SP('o', fn(T.e))} more than ${fn(T.s0.b)}. Jump ${on} ${SP('o', fn(T.e))} more, to ${fn(T.l1)}.`, { J, n: 1, hi: y });
      } else {
      add(sa ? `Both start at ${Yy(fn(p.a))}.` : `One starts at ${SP('o', fn(p.a))}. One starts at ${SP('g', fn(q.a))}.`, { J, n: 0, hi: y });
      add(sa ? `Jump ${on} ${SP('o', fn(p.b))} for ${esc(p.t)}.` : `Both jump ${on} ${fn(p.b)}. First jump from ${SP('o', fn(p.a))}.`, { J, n: 1, hi: y }); add(sa ? `Jump ${on} ${SP('g', fn(q.b))} for ${esc(q.t)}.` : `Then jump from ${SP('g', fn(q.a))}.`, { J, n: 2, hi: y }); }
      fin(`${esc(far.t)} is farther right. ${T.win ? `${Aa(T.win)} is ${near(T.win === p.t ? rp : rq, Math.max(rp, rq)) ? 'greater' : 'less'}.` : `So ${esc(p.t)} ${Aa(T.sy)} ${esc(q.t)}.`}${T.tf && T.tf.w ? ` The answer is ${Aa(T.tf.w)}.` : ''}`, sa ? (up ? 'The same start and a longer jump makes more.' : 'Take away more and less is left.') : `The same jump from a greater start ${up ? 'makes' : 'leaves'} more.`, sa ? `Same start. ${up ? 'The bigger jump is greater.' : 'The bigger jump back is less.'}` : 'Same jump. The greater start is greater.', { J, hi: Object.assign({}, y, { [Math.max(rp, rq)]: C_A }) }); hint = `Drag each jump. Which lands farther right?`;
    } else if (T.kind === 'match') {
      const pr = T.pr, tn = x => x.tx || F(x.v), st = T.st, fl = v => rnd(Math.floor((v - S0.a) / st + 1e-9) * st + S0.a), mc = {}; add(`Find each arrow on the line. Each space is ${SP('g', S0.a === 0 && near(st, 1) && pr[0].tx ? 'QR 1' : F(st))}.`, { J: [], hi: { [S0.a]: C_Y, [S0.z]: C_Y } });
      pr.forEach((x, i) => { mc[i] = C_P[i % 3]; const on = near(fl(x.v), x.v), f = v => x.tx ? 'QR ' + F(v) : F(v), s1 = on ? `${SP(PC[i % 3], tn(x))} is on the ${f(x.v)} mark.` : `${SP(PC[i % 3], tn(x))} is between ${f(fl(x.v))} and ${f(rnd(fl(x.v) + st))}.`; if (i < 3 && !(i === pr.length - 1)) add(s1 + ` It is ${x.n}.`, { J: [], hi: { [S0.a]: C_Y, [S0.z]: C_Y }, mc: Object.assign({}, mc) }); });
      const all = {}; pr.forEach((x, i) => { all[i] = C_A; }); const z = pr[pr.length - 1]; fin(pr.map(x => `${tn(x)} is at ${Aa(x.n)}`).join('. ') + '.', 'Numbers get greater as we go right.', `${tn(z)} is at ${Bb(z.n)}.`, { J: [], hi: { [S0.a]: C_Y, [S0.z]: C_Y }, mc: all }); hint = 'Find the two marks. Then find the arrow.';
    } else return null;
    const ess = []; rows.forEach(r => { Object.keys(r.V.hi || {}).concat(r.V.w || []).forEach(v => { if (!has(ess, +v)) ess.push(+v); }); });
    rows.forEach((r, i) => { const was = i ? rows[i - 1].V : null, last = i === rows.length - 1; out.push({ say: st(r.say), run: S => { S.ess = ess; put(S, r.V); }, anim: c => go(c, r.V, was, last), try: last ? (T.any ? false : null) : tryJump(r, was, S0, F) }); });
    return { eq: eq && (done => st(eq(done))), steps: out, hint, kind: T.kind };
  }
  /* Try it: a step that adds a jump is the student's own jump. The dot stands where the jumps so far end; drag it (or tap a
     number) to land. Only on a line with marks to land on; an open line asks where the jump lands (the box after "to"). */
  function tryJump(r, was, S0, F) {
    const V = r.V; if (!was || !V.J || !was.J) return null;
    const n1 = V.n == null ? V.J.length : V.n, n0 = was.n == null ? was.J.length : was.n; if (n1 <= n0) return null;
    const J = V.J.slice(n0, n1), a = J[0].a, b = J[n1 - n0 - 1].b, d = rnd(Math.abs(b - a)), way = b > a ? 1 : -1; if (!d || J.some((j, i) => i && !near(j.a, J[i - 1].b)) || J.some(j => j.t === '?')) return null;
    const land = / to (−?\d[\d,]*(?:\.\d+)?)(?=[.,])/, nums = (r.say.replace(/<[^>]+>/g, '').replace(land, '').match(/\d[\d,]*(?:\.\d+)?/g) || []).map(pn), told = nums.some(v => near(v, d));
    const tick = v => near((v - S0.a) / stepOf(S0), Math.round((v - S0.a) / stepOf(S0))) && v >= S0.a - 1e-9 && v <= S0.z + 1e-9;
    if (S0.open || !tick(a) || !tick(b) || (S0.z - S0.a) / stepOf(S0) > 40 || !told) return told && land.test(r.say) ? { ask: st(r.say.replace(land, ' to [[$1]]')) } : null;
    return { move: true, ask: st(r.say.replace(land, '')) + ' Drag the dot.',
      start: S => { S.jumps = S.jumps.slice(0, n0); S.shown = n0; S.hide = {}; S.marks = S.marks.filter(m => !m.q); S.marker = a; S.dot = { a, n: n0 }; },
      check: S => { const x = S.marker, m = rnd(Math.abs(x - a)); if (near(x, b)) return true; if (near(x, a)) return 'Drag the dot along the line.'; return (x > a ? 1 : -1) !== way ? 'Go the other way.' : `Your jump is ${F(m)}.`; } };
  }
  // the student's jump (Try it): always one jump from where the dot started
  function dotTo(ctx, t) { const s = ctx.s, D = s.dot; s.jumps = s.jumps.slice(0, D.n); s.shown = D.n; s.marker = D.a; if (near(t, D.a)) return; addJump(s, D.a, t); s.jumps[D.n].t = diffTxt(s, t - D.a); s.col['j' + D.n] = C_P[0]; }
  // fractions in the words: stacked, as in the picture
  const st = h => h.replace(/(\d+)\/(\d+)/g, '<span class="fr"><span>$1</span><span>$2</span></span>');
  const UN = { 2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 11: 'elevenths', 12: 'twelfths', 14: 'fourteenths', 15: 'fifteenths', 16: 'sixteenths', 20: 'twentieths', 100: 'hundredths' };
  const UN1 = { 2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 11: 'eleventh', 12: 'twelfth', 14: 'fourteenth', 15: 'fifteenth', 16: 'sixteenth', 20: 'twentieth', 100: 'hundredth' };
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start), F = v => fmtV(S0, v);
    if (S0.place) return placeDemo(S0);
    if (!(S0.jumps || []).length && /\bround/i.test(P.text || '')) { const rd = roundDemo(S0, P, F); if (rd) return rd; }
    return tell(ctx, P);
  }

  const def = {
    key: 'numberline', title: 'Number line', icon: '📏', place: 'band', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-nl',
    demo,
    // the problem's own numbers, the answer hidden (22 Dec): think() makes the line for the problem on screen
    fromProb(c, P) { if (c._p) return c; let t = null, m = null; try { t = think(c, P); if (!(t && answers(t))) t = null; } catch (e) { t = null; } try { m = more(c, P) || null; } catch (e) { m = null; }
      // the problem's own picture knows its arrows and its gaps better than the lesson's answer line ("300 and 700 (each interval is 100)")
      if (t && m) { const a = t._p.kind, b = m._p.kind; if (a === 'read' && t._p.dn < 0 || !(a === 'read' && /^(read|count|next|match|half)$/.test(b) || a === 'count' && m._p.tf || /^(far|land|part)$/.test(a) && b === 'cmpsum')) m = null; }
      return m || (t ? plain(t) : null); },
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
      smallFirst(jumps);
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
      let step = has ? num(C.step, 1) : 5; if (has && C.step == null && !D && !C.open && C.decimals != null && z - a <= 1 + 1e-9) step = Math.pow(10, -clamp(int(C.decimals, 0), 0, 6)); /* 3 to 4 with 1 decimal place: ticks for the tenths */ if (!(step > 0) || sf) step = sf ? 1 / D : 1;
      if (!D && (z - a) / step > 400) step = nice((z - a) / 100);
      const fixed = C.decimals != null && Number.isFinite(parseNum(C.decimals)) ? clamp(int(C.decimals, 0), 0, 6) : null;
      const hide = {}; nums(C.hide).forEach(v => { hide[key(v)] = true; });
      const half = D || C.open ? null : halfOf(C, a, z, setVals, marks);
      return { a, z, step, D, open: !!C.open, fixed, setVals, half: C._p && C._p.kind === 'order' ? null : half, lmode: setVals ? 'set' : ['all', 'ends', 'none'].includes(C.labels) ? C.labels : 'all',
        marks, jumps, place: C.place && Array.isArray(C.place.hop) ? { hop: C.place.hop.map(Number), m: 'hop' } : C.place && Number.isFinite(+C.place.v) ? { v: +C.place.v, m: String(C.place.m || 'put') } : C.place && Array.isArray(C.place.vs) ? { vs: C.place.vs.map(Number).filter(Number.isFinite), m: String(C.place.m || 'up') } : null, shown: 0, marker: null, hide, flip: {}, jhide: {}, un: C.un || null, names: C._p && C._p.names || null };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (s.half === undefined) s.half = null; s.hide = s.hide || {}; s.flip = s.flip || {}; s.jhide = s.jhide || {}; s.jumps = s.jumps || []; s.marks = s.marks || []; },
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
    // what the model shows (tools_touch_test): the numbers written on the line, the marks' shown answers, the jump sizes
    // on show and the readings shown; drawn by draw()
    shows: ctx => (ctx._shows || []).concat(ctx.s.D ? [] : ['Count by ' + fmtV(ctx.s, ctx.s.step)]),   // the line counts by its step (30, 40, 50: by 10)
    hideAnswer(cfg, A) {      // an answer that is a number on the line: a "?" there until Show answer
      const h = nums(cfg.hide), Q = Number(cfg.from) < 0 ? problem() : null, has1 = (l, v) => l.some(x => Math.abs(x - v) < 1e-9);
      // below zero the answer keeps its sign: "A = −3" hides −3, never 3; a line for one coordinate ("x: across 4") only hides its own number
      A.vals.forEach(v => { if (A.hit(v) && Q && has1(Q.A, -v) && !has1(Q.A, v) && !(/^\s*[xy]\s*:/.test(cfg.label || '') && !has1(nums(cfg.marks), -v))) v = -v; else if (!A.hit(v)) return; if (!h.some(x => Math.abs(x - v) < 1e-9)) h.push(v); });
      if (h.length) cfg.hide = h; return cfg;
    },
    controls(ctx) {
      const s = ctx.s, st = stepOf(s), L = s.jumps.length, mv = (o, why) => { if (def.range(s, o) === false) { ctx.toast(why || 'That line does not fit (up to 400 steps)'); return false; } };
      const ni = NICE.findIndex(x => Math.abs(x - s.step) < 1e-9);
      return [
        s.shown < L ? { t: 'btn', k: 'next', label: `Next jump (${s.shown + 1} of ${L})`, ic: 'next', pri: true, run: () => { hopNext(ctx, s.shown); s.shown++; } } : null,
        s.shown > 0 ? { t: 'btn', k: 'back', label: 'Back a jump', ic: 'back', run: () => {
          const i = s.shown - 1, j = s.jumps[i];
          if (j.user) { dropJ(s, i); s.jumps = s.jumps.slice(0, i); }
          s.shown = i; s.marker = s.shown ? s.jumps[s.shown - 1].b : (j.user ? j.a : null); } } : null,
        { t: 'step', k: 'a', label: 'Start', val: s.a, html: esc(fmtV(s, s.a)), opt: true, inc: () => mv({ a: s.a + st }, 'The start must be before the end'), dec: () => mv({ a: s.a - st }) },
        { t: 'step', k: 'z', label: 'End', val: s.z, html: esc(fmtV(s, s.z)), opt: true, inc: () => mv({ z: s.z + st }), dec: () => mv({ z: s.z - st }, 'The end must be after the start') },
        s.D ? { t: 'step', k: 'd', label: 'Parts in each whole', val: s.D, min: 2, max: 60, opt: true, inc: () => mv({ D: s.D + 1 }), dec: () => mv({ D: s.D - 1 }) }
          : s.open ? null : { t: 'step', k: 'st', label: 'Count by', val: s.step, html: esc(fmtV(s, s.step)), opt: true,
            inc: () => mv({ step: ni >= 0 ? NICE[Math.min(NICE.length - 1, ni + 1)] : nice(s.step * 1.5) }, 'Use a step that makes 1 to 400 equal parts'),
            dec: () => mv({ step: ni >= 0 ? NICE[Math.max(0, ni - 1)] : nice(s.step / 2) }, 'That makes more than 400 steps') },
        { t: 'seg', k: 'lab', label: 'Numbers on the line', val: s.lmode, opt: true, opts: (s.setVals ? [['set', 'Some']] : []).concat([['all', 'All'], ['ends', 'Ends'], ['none', 'None']]), pick: v => { s.lmode = v; s.flip = {}; } },
      ];
    },
    // Show steps (Tim, 4 Dec): the start lit, then each jump lit in turn with its size and where it lands ("2 + 3 = 5");
    // more than 9 jumps: the rest in one last step. No jumps: each "?" mark lit in turn
    steps(ctx) {
      const s = ctx.s, J = s.jumps;
      const tick = v => c => { const e = c.v.box.querySelector(`.nl-num[data-tick="${key(v)}"] .nl-tick`); return e ? [e] : ['.nl-line']; };
      const arc = i => [`.nl-jump[data-jump="${i}"] .nl-arc`, `.nl-jump[data-jump="${i}"] .nl-head`];
      if (J.length) {
        const out = [{ say: `Start at ${fmtV(s, J[0].a)}`, run: S => { S.shown = 0; }, hi: tick(J[0].a) }], n = Math.min(J.length, 9);
        for (let i = 0; i < n; i++) {
          const j = J[i], d = j.b - j.a, sz = fmtV(s, Math.abs(d)).replace('−', ''), rest = i === n - 1 && J.length > n;
          out.push(rest ? { say: `Then ${J.length - i} more jumps: land on ${fmtV(s, J[J.length - 1].b)}`, run: S => { S.shown = J.length; J.forEach((_, k) => { S.rev['j' + k] = true; }); }, hi: J.slice(i).map((_, k) => arc(i + k)).flat() }
            : { say: `Jump ${d < 0 ? '−' : '+'}${sz}. ${fmtV(s, j.a)} ${d < 0 ? '−' : '+'} ${sz} = ${fmtV(s, j.b)}`, run: S => { S.shown = i + 1; S.rev['j' + i] = true; }, hi: arc(i) });
        }
        return out;
      }
      return s.marks.map((m, i) => m.q ? { say: `The mark is at ${m.ans != null ? m.ans : fmtV(s, m.v)}`, run: S => { S.rev['m' + i] = true; }, hi: `.nl-mk[data-mark="${i}"] .nl-mark` } : null).filter(Boolean).slice(0, 10);
    },
    range(s, o) {
      const a = o.a != null ? o.a : s.a, z = o.z != null ? o.z : s.z, st = o.step != null ? o.step : s.step, D = o.D != null ? o.D : s.D;
      if (!(z > a)) return false;
      if (D) { if ((z - a) * D > 400) return false; } else if (!(st > 0) || (z - a) / st > 400 || (z - a) / st < 1 - 1e-9) return false;
      Object.assign(s, { a, z, step: st, D }); return true;
    },
    answer(ctx, on) { const s = ctx.s; if (on) { s.eyeShown = s.shown; s.shown = s.jumps.length; } else if (s.eyeShown != null) { s.shown = Math.min(s.eyeShown, s.jumps.length); delete s.eyeShown; } },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, step: s.D ? '1/' + s.D : s.step, jumps: s.jumps.map(j => [j.a, j.b]), shown: s.shown, marks: s.marks.length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // laid out for its room: the numbers show at the kit's readable size (ctx.txtPx: 14-18 px, times A− / A+)
      const { s, v } = ctx, G0 = geom(s), rm = ctx.room(), ref = G0.frac ? G0.f2 : G0.fs;
      const T0 = ctx.txtPx(), G1 = rm.w > 60 ? geom(s, clamp(rm.w * ref / T0, 420, 4000)) : G0;
      // bigger numbers (up to 2 x) when its panel is taller than the line needs (Tim, 4 Dec: the picture fills the tool
      // area): a narrower drawing draws bigger, and its jumps come out lower, so it is fitted again (3 tries)
      let G = G1;
      for (let k = 0; k < 4 && rm.w > 60 && rm.h > 40; k++) {
        const wn = clamp(G.H * rm.w / rm.h, Math.min(G1.W, Math.max(420, rm.w * ref / (2 * T0))), G1.W);
        if (Math.abs(wn - G.W) < 4) break;
        // never so narrow that the line writes fewer of its numbers
        const nOn = X => s.un ? 0 : X.pts.filter(p => X.thin(p)).length, /* 1 kg 300 g: long names, only the ones the steps use are written */ n1 = nOn(G1); let Gn = geom(s, wn);
        if (nOn(Gn) < n1) { let lo = wn, hi = G.W; for (let b = 0; b < 6; b++) { const m = (lo + hi) / 2; if (nOn(geom(s, m)) < n1) lo = m; else hi = m; } Gn = geom(s, hi); if (hi >= G.W - 4) break; }
        G = Gn;
      }
      // still height to spare: the jumps grow taller (up to 2 x) into it
      if (G.arcs.length && rm.w > 60 && rm.h > 40) { const sp = G.W * rm.h / rm.w - G.H, mh = Math.max(1, ...G.arcs.map(r => r.h)); if (sp > 8) G = geom(s, G.W, Math.min(2, 1 + sp / mh)); else if (sp < -2) G = geom(s, G.W, Math.max(.3, 1 + (sp - 2) / mh)); }
      const X = G.X, W = G.W, sel = ctx.sel || {};
      ctx.G = G;
      let g = ''; const SH = ctx._shows = [];
      if (s.shown < s.jumps.length) g += `<rect data-nj="1" class="nl-next" x="0" y="0" width="${W}" height="${G.lineY - 24}" fill="transparent"/>`;
      // the line with an arrowhead at each end: each head's tip is the line's end, pointing along the line (Tim, 27 Nov)
      { const L0 = X(s.a) - 30, L1 = X(G.z) + 30, y = G.lineY;
        g += `<line class="nl-line" x1="${L0 + 3}" y1="${y}" x2="${L1 - 3}" y2="${y}"/>` +
          `<polygon class="nl-end" data-tip="${L0},${y}" data-dir="-1,0" points="${L0},${y} ${L0 + 20},${y - 11} ${L0 + 20},${y + 11}"/>` +
          `<polygon class="nl-end" data-tip="${L1},${y}" data-dir="1,0" points="${L1},${y} ${L1 - 20},${y - 11} ${L1 - 20},${y + 11}"/>`; }
      const qAt = new Set(s.marks.filter(m => m.q).map(m => key(m.v)));
      const markKeys = new Set(s.marks.filter(m => !m.q).map(m => key(m.v)));
      const firstA = s.jumps.length ? key(s.jumps[0].a) : null, ends = new Set();
      s.jumps.slice(0, s.shown).forEach(j => { ends.add(key(j.a)); ends.add(key(j.b)); });
      if (s.marker != null) ends.add(key(s.marker));
      // the problem's start (the first jump's start) and the ends of the jumps on show are always written (Load shows what the
      // problem gives, TOOLS_PLAN decision 4), unless the line shows no numbers
      const base = p => !p.on ? false : s.names && markKeys.has(p.key) ? true : s.quiet ? s.col['v' + p.key] != null : s.lmode !== 'none' && (p.key === firstA || ends.has(p.key)) ? true : s.lmode === 'none' ? false : s.lmode === 'ends' ? (Math.abs(p.v - s.a) < 1e-9 || Math.abs(p.v - s.z) < 1e-9)
        : s.lmode === 'set' ? (s.setVals || []).some(x => Math.abs(x - p.v) < 1e-6)
        : G.open ? (!s.jumps.length || p.key === firstA || ends.has(p.key) || markKeys.has(p.key)) : G.thin(p);
      const hw = G.open ? 60 : Math.max(28, G.u);
      G.pts.forEach(p => {
        const gi = G.gIdx(p.i), D = s.D, n = G.n;
        const t = G.open ? 14 : D ? (mod(gi, D) === 0 ? 22 : D % 2 === 0 && mod(gi, D / 2) === 0 ? 16 : 12) : n <= 10 ? 16 : mod(gi, 10) === 0 ? 22 : mod(gi, 5) === 0 ? 16 : 12;
        const hi = (ctx.hiT != null ? ctx.hiT : sel.t) === p.key;
        g += `<g class="nl-num" data-tick="${p.key}" data-v="${p.v}"><rect class="nl-hit${hi ? ' hi' : ''}" x="${p.x - hw / 2}" y="${G.lineY - 30}" width="${hw}" height="${G.H - G.lineY + 30}" rx="10"/>` +
          `<line class="nl-tick" x1="${p.x}" y1="${G.lineY - t}" x2="${p.x}" y2="${G.lineY + t}" stroke-width="${t >= 22 ? 4 : 3}" pointer-events="none"/>`;
        // a "?" mark on a number the line writes (3 when the answer is 12/4): the number goes over the line
        const qm = qAt.has(p.key) && base(p) && s.marks.find(m => m.q && key(m.v) === p.key);
        if (qm && qm.ans != null && String(qm.ans) !== fmtV(s, p.v) && !(s.jumps.length && Math.abs(p.v - Math.round(p.v)) > 1e-6)) { g += `<text x="${p.x}" y="${G.lineY - 30}" font-size="${G.fs}" text-anchor="middle" class="t-ink" font-weight="700" pointer-events="none">${esc(fmtV(s, p.v))}</text>`; SH.push(fmtV(s, p.v)); }
        if (isHid(ctx, p.key) && !qAt.has(p.key)) g += `<rect class="qbox" data-q="v${p.key}" x="${p.x - G.qw / 2}" y="${G.y0 + p.dy - 4}" width="${G.qw}" height="${G.LH + 8}" rx="10"/><text x="${p.x}" y="${G.y0 + p.dy + G.LH / 2 + 2}" font-size="32" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`;
        // a "?" number once shown is an answer: blue (Tim: answers in blue)
        else if (!qAt.has(p.key) && (base(p) !== !!s.flip[p.key] || (s.hide[p.key] && ctx.shown('v' + p.key)))) { g += `<g pointer-events="none" class="nl-lab"${s.hide[p.key] ? ' style="--good:var(--dm-blue)"' : ''}>${label(s, G, p.v, p.x, G.y0 + p.dy, s.hide[p.key] ? 'atxt' : 't-ink')}</g>`; SH.push(fmtV(s, p.v)); }
        g += '</g>';
      });
      if (halfOn(s)) { const x = X(s.half), hk = key(s.half), hid = isHid(ctx, hk);
        g += `<g class="nl-half" pointer-events="none"><line x1="${x}" x2="${x}" y1="${G.lineY - 34}" y2="${G.lineY + 34}" stroke="${C_P[1]}" stroke-width="7" stroke-linecap="round"/>` +
          `<text x="${x}" y="${G.y0 + G.LH + Math.round(G.fs * 0.62) + 12}" font-size="${Math.round(G.fs * 0.8)}" font-weight="700" text-anchor="middle" fill="${C_P[1]}">halfway</text></g>`;
        if (!hid) SH.push('halfway'); }
      s.marks.forEach((m, mi) => {
        if (!G.inR(m.v)) return; const x = X(m.v);
        g += `<g class="nl-mk" data-mark="${mi}"><circle class="nl-mark" cx="${x}" cy="${G.lineY}" r="11"/>`;
        if (m.t != null && m.t !== '') SH.push(m.t);
        // a plain mark (437 on a line from 400 to 500): its number over the dot, unless the line writes it already
        else if (!m.q && !s.hide[key(m.v)] && !(G.pts.some(p => p.key === key(m.v) && base(p) !== !!s.flip[p.key]))) {
          const nr = G.mr[mi] == null && s.marks.some((o, oi) => oi !== mi && !o.q && Math.abs(X(o.v) - x) < fmtV(s, m.v).length * G.fs * 0.6), up = nr && mi % 2;
          g += `<text x="${x}" y="${G.lineY - 26 - (up ? G.fs + 6 : (G.mr[mi] || 0) * (G.fs + 6))}" font-size="${G.fs}" text-anchor="middle" class="nl-mt" pointer-events="none">${esc(fmtV(s, m.v))}</text>`; SH.push(fmtV(s, m.v));
        }
        if (m.t != null && m.t !== '') g += `<text x="${x}" y="${G.lineY - 26 - (G.mr[mi] || 0) * (G.fs + 6)}" font-size="${G.fs}" text-anchor="middle" class="nl-mt" pointer-events="none">${esc(m.t)}</text>`;
        if (m.q) {
          const k = 'm' + mi, on = ctx.shown(k), ans = m.ans != null ? String(m.ans) : null, w = Math.max(68, (ans ? ans.length * 18 : fmtV(s, m.v).length * 18) + 26), h = G.LH + 10, mp = G.pts.find(p => p.key === key(m.v)), y = G.y0 + (mp ? mp.dy : 0) - 6;
          g += `<g data-q="${k}" class="nl-q"><rect class="${on ? 'abox' : 'qbox'}" x="${x - w / 2}" y="${y}" width="${w}" height="${h}" rx="10"/>` +
            (on ? (SH.push(ans != null ? String(ans) : fmtV(s, m.v)), ans != null ? ansSVG(x, y + h / 2, h, ans) : label(s, G, m.v, x, y + 4, 'atxt')) : `<text x="${x}" y="${y + h / 2 + 2}" font-size="34" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`) + '</g>';
        }
        g += '</g>';
      });
      if (s.jumps.length) g = g.replace('class="nl-line"', 'class="nl-line" style="stroke-width:6"');
      G.arcs.slice().sort((p, q) => Math.abs(q.xb - q.xa) - Math.abs(p.xb - p.xa)).forEach(r => {
        const y1 = G.lineY - 4, xm = (r.xa + r.xb) / 2, cy = y1 - 2 * r.h, i = r.idx;
        if (i >= s.shown) {
          if (i === s.shown && ctx.mode !== 'show') g += `<g class="nl-next" data-nj="1"><path class="nl-arc ghost" d="M${r.xa} ${y1} Q${xm} ${cy} ${r.xb} ${y1}" opacity=".55"/>` +
            `<text x="${xm}" y="${y1 - r.h - 14}" font-size="${Math.round(G.fs * 0.95)}" text-anchor="middle" class="t-muted" font-weight="400">tap: next jump</text>` +
            `<rect x="${Math.min(r.xa, r.xb)}" y="${y1 - r.h - 40}" width="${Math.max(40, Math.abs(r.xb - r.xa))}" height="${r.h + 40}" fill="transparent"/></g>`;
          return;
        }
        let dx = r.xb - xm, dy = y1 - cy; const dl = Math.hypot(dx, dy) || 1; dx /= dl; dy /= dl;
        const bx = r.xb - dx * 16, by = y1 - dy * 16, j = r.j;
        g += `<g class="nl-jump${sel.j === i ? ' sel' : ''}" data-jump="${i}"><rect class="hit" x="${Math.min(r.xa, r.xb)}" y="${y1 - r.h - G.jfs - 26}" width="${Math.max(40, Math.abs(r.xb - r.xa))}" height="${r.h + G.jfs + 22}" rx="14"/>` +
          `<path class="nl-arc" style="stroke-width:7" d="${arcTo(r.xa, y1, xm, cy, r.xb, y1, 10)}"/><polygon class="nl-head" data-tip="${r.xb},${y1}" data-dir="${dx.toFixed(4)},${dy.toFixed(4)}" points="${r.xb},${y1} ${bx - dy * 8},${by + dx * 8} ${bx + dy * 8},${by - dx * 8}"/>`;
        const hid = (j.t === '?' || s.jhide[i]) && !ctx.shown('j' + i), lab = ansTxt(s, j);
        if (hid) g += `<g data-q="j${i}"><rect class="qbox" x="${xm - 40}" y="${y1 - r.h - G.jfs - 22 - (r.up || 0)}" width="80" height="${G.jfs + 16}" rx="10"/><text x="${xm}" y="${y1 - r.h - 14 - G.jfs / 2 + 2 - (r.up || 0)}" font-size="30" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text></g>`;
        else if (j.t === '?' || s.jhide[i]) { SH.push(lab); const w = Math.max(70, lab.length * 18 + 24), fx = /\/\d/.test(lab) ? 18 : 0; g += `<g data-q="j${i}"><rect class="abox" x="${xm - w / 2}" y="${y1 - r.h - G.jfs - 22 - (r.up || 0) - fx}" width="${w}" height="${G.jfs + 16 + fx}" rx="10"/>${ansSVG(xm, y1 - r.h - 14 - G.jfs / 2 - (r.up || 0) - fx / 2, G.jfs + 16 + fx, lab)}</g>`; }
        else if (j.t || j.user) { SH.push(lab); if (!r.noT) g += `<text x="${xm}" y="${y1 - r.h - 12 - (r.up || 0)}" font-size="${G.jfs}" text-anchor="middle" class="nl-jl" pointer-events="none">${esc(lab)}</text>`; }
        g += '</g>';
      });
      if (ctx.preview) { const xa = X(ctx.preview.a), xb = ctx.preview.x, hh = clamp(Math.abs(xb - xa) * 0.5, 36, 130); g += `<path class="nl-arc ghost" d="M${xa} ${G.lineY - 4} Q${(xa + xb) / 2} ${G.lineY - 4 - 2 * hh} ${xb} ${G.lineY - 4}" pointer-events="none"/>`; }
      if (s.dot && ctx.tr && ctx.tr.move) { const x = ctx.preview ? ctx.preview.x : X(s.marker); g += `<g class="nl-dot" pointer-events="none"><circle cx="${x}" cy="${G.lineY}" r="27" class="halo"/><circle cx="${x}" cy="${G.lineY}" r="15"/></g>`; }
      else if (s.marker != null && G.inR(s.marker) && !s.shown) { const x = X(s.marker); g += `<path class="nl-marker" d="M${x} ${G.lineY - 12} l-14 -24 h28 z" pointer-events="none"/>`; }
      def.read(ctx).forEach(it => { if (s.all || s.rev[it.k]) SH.push(it.val); });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${G.H}" xmlns="${NS}" role="img" aria-label="Number line from ${esc(fmtV(s, s.a))} to ${esc(fmtV(s, s.z))}">${g}</svg>`;
      ctx.minFs = ref; size(ctx, W, G.H);
      // colours by stable part id: numbers v<key> (badge + tick), jumps j<i>, marks m<i>
      Object.entries(s.col).forEach(([id, c]) => {
        if (id[0] === 'j') {
          const el = v.box.querySelector(`.nl-jump[data-jump="${id.slice(1)}"]`); if (!el) return;
          el.querySelectorAll('.nl-arc').forEach(a => { a.style.stroke = c; }); el.querySelectorAll('.nl-head').forEach(a => { a.style.fill = c; }); el.querySelectorAll('.nl-jl').forEach(a => { a.style.fill = c; });
        } else if (id[0] === 'm') {
          const el = v.box.querySelector(`.nl-mk[data-mark="${id.slice(1)}"] .nl-mark`); if (el) { el.style.fill = c; el.setAttribute('r', 14); }
        } else {
          const el = v.box.querySelector(`.nl-num[data-tick="${id.slice(1)}"]`); if (!el) return;
          const tick = el.querySelector('.nl-tick'), x = +tick.getAttribute('x1'); tick.style.stroke = c; tick.style.strokeWidth = 7; const cp = G.pts.find(p => p.key === id.slice(1)); if (!cp || !el.querySelector('.nl-lab, [data-q]')) return;
          const r = document.createElementNS(NS, 'rect');
          Object.entries({ x: x - Math.max(44, cp.w + 8) / 2, y: G.y0 + cp.dy - 6, width: Math.max(44, cp.w + 8), height: G.LH + 12, rx: 12, class: 'wy-cf' }).forEach(([a, b]) => r.setAttribute(a, b));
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
    baseVis(ctx, p) {
      const s = ctx.s, G = ctx.G;
      if (s.lmode === 'none') return false; if (s.lmode === 'ends') return Math.abs(p.v - s.a) < 1e-9 || Math.abs(p.v - s.z) < 1e-9;
      if (s.lmode === 'set') return (s.setVals || []).some(x => Math.abs(x - p.v) < 1e-6);
      return G.open ? true : G.thin(p);
    },
    nearest(ctx, x, tol) {
      const G = ctx.G; let best = null, bd = Infinity;
      G.pts.forEach(p => { const d = Math.abs(p.x - x); if (d < bd) { bd = d; best = p; } });
      return best && (tol == null || bd <= tol) ? best : null;
    },
    // a tap acts at once (no pop-up)
    tap(ctx, el) {
      TK.closePops(); if (!el.closest) return;
      if (ctx.s.dot) { const e = el.closest('[data-tick]'), t = e && this.vOf(ctx, e.dataset.tick); if (t != null) ctx.act(() => dotTo(ctx, t)); return; }
      const s = ctx.s, jp = el.closest('[data-jump]'), mk = el.closest('.nl-mk'), tk = el.closest('[data-tick]');
      const jumpTo = t => { const L = land(s); if (!s.jumps.length && s.marker == null) return ctx.act(() => { s.marker = t; ctx.toast(`Start at ${fmtV(s, t)}`); });
        if (Math.abs(L - t) < 1e-9) return ctx.toast('You are already there'); ctx.act(() => { addJump(s, L, t); hopNext(ctx, s.jumps.length - 1); ctx.toast(`Jump ${diffTxt(s, t - L)}`); }); };
      if (jp) { const i = +jp.dataset.jump, j = s.jumps[i], q = j.t === '?' || s.jhide[i];
        return ctx.act(() => { if (q && !ctx.shown('j' + i)) s.rev['j' + i] = true; else { s.jhide[i] = true; s.rev['j' + i] = false; s.all = false; } }); }
      if (mk) { const i = +mk.dataset.mark, m = s.marks[i]; if (m.q) return ctx.act(() => { const on = ctx.shown('m' + i); s.rev['m' + i] = !on; if (on) s.all = false; }); return jumpTo(m.v); }
      if (tk) { const k = tk.dataset.tick; if (isHid(ctx, k)) return ctx.act(() => { s.rev['v' + k] = true; }); const t = this.vOf(ctx, k); if (t != null) return jumpTo(t); }
    },
    mount(ctx) {
      const { v } = ctx; let g = null;
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg()) return;
        const s = ctx.s, qb = e.target.closest('[data-q]'), nj = e.target.closest('[data-nj]'), tk = e.target.closest('[data-tick]'), mk = e.target.closest('.nl-mk');
        if (qb && !s.dot && !ctx.shown(qb.dataset.q)) { TK.closePops(); e.preventDefault(); return ctx.act(() => { s.rev[qb.dataset.q] = true; }); }
        if (nj && !tk && !s.dot) { TK.closePops(); e.preventDefault(); return ctx.act(() => { if (s.shown >= s.jumps.length) return false; hopNext(ctx, s.shown); s.shown++; }); }
        const p = svgPt(ctx.svg(), e), near = this.nearest(ctx, p[0], Math.max(30, ctx.G.u / 2 + 4));
        const startV = mk ? s.marks[+mk.dataset.mark].v : tk ? +tk.dataset.v : null;
        if (s.dot) { g = { x: e.clientX, y: e.clientY, a: Math.abs(p[1] - ctx.G.lineY) < 110 ? s.dot.a : null, el: e.target, moved: false }; if (g.a != null && s.shown > s.dot.n) dotTo(ctx, s.dot.a); return v.box.setPointerCapture(e.pointerId); }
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
          if (ctx.s.dot) { if (nb) ctx.act(() => dotTo(ctx, nb.v)); else ctx.draw(); return; }
          if (nb && Math.abs(nb.v - G0.a) > 1e-9) return ctx.act(() => { addJump(ctx.s, G0.a, nb.v); hopNext(ctx, ctx.s.jumps.length - 1); ctx.toast(`Jump ${diffTxt(ctx.s, nb.v - G0.a)}`); });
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
      { demo: 'tap', say: 'Tap a number to jump there from where you are.', show: ctx => ({ tap: true, pts: [P2S(ctx, def.tx(ctx, 0.8).x, ctx.G.lineY + 20)] }) },
      { demo: 'colour', say: 'Tap a jump to hide its size (?) or show it again.', show: ctx => { const G = ctx.G, r = G.arcs.find(q => q.idx < ctx.s.shown); return { tap: true, pts: [r ? P2S(ctx, (r.xa + r.xb) / 2, G.lineY - r.h) : P2S(ctx, def.tx(ctx, 0.5).x, G.lineY + 20)] }; } },
      { demo: 'field', say: 'The gear changes the line: Start, End and Count by.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Show one jump at a time: the faint jump is the next step of the model; students say it before you tap.',
      'Tap a jump to hide its size (?) and make it the question.',
      'Color jumps with the pen\'s Color parts to compare two strategies.',
      'The line range (Start, End, Count by) is behind the gear; Load this problem sets it from the problem.'],
    coach: [
      { at: ctx => { const p = def.tx(ctx, 0.3); return R2S(ctx, p.x - 40, ctx.G.lineY - 60, 80, ctx.G.H - ctx.G.lineY + 50); }, say: 'Drag from this number to another one to make a jump.', side: 'right' },
      { at: ctx => { const p = def.tx(ctx, 0.8); return R2S(ctx, p.x - 40, ctx.G.lineY - 60, 80, ctx.G.H - ctx.G.lineY + 50); }, say: 'Tap a number to jump there.', side: 'right' },
      HELPBTN],
    geom, fmtV, land,
  };
  void grade;
  TK.define(def);
})();
