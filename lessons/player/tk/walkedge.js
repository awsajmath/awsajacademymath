/* Kit tool: walkedge (Walk the edge; Tim 17-18 Dec picked the mockup /mnt/project-files/tools-missing/2-walk-the-edge-before-after.png).
   Why it was made: 116 lesson set-ups named "perimeter" stayed a grey coming-soon chip: rectangles with a side over 10, L shapes
   and other right-angle shapes (6 or 8 sides), 5-sided shapes, and "find the missing side". (A rectangle with sides up to 10
   still opens the geoboard: player.js SWAP.)
   Set-up as the lessons write it: { k: 'perimeter', sides: [12, 8, 12, 8], units: 'cm' | true, show: 'perimeter' | 'both', unknown: i }.
   The sides go round the shape in order, clockwise from the top left corner. Right-angle shapes are drawn to their real
   proportions (a shape that will not close is drawn as a plain polygon, labelled, not to scale).
   Touch (Try it): tap each side once (or drag along the edge): it turns orange, gets its number and joins the sum on top.
   A rectangle's two far sides show "?" until they are tapped, so the class says the length first.
   Show me: start at the green dot, one side a step with the running total, back at the start = the perimeter in blue,
   then a Why line and a Class echo. A missing side: all the way round, take away the sides we know, share what is left. */
/* Walk the edge: the set-up field job (Tim, 22 Dec), drawn by window.AwsajJobs (tk/position.js).
     rects  { items: [{ l, w, h } | { l, rows: [2, 2, 8] | [[start, length], ...] } | { l, dirs: [['R', 7], ...] }], ask: 'perimeter' | 'area' | 'both', want, unit, words, v }
              the edge is walked side by side; the space is filled row by row
     around { word: 'around' | 'inside' | 'false', dims: [5, 3] }     around is perimeter, inside is area
     sides  { dirs, skip, claim, unit }                               every side added while a dot walks; skip: the side that was missed
     ways   { area | around: 12, list: [[1, 12], [2, 6]], pick }      all the rectangles, one after another
     half   { w, h, ask: 'draw' | 'area' }                            a right triangle is half of a rectangle
     strip  { n, unit }                                               walk along a strip and count
     corners { max, shape: [[x, y]], known: [[x, y]], walk: [[x, y], [x, y, name, words, via]], done }   the edge walked on the axes: each new corner's x and y
     closed { items: [{ s: 'square' | 'triangle' | 'pentagon' | 'L shape', gap: 1 }], word }   walk round each shape: a gap stops the walk
     more   { cells: [[x, y]], add: [[x, y]] }                        a shape with more squares */
