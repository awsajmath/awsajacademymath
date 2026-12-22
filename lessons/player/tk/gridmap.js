/* Kit tool: gridmap (Grid map moves; key coordgrid = the same tool as a coordinate grid). Set-up keys as before:
   { k: 'gridmap', size | cols, rows, start: [x, y], face: 'up' | 'right' ..., mode: 'arrows' | 'turns', coords: true (points on
   the lines, x and y axes), char: 'bot' | 'arrow' | 'teddy' | 'car' | ... | 'none', items: [[x, y, 'star']], goal: [x, y],
   route: '5 left, 2 down', hide: true (the moves and where it ends up are ? until shown), hidePos: true (where it ends up
   is ?), toPlot: [[x, y]], plot: true, obstacles } and { k: 'coordgrid', xmax, ymax, points: [[2, 1, 'X']], plot: true (the
   points are hidden: plot them) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a square (or point) = the character goes there, one square
   at a time (its path is drawn; with Turns it turns to face each way first); drag the character square by square; with no
   character (coordinates), tap a point = plot it (tap it again = take it away). Under the picture: the moves, where it is
   and the route (each a "?" to show when hidden); Moves: Back 1 move; Turns: Forward 1, Turn left, Turn right. Behind the
   gear: Moves | Turns, Follow the route, Back to the start (Back 1 move with Turns); with no character: Show the points,
   Take every point away. Show steps: the route one part at a time (or the points to plot, one at a time). */
/* Grid map: the set-up field job (Tim, 22 Dec), drawn by window.AwsajJobs (tk/position.js).
     map   { items: [[x, y, 'house', label?]], cols, rows (y = 0 at the bottom), road: y | [[x, y], ...], ask: 'route' | 'find' | 'put', path: [names], find, near, side: 'next to' | 'above' | ..., extra }
     same  { map: items, models: [items, ...], cols, rows, ask: 'which' | 'fix' }    each thing on the map is looked up on the model
     turn  { face, to: 'L' | 'R', half, thing: 'arrow' | 'car', claim }              a thing turns next to a clock
     slide { pts: [[x, y]], by: [right, up], x0, x1, y0, y1, to: true, claim }       a shape slides on the axes: 1 corner first, then all
     higher { items: [[side, height, name]] }                                        which one is further up? */
