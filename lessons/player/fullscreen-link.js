/* Full-screen link (Tim, 5 Dec): on every page of the site, open the exact current page in a NEW tab, full screen.
   - The URL carries the state, so the new tab restores it: the lesson (the page itself), the slide (#slide=N), the view
     (Slides or the PDF / student sheet: #...&sheet&page=P), the layout (?layout=aplus|classic) and the simple toolbar
     (?bar=simple when on). Pages add their own state with AwsajFullLink.addState(fn): fn() -> {query: {k: v}, hash: 'k=v'}.
   - ?fs=1 marks the new tab: it shows "Tap to go full screen" (browsers only go full screen on a tap).
   - The lesson player's toolbar has its own Full screen button (simplebar.js), which calls AwsajFullLink.open(); a page
     with its own toolbar button marks it data-fulllink (pd-mode.html); every other page gets a small icon-only link in
     the bottom-LEFT corner (Tim, 6 Dec; 44 px target, tooltip "Open full screen in a new tab"), above the home page's PD
     buttons when they show. In the lesson player the button sits at the foot of the left pen rail (aplus.js).
   - The player also carries the open tool and its set-up values (#...&tool=K&tcfg=JSON) and opens it again.
   - Pages that keep their view in localStorage list those keys with AwsajFullLink.keepKeys([...] or a RegExp): the link
     carries them (?st=, base64url JSON) and this file writes them back BEFORE the page reads them (load this file first).
     Only view keys in SAFE are ever written (never sign-ins or progress); awsaj_class only when this device has none.
   - Non-player pages also carry the scroll position (?fsy=).
   Loaded by lessons/player/player.js (lessons and the paper player), index.html (the home app), pd-mode.html, the PD
   guides, the Intervention pathway pages, each lesson's group.html, lessons/feedback.html and the other site pages. */
