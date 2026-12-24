/* Kit tool: quadgrid (Grid with 4 quadrants: points, slide, flip and turn; Tim 23 Dec picked "Build all 4", mockup
   mw4k-in-player/8-new-tools-mockups.png). Why it was made: the Coordinate grid starts at 0, and 23 MW4K sheets need
   numbers below 0 or a shape that slides, flips or turns.
   Set-ups: pts = [[x, y, 'A'], ...]
     { k: 'quadgrid', pts }                              plot the points: across first, then up or down, then the quadrant
     { k: 'quadgrid', pts, ask: 'length' }               how far from the first point to the next (one line across or up)
     { k: 'quadgrid', pts, mv: 'slide', dx: 5, dy: -3 }
     { k: 'quadgrid', pts, mv: 'flip', line: 'x = 4' }   also 'y = -1', 'y = x', 'x-axis', 'y-axis'
     { k: 'quadgrid', pts, mv: 'turn', deg: 90, dir: 'cw' | 'ccw', about: [0, 0] }
     ... ask: 'name'                                     both shapes show: which move was it?
     ... plain: true                                     squares only, no axes and no numbers (Grade 1)
     Grade 5 words ("reflect in", "translate", "vertex", "4th quadrant"; 23 Dec, the lessons on 4 quadrants, translations and reflections):
     { k: 'quadgrid', pts, mv, ..., wd: 'math' }         a flip or a slide in the lesson's words; a point name may be '' and a 4th item names its image: [3, 2, 'A', 'B']
     ... ask: 'quad'                                     1 point: right or left, up or down, then its quadrant (1st to 4th)
     ... ask: 'plot'                                     plot each point (shape: 'rectangle' joins 4 points in order and names the shape)
     ... ask: 'read'                                     the point is on the grid: read across first, then up or down
     ... ask: 'corner'                                   pts = A, B, C of a rectangle: find D (D is in line with A and with C)
     ... ask: 'square', up: true | false                 pts = A, B, one side of a square: find the other 2 vertices
     ... ask: 'which', in: 4                             circle the points in this quadrant
     ... ask: 'which', on: [[-3, 4], [5, 4]]             circle the points on this straight line (across or up and down)
     ... do: [{ pts, mv, dx, dy, line, say, try, to }]   some moves, one a step (no pts: go on from the last image; to: the letter in the image; say with {given} |part| [answer]);
                                                         first: 'words before the moves', given: true (every image is on the grid from the start)
     fin: { say: 'words with [answer]', why, echo, eq: [label, answer] }   the last step in the problem's own words (True, "Rania is not right", "Circle b)")
   Blue = the shape at the start, orange dashed = after the move, red = the mirror line or the turning point.
   Free use (Try it): tap the grid to put or take a point; the buttons slide, flip and turn the shape. */
