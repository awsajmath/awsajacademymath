/* AwsajMotion: the shared motion kit for the Steps (Make it, See it, Write it), Tim 14 and 22 Dec.
   A step's picture is still drawn by its own type (cpa_types.js, probsteps.js). This file only compares the picture of
   the step before with the picture of this step and moves what changed, so no type needs its own animation:
     move    a counter or a label that is in both pictures slides from its old place to its new one
     appear  new counters and blocks come in one at a time (slowly when the step says to count)
     jump    a new number line jump: a ball hops along the arc and bounces where it lands (the look of tk/hop.js)
     draw    a new line, arrow or cross-out draws itself
     count   the step says "count" and nothing new is drawn: a gold ring goes round each counter in turn
     fade    everything else (frames, number lines, words) fades in; what is gone fades out
   Plain on purpose: no sparkle, no sound, nothing moves after the step is done. The last frame IS the still picture:
   every motion is a Web Animation laid over it, so stop() (Next, Back, Close) leaves the untouched drawing.
   prefers-reduced-motion: the still picture, at once.

   const was = AwsajMotion.shot(host)                      before the picture is replaced
   AwsajMotion.play(host, was, {text, fresh, again}) -> {ms, kinds, stop()}   after
     text   the step's words (they set the pace: "count" and "one at a time" are slow enough to say the numbers)
     fresh  a new stage: nothing slides over from the picture before
     again  the element that gets the "Play again" button

   For tools (their Show me and Play steps): draw the step's END picture first, then say what moves, in order.
     const q = AwsajMotion.seq(svg);        times are ms; each call starts when the one before ends ({with: true}: together)
     q.appear(els, {gap})      come in one at a time              q.fade(els)        come in together
     q.draw(els, {gap})        a line, underline, circle or box outline draws itself (arrowhead at the end)
     q.move(el, {dx, dy, s})   slides in from an offset (user units) q.move(el, {from: otherEl}) from where that shape is
     q.grow(els, {from})       a bar or cell grows: from 'left' | 'right' | 'top' | 'bottom'
     q.hop(paths, {show})      the ball hops along each arc and bounces; show[i] = labels that come in on landing
     q.roll(path, {r, fill})   a ball rolls along a path once (down a hill)
     q.swap(textEl, was)       a digit changes: `was` goes up and out, the new one comes in
     q.ring(els, {gap})        a gold ring goes round each in turn (counting)    q.light(els)   a soft gold flash, together
     q.to(el, keyframes, {ms}) anything else       q.wait(ms)
     const run = q.play()      -> {ms, stop(), done}   done is a Promise; stop() shows the end picture at once
   Everything honours prefers-reduced-motion (end picture at once) and leaves the drawing exactly as it was drawn. */
