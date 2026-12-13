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
    const xs = Array.isArray(cfg.xs) ? cfg.xs : [], ys = Array.isArray(cfg.ys) ? cfg.ys : [], pts = [];
    for (let i = 0; i < Math.min(xs.length, ys.length); i++) { const x = +xs[i], y = +ys[i]; if (Number.isFinite(x) && Number.isFinite(y) && x >= 0 && y >= 0) pts.push([x, y]); }
    const AX = axis(pts.map(p => p[0]).concat(cfg.xmax ? [+cfg.xmax] : [])), AY = axis(pts.map(p => p[1]).concat(cfg.ymax ? [+cfg.ymax] : []));
    return { pts, sx: AX.st, nx: AX.n, sy: AY.st, ny: AY.n, plotted: [], segs: [], lit: -1, arw: null, line: false, done: false };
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

  const def = {
    key: 'linegraph', title: 'Plot and join', icon: '📈', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-linegraph', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) { return parse(cfg); },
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
    demo(ctx) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0 || !s0.pts.length) return null;
      const P = s0.pts, steps = [];
      const say1 = p => p[0] === 0 && p[1] === 0 ? `Start at 0. Plot ${pt(p)}.` : p[0] === 0 ? `Start at 0. Go up ${p[1]}. Plot ${pt(p)}.` : p[1] === 0 ? `Go across ${p[0]}. Do not go up. Plot ${pt(p)}.` : `Go across ${p[0]}, then up ${p[1]}. Plot ${pt(p)}.`;
      if (P.length <= 4) P.forEach((p, i) => steps.push({ say: say1(p), run: S => { S.plotted = P.slice(0, i + 1).map(q => q.slice()); S.lit = i; S.arw = p.slice(); }, anim: c => def.plotAnim(c) }));
      else steps.push({ say: `Plot all ${P.length} points. For each one: go across, then up.`, run: S => { S.plotted = P.map(q => q.slice()); S.lit = -2; S.arw = P[P.length - 1].slice(); } });
      if (P.length > 1) {
        steps.push({ say: `Join the points ${P.length > 2 ? 'in order ' : ''}with ${P.length > 2 ? 'straight lines' : 'a straight line'}.` + TK.EQ.end('The first number goes across. The second goes up.', 'Across, then up. Join the points.'),
          run: S => { S.lit = -1; S.arw = null; S.line = true; S.done = true; }, anim: c => def.lineAnim(c) });
      } else {
        const l = steps[steps.length - 1]; l.say += TK.EQ.end('The first number goes across. The second goes up.', `Across ${B(String(P[0][0]))}, up ${B(String(P[0][1]))}.`);
        const r = l.run; l.run = S => { r(S); S.done = true; };
      }
      const chips = () => P.map(p => TK.EQ.g(pt(p))).join(' ');   // the points are the given (yellow); the dots and line are the answer
      return { eq: d => `<span class="eq-op">Plot</span>${chips(d)}${P.length > 1 ? '<span class="eq-op">and join.</span>' : ''}`, steps, hint: 'Tap a crossing to plot. Drag from point to point.', hidden: true };
    },
    // Show me: the across arrow draws, then the up arrow, then the point lands
    plotAnim(ctx) {
      const svg = ctx.v.box.querySelector('svg'); if (!svg || !svg.animate) return null;
      const A = [], a = svg.querySelector('[data-across]'), u = svg.querySelector('[data-up]'), n = svg.querySelector('[data-now]');
      if (a) A.push(a.animate([{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 650, easing: 'ease-in-out', fill: 'backwards' }));
      if (u) A.push(u.animate([{ clipPath: 'inset(100% 0 0 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 650, delay: a ? 650 : 0, easing: 'ease-in-out', fill: 'backwards' }));
      if (n) A.push(n.animate([{ opacity: 0, transform: 'scale(.3)' }, { opacity: 1, transform: 'scale(1)' }], { duration: 300, delay: (a ? 650 : 0) + (u ? 650 : 0), fill: 'backwards' }));
      return { stop() { A.forEach(x => { try { x.finish(); } catch (e) { /* */ } }); } };
    },
    lineAnim(ctx) {
      const l = ctx.v.box.querySelector('[data-line]'); if (!l || !l.getTotalLength || !l.animate) return null;
      const L = l.getTotalLength(), a = l.animate([{ strokeDasharray: `${L} ${L}`, strokeDashoffset: L }, { strokeDasharray: `${L} ${L}`, strokeDashoffset: 0 }], { duration: 1200, easing: 'ease-in-out', fill: 'backwards' });
      return { stop() { try { a.finish(); } catch (e) { /* */ } } };
    },
    draw(ctx) {
      const s = ctx.s, show = ctx.mode === 'show', chips = !show && s.pts.length > 0, G = geo(s, chips), fin = s.done || s.all;
      let g = `<rect x="0" y="0" width="${G.W}" height="${G.H}" fill="#fff"/>`;
      // the chips (Try it): yellow until plotted
      if (chips) {
        const cw = Math.min(130, (G.W - 20) / s.pts.length - 10), tot = s.pts.length * (cw + 10) - 10; let x = (G.W - tot) / 2;
        s.pts.forEach(p => {
          const on = s.plotted.some(q => same(p, q));
          g += `<g pointer-events="none"><rect x="${x}" y="10" width="${cw}" height="44" rx="12" fill="${on ? '#fff' : C_Y}" stroke="${on ? INK : C_YB}" stroke-width="3"/><text x="${x + cw / 2}" y="33" text-anchor="middle" dominant-baseline="middle" font-size="${Math.min(24, cw / 5.2)}" font-weight="800" fill="${INK}">${on ? '✓ ' : ''}${pt(p)}</text></g>`;
          x += cw + 10;
        });
      }
      // the grid, the axes (bold, with arrows), the numbers on the lines
      g += `<rect x="${G.bx}" y="${G.by}" width="${G.gw}" height="${G.gh}" fill="#fbfcfe"/>`;
      for (let i = 0; i <= s.nx; i++) g += `<line x1="${G.bx + i * G.q}" y1="${G.by}" x2="${G.bx + i * G.q}" y2="${G.by + G.gh}" stroke="#cfd6df" stroke-width="2"/>`;
      for (let j = 0; j <= s.ny; j++) g += `<line x1="${G.bx}" y1="${G.by + j * G.q}" x2="${G.bx + G.gw}" y2="${G.by + j * G.q}" stroke="#cfd6df" stroke-width="2"/>`;
      g += arrow(G.bx, G.by + G.gh, G.bx + G.gw + 40, G.by + G.gh, INK, 5) + arrow(G.bx, G.by + G.gh, G.bx, G.by - 34, INK, 5);
      g += `<text x="${G.bx + G.gw + 44}" y="${G.by + G.gh + 32}" font-size="28" font-weight="800" font-style="italic" fill="${INK}" text-anchor="middle">x</text><text x="${G.bx - 26}" y="${G.by - 22}" font-size="28" font-weight="800" font-style="italic" fill="${INK}" text-anchor="middle">y</text>`;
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
          `<text x="${lx}" y="${ly}" font-size="22" font-weight="800" fill="${col}" text-anchor="${anc}" stroke="#fff" stroke-width="6" paint-order="stroke">${pt(p)}</text></g>`;
      });
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Grid to plot and join points">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-pt]',
    partLabel: (ctx, el) => { const [x, y] = el.dataset.pt.split('_'); return `Point (${x}, ${y})`; },
    near(ctx, p) { const s = ctx.s, G = geo(s, ctx.mode !== 'show' && s.pts.length > 0), i = clamp(Math.round((p[0] - G.bx) / G.q), 0, s.nx), j = clamp(Math.round((G.by + G.gh - p[1]) / G.q), 0, s.ny); return [i * s.sx, j * s.sy]; },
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
          const s = ctx.s, G = geo(s, s.pts.length > 0), b = def.near(ctx, p), svg = ctx.svg && ctx.svg(); let l = tmp();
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
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { linegraph: ['📈 Plot and join', c => TK.open('linegraph', c)] });
})();
