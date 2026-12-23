/* Awsaj lesson player: tools side by side, and zoom to the problem.
   Load after player.js (and dock.css after player.css). It does not change player.js: it watches <body> for the tool
   panels (.panel), adds buttons to each panel's title bar, and adds a ⚙ settings button to the toolbar.

   Tool layout (⚙ settings, or the buttons on each panel's title bar)
     ◫ Side by side  every open tool moves into one column at the right edge (or the left), each scaled to fit,
                     stacked top to bottom (2 tools: one at the top, one at the bottom; 3 or more: spread evenly).
                     The slide (or the student sheet) gets narrower, so nothing sits under the tools.
     ⧉ Popup         the tools float and can be moved, as before (they go back to where they were).
     Auto is Side by side on a wide screen and Popup on a small one. Popup is the first choice (Tim 27 Nov).
     ⇆               (side by side only) moves the column to the other side.
   Zoom to the problem (🔍 on a tool, or ⚙ settings to do it each time a tool opens: off at first, Tim 27 Nov -
     opening a tool must never shrink, move or clip the lesson; the zoom only ever makes the problem bigger)
     When zoomed, the view zooms in on the current problem (the picked problem on a slide, the You Do pop-up,
     or the problem picked on the student sheet), the rest of the page is dimmed, and the teacher wording for that
     problem (from Guide D) shows in a strip along the top or the bottom. The pen writes on the zoomed problem, and the
     ink stays in place after zooming out. Click the dimmed area, press 🔍 on a tool, or close the last tool to zoom out.
     The arrow keys still move to the next problem, and the zoom follows.
   Everything chosen here is remembered in this browser.
   Slide size: player.js fit() can ask AwsajDock.reserve() for the width the column needs (a one-line hook). Without the hook
   this file sets the slide's scale itself after each fit, using the same sum. */
