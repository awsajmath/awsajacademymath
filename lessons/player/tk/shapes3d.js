/* Kit tool: shapes3d (3D shapes). Key and set-up keys as before: { k: 'shapes3d', shapes: ['cube', 'cylinder'] | shape: 'cube'
   (up to 8; cube cuboid 'square pyramid' 'triangular pyramid' 'triangular prism' 'hexagonal prism' cylinder cone sphere and
   their other names), show: ['faces' | 'edges' | 'vertices' (marked and counted) | 'faces2d' (the flat faces as 2D shapes) |
   'net'], hideNames: true, ask: 'faces' | 'edges' | 'vertices' (what Show steps counts) }. Drawing and nets: tools3d.js.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a shape to turn it; tap a face, edge or corner = mark it
   (a number on it: count them one at a time; tap it again = unmark it); tap a shape's name = show or hide the names.
   Under the picture: the picked shape's Faces · Edges · Vertices (each a "?" to show). Behind the gear: Faces, Edges,
   Vertices (count them all: a number on each, and the count shows; again = take the numbers away), Open it out
   (No | 2D faces | Net), Hide the names / Show the names, Turn it back, Clear the marks. Show steps: one face (or edge,
   or vertex) marked and lit a step with the count so far, turning the shape right round for the back, then how many. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const D2R = Math.PI / 180, YAW = -32 * D2R, PITCH = 22 * D2R;
  const T3 = () => window.AwsajTools3d || {};
  const MESH = {};
  // 'square cuboid': a cuboid with 2 square ends (its net has 4 rectangles and 2 squares)
  const mesh = name => { if (!(name in MESH)) { const sq = name === 'square rectangular prism', m = T3().solid ? T3().solid(sq ? 'cuboid' : name) : null; MESH[name] = sq && m ? Object.assign({}, m, { V: m.V.map(p => [p[0], p[1], p[2] * 1.25]) }) : m; } return MESH[name]; };
  // US name on screen (the solid's key stays 'cuboid'): a cuboid is a rectangular prism
  const US = t => String(t).replace(/\b(?:cuboid|rectangular prism)s\b/gi, 'rectangular prisms').replace(/\b(?:cuboid|rectangular prism)\b/gi, 'rectangular prism');
  const all = n => Array.from({ length: n }, (_, i) => i);
  const KIND = { f: ['fm', 'nF', 'faces', 'Faces'], e: ['em', 'nE', 'edges', 'Edges'], v: ['vm', 'nV', 'vertices', 'Vertices'] };
  const ASK = { faces: 'f', face: 'f', f: 'f', edges: 'e', edge: 'e', e: 'e', vertices: 'v', vertex: 'v', corners: 'v', v: 'v' };
  const namesOf = cfg => (cfg.shape && !cfg.shapes ? [cfg.shape] : Array.isArray(cfg.shapes) ? cfg.shapes : cfg.shapes ? String(cfg.shapes).split(/\s*,\s*/) : []).map(x => x && typeof x === 'object' ? (x.name || x.shape) : x).filter(n => mesh(n));
  /* how big a shape draws in a w x h box (cell units per model unit): as big as it is wide all the way round (turning it
     left or right never changes its size) and as tall as it stands at the start, so it fills its cell; the sphere and
     solids that would turn past the cell keep to their whole radius */
  const fitR = {};
  function scaleIn(m, w, h) {
    if (!(m.key in fitR)) {
      let rx = 0, ry = 0; const cp = Math.cos(PITCH), sp = Math.sin(PITCH);
      (m.sphere ? [] : m.V).forEach(p => { rx = Math.max(rx, Math.hypot(p[0], p[2])); for (let a = 0; a < 24; a++) { const t = a * Math.PI / 12, z1 = -p[0] * Math.sin(t) + p[2] * Math.cos(t); ry = Math.max(ry, Math.abs(p[1] * cp - z1 * sp)); } });
      fitR[m.key] = m.sphere ? [m.maxR, m.maxR] : [Math.max(rx, m.maxR * 0.75), Math.max(ry, m.maxR * 0.75)];
    }
    const [rx, ry] = fitR[m.key]; return Math.min((w / 2 - 6) / rx, (h / 2 - 6) / ry);
  }
  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     One flat, clean picture of the problem's solids (hidden edges dashed), drawn here from the same meshes as Try it, so a
     solid can turn, open out into its net and fold up again, roll, or move to its group. The plan comes from the words:
       count    faces (the ones we see, then the shape opens flat: every face), edges and vertices (top, bottom, sides, one
                at a time), a claim about a count, straws and clay balls (edges and vertices)
       compare  more / fewer / the same / in order / even: every shape counted, then compared
       pick     the cube, the shapes that roll, stack, have a curved surface; a riddle, clue by clue
       sort     each shape goes to its group;  odd  the one that is different;  name  what it has, then its name
       face     one face turned to the front;  solid  flat (2D) or solid (3D);  pattern  the part that repeats, then the next
     No plan when the words ask something these solids do not show, or it does not agree with the answer. */
  const SM = window.AwsajSM, PI = Math.PI, INK = '#1d2733';
  const C3 = { o: ['#ffc078', '#c2610c'], g: ['#9adbb0', '#1e7a43'], p: ['#d3bff7', '#6b3fc0'], y: ['#ffe27a', '#a87900'], b: ['#dbe6f2', '#1857b8'] };
  const V3 = { sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], x: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], u: a => { const L = Math.hypot(...a) || 1; return a.map(v => v / L); }, avg: L => [0, 1, 2].map(i => L.reduce((s, p) => s + p[i], 0) / (L.length || 1)) };
  const turnXY = (p, yaw, pitch) => { const c = Math.cos(yaw), s = Math.sin(yaw), x = p[0] * c + p[2] * s, z = -p[0] * s + p[2] * c, d = Math.cos(pitch), e = Math.sin(pitch); return [x, p[1] * d - z * e, p[1] * e + z * d]; };
  const about = (p, o, u, t) => { const q = V3.sub(p, o), c = Math.cos(t), s = Math.sin(t), k = V3.x(u, q), d = V3.dot(u, q) * (1 - c); return [0, 1, 2].map(i => o[i] + q[i] * c + k[i] * s + u[i] * d); };
  const POLY = k => !/cylinder|cone|sphere/.test(k);
  const outN = (m, f) => { const P = f.v.map(i => m.V[i]), n = V3.u(V3.x(V3.sub(P[1], P[0]), V3.sub(P[2], P[1]))); return V3.dot(n, V3.sub(V3.avg(P), V3.avg(m.V))) < 0 ? n.map(v => -v) : n; };
  // how each solid opens flat: the face that stays, what each other face hangs on, and where we look from
  const FOLD = { cube: { root: 5, on: { 3: 5, 2: 5, 0: 5, 1: 5, 4: 1 }, yaw: 0, pitch: 0 }, 'square pyramid': { root: 0, on: { 1: 0, 2: 0, 3: 0, 4: 0 }, yaw: 0, pitch: PI / 2 }, 'triangular pyramid': { root: 0, on: { 1: 0, 2: 0, 3: 0 }, yaw: 0, pitch: PI / 2 }, 'triangular prism': { root: 4, on: { 2: 4, 3: 4, 0: 4, 1: 4 }, yaw: 0, pitch: PI / 6 }, 'hexagonal prism': { root: 3, on: { 4: 3, 5: 4, 6: 5, 2: 3, 7: 2, 0: 3, 1: 3 }, yaw: 0, pitch: 0 } };
  FOLD.cuboid = FOLD.cube;
  function opened(m, t) {          // every face's corners with the shape opened by t (0 shut, 1 flat)
    const F = FOLD[m.key], out = {}, go = id => { if (out[id]) return out[id]; if (id === F.root) return (out[id] = p => p); const up = go(F.on[id]), a = m.F[id], b = m.F[F.on[id]], sh = a.v.filter(i => b.v.includes(i)), na = outN(m, a), nb = outN(m, b), u = V3.u(V3.x(na, nb)), ang = Math.acos(clamp(V3.dot(na, nb), -1, 1)); return (out[id] = p => up(about(p, m.V[sh[0]], u, ang * t))); };
    return m.F.map((f, i) => { const g = go(i); return f.v.map(k => g(m.V[k])); });
  }
  const P0 = { yaw: YAW, pitch: PITCH, open: 0, lie: 0, roll: 0, dx: 0 };
  const flat1 = m => { const F = FOLD[m.key], pts = [].concat(...opened(m, 1)).map(p => turnXY(p, F.yaw, F.pitch)), xs = pts.map(p => p[0]), ys = pts.map(p => p[1]); return { x: (Math.min(...xs) + Math.max(...xs)) / 2, y: (Math.min(...ys) + Math.max(...ys)) / 2, w: Math.max(...xs) - Math.min(...xs), h: Math.max(...ys) - Math.min(...ys) }; };
  const mixC = (hex, k) => { const n = parseInt(hex.slice(1), 16); return '#' + [n >> 16, (n >> 8) & 255, n & 255].map(v => clamp(Math.round(v * k), 0, 255).toString(16).padStart(2, '0')).join(''); };
  const f1 = v => Math.round(v * 10) / 10, ptsS = L => L.map(p => f1(p[0]) + ',' + f1(p[1])).join(' ');
  const badge = (x, y, t, c, r, at) => `<g data-mk="${at}"><circle cx="${f1(x)}" cy="${f1(y)}" r="${r}" fill="#fff" stroke="${C3[c][1]}" stroke-width="3"/><text x="${f1(x)}" y="${f1(y + 1)}" font-size="${f1(r * 1.25)}" font-weight="800" fill="${INK}" text-anchor="middle" dominant-baseline="middle">${t}</text></g>`;
  // one solid round (0, 0) in a w x h box. o: its pose and its marks (fc / ec / vc: face / edge / corner -> color; num: numbers on them)
  function solidG(o, w, h) {
    if (o.num && o.num.v) w *= 0.84, h *= 0.82; const m = mesh(o.k), q = Object.assign({}, P0, o), op = q.open, r = clamp(Math.min(w, h) * 0.075, 12, 21);
    let s = q.lie || q.roll ? Math.min(scaleIn(m, w, h), (Math.min(w, h) / 2 - 4) / m.maxR) : scaleIn(m, w, h), ox = 0, oy = 0, cam = [q.yaw, q.pitch], g = '';
    const fc = o.fc || {}, ec = o.ec || {}, vc = o.vc || {}, num = o.num || {};
    if (m.sphere) {
      const R = s * 0.8, c = fc[0] ? C3[fc[0]][0] : C3.b[0]; g += `<circle data-f="0" data-b="${C3.b[0]}" cx="0" cy="0" r="${f1(R)}" fill="${c}" stroke="${INK}" stroke-width="3.5"/>`;
      const P = Array.from({ length: 61 }, (_, k) => { const a = k / 30 * PI, x = Math.cos(a) * 0.8, z = Math.sin(a) * 0.8, e = q.roll; return turnXY([x * Math.cos(e), -x * Math.sin(e), z], cam[0], cam[1]); }), seg = [[], []];
      for (let k = 0; k < 60; k++) seg[P[k][2] + P[k + 1][2] > 0 ? 0 : 1].push(`M${f1(P[k][0] * s)} ${f1(-P[k][1] * s)}L${f1(P[k + 1][0] * s)} ${f1(-P[k + 1][1] * s)}`);
      return g + `<path d="${seg[1].join('')}" fill="none" stroke="#5b6877" stroke-width="2" stroke-dasharray="6 6"/><path d="${seg[0].join('')}" fill="none" stroke="#5b6877" stroke-width="2.5"/>` + (num.f && num.f.includes(0) ? badge(0, 0, 1, fc[0] || 'o', r, 'f0') : '');
    }
    if (op > 0) { const F = FOLD[m.key], N = flat1(m), s1 = Math.min((w - 10) / N.w, (h - 10) / N.h); cam = [q.yaw + (F.yaw - q.yaw) * op, q.pitch + (F.pitch - q.pitch) * op]; s += (s1 - s) * op; ox = -N.x * s * op; oy = N.y * s * op; }
    const pre = p => { let v = p; if (q.roll) v = [v[0] * Math.cos(q.roll) + v[2] * Math.sin(q.roll), v[1], -v[0] * Math.sin(q.roll) + v[2] * Math.cos(q.roll)]; if (q.lie) v = [v[0] * Math.cos(q.lie) - v[1] * Math.sin(q.lie), v[0] * Math.sin(q.lie) + v[1] * Math.cos(q.lie), v[2]]; return turnXY(v, cam[0], cam[1]); };
    const to = p => [ox + s * p[0], oy - s * p[1]], col = (f, n) => { const c = fc[f.id]; return c ? mixC(C3[c][0], 0.9 + 0.1 * Math.max(0, n[2])) : mixC(C3.b[0], 0.84 + 0.17 * clamp(V3.dot(n, V3.u([-0.35, 0.6, 0.75])), 0, 1)); };
    const base = n => mixC(C3.b[0], 0.84 + 0.17 * clamp(V3.dot(n, V3.u([-0.35, 0.6, 0.75])), 0, 1));
    if (op > 0) {                  // opening: every face drawn, the ones further away first
      const L = opened(m, op).map((ps, i) => { const R = ps.map(pre), n = V3.u(V3.x(V3.sub(R[1], R[0]), V3.sub(R[2], R[1]))); return { i, R, c: V3.avg(R), n: n[2] < 0 ? n.map(v => -v) : n }; }).sort((a, b) => a.c[2] - b.c[2]);
      g += L.map(x => `<polygon data-f="${m.F[x.i].id}" data-b="${base(x.n)}" points="${ptsS(x.R.map(to))}" fill="${col(m.F[x.i], x.n)}" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"/>`).join('');
      if (op === 1) (num.f || []).forEach((id, n) => { const x = L.find(z => m.F[z.i].id === id), p = to(x.c); g += badge(p[0], p[1], n + 1, fc[id] || 'o', r, 'f' + id); });
      return g;
    }
    const R = m.V.map(pre), S = R.map(to), cen = V3.avg(R), fi = m.F.map(f => { const P = f.v.map(k => R[k]), c = V3.avg(P); let n = V3.u(V3.x(V3.sub(P[1], P[0]), V3.sub(P[2], P[1]))); if (V3.dot(n, V3.sub(c, cen)) < 0) n = n.map(v => -v); return { n, c, front: n[2] > 1e-4 }; });
    const near = (a, b) => (m.adj.get(Math.min(a, b) + '-' + Math.max(a, b)) || []).some(x => fi[x].front), key = a => Math.min(a[0], a[1]) + '-' + Math.max(a[0], a[1]);
    const seg = (a, b) => `M${f1(S[a][0])} ${f1(S[a][1])}L${f1(S[b][0])} ${f1(S[b][1])}`;
    m.F.forEach((f, i) => { if (!fi[i].front) return; const c = col(f, fi[i].n); g += `<polygon data-f="${f.id}" data-b="${base(fi[i].n)}" points="${ptsS(f.v.map(k => S[k]))}" fill="${c}" stroke="${f.flat ? 'none' : c}" stroke-width="${f.flat ? 0 : 1.2}"/>`; });
    // a marked face at the back shows through, light (its number too)
    m.F.forEach((f, i) => { if (!fi[i].front && f.flat && fc[f.id] && num.f && num.f.includes(f.id)) g += `<polygon data-f="${f.id}" points="${ptsS(f.v.map(k => S[k]))}" fill="${C3[fc[f.id]][0]}" fill-opacity="0.35"/>`; });
    const E = {}; m.E.forEach(e => { const z = E[e.id] || (E[e.id] = { f: [], b: [] }); (near(e.v[0], e.v[1]) ? z.f : z.b).push(seg(e.v[0], e.v[1])); });
    const line = (d, c, wd, dash, id) => d.length ? `<path ${id != null ? `data-e="${id}"` : ''} d="${d.join('').replace(/L([-\d.]+ [-\d.]+)M\1(?=L)/g, 'L$1')}" fill="none" stroke="${c}" stroke-width="${wd}" stroke-linecap="round" stroke-linejoin="round" ${dash ? 'stroke-dasharray="9 8"' : ''}/>` : '';
    Object.keys(E).forEach(id => { g += line(E[id].b, '#5b6877', 2.5, true); });
    const sil = []; m.adj.forEach((fs, kk) => { if (fs.length === 2 && !m.F[fs[0]].flat && !m.F[fs[1]].flat && fi[fs[0]].front !== fi[fs[1]].front) { const ab = kk.split('-').map(Number); sil.push(seg(ab[0], ab[1])); } }); g += line(sil, INK, 3.5);
    Object.keys(E).forEach(id => { g += line(E[id].f, INK, 3.5); });
    Object.keys(E).forEach(id => { const c = ec[id]; if (c) g += line(E[id].b, C3[c][1], 6, true, id) + line(E[id].f, C3[c][1], 8, false, id); });
    // a line on a curved surface shows how far it has rolled
    if (q.stripe && !POLY(o.k)) { const n = m.V.length, a = 0, b = o.k === 'cone' ? n - 1 : n / 2; if (near(a, b) || (m.vf[a].filter(x => m.vf[b].includes(x)).some(x => fi[x].front))) g += `<path d="${seg(a, b)}" stroke="${C3.o[1]}" stroke-width="6" stroke-linecap="round"/>`; }
    const away = (p, d) => { const x = p[0] - ox, y = p[1] - oy, L = Math.hypot(x, y) || 1; return [p[0] + x / L * d, p[1] + y / L * d]; };
    m.P.forEach((vi, j) => { if (vc[j]) { const p = S[vi], fr = m.vf[vi].some(x => fi[x].front); g += `<circle data-v="${j}" cx="${f1(p[0])}" cy="${f1(p[1])}" r="${f1(r * 0.62)}" fill="${fr ? C3[vc[j]][1] : '#fff'}" stroke="${C3[vc[j]][1]}" stroke-width="4"/>`; } });
    (num.f || []).forEach((id, n) => { const L = m.F.map((f, i) => i).filter(i => m.F[i].id === id), fr = L.filter(i => fi[i].front), p = to(V3.avg((fr.length ? fr : L).map(i => fi[i].c))); g += badge(p[0], p[1], n + 1, fc[id] || 'o', r, 'f' + id); });
    (num.e || []).forEach((id, n) => { const L = m.E.filter(e => e.id === +id), e = L.reduce((a, b) => R[a.v[0]][2] + R[a.v[1]][2] >= R[b.v[0]][2] + R[b.v[1]][2] ? a : b), p = [(S[e.v[0]][0] + S[e.v[1]][0]) / 2, (S[e.v[0]][1] + S[e.v[1]][1]) / 2]; g += badge(p[0], p[1], n + 1, ec[id] || 'o', r * 0.86, 'e' + id); });
    (num.v || []).forEach((j, n) => { const p = away(S[m.P[j]], r * 1.75); g += badge(p[0], p[1], n + 1, vc[j] || 'o', r * 0.86, 'v' + j); });
    return g;
  }
  /* the picture of a step. D: { sh: [solids: k, pose, marks, lab (words under it, a line each), ring, no (crossed out), in (its
     group), sq (a flat square instead)], hoops: [{ t, c }], note, ans } laid out for the room, so it fills it */
  // long names on two lines when the shapes are small
  const wrapL = (D, W) => { const n = D.sh.length, w = D.hoops ? W / 6 : W / Math.min(n, 4); D.sh.forEach(o => { if (o.lab && !o.lw) { o.lw = 1; o.lab = [].concat(...o.lab.map(t => { const L = t.split(/,? /), mx = Math.max(6, Math.floor((w - 8) / 11.5)); if (t.length <= mx || L.length < 2) return [t]; const out = ['']; t.split(' ').forEach(x => { const c = out[out.length - 1]; if (c && (c + ' ' + x).length > mx) out.push(x); else out[out.length - 1] = c ? c + ' ' + x : x; }); return out; })); } }); };
  function lay3(D, W, H) {
    wrapL(D, W);
    const nh = D.note ? 58 : 0, top = D.top ? 46 : 0, out = [], hs = [];
    const grid = (L, x, y, w, h) => { const n = L.length; if (!n) return; const lh = Math.max(...L.map(i => (D.sh[i].lab || []).length)) * 26 + (L.some(i => (D.sh[i].lab || []).length) ? 8 : 0); let best = null; for (let c = 1; c <= n; c++) { const rr = Math.ceil(n / c), cw = w / c, ch = h / rr, z = Math.min(cw - 16, (ch - lh - 14) * 1.12); if (!best || z > best.z + 1) best = { z, c, rr, cw, ch }; }
      L.forEach((i, j) => { const row = Math.floor(j / best.c), inRow = Math.min(best.c, n - row * best.c); out[i] = { x: x + (w - inRow * best.cw) / 2 + (j % best.c + 0.5) * best.cw, y: y + row * best.ch, w: best.cw, h: best.ch, lh }; }); };
    if (D.hoops) { const n = D.hoops.length, free = D.sh.map((_, i) => i).filter(i => D.sh[i].in == null), hh = H - nh - top, fh = free.length ? hh * 0.42 : 0; if (free.length) grid(free, 0, top, W, fh); D.hoops.forEach((hp, k) => { const w = (W - 8 * (n + 1)) / n, x = 8 + k * (w + 8), y = top + fh + 6, h = hh - fh - 12; hs.push([x, y, w, h]); grid(D.sh.map((_, i) => i).filter(i => D.sh[i].in === k), x + 6, y + 44, w - 12, h - 50); }); }
    else grid(D.order || D.sh.map((_, i) => i), 0, top, W, H - nh - top);
    return { c: out, hs, nh, top };
  }
  // (a very small room: the same picture, drawn smaller)
  const roomOf = (ctx, D) => { const r = ctx.room ? ctx.room() : { w: 0, h: 0 }; let w = r.w > 60 ? r.w : 620, h = r.h > 30 ? r.h : 330; const k = Math.max(1, (D && D.hoops ? 300 : 230) / h, 400 / w); return [Math.round(w * k), Math.round(h * k)]; };
  const box3 = c => [c.w - 18, c.h - c.lh - 16];
  function drawDm(ctx, D) {
    const [W, H] = roomOf(ctx, D), L = lay3(D, W, H), T = (x, y, t, fs, c, at) => `<text ${at || ''} x="${f1(x)}" y="${f1(y)}" font-size="${fs}" font-weight="800" fill="${c}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text>`, fit = (t, fs, w) => Math.min(fs, Math.max(15, w / (t.length * 0.56)));
    let g = '';
    L.hs.forEach(([x, y, w, h], k) => { const c = C3[D.hoops[k].c]; g += `<g data-hoop="${k}"><rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" rx="22" fill="#fff" stroke="${c[1]}" stroke-width="4"/>${T(x + w / 2, y + 25, D.hoops[k].t, f1(fit(D.hoops[k].t, 24, w - 16)), c[1])}</g>`; });
    if (D.top) g += T(W / 2, 24, D.top, f1(fit(D.top, 28, W - 20)), INK, 'data-top="1"');
    D.sh.forEach((o, i) => { const c = L.c[i]; if (!c) return; const [w, h] = box3(c), cy = c.y + 8 + h / 2, dx = o.dx || 0;
      if (o.ring) g += `<rect data-ring="${i}" x="${f1(c.x - c.w / 2 + 4)}" y="${f1(c.y + 2)}" width="${f1(c.w - 8)}" height="${f1(c.h - 4)}" rx="20" fill="#eaf2fe" stroke="${C3.b[1]}" stroke-width="5"/>`;
      let b = o.q ? `<rect x="${f1(-Math.min(w, h) * 0.3)}" y="${f1(-Math.min(w, h) * 0.3)}" width="${f1(Math.min(w, h) * 0.6)}" height="${f1(Math.min(w, h) * 0.6)}" rx="12" fill="#fff" stroke="#c2610c" stroke-width="4" stroke-dasharray="11 8"/>` + T(0, 2, '?', 40, '#c2610c') : o.sq ? flatG(o, Math.min(w, h) * 0.36) : solidG(o, w, h);
      if (o.block) { const s = scaleIn(mesh(o.k), w, h * 0.82), m = mesh(o.k), tp = m.sphere ? 0.8 : Math.max(...m.V.map(p => p[1])), bw = 0.85 * s, up = Math.cos(PITCH) * tp * s, okk = o.block === 'on', bh = bw * 0.36; b = `<g transform="translate(0 ${f1(h * 0.07)})">${solidG(o, w, h * 0.82)}</g><g data-block="${i}"><rect x="${f1(okk ? -bw / 2 : w / 2 - bw)}" y="${f1(okk ? h * 0.07 - up - bh : h / 2 - bh)}" width="${f1(bw)}" height="${f1(bh)}" rx="4" fill="${C3[okk ? 'g' : 'o'][0]}" stroke="${INK}" stroke-width="3.5"/></g>`; }
      g += `<g transform="translate(${f1(c.x + dx)} ${f1(cy)})"><g data-ds="${i}">${b}</g></g>`;
      if (o.no) { const z = Math.min(w, h) * 0.4; g += `<path data-no="${i}" d="M${f1(c.x - z)} ${f1(cy - z)}L${f1(c.x + z)} ${f1(cy + z)}M${f1(c.x + z)} ${f1(cy - z)}L${f1(c.x - z)} ${f1(cy + z)}" fill="none" stroke="#c92a2a" stroke-width="7" stroke-linecap="round" opacity="0.85"/>`; }
      if (o.lab && o.lab.length) g += `<g data-lab="${i}">${o.lab.map((t, j) => T(c.x, c.y + c.h - c.lh + 14 + j * 26, t, f1(fit(t, 23, c.w - 8)), o.ring || o.labA ? C3.b[1] : INK)).join('')}</g>`; });
    if (D.note) { const fs = fit(D.note, 32, W - 60), w = Math.min(W - 8, D.note.length * fs * 0.56 + 44); g += `<g data-note="1"><rect x="${f1(W / 2 - w / 2)}" y="${H - 54}" width="${f1(w)}" height="50" rx="12" fill="#fff" stroke="${D.ans ? C3.b[1] : INK}" stroke-width="3.5"/>${T(W / 2, H - 28, D.note, f1(fs), D.ans ? C3.b[1] : INK)}</g>`; }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${esc(D.sh.map(o => o.sq || US(o.k)).join(', '))}">${g}</svg>`;
    size(ctx, W, H);
  }
  // a flat shape (2D), for "flat or solid?" and one face on its own
  const FLAT = { square: [[-1, -1], [1, -1], [1, 1], [-1, 1]], rectangle: [[-1.5, -0.85], [1.5, -0.85], [1.5, 0.85], [-1.5, 0.85]], triangle: [[0, -1], [1.1, 0.9], [-1.1, 0.9]] };
  const flatG = (o, r) => o.sq === 'circle' ? `<circle cx="0" cy="0" r="${f1(r)}" fill="${C3[o.c || 'o'][0]}" stroke="${INK}" stroke-width="4"/>` : `<polygon points="${ptsS(FLAT[o.sq].map(p => [p[0] * r, p[1] * r]))}" fill="${C3[o.c || 'o'][0]}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`;
  // what moves between two steps: shapes go to their new place, then turn / open / fold / roll, then the new marks one by one
  function moveDm(A, B) {
    return (q, svg, ctx) => {
      const $ = s => [...svg.querySelectorAll(s)], [W, H] = roomOf(ctx, B), La = A && lay3(A, W, H), Lb = lay3(B, W, H), jobs = [];
      const news = (a, b) => Object.keys(b || {}).filter(k => !(a || {})[k]);
      if (B.hoops && !(A && A.hoops)) q.fade($('[data-hoop]'));
      if (A && B.top && A.top !== B.top) q.fade($('[data-top]'), { ms: 300 });
      let first = true;
      B.sh.forEach((o, i) => { const el = svg.querySelector(`[data-ds="${i}"]`), p = A && A.sh[i], a = p && La.c[i], b = Lb.c[i]; if (!el || !b) return;
        if (!p || p.k !== o.k || p.q !== o.q || p.sq !== o.sq) { if (A) { q.fade(el, { with: !first, ms: 450 }); first = false; } return; }
        const [aw, ah] = box3(a), [bw, bh] = box3(b), dx = a.x + (p.dx || 0) - b.x - (o.dx || 0), dy = a.y + 8 + ah / 2 - b.y - 8 - bh / 2, k = o.sq || o.q ? 1 : scaleIn(mesh(o.k), aw, ah) / scaleIn(mesh(o.k), bw, bh), pose = o.sq || o.q ? false : ['yaw', 'pitch', 'open', 'lie', 'roll'].some(z => (p[z] == null ? P0[z] : p[z]) !== (o[z] == null ? P0[z] : o[z]));
        if (Math.abs(dx) + Math.abs(dy) > 3 || Math.abs(k - 1) > 0.04) { const far = Math.hypot(dx, dy) > 60, rolls = pose && (o.roll || 0) !== (p.roll || 0); q.to(el, [{ transform: `translate(${f1(dx)}px,${f1(dy)}px) scale(${k.toFixed(3)})` }, { transform: 'translate(0,0) scale(1)' }], { ms: rolls ? 1700 : far ? 800 : 450, with: !(far && !rolls) || first }); first = false; }
        if (pose) jobs.push({ el, p, o, w: bw, h: bh }); });
      const T = jobs.length ? (jobs.some(j => (j.o.open || 0) !== (j.p.open || 0) || j.o.roll) ? 1700 : 1100) : 0; if (T) q.wait(jobs.some(j => j.o.roll) ? 0 : T);
      const paint = [], labs = [];
      B.sh.forEach((o, i) => { const p = (A && A.sh[i]) || {}, G = s => $(`[data-ds="${i}"] ${s}`);
        const nf = news(p.fc, o.fc).concat(Object.keys(o.fc || {}).filter(k => p.fc && p.fc[k] && p.fc[k] !== o.fc[k])), ne = news(p.ec, o.ec), nv = news(p.vc, o.vc), numbered = o.num && (o.num.f || o.num.e || o.num.v), quick = nf.length + ne.length + nv.length > 9 || B.sh.length > 2;
        const ord = (L, k) => (o.num && o.num[k] ? o.num[k].map(String).filter(x => L.includes(x)) : L);
        const pf = nf.filter(id => numbered || !A || true); if (pf.length) { if (numbered) ord(pf, 'f').forEach(id => { q.to(G(`[data-f="${id}"]`).slice(0, 80), null, { ms: 380, kf: e => [{ fill: e.dataset.b || '#fff' }, { fill: e.getAttribute('fill') }] }); q.fade(G(`[data-mk="f${id}"]`), { ms: 160 }); }); else pf.forEach(id => paint.push(...G(`[data-f="${id}"]`))); }
        ord(ne, 'e').forEach(id => { q.draw(G(`[data-e="${id}"]`), { gap: 200, ms: quick ? 180 : 340 }); q.fade(G(`[data-mk="e${id}"]`), { ms: quick ? 90 : 140 }); });
        ord(nv, 'v').forEach(id => { q.fade(G(`[data-v="${id}"]`), { ms: quick ? 130 : 260 }); q.fade(G(`[data-mk="v${id}"]`), { ms: quick ? 90 : 160 }); });
        if (o.block && !p.block) { const e = svg.querySelector(`[data-block="${i}"]`), [bw, bh] = box3(Lb.c[i]); if (e) q.to(e, o.block === 'on' ? [{ transform: 'translateY(-90px)', opacity: 0 }, { transform: 'none', opacity: 1 }] : [{ transform: `translate(${-bw * 0.35}px,${-bh * 0.85}px)`, opacity: 0 }, { transform: `translate(${-bw * 0.35}px,${-bh * 0.72}px)`, opacity: 1, offset: 0.45 }, { transform: 'none', opacity: 1 }], { ms: 1000 }); }
        if ((o.lab || []).join() !== (p.lab || []).join()) labs.push(...$(`[data-lab="${i}"]`)); });
      if (paint.length) q.to(paint, null, { ms: 700, kf: e => { const f = e.getAttribute('fill'), b = e.dataset.b || '#fff', k = e.getAttribute('stroke') === f; return k ? [{ fill: b, stroke: b }, { fill: f, stroke: f }] : [{ fill: b }, { fill: f }]; } });
      if (labs.length) q.fade(labs, { ms: 300 });
      q.draw($('[data-no]').filter(e => !(A && A.sh[e.dataset.no] && A.sh[e.dataset.no].no)), { gap: 250, ms: 350 });
      q.draw($('[data-ring]').filter(e => !(A && A.sh[e.dataset.ring] && A.sh[e.dataset.ring].ring)), { gap: 350, ms: 700 });
      if (B.note && !(A && A.note === B.note)) q.fade($('[data-note]'));
      if (!T) return q;
      // the turning itself is drawn frame by frame over the still picture, which comes back at the end (or at once: stop)
      return { play() {
        const run = q.play(); if (SM.RM() || !window.requestAnimationFrame) return run;
        const L = jobs.map(j => { const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'mo-x'); [...j.el.children].forEach(c => { c.style.visibility = 'hidden'; }); j.el.appendChild(g); return Object.assign(j, { g }); });
        let id = 0, over = false; const t0 = performance.now(), val = (o, z) => o[z] == null ? P0[z] : o[z];
        const end = () => { if (over) return; over = true; cancelAnimationFrame(id); L.forEach(j => { j.g.remove(); [...j.el.children].forEach(c => { c.style.visibility = ''; }); }); };
        const fr = now => { if (over) return; const u = Math.min(1, (now - t0) / T), e = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; if (u >= 1 || !svg.isConnected) return end();
          L.forEach(j => { const o = { k: j.o.k, fc: j.p.fc, stripe: j.o.stripe }; ['yaw', 'pitch', 'open', 'lie', 'roll'].forEach(z => { o[z] = val(j.p, z) + (val(j.o, z) - val(j.p, z)) * e; }); j.g.innerHTML = solidG(o, j.w, j.h); }); id = requestAnimationFrame(fr); };
        fr(t0); const stop = () => { end(); run.stop(); };
        return Object.assign({}, run, { ms: Math.max(run.ms, T), stop });
      } };
    };
  }
  const PNT = { cube: 'cubes?', cuboid: 'cuboids?|rectangular prisms?', 'square pyramid': '(?:square-based |square )?pyramids?', 'triangular pyramid': 'triang(?:le-based|ular-based|ular) pyramids?', 'triangular prism': 'triangular prisms?', 'hexagonal prism': 'hexagonal prisms?', cylinder: 'cylinders?', cone: 'cones?', sphere: 'spheres?' };
  const isNm = (t, k) => new RegExp('(^|[^a-z-])(?:' + PNT[k] + ')(?![a-z])').test(k === 'square pyramid' ? t.replace(/triang(le-based|ular-based|ular) pyramid/g, 'x') : t);
  const FACT = { cube: '6 square faces', cuboid: '6 faces, some long', 'square pyramid': '1 square, 4 triangles', 'triangular pyramid': '4 triangles', 'triangular prism': '2 triangles, 3 rectangles', 'hexagonal prism': '2 hexagons, 6 rectangles', cylinder: '2 circles, 1 curved surface', cone: '1 circle, 1 point', sphere: 'round all over' };
  const TELL = { cube: 'A cube has 6 square faces.', cuboid: 'It has 6 faces. Some faces are long.', 'square pyramid': 'It has 1 square face and 4 triangles. They meet at a point.', 'triangular pyramid': 'It has 4 triangle faces.', 'triangular prism': 'It has 2 triangle ends and 3 rectangles.', 'hexagonal prism': 'It has 2 hexagon ends and 6 rectangles.', cylinder: 'A cylinder has 2 circle faces and 1 curved surface.', cone: 'A cone has 1 circle face and 1 point.', sphere: 'A sphere is round all over. It has no flat face.' };
  const CNT = { cube: [6, 12, 8], cuboid: [6, 12, 8], 'square pyramid': [5, 8, 5], 'triangular pyramid': [4, 6, 4], 'triangular prism': [5, 9, 6], 'hexagonal prism': [8, 18, 12], cylinder: [2, 2, 0], cone: [1, 1, 1], sphere: [0, 0, 0] };
  const rolls = k => !POLY(k), stacks = k => /cube|(?:cuboid|rectangular prism)|prism|cylinder/.test(k), curvF = k => ({ cylinder: 2, cone: 1, sphere: 0 })[k];
  // the marks: every face of a solid, by color (flat faces g, curved surface o)
  const markF = k => { const m = mesh(k), o = {}; if (m.sphere) return { 0: 'o' }; m.F.forEach(f => { o[f.id] = f.flat ? 'g' : 'o'; }); return o; };
  const seeF = k => k === 'cone' ? { fc: markF(k), pitch: -0.42 } : { fc: markF(k) };
  const front0 = k => { const m = mesh(k), R = m.V.map(p => turnXY(p, YAW, PITCH)); return m.F.filter(f => { const n = turnXY(outN(m, f), YAW, PITCH); return n[2] > 1e-4; }).map(f => f.id).sort((a, b) => V3.avg(m.F[b].v.map(i => R[i]))[1] - V3.avg(m.F[a].v.map(i => R[i]))[1]); };
  function groupsE(k) {            // the edges in groups we can count: top, bottom, sides (a lying prism: 2 ends, then the long edges)
    const m = mesh(k); if (!POLY(k)) return k === 'cylinder' ? [['o', ['0'], 'round the top'], ['g', ['1'], 'around the bottom']] : k === 'cone' ? [['o', ['0'], 'around the bottom']] : [];
    const ax = k === 'triangular prism' ? 0 : 1, lo = Math.min(...m.V.map(p => p[ax])), hi = Math.max(...m.V.map(p => p[ax])), at = (e, v) => e.v.every(i => Math.abs(m.V[i][ax] - v) < 1e-6), A = m.E.filter(e => at(e, hi)), B = m.E.filter(e => at(e, lo)), S = m.E.filter(e => !at(e, hi) && !at(e, lo)), ids = L => L.map(e => String(e.id)), pyr = /pyramid/.test(k);
    return (pyr ? [['o', ids(B), 'on the bottom'], ['g', ids(S), 'going up to the point']] : ax ? [['o', ids(A), 'on the top'], ['g', ids(B), 'on the bottom'], ['p', ids(S), 'on the sides']] : [['o', ids(B), 'on one triangle end'], ['g', ids(A), 'on the other end'], ['p', ids(S), 'joining the ends']]);
  }
  function groupsV(k) {
    const m = mesh(k); if (!POLY(k)) return k === 'cone' ? [['o', ['0'], 'the point at the top']] : [];
    const ax = k === 'triangular prism' ? 0 : 1, lo = Math.min(...m.V.map(p => p[ax])), J = m.V.map((_, i) => i), B = J.filter(i => Math.abs(m.V[i][ax] - lo) < 1e-6).map(String), A = J.map(String).filter(i => !B.includes(i));
    return /pyramid/.test(k) ? [['o', B, 'on the bottom'], ['g', A, 'at the top point']] : ax ? [['o', A, 'on the top'], ['g', B, 'on the bottom']] : [['o', B, 'on one triangle end'], ['g', A, 'on the other end']];
  }
  function groupsF(k) {
    const m = mesh(k); if (/cube|(?:cuboid|rectangular prism)/.test(k)) { const a = front0(k); return [['o', a, 'we see'], ['g', m.F.map(f => f.id).filter(i => !a.includes(i)), 'hidden']]; }
    const by = {}; m.F.forEach(f => { const n = f.v.length; (by[n] = by[n] || []).push(f.id); }); const nm = { 3: 'triangle', 4: k === 'square pyramid' ? 'square' : 'rectangle', 6: 'hexagon' };
    return Object.keys(by).sort((a, b) => by[a].length - by[b].length).map((n, i) => ['og'[i], by[n], nm[n]]);
  }
  const ofC = (G, c) => { const o = {}; G.forEach(x => x[1].forEach(id => { o[id] = x[0]; })); return o; }, idsC = G => [].concat(...G.map(x => x[1]));
  const cap = t => t[0].toUpperCase() + t.slice(1), aan = t => (/^[aeiou]/.test(t) ? 'an ' : 'a ') + t, wl = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  function plan3(s, I) {
    const { y, o, g, a } = SM, Q = I.low.replace(/^(?:sort 3-?d shapes|(?:make )?patterns with 2d and 3d shapes|recogni[sz]e and name 3-?d shapes) /, '').replace(/\ba[b-f]{1,5}(?=cylinder|sphere|cone|cub|pyram|only|curved|rolls|fewer)/g, 'abc ').replace(/(cube|cone|sphere|cylinder|(?:cuboid|rectangular prism)|pyramid|prism)(s?)(?=cube|cone|sphere|cylinder|(?:cuboid|rectangular prism)|pyramid|prism)/g, '$1$2 '), anyNm = t => Object.keys(PNT).some(k => isNm(t, k)), A = I.exact || anyNm(SM.lower(I.answer)) ? SM.lower(I.answer) : '', all = Q + ' ; ' + A, cub = /(?:cuboid|rectangular prism)/.test(Q + A) && !/rectangular prism/.test(Q), E1 = SM.end, G1 = TK.EQ.g, A1 = (x, d) => TK.EQ.a(String(x).length > 27 ? String(x).split(/, | and /).length + ' shapes' : x, d), EQt = t => `<span class="eq-op">${esc(t)}</span><span class="eq-op">=</span>`;
    const nm = k => k === 'cuboid' ? 'rectangular prism' : k === 'square pyramid' ? (/square-based/.test(all) ? 'square-based pyramid' : /square pyramid/.test(all) || s.sols.some(x => /triangular pyr/.test(mesh(x.name).key)) ? 'square pyramid' : 'pyramid') : k === 'triangular pyramid' ? (/triangle-based/.test(all) ? 'triangle-based pyramid' : 'triangular pyramid') : k;
    const nms = k => nm(k) + 's', p3 = t => `<span class="dm-p">${esc(t)}</span>`, colr = { o, g, p: p3 }, pl = (n, w) => n + ' ' + (n === 1 ? w : w === 'vertex' ? 'vertices' : w + 's');
    let K = s.sols.map(x => mesh(x.name).key); const one = K.length === 1, k0 = K[0], uniq = [...new Set(K)], fail = null;
    const last = I.how[I.how.length - 1] || '', tfq = /true|false/.test(Q), ynq = /yes\s*no/.test(Q), verdict = ok => tfq ? (ok ? 'True' : 'False') : ok ? 'Yes' : 'No';
    const said = v => { const t = SM.lower(I.answer); return !/^\W*(true|false|yes|no)\b/.test(t) || new RegExp('^\\W*' + v.toLowerCase() + '\\b').test(t); };
    const howT = SM.lower(I.how.join(' ')), names = k => { const t = A || SM.lower(last); return anyNm(t) ? isNm(t, k) : anyNm(howT) ? isNm(howT, k) : !/[a-z]{4}/.test(A); };
    const plan = (kind, eq, steps) => ({ kind, eq, steps }), cntL = n => Array.from({ length: n }, (_, i) => i + 1).join(', ');
    const oneD = (x, k) => ({ sh: [Object.assign({ k: k || k0 }, x)] });
    // the solids named in the choices or the words, when the set-up has fewer
    const inWords = Object.keys(PNT).filter(k => isNm(I.opts.length ? SM.lower(I.opts.map(x => x.t).join(' ; ')) : Q, k));

    // an estimate: about n cubes in a layer, about m layers
    { const m1 = Q.match(/layer (?:of this prism )?is about (\d+) cubes/), m2 = Q.match(/about (\d+) layers/); if (one && m1 && m2) return null; }
    if (/count the cubes|how many cubes/.test(Q)) return null;

    /* a net: count its faces by shape, fold it up, name the solid ("which 3D shape does this net make", "a net has 4 rectangles and
       2 squares", "the net of a triangular prism", "how many squares in the net of a cube") */
    if (one && /\bnets?\b/.test(Q) && FOLD[k0]) {
      const many = /how many squares/.test(Q), tell = /complete the sentence/.test(Q), which = /which 3d shape|which shape/.test(Q); if (!many && !tell && !which || tfq || ynq) return null;
      const k = k0 === 'cuboid' ? 'square rectangular prism' : k0, m = mesh(k), N1 = k0 === 'triangular pyramid' && /triangular-based/.test(all) ? 'triangular-based pyramid' : nm(k0), side = f => f.v.map((v, i) => Math.hypot(...V3.sub(m.V[v], m.V[f.v[(i + 1) % f.v.length]]))), sqF = m.F.filter(f => { const L = side(f); return L.length === 4 && Math.max(...L) - Math.min(...L) < 1e-6; }).map(f => f.id), rest = m.F.map(f => f.id).filter(i => !sqF.includes(i));
      let G = k0 === 'cube' ? [['o', sqF, 'square']] : k0 === 'cuboid' ? [['o', rest, 'rectangle'], ['g', sqF, 'square']] : groupsF(k0).slice().sort((p, q) => (k0 === 'square pyramid' ? 0 : q[1].length - p[1].length)).map((x, i) => ['og'[i], x[1], x[2]]);
      const kk = G.map(x => pl(x[1].length, x[2])), tot = m.F.length, dd = (i, o2) => ({ sh: [Object.assign({ k, open: 1, fc: ofC(G.slice(0, i)), num: { f: idsC(G.slice(0, i)) } }, o2)] }); if (many && (k0 !== 'cube' || !SM.agrees(I, 6))) return null; if (which && !names(k0)) return null; if (tell && !SM.agrees(I, G.map(x => x[1].length))) return null;
      const HOW = { cube: 'The squares close up with no gap.', cuboid: 'The rectangles go around. The 2 squares close the ends.', 'square pyramid': 'The triangles go up and meet at a point.', 'triangular pyramid': '3 triangles go up and meet at a point.', 'triangular prism': 'The rectangles make a tube. The triangles close the ends.', 'hexagonal prism': 'The rectangles go around. The hexagons close the ends.' }[k0];
      const st = many || tell ? [{ say: `This is ${aan(N1)}. Open it out flat to see its ${y('net')}.`, D: { sh: [{ k }] } }] : [{ say: `A ${y('net')} is flat. It folds up to make a 3D shape. Look at each face.`, D: dd(0) }];
      G.forEach((x, i) => st.push({ say: `Count the ${x[2]}s: ${colr[x[0]](cntL(x[1].length))}.${i && which ? ` That is ${tot} faces in all.` : ''}`, D: Object.assign(dd(i + 1), { note: kk.slice(0, i + 1).join(', ') }) }));
      if (!tell) st.push({ say: `Fold it up. ${HOW}`, D: { sh: [{ k, fc: ofC(G) }] } });
      if (which) st.push({ say: `The net makes ${aan(N1).split(' ')[0]} ${a(N1)}.` + E1(`${cap(aan(N1))} has ${wl(kk)}.`, `${wl(kk).replace(/(\d+)/g, '<b>$1</b>')}: ${aan(N1)}.`), D: Object.assign({ sh: [{ k, fc: ofC(G) }] }, { note: cap(aan(N1)), ans: 1 }) });
      else st.push({ say: many ? `The net of a cube has ${a('6 squares')}.` + E1('A cube has 6 faces. Each face is 1 square.', '<b>6</b> faces, so <b>6</b> squares.') : `The net has ${kk.map(z => a(z)).join(' and ')}.` + E1(HOW, `${wl(kk).replace(/(\d+)/g, '<b>$1</b>')}.`), D: Object.assign(dd(G.length), { note: many ? '6 squares' : wl(kk), ans: 1 }) });
      return plan('net', d => `${EQt(which ? 'This net makes' : many ? 'Squares in the net' : `Net of ${aan(N1)}`)}${A1(which ? aan(N1) : many ? '6' : wl(kk), d)}`, st);
    }

    /* counting: faces, edges, vertices of one shape */
    const wantAll = /faces, edges|faces\s+edges\s+vertices/.test(Q) || (s.ask === '' && /complete the table/.test(Q)), straw = /straw/.test(Q);
    const ask = wantAll ? 'fev' : straw ? 'ev' : /how many edges|count the edges|sticker on each edge|\d+ edges|has edges|have edges|edges:/.test(Q) && /how many vertices/.test(Q) ? 'ev' : /edges/.test(Q) ? 'e' : /vert(ices|ex)/.test(Q) ? 'v' : /faces?/.test(Q) && /which 2d shapes are the faces|flat or curved\? count|(how many|count|has|have) .{0,34}faces|\d faces|faces do/.test(Q) ? 'f' : '';
    const riddle = /what am i|which shape\?|it rolls\. it has|^\s*\d curved surface/.test(Q);
    const cW = { f: 'face', e: 'edge', v: 'vertex' }, cI = { f: 0, e: 1, v: 2 }, nOf = (k, w) => CNT[k][cI[w]], flatW = k => POLY(k) ? 'face' : 'flat face';
    const wd = (k, w, n) => pl(n, w === 'f' ? flatW(k) : w === 'e' && rolls(k) && k !== 'sphere' ? 'curved edge' : cW[w]);
    // the steps that count one thing on one shape; tail: what the last count says too
    function countS(k, w, brief) {
      const S = [], m = mesh(k), n = nOf(k, w), word = w === 'f' ? flatW(k) : cW[w];
      if (w === 'f') {
        if (m.sphere) return [{ say: `Look all around the sphere. It is 1 ${o('curved surface')}. It has ${g('0 flat faces')}.`, D: { sh: [{ k, fc: { 0: 'o' }, yaw: YAW + PI / 2 }], note: '0 flat faces' } }];
        if (!POLY(k)) return [{ say: k === 'cone' ? `Turn it to see under it. The bottom is a circle: ${g('1 flat face')}.` : `The top is a circle: ${g('1 flat face')}.`, D: { sh: [{ k, fc: { 0: 'g' }, num: { f: [0] }, pitch: k === 'cone' ? -0.5 : PITCH }] } }].concat(k === 'cone' ? [] : [{ say: `Turn it over. The bottom is a circle too: ${g('2 flat faces')}.`, D: { sh: [{ k, fc: { 0: 'g', 1: 'g' }, num: { f: [0, 1] }, pitch: -0.42 }] } }])
          .concat([{ say: `The side is 1 ${o('curved surface')}. It is not a flat face.`, D: { sh: [{ k, fc: Object.assign(k === 'cone' ? { 0: 'g', 1: 'o' } : { 0: 'g', 1: 'g', 2: 'o' }), pitch: k === 'cone' ? -0.5 : -0.42 }], note: k === 'cone' ? '1 flat face, 1 curved surface' : '2 flat faces, 1 curved surface' } }]);
        const G = groupsF(k), box = /cube|(?:cuboid|rectangular prism)/.test(k), fc1 = ofC(G.slice(0, 1)), fc = ofC(G);
        if (box) return [{ say: `Count the faces we see: ${o('3 faces')}.`, D: { sh: [{ k, fc: fc1, num: { f: G[0][1] } }], note: '3' } }, { say: `Some faces hide at the back. Open the shape flat: ${g('3 more faces')}.`, D: { sh: [{ k, open: 1, fc, num: { f: idsC(G) } }], note: '3 + 3' } }];
        const sum = G.map(x => x[1].length).join(' + ');
        return (brief ? [] : [{ say: `Look at the ${nm(k)}. Some faces hide at the back.`, D: { sh: [{ k }] } }]).concat([{ say: `Open it flat. Now we see every face. Count ${G.length > 1 ? o(pl(G[0][1].length, G[0][2])) : o(pl(G[0][1].length, G[0][2] + ' face'))}.`, D: { sh: [{ k, open: 1, fc: fc1, num: { f: G[0][1] } }], note: G.length > 1 ? String(G[0][1].length) : '' } }], G.length > 1 ? [{ say: `Count on: ${g(pl(G[1][1].length, G[1][2]))} more.`, D: { sh: [{ k, open: 1, fc, num: { f: idsC(G) } }], note: sum } }] : []);
      }
      const G = w === 'e' ? groupsE(k) : groupsV(k), mk = w === 'e' ? 'ec' : 'vc';
      if (!G.length) return [{ say: w === 'e' ? 'Look for a line where 2 faces meet. The sphere is round all over.' : `Look for a corner. ${k === 'sphere' ? 'The sphere is round all over.' : 'The 2 edges are curved. They have no corners.'}`, D: { sh: [{ k, yaw: YAW + PI / 2, ec: k === 'cylinder' ? { 0: 'o', 1: 'o' } : {} }], note: `0 ${cW[w] === 'edge' ? 'edges' : 'vertices'}` } }];
      const show = brief ? [G.length] : G.map((_, i) => i + 1);
      return show.map(i => { const H = G.slice(0, i), x = G[i - 1]; return { say: brief ? `${w === 'e' ? 'Edges:' : 'Vertices (corners):'} ${G.map(z => `${colr[z[0]](z[1].length)} ${z[2]}`).join(', ')}.` : `${i === 1 ? (w === 'e' ? 'An edge is where 2 faces meet. ' : 'A vertex is a corner. ') : ''}Count the ${w === 'e' ? 'edges' : 'vertices'} ${x[2].replace(/^the /, 'at the ').replace('at the point', 'at the point')}: ${colr[x[0]](x[1].length)}.`,
        D: { sh: [{ k, [mk]: ofC(H), num: { [w]: idsC(H) } }], note: H.map(z => z[1].length).join(' + ') } }; });
    }
    const sumOf = (k, w) => { const G = w === 'f' ? (POLY(k) ? groupsF(k) : []) : w === 'e' ? groupsE(k) : groupsV(k); return G.length > 1 ? G.map(x => x[1].length).join(' + ') + ' = ' : ''; };
    const WHYC = { f: 'The faces at the back count too.', e: 'The dashed edges at the back count too.', v: 'The corners at the back count too.' };
    if (one && ask && !riddle && !/fewer than (?!6 vertices6? ?6 or)|at least|all 3d|odd|fewest|even/.test(Q)) {
      const k = k0, nums = ask.split('').map(w => nOf(k, w)), ws = ask.split('');
      if (ask.length > 1) {
        const st = ws.map(w => countS(k, w, w !== 'f')), S = []; st.forEach((L, i) => { const w = ws[i]; L.forEach((x, j) => { if (j === L.length - 1 && !/ 0 |0 flat/.test(x.D.note || '')) { x = Object.assign({}, x, { D: Object.assign({}, x.D, { note: sumOf(k, w) + wd(k, w, nOf(k, w)) }), say: x.say.replace(/\.$/, '') + `. That is ${a(wd(k, w, nOf(k, w)))}.` }); } S.push(x); }); });
        const cl = Q.match(/has (\d+) faces, (\d+) edges and (\d+) vert/), twice = Q.match(/straws make (\d+) /);
        if (S.length > 5) return null;
        const nb = straw ? `${nums[0]} straws and ${nums[1]} balls` : nums.map((n, i) => wd(k, ws[i], n)).join(', ');
        let end = straw ? `Each edge is a straw: ${a(nums[0] + ' straws')}. Each vertex is a ball: ${a(nums[1] + ' balls')}.` : `${cap(aan(nm(k)))} has ${ws.map((w, i) => a(wd(k, w, nums[i]))).join(', ')}.`, ok = SM.agrees(I, nums), v = '';
        if (twice) { end = `1 shape needs ${o(nums[0] + ' straws')}. ${twice[1]} shapes: ${twice[1]} × ${nums[0]} = ${a(nums[0] * +twice[1] + ' straws')}.`; ok = SM.agrees(I, [nums[0], nums[0] * +twice[1]]); }
        else if (straw && tfq) { const c1 = Q.match(/needs (\d+) straws/); if (c1) { v = verdict(+c1[1] === nums[0]); end = `It needs ${a(nums[0] + ' straws')}. ${a(v)}.`; ok = said(v); } else if (/must build/.test(Q)) { v = 'False'; end = `Count the edges: ${o(nums[0])}. We know it needs ${nums[0]} straws. We do not have to build it. ${a('False')}.`; ok = said(v); } else return null; }
        else if (straw && ynq) { v = A.startsWith('yes') ? 'Yes' : ''; if (!v || !ok) return null; end = `It needs ${a(nb)}. ${a('Yes')}, there are enough.`; const hv = Q.match(/(\d+) straws and (\d+)/); if (!hv || +hv[1] < nums[0] || +hv[2] < nums[1]) end = `It needs ${a(nb)}. ${a('Yes')}.`; }
        else if (cl) { const bad = [1, 2, 3].filter(i => +cl[i] !== nums[i - 1]); v = verdict(!bad.length); ok = said(v); end = bad.length ? `It has ${a(wd(k, ws[bad[0] - 1], nums[bad[0] - 1]))}, not ${cl[bad[0]]}. ${a(v)}.` : `Every number is right. ${a(v)}.`; }
        else if (tfq || ynq) return null;
        if (!ok && I.exact) return null; if (!ok && !I.exact && I.ans.length && !SM.agrees(I, nums[0])) return null;
        const lastD = S[S.length - 1].D;
        S.push({ say: end + E1(straw ? 'Straws are the edges. Balls are the corners.' : k === 'sphere' ? 'A sphere has no flat faces.' : 'Count the hidden ones at the back too.', straw ? `<b>${nums[0]}</b> straws and <b>${nums[1]}</b> balls.` : `<b>${nums[0]}</b> ${ws[0] === 'f' ? 'faces' : 'edges'}, <b>${nums[1]}</b> ${ws[1] === 'e' ? 'edges' : 'vertices'}${nums[2] != null ? `, <b>${nums[2]}</b> vertices` : ''}.`), D: { sh: [{ k, ec: ofC(groupsE(k)), vc: ofC(groupsV(k)) }], note: straw ? nb : nums.map((n, i) => pl(n, i === 0 && !POLY(k) ? 'flat face' : cW[ws[i]])).join(', '), ans: 1 } });
        void lastD; return plan('count all', d => `${EQt(cap(nm(k)))}${A1(straw ? nb : nums.join(', '), d)}`, S);
      }
      const w = ask, n = nOf(k, w), S = countS(k, w), cn = [...Q.matchAll(/(\d+) (curved |flat )?(faces|edges|vertices)/g)].filter(x => x[3][0] === w || (x[3][0] === 'v' && w === 'v')).map(x => +x[1]), who = I.claim || /says|agree|true/.test(Q);
      const W1 = wd(k, w, n);
      if (w === 'f' && !POLY(k) && !/how many|count/.test(Q)) return null;
      let end = `${sumOf(k, w)}${a(W1)}.`, v = '';
            if ((tfq || ynq) && cn.length) { const c = cn[cn.length - 1], right = c === n; v = verdict(right); if (!said(v)) return null; end = `${sumOf(k, w)}${a(W1)}${right ? '' : `, not ${c}`}. ${a(v)}.`; }
      else if (tfq || ynq) return null;
      else if (/mistake|wrong because/.test(Q) && cn.length) end = `${sumOf(k, w)}${a(W1)}, not ${cn[0]}. The ${p3('joining edges')} were missed.`;
      else if (!SM.agrees(I, n)) return null;
      if (/which group/.test(Q)) { const lq = Q.match(/fewer than (\d+)/); if (!lq) return null; const t = n < +lq[1] ? `fewer than ${lq[1]}` : `${lq[1]} or more`; if (A && !A.includes(t)) return null; end = `${sumOf(k, w)}${o(W1)}. ${n} ${n < +lq[1] ? 'is' : 'is not'} fewer than ${lq[1]}. The group is ${a(t + ' ' + (w === 'f' ? 'faces' : 'vertices'))}.`; }
      const L = S[S.length - 1].D, back = w === 'f' && POLY(k) ? { sh: [{ k, open: 1, fc: ofC(groupsF(k)), num: { f: idsC(groupsF(k)) } }] } : { sh: L.sh };
      S.push({ say: end + E1(!POLY(k) ? (w === 'f' ? 'A flat face can sit on the table.' : w === 'v' ? (k === 'cone' ? 'The round edge has no corner.' : 'A curved edge has no corners.') : k === 'sphere' ? 'No faces meet, so there are no edges.' : 'Each edge is a curved line.') : WHYC[w], `${cap(aan(nm(k)))} has <b>${W1}</b>.`), D: Object.assign({}, back, { note: `${sumOf(k, w)}${n} ${W1.replace(/^\d+ /, '')}`, ans: 1 }) });
      return plan('count', d => `${EQt(`${cap(w === 'f' ? (POLY(k) ? 'faces' : 'flat faces') : w === 'e' ? 'edges' : 'vertices')} of ${aan(nm(k))}`)}${A1(v ? `${n}: ${v}` : n, d)}`, S);
    }
    // "All 3D shapes have at least 1 vertex": one shape shows it is not so
    if (one && k0 === 'sphere' && /at least 1 vertex/.test(Q)) { const S = countS('sphere', 'v'); S.push({ say: `The sphere has ${a('0 vertices')}. So not all 3D shapes have a vertex: ${a('False')}.` + E1('1 shape with no vertex is enough to show it.', 'A sphere has <b>0</b> vertices.'), D: { sh: S[0].D.sh, note: '0 vertices: False', ans: 1 } }); S.unshift({ say: `The words say ${y('all')} 3D shapes. Try to find one with no vertex: a sphere.`, D: { sh: [{ k: 'sphere' }] } }); return plan('count', d => `${EQt('Vertices of a sphere')}${A1('0: False', d)}`, S); }

    /* comparing counts of 2 to 4 shapes */
    const cmp = !riddle && !one && ((/edges|vertices|faces/.test(Q) && (/more|fewer|fewest|order|another shape|same number|agree|even|how many|only shape|always|complete the table|less/.test(Q))) || /both have/.test(Q));
    if (cmp && !/curved surface/.test(Q) && K.length <= 5 && !/(right group|goes in|go in)/.test(Q) && !/fewer than \d+ \w+\s*\d/.test(Q)) {
      const both = /both have/.test(Q) || wantAll || /table|always/.test(Q);
      if (both && K.length === 2) {
        const lab = k => CNT[k].map((n, i) => pl(n, ['face', 'edge', 'vertex'][i])), D = j => ({ sh: K.map((k, i) => ({ k, fc: i <= j ? ofC([['y', front0(k)]]) : null, ec: i <= j ? ofC(groupsE(k)) : null, vc: i <= j ? ofC(groupsV(k)) : null, lab: [cap(nm(k))].concat(i <= j ? [lab(k).join(', ')] : ['', '']) })) });
        const S = K.map((k, j) => ({ say: `Count the ${nm(k)}: ${colr['og'[j]](lab(k).join(', '))}.`, D: D(j) })), same = CNT[K[0]].join() === CNT[K[1]].join();
        const need = I.exact ? I.ans.filter(n => !CNT[K[0]].concat(CNT[K[1]]).includes(n)) : []; if (need.length) return null;
        const t = same ? `They both have ${a(lab(K[0]).join(', '))}.` : `${cap(nm(K[0]))}: ${a(lab(K[0]).join(', '))}. ${cap(nm(K[1]))}: ${a(lab(K[1]).join(', '))}.`;
        S.push({ say: t + E1(same ? 'A cube is a box with square faces.' : 'We counted the hidden ones too.', same ? '<b>6</b> faces, <b>12</b> edges, <b>8</b> vertices.' : 'Count faces, then edges, then vertices.'), D: Object.assign(D(1), { note: same ? 'The same' : '', ans: 1 }) });
        S.unshift({ say: 'Look at the 2 shapes. We count the faces, the edges and the vertices.', D: D(-1) });
        return plan('compare', d => `${EQt('Faces, edges, vertices')}${A1(same ? CNT[K[0]].join(', ') : K.map(k => CNT[k].join(', ')).join(' | '), d)}`, S);
      }
      if (!ask || ask.length > 1) return null; const w = ask, N = K.map(k => nOf(k, w)), few = K.length > 2;
      const mk = (k, i, j) => { if (i > j) return { k, lab: [nm(k), ''] }; const G = w === 'f' ? [] : w === 'e' ? groupsE(k) : groupsV(k), x = { k, lab: [nm(k), wd(k, w, N[i])] }; if (w === 'f') { x.fc = {}; mesh(k).F.forEach(f => { if (f.flat) x.fc[f.id] = 'g'; }); } else { x[w === 'e' ? 'ec' : 'vc'] = ofC(G); if (!few) x.num = { [w]: idsC(G) }; } return x; };
      const D = (j, m) => Object.assign({ sh: K.map((k, i) => mk(k, i, j)) }, m), per = K.length > 3 ? 2 : 1, S = [];
      S.push({ say: w === 'f' ? 'Count the flat faces of each shape. The hidden ones count too.' : w === 'e' ? 'Count the edges of each shape. The dashed edges count too.' : 'Count the vertices (corners) of each shape. The hidden ones count too.', D: D(-1) });
      for (let j = 0; j < K.length; j += per) { const L = K.slice(j, j + per); S.push({ say: L.map((k, i) => `The ${nm(k)}: ${sumOf(k, w)}${colr['og'[i]](wd(k, w, nOf(k, w)))}.`).join(' '), D: D(Math.min(K.length, j + per) - 1) }); }
      if (S.length > 5) return null;
      let end, note, why = 'We counted every one, the hidden ones too.', echo, ring = null, order = null, res;
      const W2s = w === 'f' ? 'faces' : w === 'e' ? 'edges' : 'vertices', lt = Q.match(/fewer than (\d+)/), only = i => K.map((_, j) => j === i);
      if (/right number|wrong place/.test(Q)) { const b = N.findIndex((n, i) => i > 0 && i < N.length - 1 && !(N[i - 1] <= n && n <= N[i + 1]) && N.filter((_, j) => j !== i).every((v2, j, L) => !j || L[j - 1] <= v2)); if (b < 0 || !names(K[b])) return null; ring = only(b); res = nm(K[b]); end = `The numbers go ${N.join(', ')}. ${a(cap(res))}, ${N[b]}, is in the wrong place.`; note = N.join(', '); echo = `${N[b]} goes after ${Math.max(...N.filter((_, j) => j !== b))}.`; why = 'The numbers must get bigger each time.'; }
      else if (/order/.test(Q)) { if (new Set(N).size < N.length) return null; const od = N.map((_, i) => i).sort((p, q) => N[p] - N[q]); if (I.exact && !N.every(n => I.ans.includes(n))) return null; if (I.ans.some(n => !N.includes(n)) && I.exact) return null; order = od; res = od.map(i => N[i]).join(', '); /* the shapes move into order */ end = `Start with the ${/fewest/.test(Q) ? 'fewest' : 'smallest'}: ${od.map(i => `${nm(K[i])} ${a(N[i])}`).join(', ')}.`; note = ''; echo = `<b>${res}</b> goes up.`; why = `${N[od[0]]} is the fewest. ${N[od[od.length - 1]]} is the most.`; }
      else if (/even number of/.test(Q) && !tfq) { ring = N.map(n => n % 2 === 0); res = wl(K.filter((_, i) => ring[i]).map(nm)); end = `Even numbers end in 0, 2, 4, 6 or 8: ${K.filter((_, i) => ring[i]).map(k => a(`${nm(k)} ${nOf(k, w)}`)).join(', ')}.`; note = 'Even: ' + N.filter((_, i) => ring[i]).join(', '); why = `${N.filter(n => n % 2).join(', ') || 'No number'} is odd.`; echo = `Even: <b>${N.filter(n => n % 2 === 0).join(', ')}</b>.`; if (!SM.agrees(I, N.filter(n => n % 2 === 0))) return null; }
      else if (/even number/.test(Q) && tfq) { const b = N.findIndex(n => n % 2); if (b < 0 || !said('False')) return null; ring = only(b); res = 'False'; end = `${cap(aan(nm(K[b])))} has ${o(N[b])}. ${N[b]} is odd. So it is not true for all shapes: ${a('False')}.`; note = `${N[b]} is odd: False`; echo = `<b>${N[b]}</b> is an odd number.`; why = '1 shape with an odd number is enough.'; }
      else if (lt) { ring = N.map(n => n < +lt[1]); if (!ring.some(Boolean) || K.some((k, i) => ring[i] !== names(k)) && I.exact) return null; res = wl(K.filter((_, i) => ring[i]).map(nm)); end = `Fewer than ${lt[1]}: ${K.filter((_, i) => ring[i]).map(k => a(`${nm(k)} ${nOf(k, w)}`)).join(', ')}.`; note = `Fewer than ${lt[1]}: ${N.filter((_, i) => ring[i]).join(', ')}`; why = `${N.filter((_, i) => ring[i]).join(' and ')} ${N.filter((_, i) => ring[i]).length > 1 ? 'are' : 'is'} less than ${lt[1]}.`; echo = `Fewer than <b>${lt[1]}</b> ${W2s}.`; }
      else if (/another shape with 0/.test(Q)) { const b = N.indexOf(0); if (b < 0 || !names(K[b])) return null; ring = only(b); res = nm(K[b]); end = `${a(cap(aan(res)))} has 0 ${W2s} too.`; note = `0 ${W2s}: ${res}`; echo = `A ${res} has <b>0</b> ${W2s}.`; why = 'It is round all over, with no corner.'; }
      else if (K.length === 2 && /same number|agree|only shape/.test(Q)) { const eqn = N[0] === N[1], cv = /only shape/.test(Q) ? !eqn : eqn, v = verdict(cv); if (!said(v)) return null; res = v; end = eqn ? `Both have ${a(N[0] + ' ' + W2s)}. ${a(v)}.` : `${N[0]} and ${N[1]} are not the same. ${a(v)}.`; note = eqn ? `${N[0]} = ${N[1]}` : `${N[0]} and ${N[1]}`; if (/only shape/.test(Q)) end = `The ${nm(K[1])} has ${a(N[1] + ' faces')} too. So a cube is not the only one: ${a(v)}.`; echo = `Both have <b>${N[0]}</b> ${W2s}.`; }
      else if (K.length === 2 && /more|fewer/.test(Q) && !/how many .* on each/.test(Q)) { if (N[0] === N[1]) return null; const mo = N[0] > N[1] ? 'more' : 'fewer', big = N[0] > N[1] ? 0 : 1; if (/which shape has more/.test(Q)) { ring = only(big); res = nm(K[big]); if (!names(K[big])) return null; end = `${N[big]} is more than ${N[1 - big]}. ${a(`The ${res}`)} has more ${W2s}.`; } else { if (A && !A.includes(mo)) return null; res = mo; end = `${N[0]} is ${N[0] > N[1] ? 'more' : 'less'} than ${N[1]}. The ${nm(K[0])} has ${a(mo)} ${W2s}.`; } note = `${N[0]} ${N[0] > N[1] ? '>' : '<'} ${N[1]}`; echo = `<b>${N[big]}</b> is more than <b>${N[1 - big]}</b>.`; }
      else if (/how many/.test(Q)) { if (I.exact && !N.every(n => I.ans.includes(n) || !n)) return null; res = N.join(', '); end = K.map((k, i) => `${cap(nm(k))}: ${a(wd(k, w, N[i]))}`).join('. ') + '.'; note = ''; echo = K.length < 3 ? K.map((k, i) => `${cap(nm(k))}: <b>${N[i]}</b>.`).join(' ') : 'Count the hidden ones too.'; if (w === 'f' && K.some(k => !POLY(k))) why = 'A curved surface is not a flat face.'; }
      else return null;
      const DE = D(K.length, { note, ans: 1, order }); if (ring) DE.sh.forEach((x, i) => { x.ring = ring[i]; });
      S.push({ say: end + E1(why, echo), D: DE });
      return plan('compare', d => `${EQt(cap(W2s))}${A1(ring && String(res).length > 24 ? N.filter((_, i) => ring[i]).join(', ') : res, d)}`, S);
    }

    /* the same shape turned; flat or solid; one face; naming one shape */
    if (one && /(on its side|turns a|turned)/.test(Q) && /(new shape|not a)/.test(Q)) {
      const v = /new shape/.test(Q) ? 'No' : 'False'; if (!said(v)) return null; const fc = markF(k0), S = [{ say: `Look at the ${nm(k0)}. ${TELL[k0].replace(/^A \w+/, 'It')}`, D: oneD({ fc }) }, { say: `Turn it. Look again: ${POLY(k0) ? g('the same 6 faces') : `the same ${g('2 circles')} and ${o('curved surface')}`}.`, D: oneD({ fc, lie: -PI / 2, yaw: YAW - 0.35 }) }];
      S.push({ say: `Nothing changed but the way it sits. It is still ${a(aan(nm(k0)))}: ${a(v)}.` + E1('Turning a shape does not change it.', `Still <b>${aan(nm(k0))}</b>.`), D: Object.assign(oneD({ fc, lie: -PI / 2, yaw: YAW - 0.35 }), { note: `Still ${aan(nm(k0))}`, ans: 1 }) }); return plan('turn', d => `${EQt('New shape?')}${A1(v, d)}`, S);
    }
    if (one && k0 === 'cone' && /from cubes/.test(Q)) return !said('False') ? fail : plan('name', d => `${EQt('A cone from cubes')}${A1('False', d)}`, [{ say: `Cubes have only ${g('flat faces')}.`, D: { sh: [{ k: 'cube', fc: markF('cube'), lab: ['cube'] }, { k: 'cone', lab: ['cone'] }] } }, { say: `A cone has a ${o('curved surface')}.`, D: { sh: [{ k: 'cube', fc: markF('cube'), lab: ['cube'] }, { k: 'cone', fc: { 0: 'g', 1: 'o' }, lab: ['cone'] }] } }, { say: `Flat faces cannot make a smooth curve. ${a('False')}.` + E1('Cubes make flat faces and straight edges.', 'A cone is <b>curved</b>.'), D: { sh: [{ k: 'cube', fc: markF('cube'), lab: ['flat'] }, { k: 'cone', fc: { 0: 'g', 1: 'o' }, lab: ['curved'] }], note: 'False', ans: 1 } }]);
    if (one && k0 === 'cylinder' && /stack too/.test(Q)) return !said('Yes') ? fail : plan('stack', d => `${EQt('Can it stack?')}${A1('Yes', d)}`, [{ say: `On its side, the ${o('curved surface')} rolls.`, D: oneD({ lie: -PI / 2, yaw: 0.9, fc: { 0: 'g', 1: 'g', 2: 'o' } }) }, { say: `Stand it up. It has a ${g('flat face')} at the top and at the bottom.`, D: oneD({ fc: { 0: 'g', 1: 'g', 2: 'o' } }) }, { say: `Put a block on top. It stays. ${a('Yes')}, it can stack.` + E1('A flat face can hold a block.', 'It can <b>roll</b> and it can <b>stack</b>.'), D: Object.assign(oneD({ fc: { 0: 'g', 1: 'g', 2: 'o' }, block: 'on' }), { note: 'Yes, it can stack', ans: 1 }) }]);
    // one face: turn it to the front
    const faceQ = one && (/what shape is (this|each) face|flat shape on (the end of )?the|look at 1 face|2-?d shapes? on the|shape of a cube face|draw the print|shape is a circle|circle the face of|what shape is the print|the shape the box prints|flat face of the cone|circle the circle/.test(Q + ' ' + SM.lower(last ? I.how.join(' ') : '')) || (/what shape is/.test(Q) && /square/.test(SM.lower(last)) && !/cube, sphere/.test(Q)));
    if (faceQ && /^(cube|(?:cuboid|rectangular prism)|cylinder|cone)$/.test(k0)) {
      const bx = /cu/.test(k0), sq = k0 === 'cube' ? 'square' : bx ? 'rectangle' : 'circle', id = bx ? 5 : 0, on = k0 === 'cone' ? { pitch: -0.45 } : {}, thing = /\btin\b/.test(Q) ? 'tin' : /\bcan\b/.test(Q) && k0 === 'cylinder' ? 'can' : /\bbox\b/.test(Q) ? 'box' : nm(k0); if ((A || SM.lower(I.how.join(' '))) && !(A + SM.lower(I.how.join(' '))).includes(sq)) return null;
      return plan('face', d => `${EQt('The face')}${A1(sq, d)}`, [{ say: `Look at 1 ${bx ? 'face' : 'flat face'} of the ${thing}.`, D: oneD(Object.assign({ fc: { [id]: 'o' } }, on)) }, { say: bx ? `Turn it to the front. Count: ${o('4 sides')}${sq === 'square' ? ', all the same length' : ', 2 long and 2 short'}.` : `Turn it to the front. It is round. It has ${o('no straight sides')}.`, D: oneD(bx ? { fc: { 5: 'o' }, yaw: 0, pitch: 0 } : { fc: { 0: 'o' }, pitch: k0 === 'cone' ? -PI / 2 : PI / 2 }) },
        { say: `The face is ${a(aan(sq))}.` + (/each face/.test(Q) ? ' Every face is the same.' : '') + E1(sq === 'square' ? '4 equal sides and 4 square corners make a square.' : bx ? '4 square corners, 2 long sides, 2 short sides.' : 'A circle is round all the way.', `The face is <b>${aan(sq)}</b>.`), D: { sh: [Object.assign({ k: k0, fc: { [id]: 'o' }, lab: [thing] }, on), { k: k0, sq, lab: [sq], labA: 1 }], ans: 1 } }]);
    }
    // flat (2D) or solid (3D)
    const flatQ = /flat shape|2d|solid shape|which shape can you hold|which (shape )?is (a )?3d|circle the 3d|is a square|a cube is a 3d/.test(Q);
    if (flatQ && !riddle && !/2d faces/.test(Q)) {
      const sqs = k0 === 'cube' ? 'square' : k0 === 'cylinder' ? 'circle' : 'triangle', cs = /is a square/.test(Q), S2 = /hold|3d\?|circle the 3d|a cube is a 3d/.test(Q), wantFlat = /circle the (flat|2d)/.test(Q), sorts = /sort|color the|colou?r|is it 2d or 3d/.test(Q), L = (one || cs ? [k0] : uniq).slice(0, 3);
      if (/odd one out/.test(Q)) return null; if (!wantFlat && !sorts && !S2 && !cs) return null;
      const F = { k: k0, sq: sqs, c: 'o', lab: [''] }, D = (x, fl, so) => Object.assign({ sh: [Object.assign({}, F, { lab: [fl || ''] })].concat(L.map(k => Object.assign({ k, lab: [so || ''] }, x))) });
      const c3 = {}; const S = [{ say: `Look at ${aan(sqs)} and ${wl(L.map(k => aan(nm(k))))}.`, D: D(c3) }, { say: `The ${sqs} is ${o('flat')}, like a drawing on paper. We cannot hold it.`, D: D(c3, '2D: flat') }, { say: `Turn the ${L.length > 1 ? 'other shapes. They have' : nm(k0) + '. It has'} a front, a back and sides. We can hold ${L.length > 1 ? 'them' : 'it'}: ${g('solid')}.`, D: D({ yaw: YAW - 1.3, fc: null }, '2D: flat', '3D: solid') }];
      let end, res; if (cs) { const v = /do you agree|yes\s*no/.test(Q) ? 'No' : 'False'; if (!said(v)) return null; res = v; end = `A cube is ${a('3D')}. Its faces are ${a('squares')}. ${a(v)}.`; } else if (/true/.test(Q)) { res = 'True'; if (!said('True')) return null; end = `A cube is solid, so it is a 3D shape: ${a('True')}.`; }
      else if (wantFlat) { res = 'the ' + sqs; end = `Flat shapes are 2D. ${/2d shape/.test(Q) ? 'The 2D shape' : 'The flat shape'} is ${a('the ' + sqs)}.`; if (A && !A.includes(sqs) && !/^\W*[a-f]\b/.test(A)) return null; if (one && k0 === 'square pyramid') { res = 'the flat one'; end = `2D means ${a('flat')}. Circle the flat shape.`; } } else if (sorts) { res = 'flat: 2D. solid: 3D'; end = `Flat shapes are ${a('2D')}. Solid shapes are ${a('3D')}.`; } else { res = wl(L.map(nm)); end = `The 3D shape is ${a('the ' + res)}.`; }
      const DE = D({ yaw: YAW - 1.3 }, '2D: flat', '3D: solid'); DE.ans = 1; if (!sorts && !cs) DE.sh.forEach((x, i) => { x.ring = wantFlat ? !i : !!i; }); S.push({ say: end + E1('3D shapes have height, width and depth.', '2D is <b>flat</b>. 3D is <b>solid</b>.'), D: DE }); return plan('solid', d => `${EQt(sorts ? '2D or 3D' : cs ? 'A cube is a square' : /true/.test(Q) ? 'A cube is 3D' : wantFlat ? 'The flat shape' : 'The 3D shape')}${A1(res, d)}`, S);
    }

    // seen from above: look down on each one
    if (/top view|from above|bird looks down/.test(Q)) {
      const V = { cube: 'square', cuboid: 'rectangle', cylinder: 'circle', cone: 'circle', sphere: 'circle', 'square pyramid': 'square' }; if (K.length > 3 || !K.every(k => V[k] && k !== 'square pyramid')) return null; if (A && !K.every(k => A.includes(V[k]))) return null;
      const D = (j, z) => ({ sh: K.map((k, i) => ({ k, yaw: j && POLY(k) ? 0 : YAW, pitch: j ? PI / 2 : PITCH, fc: j ? (POLY(k) ? { 3: 'g' } : k === 'sphere' ? { 0: 'g' } : { 0: 'g' }) : null, lab: [j ? V[k] : nm(k)], labA: z })), ans: z });
      return plan('top', d => `${EQt('From above')}${A1(K.map(k => V[k]).join(', '), d)}`, [{ say: `Look at the ${wl(K.map(nm))} from the side.`, D: D(0) }, { say: `Now look down from above. We see only the top: ${wl([...new Set(K.map(k => g('a ' + V[k])))])}.`, D: D(1) }, { say: `From above, ${wl(K.map(k => `the ${nm(k)} is ${a('a ' + V[k])}`))}.` + E1('From above we do not see the sides.', `The top view is <b>${wl([...new Set(K.map(k => 'a ' + V[k]))])}</b>.`), D: D(1, 1) }]);
    }

    /* a riddle, clue by clue */
    if (riddle) {
      const P = [], add = (t, f, mark) => P.push({ t, f, mark });
      if (/rolls/.test(Q)) add('It rolls. Rolling needs a curved surface.', rolls, 'roll');
      const c1 = Q.match(/(\d) (?:circle|flat) faces?/), c5 = Q.match(/has (\d+) of the same shape\. they have (\d+) circle faces/) ;
      if (c5) add(`${c5[2]} circles, ${c5[1]} shapes: ${c5[2]} ÷ ${c5[1]} = ${c5[2] / c5[1]} circle faces on each shape.`, k => curvF(k) === c5[2] / c5[1], 'f'); else { if (/1 curved surface/.test(Q)) add('It has 1 curved surface.', rolls, 'c'); if (c1) add(`It has ${c1[1]} circle face${c1[1] === '1' ? '' : 's'}. A circle face is flat.`, k => curvF(k) === +c1[1], 'f'); }
      const f3 = Q.match(/(\d+) faces, (\d+) edges and (\d+) vert/), f4 = Q.match(/i have (\d+) faces\. (\d+) faces are triangles/);
      if (f3) add(`It has ${f3[1]} faces. Count the faces.`, k => POLY(k) && CNT[k][0] === +f3[1], 'f'), add('All its faces are squares.', k => k === 'cube', 'f');
      if (f4) add(`It has ${f4[1]} faces. Count the faces.`, k => POLY(k) && CNT[k][0] === +f4[1], 'f'), add(`${f4[2]} faces are triangles. The other ${f4[1] - f4[2]} are rectangles.`, k => k === 'triangular prism' && +f4[2] === 2, 'f');
      if (inWords.length > K.length) K = inWords; if (K.length === 1) K = f4 ? ['cube', 'square pyramid', 'triangular prism'] : K;
      if (P.length && K.length > 1) { let alive = K.map(() => true); const S = [{ say: `Look at the ${K.length} shapes. We use the clues one at a time.`, D: { sh: K.map(k => ({ k, lab: [nm(k)] })) } }];
      P.forEach((p, j) => { alive = alive.map((v, i) => v && p.f(K[i])); if (j > 2) return; const go = K.filter((_, i) => alive[i]); if (!go.length) return; S.push({ say: `${'og'[j] === 'o' ? o('Clue 1') : g(`Clue ${j + 1}`)}: ${p.t} ${go.length > 1 ? 'Keep' : 'Only'} ${wl(go.map(k => 'the ' + nm(k)))}${go.length > 1 ? '' : ' fits'}.`, D: { sh: K.map((k, i) => ({ k, ...seeF(k), no: !alive[i], lab: [nm(k)] })) } }); });
      const W = K.filter((_, i) => alive[i]); if (W.length !== 1 || !names(W[0])) return null;
      S.push({ say: `It is ${a(aan(nm(W[0])))}.` + E1('It fits every clue.', `${TELL[W[0]].replace(/^(It|A \w+) has/, 'It has').split('.')[0]}.`.replace(/(\d)/g, '<b>$1</b>')), D: { sh: K.map((k, i) => ({ k, ...seeF(k), no: !alive[i], ring: alive[i], lab: [nm(k)] })), ans: 1 } });
      return plan('riddle', d => `${EQt('The shape')}${A1(nm(W[0]), d)}`, S); }
    }

    /* the next shape in a pattern: the part that repeats comes from how the problem is done */
    if (/pattern|next shape|come next|to the 4th|missing shape/.test(Q)) {
      const nameList = t => { const out = [], re = new RegExp(Object.keys(PNT).sort((p, q) => PNT[q].length - PNT[p].length).map(k => `(${PNT[k]})`).join('|'), 'g'), ks = Object.keys(PNT).sort((p, q) => PNT[q].length - PNT[p].length); let m; while ((m = re.exec(t))) { const i = m.slice(1).findIndex(Boolean); out.push(ks[i]); } return out; };
      let L = [].concat(...I.how.map(x => SM.lower(x).split(/next|\d\. /))).map(nameList).sort((p, q) => q.length - p.length)[0] || [];
      const lp = howT.match(/loop ([a-z, ]+)\./), le = howT.match(/last shape is an? ([a-z ]+)/); if (lp && le) { const U = nameList(lp[1]), z = nameList(le[1])[0], at = U.indexOf(z); if (at >= 0 && U.length > 1) L = U.concat(U.slice(0, at + 1)); } if (L.length < 3 || /which|says|mistake|goes/.test(Q) && !/which 2 shapes come next/.test(Q)) return null;
      let u = 0; for (let n = 1; n < L.length; n++) if (L.every((k, i) => k === L[i % n])) { u = n; break; } if (!u || u > 3 || L.length < u + 1) return null;
      const more = /which 2 shapes/.test(Q) ? 2 : 1, seq = L.slice(0, 6), nx = []; let start = seq.length; if (/to the 4th/.test(Q)) return null;
      for (let i = 0; i < more; i++) nx.push(L[(start + i) % u]); if (!nx.every(names)) return null; const ps = 'og';
      const D = (c, n, z) => ({ sh: seq.map((k, i) => ({ k, lab: [nm(k)], fc: c > Math.floor(i / u) ? ofC([[ps[Math.floor(i / u) % 2], mesh(k).F.length ? [...new Set(mesh(k).F.map(f => f.id))] : [0]]]) : null })).concat(nx.map((k, i) => n > i ? { k, ring: 1, lab: [nm(k)] } : { k, q: 1, lab: [''] })), ans: z });
      return plan('pattern', d => `${EQt('Next')}${A1(wl(nx.map(nm)), d)}`, [{ say: `Read the pattern: ${seq.map(nm).join(', ')}.`, D: D(0, 0) }, { say: `Find the part that repeats: ${o(L.slice(0, u).map(nm).join(', '))}.`, D: D(1, 0) }, { say: `It starts again: ${g(L.slice(0, u).map(nm).join(', '))}.`, D: D(9, 0) }, { say: `Next: ${nx.map(k => a(nm(k))).join(', then ')}.` + E1('A pattern repeats the same part again and again.', `Next is <b>${wl(nx.map(nm))}</b>.`), D: D(9, 9, 1) }]);
    }

    /* sorting into 2 groups */
    const lt = Q.match(/fewer than (\d+) (faces|vertices)/), byName = uniq.length === 2 && isNm(Q, uniq[0]) && isNm(Q, uniq[1]) && !one, rule = /how (are|have) the shapes|what is the rule/.test(Q) && !(/how have/.test(Q) && K.every(rolls));
    const byKind = /flat faces.*curved surface|curved surface.*(no curved|flat faces)|curved or flat|flat or curved/.test(Q) || /flat faces or curved|flat faces:.*curved surface:|curved surface:.*flat faces:/.test(A);
    const rollS = /rolls.*does not roll|roll.*not roll/.test(Q), wrong = /wrong group|right group|khawla|sorted these/.test(Q);
    if (!one && (byKind || rollS || (lt && /or more|or \d faces|\d faces$/.test(Q)) || (/sort|rule|wrong group|sorted/.test(Q) && (byName || rule || wrong)))) {
      let T, f, tell;
      if (lt) { const n = +lt[1], i = lt[2] === 'faces' ? 0 : 2; f = k => CNT[k][i] < n; T = [`Fewer than ${n} ${lt[2]}`, i ? `${n} or more ${lt[2]}` : `${n} faces`]; tell = [`Count the ${lt[2]}. Fewer than ${n}`, i ? `${n} or more` : `${n} faces`]; K = uniq; if (!i && K.some(k => !f(k) && CNT[k][0] !== n)) return null; }
      else if (rollS || (wrong && /rolls/.test(Q))) { f = rolls; T = ['Rolls', 'Does not roll']; tell = ['A curved surface rolls', 'Only flat faces: it does not roll']; }
      else if (byKind) { f = rolls; T = ['Curved surface', 'Only flat faces']; tell = ['A curved surface', 'Only flat faces']; }
      else { const c = Object.keys(PNT).filter(k => isNm(Q, k)), pair = c.length === 2 ? c : uniq.slice(0, 2); if (pair.length < 2 || uniq.length > 2 && !wrong) return null; f = k => k === pair[0]; T = pair.map(k => cap(nms(k))); tell = T.slice(); if (wrong) { const bad = uniq.find(k => !pair.includes(k)), at = pair.findIndex(k => new RegExp('in the ' + PNT[k] + ' hoop').test(A)), b2 = bad || (at >= 0 ? pair[1 - at] : null); if (!b2 || at < 0 || !names(b2)) return null;
        const hp = [{ t: T[0], c: 'o' }, { t: T[1], c: 'g' }], sh = pair.map((k, i) => ({ k, in: i })).concat([{ k: b2, in: at }]), Dm = z => ({ hoops: hp, sh: sh.map((x, i) => Object.assign({ lab: [z ? nm(x.k) : ''] }, x, i === 2 && z > 1 ? { ring: 1 } : {})) });
        return plan('sort', d => `${EQt('Wrong group')}${A1('the ' + nm(b2), d)}`, [{ say: `Read the labels: ${o(T[0])} and ${g(T[1])}.`, D: Dm(0) }, { say: 'Name each shape in each group.', D: Dm(1) }, { say: `The ${T[at].toLowerCase()} group has a ${nm(b2)}. ${a('The ' + nm(b2))} is in the wrong group.` + E1(TELL[b2], `<b>${cap(aan(nm(b2)))}</b> is not a ${nm(pair[at])}.`), D: Object.assign(Dm(2), { ans: 1 }) }]); } }
      if (/own rule/.test(Q)) return null; if (uniq.length === 2 && !lt) K = [uniq[0], uniq[1], uniq[0], uniq[1]]; const same2 = K.length === 4 && uniq.length === 2, g0 = same2 ? [K.find(f)].filter(Boolean) : K.filter(f), g1 = same2 ? [K.find(k => !f(k))].filter(Boolean) : K.filter(k => !f(k)), nG = k => same2 ? nms(k) : nm(k); if (!g0.length || !g1.length || K.length > 6) return null;
      if (I.exact && !rule && !wrong && !byName && !g0.concat(g1).some(names) && !/[a-f]\b/.test(A)) return null;
      const hp = [{ t: T[0], c: 'o' }, { t: T[1], c: 'g' }], cntL = k => lt ? [String(CNT[k][lt[2] === 'faces' ? 0 : 2])] : [nm(k)], mkv = k => lt ? (lt[2] === 'faces' ? { fc: ofC([[f(k) ? 'o' : 'g', Object.keys(markF(k))]]) } : { vc: ofC(groupsV(k)) }) : byKind || rollS || wrong ? seeF(k) : { fc: ofC([[f(k) ? 'o' : 'g', Object.keys(markF(k))]]) };
      const D = (j, z) => ({ hoops: hp, sh: K.map(k => Object.assign({ k, lab: j ? cntL(k) : [nm(k)] }, j ? mkv(k) : {}, (f(k) ? j > 0 : j > 1) ? { in: f(k) ? 0 : 1 } : {})), ans: z });
      let end = same2 && !byKind && !rollS ? `The ${a(nms(g0[0]))} go together. The ${a(nms(g1[0]))} go together.` : `${T[0]}: ${wl(g0.map(k => a(nG(k))))}. ${T[1]}: ${wl(g1.map(k => a(nG(k))))}.`, res = `${g0.length} and ${g1.length}`, why = lt ? 'Every shape fits its label.' : byName && !byKind && !rollS ? 'The same shapes go together.' : 'A curved surface rolls. A flat face does not.', echo = `<b>${T[0]}</b>, or <b>${T[1].toLowerCase()}</b>.`;
      if (wrong) { const b = K.find(names); if (!b || !said('No')) return null; res = 'the ' + nm(b); end = `The ${nm(b)} goes in "${f(b) ? T[0] : T[1]}". ${a('No')}: ${a('the ' + nm(b))} was in the wrong group.`; }
      if (rule) { res = byKind ? 'curved or flat' : 'by name'; end = byKind ? `One group has a curved surface. One group has only flat faces. The rule is ${a('curved or flat')}.` : `One group is ${nms(g0[0])}. One group is ${nms(g1[0])}. The rule is ${a('by name')}.`; why = 'The shapes in 1 group are the same in this way.'; if (I.exact && !(byKind ? /curved/.test(A) : /name/.test(A))) return null; }
      if (/how have/.test(Q)) return null;
      return plan('sort', d => `${EQt(rule ? 'The rule' : wrong ? 'Wrong group' : 'Sort')}${A1(rule || wrong ? res : same2 && !byKind && !rollS ? `${nms(g0[0])}, ${nms(g1[0])}` : `${g0.length} and ${g1.length}`, d)}`, [{ say: `Look at the ${K.length} shapes. We make 2 groups.`, D: D(0) }, { say: same2 ? `Put the ${o(nms(g0[0]))} in one group.` : `${tell[0]}: ${wl(g0.map(k => o(nG(k))))}.`, D: D(1) }, { say: same2 ? `Put the ${g(nms(g1[0]))} in the other group.` : `${tell[1]}: ${wl(g1.map(k => g(nG(k))))}.`, D: D(2) }, { say: end + E1(why, echo), D: D(2, 1) }]);
    }
    if ((rule && !/how have/.test(Q)) || wrong || /own rule|sort /.test(Q)) return null;

    /* the odd one out: the same shapes as on the slide */
    if (/odd one out/.test(Q)) {
      let L = K, odd = -1; const t = A || SM.lower(I.how.join(' '));
      if (uniq.length === 2) { const n = clamp((I.text.match(/ABCDE|ABCD|ABC/) || ['ABC'])[0].length, 3, 5), le = (A.match(/^\W*([a-e])\b/) || [])[1], c = uniq.filter(k => isNm(A || SM.lower(last), k)); const od = c.length === 1 ? c[0] : null; if (!od) return null; odd = le ? 'abcde'.indexOf(le) : n - 1; if (odd >= n) return null; L = Array.from({ length: n }, (_, i) => i === odd ? od : uniq.find(k => k !== od)); }
      else { const c = L.map(rolls); if (c.filter(Boolean).length === 1) odd = c.indexOf(true); else if (c.filter(x => !x).length === 1) odd = c.indexOf(false); else return null; if (A && !names(L[odd])) return null; }
      const od = L[odd], ot = L.find((_, i) => i !== odd), diff = rolls(od) !== rolls(ot), D = (j, z) => ({ sh: L.map((k, i) => ({ k, ...(j > 0 && (i !== odd || j > 1) ? seeF(k) : {}), lab: [z ? nm(k) : ''], ring: z && i === odd })), ans: z, one: 1 }); void t;
      return plan('odd', d => `${EQt('Odd one out')}${A1('the ' + nm(od), d)}`, [{ say: `Look at all ${L.length} shapes. What is the same?`, D: D(0) }, { say: diff ? `${L.length - 1} shapes have ${rolls(ot) ? o('a curved surface') : g('only flat faces')}.` : `${L.length - 1} shapes are the same: ${uniq.length === 2 ? wl([g(nms(ot))]) : g('the same kind')}.`, D: D(1) }, { say: diff ? `1 shape has ${rolls(od) ? o('a curved surface') : g('only flat faces')}.` : `1 shape is different. ${TELL[od]}`, D: D(2) },
        { say: `The odd one out is ${a('the ' + nm(od))}.` + E1(diff ? (rolls(od) ? 'It is the only one with a curved surface.' : 'It is the only one with no curved surface.') : `The others are ${nms(ot)}.`, `The <b>${nm(od)}</b> is different.`), D: D(2, 1) }]);
    }

    /* the ones that ... (roll, stack, curved, flat, square faces, a name) */
    if (!one || inWords.length) {
      let f = null, hd, S = null, kind = 'pick', lab, res; const row = (x, z) => ({ sh: K.map((k, i) => Object.assign({ k }, x(k, i))), ans: z });
      if (/which (shapes?|objects?|one)? ?(roll|rolls)|that rolls?|objects roll|will roll|ball game/.test(Q)) { f = rolls; hd = 'The shapes that roll'; const lie = k => k === 'cylinder' ? -PI / 2 : k === 'cone' ? -PI / 2 - 0.46 : 0, yw = k => k === 'cylinder' ? 1.05 : k === 'cone' ? 0.75 : YAW, w = K.length > 1 ? 7 : 40;
        const at = (k, j) => { const c = !POLY(k); return { lie: lie(k), yaw: yw(k) + (k === 'cone' && j > 0 ? 0.9 : 0), roll: c && j > 0 ? 2 * PI : 0, dx: (c ? 1 : 0.3) * (j > 0 ? w : -w), stripe: 1, lab: [j > 0 ? (c ? 'rolls' : 'slides') : ''] }; };
        S = [{ say: 'Push each shape. Which ones roll?', D: row(k => at(k, 0)) }, { say: `A ${o('curved surface')} rolls. ${g('Flat faces')} only slide.`, D: row(k => Object.assign(at(k, 1), { fc: markF(k) })) }]; lab = k => Object.assign(at(k, 1), { fc: markF(k), lab: [nm(k)], dx: 0 }); }
      else if (/which (shapes|objects) stack|that stacks?|can the sphere stack/.test(Q)) { f = k => stacks(k); hd = 'The shapes that stack'; S = [{ say: 'Which shapes stack? Look for a flat face at the top.', D: row(k => ({ lab: [''] })) }, { say: `Put a block on each one. On a ${g('flat face')} it stays. On a point or a curve it ${o('falls off')}.`, D: row(k => ({ block: f(k) ? 'on' : 'off', lab: [f(k) ? 'stays' : 'falls off'] })) }]; lab = k => ({ block: f(k) ? 'on' : 'off', lab: [nm(k)] }); }
      else if (/how have the shapes/.test(Q) || /compare the shapes/.test(Q)) { f = K.every(rolls) ? rolls : K.every(POLY) ? POLY : null; if (!f) return null; hd = f === rolls ? 'Curved surface' : 'Flat faces'; }
      else if (/made (this|the circle) print|make this print/.test(Q) && (/circle/.test(Q) || K.every(k => !names(k) || rolls(k)))) { f = names; hd = 'It prints a circle'; }
      else if (/with (a )?curved surface|has a curved surface/.test(Q)) { f = rolls; hd = 'Curved surface'; }
      else if (/only flat faces/.test(Q)) { f = POLY; hd = 'Only flat faces'; }
      else if (/triangle faces/.test(Q)) { f = k => /triang|pyramid/.test(k); hd = 'Triangle faces'; }
      else if (/with square faces/.test(Q)) { f = k => k === 'cube'; hd = 'Square faces'; }
      if (f && !S) S = [{ say: 'Look at each shape. Is each part flat or curved?', D: row(k => ({ lab: [''] })) }, { say: `${o('Orange')} is a curved surface. ${g('Green')} is a flat face.`, D: row(k => ({ ...seeF(k), lab: [''] })) }], lab = k => ({ ...seeF(k), lab: [nm(k)] });
      if (f) { const W = K.filter(f); if (!W.length || W.length === K.length && !A && !/how have/.test(Q) || K.length < 2) return null; if (A && anyNm(A) && !/can the/.test(Q) && !W.every(names) && !/ball|drum|orange/.test(A)) return null; if (false) return null; res = wl(W.map(nm));
        S.push({ say: `${/can the sphere stack/.test(Q) ? `${a('No')}, the sphere rolls off. ` : ''}${hd}: ${W.map(k => a(nm(k))).join(', ')}.` + E1(/roll/.test(hd) ? 'A curved surface can roll.' : /stack/.test(hd) ? 'A flat face holds the next block.' : f === POLY ? 'They have no curved surface.' : /Triangle/.test(hd) ? 'Its sides are triangles.' : /print/.test(hd) ? 'A flat circle face prints a circle.' : /Square/.test(hd) ? 'Every face has 4 equal sides.' : 'We can feel the curve with a hand.', `${W.length > 1 ? 'The' : 'The'} <b>${W.length > 2 ? wl(W.map(nm)) : res}</b>.`), D: row(k => Object.assign(lab(k), { ring: f(k) }), 1) });
        return plan(kind, d => `${EQt(hd)}${A1(res, d)}`, S); }
      // a claim or a choice between cube and cuboid: the faces tell
      if (K.length === 2 && K.includes('cube') && K.includes('cuboid') && /cube or a (?:cuboid|rectangular prism)|this is a cube|box/.test(Q)) {
        const t = A || SM.lower(I.how.join(' ')), big = /(?:cuboid|rectangular prism)|some (faces )?are long|long/.test(t) && !/^\W*cube\b/.test(t) ? 'cuboid' : /cube/.test(t) ? 'cube' : null; if (!big) return null; const claimQ = /this is a cube/.test(Q), v = claimQ ? (big === 'cube' ? 'Yes' : 'No') : '', fc = (k, c) => ofC([[c, mesh(k).F.map(z => z.id)]]);
        const D = (j, z) => ({ sh: ['cube', 'cuboid'].map((k, i) => ({ k, open: j > i ? 1 : 0, fc: j > i ? fc(k, 'og'[i]) : null, ring: z && k === big, lab: [nm(k)] })), ans: z });
        return plan('faces', d => `${EQt('The shape')}${A1(nm(big), d)}`, [{ say: `Is it a cube or a ${nm('cuboid')}? Look at the faces.`, D: D(0) }, { say: `Open the cube flat: ${o('6 squares')}, all the same.`, D: D(1) }, { say: `Open the ${nm('cuboid')} flat: ${g('some faces are long')}.`, D: D(2) }, { say: `${big === 'cube' ? 'All the faces on the slide are squares' : 'Some faces on the slide are long'}. ${v ? a(v) + ', it' : 'It'} is ${a(aan(nm(big)))}.` + E1(big === 'cube' ? 'All 6 faces of a cube are squares.' : 'A cube has only square faces.', `It is <b>${aan(nm(big))}</b>.`), D: D(2, 1) }]);
      }
      // find it by its name
      const m = Q.match(/(?:circle|find|which is|draw a ring round|(?:tick|check(?: off)?)|color) (?:all )?(?:the |a |an )?(?:things that are |object that is a )?([a-z- ]+)/), two = /find an? .*find an? /.test(Q), wN = m ? Object.keys(PNT).filter(k => isNm(two ? Q : m[1], k)) : [], W = wN.filter(k => K.includes(k));
      if (!one && (W.length === 1 || (two && W.length === 2)) && W.length === wN.length && !/match|name of/.test(Q)) { const k1 = W[0], hs = k => k === 'sphere' ? `${cap(aan(nm(k)))} is ${FACT[k]}` : `${cap(aan(nm(k)))} has ${FACT[k].replace(', 1 point', ' and 1 point').replace(', 1 curved', ' and 1 curved')}`; if (I.exact && anyNm(A) && !W.every(k => isNm(A, k))) return null;
        return plan('pick', d => `${EQt('Find')}${A1(wl(W.map(nm)), d)}`, [{ say: `We look for ${wl(W.map(k => y(aan(nm(k)))))}. ${W.length > 1 ? W.map(hs).join('. ') + '.' : hs(k1).replace(/^An? [a-z -]+? (has|is)/, 'It $1') + '.'}`, D: row(() => ({ lab: [''] })) }, { say: `Look at each shape: ${g('flat faces')} are green, a ${o('curved surface')} is orange.`, D: row(k => ({ ...seeF(k), lab: [FACT[k]] })) }, { say: `Here ${W.length > 1 ? 'are' : 'is'} ${wl(W.map(k => a('the ' + nm(k))))}.` + E1(k1 === 'sphere' ? 'It has no flat face and no edge.' : hs(k1) + '.', W.length > 1 ? W.map(k => `The <b>${nm(k)}</b>.`).join(' ') : `This is the <b>${nm(k1)}</b>.`), D: row(k => ({ ...seeF(k), ring: W.includes(k), lab: [nm(k)] }), 1) }]); }
    }

    /* names: what each shape has, then its name */
    if (/needs/.test(Q)) return null;
    if (!one && /what is (it|the shape)|find the shape/.test(Q) && uniq.filter(names).length === 1 && anyNm(A)) K = uniq.filter(names);
    if (/name|match|what shape is|what is (it|the shape)|explain|what is the same|draw something|find a|line to match|what am i|it is a|find the (shape|cylinder)/.test(Q) || (one && (/name/.test(howT) || (isNm(Q, k0) && /circle the/.test(Q)) || (riddle && names(k0))))) {
      if (/almost|nearly/.test(A)) return null; const k = K[0];
      if (K.length === 1 || uniq.length === 1 || (/what shape is this/.test(Q) && names(k))) {
        if (!one) K = [k]; if (A && !isNm(A, k) && !/any/.test(A)) return null; const fc = markF(k), up = POLY(k), G = up && k !== 'cube' && k !== 'cuboid' ? groupsF(k) : null, S = [{ say: 'Look at the shape. What faces does it have?', D: oneD({}, k) }];
        if (up) S.push({ say: `Open it flat: ${k === 'cube' ? g('6 faces, all squares') : k === 'cuboid' ? g('6 faces, some are long') : G.length > 1 ? `${o(pl(G[0][1].length, G[0][2]))} and ${g(pl(G[1][1].length, G[1][2]))}` : g(FACT[k])}.`, D: oneD({ open: 1, fc: G && G.length > 1 ? ofC(G) : ofC([['g', mesh(k).F.map(z => z.id)]]) }, k) });
        else S.push({ say: k === 'sphere' ? `Turn it. It is ${o('round all over')}. It has no flat face.` : k === 'cone' ? `Turn it. It has ${g('1 circle face')}, ${o('1 curved surface')} and a point.` : `Turn it. It has ${g('2 circle faces')} and ${o('1 curved surface')}.`, D: oneD({ fc, pitch: k === 'sphere' ? PITCH : -0.45, yaw: YAW + PI / 2 }, k) });
        S.push({ say: `It is ${a(aan(nm(k)))}.` + E1(TELL[k], `It is <b>${aan(nm(k))}</b>.`), D: Object.assign(oneD({ ...(up ? { fc: S[1].D.sh[0].fc } : S[1].D.sh[0]), lab: [nm(k)], labA: 1 }, k), { ans: 1 }) }); return plan('name', d => `${EQt('The shape')}${A1(nm(k), d)}`, S);
      }
      if (K.length > 4 || uniq.length !== K.length) return null; if (I.exact && !K.every(names) && !/find a|find the/.test(Q)) return null;
      const D = (j, z) => ({ sh: K.map(k => ({ k, ...(j ? seeF(k) : {}), lab: [j ? FACT[k] : '', z ? nm(k) : ''], labA: z })), ans: z }), to = {}; A.split(/[,;·]/).forEach(t => K.forEach(k => { const m = t.match(new RegExp('(?:' + PNT[k] + ') to (?:the )?([a-z ]+)')) || t.match(new RegExp('([a-z ]+) to (?:the )?(?:' + PNT[k] + ')')); if (m) to[k] = m[1].trim(); }));
      const mt = K.every(k => to[k]), cf = /circle faces?, 1 curved/.test(Q);
      return plan('name', d => `${EQt(mt ? 'Match' : 'The names')}${A1(mt ? K.map(k => `${nm(k)}: ${to[k]}`).join(', ') : K.map(nm).join(', '), d)}`, [{ say: 'Look at each shape. Which parts are flat? Which are curved?', D: D(0) }, { say: `${g('Green')} faces are flat. ${o('Orange')} is curved. Read what each one has.`, D: D(1) }, { say: `${K.map(k => a(mt ? `${nm(k)}: ${to[k]}` : cf ? `${curvF(k)} circle face${curvF(k) === 1 ? '' : 's'}: ${nm(k)}` : nm(k))).join(', ')}.` + E1('The faces tell us the name.', K.length < 4 ? `<b>${K.map(nm).join('</b>, <b>')}</b>.` : 'Look at the <b>faces</b> first.'), D: D(1, 1) }]);
    }
    return null;
  }
  /* round 2: problems plan3 has no words for (which picture shows the edges, the best shape for the bottom, a row that does not repeat ...) */
  function planX(s, I) {
    const { y, o, g, a } = SM, Q = I.low, A = SM.lower(I.answer || ''), H = SM.lower((I.how || []).join(' ')), K = s.sols.map(x => mesh(x.name).key), k0 = K[0], nm = k => k === 'square pyramid' ? 'pyramid' : k === 'cuboid' ? 'rectangular prism' : k, plan = (kind, eq, steps) => ({ kind, eq, steps }), box = k => k === 'cube' || k === 'cuboid', E1 = SM.end, A1 = (x, d) => TK.EQ.a(x, d), EQt = t => `<span class="eq-op">${esc(t)}</span><span class="eq-op">=</span>`;
    if (K.length === 1 && k0 === 'cube' && /which cube shows its edges/.test(Q) && /^\W*b\b/.test(A)) { const D = j => ({ sh: [{ k: k0, vc: ofC(groupsV(k0)), lab: ['A', j > 0 ? 'vertices' : ''] }, { k: k0, ec: ofC(groupsE(k0)), lab: ['B', j > 1 ? 'edges' : ''], ring: j > 1 }, { k: k0, fc: ofC(groupsF(k0)), lab: ['C', j > 0 ? 'faces' : ''] }] });
      return plan('which', d => `${EQt('The edges are in')}${A1('B', d)}`, [{ say: 'Look at the 3 cubes. What is colored on each one?', D: D(0) }, { say: `A has points: ${o('vertices')}. C has flat parts: ${g('faces')}.`, D: D(1) }, { say: `An edge is a line where 2 faces meet. ${a('B')} shows the edges.` + E1('A vertex is a point. A face is flat.', 'An edge is a <b>line</b>.'), D: D(2) }]); }
    if (K.length === 1 && k0 === 'cube' && I.low.length < 4 && /draw 4 squares in a row\. add 1 above and 1 below/.test(H)) { const F = mesh('cube').F.map(f => f.id), fc = c => Object.fromEntries(F.map(i => [i, c]));
      return plan('net', d => `${EQt('Net of a cube')}${A1('4 in a row, 1 above, 1 below', d)}`, [{ say: `A cube has ${y('6 square faces')}.`, D: { sh: [{ k: k0, fc: fc('y') }] } }, { say: `Open it flat. Count ${o('4 squares')} in a row.`, D: { sh: [{ k: k0, open: 1, fc: fc('o') }], note: '4 in a row' } }, { say: `Then ${a('1 above')} and ${a('1 below')}. That is 6 squares.` + E1('Fold it: 4 go around, 1 is the top, 1 is the bottom.', '4 in a row, <b>1</b> above, <b>1</b> below.'), D: { sh: [{ k: k0, open: 1, fc: fc('o'), num: { f: F } }], note: '4 + 1 + 1 = 6', ans: 1 } }]); }
    if (K.length === 3 && new Set(K).size === 3 && /find the missing shape/.test(Q) && K.every(k => H.includes(nm(k))) && H.includes(`the repeating part is ${K.map(nm).join(', ')}`)) { const w = (H.match(/the box is an? (\w+)/) || [])[1], x = K.findIndex(k => nm(k) === w); if (x < 0) return null; const R = K.map(k => ({ k, lab: [nm(k)] }));
      return plan('pattern', d => `${EQt('Missing shape')}${A1(w, d)}`, [{ say: `Find the part that repeats: ${o(K.map(nm).join(', '))}.`, D: { sh: R } }, { say: `Say the pattern again. Stop at the box: ${K.map((k, i) => i === x ? '?' : nm(k)).join(', ')}.`, D: { sh: R.concat(K.map((k, i) => i === x ? { k, q: 1, lab: [''] } : { k, lab: [nm(k)] })) } }, { say: `The ${a(w)} goes ${x ? `after the ${nm(K[x - 1])}` : `before the ${nm(K[1])}`}. The missing shape is the ${a(w)}.` + E1('The same part comes again and again.', `${K.map(k => nm(k) === w ? `<b>${w}</b>` : nm(k)).join(', ')}.`), D: { sh: R.concat(K.map((k, i) => ({ k, lab: [nm(k)], ring: i === x }))) } }]); }
    if (K.length === 6 && /repeating pattern/.test(Q) && /^\W*no\b/.test(A)) { const a1 = K.slice(0, 3), b1 = K.slice(3), bad = a1.map((k, i) => k !== b1[i]); if (!bad.some(Boolean)) return null; const D = j => ({ sh: K.map((k, i) => ({ k, lab: [nm(k)], ring: j > 1 && i > 2 && bad[i - 3] })) });
      return plan('pattern', d => `${EQt('Does it repeat?')}${A1('No', d)}`, [{ say: `The first 3 are ${o(a1.map(nm).join(', '))}.`, D: D(0) }, { say: `The next 3 are ${g(b1.map(nm).join(', '))}.`, D: D(1) }, { say: `The order changed. It does not repeat. ${a('No')}.` + E1('A repeating pattern has the same order each time.', 'The order must stay <b>the same</b>.'), D: D(2) }]); }
    if (/best shape for the bottom/.test(Q) && K.filter(k => /(?:cuboid|rectangular prism)/.test(k)).length === 1 && /(?:cuboid|rectangular prism)/.test(Q + A)) { const i = K.indexOf('cuboid'), oth = K.filter((_, j) => j !== i), D = j => ({ sh: K.map((k, x) => ({ k, lab: [nm(k)], ring: j > 1 && x === i, block: j > 0 ? (box(k) || k === 'cylinder' ? 'on' : 'off') : null })) });
      return plan('stack', d => `${EQt('Best for the bottom')}${A1('rectangular prism', d)}`, [{ say: 'The bottom shape must stand still and hold a block on top.', D: D(0) }, { say: `Put a block on each one. ${oth.filter(k => k !== 'cylinder').map(k => `The ${nm(k)} drops it`).join('. ')}.`, D: D(1) }, { say: `The ${a('rectangular prism')} has a big flat top and a flat bottom. It is the best.` + E1('Flat on the top and flat on the bottom.', 'A <b>flat</b> top holds more blocks.'), D: D(2) }]); }
    if (/best shape for the top/.test(Q) && K.length === 2 && K.includes('cone') && K.includes('sphere') && /cone/.test(A)) { const i = K.indexOf('cone'), D = j => ({ sh: K.map((k, x) => ({ k, lab: [nm(k)], ring: j > 1 && x === i, fc: j > 0 && k === 'cone' ? { 0: 'g', 1: 'o' } : j > 0 ? { 0: 'o' } : null, pitch: j === 1 && k === 'cone' ? -0.5 : PITCH })) });
      return plan('stack', d => `${EQt('Best for the top')}${A1('cone', d)}`, [{ say: 'The top shape must sit on the tower and not roll off.', D: D(0) }, { say: `The cone has ${g('1 flat face')} under it. The sphere is ${o('curved')} all over, so it rolls off.`, D: D(1) }, { say: `The ${a('cone')} sits on its flat face. It makes a pointed roof.` + E1('A flat face sits still.', 'The <b>cone</b> sits. The sphere rolls.'), D: D(2) }]); }
    if (/which print goes with each shape/.test(Q) && K.join() === 'cylinder,cuboid' && /circle/.test(A) && /rectangle/.test(A)) { const S1 = { k: 'cylinder', lab: ['can'], fc: { 0: 'g' } }, S2 = { k: 'cuboid', lab: ['box'], fc: ofC([['o', front0('cuboid')]]) }, c = { k: 'cylinder', sq: 'circle', c: 'g', lab: ['circle'] }, r = { k: 'cuboid', sq: 'rectangle', c: 'o', lab: ['rectangle'] };
      return plan('print', d => `${EQt('Can, box')}${A1('circle, rectangle', d)}`, [{ say: 'Look at the flat face that makes each print.', D: { sh: [{ k: 'cylinder', lab: ['can'] }, { k: 'cuboid', lab: ['box'] }] } }, { say: `The end of the can is round. It prints a ${a('circle')}.`, D: { sh: [S1, c] } }, { say: `The face of the box has 4 straight sides. It prints a ${a('rectangle')}.` + E1('The print has the same shape as the face.', 'Can: <b>circle</b>. Box: <b>rectangle</b>.'), D: { sh: [S1, c, S2, r] } }]); }
    if (K.length === 1 && k0 === 'square pyramid' && /which is a 3d shape/.test(Q) && /a is flat: a triangle\. b is solid: a pyramid/.test(H)) { const D = j => ({ sh: [{ k: k0, sq: 'triangle', c: 'o', lab: ['A', j > 0 ? 'flat' : ''] }, { k: k0, lab: ['B', j > 1 ? 'solid' : ''], ring: j > 1 }] });
      return plan('which', d => `${EQt('3D shape')}${A1('B', d)}`, [{ say: 'Look at each shape. Is it flat or solid?', D: D(0) }, { say: `A is a triangle. It is ${o('flat')}, so it is 2D.`, D: D(1) }, { say: `${a('B')} is a pyramid. It is solid, so it is a ${a('3D shape')}.` + E1('You can pick up a 3D shape and turn it.', 'Flat is 2D. <b>Solid</b> is 3D.'), D: D(2) }]); }
    return null;
  }
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    let p = null; try { p = plan3(JSON.parse(ctx.start), SM.info(P)); } catch (e) { p = null; }
    if (!p) { try { p = planX(JSON.parse(ctx.start), SM.info(P)); } catch (e) { p = null; } }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map((x, i) => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(i ? p.steps[i - 1].D : null, x.D) })) });
  }
  // a problem that asks for a shape's name (or to find a shape by its name) opens with the names hidden
  const nameAsk = () => { try { const el = TK.probEl && TK.probEl(), t = el ? SM.lower(TK.textOf(el)) : ''; return /name the shape|write the name|what am i|what shape is this|match the shape|circle (all )?the (cube|(?:cuboid|rectangular prism)|sphere|cone|cylinder|pyramid)s?\b|which is an? (cube|(?:cuboid|rectangular prism)|sphere|cone|cylinder|pyramid)\b|cube or a (?:cuboid|rectangular prism)/.test(t); } catch (e) { return false; } };
  const def = {
    demo, _plan: plan3,
    key: 'shapes3d', title: '3D shapes', icon: '🧊', place: 'tab', kit: 'Shapes', headH: 0, fluid: 'both',
    // one shape on its own stands tall (the controls beside it); several in a row or a net: the controls under them
    ctrlAt: ctx => ctx.s.sols.length === 1 && !ctx.s.ex ? 'side' : 'under', winId: 'p-shapes3d',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      let names = namesOf(cfg); if (!cfg.shape && !cfg.shapes) names = ['cube', 'square pyramid', 'cylinder'].filter(n => mesh(n));
      if (!names.length) names = ['cube'];
      const sh = new Set((Array.isArray(cfg.show) ? cfg.show : cfg.show ? String(cfg.show).split(/\s*,\s*/) : []).map(x => String(x).toLowerCase()));
      const sols = names.slice(0, 8).map(n => { const m = mesh(n); return { name: n, yaw: YAW, pitch: PITCH, fm: sh.has('faces') ? all(m.nF) : [], em: sh.has('edges') ? all(m.nE) : [], vm: sh.has('vertices') ? all(m.nV) : [] }; });
      return { sols, act: 0, ex: sh.has('net') ? 'net' : sh.has('faces2d') || sh.has('flat faces') ? 'faces2d' : '', hideNames: !!cfg.hideNames, ask: ASK[String(cfg.ask || '').toLowerCase()] || '', rev: cfg.hideNames || nameAsk() ? {} : { n: true } };
    },
    fix(ctx) { ctx.s.sols = ctx.s.sols.filter(so => mesh(so.name)); if (!ctx.s.sols.length) ctx.s.sols = this.init({}).sols; ctx.s.act = clamp(ctx.s.act, 0, ctx.s.sols.length - 1); ctx.s.ask = ctx.s.ask || ''; },
    // the picked shape's counts: each a "?" to show (its name is on the picture)
    read(ctx) {
      const s = ctx.s, so = s.sols[s.act], m = mesh(so.name), c = m.counts, pre = s.sols.length > 1 ? (ctx.shown('n') ? US(m.key) : 'Shape ' + (s.act + 1)) + ': ' : '';
      return [{ k: 'f' + s.act, label: pre + 'Faces', val: c.f }, { k: 'e' + s.act, label: 'Edges', val: c.e }, { k: 'v' + s.act, label: 'Vertices', val: c.v }];
    },
    controls(ctx) {
      const s = ctx.s, i = s.act, so = s.sols[i], m = mesh(so.name), turned = so.yaw !== YAW || so.pitch !== PITCH, any = s.sols.some(x => x.fm.length || x.em.length || x.vm.length);
      const cnt = kind => { const [mk, nk, word, Word] = KIND[kind], n = m[nk], on = n > 0 && so[mk].length >= n;
        return { t: 'btn', k: 'c' + kind, label: on ? `Take the numbers off the ${word}` : `Count the ${word}`, html: Word, ic: 'check', on, opt: true, dis: !n, why: `It has no ${word}`,
          run: () => { so[mk] = on ? [] : all(n); if (!on) s.rev[kind + i] = true; } }; };
      return [cnt('f'), cnt('e'), cnt('v'),
        { t: 'seg', k: 'ex', label: 'Open it out', val: s.ex, opt: true, opts: [['', 'No'], ['faces2d', '2D faces'], ['net', 'Net']], pick: v => { s.ex = v; } },
        ctx.shown('n') ? { t: 'btn', k: 'names', label: 'Hide the names', ic: 'eyeoff', opt: true, run: () => { s.rev.n = false; s.all = false; } }
          : { t: 'btn', k: 'names', label: 'Show the names', ic: 'eye', opt: true, run: () => { s.rev.n = true; } },
        { t: 'btn', k: 'front', label: 'Turn it back', ic: 'undo', opt: true, dis: !turned, why: 'It has not been turned', run: () => { so.yaw = YAW; so.pitch = PITCH; } },
        { t: 'btn', k: 'clear', label: 'Clear the marks', ic: 'trash', opt: true, dis: !any, why: 'Nothing is marked', run: () => { s.sols.forEach(x => { x.fm = []; x.em = []; x.vm = []; }); } },
      ];
    },
    // what the model shows (tools_touch_test): the names on show, the picked shape's counts on show, the numbers on the
    // marks, the 2D faces' words
    shows(ctx) {
      const s = ctx.s, out = [], so = s.sols[s.act], m = mesh(so.name);
      if (ctx.shown('n')) s.sols.forEach(x => out.push(US(mesh(x.name).key)));
      ['f', 'e', 'v'].forEach(k => { if (ctx.shown(k + s.act)) out.push(m.counts[k]); });
      s.sols.forEach(x => [x.fm, x.em, x.vm].forEach(a => a.forEach((_, j) => out.push(String(j + 1)))));
      if (s.ex === 'faces2d') out.push(this.faceWords(m));
      return out;
    },
    // a count that is the problem's answer (not a number it gives): its marks are not put on at Load (the count stays "?"),
    // and Show steps counts that
    hideAnswer(cfg, A) {
      const ms = namesOf(cfg).map(mesh); if (!ms.length) return cfg;
      const drop = { f: ['faces', 'faces2d', 'flat faces', 'net'], e: ['edges'], v: ['vertices'] }, hit = k => ms.some(m => A.hit(num(String(m.counts[k]).split(' ')[0])));
      let show = (Array.isArray(cfg.show) ? cfg.show : cfg.show ? String(cfg.show).split(/\s*,\s*/) : []).map(x => String(x).toLowerCase());
      ['f', 'e', 'v'].forEach(k => { if (hit(k)) { show = show.filter(x => !drop[k].includes(x)); if (!cfg.ask) cfg.ask = KIND[k][2]; } });
      cfg.show = show; return cfg;
    },
    faceWords(m) {
      const fl = m.sphere ? [] : T3().flatFaces(m), cnt = {}; fl.forEach(q => { cnt[q.name] = (cnt[q.name] || 0) + 1; });
      const words = Object.keys(cnt).map(k => W3.plural(cnt[k], k)); if (/curved/.test(m.counts.f)) words.push('1 curved surface');
      return 'Faces: ' + (words.join(', ') || 'none');
    },
    // Show steps (Tim, 4 Dec): one face (edge, vertex) marked and lit a step with the count so far ("Face 3: 3 faces so
    // far"); the faces at the front first, then the shape turned right round (from the back and below) for the others; more
    // than 9: two or more a step. Only what is asked (or every count that is a "?"), then the name when it is hidden
    steps(ctx) {
      const s = ctx.s, i = s.act, so = s.sols[i], m = mesh(so.name), L = [];
      const ks = s.ask ? [s.ask] : ['f', 'e', 'v'].filter(k => !ctx.shown(k + i));
      const cell = `[data-sol="${i}"]`;
      // the faces drawn at the front now (the picture on screen is this state)
      const front = new Set([...ctx.v.box.querySelectorAll(`${cell} polygon[data-f], ${cell} circle[data-f]`)].map(e => +e.dataset.f));
      const turn = S => { const x = S.sols[i]; x.yaw = so.yaw + Math.PI; x.pitch = -so.pitch; };
      const unturn = S => { const x = S.sols[i]; x.yaw = so.yaw; x.pitch = so.pitch; };
      // an edge's hit line is see-through: a copy of it, drawn, is what lights
      const edgeHi = ids => c => ids.map(id => { const e = c.v.box.querySelector(`${cell} line[data-e="${id}"]`); if (!e) return null;
        const q = e.cloneNode(); ['data-e', 'stroke-opacity', 'pointer-events'].forEach(a => q.removeAttribute(a)); q.setAttribute('stroke-width', '7'); q.setAttribute('pointer-events', 'none'); e.parentNode.appendChild(q); return q; }).filter(Boolean);
      ks.forEach(k => {
        const [mk, nk, word] = KIND[k], n = m[nk], one = word.replace(/ices$/, 'ex').replace(/s$/, ''), c = String(m.counts[k]);
        const done = /^\d+$/.test(c) ? `It has ${c} ${n === 1 ? one : word}` : `${KIND[k][3]}: ${c}`;
        if (!n) { L.push({ say: `It has no ${word}`, run: S => { S.rev[k + i] = true; } }); return; }
        let ids = all(n);
        if (k === 'f') ids = ids.filter(x => front.has(x)).concat(ids.filter(x => !front.has(x)));
        const per = Math.ceil(n / Math.max(3, Math.floor(9 / ks.length))), nf = k === 'f' ? ids.filter(x => front.has(x)).length : n;
        const cuts = []; [[0, nf], [nf, n]].forEach(([p0, p1]) => { for (let a = p0; a < p1; a += per) cuts.push([a, Math.min(p1, a + per)]); });
        cuts.forEach(([a, b]) => {
          const grp = ids.slice(a, b), last = b === n, back = k === 'f' && a >= nf && nf > 0;
          const O1 = one[0].toUpperCase() + one.slice(1), Ws = word[0].toUpperCase() + word.slice(1);
          const what = b - a === 1 ? `${O1} ${b}` : `${Ws} ${a + 1} to ${b}`;
          L.push({ say: `${back && a === nf ? 'Turn it around. ' : ''}${what}: ${b} ${b === 1 ? one : word}${last ? `. ${done}` : ' so far'}`,
            run: S => { S.sols[i][mk] = ids.slice(0, b); if (back) turn(S); else unturn(S); if (last) S.rev[k + i] = true; },
            hi: k === 'e' ? edgeHi(grp) : grp.map(x => `${cell} [data-${k}="${x}"]`) });
        });
      });
      if (!ctx.shown('n')) L.push({ say: `It is a ${US(m.key)}`, run: S => { S.rev.n = true; }, hi: `[data-name="${i}"] text` });
      return L.slice(-10);
    },
    summary: ctx => { const s = ctx.s; return { shapes: s.sols.map(so => so.name), act: s.act, ex: s.ex, marked: s.sols.map(so => [so.fm.length, so.em.length, so.vm.length]), turned: s.sols.map(so => Math.round((so.yaw - YAW) * 100) / 100), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // a cell per shape, about as wide as it is tall (no wide empty margins); the 2D faces or the net beside one shape, or
    // under several
    // (one shape on its own: its cell the room's shape, so it draws as big as the room allows)
    cells(s, rm) {
      const n = s.sols.length, ex = !!s.ex;
      if (ex && n === 1) return { cells: [[0, 0, 400, 400]], exBox: [400, 0, 500, 400], W: 900, H: 400 };
      if (n === 1 && rm && rm.w > 40 && rm.h > 40) { const ra = rm.w / rm.h, W = ra >= 1 ? Math.round(370 * ra) : 340, H = ra >= 1 ? 370 : Math.round(Math.min(340 / ra, 640)); return { cells: [[0, 0, W, H]], exBox: null, W, H }; }
      const per = Math.min(n, 4), rows = Math.ceil(n / per), cw = n > 4 ? 260 : n > 1 ? 300 : 340, ch = n > 4 ? 300 : n > 1 ? 340 : 370, H = rows * ch, W = Math.max(per * cw, ex ? 600 : 0), x0 = (W - per * cw) / 2;
      return { cells: s.sols.map((x, i) => [x0 + (i % per) * cw, Math.floor(i / per) * ch, cw, ch]), exBox: ex ? [0, H, W, 340] : null, W, H: H + (ex ? 340 : 0) };
    },
    extra(s, m, x, y, w, h) {
      const T = (tx, ty, t, fs, cls = 'w3-ink') => `<text class="${cls}" x="${tx}" y="${ty}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${esc(t)}</text>`;
      let g = `<rect class="s3-box" x="${x + 6}" y="${y + 6}" width="${w - 12}" height="${h - 12}" rx="12"/>`, fill = s.col['s' + s.act] || m.color;
      if (s.ex === 'net') {
        if (m.sphere || !m.netFn) return g + T(x + w / 2, y + 30, 'Net of a sphere', 22) + T(x + w / 2, y + h / 2, 'A sphere has no net: no flat faces.', 20, 'w3-mut');
        const polys = T3().fitPolys(m.netFn(), x + 24, y + 56, w - 48, h - 76);
        return g + T(x + w / 2, y + 30, 'Net of a ' + US(m.key), 22) + polys.map(pl => `<polygon class="s3-poly" points="${pl.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" style="fill:${fill}"/>`).join('');
      }
      const fl = m.sphere ? [] : T3().flatFaces(m);
      g += T(x + w / 2, y + 30, this.faceWords(m), 20);
      if (!fl.length) return g + T(x + w / 2, y + h / 2 + 10, 'No flat faces', 22, 'w3-mut');
      // every face at the same scale; a name under each only when there is room (the heading counts them)
      const k = fl.length, per = k > 6 ? 4 : k, cw = (w - 40) / per, rows = Math.ceil(k / per), chh = (h - 70) / rows, nmd = cw > 105, B = fl.map(q => { const X = q.pts.map(p => p[0]), Y = q.pts.map(p => p[1]); return [Math.min(...X), Math.min(...Y), Math.max(...X) - Math.min(...X), Math.max(...Y) - Math.min(...Y)]; });
      const z = Math.min((cw - 12) / Math.max(...B.map(q => q[2])), (chh - (nmd ? 34 : 12)) / Math.max(...B.map(q => q[3])));
      fl.forEach((q, i) => {
        const cx = x + 20 + (i % per + 0.5) * cw, cy = y + 52 + Math.floor(i / per) * chh + (chh - (nmd ? 28 : 0)) / 2, [bx, by, bw, bh] = B[i];
        g += `<polygon class="s3-poly" points="${q.pts.map(p => (cx + (p[0] - bx - bw / 2) * z).toFixed(1) + ',' + (cy + (p[1] - by - bh / 2) * z).toFixed(1)).join(' ')}" style="fill:${fill}"/>` + (nmd ? T(cx, cy + (chh - 28) / 2 + 12, q.name, 18, 'w3-mut') : '');
      });
      return g;
    },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, L = this.cells(s, ctx.room ? ctx.room() : null), sel = ctx.sel || {};
      Object.defineProperty(s, '_L', { value: L, writable: true, configurable: true, enumerable: false });
      let g = '';
      s.sols.forEach((so, i) => {
        const [x, y, w, h] = L.cells[i], m = mesh(so.name), cx = x + w / 2, cy = y + (h - 46) / 2 + 4, sc = scaleIn(m, w - 8, h - 54), c0 = m.color;
        m.color = s.col['s' + i] || c0;
        g += `<g data-sol="${i}"><rect class="s3-cell${i === s.act && s.sols.length > 1 ? ' act' : ''}${sel.sol === i ? ' hi' : ''}" x="${x + 4}" y="${y + 4}" width="${w - 8}" height="${h - 8}" rx="14"/>${T3().render3(m, so, cx, cy, sc)}</g>`;
        m.color = c0;
        const on = ctx.shown('n');
        g += `<g data-name="${i}"><rect class="w3-hit" x="${x + 10}" y="${y + h - 50}" width="${w - 20}" height="46" rx="10"/><text class="${on ? 'w3-ink' : 'w3-mut'}" x="${cx}" y="${y + h - 26}" font-size="26" text-anchor="middle" dominant-baseline="middle" font-weight="700" pointer-events="none">${esc(on ? US(m.key) : 'Shape ' + (i + 1))}</text></g>`;
      });
      if (L.exBox) g += this.extra(s, mesh(s.sols[s.act].name), ...L.exBox);
      v.box.innerHTML = `<svg viewBox="0 0 ${L.W} ${L.H}" xmlns="${NS}" role="img" aria-label="3D shapes" class="s3-svg">${g}</svg>`;
      size(ctx, L.W, L.H);
    },
    parts: '[data-sol], [data-name]',
    partLabel: (ctx, el) => { const i = +(el.dataset.sol != null ? el.dataset.sol : el.dataset.name); return el.dataset.name != null ? 'The name' : ctx.shown('n') ? 'The ' + US(mesh(ctx.s.sols[i].name).key) : 'Shape ' + (i + 1); },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-sol]'); return g ? 's' + g.dataset.sol : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^s\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a face, edge or corner is marked (or unmarked), and its shape is picked; a name shows
    // or hides the names
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const nm = el.closest && el.closest('[data-name]');
      if (nm) { const on = ctx.shown('n'); return ctx.act(() => { s.rev.n = !on; if (on) s.all = false; s.act = +nm.dataset.name; }); }
      const g = el.closest && el.closest('[data-sol]'); if (!g) return;
      const i = +g.dataset.sol, so = s.sols[i], e = el.closest('[data-e]'), vx = el.closest('[data-v]'), f = el.closest('[data-f]');
      const kind = vx ? 'v' : e ? 'e' : f ? 'f' : null, id = vx ? +vx.dataset.v : e ? +e.dataset.e : f ? +f.dataset.f : null;
      if (!kind) { s.act = i; ctx.sel = { sol: i }; return ctx.draw(); }
      ctx.act(() => { const a = so[KIND[kind][0]], j = a.indexOf(id); if (j >= 0) a.splice(j, 1); else a.push(id); s.act = i; ctx.sel = { sol: i }; });
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const g = el.closest && el.closest('[data-sol]'); if (!g) return null; const i = +g.dataset.sol, so = ctx.s.sols[i]; return { i, p, yaw: so.yaw, pitch: so.pitch }; },
        move: (ref, p) => { const so = ctx.s.sols[ref.i]; so.yaw = ref.yaw + (p[0] - ref.p[0]) * 0.011; so.pitch = clamp(ref.pitch + (p[1] - ref.p[1]) * 0.011, -1.45, 1.45); ctx.s.act = ref.i; },
      });
    },
    solC(ctx, i, dx = 0) { const L = ctx.s._L || this.cells(ctx.s), c = L.cells[i]; return P2S(ctx, c[0] + c[2] / 2 + dx, c[1] + (c[3] - 46) / 2); },
    help: [
      { demo: 'drag', say: 'Drag a shape to turn it and see every side.', show: ctx => ({ pts: [def.solC(ctx, 0, -60), def.solC(ctx, 0, 60)] }) },
      { demo: 'tap', say: 'Tap a face, edge or corner to mark it with a number. Count them one at a time.', show: ctx => ({ tap: true, pts: [def.solC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap a ? under the picture to check how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k^="f"]')] }) },
      { demo: 'tap', say: 'The gear counts them all (Faces, Edges, Vertices) and opens the shape out: its 2D faces or its net.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Turn the shape before counting: the back faces and edges show dashed and still count.',
      'Count the faces, then open it out (the gear) to see the 2D faces: "What shape is each face?"',
      'Hide the names (the gear) and ask "Which shape has 5 faces and 1 vertex on top?"'],
    coach: [{ at: ctx => { const p = def.solC(ctx, 0); return p && { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 }; }, say: 'Drag the shape to turn it. Tap a face to mark it.', side: 'right' }, HELPBTN],
  };
  if (window.AwsajShapeShow && AwsajShapeShow.hook) AwsajShapeShow.hook(def);      // a set-up with task: the slide's own picture (tk/shapes2d.js)
  if (window.AwsajTap) window.AwsajTap.wrap(def);      // Try it by hand (tk/shapes2d.js)
  TK.define(def);
})();
