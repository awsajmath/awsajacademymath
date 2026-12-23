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
    c = c || {}; const pts = (Array.isArray(c.pts) ? c.pts : []).filter(p => Array.isArray(p) && isFinite(+p[0]) && isFinite(+p[1])).map((p, i) => [int(p[0]), int(p[1]), p[2] || 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i % 26]]);
    const mv = ['slide', 'flip', 'turn'].includes(c.mv) && pts.length ? c.mv : '';
    const s = { pts, mv, dx: int(c.dx), dy: int(c.dy), line: c.line || 'y-axis', deg: [90, 180, 270].includes(+c.deg) ? +c.deg : 90, dir: c.dir === 'ccw' ? 'ccw' : 'cw', about: Array.isArray(c.about) ? c.about.map(int) : [0, 0], ask: c.ask || '', plain: !!c.plain, sh: 0, all: false, im: null, free: !pts.length, len: 0 };
    const all = pts.concat(mv ? pts.map(p => move(p, s)) : []).flatMap(p => [Math.abs(p[0]), Math.abs(p[1])]); s.N = Math.min(20, Math.max(5, +c.max || 0, ...all)); if (s.plain) s.N = Math.max(6, s.N); else if (all.length && Math.max(...all) === s.N) s.N++;   // room for the names
    return s;
  }
  const img = s => s.pts.map(p => [...move(p, s), p[2] + '′']);
  const go2 = (dx, dy) => [dx ? `${sq(Math.abs(dx))} ${dx > 0 ? 'right' : 'left'}` : '', dy ? `${sq(Math.abs(dy))} ${dy > 0 ? 'up' : 'down'}` : ''].filter(Boolean);
  const quad = p => !p[0] && !p[1] ? 'the origin' : !p[0] ? 'the y-axis' : !p[1] ? 'the x-axis' : 'Quadrant ' + (p[0] > 0 ? (p[1] > 0 ? 'I' : 'IV') : p[1] > 0 ? 'II' : 'III');
  const turnW = s => s.deg === 180 ? 'a half turn' : `a quarter turn ${s.dir === 'cw' ? 'clockwise' : 'counterclockwise'}`;
  const rule = s => s.mv === 'slide' ? `slide ${go2(s.dx, s.dy).join(' and ')}` : s.mv === 'flip' ? (s.plain ? `flip ${lineOf(s.line).y != null ? 'up and down' : 'left to right'}` : `flip over ${lineOf(s.line).name}`) : s.plain ? turnW(s) : `${s.deg}° turn${s.deg === 180 ? '' : s.dir === 'cw' ? ' clockwise' : ' counterclockwise'} about ${P(s.about)}`;

  /* ---------------- Show me */
  const B = x => `<b>${esc(x)}</b>`, A = SM.a, go = o => S => Object.assign(S, o);
  const fresh = (q, svg) => { const d = [...svg.querySelectorAll('.qg-d')], n = [...svg.querySelectorAll('.qg-n')]; if (d.length) q.draw(d, { gap: 420 }); if (n.length) q.appear(n, { gap: Math.min(320, 1800 / n.length) }); };
  function plan(s) {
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
    const N = s.N, F = s.free || s.im || !(s.mv || s.ask === 'length') ? [-N, N, -N, N] : view(s), nx = F[1] - F[0], ny = F[3] - F[2], u = Math.min(GS / ny, 500 / nx), gw = nx * u, gh = ny * u, X = v => G0 + (v - F[0]) * u, Y = v => G0 + (F[3] - v) * u, h0 = gh + 28, x1 = G0 + gw + 34, sh = s.all ? 4 : s.sh, side = !s.plain; let g = '';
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
    if (free) {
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
    if (side && list.length) { const n = Math.min(12, list.length), h = Math.min(44, (h0 - 40) / n), f = Math.min(24, h * .62), two = list.some(e => e[1]); list.slice(0, n).forEach(([a, b], i) => { const y = Math.max(34, (h0 - (n - 1) * h) / 2 - (s.mv ? 0 : 60)) + i * h; g += T(two ? x1 + 62 : x1 + 120, y, `${a[2]} ${P(a)}`, two ? Math.min(20, f) : f, BLUE) + (b ? T(x1 + 136, y, '→', 22, GREY) + T(x1 + 206, y, P(b), Math.min(20, f), OR) : ''); }); }
    if (s.tp) g += s.tp.map(p => `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="${Math.max(9, u * .3).toFixed(1)}" fill="${OR}" stroke="#fff" stroke-width="3" pointer-events="none"/>`).join('');
    if (s.tp || tryIt && !s.mv && !s.plain) for (let x = F[0]; x <= F[1]; x++) for (let y = F[2]; y <= F[3]; y++) g += `<circle data-pt="${x},${y}" cx="${X(x)}" cy="${Y(y)}" r="${u / 2}" fill="#fff" fill-opacity="0"/>`;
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
        { t: 'btn', k: 'clear', label: 'Clear the points', ic: 'trash-2', opt: true, run: () => { s.pts = []; s.im = null; s.mv = ''; s.ask = ''; s.free = true; } },
        { t: 'btn', k: 'again', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const z = JSON.parse(ctx.start || 'null') || parse(ctx.cfg); Object.keys(z).forEach(k => { if (k !== 'ink') s[k] = z[k]; }); s.all = false; } }];
    },
    shows(ctx) { return ctx.s.pts.slice(0, 4).map(P); },
    demo(ctx) { const s0 = JSON.parse(ctx.start || 'null'); return s0 && s0.pts.length ? SM.demo(ctx, plan(s0)) : null; },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    answer(ctx, on) { const s = ctx.s; s.all = !!on; if (on) { s.im = null; s.len = 2; if (ctx.start) { const z = JSON.parse(ctx.start); ['pts', 'mv', 'ask', 'free'].forEach(k => { s[k] = z[k]; }); } } },
    draw(ctx) { const s = ctx.s, p = pic(s, ctx.mode === 'try' || s.free); ctx.v.box.innerHTML = `<svg viewBox="0 0 ${p.w.toFixed(0)} ${p.h.toFixed(0)}" xmlns="${NS}" role="img" aria-label="Grid with 4 quadrants">${p.g}</svg>`; size(ctx, p.w, p.h); },
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-pt]',
    partLabel: (ctx, el) => P(el.dataset.pt.split(',').map(Number)),
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, e = el.closest && el.closest('[data-pt]'); if (!e || s.all) return; const [x, y] = e.dataset.pt.split(',').map(Number);
      if (s.tp) return ctx.act(() => { const i = s.tp.findIndex(p => p[0] === x && p[1] === y); if (i >= 0) s.tp.splice(i, 1); else { if (s.tp.length >= s.tn) s.tp.shift(); s.tp.push([x, y]); } });   // one more tap moves the point
      return ctx.act(() => { if (!s.free) { s.free = true; s.pts = []; s.ask = ''; } s.im = null; const i = s.pts.findIndex(p => p[0] === x && p[1] === y); if (i >= 0) s.pts.splice(i, 1); else if (s.pts.length < 12) s.pts.push([x, y, '']); s.pts.forEach((p, j) => { p[2] = 'ABCDEFGHIJKL'[j]; }); });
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
