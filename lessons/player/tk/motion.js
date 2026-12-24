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
     still  the picture is the slide's own (the class has seen it): it only fades in
     again  the element that gets the "Play again" button (.ps-stepnav)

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
  // a copy that only fades out: it keeps its look but not its class names, so nothing takes it for a part of the new picture
  const LOOK = ['fill', 'fill-opacity', 'stroke', 'stroke-width', 'stroke-dasharray', 'stroke-linecap', 'opacity', 'font-size', 'font-weight', 'font-family', 'text-anchor', 'dominant-baseline'];
  function ghost(e) {
    const c = e.cloneNode(true);
    if (e.hasAttribute('class')) { const cs = getComputedStyle(e); LOOK.forEach(k => c.style.setProperty(k, cs.getPropertyValue(k))); c.removeAttribute('class'); }
    c.querySelectorAll('[class]').forEach(x => x.removeAttribute('class'));
    return c;
  }
  const leaves = svg => [...svg.querySelectorAll(SHAPES)].filter(e => !e.closest('defs, clipPath, mask, pattern, marker, symbol, .mo-x'));
  const read = svg => leaves(svg).map(e => { let b = { x: 0, y: 0, width: 0, height: 0 }; try { b = e.getBBox(); } catch (x) { /* not drawn */ }
    return { e, tag: e.tagName, geo: geo(e), paint: paint(e), fill: attr(e, 'fill'), stroke: attr(e, 'stroke'), text: e.tagName === 'text' ? e.textContent.trim() : '', b, m: e.getScreenCTM() }; });
  const picOf = host => [...host.querySelectorAll('svg')].filter(s => !s.parentNode.closest('svg') && !s.closest('button'));

  // the picture before: its shapes and where they are on the screen
  function shot(host) {
    if (!host) return null;
    const s = picOf(host); if (!s.length) return null;
    if (host._mo) host._mo.stop();
    return s.map(svg => ({ m: svg.getScreenCTM(), list: read(svg).map(o => Object.assign(o, { clone: ghost(o.e) })) }));
  }
  const inv = (m, x, y) => { const i = m.inverse(); return [i.a * x + i.c * y + i.e, i.b * x + i.d * y + i.f]; };
  const at = (o, m) => { const cx = o.b.x + o.b.width / 2, cy = o.b.y + o.b.height / 2; m = m || o.m; return [m.a * cx + m.c * cy + m.e, m.b * cx + m.d * cy + m.f]; };
  const solid = f => f && !/^(none|transparent|#fff(fff)?|white)$/i.test(f);
  // a counter: a small filled circle, one of 2 or more the same size (never a part-whole circle or a clock face)
  function countersIn(list) {
    const c = list.filter(o => o.tag === 'circle' && solid(o.fill) && +attr(o.e, 'r') >= 4 && +attr(o.e, 'r') <= 32), n = {};
    c.forEach(o => { const r = Math.round(+attr(o.e, 'r')); n[r] = (n[r] || 0) + 1; });
    const sq = list.filter(o => o.tag === 'rect' && solid(o.fill) && o.b.width >= 10 && o.b.width <= 60 && Math.abs(o.b.width - o.b.height) < 3 && !list.some(t => t.tag === 'text' && t.b.x >= o.b.x - 2 && t.b.x + t.b.width <= o.b.x + o.b.width + 2 && t.b.y >= o.b.y - 6 && t.b.y + t.b.height <= o.b.y + o.b.height + 6)), m = {};   // a cube, never a number card
    sq.forEach(o => { const k = o.fill + Math.round(o.b.width); m[k] = (m[k] || 0) + 1; });
    return list.filter(o => (c.includes(o) && (+attr(o.e, 'r') >= 7 ? n[Math.round(+attr(o.e, 'r'))] > 1 || c.length === 1 : n[Math.round(+attr(o.e, 'r'))] >= 12)) || (sq.includes(o) && (m[o.fill + Math.round(o.b.width)] > 1 || sq.length === 1)));
  }
  // a number line jump: one open curve bending up that starts and lands at about the same height, with an arrowhead
  // (a marker, or a small triangle or open V at its end); plain: the step talks about jumps, so an arc needs no arrowhead
  function jumpOf(o, all, plain) {
    if (o.tag !== 'path' || !/^(none|)$/.test(o.fill) || !solid(o.stroke) || attr(o.e, 'stroke-dasharray') || !/^\s*M[^MmZzLlHhVv]*$/.test(attr(o.e, 'd'))) return null;
    let L = 0; try { L = o.e.getTotalLength(); } catch (e) { /* */ } if (L < 12) return null;
    const p = o.e.getPointAtLength(0), q = o.e.getPointAtLength(L), m = o.e.getPointAtLength(L / 2), w = Math.abs(q.x - p.x);
    if (Math.abs(q.y - p.y) > w * .35 || m.y > Math.min(p.y, q.y) - w * .08) return null;
    const near = z => /^(path|polygon)$/.test(z.tag) && (solid(z.fill) || /^\s*M[^A-Za-z]+L[^A-Za-z]+L[^A-Za-z]+$/.test(attr(z.e, 'd') || '')) && z.b.width < 40 && z.b.height < 40 && Math.hypot(z.b.x + z.b.width / 2 - q.x, z.b.y + z.b.height / 2 - q.y) < 24;
    const heads = all.filter(near); if (!plain && !o.e.hasAttribute('marker-end') && !heads.length) return null;
    return { x1: Math.min(p.x, q.x), x2: Math.max(p.x, q.x), y: Math.max(p.y, q.y), top: m.y, heads };
  }

  // a shape's box on the screen (shapes can sit in groups that are moved or scaled)
  const scr = n => { const m = n.m, b = n.b; return m ? { x: b.x * m.a + m.e, y: b.y * m.d + m.f, width: b.width * m.a, height: b.height * m.d } : b; };
  const around = g => { const a = g.map(scr), x = Math.min(...a.map(b => b.x)), y = Math.min(...a.map(b => b.y)); return { x, y, x2: Math.max(...a.map(b => b.x + b.width)), y2: Math.max(...a.map(b => b.y + b.height)) }; };
  const hold = (h, n) => { const a = scr(h), b = scr(n), x = b.x + b.width / 2, y = b.y + b.height / 2; return x > a.x && x < a.x + a.width && y > a.y && y < a.y + a.height; };
  const area = n => { const b = scr(n); return b.width * b.height; };
  // the plates, rings or hoops that hold the counters: the smallest shape round each counter
  function homesOf(now, cn) {
    const c = now.filter(n => /^(ellipse|rect|circle)$/.test(n.tag) && !cn.includes(n) && n.b.width > 12), m = new Map();
    cn.forEach(n => { let h = null; c.forEach(z => { if (area(z) > area(n) * 1.2 && hold(z, n) && (!h || area(z) < area(h))) h = z; }); if (h) (m.get(h) || m.set(h, []).get(h)).push(n); });
    return [...m].map(([h, list]) => ({ h, in: list }));
  }
  const round = homes => { const out = [], most = Math.max(...homes.map(h => h.in.length)); for (let i = 0; i < most; i++) homes.forEach(h => { if (h.in[i]) out.push(h.in[i]); }); return out; };
  // counters in runs of k, only when the runs do not lie over each other
  function chunks(cn, k) {
    const g = []; for (let i = 0; i < cn.length; i += k) g.push(cn.slice(i, i + k));
    const bx = g.map(around);
    return bx.some((a, i) => bx.some((b, j) => j > i && a.x < b.x2 - 1 && b.x < a.x2 - 1 && a.y < b.y2 - 1 && b.y < a.y2 - 1)) ? null : g;
  }
  // numbers that count the counters: 5, 10, 15 ... up to all of them (or 1, 2, 3 ...)
  function totalsOf(rest, cn) {
    const t = rest.filter(n => n.tag === 'text' && /^\d+$/.test(n.text)), all = cn.length; if (all < 2) return null;
    for (let i = 0; i < t.length; i++) { const u = +t[i].text; if (!u || all % u || all / u < 2) continue; let k = 1; while (t[i + k] && +t[i + k].text === u * (k + 1)) k++; if (k * u === all) return { u, t: t.slice(i, i + k) }; }
    return null;
  }
  // "Count the empty squares", "Count the white parts": the places with nothing in them, never the counters beside them. null: the step
  // counts something else; []: it does, but the picture does not show them one by one (then nothing is ringed)
  const EMPTY = /\bcount\b[^.:]*\b(?:empty|white|not (?:shaded|colou?red))\b/i, FULL = /\bcount all\b|\bdo not count\b|\bto each empty\b|\b(?:shaded|blue|red|colou?red|parts) and (?:the )?white\b|\bwhite and\b|\bthen the white\b|\bwhite (?:bears|cars|beads|counters|cubes)\b/i;
  function emptiesOf(now, text) {
    if (!EMPTY.test(text) || FULL.test(text)) return null;
    const c = now.filter(n => /^(rect|circle)$/.test(n.tag) && !attr(n.e, 'opacity') && n.b.width >= 10 && n.b.height >= 10 && n.b.width <= 260 && n.b.height <= 260), like = (a, b) => a.tag === b.tag && Math.abs(a.b.width - b.b.width) < 2 && Math.abs(a.b.height - b.b.height) < 2;
    const free = c.filter(n => !solid(n.fill) && solid(n.stroke) && c.filter(z => like(z, n)).length > 1 && !now.some(z => z !== n && (z.tag === 'text' || solid(z.fill)) && area(z) > 20 && area(z) <= area(n) * 1.1 && hold(n, z)));
    const size = n => free.filter(z => like(z, n)).length, best = free.slice().sort((a, b) => size(b) - size(a))[0];
    return best ? free.filter(n => like(n, best)).sort((a, b) => Math.abs(a.b.y - b.b.y) > a.b.height / 2 ? a.b.y - b.b.y : a.b.x - b.b.x) : [];
  }
  // counters with a line or a cross over them ("Count the counters that are not crossed out")
  const crossed = (n, now) => now.some(z => /^(path|line)$/.test(z.tag) && solid(z.stroke) && z.b.width > n.b.width * .4 && z.b.width < n.b.width * 2.2 && z.b.height > n.b.height * .4 && z.b.height < n.b.height * 2.2 && Math.abs(z.b.x + z.b.width / 2 - n.b.x - n.b.width / 2) < n.b.width * .3 && Math.abs(z.b.y + z.b.height / 2 - n.b.y - n.b.height / 2) < n.b.height * .3);
  // the columns or pieces of a place value picture that the step names, in its order: [[shape], [shape] ...]
  const PLACE_RE = /(?<!\bin )(?:\b(1) )?\b(rings|hundred thousand|ten thousand|million|thousand|hundred|ten|one)(s\b| rods?\b| flats?\b| counters\b|\b)(?! group)|\bcubes?\b|\blast 2 digits\b/gi;
  function placesOf(svg, text) {
    const w = String(text).replace(/\u00a0/g, ' ').replace(/\bplace value\b/gi, '').replace(/^So\b.*/i, m => /\bread\b/i.test(m) ? 'read the digits' : ''), all = q => [...svg.querySelectorAll(q)].map(e => ({ e, b: e.getBBox(), m: e.getScreenCTM(), n: e.getAttribute('data-col') || e.getAttribute('data-n'), col: e.hasAttribute('data-col') }));
    const cols = all('[data-col]').sort((x, y) => x.b.x - y.b.x), bits = all('[data-n]'); if (!w.trim() || cols.length + bits.length < 2) return [];
    const names = []; [...w.matchAll(PLACE_RE)].forEach(m => { const x = m[0].toLowerCase(), n = /cube/.test(x) ? 'ones' : /last 2/.test(x) ? 'last' : m[2].toLowerCase() === 'rings' ? 'rings' : m[1] || m[3] ? m[2].toLowerCase() + 's' : ''; if (n && !names.includes(n)) names.push(n); });
    const each = /\b(each|the digits|which column)\b/i.test(w), count = /\bcount|how many\b|\bis \d+ (?:groups|steps|times)\b/i.test(w), by = /\bin 10s\b/i.test(w);
    if (cols.length > 1) {
      const pick = names.length ? names.map(n => n === 'last' ? cols.filter(c => /^(tens|ones)$/.test(c.n)) : cols.filter(c => c.n === n)).filter(g => g.length) : each ? cols.filter(c => !(c.e.hasAttribute('data-none') && /\b(worth|value|group)\b/i.test(w))).map(c => [c]) : [];
      const mine = pick.length === 1 && count && names[0] !== 'last' ? bits.filter(b => b.n === pick[0][0].n) : [];
      return mine.length > 1 ? byTen(mine, by) : pick;
    }
    if (!count) return [];
    if (/\bstrips\b/i.test(w)) return bits.filter(b => b.e.hasAttribute('data-strip')).map(b => [b]);
    const named = names.filter(n => bits.some(b => b.n === n)); if (names.length && !named.length) return [];
    return named.length ? [].concat(...named.map(n => byTen(bits.filter(b => b.n === n), by))) : new Set(bits.map(b => b.n)).size === 1 ? bits.map(b => [b]) : [];
  }
  const byTen = (g, by) => by && g.length >= 20 && g.length % 10 === 0 ? Array.from({ length: g.length / 10 }, (_, i) => g.slice(i * 10, i * 10 + 10)) : g.map(b => [b]);
  // the equal parts of a bar: the same boxes side by side
  function partsOf(list, text) {
    if (!/\b(split|equal parts?|bar)\b/i.test(text)) return [];
    const r = list.filter(n => n.tag === 'rect' && !/^(none|)$/.test(n.stroke)), g = r.filter(n => r.filter(z => Math.abs(z.b.y - n.b.y) < 2 && Math.abs(z.b.width - n.b.width) < 2 && Math.abs(z.b.height - n.b.height) < 2).length > 1).sort((x, y) => x.b.x - y.b.x);
    return g.length > 1 && g.every((n, i) => !i || Math.abs(n.b.x - g[i - 1].b.x - n.b.width) < 4) ? g : [];
  }
  // "Count in 5s: 5, 10, 15" with no counters: the 5, 10, 15 on a number line, or the three boxes that each say 5, or the
  // three equal boxes of a bar. Nothing when the picture shows another number of parts than the words count.
  function stopsOf(now, by, text) {
    const said = [...text.matchAll(/\d+(?:, \d+)+/g)].map(m => m[0].split(', ').map(Number)).find(q => q[0] === by && q.every((v, i) => v === by * (i + 1))); if (!said) return [];
    const k = said.length, txt = now.filter(n => n.tag === 'text'), row = g => g.length === k && g.every(n => Math.abs(n.b.y - g[0].b.y) < 2) ? g.sort((x, y) => x.b.x - y.b.x) : [];
    const line = row(said.map(v => txt.find(n => n.text === String(v))).filter(Boolean)); if (line.length) return line;
    const same = txt.filter(n => n.text === String(by)), ys = [...new Set(same.map(n => Math.round(n.b.y)))].map(y => row(same.filter(n => Math.abs(n.b.y - y) < 2))).find(g => g.length);
    const parts = partsOf(now, 'bar'), on = ys && ys.map(n => now.filter(r => r.tag === 'rect' && hold(r, n)).sort((x, y) => area(x) - area(y))[0]);
    return ys ? (on.every(Boolean) && new Set(on).size === k ? on : ys) : parts.length === k ? parts : [];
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
    const flash = (c, at, ms) => done(go(c, [{ opacity: 0 }, { opacity: 1, offset: .12 }, { opacity: 1, offset: .88 }, { opacity: 0 }], { duration: ms, delay: at, fill: 'none', easing: 'linear' }));
    const countStep = /\bcount\b|\bone at a time\b|\bone by one\b/i.test(text);
    if (!svgs.length || RM() || !svgs[0].animate) { if (btn0) btn0.hidden = true; return { ms: 0, kinds, stop() {} }; }

    const arcs = /\b(jumps?|hops?|skip|count (?:up |on |back )?in)\b/i.test(text);
    try { svgs.forEach((svg, si) => {
      const old = !o.fresh && was && was[si], now = read(svg), M = svg.getScreenCTM(); if (!M) return;
      const left = old ? old.list.slice() : [], take = i => left.splice(i, 1)[0];
      // 1 the same shape at the same place   2 the same shape, new color
      now.forEach(n => { const i = left.findIndex(p => p.geo === n.geo && p.paint === n.paint); if (i >= 0) n.was = take(i); });
      now.forEach(n => { if (n.was) return; const i = left.findIndex(p => p.geo === n.geo); if (i >= 0) { n.was = take(i); n.repaint = true; } });
      // 3 moved: a counter of the same color and size, or a label with the same words (only one of it in each picture)
      const cn = countersIn(now), size = p => Math.round(p.b.width);
      const co = old ? countersIn(left) : [];
      cn.forEach(n => { if (n.was) return; const j = co.findIndex(p => p.tag === n.tag && p.fill === n.fill && Math.abs(size(p) - size(n)) <= 4); if (j < 0) return; const p = co.splice(j, 1)[0]; n.was = take(left.indexOf(p)); n.moved = true; });
      now.forEach(n => { if (n.was || n.tag !== 'text' || !n.text) return; const same = left.filter(p => p.tag === 'text' && p.text === n.text), me = now.filter(p => !p.was && p.tag === 'text' && p.text === n.text);
        if (same.length === 1 && me.length === 1) { n.was = take(left.indexOf(same[0])); n.moved = true; } });
      // 4 the same jump drawn again (a flatter arc, a new color) is the same jump: it does not hop a second time; its arrowhead and label too
      if (old) { const ends = p => { if (p.tag !== 'path' || !/^(none|)$/.test(p.fill)) return null; const e = p.clone || p.e; let L = 0; try { L = e.getTotalLength(); } catch (x) { /* */ } if (L < 12) return null; const a = e.getPointAtLength(0), b = e.getPointAtLength(L); return [a.x, b.x]; };
        const oldE = left.map(p => [p, ends(p)]).filter(x => x[1]);
        now.forEach(n => { if (n.was) return; const e = ends(n); if (!e) return; const i = oldE.findIndex(x => Math.abs(x[1][0] - e[0]) < 3 && Math.abs(x[1][1] - e[1]) < 3); if (i < 0) return; const p = oldE.splice(i, 1)[0][0]; n.was = take(left.indexOf(p)); n.redrawn = true; });
        now.forEach(n => { if (n.was || !/^(text|path|polygon)$/.test(n.tag)) return; const c = n.b.x + n.b.width / 2, i = left.findIndex(p => p.tag === n.tag && p.text === n.text && Math.abs(p.b.x + p.b.width / 2 - c) < 3 && Math.abs(p.b.width - n.b.width) < 6 && Math.abs(p.b.y - n.b.y) < 60); if (i >= 0) { n.was = take(i); n.redrawn = true; } }); }

      const boxRound = g => { const I = M.inverse(), r = around(g), a = new DOMPoint(r.x, r.y).matrixTransform(I), b = new DOMPoint(r.x2, r.y2).matrixTransform(I), c = document.createElementNS(NS, 'rect');
        Object.entries({ x: a.x - 6, y: a.y - 6, width: b.x - a.x + 12, height: b.y - a.y + 12, rx: 10, fill: 'none', stroke: GOLD, 'stroke-width': 5, class: 'mo-x' }).forEach(([k, v]) => c.setAttribute(k, v)); c.style.opacity = '0'; return c; };
      // what is gone fades out, under the new picture
      if (left.length) { const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'mo-x');
        left.forEach(p => { if (!p.m) return; const m = M.inverse().multiply(p.m), w = document.createElementNS(NS, 'g'); w.setAttribute('transform', `matrix(${[m.a, m.b, m.c, m.d, m.e, m.f].map(v => v.toFixed(4)).join(' ')})`);
          const c = p.clone; c.removeAttribute('id'); w.appendChild(c); g.appendChild(w); });
        svg.insertBefore(g, svg.firstChild); extra.push(g); g.style.opacity = '0'; done(go(g, [{ opacity: 1 }, { opacity: 0 }], { duration: 350 })); note('out'); }

      // what stays keeps its place on the screen while the drawing changes size; what moved slides, one after another
      const movers = now.filter(n => n.was && n.moved && n.tag !== 'text'), GAP = movers.length ? Math.min(260, 2600 / movers.length) : 0;
      const homes = homesOf(now, cn), deal = /\b(deal|dealt|share)\b/i.test(text) && homes.length > 1, turn = deal ? round(homes) : cn;   // dealt: one to each plate, then round again
      const order = new Map(movers.slice().sort((x, y) => turn.indexOf(x) - turn.indexOf(y)).map((n, i) => [n, i]));
      let t = 0;
      now.forEach(n => { if (!n.was || !n.was.m || n.redrawn || n.e.hasAttribute('transform')) return;
        const pm = n.e.parentNode.getScreenCTM(), a = inv(pm, ...at(n.was)), b = inv(pm, ...at(n)), dx = a[0] - b[0], dy = a[1] - b[1], s = (n.was.m.a || 1) / (n.m.a || 1) * (n.b.width > 1 && n.was.b.width > 1 ? n.was.b.width / n.b.width : 1);
        if (Math.abs(dx) < .6 && Math.abs(dy) < .6 && Math.abs(s - 1) < .01) return;
        const mover = n.moved && n.tag !== 'text', delay = mover ? 350 + GAP * order.get(n) : 0, st = n.e.style, box = { transformBox: 'fill-box', transformOrigin: 'center' };
        void st; const f = go(n.e, [Object.assign({ transform: `translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) scale(${s.toFixed(4)})` }, box), Object.assign({ transform: 'translate(0,0) scale(1)' }, box)], { duration: mover ? 750 : 350, delay });
        done(f); if (mover) { note('move'); t = Math.max(t, f); } });
      // the plates are see-through while the counters are dealt, so no counter goes behind one
      if (deal && t) homes.forEach(h => go(h.h.e, [{ fill: 'none' }, { fill: 'none' }], { duration: t }));
      if (t) t += 150;
      now.forEach(n => { if (!n.repaint) return; const p = n.was; done(go(n.e, [{ fill: p.fill || 'none', stroke: p.stroke || 'none' }, { fill: n.fill || 'none', stroke: n.stroke || 'none' }], { duration: 400, delay: t })); note('color'); });

      // what is new
      const fresh = now.filter(n => !n.was), jumps = [], pops = [], rest = [];
      const isC = new Set(cn);
      const isJ = new Map(); fresh.forEach(n => { const j = jumpOf(n, fresh, arcs); if (j) isJ.set(n, j); });
      const own = new Set();                            // arrowheads and labels that belong to a jump
      isJ.forEach((j, n) => { const mid = (j.x1 + j.x2) / 2, w = j.x2 - j.x1, cx = z => z.b.x + z.b.width / 2, cy = z => z.b.y + z.b.height / 2;
        j.heads = j.heads.filter(z => !own.has(z)); j.heads.forEach(z => own.add(z));
        const t = fresh.filter(z => z.tag === 'text' && !own.has(z) && Math.abs(cx(z) - mid) < Math.max(6, w * .3) && cy(z) < j.y - 4 && cy(z) > j.top - 70).sort((x, y) => Math.abs(cx(x) - mid) - Math.abs(cx(y) - mid))[0];
        const lab = t ? [t] : []; if (t) { own.add(t); const r = fresh.find(z => z.tag === 'rect' && !own.has(z) && z.b.width < 160 && z.b.x <= t.b.x && z.b.x + z.b.width >= t.b.x + t.b.width && z.b.y <= cy(t) && z.b.y + z.b.height >= cy(t)); if (r) { own.add(r); lab.push(r); } }
        jumps.push({ n, j, lab: lab.concat(j.heads) }); });
      if (o.still) { jumps.length = 0; isJ.clear(); own.clear(); }
      fresh.forEach(n => { if (isJ.has(n) || own.has(n)) return; if (isC.has(n) && !o.still) pops.push(n); else rest.push(n); });
      const scene = o.still || !now.some(n => n.was);              // a whole new picture: its frame and words first, all together
      // the number a jump lands on (its box, its color) shows when the ball gets there, not before
      const lastJ = !scene && jumps.length ? jumps[jumps.length - 1] : null, landing = n => { if (!lastJ) return false; const L = lastJ.n.e.getTotalLength(), q = lastJ.n.e.getPointAtLength(L); return n.b.width < 120 && Math.abs(n.b.x + n.b.width / 2 - q.x) < (lastJ.j.x2 - lastJ.j.x1) * .4; };
      const lines = scene ? [] : rest.filter(n => !landing(n) && /^(path|line|polyline)$/.test(n.tag) && /^(none|)$/.test(n.fill) && solid(n.stroke) && !attr(n.e, 'stroke-dasharray'));
      const late = rest.filter(n => !lines.includes(n) && landing(n)), soft = rest.filter(n => !lines.includes(n) && !late.includes(n));
      const totals = o.still ? null : totalsOf(rest, cn), parts = o.still ? [] : partsOf(soft, text), held = new Set((totals ? totals.t : []).concat(parts));
      const t0 = t, say = (i, at) => { if (totals && (i + 1) % totals.u === 0) { const z = totals.t[(i + 1) / totals.u - 1]; if (z) { done(go(z.e, [{ opacity: 0 }, { opacity: 1 }], { duration: 200, delay: at })); totals.said = true; } } };
      soft.forEach(n => { if (held.has(n)) return; const early = deal && movers.length && homes.some(h => h.h === n); done(go(n.e, [{ opacity: 0 }, { opacity: +attr(n.e, 'opacity') || 1 }], { duration: 350, delay: early ? 0 : t0 })); });
      if (soft.length) { note('fade'); t = t0 + (scene ? 450 : 250); }
      // a bar is split: its equal parts come one after another
      if (parts.length) { const gap = Math.min(350, 2400 / parts.length); parts.forEach((n, i) => { done(go(n.e, [{ opacity: 0 }, { opacity: 1 }], { duration: 250, delay: t + i * gap })); note('part'); }); t += parts.length * gap + 200; }
      // counters, one at a time: slow enough to say each number when the step counts (the first group is placed quickly)
      if (pops.length) { const slow = countStep && !(scene && jumps.length), gap = slow ? Math.min(750, 9000 / pops.length) : Math.min(170, 2600 / pops.length);
        if (deal) pops.sort((x, y) => turn.indexOf(x) - turn.indexOf(y));
        pops.forEach((n, i) => { say(cn.indexOf(n), t + i * gap + 120); done(go(n.e, [{ opacity: 0, transform: 'translateY(-14px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 260, delay: t + i * gap })); note('appear'); });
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
      late.forEach(n => { done(go(n.e, [{ opacity: 0 }, { opacity: +attr(n.e, 'opacity') || 1 }], { duration: 300, delay: Math.max(0, t - 400) })); note('land'); });
      // the step counts what is already there: a gold ring goes round each thing it counts, in turn. "Count in 5s": each row or
      // group of 5; "Count the groups": each group; "Count 1 plate": the counters on one plate; "Count the jumps": each jump
      const still = !o.still && !pops.length && !jumps.length && !movers.length;
      const onesStep = /\badd the (?:\d+ cubes to the )?ones\b/i.test(text) && cn.length <= 20;   // "Add the ones: 5 + 3 = 8": the ones are counted, the full ten rests
      const old2 = arcs && still && /\b(count the jumps|that is \d+ jumps?|how many jumps)\b/i.test(text) ? now.filter(n => jumpOf(n, now, true)) : [];
      // a place value chart: the step names its columns ("Count the tens", "Read the digits from the left"), so a gold box goes
      // round each one in turn; one column to count: round each piece in it. Pictures mark them with data-col and data-n
      const marked = [...svg.querySelectorAll('[data-tour]')].reduce((g, e) => { (g[+e.getAttribute('data-tour')] = g[+e.getAttribute('data-tour')] || []).push({ e, b: e.getBBox(), m: e.getScreenCTM() }); return g; }, []).filter(Boolean);   // data-tour="0", "1" ...: the picture itself says what this step counts, and in which order
      const tourP = marked.length ? (o.still ? [] : marked) : !o.still && !jumps.length && ((still && !lines.length) || /\bhow many\b.*\bnow\b|\bcount\b.*\b(now|left|each column)\b/i.test(text)) ? placesOf(svg, text) : [];
      if (tourP.length) { const gap = Math.min(tourP.length > 7 ? 600 : 850, 12000 / tourP.length); t += 300;
        tourP.forEach((g, i) => { const c = boxRound(g); if (g[0].col) { ['x', 'y'].forEach(k => c.setAttribute(k, +attr(c, k) + 9)); ['width', 'height'].forEach(k => c.setAttribute(k, +attr(c, k) - 18)); } svg.appendChild(c); extra.push(c); flash(c, t + i * gap, gap); note('count');
          svg.querySelectorAll(`[data-at="${i}"]`).forEach(z => done(go(z, [{ opacity: 0 }, { opacity: 1 }], { duration: 200, delay: t + i * gap + gap * .3 }))); }); t += tourP.length * gap; }   // data-at: the running total under the part
      else if (old2.length) { const gap = Math.min(700, 8000 / old2.length); t += 300; old2.sort((x, y) => x.b.x - y.b.x).forEach((n, i) => { const c = n.e.cloneNode(false); ['class', 'id', 'marker-end'].forEach(z => c.removeAttribute(z)); c.setAttribute('class', 'mo-x'); c.setAttribute('stroke', GOLD); c.setAttribute('stroke-width', (+attr(n.e, 'stroke-width') || 3) * 2.6); c.style.opacity = '0'; n.e.parentNode.insertBefore(c, n.e); extra.push(c); flash(c, t + i * gap, gap); note('count'); }); t += old2.length * gap; }
      else if (still && (countStep || onesStep)) { const by = +(/\bcount (?:up )?(?:in|by) (\d+)s\b/i.exec(text) || [])[1] || 0, sets = by > 1 && cn.length > by && cn.length % by === 0 ? chunks(cn, by) : null;
        const one = /\bcount (?:the \w+ (?:on|in) )?(?:1|one) (?:plate|group|bag|box|row|team|hoop)\b/i.test(text), many = /\bcount the (?:groups|plates|bags|boxes|teams|hoops|rings)\b/i.test(text);
        let steps; const round1 = sets || (many && homes.length > 1 ? homes.map(h => h.in) : null);
        if (round1) { const gap = Math.min(900, 10000 / round1.length); t += 300; round1.forEach((g, i) => { const c = boxRound(g); svg.appendChild(c); extra.push(c); flash(c, t + i * gap, gap); if (sets) say((i + 1) * by - 1, t + i * gap + gap * .3); note('count'); }); t += round1.length * gap; }
        else if (by > 1 && (steps = stopsOf(now, by, text)).length > 1) { const gap = Math.min(900, 10000 / steps.length); t += 300; steps.forEach((g, i) => { const c = boxRound([g]); svg.appendChild(c); extra.push(c); flash(c, t + i * gap, gap); note('count'); }); t += steps.length * gap; }
        else { const free = emptiesOf(now, text), left = /\bcount\b[^.]*\bnot crossed\b/i.test(text) ? cn.filter(n => !crossed(n, now)) : cn, tour = free || (onesStep && cn.length > 10 ? cn.slice(10) : one && homes.length > 1 ? homes[0].in : left);
          if (tour.length > 1 || ((one || free) && tour.length)) { const gap = Math.min(750, 12000 / tour.length); t += 400;
            tour.forEach((n, i) => { const c = document.createElementNS(NS, n.tag), r = +attr(n.e, 'r'); c.setAttribute('class', 'mo-x'); ['cx', 'cy', 'x', 'y', 'width', 'height', 'rx', 'transform'].forEach(k => { if (n.e.hasAttribute(k)) c.setAttribute(k, attr(n.e, k)); });
              if (r) c.setAttribute('r', r + 3.5); c.setAttribute('fill', 'none'); c.setAttribute('stroke', GOLD); c.setAttribute('stroke-width', 5); c.style.opacity = '0'; n.e.parentNode.appendChild(c); extra.push(c); flash(c, t + i * gap, gap); if (tour === cn) say(i, t + i * gap + gap * .3); note('count'); }); t += tour.length * gap; } } }
      if (totals && !totals.said) totals.t.forEach(n => done(go(n.e, [{ opacity: 0 }, { opacity: 1 }], { duration: 350, delay: t0 })));
      // "Put 10 and 8 together": a gold box round the full ten, then round the ones, then round both
      const ten = cn.length > 10 ? cn.slice(0, 10) : now.filter(n => n.tag === 'rect' && n.b.width > n.b.height * 5 || n.tag === 'rect' && n.b.height > n.b.width * 4).slice(0, 1), one = cn.length > 10 ? cn.slice(10) : cn;
      if (/\btogether\b/i.test(text) && !/^push/i.test(text) && ten.length && one.length && cn.length < 20 && !pops.length && !jumps.length && !movers.length && !o.still) { t += 300;
        const bb = g => { const x = Math.min(...g.map(n => n.b.x)), y = Math.min(...g.map(n => n.b.y)); return { x: x - 7, y: y - 7, width: Math.max(...g.map(n => n.b.x + n.b.width)) - x + 14, height: Math.max(...g.map(n => n.b.y + n.b.height)) - y + 14 }; };
        [ten, one, ten.concat(one)].forEach((g, i) => { const c = document.createElementNS(NS, 'rect'); Object.entries(Object.assign(bb(g), { rx: 10, fill: 'none', stroke: GOLD, 'stroke-width': 5 })).forEach(([k, v]) => c.setAttribute(k, v)); c.setAttribute('class', 'mo-x'); c.style.opacity = '0'; svg.appendChild(c); extra.push(c);
          done(go(c, [{ opacity: 0 }, { opacity: 1, offset: .15 }, { opacity: 1, offset: .85 }, { opacity: 0 }], { duration: i < 2 ? 1000 : 1500, delay: t + i * 1000, fill: 'none', easing: 'linear' })); }); note('group'); }
    }); } catch (e) {   // a move that fails must never leave a half-drawn picture: show the finished one
      console.warn('motion: shown still', e); anims.forEach(a => { try { a.cancel(); } catch (x) { /* */ } }); extra.forEach(x => x.remove()); anims.length = extra.length = 0; end = 0; Object.keys(kinds).forEach(k => delete kinds[k]); }

    // a long step (24 squares, then 4 jumps) goes a little faster: nobody waits much more than 10 seconds
    if (end > 10000) { const r = Math.min(1.8, end / 10000); try { anims.forEach(x => { x.playbackRate = r; }); end /= r; } catch (e) { /* its own speed */ } }
    let over = false;
    const stop = () => { if (over) return; over = true; clearTimeout(tm); anims.forEach(a => { try { a.cancel(); } catch (e) { /* */ } }); extra.forEach(x => x.remove()); if (host._mo === ctl) host._mo = null; };
    const tm = setTimeout(stop, end + 60), ctl = { ms: Math.round(end), kinds, stop, anims };
    host._mo = ctl;
    // "Play again", only on a step that really moves
    if (again) { const moves = Object.keys(kinds).some(k => !/^(fade|out|color|land)$/.test(k)); let b = btn0;
      if (!b && moves) { style(); b = document.createElement('button'); b.type = 'button'; b.className = 'ps-arr mo-again'; b.title = 'Play again'; b.setAttribute('aria-label', 'Play this step again'); b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12-7.5z" fill="currentColor"/></svg>'; const nx = again.querySelector('.ps-next'); again.insertBefore(b, nx); }
      if (b) { b.hidden = !moves; b.onclick = ev => { ev.stopPropagation(); play(host, was, o); }; } }
    return ctl;
  }
  let styled = false;
  function style() { if (styled) return; styled = true; const s = document.createElement('style');
    s.textContent = `.ps-layer.ps-new .ps-stepnav .mo-again{display:inline-flex;align-items:center;justify-content:center;padding:0;border:2px solid #1565C0;border-radius:50%;background:#fff;color:#1565C0;cursor:pointer}.ps-layer.ps-new .ps-stepnav .mo-again svg{width:58%;height:58%;flex:none}.ps-layer.ps-new .ps-stepnav .mo-again:hover{background:#E8F0FB}.mo-again[hidden]{display:none!important}
.ps-layer.ps-new:not(.ps-all):not(.ps-narrow) .ps-stepnav:has(.mo-again:not([hidden])){grid-template-columns:auto auto 1fr;grid-template-areas:"prog prog prog" "prev prev prev" "big big big" "back again next"}
.ps-layer.ps-new:not(.ps-all):not(.ps-narrow) .ps-stepnav .mo-again{grid-area:again}
.ps-layer.ps-new.ps-narrow .ps-stepnav .mo-again{display:none}`;
    document.head.appendChild(s); }
  /* ---------------------------------------------------------------- the same moves, one by one, for the tools */
  const arr = x => x == null ? [] : (Array.isArray(x) || (typeof NodeList !== 'undefined' && x instanceof NodeList)) ? [...x].filter(Boolean) : [x];
  const len = e => { try { return e.getTotalLength(); } catch (x) { return 0; } };
  // the hop's path in keyframes: along the arc, then two bounces (tk/hop.js timing)
  function hopKF(e, r, MS, BO, GP, T, s) { const L = len(e), N = 16, kf = [], dash = [], key = (ms, x, y) => kf.push({ offset: Math.min(1, +(ms / T).toFixed(5)), transform: `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`, opacity: 1, easing: 'linear' });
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