(function () {
  'use strict';
  const TK = window.AwsajTK, SM = window.AwsajSM; if (!TK || !SM) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#5b6675', OR = '#c2600f', RED = '#c62828', G0 = 14, GS = 442;
  // only the squares the work needs (both axes and the numbers next to 0 always show)
  function view(s) {
    const L = s.pts.concat(s.mv ? img(s) : []), l = lineOf(s.line), xs = L.map(p => p[0]), ys = L.map(p => p[1]), z = s.plain ? [] : [-1, 1]; if (s.mv === 'turn') { xs.push(s.about[0]); ys.push(s.about[1]); }
    if (s.mv === 'flip' && l.x != null) xs.push(l.x); if (s.mv === 'flip' && l.y != null) ys.push(l.y);
    return [Math.min(...xs, ...z) - 1, Math.max(...xs, ...z) + 1, Math.min(...ys, ...z) - 1, Math.max(...ys, ...z) + 1];
  }
  const n1 = v => v < 0 ? '−' + -v : String(v === 0 ? 0 : v), P = p => `(${n1(p[0])}, ${n1(p[1])})`, sq = n => `${n} square${n === 1 ? '' : 's'}`;
  const int = v => Math.round(+v) || 0;
  function lineOf(t) {
    t = String(t || 'y-axis').replace(/−/g, '-').replace(/\s/g, '').toLowerCase();
    if (t === 'y=x') return { d: 1, name: 'y = x' };
    if (/^x-?axis$/.test(t)) return { y: 0, name: 'the x-axis' }; if (/^y-?axis$/.test(t)) return { x: 0, name: 'the y-axis' };
    const m = t.match(/^([xy])=(-?\d+)$/); return m ? { [m[1]]: +m[2], name: `${m[1]} = ${n1(+m[2])}` } : { x: 0, name: 'the y-axis' };
  }
  function move(p, s) {
    const [x, y] = p;
    if (s.mv === 'slide') return [x + s.dx, y + s.dy];
    if (s.mv === 'flip') { const L = lineOf(s.line); return L.d ? [y, x] : L.x != null ? [2 * L.x - x, y] : [x, 2 * L.y - y]; }
    const [a, b] = s.about, u = x - a, v = y - b; return s.deg === 180 ? [a - u, b - v] : (s.deg === 90) === (s.dir === 'cw') ? [a + v, b - u] : [a - v, b + u];
  }
  function parse(c) {
    c = c || {}; const pts = (Array.isArray(c.pts) ? c.pts : []).filter(p => Array.isArray(p) && isFinite(+p[0]) && isFinite(+p[1])).map((p, i) => [int(p[0]), int(p[1]), p[2] === '' ? '' : p[2] || 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i % 26], ...(p[3] ? [p[3]] : [])]);
    const mv = ['slide', 'flip', 'turn'].includes(c.mv) && pts.length ? c.mv : '';
    const s = { pts, mv, dx: int(c.dx), dy: int(c.dy), line: c.line || 'y-axis', deg: [90, 180, 270].includes(+c.deg) ? +c.deg : 90, dir: c.dir === 'ccw' ? 'ccw' : 'cw', about: Array.isArray(c.about) ? c.about.map(int) : [0, 0], ask: c.ask || '', plain: !!c.plain, sh: 0, all: false, im: null, free: !pts.length && !c.do, len: 0, wd: c.wd || '', fin: c.fin || null, in: +c.in || 0, on: c.on || null, up: c.up !== false, shape: c.shape || '', first: c.first || '', given: !!c.given, do: Array.isArray(c.do) ? c.do : null, D: null, F: null, LS: null };
    const all = pts.concat(Array.isArray(c.on) ? c.on : [], Array.isArray(c.do) ? c.do.flatMap(d => (d.pts || []).map(q => [int(q[0]), int(q[1])])) : [], mv ? pts.map(p => move(p, s)) : []).flatMap(p => [Math.abs(p[0]), Math.abs(p[1])]); s.N = Math.min(20, Math.max(5, +c.max || 0, ...all)); if (s.plain) s.N = Math.max(6, s.N); else if (all.length && Math.max(...all) === s.N) s.N++;   // room for the names
    return s;
  }
  const img = s => s.pts.map(p => [...move(p, s), p[3] || (p[2] && p[2] + '′')]);
  const go2 = (dx, dy) => [dx ? `${sq(Math.abs(dx))} ${dx > 0 ? 'right' : 'left'}` : '', dy ? `${sq(Math.abs(dy))} ${dy > 0 ? 'up' : 'down'}` : ''].filter(Boolean);
  const quad = p => !p[0] && !p[1] ? 'the origin' : !p[0] ? 'the y-axis' : !p[1] ? 'the x-axis' : 'Quadrant ' + (p[0] > 0 ? (p[1] > 0 ? 'I' : 'IV') : p[1] > 0 ? 'II' : 'III');
  const turnW = s => s.deg === 180 ? 'a half turn' : `a quarter turn ${s.dir === 'cw' ? 'clockwise' : 'counterclockwise'}`;
  const rule = s => s.mv === 'slide' ? `slide ${go2(s.dx, s.dy).join(' and ')}` : s.mv === 'flip' ? (s.plain ? `flip ${lineOf(s.line).y != null ? 'up and down' : 'left to right'}` : `flip over ${lineOf(s.line).name}`) : s.plain ? turnW(s) : `${s.deg}° turn${s.deg === 180 ? '' : s.dir === 'cw' ? ' clockwise' : ' counterclockwise'} about ${P(s.about)}`;

  /* ---------------- Show me */
  const B = x => `<b>${esc(x)}</b>`, A = SM.a, go = o => S => Object.assign(S, o);
  const fresh = (q, svg) => { const d = [...svg.querySelectorAll('.qg-d')], n = [...svg.querySelectorAll('.qg-n')]; if (d.length) q.draw(d, { gap: 420 }); if (n.length) q.appear(n, { gap: Math.min(320, 1800 / n.length) }); };
  // Grade 5 words and the asks of the lessons on 4 quadrants, translations and reflections. A step's picture is a list of parts
  // in grid numbers (S.D), its points' list is S.LS and the squares shown are S.F: the same for every ask.
  const NEW = /^(quad|plot|read|corner|square|which)$/, isNew = s => !!(s.do || s.wd === 'math' && (s.mv === 'flip' || s.mv === 'slide') && s.ask !== 'name' || NEW.test(s.ask));
  const mk = t => esc(String(t)).replace(/\{(.*?)\}/g, (m, x) => SM.y(x)).replace(/\|(.*?)\|/g, (m, x) => SM.o(x)).replace(/~(.*?)~/g, (m, x) => SM.g(x)).replace(/\[(.*?)\]/g, (m, x) => A(x));
  const QN = ['1st', '2nd', '3rd', '4th'], qi = p => !p[0] || !p[1] ? 0 : p[0] > 0 ? (p[1] > 0 ? 1 : 4) : p[1] > 0 ? 2 : 3, lst = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const sum = (a, d) => `${n1(a)} ${d < 0 ? '−' : '+'} ${Math.abs(d)} = `, side = (v, pos, neg) => v > 0 ? pos : neg, nam = p => (p[2] ? p[2] + ' ' : '') + P(p);
  function plan2(s) {
    const p0 = s.pts[0], fin = s.fin || {}, st = [], all = [], M = (o => Object.assign({ n: 1 }, o)), old = D => D.map(e => Object.assign({}, e, { n: 0 }));
    let F, eqL = '', eqA = '', hint = 'Across first, then up or down.';
    const add = (say, D, o) => { st.push(Object.assign({ say: mk(say), D, LS: (o || {}).LS || null, try: (o || {}).try }, {})); };
    const tapIt = (ask, want, h) => ({ move: true, ask, start: S => { S.tp = []; S.tn = want.length; }, check: S => { const bad = S.tp.find(p => !want.some(q => q[0] === p[0] && q[1] === p[1])); return bad ? `You put a point at ${P(bad)}. ${h}` : S.tp.length === want.length || (S.tp.length ? `Put ${want.length - S.tp.length} more.` : 'Tap the grid.'); } });
    const pt = (p, c, o) => Object.assign({ t: 'pt', p, c: c || 'b' }, o), seg = (a, b, c, o) => Object.assign({ t: 'seg', a, b, c: c || 'o' }, o), poly = (L, c, o) => Object.assign({ t: 'poly', L, c: c || 'b' }, o), mir = (L, o) => Object.assign({ t: 'mir', L }, o);
    const last = (say, why, echo, D, o) => { const e = fin.say != null ? fin : { say }; st.push(Object.assign({ say: mk(e.say) + SM.end(esc(e.why || why), esc(e.echo || echo)), D, LS: (o || {}).LS || null, try: (o || {}).try === undefined ? false : fin.say != null && !(o || {}).keep ? false : o.try })); };
    const range = (L, m) => { const xs = L.map(p => p[0]).concat(-1, 1), ys = L.map(p => p[1]).concat(-1, 1); return [Math.min(...xs) - m, Math.max(...xs) + m, Math.min(...ys) - m, Math.max(...ys) + m]; };
    const pick = (right, wrong) => [right, ...wrong].filter((v, i, a) => a.indexOf(v) === i).sort().join('|') + ':' + right;
    // one flip or slide, in the lesson's words
    if (s.do) {
      let prev = null; const Z = s.do.map(d => { const pts = d.pts ? d.pts.map(p => [int(p[0]), int(p[1]), p[2] || '', ...(p[3] ? [p[3]] : [])]) : prev.map(p => [p[0], p[1], p[2].replace('′', ''), p[2] && p[2] + '′']), z = Object.assign({}, s, { mv: d.mv, dx: int(d.dx), dy: int(d.dy), line: d.line || 'y-axis', pts }), I = img(z); prev = I; return { d, z, pts, I, L: lineOf(z.line) }; });
      F = range(Z.flatMap(o => o.pts.concat(o.I)), 1);
      const one1 = (p, c, o) => pt([p[0], p[1], P(p)], c, Object.assign({ up: 1 }, o)), sh = (L, c, o) => L.length > 1 ? [poly(L, c, o), ...(o && o.l ? [{ t: 'tag', p: [L.reduce((a, p) => a + p[0], 0) / L.length, L.reduce((a, p) => a + p[1], 0) / L.length], l: o.l, c }] : L.map(p => pt(p, c, { n: o && o.n })))] : [one1(L[0], c, { n: o && o.n })];
      const base = s.given ? Z.flatMap(o => sh(o.I, 'o', { l: o.d.to || '' })) : [], from = o => sh(o.pts, 'b', { l: o.d.from || '' });
      const LS = o => o.d.to || o.pts.length === 1 ? null : o.pts.map((p, i) => [p, o.I[i]]);
      if (s.first) add(s.first, base.concat(from(Z[0])), { LS: s.given || Z.every(o => o.pts.length === 1) ? null : Z[0].pts.map(p => [p, null]), try: false });
      Z.forEach(o => { const f = o.d.mv === 'flip', q = o.pts[0], r = o.I[0], one = o.pts.length === 1, ch = o.L.x != null ? 'x changes sign' : 'y changes sign';
        const say = o.d.say || (f ? `Reflect ${one ? `{${nam(q)}}` : 'the shape'} in ${o.L.name}: ${ch}. ${one ? `It goes to |${P(r)}|.` : `The first vertex goes to |${P(r)}|.`}` : `Slide it ${go2(o.z.dx, o.z.dy).join(' and ')}.`);
        const way = f ? [mir(o.L, { n: 1 })].concat(s.given ? [] : [seg(q, r, 'k', { n: 1, thin: 1 })]) : [seg(q, [r[0], q[1]], 'k', { n: 1, lab: Math.abs(o.z.dx) || '' }), seg([r[0], q[1]], r, 'k', { n: 1, lab: Math.abs(o.z.dy) || '' })].filter(e => e.a[0] !== e.b[0] || e.a[1] !== e.b[1]);
        add(say, base.filter(x => !(s.given && x.t === 'poly' && x.L[0][0] === r[0] && x.L[0][1] === r[1])).concat(from(o), way, s.given ? sh(o.I, o.d.ok ? 'g' : 'x', { l: o.d.to || '', n: 1, dash: 1 }) : sh(o.I, 'o', { n: 1, dash: 1 })), { LS: LS(o), try: o.d.try || (o.I.length <= 4 && !s.given ? tapIt(f ? `Reflect ${one ? B(nam(q)) : 'every vertex'} in ${B(o.L.name)}. Tap where ${one ? 'it lands' : 'each one lands'}.` : `Slide ${one ? B(nam(q)) : 'every vertex'} ${esc(go2(o.z.dx, o.z.dy).join(' and '))}. Tap where ${one ? 'it lands' : 'each one lands'}.`, o.I, 'Count the squares again.') : undefined) }); });
      const e = Z[Z.length - 1], crowd = Z.length > 2 && Z.every(o => o.pts.length === 1), ends = s.given ? Z.flatMap(o => sh(o.I, o.d.ok ? 'g' : 'x', { l: o.d.to || '' })).concat(from(Z[0])) : crowd ? Z.flatMap(o => [pt([...o.pts[0].slice(0, 2), '']), pt([...o.I[0].slice(0, 2), ''], 'o')]) : Z.flatMap((o, i) => (i && !o.d.pts ? [] : from(o)).concat(sh(o.I, 'o', { dash: 1 })));
      last(`The new vertices are ${lst(e.I.map(p => `[${P(p)}]`))}.`, 'Do one move at a time.', 'One move. / Then the next move.', ends, { LS: s.given ? null : crowd ? Z.map(o => [o.pts[0], o.I[0]]) : LS(e) }); eqL = s.given ? 'Translations' : 'The moves'; hint = 'Do one move at a time.';
    } else if (s.mv) {
      const I = img(s), i0 = I[0], one = s.pts.length === 1, flip = s.mv === 'flip', L = lineOf(s.line), acr = L.x == null, who = p0[2] ? p0[2] : 'The point', to = i0[2] && i0[2] !== p0[2] + '′' ? `${i0[2]} is at` : 'The new point is';
      F = range(s.pts.concat(I, flip ? [[L.x || 0, L.y || 0]] : []), 1); if (L.d && flip) return null;
      const num1 = (p, c) => pt([p[0], p[1], nam([p[0], p[1], String(p[2] || '').replace('′', '')])], c, { up: 1 }), blue = one ? [num1(p0, 'b')] : [poly(s.pts), ...s.pts.map(p => pt(p))], LS0 = s.pts.map(p => [p, null]), LS1 = one ? null : s.pts.map((p, i) => [p, i ? null : i0]), LSn = s.pts.map((p, i) => [p, I[i]]), oth = [[i0[0], -i0[1]], [-i0[0], i0[1]], [-i0[0], -i0[1]]].map(P);
      eqL = one ? 'New point =' : flip ? `Reflect in ${L.name}` : 'Translate ' + go2(s.dx, s.dy).join(' and '); eqA = one ? P(i0) : ''; hint = flip ? 'Count the squares to the mirror.' : 'Move one vertex first.';
      const join = (why, echo, w1) => { add(`Do the same for every vertex. ${w1}`, [...(flip ? [mir(L)] : []), ...blue, ...I.map(p => pt(p, 'o', { n: 1 }))], { LS: LSn, try: I.length > 5 ? undefined : tapIt(`Now the other vertices. Tap where each one lands.`, I.slice(1), 'Move one vertex at a time.') });
        last(`Join them. The new vertices are ${lst(I.map(p => `[${P(p)}]`))}.`, why, echo, [...(flip ? [mir(L)] : []), ...blue, poly(I, 'o', { n: 1, dash: 1 }), ...I.map(p => pt(p, 'o'))], { LS: LSn }); };
      if (flip) {
        const d = acr ? L.y - p0[1] : L.x - p0[0], v = Math.abs(d), mid = acr ? [p0[0], L.y] : [L.x, p0[1]], w = acr ? (d < 0 ? 'above' : 'below') : d < 0 ? 'right of' : 'left of', ax = L.name.includes('axis'), z = acr ? 'y' : 'x', k = acr ? 'x' : 'y';
        const why = ax ? `In ${L.name}, ${z} changes sign. ${k} stays the same.` : 'Same distance, on the other side.', echo = ax ? `${z} changes sign. / ${k} stays the same.` : 'Same distance. / Other side of the mirror.';
        if (!v) return null;
        add(`The mirror is {${L.name}}. It goes ${acr ? 'across' : 'up and down'}, so ${one ? 'the point moves' : 'the shape flips'} ${acr ? 'up or down' : 'left or right'}.`, [mir(L, { n: 1 }), ...blue], { LS: one ? null : LS0, try: { ask: `The mirror is ${B(L.name)}. It goes [[across|up and down:${acr ? 'across' : 'up and down'}]].` } });
        if (one) {
          add(`${who === 'The point' ? `{${P(p0)}}` : `${who} {${P(p0)}}`} is |${sq(v)}| ${w} the mirror.`, [mir(L), ...blue, seg(p0, mid, 'k', { n: 1, lab: v })], { try: { ask: `Count from ${esc(nam(p0))} to the mirror: [[${v}]] squares.` } });
          add(`Now go ~${sq(v)}~ past the mirror, on the other side.`, [mir(L), ...blue, seg(p0, mid, 'k', { lab: v }), seg(mid, i0, 'o', { n: 1, lab: v }), pt([i0[0], i0[1], p0[3] || ''], 'o', { n: 1 })], { try: tapIt(`Go the same number of squares past the mirror. Tap where ${esc(p0[2] || 'the point')} lands.`, [i0], 'Count the squares to the mirror. Go the same number past it.') });
          last(`${to} [${P(i0)}].`, why, echo, [mir(L), ...blue, num1([i0[0], i0[1], p0[3]], 'o')], { LS: LS1, try: { ask: `The new point is [[${pick(P(i0), oth)}]].`, hint: `Which number changes sign?` } });
        } else {
          add(`Start with 1 vertex: {${P(p0)}}. It is ${sq(v)} from the mirror. Go |${sq(v)}| past it: |${P(i0)}|.`, [mir(L), ...blue, seg(p0, mid, 'k', { n: 1, lab: v }), seg(mid, i0, 'o', { n: 1, lab: v }), pt(i0, 'o', { n: 1 })], { LS: LS1, try: tapIt(`Reflect the vertex ${B(P(p0))}. Tap where it lands.`, [i0], 'Count the squares to the mirror. Go the same number past it.') });
          join(why, echo, ax ? `${z} changes sign. ${k} stays the same.` : 'Same distance, on the other side.');
        }
      } else {
        const mid = [i0[0], p0[1]], X1 = s.dx ? `x: ${sum(p0[0], s.dx)}|${n1(i0[0])}|.` : `x stays ${n1(p0[0])}.`, Y1 = s.dy ? `y: ${sum(p0[1], s.dy)}~${n1(i0[1])}~.` : `y stays ~${n1(p0[1])}~.`, G = go2(s.dx, s.dy), a = seg(p0, mid, 'o', { n: 1, lab: Math.abs(s.dx) }), b = seg(mid, i0, 'g', { n: 1, lab: Math.abs(s.dy) }), ways = [s.dx && a, s.dy && b].filter(Boolean);
        const why = 'Left and right change x. Up and down change y.', echo = 'Left and right: x. / Up and down: y.', num = (v, o) => `[[${pick(n1(v), o.map(n1))}]]`;
        if (one) {
          add(`Start at {${P(p0)}}. ${s.dx ? `Go ${go2(s.dx, 0)[0]}. ` : ''}${X1}`, [...blue, ...(s.dx ? [a] : [])], { try: s.dx ? { ask: `Start at ${B(P(p0))}. Go ${esc(go2(s.dx, 0)[0])}. x: ${esc(sum(p0[0], s.dx))}${num(i0[0], [p0[0] - s.dx, -i0[0]])}.`, hint: 'Count on the grid. Go past 0.' } : false });
          add(`${s.dy ? `Go ${go2(0, s.dy)[0]}. ` : 'Do not go up or down. '}${Y1}`, [...blue, ...(s.dx ? [Object.assign({}, a, { n: 0 })] : []), ...(s.dy ? [b] : []), pt([i0[0], i0[1], ''], 'o', { n: 1 })], { try: tapIt(s.dy ? `Now go ${B(go2(0, s.dy)[0])}. Tap where it lands.` : 'Tap where it lands.', [i0], 'Count each square again.') });
          last(`${to} [${P(i0)}].`, why, echo, [...blue, ...old(ways), num1([i0[0], i0[1], p0[3]], 'o')], { LS: LS1, try: { ask: `The new point is [[${pick(P(i0), oth)}]].`, hint: 'x first, then y.' } });
        } else {
          add(`Translate means slide: no turn, no flip. Every vertex goes {${G.join('} and {')}}.`, blue, { LS: LS0 });
          add(`Start with 1 vertex: {${P(p0)}}. ${X1} ${Y1}`, [...blue, ...ways, pt(i0, 'o', { n: 1 })], { LS: LS1, try: tapIt(`Move the vertex ${B(P(p0))}: ${B(G.join(', then '))}. Tap where it lands.`, [i0], 'Count each square again.') });
          join(why, echo, `Go ${G.join(' and ')}.`);
        }
      }
    } else if (s.ask === 'quad' || s.ask === 'plot') {
      const N = s.N; F = [-N, N, -N, N]; const o = pt([0, 0, ''], 'r'), gx = p => p[0] ? `${Math.abs(p[0])} ${side(p[0], 'right', 'left')}` : 'stay at 0', gy = p => p[1] ? `${Math.abs(p[1])} ${side(p[1], 'up', 'down')}` : 'stay there', w = (p, n) => [p[0] && seg([0, 0], [p[0], 0], 'o', { n, lab: Math.abs(p[0]) }), n !== 2 && p[1] && seg([p[0], 0], [p[0], p[1]], 'g', { n, lab: Math.abs(p[1]) })].filter(Boolean), rest = s.pts.slice(1), gg = t => /^\d/.test(t) ? 'go ' + t : t;
      add(`${p0[2] ? p0[2] + ' {' + P(p0) + '}' : `The point is {${P(p0)}}`}. Start at 0. The first number is ${n1(p0[0])}: |${gg(gx(p0))}|.`, [o, ...w(p0, 2)], { try: { ask: `Start at 0. The first number is ${B(n1(p0[0]))}. Go ${p0[0] ? `[[${Math.abs(p0[0])}]] [[left|right:${side(p0[0], 'right', 'left')}]]` : '[[nowhere|right:nowhere]]'}.` } });
      add(`The second number is ${n1(p0[1])}: ~${gg(gy(p0))}~. Put the point.`, [o, ...w(p0, 0).slice(0, p0[0] ? 1 : 0), ...w(p0, 1).slice(p0[0] ? 1 : 0), pt(p0, 'b', { n: 1 })], { try: tapIt(`Now the second number: ${B(n1(p0[1]))}. Tap the place for ${B(nam(p0))}.`, [p0], 'Across first, then up or down.') });
      if (s.ask === 'quad') { const q = qi(p0); if (!q) return null; const d = `${side(p0[0], 'Right', 'Left')} and ${side(p0[1], 'up', 'down')}`; last(`${d} is the [${QN[q - 1]} quadrant].`, `x is ${side(p0[0], 'positive', 'negative')}. y is ${side(p0[1], 'positive', 'negative')}.`, `${d}: / the ${QN[q - 1]} quadrant.`, [{ t: 'quad', q }, pt([p0[0], p0[1], nam(p0)], 'b', { up: 1 })], { keep: 1, try: { ask: `${d} is the [[1st|2nd|3rd|4th:${QN[q - 1]}]] quadrant.`, hint: 'Count the quadrants from the top right, round to the left.' } }); eqL = `${P(p0)} is in the`; eqA = QN[q - 1] + ' quadrant'; }
      else {
        if (rest.length === 1) { const q = rest[0]; add(`${q[2]} {${P(q)}}: start at 0 again. ${gg(gx(q))[0].toUpperCase() + gg(gx(q)).slice(1)}, then ${gg(gy(q))}.`, [o, pt(p0), ...w(q, 1), pt(q, 'b', { n: 1 })], { try: tapIt(`Tap the place for ${B(nam(q))}.`, rest, 'Start at 0. Across first, then up or down.') }); }
        else if (rest.length) add(`Do the same for ${lst(rest.map(p => p[2]))}. Start at 0 each time.`, s.pts.map((p, i) => pt(p, 'b', { n: i ? 1 : 0 })), { LS: s.pts.map(p => [p, null]), try: tapIt(`Tap the places for ${B(lst(rest.map(nam)))}.`, rest, 'Start at 0. Across first, then up or down.') });
        if (s.shape && s.pts.length === 4) { const a = Math.abs(s.pts[1][0] - p0[0]) || Math.abs(s.pts[1][1] - p0[1]), b = Math.abs(s.pts[2][1] - s.pts[1][1]) || Math.abs(s.pts[2][0] - s.pts[1][0]), Dn = [poly(s.pts, 'b', { n: 1 }), ...s.pts.map(p => pt(p))], lab = [seg(s.pts[0], s.pts[1], 'o', { n: 1, lab: a }), seg(s.pts[1], s.pts[2], 'g', { n: 1, lab: b })];
          add(`Join them in order: ${s.pts.map(p => p[2]).join(', ')} and back to ${p0[2]}. The sides are |${a}| and ~${b}~ squares long.`, Dn.concat(lab), { try: { ask: `Join them in order. Count the sides: [[${a}]] squares and [[${b}]] squares.` } });
          last(`It has 4 right angles. It is a [${s.shape}].`, a === b ? 'All 4 sides are equal.' : `The sides are ${a} and ${b}, so it is not a square.`, `4 right angles. / It is a ${s.shape}.`, [...old(Dn), ...old(lab)], { keep: 1, try: { ask: `It has 4 right angles. The sides are ${a} and ${b}. It is a [[rectangle|square|triangle:${s.shape}]].` } }); eqL = 'The shape is a'; eqA = s.shape; }
        else { const z = p => `${p[2]} is [${p[0] ? gx(p) : 'on the y-axis'}, ${gy(p)}]`; last(`${s.pts.map(z).join('. ')}.`, 'The first number is across. The second is up or down.', 'Across first. / Then up or down.', s.pts.map(p => pt(p)), { LS: s.pts.map(p => [p, null]) }); eqL = 'Plot ' + lst(s.pts.map(nam)); }
      }
    } else if (s.ask === 'read') {
      const N = s.N, [x, y] = p0, o = pt([0, 0, ''], 'r'), E = pt([x, y, p0[2]]), n = p0[2] || 'the point'; F = [-N, N, -N, N]; if (!x || !y) return null;
      const a = seg([0, 0], [x, 0], 'o', { n: 1, lab: Math.abs(x) }), b = seg([x, 0], [x, y], 'g', { n: 1, lab: Math.abs(y) });
      add(`Find ${n}. Start at 0.`, [o, E], { try: false });
      add(`Go across until you are in line with ${n}: |${Math.abs(x)} ${side(x, 'right', 'left')}|. The first number is |${n1(x)}|.`, [o, E, a], { try: { ask: `Go across to ${esc(n)}: ${Math.abs(x)} ${side(x, 'right', 'left')}. The first number is [[${pick(n1(x), [n1(-x), n1(y)])}]].`, hint: 'Left of 0 is negative.' } });
      add(`Now go to ${n}: ~${Math.abs(y)} ${side(y, 'up', 'down')}~. The second number is ~${n1(y)}~.`, [o, E, Object.assign({}, a, { n: 0 }), b], { try: { ask: `Now go to ${esc(n)}: ${Math.abs(y)} ${side(y, 'up', 'down')}. The second number is [[${pick(n1(y), [n1(-y), n1(x)])}]].`, hint: 'Down from 0 is negative.' } });
      last(`${n} is at [${P(p0)}].`, 'Always read x first, then y.', 'Across first. / Then up or down.', old([E, a, b]), { try: { ask: `${esc(n)} is at [[${pick(P(p0), [P([y, x]), P([-x, y]), P([x, -y])])}]].` } }); eqL = `${n} is at`; eqA = P(p0);
    } else if (s.ask === 'corner') {
      const [a, b, c] = s.pts; if (!c || a[1] !== b[1] || b[0] !== c[0]) return null; const d = [a[0], c[1], 'D'], R = [a, b, c, d], two = poly([a, b, c], 'b', { open: 1 }), three = [a, b, c].map(p => pt(p, 'b', { of: R })), dn = c[1] < a[1] ? 'below' : 'above'; F = range(R, 1);
      const v = seg(a, [a[0], c[1]], 'o', { n: 1, dash: 1 }), h = seg(c, d, 'g', { n: 1, dash: 1 }), D = pt(d, 'o', { of: R });
      add(`Put {${lst([a, b, c].map(p => p[2]))}} on the grid. Join them. These are 2 sides of the rectangle.`, [M(two), ...three], { LS: [a, b, c].map(p => [p, null]), try: false });
      add(`D is straight ${dn} ${a[2]}. So D has the same x as ${a[2]}: |${n1(a[0])}|.`, [two, ...three, v], { LS: [a, b, c].map(p => [p, null]), try: { ask: `D is straight ${dn} ${B(nam(a))}. The x of D is [[${pick(n1(a[0]), [n1(c[0]), n1(c[1])])}]].`, hint: `Look at the first number of ${a[2]}.` } });
      add(`D is level with ${c[2]}. So D has the same y as ${c[2]}: ~${n1(c[1])}~.`, [two, ...three, Object.assign({}, v, { n: 0 }), h, M(pt([d[0], d[1], 'D'], 'o', { of: R }))], { LS: [a, b, c].map(p => [p, null]), try: tapIt(`D is level with ${B(nam(c))}. Tap the place for D.`, [d], `In line with ${a[2]}, and level with ${c[2]}.`) });
      last(`D is at [${P(d)}].`, `x comes from ${a[2]}. y comes from ${c[2]}.`, `x from ${a[2]}. / y from ${c[2]}.`, [poly(R, 'b', { n: 1 }), ...three, D], { LS: R.map(p => [p, null]), try: { ask: `D is at [[${pick(P(d), [P([d[1], d[0]]), P(c), P([-d[0], d[1]])])}]].` } }); eqL = 'D ='; eqA = P(d); hint = `D is in line with ${a[2]} and level with ${c[2]}.`;
    } else if (s.ask === 'square') {
      const [a, b] = s.pts; if (!b || a[1] !== b[1]) return null; const n = Math.abs(a[0] - b[0]), k = s.up ? n : -n, u = s.up ? 'up' : 'down', c = [b[0], b[1] + k, 'C'], d = [a[0], a[1] + k, 'D'], R = [a, b, c, d], over = a[0] * b[0] < 0, ab = [pt(a, 'b', { of: R }), pt(b, 'b', { of: R })], bot = seg(a, b, 'b', { lab: n }); F = range(R, 1);
      add(`Find the side first. ${over ? `Count to 0: ${Math.abs(a[0])}. Then past 0: ${Math.abs(b[0])}. ${Math.abs(a[0])} + ${Math.abs(b[0])} = ` : 'Count the squares: '}{${n}}.`, [M(bot), ...ab], { try: { ask: `Count the squares from ${esc(nam(a))} to ${esc(nam(b))}: [[${n}]].`, hint: 'Count to 0, then past 0.' } });
      add(`A square has equal sides. Go ${n} ${u} from ${b[2]}: ${sum(b[1], k)}|${n1(c[1])}|. So |${P(c)}|.`, [bot, ...ab, seg(b, c, 'o', { n: 1, lab: n }), pt([c[0], c[1], ''], 'o', { n: 1 })], { try: tapIt(`A square has equal sides. Go ${n} ${u} from ${B(nam(b))}. Tap the place.`, [c], 'Count each square again.') });
      add(`Go ${n} ${u} from ${a[2]}: ${sum(a[1], k)}~${n1(d[1])}~. So ~${P(d)}~.`, [bot, ...ab, seg(b, c, 'o', { lab: n }), pt([c[0], c[1], ''], 'o'), seg(a, d, 'g', { n: 1, lab: n }), pt([d[0], d[1], ''], 'g', { n: 1 })], { try: tapIt(`Go ${n} ${u} from ${B(nam(a))}. Tap the place.`, [d], 'Count each square again.') });
      last(`The other 2 vertices are [${P(c)}] and [${P(d)}].`, `All 4 sides are ${n}. x stays the same when we go ${u}.`, `Find the side first. / Then go ${n} ${u}.`, [poly(R, 'b', { n: 1 }), ...ab, pt([c[0], c[1], P(c)], 'o', { up: 1 }), pt([d[0], d[1], P(d)], 'o', { up: 1 })]); eqL = 'The other 2 ='; eqA = `${P(c)}, ${P(d)}`; hint = 'Find the length of the side first.';
    } else if (s.ask === 'which') {
      const nl = p => [p[0], p[1], P(p)], N = s.N, on = s.on && s.on.map(p => [int(p[0]), int(p[1])]), hz = on && on[0][1] === on[1][1], v = on && (hz ? on[0][1] : on[0][0]), ok = p => on ? p[hz ? 1 : 0] === v : qi(p) === s.in, W = s.pts.filter(ok), X = s.pts.filter(p => !ok(p)); if (!W.length || on && !hz && on[0][0] !== on[1][0]) return null;
      F = [-N, N, -N, N]; const ln = on && { t: 'line', L: hz ? { y: v } : { x: v } }, q = s.in, d = on ? '' : `${q === 1 || q === 4 ? 'right' : 'left'} and ${q < 3 ? 'up' : 'down'}`, k = hz ? 'y' : 'x', bg = on ? [ln] : [{ t: 'quad', q }];
      if (on) add(`Plot {${P(on[0])}} and {${P(on[1])}}. The line goes ${hz ? 'straight across' : 'straight up and down'}.`, [M(ln), ...on.map(p => pt([p[0], p[1], ''], 'b', { n: 1 }))], { try: { ask: `${B(P(on[0]))} and ${B(P(on[1]))} make a line. Which number is the same? [[x|y:${k}]]` } }); else add(`The ${QN[q - 1]} quadrant is {${d}} from 0.`, [M(bg[0]), pt([0, 0, ''], 'r')], { try: { ask: `The ${QN[q - 1]} quadrant is [[right|left:${d.split(' ')[0]}]] and [[up|down:${d.split(' ')[2]}]] from 0.` } });
      if (X.length) add(on ? `Look at the ${hz ? 'second' : 'first'} number. On this line |${k} is always ${n1(v)}|.` : `So x is |${q === 1 || q === 4 ? 'positive' : 'negative'}| and y is ~${q < 3 ? 'positive' : 'negative'}~. Plot every point and look.`, [...bg, ...s.pts.map(p => pt(nl(p), 'k', { n: 1, up: 1 }))], { try: tapIt(`Tap the places for ${B(lst(s.pts.map(P)))}.`, s.pts, 'Across first, then up or down.') });
      else add(`Read each point: ${s.pts.map(P).join(', ')}. ${k} is |${n1(v)}| every time. ${hz ? 'x' : 'y'} changes.`, [...bg, ...s.pts.map(p => pt(nl(p), 'b', { n: 1, up: 1 }))], { try: { ask: `Read each point: ${s.pts.map(P).join(', ')}. Which number stays the same? [[x|y:${k}]]` } });
      last(`Circle ${lst(W.map(p => `[${P(p)}]`))}.`, on ? `${k} is ${n1(v)} at every point on the line.` : `Only these are ${d}.`, on ? `Across: y stays the same.`.replace('Across: y', hz ? 'Across: y' : 'Up and down: x') : `${QN[q - 1]} quadrant: / ${d}.`, [...bg, ...X.map(p => pt(nl(p), 'x', { up: 1 })), ...W.map(p => pt(nl(p), 'b', { up: 1, ring: X.length ? 1 : 0 }))]); eqL = 'Circle'; eqA = W.map(P).join(' and ');
    }
    if (!st.length) return null; if (fin.eq) { eqL = fin.eq[0]; eqA = fin.eq[1]; }
    return { kind: s.do ? 'moves' : s.mv ? (s.mv === 'flip' ? 'reflect' : 'translate') : s.ask, hint, eq: d => `<span class="eq-op">${esc(eqL)}</span>${eqA ? SM.box(esc(eqA), d) : ''}`, end: { D: st[st.length - 1].D, LS: st[st.length - 1].LS, F }, steps: st.map(x => ({ say: x.say, run: go({ D: x.D, LS: x.LS, F, tp: null }), mo: fresh, try: x.try })) };
  }
  function plan(s) {
    if (isNew(s)) return plan2(s);
    const p0 = s.pts[0], I = img(s), i0 = I[0], many = s.pts.length > 1;
    // Try it: the student taps the points (S.tp); a wrong one is read back, never the right one
    const tapIt = (ask, want, hint) => ({ move: true, ask, start: S => { S.tp = []; S.tn = want.length; }, check: S => { const bad = S.tp.find(p => !want.some(q => q[0] === p[0] && q[1] === p[1])); return bad ? `${s.plain ? 'One point is not in the right place.' : `You put a point at ${P(bad)}.`} ${hint}` : S.tp.length === want.length || (S.tp.length ? `Put ${want.length - S.tp.length} more.` : 'Tap the grid.'); } });
    if (!s.mv && s.ask === 'length' && many) {
      const seg = q => { const d = q[0] === p0[0] ? 1 : 0, a = p0[d], b = q[d], n = Math.abs(a - b), over = a * b < 0; return { q, d, n, over, a: Math.abs(a), b: Math.abs(b) }; }, L = s.pts.slice(1, 3).map(seg); if (L.some(e => !e.n)) return null;
      const steps = [{ say: `Plot ${s.pts.slice(0, 3).map(p => B(P(p))).join(' and ')}. Join them with a straight line.`, run: go({ sh: 1 }), mo: fresh }];
      L.forEach((e, i) => { const last = i === L.length - 1 && L.length === 1; steps.push({ say: (e.over ? `Count the squares to 0: ${B(String(e.a))}. Then count on from 0: ${B(String(e.b))}.` : `Count the squares between ${esc(P(p0))} and ${esc(P(e.q))}.`), run: go({ sh: 2, len: i + 1 }), mo: fresh, try: { ask: e.over ? `Count the squares from ${esc(P(p0))} to 0: [[${e.a}]]. Then from 0 to ${esc(P(e.q))}: [[${e.b}]].` : `Count the squares between ${esc(P(p0))} and ${esc(P(e.q))}: [[${e.n}]].`, hint: 'Count the squares, not the lines.' } });
        const end = `${e.over ? `${e.a} + ${e.b} = ` : 'It is '}${last ? A(e.n + ' units') : B(e.n + ' units')}.`; if (last) steps.push({ say: end + SM.end(e.over ? 'The line crosses 0, so add the two parts.' : 'Both points are on the same side of 0.', `Count the squares. / The line is ${e.n} units.`), run: go({ sh: 3, len: 1 }), try: e.over ? undefined : false }); else steps[steps.length - 1].say += ' ' + end; });
      if (L.length === 2) { const k = L[0].n < L[1].n ? L[0] : L[1]; steps.push({ say: `The shorter one is ${A(k.n + ' units')}, to ${esc(P(k.q))}.` + SM.end('Fewer squares is closer.', `Count both lines. / ${k.n} is closer.`), run: go({ sh: 3, len: 2 }), try: { ask: `Which point is closer? [[${esc(P(L[0].q))}|${esc(P(L[1].q))}:${esc(P(k.q))}]]` } }); }
      return { kind: 'length', eq: d => L.length === 1 ? `<span class="eq-op">Length =</span>${SM.box(L[0].n + ' units', d)}` : '', hint: 'Count the squares, not the lines.', steps };
    }
    if (!s.mv) {
      const [x, y] = p0, q = quad(p0), rest = s.pts.slice(1), on = /axis|origin/.test(q);
      const steps = [
        { say: `Start at (0, 0). First number ${B(n1(x))}: ${x ? `go ${esc(go2(x, 0)[0].replace(/ squares?/, ''))}` : 'do not go left or right'}.`, run: go({ sh: 1, len: 0 }), mo: fresh },
        { say: `Second number ${B(n1(y))}: ${y ? `go ${esc(go2(0, y)[0].replace(/ squares?/, ''))}` : 'do not go up or down'}. Put point ${esc(p0[2])}.`, run: go({ sh: 2, len: 0 }), mo: fresh, try: tapIt(`Now the second number: ${B(n1(y))}. Tap the place for ${B(p0[2] + ' ' + P(p0))}.`, [p0], 'Across first, then up or down.') },
        many && { say: `Do the same for ${esc(rest.map(p => p[2]).join(', '))}. Across first, then up or down.`, run: go({ sh: 3, len: 0 }), mo: fresh, try: rest.length > 4 ? undefined : tapIt(`Tap the place for ${esc(rest.map(p => p[2] + ' ' + P(p)).join(', '))}.`, rest, 'Across first, then up or down.') },
        { say: `${B(p0[2] + ' ' + P(p0))} is ${on ? 'on' : 'in'} ${A(q)}.` + SM.end(on ? 'One number is 0, so the point is on a line, not in a quadrant.' : `${x > 0 ? 'Right' : 'Left'} and ${y > 0 ? 'up' : 'down'} is ${q}.`, 'Across first. / Then up or down.'), run: go({ sh: 4, len: 0 }), try: q === 'the origin' ? false : { ask: `Where is ${B(p0[2] + ' ' + P(p0))}? [[Quadrant I|Quadrant II|Quadrant III|Quadrant IV${on ? '|the x-axis|the y-axis' : ''}:${q}]]`, hint: 'Look at the signs: right or left, up or down.' } }];
      return { kind: 'plot', eq: () => `<span class="eq-op">${s.pts.length > 4 ? 'Plot the points' : s.pts.map(p => esc(p[2] + ' ' + P(p))).join(' &nbsp; ')}</span>`, hint: 'The first number goes left or right.', steps };
    }
    const w = s.mv, end = { slide: ['Every corner moves the same way.', 'Every corner slides / the same way.'], flip: ['Each corner stays the same distance from the line.', 'Same distance. / Other side of the line.'], turn: ['It goes around one point. The size stays the same.', 'The shape turns. / Same size.'] }[w], L = lineOf(s.line);
    if (s.ask === 'name') {
      const see = { slide: s.plain ? 'It faces the same way. The dot is in the same place.' : 'It faces the same way. It only moved.', flip: s.plain ? 'It is a mirror picture. The dot is on the other side.' : 'It is a mirror picture. It faces the other way.', turn: s.plain ? 'It points a new way. The dot went around with it.' : 'It points a new way. It went around.' }[w];
      return { kind: 'name', eq: d => `<span class="eq-op">The move =</span>${SM.box(w, d)}`, hint: 'Does it face the same way?', steps: [
        { say: 'Blue is the start. Orange is after the move. What changed?', run: go({ sh: 0 }) },
        { say: see + (s.plain ? '' : ` ${B(p0[2])} was ${esc(P(p0))}. Now it is ${B(P(i0))}.`), run: go({ sh: 2 }), mo: fresh },
        { say: `It is a ${A(w)}${s.plain ? (w === 'flip' ? `, ${lineOf(s.line).y != null ? 'up and down' : 'left to right'}` : '') : `: ${esc(rule(s))}`}.` + SM.end(...end), run: go({ sh: 4 }), try: { ask: `The move is a [[slide|flip|turn:${w}]].`, hint: 'Does it face the same way?' } }] };
    }
    const c0 = s.plain ? 'this corner' : `corner ${p0[2]} ${P(p0)}`, to = s.plain ? '' : ` It lands on ${B(P(i0))}.`, tail = s.plain ? `The ${w} is done.` : many ? `${esc(i0[2])} is ${A(P(i0))}.` : `It lands on ${A(P(i0))}.`;
    let st;
    if (w === 'slide') st = [{ say: `Slide means move, no turning. Go ${B(go2(s.dx, s.dy).join(' and '))}.`, run: go({ sh: 1 }) }, { say: `Start at ${esc(c0)}. Go ${esc(go2(s.dx, s.dy).join(', then '))}.${many ? to : ''}`, run: go({ sh: 2 }), mo: fresh }];
    else if (w === 'flip') { const v = L.d ? 0 : L.x != null ? Math.abs(p0[0] - L.x) : Math.abs(p0[1] - L.y);
      st = [{ say: s.plain ? 'The red line is the mirror.' : `The mirror line is ${B(L.name)}. ${L.d ? 'On it, both numbers are the same.' : L.name.includes('axis') ? '' : `It goes ${L.x != null ? 'up and down' : 'across'} at ${n1(L.x != null ? L.x : L.y)}.`}`, run: go({ sh: 1 }), mo: fresh },
        { say: L.d ? `For the line y = x, swap the two numbers. ${esc(p0[2] + ' ' + P(p0))} goes to ${B(P(i0))}.` : v ? `${esc(c0[0].toUpperCase() + c0.slice(1))} is ${B(sq(v))} from the line. Go ${B(sq(v))} past it${s.plain ? '' : `: ${B(P(i0))}`}.` : `Start at ${esc(c0)}. It is on the line, so it stays.`, run: go({ sh: 2 }), mo: fresh }]; }
    else st = [{ say: `The shape goes around the ${B('red point')}. The point stays still.`, run: go({ sh: 1 }), mo: fresh },
      { say: s.plain ? `Turn this corner. It stays the same distance from the red point.` : `${esc(c0[0].toUpperCase() + c0.slice(1))} goes to ${B(P(i0))}.${s.about[0] || s.about[1] ? '' : s.deg === 180 ? ' Both numbers change sign.' : ` Swap the numbers. The new ${(s.deg === 90) === (s.dir === 'cw') ? 'second' : 'first'} number changes sign.`}`, run: go({ sh: 2 }), mo: fresh }];
    st[1].try = tapIt(w === 'slide' ? `Start at ${esc(c0)}. Go ${B(go2(s.dx, s.dy).join(', then '))}. Tap where it lands.` : w === 'flip' ? `Flip ${esc(c0)} over ${s.plain ? 'the red line' : esc(L.name)}. Tap where it lands.` : `Turn ${esc(c0)} ${s.deg === 180 ? 'halfway' : s.dir === 'cw' ? 'a quarter turn clockwise' : 'a quarter turn counterclockwise'} around the red point. Tap where it lands.`,
      [i0], w === 'slide' ? 'Count each square again.' : w === 'flip' ? (L.d ? 'Swap the two numbers.' : 'Count the squares to the line. Go the same number past it.') : 'It stays the same distance from the red point.');
    if (many) st.push({ say: 'Do the same for every corner.', run: go({ sh: 3 }), mo: fresh, try: I.length > 5 ? undefined : tapIt(s.plain ? 'Now the other corners. Tap where each one lands.' : `Now ${esc(s.pts.slice(1).map(p => p[2]).join(', '))}. Tap where each one lands.`, I.slice(1), 'Move one corner at a time.') });
    st.push({ say: (many ? 'Join the corners. ' : '') + tail + SM.end(...end), run: go({ sh: 4 }), mo: many ? fresh : null, try: false });
    return { kind: w, eq: () => `<span class="eq-op">${esc(rule(s)[0].toUpperCase() + rule(s).slice(1))}</span>`, hint: w === 'flip' ? 'Count the squares to the line.' : 'Move one corner first.', steps: st };
  }

  /* ---------------- drawing */
  const T = (x, y, t, s, f, o = '') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${s}" font-weight="800" fill="${f}" text-anchor="middle" dominant-baseline="central" pointer-events="none" ${o}>${esc(t)}</text>`;
  function pic(s, tryIt) {
    const Q = !s.free && !s.im && isNew(s) ? (s.all || !s.D ? (z => z ? s.all ? z.end : { D: [], LS: null, F: z.end.F } : null)(plan2(s)) : s) : null;
    const N = s.N, F = Q ? Q.F : s.free || s.im || !(s.mv || s.ask === 'length') ? [-N, N, -N, N] : view(s), nx = F[1] - F[0], ny = F[3] - F[2], u = Math.min(GS / ny, 500 / nx), gw = nx * u, gh = ny * u, X = v => G0 + (v - F[0]) * u, Y = v => G0 + (F[3] - v) * u, h0 = gh + 28, x1 = G0 + gw + 34, sh = s.all ? 4 : s.sh, side = !s.plain; let g = '';
    const halo = `paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round"`;
    for (let i = F[0]; i <= F[1]; i++) g += `<path d="M${X(i)} ${Y(F[3])}V${Y(F[2])}" stroke="#ccd5de" stroke-width="1.5"/>`; for (let i = F[2]; i <= F[3]; i++) g += `<path d="M${X(F[0])} ${Y(i)}H${X(F[1])}" stroke="#ccd5de" stroke-width="1.5"/>`;
    if (!s.plain) {
      g += `<path d="M${X(F[0]) - 8} ${Y(0)}H${X(F[1]) + 8}M${X(0)} ${Y(F[3]) - 8}V${Y(F[2]) + 8}" stroke="${INK}" stroke-width="3.5"/>` + T(X(F[1]) + 18, Y(0), 'x', 20, INK) + T(X(0) + 17, 15, 'y', 20, INK);
      const st = u >= 32 ? 1 : u >= 17 ? 2 : 5, f = 17; for (let v = -N; v <= N; v++) if (v && v % st === 0) g += (v >= F[0] && v <= F[1] ? T(X(v), Y(0) + 14, n1(v), f, GREY, halo) : '') + (v >= F[2] && v <= F[3] ? T(X(0) - 15, Y(v), n1(v), f, GREY, halo) : '');
    }
    const poly = (L, f, st, d, c = '') => L.length > 1 ? `<path class="${c}" d="M${L.map(p => X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1)).join('L')}${L.length > 2 ? 'Z' : ''}" fill="${L.length > 2 ? f : 'none'}" fill-opacity=".75" stroke="${st}" stroke-width="4" stroke-linejoin="round" ${d ? 'stroke-dasharray="10 6"' : ''} pointer-events="none"/>` : '';
    const cx = L => L.reduce((a, p) => a + p[0], 0) / L.length, cy = L => L.reduce((a, p) => a + p[1], 0) / L.length;
    const dot = (p, c, L, cl = '', lab = !s.plain) => { const a = X(p[0]), b = Y(p[1]); let dx = p[0] - cx(L), dy = p[1] - cy(L); const m = Math.hypot(dx, dy) || 1; if (!dx && !dy) { dx = 1; dy = 1; } return `<g class="${cl}"><circle cx="${a}" cy="${b}" r="${s.plain ? 5 : 7}" fill="${c}" stroke="#fff" stroke-width="2" pointer-events="none"/>${lab ? T(a + dx / m * 19, b - dy / m * 19, p[2], 20, c, halo) : ''}</g>`; };
    const mark = (L, c) => { const p = L[0], q = [p[0] + (cx(L) - p[0]) * .28, p[1] + (cy(L) - p[1]) * .28]; return `<circle cx="${X(q[0])}" cy="${Y(q[1])}" r="8" fill="${INK}" pointer-events="none"/>`; };
    const path = (p, dx, dy, c) => { const a = X(p[0]), b = Y(p[1]); return (dx ? `<path class="qg-d" d="M${a} ${b}H${X(p[0] + dx)}" stroke="${c}" stroke-width="6" fill="none"/>${T(X(p[0] + dx / 2), b + (dy > 0 ? 17 : -17), String(Math.abs(dx)), 23, c, 'class="qg-n" ' + halo)}` : '') + (dy ? `<path class="qg-d" d="M${X(p[0] + dx)} ${b}V${Y(p[1] + dy)}" stroke="${c}" stroke-width="6" fill="none"/>${T(X(p[0] + dx) + (dx < 0 ? -17 : 17), Y(p[1] + dy / 2), String(Math.abs(dy)), 23, c, 'class="qg-n" ' + halo)}` : ''); };
    const free = s.im || s.free; let list = [];
    if (Q) {
      const HC = { b: BLUE, o: OR, g: '#1f7a3d', k: INK, r: RED, x: '#8a94a0' }, HF = { b: '#bbd7f5', o: '#ffd8b5', g: '#bfe6cb', k: '#dfe5ea', x: '#eee' }, D = Q.D; let hi = '';
      D.forEach(e => {
        const n = e.n ? 1 : 0, c = HC[e.c] || INK;
        if (e.t === 'quad') { const x = e.q === 1 || e.q === 4 ? 1 : -1, y = e.q < 3 ? 1 : -1; g = `<rect x="${Math.min(X(0), X(x * N))}" y="${Math.min(Y(0), Y(y * N))}" width="${gw / 2}" height="${gh / 2}" fill="#fff4cf"/>` + g; const far = D.some(z => z.t === 'pt' && z.p[0] * x > 0 && z.p[1] * y > N * .55); hi += T(X(x * N / 2), far ? Y(y * N * .5) : Y(y * N) + y * 24, QN[e.q - 1] + ' quadrant', 24, BLUE, halo.replace('#fff', '#fff4cf')); }
        else if (e.t === 'mir' || e.t === 'line') g += `<path class="${n ? 'qg-d' : ''}" d="${e.L.x != null ? `M${X(e.L.x)} ${Y(F[3])}V${Y(F[2])}` : `M${X(F[0])} ${Y(e.L.y)}H${X(F[1])}`}" stroke="${e.t === 'mir' ? RED : BLUE}" stroke-width="6" fill="none"/>`;
        else if (e.t === 'poly') g += (z => (e.open ? z.replace(/Z" fill="[^"]*"/, '" fill="none"') : z).replace('fill-opacity=".75"', 'fill-opacity=".5"'))(poly(e.L, HF[e.c], c, e.dash, n ? 'qg-n' : ''));
        else if (e.t === 'seg') { const a = [X(e.a[0]), Y(e.a[1])], b = [X(e.b[0]), Y(e.b[1])], h = e.a[1] === e.b[1]; g += e.dash ? `<path class="${n ? 'qg-n' : ''}" d="M${a}L${b}" stroke="${c}" stroke-width="6" stroke-dasharray="12 8" fill="none"/>` : `<path class="${n ? 'qg-d' : ''}" d="M${a}L${b}" stroke="${c}" stroke-width="${e.thin ? 4 : 6}" fill="none"/>`; if (e.lab !== undefined && e.lab !== '') { const o = h && !e.a[1] && Q.D.some(z => z.t === 'seg' && z !== e && z.b[1] > 0 || z.t === 'pt' && z.p[1] > 0) ? 1 : -1, r = !h && e.a[0] < 0 ? -1 : 1; hi += T(h ? (a[0] + b[0]) / 2 : a[0] + 19 * r, h ? a[1] + (o > 0 ? 34 : -19) : (a[1] + b[1]) / 2, String(e.lab), 25, c, (n ? 'class="qg-n" ' : '') + halo); } }
        else if (e.t === 'tag') hi += T(X(e.p[0]), Y(e.p[1]), e.l, 28, INK, halo.replace('#fff', '#ffffffcc'));
        else if (e.t === 'pt') { const L = e.of || (Q.D.find(z => z.t === 'poly' && z.L.some(q => q[0] === e.p[0] && q[1] === e.p[1])) || {}).L || [e.p], a = X(e.p[0]), b = Y(e.p[1]); let dx = e.p[0] - cx(L), dy = e.p[1] - cy(L); if (!dx && !dy) { dx = 1; dy = 1; } const m = Math.hypot(dx, dy), l = e.p[2] || ''; hi += `<g class="${n ? 'qg-n' : ''}">${e.ring ? `<circle cx="${a}" cy="${b}" r="17" fill="none" stroke="${c}" stroke-width="5"/>` : ''}<circle cx="${a}" cy="${b}" r="8" fill="${c}" stroke="#fff" stroke-width="2" pointer-events="none"/>${l ? e.up ? T(Math.max(34, Math.min(G0 + gw - 34, a)), b + (e.p[1] < 0 ? 29 : -29), l, 20, c, halo) : T(a + dx / m * 21, b - dy / m * 21, l, 22, c, halo) : ''}</g>`; }
      }); g += hi; list = Q.LS || [];
    } else if (free) {
      const L = s.im || s.pts; if (s.im) g += poly(s.pts, '#bbd7f5', BLUE) + s.pts.map(p => dot(p, BLUE, s.pts)).join(''); const c = s.im ? OR : BLUE;
      if (s.im || L.length > 2) g += poly(L, s.im ? '#ffd8b5' : '#bbd7f5', c, !!s.im); g += L.map(p => dot(p, c, L)).join('');
      list = s.pts.map((p, i) => [p, s.im && s.im[i]]);
    } else if (s.mv) {
      const I = img(s), I0 = I[0], p0 = s.pts[0], L = lineOf(s.line), nm = s.ask === 'name';
      if (s.mv === 'flip' && (sh >= 1 && !nm || nm && sh >= 4)) g += `<path class="${sh === 1 ? 'qg-d' : ''}" d="${L.d ? (a => `M${X(a[0])} ${Y(a[0])}L${X(a[1])} ${Y(a[1])}`)([Math.max(F[0], F[2]), Math.min(F[1], F[3])]) : L.x != null ? `M${X(L.x)} ${Y(F[3])}V${Y(F[2])}` : `M${X(F[0])} ${Y(L.y)}H${X(F[1])}`}" stroke="${RED}" stroke-width="6" fill="none"/>`;
      g += poly(s.pts, '#bbd7f5', BLUE) + s.pts.map(p => dot(p, BLUE, s.pts)).join('') + (s.plain && nm ? mark(s.pts, BLUE) : '');
      if (sh >= 4 || nm) g += poly(I, '#ffd8b5', OR, true, sh === 4 && !nm ? 'qg-n' : '') + (s.plain && nm ? mark(I, OR) : '');
      if (sh >= 3 || nm) g += I.map(p => dot(p, OR, I, sh === 3 ? 'qg-n' : '')).join('');
      if (s.mv === 'turn' && (sh >= 1 && !nm || nm && sh >= 4)) { const [a, b] = s.about; g += `<circle cx="${X(a)}" cy="${Y(b)}" r="10" fill="${RED}" stroke="#fff" stroke-width="3"/>`;
        if (sh === 1 || sh === 2 || nm) { const u0 = p0[0] - a, v0 = p0[1] - b, r = Math.max(1.2, Math.hypot(u0, v0) * .55) * u, t0 = Math.atan2(v0, u0), sg = s.dir === 'cw' ? -1 : 1, t1 = t0 + sg * s.deg * Math.PI / 180, e = [X(a) + r * Math.cos(t1), Y(b) - r * Math.sin(t1)], k = t1 + sg * Math.PI / 2, h = d => `${(e[0] - 15 * Math.cos(k + d)).toFixed(1)} ${(e[1] + 15 * Math.sin(k + d)).toFixed(1)}`;
          g += `<path class="${sh === 1 ? 'qg-d' : ''}" d="M${(X(a) + r * Math.cos(t0)).toFixed(1)} ${(Y(b) - r * Math.sin(t0)).toFixed(1)}A${r.toFixed(1)} ${r.toFixed(1)} 0 0 ${sg < 0 ? 1 : 0} ${e[0].toFixed(1)} ${e[1].toFixed(1)}" stroke="${RED}" stroke-width="5" fill="none"/><path d="M${e[0].toFixed(1)} ${e[1].toFixed(1)}L${h(.5)}L${h(-.5)}Z" fill="${RED}" stroke="${RED}" stroke-width="3" stroke-linejoin="round"/>`; } }
      if (sh === 2 && !nm) {
        if (s.mv === 'slide') g += path(p0, s.dx, s.dy, OR);
        else if (s.mv === 'flip') { if (L.d) g += `<path class="qg-d" d="M${X(p0[0])} ${Y(p0[1])}L${X(I0[0])} ${Y(I0[1])}" stroke="${INK}" stroke-width="4" fill="none"/>`; else { const v = L.x != null ? [L.x, p0[1]] : [p0[0], L.y], dx = L.x != null ? L.x - p0[0] : 0, dy = L.x != null ? 0 : L.y - p0[1]; g += path(p0, dx, dy, INK) + path(v, dx, dy, OR); } }
        else { const [a, b] = s.about; g += `<path d="M${X(p0[0])} ${Y(p0[1])}L${X(a)} ${Y(b)}" stroke="${BLUE}" stroke-width="4" stroke-dasharray="7 6"/><path class="qg-d" d="M${X(a)} ${Y(b)}L${X(I0[0])} ${Y(I0[1])}" stroke="${OR}" stroke-width="4" fill="none"/>`; }
        g += dot(p0, BLUE, s.pts) + dot(I0, OR, I, 'qg-n');
      }
      list = s.pts.map((p, i) => [p, sh >= 3 || nm || sh === 2 && !i ? I[i] : null]);
    } else if (s.ask === 'length') {
      const L = s.pts.slice(0, 3); if (sh >= 1) L.slice(1).forEach((q, i) => { g += `<path class="${sh === 1 ? 'qg-d' : ''}" d="M${X(L[0][0])} ${Y(L[0][1])}L${X(q[0])} ${Y(q[1])}" stroke="${BLUE}" stroke-width="6" fill="none"/>`; if (sh >= 2 && i < s.len) { const d = q[0] === L[0][0] ? 1 : 0, a = L[0][d], b = q[d], z = (v, w, c) => T(d ? X(q[0]) + 24 : X((v + w) / 2), d ? Y((v + w) / 2) : Y(q[1]) - 22, String(Math.abs(v - w)), 27, c, 'class="qg-n" ' + halo); g += a * b < 0 ? z(a, 0, INK) + z(0, b, OR) : z(a, b, INK); } });
      g += sh >= 1 ? L.map(p => dot(p, BLUE, L)).join('') : ''; list = L.map(p => [p, null]);
    } else {
      const L = s.pts, p = L[0]; if (sh === 4) { const q = p[0] && p[1]; if (q) g = `<rect x="${Math.min(X(0), X(Math.sign(p[0]) * N))}" y="${Math.min(Y(0), Y(Math.sign(p[1]) * N))}" width="${GS / 2}" height="${GS / 2}" fill="#fff4cf"/>` + g; }
      if (sh === 1 || sh === 2) g += `<circle cx="${X(0)}" cy="${Y(0)}" r="8" fill="${RED}"/>` + (sh === 1 ? path([0, 0], p[0], 0, OR) : path([0, 0], p[0], p[1], OR));
      if (sh >= 2) g += dot(p, BLUE, [p], sh === 2 ? 'qg-n' : ''); if (sh >= 3) g += L.slice(1).map(q => dot(q, BLUE, L.length > 2 ? L : [q], sh === 3 ? 'qg-n' : '')).join('');
      if (sh === 4) { const on = !p[0] || !p[1]; g += on ? T(X(N / 2), Y(-N) - 22, 'On ' + quad(p), 28, BLUE, halo) : T(X(Math.sign(p[0]) * N / 2), Y(Math.sign(p[1]) * N) + (p[1] > 0 ? 24 : -24), quad(p), 30, BLUE, halo.replace('#fff', '#fff4cf')); } list = L.length > 1 ? L.map(q => [q, null]) : [];
    }
    if (side && list.length) { const n = Math.min(12, list.length), h = Math.min(44, (h0 - 40) / n), f = Math.min(Q ? 27 : 24, h * .62), two = !!(Q && s.mv && !s.fin) || !!(Q && s.do) || list.some(e => e[1]); list.slice(0, n).forEach(([a, b], i) => { const y = Math.max(34, (h0 - (n - 1) * h) / 2 - (s.mv ? 0 : 60)) + i * h; g += T(two ? x1 + 62 : x1 + 120, y, `${(a[2] || '').length > 3 ? '' : a[2] || ''} ${P(a)}`.trim(), two ? Math.min(Q ? 25 : 20, f) : f, BLUE) + (b ? T(x1 + 136, y, '→', 22, GREY) + T(x1 + 206, y, P(b), Math.min(Q ? 25 : 20, f), OR) : ''); }); }
    if (s.tp) g += s.tp.map(p => `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="${Math.max(9, u * .3).toFixed(1)}" fill="${OR}" stroke="#fff" stroke-width="3" pointer-events="none"/>`).join('');
    if (s.tp || tryIt && !s.mv && !s.plain && !Q) for (let x = F[0]; x <= F[1]; x++) for (let y = F[2]; y <= F[3]; y++) g += `<circle data-pt="${x},${y}" cx="${X(x)}" cy="${Y(y)}" r="${u / 2}" fill="#fff" fill-opacity="0"/>`;
    return { g, w: s.plain ? gw + 28 : list.length ? x1 + 256 : gw + 50, h: Math.max(h0, 150) };
  }

  /* ---------------- the tool */
  function act(ctx, f) { const s = ctx.s, L = (s.im || s.pts).map(p => [...f(p), p[2]]); if (!L.length) return ctx.toast('Tap the grid to put some points first.'); if (L.some(p => Math.abs(p[0]) > s.N || Math.abs(p[1]) > s.N)) return ctx.toast('That goes off the grid.'); s.im = L; s.all = false; }
  const def = {
    key: 'quadgrid', title: 'Grid: slide, flip, turn', icon: '⌗', place: 'split', kit: 'Shapes', headH: 0, winId: 'p-quadgrid', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 800),
    init: cfg => parse(cfg),
    fix(ctx) { ctx.s.pts = ctx.s.pts || []; },
    hideAnswer: cfg => Object.assign({}, cfg),
    controls(ctx) {
      const s = ctx.s, b = (k, label, html, f) => ({ t: 'btn', k, label, html, run: () => act(ctx, f) });
      return [b('l', 'Slide left', '←', p => [p[0] - 1, p[1]]), b('r', 'Slide right', '→', p => [p[0] + 1, p[1]]), b('u', 'Slide up', '↑', p => [p[0], p[1] + 1]), b('d', 'Slide down', '↓', p => [p[0], p[1] - 1]),
        b('fx', 'Flip left to right', 'Flip ↔', p => [-p[0], p[1]]), b('fy', 'Flip up and down', 'Flip ↕', p => [p[0], -p[1]]), b('t', 'Turn a quarter turn clockwise', 'Turn ↻', p => [p[1], -p[0]]),
        { t: 'btn', k: 'clear', label: 'Clear the points', ic: 'trash-2', opt: true, run: () => { s.pts = []; s.im = null; s.mv = ''; s.ask = ''; s.do = null; s.free = true; } },
        { t: 'btn', k: 'again', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const z = JSON.parse(ctx.start || 'null') || parse(ctx.cfg); Object.keys(z).forEach(k => { if (k !== 'ink') s[k] = z[k]; }); s.all = false; } }];
    },
    shows(ctx) { return ctx.s.pts.slice(0, 4).map(P); },
    demo(ctx) { const s0 = JSON.parse(ctx.start || 'null'); return s0 && (s0.pts.length || s0.do) ? SM.demo(ctx, plan(s0)) : null; },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    answer(ctx, on) { const s = ctx.s; s.all = !!on; if (on) { s.im = null; s.len = 2; if (ctx.start) { const z = JSON.parse(ctx.start); ['pts', 'mv', 'ask', 'free', 'do'].forEach(k => { s[k] = z[k]; }); } } },
    draw(ctx) { const s = ctx.s, p = pic(s, ctx.mode === 'try' || s.free); ctx.v.box.innerHTML = `<svg viewBox="0 0 ${p.w.toFixed(0)} ${p.h.toFixed(0)}" xmlns="${NS}" role="img" aria-label="Grid with 4 quadrants">${p.g}</svg>`; size(ctx, p.w, p.h); },
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-pt]',
    partLabel: (ctx, el) => P(el.dataset.pt.split(',').map(Number)),
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, e = el.closest && el.closest('[data-pt]'); if (!e || s.all) return; const [x, y] = e.dataset.pt.split(',').map(Number);
      if (s.tp) return ctx.act(() => { const i = s.tp.findIndex(p => p[0] === x && p[1] === y); if (i >= 0) s.tp.splice(i, 1); else { if (s.tp.length >= s.tn) s.tp.shift(); s.tp.push([x, y]); } });   // one more tap moves the point
      return ctx.act(() => { if (!s.free) { s.free = true; s.pts = []; s.ask = ''; s.do = null; } s.im = null; const i = s.pts.findIndex(p => p[0] === x && p[1] === y); if (i >= 0) s.pts.splice(i, 1); else if (s.pts.length < 12) s.pts.push([x, y, '']); s.pts.forEach((p, j) => { p[2] = 'ABCDEFGHIJKL'[j]; }); });
    },
    summary: ctx => { const s = ctx.s; return { pts: s.pts, mv: s.mv, im: s.im, image: s.mv ? img(s) : null }; },
    help: [{ demo: 'tap', say: 'Tap the grid to put a point. Then slide, flip or turn the shape.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Say "across first, then up or down."', 'For a flip: "How far is this corner from the line?"', 'Move one corner first, then the others.'],
    coach: [HELPBTN],
    parse, plan, move,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { quadgrid: ['⌗ Grid: slide, flip, turn', c => TK.open('quadgrid', c)] });
})();
