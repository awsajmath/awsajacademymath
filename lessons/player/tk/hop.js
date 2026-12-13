/* AwsajHop: the number line jump animation (M18, Tim 11 Dec: "the animated motion is good and I want this on all number
   line problems and tools"). A ball hops along each jump, the arc drawing itself behind it, then bounces on the landing
   like a basketball (two bounces, each lower, a small squash on each touch). The arrowhead and the jump's label show when
   the ball lands. Shared by the kit's number line (tk/numberline.js) and the Steps number lines (probsteps.js).

   AwsajHop.play(svg, hops, opts) -> { stop(), done: Promise }
     svg   the <svg> (or a <g> in it) the ball is drawn in; any viewBox scale (sizes come from the path's stroke width)
     hops  [{ path, head, show, color, r }]  played one after another (count on 9, 10, 11, 12 = 3 hops in a chain)
             path  an SVG path element already drawn (the jump's arc), or { x1, x2, y, h } to draw a plain arc
             head  element(s) shown when the ball lands (the arrowhead); show: element(s) shown on landing (the label)
             color the ball's color (default: the path's stroke); r its radius (default 2.2 x the stroke width, at least 6)
     opts  { ms: travel time (850), bounce: bounce time (650), gap: pause between hops (120), keep: leave a dot on the
             last landing (false), onLand(i): after each landing }
   prefers-reduced-motion: everything is drawn at once (no ball). stop() jumps to the end state. */
(function () {
  'use strict';
  const NS = 'http://www.w3.org/2000/svg';
  const RM = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const ease = u => u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const list = x => x == null ? [] : (Array.isArray(x) || (typeof NodeList !== 'undefined' && x instanceof NodeList)) ? [...x] : [x];
  function mkPath(svg, o) {
    const p = document.createElementNS(NS, 'path'), y = o.y, xm = (o.x1 + o.x2) / 2, h = o.h || Math.abs(o.x2 - o.x1) * 0.45;
    p.setAttribute('d', `M${o.x1} ${y} Q${xm} ${y - 2 * h} ${o.x2} ${y}`); p.setAttribute('fill', 'none');
    p.setAttribute('stroke', o.color || '#e07a1f'); p.setAttribute('stroke-width', o.sw || 5); p.setAttribute('stroke-linecap', 'round');
    svg.appendChild(p); return p;
  }
  function play(svg, hops, opts) {
    opts = opts || {};
    const items = (hops || []).map(h => {
      const path = h.path && h.path.getTotalLength ? h.path : mkPath(svg, Object.assign({}, h.path || h, { color: h.color }));
      return { path, head: list(h.head), show: list(h.show), color: h.color, r: h.r };
    });
    const MS = opts.ms || 850, BO = opts.bounce || 650, GAP = opts.gap == null ? 120 : opts.gap;
    let raf = 0, stopped = false, resolve;
    const done = new Promise(r => { resolve = r; });
    const vis = (els, on) => els.forEach(e => { e.style.opacity = on ? '' : '0'; });
    const finish = () => {
      items.forEach(it => { it.path.style.strokeDasharray = ''; it.path.style.strokeDashoffset = ''; vis(it.head, true); vis(it.show, true); });
      if (ball && !opts.keep) ball.remove();
      cancelAnimationFrame(raf); resolve();
    };
    // the start state: every arc not drawn yet, its head and label hidden
    items.forEach(it => { const L = it.path.getTotalLength(); it.L = L; it.path.style.strokeDasharray = L + ' ' + L; it.path.style.strokeDashoffset = L; vis(it.head, false); vis(it.show, false); });
    let ball = null;
    if (RM() || !items.length) { finish(); return { stop() {}, done }; }
    const sw = +(getComputedStyle(items[0].path).strokeWidth || '').replace('px', '') || +items[0].path.getAttribute('stroke-width') || 5;
    ball = document.createElementNS(NS, 'ellipse');
    ball.setAttribute('class', 'hop-ball'); ball.setAttribute('stroke', '#fff'); ball.setAttribute('stroke-width', Math.max(1.5, sw * 0.5));
    ball.style.pointerEvents = 'none';
    (svg.ownerSVGElement ? svg : svg).appendChild(ball);
    let k = 0, t0 = performance.now();
    const R = it => it.r || Math.max(6, sw * 2.2);
    const at = (x, y, r, sq) => { ball.setAttribute('cx', x); ball.setAttribute('cy', y + (sq > 1 ? r * (1 - 1 / sq) : 0)); ball.setAttribute('rx', r * sq); ball.setAttribute('ry', r / sq); };
    const frame = now => {
      if (stopped) return;
      const it = items[k]; if (!it) { finish(); return; }
      const t = now - t0, r = R(it);
      ball.setAttribute('fill', it.color || getComputedStyle(it.path).stroke || '#d4a514');
      if (t < MS) {
        const u = ease(t / MS), p = it.path.getPointAtLength(it.L * u);
        it.path.style.strokeDashoffset = it.L * (1 - u); at(p.x, p.y, r, 1);
      } else {
        if (!it.landed) { it.landed = true; it.path.style.strokeDasharray = ''; it.path.style.strokeDashoffset = ''; vis(it.head, true); vis(it.show, true); if (opts.onLand) try { opts.onLand(k); } catch (e) { /* */ } }
        const e = it.path.getPointAtLength(it.L), b = (t - MS) / BO;
        if (b < 1) {
          // two bounces: 3 r high, then 1 r; squash when it touches
          const seg = b < 0.58 ? [0, 0.58, r * 3] : [0.58, 1, r * 1.1], v = (b - seg[0]) / (seg[1] - seg[0]), hgt = seg[2] * 4 * v * (1 - v);
          at(e.x, e.y - hgt, r, Math.min(v, 1 - v) < 0.12 ? 1.3 : 1);
        } else if (t < MS + BO + GAP) at(e.x, e.y, r, 1);
        else { k++; t0 = now; }
      }
      raf = requestAnimationFrame(frame);
    };
    raf = requestAnimationFrame(frame);
    return { stop() { if (stopped) return; stopped = true; finish(); }, done };
  }
  window.AwsajHop = { play, ease };
})();