(function () {
  'use strict';
  if (window.AwsajFullLink) return;
  // the Google Site frame fix (framefix.js, Tim 17 Dec): every page that has this link gets it too (index.html loads it itself)
  if (!window.AwsajFrameFix && document.currentScript && document.currentScript.src) {
    const ff = document.createElement('script'); ff.src = document.currentScript.src.replace(/fullscreen-link\.js(\?.*)?$/, 'framefix.js'); (document.head || document.documentElement).appendChild(ff);
  }
  const extra = [], keep = [];
  const P = () => window.AwsajPlayer;
  // ---- localStorage view keys: which may be written back from a link (never sign-ins, tokens, progress or notes)
  const SAFE = /^(awsaj_(route|grade_sub_[\w-]+|lessons_(domain|flag|hide_done|q|section)_[\w-]+|domain_open_[\w-]+|pacing_domains_[\w-]+|unit_[\w-]+|ccss_view|pathway|strand|stations|landing|textzoom|eelens|teaching|class)|awsajAssess:pace|awsajPathway:(view|(?:open|step):[\w-]*)|awsajGroup:len)$/;
  const FILL_ONLY = /^awsaj_class$/;          // the class setup: only filled in on a device that has none, never replaced
  const b64e = t => btoa(unescape(encodeURIComponent(t))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  const b64d = t => decodeURIComponent(escape(atob(String(t).replace(/-/g, '+').replace(/_/g, '/'))));
  // the tool's set-up values in the hash as hex: never a word the player reads in its hash (sheet, pdf, print, extra)
  const hexE = t => [...new TextEncoder().encode(t)].map(b => b.toString(16).padStart(2, '0')).join('');
  const hexD = t => new TextDecoder().decode(new Uint8Array((String(t).match(/[0-9a-f]{2}/g) || []).map(x => parseInt(x, 16))));
  const lsGet = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  function keptState() {
    const o = {}; let n = 0;
    try {
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (SAFE.test(k) && keep.some(m => (m instanceof RegExp ? m.test(k) : m === k))) { o[k] = localStorage.getItem(k); n++; }
      }
    } catch (e) { }
    return n ? b64e(JSON.stringify(o)) : null;
  }
  (function restoreKeys() {        // runs at once, before the page's own scripts read localStorage
    const u = new URL(location.href), st = u.searchParams.get('st'); if (!st) return;
    window.AwsajStRestored = true;   // home.js's 'open on Today' check runs after ?st= is gone from the URL: it reads this
    try {
      const o = JSON.parse(b64d(st));
      Object.keys(o || {}).forEach(k => { const v = o[k]; if (!SAFE.test(k) || typeof v !== 'string' || v.length > 20000) return; if (FILL_ONLY.test(k) && lsGet(k) != null) return; try { localStorage.setItem(k, v); } catch (e) { } });
    } catch (e) { }
    u.searchParams.delete('st');
    try { history.replaceState(history.state, '', u.href); } catch (e) { }
  })();
  const restoreY = (function () { const u = new URL(location.href), y = parseInt(u.searchParams.get('fsy'), 10); if (!(y > 0)) return 0;
    u.searchParams.delete('fsy'); try { history.replaceState(history.state, '', u.href); } catch (e) { } return y; })();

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
      // the open tool (the top one) and the set-up values it was opened with
      const tl = [...document.querySelectorAll('.panel[data-tool]')].filter(x => x.getClientRects().length && x._tool)
        .sort((a, b) => (+b.style.zIndex || 0) - (+a.style.zIndex || 0))[0];
      if (tl) { h.push('tool=' + encodeURIComponent(tl._tool.k)); const c = tl._tool.cfg; if (c && typeof c === 'object' && Object.keys(c).length) { const j = JSON.stringify(c); if (j.length < 1500) h.push('tcfg=' + hexE(j)); } }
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
    const st = keptState(); if (st) u.searchParams.set('st', st); else u.searchParams.delete('st');
    const y = Math.round(window.scrollY || 0); if (!P() && y > 0) u.searchParams.set('fsy', y); else u.searchParams.delete('fsy');
    u.searchParams.set('fs', '1');
    u.hash = hash;
    return u.href;
  }
  // inside PD mode (pd-mode.html: this page in its site frame), full screen is PD mode's own page, so its bar (the
  // Slides / Site switch) stays: no new tab. Outside PD mode nothing changes.
  function pdHost() { try { const t = window.top; return t !== window && t.AwsajPD && typeof t.AwsajPD.fullscreen === 'function' ? t.AwsajPD : null; } catch (e) { return null; } }
  function open() { const pd = pdHost(); if (pd) return pd.fullscreen(); window.open(url(), '_blank'); }
  const A = window.AwsajFullLink = { url, open, pdHost, addState: f => { if (typeof f === 'function') extra.push(f); },
    keepKeys: l => { (Array.isArray(l) ? l : [l]).forEach(m => { if (m) keep.push(m); }); } };

  // ---- the icon: on pages without the player's toolbar Full screen button
  const ICON = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 3H5a2 2 0 0 0-2 2v3"/><path d="M21 8V5a2 2 0 0 0-2-2h-3"/><path d="M3 16v3a2 2 0 0 0 2 2h3"/><path d="M16 21h3a2 2 0 0 0 2-2v-3"/></svg>';
  const TIP = 'Open full screen in a new tab';
  const hasBarButton = () => !!document.getElementById('sbar') || !!document.querySelector('#apPen .ap-rfs, #apHdrFs') || !!(window.AwsajBar && window.AwsajBar.on) || !!document.querySelector('[data-fulllink]');
  let framed = false; try { framed = window.top !== window; } catch (e) { framed = true; }
  function addIcon() {
    document.querySelectorAll('[data-fulllink]').forEach(x => {          // a page's own toolbar button is the link
      if (x._awfl) return; x._awfl = 1; if (!x.title) x.title = TIP; if (!x.getAttribute('aria-label')) x.setAttribute('aria-label', TIP);
      x.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); open(); });
    });
    const old = document.getElementById('awFullLink');
    if (hasBarButton() || framed) { if (old) old.remove(); return; }       // a toolbar has the link itself; a page in a frame: its host has it
    if (old) return placeIcon(old);
    if (!document.getElementById('awFlCss')) {      // never on paper; keyboard focus shows
      const c = document.createElement('style'); c.id = 'awFlCss';
      c.textContent = '@media print{#awFullLink,#awFsGo{display:none!important}}#awFullLink:focus-visible{outline:3px solid #1f5fbf;outline-offset:2px;opacity:1!important}';
      document.head.appendChild(c);
    }
    if (!P() && !document.getElementById('awFlPad')) {      // other pages: room at the bottom, so the end of the page scrolls clear of the icon
      const pb = parseFloat(getComputedStyle(document.body).paddingBottom) || 0, c = document.createElement('style'); c.id = 'awFlPad';
      c.textContent = '@media screen{body{padding-bottom:' + Math.max(pb, 76) + 'px!important}}'; document.head.appendChild(c);
    }
    const b = document.createElement('button'); b.type = 'button'; b.id = 'awFullLink';
    b.title = TIP; b.setAttribute('aria-label', TIP);
    b.innerHTML = ICON;
    b.style.cssText = 'position:fixed;left:10px;bottom:10px;z-index:2147483000;width:44px;height:44px;display:flex;align-items:center;justify-content:center;' +
      'border-radius:12px;border:1.5px solid rgba(0,0,0,.25);background:rgba(255,255,255,.88);color:#1b1b1f;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.18);opacity:.75';
    const rest = P() ? '.75' : '.92'; b.style.opacity = rest;
    b.onmouseenter = () => { b.style.opacity = '1'; }; b.onmouseleave = () => { b.style.opacity = rest; };
    b.onclick = e => { e.stopPropagation(); open(); };
    document.body.appendChild(b); placeIcon(b);
  }
  // bottom-left (Tim, 6 Dec): above a bottom toolbar when one shows (the player's old bars) or the home page's PD buttons
  // (PD slides, PD guides), else in the corner
  function placeIcon(b) {
    const bar = [...document.querySelectorAll('#bar, #apbar')].find(x => x.getClientRects().length && getComputedStyle(x).visibility !== 'hidden');
    const fb = ['pdModeBtn', 'pdGuidesBtn'].map(id => document.getElementById(id)).find(x => x && x.getClientRects().length);
    const fr = fb ? fb.getBoundingClientRect() : null;
    // a page zoomed out (the home page: html zoom 90%) still gets a 44 px target on screen
    const z = (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) * (parseFloat(getComputedStyle(document.body).zoom) || 1);
    const s = Math.ceil(44 / Math.min(1, z)) + 'px'; b.style.width = s; b.style.height = s;
    b.style.left = Math.round(10 / z) + 'px'; b.style.right = 'auto';
    b.style.bottom = Math.round((bar ? bar.getBoundingClientRect().height + 10 : fr && fr.left < 70 ? innerHeight - fr.top + 8 : 10) / z) + 'px';
  }
  const replace = () => { const b = document.getElementById('awFullLink'); if (b) placeIcon(b); };
  // a tool window over the corner (tool audit fault 5, 11 Dec): the icon sat on the tool's Load button ("oad"), so it steps
  // aside while a window covers its spot (the lesson's own Full screen button is still on the bar)
  function clearOfTools() {
    const b = document.getElementById('awFullLink'); if (!b) return;
    const L = parseFloat(b.style.left) || 10, B0 = parseFloat(b.style.bottom) || 10, w = 44, x0 = L, y1 = innerHeight - B0, y0 = y1 - w, x1 = x0 + w;
    const hit = [...document.querySelectorAll('body > .panel')].some(p => { if (!p.getClientRects().length) return false; const r = p.getBoundingClientRect();
      return r.left < x1 + 6 && r.right > x0 - 6 && r.top < y1 + 6 && r.bottom > y0 - 6; });
    b.style.visibility = hit ? 'hidden' : '';
  }
  setInterval(() => { if (P()) clearOfTools(); }, 600);
  addEventListener('resize', replace);
  document.addEventListener('click', () => setTimeout(replace, 60), true);      // a text size button may zoom the page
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
  // ---- the player: the same tool open again, with its set-up values
  function restoreTool() {
    const m = location.hash.match(/(?:^#|&)tool=([^&]+)/); if (!m) return;
    const k = decodeURIComponent(m[1]), c = location.hash.match(/(?:^#|&)tcfg=([^&]+)/);
    let cfg; try { cfg = c ? JSON.parse(hexD(c[1])) : undefined; } catch (e) { cfg = undefined; }
    let t = 0;
    (function wait() {
      const p = P(), T = p && p.TOOLS;
      if (T && T[k] && typeof T[k][1] === 'function' && p.nav) { setTimeout(() => { if (!document.querySelector('.panel[data-tool="' + k + '"]')) { try { T[k][1](cfg); } catch (e) { } } }, 600); return; }
      if (++t < 150) setTimeout(wait, 100);
    })();
  }
  // ---- other pages: back to the same place on the page (once it is tall enough)
  function restoreScroll() {
    if (!restoreY) return; let t = 0, user = false;
    ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(e => addEventListener(e, () => { user = true; }, { once: true, passive: true }));
    (function wait() {      // keep it there for 5 s while the page settles (an app may scroll as it starts), until the teacher scrolls
      if (user) return;
      if (document.documentElement.scrollHeight >= restoreY + innerHeight * 0.5 && Math.abs(window.scrollY - restoreY) > 4) window.scrollTo(0, restoreY);
      if (++t < 50) setTimeout(wait, 100);
    })();
  }
  function start() { addIcon(); prompt(); restorePage(); restoreTool(); restoreScroll(); setTimeout(addIcon, 1500); }    // the toolbar may arrive late: check again
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
