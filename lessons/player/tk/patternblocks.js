/* Kit tool: patternblocks (Pattern blocks; set "tangram" = the same tool with the 7 tangram pieces; the key tangram opens the
   Tangram tool now, tk/tangram.js, tools audit 18 Dec). Set-up keys as before:
   { k: 'patternblocks', pieces: ['triangle', 'square'] (or { k, rot }), set: 'blocks' | 'tangram', outline: 'hexagon' |
   'triangle' | 'square' | 'rectangle' (a shape to fill), big: true (a bigger outline), hideCount: true (how many blocks is ?) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag a block from the tray onto the mat; drag a block to move it
   (a corner snaps to a near corner); drag it back onto the tray to take it away; drag the white circle above the picked
   block to turn it. Tap a block in the tray = add one; tap a block = pick it (tap it again = turn it); tap the count (top
   right of the mat) = show or hide how many. Under the picture, for the picked block: Turn, Copy (Flip on a tangram), Take
   away. Behind the gear: Blocks | Tangram, a shape to fill (None, Hexagon, Big triangle, Square, Rectangle), Bigger
   outline, Hide how many / Show how many, Clear the mat. Show steps: count the blocks (a number on each), then how many. */
/* Pattern blocks: the set-up field job (Tim, 22 Dec), drawn by window.AwsajJobs (tk/position.js). items: [{ n: shape name, r: turn, l: letter, c: color }]
     find    { want: 'triangle', items }                      a block slides (and turns) onto each shape: where does it fit?
     count   { items, by: 'sides' | 'vertices', want: 4 }      the sides come off as sticks and stand in a pile under each shape
     sort    { items, by, groups: [{ t, l: ['A'] }], given }   the piles tell the group; the shapes slide to it. given: they are sorted already
     line    { items, unit, next, ask: 'next' | 'unit' | 'check' | 'own' }   the first part is laid on again and again
     terms   { items, terms, next }                           corners added shape by shape
     fill    { set, ask, words }                              blocks fill a shape (FILLS below)
     place   { set }                                          blocks go to their places in a picture (SCENES below)
     sticks  { make: ['triangle', ...], total, claim, balls }  shapes made of sticks (balls: 1 shape, a ball on each corner)
     lay     { ask: 'curve' | 'side' | 'flat' | 'paint' }     a straight stick or a flat block laid on the picture
     regular { items, ask }                                   the sides laid next to each other, then the corners compared
     halves  { full: 3, half: 4 } or { figs: [{ l, w, h, at: 'left' | 'mid' | 'down' }], want: 8 }, unit    full squares, then 2 halves make 1 */