(function () {
  'use strict';
  const A = window.AwsajJobs; if (!A) return;
  const { J, K } = A, { sh, txt, lab, line, ring, pic, up, cap, an, pl, upto, and, eqA, fin, C, INK, BLUE, y, o, g, a } = K, f1 = v => (+v).toFixed(1), GR = '#7b8896', PLUR = /(ducks|palms|trees|sheep|swings)$/;
  const NM = { grandma: "Grandma's house", palm: 'palm tree', palms: 'palm trees', x: 'X', hen: 'hen', park: 'park' }, nm = n => NM[n] || n, the = n => n === 'grandma' ? nm(n) : `the ${nm(n)}`, isare = n => PLUR.test(n) ? 'are' : 'is';
  function field(c, L, x0, y0, w, h, id, o2 = {}) { const cw = w / c.cols, ch = h / c.rows, z = Math.min(cw, ch) * (c.z || o2.z || 0.9), X = v => x0 + (v + 0.5) * cw, Y = v => y0 + h - (v + 0.5) * ch, el = [{ i: id + 'bg', t: 'p', x: x0 + w / 2, y: y0 + h / 2, c: o2.bg || '#e3f1da', s: INK, sw: 4, p: [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]] }]; if (c.road != null) { const P = Array.isArray(c.road) ? c.road : [[-0.5, c.road], [c.cols - 0.5, c.road]]; el.push(line(id + 'rd', P.map((p, i) => `${i ? 'L' : 'M'}${f1(X(p[0]))} ${f1(Y(p[1]))}`).join(''), '#9aa6b1', ch * 0.42, { w: 1 }), line(id + 'rc', P.map((p, i) => `${i ? 'L' : 'M'}${f1(X(p[0]))} ${f1(Y(p[1]))}`).join(''), '#ffffff', 4, { dash: 1, w: 1 })); } return { el, X, Y, z, cw, ch, put: q => pic(id + q[2] + (q[3] || ''), q[2], X(q[0]), Y(q[1]), z, { w: 1 }) }; }
  J.map = c => {
    const L = c.items, ask = c.ask || 'route', F = field(c, L, 8, 8, 624, 344, 'm'), P = L.map(F.put), at = n => L.find(q => q[2] === n), S = [], R = (n, i, col) => { const q = at(n), z = F.z + 8; return ring(i, F.X(q[0]), F.Y(q[1]), z, z, col ? { s: col } : {}); }, name = (n, i, k) => { const q = at(n); return lab(i, F.X(q[0]), F.Y(q[1]) + (q[1] === 0 && c.rows > 1 ? -1 : 1) * (F.z / 2 + 18), nm(n), k || 'w', 22); };
    if (ask === 'route') { const W = c.path, tk = (n, via) => { const q = at(n); return { i: 'tk', t: 'c', x: F.X(q[0]), y: F.Y(q[1]) + F.z / 2 + 14, R: 15, c: 'r', ...(via ? { via, ms: 700 } : {}) }; }, nmb = k => W.slice(0, k).map((n, i) => { const q = at(n); return lab('n' + i, F.X(q[0]), F.Y(q[1]) - F.z / 2 - 20, i + 1, 'o', 26); }), hid = c.hide ? W[W.length - 1] : null, box = hid ? { i: 'dash', t: 'p', x: F.X(at(hid)[0]), y: F.Y(at(hid)[1]), c: 'w', s: GR, dash: 1, p: [[-F.z / 2, -F.z / 2], [F.z / 2, -F.z / 2], [F.z / 2, F.z / 2], [-F.z / 2, F.z / 2]] } : null, V = hid ? P.filter(e => e.i !== 'm' + hid) : P, base = [...F.el, ...(box ? [box] : []), ...V]; const T = c.turn || {};
      S.push({ say: c.say1 || `Start at ${y(the(W[0]))}. Follow the path with your finger.`, D: { el: [...base, tk(W[0]), ...nmb(1)] } }); const mids = W.slice(1, -1); const grp = mids.length > 3 ? 2 : 1; for (let i = 0; i < mids.length; i += grp) { const G = mids.slice(i, i + grp); S.push({ say: `${T[G[0]] || (i ? 'Next' : 'First')}: ${G.map(n => o(the(n))).join(', then ')}.`, D: { el: [...base, tk(G[G.length - 1], G.length > 1 ? G.slice(0, -1).map(n => { const t = tk(n); return [t.x, t.y, 0]; }) : null), ...nmb(i + grp + 1)] } }); }
      const e = W[W.length - 1]; S.push({ say: T[e] || 'Go on to the end of the path.', D: { el: [...base, tk(e), ...nmb(W.length - 1)] } }); S.push({ say: fin(c, c.words || `The path ends at ${a(the(e))}.`, 'A map shows the places in order.', c.echo || `Start: ${nm(W[0])}. End: <b>${nm(e)}</b>.`), D: { el: [...F.el, ...(box ? [box] : []), ...(hid ? [...V, F.put([at(hid)[0], at(hid)[1], hid])] : P), tk(e), ...nmb(W.length), R(e, 'g')] } }); return { kind: 'follow the path', eq: eqA(c.lb || 'The path ends at', c.v || the(e)), steps: S }; }
    const n = c.find, r = c.near, sd = c.side || 'next to', q = at(n), p = at(r), base = [...F.el, ...(ask === 'put' ? P.filter(e => e.i !== 'm' + n) : P)], bx = { i: 'dash', t: 'p', x: F.X(q[0]), y: F.Y(q[1]), c: 'w', s: GR, dash: 1, p: [[-F.z / 2, -F.z / 2], [F.z / 2, -F.z / 2], [F.z / 2, F.z / 2], [-F.z / 2, F.z / 2]] }, onRoad = r === 'road', px = onRoad ? F.X(q[0]) : F.X(p[0]), py = onRoad ? F.Y(typeof c.road === 'number' ? c.road : p[1]) : F.Y(p[1]), rx = [px + (F.X(q[0]) - px) * 0.5, py + (F.Y(q[1]) - py) * 0.5], ag = Math.atan2(F.X(q[0]) - px, py - F.Y(q[1])) * 180 / Math.PI, D0 = Math.hypot(F.X(q[0]) - px, F.Y(q[1]) - py), ar = { i: 'ar', t: 'h', x: px, y: py, r: ag, len: Math.max(50, D0 - F.z * 0.42), w1: 12, s: C.o[1], c: 'k' }; void rx;
    const rr = onRoad ? ring('r', px, py, F.cw * 0.9, F.ch * 0.7, { s: C.o[1] }) : R(r, 'r', C.o[1]), hand = (x, yy, via) => ({ i: 'hd', t: 'c', x, y: yy, R: 20, nf: 1, c: 'o', s: C.o[1], sw: 7, ...(via ? { via, ms: 520 } : {}) });
    if (ask === 'put') { S.push({ say: c.say1 || `Where does ${y(the(n))} go? Look for ${the(r)} first.`, D: { el: [...base, bx] } }, { say: `Find ${o(the(r))}.`, D: { el: [...base, bx, rr] } }, { say: `${cap(sd)} means ${sd === 'next to' ? 'close to it' : sd === 'above' ? 'higher up' : sd}. Move from ${the(r)} to the empty place.`, D: { el: [...base, bx, rr, ar] } }, { say: fin(c, c.words || `${cap(the(n))} ${isare(n)} ${a(`${sd} ${the(r)}`)}.`, 'A map shows where things are.', c.echo || `${cap(nm(n))}: <b>${sd}</b> ${the(r)}.`), D: { el: [...base, F.put(q), rr, R(n, 'g')] } }); return { kind: 'put it in its place', eq: eqA(cap(nm(n)) + ':', c.v || `${sd} ${the(r)}`), steps: S }; }
    const V = L.filter(z => z[2] !== n).slice(0, 4).map(z => [F.X(z[0]), F.Y(z[1]), 0]); S.push({ say: c.say1 || `We look for ${y(the(n))} on the map.`, D: { el: [...base, hand(40, 320)] } }, { say: `Look at each thing. ${o('Here')} ${isare(n) === 'are' ? 'they are' : 'it is'}.`, D: { el: [...base, hand(F.X(q[0]), F.Y(q[1]), V)] } }, { say: `What is near? ${g(cap(the(r)))}.`, D: { el: [...base, R(n, 'f', C.o[1]), { ...rr, s: C.g[1] }] } }, { say: fin(c, c.words || `${cap(the(n))} ${isare(n)} ${a(`${sd} ${the(r)}`)}.`, 'We say where a thing is with the things near it.', c.echo || `${cap(nm(n))}: <b>${sd}</b> ${the(r)}.`), D: { el: [...base, R(n, 'g'), { ...rr, s: C.g[1] }] } }); return { kind: 'find it on the map', eq: eqA(cap(nm(n)) + ':', c.v || `${sd} ${the(r)}`), steps: S };
  };
  J.same = c => {
    const M = c.map, D = c.models, n = D.length + 1, cw = 640 / n, F = [M, ...D].map((L, i) => field(c, L, cw * i + 8, 46, cw - 16, n === 2 ? 270 : 270, 'f' + i, { z: 0.92, bg: i ? '#f6ecd9' : '#e3f1da' })), P = [M, ...D].map((L, i) => L.map(F[i].put)), T = ['map'].concat(D.length > 1 ? D.map((_, i) => `model ${i + 1}`) : ['model']).map((t, i) => txt('t' + i, cw * (i + 0.5), 24, t, 28)), base = [...F.flatMap(f => f.el), ...P.flat(), ...T], ok = (L, q) => L.some(z => z[2] === q[2] && z[0] === q[0] && z[1] === q[1]), S = [], rg = (i, q, k, id, w) => ring(id, F[i].X(q[0]), F[i].Y(q[1]), F[i].z + 8, F[i].z + 8, { s: k, w: w ? 1 : undefined }), look = q => [rg(0, q, C.o[1], 'a')].concat(D.map((L, i) => { const z = L.find(t => t[2] === q[2]); return z ? rg(i + 1, z, ok(L, q) ? C.g[1] : C.r[1], 'b' + i, 1) : null; }).filter(Boolean));
    const cop = q => D.map((L, i) => ({ ...F[0].put(q), i: 'cp' + i, o: 0.6, w: i ? 1 : undefined })), cop2 = q => D.map((L, i) => ({ ...cop(q)[i], x: F[i + 1].X(q[0]), y: F[i + 1].Y(q[1]), z: F[0].z })), good = D.map((L, i) => i).filter(i => M.every(q => ok(D[i], q))), names = (c.check || M.map(q => q[2])).slice(0, 3); S.push({ say: c.say1 || (D.length > 1 ? 'Which model has each thing in the same place as the map?' : 'Look at the map. Look at the model. Compare them.'), D: { el: [...base, ...cop(M.find(q => q[2] === names[0])).map(e => ({ ...e, i: 'x' + e.i }))].slice(0, base.length) } });
    names.forEach(z => { const q = M.find(t => t[2] === z), r = D.map(L => ok(L, q)); S.push({ say: `Find ${y(the(z))} on the map. ${D.length > 1 ? r.every(v => v) ? 'Both models match' : r.some(v => v) ? `It is in the same place on ${g('model ' + (r.indexOf(true) + 1))}` : 'No model matches' : r[0] ? `On the model it is ${g('in the same place')}` : `On the model it is ${o('in another place')}`}.`, D: { el: [...base, ...look(q)] } }); });
    if (c.ask === 'fix') { const w = M.filter(q => !ok(D[0], q)), swp = P[1].map(e => { const q = w.find(t => 'f1' + t[2] === e.i); return q ? { ...e, x: F[1].X(q[0]), y: F[1].Y(q[1]), w: undefined } : e; }), rest = base.filter(e => !P[1].some(p => p.i === e.i)); S.push({ say: `Swap ${o(and(w.map(q => the(q[2]))))}. Now the model matches the map.`, D: { el: [...rest, ...swp] } }); S.push({ say: fin(c, c.words || `${a('No')}. ${cap(and(w.map(q => the(q[2]))))} were in the wrong places. Swap them.`, 'A model matches when each thing is in the same place.', 'Same thing, <b>same place</b>.'), D: { el: [...rest, ...swp, ...w.map((q, i) => rg(1, q, BLUE, 'g' + i))] } }); return { kind: 'compare and swap', eq: eqA('Do they match?', 'No, swap them'), steps: S }; }
    if (c.ask === 'build') { const put = c.put || M.map(q => q[2]), f0 = field(c, M, 8, 46, 304, 270, 'f0', { z: 0.92 }), f1b = field(c, M, 328, 46, 304, 270, 'f1', { z: 0.92, bg: '#f6ecd9' }), st = [...f0.el, ...f1b.el, ...M.map(f0.put), ...M.filter(q => !put.includes(q[2])).map(f1b.put), T[0], T[1]], done = [], near = n => { const q = M.find(z => z[2] === n), o2 = M.filter(z => z !== q).sort((u, v) => Math.hypot(u[0] - q[0], u[1] - q[1]) - Math.hypot(v[0] - q[0], v[1] - q[1]))[0]; return (c.near && c.near[n]) || o2[2]; }, wh = n => { const q = M.find(z => z[2] === n), v = q[1] >= (c.rows - 1) * 0.6 ? 'at the top' : q[1] <= (c.rows - 1) * 0.4 ? 'at the bottom' : 'in the middle'; return v; };
      S.length = 0; S.push({ say: c.say1 || `The map shows where each thing goes. Find ${y(the(put[0]))} on the map.`, D: { el: [...st, ring('a', f0.X(M.find(q => q[2] === put[0])[0]), f0.Y(M.find(q => q[2] === put[0])[1]), f0.z + 8, f0.z + 8, { s: C.o[1] })] } });
      if (put.length === 1) S.push({ say: `It is ${o(wh(put[0]))}, near ${the(near(put[0]))}.`, D: { el: [...S[0].D.el, ring('b', f0.X(M.find(q => q[2] === near(put[0]))[0]), f0.Y(M.find(q => q[2] === near(put[0]))[1]), f0.z + 8, f0.z + 8, { s: C.g[1] })] } });
      put.slice(0, 4).forEach((n, i) => { const q = M.find(z => z[2] === n), e = { ...f1b.put(q), w: undefined }, from = { ...f0.put(q), i: e.i }; S[S.length - 1].D.el.push({ ...from, o: 1 }); done.push(e); S.push({ say: `Put ${o(the(n))} ${put.length === 1 ? 'in the same place on the model' : wh(n)}.`, D: { el: [...st, ...done] } }); });
      const z0 = M.find(q => q[2] === put[put.length - 1]); S.push({ say: fin(c, c.words || `${cap(the(put[0]))} ${isare(put[0])} ${a(`next to ${the(near(put[0]))}`)}, as on the map.`, 'A model matches when each thing is in the same place.', 'Same thing, <b>same place</b>.'), D: { el: [...st, ...done, ...(put.length === 1 ? [ring('g', f1b.X(z0[0]), f1b.Y(z0[1]), f1b.z + 10, f1b.z + 10)] : [ring('g', 480, 181, 306, 280)])] } }); const T2 = [{ ...T[0], x: 160 }, { ...T[1], x: 480 }]; S.forEach(q => { q.D.el = q.D.el.map(e => e.i === 't0' ? T2[0] : e.i === 't1' ? T2[1] : e); }); return { kind: 'build it from the map', eq: eqA(put.length === 1 ? cap(nm(put[0])) + ':' : 'The model:', c.v || (put.length === 1 ? `next to ${the(near(put[0]))}` : 'the same places')), steps: S }; }
    if (!good.length) return null; const gi = good[0], pos = c.pos || (D.length > 1 ? `model ${gi + 1}` : 'the model'); S.push({ say: fin(c, c.words || (D.length > 1 ? `Circle ${a(pos)}. Each thing is in the same place as on the map.` : `The model ${a('matches the map')}.`), 'A model matches when each thing is in the same place.', 'Same thing, <b>same place</b>.'), D: { el: [...base, ring('g', cw * (gi + 1.5), 165, cw - 6, 322)] } }); return { kind: 'match the map', eq: eqA(D.length > 1 ? 'It matches:' : 'The same?', c.v || (D.length > 1 ? pos : 'Yes')), steps: S };
  };
  const DIR = ['up', 'right', 'down', 'left'], WD = v => v === 'R' ? 'clockwise' : 'counterclockwise', SD = v => v === 'R' ? 'right' : 'left';
  J.turn = c => {
    const f = DIR.indexOf(c.face || 'up'), T = c.pair || [c.to], q = c.half ? 2 : 1, S = [], two = T.length > 1, X = i => two ? [115, 325, 540][i] : [180, 470][i], ck = two ? 2 : 1, R = two ? 92 : 128, cx = X(ck), Y = 178, face = [{ i: 'ck', t: 'c', x: cx, y: Y, R, c: 'w' }, ...upto(12).map(n => { const p = up(R - 20, n * 30); return txt('n' + n, cx + p[0], Y + p[1], n, two ? 17 : 22, INK, { w: 1 }); }), { i: 'cp', t: 'c', x: cx, y: Y, R: 7, c: 'n', w: 1 }], hand = d => ({ i: 'hd', t: 'h', hand: 1, x: cx, y: Y, r: d, len: R - 46, w1: 10, s: BLUE, c: 'k' }), it = (i, d, id) => c.thing === 'car' ? pic(id || 't' + i, 'car', X(i), Y, 190, { r: d + 90, sx: -1, w: i ? 1 : undefined, tn: 90 }) : sh(id || 't' + i, 'arrow', X(i), Y, two ? 1.25 : 1.7, { c: 'O', r: d, w: i ? 1 : undefined, tn: 90 }), gh = (i, d) => ({ ...it(i, d), i: 'gh' + i, o: 0.28 }), arc = (i, x, r, d0, d1, k) => ({ i, t: 'l', d: (() => { const p = up(r, d0), z = up(r, d1); return `M${f1(x + p[0])} ${f1(Y + p[1])} A${r} ${r} 0 0 ${d1 > d0 ? 1 : 0} ${f1(x + z[0])} ${f1(Y + z[1])}`; })(), s: k, sw: 8 }), sg = v => v === 'R' ? 1 : -1, d0 = f * 90, tl = two ? T.map((v, i) => txt('l' + i, X(i), 330, 'AB'[i], 34)) : [];
    const res = T.map(v => (f + sg(v) * q + 4) % 4); S.push({ say: two ? 'Clock hands turn clockwise. Look at the 2 arrows.' : `The ${c.thing || 'arrow'} points ${y(DIR[f])}. The clock hand points to 12.`.replace('The clock hand points to 12', f ? 'Look at the clock hand too' : 'The clock hand points up too'), D: { el: [...face, hand(d0), ...T.map((v, i) => it(i, d0)), ...tl] } });
    S.push({ say: `The clock hand goes this way: ${g('clockwise')}. It goes to the right from the top.`, D: { el: [...face, hand(d0 + 90 * q), arc('ac', cx, R + 14, d0 + 8, d0 + 90 * q - 6, C.g[1]), ...T.map((v, i) => it(i, d0)), ...tl] } });
    S.push({ say: two ? `Turn the arrows. ${T.map((v, i) => `${'AB'[i]} goes ${v === 'R' ? 'the same way' : 'the other way'}`).join('. ')}.` : `Turn the ${c.thing || 'arrow'} ${q === 2 ? 'a half turn' : 'a quarter turn'}. It goes ${o(T[0] === 'R' ? 'the same way' : 'the other way')} and points ${DIR[res[0]]}.`, D: { el: [...face, hand(d0 + 90 * q), arc('ac', cx, R + 14, d0 + 8, d0 + 90 * q - 6, C.g[1]), ...T.map((v, i) => gh(i, d0)), ...T.map((v, i) => it(i, d0 + sg(v) * 90 * q)), ...T.map((v, i) => arc('ar' + i, X(i), two ? 90 : 124, d0 + sg(v) * 10, d0 + sg(v) * (90 * q - 10), C.o[1])), ...tl] } });
    const v = T[0], hit = two ? T.indexOf(c.want || 'R') : 0; S.push({ say: fin(c, c.words || (two ? `Circle ${a('AB'[hit])}. It turns ${WD(T[hit])}.` : `It is ${a(WD(v))}: a ${a(SD(v) + ' turn')}.`), T[hit] === 'R' ? 'Clockwise is the way clock hands go.' : 'Counterclockwise is the other way from clock hands.', c.echo || `${cap(WD(T[hit]))}: turn <b>${SD(T[hit])}</b>.`), D: { el: [...S[2].D.el, two ? ring('g', X(hit), 185, 206, 340) : lab('w', X(0), 336, WD(v), 'a', 28)] } });
    return { kind: 'turn with the clock', eq: eqA(c.lb || (two ? 'Circle' : 'It turns'), c.v || (two ? 'AB'[hit] : WD(v))), steps: S };
  };
  J.slide = c => {
    const { x0 = 0, x1, y0 = 0, y1, pts: P, by: B } = c, sx = Math.min(560 / (x1 - x0), 376 / (y1 - y0)), W = (x1 - x0) * sx, H = (y1 - y0) * sx, OX = 330 - W / 2, OY = 194 + H / 2, X = v => OX + (v - x0) * sx, Y = v => OY - (v - y0) * sx, S = [], fs = Math.min(20, sx * 0.55), bp = y0 < 0 ? 1 : 0; let d = ''; for (let i = x0; i <= x1; i++) d += `M${f1(X(i))} ${f1(Y(y0))}V${f1(Y(y1))}`; for (let j = y0; j <= y1; j++) d += `M${f1(X(x0))} ${f1(Y(j))}H${f1(X(x1))}`;
    const G = [line('gl', d, '#c9d1da', 2), line('ax', `M${f1(X(x0))} ${f1(Y(0))}H${f1(X(x1))}M${f1(X(0))} ${f1(Y(y0))}V${f1(Y(y1))}`, INK, 4, { w: 1 })]; for (let i = x0; i <= x1; i++) if (i || !x0) G.push(txt('x' + i, X(i), Y(0) + fs * 0.85, String(i).replace('-', '−'), fs, INK, { w: 1 })); for (let j = y0; j <= y1; j++) if (j) G.push(txt('y' + j, X(0) - fs * 0.85, Y(j), String(j).replace('-', '−'), fs, INK, { w: 1 }));
    const poly = (id, dx, dy, o2) => ({ i: id, t: 'p', x: dx * sx, y: -dy * sx, p: P.map(p => [X(p[0]), Y(p[1])]), c: 'y', o: 0.85, ...o2 }), Q = P.map(p => [p[0] + B[0], p[1] + B[1]]), fmt = p => `(${p.join(', ')})`.replace(/-/g, '−'), v = P[0], dot = (id, p, k, o2) => ({ i: id, t: 'c', x: X(p[0]), y: Y(p[1]), R: 9, c: k || 'r', ...o2 }), hw = B[0] ? `${Math.abs(B[0])} ${B[0] > 0 ? 'right' : 'left'}` : '', vw = B[1] ? `${Math.abs(B[1])} ${B[1] > 0 ? 'up' : 'down'}` : '', mv = [hw, vw].filter(Boolean).join(' and '), ct = (n, f) => upto(Math.abs(n)).map((_, i) => f(i + 1, Math.sign(n))), m1 = [v[0] + B[0], v[1]], pH = line('ph', `M${f1(X(v[0]))} ${f1(Y(v[1]))}H${f1(X(m1[0]))}`, C.o[1], 6), pV = line('pv', `M${f1(X(m1[0]))} ${f1(Y(v[1]))}V${f1(Y(Q[0][1]))}`, C.g[1], 6), nH = ct(B[0], (i, s) => txt('h' + i, X(v[0] + s * (i - 0.5)), Y(v[1]) + (bp && v[1] === 0 ? -17 : v[1] === 1 && y0 < 0 ? -17 : 17), i, 20, C.o[1])), nV = ct(B[1], (i, s) => txt('v' + i, X(m1[0]) + 16, Y(v[1] + s * (i - 0.5)), i, 20, C.g[1])), viaH = ct(B[0], (i, s) => [X(v[0] + s * i), Y(v[1]), 0]), viaV = ct(B[1], (i, s) => [X(m1[0]), Y(v[1] + s * i), 0]);
    const fin1 = poly('B', B[0], B[1], { c: 'g' });
    if (c.to) { S.push({ say: 'Pick 1 corner of A. Find the same corner of B.', D: { el: [...G, poly('A', 0, 0, { lb: undefined }), fin1, dot('d', v), dot('e', Q[0], 'b')] } }); }
    else S.push({ say: `Pick 1 vertex: ${y(fmt(v))}. Move it first.`, D: { el: [...G, poly('A', 0, 0), dot('d', v)] } });
    if (B[0]) S.push({ say: `Count ${B[0] > 0 ? 'right' : 'left'}: ${o(upto(Math.abs(B[0])).join(', '))}.`, D: { el: [...G, poly('A', 0, 0), ...(c.to ? [fin1] : []), pH, ...nH, dot('d', m1, 'r', { via: viaH.slice(0, -1), ms: 420 }), ...(c.to ? [dot('e', Q[0], 'b')] : [])] } });
    if (B[1]) S.push({ say: `Count ${B[1] > 0 ? 'up' : 'down'}: ${g(upto(Math.abs(B[1])).join(', '))}.${c.to ? '' : ` It stops at ${fmt(Q[0])}.`}`, D: { el: [...G, poly('A', 0, 0), ...(c.to ? [fin1] : []), pH, pV, ...nH, ...nV, dot('d', Q[0], 'r', { via: viaV.slice(0, -1), ms: 420 })] } });
    const mvd = poly('M', B[0], B[1], { c: 'g' }), pre = S[S.length - 1].D.el; if (c.to) S.push({ say: `Slide A. It lands on B, so it is ${o(mv)}.`, D: { el: [...G, poly('A', 0, 0), fin1, { ...poly('M', B[0], B[1]), c: 'L' }, pH, pV, ...nH, ...nV, dot('d', Q[0])] } }); else S.push({ say: `Every vertex moves the same way. Slide the whole shape ${o(mv)}.`, D: { el: [...G, poly('A', 0, 0, { o: 0.5 }), mvd, pH, ...(B[1] ? [pV] : []), ...nH, ...nV, dot('d', Q[0])] } });
    pre.splice(G.length + 1, 0, { ...poly('M', 0, 0), o: 0.01 });
    const far = (x, yy) => Math.max(18, Math.min(382, yy)); const lb = Q.map((p, i) => { const cx = Q.reduce((s, q) => s + q[0], 0) / Q.length, cy = Q.reduce((s, q) => s + q[1], 0) / Q.length, t = fmt(p); return lab('q' + i, Math.max(46, Math.min(594, X(p[0]) + (p[0] <= cx ? -1 : 1) * 56)), far(0, Y(p[1]) + (p[1] < cy ? 1 : -1) * 16), t, 'a', 20); });
    S.push({ say: fin(c, c.words || (c.to ? `A to B is ${a(mv)}.` : `The new vertices are ${a(Q.map(fmt).join(', '))}.`), 'A translation slides every vertex the same way.', `Every vertex: <b>${mv}</b>.`), D: { el: [...G, poly('A', 0, 0, { o: 0.5 }), c.to ? fin1 : mvd, ...Q.map((p, i) => dot('z' + i, p, 'b')), ...(c.to ? [lab('r', X(0) + (X(x1) - X(0)) * 0.55, Y(y0) - 56, mv, 'a', 22)] : lb)] } });
    S.forEach(q => { q.D.H = 400; });
    return { kind: 'slide a shape', eq: eqA(c.to ? 'A to B:' : 'New vertices:', c.v || (c.to ? mv : Q.map(fmt).join(', '))), steps: S };
  };
  J.higher = c => { const L = c.items, n = L.length, cw = 480 / n, X = i => 130 + cw * (i + 0.5), Y = h => 290 - h * 40, P = L.map((q, i) => pic('p' + i, q[2] || 'balloon', X(i), Y(q[1]), 130)), gr = line('gr', 'M20 350 H620', C.g[1], 10), ln = (i, h) => line(i, `M40 ${f1(Y(h))} H600`, C.o[1], 6, { dash: 1 }), hi = L.map(q => q[1]).indexOf(Math.max(...L.map(q => q[1]))), lo = hi ? 0 : 1, w = L[0][2] || 'balloon', col = i => L[i][3] ? L[i][3] + ' ' + w : `${w} ${['on the left', 'on the right'][i]}`, ar = i => ({ i: 'ar' + i, t: 'h', x: X(i) - 78, y: 342, r: 0, len: 342 - Y(L[i][1]), w1: 12, s: i === hi ? C.g[1] : C.o[1], c: 'k' }); return { kind: 'measure up from the ground', eq: eqA('Higher:', `the ${col(hi)}`), steps: [{ say: `Look at the ${n} ${w}s. Start at the ground.`, D: { el: [gr, ...P] } }, { say: `Go up to ${o('this one')}.`, D: { el: [gr, ...P, ar(lo)] } }, { say: `Go up to ${g('this one')}. We go further up.`, D: { el: [gr, ...P, ar(lo), ar(hi)] } }, { say: fin(c, `Circle ${a('the ' + col(hi))}. It is higher.`, 'Higher means further up.', 'Further up is <b>higher</b>.'), D: { el: [gr, ...P, ar(lo), ar(hi), ring('g', X(hi), Y(L[hi][1]), 140, 140)] } }] }; void ln; };
})();
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, int, num, NS, P2S, HELPBTN, elC, size, svgPt, grade } = TK.util;
  const T2 = () => window.AwsajTools2 || {};
  const VEC = [[0, 1], [1, 0], [0, -1], [-1, 0]], WORD = ['up', 'right', 'down', 'left'];
  const pairs = v => (T2().pairs ? T2().pairs(v) : []);
  function moveText(log) {
    const out = []; log.forEach(m => { const l = out[out.length - 1]; if (l && l[0] === m) l[1]++; else out.push([m, 1]); });
    return out.map(([m, n]) => m === 'L' ? (n > 1 ? n + ' turns left' : 'turn left') : m === 'R' ? (n > 1 ? n + ' turns right' : 'turn right') : m === 'f' ? n + ' forward' : n + ' ' + m).join(', ');
  }
  /* DM-BEGIN */
  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     cells  a token hops square by square (each square counted), turns on its square; where a thing is: find one thing, look
            that way; a walk along a road: what comes first and next
     axes   across, then up: read a point, plot points and join them, the missing corner, slide a point or a shape, read a
            line graph; lines, line segments and rays
     Turn problems use the picture of the Turns tool. null when the words ask something else or the result is not the answer. */
  /* ---- flat pictures of the places and things on the maps (100 by 100): the shared set has none of them */
  const GP = (() => {
    const K = 'stroke="#1c2733" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"', p = (d, f, x = '') => `<path d="${d}" fill="${f}" ${K} ${x}/>`, c = (x, y, r, f) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${K}/>`, e = (x, y, a, b, f) => `<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${K}/>`, r = (x, y, w, h, f, z = 3) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${z}" fill="${f}" ${K}/>`, eye = (x, y) => `<circle cx="${x}" cy="${y}" r="3.5" fill="#1c2733"/>`, l = d => p(d, 'none');
    const tree = x => `<g transform="${x}">${r(44, 58, 12, 34, '#8a5a35')}${c(50, 38, 28, '#3da35d')}</g>`, palm = x => `<g transform="${x}">${p('M46 92 Q44 62 50 34 L56 34 Q54 62 58 92 Z', '#a8703f')}${p('M52 34 Q30 14 12 34 Q32 30 52 34 Q70 12 90 32 Q70 30 52 34 Q36 36 26 58 Q46 50 52 34 Q68 38 78 58 Q56 52 52 34 Z', '#3da35d')}</g>`;
    const fruit = (f, n) => [[32, 62], [66, 62], [49, 36]].slice(0, n || 3).map(q => c(q[0], q[1], 19, f) + l(`M${q[0]} ${q[1] - 18} q2 -8 9 -9`)).join(''), duck = x => `<g transform="${x}">${p('M10 60 Q30 74 48 56 Q44 40 56 30 Q72 24 80 38 Q82 50 72 56 Q82 84 46 84 Q14 84 10 60 Z', '#f6c945')}${p('M80 38 L96 42 L80 48 Z', '#e8862e')}${eye(68, 40)}</g>`, water = p('M8 54 Q14 24 48 26 Q92 22 93 52 Q92 80 52 78 Q12 82 8 54 Z', '#7cc0ee') + l('M28 46 q8 -7 16 0 q8 7 16 0 M42 62 q8 -7 16 0 q8 7 16 0');
    const face = (f, hair) => c(50, 52, 32, f) + p('M18 48 Q22 14 50 14 Q78 14 82 48 Q64 34 50 34 Q34 34 18 48 Z', hair) + eye(39, 54) + eye(61, 54) + l('M38 66 Q50 76 62 66'), slide = p('M22 90 V22 H42 V34 Q50 78 92 84 L90 92 Q34 88 32 46 V90 Z', '#f2a33a') + l('M22 40 H32 M22 56 H32 M22 72 H32');
    const beast = (f, h) => r(24, 40, 56, 30, f, 14) + r(30, 66, 9, 24, f) + r(66, 66, 9, 24, f) + c(22, 38, 16, h) + eye(17, 36);
    const G = {
      house: () => p('M10 48 L50 14 L90 48 Z', '#d9534f') + r(20, 48, 60, 42, '#fbe3b3') + r(42, 62, 17, 28, '#8a5a35') + r(26, 56, 11, 12, '#9fd3f5') + r(64, 56, 11, 12, '#9fd3f5'),
      school: () => r(8, 42, 84, 48, '#f0b26a') + p('M30 42 L50 20 L70 42 Z', '#c8553d') + l('M50 20 V6') + p('M50 6 H66 V15 H50 Z', '#1857b8') + r(42, 64, 16, 26, '#6b4a2f') + [16, 28, 64, 76].map(x => r(x, 52, 9, 12, '#cfe8fa')).join(''),
      shop: () => r(14, 40, 72, 50, '#fff3d6') + p('M8 40 L16 16 H84 L92 40 Z', '#2f9e8f') + r(22, 54, 28, 22, '#9fd3f5') + r(60, 54, 16, 36, '#8a5a35'),
      tree: () => tree(''), trees: () => tree('translate(-10 12) scale(.8)') + tree('translate(32 12) scale(.8)'), forest: () => tree('translate(-10 0) scale(.65)') + tree('translate(42 0) scale(.65)') + tree('translate(16 34) scale(.68)'),
      palm: () => palm(''), palms: () => palm('translate(-8 14) scale(.78)') + palm('translate(32 14) scale(.78)'), bush: () => p('M10 78 Q2 52 26 50 Q32 26 54 34 Q80 28 78 54 Q98 58 90 78 Z', '#3da35d'),
      garden: () => r(8, 66, 84, 24, '#a8703f') + [24, 50, 76].map((x, i) => l(`M${x} 66 V40`) + c(x, 32, 12, ['#e2574c', '#f6c945', '#c875c4'][i])).join(''), grass: () => p('M6 88 L12 46 L24 74 L34 34 L46 72 L56 30 L66 72 L78 40 L84 72 L94 50 V88 Z', '#5cb56a'),
      pond: () => water, river: () => p('M2 34 Q26 18 50 34 T98 34 V70 Q74 86 50 70 T2 70 Z', '#7cc0ee') + l('M16 50 q9 -7 18 0 M58 56 q9 -7 18 0'), mud: () => p('M8 62 Q14 40 40 42 Q70 34 90 56 Q96 80 54 80 Q10 82 8 62 Z', '#8a5a35') + c(38, 60, 5, '#6b4327') + c(62, 64, 7, '#6b4327'), cave: () => p('M6 88 Q10 22 50 18 Q90 22 94 88 Z', '#98a2ad') + p('M30 88 Q32 48 50 46 Q68 48 70 88 Z', '#2b3440'),
      road: () => p('M34 6 H66 L92 94 H8 Z', '#7a8591') + `<path d="M50 14 V28 M50 40 V58 M50 70 V90" stroke="#fff" stroke-width="6"/>`, 'parking lot': () => r(10, 10, 80, 80, '#1857b8', 12) + `<text x="50" y="53" font-size="64" font-weight="800" fill="#fff" text-anchor="middle" dominant-baseline="central">P</text>`, 'soccer field': () => r(6, 20, 88, 60, '#5cb56a') + `<path d="M50 20 V80 M6 38 H20 V62 H6 M94 38 H80 V62 H94" stroke="#fff" stroke-width="4" fill="none"/><circle cx="50" cy="50" r="12" stroke="#fff" stroke-width="4" fill="none"/>`,
      slide: () => slide, playground: () => slide, park: () => tree('translate(-12 4) scale(.82)') + r(50, 62, 42, 9, '#c98a4b') + l('M56 71 V88 M86 71 V88 M52 50 H90'), swing: () => l('M10 90 L28 12 H72 L90 90 M40 12 V62 M60 12 V62') + r(34, 60, 32, 9, '#e2574c'),
      ducks: () => duck('translate(-2 -4) scale(.6)') + duck('translate(38 38) scale(.6)'), duck: () => duck(''), cow: () => beast('#fff', '#f3d6c4') + p('M44 41 q10 14 22 0 Z', '#1c2733') + l('M10 24 L16 28 M34 24 L28 28'), sheep: () => p('M24 70 Q10 62 22 52 Q20 36 36 40 Q46 26 58 38 Q74 30 78 46 Q92 54 80 66 Q74 78 60 70 Q42 80 24 70 Z', '#f4f1ea') + r(34, 70, 8, 20, '#3b4450') + r(64, 70, 8, 20, '#3b4450') + c(20, 46, 13, '#3b4450') + '<circle cx="16" cy="44" r="3" fill="#fff"/>', wolf: () => p('M14 12 L34 28 H66 L86 12 L84 54 L50 92 L16 54 Z', '#8d97a3') + p('M34 62 L50 90 L66 62 Z', '#e8ebee') + eye(36, 48) + eye(64, 48) + c(50, 82, 5, '#1c2733'),
      cat: () => p('M18 16 L36 30 H64 L82 16 V56 Q80 86 50 86 Q20 86 18 56 Z', '#f0a04b') + eye(37, 52) + eye(63, 52) + l('M44 66 L50 71 L56 66 M8 60 H26 M74 60 H92'), dog: () => c(50, 52, 32, '#c98a4b') + p('M22 26 Q4 30 10 64 Q24 62 28 38 Z', '#8a5a35') + p('M78 26 Q96 30 90 64 Q76 62 72 38 Z', '#8a5a35') + eye(38, 48) + eye(62, 48) + e(50, 62, 7, 5, '#1c2733') + l('M50 68 V74'), frog: () => c(30, 32, 13, '#5cb56a') + c(70, 32, 13, '#5cb56a') + e(50, 58, 38, 28, '#5cb56a') + eye(30, 32) + eye(70, 32) + l('M30 64 Q50 78 70 64'), bird: () => p('M12 46 Q30 22 54 34 Q80 34 92 20 Q92 72 52 76 Q22 76 24 50 Z', '#5a9ee0') + p('M24 44 L8 48 L24 54 Z', '#e8862e') + eye(36, 44) + l('M46 76 V90 M58 76 V90'),
      grandma: () => face('#f6d3b3', '#cfd5db') + l('M30 54 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0 M52 54 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0'), child: () => face('#d9a27a', '#4a3324'),
      bananas: () => p('M20 18 Q18 74 84 76 Q90 68 84 62 Q42 60 32 16 Z', '#f6d045') + p('M32 16 Q42 60 84 62 Q88 54 84 48 Q56 44 42 14 Z', '#f9de77'), apples: () => fruit('#e2574c'), apple: () => p('M50 32 Q82 20 86 52 Q84 88 60 88 Q50 84 40 88 Q16 88 14 52 Q18 20 50 32 Z', '#e2574c') + l('M50 32 Q50 18 60 12'), plums: () => fruit('#8a5bb5'), pears: () => pear('translate(-6 18) scale(.66)') + pear('translate(38 18) scale(.66)'), pear: () => pear(''), banana: () => p('M20 18 Q18 78 84 78 Q90 68 84 60 Q44 60 36 16 Z', '#f6d045'), strawberries: () => berry('translate(-6 18) scale(.66)') + berry('translate(38 18) scale(.66)'), strawberry: () => berry(''),
      red: () => r(10, 10, 80, 80, '#e2574c', 6), blue: () => r(10, 10, 80, 80, '#3b82f6', 6), green: () => r(10, 10, 80, 80, '#2fa84f', 6), yellow: () => r(10, 10, 80, 80, '#f5c518', 6),
      bus: () => r(6, 26, 88, 48, '#f6b93b', 9) + [14, 34, 54].map(x => r(x, 34, 15, 15, '#cfe8fa')).join('') + r(76, 34, 14, 26, '#cfe8fa') + c(28, 76, 10, '#3b4450') + c(72, 76, 10, '#3b4450'), balloon: () => e(50, 38, 27, 32, '#e2574c') + p('M44 78 L50 69 L56 78 Z', '#e2574c') + l('M50 78 Q42 86 52 96'), table: () => r(6, 34, 88, 12, '#c98a4b') + r(16, 46, 9, 44, '#a8703f') + r(75, 46, 9, 44, '#a8703f'), book: () => p('M50 26 Q30 14 8 22 V78 Q30 70 50 82 Q70 70 92 78 V22 Q70 14 50 26 Z', '#cfe8fa') + l('M50 26 V82'), door: () => r(26, 8, 48, 84, '#a8703f') + c(64, 52, 4, '#f6c945'), carpet: () => r(6, 34, 88, 34, '#b8506a') + r(18, 43, 64, 16, '#f3cf7a'), cone: () => p('M50 10 L74 80 H26 Z', '#e8862e') + p('M41 38 H59 L64 54 H36 Z', '#fff') + r(12, 80, 76, 10, '#e8862e'), bucket: () => p('M18 34 H82 L74 90 H26 Z', '#5a9ee0') + l('M18 34 Q50 -10 82 34'), can: () => r(24, 20, 52, 64, '#e2574c', 9) + r(24, 38, 52, 26, '#fff', 0), hexagon: () => p('M28 14 H72 L94 50 L72 86 H28 L6 50 Z', '#c875c4'), cross: () => p('M36 10 H64 V36 H90 V64 H64 V90 H36 V64 H10 V36 H36 Z', '#e2574c'), hay: () => r(8, 34, 84, 54, '#f0cf63', 8) + l('M34 34 V88 M66 34 V88 M14 52 l12 6 M44 48 l12 6 M46 70 l10 -6 M74 56 l10 6 M16 74 l10 -5 M74 78 l10 -5'), fence: () => r(4, 48, 92, 9, '#c98a4b') + r(4, 70, 92, 9, '#c98a4b') + [10, 32, 54, 76].map(x => p(`M${x} 92 V40 L${x + 7} 30 L${x + 14} 40 V92 Z`, '#e3b078')).join(''), log: () => r(8, 46, 78, 38, '#a8703f', 16) + e(80, 65, 13, 19, '#e3b078') + e(80, 65, 6, 9, '#c98a4b'),
      hen: () => p('M14 42 Q22 58 44 54 Q56 48 58 30 Q66 18 78 28 Q84 60 70 74 Q50 88 30 76 Q12 64 14 42 Z', '#fff') + p('M62 24 Q62 10 69 18 Q72 8 77 26 Z', '#e2574c') + p('M80 32 L92 37 L80 42 Z', '#e8862e') + eye(72, 33) + l('M42 80 V93 M56 78 V93'), giraffe: () => p('M22 92 V60 Q24 50 40 50 H52 L64 14 L82 12 L88 24 L74 28 L66 62 V92 H56 V72 H34 V92 Z', '#f3c14b') + [[34, 60], [50, 62], [62, 42], [66, 26]].map(q => `<circle cx="${q[0]}" cy="${q[1]}" r="4.5" fill="#a8703f"/>`).join('') + eye(76, 20), camel: () => p('M12 92 V58 Q16 48 28 46 Q34 26 46 46 Q56 26 62 48 L70 50 Q72 28 82 22 L94 28 L84 36 Q84 62 72 66 V92 H62 V70 H24 V92 Z', '#d9a864') + eye(84, 28),
      treasure: () => r(12, 48, 76, 40, '#a8703f') + p('M12 48 Q14 22 50 22 Q86 22 88 48 Z', '#c98a4b') + r(43, 42, 14, 18, '#f6c945'), girl: () => face('#e7b58b', '#3a2a20') + c(16, 50, 8, '#3a2a20') + c(84, 50, 8, '#3a2a20'),
      teddy: () => c(24, 26, 13, '#b9824f') + c(76, 26, 13, '#b9824f') + c(50, 54, 34, '#b9824f') + e(50, 66, 14, 11, '#f0d9bd') + eye(37, 48) + eye(63, 48) + e(50, 61, 5, 4, '#1c2733')
    };
    function pear(x) { return `<g transform="${x}">${p('M50 24 Q64 26 64 44 Q84 58 80 74 Q72 92 50 92 Q28 92 20 74 Q16 58 36 44 Q36 26 50 24 Z', '#a5c84b')}${l('M50 24 Q50 14 58 8')}</g>`; }
    function berry(x) { return `<g transform="${x}">${p('M18 34 Q50 20 82 34 Q86 66 50 92 Q14 66 18 34 Z', '#e2574c')}${p('M28 30 L50 40 L72 30 L56 24 L50 12 L44 24 Z', '#3da35d')}${[[36, 52], [62, 52], [49, 66]].map(q => `<circle cx="${q[0]}" cy="${q[1]}" r="3" fill="#fff"/>`).join('')}</g>`; }
    return k => G[String(k == null ? '' : k).toLowerCase().replace(/^the /, '')] || null;
  })();
  window.AwsajMapPics = GP;   // placescene draws its things with them too
  const picOf = k => (T2().PIC && T2().PIC(k)) || GP(k);
  const SM = window.AwsajSM, PC = { o: ['#ffd8b5', '#d56b10'], g: ['#cdeedb', '#1e8a4c'], b: ['#dbe8fb', '#1857b8'], y: ['#fde68a', '#d4a514'], w: ['#fff', '#7b8896'] }, INK = '#1d2733';
  const eqA = (l, v) => d => `<span class="eq-op">${esc(l)}</span><span class="eq-op">=</span>${TK.EQ.a(v, d)}`;
  const cap = t => t[0].toUpperCase() + t.slice(1), an = w => (/^[aeiou]/.test(w) ? 'an ' : 'a ') + w, cnt = n => Array.from({ length: n }, (_, i) => i + 1).join(', '), sq = n => n + (n === 1 ? ' square' : ' squares'), pr = p => `(${p[0]}, ${p[1]})`;
  const NICE = { palms: 'the palm trees', palm: 'the palm tree' }, nice = w => NICE[w] || (/^(red|blue|green|yellow)$/.test(w) ? `the ${w} cube` : 'the ' + w);
  const list = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  function planDM(s, I, P, key) {
    if (!I || !SM) return null;
    const { y, o, g, a } = SM, tl = SM.clean((P || {}).title || (window.LESSON || {}).title || ''), T = (tl && I.text.startsWith(tl) ? SM.clean(I.text.slice(tl.length)) : I.text).replace(/^[★☆\s]+/, ''), Q = SM.lower(T), title = SM.lower(tl);
    const ANS = I.exact ? SM.lower(I.answer) : '', H = SM.lower(I.how.join(' ')), src = ANS || H, flat = src.replace(/\s/g, ''), has = p => flat.includes(pr(p).replace(' ', '')), okW = w => new RegExp(`(^|[^a-z0-9])${w}\\b`).test(src);
    // the verdict in the answer; NO when it is not the one worked out here
    const V = ok => { const r = src.match(/(?:^|circle |right\. |\W)(true|false|yes|no)\b/); if (!r) return ''; if (/true|yes/.test(r[1]) !== ok) throw NO; return ` ${a(cap(r[1]))}.`; };
    const tf = /true false|yes ?no|says/.test(Q), all = (s.items || []).concat(s.hidden || []), named = all.filter(p => p[2] && p[2] !== '?');
    const qp = [...T.replace(/xy[\d−]*(?=\()/g, ' ').replace(/ a\) .*$/, '').matchAll(/\((\d+), ?(\d+)\)/g)].map(m => [+m[1], +m[2]]);
    const mv = [...Q.matchAll(/(\d+)\s*(?:squares? )?(?:to the )?(right|left|up|down)\b/g)].map(m => [m[2], +m[1]]);
    const DV = { right: [1, 0], left: [-1, 0], up: [0, 1], down: [0, -1] }, go = (p, [d, n]) => [p[0] + DV[d][0] * n, p[1] + DV[d][1] * n];
    /* ---- lines, segments, rays */
    if (/line segments and rays/.test(title)) {
      const N = named.filter(p => p[2].length === 1); if (N.length < 2) return null; const [A, B, C] = N, nm = A[2] + B[2];
      const jobs = [...Q.matchAll(/draw a (line segment|line|ray)\b/g)].map(m => m[1]), kd = jobs[0] || (/line segment/.test(ANS) ? 'line segment' : /\bray\b/.test(ANS) ? 'ray' : /\bline\b/.test(ANS) ? 'line' : ''); if (!kd || C && jobs.length !== 2) return null;
      const L = (p, z, k, c) => ({ a: p, b: z, k, c }), base = { k: 'ln', X: s.C, Y: s.R, pts: N }, what = { 'line segment': 'It has 2 endpoints. It stops at both ends.', ray: 'It has 1 endpoint. It goes on forever 1 way.', line: 'It goes on forever both ways.' };
      const st = [], end = SM.end(what[kd], kd === 'line' ? 'A line: <b>2</b> arrows.' : kd === 'ray' ? 'A ray: 1 endpoint, <b>1</b> arrow.' : 'A segment: 2 endpoints, <b>no</b> arrows.');
      if (jobs.length) {
        st.push({ say: `Find the points ${y(A[2])} and ${y(B[2])}.`, D: base, mo: ['pt:*'] });
        st.push({ say: kd === 'ray' ? `Start at ${o(A[2])}. Draw a straight line through ${B[2]}.` : `Draw a straight line from ${o(A[2])} to ${o(B[2])}.`, D: { ...base, L: [L(A, B, 'line segment', 'o')] }, mo: ['ln:0'] });
        if (!C) { st.push({ say: `${kd === 'line' ? 'Go on past both points. Put an arrow at each end.' : kd === 'ray' ? `Go on past ${B[2]}. Put 1 arrow at that end.` : `Stop at ${A[2]} and at ${B[2]}. No arrows.`} It is ${a(`${kd} ${nm}`)}.` + end, D: { ...base, L: [L(A, B, kd, 'b')] }, mo: kd === 'line segment' ? ['ring'] : ['ext:0'] }); }
        else { st.push({ say: `Go on past ${B[2]}. Put 1 arrow at that end. It is ${o('ray ' + nm)}.`, D: { ...base, L: [L(A, B, 'ray', 'o')] }, mo: ['ext:0'] }); st.push({ say: `Now draw from ${B[2]} to ${C[2]}. Stop at both points. It is ${a('line segment ' + B[2] + C[2])}.` + SM.end('A ray goes on 1 way. A segment stops at both ends.', 'A ray: <b>1</b> arrow. A segment: no arrows.'), D: { ...base, L: [L(A, B, 'ray', 'o'), L(B, C, jobs[1], 'b')] }, mo: ['ln:1'] }); }
        return { kind: 'draw a ' + kd, eq: eqA('Draw', C ? `ray ${nm}, line segment ${B[2]}${C[2]}` : `${kd} ${nm}`), steps: st };
      }
      if (!/circle the name|name the|says/.test(Q)) return null; const v = /says/.test(Q) ? V(/says this is a line segment/.test(Q) ? kd === 'line segment' : NaN) : '';
      const e1 = kd === 'line' ? 'an arrow: it goes on' : 'a point: it stops', e2 = kd === 'line segment' ? 'a point: it stops' : 'an arrow: it goes on';
      return { kind: 'name a line', eq: eqA('The name', `${kd} ${nm}`), steps: [{ say: `Look at the end near ${y(A[2])}. It is ${e1}.`, D: { ...base, L: [L(A, B, kd, 'k')], at: 0 }, mo: ['at'] }, { say: `Look at the end near ${y(B[2])}. It is ${e2}.`, D: { ...base, L: [L(A, B, kd, 'k')], at: 1 }, mo: ['at'] }, { say: `It is ${a(`${kd} ${nm}`)}.${v}` + end, D: { ...base, L: [L(A, B, kd, 'b')] }, mo: ['ln:0'] }] };
    }
    const AX = { k: 'ax', X: s.C, Y: s.R * (s.ys || 1) }, leg = (p, z, c, t) => ({ p, z, c, t }), why2 = 'The first number is across. The second is up.';
    const legs = p => [leg([0, 0], [p[0], 0], 'o', p[0]), leg([p[0], 0], p, 'g', p[1])], PT = (p, c, t) => [p[0], p[1], t == null ? p[2] || '' : t, c];
    /* ---- a line graph: up from the bottom, across to the side */
    if (/time \(|month|weeks\)|how tall/.test(Q) && s.coords && all.length && all.length < 3 && !/draw a line graph/.test(Q)) {
      const mon = /janfebmar/.test(Q) ? ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'] : null, long = ['', 'January', 'February', 'March', 'April', 'May', 'June'], u = /°c/.test(Q) ? '°C' : /km/.test(Q) ? ' km' : /liters/.test(Q) ? ' liters' : /cm/.test(Q) ? ' cm' : '', un = (Q.match(/time \((hour|week|minute)s\)/) || [])[1] || 'month';
      const YR = s.R * (s.ys || 1), sy = YR <= 12 ? 1 : YR <= 16 ? 2 : YR <= 20 ? 4 : YR <= 40 ? 5 : 10, X = Math.max(5, ...all.map(p => p[0])), G = { k: 'ax', X, Y: YR, sy, sx: 1, graph: 1, mon, yl: u.trim() }, nx = p => mon ? long[p[0]] : p[0] + ' ' + un + (p[0] === 1 ? '' : 's'), up = p => leg([p[0], 0], p, 'o', ''), ac = p => leg(p, [0, p[1]], 'g', '');
      const [p, z] = all, e = { D: 0 }; void e;
      if (/circle the month/.test(Q)) { if (!okW(long[p[0]].toLowerCase())) return null; return { kind: 'read a graph', eq: eqA('The month', long[p[0]]), steps: [{ say: `Find ${y(p[1] + u)} on the side.`, D: { ...G, hy: p[1] }, mo: ['hy'] }, { say: `Go across to the point on London's line.`, D: { ...G, hy: p[1], pts: [PT(p, 'g')], L: [leg([0, p[1]], p, 'g', '')] }, mo: ['leg:0', 'pt:0'] }, { say: `Go down to the month: ${a(long[p[0]])}.` + SM.end('The bottom shows the months.', `<b>${p[1]}</b> degrees in <b>${long[p[0]]}</b>.`), D: { ...G, hy: p[1], hx: p[0], pts: [PT(p, 'b')], L: [leg([0, p[1]], p, 'g', ''), leg(p, [p[0], 0], 'o', '')] }, mo: ['leg:1', 'hx'] }] }; }
      const one = (q0, c) => [{ say: `Find ${y(nx(q0))} on the bottom. Go straight up to the point.`, D: { ...G, hx: q0[0], pts: [PT(q0, 'o')], L: [up(q0)] }, mo: ['hx', 'leg:0', 'pt:0'] }];
      if (!z) { if (/\d/.test(src) && !new RegExp(`(^|\\D)${p[1]}\\b`).test(src) && I.tf !== true) return null; const c = (Q.match(/has (?:gone )?(\d+)/) || [])[1], v = I.tf != null ? V(+c === p[1]) : c && +c !== p[1] ? ` Not ${c}${u}.` : '';
        const at = mon ? `in ${long[p[0]]}` : `after ${nx(p)}`; return { kind: 'read a graph', eq: eqA(cap(at), p[1] + u), steps: [...one(p), { say: 'Now go across to the side. Stop at the number.', D: { ...G, hx: p[0], pts: [PT(p, 'g')], L: [up(p), ac(p)] }, mo: ['leg:1'] }, { say: `The side shows ${a(p[1] + u)}.${v}` + SM.end(sy > 1 ? `The numbers on the side go up in ${sy}s.` : 'The side shows how much.', `${cap(at)}: <b>${p[1]}</b>${u === '°C' ? ' degrees' : u}.`), D: { ...G, hx: p[0], hy: p[1], pts: [PT(p, 'b')], L: [up(p), ac(p)] }, mo: ['hy'] }] }; }
      const S = [{ say: `Find ${y(nx(p))}. Go up to the point, then across: ${o(p[1] + u)}.`, D: { ...G, hx: p[0], hy: p[1], pts: [PT(p, 'o')], L: [up(p), ac(p)] }, mo: ['leg:0', 'pt:0', 'leg:1', 'hy'] }];
      const same = p[0] === z[0], d = Math.abs(p[1] - z[1]), hi = Math.max(p[1], z[1]), lo = Math.min(p[1], z[1]);
      S.push({ say: `Find ${same ? "London's point in " + nx(z) : y(nx(z))}. Go up, then across: ${g(z[1] + u)}.`, D: { ...G, hx: z[0], hy: z[1], pts: [PT(p, 'o'), PT(z, 'g')], L: [{ ...ac(p), c: 'o' }, { ...up(z), c: 'g' }, ac(z)] }, mo: ['leg:1', 'pt:1', 'leg:2', 'hy'] });
      if (!d) { const w = /stops losing/.test(Q) ? `from ${p[0]} to ${z[0]} minutes` : /what happens between/.test(Q) ? 'the bike stops' : ''; if (!w || !src.includes(w)) return null; S.push({ say: `The 2 points are level: ${p[1]} and ${z[1]}. Nothing changes. It is ${a(w)}.` + SM.end('A flat line means no change.', 'A <b>flat</b> line: no change.'), D: { ...G, pts: [PT(p, 'b'), PT(z, 'b')], L: [leg(p, z, 'b', '')] }, mo: ['leg:0'] }); return { kind: 'read a graph', eq: eqA('The line is flat', w), steps: S }; }
      if (!okW(d)) return null; S.push({ say: `Subtract: ${hi} − ${lo} = ${a(d + u)}.` + SM.end('Subtract to find the difference.', `${hi} minus ${lo} is <b>${d}</b>.`), D: { ...G, pts: [PT(p, 'o'), PT(z, 'g')], L: [{ ...ac(p), c: 'o' }, ac(z)], br: [lo, hi, d] }, mo: ['br'] });
      return { kind: 'read a graph', eq: eqA('The difference', d + u), steps: S };
    }
    if (s.coords) {
      const cfgMv = s.route ? s.route.split(',').map(x => x.trim().match(/^(\d+) (right|left|up|down)$/)).filter(Boolean).map(m => [m[2], +m[1]]) : [], st0 = s.char === 'none' ? all[0] : s.st;
      /* one fact about a pair */
      const f1 = Q.match(/in \((\d+), ?(\d+)\), which number (is the y|comes first)/); if (f1) { const p = [+f1[1], +f1[2]], fy = /y/.test(f1[3]), r = fy ? p[1] : p[0]; if (!okW(r)) return null;
        const S = [{ say: `The first number is across: ${o(p[0])}.${fy ? ' It is x.' : ''}`, D: { ...AX, L: legs(p).slice(0, 1) }, mo: ['leg:0'] }, { say: `The second number is up: ${g(p[1])}.${fy ? ' It is y.' : ''}`, D: { ...AX, L: legs(p), pts: [PT(p, 'g', '')] }, mo: ['leg:1', 'pt:0'] }, { say: `${fy ? 'The y-coordinate is' : 'The number that comes first is'} ${a(r)}.` + SM.end(why2, '<b>Across</b> first. Then <b>up</b>.'), D: { ...AX, L: legs(p), pts: [PT(p, 'b', pr(p))] }, mo: ['light'] }]; return { kind: 'across, then up', eq: eqA(fy ? 'y' : 'First', r), steps: S }; }
      if (/which axis goes up/.test(Q)) { if (!/y-axis goes up/.test(src)) return null; return { kind: 'the axes', eq: eqA('Goes up', 'the y-axis'), steps: [{ say: `Start at 0. The ${o('x-axis')} goes across.`, D: { ...AX, L: [leg([0, 0], [s.C, 0], 'o', '')] }, mo: ['leg:0'] }, { say: `Start at 0 again. The ${a('y-axis')} goes up. Circle the y-axis.` + SM.end('x is across. y is up.', '<b>x</b>: across. <b>y</b>: up.'), D: { ...AX, L: [leg([0, 0], [s.C, 0], 'o', ''), leg([0, 0], [0, s.R], 'b', '')] }, mo: ['leg:1'] }] }; }
      if (/how far across/.test(Q)) { const p = s.char === 'none' ? all[0] : s.goal; if (!p || p[1] || !okW(p[0])) return null; return { kind: 'across, then up', eq: eqA('Across', p[0]), steps: [{ say: `Start at 0. The dot is on the x-axis.`, D: { ...AX, pts: [PT(p, 'o', '')] }, mo: ['pt:0'] }, { say: `Count the jumps across: ${cnt(p[0])}. It is ${a(p[0])} across.` + SM.end('Each jump is 1.', `The dot is <b>${p[0]}</b> across.`), D: { ...AX, pts: [PT(p, 'b', '')], L: [leg([0, 0], p, 'b', p[0])] }, mo: ['leg:0'] }] }; }
      /* length and width */
      if (/length and the width/.test(Q) && all.length === 4) { const xs = all.map(p => p[0]), ys = all.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), l = x1 - x0, w = y1 - y0; if (!okW(l) || !okW(w)) return null; const B = { ...AX, poly: [{ p: all, c: 'y' }], pts: all.map(p => PT(p, 'y', pr(p))) };
        return { kind: 'length and width', eq: eqA('Length, width', `${l}, ${w}`), steps: [{ say: 'Look at the 4 vertices of the rectangle.', D: B, mo: ['pt:*', 'poly:0'] }, { say: `Length: go across from ${x0} to ${x1}. ${x1} − ${x0} = ${o(l)}.`, D: { ...B, L: [leg([x0, y0], [x1, y0], 'o', l)] }, mo: ['leg:0'] }, { say: `Width: go up from ${y0} to ${y1}. ${y1} − ${y0} = ${g(w)}. The length is ${a(l)} and the width is ${a(w)}.` + SM.end('Subtract the coordinates to find a side.', `Length <b>${l}</b>. Width <b>${w}</b>.`), D: { ...B, L: [leg([x0, y0], [x1, y0], 'o', l), leg([x1, y0], [x1, y1], 'g', w)] }, mo: ['leg:1'] }] }; }
      /* slide a point or a shape; describe a slide */
      const tr = /translat|moves? \d+ (right|left|up|down)|right and .*up|squares? right|how many squares from a to b/.test(Q + ' ') && !/reflect/.test(Q);
      if (tr && !/make a|design/.test(Q)) {
        const ask = /describe|complete the translation|how many squares|right and up|says: “a to b/.test(Q);
        if (ask) {
          const A = s.char === 'none' ? all[0] : s.st, B = s.char === 'none' ? all[1] : s.goal || (cfgMv.length ? cfgMv.reduce(go, s.st) : null); if (!A || !B || all.length > 2 && s.char === 'none') return null;
          const dx = B[0] - A[0], dy = B[1] - A[1], ln = (Q.match(/from ([a-z]) to ([a-z])\b/) || Q.match(/“([a-z]) to ([a-z])\b/) || ['', 'a', 'b']).slice(1).map(z => z.toUpperCase()), wx = dx > 0 ? 'right' : 'left', wy = dy > 0 ? 'up' : 'down', nonum = /xy[−\d]*−/.test(Q) || /says: “a to b/.test(Q);
          if (ANS && (dx && !okW(Math.abs(dx)) || dy && !okW(Math.abs(dy))) || nonum && !/squares/.test(ANS)) return null;
          const D0 = { ...AX, nonum, pts: [PT(A, 'y', ln[0]), PT(B, 'y', ln[1])] }, M = [A, [B[0], A[1]], B], res = [dx && `${Math.abs(dx)} ${wx}`, dy && `${Math.abs(dy)} ${wy}`].filter(Boolean).join(', '), lx = leg(M[0], M[1], 'o', Math.abs(dx)), ly = leg(M[1], M[2], 'g', Math.abs(dy));
          const fin = v => `${/how many/.test(Q) ? `It is ${a(sq(Math.abs(dx || dy)))}` : `The translation is ${a(res)}`}.${v}` + SM.end('Count the jumps, not the dots.', res.split(', ').map(z => z.replace(/(\d+)/, '<b>$1</b>')).join(', then ') + '.'), S = [{ say: `Start at ${y(ln[0])}. We go to ${y(ln[1])}.`, D: D0, mo: ['pt:*'] }], cl = Q.match(/is (\d+) squares? right and (\d+) squares? up/), v = cl ? V(+cl[1] === dx && +cl[2] === dy) : '';
          if (dx) S.push({ say: `Count the jumps ${wx}: ${o(Math.abs(dx))}.${dy ? '' : ' ' + fin(v)}`, D: { ...D0, L: [lx] }, mo: ['leg:0'] }); if (dy) S.push({ say: `Count the jumps ${wy}: ${g(Math.abs(dy))}. ${fin(v)}`, D: { ...D0, L: dx ? [lx, ly] : [ly] }, mo: ['leg:' + (dx ? 1 : 0)] });
          return { kind: 'describe a slide', eq: eqA(`${ln[0]} to ${ln[1]}`, res), steps: S };
        }
        let M = mv.length ? mv : cfgMv, shape = qp.length > 2 ? qp : s.char === 'none' && all.length > 2 ? all.map(p => [p[0], p[1]]) : null; const back = /find where it started/.test(Q); if (!M.length || M.length > 2 || !cfgMv.length && !mv.length) return null;
        if (back) M = M.map(([d, n]) => [{ right: 'left', left: 'right', up: 'down', down: 'up' }[d], n]); if (/triangle|rectangle|shape|quadrilateral/.test(Q) && !shape || /−\d/.test(ANS)) return null;
        if (/says/.test(Q)) shape = null;
        if (shape) { const e = shape.map(p => M.reduce(go, p)); if (!e.every(has)) return null; const V0 = { ...AX, X: Math.max(s.C, ...e.map(p => p[0])), Y: Math.max(s.R, ...e.map(p => p[1])) }, S = [{ say: `Look at the ${shape.length === 3 ? 'triangle' : 'shape'}. It has ${shape.length} vertices.`, D: { ...V0, poly: [{ p: shape, c: 'y' }], pts: shape.map(p => PT(p, 'y', pr(p))) }, mo: ['poly:0', 'pt:*'] }]; let cur = shape;
          M.forEach((m, i) => { const nx = cur.map(p => go(p, m)), last = i === M.length - 1, ch = /right|left/.test(m[0]) ? 'x' : 'y', pm = /right|up/.test(m[0]) ? 'Add' : 'Subtract'; S.push({ say: `Slide every vertex ${(i ? g : o)(m[1] + ' ' + m[0])}. ${pm} ${m[1]} ${pm === 'Add' ? 'to' : 'from'} each ${ch}.`, D: { ...V0, poly: [{ p: shape, c: 'w', dash: 1 }, { p: nx, c: i ? 'g' : 'o' }], L: [leg(cur[0], nx[0], i ? 'g' : 'o', m[1])] }, mo: ['slide:1:' + (cur[0][0] - nx[0][0]) + ':' + (cur[0][1] - nx[0][1]), 'leg:0'] }); cur = nx; void last; });
          S.push({ say: `The new vertices are ${a(e.map(pr).join(' '))}.` + SM.end('Every vertex moves the same way.', 'Same shape. Same size. New <b>place</b>.'), D: { ...V0, poly: [{ p: shape, c: 'w', dash: 1 }, { p: e, c: 'b' }], pts: e.map(p => PT(p, 'b', pr(p))) }, mo: ['pt:*'] }); return { kind: 'slide a shape', eq: eqA('New vertices', e.map(pr).join(' ')), steps: S }; }
        const A = qp[0] && !back ? qp[0] : back ? qp[0] : st0; if (!A) return null; const E = M.reduce(go, A); if (E.some(z => z < 0) || /\(\d/.test(src) && !has(E)) return null; if (ANS && !has(E)) return null; const V0 = { ...AX, X: Math.max(Math.min(s.C, 11), A[0], E[0]), Y: Math.max(Math.min(s.R, 11), A[1], E[1]) };
        const cl = tf && qp.slice(1).find(p => pr(p) !== pr(A)), v = I.tf != null || /yes ?no/.test(Q) ? V(!!cl && pr(cl) === pr(E)) : cl && pr(cl) !== pr(E) ? ` Not ${pr(cl)}.` : ''; const S = [{ say: `${back ? 'It ends at' : 'Start at'} ${y(pr(A))}.${back ? ' Work backwards.' : ''}`, D: { ...V0, pts: [PT(A, 'y', pr(A))] }, mo: ['pt:0'] }]; let cur = A; const L = [];
        M.forEach((m, i) => { const nx = go(cur, m), h = /right|left/.test(m[0]), pm = /right|up/.test(m[0]) ? '+' : '−'; L.push(leg(cur, nx, i ? 'g' : 'o', m[1])); S.push({ say: `${back ? 'Go back' : 'Go'} ${(i ? g : o)(m[1] + ' ' + m[0])}. ${h ? 'x' : 'y'} changes: ${cur[h ? 0 : 1]} ${pm} ${m[1]} = ${nx[h ? 0 : 1]}.`, D: { ...V0, L: L.slice(), pts: [PT(A, 'y', pr(A)), PT(nx, i ? 'g' : 'o', '')] }, mo: ['leg:' + i, 'pt:1'] }); cur = nx; });
        S.push({ say: `${back ? 'It started at' : 'The new point is'} ${a(pr(E))}.${v}` + SM.end('Right and left change x. Up and down change y.', `${pr(A)} moves to <b>${pr(E)}</b>.`), D: { ...V0, L, pts: [PT(A, 'y', pr(A)), PT(E, 'b', pr(E))] }, mo: ['pt:1'] }); return { kind: 'slide a point', eq: eqA(back ? 'The start' : 'New point', pr(E)), steps: S };
      }
      const c = s.char === 'none' || all.length ? all : s.goal ? [s.goal] : cfgMv.length ? [cfgMv.reduce(go, s.st)] : []; if (!c.length || /turned|joins \(/.test(Q)) return null;
      /* is it (5, 2) or (2, 5)? */
      const cl = tf && !/corner|rectangle|square/.test(Q) && c.length === 2 && c.find(p => Q.includes(pr(p)) && !flat.startsWith('no.' + pr(p))), tru = cl && c.find(p => p !== cl); if (cl) { if (!has(tru)) return null; const v = V(false), tb = /column|table|term/.test(Q);
        return { kind: 'order matters', eq: eqA('The pair', pr(tru)), steps: [{ say: `${tb ? 'Read the column.' : 'Start at 0.'} Go across ${o(tru[0])}. Then go up ${g(tru[1])}.`, D: { ...AX, L: legs(tru), pts: [PT(tru, 'g', '')] }, mo: ['leg:0', 'leg:1', 'pt:0'] }, { say: `${y(pr(cl))} is across ${cl[0]}, up ${cl[1]}. It is a different place.`, D: { ...AX, L: legs(cl).map(z => ({ ...z, c: 'y' })), pts: [PT(tru, 'g', ''), PT(cl, 'y', pr(cl))] }, mo: ['leg:0', 'leg:1', 'pt:1'] }, { say: `The pair is ${a(pr(tru))}.${v}` + SM.end(why2, '<b>Across</b> first. Then <b>up</b>.'), D: { ...AX, L: legs(tru), pts: [PT(tru, 'b', pr(tru)), PT(cl, 'y', '')] }, mo: ['light'] }] }; }
      if (tf) return null;
      /* a new point on the same line */
      if (/new point on the same line/.test(Q) && c.length === 2) { const h = c[0][1] === c[1][1], [A, B] = c, N = h ? [Math.min(s.C, B[0] + 3), B[1]] : [B[0], Math.min(s.R, B[1] + 2)], k = h ? 'y' : 'x', val = h ? A[1] : A[0], B0 = { ...AX, pts: [PT(A, 'y', A[2]), PT(B, 'y', B[2])] };
        return { kind: 'on the same line', eq: eqA('New point', pr(N)), steps: [{ say: `Look at ${A[2]} ${pr(A)} and ${B[2]} ${pr(B)}. Both have ${k} = ${o(val)}.`, D: B0, mo: ['pt:*'] }, { say: `Draw the line through them. Every point on it has ${k} = ${o(val)}.`, D: { ...B0, L: [leg(h ? [0, val] : [val, 0], h ? [s.C, val] : [val, s.R], 'o', '')] }, mo: ['leg:0'] }, { say: `Pick 1 more point on the line. For example: ${a(pr(N))}.` + SM.end(`Any point with ${k} = ${val} is right.`, `Same line. Same <b>${k}</b>.`), D: { ...B0, L: [leg(h ? [0, val] : [val, 0], h ? [s.C, val] : [val, s.R], 'o', '')], pts: B0.pts.concat([PT(N, 'b', pr(N))]) }, mo: ['pt:2'] }] }; }
      /* 2 corners of a square: 2 ways */
      if (/2 (corners|vertices) of a square/.test(Q) && c.length === 2) { const [A, B] = c, v = A[0] === B[0], n = Math.abs(v ? A[1] - B[1] : A[0] - B[0]), w = sg => [A, B].map(p => v ? [p[0] + sg * n, p[1]] : [p[0], p[1] + sg * n]), W = [[1, w(1)], [-1, w(-1)]].filter(z => z[1].every(p => p[0] >= 0 && p[1] >= 0 && p[0] <= s.C && p[1] <= s.R)); if (!W.length || !W.every(z => z[1].every(has))) return null;
        const nm = sg => v ? (sg > 0 ? 'right' : 'left') : sg > 0 ? 'up' : 'down', B0 = { ...AX, pts: [PT(A, 'y', pr(A)), PT(B, 'y', pr(B))] }, two = /2 ways/.test(Q), S = [{ say: `These are 2 corners of 1 side. The side is ${y(n)} long.`, D: { ...B0, L: [leg(A, B, 'y', n)] }, mo: ['pt:*', 'leg:0'] }];
        const res = z => z[1].map(pr).join(' and '); W.forEach((z, i) => { const last = i === W.length - 1; S.push({ say: `${i ? 'Or go' : 'Every side is ' + n + '. Go'} ${n} ${nm(z[0])} from each corner: ${(last ? a : o)(res(z))}.${last ? SM.end('A square has 4 equal sides.', `Each side is <b>${n}</b> long.`) : ''}`, D: { ...B0, L: z[1].map((p, k) => leg([A, B][k], p, last ? 'b' : 'o', k ? '' : n)), poly: [{ p: [A, B, z[1][1], z[1][0]], c: last ? 'b' : 'o' }], pts: B0.pts.concat(z[1].map(p => PT(p, last ? 'b' : 'o', pr(p)))) }, mo: ['leg:*', 'pt:2+', 'poly:0'] }); });
        return { kind: 'corners of a square', eq: eqA('The other 2', two ? W.map(res).join(', or ') : res(W[0]) + (W[1] ? ', or ' + res(W[1]) : '')), steps: S }; }
      /* the missing corner: straight above or below one corner, level with another */
      if (/rectangle|square|right triangle|corners|vertices of|coordinates of a, b and c/.test(Q) && !/perimeter|area|name the shape|join them/.test(Q)) {
        const Gv = c.filter(p => (!p[2] || /find d|4th vertex\?/.test(Q)) && (qp.some(z => pr(z) === pr(p)) || !qp.length || /find d/.test(Q)) && p[2] !== '?').map(p => [p[0], p[1], p[2]]); let U = c.filter(p => !Gv.some(z => pr(z) === pr(p)));
        if (Gv.length < 2) return null; if (Gv.length === 3 && !U.length) { const one = k => Gv.map(p => p[k]).find((z, _, l) => l.filter(q => q === z).length === 1), n = [one(0), one(1), (Q.match(/find ([a-z])\b/) || ['', ''])[1].toUpperCase()]; if (n[0] == null || n[1] == null) return null; U = [n]; }
        if (!U.length || U.length > 3 || !U.every(has)) return null; const F = U.map(u => [Gv.find(p => p[0] === u[0]), Gv.find(p => p[1] === u[1])]); if (F.some(f => !f[0] || !f[1])) return null;
        const gp = Gv.map(p => PT(p, 'y', p[2] ? p[2] : pr(p))), B0 = { ...AX, pts: gp }, S = [{ say: `Look at the corners we know: ${list(Gv.map(p => y(pr(p))))}.`, D: B0, mo: ['pt:*'] }], nmU = u => u[2] && u[2] !== '?' ? u[2] : U.length > 1 ? 'This corner' : 'The missing corner', done = [];
        const hull = ps => { const cx = ps.reduce((x, p) => x + p[0], 0) / ps.length, cy = ps.reduce((x, p) => x + p[1], 0) / ps.length; return ps.slice().sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx)); };
        U.forEach((u, i) => { const [fx, fy] = F[i], L = [leg(fx, u, 'o', ''), leg(fy, u, 'g', '')], last = i === U.length - 1, ab = fx[1] > u[1] ? 'below' : 'above', col = last ? 'b' : 'o', shp = hull(Gv.concat(U)), fin = `${nmU(u)} is ${last ? a(pr(u)) : o(pr(u))}.`, E = SM.end('The sides go straight up and straight across.', `Same x. Same y: <b>${pr(u)}</b>.`), pts = gp.concat(done.map(p => PT(p, 'b', pr(p))), [PT(u, col, pr(u))]);
          if (U.length === 1) { S.push({ say: `${nmU(u)} is straight ${ab} ${pr(fx)}. So x = ${o(u[0])}.`, D: { ...B0, L: [leg(fx, u, 'o', '')] }, mo: ['leg:0'] }); S.push({ say: `It is level with ${pr(fy)}. So y = ${g(u[1])}.`, D: { ...B0, L, pts: gp.concat([PT(u, 'g', '')]) }, mo: ['leg:1', 'pt:last'] }); S.push({ say: fin + E, D: { ...B0, pts, poly: [{ p: shp, c: 'b' }] }, mo: ['poly:0', 'pt:last'] }); }
          else S.push({ say: `${nmU(u)} is straight ${ab} ${pr(fx)}: x = ${u[0]}. It is level with ${pr(fy)}: y = ${u[1]}. ${fin}${last ? E : ''}`, D: { ...B0, L, pts, poly: last && Gv.length + U.length === 4 ? [{ p: shp, c: 'b' }] : [] }, mo: ['leg:0', 'leg:1', 'pt:last'] }); done.push(u); });
        return { kind: 'the missing corner', eq: eqA(U.length === 1 && U[0][2] ? U[0][2] : U.length === 1 ? 'The corner' : 'The corners', U.map(pr).join(' ')), steps: S };
      }
      if (/perimeter|area/.test(Q)) return null;
      /* count the vertices, name the shape */
      const polyN = ps => { if (ps.length === 4) { const d = (p, q) => (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2, e = ps.map((p, i) => d(p, ps[(i + 1) % 4])), rt = ps.every((p, i) => { const q = ps[(i + 1) % 4], r = ps[(i + 3) % 4]; return (q[0] - p[0]) * (r[0] - p[0]) + (q[1] - p[1]) * (r[1] - p[1]) === 0; }); return rt ? (e.every(z => z === e[0]) ? 'square' : 'rectangle') : 'quadrilateral'; } return { 3: 'triangle', 5: 'pentagon', 6: 'hexagon' }[ps.length]; };
      if (/count the vertices/.test(Q)) { const n = c.length, w = n === 4 ? 'quadrilateral' : polyN(c); if (!w || !okW(w)) return null; return { kind: 'name the shape', eq: eqA('The shape', w), steps: [{ say: 'A vertex is a corner. Look at the shape.', D: { ...AX, poly: [{ p: c, c: 'y' }] }, mo: ['poly:0'] }, { say: `Count each vertex once: ${o(cnt(n))}.`, D: { ...AX, poly: [{ p: c, c: 'y' }], pts: c.map((p, i) => PT(p, 'o', i + 1)) }, mo: ['pt:*'] }, { say: `${n} vertices: it is ${a(an(w))}.` + SM.end(`${cap(an(w))} has ${n} vertices and ${n} sides.`, `<b>${n}</b> vertices: ${an(w)}.`), D: { ...AX, poly: [{ p: c, c: 'b' }], pts: c.map((p, i) => PT(p, 'b', i + 1)) }, mo: ['light'] }] }; }
      const join = /join/.test(Q), shp = join && /name the shape/.test(Q), pairs2 = /column|ordered pair|make an|write the pairs|add \d/.test(Q), plotQ = /\bplot\b/.test(Q) || pairs2 || /line graph/.test(Q);
      if (plotQ && c.length >= 2 || plotQ && /plot/.test(Q)) {
        if (c.length > 6 || !shp && !join && !pairs2 && !/line graph/.test(Q) && c.length > 4) return null; const next = /next pair/.test(Q), pp = next ? c.slice(0, -1) : c, w = shp ? polyN(pp) : ''; if (shp && (!w || /triangle|rectangle|square|quad/.test(src) && !okW(w) && !okW('right triangle'))) return null;
        const max = shp ? 4 : join || pairs2 || /line graph/.test(Q) ? 2 : 4, lead = pp.slice(0, max === 4 && pp.length > 4 ? 3 : max), rest = pp.slice(lead.length), tb = /column|term/.test(Q), yk = AX.Y > 12 ? (AX.Y > 24 ? 5 : 2) : 1, A0 = { ...AX, sy: yk }, nm = p => p[2] ? p[2] + ' ' : '', S = lead.map((p, i) => ({ say: `${tb ? `Column ${i + 1}: x is ${p[0]}, y is ${p[1]}. ` : ''}${p[2] ? `${p[2]} ${pr(p)}` : `Plot ${pr(p)}`}: across ${o(p[0])}, then up ${g(p[1])}.`, D: { ...A0, L: legs(p), pts: pp.slice(0, i + 1).map((q, k) => PT(q, k === i ? 'g' : 'y', nm(q) + (shp || pp.length < 5 ? pr(q) : ''))) }, mo: ['leg:0', 'leg:1', 'pt:' + i] }));
        if (rest.length) S.push({ say: `Do the same for the other points: ${rest.map(pr).join(', ')}.`, D: { ...A0, pts: pp.map(q => PT(q, 'y', '')) }, mo: ['pt:' + lead.length + '+'] });
        const dx = pp[1] && pp[1][0] - pp[0][0], dy = pp[1] && pp[1][1] - pp[0][1], line = pp.length > 2 && pp.every((p, i) => !i || p[0] - pp[i - 1][0] === dx && p[1] - pp[i - 1][1] === dy), lb = pp.map(q => PT(q, 'b', pp.length < 5 ? nm(q) + pr(q) : ''));
        if (shp) S.push({ say: `Join them in order. ${pp.length} vertices: it is ${a(an(okW('right triangle') ? 'right triangle' : w))}.` + SM.end(w === 'square' ? '4 equal sides and 4 right angles.' : w === 'rectangle' ? 'It has 4 right angles.' : okW('right triangle') ? '3 sides and 1 right angle.' : `It has ${pp.length} sides.`, 'Plot. Join in order. Name <b>it</b>.'), D: { ...A0, poly: [{ p: pp, c: 'b' }], pts: lb }, mo: ['poly:0', 'light'] });
        else if (next) { const N = c[c.length - 1]; if (!line || !has(N)) return null; S.push({ say: `Next pair: ${pp[pp.length - 1][0]} + ${dx} = ${N[0]} and ${pp[pp.length - 1][1]} + ${dy} = ${N[1]}: ${a(pr(N))}.` + SM.end('Use each rule 1 more time.', `x: add <b>${dx}</b>. y: add <b>${dy}</b>.`), D: { ...A0, open: pp.concat([N]), pts: pp.map(q => PT(q, 'y', '')).concat([PT(N, 'b', pr(N))]) }, mo: ['open', 'pt:last'] }); }
        else if (line && (join || pairs2)) { if (!/straight line/.test(src) && !pp.every(has) && !pp.slice(1).every(has)) return null; const rules = /two rules/.test(Q); S.push({ say: `${rules ? `Each time x goes up ${dx} and y goes up ${dy}. The rules: ${a(`x: add ${dx}, y: add ${dy}`)}` : join ? `Join them. The points make ${a('a straight line')}` : `The pairs are ${a(pp.map(pr).join(' '))}`}.` + SM.end(`Each time x goes up ${dx} and y goes up ${dy}.`, 'The points make a straight <b>line</b>.'), D: { ...A0, open: pp, pts: lb }, mo: ['open'] }); }
        else if (/line graph|join/.test(Q)) S.push({ say: `Join the points in order. This is ${a('the line graph')}.` + SM.end('The line shows how the numbers change.', 'Plot the points. Then <b>join</b> them.'), D: { ...A0, open: pp, pts: lb }, mo: ['open'] });
        else { if (rest.length) return null; const l = S[S.length - 1]; l.say = l.say.replace(/\.$/, '') + `. ${a(pp.length > 1 ? 'All the points are plotted' : 'The point is plotted')}.` + SM.end(why2, '<b>Across</b> first. Then <b>up</b>.'); l.D.pts = lb; }
        return { kind: shp ? 'plot and name' : 'plot points', eq: shp ? eqA('The shape', okW('right triangle') ? 'right triangle' : w) : next ? eqA('Next pair', pr(c[c.length - 1])) : line && join ? eqA('The points make', 'a line') : pairs2 && line ? eqA('Pairs', `${pp.length} points`) : eqA('Plot', pp.length > 3 ? `${pp.length} points` : pp.map(p => pr(p)).join(' ')), steps: S.length < 2 && pp.length === 1 ? [{ say: `Start at 0. Go across ${o(pp[0][0])}.`, D: { ...A0, L: legs(pp[0]).slice(0, 1) }, mo: ['leg:0'] }, { ...S[0], mo: ['leg:1', 'pt:0'] }] : S };
      }
      /* read points */
      // a question that is only a picture: the teaching point names the pairs to read
      const told = Q ? [] : c.filter(p => SM.lower(String(((P || {}).note || {}).tp || '')).includes(pr(p)));
      if (told.length > 1 && told.length < 5 || /coordinates|point|p = \(|\bup \d/.test(Q) || !Q && named.length && named.length < 4 && named.every(p => p[2].length === 1) && /across|is at/.test(H)) {
        const R = told.length > 1 ? told : c.slice(0, 4), sameY = told.length === 2 && /same horizontal/.test(SM.lower(P.note.tp)) && R[0][1] === R[1][1]; if (told.length < 2 && (c.length > 4 || !/across|coordinates|p = |right,/.test(Q + H) || /same|vertices|corners|order|line/.test(Q + H) && !Q || Q && !R.every(has))) return null;
        const onA = p => !p[0] ? ' It is on the y-axis, so across is 0.' : !p[1] ? ' It is on the x-axis, so up is 0.' : '', nm = p => p[2] && p[2].length > 2 ? 'The ' + p[2] : p[2] || (Q.match(/point ([a-z])\b(?! )/) || ['', ''])[1].toUpperCase() || (/p = \(/.test(Q) ? 'P' : '');
        if (R.length === 1) { const p = R[0], n = nm(p) || 'The point'; return { kind: 'read a point', eq: eqA(n, pr(p)), steps: [{ say: `Start at 0. Go across: ${o(p[0])}.${!p[0] ? onA(p) : ''}`, D: { ...AX, L: legs(p).slice(0, 1), pts: [PT(p, 'y', nm(p))] }, mo: ['pt:0', 'leg:0'] }, { say: `Then go up to the point: ${g(p[1])}.${p[0] && !p[1] ? onA(p) : ''}`, D: { ...AX, L: legs(p), pts: [PT(p, 'g', nm(p))] }, mo: ['leg:1'] }, { say: `${n} is at ${a(pr(p))}.` + SM.end(why2, '<b>Across</b> first. Then <b>up</b>.'), D: { ...AX, L: legs(p), pts: [PT(p, 'b', (nm(p) ? nm(p) + ' ' : '') + pr(p))] }, mo: ['light'] }] }; }
        return { kind: 'read points', eq: eqA(R.every(p => !p[2]) ? 'The points' : R.map(p => p[2]).join(', '), R.map(pr).join(' ')), steps: [{ say: `Start at 0 each time. Go ${o('across')} first. Then go ${g('up')}.`, D: { ...AX, L: [leg([0, 0], [Math.min(2, s.C), 0], 'o', ''), leg([Math.min(2, s.C), 0], [Math.min(2, s.C), 2], 'g', '')], pts: R.map(p => PT(p, 'y', p[2])) }, mo: ['pt:*', 'leg:0', 'leg:1'] }].concat(R.map((p, i) => ({ say: `${nm(p) || 'Point ' + (i + 1)}: across ${o(p[0])}, up ${g(p[1])}.${onA(p)} It is ${a(pr(p))}.${sameY && i ? ` Both are ${p[1]} up: they are on ${a('the same horizontal line')}.` : ''}${i === R.length - 1 ? SM.end(why2, '<b>Across</b> first. Then <b>up</b>.') : ''}`, D: { ...AX, L: legs(p), pts: R.map((q, k) => PT(q, k > i ? 'y' : 'b', k > i ? q[2] : q[2] && q[2].length < 3 ? q[2] + ' ' + pr(q) : pr(q))) }, mo: ['leg:0', 'leg:1', 'pt:' + i] }))) };
      }
      return null;
    }
    /* ================ squares ================ */
    const CE = { k: 'ce', C: s.C, R: s.R, items: s.items }, inB = p => p[0] >= 0 && p[1] >= 0 && p[0] < s.C && p[1] < s.R, F = (Q.match(/faces (up|down|left|right)/) || [])[1], face = F ? WORD.indexOf(F) : s.h, kid = s.char, noun = (Q.match(/\b(token|counter|car|bus|star|heart|circle|square|triangle|arrow)\b(?= (moves|faces|to|\d|1))/) || Q.match(/the (token|counter|car|bus|star|heart|circle|square|triangle)/) || [])[1] || 'token';
    /* a path with things on it, in one row: what comes after, where it ends */
    if (s.R === 1 && s.items.length > 2 && /map|after|then|way/.test(Q + title) && !/draw the (?!way)|left|right|between|middle/.test(Q)) {
      const L = s.items.slice().sort((p, q) => p[0] - q[0]), last = L[L.length - 1], nmz = p => nice(p[2]), TR = (x, f) => ({ ...CE, road: 0, tok: [x, 0, 1, 'dot'], trail: Array.from({ length: x + 1 }, (_, i) => [i, 0]), from: f || 0 }), aft = (Q.match(/after the (\w+)/) || [])[1];
      if (aft) { const i = L.findIndex(p => p[2].toLowerCase() === aft), N = L[i + 1]; if (i < 0 || !N || !okW(N[2].toLowerCase())) return null; return { kind: 'along the path', eq: eqA('After ' + nmz(L[i]), N[2]), steps: [{ say: `Walk along the path. Stop at ${y(nmz(L[i]))}.`, D: { ...TR(L[i][0]), hl: [[L[i], 'y']] }, mo: ['hop', 'hl'] }, { say: `Walk on to the next thing. It is ${a(nmz(N))}.` + SM.end('The path shows the order.', `After ${nmz(L[i])}: <b>${nmz(N)}</b>.`), D: { ...TR(N[0], L[i][0]), hl: [[L[i], 'y'], [N, 'b']] }, mo: ['hop', 'hl:1+'] }] }; }
      if (/end of|map leads|draw the way|is going/.test(Q)) { const w = last[2].toLowerCase(); if (!okW(w) && !(w === 'house' && /house/.test(src))) return null; return { kind: 'along the path', eq: eqA('The end', w), steps: [{ say: `Start here, at ${y(nmz(L[0]))}.`, D: { ...TR(0), hl: [[L[0], 'y']] }, mo: ['hl'] }, { say: 'Follow the path. Go to the end.', D: TR(last[0]), mo: ['hop'] }, { say: `The path ends at ${a(nmz(last).replace('the grandma', 'Grandma').replace('the Grandma', 'Grandma'))}.` + SM.end('The last thing on the path is the end.', `The end: <b>${nmz(last)}</b>.`), D: { ...TR(last[0], last[0]), hl: [[last, 'b']] }, mo: ['hl'] }] }; }
    }
    /* find a thing on a picture map */
    if (/find|circle the|where is|show the|explain where/.test(Q) && s.items.length > 1 && !/model|treasure|carpet|house\. sara|\bleft|\bright|between|middle|circle the word|circle the (animal|shape)/.test(Q) && !s.route && !s.goal) {
      const low = p => String(p[2]).toLowerCase(), nx = Q.match(/(next to|above|below|under|beside) the ([a-z ]+?)(?:,|\.|$)/), ref = nx && s.items.find(p => low(p) === nx[2].trim()), rl = { above: 'above', below: 'under', under: 'under' };
      const T0 = nx && !new RegExp(`(find|circle) the (${s.items.map(low).join('|')})`).test(Q) ? s.items.filter(p => p !== ref && okW(low(p)) && ref && (nx[1] === 'above' ? p[1] > ref[1] : /below|under/.test(nx[1]) ? p[1] < ref[1] : p[1] === ref[1])) : s.items.filter(p => new RegExp(`\\b${low(p)}\\b`).test(Q.replace(/(next to|above|below|under|between) the.*/, ''))); void rl;
      const N = T0[0]; if (!N || T0.some(p => low(p) !== low(N)) || T0.length > 1 && nx) return null; const oth = s.items.filter(p => low(p) !== low(N)), pl = /s$/.test(low(N)), is = pl ? 'are' : 'is', nn = low(N) === 'teddy' ? 'Teddy' : cap(nice(low(N)));
      const said = z => +src.includes(`${z[1]} the ${low(z[0])}`), near = oth.map(p => [p, p[0] === N[0] && p[1] < N[1] ? 'above' : p[0] === N[0] && p[1] > N[1] ? 'under' : p[1] === N[1] ? 'next to' : '']).filter(z => z[1] && okW(z[1]) && okW(low(z[0]))).sort((p, q) => said(q) - said(p) || Math.hypot(p[0][0] - N[0], p[0][1] - N[1]) - Math.hypot(q[0][0] - N[0], q[0][1] - N[1]))[0];
      const S = [{ say: 'Look at each thing on the map.', D: { ...CE }, mo: ['look'] }]; if (ref) S[0] = { say: `First find ${nice(low(ref))}.`, D: { ...CE, hl: [[ref, 'y']] }, mo: ['hl'] };
      S.push({ say: `${pl ? 'Here are' : 'Here is'} ${near ? o(nice(low(N)).replace('the teddy', 'Teddy')) : a(nice(low(N)))}.${near ? '' : SM.end('The picture on the map shows the thing.', `I can see <b>${nice(low(N))}</b>.`)}`, D: { ...CE, hl: (ref ? [[ref, 'y']] : []).concat(T0.map(p => [p, near ? 'o' : 'b'])) }, mo: ['hl:' + (ref ? '1+' : '*')] });
      if (near) S.push({ say: `${nn} ${is} ${a(near[1])} ${nice(low(near[0]))}.` + SM.end(near[1] === 'above' ? 'Above means higher.' : near[1] === 'under' ? 'Under means lower.' : 'Next to means at the side.', `${nn} ${is} <b>${near[1]}</b> ${nice(low(near[0]))}.`), D: { ...CE, hl: [[near[0], 'y']].concat(T0.map(p => [p, 'b'])), ar: [{ a: near[0], b: N, c: 'b' }] }, mo: ['ar'] });
      return { kind: 'find it', eq: eqA('Find', low(N)), steps: S };
    }
    /* draw a thing next to another */
    const dn = Q.match(/draw an? (\w+) (?:to the (left|right) of|(above|below)) the (\w+)/); if (dn && s.items.length) { const w = dn[2] || dn[3], B = s.items.find(p => p[2].toLowerCase() === dn[4]), d = { left: [-1, 0], right: [1, 0], above: [0, 1], below: [0, -1] }[w], n = B && [B[0] + d[0], B[1] + d[1], dn[1]]; if (!B || !inB(n) || !okW(w) && /left|right|above|below|under/.test(src)) return null; const I0 = s.items.filter(p => p === B || p[0] !== n[0] || p[1] !== n[1]);
      return { kind: 'draw it there', eq: eqA('Draw the ' + dn[1], w), steps: [{ say: `Find ${nice(B[2])}.`, D: { ...CE, items: I0, hl: [[B, 'y']] }, mo: ['hl'] }, { say: `Go 1 square ${o(dn[2] ? 'to the ' + w : w === 'above' ? 'up' : 'down')}.`, D: { ...CE, items: I0, hl: [[B, 'y'], [n, 'o']], ar: [{ a: B, b: n, c: 'o' }] }, mo: ['ar', 'hl:1+'] }, { say: `Draw ${a('the ' + dn[1])} there.` + SM.end(/left|right/.test(w) ? `${cap(w)} is this way: ${w === 'right' ? '→' : '←'}.` : `${cap(w)} means ${w === 'above' ? 'higher' : 'lower'}.`, `The ${dn[1]} is <b>${w}</b>.`), D: { ...CE, items: I0.concat([n]), hl: [[B, 'y'], [n, 'b']] }, mo: ['item:last'] }] }; }
    if (kid === 'none') {
      const it = n => s.items.find(p => p[2] && p[2].toLowerCase() === n), names = s.items.map(p => p[2].toLowerCase()), D1 = { left: [-1, 0], right: [1, 0], above: [0, 1], below: [0, -1] };
      if (new Set(names).size !== names.length || !names.length) return null;
      const md = /in the middle/.test(Q) && s.items.length === 3, bt = Q.match(/between the (\w+) and the (\w+)/), two = Q.match(/right of the (\w+)\. it is to the left of the (\w+)/); if (md || bt || two || /is between the and the/.test(Q)) {
        const N = md ? s.items[1] : two || bt && !it((Q.match(/the (\w+) is between/) || [])[1]) ? null : it((Q.match(/the (\w+) is between/) || [])[1]);
        let A = md ? s.items[0] : (two || bt) ? it((two || bt)[1]) : N && s.items.find(p => p[0] === N[0] - 1), B = md ? s.items[2] : (two || bt) ? it((two || bt)[2]) : N && s.items.find(p => p[0] === N[0] + 1); if (!A || !B) return null; const M = N || s.items.find(p => p[1] === A[1] && p[0] > Math.min(A[0], B[0]) && p[0] < Math.max(A[0], B[0])); if (!M) return null;
        const res = N && !md ? `${A[2]} and ${B[2]}` : M[2]; if (!(okW(M[2]) || md && /circle b/.test(src)) && !(okW(A[2]) && okW(B[2]))) return null;
        const L = /circle ([a-e])\b/.exec(src), arr = [{ a: A, b: M, c: 'o' }, { a: B, b: M, c: 'o' }];
        return N && !md ? { kind: 'between', eq: eqA('Between', res), steps: [{ say: `Find ${nice(N[2])}.`, D: { ...CE, hl: [[N, 'y']] }, mo: ['hl'] }, { say: `Look on both sides. ${cap(nice(A[2]))} is on 1 side. ${cap(nice(B[2]))} is on the other side.`, D: { ...CE, hl: [[N, 'y'], [A, 'o'], [B, 'o']], ar: [{ a: N, b: A, c: 'o' }, { a: N, b: B, c: 'o' }] }, mo: ['ar', 'hl:1+'] }, { say: `${cap(nice(N[2]))} is between ${a(nice(A[2]))} and ${a(nice(B[2]))}.` + SM.end('Between means in the middle of 2 things.', `<b>Between</b>: 1 on each side.`), D: { ...CE, hl: [[N, 'y'], [A, 'b'], [B, 'b']] }, mo: ['hl'] }] }
          : { kind: 'between', eq: eqA(md ? 'The middle' : 'Between', M[2]), steps: [{ say: two ? `Find ${nice(A[2])}. Look to the right of it.` : `Find the 2 ${md ? 'ends' : 'things'}: ${y(A[2])} and ${y(B[2])}.`, D: { ...CE, hl: two ? [[A, 'y']] : [[A, 'y'], [B, 'y']], ar: two ? [{ a: A, b: M, c: 'o' }] : [] }, mo: ['hl', 'ar'] }, { say: two ? `Find ${nice(B[2])}. Look to the left of it.` : 'Look in from both sides.', D: { ...CE, hl: [[A, 'y'], [B, 'y']], ar: arr }, mo: ['ar'] }, { say: `${cap(nice(M[2]))} is ${two ? 'in both places' : 'in the middle'}. Circle ${L ? L[1].toUpperCase() + ': ' : ''}${a(nice(M[2]))}.` + SM.end('It has 1 thing on each side.', '<b>Between</b>: in the middle.'), D: { ...CE, hl: [[M, 'b']] }, mo: ['hl'] }] };
      }
      const f = Q.match(/circle (all )?the (?:\w+) to the (left|right) of the (\w+)/), rel = Q.match(/the (\w+) is (?:to the )?(?:(left|right|above|below) )?(?:(above|below) )?(?:of )?(?:the )(\w+)/);
      if (f) { const R = it(f[3]); if (!R) return null; const dx = D1[f[2]][0], hit = s.items.filter(p => p[1] === R[1] && (f[1] ? (p[0] - R[0]) * dx > 0 : p[0] - R[0] === dx)); if (!hit.length || !hit.every(p => okW(p[2]))) return null; const res = list(hit.map(p => nice(p[2])));
        return { kind: f[2] + ' of', eq: eqA(cap(f[2]) + ' of ' + nice(R[2]), hit.map(p => p[2]).join(', ')), steps: [{ say: `Find ${nice(R[2]).replace('the ', 'the ')}.`, D: { ...CE, hl: [[R, 'y']] }, mo: ['hl'] }, { say: `Look to the ${o(f[2])} of it.`, D: { ...CE, hl: [[R, 'y']], ar: [{ a: R, b: hit[f[1] ? hit.length - 1 : 0], c: 'o' }] }, mo: ['ar'] }, { say: `Circle ${a(res)}.` + SM.end(`${cap(f[2])} is this way: ${dx > 0 ? '→' : '←'}.`, `To the <b>${f[2]}</b> of ${nice(R[2])}.`), D: { ...CE, hl: [[R, 'y']].concat(hit.map(p => [p, 'b'])) }, mo: ['hl:1+'] }] }; }
      let m = Q.match(/the (\w+) is (?:to the )?(.*?)(?:of )?the (\w+)/), Qw = Q;
      /* some lessons keep the question in a picture: then the how-to steps name the two things ("The star is higher.") */
      if (!m && !Q.trim() && s.items.length === 2 && s.items[0][0] === s.items[1][0] && names[0] !== names[1]) { const hw = SM.lower([].concat(((P || {}).note || {}).how || []).join(' ')).match(/the (\w+) is (higher|lower)\b/), X = hw && it(hw[1]), Y = X && s.items.find(p => p !== X); if (Y && SM.lower([].concat(P.note.how).join(' ')).includes('the ' + Y[2].toLowerCase()) && (hw[2] === 'higher') === (X[1] > Y[1])) { m = [0, X[2].toLowerCase(), '', Y[2].toLowerCase()]; Qw = 'above'; } }
      { const z = Q.match(/which \w+ is (above|below) the (\w+)/), Y = z && it(z[2]), X = Y && s.items.length === 2 && s.items.find(p => p !== Y); if (X && X[0] === Y[0] && (z[1] === 'above') === X[1] > Y[1] && okW(X[2])) { m = [0, X[2].toLowerCase(), '', Y[2].toLowerCase()]; m.pic = 'x'; Qw = z[1]; } }
      if (!m && !Q.trim() && s.items.length === 2 && names[0] !== names[1]) {
        const hq = SM.lower([].concat(((P || {}).note || {}).how || []).join(' ')), same2 = w => it(w) || it(w + ' cube'), yq = hq.match(/find the (?:(red|green|blue|yellow) cube|(\w+))\./), Y = yq && same2(yq[1] || yq[2]), X = Y && s.items.find(p => p !== Y);
        const xq = hq.match(/look at the (\w+)\. circle (above|below|under|left|right)\b/), cq = hq.match(/\. (red|green|blue|yellow) is (lower|higher)\b/), dq = hq.match(/go (up|down)\. draw an? (\w+)/), eq2 = hq.match(/draw an? (\w+) (above|below) it/), up = X && X[1] > Y[1];
        const ok = X && (xq ? same2(xq[1]) === X && (/left|right/.test(xq[2]) ? X[1] === Y[1] && (xq[2] === 'right') === X[0] > Y[0] : X[0] === Y[0] && (xq[2] === 'above') === up) : X[0] !== Y[0] ? false : cq ? same2(cq[1]) === X && (cq[2] === 'higher') === up : dq ? same2(dq[2]) === X && (dq[1] === 'up') === up : eq2 ? same2(eq2[1]) === X && (eq2[2] === 'above') === up : /circle above or below/.test(hq));
        if (ok) { m = [0, X[2].toLowerCase(), '', Y[2].toLowerCase()]; Qw = 'above'; if (/circle false/.test(hq)) m.no = 1; m.pic = xq && xq[2] === 'under' ? 'under' : 'x'; m.dr = dq || eq2; }
      }
      const A = m && it(m[1]), B = m && it(m[3]); void rel; if (!A || !B || A === B) return null;
      const w = A[1] === B[1] ? (A[0] < B[0] ? 'left' : 'right') : A[0] === B[0] ? (A[1] > B[1] ? 'above' : 'below') : ''; if (!w || !/left|right|above|below/.test(Qw)) return null; const cw = tf && (m[2].match(/left|right|above|below/) || [])[0]; if (!tf && !m.pic && !okW(w)) return null; if (tf && !cw) return null;
      const v = tf ? V(cw === w) : m.no ? ` ${a('False')}.` : m.dr ? ` Draw ${nice(A[2])} there.` : '', ph = /left|right/.test(w) ? `to the ${w} of` : m.pic === 'under' && w === 'below' ? 'under' : w, w2 = /left|right/.test(w) ? w : ph; return { kind: 'where is it', eq: d => `<span class="eq-op">${esc(cap(nice(A[2])))} is</span>${TK.EQ.a(`${ph} ${nice(B[2])}`, d)}`, steps: [{ say: `Find ${nice(B[2])}.`, D: { ...CE, hl: [[B, 'y']] }, mo: ['hl'] }, { say: `Now look at ${nice(A[2])}. Which way is it from ${nice(B[2])}?`, D: { ...CE, hl: [[B, 'y'], [A, 'o']], ar: [{ a: B, b: A, c: 'o' }] }, mo: ['ar', 'hl:1+'] }, { say: `${cap(nice(A[2]))} is ${a(ph)} ${nice(B[2])}.${v}` + SM.end(/left|right/.test(w) ? `${cap(w)} is this way: ${w === 'right' ? '→' : '←'}.` : `${cap(w2)} means ${w === 'above' ? 'higher' : 'lower'}.`, /left|right/.test(w) ? `${cap(nice(A[2]))} is on the <b>${w}</b>.` : `${cap(nice(A[2]))} is <b>${w2}</b> ${nice(B[2])}.`), D: { ...CE, hl: [[B, 'y'], [A, 'b']], ar: [{ a: B, b: A, c: 'b' }] }, mo: ['ar'] }] };
    }
    /* a walk along the road */
    if (/road|sara|house to the school|the park, then the school|pass first/.test(Q) && s.route && /^\d+ right$/.test(s.route)) {
      const L = s.items.slice().sort((p, q) => p[0] - q[0]), home = L[0], mid = L.slice(1, -1), sch = L[L.length - 1], X1 = s.C - 1, y0 = s.st[1]; if (L.length < 2 || home[2] !== 'house' || /draw the (shop|park)|draw your/.test(Q)) return null; const TK0 = (x, from) => ({ ...CE, road: y0, tok: [x, y0, 1, 'dot'], trail: Array.from({ length: x + 1 }, (_, i) => [i, y0]), from: from || 0 }), nmz = p => nice(p[2]), ord = ['First', 'Next', 'Then'];
      const first = /pass(es)? first|comes first/.test(Q), S = [{ say: `Sara starts at ${y('the house')}.`, D: { ...TK0(0), hl: [[home, 'y']] }, mo: ['hl'] }];
      if (/what comes first/.test(Q)) { S.push({ say: `Walk along the road to ${o('the school')}.`, D: { ...TK0(X1), hl: [[sch, 'o']] }, mo: ['hop'] }, { say: `${a('The house')} comes first. Then the school.` + SM.end('The walk starts at the house.', 'First the <b>house</b>. Then the school.'), D: { ...TK0(X1, X1), hl: [[home, 'b']] }, mo: ['hl'] }); return { kind: 'along the road', eq: eqA('First', 'the house'), steps: S }; }
      if (/first/.test(Q) || /next/.test(Q)) { if (!mid.length) return null; const nx = /what is next/.test(Q); if (!okW(mid[0][2].replace(/s$/, '')) && !okW('palm')) return null; S.push({ say: `Walk along the road. The first thing Sara passes is ${(nx ? o : a)(nmz(mid[0]))}.${nx ? '' : SM.end('We pass it before the other places.', `First: <b>${nmz(mid[0])}</b>.`)}`, D: { ...TK0(mid[0][0]), hl: [[mid[0], nx ? 'o' : 'b']] }, mo: ['hop', 'hl'] }); if (nx) { if (!mid[1]) return null; S.push({ say: `Walk on. Next is ${a(nmz(mid[1]))}.` + SM.end('The road shows the order.', `First ${nmz(mid[0])}. Next <b>${nmz(mid[1])}</b>.`), D: { ...TK0(mid[1][0], mid[0][0]), hl: [[mid[0], 'o'], [mid[1], 'b']] }, mo: ['hop', 'hl:1+'] }); } return { kind: 'along the road', eq: eqA(nx ? 'First, next' : 'First', nx ? `${mid[0][2]}, ${mid[1][2]}` : mid[0][2]), steps: S }; }
      if (/starts here/.test(Q)) return null; let at = 0; mid.concat([sch]).forEach((p, i, l) => { const last = i === l.length - 1, x = last ? X1 : p[0]; S.push({ say: `${last ? 'Then' : ord[i]} walk to ${(last ? a : o)(nmz(p))}.${last ? SM.end('Follow the road from the start to the end.', 'Start at the house. End at <b>school</b>.') : ''}`, D: { ...TK0(x, at), hl: [[p, last ? 'b' : 'o']] }, mo: ['hop', 'hl'] }); at = x; }); return S.length < 7 ? { kind: 'along the road', eq: eqA('The way', 'house to school'), steps: S } : null;
    }
    /* turns only: the picture of the Turns tool */
    const TX = window.AwsajTurnsDM; if (/turn/.test(Q + title) && !/route|squares?\b/.test(Q) || /does the arrow point|which arrow points/.test(Q)) { const p = TX && TX.planOf({ start: Math.max(0, s.h), q: 0, cw: true, around: [] }, I, P); if (p) return { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, D: { turn: x.D }, mo: x.mo })) }; if (!s.goal && !s.route && !/forwards|moves/.test(Q)) return null; }
    if (/which way does the car face/.test(Q)) { const w = WORD[face]; return { kind: 'which way', eq: eqA('It faces', w), steps: [{ say: `Look at the ${noun}. Find its front.`, D: { ...CE, tok: [...s.st, face, kid] }, mo: ['tok'] }, { say: `The front points ${a(w)}.` + SM.end('The front shows the way it faces.', `The car faces <b>${w}</b>.`), D: { ...CE, tok: [...s.st, face, kid], go: 1 }, mo: ['go'] }] }; }
    if (/always/.test(Q) && /forwards is always/.test(Q)) { const w = WORD[face], c = (Q.match(/always (?:to the )?(up|right|left|down)/) || [])[1], v = V(false); if (c === w || !okW(w)) return null; const e = [s.st[0] + VEC[face][0], s.st[1] + VEC[face][1]]; return { kind: 'forwards', eq: eqA('Forwards here', w), steps: [{ say: `Look at the ${noun}. It faces ${y(w)}.`, D: { ...CE, tok: [...s.st, face, kid] }, mo: ['tok'] }, { say: `Move it 1 square forwards. It goes ${o(w)}.`, D: { ...CE, tok: [...e, face, kid], trail: [s.st, e], num: 1 }, mo: ['hop'] }, { say: `Forwards is the way it faces. Here it is ${a(w)}, not ${c}.${v}` + SM.end('Forwards follows the front.', `<b>Forwards</b>: the way it faces.`), D: { ...CE, tok: [...e, face, kid], trail: [s.st, e] }, mo: ['light'] }] }; }
    if (/same way|which shape|make your|design/.test(Q)) return null;
    /* moves: from the words, the set-up's route, or start to goal */
    let M = [...Q.matchAll(/turn (left|right)\b(?! turn)|(\d+)\s*(?:squares? )?(?:to the )?(forwards?|backwards?|left|right|up|down)\b/g)].map(m => m[1] ? ['T', m[1]] : [m[3].replace(/s$/, ''), +m[2]]); const words = M.length > 0, rel0 = /forwards|backwards/.test(Q) && !/squares? (up|down)\b/.test(Q);
    if (/trace the route/.test(Q)) M = []; const fromRoute = !M.length && s.route; if (fromRoute) M = s.route.split(',').map(x => { x = x.trim(); const t = x.match(/^turn (left|right)$/), n = x.match(/^(\d+) (\w+)$/); return t ? ['T', t[1]] : n ? [n[2].replace(/s$/, ''), +n[1]] : null; });
    let fb = ''; if (/who is right/.test(Q)) M = M.slice(0, 1); if (s.goal && !M.length) { const dx = s.goal[0] - s.st[0], dy = s.goal[1] - s.st[1]; if (dx && dy && rel0) return null; if (rel0) { const d = dx ? (dx > 0 ? 1 : 3) : dy > 0 ? 0 : 2, k = (d - face + 4) % 4; if (k % 2) return null; fb = k ? 'backward' : 'forward'; M = [[fb, Math.abs(dx || dy)]]; } else { M = [dx && [dx > 0 ? 'right' : 'left', Math.abs(dx)], dy && [dy > 0 ? 'up' : 'down', Math.abs(dy)]].filter(Boolean); if (/squares up squares/.test(Q)) M.reverse(); } }
    if (!M.length || M.includes(null) || M.length > 5) return null;
    if (/how many squares from a to b/.test(Q)) { const n = M[0][1], e = [s.st[0] + n, s.st[1]]; if (M.length > 1 || !okW(n)) return null; return { kind: 'count the squares', eq: eqA('A to B', sq(n)), steps: [{ say: `Start at ${y('A')}.`, D: { ...CE, items: [[...s.st, 'A'], [...e, 'B']] }, mo: ['item:*'] }, { say: `Count each jump to B: ${cnt(n)}. It is ${a(sq(n))}.` + SM.end('Count the jumps, not the first square.', `A to B: <b>${n}</b> squares.`), D: { ...CE, items: [[...s.st, 'A'], [...e, 'B']], tok: [...e, 1, 'dot'], trail: Array.from({ length: n + 1 }, (_, i) => [s.st[0] + i, s.st[1]]), num: 1 }, mo: ['hop'] }] }; }
    const rlf = face >= 0 && (rel0 || M.some(m => m[0] === 'T' || /ward/.test(m[0]))), S = [], G = s.goal ? { goal: s.goal } : {}, tk = rlf ? kid : ['bot', 'arrow'].includes(kid) ? 'dot' : kid; let p = s.st.slice(), h = face, trail = [p.slice()];
    const N = noun, It = 'It', say1 = m => m[0] === 'T' ? `turn ${m[1]}` : /ward/.test(m[0]) ? `${sq(m[1])} ${m[0]}s` : `${sq(m[1])} ${m[0]}`, at0 = { ...CE, ...G, tok: [...p, h, tk] };
    S.push({ say: rlf ? `The ${N} starts here. It faces ${y(WORD[h])}.` : `The ${N} starts here.${s.goal ? ` It goes to the ${s.goal[2] || (/dot/.test(Q) ? 'dot' : 'star')}.` : ''}`, D: at0, mo: ['tok'] });
    const isBack = /backward/.test(M[0][0]);
    M.forEach((m, i) => { const from = trail.length - 1, C0 = i % 2 ? g : o; if (m[0] === 'T') { h = (h + (m[1] === 'right' ? 1 : 3)) % 4; S.push({ say: `${C0('Turn ' + m[1])}. It stays on its square. Now it faces ${WORD[h]}.`, D: { ...CE, ...G, tok: [...p, h, tk], trail: trail.slice(), from }, mo: ['turn:' + (m[1] === 'right' ? -90 : 90)] }); return; }
      const d = /forward/.test(m[0]) ? h : /backward/.test(m[0]) ? (h + 2) % 4 : WORD.indexOf(m[0]); for (let k = 0; k < m[1]; k++) { p = [p[0] + VEC[d][0], p[1] + VEC[d][1]]; if (!inB(p)) throw NO; trail.push(p.slice()); }
      const hid = !words && !fromRoute; S.push({ say: `${/backward/.test(m[0]) && !hid ? 'Backwards is the other way: ' + WORD[d] + '. ' : ''}${hid ? `Count the squares ${/ward/.test(m[0]) ? 'to the ' + (/dot/.test(Q) ? 'dot' : 'star') : m[0]}: ${C0(cnt(m[1]))}.` : `Move ${C0(sq(m[1]))} ${/ward/.test(m[0]) ? m[0] + 's' : m[0]}. Count: ${cnt(m[1])}.`}`, D: { ...CE, ...G, tok: [...p, h, tk], trail: trail.slice(), from, num: 1 }, mo: ['hop'] }); });
    const L = { ...CE, ...G, tok: [...p, h, tk], trail: trail.slice(), from: trail.length - 1 }, only = M.length === 1 ? M[0] : null; if (s.goal && (p[0] !== s.goal[0] || p[1] !== s.goal[1])) throw NO; let fin, eq, why = 'Each jump is 1 square.', echo;
    const house = (Q.match(/to the (house|school|tree|star)\b/) || [])[1];
    if (/does amna get|get to the/.test(Q)) { const v = V(!!s.goal); fin = `It stops at ${a('the ' + (house || 'house'))}.${v}`; eq = eqA('It stops at', 'the ' + house); echo = `It gets to the <b>${house}</b>.`; }
    else if (/who is right/.test(Q)) { if (!/both/.test(src) || h !== 0) return null; fin = `Up and forwards are the same way here. ${a('Both')} are right.`; eq = eqA('Who is right', 'both'); why = 'It faces up, so forwards is up.'; echo = 'It faces up: <b>forwards</b> is up.'; }
    else if (/forwards ?backwards/.test(Q)) { const w = (/ward/.test(M[0][0]) ? M[0][0] : ((WORD.indexOf(M[0][0]) - face + 4) % 4 ? 'backward' : 'forward')) + 's', k = WORD.indexOf(M[0][0]), d2 = k >= 0 ? (k - face + 4) % 4 : 0; if (d2 % 2 || /ward/.test(src) && !okW(w)) return null; const n = /squares$|write the squares/.test(Q); if (n && !okW(only[1])) return null; fin = `It moves ${a(n ? `${sq(only[1])} ${w}` : w)}.`; eq = eqA('It moves', n ? `${sq(only[1])} ${w}` : w); why = w === 'forwards' ? 'It goes the way it faces.' : 'It goes the other way from its front.'; echo = `It moves <b>${w}</b>.`; }
    else if (/which way does it go/.test(Q)) { const w = WORD[h]; if (!okW(w)) return null; const l = I.opts.find(x => SM.lower(x.t).trim() === w); fin = `It goes ${a(w)} on the page.${l ? ` Circle ${l.id}).` : ''}`; eq = eqA('It goes', w); why = 'Forwards is the way it faces.'; echo = `It faces ${w}. It goes <b>${w}</b>.`; }
    else if (/which square does it stop/.test(Q)) { const n = p[0] + 1, l = I.opts.find(x => +x.t === n); if (!okW(n)) return null; L.nums = 1; S.forEach(z => { z.D.nums = 1; }); fin = `It stops on square ${a(n)}.${l ? ` Circle ${l.id}).` : ''}`; eq = eqA('It stops on', 'square ' + n); why = 'We count jumps, not the start square.'; echo = `It stops on square <b>${n}</b>.`; }
    else if (/circle the direction/.test(Q) && only) { const w = only[0], n = /squares/.test(Q) || /squares /.test(ANS); if (!okW(w) || n && !okW(only[1])) return null; fin = `It moves ${a(n ? `${sq(only[1])} ${w}` : w)}.`; eq = eqA('It moves', n ? `${sq(only[1])} ${w}` : w); echo = `It moves <b>${n ? only[1] + ' ' : ''}${w}</b>.`; }
    else if (/how many squares/.test(Q) && only) { if (!okW(only[1])) return null; fin = `It moves ${a(sq(only[1]))}.`; eq = eqA('It moves', sq(only[1])); echo = `It moves <b>${only[1]}</b> squares.`; }
    else if (/route/.test(Q) && !/draw the route/.test(Q)) { if (ANS && !M.every(m => ANS.includes(m[0] === 'T' ? 'turn ' + m[1] : m[1] + ' square'))) return null; fin = `The route: ${M.map(m => a(say1(m))).join(', ')}.`; eq = eqA('The route', M.map(m => m[0] === 'T' ? 'turn ' + m[1] : m[1]).join(', ')); why = 'A turn does not move to a new square.'; echo = 'Move. <b>Turn</b>. Move.'; }
    else if (/complete the moves/.test(Q)) { if (!M.every(m => okW(m[1]) && okW(m[0]))) return null; const r = M.map(say1).join(', '); fin = `The moves are ${M.map(m => a(say1(m))).join(', ')}.`; eq = eqA('The moves', M.map(m => m[1] + ' ' + m[0]).join(', ')); echo = M.map(m => `<b>${m[1]}</b> ${m[0]}`).join(', then ') + '.'; }
    else if (/whole translation/.test(Q)) { const dx = p[0] - s.st[0], dy = p[1] - s.st[1], r = [dx && `${Math.abs(dx)} ${dx > 0 ? 'right' : 'left'}`, dy && `${Math.abs(dy)} ${dy > 0 ? 'up' : 'down'}`].filter(Boolean).join(', '); if (!r.split(', ').every(z => ANS.includes(z))) return null; fin = `From the start to the end: ${a(r)}.`; eq = eqA('In all', r); why = 'Going back undoes some of the moves.'; echo = `In all: <b>${r}</b>.`; }
    else if (/draw/.test(Q) && /dot|route|move/.test(Q)) { const od = (ANS.match(/(\d)(?:st|nd|rd|th) square/) || [])[1]; if (od && s.R === 1 && +od !== p[0] + 1) return null; L.dot = p; const back = M.some(m => /backward/.test(m[0])); fin = /dot/.test(Q) ? `It stops here. Draw ${a('a dot')} in this square.` : /route/.test(Q) ? `The route is drawn. It ends ${a(s.goal ? 'at the star' : 'here')}.` : `It stops here. Draw ${a('the ' + N)} in this square.`; eq = eqA('It stops', M.filter(m => m[0] !== 'T').length > 1 ? 'here' : `${only[1]} ${WORD[/forward/.test(only[0]) ? h : /backward/.test(only[0]) ? (h + 2) % 4 : WORD.indexOf(only[0])]}`); if (back) why = 'Backwards is the other way from its front.'; echo = 'Count each jump. <b>Stop</b>. Draw.'; }
    else return null;
    void isBack; void It; if (S.length > 6) return null; const LS = S[S.length - 1]; if (S.length === 6) { LS.say += ' ' + fin + SM.end(why, echo); if (L.dot) LS.D.dot = L.dot; } else S.push({ say: fin + SM.end(why, echo), D: L, mo: [L.dot ? 'dot' : 'end'] });
    return { kind: rlf ? 'forwards and turns' : 'moves', eq, steps: S };
  }
  const NO = { no: 1 };
  /* ---- the picture */
  const tx = (x, y0, t, fs, f, at = '') => `<text x="${x.toFixed(1)}" y="${y0.toFixed(1)}" font-size="${fs}" font-weight="800" fill="${f || INK}" text-anchor="middle" dominant-baseline="central"${at}>${esc(String(t))}</text>`;
  const halo = (x, y0, t, fs, f, at = '') => { const w = String(t).length * fs * 0.56 + 10; return `<g${at}><rect x="${(x - w / 2).toFixed(1)}" y="${(y0 - fs * 0.62).toFixed(1)}" width="${w.toFixed(1)}" height="${(fs * 1.24).toFixed(1)}" rx="7" fill="#fff" fill-opacity=".9"/>${tx(x, y0, t, fs, f)}</g>`; };
  const arrowL = (x1, y1, x2, y2, c, w, at) => { const d = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / d, uy = (y2 - y1) / d, h = Math.min(w * 2.6, d * 0.7), bx = x2 - ux * h, by = y2 - uy * h, z = w * 1.45; return `<g ${at}><path class="gd-l" d="M${x1.toFixed(1)} ${y1.toFixed(1)} L${bx.toFixed(1)} ${by.toFixed(1)}" fill="none" stroke="${c}" stroke-width="${w}"/><path class="gd-h" d="M${x2.toFixed(1)} ${y2.toFixed(1)} L${(bx - uy * z).toFixed(1)} ${(by + ux * z).toFixed(1)} L${(bx + uy * z).toFixed(1)} ${(by - ux * z).toFixed(1)} Z" fill="${c}"/></g>`; };
  function geoDM(D) {
    if (D.k === 'ce') { const u = Math.min(124, 620 / D.C, 372 / D.R), W = 640, hd = D.R === 1 ? 44 : 10, by = hd, H = u * D.R + hd * 2 + (D.nums ? 34 : 0), bx = (W - u * D.C) / 2; return { u, W, H, at: (x, y0) => [bx + (x + 0.5) * u, by + (D.R - 1 - y0 + 0.5) * u], bx, by }; }
    if (D.k === 'ln') { const u = Math.min(560 / D.X, 330 / Math.max(2, D.Y)); return { u, W: 640, H: Math.max(190, u * D.Y + 40), at: (x, y0) => [40 + x * (560 / D.X), Math.max(190, u * D.Y + 40) - 20 - y0 * Math.min(u, 110) - (Math.max(190, u * D.Y + 40) - 40 - Math.min(u, 110) * D.Y) / 2] }; }
    const lx = D.graph || D.Y > 9 ? 66 : 56, gr = D.graph || D.sy > 1, uy = 330 / D.Y, ux = gr ? 530 / D.X : Math.min(uy * 1.5, 540 / D.X), W = Math.max(520, lx + ux * D.X + 50), H = 330 + 82, ox = (W - ux * D.X - lx - 34) / 2; return { u: Math.min(ux, uy), W, H, at: (x, y0) => [ox + lx + x * ux, 32 + (D.Y - y0) * uy] };
  }
  function pic(name, x, y0, z, extra = '') { const f = picOf(String(name).toLowerCase()); return f ? `<svg x="${(x - z / 2).toFixed(1)}" y="${(y0 - z / 2).toFixed(1)}" width="${z.toFixed(1)}" height="${z.toFixed(1)}" viewBox="0 0 100 100"${extra}>${f()}</svg>` : tx(x, y0, name, Math.min(40, z / Math.max(1, String(name).length) * 1.7)); }
  function drawDM(ctx, D) {
    if (D.turn) { const X = window.AwsajTurnsDM; return X && X.draw(ctx, D.turn); }
    const G = geoDM(D), { u, at } = G; let g = '', top = '';
    if (D.k === 'ce') {
      for (let i = 0; i < D.C; i++) for (let j = 0; j < D.R; j++) { const [x, y0] = at(i, j), rd = D.road === j; g += `<rect x="${(x - u / 2).toFixed(1)}" y="${(y0 - u / 2).toFixed(1)}" width="${u.toFixed(1)}" height="${u.toFixed(1)}" fill="${rd ? '#e9edf2' : '#fff'}" stroke="#a9b4c0" stroke-width="3"/>`; }
      g += `<rect x="${G.bx.toFixed(1)}" y="${G.by}" width="${(u * D.C).toFixed(1)}" height="${(u * D.R).toFixed(1)}" fill="none" stroke="${INK}" stroke-width="5"/>`;
      if (D.nums) for (let i = 0; i < D.C; i++) { const [x] = at(i, 0); g += tx(x, G.H - 16, i + 1, 32); }
      const tr = D.trail || [], fr = D.from || 0; if (tr.length > 1) { tr.slice(1).forEach((p, i) => { const [x, y0] = at(p[0], p[1]), [x0, y1] = at(tr[i][0], tr[i][1]), nw = i >= fr; g += `<rect data-tr="${i}"${nw ? ' data-nw="1"' : ''} x="${(x - u / 2 + 4).toFixed(1)}" y="${(y0 - u / 2 + 4).toFixed(1)}" width="${(u - 8).toFixed(1)}" height="${(u - 8).toFixed(1)}" rx="6" fill="${nw ? PC.o[0] : '#fdeedd'}"/><line data-tl="${i}"${nw ? ' data-nw="1"' : ''} x1="${x0}" y1="${y1}" x2="${x}" y2="${y0}" stroke="${PC.o[1]}" stroke-width="6" stroke-linecap="round"/>`; if (D.num && nw) top += `<g data-cn="${i}"><circle cx="${(x - u * 0.33).toFixed(1)}" cy="${(y0 - u * 0.33).toFixed(1)}" r="${Math.max(15, u * 0.15).toFixed(1)}" fill="#fff" stroke="${PC.o[1]}" stroke-width="3"/>${tx(x - u * 0.33, y0 - u * 0.33, i - fr + 1, Math.max(20, u * 0.2))}</g>`; }); const s0 = at(tr[0][0], tr[0][1]); g += `<circle cx="${s0[0]}" cy="${s0[1]}" r="${u * 0.13}" fill="#fff" stroke="${PC.o[1]}" stroke-width="5"/>`; }
      if (D.goal && !(D.items || []).some(p => p[0] === D.goal[0] && p[1] === D.goal[1])) { const [x, y0] = at(D.goal[0], D.goal[1]); const on = D.tok && D.tok[0] === D.goal[0] && D.tok[1] === D.goal[1]; g += pic(D.goal[2] || 'star', x, on ? y0 - u * 0.2 : y0, u * (on ? 0.5 : 0.7)); }
      (D.items || []).forEach((p, i) => { const [x, y0] = at(p[0], p[1]); const on = D.tok && D.tok[0] === p[0] && D.tok[1] === p[1], wd = u >= 90 && GP(p[2]) && !(T2().PIC && T2().PIC(p[2])) && !on; g += `<g data-it="${i}">${pic(p[2], x, on ? y0 - u * 0.2 : wd ? y0 - 14 : y0, on ? u * 0.5 : wd ? u * 0.62 : u * 0.72)}${wd ? tx(x, y0 + u / 2 - 26, p[2], Math.min(21, (u - 14) / String(p[2]).length * 1.75).toFixed(1)) : ''}</g>`; });
      (D.hl || []).forEach(([p, c], i) => { const [x, y0] = at(p[0], p[1]); g += `<rect data-hl="${i}" x="${(x - u / 2 + 5).toFixed(1)}" y="${(y0 - u / 2 + 5).toFixed(1)}" width="${(u - 10).toFixed(1)}" height="${(u - 10).toFixed(1)}" rx="10" fill="none" stroke="${PC[c][1]}" stroke-width="9"/>`; });
      (D.ar || []).forEach((r, i) => { const [x1, y1] = at(r.a[0], r.a[1]), [x2, y2] = at(r.b[0], r.b[1]), d = Math.hypot(x2 - x1, y2 - y1), k = (r.a[1] === r.b[1] ? 0 : 1); const free = k && !(D.items || []).some(p => p[0] === r.b[0] && p[1] === r.b[1]), oy = k ? 0 : D.R === 1 ? u / 2 + 26 : u * 0.4, ox = !k || free ? 0 : D.C === 1 ? u * 0.62 : u * 0.42, f0 = free ? u * 0.5 / d : 0; top += arrowL(x1 + ox + (x2 - x1) * f0, y1 - oy + (y2 - y1) * f0, x2 + ox, y2 - oy, PC[r.c][1], 11, `data-ar="${i}"`); });
      if (D.tok) { const ov = (D.items || []).concat(D.goal ? [D.goal] : []).some(p => p[0] === D.tok[0] && p[1] === D.tok[1]), [tx0, ty0] = at(D.tok[0], D.tok[1]), ty = ty0 + (ov ? u * 0.24 : 0), h = D.tok[2], c = D.tok[3], shp = ['circle', 'square', 'triangle', 'heart', 'star'].includes(c), r = u * (ov ? 0.2 : 0.3); top += `<g data-tok="1"><g data-rot="1" transform="translate(${tx0.toFixed(1)} ${ty.toFixed(1)}) rotate(${shp || c === 'dot' ? 0 : h * 90})">${c === 'dot' ? `<circle r="${(u * (ov ? 0.15 : 0.2)).toFixed(1)}" fill="#1857b8" stroke="#fff" stroke-width="4"/>` : shp ? pic(c, 0, 0, u * 0.66) : c === 'arrow' || c === 'bot' || !T2().charSVG ? `<circle r="${r.toFixed(1)}" fill="#1857b8" stroke="#fff" stroke-width="4"/><path d="M0 ${(-r * 0.78).toFixed(1)} L${(r * 0.6).toFixed(1)} ${(r * 0.1).toFixed(1)} H${(r * 0.22).toFixed(1)} V${(r * 0.7).toFixed(1)} H${(-r * 0.22).toFixed(1)} V${(r * 0.1).toFixed(1)} H${(-r * 0.6).toFixed(1)} Z" fill="#fff"/>` : T2().charSVG(c, u * (ov ? 0.45 : 0.72))}</g></g>`; if (D.go) { const v = VEC[h]; top += arrowL(tx0 + v[0] * u * 0.5, ty - v[1] * u * 0.5, tx0 + v[0] * u * 1.4, ty - v[1] * u * 1.4, '#1857b8', 14, 'data-go="1"'); } }
      if (D.dot) { const [x, y0] = at(D.dot[0], D.dot[1]); top += `<rect data-dot="1" x="${(x - u / 2 + 5).toFixed(1)}" y="${(y0 - u / 2 + 5).toFixed(1)}" width="${(u - 10).toFixed(1)}" height="${(u - 10).toFixed(1)}" rx="10" fill="none" stroke="#1857b8" stroke-width="9"/>`; }
    } else if (D.k === 'ln') {
      (D.L || []).forEach((l, i) => { const A = at(l.a[0], l.a[1]), B = at(l.b[0], l.b[1]), d = Math.hypot(B[0] - A[0], B[1] - A[1]), ux = (B[0] - A[0]) / d, uy = (B[1] - A[1]) / d, c = l.c === 'k' ? INK : PC[l.c][1], ex = Math.min(78, 40 + 560 / D.X * 0.5);
        g += `<line data-ln="${i}" x1="${A[0]}" y1="${A[1]}" x2="${B[0]}" y2="${B[1]}" stroke="${c}" stroke-width="8" stroke-linecap="round"/>`; if (l.k !== 'line segment') g += arrowL(B[0], B[1], B[0] + ux * ex, B[1] + uy * ex, c, 8, `data-ex="${i}"`); if (l.k === 'line') g += arrowL(A[0], A[1], A[0] - ux * ex, A[1] - uy * ex, c, 8, `data-ex="${i}"`); });
      D.pts.forEach((p, i) => { const [x, y0] = at(p[0], p[1]); top += `<g data-p="${i}"><circle cx="${x}" cy="${y0}" r="12" fill="${INK}"/>${tx(x, y0 - 54 < 24 ? y0 + 54 : y0 - 54, p[2], 40)}</g>`; });
      if (D.at != null) { const p = D.pts[D.at], q = D.pts[1 - D.at], A = at(p[0], p[1]), B = at(q[0], q[1]), d = Math.hypot(B[0] - A[0], B[1] - A[1]), e = D.L[0].k === 'line' || D.at && D.L[0].k === 'ray' ? 44 : 0; top += `<circle data-at="1" cx="${A[0] - (B[0] - A[0]) / d * e}" cy="${A[1] - (B[1] - A[1]) / d * e}" r="${e ? 50 : 30}" fill="none" stroke="${PC.y[1]}" stroke-width="8"/>`; }
    } else {
      const [x0, y0] = at(0, 0), [x1, y1] = at(D.X, D.Y), sy = D.sy || (D.Y > 12 ? 2 : 1), sx = D.sx || (D.X > 12 ? 2 : 1), fs = 27;
      for (let i = 0; i <= D.X; i += D.graph ? 1 : sx) { const x = at(i, 0)[0]; g += `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y1}" stroke="#c9d2dc" stroke-width="2.5"/>`; if (!D.nonum && (!D.mon || i)) g += tx(x, y0 + 24, D.mon ? D.mon[i] : i, fs, '#3a4755', ` data-nx="${i}"`); }
      const skip = D.Y / sy > 9 ? 2 : 1; for (let j = 0; j <= D.Y; j += sy) { const y2 = at(0, j)[1]; g += `<line x1="${x0}" y1="${y2}" x2="${x1}" y2="${y2}" stroke="#c9d2dc" stroke-width="2.5"/>`; if (!D.nonum && j && (j / sy) % skip === 0) g += tx(x0 - 26, y2, j, fs, '#3a4755', ` data-ny="${j}"`); }
      g += arrowL(x0, y0, x1 + 30, y0, INK, 5, '') + arrowL(x0, y0, x0, y1 - 28, INK, 5, ''); if (!D.graph && !D.nonum) g += tx(x1 + 42, y0 - 20, 'x', 28) + tx(x0 + 24, y1 - 16, 'y', 28); if (D.graph && D.yl) g += tx(x0 + 20 + D.yl.length * 9, y1 - 17, D.yl, 26);
      if (D.hx != null) { const x = at(D.hx, 0)[0], w = D.mon ? 66 : 44; top += `<g data-hx="1"><rect x="${x - w / 2}" y="${y0 + 5}" width="${w}" height="38" rx="9" fill="${PC.y[0]}" stroke="${PC.y[1]}" stroke-width="3"/>${tx(x, y0 + 24, D.mon ? D.mon[D.hx] : D.hx, fs)}</g>`; }
      if (D.hy != null) { const y2 = at(0, D.hy)[1]; top += `<g data-hy="1"><rect x="${x0 - 54}" y="${y2 - 20}" width="50" height="40" rx="9" fill="#fff" stroke="${PC.b[1]}" stroke-width="4"/>${tx(x0 - 29, y2, D.hy, fs, PC.b[1])}</g>`; }
      const P = p => p.map(q => at(q[0], q[1]).map(n => n.toFixed(1)).join(' ')).join(' L');
      (D.poly || []).forEach((q, i) => { g += `<g data-po="${i}"><path class="gd-f" d="M${P(q.p)} Z" fill="${PC[q.c][0]}" fill-opacity="${q.dash ? 0.4 : 0.75}"/><path class="gd-e" d="M${P(q.p)} Z" fill="none" stroke="${PC[q.c][1]}" stroke-width="6" stroke-linejoin="round"${q.dash ? ' stroke-dasharray="12 9"' : ''}/></g>`; });
      if (D.open) g += `<path data-op="1" d="M${P(D.open)}" fill="none" stroke="#1857b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>`;
      (D.L || []).forEach((l, i) => { const A = at(l.p[0], l.p[1]), B = at(l.z[0], l.z[1]); if (A[0] === B[0] && A[1] === B[1]) return; g += arrowL(A[0], A[1], B[0], B[1], PC[l.c][1], 9, `data-lg="${i}"`); const h = A[1] === B[1]; if (l.t !== '') top += halo((A[0] + B[0]) / 2 + (h ? 0 : 26), (A[1] + B[1]) / 2 - (h ? 24 : 0), l.t, 30, PC[l.c][1], ` data-lt="${i}"`); });
      if (D.br) { const a = at(D.X, D.br[0]), b = at(D.X, D.br[1]), x = x0 + (x1 - x0) * 0.09; top += `<line data-br="1" x1="${x}" y1="${a[1]}" x2="${x}" y2="${b[1]}" stroke="#1857b8" stroke-width="10"/>` + halo(x + 32, (a[1] + b[1]) / 2, D.br[2], 34, '#1857b8', ' data-bt="1"'); }
      const pl = D.pts || []; pl.forEach((p, i) => { const [x, y2] = at(p[0], p[1]), c = PC[p[3] || 'y'], t = String(p[2]), w = t.length * 15 + 10, lt = x + 16 + w > G.W ? -1 : pl.some((q, k) => k !== i && q[2] !== '' && q[1] === p[1] && q[0] > p[0] && at(q[0], 0)[0] - x < w + 26 + (at(q[0], 0)[0] + 26 + String(q[2]).length * 15 > G.W ? String(q[2]).length * 15 + 20 : 0)) ? 0 : 1, cx2 = lt ? x + lt * (16 + w / 2) : Math.max(w / 2 + 2, x - w / 2 - 4), below = pl.some((q, k) => k !== i && q[0] === p[0] && q[1] > p[1]) || y2 < 40, cy = y2 + (below ? 26 : -24);
        top += `<g data-pt="${i}"><circle cx="${x}" cy="${y2}" r="12" fill="${c[1]}" stroke="#fff" stroke-width="3"/>${t ? halo(cx2, Math.min(cy, y0 - 20), t, 28, p[3] === 'b' ? '#1857b8' : INK) : ''}</g>`; });
    }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${G.W.toFixed(0)} ${G.H.toFixed(0)}" xmlns="${NS}" role="img" aria-label="Grid">${g}${top}</svg>`; size(ctx, G.W, G.H);
  }
  /* ---- the motion */
  function moveDM(x) {
    const D = x.D; if (D.turn) return (window.AwsajTurnsDM || {}).move && window.AwsajTurnsDM.move({ D: D.turn, mo: x.mo });
    return (q, svg) => {
      const $ = z => [...svg.querySelectorAll(z)], { u, at } = geoDM(D);
      (Array.isArray(x.mo) ? x.mo : []).forEach(m => {
        const [k, v, v2, v3] = m.split(':'), pick = (sel, key) => { const l = $(sel); if (v == null || v === '*') return l; if (v === 'last') return l.slice(-1); if (/\+$/.test(v)) return l.filter(e => +e.dataset[key] >= parseInt(v, 10)); return l.filter(e => e.dataset[key] === v); };
        if (k === 'hop') { const tr = D.trail, fr = D.from || 0, n = tr.length - 1 - fr, one = Math.min(620, 4200 / n), end = at(tr[tr.length - 1][0], tr[tr.length - 1][1]), kf = [], ms = one * n;
          for (let i = 0; i <= n; i++) { const p = at(tr[fr + i][0], tr[fr + i][1]), t = `translate(${(p[0] - end[0]).toFixed(1)}px,${(p[1] - end[1]).toFixed(1)}px)`, h = `translate(${(p[0] - end[0]).toFixed(1)}px,${(p[1] - end[1]).toFixed(1)}px)`; kf.push({ offset: i / n, transform: t }); if (i < n) kf.push({ offset: (i + 0.35) / n, transform: h }); }
          const cells = $('[data-tr][data-nw]'), ln = $('[data-tl][data-nw]'), cn = $('[data-cn]'); q.to($('[data-tok]'), kf, { ms }); q.appear(cells, { with: true, gap: one, ms: one * 0.9 }); q.draw(ln, { with: true, gap: one, ms: one * 0.9 }); if (cn.length) q.appear(cn, { with: true, gap: one, ms: one * 0.9 }); }
        else if (k === 'turn') { const p = at(D.tok[0], D.tok[1]); q.to($('[data-tok]'), Array.from({ length: 7 }, (_, i) => ({ transform: `rotate(${(+v * (1 - i / 6)).toFixed(1)}deg)`, transformOrigin: `${p[0]}px ${p[1]}px` })), { ms: 1100 }); }
        else if (k === 'tok') q.move($('[data-tok]'), { dy: -u * 0.5, ms: 600 });
        else if (k === 'look') q.ring($('[data-it] svg, [data-it] text'), { gap: 700 });
        else if (k === 'end') q.ring($('[data-tok] circle, [data-tok] svg').slice(0, 1), { gap: 1000 });
        else if (k === 'dot') { q.draw($('[data-dot]'), { ms: 900 }); }
        else if (k === 'hl') q.draw(pick('[data-hl]', 'hl'), { gap: 350, ms: 700 });
        else if (k === 'item') q.appear(pick('[data-it]', 'it'), { gap: 300 });
        else if (k === 'leg' || k === 'ar' || k === 'go' || k === 'ext') { const key = { leg: 'lg', ar: 'ar', go: 'go', ext: 'ex' }[k], gs = pick(`[data-${key}]`, key); gs.forEach((e, i) => { const w = k === 'ext' && i > 0; q.draw(e.querySelector('.gd-l'), { ms: k === 'leg' ? 900 : 700, with: w }); q.fade(e.querySelector('.gd-h'), { ms: 160 }); if (k === 'leg') q.fade($(`[data-lt="${e.dataset.lg}"]`), { ms: 220 }); }); }
        else if (k === 'pt') q.appear(pick('[data-pt], [data-p]', 'pt').length ? pick('[data-pt], [data-p]', 'pt') : $('[data-p]'), { gap: 350 });
        else if (k === 'poly') pick('[data-po]', 'po').forEach(e => { q.draw(e.querySelector('.gd-e'), { ms: 1300 }); q.fade(e.querySelector('.gd-f')); });
        else if (k === 'slide') { const a = at(0, 0), b = at(+v2, +v3); q.move($(`[data-po="${v}"]`), { dx: b[0] - a[0], dy: b[1] - a[1], ms: 1300 }); }
        else if (k === 'open') q.draw($('[data-op]'), { ms: 1500 });
        else if (k === 'ln') q.draw(pick('[data-ln]', 'ln'), { ms: 900 });
        else if (k === 'at') q.draw($('[data-at]'), { ms: 800 });
        else if (k === 'ring') q.ring($('[data-p] circle'), { gap: 700 });
        else if (k === 'hx' || k === 'hy') q.fade($(`[data-${k}]`), { ms: 500 });
        else if (k === 'br') { q.draw($('[data-br]'), { ms: 900 }); q.fade($('[data-bt]')); }
        else if (k === 'light') q.to($('[data-pt], [data-po], [data-tok]'), [{ opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }], { ms: 1100 });
      });
      return q;
    };
  }
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    let p = null; try { p = planDM(JSON.parse(ctx.start), SM.info(P), P || {}, ctx.key); } catch (e) { if (e !== NO) console.warn('grid steps', e); p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDM(x) })) });
  }
  /* DM-END */
  /* a longer last step makes the room smaller: the kit draws again in that new room at once, and the motion with it */
  function keepMo(ctx) { const t = performance.now(), m = ctx._mo; if (ctx._anim) ctx._mo = [ctx._anim, t, ctx.stepI]; else if (m && t - m[1] < 250 && m[2] === ctx.stepI) { try { if (ctx.hop && ctx.hop.stop) ctx.hop.stop(); } catch (e) { /* */ } ctx._anim = m[0]; } }
  const def = {
    key: 'gridmap', aliases: ['coordgrid'], title: 'Grid map', icon: '🗺', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-gridmap', fluid: 'both',
    // a grid: in a tab its controls go beside it (the grid drawn bigger), under a wide grid
    ctrlAt: ctx => ctx.s.C > ctx.s.R * 1.4 ? 'under' : 'side',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init(cfg, ctx) {
      if (ctx.key === 'coordgrid' || cfg.k === 'coordgrid') { const g = cfg; cfg = Object.assign({ coords: true, char: 'none', cols: g.xmax != null ? g.xmax : (g.size || 10), rows: g.ymax != null ? g.ymax : (g.size || 10), items: g.points }, g); }
      const coords = cfg.coords != null ? !!cfg.coords : /^G[3-9]/.test(String(ctx.grade || grade() || ''));
      const n = int(cfg.size, coords ? 8 : 5), C = clamp(int(cfg.cols, n), 1, 15), RY = int(cfg.rows, n),
        ys = coords && cfg.char === 'none' && RY > 16 ? [2, 5, 10, 20, 50, 100].find(k => RY / k <= 18) || 100 : 1, R = clamp(Math.ceil(RY / ys), 1, ys > 1 ? 18 : coords ? 16 : 15);   // a tall graph (0 to 50) counts up in steps of ys
      const s0 = pairs(cfg.start)[0] || [0, 0], mx = coords ? C : C - 1, my = coords ? R : R - 1, st = [clamp(Math.round(s0[0]), 0, mx), clamp(Math.round(s0[1]), 0, my)];
      const items = pairs(cfg.items || cfg.points), tp = pairs(cfg.toPlot), fd = T2().dirOf ? T2().dirOf(cfg.face, coords ? 1 : 0) : 0;
      // a picture map to look at (no route, nothing to reach): no character standing on the thing
      const look = !coords && !cfg.char && !cfg.goal && !cfg.route && items.some(p => p[0] === st[0] && p[1] === st[1]);
      const char = cfg.char === false || cfg.char === 'none' || look ? 'none' : String(cfg.char || 'bot');
      return { coords, C, R, ys, char, mode: cfg.mode === 'arrows' || cfg.mode === 'turns' ? cfg.mode : (coords ? 'arrows' : 'turns'), st, x: st[0], y: st[1], h: fd, h0: fd, log: [], trail: [st.slice()],
        items: cfg.plot ? [] : items.map(p => [p[0], p[1], p[2] == null ? '' : String(p[2])]), hidden: (cfg.plot ? items.concat(tp) : tp).map(p => [p[0], p[1], p[2] == null ? '' : String(p[2])]),
        goal: pairs(cfg.goal)[0] || null, obst: pairs(cfg.obstacles), route: cfg.route ? (Array.isArray(cfg.route) ? cfg.route.join(', ') : String(cfg.route)) : '', plotted: [],
        rev: Object.assign({ s: true, r: !cfg.hideRoute }, cfg.hide ? {} : cfg.hidePos ? { m: true } : { m: true, p: true }) };
    },
    noChar: s => s.char === 'none',
    posText: s => s.coords ? `(${s.x}, ${s.y})` : `${s.x + 1} across, ${s.y + 1} up`,
    read(ctx) {
      const s = ctx.s, out = [];
      if (this.noChar(s)) return [];      // the plotted points are labeled on the picture
      out.push({ k: 'm', label: 'Moves', val: moveText(s.log) || 'none yet', big: true });
      out.push({ k: 'p', label: s.coords ? 'Position' : 'Square', val: this.posText(s) });
      if (s.route) out.push({ k: 'r', label: 'Route', val: s.route, small: true });
      return out;
    },
    // what the model shows (tools_touch_test): the axis numbers, the readings on show, the plotted points
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.coords) { for (let i = 0; i <= s.C; i++) out.push(String(i)); for (let j = 1; j <= s.R; j++) out.push(String(j * (s.ys || 1))); }
      if (!this.noChar(s)) { if (ctx.shown('m')) out.push(moveText(s.log) || 'none yet'); if (ctx.shown('p')) out.push(this.posText(s)); if (s.route && ctx.shown('r')) out.push(s.route); }
      s.plotted.forEach(p => out.push(`(${p[0]}, ${p[1]})`));
      return out;
    },
    // where the character ends up is the problem's answer (not a number it gives): its position is a "?" until shown
    hideAnswer(cfg, A) { if (cfg.char !== 'none' && cfg.char !== false && A.vals.some(v => A.hit(v))) cfg.hidePos = true; if (cfg.route && String(cfg.route).match(/\d+/g) && String(cfg.route).match(/\d+/g).some(v => A.hit(v))) cfg.hideRoute = true; return cfg; },
    controls(ctx) {
      const s = ctx.s;
      if (this.noChar(s)) return [
        s.hidden.length ? { t: 'btn', k: 'pts', label: ctx.shown('pts') ? 'Hide the points' : 'Show the points', ic: ctx.shown('pts') ? 'eyeoff' : 'eye', opt: true, run: () => { const on = ctx.shown('pts'); s.rev.pts = !on; if (on) s.all = false; } } : null,
        { t: 'btn', k: 'clear', label: 'Take every point away', ic: 'trash', opt: true, dis: !s.plotted.length, why: 'No points are plotted', run: () => { s.plotted = []; } },
      ];
      const turns = s.mode === 'turns', none = !s.log.length;
      return [
        turns ? { t: 'btn', k: 'f', label: 'Forward 1', ic: 'next', pri: true, run: () => this.step(ctx, 'f') } : null,
        turns ? { t: 'btn', k: 'L', label: 'Turn left', ic: 'undo', run: () => this.step(ctx, 'L') } : null,
        turns ? { t: 'btn', k: 'R', label: 'Turn right', ic: 'fwd', run: () => this.step(ctx, 'R') } : null,
        { t: 'btn', k: 'back', label: 'Back 1 move', ic: 'back', opt: turns, dis: none, why: 'No moves yet', run: () => this.back(s) },
        { t: 'seg', k: 'mode', label: 'Moves or turns', val: s.mode, opt: true, opts: [['arrows', 'Moves'], ['turns', 'Turns']], pick: v => { s.mode = v; s.log = []; s.trail = [[s.x, s.y]]; } },
        s.route ? { t: 'btn', k: 'route', label: 'Follow the route', ic: 'route', opt: true, run: () => { this.home(s); (T2().parseRoute ? T2().parseRoute(s.route) : []).forEach(m => this.move(s, m)); } } : null,
        { t: 'btn', k: 'home', label: 'Back to the start', ic: 'undo', opt: true, dis: none && s.x === s.st[0] && s.y === s.st[1] && s.h === s.h0, why: 'It is at the start', run: () => this.home(s) },
      ];
    },
    // take the last move back: walk the moves again from the start, all but the last
    back(s) { const log = s.log.slice(0, -1); this.home(s); log.forEach(m => this.move(s, m === 'back' ? 'b' : m)); },
    // Show steps: the route one square at a time (the character and its square lit, where it is now), or a part at a
    // time on a long route; the last says where it ends up. With no character, each point to plot, lit
    steps(ctx) {
      const s = ctx.s, cell = (x, y) => `[data-cell="${x}_${y}"]`;
      if (this.noChar(s)) return s.hidden.slice(0, 10).map(p => ({ say: `Plot (${p[0]}, ${p[1]}): ${p[0]} across, then ${p[1]} up`, hi: cell(p[0], p[1]), run: S => { if (!S.plotted.some(q => q[0] === p[0] && q[1] === p[1])) S.plotted.push([p[0], p[1]]); } }));
      let list = s.route && T2().parseRoute ? T2().parseRoute(s.route) : [];
      if (!list.length && s.goal) { const S = JSON.parse(JSON.stringify(s)); this.home(S); this.goTo(S, s.goal[0], s.goal[1]); list = S.log.map(m => m === 'back' ? 'b' : m); }
      if (!list.length) return [];
      const grp = []; list.forEach(m => { const l = grp[grp.length - 1]; if (l && l[0] === m) l[1]++; else grp.push([m, 1]); });
      const say = (m, n) => m === 'L' ? (n > 1 ? `Turn left ${n} times` : 'Turn left') : m === 'R' ? (n > 1 ? `Turn right ${n} times` : 'Turn right') : m === 'f' ? `${n} forward` : m === 'b' ? `${n} back` : `${n} ${m}`;
      // the parts: each square (a short route), else each run of one move, else the first 9 runs and the rest together
      let parts;
      if (list.length <= 10) { parts = []; grp.forEach(([m, n]) => { for (let k = 1; k <= n; k++) parts.push({ moves: [[m, 1]], say: say(m, k) }); }); }
      else if (grp.length <= 10) parts = grp.map(([m, n]) => ({ moves: [[m, n]], say: say(m, n) }));
      else parts = grp.slice(0, 9).map(([m, n]) => ({ moves: [[m, n]], say: say(m, n) })).concat([{ moves: grp.slice(9), say: grp.slice(9).map(([a, b]) => say(a, b)).join(', ') }]);
      const S0 = JSON.parse(JSON.stringify(s)); this.home(S0);
      return parts.map((p, i) => {
        p.moves.forEach(([a, b]) => { for (let k = 0; k < b; k++) this.move(S0, a); });
        const at = this.posText(S0), x = S0.x, y = S0.y, last = i === parts.length - 1;
        return { say: `${p.say}: ${s.coords ? 'at ' : ''}${at}${last ? `. It ends at ${at}` : ''}`, hi: ['[data-char]', cell(x, y)],
          run: S => { if (!i) this.home(S); p.moves.forEach(([a, b]) => { for (let k = 0; k < b; k++) this.move(S, a); }); if (last) { S.rev.m = true; S.rev.p = true; } } };
      });
    },
    home(s) { s.x = s.st[0]; s.y = s.st[1]; s.h = s.h0; s.log = []; s.trail = [s.st.slice()]; },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, coords: s.coords, cols: s.C, rows: s.R, start: s.st, at: [s.x, s.y], face: WORD[s.h], moves: moveText(s.log), log: s.log.slice(), items: s.items.length, hidden: s.hidden.length, plotted: s.plotted.slice(), goal: s.goal, atGoal: !!(s.goal && s.goal[0] === s.x && s.goal[1] === s.y), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the grid fills its room (Tim, 4 Dec): its squares stretch a little (up to 1.2 times taller or wider) to the room's
    // shape (s._ra, set in draw), then the grid is centered; qx / qy: a square's width / height, q: the smaller
    geo(s) {
      const q0 = Math.floor(Math.min(110, 700 / s.C, 560 / s.R)), bx = s.coords ? 50 : 6, by = s.coords ? 48 : 6, ex = s.coords ? 46 : 6, ey = s.coords ? 42 : 6, ra = s._ra || 0;
      let qx = q0, qy = q0;
      if (ra > 0) { const f = (q0 * s.C + bx + ex) / ra - by - ey; qy = Math.max(q0 / 1.2, Math.min(q0 * 1.2, f / s.R)); }
      const gw = qx * s.C, gh = qy * s.R; let W = gw + bx + ex, H = gh + by + ey, ox = 0, oy = 0;
      if (ra > 0) { if (W / H < ra) { ox = (H * ra - W) / 2; W = H * ra; } else { oy = (W / ra - H) / 2; H = W / ra; } }
      return { q: Math.min(qx, qy), qx, qy, W, H, bx: bx + ox, by: by + oy, gw, gh };
    },
    at(s, G, x, y) { return s.coords ? [G.bx + x * G.qx, G.by + (s.R - y / (s.ys || 1)) * G.qy] : [G.bx + (x + 0.5) * G.qx, G.by + (s.R - 1 - y + 0.5) * G.qy]; },
    cellAt(s, G, p) { return s.coords ? [Math.round((p[0] - G.bx) / G.qx), (s.R - Math.round((p[1] - G.by) / G.qy)) * (s.ys || 1)] : [Math.floor((p[0] - G.bx) / G.qx), s.R - 1 - Math.floor((p[1] - G.by) / G.qy)]; },
    inside: (s, x, y) => s.coords ? x >= 0 && y >= 0 && x <= s.C && y <= s.R * (s.ys || 1) : x >= 0 && y >= 0 && x < s.C && y < s.R,
    blocked(s, x, y) { return !this.inside(s, x, y) || s.obst.some(o => o[0] === x && o[1] === y); },
    item(s, G, it, cls = '') {
      const [cx, cy] = this.at(s, G, it[0], it[1]), lab = it[2], z = G.q * 0.72, pic = lab ? picOf(String(lab).toLowerCase()) : null;
      if (pic) return `<svg class="w2-pic ${cls}" x="${cx - z / 2}" y="${cy - z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100">${pic()}</svg>`;
      if (s.coords) return `<path class="gm-x ${cls}" d="M${cx - 10} ${cy - 10} L${cx + 10} ${cy + 10} M${cx + 10} ${cy - 10} L${cx - 10} ${cy + 10}"/>` + (lab ? `<text class="gm-lab" x="${cx + 14}" y="${cy - 18}" font-size="24">${esc(lab)}</text>` : '');
      if (lab && lab.length > 2) return `<rect class="gm-card" x="${cx - G.q * 0.47}" y="${cy - 20}" width="${G.q * 0.94}" height="40" rx="8"/><text class="gm-ct" x="${cx}" y="${cy + 1}" font-size="${Math.min(20, G.q * 0.94 / lab.length * 1.6)}" text-anchor="middle" dominant-baseline="middle">${esc(lab)}</text>`;
      return `<circle class="gm-ctr" cx="${cx}" cy="${cy}" r="${G.q * 0.24}"/>` + (lab ? `<text class="gm-ct w" x="${cx}" y="${cy + 1}" font-size="${Math.min(24, G.q * 0.3)}" text-anchor="middle" dominant-baseline="middle">${esc(lab)}</text>` : '');
    },
    demo,
    draw(ctx) {
      keepMo(ctx);
      if (ctx.s.dm && ctx.mode === 'show') return drawDM(ctx, ctx.s.dm);
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {};
      let g = '', labs = '';
      if (s.coords) {
        g += `<rect class="gm-paper" x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}"/>`;
        for (let i = 0; i <= s.C; i++) g += `<line class="gm-ln" x1="${G.bx + i * G.qx}" y1="${G.by}" x2="${G.bx + i * G.qx}" y2="${G.by + G.gh}"/>`;
        for (let j = 0; j <= s.R; j++) g += `<line class="gm-ln" x1="${G.bx}" y1="${G.by + j * G.qy}" x2="${G.bx + G.gw}" y2="${G.by + j * G.qy}"/>`;
        g += W3.arrow(G.bx, G.by + G.gh, G.bx + G.gw + 40, G.by + G.gh, { head: 18, w: 5, cls: 'gm-ax x' }) + W3.arrow(G.bx, G.by + G.gh, G.bx, G.by - 36, { head: 18, w: 5, cls: 'gm-ax y' });
        g += `<text class="gm-axx" x="${G.bx + G.gw + 40}" y="${G.by + G.gh + 30}" font-size="28" text-anchor="middle">x</text><text class="gm-axy" x="${G.bx + 26}" y="${G.by - 18}" font-size="28" text-anchor="middle" dominant-baseline="middle">y</text>`;
        const fs = clamp(G.q * 0.42, 15, 24);
        // the axis numbers: drawn last, over the character, with a halo (Tim, 4 Dec: the turtle on (3, 0) hid the 3)
        for (let i = 0; i <= s.C; i++) labs += `<text class="gm-axx gm-num" x="${G.bx + i * G.qx}" y="${G.by + G.gh + 24}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${i}</text>`;
        for (let j = 1; j <= s.R; j++) labs += `<text class="gm-axy gm-num" x="${G.bx - 16}" y="${G.by + (s.R - j) * G.qy}" font-size="${fs}" text-anchor="end" dominant-baseline="middle">${j * (s.ys || 1)}</text>`;
        for (let i = 0; i <= s.C; i++) for (let j = 0, J = 0; J <= s.R; J++, j = J * (s.ys || 1)) { const [cx, cy] = this.at(s, G, i, j), c = s.col['c' + i + '_' + j]; g += `<g data-cell="${i}_${j}"><circle class="gm-pt${sel.cell === i + '_' + j ? ' hi' : ''}" cx="${cx}" cy="${cy}" r="${Math.min(22, G.q * 0.42)}"${c ? ` style="fill:${c};fill-opacity:.6"` : ''}/></g>`; }
      } else {
        for (let i = 0; i < s.C; i++) for (let j = 0; j < s.R; j++) { const [cx, cy] = this.at(s, G, i, j), c = s.col['c' + i + '_' + j]; g += `<g data-cell="${i}_${j}"><rect class="gm-sq${(i + j) % 2 ? ' b' : ''}${sel.cell === i + '_' + j ? ' hi' : ''}" x="${cx - G.qx / 2}" y="${cy - G.qy / 2}" width="${G.qx}" height="${G.qy}"${c ? ` style="fill:${c}"` : ''}/></g>`; }
        g += `<rect class="gm-edge" x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}"/>`;
      }
      if (!this.noChar(s)) { const [sx, sy] = this.at(s, G, s.st[0], s.st[1]), r = G.q * 0.46; g += s.coords ? `<circle class="gm-start" cx="${sx}" cy="${sy}" r="${r * 0.7}"/>` : `<rect class="gm-start" x="${sx - r}" y="${sy - r}" width="${2 * r}" height="${2 * r}" rx="8"/><text class="gm-st" x="${sx}" y="${sy + r - 12}" font-size="${clamp(G.q * 0.2, 12, 18)}" text-anchor="middle">Start</text>`; }
      s.obst.forEach(o => { if (!this.inside(s, o[0], o[1])) return; const [ox, oy] = this.at(s, G, o[0], o[1]), r = G.q * 0.42; g += `<rect class="gm-rock" x="${ox - r}" y="${oy - r}" width="${2 * r}" height="${2 * r}" rx="8"/>`; });
      s.items.forEach(it => { g += this.item(s, G, it); });
      s.hidden.forEach(it => { if (ctx.shown('pts') || s.plotted.some(p => p[0] === it[0] && p[1] === it[1])) g += this.item(s, G, it, 'gm-found'); });
      s.plotted.forEach(p => { const [cx, cy] = this.at(s, G, p[0], p[1]); g += `<circle class="gm-plot" cx="${cx}" cy="${cy}" r="10"/><text class="gm-lab" x="${cx + 12}" y="${cy + 26}" font-size="18">(${p[0]}, ${p[1]})</text>`; });
      if (s.goal) { const [gx, gy] = this.at(s, G, s.goal[0], s.goal[1]); g += `<circle class="gm-goal" cx="${gx}" cy="${gy}" r="${G.q * 0.4}"/>` + (s.items.some(p => p[0] === s.goal[0] && p[1] === s.goal[1]) ? '' : this.item(s, G, [s.goal[0], s.goal[1], s.goal[2] || 'star'])); }
      if (s.trail.length > 1) {
        const pts = s.trail.map(p => this.at(s, G, p[0], p[1]));
        g += `<polyline class="gm-trail" points="${pts.map(p => p.join(',')).join(' ')}"/>`;
        const a = pts[pts.length - 2], b = pts[pts.length - 1]; if (a[0] !== b[0] || a[1] !== b[1]) { const d = Math.hypot(b[0] - a[0], b[1] - a[1]), k = Math.max(0, d - G.q * 0.3) / d; g += W3.arrow(a[0], a[1], a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, { head: 16, w: 4, cls: 'gm-step' }); }
      }
      if (!this.noChar(s)) {
        const [cx, cy] = this.at(s, G, s.x, s.y), body = T2().charSVG ? T2().charSVG(s.char, G.q * (s.coords ? 0.85 : 0.78), s.col.char) : '';
        g += `<g data-char="1" transform="translate(${cx} ${cy}) rotate(${['circle', 'square', 'triangle', 'heart'].includes(s.char) ? 0 : s.h * 90})"><circle class="w3-hit${sel.char ? ' sel' : ''}" r="${G.q * 0.48}"/>${body}</g>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.coords ? 'Coordinate grid' : 'Grid map'}">${g}${labs}</svg>`;
      size(ctx, G.W, G.H);
    },
    // one move on a state: a direction ('up' ...), 'f' / 'b' (forward / back), 'L' / 'R' (a quarter turn); false = blocked
    move(s, m) {
      if (m === 'L' || m === 'R') { s.h = (s.h + (m === 'R' ? 1 : 3)) % 4; s.log.push(m); return true; }
      const d = m === 'f' ? s.h : m === 'b' ? (s.h + 2) % 4 : WORD.indexOf(m); if (d < 0) return false;
      const nx = s.x + VEC[d][0], ny = s.y + VEC[d][1];
      if (this.blocked(s, nx, ny)) return false;
      if (s.mode === 'arrows' && m !== 'f' && m !== 'b') s.h = d;
      s.x = nx; s.y = ny; s.log.push(s.mode === 'turns' ? (m === 'b' ? 'back' : 'f') : WORD[d]); s.trail.push([nx, ny]);
      return true;
    },
    // one move from a button or a tap (says why when it cannot go; says when it reaches the goal)
    step(ctx, m) {
      const s = ctx.s;
      if (!this.move(s, m)) { ctx.toast('That way is off the map or blocked'); return false; }
      if (s.goal && s.goal[0] === s.x && s.goal[1] === s.y && m !== 'L' && m !== 'R') ctx.toast('You reached the goal!');
    },
    // walk towards (x, y): arrows: across then up / down; turns: turn to face each way, then forward
    goTo(s, x, y) {
      let guard = 60;
      while ((s.x !== x || s.y !== y) && guard-- > 0) {
        const d = s.x !== x ? (x > s.x ? 1 : 3) : (y > s.y ? 0 : 2);
        if (s.mode === 'turns') { while (s.h !== d && guard-- > 0) this.move(s, ((d - s.h + 4) % 4) === 3 ? 'L' : 'R'); if (!this.move(s, 'f')) break; }
        else if (!this.move(s, WORD[d])) break;
      }
    },
    parts: '[data-cell], [data-char]',
    partLabel: (ctx, el) => { if (el.dataset.char) return 'The character'; const [x, y] = el.dataset.cell.split('_'); return ctx.s.coords ? `Point (${x}, ${y})` : `Square ${+x + 1} across, ${+y + 1} up`; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-cell], .wyt [data-char]'); return !g ? null : g.dataset.char ? 'char' : 'c' + g.dataset.cell; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(c\d+_\d+|char)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): with a character, a square (or point) = go there; with none, a point = plot it (or
    // take it away)
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, ch = el.closest && el.closest('[data-char]'), c = el.closest && el.closest('[data-cell]');
      if (ch) { ctx.sel = ctx.sel && ctx.sel.char ? null : { char: true }; return ctx.draw(); }
      if (!c) return;
      const [x, y] = c.dataset.cell.split('_').map(Number);
      if (this.noChar(s)) {
        const pi = s.plotted.findIndex(p => p[0] === x && p[1] === y);
        return ctx.act(() => {
          if (pi >= 0) { s.plotted.splice(pi, 1); return; }
          s.plotted.push([x, y]); const h = s.hidden.find(p => p[0] === x && p[1] === y); if (h) ctx.toast(h[2] ? 'You found ' + h[2] : 'You found a point');
        });
      }
      if (s.x === x && s.y === y) return;
      if (this.blocked(s, x, y)) return ctx.toast('That square is blocked');
      ctx.act(() => {
        const n = s.log.length; this.goTo(s, x, y);
        if (s.log.length === n) { ctx.toast('That way is off the map or blocked'); return false; }
        if (s.x !== x || s.y !== y) ctx.toast('It cannot go all the way there');
        else if (s.goal && s.goal[0] === x && s.goal[1] === y) ctx.toast('You reached the goal!');
      });
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => !this.noChar(ctx.s) && el.closest && el.closest('[data-char]') ? { c: 1 } : null,
        move: (ref, p) => { const s = ctx.s, G = this.geo(s), [x, y] = this.cellAt(s, G, p); if ((x !== s.x || y !== s.y) && this.inside(s, x, y) && Math.abs(x - s.x) + Math.abs(y - s.y) === 1) this.goTo(s, x, y); ctx.sel = { char: true }; },
        end: () => { ctx.sel = null; const s = ctx.s; if (s.goal && s.goal[0] === s.x && s.goal[1] === s.y) ctx.toast('You reached the goal!'); },
      });
    },
    cellC(ctx, x, y) { const s = ctx.s; return P2S(ctx, ...this.at(s, this.geo(s), x, y)); },
    help: [
      { demo: 'tap', say: 'Tap a square. The character goes there, one square at a time, and its path is drawn.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.min(ctx.s.C - 1, 2), Math.min(ctx.s.R - 1, 1))] }) },
      { demo: 'drag', say: 'Or drag the character one square at a time.', show: ctx => { const s = ctx.s, nx = s.x + 1 <= (s.coords ? s.C : s.C - 1) ? s.x + 1 : s.x - 1; return { pts: [def.cellC(ctx, s.x, s.y), def.cellC(ctx, nx, s.y)] }; } },
      { demo: 'field', say: 'Tap a ? under the map to see the moves or where it is.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button') || def.cellC(ctx, 0, 0)] }) },
      { demo: 'tap', say: 'The gear has Moves or Turns, Follow the route and Back to the start.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Ask students to say the moves before they tap: "3 right, 2 up". The moves under the map check them.',
      'Turns (in the gear): the character turns on its square (left or right) and moves forward the way it faces.',
      'Coordinates: across (x) first, then up (y). With no character, tap a point to plot it.'],
    coach: [{ at: ctx => { const p = def.cellC(ctx, ctx.s.x, ctx.s.y); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Tap a square to go there, or drag the character.', side: 'right' }, HELPBTN],
    moveText,
  };
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);
  TK.define(def);
})();
