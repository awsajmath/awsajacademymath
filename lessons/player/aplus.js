/* A+ "Calm stage with tabs": the new lesson container, menu / toolbar, guide deck and tool placements for the lesson
   player (lessons/_kit/handoff/team/APLUS.md; the approved mockup: lessons/_kit/handoff/fable/mockups/a2.html).
   Loaded by player.js only when the new layout is on (⚙ Settings → New layout (A+), or ?layout=aplus; remembered on
   this device). It builds its own header, bottom bar, side deck and camera, and drives the player's own functions
   (window.AwsajPlayer, AwsajNav, AwsajMagic): every old button still exists (hidden) and is pressed by the new ones,
   so ink, pieces, magic pens, the You Do pop-up, feedback, print, Extra Practice and the keyboard keep working.
   - Stage: the current problem (the slide, the focused box of a slide with several problems, or the sheet / PDF problem)
     is fitted into the free part of the screen: never under the deck, a stage tool, the pen palette or a floating
     tool window. Moves animate in 220 ms.
   - Bottom bar: Navigate (◀ problem ▶, Slides · Sheet · PDF) · Teach (pointer, pen + colors, highlighter, eraser,
     🪄 magic colour, ✨ magic answer, undo, Tidy) · ★ Best tools (the problem's best tools) + 🧰 all tools · 💬.
   - Side deck: pinned 📘 Guide (the one Guide D), 🧩 Support (the visual / concrete card and its tools), ☰ Contents;
     then up to 5 tool tabs (the 6th closes the one used longest ago, with a toast). Fold to a rail (⟩), resize by
     its edge; tabs, width and fold are remembered per lesson.
   - Tools: each tool window opens in its tab, or at its place from the catalogue (window.AWSAJ_TOOL_PLACES, made by
     lessons/_kit/tools_catalog.py): a band under the problem, a split beside it, or an overlay on it. ⤢ / ⤡ swaps
     tab and place; drag a title bar to an edge (drop zones) or onto the deck; the divider resizes; all remembered per
     tool. A tool that is out leaves a shadow tab: tap = bring it in, tap again = back out to the same place and size.
     ⇲ Tidy brings every tool in. ⇱ floats a tool (pop-out window).
   - Focus: a slide with several boxes focuses one box (tap it, or ◀ ▶): framed, the rest dimmed; a drag, a pinch or
     ⤢ lets go smoothly. The sheet and the PDF move freely (drag, two fingers with the pen, wheel, + −): a tap on a
     problem focuses it again; a drag past 8 px lets go exactly where the page is (no jump).
   - Dark mode: Auto / Light / Dark and Dim slides in ⚙ Settings (the one place). Slides, sheet and PDF stay white.
   - Menus (option A "One tidy sheet", lessons/_kit/handoff/fable/mockups/menus/a.html): ONE line-icon set (ICP) and a word on
     every header and bar button; the header is title · Answer · Extra · Lesson ▾ · Settings. Lesson ▾ is the one grouped menu
     (This slide · Side deck · Tools · Whole lesson; Settings and Feedback at its foot): it replaces the old ≡ drawer, the
     deck's ▾ and ⊟. Settings is one two-column sheet with 56 px switches that fits 1366 x 768; theme and pen size live there
     only; "Put every tool back" is a button; the classic player is a quiet button in its foot, with a confirm. */
