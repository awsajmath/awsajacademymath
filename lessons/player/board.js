/* The Board (M21, Tim 11 Dec, option A): a blank whiteboard on the pen rail, under the Magic pen.
   It covers the stage between the pen rail and the Guide (both stay in view), with a strip on top:
   Plain / Grid / Lined / Dots paper, pages (‹ 1 of 2 ›, + Page) and "✕ Back to slide N".
   The same pens draw on it, and the rail's Undo, Redo, Eraser and Clear act on the board's page while it is open
   (player.js inkApi.bind / inkApi.override, the way the Steps view does). The pages are kept while the lesson is open
   (sessionStorage). Loaded by nav.js. Classic layout: a "Board" item in the bottom bar's More menu. */
(function () {
  'use strict';
  if (window.AwsajBoard) return;
  const P = window.AwsajPlayer || {};
  const LW = 1600;                                         // the board's own width (a slide is 1600 wide too)
  const KEY = 'awsajBoard:' + location.pathname;
  const PAPERS = [['plain', 'Plain'], ['grid', 'Grid'], ['lined', 'Lined'], ['dots', 'Dots']];
  const S = (() => { try { return JSON.parse(sessionStorage.getItem(KEY) || 'null'); } catch (e) { return null; } })() || { cur: 0, pages: [] };
  const save = () => { try { sessionStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } };
  const pg = () => S.pages[S.cur];
  let box = null, cv = null, open = false, prevOv = null;

  const icon = n => window.AwsajIcons && window.AwsajIcons.has && window.AwsajIcons.has(n) ? window.AwsajIcons.svg(n, { cls: 'bd-ic' }) : '';

  // the space between the pen rail and the Guide, under the header (and an MW4K sheet's own bar, lessons/sheet) and over the bottom bar
  function bounds() {
    let l = 0, r = innerWidth, t = 0, b = innerHeight;
    const vis = el => { if (!el) return null; const q = el.getBoundingClientRect(), cs = getComputedStyle(el); return q.width && q.height && cs.display !== "none" ? q : null; };
    ['#apPen', '#apdeck'].forEach(s => {
      const q = vis(document.querySelector(s)); if (!q || q.height < innerHeight / 3) return;
      if (q.left + q.width / 2 < innerWidth / 2) l = Math.max(l, q.right); else r = Math.min(r, q.left);
    });
    ['#aphdr', '#navbar', '#mwBar'].forEach(s => { const q = vis(document.querySelector(s)); if (q && q.top < innerHeight / 3) t = Math.max(t, q.bottom); });
    // a bar at the foot counts only where it lies under the board (the A+ bottom bar sits under the Guide only)
    ['#apbar', '#seqbar', '#sbar'].forEach(s => { const q = vis(document.querySelector(s)); if (q && q.height > 4 && q.top > innerHeight / 2 && q.right > l + 20 && q.left < r - 20) b = Math.min(b, q.top); });
    return { l, t, w: Math.max(200, r - l), h: Math.max(160, b - t) };
  }

  function build() {
    box = document.createElement('div');
    box.id = 'bdBox'; box.className = 'bd'; box.hidden = true;
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Board');
    box.innerHTML = `<div class="bd-top">
        <b class="bd-name">${icon('square-pen')}Board</b>
        <div class="bd-seg" role="group" aria-label="Paper">${PAPERS.map(([k, n]) => `<button type="button" data-paper="${k}"><i class="bd-sw ${k}"></i>${n}</button>`).join('')}</div>
        <div class="bd-pages"><button type="button" data-bd="prev" aria-label="Last page" title="Last page">${icon('chevron-left') || '‹'}</button>
          <span class="bd-pn" aria-live="polite"></span>
          <button type="button" data-bd="next" aria-label="Next page" title="Next page">${icon('chevron-right') || '›'}</button>
          <button type="button" class="bd-add" data-bd="add" title="A new blank page">${icon('plus')}Page</button></div>
        <span class="bd-gap"></span>
        <button type="button" class="bd-back" data-bd="close" title="Close the board (Esc)">${icon('x') || '✕'}<span></span></button>
      </div>
      <div class="bd-area"><canvas class="bd-cv" aria-label="Board page"></canvas></div>`;
    document.body.appendChild(box);
    cv = box.querySelector('canvas');
    cv._lw = LW; cv._lh = 1000;
    const api = P.inkApi;
    if (api && api.bind) api.bind(cv, () => (pg() ? pg().ink : []), l => { if (pg()) pg().ink = l; }, redraw, 1, save);
    box.addEventListener('click', e => {
      const p = e.target.closest('[data-paper]'), a = e.target.closest('[data-bd]');
      if (p && pg()) { pg().paper = p.dataset.paper; S.paper = p.dataset.paper; save(); fit(); }
      if (!a) return;
      const k = a.dataset.bd;
      if (k === 'close') close();
      else if (k === 'prev' && S.cur > 0) { S.cur--; save(); fit(); }
      else if (k === 'next' && S.cur < S.pages.length - 1) { S.cur++; save(); fit(); }
      else if (k === 'add') { addPage(); fit(); }
    });
    box.addEventListener('pointerdown', e => e.stopPropagation());
    // a button that joins the strip later (Feedback) can make it higher: the paper fits under it again
    if (window.ResizeObserver) new ResizeObserver(() => { if (open) fit(); }).observe(box.querySelector('.bd-top'));
  }

  function addPage() {
    const b = bounds(), ah = b.h - 52;
    S.pages.push({ paper: S.paper || 'plain', lh: Math.round(LW * Math.max(0.4, Math.min(1.2, ah / b.w))), ink: [] });
    S.cur = S.pages.length - 1; save();
  }

  // the paper is the canvas's own background, in step with the board's size (a square is 50 of its 1600 units)
  function paper(cw) {
    const u = cw / LW, k = (pg() && pg().paper) || 'plain', st = cv.style;
    st.backgroundColor = '#fff'; st.backgroundImage = ''; st.backgroundSize = ''; st.backgroundPosition = '';
    if (k === 'grid') { const s = 50 * u; st.backgroundImage = 'linear-gradient(#c9d6e8 1px, transparent 1px), linear-gradient(90deg, #c9d6e8 1px, transparent 1px)'; st.backgroundSize = `${s}px ${s}px`; }
    else if (k === 'lined') { const s = 64 * u; st.backgroundImage = 'linear-gradient(90deg, transparent ' + (110 * u) + 'px, #f2b8b8 ' + (110 * u) + 'px, #f2b8b8 ' + (110 * u + 1.5) + 'px, transparent ' + (110 * u + 1.5) + 'px), linear-gradient(transparent ' + (s - 1.5) + 'px, #a9c4e6 ' + (s - 1.5) + 'px)'; st.backgroundSize = `100% 100%, 100% ${s}px`; st.backgroundPosition = `0 0, 0 ${s * 0.4}px`; }
    else if (k === 'dots') { const s = 50 * u; st.backgroundImage = `radial-gradient(circle, #8aa0bd ${Math.max(1.2, 2.2 * u * 2)}px, transparent ${Math.max(1.6, 2.6 * u * 2)}px)`; st.backgroundSize = `${s}px ${s}px`; st.backgroundPosition = `${s / 2}px ${s / 2}px`; }
  }

  function fit() {
    if (!box || box.hidden) return;
    const b = bounds();
    Object.assign(box.style, { left: b.l + 'px', top: b.t + 'px', width: b.w + 'px', height: b.h + 'px' });
    box.classList.toggle('tight', b.w < 1080);   // the strip stays on one line beside the Guide
    if (!S.pages.length) addPage();
    const p = pg(), area = box.querySelector('.bd-area'), aw = area.clientWidth - 16, ah = area.clientHeight - 16;
    cv._lh = p.lh;
    let cw = Math.min(aw, ah * LW / p.lh); const ch = cw * p.lh / LW;
    cv.style.width = Math.round(cw) + 'px'; cv.style.height = Math.round(ch) + 'px';
    paper(Math.round(cw));
    try { P.inkApi.size(cv); } catch (e) { }
    redraw();
    box.querySelectorAll('[data-paper]').forEach(x => { const on = x.dataset.paper === p.paper; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    box.querySelector('.bd-pn').textContent = `${S.cur + 1} of ${S.pages.length}`;
    box.querySelector('[data-bd=prev]').disabled = S.cur === 0;
    box.querySelector('[data-bd=next]').disabled = S.cur >= S.pages.length - 1;
    const sheet = P.nav && P.nav.mode && P.nav.mode() === 'sheet';
    box.querySelector('.bd-back span').textContent = sheet ? 'Back to the page' : 'Back to slide ' + ((P.nav && P.nav.cur ? P.nav.cur() : 0) + 1);
  }
  function redraw() { if (cv && pg()) { try { P.inkApi.paint(cv, pg().ink); } catch (e) { } } }

  function rail() { const A = window.AwsajAplus; if (A && A.railRender) { try { A.railRender(); } catch (e) { } } }

  function show() {
    if (open) return;
    if (!box) build();
    open = true; box.hidden = false;
    document.documentElement.classList.add('bd-open');
    const api = P.inkApi;
    prevOv = api && api.current ? api.current() : null;
    if (api && api.override) api.override({ scope: 'board', cv, get: () => (pg() ? pg().ink : []), set: l => { if (pg()) pg().ink = l; }, redraw, save });
    // a pen in the hand: the pointer becomes the pen (the Magic pen stays on: it fills shapes drawn on the board)
    const MG = window.AwsajMagic, mgOn = (() => { try { return !!(MG && MG.mode && MG.mode() === 'color'); } catch (e) { return false; } })();
    try { if (!mgOn && MG && MG.mode && MG.mode()) MG.off(); } catch (e) { }
    if (!mgOn && P.tool && !['pen', 'hl', 'eraser'].includes(P.tool())) P.setTool('pen');
    fit(); rail();
  }
  function close() {
    if (!open) return;
    open = false; box.hidden = true;
    document.documentElement.classList.remove('bd-open');
    const api = P.inkApi; if (api && api.override) api.override(prevOv); prevOv = null;
    rail();
  }

  // while the board is open the arrow keys, Space and Page keys stay on it (no slide moves); Esc closes it
  window.addEventListener('keydown', e => {
    if (!open || ['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) return;
    if (e.key === 'Escape') { e.stopPropagation(); e.preventDefault(); close(); return; }
    if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', ' ', 'PageUp', 'PageDown'].includes(e.key)) { e.stopPropagation(); e.preventDefault(); }
  }, true);
  addEventListener('resize', () => { if (open) fit(); });
  // the Guide opened, closed or resized: the board follows its edge
  if (window.ResizeObserver) { const ro = new ResizeObserver(() => { if (open) fit(); }); const watch = () => ['#apdeck', '#apPen'].forEach(s => { const el = document.querySelector(s); if (el) ro.observe(el); }); watch(); setTimeout(watch, 1500); }

  const css = document.createElement('style');
  css.textContent = `
#bdBox{position:fixed;z-index:46;display:flex;flex-direction:column;background:var(--c-stage,#eef1f5);border:0;box-sizing:border-box;font:600 14px/1.2 system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--c-ink,#1d2533)}
#bdBox[hidden]{display:none}
#bdBox .bd-top{display:flex;align-items:center;gap:10px;padding:6px 10px;min-height:52px;box-sizing:border-box;background:var(--c-panel,#fff);border-bottom:1px solid var(--c-line,#d9dee6);flex:none;flex-wrap:wrap}
#bdBox .bd-ic{width:18px;height:18px;flex:none}
#bdBox .bd-name{display:flex;align-items:center;gap:6px;font-size:16px;color:var(--c-acc,#1a56c4)}
#bdBox button{font:inherit;color:inherit;background:var(--c-panel,#fff);border:1px solid var(--c-line,#cfd6e0);border-radius:8px;min-height:38px;padding:0 10px;display:inline-flex;align-items:center;gap:6px;cursor:pointer}
#bdBox button:disabled{opacity:.35;cursor:default}
#bdBox button:not(:disabled):hover{border-color:var(--c-acc,#1a56c4)}
#bdBox .bd-seg{display:flex;border:1px solid var(--c-line,#cfd6e0);border-radius:9px;overflow:hidden}
#bdBox .bd-seg button{border:0;border-radius:0;border-right:1px solid var(--c-line,#cfd6e0)}
#bdBox .bd-seg button:last-child{border-right:0}
#bdBox .bd-seg button.on{background:var(--c-acc,#1a56c4);color:#fff}
#bdBox .bd-sw{width:16px;height:16px;border-radius:3px;background:#fff;border:1px solid #b9c4d3;flex:none}
#bdBox .bd-sw.grid{background:linear-gradient(#9fb2cc 1px,transparent 1px) 0 0/5px 5px,linear-gradient(90deg,#9fb2cc 1px,transparent 1px) 0 0/5px 5px,#fff}
#bdBox .bd-sw.lined{background:linear-gradient(transparent 4px,#8fb0db 4px) 0 0/100% 5px,#fff}
#bdBox .bd-sw.dots{background:radial-gradient(circle,#6f86a6 1px,transparent 1.4px) 0 0/5px 5px,#fff}
#bdBox .bd-pages{display:flex;align-items:center;gap:6px}
#bdBox .bd-pages [data-bd=prev],#bdBox .bd-pages [data-bd=next]{width:38px;padding:0;justify-content:center}
#bdBox .bd-pn{min-width:56px;text-align:center;font-variant-numeric:tabular-nums}
#bdBox .bd-gap{flex:1}
#bdBox.tight .bd-top{gap:6px;padding:6px 8px}#bdBox.tight button{padding:0 8px;white-space:nowrap}#bdBox.tight .bd-pn{min-width:44px}#bdBox.tight .bd-pages{gap:4px}
#bdBox .bd-back{background:var(--c-acc,#1a56c4);color:#fff;border-color:var(--c-acc,#1a56c4)}
#bdBox .bd-back:not(:disabled):hover{filter:brightness(1.08)}
#bdBox .bd-area{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px;box-sizing:border-box}
#bdBox .bd-cv{display:block;background:#fff;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.18);touch-action:none}
html.aplus #apPen [data-pa=board].on{color:var(--c-acc,#1a56c4)}
/* the Class echo banner (stems.js) hides while the board is open and comes back when it closes (Tim, 12 Dec) */
html.bd-open #stemBanner{display:none!important}
@media print{#bdBox{display:none!important}}`;
  document.head.appendChild(css);

  window.AwsajBoard = { open: show, close, toggle: () => (open ? close() : show()), isOpen: () => open, state: () => S };
  rail();
  // the classic layout: a "Board" item in the bottom bar's More menu
  if (window.AwsajBar && !document.documentElement.classList.contains('aplus'))
    window.AwsajBar.add({ id: 'board', g: 'Writing', label: 'Board', ic: 'square-pen', title: 'A blank whiteboard to draw on (paper, pages), same pens', run: () => window.AwsajBoard.toggle(), active: () => open, avail: () => true });
})();
