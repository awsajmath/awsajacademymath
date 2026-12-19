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
  function fmtV(s, v) {
    if (s.D) { const N = Math.round(Math.abs(v) * s.D), w = Math.floor(N / s.D), r = N % s.D, sg = v < -1e-9 ? '−' : ''; return sg + (w ? (r ? `${w} ${r}/${s.D}` : String(w)) : r ? `${r}/${s.D}` : '0'); }
    const st = stepOf(s), places = s.fixed != null ? s.fixed : Math.min(6, Math.max(dpl(st), dpl(s.a)));
    if (Math.abs(v) < 1e-9) v = 0;
    return v.toLocaleString('en-US', { minimumFractionDigits: s.fixed != null ? places : 0, maximumFractionDigits: places }).replace('-', '−');
  }
  const stepOf = s => s.D ? 1 / s.D : s.step;
  const diffTxt = (s, d) => (d >= 0 ? '+' : '−') + fmtV(s, Math.abs(d)).replace('−', '');
  const ansTxt = (s, j) => j.t === '?' ? (j.ans != null ? String(j.ans) : diffTxt(s, j.b - j.a)) : (j.t || diffTxt(s, j.b - j.a));

  function geom(s, W = W0, ak = 1) {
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
    arcs.forEach(r => { r.h = clamp(Math.abs(r.xb - r.xa) * 0.5, 36, 130) * ak; });
    // the jumps about as tall as the tallest (each at most 0.9 times as tall as it is wide): the next jump fills the room kept for them
    const mh0 = arcs.length ? Math.max(...arcs.map(r => r.h)) : 0;
    arcs.forEach(r => { r.h = Math.max(r.h, Math.min(mh0, Math.abs(r.xb - r.xa) * 0.9)); });
    // the room over the line is for every jump the model has (shown or not): revealing one draws it in place, the line never moves
    const jfs = Math.max(30, fs), top = arcs.length ? Math.max(...arcs.map(r => r.h)) + jfs + 34 : s.marks.some(m => m.t != null && m.t !== '') ? 52 : 40;
    const lineY = top + 24, y0 = lineY + 30, H = y0 + LH + 14 + (halfOn(s) ? Math.round(fs * 0.8) + 16 : 0);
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

  /* ---------------- Show me (M18, Tim 11 Dec; tk.js "Show me | Try it"): the problem's own numbers, 3 to 6 steps, one move
     a step, landing on the answer and saying why. Jumps (the problem's, or made from its sum: 12 − 5 = back 2 to 10, then
     back 3), or one "?" mark (count the steps to the arrow). Small jumps (1 to 5 on a line of ones) can hop one at a time. */
  const C_Y = '#f5c84c', C_P = ['#e07a1f', '#1e8a4c', '#7b4fd1'], C_A = '#1857b8';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const PC = ['o', 'g', 'p'];
  function sumJumps(S, ex, grade) {
    if (!ex || (ex.op !== '+' && ex.op !== '-')) return null;
    const a = ex.a, r0 = ex.r, b = ex.miss === 'b' ? (Number.isFinite(r0) ? Math.abs(r0 - a) : NaN) : ex.b;
    if (!Number.isFinite(a) || !Number.isFinite(b) || b <= 0) return null;
    const d = ex.op === '+' ? 1 : -1, r = a + d * b;
    if (Math.min(a, r) < S.a - 1e-9 || Math.max(a, r) > S.z + 1e-9) return null;
    const st = stepOf(S), on = v => Math.abs(v / st - Math.round(v / st)) < 1e-6 || S.D;
    if (!on(a) || !on(r)) return null;
    const I = Number.isInteger(a) && Number.isInteger(b), young = /^(PK|K|G1|G2)$/.test(grade || '');
    if (ex.miss === 'b') return [[a, r]];
    // make a ten first (12 − 5: back 2 to 10, then back 3), the way the early grades teach it
    if (I && young && b < 10 && a % 10) { const t = d > 0 ? Math.ceil(a / 10) * 10 : Math.floor(a / 10) * 10; if (d > 0 ? t < r : t > r) return [[a, t], [t, r]]; }
    // tens, then ones (34 + 25: on 20 to 54, then on 5)
    if (I && b > 10 && b < 100 && b % 10 && st <= 1) { const t = a + d * Math.floor(b / 10) * 10; return [[a, t], [t, r]]; }
    return [[a, r]];
  }
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start), ex = P.ex && P.ex.op !== '*' && P.ex.op !== '/' ? P.ex : null, F = v => fmtV(S0, v);
    let J = (S0.jumps || []).map(j => ({ a: j.a, b: j.b, t: j.t }));
    if (!J.length && !(S0.marks || []).some(m => m.q)) { const sj = sumJumps(S0, ex, P.grade); if (sj) J = sj.map(([a, b]) => ({ a, b, t: '' })); }
    if (!(S0.jumps || []).length && /\bround/i.test(P.text || '')) { const rd = roundDemo(S0, P, F); if (rd) return rd; }
    if (J.length) return jumpDemo(ctx, P, S0, J, ex, F);
    const qm = (S0.marks || []).map((m, i) => Object.assign({ i }, m)).filter(m => m.q);
    if (qm.length === 1) return markDemo(ctx, S0, qm[0], F);
    const hv = Object.keys(S0.hide || {}).map(k => +k / 1e6).filter(v => v >= S0.a - 1e-9 && v <= S0.z + 1e-9).sort((x, y) => x - y);
    if (hv.length && !qm.length && /complete|fill|missing/i.test(P.text || '')) return fillDemo(ctx, S0, hv, F);
    return null;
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
    if (mk.length !== 1) return null;
    const v = mk[0].v, lo = fx(Math.floor(v / pl + 1e-9) * pl), hi = fx(lo + pl), half = fx(lo + pl / 2), up = v >= half - 1e-9, r = up ? hi : lo;
    if (lo < S0.a - 1e-9 || hi > S0.z + 1e-9) return null;
    const exact = Math.abs(v - half) < 1e-9;
    const hm = (S0.marks || []).findIndex(x => Math.abs(x.v - half) < 1e-9);
    const steps = [
      { say: `Find ${SP('y', F(v))} on the line.`, run: S => { S.col = Object.assign({}, S.col, { ['m' + mk[0].i]: C_Y }); } },
      { say: `It is between ${SP('o', F(lo))} and ${SP('o', F(hi))}.`, run: S => { S.col['v' + key(lo)] = C_P[0]; S.col['v' + key(hi)] = C_P[0]; S.flip = Object.assign({}, S.flip); [lo, hi].forEach(x => { if (S.hide) delete S.hide[key(x)]; }); } },
      { say: `Halfway is ${SP('g', F(half))}.`, run: S => { S.col['v' + key(half)] = C_P[1]; if (hm >= 0) S.col['m' + hm] = C_P[1]; S.marker = half; } },
      { say: exact ? `${F(v)} is exactly halfway. We round up to ${SP('a', F(r))}.` : `${F(v)} is ${up ? 'after' : 'before'} halfway. It is closer to ${SP('a', F(r))}.`,
        run: S => { S.jumps = [{ a: v, b: r, t: '' }]; S.shown = 1; S.col['j0'] = C_A; S.col['v' + key(r)] = C_A; }, anim: c => hopJ(c, [0]) },
      { say: `So ${F(v)} rounds to ${SP('a', F(r))}.`, run: S => { S.col['v' + key(r)] = C_A; } },
    ];
    return { eq: null, steps };
  }
  // a line with numbers to fill in (20, ?, 22, ?, 24): count by the line's step and say each missing number
  function fillDemo(ctx, S0, hv, F) {
    const st = stepOf(S0), n = Math.round((S0.z - S0.a) / st); if (!(n >= 1) || n > 24) return null;
    const D = Array.from({ length: n }, (_, x) => ({ a: S0.a + x * st, b: S0.a + (x + 1) * st, t: '' }));
    const steps = [
      { say: `The line goes from ${SP('y', F(S0.a))} to ${SP('y', F(S0.z))}.`, run: S => { S.col = Object.assign({}, S.col, { ['v' + key(S0.a)]: C_Y, ['v' + key(S0.z)]: C_Y }); } },
      { say: `Each step is ${SP('o', S0.D ? '1/' + S0.D : F(st))}. Count on.`, run: S => { S.jumps = [Object.assign({}, D[0])]; S.shown = 1; S.col['j0'] = C_P[0]; }, anim: c => hopJ(c, [0]) },
      { say: `The missing numbers are ${hv.map(v => SP('a', F(v))).join(', ')}.`, run: S => { S.jumps = D.map(x => Object.assign({}, x)); S.shown = D.length; D.forEach((_, i) => { S.col['j' + i] = C_P[0]; }); hv.forEach(v => { S.rev['v' + key(v)] = true; S.col['v' + key(v)] = C_A; }); }, anim: c => hopJ(c, D.map((_, i) => i).slice(1)) },
    ];
    return { eq: null, steps };
  }
  function jumpDemo(ctx, P, S0, J, ex, F) {
    const a0 = J[0].a, rEnd = J[J.length - 1].b, dir = Math.sign(rEnd - a0) || 1, sizes = J.map(j => j.b - j.a);
    const same = sizes.every(x => Math.abs(x - sizes[0]) < 1e-9), many = J.length > 4 && same;
    // the problem's sum, when these jumps are its working: start at a, land on its answer
    let E = null;
    if (ex) { const b = ex.miss === 'b' ? Math.abs(ex.r - ex.a) : ex.b, r = ex.op === '+' ? ex.a + b : ex.a - b;
      if (Math.abs(ex.a - a0) < 1e-9 && Math.abs(r - rEnd) < 1e-9) E = { a: ex.a, b, r, op: ex.op, miss: ex.miss }; }
    const st = stepOf(S0), unitable = !S0.D && Math.abs(st - 1) < 1e-9 && J.every(j => Number.isInteger(j.a) && Number.isInteger(j.b) && Math.abs(j.b - j.a) <= 5) && J.reduce((t, j) => t + Math.abs(j.b - j.a), 0) <= 12 && !many && J.some(j => Math.abs(j.b - j.a) > 1);
    const unit = unitable && !!ctx.nlUnit;
    // the jumps drawn: one per jump, or (Hops of 1) one hop of 1 for each 1
    const D = [], of = [];
    J.forEach((j, k) => { const L = j.t && !/^[+−-]?\s*\d/.test(j.t) ? j.t : '';
      if (unit) { const sg = Math.sign(j.b - j.a); for (let x = j.a; x !== j.b; x += sg) { D.push({ a: x, b: x + sg, t: '' }); of.push(k); } }
      else { D.push({ a: j.a, b: j.b, t: L || j.t || diffTxt(S0, j.b - j.a) }); of.push(k); } });
    const ones = J.every(j => Math.abs(Math.abs(j.b - j.a) - 1) < 1e-9);
    const split = !!E && !E.miss && !ones && J.length >= 2 && J.length <= 3 && sizes.every(x => Math.sign(x) === dir) && Math.abs(Math.abs(rEnd - a0) - E.b) < 1e-9;
    const pc = k => split || (J.length <= 3 && !same) ? PC[k % 3] : 'o', col = k => C_P[['o', 'g', 'p'].indexOf(pc(k))];
    const steps = [], hid = S0.hide || {};
    const upto = k => D.reduce((n, x, i) => of[i] <= k ? i + 1 : n, 0);    // the drawn jumps up to jump k
    const set = (S, k) => {     // the state with jumps 0..k shown (k = -1: none)
      S.jumps = D.map(x => Object.assign({}, x)); S.shown = upto(k); S.marker = a0;
      S.col = Object.assign({}, S.col); S.col['v' + key(a0)] = C_Y;
      D.forEach((x, i) => { if (of[i] <= k) S.col['j' + i] = col(of[i]); });
      for (let q = 0; q <= k; q++) { const v = J[q].b; if (hid[key(v)]) S.rev['v' + key(v)] = true; }
    };
    steps.push({ say: `Start at ${SP('y', F(a0))}.`, run: S => set(S, -1) });
    const andL = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
    if (split) steps.push({ say: `Split ${SP('y', F(E.b))} into ${andL(J.map((j, k) => SP(pc(k), F(Math.abs(j.b - j.a)))))}.` + (Math.abs(J[0].b / 10 - Math.round(J[0].b / 10)) < 1e-9 && J[0].b !== 0 ? ` ${F(Math.abs(sizes[0]))} takes us to ${F(J[0].b)}.` : ''), run: S => set(S, -1) });
    const chained = J.every((j, k) => !k || Math.abs(j.a - J[k - 1].b) < 1e-9);
    const isEnd = v => Math.abs(v - rEnd) < 1e-9, ansHit = (P.ans || []).some(v => Math.abs(v - rEnd) < 1e-9), landTxt = v => isEnd(v) && (E || (chained && ansHit)) ? SP('a', F(v)) : F(v);
    const say1 = (j, k) => { const d = j.b - j.a, sz = F(Math.abs(d)), raw = (j.t || '').trim(), bare = raw.replace(/^[+−-]\s*/, '');
      const lab = raw && !/^[+−-]?\s*\d[\d,]*(\.\d+)?$/.test(raw) ? bare : '';
      const from = chained || !k ? '' : `From ${F(j.a)}, j`;
      const hopL = unit && Math.abs(d) > 1 ? `: ${Array.from({ length: Math.abs(d) }, (_, x) => F(j.a + Math.sign(d) * (x + 1))).join(', ')}` : '';
      const verb = (from || 'J') + 'ump';
      if (lab && /^[A-Za-z]/.test(lab) && !/^(QR|dh|\$)/.test(lab)) return `${verb} ${SP(pc(k), lab)}. We land on ${landTxt(j.b)}.`;
      return `${verb} ${d < 0 ? 'back' : 'on'} ${SP(pc(k), lab || sz)}${k && split && J.length === 2 ? ' more' : ''}${hopL}. We land on ${landTxt(j.b)}.`; };
    const anim = ks => c => hopJ(c, D.map((_, i) => i).filter(i => ks.includes(of[i])));
    if (many) {
      steps.push({ say: say1(J[0], 0), run: S => set(S, 0), anim: anim([0]) });
      const rest = J.slice(1).map((_, k) => k + 1);
      steps.push({ say: `Keep jumping ${SP('o', diffTxt(S0, sizes[0]))}: ${J.slice(1).map(j => landTxt(j.b)).join(', ')}.`, run: S => set(S, J.length - 1), anim: anim(rest) });
    } else if (J.length <= 5) J.forEach((j, k) => steps.push({ say: say1(j, k), run: S => set(S, k), anim: anim([k]) }));
    else return null;
    // the last step: why, then the answer (blue)
    if (E) {
      const parts = J.map((j, k) => SP(pc(k), F(Math.abs(j.b - j.a)))), opw = E.op === '+' ? 'on' : 'back';
      const why = E.miss ? `The jump is ${SP('a', F(E.b))}.` : split ? `${parts.join(' + ')} = ${F(E.b)}. We jumped ${opw} ${F(E.b)}.` : ones && J.length === E.b ? `We counted ${opw} ${F(E.b)}.` : `We jumped ${opw} ${F(E.b)} from ${F(E.a)}.`;
      const so = E.miss ? `So ${F(E.a)} ${E.op === '+' ? '+' : '−'} ${SP('a', F(E.b))} = ${F(E.r)}.` : `So ${F(E.a)} ${E.op === '+' ? '+' : '−'} ${F(E.b)} = ${SP('a', F(E.r))}.`;
      steps.push({ say: `${why}<br>${so}`, run: S => { set(S, J.length - 1); S.col['v' + key(rEnd)] = C_A; } });
    } else if (!many && TK.FJ && (() => { const FJ = TK.FJ, Q = FJ.parse(); if (!Q || Q.op !== '+' || Q.n.length !== J.length || J.some((j, k) => Math.abs((j.b - j.a) * Q.d - Q.n[k]) > 1e-6)) return false;
      // Tim 14 Dec (3/8 + 4/8): after the jumps, put the parts together, in the jumps' own colors (FJ)
      const W = n => FJ.words(n, Q.d), un = n => FJ.unit(Q.d, n);
      steps.push({ say: `Put them together: ${Q.n.map((n, k) => SP(pc(k), W(n))).join(' + ')} = ${SP('a', W(Q.total))}.` + TK.EQ.end(`Same size parts: add the ${un(2)}.`, `${Q.n.map(n => '<b>' + n + '</b> ' + un(n)).join(' plus ')} is <b>${Q.total}</b> ${un(Q.total)}.`),
        run: S => { set(S, J.length - 1); S.col['v' + key(rEnd)] = C_A; } });
      return true; })()) { /* the join step */ }
    else if (chained && ansHit) { const L = steps[steps.length - 1], r0 = L.run; L.say += ' That is the answer.'; L.run = S => { r0(S); S.col['v' + key(rEnd)] = C_A; }; }
    if (steps.length > 6 && split) steps.splice(1, 1);
    const eq = E ? done => E.miss ? `${TK.EQ.g(F(E.a))}${TK.EQ.op(E.op)}${TK.EQ.a(F(E.b), done)}<span class="eq-op">=</span>${TK.EQ.g(F(E.r))}`
      : `${TK.EQ.g(F(E.a))}${TK.EQ.op(E.op)}${TK.EQ.g(F(E.b))}<span class="eq-op">=</span>${TK.EQ.a(F(E.r), done)}` : null;
    return { eq, steps, opt: unitable ? { label: 'Hops of 1', on: unit, set: v => { ctx.nlUnit = v; } } : null };
  }
  function markDemo(ctx, S0, m, F) {
    const st = stepOf(S0), v = m.v, ansT = m.ans != null ? String(m.ans) : F(v);
    // count from the nearer end the line writes (or the nearest written number before the mark)
    // a mark on an end of the line (5, 10, 15, ? on 0 to 20) is counted to from the other end
    const fromA = Math.abs(v - S0.z) < 1e-9 ? true : Math.abs(v - S0.a) < 1e-9 ? false : v - S0.a <= S0.z - v, from = fromA ? S0.a : S0.z, k = Math.round(Math.abs(v - from) / st), sg = fromA ? 1 : -1;
    if (!(k >= 1) || k > 400) return null;
    const unitHops = k <= 10, D = unitHops ? Array.from({ length: k }, (_, x) => ({ a: from + sg * x * st, b: from + sg * (x + 1) * st, t: '' })) : [{ a: from, b: v, t: (sg > 0 ? '+' : '−') + F(k * st).replace('−', '') }];
    const part = S0.D ? `Each whole has ${SP('o', S0.D)} equal parts. Each part is ${SP('o', '1/' + S0.D)}.` : `Each step is ${SP('o', F(st))}.`;
    const steps = [
      { say: `The line goes from ${SP('y', F(S0.a))} to ${SP('y', F(S0.z))}.`, run: S => { S.col = Object.assign({}, S.col, { ['v' + key(S0.a)]: C_Y, ['v' + key(S0.z)]: C_Y }); } },
      { say: part, run: S => { S.jumps = [{ a: S0.a, b: S0.a + st, t: '' }]; S.shown = 1; S.col['j0'] = C_P[0]; }, anim: c => hopJ(c, [0]) },
      { say: unitHops ? `Count ${fromA ? 'on' : 'back'} from ${F(from)}: ${D.map(x => F(x.b)).slice(0, -1).concat([SP('a', ansT)]).join(', ')}.` : `Count ${F(k)} steps ${fromA ? 'on' : 'back'} from ${F(from)}.`,
        run: S => { S.jumps = D.map(x => Object.assign({}, x)); S.shown = D.length; D.forEach((_, i) => { S.col['j' + i] = C_P[0]; }); }, anim: c => hopJ(c, D.map((_, i) => i)) },
      { say: `The missing number is ${SP('a', ansT)}.`, run: S => { S.rev['m' + m.i] = true; } },
    ];
    return { eq: null, steps };
  }

  const def = {
    key: 'numberline', title: 'Number line', icon: '📏', place: 'band', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-nl',
    demo,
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
      const half = D || C.open ? null : halfOf(C, a, z, setVals, marks);
      return { a, z, step, D, open: !!C.open, fixed, setVals, half, lmode: setVals ? 'set' : ['all', 'ends', 'none'].includes(C.labels) ? C.labels : 'all',
        marks, jumps, shown: 0, marker: null, hide, flip: {}, jhide: {} };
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
      const h = nums(cfg.hide); A.vals.forEach(v => { if (A.hit(v) && !h.some(x => Math.abs(x - v) < 1e-9)) h.push(v); });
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
        const nOn = X => X.pts.filter(p => X.thin(p)).length, n1 = nOn(G1); let Gn = geom(s, wn);
        if (nOn(Gn) < n1) { let lo = wn, hi = G.W; for (let b = 0; b < 6; b++) { const m = (lo + hi) / 2; if (nOn(geom(s, m)) < n1) lo = m; else hi = m; } Gn = geom(s, hi); if (hi >= G.W - 4) break; }
        G = Gn;
      }
      // still height to spare: the jumps grow taller (up to 2 x) into it
      if (G.arcs.length && rm.w > 60 && rm.h > 40) { const sp = G.W * rm.h / rm.w - G.H, mh = Math.max(1, ...G.arcs.map(r => r.h)); if (sp > 8) G = geom(s, G.W, Math.min(2, 1 + sp / mh)); }
      const X = G.X, W = G.W, sel = ctx.sel || {};
      ctx.G = G;
      let g = ''; const SH = ctx._shows = [];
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
      // the problem's start (the first jump's start) and the ends of the jumps on show are always written (Load shows what the
      // problem gives, TOOLS_PLAN decision 4), unless the line shows no numbers
      const base = p => s.lmode !== 'none' && (p.key === firstA || ends.has(p.key)) ? true : s.lmode === 'none' ? false : s.lmode === 'ends' ? (Math.abs(p.v - s.a) < 1e-9 || Math.abs(p.v - s.z) < 1e-9)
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
        if (qm && qm.ans != null && String(qm.ans) !== fmtV(s, p.v)) { g += `<text x="${p.x}" y="${G.lineY - 30}" font-size="${G.fs}" text-anchor="middle" class="t-ink" font-weight="700" pointer-events="none">${esc(fmtV(s, p.v))}</text>`; SH.push(fmtV(s, p.v)); }
        if (isHid(ctx, p.key) && !qAt.has(p.key)) g += `<rect class="qbox" data-q="v${p.key}" x="${p.x - 34}" y="${G.y0 - 4}" width="68" height="${G.LH + 8}" rx="10"/><text x="${p.x}" y="${G.y0 + G.LH / 2 + 2}" font-size="32" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`;
        // a "?" number once shown is an answer: blue (Tim: answers in blue)
        else if (!qAt.has(p.key) && (base(p) !== !!s.flip[p.key] || (s.hide[p.key] && ctx.shown('v' + p.key)))) { g += `<g pointer-events="none" class="nl-lab"${s.hide[p.key] ? ' style="--good:var(--dm-blue)"' : ''}>${label(s, G, p.v, p.x, G.y0, s.hide[p.key] ? 'atxt' : 't-ink')}</g>`; SH.push(fmtV(s, p.v)); }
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
          const near = s.marks.some((o, oi) => oi !== mi && !o.q && Math.abs(X(o.v) - x) < fmtV(s, m.v).length * G.fs * 0.6), up = near && mi % 2;
          g += `<text x="${x}" y="${G.lineY - 26 - (up ? G.fs + 6 : 0)}" font-size="${G.fs}" text-anchor="middle" class="nl-mt" pointer-events="none">${esc(fmtV(s, m.v))}</text>`; SH.push(fmtV(s, m.v));
        }
        if (m.t != null && m.t !== '') g += `<text x="${x}" y="${G.lineY - 26}" font-size="${G.fs}" text-anchor="middle" class="nl-mt" pointer-events="none">${esc(m.t)}</text>`;
        if (m.q) {
          const k = 'm' + mi, on = ctx.shown(k), ans = m.ans != null ? String(m.ans) : null, w = Math.max(68, (ans ? ans.length * 18 : fmtV(s, m.v).length * 18) + 26), h = G.LH + 10, y = G.y0 - 6;
          g += `<g data-q="${k}" class="nl-q"><rect class="${on ? 'abox' : 'qbox'}" x="${x - w / 2}" y="${y}" width="${w}" height="${h}" rx="10"/>` +
            (on ? (SH.push(ans != null ? String(ans) : fmtV(s, m.v)), ans != null ? ansSVG(x, y + h / 2, h, ans) : label(s, G, m.v, x, y + 4, 'atxt')) : `<text x="${x}" y="${y + h / 2 + 2}" font-size="34" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`) + '</g>';
        }
        g += '</g>';
      });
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
          `<path class="nl-arc" d="${arcTo(r.xa, y1, xm, cy, r.xb, y1, 10)}"/><polygon class="nl-head" data-tip="${r.xb},${y1}" data-dir="${dx.toFixed(4)},${dy.toFixed(4)}" points="${r.xb},${y1} ${bx - dy * 8},${by + dx * 8} ${bx + dy * 8},${by - dx * 8}"/>`;
        const hid = (j.t === '?' || s.jhide[i]) && !ctx.shown('j' + i), lab = ansTxt(s, j);
        if (hid) g += `<g data-q="j${i}"><rect class="qbox" x="${xm - 40}" y="${y1 - r.h - G.jfs - 22}" width="80" height="${G.jfs + 16}" rx="10"/><text x="${xm}" y="${y1 - r.h - 14 - G.jfs / 2 + 2}" font-size="30" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text></g>`;
        else if (j.t === '?' || s.jhide[i]) { SH.push(lab); const w = Math.max(70, lab.length * 18 + 24); g += `<g data-q="j${i}"><rect class="abox" x="${xm - w / 2}" y="${y1 - r.h - G.jfs - 22}" width="${w}" height="${G.jfs + 16}" rx="10"/>${ansSVG(xm, y1 - r.h - 14 - G.jfs / 2, G.jfs + 16, lab)}</g>`; }
        else if (j.t || j.user) SH.push(lab), g += `<text x="${xm}" y="${y1 - r.h - 12}" font-size="${G.jfs}" text-anchor="middle" class="nl-jl" pointer-events="none">${esc(lab)}</text>`;
        g += '</g>';
      });
      if (ctx.preview) { const xa = X(ctx.preview.a), xb = ctx.preview.x, hh = clamp(Math.abs(xb - xa) * 0.5, 36, 130); g += `<path class="nl-arc ghost" d="M${xa} ${G.lineY - 4} Q${(xa + xb) / 2} ${G.lineY - 4 - 2 * hh} ${xb} ${G.lineY - 4}" pointer-events="none"/>`; }
      if (s.marker != null && G.inR(s.marker) && !s.shown) { const x = X(s.marker); g += `<path class="nl-marker" d="M${x} ${G.lineY - 12} l-14 -24 h28 z" pointer-events="none"/>`; }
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
        if (qb && !ctx.shown(qb.dataset.q)) { TK.closePops(); e.preventDefault(); return ctx.act(() => { s.rev[qb.dataset.q] = true; }); }
        if (nj && !tk) { TK.closePops(); e.preventDefault(); return ctx.act(() => { if (s.shown >= s.jumps.length) return false; hopNext(ctx, s.shown); s.shown++; }); }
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
