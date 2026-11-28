/* Tool kit, planned tools batch A: shared helpers for barbuilder (Bar model builder), doublenumberline (Double number line),
   areamodel (Area model) and zoomline (Zoom number line). Loaded by tools.js after tk/tk.js, tk/w1a.js and tk/w2.js and
   before the pa_*.js tool files; adds tk/pa.css. Additive: the shell (tk.js) is not changed.
   These four keys had no tool before (the player showed them as "coming soon"), so this file also registers them in
   window.LESSON_TOOLS_EXTRA (read by player.js as TOOLS): every best-tools row, support card and Tools menu opens the kit tool.
   There is no old tool behind them, so ⚙ "New tools (beta)" off still opens these. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1 || window.AwsajPA) return;
  const { esc, clamp, fmt } = TK.util;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/pa.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/pa\.js(\?.*)?$/, 'pa.css'); (document.head || document.documentElement).appendChild(l);
  }
  const open = (k, c) => window.AwsajTK.open(k, c);
  // the player's TOOLS (tools_catalog.py reads this block: keep one key per line, 4 spaces in)
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    barbuilder: ['▭ Bar model builder', c => open('barbuilder', c)],
    doublenumberline: ['📏 Double number line', c => open('doublenumberline', c)],
    areamodel: ['▦ Area model', c => open('areamodel', c)],
    zoomline: ['🔍 Zoom number line', c => open('zoomline', c)],
  });

  const isQ = W1.isQ, fin = W1.fin;
  // a number from 7, "7", "1,200", "2.5", "3/4", "1 2/4", "QR 2.50", "QR 1 and 75 dh" (= 1.75), "45 dh"
  function num(v) {
    if (typeof v === 'number') return v;
    const s = String(v == null ? '' : v).trim(), m = s.match(/^QR\s*([\d,]+)\s*and\s*(\d+)\s*dh$/i);
    if (m) return +m[1].replace(/,/g, '') + m[2] / 100;
    return W1.num(s);
  }
  const round = (v, p = 6) => Math.round(v * 10 ** p) / 10 ** p;
  // the number written for the board: 1,200 · 2.5 · 0.07 (no float noise)
  const nfmt = (v, dp) => { if (!fin(v)) return String(v == null ? '' : v); v = round(v, 6); return dp != null ? v.toLocaleString('en-US', { minimumFractionDigits: dp, maximumFractionDigits: dp }) : fmt(v); };
  const places = v => { const s = String(round(Math.abs(v), 6)); return s.includes('.') ? s.split('.')[1].length : 0; };
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
  // a fraction from "3/4", "1 1/2", 0.5: { n, d } (improper), or null
  function frac(v) {
    if (typeof v === 'string') {
      const s = v.trim(); let m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/); if (m) return { n: +m[1] * +m[3] + +m[2], d: +m[3] };
      m = s.match(/^(\d+)\/(\d+)$/); if (m) return { n: +m[1], d: +m[2] };
      if (/^\d+$/.test(s)) return { n: +s, d: 1 };
      return null;
    }
    if (!fin(v)) return null;
    for (const d of [1, 2, 3, 4, 5, 6, 8, 10, 12, 100]) if (Math.abs(v * d - Math.round(v * d)) < 1e-6) return { n: Math.round(v * d), d };
    return null;
  }
  // "1 1/4" written from n / d (mixed when over 1); simple: lowest terms
  function fracStr(n, d, simple) {
    if (simple) { const g = gcd(n, d); n /= g; d /= g; }
    if (d === 1) return String(n);
    const w = Math.floor(n / d), r = n % d;
    return w ? (r ? `${w} ${r}/${d}` : String(w)) : `${r}/${d}`;
  }
  /* a row of tokens drawn in SVG, centred at x: numbers, words and fractions ("3/4", "1 1/2" stacked, never a slash).
     tok: strings, or { t, cls, q } (q: a "?" box). Returns { svg, w }. */
  function expr(x, y, toks, size, cls = 't-ink') {
    const items = toks.map(t => typeof t === 'object' && t ? t : { t: String(t) });
    const meas = it => {
      const m = String(it.t).match(/^(\d+)?\s*(\d+)\/(\d+)$/);
      if (m) return { kind: 'f', w0: m[1] || '', n: m[2], d: m[3], w: (m[1] ? m[1].length * size * 0.6 + 6 : 0) + Math.max(m[2].length, m[3].length) * size * 0.5 + 12 };
      return { kind: 't', w: Math.max(1, String(it.t).length) * size * 0.58 + (it.q ? 24 : 0) };
    };
    const ms = items.map(meas), gap = size * 0.32, W = ms.reduce((a, m) => a + m.w, 0) + gap * (ms.length - 1);
    let cx = x - W / 2, out = '';
    items.forEach((it, i) => {
      const m = ms[i], c = it.cls || cls;
      if (it.q) out += `<rect class="qbox" x="${cx}" y="${y - size * 0.66}" width="${m.w}" height="${size * 1.32}" rx="10"/><text x="${cx + m.w / 2}" y="${y + 1}" font-size="${size}" text-anchor="middle" dominant-baseline="middle" class="qtxt">${esc(it.t)}</text>`;
      else if (m.kind === 'f') {
        let fx = cx;
        if (m.w0) { out += `<text x="${fx}" y="${y}" font-size="${size}" dominant-baseline="middle" font-weight="700" class="${c}" pointer-events="none">${m.w0}</text>`; fx += m.w0.length * size * 0.6 + 6; }
        out += W1.fracSVG(fx + (m.w - (fx - cx)) / 2, y, m.n, m.d, size * 0.74, c);
      } else out += `<text x="${cx + m.w / 2}" y="${y}" font-size="${size}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${c}" pointer-events="none">${esc(it.t)}</text>`;
      cx += m.w + gap;
    });
    return { svg: out, w: W };
  }
  // a label at x, y: any a/b stacked (W1.textSVG), shrunk to fit maxW
  const label = (x, y, s, size, cls, maxW) => W1.textSVG(x, y, s, maxW ? W1.fitSize(s, maxW, size) : size, cls);
  // HTML with fractions stacked, for headers and notes
  const fhtml = s => TK.util.fracText(String(s == null ? '' : s));
  /* a fraction picker (stacked fractions, never "3/4" text): opts [[value, n, d]] */
  function fracPick(ctx, anchor, title, value, opts, onPick) {
    const el = TK.popup(`<div class="kp-title">${esc(title)}</div><div class="kp-keys pa-fk">` + opts.map(([v, n, d]) => `<button type="button" data-v="${esc(v)}"${String(v) === String(value) ? ' class="ok"' : ''} aria-label="${n} over ${d}">${TK.util.fracHTML(n, d)}</button>`).join('') +
      '<button type="button" class="cx" data-v="">Cancel</button></div>', anchor.getBoundingClientRect ? anchor.getBoundingClientRect() : anchor, 'wy-kp choice');
    el.style.setProperty('--z', ctx.z || 1);
    el.addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (!b) return; TK.closePops(); if (b.dataset.v) onPick(b.dataset.v); });
    const f = el.querySelector('button'); if (f) f.focus({ preventScroll: true });
    return el;
  }
  const FRACS = [[1, 2], [1, 3], [2, 3], [1, 4], [3, 4], [1, 5], [2, 5], [3, 5], [4, 5], [1, 6], [5, 6], [3, 8], [5, 8], [1, 10], [3, 10], [7, 10]].map(([n, d]) => [n + '/' + d, n, d]);
  // a small choice list whose options may hold fractions (stacked)
  function choose(ctx, anchor, title, value, opts, onPick) {
    const el = TK.popup(`<div class="kp-title">${esc(title)}</div><div class="kp-keys" role="menu">` + opts.map(([v, l]) => `<button type="button" role="menuitem" data-v="${esc(v)}"${String(v) === String(value) ? ' class="ok"' : ''}>${fhtml(l)}</button>`).join('') + '</div>',
      anchor.getBoundingClientRect ? anchor.getBoundingClientRect() : anchor, 'wy-kp choice');
    el.style.setProperty('--z', ctx.z || 1);
    el.addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (!b) return; TK.closePops(); onPick(b.dataset.v); });
    const f = el.querySelector('button'); if (f) f.focus({ preventScroll: true });
    return el;
  }
  // the lesson's grade as a number (K / PK = 0)
  const gradeN = () => { const m = String(TK.util.grade()).match(/(\d)/); return m ? +m[1] : 0; };
  // a press-and-drag on ctx.v.box for elements matching sel (capture phase, before the kit's tap): o.start(el, p, e) -> state or
  // null; o.move(st, p, e); o.end(st, p, moved, e). A press that does not move 8 px is passed on as a tap (def.tap).
  function drag(ctx, sel, o) {
    let g = null;
    ctx.v.box.addEventListener('pointerdown', e => {
      const el = e.target.closest && e.target.closest(sel); if (!el || e.button || !ctx.svg()) return;
      const p = TK.util.svgPt(ctx.svg(), e), st = o.start(el, p, e); if (!st) return;
      e.stopPropagation(); g = { st, el, x: e.clientX, y: e.clientY, moved: false }; try { ctx.v.box.setPointerCapture(e.pointerId); } catch (x) { /* synthetic */ }
    }, true);
    ctx.v.box.addEventListener('pointermove', e => {
      if (!g) return; e.stopPropagation();
      if (!g.moved && Math.hypot(e.clientX - g.x, e.clientY - g.y) < 8) return;
      if (!g.moved) { g.moved = true; TK.closePops(); }
      o.move(g.st, TK.util.svgPt(ctx.svg(), e), e);
    }, true);
    const end = e => {
      if (!g) return; e.stopPropagation(); const G = g; g = null;
      if (!G.moved) { if (e.type === 'pointerup') ctx.def.tap(ctx, G.el, TK.util.pt(e)); return; }
      o.end(G.st, ctx.svg() ? TK.util.svgPt(ctx.svg(), e) : null, true, e);
    };
    ctx.v.box.addEventListener('pointerup', end, true); ctx.v.box.addEventListener('pointercancel', end, true);
  }
  /* a keypad (or fraction / choice list) opened from a bubble action, through the shell's own settings route: the def has
     settings: { _pa: ctx => PA.edit(ctx) }. ed: { title, value, dot, neg, ok(n) -> undefined | false | "why it is refused" } */
  function ask(ctx, ed) {
    ctx._paEd = ed; const b = document.createElement('button'); b.type = 'button'; b.dataset.f = '_pa'; b.style.cssText = 'position:absolute;left:40%;top:0;width:1px;height:1px;opacity:0';
    ctx.v.vals.appendChild(b); b.click(); b.remove();
  }
  function edit(ctx) {
    const e = ctx._paEd; ctx._paEd = null; if (!e) return null; let why = '';
    const o = Object.assign({}, e, { ok: n => { why = ''; const r = e.ok(n); if (typeof r === 'string') { why = r; return false; } return r; } });
    Object.defineProperty(o, 'bad', { get: () => why || e.bad || 'That number does not fit' });
    return o;
  }
  const colAct = (get, set, hint) => ({ id: 'col', ic: 'palette', label: 'Colour', hint, colour: { get, set } });
  window.AwsajPA = { num, isQ, fin, round, nfmt, places, gcd, frac, fracStr, expr, label, fhtml, fracPick, FRACS, choose, gradeN, drag, colAct, ask, edit };
})();