(function () {
  'use strict';
  if (window.AwsajMotion) return;
  const NS = 'http://www.w3.org/2000/svg', GOLD = '#C98A00', SHAPES = 'circle,ellipse,rect,path,line,polyline,polygon,text,image';
  const RM = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const EASE = 'cubic-bezier(.4,0,.2,1)';
  const ease = u => u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const attr = (e, k) => e.getAttribute(k) || '';
  const PAINT = ['fill', 'stroke', 'stroke-width', 'opacity', 'stroke-dasharray', 'font-weight'];
  const geo = e => e.tagName + '|' + [...e.attributes].filter(a => !PAINT.includes(a.name) && !/^(class|style|data-|id$|marker|clip-path)/.test(a.name)).map(a => a.name + '=' + a.value).join(';') + (e.tagName === 'text' ? '|' + e.textContent : '') + '|' + (e.parentNode.tagName === 'g' ? attr(e.parentNode, 'transform') : '');
  const paint = e => PAINT.map(k => attr(e, k)).join('|');
  const leaves = svg => [...svg.querySelectorAll(SHAPES)].filter(e => !e.closest('defs, clipPath, mask, pattern, marker, symbol, .mo-x'));
  const read = svg => leaves(svg).map(e => { let b = { x: 0, y: 0, width: 0, height: 0 }; try { b = e.getBBox(); } catch (x) { /* not drawn */ }
    return { e, tag: e.tagName, geo: geo(e), paint: paint(e), fill: attr(e, 'fill'), stroke: attr(e, 'stroke'), text: e.tagName === 'text' ? e.textContent.trim() : '', b, m: e.getScreenCTM() }; });
  const picOf = host => [...host.querySelectorAll('svg')].filter(s => !s.parentNode.closest('svg') && !s.closest('button'));

  // the picture before: its shapes and where they are on the screen
  function shot(host) {
    if (!host) return null;
    const s = picOf(host); if (!s.length) return null;
    if (host._mo) host._mo.stop();
    return s.map(svg => ({ m: svg.getScreenCTM(), list: read(svg).map(o => Object.assign(o, { clone: o.e.cloneNode(true) })) }));
  }
  const inv = (m, x, y) => { const i = m.inverse(); return [i.a * x + i.c * y + i.e, i.b * x + i.d * y + i.f]; };
  const at = (o, m) => { const cx = o.b.x + o.b.width / 2, cy = o.b.y + o.b.height / 2; m = m || o.m; return [m.a * cx + m.c * cy + m.e, m.b * cx + m.d * cy + m.f]; };
  const solid = f => f && !/^(none|transparent|#fff(fff)?|white)$/i.test(f);
  // a counter: a small filled circle, one of 2 or more the same size (never a part-whole circle or a clock face)
  function countersIn(list) {
    const c = list.filter(o => o.tag === 'circle' && solid(o.fill) && +attr(o.e, 'r') >= 7 && +attr(o.e, 'r') <= 32), n = {};
    c.forEach(o => { const r = Math.round(+attr(o.e, 'r')); n[r] = (n[r] || 0) + 1; });
    return c.filter(o => n[Math.round(+attr(o.e, 'r'))] > 1 || c.length === 1);
  }
  // a number line jump: one curve that starts and lands at about the same height, bending up, with an arrowhead
  function jumpOf(o) {
    if (o.tag !== 'path' || !/^(none|)$/.test(o.fill) || !(o.e.hasAttribute('marker-end') || o.e.classList.contains('jump'))) return null;
    const m = /^\s*M\s*([-\d.]+)[\s,]+([-\d.]+)\s*Q\s*([-\d.]+)[\s,]+([-\d.]+)[\s,]+([-\d.]+)[\s,]+([-\d.]+)\s*$/.exec(attr(o.e, 'd')); if (!m) return null;
    const [x1, y1, , yc, x2, y2] = m.slice(1).map(Number);
    return Math.abs(y2 - y1) < Math.abs(x2 - x1) * .35 && yc < Math.min(y1, y2) ? { x1, y1, x2, y2 } : null;
  }

  function play(host, was, o) {
    o = o || {};
    if (host._mo) host._mo.stop();
    const again = o.again, btn0 = again && again.querySelector('.mo-again');
    const svgs = picOf(host), anims = [], extra = [], kinds = {}, text = String(o.text || '');
    const note = k => { kinds[k] = (kinds[k] || 0) + 1; };
    const go = (e, kf, opt) => { const a = e.animate(kf, Object.assign({ fill: 'backwards', easing: EASE }, opt)); anims.push(a); return (opt.delay || 0) + opt.duration; };
    let end = 0;
    const done = t => { if (t > end) end = t; };
    const countStep = /\bcount\b|\bone at a time\b|\bone by one\b/i.test(text);
    if (!svgs.length || RM() || !svgs[0].animate) { if (btn0) btn0.hidden = true; return { ms: 0, kinds, stop() {} }; }

    svgs.forEach((svg, si) => {
      const old = !o.fresh && was && was[si], now = read(svg), M = svg.getScreenCTM(); if (!M) return;
      const left = old ? old.list.slice() : [], take = i => left.splice(i, 1)[0];
      // 1 the same shape at the same place   2 the same shape, new color
      now.forEach(n => { const i = left.findIndex(p => p.geo === n.geo && p.paint === n.paint); if (i >= 0) n.was = take(i); });
      now.forEach(n => { if (n.was) return; const i = left.findIndex(p => p.geo === n.geo); if (i >= 0) { n.was = take(i); n.repaint = true; } });
      // 3 moved: a counter of the same color and size, or a label with the same words (only one of it in each picture)
      const cn = countersIn(now), size = p => Math.round(p.b.width);
      const co = old ? countersIn(left) : [];
      cn.forEach(n => { if (n.was) return; const j = co.findIndex(p => p.fill === n.fill && Math.abs(size(p) - size(n)) <= 4); if (j < 0) return; const p = co.splice(j, 1)[0]; n.was = take(left.indexOf(p)); n.moved = true; });
      now.forEach(n => { if (n.was || n.tag !== 'text' || !n.text) return; const same = left.filter(p => p.tag === 'text' && p.text === n.text), me = now.filter(p => !p.was && p.tag === 'text' && p.text === n.text);
        if (same.length === 1 && me.length === 1) { n.was = take(left.indexOf(same[0])); n.moved = true; } });

      // what is gone fades out, under the new picture
      if (left.length) { const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'mo-x');
        left.forEach(p => { if (!p.m) return; const m = M.inverse().multiply(p.m), w = document.createElementNS(NS, 'g'); w.setAttribute('transform', `matrix(${[m.a, m.b, m.c, m.d, m.e, m.f].map(v => v.toFixed(4)).join(' ')})`);
          const c = p.clone; c.removeAttribute('id'); w.appendChild(c); g.appendChild(w); });
        svg.insertBefore(g, svg.firstChild); extra.push(g); g.style.opacity = '0'; done(go(g, [{ opacity: 1 }, { opacity: 0 }], { duration: 350 })); note('out'); }

      // what stays keeps its place on the screen while the drawing changes size; what moved slides, one after another
      const movers = now.filter(n => n.was && n.moved && n.tag === 'circle'), GAP = movers.length ? Math.min(260, 2600 / movers.length) : 0;
      let t = 0, k = 0;
      now.forEach(n => { if (!n.was || !n.was.m || n.e.hasAttribute('transform')) return;
        const pm = n.e.parentNode.getScreenCTM(), a = inv(pm, ...at(n.was)), b = inv(pm, ...at(n)), dx = a[0] - b[0], dy = a[1] - b[1], s = (n.was.m.a || 1) / (n.m.a || 1) * (n.b.width > 1 && n.was.b.width > 1 ? n.was.b.width / n.b.width : 1);
        if (Math.abs(dx) < .6 && Math.abs(dy) < .6 && Math.abs(s - 1) < .01) return;
        const mover = n.moved && n.tag === 'circle', delay = mover ? 350 + GAP * k++ : 0, st = n.e.style, box = { transformBox: 'fill-box', transformOrigin: 'center' };
        void st; const f = go(n.e, [Object.assign({ transform: `translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) scale(${s.toFixed(4)})` }, box), Object.assign({ transform: 'translate(0,0) scale(1)' }, box)], { duration: mover ? 750 : 350, delay });
        done(f); if (mover) { note('move'); t = Math.max(t, f); } });
      if (t) t += 150;
      now.forEach(n => { if (!n.repaint) return; const p = n.was; done(go(n.e, [{ fill: p.fill || 'none', stroke: p.stroke || 'none' }, { fill: n.fill || 'none', stroke: n.stroke || 'none' }], { duration: 400, delay: t })); note('color'); });

      // what is new
      const fresh = now.filter(n => !n.was), jumps = [], pops = [], rest = [];
      const isC = new Set(cn);
      for (let i = 0; i < fresh.length; i++) { const n = fresh[i], j = svg.classList.contains('ps-hops') ? null : jumpOf(n);
        if (j) { const lab = []; for (let q = i + 1; q < fresh.length && lab.length < 2; q++) { const z = fresh[q]; if (z.tag !== 'text' && z.tag !== 'rect') break;
            const x = z.b.x + z.b.width / 2; if (x < Math.min(j.x1, j.x2) - 2 || x > Math.max(j.x1, j.x2) + 2 || z.b.y > Math.max(j.y1, j.y2)) break; lab.push(z); if (z.tag === 'text') break; }
          jumps.push({ n, j, lab }); i += lab.length; }
        else if (isC.has(n)) pops.push(n); else rest.push(n); }
      const scene = !now.some(n => n.was);              // a whole new picture: its frame and words first, all together
      const lines = scene ? [] : rest.filter(n => /^(path|line|polyline)$/.test(n.tag) && /^(none|)$/.test(n.fill) && solid(n.stroke) && !attr(n.e, 'stroke-dasharray'));
      const soft = rest.filter(n => !lines.includes(n));
      const t0 = t;
      soft.forEach(n => { done(go(n.e, [{ opacity: 0 }, { opacity: +attr(n.e, 'opacity') || 1 }], { duration: 350, delay: t0 })); });
      if (soft.length) { note('fade'); t = t0 + (scene ? 450 : 250); }
      // counters, one at a time: slow enough to say each number when the step counts (the first group is placed quickly)
      if (pops.length) { const slow = countStep && !(scene && jumps.length), gap = slow ? Math.min(750, 9000 / pops.length) : Math.min(170, 2600 / pops.length);
        pops.forEach((n, i) => { done(go(n.e, [{ opacity: 0, transform: 'translateY(-14px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 260, delay: t + i * gap })); note('appear'); });
        t += pops.length * gap + 200; }
      // lines, arrows and cross-outs draw themselves
      if (lines.length) { const gap = Math.min(350, 2400 / lines.length); lines.forEach((n, i) => { let L = 0; try { L = n.e.getTotalLength(); } catch (e) { /* */ } if (!L) return; const d = t + i * gap;
          done(go(n.e, [{ strokeDasharray: `${L} ${L}`, strokeDashoffset: L }, { strokeDasharray: `${L} ${L}`, strokeDashoffset: 0 }], { duration: 420, delay: d }));
          if (n.e.hasAttribute('marker-end')) go(n.e, [{ markerEnd: 'none' }, { markerEnd: 'none' }], { duration: d + 380 }); note('draw'); });
        t += lines.length * gap + 250; }
      // jumps: a ball hops along each arc, bounces twice where it lands; the label shows on landing (tk/hop.js timing)
      if (jumps.length) { const q = Math.min(1, 9000 / (jumps.length * 1620)), MS = 850 * q, BO = 650 * q, GP = 120 * q; t += 150;
        const sw = +attr(jumps[0].n.e, 'stroke-width') || 4, r = Math.max(6, sw * 2.2), T = jumps.length * (MS + BO + GP);
        const ball = ballOn(jumps[0].n.e.parentNode, r, attr(jumps[0].n.e, 'stroke'), Math.max(1.5, sw * .5)); extra.push(ball); let kf = [];
        jumps.forEach(({ n, lab }, i) => { const s = i * (MS + BO + GP), d = t + s, h = hopKF(n.e, r, MS, BO, GP, T, s); kf = kf.concat(h.kf);
          go(n.e, h.dash, { duration: MS, delay: d }); go(n.e, [{ markerEnd: 'none' }, { markerEnd: 'none' }], { duration: d + MS });
          lab.forEach(z => go(z.e, [{ opacity: 0 }, { opacity: 1 }], { duration: 200, delay: d + MS })); note('jump'); });
        done(go(ball, kf, { duration: T, delay: t, fill: 'none', easing: 'linear' })); t += T; }
      // the step counts what is already there: a gold ring goes round each counter in turn
      if (countStep && !pops.length && !jumps.length && !movers.length && cn.length > 1) { const gap = Math.min(750, 12000 / cn.length); t += 400;
        cn.forEach((n, i) => { const c = document.createElementNS(NS, 'circle'), r = +attr(n.e, 'r'); c.setAttribute('class', 'mo-x'); ['cx', 'cy', 'transform'].forEach(k => { if (n.e.hasAttribute(k)) c.setAttribute(k, attr(n.e, k)); });
          c.setAttribute('r', r + 3.5); c.setAttribute('fill', 'none'); c.setAttribute('stroke', GOLD); c.setAttribute('stroke-width', 5); c.style.opacity = '0'; n.e.parentNode.appendChild(c); extra.push(c);
          done(go(c, [{ opacity: 0 }, { opacity: 1, offset: .12 }, { opacity: 1, offset: .88 }, { opacity: 0 }], { duration: gap, delay: t + i * gap, fill: 'none', easing: 'linear' })); note('count'); }); }
    });

    let over = false;
    const stop = () => { if (over) return; over = true; clearTimeout(tm); anims.forEach(a => { try { a.cancel(); } catch (e) { /* */ } }); extra.forEach(x => x.remove()); if (host._mo === ctl) host._mo = null; };
    const tm = setTimeout(stop, end + 60), ctl = { ms: Math.round(end), kinds, stop, anims };
    host._mo = ctl;
    // "Play again", only on a step that really moves
    if (again) { const moves = Object.keys(kinds).some(k => !/^(fade|out|color)$/.test(k)); let b = btn0;
      if (!b && moves) { style(); b = document.createElement('button'); b.type = 'button'; b.className = 'mo-again'; b.innerHTML = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M7 4.5v15l12-7.5z" fill="currentColor"/></svg><span>Play again</span>'; again.appendChild(b); }
      if (b) { b.hidden = !moves; b.onclick = ev => { ev.stopPropagation(); play(host, was, o); }; } }
    return ctl;
  }
  let styled = false;
  function style() { if (styled) return; styled = true; const s = document.createElement('style');
    s.textContent = `.mo-again{display:inline-flex;align-items:center;gap:.35em;justify-self:start;min-height:calc(46px * var(--psu,1));padding:0 .9em 0 .6em;border:2px solid #1565C0;border-radius:999px;background:#fff;color:#1565C0;font:700 calc(var(--psf,28px) * .6)/1 Lexend,Andika,sans-serif;cursor:pointer;position:relative;z-index:5}
.mo-again svg{width:1.3em;height:1.3em}.mo-again:hover,.mo-again:focus-visible{background:#E8F0FB;outline:none}.mo-again[hidden]{display:none!important}
.ps-layer.ps-new:not(.ps-all):not(.ps-narrow) .ps-stepnav:has(.mo-again:not([hidden])){grid-template-areas:"prog prog" "prev prev" "big big" "back next" ". again"}
.ps-layer.ps-new:not(.ps-all) .ps-stepnav .mo-again{grid-area:again}
.ps-layer.ps-new.ps-narrow .ps-stepnav .mo-again{grid-area:auto}@media print{.mo-again{display:none}}`;
    document.head.appendChild(s); }
  /* ---------------------------------------------------------------- the same moves, one by one, for the tools */
  const arr = x => x == null ? [] : (Array.isArray(x) || (typeof NodeList !== 'undefined' && x instanceof NodeList)) ? [...x].filter(Boolean) : [x];
  const len = e => { try { return e.getTotalLength(); } catch (x) { return 0; } };
  // the hop's path in keyframes: along the arc, then two bounces (tk/hop.js timing)
  function hopKF(e, r, MS, BO, GP, T, s) { const L = len(e), N = 16, kf = [], dash = [], key = (ms, x, y) => kf.push({ offset: Math.min(1, ms / T), transform: `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`, opacity: 1, easing: 'linear' });
    for (let u = 0; u <= N; u++) { const w = ease(u / N), p = e.getPointAtLength(L * w); key(s + MS * u / N, p.x, p.y); dash.push({ offset: u / N, strokeDasharray: `${L} ${L}`, strokeDashoffset: L * (1 - w), easing: 'linear' }); }
    const p = e.getPointAtLength(L);
    [[0, .58, r * 3], [.58, 1, r * 1.1]].forEach(([a, b, h]) => { for (let u = 1; u <= 8; u++) { const v = u / 8; key(s + MS + BO * (a + (b - a) * v), p.x, p.y - h * 4 * v * (1 - v)); } });
    key(s + MS + BO + GP, p.x, p.y); return { kf, dash }; }
  function ballOn(parent, r, fill, sw) { const b = document.createElementNS(NS, 'circle'); b.setAttribute('class', 'mo-x mo-ball'); b.setAttribute('r', r); b.setAttribute('fill', fill || GOLD); b.setAttribute('stroke', '#fff'); b.setAttribute('stroke-width', sw || 2); b.style.opacity = '0'; parent.appendChild(b); return b; }
  function seq(svg) {
    const jobs = []; let t = 0, last = 0;
    const BOX = { transformBox: 'fill-box' };
    const add = (ms, o, fn) => { const s = o && o.with ? last : t; last = s; jobs.push([s, fn]); t = Math.max(t, s + ms); return q; };
    const each = (els, o, dGap, dMs, kf, extra) => { els = arr(els); o = o || {}; const gap = o.gap == null ? dGap : o.gap, ms = o.ms || dMs; return add(els.length ? gap * (els.length - 1) + ms : 0, o, (go, s) => els.forEach((e, i) => { const f = kf(e); if (f) go(e, f, { duration: ms, delay: s + i * gap }); if (extra) extra(go, e, s + i * gap, ms); })); };
    const head = (go, e, s, ms) => { if (e.hasAttribute('marker-end')) go(e, [{ markerEnd: 'none' }, { markerEnd: 'none' }], { duration: Math.max(1, s + ms * .9) }); };
    const q = {
      wait: ms => { t += ms; last = t; return q; },
      fade: (els, o) => each(els, o, 0, 350, e => [{ opacity: 0 }, { opacity: +attr(e, 'opacity') || 1 }]),
      appear: (els, o) => each(els, o, 350, 260, e => e.hasAttribute('transform') ? [{ opacity: 0 }, { opacity: 1 }] : [{ opacity: 0, transform: 'translateY(-14px)' }, { opacity: 1, transform: 'translateY(0)' }]),
      draw: (els, o) => each(els, o, 350, 500, e => { const L = len(e); return L ? [{ strokeDasharray: `${L} ${L}`, strokeDashoffset: L }, { strokeDasharray: `${L} ${L}`, strokeDashoffset: 0 }] : null; }, head),
      grow: (els, o) => { const f = (o && o.from) || 'left', x = /left|right/.test(f), org = { left: '0% 50%', right: '100% 50%', top: '50% 0%', bottom: '50% 100%' }[f]; return each(els, o, 200, 600, () => [Object.assign({ transform: x ? 'scaleX(0)' : 'scaleY(0)', transformOrigin: org }, BOX), Object.assign({ transform: 'none', transformOrigin: org }, BOX)]); },
      move: (els, o) => { o = o || {}; return each(els, o, 260, 750, e => { let dx = o.dx || 0, dy = o.dy || 0, s = o.s || 1;
        if (o.from) { const pm = e.parentNode.getScreenCTM(), rd = z => { const b = z.getBBox(); return { b, m: z.getScreenCTM() }; }, A = rd(o.from), B = rd(e), a = inv(pm, ...at(A)), b = inv(pm, ...at(B)); dx = a[0] - b[0]; dy = a[1] - b[1]; if (o.size !== false && B.b.width > 1) s = A.b.width * A.m.a / (B.b.width * B.m.a); }
        return [Object.assign({ transform: `translate(${dx}px,${dy}px) scale(${s})`, transformOrigin: 'center' }, BOX), Object.assign({ transform: 'translate(0,0) scale(1)', transformOrigin: 'center' }, BOX)]; }); },
      hop: (paths, o) => { paths = arr(paths); o = o || {}; if (!paths.length) return q; const f = Math.min(o.speed || 1, 9000 / (paths.length * 1620)), MS = 850 * f, BO = 650 * f, GP = 120 * f, T = paths.length * (MS + BO + GP);
        return add(T, o, (go, s, extra) => { const sw = +attr(paths[0], 'stroke-width') || 4, r = o.r || Math.max(6, sw * 2.2), ball = ballOn(paths[0].parentNode, r, o.fill || attr(paths[0], 'stroke'), Math.max(1.5, sw * .5)); extra.push(ball); let kf = [];
          paths.forEach((e, i) => { const d = i * (MS + BO + GP), h = hopKF(e, r, MS, BO, GP, T, d); kf = kf.concat(h.kf); go(e, h.dash, { duration: MS, delay: s + d }); if (e.hasAttribute('marker-end')) go(e, [{ markerEnd: 'none' }, { markerEnd: 'none' }], { duration: s + d + MS });
            arr(o.show && o.show[i]).forEach(z => go(z, [{ opacity: 0 }, { opacity: 1 }], { duration: 200, delay: s + d + MS })); });
          go(ball, kf, { duration: T, delay: s, fill: 'none', easing: 'linear' }); }); },
      roll: (path, o) => { o = o || {}; const ms = o.ms || 1100; return add(ms, o, (go, s, extra) => { const L = len(path), b = ballOn(path.parentNode, o.r || 10, o.fill, 2), kf = []; extra.push(b); for (let u = 0; u <= 24; u++) { const p = path.getPointAtLength(L * ease(u / 24)); kf.push({ offset: u / 24, transform: `translate(${p.x.toFixed(1)}px,${p.y.toFixed(1)}px)`, opacity: 1, easing: 'linear' }); } go(b, kf, { duration: ms, delay: s, fill: 'none', easing: 'linear' }); }); },
      swap: (e, was, o) => add(600, o, (go, s, extra) => { const c = e.cloneNode(true); c.textContent = was; c.removeAttribute('id'); c.setAttribute('class', 'mo-x'); c.style.opacity = '0'; e.parentNode.insertBefore(c, e); extra.push(c);
        if (s + 300 > 0) go(c, [{ opacity: 1, transform: 'translateY(0)', offset: 0 }, { opacity: 1, transform: 'translateY(0)', offset: s / (s + 300) }, { opacity: 0, transform: 'translateY(-16px)', offset: 1 }], { duration: s + 300, fill: 'none' });
        go(e, [{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 300, delay: s + 300 }); }),
      ring: (els, o) => { els = arr(els); o = o || {}; const gap = o.gap || Math.min(750, 12000 / Math.max(1, els.length)); return add(gap * els.length, o, (go, s, extra) => els.forEach((e, i) => { const b = e.getBBox(), P = o.pad == null ? 5 : o.pad, c = document.createElementNS(NS, 'rect'), rd = e.tagName === 'circle' ? b.width / 2 + P : 8;
        c.setAttribute('class', 'mo-x'); Object.entries({ x: b.x - P, y: b.y - P, width: b.width + 2 * P, height: b.height + 2 * P, rx: rd, fill: 'none', stroke: GOLD, 'stroke-width': o.sw || 5 }).forEach(([k, v]) => c.setAttribute(k, v)); if (e.hasAttribute('transform')) c.setAttribute('transform', attr(e, 'transform')); c.style.opacity = '0'; e.parentNode.appendChild(c); extra.push(c);
        go(c, [{ opacity: 0 }, { opacity: 1, offset: .12 }, { opacity: 1, offset: .88 }, { opacity: 0 }], { duration: gap, delay: s + i * gap, fill: 'none', easing: 'linear' }); })); },
      light: (els, o) => q.to(els, null, Object.assign({ ms: 900, kf: e => [{ fill: attr(e, 'fill') || 'none' }, { fill: '#FFE08A', offset: .3 }, { fill: '#FFE08A', offset: .7 }, { fill: attr(e, 'fill') || 'none' }] }, o)),
      // on a shape that already moved in this sequence it only shows while it runs (else its first frame would hide the earlier move)
      to: (els, kf, o) => { els = arr(els); o = o || {}; const ms = o.ms || 600; return add(ms, o, (go, s, extra, used) => els.forEach(e => go(e, kf || o.kf(e), { duration: ms, delay: s, fill: used.has(e) ? 'none' : 'backwards' }))); },
      play: () => { const anims = [], extra = []; let over = false, res; const done = new Promise(r => { res = r; });
        const stop = () => { if (over) return; over = true; clearTimeout(tm); anims.forEach(a => { try { a.cancel(); } catch (e) { /* */ } }); extra.forEach(x => x.remove()); if (svg._mo === ctl) svg._mo = null; res(); };
        if (svg._mo) svg._mo.stop();
        const ctl = { ms: Math.round(t), stop, done, anims }; let tm = 0;
        if (RM() || !svg.animate) { ctl.ms = 0; stop(); return ctl; }
        const used = new Set(), go = (e, kf, opt) => { if (!e || !e.animate) return; try { anims.push(e.animate(kf, Object.assign({ fill: 'backwards', easing: EASE }, opt))); used.add(e); } catch (x) { console.warn('motion', x); } };
        jobs.forEach(([s, fn]) => fn(go, s, extra, used)); svg._mo = ctl; tm = setTimeout(stop, t + 60); return ctl; }
    };
    return q;
  }
  window.AwsajMotion = { shot, play, seq };
})();
