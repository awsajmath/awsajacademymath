/* Kit tool: base10, the Move blocks mode (Ana, 28 Dec: "you have the freedom to move them over and it puts them into 10, or bind
   them together to make them a group, to regroup or to exchange"). Loaded after tk/base10.js; it adds to that tool and changes none
   of its other modes. The switch-row button "Move blocks" (tk.js, def.blocksMode) opens an open mat with the problem's blocks:
     drag a block anywhere; let go on the same kind of block and they join into a group that moves as one; at 10 the group is
     exchanged for 1 of the next place (what is over 10 stays); draw a ring around blocks to join them, or to pick up a mix;
     tap a block: Break into 10, or Take apart for a group (a double tap does it at once);
     the block box: tap or drag a block out to add it, drag a block back in (or off the mat) to take it away.
   State: s.fm = { p: [{ i, e, n, x, y, c }], w, h, v, id, was }: a piece is n blocks of place e joined together, x and y in small
   cubes; w x h the room the blocks were laid out for; v goes up when the mat is laid out again; was: the mat before. */
(function () {
  'use strict';
  const TK = window.AwsajTK, D = TK && TK.defs && TK.defs.base10; if (!D || !D.look) return;
  const { esc, clamp, T, NS, svgPt, size } = TK.util, { blockG, PL, exps, N, fmtU, plural } = D.look;
  const on = ctx => !!(ctx.s && ctx.s.fm && ctx.mode === 'try' && !ctx.tr), MAXP = 40, G1 = 0.6, r2 = v => Math.round(v * 100) / 100;
  const kOf = (s, e) => clamp(e + s.off, 0, 3), top = s => 3 - s.off, still = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // the size of a piece in small cubes: ones joined make a stick, tens lie side by side, hundreds stack up like the layers of a thousand
  const dim = (k, n) => k === 0 ? [1, n] : k === 1 ? [n, 10] : k === 2 ? [10 + 0.4 * (n - 1), 10 + 0.4 * (n - 1)] : [14, 14];
  const slot = (k, i, n) => k === 0 ? [0, i] : k === 1 ? [i, 0] : k === 2 ? [0.4 * i, 0.4 * (n - 1 - i)] : [0, 0];      // block i of a piece of n
  const box = (s, p) => { const [w, h] = dim(kOf(s, p.e), p.n); return [p.x, p.y, w, h]; };
  const at = (s, i) => s.fm.p.find(p => p.i === i), count = (s, e, L) => (L || s.fm.p).reduce((a, p) => a + (p.e === e ? p.n : 0), 0);
  const units = s => s.fm.p.reduce((a, p) => a + p.n * Math.pow(10, p.e - s.lo), 0), places = s => { const o = []; for (let e = s.lo; e <= top(s); e++) o.push(e); return o; };
  const nm = (e, n) => PL[e][n === 1 ? 1 : 2], piece = (s, e, n, x, y, c) => { const p = { i: ++s.fm.id, e, n, x, y }; if (c) p.c = c; return p; };

  /* ---------------- laying the blocks out: a column a place, the biggest on the left; ones in rows of 5 */
  function rowOf(s, L, c2, c3, per) {
    const out = []; let x = 0, H = 0;
    places(s).reverse().forEach(e => {
      const k = kOf(s, e), P = L.filter(p => p.e === e), one = P.filter(p => p.n === 1), grp = P.filter(p => p.n > 1); if (!P.length) return;
      const [w, h] = dim(k, 1), per1 = k === 0 ? per : k === 1 ? 10 : k === 2 ? c2 : c3, g = k > 1 ? 1 : G1; let mw = 0, mh = 0;
      one.forEach((p, i) => { const c = i % per1, r = Math.floor(i / per1), px = c * (w + g) + (k === 1 && c >= 5 ? g : 0), py = r * (h + g) + (k === 0 ? Math.floor(r / 2) * g : 0); out.push([p, x + px, py]); mw = Math.max(mw, px + w); mh = Math.max(mh, py + h); });
      grp.forEach(p => { const [a, b] = dim(k, p.n); if (mw) mw += 1; out.push([p, x + mw, 0]); mw += a; mh = Math.max(mh, b); });
      x += mw + 2; H = Math.max(H, mh);
    });
    return { out, w: Math.max(0, x - 2), h: H };
  }
  // no block has been moved since the mat was laid out
  const sigOf = f => f.p.map(p => [p.i, p.n, p.x, p.y].join()).join(' '), pure = s => !!s.fm.sig && sigOf(s.fm) === s.fm.sig;
  function arrange(ctx, rows) {
    const s = ctx.s, m = area(ctx, s), R0 = rows.filter(r => r.length); let best = null;
    if (R0.length) [1, 2, 3, 5].forEach(c2 => [1, 2, 3].forEach(c3 => (R0.length > 1 ? [0, 1] : [0]).forEach(side => {
      const R = R0.map(r => rowOf(s, r, c2, c3, 5)), gap = 2.5, w = side ? R.reduce((a, r) => a + r.w, 0) + gap * 2 * (R.length - 1) : Math.max(...R.map(r => r.w)), h = side ? Math.max(...R.map(r => r.h)) : R.reduce((a, r) => a + r.h, 0) + gap * (R.length - 1);
      const u = Math.min(m.w * 0.82 / w, (m.h - 28) * 0.86 / h, 34); if (!best || u > best.u * 1.02) best = { u, R, side, w, h, gap };
    })));
    const u = best ? best.u : 30, f = s.fm; f.w = m.w / u; f.h = m.h / u; f.v = (f.v || 0) + 1; if (!best) return;
    let x = (f.w - best.w) / 2, y = (f.h - 26 / u - best.h) / 2;      // (the line of words is under them)
    best.R.forEach(r => { r.out.forEach(([p, a, b]) => { p.x = r2(x + a); p.y = r2(y + b); }); if (best.side) x += r.w + best.gap * 2; else y += r.h + best.gap; }); f.r = [m.w, m.h]; f.sig = sigOf(f);
  }
  /* the mat's room on screen: the block box is under it (a wide room: beside it) */
  function area(ctx, s) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, W = rm.w > 40 ? rm.w : 640, H = rm.h > 40 ? rm.h : 420, side = W > H * 1.5, E = trayE(s);
    const t = side ? clamp(W * 0.13, 84, 130) : clamp(H * 0.2, 62, 92); return { W, H, side, t, E, w: side ? W - t - 8 : W, h: side ? H : H - t - 8 };
  }
  const trayE = s => { const hi = Math.max(s.hi, Math.min(top(s), s.lo + 1), ...s.fm.p.map(p => p.e)); return places(s).filter(e => e <= hi).reverse(); };
  /* where the mat's (0, 0) is and how big a small cube is. It stays as it is while the class works; a new room or a new layout fits all in */
  function view(ctx) {
    const s = ctx.s, f = s.fm, m = area(ctx, s), o = ctx._mvV, B = f.p.map(p => box(s, p)), inn = v => B.every(b => b[0] >= v.x - 0.05 && b[1] >= v.y - 0.05 && b[0] + b[2] <= v.x + m.w / v.u + 0.05 && b[1] + b[3] <= v.y + m.h / v.u + 0.05);
    if (o && o.v === f.v && Math.abs(o.m.w / m.w - 1) < 0.06 && Math.abs(o.m.h / m.h - 1) < 0.06 && inn(o)) return Object.assign(o, { now: m });
    const x0 = Math.min(0, ...B.map(b => b[0] - 0.5)), y0 = Math.min(0, ...B.map(b => b[1] - 0.5)), x1 = Math.max(f.w, ...B.map(b => b[0] + b[2] + 0.5)), y1 = Math.max(f.h, ...B.map(b => b[1] + b[3] + 0.5));
    const u = Math.min(m.w / (x1 - x0), m.h / (y1 - y0), 60);
    return (ctx._mvV = { v: f.v, m, now: m, u, x: x0 - (m.w / u - (x1 - x0)) / 2, y: y0 - (m.h / u - (y1 - y0)) / 2 });
  }
  const seen = v => [v.x, v.y, v.now.w / v.u, v.now.h / v.u];
  const keep = (v, x, y, w, h) => { const [a, b, W, H] = seen(v); return [r2(clamp(x, a + 0.2, Math.max(a + 0.2, a + W - w - 0.2))), r2(clamp(y, b + 0.2, Math.max(b + 0.2, b + H - h - 0.2)))]; };
  /* a free place for w x h, the nearest to x, y; with none the mat gets more room (the blocks are drawn smaller) */
  function room4(ctx, w, h, x, y) {
    const s = ctx.s, f = s.fm;
    for (let t = 0; t < 12; t++) {
      const v = view(ctx), [a, b, W, H] = seen(v), B = f.p.map(p => box(s, p)); let best = null; if (v.u < 4.5) return null;
      const st = Math.max(0.5, Math.min(W, H) / 60), try1 = (px, py) => { const d = Math.hypot(px - x, py - y); if (best && d >= best.d) return; if (B.every(q => px + w + 0.45 <= q[0] || q[0] + q[2] + 0.45 <= px || py + h + 0.45 <= q[1] || q[1] + q[3] + 0.45 <= py)) best = { d, px, py }; };
      if (w + 0.4 <= W && h + 0.4 <= H) { try1(...keep(v, x, y, w, h)); for (let py = b + 0.3; py <= b + H - h - 0.1; py += st) for (let px = a + 0.3; px <= a + W - w - 0.1; px += st) try1(px, py); }
      if (best) return [r2(best.px), r2(best.py)];
      f.x0 = 0; f.w = Math.max(f.w, W) * 1.14; f.h = Math.max(f.h, H) * 1.14; f.v++;
    }
    return null;
  }

  /* ---------------- the moves (each returns false when it cannot happen). ctx._mvA: how the blocks got there, for the picture */
  const lift = s => Math.min(...s.fm.p.map(p => p.e).filter(e => e < top(s) && count(s, e) >= 10));      // the smallest place with 10 (Infinity: none)
  // 10 of a place -> 1 of the next, as often as the pieces L hold it; what is over stays where it was
  function make(ctx, L, x, y) {
    const s = ctx.s, f = s.fm, e = L[0].e, k = kOf(s, e), m = Math.floor(count(s, e, L) / 10); if (!m || e >= top(s)) return false;
    const from = [], cs = new Set(); let need = m * 10;
    L.slice().sort((a, b) => b.n - a.n).forEach(p => { const u = Math.min(need, p.n); if (!u) return; need -= u; cs.add(p.c || ''); for (let j = p.n - u; j < p.n; j++) { const q = slot(k, j, p.n); from.push([p.x + q[0], p.y + q[1]]); } p.n -= u; });
    f.p = f.p.filter(p => p.n > 0);
    const [w, h] = dim(kOf(s, e + 1), 1), mx = from.reduce((a, q) => a + q[0], 0) / from.length, my = from.reduce((a, q) => a + q[1], 0) / from.length, an = [];
    for (let i = 0; i < m; i++) { const g = room4(ctx, w, h, x != null ? x : mx - w / 2, y != null ? y : my - h / 2) || [mx, my], p = piece(s, e + 1, 1, g[0], g[1], cs.size === 1 ? [...cs][0] : ''); f.p.push(p); an.push({ i: p.i, k, from: from.slice(i * 10, i * 10 + 10) }); }
    ctx._mvA = { make: an }; ctx.sel = null; ctx.toast(`${m * 10} ${nm(e, 10)} make ${m} ${nm(e + 1, m)}`);
  }
  function join(ctx, L, onto) {
    const s = ctx.s, f = s.fm, A = onto || L[0], all = [A].concat(L.filter(p => p !== A)), n = count(s, A.e, all), k = kOf(s, A.e);
    if (n >= 10 && A.e < top(s)) return make(ctx, all, k === 2 ? A.x : null, k === 2 ? A.y : null);
    if (k > 2) return false;      // thousands do not join
    f.p = f.p.filter(p => p === A || !all.includes(p)); A.n = n; const g = box(s, A), q = keep(view(ctx), g[0], g[1], g[2], g[3]); A.x = q[0]; A.y = q[1]; ctx.sel = { mv: [A.i] }; ctx.toast(`${n} ${nm(A.e, n)} in a group`);
  }
  // k blocks put out one by one from a place: ones and hundreds in rows of 5, tens side by side
  function spread(ctx, e, n, x, y, c) {
    const s = ctx.s, k = kOf(s, e), [w, h] = dim(k, 1), g = k > 1 ? 1 : G1, tall = seen(view(ctx)), per = k === 1 ? 10 : k > 1 && tall[3] > tall[2] ? 2 : 5, P = [];
    for (let i = 0; i < n; i++) P.push([(i % per) * (w + g) + (k === 1 && i >= 5 ? g : 0), Math.floor(i / per) * (h + g)]);
    const W = Math.max(...P.map(q => q[0])) + w, H = Math.max(...P.map(q => q[1])) + h, o = room4(ctx, W, H, x - W / 2, y - H / 2); if (!o) return null;
    return P.map(q => piece(s, e, 1, r2(o[0] + q[0]), r2(o[1] + q[1]), c));
  }
  const full = ctx => { ctx.toast('The mat is full. Take some blocks away first.'); return false; };
  const tryIt = (ctx, fn) => { const s = ctx.s, z = JSON.stringify(s.fm); const r = fn(); if (r == null || r === false) { s.fm = JSON.parse(z); return full(ctx); } };
  function brk(ctx, p) {      // a group comes apart; 1 block of a bigger place becomes 10 of the next one down
    const s = ctx.s, f = s.fm, k = kOf(s, p.e), b = box(s, p), cx = b[0] + b[2] / 2, cy = b[1] + b[3] / 2;
    if (p.n > 1) return tryIt(ctx, () => { f.p = f.p.filter(q => q !== p); const L = spread(ctx, p.e, p.n, cx, cy, p.c); if (!L) return null; f.p.push(...L); ctx._mvA = { brk: L.map((q, i) => [q.i, ...[0, 1].map(j => b[j] + slot(k, i, p.n)[j])]) }; ctx.sel = null; return 1; });
    if (p.e <= s.lo) { ctx.toast(`${PL[p.e][0]} are the smallest blocks here`); return false; }
    return tryIt(ctx, () => { f.p = f.p.filter(q => q !== p); const L = spread(ctx, p.e - 1, 10, cx, cy, p.c); if (!L) return null; f.p.push(...L); ctx._mvA = { brk: L.map((q, i) => [q.i, ...[0, 1].map(j => b[j] + slot(k - 1, i, 10)[j])]) }; ctx.sel = null; ctx.toast(`1 ${nm(p.e, 1)} is 10 ${nm(p.e - 1, 10)}`); return 1; });
  }
  function add(ctx, e, x, y) {
    const s = ctx.s, f = s.fm, [w, h] = dim(kOf(s, e), 1); if (count(s, e) >= MAXP) return full(ctx);
    if (x != null) { const q = keep(view(ctx), x - w / 2, y - h / 2, w, h), p = piece(s, e, 1, q[0], q[1]); f.p.push(p); const t = target(ctx, p); if (t) return join(ctx, [p], t); return; }
    return tryIt(ctx, () => { const L = f.p.filter(p => p.e === e), l = L[L.length - 1], v = seen(view(ctx)), o = room4(ctx, w, h, l ? l.x + w + G1 : v[0] + v[2] / 2, l ? l.y : v[1] + v[3] / 2); if (!o) return null; f.p.push(piece(s, e, 1, o[0], o[1])); return 1; });
  }
  const drop = (ctx, ids) => { ctx.s.fm.p = ctx.s.fm.p.filter(p => !ids.includes(p.i)); ctx.sel = null; };
  // the piece of the same kind that p lies on (small blocks: touching is enough; hundreds: a good part of one)
  function target(ctx, p) {
    const s = ctx.s, k = kOf(s, p.e); if (k > 2) return null; const a = box(s, p), g = k < 2 ? 0.12 : 0; let best = null;
    s.fm.p.forEach(q => { if (q === p || q.i === p.i || q.e !== p.e) return; const b = box(s, q), w = Math.min(a[0] + a[2], b[0] + b[2]) - Math.max(a[0], b[0]) + g, h = Math.min(a[1] + a[3], b[1] + b[3]) - Math.max(a[1], b[1]) + g; if (w <= 0 || h <= 0 || (k === 2 && w * h < 18)) return; if (!best || w * h > best.v) best = { q, v: w * h }; });
    return best && best.q;
  }

  /* ---------------- the picture */
  function pieceG(s, p, u, sel) {
    const k = kOf(s, p.e), o = { c: p.c }; let g = '';
    const [w, h] = dim(k, p.n); for (let j = p.n - 1; j >= 0; j--) { const q = slot(k, j, p.n); g += blockG(k, q[0] * u, q[1] * u, u, o); }
    if (k < 2 && p.n > 5) g += `<path class="b10-five" d="${k ? `M${5 * u} 0V${10 * u}` : `M0 ${5 * u}H${u}`}"/>`;      // count on from 5
    if (p.n > 1) { const t = String(p.n), z = 15, W = 24; g += `<g class="b10-gn"><rect x="${w * u / 2 - W / 2}" y="${-z - 8}" width="${W}" height="${z + 5}" rx="9"/>` + T(w * u / 2, -z / 2 - 5, t, z) + '</g>'; }
    return `<g class="b10-p k${k}${sel ? ' sel' : ''}" data-p="${p.i}">${g}</g>`;
  }
  const tf = (v, p) => `translate(${r2((p.x - v.x) * v.u)} ${r2((p.y - v.y) * v.u)})`;
  const PIC = [[0, 20], [1, 5.4], [2, 4.6], [3, 3.6]];
  function tray(ctx, m) {
    const n = m.E.length, x0 = m.side ? m.W - m.t : 0, y0 = m.side ? 0 : m.H - m.t, w = (m.side ? m.t : m.W) - 2, h = (m.side ? m.H : m.t) - 2, s = ctx.s;
    let g = `<rect class="b10-tray" x="${x0 + 1}" y="${y0 + 1}" width="${w}" height="${h}" rx="14"/>`; ctx._mvT = [x0, y0, w, h];
    m.E.forEach((e, i) => {
      const k = kOf(s, e), cw = m.side ? w : w / n, ch = m.side ? h / n : h, x = x0 + 1 + (m.side ? 0 : i * cw), y = y0 + 1 + (m.side ? i * ch : 0), f = Math.min(17, cw / (PL[e][1].length + 2) / 0.64);
      let u = PIC[k][1]; const [bw0, bh0] = k === 1 ? [10, 1] : dim(k, 1), q = Math.min(1, (cw - 14) / (bw0 * u), (ch - f - 16) / (bh0 * u)); u *= q; const bw = bw0 * u, bh = bh0 * u, cy = y + (ch - f - 8) / 2 + 1;
      g += `<g class="b10-add" data-add="${e}" tabindex="0" role="button" aria-label="Add 1 ${esc(PL[e][1])}"><rect class="b10-hit" x="${x}" y="${y}" width="${cw}" height="${ch}"/><g class="b10-p k${k}">${blockG(k, x + (cw - bw) / 2, cy - bh / 2, u, { lie: k === 1 })}</g>` + T(x + cw / 2, Math.min(y + ch - f / 2 - 5, cy + bh / 2 + f / 2 + 9), '+ ' + PL[e][1], f, 't-ink') + '</g>';
    });
    return g;
  }
  // the button beside a block that is picked: Break it, or take the group apart
  function chip(ctx, v) {
    const s = ctx.s, L = (ctx.sel && ctx.sel.mv) || [], p = L.length === 1 && at(s, L[0]); if (!p || (p.n < 2 && p.e <= s.lo)) return '';
    const t = p.n > 1 ? 'Take apart' : `Break into 10 ${nm(p.e - 1, 10)}`, b = box(s, p), w = t.length * 9.2 + 26, h = 44, m = v.now, X = (b[0] - v.x) * v.u, Y = (b[1] - v.y) * v.u, bw = b[2] * v.u, bh = b[3] * v.u;
    const x = clamp(X + bw / 2 - w / 2, 4, Math.max(4, m.w - w - 4)), y = Y + bh + 8 + h < m.h ? Y + bh + 8 : Y - h - (p.n > 1 ? 28 : 8) > 0 ? Y - h - (p.n > 1 ? 28 : 8) : Math.max(4, m.h - h - 4);
    return `<g class="b10-xch b10-chip" data-brk="${p.i}" tabindex="0" role="button" aria-label="${esc(t)}"><rect x="${r2(x)}" y="${r2(y)}" width="${w}" height="${h}" rx="22"/>` + T(x + w / 2, y + h / 2, t, 17, 'b10-xt') + '</g>';
  }
  // one line at the bottom of the mat until the first move
  function hint(ctx, m) {
    const s = ctx.s, a = s.lo; if (a >= top(s) || !pure(s)) return '';
    const t = [`Drag 10 ${nm(a, 10)} together to make 1 ${nm(a + 1, 1)}. Tap a ${nm(a + 1, 1)} to break it.`, `Drag 10 ${nm(a, 10)} together: 1 ${nm(a + 1, 1)}`].find(x => x.length * 7.9 < m.w - 16);
    return t ? T(m.w / 2, m.h - 15, t, 15, 't-muted') : '';
  }
  function draw(ctx) {
    const s = ctx.s, v = view(ctx), m = v.now, L = (ctx.sel && ctx.sel.mv) || [], u = v.u, ow = clamp(u * 0.12, 0.8, 3), a = ctx._mvA; ctx._mvA = null;
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${m.W} ${m.H}" xmlns="${NS}" role="img" style="--b10-ow:${r2(ow)}px;--b10-cw:${r2(ow)}px;--b10-gw:${r2(clamp(u * 0.06, 0.5, 1.6))}px" aria-label="Base-ten blocks to move: ${esc(fmtU(s, units(s)))}">` +
      `<rect class="b10-mat" x="1" y="1" width="${m.w - 2}" height="${m.h - 2}" rx="16"/>${tray(ctx, m)}<g class="b10-mv">${s.fm.p.map(p => `<g transform="${tf(v, p)}">${pieceG(s, p, u, L.includes(p.i))}</g>`).join('')}</g><g class="b10-mvc">${chip(ctx, v)}</g>${hint(ctx, m)}</svg>`;
    size(ctx, m.W, m.H); s.fresh = []; if (a && !still()) animate(ctx, v, a);
  }
  // 10 blocks close up into the one they make; a broken block's 10 come out of it
  function animate(ctx, v, a) {
    const svg = ctx.svg(), s = ctx.s, u = v.u, el = i => { const g = svg.querySelector(`[data-p="${i}"]`); return g && g.animate ? g : null; }, o = { duration: 650, easing: 'cubic-bezier(.4,0,.2,1)' };
    (a.brk || []).forEach(([i, x, y]) => { const g = el(i), p = at(s, i); if (g && p) g.animate([{ transform: `translate(${(x - p.x) * u}px,${(y - p.y) * u}px)` }, { transform: 'none' }], o); });
    (a.make || []).forEach(z => {
      const g = el(z.i), p = at(s, z.i); if (!g || !p) return; g.animate([{ opacity: 0 }, { opacity: 0, offset: 0.92 }, { opacity: 1 }], o);
      const l = document.createElementNS(NS, 'g'); l.setAttribute('pointer-events', 'none'); l.innerHTML = z.from.map(q => `<g class="b10-p k${z.k}" transform="translate(${(q[0] - v.x) * u} ${(q[1] - v.y) * u})"><g>${blockG(z.k, 0, 0, u)}</g></g>`).reverse().join(''); svg.appendChild(l);
      const K = [...l.children].reverse(); z.from.forEach((q, i) => { const t = slot(z.k, i, 10); K[i].firstChild.animate([{ transform: 'none' }, { transform: `translate(${(p.x + t[0] - q[0]) * u}px,${(p.y + t[1] - q[1]) * u}px)` }], Object.assign({ fill: 'forwards' }, o)); });
      setTimeout(() => l.remove(), 640);
    });
  }

  /* ---------------- touch. In this mode the presses on the picture come here first and the tool's own do not run */
  function wire(ctx) {
    const bx = ctx.v.box; if (bx._mv) return; bx._mv = true; let g = null, tap = null;
    const inP = (L, x, y) => { let c = false; for (let i = 0, j = L.length - 1; i < L.length; j = i++) if ((L[i][1] > y) !== (L[j][1] > y) && x < (L[j][0] - L[i][0]) * (y - L[i][1]) / (L[j][1] - L[i][1]) + L[i][0]) c = !c; return c; };
    // the piece under a finger: the one touched, else the nearest within 20 px (small cubes are small in a side panel)
    const near = (s, v, q) => { let b = null; s.fm.p.forEach((p, z) => { const r = box(s, p), x = v.x + q[0] / v.u, y = v.y + q[1] / v.u, d = Math.hypot(Math.max(r[0] - x, 0, x - r[0] - r[2]), Math.max(r[1] - y, 0, y - r[1] - r[3])) * v.u; if (d <= 20 && (!b || d < b.d || (d === b.d && z > b.z))) b = { p, d, z }; }); return b && b.p; };
    const inT = (q, e) => { const t = ctx._mvT, r = ctx.svg().getBoundingClientRect(); return (t && q[0] > t[0] && q[0] < t[0] + t[2] && q[1] > t[1] && q[1] < t[1] + t[3]) || e.clientX < r.left - 14 || e.clientX > r.right + 14 || e.clientY < r.top - 14 || e.clientY > r.bottom + 14; };
    const end0 = () => { if (!g) return; if (g.ghost) g.ghost.remove(); if (g.las) g.las.remove(); g = null; };
    const down = (q, e) => {
      const s = ctx.s, v = view(ctx), c = e.target.closest ? e.target.closest('[data-brk]') : null, t = e.target.closest ? e.target.closest('[data-add]') : null;
      end0(); g = { id: e.pointerId, q, X: e.clientX, Y: e.clientY, v, chip: c && +c.dataset.brk, add: t ? +t.dataset.add : null }; if (c || t) return;
      if (inT(q, e)) return; const p = near(s, v, q); if (!p) return; const L = (ctx.sel && ctx.sel.mv) || []; g.p = p; g.L = L.length > 1 && L.includes(p.i) ? L.map(i => at(s, i)).filter(Boolean) : [p];
    };
    const start = () => {
      const s = ctx.s, svg = ctx.svg(); TK.closePops();
      if (g.add != null) { if (count(s, g.add) >= MAXP) { full(ctx); g.dead = 1; return; } const [w, h] = dim(kOf(s, g.add), 1), n = document.createElementNS(NS, 'g'); g.nw = { i: -1, e: g.add, n: 1, x: 0, y: 0 }; g.off = [w / 2, h / 2]; n.innerHTML = pieceG(s, g.nw, g.v.u); svg.querySelector('.b10-mv').appendChild(n); g.els = [n]; g.L = [g.nw]; }
      else if (g.p) { g.els = g.L.map(p => svg.querySelector(`[data-p="${p.i}"]`).parentNode); g.els.forEach(n => n.parentNode.appendChild(n)); svg.querySelector('.b10-mvc').innerHTML = ''; }
      else if (g.chip == null && !inT(g.q, { clientX: g.X, clientY: g.Y })) { svg.querySelector('.b10-mvc').innerHTML = ''; g.pts = [g.q]; g.las = document.createElementNS(NS, 'path'); g.las.setAttribute('class', 'wy-lasso'); svg.appendChild(g.las); return; }
      else { g.dead = 1; return; }
      g.ghost = document.createElement('div'); g.ghost.className = 'wy wy-ghost'; g.ghost.hidden = true; document.body.appendChild(g.ghost); g.els.forEach(n => n.classList.add('b10-up'));
    };
    const where = (q) => g.L.map(p => { const [w, h] = dim(kOf(ctx.s, p.e), p.n), x = g.nw ? g.v.x + q[0] / g.v.u - g.off[0] : p.x + (q[0] - g.q[0]) / g.v.u, y = g.nw ? g.v.y + q[1] / g.v.u - g.off[1] : p.y + (q[1] - g.q[1]) / g.v.u; return Object.assign({}, p, { x, y, w, h }); });
    const picked = () => ctx.s.fm.p.filter(p => { const b = box(ctx.s, p); return inP(g.pts, (b[0] + b[2] / 2 - g.v.x) * g.v.u, (b[1] + b[3] / 2 - g.v.y) * g.v.u); });
    const ten = L => places(ctx.s).find(e => e < top(ctx.s) && count(ctx.s, e, L) >= 10);
    const move = (q, e) => {
      if (!g || g.dead) return; const s = ctx.s;
      if (!g.on) { if (Math.hypot(e.clientX - g.X, e.clientY - g.Y) < 8) return; g.on = 1; start(); if (g.dead) return; }
      if (g.las) { g.pts.push(q); g.las.setAttribute('d', 'M' + g.pts.map(p => r2(p[0]) + ' ' + r2(p[1])).join('L') + 'Z'); g.las.classList.toggle('ten', ten(picked()) != null); return; }
      const W = where(q); g.els.forEach((n, i) => n.setAttribute('transform', tf(g.v, W[i])));
      const out = inT(q, e), t = !out && W.length === 1 && target(ctx, W[0]), svg = ctx.svg(), n = t && t.n + W[0].n, x = n >= 10 && t.e < top(s); g.t = t;
      svg.querySelectorAll('.b10-to').forEach(z => z.remove());
      if (t) { const b = box(s, t), r = document.createElementNS(NS, 'rect'), u = g.v.u, z = { x: (b[0] - g.v.x) * u - 5, y: (b[1] - g.v.y) * u - 5, width: b[2] * u + 10, height: b[3] * u + 10, rx: 7, class: 'b10-to' + (x ? ' ten' : '') }; Object.keys(z).forEach(k => r.setAttribute(k, z[k])); svg.appendChild(r); }
      svg.querySelector('.b10-tray').classList.toggle('out', out && !g.nw);
      const w = out ? (g.nw ? '' : 'Take away') : t ? (x ? `${n} ${nm(t.e, n)}: make 1 ${nm(t.e + 1, 1)}` : `Join: ${n} ${nm(t.e, n)}`) : '';
      g.ghost.textContent = w; g.ghost.hidden = !w; g.ghost.classList.toggle('go', !!t); g.ghost.classList.toggle('out', out); g.ghost.style.left = e.clientX + 'px'; g.ghost.style.top = (e.clientY - 18) + 'px';
    };
    const up = (q, e) => {
      if (!g) return; const G = g, s = ctx.s, las = g.las && g.pts.length > 3 ? picked() : null, W = g.on && g.els ? where(q) : null, out = inT(q, e); end0(); if (e.type === 'pointercancel' || G.dead) return ctx.draw();
      if (!G.on) {
        if (G.chip != null) { const p = at(s, G.chip); return p ? ctx.act(() => brk(ctx, p)) : ctx.draw(); }
        if (G.add != null) return ctx.act(() => add(ctx, G.add));
        const p = G.p, now = performance.now(), dbl = p && tap && tap.i === p.i && now - tap.t < 380; tap = p ? { i: p.i, t: now } : null;
        if (dbl && (p.n > 1 || p.e > s.lo)) { tap = null; return ctx.act(() => brk(ctx, p)); }
        const was = (ctx.sel && ctx.sel.mv) || []; ctx.sel = p && !(was.length === 1 && was[0] === p.i) ? { mv: [p.i] } : null; return ctx.draw();
      }
      if (G.las) {
        if (!las || !las.length) { ctx.sel = null; return ctx.draw(); }
        const e10 = ten(las); if (e10 != null) return ctx.act(() => make(ctx, las.filter(p => p.e === e10)));      // the smallest place first
        if (las.length > 1 && las.every(p => p.e === las[0].e) && kOf(s, las[0].e) < 3) return ctx.act(() => join(ctx, las));
        ctx.sel = { mv: las.map(p => p.i) }; return ctx.draw();
      }
      if (G.nw) return out ? ctx.draw() : ctx.act(() => add(ctx, G.nw.e, W[0].x + W[0].w / 2, W[0].y + W[0].h / 2));
      if (out) return ctx.act(() => drop(ctx, G.L.map(p => p.i)));
      const v = G.v; ctx.act(() => {
        G.L.forEach((p, i) => { const k = keep(v, W[i].x, W[i].y, W[i].w, W[i].h); p.x = k[0]; p.y = k[1]; s.fm.p = s.fm.p.filter(z => z !== p).concat(p); });
        if (G.L.length === 1) { const t = target(ctx, G.L[0]); if (t) return join(ctx, [G.L[0]], t); ctx.sel = null; }
      });
    };
    ['pointerdown', 'pointermove', 'pointerup', 'pointercancel', 'click', 'dblclick', 'keydown'].forEach(n => bx.addEventListener(n, e => {
      if (!on(ctx) || !ctx.svg()) return;
      if (n === 'keydown') {
        if (e.key !== 'Enter' && e.key !== ' ') return; const c = e.target.closest('[data-brk]'), t = e.target.closest('[data-add]'), p = e.target.closest('[data-p]'); if (!c && !t && !p) return; e.preventDefault(); e.stopImmediatePropagation();
        const k = c ? '[data-add]' : t ? `[data-add="${t.dataset.add}"]` : `[data-p="${p.dataset.p}"]`;
        if (c) ctx.act(() => brk(ctx, at(ctx.s, +c.dataset.brk))); else if (t) ctx.act(() => add(ctx, +t.dataset.add)); else { ctx.sel = { mv: [+p.dataset.p] }; ctx.draw(); }
        const f = bx.querySelector(k); if (f && f.focus) f.focus({ preventScroll: true }); return;
      }
      e.stopImmediatePropagation(); const q = svgPt(ctx.svg(), e);
      if (n === 'pointerdown') { if (e.button || g) return; down(q, e); try { bx.setPointerCapture(e.pointerId); } catch (x) { /* synthetic */ } } else if (g && g.id === e.pointerId) { if (n === 'pointermove') move(q, e); else if (n !== 'click' && n !== 'dblclick') up(q, e); }
    }, true));
  }

  /* ---------------- into the tool: the mode's own readings, buttons and picture; in every other mode the tool is as it was */
  const start = ctx => {
    const s = ctx.s, was = JSON.stringify({ rev: s.rev }), row = r => exps(s).flatMap(e => Array.from({ length: Math.min(N(s, r, e), MAXP) }, () => [e]));
    s.fm = { p: [], id: 0, v: 0, w: 1, h: 1, was }; const R = (s.op === '-' ? [0] : [0, 1]).map(r => row(r).map(([e]) => piece(s, e, 1, 0, 0)));
    s.fm.p = R.flat(); s.rev = {}; ctx.sel = null; ctx.hl = null; ctx._mvV = null; wire(ctx); arrange(ctx, R);
    if (!ctx._mvR) { ctx._mvR = 1; const f = ctx.reset; ctx.reset = () => { const o = on(ctx); f(); if (o) { start(ctx); ctx.draw(); } }; }
  };
  D.blocksMode = { on, start, label: 'Move blocks', title: 'Move the blocks freely: join them, make 10, break them',
    stop(ctx) { const s = ctx.s; if (!s.fm) return; const w = JSON.parse(s.fm.was); delete s.fm; s.rev = w.rev || {}; ctx.sel = null; } };
  const own = (k, f) => { const was = D[k]; D[k] = function (ctx, ...a) { return on(ctx) ? f(ctx, ...a) : was ? was.call(D, ctx, ...a) : undefined; }; };
  own('draw', ctx => {
    const { s, root } = ctx, wy = root.closest('.wyt') || root, wb = root.querySelector(':scope > .b10-wside'); if (wb) wb.remove(); [1, 2, 3].forEach(n => wy.classList.toggle('b10-d' + n, s.off === n)); wire(ctx);
    // nothing moved yet and the room is another one (the buttons went beside the mat, full size): laid out again for it
    const m = area(ctx, s), f = s.fm; if (pure(s) && f.p.length && Math.abs(Math.log(m.w * f.r[1] / (m.h * f.r[0]))) > 0.08) arrange(ctx, rowsOf(ctx));
    draw(ctx);
  });
  // the rows as they were laid out first: the first number's blocks, then the second's
  const rowsOf = ctx => { const s = ctx.s, n = exps(s).reduce((a, e) => a + Math.min(N(s, 0, e), MAXP), 0), P = s.fm.p.slice().sort((a, b) => a.i - b.i); return [P.slice(0, n), P.slice(n)]; };
  own('read', ctx => [{ k: 'n', label: 'What number?', val: fmtU(ctx.s, units(ctx.s)), big: true }]);
  own('shows', ctx => ctx.shown('n') ? [fmtU(ctx.s, units(ctx.s))] : []);
  own('steps', () => []); own('answer', () => undefined);
  own('controls', ctx => {
    const s = ctx.s, L = ((ctx.sel && ctx.sel.mv) || []).map(i => at(s, i)).filter(Boolean), p = L.length === 1 ? L[0] : null, lo = lift(s), e = p && p.e < top(s) && count(s, p.e) >= 10 ? p.e : lo, can = Number.isFinite(e), up = can ? e + 1 : p && p.e < top(s) ? p.e + 1 : s.lo + 1, b = p && (p.n > 1 || p.e > s.lo);
    const w = nm(up, 1);
    return [
      { t: 'btn', k: 'make', label: `Make 1 ${w} from 10 ${nm(up - 1, 10)}`, html: 'Exchange', ic: 'make', pri: can, dis: !can, why: `You need 10 ${nm(up - 1, 10)} to make 1 ${w}`, run: () => make(ctx, s.fm.p.filter(q => q.e === e)) },
      { t: 'btn', k: 'brk', label: p && p.n > 1 ? 'Take the group apart' : 'Break 1 into 10', html: 'Break', ic: 'brk', dis: !b, why: 'Tap a big block or a group first', run: () => brk(ctx, p) },
      { t: 'btn', k: 'tidy', label: 'Line up the blocks', html: 'Line up', ic: 'split', dis: !s.fm.p.length, why: 'There are no blocks', run: () => { arrange(ctx, [s.fm.p]); s.fm.sig = ''; ctx.sel = null; } },
      { t: 'btn', k: 'empty', label: 'Clear the mat', ic: 'trash', opt: true, run: () => { if (!s.fm.p.length) return false; s.fm.p = []; ctx.sel = null; s.fm.w = s.fm.h = 14; s.fm.v++; } },
    ];
  });
  own('note', () => '');
  own('summary', ctx => { const s = ctx.s; return { move: true, pieces: s.fm.p.map(p => ({ i: p.i, e: p.e, n: p.n, x: p.x, y: p.y })), value: [fmtU(s, units(s))] }; });
  own('partLabel', (ctx, el) => { const p = at(ctx.s, +el.dataset.p); return p ? plural(ctx.s, p.e, p.n) : 'Block'; });
  own('getCol', (ctx, id) => { const p = at(ctx.s, +id.slice(1)); return (p && p.c) || null; });
  own('setCol', (ctx, id, c) => { const p = at(ctx.s, +id.slice(1)); if (!p) return; if (c) p.c = c; else delete p.c; });
  own('swap', () => null);      // no Counters button here: the open mat needs the room
  { const was = D.ctrlAt; D.ctrlAt = ctx => on(ctx) ? 'side' : typeof was === 'function' ? was(ctx) : was; }      // the buttons beside the mat where they fit
  if (Array.isArray(D.help)) D.help.push({ demo: 'tap', say: 'Tap Move blocks to move the blocks anywhere. Drag blocks together to join them: 10 make 1 of the next place. Tap a block to break it.', show: ctx => ({ tap: true, pts: [TK.util.elC(ctx, '[data-mv]') || [0, 0]] }) });
  D.blocksMode.parts = { units, count, box, view };      // for the tests
})();
