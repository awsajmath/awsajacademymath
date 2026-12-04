/* Player redesign mockups: the shared engine behind options A, A+, B and C.
   It is a mockup, not the player: real lesson content (shared/data/*.js), with simple tool internals.
   What it does the same way in every option (so the options differ only in layout and gestures):
   - three surfaces: the slide, the student sheet (HTML pages) and the PDF (page images), each in a shadow root;
   - one "camera" per surface: it fits the CURRENT PROBLEM into the free part of the viewport (insets the option
     reserves + any floating tool window), so the whole problem is always visible and never clipped or covered;
   - view switches morph the problem from where it is on screen to where it lands (FLIP), 240 ms;
   - tools open pre-loaded from the problem, remember the teacher's last setting, dock or float, move only by the
     title bar, resize only from the corner grip, and are always kept on screen (the close button too);
   - pen, highlighter, eraser, magic colour and magic answer on slides and the sheet; ink sticks to the content;
   - optional (opts.freeCam, used by A+): on the sheet and the PDF the page can be moved freely (drag, wheel, pinch,
     zoom buttons, page up/down) and a tap on a problem focuses it again; a drag releases focus where it is. */
(function () {
  'use strict';
  const D = window.MOCK_DATA;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const DUR = RM ? 0 : 240;
  const EASE = 'cubic-bezier(.2,.7,.2,1)';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const h = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const LS = {
    get(k, d) { try { const v = localStorage.getItem('mock:' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('mock:' + k, JSON.stringify(v)); } catch (e) { /* private window */ } }
  };
  const listeners = {};
  const M = window.Mock = {
    D, LS, $, $$, h, esc, DUR, EASE,
    st: { lesson: 0, prob: 0, view: 'slides', ink: 'pointer', pen: { color: '#1B4F9C', size: 6 }, mg: '#F4B400', fitPage: false, free: false },
    opts: {}, wins: [], surf: {},
    settings: Object.assign({ stylusOnly: false, zoomToProblem: true }, LS.get('settings', {})),
    on(ev, fn) { (listeners[ev] = listeners[ev] || []).push(fn); },
    emit(ev, a) { (listeners[ev] || []).forEach(f => f(a)); },
  };
  M.L = () => D.lessons[M.st.lesson];
  M.P = () => M.L().problems[M.st.prob];
  M.tool = k => D.tools[k] || { name: k, icon: '◻', status: 'built' };

  /* ---------------------------------------------------------------- surfaces */
  const SLIDE_W = 1600, SLIDE_H = 900, PAGE_W = 793.7, PAGE_H = 1122.5, PAGE_GAP = 28;
  const SURF_CSS = `
    :host{all:initial;display:block;position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform,opacity}
    .content{position:relative}
    svg.ink{position:absolute;left:0;top:0;overflow:visible;pointer-events:none;z-index:6}
    svg.ink.on{pointer-events:auto;touch-action:none;cursor:crosshair}
    svg.ink path{fill:none;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke}
    svg.ink.erase path{pointer-events:stroke;cursor:pointer}
    .spot{position:absolute;z-index:5;pointer-events:none;border-radius:14px;border:5px solid #F2B705;
      box-shadow:0 0 0 9999px rgba(30,41,59,.26);transition:left ${DUR}ms ${EASE},top ${DUR}ms ${EASE},width ${DUR}ms ${EASE},height ${DUR}ms ${EASE},opacity ${DUR}ms}
    .spot.off{opacity:0}
    .mgans{position:absolute;z-index:4;background:#E6F4EA;border:4px solid #1E7B34;color:#1E7B34;border-radius:12px;padding:6px 16px;font:700 28px Andika,sans-serif;pointer-events:none}
    [data-mgfill]{transition:fill .15s}
    .mgbox{color:#1E7B34!important;font:700 1em Andika,sans-serif;display:inline-flex!important;align-items:center;justify-content:center}
  `;
  function surface(view) {
    const host = h('div', 'surf');
    host.dataset.view = view;
    const root = host.attachShadow({ mode: 'open' });
    const L = M.L();
    let inner = '', css = SURF_CSS, w = 0, hgt = 0;
    if (view === 'slides') {
      css += D.slideCss + `.content{width:${SLIDE_W}px;height:${SLIDE_H}px;background:#fff;font-family:Andika,sans-serif;border-radius:4px;overflow:hidden}
        section{position:absolute;inset:0;padding:0 50px;display:block}
        .answer[hidden]{display:none}`;
      inner = '<section></section>';
      w = SLIDE_W; hgt = SLIDE_H;
    } else if (view === 'sheet') {
      css += L.sheetCss + `.content{width:${PAGE_W}px}.page{background:#fff;position:relative;width:${PAGE_W}px;height:${PAGE_H}px;margin:0 0 ${PAGE_GAP}px;box-shadow:0 2px 10px rgba(0,0,0,.18);overflow:hidden}
        [data-q]{cursor:pointer}`;
      inner = `<div class="sheetbody ${L.sheetBodyClass}">${L.sheetHtml}</div>`;
    } else {
      css += `.content{width:${PAGE_W}px}.content img{display:block;width:${PAGE_W}px;height:${PAGE_H}px;margin:0 0 ${PAGE_GAP}px;background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.25)}`;
      inner = L.pdfPages.map((p, i) => `<img alt="sheet.pdf page ${i + 1}" src="${p}" draggable="false">`).join('');
    }
    root.innerHTML = `<style>${css}</style><div class="content">${inner}<div class="spot off"></div><svg class="ink"></svg></div>`;
    const S = { view, host, root, content: root.querySelector('.content'), ink: root.querySelector('svg.ink'), spot: root.querySelector('.spot'), w, h: hgt, rects: {}, cellRects: {}, cells: [], T: null };
    host.style.opacity = '0';
    host.style.visibility = 'hidden';
    return S;
  }
  function measure(S) {
    // problem rects in content coordinates (the sheet and the PDF share one page geometry)
    if (S.view === 'slides') return;
    if (S.view === 'sheet') {
      S.w = PAGE_W; S.h = S.content.scrollHeight;
      const c = S.content.getBoundingClientRect(), k = c.width / PAGE_W || 1;
      M.L().problems.forEach((p, i) => {
        let r = null;
        p.q.forEach(q => {
          const el = S.root.querySelector(`[data-q="${q}"]`); if (!el) return;
          const b = el.getBoundingClientRect();
          const rr = { x: (b.left - c.left) / k, y: (b.top - c.top) / k, w: b.width / k, h: b.height / k };
          r = r ? union(r, rr) : rr;
        });
        if (r) S.rects[i] = pad(r, 10);
        S.cellRects[i] = (p.cells || []).map(cc => { const el = cc.q && S.root.querySelector(`[data-q="${cc.q}"]`); if (!el) return null; const b = el.getBoundingClientRect(); return pad({ x: (b.left - c.left) / k, y: (b.top - c.top) / k, w: b.width / k, h: b.height / k }, 10); });
      });
      M.sheetRects = S.rects; M.sheetCells = S.cellRects;
    } else {
      S.w = PAGE_W; S.h = M.L().pdfPages.length * (PAGE_H + PAGE_GAP);
      S.rects = M.sheetRects || {};
      S.cellRects = M.sheetCells || {};
    }
    S.ink.setAttribute('width', S.w); S.ink.setAttribute('height', S.h);
  }
  const union = (a, b) => { const x = Math.min(a.x, b.x), y = Math.min(a.y, b.y); return { x, y, w: Math.max(a.x + a.w, b.x + b.w) - x, h: Math.max(a.y + a.h, b.y + b.h) - y }; };
  const pad = (r, p) => ({ x: r.x - p, y: r.y - p, w: r.w + 2 * p, h: r.h + 2 * p });
  const inter = (a, b) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
  M.inter = inter;

  /* the problem's rect on a surface (slides: the whole slide) */
  function targetRect(S) {
    const c = M.st.cell;
    if (S.view === 'slides') return c != null && S.cells[c] ? S.cells[c] : { x: 0, y: 0, w: SLIDE_W, h: SLIDE_H };
    const cr = c != null && S.cellRects[M.st.prob] && S.cellRects[M.st.prob][c];
    const r = cr || S.rects[M.st.prob] || { x: 0, y: 0, w: PAGE_W, h: PAGE_H };
    if (M.st.fitPage || !M.settings.zoomToProblem) {
      const pg = Math.floor((r.y + r.h / 2) / (PAGE_H + PAGE_GAP));
      return { x: 0, y: pg * (PAGE_H + PAGE_GAP), w: PAGE_W, h: PAGE_H };
    }
    return r;
  }

  /* ---------------------------------------------------------------- free space + fit */
  M.insets = { top: 0, right: 0, bottom: 0, left: 0 };
  M.setInsets = function (o, animate = true) { Object.assign(M.insets, o); M.refit(animate); };
  function freeRect(aspect) {
    const vp = M.vp.getBoundingClientRect(), I = M.insets, g = 16;
    const A = { x: I.left + g, y: I.top + g, w: vp.width - I.left - I.right - 2 * g, h: vp.height - I.top - I.bottom - 2 * g };
    const obs = [];
    M.wins.forEach(w => { if (!w.docked && w.el.isConnected) obs.push(w.el.getBoundingClientRect()); });
    (M.opts.obstacles ? M.opts.obstacles() : []).forEach(e => e && obs.push(e.getBoundingClientRect ? e.getBoundingClientRect() : e));
    const O = obs.map(r => ({ x: r.left - vp.left, y: r.top - vp.top, w: r.width, h: r.height })).filter(o => o.w > 0 && inter(o, A));
    if (!O.length) return A;
    const xs = new Set([A.x, A.x + A.w]), ys = new Set([A.y, A.y + A.h]);
    O.forEach(o => {
      [o.x - g, o.x + o.w + g].forEach(x => { if (x > A.x && x < A.x + A.w) xs.add(x); });
      [o.y - g, o.y + o.h + g].forEach(y => { if (y > A.y && y < A.y + A.h) ys.add(y); });
    });
    const X = [...xs].sort((a, b) => a - b), Y = [...ys].sort((a, b) => a - b);
    let best = null, bs = -1;
    for (let i = 0; i < X.length; i++) for (let j = i + 1; j < X.length; j++)
      for (let k = 0; k < Y.length; k++) for (let l = k + 1; l < Y.length; l++) {
        const r = { x: X[i], y: Y[k], w: X[j] - X[i], h: Y[l] - Y[k] };
        if (O.some(o => inter(r, o))) continue;
        const s = Math.min(r.w / aspect, r.h);
        if (s > bs) { bs = s; best = r; }
      }
    return best || A;
  }
  M.freeRect = () => freeRect(16 / 9);
  function fitT(S, r) {
    const F = freeRect(r.w / r.h);
    const cap = S.view === 'slides' ? 1.5 : 2.4;
    const s = Math.max(0.05, Math.min(F.w / r.w, F.h / r.h, cap));
    return { s, x: F.x + (F.w - r.w * s) / 2 - r.x * s, y: F.y + (F.h - r.h * s) / 2 - r.y * s, F };
  }
  const tstr = T => `translate(${T.x.toFixed(1)}px,${T.y.toFixed(1)}px) scale(${T.s.toFixed(4)})`;
  function place(S, T, anim, extra) {
    S.host.style.transition = anim && DUR ? `transform ${DUR}ms ${EASE},opacity ${DUR}ms ${EASE}` : 'none';
    S.host.style.transform = tstr(T) + (extra || '');
    S.T = T;
    M.camAnim = !!(anim && DUR);
  }
  function spot(S) {
    const c = M.st.cell;
    if (S.view === 'slides') { // a focused box on a slide: frame it, dim the rest
      const r = c != null && S.cells[c];
      if (!r) { S.spot.classList.add('off'); return; }
      S.spot.classList.remove('off');
      Object.assign(S.spot.style, { left: r.x - 8 + 'px', top: r.y - 8 + 'px', width: r.w + 16 + 'px', height: r.h + 16 + 'px' });
      return;
    }
    const r = (c != null && S.cellRects[M.st.prob] && S.cellRects[M.st.prob][c]) || S.rects[M.st.prob];
    if (!r || M.st.fitPage === 'none' || M.st.free) { S.spot.classList.add('off'); return; }
    S.spot.classList.remove('off');
    Object.assign(S.spot.style, { left: r.x - 8 + 'px', top: r.y - 8 + 'px', width: r.w + 16 + 'px', height: r.h + 16 + 'px' });
  }
  M.refit = function (anim = true) {
    const S = M.surf[M.st.view]; if (!S) return;
    // free camera: the page stays where the teacher put it (only a focus moves it)
    if (!(M.st.free && S.view !== 'slides' && S.T)) place(S, fitT(S, targetRect(S)), anim);
    spot(S);
    M.emit('fit', S.T);
  };

  /* ---------------------------------------------------------------- free camera (sheet + PDF, opts.freeCam) */
  // the transform the surface shows right now (also in the middle of an animation: a new gesture takes over from here)
  function liveT(S) {
    const m = getComputedStyle(S.host).transform;
    const v = m && m !== 'none' ? m.match(/matrix\(([^)]+)\)/) : null;
    if (!v) return S.T;
    const [a, , , , e, f] = v[1].split(',').map(Number);
    return { s: a, x: e, y: f };
  }
  const freeView = () => M.opts.freeCam && M.st.view !== 'slides';
  function setFree(on) { if (M.st.free !== on) { M.st.free = on; M.emit('cam', on); } }
  // release focus exactly where the page is now: no jump, no snap-back
  M.release = function () {
    const S = M.surf[M.st.view]; if (!S || S.view === 'slides') return;
    place(S, liveT(S), false); setFree(true); spot(S); M.emit('fit', S.T);
  };
  M.focus = function () { setFree(false); M.refit(true); };
  // focus one box of a slide / sheet problem (null = the whole slide or the whole problem)
  M.focusCell = function (c) {
    const n = (M.P().cells || []).length;
    M.st.cell = c != null && c >= 0 && c < n ? c : null;
    setFree(false); M.refit(true);
    // an open tool follows the box when the box lists it (its own numbers)
    const box = M.st.cell != null && M.P().cells[M.st.cell];
    if (box) M.wins.forEach(w => { const t = (box.best || []).concat(box.support || []).find(x => x.k === w.k); if (t) M.openTool(t, { quiet: true }); });
    M.emit('cam', false); M.emit('cell', M.st.cell);
  };
  M.wholeSlide = () => M.focusCell(null);
  function clampT(S, T) {
    // keep at least a strip of the page inside the stage
    const vp = M.vp.getBoundingClientRect(), keep = 120;
    T.s = Math.max(0.12, Math.min(4, T.s));
    T.x = Math.min(vp.width - keep, Math.max(keep - S.w * T.s, T.x));
    T.y = Math.min(vp.height - keep, Math.max(keep - S.h * T.s, T.y));
    return T;
  }
  function freeTo(T, anim) { const S = M.surf[M.st.view]; place(S, clampT(S, T), anim); spot(S); M.emit('fit', S.T); }
  M.zoomBy = function (f, cx, cy) {
    if (!freeView()) return;
    const S = M.surf[M.st.view], T = liveT(S);
    M.release();
    const F = freeRect(1);
    cx = cx == null ? F.x + F.w / 2 : cx; cy = cy == null ? F.y + F.h / 2 : cy;
    const s = Math.max(0.12, Math.min(4, T.s * f)), px = (cx - T.x) / T.s, py = (cy - T.y) / T.s;
    freeTo({ s, x: cx - px * s, y: cy - py * s }, true);
  };
  function pageAtCentre(S) {
    const T = liveT(S), F = freeRect(1), y = (F.y + F.h / 2 - T.y) / T.s;
    const n = Math.max(1, Math.round(S.h / (PAGE_H + PAGE_GAP)));
    return { pg: Math.max(0, Math.min(n - 1, Math.floor(y / (PAGE_H + PAGE_GAP)))), n };
  }
  M.wholePage = function () {
    if (!freeView()) return;
    const S = M.surf[M.st.view], { pg } = pageAtCentre(S);
    M.release();
    freeTo(fitT(S, { x: 0, y: pg * (PAGE_H + PAGE_GAP), w: PAGE_W, h: PAGE_H }), true);
  };
  M.pageBy = function (d) {
    if (!freeView()) return;
    const S = M.surf[M.st.view], { pg, n } = pageAtCentre(S), to = Math.max(0, Math.min(n - 1, pg + d));
    M.release();
    freeTo(fitT(S, { x: 0, y: to * (PAGE_H + PAGE_GAP), w: PAGE_W, h: PAGE_H }), true);
  };
  M.pageInfo = function () { const S = M.surf[M.st.view]; return S && S.view !== 'slides' ? pageAtCentre(S) : { pg: 0, n: 1 }; };
  function bindCam() {
    const vp = M.vp, pts = new Map();
    let g = null;
    const loc = e => { const r = vp.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
    const mid = () => { const a = [...pts.values()]; return { x: a.reduce((s, p) => s + p.x, 0) / a.length, y: a.reduce((s, p) => s + p.y, 0) / a.length }; };
    const spread = () => { const a = [...pts.values()]; return a.length < 2 ? 1 : Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y) || 1; };
    const rebase = () => { const S = M.surf[M.st.view]; g = { S, T0: S.T, c0: mid(), d0: spread(), moved: g ? g.moved : false }; };
    vp.addEventListener('pointerdown', e => {
      if (M.opts.freeCam && M.st.view === 'slides' && M.st.cell != null && !['pen', 'hl', 'erase'].includes(M.st.ink)) {
        pts.set(e.pointerId, loc(e)); g = { slide: true, c0: loc(e) }; return;
      }
      if (!freeView()) return;
      const inking = ['pen', 'hl', 'erase'].includes(M.st.ink);
      pts.set(e.pointerId, loc(e));
      if (inking && pts.size < 2) return; // one finger or the pen writes; two fingers move the page
      if (inking) Object.values(M.surf).forEach(S => S.cancel && S.cancel());
      if (pts.size > 1 || (g && g.moved)) { M.release(); g = { moved: true }; }
      rebase();
    });
    addEventListener('pointermove', e => {
      if (!g || !pts.has(e.pointerId)) return;
      pts.set(e.pointerId, loc(e));
      const c = mid();
      if (g.slide) {
        if (pts.size > 1 || Math.hypot(c.x - g.c0.x, c.y - g.c0.y) >= 8) { g.slide = false; g.moved = true; g.done = true; M._noClick = Date.now(); M.wholeSlide(); }
        return;
      }
      if (g.done || !freeView()) return;
      if (!g.moved) {
        if (Math.hypot(c.x - g.c0.x, c.y - g.c0.y) < 8) return;
        // past the threshold: let go of focus here and move from this point on (no jump)
        M.release(); g.moved = true; g.T0 = g.S.T; g.c0 = c; g.d0 = spread();
        document.body.classList.add('panning');
      }
      const T0 = g.T0, s = pts.size > 1 ? Math.max(0.12, Math.min(4, T0.s * spread() / g.d0)) : T0.s;
      const px = (g.c0.x - T0.x) / T0.s, py = (g.c0.y - T0.y) / T0.s;
      freeTo({ s, x: c.x - px * s, y: c.y - py * s }, false);
    });
    const up = e => {
      if (!pts.has(e.pointerId)) return;
      pts.delete(e.pointerId);
      if (!g) return;
      if (g.moved) M._noClick = Date.now();
      if (pts.size) rebase(); else { g = null; document.body.classList.remove('panning'); }
    };
    addEventListener('pointerup', up); addEventListener('pointercancel', up);
    vp.addEventListener('wheel', e => {
      if (M.opts.freeCam && M.st.view === 'slides') { if (M.st.cell != null && (!e.ctrlKey || e.deltaY > 0)) { e.preventDefault(); M.wholeSlide(); } return; }
      if (!freeView()) return;
      e.preventDefault();
      const S = M.surf[M.st.view];
      if (!M.st.free || M.camAnim) M.release();
      const T = S.T;
      if (e.ctrlKey) { const p = loc(e), s = Math.max(0.12, Math.min(4, T.s * Math.exp(-e.deltaY * 0.004))); freeTo({ s, x: p.x - (p.x - T.x) / T.s * s, y: p.y - (p.y - T.y) / T.s * s }, false); }
      else freeTo({ s: T.s, x: T.x - (e.shiftKey ? e.deltaY : e.deltaX), y: T.y - (e.shiftKey ? 0 : e.deltaY) }, false);
    }, { passive: false });
  }
  /* the problem on screen (viewport coords) */
  M.problemScreenRect = function () {
    const S = M.surf[M.st.view], r = targetRect(S), T = S.T;
    return { x: T.x + r.x * T.s, y: T.y + r.y * T.s, w: r.w * T.s, h: r.h * T.s };
  };

  /* ---------------------------------------------------------------- build / lesson */
  M.build = function () {
    $$('.surf', M.vp).forEach(e => e.remove());
    M.surf = {};
    ['pdf', 'sheet', 'slides'].forEach(v => { const S = surface(v); M.surf[v] = S; M.vp.appendChild(S.host); });
    measure(M.surf.sheet); measure(M.surf.pdf); measure(M.surf.slides);
    ['slides', 'sheet', 'pdf'].forEach(v => bindSurface(M.surf[v]));
    renderSlide(false);
    const S = M.surf[M.st.view];
    S.host.style.visibility = 'visible'; S.host.style.opacity = '1';
    M.refit(false);
    redrawInk();
  };
  M.setLesson = function (i, prob = 0) {
    if (i === M.st.lesson && M.surf.slides) return M.go(prob);
    M.st.lesson = i; M.st.prob = prob; M.st.cell = null; M.st.free = false;
    M.wins.slice().forEach(w => M.closeTool(w.k, true));
    M.build();
    M.emit('problem', M.P()); M.emit('lesson', M.L());
    syncHash();
  };

  /* ---------------------------------------------------------------- slides + problem change */
  function renderSlide() {
    const S = M.surf.slides, p = M.P();
    const sec = S.root.querySelector('section');
    sec.setAttribute('data-sec', p.part);
    sec.innerHTML = p.slide;
    applyMagic(S);
    measureCells(S);
  }
  // the boxes of a slide with several problems, in slide coordinates (only when the problem lists cells)
  const CELL_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  function measureCells(S) {
    const p = M.P(), c = S.content.getBoundingClientRect(), k = c.width / SLIDE_W || 1;
    S.cells = (p.cells || []).length ? $$(CELL_SEL, S.content).slice(0, p.cells.length).map(el => { const b = el.getBoundingClientRect(); return pad({ x: (b.left - c.left) / k, y: (b.top - c.top) / k, w: b.width / k, h: b.height / k }, 14); }) : [];
  }
  M.cellAtSlide = function (e) {
    const S = M.surf.slides, [x, y] = pt(S, e);
    const i = S.cells.findIndex(r => x >= r.x && x <= r.x + r.w && y >= r.y && y <= r.y + r.h);
    return i < 0 ? null : i;
  };
  M.go = function (i, opt = {}) {
    const L = M.L();
    i = Math.max(0, Math.min(L.problems.length - 1, i));
    const cell = opt.cell != null && (L.problems[i].cells || [])[opt.cell] ? opt.cell : null;
    if (i === M.st.prob && !opt.force) { if (cell !== M.st.cell || M.st.free) M.focusCell(cell); return; }
    M.st.cell = cell;
    const dir = i > M.st.prob ? 1 : -1;
    M.st.prob = i;
    setFree(false); // a new problem is always in focus
    const S = M.surf[M.st.view];
    if (M.st.view === 'slides') {
      const style = M.opts.probTransition || 'slide';
      const out = style === 'zoom' ? ' scale(1.04)' : ` translateX(${-40 * dir}px)`;
      const inn = style === 'zoom' ? ' scale(.92)' : ` translateX(${40 * dir}px)`;
      if (!DUR) { renderSlide(); redrawInk(); M.refit(false); }
      else {
        S.host.style.transition = `transform ${DUR * .45}ms ease-in,opacity ${DUR * .45}ms ease-in`;
        S.host.style.transform = tstr(S.T) + out; S.host.style.opacity = '0';
        setTimeout(() => {
          renderSlide(); redrawInk();
          const T = fitT(S, targetRect(S));
          place(S, T, false, inn); S.host.style.opacity = '0';
          void S.host.offsetWidth;
          place(S, T, true); S.host.style.opacity = '1';
        }, DUR * .45);
      }
    } else {
      M.refit(true);
    }
    // an open tool follows the problem: it reloads with the new problem's numbers when the problem lists it
    M.wins.forEach(w => { w.ctx.pkey = `${M.st.lesson}:${M.st.prob}`; const t = bestFor(w.k); if (t) M.openTool(t, { quiet: true }); });
    M.emit('problem', M.P());
    syncHash();
  };
  // with opts.cellStep, ◀ ▶ also step through the boxes of a slide with several problems
  M.next = function () {
    const n = (M.P().cells || []).length;
    if (M.opts.cellStep && n && (M.st.cell == null || M.st.cell < n - 1)) return M.focusCell(M.st.cell == null ? 0 : M.st.cell + 1);
    M.go(M.st.prob + 1);
  };
  M.prev = function () {
    if (M.opts.cellStep && M.st.cell != null) return M.focusCell(M.st.cell > 0 ? M.st.cell - 1 : null);
    M.go(M.st.prob - 1);
  };
  // the tool's settings from the problem (the focused box first, when the problem has boxes)
  function bestFor(k) {
    const p = M.P(), c = M.st.cell != null && (p.cells || [])[M.st.cell];
    return (c ? (c.best || []).concat(c.support || []) : []).concat(p.best, p.support).find(t => t.k === k);
  }
  M.bestFor = bestFor;
  M.curLabel = () => { const p = M.P(), c = M.st.cell != null && (p.cells || [])[M.st.cell]; return c ? c.label : p.label; };
  // a tool the problem does not use opens on a small example, labelled as one (never an empty "from the problem: 0")
  M.EXAMPLES = {
    base10: { h: 1, t: 2, o: 4 }, decgrid: { value: 0.4, unit: 'tenths' },
    numberline: { from: 0, to: 10, step: 1, jumps: [[0, 2], [2, 4], [4, 6]] },
  };

  /* ---------------------------------------------------------------- view switch with FLIP morph */
  M.setView = function (v) {
    if (v === M.st.view || !M.surf[v]) return;
    const A = M.surf[M.st.view], B = M.surf[v];
    setFree(false); // the same problem stays in focus on the new view
    const from = M.problemScreenRect();
    M.st.view = v;
    const rB = targetRect(B), T1 = fitT(B, rB);
    // B starts where the problem was on screen, then settles into its fitted place
    const s0 = Math.min(from.w / rB.w, from.h / rB.h);
    const T0 = { s: s0, x: from.x + (from.w - rB.w * s0) / 2 - rB.x * s0, y: from.y + (from.h - rB.h * s0) / 2 - rB.y * s0 };
    B.host.style.visibility = 'visible';
    place(B, T0, false); B.host.style.opacity = '0';
    void B.host.offsetWidth;
    place(B, T1, true); B.host.style.opacity = '1';
    spot(B);
    // A follows: its problem flies to where B's problem lands, and fades
    const rA = A.view === 'slides' ? { x: 0, y: 0, w: SLIDE_W, h: SLIDE_H } : (A.rects[M.st.prob] || rB);
    const to = { x: T1.x + rB.x * T1.s, y: T1.y + rB.y * T1.s, w: rB.w * T1.s, h: rB.h * T1.s };
    const sA = Math.min(to.w / rA.w, to.h / rA.h);
    place(A, { s: sA, x: to.x + (to.w - rA.w * sA) / 2 - rA.x * sA, y: to.y + (to.h - rA.h * sA) / 2 - rA.y * sA }, true);
    A.host.style.opacity = '0';
    A.host.style.pointerEvents = 'none'; B.host.style.pointerEvents = '';
    setTimeout(() => { if (M.st.view !== A.view) A.host.style.visibility = 'hidden'; }, DUR + 30);
    redrawInk();
    M.emit('view', v);
    syncHash();
  };
  M.toggleFitPage = function () { M.st.fitPage = !M.st.fitPage; M.refit(true); M.emit('view', M.st.view); };

  /* ---------------------------------------------------------------- ink + magic */
  const inkStore = {};
  const inkKey = S => S.view === 'slides' ? `${M.st.lesson}:${M.st.prob}:slides` : `${M.st.lesson}:${S.view}`;
  const layer = S => (inkStore[inkKey(S)] = inkStore[inkKey(S)] || { paths: [], magic: [], answers: [] });
  const undoStack = [];
  function redrawInk() {
    Object.values(M.surf).forEach(S => {
      const Ly = layer(S);
      S.ink.innerHTML = Ly.paths.map(p => `<path d="${p.d}" stroke="${p.c}" stroke-width="${p.w}" ${p.o ? `stroke-opacity="${p.o}"` : ''}/>`).join('');
      S.ink.setAttribute('width', S.w); S.ink.setAttribute('height', S.h);
    });
  }
  M.setInk = function (mode) {
    M.st.ink = mode;
    Object.values(M.surf).forEach(S => {
      S.ink.classList.toggle('on', mode === 'pen' || mode === 'hl' || mode === 'erase');
      S.ink.classList.toggle('erase', mode === 'erase');
    });
    document.body.dataset.ink = mode;
    M.emit('ink', mode);
  };
  M.undo = function () {
    const a = undoStack.pop(); if (!a) return M.toast('Nothing to undo');
    const Ly = inkStore[a.key]; if (!Ly) return;
    if (a.type === 'path') Ly.paths.splice(Ly.paths.indexOf(a.item), 1);
    if (a.type === 'erase') Ly.paths.splice(a.at, 0, a.item);
    if (a.type === 'magic') { Ly.magic = Ly.magic.filter(m => m !== a.item); }
    redrawInk(); Object.values(M.surf).forEach(applyMagic);
  };
  M.clearInk = function () {
    const S = M.surf[M.st.view], Ly = layer(S);
    Ly.paths = []; Ly.magic = []; Ly.answers = [];
    redrawInk(); applyMagic(S); M.toast('Ink cleared on this ' + (S.view === 'slides' ? 'slide' : 'page view'));
  };
  function pt(S, e) {
    const c = S.content.getBoundingClientRect(), k = c.width / (S.view === 'slides' ? SLIDE_W : PAGE_W);
    return [(e.clientX - c.left) / k, (e.clientY - c.top) / k];
  }
  const SHAPES = 'rect,circle,ellipse,polygon,path';
  function applyMagic(S) {
    const Ly = layer(S);
    const shapes = $$(SHAPES, S.content).filter(e => !e.closest('svg.ink'));
    shapes.forEach(e => { if (e.dataset.mgfill) { e.style.fill = ''; delete e.dataset.mgfill; } });
    Ly.magic.forEach(m => { const e = shapes[m.i]; if (e) { e.style.fill = m.c; e.dataset.mgfill = '1'; } });
    // magic answers
    $$('.mgans', S.content).forEach(e => e.remove());
    $$('[data-mgshown]', S.content).forEach(e => { e.textContent = ''; e.removeAttribute('data-mgshown'); e.classList.remove('mgbox'); });
    const ans = S.root.querySelector('.answer'); if (ans) ans.hidden = !Ly.answers.includes('slide');
    Ly.answers.forEach(a => {
      if (a === 'slide') return;
      if (typeof a === 'number') {
        const r = S.rects[a]; if (!r) return;
        const d = h('div', 'mgans', M.L().problems[a].answer); d.style.left = r.x + r.w - 20 + 'px'; d.style.top = r.y + r.h - 20 + 'px'; d.style.transform = 'translate(-100%,-100%)';
        S.content.appendChild(d);
      } else {
        const b = $$('.box[data-an]', S.content)[+a.slice(1)];
        if (b) { b.textContent = b.dataset.an; b.dataset.mgshown = '1'; b.classList.add('mgbox'); }
      }
    });
  }
  function bindSurface(S) {
    let cur = null;
    S.ink.addEventListener('pointerdown', e => {
      if (M.settings.stylusOnly && e.pointerType === 'touch') return;
      const mode = M.st.ink;
      if (mode === 'erase') { eraseAt(S, e); S.ink.setPointerCapture(e.pointerId); cur = { erase: true }; return; }
      e.preventDefault();
      S.ink.setPointerCapture(e.pointerId);
      const p = pt(S, e);
      const item = mode === 'hl' ? { d: '', c: '#FFD84D', w: 30, o: .45 } : { d: '', c: M.st.pen.color, w: M.st.pen.size };
      cur = { pts: [p], item, el: document.createElementNS('http://www.w3.org/2000/svg', 'path') };
      cur.el.setAttribute('stroke', item.c); cur.el.setAttribute('stroke-width', item.w); if (item.o) cur.el.setAttribute('stroke-opacity', item.o);
      cur.el.setAttribute('d', `M${p[0]},${p[1]} l0.1,0`);
      S.ink.appendChild(cur.el);
    });
    S.ink.addEventListener('pointermove', e => {
      if (!cur) return;
      if (cur.erase) return eraseAt(S, e);
      cur.pts.push(pt(S, e));
      cur.el.setAttribute('d', smooth(cur.pts));
    });
    const end = () => {
      if (!cur) return;
      if (!cur.erase) { cur.item.d = smooth(cur.pts) || cur.el.getAttribute('d'); layer(S).paths.push(cur.item); undoStack.push({ type: 'path', key: inkKey(S), item: cur.item }); }
      cur = null;
    };
    S.ink.addEventListener('pointerup', end); S.ink.addEventListener('pointercancel', end);
    S.cancel = () => { if (cur && cur.el) cur.el.remove(); cur = null; }; // a second finger: move the page instead
    // taps on the content: magic colour, magic answer, pick a problem on the sheet
    S.content.addEventListener('click', e => {
      if (M._noClick && Date.now() - M._noClick < 350) return; // the end of a drag that moved the page
      const mode = M.st.ink;
      if (mode === 'magic') {
        // the smallest shape under the finger wins (a tap on a label inside a part still colours that part)
        const shapes = $$(SHAPES, S.content).filter(x => !x.closest('svg.ink'));
        let t = e.target.closest(SHAPES);
        if (!t) {
          let best = Infinity;
          shapes.forEach(s => { const b = s.getBoundingClientRect(); if (e.clientX >= b.left && e.clientX <= b.right && e.clientY >= b.top && e.clientY <= b.bottom && b.width * b.height < best && b.width < 400) { best = b.width * b.height; t = s; } });
        }
        if (!t || t.closest('svg.ink')) return;
        const i = shapes.indexOf(t), Ly = layer(S);
        const had = Ly.magic.find(m => m.i === i);
        if (had) { Ly.magic = Ly.magic.filter(m => m !== had); if (had.c === M.st.mg) { applyMagic(S); return; } }
        const item = { i, c: M.st.mg }; Ly.magic.push(item); undoStack.push({ type: 'magic', key: inkKey(S), item });
        applyMagic(S); return;
      }
      if (mode === 'answer') {
        const Ly = layer(S);
        let key = null;
        if (S.view === 'slides') key = 'slide';
        else if (S.view === 'sheet') {
          const b = e.target.closest('.box[data-an]');
          if (b) key = 'b' + $$('.box[data-an]', S.content).indexOf(b);
          else { const q = probAt(S, e); if (q != null) key = q; }
        } else { const q = probAt(S, e); if (q != null) key = q; }
        if (key == null) return;
        const i = Ly.answers.indexOf(key);
        if (i >= 0) Ly.answers.splice(i, 1); else Ly.answers.push(key);
        applyMagic(S); return;
      }
      if (mode === 'pointer' && S.view === 'slides' && M.opts.freeCam) {
        const c = M.cellAtSlide(e);
        if (c != null && c !== M.st.cell) M.focusCell(c);
      }
      if (mode === 'pointer' && S.view !== 'slides') {
        const q = probAt(S, e), c = q != null ? cellAt(S, e, q) : null;
        if (q != null && M.opts.freeCam && (q !== M.st.prob || c !== M.st.cell || M.st.free)) { M.go(q, { cell: c }); return; }
        if (q != null && q !== M.st.prob) M.go(q);
        else if (q != null && M.st.free) M.focus(); // tap the problem again: focus it
      }
    });
  }
  function cellAt(S, e, q) {
    const [x, y] = pt(S, e), cr = S.cellRects[q] || [];
    const i = cr.findIndex(r => r && x >= r.x && x <= r.x + r.w && y >= r.y && y <= r.y + r.h);
    return i < 0 ? null : i;
  }
  function probAt(S, e) {
    const [x, y] = pt(S, e);
    let best = null;
    Object.entries(S.rects).forEach(([i, r]) => { if (x >= r.x && x <= r.x + r.w && y >= r.y && y <= r.y + r.h) best = +i; });
    return best;
  }
  function eraseAt(S, e) {
    const el = S.root.elementFromPoint ? S.root.elementFromPoint(e.clientX, e.clientY) : null;
    if (!el || el.tagName !== 'path' || !el.closest('svg.ink')) return;
    const idx = [...S.ink.children].indexOf(el), Ly = layer(S);
    if (idx < 0 || !Ly.paths[idx]) return;
    const item = Ly.paths.splice(idx, 1)[0];
    undoStack.push({ type: 'erase', key: inkKey(S), item, at: idx });
    redrawInk();
  }
  function smooth(p) {
    if (p.length < 2) return '';
    let d = `M${p[0][0].toFixed(1)},${p[0][1].toFixed(1)}`;
    for (let i = 1; i < p.length - 1; i++) {
      const mx = (p[i][0] + p[i + 1][0]) / 2, my = (p[i][1] + p[i + 1][1]) / 2;
      d += ` Q${p[i][0].toFixed(1)},${p[i][1].toFixed(1)} ${mx.toFixed(1)},${my.toFixed(1)}`;
    }
    const l = p[p.length - 1];
    return d + ` L${l[0].toFixed(1)},${l[1].toFixed(1)}`;
  }
  M.PEN_COLORS = ['#1B4F9C', '#C62828', '#2E7D32', '#111111'];
  M.MAGIC_COLORS = ['#F4B400', '#E53935', '#1E88E5', '#43A047', '#8E24AA', '#FB8C00'];

  /* ---------------------------------------------------------------- tools */
  const fr = (n, d) => `<span class="frac"><i>${n}</i><i>${d}</i></span>`;
  const fmt = (x, dec) => (dec ? x.toFixed(dec) : String(Math.round(x))).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  M.TOOLS = {
    decgrid: {
      size: [560, 600],
      init(spec, ctx) {
        // which unit? 1) what the teacher chose on this problem, 2) the problem's own unit, 3) the last one used
        const mine = LS.get(`dg:${ctx.pkey}`, null), last = LS.get('dg:last', null);
        let unit, src;
        if (mine) { unit = mine; src = `You chose <b>${mine}</b> for this problem`; }
        else if (spec.example) { unit = last || spec.unit; src = `Example to start: <b>${spec.value}</b> (this problem has no decimal)`; }
        else if (spec.unit) { unit = spec.unit; src = spec.value || spec.target ? `From the problem: <b>${spec.value || spec.target}</b> is in <b>${spec.unit}</b>` : `From the problem: <b>${spec.unit}</b>`; }
        else if (last) { unit = last; src = `Last used: <b>${last}</b>`; }
        else { unit = 'tenths'; src = 'Tenths to start'; }
        const v = spec.value || 0;
        return { unit, n: Math.round(v * (unit === 'tenths' ? 10 : 100)), target: spec.target, src };
      },
      ctl: st => `<div class="seg" role="group" aria-label="Unit">
          <button data-act="unit" data-v="tenths" class="${st.unit === 'tenths' ? 'on' : ''}">Tenths</button>
          <button data-act="unit" data-v="hundredths" class="${st.unit === 'hundredths' ? 'on' : ''}">Hundredths</button></div>
        <button class="tbtn" data-act="n" data-v="-1" aria-label="one less">−</button><button class="tbtn" data-act="n" data-v="1" aria-label="one more">+</button>
        <button class="tbtn wide" data-act="n" data-v="0">Clear</button>`,
      act(st, a, v, ctx) {
        const D10 = st.unit === 'tenths' ? 10 : 100;
        if (a === 'unit' && v !== st.unit) {
          st.n = v === 'hundredths' ? st.n * 10 : Math.round(st.n / 10); st.unit = v;
          LS.set(`dg:${ctx.pkey}`, v); LS.set('dg:last', v); st.src = `You chose <b>${v}</b> · remembered`;
        }
        if (a === 'n') st.n = v === '0' ? 0 : Math.max(0, Math.min(D10, st.n + +v));
        if (a === 'cell') { const c = +v + 1; st.n = st.n === c ? c - 1 : c; }
      },
      draw(st, w, hh) {
        const S = Math.max(60, Math.min(w - 24, hh - 16)), x0 = (w - S) / 2, y0 = (hh - S) / 2;
        let g = '';
        if (st.unit === 'tenths') {
          const cw = S / 10;
          for (let i = 0; i < 10; i++) g += `<rect data-act="cell" data-v="${i}" x="${x0 + i * cw}" y="${y0}" width="${cw}" height="${S}" fill="${i < st.n ? '#5B9BD5' : '#fff'}" stroke="#1F3A5F" stroke-width="2"/>`;
        } else {
          const c = S / 10;
          for (let col = 0; col < 10; col++) for (let r = 0; r < 10; r++) {
            const i = col * 10 + r;
            g += `<rect data-act="cell" data-v="${i}" x="${x0 + col * c}" y="${y0 + r * c}" width="${c}" height="${c}" fill="${i < st.n ? '#5B9BD5' : '#fff'}" stroke="#7A8CA5" stroke-width="1"/>`;
          }
          for (let col = 0; col <= 10; col++) g += `<line x1="${x0 + col * c}" y1="${y0}" x2="${x0 + col * c}" y2="${y0 + S}" stroke="#1F3A5F" stroke-width="2.5" pointer-events="none"/>`;
        }
        g += `<rect x="${x0}" y="${y0}" width="${S}" height="${S}" fill="none" stroke="#1F3A5F" stroke-width="4" pointer-events="none"/>`;
        return g;
      },
      read(st) {
        const d = st.unit === 'tenths' ? 10 : 100, dec = st.unit === 'tenths' ? 1 : 2;
        let s = `<b>${st.n}</b> ${st.unit} = ${fr(st.n, d)} = <b>${(st.n / d).toFixed(dec)}</b>`;
        if (st.target != null) s += st.n / d === st.target ? ` <span class="ok">✓ ${st.target}</span>` : ` <span class="goal">goal ${st.target}</span>`;
        return s;
      }
    },
    base10: {
      size: [620, 560],
      init(spec, ctx) {
        const mine = LS.get('b10:mode', null);
        return { h: spec.h || 0, t: spec.t || 0, o: spec.o || 0, mode: spec.mode || mine || 'blocks', hint: spec.hint || '',
          src: `${spec.example ? 'Example to start' : 'From the problem'}: <b>${fmt((spec.h || 0) * 100 + (spec.t || 0) * 10 + (spec.o || 0))}</b>` + (mine && !spec.mode ? ` · ${mine} (last used)` : '') };
      },
      ctl: st => `<div class="seg"><button data-act="mode" data-v="blocks" class="${st.mode === 'blocks' ? 'on' : ''}">Blocks</button><button data-act="mode" data-v="bundles" class="${st.mode === 'bundles' ? 'on' : ''}">Bundles</button></div>
        <button class="tbtn wide" data-act="brk" ${st.h ? '' : 'disabled'}>Break 100 → 10 tens</button>
        <button class="tbtn wide" data-act="mk" ${st.t >= 10 ? '' : 'disabled'}>10 tens → 100</button>`,
      act(st, a, v) {
        if (a === 'mode') { st.mode = v; LS.set('b10:mode', v); }
        if (a === 'brk' && st.h) { st.h--; st.t += 10; }
        if (a === 'mk' && st.t >= 10) { st.t -= 10; st.h++; }
        if ('hto'.includes(a) && a.length === 1) st[a] = Math.max(0, Math.min(a === 'h' ? 9 : 30, st[a] + +v));
      },
      draw(st, w, hh) {
        // columns share the width by what they hold; each has its own big - and + at the bottom (52 px)
        const minW = Math.min(150, w / 3), wt = [st.h ? .52 : .26, st.t ? .34 : .2, st.o ? .22 : .16], sum = wt[0] + wt[1] + wt[2];
        const wT = Math.max(minW, w * wt[1] / sum), wO = Math.max(minW, w * wt[2] / sum), wH = Math.max(minW, w - wT - wO);
        const cols = [['Hundreds', wH / w, '#E3EEF9', 'h'], ['Tens', wT / w, '#E8F5E9', 't'], ['Ones', wO / w, '#FFF4DE', 'o']];
        let x = 0, g = '';
        const top = 38, foot = 66;
        cols.forEach(([name, f, bg, key], ci) => {
          const cw = w * f;
          g += `<rect x="${x + 3}" y="3" width="${cw - 6}" height="${hh - 6}" rx="12" fill="${bg}" stroke="#B8C4D2"/>`;
          g += `<text x="${x + cw / 2}" y="28" text-anchor="middle" font-size="19" font-family="Lexend" font-weight="700" fill="#334">${name} <tspan fill="#1F4E8C">${st[key]}</tspan></text>`;
          [[-1, '−', x + cw / 2 - 34], [1, '+', x + cw / 2 + 34]].forEach(([d, lab, cx]) => {
            g += `<g data-act="${key}" data-v="${d}" style="cursor:pointer"><circle cx="${cx}" cy="${hh - foot / 2 - 2}" r="26" fill="#fff" stroke="#9AA9BA" stroke-width="2"/><text x="${cx}" y="${hh - foot / 2 + 7}" text-anchor="middle" font-size="28" font-weight="700" fill="#334" pointer-events="none">${lab}</text></g>`;
          });
          const n = st[key], ih = hh - top - foot - 8, iw = cw - 20, ix = x + 10, iy = top + 4;
          if (ci === 0) { // flats: up to 9
            const per = n > 4 ? 3 : 2, rows = Math.max(1, Math.ceil(n / per));
            const sz = Math.max(10, Math.min(iw / per - 8, ih / Math.max(rows, 2) - 8, 130));
            for (let i = 0; i < n; i++) {
              const fx = ix + (i % per) * (sz + 8) + (iw - per * (sz + 8)) / 2 + 4, fy = iy + Math.floor(i / per) * (sz + 8);
              g += st.mode === 'blocks' ? flat(fx, fy, sz) : bag(fx, fy, sz);
            }
          } else if (ci === 1) {
            const per = 10, rows = Math.max(1, Math.ceil(n / per));
            const rh = Math.max(10, Math.min(ih / Math.max(rows, 2) - 8, 130)), rw = Math.max(4, Math.min(iw / per - 3, rh / 6));
            for (let i = 0; i < n; i++) {
              const fx = ix + (i % per) * (rw + 3) + (iw - per * (rw + 3)) / 2, fy = iy + Math.floor(i / per) * (rh + 8);
              g += st.mode === 'blocks' ? rod(fx, fy, rw, rh) : bundle(fx, fy, rw, rh);
            }
          } else {
            const per = 5, sz = Math.max(6, Math.min(iw / per - 4, 26));
            for (let i = 0; i < n; i++) {
              const fx = ix + (i % per) * (sz + 4) + (iw - per * (sz + 4)) / 2, fy = iy + Math.floor(i / per) * (sz + 6);
              g += st.mode === 'blocks' ? `<rect x="${fx}" y="${fy}" width="${sz}" height="${sz}" fill="#F6C344" stroke="#8a6a10"/>` : `<rect x="${fx + sz / 2 - 3}" y="${fy}" width="6" height="${sz * 1.6}" rx="3" fill="#E7B85A" stroke="#8a6a10"/>`;
            }
          }
          x += cw;
        });
        return g;
        function flat(x, y, s) {
          let r = `<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#7FB2E5" stroke="#1F4E8C" stroke-width="2"/>`;
          for (let i = 1; i < 10; i++) r += `<line x1="${x + i * s / 10}" y1="${y}" x2="${x + i * s / 10}" y2="${y + s}" stroke="#1F4E8C" stroke-width=".8"/><line x1="${x}" y1="${y + i * s / 10}" x2="${x + s}" y2="${y + i * s / 10}" stroke="#1F4E8C" stroke-width=".8"/>`;
          return r;
        }
        function rod(x, y, w, hh) {
          let r = `<rect x="${x}" y="${y}" width="${w}" height="${hh}" fill="#81C784" stroke="#2E7D32" stroke-width="1.5"/>`;
          for (let i = 1; i < 10; i++) r += `<line x1="${x}" y1="${y + i * hh / 10}" x2="${x + w}" y2="${y + i * hh / 10}" stroke="#2E7D32" stroke-width=".7"/>`;
          return r;
        }
        function bundle(x, y, w, hh) {
          let r = '';
          for (let i = 0; i < 4; i++) r += `<rect x="${x + i * w / 4}" y="${y}" width="${w / 4.5}" height="${hh}" rx="1.5" fill="#E7B85A" stroke="#8a6a10" stroke-width=".6"/>`;
          return r + `<rect x="${x - 1}" y="${y + hh * .45}" width="${w + 2}" height="${Math.max(5, hh * .08)}" fill="#C62828"/>`;
        }
        function bag(x, y, s) {
          return `<path d="M${x + s * .15},${y + s * .25} Q${x + s * .5},${y + s * .05} ${x + s * .85},${y + s * .25} L${x + s * .95},${y + s * .95} L${x + s * .05},${y + s * .95} Z" fill="#E7B85A" stroke="#8a6a10" stroke-width="2"/>
            <rect x="${x + s * .12}" y="${y + s * .26}" width="${s * .76}" height="${s * .08}" fill="#C62828"/>
            <text x="${x + s / 2}" y="${y + s * .72}" text-anchor="middle" font-size="${s * .26}" font-family="Lexend" font-weight="700" fill="#5a3d00">100</text>`;
        }
      },
      read(st) {
        const v = st.h * 100 + st.t * 10 + st.o;
        let s = `${st.h} hundreds, ${st.t} tens, ${st.o} ones = <b>${fmt(v)}</b>`;
        if (v && v % 10 === 0 && !st.o) s += ` <span class="sub">(${v / 10} tens)</span>`;
        return s + (st.hint ? ` <span class="hint">${esc(st.hint)}</span>` : '');
      }
    },
    numberline: {
      size: [900, 340], wide: true,
      init(spec) {
        return { from: spec.from, to: spec.to, step: spec.step, dec: spec.dec || 0, jumps: spec.jumps || [], marks: spec.marks || [], shown: 0,
          src: `${spec.example ? 'Example to start' : 'From the problem'}: <b>${fmt(spec.from, spec.dec)} to ${fmt(spec.to, spec.dec)}</b>, steps of ${fmt(spec.step, spec.dec)}` };
      },
      ctl: st => `<button class="tbtn wide" data-act="next" ${st.jumps.length ? '' : 'disabled'}>Next jump ▶</button><button class="tbtn wide" data-act="all" ${st.jumps.length ? '' : 'disabled'}>Show all</button><button class="tbtn wide" data-act="reset">Reset</button>`,
      act(st, a) { if (a === 'next') st.shown = Math.min(st.jumps.length, st.shown + 1); if (a === 'all') st.shown = st.jumps.length; if (a === 'reset') st.shown = 0; },
      draw(st, w, hh) {
        const pad = 46, y = hh * .68, n = Math.round((st.to - st.from) / st.step), X = v => pad + (v - st.from) / (st.to - st.from) * (w - 2 * pad);
        const fs = Math.max(14, Math.min(24, (w - 2 * pad) / n / 2.6));
        let g = `<line x1="${pad - 20}" y1="${y}" x2="${w - pad + 20}" y2="${y}" stroke="#222" stroke-width="3"/>`;
        const gap = (w - 2 * pad) / n, lw = fs * .62 * fmt(st.to, st.dec).length + 10;
        const k = [1, 2, 5, 10].find(k => gap * k >= lw) || 10;
        for (let i = 0; i <= n; i++) {
          const v = st.from + i * st.step, x = X(v), lab = i % k === 0 || i === n;
          g += `<line x1="${x}" y1="${y - 12}" x2="${x}" y2="${y + 12}" stroke="#222" stroke-width="2.5"/>` + (lab ? `<text x="${x}" y="${y + 12 + fs + 4}" text-anchor="middle" font-size="${fs}" font-family="Andika">${fmt(v, st.dec)}</text>` : '');
        }
        st.jumps.slice(0, st.shown).forEach(([a, b]) => {
          const xa = X(a), xb = X(b), top = y - Math.min(90, (xb - xa) * .55 + 20);
          g += `<path d="M${xa},${y - 4} Q${(xa + xb) / 2},${top} ${xb},${y - 4}" fill="none" stroke="#C62828" stroke-width="3"/><path d="M${xb - 9},${y - 14} L${xb},${y - 4} L${xb - 12},${y - 2}" fill="none" stroke="#C62828" stroke-width="3"/>
            <text x="${(xa + xb) / 2}" y="${top + (y - top) / 2 - 8}" text-anchor="middle" font-size="${Math.min(22, fs)}" font-weight="700" fill="#C62828" font-family="Andika">+${fmt(b - a, st.dec)}</text>`;
        });
        st.marks.forEach(m => { const x = X(m); g += `<circle cx="${x}" cy="${y}" r="10" fill="#1B4F9C"/><text x="${x}" y="${y - 24}" text-anchor="middle" font-size="24" font-weight="700" fill="#1B4F9C" font-family="Andika">${fmt(m, st.dec)}</text>`; });
        return g;
      },
      read(st) {
        if (!st.jumps.length) return st.marks.length ? `Marked: <b>${st.marks.map(m => fmt(m, st.dec)).join(', ')}</b>` : '';
        const end = st.shown ? st.jumps[st.shown - 1][1] : st.jumps[0][0];
        return `Jumps shown: <b>${st.shown}</b> of ${st.jumps.length} · we are at <b>${fmt(end, st.dec)}</b>`;
      }
    },
    _placeholder: {
      size: [480, 380],
      init(spec) { return { cfg: spec.cfg || '', src: spec.cfg ? `From the problem: <b>${esc(spec.cfg)}</b>` : 'Opens on an example: this problem does not use it' }; },
      ctl: () => '',
      act() {},
      draw: (st, w, hh, k) => `<text x="${w / 2}" y="${hh / 2}" text-anchor="middle" dominant-baseline="middle" font-size="${Math.min(w, hh) * .42}">${M.tool(k).icon}</text>`,
      read: (st, k) => `<span class="sub">Mockup: the existing ${esc(M.tool(k).name)} tool goes here, opened set to ${esc(st.cfg || 'an example')}.</span>`
    }
  };

  /* windows */
  M.openTool = function (spec, o = {}) {
    if (typeof spec === 'string') spec = { k: spec };
    const k = spec.k, info = M.tool(k);
    if (info.status === 'planned') { M.toast(`${info.icon} ${info.name} is a planned tool: coming soon. Tap 💬 to say what it should do.`); return null; }
    const T = M.TOOLS[k] || M.TOOLS._placeholder;
    const ctx = { pkey: `${M.st.lesson}:${M.st.prob}`, k };
    // opened from the toolbox with no numbers: the problem's own settings if it lists the tool, else an example
    if (Object.keys(spec).length === 1) spec = bestFor(k) || (M.EXAMPLES[k] ? Object.assign({ example: true }, M.EXAMPLES[k], { k }) : spec);
    let w = M.wins.find(x => x.k === k);
    const st = T.init(spec, ctx);
    if (w) { w.st = st; w.ctx = ctx; w.fromProblem = !!(bestFor(k)); renderWin(w); if (!o.quiet) pulse(w.el); return w; }
    const mem = LS.get('win:' + k, {});
    w = { k, T, st, ctx, docked: mem.docked != null ? mem.docked : (M.opts.dockByDefault !== false), fromProblem: !!bestFor(k), float: mem.float || null };
    const el = h('div', 'tw');
    el.dataset.k = k;
    el.innerHTML = `<div class="tw-head"><span class="tw-ico">${info.icon}</span><b class="tw-name">${esc(info.name)}</b><span class="tw-sp"></span>
      <span class="tw-btns"><button class="twb" data-w="fb" title="Feedback on this tool" aria-label="Feedback">💬</button>
      <button class="twb" data-w="dock" title="Dock or float" aria-label="Dock or float"></button>
      <button class="twb x" data-w="x" title="Close" aria-label="Close">✕</button></span></div>
      <div class="tw-src"></div><div class="tw-ctl"></div><div class="tw-body"><svg></svg></div><div class="tw-read"></div><div class="tw-grip" title="Resize" aria-label="Resize">⇲</div>`;
    w.el = el;
    M.wins.push(w);
    bindWin(w);
    mount(w, true);
    renderWin(w);
    new ResizeObserver(() => drawWin(w)).observe(el.querySelector('.tw-body'));
    // a wide, short window (a dock under the problem) puts its controls in a side column: the picture keeps its height
    new ResizeObserver(() => { const r = el.getBoundingClientRect(); const land = r.height < 560 && r.width >= 700 && r.width / Math.max(1, r.height) > 1.75; if (land !== el.classList.contains('land')) el.classList.toggle('land', land); }).observe(el);
    M.emit('tools', M.wins);
    if (M.wins.length > (M.opts.maxTools || 2)) M.closeTool(M.wins[0].k);
    return w;
  };
  M.closeTool = function (k, quiet) {
    const w = M.wins.find(x => x.k === k); if (!w) return;
    M.wins.splice(M.wins.indexOf(w), 1);
    w.el.classList.add('closing');
    setTimeout(() => w.el.remove(), quiet ? 0 : 180);
    M.emit('tools', M.wins);
    M.opts.layoutTools && M.opts.layoutTools(M.wins);
    M.refit(true);
  };
  function mount(w, first) {
    const host = w.docked && M.opts.dockHost ? M.opts.dockHost(w) : null;
    w.el.classList.toggle('docked', !!host);
    w.el.classList.toggle('floating', !host);
    if (host) { host.appendChild(w.el); w.el.style.cssText = ''; }
    else {
      (M.floatLayer).appendChild(w.el);
      const def = M.opts.defaultFloat ? M.opts.defaultFloat(w) : null;
      const r = w.float || def || { x: innerWidth - 640, y: 90, w: w.T.size[0], h: w.T.size[1] };
      setFloat(w, r);
    }
    $('[data-w="dock"]', w.el).innerHTML = host ? '⇱' : '⇲';
    $('[data-w="dock"]', w.el).title = host ? 'Float this tool (it never covers the problem)' : 'Dock this tool';
    M.opts.layoutTools && M.opts.layoutTools(M.wins);
    if (first && DUR) { w.el.classList.add('opening'); requestAnimationFrame(() => requestAnimationFrame(() => w.el.classList.remove('opening'))); }
    M.refit(true);
  }
  function bounds() { return M.opts.floatBounds ? M.opts.floatBounds() : { x: 0, y: 0, w: innerWidth, h: innerHeight }; }
  function setFloat(w, r) {
    const B = bounds();
    r.w = Math.min(Math.max(r.w, 320), B.w); r.h = Math.min(Math.max(r.h, 240), B.h);
    r.x = Math.min(Math.max(r.x, B.x), B.x + B.w - r.w); r.y = Math.min(Math.max(r.y, B.y), B.y + B.h - r.h);
    Object.assign(w.el.style, { left: r.x + 'px', top: r.y + 'px', width: r.w + 'px', height: r.h + 'px' });
    w.float = r;
  }
  function saveWin(w) { LS.set('win:' + w.k, { docked: w.docked, float: w.float }); }
  M.setDocked = function (w, d) { w.docked = d; saveWin(w); mount(w); };
  function bindWin(w) {
    const el = w.el;
    el.addEventListener('click', e => {
      const b = e.target.closest('[data-w]');
      if (b) {
        if (b.dataset.w === 'x') return M.closeTool(w.k);
        if (b.dataset.w === 'dock') return M.setDocked(w, !w.docked);
        if (b.dataset.w === 'fb') return M.feedback(M.tool(w.k).name);
      }
      const a = e.target.closest('[data-act]');
      if (a && !a.disabled) { w.T.act(w.st, a.dataset.act, a.dataset.v, w.ctx); renderWin(w); }
    });
    // move: only by the title bar; resize: only from the corner grip
    const head = $('.tw-head', el), grip = $('.tw-grip', el);
    let drag = null;
    head.addEventListener('pointerdown', e => {
      if (e.target.closest('button')) return;
      const r = el.getBoundingClientRect();
      drag = { mode: 'move', sx: e.clientX, sy: e.clientY, r: { x: r.left, y: r.top, w: r.width, h: r.height }, wasDocked: w.docked, moved: false };
      head.setPointerCapture(e.pointerId);
    });
    grip.addEventListener('pointerdown', e => {
      const r = el.getBoundingClientRect();
      drag = { mode: 'size', sx: e.clientX, sy: e.clientY, r: { x: r.left, y: r.top, w: r.width, h: r.height } };
      grip.setPointerCapture(e.pointerId); e.stopPropagation();
    });
    const move = e => {
      if (!drag) return;
      const dx = e.clientX - drag.sx, dy = e.clientY - drag.sy;
      if (!drag.moved && Math.hypot(dx, dy) < 8) return;
      if (!drag.moved) {
        drag.moved = true; el.classList.add('dragging');
        if (drag.mode === 'move' && w.docked) { // pull out of the dock: keep the window under the finger
          w.docked = false; const r = drag.r; w.float = { x: r.x, y: r.y, w: Math.max(w.T.size[0] * .8, 420), h: Math.max(w.T.size[1] * .8, 320) }; mount(w);
          drag.r = { ...w.float };
        }
      }
      if (drag.mode === 'move') setFloat(w, { ...drag.r, x: drag.r.x + dx, y: drag.r.y + dy });
      else setFloat(w, { ...drag.r, w: drag.r.w + dx, h: drag.r.h + dy });
      const z = M.opts.dockZone && M.opts.dockZone();
      document.body.classList.toggle('dock-hot', !!(z && drag.mode === 'move' && e.clientX > z.x && e.clientX < z.x + z.w && e.clientY > z.y && e.clientY < z.y + z.h));
    };
    const up = () => {
      if (!drag) return;
      const hot = document.body.classList.contains('dock-hot');
      document.body.classList.remove('dock-hot'); el.classList.remove('dragging');
      if (drag.moved) { if (hot) w.docked = true; saveWin(w); if (hot) mount(w); else M.refit(true); }
      drag = null;
    };
    [head, grip].forEach(t => { t.addEventListener('pointermove', move); t.addEventListener('pointerup', up); t.addEventListener('pointercancel', up); });
  }
  function renderWin(w) {
    $('.tw-src', w.el).innerHTML = w.st.src ? '⟵ ' + w.st.src : '';
    $('.tw-src', w.el).style.display = w.st.src ? '' : 'none';
    $('.tw-ctl', w.el).innerHTML = w.T.ctl(w.st);
    $('.tw-ctl', w.el).style.display = $('.tw-ctl', w.el).innerHTML.trim() ? '' : 'none';
    $('.tw-read', w.el).innerHTML = w.T.read(w.st, w.k);
    drawWin(w);
  }
  function drawWin(w) {
    const b = $('.tw-body', w.el), svg = $('svg', b), W = b.clientWidth, H = b.clientHeight;
    if (!W || !H) return;
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`); svg.setAttribute('width', W); svg.setAttribute('height', H);
    svg.innerHTML = w.T.draw(w.st, W, H, w.k);
  }
  function pulse(el) { el.classList.remove('pulse'); void el.offsetWidth; el.classList.add('pulse'); }

  /* best tools + support card markup (each option places them its own way) */
  M.toolBtn = function (t, rank, cls = '') {
    const info = M.tool(t.k), planned = info.status === 'planned';
    const what = t.value != null ? `${t.value || t.target} ${t.unit || ''}` : t.h != null ? `${(t.h * 100 + t.t * 10 + t.o) || ''}` : t.from != null ? `${t.from}–${t.to}` : (t.cfg || '');
    return `<button class="tool-btn ${planned ? 'planned' : ''} ${cls}" data-tool='${esc(JSON.stringify(t))}' ${planned ? 'aria-disabled="true"' : ''}>
      ${rank ? `<span class="rk">★${rank}</span>` : ''}<span class="ti">${info.icon}</span><span class="tn">${esc(info.name)}<small>${planned ? 'coming soon' : esc(String(what).trim())}</small></span></button>`;
  };
  M.bestHTML = (p, cls) => p.best.map((t, i) => M.toolBtn(t, i + 1, cls)).join('');
  M.supportHTML = function (p) {
    const g = p.guide;
    return `<div class="support"><div class="sup-h">🧩 Visual / concrete support</div>
      <div class="sup-row"><div><b>Concrete</b><p>${esc((g.concrete || []).join(' ') || 'Hands-on materials for this problem.')}</p></div>${M.toolBtn(p.support[0], 0, 'sm')}</div>
      <div class="sup-row"><div><b>Visual</b><p>${esc((g.visual || []).join(' ') || 'A picture of the same idea.')}</p></div>${M.toolBtn(p.support[1], 0, 'sm')}</div></div>`;
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-tool]');
    if (b) { const t = JSON.parse(b.dataset.tool); M.openTool(t); }
  });

  /* ---------------------------------------------------------------- menu, modals, feedback, print, settings */
  M.contentsHTML = function () {
    return D.lessons.map((L, li) => `<div class="mc-lesson ${li === M.st.lesson ? 'on' : ''}"><div class="mc-lt">${esc(L.grade)} · ${esc(L.title)}</div>
      ${L.problems.map((p, i) => `<button class="mc-p ${li === M.st.lesson && i === M.st.prob ? 'on' : ''}" data-go="${li}:${i}"><span class="pp p-${p.part.replace(/\W/g, '').toLowerCase()}">${esc(p.part)}</span>${esc(p.label)}</button>`).join('')}</div>`).join('');
  };
  document.addEventListener('click', e => {
    const g = e.target.closest('[data-go]');
    if (g) { const [l, p] = g.dataset.go.split(':').map(Number); M.setLesson(l, p); M.closeModal(); M.emit('nav'); }
    const a = e.target.closest('[data-cmd]');
    if (a) { const c = a.dataset.cmd; M.closeModal(); ({ print: M.print, feedback: () => M.feedback(), settings: M.settingsDlg, guide: () => M.toast('The whole Guide D opens as a reading view (not in this mockup).') })[c]?.(); }
  });
  M.modal = function (title, html, foot = '') {
    M.closeModal();
    const m = h('div', 'modal-bg', `<div class="modal" role="dialog" aria-label="${esc(title)}"><div class="modal-h"><b>${esc(title)}</b><button class="twb x" data-close aria-label="Close">✕</button></div><div class="modal-b">${html}</div>${foot ? `<div class="modal-f">${foot}</div>` : ''}</div>`);
    m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-close]')) M.closeModal(); });
    document.body.appendChild(m);
    requestAnimationFrame(() => m.classList.add('on'));
    return m;
  };
  M.closeModal = () => $$('.modal-bg').forEach(m => m.remove());
  M.print = function () {
    const parts = [['warm', 'Warm-up and prerequisites', 1], ['sheet', 'Lesson (student sheet)', 1], ['extra', 'Extra Practice', 0], ['tw', 'Teacher wording: lesson', 0], ['twx', 'Teacher wording: Extra Practice', 0]];
    const m = M.modal('Print', `<div class="presets"><button class="pill" data-pre="lesson">Lesson only</button><button class="pill" data-pre="all">Everything</button></div>
      ${parts.map(([k, n, on]) => `<label class="chk"><input type="checkbox" data-p="${k}" ${on ? 'checked' : ''}><span>${n}</span></label>`).join('')}
      <div class="seg" style="margin-top:12px"><button class="on" data-fmt>Cards</button><button data-fmt>Table</button></div>`,
      `<button class="btn primary" data-open>Open in new tab</button>`);
    m.addEventListener('click', e => {
      const pre = e.target.closest('[data-pre]');
      if (pre) $$('[data-p]', m).forEach(c => { c.checked = pre.dataset.pre === 'all' ? true : c.dataset.p === 'sheet'; });
      const f = e.target.closest('[data-fmt]'); if (f) { $$('[data-fmt]', m).forEach(x => x.classList.toggle('on', x === f)); }
      if (e.target.closest('[data-open]')) { const n = $$('[data-p]:checked', m).length; M.closeModal(); M.toast(`Mockup: one combined PDF (${n} part${n === 1 ? '' : 's'}) would open in a new tab.`); }
    });
  };
  M.feedback = function (about) {
    const p = M.P(), L = M.L();
    const chips = [`${L.grade} · ${L.title}`, `${p.label}`, { slides: 'Slides', sheet: 'Student sheet', pdf: 'PDF' }[M.st.view]].concat(about ? [about] : []);
    const m = M.modal('💬 Feedback', `<div class="fb-about">${chips.map(c => `<span class="pill on">${esc(c)}</span>`).join('')}</div>
      <div class="fb-tags">${['Too small', 'Wrong numbers', 'Hard to tap', 'Too many steps', 'Covers the problem', 'Love it'].map(t => `<button class="pill" data-tag>${t}</button>`).join('')}</div>
      <textarea rows="3" placeholder="What happened? What should it do?"></textarea>`, `<button class="btn primary" data-send>Send</button>`);
    m.addEventListener('click', e => {
      const t = e.target.closest('[data-tag]'); if (t) t.classList.toggle('on');
      if (e.target.closest('[data-send]')) { const all = LS.get('feedback', []); all.push({ at: Date.now(), about: chips, tags: $$('[data-tag].on', m).map(x => x.textContent), text: $('textarea', m).value }); LS.set('feedback', all); M.closeModal(); M.toast('Thanks: feedback saved (mockup: kept in this browser).'); }
    });
  };
  M.settingsDlg = function () {
    const s = M.settings;
    const m = M.modal('Settings', `
      <label class="chk"><input type="checkbox" data-s="zoomToProblem" ${s.zoomToProblem ? 'checked' : ''}><span>Zoom to the problem on the sheet and the PDF<small>Off: always show the whole page.</small></span></label>
      <label class="chk"><input type="checkbox" data-s="stylusOnly" ${s.stylusOnly ? 'checked' : ''}><span>Only the pen writes<small>A finger taps and moves; the Promethean pen writes. Fewer stray marks.</small></span></label>
      <button class="btn" data-reset>Forget tool settings (tenths/hundredths, window places)</button>`);
    m.addEventListener('change', e => { const c = e.target.closest('[data-s]'); if (c) { s[c.dataset.s] = c.checked; LS.set('settings', s); M.refit(true); } });
    m.addEventListener('click', e => { if (e.target.closest('[data-reset]')) { try { Object.keys(localStorage).filter(k => /^mock:(dg|b10|win):/.test(k)).forEach(k => localStorage.removeItem(k)); } catch (er) { } M.toast('Tool memory cleared'); } });
  };
  let toastT;
  M.toast = function (msg) {
    let t = $('#toast'); if (!t) { t = h('div', '', ''); t.id = 'toast'; document.body.appendChild(t); }
    t.innerHTML = msg; t.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), 2600);
  };

  /* ---------------------------------------------------------------- hash (deep links for review + screenshots) */
  function syncHash() {
    const L = M.L();
    const s = `#l=${L.key}&p=${M.st.prob}&v=${M.st.view}`;
    if (location.hash !== s) window.history.replaceState(null, '', s);
  }
  function readHash() {
    const q = new URLSearchParams(location.hash.slice(1));
    const li = D.lessons.findIndex(L => L.key === q.get('l'));
    if (li >= 0) M.st.lesson = li;
    const p = +q.get('p'); if (p >= 0 && p < M.L().problems.length) M.st.prob = p;
    if (['slides', 'sheet', 'pdf'].includes(q.get('v'))) M.st.view = q.get('v');
  }

  /* ---------------------------------------------------------------- switcher between the mockups */
  function switcher() {
    if (/embed=1/.test(location.search)) { document.body.classList.add('embed'); return; }
    const cur = (location.pathname.match(/(a2|[abc])\.html$/) || [])[1];
    const s = h('nav', '', `<a href="index.html" title="Compare the options">Mockups</a>${[['a', 'A'], ['a2', 'A+'], ['b', 'B'], ['c', 'C']].map(([x, n]) => `<a href="${x}.html${location.hash}" class="${x === cur ? 'on' : ''}">${n}</a>`).join('')}`);
    s.id = 'mockSwitch';
    s.addEventListener('click', e => { const a = e.target.closest('a'); if (a && /(a2|[abc])\.html/.test(a.getAttribute('href'))) a.href = a.getAttribute('href').split('#')[0] + location.hash; });
    document.body.appendChild(s);
  }

  /* ---------------------------------------------------------------- start */
  M.start = function (opts) {
    M.opts = opts;
    M.vp = opts.viewport;
    M.floatLayer = h('div', ''); M.floatLayer.id = 'floatLayer'; document.body.appendChild(M.floatLayer);
    readHash();
    const go = () => {
      M.build();
      M.setInk('pointer');
      M.emit('problem', M.P()); M.emit('view', M.st.view); M.emit('lesson', M.L());
      syncHash();
      document.body.classList.add('ready');
    };
    // load the fonts first: the sheet's problem places are measured once, with the real fonts
    const fonts = document.fonts ? Promise.all(['400 16px Andika', '700 16px Andika', '400 16px Lexend', '700 16px Lexend'].map(f => document.fonts.load(f))).then(() => document.fonts.ready) : Promise.resolve();
    fonts.catch(() => null).then(go);
    if (document.fonts) document.fonts.addEventListener('loadingdone', () => { if (M.surf.sheet) { measure(M.surf.sheet); measure(M.surf.pdf); M.refit(false); } });
    let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { M.wins.forEach(w => { if (!w.docked && w.float) setFloat(w, w.float); }); M.opts.layoutTools && M.opts.layoutTools(M.wins); M.refit(false); M.emit('resize'); }, 80); });
    addEventListener('keydown', e => {
      if (e.target.closest('input,textarea')) return;
      if (e.key === 'ArrowRight' || e.key === 'PageDown') M.next();
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') M.prev();
      else if (e.key === '1') M.setView('slides'); else if (e.key === '2') M.setView('sheet'); else if (e.key === '3') M.setView('pdf');
      else if (e.key === 'p') M.setInk(M.st.ink === 'pen' ? 'pointer' : 'pen');
      else if (e.key === 'Escape') { M.closeModal(); M.setInk('pointer'); M.emit('escape'); }
    });
    if (opts.freeCam) bindCam();
    switcher();
  };
})();
