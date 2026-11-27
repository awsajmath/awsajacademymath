/* Tool kit wave 1 (part A) shared helpers: pvchart, tenframe, fractionbar, partwhole (+ factfamily), barmodel (+ bar), column.
   Loaded by tools.js after tk/tk.js and before those tool files. Additive: it does not change the shell (tk.js), it only
   gives the wave-1A tools the same "?" values, money units, pointer gestures (drag a part / ring parts / tap) and styles (w1a.css). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || window.AwsajW1) return;
  const { clamp, NS, svgPt, pt, fmt } = TK.util;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/w1a.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/w1a\.js(\?.*)?$/, 'w1a.css'); (document.head || document.documentElement).appendChild(l);
  }
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fin = v => typeof v === 'number' && isFinite(v);
  const sum = a => a.reduce((s, x) => s + x, 0);
  // read 7, "7", "QR 2.50", "45 dh", "1,200", "3/4", "1 1/2" (the old tools' reading)
  function num(v) {
    if (typeof v === 'number') return v;
    if (typeof v !== 'string') return NaN;
    const s = v.replace(/[$¢,]|\bQR\b|\bdh\b/gi, '').replace(/\s+/g, ' ').trim();
    let m = s.match(/^(-?\d+) (\d+)\/(\d+)$/); if (m) return +m[1] + m[2] / m[3];
    m = s.match(/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/); if (m) return m[1] / m[2];
    return /^-?\d*\.?\d+$/.test(s) ? parseFloat(s) : NaN;
  }
  // money is Qatari: "QR" (or an old "$") writes QR 4.50; "dh" (or an old "¢") writes 45 dh
  const MONEY = ['QR', '$', 'dh', '¢', 'c'];
  function fmtU(v, unit) {
    if (typeof v !== 'number') return v == null ? '' : String(v);
    if (unit === 'QR' || unit === '$') return 'QR ' + (Number.isInteger(v) ? fmt(v) : v.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }));
    const s = fmt(Math.round(v * 1000) / 1000);
    return unit === 'dh' || unit === '¢' || unit === 'c' ? s + ' dh' : s;
  }
  const unitWord = u => (u && !MONEY.includes(u)) ? String(u) : '';
  // the value a "?" holds: answers[i], then answer (the only unknown), then the worked-out value
  function pick(st, i, computed, nq) {
    if (Array.isArray(st.answers) && st.answers[i] != null) return st.answers[i];
    if (st.answer != null && nq === 1) return st.answer;
    if (fin(computed)) return Math.round(computed * 1000) / 1000;
    return st.answer != null ? st.answer : '?';
  }
  // part-whole numbers: the unknowns worked out (the bar model and the cherry model share this)
  function solvePW(whole, parts, st) {
    const wq = isQ(whole), pq = parts.map(isQ), nq = (wq ? 1 : 0) + pq.filter(Boolean).length;
    const known = parts.map((p, i) => pq[i] ? 0 : num(p)), nPartQ = pq.filter(Boolean).length;
    let i = 0;
    const W = { q: wq, v: wq ? pick(st, i++, nPartQ ? NaN : (known.every(fin) ? sum(known) : NaN), nq) : whole };
    const wv = num(W.v), partQ = nPartQ === 1 && fin(wv) && known.every(fin) ? wv - sum(known) : NaN;
    const ps = parts.map((p, j) => pq[j] ? { q: true, v: pick(st, i++, partQ, nq) } : { q: false, v: p });
    return { whole: W, parts: ps };
  }
  // proportional widths, each at least min, adding up to total
  function fitW(vals, total, min) {
    let v = vals.map(x => Math.max(0, fin(x) ? x : 0)); if (!sum(v)) v = v.map(() => 1);
    if (min * v.length > total) min = total / v.length;
    let w = v.map(x => x / sum(v) * total);
    for (let k = 0; k < 4; k++) {
      const small = w.map(x => x < min - 0.01), n = small.filter(Boolean).length;
      if (!n || n === w.length) break;
      const big = sum(w.filter((x, j) => !small[j])), rest = total - n * min;
      w = w.map((x, j) => small[j] ? min : x / big * rest);
    }
    return w;
  }
  const fitSize = (s, w, base) => clamp((w - 12) / (Math.max(1, String(s).length) * 0.58), 14, base);
  // a stacked fraction in SVG (never a slash)
  const fracSVG = (x, y, n, d, size, cls = 't-ink') => {
    const w = Math.max(String(n).length, String(d).length) * size * 0.62 + 8;
    return `<g class="w1-frac" pointer-events="none"><text x="${x}" y="${y - size * 0.55}" font-size="${size}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${cls}">${n}</text>` +
      `<line x1="${x - w / 2}" x2="${x + w / 2}" y1="${y}" y2="${y}" class="w1-fbar"/>` +
      `<text x="${x}" y="${y + size * 0.6}" font-size="${size}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${cls}">${d}</text></g>`;
  };
  // text with any a/b written stacked: returns SVG for a label centred at x, y
  function textSVG(x, y, s, size, cls = 't-ink') {
    s = String(s == null ? '' : s);
    const m = s.match(/^(.*?)(\d+)\/(\d+)(.*)$/);
    if (!m) return `<text x="${x}" y="${y}" font-size="${size}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${cls}" pointer-events="none">${TK.util.esc(s)}</text>`;
    const pre = m[1], post = m[4], fw = Math.max(m[2].length, m[3].length) * size * 0.62 + 8, pw = pre.length * size * 0.55, qw = post.length * size * 0.55;
    const x0 = x - (pw + fw + qw) / 2;
    return (pre ? `<text x="${x0 + pw}" y="${y}" font-size="${size}" text-anchor="end" dominant-baseline="middle" font-weight="700" class="${cls}" pointer-events="none">${TK.util.esc(pre)}</text>` : '') +
      fracSVG(x0 + pw + fw / 2, y, m[2], m[3], size * 0.8, cls) +
      (post ? `<text x="${x0 + pw + fw}" y="${y}" font-size="${size}" text-anchor="start" dominant-baseline="middle" font-weight="700" class="${cls}" pointer-events="none">${TK.util.esc(post)}</text>` : '');
  }

  /* pointer gestures on ctx.v.box: a press that moves more than 12 px drags a part (o.grab(el) gives its ref) or draws a ring
     (o.ring set); a press that does not move is a tap (def.tap). o.over(ref, p) returns the ghost's words while dragging (and may
     light a target), o.drop(ref, p) does the move; o.inside(rect) returns the parts inside a ring, o.ring(ids, rect, e) acts. */
  function gestures(ctx, o) {
    const { v } = ctx; let g = null, ghost = null, lasso = null;
    v.box.addEventListener('pointerdown', e => {
      if (e.button || !ctx.svg()) return;
      g = { x: e.clientX, y: e.clientY, p: svgPt(ctx.svg(), e), el: e.target, ref: o.grab ? o.grab(e.target) : null, mode: null, ids: [] };
      if (!g.ref && o.noRing && o.noRing(e.target)) g.noRing = true;
      v.box.setPointerCapture(e.pointerId);
    });
    v.box.addEventListener('pointermove', e => {
      if (!g) return;
      if (!g.mode && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 12) {
        if (g.ref) { TK.closePops(); g.mode = 'drag'; ghost = document.createElement('div'); ghost.className = 'wy wy-ghost'; document.body.appendChild(ghost); if (o.lift) o.lift(g.ref, true); }
        else if (o.ring && !g.noRing) { TK.closePops(); g.mode = 'lasso'; lasso = document.createElementNS(NS, 'rect'); lasso.setAttribute('class', 'wy-lasso'); lasso.setAttribute('rx', 16); ctx.svg().appendChild(lasso); }
        else if (o.paint) { g.mode = 'paint'; o.paint(g, g.el, true); }
        else g.mode = 'none';
      }
      if (!g.mode) return;
      const p = svgPt(ctx.svg(), e);
      if (g.mode === 'drag') {
        const t = o.over ? o.over(g.ref, p, e) : null;
        ghost.style.left = e.clientX + 'px'; ghost.style.top = e.clientY + 'px';
        ghost.textContent = t && t.text ? t.text : ''; ghost.hidden = !(t && t.text); ghost.classList.toggle('go', !!(t && t.go));
      } else if (g.mode === 'lasso') {
        const x = Math.min(p[0], g.p[0]), y = Math.min(p[1], g.p[1]), w = Math.abs(p[0] - g.p[0]), h = Math.abs(p[1] - g.p[1]);
        Object.entries({ x, y, width: w, height: h }).forEach(([a, b]) => lasso.setAttribute(a, b));
        g.rect = [x, y, w, h]; g.ids = o.inside ? o.inside(g.rect) : [];
        lasso.classList.toggle('ten', !!(o.good && o.good(g.ids)));
      } else if (g.mode === 'paint') { const el = document.elementFromPoint(e.clientX, e.clientY); if (el && v.box.contains(el)) o.paint(g, el, false); }
    });
    const end = e => {
      if (!g) return; const G0 = g; g = null;
      if (ghost) { ghost.remove(); ghost = null; } if (lasso) { lasso.remove(); lasso = null; }
      if (o.lift && G0.ref && G0.mode === 'drag') o.lift(G0.ref, false);
      if (!G0.mode) return e.type === 'pointerup' && ctx.def.tap(ctx, G0.el, pt(e));
      const p = ctx.svg() ? svgPt(ctx.svg(), e) : G0.p;
      if (G0.mode === 'drag') { if (e.type === 'pointerup' && o.drop) return o.drop(G0.ref, p, e); return ctx.draw(); }
      if (G0.mode === 'lasso') { if (e.type === 'pointerup' && G0.ids.length && o.ring) return o.ring(G0.ids, G0.rect, e); return ctx.draw(); }
      if (G0.mode === 'paint' && o.paintEnd) return o.paintEnd(G0);
    };
    v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
  }
  const inRect = (r, x, y) => x > r[0] && x < r[0] + r[2] && y > r[1] && y < r[1] + r[3];
  const plural = (n, w, ws) => `${n} ${n === 1 ? w : (ws || w + 's')}`;

  window.AwsajW1 = { isQ, fin, sum, num, fmtU, unitWord, pick, solvePW, fitW, fitSize, fracSVG, textSVG, gestures, inRect, plural, MONEY };
})();