(function () {
  'use strict';
  const KEY = 'awsajPlayer:dock';
  const GAP = 8, BAR = 64, MIN_W = 240, MAX_FRAC = 0.34, MAX_W = 560, UP = 1.25, AUTO_W = 1100, ZMAX = 3, PAD = 12;
  const PROB_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';      // the same problems player.js picks
  const L = window.LESSON || {}, GS = L.guideSlides || [], GP = L.guideProblems || {}, SMAP = L.sheetMap || [];
  const $ = id => document.getElementById(id);
  const body = document.body;

  /* ---------- settings (remembered) ---------- */
  const saved = (() => { try { const v = JSON.parse(localStorage.getItem(KEY) || 'null'); return v && typeof v === 'object' ? v : {}; } catch (e) { return {}; } })();
  const st = {
    // Popup unless Side by side or Auto was chosen in ⚙ (Tim 27 Nov: opening a tool must not squeeze the lesson into a small
    // part of the screen). 'lay' is the new setting; the old 'layout' (Auto by default) is not carried over.
    layout: ['auto', 'side', 'float'].includes(saved.lay) ? saved.lay : 'float',
    side: saved.side === 'l' ? 'l' : 'r',
    // zoom to the problem when a tool opens: OFF unless chosen in ⚙ (Tim, 27 Nov: opening a tool must never shrink,
    // move or clip the lesson). 'az' is the new setting; the old 'zoom' value (on by default) is not carried over.
    zoom: saved.az === true
  };
  const write = () => { try { localStorage.setItem(KEY, JSON.stringify({ lay: st.layout, side: st.side, az: st.zoom })); } catch (e) { } };
  // the new layout (A+, aplus.js) places the tools itself: no column, no zoom from here
  const aplus = () => document.documentElement.classList.contains('aplus');
  const docked = () => !aplus() && (st.layout === 'side' || (st.layout === 'auto' && window.innerWidth >= AUTO_W));

  const home = {};          // panel id -> { left, top } where it floated before docking
  let hookCalls = 0, lastReserve = 0, busy = false, queued = false, wasDocked = false;
  const Z = { wanted: false, box: null, busy: false };     // zoom: wanted (a tool opened or 🔍), box = the zoomed element

  const panels = () => [...document.querySelectorAll('body > .panel')].filter(p => p.isConnected);
  // the one teacher guide (player.js): at the side it takes width, at the top or bottom it takes height
  const gbox = () => (window.AwsajPlayer && window.AwsajPlayer.guideBox) ? window.AwsajPlayer.guideBox() : { w: body.classList.contains('guideopen') ? Math.min(330, window.innerWidth * 0.28) + 10 : 0, top: 0, bottom: 0 };
  const guideW = () => gbox().w;
  const navTop = () => (window.AwsajNav && window.AwsajNav.top && !body.classList.contains('dock-zoom')) ? window.AwsajNav.top : 0;
  const px = v => parseFloat(body.style.getPropertyValue(v)) || 0;

  /* ---------- the column: width, and each panel's scale and place ---------- */
  function plan() {
    const list = panels();
    if (!docked() || !list.length) return { W: 0, items: [] };
    const vw = window.innerWidth, vh = window.innerHeight;
    const maxW = Math.max(MIN_W, Math.min(MAX_W, vw * MAX_FRAC));
    const G = gbox(), y0 = navTop() + G.top + GAP;
    const availH = Math.max(120, vh - BAR - G.bottom - y0 - GAP);
    // each panel: its title bar (hh, kept at full size so ✕ and 💬 stay easy to tap) and the rest (h, scaled to fit)
    const size = list.map(p => {
      // in the column the dock sets the size: the popup's screen-height limits (player.js keepIn) do not apply
      const bd = p.querySelector('.pb2'); p.style.maxHeight = 'none'; p.style.maxWidth = 'none'; if (bd) bd.style.maxHeight = 'none';
      const ph = p.querySelector('.ph'), hh = ph ? ph.offsetHeight : 0, mb = ph ? parseFloat(ph.style.marginBottom) || 0 : 0;
      // a kit tool (lessons/player/tk) is never scaled: it takes the column's width and is redrawn to the height it gets
      if (p._tkH) return { p, hh, w: maxW, h: Math.max(160, p._tkH(maxW) - hh), tk: true };
      // the tool's own width, without the title bar (it is drawn at full size over the column's width, and wraps)
      let w = p.offsetWidth || 300;
      if (ph) { const d = ph.style.display; ph.style.display = 'none'; w = Math.max(160, p.offsetWidth || w); ph.style.display = d; }
      return { p, hh, w, h: Math.max(20, (p.offsetHeight || 200) - mb - hh) }; });
    const n = list.length, room = availH - GAP * (n - 1) - size.reduce((a, s) => a + s.hh, 0);
    // share the height: panels that need less than an even share (a folded panel, a small timer) keep only what they need
    let free = size.slice(), left = room, share;
    for (let k = 0; k < 4; k++) {
      share = left / Math.max(1, free.length);
      const small = free.filter(s => s.h * Math.min(UP, maxW / s.w) <= share);
      if (!small.length || small.length === free.length) break;
      small.forEach(s => { s.s = Math.min(UP, maxW / s.w); left -= s.h * s.s; });
      free = free.filter(s => !small.includes(s));
    }
    share = left / Math.max(1, free.length);
    free.forEach(s => { s.s = Math.min(UP, maxW / s.w, share / s.h); });
    size.forEach(s => { if (!(s.s > 0)) s.s = Math.min(1, maxW / s.w); if (s.tk) { s.th = Math.max(160, Math.min(s.h, s.h * s.s)); s.h = s.th; s.s = 1; } });
    const W = Math.round(Math.max(...size.map(s => s.w * s.s)));
    const used = size.reduce((a, s) => a + s.h * s.s + s.hh, 0);
    const gap = n > 1 ? Math.max(GAP, (availH - used) / (n - 1)) : 0;   // 2 panels: top and bottom; 3+: even gaps
    const colLeft = st.side === 'l' ? GAP : vw - guideW() - GAP - W;
    let y = y0;
    const items = size.map(s => { const it = { p: s.p, s: s.s, w: s.w, tk: s.tk, th: s.th, hh: s.hh, x: Math.round(colLeft + (W - s.w * s.s) / 2), y: Math.round(y) }; y += s.h * s.s + s.hh + gap; return it; });
    return { W, items };
  }
  // the width the slide must leave free on the dock's side (column + its two gaps); 0 when nothing is docked
  function reserve() { hookCalls++; const P = plan(); return P.W ? P.W + 2 * GAP : 0; }

  /* ---------- title-bar buttons (Lucide icons, vendor/lucide.js) ---------- */
  const LU = n => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
  const ro = window.ResizeObserver ? new ResizeObserver(() => schedule()) : null;   // A+ / A-, fold, a new set-up
  function addButtons(p) {
    if (p.querySelector('.ph .dk')) return;
    if (ro) ro.observe(p);
    const grp = p.querySelector('.ph > span:last-child'); if (!grp) return;
    const mk = (cls, fn) => { const b = document.createElement('button'); b.className = cls; b.type = 'button'; b.onclick = e => { e.stopPropagation(); fn(); }; return b; };
    const z = mk('dz', () => { if (Z.box) zoomOut(); else { Z.manual = true; Z.wanted = true; layout(); } });
    const b = mk('dk', () => setLayout(docked() ? 'float' : 'side'));
    const s = mk('dks', () => setSide(st.side === 'l' ? 'r' : 'l')); s.innerHTML = LU('arrow-left-right'); s.title = 'Move the tool column to the other side';
    grp.insertBefore(s, grp.firstChild); grp.insertBefore(b, grp.firstChild); grp.insertBefore(z, grp.firstChild);
    label(p);
  }
  function label(p) {
    const b = p.querySelector('.ph .dk'), z = p.querySelector('.ph .dz'); if (!b) return;
    const d = docked();
    b.innerHTML = LU(d ? 'picture-in-picture-2' : 'columns-2'); b.classList.toggle('on', d);
    b.title = d ? 'Popup: let the tools float again, back where they were' : 'Side by side: put the open tools in a column at the side, so the page stays clear for writing';
    z.innerHTML = LU(Z.box ? 'zoom-out' : 'zoom-in'); z.classList.toggle('on', !!Z.box);
    z.title = Z.box ? 'Zoom out to the whole page' : 'Zoom in on the problem';
  }

  /* ---------- lay everything out ---------- */
  function layout() {
    if (busy) return; busy = true;
    try {
      const list = panels(), d = docked();
      list.forEach(addButtons);
      if (wasDocked && !d) float();
      wasDocked = d;
      if (d) list.forEach(p => { if (!home[p.id] && p.dataset.docked !== '1') home[p.id] = { left: p.style.left, top: p.style.top, width: p.style.width, height: p.style.height }; });
      const P = plan();
      P.items.forEach(it => {
        const p = it.p; p.dataset.docked = '1';
        if (it.tk) { p.style.transform = ''; p.style.width = Math.round(it.w) + 'px'; p.style.height = Math.round(it.th + it.hh) + 'px'; p.style.left = it.x + 'px'; p.style.top = it.y + 'px'; fullBar(p, 1, 0); return; }
        p.style.transformOrigin = '0 0'; p.style.transform = it.s === 1 ? '' : `scale(${it.s.toFixed(4)})`;
        p.style.left = it.x + 'px'; p.style.top = it.y + 'px';
        fullBar(p, it.s, it.w);
      });
      const R = P.W ? P.W + 2 * GAP : 0, g = guideW();
      body.classList.toggle('dock-on', R > 0);
      body.classList.toggle('dock-l', R > 0 && st.side === 'l');
      body.style.setProperty('--dock-left', (R && st.side === 'l' ? R : 0) + 'px');
      body.style.setProperty('--dock-right', (R && st.side !== 'l' ? R + g : g) + 'px');
      if (R !== lastReserve) {
        lastReserve = R;
        const before = hookCalls;
        window.dispatchEvent(new Event('resize'));       // player.js fit() runs again (and asks reserve() if it has the hook)
        if (hookCalls === before) fallbackFit(R);
      } else if (!hasHook()) fallbackFit(R);
      if (!list.length) Z.wanted = Z.manual = false;
      zoom();
      list.forEach(label);
      syncMenu();
    } finally { busy = false; }
  }
  // without the hook: the same sum as player.js fit(), with the dock's width taken off
  let hookSeen = false;
  const hasHook = () => hookSeen || (hookSeen = hookCalls > 0);
  function fallbackFit(R) {
    if (aplus() || hasHook()) return;
    const stage = $('stage'); if (!stage) return;
    const w = window.innerWidth - guideW() - R, h = window.innerHeight - BAR;
    stage.style.transform = `scale(${Math.min(w / 1600, h / 900) * 0.995})`;
  }
  // a docked panel is scaled down as a whole: its title bar is scaled back up (and given room), so the window's
  // buttons stay at full size whatever the size of the tool
  function fullBar(p, sc, w0) {
    const ph = p.querySelector('.ph'); if (!ph) return;
    if (!w0) { ph.style.transform = ''; ph.style.transformOrigin = ''; ph.style.width = ''; ph.style.marginBottom = ''; return; }
    const inner = Math.max(40, w0 - 4);                      // the panel's width inside its 2 px border
    if (!(sc < 0.999)) { ph.style.transform = ''; ph.style.transformOrigin = ''; ph.style.marginBottom = ''; ph.style.boxSizing = 'border-box'; ph.style.width = Math.round(inner) + 'px'; return; }
    const w = inner * sc;
    ph.style.transformOrigin = '0 0'; ph.style.transform = `scale(${(1 / sc).toFixed(4)})`; ph.style.width = Math.round(w) + 'px';
    ph.style.boxSizing = 'border-box'; ph.style.marginBottom = (ph.offsetHeight * (1 / sc - 1)).toFixed(1) + 'px';
  }
  function float() {
    panels().forEach(p => {
      const h = home[p.id];
      if (h) { p.style.left = h.left; p.style.top = h.top; if (p._tkH && h.width) { p.style.width = h.width; p.style.height = h.height; } }
      p.style.transform = ''; p.style.transformOrigin = ''; delete p.dataset.docked; fullBar(p, 1, 0);
    });
    Object.keys(home).forEach(k => delete home[k]);
  }
  function setLayout(v) { st.layout = v; write(); layout(); }
  function setSide(s) { st.side = s === 'l' ? 'l' : 'r'; write(); layout(); }
  function schedule() { if (queued) return; queued = true; Promise.resolve().then(() => { queued = false; layout(); }); }

  /* ---------- zoom to the problem ---------- */
  const sheetMode = () => body.classList.contains('sheetmode');
  const curSection = () => document.querySelector('#stage section.on');
  function target() {
    if (sheetMode()) return document.querySelector('#sheet .sfocus');
    if (body.classList.contains('popopen') && $('ydpop')) return $('ydpop');
    const sec = curSection(); if (!sec) return null;
    let p = sec.querySelector('.picked');
    // a slide with problems and none picked: pick the first (as ▼ does), so the zoom shows one problem
    if (!p && sec.querySelector(PROB_SEL) && $('pkDn') && sec.dataset.dockPicked !== '1') { sec.dataset.dockPicked = '1'; $('pkDn').click(); p = sec.querySelector('.picked'); }
    return p || sec;
  }
  // the teacher wording for the problem in view, from Guide D (the same notes the guide panel shows)
  function wording(t) {
    let html = '', title = '';
    if (sheetMode()) {
      const pg = t.closest('.spage'), pages = [...document.querySelectorAll('#sheet .spage')], pi = pages.indexOf(pg);
      const fq = t.dataset.q, fp = t.dataset.p != null ? +t.dataset.p : pi;
      const m = SMAP.find(m => m.q === fq && m.p === fp) || SMAP.find(m => m.q === fq);
      const gq = m && GP[m.q]; if (!gq || !gq.html) return null;
      html = gq.html; title = gq.label || '';
    } else {
      const sec = curSection(), all = [...document.querySelectorAll('#stage section')], i = all.indexOf(sec);
      html = GS[i] || ''; title = (sec && sec.dataset.sec) || '';
      if (!html) return null;
      const tmp = document.createElement('div'); tmp.innerHTML = html;
      const gqs = tmp.querySelectorAll('.gq'), ps = sec ? [...sec.querySelectorAll(PROB_SEL)] : [];
      const k = ps.findIndex(x => x.classList.contains('picked'));
      if (gqs.length && gqs.length === ps.length && k >= 0) html = gqs[k].outerHTML;
    }
    return { html, title };
  }
  // the notes as one row per heading, so they read in a short strip: the student-facing line first ("In this problem
  // we ..."), then The Essential Point, Do, Say, Watch for, ELL / Tier 2 (the same order and colors as the guide panel), tools last
  const KINDS = [['stu', /^(introduce|student line|for the class|in this (lesson|problem))/i], ['pt', /^(teaching points?|this shows|key idea|big idea)/i],
    ['do', /^(how to do it|steps?|do|model it|if stuck)/i], ['say', /^(teacher words|say|students say|tell students|say it)/i],
    ['watch', /^(watch for|misconceptions?)/i], ['acc', /^(ell|tier 2|sped)/i]];
  const KORDER = ['stu', 'pt', 'do', 'say', 'watch', 'acc', 'oth'];
  const kindOf = t => (KINDS.find(k => k[1].test(String(t).trim())) || ['oth'])[0];
  function stripHtml(w) {
    const tmp = document.createElement('div'); tmp.innerHTML = w.html;
    const root = tmp.querySelector('.gq') || tmp;
    const head = root.querySelector('.gqh'); const title = head ? head.textContent : w.title; if (head) head.remove();
    const out = document.createElement('div'); out.className = 'dsb';
    let row = null;
    [...root.childNodes].forEach(n => {
      if (n.nodeType === 1 && n.tagName === 'H4') {
        row = document.createElement('div'); row.className = 'dsr';
        const t = n.textContent, k = kindOf(t); row.dataset.k = k; row.classList.add('k-' + k);
        if (k === 'watch') row.classList.add('cw'); else if (k === 'acc') row.classList.add('ca');
        const b = document.createElement('b'); b.className = 'dsl'; b.textContent = k === 'stu' ? 'For the class' : /^teaching points?$/i.test(t.trim()) ? 'The Essential Point' : t; row.appendChild(b); out.appendChild(row); return;
      }
      if (n.nodeType === 1 && n.classList.contains('gtools')) { n.dataset.k = 'tools'; out.appendChild(n); row = null; return; }
      if (n.nodeType === 1 && n.classList.contains('gbest')) { n.dataset.k = 'best'; out.appendChild(n); row = null; return; }   // best tools: first
      if (n.nodeType === 3 && !n.textContent.trim()) return;
      if (!row) { row = document.createElement('div'); row.className = 'dsr'; row.dataset.k = /^\s*(“|")?\s*in this (lesson|problem)\b/i.test(n.textContent || '') ? 'stu' : 'oth'; row.classList.add('k-' + row.dataset.k); out.appendChild(row); }
      row.appendChild(n);
    });
    const rank = el => el.dataset.k === 'best' ? -1 : el.dataset.k === 'tools' ? 99 : KORDER.indexOf(el.dataset.k || 'oth');
    [...out.children].map((el, i) => [el, i]).sort((a, b) => rank(a[0]) - rank(b[0]) || a[1] - b[1]).forEach(x => out.appendChild(x[0]));
    out.innerHTML = out.innerHTML.replace(/“([^”<]{2,300})”/g, '<b class="kw">“$1”</b>');
    return { title, el: out };
  }
  function wireTools(box) {          // the problem's "Tools:" row: each button opens the tool set up for this problem
    box.querySelectorAll('.gtools').forEach(g => {
      let list = []; try { list = JSON.parse(g.dataset.tools || '[]'); } catch (e) { }
      g.innerHTML = '<span class="gtl">Tools:</span>';
      list.forEach(cfg => {
        const T = (window.AwsajPlayer || {}).TOOLS || {}, t = T[cfg.k], b = document.createElement('button');
        b.className = 'gtb'; b.type = 'button'; b.textContent = t ? t[0] : cfg.k;          // tool name; set-up label as a small line
        if (cfg.label && cfg.label !== b.textContent) { const l = document.createElement('small'); l.className = 'gbsub'; l.textContent = cfg.label; b.appendChild(l); b.title = cfg.label; }
        if (t) b.onclick = () => t[1](cfg); else { b.disabled = true; b.title = 'Coming soon'; }
        g.appendChild(b);
      });
    });
    const AP = window.AwsajPlayer || {};                       // the problem's best tools row (player.js bestFill)
    if (AP.bestFill) box.querySelectorAll('.gbest, .gstool').forEach(el => AP.bestFill(el));
  }
  let dimEls = [], stripEl = null, stripKey = '';
  function clearDim() { dimEls.forEach(d => d.remove()); dimEls = []; }
  function drawDim(h, vw, vh) {        // four dark pieces around the problem: a click on them zooms out
    clearDim();
    [[0, 0, vw, h.y], [0, h.y + h.h, vw, vh - h.y - h.h], [0, h.y, h.x, h.h], [h.x + h.w, h.y, vw - h.x - h.w, h.h]].forEach(r => {
      if (r[2] <= 0 || r[3] <= 0) return;
      const d = document.createElement('div'); d.className = 'dk-dim'; d.title = 'Click to zoom out';
      d.style.cssText = `left:${r[0]}px;top:${r[1]}px;width:${r[2]}px;height:${r[3]}px`;
      d.addEventListener('click', zoomOut); body.appendChild(d); dimEls.push(d);
    });
  }
  function zoomOff() {
    if (Z.box) { Z.box.style.transform = ''; Z.box.style.transformOrigin = ''; }
    Z.box = null; clearDim(); if (stripEl) { stripEl.remove(); stripEl = null; stripKey = ''; }
    if (body.classList.contains('dock-zoom')) body.classList.remove('dock-zoom');
  }
  function zoomOut() { Z.wanted = Z.manual = false; zoomOff(); panels().forEach(label); if (Z.openedGuide) { Z.openedGuide = false; if (window.AwsajPlayer && window.AwsajPlayer.guide) window.AwsajPlayer.guide(false); } }
  function zoom() {
    if (Z.busy) return; Z.busy = true;
    try {
      if (aplus() || !(st.zoom || Z.manual) || !Z.wanted || !panels().length) return zoomOff();
      const box = sheetMode() ? $('sheet') : $('wrap'); if (!box) return zoomOff();
      if (Z.box && Z.box !== box) zoomOff();
      const t = target(); if (!t) return zoomOff();
      box.style.transform = ''; box.style.transformOrigin = '0 0';           // measure the problem where it sits unzoomed
      const r = t.getBoundingClientRect(), br = box.getBoundingClientRect();
      if (r.width < 4 || r.height < 4) return zoomOff();
      const vw = window.innerWidth, vh = window.innerHeight - BAR;
      const x0 = px('--dock-left'), x1 = vw - px('--dock-right');
      // the teacher wording strip: along the bottom, or the top when floating tools sit lower down (or the problem is low)
      // the teacher wording shows in the one guide (player.js), never in a second strip (Tim: only one guide at a time)
      const w = null, hs = 0, G = gbox();
      let top = false;
      if (hs) {
        const band = (y0, y1) => panels().filter(p => p.dataset.docked !== '1').reduce((a, p) => { const q = p.getBoundingClientRect(); return a + Math.max(0, Math.min(q.bottom, y1) - Math.max(q.top, y0)) * Math.max(0, Math.min(q.right, x1) - Math.max(q.left, x0)); }, 0);
        const bt = band(0, hs + PAD), bb = band(vh - hs - PAD, vh);
        top = bt === bb ? (r.top + r.height / 2 > vh / 2) : bt < bb;
      }
      const A = { x: x0 + PAD, y: PAD + G.top, w: x1 - x0 - 2 * PAD, h: vh - 2 * PAD - G.top - G.bottom };
      if (A.w < 80 || A.h < 80) return zoomOff();
      const z = Math.min(ZMAX, A.w / r.width, A.h / r.height);
      if (!(z > 1.05)) return zoomOff();      // the problem already fills the view: never make the page smaller
      const hole = { w: r.width * z, h: r.height * z }; hole.x = A.x + (A.w - hole.w) / 2; hole.y = A.y + (A.h - hole.h) / 2;
      const tx = hole.x - br.left - (r.left - br.left) * z, ty = hole.y - br.top - (r.top - br.top) * z;
      box.style.transform = `translate(${tx.toFixed(1)}px,${ty.toFixed(1)}px) scale(${z.toFixed(4)})`;
      if (!Z.box && window.AwsajPlayer && window.AwsajPlayer.guide && !body.classList.contains('guideopen')) { Z.openedGuide = true; window.AwsajPlayer.guide(true); return; }
      Z.box = box; Z.z = z; Z.hole = hole; Z.top = top; if (!body.classList.contains('dock-zoom')) body.classList.add('dock-zoom');
      drawDim({ x: hole.x - 6, y: hole.y - 6, w: hole.w + 12, h: hole.h + 12 }, vw, vh);
      if (hs) {
        if (!stripEl) { stripEl = document.createElement('div'); stripEl.id = 'dockStrip'; body.appendChild(stripEl); }
        const key = w.title + '|' + w.html;
        if (key !== stripKey) {
          stripKey = key; const s = stripHtml(w);
          stripEl.innerHTML = `<div class="dsh">Teacher notes${s.title ? ': ' + s.title.replace(/[<>&]/g, '') : ''}</div>`;
          stripEl.appendChild(s.el); wireTools(stripEl); stripEl.classList.toggle('wide', A.w > 900);
        }
        stripEl.style.cssText = `left:${x0 + PAD}px;width:${x1 - x0 - 2 * PAD}px;height:${hs}px;${top ? 'top:' + PAD + 'px' : 'top:' + (vh - PAD - hs) + 'px'}`;
      } else if (stripEl) { stripEl.remove(); stripEl = null; stripKey = ''; }
    } finally { Z.busy = false; }
  }

  /* ---------- the ⚙ settings button on the toolbar ---------- */
  let menu = null;
  function addMenu() {
    const bar = $('bar'); if (!bar || $('dockCfg')) return;
    const b = document.createElement('button'); b.id = 'dockCfg'; b.type = 'button'; b.innerHTML = LU('settings'); b.title = 'Settings: tools side by side or popup, zoom to the problem, where the teacher guide goes';
    const fb = $('fbBtn'); if (fb && fb.parentNode === bar) bar.insertBefore(b, fb); else bar.appendChild(b);
    menu = document.createElement('div'); menu.id = 'dockMenu';
    menu.innerHTML = `<h3>${LU('settings')} Tool settings</h3>
<label class="dmz"><input type="checkbox" data-k="zoom"> ${LU('zoom-in')} Zoom in on the problem when a tool opens</label>
<div class="dmg">Where the tools go:</div>
<label><input type="radio" name="dockLay" value="float"> ${LU('picture-in-picture-2')} Popup (the tools float over the lesson, and you can move them)</label>
<label><input type="radio" name="dockLay" value="side"> ${LU('columns-2')} Side by side, in a column (the lesson gets narrower)</label>
<label><input type="radio" name="dockLay" value="auto"> Auto (side by side on a wide screen, popup on a small one)</label>
<div class="dmg">Column side:</div>
<label class="dmi"><input type="radio" name="dockSide" value="r"> Right</label><label class="dmi"><input type="radio" name="dockSide" value="l"> Left</label>
<div class="dmg">Teacher guide (one at a time):</div>
<label class="dmi"><input type="radio" name="guidePos" value="side"> ${LU('panel-right')} Side</label><label class="dmi"><input type="radio" name="guidePos" value="top"> ${LU('panel-top')} Top</label><label class="dmi"><input type="radio" name="guidePos" value="bottom"> ${LU('panel-bottom')} Bottom</label>
<div class="dmg">Layout:</div>
<label class="dmz"><input type="checkbox" data-k="aplus"> ${LU('layout-dashboard')} New layout (A+): calm stage, one side deck with tabs (on this device)</label>`;
    body.appendChild(menu);
    b.onclick = e => { e.stopPropagation(); menu.classList.toggle('open'); syncMenu(); };
    menu.addEventListener('click', e => e.stopPropagation());
    menu.querySelector('[data-k="zoom"]').onchange = e => { st.zoom = e.target.checked; write(); if (st.zoom && panels().length) Z.wanted = true; layout(); };
    menu.querySelectorAll('[name="dockLay"]').forEach(r => r.onchange = () => setLayout(r.value));
    menu.querySelector('[data-k="aplus"]').onchange = e => { try { localStorage.setItem('awsajPlayer:layout', e.target.checked ? 'aplus' : 'classic'); } catch (x) { }
      const u = new URL(location.href); u.searchParams.delete('layout'); if (u.href === location.href) location.reload(); else location.replace(u.href); };
    menu.querySelectorAll('[name="dockSide"]').forEach(r => r.onchange = () => setSide(r.value));
    menu.querySelectorAll('[name="guidePos"]').forEach(r => r.onchange = () => { const P = window.AwsajPlayer; if (P && P.setGuidePos) { P.setGuidePos(r.value); if (!body.classList.contains('guideopen')) P.guide(true); } });
    document.addEventListener('click', () => menu.classList.remove('open'));
    syncMenu();
  }
  function syncMenu() {
    if (!menu) return;
    menu.querySelector('[data-k="zoom"]').checked = st.zoom;
    menu.querySelector('[data-k="aplus"]').checked = aplus();
    menu.querySelectorAll('[name="dockLay"]').forEach(r => r.checked = r.value === st.layout);
    menu.querySelectorAll('[name="dockSide"]').forEach(r => r.checked = r.value === st.side);
    const gp = window.AwsajPlayer && window.AwsajPlayer.guidePos ? window.AwsajPlayer.guidePos() : 'side';
    menu.querySelectorAll('[name="guidePos"]').forEach(r => r.checked = r.value === gp);
  }

  /* ---------- watching the page ---------- */
  // dragging a docked tool moves it: the tools float again (Popup) and this one starts where it was on screen
  // it keeps the size it had in the column (QA 27 Nov: it jumped to its full size), so dragging only moves it
  function undock(p) {
    const r = p.getBoundingClientRect(), tf = p.style.transform;
    st.layout = 'float'; write();
    float(); wasDocked = false;
    if (tf) { p.style.transformOrigin = '0 0'; p.style.transform = tf; }
    p.style.left = Math.round(r.left) + 'px'; p.style.top = Math.round(r.top) + 'px';
    layout();
  }
  // fold (▾) changes a panel's height: lay the column out again once the fold is done
  document.addEventListener('click', e => { if (e.target && e.target.closest && e.target.closest('.panel .ph .sm')) setTimeout(layout, 0); }, true);

  new MutationObserver(recs => {
    let changed = false;
    recs.forEach(r => {
      // guide opened or closed, slides or sheet, pop-up (a class set to what it already was is not a change)
      if (r.type === 'attributes') { if (r.oldValue !== body.className) changed = true; return; }
      [...r.addedNodes].forEach(n => { if (n.classList && n.classList.contains('panel')) { changed = true; if (st.zoom) Z.wanted = true; } });
      [...r.removedNodes].forEach(n => { if (n.classList && n.classList.contains('panel')) { changed = true;
        // a closed panel that is not coming back forgets its float place
        Promise.resolve().then(() => { if (!document.getElementById(n.id)) delete home[n.id]; }); } });
    });
    if (changed) schedule();
  }).observe(body, { childList: true, attributes: true, attributeOldValue: true, attributeFilter: ['class'] });
  // the picked problem, the slide or the sheet problem changes: the zoom follows
  let zq = false;
  const follow = () => { if (!Z.wanted || zq) return; zq = true; setTimeout(() => { zq = false; if (!busy) { zoom(); panels().forEach(label); } }, 30); };
  const stageEl = $('stage'), sheetEl = $('sheet');
  if (stageEl) new MutationObserver(follow).observe(stageEl, { subtree: true, attributes: true, attributeFilter: ['class', 'hidden'] });
  if (sheetEl) {
    new MutationObserver(follow).observe(sheetEl, { subtree: true, childList: true });
    let raf = 0;   // the sheet scrolls under the zoom (arrow keys, wheel): keep the problem in place
    sheetEl.addEventListener('scroll', () => { if (Z.box !== sheetEl || raf) return; raf = (window.requestAnimationFrame || setTimeout)(() => { raf = 0; zoom(); }); });
  }
  window.addEventListener('resize', () => { if (!busy) layout(); });
  window.addEventListener('beforeprint', zoomOff);
  window.addEventListener('afterprint', () => layout());

  window.AwsajDock = {
    reserve, layout, zoomOut, undock,
    zoomIn: () => { Z.manual = Z.wanted = true; layout(); },
    dock: () => setLayout('side'), float: () => setLayout('float'), auto: () => setLayout('auto'), side: setSide,
    setZoom: on => { st.zoom = !!on; write(); layout(); },
    state: () => ({ layout: st.layout, docked: docked(), side: st.side, zoom: st.zoom, zoomed: !!Z.box, z: Z.z, hole: Z.hole, top: Z.top, hook: hasHook() })
  };
  addMenu();
  layout();
})();
