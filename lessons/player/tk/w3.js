/* Tool kit wave 3 shared helpers: the measures, shapes and fractions tools (convert, fractionlines, shapes3d, ruler,
   mixedfrac (+ fractioncircles), angle (+ protractor), jug, numcards, unitmeasure, datatable, scale (+ balance),
   gridmap (+ coordgrid), patternblocks (its tangram set; the key tangram is tk/tangram.js now), rekenrek, patternmaker).
   Loaded by tools.js after tk/tk.js, tk/w1a.js and tk/w2.js, before those tool files; adds tk/w3.css.
   Additive: the shell (tk.js) is not changed. Gives the wave-3 tools: a live drag (the part follows the finger, one undo
   step per drag, a tap still opens the part's bubble), stacked fractions in SVG and in the header (never a slash), a
   "?" box reveal on the picture, and a few number words. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2 || window.AwsajW3) return;
  const { esc, svgPt, pt, fracHTML, fmt } = TK.util;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/w3.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/w3\.js(\?.*)?$/, 'w3.css'); (document.head || document.documentElement).appendChild(l);
  }
  /* live drag on ctx.v.box: o.grab(el, p) -> ref (or null: a tap / nothing); o.move(ref, p, first) changes ctx.s (the shell
     snapshot is taken once, at the first move); o.end(ref, p) after the drag; a press that does not move is a tap -> def.tap.
     o.bg(el, p) -> ref: a drag that starts on no part (for example a turn on the picture); o.noTap: taps are left to another handler. */
  function live(ctx, o) {
    const { v } = ctx; let g = null;
    v.box.addEventListener('pointerdown', e => {
      if (e.button || !ctx.svg()) return;
      const p = svgPt(ctx.svg(), e);
      g = { x: e.clientX, y: e.clientY, p, el: e.target, ref: (o.grab && o.grab(e.target, p)) || (o.bg && o.bg(e.target, p)) || null, moved: false };
      try { v.box.setPointerCapture(e.pointerId); } catch (x) { /* capture is optional */ }
    });
    v.box.addEventListener('pointermove', e => {
      if (!g) return;
      if (!g.moved && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 10) { if (!g.ref) { g.dead = true; return; } g.moved = true; TK.closePops(); ctx.save(); }
      if (!g.moved || g.dead) return;
      o.move(g.ref, svgPt(ctx.svg(), e)); ctx.draw();
    });
    const end = e => {
      if (!g) return; const G0 = g; g = null;
      if (!G0.moved) { if (!G0.dead && !o.noTap && e.type === 'pointerup') ctx.def.tap(ctx, G0.el, pt(e)); return; }
      if (o.end && e.type === 'pointerup') o.end(G0.ref, svgPt(ctx.svg(), e));
      ctx.draw();
    };
    v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
  }
  // a stacked fraction (SVG) and a whole-and-fraction (mixed number), centred at x, y
  const frac = (x, y, n, d, size, cls = 't-ink') => W1.fracSVG(x, y, n, d, size, cls);
  function mixed(x, y, w, n, d, size, cls = 't-ink') {
    if (!n) return `<text x="${x}" y="${y}" font-size="${size * 1.3}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${cls}" pointer-events="none">${w}</text>`;
    if (!w) return frac(x, y, n, d, size, cls);
    const fw = Math.max(String(n).length, String(d).length) * size * 0.62 + 8, ww = String(w).length * size * 0.8, x0 = x - (ww + 8 + fw) / 2;
    return `<text x="${x0 + ww}" y="${y}" font-size="${size * 1.3}" text-anchor="end" dominant-baseline="middle" font-weight="700" class="${cls}" pointer-events="none">${w}</text>` + frac(x0 + ww + 8 + fw / 2, y, n, d, size, cls);
  }
  // a value v in D-ths, as header HTML: 3, a stacked 3 over 4, or 2 and a stacked 1 over 2 (simplified)
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
  function parts(v, D) { const t = Math.round(v * D), w = Math.floor(t / D), r = t - w * D, g = gcd(r, D); return { w, n: r / g, d: D / g }; }
  function fracH(v, D, unit = '') {
    const { w, n, d } = parts(v, D), u = unit ? ' ' + esc(unit) : '';
    return (n ? (w ? `${w} ` : '') + fracHTML(n, d) : String(w)) + u;
  }
  const fracT = (v, D, unit = '') => { const { w, n, d } = parts(v, D); return (n ? (w ? `${w} and ${n} over ${d}` : `${n} over ${d}`) : String(w)) + (unit ? ' ' + unit : ''); };
  // a tap on a "?" box on the picture: show it (adds, nothing lost) and say so; true when it was one
  function tapQ(ctx, el, say) {
    const q = el.closest && el.closest('[data-q]');
    if (!q || ctx.shown(q.dataset.q)) return false;
    ctx.act(() => { ctx.s.rev[q.dataset.q] = true; }); if (say) ctx.toast(say(q.dataset.q)); return true;
  }
  const r2 = v => Math.round(v * 100) / 100;
  const nice = v => fmt(Math.round(v * 1000) / 1000);
  const seg = (name, opts, cur, attr = 'data-m') => `<div class="wy-seg" role="group" aria-label="${esc(name)}">${opts.map(([v, l]) => `<button type="button" ${attr}="${esc(v)}" aria-pressed="${v === cur}" title="${esc(l)}" aria-label="${esc(l)}">${esc(l)}</button>`).join('')}</div>`;
  const listOf = v => Array.isArray(v) ? v : v == null || v === '' ? [] : String(v).split(/\s*,\s*/).filter(Boolean);
  window.AwsajW3 = { live, frac, mixed, parts, fracH, fracT, gcd, tapQ, r2, nice, seg, listOf, colAct: W2.colAct, qbox: W2.qbox, plural: W2.plural, arrow: W2.arrow, pic: W2.pic, colHex: W2.colHex };
})();