(function () {
  'use strict';
  const A = window.AwsajJobs; if (!A) return;
  const { J, K } = A, { txt, lab, line, ring, rad, cap, an, pl, upto, and, eqA, C, INK, BLUE, y, o, g, a } = K, fin = (c, say, ...r) => K.fin(c, K.mark(say), ...r), f1 = v => (+v).toFixed(1), GR = '#7b8896', V = { R: [1, 0], L: [-1, 0], U: [0, -1], D: [0, 1] }, pr = v => v.join(' + ');
  const sq = u => { const m = String(u || 'cm').match(/^(cm|m|ft|in|units?)$/); return m && !/unit/.test(u) ? `square ${u}` : 'squares'; };
  // a shape: its corners in squares, its sides, its rows
  function shape(z) {
    if (z.w) z = { ...z, rows: upto(z.h).map(() => [0, z.w]) }; let P, R = null;
    if (z.rows) { R = z.rows.map(r => Array.isArray(r) ? r : [0, r]); const E = {}; const has = (x, yy) => { const r = R[yy]; return !!r && x >= r[0] && x < r[0] + r[1]; }; R.forEach((r, j) => { for (let x = r[0]; x < r[0] + r[1]; x++) { if (!has(x, j - 1)) E[[x, j]] = (E[[x, j]] || []).concat([[x + 1, j]]); if (!has(x + 1, j)) E[[x + 1, j]] = (E[[x + 1, j]] || []).concat([[x + 1, j + 1]]); if (!has(x, j + 1)) E[[x + 1, j + 1]] = (E[[x + 1, j + 1]] || []).concat([[x, j + 1]]); if (!has(x - 1, j)) E[[x, j + 1]] = (E[[x, j + 1]] || []).concat([[x, j]]); } });
      const s = [R[0][0], 0]; let p = s; const T = []; for (let k = 0; k < 400; k++) { T.push(p); const q = (E[p] || [])[0]; if (!q || (q[0] === s[0] && q[1] === s[1])) break; p = q; } P = T.filter((q, i) => { const u = T[(i + T.length - 1) % T.length], v = T[(i + 1) % T.length]; return (u[0] - q[0]) * (v[1] - q[1]) !== (u[1] - q[1]) * (v[0] - q[0]); }); }
    else { let p = [0, 0]; P = [[0, 0]]; z.dirs.forEach(([d, n]) => { p = [p[0] + V[d][0] * n, p[1] + V[d][1] * n]; P.push(p); }); const e = P.pop(); if (e[0] || e[1]) throw new Error('open shape'); }
    const mx = Math.min(...P.map(p => p[0])), my = Math.min(...P.map(p => p[1])); P = P.map(p => [p[0] - mx, p[1] - my]); if (R) R = R.map(r => [r[0] - mx, r[1]]); const S = P.map((p, i) => { const q = P[(i + 1) % P.length]; return Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]); });
    return { P, S, R, W: Math.max(...P.map(p => p[0])), H: Math.max(...P.map(p => p[1])), per: S.reduce((p, q) => p + q, 0), area: Math.abs(P.reduce((s, p, i) => { const q = P[(i + 1) % P.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2 };
  }
  const body = (id, s, x, yy, u, o2) => ({ i: id, t: 'p', x: 0, y: 0, p: s.P.map(p => [x + p[0] * u, yy + p[1] * u]), c: 'w', ...o2 });
  const gridL = (id, s, x, yy, u) => { let d = ''; if (s.R) s.R.forEach((r, j) => { for (let k = r[0] + 1; k < r[0] + r[1]; k++) d += `M${f1(x + k * u)} ${f1(yy + j * u)}v${f1(u)}`; if (j) { const q = s.R[j - 1], a0 = Math.max(r[0], q[0]), b0 = Math.min(r[0] + r[1], q[0] + q[1]); if (b0 > a0) d += `M${f1(x + a0 * u)} ${f1(yy + j * u)}h${f1((b0 - a0) * u)}`; } }); return d ? [line(id, d, '#9aa3ad', 2.5, { w: 1 })] : []; };
  const side = (id, s, k, x, yy, u, col, o2) => { const p = s.P[k], q = s.P[(k + 1) % s.P.length]; return line(id, `M${f1(x + p[0] * u)} ${f1(yy + p[1] * u)} L${f1(x + q[0] * u)} ${f1(yy + q[1] * u)}`, col, 9, { ms: 520, ...o2 }); };
  const dent = (s, k) => { const n = s.P.length, p = s.P[(k + n - 1) % n], q = s.P[k % n], v = s.P[(k + 1) % n]; return (q[0] - p[0]) * (v[1] - q[1]) - (q[1] - p[1]) * (v[0] - q[0]) < 0; };
  const mark = (id, s, k, x, yy, u, t, fs, col) => { const p = s.P[k], q = s.P[(k + 1) % s.P.length], w = dent(s, k) && !dent(s, k + 1) ? 0.74 : !dent(s, k) && dent(s, k + 1) ? 0.26 : 0.5, m = [p[0] + (q[0] - p[0]) * w, p[1] + (q[1] - p[1]) * w], n = [Math.sign(q[1] - p[1]), -Math.sign(q[0] - p[0])], d = 8 + fs * 0.62 + (n[0] ? String(t).length * fs * 0.16 : 0); return txt(id, x + m[0] * u + n[0] * d, yy + m[1] * u + n[1] * d, t, fs, col || INK); };
  J.rects = c => {
    const L = c.items, n = L.length, ask = c.ask || 'perimeter', u0 = c.unit || 'cm', Z = L.map(shape), per = ask !== 'area', ar = ask !== 'perimeter', two = n > 3, cols = two ? 2 : n, rows = Math.ceil(n / cols), cw = 640 / cols, HH = two ? 432 : n > 1 ? 396 : 360, rh = HH / rows, let_ = L.some(z => z.l), foot = two ? 0 : 54 + (per && ar ? 46 : 0), u = Math.min(...Z.map(s => Math.min((cw - (two ? 76 : n > 2 ? 78 : 104)) / s.W, (rh - foot - (two ? 126 : let_ ? 92 : 62)) / s.H)), 60), X = i => cw * (i % cols) + (cw - Z[i].W * u) / 2, Y = i => two ? rh * Math.floor(i / cols) + 82 + (rh - 126 - Z[i].H * u) / 2 : (let_ ? n === 1 ? 50 : 64 : 34) + (rh - foot - (let_ ? 92 : 58) - Z[i].H * u) / 2, fs = two ? 22 : 25;
    const B = Z.flatMap((s, i) => [body('s' + i, s, X(i), Y(i), u, { w: i ? 1 : undefined }), ...(ar || c.grid ? gridL('gl' + i, s, X(i), Y(i), u) : [])]), lb = let_ ? L.map((z, i) => txt('l' + i, cw * (i % cols) + 24, rh * Math.floor(i / cols) + 26, z.l || '', 32)) : [], skip = (s, k) => !per && s.S[k] * u < 60 && [k, k + 1].some(q => dent(s, q)), sd = Z.flatMap((s, i) => s.S.map((v, k) => mark(`m${i}_${k}`, s, k, X(i), Y(i), u, v, fs))), dim = Z.flatMap((s, i) => s.S.map((v, k) => (k < 2 || L[i].w == null) && !skip(s, k) ? mark(`m${i}_${k}`, s, k, X(i), Y(i), u, v, fs) : null).filter(Boolean)), yb = i => two ? rh * Math.floor(i / cols) + 26 : rh - (per && ar ? 74 : 22), tx = (i, k) => cw * (i % cols) + (two ? 60 + (cw - 66) * (per && ar ? k ? 0.73 : 0.24 : 0.46) : cw / 2), nm = i => let_ ? L[i].l : 'the rectangle';
    const S = [], ps = Z.map((s, i) => lab('p' + i, tx(i, 0), yb(i), `${n > 1 && !(two && !ar) && n !== 3 ? '' : 'around: '}${n > 2 ? s.per : n === 2 && s.S.length > 4 ? `${s.S.length} sides: ${s.per}` : `${pr(s.S)} = ${s.per}`}`, 'o', two ? 23 : n > 2 ? 25 : Math.min(27, (cw - 16) / (((n === 2 && s.S.length > 4 ? 9 : pr(s.S).length) + (n > 1 ? 6.5 : 14)) * 0.56)))), as = !ar ? [] : Z.map((s, i) => lab('a' + i, tx(i, 1), yb(i) + (per && !two ? 49 : 0), n > 2 ? `${s.area} squares` : L[i].w ? `${s.H} rows of ${s.W} = ${s.area}` : `${pr(s.R.map(r => r[1]))} = ${s.area}`, 'g', two ? 22 : 25)), walk = Z.flatMap((s, i) => s.S.map((v, k) => side(`e${i}_${k}`, s, k, X(i), Y(i), u, C.o[1]))), fil = Z.flatMap((s, i) => s.R ? s.R.map((r, j) => ({ i: `f${i}_${j}`, t: 'p', x: X(i) + (r[0] + r[1] / 2) * u, y: Y(i) + (j + 0.5) * u, p: [[-r[1] * u / 2, -u / 2], [r[1] * u / 2, -u / 2], [r[1] * u / 2, u / 2], [-r[1] * u / 2, u / 2]], c: 'g', sw: 1.5 })) : []);
    const Gd = Z.flatMap((s, i) => gridL('gl' + i, s, X(i), Y(i), u)); let cur = [...B, ...dim, ...lb]; S.push({ say: c.say1 || (n > 1 ? `Look at the ${n} shapes.${per && ar ? ' We find around and inside.' : per ? ' We find how far it is around each one.' : ' We find how many squares are inside.'}` : per ? 'Perimeter is the distance around the edge.' : 'Area is the squares inside.'), D: { el: cur } });
    if (per) { cur = [...B, ...walk, ...sd, ...lb]; S.push({ say: `Walk the edge${n > 1 ? ' of each shape' : ''}. ${o('Say every side')}.`, D: { el: cur } }); cur = [...cur, ...ps]; S.push({ say: c.add || `Add ${o('all the sides')}${n > 1 ? ' of each shape' : ''}.${n === 2 ? Z.map((s, i) => s.S.length > 4 ? ` ${nm(i)}: ${pr(s.S)} = ${s.per}.` : '').join('') : ''}`, D: { el: cur } }); }
    if (ar) { cur = [...B.filter(e => e.t === 'p'), ...fil, ...Gd, ...(per ? walk : []), ...(per ? sd : dim), ...lb, ...(per ? ps : [])]; S.push({ say: `Fill the inside ${o('row by row')}. Count the squares.`, D: { el: cur } }); cur = [...cur, ...as]; S.push({ say: c.addA || (n > 1 ? 'Add the rows of each shape.' : L[0].w ? `${pl(Z[0].H, 'row')} of ${Z[0].W}: ${o(Z[0].area)} squares.` : `Add the rows: ${o(pr(Z[0].R.map(r => r[1])))}.`), D: { el: cur } }); }
    const val = i => per ? Z[i].per : Z[i].area; let v = c.v, say = c.words, hit = [];
    if (c.want != null) { const w = c.want; hit = L.map((z, i) => i).filter(i => typeof w === 'object' ? Z[i].per === w.per && Z[i].area === w.area : w === 'more' ? val(i) === Math.max(...Z.map((s, k) => val(k))) : val(i) === w); if (!hit.length) return null; v = v || and(hit.map(nm)); say = say || (w === 'more' ? `${Math.max(...hit.map(val))} is more than ${Math.min(...Z.map((s, k) => val(k)))}. ${a(nm(hit[0]))} has the ${per ? 'longer way around' : 'bigger area'}.` : `Circle ${a(v)}. ${hit.length > 1 ? 'They have' : 'It has'} ${typeof w === 'object' ? `area ${w.area} and perimeter ${w.per}` : per ? `a perimeter of ${w} ${u0}` : `an area of ${w} ${sq(u0)}`}.`); }
    if (!say) { say = n === 1 ? `${per ? 'The perimeter' : 'The area'} is ${a(`${val(0)} ${per ? u0 : sq(u0)}`)}.` : L.map((z, i) => `${nm(i)}: ${a(`${val(i)} ${per ? u0 : sq(u0)}`)}`).join('. ') + '.'; v = v || Z.map((s, i) => val(i)).join(', '); } v = v || Z.map((s, i) => val(i)).join(', ');
    S.push({ say: fin(c, say, per && ar ? 'Perimeter is around. Area is inside.' : per ? 'Perimeter is the distance all the way around.' : 'Area is the number of squares inside.', per && ar ? 'Around is <b>perimeter</b>. Inside is <b>area</b>.' : per ? 'Add <b>all</b> the sides.' : 'Count the rows. Add the rows.'), D: { el: [...cur, ...(hit.length ? hit.map(i => ring('g' + i, cw * (i % cols) + cw / 2, rh * Math.floor(i / cols) + rh / 2, cw - 8, rh - 8)) : (per ? ps : as).map((e, i) => ring('g' + i, e.x, e.y, K.lw(e.tx, e.fs) + 16, e.fs * 1.5 + 14)))] } });
    S.forEach(q => { q.D.H = HH; });
    return { kind: per && ar ? 'around and inside' : per ? 'walk each edge' : 'fill the rows', eq: eqA(c.lb || (c.want != null ? 'Circle' : per ? 'Perimeter:' : 'Area:'), v), steps: S };
  };
  J.around = c => {
    const [w, h] = c.dims || [6, 4], s = shape({ w, h }), u = Math.min(420 / w, 220 / h), X = 320 - w * u / 2, Y = 156 - h * u / 2, B = body('s', s, X, Y, u), G = gridL('gl', s, X, Y, u), E = s.S.map((v, k) => side('e' + k, s, k, X, Y, u, C.o[1])), M = s.S.map((v, k) => mark('m' + k, s, k, X, Y, u, v, 28)), F = upto(h).map((_, j) => ({ i: 'f' + j, t: 'p', x: X + w * u / 2, y: Y + (j + 0.5) * u, p: [[-w * u / 2, -u / 2], [w * u / 2, -u / 2], [w * u / 2, u / 2], [-w * u / 2, u / 2]], c: 'g', sw: 1.5 })), t1 = lab('t1', 170, 352, 'around: perimeter', 'o', 26), t2 = lab('t2', 485, 352, 'inside: area', 'g', 26);
    return { kind: 'around or inside', eq: eqA(c.lb || 'Perimeter is', c.v || 'the distance around'), steps: [{ say: c.say1 || 'A shape has an edge and an inside.', D: { el: [B, ...G] } }, { say: `Walk along the edge, ${o('all the way around')}. This is the perimeter.`, D: { el: [B, ...G, ...E, ...M, t1] } }, { say: `Now fill ${g('the space inside')}. This is the area.`, D: { el: [B, ...F, ...G, ...E, ...M, t1, t2] } }, { say: fin(c, c.words || `Perimeter is ${a('the distance around')}.`, 'Perimeter is around the edge. Area is the space inside.', 'Around: <b>perimeter</b>. Inside: area.'), D: { el: [B, ...G, ...E, ...M, { ...t1, x: 320, c: 'a' }] } }].map(q => ({ ...q, D: { ...q.D, H: 384 } })) };
  };
  J.sides = c => {
    const s = shape(c), un = c.unit || 'cm', u = Math.min(460 / s.W, 250 / s.H), X = 320 - s.W * u / 2, Y = 164 - s.H * u / 2, B = body('s', s, X, Y, u), M = s.S.map((v, k) => mark('m' + k, s, k, X, Y, u, v, 26)), n = s.S.length, sk = c.skip, E = s.S.map((v, k) => side('e' + k, s, k, X, Y, u, C.o[1])), dot = (k, via) => ({ i: 'dt', t: 'c', x: X + s.P[k % n][0] * u, y: Y + s.P[k % n][1] * u, R: 13, c: 'b', w: 1, ...(via ? { via, ms: 420 } : {}) }), S = [], h = Math.ceil((n - 1) / 2), pt = k => [X + s.P[k % n][0] * u, Y + s.P[k % n][1] * u, 0], su = (i, j) => s.S.slice(i, j).reduce((p, q) => p + q, 0), eq = (t, c2) => lab('q', 320, 366, t, c2 || 'w', Math.min(32, 560 / (t.length * 0.6)));
    if (sk == null) { S.push({ say: `Start at 1 corner. Walk the edge and add each side.`, D: { el: [B, ...M, dot(0)] } }, { say: `Walk ${pl(h, 'side')}: ${o(`${pr(s.S.slice(0, h))} = ${su(0, h)}`)}.`, D: { el: [B, ...E.slice(0, h), ...M, dot(h, upto(h - 1).map(pt)), eq(`${pr(s.S.slice(0, h))} = ${su(0, h)}`)] } }, { say: `Walk on to the start. Add the other ${n - h} sides.`, D: { el: [B, ...E, ...M, dot(n, upto(n - h - 1).map(k => pt(h + k))), eq(`${su(0, h)} + ${pr(s.S.slice(h))} = ${s.per}`)] } }); }
    else { const oth = s.S.map((v, k) => k).filter(k => k !== sk), v = s.S[sk]; S.push({ say: c.say1 || `Add ${pl(n - 1, 'side')}: ${y(s.per - v)}. Is that all the way around?`, D: { el: [B, ...M] } }, { say: `Walk the ${n - 1} sides. ${o('There is a gap')}: 1 side is missing.`, D: { el: [B, ...oth.map(k => E[k]), ...M, eq(`${pr(oth.map(k => s.S[k]))} = ${s.per - v}`)] } }, { say: `Walk the missing side too: ${g(`${v} ${un}`)}.`, D: { el: [B, ...oth.map(k => E[k]), { ...E[sk], s: C.g[1], sw: 13 }, ...M, eq(`${s.per - v} + ${v} = ${s.per}`)] } }); }
    S.push({ say: fin(c, c.words || `The perimeter is ${a(`${s.per} ${un}`)}.`, 'Perimeter is all the sides, back to the start.', `All <b>${n}</b> sides: <b>${s.per}</b>.`), D: { el: [B, ...E, ...M, eq(sk == null ? `${su(0, h)} + ${su(h, n)} = ${s.per} ${un}` : `${s.per - s.S[sk]} + ${s.S[sk]} = ${s.per} ${un}`, 'a')] } });
    S.forEach(q => { q.D.H = 396; });
    return { kind: sk == null ? 'walk every side' : 'find the missing side', eq: eqA(c.lb || 'Perimeter:', c.v || `${s.per} ${un}`), steps: S };
  };
  J.ways = c => {
    const L = c.list, n = L.length, N = c.area || c.around, ar = !!c.area, un = c.unit || 'cm', w0 = Math.max(...L.map(q => q[1])), sumH = L.reduce((p, q) => p + q[0], 0), two = sumH > 11, S = [], P = []; let u;
    if (!two) { const gp = 36; u = Math.min(370 / w0, (392 - gp * n) / sumH); let yy = (400 - sumH * u - gp * (n - 1)) / 2 + 14; L.forEach(q => { P.push([56, yy]); yy += q[0] * u + gp; }); } else { const cl = Math.min(n, 3), rw = Math.ceil(n / cl), cw = 640 / cl; u = Math.min((cw - 54) / w0, (360 / rw - 84) / Math.max(...L.map(q => q[0]))); L.forEach((q, i) => P.push([cw * (i % cl) + (cw - q[1] * u) / 2 + 8, 360 / rw * Math.floor(i / cl) + (360 / rw - 50 - q[0] * u) / 2 + 12])); }
    const Z = L.map(q => shape({ w: q[1], h: q[0] })), R = i => { const q = L[i], [x, yy] = P[i], s = Z[i]; return [body('s' + i, s, x, yy, u, { c: ar ? 'g' : 'w' }), ...gridL('gl' + i, s, x, yy, u), ...(ar ? [] : s.S.map((v, k) => side(`e${i}_${k}`, s, k, x, yy, u, C.o[1], { sw: 7, w: k ? 1 : undefined }))), txt('h' + i, x - 18, yy + q[0] * u / 2, q[0], 24), txt('w' + i, x + q[1] * u / 2, yy - 15, q[1], 24)]; }, tg = (i, k, col) => { const q = L[i], [x, yy] = P[i], t = ar ? (k ? `${q[0]} × ${q[1]} = ${N}` : `${q[0]} × ${q[1]}`) : k ? `inside: ${q[0] * q[1]}` : `${q[0]} + ${q[1]} = ${N / 2}`; return two ? lab('t' + i, x + q[1] * u / 2, yy + q[0] * u + 24, t, col || 'w', 23) : lab('t' + i, 540, yy + q[0] * u / 2, t, col || 'w', 26); };
    let cur = []; if (ar ? L.some(q => q[0] * q[1] !== N) : L.some(q => 2 * (q[0] + q[1]) !== N)) return null;
    if (!ar) S.push({ say: c.say1 || `Around is ${y(`${N} ${un}`)}. So 1 length + 1 width = half: ${o(N / 2)}.`, D: { el: cur = [...R(0), tg(0)] } });
    const from = ar ? 0 : 1, mx = 6 - (ar ? 1 : 2), grp = Math.ceil((n - from) / (mx - (c.pick ? 1 : 0))); for (let i = from; i < n; i += grp) { const G = L.slice(i, i + grp); G.forEach((q, j) => { cur = [...cur, ...R(i + j), tg(i + j, ar)]; }); S.push({ say: ar ? `${i ? 'Next:' : 'Start with'} ${G.map(q => o(`${pl(q[0], 'row')} of ${q[1]}`)).join(' and ')}. ${i ? 'The same number of squares.' : `That is ${N} squares.`}` : `Make it ${G.map(q => o(`${q[0]} by ${q[1]}`)).join(', then ')}. Still ${N} around.`, D: { el: cur } }); }
    if (c.pick) { const f = ar ? q => 2 * (q[0] + q[1]) : q => q[0] * q[1], V2 = L.map(f), b = ar ? Math.min(...V2) : Math.max(...V2), k = V2.indexOf(b), rt = L.map((q, i) => ({ ...tg(i, 1), tx: ar ? `around: ${V2[i]}` : `inside: ${V2[i]}` })); S.push({ say: ar ? `The area is always ${N}. Now find ${o('around')} for each one.` : `Around is always ${N}. Now count ${o('inside')}.`, D: { el: cur = [...cur.filter(e => !/^t\d/.test(e.i)), ...rt.map(e => ({ ...e, i: 'v' + e.i }))] } }); S.push({ say: fin(c, c.words || (ar ? `The shortest fence is ${a(`${b} ${un}`)}: ${a(`${L[k][0]} by ${L[k][1]}`)}.` : `The greatest area is ${a(`${L[k][0]} by ${L[k][1]}`)}: ${b} ${sq(un)}.`), ar ? 'The closer to a square, the shorter the fence for the same space.' : 'The closer to a square, the more space for the same fence.', ar ? 'Same area. <b>Different</b> fences.' : 'Same fence. <b>Different</b> areas.'), D: { el: [...cur, two ? ring('g', P[k][0] + L[k][1] * u / 2 - 6, P[k][1] + L[k][0] * u / 2 + 8, Math.max(L[k][1] * u + 66, 150), L[k][0] * u + 92) : ring('g', P[k][0] + L[k][1] * u / 2 - 13, P[k][1] + L[k][0] * u / 2 - 11, L[k][1] * u + 44, L[k][0] * u + 38)] } }); S.forEach(q => { q.D.H = two ? 360 : 400; }); return { kind: 'compare the ways', eq: eqA('Best:', `${L[k][0]} by ${L[k][1]}`), steps: S }; }
    S.push({ say: fin(c, c.words || (ar ? `Rectangles with area ${N}: ${a(L.map(q => `${q[0]} × ${q[1]}`).join(', '))}.` : `Two ways: ${a(L.slice(0, 2).map(q => `${q[1]} by ${q[0]}`).join(' and '))}.`), ar ? 'Rows × squares in a row is the area.' : 'Length + width is half of the way around.', ar ? 'Different shape. <b>Same</b> area.' : 'Different shape. <b>Same</b> perimeter.'), D: { el: [...cur.filter(e => !/^t\d/.test(e.i)), ...L.map((q, i) => ({ ...tg(i, ar, 'a'), i: 'z' + i }))] } });
    S.forEach(q => { q.D.H = two ? 360 : 400; });
    return { kind: 'all the ways', eq: eqA(c.lb || (ar ? `Area ${N}:` : `Around ${N}:`), c.v || L.map(q => ar ? `${q[0]} × ${q[1]}` : `${q[1]} by ${q[0]}`).join(', ')), steps: S };
  };
  J.half = c => {
    const { w, h } = c, W = w + 2, H = h + 2, u = Math.min(600 / W, 340 / H), x0 = 320 - W * u / 2, y0 = 180 - H * u / 2, X = x0 + u, Y = y0 + u, s = shape({ w: W, h: H }), G = [body('bg', s, x0, y0, u, { sw: 3, s: '#9aa3ad' }), ...gridL('gl', s, x0, y0, u)], v = [X, Y + h * u], L1 = line('b', `M${f1(v[0])} ${f1(v[1])} h${f1(w * u)}`, C.o[1], 9), L2 = line('u', `M${f1(v[0])} ${f1(v[1])} v${f1(-h * u)}`, C.g[1], 9), L3 = line('d', `M${f1(X + w * u)} ${f1(v[1])} L${f1(X)} ${f1(Y)}`, BLUE, 9), c1 = line('c', `M${f1(v[0])} ${f1(v[1] - u * 0.45)} h${f1(u * 0.45)} v${f1(u * 0.45)}`, INK, 5), t1 = txt('t1', X + w * u / 2, v[1] + u * 0.5, w, 30, C.o[1]), t2 = txt('t2', X - u * 0.5, Y + h * u / 2, h, 30, C.g[1]), T = { i: 'T', t: 'p', x: 0, y: 0, p: [v, [X, Y], [X + w * u, v[1]]], c: '#a9cdf5', s: BLUE }, dv = { i: 'dv', t: 'c', x: v[0], y: v[1], R: 11, c: 'r' };
    if (c.ask === 'area') { const T2 = { i: 'T2', t: 'p', x: X + w * u / 2, y: Y + h * u / 2, r: 0, p: [[-w * u / 2, h * u / 2], [-w * u / 2, -h * u / 2], [w * u / 2, h * u / 2]], c: '#ffc98a', o: 0.85 }; return { kind: 'half of a rectangle', eq: eqA('Area of the triangle:', `${w * h / 2} square cm`), steps: [{ say: `Double the area: 2 × ${w * h / 2} = ${y(w * h)}. Draw a rectangle of ${w * h} squares.`, D: { el: [...G, { i: 'R', t: 'p', x: X + w * u / 2, y: Y + h * u / 2, p: [[-w * u / 2, -h * u / 2], [w * u / 2, -h * u / 2], [w * u / 2, h * u / 2], [-w * u / 2, h * u / 2]], c: 'y', o: 0.8 }, t1, t2] } }, { say: `Cut it from corner to corner. ${o('2 equal triangles')}.`, D: { el: [...G, { i: 'R', t: 'p', x: X + w * u / 2, y: Y + h * u / 2, p: [[-w * u / 2, -h * u / 2], [w * u / 2, -h * u / 2], [w * u / 2, h * u / 2], [-w * u / 2, h * u / 2]], c: 'y', o: 0.8 }, T, T2, L3, t1, t2] } }, { say: 'Turn one onto the other. They match.', D: { el: [...G, { i: 'R', t: 'p', x: X + w * u / 2, y: Y + h * u / 2, p: [[-w * u / 2, -h * u / 2], [w * u / 2, -h * u / 2], [w * u / 2, h * u / 2], [-w * u / 2, h * u / 2]], c: 'y', o: 0.8 }, T, { ...T2, r: 180 }, L3, t1, t2] } }, { say: fin(c, `Half of ${w * h} is ${a(w * h / 2)}. This triangle has an area of ${a(`${w * h / 2} square cm`)}.`, 'A right triangle is half of a rectangle.', `Half of <b>${w * h}</b> is <b>${w * h / 2}</b>.`), D: { el: [...G, T, L3, c1, t1, t2] } }] }; }
    return { kind: 'draw a right triangle', eq: eqA('Short sides:', `${w} and ${h} squares`), steps: [{ say: `Start at 1 corner of a square. Go across ${o(w)} squares.`, D: { el: [...G, L1, dv, t1] } }, { say: `Go back to the start. Go up ${g(h)} squares.`, D: { el: [...G, L1, L2, dv, t1, t2] } }, { say: 'The 2 short sides make a square corner: a right angle.', D: { el: [...G, L1, L2, c1, dv, t1, t2] } }, { say: 'Join the 2 ends.', D: { el: [...G, L1, L2, L3, c1, dv, t1, t2] } }, { say: fin(c, `This is ${a('a right triangle')}. Its short sides are ${a(w)} and ${a(h)} squares.`, 'A right triangle has 1 square corner.', 'Across. Up. Join the ends.'), D: { el: [...G, T, L1, L2, L3, c1, t1, t2] } }] };
  };
  J.strip = c => { if (c.ab) { const n = c.n, u = Math.min(100, 540 / n), X = 320 - n * u / 2, Y = 190 - u / 2, [A, B2] = c.ab, B = [body('s', shape({ w: n, h: 1 }), X, Y, u), ...gridL('gl', shape({ w: n, h: 1 }), X, Y, u), lab('la', X, Y - 34, A, 'y', 30), lab('lb', X + n * u, Y - 34, B2, 'y', 30)], sg = upto(n).map((_, i) => line('e' + i, `M${f1(X + i * u)} ${f1(Y + u)}h${f1(u)}`, i % 2 ? C.g[1] : C.o[1], 11)), nn = upto(n).map((v, i) => txt('n' + i, X + (i + 0.5) * u, Y + u + 34, v, 34)), dt = (k, via) => ({ i: 'dt', t: 'c', x: X + k * u, y: Y + u, R: 13, c: 'b', w: 1, ...(via ? { via: upto(k - 1).map(j => [X + j * u, Y + u, 0]), ms: 500 } : {}) }), nm = q => /^[A-Z0-9]+$/.test(q) ? q : `the ${q}`; return { kind: 'walk and count', eq: eqA(c.lb || `From ${nm(A)} to ${nm(B2)}:`, c.v || `${n} squares`), steps: [{ say: `Start at ${y(nm(A))}. We walk to ${y(nm(B2))}.`, D: { el: [...B, dt(0)] } }, { say: `Take 1 step for each square. Count: ${o(upto(n).join(', '))}.`, D: { el: [...B, ...sg, dt(n, 1), ...nn] } }, { say: fin(c, K.mark(c.words || '') || `From ${nm(A)} to ${nm(B2)} is ${a(n + ' squares')}.`, 'Count the steps, not the lines.', c.echo || `<b>${n}</b> steps: <b>${n}</b> squares.`), D: { el: [...B, ...sg, ...nn, dt(n), ring('g', X + (n - 0.5) * u, Y + u + 34, 50, 46)] } }] }; }
    const n = c.n, un = c.unit || 'cm', u = 540 / n, X = 50, Y = 180 - u / 2, s = shape({ w: n, h: 1 }), B = [body('s', s, X, Y, u), ...gridL('gl', s, X, Y, u)], sg = k => upto(k).map((_, i) => line('e' + i, `M${f1(X + i * u)} ${f1(Y + u)}h${f1(u)}`, C.o[1], 11)), nn = k => upto(k).map((v, i) => txt('n' + i, X + (i + 0.5) * u, Y + u + 34, v, 34)), dt = (k, via) => ({ i: 'dt', t: 'c', x: X + k * u, y: Y + u, R: 13, c: 'b', w: 1, ...(via ? { via: upto(k - 1).map(j => [X + j * u, Y + u, 0]), ms: 500 } : {}) }); return { kind: 'walk along the strip', eq: eqA('Length:', `${n} ${un}`), steps: [{ say: `Each square is ${y(`1 ${un}`)} long. Start at the left end.`, D: { el: [...B, dt(0)] } }, { say: `Walk along the bottom. Count each square: ${o(upto(n).join(', '))}.`, D: { el: [...B, ...sg(n), dt(n, 1), ...nn(n)] } }, { say: fin(c, K.mark(c.words || '') || `The strip is ${a(`${n} ${un}`)} long.`, `1 square is 1 ${un}, so ${n} squares are ${n} ${un}.`, `<b>${n}</b> squares: <b>${n}</b> ${un}.`), D: { el: [...B, ...sg(n), ...nn(n), lab('t', X + n * u / 2, Y - 40, `${n} ${un}`, 'a', 34)] } }] }; };
  J.more = c => { const R = c.rows.map(r => Array.isArray(r) ? r : [0, r]), s = shape({ rows: R }), ad = c.add, W = Math.max(s.W, ...ad.map(q => q[0] + 1)), H = Math.max(s.H, ...ad.map(q => q[1] + 1)), u = Math.min(560 / W, 250 / H, 62), X = 320 - W * u / 2, Y = 150 - H * u / 2, cl = (i, x, yy, col, o2) => ({ i, t: 'p', x: X + (x + 0.5) * u, y: Y + (yy + 0.5) * u, p: [[-u / 2, -u / 2], [u / 2, -u / 2], [u / 2, u / 2], [-u / 2, u / 2]], c: col, sw: 3, ...o2 }), A1 = R.flatMap((r, j) => upto(r[1]).map((_, k) => cl(`c${j}_${k}`, r[0] + k, j, 'g', { w: 1 }))), n = A1.length, t = (v, k) => lab('t', 320, 326, v, k || 'w', 30), N = n + ad.length; return { kind: 'make it bigger', eq: eqA('My shape:', `${N} squares`), steps: [{ say: `Copy shape A. Count its rows: ${y(`${pr(R.map(r => r[1]))} = ${n}`)}.`, D: { el: [...A1, t(`A = ${n} squares`)] } }, { say: `${ad.length} greater means ${ad.length} more. ${n} + ${ad.length} = ${o(N)}.`, D: { el: [...A1, t(`${n} + ${ad.length} = ${N}`), ...ad.map((q, i) => ({ ...cl('a' + i, 0, 0, 'o'), x: 590, y: 60 + i * (u + 8) }))] } }, { say: `Add ${o(pl(ad.length, 'square'))}. Join them side to side.`, D: { el: [...A1, t(`${n} + ${ad.length} = ${N}`), ...ad.map((q, i) => cl('a' + i, q[0], q[1], 'o'))] } }, { say: fin(c, `My shape has ${a(`${N} square units`)}. This is one way.`, 'Area is the number of squares.', `<b>${n}</b> and <b>${ad.length}</b> more is <b>${N}</b>.`), D: { el: [...A1.map(e => ({ ...e })), ...ad.map((q, i) => ({ ...cl('a' + i, q[0], q[1], 'o') })), t(`${N} squares`, 'a')] } }] }; };
  /* closed or open: walk round each shape; at a gap the walk stops */
  J.closed = c => {
    const NG = { square: [[-1, -1], [1, -1], [1, 1], [-1, 1]], triangle: [[0, -1], [1, 1], [-1, 1]], pentagon: [[0, -1], [1, -0.28], [0.62, 0.9], [-0.62, 0.9], [-1, -0.28]], 'L shape': [[-1, -1], [0, -1], [0, 0], [1, 0], [1, 1], [-1, 1]] }, L = c.items, n = L.length, cw = 640 / n, R = Math.min(cw * 0.37, 118), Y = 150, X = i => cw * (i + 0.5), LT = i => L[i].l || 'ABCD'[i]; if (n < 2 || n > 4 || !L.every(q => NG[q.s])) return null;
    const Q = L.map((q, i) => { const P = NG[q.s].map(p => [X(i) + p[0] * R, Y + p[1] * R]), e = P[P.length - 1], s = P[0], at = k => [e[0] + (s[0] - e[0]) * k, e[1] + (s[1] - e[1]) * k]; return q.gap ? { gap: at(0.52), pt: [at(0.66), ...P, at(0.38)] } : { pt: [...P, s] }; }), D0 = p => 'M' + p.map(q => `${f1(q[0])} ${f1(q[1])}`).join('L');
    const ok = L.map((q, i) => i).filter(i => !L[i].gap), no = L.map((q, i) => i).filter(i => L[i].gap), nmL = z => and(z.map(LT)), base = [...Q.map((q, i) => line('s' + i, D0(q.pt), INK, 7, { w: 1 })), ...L.map((q, i) => txt('l' + i, X(i), Y + R + 46, LT(i), 40, INK))], S = [], w = c.word || 'has a perimeter';
    if (!ok.length || !no.length) return null;
    const st = i => ({ i: 'd' + i, t: 'c', x: Q[i].pt[0][0], y: Q[i].pt[0][1], R: 11, c: 'g', sw: 4 }), wk = i => line('w' + i, D0(Q[i].pt), C.o[1], 11, { ms: 1500 }), gp = i => ({ i: 'g' + i, t: 'c', x: Q[i].gap[0], y: Q[i].gap[1], R: Math.max(20, R * 0.3), nf: 1, s: C.g[1], sw: 5 });
    S.push({ say: `Start at a dot. Walk the edge of each shape. Can you get ${y('back to the start')}?`, D: { el: [...base, ...L.map((_, i) => st(i))] } });
    let cur = [...base]; S.push({ say: `Walk ${nmL(no)}. ${o('Stop!')} There is ${g('a gap')}. ${no.length > 1 ? 'These shapes are' : 'This shape is'} open.`, D: { el: cur = [...cur, ...no.map(wk), ...no.map(gp), ...L.map((_, i) => st(i))] } });
    S.push({ say: `Walk ${nmL(ok)}. We go ${o('all the way around')}, back to the start. No gap.`, D: { el: cur = [...cur.filter(e => !/^d/.test(e.i)), ...ok.map(wk), ...L.map((_, i) => st(i))] } });
    S.push({ say: fin(c, `${nmL(ok)} ${ok.length > 1 ? 'are' : 'is'} closed. ${ok.length > 1 && /^has/.test(w) ? 'They have a perimeter. ' : /^has/.test(w) ? 'It has a perimeter. ' : ''}Circle ${a(nmL(ok))}.`, 'A closed shape has no gap.', `Back to the start: <b>closed</b>.`), D: { el: [...cur, ...ok.map(i => ring('r' + i, X(i), Y, 2 * R + 30, 2 * R + 34))] } });
    S.forEach(q => { q.D.H = Y + R + 84; }); return { kind: 'closed or open', eq: eqA(c.lb || 'Circle', c.v || nmL(ok)), steps: S };
  };
  /* the edge of a shape on the axes, corner to corner: a side across keeps y, a side up or down keeps x */
  J.corners = c => {
    const M = c.max, st = c.step || (M > 10 ? 2 : 1), u = 330 / M, x0 = 52, y0 = 352, X = v => x0 + v * u, Y = v => y0 - v * u, PT = q => `(${q[0]}, ${q[1]})`, N = c.known || [], Wk = c.walk, S = [], ax = [line('gl', upto(M / st).map(i => `M${f1(X(i * st))} ${y0} V${f1(Y(M))} M${x0} ${f1(Y(i * st))} H${f1(X(M))}`).join(' '), '#d4dae0', 2.5), line('ax', `M${x0} ${f1(Y(M))} V${y0} H${f1(X(M))}`, INK, 5), ...upto(M / st).flatMap(i => [txt('nx' + i, X(i * st), y0 + 20, i * st, 18), txt('ny' + i, x0 - 20, Y(i * st), i * st, 18)]), txt('n0', x0 - 14, y0 + 18, 0, 18), txt('xl', X(M) + 20, y0 + 2, 'x', 24), txt('yl', x0, Y(M) - 18, 'y', 24)];
    const P = c.shape, poly = (i, p, o2) => ({ i, t: 'p', x: 0, y: 0, p: p.map(q => [X(q[0]), Y(q[1])]), c: '#eef4fc', s: '#8fa3b8', sw: 4, ...o2 }), dt = (i, q, k, o2) => ({ i, t: 'c', x: X(q[0]), y: Y(q[1]), R: 9, c: k, sw: 4, ...o2 }), cx = P.reduce((p, q) => p + q[0], 0) / P.length, cy = P.reduce((p, q) => p + q[1], 0) / P.length, al = (i, q, t, k) => { const w = K.lw(t, 21), dx = q[0] < cx ? -1 : 1, dy = q[1] < cy && Y(q[1]) + 40 < y0 ? 1 : -1; return lab(i, Math.max(x0 + w / 2 + 5, Math.min(X(M) + 30 - 0, X(q[0]) + dx * Math.min(26, w / 2))), Y(q[1]) + dy * 26, t, k, 21); };
    const kn = N.flatMap((q, i) => [dt('k' + i, q, 'y'), al('kl' + i, q, PT(q), 'y')]), un = Wk.slice(1).filter(q => q[2] && !q[5]).map((q, i) => dt('u' + q[2], q, 'w', { dash: 1, w: i ? 1 : undefined })), px = 505, seg = [], got = [], walker = (q, via) => ({ i: 'wk', t: 'c', x: X(q[0]), y: Y(q[1]), R: 13, c: 'b', w: 1, ...(via ? { via: via.map(z => [X(z[0]), Y(z[1]), 0]), ms: 600 } : {}) }), col = i => i % 2 ? C.g[1] : C.o[1], fc = i => i % 2 ? g : o, side = i => { const q = Wk[i]; return lab('p' + i, px, 60 + got.length * 52, `${q[2] ? q[2] + ' ' : ''}${PT(q)}`, i % 2 ? 'g' : 'o', 28); };
    const base = [...ax, poly('sh', P), ...kn]; S.push({ say: c.say1 || `Start at the corner ${y(PT(Wk[0]))}. Walk along the edge.`, D: { el: [...base, ...un, walker(Wk[0])] } });
    Wk.slice(1).forEach((q, j) => { const i = j + 1, p = Wk[j], via = q[4], pt = [p, ...(via || []), q], dx = q[0] - p[0], dy = q[1] - p[1], F = fc(i - 1), w = dx > 0 ? 'right' : dx < 0 ? 'left' : dy > 0 ? 'up' : 'down', ref = N.find(z => dx ? z[0] === q[0] && z[1] !== q[1] : z[1] === q[1] && z[0] !== q[0]), stop = ref ? `Stop ${dx ? (ref[1] > q[1] ? 'below' : 'above') : 'level with'} ${y(PT(ref))}.` : `Count ${pl(Math.abs(dx || dy), 'square')}.`; seg.push(line('e' + i, pt.map((z, k) => `${k ? 'L' : 'M'}${f1(X(z[0]))} ${f1(Y(z[1]))}`).join(' '), col(i - 1), 8, { ms: 800 })); if (q[2] !== undefined) got.push(side(i));
      S.push({ say: q[3] || `Walk ${F(w)}. ${stop} ${dx ? `x is ${F(q[0])}. y is still ${q[1]}` : `y is ${F(q[1])}. x is still ${q[0]}`}.`, D: { el: [...base, ...un, ...seg.slice(), ...got.slice(), dt('v' + i, q, i % 2 ? 'o' : 'g'), walker(q, via)] } }); });
    const A2 = Wk.slice(1).filter(q => q[2] !== undefined && !q[5]), an2 = and(A2.map(q => `${q[2] ? q[2] + ' ' : ''}${PT(q)}`)), dn = c.done || P; S.push({ say: fin(c, K.mark(c.words || '') || `${A2.map(q => `${q[2] ? q[2] + ' is ' : ''}${a(PT(q))}`).join(', ')}.`, 'A side across keeps y the same. A side up keeps x the same.', c.echo || `Across: same <b>y</b>. Up: same <b>x</b>.`), D: { el: [...base, poly('dn', dn, { c: '#d6e6fb', s: BLUE, sw: 6, o: 0.75 }), ...A2.map((q, i) => dt('z' + i, q, 'k')), ...A2.map((q, i) => lab('y' + i, px, 60 + i * 52, `${q[2] ? q[2] + ' ' : ''}${PT(q)}`, 'a', 28))] } });
    S.forEach(q => { q.D.H = 384; q.D.at = { u, x0, y0, M }; }); return { kind: 'walk to each corner', eq: eqA(c.lb || (A2.length > 1 ? 'The corners:' : 'The corner:'), c.v || an2), steps: S };
  };
})();
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', OR = '#e07a1f', ORT = '#b85a14', GREEN = '#1e8a4c';
  const W = 720, H = 360, PADX = 90, PADY = 46;
  const B = x => `<b>${esc(x)}</b>`;
  const A = x => `<span class="dm-a">${esc(x)}</span>`;
  const fmt = n => String(Math.round(n * 1000) / 1000);

  /* ---------------- the shape from its sides */
  // right-angle shapes: the sides alternate across and down; find turns (right or left at each corner) that close the
  // shape without crossing itself, going clockwise (4 more right turns than left)
  function rectilinear(S) {
    const n = S.length; if (n < 4 || n % 2 || n > 12) return null;
    const DIRS = [[1, 0], [0, 1], [-1, 0], [0, -1]];       // right, down, left, up (screen: y down)
    for (let mask = 0; mask < 1 << (n - 1); mask++) {
      let d = 0, x = 0, y = 0, rights = 0; const P = [[0, 0]];
      for (let i = 0; i < n; i++) {
        if (i) { const r = !(mask >> (i - 1) & 1); d = (d + (r ? 1 : 3)) % 4; rights += r ? 1 : -1; }
        x += DIRS[d][0] * S[i]; y += DIRS[d][1] * S[i]; P.push([x, y]);
      }
      if (Math.abs(x) > 1e-9 || Math.abs(y) > 1e-9) continue;
      if (rights + 1 !== 4) continue;                         // the closing corner is a right turn too
      P.pop(); if (crosses(P)) continue;
      return P;
    }
    return null;
  }
  function crosses(P) {
    const n = P.length, seg = i => [P[i], P[(i + 1) % n]];
    const hit = (a, b, c, d) => { const o = (p, q, r) => Math.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]));
      return o(a, b, c) !== o(a, b, d) && o(c, d, a) !== o(c, d, b) && o(a, b, c) * o(a, b, d) <= 0 && o(c, d, a) * o(c, d, b) <= 0; };
    for (let i = 0; i < n; i++) for (let j = i + 2; j < n; j++) { if (i === 0 && j === n - 1) continue; const [a, b] = seg(i), [c, d] = seg(j); if (hit(a, b, c, d)) return true; }
    return false;
  }
  // any other shape: a polygon with as many corners as sides, the first side across the top (labelled, not to scale)
  function polygon(n) {
    const P = []; for (let k = 0; k < n; k++) { const a = -Math.PI / 2 - Math.PI / n + k * 2 * Math.PI / n; P.push([Math.cos(a) * 10, Math.sin(a) * 10]); }
    // start at the top left corner, going clockwise
    return P;
  }
  function parse(cfg) {
    let S = (Array.isArray(cfg.sides) ? cfg.sides : []).map(Number).filter(x => x > 0).slice(0, 12);
    if (S.length < 3) S = [12, 8, 12, 8];
    const u = typeof cfg.units === 'string' && cfg.units.trim() ? cfg.units.trim() : cfg.units ? 'units' : '';
    let unk = Number.isInteger(+cfg.unknown) && +cfg.unknown >= 0 && +cfg.unknown < S.length ? +cfg.unknown : -1;
    // a rectangle written long, long, short, short: walk it round (long, short, long, short)
    const ord = S.length === 4 && S[0] === S[1] && S[2] === S[3] && S[0] !== S[2] ? [0, 2, 1, 3] : null;
    if (ord) { S = ord.map(i => S[i]); if (unk >= 0) unk = ord.indexOf(unk); }
    let P = rectilinear(S), kind = 'rl';
    if (!P) { P = polygon(S.length); kind = 'poly'; }
    const rect = S.length === 4 && S[0] === S[2] && S[1] === S[3] && kind === 'rl';
    return { sides: S, u, unk, kind: rect ? 'rect' : kind, pts: P, both: cfg.show === 'both' && rect, walked: [], seen: {}, fin: false, area: false, rev: {} };
  }
  const total = s => s.sides.reduce((a, b) => a + b, 0);
  const U = s => s.u ? ' ' + s.u : '';

  /* ---------------- geometry: the shape scaled into the drawing (across and down scaled apart, kept between 1:2 and 2:1) */
  function geo(s) {
    const xs = s.pts.map(p => p[0]), ys = s.pts.map(p => p[1]), x0 = Math.min(...xs), y0 = Math.min(...ys);
    const wU = Math.max(...xs) - x0 || 1, hU = Math.max(...ys) - y0 || 1, aw = W - 2 * PADX, ah = H - 2 * PADY;
    let sx = aw / wU, sy = ah / hU;
    if (s.kind === 'poly' || s.tru || s.sides && s.sides.length === 4 && s.sides.every(v => +v === +s.sides[0])) { const k = Math.min(sx, sy); sx = sy = k; }
    else { const k = Math.min(sx, sy); sx = Math.min(sx, k * 2); sy = Math.min(sy, k * 2); }
    const ox = (W - wU * sx) / 2, oy = (H - hU * sy) / 2;
    const P = s.pts.map(p => [ox + (p[0] - x0) * sx, oy + (p[1] - y0) * sy]);
    const n = P.length, cx = P.reduce((a, p) => a + p[0], 0) / n, cy = P.reduce((a, p) => a + p[1], 0) / n;
    const E = P.map((a, i) => { const b = P[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1;
      let nx = dy / L, ny = -dx / L; const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      if ((mx + nx - cx) ** 2 + (my + ny - cy) ** 2 < (mx - cx) ** 2 + (my - cy) ** 2) { nx = -nx; ny = -ny; }       // outward
      return { a, b, mx, my, nx, ny, L }; });
    return { P, E, sx, sy, ox, oy, x0, y0 };
  }

  /* ---------------- the problem's own sides: a grid's size is often the paper, not the shape ("12 cm by 5 cm" on 14 by 7) */
  function drawSides(t) {
    t = String(t || '').replace(/\s+/g, ' '); let m;
    if ((m = t.match(/draw a rectangle (\d+) squares long and (\d+) squares wide/i))) return [+m[1], +m[2], +m[1], +m[2]];
    if ((m = t.match(/draw a square with sides of (\d+) squares/i))) return [+m[1], +m[1], +m[1], +m[1]];
    if ((m = t.match(/draw a rectangle\. its area is (\d+) squares\. its perimeter is (\d+) squares/i))) { const A = +m[1], P = +m[2] / 2; for (let a = 1; a * a <= A; a++) if (A % a === 0 && a + A / a === P) return [A / a, a, A / a, a]; }
    return null;
  }
  // "Draw a rectangle 6 squares long and 4 squares wide": the walk is the drawing
  function drawPlan(s, I) {
    const L = drawSides(I.text); if (!L) return null; const [a, b] = L, sq = a === b, ap = I.low.match(/its area is (\d+)/), own = parse({ sides: L, units: '', show: 'both' }), S = [], W2 = (k, x) => X => { X.walked = Array.from({ length: k }, (_, i) => i); X.fin = false; X.lit = null; if (x) x(X); }, mo = k => ({ mo: (q, svg) => { q.draw([svg.querySelector(`[data-wk="${k}"]`)].filter(Boolean), { gap: 700 }); } });
    if (I.exact && !SM2().agrees(I, a)) return null; const g = v => `<span class="dm-g">${v}</span>`;
    if (ap) { const n = +ap[1], F = []; for (let i = 1; i * i <= n; i++) if (n % i === 0) F.push([i, n / i]); S.push({ say: `Area ${B(n)}: ${F.map(f => `${f[0]} × ${f[1]}`).join(', ')}. Half of ${2 * (a + b)} is ${a + b}, and ${b} + ${a} = ${a + b}. So the sides are ${g(a)} and ${g(b)}.`, run: W2(0) }); }
    S.push({ say: `Start at the green dot. Draw ${B(a + ' squares')} along.`, run: W2(1), ...mo(0) }, { say: `Turn a square corner. Draw ${B(b + ' squares')}.`, run: W2(2), ...mo(1) }, { say: `Turn again. Draw ${B(a + ' squares')} back: opposite sides are equal.`, run: W2(3), ...mo(2) });
    S.push({ say: `Draw ${A(b + ' squares')} to close it. ${sq ? `All 4 sides are ${A(a)}: a square.` : `It is a ${A(`${a} by ${b}`)} rectangle.`}` + TK.EQ.end(ap ? `${a} × ${b} = ${a * b}. ${a} + ${b} + ${a} + ${b} = ${2 * (a + b)}.` : 'All 4 corners are right angles.', sq ? `4 sides of ${B(a)}. 4 right angles.` : `${B(a)}, ${B(b)}, ${B(a)}, ${B(b)}.`), run: X => { X.walked = [0, 1, 2, 3]; X.fin = false; }, ...mo(3) });
    const f = S[0].run; S[0].run = X => { Object.assign(X, { sides: own.sides, u: own.u, pts: own.pts, kind: own.kind, unk: -1, tru: true, noT: true }); X.miss = []; f(X); };
    return { eq: d => `<span class="eq-op">${sq ? 'A square with sides of' : 'A rectangle'}</span>${TK.EQ.a(sq ? a : `${a} by ${b}`, d)}`, steps: S, hint: 'Start at the green dot. Tap each side once.', hidden: true };
  }
  const SM2 = () => window.AwsajSM;
  function wordSides(t) {
    t = String(t || '').replace(/\s+/g, ' '); const um = t.match(/\d ?(cm|mm|km|m|inches|feet|yards|miles)\b/), units = um ? um[1] : ''; let m, S = null;
    if ((m = t.match(/(\d+(?:\.\d+)?(?:\s*\+\s*\d+(?:\.\d+)?){2,11})\s*=/))) S = m[1].split('+').map(Number);
    else if (/perimeter/i.test(t) && !/perimeter (?:of a rectangle )?(?:is|of) \d/i.test(t)) {
      if ((m = t.match(/(\d+(?:\.\d+)?) ?(?:cm|mm|km|m) by (\d+(?:\.\d+)?) ?(?:cm|mm|km|m)\b/))) S = [+m[1], +m[2], +m[1], +m[2]];
      else if ((m = t.match(/(\d+) ?(cm|m) ?\1 ?\2 ?(\d+) ?\2 ?\3 ?\2(?! ?\d)/))) S = [+m[1], +m[3], +m[1], +m[3]];
    }
    return S && { sides: S, units };
  }
  // a side of a right-angle shape that the words do not give: the sides across (or down) one way add up to the other way
  function missing(s, P) {
    const t = String(P && P.text || '').replace(/“[^”]*”/g, ' ').replace(/\s+/g, ' '); if (s.kind !== 'rl' || s.unk >= 0 || !/perimeter/i.test(t)) return [];
    // the lengths in the words go round the shape in the same order ("?" for the missing one)
    const g = (t.match(/\d+(?:\.\d+)? ?(?:cm|mm|km|m|inches|feet)(?![a-z])|\?/g) || []).map(x => x === '?' ? '?' : parseFloat(x)), k = s.sides.length - g.filter(x => x !== '?').length; if (k < 1 || k > 2) return [];
    const got = [], pick = (i, j, out) => { if (i === s.sides.length) { if (j === g.length && out.length === k) got.push(out); return; } if (g[j] === s.sides[i]) pick(i + 1, j + 1, out); if (g[j] === '?') pick(i + 1, j + 1, out.concat(i)); else if (out.length < k) pick(i + 1, j, out.concat(i)); };
    pick(0, 0, []); const q = g.includes('?') ? got.filter(o => o.length === k) : got; if (q.length !== 1) return []; const miss = q[0];
    const n = s.sides.length, dir = s.pts.map((p, i) => { const b = s.pts[(i + 1) % n]; return Math.abs(b[0] - p[0]) > 1e-9 ? ['x', Math.sign(b[0] - p[0])] : ['y', Math.sign(b[1] - p[1])]; });
    const out = miss.map(i => { const [ax, sg] = dir[i], L = s.sides.map((_, k) => k).filter(k => k !== i && dir[k][0] === ax), plus = L.filter(k => dir[k][1] !== sg), minus = L.filter(k => dir[k][1] === sg); return L.some(k => miss.includes(k)) || !plus.length ? null : { i, t: `${plus.map(k => fmt(s.sides[k])).join(' + ')}${minus.map(k => ` − ${fmt(s.sides[k])}`).join('')} = ${fmt(s.sides[i])}` }; });
    return out.every(Boolean) ? out : [];
  }

  /* ---------------- Show me */
  // the problem's own unit, when it names just one ("8 m", "Perimeter = ___ m"); the set-up's unit is often another problem's
  const unitOf = t => { const L = [...new Set([...String(t).matchAll(/(?:\d ?|= ?|is (?:_+ ?)?)(cm|mm|km|m|inches|feet|yards|miles)(?![a-z²])/g)].map(x => x[1]))]; return L.length === 1 ? L[0] : null; };
  // "Dana adds: 4 + 2 + 2 + 3 + 5 = 16": the sum leaves out a side, so the set-up's sides stand
  const claim = (t, w, S) => !!w && Array.isArray(S) && w.sides.length < S.length && /true or false|\b(says|adds)\b/i.test(t);
  function plan(s, P) {
    // the words' own sides; a drawing task ("Draw a square ...") or another problem's sides: no plan
    const SM = window.AwsajSM, I = SM && P && P.text ? SM.info(P) : null, w = I ? wordSides(P.text) : null;
    if (SM && P && P.text === '') return null;
    if (I) { const dp = drawPlan(s, I); if (dp) return dp;
      const um = unitOf(P.text), same = !w || claim(P.text, w, s.sides) || (w.sides.length === s.sides.length && w.sides.slice().sort().join() === s.sides.slice().sort().join());
      if (!same) s = parse({ sides: w.sides, units: w.units }); else if (um) s.u = um;
      if (!/perimeter|\d \+ \d+ \+ /.test(I.low) || /^\W*draw\b/.test(I.low)) return null;
      const v = s.unk >= 0 ? s.sides[s.unk] : total(s); if ((I.exact || (I.how.length && !w)) && !(claim(P.text, w, s.sides) && I.how.join(' ').includes(String(v))) && !SM.agrees(I, v)) return null;
    }
    const two = I ? twoPlan(s, I) : null; if (two) return two;
    const own = { sides: s.sides, u: s.u, pts: s.pts, kind: s.kind, unk: s.unk }, mis = I ? missing(s, P) : [], mi = mis.map(x => x.i);
    const p = plan0(s, mis); if (p) { const f = p.steps[0].run; p.steps[0].run = X => { Object.assign(X, own); X.miss = mi; f(X); }; if (mi.length) p.steps.slice(1).forEach(st => { const g = st.run; st.run = X => { X.miss = []; g(X); }; }); }
    return p;
  }
  // a rectangle that asks for the area and the perimeter: inside first, then around ("Its area is 32 square cm. It is 8 cm long": the width first)
  function twoPlan(s, I) {
    if (s.kind !== 'rect' || s.unk >= 0 || !/\barea\b/.test(I.low) || !/perimeter/.test(I.low)) return null;
    const [a, b] = s.sides, u = U(s), sq = s.u ? ` square ${s.u}` : ' squares', T = total(s), given = new RegExp(`area (?:of|is) ${a * b}\\b`).test(I.low) || new RegExp(`\\b${a * b} square`).test(I.low);
    const own = { sides: s.sides, u: s.u, pts: s.pts, kind: s.kind, unk: -1 }, st = o => X => { Object.assign(X, own, { fin: false, area: false, lit: null, walked: [] }, o); X.miss = []; }, mo = { mo: (q, svg) => { q.draw([...svg.querySelectorAll('[data-wk]')].slice(-2), { gap: 700 }); } };
    const S = [given ? { say: `The area is ${B(fmt(a * b) + esc(sq))}. One side is ${B(fmt(a) + u)}. ${fmt(a * b)} ÷ ${fmt(a)} = ${fmt(b)}. The other side is ${A(fmt(b) + u)}.`, run: st({ area: true }) }
      : { say: `Look inside: ${fmt(b)} rows of ${fmt(a)} squares. ${fmt(a)} × ${fmt(b)} = ${fmt(a * b)}. The area is ${A(fmt(a * b) + esc(sq))}.`, run: st({ area: true }) },
    { say: `Now go around. Walk ${B(fmt(a) + u)} and ${B(fmt(b) + u)}. So far ${fmt(a)} + ${fmt(b)} = ${B(fmt(a + b) + u)}.`, run: st({ walked: [0, 1] }), ...mo },
    { say: `Walk on: ${B(fmt(a) + u)} and ${B(fmt(b) + u)}. ${fmt(a + b)} + ${fmt(a + b)} = ${B(fmt(T) + u)}.`, run: st({ walked: [0, 1, 2, 3] }), ...mo },
    { say: `${given ? `The other side is ${A(fmt(b) + u)}` : `The area is ${A(fmt(a * b) + esc(sq))}`}. The perimeter is ${A(fmt(T) + u)}.` + TK.EQ.end('Area is the space inside. Perimeter is the edge, all the way around.', 'Area is inside. Perimeter is around.'), run: st({ walked: [0, 1, 2, 3], fin: true }) }];
    return { eq: d => `<span class="eq-op">${given ? 'Side' : 'Area'} =</span>${TK.EQ.a(given ? fmt(b) : fmt(a * b), d)}<span class="eq-op">Perimeter =</span>${TK.EQ.a(fmt(T), d)}`, steps: S, hint: 'Tap Area to see inside. Tap each side to go around.', hidden: true };
  }
  function plan0(s, mis) {
    const S = s.sides, n = S.length, T = total(s), u = U(s);
    if (s.unk >= 0) {
      const v = S[s.unk], opp = s.kind === 'rect' ? (s.unk + 2) % 4 : -1, known = S.map((x, i) => i).filter(i => i !== s.unk && i !== opp);
      const rest = T - known.reduce((a, i) => a + S[i], 0);
      const steps = [{ say: `All the way around is ${B(fmt(T) + u)}.`, run: X => { X.walked = []; X.lit = 'all'; } },
        { say: `Take away the sides we know: ${fmt(T)} − ${known.map(i => fmt(S[i])).join(' − ')} = ${B(fmt(rest))}.`, run: X => { X.lit = null; X.walked = known.slice(); } }];
      if (opp >= 0) steps.push({ say: `The 2 sides left share ${fmt(rest)}${u}. Each is ${A(fmt(v) + u)}.` + TK.EQ.end(`Opposite sides are equal: ${fmt(rest)} ÷ 2 = ${fmt(v)}.`, `Take away the ${known.length} sides we know. Share the rest.`),
        run: X => { X.walked = S.map((_, i) => i); X.fin = true; X.seen = {}; } });
      else steps.push({ say: `The missing side is ${A(fmt(v) + u)}.` + TK.EQ.end(`The sides add up to ${fmt(T)}, so the missing side is what is left.`, `Take away the sides we know. What is left is the missing side.`),
        run: X => { X.walked = S.map((_, i) => i); X.fin = true; } });
      const eq = opp >= 0 ? d => `<span class="eq-op">Missing side =</span>${TK.EQ.a(fmt(v), d)}<span class="eq-op">${esc(s.u)}</span>`
        : d => `<span class="eq-op">${fmt(T)} − ${known.map(i => fmt(S[i])).join(' − ')} =</span>${TK.EQ.a(fmt(v), d)}<span class="eq-op">${esc(s.u)}</span>`;
      return { eq, steps, hint: 'Tap each side you know. What is left?', hidden: true };
    }
    // 2 to 5 steps: the walk in up to 4 steps (1 side a step for up to 4 sides, else 2 or 3 sides a step), then the answer
    const per = Math.ceil(n / 4), steps = [];
    if (mis.length) steps.push({ say: `First find the missing side${mis.length > 1 ? 's' : ''}: ${mis.map(x => x.t.replace(/= (.*)$/, (_, v) => `= <span class="dm-g">${v}${esc(u)}</span>`)).join(' and ')}.`, run: X => { X.walked = []; X.lit = null; } });
    for (let i = 0; i < n; i += per) {
      const ids = S.map((_, k) => k).slice(i, i + per), upto = i + ids.length, so = S.slice(0, upto).reduce((x, y) => x + y, 0);
      const these = ids.map(k => B(fmt(S[k]) + u)).join(' and ');
      const say = i === 0 ? `Start at the green dot. Walk ${these}.` + (ids.length > 1 ? ` So far ${S.slice(0, upto).map(fmt).join(' + ')} = ${B(fmt(so) + u)}.` : '')
        : `Walk on: ${these}. So far ${S.slice(0, upto).map(fmt).join(' + ')} = ${B(fmt(so) + u)}.`;
      steps.push({ say, run: X => { X.walked = S.slice(0, upto).map((_, k) => k); X.fin = false; }, mo: (q, svg) => { q.draw(ids.map(k => svg.querySelector(`[data-wk="${k}"]`)).filter(Boolean), { gap: 700 }); } });
    }
    const why = s.kind === 'rect' ? `Opposite sides are equal: 2 × ${fmt(S[0])} + 2 × ${fmt(S[1])} = ${fmt(T)}.` : 'We add every side once, all the way around.';
    steps.push({ say: `Back at the start. The perimeter is ${A(fmt(T) + u)}.` + TK.EQ.end(why, `Walk all the way around. The perimeter is ${B(fmt(T))}${esc(u)}.`),
      run: X => { X.walked = S.map((_, k) => k); X.fin = true; } });
    return { eq: d => `<span class="eq-op">${mis.length ? 'Perimeter' : S.map(fmt).join(' + ')} =</span>${TK.EQ.a(fmt(T), d)}<span class="eq-op">${esc(s.u)}</span>`, steps, hint: 'Start at the green dot. Tap each side once.', hidden: true };
  }

  /* ---------------- the tool */
  const def = {
    key: 'walkedge', title: 'Walk the edge', icon: '📏', place: 'tab', kit: 'Measure', headH: 0, winId: 'p-walkedge', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 820),
    // the problem's own sum wins when it lists the sides ("8 + 5 + 8 + 5 ="; some set-ups carry another problem's sides)
    init(cfg) {
      let c = cfg || {};
      try { if (c.unknown == null) { const t0 = TK.textOf(TK.probEl()), ds = drawSides(t0); if (ds) return Object.assign(parse({ sides: ds, units: '', show: 'both' }), { tru: true }); const w = wordSides(t0), S = w && w.sides; if (S && S.length >= 3 && !claim(t0, w, c.sides) && (S.length !== (c.sides || []).length || S.slice().sort().join() !== c.sides.slice().map(Number).sort().join())) c = Object.assign({}, c, w); const un = unitOf(t0); if (un && c.units !== un) c = Object.assign({}, c, { units: un }); } } catch (e) { /* the set-up as written */ }
      return parse(c);
    },
    fix(ctx) { ctx.s.rev = ctx.s.rev || {}; ctx.s.walked = ctx.s.walked || []; ctx.s.seen = ctx.s.seen || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read(ctx) {
      const s = ctx.s; if (!s.walked.length || s.unk >= 0) return [];
      const t = s.walked.reduce((a, i) => a + s.sides[i], 0);
      return [{ k: 'sum', label: s.walked.length === s.sides.length ? 'All the way around' : 'Walked so far', val: fmt(t) + U(s), big: true }];
    },
    controls(ctx) {
      const s = ctx.s, out = [];
      if (s.both) out.push({ t: 'btn', k: 'area', label: 'Show the area', html: 'Area', ic: 'grid', on: !!s.area, run: () => { s.area = !s.area; } });
      out.push({ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const z = JSON.parse(ctx.start || 'null') || def.init(ctx.cfg || {}); Object.keys(z).forEach(k => { if (k !== 'ink') s[k] = z[k]; }); s.all = false; } });
      return out;
    },
    shows(ctx) { const s = ctx.s; return s.sides.map((v, i) => i === s.unk && !s.fin && !s.all ? '?' : fmt(v)); },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'); const p = s0 ? plan(s0, P) : null, SM = window.AwsajSM; if (!p || !SM) return p; const d = SM.demo(ctx, Object.assign(p, { kind: s0.unk >= 0 ? 'side' : 'walk' })); return d && Object.assign(d, { hidden: true }); },
    answer(ctx, on) { ctx.s.all = !!on; },
    draw(ctx) {
      const s = ctx.s, G = geo(s), n = s.sides.length, done = s.fin || s.all, walked = done ? s.sides.map((_, i) => i) : s.walked, u = s.u;
      let g = `<path d="M${G.P.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' L')} Z" fill="${done ? '#eef3fb' : '#f4f6f9'}" stroke="${done ? BLUE : '#9aa3ad'}" stroke-width="${done ? 9 : 5}" stroke-linejoin="round"/>`;
      // the area (Show both, rectangles): rows of squares
      if (s.area && s.kind === 'rect') {
        const [w, h] = [s.sides[0], s.sides[1]], x = G.P[0][0], y = G.P[0][1], cw = G.sx, ch = G.sy;
        if (w * h <= 400) for (let r = 0; r < h; r++) for (let c = 0; c < w; c++) g += `<rect x="${x + c * cw}" y="${y + r * ch}" width="${cw}" height="${ch}" fill="${r % 2 ? '#cdeedb' : '#ffd8b5'}" stroke="#fff" stroke-width="1.5" pointer-events="none"/>`;
        g += `<text x="${(G.P[0][0] + G.P[2][0]) / 2}" y="${(G.P[0][1] + G.P[2][1]) / 2 + 12}" text-anchor="middle" font-size="32" font-weight="800" fill="${INK}" paint-order="stroke" stroke="#fff" stroke-width="6" pointer-events="none">${fmt(w)} × ${fmt(h)} = ${fmt(w * h)}${u ? ' square ' + esc(u) : ''}</text>`;
      }
      G.E.forEach((e, i) => {
        const on = walked.includes(i), k = walked.indexOf(i);
        if (on && !done) g += `<line x1="${e.a[0]}" y1="${e.a[1]}" x2="${e.b[0]}" y2="${e.b[1]}" data-wk="${k}" stroke="${OR}" stroke-width="11" stroke-linecap="round" pointer-events="none"/>`;
        // the side's number (the walk order), just inside the edge
        if (on && !done && k >= 0) { const bx = e.mx - e.nx * 26, by = e.my - e.ny * 26; g += `<g pointer-events="none"><circle cx="${bx}" cy="${by}" r="15" fill="${OR}"/><text x="${bx}" y="${by + 6}" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">${k + 1}</text></g>`; }
        // the length, just outside the edge ("?" for the missing side, and a rectangle's far sides in Try it until tapped)
        const hid = (s.unk >= 0 && !done && (i === s.unk || (s.kind === 'rect' && i === (s.unk + 2) % 4))) || (ctx.mode === 'try' && s.kind === 'rect' && s.unk < 0 && i >= 2 && !s.seen[i] && !on && !done);
        const t = hid ? '?' + (u ? ' ' + u : '') : fmt(s.sides[i]) + (u ? ' ' + u : ''), lx = e.mx + e.nx * 30, ly = e.my + e.ny * 30 + 9;
        const anc = Math.abs(e.nx) > 0.7 ? (e.nx > 0 ? 'start' : 'end') : 'middle';
        g += `<text x="${Math.abs(e.nx) > 0.7 ? e.mx + e.nx * 16 : lx}" y="${ly}" text-anchor="${anc}" font-size="26" font-weight="800" fill="${done ? BLUE : hid ? GREY : s.miss && s.miss.includes(i) ? GREEN : on ? ORT : INK}" pointer-events="none">${esc(t)}</text>`;
        // the tap target: a thick invisible line along the side
        g += `<line data-sd="${i}" x1="${e.a[0]}" y1="${e.a[1]}" x2="${e.b[0]}" y2="${e.b[1]}" stroke="transparent" stroke-width="40" stroke-linecap="round"/>`;
      });
      // start dot, and the walker at the end of the last side walked
      const st = G.P[0]; g += `<circle cx="${st[0]}" cy="${st[1]}" r="12" fill="${GREEN}" pointer-events="none"/><text x="${st[0] - 14}" y="${st[1] - 18}" text-anchor="end" font-size="21" font-weight="700" fill="${GREEN}" pointer-events="none">start</text>`;
      if (!done && walked.length && ctx.mode !== 'try') { const e = G.E[walked[walked.length - 1]]; g += `<circle cx="${e.b[0]}" cy="${e.b[1]}" r="13" fill="${OR}" stroke="#fff" stroke-width="3" pointer-events="none"/>`; }
      if (done && s.unk < 0 && !s.area) {
        // the total goes in the roomiest spot inside: the text is wide, so sideways room counts less than up and down; it keeps off the side labels
        const xs = G.P.map(p => p[0]), ys = G.P.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), kx = 0.36, mx0 = (x0 + x1) / 2, my0 = (y0 + y1) / 2;
        const inside = (x, y) => G.P.reduce((c, a, i) => { const b = G.P[(i + 1) % n]; return (a[1] > y) !== (b[1] > y) && x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0] ? !c : c; }, false);
        const toEdge = (x, y, a, b) => { const ax = a[0] * kx, bx = b[0] * kx, dx = bx - ax, dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((x * kx - ax) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(x * kx - ax - t * dx, y - a[1] - t * dy); };
        const labels = G.E.map(e => [e.mx + e.nx * (Math.abs(e.nx) > 0.7 ? 45 : 30), e.my + e.ny * 30]);
        let cx = mx0, cy = my0, best = -1;
        for (let a = 1; a < 40; a++) for (let b = 1; b < 40; b++) { const x = x0 + (x1 - x0) * a / 40, y = y0 + (y1 - y0) * b / 40; if (!inside(x, y)) continue;
          const room = Math.min(48, ...G.P.map((p, i) => toEdge(x, y, p, G.P[(i + 1) % n])), ...labels.map(l => Math.hypot((x - l[0]) * kx, y - l[1]) - 8)) - (Math.abs(x - mx0) + Math.abs(y - my0)) / 100; if (room > best) { best = room; cx = x; cy = y; } }
        if (!s.noT) g += `<text x="${cx}" y="${cy + 12}" text-anchor="middle" font-size="34" font-weight="800" fill="${BLUE}" pointer-events="none">${fmt(total(s))}${u ? ' ' + esc(u) : ''}</text>`; }
      if (s.kind === 'poly' || Math.max(G.sx / G.sy, G.sy / G.sx) > 1.3) g += `<text x="${W - 12}" y="${H - 8}" text-anchor="end" font-size="19" fill="${GREY}" pointer-events="none">not to scale</text>`;
      // Try it: the sum so far, on the picture
      if (ctx.mode === 'try' && s.walked.length && !done) g += `<text x="${W / 2}" y="${H - 10}" text-anchor="middle" font-size="24" font-weight="800" fill="${INK}" pointer-events="none">${s.walked.map(i => fmt(s.sides[i])).join(' + ')} = ${fmt(s.walked.reduce((a, i) => a + s.sides[i], 0))}${s.walked.length === n ? (u ? ' ' + esc(u) : '') : ' …'}</text>`;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Walk the edge">${g}</svg>`;
      size(ctx, W, H);
    },
    // taps on the picture reach def.tap through the shared touch frame
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-sd]',
    partLabel: (ctx, el) => 'Side ' + (+el.dataset.sd + 1),
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, e = el.closest && el.closest('[data-sd]'); if (!e || s.all) return;
      const i = +e.dataset.sd;
      if (s.walked.includes(i)) return ctx.toast('This side is counted. Tap the next side.');
      return ctx.act(() => { s.walked.push(i); s.seen[i] = true; if (s.walked.length === s.sides.length && s.unk < 0) s.fin = true; });
    },
    summary: ctx => { const s = ctx.s; return { sides: s.sides, walked: s.walked, total: total(s), unk: s.unk }; },
    help: [{ demo: 'tap', say: 'Start at the green dot. Tap each side once to add it.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Put a finger on the start dot and trace the edge as the class counts.', 'Ask "Did we count this side already?" before each side.', 'For a rectangle, ask "Which side is the same length?"'],
    coach: [HELPBTN],
    parse, plan, rectilinear,
  };
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);
  // the steps a finger can walk: each side, each row, the next corner
  function handOf(p, X) {
    const st = p.steps, far = L => L.every((a, i) => L.every((b, j) => i === j || Math.hypot(a.x - b.x, a.y - b.y) > 50)), last = st[st.length - 1];
    if (p.kind === 'walk each edge') st.forEach((q, i) => { const D = X.D[i]; if (!/^Walk the edge\. Say every side/.test(X.text(q.say)) || !D || !D.el) return; const L = D.el.filter(e => /^m0_/.test(e.i) && e.tx != null); if (L.length < 3 || L.length > 10 || D.el.some(e => /^m1_/.test(e.i)) || !far(L)) return;
      q.try = X.move({ t: 'each', round: 1, ask: 'Walk the edge. Tap each side one time. Say how long it is.', hint: 'Go all the way around. Some sides are not done.', places: () => L.map(e => ({ x: e.x - 1, y: e.y - 1, w: 2, h: 2, lb: e.tx, l: 'A side' })) }); });
    // add the sides: the sum is the question, so the last step says it again to read
    if (p.kind === 'walk each edge') st.forEach((q, i) => { const e = X.D[i] && X.D[i].el && X.D[i].el.find(z => z.i === 'p0'), m = e && String(e.tx).match(/^around: ([\d. +]+) = ([\d.]+)$/); if (!m || !/^Add all the sides\.$/.test(X.text(q.say)) || i !== st.length - 2) return; q.try = { ask: `Add all the sides: ${m[1]} = [[${m[2]}]].` }; last.try = false; });
    if (p.kind === 'fill the rows') st.forEach((q, i) => { const D = X.D[i]; if (!/^Fill the inside row by row/.test(X.text(q.say)) || !D || !D.el) return; const L = D.el.filter(e => /^f0_/.test(e.i)); if (L.length < 2 || L.length > 6 || D.el.some(e => /^f1_/.test(e.i))) return;
      q.try = X.move({ t: 'each', ask: 'Fill the inside row by row. Tap each row. Count the squares.', hint: 'Some rows are not full yet.', places: () => L.map(e => { const xs = e.p.map(v => v[0]), ys = e.p.map(v => v[1]), x = e.x + Math.min(...xs), y = e.y + Math.min(...ys), w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys); return { x, y, w, h, d: `M${x} ${y}h${w}v${h}h${-w}z`, near: 1, f: ['rgba(30,138,76,.3)', '#1e8a4c'], l: 'A row' }; }) }); });
    { const m = X.text(last.say).match(/^The area is (\d+) squares: ([\d +]+)\./); if (m) last.try = { ask: `Add: ${m[2].trim()} = [[${m[1]}]] squares.` }; }
    if (p.kind === 'walk to each corner') { let n = 0; st.forEach((q, i) => {
      const D = X.D[i], t = X.text(q.say), at = D && D.at; if (!at || n > 1 || !i || i === st.length - 1) return; const xy = t.match(/\bx is (\d+)\. y is still (\d+)/), yx = t.match(/\by is (\d+)\. x is still (\d+)/), pt = t.match(/(?:It is at|It is|[A-Z] is) \((\d+), (\d+)\)/), a = xy ? [+xy[1], +xy[2]] : yx ? [+yx[2], +yx[1]] : pt ? [+pt[1], +pt[2]] : null; if (!a) return;
      const both = /then/.test(t) && /(up|down)/.test(t) && /(right|left)/.test(t), d = Math.max(1, Math.ceil(84 / at.u)), W = both ? [[d, 0], [0, d], [0, -d], [-d, 0]] : /Walk (right|left)/.test(t) ? [[d, 0], [-d, 0], [2 * d, 0], [-2 * d, 0]] : [[0, d], [0, -d], [0, 2 * d], [0, -2 * d]];
      const o = W.map(v => [a[0] + v[0], a[1] + v[1]]).filter(v => v.every(z => z >= 0 && z <= at.M)).slice(0, 2); if (o.length < 2) return;
      const said = t.split(/(?<=\.) /).filter(z => !/^(x is|y is|It is|[A-Z] is|Count) /.test(z)).join(' '); if (!said || /\bx is|\by is/.test(said)) return; n++;
      q.try = X.move({ t: 'pick', one: true, round: 1, ask: said + ' Tap the corner.', hint: 'Start at the corner again. Walk along the lines.', places: () => [a, ...o].sort((x, y) => x[0] - y[0] || x[1] - y[1]).map(v => ({ x: at.x0 + v[0] * at.u - 1, y: at.y0 - v[1] * at.u - 1, w: 2, h: 2, ok: v[0] === a[0] && v[1] === a[1], l: 'A place on the grid' })) }); }); }
    st.forEach((q, i) => { const m = X.text(q.say).match(/^All 4 sides make (\d+) (\w+)\. (\w+) added only 2 sides\. (\w+) is right/); if (m && i === st.length - 1) q.try = { ask: `All 4 sides make [[${m[1]}]] ${m[2]}. Who is right? [[${[m[3], m[4]].sort().join('|')}:${m[4]}]]` }; });
  }
  if (window.AwsajTap) window.AwsajTap.wrap(def, handOf);      // Try it by hand (tk/shapes2d.js)
  TK.define(def);
  const open = c => TK.open('walkedge', c);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { walkedge: ['📏 Walk the edge', open] });
})();
