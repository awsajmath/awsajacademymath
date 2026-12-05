/* Full-screen link (Tim, 5 Dec): on every page of the site, open the exact current page in a NEW tab, full screen.
   - The URL carries the state, so the new tab restores it: the lesson (the page itself), the slide (#slide=N), the view
     (Slides or the PDF / student sheet: #...&sheet&page=P), the layout (?layout=aplus|classic) and the simple toolbar
     (?bar=simple when on). Pages add their own state with AwsajFullLink.addState(fn): fn() -> {query: {k: v}, hash: 'k=v'}.
   - ?fs=1 marks the new tab: it shows "Tap to go full screen" (browsers only go full screen on a tap).
   - The lesson player's toolbar has its own Full screen button (simplebar.js), which calls AwsajFullLink.open(); every
     other page gets a small icon-only link in the bottom-right corner (44 px target, tooltip).
   Loaded by lessons/player/player.js (lessons and the paper player) and by index.html (the home app). */
(function () {
  'use strict';
  if (window.AwsajFullLink) return;
  const extra = [];
  const P = () => window.AwsajPlayer;

  // the player's own state: slide, view, sheet page, layout, toolbar
  function playerState() {
    const p = P(); if (!p || !p.nav) return null;
    const q = {}, h = [];
    try {
      const mode = p.nav.mode(), cur = p.nav.cur();
      h.push('slide=' + (cur + 1));
      if (mode === 'sheet') {
        h.push('sheet');
        const pages = p.sheetPages ? p.sheetPages() : [], box = document.getElementById('sheet');
        if (pages.length && box) {               // the page in view: the one nearest the top third of the sheet
          const mid = box.getBoundingClientRect().top + box.clientHeight / 3;
          let best = 0, bd = 1e9;
          pages.forEach((pg, i) => { const r = pg.el.getBoundingClientRect(); const d = r.top <= mid && r.bottom >= mid ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid)); if (d < bd) { bd = d; best = i; } });
          h.push('page=' + (best + 1));
        }
      } else h.push('slides');
      const root = document.documentElement;
      q.layout = root.classList.contains('aplus') ? 'aplus' : 'classic';
      if (root.classList.contains('sb')) q.bar = 'simple';
    } catch (e) { return null; }
    return { query: q, hash: h.join('&') };
  }

  function url() {
    const u = new URL(location.href);
    const parts = [playerState()].concat(extra.map(f => { try { return f(); } catch (e) { return null; } })).filter(Boolean);
    let hash = parts.length ? '' : u.hash.replace(/^#/, '');
    parts.forEach(s => {
      Object.entries(s.query || {}).forEach(([k, v]) => { if (v == null) u.searchParams.delete(k); else u.searchParams.set(k, v); });
      if (s.hash) hash = hash ? hash + '&' + s.hash : s.hash;
    });
    u.searchParams.set('fs', '1');
    u.hash = hash;
    return u.href;
  }
  function open() { window.open(url(), '_blank'); }
  const A = window.AwsajFullLink = { url, open, addState: f => { if (typeof f === 'function') extra.push(f); } };

  // ---- the icon: on pages without the player's toolbar Full screen button
  const ICON = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 3H5a2 2 0 0 0-2 2v3"/><path d="M21 8V5a2 2 0 0 0-2-2h-3"/><path d="M3 16v3a2 2 0 0 0 2 2h3"/><path d="M16 21h3a2 2 0 0 0 2-2v-3"/></svg>';
  const hasBarButton = () => !!document.getElementById('sbar') || !!(window.AwsajBar && window.AwsajBar.on);
  function addIcon() {
    const old = document.getElementById('awFullLink');
    if (hasBarButton()) { if (old) old.remove(); return; }       // the player's toolbar has Full screen itself
    if (old) return placeIcon(old);
    const b = document.createElement('button'); b.type = 'button'; b.id = 'awFullLink';
    b.title = 'Open this page full screen in a new tab'; b.setAttribute('aria-label', b.title);
    b.innerHTML = ICON;
    b.style.cssText = 'position:fixed;right:10px;bottom:10px;z-index:2147483000;width:44px;height:44px;display:flex;align-items:center;justify-content:center;' +
      'border-radius:12px;border:1.5px solid rgba(0,0,0,.25);background:rgba(255,255,255,.88);color:#1b1b1f;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.18);opacity:.75';
    b.onmouseenter = () => { b.style.opacity = '1'; }; b.onmouseleave = () => { b.style.opacity = '.75'; };
    b.onclick = e => { e.stopPropagation(); open(); };
    document.body.appendChild(b); placeIcon(b);
  }
  // above a bottom toolbar when one shows (the player's old bars), else in the corner
  function placeIcon(b) {
    const bar = [...document.querySelectorAll('#bar, #apbar')].find(x => x.getClientRects().length && getComputedStyle(x).visibility !== 'hidden');
    b.style.bottom = (bar ? bar.getBoundingClientRect().height + 10 : 10) + 'px';
  }
  addEventListener('resize', () => { const b = document.getElementById('awFullLink'); if (b) placeIcon(b); });
  // ---- a tab opened by the link: one tap goes full screen (simplebar.js has its own prompt in the player)
  function prompt() {
    if (!/[?&]fs=1\b/.test(location.search) || document.fullscreenElement || document.getElementById('sbFsGo') || document.getElementById('awFsGo')) return;
    if (window.AwsajBar && window.AwsajBar.on) return;     // the simple toolbar shows its own
    const o = document.createElement('button'); o.type = 'button'; o.id = 'awFsGo';
    o.innerHTML = ICON.replace('width="22" height="22"', 'width="72" height="72"') + '<b style="font-size:40px">Tap to go full screen</b><small style="font-size:18px;opacity:.85">Esc leaves full screen. Close this tab to go back.</small>';
    o.style.cssText = 'position:fixed;inset:0;z-index:2147483001;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;border:0;background:rgba(10,20,40,.78);color:#fff;font:600 20px Lexend,"Segoe UI",sans-serif;cursor:pointer';
    o.onclick = () => { o.remove(); const el = document.documentElement; try { (el.requestFullscreen || el.webkitRequestFullscreen).call(el); } catch (e) { } };
    document.body.appendChild(o);
  }
  // ---- the player: back to the same PDF page (the hash's page=P once the sheet's pages are there)
  function restorePage() {
    const m = location.hash.match(/(?:^#|&)page=(\d+)/); if (!m || !/(^#|&)sheet(&|$)/.test(location.hash)) return;
    const n = +m[1] - 1; let t = 0;
    (function wait() {
      const p = P(), pages = p && p.sheetPages ? p.sheetPages() : [];
      if (pages.length > n && pages[n] && pages[n].el) {
        // the first problem on that page, through the player (A+ moves its camera there; classic scrolls)
        const m = (p.sheetMap || []).find(x => x && x.p === n);
        if (m && p.nav && p.nav.sheet) p.nav.sheet(m); else pages[n].el.scrollIntoView({ block: 'start' });
        return;
      }
      if (++t < 150) setTimeout(wait, 100);
    })();
  }
  function start() { addIcon(); prompt(); restorePage(); setTimeout(addIcon, 1500); }    // the toolbar may arrive late: check again
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
