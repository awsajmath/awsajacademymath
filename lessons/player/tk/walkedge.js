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
    if (s.kind === 'poly' || s.tru) { const k = Math.min(sx, sy); sx = sy = k; }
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
      const steps = [{ say: `All the way round is ${B(fmt(T) + u)}.`, run: X => { X.walked = []; X.lit = 'all'; } },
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
  TK.define(def);
  const open = c => TK.open('walkedge', c);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { walkedge: ['📏 Walk the edge', open] });
})();
