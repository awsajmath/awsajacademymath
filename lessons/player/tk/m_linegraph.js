/* Kit tool: linegraph (Plot and join). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). Its own file: tk/gridmap.js
   (coordgrid) stays as it is.
   What it does: a first-quadrant grid with bold axes and numbers on the lines. Plot points (across first, then up) and join
   them with straight lines, in list order. The axis step is picked so the largest value fits in 12 lines (ys up to 30: step 5).
   Why it was made: 59 lesson set-ups (G5 coordinate and line graph lessons) named linegraph, and the coordinate grid could
   not join points.
   Set-up (as the lessons write it): { xs: [1, 4], ys: [4, 9] } (point i is (xs[i], ys[i])).
   Touch (Try it): tap a grid crossing = plot a point (tap it again = take it away); drag from one point to another = a
   straight line between them (drag onto a line you drew = take it away). Chips over the grid turn white when plotted.
   Show me: one step a point (across in yellow, up in orange), or all points in one step when there are 5 or more; then join
   the points; the points and line turn blue. Why and Class echo. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size, clamp } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const B = x => `<b>${esc(x)}</b>`;
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const pt = p => `(${p[0]}, ${p[1]})`;
  const same = (a, b) => a && b && a[0] === b[0] && a[1] === b[1];
  const CAND = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000];
  // the axis step and the number of lines: the largest value fits in 12 lines; every value on a line when it can be
  function axis(vals) {
    const mx = Math.max(1, ...vals), fits = c => Math.ceil(mx / c) <= 12, on = c => vals.every(v => v % c === 0);
    const c = CAND.find(c => fits(c) && on(c)) || CAND.find(fits) || 1000;
    let n = Math.ceil(mx / c); if (n + 1 <= 12) n++; return { st: c, n: Math.max(n, 5) };
  }
  function parse(cfg) {
    cfg = cfg || {};
    const xw = Array.isArray(cfg.xs) ? cfg.xs : [], xl = xw.length && xw.some(x => !Number.isFinite(+x)) ? xw.map(String) : null, xs = xl ? xw.map((_, i) => i + 1) : xw, ys = Array.isArray(cfg.ys) ? cfg.ys : [], pts = [];
    for (let i = 0; i < Math.min(xs.length, ys.length); i++) { const x = +xs[i], y = +ys[i]; if (Number.isFinite(x) && Number.isFinite(y) && x >= 0 && y >= 0) pts.push([x, y]); }
    const AX = axis(pts.map(p => p[0]).concat(cfg.xmax ? [+cfg.xmax] : [])), AY = axis(pts.map(p => p[1]).concat(cfg.ymax ? [+cfg.ymax] : []));
    return { xl, yu: cfg.ylabel ? String(cfg.ylabel) : '', xu: cfg.xlabel ? String(cfg.xlabel) : '', pts, sx: AX.st, nx: AX.n, sy: AY.st, ny: AY.n, plotted: [], segs: [], lit: -1, arw: null, line: false, done: false };
  }
  const CH = 64;                          // the chip row over the grid (Try it)
  function geo(s, chips) {
    const q = Math.floor(Math.min(78, 760 / s.nx, 520 / s.ny)), bx = 74, by = (chips ? CH : 0) + 46, gw = q * s.nx, gh = q * s.ny;
    return { q, bx, by, gw, gh, W: bx + gw + 70, H: by + gh + 62, X: x => bx + x / s.sx * q, Y: y => by + gh - y / s.sy * q };
  }
  function arrow(x1, y1, x2, y2, col, w, attr = '') {
    const d = Math.hypot(x2 - x1, y2 - y1); if (d < 1) return '';
    const ux = (x2 - x1) / d, uy = (y2 - y1) / d, h = 18, ex = x2 - ux * h, ey = y2 - uy * h;
    return `<g${attr}><path d="M${x1} ${y1} L${ex} ${ey}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" fill="none"/><path d="M${x2} ${y2} L${ex - uy * 11} ${ey + ux * 11} L${ex + uy * 11} ${ey - ux * 11}z" fill="${col}"/></g>`;
  }

/*DM*/
  /* ---------------- Show me (Tim, 22 Dec): works THIS problem on its graph: read up and across, read across and down, a flat
     line, a change, pairs from a table, corners of a shape.
     D: pts [{ p, n (letter), c, t (its coordinates show) }], line [points], lc (its color), close, ar arrows [{ a, b, c }], lx / ly
     (lit axis numbers { value: color }), notes [{ t, c }] (beside a square grid), foot. AX (the axes) stays the same all through. */
  const SM = window.AwsajSM, dq = () => window.AwsajDataQ, DW = 620, DH = 316;
  function planOf(I, s) {
    if (!I || !s || !s.pts.length) return null; const { y, o, g, a } = SM, E = TK.EQ, Q = I.low, T = I.text, near = SM.lower(I.exact ? I.answer : [I.answer].concat(I.how).join(' ; ')), nums = TK.numsIn(near), op = t => `<span class="eq-op">${t}</span>`, P = s.pts, L = [], yn = (I.answer.match(/^\s*(yes|no)\b/i) || [])[1], YN = yn && yn[0].toUpperCase() + yn.slice(1).toLowerCase();
    const xl = s.xl, U = s.yu || '', XU = (s.xu || '').replace(/s$/, ''), xn = x => xl ? xl[x - 1] : x, u = v => `${v}${U ? ' ' + U : ''}`, at = x => P.find(p => p[0] === x), hasP = p => near.replace(/\s+/g, '').includes(`(${p[0]},${p[1]})`);
    const out = (kind, eq, AX) => ({ kind, eq, L: L.map(x => ({ say: x.say, D: Object.assign({ AX }, x.D) })) }), foot = (t, c) => ({ t, c: c || 'a' }), ask = (t, v) => d => `${op(t)}${E.a(v, d)}`;
    const txtP = [...T.matchAll(/(?:\b([A-Z]) ?(?:is )?)?\((\d+), ?(\d+)\)/g)].map(m => ({ n: m[1] || '', p: [+m[2], +m[3]] }));

    /* ---- a graph of data ---- */
    const tb = T.match(/\b(Hours?|Days?|Time|Year)\s?([A-Za-z]+(?: \([^)]+\))?)(?=\d)/), yt = U || (xl ? (Q.match(/how many (\w+)/) || [0, ''])[1] : tb ? tb[2][0].toUpperCase() + tb[2].slice(1) : ''), xt = XU || (tb ? tb[1] : ''), clockX = tb && tb[1] === 'Time' && /\d:00/.test(T) && P.every(p => p[0] >= 6);
    const GA = { kind: 'data', xs: P[0][0] > 4 || xl ? P.map(p => p[0]) : null, xl: xl || (clockX ? P.map(p => p[0] + ':00') : null), yt, xt }, dots = c => P.map(p => ({ p, c: c || 'n' })), base = X => Object.assign({ pts: dots(), line: P, lc: 'n' }, X), Xn = x => `${xt || 'x'} ${xn(x)}`, cap = t => t[0].toUpperCase() + t.slice(1), val = x => { const p = at(x); if (p) return p[1]; const i = P.findIndex(q => q[0] > x); if (i < 1) return null; const [p0, p1] = [P[i - 1], P[i]]; return p0[1] + (p1[1] - p0[1]) * (x - p0[0]) / (p1[0] - p0[0]); }, U1 = xt.toLowerCase().replace(/s$/, '');
    const up = (x, v) => ({ a: [x, 0], b: [x, v], c: 'o' }), acr = (x, v) => ({ a: [x, v], b: ['L', v], c: 'g' }), data = P.length > 1 && !!yt;
    if (data) { let m;
      const readXY = (x, tail) => { const v = val(x); L.push({ say: `Find ${y(Xn(x))} at the bottom.`, D: base({ lx: { [x]: 'y' } }) }, { say: `Go ${o('up')} to the line.`, D: base({ lx: { [x]: 'y' }, ar: [up(x, v)] }) }); return v; };
      if (/no point for day (\d+)/.test(Q)) { const x = +Q.match(/no point for day (\d+)/)[1], v = val(x); if (at(x) || v == null || !nums.includes(v)) return null; const p0 = P.filter(p => p[0] < x).pop(), p1 = P.find(p => p[0] > x); L.push({ say: `Find ${y(Xn(x))}. There is no point here.`, D: base({ lx: { [x]: 'y' } }) }, { say: `Go ${o('up')} to the line. It is between ${u(p0[1])} and ${u(p1[1])}.`, D: base({ lx: { [x]: 'y' }, ar: [up(x, v)] }) }, { say: `Go ${g('across')} to the scale. It is about ${a(u(v))}.` + SM.end(`${v} is halfway between ${p0[1]} and ${p1[1]}.`, `${cap(Xn(x))} is <b>about ${u(v)}</b>.`), D: base({ lx: { [x]: 'y' }, ar: [up(x, v), acr(x, v)], ly: { [v]: 'a' }, foot: foot('about ' + u(v)) }) }); return out('estimate', ask(`${cap(Xn(x))} is about`, u(v)), GA); }
      if ((m = Q.match(/["] ?the \w+ is (\d+) \w+ on (?:day|in year) (\d+)/)) && YN) { const c = +m[1], x = +m[2], v = val(x); if ((v === c) !== (YN === 'Yes') || !at(x)) return null; readXY(x); L.push({ say: `Go ${g('across')} to the scale. It is ${g(u(v))}.`, D: base({ lx: { [x]: 'y' }, ar: [up(x, v), acr(x, v)], ly: { [v]: 'g' } }) }, { say: `${u(v)} is ${v === c ? '' : 'not '}${u(c)}. ${a(YN)}.` + SM.end(`The scale goes up in ${s.sy}s.`, `${cap(Xn(x))} is <b>${u(v)}</b>.`), D: base({ lx: { [x]: 'y' }, ar: [up(x, v), acr(x, v)], ly: { [v]: 'g' }, foot: foot(`${YN}. It is ${u(v)}.`) }) }); return out('claim', ask('Is it right?', YN), GA); }
      if ((m = Q.match(/(?:which|what) (day|year) was the \w+ (\d+)/) || Q.match(/in which (day|year) was the \w+ (\d+)/))) { const v = +m[2], ps = P.filter(p => p[1] === v); if (ps.length !== 1 || I.exact && !nums.includes(ps[0][0])) return null; const x = ps[0][0]; L.push({ say: `Find ${y(u(v))} on the scale.`, D: base({ ly: { [v]: 'y' } }) }, { say: `Go ${o('across')} to the line.`, D: base({ ly: { [v]: 'y' }, ar: [{ a: ['L', v], b: [x, v], c: 'o' }] }) }, { say: `Go ${g('down')} to the ${U1}. It is ${a(Xn(x))}.` + SM.end('Start at the number you know.', `It was ${u(v)} in <b>${Xn(x)}</b>.`.replace(/in <b>day/, 'on <b>day')), D: base({ ly: { [v]: 'y' }, ar: [{ a: ['L', v], b: [x, v], c: 'o' }, { a: [x, v], b: [x, 0], c: 'g' }], lx: { [x]: 'a' }, foot: foot(Xn(x)) }) }); return out('down', ask(`${u(v)} is at`, Xn(x)), GA); }
      if ((m = Q.match(/grow from day (\d+) to day (\d+)/))) { const x1 = +m[1], x2 = +m[2], v1 = val(x1), v2 = val(x2), d = v2 - v1; if (!at(x1) || !at(x2) || !nums.includes(d)) return null; const A1 = [up(x1, v1), acr(x1, v1)], A2 = [up(x2, v2), acr(x2, v2)]; L.push({ say: `Read ${o(Xn(x1))}: up, then across. It is ${o(u(v1))}.`, D: base({ lx: { [x1]: 'o' }, ar: A1, ly: { [v1]: 'o' } }) }, { say: `Read ${g(Xn(x2))}: up, then across. It is ${g(u(v2))}.`, D: base({ lx: { [x1]: 'o', [x2]: 'g' }, ar: A1.concat(A2), ly: { [v1]: 'o', [v2]: 'g' } }) }, { say: `Subtract: ${v2} − ${v1} = ${a(u(d))}.` + SM.end('The change is the big number minus the small number.', `The plant grew <b>${u(d)}</b>.`), D: base({ lx: { [x1]: 'o', [x2]: 'g' }, ar: [{ a: [x2, v1], b: [x2, v2], c: 'a' }, { a: [x1, v1], b: [x2, v1], c: 'o', dash: 1 }], ly: { [v1]: 'o', [v2]: 'g' }, foot: foot(`${v2} − ${v1} = ${u(d)}`) }) }); return out('change', ask(`From ${Xn(x1)} to ${Xn(x2)}: +`, u(d)), GA); }
      if ((m = Q.match(/the tree is (\d+) m in year (\d+) and (\d+) m in year (\d+)\. why is it shorter/))) { const [v1, x1, v2, x2] = m.slice(1).map(Number), d = v1 - v2; if (val(x1) !== v1 || val(x2) !== v2 || !nums.includes(d)) return null; const A1 = [up(x1, v1), acr(x1, v1)]; L.push({ say: `In ${o(Xn(x1))} the tree is ${o(u(v1))}.`, D: base({ lx: { [x1]: 'o' }, ar: A1, ly: { [v1]: 'o' } }) }, { say: `In ${g(Xn(x2))} the tree is ${g(u(v2))}. The line goes down.`, D: base({ lx: { [x1]: 'o', [x2]: 'g' }, ar: A1.concat([up(x2, v2), acr(x2, v2)]), ly: { [v1]: 'o', [v2]: 'g' } }) }, { say: `${v1} − ${v2} = ${a(d)}. The tree lost ${a(u(d))}. Maybe the top broke off.` + SM.end('A line that goes down shows a smaller height.', `The tree is <b>${u(d)} shorter</b>.`), D: base({ lx: { [x1]: 'o', [x2]: 'g' }, ar: [{ a: [x2, v1], b: [x2, v2], c: 'a' }, { a: [x1, v1], b: [x2, v1], c: 'o', dash: 1 }], ly: { [v1]: 'o', [v2]: 'g' }, foot: foot(`${v1} − ${v2} = ${u(d)} shorter`) }) }); return out('change', d2 => `${E.g(v1)}${op('−')}${E.g(v2)}${op('=')}${E.a(u(d), d2)}`, GA); }
      { const st = [...Q.matchAll(/the \w+ is (\d+) \w+ in year (\d+)\.|in year (\d+) the \w+ is (\d+) \w+\.|the \w+ gets taller every year\./g)], as = (I.answer.match(/true|false/gi) || []).map(t => t.toLowerCase()); if (/true or false for each/.test(Q) && st.length === as.length && st.length > 1 && st.length < 5) { const w = []; st.forEach((k, i) => { const v = +(k[1] || k[4]), x = +(k[2] || k[3]), gr = !v; let ok, D, why; if (gr) { const j = P.findIndex((p, q) => q && p[1] <= P[q - 1][1]); ok = j < 0; if (ok) return w.push(0); why = `From ${Xn(P[j - 1][0])} to ${Xn(P[j][0])} the line goes ${o('down')}`; D = { ar: [{ a: P[j - 1], b: P[j], c: 'o' }], lx: { [P[j - 1][0]]: 'o', [P[j][0]]: 'o' } }; } else { ok = val(x) === v; why = `${Xn(x)}: go up, then across. It is ${g(u(val(x)))}`; D = { lx: { [x]: 'y' }, ar: [up(x, val(x)), acr(x, val(x))], ly: { [val(x)]: 'g' } }; } const W = ok ? 'True' : 'False'; w.push(W); L.push({ say: `${why}. Sentence ${i + 1} is ${a(W)}.`, D: base(Object.assign(D, { foot: foot(w.map((t, n) => `${n + 1} ${t}`).join(', ')) })) }); }); if (w.some((t, i) => !t || t.toLowerCase() !== as[i])) return null; L[L.length - 1].say += SM.end('The line shows the height each year.', `<b>Down</b> means it got shorter.`); return out('truefalse', ask('1, 2, 3:', w.join(', ')), GA); } }
      if ((m = Q.match(/(?:height|value).*? (?:on|in) (?:day|year) (\d+)/)) && !yn) { const x = +m[1], v = val(x); if (!at(x) || I.exact && !nums.includes(v)) return null; readXY(x); L.push({ say: `Go ${g('across')} to the scale. It is ${a(u(v))}.` + SM.end('Go up from the bottom, then across to the side.', `${cap(Xn(x))} is <b>${u(v)}</b>.`), D: base({ lx: { [x]: 'y' }, ar: [up(x, v), acr(x, v)], ly: { [v]: 'a' }, foot: foot(u(v)) }) }); return out('read', ask(`${cap(Xn(x))} =`, u(v)), GA); }
      if (/stop/.test(near) && P.length === 2 && P[0][1] === P[1][1]) { const [p, q] = P, v = p[1]; L.push({ say: `At ${o(Xn(p[0]))} the distance is ${o(u(v))}.`, D: base({ lx: { [p[0]]: 'o' }, ar: [up(p[0], v), acr(p[0], v)], ly: { [v]: 'o' } }) }, { say: `At ${g(Xn(q[0]))} it is still ${g(u(v))}.`, D: base({ lx: { [p[0]]: 'o', [q[0]]: 'g' }, ar: [up(q[0], v), acr(q[0], v)], ly: { [v]: 'g' } }) }, { say: `The line is flat. The distance did not change. The ${/cyclist/.test(Q) ? 'cyclist' : 'bike'} ${a('stopped')}.` + SM.end(`${v} − ${v} = 0 ${U}.`, 'A flat line means <b>no change</b>.'), D: base({ lx: { [p[0]]: 'o', [q[0]]: 'g' }, ly: { [v]: 'a' }, lc: 'a', foot: foot(`${v} − ${v} = 0 ${U}: it stopped`) }) }); return out('flat', ask('A flat line means it', 'stopped'), GA); }
      if ((m = Q.match(/at (\d+ [ap]m)/)) && xl) { const i = xl.indexOf(m[1]), v = i >= 0 && P[i][1], wd = (Q.match(/how many (\w+)/) || [])[1]; if (i < 0) return null; const X = xl[i], x = i + 1; GA.yt = wd; L.push({ say: `Find ${y(X)} at the bottom.`, D: base({ lx: { [x]: 'y' } }) }, { say: `Go ${o('up')} to the point.`, D: base({ lx: { [x]: 'y' }, ar: [up(x, v)] }) }, { say: `Go ${g('across')} to the scale. It is ${a(v)}.` + SM.end(`The table also shows ${v} under ${X}.`, `At ${X} there are <b>${v} ${wd}</b>.`), D: base({ lx: { [x]: 'y' }, ar: [up(x, v), acr(x, v)], ly: { [v]: 'a' }, foot: foot(`${v} ${wd}`) }) }); return out('read', ask(`${wd[0].toUpperCase() + wd.slice(1)} at ${X} =`, v), GA); }
    }
    if ((() => { const m = Q.match(/tank has (\d+) liters?\. (\d+) liters? leak out each hour/); if (!m) return false; const v0 = +m[1], d = +m[2], n = v0 / d; if (n % 1 || n > 8 || !nums.includes(n)) return false; GA.yt = 'liters'; GA.xt = 'hour'; const R = Array.from({ length: n + 1 }, (_, i) => [i, v0 - d * i]), D = (k, X) => Object.assign({ pts: R.slice(0, k + 1).map((p, i) => ({ p, c: i === k ? 'o' : 'n' })), line: R.slice(0, k + 1), lc: 'n' }, X); L.push({ say: `At hour 0 there are ${y(v0 + ' liters')}.`, D: D(0, { ly: { [v0]: 'y' } }) }); for (let i = 1; i <= Math.min(3, n - 1); i++) L.push({ say: `Hour ${i}: ${v0 - d * (i - 1)} − ${d} = ${o(v0 - d * i + ' liters')}.`, D: D(i, { ly: { [v0 - d * i]: 'o' }, lx: { [i]: 'o' } }) }); L.push({ say: `Keep taking away ${d}. The tank is empty at ${a('hour ' + n)}.` + SM.end(`${v0} ÷ ${d} = ${n}.`, `The tank is empty after <b>${n} hours</b>.`), D: D(n, { lx: { [n]: 'a' }, ly: { 0: 'a' }, foot: foot(`${v0} ÷ ${d} = ${n} hours`) }) }); return true; })()) return out('tank', ask('The tank is empty at hour', L.length && String(+Q.match(/tank has (\d+)/)[1] / +Q.match(/(\d+) liters? leak/)[1])), GA);
    if (/draw a line graph|plot the points\. join/.test(Q) && P.length > 1 && P.length < 6) { const D = (k, X) => Object.assign({ pts: P.slice(0, k).map((p, i) => ({ p, c: i === k - 1 && !(X && X.line) ? 'o' : 'n', t: 1 })) }, X), un = (yt.match(/\(([^)]+)\)/) || [])[1]; P.forEach((p, i) => { const nx = GA.xl ? GA.xl[i] : p[0]; L.push({ say: i ? `${o('Across')} to ${nx}, then ${g('up')} to ${p[1]}.` : `Read the table: ${y(nx)} and ${y(p[1])}. Go ${o('across')} to ${nx}, then ${g('up')} to ${p[1]}.`, D: D(i + 1, { ar: [{ a: ['L', 0], b: [p[0], 0], c: 'o' }, { a: [p[0], 0], b: p, c: 'g' }], lx: { [p[0]]: 'o' }, ly: { [p[1]]: 'g' } }) }); }); L.push({ say: `Join the points in order with ${a('straight lines')}.` + SM.end('The first number goes across. The second goes up.', 'Across, then up. <b>Join the points.</b>'), D: D(P.length, { line: P, lc: 'a' }) }); void un; return out('plot', () => `${op('Plot the points and join them')}`, GA); }

    /* ---- pairs and corners on the coordinate grid ---- */
    const GG = X => { const all = P.map(p => p).concat(X || []), mx = Math.max(...all.map(p => p[0])), my = Math.max(...all.map(p => p[1])), one = mx <= 13 && my <= 11; return { kind: 'geo', nx: one ? Math.max(mx + 1, 10) : null, ny: one ? Math.max(my + (my < 11 ? 1 : 0), 10) : null, all }; }, G0 = GG(), walk = p => [p[0] ? { a: [0, 0], b: [p[0], 0], c: 'o' } : null, p[1] ? { a: [p[0], 0], b: p, c: 'g' } : null].filter(Boolean), go = p => p[0] === 0 && p[1] === 0 ? 'Start at 0. Do not move' : p[0] === 0 ? `Across 0. ${g('Up ' + p[1])}` : p[1] === 0 ? `${o('Across ' + p[0])}. Up 0` : `${o('Across ' + p[0])}, then ${g('up ' + p[1])}`;
    /* pairs from the columns of a table */
    if (/ordered pair from each column|write the pairs, then plot/.test(Q)) { if (P.length < 4 || !P.every(p => hasP(p) || p[0] + p[1] === 0)) return null; const D = (k, X) => Object.assign({ pts: P.slice(0, k).map((p, i) => ({ p, c: i === k - 1 ? 'a' : 'n' })), notes: P.map((p, i) => ({ t: i < k ? pt(p) : `x = ${p[0]}, y = ${p[1]}`, c: i < k ? 'a' : 'n' })) }, X); L.push({ say: `Each column has an ${o('x')} and a ${g('y')}. Column 1: x is ${o(P[0][0])}, y is ${g(P[0][1])}.`, D: D(0) }, { say: `Write x first, then y: ${a(pt(P[0]))}. Plot it.`, D: D(1) }, { say: `Column 2: ${a(pt(P[1]))}. Go ${o('across ' + P[1][0])}, then ${g('up ' + P[1][1])}.`, D: D(2, { ar: walk(P[1]) }) }, { say: `Do the same for every column: ${a(P.slice(2).map(pt).join(', '))}.`, D: D(P.length) }, { say: `The points make a ${a('straight line')}.` + SM.end('x goes across. y goes up.', 'Write <b>x first, then y</b>.'), D: D(P.length, { line: P, lc: 'a' }) }); return out('pairs', ask('A pair is', '(x, y)'), G0); }
    if (/say what you notice/.test(Q) && txtP.length > 3) { const k = P.filter(p => p[0]).map(p => p[1] / p[0]), n = k[0]; if (!k.every(v => v === n)) return null; const D = X => Object.assign({ pts: P.map(p => ({ p, c: 'o', t: 0 })) }, X); L.push({ say: `Plot each point. Go ${o('across')}, then ${g('up')}.`, D: { pts: P.slice(0, 2).map(p => ({ p, c: 'o', t: 1 })), ar: walk(P[1]) } }, { say: 'Plot all the other points.', D: D() }, { say: `Join them. They make a ${a('straight line')}.`, D: D({ line: P, lc: 'a' }) }, { say: `Look at each pair: y is ${a(n + ' times')} x.` + SM.end(`${P.slice(2, 5).map(p => `${n} × ${p[0]} = ${p[1]}`).join(', ')}.`, `y is <b>${n} times</b> x.`), D: D({ line: P, lc: 'a', notes: P.slice(1).map(p => ({ t: `${n} × ${p[0]} = ${p[1]}`, c: 'a' })) }) }); return out('notice', ask('The points make a', 'straight line'), G0); }
    if (/next pair/.test(Q) && txtP.length > 2) { const R = txtP.map(q => q.p), l = R[R.length - 1], dx = l[0] - R[R.length - 2][0], dy = l[1] - R[R.length - 2][1], nxp = [l[0] + dx, l[1] + dy]; if (!hasP(nxp)) return null; const D = X => Object.assign({ pts: R.map(p => ({ p, c: 'n' })), line: R, lc: 'n' }, X), st = (X) => D(Object.assign({ ar: [{ a: l, b: [l[0] + dx, l[1]], c: 'o' }, { a: [l[0] + dx, l[1]], b: nxp, c: 'g' }] }, X)); L.push({ say: `Plot the ${R.length} points and join them.`, D: D({ notes: R.map(p => ({ t: pt(p), c: 'n' })) }) }, { say: `Each time, x goes up ${o(dx)} and y goes up ${g(dy)}.`, D: st({ notes: [{ t: `x: + ${dx}`, c: 'o' }, { t: `y: + ${dy}`, c: 'g' }] }) }, { say: `${l[0]} + ${dx} = ${nxp[0]} and ${l[1]} + ${dy} = ${nxp[1]}. The next pair is ${a(pt(nxp))}.` + SM.end('Every pair goes up by the same amounts.', `The next pair is <b>${pt(nxp)}</b>.`), D: Object.assign(st({ notes: [{ t: `${l[0]} + ${dx} = ${nxp[0]}`, c: 'o' }, { t: `${l[1]} + ${dy} = ${nxp[1]}`, c: 'g' }, { t: pt(nxp), c: 'a' }] }), { pts: R.map(p => ({ p, c: 'n' })).concat([{ p: nxp, c: 'a' }]) }) }); return out('next', ask('Next pair:', pt(nxp)), GG(R.concat([nxp]))); }
    { const m = Q.match(/says (?:the pair (?:from the (\d)\w\w column|for term (\d)) is )?\((\d+), (\d+)\)/); if (m && YN === 'No' && (m[2] || /column|table/.test(Q))) { const c = [+m[3], +m[4]], R = (m[2] && P.find(p => p[0] === c[1] && p[1] === c[0])) || P.find(p => !same(p, c)); if (!R || !hasP(R)) return null; const sw = c[0] === R[1] && c[1] === R[0], sx = c[0] === R[0], who = I.claim ? I.claim.who : 'The claim', col = m[1] ? 'column ' + m[1] : m[2] ? 'term ' + m[2] : `the column with ${R[0]} and ${R[1]}`; L.push({ say: `Look at ${y(col)}. x is ${o(R[0])}. y is ${g(R[1])}.`, D: { notes: [{ t: `x = ${R[0]}`, c: 'o' }, { t: `y = ${R[1]}`, c: 'g' }] } }, { say: `Write x first, then y: ${g(pt(R))}. ${o('Across ' + R[0])}, ${g('up ' + R[1])}.`, D: { pts: [{ p: R, c: 'g', t: 1 }], ar: walk(R), notes: [{ t: `x = ${R[0]}`, c: 'o' }, { t: `y = ${R[1]}`, c: 'g' }, { t: pt(R), c: 'g' }] } }, { say: `${pt(c)} is a different point. ${a('No')}. The pair is ${a(pt(R))}.` + SM.end(sw ? `${pt(c)} has x and y in the wrong order.` : sx ? `The y is ${R[1]}, not ${c[1]}.` : 'x and y must come from the same column.', 'Write <b>x first, then y</b>.'), D: { pts: [{ p: R, c: 'a', t: 1 }, { p: c, c: 'n', t: 1 }], notes: [{ t: 'No', c: 'a' }, { t: 'The pair is ' + pt(R), c: 'a' }] } }); void who; return out('claim', ask('Is it right?', 'No'), G0); } }
    { const m = Q.match(/says this point is \((\d+), (\d+)\)/); if (m && yn) { const c = [+m[1], +m[2]], R = P.find(p => !same(p, c)); if (!R || YN !== 'No' || !hasP(R)) return null; L.push({ say: 'Start at 0. Find the point.', D: { pts: [{ p: R, n: 'T', c: 'n' }] } }, { say: `Go ${o('across ' + R[0])}, then ${g('up ' + R[1])}.`, D: { pts: [{ p: R, n: 'T', c: 'n' }], ar: walk(R), notes: [{ t: `across ${R[0]}`, c: 'o' }, { t: `up ${R[1]}`, c: 'g' }] } }, { say: `The point is ${a(pt(R))}, not ${pt(c)}. ${a('No')}.` + SM.end('The across number comes first.', `<b>Across first</b>, then up.`), D: { pts: [{ p: R, n: 'T', c: 'a', t: 1 }], ar: walk(R), notes: [{ t: `across ${R[0]}`, c: 'o' }, { t: `up ${R[1]}`, c: 'g' }, { t: `No. T is ${pt(R)}`, c: 'a' }] } }); return out('claim', ask(`Is it ${pt(c)}?`, 'No'), G0); } }
    if (/write (?:the|their) coordinates/.test(Q)) { const R = [...I.answer.matchAll(/([A-Z]) ?\((\d+), ?(\d+)\)/g)].map(m => ({ n: m[1], p: [+m[2], +m[3]] })); if (R.length < 1 || R.length > 3 || !R.every(r => P.some(p => same(p, r.p)))) return null; const D = (k, X) => Object.assign({ pts: R.map((r, i) => ({ p: r.p, n: r.n, c: i < k ? 'a' : 'n' })), notes: R.slice(0, k).map(r => ({ t: `${r.n} ${pt(r.p)}`, c: 'a' })) }, X); L.push({ say: `Find point${R.length > 1 ? 's' : ''} ${R.map(r => r.n).join(', ').replace(/, ([A-Z])$/, ' and $1')}. Always start at 0.`, D: D(0) }); R.forEach((r, i) => L.push({ say: `${r.n}: ${go(r.p)}. ${r.n} is ${a(pt(r.p))}.` + (i === R.length - 1 ? SM.end('The across number comes first.', '<b>Across</b>, then <b>up</b>.') : ''), D: D(i + 1, { ar: walk(r.p) }) })); return out('coords', ask('(across, up):', R.map(r => pt(r.p)).join(' ')), G0); }
    if (/new point on the same line/.test(Q) && P.length === 2) { const [A, B2] = txtP.length === 2 ? txtP : P.map((p, i) => ({ p, n: 'AB'[i] })), fl = A.p[1] === B2.p[1], sv = fl ? 1 : 0; if (A.p[sv] !== B2.p[sv]) return null; const lo = Math.min(A.p[1 - sv], B2.p[1 - sv]), hi = Math.max(A.p[1 - sv], B2.p[1 - sv]), k = Math.round((lo + hi) / 2), N = fl ? [k, A.p[1]] : [A.p[0], k], v = A.p[sv], w = fl ? 'up' : 'across', D = X => Object.assign({ pts: [A, B2].map(q => ({ p: q.p, n: q.n, c: 'y', t: 1 })) }, X); if (k === lo || k === hi) return null; L.push({ say: `Plot ${y(`${A.n} ${pt(A.p)}`)} and ${y(`${B2.n} ${pt(B2.p)}`)}.`, D: D() }, { say: `Join them. Both points are ${g(`${w} ${v}`)}.`, D: D({ line: [A.p, B2.p], lc: 'g', notes: [{ t: `${w} ${v}`, c: 'g' }] }) }, { say: `Every point on this line has ${fl ? 'y' : 'x'} = ${v}. One new point is ${a(pt(N))}.` + SM.end(`Any point with ${fl ? 'y' : 'x'} = ${v} is correct.`, `The line keeps <b>${fl ? 'y' : 'x'} = ${v}</b>.`), D: Object.assign(D({ line: [A.p, B2.p], lc: 'g', notes: [{ t: `${w} ${v}`, c: 'g' }, { t: 'New ' + pt(N), c: 'a' }] }), { pts: [A, B2].map(q => ({ p: q.p, n: q.n, c: 'y' })).concat([{ p: N, c: 'a', t: 1 }]) }) }); return out('sameline', ask('A new point:', pt(N)), G0); }
    if (!/red corner/.test(Q) && /corners of a rectangle|rectangle are (?:plotted|shown)/.test(Q) && P.length === 3) { const once = k => P.map(p => p[k]).find(v => P.filter(q => q[k] === v).length === 1), N = [once(0), once(1)], mid = P.find(p => p[0] !== N[0] && p[1] !== N[1]); if (N.some(v => v == null) || !mid || !hasP(N)) return null; const O = P.filter(p => p !== mid), px = O.find(p => p[0] === N[0]), py = O.find(p => p[1] === N[1]), D = X => Object.assign({ pts: P.map(p => ({ p, c: 'y', t: 1 })) }, X), two = { line: [O[0], mid, O[1]], lc: 'n' }; if (!px || !py) return null; L.push({ say: `Plot the 3 corners: ${P.map(p => y(pt(p))).join(' ')}.`, D: D() }, { say: 'Join them. 2 sides of the rectangle are done.', D: D(two) }, { say: `The 4th corner is in line with ${o(pt(px))}. So x is ${o(N[0])}.`, D: D(Object.assign({ ar: [{ a: px, b: N, c: 'o' }], notes: [{ t: `x = ${N[0]}`, c: 'o' }] }, two)) }, { say: `It is also in line with ${g(pt(py))}. So y is ${g(N[1])}. The corner is ${a(pt(N))}.` + SM.end('Opposite sides of a rectangle are parallel.', `The 4th corner is <b>${pt(N)}</b>.`), D: Object.assign(D(Object.assign({ ar: [{ a: px, b: N, c: 'o' }, { a: py, b: N, c: 'g' }], notes: [{ t: `x = ${N[0]}`, c: 'o' }, { t: `y = ${N[1]}`, c: 'g' }, { t: pt(N), c: 'a' }] }, two)), { pts: P.map(p => ({ p, c: 'y' })).concat([{ p: N, c: 'a', t: 1 }]) }) }); return out('corner', ask('The 4th corner =', pt(N)), G0); }
    if (/find the red corner/.test(Q) && txtP.length === 2) { const [A, B2] = txtP.map(q => q.p), N = [[A[0], B2[1]], [B2[0], A[1]]].find(hasP); if (!N) return null; const O3 = same(N, [A[0], B2[1]]) ? [B2[0], A[1]] : [A[0], B2[1]], sx = N[0] === A[0] ? A : B2, sy = sx === A ? B2 : A, D = X => Object.assign({ pts: [A, B2].map(p => ({ p, c: 'y', t: 1 })), line: [A, O3, B2, N], close: 1, lc: 'n' }, X); L.push({ say: `The rectangle has corners ${y(pt(A))} and ${y(pt(B2))}.`, D: D() }, { say: `The red corner is in line with ${o(pt(sx))}. So x is ${o(N[0])}.`, D: D({ ar: [{ a: sx, b: N, c: 'o' }], notes: [{ t: `x = ${N[0]}`, c: 'o' }] }) }, { say: `It is also in line with ${g(pt(sy))}. So y is ${g(N[1])}. The red corner is ${a(pt(N))}.` + SM.end('Sides of a rectangle go straight across and up.', `The corner is <b>${pt(N)}</b>.`), D: Object.assign(D({ ar: [{ a: sx, b: N, c: 'o' }, { a: sy, b: N, c: 'g' }], notes: [{ t: `x = ${N[0]}`, c: 'o' }, { t: `y = ${N[1]}`, c: 'g' }, { t: pt(N), c: 'a' }] }), { pts: [A, B2].map(p => ({ p, c: 'y' })).concat([{ p: N, c: 'a', t: 1 }]) }) }); return out('corner', ask('The red corner =', pt(N)), GG([N])); }
    if (/2 corners of a square/.test(Q) && P.length === 2 && P[0][0] === P[1][0]) { const [A, B2] = P, d = Math.abs(A[1] - B2[1]), N = [[A[0] + d, A[1]], [B2[0] + d, B2[1]]]; if (!N.every(hasP)) return null; const D = X => Object.assign({ pts: P.map(p => ({ p, c: 'y', t: 1 })) }, X); L.push({ say: `Plot ${y(pt(A))} and ${y(pt(B2))}. Join them.`, D: D({ line: P, lc: 'n' }) }, { say: `Count this side: ${Math.max(A[1], B2[1])} − ${Math.min(A[1], B2[1])} = ${o(d)}. All 4 sides are ${o(d)}.`, D: D({ line: P, lc: 'o', notes: [{ t: `side = ${d}`, c: 'o' }] }) }, { say: `Go ${g('across ' + d)} from each corner.`, D: D({ line: P, lc: 'o', ar: [{ a: A, b: N[0], c: 'g' }, { a: B2, b: N[1], c: 'g' }], notes: [{ t: `side = ${d}`, c: 'o' }, { t: `across ${d}`, c: 'g' }] }) }, { say: `The other corners are ${a(pt(N[0]))} and ${a(pt(N[1]))}.` + SM.end(A[0] >= d ? `Back ${d} is also correct: ${pt([A[0] - d, A[1]])} and ${pt([B2[0] - d, B2[1]])}.` : 'A square has 4 equal sides.', `<b>${pt(N[0])}</b> and <b>${pt(N[1])}</b>.`), D: { pts: P.map(p => ({ p, c: 'y' })).concat(N.map(p => ({ p, c: 'a', t: 1 }))), line: [A, B2, N[1], N[0]], close: 1, lc: 'a', notes: [{ t: `side = ${d}`, c: 'o' }, { t: pt(N[0]), c: 'a' }, { t: pt(N[1]), c: 'a' }] } }); return out('square', ask('Other corners:', N.map(pt).join(' ')), GG(N)); }
    if (/plot a|plot \(/.test(Q) && txtP.length > 1 && txtP.length < 5) { const R = txtP, nm = /name the shape/.test(Q), rt = R.length === 3 && R.findIndex((r, i) => { const [p, q] = R.filter((_, k) => k !== i).map(z => z.p); return (p[0] - r.p[0]) * (q[0] - r.p[0]) + (p[1] - r.p[1]) * (q[1] - r.p[1]) === 0; }), join = /join/.test(Q); if (nm && !(rt >= 0 && /right/.test(near))) return null; const D = (k, X) => Object.assign({ pts: R.slice(0, k).map((r, i) => ({ p: r.p, n: r.n, c: i === k - 1 && !(X && X.line) ? 'a' : 'n' })), notes: R.slice(0, k).map(r => ({ t: `${r.n} ${pt(r.p)}`, c: 'n' })) }, X); R.forEach((r, i) => L.push({ say: `${r.n ? r.n + ': ' : ''}${go(r.p)}. Plot ${a(pt(r.p))}.` + (!join && i === R.length - 1 ? SM.end('The first number goes across. The second goes up.', '<b>Across</b>, then <b>up</b>.') : ''), D: D(i + 1, { ar: walk(r.p) }) })); if (join) L.push({ say: nm ? `Join the points in order. It has 3 sides and 1 right angle at ${R[rt].n}. It is a ${a('right triangle')}.` + SM.end('2 sides meet at a square corner.', 'It is a <b>right triangle</b>.') : `Join the points in order.` + SM.end('The first number goes across. The second goes up.', 'Across, then up. <b>Join the points.</b>'), D: D(R.length, { line: R.map(r => r.p), close: nm, lc: 'a', notes: R.map(r => ({ t: `${r.n} ${pt(r.p)}`, c: 'n' })).concat(nm ? [{ t: 'right triangle', c: 'a' }] : []) }) }); return out('plot', nm ? ask('The shape is a', 'right triangle') : () => op('Go across, then up'), G0); }
    return null;
  }
  // the axes: ticks, their labels and the scale of the picture
  function geoD(AX, P) {
    if (AX.kind === 'data') { const xs = AX.xs || Array.from({ length: Math.max(...P.map(p => p[0])) + 1 }, (_, i) => i), Y = axis(P.map(p => p[1])), n = xs.length, L = 66, R = 590, T = 42, B0 = 208, gap = AX.xs ? (R - L) / (n + 0.4) : (R - L) / (n - 0.6), X = v => v === 'L' ? L : AX.xs ? L + (xs.indexOf(v) < 0 ? 0 : (xs.indexOf(v) + 0.7) * gap) : L + v * gap; return { X, Y: v => B0 - v / (Y.st * Y.n) * (B0 - T), L, R, T, B0, xt: xs.map((v, i) => [v, AX.xl ? AX.xl[i] : v]), yt: Array.from({ length: Y.n + 1 }, (_, i) => i * Y.st) }; }
    const A = AX.nx ? { st: 1, n: AX.nx } : axis(AX.all.map(p => p[0])), Y = AX.ny ? { st: 1, n: AX.ny } : axis(AX.all.map(p => p[1])), T = 26, B0 = 280, L = 52, q = Math.min((B0 - T) / Y.n, 360 / A.n), top = B0 - q * Y.n; return { X: v => v === 'L' ? L : L + v / A.st * q, Y: v => B0 - v / Y.st * q, L, R: L + q * A.n, T: top, B0, xt: Array.from({ length: A.n + 1 }, (_, i) => [i * A.st, i * A.st]), yt: Array.from({ length: Y.n + 1 }, (_, i) => i * Y.st) };
  }
  function drawDm(ctx, D) {
    const { PAL, txt, foot, box } = dq(), AX = D.AX, isG = AX.kind === 'geo', G = geoD(AX, ctx.s.pts), { X, Y, L: X0, R, T, B0 } = G, col = c => c === 'n' ? '#1d2733' : PAL[c][1]; let g = '';
    G.xt.forEach(([v]) => { if (X(v) > X0) g += `<path d="M${X(v)} ${T}V${B0}" stroke="#d5dbe3" stroke-width="1.5"/>`; }); G.yt.forEach(v => { if (v) g += `<path d="M${X0} ${Y(v)}H${R}" stroke="#d5dbe3" stroke-width="1.5"/>`; });
    g += `<path d="M${X0} ${T - 12}V${B0}H${R + 12}" stroke="#1d2733" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    const lit = (t, x, y, c, k) => { const w = Math.max(30, String(t).length * 12 + 12); return `<g data-lit="${k}"><rect x="${x - w / 2}" y="${y - 14}" width="${w}" height="28" rx="7" fill="${c === 'a' ? '#fff' : PAL[c][2]}" stroke="${PAL[c][1]}" stroke-width="3"/>${txt(x, y + 1, t, 20, c === 'a' ? PAL.a[1] : '')}</g>`; }, lx = D.lx || {}, ly = D.ly || {};
    const px = X(G.xt[1][0]) - X(G.xt[0][0]), py = Y(G.yt[0]) - Y(G.yt[1]), sx = !AX.xl && px < 24 && G.xt.length > 11 ? 2 : 1, sy = py < 19 ? 2 : 1;
    G.xt.forEach(([v, t], i) => { const x = X(v); if (!lx[v] && (i % sx || Object.keys(lx).some(k => Math.abs(X(+k) - x) < 24 && !AX.xl))) return; g += lx[v] ? lit(t, x, B0 + 20, lx[v], 'x' + v) : txt(x, B0 + 20, t, isG ? 17 : 19); });
    const lys = Object.keys(ly).map(Number); G.yt.forEach((v, i) => { if (!(v in ly) && i % sy) return; if (v === 0 && !isG && !(0 in ly) || v === 0 && isG) return; if (lys.some(k => k !== v && Math.abs(Y(k) - Y(v)) < 24) && !(v in ly)) return; if (!(v in ly)) g += txt(X0 - 12, Y(v), v, isG ? 17 : 19, '', 'end'); }); lys.forEach(v => { g += lit(v, X0 - 30, Y(v), ly[v], 'y' + v); });
    if (isG) g += txt(R + 26, B0, 'x', 22) + txt(X0 + 16, T - 12, 'y', 22); else g += txt(4, 12, AX.yt, 20, '', 'start') + txt(R, B0 + 45, AX.xt, 20, '', 'end');
    if (D.line && D.line.length > 1) g += `<path data-line="1" d="M${D.line.map(p => `${X(p[0]).toFixed(1)} ${Y(p[1]).toFixed(1)}`).join('L')}${D.close ? 'Z' : ''}" fill="none" stroke="${col(D.lc || 'n')}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`;
    (D.ar || []).forEach((r, i) => { const x1 = X(r.a[0]), y1 = Y(r.a[1]), x2 = X(r.b[0]), y2 = Y(r.b[1]), d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, c = col(r.c); if (!(d > 1)) return; const e = r.b[0] === 'L' ? 6 : 11, ex = x2 - ux * e, ey = y2 - uy * e; g += `<path data-ar="${i}" d="M${x1.toFixed(1)} ${y1.toFixed(1)}L${ex.toFixed(1)} ${ey.toFixed(1)}" stroke="${c}" stroke-width="6" ${r.dash ? 'stroke-dasharray="8 8"' : ''} stroke-linecap="round" fill="none"/>`; if (!r.dash && d > 24) g += `<path data-hd="${i}" d="M${(ex - ux * 11 - uy * 9).toFixed(1)} ${(ey - uy * 11 + ux * 9).toFixed(1)}L${ex.toFixed(1)} ${ey.toFixed(1)}L${(ex - ux * 11 + uy * 9).toFixed(1)} ${(ey - uy * 11 - ux * 9).toFixed(1)}" stroke="${c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`; });
    const used = []; (D.pts || []).forEach((q, i) => { const x = X(q.p[0]), yy = Y(q.p[1]), t = [q.n, q.t && isG ? pt(q.p) : ''].filter(Boolean).join(' '), w = t.length * 10.5, rt = x + 14 + w < (isG ? R + 60 : 616), hit = used.some(z => Math.abs(z[0] - x) < w + 20 && Math.abs(z[1] - (yy - 18)) < 20); used.push([x, yy - 18]); g += `<g data-pt2="${q.p}"><circle cx="${x.toFixed(1)}" cy="${yy.toFixed(1)}" r="8" fill="${col(q.c)}" stroke="#fff" stroke-width="2"/>${t ? txt(rt ? x + 11 : x - 11, hit ? yy + 18 : yy - 16, t, 19, q.c === 'y' ? '#1d2733' : col(q.c), rt ? 'start' : 'end', 'stroke="#fff" stroke-width="5" paint-order="stroke"') : ''}</g>`; void i; });
    if (isG && D.notes) { const n = D.notes.length, cx = (R + 40 + DW) / 2, h = Math.min(48, 260 / n - 8), w = DW - R - 52; D.notes.forEach((z, i) => { g += box(cx, 150 + (i - (n - 1) / 2) * (h + 8), w, h, z.t, Math.min(26, (w - 16) / (z.t.length * 0.58), h * 0.62), z.c, `data-nt="${i}"`); }); }
    { const at = (p, r) => [X(p[0]) - r, Y(p[1]) - r, 2 * r, 2 * r]; ctx._cells = { at, x: G.xt.filter((q, j) => !(j % sx)).map(([v]) => ({ id: v, r: [X(v) - 26, B0 - 16, 52, 42] })), y: G.yt.filter((v, j) => !(j % sy)).map(v => ({ id: v, r: [X0 - 52, Y(v) - 13, 48, 26] })) }; }
    const H = isG ? DH : 316; ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="Graph">${g}${foot(D, DW, H)}</svg>`; size(ctx, DW, H);
  }
  const moveDm = (D, P) => (q, svg) => { const all = k => [...svg.querySelectorAll(`[data-${k}]`)], was = P || {}, js = JSON.stringify, lit = (e, X) => { const k = e.dataset.lit, a0 = k[0] === 'x' ? 'lx' : 'ly', v = k.slice(1); return !(X[a0] && X[a0][v] === D[a0][v]); };
    if (!P) q.fade([...svg.querySelectorAll('text, circle')], { ms: 400 }); const L = all('lit').filter(e => lit(e, was)), xs = L.filter(e => e.dataset.lit[0] === 'x'), ys = L.filter(e => e.dataset.lit[0] === 'y'), fromY = (D.ar || []).some(r => r.a[0] === 'L' && r.a[1] !== 0) || !D.ar, np = all('pt2').filter(e => !(was.pts || []).some(p => String(p.p) === e.dataset.pt2)), late = [];
    if (fromY) { if (ys.length) q.appear(ys); } else if (xs.length) q.appear(xs); if (np.length > 1 || np.length && !D.ar) q.appear(np, { gap: 250 }); else if (np.length) late.push(np[0]);
    (D.ar || []).forEach((r, i) => { if ((was.ar || []).some(z => js(z) === js(r))) return; const p = svg.querySelector(`[data-ar="${i}"]`), h = svg.querySelector(`[data-hd="${i}"]`); if (p) q.draw(p, { ms: 700 }); if (h) q.fade(h, { ms: 120 }); }); if (late.length) q.appear(late);
    if (D.line && js([D.line, D.close, D.lc]) !== js([was.line, was.close, was.lc]) && P) { const l = svg.querySelector('[data-line]'); if (l) q.draw(l, { ms: 1100 }); }
    if (fromY) { if (xs.length) q.appear(xs); } else if (ys.length) q.appear(ys); const nt = all('nt').filter(e => js((was.notes || [])[+e.dataset.nt]) !== js(D.notes[+e.dataset.nt])); if (nt.length) q.appear(nt, { gap: 250 }); if (D.foot && js(D.foot) !== js(was.foot)) q.fade(all('foot'), { ms: 500 }); return q; };
/*DM*/
  const def = {
    key: 'linegraph', title: 'Plot and join', icon: '📈', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-linegraph', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      const s = parse(cfg); let t = ''; try { t = TK.textOf(TK.probEl()) || ''; } catch (e) { t = ''; }
      s.cov = /write (the|their) coordinates/i.test(t) ? 1 : 0;   // the coordinates are the answer: dots on the grid, no numbers until tapped
      // a graph the problem gives (named axes, no "plot"): it opens drawn, with no numbers on the points (reading them is the work)
      if (!s.cov && (cfg.title || cfg.ylabel) && !cfg.plot && s.pts.length > 1) { s.giv = 1; s.plotted = s.pts.map(p => p.slice()); s.segs = s.pts.slice(1).map((p, i) => [s.pts[i].slice(), p.slice()]); }
      return s;
    },
    fix(ctx) { const s = ctx.s; s.rev = s.rev || {}; s.plotted = s.plotted || []; s.segs = s.segs || []; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = [];
      for (let i = 0; i <= s.nx; i++) out.push(String(i * s.sx));
      for (let j = 1; j <= s.ny; j++) out.push(String(j * s.sy));
      s.plotted.forEach(p => out.push(pt(p)));
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, PB) {
      if (SM && dq()) { const pl = dq().demo(ctx, planOf(dq().info(PB), JSON.parse(ctx.start || 'null')), moveDm); if (pl) return Object.assign(pl, { hidden: true }); }
      return null;
    },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const s = ctx.s, show = ctx.mode === 'show', chips = !show && s.pts.length > 0 && !s.giv, G = geo(s, chips), fin = s.done || s.all;
      let g = `<rect x="0" y="0" width="${G.W}" height="${G.H}" fill="#fff"/>`;
      // the chips (Try it): yellow until plotted
      if (chips) {
        const cw = Math.min(130, (G.W - 20) / s.pts.length - 10), tot = s.pts.length * (cw + 10) - 10; let x = (G.W - tot) / 2;
        s.pts.forEach(p => {
          const on = s.plotted.some(q => same(p, q));
          g += `<g pointer-events="none"><rect x="${x}" y="10" width="${cw}" height="44" rx="12" fill="${on ? '#fff' : C_Y}" stroke="${on ? INK : C_YB}" stroke-width="3"/><text x="${x + cw / 2}" y="33" text-anchor="middle" dominant-baseline="middle" font-size="${Math.min(24, cw / 5.2)}" font-weight="800" fill="${INK}">${on ? '✓ ' : ''}${s.cov && !on ? '( ?, ? )' : pt(p)}</text></g>`;
          x += cw + 10;
        });
      }
      // the grid, the axes (bold, with arrows), the numbers on the lines
      g += `<rect x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}" fill="#fbfcfe"/>`;
      for (let i = 0; i <= s.nx; i++) g += `<line x1="${G.bx + i * G.q}" y1="${G.by}" x2="${G.bx + i * G.q}" y2="${G.by + G.gh}" stroke="#cfd6df" stroke-width="2"/>`;
      for (let j = 0; j <= s.ny; j++) g += `<line x1="${G.bx}" y1="${G.by + j * G.q}" x2="${G.bx + G.gw}" y2="${G.by + j * G.q}" stroke="#cfd6df" stroke-width="2"/>`;
      g += arrow(G.bx, G.by + G.gh, G.bx + G.gw + 40, G.by + G.gh, INK, 5) + arrow(G.bx, G.by + G.gh, G.bx, G.by - 34, INK, 5);
      g += `<text x="${G.bx + G.gw + 44}" y="${G.by + G.gh + 32}" font-size="28" font-weight="800" font-style="italic" fill="${INK}" text-anchor="middle">${s.giv && s.xu ? '' : 'x'}</text><text x="${G.bx - 26}" y="${G.by - 22}" font-size="28" font-weight="800" font-style="italic" fill="${INK}" text-anchor="middle">${s.giv && s.yu ? '' : 'y'}</text>`;
      if (s.giv) g += `<text x="${G.bx + G.gw}" y="${G.by + G.gh + 54}" font-size="24" font-weight="800" fill="${INK}" text-anchor="end">${esc(s.xu)}</text><text x="${G.bx + 12}" y="${G.by - 18}" font-size="24" font-weight="800" fill="${INK}">${esc(s.yu)}</text>`;
      const fs = clamp(G.q * 0.42, 15, 24);
      for (let i = 0; i <= s.nx; i++) g += `<text x="${G.bx + i * G.q}" y="${G.by + G.gh + 28}" font-size="${fs}" font-weight="700" fill="${INK}" text-anchor="middle" dominant-baseline="middle">${i * s.sx}</text>`;
      for (let j = 1; j <= s.ny; j++) g += `<text x="${G.bx - 14}" y="${G.by + G.gh - j * G.q}" font-size="${fs}" font-weight="700" fill="${INK}" text-anchor="end" dominant-baseline="middle">${j * s.sy}</text>`;
      // the crossings (tap targets)
      for (let i = 0; i <= s.nx; i++) for (let j = 0; j <= s.ny; j++) g += `<circle data-pt="${i * s.sx}_${j * s.sy}" cx="${G.bx + i * G.q}" cy="${G.by + G.gh - j * G.q}" r="${Math.min(22, G.q * 0.45)}" fill="transparent"/>`;
      // Show me: across (yellow) then up (orange) to the point
      if (s.arw) {
        const [x, y] = s.arw, X0 = G.X(0), Y0 = G.Y(0), X = G.X(x), Y = G.Y(y);
        if (x) g += arrow(X0, Y0, X, Y0, C_YB, 8, ' data-across="1" pointer-events="none"');
        if (y) g += arrow(X, Y0, X, Y, C_OB, 8, ' data-up="1" pointer-events="none"');
      }
      // the lines: Show me's answer line (blue), the lines drawn in Try it (ink)
      if (s.line && s.pts.length > 1) g += `<polyline data-line="1" points="${s.pts.map(p => G.X(p[0]) + ',' + G.Y(p[1])).join(' ')}" fill="none" stroke="${BLUE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`;
      s.segs.forEach(([a, b]) => { g += `<line x1="${G.X(a[0])}" y1="${G.Y(a[1])}" x2="${G.X(b[0])}" y2="${G.Y(b[1])}" stroke="${INK}" stroke-width="6" stroke-linecap="round" pointer-events="none"/>`; });
      if (s.cov && !show) s.pts.forEach(p => { g += `<circle cx="${G.X(p[0])}" cy="${G.Y(p[1])}" r="12" fill="${INK}" stroke="#fff" stroke-width="3" pointer-events="none"/>`; });
      // the plotted points and their labels
      s.plotted.forEach((p, i) => {
        const X = G.X(p[0]), Y = G.Y(p[1]), now = show && (s.lit === i || s.lit === -2), col = fin ? BLUE : now ? C_OB : INK;
        // the label goes on the side away from the lines at this point (and inside the picture)
        const nb = []; const add = q => { const dx = G.X(q[0]) - X, dy = G.Y(q[1]) - Y, d = Math.hypot(dx, dy); if (d) nb.push([dx / d, dy / d]); };
        if (s.line) { const k = s.pts.findIndex(q => same(q, p)); if (k > 0) add(s.pts[k - 1]); if (k >= 0 && k < s.pts.length - 1) add(s.pts[k + 1]); }
        s.segs.forEach(([u, v]) => { if (same(u, p)) add(v); else if (same(v, p)) add(u); });
        let best = null, bs = 1e9;
        [[1, -1], [-1, -1], [1, 1], [-1, 1]].forEach(([cx, cy]) => {
          const tx = X + cx * 16, ty = Y + cy * (cy < 0 ? 16 : 34), out = (cx > 0 ? tx + 80 > G.W : tx - 80 < G.bx - 4) || ty < 18 || ty > G.by + G.gh - 6;
          const sc = (out ? 10 : 0) + Math.max(-1, ...nb.map(([ux, uy]) => (ux * cx + uy * cy) / Math.SQRT2));
          if (sc < bs - 1e-6) { bs = sc; best = [tx, ty, cx]; }
        });
        const lx = best[0], ly = best[1], anc = best[2] < 0 ? 'end' : 'start';
        g += `<g${now ? ' data-now="1" style="transform-box: fill-box; transform-origin: center"' : ''} pointer-events="none"><circle cx="${X}" cy="${Y}" r="12" fill="${col}" stroke="#fff" stroke-width="3"/>` +
          `<text x="${lx}" y="${ly}" font-size="22" font-weight="800" fill="${col}" text-anchor="${anc}" stroke="#fff" stroke-width="6" paint-order="stroke">${s.giv && s.pts.some(q => same(q, p)) ? '' : pt(p)}</text></g>`;
      });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Grid to plot and join points">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-pt]',
    partLabel: (ctx, el) => { const [x, y] = el.dataset.pt.split('_'); return `Point (${x}, ${y})`; },
    near(ctx, p) { const s = ctx.s, G = geo(s, ctx.mode !== 'show' && s.pts.length > 0 && !s.giv), i = clamp(Math.round((p[0] - G.bx) / G.q), 0, s.nx), j = clamp(Math.round((G.by + G.gh - p[1]) / G.q), 0, s.ny); return [i * s.sx, j * s.sy]; },
    tap(ctx, el) {
      if (ctx.mode === 'show') return;
      const c = el.closest && el.closest('[data-pt]'); if (!c) return;
      const s = ctx.s, p = c.dataset.pt.split('_').map(Number), k = s.plotted.findIndex(q => same(q, p));
      ctx.act(() => {
        if (k >= 0) { s.plotted.splice(k, 1); s.segs = s.segs.filter(([a, b]) => !same(a, p) && !same(b, p)); }
        else s.plotted.push(p);
      });
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const tmp = () => ctx.v.box.querySelector('#lg-tmp');
      window.AwsajW1.gestures(ctx, {
        grab: el => { if (ctx.mode === 'show') return null; const c = el.closest && el.closest('[data-pt]'); if (!c) return null; const p = c.dataset.pt.split('_').map(Number); return ctx.s.plotted.some(q => same(q, p)) ? { a: p } : null; },
        over: (ref, p) => {
          const s = ctx.s, G = geo(s, s.pts.length > 0 && !s.giv), b = def.near(ctx, p), svg = ctx.svg && ctx.svg(); let l = tmp();
          if (svg && !l) { l = document.createElementNS(NS, 'line'); l.id = 'lg-tmp'; l.setAttribute('stroke', C_OB); l.setAttribute('stroke-width', 6); l.setAttribute('stroke-dasharray', '12 9'); l.setAttribute('stroke-linecap', 'round'); l.setAttribute('pointer-events', 'none'); svg.appendChild(l); }
          if (l) { l.setAttribute('x1', G.X(ref.a[0])); l.setAttribute('y1', G.Y(ref.a[1])); l.setAttribute('x2', G.X(b[0])); l.setAttribute('y2', G.Y(b[1])); }
          return { text: same(b, ref.a) ? '' : `To ${pt(b)}`, go: !same(b, ref.a) };
        },
        drop: (ref, p) => {
          const s = ctx.s, b = def.near(ctx, p), a = ref.a; if (tmp()) tmp().remove();
          if (same(a, b)) return ctx.draw();
          ctx.act(() => {
            if (!s.plotted.some(q => same(q, b))) s.plotted.push(b);
            const k = s.segs.findIndex(([u, v]) => (same(u, a) && same(v, b)) || (same(u, b) && same(v, a)));
            if (k >= 0) s.segs.splice(k, 1); else s.segs.push([a, b]);
          });
        },
        noRing: () => true,
      });
    },
    summary: ctx => ({ pts: ctx.s.pts, plotted: ctx.s.plotted, segs: ctx.s.segs.length, step: [ctx.s.sx, ctx.s.sy] }),
    help: [{ demo: 'tap', say: 'Tap a crossing to plot a point: across first, then up. Drag from one point to the next to join them.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Say "Across, then up" before each point.', 'Ask "Which number tells how far across?"'],
    coach: [HELPBTN],
    axis,
  };
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);   // the set-up field job: 'grid' (a line graph worked step by step; its fields: tk/gridmap.js)
/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js): tap the place on the axis, tap the point, plot a point on the crossing */
  const AT = window.AwsajDataTap;
  // the crossings, when the picture is big enough to touch them
  const CROSS = (c, p, z) => { const G = geoD(c.D.AX, c.s.pts), xs = G.xt.map(q => q[0]), ys = G.yt, w = (G.X(xs[1]) - G.X(xs[0])) / 2, h = (G.Y(ys[0]) - G.Y(ys[1])) / 2; if (!ys.includes(p[1]) || !xs.includes(p[0]) || Math.min(w, h) * 2 * z < 28) return null; return xs.flatMap(x => ys.map(y => ({ id: x + ',' + y, r: [G.X(x) - w, G.Y(y) - h, 2 * w, 2 * h] }))); };
  if (AT) AT.tool(def, c => {
    if (c.s.job) return AT.job ? AT.job(c) : null;
    const { D, P, say, i, n } = c, S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), g = () => c.ctx._cells, nx = AT.fresh(D.lx, P.lx), ny = AT.fresh(D.ly, P.ly), key = p => p.join(','), sv = c.ctx.v.box.querySelector('svg'), sm = sv && sv.getScreenCTM(), z = Math.min((c.ctx.v.box.getBoundingClientRect().width || 640) / 640, sm && sm.a || 9), np = (D.pts || []).filter(q => !(P.pts || []).some(z => key(z.p) === key(q.p)));
    // the points can be tapped when each one has a clear place of its own (30 px to the next one)
    const g0 = L => { const G = geoD(c.D.AX, c.s.pts), C = L.map(p => [G.X(p[0]), G.Y(p[1])]); return C.every((a, j) => C.every((b, k) => k <= j || Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1])) * z >= 30)); };
    const find = AT.plain(S.find(t => /^(Now )?Find /.test(AT.plain(t))) || '');
    if (find && /at the bottom|on the scale|\bday|\byear|\bhour|month/.test(find) && nx.length + ny.length === 1) { const x = nx.length === 1; const G = geoD(c.D.AX, c.s.pts); if (x || /scale/.test(find) && z > .75 && Math.abs(G.Y(G.yt[0]) - G.Y(G.yt[1])) * z >= 30) return { ask: `${find} Tap it.`, cand: () => g()[x ? 'x' : 'y'], ans: [x ? nx[0] : ny[0]], ok: null, hint: x ? 'Read the names along the bottom.' : 'Read the numbers up the side.' }; }
    if (/^Go (up|across) to the (line|point)\.?/.test(say) && np.length <= 1 && (D.line || []).length > 1) { const last = (D.ar || []).slice(-1)[0], t = np.length ? np[0].p : last && last.b, hit = t && D.line.find(p => key(p) === key(t)); if (hit && g0(D.line)) return { ask: `${S[0]} Tap the point.`, cand: () => D.line.map(p => ({ id: key(p), r: g().at(p, 24) })), ans: [key(hit)], hint: /up/.test(say) ? 'Go straight up from the bottom.' : 'Go straight across from the side.' }; }
    if (np.length === 1 && /\bacross\b.*\bup\b|^Hour \d/i.test(say) && !/\bis \(/.test(say) && !/It is \d/.test(say)) { const p = np[0].p, cross = CROSS(c, p, z); if (c.m > 1 || !cross) return /=/.test(say) ? null : false; const w = say.match(/^Hour \d+: .* = (\d+)/); return { ask: `${w ? AT.boxes(c.html.replace(/dm-[og]\b/g, 'dm-a'), null) && say.replace(/=.*$/, '= ?') || S[0] : S.join(' ')} Tap the place.`, cand: () => cross, ans: [key(p)], quiet: true, hint: `Go across first. Then go up.` }; }
    const names = c.s.names || null; void names; void n; void i;
    const q = AT.boxes(c.html, (w, a) => { if (!a) return null; if (/^(yes|no)$/i.test(w)) return ['Yes', 'No']; if (/^(true|false)$/i.test(w)) return ['True', 'False']; if (/^(stopped|rested)$/i.test(w)) return [w, 'went faster', 'went back']; return null; }) || AT.words(c.html); return q ? { ask: q } : null;
  });
/*END TRY*/
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { linegraph: ['📈 Plot and join', c => TK.open('linegraph', c)] });
})();
