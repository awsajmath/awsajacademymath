/* Kit tool: turns and directions. Key and set-up keys as before: { k: 'turns', start: 'up' | 'right' | 'north' | 90 ..., turn: 'quarter' |
   'half' | 'three-quarter' | 'full' | 1-8, dir: 'clockwise' | 'counterclockwise' | 'anticlockwise', end: true (already turned),
   hide: true (the turn's name is ? until shown; with end, only the start shows until then), around: [4 things: up, right, down, left], char: 'arrow' | 'bot' | 'teddy' ...,
   ways: 'clockwise' (no counterclockwise), anti }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap the picture = a quarter turn clockwise; tap a dot on the circle
   = turn clockwise to face it; drag the picture round = turn it (it settles on a quarter turn). Under the picture: Show the
   turn (when the problem has one), Quarter turn clockwise, Quarter turn counterclockwise; with hide, the turn's name (a ?).
   Behind the gear: Half turn, Back to the start, Start facing up | right | down | left. Show steps: where it starts, then one
   quarter turn a step, the dot it faces lit, then the turn's name. */
/* Turns: the set-up field job (Tim, 22 Dec). The pictures are drawn by window.AwsajJobs (tk/position.js).
     angle  { deg, base, ask: 'right' | 'name' | 'estimate' | 'than' | 'draw' | 'half' | 'rest', clock }  one angle opened as a turn next to a quarter turn
     angles { items: [{ l: 'A', deg, base }], want: 'right' | 'acute' | 'obtuse' | 'label' | 'draw' }     the same for a row of angles
     time   { h, q: 1 | 2 | 3, ask: 'read' | 'draw' | 'false' }                                          clock hands as turns
     walk   { cols, rows, at: [x, y], face, moves: ['F2', 'L', 'R', 'B1'], goal: [x, y, 'star'], point, ask } a counter turns and moves on squares
     fit    { pic, pieces }                                                                              a shape turns to fit its space
     spin   { sh, start, q, cw, shown, next, both }                                                      a pattern made by turning
     sweep  { deg, by: 10 | 45, from: 'left', claim, pick, draw, words }                                the arrow turns in tens (measure) or past 45, 90, 135 (estimate)
     pie    { parts: [[name, degrees]] }                                                                  sectors as turns, 360 in all
     board  { a, b, who: [names], hidden }                                                                the board makes a half turn: the view from the other side
     hour   { h }                                                                                         an o'clock time: 1 full turn of the long hand
     order  { items: [{ l, deg, base, len }], from: 'small' | 'great', pick }                            angles laid flat with a square corner, named, put in order (pick: circle the first)
     onto   { items: [2 angles], ask: 'greater' | 'smaller', say1, words, lb, v }                         one angle traced and laid on the other (len: 1 long, 0.45 short lines)
     facts  { list: ['acute', 'obtuse', 'lines', 'quarter', 'half', 'turned'], tf, words, v }              sentences about angles, 1 a step
     lines  { ask: 'find' | 'pairs' | 'straight' | 'meet', deg, rot, tri, items: [{ l, a, b, b2, stop }] }  2 lines that cross: across the point, a ruler on each line
     across { ask: 'find' | 'pairs' | 'bent' | 'pics', ... }                                             a tracing makes a half turn: does it land on the other angle?
     twolines { draw }                                                                                     2 parallel lines and 2 perpendicular lines: named or drawn
     point  { to }   house                                                                                which way an arrow points; draw a shape with 2 right angles
     these work with k: 'angle' too (tk/angle.js)
   every job: also (words after the answer), why, echo */