(function () {
  'use strict';
  const root = document.documentElement;
  if (!root.classList.contains('aplus') || window.AwsajAplus) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  const A = window.AwsajAplus = { ready: false };
  const L = window.LESSON || {};
  const LID = L.id || location.pathname;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const h = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  // ONE line-icon set for the header, the bar and the menus (24 px grid, stroke 2; the menus mockup, option A)
  const ICP = {
    menu: 'M4 6h16M4 12h16M4 18h16', x: 'M6 6l12 12M18 6L6 18', check: 'M5 12l5 5 9-10', down: 'M6 9l6 6 6-6', prev: 'M15 5l-7 7 7 7', next: 'M9 5l7 7-7 7',
    guide: 'M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 19V5M8 7h7', support: 'M9 3h6v4a2 2 0 1 0 0 4v4h-4a2 2 0 1 0-4 0H3V9h4a2 2 0 1 0 0-4V3z',
    list: 'M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01', sun: 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4',
    moon: 'M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z', auto: 'M12 3a9 9 0 1 0 0 18zM12 3a9 9 0 0 1 0 18', print: 'M6 9V3h12v6M6 18H4v-7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v7h-2M7 14h10v7H7z',
    gear: 'M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 3 14H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1A1.7 1.7 0 0 0 10 3V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1A1.7 1.7 0 0 0 21 10h.1a2 2 0 1 1 0 4H21a1.7 1.7 0 0 0-1.6 1z',
    slides: 'M3 4h18v12H3zM8 20h8M12 16v4', sheet: 'M6 2h9l5 5v15H6zM14 2v6h6M9 13h7M9 17h7', pdf: 'M6 2h9l5 5v15H6zM14 2v6h6M9 15l3 3 3-3M12 11v7',
    point: 'M9 11V5a2 2 0 1 1 4 0v5l4.5 1a2 2 0 0 1 1.5 2.3L18 19a3 3 0 0 1-3 2.5h-3.5a3 3 0 0 1-2.4-1.2L5.5 15a1.6 1.6 0 0 1 2.4-2l1.1 1',
    pen: 'M4 20l4-1 11-11a2.1 2.1 0 0 0-3-3L5 16zM14 7l3 3', hl: 'M9 14l-4 4v2h5l3-3M9 14l7-9 4 3-7 9zM9 14l4 3', eraser: 'M20 20H9l-5-5a2 2 0 0 1 0-3L13 3a2 2 0 0 1 3 0l5 5a2 2 0 0 1 0 3l-9 9M7 10l7 7',
    wand: 'M4 20L16 8M14 4l1 2 2 1-2 1-1 2-1-2-2-1 2-1zM19 11l.7 1.3L21 13l-1.3.7L19 15l-.7-1.3L17 13l1.3-.7z', spark: 'M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z',
    eye: 'M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z', hide: 'M3 3l18 18M10.6 6.1A10 10 0 0 1 12 6c6.5 0 10 6 10 6a17 17 0 0 1-3.3 3.9M6.6 6.6C3.7 8.4 2 12 2 12s3.5 6 10 6a9.6 9.6 0 0 0 4.4-1M9.9 9.9a3 3 0 0 0 4.2 4.2',
    undo: 'M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3', tidy: 'M4 4l7 7M11 5v6H5M20 14v6h-6M14 14h6v6',
    tools: 'M3 9h18v11H3zM8 9V6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v3M3 14h18', chat: 'M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z', plus: 'M12 5v14M5 12h14',
    notes: 'M5 3h14v18H5zM9 8h6M9 12h6M9 16h4', big: 'M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7', fs: 'M8 3H3v5M16 3h5v5M8 21H3v-5M16 21h5v-5', book: 'M2 4h7a3 3 0 0 1 3 3v14a2 2 0 0 0-2-2H2zM22 4h-7a3 3 0 0 0-3 3v14a2 2 0 0 1 2-2h8z',
    two: 'M3 4h18v16H3zM12 4v16', reset: 'M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5', layout: 'M3 4h18v16H3zM3 9h18M15 9v11', trash: 'M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13',
    float: 'M14 4h6v6M20 4l-8 8M18 14v6H4V6h6', path: 'M5 19h4v-4h4v-4h4V7h3M3 21h2',
    bars: 'M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z', line: 'M2 12h20M6 9v6M12 9v6M18 9v6', grid: 'M4 4h16v16H4zM4 10h16M4 15h16M10 4v16M15 4v16', clock: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2',
    coin: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM14.5 9.5A3 3 0 0 0 12 8.5c-1.7 0-2.5.9-2.5 1.8 0 2.4 5 1.2 5 3.6 0 .9-.9 1.8-2.5 1.8a3 3 0 0 1-2.5-1M12 6.5v2M12 15.5v2',
    shape: 'M12 3l9 16H3z', dots: 'M6 6h.01M12 6h.01M18 6h.01M6 12h.01M12 12h.01M18 12h.01M6 18h.01M12 18h.01M18 18h.01', ruler: 'M3 17L17 3l4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2'
  };
  const ic = n => `<svg class="ap-ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${ICP[n] || ICP.tools}"/></svg>`;
  // a tool's line icon (the catalogue has emoji; the bar keeps to the one icon set): by its key and name
  const toolIc = (k, nm) => { const t = (k + ' ' + (nm || '')).toLowerCase();
    return /frac|bar model|strip|wall/.test(t) ? 'bars' : /clock|time/.test(t) ? 'clock' : /coin|money|cash|riyal|dollar/.test(t) ? 'coin' : /ruler|measur|scale|jug|thermo/.test(t) ? 'ruler'
      : /line|jump/.test(t) ? 'line' : /shape|geo|angle|3d|cube|solid|tangram|pattern/.test(t) ? 'shape' : /count|bead|rack|dot|dice|domino|tally/.test(t) ? 'dots'
      : /grid|square|array|frame|place|base|dien|block|chart|table|area/.test(t) ? 'grid' : 'tools'; };
  A.ic = ic;
  const LS = {
    get(k, d) { try { const v = localStorage.getItem('awsajPlayer:aplus:' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { if (v == null) localStorage.removeItem('awsajPlayer:aplus:' + k); else localStorage.setItem('awsajPlayer:aplus:' + k, JSON.stringify(v)); } catch (e) { } }
  };
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, DUR = RM ? 0 : 220;
  const HDR = 64, BAR = 92, RAIL = 76, CAMW = 80, ZONE = 150, MAX_TOOLS = 5, PENOFF = 84, THRESH = 8;
  const PINNED = ['guide', 'support', 'contents'];
  const SLIDE_W = 1600, SLIDE_H = 900;

  /* ------------------------------------------------------------------ theme (before the rest: no flash) */
  const mq = matchMedia('(prefers-color-scheme: dark)');
  let themePref = LS.get('theme', 'auto'), dimSlides = LS.get('dim', false), themeT;
  const isDark = () => themePref === 'dark' || (themePref === 'auto' && mq.matches);
  function applyTheme(anim) {
    if (anim) { root.classList.add('theming'); clearTimeout(themeT); themeT = setTimeout(() => root.classList.remove('theming'), 320); }
    const d = isDark();
    root.dataset.theme = d ? 'dark' : 'light';
    root.toggleAttribute('data-dim', d && dimSlides);
    root.dataset.tkTheme = d ? 'dark' : 'light';       // the kit tools (lessons/player/tk) follow the A+ theme
    $$('[data-th]').forEach(x => x.classList.toggle('on', x.dataset.th === themePref));
  }
  applyTheme(false);
  if (mq.addEventListener) mq.addEventListener('change', () => { if (themePref === 'auto') applyTheme(true); });

  // the catalogue's place of each tool (aplus_places.js, written by tools_catalog.py)
  if (!window.AWSAJ_TOOL_PLACES && DIR) { const s = document.createElement('script'); s.src = DIR + 'aplus_places.js'; document.head.appendChild(s); }

  // wait for the player, nav.js, dock.js and magic.js
  let tries = 0;
  (function wait() {
    const okP = window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajPlayer.setMode;
    const all = okP && window.AwsajNav && window.AwsajNav.toc && window.AwsajDock && window.AwsajMagic && window.AWSAJ_TOOL_PLACES && document.readyState !== 'loading';
    if (all || (okP && document.readyState !== 'loading' && ++tries > 60)) { try { init(); } catch (e) { console.error('aplus', e); root.classList.remove('aplus-boot'); } return; }
    tries++; setTimeout(wait, 50);
  })();

  function init() {
    const P = window.AwsajPlayer, N = P.nav, NAV = window.AwsajNav || {}, MG = window.AwsajMagic || null, DK = window.AwsajDock || null;
    root.dataset.tkTheme = isDark() ? 'dark' : 'light';      // again: tk.js may have set its own after aplus.js ran
    const TOOLS = P.TOOLS;
    const PLACES = window.AWSAJ_TOOL_PLACES || {};
    const body = document.body, stage = $('#stage'), wrap = $('#wrap'), sheetEl = $('#sheet');
    const toast = t => N.toast(t);
    const hasPdf = !!(L.sheet && /\.pdf$/i.test(L.sheet) && (L.sheetHtml || /\.pdf$/i.test(L.sheet)));
    const hasHtmlSheet = !!(L.sheetHtml || (L.sheet && /\.html?$/i.test(L.sheet)));

    /* ================================================================ chrome */
    const hdr = h('header', 'ap-ui'); hdr.id = 'aphdr';
    hdr.innerHTML = `<div class="ttl"><b>${esc(L.title || document.title)}</b><span>${esc([L.gradeName || L.grade, L.ccss].filter(Boolean).join(' · '))}</span></div>
      <button class="ap-btn" id="apHdrAns" title="Show the answer on this slide (A)" hidden>${ic('eye')}<span class="bl">Answer</span></button>
      <button class="ap-btn" id="apHdrXp" title="Extra Practice (X)" hidden>${ic('plus')}<span class="bl">Extra</span></button>
      <button class="ap-btn" id="apLesson" aria-haspopup="menu" aria-expanded="false" title="Lesson menu: this slide, the side deck, tools, print, full screen">${ic('menu')}<span class="bl">Lesson</span>${ic('down')}</button>
      <button class="ap-btn" id="apSetB" title="Settings: screen, pen, tools, layout">${ic('gear')}<span class="bl">Settings</span></button>`;
    body.appendChild(hdr);

    const bar = h('footer', 'ap-ui'); bar.id = 'apbar';
    // every bar button: a line icon and its word (the menus mockup, option A)
    const vb = (attrs, icon, word, title, cls = '') => `<button class="ap-ib ap-vb${cls}" ${attrs} aria-label="${esc(title.split(':')[0].split(' (')[0])}" title="${esc(title)}">${ic(icon)}<span class="vw">${esc(word)}</span></button>`;
    bar.innerHTML = `<div class="ap-cl" id="apNav"><i>Navigate</i>
        <button class="ap-ib" id="apPrev" aria-label="Previous problem" title="Previous problem (←)">${ic('prev')}</button>
        <div class="ap-pos" id="apPos"></div>
        <button class="ap-ib" id="apNext" aria-label="Next problem" title="Next problem (→)">${ic('next')}</button>
        <div class="ap-seg" id="apViews" role="group" aria-label="View"><button data-v="slides" title="Slides">${ic('slides')}<span class="vl">Slides</span></button><button data-v="sheet" title="Student sheet (S)">${ic('sheet')}<span class="vl">Sheet</span></button><button data-v="pdf" title="The sheet PDF">${ic('pdf')}<span class="vl">PDF</span></button></div>
      </div>
      <div class="ap-cl" id="apTeach"><i>Teach</i>
        ${vb('data-ink="point"', 'point', 'Pointer', 'Pointer: tap, and move the page (Esc)')}
        ${vb('data-ink="pen"', 'pen', 'Pen', 'Pen (P). Two fingers move the page')}
        ${vb('data-ink="hl"', 'hl', 'Highlight', 'Highlighter (H)')}
        ${vb('data-ink="eraser"', 'eraser', 'Eraser', 'Eraser (E)')}
        ${vb('data-ink="color"', 'wand', 'Colour', 'Magic colour: tap part of a picture to colour it in (M)', ' ap-mgc')}
        ${vb('data-ink="answer"', 'spark', 'Reveal', 'Magic answer: tap an answer box to reveal its answer', ' ap-mga')}
        ${vb('id="apUndo"', 'undo', 'Undo', 'Undo (Ctrl+Z)')}
        ${vb('data-tidy hidden', 'tidy', 'Tidy', 'Tidy: bring every tool back into its tab')}
      </div>
      <div class="sp"></div>
      <div class="ap-cl" id="apToolsCl"><i>Best tools</i><span id="apBest"></span>
        ${vb('id="apAll"', 'tools', 'All tools', 'All tools for this problem')}</div>
      <div class="ap-cl ap-cl1" id="apFbCl"><i>Help us</i>${vb('id="apFbB"', 'chat', 'Feedback', 'Feedback on this problem, a tool, the slide or the player (K)').replace('</button>', '<b class="ct"></b></button>')}</div>`;
    body.appendChild(bar);

    const penPop = h('div', 'ap-pop ap-ui'); penPop.id = 'apPen'; body.appendChild(penPop);
    const toolsPop = h('div', 'ap-pop ap-ui'); toolsPop.id = 'apTools'; body.appendChild(toolsPop);

    const deck = h('aside', 'ap-ui'); deck.id = 'apdeck'; deck.setAttribute('aria-label', 'Side deck');
    deck.innerHTML = `<div id="apEdge" title="Drag to make the deck wider or narrower" aria-label="Resize the side deck"><i></i></div>
      <div id="apTabbar"><div id="apTabs" role="tablist" aria-label="Open tabs"><div id="apPins"></div><div id="apScroll"></div></div>
        <button class="ap-ib" id="apCollapse" title="Fold the deck to a thin rail" aria-label="Fold the deck">${ic('next')}</button></div>
      <div id="apBody"><div id="apOut"><p class="on-t"></p><p>Tap the tab to bring it into the deck. Tap it again to send it back out.</p><button class="ap-btn" data-bring>⇲ Bring it in</button></div></div>`;
    body.appendChild(deck);
    const tabsEl = $('#apTabs'), pinsEl = $('#apPins'), scrollEl = $('#apScroll'), deckBody = $('#apBody');

    const stHost = h('div', 'ap-ui'); stHost.id = 'apStage';
    stHost.innerHTML = '<div class="st-edge" title="Drag to resize" aria-label="Resize"><i></i></div><div class="st-in ap-host"></div>';
    body.appendChild(stHost);
    const stIn = $('.st-in', stHost);
    const camEl = h('div', 'ap-ui'); camEl.id = 'apCam'; camEl.setAttribute('aria-label', 'Focus and move the page'); body.appendChild(camEl);
    const zonesEl = h('div', 'ap-ui', `<div class="zn" data-z="top"><span>⬆ Band at the top</span></div><div class="zn" data-z="bottom"><span>⬇ Band at the bottom</span></div>
      <div class="zn" data-z="left"><span>⬅ Split left</span></div><div class="zn" data-z="right"><span>➡ Split right</span></div><div class="zn" data-z="tab"><span>📑 Into its tab</span></div><div class="zghost"></div>`);
    zonesEl.id = 'apZones'; body.appendChild(zonesEl);
    // the ONE Lesson ▾ menu (it replaces the old ≡ drawer and the deck's ▾): grouped, filled when it opens
    const lmenu = h('div', 'ap-ui'); lmenu.id = 'apLessonMenu'; lmenu.setAttribute('role', 'menu'); lmenu.setAttribute('aria-label', 'Lesson');
    body.appendChild(lmenu);
    const scrim = h('div', 'ap-ui'); scrim.id = 'apScrim'; body.appendChild(scrim);
    const setDlg = h('div', 'ap-ui'); setDlg.id = 'apSet'; body.appendChild(setDlg);

    // the PDF view: the sheet PDF's pages (pdf.js), with their own ink
    const pdfEl = h('div', ''); pdfEl.id = 'appdf'; body.insertBefore(pdfEl, sheetEl.nextSibling);
    const pdfCam = h('div', 'apcam'); pdfEl.appendChild(pdfCam);
    // the student sheet: its pages go into one column that the camera moves
    const sheetCam = h('div', 'apcam'); sheetEl.appendChild(sheetCam);

    /* ================================================================ state */
    const KEY = 'deck:' + LID;
    const S = { tabs: [], active: 'guide', collapsed: false, width: null, stage: null, two: null, width2: null, prev: null };
    const W = {};                  // panel id -> { id, k, el, where: 'tab'|'stage'|'float'|'overlay', tucked, used, upd }
    let view = 'slides', quiet = 0, penOff = 0, released = false, restoring = false;
    const saved = LS.get(KEY, null);
    if (saved) Object.assign(S, { collapsed: !!saved.collapsed, width: saved.width || null, active: saved.active || 'guide', two: saved.two || null, width2: saved.width2 || null });
    function save() {
      if (quiet || restoring) return;
      LS.set(KEY, { tabs: S.tabs.filter(t => isTool(t.id) && !/^tool:p-pc-/.test(t.id)).map(t => { const w = W[kOf(t.id)]; return w && w.el && w.el._tool ? { id: t.id, k: w.k, cfg: w.el._tool.cfg || null, where: w.where, tucked: !!w.tucked } : null; }).filter(Boolean),
        active: S.active, collapsed: S.collapsed, width: S.width, view, two: S.two, width2: S.width2 });
    }
    const isTool = id => !!id && id.startsWith('tool:'), kOf = id => id.slice(5);
    const tab = id => S.tabs.find(t => t.id === id);
    const isOut = w => !!w && w.where !== 'tab';
    const tabOut = id => isTool(id) && isOut(W[kOf(id)]);
    const catPlace = k => PLACES[k] || 'tab';
    const prefOf = k => LS.get('place:' + k, null) || (catPlace(k) === 'tab' ? 'tab' : catPlace(k) === 'overlay' ? 'overlay' : 'stage');
    const edgeOf = k => LS.get('edge:' + k, null) || ({ band: 'bottom', split: 'right' }[catPlace(k)] || 'right');
    const bandE = e => e === 'top' || e === 'bottom';
    const sizeOf = (k, e) => LS.get('size:' + k + ':' + (bandE(e) ? 'band' : 'split'), null) || (bandE(e) ? 0.34 : 0.48);
    const EDGE_NAME = { top: 'band at the top', bottom: 'band at the bottom', left: 'split on the left', right: 'split on the right' };
    const whereName = w => w.where === 'float' ? 'floating' : w.where === 'overlay' ? 'on the problem' : EDGE_NAME[edgeOf(w.k)] || 'out';

    /* ================================================================ geometry: what is free for the problem */
    const defW = () => (innerWidth <= 1500 ? Math.min(520, Math.max(360, innerWidth * 0.34)) : Math.min(640, Math.max(440, innerWidth * 0.3)));
    const maxW = () => Math.max(340, Math.min(innerWidth * 0.6, innerWidth - 560));
    const openW = () => Math.round(Math.min(maxW(), Math.max(340, S.width || defW())));
    // a split beside the problem on a narrow screen would leave the problem too small to read: the deck folds to its rail
    // by itself (not remembered); a tap on a tab or ⟩ opens it again (then it stays open for that tool)
    let autoFold = false, autoKeep = null;
    const folded = () => S.collapsed || autoFold;
    const unfold = () => { if (autoFold) { autoKeep = S.stage; autoFold = false; } S.collapsed = false; };
    // two tabs at once: side by side when the screen leaves the problem 560 px beside a 720 px deck, else one above the other
    const twoSide = () => !!S.two && innerWidth - 560 >= 720;
    const twoW = () => Math.round(Math.min(innerWidth - 560, Math.max(720, S.width2 || openW() * 1.7)));
    const bodyW = () => (twoSide() ? twoW() : openW());
    const deckW = () => (folded() ? RAIL : bodyW());
    const mainR = () => ({ x: 0, y: HDR, w: innerWidth, h: innerHeight - HDR - BAR });
    const slideCells = () => view === 'slides' && !P.popOpen() && P.probs().length > 1;
    const camW = () => (view !== 'slides' || slideCells() ? CAMW : 0);
    const stageW = () => W[S.stage] && W[S.stage].where === 'stage' ? S.stage : null;
    function stageBox(k, e) {
      if (!k || !e) return null;
      const m = mainR(), mh = m.h - penOff, dw = deckW(), cw = camW(), sw = m.w - dw - cw, f = sizeOf(W[k] ? W[k].k : k, e);
      if (bandE(e)) { const hh = Math.round(Math.min(mh * 0.6, Math.max(200, mh * f))); return { e, x: cw, w: sw, y: m.y + (e === 'top' ? 0 : mh - hh), h: hh }; }
      const ww = Math.round(Math.min(sw - 360, Math.max(320, sw * f)));
      return { e, y: m.y, h: mh, w: ww, x: e === 'left' ? cw : cw + sw - ww };
    }
    const curBox = () => { const k = stageW(); return k ? stageBox(k, edgeOf(W[k].k)) : null; };
    // free area in screen coordinates (the problem goes here), avoiding floating tool windows
    function freeRect(aspect) {
      const m = mainR(), b = curBox(), g = 14;
      const I = { top: b && b.e === 'top' ? b.h : 0, bottom: penOff + (b && b.e === 'bottom' ? b.h : 0), left: camW() + (b && b.e === 'left' ? b.w : 0), right: deckW() + (b && b.e === 'right' ? b.w : 0) };
      const F = { x: m.x + I.left + g, y: m.y + I.top + g, w: m.w - I.left - I.right - 2 * g, h: m.h - I.top - I.bottom - 2 * g };
      const O = Object.values(W).filter(w => w.where === 'float' && w.el.isConnected).map(w => w.el.getBoundingClientRect())
        .map(r => ({ x: r.left, y: r.top, w: r.width, h: r.height })).filter(o => o.w > 0 && inter(o, F));
      if (!O.length) return F;
      const xs = new Set([F.x, F.x + F.w]), ys = new Set([F.y, F.y + F.h]);
      O.forEach(o => { [o.x - g, o.x + o.w + g].forEach(x => { if (x > F.x && x < F.x + F.w) xs.add(x); }); [o.y - g, o.y + o.h + g].forEach(y => { if (y > F.y && y < F.y + F.h) ys.add(y); }); });
      const X = [...xs].sort((a, b) => a - b), Y = [...ys].sort((a, b) => a - b);
      let best = null, bs = -1;
      for (let i = 0; i < X.length; i++) for (let j = i + 1; j < X.length; j++) for (let k = 0; k < Y.length; k++) for (let l = k + 1; l < Y.length; l++) {
        const r = { x: X[i], y: Y[k], w: X[j] - X[i], h: Y[l] - Y[k] };
        if (O.some(o => inter(r, o))) continue;
        const s = Math.min(r.w / aspect, r.h); if (s > bs) { bs = s; best = r; }
      }
      return best && best.w > 200 && best.h > 120 ? best : F;
    }
    const inter = (a, b) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
    function fitT(r, cap, ox, oy) {          // T for content rect r (content coords) into the free area; ox, oy = the container's screen origin
      const F = freeRect(r.w / r.h), s = Math.max(0.05, Math.min(F.w / r.w, F.h / r.h, cap));
      return { s, x: F.x - ox + (F.w - r.w * s) / 2 - r.x * s, y: F.y - oy + (F.h - r.h * s) / 2 - r.y * s, F };
    }
    A.area = () => { const m = mainR(); return { l: 4, t: m.y + 4, r: innerWidth - 4, b: m.y + m.h - 4 }; };

    /* ================================================================ the slides: fit, focus a box */
    let slideT = { s: 1, x: 0, y: 0 }, animNext = false;
    const hole = h('div', ''); hole.id = 'apHole'; stage.appendChild(hole);
    function cellRect(p = 16) {
      if (released || P.popOpen() || view !== 'slides') return null;
      const ps = P.probs(), k = P.pick(); if (ps.length < 2 || k < 0 || !ps[k]) return null;
      const sr = stage.getBoundingClientRect(), z = sr.width / SLIDE_W || 1, b = ps[k].getBoundingClientRect();
      if (!b.width) return null;
      return { x: (b.left - sr.left) / z - p, y: (b.top - sr.top) / z - p, w: b.width / z + 2 * p, h: b.height / z + 2 * p };
    }
    A.fit = function () {
      if (!A.ready) return null;
      const cr = cellRect(), r = cr || { x: 0, y: 0, w: SLIDE_W, h: SLIDE_H };
      const T = fitT(r, cr ? 2.2 : 1.6, 0, HDR);
      stage.classList.toggle('ap-anim', animNext && !!DUR);
      stage.classList.toggle('ap-focus', !!cr);
      const hr = cr && cellRect(9);         // the rest of the slide is dimmed around the box (its frame sits outside it)
      hole.classList.toggle('on', !!hr);
      if (hr) Object.assign(hole.style, { left: hr.x + 'px', top: hr.y + 'px', width: hr.w + 'px', height: hr.h + 'px' });
      stage.style.transform = `translate(${T.x.toFixed(1)}px,${T.y.toFixed(1)}px) scale(${T.s.toFixed(4)})`;
      slideT = T;
      // the You Do pop-up's buttons (in slide units) stay a real touch size (>= 46 px on screen) however small the slide is drawn
      stage.style.setProperty('--ap-k', Math.max(1, Math.min(2.4, 46 / (60 * T.s))).toFixed(3));
      if (animNext) { clearTimeout(A._ft); A._ft = setTimeout(() => { stage.classList.remove('ap-anim'); N.fit(); }, DUR + 40); }
      animNext = false;
      return T.s;
    };
    let layQ = 0;
    // lay everything out again (deck width, stage tool, camera column, the problem's fit), animated or not
    function layout(anim = true) {
      const k = stageW(); if (!k) autoKeep = null;
      let af = false;
      if (k && !S.collapsed && autoKeep !== k && !bandE(edgeOf(W[k].k))) {
        const sw = innerWidth - bodyW() - camW(), ww = Math.min(sw - 360, Math.max(320, sw * sizeOf(W[k].k, 'right')));
        af = sw - ww < 560;
      }
      if (af !== autoFold) { autoFold = af; render(); }
      deck.style.width = deckW() + 'px';
      $('#apBody').style.width = bodyW() + 'px';
      const b = curBox();
      stHost.classList.toggle('on', !!b);
      ['top', 'bottom', 'left', 'right'].forEach(e => stHost.classList.toggle('e-' + e, !!b && b.e === e));
      stHost.classList.toggle('band', !!b && bandE(b.e)); stHost.classList.toggle('split', !!b && !bandE(b.e));
      if (b) Object.assign(stHost.style, { left: b.x + 'px', top: b.y + 'px', width: b.w + 'px', height: b.h + 'px' });
      camEl.classList.toggle('on', camW() > 0);
      animNext = anim;
      if (view === 'slides') N.fit(); else { camFor(view).fit(anim); animNext = false; }
      Object.values(W).forEach(w => { if (w.where === 'overlay') placeOverlay(w); });
      clearTimeout(layQ); layQ = setTimeout(() => { fitHosted(); camHTML(); }, DUR + 30);
    }
    A.layout = layout;
    let schedT = 0;
    const schedule = (anim = true) => { if (schedT) return; schedT = requestAnimationFrame(() => { schedT = 0; layout(anim); }); };

    /* ================================================================ sheet + PDF camera */
    function makeCam(box, content, kind) {
      const C = { T: { s: 1, x: 0, y: 0 }, free: false, box, content, kind };
      const liveT = () => { const m = getComputedStyle(content).transform, v = m && m !== 'none' ? m.match(/matrix\(([^)]+)\)/) : null; if (!v) return Object.assign({}, C.T); const a = v[1].split(',').map(Number); return { s: a[0], x: a[4], y: a[5] }; };
      const place = (T, anim) => { content.classList.toggle('ap-anim', !!anim && !!DUR); content.style.transform = `translate(${T.x.toFixed(1)}px,${T.y.toFixed(1)}px) scale(${T.s.toFixed(4)})`; C.T = T; };
      const origin = () => { const r = box.getBoundingClientRect(); return { x: r.left, y: r.top }; };
      // the focused problem in content coordinates
      C.target = () => {
        const f = kind === 'pdf' ? $('.apfocus', content) : $('.sfocus', content);
        const cr = content.getBoundingClientRect(), s = cr.width / 794 || C.T.s || 1;
        if (f && f.getBoundingClientRect().width) { const b = f.getBoundingClientRect(); return { x: (b.left - cr.left) / s - 8, y: (b.top - cr.top) / s - 8, w: b.width / s + 16, h: b.height / s + 16 }; }
        const pg = $('.spage', content); if (pg) { const b = pg.getBoundingClientRect(); return { x: 0, y: (b.top - cr.top) / s, w: 794, h: b.height / s }; }
        return null;
      };
      C.fit = anim => {
        if (C.free) return;
        const r = C.target(); if (!r) return;
        const o = origin(), wholePg = !!LS.get('wholePage', false);
        const rr = wholePg ? pageRect(C, r) : r;
        place(fitT(rr, 2.4, o.x, o.y), anim);
      };
      C.release = () => { place(liveT(), false); setFree(C, true); };
      C.focus = () => { setFree(C, false); C.fit(true); };
      C.clamp = T => { const o = origin(), bw = box.clientWidth, bh = box.clientHeight, keep = 120, ch = content.scrollHeight || content.offsetHeight;
        T.s = Math.max(0.12, Math.min(4, T.s)); T.x = Math.min(bw - keep, Math.max(keep - 794 * T.s, T.x)); T.y = Math.min(bh - keep, Math.max(keep - ch * T.s, T.y)); return T; };
      C.to = (T, anim) => place(C.clamp(T), anim);
      C.zoomBy = (f, cx, cy) => { const T = liveT(); C.release(); const o = origin(), F = freeRect(1); cx = cx == null ? F.x + F.w / 2 - o.x : cx; cy = cy == null ? F.y + F.h / 2 - o.y : cy;
        const s = Math.max(0.12, Math.min(4, T.s * f)); C.to({ s, x: cx - (cx - T.x) / T.s * s, y: cy - (cy - T.y) / T.s * s }, true); camHTML(); };
      C.pages = () => $$('.spage', content);
      C.pageAt = () => { const T = liveT(), o = origin(), F = freeRect(1), y = (F.y + F.h / 2 - o.y - T.y) / T.s; const ps = C.pages();
        let i = ps.findIndex(p => p.offsetTop + p.offsetHeight + 14 > y); if (i < 0) i = ps.length - 1; return { pg: Math.max(0, i), n: ps.length }; };
      C.page = i => { const ps = C.pages(); if (!ps.length) return; i = Math.max(0, Math.min(ps.length - 1, i)); const p = ps[i], o = origin(); C.release();
        C.to(fitT({ x: 0, y: p.offsetTop, w: 794, h: p.offsetHeight }, 2.4, o.x, o.y), true); camHTML(); };
      C.wholePage = () => C.page(C.pageAt().pg);
      // gestures: a drag past 8 px lets go of the focus where the page is and moves it; two fingers move and zoom (also
      // with the pen on: one finger or the stylus writes); the wheel scrolls, Ctrl + wheel zooms
      const pts = new Map(); let g = null;
      const loc = e => { const o = origin(); return { x: e.clientX - o.x, y: e.clientY - o.y }; };
      const mid = () => { const a = [...pts.values()]; return { x: a.reduce((s, p) => s + p.x, 0) / a.length, y: a.reduce((s, p) => s + p.y, 0) / a.length }; };
      const spread = () => { const a = [...pts.values()]; return a.length < 2 ? 1 : Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y) || 1; };
      const rebase = () => { g = { T0: liveT(), c0: mid(), d0: spread(), moved: g ? g.moved : false }; };
      const inking = () => P.tool() !== 'point';
      box.addEventListener('pointerdown', e => {
        if (e.target.closest && e.target.closest('.sqfb, button, .ap-ui')) return;
        if (e.button > 0) return;
        if (inking() && e.pointerType !== 'touch') return;
        pts.set(e.pointerId, loc(e));
        if (inking() && pts.size < 2) return;                 // one finger or the pen writes
        if (pts.size > 1 || (g && g.moved)) { if (!C.free) C.release(); if (g) g.moved = true; }
        rebase();
      }, true);
      addEventListener('pointermove', e => {
        if (!g || !pts.has(e.pointerId)) return;
        pts.set(e.pointerId, loc(e));
        if (inking() && pts.size < 2) return;
        const c = mid();
        if (!g.moved) {
          if (Math.hypot(c.x - g.c0.x, c.y - g.c0.y) < THRESH) return;
          C.release(); g.moved = true; g.T0 = liveT(); g.c0 = c; g.d0 = spread(); body.classList.add('ap-panning');
        }
        const T0 = g.T0, s = pts.size > 1 ? Math.max(0.12, Math.min(4, T0.s * spread() / g.d0)) : T0.s;
        const px = (g.c0.x - T0.x) / T0.s, py = (g.c0.y - T0.y) / T0.s;
        C.to({ s, x: c.x - px * s, y: c.y - py * s }, false);
      }, true);
      const up = e => {
        if (!pts.has(e.pointerId)) return;
        pts.delete(e.pointerId);
        if (!g) return;
        if (g.moved) C.noClick = Date.now();
        if (pts.size) rebase(); else { const moved = g.moved; g = null; body.classList.remove('ap-panning'); if (moved) camHTML(); }
      };
      addEventListener('pointerup', up, true); addEventListener('pointercancel', up, true);
      // the click at the end of a drag must not focus a problem
      box.addEventListener('click', e => { if (C.noClick && Date.now() - C.noClick < 350) { e.stopImmediatePropagation(); e.stopPropagation(); e.preventDefault(); } }, true);
      box.addEventListener('wheel', e => {
        e.preventDefault();
        if (!C.free) C.release();
        const T = liveT(), p = loc(e);
        if (e.ctrlKey) { const s = Math.max(0.12, Math.min(4, T.s * Math.exp(-e.deltaY * 0.004))); C.to({ s, x: p.x - (p.x - T.x) / T.s * s, y: p.y - (p.y - T.y) / T.s * s }, false); }
        else C.to({ s: T.s, x: T.x - (e.shiftKey ? e.deltaY : e.deltaX), y: T.y - (e.shiftKey ? 0 : e.deltaY) }, false);
        clearTimeout(C._wt); C._wt = setTimeout(camHTML, 120);
      }, { passive: false });
      // the box never scrolls (scrollIntoView, keepSheetPlace): the camera moves the pages
      box.addEventListener('scroll', () => { if (box.scrollTop || box.scrollLeft) { box.scrollTop = 0; box.scrollLeft = 0; } });
      return C;
    }
    function pageRect(C, r) { const ps = C.pages(); const p = ps.find(x => x.offsetTop <= r.y + r.h / 2 && x.offsetTop + x.offsetHeight >= r.y + r.h / 2) || ps[0]; return p ? { x: 0, y: p.offsetTop, w: 794, h: p.offsetHeight } : r; }
    function setFree(C, on) { if (C.free !== on) { C.free = on; body.classList.toggle('ap-free', on); camHTML(); } }
    const sheetC = makeCam(sheetEl, sheetCam, 'sheet'), pdfC = makeCam(pdfEl, pdfCam, 'pdf');
    const camFor = v => v === 'pdf' ? pdfC : sheetC;
    // the sheet's pages (made by player.js in #sheet) move into the camera column
    function adoptPages() {
      if (sheetCam.parentNode !== sheetEl) sheetEl.appendChild(sheetCam);
      const kids = [...sheetEl.children].filter(c => c !== sheetCam && (c.classList.contains('spage') || c.classList.contains('sheetmsg')));
      if (kids.some(c => c.classList.contains('spage'))) $$('.sheetmsg', sheetCam).forEach(x => x.remove());   // "Loading…" is done
      kids.forEach(c => sheetCam.appendChild(c));
    }
    new MutationObserver(recs => {
      let pages = false, focus = false;
      recs.forEach(r => { [...r.addedNodes].forEach(n => { if (n.nodeType !== 1) return; if (n.parentNode === sheetEl && n !== sheetCam) pages = true; if (n.classList.contains('sfocus')) focus = true; }); });
      if (pages || sheetCam.parentNode !== sheetEl) adoptPages();
      if (focus) onSheetFocus();
    }).observe(sheetEl, { childList: true, subtree: true });
    adoptPages();
    function onSheetFocus() {
      if (view === 'slides') return;
      mirrorPdfFocus();
      const C = camFor(view); setFree(C, false);
      requestAnimationFrame(() => C.fit(true));
      setTimeout(() => { camHTML(); renderBits(); }, 30);
    }

    /* ---------------- the PDF: pages as pictures (pdf.js), each with its own ink */
    let pdfLoaded = false, pdfPages = [], pdfInk = (() => { try { return JSON.parse(localStorage.getItem('lesson:' + LID + ':pdfink') || '{}'); } catch (e) { return {}; } })(), pdfLast = 0;
    const pdfStore = () => { try { localStorage.setItem('lesson:' + LID + ':pdfink', JSON.stringify(pdfInk)); } catch (e) { } };
    const pdfRedraw = i => { const pg = pdfPages[i]; if (!pg) return; P.inkApi.size(pg.cv); P.inkApi.paint(pg.cv, pdfInk[i]); };
    async function loadPdf() {
      if (pdfLoaded) return; pdfLoaded = true;
      const src = /\.pdf$/i.test(L.sheet || '') ? L.sheet : null;
      if (!src || !window.pdfjsLib) { pdfCam.innerHTML = `<div class="sheetmsg">This lesson has no sheet PDF.${L.sheet ? ` <a href="${esc(L.sheet)}" target="_blank">Open the sheet</a>` : ''}</div>`; return; }
      pdfCam.innerHTML = '<div class="sheetmsg">Loading the PDF…</div>';
      try {
        pdfjsLib.GlobalWorkerOptions.workerSrc = DIR + 'vendor/pdf.worker.min.js';
        const pdf = await pdfjsLib.getDocument(src).promise;
        pdfCam.innerHTML = '';
        const ro = window.ResizeObserver ? new ResizeObserver(es => es.forEach(en => { const i = pdfPages.findIndex(p => p && p.cv === en.target); if (i >= 0) pdfRedraw(i); })) : null;
        // every page first (its real size, white), so the problem in focus has its place at once and nothing jumps;
        // then the pictures are drawn into them one by one
        const pages = [];
        for (let n = 1; n <= pdf.numPages; n++) {
          const page = await pdf.getPage(n);
          const vp = page.getViewport({ scale: 1240 / page.getViewport({ scale: 1 }).width });
          const el = h('div', 'spage appage', `<span class="plabel">Page ${n} of ${pdf.numPages}</span>`);
          const base = document.createElement('canvas'); base.width = vp.width; base.height = vp.height;
          const cv = document.createElement('canvas'); cv.className = 'sink' + (P.tool() !== 'point' ? ' active' : ''); cv.width = vp.width; cv.height = vp.height; cv.dataset.pdf = n - 1;
          el.appendChild(base); el.appendChild(cv); pdfCam.appendChild(el);
          const i = n - 1; pdfPages[i] = { el, cv }; cv._lw = vp.width; cv._lh = vp.height;
          P.inkApi.bind(cv, () => pdfInk[i] || [], l => { pdfInk[i] = l; }, () => pdfRedraw(i), 1240 / 1600 * 1.1, pdfStore);
          cv.addEventListener('pointerdown', () => { pdfLast = i; });
          if (ro) ro.observe(cv);
          pages.push([page, base, vp, i]);
        }
        mirrorPdfFocus(); if (view === 'pdf' && !pdfC.free) { pdfC.fit(false); camHTML(); }
        const qp = (N.sheetQ() || {}).p;
        pages.sort((a, b) => (b[3] === qp) - (a[3] === qp));          // the page in focus is drawn first
        for (const [page, base, vp, i] of pages) { await page.render({ canvasContext: base.getContext('2d'), viewport: vp }).promise; pdfRedraw(i); }
      } catch (e) { pdfCam.innerHTML = `<div class="sheetmsg">The PDF could not be shown here (${esc(e.message)}). <a href="${esc(src)}" target="_blank">Open it</a></div>`; }
    }
    /* the PDF's 🪄 magic colour and ✨ magic answer: magic.js acts on the sheet page under the PDF page (the same place,
       kept hidden), and its marks are mirrored here onto the PDF page (one SVG over the picture, under the ink) */
    const SVGNS = 'http://www.w3.org/2000/svg';
    const sheetFrame = i => { const sp = P.sheetPages()[i]; const fr = sp && sp.el && sp.el.querySelector('iframe.hframe'); return fr && fr.contentDocument && fr.contentDocument.body ? { sp: sp.el, fr, d: fr.contentDocument } : null; };
    let mgQ = 0;
    const mgSoon = () => { cancelAnimationFrame(mgQ); mgQ = requestAnimationFrame(() => pdfPages.forEach((p, i) => mirrorMagic(i))); };
    function mirrorMagic(i) {
      const pg = pdfPages[i], S0 = sheetFrame(i); if (!pg) return;
      let lay = pg.el.querySelector(':scope > .apmg');
      if (!S0) { if (lay) lay.remove(); return; }
      const { sp, fr, d } = S0;
      if (!fr._apmg && window.MutationObserver) { fr._apmg = new MutationObserver(mgSoon); fr._apmg.observe(d.body, { subtree: true, childList: true, attributes: true, attributeFilter: ['data-mg-c', 'data-mg-on', 'class'] }); }
      const marks = [...d.querySelectorAll('[data-mg-c], [data-mg="cell"], [data-mg="txt"], .mg-a, .mg-circ')];
      if (!marks.length) { if (lay) lay.remove(); return; }
      const s = sp.getBoundingClientRect(), r = fr.getBoundingClientRect(); if (!s.width || !r.width) return;
      const k = r.width / fr.offsetWidth, ox = r.left - s.left, oy = r.top - s.top;
      if (!lay) { lay = h('div', 'apmg'); pg.el.insertBefore(lay, pg.cv); }
      const svg = document.createElementNS(SVGNS, 'svg'); svg.setAttribute('viewBox', `0 0 ${s.width} ${s.height}`); svg.setAttribute('preserveAspectRatio', 'none');
      const add = (tag, at) => { const e = document.createElementNS(SVGNS, tag); Object.keys(at).forEach(a => e.setAttribute(a, at[a])); svg.appendChild(e); return e; };
      const box = el => { const b = el.getBoundingClientRect(); return { x: ox + b.left * k, y: oy + b.top * k, w: b.width * k, h: b.height * k }; };
      marks.forEach(el => {
        const cs = d.defaultView.getComputedStyle(el);
        if (el.namespaceURI === SVGNS) {          // a coloured part, a coloured cell, an answer in a picture: the same shape, in the same place
          const M = el.getScreenCTM(); if (!M) return;
          const c = el.cloneNode(true); c.removeAttribute('transform'); c.removeAttribute('class'); c.removeAttribute('style');
          c.setAttribute('transform', `translate(${ox} ${oy}) scale(${k}) matrix(${M.a} ${M.b} ${M.c} ${M.d} ${M.e} ${M.f})`);
          if (el.dataset.mg === 'txt') { c.setAttribute('fill', cs.fill); }
          else { c.setAttribute('fill', el.getAttribute('data-mg-c') || cs.fill); c.setAttribute('fill-opacity', '1'); c.setAttribute('stroke', cs.stroke || 'none'); c.setAttribute('stroke-width', cs.strokeWidth || '0'); }
          svg.appendChild(c); return;
        }
        if (el.classList.contains('mg-a')) {      // an answer written in a box
          const b = box(el); if (!b.w) return;
          if (el.classList.contains('blank')) add('rect', { x: b.x, y: b.y, width: b.w, height: b.h, rx: 4 * k, fill: 'rgba(255,255,255,.85)' });
          const t = add('text', { x: b.x + b.w / 2, y: b.y + b.h / 2, 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-family': 'Andika, sans-serif', 'font-weight': 700, 'font-size': parseFloat(cs.fontSize) * k, fill: cs.color });
          t.textContent = el.textContent; return;
        }
        if (el.classList.contains('mg-circ')) {   // a ring round the right choice (its ::after: 12 / 10 px outside)
          const b = box(el), x = b.x - 12 * k, y = b.y - 10 * k, w = b.w + 24 * k, hh = b.h + 20 * k;
          add('rect', { x, y, width: w, height: hh, rx: w / 2, ry: hh / 2, fill: 'none', stroke: '#6A1B9A', 'stroke-width': 4 * k });
        }
      });
      lay.replaceChildren(svg);
    }
    // 💬 by each problem on the PDF page (as on the sheet): the same note, about that problem
    function pdfFbMarks() {
      const seen = new Set();
      (P.sheetMap || []).forEach(m => {
        const pg = pdfPages[m.p], id = m.p + '|' + m.q; if (!pg || seen.has(id)) return; seen.add(id);
        let b = [...pg.el.querySelectorAll(':scope > .sqfb')].find(x => x.dataset.id === id);
        if (!b) {
          b = h('button', 'sqfb', '💬'); b.type = 'button'; b.dataset.id = id; b.dataset.q = m.q;
          const sb = $$('#sheet .sqfb').find(x => x.dataset.id === id); b.title = sb ? sb.title : 'Feedback on this problem';
          ['pointerdown', 'pointerup'].forEach(t => b.addEventListener(t, e => e.stopPropagation()));
          b.addEventListener('click', e => { e.stopPropagation(); const sb2 = $$('#sheet .sqfb').find(x => x.dataset.id === id); if (sb2) sb2.click(); else P.feedback({ type: 'problem' }); });
          pg.el.appendChild(b);
        }
        b.style.top = (m.b * 100) + '%'; b.style.left = (m.r * 100) + '%';
      });
    }
    // the sheet problem in focus, on the PDF page (the same map: L.sheetMap)
    function mirrorPdfFocus() {
      try { pdfFbMarks(); mgSoon(); } catch (e) { }
      const q = N.sheetQ(); $$('.apfocus', pdfCam).forEach(x => x.remove());
      if (!q || !pdfPages[q.p]) return;
      const f = h('div', 'apfocus'), pad = 7;
      Object.assign(f.style, { top: `calc(${(q.t * 100).toFixed(3)}% - ${pad}px)`, height: `calc(${((q.b - q.t) * 100).toFixed(3)}% + ${2 * pad}px)`, left: `calc(${(q.l * 100).toFixed(3)}% - ${pad}px)`, width: `calc(${((q.r - q.l) * 100).toFixed(3)}% + ${2 * pad}px)` });
      pdfPages[q.p].el.appendChild(f);
    }
    // a tap on a PDF page (pointer on): focus the problem there
    pdfEl.addEventListener('click', e => {
      if (P.tool() !== 'point' || (MG && MG.mode())) return;
      const pi = pdfPages.findIndex(p => { const r = p.el.getBoundingClientRect(); return e.clientY >= r.top && e.clientY <= r.bottom; }); if (pi < 0) return;
      const r = pdfPages[pi].el.getBoundingClientRect(), y = (e.clientY - r.top) / r.height, x = (e.clientX - r.left) / r.width;
      const on = (P.sheetMap || []).filter(m => m.p === pi); if (!on.length) return;
      const m = on.find(m => y >= m.t && y <= m.b && x >= m.l && x <= m.r) || on.reduce((a, m) => Math.min(Math.abs(m.t - y), Math.abs(m.b - y)) < Math.min(Math.abs(a.t - y), Math.abs(a.b - y)) ? m : a);
      sheetGo(m);
    });
    function sheetGo(m) {
      if (!m) return;
      const q = N.sheetQ();
      if (q === m) { onSheetFocus(); return; }
      P.focusSheet(m);
      if (view === 'pdf') onSheetFocus();
    }

    /* ================================================================ views: Slides · Sheet · PDF */
    function setView(v, o = {}) {
      if (v === 'pdf' && !hasPdf) { toast('This lesson has no sheet PDF.'); return; }
      if (v === view && !o.force) return;
      const from = view;
      body.classList.add('ap-fade');
      setTimeout(() => {
        const cp = P.currentProblem();
        view = v;
        body.classList.toggle('ap-v-pdf', v === 'pdf'); body.classList.toggle('ap-v-sheet', v === 'sheet'); body.classList.toggle('ap-v-slides', v === 'slides');
        released = false;
        if (v === 'slides') {
          if (N.mode() === 'sheet') {
            const q = N.sheetQ(), it = q && tocItem(x => x.key && x.key === q.q);
            if (it && it.slide != null) N.go(it.slide, it.pick != null ? it.pick : -1); else P.setMode('slides');
          }
        } else {
          const m = (from === 'slides' ? sheetEntry(cp) : N.sheetQ()) || (P.sheetMap || [])[0] || null;
          if (v === 'pdf') loadPdf();
          const C = camFor(v); setFree(C, false);
          // the same problem in focus on the sheet (nav.sheet waits for the pages and draws its frame)
          if (m) N.sheet(m); else if (N.mode() !== 'sheet') P.setMode('sheet');
          waitSheet(() => { mirrorPdfFocus(); C.fit(false); camHTML(); });
        }
        renderBits(); layout(false);
        setTimeout(() => { if (v !== 'slides') camFor(v).fit(false); body.classList.remove('ap-fade'); }, 60);
        save();
      }, from === v ? 0 : 110);
    }
    const waitSheet = (fn, t = 0) => { if (P.sheetPages().length || t > 60) fn(); else setTimeout(() => waitSheet(fn, t + 1), 100); };
    function tocItem(pred) { for (const p of (NAV.toc || [])) for (const it of p.items) if (pred(it, p)) return it; return null; }
    function sheetEntry(cp) {
      const SM = P.sheetMap || [];
      if (cp && cp.key) { const m = SM.find(x => x.q === cp.key); if (m) return m; }
      const it = cp && tocItem(x => x.label === cp.label); if (it && it.sheet) return it.sheet;
      const part = (NAV.toc || []).find(p => p.slides.includes(N.cur())); return part ? part.sheet || null : null;
    }
    // the player switched views itself (the S key)
    new MutationObserver(() => {
      const sm = body.classList.contains('sheetmode');
      if (sm && view === 'slides') { view = 'sheet'; body.classList.add('ap-v-sheet'); body.classList.remove('ap-v-slides', 'ap-v-pdf'); renderBits(); layout(false); waitSheet(() => { sheetC.fit(false); }); }
      else if (!sm && view !== 'slides') { view = 'slides'; body.classList.add('ap-v-slides'); body.classList.remove('ap-v-sheet', 'ap-v-pdf'); renderBits(); layout(false); }
      syncInk();
    }).observe(body, { attributes: true, attributeFilter: ['class'] });

    /* ================================================================ the deck: tabs and panes */
    function meta(id) {
      if (id === 'guide') return { icon: '📘', name: 'Guide', full: 'Guide (teacher wording)' };
      if (id === 'support') return { icon: '🧩', name: 'Additional supports', full: 'Additional supports (No-pencil, ELL, SPED / Tier 2, visual / concrete, if stuck)' };
      if (id === 'contents') return { icon: '☰', name: 'Contents', full: 'Contents (parts and problems)' };
      const w = W[kOf(id)], t = w && TOOLS[w.k];
      const full = w ? ((w.el.querySelector('.ph .pt') || {}).textContent || (t ? t[0] : w.k)).trim() : id;
      const lab = t ? t[0] : full, m = lab.match(/^([^\sA-Za-z0-9(]+)\s*(.*)$/);
      return { icon: m ? m[1] : '🧰', name: (m ? m[2] : lab).replace(/\s*\(.*\)$/, '').trim() || full, full };
    }
    const iconOf = k => { const t = TOOLS[k], m = t && t[0].match(/^([^\sA-Za-z0-9(]+)/); return m ? m[1] : '🧰'; };
    const nameOf = k => { const t = TOOLS[k]; return t ? t[0].replace(/^[^\sA-Za-z0-9(]+\s*/, '').trim() : k; };
    function pane(id, make = true) {
      let p = $$('.appane', deckBody).find(x => x.dataset.id === id);
      if (!p && make) {
        p = h('div', 'appane'); p.dataset.id = id; p.setAttribute('role', 'tabpanel');
        if (isTool(id)) p.innerHTML = '<div class="appane-tool ap-host"></div>';
        else if (id !== 'guide') { p.innerHTML = `<div class="apdoc" id="${id === 'support' ? 'apSupport' : 'apContents'}"><div class="doc"></div></div>`; }
        deckBody.insertBefore(p, $('#apOut'));
      }
      return p;
    }
    const tabEl = id => $$('.ap-tab', tabsEl).find(e => e.dataset.id === id && !e.classList.contains('closing'));
    function makeTab(id) {
      const m = meta(id), pin = PINNED.includes(id);
      const el = h('div', 'ap-tab' + (pin ? ' pinned' : ''), `<span class="ti" aria-hidden="true">${ic(id === 'guide' ? 'guide' : id === 'support' ? 'support' : id === 'contents' ? 'list' : toolIc(W[kOf(id)] ? W[kOf(id)].k : id, m.name))}</span><span class="tn">${esc(m.name)}</span><span class="tst" title="Tap to send it back out">↗</span>` +
        (isTool(id) ? '<button class="tpl" data-pl="1" type="button">⤢</button>' : '') + (pin ? '' : `<button class="tx" type="button" aria-label="Close ${esc(m.name)}" title="Close">✕</button>`));
      el.dataset.id = id; el.setAttribute('role', 'tab'); el.tabIndex = 0;
      return el;
    }
    function order() { S.tabs.sort((a, b) => (PINNED.includes(b.id) ? 1 : 0) - (PINNED.includes(a.id) ? 1 : 0) || (PINNED.includes(a.id) ? PINNED.indexOf(a.id) - PINNED.indexOf(b.id) : 0)); }
    // a tool that is out (on the stage, floating, on the problem) is seen there: its tab is a shadow, and the deck shows
    // the guide (tap the shadow tab to bring the tool in)
    function fixActive() {
      if (!tab(S.active) || tabOut(S.active)) S.active = 'guide';
      if (S.two && (S.two === S.active || !tab(S.two) || tabOut(S.two))) S.two = pickTwo();
    }
    // the second tab: the one shown before, else a tool tab, else a pinned tab
    function pickTwo() {
      const okT = id => id && id !== S.active && tab(id) && !tabOut(id);
      if (okT(S.prev)) return S.prev;
      const t = S.tabs.find(x => isTool(x.id) && okT(x.id)) || S.tabs.find(x => okT(x.id));
      return t ? t.id : null;
    }
    function setTwo(on) {
      const was = !!S.two;
      S.two = on ? (S.two || pickTwo()) : null;
      if (S.two && folded()) unfold();
      render(); schedule(); save();
      if (!!S.two !== was) toast(S.two ? `Two tabs: ${meta(S.active).name} and ${meta(S.two).name}. Tap a tab to change the first one; ⊟ for one tab again.` : 'One tab again.');
      setTimeout(fitHosted, DUR + 60);
    }
    A.setTwo = setTwo;
    function render() {
      order(); fixActive();
      const live = new Map($$('.ap-tab', tabsEl).filter(e => !e.classList.contains('closing')).map(e => [e.dataset.id, e]));
      S.tabs.forEach(t => {
        let el = live.get(t.id);
        if (!el) { el = makeTab(t.id); el.classList.add('new'); requestAnimationFrame(() => requestAnimationFrame(() => el.classList.remove('new'))); }
        (PINNED.includes(t.id) ? pinsEl : scrollEl).appendChild(el);
        const m = meta(t.id), on = t.id === S.active, w = isTool(t.id) ? W[kOf(t.id)] : null, out = !!w && isOut(w);
        $('.tn', el).textContent = m.name;
        el.classList.toggle('on', on); el.classList.toggle('second', !!S.two && t.id === S.two); el.classList.toggle('shadow', out); el.classList.toggle('tucked', !!w && !out && !!w.tucked); el.classList.toggle('upd', !!(w && w.upd));
        el.setAttribute('aria-selected', on ? 'true' : 'false');
        el.title = out ? `${m.full}: ${whereName(w)}. Tap to bring it into the tab` : w && w.tucked ? `${m.full}: tap to send it back out` : m.full;
        const pl = $('.tpl', el);
        if (pl) { const st = !!w && w.where === 'stage'; pl.hidden = !on || (w && (w.where === 'float' || w.where === 'overlay'));
          pl.textContent = st ? '⤡' : '⤢'; pl.title = st ? 'Back into its tab' : `Bigger: ${catPlace(w.k) === 'overlay' ? 'on the problem' : EDGE_NAME[edgeOf(w.k)]}`; pl.setAttribute('aria-label', pl.title); }
      });
      const act = tab(S.active), actOut = act && tabOut(act.id);
      $$('.appane', deckBody).forEach(p => { const a = p.dataset.id === S.active && !actOut, b = !!S.two && p.dataset.id === S.two;
        p.classList.toggle('on', a || b); p.classList.toggle('p1', a && !!S.two); p.classList.toggle('p2', b); });
      deckBody.classList.toggle('two', !!S.two && !actOut); deckBody.classList.toggle('stack', !!S.two && !twoSide());

      const note = $('#apOut'); note.classList.toggle('on', !!actOut);
      if (actOut) { const m = meta(act.id); $('.on-t', note).innerHTML = `<b>${esc(m.icon)} ${esc(m.full)}</b> is ${esc(whereName(W[kOf(act.id)]))}.`; }
      deck.classList.toggle('collapsed', folded());
      $$('[data-tidy]').forEach(b => { b.hidden = !Object.values(W).some(isOut); });      // Tidy shows when a tool is out of its tab
      $('#apCollapse').title = folded() ? 'Open the deck' : 'Fold the deck to a thin rail'; $('#apCollapse').setAttribute('aria-label', $('#apCollapse').title);
      $$('[data-open]').forEach(b => b.classList.toggle('primary', S.active === b.dataset.open && !folded()));
      Object.values(W).forEach(chromeBtns); supName(); supBadge(hostNote());
      requestAnimationFrame(overflow);
    }
    function overflow() {
      const r = scrollEl.getBoundingClientRect();
      const hidden = folded() ? 0 : $$('.ap-tab:not(.closing)', scrollEl).filter(e => { const b = e.getBoundingClientRect(); return b.right > r.right + 2 || b.left < r.left - 2; }).length;
      $('#apLesson').dataset.more = hidden ? '+' + hidden : '';
      scrollEl.classList.toggle('more-r', !folded() && scrollEl.scrollLeft + scrollEl.clientWidth < scrollEl.scrollWidth - 2);
    }
    scrollEl.addEventListener('scroll', overflow);
    function activate(id, o = {}) {
      const t = tab(id); if (!t) return;
      if (S.two && id === S.two) S.two = S.active;            // two tabs: the second one swaps with the first
      if (id !== S.active) S.prev = S.active;
      S.active = id;
      if (isTool(id)) { const w = W[kOf(id)]; if (w) { w.upd = false; w.used = Date.now(); } }
      if (folded() && o.expand !== false) { unfold(); schedule(); }
      render(); save();
      if (id === 'support') renderSupport(); if (id === 'contents') renderContents();
      if (isTool(id)) setTimeout(fitHosted, 30);
      setTimeout(() => { const el = tabEl(id); if (el && el.parentNode === scrollEl) el.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'smooth' }); }, 30);
    }
    function tapTab(id) {
      const w = isTool(id) ? W[kOf(id)] : null;
      if (w && isOut(w)) bringIn(w.id);
      else if (w && w.tucked && S.active === id) sendOut(w.id);
      else if (w && w.tucked) { activate(id); sendOut(w.id); }
      else activate(id);
    }
    A.tapTab = tapTab; A.activate = activate;
    PINNED.forEach(id => { S.tabs.push({ id }); pane(id); });
    // the one guide moves into its tab, and stays open
    const gPane = pane('guide'); const guide = $('#guide'); gPane.appendChild(guide);
    body.classList.remove('gpos-top', 'gpos-bottom'); body.classList.add('gpos-side');
    if (!P.guideOpen()) P.guide(true);

    /* ---------------- Support: the visual / concrete card of the problem in focus, and its tools */
    function hostNote() {
      const th = $('#guideBody .gthis'); if (!th) return null;
      return $('.gq.gpick', th) || (th.querySelectorAll('.gq').length > 1 ? null : th);
    }
    function curLabel() {
      const cp = P.currentProblem();
      if (cp && cp.label) return cp.label;
      const part = (NAV.toc || []).find(p => p.slides.includes(N.cur()));
      return part ? part.title : (N.cur() === 0 ? 'Title' : 'Slide ' + (N.cur() + 1));
    }
    const PCOL = { 'Warm-up': '#A4500E', Check: '#5B3F86', Learn: '#17706A', 'I Do': '#1F5FA8', 'We Do': '#2B6E2F', 'You Do': '#7A5A0B', Exit: '#A93226', XP: '#7E3480' };
    function partColor() {
      if (view === 'slides') { const part = (NAV.toc || []).find(p => p.slides.includes(N.cur())); return (part && PCOL[part.sec]) || '#38506B'; }
      const q = N.sheetQ(), part = q && (NAV.toc || []).find(p => p.items.some(it => it.sheet === q) || (q.q && p.pfx === q.q.split('-')[0]));
      return (part && PCOL[part.sec]) || '#38506B';
    }
    function swap(el) { el.classList.add('swap'); requestAnimationFrame(() => requestAnimationFrame(() => el.classList.remove('swap'))); }
    let supKey = '';
    // Additional supports (Tim, 28 Nov): the Guide tab is Teach; this tab holds the SAME problem's supports, in order
    // ✋ No-pencil way, ELL, SPED / Tier 2, Visual / concrete (the support card, its tools), If stuck. nav.js puts them in
    // the problem's .gsplit section (hidden in the A+ guide); a chip of the guide's strip opens this tab at that item.
    function supItems(host) {
      if (!host) return [];
      const body = $('.gsplit .gsup-body', host);
      const items = body ? [...body.children].filter(x => x.matches('.gsi')) : [];
      const late = [...host.querySelectorAll('.gnopencil')].filter(x => !x.closest('.gsplit'));   // a No-pencil way added after the guide was drawn
      if (late.length && !items.some(x => x.dataset.si === 'np')) { const d = h('div', 'gsi gsi-np', '<div class="gsih">✋ No-pencil way</div>'); d.dataset.si = 'np';
        late.forEach(n => d.appendChild(n.cloneNode(true))); items.unshift(d); }
      if (!body) { const sup = [...host.querySelectorAll('details.gsupport')][0];
        if (sup) { const d = h('div', 'gsi gsi-cv', '<div class="gsih">🧩 Visual / concrete</div>'); d.dataset.si = 'cv'; d.appendChild(sup.cloneNode(true)); items.push(d); } }
      return items;
    }
    function supCount(host) { const n = host && +host.dataset.sups; return n || (host ? $$('.gss-c', host).length : 0) || (supItems(host).length); }
    function supBadge(host) {
      const t = tabEl('support'); if (!t) return;
      const n = host ? supCount(host) : 0;
      let b = $('.tbadge', t); if (!b) { b = h('span', 'tbadge'); b.setAttribute('aria-hidden', 'true'); t.appendChild(b); }
      b.textContent = n || ''; b.hidden = !n; t.classList.toggle('has-sup', !!n);
      t.setAttribute('aria-label', 'Additional supports' + (n ? `: ${n} for this problem` : ''));
    }
    function renderSupport(force) {
      const p = pane('support', false), doc = p && $('.doc', p); if (!doc) return;
      const host = hostNote(), items = supItems(host);
      supBadge(host);
      const lab = curLabel(), key = lab + '|' + items.map(x => x.dataset.si + x.innerHTML.length).join(',') + '|' + view;
      if (key === supKey && !force) return; supKey = key;
      let html = `<div class="ap-gtop"><span class="ap-pp" style="background:${partColor()}">${esc(lab)}</span><span class="ap-stu">Additional supports</span></div>`;
      if (!items.length) html += `<p class="ap-none">${host ? 'This problem has no additional supports yet.' : 'Focus a problem (tap it, or ◀ ▶) to see its additional supports.'}</p>`;
      else html += '<div class="ap-sups"></div>';
      html += '<p class="ap-key">Tools open where they work best: in a tab, as a band or a split of the stage, or on the problem. ⤢ makes a tool bigger, ⤡ puts it back in its tab. Drag a tool\'s title bar to an edge of the stage to dock it there. While a tool is out, tap its tab to bring it in, and again to send it back out.</p>';
      doc.innerHTML = html;
      const box = $('.ap-sups', doc);
      items.forEach(it => {
        const c = it.cloneNode(true);
        const card = $('details.gsupport', c);
        if (card) {                                   // the support card: its parts, open, with live tool buttons (.ap-sup)
          const s = h('div', 'ap-sup'), sm = card.querySelector('summary'); if (sm) sm.remove();
          s.innerHTML = card.innerHTML; card.replaceWith(s);
          s.querySelectorAll('.gstool').forEach(el => { try { P.bestFill(el); } catch (e) { } });
          s.querySelectorAll('.gtools').forEach(gt => { let list = []; try { list = JSON.parse(gt.dataset.tools || '[]'); } catch (e) { }
            gt.innerHTML = '<span class="gtl">Tools:</span>'; list.forEach(cfg => { const t = TOOLS[cfg.k], b = h('button', 'gtb'); b.type = 'button'; b.textContent = cfg.label || (t ? t[0] : cfg.k);
              if (t) b.onclick = () => openTool(cfg); else { b.disabled = true; b.title = 'Coming soon'; } gt.appendChild(b); }); });
        }
        box.appendChild(c);
      });
      swap(p.querySelector('.apdoc'));
    }
    // a chip of the guide's "Additional supports" strip (or the ✋ chip on the best-tools row): this tab, at that support
    A.supports = (k, host) => {
      const qs = $$('#guideBody .gthis .gq');
      if (host && host.matches('.gq') && !host.classList.contains('gpick') && view === 'slides' && qs.includes(host)) N.go(N.cur(), qs.indexOf(host));
      activate('support'); renderSupport(true);
      const doc = $('#apSupport .doc'), t = doc && k && NAV.supportTarget ? NAV.supportTarget(doc, k) : null;
      if (t) { t.scrollIntoView({ block: 'start', behavior: 'smooth' }); t.classList.add('gsi-flash'); setTimeout(() => t.classList.remove('gsi-flash'), 1200); }
    };
    // the tab's name: "Additional supports", "Supports" when the deck is narrow
    function supName() { const t = tabEl('support'), tn = t && $('.tn', t); if (!tn) return;
      tn.textContent = 'Additional supports';
      if (folded() || deck.getBoundingClientRect().width < 420 || tn.scrollWidth > tn.clientWidth + 1) tn.textContent = 'Supports'; }
    if (window.ResizeObserver) new ResizeObserver(() => supName()).observe(deck);
    /* ---------------- Contents: every part and problem; a tap goes there in the current view */
    function renderContents() {
      const p = pane('contents', false), doc = p && $('.doc', p); if (!doc) return;
      const v = { slides: 'the slides', sheet: 'the student sheet', pdf: 'the PDF' }[view];
      const cp = P.currentProblem(), q = N.sheetQ(), cur = N.cur();
      let html = `<p class="ct-hint">Tap a problem to go to it on ${v}.</p>`;
      (NAV.toc || []).forEach((pt, pi) => {
        html += `<div class="ct-part"><span class="ap-pp" style="background:${PCOL[pt.sec] || '#38506B'}">${esc(pt.title)}</span></div>`;
        const items = pt.items.length ? pt.items : [{ label: pt.title, slide: pt.slide, sheet: pt.sheet, whole: true }];
        items.forEach((it, ii) => {
          const on = view === 'slides' ? it.slide === cur && (it.pick == null || it.pick === P.pick()) : !!(q && it.sheet === q);
          const pg = it.sheet ? ` · p. ${it.sheet.p + 1}` : '';
          const ok = view === 'slides' ? it.slide != null : (pt.xp ? !!L.extra : !!it.sheet);
          html += `<button class="ct-p${on ? ' on' : ''}" data-cp="${pi}" data-ci="${it.whole ? '' : ii}" ${ok ? '' : 'disabled'}><span>${esc(it.label)}</span><span class="ct-w">${it.slide != null ? 'slide ' + (it.slide + 1) : ''}${pg}</span></button>`;
        });
      });
      doc.innerHTML = html;
    }
    deckBody.addEventListener('click', e => {
      const b = e.target.closest('[data-cp]'); if (!b) return;
      const pt = (NAV.toc || [])[+b.dataset.cp]; if (!pt) return;
      const it = b.dataset.ci === '' ? { slide: pt.slide, sheet: pt.sheet } : pt.items[+b.dataset.ci];
      goItem(pt, it);
    });
    function goItem(pt, it) {
      released = false;
      if (view === 'slides') { if (it.slide != null) N.go(it.slide, it.pick != null ? it.pick : -1); }
      else if (pt.xp) { if (L.extra) window.open(L.extra, '_blank', 'noopener'); }
      else if (it.sheet) sheetGo(it.sheet);
      setTimeout(renderBits, 40);
    }

    /* ================================================================ tools in the deck, on the stage, floating */
    const panelKey = p => p.dataset.tool || p.id.replace(/^p-/, '');
    function chromeBtns(w) {
      const grp = w.el.querySelector('.ph .pbtns') || w.el.querySelector('.ph > span:last-child'); if (!grp) return;
      let pl = grp.querySelector('.ap-pl'), fl = grp.querySelector('.ap-fl');
      if (!pl) {
        pl = h('button', 'ap-pl'); pl.type = 'button';
        pl.addEventListener('click', e => { e.stopPropagation(); togglePlace(w.id); });
        fl = h('button', 'ap-fl'); fl.type = 'button';
        fl.addEventListener('click', e => { e.stopPropagation(); if (w.where === 'float' || w.where === 'overlay') toTab(w.id); else popOut(w.id); });
        ['pointerdown'].forEach(t => { pl.addEventListener(t, e => e.stopPropagation()); fl.addEventListener(t, e => e.stopPropagation()); });
        const x = grp.querySelector('.x'); grp.insertBefore(fl, x); grp.insertBefore(pl, fl);
      }
      const st = w.where === 'stage' || w.where === 'overlay';
      pl.textContent = st ? '⤡' : '⤢'; pl.title = st ? 'Back into its tab' : `Bigger: ${catPlace(w.k) === 'overlay' ? 'on the problem' : EDGE_NAME[edgeOf(w.k)]}`; pl.setAttribute('aria-label', pl.title);
      pl.hidden = w.where === 'float';
      fl.textContent = w.where === 'float' ? '⇲' : '⇱'; fl.title = w.where === 'float' ? 'Put it back in its tab' : 'Float this tool (or drag its title bar to an edge)'; fl.setAttribute('aria-label', fl.title);
    }
    function hostOf(w) {
      if (w.where === 'tab') return $('.appane-tool', pane('tool:' + w.id));
      if (w.where === 'stage') return stIn;
      return body;
    }
    function mount(w, o = {}) {
      const el = w.el, from = o.from || rect(el);
      const host = hostOf(w);
      el.classList.toggle('ap-ovl', w.where === 'overlay');
      turnable(w);
      if (w.where === 'tab' || w.where === 'stage') {
        el.dataset.docked = '1';
        if (el.parentNode !== host) host.appendChild(el);
        el.style.left = el.style.top = ''; el.style.maxWidth = el.style.maxHeight = '';
      } else {
        delete el.dataset.docked;
        if (el.parentNode !== body) body.appendChild(el);
        const pb = el.querySelector('.pb2'); if (pb) pb.style.maxHeight = '';
        if (w.where === 'float') {
          const r = LS.get('float:' + w.k, null) || o.at || defaultFloat(el);
          el.style.left = Math.round(r.x) + 'px'; el.style.top = Math.round(r.y) + 'px';
          if (r.z && el._setZ && !el._tk) el._setZ(r.z);
          // a kit tool: the size it had floating, else a window beside the problem at the height its picture needs
          if (el._tk) { const A0 = A.area(), sw = r.w > 200 && r.h > 160;
            el.style.width = Math.round(sw ? r.w : Math.min(el.offsetWidth || 860, Math.max(480, (A0.r - A0.l) * 0.55))) + 'px'; if (sw) el.style.height = Math.round(r.h) + 'px'; }
          if (el._fit) el._fit(true);
          if (el._tk && !(r.w > 200 && r.h > 160) && el._wyFit) el._wyFit();
        } else placeOverlay(w);
      }
      if (o.fly !== false) requestAnimationFrame(() => fly(el, from));
    }
    function defaultFloat(el) {
      const m = mainR(), r = el.getBoundingClientRect(), w = Math.min(r.width || 480, innerWidth * 0.4), hh = Math.min(r.height || 360, m.h * 0.7);
      return { x: Math.max(8, innerWidth - deckW() - w - 24), y: m.y + m.h - hh - 16 - penOff };
    }
    // overlay: the tool lies on the problem (see-through), centred on it
    function placeOverlay(w) {
      const el = w.el; if (!el.isConnected) return;
      const pr = problemScreenRect(), r = el.getBoundingClientRect();
      const mem = LS.get('ovl:' + w.k, null);
      const x = mem ? pr.x + mem.fx * pr.w : pr.x + (pr.w - r.width) / 2, y = mem ? pr.y + mem.fy * pr.h : pr.y + pr.h * 0.55 - r.height / 2;
      el.style.left = Math.round(Math.max(4, Math.min(innerWidth - r.width - 4, x))) + 'px';
      el.style.top = Math.round(Math.max(HDR + 4, Math.min(innerHeight - BAR - r.height - 4, y))) + 'px';
    }
    function problemScreenRect() {
      if (view === 'slides') {
        const ps = P.probs(), k = P.pick(), el = P.popOpen() ? $('#ydpop') : !released && ps.length > 1 && k >= 0 ? ps[k] : stage;
        const r = el.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height };
      }
      const f = view === 'pdf' ? $('.apfocus', pdfCam) : $('.sfocus', sheetCam);
      if (f && f.getBoundingClientRect().width) { const r = f.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }
      const C = camFor(view), t = C.target(), o = (view === 'pdf' ? pdfEl : sheetEl).getBoundingClientRect(), cr = C.content.getBoundingClientRect(), z = cr.width / 794 || 1;
      return t ? { x: cr.left + t.x * z, y: cr.top + t.y * z, w: t.w * z, h: t.h * z } : { x: o.left, y: o.top, w: o.width, h: o.height };
    }
    A.problemRect = problemScreenRect;
    const rect = el => { const r = el && el.getBoundingClientRect(); return r && r.width ? { left: r.left, top: r.top, width: r.width, height: r.height } : null; };
    function fly(el, from) {
      if (!from || !DUR || !el || !el.isConnected) return;
      const to = el.getBoundingClientRect(); if (!to.width || !from.width) return;
      const dx = from.left - to.left, dy = from.top - to.top; if (Math.abs(dx) + Math.abs(dy) < 4 && Math.abs(from.width - to.width) < 4) return;
      el.classList.remove('ap-fly'); el.style.transformOrigin = '0 0';
      el.style.setProperty('transform', `translate(${dx}px,${dy}px) scale(${from.width / to.width},${from.height / to.height})`, 'important');
      void el.offsetWidth;
      el.classList.add('ap-fly'); el.style.removeProperty('transform');
      // a keep-on-screen check during the flight measures the moving (transformed) box and may nudge the window: put a
      // floating window back where it was placed, if that place is on screen
      const L0 = el.style.left, T0 = el.style.top;
      clearTimeout(el._apfly); el._apfly = setTimeout(() => { el.classList.remove('ap-fly'); el.style.transformOrigin = '';
        if (L0 && el.parentNode === body && (el.style.left !== L0 || el.style.top !== T0) && parseFloat(L0) >= 0 && parseFloat(L0) + el.offsetWidth <= innerWidth && parseFloat(T0) + el.offsetHeight <= innerHeight - BAR) { el.style.left = L0; el.style.top = T0; } }, DUR + 40);
    }
    // fit each hosted tool to its box: the whole tool shows, the main controls at the top, no scroll if it can be helped
    function fitTool(w) {
      const el = w.el; if (!el.isConnected || !el._setZ || (w.where !== 'tab' && w.where !== 'stage')) return;
      if (el._tk) return;                   // a kit tool is never scaled: it is redrawn to its box (tk.js, its ResizeObserver)
      const pb = el.querySelector('.pb2'); if (!pb || pb.style.display === 'none') return;
      if (w.where === 'tab' && !el.closest('.appane.on')) return;
      const auto = w.zoomUser == null;
      if (!auto) return;
      const measure = () => {
        const br = pb.getBoundingClientRect(); if (!br.width || !br.height) return null;
        let right = 0, bottom = 0;
        [...pb.children].forEach(c => { const r = c.getBoundingClientRect(); if (r.width || r.height) { right = Math.max(right, r.right); bottom = Math.max(bottom, r.bottom); } });
        return { cw: Math.max(1, right - br.left) + 4, ch: Math.max(1, bottom - br.top + pb.scrollTop) + 4, aw: br.width - 14, ah: br.height - 14 };
      };
      for (let i = 0; i < 3; i++) {
        const m = measure(); if (!m) return;
        const k = Math.min(m.aw / m.cw, m.ah / m.ch);
        if (Math.abs(k - 1) < 0.03) break;
        const z0 = el._getZ(), z = Math.max(0.45, Math.min(2.2, z0 * k));
        if (Math.abs(z - z0) < 0.01) break;
        el._setZ(z);
        const m2 = measure(); if (!m2) return;
        // a tool that grows with its box (it fills the width) does not get smaller on screen: keep the zoom it had
        if (k < 1 && m2.ch > m.ch * (1 - (1 - z / z0) * 0.5)) { el._setZ(z0); break; }
      }
    }
    let fitQ = 0;
    function fitHosted() { cancelAnimationFrame(fitQ); fitQ = requestAnimationFrame(() => Object.values(W).forEach(fitTool)); }
    // a tool window appeared (opened from a best tool, the support card, the toolbox, or re-opened with new numbers)
    function adopt(el) {
      if (!el.classList.contains('panel') || !el.id) return;
      const id = el.id, k = panelKey(el);
      let w = W[id];
      const fresh = !w;
      if (w && w.el === el) return;
      if (w) { w.el = el; }
      else {
        let where = prefOf(k);
        w = W[id] = { id, k, el, where, tucked: false, used: Date.now(), upd: false, zoomUser: null };
        if (!tab('tool:' + id)) S.tabs.push({ id: 'tool:' + id });
        pane('tool:' + id);
      }
      if (w.where === 'stage') { const prev = S.stage; if (prev && prev !== id && W[prev] && W[prev].where === 'stage') { W[prev].where = 'tab'; W[prev].tucked = true; LS.set('out:' + W[prev].k, { kind: 'stage', edge: edgeOf(W[prev].k) }); mount(W[prev], { fly: false }); } S.stage = id; }
      // a zoom chosen with A+ / A- is kept
      el.querySelectorAll('.ph .zm, .ph .zp').forEach(b => b.addEventListener('click', () => { w.zoomUser = el._getZ ? el._getZ() : 1; }));
      el.querySelector('.ph .x') && el.querySelector('.ph .x').addEventListener('click', () => setTimeout(reconcile, 0));
      mount(w, { fly: fresh && !restoring });
      chromeBtns(w);
      if (fresh) capTools(id);
      // opened again with a problem's numbers while it was tucked in its tab: back out to its place
      if (!fresh && !restoring && !quiet && w.where === 'tab' && w.tucked) { sendOut(id); schedule(); save(); return; }
      if (!quiet && !restoring) {
        if (w.where === 'tab') activate('tool:' + id);
        else { if (S.active === 'tool:' + id) S.active = 'guide'; render(); el.classList.remove('ap-pulse'); void el.offsetWidth; el.classList.add('ap-pulse'); }
      } else render();
      if (!fresh && quiet) noteUpdated(w);
      schedule(); save();
      setTimeout(fitHosted, 60); setTimeout(fitHosted, 260);
    }
    function noteUpdated(w) { if (S.active !== 'tool:' + w.id && w.where === 'tab') { w.upd = true; render(); } }
    // closed panels drop their tab
    function reconcile() {
      let ch = false;
      Object.keys(W).forEach(id => {
        const w = W[id]; if (w.el.isConnected) return;
        const now = document.getElementById(id);
        if (now && now !== w.el) { adopt(now); return; }
        delete W[id]; if (S.stage === id) S.stage = null;
        const i = S.tabs.findIndex(t => t.id === 'tool:' + id); if (i >= 0) S.tabs.splice(i, 1);
        const p = pane('tool:' + id, false); if (p) p.remove();
        const te = tabEl('tool:' + id); if (te) { te.classList.add('closing'); setTimeout(() => te.remove(), 220); }
        if (S.active === 'tool:' + id) S.active = 'guide';
        ch = true;
      });
      if (ch) { render(); schedule(); save(); }
    }
    new MutationObserver(recs => {
      let rem = false;
      recs.forEach(r => {
        [...r.addedNodes].forEach(n => { if (n.nodeType === 1 && n.classList.contains('panel')) adopt(n); });
        [...r.removedNodes].forEach(n => { if (n.nodeType === 1 && (n.classList.contains('panel') || (n.querySelector && n.querySelector('.panel')))) rem = true; });
      });
      if (rem) Promise.resolve().then(reconcile);
    }).observe(body, { childList: true, subtree: true });
    function capTools(keep) {
      const tools = S.tabs.filter(t => isTool(t.id));
      if (tools.length <= MAX_TOOLS) return;
      const lru = tools.map(t => W[kOf(t.id)]).filter(w => w && w.id !== keep).sort((a, b) => (a.used || 0) - (b.used || 0))[0];
      if (!lru) return;
      const nm = meta('tool:' + lru.id).full;
      lru.el.remove(); reconcile();
      toast(`${nm} closed (5 tools at most). Reopen it from ★ or 🧰.`);
    }
    function toStage(id, edge, o = {}) {
      const w = W[id]; if (!w) return;
      const from = o.from || rect(w.el);
      if (catPlace(w.k) === 'overlay' && !edge) { w.where = 'overlay'; LS.set('place:' + w.k, 'overlay'); }
      else {
        if (edge) LS.set('edge:' + w.k, edge);
        LS.set('place:' + w.k, 'stage');
        const prev = S.stage;
        if (prev && prev !== id && W[prev] && W[prev].where === 'stage') { W[prev].where = 'tab'; W[prev].tucked = true; LS.set('out:' + W[prev].k, { kind: 'stage', edge: edgeOf(W[prev].k) }); mount(W[prev]); }
        w.where = 'stage'; S.stage = id;
      }
      w.tucked = false; w.used = Date.now(); if (S.active === 'tool:' + id) S.active = 'guide';   // it is on the stage now: the deck shows the guide again
      mount(w, { from }); render(); schedule(); save();
      setTimeout(fitHosted, DUR + 60);
    }
    function toTab(id) {
      const w = W[id]; if (!w) return;
      const from = rect(w.el);
      if (w.where === 'float') saveFloat(w);
      LS.set('place:' + w.k, 'tab'); LS.set('out:' + w.k, null);
      if (S.stage === id) S.stage = null;
      w.where = 'tab'; w.tucked = false; S.active = 'tool:' + id;
      render(); mount(w, { from }); schedule(); save();
      setTimeout(fitHosted, 40);
    }
    function togglePlace(id) { const w = W[id]; if (!w) return; if (w.where === 'stage' || w.where === 'overlay') toTab(id); else toStage(id); }
    function popOut(id, at) {
      const w = W[id]; if (!w) return;
      const from = rect(w.el);
      if (S.stage === id) S.stage = null;
      w.where = 'float'; w.tucked = false; LS.set('place:' + w.k, 'float');
      mount(w, { from, at: at ? { x: at.x - 160, y: at.y - 24 } : null });
      if (at) { w.el.style.left = Math.round(Math.max(4, at.x - 160)) + 'px'; w.el.style.top = Math.round(Math.max(HDR + 4, at.y - 24)) + 'px'; if (w.el._fit) w.el._fit(); saveFloat(w); }
      render(); schedule(); save();
    }
    function saveFloat(w) { const r = w.el.getBoundingClientRect(); if (r.width) LS.set('float:' + w.k, Object.assign({ x: r.left, y: r.top, z: w.el._getZ ? w.el._getZ() : 1 }, w.el._tk ? { w: r.width, h: r.height } : {})); }
    // an overlay tool (ruler, protractor, angle) lies on the problem and turns: drag the round ⟳ handle (it snaps to
    // 5°, and to 0 / 90 / 180 / 270 near them); a double tap sets it straight again. Remembered per tool. The tool turns,
    // its title bar stays level (it can still be moved and closed).
    const ROT_SNAP = 5;
    function turnable(w) {
      const el = w.el, on = w.where === 'overlay', tb = el.querySelector(':scope > .pb2') || el;
      let hd = el.querySelector(':scope > .ap-rot');
      if (!on) { tb.style.rotate = ''; return; }
      tb.style.rotate = (LS.get('rot:' + w.k, 0) || 0) + 'deg';
      if (hd) return;
      hd = h('b', 'ap-rot', '⟳'); hd.title = 'Turn: drag round. Double tap: straight again'; hd.setAttribute('aria-label', 'Turn the tool'); hd.setAttribute('role', 'button');
      el.appendChild(hd);
      let d = null;
      const ang = e => { const r = tb.getBoundingClientRect(); return Math.atan2(e.clientY - (r.top + r.height / 2), e.clientX - (r.left + r.width / 2)) * 180 / Math.PI; };
      hd.addEventListener('pointerdown', e => { e.stopPropagation(); e.preventDefault(); hd.setPointerCapture(e.pointerId); d = { a0: ang(e), r0: parseFloat(tb.style.rotate) || 0 }; el.classList.add('ap-turning'); });
      hd.addEventListener('pointermove', e => {
        if (!d) return; e.stopPropagation();
        let r = d.r0 + ang(e) - d.a0; r = ((r % 360) + 540) % 360 - 180;
        const q = Math.round(r / 90) * 90; r = Math.abs(r - q) < 4 ? q : Math.round(r / ROT_SNAP) * ROT_SNAP;
        tb.style.rotate = (r === -180 ? 180 : r) + 'deg';
      });
      const up = () => { if (!d) return; d = null; el.classList.remove('ap-turning'); const W0 = Object.values(W).find(x => x.el === el); if (W0) LS.set('rot:' + W0.k, parseFloat(tb.style.rotate) || 0); };
      hd.addEventListener('pointerup', up); hd.addEventListener('pointercancel', up);
      hd.addEventListener('dblclick', e => { e.stopPropagation(); tb.style.rotate = '0deg'; const W0 = Object.values(W).find(x => x.el === el); if (W0) LS.set('rot:' + W0.k, 0); });
    }
    // a shadow tab, 1st tap: the tool comes back into its tab (its numbers kept); its outside place is remembered
    function bringIn(id, o = {}) {
      const w = W[id]; if (!w || !isOut(w)) return;
      const from = rect(w.el);
      if (w.where === 'float') { saveFloat(w); LS.set('out:' + w.k, { kind: 'float' }); }
      else if (w.where === 'overlay') LS.set('out:' + w.k, { kind: 'overlay' });
      else LS.set('out:' + w.k, { kind: 'stage', edge: edgeOf(w.k) });
      if (S.stage === id) S.stage = null;
      w.where = 'tab'; w.tucked = true;
      if (!o.keep) S.active = 'tool:' + id;
      mount(w, { from, fly: !o.keep }); render(); schedule(); save();
      setTimeout(fitHosted, 40);
    }
    // 2nd tap: back out, to the same place and size
    function sendOut(id) {
      const w = W[id]; if (!w) return;
      const mem = LS.get('out:' + w.k, null), tr = rect(tabEl('tool:' + id));
      w.tucked = false;
      if (mem && mem.kind === 'float') { w.where = 'float'; mount(w, { from: tr }); }
      else if (mem && mem.kind === 'overlay') { w.where = 'overlay'; mount(w, { from: tr }); }
      else toStage(id, mem && mem.edge, { from: tr });
      render(); schedule(); save();
    }
    function tidy() {
      const out = Object.values(W).filter(isOut);
      out.forEach(w => bringIn(w.id, { keep: true }));
      if (out.length) toast(`Tidy: ${out.length} brought into the deck. Tap a tab with ↗ to put it back out.`);
    }
    A.toStage = toStage; A.toTab = toTab; A.popOut = popOut; A.bringIn = bringIn; A.sendOut = sendOut; A.tidy = tidy;
    $$('[data-tidy]').forEach(b => { b.onclick = tidy; });
    // the player asks the dock to let a docked window go (A+ / A-, the corner): in A+ the tool just gets bigger in its place
    if (DK) { DK.undock = () => { }; DK.reserve = () => 0; }
    // a title bar dragged: a tool in a tab or on the stage floats once the finger has moved 8 px (a tap does nothing);
    // while it moves, the drop zones show: the stage's edges (band / split) and the deck (its tab)
    let dragW = null, dropZone = null, hd = null;
    addEventListener('pointerdown', e => {
      const ph = e.target.closest && e.target.closest('.panel .ph');
      dragW = null; hd = null;
      if (!ph || e.target.closest('button') || e.button > 0) return;
      const w = W[ph.closest('.panel').id]; if (!w) return;
      dragW = w;
      if (w.where === 'tab' || w.where === 'stage') { e.stopPropagation(); e.preventDefault(); hd = { w, sx: e.clientX, sy: e.clientY, on: false, id: e.pointerId }; }
    }, true);
    addEventListener('pointermove', e => {
      if (hd && e.pointerId === hd.id) {
        const dx = e.clientX - hd.sx, dy = e.clientY - hd.sy;
        if (!hd.on) {
          if (Math.hypot(dx, dy) < THRESH) return;
          const el = hd.w.el, r = el.getBoundingClientRect();
          hd.on = true; hd.r = { x: r.left, y: r.top };
          if (S.stage === hd.w.id) S.stage = null;
          hd.w.where = 'float'; hd.w.tucked = false;
          delete el.dataset.docked; el.classList.remove('ap-ovl'); body.appendChild(el);
          el.style.left = Math.round(r.left) + 'px'; el.style.top = Math.round(r.top) + 'px'; el.style.zIndex = 60;
          el.classList.add('moving'); render(); schedule();
        }
        hd.w.el.style.left = Math.round(Math.max(-200, Math.min(innerWidth - 120, hd.r.x + dx))) + 'px';
        hd.w.el.style.top = Math.round(Math.max(HDR, Math.min(innerHeight - BAR - 40, hd.r.y + dy))) + 'px';
      }
      if (!dragW || !dragW.el.classList.contains('moving')) return;
      dropZone = zoneAt(e.clientX, e.clientY);
      showZones(true, dropZone, dragW);
    }, true);
    addEventListener('pointerup', () => {
      const w = dragW, z = dropZone, mine = hd; dragW = null; dropZone = null; hd = null; showZones(false);
      if (!w) return;
      if (mine) { if (!mine.on) return; w.el.classList.remove('moving'); if (w.el._fit) w.el._fit(); }
      setTimeout(() => {
        if (z === 'tab') toTab(w.id);
        else if (z) toStage(w.id, z);
        else if (w.where === 'float') { saveFloat(w); LS.set('place:' + w.k, 'float'); render(); schedule(); }
        else if (w.where === 'overlay') { const pr = problemScreenRect(), r = w.el.getBoundingClientRect(); LS.set('ovl:' + w.k, { fx: (r.left - pr.x) / pr.w, fy: (r.top - pr.y) / pr.h }); }
        save();
      }, 0);
    }, true);
    function zoneAt(x, y) {
      const m = mainR(), dl = innerWidth - deckW();
      if (y < m.y || y > m.y + m.h) return null;
      if (x >= dl) return 'tab';
      const l = camW(), d = { top: y - m.y, bottom: m.y + m.h - penOff - y, left: x - l, right: dl - x };
      const best = Object.entries(d).filter(([, v]) => v >= -40 && v < ZONE).sort((a, b) => a[1] - b[1])[0];
      return best ? best[0] : null;
    }
    function showZones(on, hot, w) {
      zonesEl.classList.toggle('on', !!on);
      if (!on) return;
      const m = mainR(), dw = deckW(), l = camW(), sw = m.w - dw - l, hh = m.h - penOff;
      const Z = { top: [l, 0, sw, ZONE], bottom: [l, hh - ZONE, sw, ZONE], left: [l, 0, ZONE, hh], right: [l + sw - ZONE, 0, ZONE, hh], tab: [m.w - dw, 0, dw, m.h] };
      $$('.zn', zonesEl).forEach(z => { const r = Z[z.dataset.z]; Object.assign(z.style, { left: r[0] + 'px', top: r[1] + 'px', width: r[2] + 'px', height: r[3] + 'px' }); z.classList.toggle('hot', z.dataset.z === hot); });
      const g = $('.zghost', zonesEl), b = hot && hot !== 'tab' && w ? stageBox(w.id, hot) : null;
      g.classList.toggle('on', !!b);
      if (b) Object.assign(g.style, { left: b.x + 'px', top: b.y - HDR + 'px', width: b.w + 'px', height: b.h + 'px' });
    }
    // the stage tool's divider: resize, remembered per tool (band and split apart)
    (function () {
      const edge = $('.st-edge', stHost); let d = null, raf = 0;
      edge.addEventListener('pointerdown', e => { const b = curBox(); if (!b) return; d = { b, sx: e.clientX, sy: e.clientY }; edge.setPointerCapture(e.pointerId); stHost.classList.add('resizing'); e.stopPropagation(); });
      edge.addEventListener('pointermove', e => {
        if (!d) return;
        const k = S.stage, w = W[k], b = d.b, m = mainR(), mh = m.h - penOff, sw = m.w - deckW() - camW();
        let v;
        if (b.e === 'bottom') v = (b.h - (e.clientY - d.sy)) / mh; else if (b.e === 'top') v = (b.h + (e.clientY - d.sy)) / mh;
        else if (b.e === 'right') v = (b.w - (e.clientX - d.sx)) / sw; else v = (b.w + (e.clientX - d.sx)) / sw;
        v = Math.max(0.15, Math.min(0.75, v));
        LS.set('size:' + w.k + ':' + (bandE(b.e) ? 'band' : 'split'), +v.toFixed(3));
        cancelAnimationFrame(raf); raf = requestAnimationFrame(() => layout(false));
      });
      const up = () => { if (!d) return; d = null; stHost.classList.remove('resizing'); layout(false); setTimeout(fitHosted, 30); };
      edge.addEventListener('pointerup', up); edge.addEventListener('pointercancel', up);
    })();
    /* ---------------- tab gestures: tap, drag to reorder, drag down to float */
    let td = null;
    tabsEl.addEventListener('pointerdown', e => {
      const el = e.target.closest('.ap-tab'); if (!el || e.target.closest('button') || e.button > 0) return;
      td = { el, id: el.dataset.id, sx: e.clientX, sy: e.clientY, moved: false, pop: false, zone: null };
      tabsEl.setPointerCapture(e.pointerId);
    });
    tabsEl.addEventListener('pointermove', e => {
      if (!td) return;
      const dx = e.clientX - td.sx, dy = e.clientY - td.sy;
      if (!td.moved && Math.hypot(dx, dy) < 10) return;
      td.moved = true; td.el.classList.add('dragging');
      const tb = $('#apTabbar').getBoundingClientRect(), tool = isTool(td.id) ? W[kOf(td.id)] : null;
      td.pop = !!tool && !isOut(tool) && (folded() ? e.clientX < tb.left - 60 : e.clientY > tb.bottom + 60);
      td.zone = td.pop ? zoneAt(e.clientX, e.clientY) : null; if (td.zone === 'tab') td.zone = null;
      td.el.classList.toggle('will-pop', td.pop);
      showZones(td.pop, td.zone, tool);
      if (td.pop) return;
      const pin = PINNED.includes(td.id); if (pin) return;
      const over = $$('.ap-tab:not(.closing)', scrollEl).find(x => { if (x === td.el) return false; const r = x.getBoundingClientRect(); return folded() ? e.clientY > r.top && e.clientY < r.bottom : e.clientX > r.left && e.clientX < r.right; });
      if (over) { const from = S.tabs.findIndex(x => x.id === td.id), to = S.tabs.findIndex(x => x.id === over.dataset.id); if (from >= 0 && to >= 0) { const [x] = S.tabs.splice(from, 1); S.tabs.splice(to, 0, x); render(); } }
    });
    function tabEnd(e, cancel) {
      if (!td) return; const d = td; td = null;
      d.el.classList.remove('dragging', 'will-pop'); showZones(false);
      if (cancel) return;
      if (!d.moved) { tapTab(d.id); return; }
      const w = isTool(d.id) ? W[kOf(d.id)] : null;
      if (w && d.zone) toStage(w.id, d.zone, { from: rect(d.el) });
      else if (w && d.pop) popOut(w.id, { x: e.clientX, y: e.clientY });
      else save();
    }
    tabsEl.addEventListener('pointerup', e => tabEnd(e, false));
    tabsEl.addEventListener('pointercancel', e => tabEnd(e, true));
    tabsEl.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      const id = b.closest('.ap-tab').dataset.id, w = isTool(id) ? W[kOf(id)] : null; if (!w) return;
      if (b.classList.contains('tx')) { w.el.remove(); reconcile(); }
      else if (b.dataset.pl) togglePlace(w.id);
    });
    tabsEl.addEventListener('keydown', e => {
      const el = e.target.closest('.ap-tab'); if (!el) return;
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.stopPropagation(); tapTab(el.dataset.id); }
      else if (e.key === 'Delete' && isTool(el.dataset.id)) { e.stopPropagation(); const w = W[kOf(el.dataset.id)]; if (w) { w.el.remove(); reconcile(); } }
    });
    $('#apOut').addEventListener('click', e => { if (e.target.closest('[data-bring]') && isTool(S.active)) bringIn(kOf(S.active)); });
    $$('[data-open]').forEach(b => { b.onclick = () => { if (S.active === b.dataset.open && !folded()) { S.collapsed = true; render(); schedule(); save(); } else activate(b.dataset.open); }; });
    // fold, resize, ▾ menu
    $('#apCollapse').onclick = () => { if (folded()) unfold(); else S.collapsed = true; lessonMenu(false); render(); schedule(); save(); };
    (function () {
      const edge = $('#apEdge'); let d = null, raf = 0;
      edge.addEventListener('pointerdown', e => { d = { sx: e.clientX, w0: deckW() }; if (folded()) { unfold(); S.width = RAIL + 300; d.w0 = RAIL; } edge.setPointerCapture(e.pointerId); deck.classList.add('resizing'); e.stopPropagation(); });
      edge.addEventListener('pointermove', e => { if (!d) return;
        if (twoSide()) S.width2 = Math.round(Math.max(720, Math.min(innerWidth - 560, d.w0 - (e.clientX - d.sx))));
        else S.width = Math.round(Math.max(280, Math.min(maxW(), d.w0 - (e.clientX - d.sx)))); cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { render(); layout(false); }); });
      const up = () => { if (!d) return; d = null; deck.classList.remove('resizing'); if (S.width < 330) { S.collapsed = true; S.width = null; } render(); layout(false); save(); setTimeout(fitHosted, 30); };
      edge.addEventListener('pointerup', up); edge.addEventListener('pointercancel', up);
    })();
    // Lesson ▾: This slide · Side deck (every open tab, Contents once) · Tools · Whole lesson; Settings and Feedback at the foot
    function lessonMenu(show) {
      const m = lmenu;
      if (show) {
        const row = (cmd, icon, label, key, extra = '') => `<button class="ap-mm" role="menuitem" data-cmd="${esc(cmd)}"${extra}>${ic(icon)}<span>${label}</span>${key ? `<kbd>${esc(key)}</kbd>` : ''}</button>`;
        const tabRow = t => { const mm = meta(t.id), w = isTool(t.id) ? W[kOf(t.id)] : null, st = w ? (isOut(w) ? whereName(w) : w.tucked ? 'in its tab, back out with a tap' : '') : ({ guide: 'teacher wording', support: 'ELL, SPED, visual / concrete', contents: 'parts and problems' })[t.id] || '';
          const icon = t.id === 'guide' ? 'guide' : t.id === 'support' ? 'support' : t.id === 'contents' ? 'list' : toolIc(w ? w.k : t.id, mm.full);
          const on = t.id === S.active && !folded();
          return `<button class="ap-mm${on ? ' sel' : ''}" role="menuitemradio" aria-checked="${on}" data-cmd="go:${esc(t.id)}">${ic(icon)}<span>${esc(PINNED.includes(t.id) ? mm.name : mm.full)}${st ? `<small>${esc(st)}</small>` : ''}</span>${on ? ic('check') : t.id === 'contents' ? '<kbd>C</kbd>' : t.id === 'guide' ? '<kbd>G</kbd>' : ''}</button>`; };
        const slides = view === 'slides', ans = $('#stage section.on .answer');
        let back = 'Lesson list (all grades)';
        try { if (localStorage.getItem('awsaj_pathway') === 'intervention') back = 'Back to the Intervention pathway'; } catch (e) { }
        m.innerHTML = `<div class="lm-c"><h6>This slide</h6>` +
          row('answer', ans && !ans.hidden ? 'hide' : 'eye', ans && !ans.hidden ? 'Hide the answer' : 'Answer on this slide', 'A', slides && ans ? '' : ' disabled') +
          row('notes', 'notes', 'Teacher notes', 'N') +
          ($('#xpBtn') && !$('#xpBtn').hidden ? row('extra', 'plus', 'Extra Practice', 'X') : '') +
          row('big', 'big', 'You Do problem big', 'Enter') +
          `<h6>Side deck</h6>` + S.tabs.map(tabRow).join('') + `</div><div class="lm-c"><h6>Tools</h6>` +
          row('tools', 'tools', 'Open a tool…') +
          `<button class="ap-mm" role="menuitemcheckbox" aria-checked="${!!S.two}" data-cmd="two">${ic('two')}<span>Two tabs side by side</span><i class="ap-tg${S.two ? ' on' : ''}" aria-hidden="true"></i></button>` +
          (Object.values(W).some(isOut) ? row('tidy', 'tidy', 'Tidy: bring every tool in') : '') +
          (isTool(S.active) && W[kOf(S.active)] && !isOut(W[kOf(S.active)]) ? row('pop', 'float', `Float “${esc(meta(S.active).name)}”`) : '') +
          (Object.keys(W).length ? row('closetools', 'x', 'Close all tools') : '') +
          `<h6>Whole lesson</h6>` + row('print', 'print', 'Print checklist', 'Shift P') + row('whole', 'book', 'Whole guide') +
          (L.sheet ? row('pdf', 'pdf', 'The sheet PDF<small>opens a new tab</small>') : '') + row('fs', 'fs', 'Full screen', 'F') +
          row('home', 'path', esc(back)) + `</div>` +
          `<div class="lm-f"><button class="ap-btn" data-cmd="settings">${ic('gear')}<span>Settings</span></button><button class="ap-btn" data-cmd="feedback">${ic('chat')}<span>Feedback</span></button></div>`;
      }
      m.classList.toggle('on', !!show);
      $('#apLesson').setAttribute('aria-expanded', show ? 'true' : 'false');
      $('#apLesson').classList.toggle('on', !!show);
    }
    A.lessonMenu = lessonMenu;
    $('#apLesson').onclick = e => { e.stopPropagation(); lessonMenu(!lmenu.classList.contains('on')); };
    lmenu.addEventListener('click', e => {
      const b = e.target.closest('[data-cmd]'); if (!b || b.disabled) return;
      const [c, ...rest] = b.dataset.cmd.split(':'), v = rest.join(':'); lessonMenu(false);
      if (c === 'go') { if (tabOut(v)) bringIn(kOf(v)); else { if (folded()) unfold(); activate(v); render(); schedule(); } }
      if (c === 'tools') setTimeout(() => showTools(true), 0);
      if (c === 'tidy') tidy();
      if (c === 'two') setTwo(!S.two);
      if (c === 'pop' && isTool(S.active)) popOut(kOf(S.active));
      if (c === 'closetools') { Object.values(W).forEach(w => w.el.remove()); reconcile(); }
      if (c === 'print') setTimeout(() => NAV.openPrint && NAV.openPrint(), 30);
      if (c === 'whole') { activate('guide'); const w = $('#gWhole'); if (w) w.click(); }
      if (c === 'notes') { if (view !== 'slides') setView('slides'); $('#notesBtn').click(); }
      if (c === 'answer') { if (view === 'slides') $('#ansBtn').click(); else toast('The answer button is for the slides.'); renderPos(); }
      if (c === 'extra') { P.extraPractice(); setTimeout(renderBits, 60); }
      if (c === 'big') { if (view !== 'slides') setView('slides'); setTimeout(() => $('#pkBig').click(), 150); }
      if (c === 'pdf') { if (L.sheet) window.open(L.sheet, '_blank', 'noopener'); }
      if (c === 'fs') $('#fs').click();
      if (c === 'home') location.href = new URL('../../index.html', location.href).href;
      if (c === 'settings') settings(true);
      if (c === 'feedback') $('#fbBtn').click();
    });
    document.addEventListener('click', e => { if (!e.target.closest('#apLessonMenu,#apLesson')) lessonMenu(false); });

    /* ================================================================ opening tools */
    function openTool(cfg, o = {}) {
      const k = typeof cfg === 'string' ? cfg : cfg && cfg.k; const t = TOOLS[k]; if (!t) return;
      const c = cfg && typeof cfg === 'object' ? cfg : null;
      // already open with no set-up: show it (the player would close it)
      const open = Object.values(W).find(w => w.k === k && w.el.isConnected);
      if (open && !c) {
        if (isOut(open)) { open.el.classList.remove('ap-pulse'); void open.el.offsetWidth; open.el.classList.add('ap-pulse'); }
        else if (open.tucked) sendOut(open.id);           // it came in from its place: back out there
        else activate('tool:' + open.id);
        return;
      }
      try { t[1](c || undefined); } catch (e) { console.error(e); }
    }
    A.openTool = openTool;
    // the guide's own tool buttons (best tools, Tools row, support card) open through the player: watch for panels (adopt)

    /* ================================================================ the bottom bar */
    function bestList() {
      const el = $('#guideBody .gbest-top') || (hostNote() && [...hostNote().querySelectorAll('.gbest')].find(x => !x.closest('.gsupport')));
      if (!el) return [];
      try { return P.bestParse(el).list; } catch (e) { return []; }
    }
    function toolBtn(cfg, rank, extra = '') {
      const t = TOOLS[cfg.k], nm = cfg.label || (t ? nameOf(cfg.k) : cfg.k);
      return `<button class="ap-tb${t ? '' : ' planned'}" type="button" data-tool='${esc(JSON.stringify(cfg))}' title="${esc(t ? 'Open ' + nm + ' with this problem' : nm + ': coming soon')}" ${t ? '' : 'disabled'}>` +
        (rank ? `<span class="rk">${rank}</span>` : '') + `<span class="ti">${ic(toolIc(cfg.k, nm))}</span><span class="tn"><b>${esc(nm)}</b><small>${t ? (Object.keys(cfg).some(x => x !== 'k' && x !== 'label') ? 'from the problem' : '') : 'coming soon'}</small></span>${extra}</button>`;
    }
    function renderBest() {
      const l = bestList().filter(c => TOOLS[c.k]).slice(0, 2);
      $('#apBest').innerHTML = l.map((c, i) => toolBtn(c, i + 1)).join('');
    }
    document.addEventListener('click', e => {
      const b = e.target.closest('#apbar [data-tool], #apTools [data-tool]'); if (!b) return;
      let cfg = null; try { cfg = JSON.parse(b.dataset.tool); } catch (x) { }
      if (!cfg) return;
      if (b.closest('#apTools')) showTools(false);
      openTool(Object.keys(cfg).length > 1 ? cfg : cfg.k);
    });
    const PLACE_LBL = { tab: 'in a tab', band: 'band', split: 'split', overlay: 'on the problem' };
    function showTools(show) {
      if (show) {
        const best = bestList(), host = hostNote();
        const sup = host ? [...host.querySelectorAll('details.gsupport .gstool')].map(el => { try { return P.bestParse(el).list[0]; } catch (e) { return null; } }).filter(Boolean) : [];
        const mine = (L.tools || []).filter(k => TOOLS[k]);
        const btn = c => toolBtn(c, 0, `<span class="pl">${PLACE_LBL[catPlace(c.k)] || ''}</span>`);
        const used = new Set(best.concat(sup).map(c => c.k));
        toolsPop.innerHTML = `<h6>★ Best for ${esc(curLabel())}</h6>${best.length ? best.slice(0, 3).map((c, i) => toolBtn(c, i + 1, `<span class="pl">${PLACE_LBL[catPlace(c.k)] || ''}</span>`)).join('') : '<p class="ap-none">No best tools for this problem yet.</p>'}` +
          (sup.length ? `<h6>Support card</h6>${sup.map(btn).join('')}` : '') +
          (mine.filter(k => !used.has(k)).length ? `<h6>This lesson</h6>${mine.filter(k => !used.has(k)).map(k => btn({ k })).join('')}` : '') +
          `<h6>All tools</h6>${Object.keys(TOOLS).filter(k => !used.has(k) && !mine.includes(k)).map(k => btn({ k })).join('')}`;
        toolsPop.scrollTop = 0;
      }
      toolsPop.classList.toggle('on', !!show);
    }
    $('#apAll').onclick = e => { e.stopPropagation(); showTools(!toolsPop.classList.contains('on')); };
    document.addEventListener('click', e => { if (!e.target.closest('#apTools, #apAll, [data-mm=tools]')) showTools(false); });

    // Navigate: ◀ ▶ step through the problems (a slide's boxes too), in the sheet's order
    $('#apPrev').onclick = () => { released = false; P.step(-1); };
    $('#apNext').onclick = () => { released = false; P.step(1); };
    $('#apViews').addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (b) setView(b.dataset.v); });
    function renderPos() {
      const cp = P.currentProblem(), lab = curLabel();
      let sub = '';
      if (view === 'slides') sub = `Slide ${N.cur() + 1} of ${P.slides.length}`;
      else { const q = N.sheetQ(); const n = view === 'pdf' ? pdfPages.length : P.sheetPages().length; sub = q ? `Page ${q.p + 1}${n ? ' of ' + n : ''}` : 'Student sheet'; }
      $('#apPos').innerHTML = `<span>${esc(lab)}</span><small>${esc(sub)}</small>`;
      $('#apPos').title = cp && cp.text ? cp.text : lab;
      $$('#apViews button').forEach(b => { b.classList.toggle('on', b.dataset.v === view); if (b.dataset.v === 'pdf') b.disabled = !hasPdf; if (b.dataset.v === 'sheet') b.disabled = !hasHtmlSheet && !L.sheet; });
      const ans = $('#stage section.on .answer');
      $('#apHdrAns').hidden = view !== 'slides' || !ans;
      if (ans) $('#apHdrAns').innerHTML = ic(ans.hidden ? 'eye' : 'hide') + `<span class="bl">${ans.hidden ? 'Answer' : 'Hide'}</span>`;
      $('#apHdrXp').hidden = $('#xpBtn').hidden;
      const ct = ($('#fbCt') || {}).textContent || ''; $('#apFbB .ct').textContent = ct.trim();
    }
    // Teach: pointer, pens, magic pens, undo, Tidy
    $('#apTeach').addEventListener('click', e => {
      const b = e.target.closest('[data-ink]'); if (!b) return;
      const m = b.dataset.ink, cur = curInk();
      if (m === 'color' || m === 'answer') { if (MG) MG.set(m); }
      else if (m === 'point') { if (MG) MG.off(); P.setTool('point'); }
      else { if (MG && MG.mode()) MG.off(); P.setTool(cur === m ? 'point' : m); }
      syncInk();
    });
    const curInk = () => (MG && MG.mode()) || P.tool();
    $('#apUndo').onclick = () => {
      if (view === 'pdf' && !(MG && MG.mode())) { (pdfInk[pdfLast] || []).pop(); pdfRedraw(pdfLast); pdfStore(); return; }
      $('#undo').click();
    };
    function clearHere() {
      if (view === 'pdf') { const i = pdfC.pageAt().pg; if (!confirm('Clear all marks on PDF page ' + (i + 1) + '?')) return; pdfInk[i] = []; pdfRedraw(i); pdfStore();
        const S0 = sheetFrame(i); if (S0 && MG && MG.clearRoot) MG.clearRoot(S0.d.body); mirrorMagic(i); return; }
      $('#clear').click();
    }
    function syncInk() {
      const m = curInk();
      $$('#apTeach [data-ink]').forEach(b => b.classList.toggle('on', b.dataset.ink === m));
      $$('#appdf canvas.sink').forEach(c => c.classList.toggle('active', P.tool() !== 'point'));
      penPopRender();
    }
    function penPopRender() {
      const m = curInk(), cl = $('#apTeach').getBoundingClientRect();
      let html = '';
      if (m === 'pen') html = [...document.querySelectorAll('#bar .sw')].map(b => `<button class="ap-sw${b.dataset.col === P.color() ? ' on' : ''}" type="button" data-col="${esc(b.dataset.col)}" style="background:${esc(b.dataset.col)}" aria-label="Pen colour"></button>`).join('');
      // pen size lives in ⚙ Settings (one place; [ and ] still change it)
      if (m === 'pen' || m === 'hl' || m === 'eraser') html += `<button class="ap-ib ap-vb" type="button" data-clear title="Clear the ink here" aria-label="Clear the ink">${ic('trash')}<span class="vw">Clear</span></button><span class="hint">${m === 'eraser' ? 'Rub out a line' : 'Two fingers move the page'} · size: ${['thin', 'medium', 'thick'][P.size()] || 'medium'} (Settings)</span>`;
      const fbm = `<button class="ap-ib ap-vb" type="button" data-fbm title="Feedback on the magic pen" aria-label="Feedback on the magic pen">${ic('chat')}<span class="vw">Feedback</span></button>`;
      if (m === 'color') html = `<span class="hint mgk">${ic('wand')}<b>Magic colour</b></span>` + [...document.querySelectorAll('#mgPal [data-mgc]')].map(b => `<button class="ap-sw${b.dataset.mgc === MG.color() ? ' on' : ''}" type="button" data-mgc="${esc(b.dataset.mgc)}" style="background:${esc(b.dataset.mgc)}" aria-label="${esc(b.title)}"></button>`).join('') + fbm + '<span class="hint">Tap part of a picture to colour it in</span>';
      if (m === 'answer') html = `<span class="hint mgk">${ic('spark')}<b>Magic answer</b></span><span class="hint" style="font-size:16px">Tap an answer box to reveal its answer. Tap again to hide it.</span>` + fbm;
      penPop.innerHTML = html;
      penPop.style.left = Math.max(8, cl.left) + 'px';
      const on = m !== 'point';
      penPop.classList.toggle('on', on);
      const off = on ? PENOFF : 0;
      if (off !== penOff) { penOff = off; schedule(); }
    }
    penPop.addEventListener('click', e => {
      const c = e.target.closest('[data-col]'), s = e.target.closest('[data-sz]'), mg = e.target.closest('[data-mgc]');
      if (c) { const b = document.querySelector(`#bar .sw[data-col="${c.dataset.col}"]`); if (b) b.click(); }
      if (s) P.setSize(+s.dataset.sz);
      if (mg && MG) MG.setColor(mg.dataset.mgc);
      if (e.target.closest('[data-clear]')) clearHere();
      if (e.target.closest('[data-fbm]')) { const b = $('#mgFb'); if (b) b.click(); }
      syncInk();
    });
    new MutationObserver(syncInk).observe(body, { attributes: true, attributeFilter: ['class'] });
    $('#apFbB').onclick = () => $('#fbBtn').click();

    /* ================================================================ header, drawer, settings */

    $('#apHdrAns').onclick = () => { $('#ansBtn').click(); setTimeout(renderPos, 0); };
    $('#apHdrXp').onclick = () => { P.extraPractice(); setTimeout(renderBits, 60); };
    $('#apSetB').onclick = () => settings(true);
    // ⚙ Settings: ONE two-column sheet that fits a 1366 x 768 screen. 56 px switches and segments; resetting the tools
    // is a button (an action, not a setting); theme and pen size live here only; the layout switch is a quiet button in
    // the foot, with a confirm.
    const sw = (k, on, title, sub, badge = '') => `<div class="ap-sw-row"><span><b>${title}${badge}</b><small>${sub}</small></span><button type="button" class="ap-tg${on ? ' on' : ''}" role="switch" aria-checked="${on}" data-set="${k}" aria-label="${esc(title)}"></button></div>`;
    function settings(show) {
      if (show) {
        const tk = window.AwsajTK;
        setDlg.innerHTML = `<div class="box" role="dialog" aria-modal="true" aria-label="Settings"><div class="sh-h"><h3>${ic('gear')}Settings</h3><span class="hint">Remembered on this device</span><button class="ap-ib" data-x aria-label="Close" title="Close (Esc)">${ic('x')}</button></div>
          <div class="cols"><div>
            <div class="sec"><h4>Screen</h4><div class="ap-seg full" role="group" aria-label="Theme"><button data-th="auto">${ic('auto')}<span>Auto</span></button><button data-th="light">${ic('sun')}<span>Light</span></button><button data-th="dark">${ic('moon')}<span>Dark</span></button></div>
              ${sw('dim', dimSlides, 'Dim the slides in dark mode', 'Off: slides, sheet and PDF stay white, easiest to read from the back.')}</div>
            <div class="sec"><h4>Student sheet and PDF</h4>${sw('whole', !!LS.get('wholePage', false), 'Show the whole page', 'Off: zoom in on the problem in focus (drag to see the rest).')}</div>
          </div><div>
            <div class="sec"><h4>Pen on the board</h4><div class="ap-seg full" role="group" aria-label="Pen size">${['Thin', 'Medium', 'Thick'].map((n, i) => `<button data-psz="${i}" class="${P.size() === i ? 'on' : ''}"><i class="dot" style="width:${[6, 11, 17][i]}px;height:${[6, 11, 17][i]}px"></i><span>${n}</span></button>`).join('')}</div>
              <p class="hint">Palm and sleeve touches are ignored; a stylus beats a finger; two fingers move the page. <kbd>[</kbd> <kbd>]</kbd> change the size.</p></div>
            <div class="sec"><h4>Tools</h4>${tk ? sw('tk', tk.beta(), 'New tools', 'The redesigned Touch + Context tools. Open a tool again to see it.', ' <em class="ap-badge">beta</em>') : ''}
              <button type="button" class="ap-btn wide" data-act="resetplaces">${ic('reset')}<span>Put every tool back in its usual place</span></button></div>
          </div></div>
          <div class="sh-f">${ic('layout')}<span class="hint">Layout: <b>A+ (calm stage with tabs)</b></span><button type="button" class="ap-btn quiet" data-act="classic">Use the classic player</button><button type="button" class="ap-btn primary" data-x>Done</button></div></div>`;
        applyTheme(false);
      }
      setDlg.classList.toggle('on', !!show);
    }
    setDlg.addEventListener('click', e => {
      if (e.target === setDlg || e.target.closest('[data-x]')) return settings(false);
      const t = e.target.closest('[data-th]'); if (t) { themePref = t.dataset.th; LS.set('theme', themePref); applyTheme(true); }
      const z = e.target.closest('[data-psz]'); if (z) { P.setSize(+z.dataset.psz); $$('[data-psz]').forEach(b => b.classList.toggle('on', b === z)); syncInk(); }
      const s = e.target.closest('[data-set]');
      if (s) {
        const on = s.getAttribute('aria-checked') !== 'true', k = s.dataset.set;
        s.setAttribute('aria-checked', on ? 'true' : 'false'); s.classList.toggle('on', on);
        if (k === 'dim') { dimSlides = on; LS.set('dim', dimSlides); applyTheme(true); }
        if (k === 'tk' && window.AwsajTK) { window.AwsajTK.setBeta(on); toast(on ? 'New tools on: open a tool again to see it' : 'Old tools on: open a tool again to see it'); }
        if (k === 'whole') { LS.set('wholePage', on); if (view !== 'slides') camFor(view).focus(); }
      }
      const a = e.target.closest('[data-act]'), act = a && a.dataset.act;
      if (act === 'resetplaces') { try { Object.keys(localStorage).filter(x => /^awsajPlayer:aplus:(place|edge|size|float|out|ovl):/.test(x)).forEach(x => localStorage.removeItem(x)); } catch (x) { } toast('Every tool opens at its usual place again.'); a.classList.add('done'); }
      if (act === 'classic') {          // a whole-player switch: ask first, in the sheet (no browser pop-up on the board)
        $('.sh-f', setDlg).innerHTML = `${ic('layout')}<span class="hint"><b>Switch to the classic player?</b> The lesson reloads; your ink and tools stay. Switch back in the classic ⚙ Settings.</span><button type="button" class="ap-btn" data-act="keep">Cancel</button><button type="button" class="ap-btn primary" data-act="toclassic">Switch</button>`;
      }
      if (act === 'keep') settings(true);
      if (act === 'toclassic') { try { localStorage.setItem('awsajPlayer:layout', 'classic'); } catch (x) { } const u = new URL(location.href); u.searchParams.delete('layout'); if (u.href === location.href) location.reload(); else location.replace(u.href); }
    });

    /* ================================================================ camera column */
    function camHTML() {
      let html = '';
      if (view === 'slides') {
        if (slideCells()) {
          const ps = P.probs(), k = released ? -1 : P.pick();
          html = `<button class="ap-ib${k < 0 ? ' on' : ''}" data-cam="slide" title="Whole slide" aria-label="Whole slide">⤢<small>Slide</small></button><hr>` +
            ps.map((el, i) => { const b = ((el.querySelector('.badge') || {}).textContent || String(i + 1)).trim().slice(0, 3); return `<button class="ap-ib cellb${k === i ? ' on' : ''}" data-cell="${i}" title="Focus box ${esc(b)}" aria-label="Focus box ${esc(b)}">${esc(b)}</button>`; }).join('');
        }
      } else {
        const C = camFor(view), pi = C.pageAt();
        html = `<button class="ap-ib" data-cam="in" title="Zoom in" aria-label="Zoom in">＋</button><button class="ap-ib" data-cam="out" title="Zoom out" aria-label="Zoom out">−</button><hr>
          <button class="ap-ib${C.free ? '' : ' on'}" data-cam="focus" title="Focus the problem" aria-label="Focus the problem">⊙<small>Focus</small></button>
          <button class="ap-ib" data-cam="page" title="Whole page (then move it freely)" aria-label="Whole page">⤢<small>Page</small></button><hr>
          <button class="ap-ib" data-cam="up" title="Page up" aria-label="Page up" ${pi.pg === 0 ? 'disabled' : ''}>⇞</button><div class="pg">p. ${pi.pg + 1}/${pi.n || 1}</div>
          <button class="ap-ib" data-cam="down" title="Page down" aria-label="Page down" ${pi.pg >= pi.n - 1 ? 'disabled' : ''}>⇟</button>`;
      }
      if (camEl.innerHTML !== html) camEl.innerHTML = html;
    }
    camEl.addEventListener('click', e => {
      const c = e.target.closest('[data-cell]'); if (c) { released = false; P.setPick(+c.dataset.cell); return; }
      const b = e.target.closest('[data-cam]'); if (!b) return;
      const C = camFor(view);
      ({ in: () => C.zoomBy(1.25), out: () => C.zoomBy(0.8), focus: () => C.focus(), page: () => C.wholePage(), up: () => C.page(C.pageAt().pg - 1), down: () => C.page(C.pageAt().pg + 1),
        slide: () => releaseSlide() })[b.dataset.cam]();
      setTimeout(camHTML, DUR + 20);
    });
    // a slide with several boxes: a drag, a pinch or the wheel lets go of the box (the whole slide again)
    function releaseSlide() { if (released || P.pick() < 0) { released = true; return; } released = true; animNext = true; N.fit(); camHTML(); }
    (function () {
      let g = null; const pts = new Map();
      wrap.addEventListener('pointerdown', e => {
        if (view !== 'slides' || P.tool() !== 'point' || (MG && MG.mode()) || e.target.closest('.piece, .pcchip, #ydhead, button')) return;
        pts.set(e.pointerId, { x: e.clientX, y: e.clientY }); g = { x: e.clientX, y: e.clientY, done: false };
        if (pts.size > 1 && cellRect()) { g.done = true; releaseSlide(); }
      });
      addEventListener('pointermove', e => {
        if (!g || g.done || !pts.has(e.pointerId)) return;
        if (Math.hypot(e.clientX - g.x, e.clientY - g.y) >= THRESH && cellRect()) { g.done = true; slideNoClick = Date.now(); releaseSlide(); }
      });
      const up = e => { pts.delete(e.pointerId); if (!pts.size) g = null; };
      addEventListener('pointerup', up); addEventListener('pointercancel', up);
      wrap.addEventListener('wheel', e => { if (view === 'slides' && cellRect() && !e.ctrlKey) { e.preventDefault(); releaseSlide(); } }, { passive: false });
      wrap.addEventListener('click', e => { if (Date.now() - slideNoClick < 350) { e.stopImmediatePropagation(); e.stopPropagation(); e.preventDefault(); } }, true);
    })();
    let slideNoClick = 0;

    /* ================================================================ following the lesson */
    let bitsQ = 0;
    function renderBits() {
      cancelAnimationFrame(bitsQ);
      bitsQ = requestAnimationFrame(() => { renderPos(); renderBest(); renderSupport(); renderContents(); camHTML(); syncInk(); });
    }
    // the guide changes with the slide, the picked box or the sheet problem: the bar and the tabs follow
    new MutationObserver(() => renderBits()).observe($('#guideBody'), { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
    // the slide or its picked box changes: re-fit (a picked box is focused)
    let lastKey = '';
    new MutationObserver(() => {
      const key = N.cur() + ':' + P.pick() + ':' + P.popOpen();
      if (key === lastKey) return;
      const slideChanged = lastKey.split(':')[0] !== String(N.cur());
      lastKey = key; if (slideChanged) released = false;
      if (P.pick() >= 0 && !slideChanged) released = false;
      if (view === 'slides') layout(true);          // the camera column comes and goes with the slide's boxes (and the You Do pop-up)
      renderBits();
    }).observe(stage, { subtree: true, attributes: true, attributeFilter: ['class', 'hidden'] });
    // keys: G = the guide tab (one guide only, in the deck), C = Contents; the player still has the rest
    document.addEventListener('keydown', e => {
      if (['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
      if ($('#fbm').classList.contains('open')) return;
      if (e.key === 'g') { e.stopImmediatePropagation(); e.preventDefault(); if (S.active === 'guide' && !folded()) { S.collapsed = true; render(); schedule(); save(); } else activate('guide'); }
      else if (e.key === 'c' || e.key === 'C') { e.stopImmediatePropagation(); e.preventDefault(); activate('contents'); }
      else if (e.key === 'Escape') { if (setDlg.classList.contains('on')) { settings(false); e.stopImmediatePropagation(); } else if (lmenu.classList.contains('on')) { lessonMenu(false); e.stopImmediatePropagation(); } showTools(false); }
      else if (e.key.startsWith('Arrow')) released = false;
    }, true);
    window.addEventListener('resize', () => { render(); layout(false); setTimeout(fitHosted, 60); });
    // the page itself never scrolls (scrollIntoView on a problem frame could move it): the camera moves the pages
    window.addEventListener('scroll', () => { if (scrollX || scrollY) scrollTo(0, 0); });
    [document.documentElement, body, wrap].forEach(el => el.addEventListener('scroll', () => { if (el.scrollTop || el.scrollLeft) { el.scrollTop = 0; el.scrollLeft = 0; } }));

    /* ================================================================ start */
    A.ready = true;
    A.state = () => ({ view, tabs: S.tabs.map(t => t.id), active: S.active, collapsed: folded(), autoFold, deckW: deck.getBoundingClientRect().width, stage: S.stage,
      tools: Object.values(W).map(w => ({ id: w.id, k: w.k, where: w.where, tucked: !!w.tucked, upd: !!w.upd })), released, pick: P.pick(), slide: N.cur(),
      free: view !== 'slides' ? camFor(view).free : false, sheetQ: N.sheetQ() ? N.sheetQ().q : null, penOff, slideT: Object.assign({}, slideT) });
    A.view = () => view; A.setView = setView; A.free = () => (view !== 'slides' ? camFor(view).free : false); A.cam = () => camFor(view); A.releaseSlide = releaseSlide;
    A.freeRect = () => freeRect(16 / 9); A.W = W; A.S = S; A.settings = settings; A.showTools = showTools; A.pdfPages = () => pdfPages;
    // panels already open (none, normally): adopt them
    $$('body > .panel').forEach(adopt);
    // restore this lesson's tools (with their numbers and places)
    if (saved && Array.isArray(saved.tabs) && saved.tabs.length) {
      restoring = true;
      saved.tabs.forEach(t => {
        const k = t.k; if (!TOOLS[k]) return;
        if (t.where === 'stage') LS.set('place:' + k, 'stage'); else if (t.where === 'float') LS.set('place:' + k, 'float'); else if (t.where === 'overlay') LS.set('place:' + k, 'overlay'); else LS.set('place:' + k, 'tab');
        try { TOOLS[k][1](t.cfg || undefined); } catch (e) { }
        const w = Object.values(W).find(x => x.k === k); if (w && t.tucked && w.where === 'tab') w.tucked = true;
      });
      restoring = false;
      S.active = saved.active || 'guide';
      if (saved.two && tab(saved.two)) S.two = saved.two;
    }
    render();
    syncInk();
    // start in the player's view (it remembers slides or sheet); the PDF view is remembered here
    if (N.mode() === 'sheet') setView(saved && saved.view === 'pdf' && hasPdf ? 'pdf' : 'sheet', { force: true });
    else body.classList.add('ap-v-slides');
    layout(false);
    renderBits();
    requestAnimationFrame(() => { root.classList.remove('aplus-boot'); layout(false); setTimeout(fitHosted, 120); });
  }
})();