(function () {
  'use strict';
  const A = window.AwsajJobs; if (!A) return;
  const { J, K } = A, { SHP, SIDES, call, sh, pts, txt, lab, line, ring, up, rad, cap, an, pl, upto, and, eqA, fin, ext, C, INK, BLUE, y, o, g, a } = K, f1 = v => (+v).toFixed(1), GR = '#7b8896';
  const COL = { triangle: 'G', square: 'O', rectangle: 'B', hexagon: 'Y', trapezoid: 'R', rhombus: 'B', circle: 'P', oval: 'P', semicircle: 'P', pentagon: 'V' }, colOf = z => z.c || COL[call(z.n)] || 'T', nice = n => ({ 'cut square': 'shape', 'L shape': 'shape', star: 'star', 'notch shape': 'shape', chevron: 'shape', 'corner shape': 'shape', octagon: 'octagon', arrowhead: 'shape' })[n] || call(n);
  const plu = w => w === 'rhombus' ? 'rhombuses' : w + 's', ORD = ['1st', '2nd', '3rd', '4th', '5th', '6th'];
  const rot = (p, r) => { const c = Math.cos(rad(r)), s = Math.sin(rad(r)); return [p[0] * c - p[1] * s, p[0] * s + p[1] * c]; };
  const bb = (n, r) => { if (n === 'circle') return [108, 108]; if (n === 'oval') return [120, 74]; const P = SHP[n].map(p => rot(p, r || 0)); return [0, 1].map(k => Math.max(...P.map(p => p[k])) - Math.min(...P.map(p => p[k]))); };
  const mid = (n, r) => { if (n === 'circle' || n === 'oval') return [0, 0]; const P = SHP[n].map(p => rot(p, r || 0)); return [0, 1].map(k => (Math.max(...P.map(p => p[k])) + Math.min(...P.map(p => p[k]))) / 2); };
  const fit = (z, w, h) => { const b = bb(z.n, z.r); return Math.min(w / b[0], h / b[1]); };
  // shapes in a row, each centered in its own space
  const row = (L, cy, h, o2) => { const cw = 640 / L.length, ks = L.map(z => fit(z, cw * 0.8, h)), k0 = Math.min(1.5, Math.max(...ks.map((k, i) => k))); return L.map((z, i) => { const k = (z.z || 1) * Math.min(ks[i], k0, o2 && o2.k || 9), m = mid(z.n, z.r); return sh('s' + i, z.n, cw * (i + 0.5) - m[0] * k, cy - m[1] * k, k, { c: colOf(z), r: z.r || 0, k }); }); };
  const WHY = { circle: 'A circle is round. It has no sides and no corners.', triangle: 'A triangle has 3 sides and 3 corners.', rectangle: 'A rectangle has 4 sides and 4 square corners.', square: 'A square has 4 equal sides and 4 square corners.', hexagon: 'A hexagon has 6 sides.', trapezoid: 'A trapezoid has 4 sides.' };
  J.halves = c => {
    const box = (i, x, yy, z, col, oo) => ({ i, t: 'p', x, y: yy, p: [[-z / 2, -z / 2], [z / 2, -z / 2], [z / 2, z / 2], [-z / 2, z / 2]], c: col, w: 1, ...oo }), U = c.unit || 'squares';
    if (!c.figs) {
      const F = c.full, H = c.half, N = H / 2, z = Math.min(84, 600 / Math.max(F, H) - 14), X = (i, n) => 320 + (i - (n - 1) / 2) * (z + 14), tri = (i, x, yy, r, oo) => ({ i, t: 'p', x, y: yy, r, p: [[-z / 2, -z / 2], [z / 2, z / 2], [-z / 2, z / 2]], c: 'g', w: 1, ...oo }); if (N % 1 || N < 1) return null;
      const full = upto(F).map(i => box('f' + i, X(i - 1, F), 80, z, 'o')), apart = upto(H).map(i => tri('h' + i, X(i - 1, H), 220, i % 2 ? 0 : 180)), pair = upto(H).map(i => tri('h' + i, X(Math.ceil(i / 2) - 1, N), 220, i % 2 ? 0 : 180)), num = (n0, L, k) => L.map((e, i) => txt('n' + n0 + i, e.x, e.y, n0 + i + 1, 34, INK, { w: 1 })), ones = pair.filter((_, i) => !(i % 2));
      return { kind: 'full and half squares', eq: eqA('Area =', `${F + N} ${U}`), steps: [{ say: `We have ${y(F + ' full squares')} and ${y(H + ' half squares')}.`, D: { el: [...full, ...apart] } }, { say: `Count the full squares: ${o(F)}.`, D: { el: [...full, ...apart, ...num(0, full)] } }, { say: `Put 2 halves together. They make 1 full square. ${H} halves make ${g(N)}.`, D: { el: [...full, ...pair, ...num(0, full)] } }, { say: fin(c, `Count them all: ${F} + ${N} = ${a(F + N)} ${U}.`, '2 halves make 1 full square.', 'Full squares, then <b>pairs of halves</b>.'), D: { el: [...full, ...pair, ...num(0, full), ...num(F, ones)] } }] };
    }
    // triangles on squared paper: at 'left' (the square corner at the bottom left), 'mid' (the point in the middle), 'down' (the square corner at the top right)
    const L = c.figs, gap = 1, tot = L.reduce((p, q) => p + q.w, 0) + gap * (L.length - 1), u = Math.min(600 / tot, 40); let x0 = 320 - tot * u / 2; const top = 70, inf = L.map(z => { const ox = x0; x0 += (z.w + gap) * u; const P = { left: [[0, 0], [z.w, z.h], [0, z.h]], mid: [[z.w / 2, 0], [z.w, z.h], [0, z.h]], down: [[0, 0], [z.w, 0], [z.w, z.h]] }[z.at], fl = [], hf = [];
      for (let r = 0; r < z.h; r++) for (let q = 0; q < z.w; q++) { if (z.at === 'left') { if (q < r) fl.push([q, r]); else if (q === r) hf.push([[q, r], [q + 1, r + 1], [q, r + 1]]); } else if (z.at === 'down') { if (q > r) fl.push([q, r]); else if (q === r) hf.push([[q, r], [q + 1, r], [q + 1, r + 1]]); } else { const m = z.w / 2; if (q >= m - r && q < m + r) fl.push([q, r]); else if (q === m - r - 1) hf.push([[q + 1, r], [q + 1, r + 1], [q, r + 1]]); else if (q === m + r) hf.push([[q, r], [q + 1, r + 1], [q, r + 1]]); } }
      return { ...z, ox, P, fl, hf, area: fl.length + hf.length / 2, sq: z.at === 'mid' ? z.w === 2 * z.h : z.w === z.h }; }); if (inf.some(z => !z.sq || z.hf.length % 2)) return null;
    const at = (z, p) => [z.ox + p[0] * u, top + p[1] * u], grid = inf.map((z, i) => { let d = ''; for (let k = 0; k <= z.w; k++) d += `M${f1(z.ox + k * u)} ${top}v${f1(z.h * u)}`; for (let k = 0; k <= z.h; k++) d += `M${f1(z.ox)} ${f1(top + k * u)}h${f1(z.w * u)}`; return line('gr' + i, d, '#9aa3ad', 2.5, { w: 1 }); }), shp = inf.map((z, i) => ({ i: 's' + i, t: 'p', x: 0, y: 0, p: z.P.map(p => at(z, p)), c: 'b', w: 1 })), out = shp.map(e => ({ ...e, i: 'o' + e.i, nf: 1 })), lt = inf.map((z, i) => txt('l' + i, z.ox + z.w * u / 2, top + z.h * u + 30, z.l, 32, INK, { w: 1 }));
    const fl = inf.flatMap((z, i) => z.fl.map((p, j) => { const q = at(z, p); return box(`f${i}_${j}`, q[0] + u / 2, q[1] + u / 2, u, 'o', { sw: 3 }); })), hf = inf.flatMap((z, i) => z.hf.map((p, j) => ({ i: `h${i}_${j}`, t: 'p', x: 0, y: 0, p: p.map(q => at(z, q)), c: 'g', sw: 3, w: 1 }))), tg = (f, k) => inf.map((z, i) => lab('t' + i, z.ox + z.w * u / 2, top + z.h * u + 84, f(z), k, 27, { w: 1 })), hit = inf.filter(z => z.area === c.want).map(z => z.l); if (!hit.length) return null;
    return { kind: 'count squares in triangles', eq: eqA('Circle', and(hit)), steps: [{ say: `We look for an area of ${y(`${c.want} ${U}`)}. Count the squares in each triangle.`, D: { el: [...grid, ...shp, ...lt] } }, { say: `Count the full squares: ${o(inf.map(z => `${z.l} ${z.fl.length}`).join(', '))}.`, D: { el: [...grid, ...shp, ...fl, ...out, ...lt, ...tg(z => z.fl.length, 'o')] } }, { say: `Count the halves. 2 halves make 1: ${g(inf.map(z => `${z.l} ${z.hf.length / 2}`).join(', '))}.`, D: { el: [...grid, ...shp, ...fl, ...hf, ...out, ...lt, ...tg(z => `${z.fl.length} + ${z.hf.length / 2}`, 'g')] } },
      { say: fin(c, `Add them: ${inf.map(z => `${z.l} is ${z.area}`).join(', ')}. Circle ${a(and(hit))}.`, 'Area is how many squares fit inside.', 'Full squares, then <b>pairs of halves</b>.'), D: { el: [...grid, ...shp, ...fl, ...hf, ...out, ...lt, ...tg(z => z.area, 'a'), ...inf.map((z, i) => z.area === c.want ? ring('g' + i, z.ox + z.w * u / 2, top + z.h * u / 2 + 32, z.w * u + 22, z.h * u + 152) : null).filter(Boolean)] } }] };
  };
  J.find = c => {
    const L = c.items, w = c.want, n = L.length, cw = 640 / n, R = row(L, 112, 150), hit = L.map((z, i) => i).filter(i => c.hits ? c.hits.includes(i) : call(L[i].n) === w), mis = L.map((z, i) => i).filter(i => !hit.includes(i)); if (!hit.length) return null;
    const let_ = L.some(z => z.l), lb = let_ ? L.map((z, i) => txt('l' + i, cw * (i + 0.5), 218, z.l || '', 32)) : [], h0 = L[hit[0]], k0 = R[hit[0]].k, blk = (id, x, yy, r, k) => sh(id, h0.n, x, yy, k || k0, { c: 'L', s: BLUE, o: 0.72, r: r || 0, sw: 6, dr: 1, tn: 90 });
    const bn = w === 'circle' ? 'round block' : `${w} block`, nm = i => let_ ? L[i].l : n <= 3 && n > 1 ? `the ${call(L[i].n)}` : `the ${ORD[i]} shape`, at = (i, id, r, via) => ({ ...blk(id, R[i].x, R[i].y, r, call(L[i].n) === w ? R[i].k : k0), ...(via ? { via } : {}) }), S = [];
    const home = blk('bk', 320, 300, 0, Math.min(k0, 0.85)); S.push({ say: c.say1 || `We look for ${hit.length > 1 ? plu(w) : an(w)}. Take ${y(an(bn))}.`, D: { el: [...R, ...lb, home] } });
    if (mis.length) { const v = mis.slice(0, -1).map(i => [R[i].x, R[i].y, 0]), l = mis[mis.length - 1]; S.push({ say: `Lay it on ${mis.length > 3 ? 'the other shapes' : and(mis.map(nm))}. ${w === 'circle' ? 'Straight sides or corners show' : 'The sides do not match'}. ${o('It does not fit')}.`, D: { el: [...R, ...lb, at(l, 'bk', 0, v)] } }); }
    const f = hit[0], tn = L[f].r || 0; S.push({ say: `Lay it on ${nm(f)}.${tn ? ' Turn it.' : ''} ${g('It fits')}${w === 'circle' ? ': round all the way' : ''}.`, D: { el: [...R, ...lb, at(f, 'bk', tn)] } });
    if (hit.length > 1) S.push({ say: `It fits ${and(hit.slice(1).map(nm))} too.${hit.slice(1).some(i => L[i].r) ? ' Turn it to fit. It is the same shape.' : ''}`, D: { el: [...R, ...lb, at(f, 'bk', tn), ...hit.slice(1).map((i, j) => { const q = at(i, 'bk' + j, L[i].r || 0), s2 = bb(L[i].n, 0), k2 = bb(h0.n, 0); return L[i].n === h0.n ? q : { ...q, ...(s2[1] > s2[0] !== k2[1] > k2[0] ? { r: (L[i].r || 0) + 90 } : {}), p: SHP[L[i].n].map(p => [p[0] * R[i].k, p[1] * R[i].k]).map(p => s2[1] > s2[0] !== k2[1] > k2[0] ? [p[1], -p[0]] : p) }; })] } });
    if (S.length < 3) S.push({ say: w === 'circle' ? `It has ${o('no straight sides')} and no corners.` : `Count the sides: ${o(pl(SIDES(h0.n), 'side'))}.`, D: { el: [...R, ...lb, at(f, 'bk', tn), txt('nn', 320, 300, w === 'circle' ? 'no sides, no corners' : pl(SIDES(h0.n), 'side'), 34)] } });
    const wh = and(hit.map(i => let_ ? L[i].l : ORD[i])), ans = n === 1 ? an(w) : let_ ? wh : hit.length > 1 ? `the ${wh} shapes` : n === 3 ? ['the one on the left', 'the one in the middle', 'the one on the right'][f] : `the ${ORD[f]} shape`;
    const verb = c.verb || 'Circle';
    S.push({ say: fin(c, n === 1 ? `This shape is ${a(an(w))}.` : c.yes ? `${a('Yes')}. They are the same shape. One is turned.` : `${verb} ${a(ans)}. ${hit.length > 1 ? `They are ${plu(w)}` : `It is ${an(w)}`}.`, WHY[w] || 'The same block fits, so it is the same shape.', w === 'circle' ? 'Round. No sides. No corners.' : `<b>${SIDES(h0.n)}</b> sides. It is ${an(w)}.`), D: { el: [...R, ...lb, ...hit.map(i => ring('g' + i, cw * (i + 0.5), let_ ? 128 : 112, cw - 10, let_ ? 232 : 190))] } });
    return { kind: 'find it with a block', eq: eqA(c.yes ? 'The same shape?' : n === 1 ? 'This shape:' : verb, c.yes ? 'Yes' : ans), steps: S };
  };
  // the sides of a shape as sticks (or its corners as dots): on the shape, then in a pile
  function off(z, i, R, by, cw, max, y0) { const e = R[i]; if (z.n in { circle: 1, oval: 1 }) return []; const P = SHP[z.n].map(p => { const q = rot(p, z.r || 0); return [e.x + q[0] * e.k, e.y + q[1] * e.k]; }), n = z.n === 'semicircle' ? 1 : P.length, st = Math.min(22, 116 / Math.max(1, max - 1)), out = [];
    for (let j = 0; j < n; j++) { const p = z.n === 'semicircle' ? P[P.length - 1] : P[j], q = z.n === 'semicircle' ? P[0] : P[(j + 1) % n], L = Math.hypot(q[0] - p[0], q[1] - p[1]), to = [cw * (i + 0.5), y0 - j * st];
      if (by === 'vertices') out.push({ a: { i: `k${i}_${j}`, t: 'c', x: p[0], y: p[1], R: 9, c: 'o', w: 1 }, b: { i: `k${i}_${j}`, t: 'c', x: to[0], y: to[1], R: 9, c: 'o', w: 1 } });
      else { const w2 = Math.min(L, cw * 0.62) / 2, bar = w => [[-w, -4.5], [w, -4.5], [w, 4.5], [-w, 4.5]]; out.push({ a: { i: `k${i}_${j}`, t: 'p', x: (p[0] + q[0]) / 2, y: (p[1] + q[1]) / 2, r: Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI, p: bar(L / 2), c: 'o', sw: 2, w: 1 }, b: { i: `k${i}_${j}`, t: 'p', x: to[0], y: to[1], r: 0, p: bar(L / 2 > cw * 0.42 ? cw * 0.42 : L / 2), c: 'o', sw: 2, w: 1 } }); } }
    return out; }
  const grey = R => R.map(e => ({ ...e, c: 'n', s: GR }));
  J.count = c => {
    const L = c.items, n = L.length, cw = 640 / n, by = c.by || 'sides', one = by === 'sides' ? 'side' : 'vertex', R = row(L, 84, 128), N = L.map(z => SIDES(z.n)), max = Math.max(...N), let_ = L.some(z => z.l), O = L.map((z, i) => off(z, i, R, by, cw, max, 316)), ON = O.map(q => q.map(x => x.a)), PI = O.map(q => q.map(x => x.b)); ON.forEach(q => { if (q[0]) delete q[0].w; }); if (PI.find(q => q[0])) delete PI.find(q => q[0])[0].w;
    const lb = let_ ? L.map((z, i) => txt('l' + i, cw * (i + 0.5), 172, z.l || '', 30)) : [], num = N.map((v, i) => lab('n' + i, cw * (i + 0.5), 348, v, 'w', 28)), W = by === 'sides' ? 'sides' : 'vertices', S = [];
    S.push({ say: c.say1 || (n === 1 ? 'Look at the shape. What is its name?' : `Look at the shapes. We count the ${W} of each one.`), D: { el: [...R, ...lb] } }, { say: by === 'sides' ? `Lay ${o('a stick')} on every side.` : `Put ${o('a dot')} on every corner. A corner is a vertex.`, D: { el: [...grey(R), ...lb, ...ON.flat()] } }, { say: `Take the ${by === 'sides' ? 'sticks' : 'dots'} off. Make a pile for each shape.`.replace('for each shape', n === 1 ? '' : 'for each shape').replace(' .', '.'), D: { el: [...R, ...lb, ...PI.flat()] } });
    const hit = c.want == null ? [] : N.map((v, i) => i).filter(i => N[i] === c.want), nm = i => let_ ? L[i].l : `the ${ORD[i]} shape`;
    if (n === 1) S.push({ say: fin(c, `${pl(N[0], 'stick')}, ${pl(N[0], 'side')}. ${c.name ? `The shape is ${a(c.name)}.` : `It is ${a(an(call(L[0].n)))}.`}`, WHY[call(L[0].n)] || 'The number of sides gives the name.', `<b>${N[0]}</b> sides.`), D: { el: [...R, ...lb, ...PI.flat(), ...num] } });
    else if (c.want == null) S.push({ say: fin(c, (c.names && c.names.replace(/\.?$/, '.')) || N.map((v, i) => `${cap(nm(i))}: ${a(v)}`).join('. ') + '.', `We count every ${one} one time.`, `Count every ${one} one time.`), D: { el: [...R, ...lb, ...PI.flat(), ...num.map(e => ({ ...e, c: 'a' }))] } });
    else S.push({ say: `Count each pile. Look for ${y(c.want)}.`, D: { el: [...R, ...lb, ...PI.flat(), ...num] } }, { say: fin(c, `Circle ${a(and(hit.map(nm)))}. ${hit.length > 1 ? 'They have' : 'It has'} ${pl(c.want, 'side').replace('sides', W)}.`, 'The way it is turned does not change the count.', `<b>${and(hit.map(nm)).replace(/the /g, '')}</b> ${hit.length > 1 ? 'have' : 'has'} <b>${c.want}</b> ${W}.`), D: { el: [...R, ...lb, ...PI.flat(), ...num, ...hit.map(i => ring('g' + i, cw * (i + 0.5), 192, cw - 8, 376))] } });
    S.forEach(q => { q.D.H = 384; });
    return { kind: 'sides in a pile', eq: eqA(n === 1 ? 'Name:' : c.want == null ? `The ${W}:` : 'Circle', n === 1 ? c.name || an(call(L[0].n)) : c.want == null ? N.join(', ') : and(hit.map(nm))), steps: S };
  };
  J.sort = c => {
    const L = c.items, by = c.by || 'sides', G = c.groups, m = G.length, gw = 640 / m, N = L.map(z => SIDES(z.n)), inG = L.map((z, i) => G.findIndex(q => q.l.includes(z.l || i))), out = L.map((z, i) => i).filter(i => inG[i] < 0);
    // the places: a box for each group
    const bx = G.map((q, k) => ({ i: 'bx' + k, t: 'p', x: gw * (k + 0.5), y: 246, c: 'n', p: c.given ? [[-gw / 2 + 8, -176], [gw / 2 - 8, -176], [gw / 2 - 8, 104], [-gw / 2 + 8, 104]] : [[-gw / 2 + 8, -88], [gw / 2 - 8, -88], [gw / 2 - 8, 104], [-gw / 2 + 8, 104]], sw: 4, s: GR })), tt = c2 => G.map((q, k) => lab('t' + k, gw * (k + 0.5), c.given ? 70 : 172, c2 ? q.t : '?', c2 ? 'a' : 'w', Math.min(28, (gw - 40) / (q.t.length * 0.56 + 1))));
    const spot = G.map(() => []); const wh = c.given ? L.map(z => z.in) : inG; wh.forEach((k, i) => { if (k >= 0) spot[k].push(i); });
    const cw = 640 / L.length, big = c.given ? null : row(L, 66, 100, { k: 1 }), slot = i => { const k = wh[i], q = spot[k], j = q.indexOf(i), g3 = c.given && q.length > 2, w = g3 ? (gw - 24) / 2 : (gw - 24) / q.length, kk = Math.min(fit(L[i], w * 0.8, g3 ? 104 : c.given ? 150 : 92), 1.2) * (L[i].z || 1), md = mid(L[i].n, L[i].r), px = g3 && j === q.length - 1 && q.length % 2 ? gw / 2 - 12 : w * ((g3 ? j % 2 : j) + 0.5); return sh('s' + i, L[i].n, gw * k + 12 + px - md[0] * kk, (g3 ? 158 + 122 * Math.floor(j / 2) : c.given ? 220 : 254) - md[1] * kk, kk, { c: colOf(L[i]), r: L[i].r || 0, k: kk }); };
    const lt = L.some(z => z.l), S = [], nl = (E, on) => E.map((e, i) => on ? lab('n' + i, e.x + mid(L[i].n, L[i].r)[0] * e.k, e.y + mid(L[i].n, L[i].r)[1] * e.k, by === 'round' ? (SIDES(L[i].n) > 1 ? 'S' : 'C') : N[i], 'w', 24) : null).filter(Boolean), name = i => L[i].l || nice(L[i].n);
    if (c.given) { // two groups on the page: count, then say the rule or the mistake
      const E = L.map((z, i) => slot(i)), T = z => (z ? G.map((q, k) => lab('t' + k, gw * (k + 0.5), c.given ? 70 : 172, q.t, 'w', Math.min(28, (gw - 40) / (q.t.length * 0.56 + 1)))) : tt(0)), show = !!c.titles, O = L.map((z, i) => { const e = E[i]; return off(z, i, E, 'sides', 640, 6, 0).map(x => x.a); }); O.forEach((q, i) => { if (q[0] && i) delete q[0].w; });
      const Q = { el: [...bx, ...T(show), ...E] }; S.push({ say: c.say1 || `Look at the groups. ${show ? 'Is every shape in the right group?' : 'How are they sorted?'}`, D: Q }, { say: `Trace the ${by === 'round' ? 'straight sides. A circle has none' : 'sides of each shape'}.`, D: { el: [...bx, ...T(show), ...grey(E), ...O.flat()] } }, { say: by === 'round' ? `Group 1 has 4 sides each. Group 2 has ${o('no straight sides')}.` : `Write how many sides: ${y(N.join(', '))}.`, D: { el: [...bx, ...T(show), ...E, ...nl(E, by !== 'round')] } });
      const bad = c.bad || []; S.push({ say: fin(c, c.words, c.why || 'Every shape in a group must follow the rule.', c.echo || (by === 'round' ? 'Straight sides, or round.' : 'Count the sides to check.')), D: { el: [...bx, ...(show ? T(1) : tt(1)), ...E, ...nl(E, by !== 'round'), ...bad.map(i => { const b = bb(L[i].n, L[i].r), z = E[i], md = mid(L[i].n, L[i].r); return ring('g' + i, z.x + md[0] * z.k, z.y + md[1] * z.k, b[0] * z.k + 22, b[1] * z.k + 22, { s: C.r[1] }); })] } });
      return { kind: 'check the groups', eq: eqA(c.lb || 'The rule:', c.v || G.map(q => q.t).join(' and ')), steps: S };
    }
    const lb = (E, up2) => lt ? E.map((e, i) => txt('l' + i, up2[i] ? e.x + mid(L[i].n, L[i].r)[0] * e.k : cw * (i + 0.5), up2[i] ? 330 : 134, L[i].l, 28)) : [], no = L.map(() => 0), O = L.map((z, i) => off(z, i, big, 'sides', cw, 6, 0).map(x => x.a)); O.forEach(q => { if (q[0]) delete q[0].w; });
    const title = c.own ? tt(1) : G.map((q, k) => lab('t' + k, gw * (k + 0.5), c.given ? 70 : 172, q.t, 'w', Math.min(28, (gw - 40) / (q.t.length * 0.56 + 1))));
    S.push({ say: c.say1 || `Look at the shapes. The groups are ${and(G.map(q => y(q.t)))}.`, D: { el: [...bx, ...title, ...big, ...lb(big, no)] } }, { say: by === 'round' ? 'Lay a stick on every straight side. Curved sides have no stick.' : 'Lay a stick on every side. Count the sticks.', D: { el: [...bx, ...title, ...grey(big), ...O.flat(), ...lb(big, no), ...nl(big, by !== 'round')] } });
    let cur = big.slice(), done = no.slice(); G.forEach((q, k) => { cur = cur.map((e, i) => inG[i] === k ? slot(i) : e); done = done.map((v, i) => inG[i] === k ? 1 : v); const ids = L.map((z, i) => i).filter(i => inG[i] === k); S.push({ say: `Slide ${and(ids.map(name))} to ${o(q.t)}.`, D: { el: [...bx, ...title, ...cur, ...lb(cur, done).map(e => ({ ...e, w: 1 }))] } }); });
    S.push({ say: fin(c, G.map(q => `${cap(q.t)}: ${a(and(q.l))}`).join('. ') + '.' + (out.length ? ` ${and(out.map(name))} is in no group.` : ''), by === 'round' ? 'A straight side goes from corner to corner. A curved side bends.' : 'The number of sides tells the group.', G.map(q => `<b>${q.l.join(', ')}</b>: ${q.t}`).join('. ') + '.'), D: { el: [...bx, ...title.map(e => ({ ...e, c: 'a' })), ...cur, ...lb(cur, done)] } });
    return { kind: 'sort by sides', eq: eqA('The groups:', G.map(q => `${q.t}: ${q.l.join(', ')}`).join('; ')), steps: S };
  };
  J.line = c => {
    const L = c.items.map(z => typeof z === 'string' ? { n: z } : z), u = c.unit, nx = c.next || 0, n = L.length, N = n + nx, cw = Math.min(110, 628 / N), x0 = 320 - cw * N / 2, X = i => x0 + cw * (i + 0.5), k = cw * 0.76 / 108, Z = (i, z, id, o2) => { const q = z || L[i], m = mid(q.n, q.r); return sh(id || 's' + i, q.n, X(i) - m[0] * k, 105 - m[1] * k, k, { c: colOf(q), r: q.r || 0, ...o2 }); }, all = L.map((z, i) => Z(i)), un = L.slice(0, u), nm = un.map(z => nice(z.n) + (un.some(q => q !== z && q.n === z.n && (q.r || 0) !== (z.r || 0)) ? z.r ? ' down' : ' up' : '')), nmr = i => L[i % u];
    const q = upto(nx).map((_, j) => ({ i: 'q' + j, t: 'p', x: X(n + j), y: 105, c: 'w', dash: 1, s: GR, p: [[-cw * 0.42, -cw * 0.42], [cw * 0.42, -cw * 0.42], [cw * 0.42, cw * 0.42], [-cw * 0.42, cw * 0.42]] })), S = [], stamp = (at, y2, id) => un.map((z, j) => { const m = mid(z.n, z.r); return sh(id + j, z.n, X(at + j) - m[0] * k, y2 - m[1] * k, k, { c: 'L', s: BLUE, r: z.r || 0, w: j ? 1 : undefined }); }), reps = Math.floor(n / u), fr = (r, id) => ring(id, x0 + cw * u * (r + 0.5), c.ask === 'own' ? 105 : 180, cw * u - 6, c.ask === 'own' ? cw + 16 : 270, { s: C.o[1], w: r ? 1 : undefined }), ok = (r, j) => { const s = L[r * u + j]; return s && s.n === un[j].n && (s.r || 0) === (un[j].r || 0); };
    if (c.ask === 'own') { S.push({ say: `Pick ${pl(u, 'shape')}. This is one way: ${y(and(nm.map(an)))}.`, D: { el: all.slice(0, u) } }); for (let r = 1; r < Math.min(4, N / u); r++) S.push({ say: r === 1 ? `Lay the same ${o(nm.join(', '))} again.` : 'And again. Keep the same order.', D: { el: [...all.slice(0, u * r), ...upto(u).map((_, j) => ({ ...Z(r * u + j, un[j]), i: 's' + (r * u + j) }))] } }); S.push({ say: fin(c, `The pattern repeats: ${a(nm.join(', '))}.`, 'The same part comes again and again.', `Same part again: ${nm.join(', ')}.`), D: { el: [...all, ...upto(Math.floor(N / u)).map((_, r) => fr(r, 'fr' + r))] } }); return { kind: 'make a pattern', eq: eqA('One way:', nm.join(', ')), steps: S }; }
    S.push({ say: 'Say the shapes in order. Listen for the part that comes again.', D: { el: [...all, ...q] } }, { say: c.ask === 'check' ? `Try this part: ${o(nm.join(', '))}. Copy it with blocks.` : `This part comes again: ${o(nm.join(', '))}. Copy it with blocks.`, D: { el: [...all, ...q, ...stamp(0, 255, 'a')] } });
    const reps2 = upto(reps - 1).map(r => r), bad = reps2.filter(r => un.some((z, j) => !ok(r, j)));
    S.push({ say: bad.length ? `Lay it under the next shapes. ${o('It matches, then it stops')}.` : `Lay it under the next shapes. ${o('It matches')}.`, D: { el: [...all, ...q, ...stamp(0, 255, 'a'), ...reps2.flatMap(r => stamp(r * u, 255, 'a' + r + '_'))] } }); const st = [...stamp(0, 255, 'a'), ...reps2.flatMap(r => stamp(r * u, 255, 'a' + r + '_'))];
    if (c.ask === 'check') S.push({ say: fin(c, bad.length ? `${a('No')}. The last blocks do not match, so it is not a repeating pattern.` : `${a('Yes')}. It repeats.`, 'In a repeating pattern the same part comes again and again.', bad.length ? 'The part does not match. It does not repeat.' : 'The same part comes again.'), D: { el: [...all, ...q, ...st, ...bad.flatMap(r => un.map((z, j) => j).filter(j => !ok(r, j)).map(j => ring('g' + r + j, X(r * u + j), 180, cw - 4, 270, { s: C.r[1] })))] } });
    else if (c.ask === 'unit') S.push({ say: fin(c, `The part that repeats is ${a(nm.join(', '))}.`, 'The same part comes again and again.', `It repeats: <b>${nm.join(', ')}</b>.`), D: { el: [...all, ...q, ...st, ...upto(reps).map((_, r) => fr(r, 'fr' + r)).map(e => ({ ...e, s: BLUE }))] } });
    else { const r = Math.floor(n / u), rest = n % u, more = []; for (let j = 0; j < Math.max(rest + nx, 1); j++) more.push(j); const nu = Math.ceil((rest + nx) / u), last = more.map(j => { const z = un[j % u], m = mid(z.n, z.r); return sh('z' + j, z.n, X(r * u + j) - m[0] * k, 255 - m[1] * k, k, { c: 'L', s: BLUE, r: z.r || 0 }); }), nxt = upto(nx).map((_, j) => ({ ...Z(n + j, nmr(n + j)), i: 'x' + j })); void nu;
      S.push({ say: rest ? `Lay it once more. The part has started again. What comes next?` : 'Lay it once more. It starts again.', D: { el: [...all, ...q, ...st, ...last.slice(0, rest || 0), ...last.slice(rest)] } }); const w = upto(nx).map((_, j) => { const z = nmr(n + j); return nice(z.n) + (z.r === 180 && z.n === 'triangle' ? ' pointing down' : ''); }); S.push({ say: fin(c, `Next: ${a(w.join(', then '))}.`, 'We go on with the same part.', `Next: <b>${w.join(', ')}</b>.`), D: { el: [...all, ...q, ...st, ...last, ...nxt, ...upto(nx).map((_, j) => ring('g' + j, X(n + j), 105, cw - 2, cw + 8))] } }); }
    return { kind: 'lay the part again', eq: eqA(c.ask === 'check' ? 'Repeating?' : c.ask === 'unit' ? 'It repeats:' : 'Next:', c.ask === 'check' ? (bad.length ? 'No' : 'Yes') : c.ask === 'unit' ? nm.join(', ') : upto(nx).map((_, j) => nice(nmr(n + j).n)).join(', ')), steps: S };
  };
  J.terms = c => {
    const L = c.items, n = L.length, cw = 640 / n, R = row(L.map(z => ({ n: z })), 110, 130), N = L.map(z => SIDES(z)), S = [], D = L.map((z, i) => off({ n: z }, i, R, 'vertices', cw, 6, 0).map(x => x.a)); D.forEach(q => { delete q[0].w; }); let sum = 0, el = []; const T = [], pls = [];
    L.forEach((z, i) => { sum += N[i]; T.push(sum); if (i) pls.push(txt('p' + i, cw * i, 110, '+', 40)); el = [...R.slice(0, i + 1), ...pls.slice(), ...D.slice(0, i + 1).flat(), ...T.map((v, j) => lab('t' + j, cw * (j + 0.5), 240, v, j === i ? 'o' : 'w', 34)), ...T.map((v, j) => txt('m' + j, cw * (j + 0.5), 300, 'term ' + (j + 1), 24))]; if (i < n - 1) S.push({ say: i ? `Term ${i + 1}: add ${an(z)}. ${T[i - 1]} + ${N[i]} = ${o(sum)}.` : `Term 1: ${an(z)}. Count the dots on its vertices: ${o(sum)}.`, D: { el } }); });
    S.push({ say: `Term ${n}: the pattern goes on. Add ${an(L[n - 1])}: ${N[n - 1]} more vertices.`, D: { el: el.filter(e => e.i !== 't' + (n - 1)) } }, { say: fin(c, `${T[n - 2]} + ${N[n - 1]} = ${T[n - 1]}. Term ${n} has ${a(T[n - 1] + ' vertices')}.`, `The shapes repeat: ${L[0]}, ${L[1]}.`, `Add <b>${N[0]}</b>, add <b>${N[1]}</b>, and again.`), D: { el: el.map(e => e.i === 't' + (n - 1) ? { ...e, c: 'a' } : e) } });
    return { kind: 'add the vertices', eq: eqA(`Term ${n}:`, T.join(', ')), steps: S };
  };
  /* shapes filled with blocks: out = the outline (points), p = the blocks [x, y, turn, name, size, color] */
  const TR = (x, yy, r, k, c) => ({ n: 'triangle', x, y: yy, r, k, c: c || 'G' }), hx = k => upto(6).map((_, i) => { const p = up(57.7 * k, i * 60); return TR(320 + p[0], 180 + p[1], i * 60 + 180, k); });
  const poly = (i, P, o2) => ({ i, t: 'p', x: 0, y: 0, p: P, c: 'w', s: INK, sw: 6, ...o2 }), HX = k => upto(6).map((_, i) => { const p = up(100 * k, 30 + i * 60); return [320 + p[0], 180 + p[1]]; }), q4 = k => { const h = 86.6 * k, w = 50 * k, X = 320, Y = 180 - h; return { out: [[X, Y], [X + 2 * w, Y + 2 * h], [X - 2 * w, Y + 2 * h]], p: [TR(X, Y + h * 2 / 3, 0, k), TR(X - w, Y + h * 5 / 3, 0, k), TR(X + w, Y + h * 5 / 3, 0, k), TR(X, Y + h * 4 / 3, 180, k)] }; };
  const FILLS = {
    hexagon: () => ({ out: HX(1.55), p: hx(1.55), b: 'triangle', w: 'hexagon' }), triangle: () => ({ ...q4(1.75), b: 'triangle', w: 'big triangle' }),
    rectangle4: () => ({ out: [[40, 110], [600, 110], [600, 250], [40, 250]], p: upto(4).map((_, i) => ({ n: 'square', x: 110 + 140 * i, y: 180, r: 0, k: 1.4, c: 'O' })), b: 'square', w: 'rectangle' }),
    square2: () => ({ out: [[180, 40], [460, 40], [460, 320], [180, 320]], p: [{ n: 'corner triangle', x: 273.2, y: 133.2, r: 0, k: 2.8, c: 'G' }, { n: 'corner triangle', x: 366.8, y: 226.8, r: 180, k: 2.8, c: 'O' }], b: 'triangle', w: 'square' }),
    'big square': () => ({ out: [[180, 40], [460, 40], [460, 320], [180, 320]], p: [{ n: 'rectangle', x: 320, y: 110, r: 0, k: 280 / 130, c: 'B' }, { n: 'square', x: 250, y: 250, r: 0, k: 1.4, c: 'G' }, { n: 'square', x: 390, y: 250, r: 0, k: 1.4, c: 'O' }], w: 'big square', mix: ['a rectangle', 'a square', '1 more square'] }),
    'big triangle': () => { const s = 280, h = s * 0.866; return { out: [[320, 180 - h / 2], [320 + s / 2, 180 + h / 2], [320 - s / 2, 180 + h / 2]], p: [{ n: 0, x: 320, y: 180 + h / 4, r: 0, pp: [[-s / 4, -h / 4], [s / 4, -h / 4], [s / 2, h / 4], [-s / 2, h / 4]], c: 'R' }, TR(320, 180 - h / 2 + h / 3, 0, s / 200, 'G')], w: 'big triangle', mix: ['a trapezoid', 'a triangle'] }; },
    house: () => ({ out: [[320, 24], [420, 122], [420, 336], [220, 336], [220, 122]], p: [{ n: 'square', x: 320, y: 233, r: 0, k: 2.06, c: 'O' }, { n: 0, x: 320, y: 122, r: 0, pp: [[0, -98], [118, 0], [-118, 0]], c: 'R' }], nout: 1, w: 'house', mix: ['a square', 'a triangle on top'] }),
    'two triangles': () => { const k = 2, h = 173.2; return { out: [[270, 180 - h / 2], [470, 180 - h / 2], [370, 180 + h / 2], [170, 180 + h / 2]], p: [TR(270, 180 - h / 2 + 115.5, 0, k), TR(370, 180 + h / 2 - 115.5, 180, k, 'O')], V: [370, 180 + h / 2], V2: [270, 180 - h / 2], w: 'shape', b: 'triangle' }; },
    'three triangles': () => { const k = 1.9, h = 164.5, b = 95; const X = 320, y0 = 180 - h / 2; return { out: [[X - b, y0], [X + b, y0], [X + 2 * b, y0 + h], [X - 2 * b, y0 + h]], p: [TR(X - b, y0 + h * 2 / 3, 0, k), TR(X, y0 + h / 3, 180, k, 'O'), TR(X + b, y0 + h * 2 / 3, 0, k)], V2: [X - b, y0], w: 'shape', b: 'triangle' }; },
    rhombus: () => { const F = FILLS['two triangles'](); F.w = 'rhombus'; return F; },
  };
  const NUMW = { 3: 'third', 4: 'fourth', 6: 'sixth' };
  J.fill = c => {
    const F = FILLS[c.set] && FILLS[c.set](); if (!F) return null; const n = F.p.length, ask = c.ask || 'count', out = poly('out', F.out, F.nout ? { c: 'n', s: GR, dash: 1 } : { c: 'n' }), S = [], B = (p, i, x, yy, r, o2) => p.pp ? { i: 'b' + i, t: 'p', x, y: yy, r, p: p.pp, c: p.c, dr: 1, tn: 60 } : sh('b' + i, p.n, x, yy, p.k, { c: p.c, r, dr: 1, tn: p.n === 'triangle' ? 60 : 90, ...o2 });
    const side = i => i % 2 ? 640 - 54 : 54, tray = F.p.map((p, i) => ({ ...B(p, i, n === 1 ? 90 : i % 2 ? 566 : 74, 80 + Math.floor(i / 2) * (n > 4 ? 95 : 150), 0) })), z = Math.min(1, 1); void side; void z;
    const put = F.p.map((p, i) => B(p, i, p.x, p.y, p.r)), num = put.map((e, i) => txt('n' + i, e.x, F.p[i].pp && F.p[i].pp.length === 3 ? e.y - 38 : e.y, i + 1, 36));
    if (F.mix) { // different blocks
      S.push({ say: c.say1 || `Fill the ${y(F.w)}. No gaps.`, D: { el: [out] } }); F.p.forEach((p, i) => S.push({ say: `Lay ${o(F.mix[i])}.`, D: { el: [out, ...tray.slice(i, i).concat(put.slice(0, i + 1))] } })); S[0].D.el = [out, ...F.p.map((p, i) => { const h = B(p, i, 0, 0, 0), e = ext(h), big = p.pp ? 0.5 : 1; void big; return { ...h, x: i % 2 ? 640 - e[0] * 0.28 : e[0] * 0.28, y: 90 + Math.floor(i / 2) * 170 }; })].slice(0, 1);
      S.push({ say: fin(c, c.words || `${cap(and(F.mix))} fill the ${F.w}.`, c.why || 'The blocks cover all the space. There are no gaps.', c.echo || 'Small shapes make a <b>big</b> shape.'), D: { el: [out, ...put, ...num] } });
      return { kind: 'fill the space', eq: eqA(cap(F.w) + ':', c.v || pl(n, 'block')), steps: S };
    }
    const nm = c.piece || F.b;
    if (ask === 'angle' || ask === 'regular') {
      const V = F.V2, wedge = (id, d0, d1, k) => ({ i: id, t: 'a', x: V[0], y: V[1], R: 58, a0: d0, a1: d1, c: k }), m = c.set === 'three triangles' ? [[150, 210, 'o'], [90, 150, 'g']] : [[150, 210, 'o'], [90, 150, 'g']], w = m.map((q, i) => wedge('w' + i, q[0], q[1], q[2])), t = m.map((q, i) => { const p = up(100, (q[0] + q[1]) / 2); return lab('t' + i, V[0] + p[0], V[1] + p[1], '60°', q[2], 26); });
      if (ask === 'angle') { S.push({ say: `The shape is made of ${n} equal triangles. Angle a is at ${y('this corner')}.`, D: { el: [out, ...put, ring('v', V[0], V[1], 44, 44, { s: C.o[1] })] } }, { say: `Slide the triangles apart. Each corner of the triangle is ${o('60°')}.`, D: { el: [...put.map((e, i) => ({ ...e, x: e.x + (i - (n - 1) / 2) * 60 }))] } }, { say: `Slide them back. ${o('1 corner')} and ${g('1 more corner')} meet at a.`, D: { el: [...put, ...w, ...t] } }, { say: fin(c, `60° + 60° = 120°. Angle a is ${a('120°')}.`, 'Two corners of 60° sit side by side.', '<b>60</b> and <b>60</b> make <b>120</b>.'), D: { el: [...put, { ...wedge('w', 90, 210, 'y') }, lab('ta', V[0] - 78, V[1] + 8, 'a = 120°', 'a', 32)] } }); return { kind: 'corners side by side', eq: eqA('a = 60° + 60° =', '120°'), steps: S }; }
      const Sd = F.out.map((p, i) => { const q = F.out[(i + 1) % 4]; return line('e' + i, `M${f1(p[0])} ${f1(p[1])} L${f1(q[0])} ${f1(q[1])}`, C.o[1], 10); }), wa = [{ i: 'wa', t: 'a', x: F.out[3][0], y: F.out[3][1], R: 60, a0: 30, a1: 90, c: 'g' }, { i: 'wb', t: 'a', x: F.out[0][0], y: F.out[0][1], R: 60, a0: 90, a1: 210, c: 'g' }];
      S.push({ say: `Take ${y('2 equal triangles')}. All their sides are the same length.`, D: { el: put.map((e, i) => ({ ...e, x: e.x + (i ? 70 : -70) })) } }, { say: `Slide them together. This is ${o('a rhombus')}.`, D: { el: put } }, { say: `Trace the 4 sides. ${o('All 4 are equal')}.`, D: { el: [...put, ...Sd] } }, { say: `Look at the corners. ${g('60° and 120°')}: not equal.`, D: { el: [...put, ...Sd, ...wa, lab('l1', F.out[3][0] + 92, F.out[3][1] - 34, '60°', 'g', 26), lab('l2', F.out[0][0] + 62, F.out[0][1] + 62, '120°', 'g', 26)] } });
      S.push({ say: fin(c, c.words || `${a('Irregular')}. The sides are equal but the angles are not.`, 'A regular shape has equal sides and equal angles.', 'Equal sides. <b>Not</b> equal angles.'), D: { el: [...S[3].D.el, lab('irr', 320, 326, 'irregular', 'a', 32)] } }); return { kind: 'equal sides, not regular', eq: eqA('A rhombus is', 'irregular'), steps: S };
    }
    S.push({ say: c.say1 || `Look at the ${y(F.w)}. How many ${plu(nm)} fill it?`, D: { el: [out, ...(n > 4 ? [] : [])] } }, { say: `Lay ${o('1 ' + nm)} in it. Then lay the same block again and again.`, D: { el: [out, ...put] } }, { say: `Count the blocks: ${upto(n).join(', ')}.`, D: { el: [out, ...put, ...num] } });
    if (ask === 'count') S.push({ say: fin(c, `${a(n + ' ' + plu(nm))} fill the ${F.w}.`, 'The blocks cover all the space. There are no gaps.', `<b>${n}</b> ${plu(nm)} make 1 ${F.w}.`), D: { el: [out, ...put, ...num, lab('all', 90, 34, `${n} in all`, 'a', 30)] } });
    else { const u = NUMW[n], sp = put.map((e, i) => ({ ...e, c: i ? 'w' : e.c })); S.push({ say: c.fits || `The same block fits every part. So the ${o(n + ' parts are equal')}.`, D: { el: [out, ...(ask === 'unit' ? sp : put), ...num, lab('d', 90, 60, `${n} equal parts`, 'o', 24)] } }); S.push({ say: fin(c, c.words || `Denominator: ${a(n)}. Shaded: ${a('1')}. That is ${a('1 ' + u)}.`, `The denominator is how many equal parts make the whole.`, `<b>${n}</b> equal parts. Each is <b>1 ${u}</b>.`), D: { el: [out, ...(ask === 'unit' ? sp : put), ...num.map((e, i) => ({ ...e, i: 'f' + i, tx: `1/${n}`, fs: 34 })), lab('d', 90, 60, `${n} equal parts`, 'o', 24)] } }); }
    return { kind: ask === 'count' ? 'fill it and count' : 'equal blocks, equal parts', eq: eqA(ask === 'count' ? `In the ${F.w}:` : c.lb || 'The parts:', c.v || (ask === 'count' ? `${n} ${plu(nm)}` : `1 ${NUMW[n]} each`)), steps: S };
  };
  /* pictures made of blocks: each block goes to its place. p: [name, shape or points, x, y, size, turn, color, where] */
  const R4 = (w, h) => [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], SCENES = {
    house: { w: 'house', p: [['square', 'square', 320, 236, 1.9, 0, 'O', 'at the bottom'], ['triangle', [[0, -96], [118, 0], [-118, 0]], 320, 141, 1, 0, 'R', 'on top']] },
    'block house': { w: 'house', p: [['red block', R4(130, 130), 255, 260, 1, 0, 'R', 'on the left'], ['blue block', R4(130, 130), 385, 260, 1, 0, 'B', 'on the right, next to it'], ['yellow roof', [[0, -120], [150, 0], [-150, 0]], 320, 195, 1, 0, 'Y', 'on top']] },
    dog: { w: 'dog', p: [['rectangle', R4(230, 96), 310, 210, 1, 0, 'T', 'for the body'], ['circle', 'circle', 170, 128, 1.05, 0, 'T', 'for the head'], ['triangles', 'triangle', 124, 52, 0.55, 330, 'V', 'for the ears', [['triangle', 214, 52, 0.55, 30, 'V']]], ['rectangles', R4(28, 90), 226, 302, 1, 0, 'T', 'for the legs', [[R4(28, 90), 392, 302, 1, 0, 'T']]], ['triangle', 'triangle', 460, 164, 0.75, 45, 'Y', 'for the tail']] },
    flower: { w: 'flower', p: [['circle', 'circle', 320, 130, 0.75, 0, 'Y', 'in the middle first'], ['6 triangles', 'triangle', 320, 58, 0.66, 0, 'P', 'around it. Turn each one', upto(5).map(i => { const p = up(72, i * 60); return ['triangle', 320 + p[0], 130 + p[1], 0.66, i * 60, 'P']; })], ['strip', R4(16, 130), 320, 285, 1, 0, 'G', 'for the stem']] },
    boat: { w: 'boat', bg: () => [line('mast', 'M300 50 V262', '#7a4a22', 14)], p: [['trapezoid', 'trapezoid', 320, 296, 2, 180, 'R', 'at the bottom'], ['triangle', 'sail', 368, 154, 1.8, 0, 'Y', 'above the red shape, next to the mast']] },
    tent: { w: 'tent', bg: () => [line('gr', 'M70 318 H570', '#1e7a45', 12)], p: [['triangle', [[0, -230], [170, 0], [-170, 0]], 320, 312, 1, 0, 'O', 'on the ground']] },
    rocket: { w: 'rocket', p: [['rectangle', R4(110, 200), 320, 220, 1, 0, 'S', 'in the middle'], ['triangle', 'triangle', 320, 88, 1.1, 0, 'R', 'on top, with the point up']], wrong: 1 },
    above: { w: 'picture', p: [['square', 'square', 320, 256, 1.6, 0, 'O', 'first'], ['triangle', 'triangle', 320, 108, 1.5, 0, 'G', 'above the square, higher up']] },
    own: { w: 'boat', p: [['trapezoid', 'trapezoid', 320, 290, 2, 180, 'R', 'and turn it. The long side is on top'], ['triangle', 'sail', 350, 140, 1.8, 0, 'Y', 'above it']] },
    bag: 0 };
  J.place = c => {
    const Z = SCENES[c.set]; if (!Z) return null; const bg = Z.bg ? Z.bg() : [], S = [], mk = (id, s, x, yy, k, r, col, o2) => Array.isArray(s) ? { i: id, t: 'p', x, y: yy, r, p: s, c: col, dr: 1, tn: 90, ...o2 } : sh(id, s, x, yy, k, { c: col, r, dr: 1, tn: 90, ...o2 });
    const T = Z.p.map((p, i) => [mk('p' + i, p[1], p[2], p[3], p[4], p[5], p[6])].concat((p[8] || []).map((q, j) => mk(`p${i}_${j}`, q[0], q[1], q[2], q[3], q[4], q[5], { w: 1 })))), hole = T.flat().map(e => ({ ...e, i: 'h' + e.i, c: 'w', s: GR, dash: 1, sw: 4, sh: undefined, dr: undefined, tn: undefined })), n = Z.p.length, tray = T.map((q, i) => q.map((e, j) => ({ ...e, x: i % 2 ? 582 : 58, y: Math.min(312, 70 + Math.floor(i / 2) * 120 + j * 8), r: c.turn && i === n - 1 ? 180 : 0 })));
    const small = (e, i) => { const b = ext(e); return b[0] > 150 || b[1] > 150 ? { ...e, x: i % 2 ? 640 - b[0] / 2 + 40 : b[0] / 2 - 40 } : e; }; void small;
    const shown = i => [...bg, ...hole.filter(h => !T.slice(0, i).flat().some(e => 'h' + e.i === h.i)), ...T.slice(0, i).flat()];
    if (Z.wrong) { const bad = T.flat().map(e => e.i === 'p1' ? { ...e, x: 490, r: 180, y: 88 } : { ...e, x: 490 }), left = T.flat().map(e => ({ ...e, i: 'o' + e.i, x: 160 })), tt = [txt('ta', 160, 344, 'the picture', 24), txt('tb', 490, 344, 'my copy', 24)]; const mv = { ...T.flat()[1], i: 'mv', c: 'L', o: 0.8, x: 160 };
      return { kind: 'compare the copy', eq: eqA('The same?', 'No'), steps: [{ say: 'Look at the picture and the copy. Compare each block.', D: { el: [...left, ...bad, ...tt] } }, { say: `Lift ${o('the top triangle')} from the picture.`, D: { el: [...left, ...bad, ...tt, mv] } }, { say: 'Slide it to the copy. It does not match. The point is up here and down there.', D: { el: [...left, ...bad, ...tt, { ...mv, x: 490 }] } }, { say: `Turn it ${g('a half turn')}. Now it matches the copy.`, D: { el: [...left, ...bad, ...tt, { ...mv, x: 490, r: 180 }] } }, { say: fin(c, `${a('Not the same')}. In the copy the top triangle is turned the wrong way.`, 'The same shape can be turned. The place and the turn must match too.', 'Same shape. <b>Turned</b> the wrong way.'), D: { el: [...left, ...bad, ...tt, ring('g', 490, 88, 150, 140)] } }] }; }
    S.push({ say: c.say1 || `Look at the ${y(Z.w)}. Each dashed shape needs a block.`, D: { el: [...bg, ...hole, ...(n < 4 && c.set !== 'tent' ? tray.map(q => q[0]).filter(e => ext(e)[0] < 140) : [])] } });
    Z.p.forEach((p, i) => S.push({ say: `Put the ${o(p[0])} ${p[7]}.`, D: { el: shown(i + 1) } })); if (S.length < 3) S.splice(1, 0, { say: `It has 3 straight sides. It needs ${o('a triangle')}.`, D: { el: [...bg, ...hole.map(e => ({ ...e, s: C.o[1], sw: 9, dash: undefined, i: 'z' + e.i }))] } });
    while (S.length > 5) { const l = S.splice(S.length - 2, 1)[0]; S[S.length - 1].say = l.say + ' ' + S[S.length - 1].say; }
    S.push({ say: fin(c, c.words || `The ${Z.w} has ${and(Z.p.map(p => a(/s$/.test(p[0]) ? p[0] : an(p[0]))))}.`, c.why || 'Same shapes, same places: the same picture.', c.echo || 'Say each shape. Say its place.'), D: { el: shown(n).map(e => ({ ...e })) } });
    if (JSON.stringify(S[S.length - 1].D) === JSON.stringify(S[S.length - 2].D)) S[S.length - 1].D.el.push(...(c.rings || [n - 1]).map(i => { const e = T[i][0], b = ext(e), P = e.p; const m = P ? [0, 1].map(k => (Math.max(...P.map(q => q[k])) + Math.min(...P.map(q => q[k]))) / 2 * (e.r === 180 ? -1 : 1)) : [0, 0]; return ring('g' + i, e.x + m[0], e.y + m[1], b[0] + 26, b[1] + 26); }));
    return { kind: 'put each block in its place', eq: eqA(cap(Z.w) + ':', c.v || pl(T.flat().length, 'block')), steps: S };
  };
  J.sticks = c => {
    const M = c.make, tot = c.total, S = [], bar = L => [[-L / 2, -6], [L / 2, -6], [L / 2, 6], [-L / 2, 6]], st = (i, x, yy, r, L) => ({ i: 'k' + i, t: 'p', x, y: yy, r, p: bar(L), c: '#e9b97e', s: '#7a5226', sw: 3 }), n = M.length, cw = 640 / n, SL = c.claim ? 150 : 84, per = M.map(z => SIDES(z)), sum = per.reduce((p, q) => p + q, 0); if (tot && sum !== tot) return null;
    const reg = (m, L, cx, cy, r0, g0) => upto(m).map((_, j) => { const ap = L / 2 / Math.tan(Math.PI / m), d = r0 + j * 360 / m, p = up(ap, d); return [cx + p[0], cy + p[1], d]; });
    if (c.balls && n === 1) { const m = per[0], L = 170, q = reg(m, L, 320, 175, 180), ap = L / 2 / Math.sin(Math.PI / m), ball = (j, x, yy) => ({ i: 'b' + j, t: 'c', x, y: yy, R: 17, c: 'O', w: 1 }), at = upto(m).map((_, j) => { const u = up(ap, 180 + 180 / m + j * 360 / m); return [320 + u[0], 175 + u[1]]; }), side = q.map((z, j) => ({ ...st(j, z[0], z[1], z[2], L), w: 1 })), free = upto(m).map((_, j) => ball(j, 580, 60 + j * 62)), on = at.map((z, j) => ball(j, z[0], z[1])), nm = M[0]; if (c.balls !== m) return null;
      return { kind: 'build it with sticks', eq: eqA('We can build:', an(nm)), steps: [{ say: `Count: ${y(pl(m, 'stick'))} and ${y(pl(m, 'ball'))}.`, D: { el: [...upto(m).map((_, j) => ({ ...st(j, 150 + j * 90, 175, 90, L), w: 1 })), ...free] } }, { say: `The sticks are the sides. Use all of them: ${o(pl(m, 'side'))}.`, D: { el: [...side, ...free] } }, { say: `The balls are the corners. Put 1 ball on each corner: ${g(pl(m, 'corner'))}.`, D: { el: [...side, ...on] } }, { say: fin(c, `It is ${a(an(nm))}. Circle ${nm}.`, `${cap(an(nm))} has ${m} sides and ${m} corners.`, `<b>${m}</b> sides, <b>${m}</b> corners: ${nm}.`), D: { el: [...side, ...on] } }] }; }
    if (c.claim) { const all = [0, 1, 2].map(j => reg(4, SL, 320, 170, 180)[j]), heap = upto(c.claim).map((_, j) => st(j, 150 + j * 170, 330, 0, SL));
      S.push({ say: `Joud has ${y(pl(c.claim, 'stick'))}. A square has 4 sides.`, D: { el: heap } }, { say: `Use the sticks for the sides: ${upto(c.claim).join(', ')}. ${o('There is a gap')}.`, D: { el: all.map((p, j) => st(j, p[0], p[1], p[2], SL)) } }, { say: `Get ${g('1 more stick')}. Now it closes.`, D: { el: reg(4, SL, 320, 170, 180).map((p, j) => ({ ...st(j, p[0], p[1], p[2], SL), ...(j > 2 ? { c: 'g' } : {}) })) } }, { say: fin(c, `${a('False')}. A square needs ${a('4 sticks')}, 1 for each side.`, 'A square has 4 sides.', '<b>4</b> sides, <b>4</b> sticks.'), D: { el: [...reg(4, SL, 320, 170, 180).map((p, j) => ({ ...st(j, p[0], p[1], p[2], SL), ...(j > 2 ? { c: 'g' } : {}) })), ...reg(4, SL + 60, 320, 170, 180).map((p, j) => txt('n' + j, p[0], p[1], j + 1, 32))] } }); return { kind: 'build it with sticks', eq: eqA('True or False?', 'False'), steps: S }; }
    const heap = upto(tot).map((_, j) => ({ ...st(j, 66 + (j % 5) * 127, 250 + Math.floor(j / 5) * 34, 0, SL), w: j ? 1 : undefined })); let used = 0, el = heap.slice(); S.push({ say: `We have ${y(tot + ' sticks')}. We make ${n} shapes. This is one way.`, D: { el: heap } });
    M.forEach((z, i) => { const m = per[i], P = reg(m, SL, cw * (i + 0.5), 110, 180); el = el.map((e, j) => j >= used && j < used + m ? { ...st(j, P[j - used][0], P[j - used][1], P[j - used][2], SL), w: j > used ? 1 : undefined } : { ...e }); used += m; S.push({ say: `Use ${o(pl(m, 'stick'))}. It is ${an(z)}: ${m} sides. ${tot - used ? `${tot - used} left.` : 'No sticks left.'}`, D: { el: [...el, ...M.slice(0, i + 1).map((q, j) => txt('t' + j, cw * (j + 0.5), 204, per[j], 32))] } }); });
    S.push({ say: fin(c, `${a(per.join(' + '))} = ${tot}. All ${tot} sticks are used.`, 'Each stick is 1 side.', `${per.join(' + ')} = <b>${tot}</b>.`), D: { el: [...el, ...M.map((q, j) => lab('t' + j, cw * (j + 0.5), 236, per[j], 'a', 34)), ...M.slice(1).map((q, j) => txt('p' + j, cw * (j + 1), 236, '+', 36)), txt('eq', 320, 310, `${per.join(' + ')} = ${tot}`, 40)] } });
    return { kind: 'use all the sticks', eq: eqA('One way:', `${per.join(' + ')} = ${tot}`), steps: S };
  };
  J.lay = c => {
    const S = [], bar = (i, x, yy, r, L, c2) => ({ i, t: 'p', x, y: yy, r, p: [[-L / 2, -8], [L / 2, -8], [L / 2, 8], [-L / 2, 8]], c: c2 || 'k', o: 0.85, dr: 1, tn: 45 });
    if (c.ask === 'curve') { const A1 = line('A', 'M70 190 Q190 30 290 190', INK, 9), B = line('B', 'M370 190 L570 80', INK, 9), t = [txt('la', 180, 240, 'A', 38), txt('lb', 470, 240, 'B', 38)], r = Math.atan2(-110, 200) * 180 / Math.PI;
      return { kind: 'lay a straight stick', eq: eqA('Curved:', 'A'), steps: [{ say: `Take ${y('a straight stick')}.`, D: { el: [A1, B, ...t, bar('b', 320, 310, 0, 228)] } }, { say: `Lay it on B. ${g('It fits')}. B is straight.`, D: { el: [A1, B, ...t, bar('b', 470, 135, r, 228)] } }, { say: `Lay it on A. ${o('The line bends away')}.`, D: { el: [A1, B, ...t, bar('b', 180, 190, 0, 228)] } }, { say: fin(c, `Circle ${a('A')}. It is curved.`, 'A side is always straight. A curve bends.', 'It bends. It is <b>curved</b>.'), D: { el: [A1, B, ...t, ring('g', 180, 160, 260, 230)] } }] }; }
    if (c.ask === 'side') { const q = sh('q', 'square', 320, 165, 2.1, { c: 'O' }), red = line('red', 'M215 270 H425', '#d62828', 14); return { kind: 'is it a side?', eq: eqA('Is the red line a side?', 'Yes'), steps: [{ say: 'Look at the red line on the square.', D: { el: [q, red, bar('b', 540, 60, 0, 190)] } }, { say: `Lay ${y('a straight stick')} on it. ${o('It is straight')}.`, D: { el: [q, red, bar('b', 320, 300, 0, 210)] } }, { say: `It goes from ${g('corner to corner')}.`, D: { el: [q, red, bar('b', 320, 300, 0, 210), { i: 'd1', t: 'c', x: 215, y: 270, R: 13, c: 'g' }, { i: 'd2', t: 'c', x: 425, y: 270, R: 13, c: 'g' }] } }, { say: fin(c, `${a('Yes')}. The red line is a side.`, 'A side is a straight edge from corner to corner.', 'Straight, corner to corner: a <b>side</b>.'), D: { el: [q, red, { i: 'd1', t: 'c', x: 215, y: 270, R: 13, c: 'g' }, { i: 'd2', t: 'c', x: 425, y: 270, R: 13, c: 'g' }, ring('g', 320, 270, 260, 60)] } }] }; }
    if (c.ask === 'flat') { const T = 'M', A2 = { i: 'A', t: 'p', x: 170, y: 150, p: pts('triangle', 1.7), c: 'O', dr: 0 }, P1 = { i: 'P1', t: 'p', x: 0, y: 0, p: [[450, 52], [382, 230], [500, 250]], c: 'O' }, P2 = { i: 'P2', t: 'p', x: 0, y: 0, p: [[450, 52], [500, 250], [548, 190]], c: 'T' }, t = [txt('la', 170, 306, 'A', 38), txt('lb', 465, 306, 'B', 38)], bk = (x, yy, p, w) => ({ i: w, t: 'p', x, y: yy, p, c: 'L', s: BLUE, o: 0.75 }); void T;
      return { kind: 'flat or solid', eq: eqA('2D:', 'A'), steps: [{ say: `Take ${y('a flat paper triangle')}.`, D: { el: [A2, P1, P2, ...t, bk(320, 100, pts('triangle', 0.8), 'b')] } }, { say: `Lay paper on A. ${g('It covers all of it')}. A is flat.`, D: { el: [A2, P1, P2, ...t, bk(170, 150, pts('triangle', 1.7), 'c')] } }, { say: `Lay paper on 1 face of B. ${o('There is another face')}. B is solid.`, D: { el: [A2, P1, P2, ...t, bk(170, 150, pts('triangle', 1.7), 'c'), bk(0, 0, P1.p, 'd'), ring('r', 520, 170, 74, 130, { s: C.o[1] })] } }, { say: fin(c, `Circle ${a('A')}. It is the 2D shape.`, 'A 2D shape is flat. A 3D shape is solid.', 'Flat is <b>2D</b>. Solid is 3D.'), D: { el: [A2, P1, P2, ...t, ring('g', 170, 180, 250, 320)] } }] }; }
    if (c.ask === 'paint') { const P = [[160, 312], [160, 150], [285, 48], [410, 150], [410, 312]], H = poly('h', P, { c: 'O' }), bl = { i: 'pn', t: 'c', x: 408, y: 118, R: 92, ry: 74, c: '#7a8794', s: '#4d5866' }, seg = (i, p, q) => line('e' + i, `M${p[0]} ${p[1]} L${q[0]} ${q[1]}`, C.o[1], 12), vis = [seg(0, [285, 48], [160, 150]), seg(1, [160, 150], [160, 312]), seg(2, [160, 312], [410, 312]), seg(3, [410, 312], [410, 194])], nn = [[205, 78], [124, 232], [285, 340], [446, 252]].map((p, i) => txt('n' + i, p[0], p[1], i + 1, 34)), tri = (o2) => sh('t', 'triangle', 550, 290, 1, { c: 'L', s: BLUE, ...o2 });
      return { kind: 'count what you see', eq: eqA('A triangle?', 'No'), steps: [{ say: 'Paint hides a part. Look at the sides we can see.', D: { el: [H, bl] } }, { say: `Trace each side we see. Count: 1, 2, 3, ${o('4')}.`, D: { el: [H, ...vis, bl, ...nn] } }, { say: `Take a triangle block. It has only ${g('3 sides')}.`, D: { el: [H, ...vis, bl, ...nn, tri()] } }, { say: fin(c, `${a('No')}. I can see ${a('4 sides')}. A triangle has 3.`, 'The paint may hide more sides, but not fewer.', '<b>4</b> sides seen. Not a triangle.'), D: { el: [H, ...vis, bl, ...nn, tri(), txt('t3', 550, 214, '3', 34)] } }] }; }
    return null;
  };
  // the angles of a shape with straight sides, inside, in order
  const angs = P => { const A = P.map((p, i) => { const q = P[(i + P.length - 1) % P.length], r = P[(i + 1) % P.length], u = [q[0] - p[0], q[1] - p[1]], v = [r[0] - p[0], r[1] - p[1]]; return Math.round(Math.acos((u[0] * v[0] + u[1] * v[1]) / Math.hypot(...u) / Math.hypot(...v)) * 180 / Math.PI); }), d = (P.length - 2) * 180 - A.reduce((s, v) => s + v, 0), k = A.findIndex((v, i) => A.filter(q => Math.abs(q - v) < 2).length === 1 && i); if (d && Math.abs(d) < 3 && k >= 0) A[k] += d; return A; };
  const OWN = { 'square and triangle': [[0, 0], [50, -86.6], [100, 0], [100, 100], [0, 100]], 'long rectangle': [[0, 0], [130, 0], [130, 65], [0, 65]], quad: [[0, 0], [90, 0], [130, 80], [0, 80]] };
  J.regular = c => {
    const L = c.items, n = L.length, ac0 = c.ask === 'acute' && n === 4, cw = ac0 ? 320 : 640 / n, let_ = L.some(z => z.l), S = [], cx = i => ac0 ? cw * (i % 2 + 0.5) : cw * (i + 0.5), cy = i => ac0 ? 92 + 184 * Math.floor(i / 2) : 125;
    const E = L.map((z, i) => { let P = OWN[z.n] || SHP[z.n]; const X = P.map(p => p[0]), Y = P.map(p => p[1]), k = Math.min(cw * (ac0 || n < 3 ? 0.8 : 0.68) / (Math.max(...X) - Math.min(...X)), (ac0 ? 122 : 190) / (Math.max(...Y) - Math.min(...Y)), 2), mx = (Math.max(...X) + Math.min(...X)) / 2, my = (Math.max(...Y) + Math.min(...Y)) / 2; P = P.map(p => [cx(i) + (p[0] - mx) * k, cy(i) + (p[1] - my) * k]); return { P, an: angs(P) }; });
    const body = E.map((e, i) => ({ i: 's' + i, t: 'p', x: 0, y: 0, p: e.P, c: colOf(L[i]) === 'T' ? 'O' : colOf(L[i]) })), pale = body.map(e => ({ ...e, c: 'b' })), lb = let_ ? L.map((z, i) => txt('l' + i, cx(i) - cw * 0.43, ac0 ? cy(i) - 60 : 28, z.l, 34)) : [];
    const on = [], pi = []; E.forEach((e, i) => e.P.forEach((p, j) => { const q = e.P[(j + 1) % e.P.length], D = Math.hypot(q[0] - p[0], q[1] - p[1]), w = Math.min(1, cw * 0.8 / D), id = `k${i}_${j}`, bx = v => [[-v / 2, -5], [v / 2, -5], [v / 2, 5], [-v / 2, 5]]; on.push({ i: id, t: 'p', x: (p[0] + q[0]) / 2, y: (p[1] + q[1]) / 2, r: Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI, p: bx(D), c: 'o', sw: 2, w: j ? 1 : undefined }); pi.push({ i: id, t: 'p', x: cx(i) - cw * 0.4 + D * w / 2, y: 350 - j * 17, r: 0, p: bx(D * w), c: 'o', sw: 2, w: on.length > 1 ? 1 : undefined }); }));
    const eqs = E.map((e, i) => { const l = e.P.map((p, j) => { const q = e.P[(j + 1) % e.P.length]; return Math.hypot(q[0] - p[0], q[1] - p[1]); }); return Math.max(...l) / Math.min(...l) < 1.03; }), eqn = E.map(e => Math.max(...e.an) - Math.min(...e.an) < 3), al = E.flatMap((e, i) => e.P.map((p, j) => { const c0 = [cx(i), cy(i)], m = [e.P.reduce((s, q) => s + q[0], 0) / e.P.length, e.P.reduce((s, q) => s + q[1], 0) / e.P.length]; void c0; const d = Math.hypot(m[0] - p[0], m[1] - p[1]), v = 34 / d; return txt(`d${i}_${j}`, p[0] + (m[0] - p[0]) * v, p[1] + (m[1] - p[1]) * v, e.an[j] + '°', ac0 ? e.P.length > 4 ? 19 : 24 : n > 2 ? 20 : 24, C.g[1], { w: j ? 1 : undefined }); }));
    const reg = eqs.map((v, i) => v && eqn[i]), nm = i => let_ ? L[i].l : 'the shape', ty = i => reg[i] ? 'regular' : 'irregular', tg = c2 => L.map((z, i) => lab('r' + i, cx(i), 262, ty(i), 'a', n > 2 ? 22 : 28));
    if (c.ask === 'acute') { const ac = E.map(e => e.an.some(v => v < 89)); const par = c.par; const hit = L.map((z, i) => i).filter(i => ac[i]); S.push({ say: 'An acute angle is smaller than a square corner. Look at every corner.', D: { el: [...body, ...lb] } }, { say: `Write the size of each corner. ${g('Less than 90° is acute')}.`, D: { el: [...pale, ...lb, ...al] } }, { say: `${and(hit.map(nm))} have ${o('acute angles')}.`, D: { el: [...pale, ...lb, ...al.map(e => parseInt(e.tx) < 89 ? { ...e, c: '#c02626', fs: 28 } : e), ...hit.map(i => ring('g' + i, cx(i), cy(i) + 2, cw - 10, 178))] } }); const pr = L.map((z, i) => i).filter(i => (par || []).includes(L[i].l)); S.push({ say: `Now slide ${o('one side')} across. If it matches the other side, they are parallel.`, D: { el: [...pale, ...lb, ...pr.map((i, j) => { const e = E[i].P; return line('u' + i, `M${f1(e[0][0])} ${f1(e[0][1])} L${f1(e[1][0])} ${f1(e[1][1])}`, C.o[1], 10); }), ...pr.map(i => { const e = E[i].P; return line('v' + i, `M${f1(e[2][0])} ${f1(e[2][1])} L${f1(e[3][0])} ${f1(e[3][1])}`, C.o[1], 10); })] } }); S.push({ say: fin(c, `Acute: ${a(and(hit.map(nm)))}. Parallel lines: ${a(and(pr.map(nm)))}.`, 'Parallel lines are always the same distance apart.', 'Acute: small corner. Parallel: never meet.'), D: { el: [...S[3].D.el, ...hit.map(i => ring('g' + i, cx(i), cy(i) + 2, cw - 10, 178)), ...pr.map(i => ({ i: 'bx' + i, t: 'p', x: cx(i), y: cy(i) + (E[i].P[0][1] + E[i].P[2][1]) / 2 - cy(i), c: 'w', s: C.o[1], p: R4(112, 40), lb: 'parallel', fs: 23, sw: 4 }))] } }); return { kind: 'corners and parallel sides', eq: eqA('Acute; parallel:', `${hit.map(nm).join(', ')}; ${pr.map(nm).join(', ')}`), steps: S }; }
    S.push({ say: c.say1 || (n > 1 ? 'Regular means equal sides and equal angles. Check the sides first.' : 'Is the shape regular? Check the sides, then the angles.'), D: { el: [...body, ...lb] } }, { say: `Lay ${o('a stick')} on every side.`, D: { el: [...pale, ...lb, ...on] } }, { say: `Line up the sticks. ${n > 1 ? `Equal: ${eqs.some(v => v) ? and(eqs.map((v, i) => v ? nm(i) : 0).filter(Boolean)) : 'none'}.` : eqs[0] ? `${o('All the sides are equal')}.` : `${o('The sides are not equal')}.`}`, D: { el: [...body, ...lb, ...pi] } }, { say: `Now the angles. ${n > 1 ? 'Are they equal?' : g(eqn[0] ? `All are ${E[0].an[0]}°` : 'They are not all equal') + '.'}`, D: { el: [...pale, ...lb, ...pi, ...al] } });
    const hit = L.map((z, i) => i).filter(i => reg[i]); S.push({ say: fin(c, c.ask === 'which' ? `Circle ${a(and(hit.map(nm)))}. All its sides and all its angles are equal.` : n > 1 ? L.map((z, i) => `${nm(i)} is ${a(ty(i))}`).join('. ') + '.' : reg[0] ? `${a('Regular')}. All the sides are equal and all the angles are equal.` : eqs[0] ? `${a('Irregular')}. The sides are equal but the angles are not.` : `${a('Irregular')}. The sides are not all equal.`, 'Regular needs both: equal sides and equal angles.', 'Equal sides <b>and</b> equal angles: regular.'), D: { el: [...pale, ...lb, ...pi, ...al, ...(c.ask === 'which' ? hit.map(i => ring('g' + i, cx(i), 180, cw - 10, 350)) : tg())] } });
    return { kind: 'regular or irregular', eq: eqA(c.ask === 'which' ? 'Regular:' : n > 1 ? 'The names:' : 'The shape is', c.ask === 'which' ? and(hit.map(nm)) : L.map((z, i) => (n > 1 ? nm(i) + ' ' : '') + ty(i)).join(', ')), steps: S };
  };
})();
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, NS, P2S, HELPBTN, elC, size } = TK.util;
  if (!document.getElementById('tk-css-patternblocks')) {
    const st = document.createElement('style'); st.id = 'tk-css-patternblocks';
    st.textContent = '.wyt .pbk-cnt { fill: var(--plate, #fff); stroke: var(--line); stroke-width: 2; cursor: pointer; }';
    document.head.appendChild(st);
  }
  // the blocks' mat is smaller than the tangram's (its pieces are smaller): the blocks draw bigger in the same room
  const PAL = 150, S60 = 64, h3 = Math.sqrt(3) / 2;
  const dims = s => s.set === 'tangram' ? { W: 900, H: 600 } : { W: 620, H: 440 };
  const T2 = () => window.AwsajTools2 || {};
  const lib = s => (s.set === 'tangram' ? T2().TANGRAM : T2().BLOCKS) || {};
  const regPoly = (n, sd) => { const R0 = sd / (2 * Math.sin(Math.PI / n)); return Array.from({ length: n }, (_, i) => [R0 * Math.cos(i * 2 * Math.PI / n), R0 * Math.sin(i * 2 * Math.PI / n)]); };
  const cent = p => { const n = p.length, mx = p.reduce((a, q) => a + q[0], 0) / n, my = p.reduce((a, q) => a + q[1], 0) / n; return p.map(q => [q[0] - mx, q[1] - my]); };
  const ptsOf = (s, p) => { const a = p.rot * Math.PI / 180, c = Math.cos(a), sn = Math.sin(a); return (lib(s)[p.k] || { pts: [] }).pts.map(([x, y]) => { x = p.flip ? -x : x; return [p.x + x * c - y * sn, p.y + x * sn + y * c]; }); };
  const P = pts => pts.map(q => q[0].toFixed(1) + ',' + q[1].toFixed(1)).join(' ');
  const nameOf = k => k.replace(/ 2$/, '');
  const many = (n, w) => `${n} ${n === 1 ? w : /s$/.test(w) ? w + 'es' : w + 's'}`;
  const OUTS = [['', 'None'], ['hexagon', 'Hexagon'], ['triangle', 'Big triangle'], ['square', 'Square'], ['rectangle', 'Rectangle']];
  /* ---------------- Show me (Tim, 22 Dec): the blocks' shapes, or the shapes the problem's words and answer name, go to the
     steps of Know your shapes (window.AwsajShapeShow.planFor) */
  const SM = window.AwsajSM, KEYN = { rhombus: 'rhombus', 'blue rhombus': 'rhombus', 'tan rhombus': 'rhombus', trapezoid: 'trapezium', 'big triangle': 'triangle', 'big triangle 2': 'triangle', 'small triangle': 'triangle', 'small triangle 2': 'triangle', parallelogram: 'parallelogram' }, BYN = { 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' };
  // the shapes to show: named by the problem first, then the blocks set up; one of three when the problem says "circle the ..."
  function shapesFor(I, keys, out) {
    const S = window.AwsajShapeShow, Q = I.low, A = SM.lower(I.answer || ''), B = keys.map(k => KEYN[k] || k), nm = t => S.namesIn(t).map(x => x.k), mk = a => a.map(n => ({ n, reg: true, rot: 0 }));
    if (/shaded|denominator/.test(Q) && out === 'hexagon') return mk(['hexagon']);
    if (/not regular/.test(Q) && B.includes('rhombus')) return mk(['rhombus']);
    if (/called|name of this|names this/.test(Q)) { const h = nm(I.exact ? A : SM.lower(I.how.slice(-1)[0] || '')); if (h.length === 1) return mk(h); }
    if (/^(trace each side|circle each vertex)/.test(Q)) { const h = [...new Set(nm(A.split('. ')[0]))]; if (h.length > 2) return mk(h); }
    if (/upside down/.test(Q)) return [{ n: B[0], reg: true, rot: 180 }, { n: B[0], reg: true, rot: 0 }];
    if (/^(circle|which shape is|find) (the|a)? ?(\w+|shape with \d (sides|corners))\b|which shape/.test(Q) && S.nLet(I) < 4) {
      const m = Q.match(/(\d) (sides|corners|vertices)/), t = m ? BYN[m[1]] : nm(Q)[0]; if (!t) return mk(B); const o = [...new Set(B.concat('triangle', 'square', 'circle'))].filter(n => n !== t && !(t === 'rectangle' && n === 'square')).slice(0, 2), at = /left|1st/.test(A) ? 0 : /right|3rd/.test(A) ? 2 : 1; o.splice(at, 0, t); return mk(o);
    }
    const m = A.match(/(?:it|this shape) has (\d) sides|^\W*(\d) (?:sides|vertices)/), t = nm(A), q = nm(Q);
    if (m && /says|agree|yes ?no/.test(Q) && BYN[m[1] || m[2]]) return mk([BYN[m[1] || m[2]]]);
    if (/make the|pieces|bigger/.test(Q)) return mk(B);
    if (/how many|count the|has (sides|vertices)/.test(Q) && q.length && !/ in the /.test(Q)) return mk(q);
    return mk(B.length ? B : out ? [out] : []);
  }
  function plan(ctx, P) { const S = window.AwsajShapeShow; if (!S || !SM) return null; const I = S.infoOf(P), s = JSON.parse(ctx.start || JSON.stringify(ctx.s)); const L = shapesFor(I, s.pc.map(p => p.k), s.outline); if (s.outline === 'hexagon' && /pieces/.test(I.low)) L.push({ n: 'hexagon', reg: true, rot: 0 }); return S.planFor(L, I); }

  const def = {
    key: 'patternblocks', title: 'Pattern blocks', icon: '⬢', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-patternblocks',
    winW: (ctx, AW) => Math.min(AW * 0.6, 880),
    init(cfg, ctx) {
      const s = { set: cfg.set === 'tangram' || (ctx.key === 'tangram' && cfg.set !== 'blocks') ? 'tangram' : 'blocks', outline: ['hexagon', 'triangle', 'square', 'rectangle'].includes(cfg.outline) ? cfg.outline : '', big: !!cfg.big, pc: [], nid: 0, cnt: 0, rev: cfg.hideCount ? {} : { n: true } };
      const L = lib(s), tg = s.set === 'tangram', TP = [[130, 120], [400, 120], [590, 150], [90, 420], [240, 420], [390, 420], [590, 430]];
      (Array.isArray(cfg.pieces) ? cfg.pieces : tg ? Object.keys(L) : []).forEach((p, i) => { const k = typeof p === 'string' ? p : p && p.k; if (!L[k]) return; s.pc.push({ id: s.nid++, k, x: tg ? PAL + (TP[i] || [200, 300])[0] : PAL + 70 + (i % 4) * 110, y: tg ? (TP[i] || [200, 300])[1] : [90, 370, 230][Math.floor(i / 4) % 3], rot: (p && p.rot) || 0, flip: false }); });
      // an outline the blocks set up cannot fill (a triangle in a square, a square in a hexagon) is left out
      if (s.outline && !tg && s.pc.length && (/square|rect/.test(s.outline) ? !s.pc.some(p => p.k === 'square') : s.pc.every(p => p.k === 'square'))) s.outline = '';
      return s;
    },
    fix(ctx) { ctx.s.cnt = ctx.s.cnt || 0; },
    // how many blocks is on the mat (top right, a "?" when hidden): no readings row, so the picture keeps its room
    read: () => [],
    pick(ctx) { const i = ctx.sel && ctx.sel.pc; return Number.isInteger(i) && ctx.s.pc[i] ? i : -1; },
    controls(ctx) {
      const s = ctx.s, i = this.pick(ctx), p = i >= 0 ? s.pc[i] : null, st = s.set === 'tangram' ? 45 : 30, tg = s.set === 'tangram', on = ctx.shown('n');
      return [
        p ? { t: 'btn', k: 'turn', label: `Turn it ${st}°`, html: 'Turn', ic: 'turn', pri: true, run: () => { ctx.sel = { pc: i }; this.turn(s, i, st); } } : null,
        p && tg ? { t: 'btn', k: 'flip', label: 'Flip it over', html: 'Flip', ic: 'next', run: () => { ctx.sel = { pc: i }; p.flip = !p.flip; this.snap(s, i); } } : null,
        p && !tg ? { t: 'btn', k: 'copy', label: 'Copy it', html: 'Copy', ic: 'plus', dis: s.pc.length >= 40, why: 'Up to 40 blocks', run: () => { const id = 'b' + p.id; s.pc.push(Object.assign({}, p, { id: s.nid++, x: Math.min(p.x + 40, dims(s).W - 30), y: Math.min(p.y + 40, dims(s).H - 30) })); if (s.col[id]) s.col['b' + (s.nid - 1)] = s.col[id]; s.cnt = 0; ctx.sel = { pc: s.pc.length - 1 }; } } : null,
        p ? { t: 'btn', k: 'take', label: 'Take it away', html: 'Take away', ic: 'trash', run: () => { s.pc.splice(i, 1); delete s.col['b' + p.id]; s.cnt = 0; ctx.sel = null; } } : null,
        { t: 'seg', k: 'set', label: 'Blocks or tangram', val: s.set, opt: true, opts: [['blocks', 'Blocks'], ['tangram', 'Tangram']], pick: v => { Object.assign(s, this.init({ set: v, outline: s.outline, big: s.big, hideCount: !on }, ctx)); s.col = {}; ctx.sel = null; } },
        { t: 'seg', k: 'out', label: 'A shape to fill', val: s.outline, opt: true, opts: OUTS, pick: v => { s.outline = v; } },
        s.outline ? { t: 'btn', k: 'big', label: 'Bigger outline', ic: 'plus', opt: true, on: s.big, run: () => { s.big = !s.big; } } : null,
        on ? { t: 'btn', k: 'hide', label: 'Hide how many (?)', ic: 'eyeoff', opt: true, run: () => { s.rev.n = false; s.all = false; } }
          : { t: 'btn', k: 'hide', label: 'Show how many', ic: 'eye', opt: true, run: () => { s.rev.n = true; } },
        { t: 'btn', k: 'clear', label: 'Clear the mat', ic: 'trash', opt: true, dis: !s.pc.length, why: 'The mat is empty', run: () => { s.pc = []; s.cnt = 0; Object.keys(s.col).forEach(c => { if (c[0] === 'b') delete s.col[c]; }); ctx.sel = null; } },
      ];
    },
    // what the model shows (tools_touch_test): how many blocks (when shown), the count numbers on the blocks
    shows(ctx) { const s = ctx.s, out = []; if (ctx.shown('n')) out.push(String(s.pc.length)); for (let i = 0; i < Math.min(s.cnt, s.pc.length); i++) out.push(String(i + 1)); return out; },
    // how many blocks is the problem's answer (not a number it gives): it is a "?" until shown
    hideAnswer(cfg, A) { if (Array.isArray(cfg.pieces) && A.hit(cfg.pieces.length)) cfg.hideCount = true; return cfg; },
    // Show steps: a number on each block as it is counted (a block a step, a few when there are many), each lit, with the
    // count so far; the last step is how many
    steps(ctx) {
      const s = ctx.s, n = s.pc.length;
      if (!n) return [{ say: 'There are no blocks on the mat', run: S => { S.rev.n = true; } }];
      const per = Math.ceil(n / 10), L = [], kinds = [...new Set(s.pc.map(p => nameOf(p.k)))], w = s.set === 'tangram' ? 'piece' : 'block';
      for (let a = 0; a < n; a += per) {
        const b = Math.min(n, a + per), m = b - a, nm = m === 1 ? `${w[0].toUpperCase() + w.slice(1)} ${b}: ${nameOf(s.pc[a].k)}` : `${w[0].toUpperCase() + w.slice(1)}s ${a + 1} to ${b}`;
        const hi = []; for (let i = a; i < b; i++) hi.push(`[data-pc="${i}"] > polygon`);
        L.push({ say: `${nm}. ` + (a ? `${a} + ${m} = ${b}` : `${b}`), hi, run: S => { S.cnt = b; } });
      }
      const last = L[L.length - 1];
      last.say += `. ` + (kinds.length === 1 ? many(n, kinds[0]) : many(n, w)) + (s.outline && kinds.length === 1 ? ' on the mat' : '');
      last.run = S => { S.cnt = n; S.rev.n = true; };
      return L;
    },
    summary: ctx => { const s = ctx.s, n = {}; s.pc.forEach(p => { n[nameOf(p.k)] = (n[nameOf(p.k)] || 0) + 1; }); return { set: s.set, outline: s.outline, count: s.pc.length, kinds: n, pieces: s.pc.map(p => ({ k: p.k, x: Math.round(p.x), y: Math.round(p.y), rot: p.rot, flip: p.flip })), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    outlinePts(s) {
      const o = s.outline; if (!o) return null; const { W, H } = dims(s), cx = PAL + (W - PAL) / 2, cy = H / 2, k = s.big ? 2 : 1;
      if (o === 'hexagon') return regPoly(6, S60 * k).map(([x, y]) => [cx + x, cy + y]);
      if (o === 'triangle') return cent([[0, 0], [2 * k * S60, 0], [k * S60, -2 * k * h3 * S60]]).map(([x, y]) => [cx + x, cy + y]);
      if (o === 'square') { const q = s.set === 'tangram' ? 260 : 2 * k * S60; return [[cx - q / 2, cy - q / 2], [cx + q / 2, cy - q / 2], [cx + q / 2, cy + q / 2], [cx - q / 2, cy + q / 2]]; }
      return [[cx - 2 * k * S60, cy - k * S60 / 2], [cx + 2 * k * S60, cy - k * S60 / 2], [cx + 2 * k * S60, cy + k * S60 / 2], [cx - 2 * k * S60, cy + k * S60 / 2]];
    },
    demo(ctx, P) { const p = plan(ctx, P); return p ? SM.demo(ctx, p) : null; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return window.AwsajShapeShow.draw(ctx, ctx.s.dm);
      const { s, v } = ctx, { W, H } = dims(s), sel = ctx.sel || {}, L = lib(s), keys = Object.keys(L), sc = s.set === 'tangram' ? 0.34 : 0.62, dy = (H - 20) / keys.length;
      let g = `<rect class="pb-tray" x="0" y="0" width="${PAL}" height="${H}"/>`;
      keys.forEach((k, i) => { const pts = L[k].pts.map(([x, y]) => [PAL / 2 + x * sc, 10 + dy * (i + 0.5) + y * sc]); g += `<g data-tray="${esc(k)}"><rect class="w3-hit" x="4" y="${10 + dy * i}" width="${PAL - 8}" height="${dy}" rx="10"/><polygon class="pb-b" points="${P(pts)}" style="fill:${s.col['t' + k] || L[k].fill}"/></g>`; });
      const op = this.outlinePts(s); if (op) g += `<polygon class="pb-out" points="${P(op)}"/>`;
      s.pc.forEach((p, i) => { g += `<g data-pc="${i}"><polygon class="pb-b${sel.pc === i ? ' hi' : ''}" points="${P(ptsOf(s, p))}" style="fill:${s.col['b' + p.id] || s.col['t' + p.k] || (L[p.k] || {}).fill}"/></g>`; });
      // the count numbers (Show steps): one on each block counted so far
      s.pc.slice(0, s.cnt).forEach((p, i) => { g += `<g pointer-events="none"><circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="20" fill="#1f2a37" stroke="#fff" stroke-width="3"/><text x="${p.x.toFixed(1)}" y="${(p.y + 1).toFixed(1)}" font-size="26" font-weight="700" fill="#fff" text-anchor="middle" dominant-baseline="middle">${i + 1}</text></g>`; });
      if (sel.pc != null && s.pc[sel.pc]) { const p = s.pc[sel.pc], top = Math.min(...ptsOf(s, p).map(q => q[1])); g += `<g data-turn="${sel.pc}"><line class="pb-tl" x1="${p.x}" y1="${p.y}" x2="${p.x}" y2="${Math.max(24, top - 34)}"/><circle class="w3-hit" cx="${p.x}" cy="${Math.max(24, top - 34)}" r="30"/><circle class="w3-grip" cx="${p.x}" cy="${Math.max(24, top - 34)}" r="16"/></g>`; }
      // how many blocks, top right of the mat: a "?" box until shown (tap it)
      const on = ctx.shown('n'), word = s.set === 'tangram' ? 'Pieces' : 'Blocks', cw = 150;
      g += `<g data-q="n" aria-label="${word}: ${on ? s.pc.length : 'hidden, tap to show'}"><rect class="${on ? 'pbk-cnt' : 'qbox'}" x="${W - cw - 10}" y="10" width="${cw}" height="50" rx="12"/>` +
        `<text class="w3-mut" x="${W - cw + 2}" y="36" font-size="22" dominant-baseline="middle" pointer-events="none">${word}</text>` +
        `<text class="${on ? 'w3-ink' : 'qtxt'}" x="${W - 40}" y="37" font-size="30" font-weight="700" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${on ? s.pc.length : '?'}</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.set === 'tangram' ? 'Tangram' : 'Pattern blocks'}">${g}</svg>`;
      size(ctx, W, H);
    },
    snap(s, i) {
      const p = s.pc[i], mine = ptsOf(s, p), others = [].concat(...s.pc.map((q, j) => j === i ? [] : ptsOf(s, q)), this.outlinePts(s) || []);
      let best = null, bd = 18; mine.forEach(a => others.forEach(o => { const d = Math.hypot(a[0] - o[0], a[1] - o[1]); if (d < bd) { bd = d; best = [o[0] - a[0], o[1] - a[1]]; } }));
      if (best) { p.x += best[0]; p.y += best[1]; }
    },
    turn(s, i, d) { const p = s.pc[i]; p.rot = ((p.rot + d) % 360 + 360) % 360; this.snap(s, i); },
    add(ctx, k) { const s = ctx.s, { W, H } = dims(s); if (s.pc.length >= 40) { ctx.toast('Up to 40 blocks'); return false; } s.pc.push({ id: s.nid++, k, x: PAL + 70 + (s.pc.length % 4) * Math.round((W - PAL - 140) / 3), y: [90, H - 70, H / 2][Math.floor(s.pc.length / 4) % 3], rot: 0, flip: false }); s.cnt = 0; this.snap(s, s.pc.length - 1); return s.pc.length - 1; },
    parts: '[data-pc], [data-tray], [data-q]',
    partLabel: (ctx, el) => el.dataset.q ? 'How many' : el.dataset.pc != null ? 'A ' + nameOf(ctx.s.pc[+el.dataset.pc].k) : 'A ' + nameOf(el.dataset.tray) + ' in the tray',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-pc]'); if (g && ctx.s.pc[+g.dataset.pc]) return 'b' + ctx.s.pc[+g.dataset.pc].id; const t = el.closest && el.closest('.wyt [data-tray]'); return t ? 't' + t.dataset.tray : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(b\d+|t[a-z 2]+)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a tray block = add one; a block = pick it (the picked one again = turn it); the count
    // = show or hide how many
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'), pc = el.closest && el.closest('[data-pc]'), tr = el.closest && el.closest('[data-tray]');
      if (q) { const on = ctx.shown('n'); return ctx.act(() => { s.rev.n = !on; if (on) s.all = false; }); }
      if (pc) {
        const i = +pc.dataset.pc;
        if (this.pick(ctx) === i) return ctx.act(() => { ctx.sel = { pc: i }; this.turn(s, i, s.set === 'tangram' ? 45 : 30); });
        ctx.sel = { pc: i }; return ctx.draw();
      }
      if (tr) {
        const k = tr.dataset.tray;
        if (s.set === 'tangram' && s.pc.some(p => p.k === k)) { ctx.sel = { pc: s.pc.findIndex(p => p.k === k) }; ctx.toast('A tangram has one of each piece'); return ctx.draw(); }
        return ctx.act(() => { const i = this.add(ctx, k); if (i === false) return false; ctx.sel = { pc: i }; });
      }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => {
          const s = ctx.s, t = el.closest && el.closest('[data-turn]'); if (t) return { turn: +t.dataset.turn };
          const tr = el.closest && el.closest('[data-tray]'); if (tr) return { k: tr.dataset.tray };
          const g = el.closest && el.closest('[data-pc]'); if (g) { const i = +g.dataset.pc; return { i, dx: p[0] - s.pc[i].x, dy: p[1] - s.pc[i].y }; }
          return null;
        },
        move: (ref, p) => {
          const s = ctx.s, { W, H } = dims(s);
          if (ref.turn != null) { const q = s.pc[ref.turn], st = s.set === 'tangram' ? 45 : 30, a = Math.atan2(p[0] - q.x, q.y - p[1]) * 180 / Math.PI; q.rot = ((Math.round(a / st) * st) % 360 + 360) % 360; ctx.sel = { pc: ref.turn }; return; }
          if (ref.k != null && ref.i == null) { if (s.set === 'tangram' && s.pc.some(q => q.k === ref.k)) { ref.i = s.pc.findIndex(q => q.k === ref.k); } else { ref.i = this.add(ctx, ref.k); if (ref.i === false) { ref.i = null; return; } } ref.dx = 0; ref.dy = 0; }
          if (ref.i == null) return;
          const q = s.pc[ref.i]; q.x = clamp(p[0] - ref.dx, 10, W - 10); q.y = clamp(p[1] - ref.dy, 10, H - 10); ctx.sel = { pc: ref.i };
        },
        end: (ref, p) => {
          const s = ctx.s;
          if (ref.turn != null) { this.snap(s, ref.turn); return; }
          if (ref.i == null) return;
          if (p[0] < PAL) { const [q] = s.pc.splice(ref.i, 1); delete s.col['b' + q.id]; s.cnt = 0; ctx.sel = null; return; }
          this.snap(s, ref.i); ctx.sel = { pc: ref.i };
        },
      });
    },
    trayC(ctx, k) { const s = ctx.s, keys = Object.keys(lib(s)), i = Math.max(0, keys.indexOf(k)), dy = (dims(s).H - 20) / keys.length; return P2S(ctx, PAL / 2, 10 + dy * (i + 0.5)); },
    pcC(ctx, i) { const p = ctx.s.pc[i], { W, H } = dims(ctx.s); return p ? P2S(ctx, p.x, p.y) : P2S(ctx, (PAL + W) / 2, H / 2); },
    help: [
      { demo: 'drag', say: 'Drag a block from the tray onto the mat. Or tap it in the tray.', show: ctx => { const { W, H } = dims(ctx.s); return { pts: [def.trayC(ctx, Object.keys(lib(ctx.s))[0]), P2S(ctx, (PAL + W) / 2, H / 2)] }; } },
      { demo: 'drag', say: 'Drag a block to move it. Corners snap together.', show: ctx => { const { W, H } = dims(ctx.s); return { pts: [def.pcC(ctx, 0), P2S(ctx, W * 0.7, H * 0.45)] }; } },
      { demo: 'tap', say: 'Tap a block, then Turn, Copy or Take away under the mat.', show: ctx => ({ tap: true, pts: [def.pcC(ctx, ctx.s.pc.length - 1)] }) },
      { demo: 'tap', say: 'The gear has a shape to fill and the tangram.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Fill the hexagon in different ways: 2 trapezoids, 3 rhombuses, 6 triangles. "How many triangles make a hexagon?"',
      'Tangram (in the gear): make the square, then a picture; turn and flip the picked piece with the buttons under the mat.',
      'Drag a block back onto the tray to take it away.'],
    coach: [{ at: ctx => { const p = def.trayC(ctx, Object.keys(lib(ctx.s))[0]); return p && { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 }; }, say: 'Drag a block onto the mat, or tap it.', side: 'right' }, HELPBTN],
  };
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);
  if (window.AwsajTap) window.AwsajTap.wrap(def, window.AwsajTurnShape);      // Try it by hand (tk/shapes2d.js)
  TK.define(def);
})();