(function () {
  'use strict';
  const A = window.AwsajJobs; if (!A) return;
  const { J, K } = A, { sh, txt, lab, line, ring, pic, up, rad, cap, an, pl, upto, and, eqA, fin, INK, BLUE, C, y, o, g, a } = K, f1 = v => (+v).toFixed(1);
  const QN = ['', 'quarter turn', 'half turn', 'three-quarter turn', 'full turn'], GR = '#7b8896';
  const nameOf = d => d < 90 ? 'acute' : d === 90 ? 'right' : d < 180 ? 'obtuse' : d === 180 ? 'straight' : 'reflex';
  const ray = (R, d) => [R * Math.cos(rad(d)), -R * Math.sin(rad(d))];
  // the place of the vertex that puts the whole angle in the middle of a box
  function vertex(cx, cy, R, ds) { const P = [[0, 0]].concat(ds.map(d => ray(R, d))), X = P.map(p => p[0]), Y = P.map(p => p[1]); return [cx - (Math.min(...X) + Math.max(...X)) / 2, cy - (Math.min(...Y) + Math.max(...Y)) / 2]; }
  const hour = n => window.AwsajSlide && window.AwsajSlide.hour ? window.AwsajSlide.hour(n) : n;      // I to XII when the slide's clock has them
  const arm = (i, v, R, d, s, w, oo) => { const p = ray(R, d); return line(i, `M${f1(v[0])} ${f1(v[1])} L${f1(v[0] + p[0])} ${f1(v[1] + p[1])}`, s || INK, w || 8, oo); };
  const wedge = (i, v, R, d0, d1, c, oo) => ({ i, t: 'a', x: v[0], y: v[1], R, a0: 90 - d0, a1: 90 - d1, c, ...oo });
  const corner = (i, v, d, s, z, oo) => { const p = ray(z, d), q = ray(z, d + 90); return line(i, `M${f1(v[0] + p[0])} ${f1(v[1] + p[1])} l${f1(q[0])} ${f1(q[1])} l${f1(-p[0])} ${f1(-p[1])}`, s, 6, oo); };
  const dot = (i, v) => ({ i, t: 'c', x: v[0], y: v[1], R: 10, c: 'r' });
  J.angle = c => {
    const B = c.base || 0, G = c.deg, ask = c.ask || 'name', M = [90, 180, 270].reduce((p, q) => Math.abs(q - G) < Math.abs(p - G) ? q : p), S = [];
    if (ask === 'half') {
      const v = vertex(320, 180, 250, [0, 90]), L = [wedge('w1', v, 120, 0, 45, 'o'), wedge('w2', v, 120, 45, 90, 'g')], T = [arm('a1', v, 250, 0), arm('a2', v, 250, 90), arm('a3', v, 300, 45, GR, 6), corner('sq', v, 0, INK, 30)], ar = d => ({ i: 'ar', t: 'h', x: v[0], y: v[1], r: 90 - d, len: 225, c: 'k' });
      const t = (i, d, s, k) => { const p = ray(165, d); return lab(i, v[0] + p[0], v[1] + p[1], s, k, 30); };
      return { kind: 'half a quarter turn', eq: eqA('Angle a =', '45°'), steps: [{ say: `The corner is a right angle: ${y('90°')}. It is a quarter turn. A line cuts it.`, D: { el: [...T, dot('v', v), ar(0)] } }, { say: `Turn the arrow to the line. ${o('This turn')} is angle a.`, D: { el: [L[0], ...T, dot('v', v), ar(45)] } }, { say: `Turn on to the other side. ${g('This turn')} is the same size.`, D: { el: [...L, ...T, dot('v', v), ar(90)] } },
        { say: fin(c, `2 equal turns make 90°. 90 ÷ 2 = ${a('45°')}.`, 'The line cuts the right angle into 2 equal parts.', 'Half of <b>90</b> is <b>45</b>.'), D: { el: [...L, ...T, dot('v', v), ar(90), t('t1', 20, '45°', 'a'), t('t2', 68, '45°', 'a')] } }] };
    }
    if (ask === 'rest') {
      const v = [320, 290], r = 180 - G, T = [arm('a1', v, 280, 180), arm('a0', v, 280, 0), arm('a2', v, 240, r)], ar = d => ({ i: 'ar', t: 'h', x: v[0], y: v[1], r: 90 - d, len: 215, c: 'k' }), t = (i, d, s, k) => { const p = ray(175, d); return lab(i, v[0] + p[0], v[1] + p[1], s, k, 32); }, w1 = wedge('w1', v, 120, 180, r, 'o'), w2 = wedge('w2', v, 120, r, 0, 'g');
      return { kind: 'the rest of a half turn', eq: eqA(`180° − ${G}° =`, r + '°'), steps: [{ say: `From one end of the line to the other end is a half turn: ${y('180°')}.`, D: { el: [...T, dot('v', v), ar(180)] } }, { say: `Turn the arrow ${o(G + '°')}. It stops at the blue line.`, D: { el: [w1, ...T, dot('v', v), ar(r), t('t1', 180 - G / 2, G + '°', 'o')] } }, { say: `Turn on to the end of the line. ${g('This part')} is left.`, D: { el: [w1, w2, ...T, dot('v', v), ar(0), t('t1', 180 - G / 2, G + '°', 'o'), t('t2', r / 2, '?', 'g')] } },
        { say: fin(c, `180 − ${G} = ${r}. The other angle is ${a(r + '°')}.`, `${G} + ${r} = 180, a half turn.`, `<b>${G}</b> and <b>${r}</b> make <b>180</b>.`), D: { el: [w1, w2, ...T, dot('v', v), ar(0), t('t1', 180 - G / 2, G + '°', 'o'), t('t2', r / 2, r + '°', 'a')] } }].map(x => (x.D.el.find(e => e.i === 'a2').s = BLUE, x)) };
    }
    const show = ask === 'estimate' ? M : 90, all = [B, B + G, B + show].concat(ask === 'draw' ? [B + M] : [], [90, 180, 270].filter(d => d < G).map(d => B + d)), P1 = [[0, 0]].concat(all.map(d => ray(1, d))), ex = k => Math.max(...P1.map(p => p[k])) - Math.min(...P1.map(p => p[k])), R = c.clock ? 195 : Math.min(270, 570 / Math.max(ex(0), 0.1), 300 / Math.max(ex(1), 0.1)), v = vertex(320, 180, R, all), ar = d => ({ i: 'ar', t: 'h', x: v[0], y: v[1], r: 90 - d, len: R - 12, c: 'k' });
    const ck = c.clock ? [{ i: 'ck', t: 'c', x: v[0], y: v[1], R: 168, c: 'w' }].concat(upto(12).map(n => { const p = up(145, n * 30); return txt('n' + n, v[0] + p[0], v[1] + p[1], hour(n), isNaN(hour(n)) ? 21 : 26); })) : [];
    if (c.clock) { v[0] = 320; v[1] = 180; ck.forEach((e, i) => { const p = i ? up(145, i * 30) : [0, 0]; e.x = 320 + p[0]; e.y = 180 + p[1]; }); }
    const len = c.clock ? 112 : R, A1 = arm('a1', v, len, B), A2 = arm('a2', v, len, B + G), w = wedge('w', v, Math.min(R * 0.55, len * 0.7), B, B + G, 'o'), hd = d => ({ ...ar(d), len: len - 8 });
    const qm = [arm('q', v, len + (c.clock ? 0 : 6), B + show, C.g[1], 6, { dash: 1 })].concat(show === 90 ? [corner('sq', v, B, C.g[1], 36, { w: 1 })] : []), qs = G < show ? 1 : -1, qp = ray(len * 0.8, B + show).map((v2, j) => v2 + ray(50, B + show + 90 * qs)[j]), ql = lab('ql', Math.max(90, Math.min(550, v[0] + qp[0])), Math.max(24, v[1] + qp[1]), show + '°', 'g', 26, { w: 1 });
    const at = t => lab('ans', 320, 379, t, 'a', 32), nm = nameOf(G), cmp = G < 90 ? 'less than' : G === 90 ? 'the same as' : 'more than';
    if (ask === 'draw') {
      S.push({ say: 'Draw one arm. The red dot is the vertex.', D: { el: [A1, dot('v', v), hd(B)] } });
      if (G === 90) S.push({ say: `Turn the arrow ${o('1 quarter turn')}: a square corner. That is 90°.`, D: { el: [w, A1, corner('sq', v, B, C.g[1], 36), dot('v', v), hd(B + 90)] } });
      else { const vv = vertex(320, 200, R, [B, B + M]); const m = e => ({ ...e }); void vv; void m; S.push({ say: `Turn the arrow to ${g(M + '°')}: ${M === 180 ? 'a half turn, a straight line' : an(QN[M / 90])}.`, D: { el: [...qm, A1, dot('v', v), hd(B + M)] } }, { say: `Turn ${G < M ? 'back' : 'on'} a little. ${G}° is a bit ${G < M ? 'less' : 'more'} than ${M}°.`, D: { el: [w, ...qm, A1, dot('v', v), hd(B + G)] } }); }
      S.push({ say: fin(c, `Draw the second arm on the arrow. The angle is ${G === 90 ? '' : 'about '}${a(G + '°')}: ${G === 90 ? 'a right angle' : an(nm) + ' angle'}.`, G === 90 ? 'A quarter turn is 90 degrees.' : `${G} is more than 90 and less than 180.`, `The angle is ${G === 90 ? '' : 'about '}<b>${G}</b> degrees.`), D: { el: [w, A1, A2, ...(G === 90 ? [corner('sq', v, B, C.g[1], 36)] : qm), dot('v', v), at(G + '°')] } });
      return { kind: 'draw it', eq: eqA('The angle:', G + '°'), steps: S };
    }
    if (ask === 'than') {
      S.push({ say: 'A right angle is a quarter turn. Start on the first arm.', D: { el: [A1, dot('v', v), hd(B)] } }, { say: `Turn 1 quarter: ${g('90°')}.`, D: { el: [wedge('w0', v, R * 0.55, B, B + 90, 'g'), ...qm, ...(c.clock ? [] : [ql]), A1, dot('v', v), hd(B + 90)] } }, { say: `${G}° is ${o(Math.abs(G - 90) + '° more')}. Turn on a little.`, D: { el: [wedge('w0', v, R * 0.55, B, B + 90, 'g'), wedge('w1', v, R * 0.55, B + 90, B + G, 'o'), ...qm, ...(c.clock ? [] : [ql]), A1, dot('v', v), hd(B + G)] } });
      S.push({ say: fin(c, `${G} is more than 90. ${G}° is ${a('bigger')} than a right angle.`, `It turns past the square corner. It is ${an(nm)} angle.`, `<b>${G}</b> is bigger than <b>90</b>.`), D: { el: [wedge('w0', v, R * 0.55, B, B + 90, 'g'), wedge('w1', v, R * 0.55, B + 90, B + G, 'o'), ...qm, ...(c.clock ? [] : [ql]), A1, A2, dot('v', v), at(G + '°')] } });
      return { kind: 'bigger than a right angle', eq: eqA(`${G}° is`, 'bigger than 90°'), steps: S };
    }
    S.push({ say: c.clock ? 'The hands are the 2 arms. Put the arrow on one hand.' : 'Put the arrow on one arm. It has not turned yet.', D: { el: [...ck, A1, A2, dot('v', v), hd(B)] } }, { say: `Turn the arrow to the other ${c.clock ? 'hand' : 'arm'}. ${o('This turn')} is the angle.`, D: { el: [...ck, w, A1, A2, dot('v', v), hd(B + G)] } });
    S.push({ say: ask === 'estimate' ? `Now show ${g(show === 90 ? 'a quarter turn: 90°' : show === 180 ? 'a half turn: 180°' : '3 quarter turns: 270°')}.` : `Now show ${g('a quarter turn')}: a square corner, 90°.`, D: { el: [...ck, w, A1, A2, ...qm, ...(c.clock ? [] : [ql]), dot('v', v), hd(B + G)] } });
    if (ask === 'estimate') { const d = Math.abs(G - M);
      S.push({ say: fin(c, `The angle is ${d > 12 ? 'less' : 'a little ' + (G < M ? 'less' : 'more')} than ${M}°.${d > 12 && G < M ? ` It is more than half of ${M}°.` : ''} It is about ${a(G + '°')}.`, `We compare it with ${an(show === 270 ? 'three-quarter turn' : QN[M / 90])}.`, `About <b>${G}</b> degrees.`).replace(d > 12 && G > M ? 'less than' : '\u0001', 'more than'), D: { el: [...ck, w, A1, A2, ...qm, ...(c.clock ? [] : [ql]), dot('v', v), at('about ' + G + '°')] } });
      return { kind: 'estimate', eq: eqA('About', G + '°'), steps: S }; }
    const yes = G === 90; if (ask === 'right') S.push({ say: fin(c, `The turn is ${cmp} a quarter turn. ${yes ? `${a('Yes')}, it is ${a('a right angle')}.` : `${a('No')}, it is not a right angle.`}`, yes ? 'A right angle is a quarter turn, any way it is turned.' : 'A right angle is exactly a quarter turn.', yes ? 'A quarter turn is a <b>right angle</b>.' : `${cap(cmp)} a quarter turn: not a right angle.`), D: { el: [...ck, w, A1, A2, ...qm, dot('v', v), at(yes ? 'right angle' : 'not right')] } });
    else S.push({ say: fin(c, `The turn is ${cmp} a quarter turn. The angle is ${a(nm)}.`, { acute: 'An acute angle is smaller than a right angle.', right: 'A right angle is exactly a quarter turn.', obtuse: 'It is bigger than a right angle and smaller than a straight line.', reflex: 'It is bigger than a half turn.' }[nm], `${cap(cmp)} a quarter turn: <b>${nm}</b>.`), D: { el: [...ck, w, A1, A2, ...qm, dot('v', v), at(nm)] } });
    return { kind: ask === 'right' ? 'right angle?' : 'name it', eq: eqA(ask === 'right' ? 'Right angle?' : 'The angle is', ask === 'right' ? (yes ? 'Yes' : 'No') : nm), steps: S };
  };
  J.angles = c => {
    const L = c.items, n = L.length, sq = n === 4 || n === 5, cl = n === 5 ? 3 : 2, cw = sq ? 640 / cl : 640 / n, R = sq ? 84 : Math.min(cw * 0.46, 130), CX = i => cw * ((sq ? i % cl : i) + 0.5 + (n === 5 && i > 2 ? 0.5 : 0)), oy = i => sq && i >= cl ? 206 : 0, want = c.want || 'right', V = L.map((z, i) => vertex(CX(i), sq ? 84 + oy(i) : 135, R, [z.base || 0, (z.base || 0) + z.deg].concat(z.deg > 180 ? [(z.base || 0) + 90, (z.base || 0) + 180] : []))), F = i => L[i].base || 0;
    const ln = z => R * (z.len || 1), arms = L.flatMap((z, i) => [arm('p' + i, V[i], ln(z), F(i), INK, 6), arm('q' + i, V[i], ln(z), F(i) + z.deg, INK, 6)]), lt = L.map((z, i) => z.l ? sq ? txt('l' + i, CX(i) - (cl > 2 ? 88 : 128), 34 + oy(i), z.l, 34) : txt('l' + i, CX(i), 278, z.l, 34) : null).filter(Boolean);
    const ar = on => L.map((z, i) => ({ i: 'r' + i, t: 'h', x: V[i][0], y: V[i][1], r: 90 - F(i) - (on ? z.deg : 0), len: ln(z) - 4, w1: 8, c: 'k', w: 1 })), wd = L.map((z, i) => wedge('w' + i, V[i], Math.min(R * 0.5, ln(z) * 0.8), F(i), F(i) + z.deg, 'o', i ? { w: 1 } : {})), qt = L.flatMap((z, i) => [arm('k' + i, V[i], R * 0.98, F(i) + 90, C.g[1], 5, { dash: 1, w: 1 }), corner('s' + i, V[i], F(i), C.g[1], R * 0.24, i ? { w: 1 } : {})]);
    const pp = L.map((z, i) => lab('m' + i, CX(i), sq ? 178 + oy(i) : 332, want === 'label' ? nameOf(z.deg) : z.deg < 90 ? 'less' : z.deg === 90 ? 'the same' : 'more', want === 'label' ? 'a' : 'w', 27)), hit = L.map((z, i) => i).filter(i => want === 'label' || (want === 'bigger' ? L[i].deg > 90 : nameOf(L[i].deg) === want));
    if (want === 'draw' && L.every(z => z.deg < 90)) { const el0 = L.map((z, i) => arm('p' + i, V[i], R, F(i), INK, 6)); return { kind: 'draw them', eq: eqA('Each angle:', 'less than 90°'), steps: [{ say: 'Draw 1 arm for each angle. The arms can go any way.', D: { el: [...el0, ...ar(0)] } }, { say: `Show ${g('a quarter turn')} on each: a square corner, 90°.`, D: { el: [...el0, ...qt, ...ar(0)] } }, { say: `Turn each arrow. Stop ${o('before')} the quarter turn.`, D: { el: [...wd, ...el0, ...qt, ...ar(1)] } }, { say: fin(c, `Draw the second arms on the arrows. These are ${a(n + ' acute angles')}.`, 'Any angle less than a right angle is acute.', 'Less than a quarter turn: <b>acute</b>.'), D: { el: [...wd, ...arms, ...qt, ...ar(1)] } }] }; }
    if (want === 'draw') { const el0 = L.map((z, i) => arm('p' + i, V[i], R, F(i), INK, 6)); return { kind: 'draw them', eq: eqA('Each angle:', '90°'), steps: [{ say: `Draw 1 arm for each angle. The arms can go any way.`, D: { el: [...el0, ...ar(0)] } }, { say: `Turn each arrow ${o('1 quarter turn')}.`, D: { el: [...wd, ...el0, ...ar(1)] } }, { say: fin(c, `Draw the second arms. Mark the square corners. These are ${a(n + ' right angles')}.`, 'A right angle is a quarter turn, any way it is turned.', `${n} quarter turns. <b>${n}</b> right angles.`), D: { el: [...wd, ...arms, ...L.map((z, i) => corner('s' + i, V[i], F(i), C.g[1], R * 0.24)), ...ar(1)] } }] }; }
    const ls = and(hit.map(i => L[i].l)), wn = want === 'bigger' ? 'bigger than 90°' : want;
    const S = [{ say: 'Put an arrow on one arm of each angle.', D: { el: [...arms, ...lt, ...ar(0)] } }, { say: `Turn each arrow to the other arm. ${o('The turn')} is the angle.`, D: { el: [...wd, ...arms, ...lt, ...ar(1)] } }, { say: `Show ${g('a quarter turn')} on each: a square corner, 90°.`, D: { el: [...wd, ...arms, ...qt, ...lt, ...ar(1)] } }];
    if (want === 'label') S.push({ say: fin(c, K.mark(c.words || '') || L.map((z, i) => `${z.l ? z.l + ' is ' : z.deg + '° is '}${a(nameOf(z.deg))}`).join(', ') + '.', 'Less than a quarter turn is acute. More is obtuse. More than a half turn is reflex.'.replace(/ More than a half.*/, x => L.some(z => z.deg > 180) ? x : ''), 'Compare each turn with a <b>quarter turn</b>.'), D: { el: [...wd, ...arms, ...qt, ...lt, ...ar(1), ...pp] } });
    else S.push({ say: 'Is each turn less than a quarter turn, the same, or more?', D: { el: [...wd, ...arms, ...qt, ...lt, ...ar(1), ...pp] } }, { say: fin(c, `Circle ${a(ls)}. ${hit.length > 1 ? 'They are' : 'It is'} ${want === 'bigger' ? 'more than a quarter turn' : { right: 'exactly a quarter turn', acute: 'less than a quarter turn', obtuse: 'more than a quarter turn' }[want]}.`, { right: 'A right angle is a quarter turn, any way it is turned.', acute: 'An acute angle is smaller than a right angle.', obtuse: 'An obtuse angle is bigger than a right angle.', bigger: 'A quarter turn is 90 degrees.' }[want], `<b>${ls}</b>: ${wn}.`), D: { el: [...wd, ...arms, ...qt, ...lt, ...ar(1), ...pp, ...hit.map(i => sq ? ring('g' + i, CX(i), 102 + oy(i), cw - 12, 196) : ring('g' + i, CX(i), 182, cw - 10, 350))] } });
    return { kind: 'compare angles', eq: eqA(c.lb || (want === 'label' ? 'The names' : 'Circle'), c.v || want === 'label' ? c.v || L.map(z => nameOf(z.deg)).join(', ') : ls), steps: S };
  };
  ['angle', 'angles'].forEach(k => { const f = J[k]; J[k] = c => { const p = f(c); p && p.steps.forEach(s => { s.D.H = 404; }); return p; }; });
  /* ---- angles laid on each other, put in order, crossed (23 Dec). A line is drawn flat (0 degrees) and turned, so it slides and turns from step to step. */
  const armT = (i, v, R, d, s, w, oo) => ({ ...line(i, `M0 0 L${f1(R)} 0`, s || INK, w || 8, { w: 1 }), x: v[0], y: v[1], r: -d, ...oo }), wedT = (i, v, R, b, d, c, oo) => ({ i, t: 'a', x: v[0], y: v[1], R, a0: 90, a1: 90 - d, r: -b, c, w: 1, ...oo });
  const cornT = (i, v, z, oo) => ({ ...line(i, `M${f1(z)} 0 v${f1(-z)} h${f1(-z)}`, C.g[1], 6, { w: 1 }), x: v[0], y: v[1], r: 0, ...oo }), qDash = (i, v, R) => [armT('k' + i, v, R, 90, C.g[1], 5, { dash: 1 }), cornT('s' + i, v, Math.min(40, R * 0.24))];
  const KW = { acute: 'less than the corner', right: 'right angles', obtuse: 'more than the corner' }, KC = { acute: o, right: y, obtuse: g };
  // the angles of a problem in their own places: v = the slide's way (it opens up), or flat on 1 line with a square corner
  function spots(L) {
    const n = L.length, sq = n === 4, cw = sq || n === 2 ? 320 : 640 / n, w1 = z => 1 + Math.max(0, -Math.cos(rad(z.deg))), R = sq ? 112 : Math.min(170, ...L.map(z => (cw - 26) / w1(z))), X = k => cw * ((sq ? k % 2 : k) + 0.5), Y = k => sq ? 78 + 204 * (k > 1 ? 1 : 0) : 134;
    const len = z => R * (z.len || 1), base = z => z.base != null ? z.base : 90 - z.deg / 2, V = (z, k, flat) => { const b = flat ? 0 : base(z); return vertex(X(k), Y(k), len(z), [b, b + z.deg].concat(flat ? [90] : [])); };
    const one = (z, i, k, flat, c) => { const v = V(z, k, flat), b = flat ? 0 : base(z); return [wedT('w' + i, v, Math.min(R * 0.42, len(z) * 0.7), b, z.deg, c || 'o'), ...(flat ? qDash(i, v, len(z) * 0.96) : []), armT('p' + i, v, len(z), b), armT('q' + i, v, len(z), b + z.deg)]; };
    return { R, X, Y, sq, cw, one, lt: (z, i, k) => txt('l' + i, sq ? X(k) - 136 : X(k), sq ? Y(k) - 52 : 262, z.l, 38, INK, { w: 1 }), tag: (i, k, t, c) => lab('m' + i, X(k), sq ? Y(k) + 98 : 318, t, c || 'w', sq ? 25 : 28, { w: 1 }), ring: (id, k) => ring(id, X(k), sq ? Y(k) + 20 : 180, cw - 10, sq ? 196 : 346) };
  }
  // two angles on the same corner and the same flat line: the small one inside
  function laid(L, i, j, end) {
    const lo = (L[i].deg - L[j].deg || (L[i].len || 1) - (L[j].len || 1)) <= 0 ? i : j, hi = lo === i ? j : i, R = 190, len = z => R * (z.len || 1), v = vertex(320, 176, R, [0, L[lo].deg, L[hi].deg]), at = (k, s) => { const z = L[k], p = ray(len(z) - 14, z.deg), q = ray(34, z.deg + 90 * s); return lab('t' + k, v[0] + p[0] + q[0], v[1] + p[1] + q[1], z.l, end === z.l ? 'a' : k === lo ? 'o' : 'g', 28, { w: 1 }); };
    return [wedT('w' + hi, v, R * 0.62, 0, L[hi].deg, 'g'), wedT('w' + lo, v, R * 0.4, 0, L[lo].deg, 'o'), armT('p' + hi, v, len(L[hi]), 0), armT('p' + lo, v, len(L[lo]), 0), armT('q' + hi, v, len(L[hi]), L[hi].deg, C.g[1]), armT('q' + lo, v, len(L[lo]), L[lo].deg, C.o[1], L[lo].deg === L[hi].deg ? 13 : 8), at(hi, 1), at(lo, -1)];
  }
  const mk = t => K.mark(t.replace(/\{(.*?)\}/g, (_, z) => y(z)));
  const kinds = L => ['acute', 'right', 'obtuse'].map(k => [k, L.filter(z => nameOf(z.deg) === k).map(z => z.l)]).filter(z => z[1].length), kSay = K1 => K1.map(([k, l]) => `${KC[k](and(l))} ${k === 'right' ? `${l.length > 1 ? 'fit: right angles' : 'fits: a right angle'}` : `${l.length > 1 ? 'are' : 'is'} ${k === 'acute' ? 'less' : 'more'}: ${k}`}.`).join(' ');
  J.order = c => {
    const L = c.items, S0 = spots(L), idx = L.map((_, i) => i), up2 = c.from !== 'great', ord = idx.slice().sort((p, q) => (L[p].deg - L[q].deg) * (up2 ? 1 : -1)), K1 = kinds(L), res = c.pick ? L[ord[0]].l : ord.map(i => L[i].l).join(', '), pic1 = (flat, k) => idx.flatMap(i => S0.one(L[i], i, k ? k[i] : i, flat)), lt = k => idx.map(i => S0.lt(L[i], i, k ? k[i] : i));
    const S = [{ say: `Look at how wide each angle opens. We look for the ${y(c.pick ? (up2 ? 'smallest' : 'greatest') : up2 ? 'smallest first' : 'greatest first')}.`, D: { el: [...pic1(0), ...lt()] } }, { say: `Lay 1 line flat. Put ${g('a square corner')} in each angle.`, D: { el: [...pic1(1), ...lt()] } }, { say: kSay(K1), D: { el: [...pic1(1), ...lt(), ...idx.map(i => S0.tag(i, i, nameOf(L[i].deg)))] } }];
    K1.filter(z => z[1].length === 2 && !(c.pick && !z[1].includes(res))).forEach(([k, l]) => { const [p, q] = l.map(t => L.findIndex(z => z.l === t)), lo = L[p].deg < L[q].deg ? p : q, hi = lo === p ? q : p; S.push({ say: `${l[0]} and ${l[1]} are both ${k}. Lay ${L[lo].l} on ${L[hi].l}. ${o(L[lo].l)} is inside, so ${L[lo].l} is smaller.`, D: { el: laid(L, p, q) } }); });
    const at = idx.map(i => ord.indexOf(i)), last = c.pick ? [...pic1(1), ...lt(), S0.ring('g', ord[0])] : [...pic1(1, at), ...lt(at), ...idx.map(i => S0.tag(i, at[i], ['1st', '2nd', '3rd', '4th'][at[i]], 'a'))];
    const nm = K1.map(z => z[0]); if (!up2) nm.reverse();
    S.push({ say: fin(c, c.pick ? `${res} opens the ${up2 ? 'least' : 'widest'}. Circle ${a(res)}.` : `Write the ${up2 ? 'smallest' : 'greatest'} first: ${a(res)}.`, 'A greater angle opens wider. It has a greater turn.', c.pick ? `<b>${res}</b> is the ${up2 ? 'smallest' : 'greatest'} angle.` : nm.length > 2 ? `<b>${cap(nm[0])}</b>, then ${nm[1]}, then <b>${nm[2]}</b>.` : `<b>${cap(nm[0])}</b> first. <b>${cap(nm[nm.length - 1])}</b> last.`), D: { el: last } });
    return { kind: 'order angles', eq: eqA(c.pick ? 'Circle' : 'The order:', res), steps: S };
  };
  J.onto = c => {
    const L = c.items, S0 = spots(L), [A, B] = L, eq = A.deg === B.deg, hi = eq ? ((A.len || 1) > (B.len || 1) ? A : B) : A.deg > B.deg ? A : B, lo = hi === A ? B : A, ask = c.ask || 'greater', K1 = kinds(L), base = f => [0, 1].flatMap(i => S0.one(L[i], i, i, f)).concat(L.map((z, i) => S0.lt(z, i, i))), long = (A.len || 1) !== (B.len || 1) ? ((A.len || 1) > (B.len || 1) ? A : B) : null;
    const res = c.v || (ask === 'smaller' ? lo.l : hi.l), said = c.words ? K.mark(c.words) : eq ? `They are ${a('the same')}.` : ask === 'smaller' ? `${lo.l} is inside ${hi.l}. Circle ${a(lo.l)}.` : `${hi.l} opens wider than ${lo.l}. Circle ${a(hi.l)}.`;
    return { kind: 'lay one angle on the other', eq: eqA(c.lb || 'Circle', res), steps: [
      { say: c.say1 ? mk(c.say1) : long ? `${y(long.l)} has longer lines. Does ${long.l} open wider? We check.` : `Look at how wide ${y('A')} and ${y('B')} open.`, D: { el: base(0) } },
      { say: `Lay 1 line flat. Put ${g('a square corner')} in each. ${K1.length > 1 ? kSay(K1) : `Both are ${K1[0][1].length ? KW[K1[0][0]] : ''}: ${o(K1[0][0])}. So we look closer.`}`, D: { el: [...base(1), ...L.map((z, i) => S0.tag(i, i, nameOf(z.deg)))] } },
      { say: `Trace ${o(lo.l)}. Lay it on ${g(hi.l)}. The corners and the flat lines match.`, D: { el: laid(L, 0, 1) } },
      { say: fin(c, `${eq ? 'The other lines match too. ' : ''}${said}`, eq || long ? 'The angle is the turn, not the length of the lines.' : 'The angle that opens wider has the greater turn.', eq ? 'The <b>same turn</b>. The <b>same angle</b>.' : ask === 'smaller' ? `<b>${lo.l}</b> is inside. <b>${lo.l}</b> is smaller.` : `<b>${hi.l}</b> opens wider. <b>${hi.l}</b> is greater.`), D: { el: laid(L, 0, 1, c.show ? c.show : eq ? '' : ask === 'smaller' ? lo.l : hi.l) } }] };
  };
  // sentences about angles, one step each: true or false
  J.facts = c => {
    const L = c.list, v = [320, 270], R = 210, q = [...qDash(0, v, R), lab('kl', v[0] + 122, v[1] - R + 8, 'right angle', 'g', 27, { w: 1 })], tf = c.tf || [], qt = L[0] === 'quarter', hd = d => ({ i: 'ar', t: 'h', x: v[0], y: v[1], r: 90 - d, len: R - 8, c: 'k', w: 1 });
    const A1 = armT('p0', v, R, 0), D = { acute: [wedT('w0', v, 110, 0, 45, 'o'), ...q, A1, armT('q0', v, R, 45), lab('a0', v[0] + 178, v[1] - 92, 'acute', 'o', 27)], obtuse: [wedT('w0', v, 110, 0, 135, 'o'), ...q, A1, armT('q0', v, R, 135), lab('a1', v[0] - 200, v[1] - 90, 'obtuse', 'o', 27)] };
    D.lines = [...[[110, 95], [370, 200]].flatMap(([x, r], i) => [wedT('u' + i, [x, 270], 62, 0, 60, i ? 'g' : 'o'), armT('m' + i, [x, 270], r, 0), armT('n' + i, [x, 270], r, 60)]), lab('a2', 158, 318, 'the same turn', 'o', 24), lab('a3', 470, 318, 'the same turn', 'g', 24)];
    D.quarter = [wedT('w0', v, 110, 0, 90, 'o'), A1, armT('q0', v, R, 90), cornT('s0', v, 44), hd(90)]; D.half = [wedT('w0', v, 110, 0, 90, 'o'), wedT('w1', v, 110, 90, 90, 'g'), A1, armT('q0', v, R, 90), armT('q1', v, R, 180), hd(180), lab('a4', v[0] + 74, v[1] - 74, '1', 'o', 28), lab('a5', v[0] - 74, v[1] - 74, '2', 'g', 28)];
    { const z = [320, 285]; D.turned = [wedT('w0', z, 110, 45, 90, 'o'), armT('p0', z, R, 45), armT('q0', z, R, 135), { ...cornT('s0', z, 44), r: -45 }]; }
    const T = { acute: `An acute angle stops ${o('before')} the corner. It is less than a right angle.`, obtuse: `An obtuse angle goes ${o('past')} the corner. It is greater than a right angle.`, lines: `Make the lines longer. The turn stays ${o('the same')}. The angle is not greater.`, quarter: `Turn the arrow ${o('1 quarter turn')}. It makes a square corner. That is a right angle.`, half: `Turn 1 quarter more: ${g('a half turn')}. It is 2 right angles.`, turned: `Turn the whole corner. The square corner ${o('still fits')}. It is still a right angle.` };
    const st = L.map((k, i) => ({ say: T[k] + (tf[i] ? ` Sentence ${i + 1}: ${o(tf[i])}.` : ''), D: { el: D[k] } })), k9 = L[L.length - 1], both = L.includes('acute') && L.includes('obtuse') && k9 === 'obtuse';
    const e9 = both ? [wedT('w1', v, 130, 0, 135, 'g'), wedT('w0', v, 80, 0, 45, 'o'), ...q, A1, armT('q1', v, R, 135), armT('q0', v, R, 45), D.acute[6], D.obtuse[6]] : D[k9];
    return { kind: 'true or false about angles', eq: eqA(c.lb || 'True or False?', c.v), steps: [{ say: c.say1 ? mk(c.say1) : qt ? 'Put the arrow on 1 line. It has not turned yet.' : `Start with ${g('a right angle')}: a square corner. We compare with it.`, D: { el: qt ? [A1, hd(0)] : [...q, A1] } }, ...st, { say: fin(c, K.mark(c.words), c.why || 'We compare the turn with a square corner.', c.echo || '<b>Acute</b>: less. <b>Obtuse</b>: greater.'), D: { el: e9 } }] };
  };
  /* crossing lines: items [{ l, a, b, b2 (the second line bends to b2), stop (it stops at the point) }] */
  const oneLine = (z, k, v, R, c1, c2) => [armT('f' + k, v, R, z.a, c1), armT('h' + k, v, R, z.a + 180, c1), armT('i' + k, v, R, z.b, c2), ...(z.stop ? [] : [armT('j' + k, v, R, z.b2 != null ? z.b2 : z.b + 180, c2)])];
  const face = (z, k, v, r, c1, c2) => [wedT('u' + k, v, r, z.a, z.b - z.a, c1), wedT('v' + k, v, r, z.stop ? z.b : z.a + 180, z.stop ? 180 - z.b + z.a : (z.b2 != null ? z.b2 : z.b + 180) - z.a - 180, c2 || c1)];
  const mid2 = (v, r, d) => { const p = ray(r, d); return [v[0] + p[0], v[1] + p[1]]; };
  J.lines = c => {
    const ask = c.ask, v = [320, 180], R = 178;
    if (ask === 'meet') { const z = c.items[0], P = (a1, b1) => oneLine(z, 0, v, R + 60, a1, b1); return { kind: 'do they cross', eq: eqA('Do they cross?', 'Yes'), steps: [{ say: `Follow ${o('line 1')} with your finger. It is straight.`, D: { el: P(C.o[1]) } }, { say: `Follow ${g('line 2')}. It is straight too.`, D: { el: P(C.o[1], C.g[1]) } }, { say: 'Find the point where they meet. Both lines go on after it.', D: { el: [...P(C.o[1], C.g[1]), { ...dot('pt', v), R: 13 }] } }, { say: fin(c, `${a('Yes')}, the 2 lines cross.`, 'They meet at 1 point and go on.', 'Lines that <b>cross</b> meet at 1 point.'), D: { el: [...P(C.o[1], C.g[1]), { ...dot('pt', v), R: 13 }, ring('g', v[0], v[1], 74, 74)] } }] }; }
    if (ask === 'straight') {
      const L = c.items, n = L.length, cw = 640 / n, one = n === 1, r1 = one ? 178 : cw * 0.45, X = i => cw * (i + 0.5), vv = i => [X(i), one ? 180 : 150], ok = z => z.b2 == null && !z.stop, base = L.flatMap((z, i) => [...face(z, i, vv(i), r1 * 0.36, 'y'), ...oneLine(z, i, vv(i), r1)]), lt = one ? [] : L.map((z, i) => txt('l' + i, X(i), 276, z.l, 36)), rul = (i, d, s) => ({ ...line('r' + i + s, `M${f1(-r1 - 14)} 0 L${f1(r1 + 14)} 0`, C.g[1], 5, { dash: 1, w: 1 }), x: vv(i)[0], y: vv(i)[1], r: -d });
      const tag = (i, t, k) => lab('m' + i, X(i), one ? 338 : 328, t, k, one ? 30 : 27), T = z => ok(z) ? 'it fits' : z.stop ? 'line 2 stops' : 'line 2 bends', hit = L.filter(ok).map(z => z.l);
      return { kind: 'vertical angles?', eq: eqA(c.lb || (one ? 'Vertical angles?' : 'Circle'), c.v || (one ? 'No' : and(hit))), steps: [{ say: `Vertical angles need ${y('2 straight lines')} that cross.`, D: { el: [...base, ...lt] } }, { say: `Lay ${g('a ruler')} on line 1${one ? '' : ' in each picture'}. It is straight.`, D: { el: [...base, ...lt, ...L.map((z, i) => rul(i, z.a, 'x'))] } }, { say: `Lay the ruler on line 2. ${one ? `The line leaves the ruler. ${o('It bends')}.` : L.map(z => `${z.l}: ${ok(z) ? g('it is straight and goes on') : o(z.stop ? 'the line stops, it does not cross' : 'the line bends')}.`).join(' ')}`, D: { el: [...base, ...lt, ...L.map((z, i) => ({ ...rul(i, z.b, 'x') })), ...L.map((z, i) => tag(i, T(z), ok(z) ? 'g' : 'o'))] } },
        { say: fin(c, c.words ? K.mark(c.words) : `Circle ${a(and(hit))}.`, 'Vertical angles face each other where 2 straight lines cross.', '2 <b>straight</b> lines that <b>cross</b>.'), D: { el: [...base, ...lt, ...(one ? [tag(0, 'not 2 straight lines', 'a')] : L.map((z, i) => ok(z) ? ring('g' + i, X(i), 178, cw - 12, 340) : null).filter(Boolean))] } }] };
    }
    const z = c.items ? c.items[0] : { a: c.rot || 0, b: (c.rot || 0) + c.deg }, N = c.names || 'abcd', B = [z.a, z.b, z.a + 180, z.b + 180, z.a + 360], sec = (i, k) => wedT('w' + i, v, i % 2 === (z.b - z.a < 90 ? 0 : 1) ? 92 : 74, B[i], B[i + 1] - B[i], k), nm = (i, t, k, f) => { const p = mid2(v, i % 2 === (z.b - z.a < 90 ? 0 : 1) ? 128 : 112, (B[i] + B[i + 1]) / 2); return lab('n' + i, p[0], p[1], t, k || 'w', f || 32, { w: 1 }); }, Ls = oneLine(z, 0, v, R + (c.rot ? 0 : 60));
    if (ask === 'pairs') { const T = u => N.split('').map((t, i) => nm(i, t, u[i])), all = u => [0, 1, 2, 3].filter(i => u[i]).map(i => sec(i, u[i])); return { kind: 'opposite pairs', eq: eqA('Circle', `${N[0]} and ${N[2]}, ${N[1]} and ${N[3]}`), steps: [{ say: '2 straight lines cross. They make 4 angles.', D: { el: [...Ls, ...T([])] } }, { say: `Start in ${o(N[0])}. Go across the point. You are in ${o(N[2])}. They face each other.`, D: { el: [...all(['o', 0, 'o']), ...Ls, ...T(['o', 0, 'o'])] } }, { say: `Start in ${g(N[1])}. Go across the point. You are in ${g(N[3])}.`, D: { el: [...all(['o', 'g', 'o', 'g']), ...Ls, ...T(['o', 'g', 'o', 'g'])] } }, { say: fin(c, `Circle ${a(`${N[0]} and ${N[2]}`)}, and ${a(`${N[1]} and ${N[3]}`)}.`, `${N[0]} and ${N[1]} are next to each other. They are not opposite.`, '<b>Across the point</b>: vertical angles.'), D: { el: [...all(['o', 'g', 'o', 'g']), ...Ls, ...T('aaaa')] } }] }; }
    if (ask === 'find') { const k = c.deg, nn = c.name || 'a', tr = c.tri ? [line('bs', `M${mid2(v, R, z.a + 180).map(f1).join(' ')} L${mid2(v, R, z.b + 180).map(f1).join(' ')}`, INK, 8)] : [], P = (e, t, u) => ({ el: [sec(0, 'y'), ...(e ? [sec(2, e)] : []), ...tr, ...Ls, nm(0, k + '°', 'y'), { ...nm(2, t, u), ...(c.tri ? { x: v[0], y: v[1] + 66 } : {}) }] }); return { kind: 'vertical angles', eq: eqA(c.lb || `${nn} =`, c.v || k + '°'), steps: [{ say: `2 straight lines cross. We know ${y(k + '°')}. Find ${nn}.`, D: P(0, nn) }, { say: `Start in ${k}°. Go across the point. You are in ${o(nn)}. The 2 angles face each other.`, D: P('o', nn, 'o') }, { say: fin(c, c.words ? K.mark(c.words) : `Vertical angles are equal: ${nn} = ${a(k + '°')}.`, 'The same 2 lines make both angles.', `Across the point: <b>equal</b>.`), D: P('o', c.v ? nn : k + '°', 'a') }] }; }
    return null;
  };
  // a tracing of the angle makes a half turn about the point: does it land on the other angle?
  J.across = c => {
    const L = c.items || [{ a: c.rot || 0, b: (c.rot || 0) + c.deg }], n = L.length, cw = 640 / n, one = n === 1, R = one ? 176 : cw * 0.44, X = i => cw * (i + 0.5), v = i => [X(i), one ? 180 : 150], N = c.names || 'abcd', base = L.flatMap((z, i) => oneLine(z, i, v(i), R, '#8a96a3', '#8a96a3')), tr = (i, s, t, k) => { const z = L[i], a0 = s ? z.b : z.a, d = s ? 180 - z.b + z.a : z.b - z.a, q = one ? { via: [[v(i)[0], v(i)[1], -a0 - t / 2]] } : {}; void q; return [wedT('tw' + s + i, v(i), R * 0.42, a0 + t, d, k), armT('ta' + s + i, v(i), R * 0.94, a0 + t, INK, 8), armT('tb' + s + i, v(i), R * 0.94, a0 + d + t, INK, 8)]; };
    const lt = one ? [] : L.map((z, i) => txt('l' + i, X(i), 276, z.l, 36)), ok = z => z.b2 == null && !z.stop, B = [L[0].a, L[0].b, L[0].a + 180, L[0].b + 180, L[0].a + 360], nm = (i, t, k) => { const p = mid2(v(0), R * 0.7, (B[i] + B[i + 1]) / 2); return lab('n' + i, p[0], p[1], t, k || 'w', 32, { w: 1 }); }, pin = L.map((z, i) => ({ ...dot('v' + i, v(i)), w: 1 }));
    if (c.ask === 'find') { const nn = c.name || 'a', P = (t, x, k) => ({ el: [...base, ...tr(0, 0, t, 'o'), ...pin, nm(0, c.deg + '°', 'y'), nm(2, x, k)] }); return { kind: 'a half turn', eq: eqA(c.lb || `${nn} =`, c.v || c.deg + '°'), steps: [{ say: `Trace the ${y(c.deg + '°')} angle. Put a pin in the point where the lines cross.`, D: P(0, nn) }, { say: `Turn the tracing ${o('a half turn')}. It lands on ${nn}. Both lines match.`, D: P(180, nn, 'o') }, { say: fin(c, c.words ? K.mark(c.words) : `It is the same angle, so ${nn} = ${a(c.deg + '°')}.`, 'Vertical angles are equal.', 'A half turn: the <b>same size</b>.'), D: P(180, c.v ? nn : c.deg + '°', 'a') }] }; }
    if (c.ask === 'pairs') { const T = u => N.split('').map((t, i) => nm(i, t, u[i])); return { kind: 'a half turn', eq: eqA('Circle', `${N[0]} and ${N[2]}, ${N[1]} and ${N[3]}`), steps: [{ say: `Trace angle ${o(N[0])}. Put a pin in the point.`, D: { el: [...base, ...tr(0, 0, 0, 'o'), ...pin, ...T(['o'])] } }, { say: `Turn the tracing a half turn. It lands on ${o(N[2])}.`, D: { el: [...base, ...tr(0, 0, 180, 'o'), ...pin, ...T(['o', 0, 'o'])] } }, { say: `Now trace ${g(N[1])}. Turn it a half turn. It lands on ${g(N[3])}.`, D: { el: [...base, ...tr(0, 1, 180, 'g'), ...pin, ...T(['o', 'g', 'o', 'g'])] } }, { say: fin(c, `Circle ${a(`${N[0]} and ${N[2]}`)}, and ${a(`${N[1]} and ${N[3]}`)}.`, 'Each pair faces each other across the point.', 'A half turn: the angle <b>across the point</b>.'), D: { el: [...base, ...tr(0, 1, 180, 'g'), ...pin, ...T('aaaa')] } }] }; }
    const hit = L.filter(ok).map(z => z.l), tag = (i, z) => lab('m' + i, X(i), one ? 338 : 328, ok(z) ? 'it lands' : z.stop ? 'no line here' : 'no match', ok(z) ? 'g' : 'o', one ? 30 : 26), P = (t, x) => ({ el: [...base, ...L.flatMap((z, i) => tr(i, 0, t, 'o')), ...pin, ...lt, ...x] });
    return { kind: 'a half turn', eq: eqA(c.lb || (one ? 'Vertical angles?' : 'Circle'), c.v || (one ? 'No' : and(hit))), steps: [{ say: `Trace ${o('1 marked angle')}${one ? '' : ' in each picture'}. Put a pin in the point.`, D: P(0, []) }, { say: `Turn the tracing ${o('a half turn')}. Opposite angles match after a half turn.`, D: P(180, []) }, { say: one ? '1 line matches. The other line does not match.' : L.map(z => `${z.l}: ${ok(z) ? g('both lines match') : o(z.stop ? 'there is no line' : '1 line does not match')}.`).join(' '), D: P(180, L.map((z, i) => tag(i, z))) }, { say: fin(c, c.words ? K.mark(c.words) : `Circle ${a(and(hit))}.`, 'The 2 angles match only when both lines are straight and cross.', 'A half turn: it <b>matches</b> or it does not.'), D: P(180, [...L.map((z, i) => tag(i, z)), ...L.map((z, i) => !one && ok(z) ? ring('g' + i, X(i), 178, cw - 12, 340) : null).filter(Boolean)]) }] };
  };
  // 2 parallel lines (A) and 2 perpendicular lines (B): named, or drawn
  J.twolines = c => {
    const dr = c.draw, P = dr ? [[60, 90], [60, 230]] : [[50, 220], [120, 235]], t = dr ? 0 : 52, len = 210, v = [480, 165], tb = dr ? 0 : 28, dir = ray(1, t), nrm = ray(1, t - 90), [p0] = P, gapW = dr ? 110 : 70, q0 = [p0[0] + nrm[0] * gapW, p0[1] + nrm[1] * gapW], L1 = armT('a1', p0, len, t), L2 = armT('a2', q0, len, t), lt = [txt('la', 160, 310, dr ? '1' : 'A', 36, INK, { w: 1 }), txt('lb', 480, 310, dr ? '2' : 'B', 36, INK, { w: 1 })];
    const tick = [0.2, 0.8].map((k, i) => { const x = p0[0] + dir[0] * len * k, yy = p0[1] + dir[1] * len * k; return line('g' + i, `M${f1(x)} ${f1(yy)} L${f1(x + nrm[0] * gapW)} ${f1(yy + nrm[1] * gapW)}`, C.g[1], 6, { dash: 1 }); }), B1 = line('b1', `M${mid2(v, 110, tb + 180).map(f1).join(' ')} L${mid2(v, 110, tb).map(f1).join(' ')}`, INK, 8, { w: 1 }), B2 = line('b2', `M${mid2(v, 110, tb - 90).map(f1).join(' ')} L${mid2(v, 110, tb + 90).map(f1).join(' ')}`, INK, 8, { w: 1 }), cn = corner('sq', v, tb, C.o[1], 40), tg = k => [lab('ta', 160, 352, 'parallel', k[0], 26, { w: 1 }), ...(k[1] ? [lab('tb', 480, 352, 'perpendicular', k[1], 26, { w: 1 })] : [])], all = [L1, L2, B1, B2], H = z => ({ el: z, H: 380 });
    const st = dr ? [{ say: `Draw 1 line along the grid. Count the same number of squares down at ${g('each end')}.`, D: H([L1, ...tick, lt[0]]) }, { say: `Draw the second line. The lines stay ${g('the same distance apart')}. They never meet: parallel.`, D: H([L1, L2, ...tick, lt[0], ...tg(['g'])]) }, { say: `Now draw 1 line across and 1 line up. They meet at ${o('a square corner')}: perpendicular.`, D: H([L1, L2, ...tick, B1, B2, cn, ...lt, ...tg('go')]) }]
      : [{ say: `Look at the 2 lines in ${y('A')} and the 2 lines in ${y('B')}. Do they meet?`, D: H([...all, ...lt]) }, { say: `A: measure the space at 2 places. It is ${g('the same')}. The lines never meet.`, D: H([...all, ...tick, ...lt]) }, { say: `B: the lines meet. ${o('A square corner')} fits where they meet.`, D: H([...all, ...tick, cn, ...lt]) }];
    return { kind: 'parallel and perpendicular', eq: eqA(dr ? 'Lines:' : 'A, B:', 'parallel, perpendicular'), steps: [...st, { say: fin(c, dr ? `Pair 1 is ${a('parallel')}. Pair 2 is ${a('perpendicular')}.` : `A is ${a('parallel')}. B is ${a('perpendicular')}.`, 'Parallel lines never meet. Perpendicular lines meet at a right angle.', '<b>Parallel</b>: never meet. <b>Perpendicular</b>: square corner.'), D: H([...all, ...tick, cn, ...lt, ...tg('aa')]) }] };
  };
  // which way does the arrow point
  J.point = c => {
    const D4 = ['up', 'right', 'down', 'left'], k = D4.indexOf(c.to), v = [320, 180], P = i => [[320, 34], [520, 180], [320, 326], [120, 180]][i], ar = s => ({ i: 'ar', t: 'p', x: v[0], y: v[1], r: k * 90, p: [[0, -104], [52, -36], [24, -36], [24, 100], [-24, 100], [-24, -36], [-52, -36]], c: 'R', ...(s ? { w: 1 } : {}) }), wd = f => D4.map((t, i) => lab('w' + i, P(i)[0], P(i)[1], t, f && i === k ? f : 'w', 32, { w: 1 })), tp = up(104, k * 90), tip = { i: 'tp', t: 'c', x: v[0] + tp[0], y: v[1] + tp[1], R: 13, c: 'y' };
    return { kind: 'which way', eq: eqA('The arrow points', c.to), steps: [{ say: 'Look at the arrow. Where is the tip?', D: { el: [ar()] } }, { say: `The ${y('tip')} is here. The tip shows the way.`, D: { el: [ar(), tip] } }, { say: `Say the 4 ways: ${and(D4)}.`, D: { el: [...wd(), ar(), tip] } }, { say: fin(c, `The tip is next to this word. The arrow points ${a(c.to)}.`, 'We read the tip, not the end.', `The arrow points <b>${c.to}</b>.`), D: { el: [...wd('a'), ar(), tip] } }] };
  };
  // draw a shape with exactly 2 right angles: a house shape
  J.house = c => {
    const P = [[200, 310], [440, 310], [440, 160], [320, 40], [200, 160]], ln = (i, p, q, s) => line('e' + i, `M${p.join(' ')} L${q.join(' ')}`, s || INK, 8), sq = (i, x, d) => line('c' + i, `M${x + d * 46} 310 v-46 h${-d * 46}`, C.g[1], 7), nm = (i, x) => lab('n' + i, x, 262, i, 'g', 28), g2 = [sq(1, 200, 1), sq(2, 440, -1), nm(1, 276), nm(2, 364)], bot = ln(0, P[0], P[1]), up2 = [ln(1, P[0], P[4]), ln(2, P[1], P[2])], top = [ln(3, P[4], P[3]), ln(4, P[2], P[3])];
    return { kind: 'draw 2 right angles', eq: eqA('Right angles:', '2'), steps: [{ say: `Draw a flat line. It is the bottom of the shape.`, D: { el: [bot] } }, { say: `Draw a line straight up from each end. Now there are ${g('2 square corners')}.`, D: { el: [bot, ...up2, ...g2] } }, { say: `Join the top with ${o('2 slanted lines')}.`, D: { el: [bot, ...up2, ...g2, ...top.map(e => ({ ...e, s: C.o[1] }))] } }, { say: 'Check the 3 top corners with a square corner. It does not fit.', D: { el: [bot, ...up2, ...g2, ...top, ...[[176, 146], [464, 146], [382, 34]].map((p, i) => lab('x' + i, p[0], p[1], 'no', 'o', 24))] } }, { say: fin(c, `The shape has exactly ${a('2 right angles')}. It looks like a house.`, 'A right angle fits a square corner.', '<b>2</b> square corners: <b>2</b> right angles.'), D: { el: [bot, ...up2, ...top, ...g2.map(e => e.t === 'b' ? { ...e, c: 'a' } : { ...e, s: BLUE })] } }] };
  };
  ['order', 'onto'].forEach(k => { const f = J[k]; J[k] = c => { const p = f(c); p && p.steps.forEach(s => { s.D.H = c.items.length === 4 ? 404 : 360; }); return p; }; });
  J.time = c => {
    const h = c.h, q = c.q, nx = h % 12 + 1, NM = q === 1 ? `quarter past ${h}` : q === 2 ? `half past ${h}` : `quarter to ${nx}`, X = 320, Y = 180, ask = c.ask || 'read', to = q * 3;
    const face = { i: 'f', t: 'c', x: X, y: Y, R: 172, c: 'w' }, nums = upto(12).map(n => { const p = up(148, n * 30); return txt('n' + n, X + p[0], Y + p[1], hour(n), isNaN(hour(n)) ? 23 : 28); }), arc = k => ({ i: 'k' + k, t: 'a', x: X, y: Y, R: 122, a0: (k - 1) * 90, a1: k * 90, c: 'o' }), num = k => { const p = up(82, k * 90 - 45); return lab('u' + k, X + p[0], Y + p[1], k, 'o', 24); };
    const hh = d => ({ i: 'hh', t: 'h', hand: 1, x: X, y: Y, r: d, len: 74, w1: 15, s: BLUE, c: 'k' }), mh = d => ({ i: 'mh', t: 'h', hand: 1, x: X, y: Y, r: d, len: 116, w1: 8, s: '#c02626', c: 'r' }), pin = { i: 'pin', t: 'c', x: X, y: Y, R: 9, c: 'n' }, H0 = h * 30, H1 = (h + q / 4) * 30, Q = upto(q), sec = Q.map(arc), sn = Q.map(num);
    const nr = n => { const p = up(148, n * 30); return ring('rg' + n, X + p[0], Y + p[1], 52, 44); }, hs = q === 1 ? `just past ${o(h)}` : q === 2 ? `halfway between ${o(h)} and ${o(nx)}` : `nearly at ${o(nx)}`, part = q === 1 ? '1 quarter turn' : q === 2 ? '2 quarters: a half turn' : '3 quarters';
    const last = { say: fin(c, `It is ${a(NM)}.`, q === 1 ? 'A quarter turn after the hour is quarter past.' : q === 2 ? 'Halfway round after the hour is half past.' : `1 more quarter turn and it is ${nx} o'clock.`, `The time is <b>${NM}</b>.`), D: { el: [face, ...sec, ...nums, ...sn, hh(H1), mh(q * 90), pin, lab('ans', 556, 338, NM, 'a', 24)] } };
    if (ask === 'read') return { kind: 'read the turn', eq: eqA('The time:', NM), steps: [{ say: `Look at the long hand. It is the minute hand. It points to ${y(to)}.`, D: { el: [face, ...nums, hh(H1), mh(q * 90), pin] } }, { say: `Start at 12. How far did it turn? ${o(part[0].toUpperCase() + part.slice(1))}.`, D: { el: [face, ...sec, ...nums, ...sn, hh(H1), mh(q * 90), pin] } }, { say: `Look at the short hand. It is ${hs}.`, D: { el: [face, ...sec, ...nums, ...sn, hh(H1), mh(q * 90), pin, ...(q === 1 ? [nr(h)] : q === 2 ? [nr(h), nr(nx)] : [nr(nx)])] } }, last] };
    if (ask === 'false') return { kind: 'check the hands', eq: eqA('True or False?', 'False'), steps: [{ say: `Look at the clock. The short hand points right at ${y(h)}.`, D: { el: [face, ...nums, hh(H0), mh(q * 90), pin] } }, { say: `The long hand turned ${o('2 quarters')} from 12: a half turn. That part is right.`, D: { el: [face, ...sec, ...nums, ...sn, hh(H0), mh(q * 90), pin] } }, { say: `The short hand must move too. It goes ${g('halfway to ' + nx)}.`, D: { el: [face, ...sec, ...nums, ...sn, hh(H1), mh(q * 90), pin] } }, { say: fin(c, `${a('False')}. At ${NM} the short hand is halfway between ${h} and ${nx}.`, 'Both hands turn at the same time.', `Halfway between <b>${h}</b> and <b>${nx}</b>.`), D: { el: [face, ...sec, ...nums, ...sn, hh(H1), mh(q * 90), pin, nr(h), nr(nx)] } }] };
    return { kind: 'turn the hands', eq: eqA(NM + ':', `${q === 1 ? 3 : q === 2 ? 6 : 9} and ${q === 1 ? `just past ${h}` : q === 2 ? `between ${h} and ${nx}` : `nearly ${nx}`}`), steps: [{ say: `Start at ${y(h + " o'clock")}. The long hand points to 12.${q === 3 ? ` ${cap(NM)} is before ${nx} o'clock.` : ''}`, D: { el: [face, ...nums, hh(H0), mh(0), pin] } }, { say: `Turn the long hand ${o(q === 1 ? '1 quarter' : q + ' quarters')}. Count: ${Q.join(', ')}. It points to ${y(to)}.`, D: { el: [face, ...sec, ...nums, ...sn, { ...hh(H1), w: 1 }, { ...mh(q * 90), w: 1, ms: 900 * q }, pin] } }, { say: `The short hand moved too. It is ${hs}.`, D: { el: [face, ...sec, ...nums, ...sn, hh(H1), mh(q * 90), pin, ...(q === 2 ? [nr(h), nr(nx)] : [nr(q === 1 ? h : nx)])] } },
      { ...last, say: fin(c, `This is ${a(NM)}: long hand on ${a(to)}, short hand ${q === 1 ? `just past ${h}` : q === 2 ? `between ${h} and ${nx}` : `nearly at ${nx}`}.`, q === 3 ? `1 more quarter turn and it is ${nx} o'clock.` : `The long hand turned ${q === 1 ? 'a quarter' : 'half'} of the way around.`, `The time is <b>${NM}</b>.`) }] };
  };
  const DIR = ['up', 'right', 'down', 'left'], VEC = [[0, 1], [1, 0], [0, -1], [-1, 0]];
  J.walk = c => {
    const n = c.cols, m = c.rows, s = Math.min(610 / n, 344 / m), x0 = 320 - n * s / 2, y0 = 180 - m * s / 2, cx = x => x0 + (x + 0.5) * s, cy = v => y0 + (m - v - 0.5) * s, gr = [];
    gr.push({ i: 'bd', t: 'p', x: 320, y: 180, c: 'w', sw: 5, p: [[-n * s / 2, -m * s / 2], [n * s / 2, -m * s / 2], [n * s / 2, m * s / 2], [-n * s / 2, m * s / 2]] }); let d = ''; for (let i = 1; i < n; i++) d += `M${f1(x0 + i * s)} ${f1(y0)}v${f1(m * s)}`; for (let j = 1; j < m; j++) d += `M${f1(x0)} ${f1(y0 + j * s)}h${f1(n * s)}`; if (d) gr.push(line('gl', d, '#9aa3ad', 3));
    if (c.goal) gr.push(pic('goal', c.goal[2], cx(c.goal[0]), cy(c.goal[1]), s * 0.72));
    let [px, py] = c.at, hd = DIR.indexOf(c.face || (c.point && c.goal[1] > c.at[1] ? 'right' : 'up')), rr = hd * 90; const st = [px, py], M = c.moves || [], cnt = [], S = [], tk = (via) => [{ i: 'tc', t: 'c', x: cx(px), y: cy(py) + s * 0.08, R: s * 0.35, c: 'y', ...(via ? { via: via.map(v => [v[0], v[1], 0]) } : {}) }, { ...sh('ta', 'arrow', cx(px), cy(py) + s * 0.08, s * 0.52 / 115, { c: 'R', r: rr, sw: 3 }), sh: undefined, tn: 90, w: 1, ...(via ? { via: via.map(v => [v[0], v[1], rr]) } : {}) }];
    const el = t => { const on = c.goal && px === c.goal[0] && py === c.goal[1]; return { el: [...gr.filter(e => !on || e.i !== 'goal'), ...t, ...(on ? [pic('goal', c.goal[2], cx(px) + s * 0.29, cy(py) - s * 0.28, s * 0.4)] : []), ...cnt.slice()] }; }, thing = c.thing || 'counter', names = [], tr = [];
    if (c.point) { const v = [c.goal[0] - px, c.goal[1] - py], k = VEC.findIndex(z => z[0] === Math.sign(v[0]) && z[1] === Math.sign(v[1])); S.push({ say: `Find the ${thing}. Find the ${c.goal[2]}.`, D: el(tk()) }); let t = (k - hd) * 90; if (t > 180) t -= 360; if (t < -180) t += 360; rr += t; hd = k; S.push({ say: `Turn the arrow to point at the ${c.goal[2]}. It points ${o(DIR[k])}.`, D: el(tk()) }); }
    else S.push({ say: `The ${thing} faces ${y(DIR[hd])}. Forward is the way it faces.`, D: el(tk()) });
    M.forEach((z, mi) => { const k = z[0], q = +z.slice(1) || 1;
      if (k === 'L' || k === 'R') { const cw = k === 'R'; rr += (cw ? 90 : -90) * q; hd = (hd + (cw ? q : 4 - q)) % 4; const w = cw ? 'right' : 'left'; names.push(`turn ${w}`); tr.push(w); S.push({ say: `Turn ${o(w)}: a quarter turn ${cw ? 'clockwise' : 'counterclockwise'}. Now it faces ${DIR[hd]}.`, D: el(tk()) }); return; }
      const b = k === 'B' ? (hd + 2) % 4 : hd, via = [], seq = upto(q); seq.forEach(i => { px += VEC[b][0]; py += VEC[b][1]; if (i < q) via.push([cx(px), cy(py) + s * 0.08]); cnt.push(txt(`c${mi}_${i}`, cx(px) - s * 0.31, cy(py) - s * 0.28, i, Math.max(20, s * 0.26), C.o[1])); });
      names.push(`${pl(q, 'square')} ${c.point ? DIR[b] : k === 'B' ? 'backward' : 'forward'}`);
      S.push({ say: `Move ${o(pl(q, 'square'))} ${c.point ? DIR[b] : k === 'B' ? `backward. That is ${DIR[b]}, the other way from the arrow` : `forward. It goes ${DIR[b]}`}. Count: ${seq.join(', ')}.`, D: el(tk(via)) }); });
    const dx = px - st[0], dy = py - st[1], rel = [dx ? `${pl(Math.abs(dx), 'square')} to the ${dx > 0 ? 'right' : 'left'}` : '', dy ? `${pl(Math.abs(dy), 'square')} ${dy > 0 ? 'up' : 'down'}` : ''].filter(Boolean).join(' and '), last = S[S.length - 1].D.el, rg = ring('end', cx(px), cy(py), s * 0.98, s * 0.98);
    let say, v, lb = 'It moves'; const way = DIR[M.length === 1 && M[0][0] === 'B' ? (hd + 2) % 4 : hd];
    if (c.ask === 'turn') { v = `turn ${tr[0]}`; lb = 'The same turn:'; say = `A quarter turn ${tr[0] === 'right' ? 'clockwise' : 'counterclockwise'} is a ${a(tr[0] + ' turn')}.`; }
    else if (c.ask === 'route') { v = M.map(z => z[0] === 'L' ? 'left' : z[0] === 'R' ? 'right' : z.slice(1)).join(', '); lb = 'The way:'; say = `The way: ${names.map(z => a(z)).join(', ')}.`; }
    else if (c.ask === 'dir') { v = c.v || way; lb = c.lb || 'It goes'; say = `It goes ${a(way)}.`; }
    else if (c.ask === 'dot') { v = rel; lb = 'The dot:'; say = `It stops here. The dot is ${a(rel)} of the start.`.replace(/(up|down)(<\/span>) of the start/, '$1$2 from the start'); }
    else { v = names.join(', '); say = `It moves ${a(names.join(', '))}.`; }
    S.push({ say: fin(c, say, c.ask === 'turn' ? (tr[0] === 'right' ? 'Clockwise is the way clock hands go.' : 'Counterclockwise is the other way from clock hands.') : c.point ? 'We count each square it moves into.' : M.some(z => z[0] === 'B') ? 'Backward is the opposite of the way it faces.' : 'Forward is always the way it faces.', c.ask === 'turn' ? `${tr[0] === 'right' ? 'Clockwise' : 'Counterclockwise'}: turn <b>${tr[0]}</b>.` : c.ask === 'route' ? 'First move. Then turn. Then move.' : `${c.point || M.length > 1 ? 'Count' : `Faces ${DIR[hd]}. Count`} the squares: <b>${(M[M.length - 1] || 'F1').slice(1)}</b>.`), D: { el: last.map(e => ({ ...e, via: undefined })).concat(rg) } });
    return { kind: c.ask === 'turn' ? 'turn, then move' : 'face and move', eq: eqA(lb, v), steps: S };
  };
  /* a shape turns to fit its space. pic: what is round the space */
  const PICS = {
    'big triangle': { h: [[200, 208, 'triangle', 180, 1.5]], bg: k => [0, 120, 240].map((d, i) => { const p = up(86.6, d); return sh('b' + i, 'triangle', 200 + p[0], 208 + p[1], 1.5, { c: 'G' }); }), dy: 24 },
    kite: { h: [[200, 118, 'square', 45, 1.35]], bg: () => [line('b0', 'M200 212 V340', INK, 8), sh('b1', 'triangle', 176, 292, 0.36, { c: 'R', r: 90 }), sh('b2', 'triangle', 224, 292, 0.36, { c: 'R', r: 270 })] },
    house: { h: [[200, 92, 'roof', 0, 1.6]], bg: () => [{ ...sh('b0', 'square', 200, 238, 1.92, { c: 'O' }), sh: undefined }, { i: 'b1', t: 'c', x: 200, y: 214, R: 26, c: 'L' }] },
    'two part house': { h: [[200, 252, 'square', 0, 1.5], [200, 122, 'roof', 0, 1.8]], bg: () => [] },
    sail: { h: [[256, 146, 'sail', 0, 2]], bg: () => [line('b0', 'M184 30 V258', '#7a4a22', 14), sh('b1', 'trapezoid', 210, 296, 1.6, { c: 'R', r: 180 })] },
    hull: { h: [[210, 300, 'trapezoid', 180, 1.6]], bg: () => [line('b0', 'M184 30 V246', '#7a4a22', 14), sh('b1', 'sail', 256, 146, 1.9, { c: 'Y' })] },
    rocket: { h: [[200, 84, 'triangle', 0, 1.2]], bg: () => [{ i: 'b0', t: 'p', x: 200, y: 220, c: 'S', p: [[-60, -101], [60, -101], [60, 110], [-60, 110]] }, { i: 'b1', t: 'c', x: 200, y: 180, R: 26, c: 'L' }, { i: 'b2', t: 'p', x: 200, y: 220, c: 'R', p: [[-60, 40], [-104, 110], [-60, 110]] }, { i: 'b3', t: 'p', x: 200, y: 220, c: 'R', p: [[60, 40], [104, 110], [60, 110]] }] },
    'half square': { h: [[236, 216, 'corner triangle', 180, 2.2]], bg: () => [sh('b0', 'corner triangle', 163, 143, 2.2, { c: 'G' })] },
    'half rectangle': { h: [[210, 180, 'long triangle', 180, 2]], bg: () => [sh('b0', 'long triangle', 210, 180, 2, { c: 'V' })] },
    slot: { h: [[200, 188, 'triangle', 0, 1.05]], bg: () => [{ i: 'b0', t: 'p', x: 200, y: 180, c: 'R', p: [[-190, -95], [190, -95], [190, 95], [-190, 95]] }, { i: 'b1', t: 'c', x: 76, y: 180, R: 46, c: '#1d2733' }, sh('b2', 'square', 324, 180, 0.9, { c: '#1d2733' })] },
    door: { h: [[262, 266, 'strip', 0, 1.4]], bg: () => [sh('b1', 'roof', 200, 70, 1.8, { c: 'R' }), { i: 'b0', t: 'p', x: 200, y: 235, c: 'T', p: [[-110, -108], [110, -108], [110, 110], [-110, 110]] }, { i: 'b2', t: 'c', x: 146, y: 185, R: 24, c: 'L' }] },
  };
  J.fit = c => {
    const Z = PICS[c.pic]; if (!Z) return null; const bg = Z.bg(), L = c.pieces, holes = Z.h.map((h, i) => sh('h' + i, h[2], h[0], h[1], h[4], { c: '#ffffff', s: GR, dash: 1, r: h[3], sh: undefined })), S = [], T = L.map((p, i) => ((Z.h[i][3] - (p.r || 0)) % 360 + 360) % 360), n = L.length;
    const pc = L.map((p, i) => sh('p' + i, Z.h[i][2], n > 1 ? 480 : 490, n > 1 ? [90, 270][i] : 180, Z.h[i][4], { c: p.c || 'G', r: p.r || 0, dr: 1, tn: c.step || 90 })), put = (i, r, x, y2) => { pc[i] = { ...pc[i], x: x == null ? Z.h[i][0] : x, y: y2 == null ? Z.h[i][1] : y2, r }; }, snap = () => ({ el: [...bg, ...holes, ...pc.map(e => ({ ...e }))] }), nm = i => K.call(Z.h[i][2]), nn = i => K.SIDES(Z.h[i][2]);
    S.push({ say: n > 1 ? `Look at the spaces. One needs a ${y(nm(0))}. One needs a ${y(nm(1))}.` : `Look at the space. It has ${nn(0)} sides. The ${y(nm(0))} has ${nn(0)} sides too.`, D: snap() });
    L.forEach((p, i) => { const t = T[i], big = nn(i) === 4 ? 'sides' : 'points';
      if (!t) { put(i, p.r || 0); S.push({ say: `Slide the ${nm(i)} into its space. It fits. ${o('No turn')} is needed.`, D: snap() }); return; }
      put(i, p.r || 0); S.push({ say: `Slide the ${nm(i)} on top. It does not fit yet: the ${big} do not match.`, D: snap() });
      if (t === 180 && n === 1) { put(i, (p.r || 0) + 90); S.push({ say: `Turn it ${o('1 quarter turn')}. It still does not fit.`, D: snap() }); put(i, (p.r || 0) + 180); S.push({ say: `Turn it ${o('1 more quarter')}. Now it fits.`, D: snap() }); }
      else { put(i, (p.r || 0) + t); S.push({ say: `Turn it ${o(t === 180 ? '2 quarters' : t === 90 ? '1 quarter turn' : 'a little, onto its corner')}. Now it fits.`, D: snap() }); } });
    const k = T.findIndex(t => t), t = T[k], w = t === 180 ? 'a half turn' : t === 90 ? 'a quarter turn' : 'a little turn', D = snap(); D.el = D.el.concat(L.map((p, i) => { const e = K.ext(pc[i]), q = Math.abs((pc[i].r || 0) % 180) === 90, s2 = pc[i].r % 90 ? 1.42 : 1; return ring('g' + i, Z.h[i][0], Z.h[i][1] + (nm(i) === 'triangle' && Z.h[i][2] === 'triangle' ? (Z.h[i][3] ? 14 : -14) * Z.h[i][4] : 0), (q ? e[1] : e[0]) * s2 + 22, (q ? e[0] : e[1]) * s2 + 22); }));
    S.push({ say: fin(c, `${n > 1 ? `We slid the ${nm(0)}. We turned the ${nm(1)}.` : `The ${a(nm(0))} fits after ${a(w)}.`} It is still a ${nm(k)}.`, 'A turn does not change the shape.', `Turn it to fit. It is still a <b>${nm(k)}</b>.`), D });
    return { kind: 'turn it to fit', eq: eqA(n > 1 ? 'We' : 'It fits after', n > 1 ? 'slide and turn' : w), steps: S };
  };
  J.spin = c => {
    { const S = window.AwsajSlide, h = !c.c && S && S.tone && S.tone(); if (h) c = { ...c, c: h }; }      // the slide's blue flags
    const n = c.shown, nx = c.next || 1, N = n + nx, w = 640 / N, z = Math.min(w - 14, 150), k = z * 0.6 / 115, q = c.q, d = (c.cw === false ? -90 : 90) * q, r0 = { up: 0, right: 90, down: 180, left: 270 }[c.start || 'up'], X = i => w * (i + 0.5), Y = 170, box = upto(N).map((_, i) => ({ i: 'b' + i, t: 'p', x: X(i), y: Y, c: i < n ? 'w' : 'n', dash: i >= n, s: i < n ? INK : GR, p: [[-z / 2, -z / 2], [z / 2, -z / 2], [z / 2, z / 2], [-z / 2, z / 2]] })), it = (i, from, o2) => sh('s' + i, c.sh || 'arrow', X(i), Y, k, { c: c.c || 'O', r: r0 + d * i, ...o2 }), all = upto(n).map((_, i) => it(i)), way = q === 2 ? '' : c.cw === false ? ' counterclockwise' : ' clockwise', nm = an(QN[q]) + way;
    const cp = (i, id) => sh(id, c.sh || 'arrow', X(i), Y, k, { c: 'L', o: 0.75, r: r0 + d * i }), S = [{ say: c.own ? `Draw a shape. This is one way: an arrow that points ${c.start || 'up'}.` : 'Look at the shapes in order. Each one is the same shape, turned.', D: { el: [...box, ...(c.own ? [it(0)] : all)] } }];
    if (c.own) { upto(N - 1).forEach(i => S.push({ say: `Turn it ${o(nm)}. Draw it again.`, D: { el: [...box, ...upto(i + 1).map((_, j) => it(j))] } })); for (let j = 1; j < S.length; j++) S[j].D.el.push({ ...cp(j, 'cp'), o: 0.01 }); }
    else { S.push({ say: 'Copy the first shape.', D: { el: [...box, ...all, cp(0, 'cp')] } }, { say: `Slide it on and turn it. The rule is ${o(an(QN[q]))}${way}.`, D: { el: [...box, ...all, cp(1, 'cp')] } });
      if (c.both) { const r2 = r0 - Math.sign(d) * 90 * (4 - q); S.push({ say: `Try the other way: ${g(`a ${QN[4 - q]}`)}${c.cw === false ? ' clockwise' : ' counterclockwise'}. It ends in the same place.`, D: { el: [...box, ...all, { ...cp(1, 'cq'), r: r2, via: [[X(0), Y, r0]] }] } }); S[S.length - 2].D.el.push({ ...cp(0, 'cq'), o: 0.75 }); S[S.length - 1].D.el.push(cp(1, 'cp')); S.push({ say: fin(c, `Both turns end the same way. ${a('Both')} are right.`, '1 quarter one way and 3 quarters the other way make 4.', 'Different turns. The <b>same</b> end.'), D: { el: [...box, ...all, ring('g', X(1), Y, z + 14, z + 14)] } }); return { kind: 'two turns, one end', eq: eqA('Who is right?', 'both'), steps: S }; }
      upto(nx).forEach(i => S.push({ say: `${i === 1 ? 'The next shape: turn the last one' : 'Turn it again'} ${o(nm)}.`, D: { el: [...box, ...all, ...upto(i - 1).map(j => it(n + j - 1)), { ...cp(n + i - 1, 'cp'), o: 1, c: c.c || 'O' }] } })); }
    S.push({ say: fin(c, c.own ? `This is a pattern of ${a('half turns')}: up, down, up, down.` : `The next shape${nx > 1 ? 's are' : ' is'} ${a('turned the same way again')}.`, 'We make the same turn each time.', `Each time: ${nm.replace(/^an? /, '')}.`), D: { el: [...box, ...all, ...upto(nx).map(j => it(n + j - 1)), ...(c.own ? [] : upto(nx).map(j => ring('g' + j, X(n + j - 1), Y, z + 12, z + 12)))] } });
    return { kind: 'turning pattern', eq: eqA('Each time:', nm), steps: S };
  };
  /* the arrow turns over the angle: in tens (measure) or past the halfway turns 45, 90, 135 (estimate) */
  J.sweep = c => {
    const G = c.deg, by = c.by || 10, cw = c.from === 'left', D = d => cw ? 180 - d : d, v = [320, 318], R = 270, S = [], A1 = arm('a1', v, R, D(0)), A2 = arm('a2', v, R, D(G)), dt = dot('v', v), ar = (d, via) => ({ i: 'ar', t: 'h', x: v[0], y: v[1], r: 90 - D(d), len: R * 0.7, c: 'k', ...(via && via.length ? { via: via.map(q => [v[0], v[1], 90 - D(q)]), ms: 380 } : {}) }), nm = nameOf(G), wd = d => ({ i: 'w', t: 'a', x: v[0], y: v[1], R: 105, a0: cw ? -90 : 90 - d, a1: cw ? -90 + d : 90, c: 'o' }), P = (d, r) => { const q = ray(r, D(d)); return [v[0] + q[0], v[1] + q[1]]; };
    const q90 = [arm('q', v, R * 0.92, 90, C.g[1], 6, { dash: 1 })], l90 = by === 45 ? [] : (() => { const p = P(90, R * 0.98); return [lab('q9', p[0] + (Math.abs(G - 90) < 14 ? (D(G) > 90 ? 46 : -46) : 0), Math.max(24, p[1]), '90°', 'g', 25)]; })(), mk = 'M', hgt = q => { q.D.H = 372; return q; }, ans = t => lab('ans', 320, 350, t, 'a', 28);
    if (by === 45) { const F = [45, 90, 135].map((d, i) => arm('f' + d, v, R * 0.92, D(d), C.g[1], 5, { dash: 1, w: i ? 1 : undefined })), L = [45, 90, 135].map(d => { const p = P(d, R * 1.02), near = Math.abs(d - G) < 13 ? (d < G ? -1 : 1) * 15 : 0, p2 = near ? P(d + near, R * 1.02) : p; return lab('n' + d, Math.max(40, Math.min(600, p2[0])), Math.max(22, p2[1]), d + '°', 'g', 25, { w: 1 }); }), M = [0, 45, 90, 135, 180], lo = M.filter(m => m <= G).pop(), hi = M.find(m => m >= G), md = (lo + hi) / 2, near = lo === hi ? '' : G < md - 5 ? `a little more than ${lo}°` : G > md + 5 ? `a little less than ${hi}°` : `between ${lo}° and ${hi}°`, pl2 = lo === hi ? `on ${G}°` : lo === 0 ? (G < 20 ? 'close to 0°, a very small turn' : near) : near;
      S.push({ say: 'Put the arrow on 1 arm. It has not turned yet.', D: { el: [A1, A2, dt, ar(0)] } }, { say: `A quarter turn is ${g('90°')}. Halfway to it is ${g('45°')}. Halfway on to a straight line is ${g('135°')}.`, D: { el: [...F, A1, A2, dt, ar(0), ...L] } }, { say: `Turn the arrow to the other arm. It stops ${o(pl2)}.`, D: { el: [wd(G), ...F, A1, A2, dt, ar(G, [45, 90, 135].filter(d => d < G - 3)), ...L] } }, { say: fin(c, K.mark(c.words || '') || (c.pick ? `The best estimate is ${a(G + '°')}. Circle it.` : `The angle is about ${a(G + '°')}.`), lo === hi ? 'We compare it with turns we know.' : `The turn is ${pl2}.`, `About <b>${G}</b> degrees.`), D: { el: [wd(G), ...F, A1, A2, dt, ar(G), ...L, ans(`about ${G}°`)] } }); return { kind: 'turn and compare', eq: eqA(c.lb || 'About', c.v || G + '°'), steps: S.map(hgt) }; }
    const T = [], n = Math.floor(G / 10), rest = G - n * 10, tick = k => { const p = P(k * 10, 150), q = P(k * 10, 172), r = k * 10 === G && k < 18 ? P(G + 5.5, 200) : P(k * 10, 196); return [line('t' + k, `${mk}${f1(p[0])} ${f1(p[1])} L${f1(q[0])} ${f1(q[1])}`, C.o[1], 6, { ms: 200 }), txt('n' + k, r[0], r[1] - (k === 0 || k === 18 ? 14 : 0), k * 10, 22, C.o[1], { w: 1 })]; }; for (let k = 0; k <= n; k++) T.push(...tick(k)); const cmp = G < 90 ? 'less' : 'more', tens = upto(n).map(k => k * 10), lst = tens.length > 5 ? `${tens.slice(0, 2).join(', ')} ... ${tens.slice(-2).join(', ')}` : tens.join(', ');
    S.push({ say: `Put the arrow on the ${cw ? 'left' : 'right'} arm. Start at ${y('0°')}.`, D: { el: [A1, A2, dt, ar(0)] } }, { say: `Show ${g('a quarter turn: 90°')}. This angle is ${o(cmp + ' than 90°')}. It is ${nm}.`, D: { el: [...q90, A1, A2, dt, ar(0), ...l90] } });
    if (c.draw) S[0].D.el = S[0].D.el.filter(e => e.i !== 'a2'), S[1] = { say: `Show ${g('a quarter turn: 90°')}. ${G}° is ${o(cmp + ' than 90°')}.`, D: { el: [...q90, A1, dt, ar(0), ...l90] } }; const A3 = c.draw ? [] : [A2], LB = Math.abs(G - 90) > 9 ? l90 : [];
    S.push({ say: `Turn the arrow in tens: ${o(lst)}.${rest ? '' : c.draw ? '' : ' It is on the other arm.'}`, D: { el: [wd(n * 10), ...q90, A1, ...A3, dt, ar(n * 10, tens.slice(0, -1)), ...T] } }); if (rest) S.push({ say: `Then ${o(`${rest} more`)}. ${n * 10} + ${rest} = ${G}.`, D: { el: [wd(G), ...q90, A1, ...A3, dt, ar(G), ...T] } }); void LB;
    if (c.claim) S.push({ say: `${c.claim}° is ${c.claim < 90 ? 'less' : 'more'} than 90°. This angle is ${nm}. So ${o(`${c.claim}° does not fit`)}.`, D: { el: [wd(G), ...q90, A1, A2, dt, ar(G), ...T] } });
    S.push({ say: fin(c, K.mark(c.words || '') || (c.draw ? `Draw the second arm on the arrow. The angle is ${a(G + '°')}.` : `The angle is ${a(G + '°')}.`), `The arrow turned ${G} degrees from the ${cw ? 'left' : 'right'} arm.`, c.claim ? `Start at <b>0</b> on the arm. Not the other side.` : `${cap(nm)}, so ${cmp} than 90. <b>${G}</b> fits.`), D: { el: [wd(G), ...q90, A1, A2, dt, ar(G), ...T, ans(G + '°')] } }); return { kind: 'turn in tens', eq: eqA(c.lb || 'The angle:', c.v || G + '°'), steps: S.map(hgt) };
  };
  /* a pie chart: each sector starts where the last one ends; all the turns make a full turn */
  J.pie = c => {
    const L = c.parts, v = [320, 186], R = 138, CL = ['o', 'g', 'y', 'p', 'r', 'b'], S = [], tot = L.reduce((p, q) => p + q[1], 0); if (tot !== 360) return null; let t = 0; const ci = { i: 'ci', t: 'c', x: v[0], y: v[1], R, c: 'w' }, dt = dot('v', v), l0 = line('l0', `M${v[0]} ${v[1]} V${v[1] - R}`, INK, 6), ar = (d, w) => ({ i: 'ar', t: 'h', x: v[0], y: v[1], r: d, len: R - 10, c: 'k', w: w ? 1 : undefined }), done = [];
    S.push({ say: `Draw a circle and 1 line up. Put the arrow on the line. Start at ${y('0°')}.`, D: { el: [ci, l0, dt, ar(0)] } });
    L.forEach(([n, d], i) => { const m = t + d / 2, p = up(R + 22, m), hw = (n.length + 5) * 24 * 0.29 + 8, side = Math.sin(rad(m)); done.push({ i: 's' + i, t: 'a', x: v[0], y: v[1], R, a0: t, a1: t + d, c: CL[i % 6] }); done.push(txt('t' + i, v[0] + p[0] + side * hw, v[1] + p[1], `${n} ${d}°`, 24, INK)); t += d; const last = i === L.length - 1; if (last) S.push({ say: `The part that is left is ${o(n)}: ${d}°. The arrow is back at the start.`, D: { el: [ci, ...done, l0, dt, ar(360)] } }); else S.push({ say: `${i ? 'Start at the new line. Turn' : 'Turn'} ${o(`${d}°`)}. Draw a line. This is ${n}.`, D: { el: [ci, ...done, l0, dt, ar(t)] } }); });
    S.push({ say: fin(c, `${L.map(q => q[1]).join(' + ')} = ${a('360')}. The circle is full.`, 'A full turn is 360 degrees.', `Each part starts at <b>the last line</b>.`), D: { el: [ci, ...done, l0, dt] } }); return { kind: 'one full turn', eq: eqA(L.map(q => q[1]).join(' + ') + ' =', '360°'), steps: S };
  };
  /* the board turns half way round: now we see what the person on the other side sees */
  J.board = c => {
    const { a: t, b } = c, who = c.who || ['the front', 'the back'], hid = c.hidden, X = 170, Y = 142, r = 128, d = 74, F = (k, n, z) => pic(k, n, X, Y, z), me = [pic('me', 'child', X, 318, 74)], bd = { i: 'bd', t: 'c', x: X, y: Y, R: r, c: '#e3f1da', s: INK }, near = hid ? -1 : 1, T = (s, via) => ({ ...F('t', t, 76), x: X, y: Y + s * near * d, ...(via ? { via: [[X + near * d, Y, 0]], ms: 900 } : {}) }), B = F('b', b, 84), sq = K.sq('fr', 478, 166, 276, '#f4f8fc'), see = s => { const n = s * near > 0; return hid ? (n ? [pic('v1', b, 478, 142, 176), pic('v2', t, 478, 204, 116)] : [pic('u1', b, 478, 158, 190)]) : n ? K.seen('v', 478, t, b) : K.seen('u', 478, b, t); }, nmv = k => txt('nm', 478, 334, c.who ? `${who[k]} sees` : `from ${who[k]}`, 28), w = s => s * near > 0 ? 'in front of' : 'behind', th = `the ${t}`, bb = `the ${b}`;
    const CW = c.who ? `${who[1]} sits on the other side. Turn the board ${o('half a turn')} to see it that way.` : `Turn the board ${o('half a turn')}. Now the back is on my side.`;
    return { kind: 'turn the board', eq: hid ? eqA('We see it from', 'the back') : eqA(`The ${t}:`, `${w(1)}; ${w(-1)}`), steps: [{ say: `Look from above. I sit ${c.who ? `on ${y(who[0] + "'s side")}` : `at ${y('the front')}`}. Find ${th} and ${bb}.`, D: { el: [bd, B, T(1), ...me] } }, { say: hid ? `From here ${bb} is in the way. ${o(`I can't see ${th}`)}.` : `${cap(th)} is near me. ${who[0]} sees it ${o(w(1))} ${bb}.`, D: { el: [bd, B, T(1), ...me, sq, ...see(1), nmv(0)] } }, { say: CW, D: { el: [bd, B, T(-1, 1), ...me] } }, { say: hid ? `Now ${th} is on my side. ${g(`I can see ${th}`)}.` : `Now ${th} is far. ${who[1]} sees it ${g(w(-1))} ${bb}.`, D: { el: [bd, B, T(-1), ...me, sq, ...see(-1), nmv(1)] } }, { say: fin(c, K.mark(c.words || '') || (hid ? `From the front I ${a(`can't see ${th}`)}. From the back I ${a(`can see ${th}`)}.` : `${who[0]}: ${th} is ${a(w(1))} ${bb}. ${who[1]}: ${th} is ${a(w(-1))} ${bb}. Both are right.`), hid ? 'From the front, one thing hides the other.' : 'The things stay. The side we look from changes.', hid ? 'Turn it. Now we <b>see</b> it.' : `Other side: <b>${w(-1)}</b>.`), D: { el: [bd, B, T(-1), ...me, sq, ...see(-1), nmv(1), ring('g', 478, 166, 288, 288)] } }] };
  };
  // an o'clock time: the long hand goes 1 full turn, the short hand moves on 1 number
  J.hour = c => {
    const h = c.h, p = (h + 10) % 12 + 1, X = 320, Y = 180, nums = upto(12).map(n => { const q = up(148, n * 30); return txt('n' + n, X + q[0], Y + q[1], hour(n), isNaN(hour(n)) ? 23 : 28); }), face = { i: 'f', t: 'c', x: X, y: Y, R: 172, c: 'w' }, hh = d => ({ i: 'hh', t: 'h', hand: 1, x: X, y: Y, r: d, len: 78, w1: 15, s: BLUE, c: 'k', w: 1 }), mh = (d, via) => ({ i: 'mh', t: 'h', hand: 1, x: X, y: Y, r: d, len: 116, w1: 8, s: '#c02626', c: 'r', ...(via ? { via: [90, 180, 270].map(q => [X, Y, q]), ms: 520 } : {}) }), pin = { i: 'pin', t: 'c', x: X, y: Y, R: 9, c: 'n' }, rg = (i, n, s) => { const q = up(148, n * 30); return ring(i, X + q[0], Y + q[1], 54, 46, { s }); };
    return { kind: 'one full turn', eq: eqA('The time:', `${h} o'clock`), steps: [{ say: `Look at the long hand. It is on ${o('12')}, so it is an o'clock time.`, D: { el: [face, ...nums, hh(h * 30), mh(0), pin, rg('r1', 12, C.o[1])] } }, { say: `Before this it was ${p} o'clock. The short hand was on ${p}.`, D: { el: [face, ...nums, hh(h * 30 - 30), mh(0), pin] } }, { say: `The long hand goes ${o('1 full turn')}. The short hand moves on ${g('1 number')}.`, D: { el: [face, ...nums, hh(h * 30), mh(360, 1), pin] } }, { say: fin(c, `The short hand is on ${h}. It is ${a(`${h} o'clock`)}.`, 'The long hand is on 12, and the short hand tells the hour.', `Short hand on <b>${h}</b>: <b>${h} o'clock</b>.`), D: { el: [face, ...nums, hh(h * 30), mh(360), pin, rg('g', h, BLUE)] } }] };
  };
})();
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const RT = 205;
  // the drawing just big enough for the ring, its dots and the things around it (no wide empty margin)
  function geo(s) {
    let px = RT + 40, py = RT + 40; const I = (window.AwsajTools2 || {}).ICON || {};
    (s.around || []).forEach((w, i) => { if (!w) return; const pic = !!I[String(w).toLowerCase()], hw = pic ? 40 : Math.max(100, w.length * 21 + 30) / 2, hh = pic ? 40 : 29;
      if (i % 2) px = Math.max(px, RT + 66 + hw + 4); else py = Math.max(py, RT + 66 + hh + 4); });
    return { W: 2 * px, H: 2 * py, CX: px, CY: py };
  }
  const DIRS = ['up', 'right', 'down', 'left'];
  const T2 = () => W4.T2();
  const pt = (G, deg, r) => [G.CX + r * Math.sin(deg * Math.PI / 180), G.CY - r * Math.cos(deg * Math.PI / 180)];
  const head = s => ((Math.round(s.ang / 90) % 4) + 4) % 4;
  const word = (s, h) => { const a = s.around[h]; return a ? 'the ' + a : DIRS[h]; };
  const way = (s, cw) => cw ? 'clockwise' : (s.anti ? 'anticlockwise' : 'counterclockwise');
  const tName = q => (T2().turnName ? T2().turnName(q) : q + ' quarter turns');
  const turnTxt = s => s.last ? (s.last.q ? tName(s.last.q) + ' ' + way(s, s.last.cw) : 'no turn') : 'no turn yet';
  // the problem's turn is done (the picture faces where the turn ends)
  const endAng = s => s.start * 90 + (s.cw ? 1 : -1) * s.q * 90;
  /* DM-BEGIN */
  /* ---------------- Show me (Tim, 22 Dec: every Best tool works through its own problems, step by step, animated)
     One big dial: the gray arrow is the start, the blue arrow turns, each quarter it passes is colored and counted (1, 2, 3, 4).
     The four sides are N E S W, north ... west, a clock's numbers, or up right down left: the problem's own words.
       where  start and turn given: which way it faces      name  start and end given: the size (and the way) of the turn
       deg    quarter turns x 90 degrees                    same  two turns from one start that end in the same place
       seq    one turn, then another                        fact  2 quarter turns make a half turn ...
     Shared with the Angle maker (window.AwsajTurnsDM). null when the words ask something a dial does not show. */
  const SM = window.AwsajSM, PC = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], b: ['#dbe8fb', '#1857b8'], y: ['#fde68a', '#d4a514'] };
  const QN = ['', 'quarter turn', 'half turn', 'three-quarter turn', 'full turn'], QW = { quarter: 1, half: 2, 'three-quarter': 3, full: 4 };
  const SETS = [['N', 'E', 'S', 'W'], ['north', 'east', 'south', 'west'], ['12', '3', '6', '9'], ['up', 'right', 'down', 'left']];
  const m4 = n => ((n % 4) + 4) % 4, an = w => 'a ' + w;
  // the problem's words with no lesson title in front
  function noTitle(I, P) { const l = SM.clean((P || {}).title || (window.LESSON || {}).title || ''); return l && I.text.startsWith(l) ? SM.clean(I.text.slice(l.length)).replace(/^[★☆\s]+/, '') : I.text; }
  function planDM(s, I, P) {
    if (!I) return null;
    const { y, o, g, a } = SM, T = noTitle(I, P), Q = SM.lower(T), ANS = I.exact ? SM.lower(I.answer) : '', H = SM.lower(I.how.join(' ')), src = (ANS || H) + ' ', EQ = TK.EQ;
    const clock = /minute hand/.test(Q), set = clock ? 2 : /\b(north|east|south|west)\b/.test(Q) ? 1 : /\bN ?E ?S ?W|faces? [NESW]\b|from N to/.test(T) ? 0 : 3, W = SETS[set];
    if (s && s.around.some(x => /^\d+$/.test(x)) && !clock) return null;                          // clock reading: the Clock tool's job
    if (/route|squares?\b(?! corner)|half past|quarter (past|to) |how many squares|estimate|acute|obtuse|hands\.|protractor|perpendicular|triangle must|slot|fits the space|house/.test(Q)) return null;
    const noun = (Q.match(/\b(arrow|pencil|lollipop|car|flag|triangle|token|shape|minute hand|counter|bus)\b/) || [])[1] || 'arrow', who = (T.match(/(?:^|\. |\d\. )([A-Z][a-z]+) (?:faces|makes|turns)\b/) || [])[1], me = /\bi face/.test(Q);
    const nm = me ? 'I' : who && !/^(The|It|After|Each)$/.test(who) ? who : 'The ' + noun, is = me ? 'face' : clock ? 'points to' : who ? 'faces' : 'points', it = me ? 'I' : nm.startsWith('The ') ? 'It' : who;
    const endAt = d => (set > 2 ? `It points ${W[m4(d)]}` : `It ends at ${W[m4(d)]}`);
    const show = (d, set2) => W[m4(d)] + '', at = v => W.findIndex(x => x.toLowerCase() === String(v).toLowerCase());
    const dirW = set === 0 ? '[nesw]' : set === 2 ? '(?:12|3|6|9)' : W.join('|');
    let st = -1, en = -1, m;
    if ((m = Q.match(new RegExp(`from (${dirW}) to (${dirW})\\b`)))) { st = at(m[1]); en = at(m[2]); }
    if (st < 0 && (m = Q.match(new RegExp(`(?:faces?|facing|points|pointing) (${dirW})\\b`)))) st = at(m[1]);
    if (en < 0 && (m = Q.match(new RegExp(`(?:to face|ends pointing) (${dirW})\\b`)))) en = at(m[1]);
    // the turns the words name, in order: size and way; else the set-up's
    const tt = [...Q.matchAll(/(three-quarter|quarter|half|full)[ -]turns?(?: (clockwise|counterclockwise|left|right|to the left|to the right))?|turns? (\d+)°(?: (clockwise|counterclockwise))?|turns (right|left)\b/g)].map(z => ({ q: z[1] ? QW[z[1]] : z[3] ? +z[3] / 90 : 1, cw: !/counter|left/.test(z[2] || z[4] || z[5] || ''), way: z[2] || z[4] || z[5] || '' })).filter(z => z.q % 1 === 0 && z.q <= 4);
    const way = cw => cw ? 'clockwise' : 'counterclockwise', whyW = 'Clockwise is the way clock hands go.', D = z => ({ set, st: 0, q: 0, cw: true, noun: clock ? 'hand' : 'arrow', ...z });
    const cnt = q => Array.from({ length: q }, (_, i) => i + 1).join(', '), eqA = (l, v) => d => `<span class="eq-op">${esc(l)}</span><span class="eq-op">=</span>${EQ.a(v, d)}`;
    const first = (z, more) => ({ say: `${nm} ${/^(up|down|left|right)$/.test(W[z]) && !who ? 'points' : is} ${y(show(z))} at the start.${!who && !clock && noun !== 'arrow' ? ` The blue arrow shows its top.` : ''}${more || ''}`, D: D({ st: z }), mo: 'start' });
    const says = /says|true or false|true false|yes ?no|is \w+ right/.test(Q), V = ok => { const r = src.match(/(?:^|circle |\W)(true|false|yes|no|always)\b/); if (!r) return ''; if (/true|yes|always/.test(r[1]) !== ok) return null; return ` ${r[1][0].toUpperCase() + r[1].slice(1)}.`; };
    const okW = w => new RegExp(`(^|[^a-z0-9-])${w}\\b`, 'i').test(src);
    const cnQ = s && s.q ? s.q : 0, cs = s ? s.start : -1;

    /* which way does the arrow point? */
    if (s && !s.q && /point (up or down|left or right)|which arrow points|arrow points (up|down|left|right)\? circle/.test(Q)) {
      const w = W[m4(cs)], let1 = (src.match(/circle ([a-d])\b/) || [])[1]; if (/which arrow/.test(Q) ? !Q.includes(w) || !let1 : !okW(w)) return null;
      return { kind: 'points', eq: eqA('The arrow points', w), steps: [{ say: 'Look at the arrow. Find its point: the sharp end.', D: D({ st: cs, plain: 1 }), mo: 'start' }, { say: `The point is at the ${a(w)}.${let1 ? ` Circle ${let1.toUpperCase()}.` : ''}`.replace('at the ' + a('up'), 'at the top. It points ' + a('up')).replace('at the ' + a('down'), 'at the bottom. It points ' + a('down')) + SM.end('An arrow shows the way with its point.', `The arrow points <b>${w}</b>.`), D: D({ st: cs, plain: 1, lit: cs }), mo: 'lit' }] };
    }
    /* right angles in turns; quarter turns make a ... turn */
    const mk = Q.match(/(\d) quarter turns (?:left )?(?:make|= (?!\d))/), ra = /right angles? did|full turn is right angles?/.test(Q);
    if (ra) {
      const L = /did/.test(Q) ? tt.slice(0, 2) : [{ q: 1 }, { q: 3 }], n = L.reduce((t, z) => t + z.q, 0); if (L.length < 2 || !/did/.test(Q) && n !== 4 || ANS && !TK.numsIn(ANS).includes(n)) return null;
      return { kind: 'right angles', eq: eqA(/did/.test(Q) ? 'Right angles' : 'A full turn', /did/.test(Q) ? n : `${n} right angles`), steps: [first(0), { say: `Turn 1 quarter. That is ${o('1 right angle')}: a square corner.`, D: D({ q: 1, sq: 1 }), mo: 'turn' }, { say: /did/.test(Q) ? `Then ${an(QN[L[1].q])}: ${g(L[1].q + ' more right angles')}.` : `Go on, all the way around. Count the right angles: ${cnt(4)}.`, D: D({ q: n, from: 1, sq: 1 }), mo: 'turn' },
        { say: /did/.test(Q) ? `1 + ${L[1].q} = ${a(n + ' right angles')}.` + SM.end('Each quarter turn is 1 right angle.', `<b>${n}</b> quarter turns: <b>${n}</b> right angles.`) : `A quarter turn is ${a('1 right angle')}. A full turn is ${a('4 right angles')}.` + SM.end('Each quarter turn is 1 right angle.', 'A full turn is <b>4</b> right angles.'), D: D({ q: n, from: n, sq: 1 }), mo: 'light' }] };
    }
    if (/half turn is right angles?.*three-quarter turn is right angles?/.test(Q)) return { kind: 'right angles', eq: eqA('Right angles', '2 and 3'), steps: [first(0), { say: `Turn 1 quarter. That is ${o('1 right angle')}: a square corner.`, D: D({ q: 1, sq: 1 }), mo: 'turn' }, { say: `Turn 1 more quarter. That is ${g('a half turn')}: ${a('2 right angles')}.`, D: D({ q: 2, from: 1, sq: 1 }), mo: 'turn' }, { say: `Turn 1 more quarter. That is ${g('a three-quarter turn')}: ${a('3 right angles')}.`, D: D({ q: 3, from: 2, sq: 1 }), mo: 'turn' },
      { say: `Half turn: ${a('2 right angles')}. Three-quarter turn: ${a('3 right angles')}.` + SM.end('Each quarter turn is 1 right angle.', 'Count the <b>quarter turns</b>.'), D: D({ q: 3, from: 3, sq: 1 }), mo: 'light' }] };
    if (mk || /4 quarter turns make 1 full turn/.test(Q)) {
      const n = +(mk || [0, 4])[1], cw = !/left/.test(Q), real = QN[n]; if (!real) return null; const list = /for each one/.test(Q), cl = (Q.match(/make (?:a|1) (half|full|quarter|three-quarter)/) || [])[1];
      if (list) { if (!/true\. true\. false/.test(ANS)) return null; return { kind: 'true or false', eq: eqA('Answers', 'True, True, False'), steps: [first(0), { say: `Turn 2 quarters. That is ${o('a half turn')}, not three-quarters.`, D: D({ q: 2 }), mo: 'turn' }, { say: `Turn 2 more. 4 quarters make ${g('1 full turn')}. It faces the same way as at the start.`, D: D({ q: 4, from: 2 }), mo: 'turn' }, { say: `The answers are ${a('True, True, False')}.` + SM.end('4 quarters go all the way around. 2 quarters go halfway.', '<b>4</b> quarter turns make a <b>full</b> turn.'), D: D({ q: 4, from: 4 }), mo: 'light' }] }; }
      const v = says || cl ? V(cl === real.split(' ')[0]) : ''; if (v == null || !cl && !okW(real.split(' ')[0])) return null;
      return { kind: 'quarters make', eq: eqA(`${n} quarter turns`, real), steps: [first(0), { say: `Turn 1 quarter${cw ? '' : ' left'}: ${o('1')}.`, D: D({ q: 1, cw }), mo: 'turn' }, { say: `Turn ${n - 1} more. Count the quarters: ${cnt(n)}.`, D: D({ q: n, from: 1, cw }), mo: 'turn' }, { say: `${n} quarter turns make ${a(an(real))}.${v}` + SM.end(n === 4 ? 'It goes all the way round to the start.' : 'It faces the opposite way now.', `<b>${n}</b> quarters: ${an(real)}.`), D: D({ q: n, from: n, cw, lit: m4(cw ? n : -n) }), mo: 'lit' }] };
    }
    /* two turns, one start: do they end the same? */
    const same = /same (place|way|as)/.test(Q) && !/face the same way|starts? (is|at)/.test(Q);
    if (same) {
      let A1 = tt[0] && { ...tt[0] }, B1 = null; if (!A1) return null;
      if (/another turn that ends the same|circle the turn that is the same|find another/.test(Q)) B1 = tt.slice(1).find(z => m4(z.cw ? z.q : -z.q) === m4(A1.cw ? A1.q : -A1.q) && !(z.q === A1.q && z.cw === A1.cw));
      else if (/right turn|left turn|turn right|turn left/.test(Q)) return s ? wayPlan() : null; else { B1 = tt[1] && { ...tt[1] }; if (B1 && !A1.way && !B1.way && /yes|true/.test(ANS)) B1.cw = m4(A1.q) === m4(B1.q); }
      if (!B1) return null; const cs2 = st >= 0 ? st : cs >= 0 ? cs : 0, e1 = cs2 + (A1.cw ? 1 : -1) * A1.q, e2 = cs2 + (B1.cw ? 1 : -1) * B1.q, ok = m4(e1) === m4(e2), pick = !says && !/do they end/.test(Q); let v = pick ? '' : V(ok); if (v == null) return null;
      if (pick && !(okW(QN[B1.q].split(' ')[0]) && okW(way(B1.cw)))) return null;
      const n1 = `${an(QN[A1.q])} ${way(A1.cw)}`, n2 = `${an(QN[B1.q])} ${way(B1.cw)}`;
      return { kind: 'same end', eq: eqA(pick ? 'The same turn' : 'The same place?', pick ? QN[B1.q] + ' ' + way(B1.cw) : ok ? 'Yes' : 'No'), steps: [first(cs2), { say: `Turn 1: ${o(an(QN[A1.q]))} ${way(A1.cw)}. ${endAt(e1)}.`, D: D({ st: cs2, q: A1.q, cw: A1.cw, c: 'o' }), mo: 'turn' }, { say: `Go back to the start. Turn 2: ${g(an(QN[B1.q]))} ${way(B1.cw)}. ${endAt(e2)}.`, D: D({ st: cs2, q: B1.q, cw: B1.cw, c: 'g', gh: m4(e1) }), mo: 'turn' },
        { say: `${ok ? (set > 2 ? 'Both point' : 'Both end at') : 'They end at 2 places:'} ${a(ok ? show(e1) : show(e1) + ' and ' + show(e2))}.${pick ? ` The same turn is ${a(n2)}.` : ''}${v}` + SM.end(A1.q === 2 ? 'Half way around is the opposite side, both ways.' : `${A1.q} quarter${A1.q > 1 ? 's' : ''} one way and ${B1.q} the other way: ${A1.cw === B1.cw ? 'compare the ends.' : `${A1.q} + ${B1.q} = ${A1.q + B1.q}.`}`, ok ? 'Different turns. The <b>same</b> end.' : 'Different turns. Different ends.'), D: D({ st: cs2, q: B1.q, cw: B1.cw, from: B1.q, c: 'g', gh: m4(e1), lit: m4(e1) }), mo: 'lit' }] };
    }
    if (/full turn ends where it started/.test(Q)) return { kind: 'full turn', eq: eqA('A full turn', 'back to the start'), steps: [first(cs >= 0 ? cs : 0), { say: `Turn all the way around. Count the quarters: ${cnt(4)}.`, D: D({ st: Math.max(0, cs), q: 4 }), mo: 'turn' }, { say: `It is back at the start. ${a('True')}.` + SM.end('4 quarter turns go all the way around.', 'A <b>full</b> turn ends at the start.'), D: D({ st: Math.max(0, cs), q: 4, from: 4, lit: Math.max(0, cs) }), mo: 'lit' }] };
    /* degrees */
    const degQ = /how many degrees|degrees (are )?in|= degrees|size of a right angle|= °|is °|is degrees|add to °|around a point/.test(Q) && !/which way/.test(Q);
    const two = /a quarter turn = ° a half turn = °|full turn is °. half a pie/.test(Q), tf3 = /2 right angles = 180.*full turn = 300.*3 quarter turns = 270/.test(Q);
    if (two || tf3) {
      const pie = /pie/.test(Q), n = tf3 || pie ? 4 : 2, k = pie ? ' of the circle' : ' turn', res = tf3 ? 'True, False, True' : pie ? '360°, 180°, 90°' : '90°, 180°'; if (!ANS || tf3 && !/true, false, true/.test(ANS)) return null;
      const L = [first(0), { say: `Turn 1 quarter. It is a square corner: ${o('90°')}.`, D: D({ q: 1, sq: 1, d90: 1 }), mo: 'turn' }, { say: `Turn 1 more: 90 + 90 = ${n === 2 ? a('180°') : g('180°')}. That is ${pie ? 'half' : 'a half'}${k}.`, D: D({ q: 2, from: 1, sq: 1, d90: 1 }), mo: 'turn' }];
      if (n === 4) L.push({ say: `3 quarters are 270°. 4 quarters are ${g('360°')}: ${pie ? 'the whole circle' : 'a full turn'}.`, D: D({ q: 4, from: 2, sq: 1, d90: 1 }), mo: 'turn' });
      L.push({ say: `The answers are ${a(res)}.${tf3 ? ' A full turn is 360°, not 300°.' : ''}` + SM.end('Each quarter is 90 degrees.', '<b>90</b>, <b>180</b>, <b>270</b>, <b>360</b>.'), D: D({ q: n, from: n, sq: 1, d90: 1 }), mo: 'light' });
      return { kind: 'degrees', eq: eqA('Answers', res), steps: L };
    }
    if (degQ) {
      let q = 0; const S = st >= 0 ? st : 0; if (st >= 0 && en >= 0) q = m4(en - st) || 4; else if (/how many degrees does \w+ turn in all/.test(Q)) return seqPlan(true); else q = tt.length ? tt[0].q : /right angle/.test(Q) ? 1 : /straight line/.test(Q) ? 2 : /around a point|full turn/.test(Q) ? 4 : 0;
      if (/half a pie|a quarter turn = ° a half turn/.test(Q) || !q || !TK.numsIn(src).includes(q * 90) && !SM.agrees(I, q * 90)) return null;
      const w = /right angle/.test(Q) && !tt.length ? 'A right angle' : /straight line/.test(Q) ? 'A straight line' : /around a point/.test(Q) ? 'All the way around' : 'A ' + QN[q];
      return { kind: 'degrees', eq: eqA(w, q * 90 + '°'), steps: [first(S), { say: q > 1 ? `Turn to ${set === 3 ? 'the end' : y(show(S + q))}. Count the quarter turns: ${o(cnt(q))}.` : `Turn ${o('1 quarter')}. It makes a square corner.`, D: D({ st: S, q, sq: 1 }), mo: 'turn' }, { say: `Each quarter turn is 90°.${q > 1 ? ` ${Array(q).fill(90).join(' + ')} =` : ' So the turn is'} ${a(q * 90 + '°')}.` + SM.end(`${q} quarter turn${q > 1 ? 's' : ''}: ${q} × 90 = ${q * 90}.`, `${w} is <b>${q * 90}</b> degrees.`), D: D({ st: S, q, from: q, sq: 1, d90: 1 }), mo: 'light' }] };
    }
    function seqPlan(deg) {
      const S = st >= 0 ? st : 0, [A1, B1] = tt; if (!A1 || !B1) return null; const e1 = S + (A1.cw ? 1 : -1) * A1.q, e2 = e1 + (B1.cw ? 1 : -1) * B1.q, n = A1.q + B1.q; if (A1.cw !== B1.cw) return null;
      if (deg ? !I.ans.includes(n * 90) || !QN[n] : !okW(show(e2).toLowerCase())) return null;
      return { kind: 'two turns', eq: eqA(deg ? `${A1.q * 90} + ${B1.q * 90}` : 'It faces', deg ? n * 90 + '°' : show(e2)), steps: [first(S), { say: `Turn 1: ${o(an(QN[A1.q]))}${A1.way ? ' ' + A1.way : ''}.${deg ? ` That is ${A1.q * 90}°.` : ` ${it} ${is} ${show(e1)}.`}`, D: D({ st: S, q: A1.q, cw: A1.cw, c: 'o' }), mo: 'turn' }, { say: `Turn 2: start from there. ${g(QN[B1.q][0].toUpperCase() + QN[B1.q].slice(1))}${deg ? `: ${B1.q * 90}°` : ''}.`, D: D({ st: S, q: n, from: A1.q, cw: A1.cw, c: 'o', c2: A1.q }), mo: 'turn' },
        { say: deg ? `${A1.q * 90}° + ${B1.q * 90}° = ${a(n * 90 + '°')}. That is ${a(an(QN[n]))}.` + SM.end(`${n} quarter turns: ${n} × 90 = ${n * 90}.`, `In all, <b>${n * 90}</b> degrees.`) : `Now ${it === 'It' ? 'it' : it} ${is} ${a(show(e2))}.` + SM.end('The second turn starts where the first turn ends.', `First ${show(e1)}. Then <b>${show(e2)}</b>.`), D: D({ st: S, q: n, from: n, cw: A1.cw, c: 'o', c2: A1.q, lit: m4(e2) }), mo: 'lit' }] };
    }
    if (tt.length > 1 && /then/.test(Q) && /which way|where/.test(Q)) return seqPlan(false);
    /* where does it face after the turn? */
    const optT = /circle the (same )?turn\b|which turn is|circle the (size|direction)|what turn|circle quarter|which way did|complete the sentence|write the size|size and direction|circle the way|turns? is it|quarter,? half or full|is it a (quarter|turn)/.test(Q);
    const where = !optT && /which way does|which way do i|where .* faces? now|circle where|where \w+ faces|draw the .* after|circle the (arrow|token) after|draw the end arrow|arrow after|circle all the turns/.test(Q);
    if (where) {
      const S = st >= 0 ? st : cs, t = tt[0] || (cnQ ? { q: cnQ, cw: s.cw, way: '' } : null); if (S < 0 || !t) return null; const e = S + (t.cw ? 1 : -1) * t.q, ew = show(e);
      if (/circle all the turns/.test(Q)) { const z = I.opts.map(x => { const w = SM.lower(x.t).match(/(three-quarter|quarter|half|full) turn ?(clockwise|counterclockwise)?/); return w && { id: x.id, q: QW[w[1]], cw: w[2] !== 'counterclockwise' }; }).filter(Boolean), en2 = at((Q.match(/arrow pointing (up|down|left|right)/) || [])[1]), hit = z.filter(x => m4(S + (x.cw ? 1 : -1) * x.q) === en2), miss = z.find(x => !hit.includes(x));
        if (hit.length !== 2 || hit[0].q !== hit[1].q || !hit.every(x => new RegExp(`\\b${x.id}\\)`).test(ANS))) return null;
        return { kind: 'same end', eq: eqA('Circle', hit.map(x => x.id + ')').join(' and ')), steps: [first(S), { say: `Turn ${hit[0].id}): ${o(an(QN[hit[0].q]))} ${way(hit[0].cw)}. It points ${W[en2]}.`, D: D({ st: S, q: hit[0].q, cw: hit[0].cw }), mo: 'turn' }, { say: `Turn ${hit[1].id}): ${g(an(QN[hit[1].q]))} ${way(hit[1].cw)}. It points ${W[en2]} too.`, D: D({ st: S, q: hit[1].q, cw: hit[1].cw, c: 'g' }), mo: 'turn' }, miss ? { say: `Turn ${miss.id}): ${an(QN[miss.q])}. It points ${W[m4(S + (miss.cw ? 1 : -1) * miss.q)]}. That is not ${W[en2]}.`, D: D({ st: S, q: miss.q, cw: miss.cw }), mo: 'turn' } : null, { say: `Circle ${a(hit.map(x => x.id + ')').join(' and '))}.` + SM.end('Half way around is the opposite side, both ways.', 'Up to down: a <b>half</b> turn.'), D: D({ st: S, q: hit[0].q, cw: hit[0].cw, from: hit[0].q, lit: en2 }), mo: 'lit' }].filter(Boolean) }; }
      const okE = okW(ew) || set === 3 && okW({ up: 'up', right: 'right', down: 'down', left: 'left' }[ew]) || /^[a-d]\W*$/.test(ANS.trim()) || !ANS && (/circle [a-d]\b|clockwise from|other way/.test(H)) || set === 0 && okW({ N: 'north', E: 'east', S: 'south', W: 'west' }[ew]); if (!okE) return null;
      const lt = (src.match(/^\W*([a-d])\b(?!\))/) || (!ANS && H.match(/circle ([a-d])\b/)) || [])[1], lp = (src.match(/^\W*([a-d])\) /) || [])[1];
      return { kind: 'where', eq: eqA(set === 3 ? 'It points' : 'It faces', ew), steps: [first(S), { say: `Make ${o(an(QN[t.q]))}${t.way ? ` ${way(t.cw)}` : ''}. Count the quarters: ${cnt(t.q)}.${t.way && !t.cw ? ' Counterclockwise is the other way from clock hands.' : t.way ? ' Clockwise is the way clock hands go.' : ''}`, D: D({ st: S, q: t.q, cw: t.cw }), mo: 'turn' },
        { say: `Now ${it === 'It' ? 'it' : it} ${me ? 'face' : set === 3 ? 'points' : is} ${a(ew)}.${lt || lp ? ` Circle ${(lt || lp).toUpperCase()}.` : ''}` + SM.end(t.q === 2 ? 'A half turn faces the opposite way.' : t.q === 4 ? 'A full turn ends where it started.' : t.q === 1 ? 'A quarter turn is 1 of 4 equal parts of the way around.' : 'Three-quarters is 3 of the 4 parts.', `Start: ${show(S)}. End: <b>${ew}</b>.`), D: D({ st: S, q: t.q, cw: t.cw, from: t.q, lit: m4(e) }), mo: 'lit' }] };
    }
    /* a pattern of turns: the next shape */
    if (/next/.test(Q) && !/each time/.test(Q.replace(/makes a turn (counter)?clockwise each time/, ''))) {
      // "Draw the next 2 shapes" of one shape that turns: from the last one shown (cfg.next = 2), 2 turns
      if (s && s.q && s.next === 2) { const S2 = cs, n1 = m4(S2 + (s.cw ? 1 : -1) * s.q), n2 = m4(S2 + (s.cw ? 2 : -2) * s.q);
        return { kind: 'next 2 in the pattern', eq: eqA('Next', `${W[n1]}, ${W[n2]}`), steps: [{ say: `The rule is ${o(an(QN[s.q]))}${s.q === 2 ? '' : ' ' + way(s.cw)} each time. The last one points ${y(W[S2])}.`, D: D({ st: S2 }), mo: 'start' }, { say: `Turn it 1 time. The next one points ${g(W[n1])}.`, D: D({ st: S2, q: s.q, cw: s.cw }), mo: 'turn' }, { say: `Turn it again. Now it points ${g(W[n2])}.`, D: D({ st: n1, q: s.q, cw: s.cw }), mo: 'turn' }, { say: `The next 2 are ${a(W[n1])}, then ${a(W[n2])}.` + SM.end('We use the same turn each time.', `Next: <b>${W[n1]}</b>, then <b>${W[n2]}</b>.`), D: D({ st: n1, q: s.q, cw: s.cw, from: s.q, lit: n2 }), mo: 'lit' }] }; }
      const e = ['up', 'right', 'down', 'left'].findIndex(w => new RegExp(`(point\\w*|next is) ${w}\\b`).test(src)); const S = s && m4(e - (s.cw ? 1 : -1) * s.q); if (e < 0 || !s || !s.q) { if (!/circle the turn|complete the sentence/.test(Q)) return null; } else
      return { kind: 'next in the pattern', eq: eqA('Next', W[e]), steps: [{ say: `The rule is ${o(an(QN[s.q]))}${s.q === 2 ? '' : ' ' + way(s.cw)} each time. The last arrow points ${y(W[S])}.`, D: D({ st: S }), mo: 'start' }, { say: 'Turn it 1 more time.', D: D({ st: S, q: s.q, cw: s.cw }), mo: 'turn' }, { say: `The next arrow points ${a(W[e])}.` + SM.end('We use the same turn each time.', `Next: <b>${W[e]}</b>.`), D: D({ st: S, q: s.q, cw: s.cw, from: s.q, lit: e }), mo: 'lit' }] };
    }
    /* name the turn: from its start and its end */
    function wayPlan() {
      const S = st >= 0 ? st : cs; let q = 0, cw = true, wg = '';
      if (st >= 0 && en >= 0) { const d = m4(en - st) || 4, cc = s ? s.cw : !/counterclockwise/.test(src.replace(/\([^)]*\)/g, '')) || /(^|[^r])clockwise/.test(src) && !/counterclockwise/.test(src); cw = cc; q = cw ? d : m4(-d) || 4; }
      else if (s && s.q) { q = s.q; cw = s.cw; } else { const z = src.match(/(three-quarter|quarter|half|full)/), w = src.match(/counterclockwise|clockwise/); if (!z) return null; q = QW[z[1]]; cw = !w || w[0] === 'clockwise'; }
      if (S < 0 && st < 0) { if (cs < 0 && !s) return namedFrom(0, q, cw); }
      return namedFrom(Math.max(0, S), q, cw); void wg;
    }
    function namedFrom(S, q, cw) {
      const sz = QN[q].split(' ')[0], askW = /clockwise|turn (left|right)|turnleft|direction|which way|circle the way|size and dir/.test(Q + (/way:/.test(H) ? ' direction' : '')) && q !== 2 || /direction/.test(Q) || q === 2 && /half turn (counter)?clockwise/.test(Q) && /clockwise/.test(src), lr = /turn leftturn right|turn right|right turn|left turn/.test(Q) && !/which/.test(Q);
      let v = ''; const c1 = I.claim && SM.lower(I.claim.say).match(/(three-quarter|quarter|half|full) turn (clockwise|counterclockwise)?/);
      const both = /circle who is right/.test(Q); if (both) { if (!/both/.test(ANS)) return null; }
      else if (c1) { v = V(QW[c1[1]] === q && (!c1[2] || (c1[2] === 'clockwise') === cw)); if (v == null) return null; }
      else if (/true false|yes no/.test(Q)) { v = V(true); if (v == null) return null; }
      // plain: no answer is written, so the start and the end say it
      const plain = !ANS && !/quarter|half|full|clockwise/.test(H) && (st >= 0 && en >= 0 || s && s.q === q), onlyW = askW && !plain && !new RegExp(`\\b${sz}\\b`).test(src) && !c1;
      if (/which turn is/.test(Q) && !new RegExp('which turn is ' + way(cw)).test(Q)) return null;
      if (!plain && !both && !c1 && !lr && !/which turn is/.test(Q) && !(okW(sz) || onlyW && okW(way(cw)))) return null; if (!plain && askW && !lr && !c1 && /clockwise/.test(src) && !okW(way(cw)) && !(/or three-quarter/.test(src))) return null;
      const e = S + (cw ? 1 : -1) * q, sideN = cw ? 'right' : 'left', res = onlyW ? way(cw) : lr && /turn leftturn right/.test(Q) ? 'turn ' + sideN : an(QN[q]) + (askW && q < 4 ? ' ' + way(cw) : ''); if (lr && /turn leftturn right/.test(Q) && !okW(sideN)) return null;
      const lp = (src.match(/^\W*([a-d])\) /) || [])[1] || (/which turn is/.test(Q) && ((src.match(/circle ([a-d])\b/) || [])[1] || '').toUpperCase()) || '', each = /each time/.test(Q);
      return { kind: 'name the turn', eq: eqA('The turn', res.replace(/^a /, '')), steps: [first(S), { say: `At the end ${it === 'It' ? 'it' : it} ${is} ${y(show(e))}.${q === 4 ? ' It went all the way around.' : ''}`, D: D({ st: S, end: m4(e) }), mo: 'end' }, { say: `Turn from the start to the end. Count the quarters: ${o(cnt(q))}.${askW ? (cw ? ' It goes the way clock hands go.' : ' It goes the other way from clock hands.') : ''}`, D: D({ st: S, q, cw, end: m4(e) }), mo: 'turn' },
        { say: `It is ${a(res)}${each ? ' each time' : ''}.${lr && !/leftturn/.test(Q) ? ` ${cw ? 'Clockwise is a right turn' : 'Counterclockwise is a left turn'} for an arrow that points up.` : ''}${both ? ` Three-quarters the other way ends in the same place. So ${a('both')} are right.` : ''}${lp ? ` Circle ${lp}${/[A-D]/.test(lp) ? '' : ')'}.` : ''}${v}` + SM.end(onlyW || askW && q !== 2 ? whyW : q === 2 ? 'A half turn ends on the opposite side.' : q === 4 ? '4 quarters go all the way around.' : `It goes past ${q} of the 4 equal parts.`, `${q === 1 ? '<b>1</b> quarter' : `<b>${q}</b> quarters`}: ${an(QN[q])}.`), D: D({ st: S, q, cw, from: q, end: m4(e), lit: m4(e) }), mo: 'lit' }] };
    }
    if (optT || I.claim && /did a (quarter|half|full|three-quarter) turn/.test(Q) || /each time|makes a turn|is the same as a quarter turn/.test(Q) || clock) { if (!s && st < 0 && !optT) return null; return wayPlan(); }
    return null;
  }
  /* the dial */
  const DW = 640, DH = 400, DX = 320, DY = 200, DR = 148;
  const dp = (deg, r) => [DX + r * Math.sin(deg * Math.PI / 180), DY - r * Math.cos(deg * Math.PI / 180)], dt = (x, y, t, fs, f, at = '') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${fs}" font-weight="800" fill="${f || '#1d2733'}" text-anchor="middle" dominant-baseline="central"${at}>${esc(String(t))}</text>`;
  const arrowG = (deg, c, id, hand) => `<g data-ar="${id}" transform="rotate(${deg} ${DX} ${DY})">${hand ? `<line x1="${DX}" y1="${DY + 16}" x2="${DX}" y2="${DY - 118}" stroke="${c}" stroke-width="13" stroke-linecap="round"/>` : `<path d="M${DX - 11} ${DY + 44} V${DY - 62} H${DX - 32} L${DX} ${DY - 122} L${DX + 32} ${DY - 62} H${DX + 11} V${DY + 44} Z" fill="${c}" stroke="#fff" stroke-width="3"/>`}</g>`;
  function drawDM(ctx, D) {
    const W = SETS[D.set], sg = D.cw ? 1 : -1, s0 = D.st * 90; let g = `<circle cx="${DX}" cy="${DY}" r="${DR}" fill="#fff" stroke="#1d2733" stroke-width="5"/>`;
    for (let k = 0; k < D.q; k++) { const a0 = s0 + sg * k * 90, p = r => (z => z.map(n => n.toFixed(1)).join(' '))(dp(a0, r)), z = r => (x => x.map(n => n.toFixed(1)).join(' '))(dp(a0 + sg * 90, r)), c = D.c2 && k >= D.c2 ? 'g' : D.c || 'o', f = sg > 0 ? 1 : 0, r = DR - 3;
      g += `<path data-q="${k}" d="M${p(r / 2)} A${r / 2} ${r / 2} 0 0 ${f} ${z(r / 2)}" fill="none" stroke="${PC[c][0]}" stroke-width="${r}"/><path data-qe="${k}" d="M${p(r)} A${r} ${r} 0 0 ${f} ${z(r)}" fill="none" stroke="${PC[c][1]}" stroke-width="7"/>`; }
    for (let k = 0; k < (D.set === 2 ? 12 : 4); k++) { const a1 = dp(k * (D.set === 2 ? 30 : 90), DR), b1 = dp(k * (D.set === 2 ? 30 : 90), DR - 14); g += `<line x1="${a1[0]}" y1="${a1[1]}" x2="${b1[0]}" y2="${b1[1]}" stroke="#1d2733" stroke-width="5"/>`; }
    W.forEach((w, i) => { const wd = Math.max(50, w.length * 19 + 24), p = dp(i * 90, DR + (i % 2 ? 14 + wd / 2 : 27)), on = D.lit === i, st = D.st === i && !D.plain; g += `<g data-lb="${i}">${on || st ? `<rect x="${(p[0] - wd / 2).toFixed(1)}" y="${(p[1] - 22).toFixed(1)}" width="${wd}" height="44" rx="11" fill="${on ? '#fff' : PC.y[0]}" stroke="${on ? '#1857b8' : PC.y[1]}" stroke-width="${on ? 5 : 3}"/>` : ''}${dt(p[0], p[1] + 1, w, 34, on ? '#1857b8' : '')}</g>`; });
    const hand = D.noun === 'hand', now = s0 + sg * D.q * 90;
    if (D.q || D.end != null) g += arrowG(s0, '#b4bdc7', 's', hand); if (D.gh != null) g += arrowG(D.gh * 90, PC.o[1], 'g1', hand); if (D.end != null && !D.q) g += arrowG(D.end * 90, '#1857b8', 'e', hand); if (D.q || D.end == null) g += arrowG(now, '#1857b8', 'n', hand);
    for (let k = 0; k < D.q; k++) { const p = dp(s0 + sg * (k * 90 + 45), 100); if (D.sq) { const u = dp(s0 + sg * k * 90, 30), v = dp(s0 + sg * (k + 1) * 90, 30), w = dp(s0 + sg * (k * 90 + 45), 30 * Math.SQRT2); g += `<path data-qs="${k}" d="M${u} L${w} L${v}" fill="none" stroke="#1d2733" stroke-width="4"/>`; }
      g += `<g data-qn="${k}"><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${D.d90 ? 29 : 23}" fill="#fff" stroke="${PC[D.c2 && k >= D.c2 ? 'g' : D.c || 'o'][1]}" stroke-width="4"/>${dt(p[0], p[1] + 1, D.d90 ? '90°' : k + 1, D.d90 ? 26 : 32)}</g>`; }
    g += `<circle cx="${DX}" cy="${DY}" r="9" fill="#1d2733"/>`;
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${DH}" xmlns="${NS}" role="img" aria-label="Turns">${g}</svg>`; size(ctx, DW, DH);
  }
  function moveDM(x) {
    return (q, svg) => {
      const D = x.D, $ = z => [...svg.querySelectorAll(z)], org = `${DX}px ${DY}px`;
      if (x.mo === 'turn') { const f = D.from || 0, sg = D.cw ? 1 : -1;
        for (let k = f; k < D.q; k++) { const e = $('[data-ar="n"]'), now = (D.st * 90) + sg * D.q * 90, a0 = D.st * 90 + sg * k * 90, ms = 850;
          // one turning motion a quarter; the arrow waits at each quarter while its number comes in
          q.draw($(`[data-q="${k}"]`), { ms }); q.draw($(`[data-qe="${k}"]`), { with: true, ms }); if (k === f) { const n = D.q - f, step = ms + 300, tot = n * step, kf = []; for (let i = 0; i < n; i++) for (let j = 0; j <= 6; j++) kf.push({ offset: Math.min(1, (i * step + ms * j / 6) / tot), transform: `rotate(${(a0 + sg * 90 * (i + j / 6)).toFixed(1)}deg)`, transformOrigin: org, easing: 'linear' }); kf.push({ offset: 1, transform: `rotate(${now}deg)`, transformOrigin: org }); jobsTo(q, e, kf, tot); }
          q.fade($(`[data-qn="${k}"], [data-qs="${k}"]`), { ms: 300 }); } }
      else if (x.mo === 'start') q.move($('[data-ar="n"] > *'), { dy: 90, ms: 700 });
      else if (x.mo === 'end') q.fade($('[data-ar="e"]'), { ms: 700 });
      else if (x.mo === 'lit') q.ring($(`[data-lb="${D.lit}"] text`), { gap: 1000, pad: 9 });
      else if (x.mo === 'light') q.to($('[data-q]'), [{ opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }, { opacity: 0.25 }, { opacity: 1 }], { ms: 1100 });
      return q;
    };
  }
  // the arrow's whole turn runs beside the quarters' own moves: it starts with the first one and takes no time in the line
  function jobsTo(q, e, kf, ms) { e.forEach(z => { q.to([z], null, { with: true, ms: 1, kf: n => { const an1 = n.animate(kf, { duration: ms, fill: 'backwards' }); setTimeout(() => { const M = z.ownerSVGElement && z.ownerSVGElement._mo; if (M) M.anims.push(an1); }, 0); return [{}, {}]; } }); }); }
  window.AwsajTurnsDM = { planOf: (s, I, P) => planDM(s, I, P), draw: drawDM, move: moveDM };
  function demo(ctx, P) {
    if (!ctx.start || !SM) return null;
    const S0 = JSON.parse(ctx.start); let p = null; try { p = planDM(S0, SM.info(P), P || {}); } catch (e) { console.warn('turns steps', e); p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDM(x) })) });
  }
  /* DM-END */
  const def = {
    demo,
    key: 'turns', title: 'Turns', icon: '↻', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-turns',
    winW: (ctx, AW) => Math.min(AW * 0.55, 640),
    init(cfg) {
      const t = T2(), start = t.dirOf ? t.dirOf(cfg.start, 0) : 0, q = t.quarters ? t.quarters(cfg.turn) : 0, cw = !/counter|anti|ccw|left/i.test(String(cfg.dir || ''));
      const s = { start, ang: start * 90, last: null, q, cw, ghost: true, hide: !!cfg.hide, next: +cfg.next || 0, char: String(cfg.char || 'arrow'), around: Array.isArray(cfg.around) ? cfg.around.slice(0, 4).map(x => x ? String(x) : '') : [],
        anti: /anti/i.test(String(cfg.dir || '')) || !!cfg.anti, ccw: cfg.ways !== 'clockwise' && cfg.ways !== false, rev: {} };
      while (s.around.length < 4) s.around.push('');
      // end: the turn already done; with hide the turn is the answer, so only the start shows until the last step or Show
      // answer (tool audit 18 Dec: the end arrow and arc gave the quarter turn away)
      if (q && cfg.end && !s.hide) { s.last = { q, cw, from: s.ang }; s.ang += (cw ? 1 : -1) * q * 90; }
      if (!s.hide) s.rev.t = true;
      return s;
    },
    // where it starts, where it faces and the turn (its arrow) are on the picture: the turn's name is a reading only when
    // the problem hides it (a ? to show)
    read(ctx) { const s = ctx.s, v = !s.last && s.q ? tName(s.q) + ' ' + way(s, s.cw) : turnTxt(s); return s.hide ? [{ k: 't', label: 'The turn', val: v, html: `<span style="color:var(--dm-blue)">${esc(v)}</span>` }] : []; },
    // a problem with a turn has an answer (where it faces after the turn, or the turn's name)
    hasAnswer: ctx => !!ctx.s.q,
    controls(ctx) {
      const s = ctx.s;
      return [
        s.q ? { t: 'btn', k: 'play', label: 'Show the turn', ic: 'play', pri: true, run: () => { s.ang = s.start * 90; s.last = null; return def.turn(ctx, s.q, s.cw); } } : null,
        { t: 'btn', k: 'cw', label: 'Quarter turn clockwise', html: '¼ turn ↻', run: () => def.turn(ctx, 1, true) },
        s.ccw ? { t: 'btn', k: 'ccw', label: 'Quarter turn ' + way(s, false), html: '¼ turn ↺', run: () => def.turn(ctx, 1, false) } : null,
        { t: 'btn', k: 'half', label: 'Half turn', ic: 'reset', opt: true, run: () => def.turn(ctx, 2, true) },
        { t: 'btn', k: 'back', label: 'Back to the start', ic: 'undo', opt: true, dis: s.ang === s.start * 90 && !s.last, why: 'It is at the start', run: () => { s.ang = s.start * 90; s.last = null; } },
        { t: 'seg', k: 'start', label: 'Start facing', val: s.start, opt: true, opts: DIRS.map((d, i) => [i, s.around[i] ? esc(s.around[i]) : d]), pick: v => { s.start = +v; s.ang = s.start * 90; s.last = null; } },
      ];
    },
    // what the model shows (tools_touch_test): where it started, where it faces, the turn's name when shown
    shows(ctx) { const s = ctx.s, out = [word(s, s.start), word(s, head(s))]; if (s.last && ctx.shown('t')) out.push(turnTxt(s)); return out; },
    // Show steps (Tim, 4 Dec): where it starts (its dot lit), then one quarter turn a step, the dot it now faces lit with the
    // turns so far ("2 quarter turns: it faces the board"); the last step names the turn
    steps(ctx) {
      const s = ctx.s; if (!s.q) return [];
      const dot = h => `[data-mark="${((h % 4) + 4) % 4}"] .w4-tdot`, nm = `a ${tName(s.q)} ${way(s, s.cw)}`, d = s.cw ? 1 : -1, out = [];
      const done = s.ang === endAng(s) && s.last;
      out.push({ say: `It ${done ? 'started' : 'starts'} facing ${word(s, s.start)}`, run: S => { S.ghost = true; if (!done) { S.ang = S.start * 90; S.last = null; } }, hi: dot(s.start) });
      for (let k = 1; k <= Math.min(s.q, 8); k++) {
        const kk = k, h = s.start + d * k, last = k === Math.min(s.q, 8);
        out.push({ say: `${k === 1 ? `1 quarter turn ${way(s, s.cw)}` : `${k} quarter turns`}: it faces ${word(s, ((h % 4) + 4) % 4)}${last ? `. That is ${nm}` : ''}`,
          run: S => { S.ghost = true; S.last = { q: last ? S.q : kk, cw: S.cw, from: S.start * 90 }; S.ang = last ? endAng(S) : S.start * 90 + d * kk * 90; if (last) S.rev.t = true; }, hi: dot(h) });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { start: s.start, ang: s.ang, faces: DIRS[head(s)], last: s.last ? { q: s.last.q, cw: s.last.cw } : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    charG(ctx, G, ang, ghost) {
      const s = ctx.s, f = T2().charSVG, sz = s.char === 'arrow' ? 130 : 220, c = ghost ? '#9aa5b1' : s.col.c || undefined;
      return `<g class="${ghost ? 'w4-ghost' : 'w4-char'} w2-pic"${ghost ? '' : ' data-char="1"'} transform="translate(${G.CX} ${G.CY}) rotate(${ang})">${ghost ? '' : '<circle class="w2-hit" r="130"/>'}${f ? f(s.char, sz, c) : ''}</g>`;
    },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDM(ctx, ctx.s.dm);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, an = ctx._anim;
      let g = `<circle class="w4-ring" cx="${G.CX}" cy="${G.CY}" r="${RT}"/>`;
      for (let i = 0; i < 4; i++) { const [x, y] = pt(G, i * 90, RT); g += `<g data-mark="${i}"><circle class="w2-hit" cx="${x}" cy="${y}" r="36"/><circle class="w4-tdot${sel.mark === i ? ' hi' : ''}" cx="${x}" cy="${y}" r="16"/></g>`; }
      s.around.forEach((w, i) => {
        if (!w) return; const [x, y] = pt(G, i * 90, RT + 66), k = w.toLowerCase(), I = (T2().ICON || {});
        if (I[k]) { g += W2.pic(k, W2.COLN[W2.KIND_COL[k] || 'red'], x - 40, y - 40, 80); return; }
        const wd = Math.max(100, w.length * 21 + 30); g += `<rect class="w4-keybox" x="${x - wd / 2}" y="${y - 29}" width="${wd}" height="58" rx="12"/>` + W4.txt(x, y, w, 34);
      });
      if (s.last && s.last.q && !an) { const a0 = s.last.from, a1 = a0 + (s.last.cw ? 1 : -1) * s.last.q * 90;
        g += W4.arcArrow(G.CX, G.CY, 160, a0 + (s.last.cw ? 6 : -6), a1, { cls: s.last.cw ? '' : 'neg', w: 9 }); }
      if (s.ghost) g += this.charG(ctx, G, s.start * 90, true);
      g += this.charG(ctx, G, an ? an.from : s.ang, false);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="It faces ${esc(word(s, head(s)))}">${g}</svg>`;
      size(ctx, G.W, G.H);
      if (an) { const c = v.box.querySelector('[data-char]'), t0 = performance.now(), dur = an.ms;
        const step = t => { const k = Math.min(1, (t - t0) / dur), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; if (!c.isConnected) return; c.setAttribute('transform', `translate(${G.CX} ${G.CY}) rotate(${an.from + (an.to - an.from) * e})`); if (k < 1) requestAnimationFrame(step); else { ctx._anim = null; ctx.draw(); } };
        requestAnimationFrame(step); }
    },
    turn(ctx, q, cw) {
      const s = ctx.s, from = s.ang; if (!cw && !s.ccw) { ctx.toast('This problem turns clockwise only'); return false; }
      s.ang += (cw ? 1 : -1) * q * 90; s.last = { q, cw, from }; if (s.hide) s.rev.t = false;
      ctx._anim = { from, to: s.ang, ms: 350 + q * 200 };
    },
    parts: '[data-char], [data-mark]',
    partLabel: (ctx, el) => el.dataset.char ? 'The picture' : 'The dot ' + DIRS[+el.dataset.mark],
    part(ctx, el) { return el.closest && el.closest('.wyt [data-char]') ? 'c' : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'c') return; if (c) ctx.s.col.c = c; else delete ctx.s.col.c; },
    // a tap acts at once (no pop-up): the picture makes a quarter turn clockwise; a dot: turn clockwise to face it
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const m = el.closest && el.closest('[data-mark]'), c = el.closest && el.closest('[data-char]');
      if (m) { const i = +m.dataset.mark, d = ((i - head(s)) % 4 + 4) % 4; if (!d) { ctx.toast('It faces ' + word(s, i) + ' now'); return; } return ctx.act(() => this.turn(ctx, d, true)); }
      if (c) return ctx.act(() => this.turn(ctx, 1, true));
    },
    mount(ctx) {
      const A = p => { const G = geo(ctx.s); return Math.atan2(p[0] - G.CX, G.CY - p[1]) * 180 / Math.PI; };
      W1.gestures(ctx, {
        // the picture, or anywhere on its ring (a big target on the board), turns it
        grab: el => el.closest && (el.closest('[data-char]') || (el.classList && el.classList.contains('w4-ring'))) ? { a0: ctx.s.ang, acc: 0 } : null,
        over: (ref, p) => { const a = A(p), G = geo(ctx.s); if (ref.prev == null) ref.prev = a; let da = a - ref.prev; if (da > 180) da -= 360; if (da < -180) da += 360; ref.prev = a; ref.acc += da;
          const c = ctx.v.box.querySelector('[data-char]'); if (c) c.setAttribute('transform', `translate(${G.CX} ${G.CY}) rotate(${ref.a0 + ref.acc})`);
          const q = Math.round(ref.acc / 90); return q ? { text: tName(Math.abs(q)) + ' ' + way(ctx.s, q > 0), go: true } : { text: 'Turn it around' }; },
        drop: ref => { const q = Math.round(ref.acc / 90); if (!q) return ctx.draw(); ctx.act(() => { const s = ctx.s; if (q < 0 && !s.ccw) { ctx.toast('This problem turns clockwise only'); return false; } s.ang = ref.a0 + q * 90; s.last = { q: Math.abs(q), cw: q > 0, from: ref.a0 }; if (s.hide) s.rev.t = false; }); },
        noRing: () => true,
      });
    },
    markC(ctx, i) { const G = geo(ctx.s), [x, y] = pt(G, i * 90, RT); return P2S(ctx, x, y); },
    charC(ctx, deg = 0, r = 80) { const G = geo(ctx.s), [x, y] = pt(G, ctx.s.ang + deg, r); return P2S(ctx, x, y); },
    help: [
      { demo: 'drag', say: 'Drag the picture round. It stops on a quarter turn.', show: ctx => ({ pts: [def.charC(ctx, 0), def.charC(ctx, 45), def.charC(ctx, 90)] }) },
      { demo: 'tap', say: 'Tap a dot on the circle to turn clockwise and face it.', show: ctx => ({ tap: true, pts: [def.markC(ctx, (head(ctx.s) + 1) % 4)] }) },
      { demo: 'tap', say: 'Tap the picture for a quarter turn clockwise. The buttons under it turn it either way.', show: ctx => { const G = geo(ctx.s); return { tap: true, pts: [P2S(ctx, G.CX, G.CY), elC(ctx, '[data-cc="cw"]')] }; } },
      { demo: 'field', say: 'Say the turn. Tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Ask "Which way will it face after a quarter turn clockwise?" before turning.',
      'The gray picture shows where it started; the blue arrow shows the turn (purple the other way).',
      'Put things around the circle (around) to say "It faces the door".',
      'Hide the turn name so students name the turn from the start and end.',
      'The gear has Half turn, Back to the start and where it starts facing.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.CX - 90, G.CY - 150, 180, 240); }, say: 'Tap or drag the picture to turn it.', side: 'right' },
      { at: ctx => { const p = def.markC(ctx, 1); return { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Tap a dot to turn and face it.', side: 'right' },
      HELPBTN],
    head,
  };
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);
  // Try it: the student shows where the arrow stops (the words with the end taken out, then the 4 places round the dial)
  window.AwsajTurnsDM.hand = (p, X) => {
    { const q = p.steps[p.steps.length - 1], L = [...X.parts(q.say).querySelectorAll('.dm-a')].map(e => e.textContent.trim()).filter(t => /^(up|down|left|right)$/.test(t)); if (p.kind === 'points' && L.length) q.try = { ask: `Which way does the arrow point? [[up|right|down|left:${L[L.length - 1]}]]` }; }
    if (p.kind === 'turn the hands' && X.D[1] && X.D[1].el) { const N = X.D[1].el.filter(e => /^n(3|6|9|12)$/.test(e.i) && e.t === 't'), m = X.text(p.steps[1].say).match(/^Turn the long hand (\d) quarters?/); if (m && N.length === 4) p.steps[1].try = X.move({ t: 'pick', one: true, round: 1, ask: `Turn the long hand ${m[1]} quarter${m[1] > 1 ? 's' : ''} from 12. Tap the number it points to.`, hint: 'Start at 12. 1 quarter goes to 3.', places: () => N.map(e => ({ x: e.x - 24, y: e.y - 24, w: 48, h: 48, ok: e.i === 'n' + m[1] * 3, l: e.i.slice(1) })) }); }
    let n = 0; p.steps.forEach((st, i) => { const D = X.D[i] && X.D[i].turn || X.D[i]; if (!D || D.st == null || D.set == null || !D.q || D.q <= (D.from || 0) || D.end != null || n > 1) return;
      const said = X.parts(st.say).innerHTML.replace(/: (?:<span class="dm-[a-z]+">)?1(?:<\/span>)?\./, '.').split(/(?<=\.) /).filter(x => !/^(Count |It (ends|points|faces)|[A-Z]\w+ faces|That is|Go back|(?:Counterc|C)lockwise is|Start from)/.test(x.replace(/<[^>]+>/g, ''))).join(' ').replace(/ Count the (quarters|right angles)[^.]*\.?/, ''), at = m4(D.st + (D.cw ? 1 : -1) * D.q); n++;
      st.try = X.move({ t: 'pick', one: true, round: 1, ask: said + (D.noun === 'hand' ? ' Tap where it stops.' : ' Tap where it stops.'), hint: `Start at ${SETS[D.set][m4(D.st + (D.cw ? 1 : -1) * (D.from || 0))]}. Count each quarter.`, places: c => [0, 1, 2, 3].map(k => { const e = X.els(c.v.box, `[data-lb="${k}"]`)[0], r = e && X.boxOf(e); return r && X.grow(r, 6, { ok: k === at, l: SETS[D.set][k] }); }).filter(Boolean) }); });
  };
  if (window.AwsajTap) window.AwsajTap.wrap(def, window.AwsajTurnsDM.hand);      // Try it by hand (tk/shapes2d.js)
  TK.define(def);
})();
